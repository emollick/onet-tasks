# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HPE\_UAT\_workbook\_RC2\_completed.xlsx

[Open the file](output/HPE_UAT_workbook_RC2_completed.xlsx) · Excel workbook, 442 KB

**Sheet: Read Me**

| Hedge Position Engine 1.0: UAT Workbook, Cycle 2 (RC2) |   |
|---|---|
| Build under test | HPE 1.0.0-rc2, run R-000214 (full) and R-000216 (volume) |
| Requirements | HPE\_FRS\_v1.3.docx (CM-FRS-2025-031) |
| As-of date | 27 February 2026 |
| Test pack | UAT\_pipeline\_20260227.csv, UAT\_tba\_trades\_20260227.csv, UAT\_market\_params\_20260227.xlsx. Branch 999, loans 990001 to 990020, are edge cases added by QA. |
| Test execution | Liam Shaw, Capital Markets Analytics |
| UAT coordinator | Danielle Cooper, QA |
| How to run the cases |   |
| - | Work expected values independently from the test pack and the FRS. Do not take them from the RC2 output. |
| - | Loan-level cases cover the loans present in Loan\_Detail. Loans wrongly left out are picked up by TC-03 and TC-04. Report-level cases compare with the full expected position. |
| - | Compare within the FR-19 tolerances. |
| - | Status is Pass, Fail or Blocked. If a case fails only because of a defect already logged under another case, mark it Fail and cite that defect. Do not log it twice. |
| - | One defect per root cause. Give the developer enough to reproduce it: records, expected, actual. |
| - | Retest the Cycle 1 defects in the Defect Log and record the result there. A retest that fails is reopened under its original number. |
| Severity |   |
| Sev 1 | Run does not complete, or the output cannot be used at all. |
| Sev 2 | A reported position, risk, P&amp;L or limit status is wrong beyond tolerance. |
| Sev 3 | A requirement is not met but no reported figure is wrong. |
| Sev 4 | Cosmetic. |
| Exit criteria |   |
| 1 | All cases executed. |
| 2 | No open Sev 1 or Sev 2 defect. |
| 3 | At least 95% of cases passed. |
| 4 | All Cycle 1 defects retested and closed. |

**Sheet: Test Cases**

| TC | Req | Area | Objective | Procedure | Expected result | RC2 actual result | Difference | Status | Defect ID | Comments | Tested by | Date |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TC-01 | FR-01 | Load | Record completeness | Match LOAN\_ID in the pipeline file to Loan\_Detail plus Exceptions. Each ID once, none missing, none extra. | 342 LOAN\_IDs, each appearing once. | 254 in Loan\_Detail + 88 in Exceptions = 342. | 0 missing, 0 extra, 0 duplicated | Pass |   | Placement between the two tabs is tested in TC-03. | L. Shaw | 2026-03-09 |
| TC-02 | FR-01 | Load | Balance control total | Total LOAN\_AMT in the pipeline file against Loan\_Detail plus Exceptions. | 179,756,400.00 | 121,349,700.00 + 58,406,700.00 = 179,756,400.00 | 0.00 | Pass |   | The pack has no blank LOAN\_AMT, so that part of FR-01 is not exercised. Loan 990009 has LOAN\_AMT of zero. | L. Shaw | 2026-03-09 |
| TC-03 | FR-02 | Exceptions | Exception population and counts by code | Apply E01 to E05 to all records. Compare count by reason code and the list of loans. | 84 exceptions: E01 18, E02 8, E03 34, E04 3, E05 21.<br>258 loans in position. | 88 exceptions: E01 14, E02 11, E03 35, E04 4, E05 24.<br>254 loans in position. | +4 exceptions. By code: E01 -4, E02 +3, E03 +1, E04 +1, E05 +3 | Fail | HPE-D005,<br>HPE-D006 | Population: 4 live loans wrongly excluded (D005). Counts by code also move because of wrong codes on 9 records (D006). | L. Shaw | 2026-03-09 |
| TC-04 | FR-02 | Exceptions | Lock expiry on and around the as-of date | Check treatment of every lock expiring 26 to 27 February 2026. | 15 records carry a lock expiry of 26 or 27 Feb.<br>26 Feb, LOCKED (26010504, 26011071, 26019402, 990005): E02.<br>27 Feb, LOCKED (990001 to 990004): live, in Loan\_Detail.<br>Others (6 CLOSED, 1 CANCELLED): E02 does not decide the outcome. | 26 Feb, LOCKED: all 4 are E02, correct.<br>27 Feb, LOCKED: all 4 are in Exceptions as E02.<br>Others: in or out of position as expected. | 4 live loans left out, LOAN\_AMT 1,770,750 | Fail | HPE-D005 | See Cmp\_RootCause, table 1. Two of the other records (990006, 990011) carry the wrong code; that is TC-05 / D006. | L. Shaw | 2026-03-09 |
| TC-05 | FR-03 | Exceptions | Reason code precedence | Find every record meeting more than one condition. Compare the reported code. | 9 records meet more than one condition. Lowest code expected:<br>26010874: E01/E03 = E01<br>26012353: E03/E05 = E03<br>26017108: E01/E03 = E01<br>26017981: E01/E03 = E01<br>26021007: E03/E05 = E03<br>990006: E01/E02/E03 = E01<br>990007: E02/E03 = E02<br>990008: E03/E04 = E03<br>990011: E03/E05 = E03 | Highest code reported on all 9:<br>26010874: E03<br>26012353: E05<br>26017108: E03<br>26017981: E03<br>26021007: E05<br>990006: E03<br>990007: E03<br>990008: E04<br>990011: E05 | 9 of 9 wrong | Fail | HPE-D006 | No effect on position figures. All 9 belong in Exceptions under either code. | L. Shaw | 2026-03-09 |
| TC-06 | FR-04 | Mapping | Instrument by product | Compare INSTRUMENT for all loans, all four products. | CONV30 = UMBS30, CONV15 = UMBS15, FHA30 and VA30 = GN2\_30 for all 254 loans. | As expected: CONV30 132, CONV15 34, FHA30 50, VA30 38. | 0 of 254 differ | Pass |   | Covers the HPE-D001 retest. | L. Shaw | 2026-03-09 |
| TC-07 | FR-05 | Mapping | Coupon and excess: CONV30 | Compare COUPON and EXCESS for all CONV30 loans, including net rate on an exact half point. | FR-05 with MIN\_SPREAD 0.625 for all 132 loans. 41 of them have a net rate on an exact half point (excess 0.000). | COUPON and EXCESS agree on all 132. | 0 of 132 differ | Pass |   | Edge case 990016 (net 5.500) gives coupon 5.5, excess 0.000. | L. Shaw | 2026-03-09 |
| TC-08 | FR-05 | Mapping | Coupon and excess: CONV15 | As TC-07 for all CONV15 loans. | FR-05 with MIN\_SPREAD 0.500 for all 34 loans. Example 990018: 5.500 - 0.500 = 5.000, coupon 5.0, excess 0.000. | COUPON wrong on 11 loans and EXCESS wrong on all 34. Example 990018: coupon 4.5, excess 0.375. | COUPON: 11 loans, -0.5 each.<br>EXCESS: 34 loans, -0.125 (23 loans) or +0.375 (11 loans) | Fail | HPE-D007 | RC2 matches a MIN\_SPREAD of 0.625, the CONV30 value, on every loan. See Cmp\_RootCause, table 9. | L. Shaw | 2026-03-09 |
| TC-09 | FR-05 | Mapping | Coupon and excess: FHA30 and VA30 | As TC-07 for all FHA30 and VA30 loans. | FR-05 with MIN\_SPREAD 0.250 for all 88 loans (FHA30 50, VA30 38). 23 have a net rate on an exact half point. | COUPON and EXCESS agree on all 88. | 0 of 88 differ | Pass |   |   | L. Shaw | 2026-03-09 |
| TC-10 | FR-06 | Mapping | Delivery date and settlement month | Compare both fields for all loans, including delivery on the settlement date itself. | FR-06 for all 254 loans. 9 loans deliver on the settlement date itself and stay in that month. | DELIVERY\_DATE and SETTLE\_MONTH agree on all 254, including the 9. | 0 of 254 differ | Pass |   | The 9 include 990019 (12 Mar, UMBS30 March) and 26014630 (16 Apr, UMBS15 April). | L. Shaw | 2026-03-09 |
| TC-11 | FR-07 | Pull-through | Base pull-through | Compare BASE\_PT for all loans. Closed loans at 1.00. | PullThrough table value by group and stage for 202 locked loans. 1.00 for 52 closed loans. | BASE\_PT agrees on all 254. | 0 of 254 differ | Pass |   | RTR and COR both take the REFI row. | L. Shaw | 2026-03-09 |
| TC-12 | FR-08 | Pull-through | Rate-adjusted pull-through | Compare FINAL\_PT for all locked loans. | FR-08 for all 202 locked loans in Loan\_Detail, MOVE not rounded. | FINAL\_PT agrees on all 202. | 0 of 202 differ | Pass |   | Base case only. The pull-through under each rate shock fails in TC-28. | L. Shaw | 2026-03-09 |
| TC-13 | FR-08 | Pull-through | Floor and cap | Check FINAL\_PT on every loan that reaches the floor or the cap. | Floor: 990012 (0.0300) and 990013 (0.0440) held at 0.0500.<br>Cap: 990014 (0.9900) and 990015 (1.0072) held at 0.9800. | 990012 and 990013: 0.0500.<br>990014 and 990015: 0.9800. | 0 of 4 differ | Pass |   | Covers the HPE-D003 retest. | L. Shaw | 2026-03-09 |
| TC-14 | FR-09 | Valuation | Loan price | Compare LOAN\_PRICE for all loans. | FR-09 for all 254 loans. Example 990018: 101.1406 + 0.000 x 3.25 = 101.1406. | 220 agree. All 34 CONV15 loans are wrong. Example 990018: 101.2500. | 34 of 254 differ, largest 0.4531 | Fail | HPE-D007 | Caused by the wrong coupon and excess. With RC2's own coupon and excess the FR-09 formula gives RC2's price, so CR-05 itself works. | L. Shaw | 2026-03-09 |
| TC-15 | FR-10 | Valuation | Duration and convexity | Compare EFF\_DUR and EFF\_CONVEX for all loans, including note rates outside the end nodes. | FR-10 interpolation for all 254 loans. | EFF\_DUR and EFF\_CONVEX agree on all 254. | 0 of 254 differ | Pass |   | Pass on all loans present. The flat extension is not exercised: no loan in the pack has a note rate outside its end nodes. 990013 sits on the top GN2\_30 node (7.000). Add cases for RC3. | L. Shaw | 2026-03-09 |
| TC-16 | FR-11 | Valuation | Loan DV01 | Compare LOAN\_DV01 for all loans. | FR-11 for all 254 loans. Example 26019016: 113.51. | 220 agree. All 34 CONV15 loans are outside \$0.01. Example 26019016: 113.06. | 34 of 254 differ, largest \$0.45 | Fail | HPE-D007 | Small per loan. Follows from LOAN\_PRICE. | L. Shaw | 2026-03-09 |
| TC-17 | FR-11 | Valuation | TBA equivalent | Compare TBA\_EQUIV for all loans. | FR-11 for all 254 loans. Example 26011893: 441,116. | 220 agree. All 34 CONV15 loans are outside \$1. Example 26011893: 371,646. | 34 of 254 differ, largest \$69,470 | Fail | HPE-D007 | Large on the 11 loans with the wrong coupon, because the TBA duration is for the wrong coupon too. | L. Shaw | 2026-03-09 |
| TC-18 | FR-12 | Trades | Open and settled status, signed par | Compare POSITION\_STATUS and SIGNED\_PAR for all trades. | 50 OPEN and 5 SETTLED (all February). SIGNED\_PAR positive on the 5 open BUY trades, negative on the 45 open SELL trades.<br>Total -75,000,000. | Status and SIGNED\_PAR agree on all 55.<br>Total -75,000,000. | 0 of 55 differ | Pass |   | Part of the HPE-D002 retest. No trade settles on 27 Feb, so the same-day rule in FR-12 is not exercised. | L. Shaw | 2026-03-09 |
| TC-19 | FR-13 | Trades | Trade DV01 | Compare TRADE\_DV01 for all trades. | FR-13 for all 55 trades. Total -29,619.77. | TRADE\_DV01 agrees on all 55. Total -29,619.79. | 0 of 55 differ (0.02 rounding in total) | Pass |   | Part of the HPE-D002 retest. BUY trades are positive. | L. Shaw | 2026-03-09 |
| TC-20 | FR-13 | Trades | Trade mark-to-market | Compare MTM for all trades and in total. | Total -137,929.69.<br>T26-08962 BUY: 1,406.25<br>T26-08989 BUY: -781.25<br>T26-08992 BUY: 2,109.38<br>T26-08997 BUY: 781.25<br>T26-08998 BUY: -468.75 | Total -144,023.42.<br>T26-08962 BUY: -1,406.25<br>T26-08989 BUY: 781.25<br>T26-08992 BUY: -2,109.38<br>T26-08997 BUY: -781.25<br>T26-08998 BUY: 468.75 | 5 of 55 trades have the wrong sign.<br>Total -6,093.73 | Fail | HPE-D002 | All 45 open SELL trades and the 5 settled trades agree. Same fault as HPE-D002, so that defect is reopened. | L. Shaw | 2026-03-09 |
| TC-21 | FR-14 | Position | Loan balances and TBA equivalent | Compare gross locked, PT-adjusted locked, closed and loan TBA equivalent, each row and TOTAL. | TOTAL: gross locked 98,602,750; PT-adjusted 69,967,426; closed 24,517,700; loan TBA equivalent 87,415,144. 11 rows. | TOTAL: gross locked 96,832,000; PT-adjusted 68,397,908; closed 24,517,700; loan TBA equivalent 85,566,115. 12 rows. | Gross locked -1,770,750<br>PT-adjusted -1,569,518<br>Closed 0<br>TBA equivalent -1,849,029 | Fail | HPE-D005,<br>HPE-D007 | Wrong rows: UMBS30 5.5, GN2\_30 5.5 and all UMBS15 rows. RC2 shows a UMBS15 4.0 row (702,500 of loans) that should not exist. All rows in Cmp\_Reports, A2. | L. Shaw | 2026-03-09 |
| TC-22 | FR-14 | Position | Hedge par | Compare HEDGE\_PAR, each row and TOTAL. | TOTAL -75,000,000. Each row in Calc\_Reports, A. | TOTAL -75,000,000. All rows agree. | 0 | Pass |   |   | L. Shaw | 2026-03-09 |
| TC-23 | FR-14 | Position | Net TBA equivalent and net DV01 | Compare NET\_TBA\_EQUIV, LOAN\_DV01, HEDGE\_DV01 and NET\_DV01, each row and TOTAL. | TOTAL: net TBA equivalent 12,415,144; loan DV01 34,312.83; hedge DV01 -29,619.77; net DV01 4,693.06. | TOTAL: net TBA equivalent 10,566,115; loan DV01 33,715.87; hedge DV01 -29,619.77; net DV01 4,096.10. | Net TBA equivalent -1,849,029<br>Loan DV01 -596.96<br>Hedge DV01 0.00<br>Net DV01 -596.96 | Fail | HPE-D005,<br>HPE-D007 | HEDGE\_DV01 agrees on every row. D005 and D007 explain the whole difference (Cmp\_RootCause, tables 2 and 3). | L. Shaw | 2026-03-09 |
| TC-24 | FR-14 | Position | Report agrees with detail | Add up RC2 Loan\_Detail and Trade\_Detail and compare with the RC2 Position Report. Allow \$1 per loan for display rounding. | RC2 report equals the sum of RC2 detail, within \$1 per loan. | All 12 rows and TOTAL agree. Largest gap \$3 on a balance and \$0.03 on a DV01. | Within allowance | Pass |   | This shows the report adds up, not that it is right. Detail and report share the same defects. TOTAL coverage is tested in TC-25. | L. Shaw | 2026-03-09 |
| TC-25 | FR-15 | Position | Coverage ratio | Compare COVERAGE, each row and TOTAL. | TOTAL 0.8580<br>UMBS30 5.5: 0.9237<br>UMBS15 4.5: 0.8228<br>UMBS15 5.0: 0.6056<br>GN2\_30 5.5: 0.8519<br>Other rows in Calc\_Reports, A. | TOTAL 0.5447<br>UMBS30 5.5: 0.9541<br>UMBS15 4.5: 0.5680<br>UMBS15 5.0: 0.8741<br>GN2\_30 5.5: 0.8778<br>Other rows agree. | TOTAL -0.3133<br>UMBS30 5.5: +0.0304<br>UMBS15 4.5: -0.2548<br>UMBS15 5.0: +0.2685<br>GN2\_30 5.5: +0.0259 | Fail | HPE-D008,<br>HPE-D005,<br>HPE-D007 | TOTAL is the simple average of the 12 row ratios (D008). FR-15 applied to RC2's own totals gives 0.8765. The row differences come from D005 and D007. | L. Shaw | 2026-03-09 |
| TC-26 | FR-16 | Position | Month ladder | Compare all instrument and month cells. | Loan TBA equivalent:<br>UMBS30 2026-03: 17,738,113<br>UMBS15 2026-03: 3,105,117<br>UMBS15 2026-04: 3,521,824<br>UMBS15 2026-05: 1,006,336<br>GN2\_30 2026-03: 9,194,359 | Loan TBA equivalent:<br>UMBS30 2026-03: 16,882,917<br>UMBS15 2026-03: 2,714,364<br>UMBS15 2026-04: 3,401,417<br>UMBS15 2026-05: 895,065<br>GN2\_30 2026-03: 8,822,956 | 5 of 12 loan cells, and the 5 net cells:<br>UMBS30 03: -855,196<br>UMBS15 03: -390,753<br>UMBS15 04: -120,407<br>UMBS15 05: -111,271<br>GN2\_30 03: -371,403 | Fail | HPE-D005,<br>HPE-D007 | Hedge par agrees in all 12 cells. UMBS15 March net changes sign: expected +355,117, RC2 -35,636. | L. Shaw | 2026-03-09 |
| TC-27 | FR-17 | Limits | Limit utilization and status | Compare NET\_DV01, UTILIZATION and STATUS for the three instruments and TOTAL. | UMBS30: 2,034.65; 0.6782; OK<br>UMBS15: 894.36; 1.0522; BREACH<br>GN2\_30: 1,764.05; 0.8820; WARNING<br>TOTAL: 4,693.06; 0.8533; WARNING | UMBS30: 1,661.75; 0.5539; OK<br>UMBS15: 821.18; 0.9661; WARNING<br>GN2\_30: 1,613.18; 0.8066; WARNING<br>TOTAL: 4,096.10; 0.7447; OK | UMBS30: -372.90; -0.1243<br>UMBS15: -73.18; -0.0861<br>GN2\_30: -150.87; -0.0754<br>TOTAL: -596.96; -0.1086<br>Status wrong on UMBS15 and TOTAL | Fail | HPE-D005,<br>HPE-D007 | RC2 misses a UMBS15 breach and a TOTAL warning. Its status is right for its own (wrong) utilization. The breach is on the test pack; without the 20 QA loans UMBS15 is at 89.7% (Calc\_Reports, C memo). | L. Shaw | 2026-03-09 |
| TC-28 | FR-18 | Scenario | Locked pipeline | Compare all four shocks. | -50 bp: 902,938<br>-25 bp: 543,642<br>+25 bp: -750,506<br>+50 bp: -1,711,343 | -50 bp: 1,080,647<br>-25 bp: 584,636<br>+25 bp: -673,262<br>+50 bp: -1,435,150 | -50 bp: +177,709<br>-25 bp: +40,994<br>+25 bp: +77,244<br>+50 bp: +276,193 | Fail | HPE-D009,<br>HPE-D005,<br>HPE-D007 | Main cause is D009: FINAL\_PT is held fixed under each shock. Effect of each defect in Cmp\_RootCause, table 5. | L. Shaw | 2026-03-09 |
| TC-29 | FR-18 | Scenario | Closed loans | Compare all four shocks. | -50 bp: 362,200<br>-25 bp: 197,541<br>+25 bp: -230,421<br>+50 bp: -493,724 | -50 bp: 362,138<br>-25 bp: 197,508<br>+25 bp: -230,387<br>+50 bp: -493,651 | -50 bp: -62<br>-25 bp: -33<br>+25 bp: +34<br>+50 bp: +73 | Fail | HPE-D007 | Wrong LOAN\_PRICE on the 7 closed CONV15 loans. All four differences are outside \$10. | L. Shaw | 2026-03-09 |
| TC-30 | FR-18 | Scenario | TBA hedges | Compare all four shocks. | -50 bp: -1,281,016<br>-25 bp: -690,501<br>+25 bp: 790,487<br>+50 bp: 1,680,961 | -50 bp: -1,281,016<br>-25 bp: -690,501<br>+25 bp: 790,487<br>+50 bp: 1,680,961 | 0 at all four shocks | Pass |   | BUY trades carry the right sign here. | L. Shaw | 2026-03-09 |
| TC-31 | FR-18 | Scenario | Net result | Compare all four shocks. | -50 bp: -15,877<br>-25 bp: 50,681<br>+25 bp: -190,440<br>+50 bp: -524,106 | -50 bp: 161,770<br>-25 bp: 91,644<br>+25 bp: -113,161<br>+50 bp: -247,841 | -50 bp: +177,647<br>-25 bp: +40,963<br>+25 bp: +77,279<br>+50 bp: +276,265 | Fail | HPE-D009,<br>HPE-D005,<br>HPE-D007 | At -50 bp RC2 reports a gain where the correct result is a loss. At +50 bp it reports less than half the loss. | L. Shaw | 2026-03-09 |
| TC-32 | NF-01 | Controls | Run log content | Check the R-000214 log entry against the NF-01 list, field by field. | All NF-01 items present, including PARAMETER\_SET\_VERSION = UAT-20260227-P04. | Present: run ID, engine version, user ID, start and end time, pipeline and trade file names with counts (342, 55), parameter file name, as-of date, completion status.<br>Missing: PARAMETER\_SET\_VERSION. | 1 item missing | Fail | HPE-D010 | R-000216 has the same gap. | L. Shaw | 2026-03-09 |
| TC-33 | NF-02 | Controls | Run time | Elapsed time of R-000216 against the 5 minute limit. | No more than 5 min 00 s for 10,000 records. | 3 min 41 s (15:22:05 to 15:25:46), COMPLETED, 10,000 records. | 1 min 19 s under the limit | Pass |   | Based on the log entry only. The output was discarded. | L. Shaw | 2026-03-09 |
| TC-34 | NF-03 | Controls | Time zone | Check times on Run\_Log and Position\_Report. | Pacific time, shown as PST for 5 March 2026. | Run\_Log start and end times and the Position\_Report header show PST. The report time equals the run end time (14:07:31). | None | Pass |   | Covers the HPE-D004 retest. Both runs were before clocks changed on 8 March; check that RC3 runs show PDT. | L. Shaw | 2026-03-09 |

