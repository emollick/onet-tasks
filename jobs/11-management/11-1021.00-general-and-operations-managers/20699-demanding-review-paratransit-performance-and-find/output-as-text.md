# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## JVTA\_Access\_FY27\_Savings\_Workbook.xlsx

[Open the file](output/JVTA_Access_FY27_Savings_Workbook.xlsx) · Excel workbook, 6.7 MB

**Sheet: Read me**

| JVTA Access paratransit: workbook behind the May 2026 Finance Committee report |   |
|---|---|
| Cahaba Access Transportation, Inc., Agreement PT-2023-07 |   |
| Use | Every calculated number in the report is listed on the Report map tab with the cell it comes from. From there you can trace formulas back to the Trips and Runs tabs, which are the two export files row for row. |
| CONFIDENTIAL | The Trips, Refusals and Riders tabs hold rider-level records, including trip purpose. Rider numbers are replaced by a key, but this file should NOT go in the public packet. The Word report contains no rider-level data. |
| Colors | Yellow: an input you can change. Blue band: a total or a section. Orange rows on Fleet: vehicles proposed for retirement. |
| What recalculates | Scorecard, Exhibit B, cost per trip, baseline, ADA scope, taxi and savings are live formulas. The on-time estimates and the schedules come from a fitted model and a search run outside Excel; they are entered as values on the On-time model and Run plan tabs. |
| Reading order | Report map &gt; Scorecard &gt; Exhibit B &gt; Cost per trip &gt; Baseline &gt; Weekday profile &gt; Run plan &gt; On-time model &gt; Savings &gt; Chair's five. The rest are inputs and data. |
| Sources | trip\_export and run\_log (Jan 2 - Mar 31, 2026); locations.csv; FY26\_H1\_Operating\_Statement.xlsx; Fleet\_Register\_2026-03-31.xlsx; Q2\_FY26\_Performance\_Report.pdf; Agreement exhibits A-C; Service Change 26-01; labor agreement excerpts; Export Field Notes. |
| Checks made | Completed, no-show, missed, refused and cancelled counts match the Q2 report by month. Run-log hours, pay hours, overtime and miles match the statement's statistics for January-March. The taxi rate card reproduces all three taxi invoices to the cent. |
| Not available | Trip files for October - December. Fixed-route base fare. Any record of riders agreeing to a moved pickup. Call volumes. The hours each rider called. |
| Federal rules | 49 CFR Part 37 and FTA Circular 4710.1 are applied from working knowledge; the texts were not in the file set. JVTA counsel should confirm the readings marked so on Scorecard, ADA scope and Chair's five. |
| Day types | Wkd, Sat, Sun. January 19 ran the Saturday schedule and is counted as Sat. No service January 1. |

**Sheet: Report map**

| Report map: every calculated number in the report and where it comes from |   |   |   |   |
|---|---|---|---|---|
| Report section | What the report says | Value | Cell | Goes back to |
| Page 1, sec. 1 | On-time performance, reported | 0.9519 | Scorecard!G18 | Q2 report; Trips |
| Page 1, sec. 1 | On-time performance, contract definition | 0.8392 | Scorecard!E18 | Trips: agreed and arrive columns |
| Page 1, sec. 1 | No-shows that were our misses | 538 | Scorecard!E9+Scorecard!E10 | Trips |
| Sec. 1 | vehicle came after the window | 492 | Scorecard!E9 | Trips |
| Sec. 1 | driver left early | 46 | Scorecard!E10 | Trips |
| Page 1, sec. 1 | Trips lost to offers more than an hour off | 387 | Scorecard!E33 | Refusals |
| Sec. 1 | Trips taken more than an hour off | 399 | Scorecard!E34 | Trips |
| Sec. 1 | Denials, total | 786 | Scorecard!E20 | Trips, Refusals |
| Sec. 4 | Lost trips that the ADA requires | 337 | Scorecard!E35 | Trips |
| Sec. 1 | Missed trips, reported / corrected | 0.0279 | Scorecard!E19 | Trips |
| Sec. 1 | Rider no-shows, corrected | 0.0302 | Scorecard!E23 | Trips |
| Sec. 1 | Trips per revenue hour | 1.6807 | Scorecard!E21 | Trips, Runs |
| Sec. 1 | Cost per trip, quarter | 59.6432 | Scorecard!E22 | Statement |
| Sec. 1 | Valid complaints per 1,000 trips | 4.306 | Scorecard!E25 | Q2 report |
| Sec. 1 | Preventable accidents per 100,000 miles | 1.0489 | Scorecard!E26 | Q2 report, Runs |
| Sec. 1 | Miles between road calls | 15890.2 | Scorecard!E27 | Q2 report, Runs |
| Sec. 1 | Share of completed trips with the manifest time moved | 0.1254 | Scorecard!E15/Scorecard!E5 | Trips |
| Page 1, sec. 1 | Owed to JVTA for the quarter | 27000 | 'Exhibit B'!E11 | Exhibit B.4 |
| Sec. 1 | Further exposure October-December | 27000 | 'Exhibit B'!E14 | Same swing |
| Page 1, sec. 2 | Cost per trip this year | 60.488 | 'Cost per trip'!B15 | Statement |
| Page 1, sec. 2 | Cost per trip last year | 52.1409 | 'Cost per trip'!C15 | Statement |
| Sec. 2 | Increase per trip | 8.3471 | 'Cost per trip'!D15 |   |
| Sec. 2 | one-time costs | 2.0164 | 'Cost per trip'!C21 | Statement notes 1-3 |
| Sec. 2 | fewer trips | 1.9301 | 'Cost per trip'!C22 |   |
| Sec. 2 | operator hours, overtime and wage rates | 1.6661 | 'Cost per trip'!C23+'Cost per trip'!C24+'Cost per trip'!C25 |   |
| Sec. 2 | vehicle insurance premium | 0.5286 | 'Cost per trip'!C26 |   |
| Sec. 2 | taxi | 0.4034 | 'Cost per trip'!C27 |   |
| Sec. 2 | everything else | 1.8025 | 'Cost per trip'!C28 |   |
| Sec. 2 | Trips per revenue hour last year | 1.8462 | 'Cost per trip'!C17 |   |
| Sec. 2 | Cost per trip without one-time costs | 58.4717 | 'Cost per trip'!B32 |   |
| Sec. 2, 5 | Avoidable cost per van trip | 28.1933 | 'Cost per trip'!B39 | Savings, Inputs |
| Sec. 2 | FY26 outlook over budget | 0.0565 | Baseline!B24 | Statement |
| Sec. 2 | FY26 outlook over budget, dollars | 261434 | Baseline!G22 | Statement |
| Page 1, sec. 2 | Change in trips | -0.0357 | 'Cost per trip'!E6 | Statement |
| Page 1, sec. 2 | Change in revenue hours | 0.0378 | 'Cost per trip'!E8 | Statement |
| Sec. 2 | Change in vehicle insurance premium | 0.1936 | 'Cost per trip'!E14 | Statement |
| Sec. 2 | Taxi trips, this year | 922 | 922 | Statement |
| Sec. 2 | Taxi trips, last year | 379 | 379 | Statement |
| Sec. 2 | FY26 outlook | 4887934 | Baseline!E22 | Statement |
| Page 1, sec. 3 | FY27 pace | 4,949,236.52 | Baseline!I22 | Statement, Inputs |
| Sec. 3 | Riders due and vehicles by half hour (chart) | Weekday profile, columns B, C, G | Weekday profile | Trips, Runs, Run plan |
| Sec. 3 | Riders due around 8:15 a.m. | 23.9194 | 'Weekday profile'!B11 | Trips |
| Sec. 3 | Vehicles around 8:15 a.m. today | 9.9677 | 'Weekday profile'!C11 | Runs |
| Sec. 3 | Vehicles around 12:15 p.m. today | 19.5968 | 'Weekday profile'!C19 | Runs |
| Sec. 3 | Riders due around 12:15 p.m. | 14.6129 | 'Weekday profile'!B19 | Trips |
| Page 1, sec. 3 | Item 1, re-cut runs: full year | 81481 | Savings!B20 | Run plan |
| Page 1, sec. 3 | FY27 | 46639 | Savings!D20 |   |
| Page 1, sec. 3 | Item 2, taxi: full year | 47364.4 | Savings!B27 | Taxi |
| Page 1, sec. 3 | FY27 | 46991.4 | Savings!D27 |   |
| Page 1, sec. 3 | Item 3, Sunday | 11286.7 | Savings!B29 | Run plan |
| Page 1, sec. 3 | Item 4, vehicles | 90700.5 | Savings!B34 | Fleet |
| Page 1, sec. 3 | Management plan, full year | 230833 | Savings!B36 |   |
| Page 1, sec. 3 | Management plan, FY27 | 195618 | Savings!D36 |   |
| Page 1, sec. 4 | Decision A, full year | 166293 | Savings!B44 | ADA scope |
| Page 1, sec. 4 | Decision A, FY27 by October 4 | 164984 | Savings!D44 |   |
| Sec. 4 | Decision A, FY27 if April 2027 | 82492 | Savings!D45 |   |
| Page 1, sec. 4 | Plan with Decision A, full year | 397126 | Savings!B47 |   |
| Page 1, sec. 4 | Plan with Decision A, FY27 | 360602 | Savings!D47 |   |

… (61 more rows in the original file)

**Sheet: Inputs**

