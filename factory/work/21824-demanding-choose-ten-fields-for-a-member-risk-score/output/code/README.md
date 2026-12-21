# Member risk score: field selection, January 2027

Chooses ten fields from the 73 in the matrix, fits the weights, tests them on the January 2025 file and builds the workbook.

## Run it

    pip install -r requirements.txt
    python run_analysis.py --inputs ../../inputs --work work
    python build_workbook.py --inputs ../../inputs --work work --out ../risk_score_fields_2027.xlsx

`--inputs` is the folder holding these four files, with their original names:
`member_year_matrix.csv`, `scoring_file_2025-01-06.csv`, `field_dictionary.xlsx`, `feed_rates_2027.xlsx`.

The first script takes 8 to 15 minutes on one processor. Most of that is the held-out tests. Random seeds are fixed, so the results repeat.
The `work` folder will hold member IDs and health data (`top200.csv`). Treat it like the source files.

The workbook holds formulas. Open and save it once in Excel or LibreOffice if another program needs to read the calculated values.

## Files

| File | What it does |
|---|---|
| `riskfields.py` | Limits and settings, file loading, feed costs, logistic fit, field search, held-out tests |
| `run_analysis.py` | The analysis, in numbered steps. Writes CSV tables and `results.json` to `work` |
| `reasons.py` | The written reason for each of the 73 fields. Figures are filled in from the results |
| `build_workbook.py` | Lays the results out in Excel |

## Method

1. **Who may compete.** A field is dropped before any modelling if the scoring table cannot hold it (text, dates, code labels), if it was written with hindsight, if its supplier contract has ended, or if it is late in January. "Late" means the January 2025 file differs from the settled 2024 rows for more than 1% of adults, or holds less than 95% of the settled total.
2. **Blanks are zero** in fitting as well as scoring, because the table reads them so.
3. **Search.** Logistic regression on feature years 2022 and 2023. Fields are added one at a time, then swapped singly and in pairs until the likelihood stops improving. Outcomes from 2025 are not used.
4. **Feeds.** The search is repeated for each affordable set of feeds. Sets are compared on events among the top 200, with people held out. The January 2025 results are reported beside these.
5. **Weights** are rounded to four decimals, as loaded. Standard errors are clustered by person.
6. **Test.** The weights score the January 2025 file as it was loaded. Ties are broken by member ID.

## To refit in a later year

A refit needs a January file kept exactly as it was loaded, and a matrix that holds the settled rows and the outcomes for that same year.

1. **Put the new files in the inputs folder.** Keep the column names. Name each matrix year in `feature_year` as now.
2. **Change the settings at the top of `riskfields.py`.** No year or file name is set anywhere else in the calculations.

   | Setting | Now | What it is |
   |---|---|---|
   | `SCORING_FILE` | `scoring_file_2025-01-06.csv` | The January file used for the test |
   | `SCORED_YEAR` | 2024 | The feature year that file describes |
   | `TRAIN_YEARS` | (2022, 2023) | Feature years used for the fit, oldest first, at least two. Never include `SCORED_YEAR`. The year before the last one must also be in the matrix |
   | `PILOT_YEAR` | 2022 | The year the pilot was built on. Leave it, and keep those rows in the matrix |
   | `RATES_FILE`, `RATES_SHEET`, `FORMS_COUNT` | 2027 rates, 2025 forms | The rate file, its sheet, and the row with the count of returned forms |
   | `MAX_FIELDS`, `BUDGET`, `N_CALLS` | 10, 25,000, 200 | The limits |

3. **Review the lists under the settings.** `HINDSIGHT` and `ENDED` name fields ruled out because of how they were recorded in this data. Change them if a feed or a record has changed.
4. **Run both scripts.** If the chosen feeds are no longer pharmacy and hospital messages, change `pool` in step 3 of `run_analysis.py`, and the `("RX+AD", SET)` and `["RX", "AD"]` lookups and the cost rows in `build_workbook.py`. If a new field is chosen, add its description to `MEANING` in `build_workbook.py`.
5. **Rewrite the words.** The titles, notes and reasons in `build_workbook.py` and `reasons.py` were written for this run. Search both files for `202` to find every date, and read each reason again against the new figures. Figures in braces fill themselves in.

Before relying on a new field, compare a January file with the settled rows for the same year, as step 1 of the method does.
