#!/usr/bin/env python3
"""Build the order site database from an export of the old order system.

    python load.py <export folder> <database file>

Needs schema.sql beside this file and nothing outside the standard library.

It writes two files:
    <database file>               the database
    <database file>.report.csv    one row for every record that was changed,
                                  merged, set aside, left out or needs a look
The same rows are in the database, in load_issue.

A bad record never stops the load. It is dealt with by rule and reported, and
rows that a person has to look at have "yes" in the needs_check column.

The load stops, with exit code 1, only if a file or a column is missing, a file
is empty, or the finished database does not agree with the export. In that case
the database file that was there before is not touched. If there was one, a good
load moves it aside under a dated name and does not delete it.
"""

import csv
import io
import os
import re
import sqlite3
import sys
import unicodedata
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta, timezone
from decimal import Decimal, InvalidOperation
from difflib import SequenceMatcher
from pathlib import Path

COLUMNS = {
    "items.csv": "sku description category type active counted count_date rate",
    "kit_components.csv": "kit part qty from to",
    "stock_log.csv": "ref date sku what qty back note",
    "venues.csv": "venue_id venue street city st zip drive_min notes",
    "customers.csv": "cust_no company email phone web_pw terms tax_exempt_no mail_ok notes",
    "orders.csv": "order_no cust_no venue_id status created hold_until deliver pickup "
                  "bill_days subtotal discount delivery_fee tax total notes",
    "order_lines.csv": "line_id order_no sku qty rate line_total line_note",
}
MAY_BE_EMPTY = {"stock_log.csv"}

STATUS = {"Q": "quote", "H": "hold", "C": "confirmed",
          "O": "out", "R": "returned", "X": "cancelled"}
KIND = {"R": "item", "K": "kit", "S": "service"}
PACIFIC, MOUNTAIN, ARIZONA = "America/Los_Angeles", "America/Denver", "America/Phoenix"
STATE_TZ = {"NV": PACIFIC, "CA": PACIFIC, "OR": PACIFIC, "WA": PACIFIC, "AZ": ARIZONA,
            "UT": MOUNTAIN, "CO": MOUNTAIN, "NM": MOUNTAIN, "ID": MOUNTAIN,
            "WY": MOUNTAIN, "MT": MOUNTAIN}
OPEN = ("quote", "hold", "confirmed", "out")
UNKNOWN_TURN_HOURS = 48          # longest turn time in the stock rules
NO_CARD = "[card number removed]"


class LoadError(Exception):
    """The load cannot be trusted and must not produce a database."""


# ------------------------------------------------------------ reading the files

def read_export(folder):
    files = {}
    for name, columns in COLUMNS.items():
        path = folder / name
        if not path.is_file():
            raise LoadError(f"{name} is missing from {folder}")
        raw = path.read_bytes()
        if name == "customers.csv":              # cp1252, per the export notes
            text = raw.decode("cp1252", errors="replace")
        else:
            try:
                text = raw.decode("utf-8-sig")
            except UnicodeDecodeError:
                text = raw.decode("cp1252", errors="replace")
        reader = csv.DictReader(io.StringIO(text, newline=""))
        reader.fieldnames = [(h or "").strip() for h in reader.fieldnames or []]
        missing = set(columns.split()) - set(reader.fieldnames)
        if missing:
            raise LoadError(f"{name} has no column {', '.join(sorted(missing))}")
        rows = []
        for n, row in enumerate(reader, 1):
            row = {k: (row.get(k) or "") for k in columns.split()}
            if any(v.strip() for v in row.values()):
                row["_n"] = n
                rows.append(row)
        if not rows and name not in MAY_BE_EMPTY:
            raise LoadError(f"{name} has no rows")
        files[name] = rows
    return files


def whole(text):
    """'1,200' or '1200.0' -> 1200. None if it is not a whole number."""
    try:
        value = Decimal(text.strip().replace(",", ""))
        return int(value) if value == value.to_integral_value() else None
    except (InvalidOperation, ValueError, OverflowError):
        return None


def cents(text):
    """'$1,234.50' -> 123450. None if it is not money."""
    try:
        value = Decimal(text.strip().replace(",", "").replace("$", "")) * 100
        return int(value) if value == value.to_integral_value() else None
    except (InvalidOperation, ValueError, OverflowError):
        return None


def when(text):
    text = " ".join(text.split())
    for form in ("%m/%d/%Y %H:%M", "%m/%d/%Y %H:%M:%S", "%Y-%m-%d %H:%M", "%Y-%m-%d %H:%M:%S"):
        try:
            return datetime.strptime(text, form).replace(second=0)
        except ValueError:
            pass
    return None


def day(text):
    for form in ("%m/%d/%Y", "%Y-%m-%d", "%m/%d/%y"):
        try:
            return datetime.strptime(text.strip(), form).date()
        except ValueError:
            pass
    return None


# ------------------------------------------------------------------- card data

CARD = re.compile(
    r"(?<![\dA-Za-z])("
    r"\d{4}[ .\-]?\d{4}[ .\-]?\d{4}[ .\-]?\d{4}(?![\d])"        # 16 digits
    r"|3\d{3}[ .\-]?\d{6}[ .\-]?\d{5}(?!\d)"                    # 15, Amex
    r"|3\d{3}[ .\-]?\d{6}[ .\-]?\d{4}(?!\d)"                    # 14, Diners
    r"|\d{13,19}(?!\d))")
