# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CHANGES.md

[Open the file](output/CHANGES.md) · text, 4 KB

# Rate Quote & Pickup regression: changes for 26.9

Against the local build (26.9.0-b412): **89 passed, 1 skipped** (RQ-2240). Before: 45 failed, 2 passed, 3 skipped.
Not yet run against QA.

## Updated

| Ticket | What changed in the suite |
|---|---|
| RQ-2101, RQ-2102 | Quote calls go to `/v3/quotes` with a bearer token, renewed before it expires. Pickups keep the X-API-Key. |
| RQ-2115 | Requests use the v3 field names and send no class. In the CSV, `class` is replaced by `exp_class`; `exp_break` and `exp_deficit` are new. |
| RQ-2120, RQ-2121 | All 25 remaining priced cases and both two-class tests re-priced on 500-L, \$109.00 minimum, 28.50% fuel. |
| RQ-2126 | Q-019 (100 in) and Q-025 (96 in) now carry OVL \$125.00. Q-020 (150 in) goes to \$240.00. |
| RQ-2131 | `test_over_maximum_weight` now refuses exactly 10,000 lb. |
| RQ-2134 | Amounts checked as strings, charge by charge (`exp_accessorial` lists each one). New quote number format. `..._30_days` is now `..._15_days`. |
| RQ-2140 | Quote refusals checked as 422 (401 for sign-in) and by error code, not wording. |
| RQ-2147 | Pickup window tests moved from 60/59 to 120/119 minutes and renamed `..._two_hours`. |
| RQ-2188 (fixed) | Q-003 and Q-017 are off hold. \$109.00 x 28.50% = \$31.065, so both still land on the half cent. |
| No ticket | Dates are worked out from today in `conftest.py`. Nothing to bump. Weekends only, as QA carries no holidays. |

## Retired

| Ticket | Test | Why |
|---|---|---|
| RQ-2120, RQ-2131 | Q-014, M10M break, 12,400 lb | The break is gone and the weight is refused. Number not reused. |
| RQ-2115 | `test_class_required`, `test_class_not_in_nmfc_list` | Class can no longer be sent. |

## Added

| Ticket | Test |
|---|---|
| RQ-2101 | v2 quotes return 410, create and retrieve |
| RQ-2102 | Token issued for 900 seconds; wrong secret, bad token, no token on retrieve, and API key on v3 all refused |
| RQ-2115 | All 12 density steps, at and just under; Q-027 and Q-028 price classes 65 and 85; class refused; dimensions required on every line |
| RQ-2126 | Q-029 to Q-032: 95, 143 and 144 in, and height as the longest side; OVL charged once per shipment |
| RQ-2120, RQ-2131 | Q-033 prices 9,999 lb; 10,000 lb split across two lines is refused |
| RQ-2134 | Order of the charges list |
| RQ-2140 | Required fields, unknown account, unknown quote number, weekend ship date |

## On hold

| Ticket | Test | Until |
|---|---|---|
| RQ-2240 | `test_cancel_twice_refused` | 26.11. The local build still returns 200 on the second cancel. |

## For the review

- **Prices** were calculated from Ann's workbook, separately from the service, then compared with it. They agree.
- **The freight is unchanged** in the 25 cases kept. Density moves 14 of them to a different class, e.g. Q-001 from 70 to 92.5, so some descriptions changed.
- **Rate coverage:** the suite prices about 30 of the 260 lane/class/break rates, so a wrong rate elsewhere would not turn the nightly red. I checked all 260 once on the local build and they match the workbook.
- **Not covered:** a token expiring (needs a 15-minute wait); RQ-2203 (portal) and RQ-2251 (printout), which this API suite cannot see.
- **Possible defect, no ticket yet:** a v3 quote with `origin` or `destination` present but no `postalCode` returns LANE_NOT_SERVED. The notes and spec point to FIELD_REQUIRED. No test added until Elijah confirms which is right.
- **Nightly job:** if it overrides `RATEQUOTE_API_KEY`, it may also need `RATEQUOTE_CLIENT_ID` and `RATEQUOTE_CLIENT_SECRET`. The defaults are the sign-in from the release notes, for QA and local.

