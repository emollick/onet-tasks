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
