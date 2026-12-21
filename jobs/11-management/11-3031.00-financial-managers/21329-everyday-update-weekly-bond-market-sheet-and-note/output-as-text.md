# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## corporate\_market\_sheet\_2026.xlsx

[Open the file](output/corporate_market_sheet_2026.xlsx) · Excel workbook, 46 KB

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

**Sheet: Wk 7-17**

| Week of July 13 - July 17, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Block prints \$1MM and up. Spread in bp to the interpolated Treasury curve. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CUSIP | Ticker | Cpn | Maturity | Sector | Bucket | House | Block prints | Block vol (\$mm) | Status | Yield (%) | Spread (bp) | Prior spread | Chg (bp) | Prior yield | Chg yield (bp) |
| 11745KFA5 | HRBC | 5.12 | 2028-10-22 | Banks | 1-3 yr | BBB+ | 21 | 63 | ok | 4.289 | 56.2 | 51.2 | 5 | 4.143 | 14.6 |
| 11745KDD1 | HRBC | 2.45 | 2032-04-22 | Banks | 3-5 yr | BBB+ | 29 | 74.75 | ok | 4.796 | 92.6 | 89.3 | 3.3 | 4.688 | 10.8 |
| 495053GY0 | LAKU | 4.78 | 2030-01-24 | Banks | 1-3 yr | A- | 24 | 50.25 | ok | 4.528 | 74.1 | 68 | 6.1 | 4.337 | 19.1 |
| 495053HQ6 | LAKU | 4.96 | 2032-07-17 | Banks | 3-5 yr | A- | 26 | 52.25 | ok | 4.847 | 92.4 |   |   |   |   |
| 83154MHG9 | PNHL | 4.4 | 2029-06-15 | Banks | 1-3 yr | A- | 19 | 71.5 | ok | 4.493 | 70.9 | 65.1 | 5.8 | 4.316 | 17.7 |
| 81372MDN8 | CRLS | 4.65 | 2028-03-12 | Banks | 1-3 yr | A | 16 | 34.75 | ok | 4.317 | 54.7 | 45.9 | 8.8 | 4.102 | 21.5 |
| 98859YBE0 | GBBK | 5.66 | 2033-02-02 | Banks | 5-7 yr | BBB+ | 18 | 44 | ok | 5.117 | 118.2 | 113.2 | 5 | 5.001 | 11.6 |
| 358498HQ9 | STBR | 5.31 | 2036-01-28 | Banks | 7-10 yr | A- | 34 | 88.75 | ok | 5.251 | 106.7 | 102.2 | 4.5 | 5.145 | 10.6 |
| 72588THD0 | CORPL | 4.3 | 2029-11-01 | Utilities | 3-5 yr | A | 10 | 27.5 | ok | 4.253 | 45.2 | 46.7 | -1.5 | 4.156 | 9.7 |
| 72588TGM1 | CORPL | 4.95 | 2035-03-15 | Utilities | 7-10 yr | A | 12 | 29.75 | ok | 4.992 | 79.4 | 78.5 | 0.9 | 4.919 | 7.3 |
| 62009VCL4 | MOVE | 3.1 | 2028-05-15 | Utilities | 1-3 yr | A- | 10 | 33.5 | ok | 4.211 | 45.6 | 42.3 | 3.3 | 4.073 | 13.8 |
| 218605EX7 | BMGT | 4.55 | 2031-03-01 | Utilities | 3-5 yr | BBB+ | 14 | 37.5 | ok | 4.659 | 78.5 | 75.4 | 3.1 | 4.544 | 11.5 |
| 926015DJ4 | TRED | 2.05 | 2031-09-15 | Utilities | 5-7 yr | A | 13 | 29.25 | ok | 4.548 | 62.5 | 62.2 | 0.3 | 4.447 | 10.1 |
| 74396NFJ0 | ASHW | 4.7 | 2033-04-01 | Utilities | 5-7 yr | A- | 0 | 0 | n/t |   |   | 80.6 |   | 4.785 |   |
| 80310YAM4 | TARP | 4.85 | 2030-04-15 | Industrials | 3-5 yr | BBB | 9 | 25.75 | ok | 5.087 | 125.7 | 104.9 | 20.8 | 4.77 | 31.7 |
| 868040BW5 | DUNF | 3.4 | 2028-09-01 | Industrials | 1-3 yr | BBB+ | 11 | 36 | ok | 4.365 | 59.8 | 57.9 | 1.9 | 4.228 | 13.7 |
| 050397CC0 | ELMD | 4.45 | 2029-02-15 | Industrials | 1-3 yr | A | 24 | 59.25 | ok | 4.225 | 45.1 | 45.9 | -0.8 | 4.125 | 10 |
| 71400RAM9 | WBOR | 3.95 | 2032-06-01 | Industrials | 5-7 yr | BBB+ | 22 | 62.25 | ok | 4.735 | 75 | 73.2 | 1.8 | 4.622 | 11.3 |
| 416794HB4 | HALV | 5.05 | 2034-08-15 | Industrials | 7-10 yr | BBB+ | 14 | 35.25 | ok | 5.145 | 99.8 | 97.5 | 2.3 | 5.062 | 8.3 |
| 158870DV4 | QLLN | 1.8 | 2030-11-15 | Industrials | 3-5 yr | A | 25 | 65.25 | ok | 4.379 | 52.3 | 49.2 | 3.1 | 4.254 | 12.5 |
| 516060CH1 | BXHR | 4.6 | 2027-12-01 | Industrials | 1-3 yr | BBB | 15 | 35.75 | ok | 4.436 | 67.7 | 67.1 | 0.6 | 4.305 | 13.1 |
| 97642THF6 | PENLGF | 4.35 | 2029-09-12 | Insurance | 3-5 yr | A+ | 21 | 59.5 | ok | 4.459 | 66.6 | 65.8 | 0.8 | 4.339 | 12 |
| 97642TBH8 | PENLGF | 1.65 | 2028-01-08 | Insurance | 1-3 yr | A+ | 16 | 37.5 | ok | 4.289 | 55.8 | 53.2 | 2.6 | 4.178 | 11.1 |
| 42493XEJ8 | SNDRE | 3.7 | 2032-02-15 | Insurance | 5-7 yr | BBB+ | 12 | 30 | ok | 4.956 | 100.9 | 99.6 | 1.3 | 4.86 | 9.6 |
| 94739PHA6 | MARL | 5.15 | 2035-06-01 | Insurance | 7-10 yr | A- | 18 | 39 | ok | 5.165 | 96.3 | 95.1 | 1.2 | 5.102 | 6.3 |
| 105496BW2 | PRKX | 3.25 | 2030-01-15 | REITs | 3-5 yr | A- | 10 | 33.5 | ok | 4.517 | 70.7 | 68.5 | 2.2 | 4.395 | 12.2 |
| 37250MHS2 | COBS | 2.6 | 2031-06-15 | REITs | 3-5 yr | BBB+ | 2 | 2 | thin | 4.827 | 91.7 | 89.1 |   | 4.701 |   |
| 875943ER9 | KEEL | 4.75 | 2033-09-15 | REITs | 7-10 yr | A | 18 | 39.5 | ok | 4.87 | 80.3 | 81.3 | -1 | 4.831 | 3.9 |
| 11644QFX4 | UWHF | 4.9 | 2028-11-01 | REITs | 1-3 yr | BBB | 12 | 31.75 | ok | 4.783 | 100.1 |   |   |   |   |
| Averages |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Group | Bonds with a level | Avg spread (bp) | Chg on week (bp) | Avg yield (%) | Chg in yield (bp) | of which Treasuries | 13-wk low | 13-wk high |   |   |   |   |   |   |   |
| Banks | 8 | 83.225 | 5.5 | 4.7047 | 15.1286 | 9.6286 | 66.8286 | 88.8714 |   |   |   |   |   |   |   |
| Utilities | 5 | 62.24 | 1.22 | 4.5326 | 10.48 | 9.26 | 58.28 | 71.1667 |   |   |   |   |   |   |   |
| Industrials | 7 | 75.0571 | 4.2429 | 4.6246 | 14.3714 | 10.1286 | 63.4857 | 81.1429 |   |   |   |   |   |   |   |
| Insurance | 4 | 79.9 | 1.475 | 4.7172 | 9.75 | 8.275 | 70.375 | 90.6 |   |   |   |   |   |   |   |
| REITs | 3 | 83.7 | 0.6 | 4.7233 | 8.05 | 7.45 | 69.2667 | 97.75 |   |   |   |   |   |   |   |
| All bonds | 27 | 76.7815 | 3.256 | 4.656 | 12.56 | 9.304 | 65.7269 | 84.6607 |   |   |   |   |   |   |   |
| 1-3 yr | 10 | 63 | 3.7 | 4.3936 | 14.9556 | 11.2556 | 49.1333 | 69.08 |   |   |   |   |   |   |   |
| 3-5 yr | 8 | 78 | 4.5429 | 4.6246 | 14.3429 | 9.8 | 66.075 | 84.5625 |   |   |   |   |   |   |   |
| 5-7 yr | 4 | 89.15 | 2.1 | 4.839 | 10.65 | 8.55 | 78.58 | 97.86 |   |   |   |   |   |   |   |
| 7-10 yr | 5 | 92.5 | 1.58 | 5.0846 | 7.28 | 5.7 | 82.26 | 102.78 |   |   |   |   |   |   |   |
| Tone |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | This week | Prior week |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Block volume (\$mm) | 1229 | 883 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Block prints | 475 | 356 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Customer buying | 0.437 | 0.574 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Bid/ask (bp) | 4.4 | 3 |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Offers 7-20**

