# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Confirm\_SABR\_G26-016.pdf

[Open the file](inputs/Confirm_SABR_G26-016.pdf) · PDF, 4 KB

```
SABAL RIDGE ENERGY MARKETING, LLC
Confirmation of Commodity Basis Swap Transaction
To: Big Bend Public Power Agency, Tallahassee, Florida
Attention: Risk Management
This Confirmation sets out the terms of the Transaction entered into between us on the Trade Date below. It
supplements, and is subject to, the ISDA Master Agreement between the parties dated as of October 12, 2026.
Seller ref. / Buyer ref.
SR-26-40417 / G26-016
Trade Date
October 15, 2026
Commodity
Natural gas
Notional Quantity
15,000 MMBtu per day, every calendar day
Total Notional Quantity
1,815,000 MMBtu
Effective Date
December 1, 2026
Termination Date
March 31, 2027
Determination Periods
Each calendar month from December 2026 through March 2027
Fixed Price Payer (Buyer)
Big Bend Public Power Agency
Fixed Price
USD 0.2125 per MMBtu
Floating Price Payer (Seller)
Sabal Ridge Energy Marketing, LLC
Floating Price
For each Determination Period, the Index Price minus the NYMEX
Price
Index Price
The Florida Gas Transmission, Zone 3 index published in the
first-of-the-month issue of Inside FERC's Gas Market Report for that
month
NYMEX Price
The settlement price of the NYMEX Henry Hub Natural Gas Futures
contract for that month on its last trading day
Payment Dates
The fifth Business Day of each Determination Period
Settlement
Cash, net
Credit terms
Unsecured threshold USD 2,000,000 each way, per Schedule to the
Master Agreement
If for a Determination Period the Floating Price exceeds the Fixed Price, Seller pays Buyer the difference
multiplied by the Notional Quantity for that period. If the Fixed Price exceeds the Floating Price, Buyer pays
Seller.
Sabal Ridge Energy Marketing, LLC
Big Bend Public Power Agency
By: /s/ Marisol Bell
By: /s/ Debra Johnston
VP, Contract Administration
October 16, 2026
Chief Financial Officer
October 19, 2026
```

## GasHedge\_MTM\_VaR\_v3.4.xlsx

[Open the file](inputs/GasHedge_MTM_VaR_v3.4.xlsx) · Excel workbook, 78 KB

**Sheet: Notes**

| Gas Hedge Book: MTM and VaR Model, v3.4 |   |
|---|---|
| Owner | Risk Management, Big Bend Public Power Agency |
| Model ID | RM-004 (Tier 1, month-end reporting) |
| Maintained by | K. Reid |
| Purpose | Month-end fair value, Henry Hub delta and value-at-risk for the agency's financial natural gas hedges. Feeds the Risk Oversight Committee (ROC) packet and the counterparty credit report. |
| TABS |   |
| Inputs | Valuation date and model parameters. Blue on yellow = typed input. Everything in black is a formula. |
| Calendar | NYMEX Henry Hub (NG) last trade dates and swap payment dates by contract month. |
| Curve | Henry Hub settlements and zero rates at the valuation date, first live contract at the top. |
| Trades | One row per deal, copied from the ETRM deal export. |
| Ladder | One row per deal per contract month. All valuation happens here. |
| PriceHist | Daily chain-linked index of the 12-month NYMEX strip. |
| VaR | Dollar delta by contract month and the VaR calculation. |
| Summary | Page that goes in the ROC packet. |
| RunLog | Official month-end results, one line per run. |
| ChangeLog | Version history and open issues. |
| METHOD |   |
| Live months | A contract month is live while its NYMEX last trade date is after the valuation date and the deal has not been terminated. A month that has settled but not yet been paid is carried by Settlements as a receivable or payable, not here. |
| Swaps | Side is the agency's side of the fixed price: BUY = agency pays fixed, SELL = agency receives fixed. Unit value = forward - fixed price, signed by side. |
| Options | Calls and costless collars (long call at K1, short put at K2), both on the NYMEX contract. Black-76 on the forward. Time in years = calendar days / 365. Premiums paid are not netted from MTM. |
| Volatility | One flat volatility for every month: the at-the-money implied vol of the first live contract at the valuation date. |
| Discounting | exp(-r x days to payment date / 365), r = continuously compounded zero rate for the contract month. Payment date = 5th business day of the delivery month. |
| Delta | HH delta = discounted MMBtu equivalent. Dollar delta = HH delta x forward. |
| VaR | Parametric, 95% one-tailed, 5-day. Single factor: net dollar delta x standard deviation of the last 60 daily log returns of the 12-month strip x 1.645 x sqrt(5). |
| Strip index | Chain-linked: each day's return is measured on the same contracts as the day before, so there is no jump when the front month rolls off. Base 100 on 01-Oct-25. |
| MONTH-END RUN |   |
| 1 | Save a new copy. Set the valuation date and flat vol on Inputs. |
| 2 | Replace the Curve block with the month-end marks. First live contract in row 5. Clear any rows left over at the bottom. |
| 3 | Append the month's rows to PriceHist. |
| 4 | Enter new deals, terminations and amendments on Trades. Add the matching rows to Ladder and copy the formulas down. |
| 5 | Check that the Ladder, VaR and Summary totals agree (check cells on Summary). |
| 6 | Add the line to RunLog as values. |
| RELEASES |   |
| Version rule | Any change to method, product coverage or layout is a new version: update the title on this tab, the method notes above and the ChangeLog, and keep the release test results in the workbook on a tab of their own. |

**Sheet: Inputs**

| Inputs |   |   |
|---|---|---|
| Parameter | Value | Source / note |
| Valuation date | 2026-09-30 | Month-end NYMEX settlement date |
| Flat volatility | 0.617 | ATM implied vol, first live contract |
| VaR confidence multiplier | 1.645 | 95% one-tailed |
| Holding period (trading days) | 5 | Risk Management Policy s. 6.2 |
| Volatility window (daily returns) | 60 | MCR-2025-03 |
| VaR limit | 5000000 | Risk Management Policy, Schedule B |
| Amber trigger (% of limit) | 0.8 | Risk Management Policy, Schedule B. Applies to VaR and to counterparty thresholds |
| Counterparties |   |   |
| Code | Unsecured threshold | Name |
| REDF | 6000000 | Redfern Bank, N.A. |
| CALW | 5000000 | Calloway Energy Trading LLC |
| PINB | 5000000 | Pinebrook Commodities Inc. |
| HARM | 4000000 | Harmon &amp; Voss Merchant Energy LP |

**Sheet: Calendar**

