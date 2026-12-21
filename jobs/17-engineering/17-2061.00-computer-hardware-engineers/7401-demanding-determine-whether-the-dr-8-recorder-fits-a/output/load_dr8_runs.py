#!/usr/bin/env python3
"""
load_dr8_runs.py - load DR-8 characterization runs into one SQLite database.

USE
    python load_dr8_runs.py --inputs FOLDER --db dr8_runs.db

FOLDER holds, under any file name that matches:
    *run_sheet*.xlsx        sheets "Runs" and "Cartridges", headers on the row that starts "Run" / "Cart"
    *.zip and/or *.csv      housekeeping logs (LOG_nnnn.csv), named in the run sheet's "HK log" column
    *.zip and/or *.json     SMART captures, named <Run>_pre.json and <Run>_post.json
    *chamber*.csv           TC-27 export

TO ADD RUNS LATER
    Keep numbering on from the last run (R17, R18 ...), put the new run sheet, logs, SMART files and
    chamber export in a folder and run the same command against the same .db. Existing runs stay put.
    Loading a run again replaces it. The script stops, and changes nothing, if a run number is reused
    for a different date, a log is missing, or a log header is not one it knows.

WHAT IT PUTS RIGHT ON THE WAY IN (each was wrong or different in the July raw files)
    * Byte counters: app 3.1.x logs in KiB, 3.2.0 in 256 KiB blocks. The unit is read from each log
      header and everything is stored in bytes.
    * Clocks: logs are UTC, the chamber is fixed at UTC-08:00, the run sheet and SMART files are Van
      Nuys wall clock (UTC-07:00 in July). All are stored as UTC milliseconds.
    * A run split over two overlapping export files is merged; repeated rows are dropped.
    * Counters restart at zero when the recorder reboots. Totals are added up boot by boot.
    * Ring peaks: housekeeping gives way to the data path, so rows go missing whenever the ring is more
      than about half full. ring_pct in the log is therefore NOT the peak. The peak is rebuilt from
      the byte counters either side of each stall (table "stall").

Needs Python 3.9+, pandas, numpy, openpyxl.
"""
import argparse, hashlib, io, json, re, sqlite3, sys, zipfile
from pathlib import Path
from zoneinfo import ZoneInfo
import numpy as np, pandas as pd, openpyxl

LAB_TZ       = ZoneInfo("America/Los_Angeles")
RING_BYTES   = 16 * 2**30        # ICD-0082 section 1
CART_BYTES   = 12.99 * 2**40     # ICD-0082 section 1, 12.99 TiB
NVME_UNIT    = 512_000           # NVMe "data unit" = 1000 x 512 bytes
STALL_RATE   = 250e6             # bytes/s that still reach the drives in a stall (seen in every run)
DRAIN_RATE   = 2300e6            # bytes/s the drives take between stalls, once the fast region is used up
SETTLE_S     = 900               # steady temperatures are averaged over the last 15 min of each step

