# BACKEND
"""Facebook-style posts: one post can hold many fish (each with its own kg and price), plus likes, comments and replies."""
from application import auth, extras, fish_mgmt, matching, notifications
from database import db

MAX_ITEMS = 200      # only a safety net against broken requests; nobody posts this many
PAGE = 8
MAX_COMMENT = 500


def _int(v, what):
    try:
        return int(v)
    except (TypeError, ValueError):
        raise ValueError("Invalid %s." % what)


def _post(pid):
    p = db.fetch_one("SELECT p.*, u.banned FROM posts p JOIN users u ON u.id=p.owner_id WHERE p.id=?", (_int(pid, "post"),))
    if not p or p["banned"]:
        raise LookupError("Post not found.")
    return p


def feed(user, q=None):
    """Newest posts first. Everyone (buyers and fisherfolk) sees every seller's posts. Filters apply to the fish inside a post."""
    q = q or {}
    where, args = ["u.banned=0"], []
    where.append("p.owner_id NOT IN (SELECT blocked_id FROM blocks WHERE blocker_id=? UNION SELECT blocker_id FROM blocks WHERE blocked_id=?)")
    args += [user["id"], user["id"]]
    if q.get("saved"):
        where.append("p.id IN (SELECT post_id FROM saved WHERE user_id=?)"); args.append(user["id"])
    item = ["l.post_id=p.id", "l.status!='removed'"]
    iargs = []
    if q.get("q"):
        item.append("LOWER(l.species) LIKE ?"); iargs.append("%" + str(q["q"]).lower()[:40] + "%")
    if q.get("loc"):
        item.append("LOWER(l.location) LIKE ?"); iargs.append("%" + str(q["loc"]).lower()[:80] + "%")
    if q.get("maxp"):
        try:
            item.append("l.price_per_kg<=?"); iargs.append(float(q["maxp"]))
        except ValueError:
            pass
    item.append("(l.owner_id=? OR " + extras.FRESH_SQL.format("l.").replace("%", "%%") + ")")  # expired: only the owner sees it
    iargs.append(user["id"])
    where.append("EXISTS(SELECT 1 FROM fish_listings l WHERE %s)" % " AND ".join(item).replace("%%", "%")); args += iargs
    if q.get("before"):
        where.append("p.id<?"); args.append(_int(q["before"], "page"))
    if q.get("seller"):
        where.append("p.owner_id=?"); args.append(_int(q["seller"], "seller"))
    rows = db.fetch_all(
        "SELECT p.id, p.owner_id, p.caption, p.created_at, u.name AS owner_name, u.avatar AS owner_avatar, u.location AS owner_location, u.verified AS owner_verified, "
        "(SELECT ROUND(AVG(rating),1) FROM reviews WHERE seller_id=p.owner_id) AS owner_rating, "
        "(SELECT COUNT(*) FROM reviews WHERE seller_id=p.owner_id) AS owner_reviews, "
        "(SELECT COUNT(*) FROM likes WHERE target_type='post' AND target_id=p.id) AS likes, "
        "(SELECT COUNT(*) FROM likes WHERE target_type='post' AND target_id=p.id AND user_id=?) AS liked, "
        "(SELECT COUNT(*) FROM post_comments WHERE post_id=p.id) AS comments, "
        "(SELECT COUNT(*) FROM saved WHERE post_id=p.id AND user_id=?) AS saved "
        "FROM posts p JOIN users u ON u.id=p.owner_id WHERE %s ORDER BY p.id DESC LIMIT %d" % (" AND ".join(where), PAGE + 1),
        [user["id"], user["id"]] + args)
    more = len(rows) > PAGE
    rows = rows[:PAGE]
    if rows:
        ids = [r["id"] for r in rows]
        items = db.fetch_all("SELECT * FROM fish_listings WHERE status!='removed' AND post_id IN (%s) AND (owner_id=? OR " % ",".join("?" * len(ids))
                             + extras.FRESH_SQL.format("") + ") ORDER BY id", ids + [user["id"]])
        by = {}
        for l in items:
            by.setdefault(l["post_id"], []).append(fish_mgmt._public(l))
        for r in rows:
            r["liked"] = bool(r["liked"])
            r["saved"] = bool(r["saved"])
            r["items"] = by.get(r["id"], [])
            r["mine"] = r["owner_id"] == user["id"]
    return {"posts": rows, "more": more}


