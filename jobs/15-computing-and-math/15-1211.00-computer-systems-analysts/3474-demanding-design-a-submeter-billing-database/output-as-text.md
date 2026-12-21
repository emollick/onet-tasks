# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## answers.xlsx

[Open the file](output/answers.xlsx) · Excel workbook, 49 KB

**Sheet: 1 Meters**

| 1. Which meter was where |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| For February 20, 2026: which meter was on 2F, 7E and 9C, and since when? Then the life of serial 30417722 since October 5. |   |   |   |   |   |   |   |
| On February 20: 2F had Trivolt 60236989, since December 11, 2025. 7E had Dolan 30417722, since February 17, 2026. 9C had Trivolt 30417722, since before our first read on October 5, 2025; the unit list says only "Trivolts since 2019".<br>Serial 30417722 is two meters. The Dolan counted 517 kWh in … |   |   |   |   |   |   |   |
| 1a. Meters on February 20, 2026 |   |   |   |   |   |   |   |
| Apartment | Make | Serial | There since | Basis of date |   |   |   |
| 2F | Trivolt | 60236989 | 2025-12-11 | exact |   |   |   |
| 7E | Dolan | 30417722 | 2026-02-17 | exact |   |   |   |
| 9C | Trivolt | 30417722 | 2019-01-01 | year only |   |   |   |
| 1b. Life of serial 30417722 since October 5, 2025 |   |   |   |   |   |   |   |
| Make | Serial | Where | From | To | First read used | Last read used | kWh counted |
| Dolan | 30417722 | 2F | 2025-10-05 | 2025-12-11 | 2025-10-05 | 2025-12-11 | 517 |
| Dolan | 30417722 | not in service | 2025-12-11 | 2026-02-17 | 2025-12-11 | 2026-02-17 | 0 |
| Dolan | 30417722 | 7E | 2026-02-17 | still there | 2026-02-17 | 2026-06-05 | 1104 |
| Trivolt | 30417722 | 9C | 2025-10-05 | still there | 2025-10-05 | 2026-06-05 | 3330 |
| 1c. The readings behind 1b |   |   |   |   |   |   |   |
| Make | Serial | Date | Read | Why | Source |   |   |
| Dolan | 30417722 | 2025-10-05 | 66434 | monthly | Workbook: Monthly reads |   |   |
| Dolan | 30417722 | 2025-11-05 | 66670 | monthly | Workbook: Monthly reads |   |   |
| Dolan | 30417722 | 2025-12-05 | 66896 | monthly | Workbook: Monthly reads |   |   |
| Dolan | 30417722 | 2025-12-11 | 66951 | meter out | WO-2229 |   |   |
| Dolan | 30417722 | 2026-02-17 | 66951 | meter in | WO-2258 |   |   |
| Dolan | 30417722 | 2026-03-05 | 67146 | monthly | Workbook: Monthly reads |   |   |
| Dolan | 30417722 | 2026-04-05 | 67462 | monthly | Workbook: Monthly reads |   |   |
| Dolan | 30417722 | 2026-05-05 | 67721 | monthly | Workbook: Monthly reads |   |   |
| Dolan | 30417722 | 2026-06-05 | 68055 | monthly | Workbook: Monthly reads |   |   |
| Trivolt | 30417722 | 2025-10-05 | 62474 | monthly | Workbook: Monthly reads |   |   |
| Trivolt | 30417722 | 2025-11-05 | 62878 | monthly | Workbook: Monthly reads |   |   |
| Trivolt | 30417722 | 2025-12-05 | 63308 | monthly | Workbook: Monthly reads |   |   |
| Trivolt | 30417722 | 2026-01-05 | 63811 | monthly | Workbook: Monthly reads |   |   |
| Trivolt | 30417722 | 2026-02-05 | 64269 | monthly | Workbook: Monthly reads |   |   |
| Trivolt | 30417722 | 2026-03-05 | 64669 | monthly | Workbook: Monthly reads |   |   |
| Trivolt | 30417722 | 2026-04-05 | 65038 | monthly | Workbook: Monthly reads |   |   |
| Trivolt | 30417722 | 2026-05-05 | 65367 | monthly | Workbook: Monthly reads |   |   |
| Trivolt | 30417722 | 2026-06-05 | 65804 | monthly | Workbook: Monthly reads |   |   |
| "Not in service" is the shop: out of 2F with a dead display on December 11, new display fitted, into 7E on February 17 at the same 66951 (WO-2229, WO-2258). Basis "exact" = the log gives the day. "Year only" = the date shown is January 1 of the year in the remark, not a known day. |   |   |   |   |   |   |   |
| The queries behind this tab |   |   |   |   |   |   |   |
| Run against ormonde.db exactly as printed. The views (v\_...) are defined in schema.sql, part 4. |   |   |   |   |   |   |   |
| 1a. Meters on February 20, 2026 |   |   |   |   |   |   |   |
| SELECT place, make, serial, from\_date, from\_basis<br>FROM v\_meter\_life<br>WHERE place IN ('2F','7E','9C')<br>AND from\_date &lt;= '2026-02-20' AND (to\_date IS NULL OR to\_date &gt; '2026-02-20')<br>ORDER BY place |   |   |   |   |   |   |   |
| 1b. Life of serial 30417722 since October 5, 2025 |   |   |   |   |   |   |   |
| SELECT make, serial, place, MAX(from\_date, '2025-10-05') AS from\_date,<br>COALESCE(to\_date, 'still there') AS to\_date, first\_read\_on, last\_read\_on, kwh<br>FROM v\_meter\_life\_kwh<br>WHERE serial = '30417722' AND as\_of = '2026-06-09'<br>ORDER BY make, from\_date |   |   |   |   |   |   |   |
| 1c. The readings behind 1b |   |   |   |   |   |   |   |
| SELECT m.make, m.serial, r.read\_date, r.value, r.why, s.ref<br>FROM reading r JOIN meter m ON m.meter\_id = r.meter\_id JOIN source s ON s.source\_id = r.source\_id<br>WHERE m.serial = '30417722' AND r.withdrawn\_on IS NULL<br>ORDER BY m.make, r.read\_date |   |   |   |   |   |   |   |

**Sheet: 2 Bakery**

| 2. The bakery, November 2025 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| What should bill OR2511-049 (October 5 to November 5) have been? And the reply to Billy Richardson. |   |   |   |   |   |   |
| The bill should have been 27,828.80 kWh, 82.5 kW and \$6,788.49. We sent 145.5 kW and \$8,754.09. We owe the bakery \$1,965.60 on this bill, not the \$2,205.84 Billy asks for.<br>The clocks went back at 2 a.m. on November 2, so 1 a.m. to 2 a.m. happened twice. The portal gives both hours the same clock … |   |   |   |   |   |   |
| 2a. As billed and as it should have been |   |   |   |   |   |   |
|   | kWh | kW | Energy \$<br>\$0.1490 / kWh | Demand \$<br>\$31.20 / kW | Customer \$ | Total \$ |
| As billed | 27828.8 | 145.5 | 4146.49 | 4539.6 | 68 | 8754.09 |
| Should have been | 27828.8 | 82.5 | 4146.49 | 2574 | 68 | 6788.49 |
| Total to credit | 0 | -63 | 0 | -1965.6 | 0 | -1965.6 |
| 2b. The night of November 2, half hour by half hour (both bakery meters, kiosk off) |   |   |   |   |   |   |
| Half hour starting | Clock | Average kW |   |   |   |   |
| 2025-11-02 00:30 | summer time | 17.54 |   |   |   |   |
| 2025-11-02 01:00 | summer time | 63.06 |   |   |   |   |
| 2025-11-02 01:30 | summer time | 64.49 |   |   |   |   |
| 2025-11-02 01:00 | standard time | 82.48 |   |   |   |   |
| 2025-11-02 01:30 | standard time | 73.67 |   |   |   |   |
| 2025-11-02 02:00 | standard time | 66.15 |   |   |   |   |
| 2025-11-02 02:30 | standard time | 65.83 |   |   |   |   |
| 2c. The six highest half hours of the cycle |   |   |   |   |   |   |
| Half hour starting | Clock | Average kW |   |   |   |   |
| 2025-11-02 01:00 | standard time | 82.5 |   |   |   |   |
| 2025-11-01 02:30 | summer time | 74.8 |   |   |   |   |
| 2025-10-13 02:00 | summer time | 73.8 |   |   |   |   |
| 2025-11-02 01:30 | standard time | 73.7 |   |   |   |   |
| 2025-10-06 05:00 | summer time | 73.1 |   |   |   |   |
| 2025-10-12 03:00 | summer time | 72.7 |   |   |   |   |
| 2d. Everything we owe the bakery |   |   |   |   |   |   |
| Bill | Cycle | kW billed | kW now | Billed \$ | Now \$ | Credit \$ |
| OR2511-049 | 2025-11 | 145.5 | 82.5 | 8754.09 | 6788.49 | -1965.6 |
| OR2602-048 | 2026-02 | 79.6 | 79.6 | 7068.95 | 7052.97 | -15.98 |
| OR2603-048 | 2026-03 | 81.2 | 81.2 | 6842.69 | 6726.75 | -115.94 |
| Total |   |   |   | 22665.7 | 20568.2 | -2097.52 |
| Reply for Roger to send |   |   |   |   |   |   |
| To: Billy Richardson &lt;billy@avenuecrumb.com&gt;<br>Cc: Yolanda Wood<br>Subject: Bill OR2511-049: we owe you \$1,965.60<br>Billy,<br>You are right that 145.5 kW was wrong. You should not have had to ask three times, and I am sorry.<br>The clocks went back that night, so the hour from 1 a.m. to 2 … |   |   |   |   |   |   |
| The queries behind this tab |   |   |   |   |   |   |
| Run against ormonde.db exactly as printed. The views (v\_...) are defined in schema.sql, part 4. |   |   |   |   |   |   |
| 2a. As billed and as it should have been |   |   |   |   |   |   |
| SELECT 'As billed' AS version, kwh\_billed AS kwh, kw\_billed AS kw, energy\_billed AS energy,<br>demand\_billed AS demand, customer\_billed AS customer, total\_billed AS total<br>FROM v\_correction WHERE as\_of = '2026-06-09' AND bill\_no = 'OR2511-049'<br>UNION ALL<br>SELECT 'Should have been', kwh\_now, … |   |   |   |   |   |   |
| 2b. The night of November 2, half hour by half hour (both bakery meters, kiosk off) |   |   |   |   |   |   |
| SELECT half\_hour\_start\_local AS starts\_at,<br>CASE utc\_offset\_min WHEN -240 THEN 'summer time' ELSE 'standard time' END AS clock,<br>ROUND(kw, 2) AS kw<br>FROM v\_half\_hour<br>WHERE as\_of = '2026-06-09' AND account\_no = 'OR-1200'<br>AND half\_hour\_end\_utc BETWEEN '2025-11-02 05:00' AND '2025-11-02 … |   |   |   |   |   |   |
| 2c. The six highest half hours of the cycle |   |   |   |   |   |   |
| SELECT half\_hour\_start\_local AS starts\_at,<br>CASE utc\_offset\_min WHEN -240 THEN 'summer time' ELSE 'standard time' END AS clock,<br>ROUND(kw, 1) AS kw<br>FROM v\_half\_hour<br>WHERE as\_of = '2026-06-09' AND account\_no = 'OR-1200' AND cycle = '2025-11'<br>ORDER BY v\_half\_hour.kw DESC LIMIT 6 |   |   |   |   |   |   |
| 2d. Everything we owe the bakery |   |   |   |   |   |   |
| SELECT bill\_no, cycle, kw\_billed, kw\_now, total\_billed, total\_now, still\_due<br>FROM v\_correction WHERE as\_of = '2026-06-09' AND account\_no = 'OR-1200' AND still\_due &lt;&gt; 0<br>UNION ALL<br>SELECT 'Total', NULL, NULL, NULL, SUM(total\_billed), SUM(total\_now), SUM(still\_due)<br>FROM v\_correction … |   |   |   |   |   |   |

**Sheet: 3 Apartment 6D**

| 3. Apartment 6D, March 2026 cycle |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Bill OR2603-027, account OR-1130, February 5 to March 5. As the facts stood when it went out on March 9, and as they stand now. |   |   |   |   |   |   |
| We billed \$159.15. On today's facts it is \$55.09, so the bill was \$104.06 too high.<br>Two facts changed: the energy price was lowered (we learned it March 18, 2026), and the 6C and 6D wires turned out to be crossed (we learned it May 27, 2026). This tenant left on March 20, so the money goes out … |   |   |   |   |   |   |
| 3a. The same bill, then and now |   |   |   |   |   |   |
|   | Facts known on | kWh | Energy \$ | Customer \$ | Total \$ |   |
| As it went out | 2026-03-09 | 542 | 143.9 | 15.25 | 159.15 |   |
| Bill on file | 2026-03-09 | 542 | 143.9 | 15.25 | 159.15 |   |
| As of June 9 | 2026-06-09 | 155 | 39.84 | 15.25 | 55.09 |   |
| 3b. The facts that changed, and the day we learned each |   |   |   |   |   |   |
| Source | Learned on | Written up | What |   |   |   |
| Rate Sheet 15, Revision 1 | 2026-03-18 | 2026-03-18 | Price: energy price 0.257 from 2026-02-01 |   |   |   |
| WO-2324 | 2026-05-27 | 2026-05-29 | Wiring: socket 6C feeds 6D, not 6C, from 2026-01-22 |   |   |   |
| WO-2324 | 2026-05-27 | 2026-05-29 | Wiring: socket 6D feeds 6C, not 6D, from 2026-01-22 |   |   |   |
| 3c. What each fact did to the bill |   |   |   |   |   |   |
| Facts as of | What we learned that day | kWh | Price / kWh | Energy \$ | Customer \$ | Total \$ |
| 2026-03-09 | bills for 2026-03 went out | 542 | 0.2655 | 143.9 | 15.25 | 159.15 |
| 2026-03-18 | Sheet 15 Revision 1 issued | 542 | 0.257 | 139.29 | 15.25 | 154.54 |
| 2026-05-27 | 6C and 6D found crossed | 155 | 0.257 | 39.84 | 15.25 | 55.09 |
| 2026-06-09 | now: everything known as of June 9 | 155 | 0.257 | 39.84 | 15.25 | 55.09 |
| 3d. Where the kWh came from |   |   |   |   |   |   |
| Facts as of | Socket feeding 6D | Meter | Read Feb 5 | Read Mar 5 | kWh |   |
| 2026-03-09 | 6D | Dolan 30417496 | 17230 | 17772 | 542 |   |
| 2026-06-09 | 6C | Dolan 30419155 | 49143 | 49298 | 155 |   |
| The wires were crossed from January 22, when they were relanded (WO-2245), until May 29 (WO-2332). Terry found it on Wednesday, May 27 and wrote it up on Friday, May 29. |   |   |   |   |   |   |
| The queries behind this tab |   |   |   |   |   |   |
| Run against ormonde.db exactly as printed. The views (v\_...) are defined in schema.sql, part 4. |   |   |   |   |   |   |
| 3a. The same bill, then and now |   |   |   |   |   |   |
| SELECT CASE as\_of WHEN '2026-03-09' THEN 'As it went out' ELSE 'As of June 9' END AS version,<br>as\_of, kwh, energy, customer, total<br>FROM v\_charge<br>WHERE account\_no = 'OR-1130' AND cycle = '2026-03' AND as\_of IN ('2026-03-09', '2026-06-09')<br>UNION ALL<br>SELECT 'Bill on file', issued\_on, … |   |   |   |   |   |   |
| 3b. The facts that changed, and the day we learned each |   |   |   |   |   |   |
| SELECT DISTINCT ref, learned\_on, written\_on,<br>CASE fact WHEN 'price' THEN 'Price: ' ELSE 'Wiring: ' END \|\| what AS what<br>FROM v\_late\_fact WHERE bill\_no = 'OR2603-027' ORDER BY learned\_on, what |   |   |   |   |   |   |
| 3c. What each fact did to the bill |   |   |   |   |   |   |
| SELECT v.as\_of, a.why, v.kwh, e.price, v.energy, v.customer, v.total<br>FROM v\_charge v<br>JOIN as\_of a ON a.as\_of = v.as\_of<br>JOIN v\_energy\_line e ON e.as\_of = v.as\_of AND e.cycle = v.cycle AND e.account\_no = v.account\_no<br>WHERE v.account\_no = 'OR-1130' AND v.cycle = '2026-03'<br>AND v.as\_of IN … |   |   |   |   |   |   |
| 3d. Where the kWh came from |   |   |   |   |   |   |
| SELECT d.as\_of, k.label AS socket, m.make \|\| ' ' \|\| m.serial AS meter, s.from\_value, s.to\_value, SUM(d.kwh) AS kwh<br>FROM v\_socket\_day d<br>JOIN socket k ON k.socket\_id = d.socket\_id<br>JOIN meter m  ON m.meter\_id = d.meter\_id<br>JOIN unit u   ON u.unit\_id = d.unit\_id<br>JOIN v\_span s ON s.as\_of = … |   |   |   |   |   |   |

