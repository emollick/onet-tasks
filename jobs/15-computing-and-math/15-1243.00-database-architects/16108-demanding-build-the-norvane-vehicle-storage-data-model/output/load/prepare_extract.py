#!/usr/bin/env python3
"""prepare_extract.py   HPVS runs this before an extract leaves the building.

Copies one customer's rows, and only the columns the database uses, from a full yard and billing
extract into a new folder. That folder is what the customer receives and loads.

  python prepare_extract.py FULL_EXTRACT_FOLDER OUTPUT_FOLDER --cust NORV --vin-prefix YX7

Needs Python 3.8+ and openpyxl.
"""
import argparse, csv, glob, json, os, sys
import openpyxl

EVENT = ["event_id", "vin", "event_cd", "event_ts", "recorded_ts", "ref_event_id", "new_vin", "voyage_no",
         "terminal_cd", "location_cd", "device_id", "cust_cd", "remarks"]
HOLD = ["hold_id", "vin", "hold_cd", "resp_party", "placed_ts", "released_ts", "created_ts", "last_updated_ts", "remarks"]
AUDIT = ["audit_id", "hold_id", "op", "column_name", "old_value", "new_value", "changed_ts"]
MANIFEST = ["voyage_no", "vessel_name", "pol_cd", "pod_cd", "arrival_dt", "vin", "cust_cd", "model_cd", "model_name",
            "model_yr", "spec_cd", "order_type", "color", "dest_dealer", "bl_no"]
TARIFF = {
    "storage_rate": ["rate_id", "cust_cd", "size_class", "from_day", "to_day", "rate_usd", "eff_from_dt", "entered_ts", "source_ref"],
    "free_time": ["free_id", "cust_cd", "size_class", "free_days", "eff_from_dt", "entered_ts", "source_ref"],
    "model_class": ["map_id", "cust_cd", "model_cd", "model_name", "size_class", "eff_from_dt", "entered_ts", "source_ref"]}
REGISTER = ["invoice_no", "period", "charge type", "record cut-off (ET)", "issued", "lines", "total_usd", "note"]
LINES = ["invoice_no", "line_no", "vin", "model_cd", "size_class", "receipt_dt", "tier1_days", "tier2_days",
         "tier3_days", "chargeable_days", "amount_usd"]


def read_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def write_csv(path, cols, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, cols, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(f"  {os.path.basename(path):32}{len(rows):6} rows")


def sheet_rows(ws):
    """Rows of a sheet as dicts, taking the first row with no empty first cell and two or more values as the header."""
    rows = list(ws.iter_rows(values_only=True))
    h = next(i for i, r in enumerate(rows) if r[0] and len([c for c in r if c is not None]) > 1)
    return [dict(zip(rows[h], r)) for r in rows[h + 1:] if r[0] is not None]


def write_sheet(wb, title, cols, rows):
    ws = wb.create_sheet(title)
    ws.append(cols)
    for r in rows:
        ws.append([r.get(c) for c in cols])


def main():
    p = argparse.ArgumentParser()
    p.add_argument("source"); p.add_argument("target")
    p.add_argument("--cust", required=True); p.add_argument("--vin-prefix", required=True, action="append")
    a = p.parse_args()
    src = lambda n: os.path.join(a.source, n)
    out = lambda n: os.path.join(a.target, n)
    os.makedirs(a.target)

    manifest = [m for m in read_csv(src("voyage_manifest.csv")) if m["cust_cd"] == a.cust]
    vins = {m["vin"] for m in manifest}

    # The yard system leaves cust_cd blank when a scanned VIN is on no manifest. Such a row belongs to the customer
    # if its correction points at one of the customer's units, or if the VIN starts with the customer's prefix.
    mine, unplaced = [], []
    for e in read_csv(src("yard_event.csv")):
        if e["cust_cd"] == a.cust or (not e["cust_cd"] and (e["new_vin"] in vins or e["vin"][:3] in a.vin_prefix)):
            mine.append(e)
        elif not e["cust_cd"]:
            unplaced.append(e["event_id"])

    holds = [h for h in read_csv(src("hold.csv")) if h["vin"] in vins]
    hold_ids = {h["hold_id"] for h in holds}
    audit = []
    rows = read_csv(src("hold_audit.csv"))
    for r in rows:                                  # a deleted hold survives only as JSON in the log
        if r["op"] == "D" and json.loads(r["old_value"])["vin"] in vins:
            hold_ids.add(r["hold_id"])
    for r in rows:
        if r["hold_id"] in hold_ids:
            if r["op"] == "D":
                old = json.loads(r["old_value"])
                r["old_value"] = json.dumps({k: old[k] for k in HOLD})
            audit.append(r)

    print("Written to", a.target)
    write_csv(out("voyage_manifest.csv"), MANIFEST, manifest)
    write_csv(out("yard_event.csv"), EVENT, mine)
    write_csv(out("hold.csv"), HOLD, holds)
    write_csv(out("hold_audit.csv"), AUDIT, audit)

    wb_in = openpyxl.load_workbook(src("storage_tariff.xlsx"), data_only=True)
    wb = openpyxl.Workbook(); wb.remove(wb.active)
    for name, cols in TARIFF.items():
        write_sheet(wb, name, cols, [r for r in sheet_rows(wb_in[name]) if r["cust_cd"] == a.cust])
    wb.save(out("storage_tariff.xlsx"))

    for path in glob.glob(src("*invoices*.xlsx")):
        wb_in = openpyxl.load_workbook(path, data_only=True)
        wb = openpyxl.Workbook(); wb.remove(wb.active)
        write_sheet(wb, "Register", REGISTER, sheet_rows(wb_in["Register"]))
        lines = sheet_rows(wb_in["Lines"])
        stray = [l["vin"] for l in lines if l["vin"] not in vins and l["vin"][:3] not in a.vin_prefix]
        if stray:
            sys.exit(f"STOP: {os.path.basename(path)} has lines for units that are not this customer's")
        write_sheet(wb, "Lines", LINES, lines)
        wb.save(out(os.path.basename(path)))

    if unplaced:
        print(f"CHECK: {len(unplaced)} event(s) have no customer and were left out. Event ids: {', '.join(unplaced)}")


if __name__ == "__main__":
    main()
