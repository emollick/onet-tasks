"""DHSS Wave 4 (2026): build the sampling frame, size the release, draw the sample.

Protocol DHR-2023-02 v4.0, Section 4.  Extract DR-4471.  Seed 20260430.

Run:  python DHSS_W4_draw.py <input folder> <output folder>
Writes the Galena Road mail file and the Wave 4 sample master.
The same seed and inputs give the same draw under the same NumPy version
(recorded in Appendix C, Section C.3).  This program contains no donor data,
but both files it writes do.
"""
import csv
import os
import sys

import numpy as np
import openpyxl
import pandas as pd
from openpyxl.styles import Font, PatternFill

SEED = 20260430
WIN_START, REF_DATE = "2025-05-01", "2026-04-30"      # donation window; end = reference date
PRINT_LIMIT = 4400
EXTRACT = "donor_extract_DR-4471_20260508.csv"
W3_MASTER = "DHSS_W3_sample_master.xlsx"
MAIL_FILE = "RBCBC_DHSS_W4_MAIL_20260521.csv"
W4_MASTER = "DHSS_W4_sample_master.xlsx"
KEY = ["LAST_NAME", "FIRST_NAME", "DOB", "SEX"]
COUNTS = ["WB_12M", "DRC_12M", "PLT_12M", "PLS_12M"]


def age_on_ref(dob):
    return int(REF_DATE[:4]) - int(dob[:4]) - (dob[5:] > REF_DATE[5:])


def build_frame(src):
    """Sections 3, 4.2 and 4.3.  Returns frame, exclusion steps, Wave 3 master."""
    d = pd.read_csv(os.path.join(src, EXTRACT), dtype=str, keep_default_na=False)
    d[COUNTS] = d[COUNTS].astype(int)
    w3 = pd.read_excel(os.path.join(src, W3_MASTER), dtype=str)
    refused = set(w3.loc[w3.FINAL_DISP == "2.11", "DONOR_ID"])

    # Flags are set on every record, then carried to the donor
    d["X_TYPE"] = d.DONOR_TYPE.isin(["AU", "TH"])
    d["X_DEAD"] = d.STATUS == "X"
    d["X_INFECT"] = d.DEFER_CD.str.startswith("I")
    d["X_OPTOUT"] = d.RES_OPTOUT == "Y"
    d["X_REFUSED"] = d.DONOR_ID.isin(refused) | d.PRIOR_ID.isin(refused)   # merged donors match on PRIOR_ID
    flags = [c for c in d if c.startswith("X_")]

    # Duplicates: keep later last donation, add counts, earliest first donation, any flag applies
    n_records = len(d)
    d = d.sort_values(KEY + ["LAST_DON_DT", "DONOR_ID"])
    g = d.groupby(KEY)
    d[COUNTS] = g[COUNTS].transform("sum")
    d[flags] = g[flags].transform("max")
    d["FIRST_DON_DT"] = d.FIRST_DON_DT.replace("", "9999-99-99")
    d["FIRST_DON_DT"] = d.groupby(KEY).FIRST_DON_DT.transform("min").replace("9999-99-99", "")
    d = d.drop_duplicates(KEY, keep="last").copy()
    d["AGE_REF"] = d.DOB.map(age_on_ref)

    steps = [("Donor records in extract", None, n_records),
             ("Duplicate records resolved", n_records - len(d), len(d))]
    for label, rule in [
        ("No completed allogeneic collection in window, or autologous or therapeutic donor",
         lambda x: (x[COUNTS].sum(axis=1) == 0) | x.X_TYPE),
        ("Under 18 on reference date", lambda x: x.AGE_REF < 18),
        ("Deceased", lambda x: x.X_DEAD),
        ("Infectious disease marker deferral", lambda x: x.X_INFECT),
        ("Research opt-out", lambda x: x.X_OPTOUT),
        ("Refused Wave 3", lambda x: x.X_REFUSED),
        ("No deliverable address", lambda x: x.ADDR_STAT.isin(["U", "N"])),
    ]:
        out = rule(d)
        d = d[~out]
        steps.append((label, int(out.sum()), len(d)))

    d = d.copy()
    d["RC_UNITS"] = d.WB_12M + 2 * d.DRC_12M
    d["STRATUM"] = np.select(
        [d.PLT_12M + d.PLS_12M >= 3,
         (d.FIRST_DON_DT >= WIN_START) & (d.FIRST_DON_DT <= REF_DATE),
         (d.SEX == "F") & (d.RC_UNITS <= 2), d.SEX == "F",
         (d.SEX == "M") & (d.RC_UNITS <= 2), d.SEX == "M"],
        [1, 2, 3, 4, 5, 6], default=0)
    assert (d.STRATUM > 0).all()
    # Frame order before the draw: stratum, donor ID
    return d.sort_values(["STRATUM", "DONOR_ID"]).reset_index(drop=True), steps, w3


