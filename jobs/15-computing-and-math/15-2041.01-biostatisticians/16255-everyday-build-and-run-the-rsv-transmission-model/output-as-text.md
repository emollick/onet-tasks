# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RSV\_model\_run\_2026-48.xlsx

[Open the file](output/RSV_model_run_2026-48.xlsx) · Excel workbook, 35 KB

**Sheet: Run\_Info**

| Item | Entry |
|---|---|
| Run ID | RSV\_model\_run\_2026-48 |
| Model specification version | BEM-SPEC-014 v3.0 |
| Data through (MMWR week / date) | 2026-48 / 2026-12-05 |
| Extract file name | rsv\_episodes\_extract\_20261209.csv |
| Run date | 2026-12-11 |
| Prepared by | \[to be completed by the responsible analyst\] |
| Software and package versions | Python 3.13.18; numpy 2.5.3; scipy 1.18.1; pandas 3.0.5; openpyxl 3.1.5 |
| Script file name | rsv\_model\_v3\_run.py |
| Random seed / number of draws | 20261205 / 20,000 |
| -- Extract counts -- |   |
| Rows read | 1545 |
| Distinct episodes | 1459 |
| Episodes outside case definition | 25 |
| Episodes meeting case definition | 1434 |
| Episodes in fit (weeks 2026-36 to 2026-48) | 1333 |
| -- Checks (spec section 8) -- |   |
| 8.1 Population conserved | Pass. Largest \|S+E+I+R - N\| at any week end, any age group: 6.5e-09 persons |
| 8.2 Contact matrix balance | Pass. Largest difference between NaCab and NbCba: 0.28% |
| 8.3 Optimizer starts and minimum negative log-likelihoods | Pass. 4 starts; minimum NLL 111.6674, 111.6674, 111.6674, 111.6674. Range 2.1e-12. Largest gradient 6.6e-07 |
| 8.4 Pearson residuals outside +/-2 | 2 of 39: 2026-37 1-4 y (+3.43, observed 15, fitted 6.2); 2026-47 &lt;12 mo (+2.52, observed 143, fitted 103.5) |
| 8.5 Week 2026-49 to date | 101 cases admitted in 3 of 7 days, 2026-12-06 to 2026-12-08 (some results pending); modeled median for the full week 240. Information only |
| Run notes | 1. Census after the fit window (KWD/PMN/SFL), from the extract, model case definition: 06 Dec 43/36/8; 07 Dec 53/36/18; 08 Dec 55/38/18. These are minimum counts because some results were pending. They are not used in the projection (spec 6). Projected medians for the same dates: 06 Dec 54/37/9; 07 … |

**Sheet: Summary**

| Scenario | Campus | RSV census 2026-12-05 (observed) | Peak of median census | Date of peak median | First date median at or above Level 1 | First date median at or above Level 2 | First date median at or above Level 3 | P(max census &gt;= Level 2) | P(max census &gt;= Level 3) | First date median back below Level 1 |
|---|---|---|---|---|---|---|---|---|---|---|
| BASE | KWD | 51 | 60 | 2026-12-11 | In force | 2026-12-07 | None | 0.94 | 0.53 | 2027-01-04 |
| BASE | PMN | 36 | 42 | 2026-12-10 | In force | None | None | 0.79 | 0.28 | 2027-01-04 |
| BASE | SFL | 7 | 13 | 2026-12-10 | 2026-12-07 | None | None | 0.85 | 0.27 | 2027-01-03 |
| NOBREAK | KWD | 51 | 60 | 2026-12-11 | In force | 2026-12-07 | None | 0.95 | 0.55 | 2027-01-10 |
| NOBREAK | PMN | 36 | 42 | 2026-12-10 | In force | None | None | 0.81 | 0.32 | 2027-01-10 |
| NOBREAK | SFL | 7 | 13 | 2026-12-10 | 2026-12-07 | None | None | 0.87 | 0.31 | 2027-01-06 |
| Horizon 2026-12-06 to 2027-01-16. Enter "None" where a level is not reached (or not left) in the horizon, and "In force" where the observed census on 2026-12-05 is already at or above the level. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Parameters**

| Parameter | Symbol | Estimate | SE (log scale) | Lower 95% | Upper 95% |
|---|---|---|---|---|---|
| Transmission probability per contact | beta | 0.0929 | 0.0297 | 0.0877 | 0.0985 |
| Infectious persons on 2026-09-06 | I0 | 1613.88 | 0.1499 | 1203.01 | 2165.08 |
| Admissions per infection, &lt;12 mo, unprotected | h1 | 0.0604 | 0.227 | 0.0387 | 0.0943 |
| Admissions per infection, 1-4 y | h2 | 0.0087 | 0.2019 | 0.0059 | 0.0129 |
| Admissions per infection, &gt;=5 y | h3 | 0.0003 | 0.2524 | 0.0002 | 0.0006 |
| Negative binomial size | k | 75.6736 | 0.6193 | 22.4816 | 254.719 |
| Effective reproduction number on 2026-09-06 (derived) | Reff(0) | 1.61 | n/a | 1.52 | 1.71 |

**Sheet: Fit\_Weekly**

| MMWR week | Week end | Age group | Observed admissions | Fitted mean | Pearson residual |
|---|---|---|---|---|---|
| 2026-36 | 2026-09-12 | &lt;12 mo | 5 | 6.5 | -0.57 |
| 2026-36 | 2026-09-12 | 1-4 y | 5 | 4.2 | 0.39 |
| 2026-36 | 2026-09-12 | &gt;=5 y | 0 | 0.5 | -0.73 |
| 2026-37 | 2026-09-19 | &lt;12 mo | 5 | 7.3 | -0.82 |
| 2026-37 | 2026-09-19 | 1-4 y | 15 | 6.2 | 3.43 |
| 2026-37 | 2026-09-19 | &gt;=5 y | 0 | 0.8 | -0.91 |
| 2026-38 | 2026-09-26 | &lt;12 mo | 9 | 9.7 | -0.2 |
| 2026-38 | 2026-09-26 | 1-4 y | 5 | 8.9 | -1.25 |
| 2026-38 | 2026-09-26 | &gt;=5 y | 1 | 1.2 | -0.21 |
| 2026-39 | 2026-10-03 | &lt;12 mo | 13 | 13.6 | -0.15 |
| 2026-39 | 2026-10-03 | 1-4 y | 11 | 12.9 | -0.48 |
| 2026-39 | 2026-10-03 | &gt;=5 y | 3 | 1.8 | 0.87 |
| 2026-40 | 2026-10-10 | &lt;12 mo | 21 | 19.1 | 0.38 |
| 2026-40 | 2026-10-10 | 1-4 y | 15 | 18.4 | -0.7 |
| 2026-40 | 2026-10-10 | &gt;=5 y | 3 | 2.6 | 0.22 |
| 2026-41 | 2026-10-17 | &lt;12 mo | 31 | 26.4 | 0.77 |
| 2026-41 | 2026-10-17 | 1-4 y | 22 | 25.9 | -0.67 |
| 2026-41 | 2026-10-17 | &gt;=5 y | 3 | 3.8 | -0.39 |
| 2026-42 | 2026-10-24 | &lt;12 mo | 37 | 35.7 | 0.18 |
| 2026-42 | 2026-10-24 | 1-4 y | 34 | 36.1 | -0.28 |
| 2026-42 | 2026-10-24 | &gt;=5 y | 5 | 5.3 | -0.14 |
| 2026-43 | 2026-10-31 | &lt;12 mo | 55 | 47.2 | 0.89 |
| 2026-43 | 2026-10-31 | 1-4 y | 50 | 49.1 | 0.1 |
| 2026-43 | 2026-10-31 | &gt;=5 y | 8 | 7.4 | 0.2 |
| 2026-44 | 2026-11-07 | &lt;12 mo | 59 | 61 | -0.19 |
| 2026-44 | 2026-11-07 | 1-4 y | 79 | 64.7 | 1.3 |
| 2026-44 | 2026-11-07 | &gt;=5 y | 9 | 10.1 | -0.33 |
| 2026-45 | 2026-11-14 | &lt;12 mo | 69 | 76.6 | -0.61 |
| 2026-45 | 2026-11-14 | 1-4 y | 65 | 82.1 | -1.3 |
| 2026-45 | 2026-11-14 | &gt;=5 y | 17 | 13.4 | 0.92 |
| 2026-46 | 2026-11-21 | &lt;12 mo | 71 | 92.9 | -1.52 |
| 2026-46 | 2026-11-21 | 1-4 y | 103 | 99 | 0.27 |
| 2026-46 | 2026-11-21 | &gt;=5 y | 15 | 17 | -0.44 |
| 2026-47 | 2026-11-28 | &lt;12 mo | 143 | 103.5 | 2.52 |
| 2026-47 | 2026-11-28 | 1-4 y | 110 | 108.1 | 0.12 |
| 2026-47 | 2026-11-28 | &gt;=5 y | 17 | 19.7 | -0.55 |
| 2026-48 | 2026-12-05 | &lt;12 mo | 87 | 106.1 | -1.2 |
| 2026-48 | 2026-12-05 | 1-4 y | 109 | 107.6 | 0.09 |
| 2026-48 | 2026-12-05 | &gt;=5 y | 24 | 21.1 | 0.57 |

