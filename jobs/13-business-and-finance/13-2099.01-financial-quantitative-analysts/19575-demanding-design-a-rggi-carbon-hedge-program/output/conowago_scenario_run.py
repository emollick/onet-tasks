"""Conowago RGGI hedge program: scenario run on path set CONOWAGO-0417.

Usage:  python conowago_scenario_run.py <workbook.xlsx> <scenario_paths.csv> <results.csv>

Reads marks, plant data, trades and the pass-through from the workbook (save it in Excel first so the
values are current), runs the 500 paths, and writes one row per path. Paste the body of results.csv
into 'Scenario test' at the cell marked PASTE HERE. The run stamp goes in the cells beside it.

Method
 1. Paths are rescaled by (mark in workbook / 17 April mark), so path means stay on the curve.
 2. The path file has zero correlation between RGGI and power. The measured pass-through is added:
        power = power_path + beta * (rgga_path - rgga_forward)      on-peak and off-peak alike
    The run is repeated with beta = 0 (file as supplied) for comparison.
 3. Dispatch: one decision per path, month, block (desk convention in the readme). Salem Creek must run.
 4. Emissions from April 2026 on are costed at that month's price. The deferred half of 2024 and 2025
    and the March-quarter 2026 tons are costed at the December 2026 price. Allowances held, the
    Harborline deliveries and the 150 futures lots are in the 'no new trades' margin.
 5. Carbon component = margin on the path less margin on the same path with RGGI held at the forward.
Margins leave out capacity payments, the steam demand charge and other items that do not move with prices.
"""
import sys
import numpy as np, pandas as pd, openpyxl

BLOCKS = ("on", "off")

def load(wbfile):
    wb = openpyxl.load_workbook(wbfile, data_only=True)
    A, M, P, D, X, T = (wb[n] for n in ("Assumptions", "Marks", "Plants", "Dispatch", "Exposure", "Trades"))
    key = {A.cell(r, 1).value: A.cell(r, 3).value for r in range(1, A.max_row + 1) if A.cell(r, 1).value}
    cols = ["on", "off", "m3", "m2", "r", "hon", "hoff"]
    rows = range(6, 27)
    live = pd.DataFrame([[M.cell(r, 2 + i).value for i in range(7)] for r in rows], columns=cols, dtype=float)
    ref = pd.DataFrame([[M.cell(r, 10 + i).value for i in range(5)] for r in rows], columns=cols[:5], dtype=float)
    months = [M.cell(r, 1).value.strftime("%Y-%m") for r in rows]
    plants = [dict(zip(["name", "state", "mw", "hr", "vom", "start", "basis", "gas", "adder", "must", "r26", "r27"],
                       [P.cell(r, c).value for c in range(1, 13)])) for r in range(6, 10)]
    avail = np.array([[P.cell(r, c).value for c in range(2, 6)] for r in range(15, 36)], float)
    steam = np.array([P.cell(r, 6).value for r in range(15, 36)], float)
    sold = np.zeros((21, 4, 2)); fixed = []          # MW by block; (month, plant, block, MW, price)
    names = [p["name"] for p in plants]
    mdt = [M.cell(r, 1).value for r in rows]
    for r in range(41, 51):
        _, pl, _, mw, s, e, px, on, off = [P.cell(r, c).value for c in range(1, 10)]
        k = names.index(pl)
        for m, dt in enumerate(mdt):
            if s <= dt <= e:
                for b, f in enumerate((on, off)):
                    if f: sold[m, k, b] += mw; fixed.append((m, k, b, mw, px))
    gas = [[P.cell(r, c).value for c in range(1, 6)] for r in range(55, 59)]
    return key, live, ref, months, mdt, plants, avail, steam, sold, fixed, gas, X, T