| Contract calendar |   |   |   |
|---|---|---|---|
| Contract month | Days | NG last trade date | Swap payment date |
| 2026-01-01 | 31 | 2025-12-29 | 2026-01-08 |
| 2026-02-01 | 28 | 2026-01-28 | 2026-02-06 |
| 2026-03-01 | 31 | 2026-02-25 | 2026-03-06 |
| 2026-04-01 | 30 | 2026-03-27 | 2026-04-08 |
| 2026-05-01 | 31 | 2026-04-28 | 2026-05-07 |
| 2026-06-01 | 30 | 2026-05-27 | 2026-06-05 |
| 2026-07-01 | 31 | 2026-06-26 | 2026-07-08 |
| 2026-08-01 | 31 | 2026-07-29 | 2026-08-07 |
| 2026-09-01 | 30 | 2026-08-27 | 2026-09-08 |
| 2026-10-01 | 31 | 2026-09-28 | 2026-10-07 |
| 2026-11-01 | 30 | 2026-10-28 | 2026-11-06 |
| 2026-12-01 | 31 | 2026-11-25 | 2026-12-07 |
| 2027-01-01 | 31 | 2026-12-29 | 2027-01-08 |
| 2027-02-01 | 28 | 2027-01-27 | 2027-02-05 |
| 2027-03-01 | 31 | 2027-02-24 | 2027-03-05 |
| 2027-04-01 | 30 | 2027-03-29 | 2027-04-07 |
| 2027-05-01 | 31 | 2027-04-28 | 2027-05-07 |
| 2027-06-01 | 30 | 2027-05-26 | 2027-06-07 |
| 2027-07-01 | 31 | 2027-06-28 | 2027-07-08 |
| 2027-08-01 | 31 | 2027-07-28 | 2027-08-06 |
| 2027-09-01 | 30 | 2027-08-27 | 2027-09-08 |
| 2027-10-01 | 31 | 2027-09-28 | 2027-10-07 |
| 2027-11-01 | 30 | 2027-10-27 | 2027-11-05 |
| 2027-12-01 | 31 | 2027-11-26 | 2027-12-07 |
| 2028-01-01 | 31 | 2027-12-29 | 2028-01-07 |
| 2028-02-01 | 29 | 2028-01-27 | 2028-02-07 |
| 2028-03-01 | 31 | 2028-02-25 | 2028-03-07 |
| 2028-04-01 | 30 | 2028-03-29 | 2028-04-07 |
| 2028-05-01 | 31 | 2028-04-26 | 2028-05-05 |
| 2028-06-01 | 30 | 2028-05-26 | 2028-06-07 |
| 2028-07-01 | 31 | 2028-06-28 | 2028-07-10 |
| 2028-08-01 | 31 | 2028-07-27 | 2028-08-07 |
| 2028-09-01 | 30 | 2028-08-29 | 2028-09-08 |
| 2028-10-01 | 31 | 2028-09-27 | 2028-10-06 |
| 2028-11-01 | 30 | 2028-10-27 | 2028-11-07 |
| 2028-12-01 | 31 | 2028-11-28 | 2028-12-07 |

**Sheet: Curve**

| Henry Hub curve at valuation date |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
|   | 2026-09-30 |   |   |   |   |   |
| No. | Contract month | NG settle \$/MMBtu | Zero rate (cc) | Last trade date | Payment date | Discount factor |
| 1 | 2026-11-01 | 3.966 | 0.0375 | 2026-10-28 | 2026-11-06 | 0.9962 |
| 2 | 2026-12-01 | 4.304 | 0.0372 | 2026-11-25 | 2026-12-07 | 0.9931 |
| 3 | 2027-01-01 | 4.681 | 0.037 | 2026-12-29 | 2027-01-08 | 0.9899 |
| 4 | 2027-02-01 | 4.42 | 0.0368 | 2027-01-27 | 2027-02-05 | 0.9872 |
| 5 | 2027-03-01 | 3.97 | 0.0366 | 2027-02-24 | 2027-03-05 | 0.9845 |
| 6 | 2027-04-01 | 3.764 | 0.0364 | 2027-03-29 | 2027-04-07 | 0.9813 |
| 7 | 2027-05-01 | 3.772 | 0.0363 | 2027-04-28 | 2027-05-07 | 0.9785 |
| 8 | 2027-06-01 | 3.979 | 0.0361 | 2027-05-26 | 2027-06-07 | 0.9756 |
| 9 | 2027-07-01 | 4.147 | 0.036 | 2027-06-28 | 2027-07-08 | 0.9727 |
| 10 | 2027-08-01 | 4.204 | 0.0359 | 2027-07-28 | 2027-08-06 | 0.97 |
| 11 | 2027-09-01 | 4.149 | 0.0358 | 2027-08-27 | 2027-09-08 | 0.9669 |
| 12 | 2027-10-01 | 4.285 | 0.0357 | 2027-09-28 | 2027-10-07 | 0.9643 |
| 13 | 2027-11-01 | 4.501 | 0.0357 | 2027-10-27 | 2027-11-05 | 0.9615 |
| 14 | 2027-12-01 | 5.049 | 0.0356 | 2027-11-26 | 2027-12-07 | 0.9586 |
| 15 | 2028-01-01 | 5.285 | 0.0355 | 2027-12-29 | 2028-01-07 | 0.9559 |
| 16 | 2028-02-01 | 5.048 | 0.0355 | 2028-01-27 | 2028-02-07 | 0.953 |
| 17 | 2028-03-01 | 4.443 | 0.0354 | 2028-02-25 | 2028-03-07 | 0.9504 |
| 18 | 2028-04-01 | 4.01 | 0.0354 | 2028-03-29 | 2028-04-07 | 0.9476 |
| 19 | 2028-05-01 | 3.965 | 0.0353 | 2028-04-26 | 2028-05-05 | 0.9452 |
| 20 | 2028-06-01 | 4.106 | 0.0353 | 2028-05-26 | 2028-06-07 | 0.9422 |
| 21 | 2028-07-01 | 4.236 | 0.0353 | 2028-06-28 | 2028-07-10 | 0.9392 |
| 22 | 2028-08-01 | 4.243 | 0.0352 | 2028-07-27 | 2028-08-07 | 0.9368 |
| 23 | 2028-09-01 | 4.211 | 0.0352 | 2028-08-29 | 2028-09-08 | 0.9339 |
| 24 | 2028-10-01 | 4.264 | 0.0352 | 2028-09-27 | 2028-10-06 | 0.9314 |
| 25 | 2028-11-01 | 4.507 | 0.0352 | 2028-10-27 | 2028-11-07 | 0.9285 |
| 26 | 2028-12-01 | 4.959 | 0.0352 | 2028-11-28 | 2028-12-07 | 0.9258 |
| 27 |   |   |   |   |   |   |
| 28 |   |   |   |   |   |   |
| 29 |   |   |   |   |   |   |
| 30 |   |   |   |   |   |   |
| 31 |   |   |   |   |   |   |
| 32 |   |   |   |   |   |   |
| 33 |   |   |   |   |   |   |
| 34 |   |   |   |   |   |   |
| 35 |   |   |   |   |   |   |
| 36 |   |   |   |   |   |   |

**Sheet: Trades**

