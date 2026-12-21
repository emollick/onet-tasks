# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## IT-27\_FY27\_accounting.xlsx

[Open the file](output/IT-27_FY27_accounting.xlsx) · Excel workbook, 191 KB

**Sheet: Start here**

| IT-27 accounting workbook, FY25 to FY27 |   |   |   |   |
|---|---|---|---|---|
| Backs up the policy (version 2.0) and the memo to Evelyn Matthews. Position as of April 21, 2026. |   |   |   |   |
| Headline | FY25 | FY26 | FY27 | What it is |
| What we reported (epsilon) | 3.2991 | 2.3929 |   | Ledger summary, April 21 |
| To date, counted as the resolution says | 3.4739 | 3.6328 |   | Excludes the exact NTD totals, which cannot be scored |
| share of the allowance used | 0.7648 | 0.8329 |   |   |
| Year end if nothing changes |   | 4.1192 |   | Passes 4, so the Section 5 notice is owed |
| file that takes it past 4 |   | 2026-06-22 |   | Release date |
| Year end, plan, standing products only | 3.4739 | 3.8317 | 3.7574 | FY26: DSB back to one count per station from April 20. FY27: everything assigned on July 1 |
| Year end, plan, with the approved requests | 3.6835 | 3.9674 |   | FY25 adds DR-140. FY26 adds DR-134 and DR-137 |
| left over (share of the allowance) | 0.1449 | 0.0154 | 0.112 | FY27: the reserve for requests |
| Checks | all OK |   |   |   |
| How to use it |   |   |   |   |
| 1. Yellow cells with blue type are inputs. Everything else is a formula. |   |   |   |   |
| 2. New release: add a row at the bottom of Ledger, columns A to S. Positions, run-out and FY27 tracking update. Use the release names shown on FY26 run-out so the planned row drops out. |   |   |   |   |
| 3. DSB rows are costed per day. Every other row is one unit per file, so log one row per match day, month or quarter. DSB rows must not mix two settings: split the week of June 29. |   |   |   |   |
| 4. New request: try it on Calculator first. |   |   |   |   |
| 5. To see the cost of a late DSB change, move the date on Inputs or read the small table under FY26 run-out. |   |   |   |   |
| Sheets |   |   |   |   |
| Inputs | Limit, dates, sensitivities |   |   |   |
| Ledger | All 152 rows, re-costed line by line |   |   |   |
| Position | FY25 and FY26 totals, the January figure, why they moved |   |   |   |
| FY26 run-out | Every release left in FY26, in date order |   |   |   |
| DSB settings | Which daily limits meet the goal most cheaply |   |   |   |
| FY27 plan | Goals as asked, the schedule, the options, tracking |   |   |   |
| Requests | The six open requests |   |   |   |
| Rider examples | Once-a-year rider, commuter, heaviest rider |   |   |   |
| Calculator | Cost something new |   |   |   |
| Pipeline settings | What to load on April 27 and July 1 |   |   |   |
| Tighter conversion / Checks | Cross-checks and two technical points |   |   |   |
| Assumptions |   |   |   |   |
| • A release covering two service years is charged in full to both (RTM-2025). DSB weeks are split by day. |   |   |   |   |
| • Laplace releases are costed as rho = epsilon squared / 2 (Bun and Steinke 2016, Prop. 1.4). |   |   |   |   |
| • Hourly trials T1 and T2 never left the Secure Analysis Environment, so they are not releases and cost nothing. Deleting them is not what makes them free. |   |   |   |   |
| • The FY25 grid of boardings kept is taken as given. It has not been re-run. |   |   |   |   |
| • INTERNAL WORKBOOK. It holds exact FY25 figures (DSB settings and one cell on FY27 plan). Giving it to anyone outside the Authority would itself be a release. |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |
|---|---|---|
| Yellow cells are the only ones to type in. Everything else in the workbook follows from these, the Ledger and the Plan. |   |   |
| Item | Value | Where it comes from / what it does |
| Epsilon limit | 4 | Resolution R-2024-031, Section 1. Only the Board may change it. |
| Delta limit | 0 | Resolution R-2024-031, Section 1. |
| ln(1/delta) | 16.1181 | Used in the conversion below. |
| The whole allowance, in rho | 0.2215 | Largest rho whose epsilon is 4 under epsilon = rho + 2 x sqrt(rho x ln(1/delta)) (Bun and Steinke 2016, Prop. 1.3; IT-27 v1.2, 5.3). Rho adds up across releases. Epsilon does not. "Share of allowance" everywhere means rho / this cell. |
| 95% multiplier | 1.96 | FY27 goals, "How the accuracy figures are read". |
| FY25 first day | 2024-07-01 | Service year: July 1 to June 30, by date of travel (Resolution, Section 3). |
| FY25 last day | 2025-06-30 |   |
| FY26 first day | 2025-07-01 |   |
| FY26 last day | 2026-06-30 |   |
| FY27 first day | 2026-07-01 |   |
| FY27 last day | 2027-06-30 |   |
| DSB began counting every tap | 2025-09-15 | Changelog 3.6.0. Up to 4 taps a day can now land on one station, so one rider can move one figure by 4: L2 = 4. The config and ledger still say 2. |
| DSB goes back to one count per station | 2026-04-20 | First service day under the fix, in the April 27 file. Move this to see the cost of a delay (2026-04-27 = one week late). |
| DSB L2 per day, one count per station, 4 stations | 2 | Four figures can each move by 1. |
| DSB L2 per day, every tap, 4 taps | 4 | One figure can move by 4. |
| DSB sigma, FY26 | 120 | Pipeline config 3.9.2. |
| Date of this position | 2026-04-21 | Ledger export date. Also the date the 30 days in Section 5 is counted from. |
| Board notice due | 2026-05-21 | Resolution, Section 5: in writing within 30 days of learning. |

**Sheet: Ledger**

