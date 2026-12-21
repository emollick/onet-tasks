# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DHSS\_W4\_AppendixC\_Sample\_Selection\_Record.docx

[Open the file](output/DHSS_W4_AppendixC_Sample_Selection_Record.docx) · Word document, 41 KB

**Donor Health Status Survey, Wave 4 (2026)**

| **Item**                                    | **Detail**                              |
|---------------------------------------------|-----------------------------------------|
| Protocol version                            | 4.0, 17 April 2026                      |
| Reference date                              | 30 April 2026                           |
| Donation window                             | 1 May 2025 through 30 April 2026        |
| Donor system extract                        | DR-4471, run 8 May 2026                 |
| Preceding wave used for yields and refusals | Wave 3 (2025), closed 30 September 2025 |
| Prepared by                                 | Wei Grant, MPH, Epidemiologist          |

#### C.1 Frame construction

| **Step**                                                                         | **Removed** | **Remaining** |
|----------------------------------------------------------------------------------|-------------|---------------|
| Donor records in extract                                                         |             | 11,581        |
| Duplicate records resolved                                                       | 43          | 11,538        |
| No completed allogeneic collection in window, or autologous or therapeutic donor | 787         | 10,751        |
| Under 18 on reference date                                                       | 668         | 10,083        |
| Deceased                                                                         | 28          | 10,055        |
| Infectious disease marker deferral                                               | 59          | 9,996         |
| Research opt-out                                                                 | 231         | 9,765         |
| Refused Wave 3                                                                   | 93          | 9,672         |
| No deliverable address                                                           | 197         | 9,475         |
| **Sampling frame**                                                               |             | **9,475**     |

#### C.2 Strata, sample size and release

| **Stratum** | **Name**                        | **Frame** | **Completes required** | **Wave 3 yield** | **Release** | **Base weight** |
|-------------|---------------------------------|-----------|------------------------|------------------|-------------|-----------------|
| 1           | Apheresis                       | 312       | 145                    | 44.3%            | 312         | 1.0000          |
| 2           | New donor                       | 2,290     | 240                    | 19.3%            | 1,241       | 1.8453          |
| 3           | Repeat female, lower frequency  | 2,514     | 242                    | 33.4%            | 725         | 3.4676          |
| 4           | Repeat female, higher frequency | 722       | 195                    | 43.7%            | 447         | 1.6152          |
| 5           | Repeat male, lower frequency    | 2,211     | 239                    | 28.8%            | 832         | 2.6575          |
| 6           | Repeat male, higher frequency   | 1,426     | 225                    | 40.4%            | 557         | 2.5601          |
|             | **Total**                       | **9,475** | **1,286**              |                  | **4,114**   |                 |

Completes required are for plus or minus 6 points at 95% confidence, prevalence 50%, with the finite population correction: n0 / (1 + (n0 - 1) / N), n0 = 266.8, the form that gives the Wave 3 figures. Yields are shown rounded but carried unrounded. Stratum 1 is taken in full: the calculated release is 328 and the stratum has 312 donors (see C.6).

#### C.3 Selection

Simple random sample without replacement within stratum (all donors in stratum 1), then a random split into two drops. Drawn in Python 3.13.18 with NumPy 2.5.3 (default_rng generator, PCG64; program DHSS_W4_draw.py), seed 20260430, on 21 May 2026. Frame sorted by stratum and donor ID before the draw. Survey IDs 400001 to 404114 assigned in random order across the whole sample.

**Pieces by drop and language**

| **Drop**              | **English** | **Spanish** | **Total** |
|-----------------------|-------------|-------------|-----------|
| Drop 1 (8 June 2026)  | 2,017       | 42          | 2,059     |
| Drop 2 (22 June 2026) | 2,012       | 43          | 2,055     |
| **Total**             | **4,029**   | **85**      | **4,114** |

#### C.4 Sample compared with frame

