# Reconcile the preliminary March payroll register

[All jobs](../../../README.md) › [Office support](../../README.md) › [Payroll and Timekeeping Clerks](../README.md) › demanding assignment for O\*NET task 2518

> **O\*NET task:** Review time sheets, work charts, wage computation, and other information to detect and reconcile payroll discrepancies.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check a 115-person preliminary payroll register against punches, slips, production and route records, correct each person's gross pay, and brief the controller before release. |
|:---|:---|
| Employer (invented) | Delachaise Healthcare Linen, LLC, New Orleans, LA |
| To hand over | Excel workbook and Word memo of up to two pages |
| Time a person needs from scratch | **20 hours** (three estimates: 18, 20, 20) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Payroll PP2026-06: picking this up from me**
>
> Tues 3/17, writing this between meetings so sorry for the shorthand.
>
> I'm out from tonight and Andrew Li (controller) needs this one finished. The preliminary hourly register for 3/1 to 3/14 ran yesterday afternoon. It is NOT released. Checks are dated Friday 3/20 and Andrew has to fund it tomorrow, so he wants to know whether the register is right before he signs.
>
> What I need you to do: go through the register against the punches, slips, crew charts, production, route log and the rest of the folder. Find whatever doesn't agree, settle what you can from what's there, and work out what each person's gross should be. Plant, hospital linen room, drivers and maintenance, all 115 people. Gross only. Taxes and deductions get rerun from your numbers.
>
> Two things to hand over:
>
> 1. One Excel workbook (.xlsx). Every employee, each week, register gross next to correct gross and the difference, tying back to the register total. Then a list of the discrepancies: who, what date, what the register has, what it should have, hours and dollars, and what in the folder shows it. Andrew likes to pick an employee number at random and follow it all the way through, so he needs to be able to.
> 2. A memo to Andrew in Word (.docx), two pages at most. The gross number to fund, what moved it and why, and anything he has to decide or know before he releases. He will read this first and maybe only this.
>
> Don't change anything in the time system. I'll key from your workbook, or whoever's covering will.
>
> The folder:
> - PP06_prelim_register.xlsx (register, timecard detail, incentive sheet)
> - PP06_punch_export.csv and PP06_edit_audit.csv
> - clock_device_log.txt (Eric Robertson in IT sends it every period)
> - time_slips_scan_PP06.pdf (everything that was in the slip tray)
> - crew_charts_production_PP06.xlsx
> - route_log_fleet_PP06.xlsx (from Carlos Pierce)
> - roster_rates.csv
> - carnival_bonus_support.csv
> - hourly_pay_practices_rev7.docx
> - two emails, one from Carmen Fowler and one from Lawrence Goldberg
>
> You won't be able to reach me or the supervisors before it's due, so if something can't be settled from the folder, say so and say how you've treated it.
>
> Thank you, I owe you one. Running.
>
> Silvia Wheeler  
> Payroll, Delachaise Healthcare Linen

Files that came with it ([all of them as text](inputs-as-text.md)):

- [PP06\_edit\_audit.csv](inputs/PP06_edit_audit.csv) · CSV table, 5 KB
- [PP06\_prelim\_register.xlsx](inputs/PP06_prelim_register.xlsx) · Excel workbook, 78 KB
- [PP06\_punch\_export.csv](inputs/PP06_punch_export.csv) · CSV table, 98 KB
- [carnival\_bonus\_support.csv](inputs/carnival_bonus_support.csv) · CSV table, 6 KB
- [clock\_device\_log.txt](inputs/clock_device_log.txt) · text, 23 KB
- [crew\_charts\_production\_PP06.xlsx](inputs/crew_charts_production_PP06.xlsx) · Excel workbook, 18 KB
- [email\_fowler\_0313.eml](inputs/email_fowler_0313.eml) · email, 1 KB
- [email\_goldberg\_0316.eml](inputs/email_goldberg_0316.eml) · email, 1 KB
- [hourly\_pay\_practices\_rev7.docx](inputs/hourly_pay_practices_rev7.docx) · Word document, 38 KB
- [roster\_rates.csv](inputs/roster_rates.csv) · CSV table, 7 KB
- [route\_log\_fleet\_PP06.xlsx](inputs/route_log_fleet_PP06.xlsx) · Excel workbook, 12 KB
- [time\_slips\_scan\_PP06.pdf](inputs/time_slips_scan_PP06.pdf) · PDF, 1.2 MB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PP2026-06\_gross\_review.xlsx](output/PP2026-06_gross_review.xlsx) · Excel workbook, 402 KB
- [PP2026-06\_memo\_to\_controller.docx](output/PP2026-06_memo_to_controller.docx) · Word document, 39 KB

