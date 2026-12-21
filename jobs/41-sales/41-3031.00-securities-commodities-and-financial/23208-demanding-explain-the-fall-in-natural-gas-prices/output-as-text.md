# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Gas\_price\_attribution\_5Dec-16Jan.xlsx

[Open the file](output/Gas_price_attribution_5Dec-16Jan.xlsx) · Excel workbook, 198 KB

**Sheet: Summary**

| What moved gas, 5 December 2025 to 16 January 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Working file behind the memo to the Pricing Committee chair. Every figure on this page is a live link. Prices in \$/MMBtu; gas in Bcf. |   |   |   |   |   |
| 1. The fall, by factor, \$/MMBtu |   |   |   |   |   |
| Factor | Contribution | Share | Range: largest | Range: smallest | Why it is soft, or not |
| Warmer forecasts (F01) | -1.494 | 0.7101 | -1.6011 | -1.3869 | Firm. Holds when the sensitivity is set only on data before 5 December. |
| Storage reports: more gas left than the survey expected (F03) | -0.3297 | 0.1567 | -0.4382 | -0.2212 | Six reports only. Assumes the market saw through the 12 Bcf reclassification. |
| LNG outage at Calder Pass (F06) | 0 | 0 | -0.0438 | 0 | Two events. Down on 23 December, back on 2 January. |
| Prompt contract changing from January to February | -0.148 | 0.0703 | -0.148 | -0.148 | Arithmetic, from the settlement file. |
| All other factors in the register | 0 | 0 |   |   | None is measurable: Factor tests and Register sheets. |
| Unexplained | -0.1323 | 0.0629 | -0.2919 | -0.0748 | All of it falls on 13-16 January. The EIA outlook is a candidate, not a finding. |
| Settlement change, \$5.289 to \$3.185 | -2.104 | 1 |   |   |   |
| 2. End-March storage, Bcf |   |   |   |   |   |
|   | 5 December | 16 January | Change |   |   |
| Central projection, to the nearest 10 | 1660 | 1950 | 290 |   | Unrounded change 298. Typical model miss 37 Bcf before any change in the weather. |
| Against the five-winter average at that date | -130 | 160 |   |   |   |
| Weather |   |   | 139.514 |   | Warm days already burned less gas; that does not reverse. |
| Production, exports and border flows that last |   |   | 117.427 |   | Production up, LNG up by less. |
| Outage, reclassification, unexplained |   |   | 40.6152 |   | See Storage sheet for each line. |
| 3. The log |   |   |   |   |   |
| Stands | 11 |   |   |   |   |
| Stands in part | 2 |   |   |   |   |
| Does not stand | 15 |   |   |   |   |
| Sum of the moves as logged, \$/MMBtu | -2.56 |   |   |   |   |
| Sum of the moves as ruled, \$/MMBtu | -1.3718 |   |   |   | The rest is weather on days nobody logged it, the contract roll and the unexplained part. |
| 4. The register |   |   |   |   |   |
| Active | 2 |   |   |   | F01, F03 |
| Watch | 6 |   |   |   | F04, F05, F06, F08, F11, F12 |
| Dormant | 5 |   |   |   | F07, F09, F10, F13, F15 |
| Dropped | 2 |   |   |   | F02 (duplicates F01 and F03), F14 (no path to the price) |
| 5. The \$4.75 |   |   |   |   |   |
| February and March, average settlement on 16 January | 3.1045 |   |   |   | Use this in place of \$4.75, rounded to \$3.10 |
| The same if the midday run of 16 January holds | 3.3756 |   |   |   | Not in the settlement. Check against 20 January trading |
| Colder forecast needed for \$4.75 on February, HDD | 76.8883 |   |   |   | By 28 January |
| Coldest two weeks of the last five winters, HDD above normal | 90.7 |   |   |   | February 2021. The 15-day forecast would have to match it |
| Assumptions that matter |   |   |   |   |   |
| 1. Settlement is at 14:30 ET. The morning (00Z) run counts for that day; the midday (12Z) run counts for the next. |   |   |   |   |   |
| 2. Forecast news is measured on the same calendar days in both runs. The raw 15-day total rises in December just because the window rolls into January. |   |   |   |   |   |
| 3. The change is measured on the contract that is prompt that day. The step from January to February on 30 December is shown on its own. |   |   |   |   |   |
| 4. The 29 December storage report is read as -81 (flow), not -93. Read at -93, storage reports explain less; see the Regression sheet. |   |   |   |   |   |
| 5. Production for 14-16 January is on early cycles that print about 2 Bcf/d low, so the 3-13 January average is carried forward. |   |   |   |   |   |
| 6. Not in the folder: EIA outlook figures, coal prices, interest rates, and anything after 16 January. |   |   |   |   |   |
| Checks passed | 12 of 12 |   |   |   |   |

**Sheet: Daily attribution**

| Daily attribution of the prompt settlement change |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each row: change from the previous settlement. Contribution = sensitivity (Regression sheet) x the news that arrived between the two settlements. Rows above 8 December are used only to estimate the sensitivities. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Trade date | Day | Previous settlement | Days between | Prompt contract | Prompt settlement | Change in prompt | Change, same contract | Change from contract roll | Forecast revision on days both runs cover, HDD | New days entering the window, HDD vs normal | Storage miss as published, Bcf (+ = bearish) | Reclass adjustment, Bcf | WEATHER NEWS: forecast revision, HDD | STORAGE NEWS: miss used, Bcf | LNG NEWS: Calder step, Bcf/d |
| Review total, 8 Dec to 16 Jan |   |   |   |   |   | -2.104 | -1.956 | -0.148 | -70.4 | -3 | 27 | 12 | -73.4 | 39 | 0 |
| Estimation sample before the review |   |   |   |   |   | 1.12 | 0.746 | 0.374 | 35.3 | 10 | -12 | 0 | 45.3 | -12 | 0 |
| Grey rows: estimation sample only. White rows: the review. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2025-11-04 | Tue | 2025-11-03 | 1 | NGZ25 | 4.23 | 0.061 | 0.061 | 0 | 3.4 | -0.3 | 0 | 0 | 3.1 | 0 | 0 |
| 2025-11-05 | Wed | 2025-11-04 | 1 | NGZ25 | 4.187 | -0.043 | -0.043 | 0 | -2 | -0.1 | 0 | 0 | -2.1 | 0 | 0 |
| 2025-11-06 | Thu | 2025-11-05 | 1 | NGZ25 | 4.239 | 0.052 | 0.052 | 0 | 3.5 | 0.5 | 4 | 0 | 4 | 4 | 0 |
| 2025-11-07 | Fri | 2025-11-06 | 1 | NGZ25 | 4.345 | 0.106 | 0.106 | 0 | 4.8 | 0.1 | 0 | 0 | 4.9 | 0 | 0 |
| 2025-11-10 | Mon | 2025-11-07 | 3 | NGZ25 | 4.176 | -0.169 | -0.169 | 0 | -5.8 | 1.9 | 0 | 0 | -3.9 | 0 | 0 |
| 2025-11-11 | Tue | 2025-11-10 | 1 | NGZ25 | 4.056 | -0.12 | -0.12 | 0 | -5.2 | 0.1 | 0 | 0 | -5.1 | 0 | 0 |
| 2025-11-12 | Wed | 2025-11-11 | 1 | NGZ25 | 4.115 | 0.059 | 0.059 | 0 | 2.7 | 0.2 | 0 | 0 | 2.9 | 0 | 0 |
| 2025-11-13 | Thu | 2025-11-12 | 1 | NGZ25 | 4.039 | -0.076 | -0.076 | 0 | -3.6 | -0.1 | 0 | 0 | -3.7 | 0 | 0 |
| 2025-11-14 | Fri | 2025-11-13 | 1 | NGZ25 | 3.973 | -0.066 | -0.066 | 0 | -5.9 | -0.1 | -6 | 0 | -6 | -6 | 0 |
| 2025-11-17 | Mon | 2025-11-14 | 3 | NGZ25 | 4.084 | 0.111 | 0.111 | 0 | -2.5 | 4.7 | 0 | 0 | 2.2 | 0 | 0 |
| 2025-11-18 | Tue | 2025-11-17 | 1 | NGZ25 | 4.186 | 0.102 | 0.102 | 0 | 3.7 | 0.1 | 0 | 0 | 3.8 | 0 | 0 |
| 2025-11-19 | Wed | 2025-11-18 | 1 | NGZ25 | 4.153 | -0.033 | -0.033 | 0 | 0.7 | 0.3 | 0 | 0 | 1 | 0 | 0 |
| 2025-11-20 | Thu | 2025-11-19 | 1 | NGZ25 | 4.019 | -0.134 | -0.134 | 0 | -4.9 | 0.2 | 3 | 0 | -4.7 | 3 | 0 |
| 2025-11-21 | Fri | 2025-11-20 | 1 | NGZ25 | 4.097 | 0.078 | 0.078 | 0 | 2.7 | 0.3 | 0 | 0 | 3 | 0 | 0 |
| 2025-11-24 | Mon | 2025-11-21 | 3 | NGZ25 | 4.249 | 0.152 | 0.152 | 0 | 7.8 | 0.7 | 0 | 0 | 8.5 | 0 | 0 |
| 2025-11-25 | Tue | 2025-11-24 | 1 | NGZ25 | 4.407 | 0.158 | 0.158 | 0 | 4.6 | 0.5 | 0 | 0 | 5.1 | 0 | 0 |
| 2025-11-26 | Wed | 2025-11-25 | 1 | NGF26 | 4.883 | 0.476 | 0.102 | 0.374 | 3.9 | 0 | -5 | 0 | 3.9 | -5 | 0 |
| 2025-11-28 | Fri | 2025-11-26 | 2 | NGF26 | 4.903 | 0.02 | 0.02 | 0 | 2.7 | 0.6 | 0 | 0 | 3.3 | 0 | 0 |
| 2025-12-01 | Mon | 2025-11-28 | 3 | NGF26 | 5.08 | 0.177 | 0.177 | 0 | 11.8 | -0.3 | 0 | 0 | 11.5 | 0 | 0 |
| 2025-12-02 | Tue | 2025-12-01 | 1 | NGF26 | 5.2 | 0.12 | 0.12 | 0 | 6.7 | 0.4 | 0 | 0 | 7.1 | 0 | 0 |
| 2025-12-03 | Wed | 2025-12-02 | 1 | NGF26 | 5.277 | 0.077 | 0.077 | 0 | 4.7 | -0.1 | 0 | 0 | 4.6 | 0 | 0 |
| 2025-12-04 | Thu | 2025-12-03 | 1 | NGF26 | 5.246 | -0.031 | -0.031 | 0 | -3.9 | -0.3 | -8 | 0 | -4.2 | -8 | 0 |
| 2025-12-05 | Fri | 2025-12-04 | 1 | NGF26 | 5.289 | 0.043 | 0.043 | 0 | 5.4 | 0.7 | 0 | 0 | 6.1 | 0 | 0 |
| 2025-12-08 | Mon | 2025-12-05 | 3 | NGF26 | 4.929 | -0.36 | -0.36 | 0 | -13.9 | -3.2 | 0 | 0 | -17.1 | 0 | 0 |
| 2025-12-09 | Tue | 2025-12-08 | 1 | NGF26 | 4.831 | -0.098 | -0.098 | 0 | -5.8 | -0.1 | 0 | 0 | -5.9 | 0 | 0 |
| 2025-12-10 | Wed | 2025-12-09 | 1 | NGF26 | 4.784 | -0.047 | -0.047 | 0 | -3.5 | 0.4 | 0 | 0 | -3.1 | 0 | 0 |
| 2025-12-11 | Thu | 2025-12-10 | 1 | NGF26 | 4.85 | 0.066 | 0.066 | 0 | 4 | 0.1 | 3 | 0 | 4.1 | 3 | 0 |
| 2025-12-12 | Fri | 2025-12-11 | 1 | NGF26 | 4.676 | -0.174 | -0.174 | 0 | -6.3 | -0.5 | 0 | 0 | -6.8 | 0 | 0 |
| 2025-12-15 | Mon | 2025-12-12 | 3 | NGF26 | 4.329 | -0.347 | -0.347 | 0 | -19 | 2.2 | 0 | 0 | -16.8 | 0 | 0 |
| 2025-12-16 | Tue | 2025-12-15 | 1 | NGF26 | 4.236 | -0.093 | -0.093 | 0 | -4.7 | -0.3 | 0 | 0 | -5 | 0 | 0 |
| 2025-12-17 | Wed | 2025-12-16 | 1 | NGF26 | 4.287 | 0.051 | 0.051 | 0 | 3 | 0.1 | 0 | 0 | 3.1 | 0 | 0 |
| 2025-12-18 | Thu | 2025-12-17 | 1 | NGF26 | 4.147 | -0.14 | -0.14 | 0 | -3.4 | -0.4 | 9 | 0 | -3.8 | 9 | 0 |
| 2025-12-19 | Fri | 2025-12-18 | 1 | NGF26 | 4.339 | 0.192 | 0.192 | 0 | 6.5 | -0.6 | 0 | 0 | 5.9 | 0 | 0 |
| 2025-12-22 | Mon | 2025-12-19 | 3 | NGF26 | 4.135 | -0.204 | -0.204 | 0 | -10 | -0.2 | 0 | 0 | -10.2 | 0 | 0 |
| 2025-12-23 | Tue | 2025-12-22 | 1 | NGF26 | 3.876 | -0.259 | -0.259 | 0 | -6 | 0.1 | 0 | 0 | -5.9 | 0 | -1.7 |
| 2025-12-24 | Wed | 2025-12-23 | 1 | NGF26 | 3.921 | 0.045 | 0.045 | 0 | 3.2 | -0.3 | 0 | 0 | 2.9 | 0 | 0 |
| 2025-12-26 | Fri | 2025-12-24 | 2 | NGF26 | 3.969 | 0.048 | 0.048 | 0 | 3.9 | -3.1 | 0 | 0 | 0.8 | 0 | 0 |
| 2025-12-29 | Mon | 2025-12-26 | 3 | NGF26 | 4.154 | 0.185 | 0.185 | 0 | 10.9 | 1.4 | -2 | 12 | 12.3 | 10 | 0 |
| 2025-12-30 | Tue | 2025-12-29 | 1 | NGG26 | 3.887 | -0.267 | -0.119 | -0.148 | -3.5 | -0.5 | 0 | 0 | -4 | 0 | 0 |
| 2025-12-31 | Wed | 2025-12-30 | 1 | NGG26 | 3.684 | -0.203 | -0.203 | 0 | -5.9 | 0.5 | 7 | 0 | -5.4 | 7 | 0 |
| 2026-01-02 | Fri | 2025-12-31 | 2 | NGG26 | 3.6 | -0.084 | -0.084 | 0 | -10.4 | 1.6 | 0 | 0 | -8.8 | 0 | 1.7 |
| 2026-01-05 | Mon | 2026-01-02 | 3 | NGG26 | 3.368 | -0.232 | -0.232 | 0 | -10.4 | -1.8 | 0 | 0 | -12.2 | 0 | 0 |
| 2026-01-06 | Tue | 2026-01-05 | 1 | NGG26 | 3.224 | -0.144 | -0.144 | 0 | -7.4 | 0.4 | 0 | 0 | -7 | 0 | 0 |
| 2026-01-07 | Wed | 2026-01-06 | 1 | NGG26 | 3.144 | -0.08 | -0.08 | 0 | -5.5 | 0.4 | 0 | 0 | -5.1 | 0 | 0 |
| 2026-01-08 | Thu | 2026-01-07 | 1 | NGG26 | 3.102 | -0.042 | -0.042 | 0 | -2.7 | 0 | -4 | 0 | -2.7 | -4 | 0 |
| 2026-01-09 | Fri | 2026-01-08 | 1 | NGG26 | 3.029 | -0.073 | -0.073 | 0 | -3.3 | -0.8 | 0 | 0 | -4.1 | 0 | 0 |
| 2026-01-12 | Mon | 2026-01-09 | 3 | NGG26 | 3.197 | 0.168 | 0.168 | 0 | 8.4 | 1.2 | 0 | 0 | 9.6 | 0 | 0 |
| 2026-01-13 | Tue | 2026-01-12 | 1 | NGG26 | 3.28 | 0.083 | 0.083 | 0 | 5.4 | -0.4 | 0 | 0 | 5 | 0 | 0 |
| 2026-01-14 | Wed | 2026-01-13 | 1 | NGG26 | 3.18 | -0.1 | -0.1 | 0 | -2.4 | 0.3 | 0 | 0 | -2.1 | 0 | 0 |
| 2026-01-15 | Thu | 2026-01-14 | 1 | NGG26 | 3.158 | -0.022 | -0.022 | 0 | 5.5 | 0.4 | 14 | 0 | 5.9 | 14 | 0 |
| 2026-01-16 | Fri | 2026-01-15 | 1 | NGG26 | 3.185 | 0.027 | 0.027 | 0 | 2.9 | 0.1 | 0 | 0 | 3 | 0 | 0 |