| Release ledger, re-costed |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to S are the April 21 export, same row numbers, unchanged. Columns T to AC are new. Add new releases in the next empty row (formulas are ready to row 400). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| release\_id | product | service\_from | service\_to | released\_on | status | mechanism | noise\_scale | l1\_sensitivity | l2\_sensitivity | unit | contribution\_limit | cells | row\_epsilon | row\_delta | charged\_year |
| DSB-2024-W27 | DSB | 2024-07-01 | 2024-07-07 | 2024-07-08 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| DSB-2024-W28 | DSB | 2024-07-08 | 2024-07-14 | 2024-07-15 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| DSB-2024-W29 | DSB | 2024-07-15 | 2024-07-21 | 2024-07-22 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| DSB-2024-W30 | DSB | 2024-07-22 | 2024-07-28 | 2024-07-29 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| DSB-2024-W31 | DSB | 2024-07-29 | 2024-08-04 | 2024-08-05 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| DSB-2024-W32 | DSB | 2024-08-05 | 2024-08-11 | 2024-08-12 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| OD-2024-07 | OD | 2024-07-01 | 2024-07-31 | 2024-08-13 | Published | Discrete Gaussian | 45 |   | 3 | card-month | 1 per card per station pair, up to 9 pairs | 3906 | 0.4315 | 0 | FY25 |
| DSB-2024-W33 | DSB | 2024-08-12 | 2024-08-18 | 2024-08-19 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| DSB-2024-W34 | DSB | 2024-08-19 | 2024-08-25 | 2024-08-26 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| NTD-2024-07 | NTD MR-20 rail | 2024-07-01 | 2024-07-31 | 2024-08-26 | Published | None (exact) |   |   |   | n/a | none | 3 | 0 | 0 | FY25 |
| DSB-2024-W35 | DSB | 2024-08-26 | 2024-09-01 | 2024-09-03 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| DSB-2024-W36 | DSB | 2024-09-02 | 2024-09-08 | 2024-09-09 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| DSB-2024-W37 | DSB | 2024-09-09 | 2024-09-15 | 2024-09-16 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| OD-2024-08 | OD | 2024-08-01 | 2024-08-31 | 2024-09-18 | Published | Discrete Gaussian | 45 |   | 3 | card-month | 1 per card per station pair, up to 9 pairs | 3906 | 0.4315 | 0 | FY25 |
| DSB-2024-W38 | DSB | 2024-09-16 | 2024-09-22 | 2024-09-23 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| NTD-2024-08 | NTD MR-20 rail | 2024-08-01 | 2024-08-31 | 2024-09-27 | Published | None (exact) |   |   |   | n/a | none | 3 | 0 | 0 | FY25 |
| DSB-2024-W39 | DSB | 2024-09-23 | 2024-09-29 | 2024-09-30 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| DSB-2024-W40 | DSB | 2024-09-30 | 2024-10-06 | 2024-10-07 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| DSB-2024-W41 | DSB | 2024-10-07 | 2024-10-13 | 2024-10-14 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| EQ-FY25-Q1 | EQ | 2024-07-01 | 2024-09-30 | 2024-10-17 | Published | Discrete Gaussian | 1160 |   | 90 | card-quarter | 90 boardings per card-quarter | 738 | 0.5022 | 0 | FY25 |
| OD-2024-09 | OD | 2024-09-01 | 2024-09-30 | 2024-10-17 | Published | Discrete Gaussian | 45 |   | 3 | card-month | 1 per card per station pair, up to 9 pairs | 3906 | 0.4315 | 0 | FY25 |
| DSB-2024-W42 | DSB | 2024-10-14 | 2024-10-20 | 2024-10-21 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| NTD-2024-09 | NTD MR-20 rail | 2024-09-01 | 2024-09-30 | 2024-10-25 | Published | None (exact) |   |   |   | n/a | none | 3 | 0 | 0 | FY25 |
| DSB-2024-W43 | DSB | 2024-10-21 | 2024-10-27 | 2024-10-28 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| DSB-2024-W44 | DSB | 2024-10-28 | 2024-11-03 | 2024-11-04 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| DSB-2024-W45 | DSB | 2024-11-04 | 2024-11-10 | 2024-11-12 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| DSB-2024-W46 | DSB | 2024-11-11 | 2024-11-17 | 2024-11-18 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| OD-2024-10 | OD | 2024-10-01 | 2024-10-31 | 2024-11-18 | Published | Discrete Gaussian | 45 |   | 3 | card-month | 1 per card per station pair, up to 9 pairs | 3906 | 0.4315 | 0 | FY25 |
| DSB-2024-W47 | DSB | 2024-11-18 | 2024-11-24 | 2024-11-25 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| DSB-2024-W48 | DSB | 2024-11-25 | 2024-12-01 | 2024-12-02 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| NTD-2024-10 | NTD MR-20 rail | 2024-10-01 | 2024-10-31 | 2024-12-02 | Published | None (exact) |   |   |   | n/a | none | 3 | 0 | 0 | FY25 |
| DSB-2024-W49 | DSB | 2024-12-02 | 2024-12-08 | 2024-12-09 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| DSB-2024-W50 | DSB | 2024-12-09 | 2024-12-15 | 2024-12-16 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| OD-2024-11 | OD | 2024-11-01 | 2024-11-30 | 2024-12-16 | Published | Discrete Gaussian | 45 |   | 3 | card-month | 1 per card per station pair, up to 9 pairs | 3906 | 0.4315 | 0 | FY25 |
| DSB-2024-W51 | DSB | 2024-12-16 | 2024-12-22 | 2024-12-24 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| NTD-2024-11 | NTD MR-20 rail | 2024-11-01 | 2024-11-30 | 2024-12-26 | Published | None (exact) |   |   |   | n/a | none | 3 | 0 | 0 | FY25 |
| DSB-2024-W52 | DSB | 2024-12-23 | 2024-12-29 | 2024-12-30 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| DSB-2025-W01 | DSB | 2024-12-30 | 2025-01-05 | 2025-01-06 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| DSB-2025-W02 | DSB | 2025-01-06 | 2025-01-12 | 2025-01-13 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| OD-2024-12 | OD | 2024-12-01 | 2024-12-31 | 2025-01-14 | Published | Discrete Gaussian | 45 |   | 3 | card-month | 1 per card per station pair, up to 9 pairs | 3906 | 0.4315 | 0 | FY25 |
| EQ-FY25-Q2 | EQ | 2024-10-01 | 2024-12-31 | 2025-01-16 | Published | Discrete Gaussian | 1160 |   | 90 | card-quarter | 90 boardings per card-quarter | 738 | 0.5022 | 0 | FY25 |
| DSB-2025-W03 | DSB | 2025-01-13 | 2025-01-19 | 2025-01-21 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| NTD-2024-12 | NTD MR-20 rail | 2024-12-01 | 2024-12-31 | 2025-01-24 | Published | None (exact) |   |   |   | n/a | none | 3 | 0 | 0 | FY25 |
| DSB-2025-W04 | DSB | 2025-01-20 | 2025-01-26 | 2025-01-27 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| DSB-2025-W05 | DSB | 2025-01-27 | 2025-02-02 | 2025-02-03 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| DSB-2025-W06 | DSB | 2025-02-03 | 2025-02-09 | 2025-02-10 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| OD-2025-01 | OD | 2025-01-01 | 2025-01-31 | 2025-02-13 | Published | Discrete Gaussian | 45 |   | 3 | card-month | 1 per card per station pair, up to 9 pairs | 3906 | 0.4315 | 0 | FY25 |
| DSB-2025-W07 | DSB | 2025-02-10 | 2025-02-16 | 2025-02-18 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| DSB-2025-W08 | DSB | 2025-02-17 | 2025-02-23 | 2025-02-24 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| NTD-2025-01 | NTD MR-20 rail | 2025-01-01 | 2025-01-31 | 2025-02-27 | Published | None (exact) |   |   |   | n/a | none | 3 | 0 | 0 | FY25 |
| DSB-2025-W09 | DSB | 2025-02-24 | 2025-03-02 | 2025-03-03 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| DSB-2025-W10 | DSB | 2025-03-03 | 2025-03-09 | 2025-03-10 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| DSB-2025-W11 | DSB | 2025-03-10 | 2025-03-16 | 2025-03-17 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| OD-2025-02 | OD | 2025-02-01 | 2025-02-28 | 2025-03-18 | Published | Discrete Gaussian | 45 |   | 3 | card-month | 1 per card per station pair, up to 9 pairs | 3906 | 0.4315 | 0 | FY25 |
| DSB-2025-W12 | DSB | 2025-03-17 | 2025-03-23 | 2025-03-24 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| NTD-2025-02 | NTD MR-20 rail | 2025-02-01 | 2025-02-28 | 2025-03-25 | Published | None (exact) |   |   |   | n/a | none | 3 | 0 | 0 | FY25 |
| DSB-2025-W13 | DSB | 2025-03-24 | 2025-03-30 | 2025-03-31 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |

… (339 more rows and more columns in the original file)

**Sheet: Position**

| Where each year stands |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Left: what the ledger summary says. Right: the same releases counted the way the resolution says (by year of travel, every release added up, right sensitivity). |   |   |   |   |   |   |   |   |   |
| Product | Ledger epsilon, FY25 | Ledger epsilon, FY26 | Rho FY25 | Rho FY26 | Rho FY27 to date | Share of FY25 allowance | Share of FY26 allowance | Share of FY27 allowance | Units FY26 to date |
| DSB | 0.1079 | 0.1079 | 0.0507 | 0.135 | 0 | 0.2289 | 0.6096 | 0 | 300 |
| OD | 0.4315 | 0.4315 | 0.0267 | 0.02 | 0 | 0.1204 | 0.0903 | 0 | 9 |
| EQ | 0.5022 | 0.5022 | 0.012 | 0.009 | 0 | 0.0544 | 0.0408 | 0 | 3 |
| LA28-BASE | 2.1575 | 0 | 0.0556 | 0 | 0 | 0.2509 | 0 | 0 | 0 |
| FCP-01 | 0.1 | 0 | 0.005 | 0 | 0 | 0.0226 | 0 | 0 | 0 |
| ANN-FY25 | 0 | 0.12 | 0.0072 | 0 | 0 | 0.0325 | 0 | 0 | 0 |
| RTM-2025 | 0 | 1.0113 | 0.0122 | 0.0122 | 0 | 0.0551 | 0.0551 | 0 | 1 |
| STAD-01 | 0 | 0.06 | 0 | 0.0018 | 0 | 0 | 0.0081 | 0 | 1 |
| NITE-01 | 0 | 0.08 | 0 | 0.0032 | 0 | 0 | 0.0145 | 0 | 1 |
| K14-01 | 0 | 0.08 | 0 | 0.0032 | 0 | 0 | 0.0145 | 0 | 1 |
| Anything else logged later |   |   | 0 | 0 | 0 | 0 | 0 | 0 |   |
| Total | 3.2991 | 2.3929 | 0.1694 | 0.1844 | 0 | 0.7648 | 0.8329 | 0 |   |
| Epsilon |   |   | 3.4739 | 3.6328 | 0 |   |   |   |   |
| Left of the allowance (rho) |   |   | 0.0521 | 0.037 | 0.2215 | 0.2352 | 0.1671 | 1 |   |
| NTD monthly rail totals are exact, so no epsilon can be given for them. They are outside every total in this workbook. FY27 DSB adds up by day here; the day limit caps it at the planned figure. |   |   |   |   |   |   |   |   |   |
| The January 22 figure |   |   |   |   |   |   |   |   |   |
|   | Reported | Corrected |   |   |   |   |   |   |   |
| Rho, FY26 travel, released by Jan 22, 2026 |   | 0.1088 |   |   |   |   |   |   |   |
| Epsilon, FY26 | 1.3016 | 2.7573 |   |   |   |   |   |   |   |
| Epsilon, FY25 (reported as closed) | 3.2991 | 3.4739 |   |   |   |   |   |   |   |
| Why the FY26 figure moves from the ledger number |   |   |   |   |   |   |   |   |   |
| Step | Rho | Epsilon |   |   |   |   |   |   |   |
| One day + one month + one quarter + studies, as charged (in rho) | 0.033 | 1.4912 |   |   |   |   |   |   |   |
| Take out the FY25 annual count (FY25 travel) | 0.0258 | 1.3149 |   |   |   |   |   |   |   |
| Add up every day, month and quarter of FY26 travel, at the recorded L2 | 0.0901 | 2.5007 |   |   |   |   |   |   |   |
| Count the withdrawn November file too | 0.0911 | 2.5147 |   |   |   |   |   |   |   |
| Use L2 = 4 for days from September 15 | 0.1844 | 3.6328 |   |   |   |   |   |   |   |
| The ledger's 2.39 adds epsilons directly at a different delta. Line one restates the same method in rho, so it reads 1.49. The other lines show what each correction adds. |   |   |   |   |   |   |   |   |   |

**Sheet: FY26 run-out**