| Inputs and assumptions |   |   |   |
|---|---|---|---|
| Yellow cells are inputs. Change one and everything downstream moves, except the on-time model results (see that tab). |   |   |   |
| Item | Value | Name in formulas | Source or reason |
| SERVICE YEAR |   |   |   |
| Weekdays in FY27 (Oct 1, 2026 - Sep 30, 2027) | 254 | WD | Service calendar in Service Change 26-01: 261 weekdays less Thanksgiving, Christmas, New Year's Day and 4 weekday holidays on Saturday schedule |
| Saturday-schedule days | 56 | SA | 52 Saturdays plus MLK, Memorial Day, Labor Day, day after Thanksgiving (Juneteenth 2027 falls on a Saturday) |
| Sundays | 52 | SU | Service calendar. July 4, 2027 falls on a Sunday |
| Weekdays in the quarter | 62 | qWD | Trip file; January 19 ran the Saturday schedule |
| Saturday-schedule days in the quarter | 14 | qSA | Trip file |
| Sundays in the quarter | 13 | qSU | Trip file |
| OPERATOR PAY |   |   |   |
| Average operator wage, FY26 | 20.1 | w26 | Operating statement, Staffing and Pay B17 |
| Starting wage, FY26 | 18.25 | wstart | Staffing and Pay B16 |
| Step 2 wage (12 months), FY26 | 19.1 | wstep2 | Staffing and Pay C16 |
| Contract wage increase October 1, 2026 | 0.03 | raise | Labor agreement 16.1 |
| Overtime multiple | 1.5 | otx | Staffing and Pay B18 |
| Payroll tax and workers compensation, operators | 0.1275 | ptax | Staffing and Pay B19 |
| Retirement match | 0.03 | ret | Staffing and Pay B22 |
| Health insurance per full-time employee, FY26 | 8904 | health | Staffing and Pay B21 |
| Growth on all other costs, FY26 to FY27 | 0.03 | infl | ASSUMPTION. Staff pay rose about 3% last year. Affects the baseline and health cost only |
| Paid hours not worked per full-time operator | 196 | pto | Staffing and Pay B23 |
| Recruiting and training per new operator | 6150 | train | Staffing and Pay B24 |
| Paid hours per full-time operator per year | 2080 | fthrs | Labor agreement 9.1 |
| Overtime share of pay hours, FY25 first half | 0.0683 | ot25 | Operating Statistics H16/H15. Used as the overtime that remains once runs match the roster |
| VEHICLES AND MILES |   |   |   |
| Fuel per mile | 0.326 | fuelmi | FY26 first-half fuel / miles |
| Parts per mile, one-time engine removed | 0.1986 | partsmi | FY26 first-half parts less \$11,650 engine / miles |
| Vehicle miles per direct trip mile | 1.1774 | mifac | Revenue miles / direct miles of completed van trips, Jan-Mar |
| Insurance premium per scheduled vehicle | 7440 | prem | Fleet register column J |
| TAXI AND FARE |   |   |   |
| Flag drop plus billing fee | 8 | txfix | Taxi agreement: \$6.00 + \$2.00 |
| Per loaded mile | 3.1 | txmi | Taxi agreement |
| Fare | 3 | fare | Exhibit A.6 |
| PLAN CHOICES |   |   |   |
| Added taxi trips per weekday | 25 | txWD | Shortest ambulatory trips of 5 miles or less in the two peaks; with about 7 a day now this stays under the 40-a-day ceiling |
| Added taxi trips per Saturday-schedule day | 15 | txSA | Same rule; about 4 a day now |
| Part-time operators | 4 | npt | Labor agreement 12.1: at most 15% of authorized full-time positions. Needs 27 or more authorized |
| Part-time pieces short at the start, share | 0.5 | ptshort | ASSUMPTION: half the part-time pieces are still covered by overtime October-December 2026 |
| Weekdays October-December 2026 after October 4 | 61 | ptdays | Calendar |
| Weekdays before the October 4 bid | 2 | lostdays | October 1 and 2, 2026 |
| Share of the year left after the April 4, 2027 bid | 0.4961 | half | Weekdays April 5 - September 30, 2027: 128 less Memorial Day and Labor Day |
| RATES DERIVED FOR FY27 |   |   |   |
| Cost of one overtime pay hour | 35.9456 | cOT | Average wage, at time and one-half, plus payroll tax, workers compensation and match |
| Cost of one straight-time run hour (position removed as operators leave) | 31.3247 | cST | Full year pay and health insurance over the hours available for runs |
| Cost of one part-time pay hour | 22.7715 | cPT | Step 2 wage; no health insurance (labor agreement 12.1) |
| Fuel and parts per vehicle mile | 0.5246 | cMI |   |

**Sheet: Scorecard**

| Scorecard, January - March 2026: as reported April 14 and as the agreement defines it |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Counts come from the Trips tab by formula. Exhibit B.1-B.3 definitions; FTA terms where Exhibit B is silent. |   |   |   |   |   |   |   |
| Line | Jan | Feb | Mar | Quarter | Goal | Reported for quarter | Basis |
| Completed trips | 6934 | 6619 | 7116 | 20669 |   | 20669 | Trips status COMP, taxi included |
| Recorded no-shows | 382 | 380 | 439 | 1201 |   | 1201 | Trips status NS |
| Recorded missed trips | 18 | 30 | 27 | 75 |   | 75 | Trips status MT |
| Scheduled trips (B.2) | 7334 | 7029 | 7582 | 21945 |   |   | Completed + no-shows + missed; rider cancellations excluded |
| No-shows where the vehicle came after the 30-minute window | 175 | 146 | 171 | 492 |   |   | These are missed trips, not rider no-shows, under FTA guidance |
| No-shows where the driver left before five minutes into the window | 12 | 18 | 16 | 46 |   |   | Exhibit A.5 wait rule; also missed trips |
| Rider no-shows, corrected | 195 | 216 | 252 | 663 |   |   | Recorded less the two lines above |
| Missed trips, corrected | 205 | 194 | 214 | 613 |   |   | Recorded missed trips plus the two lines above |
| Trips on time against the time agreed with the rider | 6139 | 5908 | 6370 | 18417 |   |   | Arrived no later than 30 minutes after agreed time; missed trips are not on time |
| Trips on time against the manifest time (reported method) | 6612 | 6292 | 6771 | 19675 |   |   | Completed trips only, against the manifest |
| Completed trips whose manifest time had been moved | 888 | 826 | 877 | 2591 |   |   | Completed trips only |
| Contract measures | Jan | Feb | Mar | Quarter | Goal | Reported for quarter | Result |
| 1. On-time performance | 0.8371 | 0.8405 | 0.8401 | 0.8392 | 92.0% or better | 0.9519 | Goal missed each month. Reported months were 95.4%, 95.1%, 95.2% |
| 2. Missed trips | 0.028 | 0.0276 | 0.0282 | 0.0279 | 0.75% or less | 0.0034 | Goal missed each month; over 1.50% each month |
| 3. Capacity denials (offers more than an hour from the time asked) | 260 | 263 | 263 | 786 | Zero | 0 | Goal missed. See lines below |
| 4. Trips per revenue hour | 1.7093 | 1.6799 | 1.6546 | 1.6807 | 1.80 or better | 1.6807 | Goal missed |
| 5. Operating cost per trip | 58.2519 | 63.2053 | 57.6856 | 59.6432 | \$55.00 or less | 59.6432 | Goal missed. Operating statement E23:G23 |
| 6. Rider no-shows | 0.0266 | 0.0307 | 0.0332 | 0.0302 | 4.0% or less | 0.0547 | Goal MET once our own misses are taken out |
| 7. Average call hold time (min:sec) | 2:21 | 2:26 | 2:33 | 2:27 | 2:00 or less | 2:27 | Goal missed. Quarter is the simple average; call volumes not in the files |
| 8. Valid complaints per 1,000 trips | 3.8939 | 4.3813 | 4.6374 | 4.306 | 2.0 or fewer | 4.306 | Goal missed. 66 of 89 are late or missed pickups |
| 9. Preventable accidents per 100,000 miles | 1.5898 | 0 | 1.496 | 1.0489 | 1.20 or fewer | 1.0489 | Goal met for the quarter; 2 accidents (implied by the reported monthly rates) |
| 10. Miles between road calls | 15724.9 | 15234.8 | 16710.9 | 15890.2 | 12,000 or more | 15890.2 | Goal met; 12 road calls (implied by the reported monthly rates) |
| Denials, detail | Jan | Feb | Mar | Quarter |   |   | Basis |
| Trips closed "refused" | 233 | 250 | 238 | 721 |   | 721 | Reported as refusals, none as denials |
| Offers more than 60 minutes from the time asked, not taken | 76 | 81 | 68 | 225 |   |   | Refusals tab |
| Trips lost to those offers, return legs included | 135 | 138 | 114 | 387 |   | 0 | Both legs count when the rider drops the round trip |
| Trips taken at a time more than 60 minutes from the time asked | 125 | 125 | 149 | 399 |   | 0 | FTA guidance counts these as denials even though the rider accepted (confirm with counsel) |
| Lost trips that were inside the ADA area and hours |   |   |   | 337 |   |   | Trips the ADA requires JVTA to provide |
| Is the on-time result sensitive to method? |   |   |   | Quarter |   |   | Basis |
| Every no-show with an arrival inside the window counted on time |   |   |   | 0.8413 |   |   | Gives us the early departures. Still below 85% |
| Completed trips only |   |   |   | 0.859 |   |   | Not the contract definition. Still below 90% |
| Every moved pickup treated as agreed with the rider |   |   |   | 0.9438 |   |   | Only if a record showed riders agreed to every new time. We have no such record; the practice was to move the time, then call |
| Highest month on the contract method |   |   |   | 0.8405 |   |   | Threshold for the \$5,000 deduction is below 85.0% |