… (more columns in the original file)

(1 chart on this sheet)

**Sheet: Regression**

| Sensitivities, re-estimated for this review, and how far they move under other choices |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Live LINEST on the Daily attribution sheet. No intercept: a day with no news should have no explained change, so any drift falls into "unexplained". |   |   |   |   |   |   |   |   |
| Base model: same-contract change = a x forecast revision + b x storage miss + c x LNG step |   |   |   |   |   |   |   |   |
|   | Weather, \$ per HDD | Storage miss, \$ per Bcf | LNG outage, \$ per Bcf/d |   |   |   |   |   |
| Register, January 2025 | 0.012 | -0.005 | 0.1 | LNG: 2025 register figure |   |   |   |   |
| January 2026 (used throughout) | 0.0204 | -0.0085 | 0.0688 |   |   |   |   |   |
| Standard error | 0.0007 | 0.0014 | 0.014 |   |   |   |   |   |
| t-statistic | 27.8962 | -6.0772 | 4.93 |   |   |   |   |   |
| Observations | 51 |   |   |   |   |   |   |   |
| Sample | 4 Nov 2025 to 16 Jan 2026 |   |   |   |   |   |   |   |
| Fit: share of daily variance explained (R-squared about the mean) | 0.9411 |   |   |   |   |   |   |   |
| Typical daily miss, \$/MMBtu | 0.0335 |   |   |   |   |   |   |   |
| Check on the LNG events: estimated separately, do the two legs match? |   |   |   |   |   |   |   |   |
| Trip, 23 Dec: move left after weather, \$/MMBtu | -0.1389 |   |   |   |   |   |   |   |
| Return, 2 Jan: move left after weather, \$/MMBtu | 0.0951 |   |   |   |   |   |   |   |
| Net of the two, \$/MMBtu | -0.0438 | Only two events, so the size is soft. The base model gives both legs the same size, hence a net of zero. |   |   |   |   |   |   |
| Calder Pass feedgas, Bcf/d |   |   |   |   |   |   |   |   |
| Normal (6-21 Dec) | 2.2687 |   |   |   |   |   |   |   |
| During the outage, full days (23 Dec - 1 Jan) | 0.576 |   |   |   |   |   |   |   |
| Step used, Bcf/d | 1.7 | Kessler No. 52 says "about 1.7". |   |   |   |   |   |   |
| How far the answer moves under other choices |   |   |   |   |   |   |   |   |
| Choice | Weather, \$ per HDD | Storage, \$ per Bcf | LNG, \$ per Bcf/d | Weather contribution | Storage contribution | LNG contribution | Unexplained | What it tests |
| Base: all 51 days | 0.0204 | -0.0085 | 0.0688 | -1.494 | -0.3297 | 0 | -0.1323 | Used throughout |
| Only the 23 days before the review | 0.019 | -0.007 | 0.0688 | -1.3921 | -0.272 | 0 | -0.2919 | Sensitivities fixed before the fall began, so the fall cannot flatter them |
| Only the 28 days of the review | 0.0209 | -0.009 | 0.0693 | -1.5316 | -0.3496 | 0 | -0.0748 | Sensitivities from the fall alone |
| With an intercept | 0.0202 | -0.008 | 0.0687 | -1.4831 | -0.3131 | 0 | -0.1598 | Allows a daily drift; the drift is counted as unexplained |
| 29 Dec storage report taken at -93, not -81 | 0.0198 | -0.0084 | 0.0683 | -1.452 | -0.2279 | 0 | -0.2761 | Ignores the reclassification |
| January 2025 register sensitivities | 0.012 | -0.005 | 0.1 | -0.8808 | -0.195 | 0 | -0.8802 | The desk's old numbers: they leave most of the fall unexplained |
| Range quoted: widest of +/- 2 standard errors and the first five choices above |   |   |   |   |   |   |   |   |
|   | Weather | Storage reports | Unexplained |   |   |   |   |   |
| Largest negative | -1.6011 | -0.4382 | -0.2919 |   |   |   |   |   |
| Smallest negative | -1.3869 | -0.2212 | -0.0748 |   |   |   |   |   |
| The February and March contracts on their own (the two months the draft paper prices) |   |   |   |   |   |   |   |   |
|   | Weather, \$ per HDD | Storage, \$ per Bcf | LNG, \$ per Bcf/d | Change 5 Dec - 16 Jan | Weather contribution | Storage contribution | Unexplained |   |
| February 2026 (NGG26) | 0.0187 | -0.0084 | 0.0627 | -1.861 | -1.3734 | -0.3286 | -0.159 |   |
| March 2026 (NGH26) | 0.0151 | -0.0079 | 0.0558 | -1.547 | -1.1076 | -0.3097 | -0.1297 |   |
| Where the unexplained part falls |   |   |   |   |   |   |   |   |
| 8 Dec to 12 Jan | 0.0015 |   |   |   |   |   |   |   |
| 13 to 16 Jan (from the day of the EIA outlook) | -0.1338 | All of it sits in the last four days. The EIA outlook of 13 Jan is a candidate; its figures are not in the folder, so this stays unexplained. |   |   |   |   |   |   |
| For comparison: unexplained, 4 Nov to 5 Dec | -0.2775 | The model missed by more than this in November, with no outlook in play. A gap of 13 cents is not unusual. |   |   |   |   |   |   |

**Sheet: Factor tests**