| Deals |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Deal | Trade date | Trader | Cpty | Product | Side | Start | End | MMBtu/day | K1 fixed / call strike | K2 put strike | Status | Term. date | Comment |
| G25-007 | 2025-03-12 | M. Pena | REDF | SWAP | BUY | 2026-01-01 | 2026-12-01 | 5000 | 3.915 |   | ACTIVE |   |   |
| G25-009 | 2025-04-03 | M. Pena | CALW | SWAP | BUY | 2026-04-01 | 2026-10-01 | 7500 | 3.68 |   | ACTIVE |   | Summer 26 strip |
| G25-012 | 2025-05-21 | E. Flores | PINB | COLLAR | BUY | 2026-01-01 | 2026-12-01 | 5000 | 4.75 | 3.25 | ACTIVE |   | Costless |
| G25-015 | 2025-06-17 | M. Pena | HARM | SWAP | BUY | 2026-11-01 | 2027-03-01 | 7500 | 4.085 |   | ACTIVE |   |   |
| G25-018 | 2025-08-06 | E. Flores | REDF | CALL | BUY | 2026-01-01 | 2026-09-01 | 10000 | 5 |   | TERM | 2026-05-14 | Terminated at market, proceeds recd 19-May-26 |
| G25-021 | 2025-09-09 | M. Pena | CALW | SWAP | BUY | 2027-01-01 | 2027-12-01 | 5000 | 3.795 |   | ACTIVE |   |   |
| G25-024 | 2025-11-05 | E. Flores | PINB | COLLAR | BUY | 2026-11-01 | 2027-03-01 | 10000 | 5.25 | 3.4 | ACTIVE |   | Costless |
| G25-026 | 2025-12-02 | M. Pena | REDF | SWAP | BUY | 2026-12-01 | 2027-02-01 | 5000 | 4.26 |   | ACTIVE |   |   |
| G26-002 | 2026-01-22 | E. Flores | HARM | CALL | BUY | 2026-12-01 | 2027-03-01 | 7500 | 5.5 |   | ACTIVE |   |   |
| G26-003 | 2026-02-10 | M. Pena | CALW | SWAP | BUY | 2027-04-01 | 2027-10-01 | 7500 | 3.565 |   | ACTIVE |   |   |
| G26-005 | 2026-03-18 | M. Pena | REDF | COLLAR | BUY | 2027-04-01 | 2027-10-01 | 10000 | 4.5 | 3.1 | ACTIVE |   | Costless |
| G26-006 | 2026-03-18 | M. Pena | REDF | SWAP | SELL | 2026-12-01 | 2026-12-01 | 2500 | 4.055 |   | ACTIVE |   | Trims G25-026/G25-007 Dec volume, outage at Unit 2 moved |
| G26-008 | 2026-05-27 | E. Flores | PINB | CALL | BUY | 2027-06-01 | 2027-09-01 | 12500 | 4.75 |   | ACTIVE |   | Peak season only |
| G26-010 | 2026-06-24 | M. Pena | HARM | SWAP | BUY | 2027-11-01 | 2028-03-01 | 5000 | 4.34 |   | ACTIVE |   |   |
| G26-011 | 2026-07-29 | E. Flores | CALW | CALL | BUY | 2026-11-01 | 2027-02-01 | 5000 | 4.75 |   | ACTIVE |   |   |
| G26-013 | 2026-08-19 | M. Pena | PINB | COLLAR | BUY | 2027-11-01 | 2028-03-01 | 7500 | 5.5 | 3.65 | ACTIVE |   | Costless |
| G26-014 | 2026-09-16 | E. Flores | REDF | SWAP | BUY | 2027-05-01 | 2027-09-01 | 5000 | 3.61 |   | ACTIVE |   |   |

**Sheet: Ladder**