**Sheet: 4 Corrections**

| 4. Every bill we sent, and what we would charge now |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| November 2025 through May 2026: 363 bills. Minus means we owe the tenant. Then what goes on the June bills, what goes out as checks, and what waits. |   |   |   |   |   |   |   |   |   |   |
| We billed \$107,614.42 and would charge \$105,231.10 now. The net is \$2,383.32 back to tenants, across 112 bills.<br>On the June bills: credits of \$2,496.00 to 49 accounts, and one charge of \$23.13 (new tenant in 4B).<br>As checks, because they have left: \$228.99 to four accounts.<br>Has to wait: … |   |   |   |   |   |   |   |   |   |   |
| 4a. Where the money goes |   |   |   |   |   |   |   |   |   |   |
| Route | Accounts | Amount \$ |   |   |   |   |   |   |   |   |
| charge on next bill | 1 | 23.13 |   |   |   |   |   |   |   |   |
| check | 4 | -228.99 |   |   |   |   |   |   |   |   |
| credit on next bill | 49 | -2496 |   |   |   |   |   |   |   |   |
| nothing due | 2 | 0 |   |   |   |   |   |   |   |   |
| wait: needs signature | 1 | 318.54 |   |   |   |   |   |   |   |   |
| Total | 57 | -2383.32 |   |   |   |   |   |   |   |   |
| 4b. Checks, the June charge and the one that waits |   |   |   |   |   |   |   |   |   |   |
| Route | Account | Unit | Amount \$ |   |   |   |   |   |   |   |
| wait: needs signature | OR-1129 | 6C | 318.54 |   |   |   |   |   |   |   |
| check | OR-1089 | 4B | -26.73 |   |   |   |   |   |   |   |
| check | OR-1107 | 5A | -3.03 |   |   |   |   |   |   |   |
| check | OR-1130 | 6D | -198.14 |   |   |   |   |   |   |   |
| check | OR-1147 | 7D | -1.09 |   |   |   |   |   |   |   |
| charge on next bill | OR-1213 | 4B | 23.13 |   |   |   |   |   |   |   |
| 4c. By account, with the June bill it lands on |   |   |   |   |   |   |   |   |   |   |
| Account | Bills sent | Billed \$ | Would charge now \$ | Difference \$ | June charges \$ | Correction on June bill \$ | June bill to pay \$ | Route |   |   |
| OR-1000 | 2 | 10.33 | 10.13 | -0.2 | 6.5 | -0.2 | 6.3 | credit on next bill |   |   |
| OR-1043 | 7 | 885.14 | 880.78 | -4.36 | 140.31 | -4.36 | 135.95 | credit on next bill |   |   |
| OR-1046 | 7 | 910.28 | 906.1 | -4.18 | 140.04 | -4.18 | 135.86 | credit on next bill |   |   |
| OR-1050 | 7 | 827.42 | 823.51 | -3.91 | 115.26 | -3.91 | 111.35 | credit on next bill |   |   |
| OR-1052 | 7 | 942.84 | 937.96 | -4.88 | 79.69 | -4.88 | 74.81 | credit on next bill |   |   |
| OR-1055 | 7 | 495.46 | 493.29 | -2.17 | 79.28 | -2.17 | 77.11 | credit on next bill |   |   |
| OR-1060 | 7 | 533.07 | 530.68 | -2.39 | 84.61 | -2.39 | 82.22 | credit on next bill |   |   |
| OR-1066 | 7 | 932.84 | 928.4 | -4.44 | 155.76 | -4.44 | 151.32 | credit on next bill |   |   |
| OR-1067 | 7 | 878.69 | 874.28 | -4.41 | 51.58 | -4.41 | 47.17 | credit on next bill |   |   |
| OR-1073 | 3 | 207.19 | 207.19 | 0 |   |   |   | nothing due |   |   |
| OR-1077 | 7 | 891.05 | 886.99 | -4.06 | 129.64 | -4.06 | 125.58 | credit on next bill |   |   |
| OR-1082 | 7 | 753.7 | 750.28 | -3.42 | 110.45 | -3.42 | 107.03 | credit on next bill |   |   |
| OR-1084 | 7 | 914.43 | 909.87 | -4.56 | 140.31 | -4.56 | 135.75 | credit on next bill |   |   |
| OR-1086 | 7 | 625.83 | 622.87 | -2.96 | 100.33 | -2.96 | 97.37 | credit on next bill |   |   |
| OR-1089 | 5 | 459.87 | 433.14 | -26.73 |   |   |   | check |   |   |
| OR-1094 | 7 | 864.93 | 861.03 | -3.9 | 136.04 | -3.9 | 132.14 | credit on next bill |   |   |
| OR-1097 | 7 | 688.97 | 685.58 | -3.39 | 101.93 | -3.39 | 98.54 | credit on next bill |   |   |
| OR-1099 | 7 | 574.17 | 571.63 | -2.54 | 88.07 | -2.54 | 85.53 | credit on next bill |   |   |
| OR-1101 | 7 | 868.83 | 864.99 | -3.84 | 142.7 | -3.84 | 138.86 | credit on next bill |   |   |
| OR-1107 | 7 | 581.35 | 578.32 | -3.03 |   |   |   | check |   |   |
| OR-1113 | 7 | 953.73 | 948.9 | -4.83 | 150.43 | -4.83 | 145.6 | credit on next bill |   |   |
| OR-1116 | 7 | 582.79 | 580.2 | -2.59 | 83.81 | -2.59 | 81.22 | credit on next bill |   |   |
| OR-1118 | 7 | 740.29 | 736.57 | -3.72 | 46.3 | -3.72 | 42.58 | credit on next bill |   |   |
| OR-1119 | 7 | 751.08 | 747.41 | -3.67 | 121.38 | -3.67 | 117.71 | credit on next bill |   |   |
| OR-1124 | 7 | 644.55 | 641.64 | -2.91 | 104.86 | -2.91 | 101.95 | credit on next bill |   |   |
| OR-1125 | 7 | 858.61 | 854.5 | -4.11 | 130.98 | -4.11 | 126.87 | credit on next bill |   |   |
| OR-1126 | 7 | 824.08 | 820.44 | -3.64 | 132.57 | -3.64 | 128.93 | credit on next bill |   |   |
| OR-1129 | 7 | 757.62 | 1076.16 | 318.54 | 166.13 | 0 | 166.13 | wait: needs signature |   |   |
| OR-1130 | 6 | 524.88 | 326.74 | -198.14 |   |   |   | check |   |   |
| OR-1132 | 7 | 908.78 | 904.5 | -4.28 | 145.64 | -4.28 | 141.36 | credit on next bill |   |   |
| OR-1133 | 7 | 812.03 | 808.1 | -3.93 | 130.44 | -3.93 | 126.51 | credit on next bill |   |   |
| OR-1138 | 7 | 941.14 | 936.56 | -4.58 | 148.57 | -4.58 | 143.99 | credit on next bill |   |   |
| OR-1141 | 7 | 793.65 | 734.47 | -59.18 | 66.92 | -59.18 | 7.74 | credit on next bill |   |   |
| OR-1146 | 7 | 601.5 | 598.9 | -2.6 | 92.6 | -2.6 | 90 | credit on next bill |   |   |
| OR-1147 | 5 | 509.82 | 508.73 | -1.09 |   |   |   | check |   |   |
| OR-1153 | 7 | 691.84 | 688.58 | -3.26 | 104.6 | -3.26 | 101.34 | credit on next bill |   |   |
| OR-1157 | 7 | 980.12 | 975.19 | -4.93 | 153.62 | -4.93 | 148.69 | credit on next bill |   |   |
| OR-1163 | 7 | 746.48 | 743.16 | -3.32 | 177.94 | -3.32 | 174.62 | credit on next bill |   |   |
| OR-1167 | 7 | 910.06 | 905.69 | -4.37 | 64.24 | -4.37 | 59.87 | credit on next bill |   |   |

… (405 more rows in the original file)

**Sheet: 5 June run**

| 5. The June 2026 run, May 5 to June 5 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Every account. Current charges only; the corrections from tab 4 are not in here. |   |   |   |   |   |   |   |   |   |   |
| 54 bills, \$16,929.48. Apartments \$5,625.07, the kiosk \$448.68, the two demand shops \$10,855.73.<br>Prices changed on May 15, so each charge is 10 days at the old price and 21 days at Sheet 16, rounded separately. Demand: bakery 80.3 kW, Store 2 48.8 kW. |   |   |   |   |   |   |   |   |   |   |
| 5a. Totals by class |   |   |   |   |   |   |   |   |   |   |
| Class | Bills | kWh | Energy \$ | Demand \$ | Customer \$ | Total \$ |   |   |   |   |
| Class A | 51 | 18360.6 | 4891.99 | 0 | 733.08 | 5625.07 |   |   |   |   |
| Class B | 1 | 1669 | 423.01 | 0 | 25.67 | 448.68 |   |   |   |   |
| Class C | 2 | 39336.8 | 6288.46 | 4421.89 | 145.38 | 10855.7 |   |   |   |   |
| Total | 54 | 59366.4 | 11603.5 | 4421.89 | 904.13 | 16929.5 |   |   |   |   |
| 5b. Every account |   |   |   |   |   |   |   |   |   |   |
| Account | Unit | Class | First day | Last day | kWh | kW | Energy \$ | Demand \$ | Customer \$ | Total \$ |
| OR-1000 | 2D | A | 2026-05-22 | 2026-06-04 | 24 |   | 6.5 | 0 | 0 | 6.5 |
| OR-1043 | 2A | A | 2026-05-05 | 2026-06-04 | 468 |   | 124.72 | 0 | 15.59 | 140.31 |
| OR-1046 | 2B | A | 2026-05-05 | 2026-06-04 | 467 |   | 124.45 | 0 | 15.59 | 140.04 |
| OR-1050 | 2C | A | 2026-05-05 | 2026-06-04 | 374 |   | 99.67 | 0 | 15.59 | 115.26 |
| OR-1052 | 2D | A | 2026-05-05 | 2026-05-21 | 271 |   | 71.21 | 0 | 8.48 | 79.69 |
| OR-1055 | 2E | A | 2026-05-05 | 2026-06-04 | 239 |   | 63.69 | 0 | 15.59 | 79.28 |
| OR-1060 | 2F | A | 2026-05-05 | 2026-06-04 | 259 |   | 69.02 | 0 | 15.59 | 84.61 |
| OR-1066 | 3A | A | 2026-05-05 | 2026-06-04 | 526 |   | 140.17 | 0 | 15.59 | 155.76 |
| OR-1067 | 3B | A | 2026-05-05 | 2026-05-16 | 176 |   | 45.64 | 0 | 5.94 | 51.58 |
| OR-1077 | 3D | A | 2026-05-05 | 2026-06-04 | 428 |   | 114.05 | 0 | 15.59 | 129.64 |
| OR-1082 | 3E | A | 2026-05-05 | 2026-06-04 | 356 |   | 94.86 | 0 | 15.59 | 110.45 |
| OR-1084 | 3F | A | 2026-05-05 | 2026-06-04 | 468 |   | 124.72 | 0 | 15.59 | 140.31 |
| OR-1086 | 4A | A | 2026-05-05 | 2026-06-04 | 318 |   | 84.74 | 0 | 15.59 | 100.33 |
| OR-1094 | 4C | A | 2026-05-05 | 2026-06-04 | 452 |   | 120.45 | 0 | 15.59 | 136.04 |
| OR-1097 | 4D | A | 2026-05-05 | 2026-06-04 | 324 |   | 86.34 | 0 | 15.59 | 101.93 |
| OR-1099 | 4E | A | 2026-05-05 | 2026-06-04 | 272 |   | 72.48 | 0 | 15.59 | 88.07 |
| OR-1101 | 4F | A | 2026-05-05 | 2026-06-04 | 477 |   | 127.11 | 0 | 15.59 | 142.7 |
| OR-1113 | 5B | A | 2026-05-05 | 2026-06-04 | 506 |   | 134.84 | 0 | 15.59 | 150.43 |
| OR-1116 | 5C | A | 2026-05-05 | 2026-06-04 | 256 |   | 68.22 | 0 | 15.59 | 83.81 |
| OR-1118 | 5D | A | 2026-05-05 | 2026-05-17 | 153 |   | 39.86 | 0 | 6.44 | 46.3 |
| OR-1119 | 5E | A | 2026-05-05 | 2026-06-04 | 397 |   | 105.79 | 0 | 15.59 | 121.38 |
| OR-1124 | 5F | A | 2026-05-05 | 2026-06-04 | 335 |   | 89.27 | 0 | 15.59 | 104.86 |
| OR-1125 | 6A | A | 2026-05-05 | 2026-06-04 | 433 |   | 115.39 | 0 | 15.59 | 130.98 |
| OR-1126 | 6B | A | 2026-05-05 | 2026-06-04 | 439 |   | 116.98 | 0 | 15.59 | 132.57 |
| OR-1129 | 6C | A | 2026-05-05 | 2026-06-04 | 565 |   | 150.54 | 0 | 15.59 | 166.13 |
| OR-1132 | 6E | A | 2026-05-05 | 2026-06-04 | 488 |   | 130.05 | 0 | 15.59 | 145.64 |
| OR-1133 | 6F | A | 2026-05-05 | 2026-06-04 | 431 |   | 114.85 | 0 | 15.59 | 130.44 |
| OR-1138 | 7A | A | 2026-05-05 | 2026-06-04 | 499 |   | 132.98 | 0 | 15.59 | 148.57 |
| OR-1141 | 7B | A | 2026-05-05 | 2026-06-04 | 192.607 |   | 51.33 | 0 | 15.59 | 66.92 |
| OR-1146 | 7C | A | 2026-05-05 | 2026-06-04 | 289 |   | 77.01 | 0 | 15.59 | 92.6 |
| OR-1153 | 7E | A | 2026-05-05 | 2026-06-04 | 334 |   | 89.01 | 0 | 15.59 | 104.6 |
| OR-1157 | 7F | A | 2026-05-05 | 2026-06-04 | 518 |   | 138.03 | 0 | 15.59 | 153.62 |
| OR-1163 | 8A,8B | A | 2026-05-05 | 2026-06-04 | 605 |   | 162.35 | 0 | 15.59 | 177.94 |
| OR-1167 | 8B | A | 2026-05-05 | 2026-05-19 | 217 |   | 56.78 | 0 | 7.46 | 64.24 |
| OR-1170 | 8C | A | 2026-05-05 | 2026-06-04 | 420 |   | 111.92 | 0 | 15.59 | 127.51 |
| OR-1173 | 8D | A | 2026-05-05 | 2026-06-04 | 417 |   | 111.12 | 0 | 15.59 | 126.71 |
| OR-1177 | 8E | A | 2026-05-05 | 2026-06-04 | 284 |   | 75.68 | 0 | 15.59 | 91.27 |
| OR-1179 | 8F | A | 2026-05-05 | 2026-06-04 | 328 |   | 87.4 | 0 | 15.59 | 102.99 |
| OR-1181 | 9A | A | 2026-05-05 | 2026-06-04 | 563 |   | 150.03 | 0 | 15.59 | 165.62 |
| OR-1184 | 9B | A | 2026-05-05 | 2026-06-04 | 405 |   | 107.93 | 0 | 15.59 | 123.52 |
| OR-1187 | 9C | A | 2026-05-05 | 2026-06-04 | 437 |   | 116.45 | 0 | 15.59 | 132.04 |
| OR-1190 | 9D | A | 2026-05-05 | 2026-06-04 | 246 |   | 65.55 | 0 | 15.59 | 81.14 |
| OR-1192 | 9E | A | 2026-05-05 | 2026-06-04 | 455 |   | 121.25 | 0 | 15.59 | 136.84 |
| OR-1195 | 9F | A | 2026-05-05 | 2026-06-04 | 237 |   | 63.16 | 0 | 15.59 | 78.75 |
| OR-1200 | Store 1 | C | 2026-05-05 | 2026-06-04 | 27682.4 | 80.3 | 4425.02 | 2750.41 | 72.69 | 7248.12 |
| OR-1202 | Kiosk | B | 2026-05-05 | 2026-06-04 | 1669 |   | 423.01 | 0 | 25.67 | 448.68 |
| OR-1205 | Store 2 | C | 2026-05-05 | 2026-06-04 | 11654.4 | 48.8 | 1863.44 | 1671.48 | 72.69 | 3607.61 |
| OR-1208 | 3C | A | 2026-05-05 | 2026-06-04 | 308 |   | 82.07 | 0 | 15.59 | 97.66 |
| OR-1211 | 7D | A | 2026-05-05 | 2026-06-04 | 462 |   | 123.11 | 0 | 15.59 | 138.7 |