| Do the factors the desk named add anything once weather, storage reports and the LNG outage are in? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each candidate is added on its own to the base model. \|t\| below 2 means no measurable effect. Full sample, 4 Nov 2025 to 16 Jan 2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Candidate | Added effect, \$ per unit | Standard error | t-statistic | Contribution over review, \$/MMBtu | Reading |   |   |   |   |   |   |   |   |   |   |
| European gas price, TTF, \$/MMBtu | -0.0053 | 0.0318 | -0.1673 | -0.0086 | No measurable effect |   |   |   |   |   |   |   |   |   |   |
| Dollar: euro in US cents | -0.0237 | 0.0178 | -1.3286 | -0.0092 | No measurable effect |   |   |   |   |   |   |   |   |   |   |
| Production, first-published print, Bcf/d | -0.0103 | 0.0124 | -0.8265 | -0.0041 | No measurable effect |   |   |   |   |   |   |   |   |   |   |
| Canadian net imports, Bcf/d | 0.0045 | 0.0293 | 0.1548 | 0.0005 | No measurable effect | HDD | Miss | LNG | TTF change | HDD | Miss | LNG | EURUSD change x100 | HDD | Miss |
| Same-day midday (12Z) run, HDD: arrives after settlement | 0.0003 | 0.0014 | 0.2342 | 0.0025 | No measurable effect | 3.1 | 0 | 0 | -0.1434 | 3.1 | 0 | 0 | -0.2 | 3.1 | 0 |
|   |   |   |   |   |   | -2.1 | 0 | 0 | 0.111 | -2.1 | 0 | 0 | 0.4 | -2.1 | 0 |
|   |   |   |   |   |   | 4 | 4 | 0 | -0.1756 | 4 | 4 | 0 | -0.03 | 4 | 4 |
| Europe on the day, and since |   |   |   |   |   | 4.9 | 0 | 0 | 0.0409 | 4.9 | 0 | 0 | 0.19 | 4.9 | 0 |
|   | 12 Dec 2025 | 15 Dec 2025 | 16 Jan 2026 | 12 to 15 Dec | 15 Dec to 16 Jan | -3.9 | 0 | 0 | 0.0054 | -3.9 | 0 | 0 | -0.09 | -3.9 | 0 |
| TTF, EUR/MWh | 27 | 25.1 | 31.9 | -0.0704 | 0.2709 | -5.1 | 0 | 0 | -0.028 | -5.1 | 0 | 0 | -0.16 | -5.1 | 0 |
| Henry Hub prompt, \$/MMBtu | 4.676 | 4.329 | 3.185 | -0.0742 | -0.2643 | 2.9 | 0 | 0 | -0.0525 | 2.9 | 0 | 0 | 0.17 | 2.9 | 0 |
| Margin on a Gulf cargo to Europe, \$/MMBtu | 2.5358 | 2.2799 | 6.0113 |   |   | -3.7 | 0 | 0 | -0.0048 | -3.7 | 0 | 0 | 0.06 | -3.7 | 0 |
| TTF at which a Gulf cargo stops covering its variable cost, EUR/MWh |   |   | 14.3621 |   |   | -6 | -6 | 0 | -0.0089 | -6 | -6 | 0 | -0.25 | -6 | -6 |
| 115% of Henry Hub plus shipping and regas from the file; 3.412 MMBtu per MWh. The 115% is the usual contract term, not a figure in the folder. |   |   |   |   |   | 2.2 | 0 | 0 | -0.1653 | 2.2 | 0 | 0 | 0.2 | 2.2 | 0 |
|   |   |   |   |   |   | 3.8 | 0 | 0 | -0.1108 | 3.8 | 0 | 0 | -0.22 | 3.8 | 0 |
| Production: first-published prints against later revisions |   |   |   |   |   | 1 | 0 | 0 | 0.1339 | 1 | 0 | 0 | 0.52 | 1 | 0 |
| Gas day | First published | Current | Cycle | Revision so far | Midland low, deg F | -4.7 | 3 | 0 | -0.0901 | -4.7 | 3 | 0 | 0.02 | -4.7 | 3 |
| 2026-01-09 | 108.3 | 110 | F | 1.7 | 44 | 3 | 0 | 0 | -0.1391 | 3 | 0 | 0 | -0.31 | 3 | 0 |
| 2026-01-10 | 107.9 | 109.9 | F | 2 | 43 | 8.5 | 0 | 0 | -0.0803 | 8.5 | 0 | 0 | 0.57 | 8.5 | 0 |
| 2026-01-11 | 107.8 | 109.9 | F | 2.1 | 39 | 5.1 | 0 | 0 | 0.0192 | 5.1 | 0 | 0 | -0.61 | 5.1 | 0 |
| 2026-01-12 | 107.8 | 110 | F | 2.2 | 35 | 3.9 | -5 | 0 | -0.1819 | 3.9 | -5 | 0 | 0.5 | 3.9 | -5 |
| 2026-01-13 | 107.6 | 110.1 | F | 2.5 | 38 | 3.3 | 0 | 0 | 0.0278 | 3.3 | 0 | 0 | 0.29 | 3.3 | 0 |
| 2026-01-14 | 107.9 | 107.9 | E | 0 | 33 | 11.5 | 0 | 0 | -0.2778 | 11.5 | 0 | 0 | -0.39 | 11.5 | 0 |
| 2026-01-15 | 107.6 | 107.6 | T | 0 | 33 | 7.1 | 0 | 0 | -0.0832 | 7.1 | 0 | 0 | 0.15 | 7.1 | 0 |
| 2026-01-16 | 107.5 | 107.5 | T | 0 | 29 | 4.6 | 0 | 0 | 0.0042 | 4.6 | 0 | 0 | 0.01 | 4.6 | 0 |
| Average revision, all final-cycle days |   |   |   | 2.1095 |   | -4.2 | -8 | 0 | -0.05 | -4.2 | -8 | 0 | -0.07 | -4.2 | -8 |
| Change 13 to 16 Jan: first published against first published |   |   |   | -0.1 |   | 6.1 | 0 | 0 | -0.0519 | 6.1 | 0 | 0 | 0.33 | 6.1 | 0 |
| Change 13 to 16 Jan as the desk read it (final against timely) |   |   |   | -2.6 |   | -17.1 | 0 | 0 | -0.1997 | -17.1 | 0 | 0 | 0.33 | -17.1 | 0 |
|   |   |   |   |   |   | -5.9 | 0 | 0 | 0.1535 | -5.9 | 0 | 0 | -0.31 | -5.9 | 0 |
| Power burn: has cheaper gas pulled coal plants off? |   |   |   |   |   | -3.1 | 0 | 0 | 0.035 | -3.1 | 0 | 0 | 0.01 | -3.1 | 0 |
| Power burn above its temperature line, 1 Nov - 5 Dec, Bcf/d | 0.0315 |   |   |   |   | 4.1 | 3 | 0 | -0.1412 | 4.1 | 3 | 0 | 0.03 | 4.1 | 3 |
| Power burn above its temperature line, 3 - 15 Jan, Bcf/d | 0.1389 |   |   |   |   | -6.8 | 0 | 0 | 0.0594 | -6.8 | 0 | 0 | 0.06 | -6.8 | 0 |
| Temperature line: Bcf/d per HDD | 0.2198 |   |   |   |   | -16.8 | 0 | 0 | -0.6549 | -16.8 | 0 | 0 | -0.07 | -16.8 | 0 |
| Temperature line: constant | 23.3124 |   |   |   |   | -5 | 0 | 0 | -0.0093 | -5 | 0 | 0 | 0.34 | -5 | 0 |
|   |   |   |   |   |   | 3.1 | 0 | 0 | -0.0652 | 3.1 | 0 | 0 | -0.33 | 3.1 | 0 |
|   |   |   |   |   |   | -3.8 | 9 | 0 | 0.243 | -3.8 | 9 | 0 | 0.05 | -3.8 | 9 |
|   |   |   |   |   |   | 5.9 | 0 | 0 | 0.0217 | 5.9 | 0 | 0 | -0.03 | 5.9 | 0 |
|   |   |   |   |   |   | -10.2 | 0 | 0 | 0.1357 | -10.2 | 0 | 0 | 0.21 | -10.2 | 0 |
|   |   |   |   |   |   | -5.9 | 0 | -1.7 | 0.1228 | -5.9 | 0 | -1.7 | -0.05 | -5.9 | 0 |
|   |   |   |   |   |   | 2.9 | 0 | 0 | 0.1317 | 2.9 | 0 | 0 | 0.24 | 2.9 | 0 |
|   |   |   |   |   |   | 0.8 | 0 | 0 | 0.0536 | 0.8 | 0 | 0 | -0.19 | 0.8 | 0 |
|   |   |   |   |   |   | 12.3 | 10 | 0 | 0.1352 | 12.3 | 10 | 0 | 0.02 | 12.3 | 10 |
|   |   |   |   |   |   | -4 | 0 | 0 | 0.0768 | -4 | 0 | 0 | -0.11 | -4 | 0 |
|   |   |   |   |   |   | -5.4 | 7 | 0 | 0.112 | -5.4 | 7 | 0 | 0.24 | -5.4 | 7 |
|   |   |   |   |   |   | -8.8 | 0 | 1.7 | 0.2056 | -8.8 | 0 | 1.7 | 0.04 | -8.8 | 0 |
|   |   |   |   |   |   | -12.2 | 0 | 0 | 0.2441 | -12.2 | 0 | 0 | 0.45 | -12.2 | 0 |
|   |   |   |   |   |   | -7 | 0 | 0 | 0.1719 | -7 | 0 | 0 | -0.44 | -7 | 0 |
|   |   |   |   |   |   | -5.1 | 0 | 0 | 0.0435 | -5.1 | 0 | 0 | -0.13 | -5.1 | 0 |
|   |   |   |   |   |   | -2.7 | -4 | 0 | -0.0369 | -2.7 | -4 | 0 | -0.07 | -2.7 | -4 |
|   |   |   |   |   |   | -4.1 | 0 | 0 | 0.1677 | -4.1 | 0 | 0 | 0.27 | -4.1 | 0 |
|   |   |   |   |   |   | 9.6 | 0 | 0 | 0.1458 | 9.6 | 0 | 0 | -0.02 | 9.6 | 0 |
|   |   |   |   |   |   | 5 | 0 | 0 | 0.1313 | 5 | 0 | 0 | 0.01 | 5 | 0 |
|   |   |   |   |   |   | -2.1 | 0 | 0 | 0.1344 | -2.1 | 0 | 0 | -0.33 | -2.1 | 0 |
|   |   |   |   |   |   | 5.9 | 14 | 0 | 0.0927 | 5.9 | 14 | 0 | 0.41 | 5.9 | 14 |
|   |   |   |   |   |   | 3 | 0 | 0 | 0.0978 | 3 | 0 | 0 | -0.24 | 3 | 0 |
| Data blocks start in column H (base drivers repeated beside each candidate because LINEST needs adjoining columns). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Storage**

| End-March storage: the view at the 5 December settlement, the view at the 16 January settlement, and the bridge |   |   |   |
|---|---|---|---|
| Lower 48 working gas at 31 March, Bcf. Ten-year normal weather beyond the 15-day forecast, per Register working notes, issue 3. |   |   |   |
|   | 5 December settlement | 16 January settlement | Basis |
| Last EIA week in hand | 2025-11-28 | 2026-01-09 |   |
| Working gas in that week, Bcf | 3835 | 3188 |   |
| Daily balance before weather, Bcf/d | 34.4549 | 35.5334 | Nov weeks (EIA); then plus the lasting flow changes on the Looseness sheet |
| Degree days from that week to 31 March | 3397.5 | 2163.7 | Actuals, then the 15-day forecast in the settlement, then ten-year normal |
| End-March working gas, Bcf | 1656.55 | 1954.11 |   |
| End-March working gas, rounded to 10 Bcf | 1660 | 1950 |   |
| Average of the last five winters at the end of March, Bcf | 1790 | 1790 | d\_EIA: last report of each winter at or before 2 April |
| Above (+) or below (-) that average, Bcf | -130 | 160 |   |
| Bridge, Bcf |   |   |   |
| Step | Bcf | Running level | How it is worked out |
| End-March view, 5 December | 1656.55 | 1656.55 | As above |
| Warm weather that has happened, to 15 January | 169.926 | 1826.48 | Actual degree days less the 5 December view, x b |
| Colder forecast, 16 to 30 January | -30.4119 | 1796.07 | 00Z run of 16 January less normal, x b |
| Higher production | 170.254 | 1966.32 | Change vs November to 13 Jan, then held at the January rate to 31 March |
| More LNG exports, without the outage | -73.0591 | 1893.26 | Same method |
| Canada, Mexico and pipeline fuel | 20.2321 | 1913.49 | Same method |
| Calder Pass outage, 22 December to 1 January | 18.1762 | 1931.67 | Normal less actual feedgas. One-off: the gas stays in storage |
| Reclassification to base gas, week ended 19 December | -12 | 1919.67 | Not a flow, but it leaves the working gas count for good |
| Not explained | 34.439 | 1954.11 | EIA has shown more gas left in storage to 9 January than weather and flows account for |
| End-March view, 16 January | 1954.11 | 1954.11 | As above |
| Change between the two views | 297.556 | Bridge closes |   |
| Of which weather | 139.514 |   |   |
| Of which supply and exports that last | 117.427 |   |   |
| Of which one-offs and unexplained | 40.6152 |   |   |
| How soft is today's number? |   |   |   |
| Case | End-March, Bcf | Against central | What changes |
| Central | 1954.11 | 0 | Named flow changes last; ten-year normal weather from 31 January |
| After the midday run of 16 January | 1925.03 | -29.0813 | Not in the settlement: 15 HDD colder |
| Looseness at the clean-week reading rather than the flow reading | 1987.03 | 32.9232 | Takes EIA weeks at face value |
| Kessler/Lewis: 2.9 Bcf/d carried to 31 March | 2101.65 | 147.546 | Reproduces "north of 2.1 Tcf". It carries the holidays and the outage forward |
| February and March as warm as the five-winter average | 2194.06 | 239.95 | None of the last five winters ran colder than the ten-year normal over these weeks |
| The coldest fortnight of those winters, February 2021, on top of the forecast | 1781.71 | -172.397 | Back to about the five-winter average, not to the 5 December view |
| the same with the supply that froze off that week | 1723.37 | -230.739 | EIA model: the freeze week drew this much more than its weather |
| Typical model miss at this date (root mean square of the five back-tests below) | 37.4965 |   | Weather known, balance carried from November to early January |
| Sensitivity of the 5 December view: b one standard error higher / lower | 14 |   | Constant re-centred on November, so only the extra winter cold matters |
| 5 December view if the balance is set at the week ended 5 December, not November | 1744.79 |   | That report came on 11 December. Read that way, the 5 December view was too low |
| Range I would quote, model only: 5 December view | 1620 | 1740 | Low, high. More room above than below |
| Range I would quote, model only: 16 January view | 1920 | 1990 | Low, high. Weather could move it much further: cases above |
| Draws my model expects next |   |   |   |
| Week ended | Draw, Bcf | Degree days | Released |
| 2026-01-16 | -125.173 | 197 | Thu 22 Jan 2026, 10:30 ET |
| 2026-01-23 | -196.23 | 234.1 | Thu 29 Jan 2026, 10:30 ET |
| Not a survey. Release dates follow the usual Thursday pattern, which held in the Martin Luther King week of the last five years. |   |   |   |
| Five-winter record |   |   |   |
| Winter | Working gas at end of March | Feb-Mar HDD less normal | Back-test miss from early January, Bcf |
| 2020-21 | 1772 | -84.8 | 19.6147 |
| 2021-22 | 1386 | -21.9 | -10.6331 |
| 2022-23 | 1815 | -246.2 | -10.6164 |
| 2023-24 | 2259 | -274.3 | -67.696 |
| 2024-25 | 1705 | -4 | 42.8565 |
| Back-test: + means the model would have shown too much gas. The 2020-21 miss includes the February 2021 freeze week. |   |   |   |

