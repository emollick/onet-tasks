# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## mating\_review.py

[Open the file](output/mating_review.py) · Python code, 22 KB

```
#!/usr/bin/env python3
"""
mating_review.py - monthly mating review workbook for the MATE herds

USAGE
    python mating_review.py SNAPSHOT AS_OF OUTPUT_FOLDER [HERD ...]

    SNAPSHOT       path to the nightly file, lims_snapshot_YYYYMMDD.db
    AS_OF          review date, YYYY-MM-DD (normally the day you run it)
    OUTPUT_FOLDER  where the workbook goes; created if it isn't there
    HERD ...       optional herd codes, separated by spaces.
                   Leave off for every herd enrolled in MATE on AS_OF.

EXAMPLES
    All enrolled herds:
        python mating_review.py lims_snapshot_20261116.db 2026-11-16 reports
            -> reports/mating_review_2026-11-16.xlsx
    Only some herds:
        python mating_review.py lims_snapshot_20261116.db 2026-11-16 reports H121 H130
            -> reports/mating_review_2026-11-16_H121_H130.xlsx

    Put quotes around any path that has spaces in it.

WHAT YOU GET
    One workbook with three tabs: Carriers, At-risk services, Needs sample.
    Running it again for the same date and herds replaces the workbook.

    On screen:
      - the herds included and the row count for each tab
      - BULL CODES NOT FOUND: codes used in the last 120 days that are not in
        sire_naab. Send these to Linh. Once they are loaded, run again on the
        next snapshot; until then those services cannot be checked for risk.
      - COULD NOT CHECK: carrier females whose latest service cannot be judged
        because the bull is not on file, or is a herd bull with no passed call.
      - NO PUBLISHED RESULT: the bull is on file but has nothing published for
        the condition the female carries. Usually Angus bulls.
    To keep a copy of the screen output, add  > review_log.txt  to the command.

IF IT STOPS
    It prints one line starting with ERROR, writes no workbook and exits with
    code 2. Usual causes: wrong snapshot path, a date not in YYYY-MM-DD form, a
    herd code that is mistyped or not enrolled in MATE on AS_OF, or last run's
    workbook still open in Excel.

NEEDS
    Python 3.11 and openpyxl. (pandas is not used.)
    The snapshot is opened read-only and is never changed.

WHEN SOMETHING CHANGES
    Conditions come from the condition table (on_review = 1) and alleles from
    the marker table, so switching one on needs no edit here. Herds come from
    herd_program. The age limit, service window and gestation length are the
    constants just below.

    AS_OF sets the enrollment check, the ages and the service window. Samples,
    runs, services and herd status are used as they stand in the snapshot.
"""

import argparse
import re
import sqlite3
import sys
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path
from urllib.parse import quote

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

MIN_AGE_MONTHS = 11        # Carriers and Needs sample tabs
SERVICE_WINDOW_DAYS = 120  # day 120 counts
GESTATION_DAYS = 280

# (heading, column width, format) in the order of the October 2026 H121 workbook
TEXT, DATE, PLAIN = "@", "yyyy-mm-dd", None
CARRIER_COLUMNS = [
    ("Herd code", 10, PLAIN), ("Herd name", 22, PLAIN), ("Ear tag", 9, TEXT),
    ("Barn name", 13, PLAIN), ("Official ID", 18, TEXT), ("Breed", 7, PLAIN),
    ("Birth date", 12, DATE), ("Age (mo)", 8, PLAIN), ("Condition", 11, PLAIN),
    ("Genotype", 10, PLAIN), ("Result", 10, PLAIN), ("Run date", 12, DATE),
    ("Chip", 11, PLAIN),
]
AT_RISK_COLUMNS = [
    ("Herd code", 10, PLAIN), ("Herd name", 22, PLAIN), ("Ear tag", 9, TEXT),
    ("Barn name", 13, PLAIN), ("Official ID", 18, TEXT), ("Condition", 11, PLAIN),
    ("Service date", 12, DATE), ("Days since", 8, PLAIN), ("Type", 7, PLAIN),
    ("Bull code", 18, TEXT), ("Bull name", 22, PLAIN), ("Preg status", 14, PLAIN),
    ("Due date", 12, DATE),
]
NEEDS_SAMPLE_COLUMNS = [
    ("Herd code", 10, PLAIN), ("Herd name", 22, PLAIN), ("Ear tag", 9, TEXT),
    ("Barn name", 13, PLAIN), ("Official ID", 18, TEXT), ("Breed", 7, PLAIN),
    ("Birth date", 12, DATE), ("Age (mo)", 8, PLAIN), ("Reason", 15, PLAIN),
    ("Last barcode", 13, TEXT), ("Last received", 12, DATE),
]


class ReviewError(Exception):
    """A problem the person running the script can fix; shown as one line."""


# ---------------------------------------------------------------- small helpers

def to_date(text):
    """Date from YYYY-MM-DD or YYYY-MM-DD HH:MM text."""
    return date.fromisoformat(text[:10])


def completed_months(born, as_of):
    months = (as_of.year - born.year) * 12 + as_of.month - born.month
    return months if as_of.day >= born.day else months - 1


def full_naab(code):
    """Put back the leading zero(s) some herd software drops from the stud code."""
    code = (code or "").strip().upper()
    parts = re.fullmatch(r"(\d{1,3})([A-Z]{2}\d+)", code)
    return parts[1].zfill(3) + parts[2] if parts else code


def tag_order(ear_tag):
    """Ear tags in number order; any tag that isn't a number goes last."""
    tag = ear_tag.strip()
    return (0, int(tag), tag) if tag.isdecimal() else (1, 0, tag)


# ------------------------------------------------------------ reading the data

def open_snapshot(path):
    if not path.is_file():
        raise ReviewError(f"snapshot not found: {path}")
    # mode=ro: SQLite refuses any write and will not create a missing file.
    location = quote(path.resolve().as_posix(), safe="/:")
    if not location.startswith("/"):       # Windows drive letter
        location = "/" + location
    con = sqlite3.connect(f"file://{location}?mode=ro", uri=True)
    con.row_factory = sqlite3.Row
    return con


def choose_herds(con, as_of, requested):
    """Herds in MATE on the as-of date, cut down to the requested codes if any."""
    day = as_of.isoformat()
    enrolled = {
        row["herd_code"].upper(): row
        for row in con.execute(
            """SELECT * FROM herd WHERE herd_id IN (
                   SELECT herd_id FROM herd_program
                   WHERE program_code = 'MATE' AND start_date <= ?
                     AND (end_date IS NULL OR end_date >= ?))""", (day, day))
    }
    if not requested:
        if not enrolled:
            raise ReviewError(f"no herds are enrolled in MATE on {day}")
        return enrolled
    on_file = {r["herd_code"].upper() for r in con.execute("SELECT herd_code FROM herd")}
    problems = [
        f"{code} is not enrolled in MATE on {day}" if code in on_file
        else f"{code} is not a herd code on file"
        for code in requested if code not in enrolled
    ]
    if problems:
        raise ReviewError("; ".join(problems))
    return {code: enrolled[code] for code in requested}


def load_females(con, herds):
    """Females still in the herd (active or at the heifer raiser), in tab order."""
    by_id = {h["herd_id"]: h for h in herds.values()}
    females = [
        {**dict(a), "herd": by_id[a["herd_id"]]}
        for a in con.execute(
            "SELECT * FROM animal WHERE sex = 'F' AND status_code IN ('A', 'R')")
        if a["herd_id"] in by_id
    ]
    females.sort(key=lambda a: (a["herd"]["herd_code"], tag_order(a["ear_tag"])))
    return females


def load_genotypes(con):
    """{animal_id: {condition_id: result}} for the conditions on review.

    Passed runs only. Each condition comes from the animal's newest passed run
    that has a call for it. Risk copies are counted against the target allele of
    the marker that was read, because CVM is on opposite strands on v3 and v4.
    """
    results = defaultdict(dict)
    for row in con.execute(
            """SELECT s.animal_id, m.condition_id, m.target_allele, r.run_id,
                      r.run_at, k.chip_name, c.allele1, c.allele2
               FROM genotype_run r
               JOIN sample s ON s.sample_id = r.sample_id
               JOIN chip k ON k.chip_id = r.chip_id
               JOIN genotype_call c ON c.run_id = r.run_id
               JOIN marker m ON m.marker_id = c.marker_id
               JOIN condition n ON n.condition_id = m.condition_id
               WHERE r.qc_code = 'P' AND n.on_review = 1
                 AND c.allele1 <> '-' AND c.allele2 <> '-'
               ORDER BY r.run_at DESC, r.run_id DESC, m.marker_id"""):
        copies = [row["allele1"], row["allele2"]].count(row["target_allele"])
        known = results[row["animal_id"]].get(row["condition_id"])
        # First row seen is the newest run. If one run ever carries two markers
        # for a condition, keep the one showing more risk copies.
        if known is None or (known["run_id"] == row["run_id"] and copies > known["copies"]):
            results[row["animal_id"]][row["condition_id"]] = {
                "run_id": row["run_id"],
                "copies": copies,
                "genotype": f"{row['allele1']}/{row['allele2']}",
                "run_date": to_date(row["run_at"]),
                "chip": row["chip_name"],
            }
    return results


def latest_by_animal(con, sql):
    """Last row per animal_id from a query sorted oldest to newest."""
    return {row["animal_id"]: row for row in con.execute(sql)}


# ---------------------------------------------------------------- the three tabs

def animal_start(animal):
    """The five columns every tab begins with."""
    return [animal["herd"]["herd_code"], animal["herd"]["herd_name"],
            animal["ear_tag"], animal["barn_name"] or None, animal["official_id"]]


def carried(genotypes, animal_id, conditions):
    """(condition, result) for each condition with at least one risk copy."""
    results = genotypes.get(animal_id, {})
    return [(c, results[c["condition_id"]]) for c in conditions
            if c["condition_id"] in results and results[c["condition_id"]]["copies"]]


def carrier_rows(females, genotypes, conditions, as_of):
    rows = []
    for animal in females:
        born = to_date(animal["birth_date"])
        age = completed_months(born, as_of)
        if age < MIN_AGE_MONTHS:
            continue
        for condition, result in carried(genotypes, animal["animal_id"], conditions):
            rows.append(animal_start(animal) + [
                animal["breed_code"], born, age, condition["condition_code"],
                result["genotype"], "Affected" if result["copies"] == 2 else "Carrier",
                result["run_date"], result["chip"]])
    return rows


def at_risk_rows(con, females, genotypes, conditions, as_of):
    """Rows for the tab, plus the carrier services that could not be checked."""
    services = latest_by_animal(
        con, "SELECT * FROM service ORDER BY service_date, service_id")
    checks = latest_by_animal(
        con, "SELECT * FROM preg_check ORDER BY check_date, check_id")
    ai_bulls = {r["naab_code"]: r for r in con.execute(
        "SELECT n.naab_code, s.sire_id, s.sire_name FROM sire_naab n JOIN sire s USING (sire_id)")}
    published = {(r["sire_id"], r["condition_id"]): r["result_code"]
                 for r in con.execute("SELECT * FROM sire_condition")}
    herd_bulls = {r["animal_id"]: r for r in con.execute(
        "SELECT * FROM animal WHERE animal_id IN (SELECT sire_animal_id FROM service)")}

    rows, unchecked = [], []
    for animal in females:
        service = services.get(animal["animal_id"])
        if service is None or service["service_type"] == "ET":
            continue
        served = to_date(service["service_date"])
        days = (as_of - served).days
        if not 0 <= days <= SERVICE_WINDOW_DAYS:
            continue
        check = checks.get(animal["animal_id"])
        # A check on or before the service date is about an earlier service.
        since = check["result_code"] if check and to_date(check["check_date"]) > served else None
        if since == "O":
            continue

        natural = service["service_type"] == "NS"
        if natural:
            bull = herd_bulls.get(service["sire_animal_id"])
            bull_code = bull["official_id"] if bull else "(no bull given)"
            bull_name = bull["barn_name"] if bull else None
        else:
            bull_code = full_naab(service["naab_code"]) or "(no code sent)"
            bull = ai_bulls.get(bull_code)
            bull_name = bull["sire_name"] if bull else None

        for condition, _ in carried(genotypes, animal["animal_id"], conditions):
            key = condition["condition_id"]
            if bull is None:
                bull_carries, gap = None, "bull not on file"
            elif natural:
                result = genotypes.get(bull["animal_id"], {}).get(key)
                bull_carries = None if result is None else result["copies"] > 0
                gap = "herd bull has no passed call"
            else:
                code = published.get((bull["sire_id"], key))
                bull_carries = None if code is None else code == "C"
                gap = "no published result"

            if bull_carries:
                rows.append(animal_start(animal) + [
                    condition["condition_code"], served, days, service["service_type"],
                    bull_code, bull_name, "Pregnant" if since == "P" else "Not confirmed",
                    served + timedelta(days=GESTATION_DAYS)])
            elif bull_carries is None:
                unchecked.append({
                    "herd": animal["herd"]["herd_code"], "tag": animal["ear_tag"],
                    "condition": condition["condition_code"],
                    "served": service["service_date"], "bull_code": bull_code,
                    "bull_name": bull_name, "gap": gap,
                    "no_result": bull is not None and not natural})
    return rows, unchecked


def needs_sample_rows(con, females, as_of):
    has_passed_run = {r["animal_id"] for r in con.execute(
        """SELECT DISTINCT s.animal_id FROM sample s
           JOIN genotype_run r ON r.sample_id = s.sample_id WHERE r.qc_code = 'P'""")}
    samples = latest_by_animal(
        con, "SELECT * FROM sample ORDER BY received_date, sample_id")
    last_qc = {r["sample_id"]: r["qc_code"] for r in con.execute(
        "SELECT sample_id, qc_code FROM genotype_run ORDER BY run_at, run_id")}

    rows = []
    for animal in females:
        born = to_date(animal["birth_date"])
        age = completed_months(born, as_of)
        if age < MIN_AGE_MONTHS or animal["animal_id"] in has_passed_run:
            continue
        sample = samples.get(animal["animal_id"])
        if sample is None:
            reason = "Never sampled"
        elif sample["status_code"] == "X":
            reason = "Resample"
        else:
            qc = last_qc.get(sample["sample_id"])
            reason = {"F": "Resample", "H": "ID hold"}.get(qc, "In lab")
        rows.append(animal_start(animal) + [
            animal["breed_code"], born, age, reason,
            sample["barcode"] if sample else None,
            to_date(sample["received_date"]) if sample else None])
    return rows


# ---------------------------------------------------------------- screen report

def unmatched_bulls(con, females, as_of):
    """Bull codes not in sire_naab, from every AI or ET service in the window."""
    herd_of = {a["animal_id"]: a["herd"]["herd_code"] for a in females}
    on_file = {r["naab_code"] for r in con.execute("SELECT naab_code FROM sire_naab")}
    first_day = as_of - timedelta(days=SERVICE_WINDOW_DAYS)
    found = defaultdict(list)
    for s in con.execute(
            """SELECT * FROM service WHERE service_type <> 'NS'
               AND service_date BETWEEN ? AND ? ORDER BY service_date""",
            (first_day.isoformat(), as_of.isoformat())):
        code = full_naab(s["naab_code"]) or "(no code sent)"
        if s["animal_id"] in herd_of and code not in on_file:
            found[code].append((herd_of[s["animal_id"]], s["service_type"], s["service_date"]))
    return dict(sorted(found.items()))


def print_report(con, as_of, snapshot, herds, females, conditions, tabs, unchecked, out_file):
    print(f"Mating review as of {as_of}, from {snapshot.name}")
    print(f"Herds ({len(herds)}): {', '.join(sorted(herds))}")
    print(f"Conditions: {', '.join(c['condition_code'] for c in conditions)}")
    for title, _, rows in tabs:
        print(f"  {title + ':':<18}{len(rows):>5} rows")
    print(f"Workbook: {out_file}")

    stamp = re.search(r"(\d{4})(\d{2})(\d{2})", snapshot.stem)
    if stamp and "-".join(stamp.groups()) != as_of.isoformat():
        print(f"\nNOTE: the snapshot's name is dated {'-'.join(stamp.groups())}, "
              f"not {as_of}. Check that this is the file you meant.")
    with_marker = {r["condition_id"] for r in con.execute("SELECT condition_id FROM marker")}
    for c in conditions:
        if c["condition_id"] not in with_marker:
            print(f"\nNOTE: {c['condition_code']} is on review but has no marker loaded, "
                  "so it cannot appear in the workbook.")
    ids = {a["animal_id"] for a in females}
    later = {r["animal_id"] for r in con.execute(
        "SELECT animal_id FROM service WHERE service_date > ?", (as_of.isoformat(),))} & ids
    if later:
        print(f"\nNOTE: {len(later)} female(s) have a service dated after {as_of}. Their latest "
              "service is outside the window, so they are not on the At-risk tab.")

    bulls = unmatched_bulls(con, females, as_of)
    print(f"\nBULL CODES NOT FOUND in sire_naab, last {SERVICE_WINDOW_DAYS} days: "
          f"{len(bulls) or 'none'}")
    for code, uses in bulls.items():
        et = sum(1 for u in uses if u[1] == "ET")
        print(f"  {code:<12} {len(uses):>3} service(s)  {uses[0][2]} to {uses[-1][2]}  "
              f"{', '.join(sorted({u[0] for u in uses}))}"
              + (f"  ({et} as embryo sire)" if et else ""))

    missing = [u for u in unchecked if not u["no_result"]]
    print("\nCOULD NOT CHECK, carrier females whose latest service is to a bull we have "
          f"no record or genotype for: {len(missing) or 'none'}")
    for u in missing:
        print(f"  {u['herd']} tag {u['tag']:<6} {u['condition']:<5} served {u['served']}  "
              f"{u['bull_code']}  ({u['gap']})")

    by_bull = defaultdict(list)
    for u in unchecked:
        if u["no_result"]:
            by_bull[u["bull_code"], u["bull_name"]].append(u)
    print("\nNO PUBLISHED RESULT for the female's condition, bull is on file (not on the "
          f"At-risk tab): {len(by_bull) or 'none'}")
    for (code, name), uses in sorted(by_bull.items()):
        print(f"  {code}  {name}: " + ", ".join(
            f"{u['herd']} tag {u['tag']} {u['condition']}" for u in uses))


# ------------------------------------------------------------------- the workbook

def write_workbook(tabs, out_file):
    book = Workbook()
    book.remove(book.active)
    book.properties.creator = "mating_review.py"
    for title, columns, rows in tabs:
        sheet = book.create_sheet(title)
        sheet.append([heading for heading, _, _ in columns])
        for row in rows:
            sheet.append(row)
        for number, (_, width, cell_format) in enumerate(columns, start=1):
            sheet.column_dimensions[get_column_letter(number)].width = width
            head = sheet.cell(1, number)
            head.font = Font(name="Calibri", size=11, bold=True)
            head.fill = PatternFill("solid", fgColor="D9E5D6")
            head.alignment = Alignment(vertical="top", wrap_text=True)
            if cell_format:
                for line in range(2, len(rows) + 2):
                    sheet.cell(line, number).number_format = cell_format
        sheet.freeze_panes = "A2"
        sheet.auto_filter.ref = f"A1:{get_column_letter(len(columns))}{len(rows) + 1}"
        sheet.print_title_rows = "1:1"
        sheet.page_setup.orientation = "landscape"
        sheet.page_setup.fitToWidth = 1
        sheet.page_setup.fitToHeight = 0
        sheet.sheet_properties.pageSetUpPr.fitToPage = True
    try:
        out_file.parent.mkdir(parents=True, exist_ok=True)
        book.save(out_file)
    except OSError as err:
        raise ReviewError(f"could not write {out_file} ({err.strerror}). "
                          "If it is open in Excel, close it and run again.") from err


# --------------------------------------------------------------------------- main

def read_arguments(argv):
    parser = argparse.ArgumentParser(
        description="Build the monthly mating review workbook.",
        epilog="Example: python mating_review.py lims_snapshot_20261116.db 2026-11-16 reports H121")
    parser.add_argument("snapshot", type=Path, help="path to lims_snapshot_YYYYMMDD.db")
    parser.add_argument("as_of", help="review date, YYYY-MM-DD")
    parser.add_argument("output_folder", type=Path, help="folder for the workbook")
    parser.add_argument("herds", nargs="*", metavar="HERD",
                        help="herd codes; leave off for all enrolled herds")
    args = parser.parse_args(argv)
    try:
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", args.as_of):
            raise ValueError
        args.as_of = date.fromisoformat(args.as_of)
    except ValueError:
        raise ReviewError(f"as-of date must be a real date as YYYY-MM-DD, got {args.as_of!r}") from None
    codes = (c.strip().upper() for text in args.herds for c in text.split(","))
    args.herds = sorted({c for c in codes if c})
    return args


def run(argv=None):
    args = read_arguments(argv)
    con = open_snapshot(args.snapshot)
    try:
        herds = choose_herds(con, args.as_of, args.herds)
        conditions = con.execute(
            "SELECT * FROM condition WHERE on_review = 1 ORDER BY sort_order, condition_id").fetchall()
        females = load_females(con, herds)
        genotypes = load_genotypes(con)
        risk, unchecked = at_risk_rows(con, females, genotypes, conditions, args.as_of)
        tabs = [
            ("Carriers", CARRIER_COLUMNS,
             carrier_rows(females, genotypes, conditions, args.as_of)),
            ("At-risk services", AT_RISK_COLUMNS, risk),
            ("Needs sample", NEEDS_SAMPLE_COLUMNS,
             needs_sample_rows(con, females, args.as_of)),
        ]
        name = "_".join(["mating_review", args.as_of.isoformat()] + args.herds) + ".xlsx"
        out_file = args.output_folder / name
        write_workbook(tabs, out_file)
        print_report(con, args.as_of, args.snapshot, herds, females, conditions,
                     tabs, unchecked, out_file)
    except sqlite3.DatabaseError as err:
        raise ReviewError(f"could not read {args.snapshot} as a LIMS snapshot ({err})") from err
    finally:
        con.close()


if __name__ == "__main__":
    try:
        run()
    except ReviewError as err:
        print(f"ERROR: {err}", file=sys.stderr)
        sys.exit(2)
```

