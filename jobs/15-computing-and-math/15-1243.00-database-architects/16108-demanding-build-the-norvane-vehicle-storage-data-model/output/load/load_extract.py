#!/usr/bin/env python3
"""load_extract.py   Build the Norvane storage database, or add a monthly extract to it.

  python load_extract.py DATABASE.db EXTRACT_FOLDER --extracted "2026-07-14 06:00"

--extracted is the Eastern time at which HPVS pulled the extract.
If DATABASE.db does not exist it is built first from 01_schema.sql to 04_metadata.sql, which must sit beside this script.

What it does
  * Everything happens in one transaction. If anything is refused, nothing is kept.
  * Extracts may overlap. Rows already held are compared and skipped, new rows are added.
  * The same extract loaded twice changes nothing.
  * A row that differs from one already held stops the load, because yard events, tariff rows and invoices never change.
  * A code that is not in its code table stops the load with the name of the table. Add the code and run again.
    New models and size classes are added from the tariff and manifest without help.

Needs Python 3.8+ and openpyxl. Work on a copy on a local disk, then put the finished file back on the shared drive.
"""
import argparse, csv, glob, hashlib, json, os, sqlite3, sys
from collections import defaultdict
from decimal import Decimal
import openpyxl

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = ["01_schema.sql", "02_reference.sql", "03_views.sql", "04_metadata.sql"]
CSV_FILES = ["voyage_manifest.csv", "yard_event.csv", "hold.csv", "hold_audit.csv"]


class Stop(Exception):
    pass


# ---------------------------------------------------------------- reading
def read_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return [{k: (v if v != "" else None) for k, v in r.items()} for r in csv.DictReader(f)]


def read_sheet(path, name):
    ws = openpyxl.load_workbook(path, data_only=True)[name]
    rows = list(ws.iter_rows(values_only=True))
    h = next(i for i, r in enumerate(rows) if r[0] and len([c for c in r if c is not None]) > 1)
    return [dict(zip(rows[h], r)) for r in rows[h + 1:] if r[0] is not None]


def cents(v):
    d = Decimal(str(v)) * 100
    if d != d.quantize(Decimal(1)):
        raise Stop(f"amount {v} is not a whole number of cents")
    return int(d)


def day(v):
    return v.strftime("%Y-%m-%d") if hasattr(v, "strftime") else str(v)[:10]


def stamp(v):
    return v.strftime("%Y-%m-%d %H:%M:%S") if hasattr(v, "strftime") else str(v)


def num(v):
    return None if v is None else int(v)


# ---------------------------------------------------------------- writing
class Loader:
    def __init__(self, con, batch_id):
        self.con, self.batch, self.added, self.notes = con, batch_id, defaultdict(int), []

    def add(self, table, key, row, on_change="stop"):
        """Insert one row unless it is already held. Returns True if it was added."""
        where = " AND ".join(f"{k} = ?" for k in key)
        cur = self.con.execute(f"SELECT {', '.join(row)} FROM {table} WHERE {where}", [row[k] for k in key]).fetchone()
        if cur is not None:
            diff = [f"{c}: held {h!r}, extract {n!r}" for c, h, n in zip(row, cur, row.values()) if h != n]
            if diff:
                text = f"{table} {[row[k] for k in key]} differs from the row already held ({'; '.join(diff)})"
                if on_change == "stop":
                    raise Stop(text)
                self.notes.append(text + ". Kept the row already held.")
            return False
        full = dict(row, load_batch_id=self.batch)
        try:
            self.con.execute(f"INSERT INTO {table} ({', '.join(full)}) VALUES ({', '.join('?' * len(full))})", list(full.values()))
        except sqlite3.IntegrityError as e:
            raise Stop(f"{e}\n      row refused: {table} {row}")
        self.added[table] += 1
        return True

    def to_utc(self, text, zone="America/New_York"):
        r = self.con.execute(
            "SELECT datetime(?1, (-utc_offset_minute_qty) || ' minutes') FROM time_zone_offset WHERE time_zone_cd = ?2 "
            "AND datetime(?1, (-utc_offset_minute_qty) || ' minutes') >= offset_start_ts ORDER BY offset_start_ts DESC LIMIT 1",
            (text, zone)).fetchone()
        if not r or not r[0]:
            raise Stop(f"cannot read {text!r} as a {zone} time")
        return r[0]


