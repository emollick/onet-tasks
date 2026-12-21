# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MRN-FX-07\_pnl\_explain\_method\_v1.1.docx

[Open the file](inputs/MRN-FX-07_pnl_explain_method_v1.1.docx) · Word document, 38 KB

Larimer Global Payments, Inc. \| Market Risk \| Method note MRN-FX-07, version 1.1

Author: Opal Fields, Market Risk. Approved: Albert Knight, Head of Market Risk, 8 June 2026.  
Applies to: Business FX book, Denver (client forwards and options, and bank hedges).

#### 1. Reported P&L

Reported P&L for a trade on a day = closing MTM − opening MTM + cash posted that day, all from Halyard. A trade dealt that day has an opening MTM of zero. A trade that has left the book has a closing MTM of zero. Option premium is posted as cash on trade date, with no discounting. The day runs from one close (15:00 Denver) to the next, so Monday covers three calendar days.

#### 2. Valuation

These are the rules Halyard uses. A correct build agrees with Halyard to within about a dollar per trade when both read the same market data. All values are in USD, from Larimer’s side: BUY means Larimer buys currency 1, or owns the option. CALL and PUT refer to currency 1. Rate is the contract rate or the strike.

- **Forward rate F.** Spot + points. Points are linear in days from the spot date, starting from zero on the spot date. A value date on or before the spot date uses spot.

- **Discount factor DF.** exp(−z × days / 365), with days from close date to value date and z linear in days on the USD zero curve. Flat before the first pillar.

- **Forwards.** Convert the foreign currency leg to USD at F, net it against the USD leg, multiply by DF.

- **Options.** Black formula on F, European exercise, time = calendar days from close date to expiry / 365. DF runs to the value date. For pairs quoted as USD/xxx, divide the premium per unit by F to get USD. Use the ATM vol at the option’s expiry: linear in total variance (vol² × days) between pillars, flat vol before the first. Halyard carries no smile for this book.

- **On the day a trade settles or expires.** The closing value is the amount in EventCashUSD: the net of the two legs (or the option payoff) at EventRate, with no discounting. EventRate is the closing spot for a forward and the 10:00 New York cut for an option.

#### 3. Explain steps

Revalue each trade from the opening close to today’s close, changing one thing at a time in the order below and keeping each change. The bucket is the change in value at that step. The starting value is our own valuation at the opening close, not Halyard’s MTM.

| **Bucket**           | **Step**                                                                                                                                                    |
|----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Time                 | Move to today’s close date and spot date. Spot stays at the opening level. The opening points, zero curve and vols are read at the new, shorter day counts. |
| Spot delta           | After the time step, delta = \[value at spot +0.1% − value at spot −0.1%\] / (0.2% × opening spot), with points held. Multiply by the move in spot.         |
| Spot gamma           | Full revaluation for the move in spot, less spot delta.                                                                                                     |
| Rates                | Replace the opening points and USD zero curve with today’s.                                                                                                 |
| Vol                  | Replace the opening vols with today’s.                                                                                                                      |
| New and closed deals | See below.                                                                                                                                                  |
| Unexplained          | Reported P&L less the sum of the buckets above.                                                                                                             |

**New deals.** On trade date the whole of closing value plus premium goes to New and closed deals. The trade joins the other steps the next day.

**Early close-outs (Status CLOSED).** Run the steps to today’s close as if the trade were still live. The close-out cash less that closing value goes to New and closed deals.

**Settlements and expiries.** Run the steps with zero time left, F equal to spot and DF of 1. The spot step ends at EventRate. Rates and Vol are zero.

#### 4. Daily report

One row for each currency pair and a total. Columns, in this order: Reported P&L, New and closed deals, Time, Spot delta, Spot gamma, Rates, Vol, Explained, Unexplained, Flag. Trade detail has to be available behind each figure.

**Tolerance.** Flag any pair whose unexplained is more than \$5,000 in either direction on the day. A flagged item needs a short comment that names the trades and the likely cause. The weekly view is the sum of the daily buckets.

#### 5. Fields in the Halyard trade export

| **Field**               | **Meaning**                                                                                                                                                                |
|-------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Status                  | LIVE, SETTLED (forward reached value date), EXERCISED or EXPIRED (option), CLOSED (closed out early). Status is as of the export date. EventDate gives the day it changed. |
| Book                    | CLIENT or HEDGE (bank counterparties).                                                                                                                                     |
| Ccy1Amt, Ccy2Amt        | Contract amounts. For options, Ccy1Amt is the notional and Ccy2Amt is the amount at the strike.                                                                            |
| PremiumUSD              | Positive when Larimer receives it, negative when Larimer pays it.                                                                                                          |
| StrategyRef             | Links the two legs of a collar. The legs are separate trades for P&L.                                                                                                      |
| EventRate, EventCashUSD | Rate and cash at settlement, expiry or close-out. Close-outs are agreed as a cash amount, so EventRate is blank.                                                           |

## daily\_pnl\_wk\_20260713.xlsx

[Open the file](inputs/daily_pnl_wk_20260713.xlsx) · Excel workbook, 7 KB

**Sheet: Wk of 13 Jul**

| Business FX: reported daily P&amp;L by currency pair |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Larimer Global Payments, Inc.   Product Control   USD, change in MTM plus cash, from Halyard |   |   |   |   |   |   |
| Week of 13 July 2026. Prepared 07/20/2026, L. Yang |   |   |   |   |   |   |
| Pair | Mon 07/13 | Tue 07/14 | Wed 07/15 | Thu 07/16 | Fri 07/17 | Week |
| EURUSD | 7804.79 | -13441.9 | 993.68 | 4873.74 | -2178.03 | -1947.76 |
| GBPUSD | 1453.28 | -2099.58 | 730.27 | 1238.83 | -565.21 | 757.59 |
| USDCAD | 2834.82 | -3709.66 | -2714.56 | 5775.05 | -1464.34 | 721.31 |
| USDMXN | 12788.4 | -18884.9 | 67212.4 | 11820.6 | -24385.7 | 48550.7 |
| USDJPY | 2307.14 | -1818.65 | -2659.75 | 5471.29 | -86.95 | 3213.08 |
| Total | 27188.5 | -39954.8 | 63562 | 29179.5 | -28680.3 | 51294.9 |
| Comment |   |   |   |   |   |   |
| Wed 07/15 and Thu 07/16, USDMXN: no explanation available from this sheet. Query open with desk (A. Garrett) and Market Risk. |   |   |   |   |   |   |