**Sheet: Defect Log**

| Defect ID | Found in | TC | Req | Severity | Title | Description and steps to reproduce | Expected | Actual | Impact on users | Raised by | Date raised | Developer note | Status | Retest build | Retest result |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HPE-D001 | RC1 | TC-06 | FR-04 | Sev 2 | VA30 loans not mapped | All VA30 loans went to Exceptions as E03. Reproduce: any LOCKED VA30 record. | INSTRUMENT = GN2\_30 | E03, Product not TBA-eligible | VA pipeline missing from the GN2\_30 position. | L. Shaw | 2026-02-17 | Product map corrected. | Closed | RC2 | Pass |
| HPE-D002 | RC1 | TC-18 | FR-12, FR-13 | Sev 2 | BUY trades carried as sells | SIGNED\_PAR, TRADE\_DV01 and MTM all take the SELL sign on BUY trades. Reproduce: any open BUY trade. | Positive par and DV01; MTM = par x (market - trade price)/100 | Negative par and DV01; MTM sign reversed | Hedge position overstated short by twice the BUY par. Trade P&amp;L wrong on BUYs. | L. Shaw | 2026-02-17 | Sign applied from SIDE at trade load. | Reopened | RC2 | Fail |
| HPE-D003 | RC1 | TC-13 | FR-08 | Sev 2 | Pull-through floor not applied | Refinance loans with a large fall in rates since lock show FINAL\_PT below 0.05. Reproduce: loans 990012 and 990013. | FINAL\_PT = 0.0500 on both | 0.0300 and 0.0440 | Position slightly understated; negative values possible. | L. Shaw | 2026-02-18 | Floor and cap now applied after the adjustment. | Closed | RC2 | Pass |
| HPE-D004 | RC1 | TC-34 | NF-03 | Sev 4 | Times shown in UTC | Report header and run log show UTC. | Pacific time | UTC | Confusing on late-day runs. | D. Cooper | 2026-02-19 | Converted to local time. | Closed | RC2 | Pass |
| HPE-D005 | RC2 | TC-04 | FR-02 | Sev 2 | Locks expiring on the as-of date are excluded | 1. Run the UAT pack, AS\_OF\_DATE 2026-02-27 (R-000214).<br>2. Look up 990001, 990002, 990003 and 990004. All are LOCKED with LOCK\_EXP\_DATE 2026-02-27 and meet no other exception condition.<br>3. All four are in Exceptions as E02.<br>Locks that expired on 26 Feb are correctly E02. RC2 behaves as … | Four loans in Loan\_Detail, no E02.<br>FINAL\_PT / LOAN\_DV01:<br>990001: 0.9572 / 187.77<br>990002: 0.8072 / 185.14<br>990003: 0.9596 / 150.87<br>990004: 0.8312 / 67.60<br>Other fields: Cmp\_RootCause, table 1. | All four in Exceptions: E02, Lock expired. Not in Loan\_Detail. | Position too small on any day a lock expires. In this run: LOAN\_AMT 1,770,750, net DV01 591.37 and TBA equivalent 1,454,285 missing. Enough to hide a UMBS15 limit breach (105.2% shown as 96.6%) and a TOTAL warning (85.3% shown as 74.5%). | L. Shaw | 2026-03-09 |   | Open |   |   |
| HPE-D006 | RC2 | TC-05 | FR-03 | Sev 3 | Highest reason code reported instead of lowest | 1. Run the UAT pack (R-000214).<br>2. Look up records that meet more than one condition: 26010874, 26012353, 26017108, 26017981, 26021007, 990006, 990007, 990008, 990011.<br>3. REASON\_CODE is the highest-numbered condition on all 9.<br>This is what happens if each rule overwrites the one before … | 26010874: E01<br>26012353: E03<br>26017108: E01<br>26017981: E01<br>26021007: E03<br>990006: E01<br>990007: E02<br>990008: E03<br>990011: E03 | 26010874: E03<br>26012353: E05<br>26017108: E03<br>26017981: E03<br>26021007: E05<br>990006: E03<br>990007: E03<br>990008: E04<br>990011: E05 | Exception counts by code are wrong and staff are pointed to the wrong reason, e.g. cancelled loans shown as ineligible product. No position figure is affected. | L. Shaw | 2026-03-09 |   | Open |   |   |
| HPE-D007 | RC2 | TC-08 | FR-05 | Sev 2 | CONV15 uses the wrong MIN\_SPREAD | 1. Run the UAT pack (R-000214).<br>2. Compare COUPON and EXCESS on any CONV15 loan, e.g. 990018 (NOTE\_RATE 5.500) and 26010964 (5.375).<br>3. All 34 CONV15 loans have the wrong EXCESS. 11 also have COUPON 0.5 too low: 26011505, 26011693, 26011893, 26013679, 26014494, 26018109, 26018479, 26020414, … | 990018: net 5.000, coupon 5.0, excess 0.000, price 101.1406, TBA equivalent 216,678.<br>26010964: net 4.875, coupon 4.5, excess 0.375, price 101.4062.<br>All 34 loans: Cmp\_RootCause, table 9. | 990018: coupon 4.5, excess 0.375, price 101.2500, TBA equivalent 182,557.<br>26010964: coupon 4.5, excess 0.250, price 101.0000. | UMBS15 hedges would be placed in the wrong coupons. UMBS15 loan TBA equivalent is 394,745 too low on these loans. Coverage is wrong on UMBS15 4.5 (56.8%, should be 82.3%) and 5.0 (87.4%, should be 60.6%, partly D005). The report shows a UMBS15 4.0 row that should not exist. | L. Shaw | 2026-03-09 |   | Open |   |   |
| HPE-D008 | RC2 | TC-25 | FR-15 | Sev 2 | TOTAL coverage is an average of the rows | 1. Open Position\_Report from R-000214.<br>2. Average COVERAGE over the 12 instrument/coupon rows: 0.5447.<br>3. This equals the TOTAL row. The 4 rows with no hedge count as zero and pull it down.<br>FR-15 requires -HEDGE\_PAR / LOAN\_TBA\_EQUIV on the TOTAL row.<br>Fails TC-25. | 0.8580 on the correct position.<br>On RC2's own totals: 75,000,000 / 85,566,115 = 0.8765. | 0.5447 | The headline hedge ratio reads 54% when the book is 86% covered. A desk acting on it could sell TBAs it does not need. | L. Shaw | 2026-03-09 |   | Open |   |   |
| HPE-D009 | RC2 | TC-28 | FR-18 | Sev 2 | Pull-through not reworked in rate shocks | 1. Take the locked loans in RC2 Loan\_Detail (R-000214).<br>2. Apply the FR-18 formula with FINAL\_PT held at its base value for every shock.<br>3. The sums equal the RC2 LOCKED\_PIPELINE column to within \$1 at all four shocks.<br>FR-18 requires FR-08 to be worked again for each shock, with the shock … | 26011005, PT(shock) and change in value:<br>-50 bp: 0.2768, 4,480<br>-25 bp: 0.3968, 3,423<br>+25 bp: 0.6368, -6,175<br>+50 bp: 0.7568, -15,488<br>Locked pipeline totals:<br>-50 bp: 902,938<br>-25 bp: 543,642<br>+25 bp: -750,506<br>+50 bp: -1,711,343 | 26011005 with PT held at 0.5168:<br>-50 bp: 8,364<br>-25 bp: 4,458<br>+25 bp: -5,011<br>+50 bp: -10,576<br>Locked pipeline totals:<br>-50 bp: 1,080,647<br>-25 bp: 584,636<br>+25 bp: -673,262<br>+50 bp: -1,435,150 | Fallout and extra pull-through are left out, so rate risk is understated. Net result at -50 bp: RC2 +161,770, correct -15,877. At +50 bp: RC2 -247,841, correct -524,106. D005 and D007 account for a smaller part (Cmp\_RootCause, table 5). | L. Shaw | 2026-03-09 |   | Open |   |   |
| HPE-D010 | RC2 | TC-32 | NF-01 | Sev 3 | Run log has no parameter set version | 1. Open Run\_Log for R-000214.<br>2. Compare the columns with the NF-01 list.<br>3. There is no PARAMETER\_SET\_VERSION field. R-000216 is the same.<br>Fails TC-32. | PARAMETER\_SET\_VERSION = UAT-20260227-P04, from the Control tab of the parameter file. | Field absent. Only the parameter file name is logged. | Model Risk cannot confirm which parameter set a run used if a file is reissued under the same name. | L. Shaw | 2026-03-09 |   | Open |   |   |