## mating\_review\_2026-11-16.xlsx

[Open the file](output/mating_review_2026-11-16.xlsx) · Excel workbook, 29 KB

**Sheet: Carriers**

| Herd code | Herd name | Ear tag | Barn name | Official ID | Breed | Birth date | Age (mo) | Condition | Genotype | Result | Run date | Chip |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| H103 | Kettle Hollow Holsteins | 378 | Hattie | 840003289326048 | HO | 2022-02-18 | 56 | HH1 | C/T | Carrier | 2022-04-19 | DR-LD v3 |
| H103 | Kettle Hollow Holsteins | 387 | Gracie | 840003289326095 | HO | 2022-06-05 | 53 | HH3 | T/C | Carrier | 2022-07-26 | DR-LD v3 |
| H103 | Kettle Hollow Holsteins | 389 | Heidi | 840003289326109 | HO | 2022-06-24 | 52 | HH3 | T/C | Carrier | 2024-10-22 | DR-LD v3 |
| H103 | Kettle Hollow Holsteins | 400 | Alma | 840003289326155 | HO | 2022-11-04 | 48 | HH1 | C/T | Carrier | 2022-12-15 | DR-LD v3 |
| H103 | Kettle Hollow Holsteins | 406 | Della | 840003289326170 | HO | 2022-12-18 | 46 | HH3 | C/T | Carrier | 2023-02-07 | DR-LD v3 |
| H103 | Kettle Hollow Holsteins | 419 | Lila | 840003289326215 | HO | 2023-04-28 | 42 | HH5 | I/D | Carrier | 2023-05-25 | DR-LD v3 |
| H103 | Kettle Hollow Holsteins | 424 | Pippa | 840003289326231 | HO | 2023-05-19 | 41 | HH3 | C/T | Carrier | 2023-07-25 | DR-LD v3 |
| H103 | Kettle Hollow Holsteins | 427 | Susie | 840003289326239 | HO | 2023-06-01 | 41 | HH1 | C/T | Carrier | 2023-09-19 | DR-LD v3 |
| H103 | Kettle Hollow Holsteins | 440 | Peony | 840003289326277 | HO | 2023-09-05 | 38 | HH3 | C/T | Carrier | 2023-10-03 | DR-LD v3 |
| H103 | Kettle Hollow Holsteins | 446 | Ella | 840003289326309 | HO | 2024-01-05 | 34 | HH3 | C/T | Carrier | 2026-11-10 | DR-LD v4 |
| H103 | Kettle Hollow Holsteins | 447 | Zoe | 840003289326318 | HO | 2024-01-15 | 34 | HCD | D/I | Carrier | 2024-02-20 | DR-LD v3 |
| H103 | Kettle Hollow Holsteins | 447 | Zoe | 840003289326318 | HO | 2024-01-15 | 34 | BY | D/I | Carrier | 2024-02-20 | DR-LD v3 |
| H103 | Kettle Hollow Holsteins | 457 | Trixie | 840003289326346 | HO | 2024-03-30 | 31 | HH1 | C/T | Carrier | 2024-06-04 | DR-LD v3 |
| H103 | Kettle Hollow Holsteins | 457 | Trixie | 840003289326346 | HO | 2024-03-30 | 31 | HH6 | G/A | Carrier | 2024-06-04 | DR-LD v3 |
| H103 | Kettle Hollow Holsteins | 458 | Bella | 840003289326354 | HO | 2024-04-11 | 31 | HH1 | C/T | Carrier | 2024-05-28 | DR-LD v3 |
| H103 | Kettle Hollow Holsteins | 458 | Bella | 840003289326354 | HO | 2024-04-11 | 31 | CVM | T/G | Carrier | 2024-05-28 | DR-LD v3 |
| H103 | Kettle Hollow Holsteins | 462 |   | 840003289326378 | HO | 2024-06-22 | 28 | HH6 | G/A | Carrier | 2024-08-01 | DR-LD v3 |
| H103 | Kettle Hollow Holsteins | 483 | Becky | 840003289326465 | HO | 2024-09-20 | 25 | HCD | D/I | Carrier | 2024-11-05 | DR-LD v3 |
| H103 | Kettle Hollow Holsteins | 491 | Dot | 840003289326505 | HO | 2024-11-05 | 24 | HH1 | C/T | Carrier | 2025-01-02 | DR-LD v3 |
| H103 | Kettle Hollow Holsteins | 491 | Dot | 840003289326505 | HO | 2024-11-05 | 24 | HH6 | G/A | Carrier | 2025-01-02 | DR-LD v3 |
| H103 | Kettle Hollow Holsteins | 496 | Minnie | 840003289326526 | HO | 2024-12-08 | 23 | HH3 | C/T | Carrier | 2025-02-11 | DR-LD v4 |
| H103 | Kettle Hollow Holsteins | 496 | Minnie | 840003289326526 | HO | 2024-12-08 | 23 | HH5 | I/D | Carrier | 2025-02-11 | DR-LD v4 |
| H103 | Kettle Hollow Holsteins | 504 |   | 840003289326559 | HO | 2025-01-17 | 21 | HH1 | T/C | Carrier | 2025-02-25 | DR-LD v4 |
| H103 | Kettle Hollow Holsteins | 505 | Tansy | 840003289326561 | HO | 2025-01-18 | 21 | HH5 | I/D | Carrier | 2025-02-25 | DR-LD v4 |
| H103 | Kettle Hollow Holsteins | 516 | Honey | 840003289326604 | HO | 2025-04-09 | 19 | CVM | A/C | Carrier | 2025-05-29 | DR-LD v4 |
| H103 | Kettle Hollow Holsteins | 533 | Edie | 840003289326673 | HO | 2025-08-10 | 15 | HH3 | C/T | Carrier | 2025-10-07 | DR-LD v4 |
| H103 | Kettle Hollow Holsteins | 535 | Cherry | 840003289326682 | HO | 2025-08-22 | 14 | HH3 | C/T | Carrier | 2025-10-07 | DR-LD v4 |
| H107 | Nine Mile Run Dairy LLC | 1076 |   | 840003216522374 | HO | 2016-12-11 | 119 | HH5 | I/D | Carrier | 2019-10-22 | DR-LD v2 |
| H107 | Nine Mile Run Dairy LLC | 1094 |   | 840003216522443 | HO | 2017-05-18 | 113 | HH1 | T/C | Carrier | 2019-10-08 | DR-LD v2 |
| H107 | Nine Mile Run Dairy LLC | 1094 |   | 840003216522443 | HO | 2017-05-18 | 113 | HH5 | I/D | Carrier | 2019-10-08 | DR-LD v2 |
| H107 | Nine Mile Run Dairy LLC | 1304 |   | 840003216523277 | HO | 2021-06-09 | 65 | HH3 | C/T | Carrier | 2021-06-24 | DR-LD v2 |
| H107 | Nine Mile Run Dairy LLC | 1304 |   | 840003216523277 | HO | 2021-06-09 | 65 | HH5 | I/D | Carrier | 2021-06-24 | DR-LD v2 |
| H107 | Nine Mile Run Dairy LLC | 1321 |   | 840003216523387 | HO | 2021-11-29 | 59 | HH3 | C/T | Carrier | 2022-01-11 | DR-LD v2 |
| H107 | Nine Mile Run Dairy LLC | 1328 |   | 840003216523424 | HO | 2022-03-02 | 56 | HH5 | D/I | Carrier | 2022-03-29 | DR-LD v3 |
| H107 | Nine Mile Run Dairy LLC | 1349 |   | 840003216523520 | HO | 2022-06-24 | 52 | HH3 | C/T | Carrier | 2022-08-23 | DR-LD v3 |
| H107 | Nine Mile Run Dairy LLC | 1352 | Ruby | 840003216523539 | HO | 2022-07-22 | 51 | HH5 | D/I | Carrier | 2022-11-10 | DR-LD v3 |
| H107 | Nine Mile Run Dairy LLC | 1365 |   | 840003216523585 | HO | 2022-10-18 | 48 | HH5 | D/I | Carrier | 2022-11-22 | DR-LD v3 |
| H107 | Nine Mile Run Dairy LLC | 1370 |   | 840003216523608 | HO | 2022-12-10 | 47 | HH1 | C/T | Carrier | 2023-01-03 | DR-LD v3 |
| H107 | Nine Mile Run Dairy LLC | 1380 |   | 840003216523658 | HO | 2023-01-14 | 46 | HH6 | G/A | Carrier | 2023-03-09 | DR-LD v3 |
| H107 | Nine Mile Run Dairy LLC | 1384 |   | 840003216523673 | HO | 2023-02-10 | 45 | CVM | T/G | Carrier | 2023-04-06 | DR-LD v3 |
| H107 | Nine Mile Run Dairy LLC | 1389 |   | 840003216523683 | HO | 2023-03-01 | 44 | HH1 | C/T | Carrier | 2023-03-30 | DR-LD v3 |
| H107 | Nine Mile Run Dairy LLC | 1392 |   | 840003216523692 | HO | 2023-03-10 | 44 | HH3 | T/C | Carrier | 2023-04-11 | DR-LD v3 |
| H107 | Nine Mile Run Dairy LLC | 1395 |   | 840003216523701 | HO | 2023-03-21 | 43 | HH4 | C/A | Carrier | 2023-05-04 | DR-LD v3 |
| H107 | Nine Mile Run Dairy LLC | 1396 |   | 840003216523709 | HO | 2023-04-03 | 43 | HH3 | T/C | Carrier | 2023-05-16 | DR-LD v3 |
| H107 | Nine Mile Run Dairy LLC | 1402 |   | 840003216523721 | HO | 2023-04-14 | 43 | HCD | D/I | Carrier | 2023-06-06 | DR-LD v3 |
| H107 | Nine Mile Run Dairy LLC | 1406 |   | 840003216523748 | HO | 2023-05-23 | 41 | HH3 | C/T | Carrier | 2023-06-20 | DR-LD v3 |
| H107 | Nine Mile Run Dairy LLC | 1407 |   | 840003216523749 | HO | 2023-05-27 | 41 | HH3 | C/T | Carrier | 2023-07-11 | DR-LD v3 |
| H107 | Nine Mile Run Dairy LLC | 1407 |   | 840003216523749 | HO | 2023-05-27 | 41 | HH5 | D/I | Carrier | 2023-07-11 | DR-LD v3 |
| H107 | Nine Mile Run Dairy LLC | 1411 |   | 840003216523761 | HO | 2023-06-23 | 40 | HH3 | T/C | Carrier | 2023-07-25 | DR-LD v3 |
| H107 | Nine Mile Run Dairy LLC | 1414 |   | 840003216523775 | HO | 2023-07-05 | 40 | HH1 | C/T | Carrier | 2023-08-22 | DR-LD v3 |
| H107 | Nine Mile Run Dairy LLC | 1420 | Betsy | 840003216523798 | HO | 2023-07-25 | 39 | HH1 | T/C | Carrier | 2026-11-10 | DR-LD v4 |
| H107 | Nine Mile Run Dairy LLC | 1433 |   | 840003216523866 | HO | 2023-10-05 | 37 | HH1 | C/T | Carrier | 2023-12-05 | DR-LD v3 |
| H107 | Nine Mile Run Dairy LLC | 1433 |   | 840003216523866 | HO | 2023-10-05 | 37 | HCD | I/D | Carrier | 2023-12-05 | DR-LD v3 |
| H107 | Nine Mile Run Dairy LLC | 1434 |   | 840003216523875 | HO | 2023-10-09 | 37 | HH3 | C/T | Carrier | 2026-01-01 | DR-LD v4 |
| H107 | Nine Mile Run Dairy LLC | 1451 |   | 840003216523928 | HO | 2023-12-27 | 34 | BY | D/I | Carrier | 2025-07-10 | DR-LD v4 |
| H107 | Nine Mile Run Dairy LLC | 1455 |   | 840003216523945 | HO | 2024-02-06 | 33 | HH5 | I/D | Carrier | 2024-04-09 | DR-LD v3 |
| H107 | Nine Mile Run Dairy LLC | 1469 |   | 840003216523988 | HO | 2024-04-01 | 31 | HH1 | C/T | Carrier | 2024-05-07 | DR-LD v3 |
| H107 | Nine Mile Run Dairy LLC | 1469 |   | 840003216523988 | HO | 2024-04-01 | 31 | HH3 | C/T | Carrier | 2024-05-07 | DR-LD v3 |
| H107 | Nine Mile Run Dairy LLC | 1489 |   | 840003216524067 | HO | 2024-07-09 | 28 | HH5 | D/I | Carrier | 2024-08-20 | DR-LD v3 |

