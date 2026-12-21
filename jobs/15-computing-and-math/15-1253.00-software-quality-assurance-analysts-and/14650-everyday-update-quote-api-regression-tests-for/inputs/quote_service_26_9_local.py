#!/usr/bin/env python3
"""
Rate Quote & Pickup service - LOCAL BUILD 26.9.0 (b412)

Runs the 26.9 service on one machine with no database, for scripts that need
something to talk to when the QA environment is busy or out of reach. Same
rating code, same QA tariff extract (500-L) and same pinned fuel index as QA.
Everything is in memory: quotes and pickups are gone when it stops.

    python quote_service_26_9_local.py              (http://127.0.0.1:8099)
    python quote_service_26_9_local.py --port 8100

Standard library only, Python 3.9 or later. Ctrl-C to stop.
Elijah Santos, Pricing Platform
"""
import argparse
import datetime
import json
import re
import secrets
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from itertools import count
from urllib.parse import parse_qs

VERSION = "26.9.0-b412-local"

# ---- QA configuration -------------------------------------------------------
ACCOUNT = "0047115"
API_KEY = "qa-key-0047115"                       # /v2/pickups only
CLIENT_ID, CLIENT_SECRET = "qa-regression", "local-only-26-9"
TOKEN_SECONDS = 900

# ---- Tariff FIMF 500-L, QA extract ------------------------------------------
BREAKS = [("L5C", 0), ("M5C", 500), ("M1M", 1000), ("M2M", 2000), ("M5M", 5000)]
MAX_WEIGHT = 10000                               # this weight and up: volume desk
LANES = {                                        # (origin zip3, dest zip3): lane, transit days
    ("436", "432"): ("TOL-COL", 1),
    ("436", "606"): ("TOL-CHI", 1),
    ("436", "152"): ("TOL-PIT", 2),
    ("436", "631"): ("TOL-STL", 2),
}
RATES = {                                        # $/cwt, columns in BREAKS order
    "TOL-COL": {
        "50":   ("73.51", "59.69", "46.61", "38.01", "29.55"),
        "55":   ("78.46", "63.71", "49.74", "40.56", "31.54"),
        "60":   ("83.41", "67.73", "52.88", "43.12", "33.53"),
        "65":   ("88.36", "71.75", "56.02", "45.68", "35.52"),
        "70":   ("94.01", "76.34", "59.60", "48.60", "37.79"),
        "85":   ("111.68", "90.69", "70.81", "57.74", "44.90"),
        "92.5": ("126.53", "102.74", "80.22", "65.41", "50.86"),
        "100":  ("141.37", "114.79", "89.63", "73.09", "56.83"),
        "125":  ("175.30", "142.34", "111.14", "90.63", "70.47"),
        "175":  ("245.28", "199.16", "155.51", "126.81", "98.60"),
        "250":  ("347.77", "282.39", "220.49", "179.80", "139.80"),
        "300":  ("417.04", "338.64", "264.40", "215.61", "167.65"),
        "400":  ("555.58", "451.13", "352.24", "287.24", "223.34"),
    },
    "TOL-CHI": {
        "50":   ("87.84", "70.80", "55.25", "45.85", "36.10"),
        "55":   ("93.75", "75.56", "58.97", "48.94", "38.53"),
        "60":   ("99.66", "80.33", "62.69", "52.02", "40.96"),
        "65":   ("105.58", "85.09", "66.41", "55.11", "43.39"),
        "70":   ("112.33", "90.54", "70.66", "58.64", "46.17"),
        "85":   ("133.45", "107.56", "83.94", "69.66", "54.85"),
        "92.5": ("151.18", "121.85", "95.09", "78.92", "62.14"),
        "100":  ("168.92", "136.15", "106.25", "88.18", "69.43"),
        "125":  ("209.46", "168.83", "131.75", "109.34", "86.09"),
        "175":  ("293.08", "236.22", "184.34", "152.99", "120.45"),
        "250":  ("415.54", "334.93", "261.38", "216.91", "170.79"),
        "300":  ("498.31", "401.64", "313.44", "260.12", "204.81"),
        "400":  ("663.86", "535.07", "417.57", "346.53", "272.84"),
    },
    "TOL-PIT": {
        "50":   ("90.72", "73.39", "57.79", "47.08", "36.92"),
        "55":   ("96.83", "78.33", "61.68", "50.25", "39.41"),
        "60":   ("102.93", "83.27", "65.57", "53.42", "41.89"),
        "65":   ("109.04", "88.21", "69.46", "56.59", "44.38"),
        "70":   ("116.02", "93.86", "73.90", "60.21", "47.22"),
        "85":   ("137.82", "111.50", "87.79", "71.53", "56.09"),
        "92.5": ("156.14", "126.32", "99.46", "81.04", "63.55"),
        "100":  ("174.46", "141.14", "111.13", "90.54", "71.01"),
        "125":  ("216.33", "175.01", "137.80", "112.28", "88.05"),
        "175":  ("302.69", "244.87", "192.81", "157.10", "123.19"),
        "250":  ("429.17", "347.20", "273.38", "222.74", "174.67"),
        "300":  ("514.66", "416.36", "327.84", "267.11", "209.47"),
        "400":  ("685.63", "554.67", "436.74", "355.84", "279.05"),
    },
    "TOL-STL": {
        "50":   ("105.65", "84.84", "67.83", "55.57", "43.95"),
        "55":   ("112.76", "90.55", "72.40", "59.31", "46.91"),
        "60":   ("119.88", "96.26", "76.96", "63.05", "49.87"),
        "65":   ("126.99", "101.97", "81.53", "66.80", "52.83"),
        "70":   ("135.11", "108.50", "86.74", "71.07", "56.21"),
        "85":   ("160.51", "128.89", "103.05", "84.43", "66.77"),
        "92.5": ("181.85", "146.02", "116.75", "95.65", "75.65"),
        "100":  ("203.18", "163.15", "130.44", "106.87", "84.52"),
        "125":  ("251.94", "202.31", "161.75", "132.52", "104.81"),
        "175":  ("352.52", "283.07", "226.32", "185.42", "146.65"),
        "250":  ("499.82", "401.36", "320.89", "262.91", "207.93"),
        "300":  ("599.38", "481.30", "384.80", "315.27", "249.34"),
        "400":  ("798.50", "641.19", "512.64", "420.01", "332.17"),
    },
}
DENSITY_SCALE = [                                # lb per cu ft, at least -> class
    (50, "50"), (35, "55"), (30, "60"), ("22.5", "65"), (15, "70"), (12, "85"),
    (10, "92.5"), (8, "100"), (6, "125"), (4, "175"), (2, "250"), (1, "300"), (0, "400"),
]
ACCESSORIALS = {"LGD": "118.00", "RES": "104.00", "INS": "96.50", "LAD": "132.00", "NTF": "38.00"}
OVERLENGTH = [(144, "240.00"), (96, "125.00")]   # longest side in inches, at least -> OVL
DISCOUNT = Decimal("0.62")
MINIMUM = Decimal("109.00")
FUEL = Decimal("0.285")                          # QA index pinned at $3.819
VALID_DAYS = 15
MIN_WINDOW = 120                                 # minutes, ready to close

