# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PG27\_job\_loss\_table\_2027.xlsx

[Open the file](output/PG27_job_loss_table_2027.xlsx) · Excel workbook, 606 KB

**Sheet: LOAD\_INC**

| industry | description | m03\_06 | m07\_12 | m13\_24 | m25\_up |
|---|---|---|---|---|---|
| LH | Leisure and hospitality | 4.673 | 3.506 | 2.87 | 2.405 |
| CO | Construction | 4.116 | 3.013 | 2.413 | 1.974 |
| RT | Retail | 3.081 | 2.255 | 1.806 | 1.477 |
| PB | Professional, staffing, building services | 3.228 | 2.363 | 1.892 | 1.547 |
| TW | Transportation and warehousing | 2.788 | 2.041 | 1.634 | 1.337 |
| FI | Finance, real estate, information | 2.085 | 1.526 | 1.222 | 1 |
| HC | Health care | 0.951 | 0.696 | 0.558 | 0.456 |
| EG | Education and government | 0.73 | 0.535 | 0.428 | 0.35 |
| AG | Agriculture and nurseries | 3.503 | 2.565 | 2.054 | 1.68 |

**Sheet: LOAD\_CONT**

| payment\_no | prob\_payable |
|---|---|
| 1 | 1 |
| 2 | 0.778 |
| 3 | 0.587 |
| 4 | 0.49 |
| 5 | 0.407 |
| 6 | 0.348 |
| 7 | 0.298 |
| 8 | 0.255 |
| 9 | 0.218 |
| 10 | 0.186 |
| 11 | 0.159 |
| 12 | 0.136 |

**Sheet: LOAD\_INC\_DN**

| industry | description | m03\_06 | m07\_12 | m13\_24 | m25\_up |
|---|---|---|---|---|---|
| LH | Leisure and hospitality | 6.992 | 5.211 | 4.243 | 3.533 |
| CO | Construction | 6.279 | 4.597 | 3.681 | 3.011 |
| RT | Retail | 4.7 | 3.44 | 2.755 | 2.253 |
| PB | Professional, staffing, building services | 4.924 | 3.604 | 2.886 | 2.36 |
| TW | Transportation and warehousing | 4.253 | 3.113 | 2.493 | 2.039 |
| FI | Finance, real estate, information | 3.181 | 2.328 | 1.865 | 1.525 |
| HC | Health care | 1.451 | 1.062 | 0.851 | 0.696 |
| EG | Education and government | 1.114 | 0.816 | 0.653 | 0.534 |
| AG | Agriculture and nurseries | 5.344 | 3.912 | 3.133 | 2.562 |

**Sheet: LOAD\_CONT\_DN**

| payment\_no | prob\_payable |
|---|---|
| 1 | 1 |
| 2 | 0.842 |
| 3 | 0.693 |
| 4 | 0.61 |
| 5 | 0.536 |
| 6 | 0.478 |
| 7 | 0.427 |
| 8 | 0.381 |
| 9 | 0.34 |
| 10 | 0.304 |
| 11 | 0.271 |
| 12 | 0.242 |

**Sheet: Notes**

- Table PG-2027, for PG-27 contracts effective 1 January 2027 or later. Built July 2026. Not yet loaded.
- LOAD\_INC: expected job losses that reach the first payment (day 60), per 1,000 covered borrowers in qualifying employment per month, by the borrower's own industry and contract month. Months 1-2 carry no job-loss cover.
- LOAD\_CONT: chance that payment n is made, given that payment 1 was made. Payment 1 falls on day 60, payment 12 on day 390. All industries together.
- LOAD\_INC\_DN and LOAD\_CONT\_DN: the same for the downturn scenario (metro Orlando unemployment at 7.0%).
- Waiting period 60 days, 12 payments.
- Experience January 2022 to December 2025 for job losses, January 2022 to June 2026 for payments. Halvorsen Bay closing (March 2025) left out, with a long-run allowance for closings added back to LH.
- Both 2021 units have changed. LOAD\_INC was per contract on a 30-day wait. It is now per covered borrower on a 60-day wait. Do not compare the two tables cell by cell.
- The four LOAD sheets hold plain values in the 2021 layout: same sheet names, row order, headings and three decimals. They tie to W1, W2 and W3 (see W6\_Checks).
- Sheets after the loader: Board\_Table, Expected\_2027, Assumptions, How\_to\_update, W1 to W6 working, D1 to D3 data.

**Sheet: Board\_Table**

| PaymentGuard 2027 (PG-27): what to expect from 1,000 borrowers |   |   |
|---|---|---|
| 1,000 borrowers in qualifying employment who take PG-27 and stay covered for their first 12 months. Industry mix as in the 2027 plan. |   |   |
|   | Normal scenario | Downturn scenario |
| Metro Orlando unemployment | 3.4% | 7.0% for 18 months or more |
| Borrowers with a job loss that gets to a first payment | 26.1655 | 39.2714 |
| Of those, the number who end up with exactly: |   |   |
| 1 payment | 5.8088 | 6.2049 |
| 2 payments | 4.9976 | 5.8514 |
| 3 payments | 2.5381 | 3.2595 |
| 4 payments | 2.1717 | 2.9061 |
| 5 payments | 1.5438 | 2.2777 |
| 6 payments | 1.3083 | 2.0028 |
| 7 payments | 1.1251 | 1.8065 |
| 8 payments | 0.9681 | 1.6101 |
| 9 payments | 0.8373 | 1.4138 |
| 10 payments | 0.7065 | 1.296 |
| 11 payments | 0.6018 | 1.1389 |
| 12 payments | 3.5585 | 9.5037 |
| Total | 26.1655 | 39.2714 |
| Average payments per job loss | 4.862 | 6.124 |
| Borrowers with no such job loss | 973.835 | 960.729 |
| The job loss falls in contract months 3 to 12. Payments can run into the following year. The first payment is the one due on day 60 and the most for one job loss is 12. |   |   |
| Payments stop when the member is back at work, the loan or cover ends, or the member moves to a disability claim. |   |   |
| Figures are averages. The job-loss count allows for an occasional closing of a large employer. Lines may not add exactly because of rounding. |   |   |

