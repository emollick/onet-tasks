# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## batten\_lyle\_offerings\_2026-07-20.eml

[Open the file](inputs/batten_lyle_offerings_2026-07-20.eml) · email, 2 KB

```
From: Soo-ah Welch <swelch@battenlyle.com>
To: Keith Webb <kwebb@coentiesmutual.com>
Date: Mon, 20 Jul 2026 08:41:17 -0400
Subject: B&L IG offerings 7/20

Morning Keith -

Quick one before the open. Secondary was heavy all week with the bank calendar, and Tuesday's CPI took the front end up more than the long end. Lots of 1-3yr bank paper came back to the Street. Utilities quiet, hardly any supply. Calendar should slow down ahead of the Fed on the 28th/29th.

Offered side below, spread to the on-the-run shown, yield to worst (bank FTFs to the call). T+1. Subject.

Marks 8:30:  2Y 3.78 / 3Y 3.80 / 5Y 3.91 / 7Y 4.07 / 10Y 4.29

  SIZE  CUSIP      BOND                           CALL      RATING     OFFER
------------------------------------------------------------------------------
 2,000  81372MDN8  CRLS 4.65 03/12/28             NCL       A/A2       +56/2yr
 5,000  495053HQ6  LAKU 4.96 07/17/32 FTF         07/17/31  A-/A3      +94/5yr
 1,500  98859YBE0  GBBK 5.66 02/02/33 FTF         02/02/32  BBB+/Baa1  +125/5yr
 1,500  72588THD0  CORPL 4.30 11/01/29            10/01/29  A/A1       +54/3yr
   500  926015DJ4  TRED 2.05 09/15/31             06/15/31  A/A2       +72/5yr
 2,000  218605EX7  BMGT 4.55 03/01/31             02/01/31  BBB+/Baa1  +84/5yr
 1,000  050397CC0  ELMD 4.45 02/15/29             01/15/29  A/A2       +37/3yr
 3,000  158870DV4  QLLN 1.80 11/15/30             08/15/30  A/A1       +50/5yr
 2,000  83604QAC2  SCHS 3.15 11/15/30             08/15/30  A+/A1      +54/5yr
 1,500  875943ER9  KEEL 4.75 09/15/33             06/15/33  A/A2       +81/7yr

Sizes in thousands. SCHS is Sorrel Creek Health System taxable, know it is not your usual but it is clean and it trades.
The ELMD is an inquiry piece, probably firm there.

Shout if anything fits,
Soo-ah

Soo-ah Welch
Institutional Fixed Income Sales
Batten & Lyle Capital Markets
swelch@battenlyle.com
```

## corporate\_market\_sheet\_2026.xlsx

[Open the file](inputs/corporate_market_sheet_2026.xlsx) · Excel workbook, 31 KB

**Sheet: Notes**

- Coenties Mutual Insurance Company - Treasury &amp; Investments
- Corporate market sheet 2026 - how the numbers are done
- WEEKLY TRADES
- Trades come from the TRACE pull on the watch list, Monday to Friday. SIDE: S = dealer sold to customer, B = dealer bought from customer, D = dealer to dealer. YLD is yield to worst as reported; fixed-to-float (FTF) bank bonds are run to the call date.
- MSG: NEW = trade report. CXL = cancels the report in REF\_SEQ; both come out. COR = replaces the report in REF\_SEQ; the correction stays in, the original comes out.
- Block prints only: \$1,000,000 par and up. 5MM+ is the reporting cap; count it as \$5,000,000.
- Spread = YLD less the Treasury par curve, same day close, straight-line between curve points to the workout date on the Watch list tab. Years = (workout date less trade date) / 365.25. In bp.
- Weekly level for a bond = par-weighted average spread of its block prints, all sides. Same weighting for yield.
- Fewer than 3 block prints = "thin": show the level on the weekly tab but keep it out of the averages and leave the Spread history cell blank. None = "n/t".
- AVERAGES AND CHANGES
- Sector and maturity averages are simple averages of the bonds that have a level. Change on the week uses only bonds with a level in both weeks, so it will not always equal the difference between two averages.
- Treasury part of a yield change = change in yield less change in spread.
- TONE
- Block volume = all sides. Customer buying = S par / (S + B par). Bid/ask = par-weighted B spread less par-weighted S spread for each bond with a level, then a simple average across bonds.
- OFFERS
- Monday offering sheets. Yield to worst at the offer, next-day settlement; spread to the 8:30 curve that morning at the workout date, same as above, years from that Monday. Dealers quote spread to the nearest on-the-run, so restate it.
- Compare with the weekly level from the week just ended. 5 bp or more wider = cheap; 5 bp or more tighter = rich; in between = fair. Bonds off the watch list or n/t: show the spread, "no level". Thin: compare as usual and mark it thin.
- HOUSE rating = lower of S&amp;P and Moody's.
- New issues go on the watch list the week they price. 7/14: added LAKU 4.96% 7/17/2032 (YY).
- Holiday weeks are dated to the last trading day (6/18, 7/2).

**Sheet: Watch list**

