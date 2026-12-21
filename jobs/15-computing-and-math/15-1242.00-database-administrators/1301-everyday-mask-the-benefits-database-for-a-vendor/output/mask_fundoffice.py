#!/usr/bin/env python3
r"""
mask_fundoffice.py    version 1.0    December 2026

Builds the masked copy of fundoffice for an outside recipient, under DP-07
(Release Masking Register). Written for register revision 3.1.

RUN INSTRUCTIONS
================
Needs Python 3.8 or later, standard library only. It reads the plain-format
pg_dump file directly. It does not connect to a database and never changes the
extract. Run it on the utility host as the DBA account.

 1. Key directory. FIRST RUN ON A HOST ONLY. Skip this if it already holds
    dp07.key and crosswalk.json; a new key gives every member a new identity.

        install -d -m 700 /srv/dba/secure/dp07
        (then add --init-key to the mask command in step 2, once)

 2. Build the release file.

        python3 mask_fundoffice.py mask \
            --source   fundoffice_YYYYMMDD.sql \
            --register DP-07_masking_register_rN.N.xlsx \
            --as-of    YYYY-MM-DD \
            --key-dir  /srv/dba/secure/dp07 \
            --out      fundoffice_vendor_YYYYMMDD.sql

 3. Check the finished file. This prints counts only, in the order of MDR-1
    sections 1 to 4. Exit status is 0 when every check has no exceptions.

        python3 mask_fundoffice.py check \
            --source ... --register ... --as-of ... --release <the --out file>

    Add --key-dir if you have created any notes_*.txt file (see below).

 4. MDR-1 check 1. Load the release into an empty PostgreSQL 16 database.

        createdb mdrtest
        psql -X -v ON_ERROR_STOP=1 -d mdrtest -f fundoffice_vendor_YYYYMMDD.sql

 5. MDR-1 check 11. Read the notes in the loaded copy, then drop it.

        psql -X -d mdrtest -c "select note_id, note_text from call_note order by 1"
        dropdb mdrtest

WHEN IT STOPS
=============
It stops and writes no release file if it meets something the register does not
cover: a new or missing table or column, an unknown treatment code, a date in the
extract later than --as-of, a key directory other accounts can open.

It also stops if a call note still holds a word or number it does not recognize
after redaction. The words go to <key-dir>/notes_review.txt with the note ids.
Put each one in the right file in the key directory, one per line, and run again:
        notes_names.txt      it is a person's name: redact it everywhere
        notes_employers.txt  it is a contributing employer: redact it everywhere
        notes_words.txt      it is an ordinary word or number: leave it

WHAT IS HELD BETWEEN RELEASES
=============================
<key-dir>/crosswalk.json keeps the substitutes for SSN, NAME, MEMNO, TAXID and
BANKA, so a member looks the same in every refresh. Back it up with dp07.key.
Source values are stored there only as keyed digests. SHIFT, ADDR and PHONE come
from the key and the record's ID, so they hold too. A substitute birth date is
kept until it would give the wrong age, then redrawn.
If two people who already hold different substitute surnames become one household,
both keep them (DP-07 rule 12) and the run reports it.
Running the same extract again straight away gives the same release file.
"""

import argparse
import collections
import datetime as dt
import fcntl
import hashlib
import hmac
import json
import os
import re
import secrets
import stat
import sys
import unicodedata
import xml.etree.ElementTree as ET
import zipfile
from decimal import Decimal

VERSION = "1.0"
WRITTEN_FOR = "3.1"
NULL = r"\N"
OLDEST = dt.date(1936, 6, 30)      # DOB treatment, 90 and over
ROUTING = "123456780"              # BANKR treatment
CODES = {"KEEP", "EMPTY", "SSN", "NAME", "NAMEKEY", "DOB", "SHIFT", "ADDR", "CITY",
         "ZIP3", "PHONE", "EMAIL", "MEMNO", "CLMNO", "TAXID", "BANKR", "BANKA",
         "DXSEN", "ORG", "USER", "PWD", "PATH", "REDACT"}


class Stop(Exception):
    """Something the register or this script does not cover. Nothing is released."""


# ---------------------------------------------------------------- register

def read_xlsx(path):
    """Sheet name -> list of rows (lists of text), standard library only."""
    m = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
    r = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
    out = {}
    with zipfile.ZipFile(path) as z:
        shared = []
        if "xl/sharedStrings.xml" in z.namelist():
            for si in ET.fromstring(z.read("xl/sharedStrings.xml")).iter(m + "si"):
                shared.append("".join(t.text or "" for t in si.iter(m + "t")))
        rels = {e.get("Id"): e.get("Target")
                for e in ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))}
        for sh in ET.fromstring(z.read("xl/workbook.xml")).iter(m + "sheet"):
            target = rels[sh.get(r + "id")].lstrip("/")
            if not target.startswith("xl/"):
                target = "xl/" + target
            rows = []
            for row in ET.fromstring(z.read(target)).iter(m + "row"):
                cells = {}
                for c in row.iter(m + "c"):
                    col = 0
                    for ch in re.match(r"[A-Z]+", c.get("r"))[0]:
                        col = col * 26 + ord(ch) - 64
                    v = c.find(m + "v")
                    if c.get("t") == "inlineStr":
                        val = "".join(t.text or "" for t in c.iter(m + "t"))
                    elif v is None:
                        val = ""
                    elif c.get("t") == "s":
                        val = shared[int(v.text)]
                    else:
                        val = v.text
                    cells[col] = (val or "").strip()
                rows.append([cells.get(i, "") for i in range(1, max(cells, default=0) + 1)])
            out[sh.get("name")] = rows
    return out


class Register:
    def __init__(self, path):
        x = read_xlsx(path)
        self.revision = next((r[1] for r in x["General"] if r and r[0] == "Revision"), "?")
        self.columns = collections.OrderedDict()
        for r in x["Columns"][1:]:
            if r and r[0]:
                self.columns.setdefault(r[0], collections.OrderedDict())[r[1]] = r[5]
        self.zip3 = {r[0].zfill(3) for r in x["ZIP3"][1:] if r and r[0]}
        names = x["Names"][1:]
        self.surnames = [r[0] for r in names if r and r[0]]
        self.first = {"M": [r[1] for r in names if len(r) > 1 and r[1]],
                      "F": [r[2] for r in names if len(r) > 2 and r[2]]}
        used = {c for t in self.columns.values() for c in t.values()}
        if used - CODES:
            raise Stop("Treatment codes this script does not know: %s" % sorted(used - CODES))
        if not (self.zip3 and self.surnames and self.first["M"] and self.first["F"]):
            raise Stop("The ZIP3 or Names sheet is empty.")
        if self.revision != WRITTEN_FOR:
            warn("Register is revision %s. This script was written for %s. Compare the "
                 "Treatments sheets before releasing anything." % (self.revision, WRITTEN_FOR))


def warn(msg):
    print("WARNING: " + msg, file=sys.stderr)


# ---------------------------------------------------------------- dump

COPY = re.compile(r"^COPY public\.(\w+) \((.*)\) FROM stdin;$")
UNESC = {"b": "\b", "f": "\f", "n": "\n", "r": "\r", "t": "\t", "v": "\v", "\\": "\\"}


def decode(v):
    if v == NULL:
        return None
    return re.sub(r"\\(.)", lambda m: UNESC.get(m[1], m[1]), v) if "\\" in v else v


def encode(v):
    if v is None:
        return NULL
    return (v.replace("\\", "\\\\").replace("\n", "\\n").replace("\r", "\\r")
             .replace("\t", "\\t"))