**Sheet: Exhibit B**

| Exhibit B adjustments, January - March 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
|   | Jan | Feb | Mar | Quarter | Basis |
| On-time performance, corrected | 0.8371 | 0.8405 | 0.8401 | 0.8392 |   |
| Missed trips, corrected | 0.028 | 0.0276 | 0.0282 | 0.0279 |   |
| On-time adjustment due | -5000 | -5000 | -5000 | -15000 | B.4: add \$2,500 at 92% or better; none 90.0-91.9%; deduct \$2,500 at 85.0-89.9%; deduct \$5,000 below 85% |
| Missed-trip adjustment due | -1500 | -1500 | -1500 | -4500 | B.4: deduct \$1,500 above 1.50% |
| Adjustment due | -6500 | -6500 | -6500 | -19500 |   |
| Incentive billed | 2500 | 2500 | 2500 | 7500 | Operating statement E25:G25 |
| Owed to JVTA (billed less due) | 9000 | 9000 | 9000 | 27000 | B.5: applied to the next invoice |
| October - December: incentive billed on the same method |   |   |   | 7500 | No trip files for these months yet. Same manifest practice since the new system came in |
| October - December: further amount owed if results match January - March |   |   |   | 27000 | Same three-month swing. To be settled when we restate those months |

**Sheet: Cost per trip**

| Why a trip costs more: first half FY26 against first half FY25 |   |   |   |   |   |
|---|---|---|---|---|---|
| Source: FY26\_H1\_Operating\_Statement.xlsx. Every piece is divided by FY26 completed trips so the pieces add to the total. |   |   |   |   |   |
|   | FY26 H1 | FY25 H1 | Change | Change % | Source |
| Total operating expense | 2485392 | 2221724 | 263668 | 0.1187 | Statement row 23 |
| Completed trips, all | 41089 | 42610 | -1521 | -0.0357 | Statistics rows 4-5, 12-13 |
| of which own vehicles | 40167 | 42231 | -2064 | -0.0489 |   |
| Revenue hours | 23740 | 22875 | 865 | 0.0378 | Statistics rows 6, 14 |
| Operator pay hours | 29059.6 | 27632.9 | 1426.7 | 0.0516 | Rows 7, 15 |
| of which overtime | 4149.7 | 1887.7 | 2262 | 1.1983 | Rows 8, 16 |
| Operator wages, overtime and PTO | 673051 | 604591 | 68460 | 0.1132 | Statement rows 6-8 |
| Payroll taxes and workers compensation | 156552 | 145678 | 10874 | 0.0746 | Row 12 |
| Contracted taxi | 26772 | 10195 | 16577 | 1.626 | Row 18 |
| Vehicle insurance and claims, deductible removed | 133920 | 112200 | 21720 | 0.1936 | Row 16 less \$25,000 (note 2) |
| Cost per trip | 60.488 | 52.1409 | 8.3471 | 0.1601 |   |
| Cost per revenue hour | 104.692 | 97.1245 | 7.5676 | 0.0779 |   |
| Own-vehicle trips per revenue hour | 1.692 | 1.8462 | -0.1542 | -0.0835 |   |
| Straight-time rate per hour | 20.1 | 19.5 | 0.6 | 0.0308 |   |
| What moved the cost per trip | Dollars | Per trip | Share |   | How it is worked out |
| One-time costs | 82850 | 2.0164 | 0.2416 |   | New-system migration \$46,200; insurance deductible \$25,000; engine \$11,650 (statement notes 1-3) |
| Fewer trips to spread the cost over | 79306.3 | 1.9301 | 0.2312 |   | Last year's cost divided by this year's trips |
| More operator hours paid, at straight time | 27820.6 | 0.6771 | 0.0811 |   | Extra pay hours x FY25 straight-time rate |
| More of those hours at time and one-half | 22054.5 | 0.5367 | 0.0643 |   | Extra overtime hours x the half-time premium |
| Operator wage rates | 18584.9 | 0.4523 | 0.0542 |   | Rest of the change in operator pay |
| Vehicle insurance premium | 21720 | 0.5286 | 0.0633 |   | Excludes the deductible |
| More taxi trips | 16577 | 0.4034 | 0.0483 |   | 922 trips against 379 |
| Everything else: staff pay, health insurance, payroll tax, fuel, other | 74061 | 1.8025 | 0.2159 |   | Remainder |
| Total | 342974 | 8.3471 | 1 |   | Equals the change in cost per trip above |
| Check: total less change in cost per trip |   | 0 |   |   |   |
| Cost per trip without one-time costs | 58.4717 |   |   |   |   |
| Revenue hours needed at last year's productivity | 21757 |   |   |   |   |
| Revenue hours above that | 1982.99 |   |   |   |   |
| What actually goes away when van work goes away (FY27 rates) |   |   |   |   |   |
| Operator cost per van trip, if the whole run comes off | 23.258 |   |   |   | Savings tab, yearly operator cost / yearly van trips |
| Fuel and parts per van trip | 4.9353 |   |   |   |   |
| Avoidable cost per van trip | 28.1933 |   |   |   | Against \$60.49 average cost. The rest is dispatch, shop, building, insurance and administration |

**Sheet: Baseline**

| What we are on pace to spend |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| First half with one-time items taken out, doubled, then FY27 increases. One-time items are NOT counted as savings. |   |   |   |   |   |   |   |   |   |   |
| Line | H1 FY26 actual | One-time | Recurring H1 | FY26 outlook | FY26 budget | Over (under) budget | FY27 growth | FY27 pace | Operator line? | FY25 H1 |
| Operator wages - regular | 500688 | 0 | 500688 | 1001376 | 1051800 | -50424 | 0.03 | 1,031,417.28 | contract | 502031 |
| Operator wages - overtime | 125114 | 0 | 125114 | 250228 | 112900 | 137328 | 0.03 | 257735 | contract | 55215 |
| Operator PTO, holiday and training pay | 47249 | 0 | 47249 | 94498 | 97800 | -3302 | 0.03 | 97332.9 | contract | 47345 |
| Dispatch, reservations, scheduling, road supervision | 375150 | 0 | 375150 | 750300 | 748700 | 1600 | 0.03 | 772809 |   | 362525 |
| Maintenance wages | 133531 | 0 | 133531 | 267062 | 268300 | -1238 | 0.03 | 275074 |   | 129941 |
| Administrative salaries | 243845 | 0 | 243845 | 487690 | 487600 | 90 | 0.03 | 502321 |   | 237237 |
| Payroll taxes and workers compensation | 156552 | 0 | 156552 | 313104 | 302400 | 10704 | 0.03 | 322497 |   | 145678 |
| Health insurance and retirement | 263715 | 0 | 263715 | 527430 | 517300 | 10130 | 0.03 | 543253 |   | 245694 |
| Fuel | 123180 | 0 | 123180 | 246360 | 241200 | 5160 | 0.03 | 253751 |   | 116767 |
| Parts, tires and outside repairs | 86706 | 11650 | 75056 | 161762 | 138900 | 22862 | 0.03 | 154615 |   | 66623 |
| Vehicle insurance and claims | 158920 | 25000 | 133920 | 292840 | 245200 | 47640 | 0.03 | 275875 |   | 112200 |
| General liability and umbrella | 18900 | 0 | 18900 | 37800 | 37100 | 700 | 0.03 | 38934 |   | 17640 |
| Contracted taxi | 26772 | 0 | 26772 | 53544 | 20500 | 33044 | 0.03 | 55150.3 |   | 10195 |
| Facility rent and utilities | 84071 | 0 | 84071 | 168142 | 168200 | -58 | 0.03 | 173186 |   | 81461 |
| Telephone, IT and software | 91890 | 46200 | 45690 | 137580 | 90800 | 46780 | 0.03 | 94121.4 |   | 43587 |
| Professional fees | 29870 | 0 | 29870 | 59740 | 59700 | 40 | 0.03 | 61532.2 |   | 28956 |
| Office, uniforms and other | 19239 | 0 | 19239 | 38478 | 38100 | 378 | 0.03 | 39632.3 |   | 18629 |
| Total operating expense | 2485392 | 82850 | 2402542 | 4887934 | 4626500 | 261434 |   | 4,949,236.52 |   | 2221724 |
| FY26 outlook over budget (C.2 notice due above 3%) | 0.0565 |   |   |   |   |   |   |   |   |   |
| First half over first-half budget | 0.0771 |   |   |   |   |   |   |   |   |   |
| FY27 pace less \$500,000 target | 4,449,236.52 |   |   |   |   |   |   |   |   |   |
| Note: second half assumed equal to recurring first half. FY26 budget has second half 0.5% above first. Reservationist vacancy since January is in the run rate; filling it adds about \$13,000 a half. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Weekday profile**