| CUSIP | Issuer | Ticker | Cpn | Maturity | Type | Call / par call | Workout date | Sector | Bucket | S&amp;P | Moody's | House | Out (\$mm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 11745KFA5 | Harbor Republic Bancorp | HRBC | 5.12 | 2028-10-22 | FTF | 2027-10-22 | 2027-10-22 | Banks | 1-3 yr | BBB+ | A3 | BBB+ | 1750 |
| 11745KDD1 | Harbor Republic Bancorp | HRBC | 2.45 | 2032-04-22 | FTF | 2031-04-22 | 2031-04-22 | Banks | 3-5 yr | BBB+ | A3 | BBB+ | 2500 |
| 495053GY0 | Lakeshore Union Bancorp | LAKU | 4.78 | 2030-01-24 | FTF | 2029-01-24 | 2029-01-24 | Banks | 1-3 yr | A- | A3 | A- | 1250 |
| 495053HQ6 | Lakeshore Union Bancorp | LAKU | 4.96 | 2032-07-17 | FTF | 2031-07-17 | 2031-07-17 | Banks | 3-5 yr | A- | A3 | A- | 1500 |
| 83154MHG9 | Pennant Hill Financial Corp | PNHL | 4.4 | 2029-06-15 | Bullet |   | 2029-06-15 | Banks | 1-3 yr | A- | A2 | A- | 1000 |
| 81372MDN8 | Corliss Bank NA | CRLS | 4.65 | 2028-03-12 | Bullet |   | 2028-03-12 | Banks | 1-3 yr | A | A2 | A | 900 |
| 98859YBE0 | Great Basin Bancshares | GBBK | 5.66 | 2033-02-02 | FTF | 2032-02-02 | 2032-02-02 | Banks | 5-7 yr | BBB+ | Baa1 | BBB+ | 800 |
| 358498HQ9 | Stonebridge Republic Corp | STBR | 5.31 | 2036-01-28 | FTF | 2035-01-28 | 2035-01-28 | Banks | 7-10 yr | A- | A1 | A- | 2250 |
| 72588THD0 | Corrigan Power &amp; Light Co | CORPL | 4.3 | 2029-11-01 | Fixed | 2029-10-01 | 2029-11-01 | Utilities | 3-5 yr | A | A1 | A | 600 |
| 72588TGM1 | Corrigan Power &amp; Light Co | CORPL | 4.95 | 2035-03-15 | Fixed | 2034-12-15 | 2035-03-15 | Utilities | 7-10 yr | A | A1 | A | 700 |
| 62009VCL4 | Mohegan Valley Electric Co | MOVE | 3.1 | 2028-05-15 | Fixed | 2028-03-15 | 2028-05-15 | Utilities | 1-3 yr | A- | A2 | A- | 450 |
| 218605EX7 | Blue Mesa Gas Transmission LLC | BMGT | 4.55 | 2031-03-01 | Fixed | 2031-02-01 | 2031-03-01 | Utilities | 3-5 yr | BBB+ | Baa1 | BBB+ | 850 |
| 926015DJ4 | Tri-Rivers Energy Delivery Co | TRED | 2.05 | 2031-09-15 | Fixed | 2031-06-15 | 2031-09-15 | Utilities | 5-7 yr | A | A2 | A | 500 |
| 74396NFJ0 | Ashlar Water Holdings Inc | ASHW | 4.7 | 2033-04-01 | Fixed | 2033-01-01 | 2033-04-01 | Utilities | 5-7 yr | A- | A3 | A- | 300 |
| 80310YAM4 | Tarrant Packaging Corp | TARP | 4.85 | 2030-04-15 | Fixed | 2030-03-15 | 2030-04-15 | Industrials | 3-5 yr | BBB | Baa2 | BBB | 750 |
| 868040BW5 | Dunmore Foods Inc | DUNF | 3.4 | 2028-09-01 | Fixed | 2028-07-01 | 2028-09-01 | Industrials | 1-3 yr | BBB+ | Baa1 | BBB+ | 1000 |
| 050397CC0 | Ellery Medical Devices Inc | ELMD | 4.45 | 2029-02-15 | Fixed | 2029-01-15 | 2029-02-15 | Industrials | 1-3 yr | A | A2 | A | 1100 |
| 71400RAM9 | Wabash &amp; Ohio Rail Corp | WBOR | 3.95 | 2032-06-01 | Fixed | 2032-03-01 | 2032-06-01 | Industrials | 5-7 yr | BBB+ | A3 | BBB+ | 900 |
| 416794HB4 | Halvorsen Aerostructures Corp | HALV | 5.05 | 2034-08-15 | Fixed | 2034-05-15 | 2034-08-15 | Industrials | 7-10 yr | BBB+ | Baa1 | BBB+ | 1200 |
| 158870DV4 | Quillen Pharmaceuticals Inc | QLLN | 1.8 | 2030-11-15 | Fixed | 2030-08-15 | 2030-11-15 | Industrials | 3-5 yr | A | A1 | A | 1500 |
| 516060CH1 | Bexley Home Retail Inc | BXHR | 4.6 | 2027-12-01 | Fixed | 2027-11-01 | 2027-12-01 | Industrials | 1-3 yr | BBB | Baa2 | BBB | 650 |
| 97642THF6 | Penobscot Life Global Funding | PENLGF | 4.35 | 2029-09-12 | Bullet |   | 2029-09-12 | Insurance | 3-5 yr | A+ | A1 | A+ | 750 |
| 97642TBH8 | Penobscot Life Global Funding | PENLGF | 1.65 | 2028-01-08 | Bullet |   | 2028-01-08 | Insurance | 1-3 yr | A+ | A1 | A+ | 600 |
| 42493XEJ8 | Sandhill Re Finance Corp | SNDRE | 3.7 | 2032-02-15 | Fixed | 2031-11-15 | 2032-02-15 | Insurance | 5-7 yr | BBB+ | Baa1 | BBB+ | 500 |
| 94739PHA6 | Marlowe Assurance Group Inc | MARL | 5.15 | 2035-06-01 | Fixed | 2035-03-01 | 2035-06-01 | Insurance | 7-10 yr | A- | A3 | A- | 600 |
| 105496BW2 | Parkway Crossing Apartments LP | PRKX | 3.25 | 2030-01-15 | Fixed | 2029-10-15 | 2030-01-15 | REITs | 3-5 yr | A- | A3 | A- | 400 |
| 37250MHS2 | Cobalt Storage Partners LP | COBS | 2.6 | 2031-06-15 | Fixed | 2031-03-15 | 2031-06-15 | REITs | 3-5 yr | BBB+ | Baa1 | BBB+ | 500 |
| 875943ER9 | Keel Logistics Realty LP | KEEL | 4.75 | 2033-09-15 | Fixed | 2033-06-15 | 2033-09-15 | REITs | 7-10 yr | A | A2 | A | 650 |
| 11644QFX4 | Union Wharf Properties LP | UWHF | 4.9 | 2028-11-01 | Fixed | 2028-10-01 | 2028-11-01 | REITs | 1-3 yr | BBB | Baa2 | BBB | 350 |

**Sheet: Wk 7-10**

