# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TRS-CR-014\_carbon\_valuation\_and\_risk\_standard.pdf

[Open the file](inputs/TRS-CR-014_carbon_valuation_and_risk_standard.pdf) · PDF, 8 KB

```
--- page 1 of 2 ---
TRS-CR-014 Rev 3  |  Baird Creek Paper Corporation  |  Internal
Page 1
Carbon Valuation and Risk Standard
Baird Creek Paper Corporation, Treasury - Commodity Risk, Green Bay, WI
Document
Revision
Effective
Owner
Approved by
TRS-CR-014
3
01-Apr-2026
Angela Maldonado, Director, Commodity
Risk
Joseph Carpenter, VP and
Treasurer
1. Scope
This standard sets how the carbon book is valued and how its risk is measured and reported each month-end. It
covers California/Quebec allowances (CCA) and offsets (CCO), Washington allowances (WCA) and EU allowances
(EUA), and the futures, forwards and options on them. Baird Creek holds carbon products only to cover its own
compliance obligations.
2. Cover buckets
Every position carries a cover bucket. The net obligation in each bucket comes from the Environmental Compliance
schedule, after free allocation. For 2027 emissions the full amount is treated as due on the first surrender date after
the emission year, even where the program allows part of it to be surrendered later.
Bucket
Obligation
Product
Surrender date used
CA-CP4
California 4th compliance period, 2024-26 emissions
CCA
01-Nov-2027
CA-EY27
California 2027 emissions
CCA
01-Nov-2028
WA-CP1
Washington 1st compliance period, 2023-26 emissions
WCA
01-Nov-2027
WA-EY27
Washington 2027 emissions
WCA
01-Nov-2028
EU-EY26
EU ETS 2026 emissions
EUA
30-Sep-2027
EU-EY27
EU ETS 2027 emissions
EUA
30-Sep-2028
3. Valuation
3.1 Inventory. Allowances are marked at the nearest December futures settlement with no discounting. All vintages
held are usable in their bucket and take the same price. Offsets are marked at the same settlement plus the broker
spread for the offset type. Unrealized gain is market value less cost.
3.2 Futures. Value is (settlement - trade price) x lots x 1,000, undiscounted.
3.3 Forward curve. The price for any date between two December contracts is a straight-line interpolation, in
calendar days, between their last trading days.
3.4 OTC forwards. Value is (curve price at the delivery date - fixed price) x quantity, discounted from the delivery
date.
3.5 Options. All options are valued as European options on the underlying future with Black-76, discounted from
option expiry. Time is calendar days from the valuation date / 365. Volatility is interpolated linearly in strike from the
quoted smile for that underlying. Unrealized gain is option value less premium paid (sold options: premium received
less option value).
3.6 Obligations. Each bucket is valued as a short position: net to cover x curve price at the surrender date,
discounted from that date.
3.7 Discounting. Use the OIS zero curve in the currency of the product (USD SOFR or EUR ESTR). Rates are
continuously compounded, Act/365, interpolated linearly in calendar days. Hold the first node flat for shorter dates.
3.8 Currency. Values are reported in USD. EUR amounts are translated at the month-end EURUSD rate.
4. Cover ratio
Cover is inventory, futures and OTC forwards at full contracted quantity, plus options at delta. Option delta is the
Black-76 delta including the discount factor, times signed lots x 1,000. The cover ratio is cover divided by net to cover

--- page 2 of 2 ---
TRS-CR-014 Rev 3  |  Baird Creek Paper Corporation  |  Internal
Page 2
for the bucket.
5. Value at risk
5.1 Method. Historical simulation with full revaluation. The scenarios are the 500 most recent daily changes. For
each, the simple percentage change in every futures contract and in EURUSD is applied to the month-end level. The
forward curve is then re-interpolated and every position and obligation revalued.
5.2 Held constant. Valuation date, discount rates, implied volatility by strike, and offset spreads.
5.3 EUR positions. Scenario P&L is computed in EUR and translated at the scenario EURUSD rate. Retranslation of
existing EUR balances belongs to the corporate FX book and is left out.
5.4 Measures. One-day 95% VaR is the 25th largest of the 500 scenario losses. One-day expected shortfall is the
average of the 25 largest losses. Ten-day VaR is one-day VaR x square root of 10. VaR and shortfall are shown as
positive numbers.
5.5 Cuts. Report each measure for the hedge book (all positions), the obligations, and the net of the two, by program
and in total. The limit applies to net ten-day VaR in total.
6. Stress tests
Instantaneous shocks to month-end levels, fully revalued. Price shocks apply to all contract months of the product.
Volatility shocks are added to every implied volatility. Rates and offset spreads do not move. EUR results are
translated at the shocked EURUSD rate, as in 5.3.
ID
Scenario
CCA
WCA
EUA
EURUSD
Vol (points)
S1
California tightens its allowance budget
+30%
+10%
0
0
0
S2
Washington links with California/Quebec
+8%
-35%
0
0
0
S3
EU supply squeeze
0
0
+30%
+3%
0
S4
Broad carbon sell-off
-20%
-25%
-25%
-3%
+10
S5
Broad carbon rally
+20%
+25%
+25%
+3%
+10
7. Limits
Measure
Limit
Cover ratio, obligations due in the next calendar year
80% to 105%
Cover ratio, obligations due in the calendar year after that
40% to 80%
Net ten-day 95% VaR, total
$750,000
Largest net loss across S1 to S5
$3,000,000
Sold options, by product
Lots sold no greater than lots bought
For VaR and stress, usage of 80% of the limit or more is reported as Warning, and above 100% as Excess. A cover
ratio outside its band is reported as Outside, with the allowances needed to return to the nearest edge of the band
and the equivalent in whole December futures lots.
8. Reporting
Commodity Risk issues a two-page Carbon Risk Report to the Treasury Risk Committee each month, with a
supporting workbook. The workbook holds the valuation of each position, the 500 scenario results by program for
hedge book and obligations, the stress results and the limit checks, so that Treasury Operations can tie out every
figure in the report.
Rev
Date
Change
1
15-Jan-2024
First issue
2
03-Mar-2025
Options and offset marks added
3
01-Apr-2026
Cover bands by calendar year; S2 linkage scenario added
```