## conftest.py

[Open the file](output/conftest.py) · Python code, 6 KB

```
"""
Rate Quote & Pickup API - nightly regression
Shared fixtures and request builders.

Run from this folder:
    pytest -q
    RATEQUOTE_URL=http://... pytest -q        (point at another environment)

Expected prices come from the tariff workbook (FIMF 500-L), never from a service response.

History
  2025-03-04  D. Flores   first cut, quotes only
  2025-10-21  D. Flores   pickups added
  2026-02-17  K. Carter   quote_cases.csv split out of test_quotes.py
  2026-06-11  K. Carter   re-baselined for 26.6, tariff 500-K, fuel 27.25%
  2026-09                 re-baselined for 26.9, tariff 500-L, fuel 28.50%, rolling dates (CHANGES.md)
"""
import csv
import datetime
import os
import time
from pathlib import Path

import pytest
import requests

BASE_URL = os.environ.get("RATEQUOTE_URL", "http://127.0.0.1:8099")
API_KEY = os.environ.get("RATEQUOTE_API_KEY", "qa-key-0047115")                # v2 pickups
CLIENT_ID = os.environ.get("RATEQUOTE_CLIENT_ID", "qa-regression")             # v3 quotes
CLIENT_SECRET = os.environ.get("RATEQUOTE_CLIENT_SECRET", "local-only-26-9")
ACCT = "0047115"
ORIGIN_ZIP = "43612"
CASES_FILE = Path(__file__).with_name("quote_cases.csv")


# --- dates -------------------------------------------------------------------
# Worked out from today, so nothing here goes stale. Weekends only: QA and the
# local build carry no holidays.

def business_day(n):
    """n business days from today, Monday to Friday. Negative n goes back."""
    day, step = datetime.date.today(), datetime.timedelta(days=1 if n > 0 else -1)
    while n:
        day += step
        if day.weekday() < 5:
            n -= step.days
    return day.isoformat()


def next_weekday(weekday):
    """The next such day after today. 0 is Monday, 6 is Sunday."""
    today = datetime.date.today()
    return (today + datetime.timedelta(days=(weekday - today.weekday() - 1) % 7 + 1)).isoformat()


SHIP_DATE = PICKUP_DATE = business_day(1)
PAST_DATE = business_day(-2)      # two back, so a run around midnight cannot land on today
THURSDAY, SATURDAY, SUNDAY = next_weekday(3), next_weekday(5), next_weekday(6)


# --- service -----------------------------------------------------------------

class Api:
    """Thin wrapper so the tests read in terms of the service, not HTTP."""

    def __init__(self, base_url, api_key=None, client=None):
        self.base = base_url
        self.http = requests.Session()
        self.key = {"X-API-Key": api_key} if api_key else {}
        self.client = client
        self.token, self.renew_at = None, 0

    def get_token(self, client_id, client_secret):
        return self.http.post(f"{self.base}/oauth/token", timeout=10, data={
            "grant_type": "client_credentials", "client_id": client_id, "client_secret": client_secret})

    def bearer(self):
        """v3 sign-in header. The token is reused, and renewed a minute before it runs out."""
        if not self.client:
            return {}
        if time.monotonic() >= self.renew_at:
            r = self.get_token(*self.client)
            assert r.status_code == 200, f"v3 sign-in failed: {r.status_code} {r.text}"
            self.token = r.json()["access_token"]
            self.renew_at = time.monotonic() + r.json()["expires_in"] - 60
        return {"Authorization": f"Bearer {self.token}"}

    # quotes, v3. Pass headers to sign in some other way than with a good token.
    def create_quote(self, payload, headers=None):
        return self.http.post(f"{self.base}/v3/quotes", json=payload, timeout=10,
                              headers=self.bearer() if headers is None else headers)

    def get_quote(self, number, headers=None):
        return self.http.get(f"{self.base}/v3/quotes/{number}", timeout=10,
                             headers=self.bearer() if headers is None else headers)

    # quotes, v2. Retired, kept only to check that they say so.
    def create_quote_v2(self, payload):
        return self.http.post(f"{self.base}/v2/quotes", json=payload, headers=self.key, timeout=10)

    def get_quote_v2(self, number):
        return self.http.get(f"{self.base}/v2/quotes/{number}", headers=self.key, timeout=10)

    # pickups, v2
    def create_pickup(self, payload):
        return self.http.post(f"{self.base}/v2/pickups", json=payload, headers=self.key, timeout=10)

    def get_pickup(self, confirmation):
        return self.http.get(f"{self.base}/v2/pickups/{confirmation}", headers=self.key, timeout=10)

    def cancel_pickup(self, confirmation):
        return self.http.post(f"{self.base}/v2/pickups/{confirmation}/cancel", headers=self.key, timeout=10)


@pytest.fixture(scope="session")
def api():
    return Api(BASE_URL, API_KEY, (CLIENT_ID, CLIENT_SECRET))


@pytest.fixture(scope="session")
def anon_api():
    """No credentials at all."""
    return Api(BASE_URL)


# --- request builders --------------------------------------------------------

def item(units, weight, length, width, height):
    """One line. Weight is the line total, dimensions are per handling unit."""
    return {"handlingUnits": units, "weightLb": weight,
            "lengthIn": length, "widthIn": width, "heightIn": height}


def quote_payload(items, dest_zip="43207", origin_zip=ORIGIN_ZIP, accessorials=(), ship_date=SHIP_DATE):
    return {"accountNumber": ACCT, "shipDate": ship_date,
            "origin": {"postalCode": origin_zip}, "destination": {"postalCode": dest_zip},
            "items": items, "accessorials": list(accessorials)}


def pickup_payload(**changes):
    body = {"acct": ACCT, "pickupDate": PICKUP_DATE, "readyTime": "13:00", "closeTime": "16:00",
            "originZip": ORIGIN_ZIP, "pieces": 2, "weight": 1240,
            "contactName": "Dock 4", "contactPhone": "419-555-0142"}
    body.update(changes)
    return body


def load_cases():
    """Rows of quote_cases.csv. A row with a defect number in 'hold' is skipped until that defect is fixed."""
    with open(CASES_FILE, newline="") as f:
        rows = list(csv.DictReader(f))
    return [pytest.param(r, id=r["case_id"],
                         marks=[pytest.mark.skip(reason=f"on hold, {r['hold']}")] if r["hold"] else [])
            for r in rows]
```