## fx\_market\_closes\_20260710\_20260717.xlsx

[Open the file](inputs/fx_market_closes_20260710_20260717.xlsx) · Excel workbook, 26 KB

**Sheet: Spot**

| FX spot mid, 15:00 Denver close |   |   |   |
|---|---|---|---|
| COBDate | Pair | Spot mid | SpotDate |
| 2026-07-10 | EURUSD | 1.1712 | 2026-07-14 |
| 2026-07-10 | GBPUSD | 1.3486 | 2026-07-14 |
| 2026-07-10 | USDCAD | 1.3684 | 2026-07-13 |
| 2026-07-10 | USDMXN | 17.624 | 2026-07-14 |
| 2026-07-10 | USDJPY | 154.82 | 2026-07-14 |
| 2026-07-13 | EURUSD | 1.1698 | 2026-07-15 |
| 2026-07-13 | GBPUSD | 1.3459 | 2026-07-15 |
| 2026-07-13 | USDCAD | 1.3702 | 2026-07-14 |
| 2026-07-13 | USDMXN | 17.6815 | 2026-07-15 |
| 2026-07-13 | USDJPY | 155.36 | 2026-07-15 |
| 2026-07-14 | EURUSD | 1.1745 | 2026-07-16 |
| 2026-07-14 | GBPUSD | 1.3521 | 2026-07-16 |
| 2026-07-14 | USDCAD | 1.3671 | 2026-07-15 |
| 2026-07-14 | USDMXN | 17.593 | 2026-07-16 |
| 2026-07-14 | USDJPY | 154.91 | 2026-07-16 |
| 2026-07-15 | EURUSD | 1.1731 | 2026-07-17 |
| 2026-07-15 | GBPUSD | 1.3507 | 2026-07-17 |
| 2026-07-15 | USDCAD | 1.3655 | 2026-07-16 |
| 2026-07-15 | USDMXN | 17.862 | 2026-07-17 |
| 2026-07-15 | USDJPY | 154.27 | 2026-07-17 |
| 2026-07-16 | EURUSD | 1.1684 | 2026-07-20 |
| 2026-07-16 | GBPUSD | 1.3442 | 2026-07-20 |
| 2026-07-16 | USDCAD | 1.369 | 2026-07-17 |
| 2026-07-16 | USDMXN | 17.9475 | 2026-07-20 |
| 2026-07-16 | USDJPY | 155.08 | 2026-07-21 |
| 2026-07-17 | EURUSD | 1.1702 | 2026-07-21 |
| 2026-07-17 | GBPUSD | 1.3468 | 2026-07-21 |
| 2026-07-17 | USDCAD | 1.3678 | 2026-07-20 |
| 2026-07-17 | USDMXN | 17.839 | 2026-07-21 |
| 2026-07-17 | USDJPY | 154.66 | 2026-07-22 |

**Sheet: FwdPoints**

