"""Check the inputs against each other and prove the replay before anything is built on it."""
import sys
from common import *

inp, out = Path(sys.argv[1]), Path(sys.argv[2])
h, p, L = load(inp)
S, M = Sched(inp), Model(p)

# 1. The two logs agree, and the four time columns add up.
parts = p[["cpu_s", "data_read_wait_s", "tempdb_wait_s", "other_wait_s"]].sum(axis=1)
assert (p.elapsed_s == parts).all() and (p.elapsed_s == p.en - p.st).all()

# 2. Replay every logged night from durations and release times only. Every start must match.
rows = []
for d, g in p.groupby("batch_date"):
    dur = g.set_index("job_id").slot_s.to_dict()
    rel = {j: 0 for j in S.clock if j in dur}
    rel["NX010"] = g.set_index("job_id").rel["NX010"]
    slots = 6 if TRIAL[0] <= d <= TRIAL[1] else S.slots
    st, en, rl, _ = replay(dur, rel, S.prio, S.pred, slots)
    a = g.set_index("job_id")
    wrong = sum(st[j] != a.slot_from[j] for j in dur)
    rows.append(dict(batch_date=d, slots=slots, jobs=len(dur), starts_wrong=wrong, order_lines=L[d],
                     file_s=rel["NX010"], finish_s=a.en["NP020"], replay_finish_s=en["NP020"]))
v = pd.DataFrame(rows)
v.to_csv(out / "finish_times.csv", index=False)
print(f"replay: {v.jobs.sum()} job starts on {len(v)} nights, {v.starts_wrong.sum()} differ from the log")
assert v.starts_wrong.sum() == 0

# 3. Partition 26 holds every row since 1 January, which is what the missing boundary does.
inv = pd.read_csv(inp / "partition_inventory.csv")
jan, feb = L["2026-01-01":"2026-01-31"].sum(), L["2026-02-01":].sum()
last = []
for t, k in (("FACT_LINE_EVENT", EVENTS_PER_LINE), ("FACT_CASE_SCAN", SCANS_PER_LINE)):
    q = inv[inv.table_name == t].sort_values("partition_number").iloc[-1]
    last.append(dict(table=t, last_boundary=q.lower_boundary, rows_in_last_partition=q.row_count,
                     rows_expected_jan=jan * k, rows_expected_feb=feb * k))
last = pd.DataFrame(last)
last["difference"] = last.rows_in_last_partition - last.rows_expected_jan - last.rows_expected_feb
last.to_csv(out / "partition_check.csv", index=False)
print(last.to_string(index=False))

# 4. Nightly rows read by the two open-month jobs, against what the calendar month alone would need.
r = p[p.job_id == "NA010"].set_index("batch_date")
f = p[p.job_id == "NA020"].set_index("batch_date")
month = L.groupby(lambda d: d[:7]).cumsum()
year = L["2026-01-01":].cumsum()
o = pd.DataFrame(dict(order_lines=L, lines_month_to_date=month,
                      lines_in_open_partition=year.reindex(L.index).fillna(month).astype(int),
                      item_day_rows=r.rows_processed, item_day_gb=r.data_read_gb, item_day_s=r.elapsed_s,
                      fill_rate_rows=f.rows_processed, fill_rate_gb=f.data_read_gb, fill_rate_s=f.elapsed_s))
o.to_csv(out / "open_month.csv")

# 5. Seconds of waiting per GB, by job, before and after the cutover (trial nights left out).
n = p[~p.batch_date.between(*TRIAL)].copy()
n["era"] = np.where(n.batch_date < CUTOVER, "before", "after")
w = n[n.data_read_gb.gt(0) | n.tempdb_gb.gt(0)].groupby(["job_id", "job_name", "era"]).agg(
    nights=("elapsed_s", "size"), elapsed_s=("elapsed_s", "mean"), read_gb=("data_read_gb", "mean"),
    read_wait_s=("data_read_wait_s", "mean"), temp_gb=("tempdb_gb", "mean"), temp_wait_s=("tempdb_wait_s", "mean"))
w.unstack("era").pipe(lambda x: x.set_axis([f"{a}_{b}" for a, b in x.columns], axis=1)).to_csv(out / "wait_per_gb.csv")
pd.DataFrame([dict(kind=k[0], era=k[1], wait_s_per_gb=x) for k, x in M.rate.items()]).to_csv(out / "rates.csv", index=False)

