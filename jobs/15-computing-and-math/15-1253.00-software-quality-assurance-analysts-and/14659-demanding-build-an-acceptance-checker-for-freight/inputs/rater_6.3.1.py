#!/usr/bin/env python3
"""HMF Customer Rating Module  (c) Hellgate Motor Freight, Inc.
Build 6.3.1   2026-01-16   account pack 41877 (Sapphire Stoveworks)

usage: python rater_6.3.1.py --fuel fuel_index.csv --in request.json --out response.json
See the interface notes for the request and response layouts.
"""
import argparse, base64, csv, json, sys, zlib
from datetime import date, timedelta
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP, ROUND_CEILING

VERSION = "6.3.1"
CENT = Decimal("0.01")
ACCOUNT = "41877"
BREAKS = [0, 500, 1000, 2000, 5000, 10000]
CLASSES = ["50", "55", "60", "65", "70", "77.5", "85", "92.5", "100", "110", "125",
           "150", "175", "200", "250", "300", "400", "500"]
CODES = ("LIFT", "RES", "LTD", "NOTIFY", "INSIDE", "HAZ")

_PACK = (
    "eNpVWsuuLTsN/JczvrTiOHESfgWdAQOmIAEjEP+O7XKqe19d6XjvvdqV+FF+9Prvr//84+9/+9evP//31zz268+/5NcfLi1Km9Ip"
    "aev7u+ZST0kodUpKaVCaJW290qGWQy2HWg6f3Rq/05SU0qBklFZJZ29K50rnPntW4I6UhFKnpJQGpUnJKC1Km9K50ibGJsYmxibG"
    "JsYmxr4YezRKQqlTUkqD0qT0arkn3Z36OvV16uvU16mvU1+nvv7q25TuzbcSQ4nR4nczJaHUKSmlQWlSMkqL0qZ0riTEEGIIMYQY"
    "QgwhhlyMuRslodQpKaVBaVJ6tSxK96RzUfOi5kXNi5oXNS9qXtS8aIPDGx3e6PBG5/0cTzDjBJaSUFJKg9KkZJQWpU3pXMmo2ajZ"
    "OiViGDGMGEYMuxi2GyWhpJQGpUnJKL1aNqV7UjvUfKj5dErE4I2MNzLeyHgP4z2M97D3HsYTGE+wqHlR86LmxRMsYixiLGIsYixi"
    "rIux6ek9OyWlNCkZpUWJWmiDTQ9unn7z9Jun3+v93KBENJ5588z7PTN9vunzvamZ3t/0/klWWSkJpU5JKQ1Kk5JRWpT2lYSahZqF"
    "moWahZqFmoWahZrl1Xyu1InRidGJ0YnRidGJ0YnRidGJodSs1KzUrNSs1KzUrNSs1KyvZp5+EGMQYxBjEGMQYxBjEGMQYxBjEGMS"
    "YxJjEmMSYxJjEmMSYxJjEmMSw4hhF2PSflPf33VKg9KktChtShdj0laTtpq01aStJm01aatJW03aatJWk7Yy5oIxF4y5YMwFYy4Y"
    "c8GYC8ZcMOaCNWIwK4xZYcwKY1YYs8KYFcasMGaFMSuMWWHMCmMuGHPBmAvGXDDmgjEXjLlg/Wpe9OqiVxd9uejLxQxY9OqiVxe9"
    "uujVRa8u+nLRl4u+XPTloi8XfbnoS02O3SkJpU5JKQ1Kk5JRWpQ2pXOlTYxNjE2MTYxNjH0xRmuUhFKnpJQGpfdZo7QobUr3fEOI"
    "IcQQYggxhBhCDCGGEEOIodSs1KzUrNSs1KzUrNSs1KyvZp5+EGMQYxBjEGMQYxBjEGMQYxBjEGMSYxJjEmMSYxJjEmMSYxJjEsOo"
    "2ajZqNmo2ajZqNmo2ajZXs08PWN8MMYHY3wwxgdjfDDGB2N8MMYHY3wwxgdjfDDGB2N8MMYHY3y8Mb6JsYmxibGJcYhxiHGIcYhx"
    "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"
    "yfW64Igx5/g5fv/P//s/z6AYOg=="
)
_t = json.loads(zlib.decompress(base64.b64decode(_PACK)))
ZONES = _t["zones"]
RATES = {d: {z: {c: [Decimal(x) for x in row] for c, row in cls.items()}
             for z, cls in zs.items()} for d, zs in _t["rates"].items()}


class Reject(Exception):
    def __init__(self, code, text):
        self.code, self.text = code, text


def money(x):
    return x.quantize(CENT, ROUND_HALF_UP)


# ---------------------------------------------------------------- account terms
def terms(day):
    t = {
        "disc": {z: Decimal("0.71") if z in "1234" else Decimal("0.67") for z in "12345678"},
        "fak": [(("50", "55", "60", "65", "70", "77.5", "85"), "70")],
        "amc": Decimal("112.00"),
        "fuel_cap": None,
        "waive_len1": False,
    }
    if day >= date(2025, 12, 1):
        t["amc"] = Decimal("118.50")
        t["fuel_cap"] = Decimal("31.0")
    if day >= date(2026, 3, 2):
        t["disc"].update({z: Decimal("0.695") for z in "5678"})
        t["fak"].append((("92.5", "100", "110", "125"), "100"))
        t["waive_len1"] = True
    return t