| **Stratum** | **Mean age, frame** | **Mean age, sample** | **% female, frame** | **% female, sample** | **% Peoria Co., frame** | **% Peoria Co., sample** | **% mobile, frame** | **% mobile, sample** |
|-------------|---------------------|----------------------|---------------------|----------------------|-------------------------|--------------------------|---------------------|----------------------|
| 1           | 56.7                | 56.7                 | 36.9                | 36.9                 | 48.7                    | 48.7                     | 0.0                 | 0.0                  |
| 2           | 33.8                | 33.9                 | 56.2                | 55.4                 | 49.8                    | 50.5                     | 57.6                | 59.3                 |
| 3           | 45.9                | 46.4                 | 100.0               | 100.0                | 48.9                    | 49.9                     | 46.5                | 46.5                 |
| 4           | 54.9                | 55.1                 | 100.0               | 100.0                | 47.5                    | 47.2                     | 27.7                | 29.8                 |
| 5           | 45.9                | 46.1                 | 0.0                 | 0.0                  | 49.3                    | 49.6                     | 43.6                | 42.3                 |
| 6           | 54.6                | 54.7                 | 0.0                 | 0.0                  | 49.6                    | 48.7                     | 30.1                | 29.6                 |

Age is in completed years on the reference date. Mobile means the most recent visit was at a mobile drive. Stratum 1 is taken in full, so sample and frame are the same. In the other strata the differences are within what chance would give (all under 2 standard errors); the draw was accepted.

#### C.5 Expected precision

| **Stratum** | **Name**                        | **Expected completes** | **Margin of error, points** |
|-------------|---------------------------------|------------------------|-----------------------------|
| 1           | Apheresis                       | 138                    | ± 6.2                       |
| 2           | New donor                       | 240                    | ± 6.0                       |
| 3           | Repeat female, lower frequency  | 242                    | ± 6.0                       |
| 4           | Repeat female, higher frequency | 195                    | ± 6.0                       |
| 5           | Repeat male, lower frequency    | 239                    | ± 6.0                       |
| 6           | Repeat male, higher frequency   | 225                    | ± 6.0                       |
|             | **All donors**                  | **1,280**              | **± 2.9**                   |

Expected completes are release times yield; the total is summed before rounding. The all-donor margin allows for unequal weighting across strata (Kish design effect 1.15, effective sample size 1,111), without the finite population correction.

#### C.6 Notes and deviations

Stratum 1 (Apheresis) will not make the 6 points. It needs 145 completes. At the Wave 3 yield of 44.3% that takes a release of 328, and only 312 donors are in the stratum. All 312 are taken, as Section 4.4 provides. Expected completes are 138 and the expected margin of error is ± 6.2 points. Reaching ± 6.0 would take a yield of 46.5%.

Strata 2 to 6 are expected to make the 6 points, with no allowance for a lower yield than in Wave 3.

Wave 3 refusals: of 139, 96 have a record in the extract, 4 of them found only on the retired donor ID (PRIOR_ID). Three had already been removed at an earlier step (two deceased, one research opt-out), which leaves the 93 in C.1.

There were no deviations from Section 4 of the protocol. The release of 4,114 fits the mail house order (up to 4,400 packets).

#### C.7 Sign-off

| **Role**          | **Name**       | **Date**    |
|-------------------|----------------|-------------|
| Prepared by       | Wei Grant, MPH | 21 May 2026 |
| Reviewed by       |                |             |
| Filed with IRB by |                |             |

## DHSS\_W4\_draw.py

[Open the file](output/DHSS_W4_draw.py) · Python code, 8 KB

```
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
```

## DHSS\_W4\_sample\_master.xlsx

[Open the file](output/DHSS_W4_sample_master.xlsx) · Excel workbook, 223 KB

**Sheet: SAMPLE\_MASTER**