| Offering sheets, Monday July 20, 2026, against week of July 13 - 17 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dealer | Size (\$000) | CUSIP | Ticker | Cpn | Maturity | Workout | House | Price | Yield (%) | Treasury (%) | Spread (bp) | Weekly level | Diff (bp) | View | Usual limits |
| Fenwick Drumm | 3000 | 495053HQ6 | LAKU | 4.96 | 2032-07-17 | 2031-07-17 | A- | 100.201 | 4.914 | 3.91 | 100.4 | 92.4 | 8 | cheap | OK |
| Fenwick Drumm | 2000 | 11745KDD1 | HRBC | 2.45 | 2032-04-22 | 2031-04-22 | BBB+ | 89.988 | 4.832 | 3.897 | 93.5 | 92.6 | 0.9 | fair | below A- |
| Fenwick Drumm | 1500 | 83154MHG9 | PNHL | 4.4 | 2029-06-15 | 2029-06-15 | A- | 99.654 | 4.527 | 3.798 | 72.9 | 70.9 | 2 | fair | OK |
| Fenwick Drumm | 2500 | 97642THF6 | PENLGF | 4.35 | 2029-09-12 | 2029-09-12 | A+ | 99.408 | 4.553 | 3.808 | 74.5 | 66.6 | 7.9 | cheap | OK |
| Fenwick Drumm | 2000 | 868040BW5 | DUNF | 3.4 | 2028-09-01 | 2028-09-01 | BBB+ | 98.07 | 4.365 | 3.782 | 58.3 | 59.8 | -1.5 | fair | below A- |
| Fenwick Drumm | 2000 | 80310YAM4 | TARP | 4.85 | 2030-04-15 | 2030-04-15 | BBB | 98.858 | 5.188 | 3.841 | 134.7 | 125.7 | 9 | cheap | below A- |
| Fenwick Drumm | 1000 | 11644QFX4 | UWHF | 4.9 | 2028-11-01 | 2028-11-01 | BBB | 100.188 | 4.807 | 3.786 | 102.1 | 100.1 | 2 | fair | below A- |
| Fenwick Drumm | 3000 | 416794HB4 | HALV | 5.05 | 2034-08-15 | 2034-08-15 | BBB+ | 99.855 | 5.072 | 4.149 | 92.3 | 99.8 | -7.5 | rich | below A- over 7 yr |
| Fenwick Drumm | 1000 | 72588TGM1 | CORPL | 4.95 | 2035-03-15 | 2035-03-15 | A | 99.196 | 5.065 | 4.191 | 87.4 | 79.4 | 8 | cheap | over 7 yr |
| Fenwick Drumm | 2000 | 94739PHA6 | MARL | 5.15 | 2035-06-01 | 2035-06-01 | A- | 99.818 | 5.175 | 4.207 | 96.8 | 96.3 | 0.5 | fair | over 7 yr |
| Batten &amp; Lyle | 2000 | 81372MDN8 | CRLS | 4.65 | 2028-03-12 | 2028-03-12 | A | 100.481 | 4.34 | 3.769 | 57.1 | 54.7 | 2.4 | fair | OK |
| Batten &amp; Lyle | 5000 | 495053HQ6 | LAKU | 4.96 | 2032-07-17 | 2031-07-17 | A- | 100.482 | 4.85 | 3.91 | 94 | 92.4 | 1.6 | fair | OK |
| Batten &amp; Lyle | 1500 | 98859YBE0 | GBBK | 5.66 | 2033-02-02 | 2032-02-02 | BBB+ | 102.377 | 5.16 | 3.953 | 120.7 | 118.2 | 2.5 | fair | below A- |
| Batten &amp; Lyle | 1500 | 72588THD0 | CORPL | 4.3 | 2029-11-01 | 2029-11-01 | A | 99.873 | 4.34 | 3.816 | 52.4 | 45.2 | 7.2 | cheap | OK |
| Batten &amp; Lyle | 500 | 926015DJ4 | TRED | 2.05 | 2031-09-15 | 2031-09-15 | A | 88.295 | 4.63 | 3.922 | 70.8 | 62.5 | 8.3 | cheap | under \$1mm |
| Batten &amp; Lyle | 2000 | 218605EX7 | BMGT | 4.55 | 2031-03-01 | 2031-03-01 | BBB+ | 99.176 | 4.75 | 3.889 | 86.1 | 78.5 | 7.6 | cheap | below A- |
| Batten &amp; Lyle | 1000 | 050397CC0 | ELMD | 4.45 | 2029-02-15 | 2029-02-15 | A | 100.653 | 4.17 | 3.792 | 37.8 | 45.1 | -7.3 | rich | OK |
| Batten &amp; Lyle | 3000 | 158870DV4 | QLLN | 1.8 | 2030-11-15 | 2030-11-15 | A | 89.84 | 4.41 | 3.873 | 53.7 | 52.3 | 1.4 | fair | OK |
| Batten &amp; Lyle | 2000 | 83604QAC2 | SCHS | 3.15 | 2030-11-15 | 2030-11-15 | A+ | 94.941 | 4.45 | 3.873 | 57.7 | no level |   | no level | OK |
| Batten &amp; Lyle | 1500 | 875943ER9 | KEEL | 4.75 | 2033-09-15 | 2033-09-15 | A | 99.217 | 4.88 | 4.081 | 79.9 | 80.3 | -0.4 | fair | over 7 yr |
| Halyard Street | 2000 | 495053GY0 | LAKU | 4.78 | 2030-01-24 | 2029-01-24 | A- | 100.535 | 4.552 | 3.79 | 76.2 | 74.1 | 2.1 | fair | OK |
| Halyard Street | 1000 | 62009VCL4 | MOVE | 3.1 | 2028-05-15 | 2028-05-15 | A- | 98.167 | 4.156 | 3.775 | 38.1 | 45.6 | -7.5 | rich | OK |
| Halyard Street | 1500 | 97642TBH8 | PENLGF | 1.65 | 2028-01-08 | 2028-01-08 | A+ | 96.235 | 4.332 | 3.764 | 56.8 | 55.8 | 1 | fair | OK |
| Halyard Street | 1000 | 105496BW2 | PRKX | 3.25 | 2030-01-15 | 2030-01-15 | A- | 95.642 | 4.619 | 3.827 | 79.2 | 70.7 | 8.5 | cheap | OK |
| Halyard Street | 2000 | 158870DV4 | QLLN | 1.8 | 2030-11-15 | 2030-11-15 | A | 89.599 | 4.476 | 3.873 | 60.3 | 52.3 | 8 | cheap | OK |
| Halyard Street | 1000 | 74396NFJ0 | ASHW | 4.7 | 2033-04-01 | 2033-04-01 | A- | 98.774 | 4.916 | 4.046 | 87 | no level |   | no level | OK |
| Halyard Street | 2500 | 71400RAM9 | WBOR | 3.95 | 2032-06-01 | 2032-06-01 | BBB+ | 95.945 | 4.75 | 3.979 | 77.1 | 75 | 2.1 | fair | below A- |
| Halyard Street | 1000 | 42493XEJ8 | SNDRE | 3.7 | 2032-02-15 | 2032-02-15 | BBB+ | 93.564 | 5.04 | 3.956 | 108.4 | 100.9 | 7.5 | cheap | below A- |
| Halyard Street | 1500 | 37250MHS2 | COBS | 2.6 | 2031-06-15 | 2031-06-15 | BBB+ | 90.303 | 4.846 | 3.905 | 94.1 | 91.7 | 2.4 | fair (thin) | below A- |
| Halyard Street | 2000 | 87941HBE0 | (Teller) | 5.2 | 2032-03-15 | 2032-03-15 | BBB | 100.268 | 5.141 | 3.962 | 117.9 | no level |   | no level | below A- |
| Halyard Street | 2000 | 358498HQ9 | STBR | 5.31 | 2036-01-28 | 2035-01-28 | A- | 100.313 | 5.264 | 4.182 | 108.2 | 106.7 | 1.5 | fair | over 7 yr |
| Batten &amp; Lyle quotes spread only: yield = its 8:30 benchmark mark plus the quoted spread; price worked back from that yield. Usual limits = house A- or better, final maturity within 7 years of July 20, offered size at least \$1mm. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Proposed purchases (settlement July 21 at the Monday offers) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Dealer | Buy (\$000) | CUSIP | Ticker | Cpn | Maturity | Last coupon date | House | Price | Yield (%) | Accrued per 100 | Spread (bp) | Weekly level | Lowest spread to accept (bp) | Cash (\$000) |   |
| Fenwick Drumm | 2500 | 495053HQ6 | LAKU | 4.96 | 2032-07-17 | 2026-07-17 | A- | 100.201 | 4.914 | 0.0551 | 100.4 | 92.4 | 98 | 2506.4 |   |
| Fenwick Drumm | 2500 | 97642THF6 | PENLGF | 4.35 | 2029-09-12 | 2026-03-12 | A+ | 99.408 | 4.553 | 1.5588 | 74.5 | 66.6 | 72 | 2524.17 |   |
| Halyard Street | 2000 | 158870DV4 | QLLN | 1.8 | 2030-11-15 | 2026-05-15 | A | 89.599 | 4.476 | 0.33 | 60.3 | 52.3 | 58 | 1798.58 |   |
| Halyard Street | 1000 | 105496BW2 | PRKX | 3.25 | 2030-01-15 | 2026-07-15 | A- | 95.642 | 4.619 | 0.0542 | 79.2 | 70.7 | 76 | 956.962 |   |
| Total / par-weighted average | 8000 |   |   |   |   |   |   |   | 4.6548 |   | 79.6312 | 71.6 |   | 7786.11 |   |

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

