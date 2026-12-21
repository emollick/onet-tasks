# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FX\_PnL\_Explain.xlsx

[Open the file](output/FX_PnL_Explain.xlsx) · Excel workbook, 1.7 MB

**Sheet: Report**

| Business FX book: daily P&amp;L explain |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Larimer Global Payments, Inc.   USD, from Larimer's side   Method: MRN-FX-07 v1.1 |   |   |   |   |   |   |   |   |   |   |
| Report date |   | 2026-07-17 | Pick the date here (list in the cell) |   |   | Checks |   | All passed; 1 to review |   |   |
| Opening close |   | 2026-07-16 |   |   |   | Product Control sheet |   | Reported P&amp;L ties, 5 of 5 days |   |   |
|   |   |   |   |   |   | Flags this week |   | 2 over \$5,000; 0 without a comment |   |   |
| Daily report: Fri 07/17/2026 |   |   |   |   |   |   |   |   |   |   |
| Pair | Reported P&amp;L | New and closed deals | Time | Spot delta | Spot gamma | Rates | Vol | Explained | Unexplained | Flag |
| EURUSD | -2178.03 | 0 | -134.86 | -1764.87 | 34.07 | -48.05 | -264.28 | -2177.99 | -0.04 |   |
| GBPUSD | -565.21 | -185.54 | 99.21 | -541.14 | -25.58 | -4.73 | 92.57 | -565.21 | 0 |   |
| USDCAD | -1464.34 | 0 | 330.18 | -1950.67 | -13.3 | -42.78 | 212.23 | -1464.34 | 0 |   |
| USDMXN | -24385.7 | 0 | -333.07 | -24003.5 | -171.77 | -439.79 | 562.36 | -24385.8 | 0.01 |   |
| USDJPY | -86.95 | 0 | 8.44 | -81.52 | -0.19 | -13.65 | 0 | -86.92 | -0.03 |   |
| Total | -28680.3 | -185.54 | -30.1 | -28341.7 | -176.77 | -549 | 602.88 | -28680.2 | -0.06 |   |
| All five daily reports are on the Week tab. The trades behind each figure are on Mon to Fri; Trade\_View lists them for one day and pair. |   |   |   |   |   |   |   |   |   |   |
| Week total: 07/13 to 07/17/2026 (5 of 5 days have data) |   |   |   |   |   |   |   |   |   |   |
| Pair | Reported P&amp;L | New and closed deals | Time | Spot delta | Spot gamma | Rates | Vol | Explained | Unexplained | Flag |
| EURUSD | -1947.76 | 4107.16 | -237.8 | -6024.71 | 377.85 | 157.29 | -327.54 | -1947.75 | -0.01 |   |
| GBPUSD | 757.59 | -185.54 | 1249.59 | 528.99 | -722.26 | -6.29 | -106.89 | 757.6 | -0.01 |   |
| USDCAD | 721.31 | 0 | 1354.45 | -440.66 | -268.84 | 42.25 | 34.12 | 721.32 | -0.01 |   |
| USDMXN | 48550.7 | 7279.69 | -402.41 | 54432.9 | -3908.54 | 1193.98 | -10044.9 | 48550.7 | -0.01 | 2 days |
| USDJPY | 3213.08 | 1844.32 | 338.25 | 1055.6 | -42.92 | 17.87 | 0 | 3213.12 | -0.04 |   |
| Total | 51294.9 | 13045.6 | 2302.08 | 49552.1 | -4564.71 | 1405.1 | -10445.2 | 51295 | -0.08 |   |
| The weekly flag column counts the days flagged, because differences can net to zero over a week. |   |   |   |   |   |   |   |   |   |   |
| Items over tolerance |   |   | Tolerance is \$5,000 unexplained per pair per day, either direction. Comments are typed on the Comments tab. |   |   |   |   |   |   |   |
| Date | Pair | Unexplained | Trades and what the checks show (automatic) |   |   | Comment |   |   |   |   |
| 2026-07-15 | USDMXN | 9061.88 | BFX-043340 +10,928<br>BFX-043344 -10,242<br>BFX-044028 +9,024<br>BFX-044127 -6,473<br>BFX-042083 +5,826<br>5 trades differ from Halyard at the close; 5 of them match Halyard if we use the opening vols |   |   | Halyard's closing MTMs on the five USDMXN options (BFX-042083, 043340, 043344, 044028, 044127) match ours to the cent when we use Tuesday's vols. Likely cause: Wednesday's vols did not reach Halyard (1M rose from 10.02% to 12.27%). That left out a \$9,062 loss, so reported P&amp;L is too high by … |   |   |   |   |
| 2026-07-16 | USDMXN | -9061.84 | BFX-043340 -10,928<br>BFX-043344 +10,243<br>BFX-044028 -9,024<br>BFX-044127 +6,473<br>BFX-042083 -5,826<br>5 trades carried a difference in from the opening close |   |   | Wednesday's difference reversing on the same five options (BFX-042083, 043340, 043344, 044028, 044127). Halyard's Thursday MTMs agree with Thursday's vols, so Thursday's reported P&amp;L takes the \$9,062 loss that belonged to Wednesday. Reported was \$11,821; the explained figure, \$20,882, is … |   |   |   |   |

**Sheet: Week**

| Week: five daily reports and total |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Closes 07/13/2026 to 07/17/2026. USD. Follows the date on the Report tab. |   |   |   |   |   |   |   |   |   |   |
| Mon 07/13/2026   (opens from Fri 07/10 close) |   |   |   |   |   |   |   |   |   |   |
| Pair | Reported P&amp;L | New and closed deals | Time | Spot delta | Spot gamma | Rates | Vol | Explained | Unexplained | Flag |
| EURUSD | 7804.79 | 5906.66 | -51.85 | 1835.6 | 5.69 | -12.82 | 121.5 | 7804.78 | 0.01 |   |
| GBPUSD | 1453.28 | 0 | 650.56 | 1117.67 | -75.61 | -30.25 | -209.1 | 1453.27 | 0.01 |   |
| USDCAD | 2834.82 | 0 | 437.96 | 2572.3 | -29.18 | -47.16 | -99.09 | 2834.83 | -0.01 |   |
| USDMXN | 12788.4 | 0 | 841.02 | 13196 | -142.63 | 123.75 | -1229.68 | 12788.4 | -0.02 |   |
| USDJPY | 2307.14 | 0 | 50.95 | 2280.29 | -7.96 | -16.14 | 0 | 2307.14 | 0 |   |
| Total | 27188.5 | 5906.66 | 1928.64 | 21001.8 | -249.69 | 17.38 | -1416.37 | 27188.5 | -0.01 |   |
| Tue 07/14/2026   (opens from Mon 07/13 close) |   |   |   |   |   |   |   |   |   |   |
| Pair | Reported P&amp;L | New and closed deals | Time | Spot delta | Spot gamma | Rates | Vol | Explained | Unexplained | Flag |
| EURUSD | -13441.9 | -1799.5 | -6.84 | -11465.3 | 103.76 | 163.3 | -437.34 | -13441.9 | -0.03 |   |
| GBPUSD | -2099.58 | 0 | 295.86 | -2233.84 | -461.7 | 24.44 | 275.64 | -2099.6 | 0.02 |   |
| USDCAD | -3709.66 | 0 | 194.39 | -4329.01 | -86.24 | 119.02 | 392.17 | -3709.67 | 0.01 |   |
| USDMXN | -18884.9 | 0 | 41.79 | -19943.9 | -331.27 | -58.02 | 1406.48 | -18884.9 | -0.04 |   |
| USDJPY | -1818.65 | 0 | 49.09 | -1886.98 | -5.49 | 24.72 | 0 | -1818.66 | 0.01 |   |
| Total | -39954.8 | -1799.5 | 574.29 | -39859 | -780.94 | 273.46 | 1636.95 | -39954.7 | -0.03 |   |
| Wed 07/15/2026   (opens from Tue 07/14 close) |   |   |   |   |   |   |   |   |   |   |
| Pair | Reported P&amp;L | New and closed deals | Time | Spot delta | Spot gamma | Rates | Vol | Explained | Unexplained | Flag |
| EURUSD | 993.68 | 0 | 0.77 | 1235.89 | 5.59 | -35.09 | -213.49 | 993.67 | 0.01 |   |
| GBPUSD | 730.27 | 0 | 122.47 | 497.18 | -6.57 | -0.65 | 117.85 | 730.28 | -0.01 |   |
| USDCAD | -2714.56 | 0 | 198.51 | -2661.51 | -24.21 | -68.72 | -158.63 | -2714.56 | 0 |   |
| USDMXN | 67212.4 | 6891.29 | 64.4 | 62280.1 | -3021.73 | 998.29 | -9061.87 | 58150.5 | 9061.88 | FLAG |
| USDJPY | -2659.75 | 0 | 46.75 | -2699.12 | -11.23 | 3.86 | 0 | -2659.74 | -0.01 |   |
| Total | 63562 | 6891.29 | 432.9 | 58652.5 | -3058.15 | 897.69 | -9316.14 | 54500.1 | 9061.87 |   |
| Thu 07/16/2026   (opens from Wed 07/15 close) |   |   |   |   |   |   |   |   |   |   |
| Pair | Reported P&amp;L | New and closed deals | Time | Spot delta | Spot gamma | Rates | Vol | Explained | Unexplained | Flag |
| EURUSD | 4873.74 | 0 | -45.02 | 4133.96 | 228.74 | 89.95 | 466.07 | 4873.7 | 0.04 |   |
| GBPUSD | 1238.83 | 0 | 81.49 | 1689.12 | -152.8 | 4.9 | -383.85 | 1238.86 | -0.03 |   |
| USDCAD | 5775.05 | 0 | 193.41 | 5928.23 | -115.91 | 81.89 | -312.56 | 5775.06 | -0.01 |   |
| USDMXN | 11820.6 | 388.4 | -1016.55 | 22904.2 | -241.14 | 569.75 | -1722.16 | 20882.5 | -9061.84 | FLAG |
| USDJPY | 5471.29 | 1844.32 | 183.02 | 3442.93 | -18.05 | 19.08 | 0 | 5471.3 | -0.01 |   |
| Total | 29179.5 | 2232.72 | -603.65 | 38098.4 | -299.16 | 765.57 | -1952.5 | 38241.4 | -9061.85 |   |
| Fri 07/17/2026   (opens from Thu 07/16 close) |   |   |   |   |   |   |   |   |   |   |
| Pair | Reported P&amp;L | New and closed deals | Time | Spot delta | Spot gamma | Rates | Vol | Explained | Unexplained | Flag |
| EURUSD | -2178.03 | 0 | -134.86 | -1764.87 | 34.07 | -48.05 | -264.28 | -2177.99 | -0.04 |   |
| GBPUSD | -565.21 | -185.54 | 99.21 | -541.14 | -25.58 | -4.73 | 92.57 | -565.21 | 0 |   |
| USDCAD | -1464.34 | 0 | 330.18 | -1950.67 | -13.3 | -42.78 | 212.23 | -1464.34 | 0 |   |
| USDMXN | -24385.7 | 0 | -333.07 | -24003.5 | -171.77 | -439.79 | 562.36 | -24385.8 | 0.01 |   |
| USDJPY | -86.95 | 0 | 8.44 | -81.52 | -0.19 | -13.65 | 0 | -86.92 | -0.03 |   |
| Total | -28680.3 | -185.54 | -30.1 | -28341.7 | -176.77 | -549 | 602.88 | -28680.2 | -0.06 |   |
| Week total: sum of the daily buckets (5 of 5 days have data) |   |   |   |   |   |   |   |   |   |   |
| Pair | Reported P&amp;L | New and closed deals | Time | Spot delta | Spot gamma | Rates | Vol | Explained | Unexplained | Flag |
| EURUSD | -1947.76 | 4107.16 | -237.8 | -6024.71 | 377.85 | 157.29 | -327.54 | -1947.75 | -0.01 |   |
| GBPUSD | 757.59 | -185.54 | 1249.59 | 528.99 | -722.26 | -6.29 | -106.89 | 757.6 | -0.01 |   |
| USDCAD | 721.31 | 0 | 1354.45 | -440.66 | -268.84 | 42.25 | 34.12 | 721.32 | -0.01 |   |
| USDMXN | 48550.7 | 7279.69 | -402.41 | 54432.9 | -3908.54 | 1193.98 | -10044.9 | 48550.7 | -0.01 | 2 days |
| USDJPY | 3213.08 | 1844.32 | 338.25 | 1055.6 | -42.92 | 17.87 | 0 | 3213.12 | -0.04 |   |
| Total | 51294.9 | 13045.6 | 2302.08 | 49552.1 | -4564.71 | 1405.1 | -10445.2 | 51295 | -0.08 |   |
| Tie to the Product Control sheet |   |   |   | Reported P&amp;L here less the figure on PC\_Sheet. "n/a" when that sheet has no column for the date. |   |   |   |   |   |   |
| Pair | Mon 07/13 | Tue 07/14 | Wed 07/15 | Thu 07/16 | Fri 07/17 | Week |   |   |   |   |
| EURUSD | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |
| GBPUSD | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |
| USDCAD | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |
| USDMXN | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |
| USDJPY | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |
| Total | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |

**Sheet: Trade\_View**

