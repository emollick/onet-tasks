# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FIMF\_500-L\_QA\_tariff\_extract.xlsx

[Open the file](inputs/FIMF_500-L_QA_tariff_extract.xlsx) · Excel workbook, 13 KB

**Sheet: Rating steps**

| How a quote is rated |   |   |
|---|---|---|
| Tariff FIMF 500-L, QA extract. Effective September 28, 2026. Supersedes 500-K. |   |   |
| Step | Rule | Changed from 500-K? |
| 1 | Density of each line = weight / cubic feet. Cubic feet = L x W x H (in) x handling units / 1,728. Density is compared to the scale unrounded. | New |
| 2 | Class of each line comes from the Density scale sheet. | New |
| 3 | Weight break comes from total shipment weight. Each line = weight / 100 x its rate, rounded to the cent. Add the lines for gross linehaul. | No |
| 4 | Deficit weight: also price the shipment at the next higher break, with the missing pounds added as a separate line at the lowest class in the shipment. If that gross is lower, use it. One break up only; none above M5M. | No |
| 5 | Discount for QA account 0047115 is 62% of gross, rounded to the cent. Net linehaul = gross less discount. | No |
| 6 | Absolute minimum charge: net linehaul is never below \$109.00. | Was \$98.00 |
| 7 | Fuel surcharge = net linehaul x fuel percent, rounded to the cent. Accessorials carry no fuel. | Percent only |
| 8 | Add accessorials, plus overlength if it applies. Overlength is charged once per shipment, on the longest side of any line. | Amounts, overlength tiers |
| 9 | All rounding is half up. | Corrected, RQ-2188 |

**Sheet: Lanes**

| QA lanes |   |   |   |   |
|---|---|---|---|---|
| Tariff FIMF 500-L, QA extract. Effective September 28, 2026. Supersedes 500-K. |   |   |   |   |
| Lane | Origin ZIP3 | Destination ZIP3 | Destination | Transit, business days |
| TOL-COL | 436 | 432 | Columbus OH | 1 |
| TOL-CHI | 436 | 606 | Chicago IL | 1 |
| TOL-PIT | 436 | 152 | Pittsburgh PA | 2 |
| TOL-STL | 436 | 631 | St. Louis MO | 2 |

**Sheet: Rates**

| Gross linehaul rates, \$ per cwt, before discount |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Tariff FIMF 500-L, QA extract. Effective September 28, 2026. Supersedes 500-K. |   |   |   |   |   |   |
| Lane | Class | L5C<br>0-499 lb | M5C<br>500-999 | M1M<br>1,000-1,999 | M2M<br>2,000-4,999 | M5M<br>5,000-9,999 |
| TOL-COL | 50 | 73.51 | 59.69 | 46.61 | 38.01 | 29.55 |
| TOL-COL | 55 | 78.46 | 63.71 | 49.74 | 40.56 | 31.54 |
| TOL-COL | 60 | 83.41 | 67.73 | 52.88 | 43.12 | 33.53 |
| TOL-COL | 65 | 88.36 | 71.75 | 56.02 | 45.68 | 35.52 |
| TOL-COL | 70 | 94.01 | 76.34 | 59.6 | 48.6 | 37.79 |
| TOL-COL | 85 | 111.68 | 90.69 | 70.81 | 57.74 | 44.9 |
| TOL-COL | 92.5 | 126.53 | 102.74 | 80.22 | 65.41 | 50.86 |
| TOL-COL | 100 | 141.37 | 114.79 | 89.63 | 73.09 | 56.83 |
| TOL-COL | 125 | 175.3 | 142.34 | 111.14 | 90.63 | 70.47 |
| TOL-COL | 175 | 245.28 | 199.16 | 155.51 | 126.81 | 98.6 |
| TOL-COL | 250 | 347.77 | 282.39 | 220.49 | 179.8 | 139.8 |
| TOL-COL | 300 | 417.04 | 338.64 | 264.4 | 215.61 | 167.65 |
| TOL-COL | 400 | 555.58 | 451.13 | 352.24 | 287.24 | 223.34 |
| TOL-CHI | 50 | 87.84 | 70.8 | 55.25 | 45.85 | 36.1 |
| TOL-CHI | 55 | 93.75 | 75.56 | 58.97 | 48.94 | 38.53 |
| TOL-CHI | 60 | 99.66 | 80.33 | 62.69 | 52.02 | 40.96 |
| TOL-CHI | 65 | 105.58 | 85.09 | 66.41 | 55.11 | 43.39 |
| TOL-CHI | 70 | 112.33 | 90.54 | 70.66 | 58.64 | 46.17 |
| TOL-CHI | 85 | 133.45 | 107.56 | 83.94 | 69.66 | 54.85 |
| TOL-CHI | 92.5 | 151.18 | 121.85 | 95.09 | 78.92 | 62.14 |
| TOL-CHI | 100 | 168.92 | 136.15 | 106.25 | 88.18 | 69.43 |
| TOL-CHI | 125 | 209.46 | 168.83 | 131.75 | 109.34 | 86.09 |
| TOL-CHI | 175 | 293.08 | 236.22 | 184.34 | 152.99 | 120.45 |
| TOL-CHI | 250 | 415.54 | 334.93 | 261.38 | 216.91 | 170.79 |
| TOL-CHI | 300 | 498.31 | 401.64 | 313.44 | 260.12 | 204.81 |
| TOL-CHI | 400 | 663.86 | 535.07 | 417.57 | 346.53 | 272.84 |
| TOL-PIT | 50 | 90.72 | 73.39 | 57.79 | 47.08 | 36.92 |
| TOL-PIT | 55 | 96.83 | 78.33 | 61.68 | 50.25 | 39.41 |
| TOL-PIT | 60 | 102.93 | 83.27 | 65.57 | 53.42 | 41.89 |
| TOL-PIT | 65 | 109.04 | 88.21 | 69.46 | 56.59 | 44.38 |
| TOL-PIT | 70 | 116.02 | 93.86 | 73.9 | 60.21 | 47.22 |
| TOL-PIT | 85 | 137.82 | 111.5 | 87.79 | 71.53 | 56.09 |
| TOL-PIT | 92.5 | 156.14 | 126.32 | 99.46 | 81.04 | 63.55 |
| TOL-PIT | 100 | 174.46 | 141.14 | 111.13 | 90.54 | 71.01 |
| TOL-PIT | 125 | 216.33 | 175.01 | 137.8 | 112.28 | 88.05 |
| TOL-PIT | 175 | 302.69 | 244.87 | 192.81 | 157.1 | 123.19 |
| TOL-PIT | 250 | 429.17 | 347.2 | 273.38 | 222.74 | 174.67 |
| TOL-PIT | 300 | 514.66 | 416.36 | 327.84 | 267.11 | 209.47 |
| TOL-PIT | 400 | 685.63 | 554.67 | 436.74 | 355.84 | 279.05 |
| TOL-STL | 50 | 105.65 | 84.84 | 67.83 | 55.57 | 43.95 |
| TOL-STL | 55 | 112.76 | 90.55 | 72.4 | 59.31 | 46.91 |
| TOL-STL | 60 | 119.88 | 96.26 | 76.96 | 63.05 | 49.87 |
| TOL-STL | 65 | 126.99 | 101.97 | 81.53 | 66.8 | 52.83 |
| TOL-STL | 70 | 135.11 | 108.5 | 86.74 | 71.07 | 56.21 |
| TOL-STL | 85 | 160.51 | 128.89 | 103.05 | 84.43 | 66.77 |
| TOL-STL | 92.5 | 181.85 | 146.02 | 116.75 | 95.65 | 75.65 |
| TOL-STL | 100 | 203.18 | 163.15 | 130.44 | 106.87 | 84.52 |
| TOL-STL | 125 | 251.94 | 202.31 | 161.75 | 132.52 | 104.81 |
| TOL-STL | 175 | 352.52 | 283.07 | 226.32 | 185.42 | 146.65 |
| TOL-STL | 250 | 499.82 | 401.36 | 320.89 | 262.91 | 207.93 |
| TOL-STL | 300 | 599.38 | 481.3 | 384.8 | 315.27 | 249.34 |
| TOL-STL | 400 | 798.5 | 641.19 | 512.64 | 420.01 | 332.17 |