| Average weekday by half hour: riders due to be travelling, vehicles in service, on-time result |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Counts at the middle of each half hour. Vehicles: 20 minutes after gate-out to 20 minutes before gate-in, meals out. Riders: agreed time plus ride time, denied trips included, taxi excluded. |   |   |   |   |   |   |   |   |
| Half hour from | Riders due | Vehicles today | Riders per vehicle | Scheduled van pickups | On time (contract) | Vehicles, plan (step 2) | Riders per vehicle, plan after taxi | Reading |
| 5:00:00 | 0 | 1 | 0 | 0.0484 | 1 | 1 | 0 | Above about 1.2 riders per vehicle, on-time falls below 85%. Today that is 6:30-9:00 a.m. and 3:00-4:30 p.m., while about 20 vehicles are out at noon for 12 to 15 riders. |
| 5:30:00 | 0.4355 | 3.0161 | 0.1444 | 4.0484 | 0.8247 | 1 | 0.4355 |   |
| 6:00:00 | 6.7258 | 6 | 1.121 | 8.3387 | 0.7292 | 6 | 1.121 |   |
| 6:30:00 | 12.1935 | 7.0806 | 1.7221 | 8.1774 | 0.7022 | 9 | 1.3226 |   |
| 7:00:00 | 10.5806 | 9.0806 | 1.1652 | 11.629 | 0.6394 | 9 | 1.0556 |   |
| 7:30:00 | 17.0806 | 9.9032 | 1.7248 | 17.129 | 0.6629 | 13 | 1.17 |   |
| 8:00:00 | 23.9194 | 9.9677 | 2.3997 | 19.3065 | 0.6675 | 15 | 1.4548 |   |
| 8:30:00 | 22.1613 | 11.4516 | 1.9352 | 12.4194 | 0.6792 | 15 | 1.2634 |   |
| 9:00:00 | 14.8871 | 12.3871 | 1.2018 | 13.0968 | 0.8103 | 14 | 0.9954 |   |
| 9:30:00 | 22.9194 | 15.2258 | 1.5053 | 19.5968 | 0.8173 | 20 | 1.1032 |   |
| 10:00:00 | 20.4839 | 16.0968 | 1.2725 | 12.1935 | 0.9497 | 19 | 1.0772 |   |
| 10:30:00 | 16.5806 | 16.1129 | 1.029 | 12.5161 | 0.9446 | 16 | 1.0363 |   |
| 11:00:00 | 15.5806 | 16.8871 | 0.9226 | 14.3065 | 0.9335 | 17 | 0.9165 |   |
| 11:30:00 | 16.4677 | 18.5161 | 0.8894 | 14.3548 | 0.9427 | 15 | 1.0978 |   |
| 12:00:00 | 14.6129 | 19.5968 | 0.7457 | 10.8065 | 0.9627 | 14 | 1.0438 |   |
| 12:30:00 | 12.0161 | 19.5484 | 0.6147 | 10.4194 | 0.9659 | 12 | 1.0013 |   |
| 13:00:00 | 10.3387 | 17.5806 | 0.5881 | 6.2097 | 0.9584 | 11 | 0.9399 |   |
| 13:30:00 | 8.2258 | 16.6613 | 0.4937 | 7.5968 | 0.9745 | 7 | 1.1751 |   |
| 14:00:00 | 9.371 | 16 | 0.5857 | 7.8226 | 0.901 | 8 | 1.0302 |   |
| 14:30:00 | 15.5161 | 15.5806 | 0.9959 | 20.871 | 0.9235 | 12 | 1.0874 |   |
| 15:00:00 | 19.3226 | 14.2742 | 1.3537 | 13.4839 | 0.7859 | 15 | 1.2226 |   |
| 15:30:00 | 19.8871 | 13.9032 | 1.4304 | 19.4677 | 0.7904 | 14 | 1.273 |   |
| 16:00:00 | 20.2097 | 14.0484 | 1.4386 | 14.8065 | 0.9074 | 13 | 1.371 |   |
| 16:30:00 | 13.9839 | 12.7097 | 1.1003 | 7.8871 | 0.9202 | 11 | 1.2419 |   |
| 17:00:00 | 7.3548 | 10.0645 | 0.7308 | 5.4032 | 0.9522 | 6 | 1.2231 |   |
| 17:30:00 | 4.2742 | 6.871 | 0.6221 | 2.0484 | 0.9921 | 4 | 1.0685 |   |
| 18:00:00 | 2.1613 | 5.2097 | 0.4149 | 1.1129 | 0.971 | 3 | 0.7204 |   |
| 18:30:00 | 1.0968 | 4.371 | 0.2509 | 0.8387 | 0.9231 | 3 | 0.3656 |   |
| 19:00:00 | 0.871 | 4.9677 | 0.1753 | 0.6452 | 0.975 | 2 | 0.4355 |   |
| 19:30:00 | 2 | 3.9516 | 0.5061 | 3.8871 | 0.9585 | 2 | 1 |   |
| 20:00:00 | 3.2258 | 3.1452 | 1.0256 | 1.0968 | 0.9706 | 2 | 1.6129 |   |
| 20:30:00 | 1.1452 | 2.2419 | 0.5108 | 0.7903 | 0.9592 | 2 | 0.5726 |   |
| 21:00:00 | 0.871 | 2.0161 | 0.432 | 2.3871 | 0.8851 | 2 | 0.4355 |   |
| 21:30:00 | 2.4839 | 1.9677 | 1.2623 | 0.5 | 0.9355 | 2 | 1.2419 |   |
| 22:00:00 | 1.5 | 1.4355 | 1.0449 | 1.0806 | 0.9104 | 2 | 0.75 |   |
| 22:30:00 | 0.4677 | 0.7742 | 0.6042 | 0 |   | 1 | 0.4677 |   |

**Sheet: Run plan**

| Weekday runs: today and proposed |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Illustrative run cut showing the plan is feasible under Articles 11 and 12. Our scheduler builds the posted runs. Times are hh:mm. |   |   |   |   |   |   |   |   |   |
| TODAY run | type | gate out | first pickup | meal | last drop-off | gate in | pay hrs | trips | trips per rev hr |
| 101 | AM | 4:44:55.161000 | 6:06:09.677000 | 8:52:08.710000 | 12:35:04.839000 | 13:09:55.161000 | 8.2834 | 11.4677 | 1.9171 |
| 102 | AM | 5:00:23.226000 | 6:09:44.516000 | 9:01:20.323000 | 12:47:52.258000 | 13:24:51.290000 | 8.2581 | 12.2419 | 1.9952 |
| 103 | AM | 5:15:03.871000 | 6:08:31.935000 | 9:29:20.323000 | 13:07:22.258000 | 13:44:44.516000 | 8.3463 | 12.1935 | 1.8816 |
| 104 | AM | 5:29:43.548000 | 6:11:24.194000 | 9:35:08.710000 | 13:14:03.871000 | 13:50:08.710000 | 8.2535 | 12.3226 | 1.883 |
| 105 | AM | 5:39:41.613000 | 6:11:47.419000 | 9:32:31.935000 | 13:22:54.194000 | 13:59:00.968000 | 8.2474 | 12.4194 | 1.8578 |
| 106 | AM | 5:49:54.194000 | 6:20:42.581000 | 9:51:35.806000 | 13:27:51.290000 | 14:08:08.710000 | 8.2255 | 12.4677 | 1.8835 |
| 107 | AM | 6:14:01.935000 | 6:40:39.677000 | 10:12:44.516000 | 13:54:51.290000 | 14:35:01.935000 | 8.2345 | 12.2419 | 1.8171 |
| 108 | AM | 6:29:22.258000 | 6:53:34.839000 | 10:30:13.548000 | 14:16:19.355000 | 14:50:46.452000 | 8.29 | 12.1774 | 1.7702 |
| 109 | AM | 6:39:03.871000 | 7:07:46.452000 | 10:42:19.355000 | 14:27:43.548000 | 15:02:27.097000 | 8.2779 | 11.7742 | 1.7232 |
| 110 | AM | 6:58:34.839000 | 7:24:48.387000 | 11:05:23.226000 | 14:58:34.839000 | 15:26:40.645000 | 8.334 | 12.129 | 1.7173 |
| 201 | MID | 7:58:17.419000 | 8:19:17.419000 | 12:04:35.806000 | 16:28:59.032000 | 16:51:30 | 8.7373 | 13.0645 | 1.7052 |
| 202 | MID | 8:13:33.871000 | 8:35:54.194000 | 12:15:31.935000 | 16:40:54.194000 | 17:02:00.968000 | 8.6582 | 12.3226 | 1.625 |
| 203 | MID | 8:29:08.710000 | 8:52:06.774000 | 12:34:21.290000 | 16:54:18.387000 | 17:16:25.161000 | 8.6379 | 12.0645 | 1.6008 |
| 204 | MID | 8:44:36.774000 | 9:09:15.484000 | 12:48:12.581000 | 17:04:18.387000 | 17:27:33.871000 | 8.566 | 11.9355 | 1.609 |
| 205 | MID | 8:59:13.548000 | 9:25:00 | 12:58:33.871000 | 17:12:30 | 17:34:43.548000 | 8.4418 | 12.0968 | 1.6592 |
| 206 | MID | 8:59:14.516000 | 9:24:47.419000 | 13:02:49.355000 | 17:13:55.161000 | 17:38:24.194000 | 8.5032 | 11.8548 | 1.62 |
| 207 | MID | 9:13:40.645000 | 9:36:12.581000 | 13:14:51.290000 | 17:25:33.871000 | 17:48:23.226000 | 8.43 | 11.6774 | 1.5947 |
| 208 | MID | 9:28:22.258000 | 9:50:01.935000 | 13:27:39.677000 | 17:24:39.677000 | 17:57:30 | 8.3363 | 11.7581 | 1.6614 |
| 301 | PM | 11:14:19.355000 | 11:38:43.548000 | 14:47:46.452000 | 18:19:21.290000 | 19:07:40.645000 | 8.1282 | 9.8871 | 1.6006 |
| 302 | PM | 11:29:06.774000 | 11:52:06.774000 | 15:03:33.871000 | 18:34:48.387000 | 19:20:24.194000 | 8.1329 | 9.7581 | 1.5711 |
| 303 | PM | 11:44:16.452000 | 12:07:26.129000 | 15:13:52.258000 | 18:50:04.839000 | 19:24:58.065000 | 8.1698 | 9.4516 | 1.5218 |
| 304 | PM | 11:59:22.258000 | 12:22:00 | 15:53:38.710000 | 19:16:33.871000 | 19:45:13.548000 | 8.2319 | 9.6129 | 1.4997 |
| 305 | PM | 12:29:20.323000 | 12:53:04.839000 | 16:48:16.452000 | 20:28:53.226000 | 20:54:27.097000 | 8.3511 | 9.6935 | 1.3659 |
| 401 | LATE | 13:58:28.065000 | 14:21:42.581000 | 17:59:54.194000 | 22:08:45.484000 | 22:32:47.419000 | 8.449 | 10.2581 | 1.4083 |
| 402 | LATE | 14:23:54.194000 | 14:45:06.774000 | 18:25:35.806000 | 22:52:30.968000 | 23:16:27.097000 | 8.7258 | 11.4839 | 1.5063 |
| Total |   |   |   |   |   |   | 209.25 | 288.355 |   |
| STEP 1: 22 full-time runs (4 split) and 4 part-time pieces, no added taxi |   |   |   |   |   |   |   |   |   |
| run | type | piece 1 out | piece 1 in | piece 2 out | piece 2 in | meal start | pay hrs | spread hrs | premium \$ |
| S1 | Straight | 5:00:00 | 13:30:00 |   |   | 10:00:00 | 8.35 |   |   |
| S2 | Straight | 5:00:00 | 13:30:00 |   |   | 10:30:00 | 8.35 |   |   |
| S3 | Straight | 5:45:00 | 14:15:00 |   |   | 9:15:00 | 8.35 |   |   |
| S4 | Straight | 5:45:00 | 14:15:00 |   |   | 9:45:00 | 8.35 |   |   |
| S5 | Straight | 7:15:00 | 15:45:00 |   |   | 12:45:00 | 8.35 |   |   |
| S6 | Straight | 7:15:00 | 15:45:00 |   |   | 12:45:00 | 8.35 |   |   |
| S7 | Straight | 7:30:00 | 16:00:00 |   |   | 12:30:00 | 8.35 |   |   |
| S8 | Straight | 8:15:00 | 16:45:00 |   |   | 13:15:00 | 8.35 |   |   |
| S9 | Straight | 8:15:00 | 16:45:00 |   |   | 13:45:00 | 8.35 |   |   |
| S10 | Straight | 8:30:00 | 17:00:00 |   |   | 13:00:00 | 8.35 |   |   |
| S11 | Straight | 9:00:00 | 17:30:00 |   |   | 13:30:00 | 8.35 |   |   |
| S12 | Straight | 9:00:00 | 17:30:00 |   |   | 13:30:00 | 8.35 |   |   |
| S13 | Straight | 9:00:00 | 17:30:00 |   |   | 13:30:00 | 8.35 |   |   |
| S14 | Straight | 9:00:00 | 17:30:00 |   |   | 13:30:00 | 8.35 |   |   |
| S15 | Straight | 9:45:00 | 18:15:00 |   |   | 13:45:00 | 8.35 |   |   |
| S16 | Straight | 12:30:00 | 21:00:00 |   |   | 18:00:00 | 8.35 |   |   |
| S17 | Straight | 14:30:00 | 23:00:00 |   |   | 18:30:00 | 8.35 |   |   |
| S18 | Straight | 14:45:00 | 23:15:00 |   |   | 19:15:00 | 8.35 |   |   |
| X1 | Split | 5:00:00 | 10:00:00 | 14:00:00 | 17:30:00 |   | 8.85 | 12.5 | 4.5 |
| X2 | Split | 6:00:00 | 11:00:00 | 14:15:00 | 17:45:00 |   | 8.85 | 11.75 | 3.15 |
| X3 | Split | 6:45:00 | 11:45:00 | 14:30:00 | 18:00:00 |   | 8.85 | 11.25 | 2.25 |
| X4 | Split | 7:00:00 | 12:00:00 | 14:30:00 | 18:00:00 |   | 8.85 | 11 | 1.8 |
| P1 | Part-time | 6:00:00 | 11:00:00 |   |   |   | 5.35 |   |   |
| P2 | Part-time | 6:00:00 | 11:00:00 |   |   |   | 5.35 |   |   |
| P3 | Part-time | 6:00:00 | 11:00:00 |   |   |   | 5.35 |   |   |
| P4 | Part-time | 6:00:00 | 11:00:00 |   |   |   | 5.35 |   |   |
| Total full-time |   |   |   |   |   |   | 185.7 |   | 11.7 |
| Total part-time |   |   |   |   |   |   | 21.4 |   |   |
| STEP 2 (RECOMMENDED): 20 full-time runs (4 split) and 4 part-time pieces, with 25 added taxi trips |   |   |   |   |   |   |   |   |   |

