"""Build the Benchline PAI 4.2 import file for site MIA1.

Usage:   python build_pai_file.py FOLDER ASOF [--out OUTFOLDER]
Example: python build_pai_file.py D:\\exports 20260213

FOLDER must hold, for the as-of date (YYYYMMDD):
    harborhr_employees_ASOF.csv, courseledger_completions_ASOF.csv,
    benchline_users_ASOF.csv and one QF-145-12*.xlsx authorization matrix.
Writes PAI_MIA1_ASOF.txt to OUTFOLDER (default: FOLDER).
Exit code 0 = file written. 1 = stopped, message on stderr, no file written
(any PAI file already there for the same date is removed, so it can't be sent by mistake).
"""
import argparse
import calendar
import datetime as dt
import os
import re
import sys
import unicodedata
from pathlib import Path

import openpyxl
import pandas as pd

SITE = "MIA1"
# Cost centers 4300-4799 must be listed here. Anything outside that range is OFC.
SHOP = {
    "4310-10": "HYD", "4310-20": "PNE", "4320-10": "ELE", "4320-20": "ELE",
    "4325-10": "ELE", "4330-10": "WHB", "4340-10": "MCH", "4340-20": "SPR",
    "4340-30": "SPR", "4350-10": "TDC", "4500-10": "QAI", "4500-20": "QAI",
    "4500-30": "QAI", "4600-10": "STR", "4600-20": "STR", "4700-10": "ENG",
    "4700-20": "PPC",
}
# Job code to role. Everyone in shop OFC is VIEW whatever the job code.
ROLE = {
    "T100": "TRNE", "T105": "TRNE", "T110": "TECH", "T120": "TECH", "T130": "TECH",
    "T140": "TECH", "T150": "TECH", "T160": "TECH", "T170": "TECH", "T210": "LEAD",
    "T220": "SUPV", "T230": "SUPV", "Q110": "INSP", "Q120": "INSP", "Q130": "INSP",
    "Q140": "INSP", "Q150": "INSP", "Q200": "INSP", "Q210": "INSP", "S110": "STOR",
    "S120": "STOR", "S130": "STOR", "S200": "STOR", "E110": "ENGR", "E120": "ENGR",
    "E200": "ENGR", "P110": "PLAN", "P120": "PLAN", "P200": "PLAN",
}
CERT = {"A&P": "AP", "Airframe": "AF", "Powerplant": "PP", "Repairman": "RP", "": ""}
STATUS = {"Active": "A", "Leave": "L", "Terminated": "T"}
# Logins that are not people in HR. Agency technicians are recognised by "(AGY)".
NOT_PEOPLE = {
    "AUDIT": "Auditor login", "BLSUPPORT": "Benchline support login",
    "RECVDOCK": "Shared terminal login", "SHIPDOCK": "Shared terminal login",
    "TESTBAY1": "Shared terminal login",
}
DONE, NOT_DONE = {"Passed", "Completed", "Credit"}, {"Failed", "Enrolled"}
HR_COLS = ["Employee No", "Badge", "Last Name", "First Name", "Suffix", "Former Last Name",
           "Status", "Hire Date", "Cost Center", "Job Code", "Supervisor No", "Work Email",
           "FAA Cert Type", "FAA Cert No"]
CL_COLS = ["Login", "Course Code", "Status", "Completion Date"]
BL_COLS = ["USER_ID", "USER_NAME", "BADGE", "EXT_EMP_NO", "SHOP"]
P_FIELDS = [("REC_TYPE", 1), ("ACTION", 1), ("USER_ID", 10), ("EXT_EMP_NO", 6), ("LAST_NAME", 30),
            ("FIRST_NAME", 20), ("SHOP", 3), ("ROLE", 4), ("SUPERVISOR_ID", 10), ("STATUS", 1),
            ("HIRE_DATE", 8), ("EMAIL", 60), ("FAA_CERT_TYPE", 2), ("FAA_CERT_NO", 12)]