class Dump:
    """A plain pg_dump file as a list of text lines and COPY blocks."""

    def __init__(self, path):
        raw = open(path, "rb").read()
        self.sha = hashlib.sha256(raw).hexdigest()
        self.text = raw.decode("utf-8")
        self.parts, self.tables, self.cols = [], {}, {}
        lines = self.text.split("\n")
        i = 0
        while i < len(lines):
            m = COPY.match(lines[i])
            if not m:
                if lines[i].startswith(("COPY ", "INSERT INTO ")):
                    raise Stop("Line %d: data outside the expected COPY format." % (i + 1))
                self.parts.append(lines[i])
                i += 1
                continue
            t, cols = m[1], [c.strip('"') for c in m[2].split(", ")]
            rows = []
            i += 1
            while lines[i] != "\\.":
                f = [decode(v) for v in lines[i].split("\t")]
                if len(f) != len(cols):
                    raise Stop("Line %d: wrong number of fields for %s." % (i + 1, t))
                rows.append(dict(zip(cols, f)))
                i += 1
            i += 1
            self.parts.append((t, cols))
            self.tables[t], self.cols[t] = rows, cols


DROP = re.compile(r"^(GRANT|REVOKE|ALTER DEFAULT PRIVILEGES|SET SESSION AUTHORIZATION|SET ROLE"
                  r"|ALTER [A-Z ]+ .* OWNER TO)\b.*;$|^\\(un)?restrict\b")


def clean_ddl(parts):
    """Drop owner and privilege statements, with their pg_dump comment headers."""
    out, i = [], 0
    while i < len(parts):
        p = parts[i]
        if isinstance(p, str):
            if p.startswith("-- Name: ") and "; Type: ACL;" in p or "; Type: DEFAULT ACL;" in p:
                if out and out[-1] == "--":
                    out.pop()
                i += 1
                if i < len(parts) and parts[i] == "--":
                    i += 1
                continue
            if DROP.match(p):
                i += 1
                continue
            if p.startswith("-- ") and "; Owner: " in p:
                p = p[:p.index("; Owner: ")] + "; Owner: -"
            if p == "" and len(out) > 1 and out[-1] == "" and out[-2] == "":
                i += 1
                continue
        out.append(p)
        i += 1
    for p in out:
        if isinstance(p, str) and re.search(r"\bOWNER TO\b|^\s*(GRANT|REVOKE)\b", p):
            raise Stop("Owner or privilege statement in a form not expected: " + p[:80])
    return out


def check_columns(dump, reg):
    problems = []
    for t in sorted(set(dump.cols) | set(reg.columns)):
        a, b = set(dump.cols.get(t, [])), set(reg.columns.get(t, {}))
        for c in sorted(a - b):
            problems.append("%s.%s is in the extract but not in the register" % (t, c))
        for c in sorted(b - a):
            problems.append("%s.%s is in the register but not in the extract" % (t, c))
    for t, cols in reg.columns.items():
        if "EMPTY" in cols.values() and set(cols.values()) != {"EMPTY"}:
            problems.append("%s is EMPTY on some columns only" % t)
    if problems:
        raise Stop("Register and extract do not match:\n  " + "\n  ".join(problems))


# ---------------------------------------------------------------- people

def date(s):
    return dt.date(int(s[:4]), int(s[5:7]), int(s[8:10])) if s else None


def age(dob, on):
    return on.year - dob.year - ((on.month, on.day) < (dob.month, dob.day))


def years_before(d, n):
    try:
        return d.replace(year=d.year - n)
    except ValueError:
        return dt.date(d.year - n, 3, 1)


def digits(s):
    return re.sub(r"\D", "", s or "")


def split_beneficiary(full):
    """'LAST, FIRST M' -> (last, first). The initial is not part of the match."""
    last, _, first = full.partition(", ")
    return last, re.sub(r" [A-Z]\.?$", "", first)


class Person:
    __slots__ = ("recs", "last", "first", "dob", "sex", "ssn", "pids", "key", "sub")

    def __init__(self, recs):
        self.recs = sorted(recs)          # participant first, then dependent, then beneficiary
        _, _, _, self.ssn, self.last, self.first, self.dob, self.sex = self.recs[0]
        self.ssn = next((r[3] for r in self.recs if r[3]), "")
        self.dob = next((r[6] for r in self.recs if r[6]), "")
        self.sex = next((r[7] for r in self.recs if r[7]), "")
        self.pids = sorted({r[2] for r in self.recs})
        self.key = None
        self.sub = {}


def build_people(tables):
    """DP-07 person matching. Returns people and an index from record to person."""
    recs = []
    for r in tables["participant"]:
        recs.append((0, int(r["participant_id"]), int(r["participant_id"]), digits(r["ssn"]),
                     r["last_name"], r["first_name"], r["dob"] or "", r["sex"] or ""))
    for r in tables["dependent"]:
        recs.append((1, int(r["dependent_id"]), int(r["participant_id"]), digits(r["ssn"]),
                     r["last_name"], r["first_name"], r["dob"] or "", r["sex"] or ""))
    for r in tables["beneficiary"]:
        if r["relationship"] in ("EST", "TRU"):
            continue
        last, first = split_beneficiary(r["full_name"])
        if not first:
            raise Stop("beneficiary_id %s: full_name is not LAST, FIRST and the relationship is "
                       "not EST or TRU." % r["beneficiary_id"])
        recs.append((2, int(r["beneficiary_id"]), int(r["participant_id"]), digits(r["ssn"]),
                     last, first, r["dob"] or "", ""))
    recs.sort()
    groups, named = collections.OrderedDict(), {}
    for r in recs:                                    # rule 1: same SSN
        if r[3]:
            groups.setdefault(r[3], []).append(r)
            if r[6]:
                named.setdefault((r[2], r[4], r[5], r[6]), r[3])
    for r in recs:                                    # rule 2: blank SSN
        if not r[3]:
            k = (r[2], r[4], r[5], r[6])
            g = named.get(k) if r[6] else None
            groups.setdefault(g or (k if r[6] else r[:2]), []).append(r)
    people = [Person(g) for g in groups.values()]
    people.sort(key=lambda p: p.recs[0][:2])
    return people, {r[:2]: p for p in people for r in p.recs}


def households(people):
    """Groups of people who must share a substitute surname."""
    parent = {}

    def find(x):
        parent.setdefault(x, x)
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for p in people:
        for pid in p.pids:
            parent[find((pid, p.last))] = find((p.pids[0], p.last))
    out = collections.OrderedDict()
    for p in people:
        out.setdefault(find((p.pids[0], p.last)), []).append(p)
    return list(out.values())


# ---------------------------------------------------------------- key and crosswalk