… (59 more rows in the original file)

**Sheet: On-time model**

| On-time estimate: how it was made and what it says |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Static results from a statistical fit. They do not recalculate if you change a schedule. |   |   |   |   |   |   |   |   |   |
| Method: for each half hour of each of the 89 service days, riders due to be travelling were divided by vehicles in service. The share of pickups on time (contract definition) was fitted to that ratio in the same half hour, the two before and the one after (logistic fit, 3,382 half-hour cells). |   |   |   |   |   |   |   |   |   |
| Demand carried in every case: completed trips, no-shows and missed trips in the van schedule, plus the trips we lost to denials. Pickups offered more than an hour off are moved back inside the hour. Ride times as recorded. |   |   |   |   |   |   |   |   |   |
| Schedules: a search over start times in 15-minute steps, inside the labor agreement rules, for the best average on-time result over the weekdays. Shared rides stay as they are today, so no productivity gain is assumed beyond the better match of vehicles to demand. |   |   |   |   |   |   |   |   |   |
| Fitted weight | Value |   |   |   |   |   |   |   |   |
| Constant | 3.963 |   |   |   |   |   |   |   |   |
| Riders per vehicle, same half hour | -0.3505 |   |   |   |   |   |   |   |   |
| One half hour before | -0.4597 |   |   |   |   |   |   |   |   |
| Two half hours before | 0.1739 |   |   |   |   |   |   |   |   |
| Next half hour | -1.1125 |   |   |   |   |   |   |   |   |
| Does it reproduce what happened? | Actual | Estimated |   |   |   |   |   |   |   |
| Weekdays | 0.8417 | 0.8436 |   |   |   |   |   |   |   |
| Saturdays | 0.7992 | 0.7829 |   |   |   |   |   |   |   |
| Sundays | 0.9221 | 0.9112 |   |   |   |   |   |   |   |
| March weekdays, fitted on January-February only | 0.8408 | 0.8448 |   |   |   |   |   |   |   |
| Average miss on a single weekday | 0.018 |   |   |   |   |   |   |   |   |
| Estimated on-time, vans | Full-time runs | of which split | Part-time pieces | Full-time pay hrs/day | Part-time pay hrs/day | Van trips/day | On time | Most vehicles out | Note |
| WEEKDAY |   |   |   |   |   |   |   |   |   |
| Today's runs, honest demand | 25 | 0 | 0 | 209.25 | 0 | 311.71 | 0.8368 | 23 | Restores denied trips, so slightly below the 84.2% recorded |
| Same 25 runs, better start times and 5 splits | 25 | 5 | 0 | 211.25 | 0 | 311.71 | 0.8836 | 22 | What re-timing alone does |
| 22 runs, no part-time, no added taxi | 22 | 4 | 0 | 185.7 | 0 | 311.71 | 0.8492 | 19 |   |
| STEP 1: 22 runs and 4 part-time pieces | 22 | 4 | 4 | 185.7 | 21.4 | 311.71 | 0.8802 | 23 |   |
| STEP 2: 20 runs, 4 part-time, 25 more taxi trips | 20 | 4 | 4 | 169 | 21.4 | 286.71 | 0.877 | 21 | Recommended |
| One more run off | 19 | 4 | 4 | 160.65 | 21.4 | 286.71 | 0.867 | 20 |   |
| DECISION A: 18 runs, 4 part-time, 25 taxi, area trimmed | 18 | 3 | 4 | 151.8 | 21.4 | 266.048 | 0.8763 | 18 | Dialysis riders outside the area keep their trips |
| Decision A, one more run off | 17 | 3 | 4 | 143.45 | 21.4 | 266.048 | 0.8651 | 17 |   |
| Decision A, two more runs off | 16 | 3 | 4 | 135.1 | 21.4 | 266.048 | 0.8509 | 16 |   |
| Decision A without the dialysis exemption and with evening hours matched | 18 | 3 | 4 | 151.8 | 21.4 | 258.29 | 0.8826 | 18 |   |
| 25 runs, 4 part-time, 25 more taxi trips | 25 | 5 | 4 | 211.25 | 21.4 | 286.71 | 0.9122 | 26 | Closest we get to 92% by adding runs; no savings left |
| SATURDAY |   |   |   |   |   |   |   |   |   |
| Today | 9 | 0 | 0 | 75.9071 | 0 | 133.429 | 0.7787 | 9 |   |
| 9 runs re-timed | 9 | 0 | 0 | 75.15 | 0 | 133.429 | 0.7925 | 8 |   |
| 9 runs re-timed, 15 more taxi trips | 9 | 0 | 0 | 75.15 | 0 | 118.429 | 0.828 | 8 | Recommended |
| with Decision A | 9 | 0 | 0 | 75.15 | 0 | 112.643 | 0.8419 | 8 |   |
| SUNDAY |   |   |   |   |   |   |   |   |   |
| Today | 6 | 0 | 0 | 48.61 | 0 | 47.3846 | 0.9074 | 6 |   |
| 5 runs | 5 | 0 | 0 | 41.75 | 0 | 47.3846 | 0.8897 | 5 | Recommended |
| with Decision A | 5 | 0 | 0 | 41.75 | 0 | 43.0769 | 0.9048 | 5 |   |
| All service, vans and taxi together | Weekday vans | Saturday vans | Sunday vans | Taxi trips/yr | Taxi on time | All service |   |   | Note |
| Taxi, as recorded January - March |   |   |   | 2123.19 | 0.7931 |   |   |   |   |
| Today, estimated | 0.8368 | 0.7787 | 0.9074 | 2123.19 | 0.7931 | 0.8329 |   |   | Recorded: 83.9% |
| Management plan (steps 1-4) | 0.877 | 0.828 | 0.8897 | 9313.19 | 0.7931 | 0.8652 |   |   |   |
| With Decision A | 0.8763 | 0.8419 | 0.9048 | 9313.19 | 0.7931 | 0.8655 |   |   |   |
| With Decision A and two more weekday runs off | 0.8509 | 0.8419 | 0.9048 | 9313.19 | 0.7931 | 0.8453 |   |   | Back at the edge of the \$5,000 deduction |
| 25 runs, 4 part-time, 25 taxi (costs more than the plan saves) | 0.9122 | 0.828 | 0.9074 | 9313.19 | 0.7931 | 0.8938 |   |   |   |
| Treat every estimate as plus or minus 2 points. |   |   |   |   |   |   |   |   |   |
| Trips per revenue hour, weekdays | Hours in service/day | Revenue hrs/day | Van trips completed/day | Trips per revenue hour |   |   |   |   | Note |
| Today | 181.24 | 172.18 | 288.355 | 1.6747 |   |   |   |   | Hours in service: 20 min after gate-out to 20 min before gate-in, meal out |
| Management plan, same riders | 163.333 | 155.168 | 265.226 | 1.7093 |   |   |   |   | Last year ran 1.85. The plan does not ask for more than that |
| if every lost or missed trip is recovered |   | 155.168 | 279.242 | 1.7996 |   |   |   |   | Upper bound |
| With Decision A, same riders | 148.833 | 141.393 | 246.113 | 1.7406 |   |   |   |   |   |