… (159 more rows in the original file)

**Sheet: At-risk services**

| Herd code | Herd name | Ear tag | Barn name | Official ID | Condition | Service date | Days since | Type | Bull code | Bull name | Preg status | Due date |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| H103 | Kettle Hollow Holsteins | 446 | Ella | 840003289326309 | HH3 | 2026-08-03 | 105 | AI | 091HO11065 | CRESTLYN SUMMIT | Pregnant | 2027-05-10 |
| H107 | Nine Mile Run Dairy LLC | 1352 | Ruby | 840003216523539 | HH5 | 2026-10-29 | 18 | AI | 091HO17322 | NORTHGATE SUMMIT | Not confirmed | 2027-08-05 |
| H107 | Nine Mile Run Dairy LLC | 1365 |   | 840003216523585 | HH5 | 2026-11-14 | 2 | AI | 091HO13227 | RIDGELINE WALNUT | Not confirmed | 2027-08-21 |
| H108 | Van Alst Brothers Farm | 289 | Winnie | 840003298257944 | HH5 | 2026-10-27 | 20 | AI | 091HO13227 | RIDGELINE WALNUT | Not confirmed | 2027-08-03 |
| H108 | Van Alst Brothers Farm | 338 |   | 840003298258139 | HH3 | 2026-07-29 | 110 | AI | 091HO11065 | CRESTLYN SUMMIT | Pregnant | 2027-05-05 |
| H108 | Van Alst Brothers Farm | 344 | Ivy | 840003298258157 | HH1 | 2026-08-01 | 107 | NS | 840003298258324 | Chester | Pregnant | 2027-05-08 |
| H112 | Paris Hill Jerseys | 250 | Maggie | 840003213159947 | JH1 | 2026-10-28 | 19 | AI | 091JE02492 | STONEFENCE JASPER | Not confirmed | 2027-08-04 |
| H112 | Paris Hill Jerseys | 355 | Alma | 840003213160335 | JH1 | 2026-08-01 | 107 | AI | 097JE03021 | MAPLEDELL HARBOR | Pregnant | 2027-05-08 |
| H112 | Paris Hill Jerseys | 368 | Gracie | 840003213160382 | JH1 | 2026-08-16 | 92 | AI | 097JE03021 | MAPLEDELL HARBOR | Pregnant | 2027-05-23 |
| H114 | Cold Brook Meadows | 189 | Toffee | 840003233654724 | HH3 | 2026-08-02 | 106 | AI | 091HO11065 | CRESTLYN SUMMIT | Pregnant | 2027-05-09 |
| H119 | Steuben View Dairy | 3184 | Vera | 840003263915150 | HH3 | 2026-09-16 | 61 | AI | 091HO11065 | CRESTLYN SUMMIT | Pregnant | 2027-06-23 |
| H119 | Steuben View Dairy | 3268 |   | 840003263915473 | HCD | 2026-11-07 | 9 | AI | 097HO11567 | LARKMEADOW ORCHARD | Not confirmed | 2027-08-14 |
| H121 | Tibbitts &amp; Daughters | 1197 | Shelby | 840003248217283 | HH5 | 2026-09-17 | 60 | AI | 591HO13227 | RIDGELINE WALNUT | Pregnant | 2027-06-24 |
| H130 | Starkville Swiss | 95 | Chloe | 840003291554897 | BH2 | 2026-07-28 | 111 | AI | 597BS03901 | OXBOW TEMPEST | Pregnant | 2027-05-04 |
| H130 | Starkville Swiss | 97 | Patsy | 840003291554907 | BH2 | 2026-08-29 | 79 | AI | 097BS03901 | OXBOW TEMPEST | Pregnant | 2027-06-05 |
| H130 | Starkville Swiss | 173 |   | 840003291555213 | BH2 | 2026-09-02 | 75 | AI | 597BS03901 | OXBOW TEMPEST | Pregnant | 2027-06-09 |