**Sheet: Density scale**

| Density to class |   |   |
|---|---|---|
| Tariff FIMF 500-L, QA extract. Effective September 28, 2026. Supersedes 500-K. |   |   |
| At least, lb per cu ft | Less than, lb per cu ft | Class |
| 50 | and up | 50 |
| 35 | 50 | 55 |
| 30 | 35 | 60 |
| 22.5 | 30 | 65 |
| 15 | 22.5 | 70 |
| 12 | 15 | 85 |
| 10 | 12 | 92.5 |
| 8 | 10 | 100 |
| 6 | 8 | 125 |
| 4 | 6 | 175 |
| 2 | 4 | 250 |
| 1 | 2 | 300 |
| 0 | 1 | 400 |

**Sheet: Accessorials**

| Accessorial charges |   |   |   |   |
|---|---|---|---|---|
| Tariff FIMF 500-L, QA extract. Effective September 28, 2026. Supersedes 500-K. |   |   |   |   |
| Code | Service | 500-K | 500-L | Note |
| LGD | Liftgate, delivery | 109 | 118 |   |
| RES | Residential delivery | 97 | 104 |   |
| INS | Inside delivery | 91 | 96.5 |   |
| LAD | Limited access delivery | 124 | 132 |   |
| NTF | Notify before delivery | 35 | 38 |   |
| OVL | Overlength, longest side 96 in to under 144 in | none | 125 | Added by the service, never sent in the request |
| OVL | Overlength, longest side 144 in and over | 165 | 240 | Added by the service, never sent in the request |

**Sheet: Fuel**

| LTL fuel surcharge table |   |   |   |
|---|---|---|---|
| Tariff FIMF 500-L, QA extract. Effective September 28, 2026. Supersedes 500-K. |   |   |   |
| Index from, \$/gal | Index to, \$/gal | Surcharge | Note |
| 3.55 | 3.599 | 0.26 |   |
| 3.6 | 3.649 | 0.265 |   |
| 3.65 | 3.699 | 0.27 |   |
| 3.7 | 3.749 | 0.275 |   |
| 3.75 | 3.799 | 0.28 |   |
| 3.8 | 3.849 | 0.285 | QA and local build are pinned here, index 3.819 |
| 3.85 | 3.899 | 0.29 |   |
| 3.9 | 3.949 | 0.295 |   |
| 3.95 | 3.999 | 0.3 |   |
| 4 | 4.049 | 0.305 |   |

## Release\_26.9\_notes.docx

[Open the file](inputs/Release_26.9_notes.docx) · Word document, 39 KB

Fort Industry Motor Freight, Toledo, OH. Pricing Platform