**Sheet: Storage daily**

| Day-by-day storage projection, 29 November 2025 to 31 March 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Feeds the Storage sheet. Changes in flows are against the 1-28 November average. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Totals | 3347.3 | 3397.5 | 3324.1 | 3339.4 |   | 170.254 | -73.0591 | 18.1762 | 20.2321 |   |   |   |   |   |
| Date | Ten-year normal HDD | HDD, 5 Dec view | HDD, 16 Jan view | HDD, after the midday run of 16 Jan | Holiday | Production change vs Nov | LNG feedgas growth, without the outage (- = tighter) | Calder outage (+ = gas not exported) | Canada, Mexico, fuel change | Projected change, 5 Dec view | Level, 5 Dec view | Projected change, 16 Jan view | Level, 16 Jan view | Days covered by 16 Jan projection |
| 2025-11-29 | 23.9 | 32.6 | 32.6 | 32.6 | 0 | 0.0321 | -0.1457 | 0 | 0.0393 | -27.5093 | 3807.49 | 0 |   | 0 |
| 2025-11-30 | 24.2 | 25.8 | 25.8 | 25.8 | 0 | 0.0321 | -0.1057 | 0 | 0.5393 | -14.5842 | 3792.91 | 0 |   | 0 |
| 2025-12-01 | 24.4 | 28.1 | 28.1 | 28.1 | 0 | 0.2321 | -0.1157 | 0 | 0.0393 | -18.9559 | 3773.95 | 0 |   | 0 |
| 2025-12-02 | 24.7 | 21.6 | 21.6 | 21.6 | 0 | 0.1321 | -0.0857 | 0 | -0.2607 | -6.6011 | 3767.35 | 0 |   | 0 |
| 2025-12-03 | 24.9 | 26.3 | 26.3 | 26.3 | 0 | 0.1321 | -0.0157 | 0 | 0.0393 | -15.5346 | 3751.82 | 0 |   | 0 |
| 2025-12-04 | 25.2 | 32.2 | 32.2 | 32.2 | 0 | 0.2321 | -0.1857 | 0 | 0.1393 | -26.749 | 3725.07 | 0 |   | 0 |
| 2025-12-05 | 25.4 | 29.9 | 30.8 | 30.8 | 0 | 0.5321 | -0.3057 | 0 | -0.0607 | -22.3772 | 3702.69 | 0 |   | 0 |
| 2025-12-06 | 25.6 | 28.5 | 29 | 29 | 0 | 0.6321 | -0.2857 | 0 | -0.1607 | -19.7162 | 3682.97 | 0 |   | 0 |
| 2025-12-07 | 25.9 | 26.7 | 26.9 | 26.9 | 0 | 0.4321 | -0.3957 | 0 | 0.0393 | -16.2949 | 3666.68 | 0 |   | 0 |
| 2025-12-08 | 26.1 | 28.9 | 26.6 | 26.6 | 0 | 0.4321 | -0.4757 | 0 | 0.4393 | -20.4765 | 3646.2 | 0 |   | 0 |
| 2025-12-09 | 26.3 | 31.9 | 32.7 | 32.7 | 0 | 0.7321 | -0.6157 | 0 | 0.3393 | -26.1787 | 3620.02 | 0 |   | 0 |
| 2025-12-10 | 26.5 | 32.4 | 32 | 32 | 0 | 1.0321 | -0.4657 | 0 | 0.2393 | -27.1291 | 3592.89 | 0 |   | 0 |
| 2025-12-11 | 26.8 | 32.5 | 33.8 | 33.8 | 0 | 1.1321 | -0.5557 | 0 | 0.4393 | -27.3192 | 3565.57 | 0 |   | 0 |
| 2025-12-12 | 27 | 26.4 | 25.8 | 25.8 | 0 | 0.9321 | -0.5557 | 0 | -0.0607 | -15.7247 | 3549.85 | 0 |   | 0 |
| 2025-12-13 | 27.2 | 29.5 | 26.9 | 26.9 | 0 | 1.0321 | -0.4857 | 0 | 0.1393 | -21.617 | 3528.23 | 0 |   | 0 |
| 2025-12-14 | 27.4 | 27 | 25.4 | 25.4 | 0 | 0.9321 | -0.6357 | 0 | 0.0393 | -16.8651 | 3511.37 | 0 |   | 0 |
| 2025-12-15 | 27.6 | 26.5 | 24.5 | 24.5 | 0 | 1.0321 | -0.5857 | 0 | 0.4393 | -15.9147 | 3495.45 | 0 |   | 0 |
| 2025-12-16 | 27.8 | 29.1 | 26.6 | 26.6 | 0 | 1.4321 | -0.6257 | 0 | 0.1393 | -20.8567 | 3474.6 | 0 |   | 0 |
| 2025-12-17 | 28 | 27.5 | 24.3 | 24.3 | 0 | 1.4321 | -0.7057 | 0 | 0.1393 | -17.8155 | 3456.78 | 0 |   | 0 |
| 2025-12-18 | 28.2 | 29.2 | 25.1 | 25.1 | 0 | 1.2321 | -0.7557 | 0 | 0.0393 | -21.0467 | 3435.73 | 0 |   | 0 |
| 2025-12-19 | 28.4 | 29.1 | 22.8 | 22.8 | 0 | 1.3321 | -0.5557 | 0 | 0.0393 | -20.8567 | 3414.88 | 0 |   | 0 |
| 2025-12-20 | 28.5 | 28.5 | 24.1 | 24.1 | 0 | 1.0321 | -0.6957 | 0 | 0.3393 | -19.7162 | 3395.16 | 0 |   | 0 |
| 2025-12-21 | 28.7 | 28.7 | 27.6 | 27.6 | 0 | 1.3321 | -0.6757 | 0 | 0.1393 | -20.0964 | 3375.06 | 0 |   | 0 |
| 2025-12-22 | 28.9 | 28.9 | 21.3 | 21.3 | 0 | 1.5321 | -0.5845 | 1.2488 | 0.0393 | -20.4765 | 3354.59 | 0 |   | 0 |
| 2025-12-23 | 29 | 29 | 27.1 | 27.1 | 0 | 1.6321 | -0.7245 | 1.6187 | 0.0393 | -20.6666 | 3333.92 | 0 |   | 0 |
| 2025-12-24 | 29.2 | 29.2 | 24.4 | 24.4 | 1 | 1.7321 | -0.5645 | 1.7087 | 0.3393 | -16.9103 | 3317.01 | 0 |   | 0 |
| 2025-12-25 | 29.3 | 29.3 | 22 | 22 | 1 | 1.5321 | -0.5745 | 1.6887 | 0.2393 | -17.1003 | 3299.91 | 0 |   | 0 |
| 2025-12-26 | 29.5 | 29.5 | 29.9 | 29.9 | 1 | 1.2321 | -0.6845 | 1.6687 | 0.1393 | -17.4805 | 3282.43 | 0 |   | 0 |
| 2025-12-27 | 29.6 | 29.6 | 30.5 | 30.5 | 1 | 1.2321 | -0.7045 | 1.7488 | -0.1607 | -17.6706 | 3264.76 | 0 |   | 0 |
| 2025-12-28 | 29.8 | 29.8 | 27.7 | 27.7 | 1 | 1.5321 | -0.6445 | 1.6987 | -0.0607 | -18.0507 | 3246.71 | 0 |   | 0 |
| 2025-12-29 | 29.9 | 29.9 | 29.7 | 29.7 | 1 | 1.6321 | -0.7445 | 1.6587 | 0.3393 | -18.2408 | 3228.47 | 0 |   | 0 |
| 2025-12-30 | 30 | 30 | 33.2 | 33.2 | 1 | 1.6321 | -0.5945 | 1.7388 | 0.1393 | -18.4308 | 3210.04 | 0 |   | 0 |
| 2025-12-31 | 30.1 | 30.1 | 28.9 | 28.9 | 1 | 1.4321 | -0.6145 | 1.7087 | 0.0393 | -18.6209 | 3191.42 | 0 |   | 0 |
| 2026-01-01 | 30.3 | 30.3 | 34.1 | 34.1 | 1 | 1.3321 | -0.5845 | 1.6887 | 0.2393 | -19.0011 | 3172.42 | 0 |   | 0 |
| 2026-01-02 | 30.4 | 30.4 | 27.6 | 27.6 | 1 | 1.5321 | -0.6257 | 0 | 0.2393 | -19.1911 | 3153.22 | 0 |   | 0 |
| 2026-01-03 | 30.5 | 30.5 | 29.5 | 29.5 | 0 | 1.4321 | -0.5257 | 0 | 0.2393 | -23.5177 | 3129.71 | 0 |   | 0 |
| 2026-01-04 | 30.6 | 30.6 | 31.9 | 31.9 | 0 | 1.2321 | -0.6957 | 0 | 0.1393 | -23.7078 | 3106 | 0 |   | 0 |
| 2026-01-05 | 30.6 | 30.6 | 29.4 | 29.4 | 0 | 1.3321 | -0.7257 | 0 | 0.1393 | -23.7078 | 3082.29 | 0 |   | 0 |
| 2026-01-06 | 30.7 | 30.7 | 25.2 | 25.2 | 0 | 1.3321 | -0.6157 | 0 | 0.1393 | -23.8978 | 3058.39 | 0 |   | 0 |
| 2026-01-07 | 30.8 | 30.8 | 29.4 | 29.4 | 0 | 1.7321 | -0.7057 | 0 | 0.1393 | -24.0879 | 3034.31 | 0 |   | 0 |
| 2026-01-08 | 30.9 | 30.9 | 24.1 | 24.1 | 0 | 1.7321 | -0.5157 | 0 | 0.1393 | -24.278 | 3010.03 | 0 |   | 0 |
| 2026-01-09 | 30.9 | 30.9 | 23 | 23 | 0 | 1.6321 | -0.7057 | 0 | 0.1393 | -24.278 | 2985.75 | 0 | 3188 | 0 |
| 2026-01-10 | 31 | 31 | 22.8 | 22.8 | 0 | 1.5321 | -0.6157 | 0 | -0.0607 | -24.4681 | 2961.28 | -8.0263 | 3179.97 | 1 |
| 2026-01-11 | 31 | 31 | 25.5 | 25.5 | 0 | 1.5321 | -0.6657 | 0 | 0.1393 | -24.4681 | 2936.81 | -13.0083 | 3166.97 | 1 |
| 2026-01-12 | 31.1 | 31.1 | 29.9 | 29.9 | 0 | 1.6321 | -0.5457 | 0 | 0.3393 | -24.6581 | 2912.16 | -20.9515 | 3146.01 | 1 |
| 2026-01-13 | 31.1 | 31.1 | 29.6 | 29.6 | 0 | 1.7321 | -0.6057 | 0 | 0.4393 | -24.6581 | 2887.5 | -20.2413 | 3125.77 | 1 |
| 2026-01-14 | 31.1 | 31.1 | 29.4 | 29.4 | 0 | 1.5321 | -0.6294 | 0 | 0.1756 | -24.6581 | 2862.84 | -20.3484 | 3105.42 | 1 |
| 2026-01-15 | 31.2 | 31.2 | 29.4 | 29.4 | 0 | 1.5321 | -0.6294 | 0 | 0.1756 | -24.8482 | 2837.99 | -20.3484 | 3085.08 | 1 |
| 2026-01-16 | 31.2 | 31.2 | 30.4 | 30.4 | 0 | 1.5321 | -0.6294 | 0 | 0.1756 | -24.8482 | 2813.14 | -22.2492 | 3062.83 | 1 |
| 2026-01-17 | 31.2 | 31.2 | 33.2 | 33.1 | 0 | 1.5321 | -0.6294 | 0 | 0.1756 | -24.8482 | 2788.29 | -27.5713 | 3035.26 | 1 |
| 2026-01-18 | 31.2 | 31.2 | 33.2 | 33 | 0 | 1.5321 | -0.6294 | 0 | 0.1756 | -24.8482 | 2763.45 | -27.5713 | 3007.68 | 1 |
| 2026-01-19 | 31.2 | 31.2 | 32.3 | 31.9 | 0 | 1.5321 | -0.6294 | 0 | 0.1756 | -24.8482 | 2738.6 | -25.8606 | 2981.82 | 1 |
| 2026-01-20 | 31.2 | 31.2 | 36 | 36.1 | 0 | 1.5321 | -0.6294 | 0 | 0.1756 | -24.8482 | 2713.75 | -32.8933 | 2948.93 | 1 |
| 2026-01-21 | 31.2 | 31.2 | 31.2 | 31.8 | 0 | 1.5321 | -0.6294 | 0 | 0.1756 | -24.8482 | 2688.9 | -23.7698 | 2925.16 | 1 |
| 2026-01-22 | 31.1 | 31.1 | 32.4 | 33.2 | 0 | 1.5321 | -0.6294 | 0 | 0.1756 | -24.6581 | 2664.24 | -26.0507 | 2899.11 | 1 |
| 2026-01-23 | 31.1 | 31.1 | 35.8 | 36.9 | 0 | 1.5321 | -0.6294 | 0 | 0.1756 | -24.6581 | 2639.59 | -32.5132 | 2866.6 | 1 |

