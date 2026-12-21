# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Cypress\_Fork\_Position\_Tool.xlsx

[Open the file](output/Cypress_Fork_Position_Tool.xlsx) · Excel workbook, 650 KB

**Sheet: Start**

| Cypress Fork Crude Marketing, LLC: daily position |   |   |   |   |
|---|---|---|---|---|
| Measured under Risk Management Policy Rev. 4. Replaces the Daily Position sheet. |   |   |   |   |
|   | Report date (the close being reported) | 2026-08-12 |   |   |
|   | Can this report be used? | PASS: all data checks clear |   |   |
|   | Net flat price position | 70,720 bbl SHORT |   |   |
|   | Bank's Net Open Position | 67,920 bbl SHORT |   |   |
|   | Limits | 3 over, 3 at warning, 2 OK |   |   |
| Step | Every morning, before 9:00 | Where |   |   |
| 1 | Change the report date above to last night's date. | C4 on this tab |   |   |
| 2 | Deal export: open the .csv, select everything including the header row, copy. On Deals, select A5:O605 and press Delete, click A5, Paste Special &gt; Values. Columns from Q on calculate; do not touch them. | Deals |   |   |
| 3 | Actuals and noms: the same way. On Actuals, clear A5:H305, click A5, paste values. | Actuals |   |   |
| 4 | Stock report: select A1:I60, copy. On Stock, click A5, Paste Special &gt; Values (paste over everything). If an exchange balance is listed, type the month it is due back in column R. | Stock |   |   |
| 5 | Broker statement: type the statement date, total initial margin and excess equity, then each open position line, then the margin table. Overwrite the old lines; clear any left over. | Futures, top two tables |   |   |
| 6 | Swaps with Harbor Point or anyone else: add a line when a confirm arrives. They are not on the broker statement. | Futures, bottom table |   |   |
| 7 | Come back here. Every check below must say PASS. If one says FAIL, the note beside it says where to look. | This tab |   |   |
| 8 | Print Report. On Wednesdays, print Bank as well; it is the lender report for Friday 5:00 PM. Trade is where a hedge is tested before it is placed. | Report, Bank, Trade |   |   |
|   | Yellow cells are typed or pasted. Everything else is a formula. No macros. |   |   |   |
|   | Sign: plus is long (we gain when NYMEX rises), minus is short (we gain when it falls). One barrel = \$1 for every \$1.00/bbl move. |   |   |   |
|   | To trace a total: Report line &gt; Deals, filter the columns named beside it. Row 4 on Deals adds up whatever is showing. |   |   |   |
|   | The calendar runs to 31-Dec-27. Extend it (Calendar, Setup holidays) before fall 2027. |   |   |   |
|   | Data checks |   |   |   |
| # | Data check | What it found | Result | If it fails |
| 1 | Report date is a NYMEX trading day inside the calendar | Trading day | PASS | Fix the date, or extend the calendar |
| 2 | Deal export pasted in the right place, nothing cut off | 165 lines read | PASS | Header must be in row 5; more than 600 lines needs the formulas copied down |
| 3 | Every price code, status and buy/sell is recognized | 0 unrecognized | PASS | Filter Deals column U for "?", and C and D for odd values. New codes go on Setup |
| 4 | Every delivery month and volume can be read | 0 unreadable | PASS | Months should look like Aug-26; volumes must be numbers |
| 5 | No deal and month is in the book twice | 0 duplicate lines | PASS | One of the pair should be VOID |
| 6 | Export carries index-priced deals for this month and the next two | 36 / 39 / 37 lines | PASS | Wrong export, or the report date and the export are from different months |
| 7 | Every active deal for this month has an actuals line | 0 missing | PASS | A missing deal counts as zero barrels. Get the line from Operations |
| 8 | Every actuals line matches one active deal, month and direction | 0 unmatched | PASS | Filter Actuals column K for anything but 1 |
| 9 | Actuals run through the report date | 0 lines with another date | PASS | Old actuals file. Paste tonight's |
| 10 | Stock report is for the report date | close of business Wednesday 12-Aug-2026 (bbl, net at | PASS | Old stock report, or the date line is not in A6 |
| 11 | Stock report adds up: gauges, Company barrels, line fill | 62,000 Company bbl read; report total 62,000 | PASS | A location has a type other than Tank, Pipeline or In transit, or a cell did not paste |
| 12 | Stock roll-forward agrees with the actuals file | Receipts 109,412 v 109,412; deliveries 96,164 v 96,164 | PASS | One of the two files is stale |
| 13 | Every exchange balance has a due-back month | 1 balance(s), 0 without a month | PASS | Stock, columns Q and R |
| 14 | Broker statement is for the report date | August 12, 2026 | PASS | Futures, cell C4 |
| 15 | Futures lines agree with the broker's net by month | 0 lots different; 0 lines unmatched | PASS | Retype the line that differs. Product must be CL, CS, WTT or HTT |
| 16 | Initial margin agrees with the broker's total | \$499,380 v \$499,380 | PASS | Margin per lot or total mistyped |
| 17 | No expired futures still on the sheet | 0 expired | PASS | Delete lines that have settled |
| 18 | CL is out before its last five trading days (policy 5.3) | 0 line(s) late | PASS | Close or roll the contract |
| 19 | Every barge deal has a bill of lading date | 0 without a date | PASS | Deals column N |
| 20 | Nothing falls outside the eight contract months shown | 0 line(s) outside | PASS | A deal runs past the ladder. Filter Deals column S for more than 8 |
| 21 | Two separate calculations agree: deal by deal, and day by day | -70,720 v -70,720 | PASS | A formula has been overwritten. Go back to yesterday's copy |
| 22 | Walk from the old method lands on the Report number | -70,720 v -70,720 | PASS | A formula has been overwritten. Go back to yesterday's copy |

**Sheet: Report**

| Daily position report |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Close of Wednesday, August 12, 2026. Data checks: PASS: all data checks clear |   |   |   |   |   |   |   |   |   |   |   |
| Every limit |   |   |   |   |   |   |   |   |   |   |   |
| Ref | Measure | Position | Limit | % of limit | Status | Worst day ahead, no trade | On | Status, worst day | Where to look |   |   |
| L1 | Net flat price, all months (bbl) | -70720.4 | 40000 | 1.768 | OVER | -105525 | 2026-08-31 | OVER | Table below |   |   |
| L2 | Largest single month: Nov-26 (bbl) | -79106.2 | 65000 | 1.217 | OVER | -79106.2 | 2026-08-12 | OVER | Table below, row 32 for each month |   |   |
| L3 | Time spread: smaller of long and short months (bbl) | 61449.7 | 70000 | 0.8779 | WARNING | 61449.7 | 2026-08-12 | WARNING | Table below |   |   |
| L4 | Basis, Argus WTI Midland (bbl) | -263106 | 300000 | 0.877 | WARNING | -263106 | 2026-08-12 | WARNING | Basis table |   |   |
| L4 | Basis, Argus WTI Houston (bbl) | 267236 | 300000 | 0.8908 | WARNING | 267236 | 2026-08-12 | WARNING | Basis table |   |   |
| L4 | Basis, Argus WTS (bbl) | -508.636 | 300000 | 0.0017 | OK | 2580 | 2026-08-25 | OK | Basis table |   |   |
| L5 | Initial margin with the broker (\$) | 499380 | 750000 | 0.6658 | OK | 499380 | 2026-08-12 | OK | Futures, table 2 |   |   |
| Bank | Net Open Position, bank's definition (bbl) | -67920.4 | 50000 | 1.3584 | OVER | -102725 | 2026-08-31 | OVER | Bank |   |   |
| Warning = 80% of the limit or more. Worst day ahead is the largest figure on Forward, including today. |   |   |   |   |   |   |   |   |   |   |   |
| Flat price by NYMEX contract month (bbl) |   |   |   |   |   |   |   |   |   |   |   |
|   |   | CLU6 | CLV6 | CLX6 | CLZ6 | CLF7 | CLG7 | CLH7 | CLJ7 |   |   |
|   | Line | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 | 2027-01-01 | 2027-02-01 | 2027-03-01 | 2027-04-01 | Total | Trace it: filter Deals by |
| Physical | Stock on hand, ours, above line fill and bottoms | 39200 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 39200 | Stock, column L |
|   | Exchange barrels owed back | -6000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -6000 | Stock, column P |
|   | Purchases still to be received | 473008 | 280730 | 7000 | 7000 | 0 | 0 | 0 | 0 | 767738 | T = 1, AB = the month, column AA |
|   | Sales still to be delivered | -479036 | -290200 | 0 | 0 | 0 | 0 | 0 | 0 | -769236 | T = -1, AB = the month, column AA |
| Pricing | Purchase prices not yet set (short) | -132779 | -447008 | -94716.8 | -29802.2 | 0 | 0 | 0 | 0 | -704307 | T = 1, columns AE to AL |
|   | Sale prices not yet set (long) | 144849 | 462722 | 33441.3 | 6300.86 | 0 | 0 | 0 | 0 | 647313 | T = -1, columns AE to AL |
| Hedges | CL futures | 0 | -31000 | -18000 | -7000 | 0 | 0 | 0 | 0 | -56000 | Futures, table 1 |
|   | CS calendar swap futures | 0 | -5714.29 | -2285.71 | 0 | 0 | 0 | 0 | 0 | -8000 | Futures, table 1 |
|   | Month-average swaps | 8571.43 | 10000 | 0 | 0 | 0 | 0 | 0 | 0 | 18571.4 | Futures, table 3 |
|   | Roll swaps | 13636.4 | -9091.36 | -4545 | 0 | 0 | 0 | 0 | 0 | 0 | Futures, table 3 |
|   | NET FLAT PRICE POSITION | 61449.7 | -29562.6 | -79106.2 | -23501.3 | 0 | 0 | 0 | 0 | -70720.4 |   |
|   | % of limit (months: L2; total: L1) | 0.9454 | 0.4548 | 1.217 | 0.3616 | 0 | 0 | 0 | 0 | 1.768 |   |
|   | Status | WARNING | OK | OVER | OK | OK | OK | OK | OK | OVER |   |
| Basis by Argus index (bbl whose index price is not yet set) |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   | 2026-09-01 |   |   |
|   | Index | Purchases | Sales | WTT / HTT futures | Net | Limit | % of limit | Status | Of which next month | Later months | Trace it: filter Deals by |
| MID | Argus WTI Midland | -334970 | 3681.82 | 68181.8 | -263106 | 300000 | 0.877 | WARNING | -88195.9 | -174910 | W = MID, column AV |
| HOU | Argus WTI Houston | 0 | 313373 | -46136.4 | 267236 | 300000 | 0.8908 | WARNING | 87136.4 | 180100 | W = HOU, column AV |
| WTS | Argus WTS | -35126.8 | 34618.2 | 0 | -508.636 | 300000 | 0.0017 | OK | -3088.64 | 2580 | W = WTS, column AV |
| Physical barrels are not carried in basis (policy 3.7). WTT and HTT are not in flat price. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Forward**

| Where the position goes if nobody trades |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each row is the position after that day's settlement. Same deals, stock and futures as the report date; only prices fixing and contracts expiring move it. No new deals assumed (policy 3.4). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Through September 9, 2026. Limits: L1 40,000, L2 65,000, L3 70,000, L4 300,000 bbl, L5 \$750,000, bank 50,000 bbl. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | L1: net flat price |   |   |   | Flat price by NYMEX contract (bbl) |   |   |   |   |   |   |   | L2: largest month |   |
| After the close of | Nearest contract | Net (bbl) | Change on the day | % of limit | Status | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 | 2027-01-01 | 2027-02-01 | 2027-03-01 | 2027-04-01 | Bbl | Status |
| 2026-08-12 | 2026-09-01 | -70720.4 |   | 1.768 | OVER | 61449.7 | -29562.6 | -79106.2 | -23501.3 | 0 | 0 | 0 | 0 | -79106.2 | OVER |
| 2026-08-13 | 2026-09-01 | -71748.5 | -1028.03 | 1.7937 | OVER | 58056.7 | -27985.9 | -78318 | -23501.3 | 0 | 0 | 0 | 0 | -78318 | OVER |
| 2026-08-14 | 2026-09-01 | -71696 | 52.422 | 1.7924 | OVER | 55744.1 | -26409.1 | -77529.7 | -23501.3 | 0 | 0 | 0 | 0 | -77529.7 | OVER |
| 2026-08-17 | 2026-09-01 | -72724.1 | -1028.03 | 1.8181 | OVER | 52351.1 | -24832.4 | -76741.5 | -23501.3 | 0 | 0 | 0 | 0 | -76741.5 | OVER |
| 2026-08-18 | 2026-09-01 | -78752.1 | -6028.03 | 1.9688 | OVER | 43958.1 | -23255.6 | -75953.2 | -23501.3 | 0 | 0 | 0 | 0 | -75953.2 | OVER |
| 2026-08-19 | 2026-09-01 | -84780.1 | -6028.03 | 2.1195 | OVER | 35565 | -21678.9 | -75164.9 | -23501.3 | 0 | 0 | 0 | 0 | -75164.9 | OVER |
| 2026-08-20 | 2026-10-01 | -90808.2 | -6028.03 | 2.2702 | OVER | 0 | 7069.85 | -74376.7 | -23501.3 | 0 | 0 | 0 | 0 | -74376.7 | OVER |
| 2026-08-21 | 2026-10-01 | -95710.3 | -4902.12 | 2.3928 | OVER | 0 | 1448.64 | -73897.3 | -23261.6 | 0 | 0 | 0 | 0 | -73897.3 | OVER |
| 2026-08-24 | 2026-10-01 | -101693 | -5982.58 | 2.5423 | OVER | 0 | -5253.03 | -73417.9 | -23022 | 0 | 0 | 0 | 0 | -73417.9 | OVER |
| 2026-08-25 | 2026-10-01 | -102675 | -982.575 | 2.5669 | OVER | 0 | -6954.7 | -72938.4 | -22782.3 | 0 | 0 | 0 | 0 | -72938.4 | OVER |
| 2026-08-26 | 2026-10-01 | -103658 | -982.575 | 2.5914 | OVER | 0 | -8656.36 | -72459 | -22542.6 | 0 | 0 | 0 | 0 | -72459 | OVER |
| 2026-08-27 | 2026-10-01 | -104641 | -982.575 | 2.616 | OVER | 0 | -10358 | -71979.6 | -22302.9 | 0 | 0 | 0 | 0 | -71979.6 | OVER |
| 2026-08-28 | 2026-10-01 | -104543 | 97.8766 | 2.6136 | OVER | 0 | -10979.2 | -71500.2 | -22063.3 | 0 | 0 | 0 | 0 | -71500.2 | OVER |
| 2026-08-31 | 2026-10-01 | -105525 | -982.575 | 2.6381 | OVER | 0 | -12680.9 | -71020.8 | -21823.6 | 0 | 0 | 0 | 0 | -71020.8 | OVER |
| 2026-09-01 | 2026-10-01 | -105109 | 416.151 | 2.6277 | OVER | 0 | -12983.8 | -70541.3 | -21583.9 | 0 | 0 | 0 | 0 | -70541.3 | OVER |
| 2026-09-02 | 2026-10-01 | -104693 | 416.151 | 2.6173 | OVER | 0 | -13286.8 | -70061.9 | -21344.3 | 0 | 0 | 0 | 0 | -70061.9 | OVER |
| 2026-09-03 | 2026-10-01 | -104277 | 416.151 | 2.6069 | OVER | 0 | -13589.7 | -69582.5 | -21104.6 | 0 | 0 | 0 | 0 | -69582.5 | OVER |
| 2026-09-04 | 2026-10-01 | -102178 | 2099.15 | 2.5544 | OVER | 0 | -12209.7 | -69103.1 | -20864.9 | 0 | 0 | 0 | 0 | -69103.1 | OVER |
| 2026-09-08 | 2026-10-01 | -101762 | 416.151 | 2.544 | OVER | 0 | -12512.6 | -68623.7 | -20625.2 | 0 | 0 | 0 | 0 | -68623.7 | OVER |
| 2026-09-09 | 2026-10-01 | -101345 | 416.151 | 2.5336 | OVER | 0 | -12815.5 | -68144.3 | -20385.6 | 0 | 0 | 0 | 0 | -68144.3 | OVER |
| Worst day |   | -105525 |   |   |   |   |   |   |   |   |   |   |   | -79106.2 |   |
| Falls on |   | 2026-08-31 |   |   |   |   |   |   |   |   |   |   |   | 2026-08-12 |   |

… (more columns in the original file)

(1 chart on this sheet)

**Sheet: Walk**

| From the old sheet to this one, line by line |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| The old method is rebuilt here from tonight's files, then each difference is added. Rounded to whole barrels for display; the running total carries decimals. |   |   |   |   |   |   |   |
|   | Step | Barrels | Running total | Volume | Still open | Why | Where to find it |
| 0 | Old sheet: gauges + all purchases - all sales + CL and CS futures | 15450 | 15450 |   |   | Roger's method exactly. On 12-Aug-26 it returns his 15,450. | Position tab of his sheet, cell H10 |
|   | A. Barrels: whose they are and whether they have already moved |   | 15450 |   |   |   |   |
| 1 | Barrels on our gauges that belong to someone else | -5200 | 10250 |   |   | Storage customer's oil in tank 6 (Alamito Creek). Not ours, no price risk. | Stock, column N |
| 2 | Line fill and tank bottoms | -22800 | -12550 |   |   | Policy 3.6: not part of the position. The bank lets us leave out only 20,000; see Bank. | Stock, column M |
| 3 | Barrels owed back on exchange | -6000 | -18550 |   |   | Borrowed oil. It is in the tanks, and we owe the same barrels back. | Stock, column P |
| 4 | This month: receipts already in the tanks | -109412 | -127962 |   |   | The old sheet adds the whole month's purchases to a gauge that already holds these barrels. Counted twice. | Actuals, column E, R/D = R |
| 5 | This month: deliveries already gone | 96164 | -31798 |   |   | Same error the other way. These sales have left the tanks. | Actuals, column E, R/D = D |
| 6 | This month: actuals plus nominations differ from contract, purchases | -500 | -32298 |   |   | Policy 3.4: use actuals and the remaining nomination, not contract volume. | Actuals, column N |
| 7 | This month: the same, sales | 0 | -32298 |   |   | As above. | Actuals, column N |
| 8 | Futures past their last day | 0 | -32298 |   |   | Part-priced CS (from the first trading day of its month) and anything expired. CL and CS lots agree with the broker. | Futures, table 1, column U |
|   | Barrels and futures counted correctly |   | -32298 |   |   | What the old sheet would have shown with its barrels right. It still treats every barrel as if it had no price terms. |   |
|   | B. Prices: which barrels still float |   | -32298 |   |   |   |   |
| 9 | Aug-26: lease and buy/sell purchases on the NYMEX month average | -144797 | -177095 | 233903 | 13 of 21 days | We owe whatever the rest of the averaging days set. If NYMEX rises, the cost rises: short. | S = 1, T = 1, U = CMA; column AD |
| 10 | Aug-26: small leases on the posted price | -10264.3 | -187359 | 16747 | 19 of 31 days | Same, on calendar days. | S = 1, T = 1, U = POST; column AD |
| 11 | Aug-26: purchases on the trade month | 0 | -187359 | 24800 | 0 of 20 days | Prices during the month before delivery, so part or all of it is already set. | S = 1, T = 1, U = TM; column AD |
| 12 | Aug-26: sales on the NYMEX month average | 109386 | -77973.7 | 176700 | 13 of 21 days | We receive whatever the rest of the averaging days set: long. Offsets the purchases on the same formula. | S = 1, T = -1, U = CMA; column AD |
| 13 | Aug-26: trade-month sales (Old River, Point Bolivar) | 0 | -77973.7 | 77500 | 0 of 20 days | Prices during the month before delivery. Each day of it fixes our sale price while the lease cost still floats. | S = 1, T = -1, U = TM; column AD |
| 14 | Aug-26: barge sale on five days around the B/L | 25000 | -52973.7 | 25000 | 5-day window | Prices on the five trading days centered on the bill of lading. | S = 1, T = -1, U = BL5; column AD |
| 15 | Sep-26: lease and buy/sell purchases on the NYMEX month average | -252140 | -305114 | 252140 | 21 of 21 days | We owe whatever the rest of the averaging days set. If NYMEX rises, the cost rises: short. | S = 2, T = 1, U = CMA; column AD |
| 16 | Sep-26: small leases on the posted price | -16830 | -321944 | 16830 | 30 of 30 days | Same, on calendar days. | S = 2, T = 1, U = POST; column AD |
| 17 | Sep-26: purchases on the trade month | -6545.45 | -328489 | 24000 | 6 of 22 days | Prices during the month before delivery, so part or all of it is already set. | S = 2, T = 1, U = TM; column AD |
| 18 | Sep-26: sales on the NYMEX month average | 204000 | -124489 | 204000 | 21 of 21 days | We receive whatever the rest of the averaging days set: long. Offsets the purchases on the same formula. | S = 2, T = -1, U = CMA; column AD |
| 19 | Sep-26: trade-month sales (Old River, Point Bolivar) | 23727.3 | -100762 | 87000 | 6 of 22 days | Prices during the month before delivery. Each day of it fixes our sale price while the lease cost still floats. | S = 2, T = -1, U = TM; column AD |
| 20 | Oct-26: lease and buy/sell purchases on the NYMEX month average | -241630 | -342392 | 241630 | 22 of 22 days | We owe whatever the rest of the averaging days set. If NYMEX rises, the cost rises: short. | S = 3, T = 1, U = CMA; column AD |
| 21 | Oct-26: small leases on the posted price | -16600 | -358992 | 16600 | 31 of 31 days | Same, on calendar days. | S = 3, T = 1, U = POST; column AD |
| 22 | Oct-26: purchases on the trade month | -15500 | -374492 | 15500 | 22 of 22 days | Prices during the month before delivery, so part or all of it is already set. | S = 3, T = 1, U = TM; column AD |
| 23 | Oct-26: sales on the NYMEX month average | 207700 | -166792 | 207700 | 22 of 22 days | We receive whatever the rest of the averaging days set: long. Offsets the purchases on the same formula. | S = 3, T = -1, U = CMA; column AD |
| 24 | Oct-26: trade-month sales (Old River, Point Bolivar) | 77500 | -89291.9 | 77500 | 22 of 22 days | Prices during the month before delivery. Each day of it fixes our sale price while the lease cost still floats. | S = 3, T = -1, U = TM; column AD |
| 25 | All later months, and barge sales after this month | 0 | -89291.9 |   |   | Fixed-price deals have nothing left to price, so they add nothing here. | S above 3, or U = BL5 with S above 1; column AD |
|   | C. Swaps the old sheet left off |   | -89291.9 |   |   |   |   |
| 26 | Month-average swaps: we pay fixed, receive the average | 18571.4 | -70720.4 | 30000 | 13 of 21 days | Harbor Point HP-26-40718. The unpriced part is long. | Futures, table 3 |
| 27 | Roll swaps | 0 | -70720.4 | 50000 | 6 of 22 days | Harbor Point HP-26-40719. Zero on the total, but it adds to the first month and takes from the next two. See Report. | Futures, table 3 |
|   | NET FLAT PRICE POSITION, this tool |   | -70720.4 |   |   | Agrees with Report. |   |
| The same number another way: what each kind of deal leaves us with |   |   |   |   |   |   |   |
| Barrels still to move, plus barrels still to price. A deal that has fully moved and fully priced leaves nothing. Buying and selling on the same formula cancels; the gaps below are where it does not. |   |   |   |   |   |   |   |
|   | Source | Net (bbl) | Running total | Still to move | Still to price | What it means |   |
|   | Our stock above line fill, less exchange owed back | 33200 | 33200 | 33200 | 0 | Owned and not sold at a price: long. |   |
|   | Aug-26: all deals | -30673.7 | 2526.33 | -9998 | -20675.7 | Barrels left to move against barrels left to price, for the month in progress. |   |
|   | Sep-26: sales on the trade month | -63272.7 | -60746.4 | -87000 | 23727.3 | Old River and Point Bolivar. Sold at a price mostly set already, filled with lease oil that has not started to price. |   |
|   | Sep-26: purchases on the trade month | 17454.5 | -43291.9 | 24000 | -6545.45 | The part of those sales that is matched by purchases on the same formula. |   |
|   | Sep-26: everything else | 2000 | -41291.9 | 66970 | -64970 | Month-average deals net to zero on both sides. What is left is fixed-price. |   |
|   | Oct-26 and later: all deals | 16000 | -25291.9 | 4530 | 11470 | Fixed-price purchases and sales, plus any trade-month pricing that has begun. |   |
|   | CL and CS futures | -64000 | -89291.9 | 0 | -64000 | Agrees with the broker statement. |   |
|   | Swaps | 18571.4 | -70720.4 | 0 | 18571.4 | Not on the old sheet. |   |
|   | Net flat price position | -70720.4 |   |   |   | Agrees with Report. |   |

**Sheet: Trade**

| Trade test: does a hedge hold up against every limit? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pick a trade or type your own in row 12. Nothing here changes Report, Forward or Bank. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Trade being tested (type 1 to 6) |   | 1 | Recommended: buy 31 Oct, 37 Nov, 20 Dec |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Trade | Product | Month | Lots (buy +, sell -) | Product | Month | Lots (buy +, sell -) | Product | Month | Lots (buy +, sell -) |   |   |   |   |   |
| 1 | Recommended: buy 31 Oct, 37 Nov, 20 Dec | CL | 2026-10-01 | 31 | CL | 2026-11-01 | 37 | CL | 2026-12-01 | 20 |   |   |   |   |   |
| 2 | Roger's plan: sell 15 Oct | CL | 2026-10-01 | -15 |   |   |   |   |   |   |   |   |   |   |   |
| 3 | Buy all 88 in Oct | CL | 2026-10-01 | 88 |   |   |   |   |   |   |   |   |   |   |   |
| 4 | Buy all 88 in Nov | CL | 2026-11-01 | 88 |   |   |   |   |   |   |   |   |   |   |   |
| 5 | Buy 31 Oct, 57 Nov | CL | 2026-10-01 | 31 | CL | 2026-11-01 | 57 |   |   |   |   |   |   |   |   |
| 6 | Your own (type over) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Legs in the trade |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Leg | Order | Product | Month | Lots | Bbl | Trading days left | Policy 5.3: ten or more | Lots on now | Lots after |   |   |   |   |   |   |
| 1 | BUY 31 CL October 2026 | CL | 2026-10-01 | 31 | 31000 | 28 | PASS | -31 | 0 |   |   |   |   |   |   |
| 2 | BUY 37 CL November 2026 | CL | 2026-11-01 | 37 | 37000 | 48 | PASS | -18 | 19 |   |   |   |   |   |   |
| 3 | BUY 20 CL December 2026 | CL | 2026-12-01 | 20 | 20000 | 71 | PASS | -7 | 13 |   |   |   |   |   |   |
| Every limit, before and after |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ref | Measure | Limit | Now | After trade | Status after | Worst day ahead, no trade | Worst day ahead, with trade | On | Status, worst day |   |   |   |   |   |   |
| L1 | Net flat price (bbl) | 40000 | -70720.4 | 17279.6 | OK | -105525 | -17525.3 | 2026-08-31 | OK |   |   |   |   |   |   |
| L2 | Largest single month (bbl) | 65000 | -79106.2 | 61449.7 | WARNING | -79106.2 | 61449.7 | 2026-08-12 | WARNING |   |   |   |   |   |   |
| L3 | Time spread (bbl) | 70000 | 61449.7 | 45607.5 | OK | 61449.7 | 45607.5 | 2026-08-12 | OK |   |   |   |   |   |   |
| L4 | Basis, WTI Midland (bbl) | 300000 | -263106 | -263106 | WARNING | -263106 | -263106 | 2026-08-12 | WARNING |   |   |   |   |   |   |
| L4 | Basis, WTI Houston (bbl) | 300000 | 267236 | 267236 | WARNING | 267236 | 267236 | 2026-08-12 | WARNING |   |   |   |   |   |   |
| L5 | Initial margin (\$) | 750000 | 499380 | 349630 | OK | 499380 | 349630 | 2026-08-12 | OK |   |   |   |   |   |   |
| Bank | Net Open Position (bbl) | 50000 | -67920.4 | 20079.6 | OK | -102725 | 20079.6 | 2026-08-12 | OK |   |   |   |   |   |   |
| Day by day with the trade on (first row: as if it had been done at the report-date settlement) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| After the close of | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 | 2027-01-01 | 2027-02-01 | 2027-03-01 | 2027-04-01 |   | L1: net | L2: largest month | L3: spread | L4: MID | L4: HOU | L5: margin (\$) |
| 2026-08-12 | 61449.7 | 1437.38 | -42106.2 | -3501.31 | 0 | 0 | 0 | 0 |   | 17279.6 | 61449.7 | 45607.5 | -263106 | 267236 | 349630 |
| 2026-08-13 | 58056.7 | 3014.12 | -41318 | -3501.31 | 0 | 0 | 0 | 0 |   | 16251.5 | 58056.7 | 44819.3 | -253306 | 257555 | 349630 |
| 2026-08-14 | 55744.1 | 4590.87 | -40529.7 | -3501.31 | 0 | 0 | 0 | 0 |   | 16304 | 55744.1 | 44031 | -243507 | 247873 | 349630 |
| 2026-08-17 | 52351.1 | 6167.61 | -39741.5 | -3501.31 | 0 | 0 | 0 | 0 |   | 15275.9 | 52351.1 | 43242.8 | -233707 | 238191 | 349630 |
| 2026-08-18 | 43958.1 | 7744.36 | -38953.2 | -3501.31 | 0 | 0 | 0 | 0 |   | 9247.91 | 43958.1 | 42454.5 | -223908 | 228509 | 349630 |
| 2026-08-19 | 35565 | 9321.1 | -38164.9 | -3501.31 | 0 | 0 | 0 | 0 |   | 3219.88 | -38164.9 | 41666.3 | -214108 | 218827 | 349630 |
| 2026-08-20 | 0 | 38069.8 | -37376.7 | -3501.31 | 0 | 0 | 0 | 0 |   | -2808.15 | 38069.8 | 38069.8 | -204309 | 209145 | 349630 |
| 2026-08-21 | 0 | 32448.6 | -36897.3 | -3261.64 | 0 | 0 | 0 | 0 |   | -7710.27 | -36897.3 | 32448.6 | -194509 | 199464 | 349630 |
| 2026-08-24 | 0 | 25747 | -36417.9 | -3021.96 | 0 | 0 | 0 | 0 |   | -13692.8 | -36417.9 | 25747 | -184710 | 189782 | 349630 |
| 2026-08-25 | 0 | 24045.3 | -35938.4 | -2782.29 | 0 | 0 | 0 | 0 |   | -14675.4 | -35938.4 | 24045.3 | -174910 | 180100 | 349630 |
| 2026-08-26 | 0 | 22343.6 | -35459 | -2542.62 | 0 | 0 | 0 | 0 |   | -15658 | -35459 | 22343.6 | -166960 | 171914 | 319880 |
| 2026-08-27 | 0 | 20642 | -34979.6 | -2302.95 | 0 | 0 | 0 | 0 |   | -16640.6 | -34979.6 | 20642 | -159009 | 163727 | 319880 |
| 2026-08-28 | 0 | 20020.8 | -34500.2 | -2063.27 | 0 | 0 | 0 | 0 |   | -16542.7 | -34500.2 | 20020.8 | -151059 | 155541 | 319880 |
| 2026-08-31 | 0 | 18319.1 | -34020.8 | -1823.6 | 0 | 0 | 0 | 0 |   | -17525.3 | -34020.8 | 18319.1 | -143108 | 147355 | 319880 |
| 2026-09-01 | 0 | 18016.2 | -33541.3 | -1583.93 | 0 | 0 | 0 | 0 |   | -17109.1 | -33541.3 | 18016.2 | -135158 | 139168 | 319880 |
| 2026-09-02 | 0 | 17713.2 | -33061.9 | -1344.25 | 0 | 0 | 0 | 0 |   | -16693 | -33061.9 | 17713.2 | -127207 | 130982 | 319880 |
| 2026-09-03 | 0 | 17410.3 | -32582.5 | -1104.58 | 0 | 0 | 0 | 0 |   | -16276.8 | -32582.5 | 17410.3 | -119257 | 122795 | 319880 |
| 2026-09-04 | 0 | 18790.3 | -32103.1 | -864.907 | 0 | 0 | 0 | 0 |   | -14177.7 | -32103.1 | 18790.3 | -111306 | 114609 | 319880 |
| 2026-09-08 | 0 | 18487.4 | -31623.7 | -625.234 | 0 | 0 | 0 | 0 |   | -13761.5 | -31623.7 | 18487.4 | -103356 | 106423 | 319880 |
| 2026-09-09 | 0 | 18184.5 | -31144.3 | -385.561 | 0 | 0 | 0 | 0 |   | -13345.4 | -31144.3 | 18184.5 | -95405.5 | 98236.4 | 319880 |
| Initial margin with the trade on (broker charges each contract month on its own net; no offsets) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Product | Month | Lots now | Trade | \$ per lot | Margin (\$) | Last day held |   |   |   |   |   |   |   |   |   |
| CL | 2026-10-01 | -31 | 31 | 6150 | 0 | 2026-09-22 |   |   |   |   |   |   |   |   |   |
| CL | 2026-11-01 | -18 | 37 | 5980 | 113620 | 2026-10-20 |   |   |   |   |   |   |   |   |   |
| CL | 2026-12-01 | -7 | 20 | 5820 | 75660 | 2026-11-20 |   |   |   |   |   |   |   |   |   |
| CS | 2026-09-01 | -8 | 0 | 5700 | 45600 | 2026-09-30 |   |   |   |   |   |   |   |   |   |
| WTT | 2026-09-01 | 20 | 0 | 850 | 17000 | 2026-08-25 |   |   |   |   |   |   |   |   |   |
| WTT | 2026-10-01 | 60 | 0 | 850 | 51000 | 2026-09-25 |   |   |   |   |   |   |   |   |   |
| HTT | 2026-09-01 | -15 | 0 | 850 | 12750 | 2026-08-25 |   |   |   |   |   |   |   |   |   |
| HTT | 2026-10-01 | -40 | 0 | 850 | 34000 | 2026-09-25 |   |   |   |   |   |   |   |   |   |
|   | 00:00 | 0 | 0 | 0 | 0 | 00:00 |   |   |   |   |   |   |   |   |   |
|   | 00:00 | 0 | 0 | 0 | 0 | 00:00 |   |   |   |   |   |   |   |   |   |
|   | 00:00 | 0 | 0 | 0 | 0 | 00:00 |   |   |   |   |   |   |   |   |   |
|   | 00:00 | 0 | 0 | 0 | 0 | 00:00 |   |   |   |   |   |   |   |   |   |

… (10 more rows and more columns in the original file)

**Sheet: Bank**

| CYPRESS FORK CRUDE MARKETING, LLC |   |   |
|---|---|---|
| Position Report to Brazos Commerce Bank, N.A., Credit Agreement dated as of March 14, 2025, Section 5.01(g) |   |   |
| Net Open Position as of the close of business Wednesday, August 12, 2026 |   |   |
| Barrels of crude oil. Plus is long, minus is short. Rounded; the total is calculated on unrounded figures. |   |   |
| Component | Barrels | Subtotal |
| Inventory |   |   |
| Company crude in tanks, pipeline and transit, including line fill and tank bottoms | 62000 |   |
| Less line fill and tank bottoms excluded (20,000 bbl maximum) | -20000 |   |
| Less crude owed to exchange partners | -6000 | 36000 |
| Obligations to receive and deliver |   |   |
| August 2026: to be received | 173038 |   |
| August 2026: to be delivered | -183036 |   |
| September 2026: to be received | 299970 |   |
| September 2026: to be delivered | -296000 |   |
| Later months: to be received | 294730 |   |
| Later months: to be delivered | -290200 | -1498 |
| Extent to which prices are not yet fixed |   |   |
| August 2026 purchases, price not fixed | -155061 |   |
| August 2026 sales, price not fixed | 134386 |   |
| September 2026 purchases, price not fixed | -275515 |   |
| September 2026 sales, price not fixed | 227727 |   |
| Later purchases, price not fixed | -273730 |   |
| Later sales, price not fixed | 285200 | -56993.9 |
| Futures and swaps |   |   |
| NYMEX WTI futures (CL) | -56000 |   |
| NYMEX WTI calendar swap futures (CS), unpriced part | -8000 |   |
| Over-the-counter month-average swaps, unpriced part | 18571.4 |   |
| Over-the-counter roll swaps (net to zero across contract months) | 0 | -45428.6 |
| Basis futures (WTT, HTT) carry no exposure to the general level of crude prices and are not included. |   |   |
| NET OPEN POSITION (SHORT) |   | -67920.4 |
| Limit, Section 6.12, long or short |   | 50000 |
| OVER the limit by |   | 17920.4 |
| Tie to the policy number (not part of the bank report) |   |   |
| Policy net flat price position |   | -70720.4 |
| Add line fill and tank bottoms above 20,000 bbl |   | 2800 |
| Bank's Net Open Position | agrees | -67920.4 |

**Sheet: Deals**

| Deals |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Paste the deal export at A5 with its header. Columns Q to AW calculate. Filter anything; row 4 totals what is showing. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| PASTE AREA: A5 to O605 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   | 1772050 |   |   |   |   | Showing: |
| DealID | TradeDate | Status | B/S | Counterparty | Contract | PriceCode | Grade | Location | DelMonth | Volume\_bbl | Diff\_\$/bbl | FixedPrice\_\$/bbl | EstBL | Comment |   |
| LP-4103 | 2025-07-15 | ACTIVE | BUY | Pecan Draw Operating LLC | CFC-LP-100 | CR-MID | WTI | University 12-4 Unit / Reagan Co. | 2026-08-01 | 9300 | -2.15 |   |   |   |   |
| LP-4103 | 2025-07-15 | ACTIVE | BUY | Pecan Draw Operating LLC | CFC-LP-100 | CR-MID | WTI | University 12-4 Unit / Reagan Co. | 2026-09-01 | 9170 | -2.15 |   |   |   |   |
| LP-4103 | 2025-07-15 | ACTIVE | BUY | Pecan Draw Operating LLC | CFC-LP-100 | CR-MID | WTI | University 12-4 Unit / Reagan Co. | 2026-10-01 | 9040 | -2.15 |   |   |   |   |
| LP-4104 | 2025-03-19 | ACTIVE | BUY | Pecan Draw Operating LLC | CFC-LP-100 | CR-MID | WTI | University 14 #2H-5H / Reagan Co. | 2026-08-01 | 13200 | -2.15 |   |   |   |   |
| LP-4104 | 2025-03-19 | ACTIVE | BUY | Pecan Draw Operating LLC | CFC-LP-100 | CR-MID | WTI | University 14 #2H-5H / Reagan Co. | 2026-09-01 | 13080 | -2.15 |   |   |   |   |
| LP-4104 | 2025-03-19 | ACTIVE | BUY | Pecan Draw Operating LLC | CFC-LP-100 | CR-MID | WTI | University 14 #2H-5H / Reagan Co. | 2026-10-01 | 12960 | -2.15 |   |   |   |   |
| LP-4105 | 2025-01-15 | ACTIVE | BUY | Pecan Draw Operating LLC | CFC-LP-100 | CR-MID | WTI | Bodine 37 / Upton Co. | 2026-08-01 | 6100 | -2.25 |   |   |   |   |
| LP-4105 | 2025-01-15 | ACTIVE | BUY | Pecan Draw Operating LLC | CFC-LP-100 | CR-MID | WTI | Bodine 37 / Upton Co. | 2026-09-01 | 6030 | -2.25 |   |   |   |   |
| LP-4105 | 2025-01-15 | ACTIVE | BUY | Pecan Draw Operating LLC | CFC-LP-100 | CR-MID | WTI | Bodine 37 / Upton Co. | 2026-10-01 | 5960 | -2.25 |   |   |   |   |
| LP-4108 | 2025-04-16 | ACTIVE | BUY | Pecan Draw Operating LLC | CFC-LP-100 | CR-MID | WTI | Bodine 38A / Upton Co. | 2026-08-01 | 4700 | -2.25 |   |   |   |   |
| LP-4108 | 2025-04-16 | ACTIVE | BUY | Pecan Draw Operating LLC | CFC-LP-100 | CR-MID | WTI | Bodine 38A / Upton Co. | 2026-09-01 | 4610 | -2.25 |   |   |   |   |
| LP-4108 | 2025-04-16 | ACTIVE | BUY | Pecan Draw Operating LLC | CFC-LP-100 | CR-MID | WTI | Bodine 38A / Upton Co. | 2026-10-01 | 4520 | -2.25 |   |   |   |   |
| LP-4109 | 2025-04-09 | ACTIVE | BUY | Mustang Mott Energy LP | CFC-LP-107 | CR-MID | WTI | Halff Estate 3301H / Crockett Co. | 2026-08-01 | 11800 | -2.4 |   |   |   |   |
| LP-4109 | 2025-04-09 | ACTIVE | BUY | Mustang Mott Energy LP | CFC-LP-107 | CR-MID | WTI | Halff Estate 3301H / Crockett Co. | 2026-09-01 | 11600 | -2.4 |   |   |   |   |
| LP-4109 | 2025-04-09 | ACTIVE | BUY | Mustang Mott Energy LP | CFC-LP-107 | CR-MID | WTI | Halff Estate 3301H / Crockett Co. | 2026-10-01 | 11410 | -2.4 |   |   |   |   |
| LP-4110 | 2025-10-04 | ACTIVE | BUY | Mustang Mott Energy LP | CFC-LP-107 | CR-MID | WTI | Halff Estate 3302H / Crockett Co. | 2026-08-01 | 9900 | -2.4 |   |   |   |   |
| LP-4110 | 2025-10-04 | ACTIVE | BUY | Mustang Mott Energy LP | CFC-LP-107 | CR-MID | WTI | Halff Estate 3302H / Crockett Co. | 2026-09-01 | 9770 | -2.4 |   |   |   |   |
| LP-4110 | 2025-10-04 | ACTIVE | BUY | Mustang Mott Energy LP | CFC-LP-107 | CR-MID | WTI | Halff Estate 3302H / Crockett Co. | 2026-10-01 | 9650 | -2.4 |   |   |   |   |
| LP-4113 | 2025-10-07 | ACTIVE | BUY | Mustang Mott Energy LP | CFC-LP-107 | C-MID | WTI | Noelke 8 Battery / Crockett Co. | 2026-08-01 | 7200 | -1.6 |   |   |   |   |
| LP-4113 | 2025-10-07 | ACTIVE | BUY | Mustang Mott Energy LP | CFC-LP-107 | C-MID | WTI | Noelke 8 Battery / Crockett Co. | 2026-09-01 | 7110 | -1.6 |   |   |   |   |
| LP-4113 | 2025-10-07 | ACTIVE | BUY | Mustang Mott Energy LP | CFC-LP-107 | C-MID | WTI | Noelke 8 Battery / Crockett Co. | 2026-10-01 | 7020 | -1.6 |   |   |   |   |
| LP-4115 | 2025-06-12 | ACTIVE | BUY | Mustang Mott Energy LP | CFC-LP-107 | C-MID | WTI | Noelke 9 Battery / Crockett Co. | 2026-08-01 | 5200 | -1.6 |   |   |   |   |
| LP-4115 | 2025-06-12 | ACTIVE | BUY | Mustang Mott Energy LP | CFC-LP-107 | C-MID | WTI | Noelke 9 Battery / Crockett Co. | 2026-09-01 | 5180 | -1.6 |   |   |   |   |
| LP-4115 | 2025-06-12 | ACTIVE | BUY | Mustang Mott Energy LP | CFC-LP-107 | C-MID | WTI | Noelke 9 Battery / Crockett Co. | 2026-10-01 | 5150 | -1.6 |   |   |   |   |
| LP-4117 | 2025-04-17 | ACTIVE | BUY | Caprock Nine Resources LLC | CFC-LP-114 | CR-MID | WTI | Scharbauer NE 17 / Martin Co. | 2026-08-01 | 14100 | -1.95 |   |   |   |   |
| LP-4117 | 2025-04-17 | ACTIVE | BUY | Caprock Nine Resources LLC | CFC-LP-114 | CR-MID | WTI | Scharbauer NE 17 / Martin Co. | 2026-09-01 | 14060 | -1.95 |   |   |   |   |
| LP-4117 | 2025-04-17 | ACTIVE | BUY | Caprock Nine Resources LLC | CFC-LP-114 | CR-MID | WTI | Scharbauer NE 17 / Martin Co. | 2026-10-01 | 14030 | -1.95 |   |   |   |   |
| LP-4118 | 2025-08-06 | ACTIVE | BUY | Caprock Nine Resources LLC | CFC-LP-114 | CR-MID | WTI | Scharbauer NE 20 / Martin Co. | 2026-08-01 | 8600 | -1.95 |   |   |   |   |
| LP-4118 | 2025-08-06 | ACTIVE | BUY | Caprock Nine Resources LLC | CFC-LP-114 | CR-MID | WTI | Scharbauer NE 20 / Martin Co. | 2026-09-01 | 8510 | -1.95 |   |   |   |   |
| LP-4118 | 2025-08-06 | ACTIVE | BUY | Caprock Nine Resources LLC | CFC-LP-114 | CR-MID | WTI | Scharbauer NE 20 / Martin Co. | 2026-10-01 | 8430 | -1.95 |   |   |   |   |
| LP-4119 | 2025-10-22 | ACTIVE | BUY | Caprock Nine Resources LLC | CFC-LP-114 | CR-MID | WTI | Holt Ranch CTB 2 / Martin Co. | 2026-08-01 | 10400 | -1.95 |   |   |   |   |
| LP-4119 | 2025-10-22 | ACTIVE | BUY | Caprock Nine Resources LLC | CFC-LP-114 | CR-MID | WTI | Holt Ranch CTB 2 / Martin Co. | 2026-09-01 | 10370 | -1.95 |   |   |   |   |
| LP-4119 | 2025-10-22 | ACTIVE | BUY | Caprock Nine Resources LLC | CFC-LP-114 | CR-MID | WTI | Holt Ranch CTB 2 / Martin Co. | 2026-10-01 | 10340 | -1.95 |   |   |   |   |
| LP-4120 | 2025-08-24 | ACTIVE | BUY | Caprock Nine Resources LLC | CFC-LP-114 | C-MID | WTI | Holt Ranch CTB 3 / Martin Co. | 2026-08-01 | 6400 | -1.35 |   |   |   |   |
| LP-4120 | 2025-08-24 | ACTIVE | BUY | Caprock Nine Resources LLC | CFC-LP-114 | C-MID | WTI | Holt Ranch CTB 3 / Martin Co. | 2026-09-01 | 6270 | -1.35 |   |   |   |   |
| LP-4120 | 2025-08-24 | ACTIVE | BUY | Caprock Nine Resources LLC | CFC-LP-114 | C-MID | WTI | Holt Ranch CTB 3 / Martin Co. | 2026-10-01 | 6140 | -1.35 |   |   |   |   |
| LP-4122 | 2025-08-06 | ACTIVE | BUY | Sandy Ford Oil Co. | CFC-LP-121 | CR-WTS | WTS | J.T. McElroy / Crane Co. | 2026-08-01 | 5300 | -2.8 |   |   |   |   |
| LP-4122 | 2025-08-06 | ACTIVE | BUY | Sandy Ford Oil Co. | CFC-LP-121 | CR-WTS | WTS | J.T. McElroy / Crane Co. | 2026-09-01 | 5180 | -2.8 |   |   |   |   |
| LP-4122 | 2025-08-06 | ACTIVE | BUY | Sandy Ford Oil Co. | CFC-LP-121 | CR-WTS | WTS | J.T. McElroy / Crane Co. | 2026-10-01 | 5070 | -2.8 |   |   |   |   |
| LP-4123 | 2025-05-05 | ACTIVE | BUY | Sandy Ford Oil Co. | CFC-LP-121 | CR-WTS | WTS | J.T. McElroy -B- / Crane Co. | 2026-08-01 | 3900 | -2.8 |   |   |   |   |
| LP-4123 | 2025-05-05 | ACTIVE | BUY | Sandy Ford Oil Co. | CFC-LP-121 | CR-WTS | WTS | J.T. McElroy -B- / Crane Co. | 2026-09-01 | 3840 | -2.8 |   |   |   |   |
| LP-4123 | 2025-05-05 | ACTIVE | BUY | Sandy Ford Oil Co. | CFC-LP-121 | CR-WTS | WTS | J.T. McElroy -B- / Crane Co. | 2026-10-01 | 3780 | -2.8 |   |   |   |   |
| LP-4124 | 2025-02-25 | ACTIVE | BUY | Sandy Ford Oil Co. | CFC-LP-121 | CR-WTS | WTS | Waddell Tr. 6 / Crane Co. | 2026-08-01 | 4400 | -2.8 |   |   |   |   |
| LP-4124 | 2025-02-25 | ACTIVE | BUY | Sandy Ford Oil Co. | CFC-LP-121 | CR-WTS | WTS | Waddell Tr. 6 / Crane Co. | 2026-09-01 | 4310 | -2.8 |   |   |   |   |
| LP-4124 | 2025-02-25 | ACTIVE | BUY | Sandy Ford Oil Co. | CFC-LP-121 | CR-WTS | WTS | Waddell Tr. 6 / Crane Co. | 2026-10-01 | 4230 | -2.8 |   |   |   |   |
| LP-4126 | 2025-04-23 | ACTIVE | BUY | Sandy Ford Oil Co. | CFC-LP-121 | PB | WTS | Waddell Tr. 11 / Crane Co. | 2026-08-01 | 2100 | -1.25 |   |   |   |   |
| LP-4126 | 2025-04-23 | ACTIVE | BUY | Sandy Ford Oil Co. | CFC-LP-121 | PB | WTS | Waddell Tr. 11 / Crane Co. | 2026-09-01 | 2070 | -1.25 |   |   |   |   |
| LP-4126 | 2025-04-23 | ACTIVE | BUY | Sandy Ford Oil Co. | CFC-LP-121 | PB | WTS | Waddell Tr. 11 / Crane Co. | 2026-10-01 | 2040 | -1.25 |   |   |   |   |
| LP-4127 | 2025-06-13 | ACTIVE | BUY | Three Bar Petroleum Inc. | CFC-LP-128 | CR-WTS | WTS | Cowden South / Ector Co. | 2026-08-01 | 6200 | -2.7 |   |   |   |   |
| LP-4127 | 2025-06-13 | ACTIVE | BUY | Three Bar Petroleum Inc. | CFC-LP-128 | CR-WTS | WTS | Cowden South / Ector Co. | 2026-09-01 | 6190 | -2.7 |   |   |   |   |
| LP-4127 | 2025-06-13 | ACTIVE | BUY | Three Bar Petroleum Inc. | CFC-LP-128 | CR-WTS | WTS | Cowden South / Ector Co. | 2026-10-01 | 6180 | -2.7 |   |   |   |   |
| LP-4129 | 2025-09-24 | ACTIVE | BUY | Three Bar Petroleum Inc. | CFC-LP-128 | PB | WTS | Cowden South Flank / Ector Co. | 2026-08-01 | 1700 | -1.1 |   |   |   |   |
| LP-4129 | 2025-09-24 | ACTIVE | BUY | Three Bar Petroleum Inc. | CFC-LP-128 | PB | WTS | Cowden South Flank / Ector Co. | 2026-09-01 | 1670 | -1.1 |   |   |   |   |
| LP-4129 | 2025-09-24 | ACTIVE | BUY | Three Bar Petroleum Inc. | CFC-LP-128 | PB | WTS | Cowden South Flank / Ector Co. | 2026-10-01 | 1640 | -1.1 |   |   |   |   |
| LP-4130 | 2025-03-21 | ACTIVE | BUY | Three Bar Petroleum Inc. | CFC-LP-128 | CR-WTS | WTS | TXL 22 / Ector Co. | 2026-08-01 | 3100 | -2.7 |   |   |   |   |

… (545 more rows and more columns in the original file)

**Sheet: Actuals**

| Actuals and remaining nominations, month in progress |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Paste the actuals file at A5 with its header. Columns J to N calculate. |   |   |   |   |   |   |   |   |   |   |   |   |
| PASTE AREA: A5 to H305 |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   | 205576 | 356074 |   |   |   |   | 561650 |   | -500 |
| DealID | DelMonth | Counterparty | R/D | MTD\_Actual\_bbl | Remaining\_Nom\_bbl | ActualsThru | Ticket\_Status | Month | Active deals matched (should be 1) | Month total (bbl) | Through date | Month total less contract volume |
| LP-4103 | 2026-08-01 | Pecan Draw Operating LLC | R | 3933 | 5630 | 2026-08-12 | est | 2026-08-01 | 1 | 9563 | 2026-08-12 | 263 |
| LP-4104 | 2026-08-01 | Pecan Draw Operating LLC | R | 4799 | 7860 | 2026-08-12 | final | 2026-08-01 | 1 | 12659 | 2026-08-12 | -541 |
| LP-4105 | 2026-08-01 | Pecan Draw Operating LLC | R | 2413 | 3830 | 2026-08-12 | final | 2026-08-01 | 1 | 6243 | 2026-08-12 | 143 |
| LP-4108 | 2026-08-01 | Pecan Draw Operating LLC | R | 1959 | 2820 | 2026-08-12 | final | 2026-08-01 | 1 | 4779 | 2026-08-12 | 79 |
| LP-4109 | 2026-08-01 | Mustang Mott Energy LP | R | 4267 | 6850 | 2026-08-12 | est | 2026-08-01 | 1 | 11117 | 2026-08-12 | -683 |
| LP-4110 | 2026-08-01 | Mustang Mott Energy LP | R | 3907 | 5580 | 2026-08-12 | final | 2026-08-01 | 1 | 9487 | 2026-08-12 | -413 |
| LP-4113 | 2026-08-01 | Mustang Mott Energy LP | R | 3040 | 4470 | 2026-08-12 | est | 2026-08-01 | 1 | 7510 | 2026-08-12 | 310 |
| LP-4115 | 2026-08-01 | Mustang Mott Energy LP | R | 2010 | 2930 | 2026-08-12 | final | 2026-08-01 | 1 | 4940 | 2026-08-12 | -260 |
| LP-4117 | 2026-08-01 | Caprock Nine Resources LLC | R | 4905 | 8700 | 2026-08-12 | final | 2026-08-01 | 1 | 13605 | 2026-08-12 | -495 |
| LP-4118 | 2026-08-01 | Caprock Nine Resources LLC | R | 3697 | 5310 | 2026-08-12 | est | 2026-08-01 | 1 | 9007 | 2026-08-12 | 407 |
| LP-4119 | 2026-08-01 | Caprock Nine Resources LLC | R | 3943 | 6840 | 2026-08-12 | final | 2026-08-01 | 1 | 10783 | 2026-08-12 | 383 |
| LP-4120 | 2026-08-01 | Caprock Nine Resources LLC | R | 2497 | 3790 | 2026-08-12 | final | 2026-08-01 | 1 | 6287 | 2026-08-12 | -113 |
| LP-4122 | 2026-08-01 | Sandy Ford Oil Co. | R | 2135 | 3280 | 2026-08-12 | final | 2026-08-01 | 1 | 5415 | 2026-08-12 | 115 |
| LP-4123 | 2026-08-01 | Sandy Ford Oil Co. | R | 1520 | 2270 | 2026-08-12 | final | 2026-08-01 | 1 | 3790 | 2026-08-12 | -110 |
| LP-4124 | 2026-08-01 | Sandy Ford Oil Co. | R | 1611 | 2760 | 2026-08-12 | final | 2026-08-01 | 1 | 4371 | 2026-08-12 | -29 |
| LP-4126 | 2026-08-01 | Sandy Ford Oil Co. | R | 826 | 1200 | 2026-08-12 | final | 2026-08-01 | 1 | 2026 | 2026-08-12 | -74 |
| LP-4127 | 2026-08-01 | Three Bar Petroleum Inc. | R | 2613 | 3870 | 2026-08-12 | final | 2026-08-01 | 1 | 6483 | 2026-08-12 | 283 |
| LP-4129 | 2026-08-01 | Three Bar Petroleum Inc. | R | 671 | 1020 | 2026-08-12 | final | 2026-08-01 | 1 | 1691 | 2026-08-12 | -9 |
| LP-4130 | 2026-08-01 | Three Bar Petroleum Inc. | R | 1141 | 1950 | 2026-08-12 | final | 2026-08-01 | 1 | 3091 | 2026-08-12 | -9 |
| LP-4131 | 2026-08-01 | Hollis &amp; Teague Production | R | 655 | 1140 | 2026-08-12 | final | 2026-08-01 | 1 | 1795 | 2026-08-12 | -105 |
| LP-4132 | 2026-08-01 | Hollis &amp; Teague Production | R | 427 | 750 | 2026-08-12 | est | 2026-08-01 | 1 | 1177 | 2026-08-12 | 27 |
| LP-4133 | 2026-08-01 | Hollis &amp; Teague Production | R | 1056 | 1540 | 2026-08-12 | final | 2026-08-01 | 1 | 2596 | 2026-08-12 | -4 |
| LP-4134 | 2026-08-01 | Hollis &amp; Teague Production | R | 576 | 910 | 2026-08-12 | final | 2026-08-01 | 1 | 1486 | 2026-08-12 | 36 |
| LP-4135 | 2026-08-01 | Mesquite Flat Operating | R | 3017 | 4340 | 2026-08-12 | final | 2026-08-01 | 1 | 7357 | 2026-08-12 | 57 |
| LP-4136 | 2026-08-01 | Mesquite Flat Operating | R | 1633 | 2650 | 2026-08-12 | final | 2026-08-01 | 1 | 4283 | 2026-08-12 | 183 |
| LP-4139 | 2026-08-01 | Mesquite Flat Operating | R | 1435 | 2070 | 2026-08-12 | final | 2026-08-01 | 1 | 3505 | 2026-08-12 | -95 |
| LP-4142 | 2026-08-01 | Concho Bluff Energy LLC | R | 4759 | 8140 | 2026-08-12 | final | 2026-08-01 | 1 | 12899 | 2026-08-12 | 299 |
| LP-4143 | 2026-08-01 | Concho Bluff Energy LLC | R | 4105 | 6990 | 2026-08-12 | final | 2026-08-01 | 1 | 11095 | 2026-08-12 | 195 |
| LP-4145 | 2026-08-01 | Concho Bluff Energy LLC | R | 3306 | 5540 | 2026-08-12 | final | 2026-08-01 | 1 | 8846 | 2026-08-12 | 46 |
| LP-4146 | 2026-08-01 | Concho Bluff Energy LLC | R | 2885 | 4280 | 2026-08-12 | final | 2026-08-01 | 1 | 7165 | 2026-08-12 | 265 |
| LP-4149 | 2026-08-01 | Yellow House Draw Oil &amp; Gas | R | 1128 | 1980 | 2026-08-12 | est | 2026-08-01 | 1 | 3108 | 2026-08-12 | -192 |
| LP-4150 | 2026-08-01 | Yellow House Draw Oil &amp; Gas | R | 633 | 1030 | 2026-08-12 | final | 2026-08-01 | 1 | 1663 | 2026-08-12 | 63 |
| LP-4151 | 2026-08-01 | Big Lake Royalty &amp; Operating | R | 2343 | 3370 | 2026-08-12 | final | 2026-08-01 | 1 | 5713 | 2026-08-12 | -87 |
| LP-4152 | 2026-08-01 | Big Lake Royalty &amp; Operating | R | 1965 | 3230 | 2026-08-12 | final | 2026-08-01 | 1 | 5195 | 2026-08-12 | 95 |
| LP-4155 | 2026-08-01 | Big Lake Royalty &amp; Operating | R | 1079 | 1770 | 2026-08-12 | final | 2026-08-01 | 1 | 2849 | 2026-08-12 | -51 |
| LP-4157 | 2026-08-01 | Stiles Creek Exploration | R | 2475 | 3850 | 2026-08-12 | final | 2026-08-01 | 1 | 6325 | 2026-08-12 | -275 |
| LP-4160 | 2026-08-01 | Stiles Creek Exploration | R | 1908 | 2770 | 2026-08-12 | final | 2026-08-01 | 1 | 4678 | 2026-08-12 | -222 |
| LP-4161 | 2026-08-01 | Stiles Creek Exploration | R | 2268 | 3230 | 2026-08-12 | final | 2026-08-01 | 1 | 5498 | 2026-08-12 | -2 |
| LP-4162 | 2026-08-01 | Wink Station Partners LP | R | 475 | 730 | 2026-08-12 | final | 2026-08-01 | 1 | 1205 | 2026-08-12 | -45 |
| LP-4163 | 2026-08-01 | Wink Station Partners LP | R | 1485 | 2380 | 2026-08-12 | final | 2026-08-01 | 1 | 3865 | 2026-08-12 | 65 |
| PH-4166 | 2026-08-01 | Llano Breaks Trading LLC | R | 5768 | 9732 | 2026-08-12 | final | 2026-08-01 | 1 | 15500 | 2026-08-12 | 0 |
| PH-4168 | 2026-08-01 | Alamito Creek Supply LP | R | 3371 | 5929 | 2026-08-12 | final | 2026-08-01 | 1 | 9300 | 2026-08-12 | 0 |
| PH-4172 | 2026-08-01 | Stiles Creek Exploration | R | 1641 | 2359 | 2026-08-12 | est | 2026-08-01 | 1 | 4000 | 2026-08-12 | 0 |
| PH-4173 | 2026-08-01 | Big Lake Royalty &amp; Operating | R | 1140 | 1860 | 2026-08-12 | final | 2026-08-01 | 1 | 3000 | 2026-08-12 | 0 |
| PH-4175 | 2026-08-01 | Cedar Lomas Crude LLC | R | 5992 | 9508 | 2026-08-12 | est | 2026-08-01 | 1 | 15500 | 2026-08-12 | 0 |
| PH-4178 | 2026-08-01 | Cedar Lomas Crude LLC | D | 5595 | 9905 | 2026-08-12 | est | 2026-08-01 | 1 | 15500 | 2026-08-12 | 0 |
| PH-4184 | 2026-08-01 | Galena Reach Refining LP | D | 40219 | 68281 | 2026-08-12 | final | 2026-08-01 | 1 | 108500 | 2026-08-12 | 0 |
| PH-4186 | 2026-08-01 | Old River Refining Co. | D | 18358 | 28142 | 2026-08-12 | final | 2026-08-01 | 1 | 46500 | 2026-08-12 | 0 |
| PH-4187 | 2026-08-01 | Point Bolivar Fuels LLC | D | 11233 | 19767 | 2026-08-12 | final | 2026-08-01 | 1 | 31000 | 2026-08-12 | 0 |
| PH-4190 | 2026-08-01 | Tres Hermanas Asphalt &amp; Refining | D | 9815 | 14985 | 2026-08-12 | final | 2026-08-01 | 1 | 24800 | 2026-08-12 | 0 |
| PH-4193 | 2026-08-01 | Amistad Gulf Supply LP | D | 10944 | 16956 | 2026-08-12 | est | 2026-08-01 | 1 | 27900 | 2026-08-12 | 0 |
| PH-4194 | 2026-08-01 | Sabine Reach Marine Fuels | D | 0 | 25000 | 2026-08-12 | final | 2026-08-01 | 1 | 25000 | 2026-08-12 | 0 |

… (182 more rows in the original file)

**Sheet: Stock**

| Stock |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Paste the whole stock report (A1:I60) as values at A5. Columns K to O calculate. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| PASTE AREA: A5 to I64 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   | Read as | Working barrels, ours (signed) | Line fill and tank bottoms | Held for others | Month (carried in the nearest contract if earlier) | Exchange balance (signed) |   |
| CYPRESS FORK CRUDE MARKETING, LLC |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   | 0 | Exchange agreement |
| Crude stock report - close of business Wednesday 12-Aug-2026 (bbl, net at 60F) |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   | 0 | CFC-EX-004 |
| Prepared: B. Jenkins 8/12 6:40 PM      Gauges 5:00 PM CT |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   | 0 |   |
|   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   | 0 |   |
| Location | Type | Grade | Gross on gauge / meter | Held for others | Company barrels | of which line fill / tank bottoms | Working barrels | Remarks |   | 0 | 0 | 0 |   | 0 |   |
| Cactus Jct., Midland - tank 6 (leased) | Tank | WTI | 21350 | 5200 | 16150 | 3100 | 13050 | 5,200 bbl belong to Alamito Creek Supply, storage customer | STOCK | 13050 | 3100 | 5200 | 2026-08-01 | 0 |   |
| Reagan Co. truck station | Tank | WTI | 4180 | 0 | 4180 | 900 | 3280 |   | STOCK | 3280 | 900 | 0 | 2026-08-01 | 0 |   |
| Crane truck station | Tank | WTS | 3620 | 0 | 3620 | 700 | 2920 | Tk 2 out of service thru 8/21 | STOCK | 2920 | 700 | 0 | 2026-08-01 | 0 | 62000 |
| Tejas Norte Pipeline - line fill | Pipeline | WTI | 16200 | 0 | 16200 | 16200 | 0 | Per carrier statement 7/31; tariff min. volume | STOCK | 0 | 16200 | 0 | 2026-08-01 | 0 | 5200 |
| Tejas Norte Pipeline - batch TN-0817 | In transit | WTI | 11900 | 0 | 11900 | 0 | 11900 | ETA East Hub 8/17 | STOCK | 11900 | 0 | 0 | 2026-08-01 | 0 | 22800 |
| Trucks in transit | In transit | WTI | 1240 | 0 | 1240 | 0 | 1240 | 7 loads | STOCK | 1240 | 0 | 0 | 2026-08-01 | 0 | 109412 |
| Juliff Jct., Houston - tank 112 (leased) | Tank | WTI | 8710 | 0 | 8710 | 1900 | 6810 |   | STOCK | 6810 | 1900 | 0 | 2026-08-01 | 0 | -96164 |
| Total |   |   | 67200 | 5200 | 62000 | 22800 | 39200 |   |   | 0 | 0 | 0 |   | 0 | 67200 |
|   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   | 0 |   |
| August roll-forward, Company barrels |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   | 0 |   |
| Opening stock 1-Aug (7:00 AM) |   |   | 43064 |   |   |   |   |   |   | 0 | 0 | 0 |   | 0 |   |
| Receipts MTD |   |   | 109412 |   |   |   |   |   |   | 0 | 0 | 0 |   | 0 |   |
| Barrels received on exchange (see below) |   |   | 6000 |   |   |   |   |   |   | 0 | 0 | 0 |   | 0 |   |
| Deliveries MTD |   |   | -96164 |   |   |   |   |   |   | 0 | 0 | 0 |   | 0 |   |
| Gain/(loss) and measurement |   |   | -312 |   |   |   |   |   |   | 0 | 0 | 0 |   | 0 |   |
| Closing stock 12-Aug |   |   | 62000 |   |   |   |   |   |   | 0 | 0 | 0 |   | 0 |   |
|   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   | 0 |   |
| Exchange balances (settled in kind) |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   | 0 |   |
| Partner | Agreement | Grade | Due to / (due from) partner, bbl |   |   |   |   | Remarks |   | 0 | 0 | 0 |   | 0 |   |
| Cedar Lomas Crude LLC | CFC-EX-004 | WTI | 6000 |   |   |   |   | Borrowed 8/5 to make Tejas Norte batch. Return Midland, first half September. Barrels are in the stock above. | EXCH | 0 | 0 | 0 | 2026-09-01 | -6000 |   |
|   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   | 0 |   |
|   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   | 0 |   |
|   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   | 0 |   |
|   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   | 0 |   |
|   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   | 0 |   |
|   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   | 0 |   |
|   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   | 0 |   |
|   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   | 0 |   |
|   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   | 0 |   |
|   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   | 0 |   |
|   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   | 0 |   |
|   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   | 0 |   |
|   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   | 0 |   |
|   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   | 0 |   |
|   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   | 0 |   |
|   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   | 0 |   |
|   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   | 0 |   |
|   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   | 0 |   |
|   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   | 0 |   |
|   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   | 0 |   |
|   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   | 0 |   |
|   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   | 0 |   |
|   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   | 0 |   |
|   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   | 0 |   |
|   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   | 0 |   |
|   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   | 0 |   |
|   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   | 0 |   |
|   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   | 0 |   |
|   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   | 0 |   |
|   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   | 0 |   |
|   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   | 0 |   |

… (5 more rows and more columns in the original file)

**Sheet: Futures**

| Futures and swaps |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Type from the broker statement and swap confirms. WTT and HTT are basis only: they never enter the flat price number. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Statement date |   | 2026-08-12 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Total initial margin, per broker (\$) |   | 499380 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Excess equity, per broker (\$) |   | 221125 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Open position lines, as listed on the statement |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Trade date | Long (lots) | Short (lots) | Product (CL, CS, WTT, HTT) | Month | Trade price | Settle |   | Contract month | Net bbl | Last day it prices | Status | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 |
| 2026-07-21 |   | 12 | CL | 2026-10-01 | 63.47 | 64.32 |   | 2026-10-01 | -12000 | 2026-09-22 | Open | 0 | -12000 | 0 | 0 |
| 2026-07-29 |   | 11 | CL | 2026-10-01 | 62.77 | 64.32 |   | 2026-10-01 | -11000 | 2026-09-22 | Open | 0 | -11000 | 0 | 0 |
| 2026-08-05 |   | 8 | CL | 2026-10-01 | 65.03 | 64.32 |   | 2026-10-01 | -8000 | 2026-09-22 | Open | 0 | -8000 | 0 | 0 |
| 2026-06-11 |   | 11 | CL | 2026-11-01 | 65.4 | 64.03 |   | 2026-11-01 | -11000 | 2026-10-20 | Open | 0 | 0 | -11000 | 0 |
| 2026-07-29 |   | 7 | CL | 2026-11-01 | 62.61 | 64.03 |   | 2026-11-01 | -7000 | 2026-10-20 | Open | 0 | 0 | -7000 | 0 |
| 2026-05-07 |   | 7 | CL | 2026-12-01 | 64.55 | 63.81 |   | 2026-12-01 | -7000 | 2026-11-20 | Open | 0 | 0 | 0 | -7000 |
| 2026-08-03 |   | 8 | CS | 2026-09-01 | 65.25 | 64.24 |   | 2026-09-01 | -8000 | 2026-09-30 | Open | 0 | -5714.29 | -2285.71 | 0 |
| 2026-07-14 | 20 |   | WTT | 2026-09-01 | 0.81 | 0.92 |   | 2026-09-01 | 20000 | 2026-08-25 | Open | 0 | 0 | 0 | 0 |
| 2026-07-30 | 35 |   | WTT | 2026-10-01 | 0.84 | 0.88 |   | 2026-10-01 | 35000 | 2026-09-25 | Open | 0 | 0 | 0 | 0 |
| 2026-08-06 | 25 |   | WTT | 2026-10-01 | 0.9 | 0.88 |   | 2026-10-01 | 25000 | 2026-09-25 | Open | 0 | 0 | 0 | 0 |
| 2026-07-14 |   | 15 | HTT | 2026-09-01 | 1.29 | 1.34 |   | 2026-09-01 | -15000 | 2026-08-25 | Open | 0 | 0 | 0 | 0 |
| 2026-07-30 |   | 25 | HTT | 2026-10-01 | 1.36 | 1.31 |   | 2026-10-01 | -25000 | 2026-09-25 | Open | 0 | 0 | 0 | 0 |
| 2026-08-06 |   | 15 | HTT | 2026-10-01 | 1.33 | 1.31 |   | 2026-10-01 | -15000 | 2026-09-25 | Open | 0 | 0 | 0 | 0 |
|   |   |   |   |   |   |   |   |   |   |   | Total | 0 | -36714.3 | -20285.7 | -7000 |
| 2. Initial margin by contract month, as listed on the statement |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Product | Month | Net lots (short negative) | Initial margin per lot (\$) | Initial margin, per broker (\$) |   | Contract month | Net lots from lines above | Difference (lots) | Margin recalculated (\$) | Difference (\$) | Last day held |   |   |   |   |
| CL | 2026-10-01 | -31 | 6150 | 190650 |   | 2026-10-01 | -31 | 0 | 190650 | 0 | 2026-09-22 |   |   |   |   |
| CL | 2026-11-01 | -18 | 5980 | 107640 |   | 2026-11-01 | -18 | 0 | 107640 | 0 | 2026-10-20 |   |   |   |   |
| CL | 2026-12-01 | -7 | 5820 | 40740 |   | 2026-12-01 | -7 | 0 | 40740 | 0 | 2026-11-20 |   |   |   |   |
| CS | 2026-09-01 | -8 | 5700 | 45600 |   | 2026-09-01 | -8 | 0 | 45600 | 0 | 2026-09-30 |   |   |   |   |
| WTT | 2026-09-01 | 20 | 850 | 17000 |   | 2026-09-01 | 20 | 0 | 17000 | 0 | 2026-08-25 |   |   |   |   |
| WTT | 2026-10-01 | 60 | 850 | 51000 |   | 2026-10-01 | 60 | 0 | 51000 | 0 | 2026-09-25 |   |   |   |   |
| HTT | 2026-09-01 | -15 | 850 | 12750 |   | 2026-09-01 | -15 | 0 | 12750 | 0 | 2026-08-25 |   |   |   |   |
| HTT | 2026-10-01 | -40 | 850 | 34000 |   | 2026-10-01 | -40 | 0 | 34000 | 0 | 2026-09-25 |   |   |   |   |
|   |   |   |   |   |   | 00:00 | 0 | 0 | 0 | 0 | 00:00 |   |   |   |   |
|   |   |   |   |   |   | 00:00 | 0 | 0 | 0 | 0 | 00:00 |   |   |   |   |
|   |   |   |   |   |   | 00:00 | 0 | 0 | 0 | 0 | 00:00 |   |   |   |   |
|   |   |   |   |   |   | 00:00 | 0 | 0 | 0 | 0 | 00:00 |   |   |   |   |
|   |   |   |   |   |   | 00:00 | 0 | 0 | 0 | 0 | 00:00 |   |   |   |   |
|   |   |   |   |   |   | 00:00 | 0 | 0 | 0 | 0 | 00:00 |   |   |   |   |
|   |   |   |   |   |   | 00:00 | 0 | 0 | 0 | 0 | 00:00 |   |   |   |   |
|   |   |   |   |   |   | 00:00 | 0 | 0 | 0 | 0 | 00:00 |   |   |   |   |
|   |   |   |   |   |   | 00:00 | 0 | 0 | 0 | 0 | 00:00 |   |   |   |   |
|   |   |   |   |   |   | 00:00 | 0 | 0 | 0 | 0 | 00:00 |   |   |   |   |
|   |   |   |   |   |   | 00:00 | 0 | 0 | 0 | 0 | 00:00 |   |   |   |   |
|   |   |   |   |   |   | 00:00 | 0 | 0 | 0 | 0 | 00:00 |   |   |   |   |
|   |   |   |   | 499380 |   |   | Total |   | 499380 |   |   |   |   |   |   |
| 3. Swaps, from the signed confirms (not on the broker statement) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Reference | Counterparty | Type (CMA or ROLL) | Month | Barrels | We pay (FIXED or FLOATING) | Fixed price |   | Trade date | Contract month | Net bbl (long +) | Month no. | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 |
| HP-26-40718 | Harbor Point | CMA | 2026-08-01 | 30000 | FIXED | 64.02 |   | 2026-07-24 | 2026-08-01 | 30000 | 1 | 8571.43 | 10000 | 0 | 0 |
| HP-26-40719 | Harbor Point | ROLL | 2026-09-01 | 50000 | FIXED | 0.44 |   | 2026-07-24 | 2026-09-01 | 50000 | 2 | 13636.4 | -9091.36 | -4545 | 0 |
|   |   |   |   |   |   |   |   |   |   |   | Total | 22207.8 | 908.636 | -4545 | 0 |

… (more columns in the original file)

**Sheet: Factors**

| Factors: how much of each price is still open |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Share of one barrel's price that will be set by settlements after the report date, by NYMEX contract. Deals multiply their volume by these. |   |   |   |   |   |   |   |   |   |   |
| Month in progress |   | 2026-08-01 |   |   |   |   |   |   |   |   |
|   |   |   | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| Contract ladder (first = nearest contract still trading after the close) |   |   | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 | 2027-01-01 | 2027-02-01 | 2027-03-01 | 2027-04-01 |
| CMA: NYMEX prompt-contract average over the delivery month | No. | Days open | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 | 2027-01-01 | 2027-02-01 | 2027-03-01 | 2027-04-01 |
| 2026-08-01 | 1 | 13 of 21 | 0.2857 | 0.3333 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-01 | 2 | 21 of 21 | 0 | 0.7143 | 0.2857 | 0 | 0 | 0 | 0 | 0 |
| 2026-10-01 | 3 | 22 of 22 | 0 | 0 | 0.6364 | 0.3636 | 0 | 0 | 0 | 0 |
| 2026-11-01 | 4 | 20 of 20 | 0 | 0 | 0 | 0.75 | 0.25 | 0 | 0 | 0 |
| 2026-12-01 | 5 | 22 of 22 | 0 | 0 | 0 | 0 | 0.6818 | 0.3182 | 0 | 0 |
| 2027-01-01 | 6 | 19 of 19 | 0 | 0 | 0 | 0 | 0 | 0.6316 | 0.3684 | 0 |
| 2027-02-01 | 7 | 19 of 19 | 0 | 0 | 0 | 0 | 0 | 0 | 0.7895 | 0.2105 |
| 2027-03-01 | 8 | 22 of 22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.7273 |
| ROLL: added to CMA on codes with a Roll. Nets to zero across months | No. | Days open | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 | 2027-01-01 | 2027-02-01 | 2027-03-01 | 2027-04-01 |
| 2026-08-01 | 1 | 0 of 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-01 | 2 | 6 of 22 | 0.2727 | -0.1818 | -0.0909 | 0 | 0 | 0 | 0 | 0 |
| 2026-10-01 | 3 | 22 of 22 | 0 | 1 | -0.6667 | -0.3333 | 0 | 0 | 0 | 0 |
| 2026-11-01 | 4 | 20 of 20 | 0 | 0 | 1 | -0.6667 | -0.3333 | 0 | 0 | 0 |
| 2026-12-01 | 5 | 23 of 23 | 0 | 0 | 0 | 1 | -0.6667 | -0.3333 | 0 | 0 |
| 2027-01-01 | 6 | 20 of 20 | 0 | 0 | 0 | 0 | 1 | -0.6667 | -0.3333 | 0 |
| 2027-02-01 | 7 | 19 of 19 | 0 | 0 | 0 | 0 | 0 | 1 | -0.6667 | -0.3333 |
| 2027-03-01 | 8 | 22 of 22 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | -0.6667 |
| TM: average of the delivery-month contract while it is prompt | No. | Days open | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 | 2027-01-01 | 2027-02-01 | 2027-03-01 | 2027-04-01 |
| 2026-08-01 | 1 | 0 of 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-01 | 2 | 6 of 22 | 0.2727 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-10-01 | 3 | 22 of 22 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-11-01 | 4 | 20 of 20 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-01 | 5 | 23 of 23 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 2027-01-01 | 6 | 20 of 20 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| 2027-02-01 | 7 | 19 of 19 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| 2027-03-01 | 8 | 22 of 22 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| POST: posted price, calendar days, weekends and holidays carry the last posting | No. | Days open | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 | 2027-01-01 | 2027-02-01 | 2027-03-01 | 2027-04-01 |
| 2026-08-01 | 1 | 19 of 31 | 0.2581 | 0.3548 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-01 | 2 | 30 of 30 | 0 | 0.7333 | 0.2667 | 0 | 0 | 0 | 0 | 0 |
| 2026-10-01 | 3 | 31 of 31 | 0 | 0 | 0.6452 | 0.3548 | 0 | 0 | 0 | 0 |
| 2026-11-01 | 4 | 30 of 30 | 0 | 0 | 0 | 0.7333 | 0.2667 | 0 | 0 | 0 |
| 2026-12-01 | 5 | 31 of 31 | 0 | 0 | 0 | 0 | 0.6774 | 0.3226 | 0 | 0 |
| 2027-01-01 | 6 | 31 of 31 | 0 | 0 | 0 | 0 | 0 | 0.6452 | 0.3548 | 0 |
| 2027-02-01 | 7 | 28 of 28 | 0 | 0 | 0 | 0 | 0 | 0 | 0.7857 | 0.2143 |
| 2027-03-01 | 8 | 31 of 31 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.7097 |
| ARGUS INDEX: share of the trade month still to be published | No. | Days open | Open share |   |   |   |   |   |   |   |
| 2026-08-01 | 1 | 0 of 20 | 0 |   |   |   |   |   |   |   |
| 2026-09-01 | 2 | 9 of 22 | 0.4091 |   |   |   |   |   |   |   |
| 2026-10-01 | 3 | 22 of 22 | 1 |   |   |   |   |   |   |   |
| 2026-11-01 | 4 | 20 of 20 | 1 |   |   |   |   |   |   |   |
| 2026-12-01 | 5 | 23 of 23 | 1 |   |   |   |   |   |   |   |
| 2027-01-01 | 6 | 20 of 20 | 1 |   |   |   |   |   |   |   |
| 2027-02-01 | 7 | 19 of 19 | 1 |   |   |   |   |   |   |   |
| 2027-03-01 | 8 | 22 of 22 | 1 |   |   |   |   |   |   |   |
| Barrels pricing in each month, all sources (deals, CS futures, swaps). Feeds the day-by-day schedule on Calendar |   |   | CMA | ROLL | TM | POST | Argus MID | Argus HOU | Argus WTS |   |
| 2026-06-01 |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| 2026-07-01 |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| 2026-08-01 |   |   | -27203 | -6320 | 52700 | -16747 | -235553 | 201500 | 1650 |   |
| 2026-09-01 |   |   | -56140 | 52030 | 63000 | -16830 | -215590 | 213000 | -7550 |   |
| 2026-10-01 |   |   | -33930 | 15820 | 62000 | -16600 | -174910 | 180100 | 2580 |   |
| 2026-11-01 |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| 2026-12-01 |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| 2027-01-01 |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| 2027-02-01 |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |

… (16 more rows in the original file)

**Sheet: Calendar**

| Calendar and daily pricing schedule |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per calendar day. Right side: barrels whose price is set by that day's settlement (plus = long exposure that ends that day). Forward adds up the days still ahead. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Trading day? | Trading day no. | Prompt contract | Calendar month | Posting in effect from | Contract behind the posting | Argus trade month for delivery | CMA | TM | Barge (BL5) | Roll, front month | Posted price (by posting day) | Argus MID | Argus HOU | Argus WTS |
| 2026-06-01 | 1 | 1 | 2026-07-01 | 2026-06-01 | 2026-06-01 | 2026-07-01 | 2026-07-01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-06-02 | 1 | 2 | 2026-07-01 | 2026-06-01 | 2026-06-02 | 2026-07-01 | 2026-07-01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-06-03 | 1 | 3 | 2026-07-01 | 2026-06-01 | 2026-06-03 | 2026-07-01 | 2026-07-01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-06-04 | 1 | 4 | 2026-07-01 | 2026-06-01 | 2026-06-04 | 2026-07-01 | 2026-07-01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-06-05 | 1 | 5 | 2026-07-01 | 2026-06-01 | 2026-06-05 | 2026-07-01 | 2026-07-01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-06-06 | 0 | 5 | 2026-07-01 | 2026-06-01 | 2026-06-05 | 2026-07-01 |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-06-07 | 0 | 5 | 2026-07-01 | 2026-06-01 | 2026-06-05 | 2026-07-01 |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-06-08 | 1 | 6 | 2026-07-01 | 2026-06-01 | 2026-06-08 | 2026-07-01 | 2026-07-01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-06-09 | 1 | 7 | 2026-07-01 | 2026-06-01 | 2026-06-09 | 2026-07-01 | 2026-07-01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-06-10 | 1 | 8 | 2026-07-01 | 2026-06-01 | 2026-06-10 | 2026-07-01 | 2026-07-01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-06-11 | 1 | 9 | 2026-07-01 | 2026-06-01 | 2026-06-11 | 2026-07-01 | 2026-07-01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-06-12 | 1 | 10 | 2026-07-01 | 2026-06-01 | 2026-06-12 | 2026-07-01 | 2026-07-01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-06-13 | 0 | 10 | 2026-07-01 | 2026-06-01 | 2026-06-12 | 2026-07-01 |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-06-14 | 0 | 10 | 2026-07-01 | 2026-06-01 | 2026-06-12 | 2026-07-01 |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-06-15 | 1 | 11 | 2026-07-01 | 2026-06-01 | 2026-06-15 | 2026-07-01 | 2026-07-01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-06-16 | 1 | 12 | 2026-07-01 | 2026-06-01 | 2026-06-16 | 2026-07-01 | 2026-07-01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-06-17 | 1 | 13 | 2026-07-01 | 2026-06-01 | 2026-06-17 | 2026-07-01 | 2026-07-01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-06-18 | 1 | 14 | 2026-07-01 | 2026-06-01 | 2026-06-18 | 2026-07-01 | 2026-07-01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-06-19 | 0 | 14 | 2026-07-01 | 2026-06-01 | 2026-06-18 | 2026-07-01 |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-06-20 | 0 | 14 | 2026-07-01 | 2026-06-01 | 2026-06-18 | 2026-07-01 |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-06-21 | 0 | 14 | 2026-07-01 | 2026-06-01 | 2026-06-18 | 2026-07-01 |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-06-22 | 1 | 15 | 2026-07-01 | 2026-06-01 | 2026-06-22 | 2026-07-01 | 2026-07-01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-06-23 | 1 | 16 | 2026-08-01 | 2026-06-01 | 2026-06-23 | 2026-08-01 | 2026-07-01 | 0 | 2635 | 0 | -316 | 0 | 0 | 0 | 0 |
| 2026-06-24 | 1 | 17 | 2026-08-01 | 2026-06-01 | 2026-06-24 | 2026-08-01 | 2026-07-01 | 0 | 2635 | 0 | -316 | 0 | 0 | 0 | 0 |
| 2026-06-25 | 1 | 18 | 2026-08-01 | 2026-06-01 | 2026-06-25 | 2026-08-01 | 2026-07-01 | 0 | 2635 | 0 | -316 | 0 | 0 | 0 | 0 |
| 2026-06-26 | 1 | 19 | 2026-08-01 | 2026-06-01 | 2026-06-26 | 2026-08-01 | 2026-08-01 | 0 | 2635 | 0 | -316 | 0 | -11777.6 | 10075 | 82.5 |
| 2026-06-27 | 0 | 19 | 2026-08-01 | 2026-06-01 | 2026-06-26 | 2026-08-01 |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-06-28 | 0 | 19 | 2026-08-01 | 2026-06-01 | 2026-06-26 | 2026-08-01 |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-06-29 | 1 | 20 | 2026-08-01 | 2026-06-01 | 2026-06-29 | 2026-08-01 | 2026-08-01 | 0 | 2635 | 0 | -316 | 0 | -11777.6 | 10075 | 82.5 |
| 2026-06-30 | 1 | 21 | 2026-08-01 | 2026-06-01 | 2026-06-30 | 2026-08-01 | 2026-08-01 | 0 | 2635 | 0 | -316 | 0 | -11777.6 | 10075 | 82.5 |
| 2026-07-01 | 1 | 22 | 2026-08-01 | 2026-07-01 | 2026-07-01 | 2026-08-01 | 2026-08-01 | 0 | 2635 | 0 | -316 | 0 | -11777.6 | 10075 | 82.5 |
| 2026-07-02 | 1 | 23 | 2026-08-01 | 2026-07-01 | 2026-07-02 | 2026-08-01 | 2026-08-01 | 0 | 2635 | 0 | -316 | 0 | -11777.6 | 10075 | 82.5 |
| 2026-07-03 | 0 | 23 | 2026-08-01 | 2026-07-01 | 2026-07-02 | 2026-08-01 |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-07-04 | 0 | 23 | 2026-08-01 | 2026-07-01 | 2026-07-02 | 2026-08-01 |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-07-05 | 0 | 23 | 2026-08-01 | 2026-07-01 | 2026-07-02 | 2026-08-01 |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-07-06 | 1 | 24 | 2026-08-01 | 2026-07-01 | 2026-07-06 | 2026-08-01 | 2026-08-01 | 0 | 2635 | 0 | -316 | 0 | -11777.6 | 10075 | 82.5 |
| 2026-07-07 | 1 | 25 | 2026-08-01 | 2026-07-01 | 2026-07-07 | 2026-08-01 | 2026-08-01 | 0 | 2635 | 0 | -316 | 0 | -11777.6 | 10075 | 82.5 |
| 2026-07-08 | 1 | 26 | 2026-08-01 | 2026-07-01 | 2026-07-08 | 2026-08-01 | 2026-08-01 | 0 | 2635 | 0 | -316 | 0 | -11777.6 | 10075 | 82.5 |
| 2026-07-09 | 1 | 27 | 2026-08-01 | 2026-07-01 | 2026-07-09 | 2026-08-01 | 2026-08-01 | 0 | 2635 | 0 | -316 | 0 | -11777.6 | 10075 | 82.5 |
| 2026-07-10 | 1 | 28 | 2026-08-01 | 2026-07-01 | 2026-07-10 | 2026-08-01 | 2026-08-01 | 0 | 2635 | 0 | -316 | 0 | -11777.6 | 10075 | 82.5 |
| 2026-07-11 | 0 | 28 | 2026-08-01 | 2026-07-01 | 2026-07-10 | 2026-08-01 |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-07-12 | 0 | 28 | 2026-08-01 | 2026-07-01 | 2026-07-10 | 2026-08-01 |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-07-13 | 1 | 29 | 2026-08-01 | 2026-07-01 | 2026-07-13 | 2026-08-01 | 2026-08-01 | 0 | 2635 | 0 | -316 | 0 | -11777.6 | 10075 | 82.5 |
| 2026-07-14 | 1 | 30 | 2026-08-01 | 2026-07-01 | 2026-07-14 | 2026-08-01 | 2026-08-01 | 0 | 2635 | 0 | -316 | 0 | -11777.6 | 10075 | 82.5 |
| 2026-07-15 | 1 | 31 | 2026-08-01 | 2026-07-01 | 2026-07-15 | 2026-08-01 | 2026-08-01 | 0 | 2635 | 0 | -316 | 0 | -11777.6 | 10075 | 82.5 |
| 2026-07-16 | 1 | 32 | 2026-08-01 | 2026-07-01 | 2026-07-16 | 2026-08-01 | 2026-08-01 | 0 | 2635 | 0 | -316 | 0 | -11777.6 | 10075 | 82.5 |
| 2026-07-17 | 1 | 33 | 2026-08-01 | 2026-07-01 | 2026-07-17 | 2026-08-01 | 2026-08-01 | 0 | 2635 | 0 | -316 | 0 | -11777.6 | 10075 | 82.5 |
| 2026-07-18 | 0 | 33 | 2026-08-01 | 2026-07-01 | 2026-07-17 | 2026-08-01 |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-07-19 | 0 | 33 | 2026-08-01 | 2026-07-01 | 2026-07-17 | 2026-08-01 |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-07-20 | 1 | 34 | 2026-08-01 | 2026-07-01 | 2026-07-20 | 2026-08-01 | 2026-08-01 | 0 | 2635 | 0 | -316 | 0 | -11777.6 | 10075 | 82.5 |
| 2026-07-21 | 1 | 35 | 2026-08-01 | 2026-07-01 | 2026-07-21 | 2026-08-01 | 2026-08-01 | 0 | 2635 | 0 | -316 | 0 | -11777.6 | 10075 | 82.5 |
| 2026-07-22 | 1 | 36 | 2026-09-01 | 2026-07-01 | 2026-07-22 | 2026-09-01 | 2026-08-01 | 0 | 2863.64 | 0 | 2365 | 0 | -11777.6 | 10075 | 82.5 |
| 2026-07-23 | 1 | 37 | 2026-09-01 | 2026-07-01 | 2026-07-23 | 2026-09-01 | 2026-08-01 | 0 | 2863.64 | 0 | 2365 | 0 | -11777.6 | 10075 | 82.5 |
| 2026-07-24 | 1 | 38 | 2026-09-01 | 2026-07-01 | 2026-07-24 | 2026-09-01 | 2026-08-01 | 0 | 2863.64 | 0 | 2365 | 0 | -11777.6 | 10075 | 82.5 |
| 2026-07-25 | 0 | 38 | 2026-09-01 | 2026-07-01 | 2026-07-24 | 2026-09-01 |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-07-26 | 0 | 38 | 2026-09-01 | 2026-07-01 | 2026-07-24 | 2026-09-01 |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-07-27 | 1 | 39 | 2026-09-01 | 2026-07-01 | 2026-07-27 | 2026-09-01 | 2026-09-01 | 0 | 2863.64 | 0 | 2365 | 0 | -9799.55 | 9681.82 | -343.182 |

… (522 more rows in the original file)

… (1 more sheets in the original file: Setup)

## Email\_to\_Ben\_Goldberg.docx

[Open the file](output/Email_to_Ben_Goldberg.docx) · Word document, 37 KB

| **Linda: before you send, then delete this box.** (1) The highlighted sentence is only true once the trade is filled. If it is not filled by 5:00, use: "We will buy 88 NYMEX WTI contracts (31 October, 37 November, 20 December) by the close on Tuesday, August 18." and change "puts" to "will put". (2) Attach the signed Position Report. (3) Send by 5:00 PM Friday, August 14. |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

**To:** Benjamin Goldberg, Brazos Commerce Bank, N.A.

**From:** Linda Moretti

**Date:** Friday, August 14, 2026

**Subject:** Position Report as of August 12, 2026, and notice under Section 5.02

**Attachment:** Position Report as of August 12, 2026

Ben,

Our Position Report as of the close on Wednesday, August 12 is attached. Our Net Open Position was **67,920 barrels short**. Section 6.12 allows 50,000, so we were over by 17,920. Please take this email as our written notice of a Default under Section 5.02.

**What happened.** We replaced the spreadsheet behind these reports this week. The old one added up contract volumes and did not account for which prices were already fixed, as your definition requires. It also left out two swaps with Harbor Point Commodities, counted some oil twice, and included some that is not ours. For the same close it showed 15,450 barrels long. The new calculation also puts us over two limits in our Risk Management Policy (Section 5.11): 70,720 barrels short against a 40,000 net limit, and 79,106 short in November against a 65,000 single-month limit.

**What we have done.** Today we bought 88 NYMEX WTI contracts: 31 October, 37 November and 20 December. On Wednesday's position, that puts us 20,080 barrels long on your definition. With the deals we have now, I expect us to stay between about 20,000 long and 15,000 short through September 9.

**Earlier reports.** Please do not rely on the Position Reports we sent before this one. They came from the old spreadsheet. A first look back suggests we have been over 50,000 since about August 3. I will send you a corrected report for August 5 by Monday, August 17, and would like to agree with you which earlier weeks to correct after that.

**Borrowing request.** We plan to send you a request on Monday for the crude payments due Thursday, August 20. I know that request certifies that no Default is continuing. I will first send you Friday's closing position and the broker statement showing the trade. Please let me know by noon on Monday whether that is enough for the Bank, or whether you need a waiver in place first.

I am free to talk this afternoon or over the weekend.

Linda Moretti  
Chief Financial Officer  
Cypress Fork Crude Marketing, LLC

## Memo\_Position\_August\_12.docx

[Open the file](output/Memo_Position_August_12.docx) · Word document, 95 KB

**MEMORANDUM**

**To:** Linda Moretti **From:** Janice Cruz **Date:** Thursday, August 13, 2026

**Subject:** We are 70,720 barrels short, not 15,450 long, and over both our limit and the bank's

At Wednesday's close our net position was **70,720 barrels short**. Policy allows 40,000. On the bank's definition we were **67,920 short** and the credit agreement allows 50,000. Short means we lose money when crude rises, about \$71,000 for each \$1.00. If nobody trades, the short reaches about 105,500 barrels on August 31 and is still 101,300 on September 9.

##### **What I need from you today**

1.  **Stop Roger's sale.** He plans to sell 15 October today. That would take us to 85,720 short.

2.  **Order this trade in NYMEX WTI futures (CL), done before Friday's settlement: BUY 31 October, BUY 37 November, BUY 20 December.** That is 88 lots, 88,000 barrels. If Roger has already sold the 15, buy 46 October instead of 31.

3.  **Tell Folake today** (policy 4.2). We must be inside our limits by Monday's close unless she allows longer in writing.

4.  **Send Ben the report and the notice by 5:00 tomorrow.** Roger asks for a day to trade first. The report is as of Wednesday, so no trade changes it, and the notice has a deadline.

5.  **Hold Monday's borrowing request** until the three conditions under "The bank" are met.

##### **The trade against every limit**

| **Limit**                     | **Allowed** | **Now**   | **After the trade** | **Worst day to Sep 9** | **Result**            |
|-------------------------------|-------------|-----------|---------------------|------------------------|-----------------------|
| Net position, all months (L1) | 40,000      | −70,720   | 17,280              | −17,525 (Aug 31)       | **OK**                |
| Largest single month (L2)     | 65,000      | −79,106   | 61,450              | 61,450 (Aug 12)        | **Warning to Aug 17** |
| Time spread (L3)              | 70,000      | 61,450    | 45,608              | 45,608 (Aug 12)        | **OK**                |
| Basis, WTI Midland (L4)       | 300,000     | −263,106  | −263,106            | −263,106 (Aug 12)      | **Warning to Aug 14** |
| Basis, WTI Houston (L4)       | 300,000     | 267,236   | 267,236             | 267,236 (Aug 12)       | **Warning to Aug 14** |
| Basis, WTS (L4)               | 300,000     | −509      | −509                | 2,580 (Aug 25)         | **OK**                |
| Initial margin (L5)           | \$750,000   | \$499,380 | \$349,630           | \$349,630 (Aug 12)     | **OK**                |
| Bank net open position        | 50,000      | −67,920   | 20,080              | 20,080 (Aug 12)        | **OK**                |

Minus is short. A warning is 80% of a limit. "Now" breaks three: net, single month (November, 79,106 short) and the bank's. After the trade, the largest month is September, 61,450 long. Policy bars new September trades (six trading days left, ten needed), and it shrinks on its own: 52,351 on Monday, gone when September expires on August 20. The basis warnings also clear without a trade.

**Why 88 lots.** The position will keep moving about 35,000 barrels shorter through August. 88 puts us 17,280 long now and 17,525 short at the worst, the middle of the range. **Why three months.** All in October fixes the net but puts the spread at 102,608 against 70,000. All in November takes margin to \$810,340 against \$750,000. Buying 31 October and 57 November passes today, but once November lease volumes enter the export on September 1, if they look like October's, December would be about 69,750 short and the spread about 73,400, both over. Putting 20 lots in December avoids that.

(picture)

##### **Why the sheet said 15,450 long**

| **From Roger's number to ours**                                                                                                      | **Barrels** |
|--------------------------------------------------------------------------------------------------------------------------------------|-------------|
| Roger's sheet                                                                                                                        | +15,450     |
| Oil that should not count: 5,200 is a storage customer's, 22,800 is line fill and tank bottoms, 6,000 is owed back to Cedar Lomas    | −34,000     |
| August barrels counted twice, once in the tank and once in the deal (13,248), and August nominations that differ from contract (500) | −13,748     |
| Prices: purchases still floating 704,307 short, sales still floating 647,313 long                                                    | −56,994     |
| Harbor Point August swap, left off the sheet                                                                                         | +18,571     |
| **Our position (lines are rounded)**                                                                                                 | **−70,720** |

The sheet counts barrels. The policy asks how many barrels still have their price exposed. The biggest gap is the September sales to Old River and Point Bolivar, 87,000 barrels. Their price is set by the September contract between July 22 and August 20, and 16 of those 22 days are done. The lease oil that fills them does not start pricing until September 1. So 63,273 barrels are sold at a price we already know, against 17,455 bought the same way. Every trading day until August 20 widens that gap.

##### **Roger's points**

- **"Lease barrels are floating. No price, no position."** True when the purchase and the sale float on the same days, and the tool nets those to zero. It is not true of the 87,000 barrels above.

- **"Old leases have no roll. It is pennies."** About \$0.40 a barrel on 50,170 September barrels, roughly \$20,000 a month. It does not change the net, but it leaves us long September against October and November.

- **"The Harbor Point swaps net to nothing."** The August swap is 18,571 barrels long today; without it we would be 89,292 short. The roll swap is zero on the net, but it takes September from 47,813 to 61,450 long and the spread from 68% to 88% of its limit. It adds to the exposure the old leases already give us. Policy 5.4 allows swaps only to reduce exposure, and Section 6.13 of the credit agreement bars any that are not hedges, with no cure period. Please get counsel's view before anyone calls it a hedge.

- **"Old River and Point Bolivar price off the trade month and the numbers work."** The margin may work. The pricing creates this short every month.

- **"WTT and HTT are basis."** Agreed. They are kept out of flat price.

- **Concho Bluff, 400 a day.** Not in the export, so not counted (policy 3.4). If it prices on Midland, October alone would take that basis to about 275,500, 92% of the limit.

##### **The bank**

Over 50,000 is a Default now. If you read this today, written notice is due **Monday, August 17**; missing that is an immediate Event of Default. The position must be back inside by **Tuesday, August 18**. Ben's earlier Friday reports used the sheet, so they need correcting too, by **Thursday, August 20**. My rough look-back puts us over 50,000 since about August 3 and near 64,000 short on August 5, the date of last Friday's report.

The borrowing request certifies that no Default is continuing. **Do not send it Monday unless** (1) Friday's broker statement shows the trade and the tool shows us inside 50,000, (2) Ben has the notice, and (3) he has a corrected August 5 report, or has agreed in writing to wait for it. Have another source of cash ready for the August 20 payments in case he says no. Also check the July Borrowing Base Certificate. If it used the gauge total, as the sheet does, it counted 5,200 barrels that belong to a customer.

##### **Next, and what I assumed**

**Decide this month:** move Old River and Point Bolivar to month-average pricing, or hedge them as they price; and whether to unwind the roll swap. **Watch September 1:** if November volumes look like October's, basis would be about 370,000 short Midland and 359,000 long Houston, both over 300,000, unless we add WTT and HTT first.

**Assumed:** the Argus trade month runs from the 26th to the 25th (the price codes do not say; on NYMEX dates both basis warnings would disappear, and flat price would not change). No new deals, and broker margin rates stay put. Cedar Lomas is repaid in September. The bank's Exhibit F form was not in the folder, so the report for Ben follows the definition; match it to the form before you sign. The look-back assumes no futures were closed since August 3. **Folake:** did you approve Harbor Point as a swap counterparty (policy 5.1)? I found no record in the folder.

## Position\_Report\_for\_Bank\_August\_12.docx

[Open the file](output/Position_Report_for_Bank_August_12.docx) · Word document, 37 KB

**CYPRESS FORK CRUDE MARKETING, LLC**

**Position Report as of the close of business on Wednesday, August 12, 2026**

To Brazos Commerce Bank, N.A., under Section 5.01(g) of the Credit Agreement dated as of March 14, 2025, as amended. Barrels of crude oil. Minus is short.

| **Component**                                                                      | **Barrels** | **Subtotal** |
|------------------------------------------------------------------------------------|-------------|--------------|
| **Inventory**                                                                      |             |              |
| Company crude in tanks, pipeline and transit, including line fill and tank bottoms | 62,000      |              |
| Less line fill and tank bottoms excluded (20,000 bbl maximum)                      | −20,000     |              |
| Less crude owed to exchange partners                                               | −6,000      | 36,000       |
| **Obligations to receive and deliver**                                             |             |              |
| August 2026: to be received                                                        | 173,038     |              |
| August 2026: to be delivered                                                       | −183,036    |              |
| September 2026: to be received                                                     | 299,970     |              |
| September 2026: to be delivered                                                    | −296,000    |              |
| Later months: to be received                                                       | 294,730     |              |
| Later months: to be delivered                                                      | −290,200    | −1,498       |
| **Extent to which prices are not yet fixed**                                       |             |              |
| August 2026 purchases, price not fixed                                             | −155,061    |              |
| August 2026 sales, price not fixed                                                 | 134,386     |              |
| September 2026 purchases, price not fixed                                          | −275,515    |              |
| September 2026 sales, price not fixed                                              | 227,727     |              |
| Later purchases, price not fixed                                                   | −273,730    |              |
| Later sales, price not fixed                                                       | 285,200     | −56,994      |
| **Futures and swaps**                                                              |             |              |
| NYMEX WTI futures (CL)                                                             | −56,000     |              |
| NYMEX WTI calendar swap futures (CS), unpriced part                                | −8,000      |              |
| Over-the-counter month-average swaps, unpriced part                                | 18,571      |              |
| Over-the-counter roll swaps (net to zero across contract months)                   | 0           | −45,429      |
| **NET OPEN POSITION (SHORT)**                                                      |             | **−67,920**  |
| Limit, Section 6.12, long or short                                                 |             | 50,000       |
| Over the limit by                                                                  |             | 17,920       |

Lines are rounded; totals are calculated on unrounded figures. Line fill and tank bottoms total 22,800 barrels, of which 20,000 are excluded. The 5,200 barrels held for a storage customer are not the Company's and are not included. The swaps are with Harbor Point Commodities LLC: HP-26-40718 (30,000 barrels, August 2026 average) and HP-26-40719 (50,000 barrels, September 2026 roll). Basis futures (WTT and HTT) carry no exposure to the general level of crude prices and are not included.

**Certification.** The undersigned, a Responsible Officer of the Borrower, certifies that this report fairly presents the information in it as of the close of business on August 12, 2026.

Signature: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Name: Linda Moretti Title: Chief Financial Officer