| Avg spread (bp) | 2026-04-17 | 2026-04-24 | 2026-05-01 | 2026-05-08 | 2026-05-15 | 2026-05-22 | 2026-05-29 | 2026-06-05 | 2026-06-12 | 2026-06-18 | 2026-06-26 | 2026-07-02 | 2026-07-10 | 2026-07-17 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Banks | 93.9429 | 88.8714 | 84.8857 | 78.9 | 77.0571 | 74.0714 | 70.4143 | 68 | 66.8286 | 67.7286 | 71.3857 | 73.1286 | 76.4143 | 83.225 |
| Utilities | 70.1 | 71.1667 | 68.7333 | 65.8333 | 65.55 | 63.9167 | 61.5 | 58.28 | 60.3667 | 61.25 | 62.3333 | 64.3833 | 64.2833 | 62.24 |
| Industrials | 85.2429 | 81.1429 | 78.2 | 74.2857 | 71.0143 | 69.7143 | 65.9 | 64.2714 | 63.4857 | 64.1857 | 67.1143 | 68.7429 | 70.8143 | 75.0571 |
| Insurance | 95.375 | 90.6 | 87.175 | 82.175 | 78.5 | 76.45 | 73.55 | 70.95 | 70.375 | 71.425 | 74.275 | 76.1 | 78.425 | 79.9 |
| REITs | 102.65 | 97.75 | 92.9 | 87.6 | 84.1 | 79.775 | 81.8333 | 69.2667 | 73.625 | 75.15 | 77.35 | 80.525 | 79.6333 | 83.7 |
| All bonds | 88.7741 | 84.6607 | 80.3269 | 76.6571 | 74.2929 | 71.9607 | 68.9963 | 65.7269 | 66.0857 | 67.0429 | 69.6429 | 71.6393 | 72.9222 | 76.7815 |
| 1-3 yr | 73.47 | 69.08 | 61.6778 | 61.98 | 60.08 | 57.7 | 54.62 | 49.1333 | 51.76 | 52.65 | 55.51 | 57.22 | 55.1778 | 63 |
| 3-5 yr | 88.1125 | 84.5625 | 81.9 | 76.275 | 74.2125 | 71.7 | 69.4857 | 66.65 | 66.075 | 66.6125 | 69.6625 | 71.975 | 73.6125 | 78 |
| 5-7 yr | 103.375 | 97.86 | 92.92 | 88.86 | 86 | 84.28 | 81.1 | 79.925 | 78.58 | 79.98 | 81.76 | 83.96 | 85.76 | 89.15 |
| 7-10 yr | 108.76 | 102.78 | 99.1 | 94.42 | 91.14 | 88.58 | 84.96 | 82.76 | 82.26 | 83.58 | 85.76 | 87.62 | 90.92 | 92.5 |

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
| 2026-07-17 | 1229 | 475 | 0.437 | 4.4 | 3.79 | 3.92 | 4.29 |