| **Item**    | **Detail**                                                              |
|-------------|-------------------------------------------------------------------------|
| Build       | 26.9.0 (b412)                                                           |
| Prepared by | Elijah Santos, Pricing Platform. Tariff content by Ann Salazar, Pricing |
| Issued      | September 10, 2026, updated September 14                                |
| In QA since | Monday, September 14, 2026                                              |
| Production  | Sunday, September 27, 2026, tariff live Monday, September 28            |
| Replaces    | 26.6.2                                                                  |

#### 1. What this release does

Quotes are now rated by density instead of the class the customer types in, on the new 500-L tariff. The quote endpoints move to v3 with token sign-in and a new response layout. Pickups stay on v2 with one rule change.

#### 2. Changes

| **Ticket** | **Area**       | **Change**                                                                                                                                                                                                                                             |
|------------|----------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| RQ-2101    | Quotes         | Create and retrieve move to /v3/quotes. Every /v2/quotes call now returns 410.                                                                                                                                                                         |
| RQ-2102    | Sign-in        | v3 takes a bearer token from POST /oauth/token (client credentials, good for 15 minutes). The X-API-Key header is not accepted on v3. No token, or an expired one, returns 401.                                                                        |
| RQ-2115    | Density rating | Class is worked out from weight and dimensions on the 13-step density scale and returned as ratedClass. Length, width and height are required on every line. A request that still sends a class is refused. Request fields are renamed, see section 3. |
| RQ-2120    | Tariff         | 500-L replaces 500-K: linehaul rates, accessorial amounts, and the absolute minimum charge, \$98.00 to \$109.00. Spot rates stop at 9,999 lb, so the M10M break is gone.                                                                               |
| RQ-2121    | Fuel           | New fuel table. The QA index is pinned at \$3.819, which gives 28.50%. It was 27.25% in 26.6.                                                                                                                                                          |
| RQ-2126    | Overlength     | OVL now starts at 96 in and has two tiers: 96 in to under 144 in, and 144 in and over. It was one charge from 144 in. The service still adds it by itself.                                                                                             |
| RQ-2131    | Weight limit   | 10,000 lb and over is refused with VOLUME_REFERRAL. The limit was 19,999 lb.                                                                                                                                                                           |
| RQ-2134    | Quote response | Amounts are strings inside a charges list, with a total object. New quote number format, FQ, two-digit year, hyphen, seven digits. Quotes are good for 15 calendar days, down from 30.                                                                 |
| RQ-2140    | Quote errors   | v3 returns 422 with an errors list in place of 400 with one error string. Codes are in section 4.                                                                                                                                                      |
| RQ-2147    | Pickups        | Ready-to-close window must be at least 2 hours. It was 1 hour. The message now reads "pickup window must be at least 120 minutes".                                                                                                                     |

#### 3. Quote field names, v2 to v3

| **v2**                          | **v3**                                     | **Note**                                          |
|---------------------------------|--------------------------------------------|---------------------------------------------------|
| acct                            | accountNumber                              |                                                   |
| shipDate                        | shipDate                                   | Unchanged. Today or later, Monday to Friday       |
| originZip                       | origin.postalCode                          |                                                   |
| destZip                         | destination.postalCode                     |                                                   |
| items\[\].pieces                | items\[\].handlingUnits                    |                                                   |
| items\[\].weight                | items\[\].weightLb                         | Total for the line, as before                     |
| items\[\].length, width, height | items\[\].lengthIn, widthIn, heightIn      | Per handling unit. Were optional, now required    |
| items\[\].class                 | (removed)                                  | Sending it returns FIELD_NOT_ALLOWED              |
| accessorials                    | accessorials                               | Same codes as before                              |
| linehaul                        | charges\[\], code LHS                      | Net linehaul, after discount and minimum          |
| fuelSurcharge                   | charges\[\], code FSC                      |                                                   |
| accessorialTotal                | (removed)                                  | Each accessorial has its own entry in charges\[\] |
| totalCharge                     | total.amount                               | String, with total.currency                       |
| estDelivery                     | estimatedDelivery                          |                                                   |
| (new)                           | ratedItems\[\], weightBreak, deficitWeight | How the quote was rated                           |

#### 4. Quote error codes

| **Status** | **Code**                   | **When**                                  |
|------------|----------------------------|-------------------------------------------|
| 401        | TOKEN_REQUIRED             | Token missing, wrong or expired           |
| 404        | QUOTE_NOT_FOUND            | Retrieve with an unknown number           |
| 422        | FIELD_REQUIRED             | A required field is missing or unreadable |
| 422        | DIMENSIONS_REQUIRED        | Length, width or height missing or zero   |
| 422        | FIELD_NOT_ALLOWED          | Class sent on a line                      |
| 422        | ACCOUNT_UNKNOWN            | Account number not on file                |
| 422        | LANE_NOT_SERVED            | No direct service between the two ZIP3s   |
| 422        | ACCESSORIAL_UNKNOWN        | Code not on the tariff                    |
| 422        | SHIP_DATE_PAST             | Before today                              |
| 422        | SHIP_DATE_NOT_BUSINESS_DAY | Saturday or Sunday                        |
| 422        | VOLUME_REFERRAL            | 10,000 lb and over                        |

#### 5. Not changed

- Pickup address (/v2/pickups), X-API-Key sign-in on pickups, field names, confirmation number format and statuses. Pickup errors are still 400 with one error string.

