# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ds07\_trip\_time\_comparison.py

[Open the file](output/ds07_trip_time_comparison.py) · Python code, 18 KB

```
#!/usr/bin/env python3
"""DS-07 (rev 4) comparison of the trip-time models on the 2025 Q4 holdout.

Produces every result in the report "Trip-Time Model for Release 26.1" from the
three export files, plus the chart.

    python ds07_trip_time_comparison.py --inputs inputs --out ds07_results

Reads    holdout_trips_2025Q4.csv
         holdout_predictions_2025Q4.csv
         model_registry_trip_time.json
Writes   report_numbers.txt      every result, in the order of the report
         overall.csv, differences.csv, rule.csv, segments.csv   unrounded
         segment_chart.png       Figure 1
Needs    Python 3.9+, numpy, pandas, matplotlib

The same seed and files give the same output every time.
"""
import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd

# ---- Settings taken from DS-07 rev 4 ---------------------------------------
HOLDOUT = ("2025-10-01", "2025-12-31")
RESAMPLES = 2000                # section 4
SEED = 20260112                 # section 4: fix the seed and report it
COVERAGE_RANGE = (0.87, 0.93)   # section 6, part 2
SEGMENT_LIMIT = 0.02            # section 6, part 3
MIN_SEGMENT_TRIPS = 200         # section 5
MILE_EDGES = [0, 5, 10, 20, np.inf]   # each band includes its lower edge
MILE_LABELS = ["Under 5 mi", "5 to under 10 mi", "10 to under 20 mi", "20 mi and over"]
MOBILITY = {"AMB": "Ambulatory", "WC": "Wheelchair", "STR": "Stretcher"}
MONTHS = {"2025-10": "October", "2025-11": "November", "2025-12": "December"}

NAMES = {"tt-lookup-3.2": "Lookup table", "tt-linq-1.0": "Linear",
         "tt-gbq-1.1": "Boosted trees", "tt-waymark-0.4": "Waymark"}
COLORS = {"tt-linq-1.0": "#1F5C99", "tt-gbq-1.1": "#E08A1E", "tt-waymark-0.4": "#9AA3AD"}


# ---- Load and check ---------------------------------------------------------
def require(ok, message):
    if not ok:
        raise SystemExit("INPUT CHECK FAILED: " + message)


def load(folder):
    folder = Path(folder)
    trips = pd.read_csv(folder / "holdout_trips_2025Q4.csv")
    preds = pd.read_csv(folder / "holdout_predictions_2025Q4.csv")
    with open(folder / "model_registry_trip_time.json", encoding="utf-8") as f:
        registry = {m["model_id"]: m for m in json.load(f)["models"]}

    require(trips.trip_id.is_unique, "duplicate trip_id in trips file")
    require(not preds.duplicated(["trip_id", "model_id"]).any(), "duplicate trip/model prediction")
    require(set(preds.model_id) == set(registry), "models in predictions and registry differ")
    require(len(preds) == len(trips) * len(registry) and set(preds.trip_id) == set(trips.trip_id),
            "not every trip has one row per model")
    require(trips.service_date.between(*HOLDOUT).all(), "trip outside the holdout quarter")
    require(trips.loc[trips.qa_flag == "OK", "actual_min"].notna().all(), "OK trip with no actual time")
    require(set(trips.mobility) <= set(MOBILITY), "unknown mobility code")
    require((preds.p90_min.isna() | (preds.p90_min >= preds.p50_min)).all(), "P90 below P50")
    for mid, m in registry.items():
        require(max(m["data"]["train_end"], m["data"]["check_end"]) < HOLDOUT[0],
                f"{mid} was trained or tuned on holdout dates")
    require(sum(m["role"] == "champion" for m in registry.values()) == 1, "need exactly one champion")
    return trips, preds, registry


# ---- Measures (DS-07 section 3) ---------------------------------------------
def pinball(y, q, t):
    return np.where(y >= q, t * (y - q), (1 - t) * (q - y))


def add_measures(df):
    df = df.copy()
    y, p50, p90 = df.actual_min, df.p50_min, df.p90_min
    df["pl50"] = pinball(y, p50, 0.5)
    df["pl90"] = pinball(y, p90, 0.9)
    df["mpl"] = (df.pl50 + df.pl90) / 2
    df["covered"] = y <= p90
    df["error"] = p50 - y
    df["abs_error"] = df.error.abs()
    df["spread"] = p90 - p50
    # Plain-language quantities for page 1
    df["overrun"] = y > p90
    df["over_by"] = (y - p90).clip(lower=0)
    df["over_10"] = df.over_by > 10
    df["at_or_under_p50"] = y <= p50
    df["miles_band"] = pd.cut(df.route_miles, MILE_EDGES, right=False, labels=MILE_LABELS)
    df["month"] = df.service_date.str[:7]
    df["hour"] = df.sched_pickup.str[:2].astype(int)
    return df


def overall(df):
    rows = {}
    for mid, g in df.groupby("model_id"):
        sse = (g.error ** 2).sum()
        sst = ((g.actual_min - g.actual_min.mean()) ** 2).sum()
        rows[mid] = dict(trips=len(g), mpl=g.mpl.mean(), pl50=g.pl50.mean(), pl90=g.pl90.mean(),
                         coverage=g.covered.mean(), mae=g.abs_error.mean(),
                         rmse=np.sqrt(sse / len(g)), r2=1 - sse / sst, bias=g.error.mean(),
                         spread=g.spread.mean(), hold=g.p90_min.mean(), overrun=g.overrun.mean(),
                         over_10=g.over_10.mean(), median_over=g.over_by[g.overrun].median(),
                         at_or_under_p50=g.at_or_under_p50.mean())
    return pd.DataFrame(rows).T


# ---- Differences (DS-07 section 4) ------------------------------------------
def day_bootstrap(df, a, b, col="mpl", relative=False):
    """Difference a - b in the trip-weighted mean of `col`, resampling service dates."""
    wide = df[df.model_id.isin([a, b])].pivot(index=["service_date", "trip_id"],
                                              columns="model_id", values=col)
    by_day = wide.groupby(level="service_date")
    sums, n = by_day.sum(), by_day.size().to_numpy()
    rng = np.random.default_rng(SEED)
    pick = rng.integers(0, len(n), size=(RESAMPLES, len(n)))
    sa, sb = sums[a].to_numpy()[pick].sum(1), sums[b].to_numpy()[pick].sum(1)
    draws = sa / sb - 1 if relative else (sa - sb) / n[pick].sum(1)
    point = wide[a].mean() / wide[b].mean() - 1 if relative else wide[a].mean() - wide[b].mean()
    low, high = np.percentile(draws, [2.5, 97.5])
    return dict(diff=point, low=low, high=high)


# ---- Segments (DS-07 section 5) ---------------------------------------------
def segments(df, champion):
    out = []
    for kind, col, labels in (("Mobility", "mobility", MOBILITY),
                              ("Route miles", "miles_band", {k: k for k in MILE_LABELS}),
                              ("Month", "month", MONTHS)):
        for key, label in labels.items():
            part = df[df[col] == key]
            base = part[part.model_id == champion].mpl.mean()
            n = part.trip_id.nunique()
            for mid, g in part.groupby("model_id"):
                out.append(dict(kind=kind, segment=label, trips=n, model_id=mid, mpl=g.mpl.mean(),
                                change=g.mpl.mean() / base - 1, coverage=g.covered.mean(),
                                bias=g.error.mean(),
                                in_rule=kind != "Month" and n >= MIN_SEGMENT_TRIPS))
    return pd.DataFrame(out)


# ---- Decision rule (DS-07 section 6) ----------------------------------------
def decide(df, ov, seg, registry, champion, challengers):
    diffs, rule = {}, {}
    for c in challengers:
        d = diffs[(c, champion)] = day_bootstrap(df, c, champion)
        s = seg[(seg.model_id == c) & seg.in_rule]
        worst = s.loc[s.change.idxmax()]
        rule[c] = dict(part1=bool(d["diff"] < 0 and d["high"] < 0),
                       part2=bool(COVERAGE_RANGE[0] <= ov.coverage[c] <= COVERAGE_RANGE[1]),
                       part3=bool((s.change <= SEGMENT_LIMIT).all()),
                       worst_segment=worst.segment, worst_change=worst.change)
        rule[c]["passes"] = all(rule[c][k] for k in ("part1", "part2", "part3"))
    passing = sorted((c for c in challengers if rule[c]["passes"]), key=lambda c: ov.mpl[c])
    for i, a in enumerate(passing):
        for b in passing[i + 1:]:
            diffs[(a, b)] = day_bootstrap(df, a, b)
    if not passing:
        winner, why = champion, "no challenger passes, so the champion stays"
    elif len(passing) == 1:
        winner, why = passing[0], "the only challenger that passes all three parts"
    else:
        first, second = passing[:2]
        d = diffs[(first, second)]
        tiers = [registry[m]["complexity_tier"] for m in (first, second)]
        if d["low"] <= 0 <= d["high"] and tiers[1] < tiers[0]:
            winner, why = second, "best two not separable; lower complexity tier"
        else:
            winner, why = first, "lowest MPL among those that pass"
    return diffs, rule, passing, winner, why


# ---- Put it together --------------------------------------------------------
def run(folder):
    trips, preds, registry = load(folder)
    champion = next(k for k, m in registry.items() if m["role"] == "champion")
    challengers = [k for k in registry if k != champion]
    models = [champion] + challengers

    ok = trips[trips.qa_flag == "OK"]
    ok_preds = preds.merge(ok, on="trip_id", validate="many_to_one")
    blank = ok_preds.p50_min.isna() | ok_preds.p90_min.isna()
    dropped = set(ok_preds[blank].trip_id)
    df = add_measures(ok_preds[~ok_preds.trip_id.isin(dropped)])

    ov = overall(df).loc[models]
    ov["scoring_rate"] = 1 - blank.groupby(ok_preds.model_id).mean()
    seg = segments(df, champion)
    diffs, rule, passing, winner, why = decide(df, ov, seg, registry, champion, challengers)

    scored = ok[~ok.trip_id.isin(dropped)]
    counts = dict(export=len(trips), flags=trips.qa_flag.value_counts().to_dict(), ok=len(ok),
                  blank=len(dropped), scored=len(scored), days=scored.service_date.nunique(),
                  blank_days=ok[ok.trip_id.isin(dropped)].service_date.value_counts().head(2).to_dict(),
                  blank_by_model=blank.groupby(ok_preds.model_id).sum().to_dict())

    # Plain-language effects of each challenger against the champion
    effect = {}
    for c in challengers:
        saved = ov.hold[champion] - ov.hold[c]
        per_day = counts["scored"] / counts["days"]
        effect[c] = dict(hold_saved=saved, trips_per_day=per_day, hours_per_day=saved * per_day / 60,
                         more_overruns_per_day=(ov.overrun[c] - ov.overrun[champion]) * per_day)

    # Supporting checks quoted in the text (none is part of the decision rule)
    stretcher = df[df.mobility == "STR"]
    late = df[df.hour.isin([16, 17])]
    shared = add_measures(preds.merge(trips[(trips.qa_flag == "SHARED") & trips.actual_min.notna()],
                                      on="trip_id"))
    full = add_measures(ok_preds[~ok_preds.model_id.isin(
        [m for m, k in counts["blank_by_model"].items() if k])])
    extra = dict(
        stretcher_ci={c: day_bootstrap(stretcher, c, champion, relative=True) for c in challengers},
        p50_part={c: day_bootstrap(df, c, champion, "pl50") for c in challengers},
        p90_part={c: day_bootstrap(df, c, champion, "pl90") for c in challengers},
        late_trips=late.trip_id.nunique(), late_overrun=late.groupby("model_id").overrun.mean().to_dict(),
        late_mpl=late.groupby("model_id").mpl.mean().to_dict(),
        shared_trips=shared.trip_id.nunique(), shared_bias=shared.groupby("model_id").error.mean().to_dict(),
        shared_overrun=shared.groupby("model_id").overrun.mean().to_dict(),
        fleets=df.groupby(["fleet_id", "model_id"])[["mpl", "overrun", "p90_min"]].mean().unstack(),
        full_mpl=full.groupby("model_id").mpl.mean().to_dict(),
        stretcher_discharges=int((scored[scored.mobility == "STR"].purpose == "DISCH").sum()))
    return dict(registry=registry, champion=champion, challengers=challengers, models=models,
                counts=counts, overall=ov, segments=seg, diffs=diffs, rule=rule, passing=passing,
                winner=winner, why=why, effect=effect, extra=extra)


# ---- Outputs ----------------------------------------------------------------
def write_text(r, path):
    L, ov, ch, x, c = [], r["overall"], r["champion"], r["extra"], r["counts"]
    say = lambda s="": L.append(s)
    yes = lambda b: "pass" if b else "FAIL"

    say(f"DECISION (DS-07 section 6): {r['winner']} - {r['why']}")
    say(f"Seed {SEED}, {RESAMPLES} resamples of {c['days']} service dates")
    say("\nPAGE 1: WHAT IT MEANS")
    seg = r["segments"].set_index(["segment", "model_id"])
    say(f"{'':16}{'hold':>8}{'overrun':>9}{'STR over':>10}{'>10 over':>10}{'med over':>10}{'miss':>7}")
    for m in r["models"]:
        o = ov.loc[m]
        say(f"{m:16}{o.hold:8.2f}{o.overrun:9.2%}{1 - seg.coverage['Stretcher', m]:10.2%}"
            f"{o.over_10:10.2%}{o.median_over:10.2f}{o.mae:7.2f}")
    for m, e in r["effect"].items():
        say(f"{m:16} vs champion: hold {e['hold_saved']:.2f} min shorter per trip; "
            f"{e['trips_per_day']:.1f} trips/day -> {e['hours_per_day']:.2f} van-hours/day less hold, "
            f"{e['more_overruns_per_day']:.2f} more overruns/day")
    say("\nTRIPS USED")
    say(f"In export {c['export']}; flags {c['flags']}; OK {c['ok']} (dropped {c['export'] - c['ok']})")
    say(f"Dropped for a blank prediction {c['blank']} (by model {c['blank_by_model']}; "
        f"two largest days {c['blank_days']}); scored {c['scored']}")
    say("\nOVERALL RESULTS")
    say(ov[["trips", "scoring_rate", "mpl", "pl50", "pl90", "coverage", "mae", "rmse", "r2", "bias",
            "spread", "at_or_under_p50"]].T.to_string(float_format=lambda v: f"{v:.4f}"))
    say("\nDIFFERENCES IN MPL (95% interval)")
    for (a, b), d in r["diffs"].items():
        say(f"{a} - {b}: {d['diff']:+.4f} ({d['low']:+.4f} to {d['high']:+.4f}), "
            f"{ov.mpl[a] / ov.mpl[b] - 1:+.2%}")
    for name in ("p50_part", "p90_part"):
        for m, d in x[name].items():
            say(f"  {name} {m}: {d['diff']:+.4f} ({d['low']:+.4f} to {d['high']:+.4f})")
    say("\nDECISION RULE")
    for m, k in r["rule"].items():
        say(f"{m}: part 1 {yes(k['part1'])}; part 2 {yes(k['part2'])} ({ov.coverage[m]:.2%}); "
            f"part 3 {yes(k['part3'])} (largest change {k['worst_change']:+.2%}, {k['worst_segment']})"
            f" -> {yes(k['passes'])}")
    say(f"Champion coverage, for reference: {ov.coverage[ch]:.2%}")
    say("\nSEGMENTS: MPL, change from champion, P90 coverage, bias")
    for (kind, name, n, rule), g in r["segments"].groupby(["kind", "segment", "trips", "in_rule"], sort=False):
        say(f"{kind}: {name} (n={n}, {'in rule' if rule else 'information only'})")
        for m in r["models"]:
            q = g[g.model_id == m].iloc[0]
            say(f"    {m:16}{q.mpl:8.3f}{q.change:+9.2%}{q.coverage:9.2%}{q.bias:+8.2f}")
    say("\nSUPPORTING CHECKS (not part of the rule)")
    for m, d in x["stretcher_ci"].items():
        say(f"Stretcher MPL change {m}: {d['diff']:+.2%} ({d['low']:+.2%} to {d['high']:+.2%})")
    say(f"Stretcher trips that are hospital discharges: {x['stretcher_discharges']}")
    say(f"Pickups 16:00-17:59, {x['late_trips']} trips, share outrunning the hold: "
        + ", ".join(f"{m} {x['late_overrun'][m]:.2%}" for m in r["models"]))
    say("    MPL change from champion: " + ", ".join(
        f"{m} {x['late_mpl'][m] / x['late_mpl'][ch] - 1:+.2%}" for m in r["challengers"]))
    say(f"SHARED trips with a time, {x['shared_trips']}: " + "; ".join(
        f"{m} bias {x['shared_bias'][m]:+.1f}, outrun {x['shared_overrun'][m]:.1%}" for m in r["models"]))
    say("MPL on all OK trips, models with no blanks: "
        + ", ".join(f"{m} {v:.4f}" for m, v in x["full_mpl"].items()))
    say("By fleet: average MPL, overrun share and hold (p90_min)")
    say(x["fleets"].T.to_string(float_format=lambda v: f"{v:.4f}"))
    Path(path).write_text("\n".join(L) + "\n", encoding="utf-8")
    return "\n".join(L)


def draw_chart(r, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib import font_manager
    installed = {f.name for f in font_manager.fontManager.ttflist}
    plt.rcParams["font.family"] = next((f for f in ("Calibri", "Carlito") if f in installed), "DejaVu Sans")
    seg = r["segments"][r["segments"].kind != "Month"]
    names = list(dict.fromkeys(seg.segment))
    xs = np.array([i + (0.35 if i >= len(MOBILITY) else 0) for i in range(len(names))])
    fig, ax = plt.subplots(figsize=(6.9, 3.15), dpi=220)
    width = 0.29
    for j, m in enumerate(r["challengers"]):
        v = seg[seg.model_id == m].set_index("segment").change[names].to_numpy() * 100
        bars = ax.bar(xs + (j - 1) * width, v, width * 0.94, color=COLORS[m], label=f"{NAMES[m]} ({m})")
        for b, val in zip(bars, v):
            up = val >= 0
            ax.annotate(f"{val:+.1f}".replace("-", "−"), (b.get_x() + b.get_width() / 2, val),
                        xytext=(0, 2 if up else -2), textcoords="offset points", ha="center",
                        va="bottom" if up else "top", fontsize=7)
    ax.axhline(0, color="#333333", lw=0.8)
    ax.axhline(SEGMENT_LIMIT * 100, color="#B3261E", lw=1.1, ls="--")
    ax.text(xs[-1] + 0.45, SEGMENT_LIMIT * 100 + 0.5, "Rule limit: +2%", color="#B3261E",
            fontsize=8, ha="right", va="bottom")
    n = seg.drop_duplicates("segment").set_index("segment").trips
    ax.set_xticks(xs, [f"{s}\n{n[s]:,} trips" for s in names], fontsize=7.5)
    ax.tick_params(axis="x", length=0)
    ax.tick_params(axis="y", labelsize=8)
    ax.set_ylabel("MPL change from lookup table, %", fontsize=8)
    ax.set_ylim(-26, 15)
    ax.set_xlim(-0.5, xs[-1] + 0.5)
    for s in ("top", "right", "bottom"):
        ax.spines[s].set_visible(False)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 1.13), ncol=3, fontsize=8, frameon=False)
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


def main():
    ap = argparse.ArgumentParser(description="DS-07 trip-time model comparison, 2025 Q4 holdout")
    ap.add_argument("--inputs", default="inputs", help="folder with the three export files")
    ap.add_argument("--out", default="ds07_results", help="folder for the results")
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    r = run(a.inputs)
    print(write_text(r, out / "report_numbers.txt"))
    r["overall"].to_csv(out / "overall.csv", index_label="model_id")
    pd.DataFrame([dict(model=x, against=y, **d) for (x, y), d in r["diffs"].items()]
                 ).to_csv(out / "differences.csv", index=False)
    pd.DataFrame(r["rule"]).T.to_csv(out / "rule.csv", index_label="model_id")
    r["segments"].to_csv(out / "segments.csv", index=False)
    draw_chart(r, out / "segment_chart.png")


if __name__ == "__main__":
    main()
```