… (67 more rows in the original file)

**Sheet: EIA model**

| Weekly storage model: EIA net change on degree days, 2020-21 to 2024-25 winters |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Net change = winter constant - b x GWHDD + h x holiday days. 110 weeks; week ended 19 Feb 2021 (freeze-off week) has its own dummy. |   |   |   |   |   |   |   |   |   |   |   |   |
|   | b: Bcf per HDD | h: Bcf per holiday day | Weekly error, Bcf | R-squared | Weeks |   |   |   |   |   |   |   |
| Used | 1.9007 | 4.1365 | 6.4882 | 0.9944 | 110 |   |   |   |   |   |   |   |
| Standard error | 0.0149 | 0.4122 |   |   |   |   |   |   |   |   |   |   |
| 2025-26 rows at the foot are not in the fit. The week ended 19 Dec 2025 is shown at its flow of -81. |   |   |   |   |   |   |   |   |   |   |   |   |
| Week ending | Net change, Bcf | GWHDD | Holiday days | 2021-22 | 2022-23 | 2023-24 | 2024-25 | Freeze week Feb 2021 | Winter starting | HDD less normal | Working gas, Bcf | Balance left after weather and holidays, Bcf |
| 2020-11-06 | 4 | 122.2 | 0 | 0 | 0 | 0 | 0 | 0 | 2020 | 4 | 3930 | 236.271 |
| 2020-11-13 | 2 | 123.4 | 0 | 0 | 0 | 0 | 0 | 0 | 2020 | -8.3 | 3932 | 236.552 |
| 2020-11-20 | -6 | 119.3 | 0 | 0 | 0 | 0 | 0 | 0 | 2020 | -25.9 | 3926 | 220.758 |
| 2020-11-27 | 59 | 95.9 | 2 | 0 | 0 | 0 | 0 | 0 | 2020 | -62.4 | 3985 | 233.008 |
| 2020-12-04 | -77 | 159.1 | 0 | 0 | 0 | 0 | 0 | 0 | 2020 | -11.9 | 3908 | 225.408 |
| 2020-12-11 | -121 | 181.3 | 0 | 0 | 0 | 0 | 0 | 0 | 2020 | -1.3 | 3787 | 223.604 |
| 2020-12-18 | -59 | 152.3 | 0 | 0 | 0 | 0 | 0 | 0 | 2020 | -40.9 | 3728 | 230.483 |
| 2020-12-25 | -127 | 190 | 2 | 0 | 0 | 0 | 0 | 0 | 2020 | -12 | 3601 | 225.868 |
| 2021-01-01 | -134 | 202.9 | 7 | 0 | 0 | 0 | 0 | 0 | 2020 | -6.3 | 3467 | 222.705 |
| 2021-01-08 | -251 | 251.6 | 1 | 0 | 0 | 0 | 0 | 0 | 2020 | 37.1 | 3216 | 223.09 |
| 2021-01-15 | -201 | 225.3 | 0 | 0 | 0 | 0 | 0 | 0 | 2020 | 7.9 | 3015 | 227.237 |
| 2021-01-22 | -213 | 241.1 | 0 | 0 | 0 | 0 | 0 | 0 | 2020 | 22.8 | 2802 | 245.269 |
| 2021-01-29 | -197 | 224.7 | 0 | 0 | 0 | 0 | 0 | 0 | 2020 | 7.9 | 2605 | 230.097 |
| 2021-02-05 | -128 | 190.9 | 0 | 0 | 0 | 0 | 0 | 0 | 2020 | -22.3 | 2477 | 234.852 |
| 2021-02-12 | -222 | 237.7 | 0 | 0 | 0 | 0 | 0 | 0 | 2020 | 30.4 | 2255 | 229.806 |
| 2021-02-19 | -323 | 260 | 0 | 0 | 0 | 0 | 0 | 1 | 2020 | 60.3 | 1932 | 229.535 |
| 2021-02-26 | -68 | 155.3 | 0 | 0 | 0 | 0 | 0 | 0 | 2020 | -35 | 1864 | 227.185 |
| 2021-03-05 | -92 | 171.8 | 0 | 0 | 0 | 0 | 0 | 0 | 2020 | -7.6 | 1772 | 234.547 |
| 2021-03-12 | 1 | 117 | 0 | 0 | 0 | 0 | 0 | 0 | 2020 | -50.4 | 1773 | 223.387 |
| 2021-03-19 | -6 | 125.3 | 0 | 0 | 0 | 0 | 0 | 0 | 2020 | -29.4 | 1767 | 232.163 |
| 2021-03-26 | -18 | 132.3 | 0 | 0 | 0 | 0 | 0 | 0 | 2020 | -9 | 1749 | 233.468 |
| 2021-04-02 | 23 | 106 | 0 | 0 | 0 | 0 | 0 | 0 | 2020 | -21.8 | 1772 | 224.479 |
| 2021-11-05 | 3 | 120.1 | 0 | 1 | 0 | 0 | 0 | 0 | 2021 | 3.8 | 3621 | 231.279 |
| 2021-11-12 | 46 | 98.2 | 0 | 1 | 0 | 0 | 0 | 0 | 2021 | -31.6 | 3667 | 232.653 |
| 2021-11-19 | 11 | 120.5 | 0 | 1 | 0 | 0 | 0 | 0 | 2021 | -22.7 | 3678 | 240.039 |
| 2021-11-26 | -35 | 148.4 | 2 | 1 | 0 | 0 | 0 | 0 | 2021 | -8.1 | 3643 | 238.797 |
| 2021-12-03 | -56 | 152.6 | 0 | 1 | 0 | 0 | 0 | 0 | 2021 | -16.6 | 3587 | 234.053 |
| 2021-12-10 | -114 | 182 | 0 | 1 | 0 | 0 | 0 | 0 | 2021 | 1 | 3473 | 231.935 |
| 2021-12-17 | -102 | 178.9 | 0 | 1 | 0 | 0 | 0 | 0 | 2021 | -12.9 | 3371 | 238.043 |
| 2021-12-24 | -218 | 237.6 | 1 | 1 | 0 | 0 | 0 | 0 | 2021 | 36.7 | 3153 | 229.48 |
| 2021-12-31 | -164 | 227.8 | 7 | 1 | 0 | 0 | 0 | 0 | 2021 | 19.6 | 2989 | 240.034 |
| 2022-01-07 | -163 | 217.2 | 2 | 1 | 0 | 0 | 0 | 0 | 2021 | 3.3 | 2826 | 241.568 |
| 2022-01-14 | -211 | 230.3 | 0 | 1 | 0 | 0 | 0 | 0 | 2021 | 13.2 | 2615 | 226.741 |
| 2022-01-21 | -189 | 225.5 | 0 | 1 | 0 | 0 | 0 | 0 | 2021 | 7.1 | 2426 | 239.617 |
| 2022-01-28 | -186 | 223.4 | 0 | 1 | 0 | 0 | 0 | 0 | 2021 | 6.3 | 2240 | 238.626 |
| 2022-02-04 | -168 | 210.9 | 0 | 1 | 0 | 0 | 0 | 0 | 2021 | -3 | 2072 | 232.866 |
| 2022-02-11 | -127 | 195.9 | 0 | 1 | 0 | 0 | 0 | 0 | 2021 | -12.3 | 1945 | 245.355 |
| 2022-02-18 | -172 | 215 | 0 | 1 | 0 | 0 | 0 | 0 | 2021 | 14.1 | 1773 | 236.659 |
| 2022-02-25 | -132 | 194.3 | 0 | 1 | 0 | 0 | 0 | 0 | 2021 | 2.5 | 1641 | 237.314 |
| 2022-03-04 | -125 | 191.1 | 0 | 1 | 0 | 0 | 0 | 0 | 2021 | 10.1 | 1516 | 238.232 |
| 2022-03-11 | -79 | 167 | 0 | 1 | 0 | 0 | 0 | 0 | 2021 | -2.2 | 1437 | 238.424 |
| 2022-03-18 | -2 | 118.9 | 0 | 1 | 0 | 0 | 0 | 0 | 2021 | -37.6 | 1435 | 223.998 |
| 2022-03-25 | 5 | 121.3 | 0 | 1 | 0 | 0 | 0 | 0 | 2021 | -21.9 | 1440 | 235.56 |
| 2022-04-01 | -54 | 158.2 | 0 | 1 | 0 | 0 | 0 | 0 | 2021 | 28.4 | 1386 | 246.697 |
| 2022-11-04 | 100 | 77 | 0 | 0 | 1 | 0 | 0 | 0 | 2022 | -37.4 | 3601 | 246.357 |
| 2022-11-11 | 32 | 101.4 | 0 | 0 | 1 | 0 | 0 | 0 | 2022 | -26.4 | 3633 | 224.735 |
| 2022-11-18 | -30 | 142.3 | 0 | 0 | 1 | 0 | 0 | 0 | 2022 | 1 | 3603 | 240.476 |
| 2022-11-25 | -12 | 137.1 | 2 | 0 | 1 | 0 | 0 | 0 | 2022 | -17.6 | 3591 | 240.319 |
| 2022-12-02 | -69 | 163.8 | 0 | 0 | 1 | 0 | 0 | 0 | 2022 | -3.6 | 3522 | 242.341 |
| 2022-12-09 | -179 | 222.4 | 0 | 0 | 1 | 0 | 0 | 0 | 2022 | 43 | 3343 | 243.725 |
| 2022-12-16 | -171 | 210.7 | 0 | 0 | 1 | 0 | 0 | 0 | 2022 | 20.4 | 3172 | 229.486 |
| 2022-12-23 | -174 | 216.9 | 0 | 0 | 1 | 0 | 0 | 0 | 2022 | 17.2 | 2998 | 238.271 |
| 2022-12-30 | -182 | 230.7 | 7 | 0 | 1 | 0 | 0 | 0 | 2022 | 23.4 | 2816 | 227.546 |