P_OPTIONAL = {"SUPERVISOR_ID", "FAA_CERT_TYPE", "FAA_CERT_NO"}


class Stop(Exception):
    pass


def ascii_upper(s):
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().upper()


def read_csv(path, encoding, cols):
    if not path.is_file():
        raise Stop(f"Missing file: {path}")
    try:
        df = pd.read_csv(path, encoding=encoding, dtype=str, keep_default_na=False)
    except (UnicodeDecodeError, ValueError) as e:
        raise Stop(f"Cannot read {path.name} as {encoding} CSV: {e}")
    missing = [c for c in cols if c not in df.columns]
    if missing:
        raise Stop(f"{path.name}: missing column(s) {', '.join(missing)}")
    if df.empty:
        raise Stop(f"{path.name}: no rows")
    return df.apply(lambda c: c.str.strip())


def us_date(s, what):
    try:
        return dt.datetime.strptime(s, "%m/%d/%Y").date()
    except ValueError:
        raise Stop(f"{what}: bad date '{s}'")


def read_matrix(folder):
    """Return ({auth: ([courses], needs_cert)}, {course: months or None}, {code: course})."""
    files = [f for f in folder.glob("QF-145-12*.xlsx") if not f.name.startswith("~$")]
    if len(files) != 1:
        raise Stop(f"Expected one QF-145-12*.xlsx matrix in {folder}, found {len(files)}. "
                   "Leave only the current revision there.")
    try:
        wb = openpyxl.load_workbook(files[0], data_only=True)
        auth_rows = [list(r) for r in wb["Authorizations"].iter_rows(values_only=True)]
        course_rows = [list(r) for r in wb["Courses"].iter_rows(values_only=True)]
    except Exception as e:
        raise Stop(f"Cannot read matrix {files[0].name}: {e}")
    text = lambda v: "" if v is None else str(v).strip()

    def table(rows, key):
        for i, r in enumerate(rows):
            if text(r[0]) == key:
                return [text(v) for v in r], [x for x in rows[i + 1:] if text(x[0])]
        raise Stop(f"Matrix {files[0].name}: no '{key}' heading row")

    months, alias = {}, {}
    for r in table(course_rows, "Course")[1]:
        code, interval = text(r[0]), text(r[2])
        if interval.lower() == "initial only":
            months[code] = None
        elif interval.isdigit() and int(interval) > 0:
            months[code] = int(interval)
        else:
            raise Stop(f"Matrix: course {code} has interval '{interval}'")
        for a in [code] + [x.strip() for x in text(r[3]).split(";") if x.strip()]:
            if alias.setdefault(a, code) != code:
                raise Stop(f"Matrix: course code {a} is listed under both {alias[a]} and {code}")
    head, body = table(auth_rows, "Code")
    if "FAA certificate" not in head:
        raise Stop("Matrix: no 'FAA certificate' column")
    cert_col, auths = head.index("FAA certificate"), {}
    for r in body:
        code = text(r[0])
        for i in range(2, len(head)):
            if i != cert_col and text(r[i]).upper() not in ("", "X"):
                raise Stop(f"Matrix: {code}/{head[i]} holds '{text(r[i])}', expected X or blank")
        need = [head[i] for i in range(2, len(head)) if i != cert_col and text(r[i]).upper() == "X"]
        bad = [c for c in need if c not in months]
        if not need or bad or code in auths or len(code) > 6 or text(r[cert_col]).lower() not in ("", "yes", "no"):
            raise Stop(f"Matrix: authorization {code} is not usable (duplicate, no courses, "
                       f"bad certificate flag, or courses missing from Courses sheet: {bad})")
        auths[code] = (need, text(r[cert_col]).lower() == "yes")
    return auths, months, alias


def good_through(done, months):
    if months is None:
        return None
    y, m = divmod(done.year * 12 + done.month - 1 + months, 12)
    return dt.date(y, m + 1, calendar.monthrange(y, m + 1)[1])


