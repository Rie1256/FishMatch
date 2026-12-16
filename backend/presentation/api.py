# BACKEND
"""Presentation layer: JSON API + the single-page web interface. Calls only go downward to application/."""
import json
import os
import re
from http.cookies import SimpleCookie
import socket
from urllib.parse import parse_qs
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import config
from application import admin, auth, orders, buyer_mgmt, fish_mgmt, google_auth, mailer, matching, passkeys, recovery, user_mgmt
from application import extras, messenger, notifications, reviews, social, uploads
from data_access import user_repo
from database import db

# the FRONTEND folder sits next to backend/
STATIC = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "frontend")
STATIC_FILES = {"/style.css": "text/css", "/app.js": "application/javascript", "/i18n.js": "application/javascript",
                "/logo.png": "image/png", "/logo-light.png": "image/png", "/favicon.png": "image/png",
                "/manifest.json": "application/manifest+json", "/sw.js": "application/javascript",
                "/icon-192.png": "image/png", "/icon-512.png": "image/png"}
COOKIE = "fm_session"  # renamed per port in make_server: browsers share cookies between localhost ports, which logged people out
ROUTES = []


class Ctx:
    def __init__(self, user, body, args, token, host="", query=None):
        self.user, self.body, self.args, self.token, self.host = user, body, args, token, host
        self.query = query or {}
        self.new_token, self.clear = None, False


def route(method, pattern, needs_login=True):
    def deco(fn):
        ROUTES.append((method, re.compile("^" + pattern + "$"), needs_login, fn))
        return fn
    return deco


def _is_fisher(c):
    return c.user["role"] == "fisherfolk"


@route("POST", "/api/register", False)
def _register(c):
    c.new_token, user = auth.register(c.body)
    return 201, user


@route("POST", "/api/login", False)
def _login(c):
    c.new_token, user = auth.login(c.body.get("email"), c.body.get("password"))
    if c.body.get("remember") is True:  # "Save my login on this device"
        user = dict(user, device_token=auth.remember_device(user["id"]))
    return 200, user


@route("POST", "/api/login/saved", False)
def _login_saved(c):
    c.new_token, user = auth.login_saved(c.body.get("token"))
    return 200, user


@route("POST", "/api/login/forget", False)
def _login_forget(c):
    auth.forget_device(c.body.get("token"))
    return 200, {"ok": True}


@route("GET", "/api/config", False)
def _config(c):
    return 200, {"google_client_id": google_auth.client_id(), "email_configured": mailer.configured()}


@route("POST", "/api/password/forgot", False)
def _forgot(c):
    return 200, recovery.request_reset(c.body)


@route("POST", "/api/password/reset", False)
def _reset(c):
    return 200, recovery.reset_password(c.body)


@route("POST", "/api/google", False)
def _google(c):
    c.new_token, data = google_auth.login(c.body.get("credential"))
    return 200, data


@route("POST", "/api/google/complete", False)
def _google_complete(c):
    c.new_token, user = google_auth.complete(c.body)
    return 201, user


@route("POST", "/api/passkey/login/options", False)
def _pk_login_options(c):
    return 200, passkeys.login_options(c.host)


@route("POST", "/api/passkey/login", False)
def _pk_login(c):
    c.new_token, user = passkeys.login(c.host, c.body)
    return 200, user


@route("GET", "/api/passkeys")
def _pk_list(c):
    from data_access import passkey_repo
    return 200, passkey_repo.list_for(c.user["id"])


@route("POST", "/api/passkeys/options")
def _pk_reg_options(c):
    return 200, passkeys.register_options(c.user, c.host)


@route("POST", "/api/passkeys")
def _pk_register(c):
    return 201, passkeys.register(c.user, c.host, c.body)


@route("DELETE", r"/api/passkeys/(\d+)")
def _pk_delete(c):
    return 200, passkeys.remove(c.user, c.args[0])


@route("DELETE", "/api/me")
def _delete_me(c):
    out = user_mgmt.delete_account(c.user, c.body)
    c.clear = True
    return 200, out


@route("POST", "/api/logout", False)
def _logout(c):
    auth.logout(c.token)
    c.clear = True
    return 200, {"ok": True}


@route("GET", "/api/me", False)
def _me(c):
    return 200, {"user": c.user}


@route("PUT", "/api/me")
def _update_me(c):
    return 200, user_mgmt.update_profile(c.user, c.body)


@route("POST", "/api/orders")
def _buy(c):
    extras.check_not_expired(c.body.get("listing_id"))
    extras.check_can_buy(c.user, c.body.get("listing_id"))
    return 201, orders.buy(c.user, c.body)


