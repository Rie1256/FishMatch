# BACKEND
"""In-app notifications (bell) + unread message counts. Other modules call push(); the browser polls unread()."""
from database import db


def push(user_id, kind, actor, text, link="", merge=False):
    """Tell user_id something happened. Never notifies a person about their own action.
    merge=True: if an unread note of this kind+link already exists, refresh it instead of adding another (used for chat)."""
    actor_id = actor["id"] if isinstance(actor, dict) else actor
    if not user_id or user_id == actor_id:
        return
    if actor_id and db.fetch_one("SELECT 1 AS x FROM blocks WHERE (blocker_id=? AND blocked_id=?) OR (blocker_id=? AND blocked_id=?)",
                                 (user_id, actor_id, actor_id, user_id)):
        return  # blocked people never notify each other
    text = str(text)[:240]
    if merge:
        old = db.fetch_one("SELECT id FROM notifications WHERE user_id=? AND kind=? AND link=? AND is_read=0", (user_id, kind, link))
        if old:
            db.execute("DELETE FROM notifications WHERE id=?", (old["id"],))  # replaced by the fresh one below, so it counts as new
    elif kind in ("like", "comment_like"):  # one note per person per thing, however often they tap Like
        if db.fetch_one("SELECT 1 AS x FROM notifications WHERE user_id=? AND kind=? AND actor_id=? AND link=?", (user_id, kind, actor_id, link)):
            return
    db.execute("INSERT INTO notifications(user_id,kind,actor_id,text,link) VALUES(?,?,?,?,?)", (user_id, kind, actor_id, text, link))


def listing(user):
    rows = db.fetch_all(
        "SELECT n.id, n.kind, n.text, n.link, n.is_read, n.created_at, u.name AS actor_name, u.avatar AS actor_avatar "
        "FROM notifications n LEFT JOIN users u ON u.id=n.actor_id WHERE n.user_id=? ORDER BY n.id DESC LIMIT 60", (user["id"],))
    return {"items": rows, "unread": sum(1 for r in rows if not r["is_read"])}


def unread(user):
    n = db.fetch_one("SELECT COUNT(*) AS n, MAX(id) AS last FROM notifications WHERE user_id=? AND is_read=0", (user["id"],))
    m = db.fetch_one("SELECT COUNT(*) AS n FROM messages m JOIN orders o ON o.id=m.order_id "
                     "WHERE (o.buyer_id=? OR o.seller_id=?) AND m.sender_id!=? AND m.read_at IS NULL", (user["id"],) * 3)
    dm = db.fetch_one("SELECT COUNT(*) AS n FROM dms WHERE receiver_id=? AND read_at IS NULL", (user["id"],))
    latest = db.fetch_one("SELECT id, text, link FROM notifications WHERE user_id=? AND is_read=0 ORDER BY id DESC LIMIT 1", (user["id"],))
    return {"notifications": n["n"], "messages": m["n"] + dm["n"], "latest": latest}


def mark_read(user, d):
    if d.get("all"):
        db.execute("UPDATE notifications SET is_read=1 WHERE user_id=?", (user["id"],))
        return {"ok": True}
    try:
        nid = int(d.get("id"))
    except (TypeError, ValueError):
        raise ValueError("Invalid notification.")
    db.execute("UPDATE notifications SET is_read=1 WHERE id=? AND user_id=?", (nid, user["id"]))
    return {"ok": True}


def delete(user, nid):
    db.execute("DELETE FROM notifications WHERE id=? AND user_id=?", (int(nid), user["id"]))
    return {"ok": True}