**Sheet: Savings**

| The plan in dollars (FY27 rates) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Operator cost is priced on hours: overtime first, down to last year's overtime share, then positions left unfilled as operators leave. |   |   |   |   |   |   |
| Full-time operator hours and cost | Pay hours/yr | Cost/yr | Overtime hrs | Operators needed |   | How |
| Today: 25 weekday, 9 Saturday, 6 Sunday runs | 59928.1 | 1,915,577.12 | 8299.4 | 27.4037 |   | Average pay hours by day type, Jan-Mar, times FY27 days. Overtime: first half doubled |
| Step 1: 22 weekday runs | 53946.3 | 1,706,879.54 | 3685.26 | 26.6778 |   | Run plan tab |
| Step 2: 20 weekday runs; Saturday re-timed | 49662.1 | 1,571,326.02 | 3392.59 | 24.5592 |   |   |
| Step 3: 5 Sunday runs | 49305.4 | 1,560,039.28 | 3368.22 | 24.3828 |   |   |
| Decision A: 18 weekday runs | 44936.6 | 1,421,808.99 | 3069.78 | 22.2223 |   |   |
| and one more weekday run off | 42815.7 | 1,354,703.01 | 2924.89 | 21.1735 |   |   |
| and two more weekday runs off | 40694.8 | 1,287,597.03 | 2780 | 20.1246 |   |   |
| Item | Full year | First-year cost or delay | FY27 | Running total, full year | Running total, FY27 | How it is worked out |
| 1. Re-cut weekday runs to when people ride |   |   |   |   |   |   |
| Full-time operator cost removed | 208698 |   |   |   |   | 25 runs to 22 |
| Part-time operators added | -123777 |   |   |   |   | 4 pieces a weekday, 21.4 pay hours |
| Split-run premium | -3439.86 |   |   |   |   | Labor agreement 11.2 |
| Item 1 | 81481 | -34842 | 46639 | 81481 | 46639 | First year: hire and train 4; half the pieces on overtime to December; starts October 4 |
| 2. Send 25 short ambulatory trips a weekday (15 Saturday) to taxi |   |   |   |   |   |   |
| Full-time operator cost removed | 135554 |   |   |   |   | 22 runs to 20 |
| Taxi fares paid | -94993.9 |   |   |   |   | Taxi tab |
| Fuel and parts on miles not driven | 7466.29 |   |   |   |   |   |
| Change in split-run premium | -661.511 |   |   |   |   |   |
| Item 2 | 47364.4 | -372.948 | 46991.4 | 128845 | 93630.4 |   |
| 3. Sunday: 6 runs to 5 | 11286.7 | 0 | 11286.7 | 140132 | 104917 | Part of today's Sunday pay is the 8-hour guarantee on runs that work six hours |
| 4. Retire the 8 oldest vehicles |   |   |   |   |   |   |
| Insurance premium | 59520 |   |   |   |   | Premium is billed per scheduled vehicle |
| Parts | 31180.5 |   |   |   |   | Their parts cost less what the same miles cost on the other vehicles |
| Item 4 | 90700.5 | 0 | 90700.5 | 230833 | 195618 | From the JVTA notice date; full year in FY27 if given by August |
| WHAT WE CAN DO WITHOUT A CHANGE IN SERVICE | 230833 |   | 195618 |   |   |   |
| DECISION A. End trips outside the ADA area, dialysis riders exempted |   |   |   |   |   |   |
| Full-time operator cost removed | 138230 |   |   |   |   | 20 runs to 18 at the same on-time result |
| Fuel and parts | 38651.1 |   |   |   |   |   |
| Taxi fares not paid | 4242.18 |   |   |   |   |   |
| Fares lost | -16285.5 |   |   |   |   |   |
| Change in split-run premium | 1455.32 |   |   |   |   |   |
| Decision A | 166293 | -1309.4 | 164984 | 397126 | 360602 | In effect October 4 if the amendment is signed by August 5 |
| FY27 if it waits for the April 4, 2027 bid |   |   | 82492 |   |   |   |
| PLAN WITH DECISION A | 397126 |   | 360602 |   |   |   |
| Target | 500000 |   | 500000 |   |   |   |
| Short of target | 102874 |   | 139398 |   |   |   |
| TO GO FURTHER |   |   |   |   |   |   |
| One more weekday run off | 67106 |   |   |   |   | Weekday vans on time: 86.5% |
| Two more weekday runs off | 134212 |   |   |   |   | Weekday vans on time: 85.1% |
| Match evening and Sunday hours to the buses | 15379.9 |   |   |   |   | One more Sunday run, mileage, less fares. No weekday run comes off: vans must stay for Routes 1, 5 and 14 |
| No exemption for dialysis riders | 11080.2 |   |   |   |   | Mileage and taxi, less fares; no further run |
| All of the above | 160672 |   |   |   |   | Plan with Decision A plus this: |
| Total with all of the above | 557798 |   |   |   |   |   |
| OTHER READINGS |   |   |   |   |   |   |
| Value of one weekday run a year | 67776.8 |   |   |   |   | Average of the two runs removed in step 2 |
| Cost of going from 20 to 25 full-time runs | 336161 |   |   |   |   | What the closest approach to 92% would cost |
| Fare needed on outside-area trips to raise what Decision A saves | 33.6333 |   |   |   |   | If no one stopped riding. ADA fare cap does not apply to trips the ADA does not require |
| Each \$1 of extra fare on those trips raises at most | 5428.52 |   |   |   |   |   |
| FY27 pace, before plan | 4,949,236.52 |   |   |   |   |   |
| after the management plan | 4,718,403.95 |   |   |   |   |   |
| after Decision A (fares lost are not an operating expense) | 4,535,825.04 |   |   |   |   |   |
| Cost per trip, FY27 pace, today's trips | 58.6059 |   |   |   |   |   |
| Cost per trip after the management plan, today's trips | 55.8726 |   |   |   |   |   |
| Trips recovered a year: denials no longer lost, pickups no longer missed | 4067.42 |   |   |   |   | Upper bound; already carried in the run plan |
| Cost per trip after the management plan, with recovered trips | 53.3052 |   |   |   |   |   |
| If run savings are one weekday run off either way (low) | 329349 |   |   |   |   |   |
| If run savings are one weekday run off either way (high) | 464903 |   |   |   |   |   |

**Sheet: Chair's five**

