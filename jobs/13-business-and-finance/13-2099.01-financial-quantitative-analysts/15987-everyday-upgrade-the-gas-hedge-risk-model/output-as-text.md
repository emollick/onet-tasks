# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## GasHedge\_MTM\_VaR\_v3.5.xlsx

[Open the file](output/GasHedge_MTM_VaR_v3.5.xlsx) · Excel workbook, 134 KB

**Sheet: Notes**

| Gas Hedge Book: MTM and VaR Model, v3.5 |   |
|---|---|
| Owner | Risk Management, Big Bend Public Power Agency |
| Model ID | RM-004 (Tier 1, month-end reporting) |
| Maintained by | R. Richardson |
| Purpose | Month-end fair value, Henry Hub delta, FGT Zone 3 basis delta and value-at-risk for the agency's financial natural gas hedges. Feeds the Risk Oversight Committee (ROC) packet and the counterparty credit report. |
| TABS |   |
| Inputs | Valuation date, model parameters, method settings and counterparties. Blue on yellow = typed input. Everything in black is a formula. |
| Calendar | NYMEX Henry Hub (NG) last trade dates, swap payment dates and LN option expiry dates by contract month. Ends at Dec-28. |
| Curve | Henry Hub settlements, zero rates, at-the-money implied vols and Zone 3 basis forwards at the valuation date, first live contract at the top. |
| Trades | One row per deal, copied from the ETRM deal export. Columns O and P count live months and check that the Ladder has every month of the deal. |
| Ladder | One row per deal per contract month. All valuation happens here. Totals and lookups read down to row 400. |
| PriceHist | Daily history of the risk factors: 12-month NYMEX strip, HH front, HH back and Zone 3 basis, with daily changes and EWMA weights. |
| VaR | Delta by contract month, the single-factor (v3.4) and three-factor (v3.5) VaR side by side, and the VaR that is reported. |
| Summary | Page that goes in the ROC packet. Prints on one page. |
| RunLog | Official month-end results, one line per run, with the v3.4 method next to it for the parallel-run months. |
| ChangeLog | Version history and open issues. |
| Release Test | v3.5 release tests from MCR-2026-05, section 3. Pasted values. |
| METHOD |   |
| Live months | A contract month is live while its NYMEX last trade date is after the valuation date and the deal has not been terminated. A month that has settled but not yet been paid is carried by Settlements as a receivable or payable, not here. Same test for every product. For basis swaps see ChangeLog issue … |
| Swaps | Side is the agency's side of the fixed price: BUY = agency pays fixed, SELL = agency receives fixed. Unit value = forward - fixed price, signed by side. |
| Basis swaps | Product BASIS: fixed-for-floating on FGT Zone 3 basis (Inside FERC FGT Zone 3 index less NYMEX last day settle). BUY = agency pays the fixed basis, entered as K1. Unit value = Zone 3 basis forward - fixed basis, signed by side. Volumes, live test, payment date and discounting as for swaps. No Henry … |
| Options | Calls and costless collars (long call at K1, short put at K2), both on the NYMEX contract. Black-76 on the forward. Time in years = calendar days from the valuation date to the LN option expiry / 365. Premiums paid are not netted from MTM. No skew (issue 14). |
|   | If the model is run on or after an LN expiry while the future still trades, the option is carried at intrinsic value. This does not arise at a month-end. |
| Volatility | Each contract month uses its own at-the-money implied vol (Curve column H). The same vol applies to both legs of a collar. |
| Discounting | exp(-r x days to payment date / 365), r = continuously compounded zero rate for the contract month. Payment date = 5th business day of the delivery month. |
| Delta | HH delta = discounted MMBtu equivalent. Dollar delta = HH delta x forward. Zone 3 basis delta = discounted MMBtu of the basis swaps, reported on its own and never added to HH delta. |
| VaR | Parametric, 95% one-tailed, 5-day: 1.645 x sqrt(5) x portfolio standard deviation. Three factors: HH front (dollar delta, first three live contracts, log return), HH back (dollar delta, fourth live contract onward, log return), Zone 3 basis (basis delta in MMBtu, daily change in \$/MMBtu). |
|   | Covariance is exponentially weighted: decay 0.94, last 100 daily changes ending on the valuation date, mean taken as zero, weights rescaled to sum to 1. Stand-alone VaR uses one factor at a time. VaR is delta only: changes in implied vol are not a risk factor. |
| Factor history | Chain-linked: each day's change is measured on the same contracts as the day before, so there is no jump when the front month rolls off. NYMEX columns are indices, base 100 on 01-Oct-25. The basis column is a 12-month average level in \$/MMBtu. |
| v3.4 method | Kept for the October and November 2026 parallel run. Expiry: futures last trade date. Volatility: one flat vol, the at-the-money implied vol of the first live contract. VaR: net HH dollar delta x standard deviation of the last 60 daily log returns of the 12-month strip x 1.645 x sqrt(5). Each is … |
| Basis IN/OUT | Inputs row 20. v3.4 cannot hold basis deals, so they are set to OUT for the v3.4 side of the parallel run. Official runs use IN. |
| MONTH-END RUN |   |
| 1 | Save a new copy. Set the valuation date on Inputs. Leave the method settings on v3.5, v3.5, v3.5 and IN. |
| 2 | Replace the Curve block with the month-end marks: columns B to D, H and I. First live contract in row 5. Clear any rows left over at the bottom. The flat vol on Inputs reads row 5 by itself. Agree the Calendar dates to the marks file and add LN expiries for any new contract month. |
| 3 | Append the month's rows to PriceHist: columns A, B, D, E and F. Copy the formulas in C and G to J down. |
| 4 | Enter new deals, terminations and amendments on Trades. Add the matching rows to Ladder (columns A and B) and copy the formulas in C to Y down. Never delete a terminated deal: set the status and the termination date. Add any new counterparty on Inputs and Summary. |
| 5 | Check that the first four check cells on Summary read OK. The RunLog check reads NOT LOGGED until step 7. |
| 6 | Parallel run (November 2026 is the last one the ROC asked for): set Inputs rows 17 to 19 to v3.4 and row 20 to OUT. Note MTM, HH delta and VaR from Summary. Set all four back. |
| 7 | Add the line to RunLog as values, with the parallel figures in columns L to N. Summary picks them up from there. Live deals is on Trades, cell O1. The top of Summary must read Official settings. |
| RELEASES |   |
| Version rule | Any change to method, product coverage or layout is a new version: update the title on this tab, the method notes above and the ChangeLog, and keep the release test results in the workbook on a tab of their own. |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Parameter | Value | Source / note |   |
| Valuation date | 2026-10-30 | Month-end NYMEX settlement date |   |
| Flat volatility | 0.684 | ATM implied vol, first live contract. Read from Curve row 5. Used by the v3.4 volatility setting only |   |
| VaR confidence multiplier | 1.645 | 95% one-tailed |   |
| Holding period (trading days) | 5 | Risk Management Policy s. 6.2 |   |
| Volatility window (daily returns) | 60 | MCR-2025-03. Used by the v3.4 VaR setting only |   |
| VaR limit | 5000000 | Risk Management Policy, Schedule B |   |
| Amber trigger (% of limit) | 0.8 | Risk Management Policy, Schedule B. Applies to VaR and to counterparty thresholds |   |
| EWMA decay | 0.94 | MCR-2026-05 D; Risk Management Policy, Schedule B as amended 22-Oct-26 |   |
| EWMA window (daily changes) | 100 | MCR-2026-05 D; Risk Management Policy, Schedule B as amended 22-Oct-26 |   |
| HH front bucket (live contracts) | 3 | MCR-2026-05 D. First three live contracts = HH front, the rest = HH back |   |
| Method settings (parallel run, MCR-2026-05 F) |   |   |   |
| Setting | Value | Choices |   |
| Option expiry | v3.5 | v3.5 = LN option expiry date.  v3.4 = NYMEX futures last trade date |   |
| Option volatility | v3.5 | v3.5 = ATM implied vol of each contract month.  v3.4 = flat vol (B5) |   |
| VaR method | v3.5 | v3.5 = three factors, EWMA.  v3.4 = single factor, 60-day strip volatility |   |
| Basis deals | IN | IN = valued.  OUT = left out, for the v3.4 side of the parallel run and release test steps 0 to 2 |   |
| Settings in use | OFFICIAL v3.5 | Official figures need OFFICIAL v3.5. Shown at the top of Summary |   |
| Counterparties |   |   |   |
| Code | Unsecured threshold | Name | Note |
| REDF | 6000000 | Redfern Bank, N.A. |   |
| CALW | 5000000 | Calloway Energy Trading LLC |   |
| PINB | 5000000 | Pinebrook Commodities Inc. |   |
| HARM | 4000000 | Harmon &amp; Voss Merchant Energy LP |   |
| SABR | 2000000 | Sabal Ridge Energy Marketing, LLC | Added v3.5. Approved by Credit 9-Oct-26 |