**Sheet: Reff\_Weekly**

| MMWR week | Week start | kappa(w) | Reff | Lower 95% | Upper 95% |
|---|---|---|---|---|---|
| 2026-36 | 2026-09-06 | 1 | 1.61 | 1.52 | 1.71 |
| 2026-37 | 2026-09-13 | 1 | 1.61 | 1.52 | 1.7 |
| 2026-38 | 2026-09-20 | 1 | 1.6 | 1.52 | 1.7 |
| 2026-39 | 2026-09-27 | 1 | 1.6 | 1.51 | 1.68 |
| 2026-40 | 2026-10-04 | 1 | 1.58 | 1.5 | 1.67 |
| 2026-41 | 2026-10-11 | 1 | 1.56 | 1.49 | 1.64 |
| 2026-42 | 2026-10-18 | 1 | 1.54 | 1.47 | 1.6 |
| 2026-43 | 2026-10-25 | 1 | 1.5 | 1.44 | 1.56 |
| 2026-44 | 2026-11-01 | 1 | 1.46 | 1.41 | 1.5 |
| 2026-45 | 2026-11-08 | 1 | 1.4 | 1.34 | 1.44 |
| 2026-46 | 2026-11-15 | 1 | 1.33 | 1.24 | 1.38 |
| 2026-47 | 2026-11-22 | 0.85 | 1.06 | 0.96 | 1.12 |
| 2026-48 | 2026-11-29 | 1 | 1.17 | 1.04 | 1.26 |
| 2026-49 | 2026-12-06 | 1 | 1.09 | 0.94 | 1.2 |
| 2026-50 | 2026-12-13 | 1 | 1 | 0.86 | 1.13 |
| 2026-51 | 2026-12-20 | 0.85 | 0.79 | 0.67 | 0.91 |
| 2026-52 | 2026-12-27 | 0.85 | 0.74 | 0.63 | 0.86 |
| 2027-01 | 2027-01-03 | 1 | 0.83 | 0.71 | 0.97 |
| 2027-02 | 2027-01-10 | 1 | 0.79 | 0.68 | 0.92 |

**Sheet: Proj\_Weekly**

| Scenario | MMWR week | Week end | Stratum | P2.5 | P10 | P50 | P90 | P97.5 |
|---|---|---|---|---|---|---|---|---|
| BASE | 2026-49 | 2026-12-12 | SYSTEM | 165 | 191 | 240 | 288 | 315 |
| BASE | 2026-49 | 2026-12-12 | &lt;12 mo | 70 | 83 | 109 | 138 | 155 |
| BASE | 2026-49 | 2026-12-12 | 1-4 y | 64 | 78 | 106 | 136 | 155 |
| BASE | 2026-49 | 2026-12-12 | &gt;=5 y | 11 | 15 | 22 | 31 | 36 |
| BASE | 2026-49 | 2026-12-12 | KWD | 79 | 93 | 119 | 145 | 160 |
| BASE | 2026-49 | 2026-12-12 | PMN | 57 | 68 | 88 | 108 | 120 |
| BASE | 2026-49 | 2026-12-12 | SFL | 19 | 23 | 33 | 43 | 48 |
| BASE | 2026-50 | 2026-12-19 | SYSTEM | 147 | 177 | 237 | 296 | 328 |
| BASE | 2026-50 | 2026-12-19 | &lt;12 mo | 66 | 80 | 110 | 142 | 160 |
| BASE | 2026-50 | 2026-12-19 | 1-4 y | 55 | 70 | 102 | 137 | 157 |
| BASE | 2026-50 | 2026-12-19 | &gt;=5 y | 11 | 15 | 23 | 33 | 39 |
| BASE | 2026-50 | 2026-12-19 | KWD | 71 | 87 | 117 | 149 | 166 |
| BASE | 2026-50 | 2026-12-19 | PMN | 52 | 63 | 87 | 111 | 124 |
| BASE | 2026-50 | 2026-12-19 | SFL | 17 | 22 | 32 | 43 | 50 |
| BASE | 2026-51 | 2026-12-26 | SYSTEM | 121 | 151 | 214 | 282 | 318 |
| BASE | 2026-51 | 2026-12-26 | &lt;12 mo | 55 | 70 | 100 | 136 | 156 |
| BASE | 2026-51 | 2026-12-26 | 1-4 y | 44 | 58 | 89 | 127 | 148 |
| BASE | 2026-51 | 2026-12-26 | &gt;=5 y | 10 | 14 | 22 | 32 | 38 |
| BASE | 2026-51 | 2026-12-26 | KWD | 58 | 74 | 106 | 141 | 161 |
| BASE | 2026-51 | 2026-12-26 | PMN | 42 | 54 | 78 | 105 | 120 |
| BASE | 2026-51 | 2026-12-26 | SFL | 14 | 19 | 29 | 41 | 47 |
| BASE | 2026-52 | 2027-01-02 | SYSTEM | 88 | 114 | 173 | 240 | 277 |
| BASE | 2026-52 | 2027-01-02 | &lt;12 mo | 42 | 54 | 83 | 117 | 138 |
| BASE | 2026-52 | 2027-01-02 | 1-4 y | 31 | 42 | 70 | 105 | 126 |
| BASE | 2026-52 | 2027-01-02 | &gt;=5 y | 8 | 11 | 19 | 28 | 34 |
| BASE | 2026-52 | 2027-01-02 | KWD | 42 | 56 | 86 | 121 | 140 |
| BASE | 2026-52 | 2027-01-02 | PMN | 31 | 41 | 63 | 90 | 104 |
| BASE | 2026-52 | 2027-01-02 | SFL | 10 | 14 | 24 | 35 | 41 |
| BASE | 2027-01 | 2027-01-09 | SYSTEM | 65 | 87 | 139 | 206 | 245 |
| BASE | 2027-01 | 2027-01-09 | &lt;12 mo | 31 | 42 | 68 | 101 | 121 |
| BASE | 2027-01 | 2027-01-09 | 1-4 y | 22 | 31 | 54 | 88 | 108 |
| BASE | 2027-01 | 2027-01-09 | &gt;=5 y | 6 | 8 | 16 | 25 | 31 |
| BASE | 2027-01 | 2027-01-09 | KWD | 31 | 42 | 69 | 103 | 123 |
| BASE | 2027-01 | 2027-01-09 | PMN | 22 | 31 | 51 | 77 | 92 |
| BASE | 2027-01 | 2027-01-09 | SFL | 7 | 11 | 19 | 30 | 37 |
| BASE | 2027-02 | 2027-01-16 | SYSTEM | 50 | 69 | 118 | 184 | 225 |
| BASE | 2027-02 | 2027-01-16 | &lt;12 mo | 24 | 34 | 58 | 91 | 113 |
| BASE | 2027-02 | 2027-01-16 | 1-4 y | 16 | 24 | 45 | 76 | 96 |
| BASE | 2027-02 | 2027-01-16 | &gt;=5 y | 4 | 7 | 14 | 23 | 29 |
| BASE | 2027-02 | 2027-01-16 | KWD | 24 | 34 | 59 | 92 | 113 |
| BASE | 2027-02 | 2027-01-16 | PMN | 17 | 24 | 43 | 69 | 84 |
| BASE | 2027-02 | 2027-01-16 | SFL | 5 | 8 | 16 | 27 | 33 |
| NOBREAK | 2026-49 | 2026-12-12 | SYSTEM | 165 | 191 | 240 | 288 | 315 |
| NOBREAK | 2026-49 | 2026-12-12 | &lt;12 mo | 70 | 83 | 109 | 138 | 155 |
| NOBREAK | 2026-49 | 2026-12-12 | 1-4 y | 64 | 78 | 106 | 136 | 155 |
| NOBREAK | 2026-49 | 2026-12-12 | &gt;=5 y | 11 | 15 | 22 | 31 | 36 |
| NOBREAK | 2026-49 | 2026-12-12 | KWD | 79 | 93 | 119 | 145 | 160 |
| NOBREAK | 2026-49 | 2026-12-12 | PMN | 57 | 68 | 88 | 108 | 120 |
| NOBREAK | 2026-49 | 2026-12-12 | SFL | 19 | 23 | 33 | 43 | 48 |
| NOBREAK | 2026-50 | 2026-12-19 | SYSTEM | 147 | 177 | 237 | 296 | 328 |
| NOBREAK | 2026-50 | 2026-12-19 | &lt;12 mo | 66 | 80 | 110 | 142 | 160 |
| NOBREAK | 2026-50 | 2026-12-19 | 1-4 y | 55 | 70 | 102 | 137 | 157 |
| NOBREAK | 2026-50 | 2026-12-19 | &gt;=5 y | 11 | 15 | 23 | 33 | 39 |
| NOBREAK | 2026-50 | 2026-12-19 | KWD | 71 | 87 | 117 | 149 | 166 |
| NOBREAK | 2026-50 | 2026-12-19 | PMN | 52 | 63 | 87 | 111 | 124 |
| NOBREAK | 2026-50 | 2026-12-19 | SFL | 17 | 22 | 32 | 43 | 50 |
| NOBREAK | 2026-51 | 2026-12-26 | SYSTEM | 125 | 156 | 221 | 292 | 329 |
| NOBREAK | 2026-51 | 2026-12-26 | &lt;12 mo | 57 | 72 | 104 | 140 | 161 |
| NOBREAK | 2026-51 | 2026-12-26 | 1-4 y | 45 | 60 | 92 | 131 | 153 |