| Week of July 6 - July 10, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Block prints \$1MM and up. Spread in bp to the interpolated Treasury curve. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CUSIP | Ticker | Cpn | Maturity | Sector | Bucket | House | Block prints | Block vol (\$mm) | Status | Yield (%) | Spread (bp) | Prior spread | Chg (bp) | Prior yield | Chg yield (bp) |
| 11745KFA5 | HRBC | 5.12 | 2028-10-22 | Banks | 1-3 yr | BBB+ | 22 | 39.75 | ok | 4.143 | 51.2 | 50.4 | 0.8 | 4.137 | 0.6 |
| 11745KDD1 | HRBC | 2.45 | 2032-04-22 | Banks | 3-5 yr | BBB+ | 25 | 54.5 | ok | 4.688 | 89.3 | 87.4 | 1.9 | 4.671 | 1.7 |
| 495053GY0 | LAKU | 4.78 | 2030-01-24 | Banks | 1-3 yr | A- | 10 | 26.5 | ok | 4.337 | 68 | 65.2 | 2.8 | 4.313 | 2.4 |
| 83154MHG9 | PNHL | 4.4 | 2029-06-15 | Banks | 1-3 yr | A- | 17 | 39 | ok | 4.316 | 65.1 | 61.9 | 3.2 | 4.288 | 2.8 |
| 81372MDN8 | CRLS | 4.65 | 2028-03-12 | Banks | 1-3 yr | A | 13 | 27 | ok | 4.102 | 45.9 | 43.1 | 2.8 | 4.073 | 2.9 |
| 98859YBE0 | GBBK | 5.66 | 2033-02-02 | Banks | 5-7 yr | BBB+ | 8 | 23.5 | ok | 5.001 | 113.2 | 107 | 6.2 | 4.938 | 6.3 |
| 358498HQ9 | STBR | 5.31 | 2036-01-28 | Banks | 7-10 yr | A- | 20 | 53.5 | ok | 5.145 | 102.2 | 96.9 | 5.3 | 5.1 | 4.5 |
| 72588THD0 | CORPL | 4.3 | 2029-11-01 | Utilities | 3-5 yr | A | 12 | 32 | ok | 4.156 | 46.7 | 47.4 | -0.7 | 4.168 | -1.2 |
| 72588TGM1 | CORPL | 4.95 | 2035-03-15 | Utilities | 7-10 yr | A | 13 | 28.5 | ok | 4.919 | 78.5 | 77 | 1.5 | 4.911 | 0.8 |
| 62009VCL4 | MOVE | 3.1 | 2028-05-15 | Utilities | 1-3 yr | A- | 8 | 19.5 | ok | 4.073 | 42.3 | 42.3 | 0 | 4.07 | 0.3 |
| 218605EX7 | BMGT | 4.55 | 2031-03-01 | Utilities | 3-5 yr | BBB+ | 13 | 28.25 | ok | 4.544 | 75.4 | 74.4 | 1 | 4.531 | 1.3 |
| 926015DJ4 | TRED | 2.05 | 2031-09-15 | Utilities | 5-7 yr | A | 13 | 39 | ok | 4.447 | 62.2 | 63.7 | -1.5 | 4.467 | -2 |
| 74396NFJ0 | ASHW | 4.7 | 2033-04-01 | Utilities | 5-7 yr | A- | 4 | 7.75 | ok | 4.785 | 80.6 | 81.5 | -0.9 | 4.796 | -1.1 |
| 80310YAM4 | TARP | 4.85 | 2030-04-15 | Industrials | 3-5 yr | BBB | 12 | 35 | ok | 4.77 | 104.9 | 102.9 | 2 | 4.754 | 1.6 |
| 868040BW5 | DUNF | 3.4 | 2028-09-01 | Industrials | 1-3 yr | BBB+ | 11 | 26 | ok | 4.228 | 57.9 | 56.1 | 1.8 | 4.214 | 1.4 |
| 050397CC0 | ELMD | 4.45 | 2029-02-15 | Industrials | 1-3 yr | A | 10 | 29 | ok | 4.125 | 45.9 | 44.6 | 1.3 | 4.109 | 1.6 |
| 71400RAM9 | WBOR | 3.95 | 2032-06-01 | Industrials | 5-7 yr | BBB+ | 13 | 34.5 | ok | 4.622 | 73.2 | 70.7 | 2.5 | 4.607 | 1.5 |
| 416794HB4 | HALV | 5.05 | 2034-08-15 | Industrials | 7-10 yr | BBB+ | 12 | 32.25 | ok | 5.062 | 97.5 | 94.7 | 2.8 | 5.042 | 2 |
| 158870DV4 | QLLN | 1.8 | 2030-11-15 | Industrials | 3-5 yr | A | 20 | 46.25 | ok | 4.254 | 49.2 | 47.8 | 1.4 | 4.244 | 1 |
| 516060CH1 | BXHR | 4.6 | 2027-12-01 | Industrials | 1-3 yr | BBB | 11 | 24.5 | ok | 4.305 | 67.1 | 64.4 | 2.7 | 4.279 | 2.6 |
| 97642THF6 | PENLGF | 4.35 | 2029-09-12 | Insurance | 3-5 yr | A+ | 19 | 56.25 | ok | 4.339 | 65.8 | 64.5 | 1.3 | 4.329 | 1 |
| 97642TBH8 | PENLGF | 1.65 | 2028-01-08 | Insurance | 1-3 yr | A+ | 12 | 26.25 | ok | 4.178 | 53.2 | 51 | 2.2 | 4.148 | 3 |
| 42493XEJ8 | SNDRE | 3.7 | 2032-02-15 | Insurance | 5-7 yr | BBB+ | 7 | 19.5 | ok | 4.86 | 99.6 | 96.9 | 2.7 | 4.84 | 2 |
| 94739PHA6 | MARL | 5.15 | 2035-06-01 | Insurance | 7-10 yr | A- | 14 | 37.5 | ok | 5.102 | 95.1 | 92 | 3.1 | 5.078 | 2.4 |
| 105496BW2 | PRKX | 3.25 | 2030-01-15 | REITs | 3-5 yr | A- | 6 | 19 | ok | 4.395 | 68.5 | 64.8 | 3.7 | 4.356 | 3.9 |
| 37250MHS2 | COBS | 2.6 | 2031-06-15 | REITs | 3-5 yr | BBB+ | 12 | 36 | ok | 4.701 | 89.1 | 86.6 | 2.5 | 4.673 | 2.8 |
| 875943ER9 | KEEL | 4.75 | 2033-09-15 | REITs | 7-10 yr | A | 17 | 39 | ok | 4.831 | 81.3 | 77.5 | 3.8 | 4.797 | 3.4 |
| 11644QFX4 | UWHF | 4.9 | 2028-11-01 | REITs | 1-3 yr | BBB | 2 | 3.5 | thin | 4.603 | 95.8 | 93.2 |   | 4.589 |   |
| Averages |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Group | Bonds with a level | Avg spread (bp) | Chg on week (bp) | Avg yield (%) | Chg in yield (bp) | of which Treasuries | 13-wk low | 13-wk high |   |   |   |   |   |   |   |
| Banks | 7 | 76.4143 | 3.2857 | 4.5331 | 3.0286 | -0.2571 | 66.8286 | 93.9429 |   |   |   |   |   |   |   |
| Utilities | 6 | 64.2833 | -0.1 | 4.4873 | -0.3167 | -0.2167 | 58.28 | 71.1667 |   |   |   |   |   |   |   |
| Industrials | 7 | 70.8143 | 2.0714 | 4.4809 | 1.6714 | -0.4 | 63.4857 | 85.2429 |   |   |   |   |   |   |   |
| Insurance | 4 | 78.425 | 2.325 | 4.6197 | 2.1 | -0.225 | 70.375 | 95.375 |   |   |   |   |   |   |   |
| REITs | 3 | 79.6333 | 3.3333 | 4.6423 | 3.3667 | 0.0333 | 69.2667 | 102.65 |   |   |   |   |   |   |   |
| All bonds | 27 | 72.9222 | 2.0815 | 4.5344 | 1.8333 | -0.2481 | 65.7269 | 88.7741 |   |   |   |   |   |   |   |
| 1-3 yr | 9 | 55.1778 | 1.9556 | 4.2008 | 1.9556 | 0 | 49.1333 | 73.47 |   |   |   |   |   |   |   |
| 3-5 yr | 8 | 73.6125 | 1.6375 | 4.4809 | 1.5125 | -0.125 | 66.075 | 88.1125 |   |   |   |   |   |   |   |
| 5-7 yr | 5 | 85.76 | 1.8 | 4.743 | 1.34 | -0.46 | 78.58 | 103.375 |   |   |   |   |   |   |   |
| 7-10 yr | 5 | 90.92 | 3.3 | 5.0118 | 2.62 | -0.68 | 82.26 | 108.76 |   |   |   |   |   |   |   |
| Tone |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | This week | Prior week |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Block volume (\$mm) | 883 | 421 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Block prints | 356 | 181 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Customer buying | 0.574 | 0.54 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Bid/ask (bp) | 3 | 3.1 |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Offers 7-13**

