# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LedgerPath\_DR-4\_deposit\_rate\_import\_PSB.xlsx

[Open the file](inputs/LedgerPath_DR-4_deposit_rate_import_PSB.xlsx) · Excel workbook, 9 KB

**Sheet: Instructions**

- LedgerPath ALM - Deposit rate assumption import (form DR-4)
- Client: Pensaukee State Bank (PSB)     Model owner at Voyageur: Logan Watson
- How the model uses each line
- BETA method.  Rate(t) = max\[ FLOOR , Rate(t-1) + S \], where S is the average of b x dD over the PHASE\_MO months t-LAG\_MO, t-LAG\_MO-1, ... , t-LAG\_MO-PHASE\_MO+1.  dD(s) = D(s) - D(s-1) is the monthly change in the driver. b = BETA\_UP when dD is positive and BETA\_DN when it is negative.
- So a move in the driver starts to show LAG\_MO months later and is fully in after PHASE\_MO months, in equal steps. LAG\_MO 0 and PHASE\_MO 1 puts all of it in the same month. The run starts from the latest actual rate on file.
- INDEX method.  Rate(t) = max\[ FLOOR , MULT x D(t-LAG\_MO) + SPREAD \].
- Fields
- METHOD: BETA or INDEX
- DRIVER: one per product - EFFR (effective fed funds, monthly average), PRIME (month-end), UST3M or UST1Y (Treasury constant maturity, monthly average)
- BETA\_UP, BETA\_DN: decimals, two places, 0.00 to 1.50. BETA only. Enter the same number twice for a symmetric beta.
- LAG\_MO: whole months, 0 to 12.   PHASE\_MO: whole months, 1 to 12, BETA only.
- MULT: decimal, two places.   SPREAD: percentage points, may be negative. INDEX only.
- FLOOR: percent, two places.
- DOC\_REF: section of the specification that supports the line.
- Leave fields that do not apply to the method blank. Do not add columns or change product codes.
- CD12 is the posted 12-month offering rate, averaged over the days of the month. It prices new and renewing CDs only; CDs on the books run off at their contract rates from the account file. The 6- and 24-month rates are set in the model as spreads to CD12.
- All other products are the average rate paid for the month, annualized on actual/365.

**Sheet: Current**

| Assumptions in the model at 1/31/2026 (carried since set-up, 2016) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PROD\_CD | PROD\_DESC | METHOD | DRIVER | BETA\_UP | BETA\_DN | LAG\_MO | PHASE\_MO | MULT | SPREAD | FLOOR | DOC\_REF |
| NOW | Interest checking | BETA | PRIME | 0.25 | 0.25 | 0 | 1 |   |   | 0 | none |
| SAV | Statement savings | BETA | PRIME | 0.25 | 0.25 | 0 | 1 |   |   | 0 | none |
| MMKT | Shoreline money market | BETA | PRIME | 0.25 | 0.25 | 0 | 1 |   |   | 0 | none |
| PUBF | Public funds money market | BETA | PRIME | 0.25 | 0.25 | 0 | 1 |   |   | 0 | none |
| CD12 | 12-month CD, new volume | BETA | PRIME | 0.25 | 0.25 | 0 | 1 |   |   | 0 | none |

**Sheet: Import**

| Import sheet - one line per product |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PROD\_CD | PROD\_DESC | METHOD | DRIVER | BETA\_UP | BETA\_DN | LAG\_MO | PHASE\_MO | MULT | SPREAD | FLOOR | DOC\_REF |
| NOW | Interest checking |   |   |   |   |   |   |   |   |   |   |
| SAV | Statement savings |   |   |   |   |   |   |   |   |   |   |
| MMKT | Shoreline money market |   |   |   |   |   |   |   |   |   |   |
| PUBF | Public funds money market |   |   |   |   |   |   |   |   |   |   |
| CD12 | 12-month CD, new volume |   |   |   |   |   |   |   |   |   |   |

## PSB\_CD\_rate\_sheet\_log.xlsx