| Trade view: the trades behind one day and pair |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Date | 2026-07-15 | Pair | USDMXN | Pick a date in the report week, and a pair or ALL |   |   |   |   |   |   |   |   |   |   |   |
| Trades listed |   |   | 13 |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   | Summary |   |   | Reported P&amp;L | New and closed deals | Time | Spot delta | Spot gamma | Rates | Vol | Explained |
|   |   |   |   |   | Total |   |   | 67212.4 | 6891.29 | 64.4 | 62280.1 | -3021.73 | 998.29 | -9061.87 | 58150.5 |
|   |   |   |   |   | Percent of reported |   |   | 1 | 0.1025 | 0.001 | 0.9266 | -0.045 | 0.0149 | -0.1348 | 0.8652 |
|   |   |   |   |   | Clients |   |   | 202772 | 6891.29 | -208.55 | 200672 | -7870.95 | 3288.25 | -15535 | 187237 |
|   |   |   |   |   | Bank hedges |   |   | -135559 | 0 | 272.95 | -138391 | 4849.22 | -2289.96 | 6473.18 | -129086 |
|   |   |   |   |   | Spot: delta plus gamma |   |   | 59258.4 | 0.8817 | of reported P&amp;L |   |   |   |   |   |
| Trades |   | Columns S to W test open trades: does Halyard's closing MTM agree with our value on the closing vols, or on the opening vols? Opening vols point to vols not updated in Halyard. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # | TradeID | State on the day | Book | Client or bank | Product | Side | Pair | Reported P&amp;L | New and closed deals | Time | Spot delta | Spot gamma | Rates | Vol | Explained |
| 1 | BFX-041728 | Settled | CLIENT | Peralta Produce Importers | FWD | BUY | USDMXN | 23968.2 | 0 | -0.3 | 24335 | -366.51 | 0 | 0 | 23968.2 |
| 2 | BFX-041734 | Settled | HEDGE | Banco Cordero | FWD | SELL | USDMXN | -21400 | 0 | 0.43 | -21727.7 | 327.24 | 0 | 0 | -21400 |
| 3 | BFX-042083 | Open | CLIENT | Cordillera Auto Parts | PUT | SELL | USDMXN | 11307.9 | 0 | 285.89 | 13635 | -2705.38 | 92.45 | -5825.86 | 5482.06 |
| 4 | BFX-042325 | Open | CLIENT | Ibarra Foodservice | FWD | BUY | USDMXN | 35603.3 | 0 | -209.11 | 36049 | -540.83 | 304.28 | 0 | 35603.3 |
| 5 | BFX-043106 | Open | CLIENT | Peralta Produce Importers | FWD | BUY | USDMXN | 46571.8 | 0 | -269.53 | 46824.1 | -700.68 | 717.91 | 0 | 46571.8 |
| 6 | BFX-043124 | Open | HEDGE | Banco Cordero | FWD | SELL | USDMXN | -67737.7 | 0 | 395.81 | -68107.8 | 1019.17 | -1044.9 | 0 | -67737.7 |
| 7 | BFX-043340 | Open | CLIENT | Peralta Produce Importers | PUT | SELL | USDMXN | 18617.8 | 0 | 307.45 | 20987.5 | -2979.45 | 302.32 | -10927.5 | 7690.29 |
| 8 | BFX-043344 | Open | CLIENT | Peralta Produce Importers | CALL | BUY | USDMXN | 10881.7 | 0 | -341.98 | 9108.12 | 1858.04 | 257.54 | 10242.5 | 21124.2 |
| 9 | BFX-043857 | Open | CLIENT | Cordillera Auto Parts | FWD | BUY | USDMXN | 30895.2 | 0 | -176.49 | 30483 | -453.36 | 1042.08 | 0 | 30895.2 |
| 10 | BFX-044028 | Open | CLIENT | Ibarra Foodservice | PUT | SELL | USDMXN | 18034.3 | 0 | 195.52 | 19249.9 | -1982.78 | 571.67 | -9024.16 | 9010.13 |
| 11 | BFX-044105 | Open | HEDGE | Banque Valmont | FWD | SELL | USDMXN | -33857.1 | 0 | 194.36 | -33406 | 496.83 | -1142.33 | 0 | -33857.1 |
| 12 | BFX-044127 | Open | HEDGE | Banco Cordero | PUT | BUY | USDMXN | -12564.4 | 0 | -317.65 | -15150 | 3005.98 | -102.73 | 6473.18 | -6091.18 |
| 13 | BFX-044533 | New | CLIENT | Ibarra Foodservice | FWD | BUY | USDMXN | 6891.29 | 6891.29 | 0 | 0 | 0 | 0 | 0 | 6891.29 |

… (152 more rows and more columns in the original file)

**Sheet: Comments**

| Comments on items over tolerance |   |   |
|---|---|---|
| One line per flagged date and pair. Name the trades and the likely cause. The Report tab picks up the line by date and pair; if there are two, the lower one is used. |   |   |
| Date | Pair | Comment |
| 2026-07-15 | USDMXN | Halyard's closing MTMs on the five USDMXN options (BFX-042083, 043340, 043344, 044028, 044127) match ours to the cent when we use Tuesday's vols. Likely cause: Wednesday's vols did not reach Halyard (1M rose from 10.02% to 12.27%). That left out a \$9,062 loss, so reported P&amp;L is too high by … |
| 2026-07-16 | USDMXN | Wednesday's difference reversing on the same five options (BFX-042083, 043340, 043344, 044028, 044127). Halyard's Thursday MTMs agree with Thursday's vols, so Thursday's reported P&amp;L takes the \$9,062 loss that belonged to Wednesday. Reported was \$11,821; the explained figure, \$20,882, is … |

**Sheet: Checks**

| Data and model checks |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Figures are counts, or dollars where stated. Zero is a pass. A dash means no data for that day. |   |   |   |   |   |   |   |   |   |
| # | Check | Type | If it is not zero | Mon | Tue | Wed | Thu | Fri | Result |
| 1 | Market data: rows missing, duplicated or out of order | Must pass | Look at the last column of Curves, then fix the market tabs. Each date needs one spot per pair and all eight tenors. | 0 | 0 | 0 | 0 | 0 | OK |
| 2 | Trades without exactly one Halyard MTM record at each close | Must pass | The MTM paste is incomplete, or an old paste was left underneath. Clear the MTM tab and paste again. | 0 | 0 | 0 | 0 | 0 | OK |
| 3 | Reported P&amp;L by trade less reported P&amp;L straight from the MTM tab, USD | Must pass | The MTM tab has a trade that is not in the trade export, or a pair that is not on Setup. | 0 | 0 | 0 | 0 | 0 | OK |
| 4 | Reported P&amp;L less Product Control sheet, sum over pairs, USD | Must pass | Find the pair on the Week tab. "n/a" means the PC\_Sheet tab has no column headed with that date. | 0 | 0 | 0 | 0 | 0 | OK |
| 5 | Trades with a pair, product or side the workbook does not know | Must pass | Add the pair on Setup, or correct the export. These trades are left out of the explain. | 0 | 0 | 0 | 0 | 0 | OK |
| 6 | Trades past expiry or value date but with no event | Must pass | The trade export is older than the day being run. Export again after the events are posted. | 0 | 0 | 0 | 0 | 0 | OK |
| 7 | Cash: Halyard cash, event cash and premium do not agree | Must pass | Compare Halyard cash with the event cash and premium for the trade, and event cash with our settlement value. | 0 | 0 | 0 | 0 | 0 | OK |
| 8 | Settlement rates that differ from the market files | Must pass | Forwards should settle at the closing spot, options at the 10:00 New York cut. | 0 | 0 | 0 | 0 | 0 | OK |
| 9 | Trade, event or MTM dates that fall between the two closes | Must pass | Closes are missing for a day on which something was dealt, settled or marked. | 0 | 0 | 0 | 0 | 0 | OK |
| 10 | Trades where Halyard and our closing value differ by more than the trade tolerance | Review | Large ones show up as unexplained. Small ones can offset within a pair, so look even when nothing is flagged. | 0 | 0 | 5 | 0 | 0 | REVIEW |
| 11 | Trades beyond the 1Y pillar | Review | The note does not cover this. See Setup for the extension used. | 0 | 0 | 0 | 0 | 0 | OK |
| 12 | Weekdays between the opening and closing dates with no closes | Review | Expected after a holiday. Otherwise a day is missing from the market tabs. | 0 | 0 | 0 | 0 | 0 | OK |
| # | Whole-workbook check | Type | If it is not zero | Count | Result |   |   |   |   |
| 13 | Report date has no closes, no MTM or no earlier close | Must pass | Check the date, then the Spot and MTM tabs. | 0 | OK |   |   |   |   |
| 14 | Column headings that differ from the expected layout | Must pass | Paste at cell A1, with the heading row. Expected headings are on Setup. | 0 | OK |   |   |   |   |
| 15 | Dates or numbers pasted as text | Must pass | Open the CSV in Excel and copy from there. If it persists: Data, Text to Columns, Date MDY. | 0 | OK |   |   |   |   |
| 16 | TradeIDs that appear more than once in the trade export | Must pass | An old paste was left underneath. Clear the Trades tab and paste again. | 0 | OK |   |   |   |   |
| 17 | Trades beyond the 200 rows the workbook can hold | Must pass | Extend the day tabs, or drop trades that left the book before the week started. | 0 | OK |   |   |   |   |
| 18 | Trades not LIVE but with no event date | Must pass | Halyard status and event date do not agree. Query with the Halyard team. | 0 | OK |   |   |   |   |
| 19 | Flagged items with no comment | Review | Add a line on the Comments tab. | 0 | OK |   |   |   |   |
| 20 | Weekdays this week, up to the report date, with no data | Review | The week total leaves these days out. Expected for a holiday. | 0 | OK |   |   |   |   |
|   | Checks that failed, and checks to review |   |   | 0 |   | 1 |   |   |   |
| Flag no. | Flag list (feeds the Report tab) | Date | Largest trades | Pair | Unexplained | Flag | Comment |   | Pointer |
| 0 |   | 2026-07-13 |   | EURUSD |   | 0 |   |   |   |
| 0 |   | 2026-07-13 |   | GBPUSD |   | 0 |   |   |   |
| 0 |   | 2026-07-13 |   | USDCAD |   | 0 |   |   |   |
| 0 |   | 2026-07-13 |   | USDMXN |   | 0 |   |   |   |
| 0 |   | 2026-07-13 |   | USDJPY |   | 0 |   |   |   |
| 0 |   | 2026-07-13 |   |   |   | 0 |   |   |   |
| 0 |   | 2026-07-13 |   |   |   | 0 |   |   |   |
| 0 |   | 2026-07-14 |   | EURUSD |   | 0 |   |   |   |
| 0 |   | 2026-07-14 |   | GBPUSD |   | 0 |   |   |   |
| 0 |   | 2026-07-14 |   | USDCAD |   | 0 |   |   |   |
| 0 |   | 2026-07-14 |   | USDMXN |   | 0 |   |   |   |
| 0 |   | 2026-07-14 |   | USDJPY |   | 0 |   |   |   |
| 0 |   | 2026-07-14 |   |   |   | 0 |   |   |   |
| 0 |   | 2026-07-14 |   |   |   | 0 |   |   |   |
| 0 |   | 2026-07-15 |   | EURUSD |   | 0 |   |   |   |
| 0 |   | 2026-07-15 |   | GBPUSD |   | 0 |   |   |   |
| 0 |   | 2026-07-15 |   | USDCAD |   | 0 |   |   |   |
| 1 |   | 2026-07-15 | BFX-043340 +10,928; BFX-043344 -10,242; BFX-044028 +9,024; BFX-044127 -6,473; BFX-042083 +5,826 | USDMXN | 9061.88 | 1 | Halyard's closing MTMs on the five USDMXN options (BFX-042083, 043340, 043344, 044028, 044127) match ours to the cent when we use Tuesday's vols. Likely cause: Wednesday's vols did not reach Halyard (1M rose from 10.02% to 12.27%). That left out a \$9,062 loss, so reported P&amp;L is too high by … |   | 5 trades differ from Halyard at the close; 5 of them match Halyard if we use the opening vols |
| 1 |   | 2026-07-15 |   | USDJPY |   | 0 |   |   |   |
| 1 |   | 2026-07-15 |   |   |   | 0 |   |   |   |
| 1 |   | 2026-07-15 |   |   |   | 0 |   |   |   |
| 1 |   | 2026-07-16 |   | EURUSD |   | 0 |   |   |   |
| 1 |   | 2026-07-16 |   | GBPUSD |   | 0 |   |   |   |
| 1 |   | 2026-07-16 |   | USDCAD |   | 0 |   |   |   |
| 2 |   | 2026-07-16 | BFX-043340 -10,928; BFX-043344 +10,243; BFX-044028 -9,024; BFX-044127 +6,473; BFX-042083 -5,826 | USDMXN | -9061.84 | 1 | Wednesday's difference reversing on the same five options (BFX-042083, 043340, 043344, 044028, 044127). Halyard's Thursday MTMs agree with Thursday's vols, so Thursday's reported P&amp;L takes the \$9,062 loss that belonged to Wednesday. Reported was \$11,821; the explained figure, \$20,882, is … |   | 5 trades carried a difference in from the opening close |
| 2 |   | 2026-07-16 |   | USDJPY |   | 0 |   |   |   |
| 2 |   | 2026-07-16 |   |   |   | 0 |   |   |   |
| 2 |   | 2026-07-16 |   |   |   | 0 |   |   |   |
| 2 |   | 2026-07-17 |   | EURUSD |   | 0 |   |   |   |
| 2 |   | 2026-07-17 |   | GBPUSD |   | 0 |   |   |   |
| 2 |   | 2026-07-17 |   | USDCAD |   | 0 |   |   |   |
| 2 |   | 2026-07-17 |   | USDMXN |   | 0 |   |   |   |
| 2 |   | 2026-07-17 |   | USDJPY |   | 0 |   |   |   |
| 2 |   | 2026-07-17 |   |   |   | 0 |   |   |   |