… (more columns in the original file)

**Sheet: Summary**

| Cycle 2 summary |   |   |
|---|---|---|
| Cases planned | 34 |   |
| Pass | 17 |   |
| Fail | 17 |   |
| Blocked | 0 |   |
| Not yet run | 0 |   |
| Pass rate | 0.5 |   |
| Open defects | Count | Counts status Open and Reopened |
| Sev 1 | 0 |   |
| Sev 2 | 5 |   |
| Sev 3 | 2 |   |
| Sev 4 | 0 |   |
| Exit criterion | Met? (Yes/No) | Basis |
| 1. All cases executed | Yes | 34 of 34 run. None blocked. Four rules could not be exercised because the pack has no such record; see the note on RC3 below. |
| 2. No open Sev 1 or Sev 2 defect | No | Five open Sev 2 defects: HPE-D002 (reopened), D005, D007, D008, D009. No Sev 1. |
| 3. At least 95% of cases passed | No | 17 of 34 passed, 50.0%. |
| 4. All Cycle 1 defects retested and closed | No | All four retested. D001, D003 and D004 closed. D002 failed and is reopened. |
| Tester recommendation | Accept / Accept with conditions / Return for RC3 | Reason |
|   | Return for RC3 | RC2 does not meet exit criteria 2, 3 and 4 and should not be accepted. The errors are in the figures the desk hedges from:<br>- It misses a UMBS15 limit breach (105.2%, shown as 96.6% WARNING) and a TOTAL warning (85.3%, shown as 74.5% OK).<br>- Total net DV01 is 4,096, correct 4,693. Total … |
| Sign-off | Name | Date |
| Test execution | Liam Shaw | 2026-03-09 |
| Quantitative review | Samantha Castillo |   |
| Business owner | Raymond Howell |   |
| Model Risk | Christopher Rice |   |
| Key figures, 27 February test pack | Correct | RC2 reported |
| Total net DV01 (\$) | 4693.06 | 4096.1 |
| UMBS15 limit use and status | 105.2% BREACH | 96.6% WARNING |
| GN2\_30 limit use and status | 88.2% WARNING | 80.7% WARNING |
| UMBS30 limit use and status | 67.8% OK | 55.4% OK |
| TOTAL limit use and status | 85.3% WARNING | 74.5% OK |
| Total coverage | 0.858 | 0.5447 |
| Loan TBA equivalent (\$) | 87,415,144.26 | 85566115 |
| Net scenario result, -50 bp (\$) | -15877 | 161770 |
| Net scenario result, +50 bp (\$) | -524106 | -247841 |
| TBA mark-to-market (\$) | -137930 | -144023 |
| For the RC3 cycle |   |   |
| Rerun all 34 cases on the same pack. The open defects touch position, limits, scenarios and P&amp;L, so a retest of the failed cases alone is not enough. |   |   |
| Fix D005 and D007 together with a check on limit status. With only D005 fixed UMBS15 correctly shows BREACH; with only D007 fixed it still shows WARNING (Cmp\_RootCause, table 4). |   |   |
| Add records for rules this pack does not reach: blank LOAN\_AMT (FR-01), note rate outside the end nodes (FR-10), trade settling on the as-of date (FR-12), and a run after 8 March to show PDT (NF-03). |   |   |
| The UMBS15 breach is on the test pack, which includes 20 artificial QA loans. Without them UMBS15 is at 89.7%. It is evidence of an engine fault, not a report on the live book. |   |   |

**Sheet: Calc\_Guide**

| Expected-value calculations: guide |   |
|---|---|
| How the expected values in the Test Cases tab were worked, and where each step is. |   |
| Tabs |   |
| Calc\_Params | Parameter file values, with named ranges used by the formulas. |
| Calc\_Loans | Every pipeline record: exception tests, then mapping, pull-through, price, DV01, TBA equivalent and scenario change. |
| Calc\_Trades | Every TBA trade: status, signed par, DV01, MTM and scenario change. |
| Calc\_Reports | Expected Position Report, month ladder, limits, scenarios and load controls. |
| Calc\_Example | The FRS Appendix A loan run through the same formulas. All 14 published figures agree. |
| Cmp\_Loans | RC2 Loan\_Detail less expected, loan by loan. Supports TC-06 to TC-17. |
| Cmp\_Exceptions | RC2 reason codes against expected. Supports TC-03 to TC-05. |
| Cmp\_Trades | RC2 Trade\_Detail less expected. Supports TC-18 to TC-20. |
| Cmp\_Reports | RC2 reports less expected, and RC2 report against RC2 detail. Supports TC-21 to TC-31. |
| Cmp\_RootCause | Splits each reporting error by defect and shows that the logged defects explain the RC2 figures. |
| How to read them |   |
| Colours | Blue = value copied from an input file or from RC2. Black = formula. Shaded = outside tolerance. |
| Independence | Calc\_ tabs use only the test pack and the FRS. RC2 output appears only in the Cmp\_ tabs. |
| Tracing a figure | Example, UMBS15 utilization: Calc\_Reports section C sums column NET\_DV01 in section A, which sums LOAN\_DV01 in Calc\_Loans and TRADE\_DV01 in Calc\_Trades. |
| Where each requirement is worked |   |
| FR-01 to FR-03 | Calc\_Loans, E01 to IN\_POSITION. All five conditions are tested on every record; EXP\_CODE takes the lowest. |
| FR-04 to FR-06 | INSTRUMENT to SETTLE\_MONTH. Coupon = INT(NET x 2)/2. Rates are in eighths, so exact half points carry no rounding error. |
| FR-07, FR-08 | PT\_KEY to PT\_ADJ\_BAL. PT\_BEFORE\_LIMITS shows the value before floor and cap. |
| FR-09 to FR-11 | TBA\_PRICE to TBA\_EQUIV. LOWER\_NODE and NODE\_WEIGHT show the interpolation; the rate is first held within the end nodes. |
| FR-12, FR-13 | Calc\_Trades. |
| FR-14 to FR-17 | Calc\_Reports, sections A to C. |
| FR-18 | PT(shock) and CHANGE(shock) in Calc\_Loans, CHANGE(shock) in Calc\_Trades, summed in Calc\_Reports section D. |
| Judgments made |   |
| Rounding | RC2 figures are compared as displayed. FR-19 tolerances already allow for this. A further 0.0000001 is allowed for floating-point noise. |
| Rows with no hedge | Coverage is 0 where HEDGE\_PAR is 0, as the FR-15 formula gives. |
| Loan-level scope | As the Read Me says, loan-level cases cover the 254 loans in RC2 Loan\_Detail. Report-level cases use all 258 expected loans. |
| Root causes | Causes in the Defect Log are inferred from output. The source code was not seen. |
| Checks done |   |
| Appendix A | See Calc\_Example. |
| Second calculation | The expected values were also worked in a separate script. It agrees with these tabs on every loan, trade and report figure. |
| Root-cause check | After applying the logged defects, the largest residual on any position, DV01 or scenario figure is about \$1, which is display rounding. |

**Sheet: Calc\_Params**

