"""Build the SQLite database from the exports."""
import datetime as dt
import sqlite3
from collections import defaultdict

from . import config as cfg
from . import load
from .genotype import check_plate, predict
from .status import decide

SCHEMA = """
CREATE TABLE build_info (item TEXT PRIMARY KEY, value TEXT);
CREATE TABLE antigen (antigen TEXT PRIMARY KEY, system TEXT, label_negative TEXT, label_positive TEXT,
    markers TEXT, sort INTEGER);
CREATE TABLE donor (donor_no TEXT PRIMARY KEY, abo TEXT, rh TEXT, donor_status TEXT, deferred_until TEXT,
    deferral_code TEXT, last_donation TEXT, last_procedure TEXT, next_eligible TEXT);
CREATE TABLE donor_number (number_used TEXT PRIMARY KEY, donor_no TEXT REFERENCES donor);
CREATE TABLE donation (din TEXT PRIMARY KEY, number_used TEXT, donor_no TEXT REFERENCES donor,
    collected TEXT, procedure TEXT, site TEXT);
CREATE TABLE array_plate (plate TEXT PRIMARY KEY, run_date TEXT, suite INTEGER, source_file TEXT,
    samples INTEGER, passed INTEGER, reason TEXT);
CREATE TABLE array_call (plate TEXT REFERENCES array_plate, well TEXT, din TEXT, marker TEXT, gene TEXT, cdna_change TEXT,
    as_exported TEXT, cdna_call TEXT, PRIMARY KEY (plate, well, marker));
CREATE TABLE determination (id INTEGER PRIMARY KEY, donor_no TEXT REFERENCES donor, antigen TEXT REFERENCES antigen,
    din TEXT REFERENCES donation, kind TEXT, method TEXT, test_date TEXT, reported TEXT, result TEXT,
    counted INTEGER, why_not_counted TEXT, note TEXT, source_ref TEXT);
CREATE TABLE antigen_status (donor_no TEXT REFERENCES donor, antigen TEXT REFERENCES antigen, status TEXT,
    reason TEXT, explanation TEXT, n_negative INTEGER, n_positive INTEGER, PRIMARY KEY (donor_no, antigen));
CREATE TABLE unit (din TEXT REFERENCES donation, container TEXT, donor_no TEXT REFERENCES donor, product TEXT, abo TEXT, rh TEXT,
    collected TEXT, expires_label TEXT, irradiated TEXT, expires_use TEXT, volume_ml INTEGER,
    status TEXT, location TEXT, frozen INTEGER, hold TEXT, PRIMARY KEY (din, container));
CREATE TABLE issue (id INTEGER PRIMARY KEY, kind TEXT, reference TEXT, detail TEXT);
CREATE INDEX ix_status ON antigen_status (antigen, status);
CREATE INDEX ix_det ON determination (donor_no, antigen);
CREATE INDEX ix_unit_donor ON unit (donor_no);
-- One row per container and antigen: the everyday query.
CREATE VIEW unit_antigen AS
    SELECT u.din, u.container, u.abo, u.rh, u.product, u.status AS unit_status, u.location, u.expires_use,
           u.irradiated, u.frozen, u.hold, s.antigen, s.status AS antigen_status, s.reason, s.explanation
    FROM unit u JOIN antigen_status s ON s.donor_no = u.donor_no;
-- The results behind a status (SOP 3.2): method, date and sample DIN.
CREATE VIEW unit_evidence AS
    SELECT u.din AS unit_din, u.container, d.antigen, d.kind, d.method, d.test_date, d.din AS sample_din,
           d.reported, d.result, d.counted, d.why_not_counted, d.note, d.source_ref
    FROM unit u JOIN determination d ON d.donor_no = u.donor_no;
"""


def plus_days(iso, days):
    return (dt.date.fromisoformat(iso) + dt.timedelta(days=days)).isoformat()