… (13 more rows in the original file)

**Sheet: 6 Building**

| 6. The building, June 2026 cycle |   |   |   |   |
|---|---|---|---|---|
| How many kWh did the Con Edison meter see, how many did ours account for, and what percent is missing? |   |   |   |   |
| Con Edison's meter saw 78,552 kWh. Ours account for 76,526 kWh, with laundry and house counted. Missing: 2,026 kWh, 2.58 percent.<br>Every month since November falls between 2.2 and 2.8 percent, so June is ordinary. Nothing here points to a new unmetered load. |   |   |   |   |
| 6a. June |   |   |   |   |
| Building | Con Edison kWh | Our meters kWh | Missing kWh | Missing % |
| The Ormonde | 78552 | 76525.8 | 2026.19 | 2.5794 |
| 6b. What our meters counted |   |   |   |   |
| Meter | Counted kWh | Already in B2 kWh | Added kWh |   |
| Apartments, 48 meters | 18360.6 | 0 | 18360.6 |   |
| B1 Store 1 | 16921.2 | 0 | 16921.2 |   |
| B2 Store 1 | 11520.2 | 0 | 11520.2 |   |
| H1 House | 15232.4 | 0 | 15232.4 |   |
| K1 Kiosk | 1669 | 759 | 910 |   |
| L1 Laundry | 1927 | 0 | 1927 |   |
| S2 Store 2 | 11654.4 | 0 | 11654.4 |   |
| Total | 77284.8 | 759 | 76525.8 |   |
| 6c. Every month we have |   |   |   |   |
| Cycle | Con Edison kWh | Our meters kWh | Missing kWh | Missing % |
| 2025-11 | 75672 | 73592 | 2080 | 2.7487 |
| 2025-12 | 71712 | 69702 | 2010 | 2.8029 |
| 2026-01 | 78240 | 76491.2 | 1748.8 | 2.2352 |
| 2026-02 | 78792 | 76800.6 | 1991.4 | 2.5274 |
| 2026-03 | 70568 | 68753.8 | 1814.2 | 2.5709 |
| 2026-04 | 70368 | 68710.6 | 1657.4 | 2.3553 |
| 2026-05 | 64344 | 62590.4 | 1753.61 | 2.7254 |
| 2026-06 | 78552 | 76525.8 | 2026.19 | 2.5794 |
| The kiosk is inside meter B2 until May 19, so its 759 kWh to that day are not added twice. The part kWh comes from spreading 7B's two months evenly by day. |   |   |   |   |
| The queries behind this tab |   |   |   |   |
| Run against ormonde.db exactly as printed. The views (v\_...) are defined in schema.sql, part 4. |   |   |   |   |
| 6a. June |   |   |   |   |
| SELECT building, con\_ed\_kwh, our\_kwh, missing\_kwh, missing\_pct<br>FROM v\_building\_balance WHERE as\_of = '2026-06-09' AND cycle = '2026-06' |   |   |   |   |
| 6b. What our meters counted |   |   |   |   |
| SELECT CASE u.kind WHEN 'apartment' THEN 'Apartments, 48 meters' ELSE k.label \|\| ' ' \|\| u.label END AS meter,<br>SUM(d.kwh) AS counted,<br>SUM(CASE WHEN pk.label = 'M1' THEN 0 ELSE d.kwh END) AS inside\_b2,<br>SUM(CASE WHEN pk.label = 'M1' THEN d.kwh ELSE 0 END) AS added<br>FROM v\_socket\_day … |   |   |   |   |
| 6c. Every month we have |   |   |   |   |
| SELECT cycle, con\_ed\_kwh, our\_kwh, missing\_kwh, missing\_pct<br>FROM v\_building\_balance WHERE as\_of = '2026-06-09' ORDER BY cycle |   |   |   |   |

## design.docx

[Open the file](output/design.docx) · Word document, 475 KB

For Yolanda Wood, from Adam Thompson. June 11, 2026.

**One database on Floyd's server can carry all 19 buildings through 2032.** It would reach about 3.6 GB against a limit of 10, as long as 15-minute data for apartments stays in files outside it. I built it for the Ormonde. It works out 362 of the 363 bills we sent to the cent, from the facts as they stood the day each went out. The one it disagrees with is the bakery's November bill, and there the bill was wrong.

##### What I need you to decide

|                           | **Decision**                                                  | **What I recommend**                                                                                                                                                                                                                                                                                                                  |
|---------------------------|---------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Before Friday's bills** |                                                               |                                                                                                                                                                                                                                                                                                                                       |
| 1                         | Corrections for the Ormonde                                   | Send them. On the June bills: \$2,496.00 in credits to 49 accounts and a \$23.13 charge to the new tenant in 4B. By check: \$228.99 to four people who have left. The bakery gets \$1,965.60 for November, not the \$2,205.84 it asked for; Roger's reply is drafted.                                                                 |
| 2                         | 6C owes us \$318.54, because its wires were crossed with 6D's | Hold it and send James the explanation today. Over \$100 needs his signature. The words are on tab 4.                                                                                                                                                                                                                                 |
| 3                         | Store 2's June demand: 48.8 kW or 73.9 kW                     | Bill 48.8. The Terms date a change from the start of its day. Read that way, the new multiplier doubles a morning the old CTs were still measuring, and the shop pays \$859.71 too much. I use the hour of the change for demand and the day for everything else.                                                                     |
| **This month**            |                                                               |                                                                                                                                                                                                                                                                                                                                       |
| 4                         | The other 16 live buildings probably have the same two faults | Have Roger check them before January. The March price cut covers every building and is not credited. Apartments alone could be about \$8,500 if they use what the Ormonde does. And any demand customer working at 1 a.m. on November 2 may have been billed for two hours added together. The portal deletes that night in May 2027. |
| 5                         | When we start saving portal data                              | Now, not January. Each night the portal deletes a day we may need. The contract says six years, the portal keeps 18 months, and anything before December 2024 is already gone unless Roger saved it.                                                                                                                                  |
| **For the build**         |                                                               |                                                                                                                                                                                                                                                                                                                                       |
| 6                         | Where 15-minute detail is kept                                | Shops: in the database for six years. Apartments: a daily figure in the database for six years, the 15 minutes in zipped files. Brenda and Floyd each get most of what they asked for (page 7).                                                                                                                                       |
| 7                         | SQL Server 2019 to the end of 2032                            | Go live on it, and plan a free move to a newer Express version in 2029. Microsoft's security fixes for 2019 end in January 2030. Floyd should confirm the date.                                                                                                                                                                       |

#### The data on one page

Terry: start at any box and read along the lines. If something here could not describe a job you have done, tell me.

(picture)

Not drawn: three small helper tables (cycle, calendar and as_of) that only the arithmetic uses.

#### How it reads, with two of your own jobs

**Serial 30417722.** Terry wants to type a serial and see where the meter is and where it has been. This is what he gets. Type that number alone and two meters come back, because Dolan and Trivolt both have one. So a meter is known by maker and serial together.

| **Meter**        | **Where**  | **From**           | **To**      | **Read in**   | **Read out**  | **kWh** |
|------------------|------------|--------------------|-------------|---------------|---------------|---------|
| Dolan 30417722   | 2F         | on or before Oct 5 | Dec 11      | 66434         | 66951         | 517     |
|                  | shop shelf | Dec 11             | Feb 17      | 66951         | 66951         | 0       |
|                  | 7E         | Feb 17             | still there | 66951         | 68055 (Jun 5) | 1,104   |
| Trivolt 30417722 | 9C         | 2019, day unknown  | still there | 62474 (Oct 5) | 65804 (Jun 5) | 3,330   |

**6C and 6D.** The label on a socket says which apartment it should feed. From January 22 to May 29 it was not true. So the socket and the apartment are separate boxes, and the wiring between them has dates. These are the rows that stand today:

| **Socket** | **Really fed** | **From**     | **To** | **We learned it**       | **Says who**     |
|------------|----------------|--------------|--------|-------------------------|------------------|
| 6C         | 6C             | first record | Jan 22 | May 27                  | WO-2324          |
| 6D         | 6D             | first record | Jan 22 | May 27                  | WO-2324          |
| 6C         | 6D             | Jan 22       | May 29 | May 27, end date May 29 | WO-2324, WO-2332 |
| 6D         | 6C             | Jan 22       | May 29 | May 27, end date May 29 | WO-2324, WO-2332 |
| 6C         | 6C             | May 29       |        | May 29                  | WO-2332          |
| 6D         | 6D             | May 29       |        | May 29                  | WO-2332          |

The kiosk uses the same table. Until May 19 its wiring row says "behind B2", so its kWh come off the bakery by themselves. From May 19 it says "behind the Con Edison meter" and nothing comes off. Roger no longer does it by hand.

##### Two kinds of date

Every green box carries two kinds of date. One says **when it was true in the building**. The other says **when we learned it**, and when we stopped believing it. Nobody types over a fact. The old row is marked withdrawn and a new one goes in beside it.

That is what lets you see any month both ways. Ask for 6D's March bill as of March 9 and you get the \$159.15 we sent, because on that day nobody knew about the wires. Ask as of June 9 and you get \$55.09. Both come from the same tables and the same arithmetic.

##### Why not one row per apartment

You pictured one row with tenant, meter and rate. Eight months at the Ormonde broke that more than twenty times: eleven move-ins, move-outs and hand-overs, three meter swaps, one CT change, one feed moved, one pair of crossed wires, two new rate sheets and a revision, one misread and one estimate. Each time, the one row would have been typed over and the old bill could not have been worked out again. You still get one line per apartment, in the view **v_unit_now**. It is worked out from the dated rows, not stored.

#### What each table holds, and why it is there

You asked for about a dozen. There are 16, plus three helpers. The four over a dozen are **wiring** (crossed wires, loads behind another meter), **correction** (James's contract), **daily_use** (Brenda's history at a size that fits) and **source** (who says so). I could not drop any without dropping something one of you asked for. The last column is what the Ormonde has loaded.

| **Table**              | **Holds**                                                          | **Why it is there**                                                                      | **Rows** |
|------------------------|--------------------------------------------------------------------|------------------------------------------------------------------------------------------|----------|
| **building**           | Site code, name, address                                           | One database for all 19                                                                  | 1        |
| **unit**               | Each apartment, shop, house load, and the Con Edison service       | Tenants and loads belong to it, whatever the meter                                       | 54       |
| **socket**             | Each position where a meter plugs in, by its label                 | Stays put while meters come and go                                                       | 55       |
| **wiring**             | What a socket feeds and which meter is upstream, with dates        | The label can be wrong. Takes the kiosk off the bakery. Finds the building's missing kWh | 65       |
| **meter**              | Maker and serial, and where the dials roll over                    | Meters get reused, and serials repeat across makers                                      | 57       |
| **install**            | Meter, socket and multiplier, with dates and clock time            | Meter history. A CT change is a new row with a new multiplier                            | 63       |
| **reading**            | Register reads, actual or estimated                                | Energy is billed from these. The read belongs to the meter, so it survives a move        | 518      |
| **interval_15min**     | 15-minute kWh for shop meters                                      | Demand, and proof of it for six years                                                    | 23,824   |
| **daily_use**          | kWh per meter per day                                              | Usage questions from any apartment, at 1/96 of the size                                  | 248      |
| **holder**             | Whoever pays: name, phone, mailing address                         | One envelope for several accounts. Keeps names in one locked place                       | 56       |
| **account**            | Account number, payer, rate class, opened, file closed             | What we bill. "File closed" is kept apart from the end of service                        | 59       |
| **occupancy**          | Which account had which unit, with dates                           | Splits a month between tenants. Finds empty apartments. Lets one account have two units  | 68       |
| **price**              | One price for a class and charge, from a day on                    | A revision is new rows, so old bills still work out                                      | 24       |
| **bill**               | Every bill exactly as it went out                                  | James's auditors, and the thing corrections point to                                     | 363      |
| **correction**         | Amount, the bill it corrects, the words, sign-off, how it was sent | Contract: its own line, naming the bill                                                  | 0        |
| **source**             | Log lines, rate sheets, e-mails, workbook tabs                     | Every fact can be traced to paper                                                        | 42       |
| cycle, calendar, as_of | Billing months, days, and the days to look back from               | Splitting by days becomes a lookup                                                       | helpers  |

**correction** is empty because nothing has been sent yet. What is due is worked out fresh each time, so it cannot go stale. Once Friday's lines are entered, they are subtracted and nobody is credited twice. I tried that on a copy. The PDFs of old bills were not in the folder, so the column that points to them is empty too. **daily_use** has only the four shop meters, because those are the only exports Roger pulled.

The arithmetic is in the file too, as views. **v_unit_now** is today's list. **v_charge** gives every bill for every month as of any listed day, **v_correction** sets bills sent against bills due, and **v_meter_life** is Terry's lookup and shows no names.

#### What the database itself enforces

These hold whoever is typing and whatever program they use. I tried to break each one on a copy of the Ormonde file, and each refused.

| **Rule**                                                                                                                                                | **Why**                                                            |
|---------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------|
| A bill that has gone out cannot be changed, deleted or sent again under its number                                                                      | Contract with Fenwick & Dray                                       |
| A correction must name a bill we really sent, carry words, and go to the same payer                                                                     | Contract                                                           |
| Charges to one payer over \$100 in total cannot be marked sent until a name and date of approval are in. Once approved, the amount and words are locked | James's sign-off. Splitting into small lines does not get round it |
| Checks are for credits only. A sent correction is never edited                                                                                          | Same                                                               |
| A socket holds one meter at a time. A meter is in one socket at a time                                                                                  | Terry's log, kept honest                                           |
| A socket feeds one unit at a time. A unit has one account at a time. An account may have many units                                                     | 8A and 8B. No day billed twice                                     |
| Maker and serial together are unique                                                                                                                    | 30417722                                                           |
| Readings, installs, wiring, occupancy and prices cannot be typed over or deleted, only withdrawn and replaced                                           | Yolanda's "as billed and as it should have been"                   |
| One standing read per meter per day, and it must fit the dials                                                                                          | Five digits. Rollover is worked out, not typed                     |
| A 15-minute interval loads once, by the meter's own counter                                                                                             | The portal re-sends rows: 32 in our two files                      |
| 15-minute data cannot be deleted inside six years                                                                                                       | Contract                                                           |
| A demand bill must have a kW. Energy, demand and customer charge must add up to the total                                                               | Plain sense                                                        |

##### What it cannot enforce

Some things are only suspicious, not impossible. The view **v_look_at** lists them, and Roger should read it before every run: an estimate with no real read after it, a meter moved with no read that day, a meter not read on the 5th, use above a fifth of the dial between reads, a day with intervals missing, a shop with no account. For the Ormonde today it is empty.

Who may see what is set by logins, which SQLite does not have. On SQL Server, Brenda and you get the holder table. Terry gets the meter views and no names. Roger enters readings and runs bills.

#### How big it gets

**It fits, with 15-minute data in the database for shops only.** Floyd's list adds up to 3,076 meters once the two new buildings join. January 2027 to the end of 2032 is 2,192 days, at 96 intervals a day.

(picture)

Database size if we keep every meter's 15-minute data in it, and with this design.

|                                                                        | **Meters** | **Rows to end of 2032** | **Size**   |
|------------------------------------------------------------------------|------------|-------------------------|------------|
| **Everything, as Floyd and Brenda asked**                              | 3,076      | 647 million             | **32 GB**  |
| **This design**                                                        |            |                         | **3.6 GB** |
| 15-minute, small shops and demand, from 2027                           | 229        | 48.2 million            | 2.4 GB     |
| 15-minute, same meters in the 17 live buildings, back to December 2024 | 197        | 14.2 million            | 0.7 GB     |
| Daily kWh, every meter                                                 | 3,076      | 6.7 million             | 0.2 GB     |
| Readings, bills, accounts and the rest, with room to spare             |            | under 1 million         | 0.3 GB     |