CARD_TAIL = re.compile(                         # expiry and code after the number
    r"[\s,;]*(?:exp(?:ires|iry|\.)?[\s:]*)?(?:\d{1,2}\s*[/\-]\s*\d{2,4})?"
    r"[\s,;]*(?:\(\s*\d{3,4}\s*\)"
    r"|(?:cvv2?|cvc2?|cid|csc|sec(?:urity)?\.?\s*code|code)?[\s:#]*\d{3,4}(?![\d/\-]))?", re.I)
CARD_CODE = re.compile(
    r"\b(?:cvv2?|cvc2?|cid|csc|sec(?:urity)?\.?\s*code)\b[\s:#]*\(?\d{3,4}\)?", re.I)
CARD_EXPIRY = re.compile(r"\bexp(?:ires|iry|\.)?[\s:]*\d{1,2}\s*[/\-]\s*\d{2,4}", re.I)
CARD_WORDS = re.compile(
    r"\b(card|cc|visa|amex|mastercard|mc|discover|cvv2?|cvc2?|cid|sec(?:urity)? code|exp)\b", re.I)
OTHER_NUMBER = re.compile(r"\b(po|p\.o\.|tracking|track|ups|fedex|invoice|acct|account)\b[^\d]*$", re.I)


def is_card(digits, text, start):
    """Right prefix for a card and a good check digit, or called a card in words.

    The tracking and purchase order numbers in the notes are also 16 digits. One
    of them even passes the check digit, so the prefix has to be right as well.
    """
    total = 0
    for i, ch in enumerate(reversed(digits)):
        n = int(ch) * (1 + i % 2)
        total += n - 9 if n > 9 else n
    n, good = len(digits), total % 10 == 0
    two, four = int(digits[:2]), int(digits[:4])
    brand = ((digits[0] == "4" and n in (13, 16, 19))
             or (n == 16 and (51 <= two <= 55 or 2221 <= four <= 2720))
             or (n == 15 and two in (34, 37))
             or (n == 14 and two in (30, 36, 38, 39))
             or (n >= 16 and (two in (60, 62, 64, 65) or two == 35)))
    if good and brand:
        return True
    return bool(CARD_WORDS.search(text)) and not OTHER_NUMBER.search(text[:start])


def strip_cards(text):
    """Take out card numbers with their expiry and security code. Keep the rest."""
    out, at, found = [], 0, 0
    for m in CARD.finditer(text):
        if m.start() < at or not is_card(re.sub(r"\D", "", m.group()), text, m.start()):
            continue
        tail = CARD_TAIL.match(text, m.end())
        out += [text[at:m.start()], NO_CARD]
        at = tail.end() if tail and tail.group().strip() else m.end()
        found += 1
    if not found:
        return text, 0
    text = "".join(out) + text[at:]
    text = CARD_EXPIRY.sub("", CARD_CODE.sub("", text))
    return re.sub(r"[ \t]{2,}", " ", text).strip(), found


# ----------------------------------------------------------------- names, codes

NAME_ENDINGS = {"llc", "inc", "co", "corp", "ltd", "company", "incorporated",
                "corporation", "limited", "lp", "llp", "pllc", "the"}


def name_key(company):
    """Same key for 'Nuñez Foundation', 'NUNEZ FOUNDATION ' and 'Nunez Foundation, Inc.'"""
    text = unicodedata.normalize("NFKD", company)
    text = "".join(c for c in text if not unicodedata.combining(c)).lower()
    text = re.sub(r"[.'’]", "", text.replace("&", " and "))
    words = re.sub(r"[^a-z0-9]+", " ", text).split()
    return " ".join(w for w in words if w not in NAME_ENDINGS) or " ".join(words)


def names_close(a, b):
    short, long = sorted((a, b), key=len)
    return long.startswith(short) or SequenceMatcher(None, a, b).ratio() >= 0.8


def unmangle(code, known):
    """Excel turns DEC-8 into 8-Dec and saves it that way. Turn it back."""
    code = code.strip().upper()
    if code in known:
        return code
    guesses = []
    m = re.fullmatch(r"(\d{1,2})-([A-Z]{3})(?:-\d{2,4})?", code)
    if m:
        guesses.append(f"{m[2]}-{int(m[1])}")
    m = re.fullmatch(r"([A-Z]{3})-0?(\d{1,2})", code)
    if m:
        guesses.append(f"{m[1]}-{int(m[2])}")
    d = day(code)
    if d:
        guesses.append(f"{d:%b}-{d.day}".upper())
    hits = [g for g in guesses if g in known]
    return hits[0] if hits else None


# ------------------------------------------------------------------ the loader