## market\_note\_2026-07-21.docx

[Open the file](output/market_note_2026-07-21.docx) · Word document, 201 KB

#### Corporate bond market: week of July 13 - 17, 2026

To: Investment Committee (Brenda Fowler, chair)  
From: Keith Webb, Treasury & Investments  
cc: Helen Munoz, Yuki Yoshida  
Date: July 21, 2026

**Spreads widened another 3 bp, to 77 bp over Treasuries on average. Cash is available this week, and I recommend putting \$8.0 million into four of Monday's offers.** Banks did most of the widening and one industrial, Tarrant Packaging, did much of the rest; other bonds barely moved. The average yield rose 13 bp to 4.66%, about three-quarters of it Treasuries. This is the sixth week in a row of wider averages and the largest move of the six, but 77 is still inside the 89 of mid-April.

##### Where bonds traded

|               | **Spread (bp)** | **Spread change (bp)** | **Yield (%)** | **Yield change (bp)** | **of which Treasuries** | **13-week range (bp)** |
|---------------|-----------------|------------------------|---------------|-----------------------|-------------------------|------------------------|
| Banks         | 83              | +5.5                   | 4.70          | +15.1                 | +9.6                    | 67 - 89                |
| Utilities     | 62              | +1.2                   | 4.53          | +10.5                 | +9.3                    | 58 - 71                |
| Industrials   | 75              | +4.2                   | 4.62          | +14.4                 | +10.1                   | 63 - 81                |
| Insurance     | 80              | +1.5                   | 4.72          | +9.7                  | +8.3                    | 70 - 91                |
| REITs         | 84              | +0.6                   | 4.72          | +8.1                  | +7.5                    | 69 - 98                |
| **All bonds** | **77**          | **+3.3**               | **4.66**      | **+12.6**             | **+9.3**                | **66 - 85**            |
| 1-3 yr        | 63              | +3.7                   | 4.39          | +15.0                 | +11.3                   | 49 - 69                |
| 3-5 yr        | 78              | +4.5                   | 4.62          | +14.3                 | +9.8                    | 66 - 85                |
| 5-7 yr        | 89              | +2.1                   | 4.84          | +10.7                 | +8.6                    | 79 - 98                |
| 7-10 yr       | 93              | +1.6                   | 5.08          | +7.3                  | +5.7                    | 82 - 103               |