[Open the file](inputs/PSB_CD_rate_sheet_log.xlsx) · Excel workbook, 7 KB

**Sheet: CD rate changes**

| Pensaukee State Bank - Retail CD offering rates (posted, %) |   |   |   |
|---|---|---|---|
| One line per change. A rate stays in force until the next line. |   |   |   |
| Last change shown is still posted as of 1/31/2026. \$1,000 minimum. |   |   |   |
| Effective | 6-month | 12-month | 24-month |
| 2017-09-06 | 1.05 | 1.25 | 1.35 |
| 2017-10-04 | 1.1 | 1.3 | 1.4 |
| 2017-11-08 | 1.15 | 1.4 | 1.5 |
| 2017-12-06 | 1.25 | 1.5 | 1.6 |
| 2018-01-03 | 1.35 | 1.6 | 1.7 |
| 2018-02-07 | 1.4 | 1.7 | 1.8 |
| 2018-03-07 | 1.5 | 1.8 | 1.85 |
| 2018-04-04 | 1.6 | 1.9 | 1.95 |
| 2018-05-02 | 1.65 | 1.95 | 2 |
| 2018-06-06 | 1.75 | 2.05 | 2.1 |
| 2018-07-04 | 1.75 | 2.1 | 2.15 |
| 2018-09-05 | 1.8 | 2.15 | 2.2 |
| 2018-10-03 | 1.95 | 2.3 | 2.35 |
| 2018-12-05 | 2.05 | 2.4 | 2.45 |
| 2019-01-02 | 2 | 2.35 | 2.4 |
| 2019-02-06 | 1.95 | 2.25 | 2.3 |
| 2019-04-03 | 1.95 | 2.2 | 2.25 |
| 2019-05-08 | 1.85 | 2.1 | 2.15 |
| 2019-06-05 | 1.8 | 2.05 | 2.1 |
| 2019-07-03 | 1.65 | 1.8 | 1.85 |
| 2019-09-04 | 1.5 | 1.65 | 1.75 |
| 2019-11-06 | 1.35 | 1.5 | 1.6 |
| 2020-01-08 | 1.3 | 1.45 | 1.55 |
| 2020-03-04 | 1.15 | 1.3 | 1.4 |
| 2020-04-08 | 0.45 | 0.5 | 0.65 |
| 2020-05-06 | 0.3 | 0.35 | 0.55 |
| 2020-09-02 | 0.25 | 0.3 | 0.5 |
| 2020-11-04 | 0.3 | 0.35 | 0.55 |
| 2020-12-02 | 0.25 | 0.3 | 0.5 |
| 2021-12-08 | 0.3 | 0.35 | 0.55 |
| 2022-01-05 | 0.35 | 0.45 | 0.6 |
| 2022-02-02 | 0.55 | 0.7 | 0.85 |
| 2022-03-02 | 0.75 | 1 | 1.15 |
| 2022-04-06 | 1 | 1.35 | 1.45 |
| 2022-05-04 | 1.3 | 1.7 | 1.8 |
| 2022-06-08 | 1.45 | 1.85 | 1.9 |
| 2022-07-06 | 1.85 | 2.3 | 2.35 |
| 2022-08-03 | 2.15 | 2.6 | 2.6 |
| 2022-09-07 | 2.35 | 2.8 | 2.8 |
| 2022-10-05 | 2.75 | 3.3 | 3.25 |
| 2022-11-02 | 3.2 | 3.75 | 3.7 |
| 2022-12-07 | 3.4 | 3.95 | 3.85 |
| 2023-03-08 | 3.6 | 4.15 | 4.05 |
| 2023-04-05 | 3.55 | 4 | 3.9 |
| 2023-06-07 | 3.75 | 4.15 | 4.05 |
| 2023-07-05 | 3.9 | 4.4 | 4.3 |
| 2023-08-02 | 4 | 4.5 | 4.4 |
| 2023-10-04 | 4.05 | 4.55 | 4.45 |
| 2023-12-06 | 3.95 | 4.45 | 4.35 |
| 2024-01-03 | 3.8 | 4.2 | 4.1 |
| 2024-02-07 | 3.75 | 4.1 | 4 |
| 2024-04-03 | 3.8 | 4.2 | 4.1 |
| 2024-05-08 | 3.85 | 4.3 | 4.2 |
| 2024-08-07 | 3.7 | 4.1 | 4 |
| 2024-09-04 | 3.45 | 3.75 | 3.7 |
| 2024-10-02 | 3.15 | 3.4 | 3.35 |

