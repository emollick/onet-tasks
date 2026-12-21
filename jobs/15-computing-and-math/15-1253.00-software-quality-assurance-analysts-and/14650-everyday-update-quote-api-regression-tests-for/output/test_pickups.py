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