**Sheet: Needs sample**

| Herd code | Herd name | Ear tag | Barn name | Official ID | Breed | Birth date | Age (mo) | Reason | Last barcode | Last received |
|---|---|---|---|---|---|---|---|---|---|---|
| H103 | Kettle Hollow Holsteins | 365 | Shelby | 840003289325991 | HO | 2021-06-28 | 64 | In lab | DR26-03821 | 2026-11-05 |
| H103 | Kettle Hollow Holsteins | 379 | Clover | 840003289326057 | HO | 2022-02-19 | 56 | Never sampled |   |   |
| H103 | Kettle Hollow Holsteins | 413 |   | 840003289326197 | HO | 2023-02-12 | 45 | Never sampled |   |   |
| H103 | Kettle Hollow Holsteins | 422 | Toffee | 840003289326229 | HO | 2023-05-17 | 41 | In lab | DR26-03826 | 2026-11-09 |
| H103 | Kettle Hollow Holsteins | 466 | Gracie | 840003289326395 | HO | 2024-06-25 | 28 | Never sampled |   |   |
| H103 | Kettle Hollow Holsteins | 470 | Kiwi | 840003289326411 | HO | 2024-07-20 | 27 | ID hold | DR24-02714 | 2024-08-12 |
| H103 | Kettle Hollow Holsteins | 492 | Hazel | 840003289326512 | HO | 2024-11-18 | 23 | Never sampled |   |   |
| H103 | Kettle Hollow Holsteins | 517 | Zoe | 840003289326609 | HO | 2025-05-20 | 17 | Resample | DR25-03125 | 2025-06-10 |
| H107 | Nine Mile Run Dairy LLC | 1325 |   | 840003216523412 | HO | 2022-01-12 | 58 | ID hold | DR22-01512 | 2022-02-07 |
| H107 | Nine Mile Run Dairy LLC | 1442 |   | 840003216523904 | HO | 2023-11-08 | 36 | Never sampled |   |   |
| H107 | Nine Mile Run Dairy LLC | 1453 | Effie | 840003216523937 | HO | 2024-01-20 | 33 | Never sampled |   |   |
| H107 | Nine Mile Run Dairy LLC | 1460 |   | 840003216523960 | HO | 2024-02-26 | 32 | Never sampled |   |   |
| H107 | Nine Mile Run Dairy LLC | 1482 |   | 840003216524040 | HO | 2024-05-31 | 29 | Never sampled |   |   |
| H107 | Nine Mile Run Dairy LLC | 1493 |   | 840003216524083 | HO | 2024-07-18 | 27 | Never sampled |   |   |
| H107 | Nine Mile Run Dairy LLC | 1500 |   | 840003216524117 | HO | 2024-09-08 | 26 | Never sampled |   |   |
| H107 | Nine Mile Run Dairy LLC | 1503 |   | 840003216524126 | HO | 2024-09-28 | 25 | ID hold | DR24-02839 | 2024-11-18 |
| H107 | Nine Mile Run Dairy LLC | 1518 |   | 840003216524205 | HO | 2024-12-15 | 23 | Never sampled |   |   |
| H107 | Nine Mile Run Dairy LLC | 1529 |   | 840003216524240 | HO | 2025-02-10 | 21 | ID hold | DR25-02995 | 2025-03-19 |
| H107 | Nine Mile Run Dairy LLC | 1531 |   | 840003216524242 | HO | 2025-02-12 | 21 | In lab | DR26-03842 | 2026-11-12 |
| H107 | Nine Mile Run Dairy LLC | 1537 |   | 840003216524259 | HO | 2025-02-28 | 20 | Resample | DR25-02987 | 2025-03-14 |
| H107 | Nine Mile Run Dairy LLC | 1553 |   | 840003216524311 | HO | 2025-04-15 | 19 | Never sampled |   |   |
| H107 | Nine Mile Run Dairy LLC | 1557 | Sophie | 840003216524338 | HO | 2025-04-24 | 18 | Never sampled |   |   |
| H107 | Nine Mile Run Dairy LLC | 1575 |   | 840003216524396 | HO | 2025-07-27 | 15 | In lab | DR26-03839 | 2026-11-11 |
| H107 | Nine Mile Run Dairy LLC | 1584 |   | 840003216524417 | HO | 2025-09-13 | 14 | Never sampled |   |   |
| H107 | Nine Mile Run Dairy LLC | 1589 |   | 840003216524433 | HO | 2025-10-01 | 13 | In lab | DR26-03830 | 2026-11-09 |
| H107 | Nine Mile Run Dairy LLC | 1595 |   | 840003216524458 | HO | 2025-11-16 | 12 | Never sampled |   |   |
| H107 | Nine Mile Run Dairy LLC | 1599 |   | 840003216524490 | HO | 2025-12-15 | 11 | Never sampled |   |   |
| H108 | Van Alst Brothers Farm | 196 |   | 840003298257595 | HO | 2021-02-26 | 68 | Never sampled |   |   |
| H108 | Van Alst Brothers Farm | 215 | Peg | 840003298257670 | HO | 2021-06-26 | 64 | Resample | DR21-01265 | 2021-08-18 |
| H108 | Van Alst Brothers Farm | 267 | Cookie | 840003298257870 | XX | 2022-12-27 | 46 | Resample | DR23-01998 | 2023-02-23 |
| H108 | Van Alst Brothers Farm | 303 | Cherry | 840003298257996 | HO | 2023-07-07 | 40 | Resample | DR23-02206 | 2023-07-31 |
| H108 | Van Alst Brothers Farm | 324 |   | 840003298258086 | JE | 2024-01-07 | 34 | Never sampled |   |   |
| H108 | Van Alst Brothers Farm | 334 |   | 840003298258118 | HO | 2024-03-02 | 32 | Never sampled |   |   |
| H108 | Van Alst Brothers Farm | 336 |   | 840003298258136 | HO | 2024-03-14 | 32 | Never sampled |   |   |
| H108 | Van Alst Brothers Farm | 342 | Sassy | 840003298258155 | HO | 2024-04-04 | 31 | Never sampled |   |   |
| H108 | Van Alst Brothers Farm | 347 |   | 840003298258173 | HO | 2024-04-18 | 30 | ID hold | DR24-02495 | 2024-04-29 |
| H108 | Van Alst Brothers Farm | 381 |   | 840003298258315 | HO | 2025-01-03 | 22 | Resample | DR25-02945 | 2025-02-11 |
| H108 | Van Alst Brothers Farm | 399 | May | 840003298258404 | HO | 2025-03-23 | 19 | ID hold | DR25-03093 | 2025-05-23 |
| H108 | Van Alst Brothers Farm | 403 | Star | 840003298258426 | HO | 2025-04-06 | 19 | Never sampled |   |   |
| H108 | Van Alst Brothers Farm | 416 | Iris | 840003298258463 | HO | 2025-06-08 | 17 | In lab | DR26-03829 | 2026-11-09 |
| H108 | Van Alst Brothers Farm | 442 | Willa | 840003298258555 | XX | 2025-11-08 | 12 | ID hold | DR25-03389 | 2025-12-16 |
| H112 | Paris Hill Jerseys | 325 | Dixie | 840003213160243 | JE | 2021-02-10 | 69 | Never sampled |   |   |
| H112 | Paris Hill Jerseys | 346 |   | 840003213160305 | JE | 2021-06-17 | 64 | In lab | DR26-03837 | 2026-11-11 |
| H112 | Paris Hill Jerseys | 364 | Marge | 840003213160373 | JE | 2022-02-21 | 56 | Resample | DR22-01665 | 2022-04-08 |
| H112 | Paris Hill Jerseys | 400 | Dot | 840003213160508 | JE | 2023-02-02 | 45 | Never sampled |   |   |
| H112 | Paris Hill Jerseys | 418 | Holly | 840003213160571 | JE | 2023-05-26 | 41 | Never sampled |   |   |
| H112 | Paris Hill Jerseys | 449 | Cassie | 840003213160685 | JE | 2024-04-03 | 31 | Never sampled |   |   |
| H112 | Paris Hill Jerseys | 452 | June | 840003213160698 | JE | 2024-04-10 | 31 | ID hold | DR24-02732 | 2024-08-26 |
| H112 | Paris Hill Jerseys | 487 | Cookie | 840003213160848 | JE | 2024-10-12 | 25 | Never sampled |   |   |
| H112 | Paris Hill Jerseys | 512 | Jade | 840003213160961 | JE | 2025-03-17 | 19 | Never sampled |   |   |
| H112 | Paris Hill Jerseys | 536 | Buttercup | 840003213161079 | JE | 2025-12-14 | 11 | Never sampled |   |   |
| H114 | Cold Brook Meadows | 115 | Marcy | 840003233654417 | HO | 2021-08-06 | 63 | ID hold | DR21-01434 | 2021-11-08 |
| H114 | Cold Brook Meadows | 144 | Echo | 840003233654550 | HO | 2023-01-19 | 45 | Never sampled |   |   |
| H114 | Cold Brook Meadows | 145 | Lena | 840003233654553 | HO | 2023-01-22 | 45 | Never sampled |   |   |
| H114 | Cold Brook Meadows | 187 | Blossom | 840003233654716 | HO | 2024-05-03 | 30 | Never sampled |   |   |
| H114 | Cold Brook Meadows | 193 |   | 840003233654747 | HO | 2024-06-06 | 29 | In lab | DR26-03838 | 2026-11-11 |
| H114 | Cold Brook Meadows | 195 | Apple | 840003233654754 | HO | 2024-07-08 | 28 | Never sampled |   |   |
| H114 | Cold Brook Meadows | 230 | Lady | 840003233654884 | HO | 2025-08-25 | 14 | Never sampled |   |   |
| H119 | Steuben View Dairy | 3108 |   | 840003263914876 | HO | 2018-10-03 | 97 | ID hold | DR20-00741 | 2020-07-30 |

… (45 more rows in the original file)