| FY26 from here to the last release |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| "As scheduled" is today's settings. "Recommended" switches DSB back to one count per station and adds the approved requests. Once a release is in the Ledger its row here drops out of the recommended total. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Release | Product | Travel from | Travel to | Release date | Units | Sigma | L2 today | Include? (1/0) | As scheduled: rho | Running rho | Epsilon | Recommended: rho | Running rho | Epsilon | In ledger? |
| To date |   |   |   | 2026-04-21 |   |   |   |   |   | 0.1844 | 3.6328 |   | 0.1844 | 3.6328 |   |
| DSB-2026-W17 | DSB | 2026-04-20 | 2026-04-26 | 2026-04-27 | 7 | 120 | 4 |   | 0.0039 | 0.1883 | 3.6728 | 0.001 | 0.1854 | 3.6428 | no |
| DSB-2026-W18 | DSB | 2026-04-27 | 2026-05-03 | 2026-05-04 | 7 | 120 | 4 |   | 0.0039 | 0.1922 | 3.7125 | 0.001 | 0.1864 | 3.6528 | no |
| DSB-2026-W19 | DSB | 2026-05-04 | 2026-05-10 | 2026-05-11 | 7 | 120 | 4 |   | 0.0039 | 0.1961 | 3.7518 | 0.001 | 0.1874 | 3.6628 | no |
| OD-2026-04 | OD | 2026-04-01 | 2026-04-30 | 2026-05-12 | 1 | 45 | 3 |   | 0.0022 | 0.1983 | 3.7741 | 0.0022 | 0.1896 | 3.6856 | no |
| DSB-2026-W20 | DSB | 2026-05-11 | 2026-05-17 | 2026-05-18 | 7 | 120 | 4 |   | 0.0039 | 0.2022 | 3.8129 | 0.001 | 0.1905 | 3.6955 | no |
| DSB-2026-W21 | DSB | 2026-05-18 | 2026-05-24 | 2026-05-26 | 7 | 120 | 4 |   | 0.0039 | 0.2061 | 3.8514 | 0.001 | 0.1915 | 3.7054 | no |
| DR-134 | DR-134 | 2025-10-01 | 2025-10-31 | 2026-06-01 | 1 | 60 | 2.8284 | 1 | 0 | 0.2061 | 3.8514 | 0.0011 | 0.1926 | 3.7167 | no |
| DSB-2026-W22 | DSB | 2026-05-25 | 2026-05-31 | 2026-06-01 | 7 | 120 | 4 |   | 0.0039 | 0.21 | 3.8895 | 0.001 | 0.1936 | 3.7266 | no |
| DSB-2026-W23 | DSB | 2026-06-01 | 2026-06-07 | 2026-06-08 | 7 | 120 | 4 |   | 0.0039 | 0.2139 | 3.9273 | 0.001 | 0.1946 | 3.7364 | no |
| DR-137-0612 | DR-137 | 2026-06-12 | 2026-06-12 | 2026-06-15 | 1 | 30.6 | 2 | 1 | 0 | 0.2139 | 3.9273 | 0.0021 | 0.1967 | 3.7579 | no |
| DSB-2026-W24 | DSB | 2026-06-08 | 2026-06-14 | 2026-06-15 | 7 | 120 | 4 |   | 0.0039 | 0.2178 | 3.9648 | 0.001 | 0.1977 | 3.7677 | no |
| OD-2026-05 | OD | 2026-05-01 | 2026-05-31 | 2026-06-16 | 1 | 45 | 3 |   | 0.0022 | 0.22 | 3.9861 | 0.0022 | 0.1999 | 3.7899 | no |
| DR-137-0615 | DR-137 | 2026-06-15 | 2026-06-15 | 2026-06-22 | 1 | 30.6 | 2 | 1 | 0 | 0.22 | 3.9861 | 0.0021 | 0.202 | 3.8112 | no |
| DR-137-0618 | DR-137 | 2026-06-18 | 2026-06-18 | 2026-06-22 | 1 | 30.6 | 2 | 1 | 0 | 0.22 | 3.9861 | 0.0021 | 0.2042 | 3.8324 | no |
| DR-137-0621 | DR-137 | 2026-06-21 | 2026-06-21 | 2026-06-22 | 1 | 30.6 | 2 | 1 | 0 | 0.22 | 3.9861 | 0.0021 | 0.2063 | 3.8534 | no |
| DSB-2026-W25 | DSB | 2026-06-15 | 2026-06-21 | 2026-06-22 | 7 | 120 | 4 |   | 0.0039 | 0.2239 | 4.0231 | 0.001 | 0.2073 | 3.863 | no |
| DR-137-0625 | DR-137 | 2026-06-25 | 2026-06-25 | 2026-06-29 | 1 | 30.6 | 2 | 1 | 0 | 0.2239 | 4.0231 | 0.0021 | 0.2094 | 3.8839 | no |
| DR-137-0628 | DR-137 | 2026-06-28 | 2026-06-28 | 2026-06-29 | 1 | 30.6 | 2 | 1 | 0 | 0.2239 | 4.0231 | 0.0021 | 0.2116 | 3.9047 | no |
| DSB-2026-W26 | DSB | 2026-06-22 | 2026-06-28 | 2026-06-29 | 7 | 120 | 4 |   | 0.0039 | 0.2278 | 4.0598 | 0.001 | 0.2125 | 3.9142 | no |
| DSB-2026-W27a | DSB | 2026-06-29 | 2026-06-30 | 2026-07-06 | 2 | 120 | 4 |   | 0.0011 | 0.2289 | 4.0703 | 0.0003 | 0.2128 | 3.9169 | no |
| OD-2026-06 | OD | 2026-06-01 | 2026-06-30 | 2026-07-14 | 1 | 45 | 3 |   | 0.0022 | 0.2311 | 4.0911 | 0.0022 | 0.215 | 3.9384 | no |
| EQ-FY26-Q4 | EQ | 2026-04-01 | 2026-06-30 | 2026-07-16 | 1 | 1160 | 90 |   | 0.003 | 0.2341 | 4.1192 | 0.003 | 0.218 | 3.9674 | no |
| Results |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Measure |   |   |   | Rho | Share | Epsilon |   |   |   |   |   |   |   |   |   |
| Year end, as scheduled today |   |   |   | 0.2341 | 1.0572 | 4.1192 |   |   |   |   |   |   |   |   |   |
| Year end, recommended, standing products only |   |   |   | 0.2041 | 0.9217 | 3.8317 |   |   |   |   |   |   |   |   |   |
| plus match days (DR-137) |   |   |   | 0.2169 | 0.9796 | 3.9567 |   |   |   |   |   |   |   |   |   |
| plus transfer table (DR-134) = full plan |   |   |   | 0.218 | 0.9846 | 3.9674 |   |   |   |   |   |   |   |   |   |
| Left after the full plan |   |   |   | 0.0034 | 0.0154 |   |   |   |   |   |   |   |   |   |   |
| First release that passes the limit if nothing changes |   |   |   | DSB-2026-W25 | 2026-06-22 |   |   |   |   |   |   |   |   |   |   |
| If the DSB change is late |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| First new file |   |   |   | Full-plan rho | Share | Epsilon | Fits? |   |   |   |   |   |   |   |   |
| April 27 (recommended) |   |   |   | 0.218 | 0.9846 | 3.9674 | yes |   |   |   |   |   |   |   |   |
| May 4 |   |   |   | 0.221 | 0.9978 | 3.9953 | yes |   |   |   |   |   |   |   |   |
| May 11 |   |   |   | 0.2239 | 1.0109 | 4.023 | no |   |   |   |   |   |   |   |   |
| May 18 |   |   |   | 0.2268 | 1.0241 | 4.0506 | no |   |   |   |   |   |   |   |   |
| What could still be asked of FY26 travel |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FY26 active-card count for the annual report (August), Laplace scale |   |   |   | 17 | 0.0078 | 3.9839 | fits | Last year used 8.33, which no longer fits. At 17 each figure is within about 51 cards, 95% of the time. |   |   |   |   |   |   |   |
| A calendar-2026 station-pair table like RTM-2025 |   |   |   | 32 | 0.0551 |   | no room | Would be charged to FY26 and FY27 in full. Add the published station-pair files instead: free. |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: FY27 plan**