- Weight breaks up to M5M, the deficit weight rule, and the 62% discount on QA account 0047115.

- Lanes and transit days.

- Accessorial codes.

#### 6. Fixed defects

| **Defect** | **Summary**                                                                                              | **Status**                                  |
|------------|----------------------------------------------------------------------------------------------------------|---------------------------------------------|
| RQ-2188    | Fuel surcharge one cent low when the amount falls exactly on a half cent. Seen on minimum-charge quotes. | Fixed in 26.9, confirmed in QA September 14 |
| RQ-2203    | Quote search screen loses the ZIP filter on page 2. Customer portal only.                                | Fixed in 26.9                               |

#### 7. Known issues carried forward

| **Defect** | **Summary**                                                               | **Target** |
|------------|---------------------------------------------------------------------------|------------|
| RQ-2240    | Cancelling a pickup that is already cancelled returns 200. Should be 409. | 26.11      |
| RQ-2251    | Notify phone number is cut to 10 digits on the terminal printout.         | 26.11      |

#### 8. Local build

quote_service_26_9_local.py runs this release on one machine: python quote_service_26_9_local.py, then http://127.0.0.1:8099. It uses the same tariff extract and fuel pin as QA. Like QA, it knows weekends but carries no holidays. Sign-in for both:

| **Use**            | **Value**       |
|--------------------|-----------------|
| Pickups, X-API-Key | qa-key-0047115  |
| v3 client_id       | qa-regression   |
| v3 client_secret   | local-only-26-9 |

Field-level detail is in rate_quote_api_26_9.yaml. Rates, density scale, accessorials and the fuel table are in FIMF_500-L_QA_tariff_extract.xlsx.

## conftest.py

[Open the file](inputs/conftest.py) · Python code, 3 KB

