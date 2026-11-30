# BACKEND
"""Buying: reserves kg from a listing (atomically), keeps history, and lets either side cancel (kg goes back)."""
import math
from contextlib import closing
from application import auth, pricing
from database import db
from application import notifications

MAX_OPEN = 10  # a buyer can hold at most this many unfinished orders, so one fake account cannot lock up the market


def _int(v, what):
    try:
        return int(v)
    except (TypeError, ValueError):
        raise ValueError("Invalid %s." % what)


def buy(user, d):
    auth.require_role(user, "buyer")
    lid, kg = _int(d.get("listing_id"), "listing"), None
    try:
        kg = round(float(d.get("kg")), 2)
    except (TypeError, ValueError):
        raise ValueError("Enter how many kg you want to buy.")
    if not math.isfinite(kg) or kg <= 0 or kg > 100000:
        raise ValueError("Enter a valid number of kg.")
    method = str(d.get("method") or "pickup")
    if method not in ("pickup", "delivery"):
        raise ValueError("Choose pickup or delivery.")
    address = landmark = ""
    if method == "delivery":  # only this order's buyer and seller ever see the address
        address = " ".join(str(d.get("address") or "").split())
        landmark = " ".join(str(d.get("landmark") or "").split())
        if not 5 <= len(address) <= 150:
            raise ValueError("Enter your delivery address (street or zone, barangay, town).")
        if not 2 <= len(landmark) <= 100:
            raise ValueError("Enter a landmark so the seller can find you.")
    with closing(db.connect()) as c:
        l = c.execute("SELECT l.*, u.banned FROM fish_listings l JOIN users u ON u.id=l.owner_id WHERE l.id=?", (lid,)).fetchone()
        if not l or l["status"] != "active" or l["banned"]:
            raise LookupError("This fish is no longer available.")
        preps = pricing.prep_list(l["prep_options"])
        prep = str(d.get("prep") or "").strip().lower() or (preps[0] if len(preps) == 1 else "")
        if prep not in preps:
            raise ValueError("Choose how you want the fish prepared (%s)." % ", ".join(pricing.PREP[k] for k in preps))
        if kg < l["min_order_kg"]:
            raise ValueError("The minimum order is %g kg." % l["min_order_kg"])
        if c.execute("SELECT COUNT(*) FROM orders WHERE buyer_id=? AND status='reserved'", (user["id"],)).fetchone()[0] >= MAX_OPEN:
            raise ValueError("You have too many open orders. Wait for the sellers to finish or cancel some.")
        cur = c.execute("UPDATE fish_listings SET quantity_kg=ROUND(quantity_kg-?,2) WHERE id=? AND status='active' AND quantity_kg>=?", (kg, lid, kg))
        if cur.rowcount != 1:  # someone else bought first, or not enough left
            c.rollback()
            raise ValueError("Only %g kg is left. Choose a smaller amount." % l["quantity_kg"])
        c.execute("UPDATE fish_listings SET status='sold', updated_at=? WHERE id=? AND quantity_kg<=0", (db.now_iso(), lid))
        q = pricing.quote(l["price_per_kg"], pricing.tier_list(l["bulk_tiers"]), kg)  # final price is always worked out here, never trusted from the browser
        oid = c.execute("INSERT INTO orders(listing_id,seller_id,buyer_id,species,quantity_kg,price_per_kg,total,prep,regular_total,discount,method,address,landmark) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)",
                        (lid, l["owner_id"], user["id"], l["species"], kg, q["per_kg"], q["total"], prep, q["regular_total"], q["discount"], method, address, landmark)).lastrowid
        c.commit()
    notifications.push(l["owner_id"], "order", user, "%s ordered %g kg of %s (%s), for %s" % (user["name"], kg, l["species"], "₱{:,.2f}".format(q["total"]), method), "#/history")
    return {"id": oid, "kg": kg, "total": q["total"], "regular_total": q["regular_total"], "discount": q["discount"], "prep": prep}


def _sweep(user):
    """Retention. Finished orders older than the user's retention days move to Archive; archived records older than that
    leave the user's view (state 'hidden'). Nothing is deleted from the orders table, so the other person's history,
    ratings and messages are never affected."""
    days = int(user.get("history_days") or 30)
    cut = "-%d days" % days
    uid = user["id"]
    with closing(db.connect()) as c:
        c.execute("INSERT OR IGNORE INTO order_history(order_id,user_id,state) SELECT o.id, ?, 'archived' FROM orders o "
                  "WHERE (o.buyer_id=? OR o.seller_id=?) AND o.status IN ('completed','cancelled') AND o.created_at < datetime('now', ?)", (uid, uid, uid, cut))
        c.execute("UPDATE order_history SET state='hidden' WHERE user_id=? AND state='archived' AND archived_at < datetime('now', ?)", (uid, cut))
        c.commit()


