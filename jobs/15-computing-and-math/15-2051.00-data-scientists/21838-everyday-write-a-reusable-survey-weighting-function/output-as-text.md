# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## hccs\_2025\_check.py

[Open the file](output/hccs_2025_check.py) · Python code, 4 KB

```
"""
Checks the weighting code against Frank's 2025 county survey weights.

Run this whenever weighting.py or hccs_2026_weighting.py changes. It weights the
2025 data from scratch and compares:
  1. every weight with Frank's wt_final (must be within 0.01 on every case)
  2. every figure in the weighting summary with Frank's 2025 workbook
It ends with PASSED or FAILED and leaves no files behind.

It uses the codes in hccs_2026_weighting.py, so it checks those too. Keep the
two files together.
"""

import tempfile
from pathlib import Path

import openpyxl
import pandas as pd

from hccs_2026_weighting import COLUMNS, INPUT_FOLDERS, raking_variables
from weighting import (WeightingError, find_file, headline_results, read_data,
                       read_headlines, read_sample, read_targets, weight_survey,
                       write_summary)

DATA_FILE = "hccs_2025_data_weighted.csv"
SUMMARY_FILE = "hccs_2025_weighting_summary.xlsx"
TARGETS_FILE = "hccs_targets_and_sample.xlsx"
CODEBOOK_FILE = "hccs_codebook.xlsx"

TOLERANCE = 0.01


def compare_weights(data, result):
    """Return a list of the cases where the weights differ."""
    frank = pd.to_numeric(data["wt_final"], errors="coerce")
    ours = result.wt_final
    both = frank.notna() & ours.notna()
    gap = (ours - frank).abs()
    wrong = data.index[(both & ~(gap <= TOLERANCE)) | (frank.notna() != ours.notna())]
    print(f"Weights: {both.sum()} completes compared. Largest difference "
          f"{gap.max():.4f} (limit {TOLERANCE}).")
    print(f"         {(frank.isna() & ours.isna()).sum()} partials blank in both.")
    return [f'case {data["caseid"][i]}: Frank "{data["wt_final"][i]}", '
            f"this code {ours[i]:.4f}" for i in wrong]


def compare_summaries(frank_path, our_path):
    """Return a list of the cells where the two workbooks differ."""
    frank, ours = openpyxl.load_workbook(frank_path), openpyxl.load_workbook(our_path)
    wrong, checked = [], 0
    if frank.sheetnames != ours.sheetnames:
        return [f"sheets: Frank {frank.sheetnames}, this code {ours.sheetnames}"]
    for name in frank.sheetnames:
        a, b = frank[name], ours[name]
        for row in range(1, max(a.max_row, b.max_row) + 1):
            for column in range(1, max(a.max_column, b.max_column) + 1):
                x, y = a.cell(row, column).value, b.cell(row, column).value
                if x is None and y is None:
                    continue
                checked += 1
                numbers = all(isinstance(v, (int, float)) for v in (x, y))
                if not (abs(x - y) <= TOLERANCE if numbers else x == y):
                    wrong.append(f"{name} {a.cell(row, column).coordinate}: "
                                 f"Frank {x!r}, this code {y!r}")
    print(f"Summary: {checked} cells compared.")
    return wrong


def main():
    data = read_data(find_file(DATA_FILE, INPUT_FOLDERS))
    targets_path = find_file(TARGETS_FILE, INPUT_FOLDERS)
    codebook_path = find_file(CODEBOOK_FILE, INPUT_FOLDERS)
    frank_path = find_file(SUMMARY_FILE, INPUT_FOLDERS)

    result = weight_survey(data, raking_variables(data, tenure=False),
                           read_targets(targets_path, "2025 targets"),
                           read_sample(targets_path, "2025 sample"), **COLUMNS)
    headlines = headline_results(data, result, read_headlines(codebook_path))

    print("2025 check")
    wrong = compare_weights(data, result)
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "summary.xlsx"
        write_summary(path, result, headlines,
                      title="Hidalgo County Community Survey 2025",
                      client="Arroyo Colorado Community Foundation",
                      field_dates="July 14 to August 24, 2025",
                      weighted_by="Frank Jacobs", date_weighted="September 5, 2025")
        wrong += compare_summaries(frank_path, path)

    if wrong:
        more = f"\n  and {len(wrong) - 20} more" if len(wrong) > 20 else ""
        raise SystemExit("\nFAILED. Do not use the code until this is explained.\n  "
                         + "\n  ".join(wrong[:20]) + more)
    print("\nPASSED")


if __name__ == "__main__":
    try:
        main()
    except WeightingError as problem:
        raise SystemExit(f"\nFAILED. The 2025 data could not be weighted.\n\n{problem}\n")
```

## hccs\_2026\_data\_weighted.csv

[Open the file](output/hccs_2026_data_weighted.csv) · CSV table, 59 KB