| Offering sheets, Monday July 13, 2026, against week of July 6 - 10 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dealer | Size (\$000) | CUSIP | Ticker | Cpn | Maturity | Workout | House | Price | Yield (%) | Treasury (%) | Spread (bp) | Weekly level | Diff (bp) | View |
| Fenwick Drumm | 2000 | 81372MDN8 | CRLS | 4.65 | 2028-03-12 | 2028-03-12 | A | 100.833 | 4.123 | 3.653 | 47 | 45.9 | 1.1 | fair |
| Fenwick Drumm | 1500 | 11745KFA5 | HRBC | 5.12 | 2028-10-22 | 2027-10-22 | BBB+ | 101.094 | 4.222 | 3.646 | 57.6 | 51.2 | 6.4 | cheap |
| Fenwick Drumm | 2000 | 105496BW2 | PRKX | 3.25 | 2030-01-15 | 2030-01-15 | A- | 96.209 | 4.43 | 3.726 | 70.4 | 68.5 | 1.9 | fair |
| Fenwick Drumm | 1500 | 71400RAM9 | WBOR | 3.95 | 2032-06-01 | 2032-06-01 | BBB+ | 96.551 | 4.626 | 3.914 | 71.2 | 73.2 | -2 | fair |
| Fenwick Drumm | 1000 | 416794HB4 | HALV | 5.05 | 2034-08-15 | 2034-08-15 | BBB+ | 99.327 | 5.152 | 4.107 | 104.5 | 97.5 | 7 | cheap |
| Batten &amp; Lyle | 2000 | 050397CC0 | ELMD | 4.45 | 2029-02-15 | 2029-02-15 | A | 100.564 | 4.21 | 3.678 | 53.2 | 45.9 | 7.3 | cheap |
| Batten &amp; Lyle | 2500 | 158870DV4 | QLLN | 1.8 | 2030-11-15 | 2030-11-15 | A | 90.315 | 4.27 | 3.784 | 48.6 | 49.2 | -0.6 | fair |
| Batten &amp; Lyle | 1000 | 98859YBE0 | GBBK | 5.66 | 2033-02-02 | 2032-02-02 | BBB+ | 103.015 | 5.03 | 3.883 | 114.7 | 113.2 | 1.5 | fair |
| Batten &amp; Lyle | 1000 | 926015DJ4 | TRED | 2.05 | 2031-09-15 | 2031-09-15 | A | 89.237 | 4.4 | 3.847 | 55.3 | 62.2 | -6.9 | rich |
| Halyard Street | 1500 | 62009VCL4 | MOVE | 3.1 | 2028-05-15 | 2028-05-15 | A- | 98.263 | 4.09 | 3.657 | 43.3 | 42.3 | 1 | fair |
| Halyard Street | 1000 | 42493XEJ8 | SNDRE | 3.7 | 2032-02-15 | 2032-02-15 | BBB+ | 94.16 | 4.907 | 3.886 | 102.1 | 99.6 | 2.5 | fair |
| Halyard Street | 2000 | 875943ER9 | KEEL | 4.75 | 2033-09-15 | 2033-09-15 | A | 99.499 | 4.832 | 4.034 | 79.8 | 81.3 | -1.5 | fair |
| Halyard Street | 2000 | 495053GY0 | LAKU | 4.78 | 2030-01-24 | 2029-01-24 | A- | 100.84 | 4.425 | 3.676 | 74.9 | 68 | 6.9 | cheap |
| Halyard Street | 3000 | 358498HQ9 | STBR | 5.31 | 2036-01-28 | 2035-01-28 | A- | 100.85 | 5.185 | 4.144 | 104.1 | 102.2 | 1.9 | fair |

**Sheet: Spread history**

| CUSIP | Ticker | Cpn | Maturity | Sector | Bucket | 2026-04-17 | 2026-04-24 | 2026-05-01 | 2026-05-08 | 2026-05-15 | 2026-05-22 | 2026-05-29 | 2026-06-05 | 2026-06-12 | 2026-06-18 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 11745KFA5 | HRBC | 5.12 | 2028-10-22 | Banks | 1-3 yr | 65.7 | 62.6 | 59.3 | 55.9 | 53.9 | 49.9 | 49 | 46.1 | 45.9 | 45.2 |
| 11745KDD1 | HRBC | 2.45 | 2032-04-22 | Banks | 3-5 yr | 108.4 | 103.6 | 100.4 | 90.7 | 91.1 | 87.9 | 82.3 | 79.3 | 78.4 | 79.2 |
| 495053GY0 | LAKU | 4.78 | 2030-01-24 | Banks | 1-3 yr | 85 | 80.6 | 75.4 | 71.5 | 71.1 | 65.6 | 62.1 | 60.2 | 59.1 | 60.2 |
| 495053HQ6 | LAKU | 4.96 | 2032-07-17 | Banks | 3-5 yr |   |   |   |   |   |   |   |   |   |   |
| 83154MHG9 | PNHL | 4.4 | 2029-06-15 | Banks | 1-3 yr | 82.6 | 76.7 | 72.9 | 65.3 | 65 | 61.3 | 59.5 | 55.9 | 55.2 | 55.2 |
| 81372MDN8 | CRLS | 4.65 | 2028-03-12 | Banks | 1-3 yr | 58.6 | 54.6 | 50.4 | 47.4 | 45.4 | 45.2 | 39.5 | 39.1 | 36.7 | 37.6 |
| 98859YBE0 | GBBK | 5.66 | 2033-02-02 | Banks | 5-7 yr | 135.3 | 128.4 | 124 | 116.1 | 111.6 | 108.4 | 105 | 103.2 | 101.7 | 102.4 |
| 358498HQ9 | STBR | 5.31 | 2036-01-28 | Banks | 7-10 yr | 122 | 115.6 | 111.8 | 105.4 | 101.3 | 100.2 | 95.5 | 92.2 | 90.8 | 94.3 |
| 72588THD0 | CORPL | 4.3 | 2029-11-01 | Utilities | 3-5 yr | 55.7 | 52.6 | 51.4 | 47.7 | 47.5 | 46.5 | 44.8 | 44.5 | 42.4 | 43.7 |
| 72588TGM1 | CORPL | 4.95 | 2035-03-15 | Utilities | 7-10 yr | 89.1 | 84.3 | 82.2 | 79.7 | 80 | 77.8 | 74 | 73.7 | 73.9 | 72.9 |
| 62009VCL4 | MOVE | 3.1 | 2028-05-15 | Utilities | 1-3 yr | 49.8 | 45.9 | 42.7 | 43.1 | 42.7 | 41.4 | 39.1 | 40.8 | 37.5 | 39.3 |
| 218605EX7 | BMGT | 4.55 | 2031-03-01 | Utilities | 3-5 yr | 85.5 | 83 | 82.6 | 77.7 | 77.7 | 74.5 | 73.6 | 72.7 | 71.7 | 71.6 |
| 926015DJ4 | TRED | 2.05 | 2031-09-15 | Utilities | 5-7 yr | 70.4 | 70.7 | 67 | 63.5 | 62.3 | 61.3 | 60.1 | 59.7 | 58.5 | 61 |
| 74396NFJ0 | ASHW | 4.7 | 2033-04-01 | Utilities | 5-7 yr |   | 90.5 | 86.5 | 83.3 | 83.1 | 82 | 77.4 |   | 78.2 | 79 |
| 80310YAM4 | TARP | 4.85 | 2030-04-15 | Industrials | 3-5 yr | 121 | 115.4 | 111.6 | 107.8 | 103.7 | 100.8 | 97.5 | 95.4 | 94.3 | 94.8 |
| 868040BW5 | DUNF | 3.4 | 2028-09-01 | Industrials | 1-3 yr | 69.9 | 66.7 | 66.2 | 61.7 | 58.4 | 55.8 | 54.7 | 52.8 | 53.3 | 52.1 |
| 050397CC0 | ELMD | 4.45 | 2029-02-15 | Industrials | 1-3 yr | 57.8 | 53 | 53.6 | 48.8 | 46.6 | 45.4 | 42.1 | 40.7 | 38.9 | 40.9 |
| 71400RAM9 | WBOR | 3.95 | 2032-06-01 | Industrials | 5-7 yr | 88.9 | 86.2 | 79.5 | 78.3 | 73.3 | 73 | 68.3 | 65.2 | 64.4 | 67.1 |
| 416794HB4 | HALV | 5.05 | 2034-08-15 | Industrials | 7-10 yr | 115.8 | 110.7 | 106.8 | 101.7 | 98.3 | 96.5 | 90.4 | 92.2 | 90.4 | 90.5 |
| 158870DV4 | QLLN | 1.8 | 2030-11-15 | Industrials | 3-5 yr | 62.1 | 60.4 | 56.7 | 53.4 | 50.1 | 49.8 | 46.6 | 43.3 | 43.8 | 44.1 |
| 516060CH1 | BXHR | 4.6 | 2027-12-01 | Industrials | 1-3 yr | 81.2 | 75.6 | 73 | 68.3 | 66.7 | 66.7 | 61.7 | 60.3 | 59.3 | 59.8 |
| 97642THF6 | PENLGF | 4.35 | 2029-09-12 | Insurance | 3-5 yr | 81 | 78.4 | 74.4 | 69.4 | 67.7 | 64.7 | 60.9 | 60.3 | 59.6 | 59.8 |
| 97642TBH8 | PENLGF | 1.65 | 2028-01-08 | Insurance | 1-3 yr | 66.2 | 61.6 | 61.6 | 56.7 | 51.9 | 52.1 | 48.7 | 46.3 | 46.5 | 48 |
| 42493XEJ8 | SNDRE | 3.7 | 2032-02-15 | Insurance | 5-7 yr | 118.9 | 113.5 | 107.6 | 103.1 | 99.7 | 96.7 | 94.7 | 91.6 | 90.1 | 90.4 |
| 94739PHA6 | MARL | 5.15 | 2035-06-01 | Insurance | 7-10 yr | 115.4 | 108.9 | 105.1 | 99.5 | 94.7 | 92.3 | 89.9 | 85.6 | 85.3 | 87.5 |
| 105496BW2 | PRKX | 3.25 | 2030-01-15 | REITs | 3-5 yr | 84.6 | 80.6 |   | 71.6 | 68.4 | 64.2 |   | 58.8 | 59.7 | 59.3 |
| 37250MHS2 | COBS | 2.6 | 2031-06-15 | REITs | 3-5 yr | 106.6 | 102.5 | 96.2 | 91.9 | 87.5 | 85.2 | 80.7 | 78.9 | 78.7 | 80.4 |
| 875943ER9 | KEEL | 4.75 | 2033-09-15 | REITs | 7-10 yr | 101.5 | 94.4 | 89.6 | 85.8 | 81.4 | 76.1 | 75 | 70.1 | 70.9 | 72.7 |
| 11644QFX4 | UWHF | 4.9 | 2028-11-01 | REITs | 1-3 yr | 117.9 | 113.5 |   | 101.1 | 99.1 | 93.6 | 89.8 |   | 85.2 | 88.2 |