class Loader:
    def __init__(self, con, files):
        self.con, self.files = con, files
        self.issues = []
        self.counts = {}
        self.offsets = defaultdict(list)
        for tz, local_from, minutes in con.execute(
                "SELECT tz, local_from, offset_min FROM tz_offset ORDER BY tz, utc_from"):
            self.offsets[tz].append((local_from, minutes))

    def issue(self, action, reason, source, record, detail="", check=False):
        self.issues.append((int(check), action, reason, source, str(record), str(detail)))

    def vegas_to_utc(self, moment):
        text = moment.strftime("%Y-%m-%d %H:%M")
        minutes = [m for start, m in self.offsets[PACIFIC] if start <= text][-1]
        return (moment - timedelta(minutes=minutes)).strftime("%Y-%m-%d %H:%M:%S")

    def insert(self, table, **row):
        names = ", ".join(row)
        marks = ", ".join(":" + k for k in row)
        return self.con.execute(f"INSERT INTO {table} ({names}) VALUES ({marks})", row).lastrowid

    def clean_notes(self):
        """First of all, so that no card number gets any further than this."""
        for name, column, key in (("orders.csv", "notes", "order_no"),
                                  ("order_lines.csv", "line_note", "line_id"),
                                  ("customers.csv", "notes", "cust_no"),
                                  ("venues.csv", "notes", "venue_id"),
                                  ("stock_log.csv", "note", "ref")):
            for row in self.files[name]:
                row[column], found = strip_cards(row[column].strip())
                if found:
                    self.issue("changed", "card number taken out of the notes", name, row[key],
                               f"order {row['order_no']}" if name == "order_lines.csv" else "")

    # -- catalog and stock

    def placeholder(self, sku, source, record):
        self.insert("item", sku=sku, name=f"NOT IN items.csv: {sku}", category="Linens",
                    kind="item", active=0, rate_cents=0, counted_qty=0, count_date="2000-01-01")
        self.kinds[sku] = "item"
        self.issue("kept, look at", "item number is not in items.csv; added with none in stock",
                   source, record, sku, check=True)

    def items(self):
        self.kinds = {}
        known = {c for c, in self.con.execute("SELECT category FROM category")}
        for row in self.files["items.csv"]:
            sku, category = row["sku"].strip().upper(), row["category"].strip()
            kind = KIND.get(row["type"].strip().upper())
            rate = cents(row["rate"])
            if not sku or sku in self.kinds:
                self.issue("left out", "item number is blank or already used", "items.csv",
                           f"row {row['_n']}", sku, check=True)
                continue
            if kind is None:
                kind = "item"
                self.issue("changed", "item type not known; loaded as a rental piece",
                           "items.csv", sku, row["type"], check=True)
            if rate is None or rate < 0:
                rate = 0
                self.issue("changed", "item rate cannot be read; loaded as 0", "items.csv", sku,
                           row["rate"], check=True)
            if category not in known:
                known.add(category)
                self.insert("category", category=category, turn_hours=UNKNOWN_TURN_HOURS)
                self.issue("kept, look at", f"category has no turn time in the stock rules; "
                           f"using {UNKNOWN_TURN_HOURS} hours", "items.csv", sku, category, check=True)
            counted, counted_on = None, None
            if kind == "item":
                counted, counted_on = whole(row["counted"]), day(row["count_date"])
                if counted is None or counted < 0 or counted_on is None:
                    self.issue("changed", "count or count date cannot be read; loaded with none in stock",
                               "items.csv", sku, f"{row['counted']} on {row['count_date']}", check=True)
                    counted, counted_on = 0, counted_on or date.today()
            self.insert("item", sku=sku, name=row["description"].strip(), category=category,
                        kind=kind, active=int(row["active"].strip().upper() != "N"),
                        rate_cents=rate, counted_qty=counted,
                        count_date=counted_on and counted_on.isoformat())
            self.kinds[sku] = kind

    def sku(self, text, source, record):
        """The item number, put right if Excel changed it. None if not known."""
        sku = unmangle(text, self.kinds)
        if sku and sku != text.strip().upper():
            self.issue("changed", "item number that Excel had turned into a date", source, record,
                       f"{text.strip()} -> {sku}")
        return sku

    def kit_parts(self):
        periods = defaultdict(list)
        for row in self.files["kit_components.csv"]:
            where = f"row {row['_n']}"
            kit = self.sku(row["kit"], "kit_components.csv", where)
            part = self.sku(row["part"], "kit_components.csv", where)
            qty, start = whole(row["qty"]), day(row["from"])
            end = day(row["to"]) if row["to"].strip() else date(9999, 12, 31)
            if part is None and row["part"].strip():
                part = row["part"].strip().upper()      # none in stock, so the kit is not offered
                self.placeholder(part, "kit_components.csv", where)
            problem = ("kit is not in items.csv" if self.kinds.get(kit) != "kit" else
                       "part is blank, the kit itself or a service"
                       if part in (None, kit) or self.kinds[part] == "service" else
                       "quantity cannot be read" if not qty or qty < 0 else
                       "dates cannot be read" if not start or not end or end < start else
                       "overlaps another row for the same part"
                       if any(start <= e and s <= end for s, e in periods[kit, part]) else None)
            if problem:
                self.issue("set aside", f"kit part: {problem}", "kit_components.csv", where,
                           " ".join(row[k] for k in ("kit", "part", "qty", "from", "to")), check=True)
                continue
            periods[kit, part].append((start, end))
            self.insert("kit_component", kit_sku=kit, part_sku=part, qty=qty,
                        from_date=start.isoformat(), to_date=end.isoformat())

    def stock_log(self):
        seen, refs = set(), set()
        today = date.today()
        for row in self.files["stock_log.csv"]:
            where = row["ref"].strip() or f"row {row['_n']}"
            as_text = " ".join(row[k].strip() for k in ("date", "sku", "what", "qty", "back", "note"))
            same = (where, as_text)
            if same in seen:
                self.issue("left out", "stock log row repeated exactly", "stock_log.csv", where, as_text)
                continue
            seen.add(same)
            if where in refs:
                self.issue("kept, look at", "two different stock log rows with one reference",
                           "stock_log.csv", where, as_text, check=True)
            refs.add(where)
            sku = self.sku(row["sku"], "stock_log.csv", where)
            logged, qty = day(row["date"]), whole(row["qty"])
            kind = " ".join(row["what"].upper().replace("_", " ").split()).replace("WRITE OFF", "WRITE-OFF")
            back = day(row["back"]) if row["back"].strip() else None
            problem = ("item is not a rental piece we know" if self.kinds.get(sku) != "item" else
                       "kind of entry not known"
                       if kind not in ("RECEIVED", "WRITE-OFF", "SOLD", "REPAIR", "ON ORDER") else
                       "date cannot be read" if logged is None else
                       "quantity cannot be read" if not qty or qty < 0 else
                       "received on a day that has not come yet"
                       if kind == "RECEIVED" and logged > today else None)
            if problem:
                self.issue("set aside", f"stock log: {problem}", "stock_log.csv", where, as_text, check=True)
                continue
            if row["back"].strip() and (back is None or back < logged or kind != "REPAIR"):
                self.issue("changed", "back date cannot be right; loaded with no date back",
                           "stock_log.csv", where, as_text, check=kind == "REPAIR")
                back = None
            self.insert("stock_log", ref=where, log_date=logged.isoformat(), sku=sku, kind=kind,
                        qty=qty, back_date=back and back.isoformat(), note=row["note"].strip())

    # -- venues and customers

    def venues(self):
        self.venue_ids = set()
        for row in self.files["venues.csv"]:
            number, state = whole(row["venue_id"]), row["st"].strip().upper()
            if number is None or number in self.venue_ids:
                self.issue("left out", "venue number is blank or already used", "venues.csv",
                           f"row {row['_n']}", row["venue"], check=True)
                continue
            tz = STATE_TZ.get(state)
            if "wendover" in row["city"].lower():
                tz = MOUNTAIN
            if tz is None:
                tz = PACIFIC
                self.issue("changed", "time zone not known for the state; loaded as Las Vegas time",
                           "venues.csv", number, row["st"], check=True)
            drive = whole(row["drive_min"])
            if drive is None or drive < 0:
                drive = self.longest_drive()
                self.issue("changed", f"drive time cannot be read; using the longest, {drive} minutes",
                           "venues.csv", number, row["drive_min"], check=True)
            self.insert("venue", venue_id=number, name=row["venue"].strip(), street=row["street"].strip(),
                        city=row["city"].strip(), state=state, zip=row["zip"].strip(), tz=tz,
                        drive_min=drive, notes=row["notes"])
            self.venue_ids.add(number)

    def longest_drive(self):
        return max((whole(r["drive_min"]) or 0 for r in self.files["venues.csv"]), default=0)

    def customers(self):
        """One login per email. One account per company, under its lowest number."""
        people, seen = defaultdict(list), {}
        for row in self.files["customers.csv"]:
            number = whole(row["cust_no"])
            if number is None or number in seen:
                self.issue("set aside", "customer number is blank or already used", "customers.csv",
                           f"row {row['_n']}", row["company"].strip(), check=True)
                continue
            seen[number] = row
            row["no"], row["key"] = number, name_key(row["company"])
            row["address"] = row["email"].strip().lower()
            if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", row["address"]):
                self.issue("changed", "email cannot be used; account loaded without a login",
                           "customers.csv", number, row["email"], check=True)
                row["address"] = ""
            elif row["address"] != row["email"]:
                self.issue("changed", "email put in lower case or trimmed", "customers.csv", number,
                           row["address"])
            people[row["address"] or number].append(row)

        self.account_of = {}
        for who in sorted(people, key=lambda p: min(r["no"] for r in people[p])):
            rows = sorted(people[who], key=lambda r: r["no"])
            login = None
            if rows[0]["address"]:
                yes = {r["mail_ok"].strip().upper() == "Y" for r in rows}
                login = self.insert("login", email=who, mail_ok=int(yes == {True}))
                if len(yes) == 2:
                    self.issue("changed", "monthly email box differs between sign-ups; loaded as no",
                               "customers.csv", rows[0]["no"],
                               ", ".join(f"{r['no']}: {r['mail_ok'].strip()}" for r in rows))
            companies = defaultdict(list)
            for r in rows:
                companies[r["key"]].append(r)
            for same in companies.values():
                self.account(login, same)
            keys = list(companies)
            for i, a in enumerate(keys):
                for b in keys[i + 1:]:
                    if names_close(a, b):
                        one, two = companies[a][0], companies[b][0]
                        self.issue("kept, look at", "same email and a similar company name; kept as "
                                   "two accounts", "customers.csv", f"{one['no']} and {two['no']}",
                                   f"{one['company'].strip()} / {two['company'].strip()}", check=True)
            if len(companies) > 1:
                self.issue("changed", "one login now opens several companies", "customers.csv",
                           ", ".join(str(g[0]["no"]) for g in companies.values()),
                           "; ".join(g[0]["company"].strip() for g in companies.values()))
        top = max(seen)
        self.con.execute("UPDATE sqlite_sequence SET seq = max(seq, ?) WHERE name = 'account'", (top,))
        self.counts["password"] = self.con.execute("SELECT count(*) FROM login").fetchone()[0]

    def account(self, login, same):
        keep, number = same[0], same[0]["no"]
        for column, what in (("terms", "terms"), ("tax_exempt_no", "tax exemption numbers")):
            values = [r[column].strip() for r in same if r[column].strip()]
            if len(set(values)) > 1:
                self.issue("kept, look at", f"merged sign-ups have different {what}; kept the lowest "
                           "number's", "customers.csv", number, ", ".join(values), check=True)
        exempt = next((r["tax_exempt_no"].strip() for r in same if r["tax_exempt_no"].strip()), None)
        if exempt and any(not r["tax_exempt_no"].strip() for r in same):
            self.issue("kept, look at", "tax exemption was on one sign-up and not the other; the account "
                       "has it now", "customers.csv", number,
                       ", ".join(f"{r['no']}: {r['tax_exempt_no'].strip() or 'none'}" for r in same), check=True)
        notes = list(dict.fromkeys(r["notes"] for r in same if r["notes"]))
        self.insert("account", cust_no=number, login_id=login, company=keep["company"].strip(),
                    phone=keep["phone"].strip(), terms=keep["terms"].strip(), tax_exempt_no=exempt,
                    notes=" / ".join(notes))
        for r in same:
            self.account_of[r["no"]] = number
            self.insert("old_customer", cust_no=r["no"], account_no=number, company=r["company"].strip(),
                        email=r["email"].strip(), phone=r["phone"].strip(), terms=r["terms"].strip(),
                        tax_exempt_no=r["tax_exempt_no"].strip(), mail_ok=r["mail_ok"].strip(),
                        notes=r["notes"])
            if r is not keep:
                self.issue("merged", "same company signed up twice", "customers.csv", r["no"],
                           f"now part of {number} {keep['company'].strip()}")

    # -- orders

    def read_versions(self):
        """Group orders.csv by the number the customer has. The highest letter is the job."""
        jobs, taken = defaultdict(dict), set()
        for row in self.files["orders.csv"]:
            text = re.sub(r"\s+", "", row["order_no"]).upper()
            m = re.fullmatch(r"(\d+)(?:-?([A-Z]+))?", text)
            row["old_no"], row["fate"] = text, ""
            if not m:
                row["old_no"] = text or f"row {row['_n']}"
                row["base"], row["letter"], row["fate"] = None, "", "set aside: order number cannot be read"
            else:
                row["base"], row["letter"] = int(m[1]), m[2] or ""
            if row["old_no"] in taken:
                twin = jobs[row["base"]].get(row["letter"]) if m else None
                same = twin and all(twin[k] == row[k] for k in COLUMNS["orders.csv"].split())
                row["old_no"] += f" (row {row['_n']})"
                row["fate"] = "left out: repeated exactly" if same else "set aside: number used twice"
                self.issue("left out" if same else "set aside",
                           "order row repeated exactly" if same else "two different orders with one number",
                           "orders.csv", row["old_no"], check=not same)
            elif m:
                jobs[row["base"]][row["letter"]] = row
            else:
                self.issue("set aside", "order number cannot be read", "orders.csv", row["old_no"],
                           row["order_no"], check=True)
            taken.add(row["old_no"])
        return jobs

    def read_lines(self, jobs):
        """Lines by order version. Drops the rows repeated where export pages overlap."""
        by_order, seen = defaultdict(list), {}
        numbers = {r["old_no"] for versions in jobs.values() for r in versions.values()}
        for row in self.files["order_lines.csv"]:
            row["old_no"] = re.sub(r"\s+", "", row["order_no"]).upper()
            row["no"], row["fate"] = whole(row["line_id"]), ""
            content = tuple(row[k] for k in COLUMNS["order_lines.csv"].split())
            if row["no"] is None:
                row["fate"] = "set aside: line number cannot be read"
            elif seen.get(row["no"]) == content:
                row["fate"] = "left out: repeated exactly"
            elif row["no"] in seen:
                row["fate"] = "set aside: line number used twice"
            elif row["old_no"] not in numbers:
                row["fate"] = "set aside: order was deleted"
            if row["no"] is not None:
                seen.setdefault(row["no"], content)
            if row["fate"]:
                action, reason = row["fate"].split(": ")
                if reason == "order was deleted":
                    base = re.match(r"\d+", row["old_no"])
                    reason = ("of a deleted version; the job is now the version before it"
                              if base and int(base[0]) in jobs else "of an order that was deleted outright")
                self.issue(action, "line " + reason.removeprefix("line "), "order_lines.csv", row["line_id"],
                           f"order {row['old_no']}, {row['qty']} x {row['sku']}", check=action == "set aside")
            else:
                by_order[row["old_no"]].append(row)
        return by_order

    def orders(self):
        jobs = self.read_versions()
        lines = self.read_lines(jobs)
        for base in sorted(jobs):
            order = sorted(jobs[base].values(), key=lambda r: (len(r["letter"]), r["letter"]))
            for old in order[:-1]:
                old["fate"] = "history: replaced by " + order[-1]["old_no"]
                for line in lines[old["old_no"]]:
                    line["fate"] = "history: replaced by " + order[-1]["old_no"]
            self.job(base, order, lines[order[-1]["old_no"]])

        # A deleted order's number is still on somebody's paperwork. Never reuse it.
        used = [int(m[0]) for r in self.files["orders.csv"] + self.files["order_lines.csv"]
                if (m := re.match(r"\d+", r["old_no"]))]
        ids = [r["no"] for r in self.files["order_lines.csv"] if r["no"] is not None]
        for table, top in (("orders", max(used)), ("order_line", max(ids))):
            self.con.execute("UPDATE sqlite_sequence SET seq = max(seq, ?) WHERE name = ?", (top, table))

        for r in self.files["orders.csv"]:
            self.insert("old_order", old_order_no=r["old_no"], order_no=r["base"], version=r["letter"],
                        fate=r["fate"], **{k: r[k] for k in COLUMNS["orders.csv"].split()[1:]})
        for r in self.files["order_lines.csv"]:
            self.insert("old_order_line", old_row=r["_n"], line_id=r["line_id"], old_order_no=r["old_no"],
                        fate=r["fate"], **{k: r[k] for k in ("sku", "qty", "rate", "line_total", "line_note")})

    def job(self, base, versions, lines):
        row, number = versions[-1], versions[-1]["old_no"]
        said = lambda action, reason, detail="", check=True: self.issue(
            action, reason, "orders.csv", number, detail, check)

        status, deliver, pickup = STATUS.get(row["status"].strip().upper()), when(row["deliver"]), when(row["pickup"])
        if status is None or deliver is None:
            what = "status" if status is None else "delivery date"
            row["fate"] = f"set aside: {what} cannot be read"
            for line in lines:
                line["fate"] = row["fate"]
            said("set aside", f"{what} cannot be read; NOT holding stock and not in the totals",
                 f"status {row['status']!r}, deliver {row['deliver']!r}, total {row['total']}")
            return

        # bill_days comes from the calendar and the typed dates do not, so it
        # shows which year was meant when the pickup is before the delivery.
        days = whole(row["bill_days"])
        if pickup is None or pickup <= deliver:
            meant = None
            if days and days > 0:
                clock = pickup.time() if pickup else datetime(1, 1, 1, 23, 59).time()
                meant = datetime.combine(deliver.date() + timedelta(days=days - 1), clock)
            sure = bool(meant and meant > deliver and pickup
                        and (meant.month, meant.day) == (pickup.month, pickup.day))
            if not meant or meant <= deliver:
                meant = deliver.replace(hour=23, minute=59) + timedelta(days=0 if deliver.hour < 23 else 1)
            said("changed", "pickup was before delivery; put right from the billed days" if sure else
                 "pickup cannot be read or was before delivery; set from the billed days",
                 f"{STATUS[row['status'].strip().upper()]}: delivery {row['deliver']}, pickup {row['pickup']} "
                 f"-> {meant:%m/%d/%Y %H:%M} ({row['bill_days']} days billed)", check=not sure or status in OPEN)
            pickup = meant
        elif days != (pickup.date() - deliver.date()).days + 1:
            said("kept, look at", "dates do not agree with the billed days; kept as typed",
                 f"{status}: {row['deliver']} to {row['pickup']}, {row['bill_days']} days billed",
                 check=status in OPEN)

        created = [c for c in (when(v["created"]) for v in versions) if c]
        if not created:
            created = [deliver]
            said("changed", "entry date cannot be read; using the delivery date", row["created"])
        if versions[0]["letter"]:
            said("kept, look at", "first version of the order is not in the export; kits are as packed on the "
                 "day of the earliest version we have", versions[0]["old_no"], check=status in OPEN)

        until = None
        if status == "hold":
            until = when(row["hold_until"])
            if until is None:
                until = deliver
                said("changed", "hold has no time it ends; it holds until the delivery", row["hold_until"])

        customer = self.account_of.get(whole(row["cust_no"]))
        if customer is None:
            customer = whole(row["cust_no"])
            if customer is None or customer <= 0:
                customer = 1
            said("kept, look at", "customer is not in customers.csv; account added with no login", row["cust_no"])
            if customer not in self.account_of.values():
                self.insert("account", cust_no=customer, company=f"NOT IN customers.csv: {row['cust_no']}", terms="PREPAY")
            self.account_of[customer] = customer
        venue = whole(row["venue_id"])
        if venue not in self.venue_ids:
            venue = venue if venue is not None else 0
            said("kept, look at", "venue is not in venues.csv; added with the longest drive and Las Vegas time",
                 row["venue_id"])
            if venue not in self.venue_ids:
                self.insert("venue", venue_id=venue, name=f"NOT IN venues.csv: {row['venue_id']}", tz=PACIFIC,
                            drive_min=self.longest_drive())
                self.venue_ids.add(venue)

        money = {k: cents(row[k]) for k in ("subtotal", "discount", "delivery_fee", "tax", "total")}
        unread = [k for k, v in money.items() if v is None]
        if unread:
            said("changed", "amount cannot be read", ", ".join(f"{k} {row[k]!r}" for k in unread))
        extra = (money["delivery_fee"] or 0) + (money["tax"] or 0) - (money["discount"] or 0)

        good, total = [], 0
        for line in lines:
            sku, qty = self.sku(line["sku"], "order_lines.csv", line["line_id"]), whole(line["qty"])
            rate, amount = cents(line["rate"]), cents(line["line_total"])
            if None in (qty, rate, amount) or min(qty, rate, amount) < 0:
                line["fate"] = "set aside: quantity or money cannot be read"
                self.issue("set aside", "line quantity or money cannot be read; NOT holding stock",
                           "order_lines.csv", line["line_id"],
                           f"order {number} ({status}), {line['qty']} x {line['sku']} at {line['rate']}", check=True)
                continue
            if sku is None:
                sku = line["sku"].strip().upper() or "BLANK"
                if sku not in self.kinds:
                    self.placeholder(sku, "order_lines.csv", line["line_id"])
            good.append(dict(line_id=line["no"], order_no=base, sku=sku, qty=qty, rate_cents=rate,
                             priced_qty=qty, priced_total_cents=amount, note=line["line_note"]))
            total += qty and amount or qty * rate
            if qty == 0:
                self.issue("kept, look at", "line taken off the order, kept with quantity 0", "order_lines.csv",
                           line["line_id"], f"order {number}, {sku}", check=amount != 0)
            line["fate"] = "live"
        if money["subtotal"] is not None and money["subtotal"] != total:
            said("kept, look at", "lines do not add up to the subtotal; a line may be missing from the export",
                 f"{status}: lines {total / 100:.2f}, subtotal {row['subtotal']}")
        adjust = 0 if money["total"] is None else money["total"] - total - extra
        if adjust:
            said("kept, look at", "total is not lines less discount plus delivery and tax; kept the billed total",
                 f"{status}: billed {row['total']}, worked out {(total + extra) / 100:.2f}")

        self.insert("orders", order_no=base, cust_no=customer, venue_id=venue, status=status,
                    hold_until_utc=until and self.vegas_to_utc(until),
                    deliver_local=deliver.strftime("%Y-%m-%d %H:%M"),
                    pickup_local=pickup.strftime("%Y-%m-%d %H:%M"),
                    created_utc=self.vegas_to_utc(min(created)), discount_cents=money["discount"] or 0,
                    delivery_cents=money["delivery_fee"] or 0, tax_cents=money["tax"] or 0,
                    adjust_cents=adjust, notes=row["notes"], old_version=row["letter"])
        for line in good:
            self.insert("order_line", **line)
        row["fate"] = "live"

    def shelf(self):
        self.con.execute("INSERT INTO off_shelf (line_id, sku, order_no, each_qty, qty, off_utc, ready_utc) "
                         "SELECT line_id, sku, order_no, each_qty, qty, off_utc, ready_utc FROM line_need")
        self.con.execute("INSERT INTO off_shelf (log_id, sku, each_qty, qty, off_utc, ready_utc) "
                         "SELECT log_id, sku, 1, qty, off_utc, ready_utc FROM repair_need")
        for line_id, number, sku, status in self.con.execute(
                "SELECT l.line_id, l.order_no, l.sku, o.status FROM order_line l "
                "JOIN item i ON i.sku = l.sku AND i.kind <> 'service' JOIN orders o ON o.order_no = l.order_no "
                "WHERE NOT EXISTS (SELECT 1 FROM off_shelf s WHERE s.line_id = l.line_id)").fetchall():
            self.issue("kept, look at", "kit has no parts listed for the day the job was entered; NOT holding stock",
                       "order_lines.csv", line_id, f"order {number} ({status}), {sku}", check=True)

    def save_issues(self):
        self.issues.sort(key=lambda i: (-i[0], i[1], i[2]))
        self.con.executemany("INSERT INTO load_issue (needs_check, action, reason, source_file, record, detail) "
                             "VALUES (?, ?, ?, ?, ?, ?)", self.issues)

    # -- is it right?

    def check(self):
        one = lambda sql: self.con.execute(sql).fetchone()[0]
        orders, lines = self.files["orders.csv"], self.files["order_lines.csv"]
        fates = Counter(r["fate"].split(":")[0] for r in orders)
        line_fates = Counter(r["fate"].split(":")[0] for r in lines)
        tests = {
            "every order row is accounted for":
                "" not in fates and one("SELECT count(*) FROM old_order") == len(orders)
                and one("SELECT count(*) FROM orders") == fates["live"],
            "every line row is accounted for":
                "" not in line_fates and one("SELECT count(*) FROM old_order_line") == len(lines)
                and one("SELECT count(*) FROM order_line") == line_fates["live"],
            "every customer number leads to an account":
                one("SELECT count(*) FROM old_customer") == len({whole(r["cust_no"]) for r in
                    self.files["customers.csv"]} - {None})
                and not one("SELECT count(*) FROM old_customer WHERE account_no NOT IN (SELECT cust_no FROM account)"),
            "shelf times agree with the orders": not one("SELECT count(*) FROM shelf_check"),
            "references are whole": not self.con.execute("PRAGMA foreign_key_check").fetchall(),
            "the file is sound": one("PRAGMA integrity_check") == "ok",
        }
        billed = sum(cents(r["total"]) or 0 for r in orders if r["fate"] == "live" and cents(r["total"]) is not None)
        ours = one("SELECT coalesce(sum(t.total_cents), 0) FROM order_total t JOIN old_order o "
                   "ON o.order_no = t.order_no AND o.fate = 'live' WHERE o.total GLOB '*[0-9]*'")
        tests["order totals agree with the export to the cent"] = billed == ours
        failed = [name for name, ok in tests.items() if not ok]
        if failed:
            raise LoadError("the database does not agree with the export: " + "; ".join(failed))
        self.counts.update(orders=fates, lines=line_fates)


