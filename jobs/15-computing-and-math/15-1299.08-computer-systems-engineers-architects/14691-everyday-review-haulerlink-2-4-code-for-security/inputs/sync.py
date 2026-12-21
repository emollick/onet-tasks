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
