"""Corrections entered as data (TR-114 section 5)."""
import csv
import datetime as dt
import io

from tr_db import now, site_code

COLUMNS = ["corr_id", "kind", "site", "tank", "disp", "grade", "to_site", "to_tank", "record",
           "product", "field", "date", "original", "corrected", "reason", "evidence",
           "entered_by", "entered_at"]

# kind: (columns that must be filled, plain description used on the report)
KINDS = {
    "bol_value": (["record", "product", "field", "original", "corrected"], "Bill of lading corrected"),
    "bol_drop": (["record", "product", "corrected"], "Drop date entered for a bill of lading"),
    "meter_change": (["site", "disp", "grade", "date", "original", "corrected"], "Dispenser head changed"),
    "totalizer": (["site", "disp", "grade", "date", "original", "corrected"], "Totalizer reading corrected"),
    "reading": (["site", "tank", "date", "original", "corrected"], "Tank reading corrected"),
    "console_capacity": (["site", "tank", "date", "original", "corrected"],
                         "Console set up with wrong tank size; gallons taken from height and tank chart"),
    "meter_test": (["site", "tank", "date", "corrected"], "Meter-test product put back in tank"),
    "transfer": (["site", "tank", "to_site", "to_tank", "date", "corrected"], "Tank-to-tank transfer"),
}
BOL_FIELDS = {"site": "site", "product": "product", "gross_gal": "gross",
              "net_gal_60": "net", "load_dt": "load_at"}


def split_record(rec):
    """'GJ451740/0' is bill GJ451740, revision 0."""
    no, _, rev = rec.partition("/")
    return no.strip(), int(rev or 0)


def same(a, b):
    try:
        return abs(float(a) - float(b)) < 0.051
    except ValueError:
        return str(a).strip() == str(b).strip()


def check(con, c):
    """Raises ValueError unless the correction is complete and fits the source record."""
    if c["kind"] not in KINDS:
        raise ValueError("unknown kind %r (use one of %s)" % (c["kind"], ", ".join(KINDS)))
    for f in ["corr_id", "reason", "evidence", "entered_by"] + KINDS[c["kind"]][0]:
        if not c[f]:
            raise ValueError("%s is blank" % f)
    k = c["kind"]
    if c["date"]:
        dt.date.fromisoformat(c["date"])
    if k in ("bol_value", "bol_drop"):
        no, rev = split_record(c["record"])
        rows = con.execute("SELECT * FROM bol WHERE bol_no=? AND rev=? AND product=?",
                           (no, rev, c["product"])).fetchall()
        if not rows:
            raise ValueError("no bill %s rev %d for %s in the database" % (no, rev, c["product"]))
        if k == "bol_drop":
            dt.date.fromisoformat(c["corrected"])
        else:
            if c["field"] not in BOL_FIELDS:
                raise ValueError("field must be one of " + ", ".join(BOL_FIELDS))
            if c["field"] == "load_dt":
                dt.datetime.strptime(c["corrected"], "%Y-%m-%d %H:%M")
            elif c["field"].endswith(("gal", "60")):
                float(c["corrected"])
            if not any(same(r[BOL_FIELDS[c["field"]]], c["original"]) for r in rows):
                raise ValueError("the bill does not show %s = %s" % (c["field"], c["original"]))
        return
    tank = "SELECT * FROM tanks WHERE site=? AND tank=?"
    if c["tank"] and not con.execute(tank, (c["site"], int(c["tank"]))).fetchone():
        raise ValueError("no tank %s at site %s" % (c["tank"], c["site"]))
    if c["to_tank"] and not con.execute(tank, (c["to_site"], int(c["to_tank"]))).fetchone():
        raise ValueError("no tank %s at site %s" % (c["to_tank"], c["to_site"]))
    float(c["corrected"])
    if c["original"]:
        float(c["original"])
    if k == "totalizer":
        rows = con.execute("SELECT value FROM totals WHERE site=? AND disp=? AND grade=? AND bday=?",
                           (c["site"], c["disp"], c["grade"], c["date"])).fetchall()
        if not any(same(r["value"], c["original"]) for r in rows):
            raise ValueError("no totalizer reading of %s on %s" % (c["original"], c["date"]))
    if k == "meter_change" and not con.execute(
            "SELECT 1 FROM totals WHERE site=? AND disp=? AND grade=?",
            (c["site"], c["disp"], c["grade"])).fetchone():
        raise ValueError("no totalizer at site %s dispenser %s grade %s" % (c["site"], c["disp"], c["grade"]))
    if k == "reading":
        rows = con.execute("SELECT t.tc FROM polls p JOIN poll_tanks t USING (poll_id) WHERE p.site=?"
                           " AND p.bday=? AND p.complete=1 AND t.tank=?",
                           (c["site"], c["date"], int(c["tank"]))).fetchall()
        if not any(same(r["tc"], c["original"]) for r in rows):
            raise ValueError("no TC VOLUME of %s on %s" % (c["original"], c["date"]))
    if k == "console_capacity":
        r = con.execute("SELECT 1 FROM polls p JOIN poll_tanks t USING (poll_id) WHERE p.site=? AND"
                        " t.tank=? AND p.bday>=? AND abs(t.volume+t.ullage-?)<=1",
                        (c["site"], int(c["tank"]), c["date"], float(c["original"]))).fetchone()
        if not r:
            raise ValueError("no reading from %s on with VOLUME + ULLAGE = %s" % (c["date"], c["original"]))