## carbon\_market\_data\_20261130.xlsx

[Open the file](inputs/carbon_market_data_20261130.xlsx) · Excel workbook, 9 KB

**Sheet: Settlements**

| Futures settlements, offset marks and FX |   |   |   |   |
|---|---|---|---|---|
| Baird Creek Paper Corporation  \|  As of close 30-Nov-2026  \|  Loaded by Treasury Operations 01-Dec-2026 |   |   |   |   |
| Product | Contract | Settlement | Ccy | Last trading day |
| CCA | Dec-26 | 32.2 | USD | 2026-12-28 |
| CCA | Dec-27 | 33.69 | USD | 2027-12-28 |
| CCA | Dec-28 | 35.39 | USD | 2028-12-26 |
| WCA | Dec-26 | 67.35 | USD | 2026-12-28 |
| WCA | Dec-27 | 70.71 | USD | 2027-12-28 |
| WCA | Dec-28 | 73.88 | USD | 2028-12-26 |
| EUA | Dec-26 | 83.6 | EUR | 2026-12-14 |
| EUA | Dec-27 | 86.18 | EUR | 2027-12-20 |
| EUA | Dec-28 | 87.85 | EUR | 2028-12-18 |
| Offset | Mark basis | Spread to CCA Dec-26 | Ccy | Source |
| CCO-8 | Broker mid, US Forest DEBS | -13.4 | USD | Marquette Commodities 30-Nov |
| CCO-3 | Broker mid, ODS non-DEBS | -15.75 | USD | Marquette Commodities 30-Nov |
| FX pair | Quote | Rate |   |   |
| EURUSD | USD per 1 EUR, 16:00 London | 1.1735 |   |   |

**Sheet: Implied vols**

| Black-76 implied volatility by strike, % per annum |   |   |   |   |   |
|---|---|---|---|---|---|
| Baird Creek Paper Corporation  \|  As of close 30-Nov-2026  \|  Loaded by Treasury Operations 01-Dec-2026 |   |   |   |   |   |
| Product | Underlying | Option expiry | Strike | Ccy | Implied vol (%) |
| CCA | Dec-26 | 2026-12-16 | 30 | USD | 27.5 |
| CCA | Dec-26 | 2026-12-16 | 31 | USD | 26 |
| CCA | Dec-26 | 2026-12-16 | 32 | USD | 25 |
| CCA | Dec-26 | 2026-12-16 | 33 | USD | 25.5 |
| CCA | Dec-26 | 2026-12-16 | 34 | USD | 27 |
| CCA | Dec-26 | 2026-12-16 | 35 | USD | 29 |
| CCA | Dec-27 | 2027-12-15 | 26 | USD | 27.5 |
| CCA | Dec-27 | 2027-12-15 | 28 | USD | 26.5 |
| CCA | Dec-27 | 2027-12-15 | 30 | USD | 26 |
| CCA | Dec-27 | 2027-12-15 | 32 | USD | 26.5 |
| CCA | Dec-27 | 2027-12-15 | 34 | USD | 27.5 |
| CCA | Dec-27 | 2027-12-15 | 36 | USD | 28.75 |
| CCA | Dec-27 | 2027-12-15 | 38 | USD | 30 |
| CCA | Dec-27 | 2027-12-15 | 40 | USD | 31.25 |
| WCA | Dec-27 | 2027-12-15 | 60 | USD | 37.5 |
| WCA | Dec-27 | 2027-12-15 | 65 | USD | 36.5 |
| WCA | Dec-27 | 2027-12-15 | 70 | USD | 36 |
| WCA | Dec-27 | 2027-12-15 | 75 | USD | 36.5 |
| WCA | Dec-27 | 2027-12-15 | 80 | USD | 37.5 |
| WCA | Dec-27 | 2027-12-15 | 85 | USD | 38.75 |
| WCA | Dec-27 | 2027-12-15 | 90 | USD | 40 |
| EUA | Dec-27 | 2027-12-15 | 70 | EUR | 34.5 |
| EUA | Dec-27 | 2027-12-15 | 75 | EUR | 33.5 |
| EUA | Dec-27 | 2027-12-15 | 80 | EUR | 32.75 |
| EUA | Dec-27 | 2027-12-15 | 85 | EUR | 32.5 |
| EUA | Dec-27 | 2027-12-15 | 90 | EUR | 32.75 |
| EUA | Dec-27 | 2027-12-15 | 95 | EUR | 33.25 |
| EUA | Dec-27 | 2027-12-15 | 100 | EUR | 34 |
| EUA | Dec-27 | 2027-12-15 | 105 | EUR | 34.75 |
| EUA | Dec-27 | 2027-12-15 | 110 | EUR | 35.5 |

**Sheet: Zero curves**