def size_release(frame, w3):
    """Section 4.4.  Yield is kept as an exact ratio so nothing is rounded early."""
    n0 = 1.96 ** 2 * 0.25 / 0.06 ** 2
    rows = []
    for h in range(1, 7):
        N = int((frame.STRATUM == h).sum())
        disp = w3.loc[w3.STRATUM == str(h), "FINAL_DISP"]
        mailed, usable = len(disp), int(disp.isin(["1.1", "1.2"]).sum())
        need = int(np.ceil(n0 / (1 + (n0 - 1) / N)))
        calc = -(-need * mailed // usable)                      # round up
        release = min(calc, N)
        rows.append(dict(STRATUM=h, FRAME=N, REQUIRED=need, W3_MAILED=mailed, W3_USABLE=usable,
                         YIELD=usable / mailed, CALC_RELEASE=calc, RELEASE=release,
                         BASE_WT=round(N / release, 4), EXP_COMPLETES=release * usable / mailed))
    return pd.DataFrame(rows).set_index("STRATUM")


def draw(frame, size):
    """Sections 4.5 and 4.6.  One random stream, used in the order written here."""
    rng = np.random.default_rng(SEED)                           # PCG64
    parts = []
    for h in range(1, 7):
        f = frame[frame.STRATUM == h]
        n = int(size.RELEASE[h])
        s = f.iloc[np.sort(rng.choice(len(f), size=n, replace=False))].copy()
        drop = np.full(n, 2)
        drop[rng.permutation(n)[: (n + 1) // 2]] = 1            # odd donor to Drop 1
        s["DROP"] = drop
        s["BASE_WT"] = size.BASE_WT[h]
        parts.append(s)
    s = pd.concat(parts, ignore_index=True)
    s["SURVEY_ID"] = 400001 + rng.permutation(len(s))
    s["LANG"] = s.LANG.map({"E": "EN", "S": "ES"})
    return s


def write_mail(s, path):
    m = pd.DataFrame({
        "SURVEY_ID": s.SURVEY_ID.astype(str),
        "NAME": [" ".join(p for p in t if p) for t in zip(s.FIRST_NAME, s.MI, s.LAST_NAME)],
        "ADDR1": s.ADDR1, "ADDR2": s.ADDR2, "CITY": s.CITY, "ST": s.ST,
        "ZIP5": s.ZIP.str[:5], "LANG": s.LANG, "DROP": s.DROP})
    m = m.sort_values(["DROP", "ZIP5", "SURVEY_ID"])
    m.to_csv(path, index=False, encoding="utf-8", quoting=csv.QUOTE_MINIMAL, lineterminator="\r\n")


def write_master(s, src, path):
    """Same two sheets, columns, types and formats as the Wave 3 master."""
    old = openpyxl.load_workbook(os.path.join(src, W3_MASTER))
    head = [c.value for c in old["SAMPLE_MASTER"][1]]
    wb = openpyxl.Workbook()
    ws, wc = wb.active, wb.create_sheet("COLUMNS")
    ws.title = "SAMPLE_MASTER"
    ws.append(head)
    for r in s.sort_values("SURVEY_ID").itertuples():
        ws.append([int(r.SURVEY_ID), r.DONOR_ID, int(r.STRATUM), int(r.DROP), float(r.BASE_WT), r.SEX,
                   int(r.AGE_REF), r.COUNTY, r.SITE_TYPE, r.LANG])
        ws.cell(ws.max_row, 5).number_format = "0.0000"
        ws.cell(ws.max_row, 11).number_format = "@"             # empty, text: codes such as 2.11
        ws.cell(ws.max_row, 12).number_format = "yyyy-mm-dd"    # empty, date
    for r in old["COLUMNS"].iter_rows(values_only=True):
        wc.append(r)
    for new in (ws, wc):
        for k, v in old[new.title].column_dimensions.items():
            new.column_dimensions[k].width = v.width
        for c in new[1]:
            c.font, c.fill = Font(name="Calibri", size=11, bold=True), PatternFill("solid", fgColor="DCE6F1")
        new.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions
    wb.properties.title = "DHSS Wave 4 sample master"
    wb.properties.creator = "Wei Grant"
    wb.save(path)


def main(src, out):
    frame, steps, w3 = build_frame(src)
    size = size_release(frame, w3)
    for s in steps:
        print(s)
    print(size.to_string(), "\nRelease:", size.RELEASE.sum())
    if size.RELEASE.sum() > PRINT_LIMIT:
        sys.exit("Release is over the print order. Stopped before the draw.")
    s = draw(frame, size)
    write_mail(s, os.path.join(out, MAIL_FILE))
    write_master(s, src, os.path.join(out, W4_MASTER))
    print(pd.crosstab(s.DROP, s.LANG, margins=True))
    return frame, steps, w3, size, s


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