| FY27: what was asked, what fits, what we publish |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Costs add up in rho. "Share" is rho divided by the whole allowance. |   |   |   |   |   |   |   |   |   |
| A. The six goals exactly as written |   |   |   |   |   |   |   |   |   |
| Goal | Target | Size threshold | Largest sigma that meets it | L2 per release | Releases a year | Rho per release | Rho a year | Share | Note |
| G1 Equity table, quarterly | 0.05 | 40000 | 1020.41 | 90 | 4 | 0.0039 | 0.0156 | 0.0703 | 90 boardings could all fall in one cell |
| G2 Daily station boardings | 0.1 | 1500 | 65.051 | 2 | 260 | 0.0005 | 0.1229 | 0.5549 | 4 stations a day, at most 260 days a year. Target includes the boardings lost to limits |
| G3 Monthly station report | 0.05 | 45000 |   |   | 12 | 0 | 0 | 0 | Add up the daily file. No new look at the records, no charge |
| G4 Station-pair table, monthly | 0.2 | 300 | 30.6122 | 3 | 12 | 0.0048 | 0.0576 | 0.2602 | 9 pairs, 1 each |
| G5 Hourly profile, every day | 0.15 | 200 | 15.3061 | 2 | 365 | 0.0085 | 3.116 | 14.0707 | 4 station-hours, 1 each, every service day |
| G6 Kept unassigned | 0.1 |   |   |   |   |   | 0.0221 | 0.1 | "A tenth of the allowance", measured in rho, the unit that adds |
| Everything as asked |   |   |   |   |   |   | 3.3342 | 15.0561 | 17.9958 |
| B. The FY27 release schedule (policy Section 6). Yellow = settings to load in the pipeline |   |   |   |   |   |   |   |   |   |
| Product | Sigma | Releases (days for DSB) | L2 per release | Rho per release | Rho a year | Share | Accuracy achieved | Target met? | How accuracy is worked out |
| EQ: equity table, quarterly | 1020 | 4 | 90 | 0.0039 | 0.0156 | 0.0703 | 0.05 | yes | 1.96 sigma / 40,000 |
| DSB: daily station boardings | 65 | 260 | 2 | 0.0005 | 0.1231 | 0.5558 | 0.0999 | yes | Loss to limits + 1.96 sigma / 1,500 |
| MSR: monthly station report | from DSB | 12 |   | 0 | 0 | 0 | 0.0308 | yes | Sum of up to 31 daily figures: noise grows by sqrt(31) |
| DSB share of boardings lost |   |   | 0.015 |   |   |   |   |   | Looked up from the limits below. Internal only |
| DSB stations per rider per day |   | 4 |   |   |   |   |   |   | Must be a row on the DSB settings sheet (days: a column) |
| OD: station-pair table, quarterly | 91 | 4 | 9 | 0.0049 | 0.0196 | 0.0883 | 0.1982 | yes | Three monthly counts added: one pair can move by 3, so L2 = 3 x sqrt(9). Threshold 3 x 300 |
| HRP: hourly profile, typical weekday, quarterly | 15.3 | 4 | 2 | 0.0085 | 0.0342 | 0.1543 | 0.1499 | yes | Average of all weekdays in the quarter. Sigma is on the average (on the sum of N weekdays it is N x 15.3). Same cost for any N |
| DR-137: match days July 2 and 10 | 30.6 | 2 | 2 | 0.0021 | 0.0043 | 0.0193 | 59.976 | yes | Plus or minus, in boardings. One time |
| Assigned on July 1 |   |   |   |   | 0.1967 | 0.888 | 3.7574 |   |   |
| Kept for requests (G6) |   |   |   |   | 0.0248 | 0.112 |   | yes | At least a tenth. If the whole reserve is used the year ends at epsilon 4.00 |
| C. The choices for G4 and G5 (everything else as in B) |   |   |   |   |   |   |   |   |   |
| Option | Station pairs: tables a year | Hourly: days or profiles a year | Rho assigned | Share assigned | Left for requests | Epsilon assigned | A tenth kept? | Inside the limit? | Remark |
| 1. Both as asked | 12 | 365 | 3.3165 | 14.9763 | -13.9763 | 17.9392 | no | no | Nowhere near |
| 2. Monthly pairs, typical weekday | 12 | 4 | 0.2347 | 1.0599 | -0.0599 | 4.1248 | no | no | Over the limit before any request |
| 3. Monthly pairs, no hourly at all | 12 | 0 | 0.2005 | 0.9056 | 0.0944 | 3.7963 | no | yes | Strict priority order. Fits with a tenth kept only if the July match days go too. Games planning gets nothing, and nobody uses monthly tables monthly |
| 4. Quarterly pairs, typical weekday (chosen) | 4 | 4 | 0.1967 | 0.888 | 0.112 | 3.7574 | yes | yes | Everyone gets what they said they use |
| 5. Twice-yearly pairs, typical weekday | 2 | 4 | 0.1869 | 0.8439 | 0.1561 | 3.6579 | yes | yes | Saves a little more, but misses the December and June service changes |
| A pairs table costs the same whether it covers one month, three or six, because the size threshold and the rider's possible effect grow together. Fewer tables is what saves allowance. |   |   |   |   |   |   |   |   |   |
| D. FY27 tracking: plan against the ledger |   |   |   |   |   |   |   |   |   |
| Product | Planned rho | In ledger so far | Left of plan | Note |   |   |   |   |   |
| EQ | 0.0156 | 0 | 0.0156 |   |   |   |   |   |   |
| DSB | 0.1231 | 0 | 0.1231 | Never more than the plan: the 260-day limit stops the count |   |   |   |   |   |
| OD | 0.0196 | 0 | 0.0196 |   |   |   |   |   |   |
| HRP | 0.0342 | 0 | 0.0342 | Log with L2 2, sigma 15.3 |   |   |   |   |   |
| DR-137 | 0.0043 | 0 | 0.0043 | One row per match day |   |   |   |   |   |
| Reserve: everything else | 0.0248 | 0 | 0.0248 | DSB reruns: log as product DSB-RERUN so they count here |   |   |   |   |   |

**Sheet: DSB settings**

| Choosing the FY27 daily station limits (goal G2) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| INTERNAL: the loss figures are exact FY25 statistics that were never charged. Do not quote them in the packet, the portal or a paper. |   |   |   |   |   |   |   |   |   |
| Goal: boardings lost to limits + 1.96 sigma must be within 10% at a station with 1,500 boardings. For each limit, the noise that just meets it is (10% - loss) x 1,500 / 1.96. Cheaper is better. |   |   |   |   |   |   |   |   |   |
| Accuracy target | 0.1 |   |   |   |   |   |   |   |   |
| Station size (boardings a day) | 1500 |   |   |   |   |   |   |   |   |
| One count per station: percent of boardings kept (S. Ivanova, April 3, 2026) |   |   |   |   |   |   |   |   |   |
| Limit per day \\ days a year | 180 | 200 | 220 | 240 | 260 | 280 | 300 | 330 | 365 |
| 1 | 55.4 | 56.4 | 57.1 | 57.6 | 57.8 | 58 | 58.1 | 58.1 | 58.2 |
| 2 | 84.4 | 85.9 | 87 | 87.7 | 88.2 | 88.3 | 88.5 | 88.6 | 88.7 |
| 3 | 92.8 | 94.5 | 95.6 | 96.4 | 96.9 | 97.1 | 97.3 | 97.4 | 97.5 |
| 4 | 94.3 | 96 | 97.2 | 98 | 98.5 | 98.7 | 98.9 | 99 | 99.1 |
| 5 | 94.6 | 96.3 | 97.5 | 98.3 | 98.8 | 99 | 99.2 | 99.3 | 99.4 |
| 6 | 94.7 | 96.4 | 97.6 | 98.4 | 98.9 | 99.1 | 99.3 | 99.4 | 99.5 |
| 8 | 94.7 | 96.4 | 97.6 | 98.4 | 98.9 | 99.1 | 99.3 | 99.4 | 99.5 |
| One count per station: share of the FY27 allowance needed to meet the goal |   |   |   |   |   |   |   |   |   |
| Limit per day \\ days a year | 180 | 200 | 220 | 240 | 260 | 280 | 300 | 330 | 365 |
| 1 | cannot | cannot | cannot | cannot | cannot | cannot | cannot | cannot | cannot |
| 2 | cannot | cannot | cannot | cannot | cannot | cannot | cannot | cannot | cannot |
| 3 | 2.6552 | 1.1422 | 0.8113 | 0.6776 | 0.6316 | 0.6424 | 0.6511 | 0.6969 | 0.7504 |
| 4 | 1.5011 | 0.8567 | 0.6544 | 0.5782 | 0.5549 | 0.5704 | 0.584 | 0.6282 | 0.6797 |
| 5 | 1.6396 | 0.9713 | 0.7539 | 0.6715 | 0.6471 | 0.6663 | 0.6832 | 0.7354 | 0.7962 |
| 6 | 1.8847 | 1.1294 | 0.881 | 0.7867 | 0.7592 | 0.7821 | 0.8023 | 0.8638 | 0.9354 |
| 8 | 2.513 | 1.5059 | 1.1747 | 1.049 | 1.0123 | 1.0428 | 1.0697 | 1.1518 | 1.2473 |
| Every tap: percent of boardings kept (S. Ivanova, April 3, 2026) |   |   |   |   |   |   |   |   |   |
| Limit per day \\ days a year | 180 | 200 | 220 | 240 | 260 | 280 | 300 | 330 | 365 |
| 1 | 55.4 | 56.4 | 57.1 | 57.6 | 57.8 | 58 | 58.1 | 58.1 | 58.2 |
| 2 | 85.3 | 86.8 | 87.9 | 88.6 | 89.1 | 89.2 | 89.4 | 89.5 | 89.6 |
| 3 | 93.2 | 94.8 | 96 | 96.8 | 97.3 | 97.5 | 97.7 | 97.8 | 97.9 |
| 4 | 94.7 | 96.4 | 97.6 | 98.4 | 98.9 | 99.1 | 99.3 | 99.4 | 99.5 |
| 5 | 95 | 96.7 | 97.9 | 98.7 | 99.2 | 99.4 | 99.6 | 99.7 | 99.8 |
| 6 | 95.1 | 96.8 | 98 | 98.8 | 99.3 | 99.5 | 99.7 | 99.8 | 99.9 |
| 8 | 95.2 | 96.9 | 98.1 | 98.9 | 99.4 | 99.6 | 99.8 | 99.9 | 100 |
| Every tap: share of the FY27 allowance needed to meet the goal |   |   |   |   |   |   |   |   |   |
| Limit per day \\ days a year | 180 | 200 | 220 | 240 | 260 | 280 | 300 | 330 | 365 |
| 1 | cannot | cannot | cannot | cannot | cannot | cannot | cannot | cannot | cannot |
| 2 | cannot | cannot | cannot | cannot | cannot | cannot | cannot | cannot | cannot |
| 3 | 6.0987 | 3.0117 | 2.1202 | 1.8008 | 1.6928 | 1.727 | 1.7555 | 1.8819 | 2.0291 |
| 4 | 5.026 | 3.0117 | 2.3493 | 2.098 | 2.0246 | 2.0855 | 2.1394 | 2.3036 | 2.4945 |
| 5 | 6.939 | 4.2938 | 3.3973 | 3.0559 | 2.9605 | 3.054 | 3.1372 | 3.3801 | 3.6627 |
| 6 | 9.6041 | 6.0026 | 4.7705 | 4.301 | 4.1719 | 4.3056 | 4.4249 | 4.7686 | 5.1683 |
| 8 | 16.4236 | 10.3642 | 8.2729 | 7.4754 | 7.2597 | 7.4958 | 7.7068 | 8.307 | 9.0053 |
| Cheapest, one per station | 0.5549 |   |   |   |   |   |   |   |   |
| Cheapest, every tap | 1.6928 |   |   |   |   |   |   |   |   |
| One count per station, 4 stations a day, 260 days a year is the cheapest setting on either grid. Every-tap counting costs more because one person can put all their taps on one station. The grid uses June, the worst month for a day limit. |   |   |   |   |   |   |   |   |   |