| OIS zero rates, continuously compounded, Act/365, % per annum |   |   |
|---|---|---|
| Baird Creek Paper Corporation  \|  As of close 30-Nov-2026  \|  Loaded by Treasury Operations 01-Dec-2026 |   |   |
| Node date | USD SOFR zero (%) | EUR ESTR zero (%) |
| 2026-12-31 | 3.62 | 1.93 |
| 2027-02-28 | 3.58 | 1.94 |
| 2027-05-31 | 3.52 | 1.96 |
| 2027-08-31 | 3.46 | 1.98 |
| 2027-11-30 | 3.41 | 2.01 |
| 2028-05-31 | 3.36 | 2.06 |
| 2028-11-30 | 3.34 | 2.12 |
| 2029-11-30 | 3.37 | 2.22 |

**Sheet: History notes**

- Notes to carbon\_settles\_501d.csv
- Baird Creek Paper Corporation  \|  As of close 30-Nov-2026  \|  Loaded by Treasury Operations 01-Dec-2026
- 501 daily rows, 20-Dec-2024 to 30-Nov-2026, giving 500 daily changes.
- Each column is one fixed contract (for example CCA\_DEC26 is the Dec-26 future on every date), not a rolling series. No roll adjustment is needed.
- CCA and WCA in USD per allowance, EUA in EUR per allowance, EURUSD in USD per EUR.
- A row is shown when at least one exchange was open. Where the other was closed, its previous settlement is carried forward.

## carbon\_positions\_20261130.xlsx

[Open the file](inputs/carbon_positions_20261130.xlsx) · Excel workbook, 13 KB

**Sheet: Inventory**

| Carbon book - allowance and offset inventory |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Baird Creek Paper Corporation  \|  Open positions at close 30-Nov-2026  \|  ETRM extract CRB-POS run 01-Dec-2026 06:12 CT |   |   |   |   |   |   |   |   |   |
| Lot ID | Instrument | Vintage | Registry account | Acquired | Source | Quantity (allowances) | Unit cost | Ccy | Cover bucket |
| INV-0117 | CCA | V2024 | CITSS-CA-GEN | 2024-11-20 | CA-QC Auction #41 | 45000 | 37.12 | USD | CA-CP4 |
| INV-0131 | CCA | V2025 | CITSS-CA-GEN | 2025-05-21 | CA-QC Auction #43 | 40000 | 27.31 | USD | CA-CP4 |
| INV-0138 | CCA | V2025 | CITSS-CA-GEN | 2025-08-12 | OTC spot - Kestrel Carbon | 35000 | 28.8 | USD | CA-CP4 |
| INV-0144 | CCO-8 | V2024 | CITSS-CA-GEN | 2025-10-07 | OTC spot - Marquette Cmdty; US Forest, DEBS | 14000 | 17.25 | USD | CA-CP4 |
| INV-0145 | CCO-3 | V2023 | CITSS-CA-GEN | 2025-10-07 | OTC spot - Marquette Cmdty; ODS, non-DEBS | 10000 | 15.1 | USD | CA-CP4 |
| INV-0158 | CCA | V2026 | CITSS-CA-GEN | 2026-02-18 | CA-QC Auction #46 | 40000 | 28.71 | USD | CA-CP4 |
| INV-0171 | CCA | V2026 | CITSS-CA-GEN | 2026-11-18 | CA-QC Auction #49 | 30000 | 32.52 | USD | CA-CP4 |
| INV-0112 | WCA | V2023 | CITSS-WA-GEN | 2024-09-04 | WA Auction #7 | 18000 | 37.19 | USD | WA-CP1 |
| INV-0140 | WCA | V2025 | CITSS-WA-GEN | 2025-09-03 | WA Auction #11 | 16000 | 65.93 | USD | WA-CP1 |
| INV-0163 | WCA | V2026 | CITSS-WA-GEN | 2026-06-03 | WA Auction #14 | 14000 | 56.97 | USD | WA-CP1 |
| INV-0150 | EUA | n/a | UR-NL-TRADING | 2025-12-11 | OTC spot - Halden Energy | 12000 | 85.96 | EUR | EU-EY26 |
| INV-0160 | EUA | n/a | UR-NL-TRADING | 2026-03-19 | OTC spot - Halden Energy | 8000 | 71.86 | EUR | EU-EY26 |

**Sheet: Futures**

