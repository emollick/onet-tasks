"""Step 4. Charts for Maintenance Council, one PDF."""
import json, numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
import config as C
import pumplib as P

W = C.WORK
M, R = json.load(open(W / "model.json")), json.load(open(W / "policy.json"))
surv, pol, fl = (pd.read_pickle(W / f"{n}.pkl") for n in ("surv", "policy", "fleet"))
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 15, "text.parse_math": False, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.edgecolor": "#888", "axes.labelcolor": "#333", "xtick.color": "#333", "ytick.color": "#333"})
NAVY, TEAL, ORG, RED, GREY = "#1F3A5F", "#2A9D8F", "#E08E2B", "#C0392B", "#8A8F98"
DC = {"OTR": NAVY, "REG": TEAL, "LOC": ORG}; DN = {"OTR": "Over the road", "REG": "Regional", "LOC": "Local"}
pdf = PdfPages(C.OUT / "coolant_pump_charts.pdf")


def page(title, sub, foot):
    fig = plt.figure(figsize=(13.33, 7.5))
    fig.text(.06, .925, title, fontsize=25, fontweight="bold", color="#1b1b1b", va="center")
    fig.text(.06, .868, sub, fontsize=15, color="#555", va="center")
    fig.text(.06, .03, foot, fontsize=10.5, color="#777", va="center")
    return fig


def done(fig):
    pdf.savefig(fig); plt.close(fig)


# 1 --- wear-out
fig = page("New pumps rarely fail before 200,000 miles, then they go fast",
           "Share of new pumps that have failed by each mileage, if nobody changes them first",
           "Curves are the fitted model; shading is the 95% range. Work orders July 2020 to October 2025, 1,225 new-pump failures.")
ax = fig.add_axes([.08, .13, .74, .67])
x = surv.miles / 1e3
for d in P.DUTIES:
    ax.plot(x, surv[f"new_{d}"] * 100, color=DC[d], lw=3.5); ax.fill_between(x, surv[f"new_{d}_lo"] * 100, surv[f"new_{d}_hi"] * 100, color=DC[d], alpha=.13, lw=0)
    v = surv[f"new_{d}"].iloc[-1] * 100; ax.text(404, v, f"{DN[d]}\n{v:.0f}%", color=DC[d], va="center", fontweight="bold")
ax.axvline(200, color="#333", lw=2, ls="--"); r = surv[surv.miles == 200_000].iloc[0]
ax.text(196, 66, "Change here:\n200,000 miles", ha="right", fontsize=17, fontweight="bold")
ax.text(196, 50, f"Failed by then:\nOver the road {r.new_OTR*100:.0f}%\nRegional {r.new_REG*100:.0f}%\nLocal {r.new_LOC*100:.0f}%", ha="right", va="center", color="#444")
ax.set_xlim(0, 400); ax.set_ylim(0, 90); ax.set_xlabel("Miles on the pump (thousands)"); ax.yaxis.set_major_formatter("{x:.0f}%"); ax.grid(axis="y", alpha=.25)
done(fig)

# 2 --- reman
f = pd.read_csv(C.OUT / "pump_modeling_file.csv")
Z = f[(f.install_known == 1) & (f.pump_no > 1) & (pd.to_datetime(f.install_date) >= pd.Timestamp(M["first_reman"]))]
pu = Z.groupby("pump_id").agg(s=("supply", "first"), mi=("pump_mi_end", "max"), e=("failed", "max"))
fig = page("Reman pumps fail early; new pumps don't",
           "Share of replacement pumps that have failed, by miles since they were fitted (installs since June 2022)",
           "Steps are what happened (Kaplan-Meier), 442 reman and 515 new replacement pumps; stops where fewer than 25 pumps are left. Shading is the 95% range.")