## Trip-Time\_Model\_Comparison\_Release\_26.1.docx

[Open the file](output/Trip-Time_Model_Comparison_Release_26.1.docx) · Word document, 121 KB

For Theresa Hughes and Harold Bishop. Decision needed before the release freeze on Friday, January 16, 2026.

| **Recommendation: put the linear model (tt-linq-1.0) into release 26.1, replacing the lookup table we use today.** We tested three possible replacements on 8,220 trips from October to December. The linear model is the only one that passes our release rule: it predicts better than the lookup table overall, and it does at least as well for every mobility type and trip length. |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

#### What changes

- **Vans are held for less time.** The scheduler would hold a van 34.3 minutes per trip on average, down from 37.8. That is 3.5 minutes less per trip, or about 6 van-hours on an average day of 105 trips. The change is similar in all five fleets.

- **More trips will run past their hold.** About 10 trips in 100 would run past it, up from about 5. That is about 5 more a day, and each one can make the next pickup late. Half of these overruns would be 2.6 minutes or less. Overruns of more than 10 minutes go from 1.2 to 1.6 trips in 100.

- **Riders and facilities see about the same arrival estimates.** The average miss stays at about 4 minutes.

The extra overruns are the price of the shorter holds. Our standard is a hold that covers 90 trips in 100. The lookup table covers 95, so it keeps vans waiting longer than we intend; the linear model covers 90.