def shop_of(cc):
    m = re.fullmatch(r"(\d{4})(-\d+)?", cc)
    if not m:
        raise Stop(f"Cost center '{cc}' is not in the form 9999-99")
    if not 4300 <= int(m[1]) <= 4799:
        return "OFC"
    if cc not in SHOP:
        raise Stop(f"Cost center {cc} has no shop. Add it to SHOP in this script.")
    return SHOP[cc]


def new_user_id(first, last, taken):
    base = re.sub("[^A-Z]", "", ascii_upper(first))[:1] + re.sub("[^A-Z]", "", ascii_upper(last))
    uid, n = base[:10], 2
    while uid in taken:
        uid = base[:10 - len(str(n))] + str(n)
        n += 1
    return uid


def build(folder, asof):
    """Return a dict with the file lines plus what the mapping workbook needs."""
    folder, tag = Path(folder), asof.strftime("%Y%m%d")
    auths, months, alias = read_matrix(folder)
    hr = read_csv(folder / f"harborhr_employees_{tag}.csv", "cp1252", HR_COLS)
    cl = read_csv(folder / f"courseledger_completions_{tag}.csv", "utf-8-sig", CL_COLS)
    bl = read_csv(folder / f"benchline_users_{tag}.csv", "utf-8-sig", BL_COLS)

    # HR: one person per e-mail address; a rehire is the active (or on-leave) record.
    recs = {}
    for r in hr.to_dict("records"):
        no = r["Employee No"]
        if not re.fullmatch(r"\d{1,6}", no) or no in recs:
            raise Stop(f"HR: employee number '{no}' is duplicated or not 1-6 digits")
        if r["Status"] not in STATUS:
            raise Stop(f"HR {no}: unknown status '{r['Status']}'")
        if r["FAA Cert Type"] not in CERT or (r["FAA Cert Type"] and not r["FAA Cert No"]):
            raise Stop(f"HR {no}: unknown FAA certificate type or no certificate number")
        r["Work Email"] = r["Work Email"].lower()
        if "@" not in r["Work Email"]:
            raise Stop(f"HR {no}: no work email")
        r["hired"] = us_date(r["Hire Date"], f"HR {no} hire date")
        recs[no] = r
    by_mail, person = {}, {}
    for r in recs.values():
        by_mail.setdefault(r["Work Email"], []).append(r)
    for mail, group in by_mail.items():
        live = [r for r in group if r["Status"] != "Terminated"]
        if len(live) > 1:
            raise Stop(f"HR: {mail} is on more than one current employee: "
                       + ", ".join(r["Employee No"] for r in live))
        main = live[0] if live else max(group, key=lambda r: r["hired"])
        for r in group:
            person[r["Employee No"]] = main["Employee No"]
    badges, names = {}, {}
    for no, r in recs.items():
        b = r["Badge"].lstrip("0")
        if b:
            if person[badges.setdefault(b, no)] != person[no]:
                raise Stop(f"HR: badge {r['Badge']} is on both {badges[b]} and {no}")
        for last in {r["Last Name"], r["Former Last Name"]} - {""}:
            names.setdefault(ascii_upper(f"{last}, {r['First Name']}"), set()).add(person[no])

    # Benchline logins to people.
    uid_of, how, leftovers, taken = {}, {}, [], set()
    for u in bl.to_dict("records"):
        uid, name = u["USER_ID"], u["USER_NAME"]
        if not uid or uid in taken:
            raise Stop(f"Benchline: user ID '{uid}' is blank or duplicated")
        taken.add(uid)
        if "(AGY)" in name.upper() or uid in NOT_PEOPLE:
            leftovers.append((u, NOT_PEOPLE.get(uid, "Agency technician, not in HR")))
            continue
        ext, badge = u["EXT_EMP_NO"], u["BADGE"].lstrip("0")
        hits = names.get(ascii_upper(name), set())
        if ext:
            if ext not in recs:
                raise Stop(f"Benchline {uid}: EXT_EMP_NO {ext} is not in HR")
            src, method = ext, "EXT_EMP_NO"
        elif badge in badges:
            src, method = badges[badge], "Badge"
            if person[src] not in hits:
                raise Stop(f"Benchline {uid}: badge {badge} belongs to HR {src}, but the name "
                           f"'{name}' does not match. Correct the badge in Benchline.")
        else:
            if len(hits) != 1:
                raise Stop(f"Benchline {uid} ({name}): no badge match and {len(hits)} name matches "
                           "in HR. Fix the login, or add it to NOT_PEOPLE if it is shared.")
            src = next(iter(hits))
            method = "Name (badge not in HR)" if badge else "Name (badge blank)"
        no = person[src]
        if no != src:
            method += f", old HR record {src}, rehired as {no}"
        if no in uid_of:
            raise Stop(f"Benchline: {uid_of[no]} and {uid} are both HR {no}")
        uid_of[no], how[no] = uid, method
    existing = set(uid_of)

    # Who goes in.
    chosen = []
    for no in sorted(set(person.values()), key=int):
        r = recs[no]
        r["shop"] = shop_of(r["Cost Center"])
        if no in existing or (r["Status"] != "Terminated" and r["shop"] != "OFC"):
            if r["shop"] != "OFC" and r["Job Code"] not in ROLE:
                raise Stop(f"HR {no}: job code {r['Job Code']} has no role. Add it to ROLE in this script.")
            r["role"] = "VIEW" if r["shop"] == "OFC" else ROLE[r["Job Code"]]
            if no not in existing:
                uid_of[no] = new_user_id(r["First Name"], r["Last Name"], taken)
                taken.add(uid_of[no])
                how[no] = "New user, no Benchline login"
            chosen.append(no)

    # Training by person, through current and former-name logins.
    login_of = {mail: person[g[0]["Employee No"]] for mail, g in by_mail.items()}
    for no, r in recs.items():
        if r["Former Last Name"]:
            clean = lambda s: re.sub("[^a-z]", "", ascii_upper(s).lower())
            old = f"{clean(r['First Name'])}.{clean(r['Former Last Name'])}@{r['Work Email'].split('@')[1]}"
            if login_of.setdefault(old, person[no]) != person[no]:
                raise Stop(f"CourseLedger login {old} could be HR {no} or HR {login_of[old]}")
    logins, training, orphan = {}, {}, set()
    for i, c in enumerate(cl.to_dict("records"), 2):
        login = c["Login"].lower()
        if c["Status"] not in DONE | NOT_DONE:
            raise Stop(f"CourseLedger line {i}: unknown status '{c['Status']}'")
        if login not in login_of:
            orphan.add(login)
            continue
        no = login_of[login]
        logins.setdefault(no, set()).add(login)
        if c["Status"] in DONE and c["Course Code"] in alias:
            d = us_date(c["Completion Date"], f"CourseLedger line {i}")
            if d <= asof:
                training.setdefault(no, {}).setdefault(alias[c["Course Code"]], []).append(d)

    P, A, no_cert = [], [], []
    live = {n for n in chosen if recs[n]["Status"] != "Terminated"}
    for no in chosen:
        r = recs[no]
        boss = person.get(r["Supervisor No"])
        P.append(["P", "C" if no in existing else "A", uid_of[no], no,
                  " ".join(x for x in (r["Last Name"], r["Suffix"]) if x), r["First Name"],
                  r["shop"], r["role"], uid_of[boss] if boss in live else "", STATUS[r["Status"]],
                  r["hired"].strftime("%Y%m%d"), r["Work Email"], CERT[r["FAA Cert Type"]],
                  r["FAA Cert No"] if r["FAA Cert Type"] else ""])
        if no not in live or r["role"] == "TRNE":
            continue
        t = training.get(no, {})
        for code, (need, needs_cert) in auths.items():
            if not all(c in t for c in need):
                continue
            if needs_cert and not r["FAA Cert Type"]:
                no_cert.append((no, code))
                continue
            eff = max(min(t[c]) for c in need)
            ends = [e for e in (good_through(max(t[c]), months[c]) for c in need) if e]
            exp = min(ends) if ends else None
            A.append(["A", uid_of[no], code, "X" if exp and exp < asof else "C",
                      eff.strftime("%Y%m%d"), exp.strftime("%Y%m%d") if exp else ""])
    A.sort(key=lambda a: (a[1], a[2]))
    rows = [["H", "PAI", "4.2", SITE, tag]] + P + A
    rows.append(["T", str(len(P)), str(len(A)), str(sum(int(p[3]) for p in P))])
    check(rows, set(auths))
    return dict(rows=rows, P=P, A=A, recs=recs, person=person, uid_of=uid_of, how=how, logins=logins,
                leftovers=leftovers, no_cert=no_cert, orphan=orphan, training=training,
                auths=auths, months=months, bl=bl, cl=cl)


