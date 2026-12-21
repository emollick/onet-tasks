"""
Runs every case in an input table and checks it against the Line 4 limits.

    python run_case.py                     reads cases.csv, writes results.csv
    python run_case.py my_cases.csv        reads another table
    python run_case.py --plot              also draws one profile chart per case

To try another coat weight, recipe or speed, edit cases.csv in Excel (one row per case) and
run again. A sixth zone is added with the optional columns zone6_ft, air6_C, exh6_acfm,
fan6_pct, h6_btu (manufacturer coefficient, BTU/(h ft2 F)). The optional column
exhaust_limit_scfm changes the Line 4 exhaust allocation for a case (blank = 6,500).
"""
import os
import re
import sys
import numpy as np
import pandas as pd
import dryer_model as dm

LIMITS = dict(residual_mg=250.0, blister_design=0.90, blister_max=1.0, web_C=100.0,
              air1_C=60.0, air_C=130.0, exh_total_scfm=6500.0)      # EE-26-019 mode A


def case_from_row(r):
    n = 6 if "zone6_ft" in r and pd.notna(r.get("zone6_ft")) and r["zone6_ft"] > 0 else 5
    get = lambda stem, d=None: [float(r[f"{stem.format(i)}"]) if pd.notna(r.get(stem.format(i)))
                                else d for i in range(1, n + 1)]
    zf, h = list(dm.ZONE_FT), list(dm.H_MFR)
    if n == 6:
        zf.append(float(r["zone6_ft"])); h.append(float(r["h6_btu"]) if pd.notna(r.get("h6_btu")) else h[-1])
    return dm.Case(dry_gsm=float(r["dry_coat_gsm"]), solids=float(r["solids_wt_frac"]),
                   speed=float(r["speed_m_min"]), base_um=float(r["base_um"]),
                   width_m=float(r["coated_width_m"]), air_C=get("air{}_C"),
                   exh_acfm=get("exh{}_acfm"), fan_pct=get("fan{}_pct", 100.0),
                   zone_ft=zf, h_mfr=h, name=str(r["name"]))


def check(o, L=LIMITS):
    """List of limits broken (or approached) by one result."""
    c, bad = o["case"], []
    n = len(c.air_C)
    lim = dm.LFL_LIMIT + [25.0] * (n - 5)
    lo, hi = dm.DAMPER_MIN + [950.0] * (n - 5), dm.DAMPER_MAX + [1800.0] * (n - 5)
    if o["residual_mg"] > L["residual_mg"]:
        bad.append(f"residual {o['residual_mg']:.0f} > {L['residual_mg']:.0f} mg/m2")
    if o["blister"] > L["blister_max"]:
        bad.append(f"BLISTERS expected, index {o['blister']:.2f}")
    elif o["blister"] > L["blister_design"] + 0.005:
        bad.append(f"blister index {o['blister']:.2f} above design value {L['blister_design']:.2f}")
    if o["web_max_C"] > L["web_C"]:
        bad.append(f"web {o['web_max_C']:.1f} > {L['web_C']:.0f} C")
    if c.air_C[0] > L["air1_C"]:
        bad.append("Zone 1 air above 60 C (mottle)")
    if max(c.air_C) > L["air_C"]:
        bad.append("supply air above 130 C")
    for z in range(n):
        if o["lfl_pct"][z] > lim[z] + 1e-6:
            bad.append(f"Zone {z+1} exhaust {o['lfl_pct'][z]:.1f}% LFL > {lim[z]:.0f}%")
        if not lo[z] - 1e-6 <= c.exh_acfm[z] <= hi[z] + 1e-6:
            bad.append(f"Zone {z+1} exhaust outside damper range")
    if o["exh_scfm_total"] > L["exh_total_scfm"]:
        bad.append(f"total exhaust {o['exh_scfm_total']:.0f} > {L['exh_total_scfm']:.0f} scfm")
    return bad


def cautions(c):
    """Ways in which a case lies outside the conditions of the March trials."""
    w = []
    if not 11.5 <= c.dry_gsm <= 22.5:
        w.append("coat weight outside 12-22 g/m2")
    if not 25.9 <= c.speed <= 70.1:
        w.append("speed outside 26-70 m/min")
    if max(c.air_C) > 96.5:
        w.append("air above 96 C")
    if abs(c.base_um - 127) > 1:
        w.append("base other than 5 mil")
    if min(c.fan_pct) < 64 or max(c.fan_pct) > 101:
        w.append("fan speed outside 65-100%")
    return w