# ---------------------------------------------------------------- fuel
def load_fuel(path):
    rows = []
    with open(path, newline="", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            pub = date.fromisoformat(r["published"].strip())
            eff = pub + timedelta(days=(2 - pub.weekday()) % 7)
            rows.append((eff, Decimal(r["us_avg_diesel"].strip())))
    rows.sort()
    return rows


def fuel_pct(fuel, day, cap):
    price = None
    for eff, p in fuel:
        if eff < day:
            price = p
    if price is None:
        raise Reject("E05", "no fuel index for pickup date")
    if price < Decimal("2.50"):
        pct = Decimal("18.0")
    else:
        pct = Decimal("18.0") + Decimal("0.4") * (int((price - Decimal("2.50")) / Decimal("0.05")) + 1)
    if cap is not None:
        pct = min(pct, cap)
    return pct


# ---------------------------------------------------------------- linehaul
def rate_table(zone, day):
    live = [d for d in RATES if date.fromisoformat(d) <= day]
    if not live:
        raise Reject("E05", "no rates in effect for pickup date")
    return RATES[max(live)][zone]


def linehaul(lines, table):
    """lines: [(rated class, pounds)] in request order"""
    total = sum(w for _, w in lines)
    brk = max(i for i, m in enumerate(BREAKS) if total >= m)
    best = sum(money(table[c][brk] * w / 100) for c, w in lines)
    low = lines[-1][0]
    for j in range(brk + 1, len(BREAKS)):
        extra = BREAKS[j] - total
        alt = sum(money(table[c][j] * w / 100) for c, w in lines) + money(table[low][j] * extra / 100)
        best = min(best, alt)
    return best


# ---------------------------------------------------------------- accessorials
def accessorials(codes, pounds, longest, t):
    out = {}
    if "LIFT" in codes:
        out["LIFT"] = Decimal("65.00")
    if "RES" in codes:
        out["RES"] = Decimal("128.00")
    if "LTD" in codes:
        out["LTD"] = Decimal("112.00")
    if "NOTIFY" in codes:
        out["NOTIFY"] = Decimal("0.00")
    if "INSIDE" in codes:
        out["INSIDE"] = min(max(money(Decimal("9.25") * pounds / 100), Decimal("62.00")), Decimal("410.00"))
    if "HAZ" in codes:
        out["HAZ"] = Decimal("48.50")
    if longest >= 240:
        out["LENGTH"] = Decimal("580.00")
    elif longest >= 192:
        out["LENGTH"] = Decimal("290.00")
    elif longest >= 144:
        out["LENGTH"] = Decimal("165.00")
    elif longest >= 96 and not t["waive_len1"]:
        out["LENGTH"] = Decimal("95.00")
    return out


# ---------------------------------------------------------------- one shipment
def parse(s):
    try:
        day = date.fromisoformat(s["pickup_date"])
        zip5 = str(s["dest_zip"])
        codes = set(s.get("accessorials") or [])
        lines = [(str(l["class"]), Decimal(str(l["weight"])), Decimal(str(l.get("length_in") or 0)))
                 for l in s["lines"]]
    except (KeyError, TypeError, ValueError, InvalidOperation):
        raise Reject("E01", "missing or malformed field")
    if len(zip5) != 5 or not zip5.isdigit() or not lines or codes - set(CODES) \
            or any(c not in CLASSES for c, _, _ in lines):
        raise Reject("E01", "missing or malformed field")
    if any(not w > 0 for _, w, _ in lines):
        raise Reject("E02", "weight must be greater than zero")
    return day, zip5, codes, lines


def rate(s, fuel):
    day, zip5, codes, lines = parse(s)
    zone = ZONES.get(zip5[:3])
    if zone is None:
        raise Reject("E03", "destination not served")
    t = terms(day)
    lines = [(c, w.to_integral_value(ROUND_CEILING), n) for c, w, n in lines]
    pounds = sum(w for _, w, _ in lines)
    if pounds >= 20000:
        raise Reject("E04", "volume quote required")
    fak = {c: to for group, to in t["fak"] for c in group}
    rated = [(fak.get(c, c), w) for c, w, _ in lines]
    table = rate_table(zone, day)
    gross = linehaul(rated, table)
    net = max(gross - money(gross * t["disc"][zone]), t["amc"])
    pct = fuel_pct(fuel, day, t["fuel_cap"])
    acc = accessorials(codes, pounds, max(n for _, _, n in lines), t)
    fsc = money(net * pct / 100)
    return {"linehaul": str(net), "fuel_pct": str(pct), "fuel": str(fsc),
            "accessorials": {k: str(v) for k, v in acc.items()},
            "total": str(net + fsc + sum(acc.values()))}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fuel", required=True)
    ap.add_argument("--in", dest="src", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    fuel = load_fuel(a.fuel)
    with open(a.src, encoding="utf-8") as f:
        batch = json.load(f)
    out = []
    for s in batch:
        rec = {"id": s.get("id"), "status": "OK"}
        try:
            rec.update(rate(s, fuel))
        except Reject as e:
            rec.update(status="REJECT", code=e.code, message=e.text)
        out.append(rec)
    with open(a.out, "w", encoding="utf-8") as f:
        json.dump({"module": VERSION, "account": ACCOUNT, "results": out}, f, indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
