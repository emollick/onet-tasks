# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BI-4817\_UAT\_Test\_Results.xlsx

[Open the file](output/BI-4817_UAT_Test_Results.xlsx) · Excel workbook, 63 KB

**Sheet: Summary**

| UAT Test Results |   |
|---|---|
| Form BI-F-12 rev. 4 (see BI-STD-07) |   |
| Report | Terminal Service Scorecard |
| Requirements document | BRD-0263 v1.2 |
| Build tested | 1.0 RC2 |
| Report month tested | February 2026 |
| Ticket | BI-4817 |
| Tester | Kayla Esposito |
| Test dates | 03/10/2026 - 03/13/2026 |
| Test cases planned | 28 |
| Passed | 15 |
| Failed | 13 |
| Blocked | 0 |
| Not run | 0 |
| Open defects - Severity 1 | 0 |
| Open defects - Severity 2 | 5 |
| Open defects - Severity 3 | 1 |
| Open defects - Severity 4 | 0 |
| Exit criteria met? (Y/N) | N |
| Recommendation | Do not promote |
| Basis for recommendation | Five major defects are open, and the testing standard allows none. A sixth is minor. All 21 requirements were tested: 10 passed, 11 failed.<br>1. On-time % is too low on 15 of the 16 rows. Shipments held at the customer's request still count as late. The report shows the system at 94.6, down 0.7 … |
| Retest scope | Retest the corrected build on this same February data. March has no company holiday, so it cannot show that the transit-day error is fixed.<br>Must be retested, on every row they apply to:<br>- Terminal assignment and names: SCP-3, SCP-4<br>- Revenue per hundredweight, transit days, on-time %: … |
| Tester sign-off / date | Awaiting signature - Kayla Esposito |
| BI Manager sign-off / date |   |
| Business owner sign-off / date |   |

**Sheet: Traceability**

| Req ID | Requirement | Test case ID(s) | Result | Defect ID(s) |
|---|---|---|---|---|
| SCP-1 | Report month | TC-01, TC-02 | Pass |   |
| SCP-2 | Shipments left out | TC-03 | Pass |   |
| SCP-3 | Terminal assignment | TC-04, TC-05 | Fail | D-0263-04 |
| SCP-4 | Terminals shown | TC-06, TC-07 | Fail | D-0263-06 |
| MET-1 | Shipments delivered | TC-08 | Pass |   |
| MET-2 | Billed weight | TC-09 | Pass |   |
| MET-3 | Revenue | TC-10 | Pass |   |
| MET-4 | Revenue per cwt | TC-11 | Fail | D-0263-03 |
| MET-5 | Average transit days | TC-12 | Fail | D-0263-02 |
| MET-6 | On-time % | TC-13 | Fail | D-0263-01 |
| MET-7 | Claims filed | TC-14 | Fail | D-0263-04 |
| MET-8 | Claims dollars | TC-15 | Fail | D-0263-04 |
| MET-9 | Claims ratio | TC-16 | Fail | D-0263-04 |
| ROL-1 | Region and System rows | TC-17, TC-18, TC-19 | Fail | D-0263-01, D-0263-02, D-0263-03, D-0263-04 |
| STA-1 | Status | TC-20, TC-21 | Fail | D-0263-01, D-0263-05 |
| PRM-1 | Prior month on-time % | TC-22 | Pass |   |
| PRM-2 | Change | TC-23, TC-24 | Fail | D-0263-01 |
| LAY-1 | Header | TC-25 | Pass |   |
| LAY-2 | Row and column order | TC-26 | Pass |   |
| LAY-3 | Number formats | TC-27 | Pass |   |
| LAY-4 | Footnotes | TC-28 | Pass |   |

**Sheet: Test Cases**