**The limit is the software, not the disk.** Floyd has 1.3 TB free, but SQL Server 2019 Express stops at 10 GB for one database. With every meter in it we would hit that at about the end of 2028. I counted 50 bytes a row: 28 for the data, 15 for the index that stops a time loading twice, and the rest for half-empty pages. Even at a bare 28 bytes it comes to 18 GB. SQL Server can compress tables, but I would not stake the billing system on it, and I have not tested it.

**The contract needs less than we keep.** Only 121 meters set anyone's demand from 2027: the 92 demand meters and the 29 that sit behind one. I included all 229 shop meters because both of Brenda's old disputes were shops, and it costs about 1 GB.

**The file archive is small too.** Every meter's 15 minutes for six years is about 26 GB as plain files. The portal says zipping cuts that to a tenth. Our two files came down to a sixth, so allow 4 to 5 GB. It goes on the server's disk with a copy on the NAS. At 12 MB a night before zipping, it does not strain anything.

**Two practical points for Floyd.** Express has no built-in scheduler, so the nightly pull runs from Windows Task Scheduler. And Windows Server 2022 loses its own security fixes in October 2031, inside this period, on a machine that will be eight years old. The free SQL Server 2025 Express is announced with a 50 GB limit. If that holds when he upgrades, the apartment question can be reopened.

#### What we keep, and for how long

| **What**                                                   | **Detail**                  | **Where**                             | **How long**                                                                                                  |
|------------------------------------------------------------|-----------------------------|---------------------------------------|---------------------------------------------------------------------------------------------------------------|
| Bills and corrections                                      | Every line, plus the PDF    | Database; PDFs on the shared drive    | At least six years. I would never delete them, they are tiny                                                  |
| Readings, installs, wiring, occupancy, prices, Terry's log | Every version               | Database                              | As long as the bills. Without them a bill cannot be worked out again                                          |
| 15-minute data, shop meters                                | Every interval              | Database                              | Six years after the bill, then a yearly clear-out                                                             |
| Daily kWh, every meter                                     | One figure a day            | Database                              | Six years                                                                                                     |
| 15-minute data, every meter                                | Every interval, as received | Zipped files, one a night, two copies | Six years, then delete by the month                                                                           |
| Names and phone numbers                                    |                             | Database, locked table                | Six years after the last bill, then blanked                                                                   |
| Today's workbooks                                          | Frozen, read-only           | Shared drive                          | Six years after the last bill made with them. At go-live the contract still covers bills back to January 2021 |

#### Who gets what

These requests pull against each other, or against the contract. This is where I came down.

| **Who**     | **Asked for**                                              | **Gets**                                                                                                                                                          | **Why**                                                                                                     |
|-------------|------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------|
| **Brenda**  | 15-minute chart, any apartment, all six years              | Last 18 months: 15 minutes, on the portal as now. Older: a daily chart at once, and the 15 minutes for a given apartment and day loaded from the files when asked | It does not fit. By her count the question has gone past a year twice, both shops. Shops have all six years |
| **Brenda**  | Fix a read once, and the old bill reprints right           | Fixes it once. The database works out the right bill and the correction line. The old bill reprints as it was sent                                                | Contract: the auditors pull the bill the tenant got                                                         |
| **James**   | A bill never changes. Corrections named. Over \$100 signed | All of it                                                                                                                                                         | It is the contract                                                                                          |
| **Floyd**   | Every interval from every meter, every night, kept         | All of it, in files. Shops also in the database                                                                                                                   | "Nobody can say we lost it" needs a copy, not a table                                                       |
| **Floyd**   | One database, 2019 Express, ordinary SQL                   | All three. The 29 triggers and a few date functions need rewording, and the file says where                                                                       | Upgrade by the end of 2029                                                                                  |
| **Terry**   | The serial is the meter                                    | Types a serial and gets its whole history. If two makers share it, he sees both                                                                                   | 30417722                                                                                                    |
| **Roger**   | A way to go back when prices change                        | Type the new sheet once. Every bill it touches is reworked                                                                                                        | The March revision is one sheet, three prices, and it changed 104 bills                                     |
| **Yolanda** | A dozen tables. One row per apartment                      | 16 and three helpers. One line per apartment, in the view v_unit_now                                                                                              | Page 3                                                                                                      |

#### How I read the records

Where a record could be read more than one way, this is the way I went. If you know better, tell me and one row changes.

| **Record**                                                            | **How I read it**                                                  | **Why, and what it moves**                                                                                                                                                                     |
|-----------------------------------------------------------------------|--------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **5D meter swap.** The log gives no day                               | May 15                                                             | First signal from the new meter was May 15 at 2:22 p.m., and it had counted 38 by May 18. The log's May 22 is the Friday it was written up. Moves the split between two tenants and two prices |
| **Terry's log dates**                                                 | The day in the text, never "Written up"                            | He writes it up on Fridays. I keep both                                                                                                                                                        |
| **4B, March 5.** 31544 on the sheet, 31454 in Terry's photo           | 31454                                                              | Two digits swapped. \$26.37 back to the old tenant, price cut included, and \$23.13 from the new one                                                                                           |
| **6C and 6D, March 20.** Read at the 6D meter when the tenant changed | It measured 6C that day                                            | So 6D's share comes from the 6C meter, whose March 5 to April 5 use is split by days: 15 and 16                                                                                                |
| **7B, May 5.** Estimate 48,210, then 48,187 on June 5                 | Estimate dropped                                                   | Terms 8. The 379 kWh from April 5 are spread over 61 days. Taken literally, the meter ran backwards, or round the dial                                                                         |
| **"Closed" on Brenda's list**                                         | Not the end of service                                             | It is the deposit date. I used the move-out read. 2D has no Closed date but its tenant left May 22, so the owner pays from then                                                                |
| **November 2, 1 to 2 a.m.**                                           | Two separate hours                                                 | The meter's own counter runs straight through both. The portal's clock shows the same times twice                                                                                              |
| **Kiosk and Store 2 changes.** May 19 and May 21                      | By day for kWh. By the clock for demand                            | Decision 3. For the bakery it makes no difference                                                                                                                                              |
| **Store 2 multiplier.** 20 on the riser, 40 in the workbook           | Both                                                               | 20 until May 21, 40 after                                                                                                                                                                      |
| **8A and 8B**                                                         | One account and one customer charge from May 20, both meters added | Terms 4. The old 8B account gets its own last bill                                                                                                                                             |
| **3E in January, 9F in May.** The read drops                          | Past 99999                                                         | Five digits                                                                                                                                                                                    |
| **When meters were first installed**                                  | "On or before October 5"                                           | The records start there. For 9C there is a remark, "since 2019", and no day                                                                                                                    |
| **"The day we learned it"**                                           | The day Terry found it, not the day he wrote it up                 | May 27 for the crossed wires. The log has May 29                                                                                                                                               |
| **December to May demand**                                            | As Roger billed it                                                 | He asked me to. I have not checked it. The portal still has those months, and I would pull them                                                                                                |
| **James's \$100**                                                     | Net, per payer, over all their bills                               | Only 6C passes it. 4B's \$23.13 goes on the June bill, and James should see the words first                                                                                                    |

#### What I checked, and what is left

| **Check**                                                                               | **Result**                                                             |
|-----------------------------------------------------------------------------------------|------------------------------------------------------------------------|
| Rework all 363 bills from the facts known the day each went out                         | 362 match to the cent. The other is OR2511-049, where the kW was wrong |
| Work the same bills out a second way, straight from the input files, with separate code | No differences, for every account and month, then and now              |
| Con Edison's meter against ours, eight months                                           | 2.2 to 2.8 percent missing every month. June is 2.58                   |
| Run schema.sql from empty, load, then try to break the rules on a copy, 30 ways         | Loads clean. All 30 were refused                                       |
| Post the June bills and corrections on a copy                                           | Credits land once. 6C is blocked until signed, then goes through       |

**Not done.** Nothing has been run on SQL Server. When Floyd has moved it, repeat the 363-bill check there before anyone relies on it. In the SQLite file some of Roger's queries take up to 15 seconds, because the views work out every bill as of ten different days. On SQL Server that day should become a setting, so only one is worked out. The design has no screens for typing yet. The other 18 buildings will each need what the Ormonde needed: their own riser sheet, and a careful read of their log.

## ormonde.db

[Open the file](output/ormonde.db) · SQLite database, 2.4 MB

**Table: source** (42 rows)

| source\_id | kind | ref | written\_on | job\_day | written\_by | place | body |
|---|---|---|---|---|---|---|---|
| 1 | drawing | Riser sheet E-1 | 2025-09-18 |   | F. Luna |   | One-line riser and meter sheet. Socket label = apartment served. |
| 2 | workbook | Workbook: Units | 2026-06-08 |   | R. Gibson |   | Shows what is true on the day. Old meters are typed over. |
| 3 | workbook | Workbook: Accounts | 2026-06-05 |   | B. Tidwell |   |   |
| 4 | workbook | Workbook: Monthly reads | 2026-06-05 |   | R. Gibson |   |   |
| 5 | workbook | Workbook: Other reads |   |   | R. Gibson |   | Off-cycle reads for moves, with the day each was typed in. |
| 6 | bills file | Bills issued 2025-11 to 2026-05 |   |   | R. Gibson |   |   |
| 7 | portal | Portal export intervals\_2025-11.csv |   |   |   |   |   |
| 8 | portal | Portal export intervals\_2026-06.csv |   |   |   |   |   |
| 9 | e-mail | Lantern Point e-mail 2026-06-04 | 2026-06-04 |   | T. Bell |   | Export layout and device list. 60237812 first heard 05/15/2026 14:22. 7B silent 05/03 02:15 to 05/07 13:30. |
| 10 | e-mail | Bakery e-mail 2026-06-02 | 2026-06-02 |   | B. Richardson |   | Disputes OR2511-049, 145.5 kW. |
| 11 | rate sheet | Rate Sheet 14 | 2025-09-12 |   |   |   |   |
| 12 | rate sheet | Rate Sheet 15 | 2025-12-12 |   |   |   |   |
| 13 | rate sheet | Rate Sheet 15, Revision 1 | 2026-03-18 |   |   |   |   |
| 14 | rate sheet | Rate Sheet 16 | 2026-04-24 |   |   |   |   |
| 15 | field log | WO-2207 | 2025-10-03 | 2025-10-01 | T. Chapman | All floors | Wed 10/1 and Thu 10/2: fall shutoff test. Dropped every apartment breaker one at a time, right meter stopped every time. 6D and 8F done twice, tenant had a UPS. All good. |

… (27 more rows in the original file)

**Table: building** (1 rows)

| building\_id | site\_code | name | address | live\_since |
|---|---|---|---|---|
| 1 | 0117 | The Ormonde | 412 East 19th Street | 2019 |

**Table: unit** (54 rows)

| unit\_id | building\_id | label | kind | use\_note | rooms |
|---|---|---|---|---|---|
| 1 | 1 | 2A | apartment |   | 4 |
| 2 | 1 | 2B | apartment |   | 3 |
| 3 | 1 | 2C | apartment |   | 2 |
| 4 | 1 | 2D | apartment |   | 3 |
| 5 | 1 | 2E | apartment |   | 4 |
| 6 | 1 | 2F | apartment |   | 1 |
| 7 | 1 | 3A | apartment |   | 4 |
| 8 | 1 | 3B | apartment |   | 3 |
| 9 | 1 | 3C | apartment |   | 2 |
| 10 | 1 | 3D | apartment |   | 3 |
| 11 | 1 | 3E | apartment |   | 4 |
| 12 | 1 | 3F | apartment |   | 1 |
| 13 | 1 | 4A | apartment |   | 4 |
| 14 | 1 | 4B | apartment |   | 3 |
| 15 | 1 | 4C | apartment |   | 2 |

… (39 more rows in the original file)

**Table: socket** (55 rows)

| socket\_id | building\_id | label | keep\_15min |
|---|---|---|---|
| 1 | 1 | 2A | 0 |
| 2 | 1 | 2B | 0 |
| 3 | 1 | 2C | 0 |
| 4 | 1 | 2D | 0 |
| 5 | 1 | 2E | 0 |
| 6 | 1 | 2F | 0 |
| 7 | 1 | 3A | 0 |
| 8 | 1 | 3B | 0 |
| 9 | 1 | 3C | 0 |
| 10 | 1 | 3D | 0 |
| 11 | 1 | 3E | 0 |
| 12 | 1 | 3F | 0 |
| 13 | 1 | 4A | 0 |
| 14 | 1 | 4B | 0 |
| 15 | 1 | 4C | 0 |

… (40 more rows in the original file)

**Table: wiring** (65 rows)

| wiring\_id | socket\_id | unit\_id | behind\_socket\_id | from\_date | to\_date | from\_at | to\_at | from\_basis | known\_on | withdrawn\_on | source\_id |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 55 | 2025-09-18 |   | 2025-09-18 00:00 |   | first seen | 2025-09-18 |   | 1 |
| 2 | 2 | 2 | 55 | 2025-09-18 |   | 2025-09-18 00:00 |   | first seen | 2025-09-18 |   | 1 |
| 3 | 3 | 3 | 55 | 2025-09-18 |   | 2025-09-18 00:00 |   | first seen | 2025-09-18 |   | 1 |
| 4 | 4 | 4 | 55 | 2025-09-18 |   | 2025-09-18 00:00 |   | first seen | 2025-09-18 |   | 1 |
| 5 | 5 | 5 | 55 | 2025-09-18 |   | 2025-09-18 00:00 |   | first seen | 2025-09-18 |   | 1 |
| 6 | 6 | 6 | 55 | 2025-09-18 |   | 2025-09-18 00:00 |   | first seen | 2025-09-18 |   | 1 |
| 7 | 7 | 7 | 55 | 2025-09-18 |   | 2025-09-18 00:00 |   | first seen | 2025-09-18 |   | 1 |
| 8 | 8 | 8 | 55 | 2025-09-18 |   | 2025-09-18 00:00 |   | first seen | 2025-09-18 |   | 1 |
| 9 | 9 | 9 | 55 | 2025-09-18 |   | 2025-09-18 00:00 |   | first seen | 2025-09-18 |   | 1 |
| 10 | 10 | 10 | 55 | 2025-09-18 |   | 2025-09-18 00:00 |   | first seen | 2025-09-18 |   | 1 |
| 11 | 11 | 11 | 55 | 2025-09-18 |   | 2025-09-18 00:00 |   | first seen | 2025-09-18 |   | 1 |
| 12 | 12 | 12 | 55 | 2025-09-18 |   | 2025-09-18 00:00 |   | first seen | 2025-09-18 |   | 1 |
| 13 | 13 | 13 | 55 | 2025-09-18 |   | 2025-09-18 00:00 |   | first seen | 2025-09-18 |   | 1 |
| 14 | 14 | 14 | 55 | 2025-09-18 |   | 2025-09-18 00:00 |   | first seen | 2025-09-18 |   | 1 |
| 15 | 15 | 15 | 55 | 2025-09-18 |   | 2025-09-18 00:00 |   | first seen | 2025-09-18 |   | 1 |

… (50 more rows in the original file)

**Table: meter** (57 rows)

| meter\_id | make | serial | rolls\_over\_at | note |
|---|---|---|---|---|
| 1 | Dolan | 30416264 | 100000 |   |
| 2 | Dolan | 30415842 | 100000 |   |
| 3 | Dolan | 30415809 | 100000 |   |
| 4 | Dolan | 30415488 | 100000 |   |
| 5 | Dolan | 30413229 | 100000 |   |
| 6 | Dolan | 30417722 | 100000 | Display replaced winter 2025-26, register kept |
| 7 | Trivolt | 60236989 | 100000 |   |
| 8 | Dolan | 30412799 | 100000 |   |
| 9 | Dolan | 30418607 | 100000 |   |
| 10 | Dolan | 30414708 | 100000 |   |
| 11 | Dolan | 30417408 | 100000 |   |
| 12 | Dolan | 30415007 | 100000 |   |
| 13 | Dolan | 30416139 | 100000 |   |
| 14 | Dolan | 30412627 | 100000 |   |
| 15 | Dolan | 30415426 | 100000 |   |

… (42 more rows in the original file)

**Table: install** (63 rows)