**Sheet: Requests**

| The six open requests |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Cost as asked, cost as recommended, and the year it is charged to. |   |   |   |   |   |   |   |   |
| Request | Answer | Charged to | As asked: rho | As asked: share | Recommended: rho | Recommended: share | Accuracy | Working |
| DR-126 FY26 annual equity table | Yes, but like this | FY26 | 0.01 | 0.045 | 0 | 0 | 0.0455 | Add the four published quarterly EQ files. Same 90-a-quarter limit. Noise on the sum is 2 x 1,160. Within 5% at 100,000: met. A separate annual run would let one card move a cell by 360. |
| DR-129 CrowdCast weights | No as asked | FY26 | no limit exists |   | 0 | 0 |   | Trained on tap records with no noise: no epsilon can be given. Code plus the version trained only on published DSB files is free. |
| DR-131 February station files | Yes, but like this | FY26 | 0.0117 | 0.0527 | 0 | 0 |   | Swap the two names on the published numbers. A rerun would be 21 more days to pay for. |
| DR-134 Tap records for the university | No records. Yes, a table | FY26 | no limit exists |   | 0.0011 | 0.005 | 117.6 | One month table, October 2025. Each rider counts once per station and time band (5 bands), as "transferred" or "did not", in up to 8 of them: L2 = sqrt(8). Sigma 60. Exact records cannot be scored. |
| DR-137 match days in June (6) | Yes, but like this | FY26 | 0.0427 | 0.1927 | 0.0128 | 0.0579 | 59.976 | June 12, 15, 18, 21, 25, 28. "As asked" is all 20 days June 11 to 30. |
| DR-137 match days in July (2) | Yes, but like this | FY27 | 0.0406 | 0.1831 | 0.0043 | 0.0193 | 59.976 | July 2 and 10. "As asked" is all 19 days July 1 to 19. |
| DR-140 FY25 paratransit table | Yes, but like this | FY25 | no limit exists |   | 0.02 | 0.0903 | 19.6 | Yearly, 48 cells. Each customer counts once per cell, up to 4 cells: L2 = 2. Sigma 10. FY25 travel, so FY25 pays, not FY26. Exact counts with small ones blanked cannot be scored. |
| Effect on each year |   |   |   |   |   |   |   |   |
| Year | Epsilon before requests | Epsilon after | Left after (share) |   |   |   |   |   |
| FY25 | 3.4739 | 3.6835 | 0.1449 |   |   |   |   |   |
| FY26 (year end) | 3.8317 | 3.9674 | 0.0154 |   |   |   |   |   |
| Other ways we looked at |   |   |   |   |   |   |   |   |
| Question | Rho | Share | Epsilon for the year | Answer |   |   |   |   |
| DR-137, all 20 June days, on top of standing products | 0.0427 | 0.1927 | 4.2357 | does not fit |   |   |   |   |
| DR-131, rerun, on top of standing products and match days | 0.0117 | 0.0527 | 4.0676 | does not fit |   |   |   |   |
| DR-140, month by month at the same noise (12 x 4 counts) | 0.24 | 1.0838 | 5.5468 | does not fit |   |   |   |   |
| DR-140, month by month: smallest sigma that fits FY25 | 0.0521 | 0.2352 | 21.4666 | = plus or minus 42 on every monthly figure: too rough |   |   |   |   |

**Sheet: Rider examples**

| What the FY27 guarantee comes to for different riders |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Upper limits, with every FY27 standing product counted. Answers the Chair's January question. |   |   |   |   |   |   |   |   |
| Rider | DSB rho | EQ rho | OD rho | Hourly rho | Match-day rho | Total rho | Epsilon | Best chance of guessing whether this person rode at all this year (50% = a coin toss) |
| Rides on one busy day only | 0.0005 | 0 | 0.0005 | 0 | 0 | 0.0011 | 0.2634 | 0.5115 |
| Commutes five days a week | 0.0592 | 0.0156 | 0.0043 | 0.0171 | 0 | 0.0962 | 2.5863 | 0.6096 |
| Reaches every limit, every day | 0.1231 | 0.0156 | 0.0196 | 0.0342 | 0.0043 | 0.1967 | 3.7574 | 0.6568 |
| The whole allowance, if all is used |   |   |   |   |   | 0.2215 | 4 | 0.6664 |
| One busy day: 4 stations, 9 station pairs, 10 boardings on one line, 4 station-hours out of 62 weekdays. Commuter: 250 days, 2 stations a day, the same 2 pairs every month, 90 or more boardings a quarter on one line, 2 station-hours every weekday. These are made-up riders, not drawn from records. |   |   |   |   |   |   |   |   |
| Guessing column: total-variation distance is at most sqrt(rho/2) (Pinsker), so the best guess from a 50:50 start is right at most 1/2 + sqrt(rho/2)/2 of the time. It holds for any noisy release costed in rho. It does not cover the exact NTD totals. |   |   |   |   |   |   |   |   |

**Sheet: Calculator**

| Cost a new request |   |   |
|---|---|---|
| Type in the yellow cells. Use it before saying yes to anything new. |   |   |
| Question | Answer | Help |
| How many figures can one rider appear in, per file? | 4 | Example: 4 stations a day |
| Most one rider can add to any one of them | 1 | 1 if each rider is counted once. If every tap counts, the tap limit. (With an overall tap limit instead, enter 1 figure and the limit here.) |
| How many files or periods in the service year? | 1 | Days, months or quarters that use the same rule. They add up. |
| How close should a figure be? Plus or minus, 95% of the time | 100 | In counts, not percent |
| Service year of the travel (25, 26 or 27) | 27 | Year of travel, not of release. A period covering two years: cost it in both |
| Sigma to use | 51.0204 | Round down if you round |
| L2 per file | 2 |   |
| Rho | 0.0008 |   |
| Share of the year's allowance | 0.0035 |   |
| Room in that year now (share) | 0.112 | FY25: after DR-140. FY26: after the run-out plan. FY27: what is left of the reserve |
| Does it fit? | yes | A yes here is not an approval. The Chief Privacy Officer approves |

**Sheet: Pipeline settings**

| Settings to load |   |   |   |   |   |
|---|---|---|---|---|---|
| For the rider-stats config. Nothing here is live until the Chief Privacy Officer signs. |   |   |   |   |   |
| Product | Field | Now (3.9.2) | From service day Apr 20, 2026 | From service day Jul 1, 2026 | Why |
| DSB | metric | boarding\_taps | distinct\_person\_key | distinct\_person\_key | One person can move one figure by 1, not 4 |
| DSB | per\_cell\_cap | null | 1 | 1 | Same |
| DSB | max\_per\_key\_per\_day | 4 | 4 | 4 | Now means 4 different stations |
| DSB | max\_active\_days | null | null | 260 | Counter must start July 1. Cannot be added later |
| DSB | sigma | 120 | 120 | 65 | Meets G2 |
| DSB | l2\_sensitivity | 2 | 2 | 2 | Wrong today (should be 4). Right again after the change |
| OD | schedule / grain | monthly | monthly | quarterly, three monthly counts added | G4 |
| OD | sigma | 45 | 45 | 91 |   |
| OD | l2\_sensitivity | 3 | 3 | 9 | 3 months x sqrt(9 pairs) |
| EQ | sigma | 1160 | 1160 | 1020 | 1,160 misses the new 5% at 40,000 |
| EQ | l2\_sensitivity | 90 | 90 | 90 |   |
| HRP | new product |   |   | typical weekday, quarterly, sigma 15.3 on the average | G5. 1 per station-hour, 4 station-hours a day |
| DR-137 | one-off |   | 6 match days, sigma 30.6 | 2 match days, sigma 30.6 |   |
| NTD\_MR20\_RAIL | mechanism | none | none | none | Only with the Board exception |
| all | l2\_sensitivity | typed in at set-up | worked out from metric and limits at each run | same | So a change of metric cannot leave it behind |
| Weekly file dated July 6, 2026 |   |   |   |   |   |
| June 29 and 30 are FY26 travel (sigma 120). July 1 to 5 are FY27 (sigma 65, day counter on). Run two jobs, join the files, log two ledger rows: DSB-2026-W27a and W27b. With a later metric date on Inputs, tap\_end must match what was actually deployed. |   |   |   |   |   |
| Suggested portal note |   |   |   |   |   |
| "From April 20, 2026 this file counts each card once per station per day, at up to four stations. Between September 15, 2025 and April 19, 2026 it counted every tap. The two are not directly comparable, and neither will match the federal monthly rail totals. Figures include random noise to protect … |   |   |   |   |   |

**Sheet: Checks**

