"""Forecast every batch night from 15 February to 29 June 2026, with and without the plan,
and test which maintenance windows can hold the partition rebuild."""
import sys
import openpyxl
from common import *

inp, out = Path(sys.argv[1]), Path(sys.argv[2])
TRIES = int(sys.argv[3]) if len(sys.argv) > 3 else 1000
h, p, L = load(inp)
S, M = Sched(inp), Model(p)
LATE = READY_BY["NP020"]

# The plan. Each date is the first batch night that runs with the change in place.
PRIORITY_ON = "2026-02-20"  # CR-0421 as changed, Friday
BOUNDARY_ON = "2026-02-22"  # CR-0418, Sunday window, that night's batch
PRICE_ON = "2026-03-04"  # CR-0423, Wednesday release
TEMPDB_ON = "2026-03-08"  # CR-0415, Sunday window, that night's batch
PATCH_MOVED = "2026-04-01"  # added action: first patch night after the freeze is 14 April
PATCH = [d.strftime("%Y-%m-%d") for d in pd.date_range("2026-02-15", "2026-06-29", freq="WOM-2TUE")]
trial = pd.read_csv(out / "slot_trial.csv")
# eight slots: the six-slot slow-down, stretched by 8/6 because the trial moved no more work in total
SLOW8_CPU, SLOW8_READ = trial.cpu_factor.iloc[0] * 8 / 6, trial.read_factor.iloc[0] * 8 / 6
ahead = {j: (5 if j in S.buydesk_chain else q) for j, q in S.prio.items()}

# ---- order lines per night: planning's week, split by the last six full weeks --------------
ws = openpyxl.load_workbook(inp / "order_volume_forecast.xlsx", data_only=True)["Weekly order lines"]
weeks = [(r[0].value, r[1].value) for r in ws.iter_rows(min_row=5) if hasattr(r[0].value, "year")]
x = pd.DataFrame(dict(lines=L, d=pd.to_datetime(L.index)), index=L.index)
x["dow"] = (x.d.dt.weekday + 1) % 7
x["week"] = x.d - pd.to_timedelta(x.dow, unit="D")
six = x[x.week >= "2026-01-04"].pivot(index="week", columns="dow", values="lines")
share = six.div(six.sum(axis=1), axis=0)
split_sd = (share / share.mean() - 1).stack().std()
split = (share.mean() / share.mean().sum()).values
pd.DataFrame(dict(night=["Sun", "Mon", "Tue", "Wed", "Thu", "Fri"], share=split)).to_csv(out / "weekday_split.csv", index=False)
F, week_of = {}, {}
for w, v in weeks:
    for i in range(6):
        d = (pd.Timestamp(w) + pd.Timedelta(days=i)).strftime("%Y-%m-%d")
        if "2026-02-15" <= d <= "2026-06-29":
            F[d], week_of[d] = v * split[i], w


def settings(d, case):
    """What is in place on batch night d."""
    plan = case != "nothing"
    off = {"plan without 0423": "0423", "plan without 0415": "0415", "plan without 0421": "0421", "plan without 0418": "0418"}.get(case)
    return dict(
        fleet=True,
        gap=not (plan and d >= BOUNDARY_ON and off != "0418"),
        temp="old" if plan and d >= TEMPDB_ON and off != "0415" else "new",
        prio=ahead if plan and d >= PRIORITY_ON and off != "0421" else S.prio,
        price=0.5 if plan and d >= PRICE_ON and off != "0423" else 1.0,
        snapshot=0.35 if case == "plan plus 0419" and d >= "2026-04-22" else 1.0,
        slots=8 if case == "plan plus 0416" and d >= "2026-02-20" else S.slots,
        read_factor=0.4 if case in ("plan plus flash", "flash only") and d >= "2026-04-12" else 1.0,
        patch_moved=case == "plan plus patch move" and d >= PATCH_MOVED)