| Carbon book - exchange futures (1 lot = 1,000 allowances; cleared Lakehead Clearing a/c 4471-C) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Baird Creek Paper Corporation  \|  Open positions at close 30-Nov-2026  \|  ETRM extract CRB-POS run 01-Dec-2026 06:12 CT |   |   |   |   |   |   |   |   |   |   |
| Trade ID | Product | Contract | Trade date | B/S | Lots | Trade price | Ccy | Cover bucket | Trader | Comment |
| F-20871 | CCA | Dec-26 | 2025-03-12 | B | 30 | 32.58 | USD | CA-CP4 | ZB |   |
| F-21140 | CCA | Dec-26 | 2025-07-22 | B | 35 | 30.14 | USD | CA-CP4 | ZB |   |
| F-21266 | WCA | Dec-26 | 2025-09-18 | B | 10 | 63.24 | USD | WA-CP1 | ZB |   |
| F-21355 | EUA | Dec-26 | 2025-10-21 | B | 20 | 85.69 | EUR | EU-EY26 | LM |   |
| F-21402 | CCA | Dec-26 | 2025-11-05 | B | 25 | 31.56 | USD | CA-CP4 | LM | Amended 06-Nov-25 (broker ref only) |
| F-21620 | EUA | Dec-26 | 2026-02-12 | B | 15 | 73.4 | EUR | EU-EY26 | LM |   |
| F-21688 | WCA | Dec-26 | 2026-02-26 | B | 8 | 67.36 | USD | WA-CP1 | LM |   |
| F-21733 | CCA | Dec-26 | 2026-03-24 | B | 30 | 30.79 | USD | CA-CP4 | ZB |   |
| F-21874 | EUA | Dec-27 | 2026-05-27 | B | 15 | 80.85 | EUR | EU-EY27 | LM |   |
| F-21911 | CCA | Dec-27 | 2026-06-10 | B | 20 | 31.61 | USD | CA-EY27 | ZB |   |
| F-21955 | WCA | Dec-27 | 2026-07-08 | B | 5 | 67.69 | USD | WA-EY27 | ZB |   |
| F-22016 | CCA | Dec-26 | 2026-08-27 | S | -15 | 29.04 | USD | CA-CP4 | LM | Trim after Stockton Q2 actuals |
| F-22040 | EUA | Dec-26 | 2026-09-04 | S | -5 | 81.22 | EUR | EU-EY26 | LM | Venray outage, Aug |
| F-22069 | EUA | Dec-27 | 2026-09-10 | B | 10 | 82.02 | EUR | EU-EY27 | LM |   |
| F-22078 | CCA | Dec-27 | 2026-09-16 | B | 15 | 31.13 | USD | CA-EY27 | ZB |   |
| F-22102 | WCA | Dec-27 | 2026-10-01 | B | 4 | 64.35 | USD | WA-EY27 | ZB |   |
| F-22188 | EUA | Dec-27 | 2026-11-09 | B | 5 | 88.15 | EUR | EU-EY27 | LM |   |
| F-22197 | CCA | Dec-27 | 2026-11-12 | B | 10 | 34.52 | USD | CA-EY27 | LM |   |

**Sheet: OTC forwards**

| Carbon book - OTC physical forwards (payment on delivery) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Baird Creek Paper Corporation  \|  Open positions at close 30-Nov-2026  \|  ETRM extract CRB-POS run 01-Dec-2026 06:12 CT |   |   |   |   |   |   |   |   |   |   |   |
| Trade ID | Product | Counterparty | Trade date | Delivery date | B/S | Quantity (allowances) | Fixed price | Ccy | Cover bucket | Trader | Comment |
| P-3318 | CCA | Kestrel Carbon Markets LLC | 2025-12-09 | 2027-03-15 | B | 40000 | 31.5 | USD | CA-CP4 | ZB |   |
| P-3352 | CCA | Marquette Commodities Inc | 2026-04-14 | 2027-06-15 | B | 30000 | 30.9 | USD | CA-CP4 | ZB |   |
| P-3397 | CCA | Kestrel Carbon Markets LLC | 2026-09-22 | 2027-09-15 | B | 25000 | 30.45 | USD | CA-CP4 | LM |   |
| P-3404 | CCA | Marquette Commodities Inc | 2026-10-14 | 2028-03-15 | B | 10000 | 31.35 | USD | CA-EY27 | ZB |   |
| P-3365 | WCA | Marquette Commodities Inc | 2026-05-19 | 2027-06-15 | B | 15000 | 61.05 | USD | WA-CP1 | ZB |   |
| P-3371 | EUA | Halden Energy Trading B.V. | 2026-06-23 | 2027-03-22 | B | 10000 | 73.55 | EUR | EU-EY26 | LM | Novated from Halden Energy GmbH 01-Sep-26 |

**Sheet: Options**

| Carbon book - options on December futures (1 lot = 1,000 allowances; premium paid up front) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Baird Creek Paper Corporation  \|  Open positions at close 30-Nov-2026  \|  ETRM extract CRB-POS run 01-Dec-2026 06:12 CT |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Trade ID | Product | Underlying | Call/Put | Strike | Trade date | Expiry | Counterparty | B/S | Lots | Premium (per allowance) | Ccy | Cover bucket | Trader | Comment |
| X-0412 | CCA | Dec-26 | Call | 33 | 2026-07-15 | 2026-12-16 | ICE (Lakehead Clearing) | B | 20 | 1.14 | USD | CA-CP4 | ZB |   |
| X-0415 | WCA | Dec-27 | Call | 80 | 2026-07-29 | 2027-12-15 | Marquette Commodities Inc | B | 10 | 8.22 | USD | WA-EY27 | ZB |   |
| X-0419 | CCA | Dec-27 | Call | 36 | 2026-08-19 | 2027-12-15 | Kestrel Carbon Markets LLC | B | 40 | 2.34 | USD | CA-EY27 | ZB | Collar w/ X-0420 |
| X-0420 | CCA | Dec-27 | Put | 28 | 2026-08-19 | 2027-12-15 | Kestrel Carbon Markets LLC | S | -40 | 2.15 | USD | CA-EY27 | ZB | Collar w/ X-0419 |
| X-0423 | EUA | Dec-27 | Call | 90 | 2026-09-02 | 2027-12-15 | Halden Energy Trading B.V. | B | 20 | 9.82 | EUR | EU-EY27 | LM | Call spread w/ X-0424 |
| X-0424 | EUA | Dec-27 | Call | 110 | 2026-09-02 | 2027-12-15 | Halden Energy Trading B.V. | S | -20 | 5.51 | EUR | EU-EY27 | LM | Call spread w/ X-0423 |
| X-0427 | WCA | Dec-27 | Call | 77.5 | 2026-10-06 | 2027-12-15 | Marquette Commodities Inc | B | 5 | 5.97 | USD | WA-EY27 | ZB |   |