| Test case ID | Req ID | Test objective | Method / steps | Rows tested | Expected result | Actual result | Result | Defect ID(s) | Evidence (tab / range) |
|---|---|---|---|---|---|---|---|---|---|
| TC-01 | SCP-1 | Shipments are placed in the month delivered | 1. Filter tms\_shipments: status DL, bill\_type not CMT, deliv\_dt 02/01-02/28/2026. 2. Translate dest\_term through Legacy\_Codes. 3. Count by terminal, region and System. 4. Compare with column D. | All 16 | 18,953 shipments, first delivered 02/02/2026 and last 02/27/2026 (no operating day falls on 02/01 or 02/28) | 18,953. All 16 rows equal, so January and March deliveries are out. | Pass |   | Ev1 Extract A17:C25; Ev5 Difference D7:D22 |
| TC-02 | SCP-1 | Claims are placed in the month filed | 1. Filter cargo\_claims: filed\_dt 02/01-02/28/2026, disp\_cd not WD or DU. 2. Keep claims whose resp\_term is a current code; legacy codes are tested in TC-05. 3. Count by row and compare with column M. | All 16 | 153 claims under current codes | 153. All 16 rows equal, so claims filed in January and March are out. | Pass |   | Ev1 Extract A28:C37; Ev6 Cause Tests A51:L67 |
| TC-03 | SCP-2 | Voided bills, undelivered bills and company material are left out | 1. From all rows with a February deliv\_dt (19,156), remove status VD (55), then bill\_type CMT (148). No other status has a delivery date. 2. Compare with column D; columns E and F confirm on pounds and dollars. | All 16 | 19,156 - 55 - 148 = 18,953 | 18,953. Shipments, pounds and revenue agree on all 16 rows. | Pass |   | Ev1 Extract A17:C25; Ev5 Difference D7:F22 |
| TC-04 | SCP-3 | Shipments billed to a legacy code are counted at the current terminal | 1. In the shipment set from TC-01, find dest\_term in GVL, MCN, SPA. 2. Add them to the current terminal. 3. Compare D, E and F. | All 16 | 87 SPA shipments (116,933 lb) counted in GSP: GSP 2,608. No February shipments carry GVL or MCN. | GSP 2,608. All 16 rows equal. | Pass |   | Ev2 Components Q7:Q22; Ev5 Difference D7:F22 |
| TC-05 | SCP-3 | Claims recorded under a legacy code are counted at the current terminal | 1. Filter cargo\_claims: filed\_dt 02/01-02/28/2026, disp\_cd not WD or DU. 2. Translate resp\_term through Legacy\_Codes. 3. Compare M and N. | All 16 | 6 SPA claims (\$1,180.51) counted in GSP: GSP 18, Carolinas West 51, System 159. No February claims carry GVL or MCN. | GSP 12, Carolinas West 45, System 153. The 6 SPA claims are missing. Other 13 rows agree. | Fail | D-0263-04 | Ev6 Cause Tests A51:L67; Ev8 Records A4:H11 |
| TC-06 | SCP-4 | All 12 active terminals appear once, with the right code and region | Compare A7:B22 with the Terminals reference table (status Active). | 12 terminal rows | 12 codes, once each, in the region shown in the table | 12 of 12 agree; none missing or repeated | Pass |   | Ev7 Layout D24:F39 |
| TC-07 | SCP-4 | Each terminal shows its scorecard name | Compare C7:C20 (terminal rows) with Terminals.scorecard\_name. | 12 terminal rows | Names as in the table; GSP is "Greenville-Spartanburg" | C10 shows "Greenville". Other 11 agree. | Fail | D-0263-06 | Ev7 Layout D40:F51 |
| TC-08 | MET-1 | Shipments delivered | Count the shipment set from TC-01 by row; compare with column D. Tolerance: exact. | All 16 | System 18,953; all rows in Ev3 column D | System 18,953. 16 of 16 agree. | Pass |   | Ev5 Difference D7:D22 |
| TC-09 | MET-2 | Billed weight | Sum wgt\_lb over the same set; compare with column E. Tolerance: exact. | All 16 | System 24,451,896 lb; all rows in Ev3 column E | System 24,451,896 lb. 16 of 16 agree. | Pass |   | Ev5 Difference E7:E22 |
| TC-10 | MET-3 | Revenue is linehaul plus fuel surcharge, without accessorials | Sum lh\_rev + fsc\_rev over the same set; compare with column F. Tolerance: \$1. | All 16 | System \$5,558,249; all rows in Ev3 column F | System \$5,558,249. 16 of 16 agree. The \$303,328 of accessorials is not included. | Pass |   | Ev5 Difference F7:F22 |
| TC-11 | MET-4 | Revenue per cwt | Divide revenue (TC-10) by pounds / 100 (TC-09) on each row; compare with column G. Tolerance: 0.01. | All 16 | Carolinas West 22.36, Carolinas East 23.23, Georgia-Tennessee 22.79, System 22.73; terminals in Ev3 column G | 24.36, 24.63, 25.90, 24.96. The 12 terminal rows agree. | Fail | D-0263-03 | Ev5 Difference G7:G22 |
| TC-12 | MET-5 | Average transit days in operating days | 1. For each shipment, count dates marked Y in Operating\_Calendar after pickup\_dt through deliv\_dt. 2. Average by row. 3. Compare with column H. Tolerance: 0.01. | All 16 | System 1.67; all rows in Ev3 column H | System 1.75. All 16 rows are high, by 0.08 to 0.11. | Fail | D-0263-02 | Ev5 Difference H7:H22 |
| TC-13 | MET-6 | On-time % without customer-controlled delays | 1. From the shipment set, remove delay\_cd AP, CC and CR. 2. Divide those with deliv\_dt on or before due\_dt by those left. 3. Compare with column I. Tolerance: 0.1. | All 16 | System 17,472 / 18,263 = 95.7; all rows in Ev3 column I | System 94.6. 15 of 16 rows are low, by 0.7 to 1.6. AVL agrees because it has no CR shipments. | Fail | D-0263-01 | Ev5 Difference I7:I22 |
| TC-14 | MET-7 | Claims filed, without withdrawn and duplicate | Count claims: filed\_dt 02/01-02/28/2026, disp\_cd not WD or DU, resp\_term translated. Compare with column M. Tolerance: exact. | All 16 | GSP 18, Carolinas West 51, System 159; other rows in Ev3 column M | 12, 45, 153. Other 13 rows agree. The 9 WD and 10 DU claims filed in February are correctly left out. | Fail | D-0263-04 | Ev5 Difference M7:M22 |
| TC-15 | MET-8 | Claims dollars | Sum claimed\_amt on the claims in TC-14; compare with column N. Tolerance: \$1. | All 16 | GSP \$4,272, Carolinas West \$13,565, System \$45,454; other rows in Ev3 column N | \$3,092, \$12,384, \$44,274. Other 13 rows agree. | Fail | D-0263-04 | Ev5 Difference N7:N22 |
| TC-16 | MET-9 | Claims ratio | Divide claims dollars (TC-15) by revenue (TC-10); compare with column O. Tolerance: 0.01. | All 16 | GSP 0.55, Carolinas West 0.60, System 0.82; other rows in Ev3 column O | 0.40, 0.54, 0.80. Other 13 rows agree. | Fail | D-0263-04 | Ev5 Difference O7:O22 |
| TC-17 | ROL-1 | Region and System shipments, pounds and revenue cover all records | Recalculate columns D, E and F for the whole region and company; compare. | 3 region rows, System | Ev3 rows 11, 16, 21 and 22 | 4 of 4 rows agree on all three figures | Pass |   | Ev5 Difference D7:F22 |
| TC-18 | ROL-1 | Region and System revenue per cwt is total revenue over total weight | 1. Divide region revenue by region cwt. 2. Compare with column G. 3. Where it differs, test against the simple average of the terminal values. | 3 region rows, System | 22.36, 23.23, 22.79, 22.73 | 24.36, 24.63, 25.90, 24.96. Each equals the simple average of the terminal values. | Fail | D-0263-03 | Ev6 Cause Tests A43:E47 |
| TC-19 | ROL-1 | Region and System transit days, on-time % and claims figures follow Section 4 | 1. Recalculate H, I, M, N and O for the region and company. 2. Compare. 3. Where they differ, reproduce the figure from pooled records to see whether the roll-up is at fault. | 3 region rows, System | Ev3 rows 11, 16, 21 and 22 | Transit and on-time are wrong on all 4 rows; claims figures on Carolinas West and System. The roll-up is pooled, as required; the errors are carried up from the three defects cited. | Fail | D-0263-01,<br>D-0263-02,<br>D-0263-04 | Ev6 Cause Tests A5:I21, A24:H40, A51:L67 |
| TC-20 | STA-1 | Status shown is the right status | 1. Apply STA-1 to the expected on-time % (TC-13), as displayed. 2. Compare with column L. Exact. | All 16 | Green: AVL, GSP, FLO, TYS. Red: RDU, ATL. Yellow: the other 10 rows. | 6 rows wrong: AVL, GSP and TYS show Yellow; CLT, CHS and Georgia-Tennessee total show Red. | Fail | D-0263-01,<br>D-0263-05 | Ev5 Difference L7:L22 |
| TC-21 | STA-1 | The status rule itself, apart from the on-time error | Apply STA-1 to the on-time % printed on the report (column I) and compare with column L. | All 16 | Status agrees with the printed on-time % on every row | AVL prints 97.0 and Yellow; 97.0 is Green. Other 15 rows agree. No row prints 94.0, so the Yellow/Red boundary is not exercised. | Fail | D-0263-05 | Ev6 Cause Tests A70:G86 |
| TC-22 | PRM-1 | Prior month on-time % is the published value | Compare column J with On-Time % on the January 2026 scorecard published 02/05/2026. | All 16 | January published values, e.g. System 95.3 | 16 of 16 agree | Pass |   | Ev5 Difference J7:J22 |
| TC-23 | PRM-2 | Change shown is the right change | Subtract prior month (TC-22) from expected on-time % (TC-13), both as displayed; compare with column K. Tolerance: 0.1. | All 16 | System +0.4; all rows in Ev3 column K | System -0.7. 15 of 16 rows wrong; AVL (+0.2) agrees. | Fail | D-0263-01 | Ev5 Difference K7:K22 |
| TC-24 | PRM-2 | The subtraction itself, apart from the on-time error | Subtract column J from column I as printed; compare with column K. | All 16 | I less J equals K on every row | 16 of 16 agree. The change is wrong only because on-time % is wrong. | Pass |   | Ev4 Reported I7:K22 |
| TC-25 | LAY-1 | Header: title, report month, load date and time | 1. Read A1:A3. 2. Compare the load with Extract\_Control. 3. Count three operating days after 02/28/2026 in Operating\_Calendar. | Header | Title; February 2026; load 03/04/2026 05:10 ET, the third operating day | As expected. Row 4 also carries the "UAT build 1.0 RC2" line, which should come off in production. | Pass |   | Ev7 Layout D5:F8 |
| TC-26 | LAY-2 | Row and column order | Compare A6:O6 with the LAY-2 column list and A7:B22 with the LAY-2 row order. | Header row and all 16 | 15 columns and 16 rows in the LAY-2 order | 15 of 15 columns and 16 of 16 rows in order | Pass |   | Ev7 Layout D9:F39 |
| TC-27 | LAY-3 | Number formats | Read the number format of D7:K22 and M7:O22; compare with LAY-3. | All 16 | Whole numbers with separators; two decimals; one decimal; change signed | All 11 numeric columns as required on all 16 rows | Pass |   | Ev7 Layout D52:F62 |
| TC-28 | LAY-4 | Footnotes | Compare A24:A26 with the three LAY-4 texts. | Footnotes | Three footnotes as worded in LAY-4 | All three agree word for word. Footnote 1 says CR is excluded; the figure does not do this (TC-13). | Pass |   | Ev7 Layout D63:F65 |

**Sheet: Defect Log**