```
"""
Rate Quote & Pickup API - nightly regression
Shared fixtures and request builders.

Run from this folder:
    pytest -q
    RATEQUOTE_URL=http://... pytest -q        (point at another environment)

History
  2025-03-04  D. Flores   first cut, quotes only
  2025-10-21  D. Flores   pickups added
  2026-02-17  K. Carter   quote_cases.csv split out of test_quotes.py
  2026-06-11  K. Carter   re-baselined for 26.6, tariff 500-K, fuel 27.25%
"""
import csv
import os
from pathlib import Path

import pytest
import requests

BASE_URL = os.environ.get("RATEQUOTE_URL", "http://127.0.0.1:8099")
API_KEY = os.environ.get("RATEQUOTE_API_KEY", "qa-key-0047115")
ACCT = "0047115"
ORIGIN_ZIP = "43612"
SHIP_DATE = "2026-09-09"          # bump when it goes stale
CASES_FILE = Path(__file__).with_name("quote_cases.csv")


class Api:
    """Thin wrapper so the tests read in terms of the service, not HTTP."""

    def __init__(self, base_url, api_key=None):
        self.base = base_url
        self.http = requests.Session()
        if api_key:
            self.http.headers["X-API-Key"] = api_key

    def create_quote(self, payload):
        return self.http.post(f"{self.base}/v2/quotes", json=payload, timeout=10)

    def get_quote(self, number):
        return self.http.get(f"{self.base}/v2/quotes/{number}", timeout=10)

    def create_pickup(self, payload):
        return self.http.post(f"{self.base}/v2/pickups", json=payload, timeout=10)

    def get_pickup(self, confirmation):
        return self.http.get(f"{self.base}/v2/pickups/{confirmation}", timeout=10)

    def cancel_pickup(self, confirmation):
        return self.http.post(f"{self.base}/v2/pickups/{confirmation}/cancel", timeout=10)


@pytest.fixture(scope="session")
def api():
    return Api(BASE_URL, API_KEY)


@pytest.fixture(scope="session")
def anon_api():
    """No credentials at all."""
    return Api(BASE_URL)


def item(pieces, weight, length, width, height, cls):
    return {"pieces": int(pieces), "weight": int(weight), "length": int(length),
            "width": int(width), "height": int(height), "class": cls}


def quote_payload(items, dest_zip="43207", origin_zip=ORIGIN_ZIP, accessorials=(), ship_date=SHIP_DATE):
    return {"acct": ACCT, "shipDate": ship_date, "originZip": origin_zip, "destZip": dest_zip,
            "items": items, "accessorials": list(accessorials)}


def pickup_payload(**changes):
    body = {"acct": ACCT, "pickupDate": "2026-09-10", "readyTime": "13:00", "closeTime": "16:00",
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

[Open the file](inputs/quote_cases.csv) · CSV table, 3 KB

| case\_id | description | origin\_zip | dest\_zip | pieces | weight | length | width | height | class | accessorials | exp\_linehaul | exp\_fuel | exp\_accessorial | exp\_total | exp\_transit |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Q-001 | Standard pallet, class 70 | 43612 | 43207 | 1 | 610 | 48 | 40 | 52 | 70 |   | 167.08 | 45.53 | 0.00 | 212.61 | 1 |
| Q-002 | Two pallets, class 85 | 43612 | 43207 | 2 | 760 | 48 | 40 | 48 | 85 |   | 247.30 | 67.39 | 0.00 | 314.69 | 1 |
| Q-003 | Minimum charge, short haul | 43612 | 43207 | 1 | 150 | 36 | 24 | 18 | 70 |   | 98.00 | 26.71 | 0.00 | 124.71 | 1 |
| Q-004 | Dense freight, class 50 | 43612 | 60632 | 2 | 3600 | 48 | 40 | 28 | 50 |   | 592.34 | 161.41 | 0.00 | 753.75 | 1 |
| Q-005 | Dense freight, class 55 | 43612 | 60632 | 3 | 3900 | 48 | 40 | 30 | 55 |   | 684.83 | 186.62 | 0.00 | 871.45 | 1 |
| Q-006 | Machined parts, class 60 | 43612 | 15205 | 1 | 1180 | 48 | 40 | 32 | 60 |   | 277.61 | 75.65 | 0.00 | 353.26 | 2 |
| Q-007 | Bagged resin, class 60 | 43612 | 63115 | 4 | 6200 | 48 | 40 | 44 | 60 |   | 1109.44 | 302.32 | 0.00 | 1411.76 | 2 |
| Q-008 | Liftgate delivery | 43612 | 60632 | 1 | 720 | 48 | 40 | 60 | 85 | LGD | 277.89 | 75.73 | 109.00 | 462.62 | 1 |
| Q-009 | Residential with liftgate | 43612 | 15205 | 1 | 385 | 48 | 40 | 62 | 100 | RES\|LGD | 241.01 | 65.68 | 206.00 | 512.69 | 2 |
| Q-010 | Inside delivery | 43612 | 63115 | 1 | 540 | 48 | 48 | 50 | 92.5 | INS | 282.95 | 77.10 | 91.00 | 451.05 | 2 |
| Q-011 | Limited access with notify | 43612 | 60632 | 2 | 1240 | 48 | 40 | 66 | 85 | LAD\|NTF | 373.47 | 101.77 | 159.00 | 634.24 | 1 |
| Q-012 | Light freight, class 175 | 43612 | 15205 | 2 | 560 | 48 | 48 | 72 | 175 |   | 492.06 | 134.09 | 0.00 | 626.15 | 2 |
| Q-013 | Light freight, class 250 | 43612 | 63115 | 1 | 262 | 60 | 48 | 84 | 250 |   | 469.90 | 128.05 | 0.00 | 597.95 | 2 |
| Q-014 | M10M break, truckload-lite | 43612 | 60632 | 8 | 12400 | 48 | 40 | 50 | 65 |   | 1621.87 | 441.96 | 0.00 | 2063.83 | 1 |
| Q-015 | Deficit weight into M5C | 43612 | 63115 | 1 | 455 | 48 | 40 | 48 | 85 |   | 231.25 | 63.02 | 0.00 | 294.27 | 2 |
| Q-016 | Deficit weight into M1M | 43612 | 15205 | 2 | 905 | 48 | 40 | 46 | 100 |   | 398.77 | 108.66 | 0.00 | 507.43 | 2 |
| Q-017 | Minimum charge with notify | 43612 | 43207 | 1 | 95 | 40 | 32 | 24 | 77.5 | NTF | 98.00 | 26.71 | 35.00 | 159.71 | 1 |
| Q-018 | Deficit weight into M2M | 43612 | 43207 | 3 | 1840 | 48 | 40 | 54 | 70 |   | 348.84 | 95.06 | 0.00 | 443.90 | 1 |
| Q-019 | Long crate 100 in, no overlength | 43612 | 15205 | 1 | 690 | 100 | 30 | 36 | 85 |   | 276.07 | 75.23 | 0.00 | 351.30 | 2 |
| Q-020 | Overlength 150 in, OVL applies | 43612 | 60632 | 1 | 1325 | 150 | 28 | 30 | 70 |   | 335.94 | 91.54 | 165.00 | 592.48 | 1 |
| Q-021 | Exactly 500 lb, M5C not L5C | 43612 | 60632 | 1 | 500 | 48 | 40 | 48 | 100 |   | 244.26 | 66.56 | 0.00 | 310.82 | 1 |
| Q-022 | Exactly 1,000 lb, M1M not M5C | 43612 | 63115 | 2 | 1000 | 48 | 40 | 45 | 92.5 |   | 418.91 | 114.15 | 0.00 | 533.06 | 2 |
| Q-023 | Exactly 2,000 lb, M2M not M1M | 43612 | 15205 | 3 | 2000 | 48 | 40 | 56 | 85 |   | 513.38 | 139.90 | 0.00 | 653.28 | 2 |
| Q-024 | Exactly 5,000 lb, M5M not M2M | 43612 | 43207 | 5 | 5000 | 48 | 40 | 60 | 70 |   | 678.11 | 184.78 | 0.00 | 862.89 | 1 |
| Q-025 | Foam board, very light | 43612 | 43207 | 2 | 210 | 96 | 48 | 60 | 300 | RES | 314.26 | 85.64 | 97.00 | 496.90 | 1 |
| Q-026 | Empty totes returning, class 400 | 43612 | 60632 | 2 | 88 | 48 | 48 | 90 | 400 |   | 209.63 | 57.12 | 0.00 | 266.75 | 1 |

… (more columns in the original file)

## quote\_service\_26\_9\_local.py

[Open the file](inputs/quote_service_26_9_local.py) · Python code, 16 KB

```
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
```

## rate\_quote\_api\_26\_9.yaml

[Open the file](inputs/rate_quote_api_26_9.yaml) · YAML, 10 KB

```
openapi: 3.0.3
info:
  title: Rate Quote & Pickup API
  version: 26.9.0
  description: |
    Fort Industry Motor Freight, Pricing Platform.
    v3 quotes (bearer token) and v2 pickups (X-API-Key).
    v2 quotes were retired in 26.9 and return 410.
  contact:
    name: Elijah Santos
    email: elijah.santos@fortindustryfreight.com