| Valuation ladder |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Deal | Contract month | Trades row | Product | Cpty | Side | Days | Last trade date | Live | MMBtu | K1 | K2 | Forward | Vol | Time (yrs) | DF |
| G25-007 | 2026-01-01 | 1 | SWAP | REDF | 1 | 31 | 2025-12-29 | 0 | 0 | 3.915 | 0 | 0 | 0 | 0 | 0 |
| G25-007 | 2026-02-01 | 1 | SWAP | REDF | 1 | 28 | 2026-01-28 | 0 | 0 | 3.915 | 0 | 0 | 0 | 0 | 0 |
| G25-007 | 2026-03-01 | 1 | SWAP | REDF | 1 | 31 | 2026-02-25 | 0 | 0 | 3.915 | 0 | 0 | 0 | 0 | 0 |
| G25-007 | 2026-04-01 | 1 | SWAP | REDF | 1 | 30 | 2026-03-27 | 0 | 0 | 3.915 | 0 | 0 | 0 | 0 | 0 |
| G25-007 | 2026-05-01 | 1 | SWAP | REDF | 1 | 31 | 2026-04-28 | 0 | 0 | 3.915 | 0 | 0 | 0 | 0 | 0 |
| G25-007 | 2026-06-01 | 1 | SWAP | REDF | 1 | 30 | 2026-05-27 | 0 | 0 | 3.915 | 0 | 0 | 0 | 0 | 0 |
| G25-007 | 2026-07-01 | 1 | SWAP | REDF | 1 | 31 | 2026-06-26 | 0 | 0 | 3.915 | 0 | 0 | 0 | 0 | 0 |
| G25-007 | 2026-08-01 | 1 | SWAP | REDF | 1 | 31 | 2026-07-29 | 0 | 0 | 3.915 | 0 | 0 | 0 | 0 | 0 |
| G25-007 | 2026-09-01 | 1 | SWAP | REDF | 1 | 30 | 2026-08-27 | 0 | 0 | 3.915 | 0 | 0 | 0 | 0 | 0 |
| G25-007 | 2026-10-01 | 1 | SWAP | REDF | 1 | 31 | 2026-09-28 | 0 | 0 | 3.915 | 0 | 0 | 0 | 0 | 0 |
| G25-007 | 2026-11-01 | 1 | SWAP | REDF | 1 | 30 | 2026-10-28 | 1 | 150000 | 3.915 | 0 | 3.966 | 0 | 0.0767 | 0.9962 |
| G25-007 | 2026-12-01 | 1 | SWAP | REDF | 1 | 31 | 2026-11-25 | 1 | 155000 | 3.915 | 0 | 4.304 | 0 | 0.1534 | 0.9931 |
| G25-009 | 2026-04-01 | 2 | SWAP | CALW | 1 | 30 | 2026-03-27 | 0 | 0 | 3.68 | 0 | 0 | 0 | 0 | 0 |
| G25-009 | 2026-05-01 | 2 | SWAP | CALW | 1 | 31 | 2026-04-28 | 0 | 0 | 3.68 | 0 | 0 | 0 | 0 | 0 |
| G25-009 | 2026-06-01 | 2 | SWAP | CALW | 1 | 30 | 2026-05-27 | 0 | 0 | 3.68 | 0 | 0 | 0 | 0 | 0 |
| G25-009 | 2026-07-01 | 2 | SWAP | CALW | 1 | 31 | 2026-06-26 | 0 | 0 | 3.68 | 0 | 0 | 0 | 0 | 0 |
| G25-009 | 2026-08-01 | 2 | SWAP | CALW | 1 | 31 | 2026-07-29 | 0 | 0 | 3.68 | 0 | 0 | 0 | 0 | 0 |
| G25-009 | 2026-09-01 | 2 | SWAP | CALW | 1 | 30 | 2026-08-27 | 0 | 0 | 3.68 | 0 | 0 | 0 | 0 | 0 |
| G25-009 | 2026-10-01 | 2 | SWAP | CALW | 1 | 31 | 2026-09-28 | 0 | 0 | 3.68 | 0 | 0 | 0 | 0 | 0 |
| G25-012 | 2026-01-01 | 3 | COLLAR | PINB | 1 | 31 | 2025-12-29 | 0 | 0 | 4.75 | 3.25 | 0 | 0 | 0 | 0 |
| G25-012 | 2026-02-01 | 3 | COLLAR | PINB | 1 | 28 | 2026-01-28 | 0 | 0 | 4.75 | 3.25 | 0 | 0 | 0 | 0 |
| G25-012 | 2026-03-01 | 3 | COLLAR | PINB | 1 | 31 | 2026-02-25 | 0 | 0 | 4.75 | 3.25 | 0 | 0 | 0 | 0 |
| G25-012 | 2026-04-01 | 3 | COLLAR | PINB | 1 | 30 | 2026-03-27 | 0 | 0 | 4.75 | 3.25 | 0 | 0 | 0 | 0 |
| G25-012 | 2026-05-01 | 3 | COLLAR | PINB | 1 | 31 | 2026-04-28 | 0 | 0 | 4.75 | 3.25 | 0 | 0 | 0 | 0 |
| G25-012 | 2026-06-01 | 3 | COLLAR | PINB | 1 | 30 | 2026-05-27 | 0 | 0 | 4.75 | 3.25 | 0 | 0 | 0 | 0 |
| G25-012 | 2026-07-01 | 3 | COLLAR | PINB | 1 | 31 | 2026-06-26 | 0 | 0 | 4.75 | 3.25 | 0 | 0 | 0 | 0 |
| G25-012 | 2026-08-01 | 3 | COLLAR | PINB | 1 | 31 | 2026-07-29 | 0 | 0 | 4.75 | 3.25 | 0 | 0 | 0 | 0 |
| G25-012 | 2026-09-01 | 3 | COLLAR | PINB | 1 | 30 | 2026-08-27 | 0 | 0 | 4.75 | 3.25 | 0 | 0 | 0 | 0 |
| G25-012 | 2026-10-01 | 3 | COLLAR | PINB | 1 | 31 | 2026-09-28 | 0 | 0 | 4.75 | 3.25 | 0 | 0 | 0 | 0 |
| G25-012 | 2026-11-01 | 3 | COLLAR | PINB | 1 | 30 | 2026-10-28 | 1 | 150000 | 4.75 | 3.25 | 3.966 | 0.617 | 0.0767 | 0.9962 |
| G25-012 | 2026-12-01 | 3 | COLLAR | PINB | 1 | 31 | 2026-11-25 | 1 | 155000 | 4.75 | 3.25 | 4.304 | 0.617 | 0.1534 | 0.9931 |
| G25-015 | 2026-11-01 | 4 | SWAP | HARM | 1 | 30 | 2026-10-28 | 1 | 225000 | 4.085 | 0 | 3.966 | 0 | 0.0767 | 0.9962 |
| G25-015 | 2026-12-01 | 4 | SWAP | HARM | 1 | 31 | 2026-11-25 | 1 | 232500 | 4.085 | 0 | 4.304 | 0 | 0.1534 | 0.9931 |
| G25-015 | 2027-01-01 | 4 | SWAP | HARM | 1 | 31 | 2026-12-29 | 1 | 232500 | 4.085 | 0 | 4.681 | 0 | 0.2466 | 0.9899 |
| G25-015 | 2027-02-01 | 4 | SWAP | HARM | 1 | 28 | 2027-01-27 | 1 | 210000 | 4.085 | 0 | 4.42 | 0 | 0.326 | 0.9872 |
| G25-015 | 2027-03-01 | 4 | SWAP | HARM | 1 | 31 | 2027-02-24 | 1 | 232500 | 4.085 | 0 | 3.97 | 0 | 0.4027 | 0.9845 |
| G25-018 | 2026-01-01 | 5 | CALL | REDF | 1 | 31 | 2025-12-29 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | 0 |
| G25-018 | 2026-02-01 | 5 | CALL | REDF | 1 | 28 | 2026-01-28 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | 0 |
| G25-018 | 2026-03-01 | 5 | CALL | REDF | 1 | 31 | 2026-02-25 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | 0 |
| G25-018 | 2026-04-01 | 5 | CALL | REDF | 1 | 30 | 2026-03-27 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | 0 |
| G25-018 | 2026-05-01 | 5 | CALL | REDF | 1 | 31 | 2026-04-28 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | 0 |
| G25-018 | 2026-06-01 | 5 | CALL | REDF | 1 | 30 | 2026-05-27 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | 0 |
| G25-018 | 2026-07-01 | 5 | CALL | REDF | 1 | 31 | 2026-06-26 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | 0 |
| G25-018 | 2026-08-01 | 5 | CALL | REDF | 1 | 31 | 2026-07-29 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | 0 |
| G25-018 | 2026-09-01 | 5 | CALL | REDF | 1 | 30 | 2026-08-27 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | 0 |
| G25-021 | 2027-01-01 | 6 | SWAP | CALW | 1 | 31 | 2026-12-29 | 1 | 155000 | 3.795 | 0 | 4.681 | 0 | 0.2466 | 0.9899 |
| G25-021 | 2027-02-01 | 6 | SWAP | CALW | 1 | 28 | 2027-01-27 | 1 | 140000 | 3.795 | 0 | 4.42 | 0 | 0.326 | 0.9872 |
| G25-021 | 2027-03-01 | 6 | SWAP | CALW | 1 | 31 | 2027-02-24 | 1 | 155000 | 3.795 | 0 | 3.97 | 0 | 0.4027 | 0.9845 |
| G25-021 | 2027-04-01 | 6 | SWAP | CALW | 1 | 30 | 2027-03-29 | 1 | 150000 | 3.795 | 0 | 3.764 | 0 | 0.4932 | 0.9813 |
| G25-021 | 2027-05-01 | 6 | SWAP | CALW | 1 | 31 | 2027-04-28 | 1 | 155000 | 3.795 | 0 | 3.772 | 0 | 0.5753 | 0.9785 |
| G25-021 | 2027-06-01 | 6 | SWAP | CALW | 1 | 30 | 2027-05-26 | 1 | 150000 | 3.795 | 0 | 3.979 | 0 | 0.6521 | 0.9756 |
| G25-021 | 2027-07-01 | 6 | SWAP | CALW | 1 | 31 | 2027-06-28 | 1 | 155000 | 3.795 | 0 | 4.147 | 0 | 0.7425 | 0.9727 |
| G25-021 | 2027-08-01 | 6 | SWAP | CALW | 1 | 31 | 2027-07-28 | 1 | 155000 | 3.795 | 0 | 4.204 | 0 | 0.8247 | 0.97 |
| G25-021 | 2027-09-01 | 6 | SWAP | CALW | 1 | 30 | 2027-08-27 | 1 | 150000 | 3.795 | 0 | 4.149 | 0 | 0.9068 | 0.9669 |
| G25-021 | 2027-10-01 | 6 | SWAP | CALW | 1 | 31 | 2027-09-28 | 1 | 155000 | 3.795 | 0 | 4.285 | 0 | 0.9945 | 0.9643 |
| G25-021 | 2027-11-01 | 6 | SWAP | CALW | 1 | 30 | 2027-10-27 | 1 | 150000 | 3.795 | 0 | 4.501 | 0 | 1.074 | 0.9615 |
| G25-021 | 2027-12-01 | 6 | SWAP | CALW | 1 | 31 | 2027-11-26 | 1 | 155000 | 3.795 | 0 | 5.049 | 0 | 1.1562 | 0.9586 |
| G25-024 | 2026-11-01 | 7 | COLLAR | PINB | 1 | 30 | 2026-10-28 | 1 | 300000 | 5.25 | 3.4 | 3.966 | 0.617 | 0.0767 | 0.9962 |

… (49 more rows and more columns in the original file)

**Sheet: PriceHist**