ax = fig.add_axes([.08, .13, .86, .67])
for s, c in (("REMAN", RED), ("NEW", NAVY)):
    q = pu[pu.s == s].sort_values("mi"); n = len(q); at = n - np.arange(n); S = np.cumprod(1 - q.e.values / at)
    g = np.cumsum(q.e.values / np.maximum(at * (at - q.e.values), 1)); k = at >= 25
    se = np.sqrt(g) / np.abs(np.log(np.clip(S, 1e-9, 1 - 1e-9)))
    lo, hi = S ** np.exp(1.96 * se), S ** np.exp(-1.96 * se)
    X = np.r_[0, q.mi.values[k] / 1e3]; Y = np.r_[0, (1 - S[k]) * 100]
    ax.step(X, Y, where="post", color=c, lw=3.5)
    m = np.r_[False, q.e.cumsum().values[k] > 1]
    ax.fill_between(X[m], (1 - hi[k])[m[1:]] * 100, (1 - lo[k])[m[1:]] * 100, step="post", color=c, alpha=.13, lw=0)
    at100 = np.interp(100, X, Y); print(s, "failed by 100k", at100, "last", X[-1], Y[-1], "events", q.e.sum())
    ax.plot([100], [at100], "o", color=c, ms=10)
    ax.annotate(f"{'Reman' if s=='REMAN' else 'New'}: {at100:.0f}% failed\nby 100,000 miles", (100, at100), (62, at100 + 7) if s == "REMAN" else (125, 13), color=c, fontsize=17, fontweight="bold", ha="center")
ax.set_xlim(0, 225); ax.set_ylim(0, 45); ax.set_xlabel("Miles since the pump was fitted (thousands)"); ax.yaxis.set_major_formatter("{x:.0f}%"); ax.grid(axis="y", alpha=.25)
done(fig)

# 3 --- mileage comparison
t = pol[(pol.trade_mi == C.TRADE_MI) & (pol.duty == "FLEET")].copy()
t = t[(t.rule_mi.isna()) | (t.rule_mi <= 500_000)]
t["o"] = t.rule_mi.fillna(9e9); t = t.sort_values("o")
fig = page("200,000 miles is the cheapest point to change a pump",
           "Expected pump cost per tractor, new to 600,000-mile trade, by the mileage at which we change it at a C service",
           "Fleet mix of duties. 200,000 is also the low point for each duty on its own. Costs: B. Sullivan sheet, rev. 02/20/2026, out-of-service time included.")
ax = fig.add_axes([.08, .19, .86, .61]); lab = [f"{int(m/1e3)}k" if pd.notna(m) else "Never\n(today)" for m in t.rule_mi]
cs = R["costs"]; pl = t.planned * cs["c_service"]["total"]; sh = t.shop * cs["shop"]["total"]; rd = t.road * cs["road"]["total"]
i = np.arange(len(t))
ax.bar(i, rd, color=RED, width=.68, label="Road breakdowns"); ax.bar(i, sh, bottom=rd, color=ORG, width=.68, label="Failures caught in our shops"); ax.bar(i, pl, bottom=rd + sh, color=TEAL, width=.68, label="Planned changes")
for a, c, m in zip(i, t.cost, t.rule_mi):
    ax.text(a, c + 70, f"${c:,.0f}", ha="center", fontweight="bold" if m == 200_000 else "normal", fontsize=18 if m == 200_000 else 14)
ax.set_xticks(i, lab); ax.get_xticklabels()[2].set_fontweight("bold"); ax.set_ylim(0, 6400); ax.yaxis.set_major_formatter("${x:,.0f}"); ax.set_xlabel("Change the pump at the first C service at or past this many miles on the pump")
ax.legend(frameon=False, ncol=3, loc="upper center", fontsize=14); ax.grid(axis="y", alpha=.25); ax.set_axisbelow(True)
done(fig)

# 4 --- FY27
fc = R["fc"]; A, B = fc["carry_on"], fc["recommended"]
fig = page(f"The plan: about {round(A['road'][0]-B['road'][0], -1):.0f} fewer pump road breakdowns in year one",
           "FY27 (April 2026 to March 2027), the 1,431 tractors we own today. Lines show the 95% range.",
           "Year one costs about the same either way: the planned changes are paid for up front, and most of the benefit comes after March 2027.")
ax = fig.add_axes([.08, .15, .34, .62]); ax2 = fig.add_axes([.53, .15, .42, .62])
for a, z, c in ((0, A, GREY), (1, B, TEAL)):
    m, lo, hi = z["road"]; ax.bar(a, m, color=c, width=.62); ax.errorbar(a, m, [[m - lo], [hi - m]], color="#222", capsize=9, lw=2)
    ax.text(a, m * .45, f"{m:.0f}", ha="center", color="white", fontsize=36, fontweight="bold"); ax.text(a + .06, hi - 3, f"{lo:.0f} to {hi:.0f}", ha="left", fontsize=13)