def check(rows, auth_codes):
    """Check the finished records against the spec; stop on the first problem."""
    P, A = [r for r in rows if r[0] == "P"], [r for r in rows if r[0] == "A"]
    for r in rows:
        for v in r:
            if v != v.strip() or re.search(r"[|\r\n\t]", v):
                raise Stop(f"Spec check: pipe, tab, line break or outer space in value '{v}' of {r}")
    ok = {p[2] for p in P if p[9] in "AL"}
    for p in P:
        for (f, size), v in zip(P_FIELDS, p):
            if len(v) > size or (not v and f not in P_OPTIONAL):
                raise Stop(f"Spec check: {f} '{v}' is empty or over {size} characters, employee {p[3]}")
        if p[8] and p[8] not in ok:
            raise Stop(f"Spec check: supervisor {p[8]} of {p[2]} is not a current P record")
    for i in (2, 3):
        if len({p[i] for p in P}) != len(P):
            raise Stop(f"Spec check: duplicate {P_FIELDS[i][0]}")
    if len({(a[1], a[2]) for a in A}) != len(A):
        raise Stop("Spec check: duplicate authorization")
    for a in A:
        if a[1] not in ok or a[2] not in auth_codes:
            raise Stop(f"Spec check: bad authorization record {a}")


def main():
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(errors="replace")
    ap = argparse.ArgumentParser(description="Build the Benchline PAI 4.2 file for MIA1.")
    ap.add_argument("folder", help="folder with the three exports and the matrix")
    ap.add_argument("asof", help="as-of date, YYYYMMDD")
    ap.add_argument("--out", help="output folder (default: same folder)")
    a = ap.parse_args()
    target = tmp = None
    try:
        if not re.fullmatch(r"\d{8}", a.asof):
            raise Stop(f"As-of date '{a.asof}' is not YYYYMMDD")
        try:
            asof = dt.datetime.strptime(a.asof, "%Y%m%d").date()
        except ValueError:
            raise Stop(f"As-of date '{a.asof}' is not a real date")
        out = Path(a.out or a.folder)
        if not out.is_dir():
            raise Stop(f"Folder not found: {out}")
        target = out / f"PAI_{SITE}_{a.asof}.txt"
        tmp = target.with_suffix(".tmp")
        target.unlink(missing_ok=True)
        res = build(a.folder, asof)
        tmp.write_bytes("".join("|".join(r) + "\r\n" for r in res["rows"]).encode("utf-8"))
        os.replace(tmp, target)
    except Exception as e:
        if tmp:
            try:
                tmp.unlink(missing_ok=True)
            except OSError:
                pass
        kind = "" if isinstance(e, Stop) else f"unexpected {type(e).__name__}: "
        print(f"STOPPED, no file written. {kind}{e}", file=sys.stderr)
        return 1
    print(f"Wrote {target}: {len(res['P'])} P, {len(res['A'])} A, hash {res['rows'][-1][3]}")
    for no, code in res["no_cert"]:
        print(f"NOTE for Quality: {res['uid_of'][no]} ({no}) has {code} training but no FAA certificate in HR")
    return 0


if __name__ == "__main__":
    sys.exit(main())