| Defect ID | Req ID(s) | Severity | Title | Where it appears (rows / columns) | Expected | Actual | How to reproduce | Probable cause | Retest | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| D-0263-01 | MET-6,<br>STA-1,<br>PRM-2,<br>ROL-1 | 2 | Shipments with delay code CR are still counted in On-Time % | On-Time % (I), Change (K), Status (L)<br>CAE: I8, K8<br>CLT: I9, K9, L9<br>GSP: I10, K10, L10<br>C. West total: I11, K11<br>CHS: I12, K12, L12<br>FLO: I13, K13<br>GSO: I14, K14<br>RDU: I15, K15<br>C. East total: I16, K16<br>AGS: I17, K17<br>ATL: I18, K18<br>CHA: I19, K19<br>TYS: I20, K20, … | On-Time % \| Change \| Status<br>CAE: 96.5 \| +0.3<br>CLT: 94.9 \| -0.2 \| Yellow<br>GSP: 97.8 \| +0.7 \| Green<br>C. West total: 96.5 \| +0.3<br>CHS: 94.5 \| +0.8 \| Yellow<br>FLO: 98.3 \| +0.4<br>GSO: 96.5 \| +0.2<br>RDU: 93.6 \| +0.5<br>C. East total: 95.5 \| +0.5<br>AGS: 96.8 \| 0.0<br>ATL: 92.5 \| … | On-Time % \| Change \| Status<br>CAE: 95.1 \| -1.1<br>CLT: 93.9 \| -1.2 \| Red<br>GSP: 96.2 \| -0.9 \| Yellow<br>C. West total: 95.3 \| -0.9<br>CHS: 93.8 \| +0.1 \| Red<br>FLO: 97.5 \| -0.4<br>GSO: 95.6 \| -0.7<br>RDU: 92.5 \| -0.6<br>C. East total: 94.5 \| -0.5<br>AGS: 95.5 \| -1.3<br>ATL: 91.1 \| -1.5<br>CHA: … | 1. Take shipments with status DL, bill\_type not CMT, deliv\_dt 02/01-02/28/2026; translate dest\_term through Legacy\_Codes.<br>2. Remove delay\_cd AP and CC only.<br>3. Divide deliv\_dt &lt;= due\_dt by the rows left. This gives the reported value on all 16 rows (System 17,472 / 18,476 = 94.6).<br>4. … | The exclusion list holds AP and CC but not CR. That is the BRD v1.1 list; v1.2 (01/27/2026) added CR. Delay\_Codes already marks CR as customer\_controlled = Y, so reading that flag would pick it up.<br>Change and Status need no separate fix for this defect: they are calculated from the wrong On-Time … | MET-6, STA-1, PRM-2 and ROL-1 on all 16 rows, February data. System must be 95.7, change +0.4. | Open |
| D-0263-02 | MET-5,<br>ROL-1 | 2 | Presidents' Day is counted as an operating day in Avg Transit Days | Avg Transit Days (H), all 16 rows<br>AVL: H7<br>CAE: H8<br>CLT: H9<br>GSP: H10<br>C. West total: H11<br>CHS: H12<br>FLO: H13<br>GSO: H14<br>RDU: H15<br>C. East total: H16<br>AGS: H17<br>ATL: H18<br>CHA: H19<br>TYS: H20<br>Ga.-Tenn. total: H21<br>System: H22 | Avg Transit Days<br>AVL: 1.61<br>CAE: 1.68<br>CLT: 1.68<br>GSP: 1.64<br>C. West total: 1.66<br>CHS: 1.69<br>FLO: 1.63<br>GSO: 1.64<br>RDU: 1.68<br>C. East total: 1.66<br>AGS: 1.63<br>ATL: 1.71<br>CHA: 1.67<br>TYS: 1.70<br>Ga.-Tenn. total: 1.69<br>System: 1.67 | Avg Transit Days<br>AVL: 1.70<br>CAE: 1.76<br>CLT: 1.76<br>GSP: 1.73<br>C. West total: 1.74<br>CHS: 1.77<br>FLO: 1.72<br>GSO: 1.73<br>RDU: 1.76<br>C. East total: 1.75<br>AGS: 1.71<br>ATL: 1.80<br>CHA: 1.78<br>TYS: 1.78<br>Ga.-Tenn. total: 1.78<br>System: 1.75 | 1. Take the same shipments as D-0263-01, all delay codes.<br>2. For each, count every Monday-Friday after pickup\_dt through deliv\_dt, including Monday 02/16/2026.<br>3. Average by row. This gives the reported value on all 16 rows (System 33,254 / 18,953 = 1.75).<br>4. Count only dates with … | The calculation counts weekdays and skips weekends only. It does not use operating\_day in Operating\_Calendar, where 02/16/2026 is marked N. Any company holiday will be counted the same way.<br>Due dates come from TMS and already allow for the holiday, so On-Time % is not affected. | MET-5 and ROL-1 on all 16 rows. Use February data: March 2026 has no company holiday, so a March run would look right without the fix. | Open |
| D-0263-03 | MET-4,<br>ROL-1 | 2 | Region and System Revenue per Cwt is an average of the terminal values | Revenue per Cwt (G)<br>C. West total: G11<br>C. East total: G16<br>Ga.-Tenn. total: G21<br>System: G22 | Revenue per Cwt<br>C. West total: 22.36<br>C. East total: 23.23<br>Ga.-Tenn. total: 22.79<br>System: 22.73 | Revenue per Cwt<br>C. West total: 24.36<br>C. East total: 24.63<br>Ga.-Tenn. total: 25.90<br>System: 24.96 | 1. Calculate revenue / (pounds / 100) for each terminal. These 12 values are right.<br>2. Take their simple average by region. Carolinas West: (32.25 + 23.83 + 20.15 + 21.21) / 4 = 24.36, the reported value. The same works for the other three rows.<br>3. Divide total revenue by total cwt instead: … | The subtotal and grand total aggregate the terminal measure with an average instead of recalculating it from total revenue and total weight. System could be averaging the 12 terminals or the 3 regions; both give 24.96, and both are wrong.<br>The revenue and weight totals it needs (columns E and F) … | MET-4 and ROL-1 on rows 11, 16, 21 and 22. Confirm the 12 terminal rows did not move. | Open |
| D-0263-04 | SCP-3,<br>MET-7,<br>MET-8,<br>MET-9,<br>ROL-1 | 2 | Claims recorded under legacy code SPA are dropped | Claims Filed (M), Claims \$ (N), Ratio (O)<br>GSP: M10, N10, O10<br>C. West total: M11, N11, O11<br>System: M22, N22, O22 | Filed \| Claims \$ \| Ratio %<br>GSP: 18 \| 4,272 \| 0.55<br>C. West total: 51 \| 13,565 \| 0.60<br>System: 159 \| 45,454 \| 0.82 | Filed \| Claims \$ \| Ratio %<br>GSP: 12 \| 3,092 \| 0.40<br>C. West total: 45 \| 12,384 \| 0.54<br>System: 153 \| 44,274 \| 0.80 | 1. Take claims with filed\_dt 02/01-02/28/2026, disp\_cd not WD or DU. There are 159, \$45,454.07.<br>2. Drop those with resp\_term = SPA (6 claims, \$1,180.51). This gives the reported counts, dollars and ratios on all 16 rows.<br>3. Translate SPA to GSP instead. This gives the expected … | resp\_term is joined to the terminal table without first being translated through Legacy\_Codes, so SPA finds no match and the claim is lost before any total is taken. The shipment side does translate: 87 SPA shipments are correctly in GSP.<br>Fix by applying the Legacy\_Codes table, not by adding SPA … | SCP-3, MET-7, MET-8, MET-9 and ROL-1 on all 16 rows. System must be 159 claims, \$45,454. Add one test claim each under GVL and MCN. | Open |
| D-0263-05 | STA-1 | 2 | On-time of exactly 97.0 is shown as Yellow instead of Green | Status (L)<br>AVL: L7 | Status<br>AVL: Green (on-time 97.0) | Status<br>AVL: Yellow (on-time 97.0) | 1. Read I7 and L7 on the report: 97.0, Yellow. STA-1 sets Green at 97.0 or higher.<br>2. Apply "Green if above 97.0" to the printed On-Time %. This gives the reported status on all 16 rows. "97.0 or higher" fails on AVL only.<br>3. AVL is 980 / 1,010 = 97.03% before rounding, so rounding does not … | The Green test is written as greater than 97.0 instead of greater than or equal to 97.0, on the rounded value. Check the 94.0 test as well: no February row sits at 94.0, so this run cannot show whether it has the same fault.<br>This is separate from D-0263-01. AVL has no CR shipments and stays at … | STA-1 on all 16 rows; AVL must be Green. Also feed test values 97.0 (Green), 96.9 (Yellow), 94.0 (Yellow) and 93.9 (Red). | Open |
| D-0263-06 | SCP-4 | 3 | GSP is labelled "Greenville" instead of "Greenville-Spartanburg" | Terminal (C)<br>GSP: C10 | Terminal<br>GSP: Greenville-Spartanburg | Terminal<br>GSP: Greenville | Compare C10 with Terminals.scorecard\_name for GSP in scorecard\_reference\_data.xlsx. The other 11 names agree. | The label does not come from the current Terminals.scorecard\_name. It is probably a typed or older terminal name not updated when Spartanburg merged into GSP (BRD v1.1, effective 12/01/2025). The output alone does not show where it is held. | SCP-4 on all 12 terminal names. | Open |