| Checks |   |   |   |   |
|---|---|---|---|---|
| Every line should say OK. |   |   |   |   |
| Check | This workbook | Expected | Result | Comment |
| Ledger rows in the April 21 export | 152 | 152 | OK |   |
| Ledger epsilon FY25 reproduces the ledger summary | 3.2991 | 3.2991 | OK | Same inputs, before correction |
| Ledger epsilon FY26 reproduces the ledger summary | 2.3929 | 2.3929 | OK |   |
| Epsilon reported January 22 | 1.3 | 1.3 | OK | Minutes, item 5 |
| DSB days in FY25 (every day once) | 365 | 365 | OK |   |
| DSB days in FY26 to April 19 (293, plus 7 withdrawn and rerun) | 300 | 300 | OK |   |
| DSB days still to come in FY26 | 72 | 72 | OK | April 20 to June 30 |
| The whole allowance converts back to epsilon 4 | 4 | 4 | OK |   |
| DSB setting in the plan: extra cost over the cheapest on the grid | 0 | 0 | OK | Sigma rounded from 65.05 to 65 |
| Rider who reaches every limit = total assigned in FY27 | 0.1967 | 0.1967 | OK |   |
| FY26 plan stays inside 4 | 3.9674 | 4 | OK |   |
| FY25 stays inside 4 with DR-140 | 3.6835 | 4 | OK |   |
| FY27 assigned stays inside 4 | 3.7574 | 4 | OK |   |
| Every FY27 target met | 7 | 7 | OK | Six products and the reserve |
| Two technical points that pull in opposite directions |   |   |   |   |
| Case | Rho | Epsilon, IT-27 conversion | Epsilon, tighter conversion | Comment |
| FY25 to date | 0.1694 | 3.4739 | 3.1234 |   |
| FY26 to date | 0.1844 | 3.6328 | 3.2717 |   |
| FY26 year end, as scheduled today | 0.2341 | 4.1192 | 3.727 | Over 4 by the method we have adopted, under 4 by the tighter one. We keep the adopted one |
| FY26 year end, full plan | 0.218 | 3.9674 | 3.5847 |   |
| FY26 full plan, strictest reading of RTM-2025 | 0.2302 | 4.0831 | 3.6931 | See note |
| FY27 assigned | 0.1967 | 3.7574 | 3.3882 |   |
| The whole allowance | 0.2215 | 4 | 3.6153 |   |
| Strictest reading: RTM-2025 covers January to December 2025 with one limit of 25 pairs. If only a rider's FY26 travel were removed, pairs from their FY25 travel could take the freed places, so in an extreme case up to 50 figures could move (L2 = sqrt(50), not 5) and the charge to each year would … |   |   |   |   |
| The tighter conversion would also make the allowance look bigger. Using it is a method change the committee and Board should see first, because it would let more be released under the same "4". |   |   |   |   |

… (1 more sheets in the original file: Tighter conversion)

## IT-27\_Published\_Rider\_Statistics\_v2.0.docx

[Open the file](output/IT-27_Published_Rider_Statistics_v2.0.docx) · Word document, 48 KB

**Policy IT-27: Published Rider Statistics**

| **Version**        | 2.0, proposed. Replaces version 1.2 in full    |
|--------------------|------------------------------------------------|
| **In force from**  | July 1, 2026, once signed (Section 13)         |
| **Goes to**        | Technology and Privacy Committee, May 28, 2026 |
| **Owner**          | Evelyn Matthews, Chief Privacy Officer         |
| **Technical lead** | Research and Data Science (R&DS)               |
| **Adopted under**  | Board Resolution R-2024-031                    |
| **Next review**    | Before July 1, 2027, with the FY28 schedule    |

#### 1. Our promise to riders

[TABLE]

1.1 The Board set the limit in 2024 and this policy does not change it. The limit is a number called epsilon, and it may not pass 4 for any year of travel. A smaller number means more privacy.

1.2 The limit is written for the person whose travel shows up the most. This is what the FY27 schedule in Section 6 comes to for three made-up riders.

| **Rider**                                                   | **Epsilon, at most** | **Stranger guesses right, at best (about)** |
|-------------------------------------------------------------|----------------------|---------------------------------------------|
| Rides on one busy day in the year                           | 0.3                  | 51 times in 100                             |
| Commutes five days a week, all year                         | 2.6                  | 61 times in 100                             |
| Reaches every limit we set, every day                       | 3.8                  | 66 times in 100                             |
| If every request is granted and the full limit of 4 is used | 4.0                  | 67 times in 100                             |

1.3 The promise is about one person. Published figures will still show what groups of riders do, because that is their purpose.

1.4 One set of figures is outside the promise: the exact monthly rail totals we file with the federal government. Section 9 explains why.

#### 2. Authority

2.1 This policy carries out Board Resolution R-2024-031. Only the Board may raise the limit, change who is protected or make an exception.

2.2 Where documents disagree, the higher one governs: Board resolution, this policy, desk procedures, pipeline settings, ledger notes. The Chief Privacy Officer corrects the lower one promptly.

#### 3. What this policy covers

3.1 It covers every service run by or for the Authority: rail, busway, bus and paratransit.

3.2 It covers every **release**. A release is anything computed from or copied from rider travel records that goes to anyone outside the Authority, in any form, published or not. That includes:

> • files on the portal, and figures in a report, slide, email, grant application or research paper
>
> • copies of trip records, even with card numbers removed or scrambled, and even under a signed agreement
>
> • a computer model trained on trip records, and accuracy scores measured against them
>
> • anything an outside person is shown in our own offices.

3.3 Work by cleared Authority staff that stays inside the Secure Analysis Environment is not a release.

3.4 Vehicle location, maintenance, payroll and survey data are not covered unless they are joined to rider travel records.

3.5 A subpoena, court order or public records request for rider travel records goes to the Chief Privacy Officer and General Counsel before anything leaves. This policy cannot make an exception for it.

#### 4. Terms

| **Term**                              | **Meaning**                                                                                                                                                                                           |
|---------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Allowance**                         | The most that all releases about one year of travel may reveal about any one rider: epsilon 4 at delta 10⁻⁷.                                                                                          |
| **Share**                             | How much of the allowance a release uses, in percent. Shares add up. The whole allowance is 100 percent.                                                                                              |
| **Service year**                      | July 1 to June 30, by the date of travel. FY27 is July 1, 2026 to June 30, 2027.                                                                                                                      |
| **Rider**                             | A person, identified by registered account if there is one, by paratransit customer number for paratransit, and otherwise by card. Someone with several unregistered cards is protected card by card. |
| **Contribution limit**                | The most one rider can add to a product. Travel beyond it is left out before counting.                                                                                                                |
| **Noise**                             | A random amount added to each figure. Its typical size is called sigma. About 95 times in 100, the noise is smaller than twice sigma.                                                                 |
| **Sensitivity**                       | The most a file can change when one rider’s travel is added or removed. It decides how much noise is needed.                                                                                          |
| **Ledger**                            | The record of every release and its share, kept by R&DS.                                                                                                                                              |
| **Secure Analysis Environment (SAE)** | The locked-down system where rider travel records are kept.                                                                                                                                           |

#### 5. The annual allowance and how it is charged

5.1 **By year of travel.** A release is charged to the year the travel took place, whenever the release comes out.

5.2 **Everything adds up.** Each day, month, quarter and study is charged, and the charges are added. The same person can be in all of them.

5.3 **Two years, two charges.** A release that draws on two service years under one contribution limit is charged in full to both. No new product may do this. Set a separate limit for each side of July 1.

5.4 **Out is out.** A file that was released and later withdrawn still counts. A rerun with new noise is a new release and counts again.

5.5 **Re-use is free.** Adding, averaging, charting or relabeling figures already released under this policy costs nothing.

5.6 **No exact figures.** Every figure released must carry noise. Blanking out small counts is not a substitute. The only exception is the one in Section 9, if the Board makes it.

5.7 **No carrying over.** Whatever is unused stays with that year’s travel. It cannot be moved to another year.

5.8 **One method.** Appendix A gives the arithmetic. The same method is used for every year, so that the figures can be compared.

#### 6. FY27 release schedule

6.1 These are the only releases approved in advance for travel from July 1, 2026 to June 30, 2027.

| **Product**                                          | **How often**                                                 | **Each rider counts for at most**                           | **Noise (sigma)**    | **How close the figures are, 95 times in 100**                  | **Share** |
|------------------------------------------------------|---------------------------------------------------------------|-------------------------------------------------------------|----------------------|-----------------------------------------------------------------|-----------|
| **EQ.** Boardings by line and fare category          | Quarterly: third Thursday of October, January, April and July | 90 boardings a quarter                                      | 1,020                | Within 5% for 40,000 or more boardings a quarter                | 7.0%      |
| **DSB.** Daily station boardings, 63 stations        | Daily figures, posted each Monday                             | Once per station per day, 4 stations a day, 260 days a year | 65                   | Within 10% for stations with 1,500 or more boardings that day   | 55.6%     |
| **MSR.** Monthly station report                      | Monthly, by the 15th                                          | Added up from DSB                                           | None of its own      | Within 5% for stations with 45,000 or more boardings that month | 0%        |
| **OD.** Riders by station pair                       | Quarterly, same days as EQ                                    | Once per pair per month, 9 pairs a month                    | 91                   | Within 20% for pairs averaging 300 or more riders a month       | 8.8%      |
| **HRP.** Hourly station profile, one typical weekday | Quarterly, same days as EQ                                    | Once per station-hour, 4 station-hours a day                | 15.3, on the average | Within 15% for 200 or more boardings in the hour                | 15.4%     |
| **Match days.** Hourly, July 2 and July 10           | Once: July 6 and July 13, 2026                                | Once per station-hour, 4 station-hours a day                | 30.6                 | Within 60 boardings                                             | 1.9%      |
| **Kept for requests**                                |                                                               |                                                             |                      |                                                                 | 11.2%     |
| **Total**                                            |                                                               |                                                             |                      |                                                                 | **100%**  |

