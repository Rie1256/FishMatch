# BACKEND
"""Fish listing management (fisherfolk) and the buyer marketplace."""
import json
from datetime import datetime, timedelta, timezone

from application import auth, matching, pricing, uploads
from application.validation import FRESHNESS, breakdown, choice, day, number, text
from data_access import fish_repo, match_repo
from database import db


SOURCES = ("wild", "farmed")
DELIVERY = ("pickup", "delivery", "both")


MAX_PHOTOS = 500  # only a safety net against broken requests


def _photos(user, d, old=None):
    """None = leave unchanged. Otherwise a list of /uploads/ links: the first one is the main photo.
    A seller can only use photos they uploaded themselves (or ones already on this listing)."""
    v = d.get("photos")
    if v is None and d.get("photo") is not None:  # older screens sent one photo as "photo"
        one = str(d["photo"])
        if one == "":
            v = []
        elif one.startswith("data:image/"):
            v = [uploads.save(user, one)]
        elif one.startswith("/uploads/"):
            v = [one]
        else:
            raise ValueError("Photo must be a JPG, PNG or WebP image.")
    if v is None:
        return None
    if not isinstance(v, list) or len(v) > MAX_PHOTOS:
        raise ValueError("You can add up to %d photos." % MAX_PHOTOS)
    keep = set()
    if old:
        keep = set(json.loads(old.get("photos") or "[]")) | {old.get("photo")}
    out = []
    for u in v:
        u = str(u)
        if u in out:
            continue
        if u not in keep and not uploads.owned(user["id"], u):
            raise ValueError("One of the photos is not valid. Upload it again.")
        out.append(u)
    return out


def _caught(d):
    """ISO time the fish was caught (UTC). Defaults to now; cannot be in the future."""
    v = str(d.get("caught_at") or "").strip()
    now = datetime.now(timezone.utc)
    if not v:
        return now.strftime("%Y-%m-%dT%H:%M:%SZ")
    try:
        t = datetime.fromisoformat(v.replace("Z", "+00:00"))
    except ValueError:
        raise ValueError("Catch time is not valid.")
    if t.tzinfo is None:
        t = t.replace(tzinfo=timezone.utc)
    t = t.astimezone(timezone.utc)
    if t > now + timedelta(minutes=5):
        raise ValueError("The catch time cannot be in the future.")
    return t.strftime("%Y-%m-%dT%H:%M:%SZ")


def _clean(d):
    qty = number(d, "quantity_kg", "Quantity")
    try:
        min_order = float(d.get("min_order_kg") or 0)
    except (TypeError, ValueError):
        raise ValueError("Minimum order must be a number.")
    if min_order < 0 or min_order > qty:
        raise ValueError("Minimum order cannot be more than the quantity you have.")
    price = number(d, "price_per_kg", "Price per kg")
    caught = _caught(d)
    out = {"species": text(d, "species", "Species", maxlen=40).title(), "quantity_kg": qty,
            "price_per_kg": price,
            "location": text(d, "location", "Location", maxlen=80),
            "freshness": choice(d, "freshness", "Freshness", FRESHNESS, "fresh"),
            "catch_date": day(d, "catch_date") if d.get("catch_date") else caught[:10], "caught_at": caught,
            "prep_options": pricing.clean_prep(d.get("prep_options")), "bulk_tiers": pricing.clean_tiers(d.get("bulk_tiers"), price),
            "notes": text(d, "notes", "Notes", required=False, maxlen=300),
            "source": choice(d, "source", "Source", SOURCES, "wild"),
            "delivery": choice(d, "delivery", "Delivery", DELIVERY, "pickup"),
            "min_order_kg": min_order}
    return out


def _owned(user, lid):
    auth.require_role(user, "fisherfolk")
    l = fish_repo.get(lid)
    if not l:
        raise LookupError("Listing not found.")
    if l["owner_id"] != user["id"]:
        raise auth.Forbidden("That listing belongs to another account.")
    return l


def post_listing(user, d):
    auth.require_role(user, "fisherfolk")
    c = _clean(d)
    ph = _photos(user, d) or []
    c["photos"], c["photo"] = json.dumps(ph), (ph[0] if ph else "")
    lid = fish_repo.create(user["id"], c)
    fish_repo.set_post(lid, db.execute("INSERT INTO posts(owner_id, caption) VALUES(?,?)", (user["id"], "")))
    matching.rematch_all()
    return _public(fish_repo.get(lid))


def update_listing(user, lid, d):
    old = _owned(user, lid)
    c = _clean(d)
    ph = _photos(user, d, old)
    if ph is None:
        c["photos"], c["photo"] = old["photos"], old["photo"]
    else:
        c["photos"], c["photo"] = json.dumps(ph), (ph[0] if ph else "")
    fish_repo.update(lid, c)
    matching.rematch_all()
    return _public(fish_repo.get(lid))


def _public(l):
    """Turn the stored JSON text columns into real lists for the browser."""
    l["prep_options"] = pricing.prep_list(l.get("prep_options"))
    l["bulk_tiers"] = pricing.tier_list(l.get("bulk_tiers"))
    ph = json.loads(l.get("photos") or "[]")
    l["photos"] = ph or ([l["photo"]] if l.get("photo") else [])
    return l


def market(user):
    """Every active listing, for buyers to browse."""
    auth.require_role(user, "buyer")
    return [_public(l) for l in fish_repo.list_market()]


def my_listings(user):
    auth.require_role(user, "fisherfolk")
    return [_public(l) for l in fish_repo.list_by_owner(user["id"])]


def mark_sold(user, lid):
    _owned(user, lid)
    fish_repo.set_status(lid, "sold")
    return _public(fish_repo.get(lid))


def delete_listing(user, lid):
    _owned(user, lid)
    fish_repo.delete(lid)
    return {"ok": True}


def get_details(user, lid):
    """Fisherfolk see their own listings; buyers see active listings plus the seller's contact."""
    if not user:
        raise auth.AuthError("Please log in.")
    l = fish_repo.get_with_owner(lid)
    if not l or (l["owner_id"] != user["id"] and l["status"] != "active"):
        raise LookupError("Listing not found.")  # fisherfolk can look at other sellers' fish too, but only the owner sees sold or removed ones
    owner = {"name": l.pop("owner_name"), "phone": l.pop("owner_phone"),
             "email": l.pop("owner_email"), "location": l.pop("owner_location"),
             "avatar": l.pop("owner_avatar"), "bio": l.pop("owner_bio")}
    l["owner"] = owner
    l["owner"]["rating"], l["owner"]["reviews"] = l.pop("owner_rating"), l.pop("owner_reviews")
    return _public(l)


def stats(user):
    auth.require_role(user, "fisherfolk")
    active = [l for l in fish_repo.list_by_owner(user["id"]) if l["status"] == "active"]
    ms = match_repo.list_for_owner(user["id"])
    covered = len(set(m["listing_id"] for m in ms))
    return {"active": len(active), "kg": round(sum(l["quantity_kg"] for l in active), 1),
            "avg_price": round(sum(l["price_per_kg"] for l in active) / len(active), 2) if active else 0,
            "by_species": breakdown(active, "species"), "by_location": breakdown(active, "location", 2),
            "covered_n": covered, "covered_of": len(active),
            "covered": round(100.0 * covered / len(active)) if active else 0,
            "people": len(set(m["buyer_name"] for m in ms))}