| caseid | disp | mode | ivw\_lang | ivw\_date | stratum | adults\_hh | q1 | q2 | q3 | q4 | q5 | q6 | q7 | q8 | q9 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 26-A-0002 | 110 | 3 | 1 | 2026-08-20 | A | 2 | 4 | 8 | 6 | 2 | 2 | 3 | 1 | 2 |   |
| 26-A-0005 | 110 | 1 | 1 | 2026-07-20 | A | 2 | 2 | 8 | 2 | 3 | 2 | 3 | 2 | 2 |   |
| 26-A-0010 | 110 | 3 | 1 | 2026-07-22 | A | 1 | 4 | 2 | 6 | 8 | 2 | 1 | 1 | 2 |   |
| 26-A-0024 | 110 | 2 | 1 | 2026-07-26 | A | 2 | 2 | 8 | 3 | 2 | 2 | 3 | 1 | 2 |   |
| 26-A-0032 | 110 | 1 | 1 | 2026-07-26 | A | 1 | 3 | 8 | 5 | 2 | 2 | 4 | 1 | 1 | 3 |
| 26-A-0056 | 110 | 3 | 1 | 2026-07-31 | A | 2 | 3 | 2 | 2 | 8 | 1 | 2 | 2 | 2 |   |
| 26-A-0057 | 110 | 1 | 1 | 2026-07-30 | A | 1 | 3 | 2 | 1 | 2 | 3 | 4 | 1 | 2 |   |
| 26-A-0059 | 110 | 1 | 2 | 2026-07-24 | A | 1 | 1 | 1 | 8 | 1 | 3 | 3 | 1 | 1 | 3 |
| 26-A-0060 | 110 | 1 | 1 | 2026-08-21 | A | 4 | 2 | 2 | 7 | 3 | 1 | 2 | 2 | 2 |   |
| 26-A-0080 | 110 | 1 | 1 | 2026-07-29 | A | 1 | 2 | 1 | 7 | 4 | 3 | 3 | 1 | 2 |   |
| 26-A-0081 | 110 | 1 | 1 | 2026-07-14 | A | 2 | 1 | 2 | 3 | 3 | 1 | 3 | 1 | 2 |   |
| 26-A-0082 | 110 | 1 | 1 | 2026-08-03 | A | 1 | 3 | 1 | 5 | 2 | 3 | 3 | 1 | 1 | 2 |
| 26-A-0090 | 110 | 3 | 1 | 2026-08-17 | A | 2 | 3 | 1 | 5 | 3 | 1 | 2 | 1 | 2 |   |
| 26-A-0099 | 110 | 3 | 1 | 2026-08-13 | A | 2 | 4 | 1 | 4 | 2 | 2 | 4 | 1 | 2 |   |
| 26-A-0138 | 110 | 3 | 1 | 2026-08-07 | A | 2 | 1 | 2 | 1 | 4 | 3 | 4 | 1 | 2 |   |
| 26-A-0142 | 110 | 3 | 1 | 2026-08-11 | A | 2 | 1 | 1 | 1 | 8 | 3 | 2 | 1 | 2 |   |
| 26-A-0144 | 110 | 2 | 1 | 2026-07-19 | A | 4 | 2 | 1 | 1 | 3 | 2 | 3 | 1 | 2 |   |
| 26-A-0145 | 110 | 2 | 1 | 2026-07-29 | A | 2 | 2 | 2 | 5 | 2 | 3 | 3 | 1 | 2 |   |
| 26-A-0151 | 110 | 3 | 1 | 2026-07-26 | A | 2 | 2 | 1 | 4 | 2 | 3 | 3 | 1 | 1 | 2 |
| 26-A-0164 | 110 | 3 | 1 | 2026-08-17 | A | 1 | 2 | 1 | 4 | 2 | 3 | 2 | 1 | 2 |   |
| 26-A-0165 | 110 | 1 | 2 | 2026-07-30 | A | 99 | 1 | 1 | 9 | 2 | 2 | 2 | 2 | 1 | 1 |
| 26-A-0174 | 110 | 2 | 1 | 2026-07-16 | A | 1 | 2 | 2 | 5 | 2 | 2 | 3 | 2 | 2 |   |
| 26-A-0175 | 110 | 3 | 2 | 2026-08-03 | A | 1 | 2 | 2 | 2 | 2 | 1 | 8 | 1 | 1 | 1 |
| 26-A-0190 | 110 | 1 | 1 | 2026-07-27 | A | 2 | 1 | 2 | 1 | 3 | 2 | 4 | 1 | 8 |   |
| 26-A-0197 | 110 | 3 | 2 | 2026-07-27 | A | 2 | 4 | 1 | 1 | 4 | 2 | 3 | 1 | 2 |   |
| 26-A-0200 | 110 | 1 | 1 | 2026-07-15 | A | 3 | 3 | 1 | 1 | 1 | 3 | 8 | 1 | 1 | 1 |
| 26-A-0210 | 110 | 2 | 1 | 2026-08-10 | A | 1 | 1 | 1 | 1 | 4 | 1 | 2 | 1 | 2 |   |
| 26-A-0211 | 110 | 1 | 2 | 2026-07-18 | A | 4 | 3 | 1 | 6 | 3 | 1 | 3 | 1 | 1 | 1 |
| 26-A-0214 | 110 | 3 | 1 | 2026-08-11 | A | 2 | 3 | 2 | 2 | 3 | 2 | 3 | 1 | 2 |   |
| 26-A-0220 | 110 | 1 | 2 | 2026-07-15 | A | 2 | 3 | 8 | 2 | 2 | 1 | 4 | 2 | 2 |   |
| 26-A-0222 | 110 | 3 | 1 | 2026-07-27 | A | 3 | 3 | 2 | 3 | 3 | 2 | 2 | 2 | 2 |   |
| 26-A-0223 | 110 | 1 | 1 | 2026-07-18 | A | 3 | 4 | 1 | 8 | 2 | 3 | 2 | 1 | 2 |   |
| 26-A-0229 | 110 | 3 | 1 | 2026-07-31 | A | 3 | 1 | 1 | 8 | 4 | 3 | 3 | 1 | 2 |   |
| 26-A-0233 | 120 | 1 | 1 | 2026-07-25 | A | 4 | 3 | 1 | 6 | 2 | 2 | 3 | 1 | 2 |   |
| 26-A-0242 | 110 | 3 | 1 | 2026-08-15 | A | 2 | 2 | 1 | 1 | 8 | 3 | 3 | 1 | 2 |   |
| 26-A-0249 | 110 | 3 | 1 | 2026-08-04 | A | 2 | 2 | 1 | 4 | 2 | 1 | 2 | 1 | 2 |   |
| 26-A-0256 | 110 | 3 | 1 | 2026-08-12 | A | 2 | 1 | 1 | 4 | 2 | 3 | 3 | 8 | 2 |   |
| 26-A-0257 | 110 | 2 | 2 | 2026-07-25 | A | 2 | 1 | 8 | 1 | 4 | 1 | 2 | 2 | 1 | 3 |
| 26-A-0261 | 110 | 1 | 1 | 2026-07-20 | A | 4 | 2 | 2 | 7 | 4 | 8 | 2 | 1 | 2 |   |
| 26-A-0277 | 110 | 2 | 1 | 2026-07-19 | A | 2 | 2 | 1 | 7 | 3 | 2 | 4 | 2 | 2 |   |
| 26-A-0280 | 110 | 1 | 1 | 2026-07-27 | A | 4 | 3 | 2 | 2 | 1 | 2 | 4 | 1 | 1 | 2 |
| 26-A-0284 | 110 | 3 | 1 | 2026-07-25 | A | 1 | 2 | 1 | 5 | 2 | 2 | 2 | 2 | 2 |   |
| 26-A-0285 | 110 | 2 | 1 | 2026-08-07 | A | 1 | 2 | 2 | 3 | 4 | 2 | 2 | 1 | 2 |   |
| 26-A-0294 | 110 | 1 | 1 | 2026-07-31 | A | 2 | 2 | 1 | 2 | 3 | 2 | 2 | 1 | 2 |   |
| 26-A-0302 | 110 | 3 | 1 | 2026-08-16 | A | 2 | 3 | 1 | 5 | 9 | 2 | 2 | 1 | 2 |   |
| 26-A-0319 | 110 | 1 | 2 | 2026-07-27 | A | 4 | 3 | 1 | 1 | 3 | 2 | 3 | 1 | 2 |   |
| 26-A-0326 | 120 | 2 | 1 | 2026-07-27 | A | 1 | 1 | 2 | 4 | 3 | 2 | 2 | 2 | 2 |   |
| 26-A-0329 | 110 | 1 | 1 | 2026-08-23 | A | 2 | 4 | 1 | 5 | 3 | 2 | 2 | 2 | 2 |   |
| 26-A-0349 | 110 | 3 | 2 | 2026-07-30 | A | 2 | 2 | 2 | 3 | 3 | 3 | 2 | 1 | 1 | 1 |
| 26-A-0353 | 110 | 1 | 2 | 2026-08-23 | A | 1 | 1 | 1 | 1 | 3 | 1 | 3 | 1 | 2 |   |
| 26-A-0359 | 110 | 3 | 1 | 2026-07-25 | A | 1 | 3 | 2 | 4 | 2 | 1 | 3 | 1 | 2 |   |
| 26-A-0374 | 110 | 1 | 1 | 2026-08-18 | A | 2 | 1 | 2 | 2 | 2 | 1 | 3 | 2 | 2 |   |
| 26-A-0381 | 110 | 3 | 1 | 2026-07-22 | A | 1 | 2 | 1 | 4 | 2 | 2 | 2 | 2 | 2 |   |
| 26-A-0400 | 110 | 3 | 1 | 2026-08-16 | A | 1 | 3 | 1 | 2 | 1 | 1 | 4 |   | 2 |   |
| 26-A-0414 | 120 | 3 | 1 | 2026-08-04 | A | 1 | 3 | 2 | 7 | 3 |   |   |   |   |   |
| 26-A-0417 | 110 | 3 | 2 | 2026-08-01 | A | 1 | 3 | 8 | 1 | 3 | 2 | 4 | 1 | 2 |   |
| 26-A-0427 | 110 | 3 | 2 | 2026-07-26 | A | 2 | 2 | 1 | 1 | 1 | 2 | 8 | 1 | 1 | 1 |
| 26-A-0430 | 110 | 2 | 1 | 2026-07-18 | A | 1 | 3 | 2 | 4 | 8 | 1 | 2 | 1 | 2 |   |
| 26-A-0434 | 110 | 1 | 1 | 2026-07-24 | A | 3 | 2 | 2 | 2 | 3 | 2 | 2 | 1 | 1 | 1 |