| Parameters used |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Copied unchanged from UAT\_market\_params\_20260227.xlsx (PARAMETER\_SET\_VERSION UAT-20260227-P04). Blue = input value. Black = lookup key or formula. Named ranges are given in each heading. |   |   |   |   |   |   |
| Control |   |   |   |   |   |   |
| PARAMETER | VALUE | Named range |   |   |   |   |
| PARAMETER\_SET\_VERSION | UAT-20260227-P04 |   |   |   |   |   |
| AS\_OF\_DATE | 2026-02-27 | AsOf |   |   |   |   |
| DELIVERY\_LAG\_LOCKED | 10 | LagLocked |   |   |   |   |
| DELIVERY\_LAG\_CLOSED | 5 | LagClosed |   |   |   |   |
| PT\_FLOOR | 0.05 | PtFloor |   |   |   |   |
| PT\_CAP | 0.98 | PtCap |   |   |   |   |
| LIMIT\_WARNING\_PCT | 0.8 | WarnPct |   |   |   |   |
| Products (named ranges Prod\_...) |   |   |   |   |   |   |
| PRODUCT | ELIGIBLE | INSTRUMENT | MIN\_SPREAD | BUYUP\_MULT | CURRENT\_MKT\_RATE |   |
| CONV30 | Y | UMBS30 | 0.625 | 4 | 6.125 |   |
| CONV15 | Y | UMBS15 | 0.5 | 3.25 | 5.5 |   |
| FHA30 | Y | GN2\_30 | 0.25 | 3.5 | 5.875 |   |
| VA30 | Y | GN2\_30 | 0.25 | 3.5 | 5.875 |   |
| ARM5/6 | N |   |   |   |   |   |
| ARM7/6 | N |   |   |   |   |   |
| JUMBO30 | N |   |   |   |   |   |
| Pull-through (named ranges PT\_...) |   |   |   |   |   |   |
| KEY (group\|stage) | PT\_GROUP | STAGE | BASE\_PT | SLOPE\_PER\_25BP |   |   |
| PUR\|APP | PUR | APP | 0.62 | 0.04 |   |   |
| PUR\|SUB | PUR | SUB | 0.71 | 0.04 |   |   |
| PUR\|APR | PUR | APR | 0.83 | 0.04 |   |   |
| PUR\|CTC | PUR | CTC | 0.93 | 0.04 |   |   |
| PUR\|DOC | PUR | DOC | 0.97 | 0.04 |   |   |
| REFI\|APP | REFI | APP | 0.45 | 0.12 |   |   |
| REFI\|SUB | REFI | SUB | 0.56 | 0.12 |   |   |
| REFI\|APR | REFI | APR | 0.7 | 0.12 |   |   |
| REFI\|CTC | REFI | CTC | 0.86 | 0.12 |   |   |
| REFI\|DOC | REFI | DOC | 0.94 | 0.12 |   |   |
| TBA prices (named ranges Px\_...) |   |   |   |   |   |   |
| KEY (instrument\|coupon) | INSTRUMENT | COUPON | 2026-03 | 2026-04 | 2026-05 | 2026-06 |
| UMBS30\|4.5 | UMBS30 | 4.5 | 97.5156 | 97.4219 | 97.3281 | 97.2344 |
| UMBS30\|5 | UMBS30 | 5 | 99.5938 | 99.4688 | 99.3438 | 99.2188 |
| UMBS30\|5.5 | UMBS30 | 5.5 | 101.172 | 101.016 | 100.859 | 100.703 |
| UMBS30\|6 | UMBS30 | 6 | 102.422 | 102.234 | 102.047 | 101.859 |
| UMBS30\|6.5 | UMBS30 | 6.5 | 103.609 | 103.391 | 103.172 | 102.953 |
| UMBS15\|4 | UMBS15 | 4 | 98.7188 | 98.5938 | 98.4688 | 98.3438 |
| UMBS15\|4.5 | UMBS15 | 4.5 | 100.188 | 100.031 | 99.875 | 99.7188 |
| UMBS15\|5 | UMBS15 | 5 | 101.328 | 101.141 | 100.953 | 100.766 |
| UMBS15\|5.5 | UMBS15 | 5.5 | 102.156 | 101.938 | 101.719 | 101.5 |
| GN2\_30\|4.5 | GN2\_30 | 4.5 | 97.7969 | 97.7344 | 97.6719 | 97.6094 |
| GN2\_30\|5 | GN2\_30 | 5 | 99.7188 | 99.625 | 99.5312 | 99.4375 |
| GN2\_30\|5.5 | GN2\_30 | 5.5 | 101.047 | 100.922 | 100.797 | 100.672 |
| GN2\_30\|6 | GN2\_30 | 6 | 101.953 | 101.766 | 101.578 | 101.391 |
| GN2\_30\|6.5 | GN2\_30 | 6.5 | 102.797 | 102.578 | 102.359 | 102.141 |
| TBA duration and convexity (named ranges Risk\_...) |   |   |   |   |   |   |
| KEY (instrument\|coupon) | INSTRUMENT | COUPON | EFF\_DURATION | EFF\_CONVEXITY |   |   |
| UMBS30\|4.5 | UMBS30 | 4.5 | 6.42 | -95 |   |   |
| UMBS30\|5 | UMBS30 | 5 | 5.48 | -165 |   |   |
| UMBS30\|5.5 | UMBS30 | 5.5 | 4.31 | -228 |   |   |
| UMBS30\|6 | UMBS30 | 6 | 3.06 | -247 |   |   |
| UMBS30\|6.5 | UMBS30 | 6.5 | 2.08 | -196 |   |   |
| UMBS15\|4 | UMBS15 | 4 | 3.94 | -48 |   |   |
| UMBS15\|4.5 | UMBS15 | 4.5 | 3.52 | -83 |   |   |
| UMBS15\|5 | UMBS15 | 5 | 2.93 | -112 |   |   |
| UMBS15\|5.5 | UMBS15 | 5.5 | 2.31 | -118 |   |   |
| GN2\_30\|4.5 | GN2\_30 | 4.5 | 6.18 | -88 |   |   |

… (50 more rows in the original file)

**Sheet: Calc\_Loans**

| Expected values: all 342 pipeline records |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A-N are the pipeline file. All later columns are formulas. Position columns are blank for records that belong in Exceptions. Row 3 gives the FRS requirement; columns AT-BA use the shock (bp) in row 3. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   | FR-02 | FR-02 |
| LOAN\_ID | BRANCH | STATE | STATUS | PRODUCT | PURPOSE | STAGE | NOTE\_RATE | LOAN\_AMT | LOCK\_DATE | LOCK\_EXP\_DATE | MKT\_RATE\_AT\_LOCK | CLOSE\_DATE | COMMIT\_NO | E01 | E02 |
| 26010426 | 208 | CO | LOCKED | CONV30 | PUR | SUB | 5.875 | 569900 | 2026-02-06 | 2026-04-22 | 6.205 |   |   | 0 | 0 |
| 26010482 | 118 | WA | LOCKED | FHA30 | PUR | DOC | 6.125 | 468100 | 2026-02-06 | 2026-03-09 | 5.995 |   |   | 0 | 0 |
| 26010504 | 141 | CA | LOCKED | FHA30 | COR | SUB | 6.5 | 401000 | 2026-01-12 | 2026-02-26 | 5.925 |   |   | 0 | 1 |
| 26010552 | 107 | CA | LOCKED | CONV30 | PUR | APR | 6.5 | 510650 | 2026-01-23 | 2026-03-09 | 6.155 |   |   | 0 | 0 |
| 26010592 | 104 | CA | LOCKED | FHA30 | PUR | APR | 5.75 | 467750 | 2026-01-16 | 2026-03-04 | 5.89 |   |   | 0 | 0 |
| 26010603 | 170 | CA | LOCKED | VA30 | PUR | SUB | 6.375 | 640200 | 2026-01-16 | 2026-03-03 | 5.895 |   |   | 0 | 0 |
| 26010646 | 107 | CA | LOCKED | CONV30 | PUR | SUB | 6.125 | 592450 | 2026-01-16 | 2026-03-02 | 6.145 |   |   | 0 | 0 |
| 26010661 | 208 | CA | CLOSED | ARM5/6 | PUR | FND | 6.25 | 613900 | 2025-12-25 | 2026-02-23 | 5.945 | 2026-02-13 |   | 0 | 0 |
| 26010718 | 107 | OR | LOCKED | FHA30 | PUR | APP | 6.25 | 251250 | 2026-02-17 | 2026-04-03 | 5.965 |   |   | 0 | 0 |
| 26010772 | 170 | CA | LOCKED | FHA30 | PUR | APP | 6.25 | 684250 | 2026-02-11 |   | 5.985 |   |   | 0 | 0 |
| 26010782 | 156 | NV | CLOSED | CONV30 | PUR | FND | 6.375 | 485800 | 2026-01-09 | 2026-02-25 | 6.17 | 2026-02-23 |   | 0 | 0 |
| 26010805 | 141 | CA | LOCKED | VA30 | PUR | SUB | 6.5 | 720350 | 2026-02-06 | 2026-04-09 | 5.985 |   |   | 0 | 0 |
| 26010845 | 203 | WA | LOCKED | JUMBO30 | PUR | APR | 7 | 1425000 | 2026-02-26 | 2026-04-27 | 6.375 |   |   | 0 | 0 |
| 26010866 | 118 | ID | LOCKED | JUMBO30 | PUR | APR | 7 | 1110000 | 2026-02-03 | 2026-03-05 | 6.47 |   |   | 0 | 0 |
| 26010874 | 112 | AZ | CANCELLED | JUMBO30 | RTR | SUB | 6.625 | 1110000 | 2026-02-27 | 2026-04-06 | 6.365 |   |   | 1 | 0 |
| 26010895 | 101 | CA | LOCKED | FHA30 | PUR | APR | 5.375 | 379200 | 2026-01-15 | 2026-03-16 | 5.905 |   |   | 0 | 0 |
| 26010930 | 221 | OR | LOCKED | ARM7/6 | RTR | CTC | 5.875 | 403500 | 2026-01-16 | 2026-03-02 | 5.895 |   |   | 0 | 0 |
| 26010964 | 203 | UT | CLOSED | CONV15 | PUR | FND | 5.375 | 233750 | 2025-12-03 | 2026-02-16 | 5.705 | 2026-02-16 |   | 0 | 0 |
| 26010977 | 141 | CA | LOCKED | ARM7/6 | PUR | DOC | 6.625 | 395200 | 2026-02-04 | 2026-03-06 | 5.985 |   |   | 0 | 0 |
| 26011005 | 101 | CA | LOCKED | CONV30 | COR | SUB | 6 | 792500 | 2026-02-13 | 2026-03-31 | 6.215 |   |   | 0 | 0 |
| 26011014 | 101 | AZ | LOCKED | FHA30 | PUR | SUB | 6 | 334600 | 2026-02-25 | 2026-05-11 | 5.895 |   |   | 0 | 0 |
| 26011071 | 104 | AZ | LOCKED | CONV30 | RTR | APP | 6.25 | 545000 | 2025-12-12 | 2026-02-26 | 6.355 |   |   | 0 | 1 |
| 26011128 | 170 | CA | WITHDRAWN | VA30 | RTR | SUB | 6.625 | 705500 | 2026-02-02 | 2026-03-19 | 5.97 |   |   | 1 | 0 |
| 26011148 | 208 | CO | LOCKED | FHA30 | PUR | DOC | 6.25 | 287950 | 2025-12-24 | 2026-03-09 | 6.075 |   |   | 0 | 0 |
| 26011177 | 101 | WA | LOCKED | CONV30 | PUR | APR | 6.625 | 590650 | 2026-01-02 | 2026-03-04 | 6.24 |   |   | 0 | 0 |
| 26011211 | 215 | OR | CLOSED | JUMBO30 | COR | FND | 6.75 | 1110000 | 2026-01-09 | 2026-02-23 | 6.435 | 2026-02-20 |   | 0 | 0 |
| 26011260 | 215 | OR | LOCKED | CONV30 | PUR | SUB | 6.75 | 465250 | 2026-02-24 | 2026-04-10 | 6.175 |   |   | 0 | 0 |
| 26011312 | 156 | CA | LOCKED | CONV30 | PUR | DOC | 6.875 | 526100 | 2026-01-02 | 2026-03-05 | 6.24 |   |   | 0 | 0 |
| 26011336 | 101 | AZ | LOCKED | FHA30 | PUR | APP | 5.875 | 452350 | 2026-02-13 | 2026-04-16 | 5.985 |   |   | 0 | 0 |
| 26011374 | 118 | CA | LOCKED | CONV30 | PUR | DOC | 6.75 | 671000 | 2026-02-03 | 2026-03-05 | 6.21 |   |   | 0 | 0 |
| 26011405 | 133 | CA | WITHDRAWN | CONV30 | PUR | APR | 6.5 | 649100 | 2026-02-13 | 2026-03-16 | 6.22 |   |   | 1 | 0 |
| 26011420 | 156 | CA | LOCKED | FHA30 | PUR | SUB | 6 | 431000 | 2026-02-17 | 2026-04-03 | 5.965 |   |   | 0 | 0 |
| 26011425 | 156 | CA | LOCKED | CONV15 | COR | CTC | 5.625 | 230000 | 2026-02-06 | 2026-03-23 | 5.59 |   |   | 0 | 0 |
| 26011452 | 107 | AZ | CLOSED | VA30 | PUR | FND | 5.375 | 521400 | 2026-01-09 | 2026-02-24 | 5.915 | 2026-02-17 |   | 0 | 0 |
| 26011505 | 162 | ID | LOCKED | CONV15 | RTR | APR | 5.5 | 261500 | 2026-01-23 | 2026-03-26 | 5.525 |   |   | 0 | 0 |
| 26011549 | 104 | OR | CLOSED | CONV30 | PUR | FND | 6.25 | 547350 | 2026-01-09 | 2026-02-25 | 6.165 | 2026-02-20 |   | 0 | 0 |
| 26011596 | 215 | CA | LOCKED | CONV30 | PUR | APR | 6 | 275150 | 2026-02-13 | 2026-03-16 | 6.225 |   |   | 0 | 0 |
| 26011642 | 118 | AZ | LOCKED | CONV30 | PUR | APR | 6.125 | 549100 | 2026-02-02 | 2026-03-19 | 6.21 |   |   | 0 | 0 |
| 26011693 | 101 | CA | LOCKED | CONV15 | RTR | APR | 5.5 | 198000 | 2026-02-25 | 2026-03-27 | 5.525 |   |   | 0 | 0 |
| 26011698 | 156 | CA | LOCKED | CONV30 | PUR | SUB | 6.5 | 659050 | 2026-02-06 | 2026-03-23 | 6.215 |   |   | 0 | 0 |
| 26011752 | 203 | AZ | LOCKED | CONV30 | PUR | SUB | 6.25 | 577550 | 2026-01-23 | 2026-03-10 | 6.15 |   |   | 0 | 0 |
| 26011773 | 170 | CA | LOCKED | VA30 | PUR | APP | 6 | 749800 | 2026-01-29 | 2026-03-30 | 5.925 |   |   | 0 | 0 |
| 26011801 | 221 | CA | LOCKED | CONV30 | RTR | CTC | 6.125 | 421000 | 2026-01-30 | 2026-03-03 | 6.2 |   |   | 0 | 0 |
| 26011834 | 107 | AZ | LOCKED | CONV30 | PUR | APR | 5.875 | 664450 | 2026-02-06 | 2026-03-09 | 6.225 |   |   | 0 | 0 |
| 26011864 | 118 | AZ | LOCKED | VA30 | PUR | SUB | 6.5 | 684350 | 2026-02-20 | 2026-04-07 | 5.925 |   |   | 0 | 0 |
| 26011893 | 118 | CO | CLOSED | CONV15 | RTR | FND | 5.5 | 421000 | 2026-01-16 | 2026-03-02 | 5.555 | 2026-02-20 |   | 0 | 0 |
| 26011901 | 208 | ID | LOCKED | JUMBO30 | PUR | DOC | 6.875 | 1228800 | 2026-02-06 | 2026-03-09 | 6.465 |   |   | 0 | 0 |
| 26011948 | 104 | CA | CANCELLED | CONV30 | COR | APP | 6.375 | 359500 | 2026-02-27 | 2026-04-03 | 6.125 |   |   | 1 | 0 |
| 26011996 | 203 | AZ | CLOSED | VA30 | PUR | FND | 6 | 516200 | 2026-01-23 | 2026-02-23 | 5.91 | 2026-02-12 |   | 0 | 0 |
| 26012020 | 112 | CO | LOCKED | CONV30 | RTR | SUB | 6.5 | 704000 | 2026-02-09 | 2026-03-11 | 6.22 |   |   | 0 | 0 |
| 26012070 | 203 | CA | LOCKED | CONV30 | RTR | APR | 6.75 | 348500 | 2026-02-19 | 2026-04-20 | 6.175 |   |   | 0 | 0 |
| 26012131 | 118 | CA | LOCKED | CONV30 | PUR | CTC | 6.75 | 616500 | 2026-01-30 | 2026-03-02 | 6.195 |   |   | 0 | 0 |
| 26012158 | 104 | CA | CLOSED | CONV30 | PUR | FND | 6.5 | 484550 | 2026-01-23 | 2026-02-23 | 6.14 | 2026-02-13 |   | 0 | 0 |
| 26012201 | 118 | UT | LOCKED | CONV30 | RTR | APP | 6.75 | 712500 | 2026-01-30 | 2026-03-17 | 6.2 |   |   | 0 | 0 |
| 26012237 | 208 | UT | LOCKED | ARM5/6 | RTR | SUB | 6.125 | 508000 | 2026-01-15 | 2026-03-16 | 5.775 |   |   | 0 | 0 |
| 26012241 | 133 | NV | LOCKED | CONV15 | PUR | APR | 5.875 | 455000 | 2026-02-06 | 2026-03-09 | 5.585 |   |   | 0 | 0 |