servers:
  - url: http://127.0.0.1:8099
    description: Local build
  - url: https://qa-api.fortindustryfreight.com
    description: QA

paths:
  /oauth/token:
    post:
      summary: Get a bearer token for v3
      security: []
      requestBody:
        required: true
        content:
          application/x-www-form-urlencoded:
            schema:
              type: object
              required: [grant_type, client_id, client_secret]
              properties:
                grant_type: {type: string, enum: [client_credentials]}
                client_id: {type: string}
                client_secret: {type: string}
      responses:
        "200":
          description: Token issued
          content:
            application/json:
              schema:
                type: object
                required: [access_token, token_type, expires_in]
                properties:
                  access_token: {type: string}
                  token_type: {type: string, enum: [Bearer]}
                  expires_in: {type: integer, example: 900, description: "Seconds"}
        "401": {description: 'Client not recognized. Body is {"error": "invalid_client"}'}

  /v3/quotes:
    post:
      summary: Create a quote
      security: [{bearer: []}]
      requestBody:
        required: true
        content:
          application/json:
            schema: {$ref: "#/components/schemas/QuoteRequest"}
            example:
              accountNumber: "0047115"
              shipDate: "2026-09-29"
              origin: {postalCode: "43612"}
              destination: {postalCode: "43207"}
              items:
                - {handlingUnits: 2, weightLb: 900, lengthIn: 48, widthIn: 48, heightIn: 42}
              accessorials: [NTF]
      responses:
        "201":
          description: Quote created
          content:
            application/json:
              schema: {$ref: "#/components/schemas/Quote"}
              example:
                quoteNumber: FQ26-4180197
                ratedItems:
                  - {line: 1, density: "8.04", ratedClass: "100"}
                weightBreak: M1M
                deficitWeight: 100
                charges:
                  - {code: LHS, amount: "340.59"}
                  - {code: FSC, amount: "97.07"}
                  - {code: NTF, amount: "38.00"}
                total: {amount: "475.66", currency: USD}
                transitDays: 1
                estimatedDelivery: "2026-09-30"
                expirationDate: "2026-09-30"
        "401": {$ref: "#/components/responses/V3Error"}
        "422": {$ref: "#/components/responses/V3Error"}

  /v3/quotes/{quoteNumber}:
    get:
      summary: Retrieve a quote
      security: [{bearer: []}]
      parameters:
        - {name: quoteNumber, in: path, required: true, schema: {type: string}}
      responses:
        "200":
          description: The quote exactly as it was created
          content:
            application/json:
              schema: {$ref: "#/components/schemas/Quote"}
        "401": {$ref: "#/components/responses/V3Error"}
        "404": {$ref: "#/components/responses/V3Error"}

  /v2/quotes:
    post:
      summary: Retired in 26.9
      deprecated: true
      security: []
      responses:
        "410": {description: "Retired. Use /v3/quotes. GET /v2/quotes/{number} answers the same way."}

  /v2/pickups:
    post:
      summary: Request a pickup
      security: [{apiKey: []}]
      requestBody:
        required: true
        content:
          application/json:
            schema: {$ref: "#/components/schemas/PickupRequest"}
      responses:
        "201":
          description: Pickup booked
          content:
            application/json:
              schema: {$ref: "#/components/schemas/Pickup"}
        "400": {$ref: "#/components/responses/V2Error"}
        "401": {$ref: "#/components/responses/V2Error"}

  /v2/pickups/{confirmation}:
    get:
      summary: Read a pickup back
      security: [{apiKey: []}]
      parameters:
        - {name: confirmation, in: path, required: true, schema: {type: string}}
      responses:
        "200":
          description: The pickup
          content:
            application/json:
              schema: {$ref: "#/components/schemas/Pickup"}
        "404": {$ref: "#/components/responses/V2Error"}

  /v2/pickups/{confirmation}/cancel:
    post:
      summary: Cancel a pickup
      security: [{apiKey: []}]
      parameters:
        - {name: confirmation, in: path, required: true, schema: {type: string}}
      responses:
        "200":
          description: Cancelled
          content:
            application/json:
              schema: {$ref: "#/components/schemas/Pickup"}
        "409":
          description: Already cancelled. Not working yet, see RQ-2240.