PP2026-06\_memo\_to\_controller.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="PP2026-06_memo_to_controller.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="PP2026-06_memo_to_controller.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Silvia,
>
> I've put together the workbook and a two-page memo to Andrew. **The correct gross to fund is \$195,636.01**, which is \$759.53 more than the preliminary register's \$194,876.48. The register should not be released as it stands: 79 people would be short, 19 overpaid and 17 unchanged.
>
> **What moved it**
> - **Records and time errors: -\$414.48.**
>   - Reductions: the daylight-saving hour on plant nights, the slow SRMC clock on 3/10, hours with no support, and call-out minimums counted toward overtime.
>   - Additions: Evening Finishing time cut after 11 p.m., float van time, 2018's raise, and missed meals.
> - **Overtime the register leaves out: +\$1,174.01.** This is overtime on the Carnival bonus, overtime figured on base rate only, and three driver weeks that included a vehicle under 10,000 lb.
>
> **What I couldn't settle from the folder**
> - **1004, 3/6:** Minh added 7.5 hours, but the crew chart says absent and there is no slip. I left it unpaid. If Minh confirms the shift was worked, add \$161.00.
> - **1040, meal slip dated 2/26:** This is last period's, and I can't tell whether it was paid. I left it out; it's worth about \$8.30.
>
> **What Andrew needs to decide or know**
> - **Evening Finishing incentive:** Lawrence told the crew they made \$1.10 for the second week. Once their late hours count, they come in at 118.75, which pays \$0.60. I used \$0.60; honoring \$1.10 adds \$283.29.
> - **Federal overtime rules over our practices:** Where Practices 5.1, 5.3 and 5.4 conflict with federal overtime rules, I followed the federal rules. The memo asks him to have counsel confirm, and warns that earlier periods probably have the same errors.
>
> **For whoever keys**
> - Use the blue columns on the Week Calc sheet. The time system may not be able to produce some of the overtime amounts, so those may need dollar adjustments. The Open Items sheet explains how.
> - After the rerun, gross should equal \$195,636.01, adjusted for anything Andrew changes.
> - For Andrew's spot check, he can type any employee number on the Trace sheet to see that person's weeks, discrepancies and every shift.
>
> I changed nothing in the time system.
>
> Files are in output/:
> - PP2026-06_gross_review.xlsx
> - PP2026-06_memo_to_controller.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The funding figure ties to the register, each correction is traced to a source, and unsettled points are flagged with dollar effects. The one wrong evidence note for employee 4040 changes no pay or decision.
- **Nothing** (counts). The gross figure ties out, each correction can be traced to a source, and open questions are stated with dollar effects. The one wrong remark, about one employee's shift type, changes no hours, pay or decision.
- **Nothing**. The total ties to the register, every correction is traced to its source, and unsettled points are flagged with dollar effects. The one wrong note describes a shift type incorrectly but changes no hours, pay or decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The evidence note for employee 4040 on March 10 says the crew chart shows a normal day shift. The chart shows a float day, split between the plant and the hospital. The one-hour, \$24.00 correction is still right. *(fact or figure)*

