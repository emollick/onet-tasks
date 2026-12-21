"""Step 5. Charts for the screen, one PDF, 16:9."""
import os, pickle, numpy as np, pandas as pd, config as C
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.ticker import FuncFormatter
from common import *

COL = {"OTR": "#1f5fa8", "REG": "#d9822b", "LOC": "#2a8c6e"}; INK = "#22313f"; GREY = "#8a949e"; RED = "#c0392b"; LIGHT = "#e6eaee"
NAMES_ = {"OTR": "OTR (over the road)", "REG": "REG (regional)", "LOC": "LOC (local, dedicated)"}
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 17, "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": GREY, "text.color": INK,
                     "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK, "pdf.fonttype": 42})
K_ = FuncFormatter(lambda v, _: f"{v/1000:,.0f}k"); PC = FuncFormatter(lambda v, _: f"{v:.0%}"); USD = FuncFormatter(lambda v, _: f"\\${v:,.0f}")

def page(title, sub, rect=(.085, .14, .86, .62)):
    f = plt.figure(figsize=(16, 9)); f.text(.045, .925, title, fontsize=27, weight="bold", va="center"); f.text(.045, .86, sub, fontsize=17, color="#52606d", va="center")
    return f, (f.add_axes(rect) if rect else None)
def foot(f, t): f.text(.045, .03, t.replace("$", "\\$"), fontsize=12.5, color="#6b7782", va="center")