**Sheet: Notes**

- Extract notes
- Baird Creek Paper Corporation  \|  Open positions at close 30-Nov-2026  \|  ETRM extract CRB-POS run 01-Dec-2026 06:12 CT
- Open positions only. No trades were closed out, delivered or exercised in November.
- Sales carry a negative lot count.
- Allowances in the free-allocation set-aside accounts are not in this extract; they are netted in the Environmental Compliance obligation schedule.
- Trader codes: ZB = Zachary Brooks, LM = Latoya Meyer.
- CITSS-CA-GEN / CITSS-WA-GEN = general accounts. UR-NL-TRADING = Union Registry trading account, Netherlands.
- EUA trades settle in EUR. CCA, WCA and CCO trades settle in USD.

## carbon\_risk\_report\_2026-10.pdf

[Open the file](inputs/carbon_risk_report_2026-10.pdf) · PDF, 34 KB

```
--- page 1 of 2 ---
Carbon Risk Report  |  October 2026  |  Baird Creek Paper Corporation  |  Internal
Page 1
Carbon Risk Report - October 2026
Baird Creek Paper Corporation | Treasury Risk Committee | Position date 30-Oct-2026 | Prepared by Commodity Risk under TRS-CR-014 Rev
3 | $ thousands unless stated
1. Commentary
All six cover buckets are inside their bands and no limit is exceeded. Net ten-day VaR is $618k, 82% of the $750k limit, so it
stays on Warning (September: $588k).
The book moved from an unrealized loss of $1,068k to a gain of $1,443k. Prices rose in all three markets in October: Dec-26
CCA from 28.62 to 31.10, WCA from 61.27 to 69.90 and EUA from 74.68 to 80.40. The obligations rose in value at the same
time, and we remain short of them overall, so the gain offsets only part of the higher compliance cost.
WA-EY27 came back inside its band, from 23.5% to 44.4%, after we bought 4 lots of Dec-27 futures and 5 lots of the 77.50 call
early in the month.
EUA is the largest source of net VaR because EU-EY27 is only 41% covered. The worst stress is the broad rally (S5), a net loss
of $2,384k.
2. Book value
Program
Inventory
Futures
OTC
forwards
Options
Total value
Unrealized
gain/(loss)
Sep
unrealized
Change
CCA (incl. offsets)
5,384
0
83
55
5,522
179
(927)
1,106
WCA
3,355
151
153
131
3,790
1,156
327
829
EUA
1,875
31
85
90
2,081
107
(469)
576
Total
10,614
182
321
276
11,393
1,443
(1,068)
2,511
3. Cover against obligations (allowances)
Bucket
Surrender
date
Net to
cover
Inventory,
futures,
forwards
Option
delta
Cover
ratio
Band
Status
Sep ratio
Obligation
value
($000)
CA-CP4
01-Nov-27
434,800
384,000
5,602
89.6%
80%-105%
Within
88.9%
(13,616)
CA-EY27
01-Nov-28
147,000
45,000
26,534
48.7%
40%-80%
Within
42.1%
(4,662)
WA-CP1
01-Nov-27
95,100
81,000
0
85.2%
80%-105%
Within
85.2%
(6,686)
WA-EY27
01-Nov-28
36,500
9,000
7,206
44.4%
40%-80%
Within
23.5%
(2,617)
EU-EY26
30-Sep-27
67,000
60,000
0
89.6%
80%-105%
Within
89.6%
(6,278)
EU-EY27
30-Sep-28
70,000
25,000
3,573
40.8%
40%-80%
Within
40.2%
(6,590)
4. Value at risk, 95%
Program
Hedge book
1-day
Obligations
1-day
Net 1-day
Net 10-day
Net 1-day
expected shortfall
Sep net 10-day
CCA (incl. offsets)
299
395
82
260
113
241
WCA
175
284
77
244
100
250
EUA
257
387
133
421
175
385
Diversification
(229)
(342)
(97)
(308)
(134)
(288)
Total
502
724
195
618
255
588

--- page 2 of 2 ---
Carbon Risk Report  |  October 2026  |  Baird Creek Paper Corporation  |  Internal
Page 2
Net one-day P&L across the 500 scenarios
5. Stress tests
Scenario
Hedge book
Obligations
Net
Sep net
S1 California tightens its allowance budget
5,129
(6,413)
(1,284)
(1,359)
S2 Washington links with California/Quebec
(1,164)
1,794
629
637
S3 EU supply squeeze
2,594
(3,976)
(1,383)
(1,299)
S4 Broad carbon sell-off
(6,520)
9,102
2,582
2,517
S5 Broad carbon rally
6,911
(9,295)
(2,384)
(2,412)
6. Option sensitivities
Program
Lots
bought
Lots sold
Value ($000)
Delta (allowances)
Gamma (allowances per
1.00 price move)
Vega ($ per vol
point)
CCA
60
40
55
32,136
2,469
1,772
WCA
15
0
131
7,206
201
4,476
EUA
20
20
90
3,573
55
1,130
7. Limits
Measure
Current
Limit
Usage
Status
Net ten-day 95% VaR
618
750
82.3%
Warning
Largest net stress loss (S5)
2,384
3,000
79.5%
Within
Cover ratios
6 of 6 in band
All in band
Within
Sold options, by product
Sold no greater than bought
Sold no greater than bought
Within
Values in brackets are losses or short positions. VaR, shortfall and limit usage are shown as positive numbers.
```