**Sheet: Expected\_2027**

| Expected qualifying job losses in 2027 on PG-27 contracts |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Job losses with a last day worked in 2027 that go on to a first payment. Covered months from Treasury planning file TP-27-03. |   |   |   |   |   |   |   |
| industry | description | covered months 1-2 (no cover) | covered months 3-6 | covered months 7-12 | industry share | expected, normal | expected, downturn |
| LH | Leisure and hospitality | 5565 | 7648 | 3707 | 0.2707 | 48.7358 | 72.792 |
| CO | Construction | 1964 | 2699 | 1309 | 0.0955 | 15.0531 | 22.9645 |
| RT | Retail | 3274 | 4499 | 2181 | 0.1592 | 18.7796 | 28.6479 |
| PB | Professional, staffing, building services | 2619 | 3599 | 1745 | 0.1274 | 15.741 | 24.0105 |
| TW | Transportation and warehousing | 1855 | 2549 | 1236 | 0.0902 | 9.6293 | 14.6886 |
| FI | Finance, real estate, information | 1309 | 1800 | 872 | 0.0637 | 5.0837 | 7.7558 |
| HC | Health care | 2292 | 3149 | 1527 | 0.1115 | 4.0575 | 6.1909 |
| EG | Education and government | 1419 | 1949 | 945 | 0.069 | 1.9283 | 2.9423 |
| AG | Agriculture and nurseries | 262 | 360 | 174 | 0.0127 | 1.7074 | 2.6045 |
| Total |   | 20559 | 28252 | 13696 | 1 | 120.716 | 182.597 |
|   | of which allowance for a single-employer closing |   |   |   |   | 3.5915 | 3.9324 |
| Odds the year comes in well above the expected number |   |   |   |   |   |   |   |
|   |   | 25% or more above | 50% or more above |   |   |   |   |
|   | Job losses needed, against the normal expected number | 151 | 182 |   |   |   |   |
|   | Keith's normal scenario | 0.0609 | 0.0114 |   |   |   |   |
|   | of which without any big closing | 0.0088 | 0 |   |   |   |   |
|   | If Keith's downturn runs all year, against the normal number | 0.9511 | 0.4751 |   |   |   |   |
|   | Downturn against its own expected number: job losses needed | 229 | 274 |   |   |   |   |
|   | Downturn against its own expected number: odds | 0.0388 | 0.002 |   |   |   |   |
| If you want one number that allows for a downturn, choose the chance of one |   |   |   |   |   |   |   |
|   | chance the downturn runs through 2027 | 25% or more above | 50% or more above |   |   |   |   |
|   | 0 | 0.0609 | 0.0114 |   |   |   |   |
|   | 0.1 | 0.15 | 0.0578 |   |   |   |   |
|   | 0.2 | 0.239 | 0.1041 |   |   |   |   |
|   | 0.3 | 0.328 | 0.1505 |   |   |   |   |
| These odds allow for ordinary chance, for the table being set from a limited number of claims, for unemployment averaging half a point off Keith's 3.4%, and for a large employer closing. They take the sales plan as given: if covered months run 10% over plan, expect 10% more job losses. |   |   |   |   |   |   |   |
| Counted by date of job loss. Cover builds up through the year, so about 64% of these job losses will have reached day 60 by December 31, 2027. The rest show up as first payments in early 2028. Late notices will push more of them into 2028. |   |   |   |   |   |   |   |
| A count by date of notice or approval in 2027 will therefore come in well below the expected number, even if the table is right. |   |   |   |   |   |   |   |

**Sheet: Assumptions**