class Vault:
    KINDS = ("person", "alias", "member", "tax", "account", "contact")

    def __init__(self, path, init):
        if not os.path.isdir(path):
            raise Stop("Key directory %s does not exist. See step 1 at the top of the script." % path)
        st = os.stat(path)
        if st.st_uid != os.geteuid() or stat.S_IMODE(st.st_mode) & 0o077:
            raise Stop("%s must belong to this account with mode 700." % path)
        self.dir = path
        self.lock = open(os.path.join(path, ".lock"), "w")
        fcntl.flock(self.lock, fcntl.LOCK_EX)
        kf, self.cf = os.path.join(path, "dp07.key"), os.path.join(path, "crosswalk.json")
        self.new = False
        if init:
            if os.path.exists(kf) or os.path.exists(self.cf):
                raise Stop("--init-key was given but a key or crosswalk already exists. "
                           "Run again without it.")
            self.write(kf, secrets.token_hex(32) + "\n")
            self.new = True
        for f in (kf,) if self.new else (kf, self.cf):
            if not os.path.exists(f):
                raise Stop("%s is missing. Restore it from backup. Without it every member "
                           "would get a new identity." % f)
            if stat.S_IMODE(os.stat(f).st_mode) & 0o077:
                raise Stop("%s must have mode 600." % f)
        self.key = bytes.fromhex(open(kf).read().strip())
        self.map = {k: {} for k in self.KINDS} if self.new else json.load(open(self.cf))

    def write(self, path, text):
        tmp = path + ".tmp"
        with os.fdopen(os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600), "w",
                       encoding="utf-8") as f:
            f.write(text)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, path)

    def save(self):
        if os.path.exists(self.cf):
            self.write(self.cf + ".previous", open(self.cf).read())
        self.write(self.cf, json.dumps(self.map, sort_keys=True, indent=0))

    def token(self, *what):
        return hmac.new(self.key, ("token|" + "|".join(map(str, what))).encode(),
                        hashlib.sha256).hexdigest()[:40]

    def draws(self, *what):
        """Endless keyed random integers for one purpose and one record."""
        label, n = "draw|" + "|".join(map(str, what)), 0
        while True:
            yield int.from_bytes(hmac.new(self.key, ("%s|%d" % (label, n)).encode(),
                                          hashlib.sha256).digest(), "big")
            n += 1

    def lines(self, name):
        p = os.path.join(self.dir, name)
        if not os.path.exists(p):
            return []
        return [s.strip() for s in open(p, encoding="utf-8") if s.strip()]


# ---------------------------------------------------------------- call notes

MON = (r"(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|June?|July?|Aug(?:ust)?"
       r"|Sept?(?:ember)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)")
STATES = ("AL AK AZ AR CA CO CT DE DC FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV "
          "NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY").replace(" ", "|")
STREET = (r"(?:Rd|Road|Ave?|Avenue|St|Street|Ln|Lane|Dr|Drive|Blvd|Boulevard|Way|Pl|Place|Ct|Court"
          r"|Cir|Circle|Pkwy|Parkway|Hwy|Highway|Trl|Trail|Ter|Terrace|Loop)")
RE_EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
RE_CLAIM = re.compile(r"\b[A-Z]\d{2}-\d{7}\b", re.I)
RE_MEMBER = re.compile(r"\bAC[- ]?\d{6}\b", re.I)
RE_ACCT = re.compile(r"(\b(?:acct|account|a/c)\b\.?(?: (?:no\.?|number|#))?"
                     r"(?: (?:ends|ending)(?: in)?)? ?)(\d[\d -]{2,18}\d)\b", re.I)
RE_LAST4 = re.compile(r"(\b(?:last (?:4|four)|(?:SSN|social) (?:ends|ending)(?: in)?)"
                      r"(?: (?:of )?(?:SSN|social))?:? ?)(\d{4})\b", re.I)
RE_SSN = re.compile(r"(?<![\d-])\d{3}[- .]\d{2}[- .]\d{4}(?![\d-])|(?<![\d-])\d{9}(?![\d-])")
RE_PHONE = re.compile(r"(?<![\d-])(?:1[-. ])?(?:\(\d{3}\) ?|\d{3}[-. ])\d{3}[-. ]\d{4}(?!\d)"
                      r"|(?<![\d-])\d{10}(?![\d-])")
RE_ADDR = re.compile(
    r"\b(?:P\.? ?O\.? Box \d+|\d{1,5} (?:[NSEW]\.? )?(?:(?:[A-Z][\w']*|\d+(?:st|nd|rd|th)) ){1,4}?"
    + STREET + r"\b\.?)(?:,? ?(?:(?:Apt|Unit|Spc|Space|Ste|Suite|Lot)\.? ?#? ?|# ?)[\w-]+)?"
    r"(?P<tail>,? (?P<city>(?:[A-Z][\w.'-]+ ?){1,3}?),? ?(?:(?:" + STATES + r")\b(?:,? \d{5}(?:-\d{4})?)?"
    r"|\d{5}(?:-\d{4})?))?")
RE_DATE = re.compile(
    r"(?<![\w/-])(?:\d{4}-\d{1,2}-\d{1,2}|\d{1,2}([/-])\d{1,2}\1(?:\d{4}|\d{2})|\d{1,2}/\d{1,2}"
    r"|" + MON + r"\.? \d{1,2}(?:st|nd|rd|th)?(?:,? (?:19|20)\d{2})?"
    r"|\d{1,2} " + MON + r"\.?(?:,? (?:19|20)\d{2})?)(?![\w/]|-\d)", re.I)
TAG = re.compile(r"\[(?:NAME|SSN|MEMBER NO|CLAIM NO|PHONE|EMAIL|DATE|ADDRESS|ACCOUNT|EMPLOYER)\]")

# Places in a note where the next or previous words are a person, known to us or not.
W = r"[A-Z][\w'-]+"
NAMEISH = r"(?:(?:St\. |De La |De |Van |Mc)?" + W + r")(?: (?:[A-Z]\.? )?(?:St\. |De La |De |Van )?" + W + r")?"
CONTEXT = [re.compile(p) for p in (
    r"\b(?:atty|attorney|witness|Attorney|Atty|Witness)\.? (" + NAMEISH + r")",
    r"\b(?:[Ss]pouse|[Dd]aughter|[Ss]on|[Ww]ife|[Hh]usband|[Nn]iece|[Nn]ephew|[Mm]other|[Ff]ather"
    r"|[Ss]ister|[Bb]rother) (" + NAMEISH + r")",
    r"\b(?:Mr|Ms|Mrs|Miss|Dr)\.? (" + NAMEISH + r")",
    r"\b(?:spoke w/|spoke with|c/o|reported by) (" + NAMEISH + r")",
    r"\b(" + NAMEISH + r") \((?:son|daughter|spouse|wife|husband|niece|nephew|brother|sister"
    r"|mother|father)\)",
    r"\b(" + NAMEISH + r"), (?:son|daughter|spouse|niece|nephew|brother|sister)\b")]

# Ordinary words seen in fundoffice notes. Anything else left after redaction stops the run.
WORDS = set("""
about accept accident acct ach action add addr address adj advise advised aid allow allowance
also amt and answer appeal applied approved apr april asked asking at attached atty aug august
auth auto award back balance bank be bene benefit billing birth bounced business by c/o call
called caller card care cashed cell cert change changes check ck claim clearinghouse closed coa
cob cobra cola coming complete confirmed continues copy correct corrected correction could
counsel coverage crown cycle daughter day days deadline death dec december decree deductible
denied dependent deposit direct divorce dob docs dos draft dup earlier eff effective election
email ends enrollment eob eobs er error ex-spouse explained fall family fax feb february fee
file filing first follow for form forms freeze fri friday from fund further gave grace has
hearing her hipaa hold home hours hrs id if in info is it itemized jan january jul july jun june
laid last late leave left letter letterhead lien life limit limits lockbox login lost low lvm
mail mailed mar march marriage matched may mbr member mil missing mo mon monday month mortgage
mos moved mr mri mrs ms must mva n/a name need needed network never new next niece no not notes
nothing notice notified nov november now npi oct october of off office ok old on one op open
orders other out outpt over packet paid paper pay pct pending pension per phone plan pls poa
portal post posted postmarked preauth primary printout processed proof pt pymt qdro
questionnaire re rec'd reciprocity records refaxed reinstated reissue release remits remittance
remove reordered report reported reports reprint req request requested resend resent reserve
reset resubmit return returned rights runs sat saturday says scanned schedule self self-pay sent
sep september short should showing side signature signed since slip son spd spoke spouse ss ssn
still stmt stubs subrogation sun sunday tax term the this thru thu thurs thursday til timely to
today told tomorrow town transferred trouble try tue tues tuesday turns under upd update updated
upset verified vision visit visits vm voided vs w walked wants was wed wednesday weekly what
when will withholding within witness wk wks worked working writing wrong yesterday yet yr
""".split())
NUMBERS = re.compile(r"""\$[\d,]+(?:\.\d\d)?|\bL-\d{1,4}\b|\b1099-R\b|\bW-4P\b|\bR\d\d\b|\bx\d\b
    |\b\d{1,3}\ (?=pct|visits?\b|mos?\b|wks?\b|days?\b|business|MRI|hrs?\b|hours?\b)
    |(?<=\bturns\ )\d\d\b|(?<=\bworked\ )\d{1,3}\b|(?<=\bover\ )\d{1,3}\b|\bby\ the\ \d{1,2}th\b
    |(?<=\blast\ )4\b""", re.X)