| The Chair's five proposals |   |   |   |
|---|---|---|---|
| His counts check out. The difference is average cost against the cost that goes away, and what federal law allows. |   |   |   |
| Line | Chair's figure | Our figure | Working |
| 1. CAP WEEKDAYS AT 270 |   |   | NO |
| Trips over the cap per year | 6604 | 6604 | Completed weekday trips average 296 a day, as he says |
| Value | 399476 | 151651 | If it were lawful: operator hours in proportion, fuel and parts, less fares. 49 CFR 37.131(f) bars trip caps and waiting lists for ADA trips |
| Weekday trips a day that are outside the ADA minimum |   | 26.9677 | The trips the Board may lawfully limit. See Decision A |
| 2. STOP AT 7 P.M. WEEKDAYS |   |   | NO |
| Revenue hours after 7 p.m. per weekday | 9.6 | 9.6161 | Run log |
| Trips completed after 7 p.m. per weekday | 10 | 9.9355 |   |
| Value | 255276 | 96970.5 | If it were lawful: gate hours after 7 p.m. at operator cost. 49 CFR 37.131(e): same hours as the buses |
| Weekday trips after 9 p.m. per night |   | 3.8065 |   |
| of which the ADA requires |   | 1.1774 | Routes 1, 5 and 14 run to 11 p.m., so a lift van stays out |
| 3. 10,000 TRIPS TO TAXI |   |   | PART |
| Saving per trip, average taxi trip | 31.45 | -0.8425 | Avoidable van cost less average taxi bill |
| Trips per year | 10000 | 7190 | Short ambulatory trips only, in the peaks |
| Value | 314500 | 47364.4 | Plan item 2 |
| 4. NO MORE OVERTIME |   |   | PART |
| Overtime pay a year | 250228 | 298327 | Ours adds payroll tax and match at FY27 rates |
| Cost of five new operators, yearly |   | 272140 | Starting wage, 2,080 paid hours, health insurance |
| Recruiting and training, once |   | 30750 |   |
| Value, first year | 250000 | -4563.13 | Even if all overtime went away |
| Value, later years |   | 26186.9 | Before turnover: 11 of 29 operators left in twelve months |
| Overtime hours a year, today and under the plan | 8299.4 | 3368.22 | The run plan cuts overtime hours by more than half |
| 5. SUSPEND AFTER THREE NO-SHOWS |   |   | NO, as drawn |
| No-shows in the quarter | 1201 | 663 | True rider no-shows after taking out ours |
| Riders with three or more recorded |   | 136 |   |
| with three or more true no-shows |   | 73 |   |
| of those, missing more than 10% of their trips |   | 9 | The only group with anything like a pattern |
| No-shows by that group, yearly |   | 122.022 |   |
| Value | 145000 | 3440.21 | Not counted in the plan |
| TOTAL | 1,364,252.06 |   | He totals \$1,363,500 after rounding |
| Real and lawful, already in the plan |   | 47364.4 | Item 2. The overtime he wants gone comes out through item 1 |

… (8 more sheets in the original file: ADA scope, Taxi, Fleet, Riders, Refusals, Trips, Runs, Locations)

## JVTA\_Access\_Performance\_and\_FY27\_Savings\_Plan.docx

[Open the file](output/JVTA_Access_Performance_and_FY27_Savings_Plan.docx) · Word document, 134 KB

**To:** Finance Committee, Jones Valley Transit Authority **From:** Ruben Williams, General Manager, Cahaba Access Transportation, Inc.  
**For:** Meeting of May 21, 2026. JVTA Access is the shared-ride van service federal law requires for people whose disabilities keep them off the bus.

**We were not 95 percent on time. We were 84 percent.** Our April report measured arrivals against pickup times our dispatchers had moved, not the times riders were promised. Measured as the contract says, we missed the 92 percent goal in all three months. We also logged 538 of our own missed pickups as rider no-shows, and reported no denials when 387 trips were lost because we did not offer a time within an hour of the one asked. **We owe JVTA \$27,000 for January through March**, and will credit it on the next invoice.

**A trip cost \$60.49 in the first half of this year, against \$52.14 a year ago.** About a quarter of the increase is one-time. The rest is mostly fewer riders, more driver hours, and higher pay and insurance. We ran 4 percent more hours to carry 4 percent fewer trips.

**We can take out about \$231,000 a year without changing who rides or when.** A Board decision on the service area would bring that to about \$397,000. I do not recommend the last \$103,000: it means pulling two more vans off the road each weekday, which would put on-time performance back about where it is now.

| **Savings against the FY27 pace of \$4.95 million**                                          | **FY27**      | **Full year** | **Who decides**           |
|----------------------------------------------------------------------------------------------|---------------|---------------|---------------------------|
| 1\. Match weekday driver shifts to when people ride; add four part-time drivers              | \$47,000      | \$81,000      | Cahaba                    |
| 2\. Send 25 short trips a weekday (15 on Saturdays) to taxi                                  | \$47,000      | \$47,000      | Cahaba, with JVTA consent |
| 3\. Run five vans on Sunday instead of six                                                   | \$11,000      | \$11,000      | Cahaba                    |
| 4\. Retire the eight oldest vehicles                                                         | \$91,000      | \$91,000      | JVTA                      |
| **What we can do without changing the service**                                              | **\$196,000** | **\$231,000** |                           |
| Decision A. End trips outside the area federal law requires, sparing current dialysis riders | \$165,000     | \$166,000     | Board, after a hearing    |
| **Total with Decision A**                                                                    | **\$361,000** | **\$397,000** |                           |
| Short of \$500,000                                                                           | \$139,000     | \$103,000     |                           |

Rounded to the nearest \$1,000. FY27 is lower because of hiring and start-up. The full-year total could move about \$68,000 either way, the value of one weekday run.

##### What we need from the Committee

1.  **Accept the corrected results.** We will reissue the January–March report by May 29 and restate October–December by June 30. Those months used the same method, so expect a further amount of up to about \$27,000.

2.  **Build items 1 to 4 into the FY27 budget,** which is due August 31. JVTA staff would need to approve the added taxi trips and give notice on the eight vehicles by July 1.

3.  **Decide whether Decision A goes to a public hearing.** It would end trips for about 217 riders, 64 of them entirely. To count for all of FY27 it must be adopted and signed by August 5; after that it waits until April 2027 and FY27 gets about \$82,000 from it.

4.  **Choose the pace on reliability.** The plan improves on-time performance to about 86 or 87 percent. It does not reach 92. Adding vans back costs about \$68,000 a year for each weekday run.

#### 1. January through March against the contract

| **Measure**                             | **Goal**        | **We reported** | **Contract definition** | **Goal met?** |
|-----------------------------------------|-----------------|-----------------|-------------------------|---------------|
| On-time performance                     | 92.0% or better | 95.2%           | 83.9%                   | No            |
| Missed trips                            | 0.75% or less   | 0.34%           | 2.79%                   | No            |
| Capacity denials                        | Zero            | 0               | 786                     | No            |
| Trips per revenue hour                  | 1.80 or better  | 1.68            | 1.68                    | No            |
| Operating cost per trip                 | \$55.00 or less | \$59.64         | \$59.64                 | No            |
| Rider no-shows                          | 4.0% or less    | 5.47%           | 3.02%                   | **Yes**       |
| Average call hold time                  | 2:00 or less    | 2:27            | 2:27                    | No            |
| Valid complaints per 1,000 trips        | 2.0 or fewer    | 4.3             | 4.3                     | No            |
| Preventable accidents per 100,000 miles | 1.20 or fewer   | 1.05            | 1.05                    | **Yes**       |
| Miles between road calls                | 12,000 or more  | 15,890          | 15,890                  | **Yes**       |

**On time.** When a van fell behind, dispatch changed the pickup time on the driver’s list to one the driver could make. The month-end report then measured against the changed time. One completed trip in eight had its time changed. The contract measures against the time agreed with the rider, and counts a missed trip as late.

**Missed trips and no-shows.** Of 1,201 no-shows we recorded, 492 were pickups where the van came after the rider’s 30-minute window had closed, and 46 were ones where the driver left too soon. Federal guidance counts both as our missed trips. Riders themselves are within the no-show goal.

**Denials.** Federal rules require a pickup offer within one hour of the time asked. We offered times further off than that and recorded them as rider refusals. 387 trips were lost that way, counting return trips. Riders accepted another 399 at times more than an hour off, and federal guidance counts those as denials too.

##### What it means for the money

|                                     | **January** | **February** | **March**   | **Quarter**  |
|-------------------------------------|-------------|--------------|-------------|--------------|
| On time, contract definition        | 83.7%       | 84.1%        | 84.0%       | 83.9%        |
| Missed trips, contract definition   | 2.80%       | 2.76%        | 2.82%       | 2.79%        |
| Incentive we billed                 | \$2,500     | \$2,500      | \$2,500     | \$7,500      |
| On-time deduction (below 85%)       | –\$5,000    | –\$5,000     | –\$5,000    | –\$15,000    |
| Missed-trip deduction (above 1.50%) | –\$1,500    | –\$1,500     | –\$1,500    | –\$4,500     |
| **Owed to JVTA**                    | **\$9,000** | **\$9,000**  | **\$9,000** | **\$27,000** |

The result does not turn on close calls. The best month was 84.1 percent, and giving us every disputed no-show leaves the quarter at 84.1 percent. Only a record that riders had agreed to each changed time would alter it, and we have none. This section is our written notice of the error under Exhibit B.5.

**What changes now.** From May 22 the driver’s list shows the time promised to the rider, and a new estimate goes in a separate field. A supervisor reviews every no-show against the van’s GPS record the next day. Reservations offers a time within the hour or logs a denial. I signed the April report and should have caught this.

#### 2. Why a trip costs more

| **Cost per trip, October–March** | **Per trip** | **What happened**                                                                           |
|----------------------------------|--------------|---------------------------------------------------------------------------------------------|
| **Last year**                    | **\$52.14**  |                                                                                             |
| One-time costs                   | +2.02        | \$46,200 for the new scheduling system, a \$25,000 insurance deductible, an \$11,650 engine |
| Fewer trips                      | +1.93        | Trips fell 3.6 percent. Most of our costs did not fall with them                            |
| Driver pay                       | +1.67        | More hours (\$0.68), more of them at overtime (\$0.54), a 3 percent raise (\$0.45)          |
| Vehicle insurance                | +0.53        | Premium up 19 percent                                                                       |
| Taxi                             | +0.40        | 922 trips, up from 379                                                                      |
| Everything else                  | +1.80        | Other staff pay, health insurance, payroll taxes, fuel, other repairs                       |
| **This year**                    | **\$60.49**  | **\$58.47 without the one-time costs**                                                      |