def load_manifest(L, rows):
    for r in rows:
        L.add("model", ["model_cd"], dict(model_cd=r["model_cd"], cust_cd=r["cust_cd"], model_name=r["model_name"]))
        L.add("voyage", ["voyage_no"], dict(voyage_no=r["voyage_no"], vessel_name=r["vessel_name"], pol_cd=r["pol_cd"],
                                            pod_cd=r["pod_cd"], arrival_dt=r["arrival_dt"]))
        L.add("unit", ["vin"], dict(vin=r["vin"], cust_cd=r["cust_cd"], voyage_no=r["voyage_no"], model_cd=r["model_cd"],
                                    model_year_no=num(r["model_yr"]), spec_cd=r["spec_cd"], order_type_cd=r["order_type"],
                                    color_name=r["color"], dealer_name=r["dest_dealer"], bl_no=r["bl_no"]), on_change="note")


def load_tariff(L, path):
    size = lambda c: L.add("size_class", ["size_class_cd"], dict(size_class_cd=c, size_class_name=f"Size Class {c}"))
    common = lambda r: dict(effective_from_dt=day(r["eff_from_dt"]), entered_ts=stamp(r["entered_ts"]), source_ref_text=r["source_ref"])
    for r in sorted(read_sheet(path, "storage_rate"), key=lambda r: (r["size_class"], day(r["eff_from_dt"]), stamp(r["entered_ts"]), r["from_day"])):
        need_customer(L, r); size(r["size_class"])
        L.add("storage_rate", ["rate_id"], dict(rate_id=r["rate_id"], cust_cd=r["cust_cd"], size_class_cd=r["size_class"], from_day_no=num(r["from_day"]),
                                                to_day_no=num(r["to_day"]), rate_cent_amt=cents(r["rate_usd"]), **common(r)))
    for r in read_sheet(path, "free_time"):
        need_customer(L, r); size(r["size_class"])
        L.add("free_time", ["free_id"], dict(free_id=r["free_id"], cust_cd=r["cust_cd"], size_class_cd=r["size_class"], free_day_qty=num(r["free_days"]), **common(r)))
    for r in read_sheet(path, "model_class"):
        need_customer(L, r); size(r["size_class"])
        L.add("model", ["model_cd"], dict(model_cd=r["model_cd"], cust_cd=r["cust_cd"], model_name=r["model_name"]))
        L.add("model_class", ["map_id"], dict(map_id=r["map_id"], cust_cd=r["cust_cd"], model_cd=r["model_cd"], size_class_cd=r["size_class"], **common(r)))


def need_customer(L, r):
    if not L.con.execute("SELECT 1 FROM customer WHERE cust_cd = ?", (r["cust_cd"],)).fetchone():
        raise Stop("the extract holds another customer's rows. Delete it and ask HPVS for a customer-only extract (prepare_extract.py)")


def load_events(L, rows):
    for r in sorted(rows, key=lambda r: int(r["event_id"])):
        L.add("yard_event", ["event_id"], dict(event_id=int(r["event_id"]), scanned_vin=r["vin"], event_cd=r["event_cd"], event_ts=r["event_ts"],
              recorded_ts=r["recorded_ts"], ref_event_id=num(r["ref_event_id"]), corrected_vin=r["new_vin"], voyage_no=r["voyage_no"],
              terminal_cd=r["terminal_cd"], bay_no=r["location_cd"], device_no=r["device_id"], cust_cd=r["cust_cd"], remark_text=r["remarks"]))


