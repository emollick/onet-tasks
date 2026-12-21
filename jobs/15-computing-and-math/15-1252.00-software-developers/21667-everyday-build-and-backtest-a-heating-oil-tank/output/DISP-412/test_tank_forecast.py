"""Unit tests for tank_forecast and for the scoring in backtest.

    pytest test_tank_forecast.py

Needs current_forecast.py on the path. No data files: everything is made up here.
"""
from datetime import date, timedelta

import pytest

import backtest
import current_forecast as v1
import tank_forecast as v2

START = date(2023, 7, 1)
DD_BY_MONTH = {1: 24, 2: 20, 3: 17, 4: 12, 5: 6, 6: 2, 7: 0, 8: 0, 9: 2, 10: 10,
               11: 18, 12: 23}
WEATHER = {START + timedelta(days=i): float(DD_BY_MONTH[(START + timedelta(days=i)).month])
           for i in range(6 * 365)}
NORMALS = {(d.month, d.day): dd for d, dd in WEATHER.items()}
NORMALS[(2, 29)] = 17.0


def make_tank(use="H", k=7.1, fill_gal=250.0):
    return {"tank_id": "T1", "use": use, "k_factor": k, "fill_gal": fill_gal}


def fill(d, gallons, kind="F"):
    return {"date": d, "gallons": float(gallons), "type": kind}


def history(rate, base, n, start=START, take=150.0):
    """n+1 full fills of a house that burns exactly `rate` and `base`."""
    fills, d, used = [fill(start, 100)], start, 0.0
    while len(fills) <= n:
        d += timedelta(days=1)
        used += rate * WEATHER[d] + base
        if used >= take:
            fills.append(fill(d, used))
            used = 0.0
    return fills


# ---------- intervals ----------

def test_interval_is_closing_ticket_plus_partials_between():
    d = [date(2024, 1, i) for i in (1, 10, 20, 30)]
    ivs = v2.intervals([fill(d[0], 90), fill(d[1], 40, "P"), fill(d[2], 100), fill(d[3], 60)])
    assert [(i.opened, i.closed, i.gallons) for i in ivs] == [
        (d[0], d[2], 140.0), (d[2], d[3], 60.0)]


def test_partial_before_the_first_full_fill_is_not_burn():
    d = [date(2024, 1, i) for i in (1, 10, 20)]
    ivs = v2.intervals([fill(d[0], 40, "P"), fill(d[1], 100), fill(d[2], 80)])
    assert [(i.opened, i.gallons) for i in ivs] == [(d[1], 80.0)]


def test_dry_fill_closes_an_interval_and_opens_the_next():
    d = [date(2024, 1, i) for i in (1, 10, 20)]
    ivs = v2.intervals([fill(d[0], 90), fill(d[1], 237, "R"), fill(d[2], 80)])
    assert [i.ran_dry for i in ivs] == [True, False]


# ---------- learning ----------

@pytest.mark.parametrize("use, rate, base", [("H", 0.19, 0.0), ("H", 0.10, 0.0),
                                             ("H+W", 0.15, 1.0), ("H+W", 0.09, 0.4)])
def test_learns_a_steady_house(use, rate, base):
    fit = v2.fit_tank(make_tank(use), history(rate, base, 12), WEATHER)
    assert fit.intervals == 12
    for month_dd, days in ((22 * 31, 31), (4 * 31, 31)):        # January, then May
        truth = rate * month_dd + base * days
        assert fit.heat_rate * month_dd + fit.base_rate * days == pytest.approx(truth, rel=0.10)


def test_learning_uses_the_same_days_as_the_forecast():
    a, b = date(2024, 1, 1), date(2024, 2, 1)
    fills = [fill(a, 90), fill(b, 140)]
    rate = v2.fit_tank(make_tank(), fills, WEATHER).heat_rate
    assert v2.fit_tank(make_tank(), fills, {**WEATHER, a: 500.0}).heat_rate == rate
    assert v2.fit_tank(make_tank(), fills, {**WEATHER, b: 500.0}).heat_rate < rate


def test_new_furnace_is_picked_up_within_three_fills():
    before = history(0.20, 0.0, 8)
    after = history(0.13, 0.0, 3, start=before[-1]["date"])[1:]
    tank = make_tank(k=4.65)
    assert v2.fit_tank(tank, before, WEATHER).heat_rate == pytest.approx(0.20, rel=0.03)
    assert v2.fit_tank(tank, before + after, WEATHER).heat_rate == pytest.approx(0.13, rel=0.12)


