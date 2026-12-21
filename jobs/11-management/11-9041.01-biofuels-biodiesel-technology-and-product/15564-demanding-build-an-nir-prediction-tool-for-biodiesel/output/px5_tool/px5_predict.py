"""PX-5 results: one command turns a scan export and the sample log into a results workbook.

    python px5_predict.py SCANS.csv SAMPLE_LOG.xlsx [RESULTS.xlsx] [--cs2 OTHER_SCANS.csv]

If no results name is given, the file is called results_<scan file name>.xlsx and is written in
the current folder. --cs2 takes CS-2 scans from another export when the period file has none.
The models are read from px5_models.json in the same folder as this program. Nothing is refitted.
"""
import argparse
import copy
import os
import sys
import numpy as np
import openpyxl
from scipy.stats import t as student
import px5_core as c

HERE = os.path.dirname(os.path.abspath(__file__))

# CS-2 must look like itself after the correction. Outside these limits the analyzer needs attention.
MAX_SHIFT, PATH_RANGE, MAX_RMS = 1.0, (0.95, 1.05), 0.30
TEMP, TEMP_TOL = 40.0, 0.3
NR = "NR"


def two_sided(e):
    return e["s"] * student.ppf(0.975, e["df"])


def one_sided(e):
    return e["s"] * student.ppf(0.95, e["df"])


def assess(sid, row, spectra, n_bad, M):
    """Values, uncertainties, code and reason for one sample."""
    r = dict(id=sid, tot=NR, tot_u=NR, fg=NR, fg_u=NR, meoh=NR, meoh_u=NR, water=NR, water_u=NR, code="GC", why="")
    if row is None:
        r["why"] = "Not on the sample log. Stage, feed and sequence are needed."
        return r
    stage = {"R1": "R1", "R2": "R2", "FP": "FP"}.get(row.stage.upper()[:2])
    seq = row.seq.upper()
    if stage is None or seq not in ("DF", "SF") or not row.feed:
        r["why"] = "Stage, feed or sequence missing or not recognised on the sample log."
        return r
    # feed first: a rescan cannot help a feed that is not in the calibration
    unknown = [f for f in c.feed_codes(row.feed) if f not in M.d["feeds"]]
    if unknown:
        r["why"] = "Feed " + ", ".join(unknown) + " is not in the calibration."
        if len(spectra):
            x = M.spectrum_check(M.prepare(np.mean(spectra, 0)), "R1" if stage == "R1" else "low")[0]
            r["why"] += " Spectrum is %s the calibration samples." % ("far outside" if x > 10 else "outside" if x > 1 else "not outside")
        return r
    if len(spectra) == 0:
        r["code"] = "RESCAN"
        r["why"] = "No scan in the file." if n_bad == 0 else "Bubbles in the cell on %s. No usable scan." % ("both scans" if n_bad == 2 else "all scans" if n_bad > 1 else "the only scan")
        return r
    temp = getattr(row, "temp", None)
    if temp is not None and temp == temp and abs(float(temp) - TEMP) > TEMP_TOL:
        r["code"] = "RESCAN"; r["why"] = "Cell was at %.1f C. It must be 40.0 C within %.1f." % (float(temp), TEMP_TOL)
        return r
    group = "R1" if stage == "R1" else "low"
    P = M.prepare(np.mean(spectra, 0))
    if M.spectrum_check(P, group)[0] > 1:
        r["why"] = "Spectrum is outside the calibration samples."
        return r

    E, lim = M.d["errors"], M.d["limits"]
    bound, meoh, water = (float(M.predict(P, group, p)[0]) for p in ("bound", "meoh", "water"))
    tot = float(c.total_from([bound], [meoh], [stage], [seq], M.d["free_glycerin_rule"])[0])
    e_tot = E[stage]["tot_SF"] if (seq == "SF" and stage != "R1") else E[stage]["tot"]
    e_me = E["R1"]["meoh"] if stage == "R1" else E["methanol below 0.5" if meoh < 0.5 else "methanol above 0.5"]["meoh"]
    e_w = E[stage]["water"]
    r.update(tot=max(tot, 0), tot_u=two_sided(e_tot), meoh=max(meoh, 0), meoh_u=two_sided(e_me),
             water=max(water, 0), water_u=two_sided(e_w))
    note = "" if n_bad == 0 else " One scan had bubbles, the other is used."
    if len(spectra) == 1 and n_bad == 0:
        note = " Only one scan in the file."

    if stage == "R1":
        if r["tot_u"] <= lim["R1_tolerance"]:
            r["code"] = "NIR-REPORT"; r["why"] = "Total glycerin is known to %.2f, inside the 0.15 needed." % r["tot_u"]
        else:
            r["why"] = "Uncertainty %.2f is more than the 0.15 allowed." % r["tot_u"]
    elif stage == "R2":
        L = lim["R2"]["tot"]; m = one_sided(e_tot)
        if tot + m <= L:
            r["code"] = "NIR-PASS"; r["why"] = "Total glycerin below %.3f at 95 %% confidence (limit %.3f less margin %.3f)." % (L, L, m)
        elif tot - m > L:
            r["code"] = "NIR-FAIL"; r["why"] = "Total glycerin above %.3f at 95 %% confidence (limit %.3f plus margin %.3f). Needs another boost." % (L, L, m)
        else:
            r["why"] = "Total glycerin too close to %.3f. NIR decides only below %.3f or above %.3f." % (L, L - m, L + m)
    else:
        F = lim["FP"]; over = []
        for nm, v, e, k, f in (("Total glycerin", tot, e_tot, "tot", "%.3f"), ("Methanol", meoh, e_me, "meoh", "%.2f"), ("Water", water, e_w, "water", "%.0f")):
            if v - one_sided(e) > F[k]:
                over.append((nm + " above " + f + " at 95 %% confidence (reads " + f + ").") % (F[k], v))
        if over:
            r["code"] = "NIR-FAIL"; r["why"] = " ".join(over) + " A new FP sample is needed after rework."
        else:
            r["why"] = "Free glycerin limit (0.020) cannot be judged by NIR."
            sf = M.d.get("strip_first_fp_fg")
            if seq == "SF" and sf:
                r["why"] += " Hold the lot: earlier strip-first lots were %.3f to %.3f." % tuple(sf)
    r["why"] += note
    return r