def build(folder, db_path, as_of=None):
    """Read the folder, write the database. Returns (as_of date, summary dict)."""
    found, arrays, inv_path, stamp, ignored = load.find_files(folder)
    as_of = as_of or stamp
    if not as_of:
        raise load.StopBuild("the inventory file has no date in its name: run again with --as-of YYYY-MM-DD")
    manifest = load.check_manifest(folder)
    issues = []

    def issue(kind, ref, detail):
        issues.append((kind, ref, detail))

    if not manifest:
        issue("Check", "manifest", "No panel manifest in the folder, so the marker table was not checked against it")
    for name in ignored:
        issue("Check", name, "File not recognized and not used")

    # ------------------------------------------------------------ donors
    merges = load._read(found["merges"][0])
    current, undone = load.resolve_merges(merges)
    masters = {r["donor_id"]: r for r in load._read(found["donors"][0]).to_dict("records")}
    donations = {}
    for r in load._read(found["donations"][0]).to_dict("records"):
        din = load.clean_din(r["din"])
        if not din:
            issue("Bad DIN", r["din"], "Donation row skipped: the DIN cannot be read")
            continue
        if din in donations:
            raise load.StopBuild(f"donation {din} appears twice in {found['donations'][0].name}")
        donations[din] = dict(number=r["donor_id"], donor=current(r["donor_id"]),
                              date=load.to_date(r["collect_date"]), procedure=r["procedure"], site=r["site"])
    inventory = load._read(inv_path).to_dict("records")
    strays = []
    for r in inventory:
        r["din13"] = load.clean_din(r["din"])
        if not r["din13"]:
            raise load.StopBuild(f"inventory DIN '{r['din']}' cannot be read")
        if r["din13"] not in donations:
            strays.append(r["din13"])
            donations[r["din13"]] = dict(number=f"NO RECORD {r['din13']}", donor=f"NO RECORD {r['din13']}",
                                         date=load.to_date(r["collected"]), procedure="", site="")
            issue("Unmatched unit", r["din13"], "On the shelf but not in the donations export. Shown as not typed and held")
    if len(strays) > 0.05 * len(inventory):
        raise load.StopBuild(f"{len(strays)} of {len(inventory)} units are not in the donations export. "
                             "Is it older than the inventory?")
    for start, end in undone:
        for din, d in donations.items():
            if d["number"] == start["surviving_id"] and start["entry_date"] <= d["date"] <= end["entry_date"]:
                issue("Donor number", din, f"Collected while {start['entry_no']} was open and later undone by "
                      f"{end['entry_no']}: Donor Services should confirm whose donation this is")
    by_donor = defaultdict(list)
    for din, d in donations.items():
        by_donor[d["donor"]].append(din)
    donors = sorted(set(by_donor) | {current(x) for x in masters})
    for donor in donors:
        if donor not in masters and not donor.startswith("NO RECORD"):
            issue("Donor number", donor, "Has donations but is not in the donor master")

    # ------------------------------------------------------------ array
    wells = load.read_arrays(arrays)
    plates = defaultdict(dict)
    for w in wells:
        plates[w["plate"]][w["well"]] = (w["sample"], w["calls"])
    verdict = {p: check_plate(ws) for p, ws in plates.items()}
    for p, (ok, why) in verdict.items():
        if not ok:
            n = sum(1 for w in wells if w["plate"] == p and w["din"])
            issue("Plate failed", p, f"{why}. None of its {n} samples are used")

    # ------------------------------------------------------------ determinations
    dets = []       # every result on file, counted or not

    def add(din, antigen, kind, method, date, reported, result, counted, why, note, ref):
        dets.append(dict(donor=donations[din]["donor"], antigen=antigen, din=din, kind=kind, method=method,
                         date=date, reported=reported, result=result, counted=counted, why=why, note=note, ref=ref))

    for r in load._read(found["serology"][0]).to_dict("records"):
        din, date = load.clean_din(r["din"]), load.to_date(r["test_date"])
        antigen = cfg.SEROLOGY_NAMES.get(r["antigen"], r["antigen"])
        if din not in donations:
            issue("Unmatched result", r["result_id"], f"Sample {r['din']} is not in the donations export")
            continue
        if antigen not in cfg.ANTIGENS:
            issue("Unknown antigen", r["result_id"], f"'{r['antigen']}' is not in finder/config.py")
            continue
        code = r["result"].upper()
        result = "pos" if code in cfg.RESULT_POS else "neg" if code in cfg.RESULT_NEG else None
        why = ""
        if result is None:
            why = {"NT": "not tested", "INV": "invalid test"}.get(code, f"result '{r['result']}' not recognized")
            if code not in cfg.RESULT_NONE:
                issue("Unknown result", r["result_id"], f"'{r['result']}' for {antigen} on {din} is not used")
        elif date > as_of:
            why = f"dated after {as_of}"
            issue("After cut-off", r["result_id"], f"{antigen} on {din} is dated {date}, after the shelf date. "
                  "It will count from the next build")
        add(din, antigen, "serology", r["method"], date, r["result"], result, not why, why, "", r["result_id"])
    for w in wells:
        if not w["din"]:
            if w["sample"] not in (cfg.POS_NAME, cfg.NTC_NAME):
                issue("Bad DIN", f"{w['plate']} {w['well']}", f"Array sample '{w['sample']}' cannot be read as a DIN")
            continue
        if w["din"] not in donations:
            issue("Unmatched result", f"{w['plate']} {w['well']}", f"Sample {w['din']} is not in the donations export")
            continue
        ok = verdict[w["plate"]][0]
        for antigen, (result, note) in predict(w["calls"]).items():
            markers = cfg.ANTIGENS[antigen][3]
            if not markers:
                continue
            reported = ", ".join(f"{cfg.MARKERS[m][0]} {cfg.MARKERS[m][1]} = {w['calls'][m] or 'no call'}"
                                 for m in markers)
            why = ("plate failed its controls" if not ok else
                   f"dated after {as_of}" if w["date"] > as_of else
                   "" if result else "no prediction possible")
            add(w["din"], antigen, "genotype", "HemaType-24", w["date"], reported, result, not why, why,
                note if ok else "", f"{w['plate']} {w['well']}")

    # ------------------------------------------------------------ status
    grouped = defaultdict(list)
    for d in dets:
        # An array result that gives no prediction still carries its note.
        if d["counted"] or (d["note"] and d["why"] == "no prediction possible"):
            grouped[d["donor"], d["antigen"]].append(d)
    status_rows, status = [], {}
    for donor in donors:
        for antigen in cfg.ANTIGENS:
            group = grouped.get((donor, antigen), [])
            s, reason, expl = decide(group)
            status[donor, antigen] = s
            status_rows.append((donor, antigen, s, reason if group else None, expl or None, sum(d["result"] == "neg" for d in group),
                                sum(d["result"] in ("pos", "weak") for d in group)))
            if s == cfg.UNRESOLVED:
                issue("Unresolved antigen", donor, f"{antigen}: " + "; ".join(
                    f"{d['result']} {d['method']} {d['reported'] if d['kind'] == 'serology' else d['ref']} "
                    f"{d['date']} on {d['din']}" for d in group if d["result"]))

    # ------------------------------------------------------------ units
    units, seen = [], set()
    for r in inventory:
        din = r["din13"]
        if (din, r["container"]) in seen:
            raise load.StopBuild(f"unit {r['din']} container {r['container']} is listed twice")
        seen.add((din, r["container"]))
        donor = donations[din]["donor"]
        m = masters.get(donor, {})
        label, irr = load.to_date(r["expires"]), load.to_date(r["irradiated"])
        use = min(label, plus_days(irr, cfg.IRRADIATED_DAYS)) if irr else label
        tag = f"{din} container {r['container']}"
        hold = ""
        if din in strays:
            hold = "Not in the donations export"
        elif m and (m["abo"], m["rh"]) != (r["abo"], r["rh"]):
            hold = "Blood group differs from the donor record"
            issue("Unit hold", tag, f"Labeled {r['abo']} {r['rh']}, donor record says {m['abo']} {m['rh']}")
        elif m.get("deferral_code") in cfg.HOLD_CODES:
            hold = "Donor record needs QA review"
            issue("Unit hold", tag, f"{r['status']} at {r['location']}, but the donor is deferred "
                  f"({m['status']}, {m['deferral_code']}). QA to decide before it moves")
        live = r["status"] in ("AVAILABLE", "ALLOCATED")
        if live and use <= as_of:
            issue("Expired unit", tag, f"{r['status']} at {r['location']} but "
                  + (f"expired {use}" if use < as_of else f"expires {use}, the shelf date"))
        if live and as_of < use < label:
            issue("Irradiated date", tag, f"{r['status']} at {r['location']}. Irradiated {irr}: usable to {use}, "
                  f"label says {label}")
        units.append((din, r["container"], donor, r["product"], r["abo"], r["rh"], load.to_date(r["collected"]), label,
                      irr, use, int(r["volume_ml"] or 0), r["status"], r["location"],
                      int("FROZEN" in r["product"].upper() or r["location"] == cfg.FROZEN_LOCATION), hold))

    # ------------------------------------------------------------ write
    donor_rows = []
    for donor in donors:
        m, dins = masters.get(donor, {}), by_donor.get(donor, [])
        last = max(dins, key=lambda x: donations[x]["date"], default=None)
        nxt = max((plus_days(donations[x]["date"], cfg.DONATION_INTERVAL.get(donations[x]["procedure"], 112))
                   for x in dins), default=None)
        donor_rows.append((donor, m.get("abo"), m.get("rh"), m.get("status"), m.get("deferred_until") or None,
                           m.get("deferral_code") or None, donations[last]["date"] if last else None,
                           donations[last]["procedure"] if last else None, nxt))
    db = sqlite3.connect(db_path)
    db.executescript(SCHEMA)
    info = {
        "shelf as of close of business": as_of, "built": dt.datetime.now().isoformat(" ", "minutes"),
        "inventory file": inv_path.name, "array files": ", ".join(a[0].name for a in arrays),
        "rules": "SOP-IRL-022 rev 7", "panel": "HemaType-24, manifest rev F",
        "internal": "Holds donor numbers. Not for hospitals (SOP-IRL-022 6.1)",
    }

    def put(table, rows):
        rows = list(rows)
        if rows:
            db.executemany(f"INSERT INTO {table} VALUES ({','.join('?' * len(rows[0]))})", rows)
    put("build_info", info.items())
    put("antigen", [(a, v[2], v[0], v[1], ", ".join(v[3]), i) for i, (a, v) in enumerate(cfg.ANTIGENS.items())])
    put("donor", donor_rows)
    numbers = {d["number"] for d in donations.values()} | set(masters) | set(merges.retired_id)
    put("donor_number", sorted((n, current(n)) for n in numbers))
    put("donation", [(k, d["number"], d["donor"], d["date"], d["procedure"], d["site"]) for k, d in donations.items()])
    put("array_plate", [(p, next(w["date"] for w in wells if w["plate"] == p),
                         next(w["suite"] for w in wells if w["plate"] == p),
                         next(w["file"] for w in wells if w["plate"] == p),
                         sum(1 for w in wells if w["plate"] == p and w["din"]), int(ok), why)
                        for p, (ok, why) in verdict.items()])
    put("array_call", [(w["plate"], w["well"], w["din"] or w["sample"], m, *cfg.MARKERS[m], w["raw"][m], w["calls"][m])
                       for w in wells for m in cfg.MARKERS])
    put("determination", [(None, d["donor"], d["antigen"], d["din"], d["kind"], d["method"], d["date"], d["reported"],
                           d["result"], int(d["counted"]), d["why"] or None, d["note"] or None, d["ref"]) for d in dets])
    put("antigen_status", status_rows)
    put("unit", units)
    put("issue", [(None, *i) for i in issues])
    db.commit()
    bad = db.execute("PRAGMA foreign_key_check").fetchall()
    if [b for b in bad if b[0] not in ("donation", "unit", "determination")]:
        raise load.StopBuild(f"database links are broken: {bad[:3]}")
    db.close()
    return as_of, dict(donors=len(donors), donations=len(donations), units=len(units), determinations=len(dets),
                       plates=len(plates), issues=issues)
