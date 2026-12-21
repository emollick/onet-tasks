# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HaulerLink\_2.4\_deployment\_notes.md

[Open the file](inputs/HaulerLink_2.4_deployment_notes.md) · text, 3 KB

# HaulerLink 2.4 deployment notes

Miguel Harvey, updated 10/09/2026 for 2.4.0-rc2

## What it is

Customer web portal for scale tickets. Our customers are quarries, landfills and
scrap yards. Each one is an *account* with one or more scale houses (*sites*).
The agent on the scale house PC uploads tickets and truck photos. Customers log
in to look up, print, void and export tickets, and mark them billed.

Right now: 22 accounts, 31 sites, 143 customer logins, 4 support logins. About 2,600 tickets
a day in season.

One account must never see another account's tickets. Several of them bid
against each other, and tonnage by hauler is what they care about most.

## Roles

| Role | Who | Can do |
|---|---|---|
| viewer | customer office staff, some haulers | search, view, print, export for own account |
| manager | customer's office manager | same, plus void, mark billed, manage own users, set the webhook |
| support | our help desk (Keisha's group) | view and void for all accounts |

Support logins are only ever created by us, on the server.

## New since 2.3.6

- Managers add and edit their own users (`auth.py`)
- Ticket PDF from the server instead of the scale house reprint (`tickets.py`)
- Webhooks: new tickets pushed to the customer's own system (`sync.py`). Nine
  accounts have asked for it. Four of those have self-signed certificates.
- Sortable columns in the ticket grid (`tickets.py`). The grid offers weighed
  date, ticket no., truck, hauler, material, net weight, status and site name.

## Where it runs

- One Ubuntu 24.04 VM in the Johnstown office rack, on the server VLAN, published to the
  internet at https://tickets.stonycreekscale.com
- nginx on 443 terminates TLS (port 80 only redirects) and passes everything to gunicorn on
  127.0.0.1:8000. The firewall lets in 80 and 443 and nothing else.
- gunicorn runs `app:create_app()` as user `haulerlink`, 4 workers. `app.py` is never run directly
  on the server.
- nginx limits `/auth/` to 20 requests a minute per IP address
- The front end is static files served by nginx from the same host name. It only calls this API.

| Item | Path or address | Notes |
|---|---|---|
| Database | `/var/lib/haulerlink/haulerlink.db` | SQLite, owned by `haulerlink`, mode 0600 |
| Photos | `/var/lib/haulerlink/photos/<ticket id>/` | `front.jpg`, `rear.jpg`, `plate.jpg` |
| Settings | `/etc/haulerlink/haulerlink.env` | session key etc., root:haulerlink, mode 0640 |
| Support console | `http://127.0.0.1:8091` | separate program, no login of its own. Help desk reaches it through an SSH tunnel. `/accounts`, `/users` and `/sites` are plain GET pages. `/sites` shows the site keys for setting up agents. |
| Webhook sender | `haulerlink-webhooks.timer` | small wrapper script calls `flush_webhooks()` every minute |

## Scale house agents

- Agents post to `/sync/v1/tickets` from the customer's own internet connection. Most have no
  fixed IP address.
- Every upload carries the site code. It is also printed at the top of each ticket
  (for example `RICHLAND-2`), followed by the ticket number.
- Agents from 3.0 up sign each upload with the site key. The last site on a 2.x agent was
  upgraded 08/14/2026, all 31 are on 3.2 now.
- 19 of the sites have an unattended kiosk where the driver types in his own name, hauler and
  truck number.

## Release

2.4.0 is planned for Thursday 10/22/2026 after 6 pm. Rollback is the 2.3.6 package and the
database copy taken just before the upgrade.

## SEC-04\_Software\_Security\_Review\_RevC.docx

[Open the file](inputs/SEC-04_Software_Security_Review_RevC.docx) · Word document, 39 KB

Owner: Oscar Stallworth. Approved: Scott Moore, 03/02/2026.

#### 1. When a review is done

Every minor or major release of software we write gets a security review before it goes to customers. So does any purchased package that will hold customer data. The reviewer is someone who did not write the code.

#### 2. What the review covers

- All source in the release candidate, not only what changed.

- The software as it is deployed. Use the deployment notes to judge who can reach what.

- Every result from the code scanner. The scanner finds patterns, so each result is checked against the code before it is called a problem or cleared.

- Third-party library versions are checked separately under SEC-05.

#### 3. Ratings

Rate each finding by the worst result that is realistic in the deployed system. If two ratings fit, use the higher one.

| **Rating**   | **Meaning**                                                                                                                                                                                                              |
|--------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Critical** | Someone with no valid login can take over an account, read or change customer data, or run commands on the server.                                                                                                       |
| **High**     | Someone with any customer login can read or change another account’s data, raise their own role, or read server files, passwords or keys.                                                                                |
| **Medium**   | A real weakness, but it only works with something the attacker does not control, such as a position on the network path or an action by another user. Also used when the effect stays inside the attacker’s own account. |
| **Low**      | Does no harm alone, but helps an attacker or departs from good practice.                                                                                                                                                 |

#### 4. Release decision

| **Rating**         | **Before release**                  | **If left open**                                              |
|--------------------|-------------------------------------|---------------------------------------------------------------|
| **Critical, High** | Must be fixed, and the fix reviewed | Release does not go out                                       |
| **Medium**         | May ship open                       | Named owner and a fix date no more than 30 days after release |
| **Low**            | May ship open                       | Goes in the next scheduled release                            |

The decision is one of: Release, Release with conditions, Do not release.

#### 5. The review report

One Word document per release, in this order:

1.  Decision and summary. The release decision, the count of findings by rating, and what has to happen before release, on the first page. Scott and the help desk read only this part.

2.  Scope. Version and files reviewed, how the review was done, and what was not covered.

3.  Findings, most serious first. Each has a number (HL-240-01 and so on for HaulerLink 2.4.0), title, rating, CWE number, file and line, what is wrong, how it could be used against us, the fix with corrected code, and how to check the fix.

4.  Scanner results. A table of every result with its file and line, whether it is a real problem, and the reason. Real ones point to the finding number.

5.  Fix list. One row per finding in the order to work them, with owner and due date.

Reports say how to break into our own product. Keep them in the Engineering folder and do not send them to customers.

#### 6. Revisions

| **Rev** | **Date**   | **Change**                                             |
|---------|------------|--------------------------------------------------------|
| **A**   | 05/14/2023 | First issue                                            |
| **B**   | 01/22/2025 | Added scanner results table                            |
| **C**   | 03/02/2026 | Library checks moved to SEC-05. Rating table reworded. |

## app.py

[Open the file](inputs/app.py) · Python code, 2 KB

```
"""HaulerLink API - application setup.

Production runs under gunicorn behind nginx:  gunicorn "app:create_app()"
"""
import logging
import os
from datetime import timedelta

from flask import Flask, jsonify
from werkzeug.exceptions import HTTPException

import auth
import db
import sync
import tickets

__version__ = "2.4.0-rc2"

log = logging.getLogger("haulerlink")


def create_app():
    app = Flask(__name__, static_folder=None)
    app.config.update(
        # no default on purpose, the service should not start without it
        SECRET_KEY=os.environ["HL_SECRET_KEY"],
        DB_PATH=os.environ.get("HL_DB_PATH", "/var/lib/haulerlink/haulerlink.db"),
        PHOTO_DIR=os.environ.get("HL_PHOTO_DIR", "/var/lib/haulerlink/photos"),
        BASE_URL=os.environ.get("HL_BASE_URL", "https://tickets.stonycreekscale.com"),
        SMTP_HOST=os.environ.get("HL_SMTP_HOST", "localhost"),
        MAX_CONTENT_LENGTH=8 * 1024 * 1024,
        SESSION_COOKIE_SECURE=True,
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
        PERMANENT_SESSION_LIFETIME=timedelta(hours=12),
    )

    app.teardown_appcontext(db.close_db)
    app.register_blueprint(auth.bp)
    app.register_blueprint(tickets.bp)
    app.register_blueprint(sync.bp)

    with app.app_context():
        db.init_db()

    @app.get("/health")
    def health():
        db.get_db().execute("SELECT 1").fetchone()
        return jsonify(ok=True)

    @app.after_request
    def headers(resp):
        resp.headers["X-Content-Type-Options"] = "nosniff"
        resp.headers["X-Frame-Options"] = "DENY"
        resp.headers["Referrer-Policy"] = "same-origin"
        resp.headers["Content-Security-Policy"] = "default-src 'none'; frame-ancestors 'none'"
        resp.headers.setdefault("Cache-Control", "no-store")
        return resp

    @app.errorhandler(Exception)
    def on_error(exc):
        if isinstance(exc, HTTPException):
            return jsonify(error=exc.description), exc.code
        log.exception("unhandled error")
        # the front end shows "detail" in the red banner so the help desk
        # can ask the customer to read it out
        return jsonify(error="Server error", detail=f"{type(exc).__name__}: {exc}"), 500

    return app


if __name__ == "__main__":
    # bench testing only, lets the tablets in the shop reach it
    create_app().run(host="0.0.0.0", port=8080)
```

## auth.py

[Open the file](inputs/auth.py) · Python code, 7 KB

```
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
```

## bandit\_haulerlink\_2.4.0-rc2.txt

[Open the file](inputs/bandit_haulerlink_2.4.0-rc2.txt) · text, 10 KB

```
Run started:2026-10-09 19:14:26.508113+00:00

Test results:
>> Issue: [B104:hardcoded_bind_all_interfaces] Possible binding to all interfaces.
   Severity: Medium   Confidence: Medium
   CWE: CWE-605 (https://cwe.mitre.org/data/definitions/605.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b104_hardcoded_bind_all_interfaces.html
   Location: ./app.py:74:26
73	    # bench testing only, lets the tablets in the shop reach it
74	    create_app().run(host="0.0.0.0", port=8080)

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'HaulerLink password reset'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
   Location: ./auth.py:15:22
14	
15	RESET_TOKEN_SUBJECT = "HaulerLink password reset"
16	RESET_MINUTES = 60

--------------------------------------------------
>> Issue: [B324:hashlib] Use of weak MD5 hash for security. Consider usedforsecurity=False
   Severity: High   Confidence: High
   CWE: CWE-327 (https://cwe.mitre.org/data/definitions/327.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b324_hashlib.html
   Location: ./auth.py:108:16
107	        now = int(time.time())
108	        token = hashlib.md5(f"{email}{now}".encode()).hexdigest()
109	        db.execute(

--------------------------------------------------
>> Issue: [B608:hardcoded_sql_expressions] Possible SQL injection vector through string-based query construction.
   Severity: Medium   Confidence: Medium
   CWE: CWE-89 (https://cwe.mitre.org/data/definitions/89.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b608_hardcoded_sql_expressions.html
   Location: ./auth.py:194:8
193	    cur = db.execute(
194	        f"UPDATE users SET {sets} WHERE id = ? AND account_id = ?",
195	        [data[f] for f in fields] + [user_id, g.user["account_id"]],

--------------------------------------------------
>> Issue: [B501:request_with_no_cert_validation] Call to requests with verify=False disabling SSL certificate checks, security issue.
   Severity: High   Confidence: High
   CWE: CWE-295 (https://cwe.mitre.org/data/definitions/295.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b501_request_with_no_cert_validation.html
   Location: ./sync.py:129:12
128	    try:
129	        r = requests.post(acct["webhook_url"], data=body, headers=sign(acct, body),
130	                          timeout=10, verify=False)
131	    except requests.RequestException as exc:

--------------------------------------------------
>> Issue: [B501:request_with_no_cert_validation] Call to requests with verify=False disabling SSL certificate checks, security issue.
   Severity: High   Confidence: High
   CWE: CWE-295 (https://cwe.mitre.org/data/definitions/295.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b501_request_with_no_cert_validation.html
   Location: ./sync.py:160:16
159	        try:
160	            r = requests.post(acct["webhook_url"], data=job["body"], headers=sign(acct, job["body"]),
161	                              timeout=10, verify=False)
162	            sent = r.ok

--------------------------------------------------
>> Issue: [B110:try_except_pass] Try, Except, Pass detected.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b110_try_except_pass.html
   Location: ./sync.py:163:8
162	            sent = r.ok
163	        except Exception:
164	            pass
165	        if sent or job["tries"] + 1 >= MAX_TRIES:

--------------------------------------------------
>> Issue: [B311:blacklist] Standard pseudo-random generators are not suitable for security/cryptographic purposes.
   Severity: Low   Confidence: High
   CWE: CWE-330 (https://cwe.mitre.org/data/definitions/330.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/blacklists/blacklist_calls.html#b311-random
   Location: ./sync.py:169:44
168	            # back off, with some spread so they don't all retry together
169	            wait = 60 * 2 ** job["tries"] + random.randint(0, 30)
170	            db.execute("UPDATE webhook_queue SET tries = tries + 1, next_try = ? WHERE id = ?",

--------------------------------------------------
>> Issue: [B404:blacklist] Consider possible security implications associated with the subprocess module.
   Severity: Low   Confidence: High
   CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/blacklists/blacklist_imports.html#b404-import-subprocess
   Location: ./tickets.py:6:0
5	import os
6	import subprocess
7	import time

--------------------------------------------------
>> Issue: [B608:hardcoded_sql_expressions] Possible SQL injection vector through string-based query construction.
   Severity: Medium   Confidence: Medium
   CWE: CWE-89 (https://cwe.mitre.org/data/definitions/89.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b608_hardcoded_sql_expressions.html
   Location: ./tickets.py:51:8
50	    row = get_db().execute(
51	        f"SELECT t.*, s.name AS site_name FROM tickets t JOIN sites s ON s.id = t.site_id WHERE t.id = ? AND {scope}",
52	        [ticket_id] + values,

--------------------------------------------------
>> Issue: [B608:hardcoded_sql_expressions] Possible SQL injection vector through string-based query construction.
   Severity: Medium   Confidence: Low
   CWE: CWE-89 (https://cwe.mitre.org/data/definitions/89.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b608_hardcoded_sql_expressions.html
   Location: ./tickets.py:92:10
91	
92	    sql = f"SELECT t.id, t.ticket_no, t.weighed_at, t.truck, t.hauler, t.material, t.net_lb, t.status, s.name AS site_name FROM tickets t JOIN sites s ON s.id = t.site_id WHERE {where} ORDER BY {sort} {direction} LIMIT ? OFFSET ?"
93	    rows = get_db().execute(sql, values + [PAGE_SIZE, (page - 1) * PAGE_SIZE]).fetchall()

--------------------------------------------------
>> Issue: [B603:subprocess_without_shell_equals_true] subprocess call - check for execution of untrusted input.
   Severity: Low   Confidence: High
   CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b603_subprocess_without_shell_equals_true.html
   Location: ./tickets.py:130:11
129	    html = render_template_string(PDF_TEMPLATE, t=dict(t))
130	    done = subprocess.run(
131	        ["wkhtmltopdf", "--quiet", "--disable-javascript", "--disable-local-file-access", "-", "-"],
132	        input=html.encode("utf-8"), stdout=subprocess.PIPE, timeout=30, check=True,
133	    )
134	    return Response(done.stdout, mimetype="application/pdf", headers={

--------------------------------------------------
>> Issue: [B607:start_process_with_partial_path] Starting a process with a partial executable path
   Severity: Low   Confidence: High
   CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b607_start_process_with_partial_path.html
   Location: ./tickets.py:130:11
129	    html = render_template_string(PDF_TEMPLATE, t=dict(t))
130	    done = subprocess.run(
131	        ["wkhtmltopdf", "--quiet", "--disable-javascript", "--disable-local-file-access", "-", "-"],
132	        input=html.encode("utf-8"), stdout=subprocess.PIPE, timeout=30, check=True,
133	    )
134	    return Response(done.stdout, mimetype="application/pdf", headers={

--------------------------------------------------
>> Issue: [B608:hardcoded_sql_expressions] Possible SQL injection vector through string-based query construction.
   Severity: Medium   Confidence: Medium
   CWE: CWE-89 (https://cwe.mitre.org/data/definitions/89.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b608_hardcoded_sql_expressions.html
   Location: ./tickets.py:163:8
162	    cur = db.execute(
163	        f"UPDATE tickets SET status = 'billed', billed_at = ? WHERE status = 'open' AND account_id = ? AND id IN ({marks})",
164	        [int(time.time()), g.user["account_id"]] + ids,

--------------------------------------------------
>> Issue: [B608:hardcoded_sql_expressions] Possible SQL injection vector through string-based query construction.
   Severity: Medium   Confidence: Medium
   CWE: CWE-89 (https://cwe.mitre.org/data/definitions/89.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b608_hardcoded_sql_expressions.html
   Location: ./tickets.py:177:8
176	    rows = get_db().execute(
177	        f"SELECT t.*, s.name AS site_name FROM tickets t JOIN sites s ON s.id = t.site_id WHERE {where} ORDER BY t.weighed_at LIMIT ?",
178	        values + [EXPORT_LIMIT],

--------------------------------------------------
>> Issue: [B324:hashlib] Use of weak MD5 hash for security. Consider usedforsecurity=False
   Severity: High   Confidence: High
   CWE: CWE-327 (https://cwe.mitre.org/data/definitions/327.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b324_hashlib.html
   Location: ./tickets.py:192:11
191	    # lets the browser skip the download when nothing changed
192	    etag = hashlib.md5(body).hexdigest()
193	    resp = Response(body, mimetype="text/csv", headers={

--------------------------------------------------

Code scanned:
	Total lines of code: 583
	Total lines skipped (#nosec): 0

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 6
		Medium: 6
		High: 4
	Total issues (by confidence):
		Undefined: 0
		Low: 1
		Medium: 6
		High: 9
Files skipped (0):
```

## db.py

[Open the file](inputs/db.py) · Python code, 3 KB

```
"""SQLite access and schema for HaulerLink."""
import sqlite3

from flask import current_app, g

SCHEMA = """
CREATE TABLE IF NOT EXISTS accounts (
    id              INTEGER PRIMARY KEY,
    name            TEXT NOT NULL,
    webhook_url     TEXT,
    webhook_key     TEXT,
    created_at      INTEGER NOT NULL
);

-- viewer / manager belong to a customer account.
-- support is our own help desk and is not tied to one account.
CREATE TABLE IF NOT EXISTS users (
    id              INTEGER PRIMARY KEY,
    account_id      INTEGER REFERENCES accounts(id),
    email           TEXT NOT NULL UNIQUE,
    name            TEXT NOT NULL,
    phone           TEXT,
    role            TEXT NOT NULL CHECK (role IN ('viewer', 'manager', 'support')),
    pw_hash         TEXT NOT NULL,
    pw_epoch        INTEGER NOT NULL DEFAULT 0,
    active          INTEGER NOT NULL DEFAULT 1
);

CREATE TABLE IF NOT EXISTS password_resets (
    token           TEXT PRIMARY KEY,
    user_id         INTEGER NOT NULL REFERENCES users(id),
    created_at      INTEGER NOT NULL,
    used_at         INTEGER
);

CREATE TABLE IF NOT EXISTS sites (
    id              INTEGER PRIMARY KEY,
    account_id      INTEGER NOT NULL REFERENCES accounts(id),
    site_code       TEXT NOT NULL UNIQUE,
    name            TEXT NOT NULL,
    site_key        TEXT NOT NULL,
    last_seen       INTEGER
);

CREATE TABLE IF NOT EXISTS tickets (
    id              INTEGER PRIMARY KEY,
    account_id      INTEGER NOT NULL REFERENCES accounts(id),
    site_id         INTEGER NOT NULL REFERENCES sites(id),
    ticket_no       TEXT NOT NULL,
    weighed_at      TEXT NOT NULL,
    truck           TEXT,
    hauler          TEXT,
    driver          TEXT,
    material        TEXT,
    gross_lb        INTEGER NOT NULL,
    tare_lb         INTEGER NOT NULL,
    net_lb          INTEGER NOT NULL,
    note            TEXT,
    status          TEXT NOT NULL DEFAULT 'open',
    billed_at       INTEGER,
    UNIQUE (site_id, ticket_no)
);

CREATE INDEX IF NOT EXISTS ix_tickets_acct ON tickets (account_id, weighed_at);

CREATE TABLE IF NOT EXISTS webhook_queue (
    id              INTEGER PRIMARY KEY,
    account_id      INTEGER NOT NULL REFERENCES accounts(id),
    body            TEXT NOT NULL,
    tries           INTEGER NOT NULL DEFAULT 0,
    next_try        INTEGER NOT NULL
);
"""


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DB_PATH"], timeout=10)
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db


def close_db(_exc=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    get_db().executescript(SCHEMA)
    get_db().commit()
```

## sync.py

[Open the file](inputs/sync.py) · Python code, 7 KB

```
"""Ticket uploads from the scale house agents, and customer webhooks.

Agents post to /sync/v1/tickets. Customers can have each new ticket pushed
to their own accounting or dispatch system by webhook (new in 2.4).
"""
import base64
import hashlib
import hmac
import json
import os
import random
import secrets
import time

import requests
import urllib3
from flask import Blueprint, abort, current_app, g, jsonify, request

from auth import role_required
from db import get_db

bp = Blueprint("sync", __name__)

PHOTO_SLOTS = ("front", "rear", "plate")
MAX_SKEW = 300          # seconds an agent's clock may be off
MAX_TRIES = 8

# half the customer endpoints are on self-signed certs and it fills the log
urllib3.disable_warnings()


# ---------------------------------------------------------------- agent uploads

def agent_site():
    """Work out which scale house is calling."""
    code = request.headers.get("X-Site-Code", "")
    site = get_db().execute("SELECT * FROM sites WHERE site_code = ?", (code,)).fetchone()
    if site is None:
        abort(401, "Unknown site")

    sig = request.headers.get("X-Signature")
    if sig:
        stamp = request.headers.get("X-Timestamp", "0")
        if not stamp.isdigit() or abs(time.time() - int(stamp)) > MAX_SKEW:
            abort(401, "Clock is off or request is too old")
        signed = stamp.encode() + b"." + request.get_data()
        expected = hmac.new(site["site_key"].encode(), signed, hashlib.sha256).hexdigest()
        if sig != expected:
            abort(401, "Bad signature")
    else:
        # 2.x agents don't sign
        current_app.logger.info("unsigned upload from %s", code)
    return site


def save_photos(ticket_id, photos):
    folder = os.path.join(current_app.config["PHOTO_DIR"], str(ticket_id))
    os.makedirs(folder, exist_ok=True)
    for slot in PHOTO_SLOTS:
        if slot not in photos:
            continue
        raw = base64.b64decode(photos[slot])
        if raw[:3] != b"\xff\xd8\xff":
            continue        # not a JPEG
        with open(os.path.join(folder, f"{slot}.jpg"), "wb") as fh:
            fh.write(raw)


@bp.post("/sync/v1/tickets")
def upload_tickets():
    site = agent_site()
    db = get_db()
    saved = 0
    for t in request.get_json()["tickets"]:
        gross, tare = int(t["gross_lb"]), int(t["tare_lb"])
        # same ticket number again means the operator corrected it
        row = db.execute(
            "INSERT INTO tickets (account_id, site_id, ticket_no, weighed_at, truck, hauler,"
            " driver, material, gross_lb, tare_lb, net_lb, note)"
            " VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)"
            " ON CONFLICT (site_id, ticket_no) DO UPDATE SET"
            " weighed_at = excluded.weighed_at, truck = excluded.truck,"
            " hauler = excluded.hauler, driver = excluded.driver,"
            " material = excluded.material, gross_lb = excluded.gross_lb,"
            " tare_lb = excluded.tare_lb, net_lb = excluded.net_lb, note = excluded.note"
            " RETURNING id",
            (site["account_id"], site["id"], str(t["ticket_no"]), t["weighed_at"],
             t.get("truck"), t.get("hauler"), t.get("driver"), t.get("material"),
             gross, tare, gross - tare, t.get("note")),
        ).fetchone()
        save_photos(row["id"], t.get("photos") or {})
        queue_webhook(db, site["account_id"], {
            "event": "ticket.saved", "site": site["site_code"], "ticket_no": t["ticket_no"],
            "weighed_at": t["weighed_at"], "truck": t.get("truck"), "hauler": t.get("hauler"),
            "material": t.get("material"), "net_lb": gross - tare,
        })
        saved += 1
    db.execute("UPDATE sites SET last_seen = ? WHERE id = ?", (int(time.time()), site["id"]))
    db.commit()
    return jsonify(saved=saved)


# ---------------------------------------------------------------- webhook settings

@bp.put("/webhook")
@role_required("manager")
def set_webhook():
    url = str(request.get_json().get("url", "")).strip()
    if not url.startswith(("http://", "https://")):
        abort(400, "Address must start with http:// or https://")
    key = secrets.token_hex(32)
    db = get_db()
    db.execute("UPDATE accounts SET webhook_url = ?, webhook_key = ? WHERE id = ?",
               (url, key, g.user["account_id"]))
    db.commit()
    # shown once, the customer uses it to check our signature
    return jsonify(ok=True, key=key)


@bp.post("/webhook/test")
@role_required("manager")
def test_webhook():
    acct = get_db().execute("SELECT * FROM accounts WHERE id = ?",
                            (g.user["account_id"],)).fetchone()
    if not acct["webhook_url"]:
        abort(400, "Set an address first")
    body = json.dumps({"event": "test", "sent_at": int(time.time())})
    try:
        r = requests.post(acct["webhook_url"], data=body, headers=sign(acct, body),
                          timeout=10, verify=False)
    except requests.RequestException as exc:
        return jsonify(ok=False, error=str(exc)), 502
    # show them what their end said, saves a support call
    return jsonify(ok=r.ok, status=r.status_code, response=r.text[:4000])


# ---------------------------------------------------------------- webhook delivery

def sign(acct, body):
    mac = hmac.new(acct["webhook_key"].encode(), body.encode(), hashlib.sha256).hexdigest()
    return {"Content-Type": "application/json", "X-HaulerLink-Signature": mac}


def queue_webhook(db, account_id, event):
    acct = db.execute("SELECT webhook_url FROM accounts WHERE id = ?", (account_id,)).fetchone()
    if acct["webhook_url"]:
        db.execute("INSERT INTO webhook_queue (account_id, body, next_try) VALUES (?, ?, ?)",
                   (account_id, json.dumps(event), int(time.time())))


def flush_webhooks():
    """Send what is due. Run every minute by haulerlink-webhooks.timer."""
    db = get_db()
    due = db.execute("SELECT * FROM webhook_queue WHERE next_try <= ? ORDER BY id LIMIT 200",
                     (int(time.time()),)).fetchall()
    for job in due:
        acct = db.execute("SELECT * FROM accounts WHERE id = ?", (job["account_id"],)).fetchone()
        sent = False
        try:
            r = requests.post(acct["webhook_url"], data=job["body"], headers=sign(acct, job["body"]),
                              timeout=10, verify=False)
            sent = r.ok
        except Exception:
            pass
        if sent or job["tries"] + 1 >= MAX_TRIES:
            db.execute("DELETE FROM webhook_queue WHERE id = ?", (job["id"],))
        else:
            # back off, with some spread so they don't all retry together
            wait = 60 * 2 ** job["tries"] + random.randint(0, 30)
            db.execute("UPDATE webhook_queue SET tries = tries + 1, next_try = ? WHERE id = ?",
                       (int(time.time()) + wait, job["id"]))
        db.commit()
```

## tickets.py

[Open the file](inputs/tickets.py) · Python code, 7 KB

```
"""Ticket search, detail, photos, PDF and CSV export."""
import csv
import hashlib
import io
import os
import subprocess
import time

from flask import (Blueprint, Response, abort, current_app, g, jsonify,
                   render_template_string, request, send_file)

from auth import login_required, role_required
from db import get_db

bp = Blueprint("tickets", __name__)

PAGE_SIZE = 50
EXPORT_LIMIT = 20000

PDF_TEMPLATE = """<!doctype html>
<html><head><meta charset="utf-8"><title>Ticket {{ t.ticket_no }}</title>
<style>body{font:12pt Arial} td{padding:3pt 12pt 3pt 0} .n{font-weight:bold}</style></head>
<body>
<h2>{{ t.account_name }}</h2>
<p>{{ t.site_name }} &nbsp; Ticket {{ t.ticket_no }} &nbsp; {{ t.weighed_at }}</p>
<table>
<tr><td>Truck</td><td>{{ t.truck }}</td></tr>
<tr><td>Hauler</td><td>{{ t.hauler }}</td></tr>
<tr><td>Driver</td><td>{{ t.driver }}</td></tr>
<tr><td>Material</td><td>{{ t.material }}</td></tr>
<tr><td>Gross</td><td>{{ t.gross_lb }} lb</td></tr>
<tr><td>Tare</td><td>{{ t.tare_lb }} lb</td></tr>
<tr class="n"><td>Net</td><td>{{ t.net_lb }} lb ({{ '%.2f' | format(t.net_lb / 2000) }} tn)</td></tr>
</table>
<p>{{ t.note or '' }}</p>
</body></html>"""


# ---------------------------------------------------------------- helpers

def account_scope():
    """WHERE fragment and values that limit a query to what this user may see."""
    if g.user["role"] == "support":
        return "1 = 1", []
    return "t.account_id = ?", [g.user["account_id"]]


def load_ticket(ticket_id):
    scope, values = account_scope()
    row = get_db().execute(
        f"SELECT t.*, s.name AS site_name FROM tickets t JOIN sites s ON s.id = t.site_id WHERE t.id = ? AND {scope}",
        [ticket_id] + values,
    ).fetchone()
    if row is None:
        abort(404)
    return row


def build_filter():
    """Turn the search form into a WHERE clause."""
    scope, values = account_scope()
    where = [scope]
    for arg, clause in (
        ("from", "t.weighed_at >= ?"),
        ("to", "t.weighed_at < ?"),
        ("truck", "t.truck = ?"),
        ("material", "t.material = ?"),
        ("status", "t.status = ?"),
    ):
        val = request.args.get(arg)
        if val:
            where.append(clause)
            values.append(val)
    hauler = request.args.get("hauler")
    if hauler:
        where.append("t.hauler LIKE ?")
        values.append(f"%{hauler}%")
    return " AND ".join(where), values


# ---------------------------------------------------------------- search and detail

@bp.get("/tickets")
@login_required
def list_tickets():
    where, values = build_filter()
    page = max(request.args.get("page", 1, type=int), 1)
    # grid sends the column it was clicked on, e.g. sort=t.net_lb or sort=s.name
    sort = request.args.get("sort", "t.weighed_at")
    direction = "ASC" if request.args.get("dir") == "asc" else "DESC"

    sql = f"SELECT t.id, t.ticket_no, t.weighed_at, t.truck, t.hauler, t.material, t.net_lb, t.status, s.name AS site_name FROM tickets t JOIN sites s ON s.id = t.site_id WHERE {where} ORDER BY {sort} {direction} LIMIT ? OFFSET ?"
    rows = get_db().execute(sql, values + [PAGE_SIZE, (page - 1) * PAGE_SIZE]).fetchall()
    return jsonify(page=page, tickets=[dict(r) for r in rows])


@bp.get("/tickets/<int:ticket_id>")
@login_required
def ticket_detail(ticket_id):
    t = load_ticket(ticket_id)
    folder = os.path.join(current_app.config["PHOTO_DIR"], str(t["id"]))
    photos = sorted(os.listdir(folder)) if os.path.isdir(folder) else []
    return jsonify(ticket=dict(t), photos=photos)


@bp.get("/tickets/<int:ticket_id>/photo")
@login_required
def ticket_photo(ticket_id):
    t = load_ticket(ticket_id)
    name = request.args.get("name", "front.jpg")
    path = os.path.join(current_app.config["PHOTO_DIR"], str(t["id"]), name)
    if not os.path.isfile(path):
        abort(404)
    return send_file(path, mimetype="image/jpeg", max_age=3600)


@bp.get("/tickets/<int:ticket_id>/pdf")
@login_required
def ticket_pdf(ticket_id):
    # new in 2.4, replaces the reprint button that went through the scale house PC
    t = get_db().execute(
        "SELECT t.*, s.name AS site_name, a.name AS account_name FROM tickets t"
        " JOIN sites s ON s.id = t.site_id JOIN accounts a ON a.id = t.account_id"
        " WHERE t.id = ?",
        (ticket_id,),
    ).fetchone()
    if t is None:
        abort(404)
    html = render_template_string(PDF_TEMPLATE, t=dict(t))
    done = subprocess.run(
        ["wkhtmltopdf", "--quiet", "--disable-javascript", "--disable-local-file-access", "-", "-"],
        input=html.encode("utf-8"), stdout=subprocess.PIPE, timeout=30, check=True,
    )
    return Response(done.stdout, mimetype="application/pdf", headers={
        "Content-Disposition": f'inline; filename="ticket-{t["id"]}.pdf"',
    })


# ---------------------------------------------------------------- changes

@bp.post("/tickets/<int:ticket_id>/void")
@role_required("manager", "support")
def void_ticket(ticket_id):
    t = load_ticket(ticket_id)
    if t["billed_at"]:
        abort(409, "Ticket is already billed")
    db = get_db()
    db.execute("UPDATE tickets SET status = 'void' WHERE id = ?", (t["id"],))
    db.commit()
    current_app.logger.info("ticket %s voided by user %s", t["id"], g.user["id"])
    return jsonify(ok=True)


@bp.post("/tickets/billed")
@role_required("manager")
def mark_billed():
    ids = request.get_json().get("ids", [])
    if not isinstance(ids, list) or not 1 <= len(ids) <= 500:
        abort(400, "Send 1 to 500 ticket ids")
    marks = ",".join("?" * len(ids))
    db = get_db()
    cur = db.execute(
        f"UPDATE tickets SET status = 'billed', billed_at = ? WHERE status = 'open' AND account_id = ? AND id IN ({marks})",
        [int(time.time()), g.user["account_id"]] + ids,
    )
    db.commit()
    return jsonify(updated=cur.rowcount)


# ---------------------------------------------------------------- export

@bp.get("/tickets/export.csv")
@login_required
def export_csv():
    where, values = build_filter()
    rows = get_db().execute(
        f"SELECT t.*, s.name AS site_name FROM tickets t JOIN sites s ON s.id = t.site_id WHERE {where} ORDER BY t.weighed_at LIMIT ?",
        values + [EXPORT_LIMIT],
    ).fetchall()

    out = io.StringIO()
    w = csv.writer(out)
    w.writerow(["Site", "Ticket", "Weighed", "Truck", "Hauler", "Driver", "Material",
                "Gross lb", "Tare lb", "Net lb", "Status", "Note"])
    for r in rows:
        w.writerow([r["site_name"], r["ticket_no"], r["weighed_at"], r["truck"], r["hauler"],
                    r["driver"], r["material"], r["gross_lb"], r["tare_lb"], r["net_lb"],
                    r["status"], r["note"]])
    body = out.getvalue().encode("utf-8-sig")

    # lets the browser skip the download when nothing changed
    etag = hashlib.md5(body).hexdigest()
    resp = Response(body, mimetype="text/csv", headers={
        "Content-Disposition": "attachment; filename=tickets.csv",
        "Cache-Control": "private, no-cache",
    })
    resp.set_etag(etag)
    return resp.make_conditional(request)
```