| NYMEX 12-month strip, chain-linked index |   |   |
|---|---|---|
| Date | Strip index | Daily log return |
| 2025-10-01 | 100 |   |
| 2025-10-02 | 97.2212 | -0.0282 |
| 2025-10-03 | 95.9867 | -0.0128 |
| 2025-10-06 | 96.9032 | 0.0095 |
| 2025-10-07 | 95.8799 | -0.0106 |
| 2025-10-08 | 93.9481 | -0.0204 |
| 2025-10-09 | 93.24 | -0.0076 |
| 2025-10-10 | 91.6181 | -0.0175 |
| 2025-10-13 | 91.9468 | 0.0036 |
| 2025-10-14 | 93.6862 | 0.0187 |
| 2025-10-15 | 94.9046 | 0.0129 |
| 2025-10-16 | 96.6387 | 0.0181 |
| 2025-10-17 | 96.946 | 0.0032 |
| 2025-10-20 | 98.4262 | 0.0152 |
| 2025-10-21 | 96.8044 | -0.0166 |
| 2025-10-22 | 96.278 | -0.0055 |
| 2025-10-23 | 96.6654 | 0.004 |
| 2025-10-24 | 94.8111 | -0.0194 |
| 2025-10-27 | 95.6234 | 0.0085 |
| 2025-10-28 | 99.2332 | 0.0371 |
| 2025-10-29 | 97.2292 | -0.0204 |
| 2025-10-30 | 95.1523 | -0.0216 |
| 2025-10-31 | 95.0553 | -0.001 |
| 2025-11-03 | 94.6541 | -0.0042 |
| 2025-11-04 | 94.7459 | 0.001 |
| 2025-11-05 | 95.0081 | 0.0028 |
| 2025-11-06 | 94.0589 | -0.01 |
| 2025-11-07 | 93.516 | -0.0058 |
| 2025-11-10 | 93.4583 | -0.0006 |
| 2025-11-11 | 91.864 | -0.0172 |
| 2025-11-12 | 92.5641 | 0.0076 |
| 2025-11-13 | 92.4488 | -0.0012 |
| 2025-11-14 | 92.2836 | -0.0018 |
| 2025-11-17 | 93.5764 | 0.0139 |
| 2025-11-18 | 93.4347 | -0.0015 |
| 2025-11-19 | 92.9627 | -0.0051 |
| 2025-11-20 | 93.9776 | 0.0109 |
| 2025-11-21 | 92.2573 | -0.0185 |
| 2025-11-24 | 93.1122 | 0.0092 |
| 2025-11-25 | 92.2233 | -0.0096 |
| 2025-11-26 | 95.6909 | 0.0369 |
| 2025-11-28 | 95.5575 | -0.0014 |
| 2025-12-01 | 97.2849 | 0.0179 |
| 2025-12-02 | 101.143 | 0.0389 |
| 2025-12-03 | 102.221 | 0.0106 |
| 2025-12-04 | 95.8167 | -0.0647 |
| 2025-12-05 | 98.6761 | 0.0294 |
| 2025-12-08 | 98.9199 | 0.0025 |
| 2025-12-09 | 99.2459 | 0.0033 |
| 2025-12-10 | 98.4065 | -0.0085 |
| 2025-12-11 | 98.5939 | 0.0019 |
| 2025-12-12 | 97.3644 | -0.0125 |
| 2025-12-15 | 100.414 | 0.0308 |
| 2025-12-16 | 99.2382 | -0.0118 |
| 2025-12-17 | 98.712 | -0.0053 |
| 2025-12-18 | 96.8485 | -0.0191 |
| 2025-12-19 | 96.8947 | 0.0005 |
| 2025-12-22 | 94.4923 | -0.0251 |

… (193 more rows in the original file)

**Sheet: VaR**

| Value-at-risk |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| No. | Contract month | HH delta MMBtu | NG settle | Dollar delta | Single-factor VaR |   |
| 1 | 2026-11-01 | 505253 | 3.966 | 2,003,833.16 | Net dollar delta | 47,153,880.86 |
| 2 | 2026-12-01 | 755541 | 4.304 | 3,251,847.65 | Last history row | 251 |
| 3 | 2027-01-01 | 863864 | 4.681 | 4,043,749.04 | Daily volatility, 12-month strip | 0.0147 |
| 4 | 2027-02-01 | 773012 | 4.42 | 3,416,714.12 | Confidence multiplier | 1.645 |
| 5 | 2027-03-01 | 618287 | 3.97 | 2,454,597.63 | Holding period (days) | 5 |
| 6 | 2027-04-01 | 566907 | 3.764 | 2,133,839.61 | 95% 5-day VaR | 2,555,430.46 |
| 7 | 2027-05-01 | 743112 | 3.772 | 2,803,018.63 | Limit | 5000000 |
| 8 | 2027-06-01 | 892504 | 3.979 | 3,551,274.23 | Utilization | 0.5111 |
| 9 | 2027-07-01 | 944664 | 4.147 | 3,917,520.82 |   |   |
| 10 | 2027-08-01 | 954414 | 4.204 | 4,012,356.20 |   |   |
| 11 | 2027-09-01 | 923393 | 4.149 | 3,831,159.45 |   |   |
| 12 | 2027-10-01 | 610527 | 4.285 | 2,616,108.06 |   |   |
| 13 | 2027-11-01 | 453133 | 4.501 | 2,039,549.50 |   |   |
| 14 | 2027-12-01 | 472418 | 5.049 | 2,385,236.48 |   |   |
| 15 | 2028-01-01 | 326337 | 5.285 | 1,724,692.98 |   |   |
| 16 | 2028-02-01 | 304259 | 5.048 | 1,535,898.14 |   |   |
| 17 | 2028-03-01 | 322414 | 4.443 | 1,432,485.14 |   |   |
| 18 | 2028-04-01 | 0 | 4.01 | 0 |   |   |
| 19 | 2028-05-01 | 0 | 3.965 | 0 |   |   |
| 20 | 2028-06-01 | 0 | 4.106 | 0 |   |   |
| 21 | 2028-07-01 | 0 | 4.236 | 0 |   |   |
| 22 | 2028-08-01 | 0 | 4.243 | 0 |   |   |
| 23 | 2028-09-01 | 0 | 4.211 | 0 |   |   |
| 24 | 2028-10-01 | 0 | 4.264 | 0 |   |   |
| 25 | 2028-11-01 | 0 | 4.507 | 0 |   |   |
| 26 | 2028-12-01 | 0 | 4.959 | 0 |   |   |
| 27 |   | 0 | 0 | 0 |   |   |
| 28 |   | 0 | 0 | 0 |   |   |
| 29 |   | 0 | 0 | 0 |   |   |
| 30 |   | 0 | 0 | 0 |   |   |
| 31 |   | 0 | 0 | 0 |   |   |
| 32 |   | 0 | 0 | 0 |   |   |
| 33 |   | 0 | 0 | 0 |   |   |
| 34 |   | 0 | 0 | 0 |   |   |
| 35 |   | 0 | 0 | 0 |   |   |
| 36 |   | 0 | 0 | 0 |   |   |
|   | Total | 11,030,038.96 |   | 47,153,880.86 |   |   |

**Sheet: Summary**

