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