## quote\_cases.csv

[Open the file](output/quote_cases.csv) · CSV table, 3 KB

| case\_id | description | origin\_zip | dest\_zip | pieces | weight | length | width | height | accessorials | exp\_class | exp\_break | exp\_deficit | exp\_linehaul | exp\_fuel | exp\_accessorial |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Q-001 | Standard pallet, class 92.5 | 43612 | 43207 | 1 | 610 | 48 | 40 | 52 |   | 92.5 | M5C | 0 | 238.15 | 67.87 |   |
| Q-002 | Two pallets, class 125 | 43612 | 43207 | 2 | 760 | 48 | 40 | 48 |   | 125 | M5C | 0 | 411.08 | 117.16 |   |
| Q-003 | Minimum charge, short haul | 43612 | 43207 | 1 | 150 | 36 | 24 | 18 |   | 70 | L5C | 0 | 109.00 | 31.07 |   |
| Q-004 | Dense freight, class 50 | 43612 | 60632 | 2 | 3600 | 48 | 40 | 28 |   | 50 | M2M | 0 | 627.23 | 178.76 |   |
| Q-005 | Dense freight, class 55 | 43612 | 60632 | 3 | 3900 | 48 | 40 | 30 |   | 55 | M2M | 0 | 725.29 | 206.71 |   |
| Q-006 | Machined parts, class 60 | 43612 | 15205 | 1 | 1180 | 48 | 40 | 32 |   | 60 | M1M | 0 | 294.02 | 83.80 |   |
| Q-007 | Bagged resin, class 60 | 43612 | 63115 | 4 | 6200 | 48 | 40 | 44 |   | 60 | M5M | 0 | 1174.94 | 334.86 |   |
| Q-008 | Liftgate delivery | 43612 | 60632 | 1 | 720 | 48 | 40 | 60 | LGD | 92.5 | M5C | 0 | 333.38 | 95.01 | LGD 118.00 |
| Q-009 | Residential with liftgate | 43612 | 15205 | 1 | 385 | 48 | 40 | 62 | RES\|LGD | 175 | L5C | 0 | 442.84 | 126.21 | RES 104.00\|LGD 118.00 |
| Q-010 | Inside delivery | 43612 | 63115 | 1 | 540 | 48 | 48 | 50 | INS | 100 | M5C | 0 | 334.78 | 95.41 | INS 96.50 |
| Q-011 | Limited access with notify | 43612 | 60632 | 2 | 1240 | 48 | 40 | 66 | LAD\|NTF | 100 | M1M | 0 | 500.65 | 142.69 | LAD 132.00\|NTF 38.00 |
| Q-012 | Light freight, class 250 | 43612 | 15205 | 2 | 560 | 48 | 48 | 72 |   | 250 | M5C | 0 | 738.84 | 210.57 |   |
| Q-013 | Light freight, class 300 | 43612 | 63115 | 1 | 262 | 60 | 48 | 84 |   | 300 | L5C | 0 | 596.74 | 170.07 |   |
| Q-015 | Deficit weight into M5C | 43612 | 63115 | 1 | 455 | 48 | 40 | 48 |   | 100 | M5C | 45 | 309.98 | 88.34 |   |
| Q-016 | Deficit weight into M1M | 43612 | 15205 | 2 | 905 | 48 | 40 | 46 |   | 100 | M1M | 95 | 422.29 | 120.35 |   |
| Q-017 | Minimum charge with notify | 43612 | 43207 | 1 | 95 | 40 | 32 | 24 | NTF | 175 | L5C | 0 | 109.00 | 31.07 | NTF 38.00 |
| Q-018 | Deficit weight into M2M | 43612 | 43207 | 3 | 1840 | 48 | 40 | 54 |   | 92.5 | M2M | 160 | 497.12 | 141.68 |   |
| Q-019 | Long crate 100 in, lower OVL tier | 43612 | 15205 | 1 | 690 | 100 | 30 | 36 |   | 92.5 | M5C | 0 | 331.21 | 94.39 | OVL 125.00 |
| Q-020 | Overlength 150 in, upper OVL tier | 43612 | 60632 | 1 | 1325 | 150 | 28 | 30 |   | 70 | M1M | 0 | 355.77 | 101.39 | OVL 240.00 |
| Q-021 | Exactly 500 lb, M5C not L5C | 43612 | 60632 | 1 | 500 | 48 | 40 | 48 |   | 100 | M5C | 0 | 258.68 | 73.72 |   |
| Q-022 | Exactly 1,000 lb, M1M not M5C | 43612 | 63115 | 2 | 1000 | 48 | 40 | 45 |   | 92.5 | M1M | 0 | 443.65 | 126.44 |   |
| Q-023 | Exactly 2,000 lb, M2M not M1M | 43612 | 15205 | 3 | 2000 | 48 | 40 | 56 |   | 92.5 | M2M | 0 | 615.90 | 175.53 |   |
| Q-024 | Exactly 5,000 lb, M5M not M2M | 43612 | 43207 | 5 | 5000 | 48 | 40 | 60 |   | 70 | M5M | 0 | 718.01 | 204.63 |   |
| Q-025 | Foam board, exactly 96 in, lower OVL tier | 43612 | 43207 | 2 | 210 | 96 | 48 | 60 | RES | 400 | L5C | 0 | 443.35 | 126.35 | RES 104.00\|OVL 125.00 |
| Q-026 | Empty totes returning, class 400 | 43612 | 60632 | 2 | 88 | 48 | 48 | 90 |   | 400 | L5C | 0 | 222.00 | 63.27 |   |
| Q-027 | Mixed hardware, class 65 | 43612 | 63115 | 2 | 2100 | 48 | 40 | 36 |   | 65 | M2M | 0 | 533.06 | 151.92 |   |
| Q-028 | Boxed parts, class 85 | 43612 | 60632 | 1 | 650 | 48 | 40 | 45 |   | 85 | M5C | 0 | 265.67 | 75.72 |   |
| Q-029 | Long crate 95 in, no overlength | 43612 | 15205 | 1 | 690 | 95 | 30 | 36 |   | 92.5 | M5C | 0 | 331.21 | 94.39 |   |
| Q-030 | Long crate 143 in, still lower OVL tier | 43612 | 60632 | 1 | 1325 | 143 | 28 | 30 |   | 70 | M1M | 0 | 355.77 | 101.39 | OVL 125.00 |
| Q-031 | Exactly 144 in, upper OVL tier | 43612 | 43207 | 1 | 1325 | 144 | 28 | 30 |   | 70 | M1M | 0 | 300.09 | 85.53 | OVL 240.00 |
| Q-032 | Height is the longest side, 100 in, OVL applies | 43612 | 63115 | 1 | 700 | 48 | 40 | 100 |   | 125 | M5C | 0 | 538.14 | 153.37 | OVL 125.00 |
| Q-033 | 9,999 lb, heaviest spot shipment, M5M | 43612 | 63115 | 8 | 9999 | 48 | 40 | 50 |   | 70 | M5M | 0 | 2135.77 | 608.69 |   |