| Natural Gas Hedge Book: Month-End Risk Summary |   |   |   |   |   |
|---|---|---|---|---|---|
| Valuation date | 2026-09-30 | Model RM-004 v3.4 |   |   |   |
| Headline | Value |   |   |   |   |
| Fair value (MTM) \$ | 5,295,779.00 |   |   |   |   |
| HH delta, MMBtu equivalent | 11,030,038.96 |   |   |   |   |
| Dollar delta \$ | 47,153,880.86 |   |   |   |   |
| 95% 5-day VaR \$ | 2,555,430.46 |   |   |   |   |
| VaR limit \$ | 5000000 |   |   |   |   |
| VaR utilization | 0.5111 |   |   |   |   |
| VaR status | GREEN |   |   |   |   |
| By product | MTM \$ | HH delta MMBtu |   |   |   |
| SWAP | 2,595,905.97 | 6,603,057.29 |   |   |   |
| CALL | 1,383,386.24 | 1,232,835.15 |   |   |   |
| COLLAR | 1,316,486.79 | 3,194,146.51 |   |   |   |
| Total | 5,295,779.00 | 11,030,038.96 |   |   |   |
| By counterparty | MTM \$ | Unsecured threshold \$ | Exposure \$ | Used | Status |
| Redfern Bank, N.A. | 1,140,356.10 | 6000000 | 1,140,356.10 | 0.1901 | GREEN |
| Calloway Energy Trading LLC | 1,738,261.86 | 5000000 | 1,738,261.86 | 0.3477 | GREEN |
| Pinebrook Commodities Inc. | 1,636,756.07 | 5000000 | 1,636,756.07 | 0.3274 | GREEN |
| Harmon &amp; Voss Merchant Energy LP | 780405 | 4000000 | 780405 | 0.1951 | GREEN |
| Total | 5,295,779.00 |   |   |   |   |
| By delivery year | MTM \$ | HH delta MMBtu |   |   |   |
| 2026 | 182010 | 1,260,793.75 |   |   |   |
| 2027 | 4,520,634.09 | 8,816,235.15 |   |   |   |
| 2028 | 593135 | 953010 |   |   |   |
| Total | 5,295,779.00 | 11,030,038.96 |   |   |   |
| Check: product, counterparty and year totals = Ladder | OK |   |   |   |   |
| Check: VaR delta = Ladder delta | OK |   |   |   |   |

**Sheet: RunLog**

| Official month-end results |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Valuation date | Run date | Version | Flat vol | Live deals | MTM \$ | HH delta MMBtu | Daily vol, strip | 95% 5-day VaR \$ | Run by |
| 2026-01-30 | 2026-02-03 | 3.3 | 0.71 | 9 | -2310097 | 9166716 | 0.0194 | 2308327 | K. Reid |
| 2026-02-27 | 2026-03-04 | 3.3 | 0.585 | 10 | -5941044 | 10088916 | 0.021 | 2490572 | K. Reid |
| 2026-03-31 | 2026-04-02 | 3.4 | 0.49 | 12 | -8630309 | 10828081 | 0.0183 | 2163381 | K. Reid |
| 2026-04-30 | 2026-05-04 | 3.4 | 0.465 | 12 | -7289017 | 10178832 | 0.0166 | 1908823 | K. Reid |
| 2026-05-29 | 2026-06-03 | 3.4 | 0.47 | 12 | -2296995 | 9939168 | 0.0184 | 2356247 | K. Reid |
| 2026-06-30 | 2026-07-02 | 3.4 | 0.485 | 13 | -2632773 | 10152127 | 0.0172 | 2257446 | K. Reid |
| 2026-07-31 | 2026-08-04 | 3.4 | 0.51 | 14 | -1727952 | 9907503 | 0.0173 | 2259794 | K. Reid |
| 2026-08-31 | 2026-09-03 | 3.4 | 0.545 | 15 | 2574060 | 10499156 | 0.0154 | 2410554 | K. Reid |
| 2026-09-30 | 2026-10-02 | 3.4 | 0.617 | 15 | 5295779 | 11030039 | 0.0147 | 2555430 | K. Reid |

**Sheet: ChangeLog**

| Version history |   |   |   |   |   |
|---|---|---|---|---|---|
| Version | Date | Request | Change | Made by | Approved by |
| 3.4 | 2026-03-27 | MCR-2026-02 | Terminated deals handled by termination date on Trades instead of deleting rows. Counterparty threshold table added to Summary. | K. Reid | O. Simpson |
| 3.3 | 2025-09-30 | MCR-2025-03 | VaR volatility window lengthened from 30 to 60 daily returns. Strip index chain-linked. | K. Reid | O. Simpson |
| 3.2 | 2025-05-30 | MCR-2025-01 | Costless collars added (long call, short put). | K. Reid | O. Simpson |
| 3.1 | 2024-11-22 | MCR-2024-05 | Discounting moved from one rate to zero rates by contract month. | N. Delgado | O. Simpson |
| 3.0 | 2024-06-28 | MCR-2024-02 | Rebuilt from the 2019 settlement workbook. Ladder layout, one row per deal per month. | N. Delgado | D. Johnston |
| Issues |   |   |   |   |   |
| No. | Raised | Raised by | Issue | Status | Closed in |
| 9 | 2026-01-13 | N. Li | Terminated deals disappear from history when the row is deleted. | Closed | 3.4 |
| 10 | 2026-04-08 | M. Pena | Flat prompt-month vol is carried out to the whole option book. Summer and 2028 options look rich against broker marks. | Open |   |
| 11 | 2026-06-03 | K. Reid | Option time value runs to the futures last trade date. NYMEX LN options expire one business day earlier. | Open |   |
| 12 | 2026-07-15 | E. Flores | No way to book FGT Zone 3 basis swaps. | Open |   |
| 13 | 2026-08-11 | O. Simpson | VaR has one factor. Front months move more than the back of the curve, and basis will not be captured at all. | Open |   |
| 14 | 2026-08-11 | M. Pena | No skew: all strikes use at-the-money vol. Not material at current volumes, revisit FY27 budget. | Deferred |   |

## MCR-2026-05\_RM-004\_v3.5.docx

[Open the file](inputs/MCR-2026-05_RM-004_v3.5.docx) · Word document, 39 KB

#### Model Change Request MCR-2026-05

| **Model**            | RM-004, Gas hedge book MTM and VaR (Excel)            |
|----------------------|-------------------------------------------------------|
| **Current version**  | 3.4                                                   |
| **New version**      | 3.5, effective with the 30 October 2026 month-end run |
| **Requested by**     | Olga Simpson, Director of Risk Management             |
| **Approved**         | Risk Oversight Committee, 22 October 2026 (item 6)    |
| **Issues addressed** | 10, 11, 12, 13. Issue 14 (skew) stays deferred.       |

##### 1. Why

The agency started hedging FGT Zone 3 basis in October and v3.4 cannot hold those deals. At the same time the option book has grown past the summer months, where carrying the front-month vol out the curve is hardest to defend. The VaR method is updated to match Risk Management Policy Schedule B as amended on 22 October.

##### 2. Changes

**A. Option expiry.**

Time to expiry for calls and collars runs to the LN option expiry date, not the futures last trade date. The test for whether a month is live does not change, and neither does anything for swaps.

**B. Option volatility.**

Each contract month uses its own at-the-money implied vol in place of the flat vol. The same vol applies to both legs of a collar. Keep the flat vol on Inputs for the parallel run, defined as it is now (first live contract).

**C. New product BASIS.**

Fixed-for-floating swaps on FGT Zone 3 basis (Inside FERC FGT Zone 3 index less NYMEX last day settle). BUY = agency pays the fixed basis. Value each month against the Zone 3 basis forward. Volumes, live test, payment date and discounting work as for swaps. These deals carry no Henry Hub delta. Report their discounted MMBtu as Zone 3 basis delta, separate from HH delta.

**D. Three-factor VaR.**

| **Factor**   | **Exposure**                              | **Daily change**   | **History column** |
|--------------|-------------------------------------------|--------------------|--------------------|
| HH front     | Dollar delta, first three live contracts  | Log return         | ng_c1_c3_idx       |
| HH back      | Dollar delta, fourth live contract onward | Log return         | ng_c4_c15_idx      |
| Zone 3 basis | Basis delta in MMBtu                      | Change in \$/MMBtu | fgt_z3_basis12_lvl |