def build(files, target):
    """Make the whole database in a new file beside the old one, then swap."""
    schema = Path(__file__).resolve().with_name("schema.sql").read_text(encoding="utf-8")
    work = target.with_name(target.name + ".building")
    work.unlink(missing_ok=True)
    con = sqlite3.connect(work, isolation_level=None)
    try:
        con.executescript(schema)
        # What is already promised has to go in even where it is oversold, so
        # the triggers come off for the load and go straight back on.
        triggers = con.execute("SELECT name, sql FROM sqlite_master WHERE type = 'trigger'").fetchall()
        con.execute("BEGIN")
        for name, _ in triggers:
            con.execute(f"DROP TRIGGER {name}")
        loader = Loader(con, files)
        for step in (loader.clean_notes, loader.items, loader.kit_parts, loader.stock_log, loader.venues,
                     loader.customers, loader.orders, loader.shelf, loader.save_issues):
            step()
        for _, sql in triggers:
            con.execute(sql)
        loader.check()
        con.execute("COMMIT")
        if con.execute("SELECT count(*) FROM sqlite_master WHERE type = 'trigger'").fetchone()[0] != len(triggers):
            raise LoadError("the stock checks did not go back on")
        con.execute("ANALYZE")
        con.execute("VACUUM")
        summary = describe(con, loader, files)
    except BaseException:
        con.close()
        work.unlink(missing_ok=True)
        raise
    con.close()

    write_report(loader.issues, target.with_name(target.name + ".report.csv"))
    if target.exists():
        stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
        for end in ("", "-wal", "-shm"):            # a live WAL belongs to the old file
            old = target.with_name(target.name + end)
            if old.exists():
                os.replace(old, target.with_name(f"{target.name}.before-{stamp}{end}"))
        summary.append(f"The database that was there is now {target.name}.before-{stamp}")
    os.replace(work, target)
    return summary