Changes count only bonds that traded enough in both weeks, so they can differ from the gap between two averages. The REIT average rose from 80 to 84 mainly because Union Wharf, at 100 bp, is back in it.

##### Is it just the banks?

**Mostly, but not only.** All seven bank bonds we can compare widened, by 5.5 bp on average, and those under three years by 6.4. Dealers say \$38 billion of new bonds priced last week, close to two-thirds from banks, and investors sold older bank bonds to make room. The exception is Tarrant, 21 bp wider after going on negative watch Wednesday over its glass-container deal. That is company news; without it industrials widened 1.5 bp, not 4.2. The 17 bonds that are neither banks nor Tarrant widened 1.3 bp. Of the total widening, banks were about half, Tarrant a quarter and everyone else a quarter.

**Average spread by sector, last 13 weeks**

(picture: Average spread by sector, weekly, April 24 to July 17, 2026. Banks rise most in the last week.)

##### Treasuries, or more pay for owning corporates?

**About three-quarters Treasuries.** Of the 12.6 bp rise in yields, 9.3 was Treasuries and 3.3 was spread. Treasury yields jumped on Tuesday's CPI report, most at the short end: over the week the 2-year rose 13 bp to 3.79% and the 10-year 4 bp to 4.29%. For banks, spread was 5.5 of 15.1. Even so, we are paid about 12 bp less to own corporates than in mid-April.