6.2 **What is assigned.** The schedule assigns 88.8 percent of the allowance, which is epsilon 3.76. If the rest is spent on requests, the year ends at 4 and no higher.

6.3 **The goals did not all fit.** The Committee’s March 26 goals, exactly as written, would take about 15 times the allowance. Nearly all of that is one item, hourly figures for every day.

| **Goal, in priority order** | **Asked for**             | **FY27**                                         | **Result**                                           |
|-----------------------------|---------------------------|--------------------------------------------------|------------------------------------------------------|
| G1 Equity table             | Quarterly, within 5%      | Same                                             | Met. Needs less noise than today (1,020, was 1,160). |
| G2 Daily stations           | Daily, within 10%         | Same                                             | Met, with the limits in 6.1.                         |
| G3 Monthly stations         | Monthly, within 5%        | Same                                             | Met at no cost, by adding up the daily file.         |
| G4 Station pairs            | **Monthly**, within 20%   | **Quarterly**, within 20%                        | Accuracy met. Comes out less often.                  |
| G5 Hourly profile           | **Every day**, within 15% | **One typical weekday each quarter**, within 15% | Accuracy met. No separate file for each day.         |
| G6 Room for requests        | At least a tenth          | 11.2%                                            | Met, counted in shares (the unit that adds up).      |

6.4 **Why hourly figures for every day cannot be done.** They alone would take 14 years’ worth of allowance. The Games staffing model uses one typical weekday per station per quarter, so that is what we publish: the average of every weekday in the quarter, holidays left out.

6.5 **Why station pairs go quarterly.** Monthly tables would take 26 percent of the allowance in place of 9, and would leave no room for an hourly profile at all. The people who use the table open it in December, January, June and July. A table after each quarter serves all four.

6.6 **Why the daily file takes the most.** It looks at the same riders day after day, and it is the most used file we have. The limit of 260 days keeps the cost down. A person who commutes five days a week rides about 250 days a year and is not affected. After a rider’s 260th day, later trips are left out of the daily file until the next July 1. The file counts each rider once per station per day for the same reason. Counting every tap would cost more than the whole allowance.

6.7 **Note to print with DSB and MSR.** “Each card is counted once per station per day, at up to four stations, on up to 260 days a year. Figures include random noise to protect riders. They will not match federal monthly rail totals, which count every boarding.”

6.8 **Moving from FY26.** FY26 travel released after July 1, 2026 is charged to FY26 and keeps its FY26 settings. The file posted on July 6, 2026 holds days from both years. It is run in two parts.

#### 7. Making and changing a product

7.1 Before a product is first run, R&DS writes down what is counted, the contribution limit, the sensitivity, the noise, the number of releases a year and the share.

7.2 The contribution limit is applied to the records before anything is counted. When a rider is over the limit, R&DS picks which trips to keep at random. The limit on days keeps the earliest days.

7.3 Noise comes from the exact discrete Gaussian or discrete Laplace distribution. The random seed and the noise are not kept.

7.4 Negative figures stay in data files. Charts may show them as zero.

7.5 The pipeline works out the sensitivity from the counting rule at every run. It is never copied from an earlier setting. If it does not match the approved figure, the file does not go out.

7.6 **A change is a new product.** Any change to what is counted, the contribution limit, the noise or how often a product comes out is costed by R&DS and approved by the Chief Privacy Officer before the first run. Changes to labels, layout or file format are not, if the figures stay the same.

7.7 A limit on days a year starts on July 1. It cannot be switched on mid-year.

#### 8. Requests and corrections

8.1 The requester opens a data request that says what is wanted, why, by when and who will receive it.

8.2 R&DS works out the share, names the year it is charged to and replies within 15 working days. If the answer is no, the reply offers the nearest thing that can be done.

8.3 The Chief Privacy Officer approves every release that is not in Section 6. It is charged to what is kept for requests, or to what is left of the earlier year it draws on. No request may take a year past 100 percent.

8.4 Common requests get these answers.

| **If someone asks for**                                   | **Answer**                                                              | **What we can offer**                                              |
|-----------------------------------------------------------|-------------------------------------------------------------------------|--------------------------------------------------------------------|
| Trip records, with or without scrambled card numbers      | No                                                                      | A table with noise, run by R&DS                                    |
| Exact counts, with small ones blanked out                 | No                                                                      | The same table with noise and no blanks                            |
| A model trained on trip records                           | No, unless noise was built into the training and the release is charged | The code, and a model trained only on published files              |
| Published figures added up, averaged or drawn differently | Yes, free                                                               | R&DS or the requester can do it                                    |
| A new table for this year or an earlier one               | Yes, if it fits that year’s travel                                      | Fewer cells per rider, longer periods or more noise to make it fit |

8.5 **Corrections.** If the fault came after the noise was added, such as a wrong label, fix the published file and keep the same numbers. There is no charge. If the records themselves were wrong, a rerun is charged as a new release, and the Chief Privacy Officer decides whether it is worth it.

#### 9. Federal ridership totals

9.1 Each month the Authority files its total rail boardings by mode with the Federal Transit Administration for the National Transit Database, and posts the same totals on the portal. They are exact. An exact figure cannot be given an epsilon, so the promise in Section 1 does not cover them.

9.2 Resolution R-2024-031 makes no exception for them, and only the Board can make one. The Chief Privacy Officer is asking the Board for a narrow exception as a separate item. This policy does not create it.

9.3 Until the Board acts, the Chief Privacy Officer reports these totals to the Board as outside the limit. Once it acts, they continue on the Board’s terms.

9.4 Nothing finer is included: no station, line, day, hour, fare category or group of riders.

#### 10. Who does what

| **Role**                  | **Held by**     | **Duties**                                                                                                                   |
|---------------------------|-----------------|------------------------------------------------------------------------------------------------------------------------------|
| Chief Privacy Officer     | Evelyn Matthews | Owns this policy. Approves new products, changes and requests. Signs determinations. Reports to the Committee and the Board. |
| Deputy Chief Data Officer | Hannah George   | Runs the data request queue. Sponsors revisions. Brings each year’s goals.                                                   |
| Ledger custodian          | Sanjay Ivanova  | Runs the pipeline. Keeps the ledger and the settings. Makes the monthly forecast.                                            |
| Open Data manager         | Jason Myers     | Runs the portal. Posts the notes that go with each file.                                                                     |
| Research scientist (R&DS) | As assigned     | Sets the method. Checks the cost of every new product and change. Drafts determinations and revisions.                       |

#### 11. Ledger, forecast and reporting

11.1 R&DS adds a ledger row on the day of each release, with the settings read from the run itself.

11.2 Each month R&DS forecasts every open year to its last scheduled release and sends the forecast to the Chief Privacy Officer.

11.3 If a forecast passes 95 percent, the Chief Privacy Officer tells the Committee at its next meeting. If it passes 100 percent, no unscheduled release goes out, and the Chief Privacy Officer tells the Board in writing within 30 days and says what is being done.

11.4 The Chief Privacy Officer reports to the Committee twice a year: the total so far, the forecast, and any correction to a figure given earlier.

11.5 The Chief Privacy Officer certifies each year’s total to the Board in August. If something is later released from a certified year, the total is restated at the next certification.

#### 12. Interpretation

12.1 When it is unclear how this policy applies, an R&DS research scientist drafts a written determination and the Chief Privacy Officer signs it.

12.2 A determination cannot raise the allowance, change who is protected or make an exception to the resolution.

#### 13. Adoption

Adopted under Section 4 of Resolution R-2024-031, after review by the Technology and Privacy Committee.

| **Evelyn Matthews, Chief Privacy Officer** | **Signature** | **Date** |
|--------------------------------------------|---------------|----------|
|                                            |               |          |

#### Appendix A. The numbers and where they come from

This part is for questions. The policy can be read without it.

| **Number**                    | **What it is**                                  | **Why that number**                                                                                                                                                                                                                                                                                     |
|-------------------------------|-------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **4**                         | The most epsilon may reach for a year of travel | Set by the Board in 2024. In the strictest formal sense, epsilon 4 means the odds on any conclusion about one person can move by a factor of up to about 55. The “two times in three” in Section 1 is how that limit plays out for a stranger’s best guess from a coin toss, with the way we add noise. |
| 10⁻⁷                          | Delta: one in ten million                       | Set by the Board. A small margin the mathematics needs for this kind of noise.                                                                                                                                                                                                                          |
| **100%**                      | The whole allowance                             | Epsilon cannot be added up. R&DS keeps the accounts in a unit that can, called rho, and 100 percent is the rho that gives epsilon 4.                                                                                                                                                                    |
| **90 a quarter**              | Boardings per rider in EQ                       | Unchanged since 2024. Goals document, March 26, 2026.                                                                                                                                                                                                                                                   |
| **4 stations, 260 days**      | Limits per rider in DSB                         | The pair that meets the 10 percent goal at the lowest cost. R&DS compared 63 pairs of limits, each with two ways of counting.                                                                                                                                                                           |
| **9 pairs a month**           | Limit per rider in OD                           | Unchanged. Three monthly counts are added to make a quarter.                                                                                                                                                                                                                                            |
| **4 station-hours a day**     | Limit per rider in HRP and match days           | Goals document, and the tournament request.                                                                                                                                                                                                                                                             |
| **1,020, 65, 91, 15.3, 30.6** | Noise (sigma)                                   | The most noise that still meets each accuracy goal, rounded down. More noise costs less, so there is no reason to use less.                                                                                                                                                                             |
| **11.2%**                     | Kept for requests                               | What is left. The Committee asked for at least a tenth.                                                                                                                                                                                                                                                 |
| **95%**                       | Forecast that triggers a report                 | Early warning. It leaves a few weeks of normal releases before the limit.                                                                                                                                                                                                                               |

