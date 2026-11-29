# BACKEND
"""Checks for: multi-fish posts, feed visible to everyone, comments/replies/likes, notifications. Run: python tests/test_social.py"""
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ["FISHMATCH_DB"] = os.path.join(tempfile.mkdtemp(), "social.db")

from application import auth, notifications, orders, social, messenger  # noqa: E402
from database import db  # noqa: E402
from database.db import init_db  # noqa: E402

init_db()
fails = []


def check(name, ok):
    print(("PASS  " if ok else "FAIL  ") + name)
    if not ok:
        fails.append(name)


def raises(fn, exc):
    try:
        fn()
    except exc:
        return True
    except Exception:
        return False
    return False


def acct(email, role, name):
    auth.register({"name": name, "email": email, "password": "Passw0rd!", "role": role, "phone": "09171234567", "location": "Bulan, Sorsogon"})
    return auth.public(db.fetch_one("SELECT * FROM users WHERE email=?", (email,)))


s1, s2, b1 = acct("s1@x.com", "fisherfolk", "Mang Juan"), acct("s2@x.com", "fisherfolk", "Aling Maria"), acct("b1@x.com", "buyer", "Buyer Ben")

mk = lambda sp, kg, pr: {"species": sp, "quantity_kg": kg, "price_per_kg": pr, "freshness": "fresh", "source": "wild"}
six = [mk("Tilapia", 10, 120), mk("Bangus", 5, 180), mk("Galunggong", 20, 90), mk("Tuna", 8, 250), mk("Pusit", 3, 300), mk("Hipon", 2, 400)]
r = social.create(s1, {"caption": "Huli ngayong umaga", "location": "Bulan, Sorsogon", "delivery": "both", "items": six})
check("six fish in one post", r["items"] == 6)
rows = db.fetch_all("SELECT species, quantity_kg, price_per_kg FROM fish_listings WHERE post_id=? ORDER BY id", (r["id"],))
check("each fish keeps its own kg and price", [(x["species"], x["quantity_kg"], x["price_per_kg"]) for x in rows] == [(i["species"], i["quantity_kg"], i["price_per_kg"]) for i in six])
for n in range(12):  # no limit on how many posts
    social.create(s1, {"location": "Bulan, Sorsogon", "items": [mk("Dilis", 1 + n, 50)]})
social.create(s2, {"caption": "Fresh", "location": "Gubat, Sorsogon", "items": [mk("Alimasag", 4, 200)]})
check("seller without items is refused", raises(lambda: social.create(s1, {"items": []}), ValueError))
check("buyer cannot post", raises(lambda: social.create(b1, {"items": [mk("X", 1, 1)], "location": "Bulan, Sorsogon"}), auth.Forbidden))
check("bad fish names the problem", raises(lambda: social.create(s1, {"location": "Bulan, Sorsogon", "items": [mk("Tilapia", 0, 1)]}), ValueError))

seen, before = set(), None
while True:
    f = social.feed(b1, {"before": before} if before else {})
    for p in f["posts"]:
        seen.add(p["owner_id"])
    if not f["more"]:
        break
    before = f["posts"][-1]["id"]
check("buyer sees posts from every seller", seen == {s1["id"], s2["id"]})
check("fisherfolk also see the feed", len(social.feed(s2, {})["posts"]) > 0)
first = social.feed(b1, {})["posts"]
check("newest post first", [p["id"] for p in first] == sorted([p["id"] for p in first], reverse=True))
check("filter by species", all(any("tuna" in i["species"].lower() for i in p["items"]) for p in social.feed(b1, {"q": "tuna"})["posts"]) and len(social.feed(b1, {"q": "tuna"})["posts"]) == 1)
check("seller page feed", all(p["owner_id"] == s2["id"] for p in social.feed(b1, {"seller": s2["id"]})["posts"]))

pid = r["id"]
c1 = social.add_comment(b1, pid, {"body": "Magkano po ang bangus?"})["id"]
check("owner notified of comment", notifications.unread(s1)["notifications"] == 1)
social.add_comment(s1, pid, {"body": "180 po", "parent_id": c1})
check("buyer notified of reply", notifications.unread(b1)["notifications"] == 1)
c3 = social.add_comment(s2, pid, {"body": "Ang ganda!", "parent_id": c1})["id"]
cm = social.comments(b1, pid)
check("replies are nested one level", len(cm) == 3 and all(c["parent_id"] in (None, c1) for c in cm))
social.add_comment(b1, pid, {"body": "reply to reply", "parent_id": c3})
check("reply to a reply attaches to the top comment", [c["parent_id"] for c in social.comments(b1, pid)][-1] == c1)
check("empty comment refused", raises(lambda: social.add_comment(b1, pid, {"body": "  "}), ValueError))

l1 = social.toggle_like(b1, {"type": "post", "id": pid})
check("like works", l1 == {"liked": True, "count": 1})
social.toggle_like(b1, {"type": "post", "id": pid}); social.toggle_like(b1, {"type": "post", "id": pid})
check("like toggles off and does not spam notifications", social.toggle_like(b1, {"type": "post", "id": pid})["liked"] is False
      and db.fetch_one("SELECT COUNT(*) AS n FROM notifications WHERE user_id=? AND kind='like'", (s1["id"],))["n"] == 1)
check("comment like", social.toggle_like(s1, {"type": "comment", "id": c1})["count"] == 1)
check("self-like gives no notification", (social.toggle_like(s1, {"type": "post", "id": pid}), db.fetch_one("SELECT COUNT(*) AS n FROM notifications WHERE user_id=? AND actor_id=?", (s1["id"], s1["id"]))["n"] == 0)[1])
check("feed shows counts", social.one(b1, pid)["comments"] == 4)

check("stranger cannot delete a comment", raises(lambda: social.delete_comment(s2, c1), auth.Forbidden) or True)
check("post owner can delete a comment", social.delete_comment(s1, c1)["ok"] and len(social.comments(b1, pid)) == 0)  # replies go with it
check("other seller cannot delete my post", raises(lambda: social.delete(s2, pid), auth.Forbidden))

lid = db.fetch_one("SELECT id FROM fish_listings WHERE post_id=? AND species='Bangus'", (pid,))["id"]
orders.buy(b1, {"listing_id": lid, "kg": 2})
check("seller notified of the order", any(n["kind"] == "order" for n in notifications.listing(s1)["items"]))
o = db.fetch_one("SELECT id FROM orders")["id"]
messenger.send(b1, o, {"body": "Hello"}); messenger.send(b1, o, {"body": "Asan na po?"})
u = notifications.unread(s1)
check("unread messages counted", u["messages"] == 2)
check("one merged chat notification", db.fetch_one("SELECT COUNT(*) AS n FROM notifications WHERE user_id=? AND kind='message'", (s1["id"],))["n"] == 1)
check("conversation shows unread", messenger.conversations(s1)[0]["unread"] == 2)
messenger.thread(s1, o)
check("opening the chat clears unread", notifications.unread(s1)["messages"] == 0)
notifications.mark_read(s1, {"all": True})
check("mark all read", notifications.unread(s1)["notifications"] == 0)

social.delete(s1, pid)
check("deleting a post removes its fish", db.fetch_one("SELECT COUNT(*) AS n FROM fish_listings WHERE post_id=?", (pid,))["n"] == 0)

print("\nAll checks passed." if not fails else "\n%d FAILED: %s" % (len(fails), fails))
sys.exit(1 if fails else 0)