| Forward points mid, 15:00 Denver close. Outright = spot + points / points per 1.00 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| COBDate | Pair | Tenor | ValueDate | Days from spot | Points mid | Points per 1.00 |
| 2026-07-10 | EURUSD | 1W | 2026-07-21 | 7 | 3.75 | 10000 |
| 2026-07-10 | EURUSD | 2W | 2026-07-28 | 14 | 7.5 | 10000 |
| 2026-07-10 | EURUSD | 1M | 2026-08-14 | 31 | 16.42 | 10000 |
| 2026-07-10 | EURUSD | 2M | 2026-09-14 | 62 | 32.25 | 10000 |
| 2026-07-10 | EURUSD | 3M | 2026-10-14 | 92 | 47.03 | 10000 |
| 2026-07-10 | EURUSD | 6M | 2027-01-14 | 184 | 88.9 | 10000 |
| 2026-07-10 | EURUSD | 9M | 2027-04-14 | 274 | 125.6 | 10000 |
| 2026-07-10 | EURUSD | 1Y | 2027-07-14 | 365 | 157.88 | 10000 |
| 2026-07-10 | GBPUSD | 1W | 2026-07-21 | 7 | 0.02 | 10000 |
| 2026-07-10 | GBPUSD | 2W | 2026-07-28 | 14 | 0.1 | 10000 |
| 2026-07-10 | GBPUSD | 1M | 2026-08-14 | 31 | 0.46 | 10000 |
| 2026-07-10 | GBPUSD | 2M | 2026-09-14 | 62 | 1.35 | 10000 |
| 2026-07-10 | GBPUSD | 3M | 2026-10-14 | 92 | 2.72 | 10000 |
| 2026-07-10 | GBPUSD | 6M | 2027-01-14 | 184 | 6.12 | 10000 |
| 2026-07-10 | GBPUSD | 9M | 2027-04-14 | 274 | 9.22 | 10000 |
| 2026-07-10 | GBPUSD | 1Y | 2027-07-14 | 365 | 10.66 | 10000 |
| 2026-07-10 | USDCAD | 1W | 2026-07-20 | 7 | -3.57 | 10000 |
| 2026-07-10 | USDCAD | 2W | 2026-07-27 | 14 | -7.13 | 10000 |
| 2026-07-10 | USDCAD | 1M | 2026-08-13 | 31 | -15.56 | 10000 |
| 2026-07-10 | USDCAD | 2M | 2026-09-14 | 63 | -30.88 | 10000 |
| 2026-07-10 | USDCAD | 3M | 2026-10-13 | 92 | -44.08 | 10000 |
| 2026-07-10 | USDCAD | 6M | 2027-01-13 | 184 | -81.16 | 10000 |
| 2026-07-10 | USDCAD | 9M | 2027-04-13 | 274 | -111.61 | 10000 |
| 2026-07-10 | USDCAD | 1Y | 2027-07-13 | 365 | -136.02 | 10000 |
| 2026-07-10 | USDMXN | 1W | 2026-07-21 | 7 | 107.9 | 10000 |
| 2026-07-10 | USDMXN | 2W | 2026-07-28 | 14 | 215.8 | 10000 |
| 2026-07-10 | USDMXN | 1M | 2026-08-14 | 31 | 476.6 | 10000 |
| 2026-07-10 | USDMXN | 2M | 2026-09-14 | 62 | 954.9 | 10000 |
| 2026-07-10 | USDMXN | 3M | 2026-10-14 | 92 | 1413.8 | 10000 |
| 2026-07-10 | USDMXN | 6M | 2027-01-14 | 184 | 2848 | 10000 |
| 2026-07-10 | USDMXN | 9M | 2027-04-14 | 274 | 4297.1 | 10000 |
| 2026-07-10 | USDMXN | 1Y | 2027-07-14 | 365 | 5805.5 | 10000 |
| 2026-07-10 | USDJPY | 1W | 2026-07-21 | 7 | -8.46 | 100 |
| 2026-07-10 | USDJPY | 2W | 2026-07-28 | 14 | -16.91 | 100 |
| 2026-07-10 | USDJPY | 1M | 2026-08-14 | 31 | -37.04 | 100 |
| 2026-07-10 | USDJPY | 2M | 2026-09-14 | 62 | -72.39 | 100 |
| 2026-07-10 | USDJPY | 3M | 2026-10-14 | 92 | -105 | 100 |
| 2026-07-10 | USDJPY | 6M | 2027-01-14 | 184 | -196.2 | 100 |
| 2026-07-10 | USDJPY | 9M | 2027-04-14 | 274 | -275.41 | 100 |
| 2026-07-10 | USDJPY | 1Y | 2027-07-14 | 365 | -347.33 | 100 |
| 2026-07-13 | EURUSD | 1W | 2026-07-22 | 7 | 3.75 | 10000 |
| 2026-07-13 | EURUSD | 2W | 2026-07-29 | 14 | 7.5 | 10000 |
| 2026-07-13 | EURUSD | 1M | 2026-08-17 | 33 | 17.49 | 10000 |
| 2026-07-13 | EURUSD | 2M | 2026-09-15 | 62 | 32.26 | 10000 |
| 2026-07-13 | EURUSD | 3M | 2026-10-15 | 92 | 47.09 | 10000 |
| 2026-07-13 | EURUSD | 6M | 2027-01-15 | 184 | 88.97 | 10000 |
| 2026-07-13 | EURUSD | 9M | 2027-04-15 | 274 | 125.63 | 10000 |
| 2026-07-13 | EURUSD | 1Y | 2027-07-15 | 365 | 158.16 | 10000 |
| 2026-07-13 | GBPUSD | 1W | 2026-07-22 | 7 | 0.03 | 10000 |
| 2026-07-13 | GBPUSD | 2W | 2026-07-29 | 14 | 0.13 | 10000 |
| 2026-07-13 | GBPUSD | 1M | 2026-08-17 | 33 | 0.58 | 10000 |
| 2026-07-13 | GBPUSD | 2M | 2026-09-15 | 62 | 1.55 | 10000 |
| 2026-07-13 | GBPUSD | 3M | 2026-10-15 | 92 | 3.1 | 10000 |
| 2026-07-13 | GBPUSD | 6M | 2027-01-15 | 184 | 6.92 | 10000 |
| 2026-07-13 | GBPUSD | 9M | 2027-04-15 | 274 | 10.31 | 10000 |
| 2026-07-13 | GBPUSD | 1Y | 2027-07-15 | 365 | 12.39 | 10000 |
| 2026-07-13 | USDCAD | 1W | 2026-07-21 | 7 | -3.58 | 10000 |
| 2026-07-13 | USDCAD | 2W | 2026-07-28 | 14 | -7.15 | 10000 |

… (182 more rows in the original file)

**Sheet: USD\_Zero**

| USD SOFR zero curve, continuously compounded, ACT/365 |   |   |   |   |
|---|---|---|---|---|
| COBDate | Tenor | MaturityDate | Days from COB | Zero rate % |
| 2026-07-10 | 1W | 2026-07-17 | 7 | 3.629 |
| 2026-07-10 | 2W | 2026-07-24 | 14 | 3.629 |
| 2026-07-10 | 1M | 2026-08-10 | 31 | 3.62 |
| 2026-07-10 | 2M | 2026-09-10 | 62 | 3.599 |
| 2026-07-10 | 3M | 2026-10-13 | 95 | 3.58 |
| 2026-07-10 | 6M | 2027-01-11 | 185 | 3.52 |
| 2026-07-10 | 9M | 2027-04-12 | 276 | 3.471 |
| 2026-07-10 | 1Y | 2027-07-12 | 367 | 3.429 |
| 2026-07-13 | 1W | 2026-07-20 | 7 | 3.632 |
| 2026-07-13 | 2W | 2026-07-27 | 14 | 3.633 |
| 2026-07-13 | 1M | 2026-08-13 | 31 | 3.625 |
| 2026-07-13 | 2M | 2026-09-14 | 63 | 3.605 |
| 2026-07-13 | 3M | 2026-10-13 | 92 | 3.588 |
| 2026-07-13 | 6M | 2027-01-13 | 184 | 3.528 |
| 2026-07-13 | 9M | 2027-04-13 | 274 | 3.478 |
| 2026-07-13 | 1Y | 2027-07-13 | 365 | 3.438 |
| 2026-07-14 | 1W | 2026-07-21 | 7 | 3.628 |
| 2026-07-14 | 2W | 2026-07-28 | 14 | 3.625 |
| 2026-07-14 | 1M | 2026-08-14 | 31 | 3.612 |
| 2026-07-14 | 2M | 2026-09-14 | 62 | 3.587 |
| 2026-07-14 | 3M | 2026-10-14 | 92 | 3.564 |
| 2026-07-14 | 6M | 2027-01-14 | 184 | 3.503 |
| 2026-07-14 | 9M | 2027-04-14 | 274 | 3.451 |
| 2026-07-14 | 1Y | 2027-07-14 | 365 | 3.413 |
| 2026-07-15 | 1W | 2026-07-22 | 7 | 3.628 |
| 2026-07-15 | 2W | 2026-07-29 | 14 | 3.628 |
| 2026-07-15 | 1M | 2026-08-17 | 33 | 3.617 |
| 2026-07-15 | 2M | 2026-09-15 | 62 | 3.593 |
| 2026-07-15 | 3M | 2026-10-15 | 92 | 3.574 |
| 2026-07-15 | 6M | 2027-01-15 | 184 | 3.51 |
| 2026-07-15 | 9M | 2027-04-15 | 274 | 3.46 |
| 2026-07-15 | 1Y | 2027-07-15 | 365 | 3.42 |
| 2026-07-16 | 1W | 2026-07-23 | 7 | 3.627 |
| 2026-07-16 | 2W | 2026-07-30 | 14 | 3.622 |
| 2026-07-16 | 1M | 2026-08-17 | 32 | 3.609 |
| 2026-07-16 | 2M | 2026-09-16 | 62 | 3.586 |
| 2026-07-16 | 3M | 2026-10-16 | 92 | 3.562 |
| 2026-07-16 | 6M | 2027-01-19 | 187 | 3.499 |
| 2026-07-16 | 9M | 2027-04-16 | 274 | 3.448 |
| 2026-07-16 | 1Y | 2027-07-16 | 365 | 3.41 |
| 2026-07-17 | 1W | 2026-07-24 | 7 | 3.627 |
| 2026-07-17 | 2W | 2026-07-31 | 14 | 3.625 |
| 2026-07-17 | 1M | 2026-08-17 | 31 | 3.612 |
| 2026-07-17 | 2M | 2026-09-17 | 62 | 3.589 |
| 2026-07-17 | 3M | 2026-10-19 | 94 | 3.569 |
| 2026-07-17 | 6M | 2027-01-19 | 186 | 3.505 |
| 2026-07-17 | 9M | 2027-04-19 | 276 | 3.456 |
| 2026-07-17 | 1Y | 2027-07-19 | 367 | 3.415 |