##### How the shares are worked out

For Gaussian noise, the rho of one release is the squared L2 sensitivity divided by twice sigma squared. For Laplace noise with scale b it is (L1 sensitivity / b)² / 2. The rhos of all releases drawn from a year’s travel are added. Epsilon = rho + 2 × the square root of (rho × ln(1/delta)), from Bun and Steinke (2016), Proposition 1.3. At delta 10⁻⁷, epsilon 4 is rho 0.22145. Share = rho / 0.22145.

| **Product**  | **L2 sensitivity per release**        | **Sigma** | **Rho per release** | **Releases in FY27** | **Rho for the year** | **Share** |
|--------------|---------------------------------------|-----------|---------------------|----------------------|----------------------|-----------|
| EQ           | 90                                    | 1,020     | 0.003893            | 4                    | 0.01557              | 7.0%      |
| DSB          | 2 (square root of 4 stations)         | 65        | 0.000473            | 260 days             | 0.12308              | 55.6%     |
| MSR          | From DSB                              |           | 0                   | 12                   | 0                    | 0%        |
| OD           | 9 (3 months × square root of 9 pairs) | 91        | 0.004891            | 4                    | 0.01956              | 8.8%      |
| HRP          | 2 (square root of 4 station-hours)    | 15.3      | 0.008544            | 4                    | 0.03418              | 15.4%     |
| Match days   | 2                                     | 30.6      | 0.002136            | 2                    | 0.00427              | 1.9%      |
| **Assigned** |                                       |           |                     |                      | **0.19666**          | **88.8%** |

HRP averages all weekdays in the quarter. Its sigma is on the average. On the sum of N weekdays it is N × 15.3, and the cost is the same for any N. OD costs the same for a table covering one month or three, because the size threshold grows with the period. Fewer tables is what saves allowance.

#### Appendix B. What changed from version 1.2

| **Version 1.2**                                   | **Version 2.0**                                                                                          | **Why**                                                                                                                       |
|---------------------------------------------------|----------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------|
| 3.1 Covers Arroyo card taps only                  | Covers every service, including paratransit (3.1)                                                        | The resolution covers every service.                                                                                          |
| 4 “Publication” means portal or report            | “Release” means anything given to anyone outside (3.2)                                                   | The resolution says so, “whether or not it is made public.”                                                                   |
| 5.2 Charged to the year of release                | Charged to the year of travel (5.1, 5.3)                                                                 | The resolution limits each year’s travel, “whenever it is released.”                                                          |
| 5.4 Charge only the largest day, month or quarter | Add up every one (5.2)                                                                                   | One rider can be in all of them. The old rule gave the figure for someone who rode in a single period.                        |
| 5.5 Withdrawn files are not charged               | They still count (5.4)                                                                                   | They were out.                                                                                                                |
| 7.6 Changes are noted in the changelog            | A change is a new product, costed and approved first (7.6). Sensitivity is worked out at every run (7.5) | In September 2025 the daily file began counting every tap. That made it four times as costly, and the ledger did not show it. |
| No rule on exact figures                          | None allowed (5.6). Federal totals go to the Board (9)                                                   | An exact figure cannot be fitted under the limit.                                                                             |
| No forecast                                       | Monthly forecast, with triggers (11.2, 11.3)                                                             | The resolution requires notice before the limit is passed.                                                                    |
| DSB: up to 4 taps a day, sigma 120                | One count per station, 4 stations, 260 days, sigma 65                                                    | Meets the 10 percent goal.                                                                                                    |
| OD: monthly, sigma 45                             | Quarterly, sigma 91                                                                                      | See 6.5.                                                                                                                      |
| EQ: sigma 1,160                                   | Sigma 1,020                                                                                              | Meets the 5 percent goal.                                                                                                     |
|                                                   | New: MSR, HRP, match days, room for requests                                                             | Committee goals, and the tournament request.                                                                                  |

#### Appendix C. Versions

| **Version** | **Date**                | **What changed**                                                 |
|-------------|-------------------------|------------------------------------------------------------------|
| 1.0         | July 1, 2024            | First version.                                                   |
| 1.1         | October 1, 2024         | Added EQ to Appendix A.                                          |
| 1.2         | February 3, 2025        | Added 5.5 and 5.6. Reply time raised from 10 to 15 working days. |
| 2.0         | July 1, 2026 (proposed) | Full replacement. See Appendix B.                                |

## Memo\_FY26\_position\_and\_open\_requests.docx

[Open the file](output/Memo_FY26_position_and_open_requests.docx) · Word document, 42 KB

**Memo: where FY26 stands, and the six open requests**

| **To**   | Evelyn Matthews, Chief Privacy Officer                       |
|----------|--------------------------------------------------------------|
| **From** | Research and Data Science (RDS-4417) **Copy:** Hannah George |
| **Date** | April 21, 2026 **Internal:** not for the committee packet    |

**The number you gave the committee in January was too low, and FY26 will pass the Board’s limit in June unless we change one setting this week.** With that change the year ends at 3.97 of 4, with room for a useful answer to every request. You would need to:

> • **By Friday, April 24:** approve the change to the daily station file (Section 2) and sign the determination in 4D.
>
> • **By Thursday, May 14, when the packet closes:** give Alexis the policy. Send her the Board item on federal totals (4B) separately, for the first Board agenda she can reach.
>
> • **By Thursday, May 21:** send the Board written notice (4A). The resolution gives 30 days from when you learn of it, so it cannot wait for the May 28 meeting. Making the change does not remove the duty.
>
> • **On May 28:** correct the January figure, answer the Chair’s question and ask for the motion (4C).
>
> • **By June 30:** sign version 2.0. Its 260-day limit on the daily file can only start on July 1, and without it the FY27 schedule does not fit.

#### 1. Where FY26 stands

| **Epsilon (limit 4)**                              | **Reported** | **Counted as the resolution says**                 |
|----------------------------------------------------|--------------|----------------------------------------------------|
| FY26 on January 22                                 | 1.3          | 2.76                                               |
| FY26 today                                         | 2.39         | **3.63**, which is 83% of the allowance            |
| FY26 at year end if nothing changes                |              | **4.12. Over the limit with the June 22 file**     |
| FY26 at year end with this plan, requests included |              | 3.97, or 98% of the allowance                      |
| FY25                                               | 3.3          | 3.47, or 3.68 after the paratransit table (DR-140) |

> • **We charged only the largest day, month and quarter.** The same person can ride on all of them, so they have to be added up. IT-27 section 5.4 was wrong, and the ledger followed it.
>
> • **The daily file changed on September 15.** It went from counting each card once per station to counting every tap, up to four. One person can now move one figure by four, which makes each day four times as costly. It was not re-costed. This is the larger part of the gap.
>
> • **Smaller items.** We charged by release date, not travel date. We left out a file withdrawn in November. A calendar-2025 study belongs to both years.

These totals leave out the exact monthly rail figures we file for the National Transit Database (NTD). No epsilon can be given for an exact figure, and the resolution has no exception for them. See 4B.

#### 2. Standing products through June 30

> • **Daily stations: change now.** From the April 27 file (travel from April 20), count each card once per station per day, at up to four stations, with the same noise. This is the rule we used before September. Jason adds a footnote. If it slips to the May 4 file, the plan still just fits. At May 11 it does not, and a request has to go.
>
> • **Station pairs and equity table: no change.** DR-126 depends on the July 16 equity file keeping its current settings.
>
> • **Nothing else on FY26 travel.** The plan leaves 1.5%. August’s annual-report card count fits with about twice last year’s noise. Another calendar-year station-pair study does not. Modelers can add up the published tables for free.

#### 3. The six requests

[TABLE]

DR-134, DR-137 and DR-140 are new releases, so each needs your approval (IT-27 7.3). The other three use no allowance and can be answered today.

#### 4. What goes to the Board and the committee, with wording

**A. Notice to the Board (required, by May 21)**

[TABLE]

**B. Board item: an exception for federal totals (only the Board can do this)**

| “Resolution R-2024-031 is amended by adding: **8. Federal ridership totals.** Sections 1 and 2 do not apply to the exact monthly totals of rail boardings by mode, for the whole system, that the Authority files with the Federal Transit Administration for the National Transit Database, or to posting those same totals. This exception does not extend to any figure for a station, line, day, hour, fare category or group of riders. The Chief Privacy Officer shall list these totals in each annual certification. This section applies to travel on and after July 1, 2024. All other terms, including the limit in Section 1, are unchanged.” |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

Until the Board votes, I suggest we keep filing. Posting the same totals reveals nothing more than the filing does. Please check both points with General Counsel, and ask whether we also file exact bus or paratransit counts taken from rider records. The ledger shows only rail. If we do, the wording must cover them.

**C. For the committee, May 28**

[TABLE]

**D. Determination to sign now (IT-27 v1.2, sections 2.3 and 9.1)**

| “For all travel since July 1, 2024, releases are charged to the year of travel, every release is added up, withdrawn files still count, and any service and any outside recipient are covered. Where IT-27 version 1.2 (3.1, 5.2, 5.4, 5.5) says otherwise, Resolution R-2024-031 governs.” |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

**On the method.** A newer formula would show lower figures (3.73 in place of 4.12). I kept the one IT-27 names. Switching now would look like moving the goalposts, and the committee should decide that separately. One caution: on the strictest reading, the calendar-2025 regional study could cost FY26 double. That would put year end at 4.08 by our formula and 3.69 by the newer one. It takes a rider with far more than 25 different station pairs, so I have not used it in the totals. The workings are on the Checks sheet.