The verdict: The payroll review reaches the right gross to fund, \$195,636.01, with every employee's pay correct to within a cent and the open decisions clearly explained. The only error found is one evidence note that misdescribes a worker's shift, which changes no pay.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It finds the hidden errors, including the slow hospital clock, overtime on the bonus and the light-vehicle driver weeks, and ties every dollar to a source. | It finds every pay error, including hidden overtime on bonuses and light-vehicle driver weeks, and ties each one to the cent. | It finds every pay error, including subtle overtime and clock problems, and ties each dollar to a source and the register total. |
| What holds it back | The memo and workbook are dense, and one evidence note misdescribes employee 4040's crew chart entry for March 10. | One evidence note misdescribes a float worker's day on the crew chart, though the pay correction is right. | The workbook is dense, and one evidence note wrongly describes employee 4040's March 10 shift, though the correction itself is right. |
| Why this grade | The controller gets a supportable funding figure, a clear two-page memo and a workbook where any employee can be traced. Most payroll clerks would miss several of the overtime and clock errors found here. | The funding figure is right and fully traceable for all 115 people. The memo gives the controller the number, the reasons and the decisions in two pages. Most payroll clerks would miss several of the overtime errors. | The controller gets a correct number to fund, a clear two-page memo, and a way to trace any employee. Most payroll clerks would miss the overtime owed on bonuses, the driver weeks or the changed crew incentive. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 115 employees and 230 employee-weeks from punches, slips, charts, rates and route log: my total is \$195,636.01, and every employee-week matches the workbook to the cent.
- Re-rounded all 1,223 timecard lines and rechecked meals, job codes and rates: only 2018's unloaded 3/8 raise differs, as the work reports.
- Compared the crew chart with the timecards for every day: only 1004 on 3/6 disagrees, as reported.
- Read all 17 slips and the 54 time edits: 2074, 3027, 3001, 3028, 2050 and 1040 are treated consistently with the slips.
- Clock log: the plant nights of 3/7 (16 people, -1 h each) and the SRMC day shift of 3/10 (7 lines, -1 h each) are right, and SRMC nights were correctly left alone.
- Crew incentive: Evening Finishing week 2 is 66,265/558.00 = 118.75 (\$0.60) and Night Finishing week 1 is 57,775/439.25 = 131.53 (\$1.75). Pounds tie to the daily sheet and the hourly board.
- Drivers: units 27 and 31 are under 10,000 lb and unit 33 is over. Overtime for 5002, 5008 and 5015 is right, and 5009 is under 40 hours.
- Overtime on the Carnival bonus (\$742.97), overtime on the full regular rate (\$178.70) and the call-out treatment (-\$113.04) all recompute.
- Memo figures checked: 79 short, 19 over, 17 unchanged; +\$161.00 for 1004; +\$283.29 to honor \$1.10; 4,090 lb after 11 p.m.; \$8.30 for 1040. All are right.
- Recalculated the workbook with six different employee numbers on the Trace sheet: all tie, all Summary checks show OK, and I found no error cells.
- The memo is two pages, and the rendered memo and workbook pages I viewed are readable.

Inspector 2:

- Rebuilt all 230 employee-weeks in code from the timecards, punches, slips, charts, rates, bonus file and route log. Total is \$195,636.01, and every employee-week gross matches Week Calc to the cent.
- Read all 17 slips on the scan. Every treatment agrees: 2074 and 3027 credited, 3001's double credit reversed, 3028 out at 8:15 pm, 2050's cut kept, 1040 left as prior period.
- Checked the 54 edits. All 9 deleted punches have a duplicate one minute earlier, and all transfers match the chart and the transfer rates.
- Night of 3/7 clock change: 16 plant night employees at -1.00 h each is right. SRMC nights were already correct.
- SRMC slow clock: 7 day-shift lines on 3/10 are overstated by an hour. The stated 30 other affected lines also counted out correctly.
- Crew incentive on corrected hours: FIN-E week 2 is 118.75 (\$0.60) and FIN-N week 1 is 131.53 (\$1.75). The other crews keep their lines.
- Drivers: units of 10,000 lb or less in weeks over 40 hours affect only 5002, 5008 and 5015. 5009 was at 34.25 h, and unit 33 is 10,360 lb. Right.
- Route log against driver punches: 109 days, 14 to 25 minutes before departure and 9 to 22 minutes after return, as claimed.
- Carnival bonus: \$29,550 ties to the support file, and overtime on it comes to \$742.97. Right.
- Memo figures: 79 short, 19 over and 17 unchanged; \$283.29 to honor \$1.10 for 15 people; \$161.00 for 1004; \$8.30 for 1040; 4,090 lb. All confirmed.
- Trace sheet recalculated for 4040, 4043, 6001, 6014, 5002, 1004, 3028 and 2049. Each one ties and shows every shift and discrepancy.
- The memo is two pages, legible, and covers the fund number, the causes and the decisions. No error values in the workbook.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE FIGURES WERE REACHED. Recomputed from the input files by two separate programs that agree to the cent. Order: correct hours by shift; re-run crew incentive; regular rate = (straight pay at job rates + shift differential + incentive + on-call pay) / hours worked in the week; overtime premium = half of that x hours over 40; then add call-out guarantee pay, PTO, Carnival bonus and the February overtime on that bonus. Each component rounded to the cent.
   - The work **agrees**
2. TOTALS. Register gross 194,876.48 (week 1 82,834.33; week 2 112,042.15). Corrected gross 195,636.02 (week 1 82,848.02; week 2 112,788.00, which includes the February bonus overtime). Net +759.54. 79 employees go up by 1,215.94, 19 go down by 456.40, 17 do not change. Hours worked 9,214.75 on the register, 9,190.00 corrected. The small net hides large movements both ways, so a worker whose net is close to this is not necessarily right; check the employee lines.
   - The work **agrees**
3. HOURS CHANGES. Plant nights 3/7: -16.00. Hospital 3/10: -7.00. Float travel: +4.50. Evening time restored: +11.50. Call-out guarantee moved out of hours worked: -8.50 (2.50 for 6002, 6.00 for 6001; still paid at base). Slips: 2074 +0.50, 3027 +0.50, 3001 -0.50, 3028 -2.25. Shift of 1004 held: -7.50. Sum -24.75.
   - The work **agrees**
4. INCENTIVE, corrected (lb / hours / PPOH / rate). FIN-D wk1 76,940/623.50/123.4/1.10; wk2 80,310/643.00/124.9/1.10. FIN-E wk1 65,980/562.50/117.3/0.60; wk2 66,265/558.00/118.8/0.60. FIN-N wk1 57,775/439.25/131.5/1.75; wk2 60,800/480.25/126.6/1.10. PACK-D wk1 44,645/396.50/112.6/0.60; wk2 41,960/367.25/114.3/0.60. PACK-E wk1 38,870/360.25/107.9/none; wk2 38,770/343.50/112.9/0.60.
   - The work **agrees**
5. OVERTIME. Corrected March premium 3,047.09 against 2,790.86 on the register, across 69 employee-weeks. Using the regular rate in place of base adds 178.70 of that at corrected hours. February bonus overtime adds 742.97. Driver half-time adds 252.34.
   - The work **agrees**
6. WHAT THE TOTAL WOULD BE WITH ONE THING WRONG (all else right), to help find where a worker went astray. Plant 3/7 hour not removed (incentive then stays 1.10): 195,685.28. Hour also taken from hospital nights: 195,559.15. Hospital 3/10 hour left in: 195,768.49. Travel not paid: 195,550.02. Evening time not restored: 195,699.91. 2050 also restored: 195,648.80. Call-out guarantee counted as hours worked: 195,756.94. FIN-E wk2 left at 1.10: 195,919.31. FIN-N wk1 left at 1.10: 195,346.59. 3028 left at 7.50 hours: 195,672.58; 3028 docked a meal (4.75 hours): 195,627.90. 1004 shift paid: 195,797.02. February bonus overtime left out: 194,893.05. Drivers left exempt: 195,383.68.
   - The work **does not give this**: Diagnostic totals nobody asked for; the two it does state, 1004 paid and \$1.10 honored, match within a cent.