components:
  securitySchemes:
    bearer: {type: http, scheme: bearer}
    apiKey: {type: apiKey, in: header, name: X-API-Key}

  responses:
    V3Error:
      description: v3 error
      content:
        application/json:
          schema:
            type: object
            required: [errors]
            properties:
              errors:
                type: array
                minItems: 1
                items:
                  type: object
                  required: [code, field, message]
                  properties:
                    code:
                      type: string
                      enum: [TOKEN_REQUIRED, QUOTE_NOT_FOUND, FIELD_REQUIRED, DIMENSIONS_REQUIRED,
                             FIELD_NOT_ALLOWED, ACCOUNT_UNKNOWN, LANE_NOT_SERVED, ACCESSORIAL_UNKNOWN,
                             SHIP_DATE_PAST, SHIP_DATE_NOT_BUSINESS_DAY, VOLUME_REFERRAL]
                    field: {type: string, nullable: true, example: "items[0].heightIn"}
                    message: {type: string, description: "Wording may change. Rely on code."}
    V2Error:
      description: v2 error
      content:
        application/json:
          schema:
            type: object
            required: [error]
            properties:
              error: {type: string, example: pickup window must be at least 120 minutes}

  schemas:
    QuoteRequest:
      type: object
      required: [accountNumber, shipDate, origin, destination, items]
      properties:
        accountNumber: {type: string}
        shipDate: {type: string, format: date, description: "Today or later, Monday to Friday"}
        origin: {$ref: "#/components/schemas/Place"}
        destination: {$ref: "#/components/schemas/Place"}
        items:
          type: array
          minItems: 1
          items:
            type: object
            additionalProperties: false
            required: [handlingUnits, weightLb, lengthIn, widthIn, heightIn]
            properties:
              handlingUnits: {type: integer, minimum: 1}
              weightLb: {type: number, description: "Total weight of the line"}
              lengthIn: {type: number, description: "Per handling unit"}
              widthIn: {type: number}
              heightIn: {type: number}
        accessorials:
          type: array
          items: {type: string, enum: [LGD, RES, INS, LAD, NTF]}

    Place:
      type: object
      required: [postalCode]
      properties:
        postalCode: {type: string, pattern: '^\d{5}$'}

    Quote:
      type: object
      required: [quoteNumber, ratedItems, weightBreak, deficitWeight, charges, total,
                 transitDays, estimatedDelivery, expirationDate]
      properties:
        quoteNumber: {type: string, pattern: '^FQ\d{2}-\d{7}$'}
        ratedItems:
          type: array
          description: One entry per request line, same order
          items:
            type: object
            required: [line, density, ratedClass]
            properties:
              line: {type: integer}
              density: {type: string, description: "lb per cu ft, shown to 2 decimals"}
              ratedClass: {type: string, enum: ["50", "55", "60", "65", "70", "85", "92.5", "100", "125", "175", "250", "300", "400"]}
        weightBreak: {type: string, enum: [L5C, M5C, M1M, M2M, M5M], description: "The break the price came from. The higher one when deficit weight applies"}
        deficitWeight: {type: integer, description: "Pounds added to reach the break. 0 when none"}
        charges:
          type: array
          description: LHS and FSC always, then each accessorial, then OVL if it applies
          items:
            type: object
            required: [code, amount]
            properties:
              code: {type: string, enum: [LHS, FSC, LGD, RES, INS, LAD, NTF, OVL]}
              amount: {type: string, pattern: '^\d+\.\d{2}$'}
        total:
          type: object
          required: [amount, currency]
          properties:
            amount: {type: string, pattern: '^\d+\.\d{2}$'}
            currency: {type: string, enum: [USD]}
        transitDays: {type: integer, description: "Business days"}
        estimatedDelivery: {type: string, format: date, description: "shipDate plus transitDays, Monday to Friday"}
        expirationDate: {type: string, format: date, description: "15 calendar days after the quote is created"}

    PickupRequest:
      type: object
      required: [acct, pickupDate, readyTime, closeTime, originZip, pieces, weight]
      properties:
        acct: {type: string}
        pickupDate: {type: string, format: date, description: "Today or later, Monday to Friday"}
        readyTime: {type: string, example: "13:00"}
        closeTime: {type: string, example: "16:00", description: "At least 120 minutes after readyTime"}
        originZip: {type: string}
        pieces: {type: integer}
        weight: {type: number}
        quoteNumber: {type: string, description: "Optional. Must be a quote on file"}
        contactName: {type: string}
        contactPhone: {type: string}

    Pickup:
      type: object
      required: [confirmation, status, pickupDate, terminal]
      properties:
        confirmation: {type: string, pattern: '^P\d{7}$'}
        status: {type: string, enum: [SCHEDULED, CANCELLED]}
        pickupDate: {type: string, format: date}
        readyTime: {type: string}
        closeTime: {type: string}
        quoteNumber: {type: string, nullable: true}
        terminal: {type: string}
```

## test\_pickups.py

[Open the file](inputs/test_pickups.py) · Python code, 2 KB

```
"""Pickup requests: book, read back, cancel, and the date and window rules."""
import re

import pytest

from conftest import item, pickup_payload, quote_payload


def test_book_pickup(api):
    r = api.create_pickup(pickup_payload())
    assert r.status_code == 201, r.text
    p = r.json()
    assert re.fullmatch(r"P\d{7}", p["confirmation"])
    assert p["status"] == "SCHEDULED"
    assert p["pickupDate"] == "2026-09-10"
    assert p["terminal"] == "TOL"


def test_book_pickup_from_quote(api):
    quote = api.create_quote(quote_payload([item(2, 1240, 48, 40, 66, "85")], dest_zip="60632")).json()
    r = api.create_pickup(pickup_payload(quoteNumber=quote["quoteNumber"]))
    assert r.status_code == 201, r.text
    assert r.json()["quoteNumber"] == quote["quoteNumber"]


def test_unknown_quote_number(api):
    r = api.create_pickup(pickup_payload(quoteNumber="Q00000000"))
    assert r.status_code == 400
    assert r.json()["error"] == "quoteNumber not found"


def test_read_back(api):
    made = api.create_pickup(pickup_payload()).json()
    r = api.get_pickup(made["confirmation"])
    assert r.status_code == 200
    assert r.json() == made


def test_window_exactly_one_hour(api):
    r = api.create_pickup(pickup_payload(readyTime="14:00", closeTime="15:00"))
    assert r.status_code == 201, r.text


def test_window_under_one_hour(api):
    r = api.create_pickup(pickup_payload(readyTime="14:00", closeTime="14:59"))
    assert r.status_code == 400
    assert r.json()["error"] == "pickup window must be at least 60 minutes"