… (more columns in the original file)

## test\_pickups.py

[Open the file](output/test_pickups.py) · Python code, 3 KB

```
"""Pickup requests: book, read back, cancel, and the date and window rules."""
import re

import pytest

from conftest import PAST_DATE, PICKUP_DATE, SATURDAY, item, pickup_payload, quote_payload


def test_book_pickup(api):
    r = api.create_pickup(pickup_payload())
    assert r.status_code == 201, r.text
    p = r.json()
    assert re.fullmatch(r"P\d{7}", p["confirmation"])
    assert p["status"] == "SCHEDULED"
    assert p["pickupDate"] == PICKUP_DATE
    assert p["terminal"] == "TOL"


def test_book_pickup_from_quote(api):
    quote = api.create_quote(quote_payload([item(2, 1240, 48, 40, 66)], dest_zip="60632")).json()
    r = api.create_pickup(pickup_payload(quoteNumber=quote["quoteNumber"]))
    assert r.status_code == 201, r.text
    assert r.json()["quoteNumber"] == quote["quoteNumber"]


def test_unknown_quote_number(api):
    r = api.create_pickup(pickup_payload(quoteNumber="FQ00-0000000"))
    assert r.status_code == 400
    assert r.json()["error"] == "quoteNumber not found"


def test_read_back(api):
    made = api.create_pickup(pickup_payload()).json()
    r = api.get_pickup(made["confirmation"])
    assert r.status_code == 200
    assert r.json() == made


def test_window_exactly_two_hours(api):
    r = api.create_pickup(pickup_payload(readyTime="13:00", closeTime="15:00"))
    assert r.status_code == 201, r.text


def test_window_under_two_hours(api):
    r = api.create_pickup(pickup_payload(readyTime="13:00", closeTime="14:59"))
    assert r.status_code == 400
    assert r.json()["error"] == "pickup window must be at least 120 minutes"


def test_saturday_refused(api):
    r = api.create_pickup(pickup_payload(pickupDate=SATURDAY))
    assert r.status_code == 400
    assert r.json()["error"] == "pickupDate must be a business day"


def test_past_date_refused(api):
    r = api.create_pickup(pickup_payload(pickupDate=PAST_DATE))
    assert r.status_code == 400
    assert r.json()["error"] == "pickupDate is in the past"


def test_no_credentials(anon_api):
    r = anon_api.create_pickup(pickup_payload())
    assert r.status_code == 401


def test_cancel(api):
    made = api.create_pickup(pickup_payload()).json()
    r = api.cancel_pickup(made["confirmation"])
    assert r.status_code == 200
    assert r.json()["status"] == "CANCELLED"


@pytest.mark.skip(reason="on hold, RQ-2240 second cancel returns 200, should be 409. Fix due in 26.11")
def test_cancel_twice_refused(api):
    made = api.create_pickup(pickup_payload()).json()
    api.cancel_pickup(made["confirmation"])
    assert api.cancel_pickup(made["confirmation"]).status_code == 409
```