def load_holds(L, holds, audit):
    """Turn the hold row as it stands, plus the change log, into one hold_version row per state the hold has been in."""
    COLS = ("resp_party", "placed_ts", "released_ts")
    log = defaultdict(list)
    for a in audit:
        log[int(a["hold_id"])].append(a)
    now = {int(h["hold_id"]): h for h in holds}
    for hid, changes in log.items():
        for a in changes:
            if a["op"] == "D" and hid not in now:
                now[hid] = {k: (v if v != "" else None) for k, v in json.loads(a["old_value"]).items()}
    default = dict(L.con.execute("SELECT hold_cd, default_party_cd FROM hold_code"))
    log_start = L.con.execute("SELECT s.hold_log_start_ts FROM source_system s JOIN load_batch b USING (source_system_cd) WHERE b.load_batch_id = ?", (L.batch,)).fetchone()[0]
    for hid in log:
        if hid not in now:
            raise Stop(f"hold_audit names hold {hid}, which is not in hold.csv and was not deleted")
    for hid, h in sorted(now.items()):
        changes = sorted(log.get(hid, []), key=lambda a: (a["changed_ts"], int(a["audit_id"])))
        deleted = bool(changes) and changes[-1]["op"] == "D"
        known = L.con.execute("SELECT party_cd, placed_ts, released_ts, deleted_flag, recorded_ts FROM hold_version WHERE hold_id = ? "
                              "ORDER BY recorded_ts DESC LIMIT 1", (hid,)).fetchone()
        L.add("hold", ["hold_id"], dict(hold_id=hid, vin=h["vin"], hold_cd=h["hold_cd"], created_ts=h["created_ts"], remark_text=h["remarks"]), on_change="note")
        version = lambda ts, s, gone, inferred, aid: L.add("hold_version", ["hold_id", "recorded_ts"], dict(hold_id=hid, recorded_ts=ts,
            party_cd=s["resp_party"], placed_ts=s["placed_ts"], released_ts=s["released_ts"], deleted_flag=gone, inferred_flag=inferred, audit_id=aid))
        if known:                                   # carry on from the last state held
            state = dict(zip(COLS, known[:3]))
            changes = [a for a in changes if a["changed_ts"] > known[4]]
            deleted = deleted or bool(known[3])
        else:                                       # undo the logged changes to find the state before the first of them
            state = {c: h[c] for c in COLS}
            for a in reversed(changes):
                if a["op"] == "U":
                    if state[a["column_name"]] != a["new_value"]:
                        raise Stop(f"hold {hid}: change log entry {a['audit_id']} does not lead to the hold as it stands")
                    state[a["column_name"]] = a["old_value"]
            first = dict(resp_party=default.get(h["hold_cd"]), placed_ts=h["placed_ts"], released_ts=None)
            if changes or state == first or h["last_updated_ts"] == h["created_ts"]:
                version(h["created_ts"], state, 0, int(state != first and h["created_ts"] < log_start), None)
            else:
                # Changed without a log entry. A hold starts open, against the party its code names, and the row was last
                # changed at last_updated_ts. That is all the source can say.
                if h["last_updated_ts"] >= log_start:
                    L.notes.append(f"hold {hid} changed at {h['last_updated_ts']} with no entry in the change log")
                version(h["created_ts"], first, 0, 1, None)
                version(h["last_updated_ts"], state, 0, 1, None)
        by_ts = defaultdict(list)
        for a in changes:
            by_ts[a["changed_ts"]].append(a)
        for ts, group in sorted(by_ts.items()):
            for a in group:
                if a["op"] == "U":
                    state[a["column_name"]] = a["new_value"]
            version(ts, state, int(group[-1]["op"] == "D"), 0, int(group[-1]["audit_id"]))
        if not deleted and any(state[c] != h[c] for c in COLS):
            raise Stop(f"hold {hid} as extracted does not match its change log: log gives {state}. Ask HPVS for the missing hold_audit rows")