# 6. File statistics by week and volume, all files weighted by their operation counts.
io = pd.read_csv(inp / "file_io_weekly.csv")
io["group"] = np.select([io.logical_file.str.startswith("tempdev"), io.logical_file == "NDW_LOG"], ["tempdb", "log"], "data files")
io["r"], io["w"] = io.reads * io.avg_read_ms, io.writes * io.avg_write_ms
q = io.groupby(["week_starting", "group"])[["reads", "r", "writes", "w"]].sum()
q = pd.DataFrame(dict(read_ms=q.r / q.reads, write_ms=q.w / q.writes)).unstack("group")
q.columns = [f"{b} {a}" for a, b in q.columns]
q.to_csv(out / "file_io.csv")

# 7. Six-slot trial: logged times over what the same jobs would be expected to take on four slots.
t = p[p.batch_date.between(*TRIAL)]
part = {d: L[d[:7] + "-01":d].sum() for d in L.index}
exp, rd = [], []
for _, x in t.iterrows():
    kind, a, b = M.cpu[x.job_id]
    e = a + b * part[x.batch_date] * M.agg[x.job_id] if kind == "lin" else a * (x.lines / 125000) ** b
    exp.append(e)
    rd.append(x.data_read_gb * M.rate[("read", "old")])
t = t.assign(exp_cpu=exp, exp_read=rd)
# read GB logged in the trial is inflated too, so compare with GB expected from order lines
gb = [M.read[x.job_id] * (part[x.batch_date] * M.agg[x.job_id] if x.job_id in OPEN_MONTH else x.lines) for _, x in t.iterrows()]
t["exp_read"] = np.array(gb) * M.rate[("read", "old")]
cpu6, read6 = t.cpu_s.sum() / t.exp_cpu.sum(), t.data_read_wait_s.sum() / t.exp_read.sum()
rows = []
for d, g in t.groupby("batch_date"):
    dur = {j: M.seconds(j, L[d], part[d], "old", "old") for j in g.job_id}
    rel = {j: 0 for j in S.clock if j in dur}
    rel["NX010"] = g.set_index("job_id").rel["NX010"]
    four = replay(dur, rel, S.prio, S.pred, 4)[1]["NP020"]
    act = g.set_index("job_id").en["NP020"]
    rows.append(dict(batch_date=d, finish_6_slots_s=act, expected_4_slots_s=four, minutes_lost=(act - four) / 60,
                     cpu_factor=cpu6, read_factor=read6))
tr = pd.DataFrame(rows)
tr.to_csv(out / "slot_trial.csv", index=False)
print(f"six-slot trial: processor time x{cpu6:.3f}, read wait x{read6:.3f}, Buy Desk later by {tr.minutes_lost.mean():.1f} min")

# 8. Back-test of the fitted job times against the 87 ordinary nights.
rows = []
for d, g in p.groupby("batch_date"):
    if TRIAL[0] <= d <= TRIAL[1]:
        continue
    pl = L["2026-01-01":d].sum() if d >= "2026-01-01" else part[d]
    era = "new" if d >= CUTOVER else "old"
    dur = {j: M.seconds(j, L[d], pl, era, era) for j in g.job_id}
    rel = {j: 0 for j in S.clock if j in dur}
    a = g.set_index("job_id")
    rel["NX010"] = a.rel["NX010"]
    rows.append(dict(batch_date=d, finish_s=a.en["NP020"], model_finish_s=replay(dur, rel, S.prio, S.pred, 4)[1]["NP020"]))
b = pd.DataFrame(rows)
b["error_min"] = (b.model_finish_s - b.finish_s) / 60
b.to_csv(out / "backtest.csv", index=False)
late = READY_BY["NP020"]
for nm, z in (("all nights", b), ("since 19 Jan", b[b.batch_date >= FLEET_ON])):
    print(f"back-test {nm}: {len(z)} nights, mean error {z.error_min.mean():+.1f} min, mean absolute error "
          f"{z.error_min.abs().mean():.1f} min, late {sum(z.finish_s > late)} logged / {sum(z.model_finish_s > late)} modelled")

pd.DataFrame([dict(job_id=j, job_name=S.name[j], on_buydesk_path=j in S.buydesk_chain, cpu_form=M.cpu[j][0],
                   cpu_a=M.cpu[j][1], cpu_b=M.cpu[j][2], read_gb_per_unit=M.read[j], tempdb_gb_per_line=M.temp[j],
                   other_share=M.other[j], cpu_residual_sd=M.sd[j]) for j in S.jobs]).to_csv(out / "job_model.csv", index=False)
