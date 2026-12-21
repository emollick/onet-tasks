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