def settings_case(d, case):
    if case == "undo January":  # old tempdb drives, boundaries in place, no fleet jobs, from 16 February
        s = settings(d, "nothing")
        s.update(gap=False, temp="old", fleet=False)
        return s
    if case == "flash only":
        s = settings(d, "nothing")
        s["read_factor"] = 0.4 if d >= "2026-04-12" else 1.0
        return s
    return settings(d, case)


_cache = {}


def open_lines(lines):
    """Order lines held in the open event partition on each night: since 1 January, or month to date."""
    if id(lines) not in _cache:
        _cache.clear()
        k = pd.Series(lines).sort_index()["2026-01-01":]
        _cache[id(lines)] = dict(gap=k.cumsum().to_dict(), month=k.groupby(lambda d: d[:7]).cumsum().to_dict(), keep=lines)
    return _cache[id(lines)]


def run(d, s, lines, noise=None):
    part = open_lines(lines)["gap" if s["gap"] else "month"][d]
    dur = {}
    cpu_f, read_f = (SLOW8_CPU, SLOW8_READ * s["read_factor"]) if s["slots"] == 8 else (1.0, s["read_factor"])
    for i, j in enumerate(S.jobs):
        if j in FLEET and not s["fleet"]:
            continue
        sec = M.seconds(j, lines[d], part, "new", s["temp"], read_f, cpu_f)
        sec *= s["price"] if j == "NA040" else s["snapshot"] if j == "NA050" else 1.0
        if noise:
            sec *= noise["job"][i]
            if noise["fail"][i] < FAIL_P:
                sec += FAIL_SHARE * sec + 120
        dur[j] = sec
    rel = {j: 0 for j in S.clock if j in dur}
    patched = d in PATCH and not s["patch_moved"]
    rel["NX010"] = noise["patch" if patched else "file"] if noise else (M.file_patch if patched else M.file_normal)
    return replay(dur, rel, s["prio"], S.pred, s["slots"])[1]


hist = {d: float(v) for d, v in L.items()}
central = {**hist, **F}
CASES = ["nothing", "plan", "plan plus patch move", "plan without 0418", "plan without 0421", "plan without 0423",
         "plan without 0415", "plan plus flash", "plan plus 0419", "plan plus 0416", "flash only", "undo January"]
rows = []
for case in CASES:
    for d in F:
        en = run(d, settings_case(d, case), central)
        rows.append(dict(case=case, batch_date=d, order_lines=F[d], patch_night=d in PATCH, **{q: en.get(q, np.nan) for q in READY_BY}))
r = pd.DataFrame(rows)
r["morning"] = r.batch_date.map(morning)
r["month"] = r.morning.dt.strftime("%Y-%m")
r["late"] = r.NP020 > LATE
r.to_csv(out / "forecast.csv", index=False)

# what A_ITEM_DAY should take on the first night after the rebuild: the test of CR-0418
d = BOUNDARY_ON
m_lines = sum(v for k, v in central.items() if d[:7] + "-01" <= k <= d)
chk = M.seconds("NA010", central[d], m_lines) / 60
pd.DataFrame([dict(batch_date=d, item_day_min=chk)]).to_csv(out / "next_check.csv", index=False)

# ---- the same forecast with volumes 4% above planning's figure ------------------------------
high = {**hist, **{d: v * 1.04 for d, v in F.items()}}
s4 = []
for case in ("plan", "plan without 0423", "plan plus patch move"):
    for d in F:
        e = run(d, settings_case(d, case), high)["NP020"]
        s4.append(dict(case=case, batch_date=d, morning=morning(d), finish_s=e, late=e > LATE))
s4 = pd.DataFrame(s4)
s4.to_csv(out / "forecast_plus4pct.csv", index=False)