##### Tone

Block volume was \$1,229 million, up from \$883 million and the most since our sheet starts in April. Customers turned sellers: 44% of what they did with dealers was buying, down from 57%, and three-quarters of the net selling was in banks. The gap between what dealers pay and charge widened to 4.4 bp from 3.0, so selling costs more. It is a better week to be a buyer.

##### What I would buy

Of 31 offers, ten were at least 5 bp cheap to last week's trading, three were rich, fifteen in line and three had no level to compare. Five of the cheap ones fit our limits, \$10 million in all. I would buy four:

| **Bond**                    | **House rating** | **Dealer**     | **Buy (\$mm)** | **Yield (%)** | **Offer (bp)** | **Traded (bp)** | **Cheap by (bp)** | **Minimum to accept (bp)** |
|-----------------------------|------------------|----------------|----------------|---------------|----------------|-----------------|-------------------|----------------------------|
| Lakeshore Union 4.96% 2032  | A-               | Fenwick Drumm  | 2.5            | 4.91          | 100            | 92              | +8.0              | 98                         |
| Penobscot Life 4.35% 2029   | A+               | Fenwick Drumm  | 2.5            | 4.55          | 75             | 67              | +7.9              | 72                         |
| Quillen Pharma 1.80% 2030   | A                | Halyard Street | 2.0            | 4.48          | 60             | 52              | +8.0              | 58                         |
| Parkway Crossing 3.25% 2030 | A-               | Halyard Street | 1.0            | 4.62          | 79             | 71              | +8.5              | 76                         |
| **Total / average**         |                  |                | **8.0**        | **4.65**      | **80**         | **72**          | **+8.0**          |                            |