def load_invoices(L, path, run_zone):
    lines = defaultdict(list)
    for r in read_sheet(path, "Lines"):
        lines[r["invoice_no"]].append(r)
    for h in read_sheet(path, "Register"):
        no, ctype = h["invoice_no"], h["charge type"].upper()
        rows = lines.pop(no, [])
        if len(rows) != int(h["lines"]):
            raise Stop(f"{no}: the register says {h['lines']} lines, the file has {len(rows)}")
        for r in rows:
            L.add("invoice_line", ["invoice_no", "line_no"], dict(invoice_no=no, line_no=num(r["line_no"]), vin=r["vin"], model_cd=r["model_cd"], size_class_cd=r["size_class"],
                  receipt_dt=day(r["receipt_dt"]), chargeable_day_qty=num(r["chargeable_days"]), line_cent_amt=cents(r["amount_usd"])))
            for k in sorted(k for k in r if k.startswith("tier") and k.endswith("_days") and r[k]):
                L.add("invoice_line_tier", ["invoice_no", "line_no", "tier_no"], dict(invoice_no=no, line_no=num(r["line_no"]), tier_no=int(k[4:-5]), day_qty=num(r[k])))
        held = L.con.execute("SELECT run_time_zone_cd FROM invoice WHERE invoice_no = ?", (no,)).fetchone()
        # The header goes in last. From then on the database refuses any change to the invoice.
        L.add("invoice", ["invoice_no"], dict(invoice_no=no, cust_cd=L.con.execute("SELECT cust_cd FROM customer").fetchone()[0], charge_type_cd=ctype,
              billing_month_dt=f"{h['period']}-01", cut_off_ts=L.to_utc(stamp(h["record cut-off (ET)"])), issued_dt=day(h["issued"]), line_qty=len(rows),
              total_cent_amt=cents(h["total_usd"]), run_time_zone_cd=held[0] if held else run_zone, note_text=h["note"]))
    if lines:
        raise Stop(f"invoice lines with no register entry: {', '.join(lines)}")