… (10 more rows in the original file)

## PSB\_NMD\_monthly\_Oct2017-Jan2026.csv

[Open the file](inputs/PSB_NMD_monthly_Oct2017-Jan2026.csv) · CSV table, 28 KB

| PERIOD | PROD\_CD | PROD\_DESC | ACCT\_CNT | AVG\_LEDGER\_BAL | INT\_EXP | DAYS |
|---|---|---|---|---|---|---|
| 2017-10 | NOW | INTEREST CHECKING | 5485 | 61182277.82 | 5914.09 | 31 |
| 2017-10 | SAV | STATEMENT SAVINGS | 9122 | 74606417.73 | 11299.25 | 31 |
| 2017-10 | MMKT | REGULAR MONEY MKT | 1464 | 57869606.24 | 16482.08 | 31 |
| 2017-10 | PUBF | PUBLIC FUNDS MM | 41 | 23959325.51 | 9006.56 | 31 |
| 2017-10 | CLUB | HOLIDAY CLUB | 905 | 1339771.12 | 113.79 | 31 |
| 2017-11 | NOW | INTEREST CHECKING | 5493 | 62003416.67 | 6011.26 | 30 |
| 2017-11 | SAV | STATEMENT SAVINGS | 9123 | 73529244.19 | 10211.92 | 30 |
| 2017-11 | MMKT | REGULAR MONEY MKT | 1466 | 57882612.99 | 16085.87 | 30 |
| 2017-11 | PUBF | PUBLIC FUNDS MM | 41 | 24131010.17 | 8815.89 | 30 |
| 2017-11 | CLUB | HOLIDAY CLUB | 905 | 120157.79 | 9.88 | 30 |
| 2017-12 | NOW | INTEREST CHECKING | 5494 | 62381674.79 | 6419.21 | 31 |
| 2017-12 | SAV | STATEMENT SAVINGS | 9154 | 73587722.96 | 9419.18 | 31 |
| 2017-12 | MMKT | REGULAR MONEY MKT | 1463 | 58772700.26 | 15915.67 | 31 |
| 2017-12 | PUBF | PUBLIC FUNDS MM | 41 | 29238659.39 | 10926.39 | 31 |
| 2017-12 | CLUB | HOLIDAY CLUB | 906 | 230882.36 | 19.61 | 31 |
| 2018-01 | NOW | INTEREST CHECKING | 5477 | 61550909.10 | 6639.37 | 31 |
| 2018-01 | SAV | STATEMENT SAVINGS | 9143 | 74354915.11 | 10556.04 | 31 |
| 2018-01 | MMKT | REGULAR MONEY MKT | 1465 | 58183941.08 | 17776.70 | 31 |
| 2018-01 | PUBF | PUBLIC FUNDS MM | 41 | 35047652.30 | 13004.09 | 31 |
| 2018-01 | CLUB | HOLIDAY CLUB | 906 | 336791.14 | 28.60 | 31 |
| 2018-02 | NOW | INTEREST CHECKING | 5487 | 62645303.38 | 5451.63 | 28 |
| 2018-02 | SAV | STATEMENT SAVINGS | 9134 | 75253434.97 | 10558.95 | 28 |
| 2018-02 | MMKT | REGULAR MONEY MKT | 1461 | 57828177.06 | 18004.78 | 28 |
| 2018-02 | PUBF | PUBLIC FUNDS MM | 41 | 31563060.30 | 10092.52 | 28 |
| 2018-02 | CLUB | HOLIDAY CLUB | 908 | 451187.35 | 34.61 | 28 |
| 2018-03 | NOW | INTEREST CHECKING | 5520 | 62345802.93 | 6672.30 | 31 |
| 2018-03 | SAV | STATEMENT SAVINGS | 9150 | 73803182.96 | 13205.89 | 31 |
| 2018-03 | MMKT | REGULAR MONEY MKT | 1463 | 58547962.01 | 19677.57 | 31 |
| 2018-03 | PUBF | PUBLIC FUNDS MM | 41 | 24207641.84 | 8668.21 | 31 |
| 2018-03 | CLUB | HOLIDAY CLUB | 904 | 575251.40 | 48.86 | 31 |
| 2018-04 | NOW | INTEREST CHECKING | 5496 | 63162078.76 | 6220.82 | 30 |
| 2018-04 | SAV | STATEMENT SAVINGS | 9165 | 73761438.77 | 11805.17 | 30 |
| 2018-04 | MMKT | REGULAR MONEY MKT | 1467 | 58823176.81 | 19606.66 | 30 |
| 2018-04 | PUBF | PUBLIC FUNDS MM | 41 | 24398414.74 | 9164.16 | 30 |
| 2018-04 | CLUB | HOLIDAY CLUB | 910 | 669126.52 | 55.00 | 30 |
| 2018-05 | NOW | INTEREST CHECKING | 5505 | 62117066.69 | 6590.17 | 31 |
| 2018-05 | SAV | STATEMENT SAVINGS | 9170 | 74532447.62 | 15435.36 | 31 |
| 2018-05 | MMKT | REGULAR MONEY MKT | 1469 | 58736918.09 | 18048.42 | 31 |
| 2018-05 | PUBF | PUBLIC FUNDS MM | 41 | 24417414.03 | 10710.03 | 31 |
| 2018-05 | CLUB | HOLIDAY CLUB | 909 | 777456.04 | 66.03 | 31 |
| 2018-06 | NOW | INTEREST CHECKING | 5501 | 61920176.95 | 7023.38 | 30 |
| 2018-06 | SAV | STATEMENT SAVINGS | 9114 | 75242148.02 | 13387.55 | 30 |
| 2018-06 | MMKT | REGULAR MONEY MKT | 1466 | 59099924.11 | 18588.83 | 30 |
| 2018-06 | PUBF | PUBLIC FUNDS MM | 41 | 24523482.75 | 11342.43 | 30 |
| 2018-06 | CLUB | HOLIDAY CLUB | 912 | 875470.68 | 71.96 | 30 |
| 2018-07 | NOW | INTEREST CHECKING | 5506 | 63035797.37 | 7659.69 | 31 |
| 2018-07 | SAV | STATEMENT SAVINGS | 9143 | 73889440.60 | 16224.59 | 31 |
| 2018-07 | MMKT | REGULAR MONEY MKT | 1467 | 59104913.51 | 21595.75 | 31 |
| 2018-07 | PUBF | PUBLIC FUNDS MM | 41 | 21313469.17 | 10493.50 | 31 |
| 2018-07 | CLUB | HOLIDAY CLUB | 911 | 1003587.04 | 85.24 | 31 |
| 2018-08 | NOW | INTEREST CHECKING | 5517 | 61921973.54 | 8114.09 | 31 |
| 2018-08 | SAV | STATEMENT SAVINGS | 9208 | 74891598.25 | 17539.95 | 31 |
| 2018-08 | MMKT | REGULAR MONEY MKT | 1468 | 59027773.08 | 22615.91 | 31 |
| 2018-08 | PUBF | PUBLIC FUNDS MM | 41 | 30612059.15 | 15779.17 | 31 |
| 2018-08 | CLUB | HOLIDAY CLUB | 911 | 1114276.16 | 94.64 | 31 |
| 2018-09 | NOW | INTEREST CHECKING | 5528 | 62161656.09 | 7786.84 | 30 |
| 2018-09 | SAV | STATEMENT SAVINGS | 9186 | 74715790.20 | 18243.23 | 30 |
| 2018-09 | MMKT | REGULAR MONEY MKT | 1474 | 59239578.30 | 20387.11 | 30 |
| 2018-09 | PUBF | PUBLIC FUNDS MM | 41 | 24458809.73 | 12880.30 | 30 |