**Sheet: Calendar**

| Contract calendar |   |   |   |   |
|---|---|---|---|---|
| LN option expiry: 30-Oct-26 marks file. n/a = expired before the first v3.5 run. |   |   |   |   |
| Contract month | Days | NG last trade date | Swap payment date | LN option expiry |
| 2026-01-01 | 31 | 2025-12-29 | 2026-01-08 | n/a |
| 2026-02-01 | 28 | 2026-01-28 | 2026-02-06 | n/a |
| 2026-03-01 | 31 | 2026-02-25 | 2026-03-06 | n/a |
| 2026-04-01 | 30 | 2026-03-27 | 2026-04-08 | n/a |
| 2026-05-01 | 31 | 2026-04-28 | 2026-05-07 | n/a |
| 2026-06-01 | 30 | 2026-05-27 | 2026-06-05 | n/a |
| 2026-07-01 | 31 | 2026-06-26 | 2026-07-08 | n/a |
| 2026-08-01 | 31 | 2026-07-29 | 2026-08-07 | n/a |
| 2026-09-01 | 30 | 2026-08-27 | 2026-09-08 | n/a |
| 2026-10-01 | 31 | 2026-09-28 | 2026-10-07 | n/a |
| 2026-11-01 | 30 | 2026-10-28 | 2026-11-06 | n/a |
| 2026-12-01 | 31 | 2026-11-25 | 2026-12-07 | 2026-11-24 |
| 2027-01-01 | 31 | 2026-12-29 | 2027-01-08 | 2026-12-28 |
| 2027-02-01 | 28 | 2027-01-27 | 2027-02-05 | 2027-01-26 |
| 2027-03-01 | 31 | 2027-02-24 | 2027-03-05 | 2027-02-23 |
| 2027-04-01 | 30 | 2027-03-29 | 2027-04-07 | 2027-03-25 |
| 2027-05-01 | 31 | 2027-04-28 | 2027-05-07 | 2027-04-27 |
| 2027-06-01 | 30 | 2027-05-26 | 2027-06-07 | 2027-05-25 |
| 2027-07-01 | 31 | 2027-06-28 | 2027-07-08 | 2027-06-25 |
| 2027-08-01 | 31 | 2027-07-28 | 2027-08-06 | 2027-07-27 |
| 2027-09-01 | 30 | 2027-08-27 | 2027-09-08 | 2027-08-26 |
| 2027-10-01 | 31 | 2027-09-28 | 2027-10-07 | 2027-09-27 |
| 2027-11-01 | 30 | 2027-10-27 | 2027-11-05 | 2027-10-26 |
| 2027-12-01 | 31 | 2027-11-26 | 2027-12-07 | 2027-11-24 |
| 2028-01-01 | 31 | 2027-12-29 | 2028-01-07 | 2027-12-28 |
| 2028-02-01 | 29 | 2028-01-27 | 2028-02-07 | 2028-01-26 |
| 2028-03-01 | 31 | 2028-02-25 | 2028-03-07 | 2028-02-24 |
| 2028-04-01 | 30 | 2028-03-29 | 2028-04-07 | 2028-03-28 |
| 2028-05-01 | 31 | 2028-04-26 | 2028-05-05 | 2028-04-25 |
| 2028-06-01 | 30 | 2028-05-26 | 2028-06-07 | 2028-05-25 |
| 2028-07-01 | 31 | 2028-06-28 | 2028-07-10 | 2028-06-27 |
| 2028-08-01 | 31 | 2028-07-27 | 2028-08-07 | 2028-07-26 |
| 2028-09-01 | 30 | 2028-08-29 | 2028-09-08 | 2028-08-28 |
| 2028-10-01 | 31 | 2028-09-27 | 2028-10-06 | 2028-09-26 |
| 2028-11-01 | 30 | 2028-10-27 | 2028-11-07 | 2028-10-26 |
| 2028-12-01 | 31 | 2028-11-28 | 2028-12-07 | 2028-11-27 |

**Sheet: Curve**

| Henry Hub and FGT Zone 3 basis curves at valuation date |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
|   | 2026-10-30 |   |   |   |   |   |   |   |
| No. | Contract month | NG settle \$/MMBtu | Zero rate (cc) | Last trade date | Payment date | Discount factor | ATM implied vol | Z3 basis fwd \$/MMBtu |
| 1 | 2026-12-01 | 4.118 | 0.0365 | 2026-11-25 | 2026-12-07 | 0.9962 | 0.684 | 0.215 |
| 2 | 2027-01-01 | 4.437 | 0.0363 | 2026-12-29 | 2027-01-08 | 0.9931 | 0.732 | 0.285 |
| 3 | 2027-02-01 | 4.216 | 0.0361 | 2027-01-27 | 2027-02-05 | 0.9904 | 0.741 | 0.27 |
| 4 | 2027-03-01 | 3.742 | 0.0359 | 2027-02-24 | 2027-03-05 | 0.9877 | 0.628 | 0.19 |
| 5 | 2027-04-01 | 3.529 | 0.0357 | 2027-03-29 | 2027-04-07 | 0.9846 | 0.472 | 0.175 |
| 6 | 2027-05-01 | 3.541 | 0.0356 | 2027-04-28 | 2027-05-07 | 0.9817 | 0.448 | 0.235 |
| 7 | 2027-06-01 | 3.688 | 0.0354 | 2027-05-26 | 2027-06-07 | 0.9789 | 0.451 | 0.41 |
| 8 | 2027-07-01 | 3.836 | 0.0353 | 2027-06-28 | 2027-07-08 | 0.976 | 0.459 | 0.545 |
| 9 | 2027-08-01 | 3.871 | 0.0352 | 2027-07-28 | 2027-08-06 | 0.9734 | 0.463 | 0.56 |
| 10 | 2027-09-01 | 3.829 | 0.0351 | 2027-08-27 | 2027-09-08 | 0.9703 | 0.47 | 0.43 |
| 11 | 2027-10-01 | 3.884 | 0.035 | 2027-09-28 | 2027-10-07 | 0.9677 | 0.476 | 0.26 |
| 12 | 2027-11-01 | 4.107 | 0.035 | 2027-10-27 | 2027-11-05 | 0.9651 | 0.468 | 0.185 |
| 13 | 2027-12-01 | 4.563 | 0.0349 | 2027-11-26 | 2027-12-07 | 0.9622 | 0.482 | 0.225 |
| 14 | 2028-01-01 | 4.842 | 0.0348 | 2027-12-29 | 2028-01-07 | 0.9595 | 0.501 | 0.295 |
| 15 | 2028-02-01 | 4.611 | 0.0348 | 2028-01-27 | 2028-02-07 | 0.9566 | 0.505 | 0.28 |
| 16 | 2028-03-01 | 4.028 | 0.0347 | 2028-02-25 | 2028-03-07 | 0.9541 | 0.457 | 0.195 |
| 17 | 2028-04-01 | 3.612 | 0.0347 | 2028-03-29 | 2028-04-07 | 0.9513 | 0.371 | 0.18 |
| 18 | 2028-05-01 | 3.598 | 0.0346 | 2028-04-26 | 2028-05-05 | 0.9489 | 0.358 | 0.24 |
| 19 | 2028-06-01 | 3.724 | 0.0346 | 2028-05-26 | 2028-06-07 | 0.946 | 0.361 | 0.415 |
| 20 | 2028-07-01 | 3.859 | 0.0346 | 2028-06-28 | 2028-07-10 | 0.943 | 0.364 | 0.55 |
| 21 | 2028-08-01 | 3.886 | 0.0345 | 2028-07-27 | 2028-08-07 | 0.9407 | 0.366 | 0.565 |
| 22 | 2028-09-01 | 3.841 | 0.0345 | 2028-08-29 | 2028-09-08 | 0.9378 | 0.369 | 0.435 |
| 23 | 2028-10-01 | 3.893 | 0.0345 | 2028-09-27 | 2028-10-06 | 0.9354 | 0.372 | 0.265 |
| 24 | 2028-11-01 | 4.102 | 0.0345 | 2028-10-27 | 2028-11-07 | 0.9325 | 0.368 | 0.19 |
| 25 | 2028-12-01 | 4.538 | 0.0345 | 2028-11-28 | 2028-12-07 | 0.9299 | 0.379 | 0.23 |
| 26 |   |   |   |   |   |   |   |   |
| 27 |   |   |   |   |   |   |   |   |
| 28 |   |   |   |   |   |   |   |   |
| 29 |   |   |   |   |   |   |   |   |
| 30 |   |   |   |   |   |   |   |   |
| 31 |   |   |   |   |   |   |   |   |
| 32 |   |   |   |   |   |   |   |   |
| 33 |   |   |   |   |   |   |   |   |
| 34 |   |   |   |   |   |   |   |   |
| 35 |   |   |   |   |   |   |   |   |
| 36 |   |   |   |   |   |   |   |   |

