"""Checks for: prep options, bulk pricing, archive + retention, reviews, messenger, catch time, photo upload.
Run: python tests/test_features.py"""
import base64
import io
import os
import struct
import sys
import tempfile
import zlib

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
tmp = tempfile.mkdtemp()
os.environ["FISHMATCH_DB"] = os.path.join(tmp, "f.db")

from application import auth, fish_mgmt, messenger, orders, pricing, reviews, uploads, user_mgmt  # noqa: E402
from application.auth import Forbidden  # noqa: E402
from data_access import user_repo  # noqa: E402
from database import db  # noqa: E402
from database.db import init_db  # noqa: E402

init_db()
fails = []


def check(name, ok):
    print(("PASS  " if ok else "FAIL  ") + name)
    if not ok:
        fails.append(name)


def raises(fn, exc=Exception):
    try:
        fn()
    except exc:
        return True
    return False


def mk(role, name):
    uid = user_repo.create(name, name.lower() + "@t.com", auth.hash_password("secret1"), role, "0917", "Calamba, Laguna")
    return user_repo.get_by_id(uid)


def png():
    def ch(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xffffffff)
    raw = zlib.compress(b"\x00\xff\x00\x00")
    b = b"\x89PNG\r\n\x1a\n" + ch(b"IHDR", struct.pack(">IIBBBBB", 1, 1, 8, 2, 0, 0, 0)) + ch(b"IDAT", raw) + ch(b"IEND", b"")
    return "data:image/png;base64," + base64.b64encode(b).decode()


seller, seller2, buyer, buyer2 = mk("fisherfolk", "Sel"), mk("fisherfolk", "Sel2"), mk("buyer", "Buy"), mk("buyer", "Buy2")

# ---- pricing ----
t = [{"min_kg": 5, "mode": "total", "value": 420}, {"min_kg": 10, "mode": "per_kg", "value": 70}]
q = pricing.quote(150, t, 5)
check("bulk: 5 kg fixed total = 420, saves 330", q["total"] == 420 and q["regular_total"] == 750 and q["discount"] == 330)
check("bulk: 4 kg uses the regular price", pricing.quote(150, t, 4)["total"] == 600 and pricing.quote(150, t, 4)["tier"] is None)
check("bulk: 10 kg per-kg tier wins (700)", pricing.quote(150, t, 10)["total"] == 700)
check("bulk: 7 kg = 7 x 84", pricing.quote(150, t, 7)["total"] == 588)
check("bulk: no tiers = regular", pricing.quote(150, [], 8)["total"] == 1200)
check("bulk: rejects price not lower than regular", raises(lambda: pricing.clean_tiers([{"min_kg": 5, "mode": "per_kg", "value": 150}], 150), ValueError))
check("bulk: rejects total not lower than regular", raises(lambda: pricing.clean_tiers([{"min_kg": 5, "mode": "total", "value": 750}], 150), ValueError))
check("prep: needs at least one option", raises(lambda: pricing.clean_prep([]), ValueError))

# ---- listing with prep + tiers + photos + catch time ----
url = uploads.save(seller, png())
check("upload saved as a file + db row", url.startswith("/uploads/") and uploads.owned(seller["id"], url) and not uploads.owned(buyer["id"], url))
check("upload rejects fake image", raises(lambda: uploads.save(seller, "data:image/png;base64," + base64.b64encode(b"not an image at all").decode()), ValueError))
base = {"species": "Tilapia", "quantity_kg": 50, "price_per_kg": 150, "location": "Calamba, Laguna",
        "prep_options": ["whole", "sliced"], "bulk_tiers": t, "photos": [url], "caught_at": "2020-01-01T00:00:00Z"}
l = fish_mgmt.post_listing(seller, dict(base))
check("listing saves prep, tiers, photos, catch time", l["prep_options"] == ["whole", "sliced"] and len(l["bulk_tiers"]) == 2
      and l["photos"] == [url] and l["photo"] == url and l["caught_at"] == "2020-01-01T00:00:00Z" and l["updated_at"])
check("seller cannot use another seller's photo", raises(lambda: fish_mgmt.post_listing(seller2, dict(base)), ValueError))
check("catch time cannot be in the future", raises(lambda: fish_mgmt.post_listing(seller, dict(base, caught_at="2999-01-01T00:00:00Z")), ValueError))
check("listing needs a prep option", raises(lambda: fish_mgmt.post_listing(seller, dict(base, prep_options=[])), ValueError))
l2 = fish_mgmt.update_listing(seller, l["id"], dict(base, price_per_kg=160, bulk_tiers=[]))
check("edit changes updated_at separately from caught_at", l2["caught_at"] == l["caught_at"] and l2["bulk_tiers"] == [] and l2["price_per_kg"] == 160)
l = fish_mgmt.update_listing(seller, l["id"], dict(base))
check("edit keeps photos when 'photos' is not sent", fish_mgmt.update_listing(seller, l["id"], {k: v for k, v in base.items() if k != "photos"})["photos"] == [url])

# ---- ordering ----
check("buyer must pick an offered prep", raises(lambda: orders.buy(buyer, {"listing_id": l["id"], "kg": 5}), ValueError))
check("buyer cannot pick a prep the seller does not offer", raises(lambda: orders.buy(buyer, {"listing_id": l["id"], "kg": 5, "prep": "scaled"}), ValueError))
o = orders.buy(buyer, {"listing_id": l["id"], "kg": 5, "prep": "sliced", "total": 1})  # a total sent by the browser is ignored
row = db.fetch_one("SELECT * FROM orders WHERE id=?", (o["id"],))
check("order stores prep and the server-computed price", row["prep"] == "sliced" and row["total"] == 420 and row["regular_total"] == 750 and row["discount"] == 330)
check("seller sees prep in sales history", orders.history(seller)[0]["prep"] == "sliced")
check("buyer sees prep in purchase history", orders.history(buyer)[0]["prep"] == "sliced")