def run(wbfile, pathfile):
    key, live, ref, months, mdt, plants, avail, steam, sold, fixed, gas, X, T = load(wbfile)
    ef, beta = key["co2_factor"], key["beta_used"]
    tollend = key["toll_end"]
    s = pd.read_csv(pathfile)
    raw = {c: s.pivot(index="path", columns="month", values=f)[months].values * (live[c] / ref[c]).values
           for c, f in dict(on="westhub_onpk", off="westhub_offpk", m3="tetco_m3", m2="tetco_m2", r="rgga").items()}
    F = live["r"].values; hrs = live[["hon", "hoff"]].values
    cp = np.array([d.year == 2026 for d in mdt])
    auction = np.array([{2: 2, 3: 5, 4: 8}[(d.month - 1) // 3 + 1] if d.year == 2026 else 9 + 3 * ((d.month - 1) // 3) + 2
                        for d in mdt])                          # auction month index: third month of the quarter
    sunk = key["sunk_open_tons"]                                # deferred half + Q1 2026 - Harborline owed on them
    held = key["held_cp"] + key["fut_lots_tons"]
    held27 = key["held_2027"]

    def margin(power_on, power_off, m3, m2, r, want_gen=False):
        pw = (power_on, power_off)
        M = np.zeros((len(r), 21)); gen_out = np.zeros((4, 21))
        emis = np.zeros((len(r), 21))
        for k, p in enumerate(plants):
            g = (m3 if p["gas"] == "TETCO M3" else m2) + p["adder"]
            flag = np.where(cp, p["r26"], p["r27"])
            fuelcost = p["hr"] * g + p["vom"] + p["start"]
            carb = p["hr"] * ef * r * flag
            tolled = np.array([k == 1 and d <= tollend for d in mdt])
            for b in (0, 1):
                px = pw[b] + p["basis"]
                on = np.ones_like(px, bool) if p["must"] == "Y" else px > fuelcost + carb
                mwh = on * p["mw"] * avail[:, k] * hrs[:, b]
                gen_out[k] += mwh.mean(0)
                own = mwh * (px - fuelcost)
                toll = mwh * (3.10 - p["vom"] - (p["hr"] - key["toll_hr"]) * m3)
                M += np.where(tolled, toll, own)
                e = mwh * p["hr"] * ef * flag - np.where(tolled, mwh * key["toll_hr"] * key["contract_factor"], 0)
                emis += e
        for m, k, b, mw, px in fixed:
            M[:, m] += mw * hrs[m, b] * (px - pw[b][:, m])
        for pl, idx, s0, e0, px in gas:
            k = [q["name"] for q in plants].index(pl); g = m3 if idx == "TETCO M3" else m2
            for m, d in enumerate(mdt):
                if s0 <= d <= e0:
                    M[:, m] += (sold[m, k] * hrs[m]).sum() * plants[k]["hr"] * (g[:, m] - px)
        st = steam / key["steam_eff"]
        M += st * m3                                             # steam fuel charge
        M += st * key["contract_factor"] * r[:, auction] * np.where(cp, plants[2]["r26"], plants[2]["r27"])
        M -= emis * r
        c = M[:, cp].sum(1) - sunk * r[:, 8] + held * r[:, 8]    # index 8 = December 2026
        y = M[:, ~cp].sum(1) + held27 * r[:, 20]
        return (c, y, gen_out) if want_gen else (c, y)

    out = pd.DataFrame({"path": np.arange(1, len(raw["r"]) + 1), "dec26": raw["r"][:, 8], "dec27": raw["r"][:, 20]})
    flat = np.broadcast_to(F, raw["r"].shape)
    diag = {}
    for tag, b in (("linked", beta), ("as_supplied", 0.0)):
        dev = b * (raw["r"] - F)
        c, y, gen = margin(raw["on"] + dev, raw["off"] + dev, raw["m3"], raw["m2"], raw["r"], True)
        c0, y0 = margin(raw["on"], raw["off"], raw["m3"], raw["m2"], flat)
        out[f"{tag}_cp"], out[f"{tag}_27"] = c, y
        out[f"{tag}_cp_carbon"], out[f"{tag}_27_carbon"] = c - c0, y - y0
        if tag == "linked":
            diag["gen"] = gen
            # bump test: +/- $0.50 on every RGGI price, power follows by beta on the part of the month not yet priced
            share = key["april_share"] if "april_share" in key else 1.0
            sh = np.ones(21); sh[0] = share
            up = margin(raw["on"] + dev + .5 * b * sh, raw["off"] + dev + .5 * b * sh, raw["m3"], raw["m2"], raw["r"] + .5)
            dn = margin(raw["on"] + dev - .5 * b * sh, raw["off"] + dev - .5 * b * sh, raw["m3"], raw["m2"], raw["r"] - .5)
            diag["bump_cp"] = (up[0] - dn[0]).mean(); diag["bump_27"] = (up[1] - dn[1]).mean()
    for i, m in enumerate(range(2, 9)):                          # June..December 2026: Dec-26 future equivalent
        out[f"f26_{months[m]}"] = raw["r"][:, m] * F[8] / F[m]
    diag["stamp"] = float(live.iloc[:, :5].values.sum()); diag["beta"] = beta
    return out, diag

if __name__ == "__main__":
    out, d = run(sys.argv[1], sys.argv[2])
    out.round(4).to_csv(sys.argv[3], index=False)
    print("curve stamp", round(d["stamp"], 4), "| pass-through", round(d["beta"], 4))
    print("bump test, $ per $1 on RGGI: control period", round(d["bump_cp"]), "| 2027", round(d["bump_27"]))
    print("mean generation MWh by plant, Apr-Dec 2026:", d["gen"][:, :9].sum(1).round(0), "2027:", d["gen"][:, 9:].sum(1).round(0))