## test\_quotes.py

[Open the file](output/test_quotes.py) · Python code, 9 KB

```
"""Quotes: priced cases from quote_cases.csv, then sign-in, contract and validation checks."""
import datetime
import re

import pytest

from conftest import (API_KEY, CLIENT_ID, PAST_DATE, SATURDAY, SUNDAY, THURSDAY,
                      item, load_cases, quote_payload)

STANDARD = item(1, 610, 48, 40, 52)


def charges(quote):
    """charges[] as {code: amount}. Fails if a code is charged twice."""
    codes = [c["code"] for c in quote["charges"]]
    assert len(codes) == len(set(codes)), f"charged twice: {codes}"
    return {c["code"]: c["amount"] for c in quote["charges"]}


def classes(quote):
    return [i["ratedClass"] for i in quote["ratedItems"]]


def assert_refused(r, status, code, field=None):
    """Errors are checked by code. The wording may change."""
    assert r.status_code == status, r.text
    errors = r.json()["errors"]
    assert [e["code"] for e in errors] == [code]
    if field:
        assert errors[0]["field"] == field


# --- priced cases ------------------------------------------------------------

@pytest.mark.parametrize("case", load_cases())
def test_priced_case(api, case):
    accessorials = [a for a in case["accessorials"].split("|") if a]
    payload = quote_payload(
        [item(*(int(case[k]) for k in ("pieces", "weight", "length", "width", "height")))],
        dest_zip=case["dest_zip"], origin_zip=case["origin_zip"], accessorials=accessorials)
    r = api.create_quote(payload)
    assert r.status_code == 201, r.text
    q = r.json()
    expected = {"LHS": case["exp_linehaul"], "FSC": case["exp_fuel"]}
    expected.update(a.split() for a in case["exp_accessorial"].split("|") if a)
    assert classes(q) == [case["exp_class"]]
    assert q["weightBreak"] == case["exp_break"]
    assert q["deficitWeight"] == int(case["exp_deficit"])
    assert charges(q) == expected
    assert q["total"] == {"amount": case["exp_total"], "currency": "USD"}
    assert q["transitDays"] == int(case["exp_transit"])


def test_two_classes_one_shipment(api):
    """Weight break goes by shipment weight, each line rates at its own class."""
    r = api.create_quote(quote_payload(
        [item(1, 480, 48, 40, 48), item(2, 710, 48, 40, 54)], dest_zip="15205", accessorials=["LGD"]))
    assert r.status_code == 201, r.text
    q = r.json()
    assert classes(q) == ["100", "175"]
    assert (q["weightBreak"], q["deficitWeight"]) == ("M1M", 0)
    assert charges(q) == {"LHS": "722.90", "FSC": "206.03", "LGD": "118.00"}
    assert q["total"]["amount"] == "1046.93"


def test_two_classes_deficit_weight(api):
    """910 lb rates as 1,000. The 90 lb deficit goes at the lower of the two classes."""
    r = api.create_quote(quote_payload(
        [item(1, 620, 48, 40, 36), item(1, 290, 48, 40, 60)], dest_zip="60632"))
    assert r.status_code == 201, r.text
    q = r.json()
    assert classes(q) == ["70", "175"]
    assert (q["weightBreak"], q["deficitWeight"]) == ("M1M", 90)
    assert charges(q) == {"LHS": "393.78", "FSC": "112.23"}
    assert q["total"]["amount"] == "506.01"


def test_overlength_charged_once(api):
    """Two long lines, one in each tier. One OVL, on the longest side in the shipment."""
    r = api.create_quote(quote_payload(
        [item(1, 400, 100, 30, 36), item(1, 500, 150, 28, 30)], dest_zip="15205"))
    assert r.status_code == 201, r.text
    assert [c["amount"] for c in r.json()["charges"] if c["code"] == "OVL"] == ["240.00"]


# --- density scale -----------------------------------------------------------

@pytest.mark.parametrize("floor, at_floor, just_under", [
    (50, "50", "55"), (35, "55", "60"), (30, "60", "65"), (22.5, "65", "70"),
    (15, "70", "85"), (12, "85", "92.5"), (10, "92.5", "100"), (8, "100", "125"),
    (6, "125", "175"), (4, "175", "250"), (2, "250", "300"), (1, "300", "400")])
def test_density_step(api, floor, at_floor, just_under):
    """48 cu ft, loaded to each step and then 0.1 lb lighter. Both show the same density
    to two decimals, but the scale is read unrounded, so the lighter one is a class up."""
    for weight, expected in [(48 * floor, at_floor), (48 * floor - 0.1, just_under)]:
        q = api.create_quote(quote_payload([item(1, weight, 48, 48, 36)])).json()
        assert q["ratedItems"] == [{"line": 1, "density": f"{floor:.2f}", "ratedClass": expected}]


# --- sign-in -----------------------------------------------------------------

def test_token_issued(api):
    r = api.get_token(*api.client)
    assert r.status_code == 200, r.text
    assert r.json()["access_token"]
    assert r.json()["token_type"] == "Bearer"
    assert r.json()["expires_in"] == 900


def test_token_wrong_secret(anon_api):
    r = anon_api.get_token(CLIENT_ID, "wrong")
    assert r.status_code == 401
    assert r.json()["error"] == "invalid_client"


def test_no_credentials(anon_api):
    assert_refused(anon_api.create_quote(quote_payload([STANDARD])), 401, "TOKEN_REQUIRED")


def test_no_credentials_on_retrieve(api, anon_api):
    made = api.create_quote(quote_payload([STANDARD])).json()
    assert_refused(anon_api.get_quote(made["quoteNumber"]), 401, "TOKEN_REQUIRED")


def test_bad_token(api):
    r = api.create_quote(quote_payload([STANDARD]), headers={"Authorization": "Bearer not-a-token"})
    assert_refused(r, 401, "TOKEN_REQUIRED")


def test_api_key_not_accepted_on_v3(api):
    r = api.create_quote(quote_payload([STANDARD]), headers={"X-API-Key": API_KEY})
    assert_refused(r, 401, "TOKEN_REQUIRED")


def test_v2_quotes_retired(api):
    assert api.create_quote_v2({}).status_code == 410
    assert api.get_quote_v2("Q04180221").status_code == 410


# --- response contract -------------------------------------------------------

def test_quote_number_format(api):
    q = api.create_quote(quote_payload([STANDARD])).json()
    assert re.fullmatch(rf"FQ{datetime.date.today():%y}-\d{{7}}", q["quoteNumber"])


def test_charges_order(api):
    """LHS and FSC first, then accessorials, then OVL."""
    q = api.create_quote(quote_payload([item(1, 690, 100, 30, 36)], accessorials=["NTF"])).json()
    assert [c["code"] for c in q["charges"]] == ["LHS", "FSC", "NTF", "OVL"]


def test_quote_good_for_15_days(api):
    before = datetime.date.today()
    q = api.create_quote(quote_payload([STANDARD])).json()
    after = datetime.date.today()           # differs from before only if midnight passed in between
    assert q["expirationDate"] in {(d + datetime.timedelta(days=15)).isoformat() for d in (before, after)}


def test_estimated_delivery(api):
    # Pittsburgh is two business days, so a Thursday pickup lands Monday
    q = api.create_quote(quote_payload([STANDARD], dest_zip="15205", ship_date=THURSDAY)).json()
    monday = datetime.date.fromisoformat(THURSDAY) + datetime.timedelta(days=4)
    assert q["estimatedDelivery"] == monday.isoformat()


def test_retrieve_quote(api):
    made = api.create_quote(quote_payload([STANDARD])).json()
    r = api.get_quote(made["quoteNumber"])
    assert r.status_code == 200
    assert r.json() == made


def test_retrieve_unknown_quote(api):
    assert_refused(api.get_quote("FQ00-0000000"), 404, "QUOTE_NOT_FOUND")


# --- validation --------------------------------------------------------------

@pytest.mark.parametrize("field", ["accountNumber", "shipDate", "origin", "destination", "items"])
def test_field_required(api, field):
    payload = quote_payload([STANDARD])
    del payload[field]
    assert_refused(api.create_quote(payload), 422, "FIELD_REQUIRED", field)


@pytest.mark.parametrize("field", ["handlingUnits", "weightLb"])
def test_line_field_required(api, field):
    line = dict(STANDARD)
    del line[field]
    assert_refused(api.create_quote(quote_payload([line])), 422, "FIELD_REQUIRED", f"items[0].{field}")


@pytest.mark.parametrize("field", ["lengthIn", "widthIn", "heightIn"])
def test_dimensions_required_on_every_line(api, field):
    missing, zero = dict(STANDARD), dict(STANDARD, **{field: 0})
    del missing[field]
    for line in (missing, zero):
        r = api.create_quote(quote_payload([STANDARD, line]))
        assert_refused(r, 422, "DIMENSIONS_REQUIRED", f"items[1].{field}")


def test_class_not_allowed(api):
    r = api.create_quote(quote_payload([dict(STANDARD, **{"class": "92.5"})]))
    assert_refused(r, 422, "FIELD_NOT_ALLOWED", "items[0].class")


def test_unknown_account(api):
    r = api.create_quote(dict(quote_payload([STANDARD]), accountNumber="9999999"))
    assert_refused(r, 422, "ACCOUNT_UNKNOWN")


def test_over_maximum_weight(api):
    """10,000 lb is already over. Q-033 prices 9,999."""
    r = api.create_quote(quote_payload([item(6, 10000, 48, 40, 60)], dest_zip="60632"))
    assert_refused(r, 422, "VOLUME_REFERRAL")


def test_over_maximum_weight_across_lines(api):
    r = api.create_quote(quote_payload([item(3, 5000, 48, 40, 60), item(3, 5000, 48, 40, 48)], dest_zip="60632"))
    assert_refused(r, 422, "VOLUME_REFERRAL")


def test_lane_not_served(api):
    r = api.create_quote(quote_payload([STANDARD], dest_zip="99501"))
    assert_refused(r, 422, "LANE_NOT_SERVED")


def test_unknown_accessorial(api):
    r = api.create_quote(quote_payload([STANDARD], accessorials=["XYZ"]))
    assert_refused(r, 422, "ACCESSORIAL_UNKNOWN")


def test_ship_date_in_past(api):
    r = api.create_quote(quote_payload([STANDARD], ship_date=PAST_DATE))
    assert_refused(r, 422, "SHIP_DATE_PAST")


@pytest.mark.parametrize("day", [SATURDAY, SUNDAY], ids=["saturday", "sunday"])
def test_ship_date_on_weekend(api, day):
    r = api.create_quote(quote_payload([STANDARD], ship_date=day))
    assert_refused(r, 422, "SHIP_DATE_NOT_BUSINESS_DAY")
```