TOKENS, QUOTES, PICKUPS = {}, {}, {}
quote_seq, pickup_seq = count(4180221), count(7730415)


def cents(x):
    return Decimal(x).quantize(Decimal("0.01"), ROUND_HALF_UP)


class Reject(Exception):
    def __init__(self, status, *errors):
        self.status, self.errors = status, errors


def bad(code, field, message):
    return Reject(422, {"code": code, "field": field, "message": message})


def parse_date(text):
    try:
        return datetime.date.fromisoformat(text)
    except (TypeError, ValueError):
        return None


def add_business_days(day, n):
    while n:
        day += datetime.timedelta(days=1)
        if day.weekday() < 5:
            n -= 1
    return day


# ---- v3 quotes --------------------------------------------------------------
def density_class(item):
    cubic_feet = Fraction(
        Fraction(str(item["lengthIn"])) * Fraction(str(item["widthIn"])) * Fraction(str(item["heightIn"]))
        * item["handlingUnits"], 1728)
    density = Fraction(str(item["weightLb"])) / cubic_feet
    return density, next(c for floor, c in DENSITY_SCALE if density >= Fraction(floor))


def rate(items, lane, accessorials):
    table = RATES[lane]
    rated = [density_class(i) for i in items]
    weights = [Decimal(str(i["weightLb"])) for i in items]
    total = sum(weights)
    k = max(n for n, (_, floor) in enumerate(BREAKS) if total >= floor)

    def gross_at(col):
        return sum(cents(w / 100 * Decimal(table[c][col])) for w, (_, c) in zip(weights, rated))

    gross, deficit, break_used = gross_at(k), 0, BREAKS[k][0]
    if k + 1 < len(BREAKS):                      # deficit weight
        short = BREAKS[k + 1][1] - total
        lowest = min((c for _, c in rated), key=Decimal)
        alternative = gross_at(k + 1) + cents(short / 100 * Decimal(table[lowest][k + 1]))
        if alternative < gross:
            gross, deficit, break_used = alternative, int(short), BREAKS[k + 1][0]

    net = max(gross - cents(gross * DISCOUNT), MINIMUM)
    charges = [("LHS", net), ("FSC", cents(net * FUEL))]
    charges += [(a, Decimal(ACCESSORIALS[a])) for a in accessorials]
    longest = max(max(i["lengthIn"], i["widthIn"], i["heightIn"]) for i in items)
    for floor, fee in OVERLENGTH:
        if longest >= floor:
            charges.append(("OVL", Decimal(fee)))
            break
    return {
        "ratedItems": [{"line": n, "density": str(cents(Decimal(d.numerator) / d.denominator)), "ratedClass": c}
                       for n, (d, c) in enumerate(rated, 1)],
        "weightBreak": break_used,
        "deficitWeight": deficit,
        "charges": [{"code": c, "amount": str(a)} for c, a in charges],
        "total": {"amount": str(sum(a for _, a in charges)), "currency": "USD"},
    }