def test_running_dry_can_raise_the_rate_but_not_lower_it():
    tank, opened, closed = make_tank(), date(2024, 1, 1), date(2024, 2, 1)
    rate0 = v2.fit_tank(tank, [fill(opened, 90)], WEATHER).heat_rate

    def rate(gallons, kind):
        return v2.fit_tank(
            tank, [fill(opened, 90), fill(closed, gallons, kind)], WEATHER).heat_rate

    expected = rate0 * 24 * 30 + rate0 * 20
    assert rate(expected * 0.7, "F") < rate0
    assert rate(expected * 0.7, "R") == rate0
    assert rate(expected * 1.3, "R") == rate(expected * 1.3, "F") > rate0


def test_rates_stay_physical_when_a_heat_pump_takes_over():
    fills = history(0.16, 0.0, 4)
    d = fills[-1]["date"]
    for _ in range(6):
        d += timedelta(days=60)
        fills.append(fill(d, 3))
    for use in ("H", "H+W"):
        fit = v2.fit_tank(make_tank(use), fills, WEATHER)
        assert fit.heat_rate > 0 and fit.base_rate >= 0


def test_typed_k_is_the_starting_point():
    slow, fast = (v2.starting_point(make_tank(k=k))[0] for k in (10.0, 5.0))
    assert fast == pytest.approx(2 * slow)


def test_placeholder_k_starts_from_tank_size_and_is_trusted_less():
    small, big = (v2.starting_point(make_tank(k=7.0, fill_gal=g)) for g in (250, 610))
    assert big[0] > 1.4 * small[0]
    typed = v2.starting_point(make_tank(k=7.1))
    assert small[2] / small[0] > typed[2] / typed[0]


# ---------- estimate ----------

def test_keys_are_the_current_four_plus_two():
    args = (make_tank("H+W"), history(0.15, 0.7, 3), WEATHER, NORMALS, date(2024, 6, 1))
    old, new = v1.estimate(*args), v2.estimate(*args)
    assert set(new) == set(old) | {"k_factor", "base_gal_day"}
    assert {k: type(new[k]) for k in old} == {k: type(old[k]) for k in old}


@pytest.mark.parametrize("use", ["H", "H+W"])
@pytest.mark.parametrize("k", [4.0, 7.0, 13.8])
def test_one_fill_is_enough_for_a_forecast(use, k):
    out = v2.estimate(make_tank(use, k), [fill(START, 120)], WEATHER, NORMALS, date(2023, 8, 1))
    assert out["due_date"] > date(2023, 8, 1)


def test_no_full_fill_means_no_forecast():
    as_of = date(2024, 1, 1)
    assert v2.estimate(make_tank(), [], WEATHER, NORMALS, as_of) is None
    assert v2.estimate(make_tank(), [fill(START, 50, "P")], WEATHER, NORMALS, as_of) is None


def test_nothing_after_as_of_is_used():
    fills, as_of = history(0.16, 0.0, 8), date(2024, 3, 1)
    known = [f for f in fills if f["date"] <= as_of]
    assert len(known) < len(fills)
    weather = {d: dd for d, dd in WEATHER.items() if d <= as_of}
    assert (v2.estimate(make_tank(), fills, WEATHER, NORMALS, as_of)
            == v2.estimate(make_tank(), known, weather, NORMALS, as_of))


def test_burn_starts_the_day_after_the_fill_and_includes_the_end_date():
    fit = v2.Fit(0.1, 0.5, 3)
    a = date(2024, 1, 10)
    weather = {a: 1000.0, a + timedelta(1): 10.0, a + timedelta(2): 20.0, a + timedelta(3): 1000.0}
    assert v2.gallons_used(fit, a, a, weather) == 0
    assert v2.gallons_used(fit, a, a + timedelta(2), weather) == pytest.approx(0.1 * 30 + 0.5 * 2)


def test_tank_is_full_on_the_day_it_is_filled():
    fills = history(0.16, 0.0, 4)
    out = v2.estimate(make_tank(), fills, WEATHER, NORMALS, fills[-1]["date"])
    assert out["est_gal_left"] == 250.0 and out["pct_left"] == 1.0