**Sheet: ATM\_Vol**

| ATM implied vol mid, 15:00 Denver close, % per year |   |   |   |   |   |
|---|---|---|---|---|---|
| COBDate | Pair | Tenor | ExpiryDate | Days from COB | ATM vol mid % |
| 2026-07-10 | EURUSD | 1W | 2026-07-17 | 7 | 5.88 |
| 2026-07-10 | EURUSD | 2W | 2026-07-24 | 14 | 6 |
| 2026-07-10 | EURUSD | 1M | 2026-08-12 | 33 | 6.15 |
| 2026-07-10 | EURUSD | 2M | 2026-09-10 | 62 | 6.3 |
| 2026-07-10 | EURUSD | 3M | 2026-10-09 | 91 | 6.47 |
| 2026-07-10 | EURUSD | 6M | 2027-01-12 | 186 | 6.75 |
| 2026-07-10 | EURUSD | 9M | 2027-04-12 | 276 | 6.95 |
| 2026-07-10 | EURUSD | 1Y | 2027-07-12 | 367 | 7.08 |
| 2026-07-10 | GBPUSD | 1W | 2026-07-17 | 7 | 6.58 |
| 2026-07-10 | GBPUSD | 2W | 2026-07-24 | 14 | 6.68 |
| 2026-07-10 | GBPUSD | 1M | 2026-08-12 | 33 | 6.85 |
| 2026-07-10 | GBPUSD | 2M | 2026-09-10 | 62 | 6.98 |
| 2026-07-10 | GBPUSD | 3M | 2026-10-09 | 91 | 7.17 |
| 2026-07-10 | GBPUSD | 6M | 2027-01-12 | 186 | 7.48 |
| 2026-07-10 | GBPUSD | 9M | 2027-04-12 | 276 | 7.75 |
| 2026-07-10 | GBPUSD | 1Y | 2027-07-12 | 367 | 7.88 |
| 2026-07-10 | USDCAD | 1W | 2026-07-17 | 7 | 4.68 |
| 2026-07-10 | USDCAD | 2W | 2026-07-24 | 14 | 4.82 |
| 2026-07-10 | USDCAD | 1M | 2026-08-12 | 33 | 4.95 |
| 2026-07-10 | USDCAD | 2M | 2026-09-11 | 63 | 5.1 |
| 2026-07-10 | USDCAD | 3M | 2026-10-09 | 91 | 5.2 |
| 2026-07-10 | USDCAD | 6M | 2027-01-12 | 186 | 5.4 |
| 2026-07-10 | USDCAD | 9M | 2027-04-12 | 276 | 5.53 |
| 2026-07-10 | USDCAD | 1Y | 2027-07-12 | 367 | 5.65 |
| 2026-07-10 | USDMXN | 1W | 2026-07-17 | 7 | 9.6 |
| 2026-07-10 | USDMXN | 2W | 2026-07-24 | 14 | 9.78 |
| 2026-07-10 | USDMXN | 1M | 2026-08-12 | 33 | 10.08 |
| 2026-07-10 | USDMXN | 2M | 2026-09-10 | 62 | 10.47 |
| 2026-07-10 | USDMXN | 3M | 2026-10-09 | 91 | 10.73 |
| 2026-07-10 | USDMXN | 6M | 2027-01-12 | 186 | 11.48 |
| 2026-07-10 | USDMXN | 9M | 2027-04-12 | 276 | 11.98 |
| 2026-07-10 | USDMXN | 1Y | 2027-07-12 | 367 | 12.37 |
| 2026-07-10 | USDJPY | 1W | 2026-07-16 | 6 | 8.42 |
| 2026-07-10 | USDJPY | 2W | 2026-07-24 | 14 | 8.6 |
| 2026-07-10 | USDJPY | 1M | 2026-08-12 | 33 | 8.82 |
| 2026-07-10 | USDJPY | 2M | 2026-09-10 | 62 | 8.95 |
| 2026-07-10 | USDJPY | 3M | 2026-10-09 | 91 | 9.07 |
| 2026-07-10 | USDJPY | 6M | 2027-01-12 | 186 | 9.18 |
| 2026-07-10 | USDJPY | 9M | 2027-04-12 | 276 | 9.28 |
| 2026-07-10 | USDJPY | 1Y | 2027-07-12 | 367 | 9.38 |
| 2026-07-13 | EURUSD | 1W | 2026-07-20 | 7 | 5.96 |
| 2026-07-13 | EURUSD | 2W | 2026-07-27 | 14 | 6.04 |
| 2026-07-13 | EURUSD | 1M | 2026-08-13 | 31 | 6.21 |
| 2026-07-13 | EURUSD | 2M | 2026-09-11 | 60 | 6.33 |
| 2026-07-13 | EURUSD | 3M | 2026-10-13 | 92 | 6.5 |
| 2026-07-13 | EURUSD | 6M | 2027-01-13 | 184 | 6.76 |
| 2026-07-13 | EURUSD | 9M | 2027-04-13 | 274 | 7 |
| 2026-07-13 | EURUSD | 1Y | 2027-07-13 | 365 | 7.11 |
| 2026-07-13 | GBPUSD | 1W | 2026-07-20 | 7 | 6.71 |
| 2026-07-13 | GBPUSD | 2W | 2026-07-27 | 14 | 6.8 |
| 2026-07-13 | GBPUSD | 1M | 2026-08-13 | 31 | 6.95 |
| 2026-07-13 | GBPUSD | 2M | 2026-09-11 | 60 | 7.09 |
| 2026-07-13 | GBPUSD | 3M | 2026-10-13 | 92 | 7.25 |
| 2026-07-13 | GBPUSD | 6M | 2027-01-13 | 184 | 7.54 |
| 2026-07-13 | GBPUSD | 9M | 2027-04-13 | 274 | 7.79 |
| 2026-07-13 | GBPUSD | 1Y | 2027-07-13 | 365 | 7.96 |
| 2026-07-13 | USDCAD | 1W | 2026-07-20 | 7 | 4.76 |
| 2026-07-13 | USDCAD | 2W | 2026-07-27 | 14 | 4.84 |