**Sheet: Ev1 Extract**

| Ev1 - Extract control totals and report population |   |   |   |   |   |
|---|---|---|---|---|---|
| Control totals from scorecard\_reference\_data.xlsx, tab Extract\_Control, against the files as received. |   |   |   |   |   |
| File | Measure | Control total | File as received | Difference | Agrees? |
| tms\_shipments\_20260304.csv | Rows | 24916 | 24916 | 0 | Yes |
| tms\_shipments\_20260304.csv | Distinct pro\_no | 24916 | 24916 | 0 | Yes |
| tms\_shipments\_20260304.csv | Sum wgt\_lb | 32141173 | 32141173 | 0 | Yes |
| tms\_shipments\_20260304.csv | Sum lh\_rev | 5,629,792.64 | 5,629,792.64 | 0 | Yes |
| tms\_shipments\_20260304.csv | Sum fsc\_rev | 1,622,741.15 | 1,622,741.15 | 0 | Yes |
| tms\_shipments\_20260304.csv | Sum acc\_rev | 395766 | 395766 | 0 | Yes |
| cargo\_claims\_20260304.csv | Rows | 420 | 420 | 0 | Yes |
| cargo\_claims\_20260304.csv | Sum claimed\_amt | 123035 | 123035 | 0 | Yes |
| Both files carry warehouse load 03/04/2026 05:10 ET, the load shown on the report. The shipment file starts with deliveries of 01/29/2026, so every February delivery is inside it. |   |   |   |   |   |
| Shipments: from extract rows to report population |   |   |   |   |   |
| Step | Rule | Rows |   |   |   |
| All rows in extract |   | 24916 |   |   |   |
| Less: no delivery date | SCP-1 | -1767 |   |   |   |
| Less: delivered in January | SCP-1 | -1991 |   |   |   |
| Less: delivered in March | SCP-1 | -2002 |   |   |   |
| Less: voided (status VD), delivery date in February | SCP-2 | -55 |   |   |   |
| Less: company material (bill type CMT), delivered in February | SCP-2 | -148 |   |   |   |
| In scope |   | 18953 |   |   |   |
| Reported, System row |   | 18953 |   |   |   |
| Claims: from extract rows to report population |   |   |   |   |   |
| Step | Rule | Claims |   |   |   |
| All rows in extract |   | 420 |   |   |   |
| Less: filed in January | SCP-1 | -211 |   |   |   |
| Less: filed in March | SCP-1 | -31 |   |   |   |
| Less: withdrawn (WD), filed in February | MET-7 | -9 |   |   |   |
| Less: duplicate (DU), filed in February | MET-7 | -10 |   |   |   |
| In scope |   | 159 |   |   |   |
| Of these, recorded under legacy code SPA (D-0263-04) | SCP-3 | 6 |   |   |   |
| In scope, recorded under a current code |   | 153 |   |   |   |
| Reported, System row |   | 153 |   |   |   |

**Sheet: Ev2 Components**

| Ev2 - Components recalculated from the extracts, February 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Shipments: status DL, bill\_type not CMT, deliv\_dt 02/01/2026-02/28/2026, dest\_term translated through Legacy\_Codes. Claims: filed\_dt 02/01/2026-02/28/2026, disp\_cd not WD or DU, resp\_term translated the same way. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Operating days: for each shipment, calendar dates marked Y after pickup\_dt up to and including deliv\_dt; the column is the sum. On time: deliv\_dt on or before due\_dt, after removing AP, CC and CR. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Terminal rows are counted from the extract. Region and System rows are formulas. Rows 7-22 match the row numbers on the report. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Region | Code | Terminal | Shipments | Billed weight (lb) | Linehaul (\$) | Fuel surcharge (\$) | Revenue (\$) | Operating days, total | AP shipments | CC shipments | CR shipments | Shipments measured | On time | Claims | Claims (\$) |
| Carolinas West | AVL | Asheville | 1042 | 998298 | 249959 | 72035.5 | 321995 | 1678 | 23 | 9 | 0 | 1010 | 980 | 4 | 1459.82 |
| Carolinas West | CAE | Columbia | 1414 | 1762025 | 325938 | 93937 | 419875 | 2381 | 28 | 9 | 19 | 1358 | 1310 | 8 | 2947.79 |
| Carolinas West | CLT | Charlotte | 2568 | 3773183 | 590226 | 170135 | 760361 | 4308 | 45 | 16 | 26 | 2481 | 2354 | 21 | 4884.62 |
| Carolinas West | GSP | Greenville-Spartanburg | 2608 | 3631688 | 597833 | 172389 | 770222 | 4272 | 49 | 12 | 42 | 2505 | 2450 | 18 | 4272.36 |
| Carolinas West total |   |   | 7632 | 10165194 | 1,763,956.87 | 508496 | 2,272,453.25 | 12639 | 145 | 46 | 87 | 7354 | 7094 | 51 | 13564.6 |
| Carolinas East | CHS | Charleston | 1384 | 2197439 | 320696 | 92455.9 | 413152 | 2334 | 27 | 6 | 10 | 1341 | 1267 | 11 | 3712.71 |
| Carolinas East | FLO | Florence | 865 | 754603 | 179635 | 51775.6 | 231410 | 1410 | 20 | 7 | 7 | 831 | 817 | 6 | 2209.51 |
| Carolinas East | GSO | Greensboro | 1607 | 2077138 | 366210 | 105529 | 471739 | 2635 | 28 | 13 | 15 | 1551 | 1497 | 12 | 4062.84 |
| Carolinas East | RDU | Raleigh-Durham | 1541 | 1675643 | 342545 | 98737.4 | 441282 | 2590 | 23 | 13 | 18 | 1487 | 1392 | 14 | 2787.95 |
| Carolinas East total |   |   | 5397 | 6704823 | 1,209,085.36 | 348498 | 1,557,583.26 | 8969 | 98 | 39 | 50 | 5210 | 4973 | 43 | 12773 |
| Georgia-Tennessee | AGS | Augusta | 811 | 795277 | 179318 | 51687.9 | 231006 | 1320 | 14 | 5 | 11 | 781 | 756 | 5 | 1070.24 |
| Georgia-Tennessee | ATL | Atlanta | 2890 | 4467252 | 662931 | 191074 | 854005 | 4943 | 58 | 22 | 44 | 2766 | 2559 | 36 | 11336 |
| Georgia-Tennessee | CHA | Chattanooga | 1075 | 1142835 | 239222 | 68968.6 | 308190 | 1796 | 15 | 7 | 8 | 1045 | 1010 | 12 | 2862.11 |
| Georgia-Tennessee | TYS | Knoxville | 1148 | 1176515 | 260056 | 74955.5 | 335011 | 1948 | 21 | 7 | 13 | 1107 | 1080 | 12 | 3848.07 |
| Georgia-Tennessee total |   |   | 5924 | 7581879 | 1,341,526.94 | 386686 | 1,728,212.73 | 10007 | 108 | 41 | 76 | 5699 | 5405 | 65 | 19116.5 |
| System |   |   | 18953 | 24451896 | 4,314,569.17 | 1,243,680.07 | 5,558,249.24 | 31615 | 351 | 126 | 213 | 18263 | 17472 | 159 | 45454.1 |

… (more columns in the original file)

**Sheet: Ev3 Expected**