… (441 more rows in the original file)

## PSB\_deposit\_product\_notes.docx

[Open the file](inputs/PSB_deposit_product_notes.docx) · Word document, 37 KB

#### Deposit product and data notes

Pensaukee State Bank, Finance. M. Gordon, February 9, 2026. For Voyageur.

##### Products

| Code | Product                                                                      | How the rate is set                                                                                          | Lowest rate we will pay |
|------|------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------|-------------------------|
| NOW  | Interest checking                                                            | Rate committee. Moves rarely and by small amounts. Three balance tiers.                                      | 0.05%                   |
| SAV  | Statement savings                                                            | Rate committee. Mostly follows what the other banks in Oconto and Brown counties are doing. Two tiers.       | 0.05%                   |
| MMKT | Shoreline Money Market since May 2, 2022. Before that, Regular Money Market. | Rate committee, reviewed every month. See below.                                                             | 0.10%                   |
| PUBF | Public funds money market: school districts, towns, the county               | Set by agreement, not by committee. See below.                                                               | 0.10%                   |
| CLUB | Holiday Club                                                                 | Fixed at 0.10%. Not modeled, leave it out.                                                                   | n/a                     |
| CD12 | 12-month CD                                                                  | Rate committee, from where Treasuries are and what others advertise. Posted rates are in the rate sheet log. | 0.10%                   |