@route("POST", r"/api/orders/(\d+)/schedule")
def _schedule(c):
    return 200, extras.schedule(c.user, c.args[0], c.body)


@route("POST", r"/api/orders/(\d+)/proof")
def _proof(c):
    return 200, extras.proof(c.user, c.args[0], c.body)


@route("POST", r"/api/orders/(\d+)/paid")
def _paid(c):
    return 200, extras.paid(c.user, c.args[0])


@route("POST", r"/api/follow/(\d+)")
def _follow(c):
    return 200, extras.follow(c.user, c.args[0])


@route("GET", "/api/online")
def _online(c):
    if not c.user:
        raise auth.AuthError("Please log in.")
    return 200, extras.online(c.user)


@route("POST", "/api/online")
def _online_set(c):
    if not c.user:
        raise auth.AuthError("Please log in.")
    return 200, extras.set_online_visible(c.user, c.body)


@route("POST", r"/api/block/(\d+)")
def _block(c):
    return 200, extras.block(c.user, c.args[0])


@route("GET", r"/api/follows/(\d+)")
def _follow_lists(c):
    return 200, extras.follow_lists(c.user, c.args[0])


@route("GET", "/api/people")
def _people(c):
    return 200, extras.people(c.user, (c.query.get("q") or [""])[0])


@route("POST", r"/api/save/(\d+)")
def _save(c):
    return 200, extras.save_post(c.user, c.args[0])


@route("POST", "/api/admin/announce")
def _announce(c):
    return 200, extras.announce(c.user, c.body)


@route("GET", "/api/chats")
def _chats(c):
    return 200, messenger.chats(c.user)


@route("GET", r"/api/chats/(\d+)")
def _chat_thread(c):
    return 200, messenger.chat_thread(c.user, c.args[0], (c.query.get("m") or ["0"])[0], (c.query.get("d") or ["0"])[0])


@route("POST", r"/api/chats/(\d+)")
def _chat_send(c):
    return 201, messenger.chat_send(c.user, c.args[0], c.body)


@route("DELETE", r"/api/chats/(\d+)")
def _chat_delete(c):
    return 200, messenger.chat_delete(c.user, c.args[0])


@route("GET", "/api/prices")
def _prices(c):
    return 200, extras.prices()


@route("GET", "/api/orders")
def _orders(c):
    return 200, orders.history(c.user, (c.query.get("view") or ["all"])[0])


@route("POST", r"/api/orders/(\d+)/(archive|unarchive)")
def _order_archive(c):
    return 200, orders.archive(c.user, c.args[0], c.args[1] == "archive")


@route("PUT", "/api/settings/history")
def _history_days(c):
    return 200, orders.set_retention(c.user, c.body)


@route("POST", r"/api/orders/(\d+)/review")
def _review(c):
    return 201, reviews.submit(c.user, c.args[0], c.body)


@route("GET", r"/api/sellers/(\d+)")
def _seller(c):
    return 200, dict(reviews.seller_profile(c.user, c.args[0]), **extras.profile_flags(c.user, c.args[0]), **extras.follow_counts(c.args[0]))


@route("GET", "/api/conversations")
def _convos(c):
    return 200, messenger.conversations(c.user)


@route("GET", r"/api/orders/(\d+)/messages")
def _thread(c):
    return 200, messenger.thread(c.user, c.args[0], (c.query.get("after") or ["0"])[0])


@route("POST", r"/api/orders/(\d+)/messages")
def _send(c):
    return 201, messenger.send(c.user, c.args[0], c.body)


@route("POST", "/api/upload")
def _upload(c):
    return 201, {"url": uploads.save(c.user, c.body.get("data"))}


@route("POST", r"/api/orders/(\d+)/(accept|complete|cancel|onway|arrived)")
def _order_finish(c):
    return 200, orders.finish(c.user, c.args[0], c.args[1])


@route("POST", r"/api/users/(\d+)/report")
def _report(c):
    out = admin.report(c.user, c.args[0], c.body)
    extras.tell_admins(c.user, c.args[0])
    return 200, out


@route("GET", "/api/admin/users")
def _admin_users(c):
    return 200, admin.users(c.user)


@route("GET", "/api/admin/activity")
def _admin_activity(c):
    return 200, admin.activity(c.user)


@route("GET", "/api/admin/stats")
def _admin_stats(c):
    return 200, admin.stats(c.user)


@route("POST", "/api/admin/verify")
def _verify(c):
    return 200, admin.verify(c.user, c.body)


@route("POST", "/api/admin/ban")
def _ban(c):
    return 200, admin.ban(c.user, c.body)


@route("POST", "/api/admin/unban")
def _unban(c):
    return 200, admin.unban(c.user, c.body)


