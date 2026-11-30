# BACKEND
"""Private buyer-seller messages. One conversation per order; only that order's buyer and seller can read or write it."""
import re

from database import db
from application import notifications, uploads

MAX_LEN = 1000
_PHOTO = re.compile(r"^/uploads/[a-f0-9]{32}\.(jpg|png|webp)$")


def _order(user, oid):
    try:
        oid = int(oid)
    except (TypeError, ValueError):
        raise LookupError("Conversation not found.")
    o = db.fetch_one("SELECT * FROM orders WHERE id=?", (oid,))
    if not o or user["id"] not in (o["buyer_id"], o["seller_id"]):
        raise LookupError("Conversation not found.")  # same answer whether it exists or not: nothing leaks to outsiders
    return o


def _other(user, o):
    oid = o["seller_id"] if user["id"] == o["buyer_id"] else o["buyer_id"]
    return db.fetch_one("SELECT id,name,avatar,role FROM users WHERE id=?", (oid,))


def conversations(user):
    col = "buyer_id" if user["role"] == "buyer" else "seller_id"
    other = "seller_id" if user["role"] == "buyer" else "buyer_id"
    rows = db.fetch_all(
        "SELECT o.id AS order_id, o.species, o.quantity_kg, o.status, o.created_at, u.id AS other_id, u.name AS other_name, u.avatar AS other_avatar, "
        "(SELECT body FROM messages m WHERE m.order_id=o.id ORDER BY m.id DESC LIMIT 1) AS last_body, "
        "(SELECT created_at FROM messages m WHERE m.order_id=o.id ORDER BY m.id DESC LIMIT 1) AS last_at, "
        "(SELECT COUNT(*) FROM messages m WHERE m.order_id=o.id) AS n, "
        "(SELECT COUNT(*) FROM messages m WHERE m.order_id=o.id AND m.sender_id!=? AND m.read_at IS NULL) AS unread "
        "FROM orders o JOIN users u ON u.id=o.%s WHERE o.%s=? ORDER BY COALESCE(last_at, o.created_at) DESC, o.id DESC LIMIT 200" % (other, col),
        (user["id"], user["id"]))
    for r in rows:
        if _PHOTO.match(r["last_body"] or ""):
            r["last_body"] = "📷 Photo"
    return rows


def thread(user, oid, after=0):
    o = _order(user, oid)
    try:
        after = int(after or 0)
    except ValueError:
        after = 0
    db.execute("UPDATE messages SET read_at=datetime('now') WHERE order_id=? AND sender_id!=? AND read_at IS NULL", (o["id"], user["id"]))
    db.execute("UPDATE notifications SET is_read=1 WHERE user_id=? AND kind='message' AND link=?", (user["id"], "#/chat/%d" % o["id"]))
    msgs = db.fetch_all("SELECT id, sender_id, body, created_at FROM messages WHERE order_id=? AND id>? ORDER BY id LIMIT 500", (o["id"], after))
    return {"order": {"id": o["id"], "species": o["species"], "quantity_kg": o["quantity_kg"], "status": o["status"]},
            "other": _other(user, o), "me": user["id"], "messages": msgs}


def send(user, oid, d):
    o = _order(user, oid)
    body = str(d.get("body") or "").strip()
    if not body:
        raise ValueError("Type a message first.")
    photo = bool(_PHOTO.match(body))
    if photo and not uploads.owned(user["id"], body):
        raise ValueError("Upload the photo again.")
    if is_blocked(user["id"], _other(user, o)["id"]):
        raise ValueError("You cannot message this account.")
    if len(body) > MAX_LEN:
        raise ValueError("That message is too long (max %d characters)." % MAX_LEN)
    if db.fetch_one("SELECT COUNT(*) AS n FROM messages WHERE sender_id=? AND created_at > datetime('now','-1 minute')", (user["id"],))["n"] >= 30:
        raise ValueError("You are sending messages too fast. Wait a moment.")
    mid = db.execute("INSERT INTO messages(order_id,sender_id,body) VALUES(?,?,?)", (o["id"], user["id"], body))
    other = _other(user, o)
    if photo:
        body = "📷 Photo"
    notifications.push(other["id"], "message", user, "%s: %s" % (user["name"], body if len(body) <= 70 else body[:67] + "..."), "#/chat/%d" % o["id"], merge=True)
    return db.fetch_one("SELECT id, sender_id, body, created_at FROM messages WHERE id=?", (mid,))