**Sheet: Trades**

| Deals |   |   |   |   |   |   |   |   |   |   |   |   | Live deals | 18 |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Deal | Trade date | Trader | Cpty | Product | Side | Start | End | MMBtu/day | K1 fixed / call strike / fixed basis | K2 put strike | Status | Term. date | Comment | Live months | Ladder rows |
| G25-007 | 2025-03-12 | M. Pena | REDF | SWAP | BUY | 2026-01-01 | 2026-12-01 | 5000 | 3.915 |   | ACTIVE |   |   | 1 | OK |
| G25-009 | 2025-04-03 | M. Pena | CALW | SWAP | BUY | 2026-04-01 | 2026-10-01 | 7500 | 3.68 |   | ACTIVE |   | Summer 26 strip | 0 | OK |
| G25-012 | 2025-05-21 | E. Flores | PINB | COLLAR | BUY | 2026-01-01 | 2026-12-01 | 5000 | 4.75 | 3.25 | ACTIVE |   | Costless | 1 | OK |
| G25-015 | 2025-06-17 | M. Pena | HARM | SWAP | BUY | 2026-11-01 | 2027-03-01 | 7500 | 4.085 |   | ACTIVE |   |   | 4 | OK |
| G25-018 | 2025-08-06 | E. Flores | REDF | CALL | BUY | 2026-01-01 | 2026-09-01 | 10000 | 5 |   | TERM | 2026-05-14 | Terminated at market, proceeds recd 19-May-26 | 0 | OK |
| G25-021 | 2025-09-09 | M. Pena | CALW | SWAP | BUY | 2027-01-01 | 2027-12-01 | 5000 | 3.795 |   | ACTIVE |   |   | 12 | OK |
| G25-024 | 2025-11-05 | E. Flores | PINB | COLLAR | BUY | 2026-11-01 | 2027-03-01 | 10000 | 5.25 | 3.4 | ACTIVE |   | Costless | 4 | OK |
| G25-026 | 2025-12-02 | M. Pena | REDF | SWAP | BUY | 2026-12-01 | 2027-02-01 | 5000 | 4.26 |   | ACTIVE |   |   | 3 | OK |
| G26-002 | 2026-01-22 | E. Flores | HARM | CALL | BUY | 2026-12-01 | 2027-03-01 | 7500 | 5.5 |   | ACTIVE |   |   | 4 | OK |
| G26-003 | 2026-02-10 | M. Pena | CALW | SWAP | BUY | 2027-04-01 | 2027-10-01 | 7500 | 3.565 |   | ACTIVE |   |   | 7 | OK |
| G26-005 | 2026-03-18 | M. Pena | REDF | COLLAR | BUY | 2027-04-01 | 2027-10-01 | 10000 | 4.5 | 3.1 | ACTIVE |   | Costless | 7 | OK |
| G26-006 | 2026-03-18 | M. Pena | REDF | SWAP | SELL | 2026-12-01 | 2026-12-01 | 2500 | 4.055 |   | ACTIVE |   | Trims G25-026/G25-007 Dec volume, outage at Unit 2 moved | 1 | OK |
| G26-008 | 2026-05-27 | E. Flores | PINB | CALL | BUY | 2027-06-01 | 2027-09-01 | 12500 | 4.75 |   | ACTIVE |   | Peak season only | 4 | OK |
| G26-010 | 2026-06-24 | M. Pena | HARM | SWAP | BUY | 2027-11-01 | 2028-03-01 | 5000 | 4.34 |   | ACTIVE |   |   | 5 | OK |
| G26-011 | 2026-07-29 | E. Flores | CALW | CALL | BUY | 2026-11-01 | 2027-02-01 | 5000 | 4.75 |   | TERM | 2026-10-21 | Closed out at market, proceeds recd 28-Oct-26 | 0 | OK |
| G26-013 | 2026-08-19 | M. Pena | PINB | COLLAR | BUY | 2027-11-01 | 2028-03-01 | 7500 | 5.5 | 3.65 | ACTIVE |   | Costless | 5 | OK |
| G26-014 | 2026-09-16 | E. Flores | REDF | SWAP | BUY | 2027-05-01 | 2027-09-01 | 5000 | 3.61 |   | ACTIVE |   |   | 5 | OK |
| G26-015 | 2026-10-07 | M. Pena | HARM | SWAP | BUY | 2027-01-01 | 2027-06-01 | 5000 | 3.905 |   | ACTIVE |   | H1-27 layer per hedge plan Q4 | 6 | OK |
| G26-016 | 2026-10-15 | E. Flores | SABR | BASIS | BUY | 2026-12-01 | 2027-03-01 | 15000 | 0.2125 |   | ACTIVE |   | First Z3 basis deal. Winter, all Z3 burn at Units 1-2 | 4 | OK |
| G26-017 | 2026-10-20 | M. Pena | PINB | COLLAR | BUY | 2028-01-01 | 2028-06-01 | 7500 | 4.95 | 3.45 | ACTIVE |   | Costless | 6 | OK |
| G26-018 | 2026-10-22 | E. Flores | CALW | BASIS | BUY | 2027-04-01 | 2027-10-01 | 20000 | 0.355 |   | ACTIVE |   | Summer 27 Z3 basis | 7 | OK |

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
| G25-007 | 2026-11-01 | 1 | SWAP | REDF | 1 | 30 | 2026-10-28 | 0 | 0 | 3.915 | 0 | 0 | 0 | 0 | 0 |
| G25-007 | 2026-12-01 | 1 | SWAP | REDF | 1 | 31 | 2026-11-25 | 1 | 155000 | 3.915 | 0 | 4.118 | 0 | 0.0712 | 0.9962 |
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
| G25-012 | 2026-11-01 | 3 | COLLAR | PINB | 1 | 30 | 2026-10-28 | 0 | 0 | 4.75 | 3.25 | 0 | 0 | 0 | 0 |
| G25-012 | 2026-12-01 | 3 | COLLAR | PINB | 1 | 31 | 2026-11-25 | 1 | 155000 | 4.75 | 3.25 | 4.118 | 0.684 | 0.0685 | 0.9962 |
| G25-015 | 2026-11-01 | 4 | SWAP | HARM | 1 | 30 | 2026-10-28 | 0 | 0 | 4.085 | 0 | 0 | 0 | 0 | 0 |
| G25-015 | 2026-12-01 | 4 | SWAP | HARM | 1 | 31 | 2026-11-25 | 1 | 232500 | 4.085 | 0 | 4.118 | 0 | 0.0712 | 0.9962 |
| G25-015 | 2027-01-01 | 4 | SWAP | HARM | 1 | 31 | 2026-12-29 | 1 | 232500 | 4.085 | 0 | 4.437 | 0 | 0.1644 | 0.9931 |
| G25-015 | 2027-02-01 | 4 | SWAP | HARM | 1 | 28 | 2027-01-27 | 1 | 210000 | 4.085 | 0 | 4.216 | 0 | 0.2438 | 0.9904 |
| G25-015 | 2027-03-01 | 4 | SWAP | HARM | 1 | 31 | 2027-02-24 | 1 | 232500 | 4.085 | 0 | 3.742 | 0 | 0.3205 | 0.9877 |
| G25-018 | 2026-01-01 | 5 | CALL | REDF | 1 | 31 | 2025-12-29 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | 0 |
| G25-018 | 2026-02-01 | 5 | CALL | REDF | 1 | 28 | 2026-01-28 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | 0 |
| G25-018 | 2026-03-01 | 5 | CALL | REDF | 1 | 31 | 2026-02-25 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | 0 |
| G25-018 | 2026-04-01 | 5 | CALL | REDF | 1 | 30 | 2026-03-27 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | 0 |
| G25-018 | 2026-05-01 | 5 | CALL | REDF | 1 | 31 | 2026-04-28 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | 0 |
| G25-018 | 2026-06-01 | 5 | CALL | REDF | 1 | 30 | 2026-05-27 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | 0 |
| G25-018 | 2026-07-01 | 5 | CALL | REDF | 1 | 31 | 2026-06-26 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | 0 |
| G25-018 | 2026-08-01 | 5 | CALL | REDF | 1 | 31 | 2026-07-29 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | 0 |
| G25-018 | 2026-09-01 | 5 | CALL | REDF | 1 | 30 | 2026-08-27 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | 0 |
| G25-021 | 2027-01-01 | 6 | SWAP | CALW | 1 | 31 | 2026-12-29 | 1 | 155000 | 3.795 | 0 | 4.437 | 0 | 0.1644 | 0.9931 |
| G25-021 | 2027-02-01 | 6 | SWAP | CALW | 1 | 28 | 2027-01-27 | 1 | 140000 | 3.795 | 0 | 4.216 | 0 | 0.2438 | 0.9904 |
| G25-021 | 2027-03-01 | 6 | SWAP | CALW | 1 | 31 | 2027-02-24 | 1 | 155000 | 3.795 | 0 | 3.742 | 0 | 0.3205 | 0.9877 |
| G25-021 | 2027-04-01 | 6 | SWAP | CALW | 1 | 30 | 2027-03-29 | 1 | 150000 | 3.795 | 0 | 3.529 | 0 | 0.411 | 0.9846 |
| G25-021 | 2027-05-01 | 6 | SWAP | CALW | 1 | 31 | 2027-04-28 | 1 | 155000 | 3.795 | 0 | 3.541 | 0 | 0.4932 | 0.9817 |
| G25-021 | 2027-06-01 | 6 | SWAP | CALW | 1 | 30 | 2027-05-26 | 1 | 150000 | 3.795 | 0 | 3.688 | 0 | 0.5699 | 0.9789 |
| G25-021 | 2027-07-01 | 6 | SWAP | CALW | 1 | 31 | 2027-06-28 | 1 | 155000 | 3.795 | 0 | 3.836 | 0 | 0.6603 | 0.976 |
| G25-021 | 2027-08-01 | 6 | SWAP | CALW | 1 | 31 | 2027-07-28 | 1 | 155000 | 3.795 | 0 | 3.871 | 0 | 0.7425 | 0.9734 |
| G25-021 | 2027-09-01 | 6 | SWAP | CALW | 1 | 30 | 2027-08-27 | 1 | 150000 | 3.795 | 0 | 3.829 | 0 | 0.8247 | 0.9703 |
| G25-021 | 2027-10-01 | 6 | SWAP | CALW | 1 | 31 | 2027-09-28 | 1 | 155000 | 3.795 | 0 | 3.884 | 0 | 0.9123 | 0.9677 |
| G25-021 | 2027-11-01 | 6 | SWAP | CALW | 1 | 30 | 2027-10-27 | 1 | 150000 | 3.795 | 0 | 4.107 | 0 | 0.9918 | 0.9651 |
| G25-021 | 2027-12-01 | 6 | SWAP | CALW | 1 | 31 | 2027-11-26 | 1 | 155000 | 3.795 | 0 | 4.563 | 0 | 1.074 | 0.9622 |
| G25-024 | 2026-11-01 | 7 | COLLAR | PINB | 1 | 30 | 2026-10-28 | 0 | 0 | 5.25 | 3.4 | 0 | 0 | 0 | 0 |

