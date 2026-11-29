# BACKEND
"""Pickup/delivery schedule, proof of payment, following sellers, price guide and listing expiry."""
from application import auth, notifications, uploads
from database import db

EXPIRY_DAYS = 7  # a listing not saved again for this long is hidden from buyers
FRESH_SQL = "{0}updated_at >= strftime('%Y-%m-%dT%H:%M:%SZ','now','-" + str(EXPIRY_DAYS) + " days')"


def _order(user, oid):
    o = db.fetch_one("SELECT * FROM orders WHERE id=?", (int(oid),))
    if not o or user["id"] not in (o["seller_id"], o["buyer_id"]):
        raise LookupError("Order not found.")
    if o["status"] == "cancelled":
        raise ValueError("This order was cancelled.")
    return o


def _tell(user, o, text):
    other = o["buyer_id"] if user["id"] == o["seller_id"] else o["seller_id"]
    notifications.push(other, "order_done", user, "%s %s (%s)" % (user["name"], text, o["species"]), "#/history")


def schedule(user, oid, d):
    o = _order(user, oid)
    when, place = str(d.get("when") or "").strip()[:30], str(d.get("place") or "").strip()[:150]
    if not when or not place:
        raise ValueError("Enter both the date/time and the place.")
    db.execute("UPDATE orders SET pickup_at=?, pickup_place=? WHERE id=?", (when, place, o["id"]))
    _tell(user, o, "set the pickup/delivery schedule")
    return {"ok": True}


def proof(user, oid, d):
    o = _order(user, oid)
    if user["id"] != o["buyer_id"]:
        raise auth.Forbidden("Only the buyer can send proof of payment.")
    url = str(d.get("url") or "")
    if not uploads.owned(user["id"], url):
        raise ValueError("Upload the screenshot again.")
    db.execute("UPDATE orders SET proof=?, paid=0 WHERE id=?", (url, o["id"]))
    _tell(user, o, "sent proof of payment")
    return {"ok": True}


def paid(user, oid):
    o = _order(user, oid)
    if user["id"] != o["seller_id"]:
        raise auth.Forbidden("Only the seller can confirm payment.")
    db.execute("UPDATE orders SET paid=1 WHERE id=?", (o["id"],))
    _tell(user, o, "confirmed your payment")
    return {"ok": True}


def follow(user, sid):
    sid = int(sid)
    s = db.fetch_one("SELECT role, banned FROM users WHERE id=?", (sid,))
    if sid == user["id"] or not s or s["banned"] or s["role"] != "fisherfolk":
        raise ValueError("You can only follow a seller.")
    had = is_following(user, sid)
    if had:
        db.execute("DELETE FROM follows WHERE user_id=? AND seller_id=?", (user["id"], sid))
    else:
        db.execute("INSERT OR IGNORE INTO follows(user_id,seller_id) VALUES(?,?)", (user["id"], sid))
    return {"following": not had}


def is_following(user, sid):
    return bool(db.fetch_one("SELECT 1 AS x FROM follows WHERE user_id=? AND seller_id=?", (user["id"], int(sid))))


def tell_followers(seller, post_id):
    for r in db.fetch_all("SELECT user_id FROM follows WHERE seller_id=?", (seller["id"],)):
        notifications.push(r["user_id"], "order", seller, "%s posted new fish." % seller["name"], "#/viewpost/%d" % post_id)


def check_not_expired(listing_id):
    try:
        lid = int(listing_id)
    except (TypeError, ValueError):
        return  # orders.buy gives the proper message
    if db.fetch_one("SELECT 1 AS x FROM fish_listings WHERE id=? AND NOT (" + FRESH_SQL.format("") + ")", (lid,)):
        raise ValueError("This listing has expired. Ask the seller to post it again.")


def prices():
    return db.fetch_all(
        "SELECT MIN(l.species) AS species, l.location, ROUND(AVG(l.price_per_kg),2) AS avg, MIN(l.price_per_kg) AS low, "
        "MAX(l.price_per_kg) AS high, COUNT(*) AS n FROM fish_listings l JOIN users u ON u.id=l.owner_id "
        "WHERE l.status='active' AND u.banned=0 AND " + FRESH_SQL.format("l.") + " GROUP BY LOWER(l.species), l.location "
        "ORDER BY LOWER(l.species), l.location LIMIT 300")