# Direct messages: only between two people who follow each other.
def is_blocked(a, b):
    return bool(db.fetch_one("SELECT 1 AS x FROM blocks WHERE (blocker_id=? AND blocked_id=?) OR (blocker_id=? AND blocked_id=?)", (a, b, b, a)))


def can_dm(user, uid):
    uid = int(uid)
    both = db.fetch_one("SELECT COUNT(*) AS n FROM follows WHERE (user_id=? AND seller_id=?) OR (user_id=? AND seller_id=?)",
                        (user["id"], uid, uid, user["id"]))["n"]
    return uid != user["id"] and both == 2 and not is_blocked(user["id"], uid)


def _person(user, uid):
    u = db.fetch_one("SELECT id,name,avatar,role,banned FROM users WHERE id=?", (int(uid),))
    talked = u and db.fetch_one("SELECT 1 AS x FROM dms WHERE (sender_id=? AND receiver_id=?) OR (sender_id=? AND receiver_id=?)",
                                (user["id"], u["id"], u["id"], user["id"]))
    if not u or u["banned"] or u["id"] == user["id"] or not (talked or can_dm(user, u["id"])):
        raise LookupError("Conversation not found.")
    u.pop("banned")
    return u


def dm_list(user):
    me = user["id"]
    rows = db.fetch_all("SELECT m.*, u.id AS other_id, u.name AS other_name, u.avatar AS other_avatar FROM dms m "
                        "JOIN users u ON u.id = CASE WHEN m.sender_id=? THEN m.receiver_id ELSE m.sender_id END "
                        "WHERE (m.sender_id=? OR m.receiver_id=?) AND u.banned=0 ORDER BY m.id DESC LIMIT 1000", (me, me, me))
    out = {}
    for r in rows:
        c = out.setdefault(r["other_id"], {"other_id": r["other_id"], "other_name": r["other_name"], "other_avatar": r["other_avatar"],
                                           "last_body": "📷 Photo" if _PHOTO.match(r["body"]) else r["body"], "last_at": r["created_at"], "unread": 0})
        if r["receiver_id"] == me and not r["read_at"]:
            c["unread"] += 1
    return list(out.values())


def dm_thread(user, uid, after=0):
    other = _person(user, uid)
    try:
        after = int(after or 0)
    except ValueError:
        after = 0
    db.execute("UPDATE dms SET read_at=datetime('now') WHERE receiver_id=? AND sender_id=? AND read_at IS NULL", (user["id"], other["id"]))
    db.execute("UPDATE notifications SET is_read=1 WHERE user_id=? AND kind='message' AND link=? AND is_read=0", (user["id"], "#/dm/%d" % other["id"]))
    msgs = db.fetch_all("SELECT id, sender_id, body, created_at FROM dms WHERE ((sender_id=? AND receiver_id=?) OR (sender_id=? AND receiver_id=?)) "
                        "AND id>? ORDER BY id DESC LIMIT 500", (user["id"], other["id"], other["id"], user["id"], after))
    return {"other": other, "me": user["id"], "can_send": can_dm(user, other["id"]), "messages": msgs[::-1]}


def dm_send(user, uid, d):
    other = _person(user, uid)
    if not can_dm(user, other["id"]):
        raise ValueError("You can only message each other while you both follow one another.")
    body = str(d.get("body") or "").strip()
    if not body:
        raise ValueError("Type a message first.")
    photo = bool(_PHOTO.match(body))
    if photo and not uploads.owned(user["id"], body):
        raise ValueError("Upload the photo again.")
    if len(body) > MAX_LEN:
        raise ValueError("That message is too long (max %d characters)." % MAX_LEN)
    if db.fetch_one("SELECT COUNT(*) AS n FROM dms WHERE sender_id=? AND created_at > datetime('now','-1 minute')", (user["id"],))["n"] >= 30:
        raise ValueError("You are sending messages too fast. Wait a moment.")
    mid = db.execute("INSERT INTO dms(sender_id,receiver_id,body) VALUES(?,?,?)", (user["id"], other["id"], body))
    text = "📷 Photo" if photo else (body if len(body) <= 70 else body[:67] + "...")
    notifications.push(other["id"], "message", user, "%s: %s" % (user["name"], text), "#/dm/%d" % user["id"], merge=True)
    return db.fetch_one("SELECT id, sender_id, body, created_at FROM dms WHERE id=?", (mid,))