… (754 more rows and more columns in the original file)

## hccs\_2026\_weighting.py

[Open the file](output/hccs_2026_weighting.py) · Python code, 5 KB

```
"""
Weights the 2026 Hidalgo County Community Survey to WS-03.

Run this file. It writes the data file with wt_final added and the weighting
summary, in the same folder as this script.

To weight another study, copy this file and change the parts marked below. The
how-to is at the top of weighting.py.
"""

from datetime import date
from pathlib import Path

from weighting import (NOT_ANSWERED, WeightingError, cross, describe, find_file,
                       headline_results, read_data, read_headlines, read_sample,
                       read_targets, recode, recode_age, weight_survey,
                       write_summary, write_weighted_data)

HERE = Path(__file__).resolve().parent

# --- SETTINGS: change these for each study ---------------------------------

TITLE = "Hidalgo County Community Survey 2026"
CLIENT = "Arroyo Colorado Community Foundation"
FIELD_DATES = "July 13 to August 23, 2026"    # first and last date in the data
WEIGHTED_BY = ""                              # your name, for the summary

DATA_FILE = "hccs_2026_data.csv"
TARGETS_FILE = "hccs_targets_and_sample.xlsx"
TARGETS_SHEET = "2026 targets"
SAMPLE_SHEET = "2026 sample"
CODEBOOK_FILE = "hccs_codebook.xlsx"

WEIGHTED_DATA_FILE = "hccs_2026_data_weighted.csv"
SUMMARY_FILE = "hccs_2026_weighting_summary.xlsx"

# Where to look for the input files: beside this script, then in "inputs".
INPUT_FOLDERS = [HERE, HERE / "inputs", HERE.parent / "inputs"]

# --- CODES: code in the data file -> category in the targets sheet ---------

SEX = {1: "Men", 2: "Women",
       3: NOT_ANSWERED,         # another way: WS-03, section 5
       9: NOT_ANSWERED}

AGE_GROUPS = {"18-29": (18, 29), "30-44": (30, 44), "45-64": (45, 64),
              "65+": (65, 110)}
AGE_REFUSED = [999]             # these respondents were asked age_grp instead
AGE_GRP = {1: "18-29", 2: "30-44", 3: "45-64", 4: "65+", 9: NOT_ANSWERED}

EDUCATION = {1: "Less than high school",
             2: "Less than high school",
             3: "High school or GED",
             4: "Some college or associate",
             5: "Some college or associate",
             6: "Some college or associate",
             7: "Bachelor's or higher",
             8: "Bachelor's or higher",
             99: NOT_ANSWERED}

HISPANIC = {1: "Hispanic", 2: "Not Hispanic", 9: NOT_ANSWERED}

AREA = {"A": "McAllen",
        "B": "Mission and West County",
        "C": "Edinburg, Pharr, San Juan, Alamo",
        "D": "Mid-Valley (Weslaco, Donna, Mercedes)",
        "E": "Unincorporated and rural"}

TENURE = {1: "Owner",           # with a mortgage or loan
          2: "Owner",           # free and clear
          3: "Renter",
          4: "Renter",          # occupied without paying rent
          9: NOT_ANSWERED}

# --- RAKING VARIABLES: one entry for each, named as in the targets sheet ---


def raking_variables(data, tenure=True):
    variables = {
        "Sex by age": cross(recode(data, "sex", SEX),
                            recode_age(data, "age", AGE_GROUPS, AGE_REFUSED,
                                       "age_grp", AGE_GRP)),
        "Education": recode(data, "educ", EDUCATION),
        "Hispanic origin": recode(data, "hisp", HISPANIC),
        "Area": recode(data, "stratum", AREA),
    }
    # Tenure is new in 2026, so the 2025 check leaves it out. If your study has
    # no tenure question, delete the next two lines.
    if tenure:
        variables["Tenure"] = recode(data, "own_rent", TENURE)
    return variables


# --- COLUMN NAMES: what the data file calls these --------------------------

COLUMNS = {"case_id": "caseid", "disposition": "disp", "stratum": "stratum",
           "adults": "adults_hh", "adults_refused": [99]}

# ---------------------------------------------------------------------------


def main():
    data_path = find_file(DATA_FILE, INPUT_FOLDERS)
    targets_path = find_file(TARGETS_FILE, INPUT_FOLDERS)
    codebook_path = find_file(CODEBOOK_FILE, INPUT_FOLDERS)

    data = read_data(data_path)
    result = weight_survey(data, raking_variables(data),
                           read_targets(targets_path, TARGETS_SHEET),
                           read_sample(targets_path, SAMPLE_SHEET), **COLUMNS)
    headlines = headline_results(data, result, read_headlines(codebook_path))

    today = date.today()
    write_weighted_data(data_path, HERE / WEIGHTED_DATA_FILE, result)
    write_summary(HERE / SUMMARY_FILE, result, headlines, title=TITLE, client=CLIENT,
                  field_dates=FIELD_DATES, weighted_by=WEIGHTED_BY,
                  date_weighted=f"{today:%B} {today.day}, {today.year}")

    print(f"{TITLE}: finished.\n{describe(result)}")
    print(f"Files written in {HERE}:\n  {WEIGHTED_DATA_FILE}\n  {SUMMARY_FILE}")
    if not WEIGHTED_BY:
        print('"Weighted by" is blank in the summary. Put your name in WEIGHTED_BY.')


if __name__ == "__main__":
    try:
        main()
    except WeightingError as problem:
        raise SystemExit("\nSTOPPED. Do not use any output files in this folder.\n\n"
                         f"{problem}\n")
```

## hccs\_2026\_weighting\_summary.xlsx

[Open the file](output/hccs_2026_weighting_summary.xlsx) · Excel workbook, 10 KB

**Sheet: Summary**

| Weighting summary: Hidalgo County Community Survey 2026 |   |   |   |
|---|---|---|---|
| Client | Arroyo Colorado Community Foundation |   |   |
| Field dates | July 13 to August 23, 2026 |   |   |
| Weighted by |   |   |   |
| Date weighted | December 11, 2026 |   |   |
| Records in data file | 813 |   |   |
| Completes weighted | 786 |   |   |
| Partials, not weighted | 27 |   |   |
| Completes with adult count set to 2 | 16 |   |   |
| Raking variables | Sex by age, Education, Hispanic origin, Area, Tenure |   |   |
| Cases above 5.0 after first rake | 5 |   |   |
| Cases below 0.2 after first rake | 38 |   |   |
| Smallest final weight | 0.2 |   |   |
| Largest final weight | 5.0043 |   |   |
| Mean final weight | 1 |   |   |
| Design effect | 1.7841 |   |   |
| Effective sample size | 440.546 |   |   |
| Margin of error, 95%, full sample (points) | 4.6691 |   |   |
| Categories combined (fewer than 30 completes) |   |   |   |
| Raking variable | Category | Completes | Combined with |
| Sex by age | Men 18-29 | 27 | Men 30-44 |

**Sheet: Margins**

