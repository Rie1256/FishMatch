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


# One conversation per person (like a normal messenger). It joins the order chats and the direct messages.
def _order_with(a, b):
    return db.fetch_one("SELECT id FROM orders WHERE (buyer_id=? AND seller_id=?) OR (buyer_id=? AND seller_id=?) LIMIT 1", (a, b, b, a))


def _cleared(uid, other):
    return db.fetch_one("SELECT msg_id, dm_id FROM chat_cleared WHERE user_id=? AND other_id=?", (uid, other)) or {"msg_id": 0, "dm_id": 0}


def _person(user, uid):
    try:
        uid = int(uid)
    except (TypeError, ValueError):
        raise LookupError("Conversation not found.")
    u = db.fetch_one("SELECT id,name,avatar,role,banned FROM users WHERE id=?", (uid,))
    me = user["id"]
    if not u or u["banned"] or uid == me or not (
            _order_with(me, uid) or can_dm(user, uid) or
            db.fetch_one("SELECT 1 AS x FROM dms WHERE (sender_id=? AND receiver_id=?) OR (sender_id=? AND receiver_id=?)", (me, uid, uid, me))):
        raise LookupError("Conversation not found.")
    u.pop("banned")
    return u


def _can_send(user, uid):
    return not is_blocked(user["id"], uid) and bool(can_dm(user, uid) or _order_with(user["id"], uid))


def _pair(me):
    """Every message to or from this person, from both places, as one list."""
    rows = db.fetch_all("SELECT 'm' AS src, m.id, m.sender_id, m.body, m.created_at, m.read_at, "
                        "CASE WHEN o.buyer_id=? THEN o.seller_id ELSE o.buyer_id END AS other_id "
                        "FROM messages m JOIN orders o ON o.id=m.order_id WHERE o.buyer_id=? OR o.seller_id=? ORDER BY m.id DESC LIMIT 2000", (me, me, me))
    rows += db.fetch_all("SELECT 'd' AS src, id, sender_id, body, created_at, read_at, "
                         "CASE WHEN sender_id=? THEN receiver_id ELSE sender_id END AS other_id "
                         "FROM dms WHERE sender_id=? OR receiver_id=? ORDER BY id DESC LIMIT 2000", (me, me, me))
    rows.sort(key=lambda r: (r["created_at"], r["src"], r["id"]))
    return rows


def chats(user):
    me = user["id"]
    gone = {r["other_id"]: r for r in db.fetch_all("SELECT * FROM chat_cleared WHERE user_id=?", (me,))}
    out = {}
    for o in db.fetch_all("SELECT CASE WHEN buyer_id=? THEN seller_id ELSE buyer_id END AS other_id, created_at FROM orders "
                          "WHERE buyer_id=? OR seller_id=? ORDER BY id", (me, me, me)):
        if o["other_id"] not in gone:
            out[o["other_id"]] = {"last_body": "", "last_at": o["created_at"], "mine": False, "unread": 0}
    for r in _pair(me):
        g = gone.get(r["other_id"])
        if g and r["id"] <= g["msg_id" if r["src"] == "m" else "dm_id"]:
            continue
        c = out.setdefault(r["other_id"], {"unread": 0})
        c.update(last_body="📷 Photo" if _PHOTO.match(r["body"]) else r["body"], last_at=r["created_at"], mine=r["sender_id"] == me)
        if r["sender_id"] != me and not r["read_at"]:
            c["unread"] += 1
    people = {u["id"]: u for u in db.fetch_all("SELECT id,name,avatar FROM users WHERE banned=0")}
    rows = [dict(c, other_id=i, name=people[i]["name"], avatar=people[i]["avatar"]) for i, c in out.items() if i in people]
    return sorted(rows, key=lambda c: c["last_at"], reverse=True)


def _item(r):
    return {"id": "%s%d" % (r["src"], r["id"]), "sender_id": r["sender_id"], "body": r["body"], "created_at": r["created_at"]}


def chat_thread(user, uid, after_m=0, after_d=0):
    other = _person(user, uid)
    me, uid = user["id"], other["id"]
    try:
        after = {"m": int(after_m or 0), "d": int(after_d or 0)}
    except ValueError:
        after = {"m": 0, "d": 0}
    g = _cleared(me, uid)
    after = {"m": max(after["m"], g["msg_id"]), "d": max(after["d"], g["dm_id"])}
    rows = [r for r in _pair(me) if r["other_id"] == uid and r["id"] > after[r["src"]]][-300:]
    if any(r["sender_id"] != me and not r["read_at"] for r in rows):
        db.execute("UPDATE dms SET read_at=datetime('now') WHERE receiver_id=? AND sender_id=? AND read_at IS NULL", (me, uid))
        db.execute("UPDATE messages SET read_at=datetime('now') WHERE sender_id=? AND read_at IS NULL AND order_id IN "
                   "(SELECT id FROM orders WHERE buyer_id=? OR seller_id=?)", (uid, me, me))
    db.execute("UPDATE notifications SET is_read=1 WHERE user_id=? AND is_read=0 AND (link=? OR (kind='message' AND link IN "
               "(SELECT '#/chat/' || id FROM orders WHERE buyer_id=? OR seller_id=?) AND actor_id=?))", (me, "#/dm/%d" % uid, uid, uid, uid))
    open_orders = db.fetch_all("SELECT id, species, quantity_kg, accepted, delivery, seller_id, method, address, landmark FROM orders WHERE status='reserved' "
                               "AND ((buyer_id=? AND seller_id=?) OR (buyer_id=? AND seller_id=?)) ORDER BY id DESC LIMIT 3", (me, uid, uid, me))
    return {"other": other, "me": me, "can_send": _can_send(user, uid), "orders": open_orders,
            "blocked": bool(db.fetch_one("SELECT 1 AS x FROM blocks WHERE blocker_id=? AND blocked_id=?", (me, uid))),
            "messages": [_item(r) for r in rows]}


def chat_send(user, uid, d):
    other = _person(user, uid)
    if not _can_send(user, other["id"]):
        raise ValueError("You cannot message this account. Follow each other or place an order first.")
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
    return _item(dict(db.fetch_one("SELECT id, sender_id, body, created_at FROM dms WHERE id=?", (mid,)), src="d"))


def chat_delete(user, uid):
    """Delete the conversation for this person only. The other person keeps their copy."""
    other = _person(user, uid)
    me, uid = user["id"], other["id"]
    rows = [r for r in _pair(me) if r["other_id"] == uid]
    last = {s: max([r["id"] for r in rows if r["src"] == s], default=0) for s in "md"}
    g = _cleared(me, uid)
    db.transaction([("INSERT OR REPLACE INTO chat_cleared(user_id,other_id,msg_id,dm_id) VALUES(?,?,?,?)",
                     (me, uid, max(last["m"], g["msg_id"]), max(last["d"], g["dm_id"]))),
                    ("UPDATE dms SET read_at=datetime('now') WHERE receiver_id=? AND sender_id=? AND read_at IS NULL", (me, uid)),
                    ("UPDATE messages SET read_at=datetime('now') WHERE sender_id=? AND read_at IS NULL AND order_id IN "
                     "(SELECT id FROM orders WHERE buyer_id=? OR seller_id=?)", (uid, me, me))])
    return {"ok": True}