… (1 more rows in the original file)

**Sheet: Run\_Steps**

| Morning run |   |
|---|---|
| 1 | Open the Halyard trade export CSV in Excel. Copy the whole sheet. On the Trades tab, select all, press Delete, then paste at cell A1. |
| 2 | Do the same with the Halyard MTM and cash export on the MTM tab. |
| 3 | Open the market closes workbook. Copy each of its five sheets onto the tab with the same name (Spot, FwdPoints, USD\_Zero, ATM\_Vol, NYCut\_Fix), clearing the tab first. |
| 4 | To tie to the Product Control sheet, paste it on PC\_Sheet at cell A1. The column heading must read like "Mon 07/27". If there is no sheet for the week, clear the tab; the tie shows "n/a" and does not fail. |
| 5 | On the Report tab, pick the date in cell C4. |
| 6 | If Checks shows a failure, open the Checks tab. It says what to fix. |
| 7 | For each flagged pair, pick the date and pair on Trade\_View to see the trades. Type one line on the Comments tab: date, pair, the trades and the likely cause. It appears on the Report tab. |
| 8 | Save under a new file name. The Report, Week and day tabs always show the week of the date in C4. |
| What the files need to cover |   |
|   | The MTM and market files must go back to the last close before the week starts, for example Friday July 24 for the week of July 27. With only two closes pasted, the report date still works but the week total covers that one day. |
|   | The trade export must be taken after the day's events are posted. A later export is fine for an earlier date: trades are placed by trade date and event date, not by today's status. |
|   | The workbook holds 200 trades. The export of July 17 has 51. |
| How the method note was read where it is silent |   |
|   | A trade dealt and settled or closed on the same day: event cash plus premium goes to New and closed deals. |
|   | Beyond the 1Y pillar: points continue along the 9M to 1Y line, zero rate and vol are held flat. No trade in the week of July 13 needed this. |
|   | Every bucket is rounded to the cent for each trade, so trades add to pairs, pairs to the day, and days to the week. |
|   | The weekly flag column counts the days a pair was flagged. The total row is not flagged, because the tolerance is per pair. |
|   | Sheets with formulas are protected without a password (Review, Unprotect Sheet). There are no macros and no links to other files. |

**Sheet: Mon**

| Mon 07/13/2026: P&amp;L explain and trade detail |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Closing date |   | 2026-07-13 | Opening close | 2026-07-10 |   | Data? | 1 |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   | Pair | Reported P&amp;L | New and closed deals | Time | Spot delta | Spot gamma | Rates | Vol | Explained |
|   |   |   |   |   |   |   | EURUSD | 7804.79 | 5906.66 | -51.85 | 1835.6 | 5.69 | -12.82 | 121.5 | 7804.78 |
|   |   |   |   |   |   |   | GBPUSD | 1453.28 | 0 | 650.56 | 1117.67 | -75.61 | -30.25 | -209.1 | 1453.27 |
|   |   |   |   |   |   |   | USDCAD | 2834.82 | 0 | 437.96 | 2572.3 | -29.18 | -47.16 | -99.09 | 2834.83 |
|   |   |   |   |   |   |   | USDMXN | 12788.4 | 0 | 841.02 | 13196 | -142.63 | 123.75 | -1229.68 | 12788.4 |
|   |   |   |   |   |   |   | USDJPY | 2307.14 | 0 | 50.95 | 2280.29 | -7.96 | -16.14 | 0 | 2307.14 |
|   |   |   |   |   |   |   | Total | 27188.5 | 5906.66 | 1928.64 | 21001.8 | -249.69 | 17.38 | -1416.37 | 27188.5 |
| Trade detail |   | Every trade in the export, in export order. P&amp;L columns are blank when the trade is not in the book that day. Workings start at column U. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # | TradeID | State on the day | Book | Client or bank | Product | Side | Pair | Reported P&amp;L | New and closed deals | Time | Spot delta | Spot gamma | Rates | Vol | Explained |
| 1 | BFX-041221 | Settled | CLIENT | Sawatch Outdoor Supply | FWD | SELL | EURUSD | 1758.09 | 0 | 8.09 | 1750 | 0 | 0 | 0 | 1758.09 |
| 2 | BFX-041228 | Settled | HEDGE | Banque Valmont | FWD | BUY | EURUSD | -1755.78 | 0 | -5.78 | -1750 | 0 | 0 | 0 | -1755.78 |
| 3 | BFX-041728 | Open | CLIENT | Peralta Produce Importers | FWD | BUY | USDMXN | 5026.6 | 0 | -138.95 | 5182.4 | -16.86 | 0 | 0 | 5026.59 |
| 4 | BFX-041734 | Open | HEDGE | Banco Cordero | FWD | SELL | USDMXN | -4487.57 | 0 | 124.53 | -4627.14 | 15.05 | 0 | 0 | -4487.56 |
| 5 | BFX-041843 | Open | CLIENT | Granite Peak Instruments | FWD | SELL | GBPUSD | 1674.61 | 0 | 1.45 | 1673.33 | 0 | -0.18 | 0 | 1674.6 |
| 6 | BFX-041963 | Open | CLIENT | Alameda Tile &amp; Stone | FWD | BUY | USDJPY | 4228.56 | 0 | 89.33 | 4176.66 | -14.57 | -22.86 | 0 | 4228.56 |
| 7 | BFX-042083 | Open | CLIENT | Cordillera Auto Parts | PUT | SELL | USDMXN | 3186.88 | 0 | 1001.08 | 2795.09 | -125.69 | 15.98 | -499.57 | 3186.89 |
| 8 | BFX-042203 | Open | CLIENT | Bergstrom Dental Implants | FWD | SELL | EURUSD | 1222.26 | 0 | 48.58 | 1173.9 | 0 | -0.22 | 0 | 1222.26 |
| 9 | BFX-042325 | Open | CLIENT | Ibarra Foodservice | FWD | BUY | USDMXN | 7477.92 | 0 | -209.99 | 7674.44 | -24.86 | 38.34 | 0 | 7477.93 |
| 10 | BFX-042451 | Open | CLIENT | Tincup Cycle Works | FWD | SELL | GBPUSD | 3882.51 | 0 | 1.82 | 3897.23 | 0 | -16.53 | 0 | 3882.52 |
| 11 | BFX-042458 | Open | HEDGE | Harcourt Lyle Bank | FWD | BUY | GBPUSD | -4814.85 | 0 | 2.7 | -4837.94 | 0 | 20.39 | 0 | -4814.85 |
| 12 | BFX-042701 | Open | CLIENT | Kiowa Machine Tool | CALL | SELL | GBPUSD | 3041.46 | 0 | 1380.88 | 1910.73 | -198.83 | -0.16 | -51.16 | 3041.46 |
| 13 | BFX-042702 | Open | HEDGE | First Tidewater Bank NA | CALL | BUY | GBPUSD | -2281.1 | 0 | -1035.66 | -1433.05 | 149.12 | 0.12 | 38.37 | -2281.1 |
| 14 | BFX-042807 | Open | CLIENT | High Plains Seed Co-op | FWD | SELL | USDCAD | -2364.29 | 0 | -60.5 | -2306.83 | 3.03 | 0 | 0 | -2364.3 |
| 15 | BFX-042811 | Open | HEDGE | First Tidewater Bank NA | FWD | BUY | USDCAD | 1974.21 | 0 | 54.39 | 1922.36 | -2.53 | 0 | 0 | 1974.22 |
| 16 | BFX-042835 | Open | CLIENT | Wynkoop Medical Devices | CALL | SELL | EURUSD | 440.66 | 0 | 394.27 | 67.89 | -14.12 | 0 | -7.38 | 440.66 |
| 17 | BFX-042859 | Open | CLIENT | Eldora Lift Systems | FWD | BUY | USDJPY | 5450.36 | 0 | 93.66 | 5430.9 | -19.01 | -55.18 | 0 | 5450.37 |
| 18 | BFX-042860 | Open | HEDGE | First Tidewater Bank NA | FWD | SELL | USDJPY | -6814.93 | 0 | -119.16 | -6788.62 | 23.76 | 69.08 | 0 | -6814.94 |
| 19 | BFX-042971 | Open | CLIENT | Wynkoop Medical Devices | FWD | SELL | EURUSD | 3013.84 | 0 | 103.99 | 2917.25 | 0 | -7.4 | 0 | 3013.84 |
| 20 | BFX-042980 | Open | HEDGE | Harcourt Lyle Bank | FWD | BUY | EURUSD | -3588.65 | 0 | -124.59 | -3472.92 | 0 | 8.85 | 0 | -3588.66 |
| 21 | BFX-043106 | Open | CLIENT | Peralta Produce Importers | FWD | BUY | USDMXN | 9749.82 | 0 | -269.23 | 9968.52 | -32.21 | 82.73 | 0 | 9749.81 |
| 22 | BFX-043124 | Open | HEDGE | Banco Cordero | FWD | SELL | USDMXN | -14170.7 | 0 | 402.98 | -14499.7 | 46.85 | -120.88 | 0 | -14170.7 |
| 23 | BFX-043233 | Open | CLIENT | High Plains Seed Co-op | FWD | SELL | USDCAD | -3508.79 | 0 | -77.75 | -3454.39 | 4.55 | 18.8 | 0 | -3508.79 |
| 24 | BFX-043254 | Open | HEDGE | Harcourt Lyle Bank | FWD | BUY | USDCAD | 2927.38 | 0 | 68.32 | 2878.66 | -3.79 | -15.81 | 0 | 2927.38 |
| 25 | BFX-043340 | Open | CLIENT | Peralta Produce Importers | PUT | SELL | USDMXN | 4498.94 | 0 | 1298.72 | 4339.07 | -137.46 | 41.57 | -1042.95 | 4498.95 |
| 26 | BFX-043344 | Open | CLIENT | Peralta Produce Importers | CALL | BUY | USDMXN | 1904.79 | 0 | -1069.82 | 2078.87 | 82.31 | 22.22 | 791.22 | 1904.8 |
| 27 | BFX-043367 | Open | CLIENT | Kiowa Machine Tool | FWD | BUY | GBPUSD | -2373.37 | 0 | 0.62 | -2407.7 | 0 | 33.71 | 0 | -2373.37 |
| 28 | BFX-043472 | Open | CLIENT | Sawatch Outdoor Supply | FWD | SELL | EURUSD | 2277.05 | 0 | 75.21 | 2212.22 | 0 | -10.38 | 0 | 2277.05 |
| 29 | BFX-043498 | Open | CLIENT | Alameda Tile &amp; Stone | FWD | BUY | USDJPY | 2177.83 | 0 | 39.63 | 2174.9 | -7.63 | -29.07 | 0 | 2177.83 |
| 30 | BFX-043620 | Open | CLIENT | Tincup Cycle Works | CALL | SELL | EURUSD | 1046.75 | 0 | 334.32 | 788.73 | -11.09 | -3.06 | -62.15 | 1046.75 |
| 31 | BFX-043623 | Open | CLIENT | Tincup Cycle Works | PUT | BUY | EURUSD | 243.16 | 0 | -237.28 | 422.28 | 8.95 | -2.09 | 51.29 | 243.15 |
| 32 | BFX-043743 | Open | CLIENT | Granite Peak Instruments | PUT | SELL | GBPUSD | -531.67 | 0 | 295.06 | -609.79 | -25.9 | 5.27 | -196.31 | -531.67 |
| 33 | BFX-043769 | Open | CLIENT | Granite Peak Instruments | FWD | BUY | EURUSD | -1406.26 | 0 | -47.22 | -1360.68 | 0 | 1.63 | 0 | -1406.27 |
| 34 | BFX-043857 | Open | CLIENT | Cordillera Auto Parts | FWD | BUY | USDMXN | 6408.82 | 0 | -172.69 | 6489.78 | -20.84 | 112.56 | 0 | 6408.81 |
| 35 | BFX-043877 | Open | HEDGE | Banque Valmont | CALL | BUY | EURUSD | -1714.38 | 0 | -622.68 | -1256.4 | 21.95 | 3.01 | 139.74 | -1714.38 |
| 36 | BFX-043895 | Open | CLIENT | Eldora Lift Systems | FWD | BUY | USDCAD | 1673.82 | 0 | 36.29 | 1674.22 | -2.21 | -34.47 | 0 | 1673.83 |
| 37 | BFX-043982 | Open | CLIENT | High Plains Seed Co-op | PUT | SELL | USDCAD | 1461.45 | 0 | 398.5 | 1204.78 | -27.37 | -15.37 | -99.09 | 1461.45 |
| 38 | BFX-044006 | Open | CLIENT | Tincup Cycle Works | FWD | SELL | GBPUSD | 2855.69 | 0 | 3.69 | 2924.86 | 0 | -72.87 | 0 | 2855.68 |
| 39 | BFX-044028 | Open | CLIENT | Ibarra Foodservice | PUT | SELL | USDMXN | 3754.73 | 0 | 794.62 | 4012.37 | -91.42 | 72.62 | -1033.46 | 3754.73 |
| 40 | BFX-044105 | Open | HEDGE | Banque Valmont | FWD | SELL | USDMXN | -7020.81 | 0 | 192.08 | -7112.09 | 22.84 | -123.63 | 0 | -7020.8 |
| 41 | BFX-044127 | Open | HEDGE | Banco Cordero | PUT | BUY | USDMXN | -3540.98 | 0 | -1112.31 | -3105.66 | 139.66 | -17.76 | 555.08 | -3540.99 |
| 42 | BFX-044145 | Open | CLIENT | Eldora Lift Systems | FWD | SELL | EURUSD | 4577.89 | 0 | 135.97 | 4463.28 | 0 | -21.35 | 0 | 4577.9 |
| 43 | BFX-044165 | Open | HEDGE | Banque Valmont | FWD | BUY | EURUSD | -4216.5 | 0 | -114.73 | -4119.95 | 0 | 18.19 | 0 | -4216.49 |
| 44 | BFX-044254 | Open | CLIENT | Kiowa Machine Tool | FWD | BUY | USDCAD | 671.04 | 0 | 18.71 | 653.5 | -0.86 | -0.31 | 0 | 671.04 |
| 45 | BFX-044397 | Open | CLIENT | Granite Peak Instruments | FWD | SELL | USDJPY | -2734.68 | 0 | -52.51 | -2713.55 | 9.49 | 21.89 | 0 | -2734.68 |
| 46 | BFX-044490 | New | CLIENT | Bergstrom Dental Implants | FWD | SELL | EURUSD | 5906.66 | 5906.66 | 0 | 0 | 0 | 0 | 0 | 5906.66 |
| 47 | BFX-044510 | Not yet dealt | HEDGE | Harcourt Lyle Bank | FWD | BUY | EURUSD |   |   |   |   |   |   |   |   |
| 48 | BFX-044533 | Not yet dealt | CLIENT | Ibarra Foodservice | FWD | BUY | USDMXN |   |   |   |   |   |   |   |   |
| 49 | BFX-044552 | Not yet dealt | HEDGE | Banco Cordero | PUT | BUY | USDMXN |   |   |   |   |   |   |   |   |