def create_quote(body):
    for field in ("accountNumber", "shipDate", "origin", "destination", "items"):
        if not body.get(field):
            raise bad("FIELD_REQUIRED", field, f"{field} is required")
    if body["accountNumber"] != ACCOUNT:
        raise bad("ACCOUNT_UNKNOWN", "accountNumber", "Account not found")
    for n, item in enumerate(body["items"]):
        if "freightClass" in item or "class" in item:
            name = "freightClass" if "freightClass" in item else "class"
            raise bad("FIELD_NOT_ALLOWED", f"items[{n}].{name}", "Class is set by density and cannot be sent")
        for field in ("handlingUnits", "weightLb"):
            if not item.get(field) or item[field] <= 0:
                raise bad("FIELD_REQUIRED", f"items[{n}].{field}", f"{field} is required")
        for field in ("lengthIn", "widthIn", "heightIn"):
            if not item.get(field) or item[field] <= 0:
                raise bad("DIMENSIONS_REQUIRED", f"items[{n}].{field}", "Length, width and height are required")
    ship = parse_date(body["shipDate"])
    if ship is None:
        raise bad("FIELD_REQUIRED", "shipDate", "shipDate must be YYYY-MM-DD")
    if ship < datetime.date.today():
        raise bad("SHIP_DATE_PAST", "shipDate", "Ship date is in the past")
    if ship.weekday() > 4:
        raise bad("SHIP_DATE_NOT_BUSINESS_DAY", "shipDate", "Ship date must be Monday to Friday")
    for a in body.get("accessorials", []):
        if a not in ACCESSORIALS:
            raise bad("ACCESSORIAL_UNKNOWN", "accessorials", f"Unknown accessorial {a}")
    key = (body["origin"].get("postalCode", "")[:3], body["destination"].get("postalCode", "")[:3])
    if key not in LANES:
        raise bad("LANE_NOT_SERVED", "destination.postalCode", "No direct service on this lane")
    if sum(i["weightLb"] for i in body["items"]) >= MAX_WEIGHT:
        raise bad("VOLUME_REFERRAL", "items", "10,000 lb and over is quoted by the volume desk")
    lane, transit = LANES[key]
    today = datetime.date.today()
    quote = {"quoteNumber": f"FQ{today:%y}-{next(quote_seq):07d}"}
    quote.update(rate(body["items"], lane, body.get("accessorials", [])))
    quote.update(transitDays=transit,
                 estimatedDelivery=add_business_days(ship, transit).isoformat(),
                 expirationDate=(today + datetime.timedelta(days=VALID_DAYS)).isoformat())
    QUOTES[quote["quoteNumber"]] = quote
    return 201, quote


# ---- v2 pickups -------------------------------------------------------------
def old_bad(message, status=400):
    return Reject(status, message)


def minutes(text):
    m = re.fullmatch(r"([01]\d|2[0-3]):([0-5]\d)", text or "")
    if not m:
        raise old_bad("readyTime and closeTime must be HH:MM")
    return int(m[1]) * 60 + int(m[2])