# ---------------------------------------------------------------- checks
def check(con, new_invoices=(), accept=False):
    """Facts printed after every load. Anything wrong with the structure stops the load."""
    one = lambda q: con.execute(q).fetchone()[0]
    if con.execute("PRAGMA foreign_key_check").fetchone():
        raise Stop("foreign key check failed")
    built = {(n, c[1]) for n, in con.execute("SELECT name FROM sqlite_master WHERE type IN ('table', 'view') AND name NOT LIKE 'sqlite_%'").fetchall()
             for c in con.execute(f"PRAGMA table_info({n})")}
    described = set(con.execute("SELECT object_name, column_name FROM md_column"))
    if built != described or {n for n, _ in built} != {n for n, in con.execute("SELECT object_name FROM md_object")}:
        raise Stop(f"metadata does not match the database: {sorted(built ^ described)[:10]}")
    if one("SELECT MAX(calendar_dt) FROM calendar_day") < one("SELECT date(MAX(extract_ts)) FROM load_batch"):
        raise Stop("calendar_day ends before this extract; add dates")
    unpriced = one("SELECT COUNT(*) FROM v_data_exception WHERE exception_type_text = 'Chargeable day with no rate'")
    if unpriced:
        raise Stop(f"{unpriced} chargeable days have no rate. Add the missing model_class, free_time or storage_rate rows")
    print("\nInvoices                 invoiced    current  difference")
    for r in con.execute("SELECT invoice_no, invoiced_amt, current_charge_amt, difference_amt FROM v_invoice_balance ORDER BY 1"):
        print(f"  {r[0]:18}{r[1]:13,.2f}{r[2]:11,.2f}{r[3]:12,.2f}")
    off = dict(con.execute("SELECT invoice_no, COUNT(*) FROM v_difference_cause WHERE cause_cd = 'RUN' GROUP BY invoice_no"))
    print(f"  Lines where the billing run itself could not be reproduced: {sum(off.values())}")
    fresh = [f"{i} ({off[i]} lines)" for i in new_invoices if i in off]
    if fresh and not accept:
        raise Stop(f"the billing run behind {', '.join(fresh)} cannot be reproduced. If HPVS has corrected its clock, load with --run-clock America/New_York. "
                   "If that does not clear it, ask HPVS what the run did, then load with --accept-run to keep the invoice and show the rest under cause RUN")
    print("\nRecords that need a person (v_data_exception)")
    for r in con.execute("SELECT exception_type_text, COUNT(*) FROM v_data_exception GROUP BY 1 ORDER BY 1"):
        print(f"  {r[1]:5}  {r[0]}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("database"); p.add_argument("extract")
    p.add_argument("--extracted", required=True, metavar="'YYYY-MM-DD HH:MM'", help="when the extract was pulled, Eastern time")
    p.add_argument("--run-clock", default="UTC", help="time zone on which the billing run closed its days, for invoices new in this extract (UTC up to June 2026; America/New_York once HPVS corrects the run)")
    p.add_argument("--accept-run", action="store_true", help="load an invoice even though its billing run cannot be reproduced")
    a = p.parse_args()
    new = not os.path.exists(a.database) or os.path.getsize(a.database) == 0
    con = sqlite3.connect(a.database, isolation_level=None)
    con.execute("PRAGMA foreign_keys = ON")
    if con.execute("PRAGMA foreign_keys").fetchone()[0] != 1:
        sys.exit("This Python's SQLite cannot enforce foreign keys")
    try:
        files = [os.path.join(a.extract, f) for f in CSV_FILES + ["storage_tariff.xlsx"]] + sorted(glob.glob(os.path.join(a.extract, "*invoices*.xlsx")))
        missing = [f for f in files if not os.path.exists(f)]
        if missing:
            raise Stop(f"missing from the extract: {', '.join(missing)}")
        data = {f: read_csv(os.path.join(a.extract, f)) for f in CSV_FILES}
        con.execute("BEGIN")
        if new:
            for s in SCRIPTS:
                with open(os.path.join(HERE, s), encoding="utf-8") as f:
                    run_script(con, f.read())
        L = Loader(con, 0)
        for r in data["voyage_manifest.csv"] + [e for e in data["yard_event.csv"] if e["cust_cd"]]:
            need_customer(L, r)
        at = L.to_utc(a.extracted)
        digest = {os.path.basename(f): hashlib.sha256(open(f, "rb").read()).hexdigest() for f in files}
        before = {i for i, in con.execute("SELECT invoice_no FROM invoice")}
        held = con.execute("SELECT load_batch_id FROM load_batch WHERE extract_ts = ?", (at,)).fetchone()
        latest = con.execute("SELECT MAX(extract_ts) FROM load_batch").fetchone()[0]
        if held:
            if dict(con.execute("SELECT file_name, sha256_text FROM load_file WHERE load_batch_id = ?", held)) != digest:
                raise Stop(f"an extract pulled at {a.extracted} ET is already loaded and its files were different")
            con.execute("ROLLBACK")
            print(f"This extract is already loaded (batch {held[0]}). Nothing changed.")
            con.execute("BEGIN"); check(con); con.execute("ROLLBACK")
            return
        if latest and at < latest:
            raise Stop(f"this extract is older than one already loaded (pulled {latest} UTC). Load extracts in date order")
        L.batch = con.execute("SELECT COALESCE(MAX(load_batch_id), 0) + 1 FROM load_batch").fetchone()[0]
        con.execute("INSERT INTO load_batch (load_batch_id, source_system_cd, extract_ts) VALUES (?, 'YMS', ?)", (L.batch, at))
        load_manifest(L, data["voyage_manifest.csv"])
        load_tariff(L, os.path.join(a.extract, "storage_tariff.xlsx"))
        load_events(L, data["yard_event.csv"])
        load_holds(L, data["hold.csv"], data["hold_audit.csv"])
        for f in files[5:]:
            load_invoices(L, f, a.run_clock)
        for f in files:
            n = len(data[os.path.basename(f)]) if f.endswith(".csv") else sum(len(read_sheet(f, s)) for s in openpyxl.load_workbook(f, read_only=True).sheetnames)
            con.execute("INSERT INTO load_file VALUES (?, ?, ?, ?)", (L.batch, os.path.basename(f), n, digest[os.path.basename(f)]))
        print(f"Batch {L.batch}, pulled {at} UTC. Rows added:")
        for t, n in L.added.items():
            print(f"  {t:20}{n:7,}")
        for n in L.notes:
            print("  NOTE", n)
        check(con, [i for i, in con.execute("SELECT invoice_no FROM invoice ORDER BY 1") if i not in before], a.accept_run)
        con.execute("COMMIT")
        print("\nLoaded.")
    except (Stop, sqlite3.Error) as e:
        if con.in_transaction:
            con.execute("ROLLBACK")
        con.close()
        if new and os.path.exists(a.database):
            os.remove(a.database)
        sys.exit(f"\nSTOPPED, nothing was loaded: {e}")


def run_script(con, text):
    """Run a .sql file inside the open transaction (executescript would commit it)."""
    buf = ""
    for line in text.splitlines(True):
        buf += line
        if sqlite3.complete_statement(buf):
            con.execute(buf)
            buf = ""
    if buf.strip() and not all(l.strip().startswith("--") or not l.strip() for l in buf.splitlines()):
        raise Stop(f"unfinished statement in script: {buf[:80]!r}")


if __name__ == "__main__":
    main()