… (more columns in the original file)

**Sheet: Sector history**

| Avg spread (bp) | 2026-04-17 | 2026-04-24 | 2026-05-01 | 2026-05-08 | 2026-05-15 | 2026-05-22 | 2026-05-29 | 2026-06-05 | 2026-06-12 | 2026-06-18 | 2026-06-26 | 2026-07-02 | 2026-07-10 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Banks | 93.9429 | 88.8714 | 84.8857 | 78.9 | 77.0571 | 74.0714 | 70.4143 | 68 | 66.8286 | 67.7286 | 71.3857 | 73.1286 | 76.4143 |
| Utilities | 70.1 | 71.1667 | 68.7333 | 65.8333 | 65.55 | 63.9167 | 61.5 | 58.28 | 60.3667 | 61.25 | 62.3333 | 64.3833 | 64.2833 |
| Industrials | 85.2429 | 81.1429 | 78.2 | 74.2857 | 71.0143 | 69.7143 | 65.9 | 64.2714 | 63.4857 | 64.1857 | 67.1143 | 68.7429 | 70.8143 |
| Insurance | 95.375 | 90.6 | 87.175 | 82.175 | 78.5 | 76.45 | 73.55 | 70.95 | 70.375 | 71.425 | 74.275 | 76.1 | 78.425 |
| REITs | 102.65 | 97.75 | 92.9 | 87.6 | 84.1 | 79.775 | 81.8333 | 69.2667 | 73.625 | 75.15 | 77.35 | 80.525 | 79.6333 |
| All bonds | 88.7741 | 84.6607 | 80.3269 | 76.6571 | 74.2929 | 71.9607 | 68.9963 | 65.7269 | 66.0857 | 67.0429 | 69.6429 | 71.6393 | 72.9222 |
| 1-3 yr | 73.47 | 69.08 | 61.6778 | 61.98 | 60.08 | 57.7 | 54.62 | 49.1333 | 51.76 | 52.65 | 55.51 | 57.22 | 55.1778 |
| 3-5 yr | 88.1125 | 84.5625 | 81.9 | 76.275 | 74.2125 | 71.7 | 69.4857 | 66.65 | 66.075 | 66.6125 | 69.6625 | 71.975 | 73.6125 |
| 5-7 yr | 103.375 | 97.86 | 92.92 | 88.86 | 86 | 84.28 | 81.1 | 79.925 | 78.58 | 79.98 | 81.76 | 83.96 | 85.76 |
| 7-10 yr | 108.76 | 102.78 | 99.1 | 94.42 | 91.14 | 88.58 | 84.96 | 82.76 | 82.26 | 83.58 | 85.76 | 87.62 | 90.92 |

**Sheet: Tone history**

| Week ending | Block volume (\$mm) | Block prints | Customer buying | Bid/ask (bp) | 2Y close | 5Y close | 10Y close |
|---|---|---|---|---|---|---|---|
| 2026-04-17 | 612 | 262 | 0.47 | 4.6 | 3.71 | 3.84 | 4.25 |
| 2026-04-24 | 655 | 281 | 0.49 | 4.3 | 3.74 | 3.88 | 4.29 |
| 2026-05-01 | 701 | 297 | 0.52 | 4 | 3.77 | 3.92 | 4.33 |
| 2026-05-08 | 688 | 290 | 0.54 | 3.6 | 3.73 | 3.89 | 4.31 |
| 2026-05-15 | 742 | 315 | 0.55 | 3.3 | 3.7 | 3.86 | 4.29 |
| 2026-05-22 | 596 | 255 | 0.56 | 3.2 | 3.66 | 3.81 | 4.24 |
| 2026-05-29 | 548 | 236 | 0.55 | 3 | 3.62 | 3.76 | 4.18 |
| 2026-06-05 | 733 | 309 | 0.57 | 2.8 | 3.64 | 3.79 | 4.21 |
| 2026-06-12 | 769 | 322 | 0.58 | 2.7 | 3.6 | 3.74 | 4.17 |
| 2026-06-18 | 574 | 247 | 0.55 | 2.9 | 3.63 | 3.77 | 4.2 |
| 2026-06-26 | 640 | 272 | 0.53 | 3 | 3.65 | 3.8 | 4.22 |
| 2026-07-02 | 421 | 181 | 0.54 | 3.1 | 3.67 | 3.83 | 4.26 |
| 2026-07-10 | 883 | 356 | 0.574 | 3 | 3.66 | 3.82 | 4.25 |

## fenwick\_drumm\_IG\_offerings\_072026.xlsx

[Open the file](inputs/fenwick_drumm_IG_offerings_072026.xlsx) · Excel workbook, 7 KB

**Sheet: IG Offerings**