… (25 more rows in the original file)

**Sheet: Census\_Daily**

| Scenario | Date | Campus | P2.5 | P10 | P50 | P90 | P97.5 | P(&gt;=Level 1) | P(&gt;=Level 2) | P(&gt;=Level 3) |
|---|---|---|---|---|---|---|---|---|---|---|
| BASE | 2026-12-06 | KWD | 44 | 47 | 54 | 62 | 66 | 0.99 | 0.42 | 0 |
| BASE | 2026-12-06 | PMN | 28 | 31 | 37 | 44 | 47 | 0.95 | 0.05 | 0 |
| BASE | 2026-12-06 | SFL | 5 | 6 | 9 | 13 | 15 | 0.48 | 0.02 | 0 |
| BASE | 2026-12-06 | SYSTEM | 85 | 90 | 101 | 113 | 119 | n/a | n/a | n/a |
| BASE | 2026-12-07 | KWD | 42 | 47 | 57 | 67 | 73 | 0.98 | 0.56 | 0.04 |
| BASE | 2026-12-07 | PMN | 27 | 31 | 39 | 48 | 52 | 0.93 | 0.17 | 0 |
| BASE | 2026-12-07 | SFL | 5 | 7 | 11 | 16 | 18 | 0.68 | 0.11 | 0 |
| BASE | 2026-12-07 | SYSTEM | 82 | 91 | 107 | 124 | 133 | n/a | n/a | n/a |
| BASE | 2026-12-08 | KWD | 41 | 47 | 58 | 70 | 77 | 0.97 | 0.62 | 0.08 |
| BASE | 2026-12-08 | PMN | 26 | 31 | 40 | 50 | 56 | 0.93 | 0.24 | 0.02 |
| BASE | 2026-12-08 | SFL | 5 | 7 | 12 | 17 | 20 | 0.75 | 0.18 | 0.01 |
| BASE | 2026-12-08 | SYSTEM | 81 | 91 | 111 | 131 | 141 | n/a | n/a | n/a |
| BASE | 2026-12-09 | KWD | 40 | 46 | 59 | 72 | 80 | 0.97 | 0.63 | 0.11 |
| BASE | 2026-12-09 | PMN | 26 | 31 | 41 | 52 | 58 | 0.94 | 0.3 | 0.03 |
| BASE | 2026-12-09 | SFL | 6 | 8 | 12 | 18 | 21 | 0.79 | 0.23 | 0.02 |
| BASE | 2026-12-09 | SYSTEM | 81 | 91 | 113 | 135 | 147 | n/a | n/a | n/a |
| BASE | 2026-12-10 | KWD | 40 | 46 | 59 | 73 | 81 | 0.96 | 0.64 | 0.13 |
| BASE | 2026-12-10 | PMN | 26 | 31 | 42 | 53 | 59 | 0.93 | 0.33 | 0.04 |
| BASE | 2026-12-10 | SFL | 6 | 8 | 13 | 18 | 21 | 0.8 | 0.26 | 0.02 |
| BASE | 2026-12-10 | SYSTEM | 80 | 92 | 114 | 137 | 151 | n/a | n/a | n/a |
| BASE | 2026-12-11 | KWD | 39 | 46 | 60 | 74 | 82 | 0.96 | 0.65 | 0.15 |
| BASE | 2026-12-11 | PMN | 26 | 31 | 42 | 53 | 60 | 0.94 | 0.34 | 0.04 |
| BASE | 2026-12-11 | SFL | 6 | 8 | 13 | 19 | 22 | 0.81 | 0.27 | 0.03 |
| BASE | 2026-12-11 | SYSTEM | 79 | 92 | 115 | 139 | 153 | n/a | n/a | n/a |
| BASE | 2026-12-12 | KWD | 39 | 46 | 60 | 75 | 83 | 0.96 | 0.67 | 0.16 |
| BASE | 2026-12-12 | PMN | 26 | 31 | 42 | 54 | 60 | 0.93 | 0.35 | 0.04 |
| BASE | 2026-12-12 | SFL | 6 | 8 | 13 | 19 | 22 | 0.82 | 0.29 | 0.03 |
| BASE | 2026-12-12 | SYSTEM | 79 | 92 | 116 | 140 | 154 | n/a | n/a | n/a |
| BASE | 2026-12-13 | KWD | 39 | 46 | 60 | 75 | 83 | 0.95 | 0.66 | 0.17 |
| BASE | 2026-12-13 | PMN | 26 | 31 | 42 | 54 | 60 | 0.93 | 0.36 | 0.05 |
| BASE | 2026-12-13 | SFL | 6 | 8 | 13 | 19 | 22 | 0.82 | 0.29 | 0.03 |
| BASE | 2026-12-13 | SYSTEM | 78 | 91 | 116 | 141 | 154 | n/a | n/a | n/a |
| BASE | 2026-12-14 | KWD | 38 | 45 | 60 | 76 | 84 | 0.95 | 0.66 | 0.17 |
| BASE | 2026-12-14 | PMN | 26 | 31 | 42 | 54 | 61 | 0.93 | 0.37 | 0.05 |
| BASE | 2026-12-14 | SFL | 6 | 8 | 13 | 19 | 22 | 0.82 | 0.29 | 0.03 |
| BASE | 2026-12-14 | SYSTEM | 77 | 90 | 116 | 143 | 157 | n/a | n/a | n/a |
| BASE | 2026-12-15 | KWD | 37 | 45 | 60 | 76 | 85 | 0.94 | 0.65 | 0.18 |
| BASE | 2026-12-15 | PMN | 25 | 31 | 42 | 55 | 61 | 0.92 | 0.37 | 0.06 |
| BASE | 2026-12-15 | SFL | 6 | 8 | 13 | 19 | 22 | 0.81 | 0.29 | 0.04 |
| BASE | 2026-12-15 | SYSTEM | 75 | 89 | 116 | 143 | 158 | n/a | n/a | n/a |
| BASE | 2026-12-16 | KWD | 36 | 44 | 60 | 77 | 86 | 0.94 | 0.65 | 0.19 |
| BASE | 2026-12-16 | PMN | 25 | 30 | 42 | 55 | 62 | 0.92 | 0.37 | 0.06 |
| BASE | 2026-12-16 | SFL | 6 | 8 | 13 | 19 | 22 | 0.81 | 0.29 | 0.04 |
| BASE | 2026-12-16 | SYSTEM | 73 | 88 | 116 | 144 | 159 | n/a | n/a | n/a |
| BASE | 2026-12-17 | KWD | 36 | 44 | 60 | 77 | 87 | 0.93 | 0.65 | 0.2 |
| BASE | 2026-12-17 | PMN | 24 | 30 | 42 | 55 | 62 | 0.91 | 0.37 | 0.06 |
| BASE | 2026-12-17 | SFL | 6 | 8 | 13 | 19 | 22 | 0.81 | 0.29 | 0.04 |
| BASE | 2026-12-17 | SYSTEM | 73 | 87 | 116 | 145 | 161 | n/a | n/a | n/a |
| BASE | 2026-12-18 | KWD | 35 | 44 | 60 | 78 | 87 | 0.93 | 0.64 | 0.2 |
| BASE | 2026-12-18 | PMN | 24 | 30 | 42 | 55 | 63 | 0.91 | 0.37 | 0.07 |
| BASE | 2026-12-18 | SFL | 6 | 8 | 13 | 19 | 23 | 0.8 | 0.29 | 0.04 |
| BASE | 2026-12-18 | SYSTEM | 72 | 87 | 116 | 146 | 162 | n/a | n/a | n/a |
| BASE | 2026-12-19 | KWD | 35 | 44 | 60 | 78 | 87 | 0.93 | 0.64 | 0.2 |
| BASE | 2026-12-19 | PMN | 24 | 30 | 42 | 56 | 63 | 0.91 | 0.38 | 0.07 |
| BASE | 2026-12-19 | SFL | 6 | 8 | 13 | 19 | 23 | 0.8 | 0.29 | 0.04 |
| BASE | 2026-12-19 | SYSTEM | 71 | 86 | 116 | 147 | 162 | n/a | n/a | n/a |
| BASE | 2026-12-20 | KWD | 34 | 42 | 59 | 76 | 86 | 0.91 | 0.59 | 0.17 |
| BASE | 2026-12-20 | PMN | 23 | 29 | 41 | 54 | 62 | 0.89 | 0.33 | 0.06 |
| BASE | 2026-12-20 | SFL | 5 | 8 | 13 | 18 | 22 | 0.77 | 0.26 | 0.03 |