- Covariance matrix: exponentially weighted, decay 0.94, last 100 daily changes ending on the valuation date, mean taken as zero, weights rescaled to sum to 1.

- VaR stays 95% one-tailed, 5-day: 1.645 x sqrt(5) x portfolio standard deviation. The \$5,000,000 limit and the 80% amber trigger are unchanged.

- Show stand-alone VaR for each factor next to the total.

**E. Reporting.**

Summary gains a BASIS line, the Zone 3 basis delta, VaR by factor and the new counterparty: Sabal Ridge Energy Marketing, LLC (code SABR), unsecured threshold \$2,000,000, approved by Credit on 9 October 2026.

**F. Parallel run.**

The committee asked to see both methods for October and November. The v3.4 treatment of expiry, volatility and VaR must each stay selectable from Inputs. Official figures use the new settings.

##### 3. Release tests

Keep the results in the workbook on a Release Test tab.

**Test 1, 30 September.**

v3.5 on v3.4 settings, with the 30 September book (trades dated on or before that day) and marks, reproduces the RunLog line for MTM, HH delta and VaR to within \$1 or 1 MMBtu.

**Test 2, 30 October.**

Step from v3.4 to v3.5 on the October book, cumulative and in this order:

| **Step** | **Setting**                                   | **MTM** | **HH delta** | **95% 5-day VaR**     |
|----------|-----------------------------------------------|---------|--------------|-----------------------|
| 0        | v3.4 methods, basis deals left out            | x       | x            | v3.4 method           |
| 1        | Step 0 + option expiry (A)                    | x       | x            | v3.4 method           |
| 2        | Step 1 + vol by month (B)                     | x       | x            | v3.4 method           |
| 3        | Step 2 + basis deals (C)                      | x       | x            | v3.4 method (HH only) |
| 4        | Step 3 + three-factor VaR (D) = v3.5 official | x       | x            | v3.5 method           |

##### 4. Data

| **File**                       | **Contents**                                                                                                                                                                                                                              |
|--------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| month_end_marks_20261030.csv   | By contract month: NYMEX settle (\$/MMBtu), ATM implied vol, Zone 3 basis forward (\$/MMBtu), continuously compounded zero rate, exchange and payment dates                                                                               |
| risk_factor_history.csv        | Daily, 1 October 2025 to 30 October 2026. NYMEX columns are chain-linked indices. The basis column is a chain-linked 12-month average level in \$/MMBtu. All are free of roll jumps. The strip column is the series already on PriceHist. |
| etrm_deal_activity_oct2026.csv | All October deal activity from ETRM                                                                                                                                                                                                       |

##### 5. Sign-off

| **Role**            | **Name**        | **Date**    |
|---------------------|-----------------|-------------|
| Requester           | Olga Simpson    | 13 Oct 2026 |
| Front office        | Maxine Pena     | 14 Oct 2026 |
| Committee chair     | Debra Johnston  | 22 Oct 2026 |
| Post-release review | Natalie Delgado |             |

## etrm\_deal\_activity\_oct2026.csv

[Open the file](inputs/etrm_deal_activity_oct2026.csv) · CSV table, 1 KB

| deal\_id | activity | activity\_date | trade\_date | trader | cpty | product | side | start | end | mmbtu\_per\_day | fixed\_or\_call\_strike | put\_strike | status | term\_date | comment |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| G26-015 | NEW | 2026-10-07 | 2026-10-07 | M. Pena | HARM | SWAP | BUY | 2027-01 | 2027-06 | 5000 | 3.9050 |   | ACTIVE |   | H1-27 layer per hedge plan Q4 |
| G26-016 | NEW | 2026-10-15 | 2026-10-15 | E. Flores | SABR | BASIS | BUY | 2026-12 | 2027-03 | 15000 | 0.2125 |   | ACTIVE |   | First Z3 basis deal. Winter, all Z3 burn at Units 1-2 |
| G26-017 | NEW | 2026-10-20 | 2026-10-20 | M. Pena | PINB | COLLAR | BUY | 2028-01 | 2028-06 | 7500 | 4.9500 | 3.4500 | ACTIVE |   | Costless |
| G26-011 | TERMINATE | 2026-10-21 | 2026-07-29 | E. Flores | CALW | CALL | BUY | 2026-11 | 2027-02 | 5000 | 4.7500 |   | TERM | 2026-10-21 | Closed out at market, proceeds recd 28-Oct-26 |
| G26-018 | NEW | 2026-10-22 | 2026-10-22 | E. Flores | CALW | BASIS | BUY | 2027-04 | 2027-10 | 20000 | 0.3550 |   | ACTIVE |   | Summer 27 Z3 basis |

## month\_end\_marks\_20261030.csv

[Open the file](inputs/month_end_marks_20261030.csv) · CSV table, 2 KB

| contract | ng\_last\_trade | ln\_option\_expiry | payment\_date | ng\_settle | atm\_implied\_vol | fgt\_z3\_basis | zero\_rate\_cc |
|---|---|---|---|---|---|---|---|
| 2026-12 | 2026-11-25 | 2026-11-24 | 2026-12-07 | 4.118 | 0.684 | 0.2150 | 0.0365 |
| 2027-01 | 2026-12-29 | 2026-12-28 | 2027-01-08 | 4.437 | 0.732 | 0.2850 | 0.0363 |
| 2027-02 | 2027-01-27 | 2027-01-26 | 2027-02-05 | 4.216 | 0.741 | 0.2700 | 0.0361 |
| 2027-03 | 2027-02-24 | 2027-02-23 | 2027-03-05 | 3.742 | 0.628 | 0.1900 | 0.0359 |
| 2027-04 | 2027-03-29 | 2027-03-25 | 2027-04-07 | 3.529 | 0.472 | 0.1750 | 0.0357 |
| 2027-05 | 2027-04-28 | 2027-04-27 | 2027-05-07 | 3.541 | 0.448 | 0.2350 | 0.0356 |
| 2027-06 | 2027-05-26 | 2027-05-25 | 2027-06-07 | 3.688 | 0.451 | 0.4100 | 0.0354 |
| 2027-07 | 2027-06-28 | 2027-06-25 | 2027-07-08 | 3.836 | 0.459 | 0.5450 | 0.0353 |
| 2027-08 | 2027-07-28 | 2027-07-27 | 2027-08-06 | 3.871 | 0.463 | 0.5600 | 0.0352 |
| 2027-09 | 2027-08-27 | 2027-08-26 | 2027-09-08 | 3.829 | 0.470 | 0.4300 | 0.0351 |
| 2027-10 | 2027-09-28 | 2027-09-27 | 2027-10-07 | 3.884 | 0.476 | 0.2600 | 0.0350 |
| 2027-11 | 2027-10-27 | 2027-10-26 | 2027-11-05 | 4.107 | 0.468 | 0.1850 | 0.0350 |
| 2027-12 | 2027-11-26 | 2027-11-24 | 2027-12-07 | 4.563 | 0.482 | 0.2250 | 0.0349 |
| 2028-01 | 2027-12-29 | 2027-12-28 | 2028-01-07 | 4.842 | 0.501 | 0.2950 | 0.0348 |
| 2028-02 | 2028-01-27 | 2028-01-26 | 2028-02-07 | 4.611 | 0.505 | 0.2800 | 0.0348 |
| 2028-03 | 2028-02-25 | 2028-02-24 | 2028-03-07 | 4.028 | 0.457 | 0.1950 | 0.0347 |
| 2028-04 | 2028-03-29 | 2028-03-28 | 2028-04-07 | 3.612 | 0.371 | 0.1800 | 0.0347 |
| 2028-05 | 2028-04-26 | 2028-04-25 | 2028-05-05 | 3.598 | 0.358 | 0.2400 | 0.0346 |
| 2028-06 | 2028-05-26 | 2028-05-25 | 2028-06-07 | 3.724 | 0.361 | 0.4150 | 0.0346 |
| 2028-07 | 2028-06-28 | 2028-06-27 | 2028-07-10 | 3.859 | 0.364 | 0.5500 | 0.0346 |
| 2028-08 | 2028-07-27 | 2028-07-26 | 2028-08-07 | 3.886 | 0.366 | 0.5650 | 0.0345 |
| 2028-09 | 2028-08-29 | 2028-08-28 | 2028-09-08 | 3.841 | 0.369 | 0.4350 | 0.0345 |
| 2028-10 | 2028-09-27 | 2028-09-26 | 2028-10-06 | 3.893 | 0.372 | 0.2650 | 0.0345 |
| 2028-11 | 2028-10-27 | 2028-10-26 | 2028-11-07 | 4.102 | 0.368 | 0.1900 | 0.0345 |
| 2028-12 | 2028-11-28 | 2028-11-27 | 2028-12-07 | 4.538 | 0.379 | 0.2300 | 0.0345 |