The part we can manage is the match between vans and riders. Each van hour carried 1.85 trips last year and 1.69 this year. Overtime more than doubled, but it adds only about 54 cents a trip by itself, because someone has to drive those hours at some rate. The larger problem is that many of the hours are at the wrong time of day.

**Budget notice.** At this pace FY26 will end near \$4.89 million, about \$261,000 or 5.7% over budget. The contract requires us to say so when we expect to be more than 3 percent over. This is that notice.

#### 3. The plan

Driver shifts have barely changed since 2019. At 8:15 on an average weekday morning about 24 riders are due to be on board and 10 vans are in service. At 12:15 there are about 20 vans for 15 riders. Between 7 and 9 a.m. one pickup in three is late. The plan moves vans to the hours people ride. All savings stay with JVTA; our fee does not change.

(picture: Line chart of an average weekday. Riders peak near 8 a.m. and 4 p.m.; vans in service today peak at noon; the plan moves vans to the two peaks.)

Average weekday, January–March 2026, by half hour, with denied trips added back. One van can carry several riders. Under the plan about 25 of these trips a day move to taxi at the two peaks.

| **Item**                                                                                                               | **Full year** | **What it does to riders and goals**                                                                                                                                                           | **What has to happen, by when**                                                                                                                                                                                                    |
|------------------------------------------------------------------------------------------------------------------------|---------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **1. Re-cut weekday runs.** 25 full-day shifts become 22, four of them split around midday, plus four part-time shifts | \$81,000      | More vans at 8 and 4, fewer at noon. Weekday van on-time rises from about 84 to 88 percent. Overtime falls by more than half once items 1 to 3 are in                                          | Start hiring part-timers in June (\$25,000). Post shifts by September 4; they start October 4. Allowed by the labor agreement. No layoffs: the five vacancies stay open and the roster drifts from 28 to about 25 as drivers leave |
| **2. Taxi for short trips.** Riders who can use a sedan, shortest trips first, at the two peaks                        | \$47,000      | About 7,200 trips a year at \$13.21 each. Two more weekday shifts come off with on-time held. Riders get a cab, not a van. Cabs are on time 79 percent now, so we will hold them to a standard | JVTA consent and cab company commitment by August 1. Stays under the 40-trip daily ceiling. Starts October 4                                                                                                                       |
| **3. Sunday.** Six vans to five, with new start times                                                                  | \$11,000      | Sunday on-time slips from about 91 to 89 percent. No hours or trips cut                                                                                                                        | Same October 4 shift change                                                                                                                                                                                                        |
| **4. Fleet.** 36 vehicles to 28                                                                                        | \$91,000      | None. The eight oldest run 7% of the miles and cause 15 of 24 road calls. The plan has at most 21 vans out at once (23 without the taxi trips), so at least five spares                        | JVTA notice by July 1, 30 days ahead. JVTA handles disposal and confirms no federal interest remains                                                                                                                               |

**What it does to the goals.** All service together, on-time performance should go from 84 percent to about 86 or 87, give or take two points. That is still short of 92 and would still draw the smaller \$2,500 monthly deduction. Trips per van hour rise from 1.68 to between 1.7 and 1.8, against a goal of 1.80. Cost per trip in FY27 falls from about \$58.61 to about \$55.87, against this year’s goal of \$55.00. The plan also makes room for the trips we are now losing to denials.

**What 92 percent would take.** Keeping all 25 shifts, re-timed, with the part-timers and taxis gets us to about 89%. It costs about \$336,000 a year more than the plan, which is more than the plan saves. The rest has to come from better dispatching and from asking the day programs, about a fifth of our trips, to stagger their start times. If on-time is below 85 percent in both November and December, I will put one shift back and tell you.

#### 4. What the Board would have to decide to go further

**Decision A: the service area.** Federal law requires this service within three-quarters of a mile of a regular bus route, while that route is running. Express commuter routes do not count. Since 2009 the Board has chosen to serve all of Jefferson County. From January through March we carried 1,720 trips with an end outside the required area, about twice as long as the rest. In the same quarter we turned away 337 trips the law does require.

Ending those trips, except for a handful of current dialysis riders, saves about \$166,000 a year and holds on-time performance where the plan puts it. The cost falls on people: about 217 riders and 5,400 trips a year, 1,800 of them medical. 40% of the trips are by people using wheelchairs, and 64 of the riders made no other kind of trip. Bessemer and Center Point have the most. The Board would amend Resolution 2009-14 and Exhibit A after a hearing. A higher fare for these trips is also lawful, but each extra \$1 raises at most about \$5,400 a year; matching the savings would take a fare near \$34.

| **Other steps toward \$500,000**                         | **Full year** | **My advice**                                                                                                                                     |
|----------------------------------------------------------|---------------|---------------------------------------------------------------------------------------------------------------------------------------------------|
| Take two more weekday shifts off                         | \$134,000     | **No.** Reaches the target, but on-time falls back to about 85%, at the edge of the \$5,000 deduction and a federal compliance risk               |
| End evening and Sunday service where buses no longer run | \$15,000      | **No.** It is lawful since the January bus change, but 191 riders, many going to church or home from work, would lose trips for very little money |
| Drop the dialysis exemption                              | \$11,000      | **No.** Same reason, higher stakes                                                                                                                |

#### 5. Chair Moore’s five proposals

His trip and hour counts are right. The dollar values are too high because they use average cost. Taking one trip off a van saves nothing until a whole shift comes off, and then it saves about \$28 a trip, not \$60.49. Dispatch, the shop, the building and most insurance stay. Federal rules bar the first two outright and the fifth as drawn.

| **Proposal**                                             | **Answer** | **His figure**  | **Really worth**    | **Why**                                                                                                                                                                                                                                                                                                                                                        |
|----------------------------------------------------------|------------|-----------------|---------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1\. Cap weekdays at 270 trips, standby list for the rest | No         | \$399,000       | \$0                 | Federal rules bar trip caps and waiting lists for required trips. If lawful it would save about \$152,000. About 27 weekday trips a day are not federally required, and those are what Decision A addresses                                                                                                                                                    |
| 2\. Stop at 7 p.m. on weekdays                           | No         | \$255,000       | \$0                 | We must run while the buses run. All local routes run to 9 and Routes 1, 5 and 14 to 11. If lawful it would save about \$97,000. After 9 p.m. we carry about four riders a night. One is a required trip, so a lift van and a backup stay out either way                                                                                                       |
| 3\. Send 10,000 trips a year to taxi                     | Part       | \$314,500       | \$47,000            | The average cab trip costs \$29.04, slightly more than the \$28.19 a van trip saves. It pays only for short trips at the peaks: 7,200 a year, not 10,000. A third of trips need a lift, and the cab fleet has none                                                                                                                                             |
| 4\. No more overtime; hire five drivers                  | Part       | \$250,000       | About \$0 by hiring | Overtime costs \$298,000 a year with taxes. Five drivers cost \$272,000 plus \$31,000 to hire and train. At best that is even in year one and about \$26,000 a year after. Needing fewer hours is the better fix: items 1 to 3 take overtime from 8,300 hours a year to about 3,400                                                                            |
| 5\. Suspend riders after three no-shows                  | No         | \$145,000       | About \$3,000       | 538 of the 1,201 no-shows were ours. 136 riders have three or more on record, but only 73 do once ours are removed, and 9 of those miss more than a tenth of their trips. Federal rules allow suspension only for a pattern within the rider’s control. I will propose a policy based on each rider’s rate, with notice and appeal, once the records are clean |
| **Total**                                                |            | **\$1,363,500** | **About \$50,000**  | **The rest of what he is after is in item 1 and Decision A**                                                                                                                                                                                                                                                                                                   |

#### 6. Dates and assumptions

| **By**      | **Who**      | **What**                                                                                                |
|-------------|--------------|---------------------------------------------------------------------------------------------------------|
| May 22      | Cahaba       | Stop changing promised pickup times; start daily no-show review; log denials as denials                 |
| May 29      | Cahaba       | Reissue January–March report; \$27,000 credit on the next invoice. October–December restated by June 30 |
| June        | Cahaba, JVTA | Begin hiring part-time drivers. If the Committee agrees, JVTA schedules the hearing on Decision A       |
| July 1      | JVTA         | Notice to retire eight vehicles. Each month sooner saves about \$5,000 in insurance                     |
| August 1    | JVTA         | Written consent to the added taxi trips                                                                 |
| August 5    | Board        | Last day to adopt and sign Decision A for October. The contract allows us at least 60 days              |
| August 31   | JVTA, Cahaba | FY27 budget agreed                                                                                      |
| September 4 | Cahaba       | Post new shifts, 30 days ahead as the labor agreement requires                                          |
| October 4   | Cahaba       | New shifts and taxi trips start. Next chance after this is April 4, 2027                                |

- **Pace.** First half of FY26 without \$83,000 of one-time costs, doubled, plus the 3 percent contract raise for drivers and 3 percent on everything else. The one-time costs dropping out are not counted as savings.

- **On-time estimates** come from how late pickups ran at each ratio of riders to vans in January–March. Fitted on January and February, the method came within half a point of March. It has not been tested on new shifts.

- **Run savings** take overtime out first, down to last year’s share of hours, then positions as drivers leave. Eleven left in the last twelve months. Four part-timers need at least 27 authorized full-time positions on the books. Part-time hiring is the main risk: the school district pays \$21 an hour and our second-year rate will be \$19.67.

- **Trip-level results** use January–March only, and the required area uses straight-line distances and the bus network in effect since January 11. JVTA planning staff should confirm the map, and JVTA counsel our reading of the federal rules, before any hearing.
