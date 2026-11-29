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