## carbon\_settles\_501d.csv

[Open the file](inputs/carbon_settles_501d.csv) · CSV table, 35 KB

| Date | CCA\_DEC26 | CCA\_DEC27 | CCA\_DEC28 | WCA\_DEC26 | WCA\_DEC27 | WCA\_DEC28 | EUA\_DEC26 | EUA\_DEC27 | EUA\_DEC28 | EURUSD |
|---|---|---|---|---|---|---|---|---|---|---|
| 2024-12-20 | 34.63 | 36.37 | 37.91 | 50.34 | 52.49 | 54.39 | 76.12 | 77.88 | 79.82 | 1.0431 |
| 2024-12-23 | 34.88 | 36.67 | 38.20 | 50.95 | 53.11 | 55.16 | 75.41 | 77.10 | 79.02 | 1.0463 |
| 2024-12-24 | 34.81 | 36.55 | 38.08 | 52.12 | 54.30 | 56.39 | 74.50 | 76.07 | 77.95 | 1.0447 |
| 2024-12-26 | 35.15 | 36.92 | 38.46 | 52.28 | 54.45 | 56.68 | 74.50 | 76.07 | 77.95 | 1.0448 |
| 2024-12-27 | 35.03 | 36.76 | 38.24 | 52.60 | 54.71 | 56.93 | 76.53 | 78.21 | 79.94 | 1.0412 |
| 2024-12-30 | 34.84 | 36.52 | 38.06 | 53.65 | 55.83 | 58.06 | 77.89 | 79.62 | 81.37 | 1.0388 |
| 2024-12-31 | 34.69 | 36.42 | 37.86 | 54.53 | 56.77 | 58.99 | 77.40 | 79.16 | 80.89 | 1.0383 |
| 2025-01-02 | 34.60 | 36.28 | 37.72 | 55.00 | 57.37 | 59.66 | 77.00 | 78.75 | 80.60 | 1.0300 |
| 2025-01-03 | 34.55 | 36.16 | 37.60 | 54.78 | 57.14 | 59.43 | 77.28 | 79.22 | 81.07 | 1.0407 |
| 2025-01-06 | 34.95 | 36.63 | 38.06 | 53.84 | 56.16 | 58.47 | 78.93 | 80.97 | 82.92 | 1.0402 |
| 2025-01-07 | 34.70 | 36.36 | 37.76 | 53.01 | 55.33 | 57.53 | 79.08 | 81.12 | 83.14 | 1.0447 |
| 2025-01-08 | 34.24 | 35.86 | 37.25 | 53.16 | 55.55 | 57.82 | 75.06 | 77.07 | 79.09 | 1.0440 |
| 2025-01-09 | 34.50 | 36.11 | 37.52 | 53.11 | 55.54 | 57.87 | 73.49 | 75.44 | 77.19 | 1.0494 |
| 2025-01-10 | 35.06 | 36.65 | 38.04 | 53.72 | 56.27 | 58.72 | 73.18 | 75.12 | 76.95 | 1.0489 |
| 2025-01-13 | 34.79 | 36.35 | 37.76 | 54.07 | 56.63 | 59.22 | 71.87 | 73.71 | 75.67 | 1.0507 |
| 2025-01-14 | 34.65 | 36.23 | 37.73 | 53.12 | 55.62 | 58.19 | 74.76 | 76.71 | 78.87 | 1.0521 |
| 2025-01-15 | 34.15 | 35.73 | 37.12 | 52.90 | 55.43 | 57.91 | 76.00 | 78.01 | 80.29 | 1.0491 |
| 2025-01-16 | 34.13 | 35.65 | 37.10 | 52.88 | 55.57 | 58.12 | 80.77 | 82.87 | 85.31 | 1.0546 |
| 2025-01-17 | 34.15 | 35.70 | 37.16 | 51.50 | 54.03 | 56.47 | 80.63 | 82.71 | 85.13 | 1.0509 |
| 2025-01-20 | 34.15 | 35.70 | 37.16 | 51.50 | 54.03 | 56.47 | 82.89 | 84.92 | 87.43 | 1.0493 |
| 2025-01-21 | 34.72 | 36.31 | 37.76 | 51.61 | 54.17 | 56.50 | 81.05 | 82.99 | 85.38 | 1.0449 |
| 2025-01-22 | 34.89 | 36.46 | 37.89 | 52.35 | 55.01 | 57.49 | 80.32 | 82.42 | 84.76 | 1.0438 |
| 2025-01-23 | 34.90 | 36.44 | 37.93 | 52.65 | 55.36 | 57.85 | 79.11 | 81.14 | 83.30 | 1.0403 |
| 2025-01-24 | 34.30 | 35.82 | 37.31 | 51.58 | 54.27 | 56.69 | 79.20 | 81.32 | 83.42 | 1.0472 |
| 2025-01-27 | 33.92 | 35.48 | 36.94 | 50.57 | 53.14 | 55.41 | 79.40 | 81.50 | 83.54 | 1.0490 |
| 2025-01-28 | 34.36 | 35.96 | 37.44 | 50.34 | 52.97 | 55.27 | 80.10 | 82.11 | 84.06 | 1.0494 |
| 2025-01-29 | 33.86 | 35.46 | 36.94 | 50.44 | 53.00 | 55.35 | 79.11 | 81.08 | 83.00 | 1.0534 |
| 2025-01-30 | 33.88 | 35.44 | 36.93 | 50.56 | 52.99 | 55.28 | 80.00 | 81.88 | 83.70 | 1.0528 |
| 2025-01-31 | 33.83 | 35.35 | 36.79 | 51.26 | 53.78 | 56.22 | 80.87 | 82.75 | 84.61 | 1.0500 |
| 2025-02-03 | 33.50 | 35.01 | 36.45 | 48.93 | 51.24 | 53.51 | 81.37 | 83.24 | 85.07 | 1.0515 |
| 2025-02-04 | 33.42 | 34.91 | 36.36 | 49.11 | 51.39 | 53.56 | 81.97 | 83.90 | 85.80 | 1.0550 |
| 2025-02-05 | 33.41 | 34.91 | 36.34 | 48.95 | 51.17 | 53.41 | 82.58 | 84.57 | 86.69 | 1.0534 |
| 2025-02-06 | 33.53 | 35.01 | 36.45 | 48.74 | 50.93 | 53.13 | 83.13 | 85.16 | 87.37 | 1.0553 |
| 2025-02-07 | 33.39 | 34.90 | 36.41 | 48.61 | 50.80 | 52.90 | 85.28 | 87.43 | 89.91 | 1.0541 |
| 2025-02-10 | 33.62 | 35.11 | 36.66 | 49.51 | 51.81 | 53.94 | 85.00 | 87.13 | 89.50 | 1.0513 |
| 2025-02-11 | 33.70 | 35.19 | 36.71 | 51.28 | 53.66 | 55.98 | 85.60 | 87.84 | 90.32 | 1.0478 |
| 2025-02-12 | 33.54 | 35.02 | 36.53 | 51.53 | 53.86 | 56.10 | 83.20 | 85.27 | 87.56 | 1.0444 |
| 2025-02-13 | 33.25 | 34.75 | 36.32 | 50.86 | 53.09 | 55.33 | 82.70 | 84.77 | 86.91 | 1.0478 |
| 2025-02-14 | 33.70 | 35.20 | 36.77 | 52.28 | 54.68 | 56.99 | 84.76 | 86.93 | 89.34 | 1.0452 |
| 2025-02-17 | 33.70 | 35.20 | 36.77 | 52.28 | 54.68 | 56.99 | 86.87 | 88.85 | 91.36 | 1.0487 |
| 2025-02-18 | 34.23 | 35.77 | 37.36 | 52.48 | 54.78 | 57.10 | 87.75 | 89.66 | 91.94 | 1.0466 |
| 2025-02-19 | 34.64 | 36.18 | 37.79 | 53.76 | 56.22 | 58.58 | 87.61 | 89.57 | 91.71 | 1.0480 |
| 2025-02-20 | 34.60 | 36.17 | 37.81 | 55.12 | 57.59 | 59.95 | 87.66 | 89.55 | 91.71 | 1.0531 |
| 2025-02-21 | 34.43 | 35.95 | 37.63 | 54.13 | 56.52 | 58.83 | 84.69 | 86.58 | 88.81 | 1.0549 |
| 2025-02-24 | 34.20 | 35.68 | 37.36 | 53.92 | 56.43 | 58.73 | 85.07 | 87.15 | 89.46 | 1.0560 |
| 2025-02-25 | 34.05 | 35.50 | 37.20 | 54.25 | 56.73 | 59.12 | 85.48 | 87.59 | 89.75 | 1.0606 |
| 2025-02-26 | 33.46 | 34.82 | 36.58 | 53.49 | 55.85 | 58.27 | 87.03 | 89.12 | 91.38 | 1.0645 |
| 2025-02-27 | 33.10 | 34.43 | 36.11 | 51.94 | 54.23 | 56.55 | 85.87 | 87.89 | 90.11 | 1.0607 |
| 2025-02-28 | 32.40 | 33.69 | 35.32 | 50.41 | 52.51 | 54.73 | 82.96 | 84.83 | 87.07 | 1.0639 |
| 2025-03-03 | 32.52 | 33.79 | 35.43 | 50.32 | 52.39 | 54.56 | 82.45 | 84.32 | 86.56 | 1.0717 |
| 2025-03-04 | 32.59 | 33.83 | 35.44 | 50.24 | 52.30 | 54.42 | 82.22 | 83.93 | 86.15 | 1.0734 |
| 2025-03-05 | 32.29 | 33.51 | 35.02 | 49.85 | 51.87 | 54.07 | 81.98 | 83.69 | 85.85 | 1.0740 |
| 2025-03-06 | 32.33 | 33.58 | 35.02 | 49.55 | 51.60 | 53.69 | 85.55 | 87.38 | 89.69 | 1.0779 |
| 2025-03-07 | 32.51 | 33.79 | 35.24 | 50.62 | 52.60 | 54.70 | 85.73 | 87.67 | 89.99 | 1.0783 |
| 2025-03-10 | 32.85 | 34.14 | 35.64 | 50.76 | 52.80 | 54.93 | 86.27 | 88.17 | 90.50 | 1.0734 |
| 2025-03-11 | 32.33 | 33.63 | 35.10 | 49.48 | 51.48 | 53.61 | 84.32 | 86.12 | 88.41 | 1.0750 |
| 2025-03-12 | 32.54 | 33.84 | 35.36 | 50.86 | 52.89 | 55.07 | 85.53 | 87.35 | 89.62 | 1.0769 |
| 2025-03-13 | 32.54 | 33.83 | 35.35 | 49.11 | 50.89 | 53.06 | 81.67 | 83.53 | 85.61 | 1.0811 |
| 2025-03-14 | 31.96 | 33.28 | 34.86 | 48.02 | 49.74 | 51.90 | 78.99 | 80.70 | 82.73 | 1.0789 |