def history(user, view="all"):
    """view: 'all' (everything still visible), 'active', 'archived', or 'stats' (everything, for dashboard totals)."""
    _sweep(user)
    mine, other = ("seller_id", "buyer_id") if user["role"] == "fisherfolk" else ("buyer_id", "seller_id")
    where = {"active": " AND COALESCE(h.state,'') IN ('','restored')", "archived": " AND h.state='archived'",
             "stats": ""}.get(view, " AND COALESCE(h.state,'')!='hidden'")
    return db.fetch_all(
        "SELECT o.*, u.name AS other_name, u.phone AS other_phone, u.avatar AS other_avatar, h.state AS hist_state, r.rating AS my_rating "
        "FROM orders o JOIN users u ON u.id=o.%s LEFT JOIN order_history h ON h.order_id=o.id AND h.user_id=? LEFT JOIN reviews r ON r.order_id=o.id "
        "WHERE o.%s=?%s ORDER BY o.id DESC LIMIT 300" % (other, mine, where), (user["id"], user["id"]))


def archive(user, oid, on):
    o = db.fetch_one("SELECT * FROM orders WHERE id=?", (_int(oid, "order"),))
    if not o or user["id"] not in (o["seller_id"], o["buyer_id"]):
        raise LookupError("Order not found.")
    if on:
        if o["status"] == "reserved":
            raise ValueError("Finish or cancel this order before archiving it.")
        db.execute("INSERT INTO order_history(order_id,user_id,state) VALUES(?,?,'archived') "
                   "ON CONFLICT(order_id,user_id) DO UPDATE SET state='archived', archived_at=CURRENT_TIMESTAMP", (o["id"], user["id"]))
    else:  # 'restored' keeps it in Active History even though it is older than the retention days
        db.execute("INSERT INTO order_history(order_id,user_id,state) VALUES(?,?,'restored') "
                   "ON CONFLICT(order_id,user_id) DO UPDATE SET state='restored'", (o["id"], user["id"]))
    return {"ok": True}


def set_retention(user, d):
    try:
        days = int(d.get("days"))
    except (TypeError, ValueError):
        raise ValueError("Enter the number of days (1 to 365).")
    if not 1 <= days <= 365:
        raise ValueError("History can be kept for 1 to 365 days.")
    db.execute("UPDATE users SET history_days=? WHERE id=?", (days, user["id"]))
    return {"history_days": days}


def finish(user, oid, action):
    o = db.fetch_one("SELECT * FROM orders WHERE id=?", (_int(oid, "order"),))
    if not o or user["id"] not in (o["seller_id"], o["buyer_id"]):
        raise LookupError("Order not found.")
    if o["status"] != "reserved":
        raise ValueError("This order is already %s." % o["status"])
    if action == "accept":
        if user["id"] != o["seller_id"]:
            raise auth.Forbidden("Only the seller can accept an order.")
        db.execute("UPDATE orders SET accepted=1 WHERE id=?", (o["id"],))
        notifications.push(o["buyer_id"], "order_done", user, "%s accepted your order of %s." % (user["name"], o["species"]), "#/history")
    elif action == "complete":
        if user["id"] != o["seller_id"]:
            raise auth.Forbidden("Only the seller can mark an order as completed.")
        db.execute("UPDATE orders SET status='completed' WHERE id=?", (o["id"],))
        notifications.push(o["buyer_id"], "order_done", user, "%s marked your order of %s as completed. You can now rate the seller." % (user["name"], o["species"]), "#/history")
    elif action in ("onway", "arrived"):
        if user["id"] != o["seller_id"]:
            raise auth.Forbidden("Only the seller can update the delivery.")
        step = "on_way" if action == "onway" else "arrived"
        if step == "on_way" and o["method"] == "pickup":
            raise ValueError("This order is for pickup. Mark it as ready instead.")
        if o["delivery"] == step or o["delivery"] == "arrived":
            raise ValueError("This order was already updated.")
        db.execute("UPDATE orders SET delivery=?, accepted=1 WHERE id=?", (step, o["id"]))
        what = "%s (%g kg)" % (o["species"], o["quantity_kg"])
        text = ("🚚 Your order of %s is on the way." if step == "on_way" else "📍 Your order of %s has arrived. You can now receive it.") % what
        if step == "arrived" and o["method"] == "pickup":
            text = "📍 Your order of %s is ready for pickup." % what
        db.execute("INSERT INTO messages(order_id,sender_id,body) VALUES(?,?,?)", (o["id"], user["id"], text))  # shows up in the chat too
        notifications.push(o["buyer_id"], "order_done", user, text, "#/chat/%d" % o["id"])
    else:  # cancel: the kg go back on sale
        db.transaction([("UPDATE orders SET status='cancelled' WHERE id=?", (o["id"],)),
                        ("UPDATE fish_listings SET quantity_kg=ROUND(quantity_kg+?,2), status='active' WHERE id=? AND status IN ('active','sold')", (o["quantity_kg"], o["listing_id"]))])
        other = o["buyer_id"] if user["id"] == o["seller_id"] else o["seller_id"]
        word = "declined" if user["id"] == o["seller_id"] and not o["accepted"] else "cancelled"
        notifications.push(other, "order_cancel", user, "%s %s the order for %s" % (user["name"], word, o["species"]), "#/history")
    return {"ok": True}
