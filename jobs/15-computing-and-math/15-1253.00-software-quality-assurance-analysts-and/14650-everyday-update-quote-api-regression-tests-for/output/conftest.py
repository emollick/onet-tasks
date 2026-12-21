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