… (182 more rows in the original file)

**Sheet: NYCut\_Fix**

| 10:00 New York option cut rates |   |   |
|---|---|---|
| Date | Pair | 10:00 NY rate |
| 2026-07-10 | EURUSD | 1.1719 |
| 2026-07-10 | GBPUSD | 1.3491 |
| 2026-07-10 | USDCAD | 1.3679 |
| 2026-07-10 | USDMXN | 17.6105 |
| 2026-07-10 | USDJPY | 154.95 |
| 2026-07-13 | EURUSD | 1.1704 |
| 2026-07-13 | GBPUSD | 1.3466 |
| 2026-07-13 | USDCAD | 1.3697 |
| 2026-07-13 | USDMXN | 17.659 |
| 2026-07-13 | USDJPY | 155.21 |
| 2026-07-14 | EURUSD | 1.1733 |
| 2026-07-14 | GBPUSD | 1.3508 |
| 2026-07-14 | USDCAD | 1.368 |
| 2026-07-14 | USDMXN | 17.6275 |
| 2026-07-14 | USDJPY | 155.04 |
| 2026-07-15 | EURUSD | 1.174 |
| 2026-07-15 | GBPUSD | 1.3516 |
| 2026-07-15 | USDCAD | 1.3662 |
| 2026-07-15 | USDMXN | 17.794 |
| 2026-07-15 | USDJPY | 154.48 |
| 2026-07-16 | EURUSD | 1.1697 |
| 2026-07-16 | GBPUSD | 1.3458 |
| 2026-07-16 | USDCAD | 1.3681 |
| 2026-07-16 | USDMXN | 17.912 |
| 2026-07-16 | USDJPY | 154.83 |
| 2026-07-17 | EURUSD | 1.1695 |
| 2026-07-17 | GBPUSD | 1.3461 |
| 2026-07-17 | USDCAD | 1.3685 |
| 2026-07-17 | USDMXN | 17.8765 |
| 2026-07-17 | USDJPY | 154.79 |

## fx\_mtm\_history\_20260710\_20260717.csv

[Open the file](inputs/fx_mtm_history_20260710_20260717.csv) · CSV table, 14 KB