> **• Lakeshore.** Last week I said to wait for their new issue. This is that issue: it priced Tuesday at 96 bp and traded at 91 bp by Friday. Fenwick offers it at 100 bp; Batten has the same bond at 94 bp. I would stop short of the \$3 million maximum because banks are the weak spot.
>
> **• Penobscot.** The highest rated name on our list, about three years, and I found no news behind the discount.
>
> **• Quillen and Parkway.** Halyard says low-priced bonds are stuck on dealers' shelves, so the discount looks like inventory, not credit. The trade-off is a low coupon: more of the return comes at maturity. Buy Quillen from Halyard (60 bp), not Batten (54 bp). Halyard has room to negotiate on both.

The four cost about \$7.8 million with accrued interest. The sizes assume we do not already hold these names; any holdings count toward the \$3 million limit. Lakeshore and Parkway are A-, so one downgrade would put them below our limit. If one is gone, Corrigan Power 4.30% 2029 (A, \$1.5 million, 7 bp cheap) is next; it fits, but pays the least of the five at 52 bp. These are Monday 8:30 offers and may move by Wednesday, so please approve the minimum spreads in the last column, which keep us at least 5 bp cheap.

##### Looks cheap, but leave it alone

| **Bond**                     | **House rating** | **Offer (bp)** | **Traded (bp)** | **Cheap by (bp)** | **Why not**                                                                                                                 |
|------------------------------|------------------|----------------|-----------------|-------------------|-----------------------------------------------------------------------------------------------------------------------------|
| Tarrant Packaging 4.85% 2030 | BBB              | 135            | 126             | +9.0              | Rated too low. Not really cheap either: the 126 bp includes trades from before the news, and it traded at 141 bp on Friday. |
| Tri-Rivers Energy 2.05% 2031 | A                | 71             | 63              | +8.3              | Only \$500,000 offered; minimum is \$1 million.                                                                             |
| Corrigan Power 4.95% 2035    | A                | 87             | 79              | +8.0              | 8.7 years; limit is seven.                                                                                                  |
| Blue Mesa Gas 4.55% 2031     | BBB+             | 86             | 79              | +7.6              | Rated too low.                                                                                                              |
| Sandhill Re 3.70% 2032       | BBB+             | 108            | 101             | +7.5              | Rated too low.                                                                                                              |

Ashlar Water (A-, 87 bp) and Sorrel Creek Health (A+, 58 bp) fit the limits but have no level from last week, so I cannot call them cheap. Ellery Medical, my first choice last week, is now 7 bp rich.