… (153 more rows and more columns in the original file)

**Sheet: Tue**

| Tue 07/14/2026: P&amp;L explain and trade detail |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Closing date |   | 2026-07-14 | Opening close | 2026-07-13 |   | Data? | 1 |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   | Pair | Reported P&amp;L | New and closed deals | Time | Spot delta | Spot gamma | Rates | Vol | Explained |
|   |   |   |   |   |   |   | EURUSD | -13441.9 | -1799.5 | -6.84 | -11465.3 | 103.76 | 163.3 | -437.34 | -13441.9 |
|   |   |   |   |   |   |   | GBPUSD | -2099.58 | 0 | 295.86 | -2233.84 | -461.7 | 24.44 | 275.64 | -2099.6 |
|   |   |   |   |   |   |   | USDCAD | -3709.66 | 0 | 194.39 | -4329.01 | -86.24 | 119.02 | 392.17 | -3709.67 |
|   |   |   |   |   |   |   | USDMXN | -18884.9 | 0 | 41.79 | -19943.9 | -331.27 | -58.02 | 1406.48 | -18884.9 |
|   |   |   |   |   |   |   | USDJPY | -1818.65 | 0 | 49.09 | -1886.98 | -5.49 | 24.72 | 0 | -1818.66 |
|   |   |   |   |   |   |   | Total | -39954.8 | -1799.5 | 574.29 | -39859 | -780.94 | 273.46 | 1636.95 | -39954.7 |
| Trade detail |   | Every trade in the export, in export order. P&amp;L columns are blank when the trade is not in the book that day. Workings start at column U. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # | TradeID | State on the day | Book | Client or bank | Product | Side | Pair | Reported P&amp;L | New and closed deals | Time | Spot delta | Spot gamma | Rates | Vol | Explained |
| 1 | BFX-041221 | Left the book | CLIENT | Sawatch Outdoor Supply | FWD | SELL | EURUSD |   |   |   |   |   |   |   |   |
| 2 | BFX-041228 | Left the book | HEDGE | Banque Valmont | FWD | BUY | EURUSD |   |   |   |   |   |   |   |   |
| 3 | BFX-041728 | Open | CLIENT | Peralta Produce Importers | FWD | BUY | USDMXN | -7964.76 | 0 | 0.49 | -7925.38 | -39.86 | 0 | 0 | -7964.75 |
| 4 | BFX-041734 | Open | HEDGE | Banco Cordero | FWD | SELL | USDMXN | 7111.55 | 0 | -0.28 | 7076.24 | 35.59 | 0 | 0 | 7111.55 |
| 5 | BFX-041843 | Open | CLIENT | Granite Peak Instruments | FWD | SELL | GBPUSD | -3842.08 | 0 | 0.86 | -3842.85 | 0 | -0.09 | 0 | -3842.08 |
| 6 | BFX-041963 | Open | CLIENT | Alameda Tile &amp; Stone | FWD | BUY | USDJPY | -3340.75 | 0 | 88.51 | -3456.26 | -10.07 | 37.06 | 0 | -3340.76 |
| 7 | BFX-042083 | Open | CLIENT | Cordillera Auto Parts | PUT | SELL | USDMXN | -3140.52 | 0 | 278.77 | -3936.43 | -294.29 | -12.58 | 824.01 | -3140.52 |
| 8 | BFX-042203 | Open | CLIENT | Bergstrom Dental Implants | FWD | SELL | EURUSD | -3896.16 | 0 | 45.74 | -3941.33 | 0 | -0.58 | 0 | -3896.17 |
| 9 | BFX-042325 | Open | CLIENT | Ibarra Foodservice | FWD | BUY | USDMXN | -12031.3 | 0 | -206.15 | -11738.3 | -58.8 | -28.01 | 0 | -12031.3 |
| 10 | BFX-042451 | Open | CLIENT | Tincup Cycle Works | FWD | SELL | GBPUSD | -8934.01 | 0 | 4.43 | -8950.01 | 0 | 11.56 | 0 | -8934.02 |
| 11 | BFX-042458 | Open | HEDGE | Harcourt Lyle Bank | FWD | BUY | GBPUSD | 11092.5 | 0 | -3.85 | 11110.4 | 0 | -14.03 | 0 | 11092.5 |
| 12 | BFX-042701 | Open | CLIENT | Kiowa Machine Tool | CALL | SELL | GBPUSD | -4077.83 | 0 | 770.6 | -3565.33 | -1303.21 | -0.14 | 20.23 | -4077.85 |
| 13 | BFX-042702 | Open | HEDGE | First Tidewater Bank NA | CALL | BUY | GBPUSD | 3058.38 | 0 | -577.95 | 2674 | 977.41 | 0.1 | -15.17 | 3058.39 |
| 14 | BFX-042807 | Settled | CLIENT | High Plains Seed Co-op | FWD | SELL | USDCAD | 3973.2 | 0 | 1.39 | 3962.83 | 8.98 | 0 | 0 | 3973.2 |
| 15 | BFX-042811 | Settled | HEDGE | First Tidewater Bank NA | FWD | BUY | USDCAD | -3309.67 | 0 | 0.17 | -3302.36 | -7.49 | 0 | 0 | -3309.68 |
| 16 | BFX-042835 | Open | CLIENT | Wynkoop Medical Devices | CALL | SELL | EURUSD | -104.93 | 0 | 56.97 | -69.58 | -119.52 | -0.06 | 27.26 | -104.93 |
| 17 | BFX-042859 | Open | CLIENT | Eldora Lift Systems | FWD | BUY | USDJPY | -4280 | 0 | 98 | -4494.23 | -13.14 | 129.36 | 0 | -4280.01 |
| 18 | BFX-042860 | Open | HEDGE | First Tidewater Bank NA | FWD | SELL | USDJPY | 5348.86 | 0 | -123.2 | 5617.79 | 16.43 | -162.15 | 0 | 5348.87 |
| 19 | BFX-042971 | Open | CLIENT | Wynkoop Medical Devices | FWD | SELL | EURUSD | -9638.27 | 0 | 103.75 | -9794.44 | 0 | 52.42 | 0 | -9638.27 |
| 20 | BFX-042980 | Open | HEDGE | Harcourt Lyle Bank | FWD | BUY | EURUSD | 11473.7 | 0 | -123.78 | 11660 | 0 | -62.53 | 0 | 11473.7 |
| 21 | BFX-043106 | Open | CLIENT | Peralta Produce Importers | FWD | BUY | USDMXN | -15625.7 | 0 | -264.95 | -15247 | -76.18 | -37.58 | 0 | -15625.7 |
| 22 | BFX-043124 | Open | HEDGE | Banco Cordero | FWD | SELL | USDMXN | 22733.8 | 0 | 389.19 | 22177.4 | 110.8 | 56.45 | 0 | 22733.8 |
| 23 | BFX-043233 | Open | CLIENT | High Plains Seed Co-op | FWD | SELL | USDCAD | 5805.53 | 0 | -85.19 | 5933.78 | 13.48 | -56.55 | 0 | 5805.52 |
| 24 | BFX-043254 | Open | HEDGE | Harcourt Lyle Bank | FWD | BUY | USDCAD | -4836.36 | 0 | 72.17 | -4944.81 | -11.23 | 47.51 | 0 | -4836.36 |
| 25 | BFX-043340 | Open | CLIENT | Peralta Produce Importers | PUT | SELL | USDMXN | -5017.07 | 0 | 360.54 | -6284.17 | -321.72 | -17.41 | 1245.67 | -5017.09 |
| 26 | BFX-043344 | Open | CLIENT | Peralta Produce Importers | CALL | BUY | USDMXN | -4558.58 | 0 | -421.49 | -3480.15 | 195.62 | -5.11 | -847.44 | -4558.57 |
| 27 | BFX-043367 | Open | CLIENT | Kiowa Machine Tool | FWD | BUY | GBPUSD | 5495.21 | 0 | -3.53 | 5529.23 | 0 | -30.49 | 0 | 5495.21 |
| 28 | BFX-043472 | Open | CLIENT | Sawatch Outdoor Supply | FWD | SELL | EURUSD | -7276.11 | 0 | 73.25 | -7427.29 | 0 | 77.93 | 0 | -7276.11 |
| 29 | BFX-043498 | Open | CLIENT | Alameda Tile &amp; Stone | FWD | BUY | USDJPY | -1695.24 | 0 | 39.95 | -1799.79 | -5.27 | 69.86 | 0 | -1695.25 |
| 30 | BFX-043620 | Open | CLIENT | Tincup Cycle Works | CALL | SELL | EURUSD | -2223.38 | 0 | 128.34 | -2570.9 | -125.29 | 24.19 | 320.28 | -2223.38 |
| 31 | BFX-043623 | Open | CLIENT | Tincup Cycle Works | PUT | BUY | EURUSD | -1679.04 | 0 | -71.58 | -1477.8 | 100.73 | 12.1 | -242.48 | -1679.03 |
| 32 | BFX-043743 | Open | CLIENT | Granite Peak Instruments | PUT | SELL | GBPUSD | 1759.3 | 0 | 100.64 | 1527.54 | -135.9 | -3.55 | 270.58 | 1759.31 |
| 33 | BFX-043769 | Open | CLIENT | Granite Peak Instruments | FWD | BUY | EURUSD | 4515.99 | 0 | -49.98 | 4568.41 | 0 | -2.43 | 0 | 4516 |
| 34 | BFX-043857 | Open | CLIENT | Cordillera Auto Parts | FWD | BUY | USDMXN | -10185.9 | 0 | -174.01 | -9925.87 | -49.28 | -36.68 | 0 | -10185.8 |
| 35 | BFX-043877 | Open | HEDGE | Banque Valmont | CALL | BUY | EURUSD | 3510.19 | 0 | -235.46 | 4064.96 | 247.84 | -24.74 | -542.4 | 3510.2 |
| 36 | BFX-043895 | Open | CLIENT | Eldora Lift Systems | FWD | BUY | USDCAD | -2758 | 0 | 37.36 | -2875.95 | -6.55 | 87.13 | 0 | -2758.01 |
| 37 | BFX-043982 | Open | CLIENT | High Plains Seed Co-op | PUT | SELL | USDCAD | -1478.17 | 0 | 149.84 | -1979.95 | -80.89 | 40.67 | 392.17 | -1478.16 |
| 38 | BFX-044006 | Open | CLIENT | Tincup Cycle Works | FWD | SELL | GBPUSD | -6651.03 | 0 | 4.66 | -6716.78 | 0 | 61.08 | 0 | -6651.04 |
| 39 | BFX-044028 | Open | CLIENT | Ibarra Foodservice | PUT | SELL | USDMXN | -4860.59 | 0 | 197.77 | -5911.72 | -214.15 | -32.29 | 1099.81 | -4860.58 |
| 40 | BFX-044105 | Open | HEDGE | Banque Valmont | FWD | SELL | USDMXN | 11164.5 | 0 | 191.65 | 10877.7 | 54.01 | 41.21 | 0 | 11164.5 |
| 41 | BFX-044127 | Open | HEDGE | Banco Cordero | PUT | BUY | USDMXN | 3489.47 | 0 | -309.74 | 4373.81 | 326.99 | 13.98 | -915.57 | 3489.47 |
| 42 | BFX-044145 | Open | CLIENT | Eldora Lift Systems | FWD | SELL | EURUSD | -14644.9 | 0 | 132.29 | -14984.7 | 0 | 207.53 | 0 | -14644.9 |
| 43 | BFX-044165 | Open | HEDGE | Banque Valmont | FWD | BUY | EURUSD | 13527.3 | 0 | -118.51 | 13832 | 0 | -186.24 | 0 | 13527.3 |
| 44 | BFX-044254 | Open | CLIENT | Kiowa Machine Tool | FWD | BUY | USDCAD | -1106.19 | 0 | 18.65 | -1122.55 | -2.54 | 0.26 | 0 | -1106.18 |
| 45 | BFX-044397 | Open | CLIENT | Granite Peak Instruments | FWD | SELL | USDJPY | 2148.48 | 0 | -54.17 | 2245.51 | 6.56 | -49.41 | 0 | 2148.49 |
| 46 | BFX-044490 | Open | CLIENT | Bergstrom Dental Implants | FWD | SELL | EURUSD | -5206.86 | 0 | 52.13 | -5324.7 | 0 | 65.71 | 0 | -5206.86 |
| 47 | BFX-044510 | New | HEDGE | Harcourt Lyle Bank | FWD | BUY | EURUSD | -1799.5 | -1799.5 | 0 | 0 | 0 | 0 | 0 | -1799.5 |
| 48 | BFX-044533 | Not yet dealt | CLIENT | Ibarra Foodservice | FWD | BUY | USDMXN |   |   |   |   |   |   |   |   |
| 49 | BFX-044552 | Not yet dealt | HEDGE | Banco Cordero | PUT | BUY | USDMXN |   |   |   |   |   |   |   |   |

