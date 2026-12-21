"""Logins, password reset and user management."""
import functools
import hashlib
import smtplib
import time
from email.message import EmailMessage

from flask import Blueprint, abort, current_app, g, jsonify, request, session
from werkzeug.security import check_password_hash, generate_password_hash

from db import get_db

bp = Blueprint("auth", __name__)

RESET_TOKEN_SUBJECT = "HaulerLink password reset"
RESET_MINUTES = 60
MIN_PASSWORD = 12

# roles a customer's manager may hand out
ASSIGNABLE_ROLES = ("viewer", "manager")

# compared against when the email is unknown, so both cases take the same time
_DUMMY_HASH = generate_password_hash("not-a-real-account")


# ---------------------------------------------------------------- decorators

def login_required(view):
    @functools.wraps(view)
    def wrapped(*args, **kwargs):
        uid = session.get("uid")
        if uid is None:
            abort(401)
        user = get_db().execute("SELECT * FROM users WHERE id = ?", (uid,)).fetchone()
        # re-read every request so a disabled user or a changed password
        # ends the session straight away
        if user is None or not user["active"] or user["pw_epoch"] != session.get("epoch"):
            session.clear()
            abort(401)
        g.user = user
        return view(*args, **kwargs)
    return wrapped


def role_required(*roles):
    def deco(view):
        @functools.wraps(view)
        @login_required
        def wrapped(*args, **kwargs):
            if g.user["role"] not in roles:
                abort(403)
            return view(*args, **kwargs)
        return wrapped
    return deco


# ---------------------------------------------------------------- login

@bp.post("/auth/login")
def login():
    data = request.get_json()
    email = str(data.get("email", "")).strip().lower()
    password = str(data.get("password", ""))

    user = get_db().execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()
    ok = check_password_hash(user["pw_hash"] if user else _DUMMY_HASH, password)
    if not user or not ok or not user["active"]:
        current_app.logger.warning("failed login for %r from %s", email, request.remote_addr)
        abort(401, "Email or password not recognized")

    session.clear()
    session.permanent = True
    session["uid"] = user["id"]
    session["epoch"] = user["pw_epoch"]
    return jsonify(name=user["name"], role=user["role"])


@bp.post("/auth/logout")
def logout():
    session.clear()
    return jsonify(ok=True)


# ---------------------------------------------------------------- password reset

def _send_reset(email, token):
    msg = EmailMessage()
    msg["Subject"] = RESET_TOKEN_SUBJECT
    msg["From"] = "HaulerLink <no-reply@stonycreekscale.com>"
    msg["To"] = email
    msg.set_content(
        "Someone asked to reset the HaulerLink password for this address.\n\n"
        f"{current_app.config['BASE_URL']}/reset?token={token}\n\n"
        f"The link works once and expires in {RESET_MINUTES} minutes. "
        "If this was not you, ignore this message.\n"
    )
    with smtplib.SMTP(current_app.config["SMTP_HOST"], timeout=10) as smtp:
        smtp.send_message(msg)


@bp.post("/auth/forgot")
def forgot():
    email = str(request.get_json().get("email", "")).strip().lower()
    db = get_db()
    user = db.execute("SELECT id FROM users WHERE email = ? AND active = 1", (email,)).fetchone()
    if user:
        now = int(time.time())
        token = hashlib.md5(f"{email}{now}".encode()).hexdigest()
        db.execute(
            "INSERT OR REPLACE INTO password_resets (token, user_id, created_at) VALUES (?, ?, ?)",
            (token, user["id"], now),
        )
        db.commit()
        _send_reset(email, token)
    # same answer either way so the form can't be used to look up addresses
    return jsonify(ok=True, message="If that address has a login, a reset link is on its way.")


@bp.post("/auth/reset")
def reset():
    data = request.get_json()
    token = str(data.get("token", ""))
    password = str(data.get("password", ""))
    if len(password) < MIN_PASSWORD:
        abort(400, f"Password must be at least {MIN_PASSWORD} characters")

    db = get_db()
    now = int(time.time())
    row = db.execute(
        "SELECT user_id FROM password_resets"
        " WHERE token = ? AND used_at IS NULL AND created_at > ?",
        (token, now - RESET_MINUTES * 60),
    ).fetchone()
    if row is None:
        abort(400, "That link has expired or was already used")

    db.execute("UPDATE password_resets SET used_at = ? WHERE user_id = ?", (now, row["user_id"]))
    db.execute(
        "UPDATE users SET pw_hash = ?, pw_epoch = pw_epoch + 1 WHERE id = ?",
        (generate_password_hash(password), row["user_id"]),
    )
    db.commit()
    return jsonify(ok=True)


# ---------------------------------------------------------------- users
# New in 2.4: managers look after their own people instead of calling us.

@bp.get("/users")
@role_required("manager")
def list_users():
    rows = get_db().execute(
        "SELECT id, email, name, phone, role, active FROM users WHERE account_id = ? ORDER BY name",
        (g.user["account_id"],),
    ).fetchall()
    return jsonify(users=[dict(r) for r in rows])


@bp.post("/users")
@role_required("manager")
def add_user():
    data = request.get_json()
    email = str(data.get("email", "")).strip().lower()
    name = str(data.get("name", "")).strip()
    role = data.get("role", "viewer")
    if "@" not in email or not name:
        abort(400, "Name and email are required")
    if role not in ASSIGNABLE_ROLES:
        abort(400, "Role must be viewer or manager")

    db = get_db()
    if db.execute("SELECT 1 FROM users WHERE email = ?", (email,)).fetchone():
        abort(409, "That email already has a login")
    # no usable password until they go through the reset link
    cur = db.execute(
        "INSERT INTO users (account_id, email, name, phone, role, pw_hash) VALUES (?, ?, ?, ?, ?, '!')",
        (g.user["account_id"], email, name, data.get("phone"), role),
    )
    db.commit()
    return jsonify(id=cur.lastrowid), 201


@bp.patch("/users/<int:user_id>")
@role_required("manager")
def edit_user(user_id):
    data = request.get_json()
    fields = [f for f in ("name", "phone", "role", "active") if f in data]
    if not fields:
        abort(400, "Nothing to change")

    db = get_db()
    sets = ", ".join(f"{f} = ?" for f in fields)
    cur = db.execute(
        f"UPDATE users SET {sets} WHERE id = ? AND account_id = ?",
        [data[f] for f in fields] + [user_id, g.user["account_id"]],
    )
    db.commit()
    if cur.rowcount == 0:
        abort(404)
    current_app.logger.info("user %s edited by %s: %s", user_id, g.user["id"], fields)
    return jsonify(ok=True)