## risk\_factor\_history.csv

[Open the file](inputs/risk_factor_history.csv) · CSV table, 12 KB

| date | ng\_strip12\_idx | ng\_c1\_c3\_idx | ng\_c4\_c15\_idx | fgt\_z3\_basis12\_lvl |
|---|---|---|---|---|
| 2025-10-01 | 100.0000 | 100.0000 | 100.0000 | 0.4825 |
| 2025-10-02 | 97.2212 | 96.7469 | 97.3449 | 0.4706 |
| 2025-10-03 | 95.9867 | 94.5501 | 96.5661 | 0.4982 |
| 2025-10-06 | 96.9032 | 95.6696 | 97.3803 | 0.4776 |
| 2025-10-07 | 95.8799 | 94.7824 | 96.2703 | 0.4864 |
| 2025-10-08 | 93.9481 | 91.6455 | 94.9048 | 0.4780 |
| 2025-10-09 | 93.2400 | 90.0296 | 94.6418 | 0.4557 |
| 2025-10-10 | 91.6181 | 88.5087 | 92.9249 | 0.4591 |
| 2025-10-13 | 91.9468 | 88.6143 | 93.3851 | 0.4212 |
| 2025-10-14 | 93.6862 | 90.9590 | 94.8947 | 0.3893 |
| 2025-10-15 | 94.9046 | 92.3638 | 95.9972 | 0.3885 |
| 2025-10-16 | 96.6387 | 93.6206 | 98.0277 | 0.4003 |
| 2025-10-17 | 96.9460 | 93.6523 | 98.4575 | 0.4345 |
| 2025-10-20 | 98.4262 | 96.3667 | 99.3729 | 0.4450 |
| 2025-10-21 | 96.8044 | 93.5678 | 98.2628 | 0.4459 |
| 2025-10-22 | 96.2780 | 92.3532 | 98.1010 | 0.4464 |
| 2025-10-23 | 96.6654 | 94.0748 | 97.7622 | 0.4217 |
| 2025-10-24 | 94.8111 | 91.7300 | 96.0452 | 0.4240 |
| 2025-10-27 | 95.6234 | 92.8285 | 96.7659 | 0.4145 |
| 2025-10-28 | 99.2332 | 98.0355 | 99.6890 | 0.4175 |
| 2025-10-29 | 97.2292 | 95.3422 | 98.0049 | 0.3995 |
| 2025-10-30 | 95.1523 | 92.0840 | 96.5178 | 0.4248 |
| 2025-10-31 | 95.0553 | 91.9720 | 96.4284 | 0.4149 |
| 2025-11-03 | 94.6541 | 90.6280 | 96.5302 | 0.4219 |
| 2025-11-04 | 94.7459 | 89.7931 | 97.1285 | 0.4152 |
| 2025-11-05 | 95.0081 | 89.0702 | 97.9627 | 0.4251 |
| 2025-11-06 | 94.0589 | 88.6426 | 96.6667 | 0.4387 |
| 2025-11-07 | 93.5160 | 88.0215 | 96.1429 | 0.4206 |
| 2025-11-10 | 93.4583 | 88.9175 | 95.5743 | 0.3900 |
| 2025-11-11 | 91.8640 | 86.6164 | 94.2585 | 0.3932 |
| 2025-11-12 | 92.5641 | 87.9706 | 94.6681 | 0.3826 |
| 2025-11-13 | 92.4488 | 87.8891 | 94.5465 | 0.3597 |
| 2025-11-14 | 92.2836 | 87.2070 | 94.6086 | 0.3907 |
| 2025-11-17 | 93.5764 | 89.2230 | 95.5967 | 0.3928 |
| 2025-11-18 | 93.4347 | 89.0091 | 95.4825 | 0.4086 |
| 2025-11-19 | 92.9627 | 88.6222 | 94.9263 | 0.3977 |
| 2025-11-20 | 93.9776 | 90.4346 | 95.5644 | 0.3919 |
| 2025-11-21 | 92.2573 | 88.9379 | 93.6800 | 0.3967 |
| 2025-11-24 | 93.1122 | 89.9153 | 94.4944 | 0.3780 |
| 2025-11-25 | 92.2233 | 89.1619 | 93.5038 | 0.3824 |
| 2025-11-26 | 95.6909 | 93.8718 | 96.4418 | 0.3666 |
| 2025-11-28 | 95.5575 | 94.2490 | 96.0420 | 0.3445 |
| 2025-12-01 | 97.2849 | 96.1044 | 97.7489 | 0.3568 |
| 2025-12-02 | 101.1427 | 101.2425 | 101.0793 | 0.3773 |
| 2025-12-03 | 102.2207 | 102.3537 | 102.1559 | 0.4034 |
| 2025-12-04 | 95.8167 | 94.6058 | 96.1843 | 0.3940 |
| 2025-12-05 | 98.6761 | 97.0627 | 99.3503 | 0.3929 |
| 2025-12-08 | 98.9199 | 97.0321 | 99.7624 | 0.3855 |
| 2025-12-09 | 99.2459 | 97.9598 | 99.7722 | 0.3961 |
| 2025-12-10 | 98.4065 | 98.2452 | 98.3547 | 0.3937 |
| 2025-12-11 | 98.5939 | 99.5501 | 97.9843 | 0.4009 |
| 2025-12-12 | 97.3644 | 97.7355 | 97.0254 | 0.4486 |
| 2025-12-15 | 100.4137 | 102.2109 | 99.4705 | 0.4737 |
| 2025-12-16 | 99.2382 | 101.4158 | 98.0407 | 0.4514 |
| 2025-12-17 | 98.7120 | 100.9570 | 97.4693 | 0.4657 |
| 2025-12-18 | 96.8485 | 97.4908 | 96.3388 | 0.4282 |
| 2025-12-19 | 96.8947 | 96.7364 | 96.8145 | 0.4209 |
| 2025-12-22 | 94.4923 | 94.2999 | 94.3547 | 0.3871 |
| 2025-12-23 | 95.9502 | 96.2267 | 95.6889 | 0.3844 |

… (214 more rows in the original file)