def create(user, d):
    auth.require_role(user, "fisherfolk")
    items = d.get("items")
    if not isinstance(items, list) or not items:
        raise ValueError("Add at least one fish to your post.")
    if len(items) > MAX_ITEMS:
        raise ValueError("That is too many fish in one post. Split it into two posts.")
    caption = str(d.get("caption") or "").strip()[:500]
    cleaned = []
    for n, it in enumerate(items, 1):
        if not isinstance(it, dict):
            raise ValueError("Fish #%d is not valid." % n)
        it = dict(it)
        it["location"] = it.get("location") or d.get("location")
        it["delivery"] = it.get("delivery") or d.get("delivery") or "pickup"
        try:
            c = fish_mgmt._clean(it)
            ph = fish_mgmt._photos(user, it) or []
        except ValueError as e:
            raise ValueError("Fish #%d (%s): %s" % (n, str(it.get("species") or "no name")[:30], e))
        c["photos"], c["photo"] = fish_mgmt.json.dumps(ph), (ph[0] if ph else "")
        cleaned.append(c)
    pid = db.execute("INSERT INTO posts(owner_id, caption) VALUES(?,?)", (user["id"], caption))
    for c in cleaned:
        fish_mgmt.fish_repo.set_post(fish_mgmt.fish_repo.create(user["id"], c), pid)
    matching.rematch_all()
    extras.tell_followers(user, pid)
    return {"id": pid, "items": len(cleaned)}


def delete(user, pid):
    p = _post(pid)
    if p["owner_id"] != user["id"] and not user.get("is_admin"):
        raise auth.Forbidden("That post belongs to another account.")
    ids = [r["id"] for r in db.fetch_all("SELECT id FROM post_comments WHERE post_id=?", (p["id"],))]
    ops = [("DELETE FROM likes WHERE target_type='comment' AND target_id=?", (i,)) for i in ids]
    ops += [("DELETE FROM likes WHERE target_type='post' AND target_id=?", (p["id"],)),
            ("DELETE FROM fish_listings WHERE post_id=?", (p["id"],)),
            ("DELETE FROM posts WHERE id=?", (p["id"],))]
    db.transaction(ops)
    return {"ok": True}


def comments(user, pid):
    p = _post(pid)
    rows = db.fetch_all(
        "SELECT c.id, c.parent_id, c.body, c.created_at, c.user_id, u.name, u.avatar, u.role, "
        "(SELECT COUNT(*) FROM likes WHERE target_type='comment' AND target_id=c.id) AS likes, "
        "(SELECT COUNT(*) FROM likes WHERE target_type='comment' AND target_id=c.id AND user_id=?) AS liked "
        "FROM post_comments c JOIN users u ON u.id=c.user_id WHERE c.post_id=? ORDER BY c.id LIMIT 500", (user["id"], p["id"]))
    for r in rows:
        r["liked"] = bool(r["liked"])
        r["can_delete"] = r["user_id"] == user["id"] or p["owner_id"] == user["id"] or bool(user.get("is_admin"))
        r["is_owner"] = r["user_id"] == p["owner_id"]
    return rows