| What was assumed, and what it does to the answer |   |   |   |
|---|---|---|---|
| Ordered by how much each one could move the numbers. |   |   |   |
|   | item | what was done | why, and how much it matters |
| 1 | Size of the downturn | Job losses rise 1.39 times and average payments on the old plan rise 1.27 times at 7.0% unemployment. Every industry and contract month moves by the same ratio. | Read from the program's own years 2011-2019 and 2021-2023 (W3). Treasury's 2.06 on both pieces would give 4.2 times the total payments. This set gives 1.9. In 2020 claims ran 38% above the line, so a sudden downturn could start worse. No history by industry exists to do better. |
| 2 | Claims closed for no continuing proof (NCP) | Split by when they closed. After payment 3, 64% of reviewed members were still without wages. At other points, 12%. Those members are treated as still out for the next four payment dates, then dropped from view. | PG-27 checks wage records itself, so these closings go away. Average payments: 4.3 if every NCP member had been back at work, 4.9 as built, 5.1 if none had. Using the overall 61% at every point would understate payments 4 to 12. |
| 3 | Wage-record checks work on time | A claim is assumed to end at the first due date after the return to work. | Not tested yet. If wage records lag so that each returning member gets one extra payment, average payments go from 4.9 to about 5.6. |
| 4 | 60-day wait | 30-day claims were followed to day 60. 75.6% were still payable then. The same share is used for every industry and contract month. | No industry or contract-month band differs clearly from the average. Payment 1 on PG-27 is the old payment 2. |
| 5 | Halvorsen Bay and other closings | The 153 Halvorsen Bay claims are left out of the rates. An allowance of 0.316 per 1,000 a month goes on every LH cell, from 2 closings in 15.5 years, each reaching about 3.9% of covered LH borrowers. | Adds 3.6 job losses in 2027. To remove it, use W1 sections F and H. Leaving Halvorsen in as if it happened every four years would overstate LH. Leaving it out entirely would ignore something that has happened twice. Calloway is assumed to be all LH. |
| 6 | No trend built in | Rates are flat from 2022 to 2027. | The trend left over after allowing for who is covered is 1.7% a year, with a 95% range of -2.4% to +5.8%. If 1.7% were real, 2027 would be about 5% higher (6 job losses). January-June 2026 is running 7% below the flat rates, within chance. |
| 7 | Normal scenario needs no adjustment | Experience used as it stands. | Keith's 3.4% is also the average from January 2022 to June 2026. Half a point of unemployment moves claims by about 5%. |
| 8 | Rates by industry and contract month | One level per industry times one step per contract-month band. Not 36 separate rates. | Some cells have 4 claims. AG rests on 23 claims and EG on 37: treat those two as good to about 40% and 33% either way. All industries together: about 8% either way. |
| 9 | Loan endings while on claim | Included. A payment is not made if the loan is paid off, the cover ends or the member moves to disability. | About 3% of claims a month. The board table uses the same chances. Read strictly, borrowers who stay covered 12 months cannot have a loan ending inside that time. That would make it about 2% more job losses and 5.1 average payments, not 4.9. |
| 10 | Sixth payment onward | One pooled monthly rate for steps from day 180 to day 390. | Only PG-A pays past 6, so the later steps have 150 to 390 claims each. Day 360 to 390 has never been observed because the old plans stop at day 360. |
| 11 | Late-reported and pending claims | 2025 covered months are scaled for claims not yet approved at June 30, 2026 (99.1% complete for Q3, 96.5% for Q4). Pending claims are not counted. | Small. 2026 is left out of the rates and used only as a check. |
| 12 | Claims from before 2022 | Used only for how long claims last, and only from their first payment in 2022. | The extract holds a 2021 job loss only if it was still being paid in 2022. Counting those from the start would overstate how long claims last. |
| 13 | Time of year | Not built in. | First-quarter job losses run about 11% light (could be chance). PG-27 cover is mostly in the second half, which could add about 3% to 2027. |
| 14 | What counts as a 2027 job loss | Last day worked in 2027, on a PG-27 contract, going on to a first payment, whenever that falls. | About 64% will have reached day 60 by December 31, 2027. |
| 15 | Sales plan | Taken as given: 41,948 covered borrower-months. | The plan's covered months agree with its contract counts at 1.20 covered borrowers a contract and 2.4% leaving a month. Actual figures on recent contracts are 1.20 and 2.3%. |
| 16 | Same member behavior on PG-27 | New buyers and claimants are assumed to act like PG-A and PG-B members. | PG-A and PG-B job-loss rates match once contract month is allowed for, so the last plan change did not shift who buys. A 60-day wait is new to the program. |

**Sheet: How\_to\_update**

| How to update this next year |   |
|---|---|
| 1 | Ask Claims Operations for the same two extracts with a later cut-off, and a fresh NCP file review if the old plans are still running. Keep the payment-date cut in mind: claims from before the window are only partly there. |
| 2 | D1\_Exposure. For each contract, take borrower 1 and borrower 2 (if any) as separate people. Drop anyone whose industry is NC. Cover runs from eff\_date to end\_date inclusive (or the cut-off date). Split each person's days by calendar quarter and by contract month: days 0-59 after eff\_date are … |
| 3 | D2\_Claims. Paste approved claims only, with eff\_date and end\_date looked up from the contracts file. Change the valuation date in the top right corner of that sheet. Columns L-U are formulas: copy them down. |
|   | N: contract-month band on the last day worked.   O: counts toward job-loss rates.   P: first payment number that falls on or after January 1, 2022.   Q: last step whose payment date is on or before the valuation date. |
|   | R: chance the member was really still out of work (NCP only). 1 or 0 if the file was reviewed, otherwise the share from W2 section A.   S: last payment date a still-out member would have reached: 4 further payments, but never past payment 12, the valuation date or the end of the contract.   T: the … |
| 4 | D3\_NCP\_review. Paste the review results. Columns C and D are formulas. |
| 5 | W1 section A: move the dates for the new quarters. Column M of D2 sets the claims used to measure reporting lag: keep it to job losses at least 12 months before the cut-off. Column O sets the study years: use whole years so the seasons balance. |
| 6 | Check for any employer with more than 40 approved claims around one date, under all spellings (Halvorsen Bay appears under several). Set "closing" to 1 for those claims and update W1 section F. |
| 7 | W3: add the new year to the history table if it is free of one-off changes. Change 3.4 and 7 in rows 25 and 26 if Treasury changes the scenarios. |
| 8 | W5: the first two percentages and the covered-borrower row are typed in. The first two come from the standard errors of the W1 fit and from resampling the claims. They shrink slowly, so leaving them is safe for a year. Rebuild the covered-borrower row from the new sales plan. |
| 9 | Copy W1 sections H and I and the yellow columns in W2 and W3 into the four LOAD sheets as values. W6\_Checks should then read OK all the way down. |
| 10 | Once PG-27 has a year of claims, compare them with this table by contract month and payment number before refitting. Look first at how many claims reach payments 4 to 8, which is where the automatic wage check matters most. |
| 11 | Colors: blue is typed in or pasted from a source, black is a formula, yellow is a result used elsewhere. |

**Sheet: W1\_Incidence**