… (286 more rows and more columns in the original file)

**Sheet: Calc\_Trades**

| Expected values: all 55 TBA trades |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A-I are the trade file. Later columns are formulas (FR-12, FR-13, FR-18). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| TRADE\_ID | TRADE\_DATE | SIDE | INSTRUMENT | COUPON | SETTLE\_MONTH | PAR | PRICE | DEALER | SETTLEMENT\_DATE | POSITION\_STATUS | SIGNED\_PAR | MKT\_PRICE | TBA\_DUR | TBA\_CVX | TRADE\_DV01 |
| T26-08844 | 2026-01-08 | SELL | UMBS30 | 5.5 | 2026-02 | 4000000 | 101.062 | DLR01 | 2026-02-12 | SETTLED | 0 |   |   |   | 0 |
| T26-08845 | 2026-01-12 | SELL | UMBS30 | 6 | 2026-02 | 2000000 | 102.336 | DLR11 | 2026-02-12 | SETTLED | 0 |   |   |   | 0 |
| T26-08848 | 2026-01-14 | SELL | UMBS30 | 6 | 2026-03 | 1000000 | 102.164 | DLR01 | 2026-03-12 | OPEN | -1000000 | 102.422 | 3.06 | -247 | -313.411 |
| T26-08849 | 2026-01-15 | SELL | UMBS15 | 5 | 2026-02 | 1500000 | 101.031 | DLR03 | 2026-02-18 | SETTLED | 0 |   |   |   | 0 |
| T26-08850 | 2026-01-16 | SELL | GN2\_30 | 6 | 2026-03 | 2500000 | 101.82 | DLR04 | 2026-03-19 | OPEN | -2500000 | 101.953 | 2.84 | -221 | -723.867 |
| T26-08851 | 2026-01-16 | SELL | GN2\_30 | 6 | 2026-03 | 1000000 | 101.984 | DLR04 | 2026-03-19 | OPEN | -1000000 | 101.953 | 2.84 | -221 | -289.547 |
| T26-08855 | 2026-01-16 | SELL | GN2\_30 | 6 | 2026-04 | 500000 | 101.398 | DLR01 | 2026-04-21 | OPEN | -500000 | 101.766 | 2.84 | -221 | -144.507 |
| T26-08856 | 2026-01-16 | SELL | GN2\_30 | 5 | 2026-04 | 1250000 | 99.2422 | DLR03 | 2026-04-21 | OPEN | -1250000 | 99.625 | 5.21 | -154 | -648.808 |
| T26-08859 | 2026-01-16 | SELL | UMBS30 | 5 | 2026-04 | 2000000 | 99.0234 | DLR04 | 2026-04-14 | OPEN | -2000000 | 99.4688 | 5.48 | -165 | -1090.18 |
| T26-08863 | 2026-01-16 | SELL | UMBS30 | 6 | 2026-04 | 2750000 | 101.969 | DLR03 | 2026-04-14 | OPEN | -2750000 | 102.234 | 3.06 | -247 | -860.302 |
| T26-08868 | 2026-01-16 | SELL | GN2\_30 | 5.5 | 2026-04 | 1000000 | 100.68 | DLR07 | 2026-04-21 | OPEN | -1000000 | 100.922 | 4.02 | -209 | -405.706 |
| T26-08870 | 2026-01-16 | SELL | UMBS30 | 5.5 | 2026-05 | 500000 | 100.617 | DLR03 | 2026-05-13 | OPEN | -500000 | 100.859 | 4.31 | -228 | -217.352 |
| T26-08871 | 2026-01-16 | SELL | GN2\_30 | 5.5 | 2026-02 | 2000000 | 100.562 | DLR11 | 2026-02-19 | SETTLED | 0 |   |   |   | 0 |
| T26-08875 | 2026-01-20 | SELL | UMBS30 | 6 | 2026-05 | 1000000 | 101.875 | DLR03 | 2026-05-13 | OPEN | -1000000 | 102.047 | 3.06 | -247 | -312.263 |
| T26-08877 | 2026-01-22 | SELL | UMBS30 | 5.5 | 2026-04 | 2000000 | 100.641 | DLR04 | 2026-04-14 | OPEN | -2000000 | 101.016 | 4.31 | -228 | -870.755 |
| T26-08879 | 2026-01-22 | SELL | UMBS30 | 6 | 2026-04 | 2500000 | 101.758 | DLR11 | 2026-04-14 | OPEN | -2500000 | 102.234 | 3.06 | -247 | -782.093 |
| T26-08884 | 2026-01-23 | SELL | GN2\_30 | 5.5 | 2026-03 | 500000 | 100.82 | DLR07 | 2026-03-19 | OPEN | -500000 | 101.047 | 4.02 | -209 | -203.104 |
| T26-08886 | 2026-01-23 | SELL | UMBS30 | 5.5 | 2026-05 | 1500000 | 100.57 | DLR07 | 2026-05-13 | OPEN | -1500000 | 100.859 | 4.31 | -228 | -652.056 |
| T26-08889 | 2026-01-23 | SELL | GN2\_30 | 6 | 2026-05 | 500000 | 101.164 | DLR03 | 2026-05-20 | OPEN | -500000 | 101.578 | 2.84 | -221 | -144.241 |
| T26-08890 | 2026-01-27 | SELL | UMBS15 | 5 | 2026-03 | 1750000 | 101.195 | DLR03 | 2026-03-17 | OPEN | -1750000 | 101.328 | 2.93 | -112 | -519.56 |
| T26-08894 | 2026-01-28 | SELL | UMBS30 | 5 | 2026-04 | 2000000 | 99.3047 | DLR04 | 2026-04-14 | OPEN | -2000000 | 99.4688 | 5.48 | -165 | -1090.18 |
| T26-08899 | 2026-01-28 | SELL | UMBS15 | 4.5 | 2026-04 | 500000 | 99.8359 | DLR04 | 2026-04-16 | OPEN | -500000 | 100.031 | 3.52 | -83 | -176.055 |
| T26-08900 | 2026-01-29 | SELL | UMBS30 | 5.5 | 2026-04 | 1500000 | 100.594 | DLR07 | 2026-04-14 | OPEN | -1500000 | 101.016 | 4.31 | -228 | -653.066 |
| T26-08903 | 2026-01-29 | SELL | UMBS30 | 5.5 | 2026-03 | 4250000 | 101.125 | DLR03 | 2026-03-12 | OPEN | -4250000 | 101.172 | 4.31 | -228 | -1853.22 |
| T26-08906 | 2026-01-29 | SELL | GN2\_30 | 5.5 | 2026-04 | 4250000 | 100.594 | DLR07 | 2026-04-21 | OPEN | -4250000 | 100.922 | 4.02 | -209 | -1724.25 |
| T26-08910 | 2026-01-30 | SELL | GN2\_30 | 6 | 2026-03 | 1000000 | 101.766 | DLR01 | 2026-03-19 | OPEN | -1000000 | 101.953 | 2.84 | -221 | -289.547 |
| T26-08911 | 2026-01-30 | SELL | UMBS30 | 5 | 2026-04 | 2500000 | 99.1875 | DLR07 | 2026-04-14 | OPEN | -2500000 | 99.4688 | 5.48 | -165 | -1362.72 |
| T26-08916 | 2026-02-04 | SELL | UMBS30 | 5.5 | 2026-04 | 3500000 | 100.805 | DLR11 | 2026-04-14 | OPEN | -3500000 | 101.016 | 4.31 | -228 | -1523.82 |
| T26-08917 | 2026-02-05 | SELL | GN2\_30 | 5 | 2026-03 | 750000 | 99.4766 | DLR04 | 2026-03-19 | OPEN | -750000 | 99.7188 | 5.21 | -154 | -389.651 |
| T26-08920 | 2026-02-05 | BUY | UMBS30 | 5.5 | 2026-02 | 4000000 | 101.195 | DLR04 | 2026-02-12 | SETTLED | 0 |   |   |   | 0 |
| T26-08925 | 2026-02-06 | SELL | UMBS30 | 5.5 | 2026-04 | 3000000 | 100.969 | DLR07 | 2026-04-14 | OPEN | -3000000 | 101.016 | 4.31 | -228 | -1306.13 |
| T26-08929 | 2026-02-06 | SELL | UMBS30 | 6 | 2026-05 | 1250000 | 101.93 | DLR07 | 2026-05-13 | OPEN | -1250000 | 102.047 | 3.06 | -247 | -390.329 |
| T26-08934 | 2026-02-09 | SELL | UMBS15 | 5 | 2026-04 | 1750000 | 101.172 | DLR03 | 2026-04-16 | OPEN | -1750000 | 101.141 | 2.93 | -112 | -518.599 |
| T26-08936 | 2026-02-09 | SELL | UMBS30 | 6 | 2026-03 | 5000000 | 102.352 | DLR03 | 2026-03-12 | OPEN | -5000000 | 102.422 | 3.06 | -247 | -1567.05 |
| T26-08941 | 2026-02-10 | SELL | UMBS30 | 5 | 2026-05 | 1000000 | 99.0234 | DLR03 | 2026-05-13 | OPEN | -1000000 | 99.3438 | 5.48 | -165 | -544.404 |
| T26-08943 | 2026-02-11 | SELL | GN2\_30 | 6 | 2026-04 | 1000000 | 101.828 | DLR11 | 2026-04-21 | OPEN | -1000000 | 101.766 | 2.84 | -221 | -289.014 |
| T26-08948 | 2026-02-13 | SELL | UMBS30 | 5 | 2026-03 | 1250000 | 99.4141 | DLR03 | 2026-03-12 | OPEN | -1250000 | 99.5938 | 5.48 | -165 | -682.217 |
| T26-08953 | 2026-02-13 | SELL | UMBS15 | 5 | 2026-05 | 500000 | 100.688 | DLR11 | 2026-05-18 | OPEN | -500000 | 100.953 | 2.93 | -112 | -147.896 |
| T26-08956 | 2026-02-18 | SELL | GN2\_30 | 6 | 2026-04 | 4000000 | 101.695 | DLR01 | 2026-04-21 | OPEN | -4000000 | 101.766 | 2.84 | -221 | -1156.06 |
| T26-08961 | 2026-02-19 | SELL | UMBS30 | 5.5 | 2026-03 | 4000000 | 101.195 | DLR04 | 2026-03-12 | OPEN | -4000000 | 101.172 | 4.31 | -228 | -1744.2 |
| T26-08962 | 2026-02-19 | BUY | UMBS30 | 5.5 | 2026-03 | 3000000 | 101.125 | DLR07 | 2026-03-12 | OPEN | 3000000 | 101.172 | 4.31 | -228 | 1308.15 |
| T26-08965 | 2026-02-19 | SELL | UMBS30 | 5.5 | 2026-04 | 3000000 | 100.836 | DLR07 | 2026-04-14 | OPEN | -3000000 | 101.016 | 4.31 | -228 | -1306.13 |
| T26-08970 | 2026-02-20 | SELL | UMBS30 | 5.5 | 2026-04 | 1000000 | 101.117 | DLR01 | 2026-04-14 | OPEN | -1000000 | 101.016 | 4.31 | -228 | -435.377 |
| T26-08973 | 2026-02-20 | SELL | UMBS30 | 5.5 | 2026-04 | 2000000 | 100.984 | DLR07 | 2026-04-14 | OPEN | -2000000 | 101.016 | 4.31 | -228 | -870.755 |
| T26-08977 | 2026-02-20 | SELL | UMBS30 | 5.5 | 2026-03 | 1500000 | 101.023 | DLR01 | 2026-03-12 | OPEN | -1500000 | 101.172 | 4.31 | -228 | -654.076 |
| T26-08982 | 2026-02-20 | SELL | GN2\_30 | 5.5 | 2026-05 | 2000000 | 100.453 | DLR01 | 2026-05-20 | OPEN | -2000000 | 100.797 | 4.02 | -209 | -810.407 |
| T26-08984 | 2026-02-20 | SELL | GN2\_30 | 5 | 2026-05 | 750000 | 99.6328 | DLR04 | 2026-05-20 | OPEN | -750000 | 99.5312 | 5.21 | -154 | -388.918 |
| T26-08989 | 2026-02-20 | BUY | GN2\_30 | 5 | 2026-03 | 1000000 | 99.7969 | DLR07 | 2026-03-19 | OPEN | 1000000 | 99.7188 | 5.21 | -154 | 519.535 |
| T26-08991 | 2026-02-24 | SELL | GN2\_30 | 5.5 | 2026-04 | 1500000 | 100.766 | DLR01 | 2026-04-21 | OPEN | -1500000 | 100.922 | 4.02 | -209 | -608.559 |
| T26-08992 | 2026-02-24 | BUY | GN2\_30 | 5.5 | 2026-04 | 1500000 | 100.781 | DLR07 | 2026-04-21 | OPEN | 1500000 | 100.922 | 4.02 | -209 | 608.559 |
| T26-08994 | 2026-02-25 | SELL | GN2\_30 | 6 | 2026-04 | 1500000 | 101.812 | DLR11 | 2026-04-21 | OPEN | -1500000 | 101.766 | 2.84 | -221 | -433.522 |
| T26-08996 | 2026-02-25 | SELL | UMBS15 | 4.5 | 2026-03 | 1000000 | 100.164 | DLR04 | 2026-03-17 | OPEN | -1000000 | 100.188 | 3.52 | -83 | -352.66 |
| T26-08997 | 2026-02-25 | BUY | UMBS15 | 5 | 2026-04 | 1000000 | 101.062 | DLR01 | 2026-04-16 | OPEN | 1000000 | 101.141 | 2.93 | -112 | 296.342 |
| T26-08998 | 2026-02-26 | BUY | UMBS30 | 6 | 2026-04 | 1000000 | 102.281 | DLR01 | 2026-04-14 | OPEN | 1000000 | 102.234 | 3.06 | -247 | 312.837 |
| T26-09002 | 2026-02-27 | SELL | GN2\_30 | 5.5 | 2026-03 | 3000000 | 100.906 | DLR01 | 2026-03-19 | OPEN | -3000000 | 101.047 | 4.02 | -209 | -1218.63 |
| TOTAL |   |   |   |   |   |   |   |   |   |   | -75000000 |   |   |   | -29619.8 |