… (72 more rows and more columns in the original file)

**Sheet: PriceHist**

| Daily risk factor history (chain-linked, no roll jumps) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Date | NYMEX 12-month strip index | Strip daily log return | HH front index (c1-c3) | HH back index (c4-c15) | FGT Z3 12-month basis \$/MMBtu | HH front daily log return | HH back daily log return | Z3 basis daily change \$/MMBtu | EWMA weight |
| 2025-10-01 | 100 |   | 100 | 100 | 0.4825 |   |   |   |   |
| 2025-10-02 | 97.2212 | -0.0282 | 96.7469 | 97.3449 | 0.4706 | -0.0331 | -0.0269 | -0.0119 | 0 |
| 2025-10-03 | 95.9867 | -0.0128 | 94.5501 | 96.5661 | 0.4982 | -0.023 | -0.008 | 0.0276 | 0 |
| 2025-10-06 | 96.9032 | 0.0095 | 95.6696 | 97.3803 | 0.4776 | 0.0118 | 0.0084 | -0.0206 | 0 |
| 2025-10-07 | 95.8799 | -0.0106 | 94.7824 | 96.2703 | 0.4864 | -0.0093 | -0.0115 | 0.0088 | 0 |
| 2025-10-08 | 93.9481 | -0.0204 | 91.6455 | 94.9048 | 0.478 | -0.0337 | -0.0143 | -0.0084 | 0 |
| 2025-10-09 | 93.24 | -0.0076 | 90.0296 | 94.6418 | 0.4557 | -0.0178 | -0.0028 | -0.0223 | 0 |
| 2025-10-10 | 91.6181 | -0.0175 | 88.5087 | 92.9249 | 0.4591 | -0.017 | -0.0183 | 0.0034 | 0 |
| 2025-10-13 | 91.9468 | 0.0036 | 88.6143 | 93.3851 | 0.4212 | 0.0012 | 0.0049 | -0.0379 | 0 |
| 2025-10-14 | 93.6862 | 0.0187 | 90.959 | 94.8947 | 0.3893 | 0.0261 | 0.016 | -0.0319 | 0 |
| 2025-10-15 | 94.9046 | 0.0129 | 92.3638 | 95.9972 | 0.3885 | 0.0153 | 0.0116 | -0.0008 | 0 |
| 2025-10-16 | 96.6387 | 0.0181 | 93.6206 | 98.0277 | 0.4003 | 0.0135 | 0.0209 | 0.0118 | 0 |
| 2025-10-17 | 96.946 | 0.0032 | 93.6523 | 98.4575 | 0.4345 | 0.0003 | 0.0044 | 0.0342 | 0 |
| 2025-10-20 | 98.4262 | 0.0152 | 96.3667 | 99.3729 | 0.445 | 0.0286 | 0.0093 | 0.0105 | 0 |
| 2025-10-21 | 96.8044 | -0.0166 | 93.5678 | 98.2628 | 0.4459 | -0.0295 | -0.0112 | 0.0009 | 0 |
| 2025-10-22 | 96.278 | -0.0055 | 92.3532 | 98.101 | 0.4464 | -0.0131 | -0.0016 | 0.0005 | 0 |
| 2025-10-23 | 96.6654 | 0.004 | 94.0748 | 97.7622 | 0.4217 | 0.0185 | -0.0035 | -0.0247 | 0 |
| 2025-10-24 | 94.8111 | -0.0194 | 91.73 | 96.0452 | 0.424 | -0.0252 | -0.0177 | 0.0023 | 0 |
| 2025-10-27 | 95.6234 | 0.0085 | 92.8285 | 96.7659 | 0.4145 | 0.0119 | 0.0075 | -0.0095 | 0 |
| 2025-10-28 | 99.2332 | 0.0371 | 98.0355 | 99.689 | 0.4175 | 0.0546 | 0.0298 | 0.003 | 0 |
| 2025-10-29 | 97.2292 | -0.0204 | 95.3422 | 98.0049 | 0.3995 | -0.0279 | -0.017 | -0.018 | 0 |
| 2025-10-30 | 95.1523 | -0.0216 | 92.084 | 96.5178 | 0.4248 | -0.0348 | -0.0153 | 0.0253 | 0 |
| 2025-10-31 | 95.0553 | -0.001 | 91.972 | 96.4284 | 0.4149 | -0.0012 | -0.0009 | -0.0099 | 0 |
| 2025-11-03 | 94.6541 | -0.0042 | 90.628 | 96.5302 | 0.4219 | -0.0147 | 0.0011 | 0.007 | 0 |
| 2025-11-04 | 94.7459 | 0.001 | 89.7931 | 97.1285 | 0.4152 | -0.0093 | 0.0062 | -0.0067 | 0 |
| 2025-11-05 | 95.0081 | 0.0028 | 89.0702 | 97.9627 | 0.4251 | -0.0081 | 0.0086 | 0.0099 | 0 |
| 2025-11-06 | 94.0589 | -0.01 | 88.6426 | 96.6667 | 0.4387 | -0.0048 | -0.0133 | 0.0136 | 0 |
| 2025-11-07 | 93.516 | -0.0058 | 88.0215 | 96.1429 | 0.4206 | -0.007 | -0.0054 | -0.0181 | 0 |
| 2025-11-10 | 93.4583 | -0.0006 | 88.9175 | 95.5743 | 0.39 | 0.0101 | -0.0059 | -0.0306 | 0 |
| 2025-11-11 | 91.864 | -0.0172 | 86.6164 | 94.2585 | 0.3932 | -0.0262 | -0.0139 | 0.0032 | 0 |
| 2025-11-12 | 92.5641 | 0.0076 | 87.9706 | 94.6681 | 0.3826 | 0.0155 | 0.0043 | -0.0106 | 0 |
| 2025-11-13 | 92.4488 | -0.0012 | 87.8891 | 94.5465 | 0.3597 | -0.0009 | -0.0013 | -0.0229 | 0 |
| 2025-11-14 | 92.2836 | -0.0018 | 87.207 | 94.6086 | 0.3907 | -0.0078 | 0.0007 | 0.031 | 0 |
| 2025-11-17 | 93.5764 | 0.0139 | 89.223 | 95.5967 | 0.3928 | 0.0229 | 0.0104 | 0.0021 | 0 |
| 2025-11-18 | 93.4347 | -0.0015 | 89.0091 | 95.4825 | 0.4086 | -0.0024 | -0.0012 | 0.0158 | 0 |
| 2025-11-19 | 92.9627 | -0.0051 | 88.6222 | 94.9263 | 0.3977 | -0.0044 | -0.0058 | -0.0109 | 0 |
| 2025-11-20 | 93.9776 | 0.0109 | 90.4346 | 95.5644 | 0.3919 | 0.0202 | 0.0067 | -0.0058 | 0 |
| 2025-11-21 | 92.2573 | -0.0185 | 88.9379 | 93.68 | 0.3967 | -0.0167 | -0.0199 | 0.0048 | 0 |
| 2025-11-24 | 93.1122 | 0.0092 | 89.9153 | 94.4944 | 0.378 | 0.0109 | 0.0087 | -0.0187 | 0 |
| 2025-11-25 | 92.2233 | -0.0096 | 89.1619 | 93.5038 | 0.3824 | -0.0084 | -0.0105 | 0.0044 | 0 |
| 2025-11-26 | 95.6909 | 0.0369 | 93.8718 | 96.4418 | 0.3666 | 0.0515 | 0.0309 | -0.0158 | 0 |
| 2025-11-28 | 95.5575 | -0.0014 | 94.249 | 96.042 | 0.3445 | 0.004 | -0.0042 | -0.0221 | 0 |
| 2025-12-01 | 97.2849 | 0.0179 | 96.1044 | 97.7489 | 0.3568 | 0.0195 | 0.0176 | 0.0123 | 0 |
| 2025-12-02 | 101.143 | 0.0389 | 101.243 | 101.079 | 0.3773 | 0.0521 | 0.0335 | 0.0205 | 0 |
| 2025-12-03 | 102.221 | 0.0106 | 102.354 | 102.156 | 0.4034 | 0.0109 | 0.0106 | 0.0261 | 0 |
| 2025-12-04 | 95.8167 | -0.0647 | 94.6058 | 96.1843 | 0.394 | -0.0787 | -0.0602 | -0.0094 | 0 |
| 2025-12-05 | 98.6761 | 0.0294 | 97.0627 | 99.3503 | 0.3929 | 0.0256 | 0.0324 | -0.0011 | 0 |
| 2025-12-08 | 98.9199 | 0.0025 | 97.0321 | 99.7624 | 0.3855 | -0.0003 | 0.0041 | -0.0074 | 0 |
| 2025-12-09 | 99.2459 | 0.0033 | 97.9598 | 99.7722 | 0.3961 | 0.0095 | 0.0001 | 0.0106 | 0 |
| 2025-12-10 | 98.4065 | -0.0085 | 98.2452 | 98.3547 | 0.3937 | 0.0029 | -0.0143 | -0.0024 | 0 |
| 2025-12-11 | 98.5939 | 0.0019 | 99.5501 | 97.9843 | 0.4009 | 0.0132 | -0.0038 | 0.0072 | 0 |
| 2025-12-12 | 97.3644 | -0.0125 | 97.7355 | 97.0254 | 0.4486 | -0.0184 | -0.0098 | 0.0477 | 0 |
| 2025-12-15 | 100.414 | 0.0308 | 102.211 | 99.4705 | 0.4737 | 0.0448 | 0.0249 | 0.0251 | 0 |
| 2025-12-16 | 99.2382 | -0.0118 | 101.416 | 98.0407 | 0.4514 | -0.0078 | -0.0145 | -0.0223 | 0 |
| 2025-12-17 | 98.712 | -0.0053 | 100.957 | 97.4693 | 0.4657 | -0.0045 | -0.0058 | 0.0143 | 0 |
| 2025-12-18 | 96.8485 | -0.0191 | 97.4908 | 96.3388 | 0.4282 | -0.0349 | -0.0117 | -0.0375 | 0 |
| 2025-12-19 | 96.8947 | 0.0005 | 96.7364 | 96.8145 | 0.4209 | -0.0078 | 0.0049 | -0.0073 | 0 |
| 2025-12-22 | 94.4923 | -0.0251 | 94.2999 | 94.3547 | 0.3871 | -0.0255 | -0.0257 | -0.0338 | 0 |