MONTHLIKE = {"APRIL", "MAY", "JUNE", "AUGUST"}


def fold(s):
    """Upper case without accents, same length as the input."""
    return "".join((unicodedata.normalize("NFD", c)[0].upper() + c)[0] for c in s)


class Redactor:
    def __init__(self, tables, extra_names=(), extra_employers=(), extra_words=()):
        n = set()
        for t in ("participant", "dependent"):
            for r in tables[t]:
                n.update((r["last_name"], r["first_name"]))
        for r in tables["beneficiary"]:
            if r["relationship"] == "TRU":
                n.add(re.sub(r" (FAMILY|LIVING|REVOCABLE)?( ?TRUST).*$", "", r["full_name"]))
            elif r["relationship"] == "EST":
                n.update(re.sub(r"^ESTATE OF ", "", r["full_name"]).split(" ", 1))
            else:
                n.update(split_beneficiary(r["full_name"]))
        for r in tables["employer"]:
            if r["contact_name"]:
                n.update(r["contact_name"].split(" ", 1))
        for r in tables["app_user"]:
            if " " in r["full_name"]:
                n.update(r["full_name"].split(" ", 1))
        for r in tables["change_log"]:
            if r["column_name"] in ("last_name", "first_name"):
                n.update(v for v in (r["old_value"], r["new_value"]) if v)
        n.update(extra_names)
        self.names = {fold(x.strip()) for x in n if x and len(x.strip()) > 1}
        self.words = WORDS | {w.lower() for w in extra_words}
        cities = {r["city"] for t in ("participant", "employer", "provider") for r in tables[t]}
        self.city = re.compile(r"\[ADDRESS\],? (?:%s)\b(?:,? (?:%s)\b)?" % (
            "|".join(map(re.escape, sorted(cities | {"Phx"}, key=lambda x: (-len(x), x)))), STATES), re.I)
        for r in tables["call_note"]:
            for m in (m for p in CONTEXT for m in p.finditer(self.numbers(r["note_text"]))):
                for w in m[1].split():
                    if w.lower().strip(".,") not in self.words and len(w) > 2:
                        self.names.add(fold(w.strip(".,")))
        emp = {re.sub(r",? (LLC|INC|CO|CORP|LTD|LP)\.?$", "", r["employer_name"], flags=re.I)
               for r in tables["employer"]} | set(extra_employers)
        self.employer = self.alternation(emp, r"(?: (?:LLC|Inc|Co|Corp|Ltd)\b)?")
        self.provider = self.alternation({r["provider_name"] for r in tables["provider"]}, "")
        self.name = re.compile(r"(?<![\w@'])(?:%s)(?![\w@])" % "|".join(
            re.escape(x).replace(r"\ ", r"\s+") for x in sorted(self.names, key=lambda x: (-len(x), x))))

    @staticmethod
    def alternation(items, tail):
        pats = [r"\s+".join("(?:&|and)" if w == "&" else re.escape(w) for w in x.split())
                for x in sorted(items, key=lambda x: (-len(x), x))]
        return re.compile(r"(?<!\w)(?:%s)%s(?!\w)" % ("|".join(pats), tail), re.I)

    def numbers(self, s):
        s = RE_EMAIL.sub("[EMAIL]", s)
        s = RE_CLAIM.sub("[CLAIM NO]", s)
        s = RE_MEMBER.sub("[MEMBER NO]", s)
        s = RE_ADDR.sub("[ADDRESS]", s)
        s = self.city.sub("[ADDRESS]", s)
        s = RE_ACCT.sub(r"\1[ACCOUNT]", s)
        s = RE_LAST4.sub(r"\1[SSN]", s)
        s = RE_PHONE.sub("[PHONE]", s)
        s = RE_SSN.sub("[SSN]", s)
        return RE_DATE.sub("[DATE]", s)

    def people(self, s):
        f, hits = fold(s), []
        for m in self.name.finditer(f):
            a, b = m.span()
            if any(x.start() <= a < x.end() for x in TAG.finditer(s)):
                continue
            before, after, w = f[:a], f[b:], m[0]
            if w in MONTHLIKE and (re.match(r" (HOURS|HRS|REPORT|REMIT|CONTRIB|WORK|\d)", after)
                                   or re.search(r"\b(FOR|SINCE|IN|OF|THRU|UNTIL|LAST|NEXT) $", before)):
                strong = False
            elif w == "GRACE" and s[a:b] == "grace" and re.search(r"\b(WITHIN|IN|PAST|AFTER) $", before):
                strong = False
            elif w == "WILL" and re.match(r" [a-z]", s[b:]):
                strong = False
            else:
                strong = True
            if hits and re.fullmatch(r",? (?:[A-Z]\.? )?|-", s[hits[-1][1]:a]):
                hits[-1] = (hits[-1][0], b, hits[-1][2] or strong)
            else:
                hits.append((a, b, strong))
        for a, b, strong in reversed(hits):
            if strong:
                s = s[:a] + "[NAME]" + s[b:]
        return s

    def __call__(self, s):
        kept = []

        def hold(m):
            kept.append(m[0])
            return "\x01%s\x02" % chr(0xE000 + len(kept) - 1)
        s = self.provider.sub(hold, s)
        s = self.employer.sub("[EMPLOYER]", s)
        s = self.numbers(s)
        s = self.people(s)
        return re.sub("\x01(.)\x02", lambda m: kept[ord(m[1]) - 0xE000], s)

    def leftovers(self, s, initials):
        """Words and numbers still in a redacted note that nobody has cleared."""
        s = TAG.sub(" ", self.provider.sub(" ", s))
        m = re.search(r"(?<=[.?!] )([A-Z]{2,3})$", s)
        if m and m[1] in initials:
            s = s[:m.start()]
        s = NUMBERS.sub(" ", s)
        out = [w for w in re.findall(r"[^\W\d_][^\W_]*(?:['/-][^\W_]+)*", s)
               if w.lower() not in self.words or w[:5] == "Grace"]
        return out + [d for d in re.findall(r"\d[\d./-]*", s) if d not in self.words]


def staff_initials(tables):
    return {"".join(w[0] for w in r["full_name"].split()).upper()
            for r in tables["app_user"] if " " in r["full_name"]}


# ---------------------------------------------------------------- what must not come out

