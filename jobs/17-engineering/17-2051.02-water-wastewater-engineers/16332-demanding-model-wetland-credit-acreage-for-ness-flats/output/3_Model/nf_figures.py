"""nf_figures.py - figures for the report, from results/ and the raw files."""
import json, os
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap, BoundaryNorm
from matplotlib.patches import Patch, Rectangle
import nf_data as D, nf_model as M

RES = os.path.join(D.HERE, "results"); FIG = os.path.join(D.HERE, "figures"); os.makedirs(FIG, exist_ok=True)
CLS = {1: ("#1b7837", "1 Re-establishment"), 2: ("#a6d96a", "2 Rehabilitation"), 3: ("#c6dbef", "3 Existing functioning wetland"), 4: ("#d9b38c", "4 Not creditable")}
EXN = {1: "Neither test met", 2: "Technical standard only", 3: "PS-1 met", 4: "Open ditch"}
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8, "axes.spines.top": False, "axes.spines.right": False})
BLUE, RED = "#2166ac", "#b2182b"
save = lambda fig, n: (fig.savefig(os.path.join(FIG, n), dpi=220), plt.close(fig))

def cal(): return json.load(open(os.path.join(RES, "calibration.json")))

def class_map(grid, g, name, title, fills=(), plugs=(), openings=(), note=None, per_inch=1000.0, existing=False, size=None):
    """Plan drawn at 1 inch = per_inch feet when the image is placed at its native size."""
    w, e, s, n = -330, 5280 + 330, -330, 5280 + 420
    if per_inch > 1500: w, e, s, n = -200, 5480, -560, 5700
    W, H = (e - w) / per_inch, (n - s) / per_inch; leg = 0.42 if not existing else 0.36
    fig = plt.figure(figsize=(W, H + leg)); ax = fig.add_axes([0, leg / (H + leg), 1, H / (H + leg)])
    cm = ListedColormap([CLS[i][0] for i in (1, 2, 3, 4)]) if not existing else ListedColormap(["#8c510a", "#dfc27d", "#c6dbef", "#444444"])
    ax.imshow(grid.T, origin="lower", extent=(0, D.SIDE, 0, D.SIDE), cmap=cm, norm=BoundaryNorm([.5, 1.5, 2.5, 3.5, 4.5], 4), interpolation="nearest", zorder=1)
    ax.add_patch(Rectangle((0, 0), D.SIDE, D.SIDE, fill=False, lw=1.3, ec="k", zorder=5))
    fs = 7 if per_inch <= 1500 else 5.5
    ax.plot([w, e], [-18, -18], color=BLUE, lw=3, zorder=4); ax.text(2640, -75, "JUDICIAL DITCH 9 (public), flows west", ha="center", va="top", fontsize=fs, color=BLUE)
    ax.plot([D.XA] * 2, [0, D.YA_HEAD], color=BLUE, lw=1.1, zorder=3); ax.plot([D.XB] * 2, [0, n], color=BLUE, lw=1.1, zorder=3)
    for x, a, b in fills: ax.add_patch(Rectangle((x - 22, a), 44, b - a, fc="#7f3b08", ec="k", lw=.3, zorder=6))
    for x, y, t in plugs:
        ax.add_patch(Rectangle((x - 45, y - 30), 90, 60, fc="#7f3b08", ec="k", lw=.4, zorder=6)); ax.text(x + 75, y, t, fontsize=fs, va="center", zorder=7, bbox=dict(fc="w", ec="none", alpha=.8, pad=.6))
    bb = dict(fc="w", ec="none", alpha=.75, pad=1)
    ax.text(D.XA - 230, 4150, "LATERAL A", rotation=90, ha="center", va="center", fontsize=fs, bbox=bb, zorder=7); ax.text(D.XB - 660, 4150, "LATERAL B", rotation=90, ha="center", va="center", fontsize=fs, bbox=bb, zorder=7)
    ax.plot([2640, 2640], [5280, n], "k--", lw=.7); ax.text(1320, 5280 + (n - 5280) * .55, "COUNTY TAX-FORFEIT LAND", ha="center", va="center", fontsize=fs); ax.text(4850, 5280 + (n - 5280) * .55, "HAYES", ha="center", va="center", fontsize=fs)
    for x, y, t in openings: ax.annotate(t, (x, y), xytext=(x - 1250, y), fontsize=fs, va="center", ha="center", arrowprops=dict(arrowstyle="-", lw=.6), bbox=dict(fc="w", ec=".6", lw=.4, pad=1.5), zorder=8)
    # scale bar and north arrow, drawn in map units
    bx, by = 60, s + 75
    ax.plot([bx, bx + 1000], [by, by], "k", lw=2); ax.text(bx + 1060, by, f"1,000 ft   (1 in = {per_inch:,.0f} ft)", fontsize=fs, va="center")
    ax.annotate("N", (5090, 5230), xytext=(5090, 4850), ha="center", va="center", fontsize=fs + 2, arrowprops=dict(arrowstyle="-|>", color="k", lw=1.2), zorder=9)
    ax.set_xlim(w, e); ax.set_ylim(s, n); ax.axis("off")
    if existing: hs = [Patch(fc=c, ec=".4", label=EXN[i]) for i, c in ((3, "#c6dbef"), (2, "#dfc27d"), (1, "#8c510a"), (4, "#444444"))]
    else: hs = [Patch(fc=CLS[i][0], ec=".4", label=CLS[i][1]) for i in (1, 2, 3, 4)] + [Patch(fc="#7f3b08", ec="k", label="Ditch filled or plugged")]
    fig.legend(handles=hs, loc="lower center", ncol=3 if not existing else 2, fontsize=7 if not existing else 6, frameon=False)
    save(fig, name)