| Working 1. Chance of a qualifying job loss |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Job losses January 2022 to December 2025, counted by last day worked. 30-day basis first, then moved to the 60-day wait. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. How complete is each quarter? (claims still to be reported or decided at 30 June 2026) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Read from the lag between last day worked and approval on claims with job losses from January 2022 to May 2025. Covered months are scaled down by this share so that unreported claims do not make recent quarters look light. Quarters after 2025 are used only as a check. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| quarter |   | month 1 mid | month 2 mid | month 3 mid | share approved by 30 Jun 2026 |   |   |   |   |   |   |   |   |   |
| 2022Q1 |   | 2022-01-15 | 2022-02-15 | 2022-03-15 | 1 |   |   |   |   |   |   |   |   |   |
| 2022Q2 |   | 2022-04-15 | 2022-05-15 | 2022-06-15 | 1 |   |   |   |   |   |   |   |   |   |
| 2022Q3 |   | 2022-07-15 | 2022-08-15 | 2022-09-15 | 1 |   |   |   |   |   |   |   |   |   |
| 2022Q4 |   | 2022-10-15 | 2022-11-15 | 2022-12-15 | 1 |   |   |   |   |   |   |   |   |   |
| 2023Q1 |   | 2023-01-15 | 2023-02-15 | 2023-03-15 | 1 |   |   |   |   |   |   |   |   |   |
| 2023Q2 |   | 2023-04-15 | 2023-05-15 | 2023-06-15 | 1 |   |   |   |   |   |   |   |   |   |
| 2023Q3 |   | 2023-07-15 | 2023-08-15 | 2023-09-15 | 1 |   |   |   |   |   |   |   |   |   |
| 2023Q4 |   | 2023-10-15 | 2023-11-15 | 2023-12-15 | 1 |   |   |   |   |   |   |   |   |   |
| 2024Q1 |   | 2024-01-15 | 2024-02-15 | 2024-03-15 | 1 |   |   |   |   |   |   |   |   |   |
| 2024Q2 |   | 2024-04-15 | 2024-05-15 | 2024-06-15 | 1 |   |   |   |   |   |   |   |   |   |
| 2024Q3 |   | 2024-07-15 | 2024-08-15 | 2024-09-15 | 1 |   |   |   |   |   |   |   |   |   |
| 2024Q4 |   | 2024-10-15 | 2024-11-15 | 2024-12-15 | 1 |   |   |   |   |   |   |   |   |   |
| 2025Q1 |   | 2025-01-15 | 2025-02-15 | 2025-03-15 | 1 |   |   |   |   |   |   |   |   |   |
| 2025Q2 |   | 2025-04-15 | 2025-05-15 | 2025-06-15 | 1 |   |   |   |   |   |   |   |   |   |
| 2025Q3 |   | 2025-07-15 | 2025-08-15 | 2025-09-15 | 0.9909 |   |   |   |   |   |   |   |   |   |
| 2025Q4 |   | 2025-10-15 | 2025-11-15 | 2025-12-15 | 0.9655 |   |   |   |   |   |   |   |   |   |
| 2026Q1 |   | 2026-01-15 | 2026-02-15 | 2026-03-15 | 0.8467 |   |   |   |   |   |   |   |   |   |
| 2026Q2 |   | 2026-04-15 | 2026-05-15 | 2026-06-15 | 0.2237 |   |   |   |   |   |   |   |   |   |
| B. Approved claims (closing left out) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| industry | description | m03\_06 | m07\_12 | m13\_24 | m25\_up | total |   |   |   |   |   |   |   |   |
| LH | Leisure and hospitality | 149 | 109 | 117 | 155 | 530 |   |   |   |   |   |   |   |   |
| CO | Construction | 56 | 45 | 44 | 56 | 201 |   |   |   |   |   |   |   |   |
| RT | Retail | 63 | 64 | 60 | 70 | 257 |   |   |   |   |   |   |   |   |
| PB | Professional, staffing, building services | 73 | 49 | 55 | 57 | 234 |   |   |   |   |   |   |   |   |
| TW | Transportation and warehousing | 34 | 33 | 35 | 43 | 145 |   |   |   |   |   |   |   |   |
| FI | Finance, real estate, information | 16 | 21 | 14 | 44 | 95 |   |   |   |   |   |   |   |   |
| HC | Health care | 14 | 18 | 15 | 24 | 71 |   |   |   |   |   |   |   |   |
| EG | Education and government | 6 | 9 | 9 | 13 | 37 |   |   |   |   |   |   |   |   |
| AG | Agriculture and nurseries | 9 | 4 | 5 | 5 | 23 |   |   |   |   |   |   |   |   |
| Total |   | 420 | 352 | 354 | 467 | 1593 |   |   |   |   |   |   |   |   |
| C. Covered months, adjusted for late reporting |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| industry | description | m03\_06 | m07\_12 | m13\_24 | m25\_up | total |   |   |   |   |   |   |   |   |
| LH | Leisure and hospitality | 26308.8 | 29086.9 | 34141.8 | 50854.1 | 140392 |   |   |   |   |   |   |   |   |
| CO | Construction | 9968.42 | 11357.4 | 13723 | 22108.4 | 57157.2 |   |   |   |   |   |   |   |   |
| RT | Retail | 16751 | 19298.4 | 24387.9 | 37356.5 | 97793.8 |   |   |   |   |   |   |   |   |
| PB | Professional, staffing, building services | 13733.7 | 16003.9 | 21087.4 | 35493.9 | 86318.9 |   |   |   |   |   |   |   |   |
| TW | Transportation and warehousing | 9781.32 | 11378.9 | 15063.3 | 25850 | 62073.4 |   |   |   |   |   |   |   |   |
| FI | Finance, real estate, information | 7579.78 | 9443.59 | 13446.1 | 25201.7 | 55671.2 |   |   |   |   |   |   |   |   |
| HC | Health care | 13081.6 | 15696.6 | 22110.1 | 39453.3 | 90341.5 |   |   |   |   |   |   |   |   |
| EG | Education and government | 8334.6 | 10277 | 14821.7 | 28702.4 | 62135.7 |   |   |   |   |   |   |   |   |
| AG | Agriculture and nurseries | 1265.32 | 1488.2 | 1807.05 | 3234.88 | 7795.45 |   |   |   |   |   |   |   |   |
| Total |   | 106805 | 124031 | 160588 | 268255 | 659679 |   |   |   |   |   |   |   |   |
| D. Fit: rate = industry level x contract-month step. Each pass matches the claim totals by industry, then by band. Settles in a few passes. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| pass |   | m03\_06 | m07\_12 | m13\_24 | m25\_up | LH | CO | RT | PB | TW | FI | HC | EG | AG |
| start |   | 1 | 1 | 1 | 1 |   |   |   |   |   |   |   |   |   |
| 1 |   | 1.5533 | 1.1377 | 0.9122 | 0.747 | 3.7752 | 3.5166 | 2.628 | 2.7109 | 2.3359 | 1.7064 | 0.7859 | 0.5955 | 2.9504 |
| 2 |   | 1.5555 | 1.1387 | 0.9119 | 0.7458 | 3.7039 | 3.4993 | 2.619 | 2.7435 | 2.3696 | 1.7721 | 0.8085 | 0.6208 | 2.9779 |
| 3 |   | 1.5555 | 1.1387 | 0.9119 | 0.7458 | 3.7036 | 3.4993 | 2.619 | 2.7437 | 2.3698 | 1.7724 | 0.8086 | 0.6209 | 2.978 |
| 4 |   | 1.5555 | 1.1387 | 0.9119 | 0.7458 | 3.7036 | 3.4993 | 2.619 | 2.7437 | 2.3698 | 1.7724 | 0.8086 | 0.6209 | 2.978 |
| 5 |   | 1.5555 | 1.1387 | 0.9119 | 0.7458 | 3.7036 | 3.4993 | 2.619 | 2.7437 | 2.3698 | 1.7724 | 0.8086 | 0.6209 | 2.978 |
| 6 |   | 1.5555 | 1.1387 | 0.9119 | 0.7458 | 3.7036 | 3.4993 | 2.619 | 2.7437 | 2.3698 | 1.7724 | 0.8086 | 0.6209 | 2.978 |
| 7 |   | 1.5555 | 1.1387 | 0.9119 | 0.7458 | 3.7036 | 3.4993 | 2.619 | 2.7437 | 2.3698 | 1.7724 | 0.8086 | 0.6209 | 2.978 |
| 8 |   | 1.5555 | 1.1387 | 0.9119 | 0.7458 | 3.7036 | 3.4993 | 2.619 | 2.7437 | 2.3698 | 1.7724 | 0.8086 | 0.6209 | 2.978 |
| E. Fitted monthly rate per 1,000, 30-day wait, closing left out |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| industry | description | m03\_06 | m07\_12 | m13\_24 | m25\_up | claims | expected | claims / expected |   |   |   |   |   |   |

