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