| install\_id | meter\_id | socket\_id | multiplier | from\_date | to\_date | from\_at | to\_at | from\_basis | known\_on | withdrawn\_on | source\_id |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 2025-10-05 |   | 2025-10-05 00:00 |   | first seen | 2025-10-05 |   | 4 |
| 2 | 2 | 2 | 1 | 2025-10-05 |   | 2025-10-05 00:00 |   | first seen | 2025-10-05 |   | 4 |
| 3 | 3 | 3 | 1 | 2025-10-05 |   | 2025-10-05 00:00 |   | first seen | 2025-10-05 |   | 4 |
| 4 | 4 | 4 | 1 | 2025-10-05 |   | 2025-10-05 00:00 |   | first seen | 2025-10-05 |   | 4 |
| 5 | 5 | 5 | 1 | 2025-10-05 |   | 2025-10-05 00:00 |   | first seen | 2025-10-05 |   | 4 |
| 6 | 6 | 6 | 1 | 2025-10-05 |   | 2025-10-05 00:00 |   | first seen | 2025-10-05 | 2025-12-11 | 4 |
| 7 | 6 | 6 | 1 | 2025-10-05 | 2025-12-11 | 2025-10-05 00:00 | 2025-12-11 00:00 | first seen | 2025-12-11 |   | 21 |
| 8 | 7 | 6 | 1 | 2025-12-11 |   | 2025-12-11 00:00 |   | exact | 2025-12-11 |   | 21 |
| 9 | 8 | 7 | 1 | 2025-10-05 |   | 2025-10-05 00:00 |   | first seen | 2025-10-05 |   | 4 |
| 10 | 9 | 8 | 1 | 2025-10-05 |   | 2025-10-05 00:00 |   | first seen | 2025-10-05 |   | 4 |
| 11 | 10 | 9 | 1 | 2025-10-05 |   | 2025-10-05 00:00 |   | first seen | 2025-10-05 |   | 4 |
| 12 | 11 | 10 | 1 | 2025-10-05 |   | 2025-10-05 00:00 |   | first seen | 2025-10-05 |   | 4 |
| 13 | 12 | 11 | 1 | 2025-10-05 |   | 2025-10-05 00:00 |   | first seen | 2025-10-05 |   | 4 |
| 14 | 13 | 12 | 1 | 2025-10-05 |   | 2025-10-05 00:00 |   | first seen | 2025-10-05 |   | 4 |
| 15 | 14 | 13 | 1 | 2025-10-05 |   | 2025-10-05 00:00 |   | first seen | 2025-10-05 |   | 4 |

… (48 more rows in the original file)

**Table: reading** (518 rows)

| reading\_id | meter\_id | read\_date | value | kind | why | known\_on | withdrawn\_on | replaces\_id | source\_id |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2025-10-05 | 18892 | actual | monthly | 2025-10-05 |   |   | 4 |
| 2 | 1 | 2025-11-05 | 19312 | actual | monthly | 2025-11-05 |   |   | 4 |
| 3 | 1 | 2025-12-05 | 19757 | actual | monthly | 2025-12-05 |   |   | 4 |
| 4 | 1 | 2026-01-05 | 20261 | actual | monthly | 2026-01-05 |   |   | 4 |
| 5 | 1 | 2026-02-05 | 20770 | actual | monthly | 2026-02-05 |   |   | 4 |
| 6 | 1 | 2026-03-05 | 21217 | actual | monthly | 2026-03-05 |   |   | 4 |
| 7 | 1 | 2026-04-05 | 21612 | actual | monthly | 2026-04-05 |   |   | 4 |
| 8 | 1 | 2026-05-05 | 21941 | actual | monthly | 2026-05-05 |   |   | 4 |
| 9 | 1 | 2026-06-05 | 22409 | actual | monthly | 2026-06-05 |   |   | 4 |
| 10 | 2 | 2025-10-05 | 78374 | actual | monthly | 2025-10-05 |   |   | 4 |
| 11 | 2 | 2025-11-05 | 78790 | actual | monthly | 2025-11-05 |   |   | 4 |
| 12 | 2 | 2025-12-05 | 79250 | actual | monthly | 2025-12-05 |   |   | 4 |
| 13 | 2 | 2026-01-05 | 79802 | actual | monthly | 2026-01-05 |   |   | 4 |
| 14 | 2 | 2026-02-05 | 80317 | actual | monthly | 2026-02-05 |   |   | 4 |
| 15 | 2 | 2026-03-05 | 80743 | actual | monthly | 2026-03-05 |   |   | 4 |

… (503 more rows in the original file)

**Table: interval\_15min** (23,824 rows)

| meter\_id | seq | end\_utc | utc\_offset\_min | kwh |
|---|---|---|---|---|
| 53 | 90412 | 2025-10-05 04:15 | -240 | 0.158 |
| 53 | 90413 | 2025-10-05 04:30 | -240 | 0.12 |
| 53 | 90414 | 2025-10-05 04:45 | -240 | 0.107 |
| 53 | 90415 | 2025-10-05 05:00 | -240 | 0.121 |
| 53 | 90416 | 2025-10-05 05:15 | -240 | 0.125 |
| 53 | 90417 | 2025-10-05 05:30 | -240 | 0.124 |
| 53 | 90418 | 2025-10-05 05:45 | -240 | 0.145 |
| 53 | 90419 | 2025-10-05 06:00 | -240 | 0.146 |
| 53 | 90420 | 2025-10-05 06:15 | -240 | 0.122 |
| 53 | 90421 | 2025-10-05 06:30 | -240 | 0.147 |
| 53 | 90422 | 2025-10-05 06:45 | -240 | 0.106 |
| 53 | 90423 | 2025-10-05 07:00 | -240 | 0.142 |
| 53 | 90424 | 2025-10-05 07:15 | -240 | 0.116 |
| 53 | 90425 | 2025-10-05 07:30 | -240 | 0.105 |
| 53 | 90426 | 2025-10-05 07:45 | -240 | 0.127 |

… (23,809 more rows in the original file)

**Table: daily\_use** (248 rows)

| meter\_id | day | kwh | intervals |
|---|---|---|---|
| 51 | 2025-10-05 | 13.6215 | 96 |
| 51 | 2025-10-06 | 13.702 | 96 |
| 51 | 2025-10-07 | 13.4649 | 96 |
| 51 | 2025-10-08 | 14.0309 | 96 |
| 51 | 2025-10-09 | 13.7616 | 96 |
| 51 | 2025-10-10 | 13.7152 | 96 |
| 51 | 2025-10-11 | 13.8131 | 96 |
| 51 | 2025-10-12 | 13.6627 | 96 |
| 51 | 2025-10-13 | 13.5727 | 96 |
| 51 | 2025-10-14 | 13.5306 | 96 |
| 51 | 2025-10-15 | 13.5307 | 96 |
| 51 | 2025-10-16 | 13.5646 | 96 |
| 51 | 2025-10-17 | 13.6879 | 96 |
| 51 | 2025-10-18 | 13.6069 | 96 |
| 51 | 2025-10-19 | 13.6079 | 96 |

… (233 more rows in the original file)

**Table: holder** (56 rows)

| holder\_code | name | phone | mail\_to | one\_envelope |
|---|---|---|---|---|
| H-001 | Ormonde Apartments Corp., c/o Fenwick &amp; Dray |   |   | 0 |
| H-347 |   |   |   | 0 |
| H-423 |   |   |   | 0 |
| H-301 |   |   |   | 0 |
| H-246 |   |   |   | 0 |
| H-180 |   |   |   | 0 |
| H-205 |   |   |   | 0 |
| H-207 |   |   |   | 1 |
| H-456 |   |   |   | 0 |
| H-113 |   |   |   | 0 |
| H-283 |   |   |   | 0 |
| H-367 |   |   |   | 0 |
| H-419 |   |   |   | 0 |
| H-151 |   |   |   | 0 |
| H-281 |   |   |   | 0 |

… (41 more rows in the original file)

**Table: account** (59 rows)

| account\_no | building\_id | holder\_code | rate\_class | pays\_for\_empty | opened\_on | file\_closed\_on | note |
|---|---|---|---|---|---|---|---|
| OR-1000 | 1 | H-001 | A | 1 | 2014-01-01 |   | Ormonde Apartments Corp., c/o Fenwick &amp; Dray. Empty apartments. |
| OR-1043 | 1 | H-347 | A | 0 | 2017-01-01 |   |   |
| OR-1046 | 1 | H-423 | A | 0 | 2017-05-15 |   |   |
| OR-1050 | 1 | H-301 | A | 0 | 2019-03-01 |   |   |
| OR-1052 | 1 | H-246 | A | 0 | 2014-02-01 |   | Moved out, deposit not settled yet |
| OR-1055 | 1 | H-180 | A | 0 | 2024-01-01 |   |   |
| OR-1060 | 1 | H-205 | A | 0 | 2020-08-01 |   |   |
| OR-1066 | 1 | H-207 | A | 0 | 2024-01-01 |   | Three apartments, wants one envelope |
| OR-1067 | 1 | H-456 | A | 0 | 2022-08-15 | 2026-05-26 |   |
| OR-1073 | 1 | H-113 | A | 0 | 2017-08-01 | 2025-12-26 |   |
| OR-1077 | 1 | H-283 | A | 0 | 2018-07-01 |   |   |
| OR-1082 | 1 | H-367 | A | 0 | 2014-06-01 |   |   |
| OR-1084 | 1 | H-419 | A | 0 | 2018-06-01 |   |   |
| OR-1086 | 1 | H-151 | A | 0 | 2016-08-01 |   |   |
| OR-1089 | 1 | H-281 | A | 0 | 2017-03-01 | 2026-03-17 | Final on the 3/5 monthly read |

… (44 more rows in the original file)

**Table: occupancy** (68 rows)

| occupancy\_id | account\_no | unit\_id | from\_date | to\_date | known\_on | withdrawn\_on | source\_id |
|---|---|---|---|---|---|---|---|
| 1 | OR-1130 | 28 | 2014-01-01 |   | 2014-01-01 | 2026-03-23 | 3 |
| 2 | OR-1130 | 28 | 2014-01-01 | 2026-03-20 | 2026-03-23 |   | 5 |
| 3 | OR-1052 | 4 | 2014-02-01 |   | 2014-02-01 | 2026-05-26 | 3 |
| 4 | OR-1052 | 4 | 2014-02-01 | 2026-05-22 | 2026-05-26 |   | 5 |
| 5 | OR-1146 | 33 | 2014-02-15 |   | 2014-02-15 |   | 3 |
| 6 | OR-1163 | 37 | 2014-04-01 |   | 2014-04-01 |   | 3 |
| 7 | OR-1082 | 11 | 2014-06-01 |   | 2014-06-01 |   | 3 |
| 8 | OR-1124 | 24 | 2014-08-01 |   | 2014-08-01 |   | 3 |
| 9 | OR-1138 | 31 | 2014-09-01 |   | 2014-09-01 |   | 3 |
| 10 | OR-1181 | 43 | 2015-01-15 |   | 2015-01-15 |   | 3 |
| 11 | OR-1179 | 42 | 2015-03-01 |   | 2015-03-01 |   | 3 |
| 12 | OR-1132 | 29 | 2016-02-01 |   | 2016-02-01 |   | 3 |
| 13 | OR-1133 | 30 | 2016-02-01 |   | 2016-02-01 |   | 3 |
| 14 | OR-1170 | 39 | 2016-05-01 |   | 2016-05-01 |   | 3 |
| 15 | OR-1086 | 13 | 2016-08-01 |   | 2016-08-01 |   | 3 |

… (53 more rows in the original file)

**Table: price** (24 rows)

| rate\_class | charge | effective\_from | known\_on | amount | source\_id |
|---|---|---|---|---|---|
| A | energy | 2025-10-01 | 2025-09-12 | 0.248 | 11 |
| A | customer | 2025-10-01 | 2025-09-12 | 14.5 | 11 |
| B | energy | 2025-10-01 | 2025-09-12 | 0.236 | 11 |
| B | customer | 2025-10-01 | 2025-09-12 | 24 | 11 |
| C | energy | 2025-10-01 | 2025-09-12 | 0.149 | 11 |
| C | demand | 2025-10-01 | 2025-09-12 | 31.2 | 11 |
| C | customer | 2025-10-01 | 2025-09-12 | 68 | 11 |
| A | energy | 2026-01-01 | 2025-12-12 | 0.2655 | 12 |
| A | customer | 2026-01-01 | 2025-12-12 | 15.25 | 12 |
| B | energy | 2026-01-01 | 2025-12-12 | 0.2515 | 12 |
| B | customer | 2026-01-01 | 2025-12-12 | 25 | 12 |
| C | energy | 2026-01-01 | 2025-12-12 | 0.1585 | 12 |
| C | demand | 2026-01-01 | 2025-12-12 | 33.1 | 12 |
| C | customer | 2026-01-01 | 2025-12-12 | 71 | 12 |
| A | energy | 2026-02-01 | 2026-03-18 | 0.257 | 13 |

… (9 more rows in the original file)

**Table: cycle** (87 rows)

| cycle | from\_date | to\_date | days |
|---|---|---|---|
| 2025-11 | 2025-10-05 | 2025-11-05 | 31 |
| 2025-12 | 2025-11-05 | 2025-12-05 | 30 |
| 2026-01 | 2025-12-05 | 2026-01-05 | 31 |
| 2026-02 | 2026-01-05 | 2026-02-05 | 31 |
| 2026-03 | 2026-02-05 | 2026-03-05 | 28 |
| 2026-04 | 2026-03-05 | 2026-04-05 | 31 |
| 2026-05 | 2026-04-05 | 2026-05-05 | 30 |
| 2026-06 | 2026-05-05 | 2026-06-05 | 31 |
| 2026-07 | 2026-06-05 | 2026-07-05 | 30 |
| 2026-08 | 2026-07-05 | 2026-08-05 | 31 |
| 2026-09 | 2026-08-05 | 2026-09-05 | 31 |
| 2026-10 | 2026-09-05 | 2026-10-05 | 30 |
| 2026-11 | 2026-10-05 | 2026-11-05 | 31 |
| 2026-12 | 2026-11-05 | 2026-12-05 | 30 |
| 2027-01 | 2026-12-05 | 2027-01-05 | 31 |

… (72 more rows in the original file)

**Table: calendar** (2,649 rows)

| day | day\_no | cycle |
|---|---|---|
| 2025-10-05 | 1 | 2025-11 |
| 2025-10-06 | 2 | 2025-11 |
| 2025-10-07 | 3 | 2025-11 |
| 2025-10-08 | 4 | 2025-11 |
| 2025-10-09 | 5 | 2025-11 |
| 2025-10-10 | 6 | 2025-11 |
| 2025-10-11 | 7 | 2025-11 |
| 2025-10-12 | 8 | 2025-11 |
| 2025-10-13 | 9 | 2025-11 |
| 2025-10-14 | 10 | 2025-11 |
| 2025-10-15 | 11 | 2025-11 |
| 2025-10-16 | 12 | 2025-11 |
| 2025-10-17 | 13 | 2025-11 |
| 2025-10-18 | 14 | 2025-11 |
| 2025-10-19 | 15 | 2025-11 |

… (2,634 more rows in the original file)

**Table: bill** (363 rows)