def describe(con, loader, files):
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
    out = ["Rows read: " + ", ".join(f"{n} {len(r)}" for n, r in files.items()),
           "Orders:    " + ", ".join(f"{n} {k}" for k, n in loader.counts["orders"].items()),
           "Lines:     " + ", ".join(f"{n} {k}" for k, n in loader.counts["lines"].items()),
           f"Logins:    {loader.counts['password']}, all waiting for a new password", ""]
    for check, title in ((1, "A PERSON HAS TO LOOK AT THESE"), (0, "Done by rule")):
        out.append(title)
        groups = Counter((i[1], i[2]) for i in loader.issues if i[0] == check)
        out += [f"  {n:5}  {action}: {reason}" for (action, reason), n in groups.items()] or ["      0"]
        out.append("")
    out.append(f"Open orders by delivery month at {now} UTC, to compare with report 14")
    for month, n, total in con.execute(
            "SELECT substr(o.deliver_local, 1, 7) AS month, count(*), sum(t.total_cents) FROM orders o "
            "JOIN order_total t ON t.order_no = o.order_no WHERE o.status IN ('out', 'confirmed') "
            "OR (o.status = 'hold' AND o.hold_until_utc > ?) GROUP BY month ORDER BY month", (now,)):
        out.append(f"  {month}  {n:5}  {total / 100:14,.2f}")
    return out


def write_report(issues, path):
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        out = csv.writer(f)
        out.writerow(["needs_check", "action", "reason", "file", "record", "detail"])
        for check, *rest in issues:
            out.writerow(["yes" if check else "", *rest])


def main(argv):
    if len(argv) != 3:
        print("usage: python load.py <export folder> <database file>", file=sys.stderr)
        return 2
    folder, target = Path(argv[1]), Path(argv[2]).resolve()
    try:
        summary = build(read_export(folder), target)
    except (LoadError, OSError, sqlite3.Error, csv.Error) as error:
        print(f"NOT LOADED. {error}", file=sys.stderr)
        print(f"{target} was not touched.", file=sys.stderr)
        return 1
    print("\n".join(summary))
    print(f"\nLoaded {target}\nEvery record: {target}.report.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