| FENWICK DRUMM SECURITIES LLC |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| IG corporate offerings - Monday 7/20/2026 - 8:45 am - Peter Willis, institutional sales |   |   |   |   |   |   |   |   |   |   |   |
| All offers subject to prior sale and change. Settle T+1 (7/21). YTW to call date on FTF. Spread vs nearest on-the-run: 2Y 3.78  3Y 3.80  5Y 3.91  7Y 4.07  10Y 4.29 |   |   |   |   |   |   |   |   |   |   |   |
| Color: \$38bn priced last week, close to two thirds of it banks coming out of earnings. Lakeshore did \$1.5bn 6NC5 Tuesday at +96 and it held in. Real money sold short bank paper to make room. TARP went on negative watch Wednesday morning on the glass-container deal; accounts were better sellers into … |   |   |   |   |   |   |   |   |   |   |   |
| Size (M) | CUSIP | Issuer | Cpn | Maturity | Call | S&amp;P | Mdy | Price | YTW | Sprd | Bench |
| 3000 | 495053HQ6 | Lakeshore Union Bancorp | 4.96 | 2032-07-17 | 2031-07-17 | A- | A3 | 100.201 | 4.914 | 100 | T 5Y |
| 2000 | 11745KDD1 | Harbor Republic Bancorp | 2.45 | 2032-04-22 | 2031-04-22 | BBB+ | A3 | 89.988 | 4.832 | 92 | T 5Y |
| 1500 | 83154MHG9 | Pennant Hill Financial Corp | 4.4 | 2029-06-15 | NCL | A- | A2 | 99.654 | 4.527 | 73 | T 3Y |
| 2500 | 97642THF6 | Penobscot Life Global Funding | 4.35 | 2029-09-12 | NCL | A+ | A1 | 99.408 | 4.553 | 75 | T 3Y |
| 2000 | 868040BW5 | Dunmore Foods Inc | 3.4 | 2028-09-01 | 2028-07-01 | BBB+ | Baa1 | 98.07 | 4.365 | 59 | T 2Y |
| 2000 | 80310YAM4 | Tarrant Packaging Corp | 4.85 | 2030-04-15 | 2030-03-15 | BBB | Baa2 | 98.858 | 5.188 | 139 | T 3Y |
| 1000 | 11644QFX4 | Union Wharf Properties LP | 4.9 | 2028-11-01 | 2028-10-01 | BBB | Baa2 | 100.188 | 4.807 | 103 | T 2Y |
| 3000 | 416794HB4 | Halvorsen Aerostructures Corp | 5.05 | 2034-08-15 | 2034-05-15 | BBB+ | Baa1 | 99.855 | 5.072 | 100 | T 7Y |
| 1000 | 72588TGM1 | Corrigan Power &amp; Light Co | 4.95 | 2035-03-15 | 2034-12-15 | A | A1 | 99.196 | 5.065 | 78 | T 10Y |
| 2000 | 94739PHA6 | Marlowe Assurance Group Inc | 5.15 | 2035-06-01 | 2035-03-01 | A- | A3 | 99.818 | 5.175 | 88 | T 10Y |

## halyard\_street\_offering\_sheet\_20260720.pdf

[Open the file](inputs/halyard_street_offering_sheet_20260720.pdf) · PDF, 4 KB

```
HALYARD STREET PARTNERS LLC
Corporate offering sheet | Monday, July 20, 2026 | prices as of 8:30 am | regular way settlement July 21, 2026
Christine Edwards | cedwards@halyardstreet.com
Qty (M)
CUSIP
Issue
Coupon
Maturity
Callable
S&P / Moody's
Offer px
2,000
495053GY0
Lakeshore Union Bancorp
4.780
01/24/2030
01/24/2029 *
A- / A3
100.535
1,000
62009VCL4
Mohegan Valley Electric Co
3.100
05/15/2028
03/15/2028
A- / A2
98.167
1,500
97642TBH8
Penobscot Life Global Funding
1.650
01/08/2028
-
A+ / A1
96.235
1,000
105496BW2
Parkway Crossing Apartments LP
3.250
01/15/2030
10/15/2029
A- / A3
95.642
2,000
158870DV4
Quillen Pharmaceuticals Inc
1.800
11/15/2030
08/15/2030
A / A1
89.599
1,000
74396NFJ0
Ashlar Water Holdings Inc
4.700
04/01/2033
01/01/2033
A- / A3
98.774
2,500
71400RAM9
Wabash & Ohio Rail Corp
3.950
06/01/2032
03/01/2032
BBB+ / A3
95.945
1,000
42493XEJ8
Sandhill Re Finance Corp
3.700
02/15/2032
11/15/2031
BBB+ / Baa1
93.564
1,500
37250MHS2
Cobalt Storage Partners LP
2.600
06/15/2031
03/15/2031
BBB+ / Baa1
90.303
2,000
87941HBE0
Teller Valley Pipeline LP
5.200
03/15/2032
12/15/2031
BBB / Baa2
100.268
2,000
358498HQ9
Stonebridge Republic Corp
5.310
01/28/2036
01/28/2035 *
A- / A1
100.313
* Fixed-to-floating; coupon fixed to the call date, par call on that date. Other call dates are the first par call; make-whole before that. Prices
are clean, accrued extra. Quantities in thousands. Offerings subject to prior sale and price change.
Desk notes. Two-way markets were wider all week and balance sheets were full of new bank paper by Thursday. Low-dollar-price bonds
are sitting on shelves and can be bought below where they were printing. We have room to work on the Quillen and the Parkway Crossing.
```

## market\_note\_2026-07-14.docx

[Open the file](inputs/market_note_2026-07-14.docx) · Word document, 109 KB

#### Corporate bond market: week of July 6 - 10, 2026

To: Investment Committee (Brenda Fowler, chair)  
From: Keith Webb, Treasury & Investments  
cc: Helen Munoz, Yuki Yoshida  
Date: July 14, 2026

**Spreads leaked another 2 bp wider, to 73 bp over Treasuries on average.** That is the fifth week in a row of slightly wider levels since the early June low of 66, but still well inside the 89 we saw in mid-April. Treasuries were flat on the week, so the average yield on the list barely moved, at 4.53%. It was a calm, post-holiday market with customers on the buying side.

##### Where bonds traded

|               | **Spread (bp)** | **Change (bp)** | **Yield (%)** | **13-week range (bp)** |
|---------------|-----------------|-----------------|---------------|------------------------|
| Banks         | 76              | +3              | 4.53          | 67 - 94                |
| Utilities     | 64              | 0               | 4.49          | 58 - 71                |
| Industrials   | 71              | +2              | 4.48          | 63 - 85                |
| Insurance     | 78              | +2              | 4.62          | 70 - 95                |
| REITs         | 80              | +3              | 4.64          | 69 - 103               |
| **All bonds** | **73**          | **+2**          | **4.53**      | **66 - 89**            |
| 1-3 yr        | 55              | +2              | 4.20          | 49 - 73                |
| 3-5 yr        | 74              | +2              | 4.48          | 66 - 88                |
| 5-7 yr        | 86              | +2              | 4.74          | 79 - 103               |
| 7-10 yr       | 91              | +3              | 5.01          | 82 - 109               |

Banks and REITs gave up the most, about 3 bp each. Nothing company-specific behind it; banks report this week and buyers are waiting for the new issues that usually follow. Utilities did not move.

(picture)

##### Tone

Block volume was \$883 million, against \$421 million in the short holiday week. Of what customers did with the dealers, 57% was buying, up from 54%. The gap between what dealers pay and what they charge held at about 3 bp, so it costs little to trade.

##### Monday's offering sheets

Fourteen bonds offered by the three dealers. Four were at least 5 bp cheap to where they traded last week and one was rich; the rest were in line.

| **Bond**                     | **House rating** | **Dealer**     | **Offer spread (bp)** | **Traded (bp)** | **Difference (bp)** |
|------------------------------|------------------|----------------|-----------------------|-----------------|---------------------|
| Ellery Medical 4.45% 2029    | A                | Batten & Lyle  | 53                    | 46              | +7 cheap            |
| Halvorsen Aero 5.05% 2034    | BBB+             | Fenwick Drumm  | 104                   | 97              | +7 cheap            |
| Lakeshore Union 4.78% 2030   | A-               | Halyard Street | 75                    | 68              | +7 cheap            |
| Harbor Republic 5.12% 2028   | BBB+             | Fenwick Drumm  | 58                    | 51              | +6 cheap            |
| Tri-Rivers Energy 2.05% 2031 | A                | Batten & Lyle  | 55                    | 62              | -7 rich             |

We had no cash to place this week. If we had, Ellery Medical would be first: A rated, under three years, and the discount is not explained by any news. I would hold off on Lakeshore until their new issue is out of the way. Halvorsen is too long and too low rated for us.

## trace\_watchlist\_20260713-20260717.csv