… (more columns in the original file)

**Sheet: Calc\_Reports**

| Expected report values |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Summed from Calc\_Loans and Calc\_Trades. TOTAL rows are summed directly from the detail, not from the rows above; the check row proves the two agree. |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Position Report (FR-14, FR-15) |   |   |   |   |   |   |   |   |   |   |   |   |
| UMBS15 4.0 has no expected loans or trades. It is listed because RC2 reports it (HPE-D007). |   |   |   |   |   |   |   |   |   |   |   |   |
| INSTRUMENT | COUPON | GROSS\_LOCKED | PT\_ADJ\_LOCKED | CLOSED\_BAL | LOAN\_TBA\_EQUIV | HEDGE\_PAR | NET\_TBA\_EQUIV | COVERAGE | LOAN\_DV01 | HEDGE\_DV01 | NET\_DV01 | LOANS |
| UMBS30 | 5 | 12953950 | 9,530,872.60 | 1589450 | 9,852,778.36 | -8750000 | 1,102,778.36 | 0.8881 | 5370.72 | -4769.7 | 601.02 | 29 |
| UMBS30 | 5.5 | 28323700 | 20,895,878.30 | 9238200 | 26,795,736.58 | -24750000 | 2,045,736.58 | 0.9237 | 11671.5 | -10778.8 | 892.706 | 71 |
| UMBS30 | 6 | 12333050 | 9,268,365.98 | 5362650 | 14,211,223.68 | -12500000 | 1,711,223.68 | 0.8796 | 4447.71 | -3912.62 | 535.091 | 33 |
| UMBS30 | 6.5 | 515000 | 25750 | 0 | 27142.7 | 0 | 27142.7 | 0 | 5.8371 | 0 | 5.8371 | 1 |
| UMBS15 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| UMBS15 | 4.5 | 1545450 | 1,004,399.48 | 904900 | 1,823,066.47 | -1500000 | 323066 | 0.8228 | 642.574 | -528.715 | 113.859 | 9 |
| UMBS15 | 5 | 5999150 | 4,111,529.26 | 937800 | 4,954,114.48 | -3000000 | 1,954,114.48 | 0.6056 | 1468.82 | -889.713 | 579.107 | 22 |
| UMBS15 | 5.5 | 1282100 | 827004 | 0 | 856095 | 0 | 856095 | 0 | 201.398 | 0 | 201.398 | 4 |
| GN2\_30 | 5 | 3775950 | 2,717,127.86 | 521400 | 2,953,811.96 | -1750000 | 1,203,811.96 | 0.5925 | 1532.97 | -907.842 | 625.126 | 9 |
| GN2\_30 | 5.5 | 17016650 | 11563126 | 2143500 | 12,618,467.72 | -10750000 | 1,868,467.72 | 0.8519 | 5119.97 | -4362.09 | 757.88 | 41 |
| GN2\_30 | 6 | 14485250 | 10,004,748.24 | 3819800 | 13,305,648.10 | -12000000 | 1,305,648.10 | 0.9019 | 3847.91 | -3470.3 | 377.609 | 38 |
| GN2\_30 | 6.5 | 372500 | 18625 | 0 | 17058.8 | 0 | 17058.8 | 0 | 3.4297 | 0 | 3.4297 | 1 |
| TOTAL |   | 98602750 | 69,967,426.28 | 24517700 | 87,415,144.26 | -75000000 | 12,415,144.26 | 0.858 | 34312.8 | -29619.8 | 4693.06 | 258 |
| Check: rows less TOTAL |   | 0 | 0 | 0 | 0 | 0 | 0 |   | 0 | 0 | 0 | 0 |
| B. Month ladder (FR-16) |   |   |   |   |   |   |   |   |   |   |   |   |
| INSTRUMENT | SETTLE\_MONTH | LOAN\_TBA\_EQUIV | HEDGE\_PAR | NET\_TBA\_EQUIV |   |   |   |   |   |   |   |   |
| UMBS30 | 2026-03 | 17,738,112.58 | -14000000 | 3,738,112.58 |   |   |   |   |   |   |   |   |
| UMBS30 | 2026-04 | 27,122,315.24 | -26750000 | 372315 |   |   |   |   |   |   |   |   |
| UMBS30 | 2026-05 | 5,532,972.29 | -5250000 | 282972 |   |   |   |   |   |   |   |   |
| UMBS30 | 2026-06 | 493481 | 0 | 493481 |   |   |   |   |   |   |   |   |
| UMBS15 | 2026-03 | 3,105,116.74 | -2750000 | 355117 |   |   |   |   |   |   |   |   |
| UMBS15 | 2026-04 | 3,521,824.06 | -1250000 | 2,271,824.06 |   |   |   |   |   |   |   |   |
| UMBS15 | 2026-05 | 1,006,335.50 | -500000 | 506336 |   |   |   |   |   |   |   |   |
| UMBS15 | 2026-06 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |
| GN2\_30 | 2026-03 | 9,194,359.14 | -7750000 | 1,444,359.14 |   |   |   |   |   |   |   |   |
| GN2\_30 | 2026-04 | 16,224,529.70 | -13500000 | 2,724,529.70 |   |   |   |   |   |   |   |   |
| GN2\_30 | 2026-05 | 3,007,132.67 | -3250000 | -242867 |   |   |   |   |   |   |   |   |
| GN2\_30 | 2026-06 | 468965 | 0 | 468965 |   |   |   |   |   |   |   |   |
| Check: ladder less TOTAL |   | 0 | 0 | 0 |   |   |   |   |   |   |   |   |
| C. Limit monitor (FR-17) |   |   |   |   |   |   |   |   |   |   |   |   |
| SCOPE | NET\_DV01 | LIMIT | UTILIZATION | STATUS |   |   |   |   |   |   |   |   |
| UMBS30 | 2034.65 | 3000 | 0.6782 | OK |   |   |   |   |   |   |   |   |
| UMBS15 | 894.365 | 850 | 1.0522 | BREACH |   |   |   |   |   |   |   |   |
| GN2\_30 | 1764.05 | 2000 | 0.882 | WARNING |   |   |   |   |   |   |   |   |
| TOTAL | 4693.06 | 5500 | 0.8533 | WARNING |   |   |   |   |   |   |   |   |
| Memo: the same limit test without the 20 QA edge-case loans (branch 999) |   |   |   |   |   |   |   |   |   |   |   |   |
| The edge cases are artificial. This shows what the limit position would be on the other pipeline records. It is not a test result. |   |   |   |   |   |   |   |   |   |   |   |   |
| SCOPE | NET\_DV01 | LIMIT | UTILIZATION | STATUS |   |   |   |   |   |   |   |   |
| UMBS30 | 821.33 | 3000 | 0.2738 | OK |   |   |   |   |   |   |   |   |
| UMBS15 | 762.556 | 850 | 0.8971 | WARNING |   |   |   |   |   |   |   |   |
| GN2\_30 | 1265.51 | 2000 | 0.6328 | OK |   |   |   |   |   |   |   |   |
| TOTAL | 2849.4 | 5500 | 0.5181 | OK |   |   |   |   |   |   |   |   |
| D. Rate-shock scenarios (FR-18) |   |   |   |   |   |   |   |   |   |   |   |   |
| SHOCK\_BP | LOCKED\_PIPELINE | CLOSED\_LOANS | TBA\_HEDGES | NET |   |   |   |   |   |   |   |   |
| -50 | 902938 | 362200 | -1,281,015.85 | -15877 |   |   |   |   |   |   |   |   |
| -25 | 543642 | 197541 | -690501 | 50681.3 |   |   |   |   |   |   |   |   |
| 25 | -750506 | -230421 | 790487 | -190440 |   |   |   |   |   |   |   |   |
| 50 | -1,711,343.16 | -493724 | 1,680,960.92 | -524106 |   |   |   |   |   |   |   |   |
| E. Load controls (FR-01, FR-02) |   |   |   |   |   |   |   |   |   |   |   |   |
| ITEM | RECORDS | LOAN\_AMT |   |   |   |   |   |   |   |   |   |   |
| Pipeline file | 342 | 179756400 |   |   |   |   |   |   |   |   |   |   |
| In position | 258 | 123120450 |   |   |   |   |   |   |   |   |   |   |
| E01 | 18 | 9731700 |   |   |   |   |   |   |   |   |   |   |
| E02 | 8 | 3786200 |   |   |   |   |   |   |   |   |   |   |
| E03 | 34 | 31498800 |   |   |   |   |   |   |   |   |   |   |