… (153 more rows and more columns in the original file)

**Sheet: Wed**

| Wed 07/15/2026: P&amp;L explain and trade detail |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Closing date |   | 2026-07-15 | Opening close | 2026-07-14 |   | Data? | 1 |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   | Pair | Reported P&amp;L | New and closed deals | Time | Spot delta | Spot gamma | Rates | Vol | Explained |
|   |   |   |   |   |   |   | EURUSD | 993.68 | 0 | 0.77 | 1235.89 | 5.59 | -35.09 | -213.49 | 993.67 |
|   |   |   |   |   |   |   | GBPUSD | 730.27 | 0 | 122.47 | 497.18 | -6.57 | -0.65 | 117.85 | 730.28 |
|   |   |   |   |   |   |   | USDCAD | -2714.56 | 0 | 198.51 | -2661.51 | -24.21 | -68.72 | -158.63 | -2714.56 |
|   |   |   |   |   |   |   | USDMXN | 67212.4 | 6891.29 | 64.4 | 62280.1 | -3021.73 | 998.29 | -9061.87 | 58150.5 |
|   |   |   |   |   |   |   | USDJPY | -2659.75 | 0 | 46.75 | -2699.12 | -11.23 | 3.86 | 0 | -2659.74 |
|   |   |   |   |   |   |   | Total | 63562 | 6891.29 | 432.9 | 58652.5 | -3058.15 | 897.69 | -9316.14 | 54500.1 |
| Trade detail |   | Every trade in the export, in export order. P&amp;L columns are blank when the trade is not in the book that day. Workings start at column U. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # | TradeID | State on the day | Book | Client or bank | Product | Side | Pair | Reported P&amp;L | New and closed deals | Time | Spot delta | Spot gamma | Rates | Vol | Explained |
| 1 | BFX-041221 | Left the book | CLIENT | Sawatch Outdoor Supply | FWD | SELL | EURUSD |   |   |   |   |   |   |   |   |
| 2 | BFX-041228 | Left the book | HEDGE | Banque Valmont | FWD | BUY | EURUSD |   |   |   |   |   |   |   |   |
| 3 | BFX-041728 | Settled | CLIENT | Peralta Produce Importers | FWD | BUY | USDMXN | 23968.2 | 0 | -0.3 | 24335 | -366.51 | 0 | 0 | 23968.2 |
| 4 | BFX-041734 | Settled | HEDGE | Banco Cordero | FWD | SELL | USDMXN | -21400 | 0 | 0.43 | -21727.7 | 327.24 | 0 | 0 | -21400 |
| 5 | BFX-041843 | Open | CLIENT | Granite Peak Instruments | FWD | SELL | GBPUSD | 868.39 | 0 | 0.56 | 867.83 | 0 | 0 | 0 | 868.39 |
| 6 | BFX-041963 | Open | CLIENT | Alameda Tile &amp; Stone | FWD | BUY | USDJPY | -4869.55 | 0 | 87.75 | -4943.8 | -20.57 | 7.06 | 0 | -4869.56 |
| 7 | BFX-042083 | Open | CLIENT | Cordillera Auto Parts | PUT | SELL | USDMXN | 11307.9 | 0 | 285.89 | 13635 | -2705.38 | 92.45 | -5825.86 | 5482.06 |
| 8 | BFX-042203 | Open | CLIENT | Bergstrom Dental Implants | FWD | SELL | EURUSD | 1220.1 | 0 | 45.15 | 1174.13 | 0 | 0.82 | 0 | 1220.1 |
| 9 | BFX-042325 | Open | CLIENT | Ibarra Foodservice | FWD | BUY | USDMXN | 35603.3 | 0 | -209.11 | 36049 | -540.83 | 304.28 | 0 | 35603.3 |
| 10 | BFX-042451 | Open | CLIENT | Tincup Cycle Works | FWD | SELL | GBPUSD | 2017.52 | 0 | 2.97 | 2021.21 | 0 | -6.65 | 0 | 2017.53 |
| 11 | BFX-042458 | Open | HEDGE | Harcourt Lyle Bank | FWD | BUY | GBPUSD | -2502.99 | 0 | -2.04 | -2509.08 | 0 | 8.13 | 0 | -2502.99 |
| 12 | BFX-042701 | Exercised | CLIENT | Kiowa Machine Tool | CALL | SELL | GBPUSD | 617.25 | 0 | 117.25 | 500 | 0 | 0 | 0 | 617.25 |
| 13 | BFX-042702 | Exercised | HEDGE | First Tidewater Bank NA | CALL | BUY | GBPUSD | -462.94 | 0 | -87.94 | -375 | 0 | 0 | 0 | -462.94 |
| 14 | BFX-042807 | Left the book | CLIENT | High Plains Seed Co-op | FWD | SELL | USDCAD |   |   |   |   |   |   |   |   |
| 15 | BFX-042811 | Left the book | HEDGE | First Tidewater Bank NA | FWD | BUY | USDCAD |   |   |   |   |   |   |   |   |
| 16 | BFX-042835 | Open | CLIENT | Wynkoop Medical Devices | CALL | SELL | EURUSD | 168.33 | 0 | 132.91 | 46.6 | -14.32 | 0.01 | 3.14 | 168.34 |
| 17 | BFX-042859 | Open | CLIENT | Eldora Lift Systems | FWD | BUY | USDJPY | -6369 | 0 | 106.09 | -6428.27 | -26.84 | -19.97 | 0 | -6368.99 |
| 18 | BFX-042860 | Open | HEDGE | First Tidewater Bank NA | FWD | SELL | USDJPY | 7960.74 | 0 | -133.3 | 8035.34 | 33.55 | 25.15 | 0 | 7960.74 |
| 19 | BFX-042971 | Open | CLIENT | Wynkoop Medical Devices | FWD | SELL | EURUSD | 3000.72 | 0 | 101.16 | 2917.91 | 0 | -18.35 | 0 | 3000.72 |
| 20 | BFX-042980 | Open | HEDGE | Harcourt Lyle Bank | FWD | BUY | EURUSD | -3572.5 | 0 | -120.7 | -3473.7 | 0 | 21.89 | 0 | -3572.51 |
| 21 | BFX-043106 | Open | CLIENT | Peralta Produce Importers | FWD | BUY | USDMXN | 46571.8 | 0 | -269.53 | 46824.1 | -700.68 | 717.91 | 0 | 46571.8 |
| 22 | BFX-043124 | Open | HEDGE | Banco Cordero | FWD | SELL | USDMXN | -67737.7 | 0 | 395.81 | -68107.8 | 1019.17 | -1044.9 | 0 | -67737.7 |
| 23 | BFX-043233 | Open | CLIENT | High Plains Seed Co-op | FWD | SELL | USDCAD | 3018.59 | 0 | -87.5 | 3076.58 | 3.61 | 25.91 | 0 | 3018.6 |
| 24 | BFX-043254 | Open | HEDGE | Harcourt Lyle Bank | FWD | BUY | USDCAD | -2514.45 | 0 | 74.09 | -2563.82 | -3.01 | -21.71 | 0 | -2514.45 |
| 25 | BFX-043340 | Open | CLIENT | Peralta Produce Importers | PUT | SELL | USDMXN | 18617.8 | 0 | 307.45 | 20987.5 | -2979.45 | 302.32 | -10927.5 | 7690.29 |
| 26 | BFX-043344 | Open | CLIENT | Peralta Produce Importers | CALL | BUY | USDMXN | 10881.7 | 0 | -341.98 | 9108.12 | 1858.04 | 257.54 | 10242.5 | 21124.2 |
| 27 | BFX-043367 | Open | CLIENT | Kiowa Machine Tool | FWD | BUY | GBPUSD | -1238.38 | 0 | -2.42 | -1248.73 | 0 | 12.77 | 0 | -1238.38 |
| 28 | BFX-043472 | Open | CLIENT | Sawatch Outdoor Supply | FWD | SELL | EURUSD | 2255.11 | 0 | 72.04 | 2212.78 | 0 | -29.72 | 0 | 2255.1 |
| 29 | BFX-043498 | Open | CLIENT | Alameda Tile &amp; Stone | FWD | BUY | USDJPY | -2556.98 | 0 | 39.52 | -2574.28 | -10.77 | -11.44 | 0 | -2556.97 |
| 30 | BFX-043620 | Open | CLIENT | Tincup Cycle Works | CALL | SELL | EURUSD | 1080.3 | 0 | 132.83 | 838.86 | -11.36 | -12.93 | 132.9 | 1080.3 |
| 31 | BFX-043623 | Open | CLIENT | Tincup Cycle Works | PUT | BUY | EURUSD | 205.73 | 0 | -68.28 | 374.4 | 8.57 | -6.64 | -102.32 | 205.73 |
| 32 | BFX-043743 | Open | CLIENT | Granite Peak Instruments | PUT | SELL | GBPUSD | -73.06 | 0 | 90.41 | -276.04 | -6.57 | 1.29 | 117.85 | -73.06 |
| 33 | BFX-043769 | Open | CLIENT | Granite Peak Instruments | FWD | BUY | EURUSD | -1411.04 | 0 | -49.31 | -1360.95 | 0 | -0.78 | 0 | -1411.04 |
| 34 | BFX-043857 | Open | CLIENT | Cordillera Auto Parts | FWD | BUY | USDMXN | 30895.2 | 0 | -176.49 | 30483 | -453.36 | 1042.08 | 0 | 30895.2 |
| 35 | BFX-043877 | Open | HEDGE | Banque Valmont | CALL | BUY | EURUSD | -1813.25 | 0 | -242.75 | -1354.76 | 22.7 | 8.77 | -247.21 | -1813.25 |
| 36 | BFX-043895 | Open | CLIENT | Eldora Lift Systems | FWD | BUY | USDCAD | -1504.72 | 0 | 36.72 | -1491.13 | -1.75 | -48.55 | 0 | -1504.71 |
| 37 | BFX-043982 | Open | CLIENT | High Plains Seed Co-op | PUT | SELL | USDCAD | -1150.06 | 0 | 156.63 | -1101.11 | -22.38 | -24.58 | -158.63 | -1150.07 |
| 38 | BFX-044006 | Open | CLIENT | Tincup Cycle Works | FWD | SELL | GBPUSD | 1504.48 | 0 | 3.68 | 1516.99 | 0 | -16.19 | 0 | 1504.48 |
| 39 | BFX-044028 | Open | CLIENT | Ibarra Foodservice | PUT | SELL | USDMXN | 18034.3 | 0 | 195.52 | 19249.9 | -1982.78 | 571.67 | -9024.16 | 9010.13 |
| 40 | BFX-044105 | Open | HEDGE | Banque Valmont | FWD | SELL | USDMXN | -33857.1 | 0 | 194.36 | -33406 | 496.83 | -1142.33 | 0 | -33857.1 |
| 41 | BFX-044127 | Open | HEDGE | Banco Cordero | PUT | BUY | USDMXN | -12564.4 | 0 | -317.65 | -15150 | 3005.98 | -102.73 | 6473.18 | -6091.18 |
| 42 | BFX-044145 | Open | CLIENT | Eldora Lift Systems | FWD | SELL | EURUSD | 4580.26 | 0 | 127.94 | 4464.55 | 0 | -12.24 | 0 | 4580.25 |
| 43 | BFX-044165 | Open | HEDGE | Banque Valmont | FWD | BUY | EURUSD | -4225.88 | 0 | -114.53 | -4121.12 | 0 | 9.77 | 0 | -4225.88 |
| 44 | BFX-044254 | Open | CLIENT | Kiowa Machine Tool | FWD | BUY | USDCAD | -563.92 | 0 | 18.57 | -582.03 | -0.68 | 0.21 | 0 | -563.93 |
| 45 | BFX-044397 | Open | CLIENT | Granite Peak Instruments | FWD | SELL | USDJPY | 3175.04 | 0 | -53.31 | 3211.89 | 13.4 | 3.06 | 0 | 3175.04 |
| 46 | BFX-044490 | Open | CLIENT | Bergstrom Dental Implants | FWD | SELL | EURUSD | 1623.6 | 0 | 51.27 | 1586.4 | 0 | -14.06 | 0 | 1623.61 |
| 47 | BFX-044510 | Open | HEDGE | Harcourt Lyle Bank | FWD | BUY | EURUSD | -2117.8 | 0 | -66.96 | -2069.21 | 0 | 18.37 | 0 | -2117.8 |
| 48 | BFX-044533 | New | CLIENT | Ibarra Foodservice | FWD | BUY | USDMXN | 6891.29 | 6891.29 | 0 | 0 | 0 | 0 | 0 | 6891.29 |
| 49 | BFX-044552 | Not yet dealt | HEDGE | Banco Cordero | PUT | BUY | USDMXN |   |   |   |   |   |   |   |   |