def maps():
    z = np.load(os.path.join(RES, "class_grids.npz")); 
    pl = [(D.XA, y, f"A-{i+1}") for i, (y, _) in enumerate(D.PLUGS_A)] + [(D.XB, y, f"B-{i+1}") for i, (y, _) in enumerate(D.PLUGS_B)]
    class_map(z["plugs"], z, "map_b_plugs.png", "", plugs=pl)
    class_map(z["backfill"], z, "map_c_backfill.png", "", fills=[(D.XA, 0, D.YA_HEAD), (D.XB, 0, D.SIDE)])
    class_map(z["recommended"], z, "map_requested.png", "", fills=[(D.XA, 0, D.YA_HEAD), (D.XB, 0, 2200)], openings=[(D.XB, 2210, "Fill ends Sta 22+00, El. 1272.66"), (D.XB, 3600, "Ditch stays open")])
    class_map(z["existing"], z, "map_a_existing.png", "", existing=True, per_inch=2000.0)

def site():
    c = cal(); q = np.array(c["q"]); P = D.sheet("Peat_probes"); w = D.sheet("Wells")
    fig, ax = plt.subplots(figsize=(3.5, 3.9)); fig.subplots_adjust(.01, .01, .99, .99)
    ax.add_patch(Rectangle((0, 0), 2640, 5280, fc="#efe6d5")); ax.add_patch(Rectangle((2640, 0), 2640, 5280, fc="#fff3b0"))
    gx, gy = np.meshgrid(np.linspace(0, 5280, 200), np.linspace(0, 5280, 200), indexing="ij")
    cs = ax.contour(gx, gy, D.surface(q, gx, gy), levels=np.arange(1269, 1279), colors=".55", linewidths=.5); ax.clabel(cs, fontsize=5, fmt="%d")
    ax.plot(P.E, P.N, ".", ms=1.6, color=".45"); ax.add_patch(Rectangle((0, 0), 5280, 5280, fill=False, lw=1.2))
    ax.plot([-250, 5530], [-20, -20], color=BLUE, lw=2.6); ax.plot([D.XA] * 2, [0, 5100], color=BLUE, lw=1.2); ax.plot([D.XB] * 2, [0, 6150], color=BLUE, lw=1.2)
    ax.plot(w.E, w.N, "^", ms=3, color=RED); ax.text(760, 2730, "T1", fontsize=7, color=RED); ax.text(4660, 2730, "T2", fontsize=7, color=RED)
    ax.plot(3985, 5435, "s", ms=3.5, color="k"); ax.text(4060, 5435, "8-in tile outlet\nInv. 1273.66", fontsize=5.5, va="center")
    ax.plot([2640] * 2, [5280, 6150], "k--", lw=.6)
    for x, y, t, r in ((1260, 4100, "Lateral A", 90), (3900, 4100, "Lateral B", 90), (2640, -190, "Judicial Ditch 9, flows west", 0), (1300, 5800, "County tax-forfeit", 0), (4850, 5880, "Hayes", 0), (2550, 1450, "peat over clay", 90), (2740, 1450, "peat over sand", 90)):
        ax.text(x, y, t, rotation=r, ha="center" if not r else "right" if x != 2740 else "left", va="center", fontsize=6.2)
    ax.plot([0, 1000], [-420, -420], "k", lw=2); ax.text(1060, -420, "1,000 ft", va="center", fontsize=6); ax.annotate("N", (5050, 5180), xytext=(5050, 4700), ha="center", fontsize=8, arrowprops=dict(arrowstyle="-|>", lw=1))
    ax.set_xlim(-280, 5560); ax.set_ylim(-520, 6180); ax.set_aspect("equal"); ax.axis("off"); save(fig, "site.png")