… (442 more rows in the original file)

## compliance\_obligations\_rev4.xlsx

[Open the file](inputs/compliance_obligations_rev4.xlsx) · Excel workbook, 9 KB

**Sheet: Obligation schedule**

| Carbon compliance obligation schedule - Rev 4 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Baird Creek Paper Corporation  \|  Environmental Compliance (A. Lopez)  \|  Issued 24-Nov-2026, supersedes Rev 3 of 22-Sep-2026  \|  Metric tons CO2e = allowances |   |   |   |   |   |   |   |   |   |   |
| Cover bucket | Facility | Program | Emission year | Status | Covered emissions | Free allocation | Surrendered to date (from free allocation) | Still to surrender | Free allocation left in set-aside | Net to cover |
| CA-CP4 | Stockton Mill, CA | CA Cap-and-Invest | 2024 | Verified | 214600 | 122900 | 64380 | 150220 | 58520 | 91700 |
| CA-CP4 | Stockton Mill, CA | CA Cap-and-Invest | 2025 | Verified | 209300 | 121000 | 62790 | 146510 | 58210 | 88300 |
| CA-CP4 | Stockton Mill, CA | CA Cap-and-Invest | 2026 | Forecast | 206100 | 119100 | 0 | 206100 | 119100 | 87000 |
| CA-CP4 | Antioch Mill, CA | CA Cap-and-Invest | 2024 | Verified | 148200 | 96500 | 44460 | 103740 | 52040 | 51700 |
| CA-CP4 | Antioch Mill, CA | CA Cap-and-Invest | 2025 | Verified | 151700 | 95000 | 45510 | 106190 | 49490 | 56700 |
| CA-CP4 | Antioch Mill, CA | CA Cap-and-Invest | 2026 | Forecast | 150400 | 93500 | 0 | 150400 | 93500 | 56900 |
| CA-EY27 | Stockton Mill, CA | CA Cap-and-Invest | 2027 | Forecast | 204000 | 117000 | 0 | 204000 | 117000 | 87000 |
| CA-EY27 | Antioch Mill, CA | CA Cap-and-Invest | 2027 | Forecast | 151500 | 91500 | 0 | 151500 | 91500 | 60000 |
| WA-CP1 | Kelso Mill, WA | WA Cap-and-Invest | 2023 | Verified | 301400 | 283000 | 90420 | 210980 | 192580 | 18400 |
| WA-CP1 | Kelso Mill, WA | WA Cap-and-Invest | 2024 | Verified | 306900 | 282000 | 92070 | 214830 | 189930 | 24900 |
| WA-CP1 | Kelso Mill, WA | WA Cap-and-Invest | 2025 | Verified | 304200 | 280500 | 91260 | 212940 | 189240 | 23700 |
| WA-CP1 | Kelso Mill, WA | WA Cap-and-Invest | 2026 | Forecast | 309900 | 280500 | 0 | 309900 | 280500 | 29400 |
| WA-EY27 | Kelso Mill, WA | WA Cap-and-Invest | 2027 | Forecast | 313000 | 271000 | 0 | 313000 | 271000 | 42000 |
| EU-EY26 | Venray Mill, NL | EU ETS | 2026 | Forecast | 188000 | 121000 | 0 | 188000 | 121000 | 67000 |
| EU-EY27 | Venray Mill, NL | EU ETS | 2027 | Forecast | 185500 | 115500 | 0 | 185500 | 115500 | 70000 |
| Cover bucket | Period covered | Surrender date used | Net to cover - Rev 4 | Net to cover - Rev 3 |   |   |   |   |   |   |
| CA-CP4 | 4th period, 2024-26 | 2027-11-01 | 432300 | 434800 |   |   |   |   |   |   |
| CA-EY27 | 2027 emissions | 2028-11-01 | 147000 | 147000 |   |   |   |   |   |   |
| WA-CP1 | 1st period, 2023-26 | 2027-11-01 | 96400 | 95100 |   |   |   |   |   |   |
| WA-EY27 | 2027 emissions | 2028-11-01 | 42000 | 36500 |   |   |   |   |   |   |
| EU-EY26 | 2026 emissions | 2027-09-30 | 67000 | 67000 |   |   |   |   |   |   |
| EU-EY27 | 2027 emissions | 2028-09-30 | 70000 | 70000 |   |   |   |   |   |   |
| Notes |   |   |   |   |   |   |   |   |   |   |
| 1. Stockton 2026 forecast cut by 2,500 t from Rev 3: lower cogeneration run hours in Q4. |   |   |   |   |   |   |   |   |   |   |
| 2. Kelso 2026 forecast up 1,300 t and 2027 forecast up 5,500 t from Rev 3: No. 3 power boiler stays on natural gas while the recovery boiler is rebuilt (now through Q3 2027). |   |   |   |   |   |   |   |   |   |   |
| 3. November 2026 surrenders in California and Washington were completed from the set-aside accounts. The trading accounts were not used. |   |   |   |   |   |   |   |   |   |   |
| 4. The 24,000 CCOs in the trading account are inside the offset usage limit for CA-CP4. |   |   |   |   |   |   |   |   |   |   |
| 5. 2027-emission buckets use the first surrender date after the emission year for the full amount, per TRS-CR-014 section 2. |   |   |   |   |   |   |   |   |   |   |