… (153 more rows and more columns in the original file)

**Sheet: Thu**

| Thu 07/16/2026: P&amp;L explain and trade detail |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Closing date |   | 2026-07-16 | Opening close | 2026-07-15 |   | Data? | 1 |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   | Pair | Reported P&amp;L | New and closed deals | Time | Spot delta | Spot gamma | Rates | Vol | Explained |
|   |   |   |   |   |   |   | EURUSD | 4873.74 | 0 | -45.02 | 4133.96 | 228.74 | 89.95 | 466.07 | 4873.7 |
|   |   |   |   |   |   |   | GBPUSD | 1238.83 | 0 | 81.49 | 1689.12 | -152.8 | 4.9 | -383.85 | 1238.86 |
|   |   |   |   |   |   |   | USDCAD | 5775.05 | 0 | 193.41 | 5928.23 | -115.91 | 81.89 | -312.56 | 5775.06 |
|   |   |   |   |   |   |   | USDMXN | 11820.6 | 388.4 | -1016.55 | 22904.2 | -241.14 | 569.75 | -1722.16 | 20882.5 |
|   |   |   |   |   |   |   | USDJPY | 5471.29 | 1844.32 | 183.02 | 3442.93 | -18.05 | 19.08 | 0 | 5471.3 |
|   |   |   |   |   |   |   | Total | 29179.5 | 2232.72 | -603.65 | 38098.4 | -299.16 | 765.57 | -1952.5 | 38241.4 |
| Trade detail |   | Every trade in the export, in export order. P&amp;L columns are blank when the trade is not in the book that day. Workings start at column U. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # | TradeID | State on the day | Book | Client or bank | Product | Side | Pair | Reported P&amp;L | New and closed deals | Time | Spot delta | Spot gamma | Rates | Vol | Explained |
| 1 | BFX-041221 | Left the book | CLIENT | Sawatch Outdoor Supply | FWD | SELL | EURUSD |   |   |   |   |   |   |   |   |
| 2 | BFX-041228 | Left the book | HEDGE | Banque Valmont | FWD | BUY | EURUSD |   |   |   |   |   |   |   |   |
| 3 | BFX-041728 | Left the book | CLIENT | Peralta Produce Importers | FWD | BUY | USDMXN |   |   |   |   |   |   |   |   |
| 4 | BFX-041734 | Left the book | HEDGE | Banco Cordero | FWD | SELL | USDMXN |   |   |   |   |   |   |   |   |
| 5 | BFX-041843 | Open | CLIENT | Granite Peak Instruments | FWD | SELL | GBPUSD | 4029.89 | 0 | 0.3 | 4029.6 | 0 | 0 | 0 | 4029.9 |
| 6 | BFX-041963 | Open | CLIENT | Alameda Tile &amp; Stone | FWD | BUY | USDJPY | 6620.8 | 0 | 352.58 | 6305.97 | -33.04 | -4.71 | 0 | 6620.8 |
| 7 | BFX-042083 | Open | CLIENT | Cordillera Auto Parts | PUT | SELL | USDMXN | -4005.31 | 0 | 174.22 | 3138.26 | -205.76 | 36.45 | -1322.63 | 1820.54 |
| 8 | BFX-042203 | Open | CLIENT | Bergstrom Dental Implants | FWD | SELL | EURUSD | 4080.63 | 0 | 136.18 | 3942.12 | 0 | 2.32 | 0 | 4080.62 |
| 9 | BFX-042325 | Open | CLIENT | Ibarra Foodservice | FWD | BUY | USDMXN | 10559.6 | 0 | -625.38 | 11120.8 | -52.79 | 116.94 | 0 | 10559.6 |
| 10 | BFX-042451 | Open | CLIENT | Tincup Cycle Works | FWD | SELL | GBPUSD | 9402.34 | 0 | 11.92 | 9385.02 | 0 | 5.4 | 0 | 9402.34 |
| 11 | BFX-042458 | Open | HEDGE | Harcourt Lyle Bank | FWD | BUY | GBPUSD | -11670.1 | 0 | -13.15 | -11650.4 | 0 | -6.54 | 0 | -11670 |
| 12 | BFX-042701 | Left the book | CLIENT | Kiowa Machine Tool | CALL | SELL | GBPUSD |   |   |   |   |   |   |   |   |
| 13 | BFX-042702 | Left the book | HEDGE | First Tidewater Bank NA | CALL | BUY | GBPUSD |   |   |   |   |   |   |   |   |
| 14 | BFX-042807 | Left the book | CLIENT | High Plains Seed Co-op | FWD | SELL | USDCAD |   |   |   |   |   |   |   |   |
| 15 | BFX-042811 | Left the book | HEDGE | First Tidewater Bank NA | FWD | BUY | USDCAD |   |   |   |   |   |   |   |   |
| 16 | BFX-042835 | Open | CLIENT | Wynkoop Medical Devices | CALL | SELL | EURUSD | 23.98 | 0 | 23.45 | 3.4 | -2.87 | 0 | 0 | 23.98 |
| 17 | BFX-042859 | Open | CLIENT | Eldora Lift Systems | FWD | BUY | USDJPY | 8604.48 | 0 | 436.47 | 8200.04 | -43.11 | 11.09 | 0 | 8604.49 |
| 18 | BFX-042860 | Open | HEDGE | First Tidewater Bank NA | FWD | SELL | USDJPY | -10756.5 | 0 | -546.28 | -10250 | 53.89 | -14.08 | 0 | -10756.5 |
| 19 | BFX-042971 | Open | CLIENT | Wynkoop Medical Devices | FWD | SELL | EURUSD | 10146.1 | 0 | 307.47 | 9796.62 | 0 | 42.07 | 0 | 10146.2 |
| 20 | BFX-042980 | Open | HEDGE | Harcourt Lyle Bank | FWD | BUY | EURUSD | -12079.1 | 0 | -366.3 | -11662.6 | 0 | -50.14 | 0 | -12079.1 |
| 21 | BFX-043106 | Open | CLIENT | Peralta Produce Importers | FWD | BUY | USDMXN | 13856.9 | 0 | -811.34 | 14442.8 | -68.38 | 293.85 | 0 | 13856.9 |
| 22 | BFX-043124 | Open | HEDGE | Banco Cordero | FWD | SELL | USDMXN | -20151 | 0 | 1183.91 | -21007.7 | 99.46 | -426.66 | 0 | -20151 |
| 23 | BFX-043233 | Open | CLIENT | High Plains Seed Co-op | FWD | SELL | USDCAD | -6848.43 | 0 | -88.11 | -6746.08 | 17.29 | -31.53 | 0 | -6848.43 |
| 24 | BFX-043254 | Open | HEDGE | Harcourt Lyle Bank | FWD | BUY | USDCAD | 5708.35 | 0 | 74.6 | 5621.74 | -14.41 | 26.42 | 0 | 5708.35 |
| 25 | BFX-043340 | Open | CLIENT | Peralta Produce Importers | PUT | SELL | USDMXN | -7858.28 | 0 | 156.86 | 5272.5 | -238.92 | 130.71 | -2251.89 | 3069.26 |
| 26 | BFX-043344 | Open | CLIENT | Peralta Produce Importers | CALL | BUY | USDMXN | 16698.1 | 0 | -683.83 | 4542.57 | 184 | 136.62 | 2276.27 | 6455.63 |
| 27 | BFX-043367 | Open | CLIENT | Kiowa Machine Tool | FWD | BUY | GBPUSD | -5819.09 | 0 | -11.39 | -5798.1 | 0 | -9.59 | 0 | -5819.08 |
| 28 | BFX-043472 | Open | CLIENT | Sawatch Outdoor Supply | FWD | SELL | EURUSD | 7723.06 | 0 | 214.02 | 7429.1 | 0 | 79.94 | 0 | 7723.06 |
| 29 | BFX-043498 | Closed | CLIENT | Alameda Tile &amp; Stone | FWD | BUY | USDJPY | 5286.72 | 1844.32 | 158.63 | 3284.06 | -17.31 | 17.02 | 0 | 5286.72 |
| 30 | BFX-043620 | Open | CLIENT | Tincup Cycle Works | CALL | SELL | EURUSD | 2495.15 | 0 | 185.29 | 2732.24 | -129.69 | 24.46 | -317.16 | 2495.14 |
| 31 | BFX-043623 | Open | CLIENT | Tincup Cycle Works | PUT | BUY | EURUSD | 1644.81 | 0 | -45.29 | 1305.04 | 102.44 | 15.57 | 267.04 | 1644.8 |
| 32 | BFX-043743 | Open | CLIENT | Granite Peak Instruments | PUT | SELL | GBPUSD | -1776.33 | 0 | 81.83 | -1320.65 | -152.8 | -0.86 | -383.85 | -1776.33 |
| 33 | BFX-043769 | Open | CLIENT | Granite Peak Instruments | FWD | BUY | EURUSD | -4728.2 | 0 | -151.26 | -4569.34 | 0 | -7.6 | 0 | -4728.2 |
| 34 | BFX-043857 | Open | CLIENT | Cordillera Auto Parts | FWD | BUY | USDMXN | 9269.83 | 0 | -537.23 | 9398.61 | -44.21 | 452.67 | 0 | 9269.84 |
| 35 | BFX-043877 | Open | HEDGE | Banque Valmont | CALL | BUY | EURUSD | -3952.31 | 0 | -335.25 | -4374.59 | 258.86 | -17.52 | 516.19 | -3952.31 |
| 36 | BFX-043895 | Open | CLIENT | Eldora Lift Systems | FWD | BUY | USDCAD | 3360.4 | 0 | 36.95 | 3269.79 | -8.4 | 62.07 | 0 | 3360.41 |
| 37 | BFX-043982 | Open | CLIENT | High Plains Seed Co-op | PUT | SELL | USDCAD | 2263.45 | 0 | 151.46 | 2506.58 | -107.13 | 25.09 | -312.56 | 2263.44 |
| 38 | BFX-044006 | Open | CLIENT | Tincup Cycle Works | FWD | SELL | GBPUSD | 7072.08 | 0 | 11.98 | 7043.61 | 0 | 16.49 | 0 | 7072.08 |
| 39 | BFX-044028 | Open | CLIENT | Ibarra Foodservice | PUT | SELL | USDMXN | -5777.66 | 0 | -5.26 | 5075.85 | -169.35 | 238.75 | -1893.5 | 3246.49 |
| 40 | BFX-044105 | Open | HEDGE | Banque Valmont | FWD | SELL | USDMXN | -10157.4 | 0 | 589.69 | -10299.9 | 48.45 | -495.67 | 0 | -10157.4 |
| 41 | BFX-044127 | Open | HEDGE | Banco Cordero | PUT | BUY | USDMXN | 4450.35 | 0 | -193.57 | -3486.96 | 228.62 | -40.5 | 1469.59 | -2022.82 |
| 42 | BFX-044145 | Open | CLIENT | Eldora Lift Systems | FWD | SELL | EURUSD | 15604.6 | 0 | 386.83 | 14988.9 | 0 | 228.85 | 0 | 15604.6 |
| 43 | BFX-044165 | Open | HEDGE | Banque Valmont | FWD | BUY | EURUSD | -14398.7 | 0 | -353.49 | -13835.9 | 0 | -209.24 | 0 | -14398.7 |
| 44 | BFX-044254 | Open | CLIENT | Kiowa Machine Tool | FWD | BUY | USDCAD | 1291.28 | 0 | 18.51 | 1276.2 | -3.26 | -0.16 | 0 | 1291.29 |
| 45 | BFX-044397 | Open | CLIENT | Granite Peak Instruments | FWD | SELL | USDJPY | -4284.19 | 0 | -218.38 | -4097.09 | 21.52 | 9.76 | 0 | -4284.19 |
| 46 | BFX-044490 | Open | CLIENT | Bergstrom Dental Implants | FWD | SELL | EURUSD | 5540.65 | 0 | 153.05 | 5326.08 | 0 | 61.52 | 0 | 5540.65 |
| 47 | BFX-044510 | Open | HEDGE | Harcourt Lyle Bank | FWD | BUY | EURUSD | -7227.05 | 0 | -199.72 | -6947.06 | 0 | -80.28 | 0 | -7227.06 |
| 48 | BFX-044533 | Open | CLIENT | Ibarra Foodservice | FWD | BUY | USDMXN | 4546.97 | 0 | -264.62 | 4707.25 | -22.26 | 126.59 | 0 | 4546.96 |
| 49 | BFX-044552 | New | HEDGE | Banco Cordero | PUT | BUY | USDMXN | 388.4 | 388.4 | 0 | 0 | 0 | 0 | 0 | 388.4 |