def row(o, L=LIMITS):
    c = o["case"]
    d = dict(name=c.name, dry_coat_gsm=c.dry_gsm, solids=c.solids, speed_m_min=c.speed,
             residual_mg_m2=round(o["residual_mg"], 1), blister_index=round(o["blister"], 3),
             web_max_C=round(o["web_max_C"], 1), exhaust_total_scfm=round(o["exh_scfm_total"]),
             solvent_fed_g_s=round(o["fed_g_s"], 1))
    for z in range(len(c.air_C)):
        d[f"z{z+1}_web_A_C"] = round(o["portA"][z], 1)
        d[f"z{z+1}_web_B_C"] = round(o["portB"][z], 1)
        d[f"z{z+1}_LFL_pct"] = round(o["lfl_pct"][z], 1)
        d[f"z{z+1}_exit_MEK_g_m2"] = round(o["mek_exit_gsm"][z], 3)
        d[f"z{z+1}_blister_index"] = round(o["blister_by_zone"][z], 3)
    b = check(o, L)
    d["limits"] = "ALL MET" if not b else "; ".join(b)
    d["outside_trial_range"] = "; ".join(cautions(c)) or "no"
    return d


def plot(o, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    c = o["case"]
    fig, ax = plt.subplots(3, 1, figsize=(8, 8), sharex=True)
    ax[0].plot(o["x_m"], o["web_C"], color="C3"); ax[0].set_ylabel("Web temperature, °C")
    ax[1].semilogy(o["x_m"], np.maximum(o["mek_gsm"], 1e-3), color="C0")
    ax[1].axhline(0.25, color="k", ls="--", lw=.8); ax[1].set_ylabel("MEK in coating, g/m²")
    ax[2].plot(o["x_m"], o["blister_profile"], color="C1"); ax[2].axhline(1, color="k", ls="--", lw=.8)
    ax[2].set_ylabel("Blister index"); ax[2].set_xlabel("Distance from Zone 1 entrance, m")
    x = 0
    for z, L in enumerate(c.zone_ft):
        ax[0].hlines(c.air_C[z], x, x + L * dm.FT, color="0.6", lw=2)
        x += L * dm.FT
        for a in ax:
            a.axvline(x, color="0.85", lw=.8, zorder=0)
    ax[0].set_title(f"{c.name}: {c.dry_gsm:g} g/m², {100*c.solids:g}% solids, {c.speed:g} m/min")
    fig.tight_layout(); fig.savefig(path, dpi=130); plt.close(fig)


def main(argv):
    files = [a for a in argv if not a.startswith("--")]
    src = files[0] if files else os.path.join(dm._here, "cases.csv")
    df = pd.read_csv(src)
    cases = [case_from_row(r) for _, r in df.iterrows()]
    rows = []
    for c, (_, src_row) in zip(cases, df.iterrows()):
        L = dict(LIMITS)
        if pd.notna(src_row.get("exhaust_limit_scfm")):
            L["exh_total_scfm"] = float(src_row["exhaust_limit_scfm"])
        o = dm.simulate(c)
        rows.append(row(o, L))
        r = rows[-1]
        print(f"\n{c.name}\n  residual {o['residual_mg']:.0f} mg/m2 | blister index "
              f"{r['blister_index']:.2f} | web max {r['web_max_C']:.1f} C | exhaust "
              f"{r['exhaust_total_scfm']} scfm | %LFL "
              + " / ".join(f"{a:.0f}" for a in o["lfl_pct"])
              + f"\n  limits: {r['limits']}\n  outside trial range: {r['outside_trial_range']}")
        if "--plot" in argv:
            plot(o, "plot_" + re.sub(r"[^A-Za-z0-9]+", "_", c.name).strip("_") + ".png")
    out = os.path.join(os.path.dirname(os.path.abspath(src)), "results.csv")
    pd.DataFrame(rows).to_csv(out, index=False)
    print("\nwritten:", out)


if __name__ == "__main__":
    main(sys.argv[1:])
