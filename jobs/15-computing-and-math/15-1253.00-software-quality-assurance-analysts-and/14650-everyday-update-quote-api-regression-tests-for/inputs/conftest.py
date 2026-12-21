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