def write_workbook(rows, path):
    """Fill the Results sheet of results_template.xlsx, one row per sample."""
    wb = openpyxl.load_workbook(os.path.join(HERE, "results_template.xlsx"))
    ws = wb["Results"]
    style = [copy.copy(ws.cell(2, k)._style) for k in range(1, 12)]
    if ws.max_row > 1:
        ws.delete_rows(2, ws.max_row - 1)
    cols = ["id", "tot", "tot_u", "fg", "fg_u", "meoh", "meoh_u", "water", "water_u", "code", "why"]
    fmt = {"tot": "0.000", "tot_u": "0.000", "meoh": "0.00", "meoh_u": "0.00", "water": "0", "water_u": "0"}
    dec = {"tot": 3, "tot_u": 3, "meoh": 2, "meoh_u": 2, "water": 0, "water_u": 0}
    for i, r in enumerate(rows, 2):
        for k, key in enumerate(cols, 1):
            cell = ws.cell(i, k); cell._style = copy.copy(style[k - 1])
            v = r[key]
            if isinstance(v, float):
                v = round(v, dec[key]); v = int(v) if dec[key] == 0 else v
                cell.number_format = fmt[key]
            cell.value = v
            al = copy.copy(cell.alignment); al.vertical = "top"
            if key == "why":
                al.wrap_text = True
            elif key == "code":
                al.horizontal = "center"
            elif key != "id":
                al.horizontal = "right"
            cell.alignment = al
        ws.row_dimensions[i].height = 13.5 * max(1, -(-len(r["why"]) // 72))
    ws.auto_filter.ref = "A1:K%d" % (len(rows) + 1)
    ws.page_setup.orientation = "landscape"; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr = openpyxl.worksheet.properties.PageSetupProperties(fitToPage=True)
    ws.print_title_rows = "1:1"
    wb.active = 0
    wb.save(path)


def run(scans, log_path, out, cs2=None, quiet=False):
    say = (lambda *a: None) if quiet else print
    M = c.Models(os.path.join(HERE, "px5_models.json"))
    info, A = c.read_scans(scans)
    log = c.read_log(log_path)
    dup = log.id[log.id.duplicated()].unique()
    if len(dup):
        raise ValueError("On the sample log more than once: " + ", ".join(dup))
    log = {r.id: r for r in log.itertuples(index=False)}

    # 1. state of the analyzer from CS-2
    ci, cA = c.read_scans(cs2) if cs2 else (info, A)
    states = c.cs2_states(ci, cA, M.ref)
    if not states:
        raise ValueError("No CS-2 scan in the file. Scan CS-2 twice and export again, or add --cs2 FILE.")
    for s in states:
        say("CS-2 from %s: wavelength %+.2f nm, path x %.3f, misfit %.2f mAU (%d scans)" % (s["start"].date(), s["shift"], s["path"], s["rms"], s["n"]))
        if abs(s["shift"]) > MAX_SHIFT or not PATH_RANGE[0] <= s["path"] <= PATH_RANGE[1] or s["rms"] > MAX_RMS:
            raise ValueError("CS-2 scans of %s cannot be matched to the reference. Check the cell and the ampoule, "
                             "scan CS-2 again, and have the analyzer checked if it repeats. No results written." % s["start"].date())

    # 2. each sample
    scanned = [i for i in dict.fromkeys(info.sample_id) if i != c.CHECK]
    if not scanned:
        raise ValueError("The scan file holds no samples.")
    # order of the sample log; logged samples of these runs that were never scanned are listed too
    runs = {log[i].run for i in scanned if i in log}
    ids = [i for i, r in log.items() if r.run in runs] + [i for i in scanned if i not in log]
    rows = []
    for sid in ids:
        q = np.where((info.sample_id == sid).to_numpy())[0]; good = []; bad = 0
        for j in q:
            s = c.state_for(states, info.scanned_at.iloc[j])
            x = c.to_reference(A[j], s["shift"], s["path"])
            if np.isfinite(x).all() and x[c.PEAK].max() > c.BUBBLE_AU:
                good.append(x)
            else:
                bad += 1
        rows.append(assess(sid, log.get(sid), good, bad, M))
    write_workbook(rows, out)
    n = {}
    for r in rows:
        n[r["code"]] = n.get(r["code"], 0) + 1
    say("%d samples: " % len(rows) + ", ".join("%s %d" % (k, n[k]) for k in ("NIR-PASS", "NIR-FAIL", "NIR-REPORT", "GC", "RESCAN") if k in n))
    say("Written: " + out)
    return rows


def main():
    ap = argparse.ArgumentParser(description="PX-5 scans and sample log in, results workbook out.")
    ap.add_argument("scans"); ap.add_argument("log"); ap.add_argument("out", nargs="?"); ap.add_argument("--cs2")
    a = ap.parse_args()
    out = a.out or "results_" + os.path.splitext(os.path.basename(a.scans))[0] + ".xlsx"
    try:
        run(a.scans, a.log, out, a.cs2)
    except PermissionError:
        sys.exit("STOPPED: cannot write " + out + ". Close it in Excel and run again.")
    except (ValueError, OSError) as e:
        sys.exit("STOPPED: " + str(e))


if __name__ == "__main__":
    main()