| COBDate | TradeID | Book | Pair | Product | MTM\_USD | Cash\_USD | CashType |
|---|---|---|---|---|---|---|---|
| 07/10/2026 | BFX-041221 | CLIENT | EURUSD | FWD | 27116.91 | 0.00 |   |
| 07/10/2026 | BFX-041228 | HEDGE | EURUSD | FWD | -19369.22 | 0.00 |   |
| 07/10/2026 | BFX-041728 | CLIENT | USDMXN | FWD | -113.38 | 0.00 |   |
| 07/10/2026 | BFX-041734 | HEDGE | USDMXN | FWD | 1659.71 | 0.00 |   |
| 07/10/2026 | BFX-041843 | CLIENT | GBPUSD | FWD | 4274.49 | 0.00 |   |
| 07/10/2026 | BFX-041963 | CLIENT | USDJPY | FWD | 3812.01 | 0.00 |   |
| 07/10/2026 | BFX-042083 | CLIENT | USDMXN | PUT | -24110.98 | 0.00 |   |
| 07/10/2026 | BFX-042203 | CLIENT | EURUSD | FWD | 15417.58 | 0.00 |   |
| 07/10/2026 | BFX-042325 | CLIENT | USDMXN | FWD | -13886.86 | 0.00 |   |
| 07/10/2026 | BFX-042451 | CLIENT | GBPUSD | FWD | -7916.54 | 0.00 |   |
| 07/10/2026 | BFX-042458 | HEDGE | GBPUSD | FWD | 26665.68 | 0.00 |   |
| 07/10/2026 | BFX-042701 | CLIENT | GBPUSD | CALL | -6180.88 | 0.00 |   |
| 07/10/2026 | BFX-042702 | HEDGE | GBPUSD | CALL | 4635.66 | 0.00 |   |
| 07/10/2026 | BFX-042807 | CLIENT | USDCAD | FWD | 16312.56 | 0.00 |   |
| 07/10/2026 | BFX-042811 | HEDGE | USDCAD | FWD | -267.95 | 0.00 |   |
| 07/10/2026 | BFX-042835 | CLIENT | EURUSD | CALL | -528.04 | 0.00 |   |
| 07/10/2026 | BFX-042859 | CLIENT | USDJPY | FWD | -20928.37 | 0.00 |   |
| 07/10/2026 | BFX-042860 | HEDGE | USDJPY | FWD | 18916.45 | 0.00 |   |
| 07/10/2026 | BFX-042971 | CLIENT | EURUSD | FWD | 4555.28 | 0.00 |   |
| 07/10/2026 | BFX-042980 | HEDGE | EURUSD | FWD | -8150.88 | 0.00 |   |
| 07/10/2026 | BFX-043106 | CLIENT | USDMXN | FWD | -13944.03 | 0.00 |   |
| 07/10/2026 | BFX-043124 | HEDGE | USDMXN | FWD | 59350.09 | 0.00 |   |
| 07/10/2026 | BFX-043233 | CLIENT | USDCAD | FWD | 32840.40 | 0.00 |   |
| 07/10/2026 | BFX-043254 | HEDGE | USDCAD | FWD | -15295.05 | 0.00 |   |
| 07/10/2026 | BFX-043340 | CLIENT | USDMXN | PUT | -51655.81 | 0.00 |   |
| 07/10/2026 | BFX-043344 | CLIENT | USDMXN | CALL | 20832.32 | 0.00 |   |
| 07/10/2026 | BFX-043367 | CLIENT | GBPUSD | FWD | 13528.85 | 0.00 |   |
| 07/10/2026 | BFX-043472 | CLIENT | EURUSD | FWD | 11538.39 | 0.00 |   |
| 07/10/2026 | BFX-043498 | CLIENT | USDJPY | FWD | -1032.33 | 0.00 |   |
| 07/10/2026 | BFX-043620 | CLIENT | EURUSD | CALL | -18174.60 | 0.00 |   |
| 07/10/2026 | BFX-043623 | CLIENT | EURUSD | PUT | 7924.48 | 0.00 |   |
| 07/10/2026 | BFX-043743 | CLIENT | GBPUSD | PUT | -5820.69 | 0.00 |   |
| 07/10/2026 | BFX-043769 | CLIENT | EURUSD | FWD | 12769.08 | 0.00 |   |
| 07/10/2026 | BFX-043857 | CLIENT | USDMXN | FWD | 11474.80 | 0.00 |   |
| 07/10/2026 | BFX-043877 | HEDGE | EURUSD | CALL | 23995.18 | 0.00 |   |
| 07/10/2026 | BFX-043895 | CLIENT | USDCAD | FWD | -4250.23 | 0.00 |   |
| 07/10/2026 | BFX-043982 | CLIENT | USDCAD | PUT | -18560.68 | 0.00 |   |
| 07/10/2026 | BFX-044006 | CLIENT | GBPUSD | FWD | -1096.21 | 0.00 |   |
| 07/10/2026 | BFX-044028 | CLIENT | USDMXN | PUT | -66177.68 | 0.00 |   |
| 07/10/2026 | BFX-044105 | HEDGE | USDMXN | FWD | -2554.47 | 0.00 |   |
| 07/10/2026 | BFX-044127 | HEDGE | USDMXN | PUT | 26789.98 | 0.00 |   |
| 07/10/2026 | BFX-044145 | CLIENT | EURUSD | FWD | 21348.70 | 0.00 |   |
| 07/10/2026 | BFX-044165 | HEDGE | EURUSD | FWD | 18833.70 | 0.00 |   |
| 07/10/2026 | BFX-044254 | CLIENT | USDCAD | FWD | 633.47 | 0.00 |   |
| 07/10/2026 | BFX-044397 | CLIENT | USDJPY | FWD | 7255.85 | 0.00 |   |
| 07/13/2026 | BFX-041221 | CLIENT | EURUSD | FWD | 0.00 | 28875.00 | SETTLE |
| 07/13/2026 | BFX-041228 | HEDGE | EURUSD | FWD | 0.00 | -21125.00 | SETTLE |
| 07/13/2026 | BFX-041728 | CLIENT | USDMXN | FWD | 4913.22 | 0.00 |   |
| 07/13/2026 | BFX-041734 | HEDGE | USDMXN | FWD | -2827.86 | 0.00 |   |
| 07/13/2026 | BFX-041843 | CLIENT | GBPUSD | FWD | 5949.10 | 0.00 |   |
| 07/13/2026 | BFX-041963 | CLIENT | USDJPY | FWD | 8040.57 | 0.00 |   |
| 07/13/2026 | BFX-042083 | CLIENT | USDMXN | PUT | -20924.10 | 0.00 |   |
| 07/13/2026 | BFX-042203 | CLIENT | EURUSD | FWD | 16639.84 | 0.00 |   |
| 07/13/2026 | BFX-042325 | CLIENT | USDMXN | FWD | -6408.94 | 0.00 |   |
| 07/13/2026 | BFX-042451 | CLIENT | GBPUSD | FWD | -4034.03 | 0.00 |   |
| 07/13/2026 | BFX-042458 | HEDGE | GBPUSD | FWD | 21850.83 | 0.00 |   |
| 07/13/2026 | BFX-042701 | CLIENT | GBPUSD | CALL | -3139.42 | 0.00 |   |
| 07/13/2026 | BFX-042702 | HEDGE | GBPUSD | CALL | 2354.56 | 0.00 |   |
| 07/13/2026 | BFX-042807 | CLIENT | USDCAD | FWD | 13948.27 | 0.00 |   |

… (204 more rows in the original file)

## fx\_trades\_asof\_20260717.csv

[Open the file](inputs/fx_trades_asof_20260717.csv) · CSV table, 8 KB