… (215 more rows in the original file)

**Sheet: VaR**

| Value-at-risk |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| No. | Contract month | HH delta MMBtu | NG settle | Dollar delta | HH factor | Z3 basis delta MMBtu | Single-factor VaR (v3.4 method) |   |   |   |   |
| 1 | 2026-12-01 | 596762 | 4.118 | 2,457,466.33 | HH front | 463236 | Net dollar delta | 45,541,756.50 |   |   |   |
| 2 | 2027-01-01 | 905729 | 4.437 | 4,018,717.48 | HH front | 461774 | Last history row | 273 |   |   |   |
| 3 | 2027-02-01 | 838915 | 4.216 | 3,536,865.37 | HH front | 415949 | Daily volatility, 12-month strip | 0.0207 |   |   |   |
| 4 | 2027-03-01 | 744308 | 3.742 | 2,785,200.72 | HH back | 459273 | Confidence multiplier | 1.645 |   |   |   |
| 5 | 2027-04-01 | 674282 | 3.529 | 2,379,539.66 | HH back | 590741 | Holding period (days) | 5 |   |   |   |
| 6 | 2027-05-01 | 852933 | 3.541 | 3,020,235.97 | HH back | 608676 | 95% 5-day VaR, single factor | 3,475,179.58 |   |   |   |
| 7 | 2027-06-01 | 936721 | 3.688 | 3,454,627.47 | HH back | 587333 |   |   |   |   |   |
| 8 | 2027-07-01 | 850637 | 3.836 | 3,263,044.22 | HH back | 605131 |   |   |   |   |   |
| 9 | 2027-08-01 | 867241 | 3.871 | 3,357,088.28 | HH back | 603482 |   |   |   |   |   |
| 10 | 2027-09-01 | 845489 | 3.829 | 3,237,378.25 | HH back | 582209 | Three-factor VaR (v3.5 method) | HH front | HH back | Zone 3 basis | Total |
| 11 | 2027-10-01 | 583766 | 3.884 | 2,267,345.65 | HH back | 599997 | Exposure (dollar delta \$; basis MMBtu) | 10,013,049.18 | 35,528,707.31 | 5,977,802.15 |   |
| 12 | 2027-11-01 | 432809 | 4.107 | 1,777,544.81 | HH back | 0 | Daily volatility (log return; basis \$/MMBtu) | 0.038 | 0.0207 | 0.0171 |   |
| 13 | 2027-12-01 | 453270 | 4.563 | 2,068,271.54 | HH back | 0 | Stand-alone 95% 5-day VaR | 1,399,735.39 | 2,705,092.59 | 376065 | 4,480,893.45 |
| 14 | 2028-01-01 | 483921 | 4.842 | 2,343,143.56 | HH back | 0 |   |   |   |   |   |
| 15 | 2028-02-01 | 451774 | 4.611 | 2,083,130.09 | HH back | 0 |   |   |   |   |   |
| 16 | 2028-03-01 | 465927 | 4.028 | 1,876,753.40 | HH back | 0 | EWMA covariance matrix (daily, zero mean) | HH front | HH back | Zone 3 basis |   |
| 17 | 2028-04-01 | 146233 | 3.612 | 528193 | HH back | 0 | HH front | 0.0014 | 0.0007 | 0.0001 |   |
| 18 | 2028-05-01 | 150202 | 3.598 | 540427 | HH back | 0 | HH back | 0.0007 | 0.0004 | 0.0001 |   |
| 19 | 2028-06-01 | 146827 | 3.724 | 546784 | HH back | 0 | Zone 3 basis | 0.0001 | 0.0001 | 0.0003 |   |
| 20 | 2028-07-01 | 0 | 3.859 | 0 | HH back | 0 |   |   |   |   |   |
| 21 | 2028-08-01 | 0 | 3.886 | 0 | HH back | 0 |   |   |   |   |   |
| 22 | 2028-09-01 | 0 | 3.841 | 0 | HH back | 0 | Implied correlation | HH front | HH back | Zone 3 basis |   |
| 23 | 2028-10-01 | 0 | 3.893 | 0 | HH back | 0 | HH front | 1 | 0.9471 | 0.194 |   |
| 24 | 2028-11-01 | 0 | 4.102 | 0 | HH back | 0 | HH back | 0.9471 | 1 | 0.1908 |   |
| 25 | 2028-12-01 | 0 | 4.538 | 0 | HH back | 0 | Zone 3 basis | 0.194 | 0.1908 | 1 |   |
| 26 |   | 0 | 0 | 0 |   | 0 |   |   |   |   |   |
| 27 |   | 0 | 0 | 0 |   | 0 | Sum of EWMA weights (must be 1) | 1 |   |   |   |
| 28 |   | 0 | 0 | 0 |   | 0 | Portfolio daily standard deviation \$ | 1,126,918.55 |   |   |   |
| 29 |   | 0 | 0 | 0 |   | 0 | Sum of stand-alone VaR | 4,480,893.45 |   |   |   |
| 30 |   | 0 | 0 | 0 |   | 0 | Diversification | -335713 |   |   |   |
| 31 |   | 0 | 0 | 0 |   | 0 | 95% 5-day VaR, three-factor | 4,145,180.36 |   |   |   |
| 32 |   | 0 | 0 | 0 |   | 0 |   |   |   |   |   |
| 33 |   | 0 | 0 | 0 |   | 0 | Reported VaR (per setting on Inputs) | v3.5 |   |   |   |
| 34 |   | 0 | 0 | 0 |   | 0 | 95% 5-day VaR | 4,145,180.36 |   |   |   |
| 35 |   | 0 | 0 | 0 |   | 0 | Limit | 5000000 |   |   |   |
| 36 |   | 0 | 0 | 0 |   | 0 | Utilization | 0.829 |   |   |   |
|   | Total | 11,427,744.03 |   | 45,541,756.50 |   | 5,977,802.15 |   |   |   |   |   |