def load_file(con, path, log):
    """Enters every correction in a CSV file. Returns the number refused."""
    with open(path, "rb") as f:
        text = f.read().decode("utf-8-sig")
    rd = csv.DictReader(io.StringIO(text, newline=""))
    missing = [c for c in COLUMNS if c not in (rd.fieldnames or [])]
    if missing:
        log.error("%s: columns missing: %s", path, ", ".join(missing))
        return 1
    refused = entered = held = 0
    for r in rd:
        c = {k: (r[k] or "").strip() for k in COLUMNS}
        for k in ("site", "to_site"):
            c[k] = site_code(c[k]) if c[k] else ""
        c["product"], c["grade"] = c["product"].upper(), c["grade"].upper()
        if c["kind"] == "bol_value" and c["field"] == "site":
            c["original"], c["corrected"] = site_code(c["original"]), site_code(c["corrected"])
        old = con.execute("SELECT * FROM corrections WHERE corr_id=?", (c["corr_id"],)).fetchone()
        if old:
            if all(old[k] == c[k] for k in COLUMNS if k != "entered_at"):
                held += 1
            else:
                refused += 1
                log.error("Correction %s refused: that number is already used for a different entry."
                          " Withdraw it and enter the new one under a new number.", c["corr_id"])
            continue
        c["entered_at"] = c["entered_at"] or now()
        try:
            check(con, c)
        except ValueError as e:
            refused += 1
            log.error("Correction %s refused: %s", c["corr_id"] or "(no number)", e)
            continue
        with con:
            con.execute("INSERT INTO corrections (%s) VALUES (%s)"
                        % (",".join(COLUMNS), ",".join("?" * len(COLUMNS))), [c[k] for k in COLUMNS])
        entered += 1
    log.info("Corrections: %d entered, %d already held, %d refused", entered, held, refused)
    return refused


def withdraw(con, corr_id, who, why, log):
    """A correction is never deleted. It stays on file, marked withdrawn."""
    with con:
        n = con.execute("UPDATE corrections SET withdrawn_by=?, withdrawn_at=?, withdrawn_reason=?"
                        " WHERE corr_id=? AND withdrawn_at IS NULL", (who, now(), why, corr_id)).rowcount
    if not n:
        log.error("No active correction numbered %s", corr_id)
        return 1
    log.info("Correction %s withdrawn by %s: %s", corr_id, who, why)
    return 0