| Ev3 - Expected scorecard, February 2026 (BRD-0263 v1.2) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every figure is a formula on Ev2. Dollar totals keep their cents behind the whole-number display; calculated measures are rounded to the displayed decimals. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Prior Month On-Time % is copied from the January 2026 scorecard published 02/05/2026. Cell addresses match the report. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Region | Code | Terminal | Shipments Delivered | Billed Weight (lb) | Revenue (\$) | Revenue per Cwt (\$) | Avg Transit Days | On-Time % | Prior Month On-Time % | Change (pts) | Status | Claims Filed | Claims (\$) | Claims Ratio % |
| Carolinas West | AVL | Asheville | 1042 | 998298 | 321995 | 32.25 | 1.61 | 97 | 96.8 | 0.2 | Green | 4 | 1459.82 | 0.45 |
| Carolinas West | CAE | Columbia | 1414 | 1762025 | 419875 | 23.83 | 1.68 | 96.5 | 96.2 | 0.3 | Yellow | 8 | 2947.79 | 0.7 |
| Carolinas West | CLT | Charlotte | 2568 | 3773183 | 760361 | 20.15 | 1.68 | 94.9 | 95.1 | -0.2 | Yellow | 21 | 4884.62 | 0.64 |
| Carolinas West | GSP | Greenville-Spartanburg | 2608 | 3631688 | 770222 | 21.21 | 1.64 | 97.8 | 97.1 | 0.7 | Green | 18 | 4272.36 | 0.55 |
| Carolinas West total |   |   | 7632 | 10165194 | 2,272,453.25 | 22.36 | 1.66 | 96.5 | 96.2 | 0.3 | Yellow | 51 | 13564.6 | 0.6 |
| Carolinas East | CHS | Charleston | 1384 | 2197439 | 413152 | 18.8 | 1.69 | 94.5 | 93.7 | 0.8 | Yellow | 11 | 3712.71 | 0.9 |
| Carolinas East | FLO | Florence | 865 | 754603 | 231410 | 30.67 | 1.63 | 98.3 | 97.9 | 0.4 | Green | 6 | 2209.51 | 0.95 |
| Carolinas East | GSO | Greensboro | 1607 | 2077138 | 471739 | 22.71 | 1.64 | 96.5 | 96.3 | 0.2 | Yellow | 12 | 4062.84 | 0.86 |
| Carolinas East | RDU | Raleigh-Durham | 1541 | 1675643 | 441282 | 26.34 | 1.68 | 93.6 | 93.1 | 0.5 | Red | 14 | 2787.95 | 0.63 |
| Carolinas East total |   |   | 5397 | 6704823 | 1,557,583.26 | 23.23 | 1.66 | 95.5 | 95 | 0.5 | Yellow | 43 | 12773 | 0.82 |
| Georgia-Tennessee | AGS | Augusta | 811 | 795277 | 231006 | 29.05 | 1.63 | 96.8 | 96.8 | 0 | Yellow | 5 | 1070.24 | 0.46 |
| Georgia-Tennessee | ATL | Atlanta | 2890 | 4467252 | 854005 | 19.12 | 1.71 | 92.5 | 92.6 | -0.1 | Red | 36 | 11336 | 1.33 |
| Georgia-Tennessee | CHA | Chattanooga | 1075 | 1142835 | 308190 | 26.97 | 1.67 | 96.7 | 95.8 | 0.9 | Yellow | 12 | 2862.11 | 0.93 |
| Georgia-Tennessee | TYS | Knoxville | 1148 | 1176515 | 335011 | 28.47 | 1.7 | 97.6 | 96.9 | 0.7 | Green | 12 | 3848.07 | 1.15 |
| Georgia-Tennessee total |   |   | 5924 | 7581879 | 1,728,212.73 | 22.79 | 1.69 | 94.8 | 94.6 | 0.2 | Yellow | 65 | 19116.5 | 1.11 |
| System |   |   | 18953 | 24451896 | 5,558,249.24 | 22.73 | 1.67 | 95.7 | 95.3 | 0.4 | Yellow | 159 | 45454.1 | 0.82 |

**Sheet: Ev4 Reported**

| Ev4 - Reported scorecard, build 1.0 RC2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Values copied unchanged from Terminal\_Service\_Scorecard\_2026-02\_UAT.xlsx, tab Scorecard, range A7:O22. Cell addresses match the report. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Region | Code | Terminal | Shipments Delivered | Billed Weight (lb) | Revenue (\$) | Revenue per Cwt (\$) | Avg Transit Days | On-Time % | Prior Month On-Time % | Change (pts) | Status | Claims Filed | Claims (\$) | Claims Ratio % |
| Carolinas West | AVL | Asheville | 1042 | 998298 | 321995 | 32.25 | 1.7 | 97 | 96.8 | 0.2 | Yellow | 4 | 1460 | 0.45 |
| Carolinas West | CAE | Columbia | 1414 | 1762025 | 419875 | 23.83 | 1.76 | 95.1 | 96.2 | -1.1 | Yellow | 8 | 2948 | 0.7 |
| Carolinas West | CLT | Charlotte | 2568 | 3773183 | 760361 | 20.15 | 1.76 | 93.9 | 95.1 | -1.2 | Red | 21 | 4885 | 0.64 |
| Carolinas West | GSP | Greenville | 2608 | 3631688 | 770222 | 21.21 | 1.73 | 96.2 | 97.1 | -0.9 | Yellow | 12 | 3092 | 0.4 |
| Carolinas West total |   |   | 7632 | 10165194 | 2272453 | 24.36 | 1.74 | 95.3 | 96.2 | -0.9 | Yellow | 45 | 12384 | 0.54 |
| Carolinas East | CHS | Charleston | 1384 | 2197439 | 413152 | 18.8 | 1.77 | 93.8 | 93.7 | 0.1 | Red | 11 | 3713 | 0.9 |
| Carolinas East | FLO | Florence | 865 | 754603 | 231410 | 30.67 | 1.72 | 97.5 | 97.9 | -0.4 | Green | 6 | 2210 | 0.95 |
| Carolinas East | GSO | Greensboro | 1607 | 2077138 | 471739 | 22.71 | 1.73 | 95.6 | 96.3 | -0.7 | Yellow | 12 | 4063 | 0.86 |
| Carolinas East | RDU | Raleigh-Durham | 1541 | 1675643 | 441282 | 26.34 | 1.76 | 92.5 | 93.1 | -0.6 | Red | 14 | 2788 | 0.63 |
| Carolinas East total |   |   | 5397 | 6704823 | 1557583 | 24.63 | 1.75 | 94.5 | 95 | -0.5 | Yellow | 43 | 12773 | 0.82 |
| Georgia-Tennessee | AGS | Augusta | 811 | 795277 | 231006 | 29.05 | 1.71 | 95.5 | 96.8 | -1.3 | Yellow | 5 | 1070 | 0.46 |
| Georgia-Tennessee | ATL | Atlanta | 2890 | 4467252 | 854005 | 19.12 | 1.8 | 91.1 | 92.6 | -1.5 | Red | 36 | 11336 | 1.33 |
| Georgia-Tennessee | CHA | Chattanooga | 1075 | 1142835 | 308190 | 26.97 | 1.78 | 95.9 | 95.8 | 0.1 | Yellow | 12 | 2862 | 0.93 |
| Georgia-Tennessee | TYS | Knoxville | 1148 | 1176515 | 335011 | 28.47 | 1.78 | 96.4 | 96.9 | -0.5 | Yellow | 12 | 3848 | 1.15 |
| Georgia-Tennessee total |   |   | 5924 | 7581879 | 1728213 | 25.9 | 1.78 | 93.6 | 94.6 | -1 | Red | 65 | 19116 | 1.11 |
| System |   |   | 18953 | 24451896 | 5558249 | 24.96 | 1.75 | 94.6 | 95.3 | -0.7 | Yellow | 153 | 44274 | 0.8 |

**Sheet: Ev5 Difference**