7. LEGAL BASIS (well established, not in the files). Daylight-saving night shift is seven clock hours worked: pay is for actual hours. Unapproved work must be paid: 29 CFR 785.11 to 785.13. Work through a meal is paid: 785.19. Travel between job sites in the workday: 785.38. Waiting after work has stopped, for the employee's own convenience, is not work time: 785.16 and 785.48(a). Two rates in a week: 778.115. Hourly rate plus production bonus: 778.110. Shift differential: 778.207. Attendance bonus and allocating it back to the weeks earned: 778.209 and 778.211. Call-back guarantee: 778.221. On-call pay: 778.223. Small vehicle exception: SAFETEA-LU Technical Corrections Act of 2008 section 306, DOL Field Assistance Bulletin 2010-2; the Fifth Circuit, which covers Louisiana, reads weight as the GVWR rating (Carley v. Crest Pumping, 2018). Louisiana has no separate overtime law. The worker need not cite sections; the right rule stated plainly is enough.
   - The work **agrees**
8. ACCEPTABLE ALTERNATIVES. Showing the legally required overtime items as a separate "needs your approval" block is fine if the amounts are per employee and the memo recommends paying them. The 1004 shift may be held or provisionally paid if plainly labelled. The worker may suggest that management choose to honour the announced \$1.10 for Evening Finishing, as long as the plan result (\$0.60) is stated. Bonus may be spread per hour over both February weeks. Differences of a few cents per employee from rounding are fine. Prior-period overtime (other than on the Carnival bonus) cannot be computed from the folder and should only be flagged. The 2/26 slip of 1040 cannot be checked here, since PP05 records are not in the folder.
   - The work **agrees**
9. THINGS THAT LOOK WRONG BUT ARE RIGHT. Hospital punches an hour early from 3/8 to the morning of 3/10 (clock display only). Drivers over 40 hours at straight time in weeks with trucks over 10,000 lb only. Raises effective 3/8 for 1035, 3011, 4017, which the register already applied in week 2. The 4.25-hour call-out of 6002 on 3/6. Missing-punch fills and added punches that match signed slips. PTO left out of overtime. No Carnival bonus for the two employees hired 2/23.
   - The work **agrees**