| TradeID | Status | TradeDate | Book | CptyCode | CptyName | Product | Pair | Side | Ccy1 | Ccy1Amt | Ccy2 | Ccy2Amt | Rate | ExpiryDate | ValueDate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BFX-041221 | SETTLED | 01/14/2026 | CLIENT | CL-20418 | Sawatch Outdoor Supply | FWD | EURUSD | SELL | EUR | 1250000.00 | USD | 1491125.00 | 1.1929 |   | 07/13/2026 |
| BFX-041228 | SETTLED | 01/14/2026 | HEDGE | BK-07 | Banque Valmont | FWD | EURUSD | BUY | EUR | 1250000.00 | USD | 1483375.00 | 1.1867 |   | 07/13/2026 |
| BFX-041728 | SETTLED | 02/12/2026 | CLIENT | CL-20671 | Peralta Produce Importers | FWD | USDMXN | BUY | USD | 1588490.25 | MXN | 28000000.00 | 17.6268 |   | 07/15/2026 |
| BFX-041734 | SETTLED | 02/12/2026 | HEDGE | BK-15 | Banco Cordero | FWD | USDMXN | SELL | USD | 1416735.61 | MXN | 25000000.00 | 17.6462 |   | 07/15/2026 |
| BFX-041843 | SETTLED | 02/18/2026 | CLIENT | CL-21140 | Granite Peak Instruments | FWD | GBPUSD | SELL | GBP | 620000.00 | USD | 840410.00 | 1.3555 |   | 07/17/2026 |
| BFX-041963 | LIVE | 02/25/2026 | CLIENT | CL-20811 | Alameda Tile &amp; Stone | FWD | USDJPY | BUY | USD | 1202782.65 | JPY | 185000000.00 | 153.81 |   | 08/27/2026 |
| BFX-042083 | LIVE | 03/04/2026 | CLIENT | CL-20917 | Cordillera Auto Parts | PUT | USDMXN | SELL | USD | 2586206.90 | MXN | 45000000.00 | 17.4000 | 09/08/2026 | 09/10/2026 |
| BFX-042203 | LIVE | 03/11/2026 | CLIENT | CL-20745 | Bergstrom Dental Implants | FWD | EURUSD | SELL | EUR | 840000.00 | USD | 1000020.00 | 1.1905 |   | 07/31/2026 |
| BFX-042325 | LIVE | 03/18/2026 | CLIENT | CL-21102 | Ibarra Foodservice | FWD | USDMXN | BUY | USD | 2359205.96 | MXN | 42000000.00 | 17.8026 |   | 08/31/2026 |
| BFX-042451 | LIVE | 03/25/2026 | CLIENT | CL-20702 | Tincup Cycle Works | FWD | GBPUSD | SELL | GBP | 1450000.00 | USD | 1947640.00 | 1.3432 |   | 08/28/2026 |
| BFX-042458 | LIVE | 03/25/2026 | HEDGE | BK-03 | Harcourt Lyle Bank | FWD | GBPUSD | BUY | GBP | 1800000.00 | USD | 2400840.00 | 1.3338 |   | 08/28/2026 |
| BFX-042701 | EXERCISED | 04/08/2026 | CLIENT | CL-20533 | Kiowa Machine Tool | CALL | GBPUSD | SELL | GBP | 1000000.00 | USD | 1345000.00 | 1.3450 | 07/15/2026 | 07/17/2026 |
| BFX-042702 | EXERCISED | 04/08/2026 | HEDGE | BK-11 | First Tidewater Bank NA | CALL | GBPUSD | BUY | GBP | 750000.00 | USD | 1008750.00 | 1.3450 | 07/15/2026 | 07/17/2026 |
| BFX-042807 | SETTLED | 04/14/2026 | CLIENT | CL-21004 | High Plains Seed Co-op | FWD | USDCAD | SELL | USD | 1737619.46 | CAD | 2400000.00 | 1.3812 |   | 07/14/2026 |
| BFX-042811 | SETTLED | 04/14/2026 | HEDGE | BK-11 | First Tidewater Bank NA | FWD | USDCAD | BUY | USD | 1461347.36 | CAD | 2000000.00 | 1.3686 |   | 07/14/2026 |
| BFX-042835 | EXPIRED | 04/15/2026 | CLIENT | CL-20866 | Wynkoop Medical Devices | CALL | EURUSD | SELL | EUR | 1500000.00 | USD | 1777500.00 | 1.1850 | 07/17/2026 | 07/21/2026 |
| BFX-042859 | LIVE | 04/16/2026 | CLIENT | CL-21039 | Eldora Lift Systems | FWD | USDJPY | BUY | USD | 1539843.45 | JPY | 240000000.00 | 155.86 |   | 10/16/2026 |
| BFX-042860 | LIVE | 04/16/2026 | HEDGE | BK-11 | First Tidewater Bank NA | FWD | USDJPY | SELL | USD | 1932118.25 | JPY | 300000000.00 | 155.27 |   | 10/16/2026 |
| BFX-042971 | LIVE | 04/22/2026 | CLIENT | CL-20866 | Wynkoop Medical Devices | FWD | EURUSD | SELL | EUR | 2100000.00 | USD | 2472540.00 | 1.1774 |   | 09/30/2026 |
| BFX-042980 | LIVE | 04/22/2026 | HEDGE | BK-03 | Harcourt Lyle Bank | FWD | EURUSD | BUY | EUR | 2500000.00 | USD | 2946250.00 | 1.1785 |   | 09/30/2026 |
| BFX-043106 | LIVE | 04/29/2026 | CLIENT | CL-20671 | Peralta Produce Importers | FWD | USDMXN | BUY | USD | 3085588.62 | MXN | 55000000.00 | 17.8248 |   | 09/30/2026 |
| BFX-043124 | LIVE | 04/30/2026 | HEDGE | BK-15 | Banco Cordero | FWD | USDMXN | SELL | USD | 4448744.90 | MXN | 80000000.00 | 17.9826 |   | 09/30/2026 |
| BFX-043233 | LIVE | 05/06/2026 | CLIENT | CL-21004 | High Plains Seed Co-op | FWD | USDCAD | SELL | USD | 2603789.96 | CAD | 3600000.00 | 1.3826 |   | 09/15/2026 |
| BFX-043254 | LIVE | 05/07/2026 | HEDGE | BK-03 | Harcourt Lyle Bank | FWD | USDCAD | BUY | USD | 2181976.87 | CAD | 3000000.00 | 1.3749 |   | 09/15/2026 |
| BFX-043340 | LIVE | 05/12/2026 | CLIENT | CL-20671 | Peralta Produce Importers | PUT | USDMXN | SELL | USD | 3428571.43 | MXN | 60000000.00 | 17.5000 | 10/14/2026 | 10/16/2026 |
| BFX-043344 | LIVE | 05/12/2026 | CLIENT | CL-20671 | Peralta Produce Importers | CALL | USDMXN | BUY | USD | 3225806.45 | MXN | 60000000.00 | 18.6000 | 10/14/2026 | 10/16/2026 |
| BFX-043367 | LIVE | 05/13/2026 | CLIENT | CL-20533 | Kiowa Machine Tool | FWD | GBPUSD | BUY | GBP | 900000.00 | USD | 1200330.00 | 1.3337 |   | 10/15/2026 |
| BFX-043472 | LIVE | 05/19/2026 | CLIENT | CL-20418 | Sawatch Outdoor Supply | FWD | EURUSD | SELL | EUR | 1600000.00 | USD | 1895680.00 | 1.1848 |   | 11/18/2026 |
| BFX-043498 | CLOSED | 05/20/2026 | CLIENT | CL-20811 | Alameda Tile &amp; Stone | FWD | USDJPY | BUY | USD | 624755.95 | JPY | 96000000.00 | 153.66 |   | 11/20/2026 |
| BFX-043620 | LIVE | 05/27/2026 | CLIENT | CL-20702 | Tincup Cycle Works | CALL | EURUSD | SELL | EUR | 1200000.00 | USD | 1416000.00 | 1.1800 | 10/28/2026 | 10/30/2026 |
| BFX-043623 | LIVE | 05/27/2026 | CLIENT | CL-20702 | Tincup Cycle Works | PUT | EURUSD | BUY | EUR | 1200000.00 | USD | 1380000.00 | 1.1500 | 10/28/2026 | 10/30/2026 |
| BFX-043743 | LIVE | 06/03/2026 | CLIENT | CL-21140 | Granite Peak Instruments | PUT | GBPUSD | SELL | GBP | 850000.00 | USD | 1126250.00 | 1.3250 | 09/15/2026 | 09/17/2026 |
| BFX-043769 | LIVE | 06/04/2026 | CLIENT | CL-21140 | Granite Peak Instruments | FWD | EURUSD | BUY | EUR | 975000.00 | USD | 1130707.50 | 1.1597 |   | 08/14/2026 |
| BFX-043857 | LIVE | 06/09/2026 | CLIENT | CL-20917 | Cordillera Auto Parts | FWD | USDMXN | BUY | USD | 2055978.96 | MXN | 36500000.00 | 17.7531 |   | 12/10/2026 |
| BFX-043877 | LIVE | 06/10/2026 | HEDGE | BK-07 | Banque Valmont | CALL | EURUSD | BUY | EUR | 2000000.00 | USD | 2360000.00 | 1.1800 | 09/30/2026 | 10/02/2026 |
| BFX-043895 | LIVE | 06/11/2026 | CLIENT | CL-21039 | Eldora Lift Systems | FWD | USDCAD | BUY | USD | 1280925.19 | CAD | 1750000.00 | 1.3662 |   | 12/11/2026 |
| BFX-043982 | LIVE | 06/16/2026 | CLIENT | CL-21004 | High Plains Seed Co-op | PUT | USDCAD | SELL | USD | 2000000.00 | CAD | 2720000.00 | 1.3600 | 10/15/2026 | 10/16/2026 |
| BFX-044006 | LIVE | 06/17/2026 | CLIENT | CL-20702 | Tincup Cycle Works | FWD | GBPUSD | SELL | GBP | 1100000.00 | USD | 1482910.00 | 1.3481 |   | 12/18/2026 |
| BFX-044028 | LIVE | 06/18/2026 | CLIENT | CL-21102 | Ibarra Foodservice | PUT | USDMXN | SELL | USD | 2954545.45 | MXN | 52000000.00 | 17.6000 | 12/15/2026 | 12/17/2026 |
| BFX-044105 | LIVE | 06/22/2026 | HEDGE | BK-07 | Banque Valmont | FWD | USDMXN | SELL | USD | 2242957.11 | MXN | 40000000.00 | 17.8336 |   | 12/10/2026 |
| BFX-044127 | LIVE | 06/23/2026 | HEDGE | BK-15 | Banco Cordero | PUT | USDMXN | BUY | USD | 2873563.22 | MXN | 50000000.00 | 17.4000 | 09/08/2026 | 09/10/2026 |
| BFX-044145 | LIVE | 06/24/2026 | CLIENT | CL-21039 | Eldora Lift Systems | FWD | EURUSD | SELL | EUR | 3250000.00 | USD | 3859050.00 | 1.1874 |   | 01/29/2027 |
| BFX-044165 | LIVE | 06/25/2026 | HEDGE | BK-07 | Banque Valmont | FWD | EURUSD | BUY | EUR | 3000000.00 | USD | 3522900.00 | 1.1743 |   | 01/29/2027 |
| BFX-044254 | LIVE | 06/30/2026 | CLIENT | CL-20533 | Kiowa Machine Tool | FWD | USDCAD | BUY | USD | 497694.50 | CAD | 680000.00 | 1.3663 |   | 07/20/2026 |
| BFX-044397 | LIVE | 07/08/2026 | CLIENT | CL-21140 | Granite Peak Instruments | FWD | USDJPY | SELL | USD | 772300.17 | JPY | 120000000.00 | 155.38 |   | 09/30/2026 |
| BFX-044490 | LIVE | 07/13/2026 | CLIENT | CL-20745 | Bergstrom Dental Implants | FWD | EURUSD | SELL | EUR | 1150000.00 | USD | 1359875.00 | 1.1825 |   | 12/15/2026 |
| BFX-044510 | LIVE | 07/14/2026 | HEDGE | BK-03 | Harcourt Lyle Bank | FWD | EURUSD | BUY | EUR | 1500000.00 | USD | 1774650.00 | 1.1831 |   | 12/15/2026 |
| BFX-044533 | LIVE | 07/15/2026 | CLIENT | CL-21102 | Ibarra Foodservice | FWD | USDMXN | BUY | USD | 1006621.33 | MXN | 18000000.00 | 17.8816 |   | 10/15/2026 |
| BFX-044552 | LIVE | 07/16/2026 | HEDGE | BK-15 | Banco Cordero | PUT | USDMXN | BUY | USD | 2272727.27 | MXN | 40000000.00 | 17.6000 | 12/15/2026 | 12/17/2026 |
| BFX-044572 | LIVE | 07/17/2026 | CLIENT | CL-20702 | Tincup Cycle Works | CALL | GBPUSD | SELL | GBP | 1300000.00 | USD | 1781000.00 | 1.3700 | 11/17/2026 | 11/19/2026 |
| BFX-044578 | LIVE | 07/17/2026 | CLIENT | CL-20702 | Tincup Cycle Works | PUT | GBPUSD | BUY | GBP | 1300000.00 | USD | 1722500.00 | 1.3250 | 11/17/2026 | 11/19/2026 |

… (more columns in the original file)
