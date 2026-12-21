"""Step 1. Build the pump-life modeling file from the data pulls."""
import json, numpy as np, pandas as pd
import config as C
import pumplib as P

u = P.load_trucks()
wo = pd.read_csv(C.WO_FILE, parse_dates=["opened", "completed", "posted"]).rename(columns={"unit_no": "unit"})
wo = P.attach_vin(wo, u, "opened")
odo = P.Odometer(u, wo)
duty = P.load_duty(u)
log = dict(wo_lines=len(wo), work_orders=int(wo.wo_no.nunique()), trucks=len(u),
           units_reused=int((u.groupby("unit").size() > 1).sum()),
           ecm_jobs=odo.ecm_jobs, odometer_resets=len(odo.resets))

# --- pump installs: a pump part number with net quantity 1 after reversals and reposts
pl = wo[wo.part_no.isin(C.NEW_PARTS | C.REMAN_PARTS)]
g = pl.groupby("wo_no").agg(vin=("vin", "first"), unit=("unit", "first"), opened=("opened", "first"),
                            posted=("posted", "first"), shop=("shop", "first"), reason=("reason", "first"),
                            keyed_odo=("odometer", "first"), part_no=("part_no", "first"),
                            qty=("qty", "sum"), assy=("assy_code", "first"),
                            desc=("line_desc", lambda s: next(x for x in s if not x.startswith("RE") or "PUMP" in x)),
                            lines=("qty", "size")).reset_index()
assert (g.qty == 1).all()
log.update(pump_part_lines=len(pl), pump_installs=len(g), wo_with_reversal=int((g.lines > 1).sum()),
           installs_coded_off_042WP=int((g.assy != "042-WP").sum()))

# --- vendor tow / diagnosis work orders with the repair done in our shop
tow = wo[(wo.shop == "VEND") & wo.line_desc.str.contains("DIAG") & wo.line_desc.str.contains("WATER PUMP")]
tow = tow[~tow.wo_no.isin(g.wo_no)].drop_duplicates("wo_no").sort_values("opened")
t = pd.merge_asof(tow[["vin", "opened", "wo_no"]].rename(columns={"opened": "tow_open", "wo_no": "tow_wo"}),
                  g.sort_values("opened")[["vin", "opened", "wo_no"]], left_on="tow_open", right_on="opened",
                  by="vin", direction="forward", tolerance=pd.Timedelta(days=C.TOW_LINK_DAYS))
assert t.wo_no.notna().all() and t.wo_no.is_unique
g = g.merge(t[["wo_no", "tow_wo", "tow_open"]], on="wo_no", how="left")
towed_text = g.desc.str.contains("TOWED|ENGINE HOT")
road = (g.reason == "BD") | g.tow_wo.notna() | ((g.reason == "UR") & towed_text)
g["mode"] = np.select([g.reason.eq("CM"), g.reason.eq("WA"), road], ["CAMPAIGN", "WHILE_APART", "ROAD"], "SHOP")
g["supply"] = np.where(g.part_no.isin(C.REMAN_PARTS), "REMAN", "NEW")
g["fail_date"] = g.tow_open.fillna(g.opened)
log.update(tow_wo_linked=int(t.wo_no.notna().sum()),
           towed_no_vendor_wo_yet=int((road & g.reason.eq("UR") & g.tow_wo.isna()).sum()),
           road_coded_BD=int(g.reason.eq("BD").sum()), road_total=int(road.sum()),
           shop_total=int(g["mode"].eq("SHOP").sum()), while_apart=int(g["mode"].eq("WHILE_APART").sum()),
           campaign=int(g["mode"].eq("CAMPAIGN").sum()))
log["road_finished_in_our_shop"] = log["road_total"] - log["road_coded_BD"]

# --- how long vendor invoices take to post, and the date through which the ledger is complete
v = wo[wo.shop == "VEND"].drop_duplicates("wo_no")
lag = (v.posted - v.opened).dt.days
cut = C.EXTRACT - pd.Timedelta(days=int(lag.max()))
CUT = (cut - pd.offsets.MonthEnd(1)).normalize() if cut != cut + pd.offsets.MonthEnd(0) else cut
log.update(lag_median=float(lag.median()), lag_p95=float(lag.quantile(.95)), lag_max=int(lag.max()), cutoff=str(CUT.date()))
np.save(C.WORK / "vendor_lag.npy", np.sort(lag.values))

# keyed odometer quality
g["truck_mi"] = [odo(v_, d) for v_, d in zip(g.vin, g.opened)]
log["keyed_odo_off_3000"] = int(((g.keyed_odo - g.truck_mi).abs() > 3000).sum())

# --- one row per pump per duty spell
build = lambda cutoff: P.build_spells(cutoff, u, g, duty, odo)
f = build(CUT)
log.update(zero_length_rows=int((f.seg_miles <= 0).sum()), zero_length_failures=int(((f.seg_miles <= 0) & (f.failed == 1)).sum()),
           rows=len(f), pumps=int(f.pump_id.nunique()), pumps_known=int(f[f.install_known == 1].pump_id.nunique()),
           failures_fit=int(f.failed.sum()), failures_known=int(f[f.install_known == 1].failed.sum()),
           road_fit=int(f.removed_for.eq("ROAD").sum()), miles_fit=float(f.seg_miles.sum()))
f.to_csv(C.OUT / "pump_modeling_file.csv", index=False, date_format="%Y-%m-%d")
build(C.EXTRACT).to_pickle(C.WORK / "spells_to_extract.pkl")
for nm, o in (("installs", g), ("trucks", u), ("duty", duty), ("odometer", odo)):
    pd.to_pickle(o, C.WORK / f"{nm}.pkl")
json.dump(log, open(C.WORK / "log.json", "w"), indent=1)
print(json.dumps(log, indent=1))