| Sample against targets |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Raking variable | Category | Completes | Unweighted % | Base-weighted % | Target % | Final weighted % | Final minus target |
| Sex by age | Men 18-29 + Men 30-44 | 79 | 10.0509 | 11.3884 | 24.9867 | 24.9867 | 0 |
| Sex by age | Men 45-64 | 100 | 12.7226 | 12.9812 | 13.416 | 13.416 | 0 |
| Sex by age | Men 65+ | 92 | 11.7048 | 9.5942 | 7.3739 | 7.3741 | 0 |
| Sex by age | Women 18-29 | 51 | 6.4885 | 8.713 | 11.9689 | 11.9686 | 0 |
| Sex by age | Women 30-44 | 96 | 12.2137 | 13.3019 | 13.9758 | 13.9759 | 0 |
| Sex by age | Women 45-64 | 160 | 20.3562 | 22.125 | 15.1492 | 15.1492 | 0 |
| Sex by age | Women 65+ | 172 | 21.883 | 18.0385 | 9.2716 | 9.2718 | 0 |
| Sex by age | Not answered | 36 | 4.5802 | 3.8578 | 3.8578 | 3.8578 | 0 |
| Education | Less than high school | 169 | 21.5013 | 18.6679 | 29.941 | 29.9408 | 0 |
| Education | High school or GED | 179 | 22.7735 | 23.5881 | 26.8376 | 26.8374 | 0 |
| Education | Some college or associate | 213 | 27.0992 | 27.6878 | 23.5569 | 23.5569 | 0 |
| Education | Bachelor's or higher | 204 | 25.9542 | 27.3512 | 16.9595 | 16.9598 | 0 |
| Education | Not answered | 21 | 2.6718 | 2.705 | 2.705 | 2.7051 | 0 |
| Hispanic origin | Hispanic | 651 | 82.8244 | 82.2587 | 88.9096 | 88.9095 | 0 |
| Hispanic origin | Not Hispanic | 120 | 15.2672 | 15.7324 | 9.0816 | 9.0816 | 0 |
| Hispanic origin | Not answered | 15 | 1.9084 | 2.0089 | 2.0089 | 2.0089 | 0 |
| Area | McAllen | 158 | 20.1018 | 19.3695 | 16.8943 | 16.8944 | 0 |
| Area | Mission and West County | 116 | 14.7583 | 15.3566 | 15.8242 | 15.8242 | 0 |
| Area | Edinburg, Pharr, San Juan, Alamo | 225 | 28.626 | 33.3826 | 31.2678 | 31.2679 | 0 |
| Area | Mid-Valley (Weslaco, Donna, Mercedes) | 131 | 16.6667 | 15.885 | 15.8098 | 15.8099 | 0 |
| Area | Unincorporated and rural | 156 | 19.8473 | 16.0063 | 20.2038 | 20.2037 | 0 |
| Tenure | Owner | 580 | 73.7913 | 72.6861 | 66.6865 | 66.6865 | 0 |
| Tenure | Renter | 185 | 23.5369 | 24.2961 | 30.2957 | 30.2957 | 0 |
| Tenure | Not answered | 21 | 2.6718 | 3.0179 | 3.0179 | 3.0179 | 0 |

**Sheet: Headlines**

| Effect of weighting on headline items |   |   |   |   |   |
|---|---|---|---|---|---|
| Item | Headline | Answered (n) | Unweighted % | Weighted % | Change (points) |
| Q1 | Quality of life in the county: excellent or good | 777 | 56.6281 | 54.6395 | -1.9885 |
| Q2 | County headed in the right direction | 775 | 44.9032 | 42.1497 | -2.7535 |
| Q5 | Street flooding a major problem near home | 776 | 35.3093 | 35.0967 | -0.2126 |
| Q8 | Went without medical care because of cost, past 12 months | 776 | 24.8711 | 29.2745 | 4.4034 |
| Q11 | Home internet not reliable enough or no home internet | 776 | 30.4124 | 27.0626 | -3.3498 |

## weighting.py

[Open the file](output/weighting.py) · Python code, 42 KB