def hydrographs():
    o = pd.read_csv(os.path.join(RES, "obs_depth_wells.csv"), index_col=0, parse_dates=True); s = pd.read_csv(os.path.join(RES, "sim_depth_wells.csv"), index_col=0, parse_dates=True)
    f = pd.read_csv(os.path.join(RES, "fit_by_well.csv"), index_col=0); W = D.sheet("Wells").set_index("Well")
    ws = [f"T{t}-{i}" for i in range(1, 6) for t in (1, 2)]
    fig, ax = plt.subplots(5, 4, figsize=(6.5, 4.25), sharey="row", gridspec_kw=dict(wspace=.06, hspace=.3)); fig.subplots_adjust(.06, .045, .995, .97)
    for j, c in enumerate(ws):
        r, k = j // 2, (j % 2) * 2
        for i, y in enumerate(("2024", "2025")):
            a = ax[r, k + i]; a.plot(o.loc[y].index, o.loc[y, c], color="k", lw=1.0); a.plot(s.loc[y].index, s.loc[y, c], color=RED, lw=.9)
            a.axhline(1, color=BLUE, lw=.6, ls="--"); a.xaxis.set_major_locator(matplotlib.dates.MonthLocator(bymonth=(5, 7, 9))); a.xaxis.set_major_formatter(matplotlib.dates.DateFormatter("%b"))
            a.tick_params(labelsize=6, length=2, labelbottom=(r == 4))
            if i == 0: a.set_title(f"{c}, {W.loc[c, 'Dist. from ditch edge (ft)']:.0f} ft from Lateral {'A' if c[1]=='1' else 'B'}, RMSE {f.loc[c,'rmse']:.2f} ft", fontsize=6.5, loc="left", pad=2)
            a.text(.98, .04, y, transform=a.transAxes, ha="right", fontsize=6, color=".4")
        ax[r, 0].set_ylim(4.1 if r == 0 else (3.4 if r == 1 else 2.6 if r == 2 else 1.9 if r == 3 else 1.4), -.35)
    fig.text(.008, .5, "Depth to water below peat surface (ft)", rotation=90, va="center", fontsize=7); save(fig, "hydrographs.png")