| bill\_no | cycle | issued\_on | account\_no | unit\_id | rate\_class | from\_date | to\_date | kwh | kw | energy | demand | customer | total | pdf\_file | source\_id |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| OR2511-001 | 2025-11 | 2025-11-10 | OR-1043 | 1 | A | 2025-10-05 | 2025-11-05 | 420 |   | 104.16 | 0 | 14.5 | 118.66 |   | 6 |
| OR2511-002 | 2025-11 | 2025-11-10 | OR-1046 | 2 | A | 2025-10-05 | 2025-11-05 | 416 |   | 103.17 | 0 | 14.5 | 117.67 |   | 6 |
| OR2511-003 | 2025-11 | 2025-11-10 | OR-1050 | 3 | A | 2025-10-05 | 2025-11-05 | 400 |   | 99.2 | 0 | 14.5 | 113.7 |   | 6 |
| OR2511-004 | 2025-11 | 2025-11-10 | OR-1052 | 4 | A | 2025-10-05 | 2025-11-05 | 470 |   | 116.56 | 0 | 14.5 | 131.06 |   | 6 |
| OR2511-005 | 2025-11 | 2025-11-10 | OR-1055 | 5 | A | 2025-10-05 | 2025-11-05 | 204 |   | 50.59 | 0 | 14.5 | 65.09 |   | 6 |
| OR2511-006 | 2025-11 | 2025-11-10 | OR-1060 | 6 | A | 2025-10-05 | 2025-11-05 | 236 |   | 58.53 | 0 | 14.5 | 73.03 |   | 6 |
| OR2511-007 | 2025-11 | 2025-11-10 | OR-1066 | 7 | A | 2025-10-05 | 2025-11-05 | 448 |   | 111.1 | 0 | 14.5 | 125.6 |   | 6 |
| OR2511-008 | 2025-11 | 2025-11-10 | OR-1067 | 8 | A | 2025-10-05 | 2025-11-05 | 432 |   | 107.14 | 0 | 14.5 | 121.64 |   | 6 |
| OR2511-009 | 2025-11 | 2025-11-10 | OR-1073 | 9 | A | 2025-10-05 | 2025-11-05 | 277 |   | 68.7 | 0 | 14.5 | 83.2 |   | 6 |
| OR2511-010 | 2025-11 | 2025-11-10 | OR-1077 | 10 | A | 2025-10-05 | 2025-11-05 | 436 |   | 108.13 | 0 | 14.5 | 122.63 |   | 6 |
| OR2511-011 | 2025-11 | 2025-11-10 | OR-1082 | 11 | A | 2025-10-05 | 2025-11-05 | 353 |   | 87.54 | 0 | 14.5 | 102.04 |   | 6 |
| OR2511-012 | 2025-11 | 2025-11-10 | OR-1084 | 12 | A | 2025-10-05 | 2025-11-05 | 457 |   | 113.34 | 0 | 14.5 | 127.84 |   | 6 |
| OR2511-013 | 2025-11 | 2025-11-10 | OR-1086 | 13 | A | 2025-10-05 | 2025-11-05 | 255 |   | 63.24 | 0 | 14.5 | 77.74 |   | 6 |
| OR2511-014 | 2025-11 | 2025-11-10 | OR-1089 | 14 | A | 2025-10-05 | 2025-11-05 | 243 |   | 60.26 | 0 | 14.5 | 74.76 |   | 6 |
| OR2511-015 | 2025-11 | 2025-11-10 | OR-1094 | 15 | A | 2025-10-05 | 2025-11-05 | 419 |   | 103.91 | 0 | 14.5 | 118.41 |   | 6 |

… (348 more rows in the original file)

**Table: correction** (0 rows)

| correction\_id | corrects\_bill\_no | amount | words | prepared\_on | approved\_by | approved\_on | sent\_on | on\_bill\_no | check\_no |
|---|---|---|---|---|---|---|---|---|---|

**Table: as\_of** (10 rows)

| as\_of | why |
|---|---|
| 2025-11-10 | bills for 2025-11 went out |
| 2025-12-09 | bills for 2025-12 went out |
| 2026-01-09 | bills for 2026-01 went out |
| 2026-02-09 | bills for 2026-02 went out |
| 2026-03-09 | bills for 2026-03 went out |
| 2026-04-08 | bills for 2026-04 went out |
| 2026-05-08 | bills for 2026-05 went out |
| 2026-03-18 | Sheet 15 Revision 1 issued |
| 2026-05-27 | 6C and 6D found crossed |
| 2026-06-09 | now: everything known as of June 9 |

## schema.sql

[Open the file](output/schema.sql) · SQL code, 48 KB