**Sheet: Summary**

| Natural Gas Hedge Book: Month-End Risk Summary |   |   |   |   |   |
|---|---|---|---|---|---|
| Valuation date | 2026-10-30 | Model RM-004 v3.5 | Official settings |   |   |
| Headline | Value |   |   |   |   |
| Fair value (MTM) \$ | 1,680,633.94 |   |   |   |   |
| HH delta, MMBtu equivalent | 11,427,744.03 |   |   |   |   |
| HH dollar delta \$ | 45,541,756.50 |   |   |   |   |
| Zone 3 basis delta, MMBtu | 5,977,802.15 |   |   |   |   |
| 95% 5-day VaR \$ | 4,145,180.36 |   |   |   |   |
| VaR limit \$ | 5000000 |   |   |   |   |
| VaR utilization | 0.829 |   |   |   |   |
| VaR status | AMBER | Above the 80% trigger (\$4,000,000), within the limit |   |   |   |
| VaR by factor | Exposure | Daily volatility | Stand-alone VaR \$ |   |   |
| HH front: first 3 live contracts, dollar delta \$ | 10,013,049.18 | 0.038 | 1,399,735.39 |   |   |
| HH back: live contract 4 onward, dollar delta \$ | 35,528,707.31 | 0.0207 | 2,705,092.59 |   |   |
| Zone 3 basis: MMBtu, volatility in \$/MMBtu | 5,977,802.15 | 0.0171 | 376065 |   |   |
| Diversification between factors |   |   | -335713 |   |   |
| Total VaR |   |   | 4,145,180.36 |   |   |
| By product | MTM \$ | HH delta MMBtu | Z3 basis delta MMBtu |   |   |
| SWAP | 717298 | 7,143,130.67 | 0 |   |   |
| CALL | 548137 | 698884 | 0 |   |   |
| COLLAR | 288695 | 3,585,729.21 | 0 |   |   |
| BASIS | 126504 | 0 | 5,977,802.15 |   |   |
| Total | 1,680,633.94 | 11,427,744.03 | 5,977,802.15 |   |   |
| By counterparty | MTM \$ | Unsecured threshold \$ | Exposure \$ | Used | Status |
| Redfern Bank, N.A. | 260070 | 6000000 | 260070 | 0.0433 | GREEN |
| Calloway Energy Trading LLC | 603184 | 5000000 | 603184 | 0.1206 | GREEN |
| Pinebrook Commodities Inc. | 584551 | 5000000 | 584551 | 0.1169 | GREEN |
| Harmon &amp; Voss Merchant Energy LP | 184610 | 4000000 | 184610 | 0.0462 | GREEN |
| Sabal Ridge Energy Marketing, LLC | 48220.1 | 2000000 | 48220.1 | 0.0241 | GREEN |
| Total | 1,680,633.94 |   |   |   |   |
| By delivery year | MTM \$ | HH delta MMBtu | Z3 basis delta MMBtu |   |   |
| 2026 | 23422.6 | 596762 | 463236 |   |   |
| 2027 | 1,430,203.63 | 8,986,098.55 | 5,514,565.80 |   |   |
| 2028 | 227008 | 1,844,883.38 | 0 |   |   |
| Total | 1,680,633.94 | 11,427,744.03 | 5,977,802.15 |   |   |
| Parallel run: both methods on this book | v3.5 official | v3.4 method | Change |   |   |
| Fair value (MTM) \$ | 1,680,633.94 | 2183279 | -502645 |   |   |
| HH delta, MMBtu equivalent | 11,427,744.03 | 12089957 | -662213 |   |   |
| 95% 5-day VaR \$ | 4,145,180.36 | 3670303 | 474877 |   |   |
| VaR utilization | 0.829 | 0.7341 | 0.095 |   |   |
| VaR status | AMBER | GREEN |   |   |   |
| v3.4 method: futures last trade date, flat front-month vol, single-factor VaR. It cannot hold basis deals, so they are left out. |   |   |   |   |   |
| Check: product, counterparty and year totals = Ladder | OK |   |   |   |   |
| Check: VaR deltas = Ladder deltas | OK |   |   |   |   |
| Check: Ladder has every month of every deal | OK |   |   |   |   |
| Check: curve, expiries and history complete at valuation date | OK |   |   |   |   |
| Check: RunLog line for this date = this page | OK |   |   |   |   |