[Open the file](inputs/trace_watchlist_20260713-20260717.csv) · CSV table, 130 KB

| SEQ | TRADE\_DT | TIME | CUSIP | TICKER | CPN | MATURITY | PRICE | YLD | QTY | SIDE | ATS | MSG | REF\_SEQ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 130471 | 07/13/2026 | 08:01:15 | 11644QFX4 | UWHF | 4.900 | 11/01/2028 | 100.657 | 4.5830 | 20000 | S |   | NEW |   |
| 130493 | 07/13/2026 | 08:01:26 | 875943ER9 | KEEL | 4.750 | 09/15/2033 | 97.966 | 5.0911 | 100000 | B |   | NEW |   |
| 130512 | 07/13/2026 | 08:01:40 | 83154MHG9 | PNHL | 4.400 | 06/15/2029 | 99.962 | 4.4128 | 15000 | D | Y | NEW |   |
| 130518 | 07/13/2026 | 08:01:54 | 050397CC0 | ELMD | 4.450 | 02/15/2029 | 100.540 | 4.2202 | 10000 | D |   | NEW |   |
| 130538 | 07/13/2026 | 08:02:09 | 868040BW5 | DUNF | 3.400 | 09/01/2028 | 98.238 | 4.2723 | 100000 | D |   | NEW |   |
| 130541 | 07/13/2026 | 08:11:21 | 97642TBH8 | PENLGF | 1.650 | 01/08/2028 | 96.013 | 4.4573 | 10000 | B |   | NEW |   |
| 130568 | 07/13/2026 | 08:14:37 | 926015DJ4 | TRED | 2.050 | 09/15/2031 | 89.072 | 4.4385 | 1250000 | S |   | NEW |   |
| 130588 | 07/13/2026 | 08:20:18 | 97642THF6 | PENLGF | 4.350 | 09/12/2029 | 100.059 | 4.3281 | 20000 | D | Y | NEW |   |
| 130600 | 07/13/2026 | 08:22:34 | 81372MDN8 | CRLS | 4.650 | 03/12/2028 | 100.728 | 4.1884 | 75000 | D |   | NEW |   |
| 130614 | 07/13/2026 | 08:29:46 | 868040BW5 | DUNF | 3.400 | 09/01/2028 | 98.024 | 4.3797 | 50000 | D |   | NEW |   |
| 130642 | 07/13/2026 | 08:32:44 | 158870DV4 | QLLN | 1.800 | 11/15/2030 | 90.164 | 4.3107 | 5MM+ | B |   | NEW |   |
| 130669 | 07/13/2026 | 08:34:06 | 358498HQ9 | STBR | 5.310 | 01/28/2036 | 100.198 | 5.2805 | 100000 | B |   | NEW |   |
| 130685 | 07/13/2026 | 08:46:32 | 050397CC0 | ELMD | 4.450 | 02/15/2029 | 100.852 | 4.0882 | 4000000 | S |   | NEW |   |
| 130712 | 07/13/2026 | 08:54:09 | 158870DV4 | QLLN | 1.800 | 11/15/2030 | 89.855 | 4.3946 | 10000 | B |   | NEW |   |
| 130716 | 07/13/2026 | 09:04:27 | 11644QFX4 | UWHF | 4.900 | 11/01/2028 | 100.441 | 4.6864 | 1500000 | B |   | NEW |   |
| 130738 | 07/13/2026 | 09:05:42 | 97642TBH8 | PENLGF | 1.650 | 01/08/2028 | 96.384 | 4.1895 | 2500000 | D |   | NEW |   |
| 130762 | 07/13/2026 | 09:06:53 | 71400RAM9 | WBOR | 3.950 | 06/01/2032 | 96.329 | 4.6703 | 2000000 | B |   | NEW |   |
| 130785 | 07/13/2026 | 09:08:12 | 358498HQ9 | STBR | 5.310 | 01/28/2036 | 100.289 | 5.2672 | 25000 | D | Y | NEW |   |
| 130793 | 07/13/2026 | 09:17:57 | 218605EX7 | BMGT | 4.550 | 03/01/2031 | 99.190 | 4.7457 | 10000 | B |   | NEW |   |
| 130813 | 07/13/2026 | 09:19:52 | 81372MDN8 | CRLS | 4.650 | 03/12/2028 | 100.598 | 4.2699 | 100000 | B |   | NEW |   |
| 130819 | 07/13/2026 | 09:20:13 | 218605EX7 | BMGT | 4.550 | 03/01/2031 | 98.951 | 4.8041 | 10000 | B |   | NEW |   |
| 130841 | 07/13/2026 | 09:27:54 | 62009VCL4 | MOVE | 3.100 | 05/15/2028 | 98.138 | 4.1618 | 200000 | B |   | NEW |   |
| 130864 | 07/13/2026 | 09:32:51 | 98859YBE0 | GBBK | 5.660 | 02/02/2033 | 103.225 | 4.9870 | 100000 | D | Y | NEW |   |
| 130874 | 07/13/2026 | 09:36:11 | 72588THD0 | CORPL | 4.300 | 11/01/2029 | 100.490 | 4.1347 | 15000 | D |   | NEW |   |
| 130900 | 07/13/2026 | 09:38:28 | 926015DJ4 | TRED | 2.050 | 09/15/2031 | 89.699 | 4.2926 | 20000 | S |   | NEW |   |
| 130927 | 07/13/2026 | 09:39:19 | 97642THF6 | PENLGF | 4.350 | 09/12/2029 | 99.950 | 4.3653 | 2000000 | S |   | NEW |   |
| 130937 | 07/13/2026 | 09:39:38 | 926015DJ4 | TRED | 2.050 | 09/15/2031 | 88.004 | 4.6896 | 500000 | B | Y | NEW |   |
| 130960 | 07/13/2026 | 09:40:08 | 218605EX7 | BMGT | 4.550 | 03/01/2031 | 100.007 | 4.5471 | 2000000 | S |   | NEW |   |
| 130983 | 07/13/2026 | 09:41:07 | 050397CC0 | ELMD | 4.450 | 02/15/2029 | 101.143 | 3.9656 | 5000 | S |   | NEW |   |
| 131007 | 07/13/2026 | 09:41:56 | 11745KDD1 | HRBC | 2.450 | 04/22/2032 | 90.419 | 4.7146 | 10000 | B |   | NEW |   |
| 131032 | 07/13/2026 | 09:43:50 | 11745KDD1 | HRBC | 2.450 | 04/22/2032 | 88.681 | 5.1549 | 5000 | B | Y | NEW |   |
| 131035 | 07/13/2026 | 09:54:03 | 158870DV4 | QLLN | 1.800 | 11/15/2030 | 88.852 | 4.6692 | 10000 | B |   | NEW |   |
| 131043 | 07/13/2026 | 09:55:46 | 868040BW5 | DUNF | 3.400 | 09/01/2028 | 98.323 | 4.2297 | 15000 | D | Y | NEW |   |
| 131052 | 07/13/2026 | 09:57:54 | 42493XEJ8 | SNDRE | 3.700 | 02/15/2032 | 94.334 | 4.8701 | 5MM+ | S |   | NEW |   |
| 131074 | 07/13/2026 | 10:02:23 | 97642THF6 | PENLGF | 4.350 | 09/12/2029 | 100.349 | 4.2292 | 10000 | S |   | NEW |   |
| 131085 | 07/13/2026 | 10:05:48 | 37250MHS2 | COBS | 2.600 | 06/15/2031 | 91.269 | 4.6031 | 25000 | D |   | NEW |   |
| 131110 | 07/13/2026 | 10:11:59 | 158870DV4 | QLLN | 1.800 | 11/15/2030 | 90.214 | 4.2972 | 5000000 | B |   | NEW |   |
| 131135 | 07/13/2026 | 10:12:09 | 72588THD0 | CORPL | 4.300 | 11/01/2029 | 100.530 | 4.1214 | 20000 | D |   | NEW |   |
| 131154 | 07/13/2026 | 10:16:27 | 868040BW5 | DUNF | 3.400 | 09/01/2028 | 98.155 | 4.3139 | 750000 | D |   | NEW |   |
| 131171 | 07/13/2026 | 10:18:18 | 81372MDN8 | CRLS | 4.650 | 03/12/2028 | 100.700 | 4.2060 | 25000 | D | Y | NEW |   |
| 131186 | 07/13/2026 | 10:22:32 | 81372MDN8 | CRLS | 4.650 | 03/12/2028 | 100.736 | 4.1834 | 1000000 | B |   | NEW |   |
| 131206 | 07/13/2026 | 10:24:38 | 97642THF6 | PENLGF | 4.350 | 09/12/2029 | 99.165 | 4.6351 | 50000 | B | Y | NEW |   |
| 131210 | 07/13/2026 | 10:27:43 | 62009VCL4 | MOVE | 3.100 | 05/15/2028 | 98.107 | 4.1798 | 5000 | D |   | NEW |   |
| 131226 | 07/13/2026 | 10:30:51 | 71400RAM9 | WBOR | 3.950 | 06/01/2032 | 96.618 | 4.6124 | 5000 | S |   | NEW |   |
| 131243 | 07/13/2026 | 10:31:33 | 72588TGM1 | CORPL | 4.950 | 03/15/2035 | 100.277 | 4.9092 | 1000000 | S |   | NEW |   |
| 131258 | 07/13/2026 | 10:31:38 | 218605EX7 | BMGT | 4.550 | 03/01/2031 | 99.797 | 4.5980 | 100000 | D |   | NEW |   |
| 131283 | 07/13/2026 | 10:33:29 | 495053GY0 | LAKU | 4.780 | 01/24/2030 | 100.896 | 4.4010 | 2000000 | B |   | NEW |   |
| 131297 | 07/13/2026 | 10:33:39 | 97642TBH8 | PENLGF | 1.650 | 01/08/2028 | 96.398 | 4.1794 | 5MM+ | S |   | NEW |   |
| 131307 | 07/13/2026 | 10:34:15 | 97642TBH8 | PENLGF | 1.650 | 01/08/2028 | 96.398 | 4.1794 | 5MM+ | S |   | NEW |   |
| 131323 | 07/13/2026 | 10:34:16 | 218605EX7 | BMGT | 4.550 | 03/01/2031 | 100.145 | 4.5138 | 25000 | D |   | NEW |   |
| 131332 | 07/13/2026 | 10:36:38 | 358498HQ9 | STBR | 5.310 | 01/28/2036 | 101.041 | 5.1574 | 10000 | D |   | NEW |   |
| 131357 | 07/13/2026 | 10:38:45 | 875943ER9 | KEEL | 4.750 | 09/15/2033 | 98.904 | 4.9323 | 10000 | B |   | NEW |   |
| 131366 | 07/13/2026 | 10:40:46 | 98859YBE0 | GBBK | 5.660 | 02/02/2033 | 103.060 | 5.0208 | 3000000 | D |   | NEW |   |
| 131390 | 07/13/2026 | 10:43:22 | 218605EX7 | BMGT | 4.550 | 03/01/2031 | 99.989 | 4.5515 | 2500000 | D |   | NEW |   |
| 131398 | 07/13/2026 | 10:44:11 | 81372MDN8 | CRLS | 4.650 | 03/12/2028 | 100.291 | 4.4628 | 50000 | B |   | NEW |   |
| 131425 | 07/13/2026 | 10:45:18 | 42493XEJ8 | SNDRE | 3.700 | 02/15/2032 | 93.500 | 5.0493 | 50000 | B |   | NEW |   |
| 131450 | 07/13/2026 | 10:46:30 | 516060CH1 | BXHR | 4.600 | 12/01/2027 | 100.395 | 4.2827 | 20000 | D |   | NEW |   |
| 131473 | 07/13/2026 | 10:49:56 | 83154MHG9 | PNHL | 4.400 | 06/15/2029 | 100.675 | 4.1510 | 10000 | S |   | NEW |   |
| 131489 | 07/13/2026 | 10:50:54 | 158870DV4 | QLLN | 1.800 | 11/15/2030 | 90.348 | 4.2609 | 2000000 | D |   | NEW |   |