… (153 more rows and more columns in the original file)

**Sheet: Fri**

| Fri 07/17/2026: P&amp;L explain and trade detail |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Closing date |   | 2026-07-17 | Opening close | 2026-07-16 |   | Data? | 1 |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   | Pair | Reported P&amp;L | New and closed deals | Time | Spot delta | Spot gamma | Rates | Vol | Explained |
|   |   |   |   |   |   |   | EURUSD | -2178.03 | 0 | -134.86 | -1764.87 | 34.07 | -48.05 | -264.28 | -2177.99 |
|   |   |   |   |   |   |   | GBPUSD | -565.21 | -185.54 | 99.21 | -541.14 | -25.58 | -4.73 | 92.57 | -565.21 |
|   |   |   |   |   |   |   | USDCAD | -1464.34 | 0 | 330.18 | -1950.67 | -13.3 | -42.78 | 212.23 | -1464.34 |
|   |   |   |   |   |   |   | USDMXN | -24385.7 | 0 | -333.07 | -24003.5 | -171.77 | -439.79 | 562.36 | -24385.8 |
|   |   |   |   |   |   |   | USDJPY | -86.95 | 0 | 8.44 | -81.52 | -0.19 | -13.65 | 0 | -86.92 |
|   |   |   |   |   |   |   | Total | -28680.3 | -185.54 | -30.1 | -28341.7 | -176.77 | -549 | 602.88 | -28680.2 |
| Trade detail |   | Every trade in the export, in export order. P&amp;L columns are blank when the trade is not in the book that day. Workings start at column U. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # | TradeID | State on the day | Book | Client or bank | Product | Side | Pair | Reported P&amp;L | New and closed deals | Time | Spot delta | Spot gamma | Rates | Vol | Explained |
| 1 | BFX-041221 | Left the book | CLIENT | Sawatch Outdoor Supply | FWD | SELL | EURUSD |   |   |   |   |   |   |   |   |
| 2 | BFX-041228 | Left the book | HEDGE | Banque Valmont | FWD | BUY | EURUSD |   |   |   |   |   |   |   |   |
| 3 | BFX-041728 | Left the book | CLIENT | Peralta Produce Importers | FWD | BUY | USDMXN |   |   |   |   |   |   |   |   |
| 4 | BFX-041734 | Left the book | HEDGE | Banco Cordero | FWD | SELL | USDMXN |   |   |   |   |   |   |   |   |
| 5 | BFX-041843 | Settled | CLIENT | Granite Peak Instruments | FWD | SELL | GBPUSD | -1611.3 | 0 | 0.7 | -1612 | 0 | 0 | 0 | -1611.3 |
| 6 | BFX-041963 | Open | CLIENT | Alameda Tile &amp; Stone | FWD | BUY | USDJPY | -3157.68 | 0 | 88.12 | -3235.49 | -8.81 | -1.49 | 0 | -3157.67 |
| 7 | BFX-042083 | Open | CLIENT | Cordillera Auto Parts | PUT | SELL | USDMXN | -2128.28 | 0 | 286.35 | -3566.65 | -320.36 | -49.47 | 1521.85 | -2128.28 |
| 8 | BFX-042203 | Open | CLIENT | Bergstrom Dental Implants | FWD | SELL | EURUSD | -1464.28 | 0 | 46.36 | -1509.9 | 0 | -0.74 | 0 | -1464.28 |
| 9 | BFX-042325 | Open | CLIENT | Ibarra Foodservice | FWD | BUY | USDMXN | -14402.3 | 0 | -207.52 | -13981.4 | -84.71 | -128.73 | 0 | -14402.3 |
| 10 | BFX-042451 | Open | CLIENT | Tincup Cycle Works | FWD | SELL | GBPUSD | -3751.62 | 0 | 4.23 | -3754.41 | 0 | -1.44 | 0 | -3751.62 |
| 11 | BFX-042458 | Open | HEDGE | Harcourt Lyle Bank | FWD | BUY | GBPUSD | 4658.79 | 0 | -3.6 | 4660.65 | 0 | 1.74 | 0 | 4658.79 |
| 12 | BFX-042701 | Left the book | CLIENT | Kiowa Machine Tool | CALL | SELL | GBPUSD |   |   |   |   |   |   |   |   |
| 13 | BFX-042702 | Left the book | HEDGE | First Tidewater Bank NA | CALL | BUY | GBPUSD |   |   |   |   |   |   |   |   |
| 14 | BFX-042807 | Left the book | CLIENT | High Plains Seed Co-op | FWD | SELL | USDCAD |   |   |   |   |   |   |   |   |
| 15 | BFX-042811 | Left the book | HEDGE | First Tidewater Bank NA | FWD | BUY | USDCAD |   |   |   |   |   |   |   |   |
| 16 | BFX-042835 | Expired | CLIENT | Wynkoop Medical Devices | CALL | SELL | EURUSD | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 17 | BFX-042859 | Open | CLIENT | Eldora Lift Systems | FWD | BUY | USDJPY | -4104.24 | 0 | 104.96 | -4207.17 | -11.49 | 9.48 | 0 | -4104.22 |
| 18 | BFX-042860 | Open | HEDGE | First Tidewater Bank NA | FWD | SELL | USDJPY | 5129.74 | 0 | -131.89 | 5258.97 | 14.37 | -11.7 | 0 | 5129.75 |
| 19 | BFX-042971 | Open | CLIENT | Wynkoop Medical Devices | FWD | SELL | EURUSD | -3671.33 | 0 | 101.7 | -3752.33 | 0 | -20.7 | 0 | -3671.33 |
| 20 | BFX-042980 | Open | HEDGE | Harcourt Lyle Bank | FWD | BUY | EURUSD | 4370.4 | 0 | -121.34 | 4467.06 | 0 | 24.68 | 0 | 4370.4 |
| 21 | BFX-043106 | Open | CLIENT | Peralta Produce Importers | FWD | BUY | USDMXN | -18868 | 0 | -271.2 | -18156.8 | -109.71 | -330.39 | 0 | -18868 |
| 22 | BFX-043124 | Open | HEDGE | Banco Cordero | FWD | SELL | USDMXN | 27447.8 | 0 | 398.24 | 26409.8 | 159.57 | 480.15 | 0 | 27447.8 |
| 23 | BFX-043233 | Open | CLIENT | High Plains Seed Co-op | FWD | SELL | USDCAD | 2050.64 | 0 | -269.94 | 2300.82 | 2.02 | 17.74 | 0 | 2050.64 |
| 24 | BFX-043254 | Open | HEDGE | Harcourt Lyle Bank | FWD | BUY | USDCAD | -1707.76 | 0 | 226.12 | -1917.35 | -1.68 | -14.84 | 0 | -1707.75 |
| 25 | BFX-043340 | Open | CLIENT | Peralta Produce Importers | PUT | SELL | USDMXN | -3485.35 | 0 | 359.7 | -6181.17 | -373.34 | -166.29 | 2875.75 | -3485.35 |
| 26 | BFX-043344 | Open | CLIENT | Peralta Produce Importers | CALL | BUY | USDMXN | -9349.37 | 0 | -553.01 | -6308.51 | 291.17 | -138.56 | -2640.46 | -9349.37 |
| 27 | BFX-043367 | Open | CLIENT | Kiowa Machine Tool | FWD | BUY | GBPUSD | 2325.89 | 0 | -3.14 | 2319.53 | 0 | 9.5 | 0 | 2325.89 |
| 28 | BFX-043472 | Open | CLIENT | Sawatch Outdoor Supply | FWD | SELL | EURUSD | -2816.59 | 0 | 72.41 | -2845.56 | 0 | -43.44 | 0 | -2816.59 |
| 29 | BFX-043498 | Left the book | CLIENT | Alameda Tile &amp; Stone | FWD | BUY | USDJPY |   |   |   |   |   |   |   |   |
| 30 | BFX-043620 | Open | CLIENT | Tincup Cycle Works | CALL | SELL | EURUSD | -591.19 | 0 | 128.67 | -947.02 | -18.73 | -12.95 | 258.85 | -591.18 |
| 31 | BFX-043623 | Open | CLIENT | Tincup Cycle Works | PUT | BUY | EURUSD | -862.81 | 0 | -74.53 | -585.7 | 15.7 | -7.68 | -210.59 | -862.8 |
| 32 | BFX-043743 | Open | CLIENT | Granite Peak Instruments | PUT | SELL | GBPUSD | 826.76 | 0 | 96.59 | 662.92 | -25.58 | 0.27 | 92.57 | 826.77 |
| 33 | BFX-043769 | Open | CLIENT | Granite Peak Instruments | FWD | BUY | EURUSD | 1704.18 | 0 | -49.6 | 1750.14 | 0 | 3.64 | 0 | 1704.18 |
| 34 | BFX-043857 | Open | CLIENT | Cordillera Auto Parts | FWD | BUY | USDMXN | -12572.3 | 0 | -177.46 | -11813.4 | -70.91 | -510.62 | 0 | -12572.3 |
| 35 | BFX-043877 | Open | HEDGE | Banque Valmont | CALL | BUY | EURUSD | 976.73 | 0 | -236.36 | 1479.18 | 37.1 | 9.36 | -312.54 | 976.74 |
| 36 | BFX-043895 | Open | CLIENT | Eldora Lift Systems | FWD | BUY | USDCAD | -1036.56 | 0 | 109.96 | -1115.16 | -0.98 | -30.38 | 0 | -1036.56 |
| 37 | BFX-043982 | Open | CLIENT | High Plains Seed Co-op | PUT | SELL | USDCAD | -390.61 | 0 | 208.45 | -783.71 | -12.28 | -15.3 | 212.23 | -390.61 |
| 38 | BFX-044006 | Open | CLIENT | Tincup Cycle Works | FWD | SELL | GBPUSD | -2828.19 | 0 | 4.43 | -2817.83 | 0 | -14.8 | 0 | -2828.2 |
| 39 | BFX-044028 | Open | CLIENT | Ibarra Foodservice | PUT | SELL | USDMXN | -4278.27 | 0 | 186.98 | -6053.96 | -266.19 | -295.15 | 2150.04 | -4278.28 |
| 40 | BFX-044105 | Open | HEDGE | Banque Valmont | FWD | SELL | USDMXN | 13778.6 | 0 | 195.41 | 12946.1 | 77.71 | 559.32 | 0 | 13778.6 |
| 41 | BFX-044127 | Open | HEDGE | Banco Cordero | PUT | BUY | USDMXN | 2364.75 | 0 | -318.16 | 3962.94 | 355.95 | 54.96 | -1690.94 | 2364.75 |
| 42 | BFX-044145 | Open | CLIENT | Eldora Lift Systems | FWD | SELL | EURUSD | -5739.63 | 0 | 130.39 | -5741.27 | 0 | -128.74 | 0 | -5739.62 |
| 43 | BFX-044165 | Open | HEDGE | Banque Valmont | FWD | BUY | EURUSD | 5300.48 | 0 | -116.79 | 5299.64 | 0 | 117.63 | 0 | 5300.48 |
| 44 | BFX-044254 | Open | CLIENT | Kiowa Machine Tool | FWD | BUY | USDCAD | -380.05 | 0 | 55.59 | -435.27 | -0.38 | 0 | 0 | -380.06 |
| 45 | BFX-044397 | Open | CLIENT | Granite Peak Instruments | FWD | SELL | USDJPY | 2045.23 | 0 | -52.75 | 2102.17 | 5.74 | -9.94 | 0 | 2045.22 |
| 46 | BFX-044490 | Open | CLIENT | Bergstrom Dental Implants | FWD | SELL | EURUSD | -2024.23 | 0 | 51.53 | -2040.05 | 0 | -35.71 | 0 | -2024.23 |
| 47 | BFX-044510 | Open | HEDGE | Harcourt Lyle Bank | FWD | BUY | EURUSD | 2640.24 | 0 | -67.3 | 2660.94 | 0 | 46.6 | 0 | 2640.24 |
| 48 | BFX-044533 | Open | CLIENT | Ibarra Foodservice | FWD | BUY | USDMXN | -6183.82 | 0 | -88.57 | -5917.49 | -35.71 | -142.05 | 0 | -6183.82 |
| 49 | BFX-044552 | Open | HEDGE | Banco Cordero | PUT | BUY | USDMXN | 3290.97 | 0 | -143.83 | 4656.89 | 204.76 | 227.04 | -1653.88 | 3290.98 |