# ---- messenger ----
m = messenger.send(buyer, o["id"], {"body": "Hello po"})
messenger.send(seller, o["id"], {"body": "Yes po"})
th = messenger.thread(seller, o["id"])
check("both sides see the history, in order, with times", [x["body"] for x in th["messages"]] == ["Hello po", "Yes po"] and th["messages"][0]["created_at"])
check("polling returns only newer messages", len(messenger.thread(buyer, o["id"], m["id"])["messages"]) == 1)
check("outsider cannot read the conversation", raises(lambda: messenger.thread(buyer2, o["id"]), LookupError))
check("outsider cannot write to it", raises(lambda: messenger.send(seller2, o["id"], {"body": "hi"}), LookupError))
check("empty message refused", raises(lambda: messenger.send(buyer, o["id"], {"body": "  "}), ValueError))
check("conversation list only shows my orders", len(messenger.conversations(buyer)) == 1 and messenger.conversations(buyer2) == [])

# ---- reviews ----
check("cannot review before completed", raises(lambda: reviews.submit(buyer, o["id"], {"rating": 5}), ValueError))
orders.finish(seller, o["id"], "complete")
check("other buyer cannot review", raises(lambda: reviews.submit(buyer2, o["id"], {"rating": 5}), LookupError))
check("seller cannot review", raises(lambda: reviews.submit(seller, o["id"], {"rating": 5}), Forbidden))
check("rating must be 1-5", raises(lambda: reviews.submit(buyer, o["id"], {"rating": 6}), ValueError))
reviews.submit(buyer, o["id"], {"rating": 4, "comment": "Fresh!"})
check("no duplicate review", raises(lambda: reviews.submit(buyer, o["id"], {"rating": 5}), ValueError))
o2 = orders.buy(buyer2, {"listing_id": l["id"], "kg": 2, "prep": "whole"})
orders.finish(seller, o2["id"], "complete")
reviews.submit(buyer2, o2["id"], {"rating": 5})
p = reviews.seller_profile(buyer, seller["id"])
check("seller average + count update automatically", p["avg"] == 4.5 and p["count"] == 2 and p["reviews"][0]["buyer_name"] == "Buy2")
check("seller profile lets buyer open the chat", p["chat_order_id"] == o2["id"] or p["chat_order_id"] == o["id"])
check("market shows seller rating", fish_mgmt.market(buyer)[0]["fisher_rating"] == 4.5)

# ---- archive + retention ----
check("cannot archive an open order", (lambda oo: raises(lambda: orders.archive(buyer, oo["id"], True), ValueError))(orders.buy(buyer, {"listing_id": l["id"], "kg": 1, "prep": "whole"})))
orders.archive(buyer, o["id"], True)
check("archived order moves tabs", o["id"] not in [r["id"] for r in orders.history(buyer, "active")] and o["id"] in [r["id"] for r in orders.history(buyer, "archived")])
check("archiving is per person (seller still sees it active)", o["id"] in [r["id"] for r in orders.history(seller, "active")])
orders.archive(buyer, o["id"], False)
check("unarchive brings it back", o["id"] in [r["id"] for r in orders.history(buyer, "active")])
check("default retention is 30 days", user_repo.get_by_id(buyer["id"])["history_days"] == 30)
check("retention must be 1-365", raises(lambda: orders.set_retention(buyer, {"days": 0}), ValueError) and raises(lambda: orders.set_retention(buyer, {"days": "x"}), ValueError))
db.execute("UPDATE orders SET created_at=datetime('now','-40 days') WHERE id=?", (o["id"],))
b = user_repo.get_by_id(buyer["id"])
check("old restored order stays active (not auto-archived again)", o["id"] in [r["id"] for r in orders.history(b, "active")])
db.execute("DELETE FROM order_history WHERE order_id=?", (o["id"],))
check("older than retention -> auto-archived, not deleted", o["id"] in [r["id"] for r in orders.history(b, "archived")] and db.fetch_one("SELECT 1 x FROM orders WHERE id=?", (o["id"],)))
db.execute("UPDATE order_history SET archived_at=datetime('now','-40 days') WHERE order_id=? AND user_id=?", (o["id"], buyer["id"]))
check("archived longer than retention -> leaves buyer's view only", o["id"] not in [r["id"] for r in orders.history(b, "all")] and o["id"] in [r["id"] for r in orders.history(b, "stats")]
      and o["id"] in [r["id"] for r in orders.history(seller, "all")] and db.fetch_one("SELECT 1 x FROM orders WHERE id=?", (o["id"],)))
orders.set_retention(b, {"days": 90})
check("retention setting is saved", user_repo.get_by_id(buyer["id"])["history_days"] == 90)

# ---- avatar ----
a = uploads.save(buyer, png())
check("avatar accepts own upload", user_mgmt.update_profile(buyer, {"name": "Buy", "phone": "1", "location": "x", "avatar": a})["avatar"] == a)
check("avatar refuses someone else's upload", raises(lambda: user_mgmt.update_profile(buyer2, {"name": "B", "phone": "1", "location": "x", "avatar": a}), ValueError))

print("\nAll checks passed." if not fails else "\n%d FAILED: %s" % (len(fails), fails))
sys.exit(1 if fails else 0)