**Rate committee.** Wayne Johnston, the head of retail and I meet on the first Tuesday of each month. Changes go live the next day. We watch the Fed, but we do not move in step with it on checking and savings.

**Money market.** We were losing balances to brokerage funds in early 2022, so on May 2, 2022 we replaced Regular Money Market with Shoreline, which has tiers at \$10,000, \$50,000 and \$250,000 and is meant to keep up with the market. All Regular accounts were moved over that day. The core kept the same product code. We have no plans to change the product again.

**Public funds.** Since July 1, 2021 every depositor has been on the same depository agreement: the average effective fed funds rate for the prior calendar month, less 0.25%, never below 0.10%. The agreement renews each July 1 and the 2025 renewal kept the same terms through June 30, 2026. Before July 2021 the committee set the rate.

##### The monthly file

- PSB_NMD_monthly is a core extract with one line per product per month. AVG_LEDGER_BAL is the average daily ledger balance. INT_EXP is interest accrued for the month. We accrue on actual/365.

- It starts in October 2017, when we converted to the current core. Nothing monthly can be recovered by product from the old one.

- March 2023 MMKT interest includes a catch-up of \$41,151.95. Some accounts had been coded to the wrong tier after year-end. \$19,846.20 of it belongs to January 2023 and \$21,305.75 to February 2023. The extract shows it as booked.

- PUBF balances jump in January, February, August and December with tax receipts and state aid. That does not affect the rate.

- Market rates are from Voyageur's own monthly rate file, which Logan sent me so we would all be using the same numbers. EFFR, UST3M and UST1Y are monthly averages. PRIME is the rate at month-end. All in percent.

## Stroebel\_Hatch\_IRR\_review\_2025\_pp6-7.pdf

