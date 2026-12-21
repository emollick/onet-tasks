"""The memo's chart: logged finish times, then the forecast with and without the plan."""
import sys
import matplotlib

matplotlib.use("Agg")
import matplotlib.dates as md
import matplotlib.pyplot as plt
from common import *

out = Path(sys.argv[2])
ft, fc = pd.read_csv(out / "finish_times.csv"), pd.read_csv(out / "forecast.csv")
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8})
fig, ax = plt.subplots(figsize=(6.9, 2.5), dpi=220)
hr = lambda s: s / 3600 - 1.5
day = lambda b: pd.to_datetime(b) + pd.Timedelta(days=1)
a, b = fc[fc.case == "nothing"], fc[fc.case == "plan"]
ax.plot(day(ft.batch_date), hr(ft.finish_s), ".", color="#5C6B75", ms=4)
ax.plot(day(a.batch_date), hr(a.NP020), ".", color="#B5412B", ms=4)
ax.plot(day(b.batch_date), hr(b.NP020), ".", color="#1F6F8B", ms=4)
ax.plot([pd.Timestamp("2025-10-31"), pd.Timestamp("2026-07-03")], [3.75, 3.75], color="black", lw=0.9)
ax.text(pd.Timestamp("2026-07-05"), 3.75, "03:45\ncommitment", va="center", fontsize=7.5)
ax.text(pd.Timestamp("2025-11-25"), 1.55, "Logged", color="#5C6B75", ha="center")
ax.text(pd.Timestamp("2026-05-02"), 6.55, "Do nothing (forecast)", color="#B5412B", ha="right")
ax.text(pd.Timestamp("2026-04-22"), 1.55, "With the plan (forecast)", color="#1F6F8B", ha="center")
for x, n in (("2026-04-15", "Apr 15"), ("2026-05-13", "May 13"), ("2026-06-10", "Jun 10")):
    y = hr(b[b.batch_date == (pd.Timestamp(x) - pd.Timedelta(days=1)).strftime("%Y-%m-%d")].NP020.iloc[0])
    ax.annotate(n, (pd.Timestamp(x), y), xytext=(0, 5), textcoords="offset points", ha="center", fontsize=7, color="#1F6F8B")
ax.set_ylim(1.2, 8.3)
ax.set_yticks(range(2, 9), [f"0{k}:00" for k in range(2, 9)])
ax.xaxis.set_major_locator(md.MonthLocator())
ax.xaxis.set_major_formatter(lambda x, _: f"{md.num2date(x):%b} {md.num2date(x).day}")
ax.set_xlim(pd.Timestamp("2025-10-31"), pd.Timestamp("2026-07-31"))
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.grid(axis="y", color="#E3E8EB", lw=0.6)
ax.set_axisbelow(True)
fig.tight_layout(pad=0.3)
fig.savefig(out / "chart.png")