**Sheet: RunLog**

| Official month-end results |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From v3.5 the official VaR is three-factor. Flat vol and strip vol feed only the v3.4 method in columns L to N, which leaves the basis deals out. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Valuation date | Run date | Version | Flat vol | Live deals | MTM \$ | HH delta MMBtu | Daily vol, strip | 95% 5-day VaR \$ | Run by | Z3 basis delta MMBtu | Parallel v3.4 method: MTM \$ | Parallel v3.4 method: HH delta | Parallel v3.4 method: VaR \$ |
| 2026-01-30 | 2026-02-03 | 3.3 | 0.71 | 9 | -2310097 | 9166716 | 0.0194 | 2308327 | K. Reid |   |   |   |   |
| 2026-02-27 | 2026-03-04 | 3.3 | 0.585 | 10 | -5941044 | 10088916 | 0.021 | 2490572 | K. Reid |   |   |   |   |
| 2026-03-31 | 2026-04-02 | 3.4 | 0.49 | 12 | -8630309 | 10828081 | 0.0183 | 2163381 | K. Reid |   |   |   |   |
| 2026-04-30 | 2026-05-04 | 3.4 | 0.465 | 12 | -7289017 | 10178832 | 0.0166 | 1908823 | K. Reid |   |   |   |   |
| 2026-05-29 | 2026-06-03 | 3.4 | 0.47 | 12 | -2296995 | 9939168 | 0.0184 | 2356247 | K. Reid |   |   |   |   |
| 2026-06-30 | 2026-07-02 | 3.4 | 0.485 | 13 | -2632773 | 10152127 | 0.0172 | 2257446 | K. Reid |   |   |   |   |
| 2026-07-31 | 2026-08-04 | 3.4 | 0.51 | 14 | -1727952 | 9907503 | 0.0173 | 2259794 | K. Reid |   |   |   |   |
| 2026-08-31 | 2026-09-03 | 3.4 | 0.545 | 15 | 2574060 | 10499156 | 0.0154 | 2410554 | K. Reid |   |   |   |   |
| 2026-09-30 | 2026-10-02 | 3.4 | 0.617 | 15 | 5295779 | 11030039 | 0.0147 | 2555430 | K. Reid |   |   |   |   |
| 2026-10-30 | 2026-11-10 | 3.5 | 0.684 | 18 | 1680634 | 11427744 | 0.0207 | 4145180 | R. Richardson | 5977802 | 2183279 | 12089957 | 3670303 |

**Sheet: ChangeLog**

| Version history |   |   |   |   |   |
|---|---|---|---|---|---|
| Version | Date | Request | Change | Made by | Approved by |
| 3.5 | 2026-11-10 | MCR-2026-05 | First run 30-Oct-26 month-end. (A) Option time runs to the LN option expiry. (B) ATM implied vol by contract month. (C) BASIS product: FGT Zone 3 basis swaps, with Zone 3 basis delta. (D) Three-factor EWMA VaR. (E) Summary: BASIS line, basis delta, VaR by factor, Sabal Ridge Energy Marketing … | R. Richardson | D. Johnston (ROC, 22-Oct-26) |
| 3.4 | 2026-03-27 | MCR-2026-02 | Terminated deals handled by termination date on Trades instead of deleting rows. Counterparty threshold table added to Summary. | K. Reid | O. Simpson |
| 3.3 | 2025-09-30 | MCR-2025-03 | VaR volatility window lengthened from 30 to 60 daily returns. Strip index chain-linked. | K. Reid | O. Simpson |
| 3.2 | 2025-05-30 | MCR-2025-01 | Costless collars added (long call, short put). | K. Reid | O. Simpson |
| 3.1 | 2024-11-22 | MCR-2024-05 | Discounting moved from one rate to zero rates by contract month. | N. Delgado | O. Simpson |
| 3.0 | 2024-06-28 | MCR-2024-02 | Rebuilt from the 2019 settlement workbook. Ladder layout, one row per deal per month. | N. Delgado | D. Johnston |
| Issues |   |   |   |   |   |
| No. | Raised | Raised by | Issue | Status | Closed in |
| 9 | 2026-01-13 | N. Li | Terminated deals disappear from history when the row is deleted. | Closed | 3.4 |
| 10 | 2026-04-08 | M. Pena | Flat prompt-month vol is carried out to the whole option book. Summer and 2028 options look rich against broker marks. | Closed | 3.5 |
| 11 | 2026-06-03 | K. Reid | Option time value runs to the futures last trade date. NYMEX LN options expire one business day earlier. | Closed | 3.5 |
| 12 | 2026-07-15 | E. Flores | No way to book FGT Zone 3 basis swaps. | Closed | 3.5 |
| 13 | 2026-08-11 | O. Simpson | VaR has one factor. Front months move more than the back of the curve, and basis will not be captured at all. | Closed | 3.5 |
| 14 | 2026-08-11 | M. Pena | No skew: all strikes use at-the-money vol. Not material at current volumes, revisit FY27 budget. | Deferred |   |
| 15 | 2026-11-10 | R. Richardson | A basis month drops out at the NYMEX last trade date (MCR-2026-05 C), but the Inside FERC FGT Zone 3 index for that month is published later, in the first-of-month issue. At the 30-Nov-26 run, December leaves the model with its index still unknown (G26-016, 465,000 MMBtu). Agree who carries it: … | Open |   |