Table 1. The four models in scheduling terms

[TABLE]

#### Why not the most accurate model?

The boosted trees model is the most accurate overall and would shorten holds by about a minute more. But it is worse than today’s table for stretcher riders. Its arrival estimates for them run 4.8 minutes short on average, and about one stretcher trip in four would run past its hold, against one in 20 today. Stretcher trips are only 375 of the 8,220, so the overall average hides this. Waymark has the same problem. Boosted trees is the one to fix for the next release (page 4).

#### What we need from you

- **Theresa:** approve the linear model for 26.1 before Friday’s freeze.

- **Harold:** tell schedulers that holds will be shorter, and have them watch pickups between 4 and 6 PM. In that window 21 trips in 100 would run past the hold, against 17 today.

#### Trips used

| **Step**                                                                 | **Trips dropped** | **Trips left** |
|--------------------------------------------------------------------------|-------------------|----------------|
| Holdout export, October 1 to December 31, 2025                           |                   | 8,612          |
| Not flagged OK: tracker gap 171, shared ride 114, rider never boarded 23 | 308               | 8,304          |
| No Waymark prediction, so left out for every model                       | 84                | 8,220          |

All four models are scored on the same 8,220 trips over 78 service days. 61 of the 84 Waymark blanks fell on October 21 (39) and December 9 (22). No model was trained or tuned on dates after September 30.