… (2 more rows in the original file)

**Sheet: Calc\_Example**

| Check on method: FRS Appendix A worked example |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The Appendix A loan is run through the same formulas as Calc\_Loans and compared with the answers printed in the FRS. Not part of the UAT position. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step | Calculated here | FRS Appendix A | Difference | Agrees? |   |   |   |   |   |   |   |   |   |   |   |
| Net | 5.75 | 5.75 | 0 | Yes |   |   |   |   |   |   |   |   |   |   |   |
| Coupon | 5.5 | 5.5 | 0 | Yes |   |   |   |   |   |   |   |   |   |   |   |
| Excess | 0.25 | 0.25 | 0 | Yes |   |   |   |   |   |   |   |   |   |   |   |
| Delivery date | 2026-03-30 | 2026-03-30 | 0 | Yes |   |   |   |   |   |   |   |   |   |   |   |
| Settlement month | 2026-04 | 2026-04 |   | Yes |   |   |   |   |   |   |   |   |   |   |   |
| FINAL\_PT | 0.81 | 0.81 | 0 | Yes |   |   |   |   |   |   |   |   |   |   |   |
| PT\_ADJ\_BAL | 324000 | 324000 | 0 | Yes |   |   |   |   |   |   |   |   |   |   |   |
| LOAN\_PRICE | 102.016 | 102.016 | 0 | Yes |   |   |   |   |   |   |   |   |   |   |   |
| EFF\_DUR | 3.665 | 3.665 | 0 | Yes |   |   |   |   |   |   |   |   |   |   |   |
| EFF\_CONVEX | -232.75 | -232.75 | 0 | Yes |   |   |   |   |   |   |   |   |   |   |   |
| LOAN\_DV01 | 121.139 | 121.14 | -0.0005 | Yes |   |   |   |   |   |   |   |   |   |   |   |
| TBA\_EQUIV | 278240 | 278240 | 0.1882 | Yes |   |   |   |   |   |   |   |   |   |   |   |
| PT at +50 bp | 0.89 | 0.89 | 0 | Yes |   |   |   |   |   |   |   |   |   |   |   |
| Value change at +50 bp | -7711.81 | -7712 | 0.1926 | Yes |   |   |   |   |   |   |   |   |   |   |   |
| Full calculation row (same columns and formulas as Calc\_Loans) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| LOAN\_ID | BRANCH | STATE | STATUS | PRODUCT | PURPOSE | STAGE | NOTE\_RATE | LOAN\_AMT | LOCK\_DATE | LOCK\_EXP\_DATE | MKT\_RATE\_AT\_LOCK | CLOSE\_DATE | COMMIT\_NO | E01 | E02 |
| APPENDIX-A |   |   | LOCKED | CONV30 | PUR | APR | 6.375 | 400000 |   | 2026-03-20 | 6.25 |   |   | 0 | 0 |

… (more columns in the original file)

**Sheet: Cmp\_Loans**

| RC2 Loan\_Detail against expected values: 254 loans |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns E-R are RC2 output (blue). Columns S-AF are RC2 minus expected; for text and dates 0 = same, 1 = different. Shaded = outside FR-19 tolerance. Columns AG-AN support the root-cause tab. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   | Tolerance (FR-19) |   |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   | Loans outside tolerance |   |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   | Largest absolute difference |   |
| LOAN\_ID | STATUS | PRODUCT | CALC\_ROW | RC2 LOAN\_AMT | RC2 INSTRUMENT | RC2 COUPON | RC2 EXCESS | RC2 DELIVERY\_DATE | RC2 SETTLE\_MONTH | RC2 BASE\_PT | RC2 FINAL\_PT | RC2 PT\_ADJ\_BAL | RC2 LOAN\_PRICE | RC2 EFF\_DUR | RC2 EFF\_CONVEX |
| 26010426 | LOCKED | CONV30 | 1 | 569900 | UMBS30 | 5 | 0.25 | 2026-05-02 | 2026-05 | 0.71 | 0.6972 | 397334 | 100.344 | 4.84 | -198 |
| 26010482 | LOCKED | FHA30 | 2 | 468100 | GN2\_30 | 5.5 | 0.375 | 2026-03-19 | 2026-03 | 0.97 | 0.9508 | 445069 | 102.359 | 3.3075 | -210 |
| 26010552 | LOCKED | CONV30 | 4 | 510650 | UMBS30 | 5.5 | 0.375 | 2026-03-19 | 2026-04 | 0.83 | 0.8252 | 421388 | 102.516 | 3.36 | -239 |
| 26010592 | LOCKED | FHA30 | 5 | 467750 | GN2\_30 | 5.5 | 0 | 2026-03-14 | 2026-03 | 0.83 | 0.8276 | 387110 | 101.047 | 4.2 | -198.5 |
| 26010603 | LOCKED | VA30 | 6 | 640200 | GN2\_30 | 6 | 0.125 | 2026-03-13 | 2026-03 | 0.71 | 0.7068 | 452493 | 102.391 | 2.7625 | -198 |
| 26010646 | LOCKED | CONV30 | 7 | 592450 | UMBS30 | 5.5 | 0 | 2026-03-12 | 2026-03 | 0.71 | 0.7068 | 418744 | 101.172 | 4.275 | -220.25 |
| 26010718 | LOCKED | FHA30 | 9 | 251250 | GN2\_30 | 6 | 0 | 2026-04-13 | 2026-04 | 0.62 | 0.6056 | 152157 | 101.766 | 3.035 | -204 |
| 26010782 | CLOSED | CONV30 | 11 | 485800 | UMBS30 | 5.5 | 0.25 | 2026-03-04 | 2026-03 | 1 | 1 | 485800 | 102.172 | 3.665 | -232.75 |
| 26010805 | LOCKED | VA30 | 12 | 720350 | GN2\_30 | 6 | 0.25 | 2026-04-19 | 2026-04 | 0.71 | 0.6924 | 498770 | 102.641 | 2.49 | -192 |
| 26010895 | LOCKED | FHA30 | 16 | 379200 | GN2\_30 | 5 | 0.125 | 2026-03-26 | 2026-04 | 0.83 | 0.8252 | 312916 | 100.062 | 5.0725 | -165.25 |
| 26010964 | CLOSED | CONV15 | 18 | 233750 | UMBS15 | 4.5 | 0.25 | 2026-03-04 | 2026-03 | 1 | 1 | 233750 | 101 | 3.205 | -97.75 |
| 26011005 | LOCKED | CONV30 | 20 | 792500 | UMBS30 | 5 | 0.375 | 2026-04-10 | 2026-04 | 0.56 | 0.5168 | 409564 | 100.969 | 4.58 | -214 |
| 26011014 | LOCKED | FHA30 | 21 | 334600 | GN2\_30 | 5.5 | 0.25 | 2026-05-21 | 2026-06 | 0.71 | 0.7068 | 236495 | 101.547 | 3.58 | -216 |
| 26011148 | LOCKED | FHA30 | 24 | 287950 | GN2\_30 | 6 | 0 | 2026-03-19 | 2026-03 | 0.97 | 0.938 | 270097 | 101.953 | 3.035 | -204 |
| 26011177 | LOCKED | CONV30 | 25 | 590650 | UMBS30 | 6 | 0 | 2026-03-14 | 2026-04 | 0.83 | 0.8116 | 479372 | 102.234 | 3.1075 | -229.5 |
| 26011260 | LOCKED | CONV30 | 27 | 465250 | UMBS30 | 6 | 0.125 | 2026-04-20 | 2026-05 | 0.71 | 0.702 | 326606 | 102.547 | 2.855 | -220 |
| 26011312 | LOCKED | CONV30 | 28 | 526100 | UMBS30 | 6 | 0.25 | 2026-03-15 | 2026-04 | 0.97 | 0.9516 | 500637 | 103.234 | 2.6025 | -210.5 |
| 26011336 | LOCKED | FHA30 | 29 | 452350 | GN2\_30 | 5.5 | 0.125 | 2026-04-26 | 2026-05 | 0.62 | 0.6024 | 272496 | 101.234 | 3.89 | -207.25 |
| 26011374 | LOCKED | CONV30 | 30 | 671000 | UMBS30 | 6 | 0.125 | 2026-03-15 | 2026-04 | 0.97 | 0.9564 | 641744 | 102.734 | 2.855 | -220 |
| 26011420 | LOCKED | FHA30 | 32 | 431000 | GN2\_30 | 5.5 | 0.25 | 2026-04-13 | 2026-04 | 0.71 | 0.6956 | 299804 | 101.797 | 3.58 | -216 |
| 26011425 | LOCKED | CONV15 | 33 | 230000 | UMBS15 | 5 | 0 | 2026-04-02 | 2026-04 | 0.86 | 0.8168 | 187864 | 101.141 | 2.9175 | -107.75 |
| 26011452 | CLOSED | VA30 | 34 | 521400 | GN2\_30 | 5 | 0.125 | 2026-03-04 | 2026-03 | 1 | 1 | 521400 | 100.156 | 5.0725 | -165.25 |
| 26011505 | LOCKED | CONV15 | 35 | 261500 | UMBS15 | 4.5 | 0.375 | 2026-04-05 | 2026-04 | 0.7 | 0.688 | 179912 | 101.25 | 3.07 | -105 |
| 26011549 | CLOSED | CONV30 | 36 | 547350 | UMBS30 | 5.5 | 0.125 | 2026-03-04 | 2026-03 | 1 | 1 | 547350 | 101.672 | 3.97 | -226.5 |
| 26011596 | LOCKED | CONV30 | 37 | 275150 | UMBS30 | 5 | 0.375 | 2026-03-26 | 2026-04 | 0.83 | 0.814 | 223972 | 100.969 | 4.58 | -214 |
| 26011642 | LOCKED | CONV30 | 38 | 549100 | UMBS30 | 5.5 | 0 | 2026-03-29 | 2026-04 | 0.83 | 0.8164 | 448285 | 101.016 | 4.275 | -220.25 |
| 26011693 | LOCKED | CONV15 | 39 | 198000 | UMBS15 | 4.5 | 0.375 | 2026-04-06 | 2026-04 | 0.7 | 0.688 | 136224 | 101.25 | 3.07 | -105 |
| 26011698 | LOCKED | CONV30 | 40 | 659050 | UMBS30 | 5.5 | 0.375 | 2026-04-02 | 2026-04 | 0.71 | 0.6956 | 458435 | 102.516 | 3.36 | -239 |
| 26011752 | LOCKED | CONV30 | 41 | 577550 | UMBS30 | 5.5 | 0.125 | 2026-03-20 | 2026-04 | 0.71 | 0.706 | 407750 | 101.516 | 3.97 | -226.5 |
| 26011773 | LOCKED | VA30 | 42 | 749800 | GN2\_30 | 5.5 | 0.25 | 2026-04-09 | 2026-04 | 0.62 | 0.612 | 458878 | 101.797 | 3.58 | -216 |
| 26011801 | LOCKED | CONV30 | 43 | 421000 | UMBS30 | 5.5 | 0 | 2026-03-13 | 2026-04 | 0.86 | 0.824 | 346904 | 101.016 | 4.275 | -220.25 |
| 26011834 | LOCKED | CONV30 | 44 | 664450 | UMBS30 | 5 | 0.25 | 2026-03-19 | 2026-04 | 0.83 | 0.814 | 540862 | 100.469 | 4.84 | -198 |
| 26011864 | LOCKED | VA30 | 45 | 684350 | GN2\_30 | 6 | 0.25 | 2026-04-17 | 2026-04 | 0.71 | 0.702 | 480414 | 102.641 | 2.49 | -192 |
| 26011893 | CLOSED | CONV15 | 46 | 421000 | UMBS15 | 4.5 | 0.375 | 2026-03-04 | 2026-03 | 1 | 1 | 421000 | 101.406 | 3.07 | -105 |
| 26011996 | CLOSED | VA30 | 49 | 516200 | GN2\_30 | 5.5 | 0.25 | 2026-03-04 | 2026-03 | 1 | 1 | 516200 | 101.922 | 3.58 | -216 |
| 26012020 | LOCKED | CONV30 | 50 | 704000 | UMBS30 | 5.5 | 0.375 | 2026-03-21 | 2026-04 | 0.56 | 0.5144 | 362138 | 102.516 | 3.36 | -239 |
| 26012070 | LOCKED | CONV30 | 51 | 348500 | UMBS30 | 6 | 0.125 | 2026-04-30 | 2026-05 | 0.7 | 0.676 | 235586 | 102.547 | 2.855 | -220 |
| 26012131 | LOCKED | CONV30 | 52 | 616500 | UMBS30 | 6 | 0.125 | 2026-03-12 | 2026-03 | 0.93 | 0.9188 | 566440 | 102.922 | 2.855 | -220 |
| 26012158 | CLOSED | CONV30 | 53 | 484550 | UMBS30 | 5.5 | 0.375 | 2026-03-04 | 2026-03 | 1 | 1 | 484550 | 102.672 | 3.36 | -239 |
| 26012201 | LOCKED | CONV30 | 54 | 712500 | UMBS30 | 6 | 0.125 | 2026-03-27 | 2026-04 | 0.45 | 0.414 | 294975 | 102.734 | 2.855 | -220 |
| 26012241 | LOCKED | CONV15 | 56 | 455000 | UMBS15 | 5 | 0.25 | 2026-03-19 | 2026-04 | 0.83 | 0.8164 | 371462 | 101.953 | 2.6125 | -113.25 |
| 26012297 | LOCKED | CONV30 | 57 | 474650 | UMBS30 | 6 | 0 | 2026-04-02 | 2026-04 | 0.93 | 0.9156 | 434590 | 102.234 | 3.1075 | -229.5 |
| 26012305 | LOCKED | CONV30 | 58 | 481200 | UMBS30 | 6 | 0.125 | 2026-04-16 | 2026-05 | 0.71 | 0.7004 | 337032 | 102.547 | 2.855 | -220 |
| 26012326 | LOCKED | CONV15 | 59 | 292600 | UMBS15 | 5.5 | 0 | 2026-04-02 | 2026-04 | 0.93 | 0.9116 | 266734 | 101.938 | 2.33 | -112.25 |
| 26012412 | LOCKED | CONV30 | 61 | 466750 | UMBS30 | 5 | 0.375 | 2026-03-29 | 2026-04 | 0.71 | 0.6972 | 325418 | 100.969 | 4.58 | -214 |
| 26012504 | LOCKED | CONV30 | 63 | 692150 | UMBS30 | 5.5 | 0.375 | 2026-03-19 | 2026-04 | 0.83 | 0.8164 | 565071 | 102.516 | 3.36 | -239 |
| 26012527 | LOCKED | CONV30 | 64 | 758550 | UMBS30 | 5 | 0 | 2026-04-05 | 2026-04 | 0.83 | 0.826 | 626562 | 99.4688 | 5.36 | -166 |
| 26012577 | LOCKED | FHA30 | 65 | 370000 | GN2\_30 | 6 | 0.25 | 2026-03-26 | 2026-04 | 0.56 | 0.5216 | 192992 | 102.641 | 2.49 | -192 |
| 26012589 | LOCKED | VA30 | 66 | 500000 | GN2\_30 | 5.5 | 0.125 | 2026-04-04 | 2026-04 | 0.71 | 0.7004 | 350200 | 101.359 | 3.89 | -207.25 |
| 26012595 | LOCKED | CONV30 | 67 | 236000 | UMBS30 | 5.5 | 0 | 2026-04-17 | 2026-05 | 0.83 | 0.818 | 193048 | 100.859 | 4.275 | -220.25 |
| 26012604 | CLOSED | CONV30 | 68 | 537500 | UMBS30 | 6 | 0 | 2026-03-04 | 2026-03 | 1 | 1 | 537500 | 102.422 | 3.1075 | -229.5 |
| 26012635 | LOCKED | CONV30 | 69 | 648450 | UMBS30 | 5 | 0.375 | 2026-03-23 | 2026-04 | 0.62 | 0.616 | 399445 | 100.969 | 4.58 | -214 |
| 26012659 | LOCKED | CONV15 | 70 | 250000 | UMBS15 | 5.5 | 0 | 2026-03-21 | 2026-04 | 0.86 | 0.8168 | 204200 | 101.938 | 2.33 | -112.25 |
| 26012720 | CLOSED | CONV30 | 71 | 557550 | UMBS30 | 5.5 | 0.25 | 2026-03-04 | 2026-03 | 1 | 1 | 557550 | 102.172 | 3.665 | -232.75 |