… (153 more rows and more columns in the original file)

**Sheet: Week\_Trades**

| Week by trade: sum of the five days |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each figure adds the same row on Mon to Fri. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # | TradeID | Days in book | Book | Client or bank | Product | Side | Pair | Reported P&amp;L | New and closed deals | Time | Spot delta | Spot gamma | Rates | Vol | Explained |
|   |   |   |   |   |   |   | Total | 51294.9 | 13045.6 | 2302.08 | 49552.1 | -4564.71 | 1405.1 | -10445.2 | 51295 |
| 1 | BFX-041221 | 1 | CLIENT | Sawatch Outdoor Supply | FWD | SELL | EURUSD | 1758.09 | 0 | 8.09 | 1750 | 0 | 0 | 0 | 1758.09 |
| 2 | BFX-041228 | 1 | HEDGE | Banque Valmont | FWD | BUY | EURUSD | -1755.78 | 0 | -5.78 | -1750 | 0 | 0 | 0 | -1755.78 |
| 3 | BFX-041728 | 3 | CLIENT | Peralta Produce Importers | FWD | BUY | USDMXN | 21030 | 0 | -138.76 | 21592 | -423.23 | 0 | 0 | 21030 |
| 4 | BFX-041734 | 3 | HEDGE | Banco Cordero | FWD | SELL | USDMXN | -18776 | 0 | 124.68 | -19278.6 | 377.88 | 0 | 0 | -18776 |
| 5 | BFX-041843 | 5 | CLIENT | Granite Peak Instruments | FWD | SELL | GBPUSD | 1119.51 | 0 | 3.87 | 1115.91 | 0 | -0.27 | 0 | 1119.51 |
| 6 | BFX-041963 | 5 | CLIENT | Alameda Tile &amp; Stone | FWD | BUY | USDJPY | -518.62 | 0 | 706.29 | -1152.92 | -87.06 | 15.06 | 0 | -518.63 |
| 7 | BFX-042083 | 5 | CLIENT | Cordillera Auto Parts | PUT | SELL | USDMXN | 5220.7 | 0 | 2026.31 | 12065.2 | -3651.48 | 82.83 | -5302.2 | 5220.69 |
| 8 | BFX-042203 | 5 | CLIENT | Bergstrom Dental Implants | FWD | SELL | EURUSD | 1162.55 | 0 | 322.01 | 838.92 | 0 | 1.6 | 0 | 1162.53 |
| 9 | BFX-042325 | 5 | CLIENT | Ibarra Foodservice | FWD | BUY | USDMXN | 27207.2 | 0 | -1458.15 | 29124.6 | -761.99 | 302.82 | 0 | 27207.3 |
| 10 | BFX-042451 | 5 | CLIENT | Tincup Cycle Works | FWD | SELL | GBPUSD | 2616.74 | 0 | 25.37 | 2599.04 | 0 | -7.66 | 0 | 2616.75 |
| 11 | BFX-042458 | 5 | HEDGE | Harcourt Lyle Bank | FWD | BUY | GBPUSD | -3236.63 | 0 | -19.94 | -3226.37 | 0 | 9.69 | 0 | -3236.62 |
| 12 | BFX-042701 | 3 | CLIENT | Kiowa Machine Tool | CALL | SELL | GBPUSD | -419.12 | 0 | 2268.73 | -1154.6 | -1502.04 | -0.3 | -30.93 | -419.14 |
| 13 | BFX-042702 | 3 | HEDGE | First Tidewater Bank NA | CALL | BUY | GBPUSD | 314.34 | 0 | -1701.55 | 865.95 | 1126.53 | 0.22 | 23.2 | 314.35 |
| 14 | BFX-042807 | 2 | CLIENT | High Plains Seed Co-op | FWD | SELL | USDCAD | 1608.91 | 0 | -59.11 | 1656 | 12.01 | 0 | 0 | 1608.9 |
| 15 | BFX-042811 | 2 | HEDGE | First Tidewater Bank NA | FWD | BUY | USDCAD | -1335.46 | 0 | 54.56 | -1380 | -10.02 | 0 | 0 | -1335.46 |
| 16 | BFX-042835 | 5 | CLIENT | Wynkoop Medical Devices | CALL | SELL | EURUSD | 528.04 | 0 | 607.6 | 48.31 | -150.83 | -0.05 | 23.02 | 528.05 |
| 17 | BFX-042859 | 5 | CLIENT | Eldora Lift Systems | FWD | BUY | USDJPY | -698.4 | 0 | 839.18 | -1498.73 | -113.59 | 74.78 | 0 | -698.36 |
| 18 | BFX-042860 | 5 | HEDGE | First Tidewater Bank NA | FWD | SELL | USDJPY | 867.89 | 0 | -1053.83 | 1873.43 | 142 | -93.7 | 0 | 867.9 |
| 19 | BFX-042971 | 5 | CLIENT | Wynkoop Medical Devices | FWD | SELL | EURUSD | 2851.11 | 0 | 718.07 | 2085.01 | 0 | 48.04 | 0 | 2851.12 |
| 20 | BFX-042980 | 5 | HEDGE | Harcourt Lyle Bank | FWD | BUY | EURUSD | -3396.09 | 0 | -856.71 | -2482.15 | 0 | -57.25 | 0 | -3396.11 |
| 21 | BFX-043106 | 5 | CLIENT | Peralta Produce Importers | FWD | BUY | USDMXN | 35684.8 | 0 | -1886.25 | 37831.7 | -987.16 | 726.52 | 0 | 35684.8 |
| 22 | BFX-043124 | 5 | HEDGE | Banco Cordero | FWD | SELL | USDMXN | -51877.8 | 0 | 2770.13 | -55027.9 | 1435.85 | -1055.84 | 0 | -51877.8 |
| 23 | BFX-043233 | 5 | CLIENT | High Plains Seed Co-op | FWD | SELL | USDCAD | 517.54 | 0 | -608.49 | 1110.71 | 40.95 | -25.63 | 0 | 517.54 |
| 24 | BFX-043254 | 5 | HEDGE | Harcourt Lyle Bank | FWD | BUY | USDCAD | -422.84 | 0 | 515.3 | -925.58 | -34.12 | 21.57 | 0 | -422.83 |
| 25 | BFX-043340 | 5 | CLIENT | Peralta Produce Importers | PUT | SELL | USDMXN | 6756.06 | 0 | 2483.27 | 18133.7 | -4050.89 | 290.9 | -10101 | 6756.06 |
| 26 | BFX-043344 | 5 | CLIENT | Peralta Produce Importers | CALL | BUY | USDMXN | 15576.7 | 0 | -3070.13 | 5940.9 | 2611.14 | 272.71 | 9822.09 | 15576.7 |
| 27 | BFX-043367 | 5 | CLIENT | Kiowa Machine Tool | FWD | BUY | GBPUSD | -1609.74 | 0 | -19.86 | -1605.77 | 0 | 15.9 | 0 | -1609.73 |
| 28 | BFX-043472 | 5 | CLIENT | Sawatch Outdoor Supply | FWD | SELL | EURUSD | 2162.52 | 0 | 506.93 | 1581.25 | 0 | 74.33 | 0 | 2162.51 |
| 29 | BFX-043498 | 4 | CLIENT | Alameda Tile &amp; Stone | FWD | BUY | USDJPY | 3212.33 | 1844.32 | 277.73 | 1084.89 | -40.98 | 46.37 | 0 | 3212.33 |
| 30 | BFX-043620 | 5 | CLIENT | Tincup Cycle Works | CALL | SELL | EURUSD | 1807.63 | 0 | 909.45 | 841.91 | -296.16 | 19.71 | 332.72 | 1807.63 |
| 31 | BFX-043623 | 5 | CLIENT | Tincup Cycle Works | PUT | BUY | EURUSD | -448.15 | 0 | -496.96 | 38.22 | 236.39 | 11.26 | -237.06 | -448.15 |
| 32 | BFX-043743 | 5 | CLIENT | Granite Peak Instruments | PUT | SELL | GBPUSD | 205 | 0 | 664.53 | -16.02 | -346.75 | 2.42 | -99.16 | 205.02 |
| 33 | BFX-043769 | 5 | CLIENT | Granite Peak Instruments | FWD | BUY | EURUSD | -1325.33 | 0 | -347.37 | -972.42 | 0 | -5.54 | 0 | -1325.33 |
| 34 | BFX-043857 | 5 | CLIENT | Cordillera Auto Parts | FWD | BUY | USDMXN | 23815.7 | 0 | -1237.88 | 24632.1 | -638.6 | 1060.01 | 0 | 23815.7 |
| 35 | BFX-043877 | 5 | HEDGE | Banque Valmont | CALL | BUY | EURUSD | -2993.02 | 0 | -1672.5 | -1441.61 | 588.45 | -21.12 | -446.22 | -2993 |
| 36 | BFX-043895 | 5 | CLIENT | Eldora Lift Systems | FWD | BUY | USDCAD | -265.06 | 0 | 257.28 | -538.23 | -19.89 | 35.8 | 0 | -265.04 |
| 37 | BFX-043982 | 5 | CLIENT | High Plains Seed Co-op | PUT | SELL | USDCAD | 706.06 | 0 | 1064.88 | -153.41 | -250.05 | 10.51 | 34.12 | 706.05 |
| 38 | BFX-044006 | 5 | CLIENT | Tincup Cycle Works | FWD | SELL | GBPUSD | 1953.03 | 0 | 28.44 | 1950.85 | 0 | -26.29 | 0 | 1953 |
| 39 | BFX-044028 | 5 | CLIENT | Ibarra Foodservice | PUT | SELL | USDMXN | 6872.5 | 0 | 1369.63 | 16372.4 | -2723.89 | 555.6 | -8701.27 | 6872.49 |
| 40 | BFX-044105 | 5 | HEDGE | Banque Valmont | FWD | SELL | USDMXN | -26092.2 | 0 | 1363.19 | -26994.1 | 699.84 | -1161.1 | 0 | -26092.2 |
| 41 | BFX-044127 | 5 | HEDGE | Banco Cordero | PUT | BUY | USDMXN | -5800.78 | 0 | -2251.43 | -13405.8 | 4057.2 | -92.05 | 5891.34 | -5800.77 |
| 42 | BFX-044145 | 5 | CLIENT | Eldora Lift Systems | FWD | SELL | EURUSD | 4378.27 | 0 | 913.42 | 3190.81 | 0 | 274.05 | 0 | 4378.28 |
| 43 | BFX-044165 | 5 | HEDGE | Banque Valmont | FWD | BUY | EURUSD | -4013.31 | 0 | -818.05 | -2945.36 | 0 | -249.89 | 0 | -4013.3 |
| 44 | BFX-044254 | 5 | CLIENT | Kiowa Machine Tool | FWD | BUY | USDCAD | -87.84 | 0 | 130.03 | -210.15 | -7.72 | 0 | 0 | -87.84 |
| 45 | BFX-044397 | 5 | CLIENT | Granite Peak Instruments | FWD | SELL | USDJPY | 349.88 | 0 | -431.12 | 748.93 | 56.71 | -24.64 | 0 | 349.88 |
| 46 | BFX-044490 | 5 | CLIENT | Bergstrom Dental Implants | FWD | SELL | EURUSD | 5839.82 | 5906.66 | 307.98 | -452.27 | 0 | 77.46 | 0 | 5839.83 |
| 47 | BFX-044510 | 4 | HEDGE | Harcourt Lyle Bank | FWD | BUY | EURUSD | -8504.11 | -1799.5 | -333.98 | -6355.33 | 0 | -15.31 | 0 | -8504.12 |
| 48 | BFX-044533 | 3 | CLIENT | Ibarra Foodservice | FWD | BUY | USDMXN | 5254.44 | 6891.29 | -353.19 | -1210.24 | -57.97 | -15.46 | 0 | 5254.43 |
| 49 | BFX-044552 | 2 | HEDGE | Banco Cordero | PUT | BUY | USDMXN | 3679.37 | 388.4 | -143.83 | 4656.89 | 204.76 | 227.04 | -1653.88 | 3679.38 |
| 50 | BFX-044572 | 1 | CLIENT | Tincup Cycle Works | CALL | SELL | GBPUSD | 293.06 | 293.06 | 0 | 0 | 0 | 0 | 0 | 293.06 |
| 51 | BFX-044578 | 1 | CLIENT | Tincup Cycle Works | PUT | BUY | GBPUSD | -478.6 | -478.6 | 0 | 0 | 0 | 0 | 0 | -478.6 |
| 52 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 53 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 54 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 55 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 56 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (144 more rows and more columns in the original file)

… (10 more sheets in the original file: Setup, Curves, Trades, MTM, Spot, FwdPoints, USD\_Zero, ATM\_Vol, NYCut\_Fix, PC\_Sheet)