def source_secrets(tables):
    """Every real identifier in the extract, wherever it is held, for exclusion and for check 3."""
    s = {k: set() for k in ("SSN", "member number", "claim number", "phone", "email", "tax ID",
                            "account number")}
    for t in ("participant", "dependent", "beneficiary"):
        s["SSN"].update(digits(r["ssn"]) for r in tables[t] if r["ssn"])
    for r in tables["participant"]:
        s["member number"].add(r["member_no"])
        s["phone"].update(v for v in (r["home_phone"], r["mobile_phone"]) if v)
    for r in tables["employer"]:
        s["phone"].add(digits(r["contact_phone"]))
        s["tax ID"].add(digits(r["fein"]))
    s["tax ID"].update(digits(r["tin"]) for r in tables["provider"])
    s["claim number"].update(r["claim_no"] for r in tables["claim"])
    s["account number"].update(r["account_no"] for r in tables["pension_payee"] if r["account_no"])
    for t, c in (("participant", "email"), ("employer", "contact_email"), ("app_user", "email")):
        s["email"].update(r[c].lower() for r in tables[t] if r[c])
    kind = {"ssn": "SSN", "home_phone": "phone", "mobile_phone": "phone", "email": "email",
            "member_no": "member number"}
    for r in tables["change_log"]:
        k = kind.get(r["column_name"])
        for v in (r["old_value"], r["new_value"]):
            if k and v:
                s[k].add(v.lower() if k == "email" else v if k == "member number" else digits(v))
    for r in tables["call_note"]:
        n = r["note_text"]
        s["email"].update(x.lower() for x in RE_EMAIL.findall(n))
        s["claim number"].update(x.upper() for x in RE_CLAIM.findall(n))
        s["member number"].update("AC-" + digits(x) for x in RE_MEMBER.findall(n))
        s["account number"].update(digits(m[2]) for m in RE_ACCT.finditer(n) if len(digits(m[2])) > 4)
        n = RE_ACCT.sub(" ", n)
        s["phone"].update(digits(m[0])[-10:] for m in RE_PHONE.finditer(n))
        s["SSN"].update(digits(m[0]) for m in RE_SSN.finditer(RE_PHONE.sub(" ", n)))
    for v in s.values():
        v.discard("")
    return s


# ---------------------------------------------------------------- masking

# Invented. None may occur in the extract; mask() checks.
ROADS = ("MARZIPAN TEACUP LANTERNFISH THIMBLEWICK PERIWINKLE SASSAFRAS DRAGONFLY BUTTERSCOTCH "
         "GINGERSNAP MOONPENNY QUILLFEATHER SNAPDRAGON TUMBLEDOWN WHIRLIGIG HOBNAIL CINNABAR "
         "PEPPERCORN NUTMEG PINWHEEL BRAMBLEWOOD FIDDLEHEAD HARLEQUIN KETTLEDRUM LOLLYGAG "
         "MARIONETTE NINEPIN OVERSHOE PARASOL RIGMAROLE SKEDADDLE TADPOLE WINDLASS").split()