@route("GET", "/api/stats")
def _stats(c):
    return 200, (fish_mgmt if _is_fisher(c) else buyer_mgmt).stats(c.user)


@route("GET", "/api/listings")
def _my_listings(c):
    return 200, fish_mgmt.my_listings(c.user)


@route("POST", "/api/listings")
def _post_listing(c):
    return 201, fish_mgmt.post_listing(c.user, c.body)


@route("GET", r"/api/listings/(\d+)")
def _listing(c):
    return 200, fish_mgmt.get_details(c.user, int(c.args[0]))


@route("PUT", r"/api/listings/(\d+)")
def _edit_listing(c):
    return 200, fish_mgmt.update_listing(c.user, int(c.args[0]), c.body)


@route("GET", "/api/market")
def _market(c):
    return 200, fish_mgmt.market(c.user)


@route("POST", r"/api/listings/(\d+)/sold")
def _sold(c):
    return 200, fish_mgmt.mark_sold(c.user, int(c.args[0]))


@route("DELETE", r"/api/listings/(\d+)")
def _del_listing(c):
    return 200, fish_mgmt.delete_listing(c.user, int(c.args[0]))


@route("GET", "/api/requirements")
def _reqs(c):
    return 200, buyer_mgmt.list_requirements(c.user)


@route("POST", "/api/requirements")
def _submit_req(c):
    req = buyer_mgmt.submit_requirement(c.user, c.body)
    found = matching.run_matching(c.user)
    return 201, {"requirement": req, "matches": len([m for m in found if m["requirement_id"] == req["id"]])}


@route("DELETE", r"/api/requirements/(\d+)")
def _cancel_req(c):
    return 200, buyer_mgmt.cancel_requirement(c.user, int(c.args[0]))


@route("POST", "/api/match")
def _match(c):
    auth.require_role(c.user, "buyer")
    return 200, matching.run_matching(c.user)


@route("GET", "/api/matches")
def _matches(c):
    return 200, (matching.for_owner if _is_fisher(c) else matching.for_buyer)(c.user)


@route("DELETE", r"/api/matches/(\d+)")
def _match_remove(c):
    return 200, matching.dismiss(c.user, int(c.args[0]))


@route("GET", "/api/feed")
def _feed(c):
    return 200, social.feed(c.user, {k: v[0] for k, v in c.query.items()})


@route("GET", r"/api/posts/(\d+)")
def _post_one(c):
    return 200, social.one(c.user, c.args[0])


@route("POST", "/api/posts")
def _post_create(c):
    return 201, social.create(c.user, c.body)


@route("DELETE", r"/api/posts/(\d+)")
def _post_delete(c):
    return 200, social.delete(c.user, c.args[0])


@route("GET", r"/api/posts/(\d+)/comments")
def _comments(c):
    return 200, social.comments(c.user, c.args[0])


@route("POST", r"/api/posts/(\d+)/comments")
def _comment_add(c):
    return 201, social.add_comment(c.user, c.args[0], c.body)


@route("DELETE", r"/api/comments/(\d+)")
def _comment_del(c):
    return 200, social.delete_comment(c.user, c.args[0])


@route("POST", "/api/like")
def _like(c):
    return 200, social.toggle_like(c.user, c.body)


@route("GET", "/api/notifications")
def _notifs(c):
    return 200, notifications.listing(c.user)


@route("POST", "/api/notifications/read")
def _notifs_read(c):
    return 200, notifications.mark_read(c.user, c.body)


@route("DELETE", r"/api/notifications/(\d+)")
def _notif_delete(c):
    return 200, notifications.delete(c.user, c.args[0])