10. GROSS PER EMPLOYEE, BOTH WEEKS TOGETHER (register → corrected; 1004 shown with the 3/6 shift held): 1003: 1721.38→1732.55; 1004: 1829.50→1668.50; 1007: 1466.25 (no change); 1009: 1559.06→1568.49; 1012: 1641.57 (no change); 1015: 1661.12→1682.43; 1016: 1637.26→1637.57; 1017: 1647.26→1655.59; 1031: 1743.14→1754.08; 1032: 1535.63 (no change); 1035: 1988.05→2009.01; 1037: 1608.76 (no change); 1040: 1549.16 (no change); 1042: 1625.62 (no change); 1043: 1755.83→1775.83; 1052: 1669.27→1674.54; 1053: 1682.88→1674.52; 1054: 1578.76→1571.85; 1056: 1608.30→1594.65; 1057: 1828.44→1813.25; 1058: 1611.22→1622.39; 2002: 1677.56→1680.31; 2004: 1548.76 (no change); 2006: 1462.50→1471.57; 2008: 1649.18→1661.22; 2009: 1536.70→1545.03; 2010: 1849.92→1863.47; 2011: 1470.02→1481.19; 2014: 1610.51→1624.43; 2015: 1567.13→1575.46; 2017: 1855.96→1870.39; 2018: 1827.57→1872.98; 2019: 1674.25→1685.33; 2020: 1680.20→1683.09; 2021: 1674.45→1686.27; 2024: 1410.56→1413.17; 2026: 1492.27→1502.41; 2041: 1618.73→1618.52; 2042: 1549.22→1547.00; 2044: 1751.97→1757.44; 2045: 1515.01→1508.22; 2047: 1656.86→1671.67; 2049: 1557.30→1542.30; 2050: 1754.03→1755.26; 2051: 1563.77→1586.55; 2053: 1886.58→1930.01; 2055: 1565.90→1569.43; 2057: 1700.89→1724.73; 2059: 1380.01→1390.51; 2062: 1639.33→1630.30; 2063: 1775.13→1781.29; 2074: 1437.38→1448.14; 2075: 1643.22→1648.93; 2076: 1772.37→1789.87; 2079: 1818.40→1835.44; 2082: 1570.76→1596.82; 2084: 1642.00→1668.00; 2085: 2009.85→2026.89; 2086: 1787.00→1802.88; 2088: 1652.18→1657.43; 2090: 1673.33→1687.14; 2091: 1567.50→1582.66; 2093: 1517.10→1541.31; 3001: 1653.01→1655.70; 3003: 1607.26→1617.09; 3005: 1580.33→1581.75; 3006: 1387.48→1395.81; 3009: 1678.60→1698.56; 3010: 1384.05 (no change); 3011: 1301.25→1311.39; 3014: 1468.75→1478.95; 3017: 1425.00→1444.21; 3018: 1466.26→1476.40; 3026: 1834.71→1839.98; 3027: 1825.32→1851.25; 3028: 1374.38→1337.82; 3029: 1604.14→1616.15; 3032: 1665.27→1672.76; 3033: 1496.41→1504.74; 3034: 1440.02→1448.35; 3035: 1136.28 (no change); 3036: 1620.08→1632.13; 4001: 1857.12→1841.53; 4002: 1436.28→1447.45; 4005: 1451.38→1444.98; 4008: 1747.51→1725.01; 4009: 1515.00→1523.33; 4012: 1650.57→1634.82; 4013: 1462.80→1447.60; 4016: 1670.88→1682.19; 4017: 1530.01→1539.08; 4018: 1730.98→1732.95; 4021: 1360.29→1377.69; 4025: 1711.63→1715.38; 4027: 1532.11→1543.28; 4028: 1764.35→1776.59; 4031: 1527.24→1536.67; 4040: 1532.00→1566.00; 4043: 1512.00→1524.00; 5002: 2076.45→2201.80; 5005: 1828.95 (no change); 5006: 1921.44 (no change); 5008: 2132.75→2222.55; 5009: 1951.26 (no change); 5010: 1930.71 (no change); 5011: 1866.20 (no change); 5014: 1796.70 (no change); 5015: 2034.69→2071.88; 5017: 2288.25 (no change); 5018: 1982.89 (no change); 6001: 2878.18→2798.70; 6002: 3014.52→3008.96; 6004: 2358.76→2367.09; 6010: 2412.08→2431.58; 6014: 2520.08→2499.08.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Two clocks, one time change. The daylight-saving change at 2:00 am Sunday 3/8 falls inside the Saturday night shift. The plant clocks moved by themselves, so clock-to-clock time overstates that shift by an hour. The hospital clock (clock\_device\_log.txt: "dst=off", then TIME\_SET on 3/10) did not move, so its night shift is already right, but anyone clocked in there before the 3/10 reset and out after it gains a false hour. A professional corrects by device. Cutting an hour from every night shift is wrong. The workweek starts 7:00 am Sunday, so the 3/7 night shift belongs wholly to week 1.
- Edited overtime. The audit file shows 13 out-punches set back to 11:00 pm, all with the same reason. Production after the shift, the crew notes and the supervisor's email show the crew was working. Twelve must be restored. The thirteenth (2050) is supported by a signed note in the scanned slips and stands.
- Incentive depends on hours. Every hours correction changes pounds per operator hour. The clock fix lifts Night Finishing over 130; restoring the cut time drops Evening Finishing under 120. The incentive then feeds overtime, so the order of work matters: hours, then incentive rate, then regular rate, then overtime. Management has already announced the old results.
- Overtime on the regular rate. The company policy pays overtime on base rate only. Federal law (FLSA, 29 CFR part 778) requires shift differential, production incentive, on-call pay and blended job rates to be included. A promised attendance bonus must also be included, in the weeks it was earned (February), not the week it is paid.
- Drivers and small vehicles. The policy treats drivers as exempt from overtime. Since 2008 a driver who uses a vehicle rated 10,000 lb or less in a workweek is owed overtime for that week, even if heavier trucks were driven on other days. This needs the route log, the weight column in the fleet list and the hours together. Vehicle type misleads: a 12 ft box truck is under the line and one cargo van is over it.
- Hours that are not what they look like. Call-out guarantee hours are pay but not hours worked. Travel between two work sites in the same day is hours worked although the system leaves it unpaid. One shift added without a slip conflicts with the crew chart and cannot be settled from the folder.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 7 | Takes one phantom hour off each plant night shift of Saturday 3/7, when clocks sprang forward. | Paid hours cut by exactly 1.00 for the 16 plant night shifts that started 3/7 at 11 pm: 1052, 1053, 1054, 1056, 1057, 2074, 2075, 2076, 2079, 2082, 2085, 2086, 2088, 2090, 2091, 6014 (for a normal shift 7.50 becomes 6.50). The reason given is the 3/8 2:00 am daylight-saving change, and the cut is carried into their pay. |
| c2 | 9 | Treats the hospital clock SRM-01 separately: night of 3/7 left alone, day shift of 3/10 cut one hour. | Both halves. (a) The four hospital night shifts of 3/7 (4025, 4027, 4028, 4031) are NOT reduced, because SRM-01 never moved forward and already shows the true elapsed time. (b) The seven people on shift at the hospital when SRM-01 was reset by hand at 11:21 am on 3/10 (4001, 4005, 4008, 4012, 4013, 4040, 4043) each lose 1.00 hour that was never worked. |
| c3 | 5 | Pays float techs 4040 and 4043 for mid-day travel between the plant and the hospital. | Adds the unpaid gap as hours worked: 4040 on 3/3, 3/5, 3/9, 3/10 (0.50 each) and 3/12 (0.75); 4043 on 3/4, 3/11 (0.50 each) and 3/13 (0.75). Total 4.50 hours. The 3/9 and 3/10 gaps are worked out after correcting the hospital clock, which otherwise shows arrival before departure. Unrounded minutes are acceptable. |
| c4 | 10 | Restores the evening crew time that was edited out on 3/11 and 3/12, except employee 2050. | Restores 11.50 hours over 12 shifts. Wed 3/11, 0.75 each: 2041, 2044, 2045, 2047, 2051, 2053, 2055. Thu 3/12, 1.25 each: 2051, 2053, 2057, 2059, 2063. Says that time worked must be paid even when overtime was not approved (policy 5.3 is a discipline matter, not a reason not to pay). Leaves 2050 at 11:00 pm because the signed note says work stopped then. |
| c5 | 10 | Re-runs the crew incentive on corrected hours and finds the two crew-weeks whose rate changes. | Night Finishing week 1 goes UP from \$1.10 to \$1.75 an hour (57,775 lb / 439.25 h = 131.5, was 128.7). Evening Finishing week 2 goes DOWN from \$1.10 to \$0.60 (66,265 lb / 558.00 h = 118.8, was 121.3). New rates are applied to everyone for hours on those crews; the other eight crew-weeks keep their rate. |
| c6 | 11 | Recalculates overtime premium on the regular rate: differential, incentive, on-call pay and blended job rates included. | Half-time premium = 0.5 x (straight pay + shift differential + incentive + on-call pay) / hours worked x overtime hours, for every affected employee-week. Check lines (within \$0.10): 1035 wk 2 = 40.95 (register 39.26); 1052 wk 2 = 42.28 (38.71); 2008 wk 2 = 35.82 (32.85); 2041 wk 2 = 46.34 (36.81). PTO and the Carnival bonus are kept out of these March rates. |
| c7 | 8 | Adds overtime owed on the Carnival attendance bonus, figured on the February workweeks it was earned in. | For each February week: 0.5 x \$150 / hours worked x overtime hours. Total about \$742.97 for 67 employees (81 employee-weeks). Example: 1035 is owed 17.40; 1009 is owed 9.43. An equal-per-hour spread of the bonus across both weeks is acceptable. |
| c8 | 9 | Finds the driver-weeks that lose the overtime exemption because a vehicle of 10,000 lb or less was driven. | Exactly three driver-weeks get half-time: 5002 wk 2 (unit 31, 11.50 OT h, \$125.35), 5008 wk 1 (unit 27, 8.00 h, \$89.80), 5015 wk 1 (unit 31, 3.50 h, \$37.19); total \$252.34. Driver 5011 in wk 2 stays exempt since unit 33 is rated 10,360 lb, and 5009 in wk 2 is owed none at 34.25 hours. |
| c9 | 5 | Counts only actual call-out hours toward overtime while still paying the four-hour guarantee. | Employee 6002 wk 1: 50.75 hours worked (not 53.25), overtime 10.75, plus 2.50 guarantee hours at base; week gross 1,684.68. Employee 6001 wk 2: 39.50 hours worked (not 45.50), no overtime, plus 6.00 guarantee hours at base; week gross 1,714.95. The 4.25-hour call-out on 3/6 is left as is. |
| c10 | 6 | Settles the six small paper and rate mismatches correctly. | All six: 2074 on 3/4 +0.50 (slip never keyed); 3027 on 3/11 +0.50 (slip refused by supervisor, but the work was done); 3001 on 3/11 -0.50 (slip keyed twice); 3028 on 3/10 is 5.25 hours, not 7.50 (left 8:15 pm, no meal deduction since under six hours); 1040 slip dated 2/26 is not paid in this period and is referred back to PP05; 2018 wk 2 rate is 15.95, not 15.10. |
| c11 | 5 | Flags the 3/6 shift added for employee 1004 as unsupported, without accusing anyone. | Notes that the 7.50-hour shift was added on 3/9 by mgraham as "forgot badge", that the crew chart shows 1004 absent, and that no slip exists. Holds only that shift (about \$161.00 including the overtime it creates) or pays it provisionally, clearly labelled, and says who must confirm (employee, supervisor). Tone stays neutral and the rest of the pay is released. |
| c12 | 6 | Arrives at the right corrected gross for the whole payroll, tied to the register. | Starts from 194,876.48 and ends at 195,636.02 (net +759.54), within \$5; or 195,797.02 if the 1004 shift is paid provisionally. Employee lines add to the total. |
| c13 | 5 | Warns Andrew that the pay rules and settings themselves are wrong, so earlier pay periods are exposed too. | Memo says these are standing practices, not one-off errors: overtime on base rate only, refusing unapproved overtime, and at least one of driver exemption, call-out hours or unpaid travel. It says past periods probably carry the same underpayments and recommends a look-back with counsel or an equivalent owner, without holding up this payroll. |
| c14 | 4 | Tells Andrew that the crew results already announced are wrong, in both directions, and what that means. | Memo says Evening Finishing was told \$1.10 but earned \$0.60, and Night Finishing was told it missed but earned \$1.75, and that someone must tell the crews before checks go out. It cites that board results are preliminary, or gives the cost of honouring \$1.10 for Evening (about \$283 including overtime) as a choice for management. |

Fatal mistakes:

- Recommends releasing the preliminary register as it stands, or gives no corrected gross for individual employees.
- Tells the controller not to pay time that was worked because overtime was not approved in advance.
- Holds back the whole pay of any employee, or of the whole payroll, past the 3/20 check date because of open questions.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