**Sheet: Release Test**

| v3.5 release tests (MCR-2026-05, section 3) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Run by R. Richardson. Every result is pasted from a full recalculation of this workbook with the settings shown. Differences, changes and pass/fail are formulas on the pasted values. |   |   |   |   |   |   |   |   |   |   |   |
| Test 1: 30 September 2026, v3.5 on v3.4 settings |   |   |   |   |   |   |   |   |   |   |   |
|   | Measure | RunLog 30-Sep-26 | v3.5 result | Difference | Tolerance | Result |   |   |   |   |   |
|   | MTM \$ | 5295779 | 5,295,779.00 | -0.0019 | 1 | PASS |   |   |   |   |   |
|   | HH delta MMBtu | 11030039 | 11,030,038.96 | -0.0443 | 1 | PASS |   |   |   |   |   |
|   | 95% 5-day VaR \$ | 2555430 | 2,555,430.46 | 0.455 | 1 | PASS |   |   |   |   |   |
|   | Live deals (memo) | 15 | 15 | 0 | 0 | PASS |   |   |   |   |   |
|   | Daily vol, strip (memo) | 0.0147 | 0.0147 | 0 | 0 | PASS |   |   |   |   |   |
| To repeat: in a copy, set the valuation date to 30-Sep-26 and Inputs rows 17 to 19 to v3.4. Paste the 30-Sep marks from the Curve tab of v3.4 into Curve B to D, and 61.7% into H5. Delete G26-015 to G26-018 from Trades (rows 21 to 24) |   |   |   |   |   |   |   |   |   |   |   |
| and Ladder (rows 111 to 133). G26-011 stays in: it was terminated on 21-Oct, after the valuation date. The curve check on Summary reads CHECK in this run because September has no vol or basis marks by month. |   |   |   |   |   |   |   |   |   |   |   |
| Test 2: 30 October 2026, step from v3.4 to v3.5 (cumulative) |   |   |   |   |   |   |   |   |   |   |   |
| Step | Setting | Option expiry | Option volatility | Basis deals | VaR method | MTM \$ | HH delta MMBtu | Z3 basis delta MMBtu | 95% 5-day VaR \$ | % of limit | Status |
| 0 | v3.4 methods, basis deals left out | v3.4 | v3.4 | OUT | v3.4 | 2,183,278.90 | 12,089,957.16 | 0 | 3,670,303.16 | 0.7341 | GREEN |
| 1 | Step 0 + option expiry (A) | v3.5 | v3.4 | OUT | v3.4 | 2,174,948.92 | 12,076,822.86 | 0 | 3,666,261.59 | 0.7333 | GREEN |
| 2 | Step 1 + vol by month (B) | v3.5 | v3.5 | OUT | v3.4 | 1,554,130.27 | 11,427,744.03 | 0 | 3,475,179.58 | 0.695 | GREEN |
| 3 | Step 2 + basis deals (C) | v3.5 | v3.5 | IN | v3.4 (HH only) | 1,680,633.94 | 11,427,744.03 | 5,977,802.15 | 3,475,179.58 | 0.695 | GREEN |
| 4 | Step 3 + three-factor VaR (D) = v3.5 official | v3.5 | v3.5 | IN | v3.5 | 1,680,633.94 | 11,427,744.03 | 5,977,802.15 | 4,145,180.36 | 0.829 | AMBER |
| memo | Step 4 with basis deals left out | v3.5 | v3.5 | OUT | v3.5 | 1,554,130.27 | 11,427,744.03 | 0 | 4,055,691.77 | 0.8111 | AMBER |
| Change from the step before |   |   |   |   |   |   |   |   |   |   |   |
| Step | What changed |   |   |   |   | MTM \$ | HH delta MMBtu | Z3 basis delta MMBtu | 95% 5-day VaR \$ |   |   |
| 1 | Option time 1 business day (1 to 4 calendar days) shorter |   |   |   |   | -8329.98 | -13134.3 | 0 | -4041.57 |   |   |
| 2 | Vols of 36% to 74% by month replace 68.4% on every month |   |   |   |   | -620819 | -649079 | 0 | -191082 |   |   |
| 3 | G26-016 and G26-018 added. No HH delta, so no v3.4 VaR |   |   |   |   | 126504 | 0 | 5,977,802.15 | 0 |   |   |
| 4 | Three-factor VaR replaces single factor |   |   |   |   | 0 | 0 | 0 | 670001 |   |   |
|   | Step 0 to step 4 |   |   |   |   | -502645 | -662213 | 5,977,802.15 | 474877 |   |   |
| Step 4 VaR change: the three-factor method on the HH book alone adds the difference between the memo line and step 2. The basis deals add the rest (step 4 less the memo line). |   |   |   |   |   |   |   |   |   |   |   |
| Further checks |   |   |   |   |   |   |   |   |   |   |   |
|   | Check | Workbook | Compared with | Difference | Tolerance | Result |   |   |   |   |   |
|   | Step 4 MTM = official RunLog line | 1,680,633.94 | 1680634 | -0.0616 | 1 | PASS |   |   |   |   |   |
|   | Step 4 HH delta = official RunLog line | 11,427,744.03 | 11427744 | 0.0292 | 1 | PASS |   |   |   |   |   |
|   | Step 4 VaR = official RunLog line | 4,145,180.36 | 4145180 | 0.3551 | 1 | PASS |   |   |   |   |   |
|   | Step 4 MTM = recalculation outside Excel | 1,680,633.94 | 1,680,633.94 | 0 | 1 | PASS |   |   |   |   |   |
|   | Step 4 HH delta = recalculation outside Excel | 11,427,744.03 | 11,427,744.03 | 0 | 1 | PASS |   |   |   |   |   |
|   | Step 4 Z3 basis delta = recalculation outside Excel | 5,977,802.15 | 5,977,802.15 | 0 | 1 | PASS |   |   |   |   |   |
|   | Step 4 VaR = recalculation outside Excel | 4,145,180.36 | 4,145,180.36 | 0 | 1 | PASS |   |   |   |   |   |
|   | G26-016 total MMBtu = Sabal Ridge confirm | 1815000 | 1815000 | 0 | 1 | PASS |   |   |   |   |   |
| The recalculation outside Excel was written separately in Python and reads the source files directly. It also agrees with every step of Test 1 and Test 2 to within \$1 and 1 MMBtu. |   |   |   |   |   |   |   |   |   |   |   |
| Post-release review |   |   |   |   |   |   |   |   |   |   |   |
|   | Reviewer | Date | Result | Comments |   |   |   |   |   |   |   |
|   | Natalie Delgado |   |   |   |   |   |   |   |   |   |   |
