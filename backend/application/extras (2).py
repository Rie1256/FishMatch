# BACKEND
"""Pickup/delivery schedule, proof of payment, following sellers, price guide and listing expiry."""
import time

from application import auth, messenger, notifications, uploads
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
    s = db.fetch_one("SELECT banned, is_admin FROM users WHERE id=?", (sid,))
    if user.get("is_admin") or sid == user["id"] or not s or s["banned"] or s["is_admin"] or messenger.is_blocked(user["id"], sid):
        raise ValueError("You cannot follow this account.")
    had = is_following(user, sid)
    if had:
        db.execute("DELETE FROM follows WHERE user_id=? AND seller_id=?", (user["id"], sid))
    else:
        db.execute("INSERT OR IGNORE INTO follows(user_id,seller_id) VALUES(?,?)", (user["id"], sid))
        notifications.push(sid, "order", user, "%s started following you." % user["name"], "#/seller/%d" % user["id"])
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


def follow_counts(sid):
    n = lambda col: db.fetch_one("SELECT COUNT(*) AS n FROM follows WHERE %s=?" % col, (int(sid),))["n"]
    return {"followers": n("seller_id"), "following_n": n("user_id")}


# Online status is kept in memory only, so it never triggers a database backup.
ONLINE_SECONDS = 90
_SEEN = {}


def online(user):
    """Called by every open page every 30 seconds: marks this user as here and lists who else is."""
    now = time.time()
    _SEEN[user["id"]] = now
    hidden = set(r["id"] for r in db.fetch_all("SELECT id FROM users WHERE show_online=0 OR banned=1"))
    me = db.fetch_one("SELECT show_online FROM users WHERE id=?", (user["id"],))
    hidden |= blocked_ids(user["id"])
    seen = {i: t for i, t in list(_SEEN.items()) if i not in hidden}
    return {"ids": [i for i, t in seen.items() if now - t < ONLINE_SECONDS],
            "seen": {i: int((now - t) // 60) for i, t in seen.items()},  # minutes since last seen
            "show": bool(me["show_online"])}


def set_online_visible(user, d):
    db.execute("UPDATE users SET show_online=? WHERE id=?", (1 if d.get("on") else 0, user["id"]))
    return online(user)


def blocked_ids(uid):
    """Everyone this person blocked, plus everyone who blocked them."""
    return set(r["i"] for r in db.fetch_all("SELECT blocked_id AS i FROM blocks WHERE blocker_id=? UNION SELECT blocker_id FROM blocks WHERE blocked_id=?", (uid, uid)))


def block(user, uid):
    uid = int(uid)
    t = db.fetch_one("SELECT is_admin FROM users WHERE id=?", (uid,))
    if user.get("is_admin") or uid == user["id"] or not t or t["is_admin"]:
        raise ValueError("You cannot block this account.")
    if db.fetch_one("SELECT 1 AS x FROM blocks WHERE blocker_id=? AND blocked_id=?", (user["id"], uid)):
        db.execute("DELETE FROM blocks WHERE blocker_id=? AND blocked_id=?", (user["id"], uid))
        return {"blocked": False}
    db.transaction([("INSERT OR IGNORE INTO blocks(blocker_id,blocked_id) VALUES(?,?)", (user["id"], uid)),
                    ("DELETE FROM follows WHERE (user_id=? AND seller_id=?) OR (user_id=? AND seller_id=?)", (user["id"], uid, uid, user["id"]))])
    return {"blocked": True}


def profile_flags(user, sid):
    sid = int(sid)
    if db.fetch_one("SELECT 1 AS x FROM blocks WHERE blocker_id=? AND blocked_id=?", (sid, user["id"])):
        raise LookupError("Profile not found.")
    return {"following": is_following(user, sid), "can_dm": messenger.can_dm(user, sid),
            "blocked": bool(db.fetch_one("SELECT 1 AS x FROM blocks WHERE blocker_id=? AND blocked_id=?", (user["id"], sid)))}


_PERSON = "SELECT u.id, u.name, u.avatar, u.role, u.location, u.verified FROM users u "


def _visible(user, rows):
    hide = blocked_ids(user["id"])
    return [r for r in rows if r["id"] not in hide]


def follow_lists(user, sid):
    sid = int(sid)
    q = lambda join, col: _visible(user, db.fetch_all(
        _PERSON + "JOIN follows f ON f.%s=u.id WHERE f.%s=? AND u.banned=0 ORDER BY u.name LIMIT 500" % (join, col), (sid,)))
    return {"followers": q("user_id", "seller_id"), "following": q("seller_id", "user_id")}


def people(user, text):
    like = "%" + str(text or "").strip().lower()[:60] + "%"
    return _visible(user, db.fetch_all(
        _PERSON + "WHERE u.banned=0 AND u.is_admin=0 AND u.id!=? AND (LOWER(u.name) LIKE ? OR LOWER(u.location) LIKE ?) "
        "ORDER BY u.verified DESC, u.name LIMIT 50", (user["id"], like, like)))


def save_post(user, pid):
    pid = int(pid)
    if not db.fetch_one("SELECT 1 AS x FROM posts WHERE id=?", (pid,)):
        raise LookupError("Post not found.")
    if db.fetch_one("SELECT 1 AS x FROM saved WHERE user_id=? AND post_id=?", (user["id"], pid)):
        db.execute("DELETE FROM saved WHERE user_id=? AND post_id=?", (user["id"], pid))
        return {"saved": False}
    db.execute("INSERT OR IGNORE INTO saved(user_id,post_id) VALUES(?,?)", (user["id"], pid))
    return {"saved": True}


def announce(user, d):
    if not user.get("is_admin"):
        raise auth.Forbidden("Admins only.")
    text = str(d.get("text") or "").strip()
    if not 3 <= len(text) <= 220:
        raise ValueError("Write an announcement of 3 to 220 characters.")
    n = db.fetch_one("SELECT COUNT(*) AS n FROM users WHERE is_admin=0 AND banned=0")["n"]
    db.execute("INSERT INTO notifications(user_id,kind,actor_id,text,link) "
               "SELECT id,'announce',?,?,'#/notifications' FROM users WHERE is_admin=0 AND banned=0", (user["id"], "Announcement: " + text))
    return {"sent": n}


def check_can_buy(user, listing_id):
    try:
        lid = int(listing_id)
    except (TypeError, ValueError):
        return
    l = db.fetch_one("SELECT owner_id FROM fish_listings WHERE id=?", (lid,))
    if l and messenger.is_blocked(user["id"], l["owner_id"]):
        raise ValueError("You cannot order from this account.")


def tell_admins(user, uid):
    t = db.fetch_one("SELECT name FROM users WHERE id=?", (int(uid),))
    for r in db.fetch_all("SELECT id FROM users WHERE is_admin=1"):
        notifications.push(r["id"], "order_cancel", user, "%s reported %s." % (user["name"], t["name"]), "#/activity")