… (62 more rows in the original file)

**Sheet: W2\_Continuance**

| Working 2. How long claims last |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Claims followed payment by payment from January 2022. The table in D is what goes to the loader. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Claims closed for no continuing proof (NCP): were the members really back at work? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| payments made | files reviewed | back at work | no wages | share still out | all NCP closings |   |   |   |   |   |   |   |   |   |
| 3 | 73 | 26 | 47 | 0.6438 | 150 |   |   |   |   |   |   |   |   |   |
| any other | 67 | 59 | 8 | 0.1194 | 135 |   |   |   |   |   |   |   |   |   |
| total | 140 | 85 | 55 | 0.3929 | 285 |   |   |   |   |   |   |   |   |   |
| The closings bunch right after the third payment, when state benefit statements stop and the member has to switch to a different form. Two in three of those members had no wages. PG-27 checks wage records itself, so these closings will not happen. The "no wages" group had none for 90 days after … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| B. Step by step: of claims seen at payment n, how many reach payment n+1? (closing left out) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| step from payment | to payment | reached next payment | NCP members still out at next payment | back at work: told us | back at work: NCP | loan or cover ended | moved to disability | seen at this step | chance back at work | chance loan ended or disability | if every NCP were back at work | if no NCP were back at work | loan/DIS chance, all-back case | loan/DIS chance, none-back case |
| 1 | 2 | 1347 | 3.6716 | 376 | 16.3284 | 36 | 7 | 1786 | 0.2197 | 0.0241 | 0.2217 | 0.2129 | 0.0241 | 0.0243 |
| 2 | 3 | 1046 | 5.2239 | 240 | 27.3284 | 29 | 4 | 1351.55 | 0.1978 | 0.0244 | 0.1996 | 0.182 | 0.0245 | 0.025 |
| 3 | 4 | 701 | 95.8168 | 168 | 50.2877 | 37 | 3 | 1055.1 | 0.2069 | 0.0379 | 0.2943 | 0.1848 | 0.0381 | 0.044 |
| 4 | 5 | 573 | 96.1262 | 99 | 14.0448 | 18.7632 | 1 | 801.934 | 0.141 | 0.0246 | 0.1641 | 0.1435 | 0.0255 | 0.0261 |
| 5 | 6 | 458 | 87.1654 | 77 | 18.0896 | 15.9315 | 0 | 656.187 | 0.1449 | 0.0243 | 0.1725 | 0.1408 | 0.0211 | 0.0219 |
| 6 | 7 | 256 | 83.6348 | 31 | 11.5224 | 5 | 2 | 389.157 | 0.1093 | 0.018 | 0.1405 | 0.1054 | 0.0229 | 0.0238 |
| 7 | 8 | 222 | 4.8657 | 24 | 6.7612 | 9.2388 | 2 | 268.866 | 0.1144 | 0.0418 | 0.1179 | 0.0938 | 0.038 | 0.0391 |
| 8 | 9 | 189 | 2.791 | 27 | 5 | 4.2388 | 1 | 229.03 | 0.1397 | 0.0229 | 0.1416 | 0.1222 | 0.0221 | 0.0226 |
| 9 | 10 | 166 | 2.9552 | 12 | 3.6418 | 8 | 1 | 193.597 | 0.0808 | 0.0465 | 0.0933 | 0.0642 | 0.0466 | 0.0481 |
| 10 | 11 | 145 | 2.7164 | 19 | 3.7612 | 6 | 0 | 176.478 | 0.129 | 0.034 | 0.1322 | 0.1118 | 0.0345 | 0.0353 |
| 11 | 12 | 129 | 2.597 | 13 | 3.7612 | 4.1194 | 1 | 153.478 | 0.1092 | 0.0334 | 0.1126 | 0.0884 | 0.0331 | 0.034 |
| Steps 6 and later are pooled in section C because each has fewer than 400 claims, and only PG-A pays past 6. A step counts only if its payment date fell on or before 30 June 2026. Claims from before 2022 join at their first payment in 2022, not before, because the extract holds only the ones that … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| C. Chances used and D. the payment table |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| step (days out of work) | from day | to day | chance back at work | chance loan ended or disability | chance still payable at end of step | all-NCP-back: back at work | all-NCP-back: loan/DIS | no-NCP-back: back at work | no-NCP-back: loan/DIS | share of day-30 claims still payable | PG-27 payment no. | LOAD\_CONT (normal) | if all NCP back at work | if none back at work |
| 1 | 30 | 60 | 0.2197 | 0.0241 | 0.7563 | 0.2217 | 0.0241 | 0.2129 | 0.0243 | 0.7563 | 1 | 1 | 1 | 1 |
| 2 | 60 | 90 | 0.1978 | 0.0244 | 0.7778 | 0.1996 | 0.0245 | 0.182 | 0.025 | 0.5882 | 2 | 0.778 | 0.776 | 0.793 |
| 3 | 90 | 120 | 0.2069 | 0.0379 | 0.7552 | 0.2943 | 0.0381 | 0.1848 | 0.044 | 0.4442 | 3 | 0.587 | 0.518 | 0.6116 |
| 4 | 120 | 150 | 0.141 | 0.0246 | 0.8344 | 0.1641 | 0.0255 | 0.1435 | 0.0261 | 0.3706 | 4 | 0.49 | 0.4199 | 0.5079 |
| 5 | 150 | 180 | 0.1449 | 0.0243 | 0.8308 | 0.1725 | 0.0211 | 0.1408 | 0.0219 | 0.3079 | 5 | 0.407 | 0.3386 | 0.4252 |
| 6 | 180 | 210 | 0.1137 | 0.0309 | 0.8553 | 0.1258 | 0.0315 | 0.0992 | 0.0324 | 0.2634 | 6 | 0.348 | 0.2853 | 0.3693 |
| 7 | 210 | 240 | 0.1137 | 0.0309 | 0.8553 | 0.1258 | 0.0315 | 0.0992 | 0.0324 | 0.2253 | 7 | 0.298 | 0.2404 | 0.3207 |
| 8 | 240 | 270 | 0.1137 | 0.0309 | 0.8553 | 0.1258 | 0.0315 | 0.0992 | 0.0324 | 0.1927 | 8 | 0.255 | 0.2026 | 0.2785 |
| 9 | 270 | 300 | 0.1137 | 0.0309 | 0.8553 | 0.1258 | 0.0315 | 0.0992 | 0.0324 | 0.1648 | 9 | 0.218 | 0.1708 | 0.2418 |
| 10 | 300 | 330 | 0.1137 | 0.0309 | 0.8553 | 0.1258 | 0.0315 | 0.0992 | 0.0324 | 0.141 | 10 | 0.186 | 0.1439 | 0.21 |
| 11 | 330 | 360 | 0.1137 | 0.0309 | 0.8553 | 0.1258 | 0.0315 | 0.0992 | 0.0324 | 0.1206 | 11 | 0.159 | 0.1213 | 0.1823 |
| 12 | 360 | 390 | 0.1137 | 0.0309 | 0.8553 | 0.1258 | 0.0315 | 0.0992 | 0.0324 | 0.1031 | 12 | 0.136 | 0.1022 | 0.1583 |
| Average payments per claim |   |   |   |   |   |   |   |   |   |   |   | 4.862 | 4.3189 | 5.0986 |
| PG-27 payment 1 falls on day 60, which is the old payment 2, so the table starts from claims still payable on day 60. The 12th PG-27 payment falls on day 390. The old plans stop at day 360, so the last step (day 360 to 390) uses the pooled rate from the steps before it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: W3\_Downturn**