… (201 more rows and more columns in the original file)

**Sheet: Cmp\_Exceptions**

| RC2 Exceptions against expected codes: 88 records |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Expected code is the lowest-numbered condition met (FR-03). Shaded = different. |   |   |   |   |   |   |   |   |   |   |   |
| CODE | EXPECTED | RC2 | DIFFERENCE |   |   |   |   |   |   |   |   |
| E01 | 18 | 14 | -4 |   | Records meeting more than one condition |   |   |   |   | 9 |   |
| E02 | 8 | 11 | 3 |   | of which RC2 code is wrong |   |   |   |   | 9 |   |
| E03 | 34 | 35 | 1 |   | of which RC2 code = highest-numbered condition |   |   |   |   | 9 |   |
| E04 | 3 | 4 | 1 |   | Records wrongly in Exceptions (E02, expire on as-of date) |   |   |   |   | 4 |   |
| E05 | 21 | 24 | 3 |   |   |   |   |   |   |   |   |
| Total | 84 | 88 | 4 |   |   |   |   |   |   |   |   |
| LOAN\_ID | STATUS | PRODUCT | LOCK\_EXP\_DATE | COMMIT\_NO | CONDITIONS\_MET | RC2 CODE | EXPECTED CODE | MATCH? | HIGHEST CODE MET | RC2 = HIGHEST? | DEFECT |
| 26010504 | LOCKED | FHA30 | 2026-02-26 |   | 1 | E02 | E02 | Yes | E02 | Yes |   |
| 26010661 | CLOSED | ARM5/6 | 2026-02-23 |   | 1 | E03 | E03 | Yes | E03 | Yes |   |
| 26010772 | LOCKED | FHA30 |   |   | 1 | E04 | E04 | Yes | E04 | Yes |   |
| 26010845 | LOCKED | JUMBO30 | 2026-04-27 |   | 1 | E03 | E03 | Yes | E03 | Yes |   |
| 26010866 | LOCKED | JUMBO30 | 2026-03-05 |   | 1 | E03 | E03 | Yes | E03 | Yes |   |
| 26010874 | CANCELLED | JUMBO30 | 2026-04-06 |   | 2 | E03 | E01 | No | E03 | Yes | HPE-D006 |
| 26010930 | LOCKED | ARM7/6 | 2026-03-02 |   | 1 | E03 | E03 | Yes | E03 | Yes |   |
| 26010977 | LOCKED | ARM7/6 | 2026-03-06 |   | 1 | E03 | E03 | Yes | E03 | Yes |   |
| 26011071 | LOCKED | CONV30 | 2026-02-26 |   | 1 | E02 | E02 | Yes | E02 | Yes |   |
| 26011128 | WITHDRAWN | VA30 | 2026-03-19 |   | 1 | E01 | E01 | Yes | E01 | Yes |   |
| 26011211 | CLOSED | JUMBO30 | 2026-02-23 |   | 1 | E03 | E03 | Yes | E03 | Yes |   |
| 26011405 | WITHDRAWN | CONV30 | 2026-03-16 |   | 1 | E01 | E01 | Yes | E01 | Yes |   |
| 26011901 | LOCKED | JUMBO30 | 2026-03-09 |   | 1 | E03 | E03 | Yes | E03 | Yes |   |
| 26011948 | CANCELLED | CONV30 | 2026-04-03 |   | 1 | E01 | E01 | Yes | E01 | Yes |   |
| 26012237 | LOCKED | ARM5/6 | 2026-03-16 |   | 1 | E03 | E03 | Yes | E03 | Yes |   |
| 26012353 | CLOSED | ARM7/6 | 2026-02-25 | FC26-0124 | 2 | E05 | E03 | No | E05 | Yes | HPE-D006 |
| 26012448 | CANCELLED | FHA30 | 2026-03-12 |   | 1 | E01 | E01 | Yes | E01 | Yes |   |
| 26012775 | CLOSED | CONV30 | 2026-03-03 | FC26-0124 | 1 | E05 | E05 | Yes | E05 | Yes |   |
| 26013054 | LOCKED | JUMBO30 | 2026-04-03 |   | 1 | E03 | E03 | Yes | E03 | Yes |   |
| 26013314 | CLOSED | VA30 | 2026-03-03 | FC26-0130 | 1 | E05 | E05 | Yes | E05 | Yes |   |
| 26013604 | LOCKED | ARM7/6 | 2026-03-27 |   | 1 | E03 | E03 | Yes | E03 | Yes |   |
| 26013799 | CLOSED | VA30 | 2026-02-23 | FC26-0117 | 1 | E05 | E05 | Yes | E05 | Yes |   |
| 26013841 | CLOSED | JUMBO30 | 2026-02-18 |   | 1 | E03 | E03 | Yes | E03 | Yes |   |
| 26013906 | LOCKED | ARM7/6 | 2026-04-27 |   | 1 | E03 | E03 | Yes | E03 | Yes |   |
| 26014187 | CLOSED | FHA30 | 2026-02-19 | FC26-0130 | 1 | E05 | E05 | Yes | E05 | Yes |   |
| 26014209 | WITHDRAWN | CONV30 | 2026-03-16 |   | 1 | E01 | E01 | Yes | E01 | Yes |   |
| 26014270 | CLOSED | CONV30 | 2026-02-25 | FC26-0124 | 1 | E05 | E05 | Yes | E05 | Yes |   |
| 26014376 | WITHDRAWN | FHA30 | 2026-03-19 |   | 1 | E01 | E01 | Yes | E01 | Yes |   |
| 26014427 | LOCKED | ARM5/6 | 2026-03-24 |   | 1 | E03 | E03 | Yes | E03 | Yes |   |
| 26014453 | LOCKED | JUMBO30 | 2026-05-04 |   | 1 | E03 | E03 | Yes | E03 | Yes |   |
| 26014555 | LOCKED | JUMBO30 | 2026-03-18 |   | 1 | E03 | E03 | Yes | E03 | Yes |   |
| 26014666 | CLOSED | VA30 | 2026-02-17 | FC26-0121 | 1 | E05 | E05 | Yes | E05 | Yes |   |
| 26014685 | CLOSED | CONV30 | 2026-02-25 | FC26-0117 | 1 | E05 | E05 | Yes | E05 | Yes |   |
| 26015230 | LOCKED | ARM5/6 | 2026-03-09 |   | 1 | E03 | E03 | Yes | E03 | Yes |   |
| 26015592 | LOCKED | CONV15 | 2026-02-24 |   | 1 | E02 | E02 | Yes | E02 | Yes |   |
| 26015849 | LOCKED | JUMBO30 | 2026-04-13 |   | 1 | E03 | E03 | Yes | E03 | Yes |   |
| 26016078 | CLOSED | CONV30 | 2026-02-23 | FC26-0124 | 1 | E05 | E05 | Yes | E05 | Yes |   |
| 26016169 | WITHDRAWN | FHA30 | 2026-03-27 |   | 1 | E01 | E01 | Yes | E01 | Yes |   |
| 26016243 | CLOSED | CONV30 | 2026-02-25 | FC26-0130 | 1 | E05 | E05 | Yes | E05 | Yes |   |
| 26016434 | CANCELLED | CONV30 | 2026-03-23 |   | 1 | E01 | E01 | Yes | E01 | Yes |   |
| 26016573 | CLOSED | CONV30 | 2026-03-04 | FC26-0124 | 1 | E05 | E05 | Yes | E05 | Yes |   |
| 26016634 | CANCELLED | CONV30 | 2026-04-02 |   | 1 | E01 | E01 | Yes | E01 | Yes |   |
| 26016703 | LOCKED | ARM5/6 | 2026-04-20 |   | 1 | E03 | E03 | Yes | E03 | Yes |   |
| 26016742 | CLOSED | ARM7/6 | 2026-03-09 |   | 1 | E03 | E03 | Yes | E03 | Yes |   |
| 26016965 | CLOSED | CONV30 | 2026-03-03 | FC26-0130 | 1 | E05 | E05 | Yes | E05 | Yes |   |
| 26017108 | CANCELLED | ARM7/6 | 2026-04-06 |   | 2 | E03 | E01 | No | E03 | Yes | HPE-D006 |
| 26017183 | CLOSED | VA30 | 2026-03-03 | FC26-0117 | 1 | E05 | E05 | Yes | E05 | Yes |   |
| 26017216 | WITHDRAWN | CONV15 | 2026-03-19 |   | 1 | E01 | E01 | Yes | E01 | Yes |   |
| 26017319 | LOCKED | JUMBO30 | 2026-04-01 |   | 1 | E03 | E03 | Yes | E03 | Yes |   |
| 26017390 | LOCKED | ARM7/6 | 2026-03-05 |   | 1 | E03 | E03 | Yes | E03 | Yes |   |

… (38 more rows in the original file)

… (3 more sheets in the original file: Cmp\_Trades, Cmp\_Reports, Cmp\_RootCause)