[Open the file](inputs/Stroebel_Hatch_IRR_review_2025_pp6-7.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Stroebel Hatch & Co., CPAs  |  Appleton, Wisconsin  |  Confidential - prepared for the Board of Pensaukee State Bank
Page 6 of 11
Independent Review of Interest Rate Risk Management, 2025
Report dated December 12, 2025
Section 4. Findings and recommendations
The table lists the three findings from this review. Finding 25-02 is set out in full below.
Ref.
Finding
Rating
Response due
25-01
Policy limits for economic value are not reconciled to the
limits shown in the ALCO packet
Low
Closed 12/10/2025
25-02
Deposit rate assumptions are undocumented and not specific
to the Bank
Moderate
March 31, 2026
25-03
Non-maturity deposit decay rates rest on a 2019 study
Moderate
September 30, 2026
Finding 25-02. Deposit rate assumptions
Condition. The Bank's earnings-at-risk model, run by Voyageur Balance Sheet Advisors, moves every
interest-bearing deposit rate by 25% of the change in the prime rate, in the same month, for rising and falling
rates alike. The same setting is applied to new 12-month certificates. It was entered when the model was set
up in 2016. Neither the Bank nor Voyageur could give us support for it.
Criteria. The 2010 interagency advisory on interest rate risk management and the 2012 follow-up questions
expect deposit assumptions to be supported, to reflect the institution's own experience where data allow, and
to be documented and reviewed at least annually.
Why it matters. Deposits that reprice are the Bank's largest source of funds. Short rates rose more than five
points in 2022 and 2023 and have since fallen by about one and three-quarter points, and the Bank's products
did not respond alike in either direction. A single factor can misstate net interest income in both the rising
and falling rate scenarios that ALCO sees each quarter.

--- page 2 of 2 ---
Stroebel Hatch & Co., CPAs  |  Appleton, Wisconsin  |  Confidential - prepared for the Board of Pensaukee State Bank
Page 7 of 11
Independent Review of Interest Rate Risk Management, 2025
Report dated December 12, 2025
Recommendation. Management should adopt a written specification for each deposit rate assumption. For
each product it should:
(a)  define the rate being modeled, its source and any adjustment made to the data;
(b)  name the market rate it follows, and say which others were considered and why they were not used;
(c)  state the period used and the reason for it, including any change in the product;
(d)  give the timing of the response, and separate estimates for rising and falling rates, or the evidence that
one estimate serves for both;
(e)  report statistical support that allows for the way errors carry over from month to month in rate data;
(f)  compare what the specification would have predicted over the most recent twelve months with what the
Bank paid, and do the same for the current 25% setting;
(g)  state known limits, who owns the assumption, and when and on what evidence it will be revisited.
Where a rate is fixed by contract, a reference to the contract terms and a check that actual rates agree with
them is sufficient.
Management response. Agreed. Voyageur will be asked to prepare the specification for ALCO approval in
the first quarter of 2026, and the model will be updated for the March 31, 2026 run. Responsible: Marilyn
Gordon, Chief Financial Officer.
Astrid Fields, CPA
Engagement partner, Stroebel Hatch & Co.
```

## market\_rates\_monthly.csv

[Open the file](inputs/market_rates_monthly.csv) · CSV table, 3 KB

| MONTH | EFFR | PRIME | UST3M | UST1Y |
|---|---|---|---|---|
| 2016-01 | 0.34 | 3.50 | 0.26 | 0.54 |
| 2016-02 | 0.38 | 3.50 | 0.31 | 0.53 |
| 2016-03 | 0.36 | 3.50 | 0.30 | 0.66 |
| 2016-04 | 0.37 | 3.50 | 0.23 | 0.56 |
| 2016-05 | 0.37 | 3.50 | 0.28 | 0.59 |
| 2016-06 | 0.38 | 3.50 | 0.27 | 0.55 |
| 2016-07 | 0.39 | 3.50 | 0.30 | 0.51 |
| 2016-08 | 0.40 | 3.50 | 0.30 | 0.57 |
| 2016-09 | 0.40 | 3.50 | 0.29 | 0.59 |
| 2016-10 | 0.40 | 3.50 | 0.33 | 0.66 |
| 2016-11 | 0.41 | 3.50 | 0.45 | 0.74 |
| 2016-12 | 0.54 | 3.75 | 0.51 | 0.87 |
| 2017-01 | 0.65 | 3.75 | 0.52 | 0.83 |
| 2017-02 | 0.66 | 3.75 | 0.53 | 0.82 |
| 2017-03 | 0.79 | 4.00 | 0.75 | 1.01 |
| 2017-04 | 0.90 | 4.00 | 0.81 | 1.04 |
| 2017-05 | 0.91 | 4.00 | 0.90 | 1.12 |
| 2017-06 | 1.04 | 4.25 | 1.00 | 1.20 |
| 2017-07 | 1.15 | 4.25 | 1.09 | 1.22 |
| 2017-08 | 1.16 | 4.25 | 1.03 | 1.23 |
| 2017-09 | 1.15 | 4.25 | 1.05 | 1.28 |
| 2017-10 | 1.15 | 4.25 | 1.09 | 1.40 |
| 2017-11 | 1.16 | 4.25 | 1.25 | 1.56 |
| 2017-12 | 1.30 | 4.50 | 1.34 | 1.70 |
| 2018-01 | 1.41 | 4.50 | 1.43 | 1.80 |
| 2018-02 | 1.42 | 4.50 | 1.59 | 1.96 |
| 2018-03 | 1.51 | 4.75 | 1.73 | 2.06 |
| 2018-04 | 1.69 | 4.75 | 1.79 | 2.15 |
| 2018-05 | 1.70 | 4.75 | 1.90 | 2.27 |
| 2018-06 | 1.82 | 5.00 | 1.94 | 2.33 |
| 2018-07 | 1.91 | 5.00 | 1.99 | 2.39 |
| 2018-08 | 1.91 | 5.00 | 2.07 | 2.45 |
| 2018-09 | 1.95 | 5.25 | 2.17 | 2.56 |
| 2018-10 | 2.19 | 5.25 | 2.29 | 2.65 |
| 2018-11 | 2.20 | 5.25 | 2.37 | 2.70 |
| 2018-12 | 2.27 | 5.50 | 2.41 | 2.66 |
| 2019-01 | 2.40 | 5.50 | 2.42 | 2.58 |
| 2019-02 | 2.40 | 5.50 | 2.44 | 2.55 |
| 2019-03 | 2.41 | 5.50 | 2.45 | 2.49 |
| 2019-04 | 2.42 | 5.50 | 2.43 | 2.42 |
| 2019-05 | 2.39 | 5.50 | 2.40 | 2.34 |
| 2019-06 | 2.38 | 5.50 | 2.22 | 2.00 |
| 2019-07 | 2.40 | 5.50 | 2.15 | 1.96 |
| 2019-08 | 2.13 | 5.25 | 1.99 | 1.77 |
| 2019-09 | 2.04 | 5.00 | 1.93 | 1.80 |
| 2019-10 | 1.83 | 4.75 | 1.68 | 1.61 |
| 2019-11 | 1.55 | 4.75 | 1.57 | 1.57 |
| 2019-12 | 1.55 | 4.75 | 1.57 | 1.55 |
| 2020-01 | 1.55 | 4.75 | 1.55 | 1.53 |
| 2020-02 | 1.58 | 4.75 | 1.54 | 1.41 |
| 2020-03 | 0.65 | 3.25 | 0.30 | 0.33 |
| 2020-04 | 0.05 | 3.25 | 0.14 | 0.18 |
| 2020-05 | 0.05 | 3.25 | 0.13 | 0.16 |
| 2020-06 | 0.08 | 3.25 | 0.16 | 0.18 |
| 2020-07 | 0.09 | 3.25 | 0.13 | 0.15 |
| 2020-08 | 0.10 | 3.25 | 0.10 | 0.13 |
| 2020-09 | 0.09 | 3.25 | 0.11 | 0.13 |
| 2020-10 | 0.09 | 3.25 | 0.10 | 0.13 |
| 2020-11 | 0.09 | 3.25 | 0.09 | 0.12 |

… (62 more rows in the original file)