… (277 more rows in the original file)

## rsv\_model\_v3\_run.py

[Open the file](output/rsv_model_v3_run.py) · Python code, 28 KB

```
#!/usr/bin/env python3
"""
RSV Transmission and Bed Census Model v3.0 (BEM-SPEC-014): weekly production run.

Reads the weekly RSV episode extract, the season fixed-inputs workbook and the blank v3.0
layout; fits the model; projects six MMWR weeks; writes RSV_model_run_YYYY-WW.xlsx.

Weekly use (one command; nothing in the code needs editing from week to week):

  python rsv_model_v3_run.py \
      --extract rsv_episodes_extract_20261209.csv \
      --notes   extract_notes_20261209.txt \
      --inputs  RSV_model_fixed_inputs_2026-27.xlsx \
      --layout  RSV_run_workbook_v3_layout.xlsx \
      --outdir  .

Optional: --draws (default 20000; the specification minimum is 4000), --seed (default 20261205),
          --prepared-by "Name", --run-date YYYY-MM-DD (default today),
          --add-note "text" (analyst comment for this week, appended to Run notes).

The fixed-inputs workbook must hold kappa(w) and c(w) for all six projection weeks. The script
stops with a message if it does not.

Requires Python >= 3.10, numpy, scipy, pandas, openpyxl. Section numbers in comments refer to
BEM-SPEC-014 v3.0.
"""
import argparse
import copy
import datetime as dt
import platform
import re
import sys
import time
from pathlib import Path

import numpy as np
import openpyxl
import pandas as pd
import scipy
from scipy.optimize import minimize
from scipy.stats import nbinom, norm

# --------------------------------------------------------------------------- constants
SPEC = "BEM-SPEC-014 v3.0"
TIME_ZERO = pd.Timestamp("2026-09-06")                # section 2; change once per season
AGES = ["<12 mo", "1-4 y", ">=5 y"]
CAMPUSES = ["KWD", "PMN", "SFL"]
LEVELS = {"KWD": (42, 56, 72), "PMN": (30, 46, 58), "SFL": (10, 16, 22)}   # CCC-PLN-007 Table 1
CASE_WINDOW = (-7, 3)                                 # specimen date minus admission date, days
HORIZON_WEEKS = 6
SHARE_WEEKS = 4
SCENARIOS = ["BASE", "NOBREAK"]
WINTER_BREAK_LABEL = "winter"                         # matched in Calendar, column School break
PCTS = [2.5, 10, 50, 90, 97.5]
STEPS_PER_DAY = 4                                     # RK4 step 0.25 day
PAR_NAMES = ["beta", "I0", "h1", "h2", "h3", "k"]
# Starting points for the optimizer, natural scale: beta, I0, h1, h2, h3, k (section 4)
STARTS = [(0.080, 3000, 0.030, 0.0050, 0.00030, 20),
          (0.110, 1000, 0.100, 0.0150, 0.00060, 60),
          (0.065, 8000, 0.015, 0.0030, 0.00010, 10),
          (0.095, 1500, 0.060, 0.0090, 0.00030, 150)]


def stop(msg):
    sys.exit(f"STOPPED: {msg}")


def pctl(x, axis=0):
    """Percentiles across draws. The inverted-CDF definition returns a simulated integer count, so
    'median at or above a level' and 'P(at or above the level) > 0.5' always agree."""
    return np.percentile(x, PCTS, axis=axis, method="inverted_cdf")


# --------------------------------------------------------------------------- inputs
def read_inputs(path):
    """Fixed inputs. County rows are summed here so that cached formula results are not relied on."""
    wb = openpyxl.load_workbook(path, data_only=True)
    pop = [r for r in wb["Population"].iter_rows(min_row=2, max_col=4, values_only=True)
           if r[0] and "total" not in str(r[0]).lower()]
    N = np.array([sum(r[j] for r in pop) for j in (1, 2, 3)], float)
    C = np.array([[wb["Contacts"].cell(r, c).value for c in (2, 3, 4)] for r in (4, 5, 6)], float)
    age = np.array([[wb["Age_Params"].cell(r, c).value for c in (2, 3, 4)] for r in (2, 3, 4)], float)
    fx = {r[0]: r[2] for r in wb["Fixed_Params"].iter_rows(min_row=2, values_only=True) if r[0]}
    imm = {r[0]: r for r in wb["Immunization"].iter_rows(min_row=2, values_only=True)
           if r[0] and re.fullmatch(r"\d{4}-\d{2}", str(r[0]))}
    weeks = []
    for wk, start, end, brk, kappa in wb["Calendar"].iter_rows(min_row=2, max_col=5, values_only=True):
        if not wk:
            continue
        start = pd.Timestamp(start)
        if wk not in imm or imm[wk][4] is None:
            stop(f"Immunization sheet has no protected share for week {wk}.")
        if start != TIME_ZERO + pd.Timedelta(days=7 * len(weeks)) or pd.Timestamp(imm[wk][1]) != start:
            stop(f"Calendar or Immunization dates are out of sequence at week {wk}.")
        is_break = bool(brk and str(brk).strip())
        if abs(kappa - (fx["kappa_break"] if is_break else 1.0)) > 1e-9:
            stop(f"kappa for {wk} does not agree with Fixed_Params.")
        weeks.append(dict(week=wk, start=start, end=start + pd.Timedelta(days=6), brk=str(brk or ""),
                          kappa=float(kappa), c=float(imm[wk][4]) / 100.0, status=imm[wk][5]))
    if abs(age[:, 2].sum() - 1) > 1e-9:
        stop("Seeding shares q do not sum to 1.")
    return dict(N=N, C=C, s=age[:, 0], iota=age[:, 1], q=age[:, 2], sigma=1 / fx["1/sigma"],
                gamma=1 / fx["1/gamma"], delta=1 / fx["1/delta"], VE=fx["VE"],
                weeks=pd.DataFrame(weeks))


def read_extract(path, notes_path):
    """One record per episode, with the case definition applied (section 2)."""
    txt = Path(notes_path).read_text(encoding="utf-8")
    m = re.search(r"Data complete through:\s*(\d{4}-\d{2}-\d{2})", txt)
    if not m:
        stop("Extract notes do not give 'Data complete through'.")
    complete = pd.Timestamp(m.group(1))
    d = pd.read_csv(path, dtype=str, keep_default_na=False, encoding="utf-8")
    rows, episodes = len(d), d.EPISODE_ID.nunique()
    for label, val in (("Rows", rows), ("Distinct episodes", episodes)):
        mm = re.search(rf"^\s*{label}\s+([\d,]+)\s*$", txt, re.M)
        if not mm or int(mm.group(1).replace(",", "")) != val:
            stop(f"{label}: extract has {val}; the control total in the notes is missing or differs.")
    for col in ("ADMIT_DTTM", "DISCH_DTTM", "SPEC_COLL_DTTM"):
        d[col] = pd.to_datetime(d[col].where(d[col] != ""), format="%Y-%m-%d %H:%M").dt.normalize()
    d["AGE_MOS"] = d.AGE_MOS.astype(int)
    if not set(d.CAMPUS) <= set(CAMPUSES):
        stop(f"Unknown campus code in extract: {set(d.CAMPUS) - set(CAMPUSES)}")
    fixed = ["CAMPUS", "PT_CLASS", "AGE_MOS", "ADMIT_DTTM", "DISCH_DTTM"]
    if (d.groupby("EPISODE_ID")[fixed].nunique(dropna=False) > 1).any().any():
        stop("An episode has conflicting values on its specimen rows.")
    if d.ADMIT_DTTM.isna().any() or d.SPEC_COLL_DTTM.isna().any() or (d.DISCH_DTTM < d.ADMIT_DTTM).any():
        stop("Missing admission or specimen date, or a discharge before admission.")
    if max(d.ADMIT_DTTM.max(), d.DISCH_DTTM.max()) > complete or d.ADMIT_DTTM.min() < TIME_ZERO:
        stop("An admission or discharge lies outside the period the extract covers.")
    ep = d.sort_values("SPEC_COLL_DTTM", kind="stable").drop_duplicates("EPISODE_ID")[
        ["EPISODE_ID", "SPEC_COLL_DTTM"] + fixed].copy()           # earliest positive specimen
    lag = (ep.SPEC_COLL_DTTM - ep.ADMIT_DTTM).dt.days
    ep["case"] = lag.between(*CASE_WINDOW)
    ep["age"] = np.select([ep.AGE_MOS < 12, ep.AGE_MOS < 60], [0, 1], 2)
    ep["wk"] = (ep.ADMIT_DTTM - TIME_ZERO).dt.days // 7
    return ep, rows, episodes, complete


# --------------------------------------------------------------------------- transmission model (section 3)
def simulate(theta, fx, kappa, c, with_reff=True):
    """Solve equations 1-7 for a batch of natural-scale parameter sets.

    theta: (n, >=5) columns beta, I0, h1, h2, h3. kappa, c: one value per week to simulate.
    Returns weekly admissions (n, weeks, 3), Reff at each week start (n, weeks), and the state
    S, E, I, R, P, cumulative admissions at each week end (n, weeks, 6, 3).
    """
    theta = np.atleast_2d(theta)
    n, W = len(theta), len(kappa)
    beta, I0, h = theta[:, 0:1], theta[:, 1:2], theta[:, 2:5]
    N, C, iota, sg, gm, de = fx["N"], fx["C"], fx["iota"], fx["sigma"], fx["gamma"], fx["delta"]
    protect = np.ones((W, 3))
    protect[:, 0] = 1 - fx["VE"] * np.asarray(c)                   # equation 7
    y = np.zeros((6, n, 3))
    y[0] = fx["s"] * N
    y[2] = fx["q"] * I0
    y[1] = y[2] * gm / sg
    y[3] = N - y[0] - y[1] - y[2]
    y[4] = h * protect[0] * sg * y[1] / de
    adm, reff, states = np.empty((n, W, 3)), np.empty((n, W)), np.empty((n, W, 6, 3))
    step = 1.0 / STEPS_PER_DAY
    for w in range(W):
        bk, hw = beta * kappa[w], h * protect[w]
        if with_reff:
            K = bk[:, :, None] * y[0][:, :, None] * C[None] * (iota / N)[None, None] / gm
            reff[:, w] = np.abs(np.linalg.eigvals(K)).max(axis=1)

        def deriv(y):
            inf = bk * ((y[2] * iota / N) @ C.T) * y[0]
            onset, admit = sg * y[1], de * y[4]
            return np.stack([-inf, inf - onset, onset - gm * y[2], gm * y[2], hw * onset - admit, admit])

        before = y[5].copy()
        for _ in range(7 * STEPS_PER_DAY):
            k1 = deriv(y)
            k2 = deriv(y + step / 2 * k1)
            k3 = deriv(y + step / 2 * k2)
            k4 = deriv(y + step * k3)
            y = y + step / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        adm[:, w] = y[5] - before
        states[:, w] = y.transpose(1, 0, 2)
    return adm, reff, states


# --------------------------------------------------------------------------- estimation (section 4)
def fit(obs, fx, kappa, c):
    """Maximum likelihood on the log scale; observed information by central differences."""
    def nll(X):                                                    # batch: one value per row of X
        X = np.atleast_2d(X)
        th = np.exp(np.clip(X, -40, 40))
        with np.errstate(all="ignore"):
            mu = simulate(th, fx, kappa, c, with_reff=False)[0]
            k = th[:, 5][:, None, None]
            v = -nbinom.logpmf(obs[None], k, k / (k + mu)).sum(axis=(1, 2))
        return np.where(np.isfinite(v), v, 1e8)

    def value_and_grad(x, e=1e-5):
        v = nll(np.vstack([x, x + e * np.eye(6), x - e * np.eye(6)]))
        return v[0], (v[1:7] - v[7:13]) / (2 * e)

    runs = []
    for s in STARTS:
        x = np.log(s)
        box = [(v - 2, v + 2) for v in x]                          # wide box keeps early steps sane
        x = minimize(value_and_grad, x, jac=True, method="L-BFGS-B", bounds=box,
                     options=dict(maxiter=500, ftol=1e-14, gtol=1e-6)).x
        x = minimize(value_and_grad, x, jac=True, method="BFGS", options=dict(gtol=1e-5)).x
        runs.append((s, x, nll(x)[0]))
    best = min(runs, key=lambda r: r[2])[1]
    h, I = 5e-3, np.eye(6)
    pts = np.array([best + h * (a * I[i] + b * I[j]) for i in range(6) for j in range(6)
                    for a, b in ((1, 1), (1, -1), (-1, 1), (-1, -1))])
    f = nll(pts).reshape(6, 6, 4)
    H = (f[..., 0] - f[..., 1] - f[..., 2] + f[..., 3]) / (4 * h * h)
    H = (H + H.T) / 2
    if np.linalg.eigvalsh(H).min() <= 0:
        stop("The observed information matrix is not positive definite.")
    return best, np.linalg.inv(H), runs, np.abs(value_and_grad(best)[1]).max()


# --------------------------------------------------------------------------- length of stay (section 6)
def km_cdf(cases, complete):
    """F(u) = P(stay <= u), u = 0..longest observed, by Kaplan-Meier. A patient still in house
    with u days stayed has stay > u, so is at risk at u and censored after it."""
    out = {}
    for cam in CAMPUSES:
        x = cases[cases.CAMPUS == cam]
        seen = x.DISCH_DTTM.notna().to_numpy()
        u = (x.DISCH_DTTM.fillna(complete) - x.ADMIT_DTTM).dt.days.to_numpy()
        grid = np.arange(u.max() + 1)
        at_risk = np.array([(u >= g).sum() for g in grid])
        events = np.array([((u == g) & seen).sum() for g in grid])
        S = np.cumprod(1 - events / at_risk)
        S[-1] = 0.0                                                # zero beyond the longest stay
        out[cam] = 1 - S
    return out


# --------------------------------------------------------------------------- projection (sections 5 and 6)
def project(theta, fx, kappa, c, n_fit, shares, cdf, start_patients, seed):
    """Weekly admissions and daily midnight census for every draw.

    Each random quantity has its own stream derived from the seed, and the i-th admission of a
    given draw and week uses the same random numbers in every scenario. Scenario differences are
    therefore not blurred by simulation noise."""
    n, H = len(theta), 7 * HORIZON_WEEKS
    adm, reff, _ = simulate(theta, fx, kappa, c)
    mu, k = adm[:, n_fit:], theta[:, 5][:, None, None]
    stream = lambda *key: np.random.default_rng(np.random.SeedSequence(seed, spawn_key=key))
    by_age = nbinom.ppf(stream(1).random(mu.shape), k, k / (k + mu)).astype(int)      # step 2
    total = by_age.sum(axis=2)
    by_campus = np.zeros((n, HORIZON_WEEKS, 3), int)
    flow = np.zeros((n, 3, H + 2), int)                            # +1 at admission, -1 at discharge
    rows, cut = np.arange(n), np.cumsum(shares)[:-1]
    for w in range(HORIZON_WEEKS):                                 # step 3
        rng = stream(2, w)
        for i in range(total[:, w].max()):
            u = rng.random((3, n))
            r = rows[total[:, w] > i]
            u = u[:, r]
            day = 7 * w + 1 + (u[0] * 7).astype(int)
            cam = np.searchsorted(cut, u[1], side="right")
            los = np.empty(len(r), int)
            for j, name in enumerate(CAMPUSES):
                m = cam == j
                los[m] = np.searchsorted(cdf[name], u[2][m], side="right")
            by_campus[r, w, cam] += 1
            flow[r, cam, day] += 1
            flow[r, cam, np.minimum(day + los, H + 1)] -= 1
    census = np.cumsum(flow, axis=2)[:, :, 1:H + 1]
    rng = stream(3)                                                # patients in house on day 0
    days = np.arange(1, H + 1)
    for name, u0 in start_patients:
        F = cdf[name]
        p0 = F[u0] if u0 < len(F) else 1.0
        u = rng.random(n)
        if p0 >= 1:                                                # already past the longest stay
            continue
        left = np.searchsorted(F, p0 + u * (1 - p0), side="right") - u0
        census[:, CAMPUSES.index(name)] += left[:, None] > days
    return dict(by_age=by_age, total=total, by_campus=by_campus, census=census, reff=reff)


# --------------------------------------------------------------------------- workbook (section 9)
def put(ws, row, col, value, fmt=None, like=None):
    cell = ws.cell(row, col)
    cell.value = value
    if like is not None:
        for a in ("font", "fill", "border", "alignment", "number_format", "protection"):
            setattr(cell, a, copy.copy(getattr(like, a)))
    if fmt:
        cell.number_format = fmt


def fill_table(ws, rows, fmts):
    """Write all rows from row 2, carrying the layout's row-2 style, and clear anything left over."""
    style = [ws.cell(2, j + 1) for j in range(len(fmts))]
    for i, r in enumerate(rows, start=2):
        for j, v in enumerate(r):
            put(ws, i, j + 1, v, fmts[j], style[j])
    for i in range(len(rows) + 2, ws.max_row + 1):
        for j in range(1, ws.max_column + 1):
            ws.cell(i, j).value = None


def main():
    t0 = time.time()
    ap = argparse.ArgumentParser(description="RSV model v3.0 weekly run")
    for a in ("extract", "notes", "inputs", "layout"):
        ap.add_argument(f"--{a}", required=True)
    ap.add_argument("--outdir", default=".")
    ap.add_argument("--draws", type=int, default=20000)
    ap.add_argument("--seed", type=int, default=20261205)
    ap.add_argument("--run-date", default=dt.date.today().isoformat())
    ap.add_argument("--prepared-by", default="[to be completed by the responsible analyst]")
    ap.add_argument("--add-note", default="")
    a = ap.parse_args()
    if a.draws < 4000:
        stop("The specification requires at least 4,000 draws.")

    # ---- data
    fx = read_inputs(a.inputs)
    ep, n_rows, n_ep, complete = read_extract(a.extract, a.notes)
    cases = ep[ep.case]
    n_fit = ((complete - TIME_ZERO).days + 1) // 7                 # complete Sunday-Saturday weeks
    n_all = n_fit + HORIZON_WEEKS
    wk = fx["weeks"]
    if len(wk) < n_all:
        need = (TIME_ZERO + pd.Timedelta(days=7 * (n_all - 1))).date()
        stop(f"Calendar and Immunization must run to the week starting {need}; add the missing "
             "week(s) to the fixed-inputs workbook.")
    wk = wk.iloc[:n_all]
    day0, first_day, last_day = wk.end[n_fit - 1], wk.start[n_fit], wk.end[n_all - 1]
    last_wk, next_wk = wk.week[n_fit - 1], wk.week[n_fit]
    obs = np.zeros((n_fit, 3), int)
    in_fit = cases[cases.wk < n_fit]
    np.add.at(obs, (in_fit.wk.to_numpy(), in_fit.age.to_numpy()), 1)

    # ---- fit and checks
    kappa, c = wk.kappa.to_numpy(), wk.c.to_numpy()
    xhat, cov, runs, grad = fit(obs, fx, kappa[:n_fit], c[:n_fit])
    est, se = np.exp(xhat), np.sqrt(np.diag(cov))
    adm, reff_hat, state = simulate(est, fx, kappa, c)
    mu_fit = adm[0, :n_fit]
    resid = (obs - mu_fit) / np.sqrt(mu_fit + mu_fit ** 2 / est[5])
    gap_N = np.abs(state[0, :, :4].sum(axis=1) - fx["N"]).max()
    NC = fx["N"][:, None] * fx["C"]
    gap_C = np.abs(NC / NC.T - 1).max()
    nlls = np.array([r[2] for r in runs])
    if gap_N > 0.01 or np.ptp(nlls) > 0.01 or gap_C > 0.01:
        print("WARNING: a section 8 check failed; see Run_Info.", file=sys.stderr)

    # ---- projection inputs
    recent = cases[(cases.wk >= n_fit - SHARE_WEEKS) & (cases.wk < n_fit)]
    share_n = recent.CAMPUS.value_counts().reindex(CAMPUSES, fill_value=0)
    shares = (share_n / share_n.sum()).to_numpy()
    cdf = km_cdf(cases, complete)
    present = lambda df, d: df[(df.ADMIT_DTTM <= d) & ~(df.DISCH_DTTM <= d)]
    counts = lambda df: df.CAMPUS.value_counts().reindex(CAMPUSES, fill_value=0)
    house = present(cases, day0)
    start_patients = [(r.CAMPUS, (day0 - r.ADMIT_DTTM).days) for r in house.itertuples()]
    obs0 = counts(house)

    print(f"Fitted in {time.time() - t0:.0f} s; projecting {a.draws:,} draws", flush=True)
    z = np.random.default_rng(np.random.SeedSequence(a.seed, spawn_key=(0,))).standard_normal((a.draws, 6))
    draws = np.exp(xhat + z @ np.linalg.cholesky(cov).T)           # step 1
    k_nobreak = np.where(wk.brk.str.lower().str.contains(WINTER_BREAK_LABEL), 1.0, kappa)
    out = {s: project(draws, fx, kp, c, n_fit, shares, cdf, start_patients, a.seed)
           for s, kp in zip(SCENARIOS, (kappa, k_nobreak))}
    reff_nb = simulate(est, fx, k_nobreak, c)[1][0]

    # ---- workbook
    wb = openpyxl.load_workbook(a.layout)
    D = "yyyy-mm-dd"
    py = lambda t: pd.Timestamp(t).to_pydatetime()
    dates = [first_day + pd.Timedelta(days=i) for i in range(7 * HORIZON_WEEKS)]

    fill_table(wb["Fit_Weekly"], [
        (wk.week[w], py(wk.end[w]), AGES[g], int(obs[w, g]), round(mu_fit[w, g], 1), round(resid[w, g], 2))
        for w in range(n_fit) for g in range(3)], (None, D, None, "0", "0.0", "0.00"))

    lo, hi = np.percentile(out["BASE"]["reff"], [2.5, 97.5], axis=0)
    fill_table(wb["Reff_Weekly"], [
        (wk.week[w], py(wk.start[w]), kappa[w], round(reff_hat[0, w], 2), round(lo[w], 2), round(hi[w], 2))
        for w in range(n_all)], (None, D, "0.00", "0.00", "0.00", "0.00"))

    z95 = norm.ppf(0.975)
    ws = wb["Parameters"]
    for i, f in enumerate(("0.0000", "#,##0", "0.0000", "0.00000", "0.000000", "0.0")):
        for j, (v, ff) in enumerate(((est[i], f), (se[i], "0.000"), (est[i] * np.exp(-z95 * se[i]), f),
                                     (est[i] * np.exp(z95 * se[i]), f))):
            put(ws, i + 2, j + 3, float(v), ff)
    for j, v in enumerate((round(reff_hat[0, 0], 2), "n/a", round(lo[0], 2), round(hi[0], 2))):
        put(ws, 8, j + 3, v, None if v == "n/a" else "0.00")
    ws.cell(8, 4).alignment = openpyxl.styles.Alignment(horizontal="right")

    rows = []
    for s in SCENARIOS:
        o = out[s]
        for w in range(HORIZON_WEEKS):
            strata = [("SYSTEM", o["total"][:, w])] + [(AGES[g], o["by_age"][:, w, g]) for g in range(3)] \
                + [(CAMPUSES[j], o["by_campus"][:, w, j]) for j in range(3)]
            rows += [(s, wk.week[n_fit + w], py(wk.end[n_fit + w]), nm, *map(int, pctl(x))) for nm, x in strata]
    fill_table(wb["Proj_Weekly"], rows, (None, None, D, None) + ("0",) * 5)

    rows, summ, med = [], [], {}
    for s in SCENARIOS:
        cen = out[s]["census"]
        q = {cam: pctl(cen[:, j]) for j, cam in enumerate(CAMPUSES)}
        q["SYSTEM"] = pctl(cen.sum(axis=1))
        med[s] = {cam: q[cam][2] for cam in q}
        for i, d in enumerate(dates):
            for j, cam in enumerate(CAMPUSES + ["SYSTEM"]):
                p = ["n/a"] * 3 if cam == "SYSTEM" else \
                    [round(float((cen[:, j, i] >= L).mean()), 2) for L in LEVELS[cam]]
                rows.append((s, py(d), cam, *map(int, q[cam][:, i]), *p))
        for j, cam in enumerate(CAMPUSES):
            m, peak = med[s][cam], cen[:, j].max(axis=1)
            first = []
            for L in LEVELS[cam]:
                hit = np.flatnonzero(m >= L)
                first.append("In force" if obs0[cam] >= L else py(dates[hit[0]]) if len(hit) else "None")
            on = 0 if first[0] == "In force" else (dates.index(pd.Timestamp(first[0])) if first[0] != "None" else None)
            off = [] if on is None else on + np.flatnonzero(m[on:] < LEVELS[cam][0])
            summ.append((s, cam, int(obs0[cam]), int(m.max()), py(dates[int(m.argmax())]), *first,
                         *(round(float((peak >= L).mean()), 2) for L in LEVELS[cam][1:]),
                         py(dates[off[0]]) if len(off) else "None"))
    fill_table(wb["Census_Daily"], rows, (None, D, None) + ("0",) * 5 + ("0.00",) * 3)
    for i in range(2, len(rows) + 2):                              # keep n/a visually right-aligned
        for j in (9, 10, 11):
            wb["Census_Daily"].cell(i, j).alignment = openpyxl.styles.Alignment(horizontal="right")

    ws = wb["Summary"]
    ws["C1"] = f"RSV census {day0:%Y-%m-%d} (observed)"
    foot = ws["A10"].value
    foot = re.sub(r"Horizon \S+ to [\d-]+", f"Horizon {first_day:%Y-%m-%d} to {last_day:%Y-%m-%d}", foot)
    ws["A10"] = re.sub(r"observed census on [\d-]+", f"observed census on {day0:%Y-%m-%d}", foot)
    for i, r in enumerate(summ, start=2):
        for j, v in enumerate(r):
            put(ws, i, j + 1, v, D if isinstance(v, dt.datetime) else "0.00" if j in (8, 9) else None)
            if j >= 2:
                ws.cell(i, j + 1).alignment = openpyxl.styles.Alignment(horizontal="right")

    # ---- Run_Info
    flag = np.argwhere(np.abs(resid) > 2)
    n_next = int((cases.wk == n_fit).sum())
    med_next = int(pctl(out["BASE"]["total"][:, 0])[2])
    later = [day0 + pd.Timedelta(days=i) for i in range(1, (complete - day0).days + 1)]
    listed = lambda cnt: "/".join(str(int(cnt[x])) for x in CAMPUSES)
    other = ep[~ep.case]
    n_days = f"{(complete - first_day).days + 1} of 7 days, {first_day:%Y-%m-%d} to {complete:%Y-%m-%d}"
    br = [w for w in range(n_fit, n_all) if k_nobreak[w] != kappa[w]]
    corr = cov[0, 2] / (se[0] * se[2])
    notes = []
    if later:
        notes.append(
            "Census after the fit window (KWD/PMN/SFL), from the extract, model case definition: "
            + "; ".join(f"{d:%d %b} {listed(counts(present(cases, d)))}" for d in later)
            + ". These are minimum counts because some results were pending. They are not used in the projection "
              "(spec 6). Projected medians for the same dates: "
            + "; ".join(f"{d:%d %b} " + "/".join(str(int(med['BASE'][x][i])) for x in CAMPUSES)
                        for i, d in enumerate(later[:len(dates)])) + ".")
    notes.append("Patients outside the case definition (mostly hospital-onset) are not in any census in this workbook. They "
                 "would add " + "; ".join(f"{listed(counts(present(other, d)))} on {d:%d %b}" for d in sorted({day0, complete}))
                 + " (KWD/PMN/SFL). Allow for them when comparing with the actual bedside census.")
    flat = []
    for x in CAMPUSES:
        near = np.flatnonzero(med["BASE"][x] >= med["BASE"][x].max() - 1)
        flat.append(f"{x} {dates[near[0]]:%d %b} to {dates[near[-1]]:%d %b}")
    notes.append("The peak is a plateau, so read the peak date loosely. BASE P50 is within 1 patient of its peak: "
                 + "; ".join(flat) + ".")
    notes.append("Campus shares from the last four fit weeks: " + ", ".join(
        f"{x} {v:.3f} ({int(m)})" for x, v, m in zip(CAMPUSES, shares, share_n)) + ". Mean stay (KM), days: "
        + ", ".join(f"{x} {(1 - cdf[x]).sum():.2f}" for x in CAMPUSES) + ".")
    if br:
        notes.append("Reff_Weekly is BASE. NOBREAK Reff: " + ", ".join(
            f"{wk.week[w]} {reff_nb[w]:.2f}" for w in range(br[0], n_all)) + ".")
    notes.append("Intervals cover parameter, weekly count, day, campus and stay variation. They do not cover error in the "
                 "fixed inputs, campus shares, stay distribution or equal-day assumption, so true uncertainty is wider.")
    notes.append(f"beta and the h values are strongly correlated (beta-h1 {corr:.2f}). Projections use the joint "
                 "distribution; do not interpret h as a hospitalization risk.")
    notes.append(f"Protected share c(w) is the Program's planning figure from {wk.week[wk.status == 'PROJ'].min()}."
                 if (wk.status == "PROJ").any() else "Protected share c(w) is actual for all weeks.")
    notes.append("Percentiles are inverted-CDF (whole counts). Summary dates use the P50 in Census_Daily. Reff(0) has no "
                 "SE because its interval comes from the draws.")
    if a.add_note:
        notes.append(a.add_note)

    entries = {
        2: f"RSV_model_run_{last_wk}", 3: SPEC, 4: f"{last_wk} / {day0:%Y-%m-%d}",
        5: Path(a.extract).name, 6: a.run_date, 7: a.prepared_by,
        8: f"Python {platform.python_version()}; numpy {np.__version__}; scipy {scipy.__version__}; "
           f"pandas {pd.__version__}; openpyxl {openpyxl.__version__}",
        9: Path(__file__).name, 10: f"{a.seed} / {a.draws:,}",
        12: n_rows, 13: n_ep, 14: int((~ep.case).sum()), 15: len(cases), 16: int(obs.sum()),
        18: f"{'Pass' if gap_N <= 0.01 else 'FAIL'}. Largest |S+E+I+R - N| at any week end, any age group: {gap_N:.1e} persons",
        19: f"{'Pass' if gap_C <= 0.01 else 'FAIL'}. Largest difference between NaCab and NbCba: {100 * gap_C:.2f}%",
        20: f"{'Pass' if np.ptp(nlls) <= 0.01 else 'FAIL'}. {len(runs)} starts; minimum NLL "
            + ", ".join(f"{v:.4f}" for v in nlls) + f". Range {np.ptp(nlls):.1e}. Largest gradient {grad:.1e}",
        21: f"{len(flag)} of {resid.size}" + (": " + "; ".join(
            f"{wk.week[w]} {AGES[g]} ({resid[w, g]:+.2f}, observed {obs[w, g]}, fitted {mu_fit[w, g]:.1f})"
            for w, g in flag) if len(flag) else ""),
        22: (f"{n_next} cases admitted in {n_days} (some results pending); modeled median for the full week "
             f"{med_next}. Information only") if n_next or later else
            f"No days after the fit window in this extract; modeled median for the full week {med_next}",
        23: "\n".join(f"{i}. {t}" for i, t in enumerate(notes, 1)),
    }
    ws = wb["Run_Info"]
    ws["A16"] = f"Episodes in fit (weeks {wk.week[0]} to {last_wk})"
    ws["A22"] = f"8.5 Week {next_wk} to date"
    for r, v in entries.items():
        ws.cell(r, 2).value = v
        ws.cell(r, 2).alignment = openpyxl.styles.Alignment(wrap_text=True, vertical="top", horizontal="left")
        ws.cell(r, 1).alignment = openpyxl.styles.Alignment(wrap_text=True, vertical="top")
        lines = sum(1 + (len(p) - 1) // 82 for p in str(v).split("\n"))
        if lines > 1:
            ws.row_dimensions[r].height = min(409, 15 * lines + 3)
    for s in wb:                                                   # printing only
        s.page_setup.orientation = "landscape"
        s.sheet_properties.pageSetUpPr = openpyxl.worksheet.properties.PageSetupProperties(fitToPage=True)
        s.page_setup.fitToWidth, s.page_setup.fitToHeight = 1, 0
        s.print_title_rows = "1:1"
    wb.active = 0
    dest = Path(a.outdir) / f"RSV_model_run_{last_wk}.xlsx"
    wb.save(dest)

    # ---- console log
    print(f"Wrote {dest} in {time.time() - t0:.0f} s")
    print(f"Rows {n_rows}, episodes {n_ep}, cases {len(cases)}, in fit {int(obs.sum())}")
    print("Estimates:", ", ".join(f"{n}={v:.5g} (SE log {e:.3f})" for n, v, e in zip(PAR_NAMES, est, se)))
    for r in summ:
        print("  ", *(x.date() if isinstance(x, dt.datetime) else x for x in r))


if __name__ == "__main__":
    main()
```