class Masker:
    def __init__(self, dump, reg, as_of, vault):
        self.t, self.reg, self.as_of, self.v = dump.tables, reg, as_of, vault
        self.problems = []
        sec = source_secrets(self.t)
        self.real_numbers = {digits(x) for k in sec if k != "email" for x in sec[k]}
        self.real_members = sec["member number"]
        self.real_phones = sec["phone"]
        used = set()
        for t, c in (("participant", "last_name"), ("participant", "first_name"),
                     ("dependent", "last_name"), ("dependent", "first_name")):
            used.update(r[c].upper() for r in self.t[t])
        for r in self.t["beneficiary"]:
            used.update(w.upper() for w in split_beneficiary(r["full_name"]))
        clash = used & set(reg.surnames + reg.first["M"] + reg.first["F"])
        if clash:
            warn("%d name(s) on the Names sheet now occur in production. They will not be given to "
                 "anyone new. Ask for the sheet to be revised: %s" % (len(clash), ", ".join(sorted(clash))))
        self.surnames = [x for x in reg.surnames if x not in clash]
        self.firsts = {k: [x for x in v if x not in clash] for k, v in reg.first.items()}
        self.firsts[""] = self.firsts["M"] + self.firsts["F"]
        street_text = " ".join((r["address1"] or "").upper() for t in ("participant", "employer")
                               for r in self.t[t])
        self.roads = [x for x in ROADS if x not in street_text]
        self.make_people()
        self.make_numbers()

    # -- people
    def make_people(self):
        v, vm = self.v, self.v.map
        self.people, self.index = build_people(self.t)
        claimed = set()
        for p in self.people:
            part = [r[1] for r in p.recs if r[0] == 0]
            names = sorted({(r[2], r[4], r[5], r[6]) for r in p.recs})
            alias = ([v.token("participant", x) for x in part]
                     + ([v.token("ssn", p.ssn)] if p.ssn else [])
                     + [v.token("name", *n) for n in names])
            key = next((vm["alias"][a] for a in alias
                        if a in vm["alias"] and vm["alias"][a] not in claimed), None)
            if key is None:
                key = next((a for a in alias if a not in claimed and a not in vm["person"]), None)
                if key is None:
                    key = v.token("record", *p.recs[0][:2])
            claimed.add(key)
            p.key, p.sub = key, vm["person"].setdefault(key, {})
            for a in alias:
                if a not in vm["alias"] or vm["alias"][a] not in claimed or a == alias[0]:
                    vm["alias"][a] = key
        self.give_names()
        self.give_ssns()
        self.give_dobs()

    def give_names(self):
        near = collections.defaultdict(set)            # participant_id -> surnames in use there
        seen = collections.defaultdict(set)            # participant_id -> first names in use there
        taken = {(s["last"], s["first"]) for s in self.v.map["person"].values() if "first" in s}
        groups = households(self.people)
        for g in groups:
            for p in g:
                if "last" in p.sub:
                    for pid in p.pids:
                        near[pid].add(p.sub["last"])
                        seen[pid].add(p.sub["first"])
        for g in groups:
            held = collections.Counter(p.sub["last"] for p in g if "last" in p.sub)
            if len(held) > 1:
                self.problems.append("Participant %s: the household now joins people who already hold "
                                     "different substitute surnames. They keep them." % g[0].pids[0])
            pids = {pid for p in g for pid in p.pids}
            if held:
                last = sorted(held, key=lambda x: (-held[x], x))[0]
            else:
                avoid = set().union(*(near[x] for x in pids))
                last = next(self.surnames[d % len(self.surnames)]
                            for i, d in enumerate(self.v.draws("surname", g[0].key))
                            if i > 5000 or self.surnames[d % len(self.surnames)] not in avoid)
            for pid in pids:
                near[pid].add(last)
            for p in g:
                if "last" in p.sub:
                    continue
                pool = self.firsts.get(p.sex) or self.firsts[""]
                avoid = set().union(*(seen[x] for x in p.pids))
                first = None
                for i, d in enumerate(self.v.draws("first", p.key)):
                    first = pool[d % len(pool)]
                    if (first not in avoid and (last, first) not in taken) or \
                       (i > 1000 and first not in avoid) or i > 5000:
                        break
                p.sub.update(last=last, first=first)
                taken.add((last, first))
                for pid in p.pids:
                    seen[pid].add(first)

    def give_ssns(self):
        taken = {s["ssn"] for s in self.v.map["person"].values() if "ssn" in s}
        for p in self.people:
            if not p.ssn:
                continue
            old = p.sub.get("ssn")
            if old and old not in self.real_numbers:
                continue
            for d in self.v.draws("ssn", p.key):
                x = "%03d%02d%04d" % (900 + d % 100, 1 + d // 1000 % 49, 1 + d // 10**6 % 9999)
                if x not in taken and x not in self.real_numbers and x[5:] != p.ssn[5:]:
                    break
            taken.add(x)
            p.sub["ssn"] = x

    def give_dobs(self):
        # A birth date is also kept on or before the first coverage or designation date,
        # so nobody is enrolled before birth. Those dates are released as they are.
        first_seen = {}
        for t, c, i, k in (("dependent", "cov_start", "dependent_id", 1),
                           ("beneficiary", "designation_date", "beneficiary_id", 2)):
            for r in self.t[t]:
                p = self.index.get((k, int(r[i])))
                if p:
                    first_seen[p.key] = min(first_seen.get(p.key, r[c]), r[c])
        for p in self.people:
            real = {r[6] for r in p.recs if r[6]}
            if len(real) > 1:
                self.problems.append("Participant %s: records with one SSN hold different birth dates."
                                     % p.pids[0])
            if not real:
                continue
            dob = date(p.dob)
            a = age(dob, self.as_of)
            if a < 0:
                raise Stop("Participant %s: a birth date is after the as-of date." % p.pids[0])
            if a >= 90:
                p.sub["dob"] = OLDEST.isoformat()
                continue
            held = date(p.sub.get("dob"))
            if held and held != dob and held <= self.as_of and age(held, self.as_of) == a:
                continue
            lo, hi = years_before(self.as_of, a + 1) + dt.timedelta(1), years_before(self.as_of, a)
            cap = date(first_seen.get(p.key))
            if cap and cap - lo >= dt.timedelta(14) and cap < hi:
                hi = cap
            for d in self.v.draws("dob", p.key, self.as_of):
                x = lo + dt.timedelta(d % ((hi - lo).days + 1))
                if x != dob and age(x, self.as_of) == a:
                    break
            p.sub["dob"] = x.isoformat()

    # -- numbers held between releases
    def hold(self, kind, token, make, bad):
        m = self.v.map[kind]
        if token in m and not bad(m[token]):
            return m[token]
        if token in m:
            self.problems.append("A held %s substitute is now a real number in the extract and was "
                                 "replaced." % kind)
        taken = self.taken.setdefault(kind, set(m.values()))
        for d in self.v.draws(kind, token):
            x = make(d)
            if x not in taken and not bad(x):
                break
        taken.add(x)
        m[token] = x
        return x

    def make_numbers(self):
        self.taken = {}
        v = self.v
        # Real member numbers run from AC-100000 up. Starting at 500000 keeps substitutes clear of
        # numbers the Fund Office will issue later.
        self.member = {r["participant_id"]: self.hold(
            "member", v.token("participant", r["participant_id"]),
            lambda d: "AC-%06d" % (500000 + d % 500000), lambda x: x in self.real_members)
            for r in self.t["participant"]}
        self.tax = {}
        for t, i in (("employer", "employer_id"), ("provider", "provider_id")):
            for r in self.t[t]:
                self.tax[t, r[i]] = self.hold(
                    "tax", v.token(t, r[i]), lambda d: "00-%07d" % (d % 10**7),
                    lambda x: digits(x) in self.real_numbers)
        self.account = {}
        for r in self.t["pension_payee"]:
            if r["account_no"]:
                n = len(r["account_no"])
                self.account[r["payee_id"]] = self.hold(
                    "account", v.token("account", r["routing_no"], r["account_no"]),
                    lambda d, n=n: str(d % 10**n).zfill(n),
                    lambda x, n=n: x in self.real_numbers or len(x) != n)

    # -- one value
    def phone(self, *what):
        for d in self.v.draws("phone", *what):
            x = "602555%04d" % (d % 10000)
            if x not in self.real_phones:
                return x

    def address(self, *what):
        d = next(self.v.draws("address", *what))
        return "%d %s %s %s" % (100 + d % 9900, "NSEW"[d // 10**5 % 4],
                                self.roads[d // 10**7 % len(self.roads)],
                                ("LN", "ST", "AVE", "DR", "WAY", "CT")[d // 10**10 % 6])

    def shift(self, pid, value):
        n = 1 + next(self.v.draws("shift", pid)) % 28
        return (date(value) - dt.timedelta(n)).isoformat()

    def value(self, t, c, code, r):
        x = r[c]
        if code == "KEEP":
            return x
        if x is None:
            return None
        pid = r.get("participant_id")
        rec = {"participant": (0, "participant_id"), "dependent": (1, "dependent_id"),
               "beneficiary": (2, "beneficiary_id")}.get(t)
        p = self.index.get((rec[0], int(r[rec[1]]))) if rec else None
        if code == "NAME":
            if t == "beneficiary":
                if r["relationship"] in ("EST", "TRU"):
                    return {"EST": "ESTATE", "TRU": "FAMILY TRUST"}[r["relationship"]]
                return "%s, %s" % (p.sub["last"], p.sub["first"])
            if t == "employer":
                tok = self.v.token("contact", r["employer_id"], x.upper())
                ds = self.v.draws("contact", tok)
                return self.v.map["contact"].setdefault(tok, "%s %s" % (
                    self.firsts[""][next(ds) % len(self.firsts[""])].capitalize(),
                    self.surnames[next(ds) % len(self.surnames)].capitalize()))
            return {"last_name": p.sub["last"], "first_name": p.sub["first"],
                    "middle_init": None}[c]
        if code == "NAMEKEY":
            return "%s,%s" % (p.sub["last"], p.sub["first"])
        if code == "SSN":
            if p is None:
                raise Stop("%s.%s: an SSN on a row that is not a person (%s)." % (t, c, r[rec[1]]))
            s = p.sub["ssn"]
            return "%s-%s-%s" % (s[:3], s[3:5], s[5:]) if "-" in x else s
        if code == "DOB":
            if p is None:
                raise Stop("%s.%s: a birth date on a row that is not a person." % (t, c))
            return p.sub["dob"]
        if code == "SHIFT":
            return self.shift(pid, x)
        if code == "ADDR":
            return None if c == "address2" else self.address(t, r[t + "_id"])
        if code == "CITY":
            return "ANYTOWN"
        if code == "ZIP3":
            return "00000" if x[:3] in self.reg.zip3 else x[:3] + "00"
        if code == "PHONE":
            s = self.phone(t, r[t + "_id"], c)
            return "%s-%s-%s" % (s[:3], s[3:6], s[6:]) if "-" in x else s
        if code == "EMAIL":
            return "%s%s@example.com" % ({"participant": "member", "employer": "employer",
                                          "app_user": "user"}[t], r[t + "_id"])
        if code == "MEMNO":
            return self.member[pid]
        if code == "CLMNO":
            return "T26-%07d" % int(r["claim_id"])
        if code == "TAXID":
            return self.tax[t, r[t + "_id"]]
        if code == "BANKR":
            return ROUTING
        if code == "BANKA":
            return self.account[r["payee_id"]]
        if code == "DXSEN":
            return "R69" if re.match(r"F1\d|B20|Z21", x, re.I) else x
        if code == "ORG":
            return "Contractor " + r["employer_id"]
        if code == "USER":
            return ("user" if c == "username" else "User ") + r["app_user_id"]
        if code == "PWD":
            return "!"
        if code == "PATH":
            m = re.match(r"/scans/(\d{4})/(\d{2})/", x)
            if not m:
                raise Stop("doc_id %s: file_path is not /scans/yyyy/mm/..." % r["doc_id"])
            last = re.sub(r"[^A-Z]", "", fold(self.index[0, int(pid)].sub["last"]))
            return "/scans/%s/%s/%s_%s_%s_%06d.pdf" % (m[1], m[2], last, self.member[pid],
                                                       r["doc_type"], int(r["doc_id"]))
        if code == "REDACT":
            return self.redactor(x)
        raise Stop("No rule for %s on %s.%s" % (code, t, c))

    def notes(self):
        v = self.v
        self.redactor = Redactor(self.t, v.lines("notes_names.txt"), v.lines("notes_employers.txt"),
                                 v.lines("notes_words.txt"))
        ini, left = staff_initials(self.t), collections.OrderedDict()
        for r in self.t["call_note"]:
            for w in self.redactor.leftovers(self.redactor(r["note_text"]), ini):
                left.setdefault(w, []).append(r["note_id"])
        review = os.path.join(v.dir, "notes_review.txt")
        if left:
            v.write(review, "".join("%s\tnote %s\n" % (w, ", ".join(i[:5])) for w, i in left.items()))
            raise Stop("%d word(s) or number(s) in call_note not recognized. See %s and the top of "
                       "this script." % (len(left), review))

    def rows(self):
        self.notes()
        for t, cols in self.reg.columns.items():
            if "EMPTY" in cols.values():
                yield t, []
            else:
                yield t, [{c: self.value(t, c, code, r) for c, code in cols.items()}
                          for r in self.t[t]]


def latest_date(tables):
    return max(r[c][:10] for t, c in (("claim", "received_date"), ("claim", "paid_date"),
                                      ("hours_contribution", "received_date"),
                                      ("call_note", "note_ts"), ("participant", "updated_at"))
               for r in tables[t] if r[c])


def mask(a):
    reg, dump = Register(a.register), Dump(a.source)
    check_columns(dump, reg)
    newest = date(latest_date(dump.tables))
    if newest > a.as_of:
        raise Stop("The extract holds activity dated %s, after the as-of date %s." % (newest, a.as_of))
    if (a.as_of - newest).days > 7:
        warn("The newest activity in the extract is %s. Is %s the right as-of date?" % (newest, a.as_of))
    if os.path.realpath(a.out) == os.path.realpath(a.source):
        raise Stop("--out would overwrite the extract.")
    vault = Vault(a.key_dir, a.init_key)
    try:
        m = Masker(dump, reg, a.as_of, vault)
        released = dict(m.rows())
        out = []
        for p in clean_ddl(dump.parts):
            if isinstance(p, str):
                out.append(p)
                continue
            t, cols = p
            out.append("COPY public.%s (%s) FROM stdin;" % (t, ", ".join(cols)))
            out.extend("\t".join(encode(r[c]) for c in cols) for r in released[t])
            out.append("\\.")
        head = out.index("-- PostgreSQL database dump")
        out[head] = ("-- PostgreSQL database dump\n-- Masked copy. Extract of %s. DP-07 revision %s."
                     % (a.as_of, reg.revision))
        while out[-1] == "":
            out.pop()
        tmp = a.out + ".partial"
        with open(tmp, "w", encoding="utf-8", newline="\n") as f:
            f.write("\n".join(out) + "\n")
        vault.save()
        os.replace(tmp, a.out)
    except BaseException:
        if vault.new and not os.path.exists(vault.cf):
            os.remove(os.path.join(a.key_dir, "dp07.key"))
        raise
    for p in m.problems:
        warn(p)
    print("Wrote %s\nSHA-256 %s" % (a.out, hashlib.sha256(open(a.out, "rb").read()).hexdigest()))
    print("Now run the check command against it.")


# ---------------------------------------------------------------- checking the finished file

def check(a):
    reg, src, rel = Register(a.register), Dump(a.source), Dump(a.release)
    S, R = src.tables, rel.tables
    print("Register revision  %s\nAs-of date         %s" % (reg.revision, a.as_of))
    print("Source             %s\n  SHA-256          %s" % (os.path.basename(a.source), src.sha))
    print("Release            %s\n  SHA-256          %s" % (os.path.basename(a.release), rel.sha))
    print("Script             mask_fundoffice.py %s" % VERSION)
    print("\nRow counts%18s %9s %9s" % ("source", "release", "diff"))
    order = ["local_union", "benefit_plan", "app_user", "employer", "participant", "dependent",
             "beneficiary", "pension_payee", "hours_contribution", "provider", "claim", "call_note",
             "document_index", "change_log"]
    bad_counts = 0
    for t in order + sorted(set(S) - set(order)):
        n, k = len(S[t]), len(R.get(t, []))
        bad_counts += k != (0 if "EMPTY" in reg.columns[t].values() else n)
        print("  %-19s %6d %9d %9d" % (t, n, k, k - n))
    print("\nControl totals")
    for t, c in (("hours_contribution", "hours"), ("hours_contribution", "amount"), ("claim", "billed"),
                 ("claim", "allowed"), ("claim", "paid"), ("pension_payee", "monthly_amount"),
                 ("beneficiary", "share_pct")):
        x, y = (sum((Decimal(r[c]) for r in d[t]), Decimal(0)) for d in (S, R))
        bad_counts += x != y
        print("  %-30s %15s %15s" % (t + "." + c, "{:,}".format(x), "{:,}".format(y)))
    for lab, d in (("source", S), ("release", R)):
        n = collections.Counter(r["elig_status"] for r in d["participant"])
        print("  ACT/RET/COB/TRM/DEC %-10s %s" % (lab, " / ".join(
            str(n[k]) for k in ("ACT", "RET", "COB", "TRM", "DEC"))))
        u = {digits(r["ssn"]) for t in ("participant", "dependent", "beneficiary")
             for r in d[t] if r["ssn"]}
        print("  Distinct SSNs       %-10s %d" % (lab, len(u)))

    people, index = build_people(S)
    ids = {"participant": (0, "participant_id"), "dependent": (1, "dependent_id"),
           "beneficiary": (2, "beneficiary_id")}
    got = {(k, int(r[i])): (r, t) for t, (k, i) in ids.items() for r in R[t]}

    def rname(r, t):
        return tuple(r["full_name"].split(", ")) if t == "beneficiary" else (r["last_name"], r["first_name"])
    e = collections.OrderedDict()

    e[2] = len(re.findall(r"(?m)^\s*(?:GRANT|REVOKE)\b|\bOWNER TO\b|; Owner: (?!-$)|^SET (?:ROLE|SESSION AUTH)",
                          rel.text))
    sec = source_secrets(S)
    found = collections.Counter()
    nums = {digits(x): k for k in sec if k not in ("email", "member number", "claim number")
            for x in sec[k]}
    for t, rows in R.items():
        for r in rows:
            for c, x in r.items():
                if not x:
                    continue
                runs = set(re.findall(r"\d{7,}", x))
                for pat in (RE_SSN, RE_PHONE, re.compile(r"\b\d\d-\d{7}\b")):
                    runs.update(digits(m[0]) for m in pat.finditer(x))
                for d in runs & nums.keys():
                    found[nums[d]] += 1
                for y in RE_MEMBER.findall(x) + RE_CLAIM.findall(x):
                    found["member or claim number"] += y in sec["member number"] or y in sec["claim number"]
                if "@" in x and x.lower() in sec["email"] or \
                        any(y.lower() in sec["email"] for y in RE_EMAIL.findall(x)):
                    found["email"] += 1
    e[3] = sum(found.values())

    block = re.compile(r"9\d\d-?(?:0[1-9]|[1-4]\d)-?(?!0000)\d{4}$")
    fwd, rev, e4 = {}, {}, 0
    for t, (k, i) in ids.items():
        for s in S[t]:
            r = got[k, int(s[i])][0]
            if (s["ssn"] is None) != (r["ssn"] is None):
                e4 += 1
            elif s["ssn"]:
                x, y = digits(s["ssn"]), digits(r["ssn"])
                e4 += not block.match(r["ssn"]) or ("-" in s["ssn"]) != ("-" in r["ssn"])
                e4 += fwd.setdefault(x, y) != y or rev.setdefault(y, x) != x
    e[4] = e4

    e5 = 0
    for p in people:
        rs = [got[x[:2]] for x in p.recs]
        e5 += (len({rname(*x) for x in rs}) > 1 or len({digits(x[0]["ssn"]) for x in rs if x[0]["ssn"]}) > 1
               or len({x[0]["dob"] for x in rs if x[0]["dob"]}) > 1)
    e[5] = e5
    fam = collections.defaultdict(set)
    for p in people:
        for x in p.recs:
            fam[x[2], p.last].add(rname(*got[x[:2]])[0])
    e[6] = sum(len(v) > 1 for v in fam.values())

    e7 = 0
    for t, (k, i) in ids.items():
        for s in S[t]:
            r = got[k, int(s[i])][0]
            if s["dob"] is None or r["dob"] is None:
                e7 += s["dob"] != r["dob"]
                continue
            x, y = date(s["dob"]), date(r["dob"])
            e7 += y != OLDEST if age(x, a.as_of) >= 90 else (x == y or age(x, a.as_of) != age(y, a.as_of))
    e[7] = e7

    off, e8 = collections.defaultdict(set), 0
    for t, i, cols in (("claim", "claim_id", ("service_date", "received_date", "paid_date")),
                       ("participant", "participant_id", ("date_of_death",))):
        rr = {r[i]: r for r in R[t]}
        for s in S[t]:
            for c in cols:
                x, y = s[c], rr[s[i]][c]
                if x is None or y is None:
                    e8 += x != y
                else:
                    off[s["participant_id"]].add((date(x) - date(y)).days)
    e[8] = e8 + sum(len(v) > 1 or not all(1 <= n <= 28 for n in v) for v in off.values())

    e9 = 0
    for t, i in (("participant", "participant_id"), ("employer", "employer_id")):
        rr = {r[i]: r for r in R[t]}
        for s in S[t]:
            z = s["zip"][:3]
            e9 += rr[s[i]]["zip"] != ("00000" if z in reg.zip3 else z + "00")
    e[9] = e9
    dx = {r["claim_id"]: r["dx_code"] for r in R["claim"]}
    e[10] = sum(dx[s["claim_id"]] != ("R69" if re.match(r"F1\d|B20|Z21", s["dx_code"], re.I)
                                      else s["dx_code"]) for s in S["claim"])
    red = Redactor(S, *(() if not a.key_dir else [Vault.lines(argparse.Namespace(dir=a.key_dir), f) for f in
                   ("notes_names.txt", "notes_employers.txt", "notes_words.txt")]))
    ini = staff_initials(S)
    changed = collections.Counter()
    e[11] = 0
    for r in R["call_note"]:
        x = r["note_text"]
        changed.update(TAG.findall(x))
        e[11] += red(x) != x or bool(red.leftovers(x, ini))
    part = {r["participant_id"]: r for r in R["participant"]}
    old = {r["doc_id"]: r["file_path"] for r in S["document_index"]}
    e[12] = sum(r["file_path"] != "%s%s_%s_%s_%06d.pdf" % (
        old[r["doc_id"]][:15], re.sub("[^A-Z]", "", part[r["participant_id"]]["last_name"]),
        part[r["participant_id"]]["member_no"], r["doc_type"], int(r["doc_id"])) for r in R["document_index"])
    e[13] = len(R["change_log"])

    # Columns with no line of their own on MDR-1.
    other = collections.Counter()
    for t, cols in reg.columns.items():
        if "EMPTY" in cols.values():
            continue
        pk = S[t] and next(iter(S[t][0]))
        rr = {r[pk]: r for r in R[t]}
        for s in S[t]:
            r = rr.get(s[pk])
            for c, code in cols.items():
                x, y = s[c], r and r[c]
                ok = (x == y if code == "KEEP" else
                      (y is None) == (x is None or c in ("address2", "middle_init")))
                if ok and y is not None:
                    ok = {"CITY": y == "ANYTOWN", "BANKR": y == ROUTING, "PWD": y == "!",
                          "PHONE": re.sub(r"\d", "9", x or "") == re.sub(r"\d", "9", y)
                          and digits(y).startswith("602555"),
                          "EMAIL": y.endswith("@example.com"),
                          "CLMNO": y == "T26-%07d" % int(s.get("claim_id") or 0),
                          "MEMNO": re.fullmatch(r"AC-\d{6}", y) is not None,
                          "TAXID": re.fullmatch(r"00-\d{7}", y) is not None,
                          "BANKA": len(x or "") == len(y) and y.isdigit(),
                          "ORG": y == "Contractor " + (s.get("employer_id") or ""),
                          "USER": y.lower().replace(" ", "") == "user" + (s.get("app_user_id") or ""),
                          "NAMEKEY": y == "%s,%s" % (r.get("last_name"), r.get("first_name")),
                          "ADDR": y != x}.get(code, True)
                if not ok:
                    other[t + "." + c] += 1
    for lab, vals in (("member_no", [r["member_no"] for r in R["participant"]]),
                      ("tax IDs", [r["fein"] for r in R["employer"]] + [r["tin"] for r in R["provider"]]),
                      ("account_no", [r["account_no"] for r in R["pension_payee"] if r["account_no"]])):
        if lab != "account_no" or len(vals) == len({r["account_no"] for r in S["pension_payee"] if r["account_no"]}):
            other["duplicate " + lab] += len(vals) - len(set(vals))
    listed = set(reg.surnames + reg.first["M"] + reg.first["F"])
    other["name not on the Names sheet"] = sum(
        w not in listed for k, (r, t) in got.items()
        if r.get("relationship") not in ("EST", "TRU") for w in rname(r, t))
    other = +other

    print("\nChecks%58s" % "exceptions")
    print("   1 Load into PostgreSQL 16                              run psql, step 4")
    for n, lab in ((2, "Owner or privilege statements"), (3, "Source identifiers present"),
                   (4, "SSN block, one for one, dashes"), (5, "One identity per person"),
                   (6, "Household surnames"), (7, "Ages; 90 and over"), (8, "SHIFT offsets"),
                   (9, "ZIP3"), (10, "Diagnosis codes"), (11, "Notes: anything left to redact"),
                   (12, "document_index paths"), (13, "change_log rows")):
        print("  %2d %-53s %6d" % (n, lab, e[n]))
    print("     %-53s %6d" % ("Every other column against its treatment", sum(other.values())))
    for k, n in list(found.items()) + list(other.items()):
        if n:
            print("        %s: %d" % (k, n))
    print("     %-53s %6d" % ("Row counts and control totals", bad_counts))
    print("\nTested: %s source identifiers, %d people, %d household surname groups, %d participants with a "
          "SHIFT date,\n%d notes (%s tags), %d claims now R69." % (
              "{:,}".format(sum(map(len, sec.values()))), len(people), len(fam), len(off),
              len(R["call_note"]), "{:,}".format(sum(changed.values())),
              sum(v == "R69" for v in dx.values())))
    return 1 if sum(e.values()) + sum(other.values()) + bad_counts else 0


def main():
    ap = argparse.ArgumentParser(description="Masked copy of fundoffice under DP-07. "
                                 "Run instructions are at the top of the script.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("mask", "check"):
        s = sub.add_parser(name)
        s.add_argument("--source", required=True, help="pg_dump file, plain format")
        s.add_argument("--register", required=True, help="DP-07 register, .xlsx")
        s.add_argument("--as-of", required=True, type=dt.date.fromisoformat, help="YYYY-MM-DD")
        s.add_argument("--key-dir", required=name == "mask", help="DP-07 key directory")
        if name == "mask":
            s.add_argument("--out", required=True, help="release file to write")
            s.add_argument("--init-key", action="store_true", help="first run only: create the key")
        else:
            s.add_argument("--release", required=True, help="finished release file")
    a = ap.parse_args()
    try:
        return (mask if a.cmd == "mask" else check)(a) or 0
    except (Stop, OSError, zipfile.BadZipFile) as x:
        print("STOPPED, nothing released. %s" % x, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