def test_saturday_refused(api):
    r = api.create_pickup(pickup_payload(pickupDate="2026-09-12"))
    assert r.status_code == 400
    assert r.json()["error"] == "pickupDate must be a business day"


def test_past_date_refused(api):
    r = api.create_pickup(pickup_payload(pickupDate="2026-01-05"))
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


@pytest.mark.skip(reason="RQ-2240 second cancel returns 200, should be 409")
def test_cancel_twice_refused(api):
    made = api.create_pickup(pickup_payload()).json()
    api.cancel_pickup(made["confirmation"])
    assert api.cancel_pickup(made["confirmation"]).status_code == 409
```

## test\_quotes.py

[Open the file](inputs/test_quotes.py) · Python code, 4 KB

```
"""Quotes: priced cases from quote_cases.csv, then contract and validation checks."""
import datetime
import re

import pytest

from conftest import item, load_cases, quote_payload

STANDARD = item(1, 610, 48, 40, 52, "70")


def money(x):
    return pytest.approx(float(x), abs=0.001)


# --- priced cases ------------------------------------------------------------

@pytest.mark.parametrize("case", load_cases())
def test_priced_case(api, case):
    accessorials = [a for a in case["accessorials"].split("|") if a]
    payload = quote_payload(
        [item(case["pieces"], case["weight"], case["length"], case["width"], case["height"], case["class"])],
        dest_zip=case["dest_zip"], origin_zip=case["origin_zip"], accessorials=accessorials)
    r = api.create_quote(payload)
    assert r.status_code == 201, r.text
    q = r.json()
    assert q["linehaul"] == money(case["exp_linehaul"])
    assert q["fuelSurcharge"] == money(case["exp_fuel"])
    assert q["accessorialTotal"] == money(case["exp_accessorial"])
    assert q["totalCharge"] == money(case["exp_total"])
    assert q["transitDays"] == int(case["exp_transit"])


def test_two_classes_one_shipment(api):
    """Weight break goes by shipment weight, each line rates at its own class."""
    r = api.create_quote(quote_payload(
        [item(1, 480, 48, 40, 48, "85"), item(2, 710, 48, 40, 54, "125")],
        dest_zip="15205", accessorials=["LGD"]))
    assert r.status_code == 201, r.text
    q = r.json()
    assert q["linehaul"] == money("502.30")
    assert q["fuelSurcharge"] == money("136.88")
    assert q["totalCharge"] == money("748.18")


def test_two_classes_deficit_weight(api):
    """910 lb rates as 1,000. The 90 lb deficit goes at the lower of the two classes."""
    r = api.create_quote(quote_payload(
        [item(1, 620, 48, 40, 36, "70"), item(1, 290, 48, 40, 60, "150")], dest_zip="60632"))
    assert r.status_code == 201, r.text
    q = r.json()
    assert q["linehaul"] == money("343.65")
    assert q["fuelSurcharge"] == money("93.64")
    assert q["totalCharge"] == money("437.29")


# --- response contract -------------------------------------------------------

def test_quote_number_format(api):
    q = api.create_quote(quote_payload([STANDARD])).json()
    assert re.fullmatch(r"Q\d{8}", q["quoteNumber"])


def test_quote_good_for_30_days(api):
    q = api.create_quote(quote_payload([STANDARD])).json()
    assert q["expirationDate"] == (datetime.date.today() + datetime.timedelta(days=30)).isoformat()


def test_estimated_delivery(api):
    # Pittsburgh is two business days, so a Thursday pickup lands Monday
    q = api.create_quote(quote_payload([STANDARD], dest_zip="15205", ship_date="2026-09-10")).json()
    assert q["estDelivery"] == "2026-09-14"


def test_retrieve_quote(api):
    made = api.create_quote(quote_payload([STANDARD])).json()
    r = api.get_quote(made["quoteNumber"])
    assert r.status_code == 200
    assert r.json() == made


# --- validation --------------------------------------------------------------

def test_no_credentials(anon_api):
    r = anon_api.create_quote(quote_payload([STANDARD]))
    assert r.status_code == 401


def test_class_required(api):
    line = dict(STANDARD)
    del line["class"]
    r = api.create_quote(quote_payload([line]))
    assert r.status_code == 400
    assert r.json()["error"] == "class is required"


def test_class_not_in_nmfc_list(api):
    r = api.create_quote(quote_payload([dict(STANDARD, **{"class": "72"})]))
    assert r.status_code == 400
    assert r.json()["error"] == "invalid class"


def test_over_maximum_weight(api):
    r = api.create_quote(quote_payload([item(12, 20000, 48, 40, 60, "65")], dest_zip="60632"))
    assert r.status_code == 400
    assert r.json()["error"] == "weight exceeds 19,999 lb"


def test_lane_not_served(api):
    r = api.create_quote(quote_payload([STANDARD], dest_zip="99501"))
    assert r.status_code == 400
    assert r.json()["error"] == "lane not served"


def test_unknown_accessorial(api):
    r = api.create_quote(quote_payload([STANDARD], accessorials=["XYZ"]))
    assert r.status_code == 400
    assert r.json()["error"] == "unknown accessorial XYZ"


def test_ship_date_in_past(api):
    r = api.create_quote(quote_payload([STANDARD], ship_date="2026-01-05"))
    assert r.status_code == 400
    assert r.json()["error"] == "shipDate is in the past"
```