SCHEMA = """
CREATE TABLE IF NOT EXISTS source_file(
  name TEXT PRIMARY KEY, sha256 TEXT, loaded_utc TEXT);
CREATE TABLE IF NOT EXISTS cartridge(
  cart TEXT PRIMARY KEY, drive_a_sn TEXT, drive_b_sn TEXT, date_code TEXT, owner TEXT, remarks TEXT);
CREATE TABLE IF NOT EXISTS run(
  run_id TEXT PRIMARY KEY, date_local TEXT, start_utc_ms INTEGER, stop_utc_ms INTEGER, recorder_sn TEXT,
  cart TEXT REFERENCES cartridge(cart), source_mb_s TEXT, chamber_set_c TEXT, hk_logs TEXT, sheet_notes TEXT,
  app_version TEXT, counter_unit_bytes INTEGER);
CREATE TABLE IF NOT EXISTS hk(
  run_id TEXT REFERENCES run(run_id), ts_utc_ms INTEGER, boot INTEGER, in_bytes INTEGER, out_bytes INTEGER,
  ring_pct REAL, drive_a_c REAL, drive_b_c REAL, drop_frames INTEGER, link_err INTEGER, log_file TEXT,
  PRIMARY KEY(run_id, ts_utc_ms)) WITHOUT ROWID;
CREATE TABLE IF NOT EXISTS chamber(
  ts_utc_ms INTEGER PRIMARY KEY, set_c REAL, actual_c REAL, comp_pct REAL, alarm TEXT);
CREATE TABLE IF NOT EXISTS smart(
  run_id TEXT REFERENCES run(run_id), phase TEXT, position TEXT, captured_utc_ms INTEGER, drive_sn TEXT,
  firmware TEXT, temp_k INTEGER, percent_used INTEGER, host_bytes_written INTEGER, nand_bytes_written INTEGER,
  power_cycles INTEGER, unsafe_shutdowns INTEGER, media_errors INTEGER, tmt1_k INTEGER, tmt2_k INTEGER,
  mxtmt_k INTEGER, tmt1_count INTEGER, tmt2_count INTEGER, tmt1_seconds INTEGER, tmt2_seconds INTEGER,
  PRIMARY KEY(run_id, phase, position));
-- worked out by this script from the tables above -------------------------------------------------------
CREATE TABLE IF NOT EXISTS stall(
  run_id TEXT REFERENCES run(run_id), start_utc_ms INTEGER, source_mb_s REAL, duration_s REAL,
  peak_ring_pct REAL, logged_ring_pct REAL, longest_log_gap_s REAL, drive_b_c REAL, kind TEXT,
  PRIMARY KEY(run_id, start_utc_ms));
CREATE TABLE IF NOT EXISTS loss_event(
  run_id TEXT REFERENCES run(run_id), start_utc_ms INTEGER, end_utc_ms INTEGER, frames_lost INTEGER,
  link_errors INTEGER, drive_b_c REAL, cause TEXT, recorder_fault INTEGER,
  PRIMARY KEY(run_id, start_utc_ms));
CREATE TABLE IF NOT EXISTS run_step(
  run_id TEXT REFERENCES run(run_id), step INTEGER, start_utc_ms INTEGER, minutes REAL, chamber_set_c REAL,
  rate_mb_s REAL, inlet_c REAL, drive_a_c REAL, drive_b_c REAL, rise_a_c REAL, rise_b_c REAL,
  PRIMARY KEY(run_id, step));
CREATE TABLE IF NOT EXISTS run_summary(
  run_id TEXT PRIMARY KEY REFERENCES run(run_id), logged_hours REAL, host_tb REAL, mean_rate_mb_s REAL,
  rate_after_first_stall_mb_s REAL, inlet_c REAL, max_drive_a_c REAL, max_drive_b_c REAL,
  logged_ring_max_pct REAL, rebuilt_ring_peak_pct REAL, stalls INTEGER, longest_stall_s REAL,
  frames_lost INTEGER, link_errors INTEGER, reboots INTEGER, firmware TEXT, tmt1_k INTEGER,
  throttle_entries INTEGER, throttle_seconds INTEGER, nand_per_host REAL, cart_state TEXT,
  recorder_loss_events INTEGER, counts_for_r07 INTEGER, why TEXT);
CREATE VIEW IF NOT EXISTS v_run AS
  SELECT r.run_id, r.date_local, r.recorder_sn, r.cart, r.source_mb_s, r.chamber_set_c, r.app_version,
         s.logged_hours, s.host_tb, s.mean_rate_mb_s, s.rate_after_first_stall_mb_s, s.inlet_c, s.max_drive_a_c,
         s.max_drive_b_c, s.logged_ring_max_pct, s.rebuilt_ring_peak_pct, s.stalls, s.longest_stall_s, s.frames_lost,
         s.link_errors, s.reboots, s.firmware, s.tmt1_k, s.throttle_entries, s.throttle_seconds, s.nand_per_host,
         s.cart_state, s.recorder_loss_events, s.counts_for_r07, s.why, r.sheet_notes FROM run r JOIN run_summary s USING(run_id);
CREATE VIEW IF NOT EXISTS v_hk AS
  SELECT h.*, datetime(h.ts_utc_ms/1000,'unixepoch') AS ts_utc,
         (SELECT c.actual_c FROM chamber c WHERE c.ts_utc_ms<=h.ts_utc_ms ORDER BY c.ts_utc_ms DESC LIMIT 1) AS inlet_c
  FROM hk h;
"""