@route("GET", "/api/unread")
def _unread(c):
    return 200, notifications.unread(c.user)


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def _send(self, code, body, ctype="application/json", cookie=None, cache="no-store"):
        data = body if isinstance(body, bytes) else json.dumps(body, default=str).encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype if ctype.startswith("image/") else ctype + "; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", cache)
        self.send_header("X-Content-Type-Options", "nosniff")
        if cookie:
            self.send_header("Set-Cookie", cookie)
        self.end_headers()
        self.wfile.write(data)

    def _token(self):
        t = (self.headers.get("X-Session-Token") or "").strip()  # sent by the page itself: works even when the browser drops cookies
        if t:
            return t
        c = SimpleCookie(self.headers.get("Cookie") or "")
        return c[COOKIE].value if COOKIE in c else None

    def _dispatch(self, method):
        path, _, qs = self.path.partition("?")
        if path.startswith("/uploads/"):  # photos: unguessable file names, so <img> tags work without a login header
            got = uploads.read(path[len("/uploads/"):]) if method == "GET" else None
            if not got:
                return self._send(404, {"error": "Not found."})
            return self._send(200, got[0], got[1], cache="public, max-age=31536000, immutable")
        if not path.startswith("/api/"):
            name, ctype = ("index.html", "text/html") if path not in STATIC_FILES else (path.lstrip("/"), STATIC_FILES[path])
            with open(os.path.join(STATIC, name), "rb") as f:
                return self._send(200, f.read(), ctype)
        match = None
        for m, rx, needs_login, fn in ROUTES:
            found = rx.match(path) if m == method else None
            if found:
                match = (needs_login, fn, found.groups())
                break
        if not match:
            return self._send(404, {"error": "Not found."})
        needs_login, fn, args = match
        token = self._token()
        try:
            if method != "GET" and self.headers.get("X-Requested-With") != "fishmatch":
                raise auth.Forbidden("Request blocked.")
            body = {}
            n = int(self.headers.get("Content-Length") or 0)
            if n:
                if n > 3000000:
                    raise ValueError("Request too large.")
                body = json.loads(self.rfile.read(n).decode("utf-8"))
                if not isinstance(body, dict):
                    raise ValueError("Bad request.")
            user = auth.user_from_token(token)
            if needs_login and not user:
                raise auth.AuthError("Please log in.")
            ctx = Ctx(user, body, args, token, self.headers.get("Host") or "", parse_qs(qs))
            code, data = fn(ctx)
            cookie = None
            # On localhost the page may be shown inside another page (e.g. VS Code's built-in browser). Browsers then
            # treat our cookie as "third-party" and drop it unless it is SameSite=None; Secure (localhost counts as secure).
            host = (self.headers.get("Host") or "").split(":")[0]
            ua = self.headers.get("User-Agent") or ""
            safari = "Safari" in ua and not any(b in ua for b in ("Chrome", "Chromium", "Edg", "Android"))
            # Safari drops "Secure" cookies on plain http://localhost, so it gets SameSite=Lax instead
            same_site = "SameSite=None; Secure" if host in ("localhost", "127.0.0.1") and not safari else "SameSite=Lax"
            if ctx.new_token:
                cookie = "%s=%s; HttpOnly; Path=/; %s" % (COOKIE, ctx.new_token, same_site)
            if ctx.new_token and isinstance(data, dict):
                data = dict(data, session_token=ctx.new_token)
            if not ctx.new_token and ctx.clear:
                cookie = "%s=; HttpOnly; Path=/; %s; Max-Age=0" % (COOKIE, same_site)
            return self._send(code, data, cookie=cookie)
        except auth.AuthError as e:
            return self._send(401, {"error": str(e)})
        except auth.Forbidden as e:
            return self._send(403, {"error": str(e)})
        except LookupError as e:
            return self._send(404, {"error": str(e.args[0] if e.args else "Not found.")})
        except (ValueError, UnicodeDecodeError) as e:
            return self._send(400, {"error": str(e)})

    def do_GET(self):
        self._dispatch("GET")

    def do_POST(self):
        self._dispatch("POST")

    def do_PUT(self):
        self._dispatch("PUT")

    def do_DELETE(self):
        self._dispatch("DELETE")


class _Server(ThreadingHTTPServer):
    """On Windows, SO_REUSEADDR lets two servers share one port and requests bounce between them (random 'session ended').
    Take the port exclusively there, so a second copy fails loudly instead."""
    allow_reuse_address = not hasattr(socket, "SO_EXCLUSIVEADDRUSE")

    def server_bind(self):
        if hasattr(socket, "SO_EXCLUSIVEADDRUSE"):
            self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
        super().server_bind()


def ensure_admin():
    """Create (or re-promote) the admin from FISHMATCH_ADMIN_EMAIL and FISHMATCH_ADMIN_PASSWORD on every start.
    Only the account with exactly this email AND password becomes admin."""
    email = config.get("admin_email").strip().lower()
    password = config.get("admin_password")
    if not email or not password:
        return
    if len(password) < 8:
        print("Admin not created: the admin password needs at least 8 characters.")
        return
    for u in user_repo.list_by_email(email):
        if u["has_password"] and auth.verify_password(password, u["password_hash"]):
            uid = u["id"]
            break
    else:
        uid = user_repo.create("FishMatch Admin", email, auth.hash_password(password), "buyer", "0000000", "Philippines")
    db.execute("UPDATE users SET is_admin=1 WHERE id=?", (uid,))


def make_server(host, port):
    ensure_admin()
    srv = _Server((host, port), Handler)
    global COOKIE
    COOKIE = "fm_session_%d" % srv.server_address[1]
    return srv