| Ev5 - Reported less expected |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Shaded cells are outside the BRD Section 7 tolerance. Cell addresses match the report. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Region | Code | Terminal | Shipments Delivered | Billed Weight (lb) | Revenue (\$) | Revenue per Cwt (\$) | Avg Transit Days | On-Time % | Prior Month On-Time % | Change (pts) | Status | Claims Filed | Claims (\$) | Claims Ratio % |
| Carolinas West | AVL | OK | 0 | 0 | 0.15 | 0 | 0.09 | 0 | 0 | 0 | Yellow s/b Green | 0 | 0.18 | 0 |
| Carolinas West | CAE | OK | 0 | 0 | 0.04 | 0 | 0.08 | -1.4 | 0 | -1.4 | OK | 0 | 0.21 | 0 |
| Carolinas West | CLT | OK | 0 | 0 | -0.29 | 0 | 0.08 | -1 | 0 | -1 | Red s/b Yellow | 0 | 0.38 | 0 |
| Carolinas West | GSP | Differs | 0 | 0 | -0.15 | 0 | 0.09 | -1.6 | 0 | -1.6 | Yellow s/b Green | -6 | -1180.36 | -0.15 |
| Carolinas West total |   |   | 0 | 0 | -0.25 | 2 | 0.08 | -1.2 | 0 | -1.2 | OK | -6 | -1180.59 | -0.06 |
| Carolinas East | CHS | OK | 0 | 0 | 0.04 | 0 | 0.08 | -0.7 | 0 | -0.7 | Red s/b Yellow | 0 | 0.29 | 0 |
| Carolinas East | FLO | OK | 0 | 0 | -0.36 | 0 | 0.09 | -0.8 | 0 | -0.8 | OK | 0 | 0.49 | 0 |
| Carolinas East | GSO | OK | 0 | 0 | 0.08 | 0 | 0.09 | -0.9 | 0 | -0.9 | OK | 0 | 0.16 | 0 |
| Carolinas East | RDU | OK | 0 | 0 | -0.02 | 0 | 0.08 | -1.1 | 0 | -1.1 | OK | 0 | 0.05 | 0 |
| Carolinas East total |   |   | 0 | 0 | -0.26 | 1.4 | 0.09 | -1 | 0 | -1 | OK | 0 | -0.01 | 0 |
| Georgia-Tennessee | AGS | OK | 0 | 0 | 0.01 | 0 | 0.08 | -1.3 | 0 | -1.3 | OK | 0 | -0.24 | 0 |
| Georgia-Tennessee | ATL | OK | 0 | 0 | -0.08 | 0 | 0.09 | -1.4 | 0 | -1.4 | OK | 0 | -0.05 | 0 |
| Georgia-Tennessee | CHA | OK | 0 | 0 | -0.38 | 0 | 0.11 | -0.8 | 0 | -0.8 | OK | 0 | -0.11 | 0 |
| Georgia-Tennessee | TYS | OK | 0 | 0 | -0.28 | 0 | 0.08 | -1.2 | 0 | -1.2 | Yellow s/b Green | 0 | -0.07 | 0 |
| Georgia-Tennessee total |   |   | 0 | 0 | 0.27 | 3.11 | 0.09 | -1.2 | 0 | -1.2 | Red s/b Yellow | 0 | -0.47 | 0 |
| System |   |   | 0 | 0 | -0.24 | 2.23 | 0.08 | -1.1 | 0 | -1.1 | OK | -6 | -1180.07 | -0.02 |
| Tolerance |   | exact | 0 | 0 | 1 | 0.01 | 0.01 | 0.1 | 0.1 | 0.1 | exact | 0 | 1 | 0.01 |
| Rows outside tolerance |   | 1 | 0 | 0 | 0 | 4 | 16 | 15 | 0 | 15 | 6 | 3 | 3 | 3 |

**Sheet: Ev6 Cause Tests**

| Ev6 - Reported values reproduced from the extract |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| For each defect, the suspected wrong rule is applied to the extract. "Yes" in the match column means the result equals the reported value. |   |   |   |   |   |   |   |   |   |   |   |
| D-0263-01: CR shipments left in On-Time % |   |   |   |   |   |   |   |   |   |   |   |
| Row | On time, correct | CR shipments on time | Measured, correct | CR shipments left in | On-time % with CR left in | Reported | Match? | Expected |   |   |   |
| AVL | 980 | 0 | 1010 | 0 | 97 | 97 | Yes | 97 |   |   |   |
| CAE | 1310 | 0 | 1358 | 19 | 95.1 | 95.1 | Yes | 96.5 |   |   |   |
| CLT | 2354 | 0 | 2481 | 26 | 93.9 | 93.9 | Yes | 94.9 |   |   |   |
| GSP | 2450 | 0 | 2505 | 42 | 96.2 | 96.2 | Yes | 97.8 |   |   |   |
| Carolinas West total | 7094 | 0 | 7354 | 87 | 95.3 | 95.3 | Yes | 96.5 |   |   |   |
| CHS | 1267 | 0 | 1341 | 10 | 93.8 | 93.8 | Yes | 94.5 |   |   |   |
| FLO | 817 | 0 | 831 | 7 | 97.5 | 97.5 | Yes | 98.3 |   |   |   |
| GSO | 1497 | 0 | 1551 | 15 | 95.6 | 95.6 | Yes | 96.5 |   |   |   |
| RDU | 1392 | 0 | 1487 | 18 | 92.5 | 92.5 | Yes | 93.6 |   |   |   |
| Carolinas East total | 4973 | 0 | 5210 | 50 | 94.5 | 94.5 | Yes | 95.5 |   |   |   |
| AGS | 756 | 0 | 781 | 11 | 95.5 | 95.5 | Yes | 96.8 |   |   |   |
| ATL | 2559 | 0 | 2766 | 44 | 91.1 | 91.1 | Yes | 92.5 |   |   |   |
| CHA | 1010 | 0 | 1045 | 8 | 95.9 | 95.9 | Yes | 96.7 |   |   |   |
| TYS | 1080 | 0 | 1107 | 13 | 96.4 | 96.4 | Yes | 97.6 |   |   |   |
| Georgia-Tennessee total | 5405 | 0 | 5699 | 76 | 93.6 | 93.6 | Yes | 94.8 |   |   |   |
| System | 17472 | 0 | 18263 | 213 | 94.6 | 94.6 | Yes | 95.7 |   |   |   |
| D-0263-02: Presidents' Day (02/16/2026) counted as an operating day |   |   |   |   |   |   |   |   |   |   |   |
| Row | Operating days, total, correct | Shipments in transit over 02/16 (one extra day each) | Shipments | Average counting all weekdays | Reported | Match? | Expected |   |   |   |   |
| AVL | 1678 | 90 | 1042 | 1.7 | 1.7 | Yes | 1.61 |   |   |   |   |
| CAE | 2381 | 114 | 1414 | 1.76 | 1.76 | Yes | 1.68 |   |   |   |   |
| CLT | 4308 | 212 | 2568 | 1.76 | 1.76 | Yes | 1.68 |   |   |   |   |
| GSP | 4272 | 228 | 2608 | 1.73 | 1.73 | Yes | 1.64 |   |   |   |   |
| Carolinas West total | 12639 | 644 | 7632 | 1.74 | 1.74 | Yes | 1.66 |   |   |   |   |
| CHS | 2334 | 112 | 1384 | 1.77 | 1.77 | Yes | 1.69 |   |   |   |   |
| FLO | 1410 | 75 | 865 | 1.72 | 1.72 | Yes | 1.63 |   |   |   |   |
| GSO | 2635 | 139 | 1607 | 1.73 | 1.73 | Yes | 1.64 |   |   |   |   |
| RDU | 2590 | 124 | 1541 | 1.76 | 1.76 | Yes | 1.68 |   |   |   |   |
| Carolinas East total | 8969 | 450 | 5397 | 1.75 | 1.75 | Yes | 1.66 |   |   |   |   |
| AGS | 1320 | 70 | 811 | 1.71 | 1.71 | Yes | 1.63 |   |   |   |   |
| ATL | 4943 | 262 | 2890 | 1.8 | 1.8 | Yes | 1.71 |   |   |   |   |
| CHA | 1796 | 115 | 1075 | 1.78 | 1.78 | Yes | 1.67 |   |   |   |   |
| TYS | 1948 | 98 | 1148 | 1.78 | 1.78 | Yes | 1.7 |   |   |   |   |
| Georgia-Tennessee total | 10007 | 545 | 5924 | 1.78 | 1.78 | Yes | 1.69 |   |   |   |   |
| System | 31615 | 1639 | 18953 | 1.75 | 1.75 | Yes | 1.67 |   |   |   |   |
| D-0263-03: Region and System revenue per cwt as a simple average of the terminal values |   |   |   |   |   |   |   |   |   |   |   |
| Row | Simple average of terminal values | Reported | Match? | Expected (total revenue / total cwt) |   |   |   |   |   |   |   |
| Carolinas West total | 24.36 | 24.36 | Yes | 22.36 |   |   |   |   |   |   |   |
| Carolinas East total | 24.63 | 24.63 | Yes | 23.23 |   |   |   |   |   |   |   |
| Georgia-Tennessee total | 25.9 | 25.9 | Yes | 22.79 |   |   |   |   |   |   |   |
| System | 24.96 | 24.96 | Yes | 22.73 |   |   |   |   |   |   |   |
| Each region has four terminals, so averaging the 12 terminals and averaging the 3 region values give the same System figure (24.96). Both are wrong. |   |   |   |   |   |   |   |   |   |   |   |
| D-0263-04: claims recorded under legacy code SPA dropped |   |   |   |   |   |   |   |   |   |   |   |
| Row | Claims, correct | SPA claims | Claims without SPA | Reported claims | Claims \$, correct | SPA claims \$ | Claims \$ without SPA | Reported claims \$ | Ratio % without SPA | Reported ratio % | All three match? |
| AVL | 4 | 0 | 4 | 4 | 1459.82 | 0 | 1459.82 | 1460 | 0.45 | 0.45 | Yes |
| CAE | 8 | 0 | 8 | 8 | 2947.79 | 0 | 2947.79 | 2948 | 0.7 | 0.7 | Yes |
| CLT | 21 | 0 | 21 | 21 | 4884.62 | 0 | 4884.62 | 4885 | 0.64 | 0.64 | Yes |
| GSP | 18 | 6 | 12 | 12 | 4272.36 | 1180.51 | 3091.85 | 3092 | 0.4 | 0.4 | Yes |
| Carolinas West total | 51 | 6 | 45 | 45 | 13564.6 | 1180.51 | 12384.1 | 12384 | 0.54 | 0.54 | Yes |
| CHS | 11 | 0 | 11 | 11 | 3712.71 | 0 | 3712.71 | 3713 | 0.9 | 0.9 | Yes |
| FLO | 6 | 0 | 6 | 6 | 2209.51 | 0 | 2209.51 | 2210 | 0.95 | 0.95 | Yes |
| GSO | 12 | 0 | 12 | 12 | 4062.84 | 0 | 4062.84 | 4063 | 0.86 | 0.86 | Yes |
| RDU | 14 | 0 | 14 | 14 | 2787.95 | 0 | 2787.95 | 2788 | 0.63 | 0.63 | Yes |
| Carolinas East total | 43 | 0 | 43 | 43 | 12773 | 0 | 12773 | 12773 | 0.82 | 0.82 | Yes |
| AGS | 5 | 0 | 5 | 5 | 1070.24 | 0 | 1070.24 | 1070 | 0.46 | 0.46 | Yes |
| ATL | 36 | 0 | 36 | 36 | 11336 | 0 | 11336 | 11336 | 1.33 | 1.33 | Yes |
| CHA | 12 | 0 | 12 | 12 | 2862.11 | 0 | 2862.11 | 2862 | 0.93 | 0.93 | Yes |