… (68 more rows in the original file)

**Sheet: Looseness**

| What is inside "2.9 Bcf/d looser than November", and did the surplus lead the price? |   |   |   |   |   |
|---|---|---|---|---|---|
| Weeks ended 12 December to 9 January against weeks ended 7 to 28 November. |   |   |   |   |   |
| Flows, Bcf/d (Kessler Ridge daily balance, current estimates) |   |   |   |   |   |
|   | 1-28 Nov average | 3-13 Jan average (final cycle) | Change | Gas days 6 Dec - 9 Jan | Change vs Nov |
| Dry production | 108.368 | 109.9 | 1.5321 | 109.64 | 1.2721 |
| LNG feedgas | 17.0643 | 17.6936 | 0.6294 | 17.1509 | 0.0866 |
| Canada in, less Mexico out, less fuel | -7.8393 | -7.6636 | 0.1756 | -7.6857 | 0.1536 |
| Lasting looseness at the current run-rate |   |   | 1.0784 | Production, less LNG growth, plus the rest |   |
| Kessler's measure rebuilt: weekly net change less weather, five weeks against November |   |   |   |   |   |
|   | Bcf/d | Lasts? | Source |   |   |
| Year-end and Thanksgiving shutdowns (10 holiday days against 2) | 0.8864 | No | EIA model: same pattern in each of the five prior winters |   |   |
| Calder Pass outage | 0.5193 | No: back 2 Jan | Feedgas by terminal |   |   |
| Higher production | 1.2721 | Yes | Daily balance |   |   |
| LNG growth without the outage | -0.6059 | Yes: tightens | Daily balance |   |   |
| Canada, Mexico, fuel | 0.1536 | Yes | Daily balance |   |   |
| 12 Bcf reclassification (makes the raw figure look tighter) | -0.3429 | No | Kessler No. 52 |   |   |
| Not explained by the flow data | 0.8645 | Unknown | Error in either data set |   |   |
| Five-week looseness on reported figures, my rebuild | 2.7472 |   | Reported change (the -93 as published) |   |   |
| Kessler Ridge No. 2 | 2.9 |   | Used an estimate for the last week; published model not available to us |   |   |
| Clean weeks only: w/e 12 Dec, 19 Dec and 9 Jan, holidays and reclassification out | 1.4849 |   | Upper end of what may last. Each weekly reading is good to about +/-1 Bcf/d |   |   |
| Did the surplus lead the price? |   |   |   |   |   |
| Week ended | Surplus to five-year average, Bcf | Prompt on or before that Friday | Change in surplus since 5 Dec | Change in prompt since 5 Dec |   |
| 2025-11-28 | 168 | 4.903 | 44 | -0.386 |   |
| 2025-12-05 | 124 | 5.289 | 0 | 0 |   |
| 2025-12-12 | 96 | 4.676 | -28 | -0.613 |   |
| 2025-12-19 | 94 | 4.339 | -30 | -0.95 |   |
| 2025-12-26 | 177 | 3.969 | 53 | -1.32 |   |
| 2026-01-02 | 195 | 3.6 | 71 | -1.689 |   |
| 2026-01-09 | 245 | 3.029 | 121 | -2.26 |   |
| The surplus shrank for two weeks while the price lost almost a dollar. It is the running total of past weather and past supply, both already counted. |   |   |   |   |   |

**Sheet: Log rulings**

| Ruling on every entry in the price driver log |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| STANDS = right driver, sign and day, and the amount booked is within \$0.05 of mine. IN PART = the driver is real but the day or the amount is wrong. DOES NOT = wrong driver, wrong sign, counted elsewhere, or after the settlement. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Entry | Date | Time | Logged by | Driver | Move attributed | Writer comment | RULING | Amount I put against it | Reason | Counted under | Settlement it could reach | Prompt change that day | of which weather | of which storage report | of which LNG |
| DL-201 | 2025-12-08 | 08:10 | H. Richards | Weekend runs dropped the mid/late December cold | -0.36 | Gap lower on open, never filled | Stands | -0.3481 | The run fell 17 HDD over the weekend; at 2.0 cents that is the whole move. | Weather | 2025-12-08 | -0.36 | -0.3481 | 0 | 0 |
| DL-202 | 2025-12-08 | 11:30 | L. Weaver | Production at new high on KREA file | -0.1 | Associated gas, Permian mainly | Does not stand | 0 | No new high on the day: first print 107.0 against 107.1 on 5 Dec. Weather explains the day. The rising trend is real and enters through the storage reports. | - | 2025-12-08 | -0.36 | -0.3481 | 0 | 0 |
| DL-203 | 2025-12-09 | 09:05 | H. Richards | Warm again overnight | -0.1 |   | Stands | -0.1201 | Six HDD warmer overnight. | Weather | 2025-12-09 | -0.098 | -0.1201 | 0 | 0 |
| DL-204 | 2025-12-10 | 13:05 | F. Moreno | DOE grants non-FTA export authorization to Port Averill Phase 2 (1.6 Bcf/d) | 0.1 | Would have been down more without it | Does not stand | 0 | Expected that week, no investment decision, first LNG second half of 2030. No path to this winter's price. | - | 2025-12-10 | -0.047 | -0.0631 | 0 | 0 |
| DL-205 | 2025-12-11 | 10:30 | L. Weaver | Storage -129 vs survey -132 | -0.03 | Small miss | Stands | -0.0254 | A 3 Bcf miss is worth 3 cents. The price rose that day because the forecast turned colder. | Storage reports | 2025-12-11 | 0.066 | 0.0835 | -0.0254 | 0 |
| DL-206 | 2025-12-12 | 10:20 | F. Moreno | Dollar weaker after the Fed cut | 0.05 | Commodities bid generally | Does not stand | 0 | The euro was unchanged and gas fell 17 cents. The dollar shows no measurable effect in 51 days. | - | 2025-12-12 | -0.174 | -0.1384 | 0 | 0 |
| DL-207 | 2025-12-14 | 19:20 | F. Moreno | Ceasefire framework headlines, Russia/Ukraine. TTF called sharply lower for Monday | -0.35 | TTF off 7% Monday. Our move same day, same size | Does not stand | 0 | Same 35 cents as DL-208. The warmer forecast explains all but half a cent. TTF is now above its pre-headline level; we are not. Kessler counted no cancelled cargoes. | - | 2025-12-15 | -0.347 | -0.342 | 0 | 0 |
| DL-208 | 2025-12-15 | 08:40 | H. Richards | Weekend runs warm, Christmas week gone | -0.35 |   | Stands | -0.342 | The run fell 17 HDD over the weekend; that covers the day. | Weather | 2025-12-15 | -0.347 | -0.342 | 0 | 0 |
| DL-209 | 2025-12-17 | 16:10 | L. Weaver | FERC certificate for Laurel Crossing expansion (0.8 Bcf/d, Appalachia to Ohio) | -0.05 | More gas our way. 2028 in service per the order | Does not stand | 0 | In service November 2028. The price rose on the 17th; the forecast and the storage report explain the 18th. | - | 2025-12-18 | -0.14 | -0.0773 | -0.0761 | 0 |
| DL-210 | 2025-12-18 | 10:30 | L. Weaver | Storage -143 vs survey -152 | -0.1 |   | Stands | -0.0761 | A 9 Bcf bearish miss. Mine is 2 cents smaller, within the error. | Storage reports | 2025-12-18 | -0.14 | -0.0773 | -0.0761 | 0 |
| DL-211 | 2025-12-19 | 14:00 | H. Richards | Short covering ahead of the weekend | 0.19 |   | Does not stand | 0 | Six HDD colder explains 12 of the 19 cents. CFTC shows shorts rose that week, so no covering. Seven cents unexplained. | - | 2025-12-19 | 0.192 | 0.1201 | 0 | 0 |
| DL-212 | 2025-12-22 | 16:40 | L. Weaver | Calder Pass LNG trip, two of three trains down, feedgas -1.7 Bcf/d | -0.2 | Explains today | Stands in part | -0.117 | Right event, wrong day. It broke after the 22 Dec settlement and hit on the 23rd. Weather explains the 22nd. | LNG outage | 2025-12-23 | -0.259 | -0.1201 | 0 | -0.117 |
| DL-213 | 2025-12-23 | 14:45 | H. Richards | Holiday liquidation in a thin book | -0.26 | No news that I can see | Does not stand | 0 | There was news: warmer forecast (12 cents) and the Calder outage (12 cents). CFTC shows longs down only 7,600 that week. | - | 2025-12-23 | -0.259 | -0.1201 | 0 | -0.117 |
| DL-214 | 2025-12-29 | 12:00 | L. Weaver | Storage -93 vs survey -91. Bullish print | 0.19 | Late release because of the federal closure | Does not stand | -0.0845 | Wrong sign. Twelve Bcf was a reclassification; the flow was -81 against -91, which is bearish. The price rose on colder weather. | Storage reports | 2025-12-29 | 0.185 | 0.2504 | -0.0845 | 0 |
| DL-215 | 2025-12-30 | 14:40 | H. Richards | Prompt off hard, year-end selling | -0.27 | Gapped lower and stayed there | Does not stand | 0 | Fifteen of the 27 cents is the prompt changing from January to February. February itself fell 12 cents, 8 of them weather. CFTC does show funds selling that week, but only 4 cents are left to explain. | - | 2025-12-30 | -0.267 | -0.0814 | 0 | 0 |
| DL-216 | 2025-12-31 | 12:00 | L. Weaver | Storage -59 vs survey -66 | -0.2 |   | Stands in part | -0.0592 | Right driver and sign. A 7 Bcf miss is worth 6 cents, not 20; warmer weather took another 11. | Storage reports | 2025-12-31 | -0.203 | -0.1099 | -0.0592 | 0 |
| DL-217 | 2026-01-02 | 08:15 | L. Weaver | Calder Pass back, feedgas recovering | 0.07 |   | Stands | 0.117 | Right, and worth about 12 cents. Soft: there are only two outage days to measure from. | LNG outage | 2026-01-02 | -0.084 | -0.1791 | 0 | 0.117 |
| DL-218 | 2026-01-02 | 09:10 | H. Richards | First half of January warmer over the holiday | -0.15 |   | Stands | -0.1791 | Nine HDD warmer over the holiday. The return of Calder Pass hid part of it. | Weather | 2026-01-02 | -0.084 | -0.1791 | 0 | 0.117 |
| DL-219 | 2026-01-05 | 08:30 | H. Richards | Weekend runs warm again | -0.23 |   | Stands | -0.2483 | Twelve HDD warmer over the weekend. | Weather | 2026-01-05 | -0.232 | -0.2483 | 0 | 0 |
| DL-220 | 2026-01-06 | 09:40 | F. Moreno | Washington floats ending USMCA tariff exemption for Canadian energy | -0.14 | Trade policy risk getting priced | Does not stand | 0 | Weather explains the full 14 cents. The story was in print on the 5th, flows did not change, and a tariff on imports would raise our price, not cut it. | - | 2026-01-06 | -0.144 | -0.1425 | 0 | 0 |
| DL-221 | 2026-01-07 | 10:15 | F. Moreno | Follow-through on Canada tariff story | -0.08 |   | Does not stand | 0 | Repeat of an old story. Weather explains more than the whole move. | - | 2026-01-07 | -0.08 | -0.1038 | 0 | 0 |
| DL-222 | 2026-01-08 | 10:30 | L. Weaver | Storage -109 vs survey -105 | 0.03 | Bullish, market did not care | Stands | 0.0338 | Bullish by 4 Bcf, 3 cents. The market did care; a warmer forecast outweighed it. | Storage reports | 2026-01-08 | -0.042 | -0.055 | 0.0338 | 0 |
| DL-223 | 2026-01-09 | 15:30 | D. Lewis | Storage surplus to five-year average keeps widening | -0.25 | Cumulative since mid-December | Does not stand | 0 | Counted twice. The surplus is the running total of the weather and storage news already booked. It also narrowed, 124 to 94 Bcf, while the price lost its first 95 cents. | - | 2026-01-09 | -0.073 | -0.0835 | 0 | 0 |
| DL-224 | 2026-01-12 | 08:20 | H. Richards | Colder second half of January | 0.17 |   | Stands | 0.1954 | Ten HDD colder over the weekend. | Weather | 2026-01-12 | 0.168 | 0.1954 | 0 | 0 |
| DL-225 | 2026-01-13 | 12:00 | D. Lewis | EIA STEO raises 2026 production forecast | -0.15 | Cumulative, spread over the week | Does not stand | 0 | Price rose 8 cents that day and the EIA figures are not in the folder. The timing is worth checking: my unexplained 13 cents all falls on 13-16 Jan, so that is the ceiling. | - | 2026-01-13 | 0.083 | 0.1018 | 0 | 0 |
| DL-226 | 2026-01-14 | 10:50 | L. Weaver | Production off 2.2 Bcf/d day on day, freeze-offs | 0.1 | Should support us | Does not stand | 0 | No freeze-off. A timely-cycle print was set against a final one. First print to first print, output rose 0.3. Midland low 33 F. The price fell. | - | 2026-01-14 | -0.1 | -0.0427 | 0 | 0 |
| DL-227 | 2026-01-15 | 10:30 | L. Weaver | Storage -114 vs survey -128 | -0.12 | Ugly number | Stands | -0.1184 | A 14 Bcf bearish miss, 12 cents. Colder weather hid it: the price closed down only 2. | Storage reports | 2026-01-15 | -0.022 | 0.1201 | -0.1184 | 0 |
| DL-228 | 2026-01-16 | 15:25 | H. Richards | Midday Euro ensemble much colder, +15 HDD | 0.03 | Why we closed up | Does not stand | 0 | Delivered 15:13 ET, after the settlement. The overnight run explains the 3-cent gain. On like days it is worth about +\$0.31 on Tuesday 20 Jan. | - | 2026-01-20 | n/a | n/a | n/a | n/a |
|   |   |   |   | Sum | -2.56 |   |   | -1.3718 |   |   |   |   |   |   |   |
| From the log to the attribution, \$/MMBtu |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   | Log entries as ruled |   |   |   | -1.3718 |   |   |   |   |   |   |   |
|   |   |   |   | Weather on days with no weather entry in the log |   |   |   | -0.4519 |   |   |   |   |   |   |   |
|   |   |   |   | Storage reports not logged |   |   |   | 0 |   |   |   |   |   |   |   |
|   |   |   |   | LNG not logged |   |   |   | 0 |   |   |   |   |   |   |   |
|   |   |   |   | Contract roll, 30 December (nobody logged it) |   |   |   | -0.148 |   |   |   |   |   |   |   |
|   |   |   |   | Unexplained |   |   |   | -0.1323 |   |   |   |   |   |   |   |
|   |   |   |   | Settlement change, 5 December to 16 January |   |   |   | -2.104 |   |   |   |   |   |   |   |
|   |   |   |   | Count of rulings |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   | Stands |   |   |   | 11 |   |   |   |   |   |   |   |
|   |   |   |   | Stands in part |   |   |   | 2 |   |   |   |   |   |   |   |
|   |   |   |   | Does not stand |   |   |   | 15 |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Register**