| Working 3. The downturn set |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| What the program itself saw when unemployment was higher. Source: PaymentGuard\_history\_2011-2025.pdf |   |   |   |   |   |   |   |   |
| year | note | covered borrowers | approved claims | closing claims removed | claims per 1,000 | unemployment | average payments per closed claim | used in the line? |
| 2011 |   | 7900 | 344 | 0 | 43.5443 | 10 | 6.4 | yes |
| 2012 | Calloway Grand closing removed | 8300 | 374 | 57 | 38.1928 | 8.5 | 6 | yes |
| 2013 |   | 8900 | 304 | 0 | 34.1573 | 7 | 5.6 | yes |
| 2014 |   | 9600 | 321 | 0 | 33.4375 | 6 | 5.4 | yes |
| 2015 |   | 10500 | 319 | 0 | 30.381 | 5 | 5 | yes |
| 2016 |   | 11400 | 314 | 0 | 27.5439 | 4.5 | 4.7 | yes |
| 2017 |   | 12300 | 342 | 0 | 27.8049 | 4 | 4.6 | yes |
| 2018 |   | 13050 | 323 | 0 | 24.751 | 3.5 | 4.3 | yes |
| 2019 |   | 13700 | 324 | 0 | 23.6496 | 3 | 4.1 | yes |
| 2021 |   | 14050 | 426 | 0 | 30.3203 | 5 | 5 | yes |
| 2022 |   | 13780 | 362 | 0 | 26.27 | 3.5 | 4.4 | yes |
| 2023 |   | 12180 | 276 | 0 | 22.6601 | 3 | 4.2 | yes |
| 2020 |   | 14100 | 871 | 0 | 61.773 | 10.5 | 3.1 | no: short shutdown, most called back |
| 2024 |   | 14000 | 353 | 0 | 25.2143 | 3.5 | 4.3 | no: PG-B mix and 6-payment cap |
| 2025 | Halvorsen Bay closing removed | 20140 | 688 | 153 | 26.5641 | 3.5 | 3.6 | no: PG-B mix and 6-payment cap |
|   |   | claims per 1,000 | average payments |   |   |   |   |   |
|   | Slope per point of unemployment | 2.7465 | 0.3271 | The covered borrowers, claims and payments here are all on the old 30-day wait. Curved lines in place of straight ones give 1.36 to 1.43 for claims and 1.26 to 1.30 for payments. |   |   |   |   |
|   | Level at zero | 15.8071 | 3.2575 |   |   |   |   |   |
|   | Fit (R squared) | 0.9787 | 0.9819 |   |   |   |   |   |
|   | At 3.4% (Keith, normal) | 25.1451 | 4.3698 |   |   |   |   |   |
|   | At 7.0% (Keith, downturn) | 35.0324 | 5.5475 |   |   |   |   |   |
|   | Actual 2013, the one year at 7.0% | 34.1573 | 5.6 |   |   |   |   |   |
|   | Downturn / normal | 1.3932 | 1.2695 |   |   |   |   |   |
| Longer claims: slow every return-to-work chance by one factor until the OLD plan's average payments rise by the ratio in D28 |   |   |   |   |   |   |   |   |
| The old average was held down by the 12-payment stop and by the NCP closings, so the ratio cannot be applied straight to payment counts. The search below finds the factor; loan endings and NCP closings are held at today's rates. |   |   |   |   |   |   |   |   |
| try |   | factor | old-plan average payments | ratio to normal |   |   |   |   |
| normal |   | 1 | 4.1802 | 1 |   |   |   |   |
| 1 |   | 0.6 | 5.6127 | 1.3427 |   |   |   |   |
| 2 |   | 0.6854 | 5.2581 | 1.2579 |   |   |   |   |
| 3 |   | 0.6736 | 5.3051 | 1.2691 |   |   |   |   |
| 4 |   | 0.6732 | 5.3069 | 1.2695 |   |   |   |   |
| 5 |   | 0.6732 | 5.3069 | 1.2695 |   |   |   |   |
| 6 |   | 0.6732 | 5.3069 | 1.2695 |   |   |   |   |
|   | Factor on return-to-work chances | 0.6732 |   |   |   |   |   |   |
| step |   | still payable, share of day-30 claims | PG-27 payment no. | LOAD\_CONT\_DN | LOAD\_CONT (normal) |   |   |   |
| 1 |   | 0.828 | 1 | 1 | 1 |   |   |   |
| 2 |   | 0.6976 | 2 | 0.842 | 0.778 |   |   |   |
| 3 |   | 0.574 | 3 | 0.693 | 0.587 |   |   |   |
| 4 |   | 0.5053 | 4 | 0.61 | 0.49 |   |   |   |
| 5 |   | 0.4438 | 5 | 0.536 | 0.407 |   |   |   |
| 6 |   | 0.3961 | 6 | 0.478 | 0.348 |   |   |   |
| 7 |   | 0.3535 | 7 | 0.427 | 0.298 |   |   |   |
| 8 |   | 0.3155 | 8 | 0.381 | 0.255 |   |   |   |
| 9 |   | 0.2816 | 9 | 0.34 | 0.218 |   |   |   |
| 10 |   | 0.2513 | 10 | 0.304 | 0.186 |   |   |   |
| 11 |   | 0.2243 | 11 | 0.271 | 0.159 |   |   |   |
| 12 |   | 0.2002 | 12 | 0.242 | 0.136 |   |   |   |
|   | Average payments per claim |   |   | 6.124 | 4.862 |   |   |   |
| Compared with putting 7.0 / 3.4 = 2.06 through both pieces |   |   |   |   |   |   |   |   |
|   |   | this table | 2.06 on both | history at 7.0% (2013), old plan | 2.06 on both, old plan |   |   |   |
|   | Qualifying job losses, times normal | 1.5126 | 2.0588 |   |   |   |   |   |
|   | Payments per claim, times normal | 1.2596 | 2.0588 |   |   |   |   |   |
|   | Total payments, times normal | 1.9052 | 4.2388 |   |   |   |   |   |
|   | Old plan: claims per 1,000 at 7.0% |   |   | 34.1573 | 51.7693 |   |   |   |
|   | Old plan: average payments at 7.0% |   |   | 5.6 | 8.9966 |   |   |   |
|   | 2020 claims per 1,000 against the line at 10.5% | 61.773 | 44.645 | 0.3836 |   |   |   |   |
| Limits. Every high-unemployment year on the line came while unemployment was falling. The only year it rose sharply, 2020, ran well above the line. A downturn that opens with a burst of layoffs could do the same in its first year. If NCP closings were rarer when unemployment was high (state … |   |   |   |   |   |   |   |   |

… (6 more sheets in the original file: W4\_Trend, W5\_Odds, W6\_Checks, D1\_Exposure, D2\_Claims, D3\_NCP\_review)

## PG27\_job\_loss\_table\_memo.docx

[Open the file](output/PG27_job_loss_table_memo.docx) · Word document, 76 KB

**MEMO**

**To:** Kenneth Watkins, Chief Financial Officer

**From:** Member Protection Analytics

**Copy:** Laura Wheeler; Keith Diaz, Treasury

**Date:** July 28, 2026

**Subject:** The new job-loss table for PaymentGuard 2027 (PG-27)

**In a normal year, about 26 of every 1,000 borrowers who take PG-27 and stay covered for 12 months will lose a job and get at least one payment.** They average just under five payments each. In Treasury's downturn it is about 39 of every 1,000, averaging just over six.

**On the 2027 sales plan, we expect about 121 of these job losses.** There is about a 6% chance of 25% or more above that (151 or more), and about a 1% chance of 50% or more above (182 or more).

**The climb in claims since 2024 is not a sign that members are losing jobs more often.** The number of claims will probably keep rising in 2027, more slowly, because we cover more people. The rate per borrower should ease.

**The normal set is good to about 8% either way on the number of job losses.** The downturn set is a reasonable estimate, not a worst case.

##### What the table says

Out of 1,000 borrowers, by exactly how many payments each job loss ends up with (percentages are metro Orlando unemployment):

[TABLE]

Industry matters a great deal. First-year job losses per 1,000 covered borrowers:

| **Industry**                              | **Normal** | **Downturn** |
|-------------------------------------------|------------|--------------|
| Leisure and hospitality                   | 39         | 58           |
| Construction                              | 34         | 51           |
| Agriculture, nurseries                    | 29         | 44           |
| Professional, staffing, building services | 27         | 41           |
| Retail                                    | 26         | 39           |
| Transportation, warehousing               | 23         | 35           |
| Finance, real estate, information         | 17         | 26           |
| Health care                               | 8          | 12           |
| Education, government                     | 6          | 9            |

Contract age matters too. The monthly chance of a job loss in months 3 to 6 is about twice what it is after two years. Every PG-27 contract will be in its first year in 2027. The 2021 table used one rate for all ages and has predicted about 16% too few claims since 2022, before counting the Halvorsen Bay closing.

PG-27 waits 60 days before the first payment, not 30. About one in four of today's claims ends in that second month, so those never become PG-27 claims. Working the other way, PG-27 pays up to 12 times (PG-B stops at 6) and checks wage records itself, so claims will no longer close because a form did not arrive.

##### Will the climb in claims carry on into 2027?

**The risk is not climbing.** Approved claims went from 276 in 2023 to 353 in 2024 and 688 in 2025. Known causes account for all of the rise from 2023 to 2025:

(picture)

*Approved job-loss claims by year of notice*

We cover 65% more people than in 2023. More of them are in their first two contract years, and more work in hotels and restaurants. Halvorsen Bay added 153 claims from one month of layoffs. Once those are allowed for, the 2022 to 2025 claims fit one unchanging set of rates, and the first half of 2026 is running 7% below it, within chance.

**The number of claims should still grow, more slowly.** With no big closing and the same rates, we project roughly these totals for the whole program, by date of job loss:

|                             | **2025**  | **2026**  | **2027**  |
|-----------------------------|-----------|-----------|-----------|
| Claims, all plans           | about 605 | about 740 | about 800 |
| Per 1,000 covered borrowers | 30        | 29        | 28        |

The 2027 figure includes PG-27. It assumes sales hold at this year's pace until December and then follow the plan. The table has no upward trend built in. The data cannot rule out a small one: our best reading is 1.7% a year, and the plausible range runs from a 2% fall to a 6% rise. At 1.7%, PG-27 would see about six more job losses in 2027.

##### How the downturn set was built

Treasury's working assumption was to multiply both claims and time on claim by 2.06 (7.0% over 3.4%). Our own history does not support that. In 2013, when unemployment averaged 7.0%, we had 34 claims per 1,000 borrowers and 5.6 payments per claim. The 2.06 method would have predicted about 52 and 9.0.

We used the program's results for 2011 to 2023, leaving out 2020 and the Calloway Grand closing. They line up closely with unemployment. Going from 3.4% to 7.0% raises claims by about 39% and average payments by about 27%. We then carried that into PG-27's terms. More people are still out of work at day 60 in a downturn, so PG-27 job losses rise about 51%. Payments per job loss rise about 26%. **Total payments come to 1.9 times normal. The 2.06 method would give 4.2 times.** We recommend this set in place of the 2.06 for PaymentGuard.

**Its weak spot is the start of a downturn.** Every high-unemployment year we used came while unemployment was falling. In 2020, when it jumped, claims ran 38% above what the same pattern predicts. That was a shutdown, but a downturn that opens with heavy layoffs could also start worse than this table. We also had to assume every industry rises by the same proportion.

##### How far you can trust it

- **Number of job losses: good.** It rests on 1,593 claims, and our counts match the Supervisory Committee report for every year from 2022 to 2025. Agriculture (23 claims) and education and government (37) are much less certain, about 40% and 33% either way.

- **How long payments run: fair.** When a claim closed because proof stopped arriving, we could not always tell whether the member was back at work. A review of 140 files showed that most who stopped after the third payment were not. Depending on how those are read, the average is 4.3 to 5.1 payments. We use 4.9.

- **The new wage check: untested.** We assume it catches a return to work by the next due date. If wage records lag so that each returning member gets one extra payment, the average goes from 4.9 to about 5.6.

- **Another big closing: the main reason a normal year could go badly wrong.** There have been two in 15 and a half years, both hotels. We took Halvorsen Bay out of the rates and added a small allowance for hospitality instead, worth about four job losses in 2027. Without a big closing, the chance of running 25% over is about 1%, not 6%.

- **The odds assume Treasury's normal scenario and the sales plan hold.** If the downturn ran all year, the chance of 151 or more would be about 95%. If sales run 10% over plan, expect about 10% more job losses.

One caution on tracking. The 121 counts job losses that happen in 2027. Only about two-thirds will have reached day 60 by December 31, so a year-end count of claims will look low even if the table is right. The workbook has the full table, every assumption and the working.