def create_pickup(body):
    for field in ("acct", "pickupDate", "readyTime", "closeTime", "originZip", "pieces", "weight"):
        if not body.get(field):
            raise old_bad(f"{field} is required")
    day = parse_date(body["pickupDate"])
    if day is None:
        raise old_bad("pickupDate must be YYYY-MM-DD")
    if day < datetime.date.today():
        raise old_bad("pickupDate is in the past")
    if day.weekday() > 4:
        raise old_bad("pickupDate must be a business day")
    if minutes(body["closeTime"]) - minutes(body["readyTime"]) < MIN_WINDOW:
        raise old_bad(f"pickup window must be at least {MIN_WINDOW} minutes")
    if body.get("quoteNumber") and body["quoteNumber"] not in QUOTES:
        raise old_bad("quoteNumber not found")
    number = f"P{next(pickup_seq):07d}"
    PICKUPS[number] = {"confirmation": number, "status": "SCHEDULED", "pickupDate": body["pickupDate"],
                       "readyTime": body["readyTime"], "closeTime": body["closeTime"],
                       "quoteNumber": body.get("quoteNumber"), "terminal": "TOL"}
    return 201, PICKUPS[number]


# ---- HTTP -------------------------------------------------------------------
class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    server_version = "RateQuote/" + VERSION

    def log_message(self, fmt, *args):
        print(f"{self.log_date_time_string()}  {fmt % args}", flush=True)

    def reply(self, status, body):
        data = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def need_token(self):
        scheme, _, token = self.headers.get("Authorization", "").partition(" ")
        now = datetime.datetime.now().timestamp()
        if scheme != "Bearer" or TOKENS.get(token, 0) < now:
            raise Reject(401, {"code": "TOKEN_REQUIRED", "field": None, "message": "Missing or expired bearer token"})

    def need_key(self):
        if self.headers.get("X-API-Key") != API_KEY:
            raise old_bad("missing or invalid API key", 401)

    def route(self, method, raw):
        path = self.path.split("?")[0].rstrip("/")
        if method == "GET" and path == "/health":
            return 200, {"status": "UP", "version": VERSION, "tariff": "FIMF 500-L"}
        if method == "POST" and path == "/oauth/token":
            form = {k: v[0] for k, v in parse_qs(raw.decode()).items()}
            if (form.get("grant_type"), form.get("client_id"), form.get("client_secret")) != \
                    ("client_credentials", CLIENT_ID, CLIENT_SECRET):
                return 401, {"error": "invalid_client"}
            token = secrets.token_hex(24)
            TOKENS[token] = datetime.datetime.now().timestamp() + TOKEN_SECONDS
            return 200, {"access_token": token, "token_type": "Bearer", "expires_in": TOKEN_SECONDS}
        if path.startswith("/v2/quotes"):
            return 410, {"error": "v2 quotes retired in 26.9, use /v3/quotes"}
        is_v3 = path.startswith("/v3/")
        if is_v3:
            self.need_token()
        elif path.startswith("/v2/"):
            self.need_key()
        try:
            body = json.loads(raw) if raw else {}
        except ValueError:
            raise bad("FIELD_REQUIRED", None, "Body is not valid JSON") if is_v3 else old_bad("invalid JSON")
        if method == "POST" and path == "/v3/quotes":
            return create_quote(body)
        if method == "GET" and path.startswith("/v3/quotes/"):
            number = path.rsplit("/", 1)[1]
            if number not in QUOTES:
                raise Reject(404, {"code": "QUOTE_NOT_FOUND", "field": "quoteNumber", "message": "Quote not found"})
            return 200, QUOTES[number]
        if method == "POST" and path == "/v2/pickups":
            return create_pickup(body)
        m = re.fullmatch(r"/v2/pickups/(P\d{7})(/cancel)?", path)
        if m and m[1] in PICKUPS:
            if method == "GET" and not m[2]:
                return 200, PICKUPS[m[1]]
            if method == "POST" and m[2]:
                PICKUPS[m[1]]["status"] = "CANCELLED"
                return 200, PICKUPS[m[1]]
        return 404, {"error": "not found"}

    def handle_any(self, method):
        raw = self.rfile.read(int(self.headers.get("Content-Length") or 0))
        try:
            status, body = self.route(method, raw)
        except Reject as r:
            v3 = self.path.startswith("/v3/")
            status, body = r.status, {"errors": list(r.errors)} if v3 else {"error": r.errors[0]}
        self.reply(status, body)

    def do_GET(self):
        self.handle_any("GET")

    def do_POST(self):
        self.handle_any("POST")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8099)
    port = ap.parse_args().port
    print(f"Rate Quote & Pickup {VERSION} on http://127.0.0.1:{port}", flush=True)
    try:
        ThreadingHTTPServer(("127.0.0.1", port), Handler).serve_forever()
    except KeyboardInterrupt:
        pass