… (22 more rows in the original file)

**Sheet: Ev7 Layout**

| Ev7 - Terminal table, header, order, format and footnote checks |   |   |   |   |   |
|---|---|---|---|---|---|
| Every cell in the report range A1:O26 was read. Formats are the cell number formats on all 16 rows. |   |   |   |   |   |
| Req ID | Item | Report cell(s) | Expected | Actual | Agrees? |
| LAY-1 | Title | A1 | Terminal Service Scorecard | Reedy Fork Motor Freight - Terminal Service Scorecard | Yes |
| LAY-1 | Report month | A2 | February 2026 | Report month: February 2026 | Yes |
| LAY-1 | Load date and time | A3 | 03/04/2026 05:10 ET (Extract\_Control) | Data as of: 03/04/2026 05:10 ET | Yes |
| LAY-1 | Load is on the third operating day after month end | A3 | 03/02, 03/03, 03/04/2026: third is 03/04/2026 (Operating\_Calendar) | 03/04/2026 | Yes |
| LAY-2 | Column 1 | A6 | Region | Region | Yes |
| LAY-2 | Column 2 | B6 | Code | Code | Yes |
| LAY-2 | Column 3 | C6 | Terminal | Terminal | Yes |
| LAY-2 | Column 4 | D6 | Shipments Delivered | Shipments Delivered | Yes |
| LAY-2 | Column 5 | E6 | Billed Weight (lb) | Billed Weight (lb) | Yes |
| LAY-2 | Column 6 | F6 | Revenue (\$) | Revenue (\$) | Yes |
| LAY-2 | Column 7 | G6 | Revenue per Cwt (\$) | Revenue per Cwt (\$) | Yes |
| LAY-2 | Column 8 | H6 | Avg Transit Days | Avg Transit Days | Yes |
| LAY-2 | Column 9 | I6 | On-Time % | On-Time % | Yes |
| LAY-2 | Column 10 | J6 | Prior Month On-Time % | Prior Month On-Time % | Yes |
| LAY-2 | Column 11 | K6 | Change (pts) | Change (pts) | Yes |
| LAY-2 | Column 12 | L6 | Status | Status | Yes |
| LAY-2 | Column 13 | M6 | Claims Filed | Claims Filed | Yes |
| LAY-2 | Column 14 | N6 | Claims (\$) | Claims (\$) | Yes |
| LAY-2 | Column 15 | O6 | Claims Ratio % | Claims Ratio % | Yes |
| LAY-2 / SCP-4 | Row 1 position, code and region | A7:B7 | Carolinas West, AVL | Carolinas West, AVL | Yes |
| LAY-2 / SCP-4 | Row 2 position, code and region | A8:B8 | Carolinas West, CAE | Carolinas West, CAE | Yes |
| LAY-2 / SCP-4 | Row 3 position, code and region | A9:B9 | Carolinas West, CLT | Carolinas West, CLT | Yes |
| LAY-2 / SCP-4 | Row 4 position, code and region | A10:B10 | Carolinas West, GSP | Carolinas West, GSP | Yes |
| LAY-2 | Row 5 position | A11:B11 | Carolinas West total | Carolinas West total | Yes |
| LAY-2 / SCP-4 | Row 6 position, code and region | A12:B12 | Carolinas East, CHS | Carolinas East, CHS | Yes |
| LAY-2 / SCP-4 | Row 7 position, code and region | A13:B13 | Carolinas East, FLO | Carolinas East, FLO | Yes |
| LAY-2 / SCP-4 | Row 8 position, code and region | A14:B14 | Carolinas East, GSO | Carolinas East, GSO | Yes |
| LAY-2 / SCP-4 | Row 9 position, code and region | A15:B15 | Carolinas East, RDU | Carolinas East, RDU | Yes |
| LAY-2 | Row 10 position | A16:B16 | Carolinas East total | Carolinas East total | Yes |
| LAY-2 / SCP-4 | Row 11 position, code and region | A17:B17 | Georgia-Tennessee, AGS | Georgia-Tennessee, AGS | Yes |
| LAY-2 / SCP-4 | Row 12 position, code and region | A18:B18 | Georgia-Tennessee, ATL | Georgia-Tennessee, ATL | Yes |
| LAY-2 / SCP-4 | Row 13 position, code and region | A19:B19 | Georgia-Tennessee, CHA | Georgia-Tennessee, CHA | Yes |
| LAY-2 / SCP-4 | Row 14 position, code and region | A20:B20 | Georgia-Tennessee, TYS | Georgia-Tennessee, TYS | Yes |
| LAY-2 | Row 15 position | A21:B21 | Georgia-Tennessee total | Georgia-Tennessee total | Yes |
| LAY-2 | Row 16 position | A22:B22 | System | System | Yes |
| SCP-4 | Scorecard name, AVL | C7 | Asheville | Asheville | Yes |
| SCP-4 | Scorecard name, CAE | C8 | Columbia | Columbia | Yes |
| SCP-4 | Scorecard name, CLT | C9 | Charlotte | Charlotte | Yes |
| SCP-4 | Scorecard name, GSP | C10 | Greenville-Spartanburg | Greenville | No |
| SCP-4 | Scorecard name, CHS | C12 | Charleston | Charleston | Yes |
| SCP-4 | Scorecard name, FLO | C13 | Florence | Florence | Yes |
| SCP-4 | Scorecard name, GSO | C14 | Greensboro | Greensboro | Yes |
| SCP-4 | Scorecard name, RDU | C15 | Raleigh-Durham | Raleigh-Durham | Yes |
| SCP-4 | Scorecard name, AGS | C17 | Augusta | Augusta | Yes |
| SCP-4 | Scorecard name, ATL | C18 | Atlanta | Atlanta | Yes |
| SCP-4 | Scorecard name, CHA | C19 | Chattanooga | Chattanooga | Yes |
| SCP-4 | Scorecard name, TYS | C20 | Knoxville | Knoxville | Yes |
| LAY-3 | Format, Shipments Delivered | D7:D22 | Whole number, thousands separator | #,##0 on 16 rows | Yes |
| LAY-3 | Format, Billed Weight (lb) | E7:E22 | Whole number, thousands separator | #,##0 on 16 rows | Yes |
| LAY-3 | Format, Revenue (\$) | F7:F22 | Whole number, thousands separator | #,##0 on 16 rows | Yes |
| LAY-3 | Format, Revenue per Cwt (\$) | G7:G22 | Two decimals | 0.00 on 16 rows | Yes |
| LAY-3 | Format, Avg Transit Days | H7:H22 | Two decimals | 0.00 on 16 rows | Yes |
| LAY-3 | Format, On-Time % | I7:I22 | One decimal | 0.0 on 16 rows | Yes |
| LAY-3 | Format, Prior Month On-Time % | J7:J22 | One decimal | 0.0 on 16 rows | Yes |
| LAY-3 | Format, Change (pts) | K7:K22 | One decimal with sign | +0.0;-0.0;0.0 on 16 rows | Yes |
| LAY-3 | Format, Claims Filed | M7:M22 | Whole number, thousands separator | #,##0 on 16 rows | Yes |
| LAY-3 | Format, Claims (\$) | N7:N22 | Whole number, thousands separator | #,##0 on 16 rows | Yes |