```
-- Corlears Meter & Billing: billing database, all buildings
-- Runs from empty in SQLite 3.25 or later:   sqlite3 new.db < schema.sql
--
-- PART 1  tables (ordinary SQL)
-- PART 2  indexes
-- PART 3  triggers          (SQLite wording; Floyd rewrites these, see note there)
-- PART 4  views: the bill arithmetic and the questions people ask
-- PART 5  the calendar and the billing cycles, loaded from here to the end of 2032
--
-- THE TWO KINDS OF DATE
-- Every fact that can turn out wrong carries:
--   from_date / to_date   when it was true in the building. to_date is the first
--                         day it was no longer true. Empty = still true.
--   known_on / withdrawn_on  when we learned it, and when we stopped believing it.
-- Nobody types over a fact. To fix one, fill in withdrawn_on on the old row and
-- add a new row. That is how a bill can be worked out as the facts stood on any
-- day, and again as they stand now.
-- "As of day K" always means: known_on <= K and (withdrawn_on is null or withdrawn_on > K).
--
-- NOTES FOR THE MOVE TO SQL SERVER
--   * foreign keys: SQLite checks them only after PRAGMA foreign_keys = ON, which
--     must be sent on every connection. SQL Server always checks them.
--   * INTEGER PRIMARY KEY numbers itself in SQLite. Use INT IDENTITY there.
--   * interval_15min: SMALLDATETIME for end_utc, SMALLINT for utc_offset_min.
--   * Date functions (datetime, date, strftime, julianday) appear in one view
--     (v_interval), one trigger (interval_keep) and Part 5. Everything else avoids
--     date arithmetic by joining calendar.
--   * || joins text: use CONCAT. LENGTH is LEN. Only labels and one CHECK use them.
--   * The + 0.0000001 inside ROUND makes exact half cents round up despite binary
--     fractions. Keep it if the views run on FLOAT.
--   * Leave out the PRAGMA line.

PRAGMA foreign_keys = ON;

-- ============================================================ PART 1: TABLES

-- Where a fact came from: a line of Terry's log, a rate sheet, a workbook tab, an e-mail.
CREATE TABLE source (
    source_id     INTEGER      NOT NULL PRIMARY KEY,
    kind          VARCHAR(20)  NOT NULL CHECK (kind IN ('field log','rate sheet','workbook','portal','drawing','e-mail','bills file')),
    ref           VARCHAR(60)  NOT NULL UNIQUE,   -- WO-2324, Rate Sheet 15, ...
    written_on    DATE         NULL,              -- the date on the paper. For the log, the Friday.
    job_day       DATE         NULL,              -- the day the work was done. For the log, taken from the text.
    written_by    VARCHAR(40)  NULL,
    place         VARCHAR(40)  NULL,
    body          VARCHAR(1000) NULL
);

CREATE TABLE building (
    building_id   INTEGER      NOT NULL PRIMARY KEY,
    site_code     CHAR(4)      NOT NULL UNIQUE,   -- 0117
    name          VARCHAR(60)  NOT NULL,
    address       VARCHAR(120) NULL,
    live_since    VARCHAR(10)  NULL
);

-- A place that uses electricity: an apartment, a shop, the house load.
CREATE TABLE unit (
    unit_id       INTEGER      NOT NULL PRIMARY KEY,
    building_id   INTEGER      NOT NULL REFERENCES building (building_id),
    label         VARCHAR(20)  NOT NULL,          -- 6D, Store 1, Kiosk
    kind          VARCHAR(10)  NOT NULL CHECK (kind IN ('apartment','shop','house','service')),
    use_note      VARCHAR(60)  NULL,
    rooms         INTEGER      NULL CHECK (rooms > 0),
    UNIQUE (building_id, label)
);

-- A fixed position in the electric room or closet where a meter plugs in.
CREATE TABLE socket (
    socket_id     INTEGER      NOT NULL PRIMARY KEY,
    building_id   INTEGER      NOT NULL REFERENCES building (building_id),
    label         VARCHAR(20)  NOT NULL,          -- what the label on the panel says: 6D, B1, K1, M1
    keep_15min    INTEGER      NOT NULL DEFAULT 0 CHECK (keep_15min IN (0,1)), -- 1 = keep 15-minute data in this database
    UNIQUE (building_id, label)
);

-- What a socket really feeds, and which socket it hangs behind.
-- The label is not proof: 6C and 6D were crossed for four months.
CREATE TABLE wiring (
    wiring_id     INTEGER      NOT NULL PRIMARY KEY,
    socket_id     INTEGER      NOT NULL REFERENCES socket (socket_id),
    unit_id       INTEGER      NOT NULL REFERENCES unit (unit_id),      -- the unit whose load it carries
    behind_socket_id INTEGER   NULL REFERENCES socket (socket_id),      -- the meter upstream that also counts this load
    from_date     DATE         NOT NULL,
    to_date       DATE         NULL,
    from_at       DATETIME     NOT NULL,          -- clock time the job was finished, for half-hour demand
    to_at         DATETIME     NULL,
    from_basis    VARCHAR(12)  NOT NULL DEFAULT 'exact' CHECK (from_basis IN ('exact','year only','first seen','worked out')),
    known_on      DATE         NOT NULL,
    withdrawn_on  DATE         NULL,
    source_id     INTEGER      NOT NULL REFERENCES source (source_id),
    CHECK (to_date > from_date),
    CHECK (withdrawn_on >= known_on),
    CHECK (behind_socket_id <> socket_id),
    CHECK (from_at >= from_date),
    CHECK ((to_date IS NULL AND to_at IS NULL) OR (to_date IS NOT NULL AND to_at >= to_date))
);

-- One physical meter. Serial alone is not enough: Dolan and Trivolt both have a 30417722.
CREATE TABLE meter (
    meter_id      INTEGER      NOT NULL PRIMARY KEY,
    make          VARCHAR(20)  NOT NULL,
    serial        VARCHAR(20)  NOT NULL,
    rolls_over_at INTEGER      NOT NULL DEFAULT 100000 CHECK (rolls_over_at > 0), -- five whole digits
    note          VARCHAR(200) NULL,
    UNIQUE (make, serial)
);

-- Which meter was in which socket, when, and its CT multiplier while it was there.
-- New CTs on the same meter = close this row, open another with the new multiplier.
CREATE TABLE install (
    install_id    INTEGER      NOT NULL PRIMARY KEY,
    meter_id      INTEGER      NOT NULL REFERENCES meter (meter_id),
    socket_id     INTEGER      NOT NULL REFERENCES socket (socket_id),
    multiplier    INTEGER      NOT NULL CHECK (multiplier > 0),
    from_date     DATE         NOT NULL,
    to_date       DATE         NULL,
    from_at       DATETIME     NOT NULL,
    to_at         DATETIME     NULL,
    from_basis    VARCHAR(12)  NOT NULL DEFAULT 'exact' CHECK (from_basis IN ('exact','year only','first seen','worked out')),
    known_on      DATE         NOT NULL,
    withdrawn_on  DATE         NULL,
    source_id     INTEGER      NOT NULL REFERENCES source (source_id),
    CHECK (to_date > from_date),
    CHECK (withdrawn_on >= known_on),
    CHECK (from_at >= from_date),
    CHECK ((to_date IS NULL AND to_at IS NULL) OR (to_date IS NOT NULL AND to_at >= to_date))
);

-- What the face of the meter said. Belongs to the meter, not to the apartment.
CREATE TABLE reading (
    reading_id    INTEGER      NOT NULL PRIMARY KEY,
    meter_id      INTEGER      NOT NULL REFERENCES meter (meter_id),
    read_date     DATE         NOT NULL,          -- counts as the start of this day
    value         DECIMAL(9,2) NOT NULL CHECK (value >= 0),
    kind          VARCHAR(10)  NOT NULL CHECK (kind IN ('actual','estimate')),
    why           VARCHAR(40)  NOT NULL,          -- monthly, move-out, meter out, meter in, CT change ...
    known_on      DATE         NOT NULL,
    withdrawn_on  DATE         NULL,
    replaces_id   INTEGER      NULL REFERENCES reading (reading_id),
    source_id     INTEGER      NOT NULL REFERENCES source (source_id),
    CHECK (known_on >= read_date),
    CHECK (withdrawn_on >= known_on)
);

-- 15-minute data as the portal sends it, once each. Multiplier NOT applied.
-- Only for sockets marked keep_15min. Everything else goes to daily_use and the file archive.
CREATE TABLE interval_15min (
    meter_id      INTEGER      NOT NULL REFERENCES meter (meter_id),
    seq           INTEGER      NOT NULL,          -- the meter's own counter. Tells the two 1 a.m. hours apart.
    end_utc       DATETIME     NOT NULL,          -- end of the interval, universal time
    utc_offset_min INTEGER     NOT NULL CHECK (utc_offset_min IN (-240,-300)), -- add to end_utc for New York wall clock
    kwh           DECIMAL(9,4) NOT NULL CHECK (kwh >= 0),
    PRIMARY KEY (meter_id, seq),                  -- a resent row cannot load twice
    UNIQUE (meter_id, end_utc)
);

-- kWh per meter per day, for every meter, from the nightly pull. Multiplier NOT applied.
CREATE TABLE daily_use (
    meter_id      INTEGER      NOT NULL REFERENCES meter (meter_id),
    day           DATE         NOT NULL REFERENCES calendar (day),
    kwh           DECIMAL(9,3) NOT NULL CHECK (kwh >= 0),
    intervals     INTEGER      NOT NULL CHECK (intervals BETWEEN 1 AND 100), -- 96 is a full day, 92 and 100 at the clock changes
    PRIMARY KEY (meter_id, day)
);

-- Whoever pays. The only table with names. Terry's login gets no rights to it.
CREATE TABLE holder (
    holder_code   VARCHAR(10)  NOT NULL PRIMARY KEY, -- H-207
    name          VARCHAR(100) NULL,
    phone         VARCHAR(30)  NULL,
    mail_to       VARCHAR(200) NULL,
    one_envelope  INTEGER      NOT NULL DEFAULT 0 CHECK (one_envelope IN (0,1))
);

CREATE TABLE account (
    account_no    VARCHAR(10)  NOT NULL PRIMARY KEY, -- OR-1200
    building_id   INTEGER      NOT NULL REFERENCES building (building_id),
    holder_code   VARCHAR(10)  NOT NULL REFERENCES holder (holder_code),
    rate_class    CHAR(1)      NOT NULL CHECK (rate_class IN ('A','B','C')),
    pays_for_empty INTEGER     NOT NULL DEFAULT 0 CHECK (pays_for_empty IN (0,1)), -- the owner's account
    opened_on     DATE         NOT NULL,
    file_closed_on DATE        NULL,              -- deposit returned and file put away. NOT the end of service.
    note          VARCHAR(200) NULL
);

-- Which account had which unit, by day. This, not file_closed_on, decides who is billed.
-- Nobody here on a day = the apartment was empty and the owner's account pays.
CREATE TABLE occupancy (
    occupancy_id  INTEGER      NOT NULL PRIMARY KEY,
    account_no    VARCHAR(10)  NOT NULL REFERENCES account (account_no),
    unit_id       INTEGER      NOT NULL REFERENCES unit (unit_id),
    from_date     DATE         NOT NULL,          -- first day of service
    to_date       DATE         NULL,              -- day service ended (that day is the next one's)
    known_on      DATE         NOT NULL,
    withdrawn_on  DATE         NULL,
    source_id     INTEGER      NOT NULL REFERENCES source (source_id),
    CHECK (to_date > from_date),
    CHECK (withdrawn_on >= known_on)
);

-- One price, from a day on, until a later sheet replaces it. Revisions are new rows.
CREATE TABLE price (
    rate_class    CHAR(1)      NOT NULL CHECK (rate_class IN ('A','B','C')),
    charge        VARCHAR(10)  NOT NULL CHECK (charge IN ('energy','demand','customer')),
    effective_from DATE        NOT NULL,
    known_on      DATE         NOT NULL,          -- the day the sheet was issued
    amount        DECIMAL(8,4) NOT NULL CHECK (amount >= 0),
    source_id     INTEGER      NOT NULL REFERENCES source (source_id),
    PRIMARY KEY (rate_class, charge, effective_from, known_on)
);

-- The 5th up to the next 5th, named for the month it ends in.
CREATE TABLE cycle (
    cycle         CHAR(7)      NOT NULL PRIMARY KEY, -- 2026-03
    from_date     DATE         NOT NULL UNIQUE,
    to_date       DATE         NOT NULL UNIQUE,
    days          INTEGER      NOT NULL CHECK (days BETWEEN 28 AND 31),
    CHECK (to_date > from_date)
);

-- One row per day. Lets every split by day be a plain join.
CREATE TABLE calendar (
    day           DATE         NOT NULL PRIMARY KEY,
    day_no        INTEGER      NOT NULL UNIQUE,
    cycle         CHAR(7)      NOT NULL REFERENCES cycle (cycle)
);

-- What the tenant got, to the cent. Never changed, never deleted.
CREATE TABLE bill (
    bill_no       VARCHAR(12)  NOT NULL PRIMARY KEY, -- OR2603-028
    cycle         CHAR(7)      NOT NULL REFERENCES cycle (cycle),
    issued_on     DATE         NOT NULL,
    account_no    VARCHAR(10)  NOT NULL REFERENCES account (account_no),
    unit_id       INTEGER      NOT NULL REFERENCES unit (unit_id),
    rate_class    CHAR(1)      NOT NULL CHECK (rate_class IN ('A','B','C')),
    from_date     DATE         NOT NULL,
    to_date       DATE         NOT NULL,
    kwh           DECIMAL(10,2) NOT NULL,
    kw            DECIMAL(7,1) NULL,
    energy        DECIMAL(10,2) NOT NULL,
    demand        DECIMAL(10,2) NOT NULL DEFAULT 0,
    customer      DECIMAL(10,2) NOT NULL,
    total         DECIMAL(10,2) NOT NULL,         -- this cycle's charges. Corrections are separate lines.
    pdf_file      VARCHAR(200) NULL,              -- the copy the auditors pull
    source_id     INTEGER      NOT NULL REFERENCES source (source_id),
    UNIQUE (account_no, cycle, unit_id),
    CHECK (to_date > from_date),
    CHECK (rate_class <> 'C' OR kw IS NOT NULL),
    CHECK (ABS(total - energy - demand - customer) < 0.005)
);

-- A correction to a bill that has gone out. Its own line on a later bill, or a check.
-- Filled when the correction is sent or put to James. Nothing due is hidden meanwhile:
-- v_correction works it out fresh every time.
CREATE TABLE correction (
    correction_id INTEGER      NOT NULL PRIMARY KEY,
    corrects_bill_no VARCHAR(12) NOT NULL REFERENCES bill (bill_no),
    amount        DECIMAL(10,2) NOT NULL CHECK (amount <> 0), -- minus = we owe them
    words         VARCHAR(500) NOT NULL CHECK (LENGTH(words) >= 10), -- the explanation the tenant reads
    prepared_on   DATE         NOT NULL,
    approved_by   VARCHAR(40)  NULL,
    approved_on   DATE         NULL,
    sent_on       DATE         NULL,
    on_bill_no    VARCHAR(12)  NULL REFERENCES bill (bill_no),
    check_no      VARCHAR(20)  NULL,
    CHECK ((approved_by IS NULL AND approved_on IS NULL) OR (approved_by IS NOT NULL AND approved_on IS NOT NULL)),
    CHECK (on_bill_no IS NULL OR check_no IS NULL),
    CHECK (check_no IS NULL OR amount < 0),
    CHECK (on_bill_no <> corrects_bill_no),
    CHECK ((sent_on IS NULL AND on_bill_no IS NULL AND check_no IS NULL)
        OR (sent_on IS NOT NULL AND (on_bill_no IS NOT NULL OR check_no IS NOT NULL)))
);

-- The days the bill views work for. Add a day here to see every bill as the facts
-- stood that day. In SQL Server this can become a function parameter.
CREATE TABLE as_of (
    as_of         DATE         NOT NULL PRIMARY KEY,
    why           VARCHAR(80)  NOT NULL
);

-- =========================================================== PART 2: INDEXES

CREATE UNIQUE INDEX reading_one_live ON reading (meter_id, read_date) WHERE withdrawn_on IS NULL;
CREATE UNIQUE INDEX account_one_owner ON account (building_id) WHERE pays_for_empty = 1;
CREATE INDEX install_socket   ON install (socket_id, from_date);
CREATE INDEX install_meter    ON install (meter_id, from_date);
CREATE INDEX wiring_socket    ON wiring (socket_id, from_date);
CREATE INDEX wiring_behind    ON wiring (behind_socket_id);
CREATE INDEX occupancy_unit   ON occupancy (unit_id, from_date);
CREATE INDEX calendar_cycle   ON calendar (cycle, day);
CREATE INDEX bill_cycle       ON bill (cycle);
CREATE INDEX correction_bill  ON correction (corrects_bill_no);

-- ========================================================== PART 3: TRIGGERS
-- SQL Server: the same rules as AFTER INSERT, UPDATE triggers (INSTEAD OF DELETE for
-- the no-delete ones), joining to "inserted" and calling THROW 50001, '...', 1.

-- One meter per socket, and one socket per meter, on any day, in any version of the facts.
CREATE TRIGGER install_no_overlap BEFORE INSERT ON install
BEGIN
    SELECT RAISE(ABORT, 'install: that socket already has a meter, or that meter is already in a socket, on those dates')
     WHERE EXISTS (SELECT 1 FROM install x
                    WHERE (x.socket_id = NEW.socket_id OR x.meter_id = NEW.meter_id)
                      AND x.from_date < COALESCE(NEW.to_date, '9999-12-31')
                      AND COALESCE(x.to_date, '9999-12-31') > NEW.from_date
                      AND x.known_on < COALESCE(NEW.withdrawn_on, '9999-12-31')
                      AND COALESCE(x.withdrawn_on, '9999-12-31') > NEW.known_on);
END;

-- One answer to "what does this socket feed" on any day.
CREATE TRIGGER wiring_no_overlap BEFORE INSERT ON wiring
BEGIN
    SELECT RAISE(ABORT, 'wiring: that socket is already wired to something on those dates')
     WHERE EXISTS (SELECT 1 FROM wiring x
                    WHERE x.socket_id = NEW.socket_id
                      AND x.from_date < COALESCE(NEW.to_date, '9999-12-31')
                      AND COALESCE(x.to_date, '9999-12-31') > NEW.from_date
                      AND x.known_on < COALESCE(NEW.withdrawn_on, '9999-12-31')
                      AND COALESCE(x.withdrawn_on, '9999-12-31') > NEW.known_on);
END;

-- One account per unit on any day. An account may have many units.
CREATE TRIGGER occupancy_no_overlap BEFORE INSERT ON occupancy
BEGIN
    SELECT RAISE(ABORT, 'occupancy: that unit already has an account on those dates')
     WHERE EXISTS (SELECT 1 FROM occupancy x
                    WHERE x.unit_id = NEW.unit_id
                      AND x.from_date < COALESCE(NEW.to_date, '9999-12-31')
                      AND COALESCE(x.to_date, '9999-12-31') > NEW.from_date
                      AND x.known_on < COALESCE(NEW.withdrawn_on, '9999-12-31')
                      AND COALESCE(x.withdrawn_on, '9999-12-31') > NEW.known_on);
END;

-- A reading must fit on the dials.
CREATE TRIGGER reading_fits_dials BEFORE INSERT ON reading
BEGIN
    SELECT RAISE(ABORT, 'reading: more digits than the meter has')
     WHERE NEW.value >= (SELECT rolls_over_at FROM meter WHERE meter_id = NEW.meter_id);
END;

-- Facts are never typed over and never deleted. They are withdrawn, once.
CREATE TRIGGER reading_no_edit BEFORE UPDATE OF reading_id, meter_id, read_date, value, kind, why, known_on, replaces_id, source_id ON reading
BEGIN SELECT RAISE(ABORT, 'reading: do not type over it. Withdraw it and add the right one'); END;
CREATE TRIGGER reading_withdraw_once BEFORE UPDATE OF withdrawn_on ON reading WHEN OLD.withdrawn_on IS NOT NULL
BEGIN SELECT RAISE(ABORT, 'reading: already withdrawn'); END;
CREATE TRIGGER reading_no_delete BEFORE DELETE ON reading
BEGIN SELECT RAISE(ABORT, 'reading: withdraw it, do not delete it'); END;

CREATE TRIGGER install_no_edit BEFORE UPDATE OF install_id, meter_id, socket_id, multiplier, from_date, to_date, from_at, to_at, from_basis, known_on, source_id ON install
BEGIN SELECT RAISE(ABORT, 'install: do not type over it. Withdraw it and add the right one'); END;
CREATE TRIGGER install_withdraw_once BEFORE UPDATE OF withdrawn_on ON install WHEN OLD.withdrawn_on IS NOT NULL
BEGIN SELECT RAISE(ABORT, 'install: already withdrawn'); END;
CREATE TRIGGER install_no_delete BEFORE DELETE ON install
BEGIN SELECT RAISE(ABORT, 'install: withdraw it, do not delete it'); END;

CREATE TRIGGER wiring_no_edit BEFORE UPDATE OF wiring_id, socket_id, unit_id, behind_socket_id, from_date, to_date, from_at, to_at, from_basis, known_on, source_id ON wiring
BEGIN SELECT RAISE(ABORT, 'wiring: do not type over it. Withdraw it and add the right one'); END;
CREATE TRIGGER wiring_withdraw_once BEFORE UPDATE OF withdrawn_on ON wiring WHEN OLD.withdrawn_on IS NOT NULL
BEGIN SELECT RAISE(ABORT, 'wiring: already withdrawn'); END;
CREATE TRIGGER wiring_no_delete BEFORE DELETE ON wiring
BEGIN SELECT RAISE(ABORT, 'wiring: withdraw it, do not delete it'); END;

CREATE TRIGGER occupancy_no_edit BEFORE UPDATE OF occupancy_id, account_no, unit_id, from_date, to_date, known_on, source_id ON occupancy
BEGIN SELECT RAISE(ABORT, 'occupancy: do not type over it. Withdraw it and add the right one'); END;
CREATE TRIGGER occupancy_withdraw_once BEFORE UPDATE OF withdrawn_on ON occupancy WHEN OLD.withdrawn_on IS NOT NULL
BEGIN SELECT RAISE(ABORT, 'occupancy: already withdrawn'); END;
CREATE TRIGGER occupancy_no_delete BEFORE DELETE ON occupancy
BEGIN SELECT RAISE(ABORT, 'occupancy: withdraw it, do not delete it'); END;

CREATE TRIGGER price_no_edit BEFORE UPDATE ON price
BEGIN SELECT RAISE(ABORT, 'price: add a new sheet, do not change an old one'); END;
CREATE TRIGGER price_no_delete BEFORE DELETE ON price
BEGIN SELECT RAISE(ABORT, 'price: add a new sheet, do not delete an old one'); END;

-- A bill that has gone out is never changed. Only the link to its PDF may be filled in.
CREATE TRIGGER bill_no_edit BEFORE UPDATE OF bill_no, cycle, issued_on, account_no, unit_id, rate_class, from_date, to_date, kwh, kw, energy, demand, customer, total, source_id ON bill
BEGIN SELECT RAISE(ABORT, 'bill: it has gone out. Make a correction instead'); END;
CREATE TRIGGER bill_no_delete BEFORE DELETE ON bill
BEGIN SELECT RAISE(ABORT, 'bill: it has gone out. Make a correction instead'); END;

-- Who pays does not change under old bills. A new payer gets a new account.
CREATE TRIGGER account_same_holder BEFORE UPDATE OF account_no, building_id, holder_code, rate_class ON account
BEGIN SELECT RAISE(ABORT, 'account: open a new account for a new payer or a new class'); END;

-- Corrections: to the same payer, and over $100 back from one payer needs a sign-off first.
CREATE TRIGGER correction_send_new BEFORE INSERT ON correction WHEN NEW.sent_on IS NOT NULL
BEGIN SELECT RAISE(ABORT, 'correction: save it first, then mark it sent, so the rules can be checked'); END;

CREATE TRIGGER correction_same_payer BEFORE UPDATE OF on_bill_no ON correction WHEN NEW.on_bill_no IS NOT NULL
BEGIN
    SELECT RAISE(ABORT, 'correction: that bill goes to somebody else')
     WHERE (SELECT a.holder_code FROM bill b JOIN account a ON a.account_no = b.account_no WHERE b.bill_no = NEW.on_bill_no)
        <> (SELECT a.holder_code FROM bill b JOIN account a ON a.account_no = b.account_no WHERE b.bill_no = NEW.corrects_bill_no);
END;

CREATE TRIGGER correction_over_100 BEFORE UPDATE OF sent_on, on_bill_no ON correction
    WHEN NEW.sent_on IS NOT NULL AND NEW.amount > 0 AND NEW.approved_on IS NULL
BEGIN
    SELECT RAISE(ABORT, 'correction: more than $100 back from this payer. The managing agent signs first')
     WHERE (SELECT SUM(c.amount)
              FROM correction c
              JOIN bill b ON b.bill_no = c.corrects_bill_no
              JOIN account a ON a.account_no = b.account_no
             WHERE c.amount > 0 AND c.approved_on IS NULL
               AND a.holder_code = (SELECT a2.holder_code FROM bill b2 JOIN account a2 ON a2.account_no = b2.account_no
                                     WHERE b2.bill_no = NEW.corrects_bill_no)) > 100;
END;

CREATE TRIGGER correction_no_edit BEFORE UPDATE ON correction WHEN OLD.sent_on IS NOT NULL
BEGIN SELECT RAISE(ABORT, 'correction: it has been sent. Make another one'); END;
CREATE TRIGGER correction_fixed_words BEFORE UPDATE OF amount, words, corrects_bill_no ON correction WHEN OLD.approved_on IS NOT NULL
BEGIN SELECT RAISE(ABORT, 'correction: it was approved as written. Make another one'); END;
CREATE TRIGGER correction_no_delete BEFORE DELETE ON correction WHEN OLD.sent_on IS NOT NULL
BEGIN SELECT RAISE(ABORT, 'correction: it has been sent'); END;

-- 15-minute data: no edits, and no deleting inside six years (two months' grace for the bill to go out).
CREATE TRIGGER interval_no_edit BEFORE UPDATE ON interval_15min
BEGIN SELECT RAISE(ABORT, 'interval: portal data is kept as received'); END;
CREATE TRIGGER interval_keep BEFORE DELETE ON interval_15min WHEN OLD.end_utc > datetime('now', '-74 months')
BEGIN SELECT RAISE(ABORT, 'interval: must be kept six years after the bill'); END;

-- ============================================================= PART 4: VIEWS

-- ---- Usage from the registers, day by day ----

-- Readings we believed on each as_of day. An estimate drops out once a later actual read is in.
CREATE VIEW v_reading_used AS
SELECT k.as_of, r.reading_id, r.meter_id, r.read_date, r.value, r.kind, c.day_no
  FROM as_of k
  JOIN reading r  ON r.known_on <= k.as_of AND (r.withdrawn_on IS NULL OR r.withdrawn_on > k.as_of)
  JOIN calendar c ON c.day = r.read_date
 WHERE r.kind = 'actual'
    OR NOT EXISTS (SELECT 1 FROM reading x
                    WHERE x.meter_id = r.meter_id AND x.kind = 'actual' AND x.read_date > r.read_date
                      AND x.known_on <= k.as_of AND (x.withdrawn_on IS NULL OR x.withdrawn_on > k.as_of));

-- From each reading to the next on the same meter. A lower number means the dials went past 99999.
CREATE VIEW v_span AS
SELECT s.as_of, s.meter_id, s.from_date, s.to_date, s.from_value, s.to_value, s.days,
       s.to_value - s.from_value + CASE WHEN s.to_value < s.from_value THEN m.rolls_over_at ELSE 0 END AS counted,
       CASE WHEN s.to_value < s.from_value THEN 1 ELSE 0 END AS rolled_over,
       s.to_kind
  FROM (SELECT as_of, meter_id, read_date AS from_date, value AS from_value,
               LEAD(read_date) OVER (PARTITION BY as_of, meter_id ORDER BY read_date) AS to_date,
               LEAD(value)     OVER (PARTITION BY as_of, meter_id ORDER BY read_date) AS to_value,
               LEAD(kind)      OVER (PARTITION BY as_of, meter_id ORDER BY read_date) AS to_kind,
               LEAD(day_no)    OVER (PARTITION BY as_of, meter_id ORDER BY read_date) - day_no AS days
          FROM v_reading_used) s
  JOIN meter m ON m.meter_id = s.meter_id
 WHERE s.to_date IS NOT NULL;

-- kWh through each socket each day: even from day to day, times the multiplier in force.
CREATE VIEW v_socket_day AS
SELECT s.as_of, c.day, c.cycle, i.socket_id, i.meter_id, w.unit_id, w.behind_socket_id,
       s.counted * 1.0 * i.multiplier / s.days AS kwh
  FROM v_span s
  JOIN calendar c ON c.day >= s.from_date AND c.day < s.to_date
  JOIN install i  ON i.meter_id = s.meter_id
                 AND i.from_date <= c.day AND (i.to_date IS NULL OR i.to_date > c.day)
                 AND i.known_on <= s.as_of AND (i.withdrawn_on IS NULL OR i.withdrawn_on > s.as_of)
  JOIN wiring w   ON w.socket_id = i.socket_id
                 AND w.from_date <= c.day AND (w.to_date IS NULL OR w.to_date > c.day)
                 AND w.known_on <= s.as_of AND (w.withdrawn_on IS NULL OR w.withdrawn_on > s.as_of);

-- The same, with anything metered behind each socket taken off (Terms 6).
-- For the Con Edison meter what is left over is the missing kWh.
CREATE VIEW v_socket_day_net AS
SELECT q.as_of, q.day, q.cycle, q.socket_id, MAX(q.unit_id) AS unit_id, SUM(q.kwh) AS kwh
  FROM (SELECT as_of, day, cycle, socket_id, unit_id, kwh FROM v_socket_day
        UNION ALL
        SELECT as_of, day, cycle, behind_socket_id, NULL, -kwh FROM v_socket_day WHERE behind_socket_id IS NOT NULL) q
 GROUP BY q.as_of, q.day, q.cycle, q.socket_id;

-- Who pays for each unit's kWh each day. vacant_unit_id is 0 except on the owner's account,
-- which gets one bill per empty apartment.
CREATE VIEW v_account_day AS
SELECT n.as_of, n.day, n.cycle, n.unit_id,
       COALESCE(o.account_no, own.account_no) AS account_no,
       CASE WHEN o.account_no IS NULL THEN n.unit_id ELSE 0 END AS vacant_unit_id,
       n.kwh
  FROM (SELECT as_of, day, cycle, unit_id, SUM(kwh) AS kwh FROM v_socket_day_net GROUP BY as_of, day, cycle, unit_id) n
  JOIN unit u ON u.unit_id = n.unit_id AND u.kind IN ('apartment','shop')
  LEFT JOIN occupancy o ON o.unit_id = n.unit_id
                 AND o.from_date <= n.day AND (o.to_date IS NULL OR o.to_date > n.day)
                 AND o.known_on <= n.as_of AND (o.withdrawn_on IS NULL OR o.withdrawn_on > n.as_of)
  LEFT JOIN account own ON own.building_id = u.building_id AND own.pays_for_empty = 1 AND u.kind = 'apartment'
 WHERE o.account_no IS NOT NULL OR own.account_no IS NOT NULL;

-- ---- Prices ----

-- The price in force each day: the latest effective date wins, then the latest sheet.
CREATE VIEW v_price_day AS
SELECT k.as_of, c.day, c.cycle, p.rate_class, p.charge, p.effective_from, p.amount, p.source_id
  FROM as_of k
  CROSS JOIN calendar c
  JOIN price p ON p.known_on <= k.as_of AND p.effective_from <= c.day
 WHERE NOT EXISTS (SELECT 1 FROM price x
                    WHERE x.rate_class = p.rate_class AND x.charge = p.charge
                      AND x.known_on <= k.as_of AND x.effective_from <= c.day
                      AND (x.effective_from > p.effective_from
                           OR (x.effective_from = p.effective_from AND x.known_on > p.known_on)));

-- The same as ranges inside each cycle: how many days each price was in force.
CREATE VIEW v_price_cycle AS
SELECT as_of, cycle, rate_class, charge, effective_from, MIN(amount) AS amount, MIN(source_id) AS source_id,
       MIN(day) AS first_day, MAX(day) AS last_day, COUNT(*) AS days
  FROM v_price_day
 GROUP BY as_of, cycle, rate_class, charge, effective_from;

-- ---- Demand from the 15-minute data ----

-- Wall clock and clock half hour for each interval. SQL Server: DATEADD(minute, ...).
-- New York is a whole number of hours from UTC, so a UTC half hour is a clock half hour.
-- The first interval of each half hour carries its starting time on the wall clock.
CREATE VIEW v_interval AS
SELECT meter_id, seq, kwh, end_utc, utc_offset_min,
       strftime('%Y-%m-%d %H:%M', end_utc, utc_offset_min || ' minutes')                AS end_local,
       date(end_utc, (utc_offset_min - 15) || ' minutes')                               AS day,
       strftime('%Y-%m-%d %H:%M', (CAST(strftime('%s', end_utc) AS INTEGER) + 900) / 1800 * 1800, 'unixepoch') AS half_hour_end_utc,
       CASE WHEN strftime('%M', end_utc) IN ('15','45')
            THEN strftime('%Y-%m-%d %H:%M', end_utc, (utc_offset_min - 15) || ' minutes') END AS half_hour_start_local,
       CASE WHEN strftime('%M', end_utc) IN ('15','45') THEN utc_offset_min END         AS half_hour_offset_min
  FROM interval_15min;

-- Average kW in each half hour for each Class C account: all its meters together,
-- less anything metered behind them. Each interval uses the multiplier and wiring at that
-- minute, not at the start of the day, so a CT change at 10:50 does not double the morning.
CREATE VIEW v_half_hour AS
SELECT q.as_of, q.cycle, q.half_hour_end_utc, MAX(q.half_hour_offset_min) AS utc_offset_min,
       MAX(q.half_hour_start_local) AS half_hour_start_local,
       q.account_no, SUM(q.kwh) * 2 AS kw, SUM(q.own_rows) AS intervals
  FROM (SELECT k.as_of, c.cycle, v.half_hour_end_utc, v.half_hour_start_local, v.half_hour_offset_min, o.account_no,
               v.kwh * i.multiplier * s.sign AS kwh,
               CASE WHEN s.sign = 1 THEN 1 ELSE 0 END AS own_rows
          FROM as_of k
          CROSS JOIN v_interval v
          JOIN calendar c ON c.day = v.day
          JOIN install i  ON i.meter_id = v.meter_id AND v.end_local > i.from_at AND (i.to_at IS NULL OR v.end_local <= i.to_at)
                         AND i.known_on <= k.as_of AND (i.withdrawn_on IS NULL OR i.withdrawn_on > k.as_of)
          JOIN wiring w   ON w.socket_id = i.socket_id AND v.end_local > w.from_at AND (w.to_at IS NULL OR v.end_local <= w.to_at)
                         AND w.known_on <= k.as_of AND (w.withdrawn_on IS NULL OR w.withdrawn_on > k.as_of)
          CROSS JOIN (SELECT 1 AS sign UNION ALL SELECT -1) s
          JOIN wiring pw  ON pw.socket_id = CASE WHEN s.sign = 1 THEN w.socket_id ELSE w.behind_socket_id END
                         AND v.end_local > pw.from_at AND (pw.to_at IS NULL OR v.end_local <= pw.to_at)
                         AND pw.known_on <= k.as_of AND (pw.withdrawn_on IS NULL OR pw.withdrawn_on > k.as_of)
          JOIN occupancy o ON o.unit_id = pw.unit_id AND o.from_date <= v.day AND (o.to_date IS NULL OR o.to_date > v.day)
                         AND o.known_on <= k.as_of AND (o.withdrawn_on IS NULL OR o.withdrawn_on > k.as_of)
          JOIN account a  ON a.account_no = o.account_no AND a.rate_class = 'C') q
 GROUP BY q.as_of, q.cycle, q.half_hour_end_utc, q.account_no;

CREATE VIEW v_demand AS
SELECT as_of, cycle, account_no, ROUND(MAX(kw) + 0.0000001, 1) AS kw
  FROM v_half_hour
 GROUP BY as_of, cycle, account_no;

-- ---- The bill ----

-- kWh and days for each price of each charge, for each account and cycle.
CREATE VIEW v_energy_line AS
SELECT d.as_of, d.cycle, d.account_no, d.vacant_unit_id, p.effective_from, p.amount AS price,
       MIN(d.day) AS first_day, MAX(d.day) AS last_day, SUM(d.kwh) AS kwh,
       ROUND(SUM(d.kwh) * p.amount + 0.0000001, 2) AS charge
  FROM v_account_day d
  JOIN account a ON a.account_no = d.account_no
  JOIN v_price_cycle p ON p.as_of = d.as_of AND p.cycle = d.cycle AND p.rate_class = a.rate_class AND p.charge = 'energy'
                      AND d.day BETWEEN p.first_day AND p.last_day
 GROUP BY d.as_of, d.cycle, d.account_no, d.vacant_unit_id, p.effective_from, p.amount;

-- One customer charge per account, by days served over days in the cycle. None for empty apartments.
CREATE VIEW v_customer_line AS
SELECT d.as_of, d.cycle, d.account_no, p.effective_from, p.amount AS price, COUNT(*) AS days,
       ROUND(p.amount * COUNT(*) / (y.days * 1.0) + 0.0000001, 2) AS charge
  FROM (SELECT DISTINCT as_of, cycle, day, account_no FROM v_account_day WHERE vacant_unit_id = 0) d
  JOIN account a ON a.account_no = d.account_no
  JOIN cycle y   ON y.cycle = d.cycle
  JOIN v_price_cycle p ON p.as_of = d.as_of AND p.cycle = d.cycle AND p.rate_class = a.rate_class AND p.charge = 'customer'
                      AND d.day BETWEEN p.first_day AND p.last_day
 GROUP BY d.as_of, d.cycle, d.account_no, p.effective_from, p.amount, y.days;

-- kW from the 15-minute data where we have it, otherwise the kW on the bill we sent.
CREATE VIEW v_kw_used AS
SELECT k.as_of, y.cycle, a.account_no, COALESCE(v.kw, b.kw) AS kw,
       CASE WHEN v.kw IS NOT NULL THEN '15-minute data' ELSE 'as billed' END AS kw_from
  FROM as_of k
  CROSS JOIN cycle y
  JOIN account a ON a.rate_class = 'C'
  LEFT JOIN v_demand v ON v.as_of = k.as_of AND v.cycle = y.cycle AND v.account_no = a.account_no
  LEFT JOIN (SELECT account_no, cycle, MAX(kw) AS kw FROM bill GROUP BY account_no, cycle) b
         ON b.cycle = y.cycle AND b.account_no = a.account_no
 WHERE v.kw IS NOT NULL OR b.kw IS NOT NULL;

CREATE VIEW v_demand_line AS
SELECT u.as_of, u.cycle, u.account_no, p.effective_from, p.amount AS price, u.kw, u.kw_from, p.days,
       ROUND(p.amount * u.kw * p.days / (y.days * 1.0) + 0.0000001, 2) AS charge
  FROM v_kw_used u
  JOIN cycle y ON y.cycle = u.cycle
  JOIN v_price_cycle p ON p.as_of = u.as_of AND p.cycle = u.cycle AND p.rate_class = 'C' AND p.charge = 'demand';

-- What each account should be charged for each cycle, as the facts stood on each as_of day.
CREATE VIEW v_charge AS
SELECT e.as_of, e.cycle, e.account_no, e.vacant_unit_id, a.rate_class, a.holder_code,
       e.first_day, e.last_day, e.kwh, d.kw, d.kw_from,
       e.energy, COALESCE(d.demand, 0) AS demand, COALESCE(c.customer, 0) AS customer,
       ROUND(e.energy + COALESCE(d.demand, 0) + COALESCE(c.customer, 0), 2) AS total
  FROM (SELECT as_of, cycle, account_no, vacant_unit_id, MIN(first_day) AS first_day, MAX(last_day) AS last_day,
               SUM(kwh) AS kwh, ROUND(SUM(charge), 2) AS energy
          FROM v_energy_line GROUP BY as_of, cycle, account_no, vacant_unit_id) e
  JOIN account a ON a.account_no = e.account_no
  LEFT JOIN (SELECT as_of, cycle, account_no, ROUND(SUM(charge), 2) AS customer
               FROM v_customer_line GROUP BY as_of, cycle, account_no) c
         ON c.as_of = e.as_of AND c.cycle = e.cycle AND c.account_no = e.account_no AND e.vacant_unit_id = 0
  LEFT JOIN (SELECT as_of, cycle, account_no, kw, kw_from, ROUND(SUM(charge), 2) AS demand
               FROM v_demand_line GROUP BY as_of, cycle, account_no, kw, kw_from) d
         ON d.as_of = e.as_of AND d.cycle = e.cycle AND d.account_no = e.account_no;

-- ---- Corrections ----

-- Every bill we sent beside what the facts of each as_of day say, less corrections already sent.
CREATE VIEW v_correction AS
SELECT v.as_of, b.bill_no, b.cycle, b.account_no, v.holder_code, u.label AS unit, b.issued_on,
       b.kwh AS kwh_billed, v.kwh AS kwh_now, b.kw AS kw_billed, v.kw AS kw_now,
       b.energy AS energy_billed, v.energy AS energy_now, b.demand AS demand_billed, v.demand AS demand_now,
       b.customer AS customer_billed, v.customer AS customer_now,
       b.total AS total_billed, v.total AS total_now,
       ROUND(v.total - b.total, 2) AS difference,
       COALESCE(s.sent, 0) AS already_corrected,
       ROUND(v.total - b.total - COALESCE(s.sent, 0), 2) AS still_due
  FROM bill b
  JOIN unit u ON u.unit_id = b.unit_id
  JOIN v_charge v ON v.account_no = b.account_no AND v.cycle = b.cycle
                 AND (v.vacant_unit_id = 0 OR v.vacant_unit_id = b.unit_id)
  LEFT JOIN (SELECT corrects_bill_no, SUM(amount) AS sent FROM correction WHERE sent_on IS NOT NULL GROUP BY corrects_bill_no) s
         ON s.corrects_bill_no = b.bill_no;

-- The next run: the first cycle with no bills in it yet.
CREATE VIEW v_next_cycle AS
SELECT MIN(y.cycle) AS cycle FROM cycle y
 WHERE y.cycle > (SELECT MAX(cycle) FROM bill);

-- One row per account: how much, and where it goes. An account has a next bill if its
-- service ran past the end of the last cycle we billed. The owner's account always does.
CREATE VIEW v_correction_route AS
SELECT t.as_of, t.account_no, t.holder_code, t.billed, t.now, t.still_due, h.back_from_holder,
       CASE WHEN n.account_no IS NULL THEN 0 ELSE 1 END AS has_next_bill,
       CASE WHEN t.still_due = 0 THEN 'nothing due'
            WHEN t.still_due < 0 AND n.account_no IS NOT NULL THEN 'credit on next bill'
            WHEN t.still_due < 0 THEN 'check'
            WHEN h.back_from_holder > 100 THEN 'wait: needs signature'
            WHEN n.account_no IS NOT NULL THEN 'charge on next bill'
            ELSE 'wait: no next bill' END AS route
  FROM (SELECT as_of, account_no, holder_code, ROUND(SUM(total_billed), 2) AS billed, ROUND(SUM(total_now), 2) AS now,
               ROUND(SUM(still_due), 2) AS still_due
          FROM v_correction GROUP BY as_of, account_no, holder_code) t
  JOIN (SELECT as_of, holder_code, SUM(CASE WHEN due > 0 THEN due ELSE 0 END) AS back_from_holder
          FROM (SELECT as_of, holder_code, account_no, ROUND(SUM(still_due), 2) AS due
                  FROM v_correction GROUP BY as_of, holder_code, account_no) z
         GROUP BY as_of, holder_code) h ON h.as_of = t.as_of AND h.holder_code = t.holder_code
  LEFT JOIN (SELECT DISTINCT k.as_of, a.account_no
               FROM as_of k
               CROSS JOIN account a
               LEFT JOIN occupancy o ON o.account_no = a.account_no
                                    AND o.known_on <= k.as_of AND (o.withdrawn_on IS NULL OR o.withdrawn_on > k.as_of)
              WHERE a.pays_for_empty = 1
                 OR (o.occupancy_id IS NOT NULL
                     AND (o.to_date IS NULL OR o.to_date > (SELECT MAX(y.to_date) FROM cycle y JOIN bill b ON b.cycle = y.cycle)))) n
         ON n.as_of = t.as_of AND n.account_no = t.account_no;

-- Facts that touch a bill and that we learned only after it went out.
CREATE VIEW v_late_fact AS
SELECT b.bill_no, 'price' AS fact, p.known_on AS learned_on, s.written_on, s.ref,
       p.charge || ' price ' || p.amount || ' from ' || p.effective_from AS what
  FROM bill b
  JOIN price p  ON p.rate_class = b.rate_class AND p.known_on > b.issued_on AND p.effective_from < b.to_date
  JOIN source s ON s.source_id = p.source_id
 WHERE NOT EXISTS (SELECT 1 FROM price x WHERE x.rate_class = p.rate_class AND x.charge = p.charge
                      AND x.effective_from > p.effective_from AND x.effective_from <= b.from_date)
UNION ALL
SELECT b.bill_no, 'wiring', w.known_on, s.written_on, s.ref,
       'socket ' || k.label || ' feeds ' || u.label || ', not ' || ou.label || ', from ' || w.from_date
  FROM bill b
  JOIN wiring w ON w.known_on > b.issued_on AND w.from_date < b.to_date AND (w.to_date IS NULL OR w.to_date > b.from_date)

… (the rest is in the original file)
```