# ---- chance of a miss: replay each night many times with the scatter seen in the logs -------
fail = h[h.status == "FAILED"].merge(p[["job_id", "batch_date", "elapsed_s"]], on=["job_id", "batch_date"])
FAIL_P = len(fail) / len(p)
FAIL_SHARE = ((fail.en - fail.st) / fail.elapsed_s).mean()
fx = p[p.job_id == "NX010"].rel
normal, patchy = fx[fx < 3600].values, fx[fx >= 3600].values
sd = np.array([M.sd[j] for j in S.jobs])
VOL_SD = 0.04 / 1.7317  # "within 4% for 11 of 12 weeks" read as a normal spread
rng = np.random.default_rng(20260218)
MC = ["nothing", "plan", "plan plus patch move", "plan without 0423"]
miss = {(c, d): 0 for c in MC for d in F}
months = {c: [] for c in MC}
for t in range(TRIES):
    wk = {w: rng.normal(1, VOL_SD) for w, _ in weeks}
    lines = {**hist, **{d: v * wk[week_of[d]] * rng.normal(1, split_sd) for d, v in F.items()}}
    count = {c: {} for c in MC}
    for d in F:
        noise = dict(job=np.exp(rng.normal(0, sd)), fail=rng.random(len(S.jobs)), file=rng.choice(normal), patch=rng.choice(patchy))
        for c in MC:
            lateness = run(d, settings_case(d, c), lines, noise)["NP020"] > LATE
            miss[c, d] += lateness
            m = morning(d).strftime("%Y-%m")
            count[c][m] = count[c].get(m, 0) + lateness
    for c in MC:
        months[c].append(count[c])
pr = pd.DataFrame([dict(case=c, batch_date=d, chance_late=k / TRIES) for (c, d), k in miss.items()])
pr.to_csv(out / "chance_late.csv", index=False)
mm = []
for c in MC:
    z = pd.DataFrame(months[c])
    for m in z:
        allowed = 1  # 24 or 26 mornings a month: one miss keeps 95%, two do not
        mm.append(dict(case=c, month=m, expected_misses=z[m].mean(), chance_month_meets_95pct=(z[m] <= allowed).mean()))
mm = pd.DataFrame(mm)
mm.to_csv(out / "chance_by_month.csv", index=False)

# ---- can the rebuild fit the window? ---------------------------------------------------------
BASE_MIN = 3 * 60 + 25  # QA rebuild at the 13 February row counts
base_lines = L["2026-01-01":"2026-02-13"].sum()
wins = []
wb = openpyxl.load_workbook(inp / "change_requests.xlsx", data_only=True)["Windows"]
for c in wb.iter_rows(min_row=2, values_only=True):
    day = pd.Timestamp(c[0])
    lines_by = base_lines + sum(v for d, v in F.items() if d < day.strftime("%Y-%m-%d"))
    a = pd.Timestamp(day).tz_localize(TZ)
    b = (pd.Timestamp(day) + pd.Timedelta(hours=5, minutes=30)).tz_localize(TZ)
    usable = (b - a).total_seconds() / 60  # real minutes from 00:00 to 05:30, clock change included
    need = BASE_MIN * lines_by / base_lines
    wins.append(dict(window=day.date(), order_lines_since_1_jan=round(lines_by), rows_to_rebuild=round(lines_by * 32),
                     rebuild_min=need, usable_min=usable, spare_min=usable - need, fits=need <= usable))
wins = pd.DataFrame(wins)
wins.to_csv(out / "windows.csv", index=False)
print(wins.to_string(index=False))

# ---- summary ----------------------------------------------------------------------------------
for c in CASES:
    z = r[r.case == c]
    g = z.groupby("month")
    print(f"\n{c}: {int(z.late.sum())} late;", "; ".join(f"{m} {int(k.late.sum())}/{len(k)} mean {hhmm(k.NP020.mean())} latest {hhmm(k.NP020.max())}" for m, k in g))
    if z.late.sum() < 45:
        print("   late mornings:", ", ".join(z[z.late].morning.dt.strftime("%d %b")))
    print("   latest of the others:", {S.name[q]: hhmm(z[q].max()) for q in READY_BY if q != "NP020" and z[q].notna().any()}, "missed", {S.name[q]: int((z[q] > READY_BY[q]).sum()) for q in READY_BY})
print("\nVolumes 4% over plan:", {c: ", ".join(g[g.late].morning.dt.strftime("%d %b")) for c, g in s4.groupby("case")})
print(mm.round(2).to_string(index=False))