```
"""
WEIGHTING A GENERAL POPULATION SURVEY (standard WS-03, revision 4)

This file does the weighting. It holds nothing about any one survey, and you
should not need to change it. Everything about your study goes in a short
script that calls it. Copy hccs_2026_weighting.py and edit the copy.


HOW TO WEIGHT A NEW STUDY
-------------------------
1. Put these in one folder:
     weighting.py              (this file)
     your copy of the script   (for example edinburg_2026_weighting.py)
     the data file             (.csv, one row per record, no wt_final column)
     the targets and sample workbook, and the codebook   (.xlsx)

2. Lay out the workbooks like the county survey's. These headings must be there:
     targets sheet    Raking variable | Category | Adults 18+ |
                      If under 30, combine with
     sample sheet     Stratum | Addresses on frame | Addresses released
                      (if Completes and Partials are there too, they are checked
                      against the data file)
     codebook         a "Headline items" sheet and a "Codebook" sheet
   Notes and titles above the headings are fine.

3. Open your copy of the script and work down it from the top:
     a. SETTINGS: the study name, client, dates, file names and sheet names.
     b. CODES: which answer code goes in which category.
     c. RAKING VARIABLES: one entry for each raking variable. Add or delete
        entries to suit the study. Any number will do.
     d. COLUMN NAMES: what your data file calls the case ID, stratum, etc.
   Raking variable and category names must be spelled exactly as they are in
   the targets sheet.

4. Run the script. If it finishes, it has written two files beside itself: the
   data file with wt_final added, and the weighting summary. Before you use
   them, open the summary and look at the Margins sheet (does the sample look
   right next to the targets?) and at "Categories combined".

5. If it prints STOPPED, there are no new weights, and any output files in the
   folder are from an earlier run. Read the message: it says what is wrong,
   where, and what to do. Most stops are a code with no category, or a name
   spelled two ways. Some need a decision from the study director (WS-03,
   sections 6, 8 and 12). Please don't work around those.


THINGS TO KNOW
--------------
* Refused codes belong in CODES too, marked NOT_ANSWERED. A code you leave out
  stops the run, so nothing gets put in the wrong place by accident.
* A complete with a blank raking variable counts as "Not answered". The run
  prints how many there were.
* If the study plan sets a different limit from WS-03, add it to the
  weight_survey call, for example   limits={"highest_weight": 6.0}
  The names are in STANDARD_LIMITS below. The change is shown in the summary.
* If anyone changes this file, run hccs_2025_check.py. It must say PASSED.


WHAT IS IN HERE
---------------
  read_data, read_targets, read_sample, read_headlines   read the files
  recode, recode_age, cross                              make raking categories
  weight_survey                                          calculates the weights
  headline_results                                       headline percentages
  write_weighted_data, write_summary                     write the two files

Needs Python 3.11 or later with pandas, numpy and openpyxl.
"""

import csv
import re
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
import openpyxl
import pandas as pd
from openpyxl.styles import Alignment, Font, PatternFill

NOT_ANSWERED = "Not answered"

# The limits in WS-03, revision 4. To change one for a single study, use the
# limits= option of weight_survey. Don't change it here.
STANDARD_LIMITS = {
    "most_adults": 4,           # section 3: cap on adults in household
    "adults_if_missing": 2,     # section 3: used when adults was not given
    "smallest_category": 30,    # section 6: fewer completes are combined
    "rake_tolerance": 0.001,    # section 7: percentage points from target
    "lowest_weight": 0.2,       # section 8
    "highest_weight": 5.0,      # section 8
    "trim_tolerance": 0.01,     # section 8
    "most_trim_rounds": 50,     # section 8
}

MOST_RAKE_CYCLES = 1000         # raking normally settles in under 20
MOST_BELIEVABLE_ADULTS = 20     # a bigger number is taken for a missing code
NO_CATEGORY = "no category for "


class WeightingError(Exception):
    """Something the person running the script needs to put right."""


@dataclass
class WeightingResult:
    """What weight_survey gives back."""
    weights: pd.Series          # full precision; blank (NaN) for partials
    wt_final: pd.Series         # the same, to four decimals
    margins: pd.DataFrame       # one row per raking category
    combined: list              # (raking variable, category, completes, with)
    records: int
    completes: int
    partials: int
    adults_set: int             # completes whose adult count was not given
    above_first: int            # cases over the upper limit after first rake
    below_first: int
    trim_rounds: int
    design_effect: float
    effective_n: float
    margin_of_error: float      # percentage points
    limits: dict
    changed_limits: list = field(default_factory=list)
    notes: list = field(default_factory=list)


# ---------------------------------------------------------------------------
# Small helpers
# ---------------------------------------------------------------------------

def _key(value):
    """Make 1, 1.0, "1", "01" and " 1 " all count as the same code."""
    if value is None or (isinstance(value, float) and np.isnan(value)):
        return ""
    text = str(value).strip()
    if text.lower() in ("nan", "<na>", "none"):
        return ""
    if re.fullmatch(r"-?\d+(\.0*)?", text):
        return str(int(text.split(".")[0]))
    return text


def _number(value):
    """Turn a spreadsheet or data value into a number, or None if it isn't one."""
    try:
        number = float(str(value).replace(",", "").strip())
    except ValueError:
        return None
    return number if np.isfinite(number) else None


def _quoted(names):
    return ", ".join(f'"{name}"' for name in names)


def _count(number, noun):
    return f"{number:,} {noun}" + ("" if number == 1 else "s")


def _examples(case_ids, most=5):
    case_ids = [str(c) for c in case_ids]
    more = len(case_ids) - most
    return ", ".join(case_ids[:most]) + (f" and {more} more" if more > 0 else "")


def _need_column(data, column, purpose):
    if column not in data.columns:
        raise WeightingError(
            f'The data file has no column called "{column}" (needed for {purpose}).\n'
            f"Its columns are: {', '.join(map(str, data.columns))}.\n"
            "Correct the name in the script. Capital letters count.")


# ---------------------------------------------------------------------------
# Reading the files
# ---------------------------------------------------------------------------

def find_file(name, folders):
    """Return the full path of a file, looking in each folder in turn."""
    for folder in folders:
        if (Path(folder) / name).is_file():
            return Path(folder) / name
    looked = "\n".join(f"  {folder}" for folder in folders)
    raise WeightingError(
        f'Could not find the file "{name}". Looked in:\n{looked}\n'
        "Put the file in one of those folders, or correct its name in the script.")


def _encoding(path):
    start = Path(path).read_bytes()
    if start.startswith(b"\xef\xbb\xbf"):
        return "utf-8-sig"
    try:
        start.decode("utf-8")
        return "utf-8"
    except UnicodeDecodeError:
        return "cp1252"


def _csv_rows(path):
    """Every row of a .csv as text, after checking that the columns line up."""
    with open(path, newline="", encoding=_encoding(path)) as file:
        rows = [row for row in csv.reader(file) if row]
    if len(rows) < 2:
        raise WeightingError(f"{path.name} has no records in it.")
    uneven = [row for row in rows if len(row) != len(rows[0])]
    if uneven:
        raise WeightingError(
            f"{path.name}: the heading row has {len(rows[0])} columns, but the record "
            f'starting "{uneven[0][0]}" has {len(uneven[0])}. Export the file again.')
    repeated = sorted({name for name in rows[0] if rows[0].count(name) > 1})
    if repeated:
        raise WeightingError(f"{path.name} has more than one column called "
                             f"{_quoted(repeated)}. Rename or remove the extra one.")
    return rows


def read_data(path):
    """Read the survey data, keeping every value exactly as it is in the file."""
    path = Path(path)
    if path.suffix.lower() != ".csv":
        raise WeightingError(f"{path.name} is not a .csv file. Open it in the program it "
                             "came from and save it as CSV.")
    rows = _csv_rows(path)
    return pd.DataFrame(rows[1:], columns=rows[0], dtype=object)


def _read_table(path, sheet, headings):
    """Find the heading row in a sheet and return the rows under it.

    headings is {short name: (how the heading starts, is it required)}.
    """
    path = Path(path)
    workbook = openpyxl.load_workbook(path, data_only=True)
    if sheet not in workbook.sheetnames:
        raise WeightingError(
            f'{path.name} has no sheet called "{sheet}".\n'
            f"Its sheets are: {_quoted(workbook.sheetnames)}.\n"
            "Correct the sheet name in the script.")
    rows = list(workbook[sheet].iter_rows(values_only=True))
    needed = [start for start, required in headings.values() if required]
    for number, row in enumerate(rows):
        titles = ["" if v is None else str(v).strip().lower() for v in row]
        where = {}
        for name, (start, _) in headings.items():
            hits = [i for i, t in enumerate(titles) if t.startswith(start.lower())]
            if hits:
                where[name] = hits[0]
        if all(n in where for n, (_, required) in headings.items() if required):
            table = []
            for below, values in enumerate(rows[number + 1:], start=number + 2):
                record = {n: values[i] for n, i in where.items()}
                if any(_key(v) for v in record.values()):
                    record["row"] = below
                    table.append(record)
            if not table:
                raise WeightingError(
                    f'{path.name}, sheet "{sheet}": there is nothing under the headings.')
            return table
    raise WeightingError(
        f'{path.name}, sheet "{sheet}": could not find the heading row.\n'
        f"One row must have all of these headings: {_quoted(needed)}.")


def read_targets(path, sheet):
    """Read the raking targets: counts of adults for each category."""
    rows = _read_table(path, sheet, {
        "variable": ("Raking variable", True), "category": ("Category", True),
        "adults": ("Adults", True), "combine_with": ("If under", True)})
    where = f'{Path(path).name}, sheet "{sheet}"'
    targets, seen = [], set()
    for r in rows:
        variable = str(r["variable"] or "").strip()
        category = str(r["category"] or "").strip()
        if not variable or not category:
            raise WeightingError(
                f"{where}, row {r['row']}: the raking variable or the category is "
                "blank. Fill it in on every row, or clear the row.")
        adults = _number(r["adults"])
        if adults is None or adults <= 0:
            raise WeightingError(
                f'{where}, row {r["row"]}: the number of adults for "{category}" is '
                f'"{_key(r["adults"])}". It must be a number above 0.')
        if (variable, category) in seen:
            raise WeightingError(
                f'{where}: "{variable}" has the category "{category}" twice.')
        seen.add((variable, category))
        targets.append({"variable": variable, "category": category, "adults": adults,
                        "combine_with": str(r["combine_with"] or "").strip()})
    for t in targets:
        if t["combine_with"] and ((t["variable"], t["combine_with"]) not in seen
                                  or t["combine_with"] == t["category"]):
            raise WeightingError(
                f'{where}: "{t["category"]}" is to be combined with '
                f'"{t["combine_with"]}", which is not another category of '
                f'"{t["variable"]}". Check the spelling in the targets sheet.')
    return pd.DataFrame(targets)


def read_sample(path, sheet):
    """Read the address counts for each stratum. A Total row is ignored."""
    rows = _read_table(path, sheet, {
        "stratum": ("Stratum", True), "frame": ("Addresses on frame", True),
        "released": ("Addresses released", True),
        "completes": ("Completes", False), "partials": ("Partials", False)})
    where = f'{Path(path).name}, sheet "{sheet}"'
    sample, seen = [], set()
    for r in rows:
        stratum = _key(r["stratum"])
        if not stratum or stratum.lower() == "total":
            continue
        if stratum in seen:
            raise WeightingError(f'{where}: stratum "{stratum}" is listed twice.')
        seen.add(stratum)
        frame, released = _number(r["frame"]), _number(r["released"])
        if not frame or not released or released < 0 or released > frame:
            raise WeightingError(
                f'{where}, stratum "{stratum}": addresses on frame is '
                f'"{_key(r["frame"])}" and addresses released is '
                f'"{_key(r["released"])}". Both must be numbers above 0, with '
                "released no larger than the frame.")
        sample.append({"stratum": stratum, "frame": frame, "released": released,
                       "completes": _number(r.get("completes")),
                       "partials": _number(r.get("partials"))})
    return pd.DataFrame(sample)


def read_headlines(path, sheet="Headline items", codebook_sheet="Codebook"):
    """Read the headline items, and from the codebook the codes for "Refused"."""
    name = Path(path).name
    items = _read_table(path, sheet, {
        "variable": ("Variable", True), "headline": ("Headline", True),
        "codes": ("Codes counted", True)})
    book = _read_table(path, codebook_sheet, {
        "variable": ("Variable", True), "code": ("Code", True),
        "meaning": ("Meaning", True)})
    meanings, variable = {}, None
    for r in book:
        variable = _key(r["variable"]) or variable
        if _key(r["code"]):
            meanings.setdefault(variable, {})[_key(r["code"])] = str(r["meaning"] or "")
    headlines = []
    for r in items:
        variable = _key(r["variable"])
        codes = [_key(c) for c in re.split(r"[,;]", _key(r["codes"])) if _key(c)]
        known = meanings.get(variable, {})
        unknown = [c for c in codes if c not in known]
        if not codes or unknown:
            raise WeightingError(
                f'{name}, sheet "{sheet}": the codes counted for "{variable}" are '
                f'"{_key(r["codes"])}", but the "{codebook_sheet}" sheet lists '
                f"{', '.join(known) or 'no codes'} for it. Correct one or the other.")
        headlines.append({
            "variable": variable, "headline": str(r["headline"]).strip(),
            "codes": codes, "known": list(known),
            "refused": [c for c, m in known.items()
                        if m.strip().lower().startswith("refused")]})
    return headlines


# ---------------------------------------------------------------------------
# Turning answers into raking categories
# ---------------------------------------------------------------------------

def recode(data, column, codes):
    """Turn the codes in one column into raking categories.

    codes is {code: category}. Blank becomes "Not answered". A code that is not
    listed is marked, and weight_survey will stop if a complete has it.
    """
    _need_column(data, column, "a raking variable")
    lookup = {_key(code): category for code, category in codes.items()}
    lookup.setdefault("", NOT_ANSWERED)
    return pd.Series([lookup.get(_key(v), f"{NO_CATEGORY}{column} = {_key(v)}")
                      for v in data[column]], index=data.index, dtype=object)


def recode_age(data, column, groups, refused, group_column=None, group_codes=None):
    """Turn age in years into age groups.

    groups is {category: (youngest, oldest)}. If the age is blank or is one of
    the refused codes, the answer in group_column is used, if there is one.
    """
    _need_column(data, column, "age")
    if group_column:
        fallback = recode(data, group_column, group_codes)
    else:
        fallback = pd.Series(NOT_ANSWERED, index=data.index, dtype=object)
    refused = {_key(code) for code in refused} | {""}
    result = []
    for value, other in zip(data[column], fallback):
        if _key(value) in refused:
            result.append(other)
            continue
        age = _number(value)
        fits = [name for name, (low, high) in groups.items()
                if age is not None and low <= age < high + 1]
        result.append(fits[0] if fits else f"{NO_CATEGORY}{column} = {_key(value)}")
    return pd.Series(result, index=data.index, dtype=object)


def cross(first, second):
    """Join two sets of categories: "Men" and "18-29" become "Men 18-29".

    Anyone "Not answered" on either one is "Not answered" (WS-03, section 5).
    """
    result = []
    for a, b in zip(first, second):
        unknown = [x for x in (a, b) if x.startswith(NO_CATEGORY)]
        if unknown:
            result.append(unknown[0])
        elif NOT_ANSWERED in (a, b):
            result.append(NOT_ANSWERED)
        else:
            result.append(f"{a} {b}")
    return pd.Series(result, index=first.index, dtype=object)


# ---------------------------------------------------------------------------
# The steps of WS-03
# ---------------------------------------------------------------------------

def _base_weights(strata, adults, case_ids, sample, adults_column, adults_refused,
                  limits):
    """Section 3. Returns the base weights and how many adult counts were set."""
    refused = {_key(code) for code in adults_refused} | {""}
    number, adults_set, bad = [], 0, []
    for value, case in zip(adults, case_ids):
        count = _number(value)
        if _key(value) in refused:
            adults_set += 1
            number.append(limits["adults_if_missing"])
        elif (count is None or count < 1 or count != int(count)
              or count > MOST_BELIEVABLE_ADULTS):
            bad.append((case, _key(value)))
        else:
            number.append(min(count, limits["most_adults"]))
    if bad:
        raise WeightingError(
            f'"{adults_column}" (adults in household) has values that cannot be a '
            f"number of adults: {', '.join(sorted({v for _, v in bad}))}.\n"
            f"Cases: {_examples(c for c, _ in bad)}.\n"
            "If that is a refused or don't know code, add it to adults_refused in "
            "the script. If not, correct the data.")
    rate = {s.stratum: s.frame / s.released for s in sample.itertuples()}
    return np.array([rate[s] for s in strata]) * np.array(number, float), adults_set


def _check_categories(variable, categories, case_ids, targets):
    """Section 12: every data value needs a category in the targets."""
    known = list(targets["category"])
    for label in dict.fromkeys(categories):
        if label == NOT_ANSWERED or label in known:
            continue
        cases = [c for c, v in zip(case_ids, categories) if v == label]
        if label.startswith(NO_CATEGORY):
            problem = label[len(NO_CATEGORY):]
            fix = ("Add that code to CODES in the script with its category (or "
                   "NOT_ANSWERED if it means refused), or correct the data.")
        else:
            problem = f'the category "{label}"'
            fix = ("The name must be spelled exactly the same in the script and in "
                   "the targets sheet.")
        raise WeightingError(
            f'{variable}: {_count(len(cases), "complete")} with {problem}, which '
            f"does not match any category in the targets.\n"
            f"Cases: {_examples(cases)}.\n"
            f"The target categories are: {_quoted(known)}.\n{fix}")


def _combine_small(variable, categories, targets, smallest):
    """Section 6. Returns the groups of categories, and a list of what was done."""
    order = list(targets["category"])
    named = dict(zip(targets["category"], targets["combine_with"]))
    count = {c: int(sum(v == c for v in categories)) for c in order}
    groups = [[c] for c in order]
    done = []

    def label(group):
        return " + ".join(group)

    while True:
        small = [g for g in groups if sum(count[c] for c in g) < max(smallest, 1)]
        if not small:
            return groups, done
        group = small[0]
        size = sum(count[c] for c in group)
        partners = [named[c] for c in group if named[c] and named[c] not in group]
        if not partners:
            raise WeightingError(
                f'{variable}: "{label(group)}" has {_count(size, "complete")}, fewer '
                f"than the {smallest} WS-03 requires, and the targets sheet names no "
                "other category to combine it with.\n"
                "The study director needs to decide what to do (WS-03, section 6). "
                'Put the decision in the "If under 30, combine with" column, or take '
                "the raking variable out of both the targets sheet and the script.")
        other = next(g for g in groups if partners[0] in g)
        done.append((variable, label(group), size, label(other)))
        groups.remove(other)
        groups[groups.index(group)] = sorted(group + other, key=order.index)


def _rake(weights, codes, shares, tolerance):
    """Section 7. Returns weights with a mean of 1."""
    for _ in range(MOST_RAKE_CYCLES):
        for code, share in zip(codes, shares):
            now = np.bincount(code, weights, len(share)) / weights.sum()
            weights = weights * (share / now)[code]
        gap = max(np.abs(np.bincount(code, weights, len(share)) / weights.sum()
                         - share).max() for code, share in zip(codes, shares))
        if gap * 100 <= tolerance:
            return weights / weights.mean()
    raise WeightingError(
        f"Raking did not settle: after {MOST_RAKE_CYCLES} rounds at least one category "
        f"is still {gap * 100:.3f} percentage points from its target.\n"
        "Usually two raking variables contradict each other, for example when "
        "everyone in one category of the first is in the same category of the "
        "second. Check the codes in the script, then take it to the study director "
        "(WS-03, section 12).")


def _extremes(weights, variables, labels, codes, shares, base):
    """Name the three categories that need the biggest adjustment."""
    gaps = []
    for variable, names, code, share in zip(variables, labels, codes, shares):
        now = np.bincount(code, base, len(share)) / base.sum()
        gaps += [(abs(np.log(s / n)), f"  {variable}, {name}: {100 * n:.1f}% of the "
                  f"base-weighted sample, target {100 * s:.1f}%")
                 for name, n, s in zip(names, now, share)]
    return "\n".join(text for _, text in sorted(gaps, reverse=True)[:3])


def weight_survey(data, raking, targets, sample, *, case_id, disposition, stratum,
                  adults, adults_refused, complete_codes=(110,), partial_codes=(120,),
                  limits=None):
    """Weight a survey to WS-03 and return a WeightingResult.

    data            the survey data, from read_data
    raking          {raking variable: categories}, one for each raking variable,
                    made with recode, recode_age or cross
    targets         from read_targets
    sample          from read_sample
    case_id, disposition, stratum, adults
                    what the data file calls these columns
    adults_refused  codes that mean the number of adults was not given
    complete_codes, partial_codes
                    disposition codes; only change these if the study's differ
    limits          only for limits the study director has changed, for example
                    {"highest_weight": 6.0}
    """
    # Limits
    changes = dict(limits or {})
    unknown = [k for k in changes if k not in STANDARD_LIMITS]
    if unknown:
        raise WeightingError(f"There is no limit called {_quoted(unknown)}. "
                             f"The limits are: {_quoted(STANDARD_LIMITS)}.")
    limits = {**STANDARD_LIMITS, **changes}
    changed = [f"{k.replace('_', ' ')} {v} (standard {STANDARD_LIMITS[k]})"
               for k, v in changes.items() if v != STANDARD_LIMITS[k]]

    # Columns and case IDs
    for column, purpose in ((case_id, "the case ID"), (disposition, "the disposition"),
                            (stratum, "the stratum"), (adults, "adults in household")):
        _need_column(data, column, purpose)
    data = data.copy()
    original_index = data.index
    data.index = range(len(data))
    repeated = data[case_id][data[case_id].duplicated()]
    if len(repeated):
        raise WeightingError(
            f"Some case IDs are in the data file more than once: {_examples(repeated)}.\n"
            "Remove the duplicates first, or those people will count twice.")

    # Section 2: who gets a weight
    status = np.array([_key(v) for v in data[disposition]], dtype=object)
    complete = np.isin(status, [_key(c) for c in complete_codes])
    partial = np.isin(status, [_key(c) for c in partial_codes])
    if not (complete | partial).all():
        odd = sorted(set(status[~(complete | partial)]))
        raise WeightingError(
            f'The disposition column "{disposition}" has values that are neither '
            f"complete nor partial: {_quoted(odd)}.\n"
            f"Cases: {_examples(data[case_id][~(complete | partial)])}.\n"
            "Take those records out, correct them, or add the code to partial_codes "
            "in the script if they should stay in the file without a weight.")
    n = int(complete.sum())
    if n == 0:
        raise WeightingError("There are no completes in the data file.")
    case_ids = list(data[case_id][complete])

    # Strata, and the field counts where the sample sheet has them
    strata = np.array([_key(v) for v in data[stratum]], dtype=object)
    missing = sorted(set(strata) - set(sample["stratum"]))
    if missing:
        raise WeightingError(
            f'Stratum {_quoted(missing)} is in the data file but not in the sample '
            f"counts, which list {_quoted(sample['stratum'])}.\n"
            f"Cases: {_examples(data[case_id][np.isin(strata, missing)])}.\n"
            "Add its counts to the sample sheet, or correct the data.")
    for who, mask in (("completes", complete), ("partials", partial)):
        for s in sample.itertuples():
            expected, found = getattr(s, who), int((mask & (strata == s.stratum)).sum())
            if expected is not None and not np.isnan(expected) and expected != found:
                raise WeightingError(
                    f'Stratum "{s.stratum}": the sample sheet says {expected:.0f} {who}, '
                    f"but the data file has {found}.\n"
                    "Find out which is right. The data file may be an early or "
                    "incomplete version. If the data file is right, correct the count "
                    "in the sample sheet.")

    # Section 3: base weights
    base, adults_set = _base_weights(strata[complete], data[adults][complete], case_ids,
                                     sample, adults, adults_refused, limits)

    # The raking variables in the script and the targets must be the same ones
    wanted = list(dict.fromkeys(targets["variable"]))
    for names, other, here, there in (
            (wanted, raking, "the targets sheet", "the script"),
            (raking, wanted, "the script", "the targets sheet")):
        extra = [v for v in names if v not in other]
        if extra:
            raise WeightingError(
                f"Raking variable {_quoted(extra)} is in {here} but not in {there}.\n"
                f"In the targets sheet: {_quoted(wanted)}.\n"
                f"In the script: {_quoted(raking)}.\n"
                "Spell the name the same in both, or add or remove it so they match.")

    # Sections 4 to 6: categories and their targets
    codes, shares, labels, combined, notes = [], [], [], [], []
    for variable in wanted:
        if len(raking[variable]) != len(data):
            raise WeightingError(
                f'The categories for "{variable}" were not made from this data file. '
                "Make them with recode, recode_age or cross.")
        categories = [c for c, keep in zip(raking[variable], complete) if keep]
        rows = targets[targets["variable"] == variable]
        _check_categories(variable, categories, case_ids, rows)
        groups, done = _combine_small(variable, categories, rows,
                                      limits["smallest_category"])
        combined += done
        adults_in = dict(zip(rows["category"], rows["adults"]))
        share = np.array([sum(adults_in[c] for c in g) for g in groups])
        share = share / share.sum()
        place = {c: i for i, g in enumerate(groups) for c in g}
        names = [" + ".join(g) for g in groups]
        if NOT_ANSWERED in categories:
            place[NOT_ANSWERED] = len(groups)
            names.append(NOT_ANSWERED)
        code = np.array([place[c] for c in categories])
        if NOT_ANSWERED in categories:
            missing_share = base[code == len(groups)].sum() / base.sum()
            share = np.append(share * (1 - missing_share), missing_share)
            blank = int((code == len(groups)).sum())
            notes.append(f'{variable}: {_count(blank, "complete")} in "Not answered"')
        codes.append(code)
        shares.append(share)
        labels.append(names)

    # Sections 7 and 8: rake, trim, rake again
    low, high = limits["lowest_weight"], limits["highest_weight"]
    slack = limits["trim_tolerance"]
    weights = _rake(base, codes, shares, limits["rake_tolerance"])
    above, below = int((weights > high).sum()), int((weights < low).sum())
    rounds = 0
    while weights.max() > high + slack or weights.min() < low - slack:
        if rounds == limits["most_trim_rounds"]:
            raise WeightingError(
                f"Trimming did not settle in {rounds} rounds: the weights still run from "
                f"{weights.min():.3f} to {weights.max():.3f}, and the limits are {low} "
                f"to {high}.\n"
                "The limits and the targets are in conflict, so the study director must "
                "decide what gives (WS-03, section 8). The categories furthest from "
                "their targets before raking are:\n"
                + _extremes(weights, wanted, labels, codes, shares, base))
        weights = _rake(np.clip(weights, low, high), codes, shares,
                        limits["rake_tolerance"])
        rounds += 1

    # Section 10: precision
    design_effect = n * (weights ** 2).sum() / weights.sum() ** 2
    effective_n = n / design_effect

    # Sample against targets, for the Margins sheet
    margins = []
    for variable, names, code, share in zip(wanted, labels, codes, shares):
        count = np.bincount(code, minlength=len(share))
        before = np.bincount(code, base, len(share)) / base.sum()
        after = np.bincount(code, weights, len(share)) / weights.sum()
        for i, name in enumerate(names):
            margins.append({"variable": variable, "category": name,
                            "completes": int(count[i]),
                            "unweighted": 100 * count[i] / n,
                            "base_weighted": 100 * before[i],
                            "target": 100 * share[i], "final": 100 * after[i]})

    everyone = np.full(len(data), np.nan)
    everyone[complete] = weights
    return WeightingResult(
        weights=pd.Series(everyone, index=original_index, name="weight"),
        wt_final=pd.Series(np.round(everyone, 4), index=original_index, name="wt_final"),
        margins=pd.DataFrame(margins), combined=combined, records=len(data),
        completes=n, partials=int(partial.sum()), adults_set=adults_set,
        above_first=above, below_first=below, trim_rounds=rounds,
        design_effect=float(design_effect), effective_n=float(effective_n),
        margin_of_error=float(100 * 1.96 * np.sqrt(0.25 / effective_n)),
        limits=limits, changed_limits=changed, notes=notes)


# ---------------------------------------------------------------------------
# Results and output files
# ---------------------------------------------------------------------------

def headline_results(data, result, headlines):
    """Headline percentages, unweighted and weighted.

    The base is every complete who answered, don't know included. Blank and
    refused are left out.
    """
    rows = []
    complete = result.weights.notna().to_numpy()
    weights = result.weights.to_numpy()
    for item in headlines:
        _need_column(data, item["variable"], "a headline item")
        answers = np.array([_key(v) for v in data[item["variable"]]], dtype=object)
        if not any("-" in code for code in item["known"]):
            odd = sorted(set(answers[complete]) - set(item["known"]) - {""})
            if odd:
                raise WeightingError(
                    f'"{item["variable"]}" has the value {_quoted(odd)}, which is not in '
                    "the codebook. Correct the data or the codebook.")
        base = complete & (answers != "") & ~np.isin(answers, item["refused"])
        if not base.any():
            raise WeightingError(f'No one answered "{item["variable"]}", which is a '
                                 "headline item. Check the column name in the codebook.")
        counted = np.isin(answers, item["codes"])
        unweighted = 100 * (counted & base).sum() / base.sum()
        weighted = 100 * weights[counted & base].sum() / weights[base].sum()
        rows.append({"item": item["variable"].upper(), "headline": item["headline"],
                     "answered": int(base.sum()), "unweighted": float(unweighted),
                     "weighted": float(weighted), "change": float(weighted - unweighted)})
    return pd.DataFrame(rows)


def _cannot_save(path):
    return WeightingError(f'Could not save "{Path(path).name}". If it is open in Excel, '
                          "close it and run the script again.")


def write_weighted_data(source, path, result):
    """Copy the data file, adding wt_final as the last column (section 9)."""
    source, path = Path(source), Path(path)
    if source.resolve() == path.resolve():
        raise WeightingError("The output data file has the same name as the original. "
                             "Give it a new name in the script.")
    encoding = _encoding(source)
    with open(source, newline="", encoding=encoding) as file:
        line_end = "\r\n" if file.readline().endswith("\r\n") else "\n"
    rows = _csv_rows(source)
    if "wt_final" in rows[0]:
        raise WeightingError(f"{source.name} already has a wt_final column. "
                             "Start from the file without it.")
    if len(rows) - 1 != len(result.wt_final):
        raise WeightingError(f"{source.name} has {len(rows) - 1} records, but "
                             f"{len(result.wt_final)} were weighted.")
    added = ["wt_final"] + ["" if pd.isna(w) else f"{w:.4f}" for w in result.wt_final]
    try:
        with open(path, "w", newline="", encoding=encoding) as file:
            csv.writer(file, lineterminator=line_end).writerows(
                row + [value] for row, value in zip(rows, added))
    except PermissionError:
        raise _cannot_save(path) from None


def write_summary(path, result, headlines, *, title, client, field_dates, weighted_by,
                  date_weighted):
    """Write the three-sheet weighting summary (section 11)."""
    bold = Font(name="Calibri", size=11, bold=True)
    plain = Font(name="Calibri", size=11)
    book = openpyxl.Workbook()

    def start_sheet(sheet, heading, widths):
        sheet["A1"] = heading
        sheet["A1"].font = Font(name="Calibri", size=14, bold=True)
        for letter, width in zip("ABCDEFGH", widths):
            sheet.column_dimensions[letter].width = width
        sheet.page_setup.orientation = "landscape"
        sheet.page_setup.fitToWidth, sheet.page_setup.fitToHeight = 1, 0
        sheet.sheet_properties.pageSetUpPr.fitToPage = True

    def heading_row(sheet, row, names):
        for column, name in enumerate(names, start=1):
            cell = sheet.cell(row, column, name)
            cell.font = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
            cell.fill = PatternFill("solid", fgColor="1F4E5F")
            cell.alignment = Alignment(vertical="center", wrap_text=True)

    def put(sheet, row, values, formats=None):
        for column, value in enumerate(values, start=1):
            cell = sheet.cell(row, column, value)
            cell.font = plain
            if formats and formats[column - 1]:
                cell.number_format = formats[column - 1]

    # Summary
    low, high = result.limits["lowest_weight"], result.limits["highest_weight"]
    smallest = result.limits["smallest_category"]
    weights = result.weights.dropna()
    sheet = book.active
    sheet.title = "Summary"
    start_sheet(sheet, f"Weighting summary: {title}", (44, 46, 12, 18))
    blocks = [
        [("Client", client, "General"), ("Field dates", field_dates, "General"),
         ("Weighted by", weighted_by or None, "General"),
         ("Date weighted", date_weighted, "General")],
        [("Records in data file", result.records, "#,##0"),
         ("Completes weighted", result.completes, "#,##0"),
         ("Partials, not weighted", result.partials, "#,##0"),
         (f"Completes with adult count set to {result.limits['adults_if_missing']}",
          result.adults_set, "0"),
         ("Raking variables", ", ".join(dict.fromkeys(result.margins["variable"])),
          "General")],
        [(f"Cases above {high} after first rake", result.above_first, "0"),
         (f"Cases below {low} after first rake", result.below_first, "0"),
         ("Smallest final weight", float(weights.min()), "0.000"),
         ("Largest final weight", float(weights.max()), "0.000"),
         ("Mean final weight", float(weights.mean()), "0.000")],
        [("Design effect", result.design_effect, "0.00"),
         ("Effective sample size", result.effective_n, "0"),
         ("Margin of error, 95%, full sample (points)", result.margin_of_error, "0.0")]]
    if result.changed_limits:
        blocks[2].append(("Limits changed from WS-03", "; ".join(result.changed_limits),
                          "General"))
    row = 3
    for block in blocks:
        for name, value, number_format in block:
            sheet.cell(row, 1, name).font = bold
            cell = sheet.cell(row, 2, value)
            cell.font, cell.number_format = plain, number_format
            cell.alignment = Alignment(horizontal="left", wrap_text=True)
            row += 1
        row += 1
    sheet.cell(row, 1, f"Categories combined (fewer than {smallest} completes)")
    sheet.cell(row, 1).font = Font(name="Calibri", size=12, bold=True)
    heading_row(sheet, row + 1, ("Raking variable", "Category", "Completes",
                                 "Combined with"))
    for i, line in enumerate(result.combined or [("None", None, None, None)], row + 2):
        put(sheet, i, line)
        sheet.cell(i, 4).alignment = Alignment(horizontal="left", indent=1)


… (the rest is in the original file)
```