| SURVEY\_ID | DONOR\_ID | STRATUM | DROP | BASE\_WT | SEX | AGE\_REF | COUNTY | SITE\_TYPE | LANG | FINAL\_DISP | DISP\_DT |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 400001 | D6070714 | 3 | 2 | 3.4676 | F | 83 | PEORIA | F | EN |   |   |
| 400002 | D1823048 | 2 | 2 | 1.8453 | F | 35 | WOODFORD | M | EN |   |   |
| 400003 | D2264107 | 6 | 1 | 2.5601 | M | 49 | MARSHALL | F | EN |   |   |
| 400004 | D6725750 | 6 | 1 | 2.5601 | M | 86 | TAZEWELL | F | EN |   |   |
| 400005 | D6043282 | 6 | 2 | 2.5601 | M | 63 | PEORIA | M | EN |   |   |
| 400006 | D7153770 | 2 | 2 | 1.8453 | F | 50 | PEORIA | M | EN |   |   |
| 400007 | D5836708 | 2 | 2 | 1.8453 | F | 54 | TAZEWELL | F | EN |   |   |
| 400008 | D6266310 | 1 | 1 | 1 | F | 55 | PEORIA | F | EN |   |   |
| 400009 | D1261981 | 2 | 1 | 1.8453 | F | 42 | TAZEWELL | F | EN |   |   |
| 400010 | D3096685 | 2 | 2 | 1.8453 | M | 38 | SCOTT | M | EN |   |   |
| 400011 | D6420946 | 4 | 2 | 1.6152 | F | 47 | TAZEWELL | F | EN |   |   |
| 400012 | D4405522 | 5 | 1 | 2.6575 | M | 54 | PEORIA | F | EN |   |   |
| 400013 | D4855200 | 6 | 2 | 2.5601 | M | 74 | TAZEWELL | F | EN |   |   |
| 400014 | D7701665 | 3 | 2 | 3.4676 | F | 46 | TAZEWELL | F | EN |   |   |
| 400015 | D9236270 | 6 | 2 | 2.5601 | M | 64 | PEORIA | M | EN |   |   |
| 400016 | D2525900 | 4 | 1 | 1.6152 | F | 39 | FULTON | M | EN |   |   |
| 400017 | D4163777 | 3 | 1 | 3.4676 | F | 39 | TAZEWELL | F | EN |   |   |
| 400018 | D9014510 | 3 | 1 | 3.4676 | F | 38 | TAZEWELL | M | EN |   |   |
| 400019 | D6424428 | 3 | 2 | 3.4676 | F | 51 | PEORIA | F | EN |   |   |
| 400020 | D3329920 | 6 | 1 | 2.5601 | M | 56 | FULTON | F | EN |   |   |
| 400021 | D2978279 | 5 | 1 | 2.6575 | M | 21 | PEORIA | F | EN |   |   |
| 400022 | D5755915 | 5 | 2 | 2.6575 | M | 71 | PEORIA | M | EN |   |   |
| 400023 | D3087002 | 2 | 2 | 1.8453 | M | 30 | PEORIA | M | EN |   |   |
| 400024 | D2949563 | 4 | 2 | 1.6152 | F | 47 | WOODFORD | F | EN |   |   |
| 400025 | D8748031 | 2 | 2 | 1.8453 | M | 53 | TAZEWELL | F | EN |   |   |
| 400026 | D8105096 | 2 | 1 | 1.8453 | F | 27 | FULTON | F | EN |   |   |
| 400027 | D8192432 | 3 | 2 | 3.4676 | F | 40 | PEORIA | F | EN |   |   |
| 400028 | D8750816 | 4 | 2 | 1.6152 | F | 42 | PEORIA | M | EN |   |   |
| 400029 | D4384251 | 2 | 2 | 1.8453 | F | 47 | TAZEWELL | M | EN |   |   |
| 400030 | D8424785 | 2 | 2 | 1.8453 | F | 20 | PEORIA | F | EN |   |   |
| 400031 | D4110993 | 3 | 1 | 3.4676 | F | 35 | PEORIA | M | EN |   |   |
| 400032 | D3293558 | 4 | 2 | 1.6152 | F | 39 | PEORIA | F | EN |   |   |
| 400033 | D2751134 | 2 | 1 | 1.8453 | M | 22 | PEORIA | M | EN |   |   |
| 400034 | D9372111 | 3 | 2 | 3.4676 | F | 20 | PEORIA | F | EN |   |   |
| 400035 | D2230072 | 3 | 2 | 3.4676 | F | 49 | PEORIA | F | EN |   |   |
| 400036 | D6581255 | 1 | 2 | 1 | M | 58 | PEORIA | F | EN |   |   |
| 400037 | D3735149 | 2 | 1 | 1.8453 | M | 53 | PEORIA | M | EN |   |   |
| 400038 | D1537268 | 5 | 1 | 2.6575 | M | 28 | PEORIA | F | EN |   |   |
| 400039 | D2859350 | 3 | 2 | 3.4676 | F | 60 | MARSHALL | M | EN |   |   |
| 400040 | D7781832 | 1 | 2 | 1 | M | 82 | WOODFORD | F | EN |   |   |
| 400041 | D3680492 | 2 | 2 | 1.8453 | M | 43 | PEORIA | M | EN |   |   |
| 400042 | D2437299 | 4 | 1 | 1.6152 | F | 49 | TAZEWELL | M | EN |   |   |
| 400043 | D4953487 | 3 | 2 | 3.4676 | F | 45 | WOODFORD | F | EN |   |   |
| 400044 | D3779247 | 2 | 1 | 1.8453 | M | 25 | PEORIA | M | EN |   |   |
| 400045 | D7820117 | 2 | 2 | 1.8453 | F | 22 | PEORIA | M | EN |   |   |
| 400046 | D6751421 | 2 | 1 | 1.8453 | M | 18 | PEORIA | F | EN |   |   |
| 400047 | D5413457 | 6 | 1 | 2.5601 | M | 49 | MARSHALL | M | EN |   |   |
| 400048 | D6575772 | 6 | 1 | 2.5601 | M | 56 | PEORIA | M | EN |   |   |
| 400049 | D4397057 | 1 | 2 | 1 | F | 43 | KNOX | F | EN |   |   |
| 400050 | D7602451 | 2 | 1 | 1.8453 | M | 43 | TAZEWELL | F | EN |   |   |
| 400051 | D2632306 | 2 | 2 | 1.8453 | F | 37 | PEORIA | F | EN |   |   |
| 400052 | D1434433 | 5 | 2 | 2.6575 | M | 48 | PEORIA | M | EN |   |   |
| 400053 | D8422870 | 3 | 1 | 3.4676 | F | 33 | WOODFORD | M | EN |   |   |
| 400054 | D3172779 | 6 | 2 | 2.5601 | M | 37 | PEORIA | F | EN |   |   |
| 400055 | D2307619 | 1 | 2 | 1 | M | 69 | TAZEWELL | F | EN |   |   |
| 400056 | D7183983 | 3 | 2 | 3.4676 | F | 19 | PEORIA | M | EN |   |   |
| 400057 | D6123785 | 1 | 1 | 1 | M | 48 | PEORIA | F | EN |   |   |
| 400058 | D7723527 | 4 | 1 | 1.6152 | F | 37 | PEORIA | F | EN |   |   |
| 400059 | D4301424 | 5 | 1 | 2.6575 | M | 38 | KNOX | F | EN |   |   |