| Price driver register PDR-GAS, Henry Hub |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Review January 2026: 5 Dec 2025 to 16 Jan 2026. Columns and status tests follow the working notes, issue 3. Contributions add to the settlement change. DRAFT for Market Risk check. |   |   |   |   |   |   |   |   |   |   |
| ID | Factor | How it reaches price | Sensitivity, \$/MMBtu (Jan 2025) | Status (Jan 2025) | Owner | Sensitivity (Jan 2026) | Contribution 5 Dec - 16 Jan, \$/MMBtu | Status (Jan 2026) | Evidence | Next trigger: what, level, date |
| F01 | Short-range temperature forecast (GWHDD) | Heating demand, then storage | 0.012 per HDD revision | Active | H. Richards | 0.020 per HDD of like-for-like revision (+/-0.001). Sample 4 Nov 2025 to 16 Jan 2026, 51 days, R2 0.94. | -1.494 | Active | ecmwf\_ens\_gwhdd\_runs.csv: runs revised by -73 HDD net between the 5 Dec and 16 Jan 00Z runs, same days compared. Range -\$1.60 to -\$1.39. | \$4.75 on February needs the 15-day forecast 77 HDD colder than the 16 Jan 00Z run, by Wed 28 Jan. March needs 85 to 114, by Wed 25 Feb. If the cold now forecast drops out, expect about -\$0.33. |
| F02 | Storage level against five-year average | Scarcity / comfort late in the withdrawal season | 0.10 per 50 Bcf | Active | D. Lewis | Not set. The same Bcf is already priced in F01 and F03. | 0 | Dropped | eia\_storage\_weekly\_L48.csv: surplus 124 Bcf at 5 Dec, 94 at 19 Dec, 245 at 9 Jan. Price lost \$0.95 while the surplus shrank. It is the running total of F01 and F03. | No trigger of its own. Keep the end-March projection (Storage sheet, now 1,950 Bcf) as the summary of F01 and F03; D. Lewis to re-run it each Thursday. |
| F03 | Weekly storage report against survey | New information on the balance | 0.005 per Bcf | Active | L. Weaver | 0.0085 per Bcf of miss (+/-0.0028). Sample 4 Nov 2025 to 16 Jan 2026, 51 days, R2 0.94. | -0.3297 | Active | eia\_storage\_weekly\_L48.csv: six reports, 39 Bcf bearish in total, after adding back the 12 Bcf reclassification in the 29 Dec report (Kessler No. 52). Range -\$0.44 to -\$0.22. This is how extra supply reached the price. | Thu 22 Jan, 10:30 ET, week ended 16 Jan. My model has -125 Bcf. A 6 Bcf miss either way is worth 5 cents. A draw under 115 means looser than I carry; over 140, tighter. |
| F04 | Lower 48 dry production | Supply | 0.15 per Bcf/d | Active | L. Weaver | No separate daily effect: -0.010 per Bcf/d, t -0.8. Sample as F01. | 0 | Watch | KREA daily balance: output up 1.5 Bcf/d, November to 3-13 Jan, final cycle. Adds 170 Bcf to end-March storage. My reading: the market learned of it through the weekly storage reports, so the money is in F03 and is not counted twice. | KREA final-cycle 7-day average at or above 111.0 (looser) or at or below 109.0 (tighter) by Fri 30 Jan. Next EIA outlook, February: any change to the 2026 production forecast. |
| F05 | Freeze-offs | Short-lived supply loss | 0.08 per Bcf/d | Watch | L. Weaver | Not measurable: none this winter. Keep 0.08 per Bcf/d until there is one. | 0 | Watch | KREA: first prints 107.6 on 13 Jan and 107.5 on 16 Jan. The 2.6 fall compares a timely print with a final one. Midland low 29 F on 16 Jan. Kessler No. 52: no material freeze-offs. | First print down 2 Bcf/d or more on first print for two days running, confirmed on the final cycle, 18 to 31 Jan (Kessler puts the coldest days after the 18th). Desk check: Midland below 20 F. |
| F06 | LNG feedgas and terminal outages | Export demand | 0.10 per Bcf/d | Active | L. Weaver | 0.07 per Bcf/d (+/-0.03). Two events only, so soft. Sample as F01. | 0 | Watch | KREA LNG by terminal: Calder Pass down 1.7 Bcf/d, 22 Dec to 1 Jan. Cost \$0.12 on 23 Dec and gave it back on 2 Jan. Net nil, so below the 5-cent test for Active. | Total feedgas below 16.2 Bcf/d (now 17.7) for two days: about -\$0.10. Any week to 25 Feb. |
| F07 | LNG export licensing (DOE) and new project approvals | Future export demand | not set | Watch | F. Moreno | No sensitivity: nothing to measure. | 0 | Dormant | Kessler Nos. 49 and 50: Port Averill Phase 2 authorized 10 Dec as expected, no investment decision, first LNG second half of 2030. | None in the next two contract months. Revisit on a final investment decision; matters from the second half of 2030. |
| F08 | European and Asian gas prices; Russia/Ukraine | Export pull | 0.05 per \$1 TTF | Active | F. Moreno | -0.005 per \$1 TTF, t -0.2: no measurable effect. Sample as F01. | 0 | Watch | global\_gas\_prices.csv: TTF 27.00 on 12 Dec, 25.10 on 15 Dec, 31.90 on 16 Jan. Export margin widened to \$6.01. Kessler No. 50: no cancellations. | Any cancelled February or March cargo in the Kessler count, or TTF at or below EUR 14/MWh, where exports stop paying (now 31.90). By Wed 25 Feb. |
| F09 | Canadian imports and US tariff policy | Import supply and border cost | 0.10 per Bcf/d | Watch | F. Moreno | 0.005 per Bcf/d, t 0.2: no measurable effect. Sample as F01. | 0 | Dormant | Kessler Nos. 1 and 2: exemption in force, nothing in the Federal Register, flows unchanged at 6.1 Bcf/d. Forecast revisions explain 6 and 7 Jan. Industrial load is flat, so no demand effect either. | USMCA joint review, July 2026. A Federal Register notice before then moves this to Watch. A tariff on imports would push Henry Hub up. |
| F10 | Exports to Mexico | Export demand | 0.10 per Bcf/d | Dormant | F. Moreno | Not measurable: flows did not move. | 0 | Dormant | KREA daily balance: 6.2 Bcf/d in every week of the review. | None near-term. Revisit if the 7-day average leaves 5.7 to 6.7 Bcf/d; otherwise at the next full review. |
| F11 | Coal-to-gas switching in power | Price-sensitive demand | not set | Watch | D. Lewis | Not measurable: no response yet. | 0 | Watch | KREA daily balance: power burn stood +0.0 Bcf/d from its temperature line before 5 Dec and +0.1 in January, with gas \$2 cheaper. No coal prices in the folder. | Power burn 1.5 Bcf/d or more above its temperature line for seven days, by Wed 25 Feb. It would put a floor under the price, not a path to \$5. |
| F12 | Managed-money positioning | Amplifies other moves | not set | Watch | H. Richards | Not set: positions follow the price, and data arrive 3 to 7 days late. | 0 | Watch | cftc\_managed\_money\_ng.csv: net 91,764 on 2 Dec to -45,260 on 13 Jan. Short covering (19 Dec) and liquidation (23 Dec) do not show in the data. Year-end selling (30 Dec) does, but only 4 cents of that day is left to explain. | CFTC report due Fri 23 Jan (positions at 20 Jan): shorts down 25,000 or more in a week means a squeeze is adding to a cold rally. |
| F13 | Interstate pipeline certificates (FERC) | Takeaway capacity | not set | Watch | L. Weaver | No sensitivity: nothing to measure. | 0 | Dormant | Kessler No. 50 and DL-209: Laurel Crossing, 0.8 Bcf/d, in service November 2028. The price rose on the day. | None near-term. Matters from November 2028. |
| F14 | Dollar and interest rates | General commodity demand | not set | Dormant | F. Moreno | -0.024 per US cent on the euro, t -1.3: no measurable effect. Sample as F01. | 0 | Dropped | global\_gas\_prices.csv: the euro moved 1.1656 to 1.1695, under half a percent, while gas fell 40%. No working path to a domestic dollar price. No interest-rate data in the folder. | None. |
| F15 | Gulf hurricanes | Supply and LNG outages | not set | Dormant | L. Weaver | Not applicable in winter. | 0 | Dormant | Out of season. | 1 June 2026, start of the season. |
|   | Contract roll, 30 December: prompt changes from January to February |   |   |   |   |   | -0.148 |   | Not a factor. NG\_settlements\_2025-26.xlsx: February settled \$0.148 below January on 29 Dec. |   |
|   | Unexplained |   |   |   |   |   | -0.1323 |   | Working notes: own line. It all falls on 13-16 Jan (-\$0.13). Range -\$0.29 to -\$0.07. |   |
|   | Settlement change, 5 December to 16 January |   |   |   |   |   | -2.104 |   |   |   |
|   | Two status calls Market Risk may want to argue: F02 is dropped because it duplicates F01 and F03 under the notes; F04 and F06 fall to Watch because the test is the net contribution, not importance. |   |   |   |   |   |   |   |   |   |