#### Overall results

Each model gives two numbers per trip. The P50 is the arrival estimate and the P90 is the van hold. The main score is mean pinball loss (MPL), a penalty in minutes for missing on either number; lower is better. For the hold, a minute too short costs nine times as much as a minute too long.

Table 2. Overall results, 8,220 trips

[TABLE]

MAE, RMSE, R² and bias are on the P50. Negative bias means the model runs short on average. The first three are at or above the actual time on about half of trips, so long delays explain their bias. Waymark is on only 39%: it runs short in general.

#### Differences and the decision rule

A challenger must pass all three parts: (1) lower MPL than the lookup table, with a 95% interval that excludes zero; (2) P90 coverage between 87% and 93%; (3) MPL no more than 2% above the lookup table in any mobility or route-mile segment.

Table 3. Each challenger against the lookup table (tt-lookup-3.2)

[TABLE]

Intervals come from 2,000 resamples of whole service days, seed 20260112. Only one challenger passes, so no comparison between passing challengers or tie-break is needed.

The linear model’s gain is in the van hold. Its P90 part improves by 0.150 minutes (0.123 to 0.176). Its P50 part improves by 0.032, with an interval that includes zero (−0.066 to +0.001 as a difference), so we should not promise riders better arrival estimates.

#### Segment results