def run(out, work):
    D, odo, ev, S, cut = pickle.load(open(os.path.join(work, "s1.pkl"), "rb")); R, R3, R4 = (pickle.load(open(os.path.join(work, f"s{i}.pkl"), "rb")) for i in (2, 3, 4))
    th, B, K, U, X, sc = R["th"], R["B"], R3["K"], R4["U"], R4["X"], R4["sc"]; fy0 = ts(C.FY_START); fy = f"FY{(fy0.year + 1) % 100}"
    with PdfPages(os.path.join(out, "pump_charts.pdf")) as pdf:
        # 1 the rule
        f, a = page("Change coolant pumps during C services, by pump miles", "Planned changes over a tractor's life when nothing fails early. New OEM pumps only.", (.2, .2, .74, .56))
        for y, d in zip((2, 1, 0), DUTIES):
            a.barh(y, 600, height=.34, color=LIGHT); T = C.RULE[d] / 1000; p = T
            while p < 600 and 600 - p >= 100 - 1: 
                a.barh(y, 10, left=p - 5, height=.62, color=COL[d]); a.text(p, y + .43, f"{p:,.0f}k", ha="center", fontsize=19, weight="bold", color=COL[d]); p += T
            a.text(-12, y, f"{d}\nevery {T:,.0f}k", ha="right", va="center", fontsize=20, weight="bold", color=COL[d])
        a.axvline(600, color=INK, lw=3); a.text(600, 2.97, "trade", ha="center", va="bottom", fontsize=17, weight="bold"); a.set_xlim(0, 615); a.set_ylim(-.5, 2.95); a.set_yticks([]); a.spines["left"].set_visible(False)
        a.set_xlabel("Tractor miles (thousands)"); a.set_xticks(range(0, 601, 50))
        f.text(.045, .078, "Count miles from the day the pump went in.  Near trade, change fewer: at the 500k C only pumps at 250k or more, at the 550k C only 300k or more.", fontsize=14)
        foot(f, "A reman pump already on a tractor stays until it fails, then a new OEM pump goes in."); pdf.savefig(f); plt.close(f)

        # 2 history
        e = ev[ev.fail].copy(); ends = [cut - pd.DateOffset(years=i) for i in range(4, -1, -1)]
        h = [((e.opened > b - pd.DateOffset(years=1)) & (e.opened <= b)) for b in ends]; rd = [int(e[m].road.sum()) for m in h]; sh = [int((~e[m].road).sum()) for m in h]
        f, a = page(f"More than half of failed pumps die on the road, {min(rd)} to {max(rd)} a year", f"Failed coolant pumps, 12 months ending {cut:%B} {cut.day} of each year")
        x = np.arange(5); a.bar(x, rd, color=RED, width=.6); a.bar(x, sh, bottom=rd, color="#b9c2cb", width=.6); a.set_xticks(x, [f"{b.year}" for b in ends]); a.set_ylabel("Pumps")
        for i in x: a.text(i, rd[i] / 2, rd[i], ha="center", va="center", color="white", weight="bold", fontsize=23); a.text(i, rd[i] + sh[i] / 2, sh[i], ha="center", va="center", fontsize=20)
        a.text(4.4, rd[4] / 2, "On the road", color=RED, weight="bold", va="center"); a.text(4.4, rd[4] + sh[4] / 2, "Caught in\nour shops", color="#52606d", weight="bold", va="center"); a.set_xlim(-.5, 5.3)
        foot(f, f"Road includes units towed to a terminal and finished there. Stops at {cut:%m/%d/%Y}: later vendor invoices are still arriving."); pdf.savefig(f); plt.close(f)

        # 3 life by duty
        f, a = page("New pumps wear out, and local duty wears them out soonest", "Share of new OEM pumps that have failed, by pump miles"); g = np.arange(0, 500001, 5000)
        for d in DUTIES:
            t, Hh, V, n = R["NA"][d]; k = n >= 15; a.step(np.r_[0, t[k]], np.r_[0, 1 - np.exp(-Hh[k])], where="post", color=COL[d], lw=1.6, alpha=.75)
            y = 1 - np.exp(-cumhaz(th, d, 0, g)); bs = np.array([1 - np.exp(-cumhaz(b, d, 0, g)) for b in B]); a.fill_between(g, *np.quantile(bs, [.025, .975], axis=0), color=COL[d], alpha=.14, lw=0); a.plot(g, y, color=COL[d], lw=4)
            a.text(505000, y[-1] + {"OTR": -.02, "REG": 0, "LOC": .02}[d], d, color=COL[d], weight="bold", va="center", fontsize=21)
        for d in DUTIES: i = 60; y = 1 - np.exp(-cumhaz(th, d, 0, 3e5)); a.plot(3e5, y, "o", ms=11, color=COL[d]); a.text(3.06e5, y - .012, f"{y:.0%}", ha="left", va="top", color=COL[d], weight="bold", fontsize=19, bbox=dict(fc="white", ec="none", alpha=.8, pad=1))
        a.axvline(3e5, color=GREY, ls=":", lw=1.5); a.xaxis.set_major_formatter(K_); a.yaxis.set_major_formatter(PC); a.set_xlim(0, 535000); a.set_ylim(0, 1); a.set_xlabel("Miles on the pump"); a.set_ylabel("Failed by this mileage")
        foot(f, "Thin line: what happened. Thick line: fitted curve. Shaded: 95% range. Failures caught in the shop count as failures; campaign and while-apart changes do not."); pdf.savefig(f); plt.close(f)

        # 4 reman
        rm = R["reman"].set_index("group"); r_, n_ = rm.loc["Reman, fitted by our shops"], rm.loc["New OEM, all"]
        f, a = page(f"By 100k miles {r_.p_100k:.0%} of reman pumps have failed, and {n_.p_100k:.0%} of new ones", "Replacement pumps fitted since June 2022: share failed by pump miles")
        for k, c, lab in (("REMAN", RED, "Reman"), ("NEW", INK, "New OEM")):
            t, Hh, V, n = R["NAr"][k]; m = (n >= 20) & (t <= 2e5); lo, hi = Hh[m] - 1.96 * V[m] ** .5, Hh[m] + 1.96 * V[m] ** .5; xs = np.r_[0, t[m]]
            a.fill_between(xs, np.r_[0, 1 - np.exp(-np.maximum(lo, 0))], np.r_[0, 1 - np.exp(-hi)], step="post", color=c, alpha=.14, lw=0); a.step(xs, np.r_[0, 1 - np.exp(-Hh[m])], where="post", color=c, lw=4)
            last = min(xs[-1], 2e5); a.text(last + 2500, 1 - np.exp(-Hh[m][min(np.searchsorted(t[m], last, "right") - 1, m.sum() - 1)]), lab, color=c, weight="bold", fontsize=22, va="center")
        a.set_xlim(0, 222000); a.set_xticks(range(0, 200001, 50000)); a.set_ylim(0, .42); a.xaxis.set_major_formatter(K_); a.yaxis.set_major_formatter(PC); a.set_xlabel("Miles on the pump"); a.set_ylabel("Failed by this mileage")
        for m in (50, 100, 150): a.axvline(m * 1000, color=GREY, ls=":", lw=1.2)
        be = R3["breakeven"]; foot(f, f"{int(r_.pumps)} reman and {int(n_.pumps)} new pumps. Reman saves $274 at the parts counter; extra failures use that up after about {be['LOC']/1000:.0f}k to {be['OTR']/1000:.0f}k miles, depending on duty."); pdf.savefig(f); plt.close(f)

        # 5 cost by interval
        tb = R3["table"]; f, a = page("A schedule cuts pump cost per tractor by 35% to 40%", "Expected pump cost for one tractor, delivery to the 600,000-mile trade", (.085, .165, .86, .6))
        xs = [100, 150, 200, 250, 300, 350, 400, 450, 500]
        for d in DUTIES:
            q = tb[(tb.duty == d) & (tb.policy == "schedule, new pumps only")].set_index("interval").cost; y = [q[x_ * 1000.0] for x_ in xs]; b = tb[(tb.duty == d) & tb.policy.str.startswith("as we are")].cost.iloc[0]
            a.plot(xs, y, "-o", color=COL[d], lw=3.5, ms=8); T = C.RULE[d] / 1000; a.plot(T, q[T * 1000.0], "o", ms=24, mfc="none", mec=COL[d], mew=4); a.plot(560, b, "D", ms=13, color=COL[d])
            a.text(572, b + {"OTR": 0, "REG": -75, "LOC": 75}[d], f"{d}  \\${b:,.0f}", color=COL[d], weight="bold", va="center")
            a.text(T, q[T * 1000.0] + {"OTR": -330, "REG": -420, "LOC": 330}[d], f"{d} \\${q[T*1000.0]:,.0f}", color=COL[d], weight="bold", ha="center", va="center")
        a.set_ylim(2000, 5000); a.set_xlim(90, 650); a.set_xticks(xs + [560], [f"{x_}k" for x_ in xs] + ["No schedule\n(as we are)"]); a.yaxis.set_major_formatter(USD); a.set_xlabel("Change the pump when it reaches", labelpad=-8, x=.36); a.set_ylabel("Cost per tractor")
        foot(f, "Circled: recommended. Downtime is included at $780 a day. Vertical axis starts at $2,000."); pdf.savefig(f); plt.close(f)

        # 6 slots
        L = R3["load"].set_index("policy"); rows = [("No schedule", "As we are: no schedule, reman in the shops"), ("300k for everybody", "300,000 for every duty"), ("OTR 300k,\nREG and LOC 200k", "Recommended: OTR 300,000, REG and LOC 200,000"), ("200k for everybody", "200,000 for every duty")]
        f, a = page("OTR at 300k keeps the work inside 25 jobs a month", "Planned pump jobs a month in the long run, and what pumps cost the fleet per year", (.27, .17, .6, .6))
        for i, (lab, k) in enumerate(rows[::-1]):
            v = L.loc[k]; c = COL["OTR"] if "REG" in lab else "#b9c2cb"; a.barh(i, v.planned_month, color=c, height=.58); a.text(max(v.planned_month, 0) + (3.2 if "REG" in lab else .6), i, f"{v.planned_month:.0f} a month" if v.planned_month else "0", va="center", fontsize=18, weight="bold")
            a.text(52, i, f"\\${v.cost_year/1000:,.0f}k", va="center", ha="right", fontsize=21, weight="bold")
        a.set_yticks(range(4), [r[0] for r in rows[::-1]], fontsize=18); a.plot([C.SLOTS_PER_MONTH] * 2, [-.5, 3.45], color=RED, lw=3, ls="--"); a.text(C.SLOTS_PER_MONTH, 3.62, "shop limit 25", color=RED, weight="bold", ha="center"); a.text(52, 3.62, "Cost a year", ha="right", weight="bold")
        a.set_xlim(0, 52.5); a.set_ylim(-.5, 3.85); a.set_xticks(range(0, 36, 5)); a.set_xlabel("Planned pump jobs a month", loc="left"); foot(f, "Long run, once the backlog is cleared. Cost includes breakdowns, shop repairs, planned jobs and downtime."); pdf.savefig(f); plt.close(f)

        # 7 forecast
        a_, b_ = sc["as_is"], sc["recommended"]; qq = lambda r: (r["road"].sum(1).mean(), *np.quantile(r["road"].sum(1), [.025, .975]))
        A, Bq = qq(a_), qq(b_); f, a = page(f"{fy}: {A[0]:.0f} road breakdowns as we are, {Bq[0]:.0f} with the plan", "Tractors owned today, April 2026 through March 2027", (.085, .14, .38, .62))
        f.texts[1].set_text(f"Tractors owned today, {fy0:%B %Y} through {fy0 + pd.DateOffset(months=11):%B %Y}")
        for i, (q, c) in enumerate(((A, RED), (Bq, COL["OTR"]))):
            a.bar(i, q[0], color=c, width=.55); a.errorbar(i, q[0], yerr=[[q[0] - q[1]], [q[2] - q[0]]], color=INK, lw=3, capsize=12, capthick=3); a.text(i, q[0] / 2, f"{q[0]:.0f}", ha="center", va="center", color="white", fontsize=36, weight="bold"); a.text(i, q[2] + 6, f"{q[1]:.0f} to {q[2]:.0f}", ha="center", fontsize=18)
        a.set_xticks([0, 1], ["As we are", "With the plan"], fontsize=19); a.set_ylabel("Road breakdowns"); a.set_ylim(0, 225); a.set_xlim(-.5, 1.5)
        a2 = f.add_axes((.59, .14, .37, .62)); bot = [0, 0]; m = lambda r, k: r[k].sum(1).mean()
        parts = [("Road", [m(a_, "road") * K["road"]["total"], m(b_, "road") * K["road"]["total"]], RED), ("Shop repair", [m(a_, "shop") * K["shop_unplanned"]["total"] - m(a_, "shop_reman") * 274, m(b_, "shop") * K["shop_unplanned"]["total"]], "#b9c2cb"), ("Planned", [0, m(b_, "planned") * K["planned_C"]["total"]], "#5b9bd5")]
        for n_k, v, c in parts:
            a2.bar([0, 1], v, bottom=bot, color=c, width=.55)
            for i in (0, 1):
                if v[i] > 0: a2.text(i, bot[i] + v[i] / 2, f"{n_k}\n\\${v[i]/1000:,.0f}k", ha="center", va="center", fontsize=16, color="white" if c == RED else INK, weight="bold")
            bot = [bot[0] + v[0], bot[1] + v[1]]
        for i in (0, 1): a2.text(i, bot[i] + 20000, f"\\${bot[i]/1000:,.0f}k", ha="center", fontsize=22, weight="bold")
        a2.set_xticks([0, 1], ["As we are", "With the plan"], fontsize=19); a2.set_ylim(0, 1.25e6); a2.set_xlim(-.5, 1.5); a2.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"\\${v/1000:,.0f}k")); a2.set_title("All pump costs", fontsize=19, weight="bold", loc="left")
        foot(f, "Black bars: 95% range. Year one pays for 300 planned jobs, so total dollars barely move; breakdowns do."); pdf.savefig(f); plt.close(f)

        # 8 who goes first
        Lx = X[X.scheduled].merge(U, left_on="i", right_index=True).sort_values(["month", "saving"], ascending=[True, False]); mo = [fy0 + pd.DateOffset(months=i) for i in range(12)]
        f, a = page(f"Who goes first: {C.SLOTS_PER_MONTH} tractors a month, starting in {fy0:%B}", "Planned pump jobs by shop and month; each is done at the tractor's own C service", (.07, .14, .52, .62)); bt = np.zeros(12)
        for s, c in zip(("NSH", "ATL", "DAL"), ("#34495e", "#7f9bb3", "#c9d5df")):
            v = np.array([((Lx.month == i) & (Lx.domicile == s)).sum() for i in range(12)]); a.bar(range(12), v, bottom=bt, color=c, width=.72)
            for i in range(12): a.text(i, bt[i] + v[i] / 2, v[i], ha="center", va="center", color="white" if s != "DAL" else INK, fontsize=15, weight="bold")
            bt += v
        a.set_xticks(range(12), [f"{d:%b}" for d in mo]); a.set_ylabel("Jobs"); a.set_ylim(0, 29)
        for s, c, x_ in zip(("NSH", "ATL", "DAL"), ("#34495e", "#7f9bb3", "#c9d5df"), (0, 2.2, 4.4)): a.add_patch(plt.Rectangle((x_ - .35, 26.5), .5, 1.4, color=c)); a.text(x_ + .3, 27.2, s, va="center", fontsize=16)
        f.text(.635, .765, f"{fy0:%B}, in order", fontsize=21, weight="bold"); g = Lx[Lx.month == 0].reset_index(drop=True)
        for i, r in g.iterrows():
            x_, y_ = .635 + .17 * (i // 13), .715 - .045 * (i % 13); f.text(x_, y_, f"{i+1}", fontsize=15, color=GREY); f.text(x_ + .026, y_, f"{r.unit_no}", fontsize=18, weight="bold", color=COL[r.duty]); f.text(x_ + .073, y_, f"{r.duty}  {r.domicile}", fontsize=15)
        foot(f, f"The other {len(Lx) - len(g)} units and the reserve list are in the workbook. Dates come from each tractor's recent miles, so some will move."); pdf.savefig(f); plt.close(f)
    print("step 5: charts done", rd, sh)