class LoadError(Exception): pass

# ---------------------------------------------------------------- finding and reading files
def gather(folder):
    """{file name: bytes} for everything in the folder and in any zip inside it."""
    out = {}
    def put(name, data):
        if name in out and out[name] != data:
            raise LoadError(f"two different files are both called {name}")
        out[name] = data
    for p in sorted(Path(folder).rglob("*")):
        if not p.is_file(): continue
        if p.suffix.lower() == ".zip":
            with zipfile.ZipFile(p) as z:
                for i in z.infolist():
                    if not i.is_dir(): put(Path(i.filename).name, z.read(i))
        put(p.name, p.read_bytes())
    return out

def table(ws, first):
    rows = list(ws.iter_rows(values_only=True))
    h = next((i for i, r in enumerate(rows) if r and r[0] == first), None)
    if h is None: raise LoadError(f'no header row starting "{first}" on sheet {ws.title}')
    head = [str(c).strip() for c in rows[h] if c is not None]
    for r in rows[h + 1:]:
        if r[0] is None or not any(c is not None for c in r[1:]): break
        yield dict(zip(head, r))

def local_ms(date, hhmm):
    t = pd.Timestamp(f"{date} {hhmm}").tz_localize(LAB_TZ)
    return int(t.timestamp() * 1000)

def read_hk(name, data):
    lines = data.decode("utf-8-sig").splitlines()
    head = " ".join(l for l in lines[:5] if l.startswith("#"))
    m = re.search(r"units of (\d+) KiB", head); sn = re.search(r"unit SN (\d+)", head); app = re.search(r"app ([\d.]+)", head)
    if not (m and sn and app): raise LoadError(f"{name}: header does not give unit, serial number and app version")
    unit = int(m.group(1)) * 1024
    d = pd.read_csv(io.StringIO("\n".join(l for l in lines if not l.startswith("#"))))
    inc = [c for c in d if c.startswith("in_")]; outc = [c for c in d if c.startswith("out_")]
    if len(inc) != 1 or len(outc) != 1: raise LoadError(f"{name}: cannot find the in/out byte counters")
    expect = {1024: "kib", 262144: "blk"}.get(unit)
    if expect is None or not inc[0].endswith(expect): raise LoadError(f"{name}: header unit and column {inc[0]} disagree")
    d = d.rename(columns={inc[0]: "in_bytes", outc[0]: "out_bytes", "ts_ms": "ts", "tA": "a", "tB": "b",
                          "drop_frames": "drop", "ring_pct": "ring"})
    d["in_bytes"] *= unit; d["out_bytes"] *= unit; d["ring"] = d["ring"].abs(); d["log_file"] = name
    return d, unit, sn.group(1), app.group(1)

def read_chamber(name, data):
    txt = data.decode("utf-8-sig").splitlines()
    k = next(i for i, l in enumerate(txt) if l.startswith("Date,"))
    m = re.search(r"UTC([+-]\d\d):(\d\d)", " ".join(txt[:k]))
    if not m: raise LoadError(f"{name}: export header does not state the clock offset")
    off = int(m.group(1)) * 3600 + (1 if m.group(1)[0] == "+" else -1) * int(m.group(2)) * 60
    c = pd.read_csv(io.StringIO("\n".join(txt[k:])))
    t = pd.to_datetime(c["Date"] + " " + c["Time"], format="%m/%d/%Y %H:%M:%S")
    c["ts"] = ((t - pd.Timestamp("1970-01-01")).dt.total_seconds() - off).astype("int64") * 1000
    return c