The linear model has a lower MPL than the lookup table in all seven segments that count. Boosted trees has the lowest MPL in every segment except stretcher, where it and Waymark are both about 10% worse than the lookup table.

Figure 1. MPL change from the lookup table by segment (below zero is better)

(picture: Bar chart of MPL change from the lookup table for linear, boosted trees and Waymark in seven segments. Only boosted trees and Waymark on stretcher trips are above the 2% limit, at about 10%.)

Table 4. MPL in minutes, and change from the lookup table, by segment

| **Segment**       | **Trips** | **Lookup table** | **Linear**     | **Boosted trees** | **Waymark**        |
|-------------------|-----------|------------------|----------------|-------------------|--------------------|
| Ambulatory        | 5,095     | 1.660            | 1.577 (−5.0%)  | 1.390 (−16.2%)    | 1.547 (−6.8%)      |
| Wheelchair        | 2,750     | 1.719            | 1.609 (−6.4%)  | 1.479 (−13.9%)    | 1.700 (−1.1%)      |
| Stretcher         | 375       | 2.046            | 1.984 (−3.0%)  | **2.248 (+9.9%)** | **2.258 (+10.4%)** |
| Under 5 mi        | 1,287     | 1.052            | 0.899 (−14.5%) | 0.815 (−22.5%)    | 1.020 (−3.0%)      |
| 5 to under 10 mi  | 2,698     | 1.428            | 1.372 (−3.9%)  | 1.227 (−14.1%)    | 1.407 (−1.5%)      |
| 10 to under 20 mi | 3,756     | 1.950            | 1.874 (−3.9%)  | 1.711 (−12.3%)    | 1.876 (−3.8%)      |
| 20 mi and over    | 479       | 2.969            | 2.723 (−8.3%)  | 2.528 (−14.9%)    | 2.605 (−12.3%)     |
| October\*         | 2,924     | 1.677            | 1.562 (−6.9%)  | 1.428 (−14.9%)    | 1.594 (−5.0%)      |
| November\*        | 2,572     | 1.706            | 1.619 (−5.1%)  | 1.458 (−14.5%)    | 1.642 (−3.7%)      |
| December\*        | 2,724     | 1.711            | 1.642 (−4.0%)  | 1.494 (−12.7%)    | 1.659 (−3.0%)      |