**Sheet: Test of 4.75**

| Should \$4.75 stay for February and March? |   |   |   |   |
|---|---|---|---|---|
| What would have to happen, in the units the desk watches. |   |   |   |   |
|   | February | March | Average | Basis |
| Settlement 5 December | 5.046 | 4.571 | 4.8085 | The \$4.75 was close to the market that day |
| Settlement 16 January | 3.185 | 3.024 | 3.1045 | d\_Settle |
| Draft Committee paper | 4.75 | 4.75 | 4.75 |   |
| Rise needed | 1.565 | 1.726 | 1.6455 |   |
| Last settlement of the contract | 2026-01-28 | 2026-02-25 |   | Inputs |
| Trading days left after 16 January | 7 | 26 |   | Closed 19 January and 16 February |
| Sensitivity, \$ per HDD | 0.0204 | 0.0151 |   | February is the prompt contract; March from its own regression |
| Colder forecast needed, HDD beyond the 16 January morning run | 76.8883 | 114.383 |   | Weather alone, nothing else changing |
| the same if March takes on the prompt sensitivity after 28 January |   | 84.7982 |   | Lower end for March |
| Already in the 16 January morning run, HDD above normal | 16 |   |   | 15 days |
| So the 15-day forecast would have to reach, HDD above normal | 92.8883 |   |   |   |
| Coldest two weeks in the last five winters, HDD above normal | 90.7 |   |   | Two weeks ended 19 February 2021 |
| Largest rise in the forecast over any 7 trading days since 3 November, HDD | 44 |   |   | Worked below; 24 November to 3 December |
| February if that were repeated, \$/MMBtu | 4.0806 |   |   | Still well short of \$4.75 |
| One standard deviation of the contract to its last day, \$/MMBtu | 0.3568 | 0.561 |   | Daily moves since 8 December, scaled by square root of time. Gas has fatter tails than this |
| \$4.75 is this many standard deviations away | 4.3863 | 3.0764 |   |   |
| The midday run of 16 January: real, but not in the settlement |   |   |   |   |
| Revision on days both runs cover, plus the new day against normal, HDD | 15.3 |   |   |   |
| Worth, \$/MMBtu | 0.3114 | 0.2309 | 0.2711 |   |
| Indicated price if it holds and nothing else changes, \$/MMBtu | 3.4964 | 3.2549 | 3.3756 | Nothing in the folder is later than 16 January 16:41. Replace with the 20 January settlement when it prints. |
| Suggested replacement for \$4.75: average of the February and March settlements, rounded |   |   | 3.1 | The market price. I have no evidence that beats it. |
| Seven-day sums of forecast revisions |   |   |   |   |
| Last day of the seven | HDD |   |   |   |
| 2025-11-12 | 3.8 |   |   |   |
| 2025-11-13 | -3 |   |   |   |
| 2025-11-14 | -6.9 |   |   |   |
| 2025-11-17 | -8.7 |   |   |   |
| 2025-11-18 | -9.8 |   |   |   |
| 2025-11-19 | -4.9 |   |   |   |
| 2025-11-20 | -4.5 |   |   |   |
| 2025-11-21 | -4.4 |   |   |   |
| 2025-11-24 | 7.8 |   |   |   |
| 2025-11-25 | 18.9 |   |   |   |
| 2025-11-26 | 20.6 |   |   |   |
| 2025-11-28 | 20.1 |   |   |   |
| 2025-12-01 | 30.6 |   |   |   |
| 2025-12-02 | 42.4 |   |   |   |
| 2025-12-03 | 44 |   |   |   |
| 2025-12-04 | 31.3 |   |   |   |
| 2025-12-05 | 32.3 |   |   |   |
| 2025-12-08 | 11.3 |   |   |   |
| 2025-12-09 | 2.1 |   |   |   |
| 2025-12-10 | -12.5 |   |   |   |
| 2025-12-11 | -15.5 |   |   |   |
| 2025-12-12 | -26.9 |   |   |   |
| 2025-12-15 | -39.5 |   |   |   |
| 2025-12-16 | -50.6 |   |   |   |
| 2025-12-17 | -30.4 |   |   |   |
| 2025-12-18 | -28.3 |   |   |   |
| 2025-12-19 | -19.3 |   |   |   |
| 2025-12-22 | -33.6 |   |   |   |
| 2025-12-23 | -32.7 |   |   |   |
| 2025-12-24 | -13 |   |   |   |
| 2025-12-26 | -7.2 |   |   |   |
| 2025-12-29 | 2 |   |   |   |
| 2025-12-30 | 1.8 |   |   |   |
| 2025-12-31 | -9.5 |   |   |   |

… (11 more rows in the original file)

**Sheet: Checks**

| Tie-outs |   |   |   |
|---|---|---|---|
| Every line should read OK. |   |   |   |
| Check | This file | Should equal | Result |
| Attribution adds to the settlement change | -2.104 | -2.104 | OK |
| Register adds to the settlement change | -2.104 | -2.104 | OK |
| Log rulings reconcile to the settlement change | -2.104 | -2.104 | OK |
| Every daily row adds up | 51 | 51 | OK |
| Same-contract change + roll = prompt change | -2.104 | -2.104 | OK |
| Storage bridge closes | 1954.11 | 1954.11 | OK |
| 28 log entries ruled | 28 | 28 | OK |
| 15 factors with a status | 15 | 15 | OK |
| Degree-day total for week ended 9 Jan: daily file against weekly file | 192.5 | 192.5 | OK |
| H. Richards: 15-day total on 5 Dec | 435.1 | 435.1 | OK |
| H. Richards: 15-day total on 16 Jan | 481.8 | 481.8 | OK |
| D. Lewis: surplus at 9 Jan | 245 | 245 | OK |
| H. Richards's comparison, put on the same footing |   |   |   |
| 15-day window | Forecast total | Normal for those days | Above normal |
| 5-19 December, run of 5 Dec | 435.1 | 404.2 | 30.9 |
| 16-30 January, run of 16 Jan | 481.8 | 465.8 | 16 |
| The January window is higher because January is colder than December every year. Against normal, the outlook is milder than it was. |   |   |   |

… (10 more sheets in the original file: Inputs, d\_Settle, d\_Runs, d\_HDD, d\_EIA, d\_KREA, d\_LNG, d\_Lows, d\_CFTC, d\_Global)

## Memo\_to\_J\_Cunningham\_gas\_price.docx

[Open the file](output/Memo_to_J_Cunningham_gas_price.docx) · Word document, 126 KB

**Memorandum**

**To:** Jeffrey Cunningham, Vice President, Commercial; Chair, Pricing Committee

**From:** Maria Espinoza, Director, Wholesale Gas Sales

**Date:** January 20, 2026

**Subject:** Are we going back to five dollars?

**No, not on anything we can see today.** Most of the fall was warm weather, and weather does turn. But the gas we did not burn in those warm weeks is still in storage, and the country is producing more than it was. Cold weather would lift the price. To bring back \$4.75, let alone five dollars, it would take a cold spell as severe as February 2021, and it would have to be in the forecast by January 28 for February gas and February 25 for March. **I recommend we take \$4.75 out of the paper and use the market price for February and March: \$3.10 at Friday’s close.** A colder forecast arrived after that close and could make it about \$3.40, so the Committee should reset the figure to the latest close before it votes.

##### Why the price fell

The next-month price went from \$5.29 on December 5 to \$3.19 on January 16 (all prices are per MMBtu). The left-hand chart shows where the \$2.10 went.

(picture: Two charts. Left: price from \$5.29 to \$3.19 by cause: warmer forecasts \$1.49, storage reports \$0.33, contract change \$0.15, not explained \$0.13. Right: end-March storage from 1,660 to 1,950 Bcf.)

Left: \$/MMBtu. Right: billion cubic feet (Bcf), vertical scale starts at 1,400, rounded. Source: attached workbook.

- **Warmer forecasts, \$1.49** (range \$1.39 to \$1.60). We track heating demand in degree days; a normal January day has about 31. Between the two dates the forecasts lost 73 degree days, and each one moved the price by 2 cents.

- **Storage reports, \$0.33** (range \$0.22 to \$0.44). Six weekly government reports showed 39 Bcf more gas left than analysts expected. We read this as higher production reaching the price.

- **Contract change, \$0.15.** On December 30 the quoted price switched from January gas to February gas, which was already cheaper. Nothing lost value that day for this reason.

- **Not explained, \$0.13** (range \$0.07 to \$0.29). It all falls between January 13 and 16.

##### Why it does not simply come back

Five dollars was the price of a possible shortage. On December 5 the country looked set to end March with about 1,660 Bcf in storage, 130 below the average of the last five winters. It now looks set to end with about 1,950, which is 160 above. About 140 Bcf of the change is weather. Another 117 is extra production, less what the export plants are taking, and that continues whatever the weather does.

A cold February does not undo a warm December. If we added the coldest two weeks of the last five winters to today’s forecast, end-March storage would fall to about 1,780, or 1,720 if wells froze as they did in 2021. That is close to average, not back to 1,660. The risk also runs the other way: in none of those five winters were February and March colder than the ten-year normal we assume. If they come in as warm as the five-year pattern, we end at about 2,190.

##### The four explanations

[TABLE]

##### The \$4.75, and what would prove me wrong

The \$4.75 was close to the market on December 5, when February and March averaged \$4.81. They averaged \$3.10 on Friday. I would return to the Committee if we saw any of these.

| **Watch**                         | **Level**                                                                                                                                                                                                                            | **By**                                                                                   |
|-----------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------|
| **Forecast for the next 15 days** | 77 degree days colder than the forecast in Friday’s price would put February at \$4.75; 15 of those have since arrived. That means 93 above normal. The coldest two weeks of the last five winters, in February 2021, were 91 above. | January 28, when February gas stops trading. For March: 85 to 115 colder, by February 25 |
| **Freezing wells**                | Early production readings down 2 Bcf a day or more for two days, against earlier early readings. This would add to a cold rally; alone it is not enough.                                                                             | January 31                                                                               |
| **Weekly storage report**         | We expect a draw of about 125 Bcf. Over 140 means supply is tighter than I think; under 115, looser.                                                                                                                                 | Thursday, January 22, then weekly                                                        |
| **End-March storage**             | Our projection back at 1,660 Bcf or below.                                                                                                                                                                                           | February 25                                                                              |

I could also be wrong on the low side. If the cold now in the forecast disappears, February loses about 33 cents from Friday’s close.

##### How firm the numbers are

The weather figure is firm: using only data from before December 5 it still comes to \$1.39. Storage is softer. Before any change in the weather, I would quote 1,620 to 1,740 Bcf for the December view and 1,920 to 1,990 for today’s. The \$0.13 we cannot explain begins on the day the government published its January energy outlook. That may be the cause, but we have not shown it. The \$3.10 is the market’s price, not our forecast, and nothing here reflects trading after Friday, January 16.