def add_comment(user, pid, d):
    p = _post(pid)
    if db.fetch_one("SELECT 1 AS x FROM blocks WHERE (blocker_id=? AND blocked_id=?) OR (blocker_id=? AND blocked_id=?)",
                    (user["id"], p["owner_id"], p["owner_id"], user["id"])):
        raise ValueError("You cannot comment on this post.")
    body = str(d.get("body") or "").strip()
    if not body:
        raise ValueError("Write something first.")
    if len(body) > MAX_COMMENT:
        raise ValueError("Your comment is too long (max %d characters)." % MAX_COMMENT)
    if db.fetch_one("SELECT COUNT(*) AS n FROM post_comments WHERE user_id=? AND created_at > datetime('now','-1 minute')", (user["id"],))["n"] >= 20:
        raise ValueError("You are commenting too fast. Wait a moment.")
    parent = None
    if d.get("parent_id"):
        parent = db.fetch_one("SELECT * FROM post_comments WHERE id=? AND post_id=?", (_int(d["parent_id"], "comment"), p["id"]))
        if not parent:
            raise LookupError("The comment you are replying to was deleted.")
        while parent["parent_id"]:  # replies stay one level deep, like Facebook
            parent = db.fetch_one("SELECT * FROM post_comments WHERE id=?", (parent["parent_id"],)) or parent
            if not parent["parent_id"]:
                break
    cid = db.execute("INSERT INTO post_comments(post_id,user_id,parent_id,body) VALUES(?,?,?,?)", (p["id"], user["id"], parent["id"] if parent else None, body))
    link = "#/viewpost/%d" % p["id"]
    snippet = body if len(body) <= 60 else body[:57] + "..."
    told = set()
    if parent:
        notifications.push(parent["user_id"], "reply", user, "%s replied to your comment: %s" % (user["name"], snippet), link)
        told.add(parent["user_id"])
    if p["owner_id"] not in told:
        notifications.push(p["owner_id"], "comment", user, "%s commented on your post: %s" % (user["name"], snippet), link)
    return {"id": cid}


def delete_comment(user, cid):
    c = db.fetch_one("SELECT c.*, p.owner_id FROM post_comments c JOIN posts p ON p.id=c.post_id WHERE c.id=?", (_int(cid, "comment"),))
    if not c:
        raise LookupError("Comment not found.")
    if user["id"] not in (c["user_id"], c["owner_id"]) and not user.get("is_admin"):
        raise auth.Forbidden("You cannot delete this comment.")
    ids = [c["id"]] + [r["id"] for r in db.fetch_all("SELECT id FROM post_comments WHERE parent_id=?", (c["id"],))]
    ops = []
    for i in ids:
        ops += [("DELETE FROM likes WHERE target_type='comment' AND target_id=?", (i,)), ("DELETE FROM post_comments WHERE id=?", (i,))]
    db.transaction(ops)
    return {"ok": True}


def toggle_like(user, d):
    kind, tid = str(d.get("type") or ""), _int(d.get("id"), "item")
    if kind == "post":
        p = _post(tid)
        owner, link, label = p["owner_id"], "#/viewpost/%d" % p["id"], "your post"
    elif kind == "comment":
        c = db.fetch_one("SELECT * FROM post_comments WHERE id=?", (tid,))
        if not c:
            raise LookupError("Comment not found.")
        owner, link, label = c["user_id"], "#/viewpost/%d" % c["post_id"], "your comment"
    else:
        raise ValueError("Invalid like.")
    had = db.fetch_one("SELECT 1 AS x FROM likes WHERE user_id=? AND target_type=? AND target_id=?", (user["id"], kind, tid))
    if had:
        db.execute("DELETE FROM likes WHERE user_id=? AND target_type=? AND target_id=?", (user["id"], kind, tid))
    else:
        db.execute("INSERT OR IGNORE INTO likes(user_id,target_type,target_id) VALUES(?,?,?)", (user["id"], kind, tid))
        notifications.push(owner, "like" if kind == "post" else "comment_like", user, "%s liked %s" % (user["name"], label), link)
    n = db.fetch_one("SELECT COUNT(*) AS n FROM likes WHERE target_type=? AND target_id=?", (kind, tid))["n"]
    return {"liked": not had, "count": n}


def one(user, pid):
    """A single post (opened from a notification)."""
    p = _post(pid)
    out = feed(user, {"seller": p["owner_id"], "before": p["id"] + 1})["posts"]
    for r in out:
        if r["id"] == p["id"]:
            return r
    raise LookupError("Post not found.")