def reach():
    z = np.load(os.path.join(RES, "cases.npz")); x, y = z["x"], z["y"]; iy = int(np.argmin(abs(y - 2600))); n = list(z["names"])
    p = np.sort(z["ps1"][..., 0], 0)[20][:, iy]; t = np.sort(z["tech"][..., 0], 0)[14][:, iy]; a = json.load(open(os.path.join(RES, "acres.json")))["reach"]
    fig, ax = plt.subplots(1, 2, figsize=(6.5, 2.35), sharey=True); fig.subplots_adjust(.075, .17, .99, .9, wspace=.06)
    for k, (x0, nm, sg) in enumerate(((D.XA, "A", -1), (D.XB, "B", 1))):
        i = (sg * (x - x0) > 6) & (sg * (x - x0) < 900); d = abs(x[i] - x0); o = np.argsort(d)
        ax[k].plot(d[o], p[i][o], color=RED, lw=1.6, label="PS-1 (21st driest-limit of 30 years)"); ax[k].plot(d[o], t[i][o], color=BLUE, lw=1.6, label="Technical standard (15th of 30 years)")
        ax[k].axhline(1, color="k", lw=.7, ls="--"); ax[k].axvline(75, color=".5", lw=1); ax[k].text(82, 3.35, "prospectus\n75 ft", fontsize=6.5, color=".35", va="center")
        for v, c in ((a["tech"][nm], BLUE), (a["ps1"][nm], RED)): ax[k].plot([v], [1], "o", color=c, ms=4); ax[k].annotate(f"{v:.0f} ft", (v, 1), xytext=(-4, 6) if c == BLUE else (6, -10), textcoords="offset points", fontsize=7, color=c, ha="right" if c == BLUE else "left")
        ax[k].set_title(f"Lateral {nm} ({'peat over clay' if nm=='A' else 'peat over sand'})", fontsize=8, loc="left"); ax[k].set_xlabel("Distance from ditch (ft)"); ax[k].set_xlim(0, 900)
    ax[0].set_ylim(3.7, -.1); ax[0].set_ylabel("Depth held for test duration (ft)"); ax[1].plot([], []); h, l = ax[0].get_legend_handles_labels(); l = ["PS-1", "Technical standard"]; ax[1].legend(h, l, frameon=False, fontsize=7, loc="lower right"); save(fig, "reach.png")

def profile_b():
    B = D.sheet("Lateral_B").dropna(subset=["Bank El."]); s = B["Dist. from JD-9 (ft)"]
    fig, ax = plt.subplots(figsize=(6.5, 2.05)); fig.subplots_adjust(.085, .185, .99, .98)
    ax.plot(s, B["Field ground El."], color="#8c510a", lw=1, label="Field ground"); ax.plot(s, B["Bank El."], color="#8c510a", lw=1, ls="--", label="Ditch bank"); ax.plot(s, B["Ditch bed El."], color="k", lw=1, label="Ditch bed")
    ax.plot(s, B["WS El. (Sept 2025)"], color=BLUE, lw=1.2, label="Water surface, Sept 2025")
    for i, (y, c) in enumerate(D.PLUGS_B):
        hi = min((c - 1265.884) / .0013056, 6360); ax.plot([y, hi], [c, c], color=RED if i > 1 else "#1b7837", lw=1.3, zorder=7); ax.text(y - 30, c + .25, f"B-{i+1}\n{c:.2f}", fontsize=6.3, ha="center", va="bottom", color=RED if i > 1 else "#1b7837", bbox=dict(fc="w", ec="none", alpha=.85, pad=.4), zorder=6)
    ax.axvline(5280, color="k", lw=.8, ls=":"); ax.text(5300, 1266.3, "north line", fontsize=6.5); ax.plot(5435, 1273.66, "ks", ms=4); ax.annotate("Hayes tile outlet, 1273.66", (5435, 1273.66), xytext=(5130, 1269.6), fontsize=6.5, arrowprops=dict(arrowstyle="-", lw=.5))
    ax.set_xlim(0, 6400); ax.set_ylim(1265.4, 1279.3); ax.set_xlabel("Distance north of JD-9 along Lateral B (ft)"); ax.set_ylabel("Elevation (ft NAVD 88)"); ax.ticklabel_format(useOffset=False); ax.legend(frameon=False, fontsize=6.5, loc="upper left"); save(fig, "profile_b.png")

def years():
    a = json.load(open(os.path.join(RES, "acres.json")))["by_year"]; y = np.arange(1996, 2026)
    fig, ax = plt.subplots(figsize=(6.5, 2.0)); fig.subplots_adjust(.095, .12, .995, .93)
    ax.bar(y - .2, a["existing"], .4, color=".65", label="Existing conditions"); ax.bar(y + .2, a["recommended"], .4, color="#1b7837", label="Requested layout")
    ax.axhline(640, color="k", lw=.6); ax.text(1995.4, 648, "section, 640 acres", fontsize=6.5); ax.set_xlim(1995.3, 2025.7); ax.set_ylim(0, 760); ax.set_xticks(y[::3]); ax.set_ylabel("Acres meeting\nPS-1 duration"); ax.legend(frameon=False, ncol=2, fontsize=7, loc="upper right", bbox_to_anchor=(1, 1.08)); save(fig, "years.png")

def main():
    for fn in (maps, site, hydrographs, reach, profile_b, years): fn()
if __name__ == "__main__": main()
