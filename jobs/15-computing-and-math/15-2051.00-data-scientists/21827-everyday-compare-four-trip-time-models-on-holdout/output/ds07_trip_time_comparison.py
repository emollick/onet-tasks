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