def read_smart(run_id, phase, data):
    j = json.loads(data); d8, t8 = j["captured_local"].split(); rows = []
    for pos, d in zip("AB", j["drives"]):
        f = d["features"]["0x10_hctm"]
        rows.append((run_id, phase, pos, local_ms(d8, t8), d["serial_number"], d["firmware_rev"], d["temperature"],
            d["percent_used"], d["data_units_written"] * NVME_UNIT, d["vendor_0xca"]["nand_bytes_written_gib"] * 2**30,
            d["power_cycles"], d["unsafe_shutdowns"], d["media_errors"], f["tmt1"], f["tmt2"], d["id_ctrl"]["mxtmt"],
            d["thm_temp1_trans_count"], d["thm_temp2_trans_count"], d["thm_temp1_total_time"], d["thm_temp2_total_time"]))
    return j["recorder"], j["cartridge"], rows

# ---------------------------------------------------------------- working things out
def find_stalls(d, raw_fill, throttled_run, tmt1_k):
    """Each stall: the drives drop to about 250 MB/s for several seconds, then catch up at about 2,300.
    A drive slowed by heat takes about 1,035 MB/s instead; those spells are marked 'drive throttled'.
    With the ring in use, duration and peak come from two points: one while the ring is filling and one
    while it is draining.  No row has to be present at the peak itself."""
    t = d.ts.values / 1000; i = d.in_bytes.values.astype(float); o = d.out_bytes.values.astype(float)
    occ = i - o; boot = d.boot.values; n = len(d); ev = []; k = 1
    if raw_fill:                                    # ring bypassed: measure the shortfall in the write rate
        r = np.r_[np.nan, np.diff(o) / np.diff(t)]
        while k < n:
            if r[k] < 0.9 * DRAIN_RATE:
                j = k
                while j + 1 < n and r[j + 1] < 0.9 * DRAIN_RATE: j += 1
                dur = (DRAIN_RATE * (t[j] - t[k-1]) - (o[j] - o[k-1])) / (DRAIN_RATE - STALL_RATE)
                if dur > 2.5 and j < n - 1:
                    ev.append((k - 1, t[k-1], DRAIN_RATE / 1e6, dur, None, None, float(np.diff(t[k-1:j+1]).max()), d.b.values[k], "raw fill"))
                k = j + 1
            else: k += 1
        return ev
    while k < n:
        if boot[k] != boot[k-1] or not (occ[k] > 5e6 and occ[k-1] <= 5e6): k += 1; continue
        j = k
        while j < n and occ[j] > 5e6 and boot[j] == boot[k]: j += 1
        last = min(j, n - 1); src = np.median(np.diff(i[max(0, k-30):k+1]) / np.diff(t[max(0, k-30):k+1]))
        gap = float(np.diff(t[k-1:last+1]).max()); logged = float(d.ring.values[k:j].max())
        rates = np.diff(o[k-1:j]) / np.diff(t[k-1:j])
        slow = throttled_run and d.b.values[max(0,k-3):j].max() >= tmt1_k - 274 and (
            ((rates > 1000e6) & (rates < 1070e6)).sum() >= 3 or gap > 60)
        fall = [m for m in range(k + 1, j) if (o[m] - o[m-1]) / (t[m] - t[m-1]) > 0.96 * DRAIN_RATE]
        dur = peak = None; ts = t[k-1]
        if not slow and fall and t[k] - t[k-1] < 2.5:
            m = fall[0]; ts = t[k] - occ[k] / (src - STALL_RATE)
            dur = (occ[m] + (DRAIN_RATE - src) * (t[m] - ts)) / (DRAIN_RATE - STALL_RATE)
            peak = max((src - STALL_RATE) * dur / RING_BYTES * 100, logged)
        ev.append((k, ts, src / 1e6, dur, peak, logged, gap, d.b.values[k], "drive throttled" if slow else "normal"))
        k = j + 1
    return ev