\* Months are for information only. Every mobility and route-mile segment has at least 200 scored trips, so all seven count.

**Stretcher trips are the closest call.** With 375 trips, the ranges are wide: the linear model’s change is −3.0% (95% interval −8.0% to +1.8%), and boosted trees’ is +9.9% (+1.4% to +18.5%). The linear model scored slightly better than today’s table for stretcher riders, but the gap is too small to call it an improvement. The rule uses the point values, not these intervals.

**All five fleets see a similar change.** The linear model’s MPL is 4.3% to 7.4% lower in each fleet, and 9.3 to 11.0 trips in 100 run past the hold. Fleets are not part of the rule.

#### Notes

**Limits of this comparison**

- **Shorter holds are not yet saved van time.** We measured predictions, not schedules. How much of the time becomes extra pickups, and how many overruns make a rider late, depends on how tightly the next trip is booked.

- **Late afternoon is weaker.** For the 352 pickups between 4 and 6 PM, the linear model’s MPL is 1.4% worse than the lookup table’s. Time of day is not in the rule, so this does not change the result.

- **Shared rides are outside the test.** On the 114 we left out, every model’s arrival estimate was about 16 to 17 minutes short. The linear hold was too short on 79% of them, against 67% for the lookup table. Schedulers should allow extra time for shared rides.

- **The test covers one quarter.** It says nothing about spring or summer traffic.

**Before the next comparison**

- **Boosted trees: separate stretcher from wheelchair.** Version 1.1 treats them as one group, which probably explains the stretcher result. Stretcher trips were thin in training, so the fix may need more of them.

- **Waymark: update the load and unload minutes.** They come from a 2024 driver survey, and its estimates run 5.3 minutes short for stretcher and 2.6 for wheelchair. It also needs a fallback: it returned nothing on 1.0% of OK trips.

- **Linear: work on the 4 to 6 PM holds.** They fall well short of the 90-in-100 standard.

- **Use a new holdout quarter.** These fixes come from looking at Q4, so a reworked model cannot be judged on Q4 again.

- **DS-07: consider two additions.** Check P90 coverage by segment as well as overall, and report time of day for information. Boosted trees passes the overall coverage check even though it covers only 74% of stretcher trips.

- **After release: track the share of trips that run past the hold each week**, by mobility and for 4 to 6 PM, and compare it with Table 1.

Every result here comes from ds07_trip_time_comparison.py, run on the holdout export of January 9, 2026.