ax.set_xticks([0, 1], ["Carry on\nas we are", "Do the plan"]); ax.set_ylim(0, 215); ax.set_title("Pump road breakdowns", fontsize=17, loc="left"); ax.grid(axis="y", alpha=.25); ax.set_axisbelow(True)
for a, z in ((0, A), (1, B)):
    b0 = 0
    for q, c, nm in (("cost_road", RED, "Road"), ("cost_shop", ORG, "Shop"), ("cost_planned", TEAL, "Planned")):
        v = z[q][0] / 1e3
        if v > 0: ax2.bar(a, v, bottom=b0, color=c, width=.62); ax2.text(a, b0 + v / 2, f"{nm} ${v:,.0f}k", ha="center", va="center", color="white", fontsize=14, fontweight="bold")
        b0 += v
    ax2.text(a, b0 + 20, f"${b0:,.0f}k", ha="center", fontsize=18, fontweight="bold")
    ax2.text(a, b0 + 95, f"range ${z['cost_total'][1]/1e3:,.0f}k to ${z['cost_total'][2]/1e3:,.0f}k", ha="center", fontsize=12, color="#555")
ax2.set_xticks([0, 1], ["Carry on\nas we are", "Do the plan"]); ax2.set_ylim(0, 1300); ax2.yaxis.set_major_formatter("${x:,.0f}k"); ax2.set_title("Total pump cost, out-of-service time included", fontsize=17, loc="left"); ax2.grid(axis="y", alpha=.25); ax2.set_axisbelow(True)
done(fig)

# 5 --- shop load
L = fl[fl.plan_month >= 0]; mo = pd.date_range(C.PROGRAM_START, periods=12, freq="MS")
t = L.groupby(["plan_month", "domicile"]).size().unstack(fill_value=0)
fig = page("The first year: 25 pump jobs a month, biggest savings first",
           "Planned pump changes at C services, by the tractor's home shop",
           f"300 tractors, each with at least {L.plan_pump_mi.min()/1e3:.0f},000 miles on the pump by then. Month is when each should reach its C service. Unit numbers are in the workbook.")
ax = fig.add_axes([.06, .13, .88, .66]); b0 = np.zeros(12)
for s, c, nm in (("NSH", NAVY, "Nashville"), ("ATL", TEAL, "Atlanta"), ("DAL", ORG, "Dallas")):
    v = t[s].values; ax.bar(range(12), v, bottom=b0, color=c, width=.72, label=f"{nm} ({v.sum()})")
    for a, (p, q) in enumerate(zip(v, b0)): ax.text(a, q + p / 2, p, ha="center", va="center", color="white", fontsize=17, fontweight="bold")
    b0 += v
ax.set_xticks(range(12), [m.strftime("%b\n%Y") if m.month in (4, 1) else m.strftime("%b") for m in mo]); ax.set_ylim(0, 30); ax.set_yticks([0, 5, 10, 15, 20, 25]); ax.legend(frameon=False, ncol=3, loc="upper center"); ax.spines["left"].set_visible(False); ax.grid(axis="y", alpha=.25); ax.set_axisbelow(True)
done(fig)

# 6 --- track record
fig = page("Would this have called the last three years? Yes, slightly high",
           "Each year: model fitted only on earlier data, then compared with the road breakdowns that followed",
           "Tractors owned at the start of each year. Dots are the forecast, lines its 95% range, diamonds what happened.")
ax = fig.add_axes([.08, .13, .86, .66])
for a, z in enumerate(M["backtest"]):
    m, lo, hi = z["road_pred"]; ax.errorbar(a - .08, m, [[m - lo], [hi - m]], fmt="o", color=NAVY, ms=14, lw=3, capsize=10); ax.text(a - .13, m, f"{m:.0f}", ha="right", va="center", color=NAVY, fontsize=18)
    ax.plot(a + .08, z["road_actual"], "D", color=RED, ms=14); ax.text(a + .14, z["road_actual"], z["road_actual"], va="center", color=RED, fontsize=20, fontweight="bold")
ax.plot([], [], "o", color=NAVY, ms=12, label="Forecast and range"); ax.plot([], [], "D", color=RED, ms=12, label="Actual")
ax.set_xticks(range(3), [f"{pd.Timestamp(z['start']):%b %Y} to\n{pd.Timestamp(z['end']):%b %Y}" for z in M["backtest"]]); ax.set_xlim(-.5, 2.5); ax.set_ylim(0, 200); ax.set_ylabel("Pump road breakdowns"); ax.legend(frameon=False, loc="lower right", ncol=2); ax.grid(axis="y", alpha=.25)
done(fig)
pdf.close()