def analyse(cur, run_id, d, ch, smart, source, sheet):
    src_txt = str(source); raw_fill = src_txt.strip().lower() == "max"
    pre = {r[2]: r for r in smart if r[1] == "pre"}; post = {r[2]: r for r in smart if r[1] == "post"}
    thr_n = max(post[p][16] - pre[p][16] for p in "AB"); thr_s = max(post[p][18] - pre[p][18] for p in "AB")
    host = sum(post[p][8] - pre[p][8] for p in "AB"); nand = sum(post[p][9] - pre[p][9] for p in "AB")
    d = d.reset_index(drop=True); ts = d.ts.values; dt = np.r_[0, np.diff(ts) / 1000]; same = np.r_[False, np.diff(d.boot.values) == 0]
    d["inlet"] = np.interp(ts, ch.ts.values, ch.PV_C.values); near = np.clip(np.searchsorted(ch.ts.values, ts, "right") - 1, 0, len(ch) - 1)
    d["set_c"] = ch.SP_C.values[near]
    if (np.abs(ch.ts.values[near] - ts) > 180_000).any(): raise LoadError(f"{run_id}: chamber export does not cover the whole run")
    hours = dt[same].sum() / 3600
    per_boot = d.groupby("boot"); tot_out = per_boot.out_bytes.max().sum()
    if abs(tot_out - host) > 0.01 * host: print(f"  warning {run_id}: log says {tot_out/1e12:.2f} TB written, drives say {host/1e12:.2f} TB")
    # stalls
    tmt = min(pre[p][13] for p in "AB"); ev = find_stalls(d, raw_fill, thr_n > 0, tmt)
    cur.executemany("INSERT INTO stall VALUES(?,?,?,?,?,?,?,?,?)", [(run_id, int(e[1] * 1000), e[2], e[3], e[4], e[5], e[6], float(e[7]), e[8]) for e in ev])
    durs = [e[3] for e in ev if e[3]]; peaks = [e[4] for e in ev if e[4]]
    # loss events: unbroken groups of rows in which drop_frames went up
    dd = np.r_[0, np.diff(d["drop"].values)]; dl = np.r_[0, np.diff(d.link_err.values)]; k = 1; rec_ev = 0
    while k < len(d):
        if same[k] and dd[k] > 0:
            j = k
            while j + 1 < len(d) and same[j+1] and dd[j+1] > 0: j += 1
            le = int(dl[k:j+1].sum()); fault = 0 if le else 1; rec_ev += fault
            cause = "input link (counted by the receiver)" if le else ("ring full, drive throttled on temperature" if thr_n else "ring full")
            cur.execute("INSERT INTO loss_event VALUES(?,?,?,?,?,?,?,?)", (run_id, int(ts[k-1]), int(ts[j]), int(dd[k:j+1].sum()), le, float(d.b[max(0,k-3):j+1].max()), cause, fault))
            k = j + 1
        elif not same[k]:
            cur.execute("INSERT INTO loss_event VALUES(?,?,?,?,?,?,?,?)", (run_id, int(ts[k-1]), int(ts[k]), None, 0, float(d.b[k-1]), "recorder lost supply and restarted; see run notes", 0)); k += 1
        else: k += 1
    # steps of constant chamber set point and source rate
    key = d.set_c.ne(d.set_c.shift()).cumsum()
    if re.fullmatch(r"\d+\s*-\s*\d+", src_txt):
        r = np.r_[np.nan, np.diff(d.in_bytes.values) / np.diff(ts) / 1e3]
        lev = pd.Series(r).rolling(31, center=True, min_periods=5).median().div(50).round().mul(50)
        key = key.astype(str) + "/" + lev.astype(str)
    grp = (key != key.shift()).cumsum(); no = 0
    for _, s in d.groupby(grp):
        if (s.ts.iloc[-1] - s.ts.iloc[0]) / 1000 < 1200: continue
        no += 1; e = s[s.ts >= s.ts.iloc[-1] - SETTLE_S * 1000]
        rate = (e.in_bytes.iloc[-1] - e.in_bytes.iloc[0]) / (e.ts.iloc[-1] - e.ts.iloc[0]) / 1e3
        cur.execute("INSERT INTO run_step VALUES(?,?,?,?,?,?,?,?,?,?,?)", (run_id, no, int(s.ts.iloc[0]), (s.ts.iloc[-1]-s.ts.iloc[0])/6e4, float(s.set_c.iloc[-1]), float(rate),
            float(e.inlet.mean()), float(e.a.mean()), float(e.b.mean()), float((e.a-e.inlet).mean()), float((e.b-e.inlet).mean())))
    # summary and whether the run's hours count as evidence for the loss rate
    fresh = sum(pre[p][8] for p in "AB") < 0.95 * CART_BYTES
    fw = "/".join(sorted({pre[p][5] for p in "AB"}))
    after = None
    if raw_fill and ev:
        a = ev[0][0]; after = (d.out_bytes.iloc[-1] - d.out_bytes[a]) / (ts[-1] - ts[a]) / 1e3
    why = ("ring bypassed" if raw_fill else "new cartridge, never filled, so no stalls yet" if fresh else
           "drives on old firmware (slows at 355 K, not 349 K)" if tmt > 349 else
           "drive reached its slow-down temperature; see R-07 for how this is treated" if thr_n else "field-like: reused cartridge, current firmware, below slow-down temperature")
    cur.execute("INSERT INTO run_summary VALUES(" + ",".join("?" * 24) + ")", (run_id, hours, tot_out / 1e12, tot_out / (hours * 3600) / 1e6, after,
        float(d.inlet.mean()), float(d.a.max()), float(d.b.max()), float(d.ring.max()), max(peaks, default=None), len(ev), max(durs, default=None),
        int(dd[same & (dd > 0)].sum()), int(dl[same & (dl > 0)].sum()), int(d.boot.nunique() - 1), fw, tmt, thr_n, thr_s, nand / host,
        "new" if fresh else "reused", rec_ev, int(why.startswith("field-like")), why))