… (4 more rows in the original file)

**Sheet: Ev8 Records**

| Ev8 - Source records behind D-0263-01, -02 and -04 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| D-0263-04: the six in-scope February claims missing from the report (complete list) |   |   |   |   |   |   |   |
| claim\_no | pro\_no | filed\_dt | claim\_type | resp\_term | disp\_cd | claimed\_amt | Belongs to |
| C26-00337 | 639934785 | 02/03/2026 | DMG | SPA | PD | 182.39 | GSP |
| C26-00429 | 640136428 | 02/13/2026 | DMG | SPA | DN | 120.01 | GSP |
| C26-00444 | 639954031 | 02/19/2026 | DMG | SPA | OP | 119.31 | GSP |
| C26-00445 | 640144992 | 02/19/2026 | DMG | SPA | OP | 250.09 | GSP |
| C26-00471 | 640121798 | 02/24/2026 | SHT | SPA | OP | 440.61 | GSP |
| C26-00488 | 640135407 | 02/26/2026 | DMG | SPA | OP | 68.1 | GSP |
| Total |   |   |   |   |   | 1180.51 |   |
| D-0263-02: worked examples, shipments in transit over Presidents' Day 02/16/2026 |   |   |   |   |   |   |   |
| pro\_no | dest\_term | pickup\_dt | deliv\_dt | Operating days, correct | Weekdays, as build counts |   |   |
| 640342057 | AVL | 02/13/2026 | 02/17/2026 | 1 | 2 |   |   |
| 640338418 | AVL | 02/12/2026 | 02/17/2026 | 2 | 3 |   |   |
| 640342062 | AVL | 02/13/2026 | 02/18/2026 | 2 | 3 |   |   |
| 640334923 | AVL | 02/11/2026 | 02/17/2026 | 3 | 4 |   |   |
| 640338472 | AVL | 02/12/2026 | 02/18/2026 | 3 | 4 |   |   |
| 640335182 | CAE | 02/11/2026 | 02/18/2026 | 4 | 5 |   |   |
| D-0263-01: CR shipments wrongly left in On-Time % (complete list, 213; all delivered after due date) |   |   |   |   |   |   |   |
| pro\_no | dest\_term | Scorecard terminal | pickup\_dt | due\_dt | deliv\_dt | delay\_cd |   |
| 640293246 | CAE | CAE | 01/26/2026 | 01/28/2026 | 02/02/2026 | CR |   |
| 640296598 | CAE | CAE | 01/27/2026 | 01/29/2026 | 02/02/2026 | CR |   |
| 640299883 | CAE | CAE | 01/28/2026 | 01/30/2026 | 02/04/2026 | CR |   |
| 640303299 | CAE | CAE | 01/29/2026 | 01/30/2026 | 02/03/2026 | CR |   |
| 640303332 | CAE | CAE | 01/29/2026 | 02/02/2026 | 02/05/2026 | CR |   |
| 640309792 | CAE | CAE | 02/02/2026 | 02/03/2026 | 02/04/2026 | CR |   |
| 640309918 | CAE | CAE | 02/02/2026 | 02/03/2026 | 02/05/2026 | CR |   |
| 640317004 | CAE | CAE | 02/04/2026 | 02/05/2026 | 02/09/2026 | CR |   |
| 640327690 | CAE | CAE | 02/09/2026 | 02/10/2026 | 02/17/2026 | CR |   |
| 640327837 | CAE | CAE | 02/09/2026 | 02/10/2026 | 02/11/2026 | CR |   |
| 640331476 | CAE | CAE | 02/10/2026 | 02/11/2026 | 02/18/2026 | CR |   |
| 640335223 | CAE | CAE | 02/11/2026 | 02/13/2026 | 02/20/2026 | CR |   |
| 640338759 | CAE | CAE | 02/12/2026 | 02/17/2026 | 02/20/2026 | CR |   |
| 640345522 | CAE | CAE | 02/17/2026 | 02/19/2026 | 02/20/2026 | CR |   |
| 640349232 | CAE | CAE | 02/18/2026 | 02/19/2026 | 02/20/2026 | CR |   |
| 640352589 | CAE | CAE | 02/19/2026 | 02/20/2026 | 02/23/2026 | CR |   |
| 640352702 | CAE | CAE | 02/19/2026 | 02/23/2026 | 02/27/2026 | CR |   |
| 640356409 | CAE | CAE | 02/20/2026 | 02/24/2026 | 02/26/2026 | CR |   |
| 640362983 | CAE | CAE | 02/24/2026 | 02/26/2026 | 02/27/2026 | CR |   |
| 640293569 | CLT | CLT | 01/26/2026 | 01/29/2026 | 02/02/2026 | CR |   |
| 640307332 | CLT | CLT | 01/30/2026 | 02/03/2026 | 02/04/2026 | CR |   |
| 640307364 | CLT | CLT | 01/30/2026 | 02/03/2026 | 02/09/2026 | CR |   |
| 640310322 | CLT | CLT | 02/02/2026 | 02/04/2026 | 02/05/2026 | CR |   |
| 640313611 | CLT | CLT | 02/03/2026 | 02/04/2026 | 02/05/2026 | CR |   |
| 640313627 | CLT | CLT | 02/03/2026 | 02/04/2026 | 02/05/2026 | CR |   |
| 640313862 | CLT | CLT | 02/03/2026 | 02/04/2026 | 02/05/2026 | CR |   |
| 640314031 | CLT | CLT | 02/03/2026 | 02/04/2026 | 02/09/2026 | CR |   |
| 640317302 | CLT | CLT | 02/04/2026 | 02/09/2026 | 02/12/2026 | CR |   |
| 640317494 | CLT | CLT | 02/04/2026 | 02/06/2026 | 02/09/2026 | CR |   |
| 640320926 | CLT | CLT | 02/05/2026 | 02/06/2026 | 02/09/2026 | CR |   |
| 640321134 | CLT | CLT | 02/05/2026 | 02/06/2026 | 02/11/2026 | CR |   |
| 640324895 | CLT | CLT | 02/06/2026 | 02/09/2026 | 02/12/2026 | CR |   |
| 640328448 | CLT | CLT | 02/09/2026 | 02/10/2026 | 02/17/2026 | CR |   |
| 640335354 | CLT | CLT | 02/11/2026 | 02/12/2026 | 02/13/2026 | CR |   |
| 640338922 | CLT | CLT | 02/12/2026 | 02/13/2026 | 02/20/2026 | CR |   |
| 640339244 | CLT | CLT | 02/12/2026 | 02/13/2026 | 02/19/2026 | CR |   |
| 640342899 | CLT | CLT | 02/13/2026 | 02/18/2026 | 02/19/2026 | CR |   |
| 640345893 | CLT | CLT | 02/17/2026 | 02/18/2026 | 02/24/2026 | CR |   |
| 640349738 | CLT | CLT | 02/18/2026 | 02/19/2026 | 02/25/2026 | CR |   |
| 640349750 | CLT | CLT | 02/18/2026 | 02/19/2026 | 02/23/2026 | CR |   |

… (173 more rows in the original file)