… (4,055 more rows in the original file)

**Sheet: COLUMNS**

| Column | Description |
|---|---|
| SURVEY\_ID | Six digits, first digit is the wave |
| DONOR\_ID | Donor system ID as of the wave extract |
| STRATUM | 1 to 6, protocol Section 4.3 |
| DROP | Mail drop, 1 or 2 |
| BASE\_WT | Stratum frame count / stratum release |
| SEX | F, M |
| AGE\_REF | Completed years on the reference date |
| COUNTY | County of mailing address |
| SITE\_TYPE | F fixed site, M mobile drive (most recent visit) |
| LANG | EN, ES |
| FINAL\_DISP | Final disposition, protocol Appendix B. Filled by the survey desk |
| DISP\_DT | Date of final disposition. Filled by the survey desk |

## RBCBC\_DHSS\_W4\_MAIL\_20260521.csv

[Open the file](output/RBCBC_DHSS_W4_MAIL_20260521.csv) · CSV table, 258 KB

| SURVEY\_ID | NAME | ADDR1 | ADDR2 | CITY | ST | ZIP5 | LANG | DROP |
|---|---|---|---|---|---|---|---|---|
| 400635 | DONALD T JACKSON | 2264 COURTLAND DR |   | FORT MYERS | FL | 33908 | EN | 1 |
| 401003 | DALE T MILLER | 2274 N PROSPECT DR |   | FORT MYERS | FL | 33908 | EN | 1 |
| 401309 | KATHLEEN T THOMAS | 1829 OAK LN |   | FORT MYERS | FL | 33908 | EN | 1 |
| 402726 | TRACY H WALKER | 2315 COLUMBIA AVE |   | FORT MYERS | FL | 33908 | EN | 1 |
| 403048 | ELIJAH G GREENE | 2253 LAKEVIEW AVE |   | FORT MYERS | FL | 33908 | EN | 1 |
| 403152 | STEPHEN M JACKSON | 2236 S BIRCH AVE |   | FORT MYERS | FL | 33908 | EN | 1 |
| 403918 | HALEY C ROBERTS | 1633 MONROE TER |   | FORT MYERS | FL | 33908 | EN | 1 |
| 400203 | DANIEL P EVANS | 2428 COUNTY ROAD 2700 N |   | DAVENPORT | IA | 52803 | EN | 1 |
| 401076 | LISA M ROSS | 461 LINCOLN AVE |   | DAVENPORT | IA | 52803 | EN | 1 |
| 401323 | ZACHARY D LUNDEEN | 2578 CHESTNUT DR |   | DAVENPORT | IA | 52803 | EN | 1 |
| 402370 | RACHEL W GUTIERREZ | 1300 FOXTAIL LN |   | DAVENPORT | IA | 52803 | ES | 1 |
| 402407 | ALEXIS K JOHNSON | 279 CHURCH RD |   | DAVENPORT | IA | 52803 | EN | 1 |
| 402675 | JASON C BUCHANAN | 447 MADISON RD |   | DAVENPORT | IA | 52803 | EN | 1 |
| 402804 | DONNA P JOHNSON | 204 ADAMS DR |   | DAVENPORT | IA | 52803 | EN | 1 |
| 403141 | BRIANNA R GETZ | 1304 SHERWOOD LN |   | DAVENPORT | IA | 52803 | EN | 1 |
| 403905 | BRADLEY SIMS | 884 S HAWTHORNE AVE | APT D | DAVENPORT | IA | 52803 | EN | 1 |
| 401906 | MATTHEW W MARTINEZ | 1418 COURTLAND CT |   | NAPERVILLE | IL | 60540 | EN | 1 |
| 403076 | DENNIS H ANDREWS | 944 WALNUT PL |   | NAPERVILLE | IL | 60540 | EN | 1 |
| 403494 | KIMBERLY K EBERLE | 2352 S CARDINAL ST | APT 214 | NAPERVILLE | IL | 60540 | EN | 1 |
| 401700 | ANDREA J BOOKER | 254 FOREST DR |   | CHICAGO | IL | 60614 | EN | 1 |
| 400059 | CARLOS R ZIMMERMAN | 1805 BLUEBIRD ST |   | GALESBURG | IL | 61401 | EN | 1 |
| 400088 | JANET SCOTT | 1020 CLOVER LN |   | GALESBURG | IL | 61401 | EN | 1 |
| 400098 | KATHLEEN H GRAY | 2896 N HIGHLAND RD |   | GALESBURG | IL | 61401 | EN | 1 |
| 400112 | LOGAN L RILEY | 1701 N PARK AVE |   | GALESBURG | IL | 61401 | EN | 1 |
| 400138 | BARBARA H STEIDINGER | 560 W CHESTNUT ST |   | GALESBURG | IL | 61401 | EN | 1 |
| 400265 | JASON E TIMMERMANN | 166 COUNTY ROAD 1900 N |   | GALESBURG | IL | 61401 | EN | 1 |
| 400336 | MARK J JORDAN | 1338 CARDINAL AVE |   | GALESBURG | IL | 61401 | EN | 1 |
| 400370 | ALEXIS C FISHER | 825 CHURCH DR |   | GALESBURG | IL | 61401 | EN | 1 |
| 400417 | JENNIFER K GUTHRIE | PO BOX 607 |   | GALESBURG | IL | 61401 | EN | 1 |
| 400422 | ELIZABETH W SMITH | 2691 S JEFFERSON DR | UNIT D | GALESBURG | IL | 61401 | EN | 1 |
| 400426 | LAURA G WHITE | 1372 S COUNTRY DR |   | GALESBURG | IL | 61401 | EN | 1 |
| 400510 | TAYLOR ROTH | 1498 S MONROE ST |   | GALESBURG | IL | 61401 | EN | 1 |
| 400526 | KEITH G TIMMERMANN | 623 BUCKEYE AVE |   | GALESBURG | IL | 61401 | EN | 1 |
| 400563 | TONYA PIERCE | 1352 E GLENWOOD LN |   | GALESBURG | IL | 61401 | EN | 1 |
| 400713 | KIMBERLY C SANCHEZ | 888 MONROE ST |   | GALESBURG | IL | 61401 | EN | 1 |
| 400723 | JENNIFER S ORTIZ | 1544 S CHURCH LN |   | GALESBURG | IL | 61401 | EN | 1 |
| 400841 | CURTIS F WILSON | 634 WALNUT ST |   | GALESBURG | IL | 61401 | EN | 1 |
| 400982 | CARRIE T GREENE | PO BOX 831 |   | GALESBURG | IL | 61401 | EN | 1 |
| 401065 | JENNIFER JOHNSON | 1554 CEDAR ST |   | GALESBURG | IL | 61401 | EN | 1 |
| 401155 | KEITH L ORTEGA | 886 S TIMBER TER |   | GALESBURG | IL | 61401 | EN | 1 |
| 401213 | RANDALL F EVANS | 915 RIVERVIEW TER |   | GALESBURG | IL | 61401 | EN | 1 |
| 401258 | HEATHER MARTINEZ | 247 W GRAND TER |   | GALESBURG | IL | 61401 | EN | 1 |
| 401312 | DENISE A PALMER | 1251 CENTER CT |   | GALESBURG | IL | 61401 | EN | 1 |
| 401318 | CAROL WATSON | 2589 COURTLAND AVE |   | GALESBURG | IL | 61401 | EN | 1 |
| 401355 | CYNTHIA P BACHMAN | 1385 E CAMBRIDGE CIR |   | GALESBURG | IL | 61401 | EN | 1 |
| 401452 | DENNIS H OBRIEN | 2370 CHURCH LN | UNIT B | GALESBURG | IL | 61401 | EN | 1 |
| 401463 | NANCY W HOFFMAN | 741 LINCOLN DR | APT 95 | GALESBURG | IL | 61401 | EN | 1 |
| 401499 | CARRIE J LAWRENCE | 1841 COUNTY ROAD 500 E |   | GALESBURG | IL | 61401 | EN | 1 |
| 401567 | SAMANTHA B DAVIS | 2486 SCHOOL AVE |   | GALESBURG | IL | 61401 | EN | 1 |
| 401641 | WAYNE H BLACK | 2031 E WALNUT RD |   | GALESBURG | IL | 61401 | EN | 1 |
| 401946 | DENISE R REED | PO BOX 1161 |   | GALESBURG | IL | 61401 | EN | 1 |
| 401986 | PAIGE B RODRIGUEZ | 2026 W LOCUST ST |   | GALESBURG | IL | 61401 | ES | 1 |
| 402071 | BRADLEY M STALTER | 1298 LOCUST CT |   | GALESBURG | IL | 61401 | EN | 1 |
| 402082 | MARILYN M JOHNSON | PO BOX 1789 |   | GALESBURG | IL | 61401 | EN | 1 |
| 402100 | JASON COLLINS | 1470 E RIVERVIEW DR |   | GALESBURG | IL | 61401 | EN | 1 |
| 402261 | CHARLES M WAGNER | 2109 COLUMBIA ST |   | GALESBURG | IL | 61401 | EN | 1 |
| 402361 | GAVIN B MCDONALD | 1878 S SHERWOOD AVE |   | GALESBURG | IL | 61401 | EN | 1 |
| 402372 | TODD B COLLINS | 1627 N RIDGE ST |   | GALESBURG | IL | 61401 | EN | 1 |
| 402406 | LISA L WILSON | 2132 W PRAIRIE ST |   | GALESBURG | IL | 61401 | EN | 1 |

… (4,055 more rows in the original file)