# ---------------------------------------------------------------- main
def load(folder, db):
    files = gather(folder); con = sqlite3.connect(db); cur = con.cursor(); con.executescript(SCHEMA)
    sheets = [n for n in files if re.search(r"run_sheet.*\.xlsx$", n, re.I) and not n.startswith("~")]
    chambers = [n for n in files if re.search(r"chamber.*\.csv$", n, re.I)]
    if not sheets or not chambers: raise LoadError("need a *run_sheet*.xlsx and a *chamber*.csv in the folder")
    try:
        cur.execute("BEGIN"); used = set(sheets) | set(chambers)
        for n in chambers:
            c = read_chamber(n, files[n])
            cur.executemany("INSERT OR REPLACE INTO chamber VALUES(?,?,?,?,?)", [(int(a), b, e, f, None if pd.isna(g) else str(g)) for a, b, e, f, g in c[["ts","SP_C","PV_C","Comp_pct","Alarm"]].itertuples(index=False)])
        ch = pd.read_sql("SELECT ts_utc_ms ts, set_c SP_C, actual_c PV_C FROM chamber ORDER BY 1", con)
        for n in sheets:
            wb = openpyxl.load_workbook(io.BytesIO(files[n]), data_only=True)
            for r in table(wb["Cartridges"], "Cart"):
                cur.execute("INSERT OR REPLACE INTO cartridge VALUES(?,?,?,?,?,?)", tuple(None if v is None else str(v) for v in list(r.values())[:6]))
            for r in table(wb["Runs"], "Run"):
                rid = r["Run"]; date = pd.Timestamp(r["Date"]).strftime("%Y-%m-%d")
                old = cur.execute("SELECT date_local FROM run WHERE run_id=?", (rid,)).fetchone()
                if old and old[0] != date: raise LoadError(f"{rid} is already in the database with date {old[0]}. Number new runs on from the last one.")
                logs = [s.strip() for s in str(r["HK log"]).split(",")]
                need = logs + [f"{rid}_pre.json", f"{rid}_post.json"]; miss = [x for x in need if x not in files]
                if miss: raise LoadError(f"{rid}: missing {', '.join(miss)}")
                used |= set(need); parts = [read_hk(x, files[x]) for x in logs]; sn = str(r["DR-8 SN"]).zfill(4)
                if len({p[1:] for p in parts}) != 1 or parts[0][2] != sn: raise LoadError(f"{rid}: log header does not match run sheet (SN {sn})")
                d = pd.concat([p[0] for p in parts]).sort_values("ts", kind="stable"); allrows = len(d)
                vals = ["ts","boot","in_bytes","out_bytes","ring","a","b","drop","link_err"]
                d = d.drop_duplicates(vals)
                if d.ts.duplicated().any(): raise LoadError(f"{rid}: two different log rows carry the same time stamp")
                start = local_ms(date, r["Start"]); stop = local_ms(date, r["Stop"]); stop += 86_400_000 if stop < start else 0
                if abs(d.ts.iloc[0] - start) > 300_000: raise LoadError(f"{rid}: log starts {(d.ts.iloc[0]-start)/6e4:.0f} min from the run sheet time")
                for t in ("hk", "smart", "stall", "loss_event", "run_step", "run_summary", "run"): cur.execute(f"DELETE FROM {t} WHERE run_id=?", (rid,))
                cur.execute("INSERT INTO run VALUES(?,?,?,?,?,?,?,?,?,?,?,?)", (rid, date, start, stop, sn, r["Cart"], str(r["Source MB/s"]), str(r["Chamber set C"]), ", ".join(logs), r.get("Notes"), parts[0][3], parts[0][1]))
                cur.executemany("INSERT INTO hk VALUES(?,?,?,?,?,?,?,?,?,?,?)", [(rid, *(v.item() if hasattr(v, "item") else v for v in x)) for x in d[vals + ["log_file"]].itertuples(index=False)])
                smart = []
                for ph in ("pre", "post"):
                    s_sn, s_cart, rows = read_smart(rid, ph, files[f"{rid}_{ph}.json"])
                    if (s_sn, s_cart) != (sn, r["Cart"]): raise LoadError(f"{rid}_{ph}.json is for recorder {s_sn} / {s_cart}, run sheet says {sn} / {r['Cart']}")
                    smart += rows
                want = cur.execute("SELECT drive_a_sn, drive_b_sn FROM cartridge WHERE cart=?", (r["Cart"],)).fetchone()
                if want != (smart[0][4], smart[1][4]): raise LoadError(f"{rid}: drive serial numbers do not match cartridge {r['Cart']}")
                cur.executemany("INSERT INTO smart VALUES(" + ",".join("?" * 20) + ")", smart)
                analyse(cur, rid, d, ch, smart, r["Source MB/s"], r)
                print(f"  {rid}: {len(d)} rows" + (f" ({allrows-len(d)} repeated rows dropped)" if allrows > len(d) else ""))
        now = pd.Timestamp.now(tz="UTC").strftime("%Y-%m-%d %H:%M:%S")
        cur.executemany("INSERT OR REPLACE INTO source_file VALUES(?,?,?)", [(n, hashlib.sha256(files[n]).hexdigest(), now) for n in sorted(used)])
        con.commit()
    except Exception: con.rollback(); raise
    finally: con.close()

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Load DR-8 runs into SQLite. See the notes at the top of this file.")
    ap.add_argument("--inputs", required=True, help="folder with run sheet, logs, SMART files and chamber export")
    ap.add_argument("--db", default="dr8_runs.db"); a = ap.parse_args()
    try: load(a.inputs, a.db)
    except LoadError as e: sys.exit(f"Nothing loaded. {e}")