def test_due_is_the_first_day_at_or_below_the_reserve():
    tank, fills = make_tank("H+W"), history(0.15, 0.7, 4)
    as_of = fills[-1]["date"] + timedelta(days=5)
    fit = v2.fit_tank(tank, fills, WEATHER)
    due = v2.estimate(tank, fills, WEATHER, NORMALS, as_of)["due_date"]

    def left(d):
        days = [as_of + timedelta(i) for i in range(1, (d - as_of).days + 1)]
        ahead = sum(v2.day_use(fit, NORMALS[(x.month, x.day)]) for x in days)
        return 250 - v2.gallons_used(fit, fills[-1]["date"], as_of, WEATHER) - ahead

    assert left(due) <= v2.RESERVE * 250 < left(due - timedelta(days=1))


def test_exactly_at_the_reserve_is_due_that_day(monkeypatch):
    monkeypatch.setattr(v2, "fit_tank", lambda *a: v2.Fit(1e-12, 1.0, 5))
    tank = make_tank(fill_gal=100.0)
    no_heat = dict.fromkeys(NORMALS, 0.0)
    out = v2.estimate(tank, [fill(START, 60)], WEATHER, no_heat, START)
    assert out["due_date"] == START + timedelta(days=74)        # 100 - 74 = 26


def test_tank_already_below_the_reserve_is_due_today():
    fills = history(0.16, 0.0, 4)
    as_of = fills[-1]["date"] + timedelta(days=300)
    out = v2.estimate(make_tank(), fills, WEATHER, NORMALS, as_of)
    assert out["est_gal_left"] == 0.0 and out["due_date"] == as_of


def test_partial_after_the_last_full_fill_adds_to_the_tank():
    fills = history(0.16, 0.0, 4)
    d = fills[-1]["date"]
    as_of = d + timedelta(days=40)
    args = (WEATHER, NORMALS, as_of)
    without = v2.estimate(make_tank(), fills, *args)["est_gal_left"]

    def plus(gallons):
        partial = fill(d + timedelta(20), gallons, "P")
        return v2.estimate(make_tank(), fills + [partial], *args)["est_gal_left"]

    assert plus(30) == pytest.approx(without + 30)
    assert plus(5000) == 250.0


def test_new_tank_keeps_the_old_reserve_until_its_first_interval_closes():
    assert v2.reserve_share(v2.Fit(0.1, 0, 0)) == v2.RESERVE_NEW
    assert v2.reserve_share(v2.Fit(0.1, 0, 1)) == v2.RESERVE
    assert v2.RESERVE < v2.RESERVE_NEW


def test_tank_that_hardly_burns_stops_at_the_horizon(monkeypatch):
    monkeypatch.setattr(v2, "fit_tank", lambda *a: v2.Fit(0.0001, 0.0, 5))
    out = v2.estimate(make_tank(), [fill(START, 60)], WEATHER, NORMALS, START)
    assert out["due_date"] == START + timedelta(days=v2.MAX_DAYS_AHEAD)


# ---------- scoring ----------

def scored(burned, predicted, n_learned=5):
    return {"tank": make_tank(), "U": burned, "P2": predicted, "fit": v2.Fit(0.1, 0, n_learned)}


def test_scoring_matches_a_hand_count():
    rows = [scored(150, 150), scored(120, 150), scored(200, 150)]
    o = backtest.outcome(rows, "P2", backtest.r_flat(0.25))
    # depletion 0.75, 0.60 and 1.00. The last one is a run-out, capped at 0.95.
    assert o["dry"] == 1 and o["per1000"] == pytest.approx(1000 / 3)
    assert o["error"] == pytest.approx(80 / 470)
    assert o["stops"] == pytest.approx(150 / 187.5 + 120 / 150 + 200 / 237.5)
    assert o["drop"] == pytest.approx(470 / o["stops"])


def test_replay_predicts_from_the_opening_date_and_skips_what_it_should():
    tank = {**make_tank(), "dlv": "A", "status": "C"}
    fills = history(0.16, 0.0, 6)
    fills.append(fill(fills[-1]["date"] + timedelta(days=3), 20))       # top-off
    seasons = (2023, 2024, 2025)
    rows = backtest.replay({"T1": tank}, {"T1": fills}, WEATHER, NORMALS, seasons)
    assert [r["fit"].intervals for r in rows] == [0, 1, 2, 3, 4, 5]
    will_call = {"T1": {**tank, "dlv": "W"}}
    assert backtest.replay(will_call, {"T1": fills}, WEATHER, NORMALS, seasons) == []


def test_season_runs_july_to_june():
    assert backtest.season(date(2025, 6, 30)) == 2024
    assert backtest.season(date(2025, 7, 1)) == 2025