… (1,437 more rows in the original file)

## treasury\_par\_curve\_jul2026.csv

[Open the file](inputs/treasury_par_curve_jul2026.csv) · CSV table, 1 KB

| DATE | MARK | 1M | 3M | 6M | 1Y | 2Y | 3Y | 5Y | 7Y | 10Y | 20Y | 30Y |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 07/01/2026 | close | 3.66 | 3.67 | 3.65 | 3.61 | 3.63 | 3.65 | 3.79 | 3.99 | 4.23 | 4.78 | 4.80 |
| 07/02/2026 | close | 3.66 | 3.68 | 3.67 | 3.64 | 3.67 | 3.69 | 3.83 | 4.02 | 4.26 | 4.80 | 4.82 |
| 07/06/2026 | close | 3.66 | 3.68 | 3.67 | 3.64 | 3.66 | 3.68 | 3.82 | 4.01 | 4.25 | 4.80 | 4.82 |
| 07/07/2026 | close | 3.66 | 3.67 | 3.66 | 3.62 | 3.64 | 3.66 | 3.80 | 4.00 | 4.25 | 4.80 | 4.83 |
| 07/08/2026 | close | 3.66 | 3.67 | 3.66 | 3.62 | 3.63 | 3.65 | 3.79 | 3.98 | 4.23 | 4.78 | 4.81 |
| 07/09/2026 | close | 3.67 | 3.68 | 3.66 | 3.63 | 3.65 | 3.67 | 3.81 | 4.00 | 4.24 | 4.78 | 4.80 |
| 07/10/2026 | close | 3.67 | 3.68 | 3.67 | 3.64 | 3.66 | 3.68 | 3.82 | 4.01 | 4.25 | 4.79 | 4.81 |
| 07/13/2026 | 8:30a | 3.67 | 3.68 | 3.67 | 3.64 | 3.66 | 3.69 | 3.83 | 4.02 | 4.26 | 4.80 | 4.82 |
| 07/13/2026 | close | 3.67 | 3.68 | 3.67 | 3.65 | 3.67 | 3.70 | 3.83 | 4.02 | 4.26 | 4.80 | 4.82 |
| 07/14/2026 | close | 3.67 | 3.70 | 3.72 | 3.73 | 3.77 | 3.79 | 3.91 | 4.08 | 4.30 | 4.82 | 4.84 |
| 07/15/2026 | close | 3.67 | 3.70 | 3.73 | 3.74 | 3.78 | 3.80 | 3.92 | 4.08 | 4.30 | 4.81 | 4.83 |
| 07/16/2026 | close | 3.68 | 3.71 | 3.74 | 3.76 | 3.80 | 3.82 | 3.93 | 4.09 | 4.30 | 4.80 | 4.82 |
| 07/17/2026 | close | 3.68 | 3.71 | 3.73 | 3.75 | 3.79 | 3.81 | 3.92 | 4.08 | 4.29 | 4.80 | 4.82 |
| 07/20/2026 | 8:30a | 3.68 | 3.71 | 3.73 | 3.75 | 3.78 | 3.80 | 3.91 | 4.07 | 4.29 | 4.80 | 4.82 |
