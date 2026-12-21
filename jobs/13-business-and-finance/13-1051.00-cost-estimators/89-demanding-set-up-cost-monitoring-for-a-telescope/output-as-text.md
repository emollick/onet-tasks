# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CBET\_Charge\_Codes\_26117.csv

[Open the file](output/CBET_Charge_Codes_26117.csv) · CSV table, 1 KB

| JOB | SEQ | DESC | CLIN | WBS | CREW | OPEN | STATUS |
|---|---|---|---|---|---|---|---|
| 26117 | 11 | 1-1 PROG MGMT EDU | 0001 | 1.1 | PMO | 2026-06-15 | O |
| 26117 | 12 | 1-2 SYSTEMS ENG | 0001 | 1.2 | ENG | 2026-06-15 | O |
| 26117 | 13 | 1-3 OPTICAL DESIGN | 0001 | 1.3 | ENG | 2026-06-15 | O |
| 26117 | 14 | 1-4 OPTO-MECH DESIGN | 0001 | 1.4 | ENG | 2026-06-15 | O |
| 26117 | 15 | 1-5 TOOLING-NULL OPT | 0001 | 1.5 | ENG;OPT;MCH | 2026-06-15 | O |
| 26117 | 16 | 1-6 EDU PRIMARY | 0001 | 1.6 | ENG;OPT;MCH | 2026-06-15 | O |
| 26117 | 17 | 1-7 EDU STRUCT-ASSY | 0001 | 1.7 | ENG;MCH;ASY | 2026-06-15 | O |
| 26117 | 18 | 1-8 EDU QUAL TEST | 0001 | 1.8 | ENG;ASY | 2026-06-15 | O |
| 26117 | 21 | 2-1 PROG MGMT PROD | 0002 | 2.1 | PMO | 2026-06-15 | O |
| 26117 | 22 | 2-2 BLANKS-FOCUS | 0002 | 2.2 | ENG | 2026-06-15 | O |
| 26117 | 23 | 2-3 PRIMARY MIRRORS | 0002 | 2.3 | OPT | 2026-08-03 | H |
| 26117 | 24 | 2-4 SECONDARY-FOLD | 0002 | 2.4 | OPT | 2026-06-15 | O |
| 26117 | 25 | 2-5 PROD STRUCTURES | 0002 | 2.5 | ENG;MCH | 2026-06-15 | O |
| 26117 | 26 | 2-6 TELESCOPE ASSY | 0002 | 2.6 | ENG;ASY | 2027-01-04 | H |
| 26117 | 27 | 2-7 ACCEPTANCE TEST | 0002 | 2.7 | ENG;ASY | 2027-04-01 | H |
| 26117 | 28 | 2-8 PACK AND DELIVER | 0002 | 2.8 | PMO;ASY | 2027-07-01 | H |
| 26117 | 31 | 3-1 TRAVEL | 0003 | 3.1 | ACC | 2026-06-15 | O |
| 26117 | 67 | 1-7 REWORK EDU STR | 0001 | 1.7 | MCH;ASY | 2026-06-15 | O |
| 26117 | 75 | 2-5 REWORK PROD STR | 0002 | 2.5 | MCH | 2026-06-15 | O |

## CBET\_Cost\_Monitor\_Job26117.xlsx

[Open the file](output/CBET_Cost_Monitor_Job26117.xlsx) · Excel workbook, 3.6 MB

**Sheet: Start**

| CBET cost monitoring, job 26117 |   |   |
|---|---|---|
| Contract FA9451-26-C-X047, CPFF, completion form. Fiscal year is the calendar year. |   |   |
| Set these each month |   |   |
| Report month end | 2026-05-31 | Last day of the month being reported. Every report in this book follows this date. |
| Job number | 26117 |   |
| Pre-contract cost allowed from | 2026-02-16 | Section H-3. Anything earlier is not chargeable. |
| Award date | 2026-03-02 |   |
| Pre-contract cap | 30000 | Section H-3, loaded cost |
| Checks needing attention | 1 | See the Checks sheet. Items marked CHECK need a person to look. Items marked INFO are for information. |
| FabTrack labor export run on | 2026-06-09 | Used to catch edits with impossible dates. |
| Monthly update, in order |   |   |
| Sheet |   | What to do |
| 1. Labor Data |   | FabTrack labor distribution, all jobs, from 9 February 2026. Open the CSV in Excel, copy all of columns A to R, paste at A1. If your export starts later, paste it below the last row instead. Leave columns S onward alone. |
| 2. Payroll Data |   | Payroll register for the same weeks. Paste A to M at A1. All jobs and all people are needed, because salaried pay is spread over every hour worked in the week. |
| 3. Ledger Data |   | Job 26117 non-labor ledger. Paste A to J at A1. |
| 4. Accruals |   | Add one line for anything received, earned or worked but not yet invoiced at month end. When the invoice posts, enter the posting date in column I. The accrual then drops out by itself. Do not delete old lines. |
| 5. POs |   | Paste the PO log, A to K, at A1. Add any new PO to the PO list on Ledger Map. |
| 6. Milestones |   | Chidi enters the closed date when the evidence is filed, and the completion date for each trip. |
| 7. Hours To Go and Purchases To Go |   | Paste Chidi's new sheets at A1. Months up to the report month are ignored. |
| 8. Rates |   | Type the new year-to-date pool dollars (column D of the detail) and the five bases. Mark any new account that is unallowable. |
| 9. Report month end |   | Change the date above. |
| 10. Checks |   | Clear every CHECK. Map any new time note on Note Map, and any odd ledger line on Ledger Map. |
| 11. A004 Variance |   | Rewrite the explanation for each line marked EXPLAIN and change the date at the top of the column. |
| 12. Log |   | After the A004 is sent, copy the shaded live row and paste it as values on the next empty row. |
| How cost is worked out |   |   |
| Salaried labor |   | Weekly salary for days worked, divided by all hours recorded that week on every job. FabTrack's standard rate divides by 40, which overstates cost when people work more. |
| Hourly labor |   | Pay rate times hours. Overtime premium stays in Manufacturing overhead. |
| Fringe, overhead, handling, G&amp;A |   | Latest posted year-to-date actual rates after removing unallowable accounts, held to the Section H-5 ceilings. History is restated each time rates are posted. |
| Received not invoiced |   | Counted as cost in the month received. |
| Forecast |   | Chidi's hours at year-to-date average paid rates by category, 3.0% labor escalation on 1 January 2027, the same indirect rates through 2027, plus purchases to go. |
| Kept off the job |   | Metrology lab time and calibration, perishable tooling, alcohol, and cost before 16 February 2026. |
| Earned value |   | Milestone weights agreed 23 March 2026 times the package budget. Program management earns its monthly budget. Trips earn the negotiated amount when complete. |
| Blue on cream |   | Cells and sheets you type or paste into |
| Black |   | Formulas. Leave alone |
| Tabs |   | Navy: reports. Blue-grey: calculations. Yellow: monthly data. Grey: setup and reference. |

**Sheet: Summary**

| CBET, job 26117: monthly page |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Through 31 May 2026. Cost-plus-fixed-fee. The fee is \$420,777 whatever the work costs. |   |   |   |   |   |   |
|   | CLIN 0001<br>EDU | CLIN 0002<br>Production | CLIN 0003<br>Travel | Total |   |   |
| Estimated cost in the contract | 2160814 | 3850291 | 47071 | 6058176 |   |   |
| Spent to date | 1,203,477.19 | 580987 | 13345.1 | 1,797,809.46 |   |   |
| Work earned by milestones | 0.4456 | 0.1658 | 0.3595 | 0.2671 |   |   |
| Budget spent | 0.557 | 0.1509 | 0.2835 | 0.2968 |   |   |
| Forecast at completion | 2,243,977.11 | 3,799,796.53 | 43676.8 | 6,087,450.48 |   |   |
| Over (under) estimated cost | 83163.1 | -50494.5 | -3394.15 | 29274.5 |   |   |
| Government funds so far, cost | 1900000 | 1225000 | 40000 | 3165000 |   |   |
| Funds used, by two months from now | 0.8563 | 0.9257 | 0.7146 | 0.8814 |   |   |
| Funds run out | 2026-10-16 | 2026-08-13 | 2027-07-15 |   |   |   |
| Where margin lands |   |   |   |   |   |   |
| If cost at completion is | Cost | Fee | Cost we cannot recover | Margin \$ | Margin % | Margin \$ if overrun is not funded |
| 10% under | 5,452,358.40 | 420777 | 45830.6 | 374946 | 0.0638 | 374946 |
| 5% under | 5,755,267.20 | 420777 | 48376.8 | 372400 | 0.0603 | 372400 |
| At estimated cost | 6058176 | 420777 | 50922.9 | 369854 | 0.0571 | 369854 |
| Forecast today | 6,087,450.48 | 420777 | 51169 | 369608 | 0.0568 | 286445 |
| 5% over | 6,361,084.80 | 420777 | 53469.1 | 367308 | 0.0542 | 64399.1 |
| 10% over | 6,663,993.60 | 420777 | 56015.2 | 364762 | 0.0515 | -241056 |
| Margin % is margin over cost plus fee. Coming in under does not earn more dollars. If we go over, the fee stays the same, and we are not paid for the extra cost unless the Government raises the estimated cost on that CLIN. |   |   |   |   |   |   |
| Cost we cannot recover, at completion | 51169 | Mostly Manufacturing overhead above the 124% ceiling |   |   |   |   |
| Decisions and actions this month |   |   |   | (typed by Janice each month) |   |   |
| 1. Send the limitation of funds notice on CLINs 0001 and 0002 by Friday 12 June. Katherine. |   |   |   |   |   |   |
| 2. Do not release the Baja order (R-4471) on 15 June. It would put CLIN 0002 over its funds in July. Samuel, Randy. |   |   |   |   |   |   |
| 3. CLIN 0001 is forecast over its estimated cost. Mirror mounts, drawings and EDU polishing lead. Chidi to confirm hours. |   |   |   |   |   |   |
| 4. Name the funding contact to the contracting officer in writing. Samuel. |   |   |   |   |   |   |
| 5. Manufacturing overhead is above the ceiling. Each shop hour on CBET costs us about \$2.40 we cannot bill. Janice, Luis. |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: A004 CLIN**

| CDRL A004, Funds and Man-Hour Expenditure Report |   |   |   |   |
|---|---|---|---|---|
| Contract FA9451-26-C-X047, Compact Beam Expander Telescope. Tortolita Optical Systems, Inc. |   |   |   |   |
| Summary by CLIN. Month ending 31 May 2026, cumulative from award including allowable pre-contract cost. |   |   |   |   |
|   | CLIN 0001 | CLIN 0002 | CLIN 0003 | Total |
| Contract |   |   |   |   |
| Estimated cost | 2160814 | 3850291 | 47071 | 6058176 |
| Fixed fee | 151257 | 269520 | 0 | 420777 |
| Funds |   |   |   |   |
| Allotted for cost | 1900000 | 1225000 | 40000 | 3165000 |
| Allotted for fee | 133000 | 85750 | 0 | 218750 |
| Total allotted | 2033000 | 1310750 | 40000 | 3383750 |
| Cost, fee excluded |   |   |   |   |
| Budget this month | 464149 | 470392 | 6274.6 | 940816 |
| Cost incurred this month | 423882 | 413602 | 4475.57 | 841959 |
| Budget to date | 1,241,122.90 | 638999 | 16923.1 | 1,897,044.67 |
| Cost incurred to date | 1,203,477.19 | 580987 | 13345.1 | 1,797,809.46 |
| of which received, not yet invoiced (before handling and G&amp;A) | 11340 | 202020 | 0 | 213360 |
| Percent of cost allotment used | 0.6334 | 0.4743 | 0.3336 | 0.568 |
| Commitments and forecast |   |   |   |   |
| Open commitments (purchase order value not yet incurred) | 107972 | 306000 | 0 | 413972 |
| Forecast cost, June 2026 | 234078 | 90959.6 | 0 | 325037 |
| Forecast cost, July 2026 | 189497 | 462021 | 15240.7 | 666759 |
| Forecast cost, August 2026 | 142632 | 216469 | 0 | 359101 |
| Estimate to complete | 1,040,499.91 | 3,218,809.41 | 30331.7 | 4,289,641.02 |
| Estimate at completion | 2,243,977.11 | 3,799,796.53 | 43676.8 | 6,087,450.48 |
| Estimated cost less estimate at completion | -83163.1 | 50494.5 | 3394.15 | -29274.5 |
| Change to prior periods |   |   |   |   |
| Cost to date in last report | First report | First report | First report | First report |
| Rate and prior-period adjustment in this report | First report | First report | First report | First report |
| Indirect rates: April 2026 year-to-date actual, less unallowable cost, limited to Section H-5 ceilings. Fringe 34.4%, Engineering overhead 50.7%, Manufacturing overhead 124.0% (ceiling), handling 5.3%, G&amp;A 15.2%. |   |   |   |   |
| Direct labor is at amounts paid. Pre-contract cost from 16 February 2026 of \$25,095 is included, within the \$30,000 limit in H-3. |   |   |   |   |
| Open commitments are purchase order values before handling and G&amp;A. Focus mechanisms are not yet ordered and are in the estimate at list price. |   |   |   |   |

**Sheet: A004 Cost**

| CDRL A004, Funds and Man-Hour Expenditure Report |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Contract FA9451-26-C-X047, Compact Beam Expander Telescope. Tortolita Optical Systems, Inc. |   |   |   |   |   |   |   |   |   |   |
| Cost by element and level 3 WBS. Month ending 31 May 2026, cumulative from award including allowable pre-contract cost. |   |   |   |   |   |   |   |   |   |   |
| WBS | This month, actual | Direct labor | Fringe | Overhead | Material | Subcontract | Handling | Travel | G&amp;A | Total cost |
| 1.1 | Program Management (Design/EDU) | 7499.33 | 2579.83 | 3802.12 | 0 | 0 | 0 | 0 | 2109.72 | 15991 |
| 1.2 | Systems Engineering | 20097.7 | 6913.75 | 10189.4 | 0 | 0 | 0 | 0 | 5653.88 | 42854.7 |
| 1.3 | Optical Design and Analysis | 28169.5 | 9690.54 | 14281.8 | 0 | 0 | 0 | 0 | 7924.67 | 60066.6 |
| 1.4 | Opto-Mechanical Design | 46398.6 | 15961.5 | 23523.9 | 0 | 11340 | 600.878 | 0 | 14867.7 | 112693 |
| 1.5 | Non-Recurring Tooling and Test Optics | 16993.2 | 5845.8 | 18930 | 63367.7 | 0 | 3357.7 | 0 | 16489.3 | 124984 |
| 1.6 | EDU Primary Mirror | 8426.08 | 2898.64 | 10448.3 | 7420 | 0 | 393.167 | 0 | 4496.6 | 34082.8 |
| 1.7 | EDU Structure and Assembly | 7300.23 | 2511.34 | 9052.28 | 4213.9 | 0 | 223.284 | 0 | 3541.35 | 26842.4 |
| 1.8 | EDU Qualification | 2986.34 | 1027.32 | 1514.06 | 0 | 0 | 0 | 0 | 840.118 | 6367.84 |
|   | CLIN 0001 | 137871 | 47428.7 | 91741.9 | 75001.6 | 11340 | 4575.02 | 0 | 55923.3 | 423882 |
| 2.1 | Program Management (Production) | 6197.3 | 2131.92 | 3142 | 0 | 0 | 0 | 0 | 1743.43 | 13214.7 |
| 2.2 | Long-Lead Procurement | 2275.64 | 782.838 | 2293.38 | 0 | 183600 | 9728.5 | 0 | 30196 | 228876 |
| 2.3 | Primary Mirrors S/N 001-003 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2.4 | Secondary and Fold Mirrors | 3957 | 1361.24 | 4906.68 | 56020 | 0 | 2968.36 | 0 | 10519.2 | 79732.5 |
| 2.5 | Production Structures | 6138.17 | 2111.58 | 7611.34 | 60598 | 0 | 3210.94 | 0 | 12108.5 | 91778.5 |
| 2.6 | Telescope Assembly and Alignment | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2.7 | Acceptance Test | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2.8 | Packaging and Delivery | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
|   | CLIN 0002 | 18568.1 | 6387.58 | 17953.4 | 116618 | 183600 | 15907.8 | 0 | 54567.1 | 413602 |
| 3.1 | Travel | 0 | 0 | 0 | 0 | 0 | 0 | 3885.1 | 590.468 | 4475.57 |
|   | CLIN 0003 | 0 | 0 | 0 | 0 | 0 | 0 | 3885.1 | 590.468 | 4475.57 |
|   | Contract total | 156439 | 53816.3 | 109695 | 191620 | 194940 | 20482.8 | 3885.1 | 111081 | 841959 |
| WBS | This month, budget | Direct labor | Fringe | Overhead | Material | Subcontract | Handling | Travel | G&amp;A | Total cost |
| 1.1 | Program Management (Design/EDU) | 8690 | 2911.15 | 4171.2 | 0 | 0 | 0 | 0 | 2286.99 | 18059.3 |
| 1.2 | Systems Engineering | 22903 | 7672.51 | 10993.4 | 0 | 0 | 0 | 0 | 6027.5 | 47596.4 |
| 1.3 | Optical Design and Analysis | 30675 | 10276.1 | 14724 | 0 | 0 | 0 | 0 | 8072.89 | 63748 |
| 1.4 | Opto-Mechanical Design | 45986.5 | 15405.5 | 22073.5 | 0 | 15000 | 900 | 0 | 14408 | 113773 |
| 1.5 | Non-Recurring Tooling and Test Optics | 18537.5 | 6210.06 | 18696.2 | 64000 | 0 | 3840 | 0 | 16136.2 | 127420 |
| 1.6 | EDU Primary Mirror | 11825 | 3961.38 | 13953.5 | 9500 | 0 | 570 | 0 | 5772.43 | 45582.3 |
| 1.7 | EDU Structure and Assembly | 8565 | 2869.28 | 10106.7 | 8500 | 0 | 510 | 0 | 4429.89 | 34980.9 |
| 1.8 | EDU Qualification | 6250 | 2093.75 | 3000 | 0 | 0 | 0 | 0 | 1644.84 | 12988.6 |
|   | CLIN 0001 | 153432 | 51399.7 | 97718.6 | 82000 | 15000 | 5820 | 0 | 58778.7 | 464149 |
| 2.1 | Program Management (Production) | 7195 | 2410.32 | 3453.6 | 0 | 0 | 0 | 0 | 1893.54 | 14952.5 |
| 2.2 | Long-Lead Procurement | 3526.25 | 1181.29 | 2931.6 | 0 | 183600 | 11016 | 0 | 29327 | 231582 |
| 2.3 | Primary Mirrors S/N 001-003 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2.4 | Secondary and Fold Mirrors | 7197.5 | 2411.16 | 8493.05 | 56000 | 0 | 3360 | 0 | 11231.9 | 88693.7 |
| 2.5 | Production Structures | 14062.5 | 4710.94 | 16593.8 | 78000 | 0 | 4680 | 0 | 17116.8 | 135164 |
| 2.6 | Telescope Assembly and Alignment | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2.7 | Acceptance Test | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2.8 | Packaging and Delivery | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
|   | CLIN 0002 | 31981.2 | 10713.7 | 31472 | 134000 | 183600 | 19056 | 0 | 59569.3 | 470392 |
| 3.1 | Travel | 0 | 0 | 0 | 0 | 0 | 0 | 5480 | 794.6 | 6274.6 |
|   | CLIN 0003 | 0 | 0 | 0 | 0 | 0 | 0 | 5480 | 794.6 | 6274.6 |
|   | Contract total | 185413 | 62113.4 | 129191 | 216000 | 198600 | 24876 | 5480 | 119143 | 940816 |
| WBS | To date, actual | Direct labor | Fringe | Overhead | Material | Subcontract | Handling | Travel | G&amp;A | Total cost |
| 1.1 | Program Management (Design/EDU) | 25145.5 | 8650.26 | 12748.7 | 0 | 0 | 0 | 0 | 7073.95 | 53618.4 |
| 1.2 | Systems Engineering | 73798.5 | 25387.3 | 37415.5 | 0 | 0 | 0 | 0 | 20761 | 157362 |
| 1.3 | Optical Design and Analysis | 81865.8 | 28162.5 | 41505.6 | 0 | 0 | 0 | 0 | 23030.5 | 174564 |
| 1.4 | Opto-Mechanical Design | 126499 | 43516.5 | 64134.2 | 1860 | 36277.5 | 2020.81 | 0 | 41690 | 315998 |
| 1.5 | Non-Recurring Tooling and Test Optics | 41452.5 | 14260 | 47081.1 | 104603 | 0 | 5542.67 | 0 | 32363.2 | 245303 |
| 1.6 | EDU Primary Mirror | 10358.3 | 3563.35 | 12844.3 | 7420 | 93500 | 5347.5 | 0 | 20218.8 | 153252 |
| 1.7 | EDU Structure and Assembly | 14625.7 | 5031.37 | 18135.9 | 44083.6 | 0 | 2335.88 | 0 | 12798.8 | 97011.4 |
| 1.8 | EDU Qualification | 2986.34 | 1027.32 | 1514.06 | 0 | 0 | 0 | 0 | 840.118 | 6367.84 |
|   | CLIN 0001 | 376731 | 129599 | 235379 | 157967 | 129778 | 15246.9 | 0 | 158776 | 1,203,477.19 |
| 2.1 | Program Management (Production) | 12763.7 | 4390.8 | 6471.11 | 0 | 0 | 0 | 0 | 3590.68 | 27216.2 |
| 2.2 | Long-Lead Procurement | 3924.92 | 1350.2 | 4338.49 | 0 | 306000 | 16214.2 | 0 | 50432.1 | 382260 |
| 2.3 | Primary Mirrors S/N 001-003 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

… (31 more rows in the original file)

**Sheet: A004 Hours**

| CDRL A004, Funds and Man-Hour Expenditure Report |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Contract FA9451-26-C-X047, Compact Beam Expander Telescope. Tortolita Optical Systems, Inc. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hours by labor category and level 3 WBS. Month ending 31 May 2026, cumulative from award including allowable pre-contract cost. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| WBS | This month, actual | PM | SOE | OE | SYS | SME | ME | DES | PC | MFE | MOP | OPT | MAC | ASY | Total |
| 1.1 | Program Management (Design/EDU) | 70 | 0 | 0 | 0 | 0 | 0 | 0 | 81 | 0 | 0 | 0 | 0 | 0 | 151 |
| 1.2 | Systems Engineering | 0 | 108 | 85.5 | 165 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 358.5 |
| 1.3 | Optical Design and Analysis | 0 | 205.5 | 330 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 535.5 |
| 1.4 | Opto-Mechanical Design | 0 | 0 | 0 | 0 | 325.5 | 423.5 | 204 | 0 | 0 | 0 | 0 | 0 | 0 | 953 |
| 1.5 | Non-Recurring Tooling and Test Optics | 0 | 24 | 31.5 | 0 | 0 | 0 | 0 | 0 | 66 | 120 | 0 | 143.5 | 0 | 385 |
| 1.6 | EDU Primary Mirror | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20 | 56.5 | 90.5 | 41 | 0 | 208 |
| 1.7 | EDU Structure and Assembly | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 26.5 | 0 | 0 | 159 | 0 | 185.5 |
| 1.8 | EDU Qualification | 0 | 0 | 0 | 36 | 0 | 23.5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 59.5 |
|   | CLIN 0001 | 70 | 337.5 | 447 | 201 | 325.5 | 447 | 204 | 81 | 112.5 | 176.5 | 90.5 | 343.5 | 0 | 2836 |
| 2.1 | Program Management (Production) | 60 | 0 | 0 | 0 | 0 | 0 | 0 | 62.5 | 0 | 0 | 0 | 0 | 0 | 122.5 |
| 2.2 | Long-Lead Procurement | 0 | 0 | 0 | 0 | 12.5 | 0 | 0 | 0 | 33 | 0 | 0 | 0 | 0 | 45.5 |
| 2.3 | Primary Mirrors S/N 001-003 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2.4 | Secondary and Fold Mirrors | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 38 | 61 | 0 | 0 | 99 |
| 2.5 | Production Structures | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 18 | 0 | 0 | 139 | 0 | 157 |
| 2.6 | Telescope Assembly and Alignment | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2.7 | Acceptance Test | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2.8 | Packaging and Delivery | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
|   | CLIN 0002 | 60 | 0 | 0 | 0 | 12.5 | 0 | 0 | 62.5 | 51 | 38 | 61 | 139 | 0 | 424 |
| 3.1 | Travel | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
|   | CLIN 0003 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
|   | Contract total | 130 | 337.5 | 447 | 201 | 338 | 447 | 204 | 143.5 | 163.5 | 214.5 | 151.5 | 482.5 | 0 | 3260 |
| WBS | This month, budget | PM | SOE | OE | SYS | SME | ME | DES | PC | MFE | MOP | OPT | MAC | ASY | Total |
| 1.1 | Program Management (Design/EDU) | 70 | 0 | 0 | 0 | 0 | 0 | 0 | 90 | 0 | 0 | 0 | 0 | 0 | 160 |
| 1.2 | Systems Engineering | 0 | 100 | 80 | 158 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 338 |
| 1.3 | Optical Design and Analysis | 0 | 180 | 300 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 480 |
| 1.4 | Opto-Mechanical Design | 0 | 0 | 0 | 0 | 250 | 344 | 240 | 0 | 0 | 0 | 0 | 0 | 0 | 834 |
| 1.5 | Non-Recurring Tooling and Test Optics | 0 | 30 | 40 | 0 | 0 | 0 | 0 | 0 | 60 | 120 | 0 | 130 | 0 | 380 |
| 1.6 | EDU Primary Mirror | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20 | 80 | 130 | 60 | 0 | 290 |
| 1.7 | EDU Structure and Assembly | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 30 | 0 | 0 | 180 | 0 | 210 |
| 1.8 | EDU Qualification | 0 | 0 | 0 | 60 | 0 | 40 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100 |
|   | CLIN 0001 | 70 | 310 | 420 | 218 | 250 | 384 | 240 | 90 | 110 | 200 | 130 | 370 | 0 | 2792 |
| 2.1 | Program Management (Production) | 60 | 0 | 0 | 0 | 0 | 0 | 0 | 70 | 0 | 0 | 0 | 0 | 0 | 130 |
| 2.2 | Long-Lead Procurement | 0 | 0 | 0 | 0 | 25 | 0 | 0 | 0 | 30 | 0 | 0 | 0 | 0 | 55 |
| 2.3 | Primary Mirrors S/N 001-003 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2.4 | Secondary and Fold Mirrors | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 70 | 110 | 0 | 0 | 180 |
| 2.5 | Production Structures | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 40 | 0 | 0 | 310 | 0 | 350 |
| 2.6 | Telescope Assembly and Alignment | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2.7 | Acceptance Test | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2.8 | Packaging and Delivery | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
|   | CLIN 0002 | 60 | 0 | 0 | 0 | 25 | 0 | 0 | 70 | 70 | 70 | 110 | 310 | 0 | 715 |
| 3.1 | Travel | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
|   | CLIN 0003 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
|   | Contract total | 130 | 310 | 420 | 218 | 275 | 384 | 240 | 160 | 180 | 270 | 240 | 680 | 0 | 3507 |
| WBS | To date, actual | PM | SOE | OE | SYS | SME | ME | DES | PC | MFE | MOP | OPT | MAC | ASY | Total |
| 1.1 | Program Management (Design/EDU) | 232 | 0 | 0 | 0 | 0 | 0 | 0 | 273 | 0 | 0 | 0 | 0 | 0 | 505 |
| 1.2 | Systems Engineering | 0 | 483 | 258.5 | 561 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1302.5 |
| 1.3 | Optical Design and Analysis | 0 | 611 | 926.5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1537.5 |
| 1.4 | Opto-Mechanical Design | 0 | 0 | 0 | 0 | 975.5 | 1176.5 | 408 | 0 | 0 | 0 | 0 | 0 | 0 | 2560 |
| 1.5 | Non-Recurring Tooling and Test Optics | 0 | 47.5 | 64.5 | 0 | 0 | 0 | 0 | 0 | 198 | 208.5 | 0 | 430 | 0 | 948.5 |
| 1.6 | EDU Primary Mirror | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 60 | 56.5 | 90.5 | 41 | 0 | 248 |
| 1.7 | EDU Structure and Assembly | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 53 | 0 | 0 | 317.5 | 0 | 370.5 |
| 1.8 | EDU Qualification | 0 | 0 | 0 | 36 | 0 | 23.5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 59.5 |
|   | CLIN 0001 | 232 | 1141.5 | 1249.5 | 597 | 975.5 | 1200 | 408 | 273 | 311 | 265 | 90.5 | 788.5 | 0 | 7531.5 |
| 2.1 | Program Management (Production) | 120 | 0 | 0 | 0 | 0 | 0 | 0 | 132.5 | 0 | 0 | 0 | 0 | 0 | 252.5 |
| 2.2 | Long-Lead Procurement | 0 | 0 | 0 | 0 | 12.5 | 0 | 0 | 0 | 66 | 0 | 0 | 0 | 0 | 78.5 |
| 2.3 | Primary Mirrors S/N 001-003 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

… (32 more rows in the original file)

**Sheet: A004 Variance**

| CDRL A004, Funds and Man-Hour Expenditure Report |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Contract FA9451-26-C-X047, Compact Beam Expander Telescope. Tortolita Optical Systems, Inc. |   |   |   |   |   |   |   |   |   |   |   |
| Variance from budget. Month ending 31 May 2026, cumulative from award including allowable pre-contract cost. |   |   |   |   |   |   |   |   |   |   |   |
| Explanation is required when an element is more than 10 percent and \$10,000 from budget, this month or to date. |   |   |   |   |   |   |   |   |   |   | Explanations below were written for month ending: |
|   |   |   |   |   |   |   |   |   |   |   | 2026-05-31 |
| WBS | Element | Month budget | Month actual | Variance \$ | Variance % | To date budget | To date actual | Variance \$ | Variance % | Explain? | Explanation |
| 1.1 | Program Management (Design/EDU) | 18059.3 | 15991 | -2068.34 | -0.1145 | 54178 | 53618.4 | -559.611 | -0.0103 |   |   |
| 1.2 | Systems Engineering | 47596.4 | 42854.7 | -4741.74 | -0.0996 | 162062 | 157362 | -4699.95 | -0.029 |   |   |
| 1.3 | Optical Design and Analysis | 63748 | 60066.6 | -3681.45 | -0.0578 | 173112 | 174564 | 1452.45 | 0.0084 |   |   |
| 1.4 | Opto-Mechanical Design | 113773 | 112693 | -1080.94 | -0.0095 | 308489 | 315998 | 7508.13 | 0.0243 |   |   |
| 1.5 | Non-Recurring Tooling and Test Optics | 127420 | 124984 | -2436.27 | -0.0191 | 251992 | 245303 | -6689.12 | -0.0265 |   |   |
| 1.6 | EDU Primary Mirror | 45582.3 | 34082.8 | -11499.5 | -0.2523 | 168894 | 153252 | -15641.2 | -0.0926 | EXPLAIN | May: 208 hours against 290 budgeted. EDU pocketing started in May and the remaining hours are in the forecast. Diamond tooling cost \$7,420 against \$9,500. The element is within 10 percent of budget cumulatively. Pocketing is due 26 June. |
| 1.7 | EDU Structure and Assembly | 34980.9 | 26842.4 | -8138.49 | -0.2327 | 109407 | 97011.4 | -12395.6 | -0.1133 | EXPLAIN | Cumulative: 371 shop hours against 420 budgeted, and material \$44,084 against \$49,500, with \$3,800 of hardware still to buy. Housings and nodes are due 19 June. The figure includes \$6,226 of rework on bipod #2 in May. The element is forecast to finish above budget (see EAC). |
| 1.8 | EDU Qualification | 12988.6 | 6367.84 | -6620.76 | -0.5097 | 12988.6 | 6367.84 | -6620.76 | -0.5097 |   |   |
| 2.1 | Program Management (Production) | 14952.5 | 13214.7 | -1737.82 | -0.1162 | 29904.9 | 27216.2 | -2688.7 | -0.0899 |   |   |
| 2.2 | Long-Lead Procurement | 231582 | 228876 | -2705.8 | -0.0117 | 385236 | 382260 | -2976.16 | -0.0077 |   |   |
| 2.3 | Primary Mirrors S/N 001-003 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |
| 2.4 | Secondary and Fold Mirrors | 88693.7 | 79732.5 | -8961.16 | -0.101 | 88693.7 | 79732.5 | -8961.16 | -0.101 |   |   |
| 2.5 | Production Structures | 135164 | 91778.5 | -43385.5 | -0.321 | 135164 | 91778.5 | -43385.5 | -0.321 | EXPLAIN | May and cumulative (work began in May): 157 hours against 350 budgeted. Rough machining of the S/N 001 structure has started and the hours not used are in the forecast. Invar and titanium for all three units cost \$60,598 against \$78,000, which is a saving. |
| 2.6 | Telescope Assembly and Alignment | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |
| 2.7 | Acceptance Test | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |
| 2.8 | Packaging and Delivery | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |
| 3.1 | Travel | 6274.6 | 4475.57 | -1799.03 | -0.2867 | 16923.1 | 13345.1 | -3577.96 | -0.2114 |   |   |
|   | Total | 940816 | 841959 | -98856.8 | -0.1051 | 1,897,044.67 | 1,797,809.46 | -99235.2 | -0.0523 |   |   |
| Positive is over budget, negative is under. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: WP Status**

| Work package status |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Through 31 May 2026. Level 4, for Chidi and the leads. Dollars, loaded through G&amp;A. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cost variance is earned less actual. A package with open milestones shows negative until they close, so read it with the EAC. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| WBS | Work package | Budget at completion | Budget to date | Hours to date | Budget hours to date | Actual to date | % earned (milestones) | % of budget spent | Milestones due | Earned | Cost variance | Estimate to complete | EAC | Over (under) budget | Rework in actual |
| 1.1.1 | Program management, CLIN 0001 | 180593 | 54178 | 505 | 480 | 53618.4 | 0.3 | 0.2969 | 54178 | 54178 | 559.611 | 117943 | 171562 | -9031.75 | 0 |
| 1.2.1 | Requirements and ICD | 64257.2 | 64257.2 | 550.5 | 440 | 68273.9 | 1 | 1.0625 | 64257.2 | 64257.2 | -4016.69 | 0 | 68273.9 | 4016.69 | 0 |
| 1.2.2 | Error budget and tolerancing | 105208 | 97805.1 | 752 | 698 | 89088.5 | 0.5 | 0.8468 | 52603.8 | 52603.8 | -36484.7 | 12515.1 | 101604 | -3604.04 | 0 |
| 1.3.1 | Optical prescription | 136848 | 136848 | 1299.5 | 1020 | 148757 | 1 | 1.087 | 136848 | 136848 | -11909 | 3032.08 | 151789 | 14941.1 | 0 |
| 1.3.2 | Stray light analysis | 54396.2 | 36264.2 | 238 | 280 | 25807.6 | 0.4 | 0.4744 | 21758.5 | 21758.5 | -4049.07 | 32520.7 | 58328.2 | 3932.01 | 0 |
| 1.4.1 | Metering structure design | 211976 | 172636 | 1178 | 930 | 166565 | 0.6 | 0.7858 | 127186 | 127186 | -39379.2 | 48066.2 | 214631 | 2655.04 | 0 |
| 1.4.2 | Mirror mount and bipod design | 117604 | 88202.9 | 928 | 690 | 108778 | 0.6 | 0.925 | 70562.4 | 70562.4 | -38216.1 | 42215 | 150993 | 33389.5 | 0 |
| 1.4.3 | Drawing package and release | 101082 | 47650.5 | 454 | 534 | 40654.5 | 0.3 | 0.4022 | 30324.7 | 30324.7 | -10329.7 | 84514.3 | 125169 | 24086.4 | 0 |
| 1.5.1 | Laps, handling and work-holding fixtures | 185099 | 150118 | 804 | 730 | 152282 | 0.75 | 0.8227 | 138824 | 138824 | -13458.2 | 31578.4 | 183861 | -1238.05 | 0 |
| 1.5.2 | Null test optics | 131399 | 101874 | 144.5 | 180 | 93020.5 | 0.7 | 0.7079 | 91979.1 | 91979.1 | -1041.46 | 33145.7 | 126166 | -5232.4 | 0 |
| 1.6.1 | EDU mirror blank | 126709 | 126709 | 60 | 60 | 122125 | 1 | 0.9638 | 126709 | 126709 | 4584.74 | 0 | 122125 | -4584.74 | 0 |
| 1.6.2 | EDU grind and lightweight | 103493 | 42184.3 | 188 | 270 | 31127.8 | 0 | 0.3008 | 0 | 0 | -31127.8 | 79880.6 | 111008 | 7515.87 | 0 |
| 1.6.3 | EDU polish and figure | 154552 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 174648 | 174648 | 20096.1 | 0 |
| 1.6.4 | EDU mirror coating | 57063.4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 54413.1 | 54413.1 | -2650.28 | 0 |
| 1.7.1 | EDU structure machining | 158736 | 109407 | 370.5 | 420 | 97011.4 | 0.3 | 0.6111 | 47620.7 | 47620.7 | -49390.6 | 73737.2 | 170749 | 12012.8 | 6226.4 |
| 1.7.2 | EDU assembly and alignment | 93852.7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 93155.5 | 93155.5 | -697.186 | 0 |
| 1.8.1 | Qualification test planning | 38965.8 | 12988.6 | 59.5 | 100 | 6367.84 | 0 | 0.1634 | 0 | 0 | -6367.84 | 30662.1 | 37030 | -1935.81 | 0 |
| 1.8.2 | Vibration and thermal-vacuum test | 138981 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 128472 | 128472 | -10508.2 | 0 |
| 2.1.1 | Program management, CLIN 0002 | 258470 | 29904.9 | 252.5 | 260 | 27216.2 | 0.1157 | 0.1053 | 29904.9 | 29904.9 | 2688.7 | 210444 | 237660 | -20810.3 | 0 |
| 2.2.1 | Flight mirror blanks | 773367 | 381586 | 66 | 60 | 380723 | 0.5 | 0.4923 | 386683 | 386683 | 5960.55 | 388705 | 769428 | -3938.61 | 0 |
| 2.2.2 | Focus mechanisms | 496473 | 3649.79 | 12.5 | 25 | 1537.16 | 0 | 0.0031 | 0 | 0 | -1537.16 | 490476 | 492013 | -4459.55 | 0 |
| 2.3.1 | Primary grind and lightweight | 226495 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 234248 | 234248 | 7752.34 | 0 |
| 2.3.2 | Primary polish and figure | 452294 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 465704 | 465704 | 13410.2 | 0 |
| 2.3.3 | Primary coating | 170147 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 170548 | 170548 | 400.917 | 0 |
| 2.4.1 | Secondary and fold mirror fabrication | 267762 | 88693.7 | 99 | 180 | 79732.5 | 0.35 | 0.2978 | 93716.9 | 93716.9 | 13984.4 | 196864 | 276597 | 8834.18 | 0 |
| 2.4.2 | Secondary and fold mirror coating | 57433 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 57586.9 | 57586.9 | 153.896 | 0 |
| 2.5.1 | Metering structure machining | 426685 | 135164 | 157 | 350 | 91778.5 | 0.3 | 0.2151 | 128005 | 128005 | 36226.9 | 323364 | 415143 | -11542.1 | 0 |
| 2.5.2 | Structure finishing | 52389.8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 52680.2 | 52680.2 | 290.428 | 0 |
| 2.6.1 | Telescope assembly and alignment | 318295 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 301609 | 301609 | -16685.1 | 0 |
| 2.7.1 | Optical acceptance test | 141901 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 125537 | 125537 | -16363.8 | 0 |
| 2.7.2 | Environmental acceptance test | 158035 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 150092 | 150092 | -7942.59 | 0 |
| 2.8.1 | Packaging and delivery | 50544.7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 50950.6 | 50950.6 | 405.955 | 0 |
| 3.1.1 | Program travel | 47070.9 | 16923.1 | 0 | 0 | 13345.1 | 0.3595 | 0.2835 | 16923.1 | 16923.1 | 3577.96 | 30331.7 | 43676.8 | -3394.1 | 0 |
|   | CLIN 0001 | 2,160,814.13 | 1,241,122.90 | 7531.5 | 6832 | 1,203,477.19 | 0.4456 | 0.557 | 962851 | 962851 | -240626 | 1,040,499.91 | 2,243,977.11 | 83163 | 6226.4 |
|   | CLIN 0002 | 3,850,290.65 | 638999 | 587 | 875 | 580987 | 0.1658 | 0.1509 | 638310 | 638310 | 57323.3 | 3,218,809.41 | 3,799,796.53 | -50494.1 | 0 |
|   | CLIN 0003 | 47070.9 | 16923.1 | 0 | 0 | 13345.1 | 0.3595 | 0.2835 | 16923.1 | 16923.1 | 3577.96 | 30331.7 | 43676.8 | -3394.1 | 0 |
|   | Total | 6,058,175.73 | 1,897,044.67 | 8118.5 | 7707 | 1,797,809.46 | 0.2671 | 0.2968 | 1,618,084.67 | 1,618,084.67 | -179725 | 4,289,641.02 | 6,087,450.48 | 29274.7 | 6226.4 |
| EDU bipod #2 tool crash, May |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 34.0 machinist hours and \$1,975 of titanium are in 1.7.1. Another \$642.75 of inserts went to Manufacturing overhead as perishable tooling. The scrapped part's first machining is not separable from other bipod hours. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Funding**

| Funding by CLIN |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Clause 52.232-22 applies to each CLIN separately. Position at 31 May 2026. Cost only, fee excluded. |   |   |   |   |   |   |   |
|   | CLIN 0001 | CLIN 0002 | CLIN 0003 | Total |   |   |   |
| Allotted for cost (mod P00001, 14 May 2026) | 1900000 | 1225000 | 40000 | 3165000 |   |   |   |
| Allotted for fee | 133000 | 85750 | 0 | 218750 |   |   |   |
| 75 percent of cost allotment | 1425000 | 918750 | 30000 | 2373750 |   |   |   |
| Cost incurred to date, including received not invoiced | 1,203,477.19 | 580987 | 13345.1 | 1,797,809.46 |   |   |   |
| Percent of allotment used | 0.6334 | 0.4743 | 0.3336 | 0.568 |   |   |   |
| Forecast, next two months | 423575 | 552981 | 15240.7 | 991796 |   |   |   |
| Cost incurred plus next two months | 1,627,051.82 | 1,133,967.96 | 28585.9 | 2,789,605.65 |   |   |   |
| Percent of allotment after two months | 0.8563 | 0.9257 | 0.7146 | 0.8814 | The total hides it. The test is by CLIN. |   |   |
| Written notice to the CO required? | YES | YES | No |   |   |   |   |
| Month the allotment runs out | 2026-10-31 | 2026-08-31 | 2027-07-31 |   |   |   |   |
| About when in that month | 2026-10-16 | 2026-08-13 | 2027-07-15 |   |   |   |   |
| CLIN 0002: what we would owe if work stopped at each month end |   |   |   |   |   |   |   |
|   | 2026-06-30 | 2026-07-31 | 2026-08-31 | 2026-09-30 | 2026-10-31 | 2026-11-30 | 2026-12-31 |
| Cost incurred, cumulative (no Baja order before delivery) | 671947 | 1,133,967.96 | 1,350,436.95 | 1,484,312.92 | 1,670,950.51 | 2,329,107.81 | 2,504,633.21 |
| Harrowgate cancellation, milestone 3 (70 percent of \$306,000 until delivered) | 214200 | 0 | 0 | 0 | 0 | 0 | 0 |
| Exposure without Baja | 931776 | 1,133,967.96 | 1,350,436.95 | 1,484,312.92 | 1,670,950.51 | 2,329,107.81 | 2,504,633.21 |
| Room under (over) the allotment | 293224 | 91032 | -125437 | -259313 | -445951 | -1,104,107.81 | -1,279,633.21 |
| Baja order if released 15 June: non-cancellable amount | 217140 | 217140 | 217140 | 361900 | 361900 | 0 | 0 |
| Exposure with Baja | 1,195,172.21 | 1,397,363.86 | 1,613,832.85 | 1,923,306.08 | 2,109,943.67 | 2,329,107.81 | 2,504,633.21 |
| Room under (over) the allotment with Baja released 15 June | 29827.8 | -172364 | -388833 | -698306 | -884944 | -1,104,107.81 | -1,279,633.21 |
| Amounts typed above are before handling and G&amp;A. Baja terms: 60 percent on acceptance, 100 percent from 1 September, delivery 13 November. |   |   |   |   |   |   |   |
| Harrowgate: milestones reached are owed in full, plus 70 percent of the one not reached. Settlement expenses of our own are not included. |   |   |   |   |   |   |   |
| Additional funds to ask for (cost) |   |   |   |   |   |   |   |
|   | CLIN 0001 | CLIN 0002 | CLIN 0003 |   |   |   |   |
| Cost through 30 September 2026 | 1,830,162.35 | 1,484,312.92 | 28585.9 |   |   |   |   |
| Purchase orders owed if stopped on 30 September (Baja at 100 percent, EDU test slot) | 58400 | 361900 | 0 |   |   |   |   |
| Additional funds for cost through 30 September | 1002.91 | 698306 | 0 |   |   |   |   |
| Cost through 31 December 2026 | 2,243,977.11 | 2,504,633.21 | 36534.6 |   |   |   |   |
| Remaining estimated cost not yet allotted | 260814 | 2625291 | 7071 |   |   |   |   |
| Additional funds for cost through 31 December | 260814 | 1,279,633.21 | 0 |   |   |   |   |
| Fee to go with it, at the contract ratio | 18257 | 89574.2 | 0 |   |   |   |   |
| CLIN 0001 is limited to the estimated cost not yet allotted. The forecast overrun above that needs a separate change to the estimated cost. The EDU test slot is taken at its full \$58,400 |   |   |   |   |   |   |   |
| for 30 September because the vendor terms after the 60-day point are not in the register. |   |   |   |   |   |   |   |

**Sheet: Notice**

- Draft limitation of funds notice
- For Katherine to put on letterhead and send. The figures follow the workbook. Fill in the bracketed names.
- To: \[Contracting Officer\], AFRL/PZL, Kirtland AFB, NM
- Copy: DCMA Phoenix, Administrative Contracting Officer. Contracting Officer's Representative
- Subject: Contract FA9451-26-C-X047, notice under FAR 52.232-22, Limitation of Funds, CLINs 0001 and 0002
- Under paragraph (c) of the clause and Section G-3 as replaced by P00001, we notify you that the cost we expect to incur in the next 60 days, added to cost already incurred, will exceed 75 percent of the funds allotted for cost on CLINs 0001 and 0002.
- CLIN 0001: \$1,203,477 incurred through 31 May 2026 and \$1,627,052 expected by 31 July 2026, which is 86% of the \$1,900,000 allotted for cost. We expect cost to reach the allotment in October 2026.
- CLIN 0002: \$580,987 incurred through 31 May 2026 and \$1,133,968 expected by 31 July 2026, which is 93% of the \$1,225,000 allotted for cost. We expect cost to reach the allotment in August 2026.
- To continue through 30 September 2026, the date in G-3, we estimate CLIN 0002 needs \$699,000 more for cost. This covers the focus mechanism order, which we are holding until funds are available. CLIN 0001 needs no material addition before that date.
- To continue through 31 December 2026 we estimate \$261,000 more for cost on CLIN 0001 and \$1,280,000 on CLIN 0002, plus fee at the contract ratio. Because a modification takes six to eight weeks, we ask that CLIN 0002 be funded first and by 7 August 2026.
- Under the clause we are not obligated to continue performance or incur cost, including termination cost, above the amount allotted to each CLIN.
- \[Name and title\], Tortolita Optical Systems, Inc.

**Sheet: Rates**

| Indirect and labor rates |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Year to date through: |   | 2026-04-30 | Posted 18 May 2026. May posts on working day 12 (16 June). |   |   |   |   |   |   |   |   |   |   |
| Pool | Name | Posted pool \$ | Unallowable \$ | Allowable pool \$ | Base \$ | Posted rate | Allowable rate | Ceiling (H-5) | Rate used 2026 | Rate used 2027 | Provisional (billing) | Budget 2026 | 2027 allowable rate, once posted |
| FR | Fringe | 761840 | 0 | 761840 | 2214600 | 0.344 | 0.344 | none | 0.344 | 0.344 | 0.335 | 0.335 |   |
| EN | Engineering overhead | 328690 | 0 | 328690 | 648310 | 0.507 | 0.507 | 0.52 | 0.507 | 0.507 | 0.48 | 0.48 |   |
| MF | Manufacturing overhead | 1065860 | 14500 | 1051360 | 812450 | 1.3119 | 1.2941 | 1.24 | 1.24 | 1.24 | 1.18 | 1.18 |   |
| MS | Material and subcontract handling | 78750 | 0 | 78750 | 1486200 | 0.053 | 0.053 | 0.07 | 0.053 | 0.053 | 0.06 | 0.06 |   |
| GA | G&amp;A | 907680 | 144210 | 763470 | 5023400 | 0.1807 | 0.152 | 0.16 | 0.152 | 0.152 | 0.145 | 0.145 |   |
| Negotiated budget rates for 2027: fringe 33.5%, Engineering overhead 49.0%, Manufacturing overhead 120.0%, handling 6.0%, G&amp;A 14.5%. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Manufacturing overhead runs above its ceiling. The excess is our cost and cannot be recovered on this or any other Government contract. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Unallowable accounts stay in the G&amp;A base where they are part of it (FAR 31.203(d)). 2027 uses the 2026 rates until a 2027 rate is typed in column N. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cost to date at different rates, invoiced cost only |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CLIN |   | At provisional rates | Fee at contract ratio | Voucher basis to date | At rates used here | Difference in cost |   |   |   |   |   |   |   |
| 0001 |   | 1,166,911.23 | 81683.8 | 1,248,595.03 | 1,189,721.51 | 22810.3 |   |   |   |   |   |   |   |
| 0002 |   | 334060 | 23384.2 | 357445 | 335932 | 1871.7 |   |   |   |   |   |   |   |
| 0003 |   | 13264.3 | 0 | 13264.3 | 13345.1 | 80.8913 |   |   |   |   |   |   |   |
| Total |   | 1,514,235.92 | 105068 | 1,619,303.92 | 1,538,998.79 | 24762.9 |   |   |   |   |   |   |   |
| Compare the voucher basis with what has been billed. Excludes goods and work received but not invoiced, and the costs kept off the job. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pool detail |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pool | Account | GL | YTD \$ | Allowable? | Why not |   |   |   |   |   |   |   |   |
| FR | Employer payroll taxes | 6010 | 214880 | Y |   |   |   |   |   |   |   |   |   |
| FR | Health, dental and vision insurance | 6020 | 268410 | Y |   |   |   |   |   |   |   |   |   |
| FR | Paid time off and holidays | 6030 | 196320 | Y |   |   |   |   |   |   |   |   |   |
| FR | 401(k) match | 6040 | 66540 | Y |   |   |   |   |   |   |   |   |   |
| FR | Workers compensation insurance | 6050 | 15690 | Y |   |   |   |   |   |   |   |   |   |
| EN | Indirect labor, engineering | 7010 | 131240 | Y |   |   |   |   |   |   |   |   |   |
| EN | Fringe on indirect labor | 7015 | 45145 | Y |   |   |   |   |   |   |   |   |   |
| EN | CAD, FEA and optical design software | 7110 | 71860 | Y |   |   |   |   |   |   |   |   |   |
| EN | Engineering facilities allocation | 7120 | 48730 | Y |   |   |   |   |   |   |   |   |   |
| EN | Training and technical conferences | 7130 | 11420 | Y |   |   |   |   |   |   |   |   |   |
| EN | Engineering supplies | 7140 | 6885 | Y |   |   |   |   |   |   |   |   |   |
| EN | Depreciation, computers | 7150 | 13410 | Y |   |   |   |   |   |   |   |   |   |
| MF | Indirect labor, supervision and material flow | 7510 | 231600 | Y |   |   |   |   |   |   |   |   |   |
| MF | Fringe on indirect labor | 7515 | 79670 | Y |   |   |   |   |   |   |   |   |   |
| MF | Metrology lab labor | 7520 | 69480 | Y |   |   |   |   |   |   |   |   |   |
| MF | Fringe on metrology labor | 7525 | 23900 | Y |   |   |   |   |   |   |   |   |   |
| MF | Metrology calibration and service | 7530 | 21350 | Y |   |   |   |   |   |   |   |   |   |
| MF | Overtime and shift premium | 7540 | 18760 | Y |   |   |   |   |   |   |   |   |   |
| MF | Polishing compounds, pads and perishable tooling | 7610 | 96410 | Y |   |   |   |   |   |   |   |   |   |
| MF | Machine maintenance | 7620 | 88240 | Y |   |   |   |   |   |   |   |   |   |
| MF | Manufacturing facilities allocation | 7630 | 164900 | Y |   |   |   |   |   |   |   |   |   |
| MF | Electricity, gas and water | 7640 | 79350 | Y |   |   |   |   |   |   |   |   |   |
| MF | Depreciation, machine tools and ovens | 7650 | 152870 | Y |   |   |   |   |   |   |   |   |   |
| MF | Hazardous waste disposal | 7660 | 14690 | Y |   |   |   |   |   |   |   |   |   |
| MF | Pima County air permit, NOV settlement | 7670 | 14500 | N | FAR 31.205-15, fines and penalties |   |   |   |   |   |   |   |   |
| MF | Shop supplies and PPE | 7690 | 10140 | Y |   |   |   |   |   |   |   |   |   |
| MS | Purchasing and receiving labor | 7810 | 47210 | Y |   |   |   |   |   |   |   |   |   |
| MS | Fringe on purchasing labor | 7815 | 16240 | Y |   |   |   |   |   |   |   |   |   |
| MS | Receiving inspection supplies | 7820 | 3420 | Y |   |   |   |   |   |   |   |   |   |
| MS | Stockroom allocation | 7830 | 11880 | Y |   |   |   |   |   |   |   |   |   |
| GA | Executive, finance and HR labor | 8010 | 298450 | Y |   |   |   |   |   |   |   |   |   |
| GA | Fringe on G&amp;A labor | 8015 | 102670 | Y |   |   |   |   |   |   |   |   |   |
| GA | Audit, tax and payroll services | 8110 | 41280 | Y |   |   |   |   |   |   |   |   |   |
| GA | Legal, general corporate | 8120 | 22760 | Y |   |   |   |   |   |   |   |   |   |
| GA | Liability and property insurance | 8130 | 48350 | Y |   |   |   |   |   |   |   |   |   |
| GA | Bid and proposal | 8140 | 92180 | Y |   |   |   |   |   |   |   |   |   |
| GA | Independent research and development | 8150 | 61540 | Y |   |   |   |   |   |   |   |   |   |
| GA | ERP hosting and office software | 8160 | 37410 | Y |   |   |   |   |   |   |   |   |   |
| GA | Recruiting and help-wanted advertising | 8170 | 8930 | Y |   |   |   |   |   |   |   |   |   |
| GA | Office facilities allocation | 8180 | 34870 | Y |   |   |   |   |   |   |   |   |   |

… (32 more rows in the original file)

**Sheet: Budget by WP**

| Negotiated budget by work package and month, total cost |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dollars, loaded through G&amp;A, fee excluded. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CLIN | WBS | Work package | 2026-03-31 | 2026-04-30 | 2026-05-31 | 2026-06-30 | 2026-07-31 | 2026-08-31 | 2026-09-30 | 2026-10-31 | 2026-11-30 | 2026-12-31 | 2027-01-31 | 2027-02-28 | 2027-03-31 |
| 0001 | 1.1.1 | Program management, CLIN 0001 | 18059.3 | 18059.3 | 18059.3 | 18059.3 | 18059.3 | 18059.3 | 18059.3 | 18059.3 | 18059.3 | 18059.3 | 0 | 0 | 0 |
| 0001 | 1.2.1 | Requirements and ICD | 24583.8 | 24583.8 | 15089.6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.2.2 | Error budget and tolerancing | 32649.2 | 32649.2 | 32506.8 | 7402.46 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.3.1 | Optical prescription | 45615.9 | 45615.9 | 45615.9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.3.2 | Stray light analysis | 0 | 18132.1 | 18132.1 | 18132.1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.4.1 | Metering structure design | 57545.4 | 57545.4 | 57545.4 | 39339.9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.4.2 | Mirror mount and bipod design | 29401 | 29401 | 29401 | 29401 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.4.3 | Drawing package and release | 0 | 20823.3 | 26827.2 | 26716 | 26716 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.5.1 | Laps, handling and work-holding fixtures | 53454.9 | 61682.3 | 34980.9 | 34980.9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.5.2 | Null test optics | 0 | 9434.91 | 92439.1 | 14762.3 | 14762.3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.6.1 | EDU mirror blank | 3398.02 | 119913 | 3398.02 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.6.2 | EDU grind and lightweight | 0 | 0 | 42184.3 | 30654.1 | 30654.1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.6.3 | EDU polish and figure | 0 | 0 | 0 | 0 | 38638 | 38638 | 38638 | 38638 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.6.4 | EDU mirror coating | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 57063.4 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.7.1 | EDU structure machining | 0 | 74426.1 | 34980.9 | 24664.4 | 24664.4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.7.2 | EDU assembly and alignment | 0 | 0 | 0 | 0 | 0 | 0 | 31284.2 | 31284.2 | 31284.2 | 0 | 0 | 0 | 0 |
| 0001 | 1.8.1 | Qualification test planning | 0 | 0 | 12988.6 | 12988.6 | 12988.6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.8.2 | Vibration and thermal-vacuum test | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 107115 | 31865.6 | 0 | 0 | 0 |
| 0002 | 2.1.1 | Program management, CLIN 0002 | 0 | 14952.5 | 14952.5 | 14952.5 | 14952.5 | 14952.5 | 14952.5 | 14952.5 | 14952.5 | 14952.5 | 15487.3 | 15487.3 | 15487.3 |
| 0002 | 2.2.1 | Flight mirror blanks | 0 | 153654 | 227932 | 5097.02 | 376489 | 5097.02 | 5097.02 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0002 | 2.2.2 | Focus mechanisms | 0 | 0 | 3649.79 | 3649.79 | 3649.79 | 3649.79 | 3649.79 | 3649.79 | 470924 | 3649.79 | 0 | 0 | 0 |
| 0002 | 2.3.1 | Primary grind and lightweight | 0 | 0 | 0 | 0 | 0 | 41913.7 | 41913.7 | 41913.7 | 41913.7 | 28868.7 | 29972 | 0 | 0 |
| 0002 | 2.3.2 | Primary polish and figure | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 55217.8 | 55217.8 | 55217.8 | 57328.2 | 57328.2 | 57328.2 |
| 0002 | 2.3.3 | Primary coating | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0002 | 2.4.1 | Secondary and fold mirror fabrication | 0 | 0 | 88693.7 | 20726.5 | 20726.5 | 54710.1 | 20726.5 | 20726.5 | 20726.5 | 20726.5 | 0 | 0 | 0 |
| 0002 | 2.4.2 | Secondary and fold mirror coating | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3228.82 | 54204.2 | 0 |
| 0002 | 2.5.1 | Metering structure machining | 0 | 0 | 135164 | 40495.4 | 40495.4 | 89043.4 | 40495.4 | 40495.4 | 40495.4 | 0 | 0 | 0 | 0 |
| 0002 | 2.5.2 | Structure finishing | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4348.31 | 48041.5 | 0 | 0 | 0 |
| 0002 | 2.6.1 | Telescope assembly and alignment | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 88448.7 | 45969.2 | 45969.2 |
| 0002 | 2.7.1 | Optical acceptance test | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0002 | 2.7.2 | Environmental acceptance test | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0002 | 2.8.1 | Packaging and delivery | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0003 | 3.1.1 | Program travel | 5324.25 | 5324.25 | 6274.6 | 0 | 15148.4 | 0 | 0 | 0 | 7900.5 | 0 | 0 | 0 | 0 |
|   |   | CLIN 0001 | 264707 | 512266 | 464149 | 257101 | 166483 | 56697.4 | 87981.6 | 145045 | 156459 | 49924.9 | 0 | 0 | 0 |
|   |   | CLIN 0002 | 0 | 168606 | 470392 | 84921.2 | 456313 | 209366 | 126835 | 176956 | 648578 | 171457 | 194465 | 172989 | 118785 |
|   |   | CLIN 0003 | 5324.25 | 5324.25 | 6274.6 | 0 | 15148.4 | 0 | 0 | 0 | 7900.5 | 0 | 0 | 0 | 0 |
|   |   | Total | 270032 | 686197 | 940816 | 342022 | 637945 | 266064 | 214816 | 322001 | 812937 | 221382 | 194465 | 172989 | 118785 |
|   |   | Cumulative | 270032 | 956229 | 1,897,044.67 | 2,239,066.86 | 2,877,011.41 | 3,143,075.24 | 3,357,891.69 | 3,679,892.24 | 4,492,829.68 | 4,714,211.35 | 4,908,676.28 | 5,081,665.13 | 5,200,449.75 |

… (more columns in the original file)

**Sheet: Budget Detail**

| Negotiated budget by work package, cost element and month |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Filter on the Element column. Baseline is frozen at award and changes only with a contract modification. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CLIN | L3 | WBS | Work package | Element | 2026-03-31 | 2026-04-30 | 2026-05-31 | 2026-06-30 | 2026-07-31 | 2026-08-31 | 2026-09-30 | 2026-10-31 | 2026-11-30 | 2026-12-31 | 2027-01-31 |
| 0001 | 1.1 | 1.1.1 | Program management, CLIN 0001 | Hours | 160 | 160 | 160 | 160 | 160 | 160 | 160 | 160 | 160 | 160 | 0 |
| 0001 | 1.1 | 1.1.1 | Program management, CLIN 0001 | Direct labor | 8690 | 8690 | 8690 | 8690 | 8690 | 8690 | 8690 | 8690 | 8690 | 8690 | 0 |
| 0001 | 1.1 | 1.1.1 | Program management, CLIN 0001 | Fringe | 2911.15 | 2911.15 | 2911.15 | 2911.15 | 2911.15 | 2911.15 | 2911.15 | 2911.15 | 2911.15 | 2911.15 | 0 |
| 0001 | 1.1 | 1.1.1 | Program management, CLIN 0001 | Overhead | 4171.2 | 4171.2 | 4171.2 | 4171.2 | 4171.2 | 4171.2 | 4171.2 | 4171.2 | 4171.2 | 4171.2 | 0 |
| 0001 | 1.1 | 1.1.1 | Program management, CLIN 0001 | Material | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.1 | 1.1.1 | Program management, CLIN 0001 | Subcontract | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.1 | 1.1.1 | Program management, CLIN 0001 | Handling | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.1 | 1.1.1 | Program management, CLIN 0001 | Travel | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.1 | 1.1.1 | Program management, CLIN 0001 | G&amp;A | 2286.99 | 2286.99 | 2286.99 | 2286.99 | 2286.99 | 2286.99 | 2286.99 | 2286.99 | 2286.99 | 2286.99 | 0 |
| 0001 | 1.1 | 1.1.1 | Program management, CLIN 0001 | Total cost | 18059.3 | 18059.3 | 18059.3 | 18059.3 | 18059.3 | 18059.3 | 18059.3 | 18059.3 | 18059.3 | 18059.3 | 0 |
| 0001 | 1.2 | 1.2.1 | Requirements and ICD | Hours | 167 | 167 | 106 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.2 | 1.2.1 | Requirements and ICD | Direct labor | 11829.5 | 11829.5 | 7261 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.2 | 1.2.1 | Requirements and ICD | Fringe | 3962.88 | 3962.88 | 2432.43 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.2 | 1.2.1 | Requirements and ICD | Overhead | 5678.16 | 5678.16 | 3485.28 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.2 | 1.2.1 | Requirements and ICD | Material | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.2 | 1.2.1 | Requirements and ICD | Subcontract | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.2 | 1.2.1 | Requirements and ICD | Handling | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.2 | 1.2.1 | Requirements and ICD | Travel | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.2 | 1.2.1 | Requirements and ICD | G&amp;A | 3113.23 | 3113.23 | 1910.91 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.2 | 1.2.1 | Requirements and ICD | Total cost | 24583.8 | 24583.8 | 15089.6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.2 | 1.2.2 | Error budget and tolerancing | Hours | 233 | 233 | 232 | 52 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.2 | 1.2.2 | Error budget and tolerancing | Direct labor | 15710.5 | 15710.5 | 15642 | 3562 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.2 | 1.2.2 | Error budget and tolerancing | Fringe | 5263.02 | 5263.02 | 5240.07 | 1193.27 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.2 | 1.2.2 | Error budget and tolerancing | Overhead | 7541.04 | 7541.04 | 7508.16 | 1709.76 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.2 | 1.2.2 | Error budget and tolerancing | Material | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.2 | 1.2.2 | Error budget and tolerancing | Subcontract | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.2 | 1.2.2 | Error budget and tolerancing | Handling | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.2 | 1.2.2 | Error budget and tolerancing | Travel | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.2 | 1.2.2 | Error budget and tolerancing | G&amp;A | 4134.61 | 4134.61 | 4116.58 | 937.429 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.2 | 1.2.2 | Error budget and tolerancing | Total cost | 32649.2 | 32649.2 | 32506.8 | 7402.46 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.3 | 1.3.1 | Optical prescription | Hours | 340 | 340 | 340 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.3 | 1.3.1 | Optical prescription | Direct labor | 21950 | 21950 | 21950 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.3 | 1.3.1 | Optical prescription | Fringe | 7353.25 | 7353.25 | 7353.25 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.3 | 1.3.1 | Optical prescription | Overhead | 10536 | 10536 | 10536 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.3 | 1.3.1 | Optical prescription | Material | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.3 | 1.3.1 | Optical prescription | Subcontract | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.3 | 1.3.1 | Optical prescription | Handling | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.3 | 1.3.1 | Optical prescription | Travel | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.3 | 1.3.1 | Optical prescription | G&amp;A | 5776.69 | 5776.69 | 5776.69 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.3 | 1.3.1 | Optical prescription | Total cost | 45615.9 | 45615.9 | 45615.9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.3 | 1.3.2 | Stray light analysis | Hours | 0 | 140 | 140 | 140 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.3 | 1.3.2 | Stray light analysis | Direct labor | 0 | 8725 | 8725 | 8725 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.3 | 1.3.2 | Stray light analysis | Fringe | 0 | 2922.88 | 2922.88 | 2922.88 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.3 | 1.3.2 | Stray light analysis | Overhead | 0 | 4188 | 4188 | 4188 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.3 | 1.3.2 | Stray light analysis | Material | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.3 | 1.3.2 | Stray light analysis | Subcontract | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.3 | 1.3.2 | Stray light analysis | Handling | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.3 | 1.3.2 | Stray light analysis | Travel | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.3 | 1.3.2 | Stray light analysis | G&amp;A | 0 | 2296.2 | 2296.2 | 2296.2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.3 | 1.3.2 | Stray light analysis | Total cost | 0 | 18132.1 | 18132.1 | 18132.1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.4 | 1.4.1 | Metering structure design | Hours | 310 | 310 | 310 | 310 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.4 | 1.4.1 | Metering structure design | Direct labor | 18930 | 18930 | 18930 | 18930 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.4 | 1.4.1 | Metering structure design | Fringe | 6341.55 | 6341.55 | 6341.55 | 6341.55 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.4 | 1.4.1 | Metering structure design | Overhead | 9086.4 | 9086.4 | 9086.4 | 9086.4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.4 | 1.4.1 | Metering structure design | Material | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.4 | 1.4.1 | Metering structure design | Subcontract | 15000 | 15000 | 15000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0001 | 1.4 | 1.4.1 | Metering structure design | Handling | 900 | 900 | 900 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

… (273 more rows and more columns in the original file)

… (20 more sheets in the original file: Budget Changes, Forecast, Calc, Labor Data, Payroll Data, Ledger Data, Accruals, POs, Milestones, Hours To Go, Purchases To Go, Budget Hours, Budget Purchases, Codes, Note Map, Ledger Map, Transfers, FabTrack Bridge, Checks, Log)

## CBET\_Cost\_Procedure.docx

[Open the file](output/CBET_Cost_Procedure.docx) · Word document, 46 KB

Job 26117, contract FA9451-26-C-X047. In effect from Monday 15 June 2026. Janice Howell approves changes.

#### 1. Five rules

- **Each CLIN stands alone.** Cost, funds and vouchers are kept by CLIN. Money on one cannot cover another.

- **The same kind of cost is treated the same way on every job.** Metrology, calibration, perishable tooling and shop supplies are Manufacturing overhead, including when the work is for CBET.

- **Cost counts when we receive the goods or the work is done,** not when the invoice posts.

- **Check funds before committing.** A purchase order uses up funds the day it becomes non-cancellable.

- **Only the contracting officer (CO) can change price, scope, delivery or funds.** If the COR or anyone else asks for more work, tell Katherine the same day.

#### 2. Charge codes

Bradley imports CBET_Charge_Codes_26117.csv so the codes are live on Monday 15 June. Codes 11 to 31 match the WBS. For example, 14 is WBS 1.4. Add 50 for rework.

| **Code** | **Name on screen**   | **CLIN** | **Use it for**                                                                                           | **Status**               |
|----------|----------------------|----------|----------------------------------------------------------------------------------------------------------|--------------------------|
| 11       | 1-1 PROG MGMT EDU    | 0001     | Planning, status, reviews through CDR, Exhibit A data for the EDU phase                                  | Open                     |
| 12       | 1-2 SYSTEMS ENG      | 0001     | Requirements, ICD, verification, error budget, tolerances. All units                                     | Open                     |
| 13       | 1-3 OPTICAL DESIGN   | 0001     | Prescription, layout, ghost and stray light, baffles                                                     | Open                     |
| 14       | 1-4 OPTO-MECH DESIGN | 0001     | Structure, mounts, bipods, FEA, coupons, drawings                                                        | Open                     |
| 15       | 1-5 TOOLING-NULL OPT | 0001     | All laps, chucks, work-holding, lift fixtures and null optics, including those first used on S/N 001-003 | Open                     |
| 16       | 1-6 EDU PRIMARY      | 0001     | EDU primary mirror: blank, grind, polish, coating                                                        | Open                     |
| 17       | 1-7 EDU STRUCT-ASSY  | 0001     | EDU housings, truss, nodes, bipods, assembly and alignment                                               | Open                     |
| 18       | 1-8 EDU QUAL TEST    | 0001     | Qualification plan, vibration and thermal-vacuum test, report                                            | Open                     |
| 21       | 2-1 PROG MGMT PROD   | 0002     | Planning, schedule, risk and reporting for S/N 001-003                                                   | Open                     |
| 22       | 2-2 BLANKS-FOCUS     | 0002     | Flight blanks and focus mechanisms: price, spec, supplier coordination, source inspection                | Open                     |
| 23       | 2-3 PRIMARY MIRRORS  | 0002     | Grinding to coating of the three production primaries after blanks arrive                                | On hold until 3 Aug 2026 |
| 24       | 2-4 SECONDARY-FOLD   | 0002     | Secondary mirrors and fold flats, S/N 001-003                                                            | Open                     |
| 25       | 2-5 PROD STRUCTURES  | 0002     | Production metering structures: stock, machining, heat treat, finish                                     | Open                     |
| 26       | 2-6 TELESCOPE ASSY   | 0002     | Assembly and alignment of S/N 001-003                                                                    | On hold until 4 Jan 2027 |
| 27       | 2-7 ACCEPTANCE TEST  | 0002     | Optical and environmental acceptance tests                                                               | On hold until 1 Apr 2027 |
| 28       | 2-8 PACK AND DELIVER | 0002     | Containers, packing, shipping                                                                            | On hold until 1 Jul 2027 |
| 31       | 3-1 TRAVEL           | 0003     | Fares, lodging, M&IE, trip incidentals. No labor                                                         | Open                     |
| 67       | 1-7 REWORK EDU STR   | 0001     | Scrap, remake and repair on the EDU structure. Reported in 1.7                                           | Open                     |
| 75       | 2-5 REWORK PROD STR  | 0002     | Scrap, remake and repair on production structures. Reported in 2.5                                       | Open                     |

**What each crew sees**

| **Crew**                                     | **Codes on the screen now**                                                              | **Added later**          |
|----------------------------------------------|------------------------------------------------------------------------------------------|--------------------------|
| Machine shop (MCH)                           | 15 tooling, 16 EDU primary, 17 EDU structure, 25 production structures, 67 and 75 rework | 23, when 15 is taken off |
| Optics (OPT)                                 | 15 tooling, 16 EDU primary, 24 secondary and fold                                        | 23                       |
| Assembly (ASY)                               | 17 EDU structure, 18 qualification, 67 rework                                            | 26, 27, 28               |
| Engineering (ENG), including Mfg Engineering | 12, 13, 14, 15, 16, 17, 18, 22, 25                                                       | 26, 27                   |
| Program office (PMO)                         | 11 EDU phase, 21 production                                                              | 28                       |
| Accounting (ACC)                             | 31 travel. No labor                                                                      |                          |

- No shop, optics or assembly crew has more than six. Engineering has nine until 12 and 13 close this summer.

- **Tooling is always 15,** even laps, chucks and lift fixtures first used on S/N 001 to 003. The contract puts all of it in CLIN 0001.

- **Rework** means scrap, remake or repair. Use 67 for the EDU structure and 75 for production structures. On other codes, start the note with REWORK. The workbook picks it up.

- **Codes on hold** (23, 26, 27, 28) are released by Bradley when Chidi asks. When 23 opens on 3 August, Bradley takes the machine shop off 15 and puts it on 23, which keeps them at six.

**Where common charges go**

| **Charge**                                                                     | **Goes to**                       | **Why**                                                      |
|--------------------------------------------------------------------------------|-----------------------------------|--------------------------------------------------------------|
| Laps and vacuum chuck for production mirrors, lift fixtures for S/N 001 to 003 | 15, CLIN 0001                     | One-time tooling, wherever first used                        |
| Work-holding for longerons                                                     | 15                                | Tooling. Machining the longerons themselves is 25            |
| Diamond wheels bought only for the EDU primary                                 | 16                                | Contract-specific                                            |
| Replacement inserts, pads, compounds, shop supplies                            | Overhead                          | Perishable tooling, every job                                |
| CMM and interferometer time, calibration                                       | OH-MET and overhead               | Metrology, every job. We told the Government so before award |
| Production schedule, staffing and risk                                         | 21                                | The EDU schedule and design reviews are 11                   |
| Visit to the blank supplier                                                    | 31 for the trip, 22 for the hours | Hours follow the work                                        |
| Cost before 16 February 2026, alcohol                                          | Unallowable account               | Not chargeable to this or any Government contract            |

- FabTrack holds 24 sequences on a job. This uses 22. The two spares are for a contract change or mirror rework. Janice approves their use.

- **Old codes 00, 10 and 20** take time worked through Sunday 14 June. Tunde posts the transfers on the Transfers sheet by Friday 19 June. Then Bradley closes the three codes.

#### 3. Time

| **Who**                                                                                                         | **What**                                                                                                           | **By when**                          |
|-----------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------|--------------------------------------|
| Everyone                                                                                                        | Records own hours, every job, all hours worked, paid or not. The note says what was worked on                      | Daily, by 10:00 the next working day |
| Shop, optics and assembly leads                                                                                 | May still key for the crew, but every day and from what each person reports. Each person signs the weekly printout | Daily. Signed by Monday noon         |
| Supervisor: Chidi (engineering, program office), Luis (machine shop, assembly), optics lead, Reggie (metrology) | Reviews and approves the week, including the code                                                                  | Monday noon                          |
| Tunde                                                                                                           | Chases anything missing or unapproved                                                                              | Monday, end of day                   |
| Reggie's lab                                                                                                    | Charges OH-MET for all work, CBET included                                                                         | Daily                                |

- **Corrections.** The employee asks, the supervisor approves, and Tunde posts a transfer line. Nobody overwrites. FabTrack has no reason field, so Tunde keeps a log with the line number, old and new code, reason, and both names. He also adds reasons for the 26 CBET edits already made, by 26 June.

- **Unpaid hours count.** A salaried person's cost per hour is the week's salary divided by all hours worked. Leaving hours out shifts cost onto CBET.

- **Overtime premium** stays in Manufacturing overhead. The contract approves no overtime premium, so Katherine asks the CO before overtime is planned for CBET.

- **Approvers' own time.** Chidi approves the leads. Janice approves Chidi, Reggie and Tunde.

- Janice picks five people each month, asks what they are working on, and compares it with their time.

#### 4. Purchases and travel

- **One code per PO line.** Randy picks it from the WBS and Chidi confirms it. Open POs move to these codes by 19 June: P-31809 to 14, P-31841 to 22, P-31866 to 25, P-31870 to 18, P-31873 to 16.

- **Funds check.** Before releasing any CBET order over \$10,000, or any order with a cancellation charge, Randy sends Tunde the price, terms and delivery date. Tunde adds it to the Funding sheet. If cost to date, the next two months and what we would owe on cancellation exceed the CLIN's allotment, the order waits for funds. Only Samuel can decide otherwise, in writing.

| **Worked example: Baja order R-4471, CLIN 0002**                          | **31 July**   | **31 August** |
|---------------------------------------------------------------------------|---------------|---------------|
| Cost incurred by then, with handling and G&A                              | \$1,133,968   | \$1,350,437   |
| Owed if Baja is cancelled: 60 percent of \$361,900, with handling and G&A | \$263,396     | \$263,396     |
| Total                                                                     | \$1,397,364   | \$1,613,833   |
| CLIN 0002 allotment for cost                                              | \$1,225,000   | \$1,225,000   |
| **Over the allotment, so the order waits**                                | **\$172,364** | **\$388,833** |

- **Consent.** The CO has consented to Harrowgate and Baja Motion only. Unless we have an approved purchasing system, we need consent for any time-and-materials or cost-type subcontract, and for any fixed-price one above \$302,909 (5 percent of estimated cost). Sabino, P-31809, is time-and-materials and has no consent. Katherine requests it by 19 June.

- **Receiving.** Randy logs each delivery, accepted milestone and subcontractor's hours on the day. He sends Tunde the list of everything received but not invoiced by working day 5.

- **Company card.** Receipt, code and purpose go to Tunde within five days of purchase. Perishable tooling goes to overhead, not the job.

- **Travel** uses code 31. Hours go to the work that needed the trip. Trips other than 4, 6, 7 and 9 need COR approval first. Lodging and meals are limited to federal per diem. Alcohol goes to the unallowable account.

#### 5. Rates and vouchers

- **Post year-to-date rates on working day 12.** Tunde first takes out unallowable accounts. Today these are 7670 (air permit settlement), 8210 (interest), 8220 (donations), 8230 (hospitality), 8240 (bad debts) and 8250 (income tax). Janice reviews any new account.

- **Ceilings (H-5).** We claim the lower of actual and ceiling. Manufacturing overhead is 129.4% against a 124.0% ceiling. The difference is our loss.

- **A004 rates.** The A004 is due before that month's rates are posted, so it uses the month before. The next A004 shows the adjustment.

- **Vouchers** use provisional rates: fringe 33.5%, Engineering overhead 48.0%, Manufacturing overhead 118.0%, handling 6.0%, G&A 14.5%. Tunde prepares one per CLIN and ACRN, no more than every two weeks. Janice checks it against the voucher basis on the Rates sheet, not against FabTrack. Fee follows the contract ratio. After 85 percent of the fee is paid, the CO may withhold up to 15 percent or \$100,000, whichever is less.

- **Tell DCMA when rates move.** Katherine writes to the administrative contracting officer (ACO) when an allowable rate, after the ceiling, is more than two points from provisional. Engineering and Manufacturing overhead are past that now. First letter by 26 June.

- **Final 2026 rates** go to DCMA and DCAA by 30 June 2027.

#### 6. Month-end

| **Working day** | **Step**                                                                                                              | **Who**             |
|-----------------|-----------------------------------------------------------------------------------------------------------------------|---------------------|
| 2               | Last timesheets in and approved                                                                                       | Supervisors         |
| 5               | Payables cutoff. Received-not-invoiced list. Milestones closed, hours and purchases to go                             | Tunde, Randy, Chidi |
| 8               | Job ledger locked. Exports run after the lock and pasted into the workbook. Checks cleared                            | Bradley, Tunde      |
| 9               | Variance explanations written. Cost review: Chidi, Tunde, Luis, Randy                                                 | Chidi               |
| A004 date       | Janice approves. Katherine emails the A004 and the A002 schedule to the COR and CO. Samuel gets his page the same day | Janice, Katherine   |
| 12              | Pools closed, year-to-date rates posted                                                                               | Tunde               |

**Dates through December.** The 2026 holidays are taken out.

| **Month closed** | **Timesheets (2)** | **Payables and accruals (5)** | **Ledger lock (8)** | **A004 and A002 due** | **Rates posted (12)** |
|------------------|--------------------|-------------------------------|---------------------|-----------------------|-----------------------|
| May              | Tue 2 Jun          | Fri 5 Jun                     | Wed 10 Jun          | **Mon 15 Jun**        | Tue 16 Jun            |
| June             | Thu 2 Jul          | Wed 8 Jul                     | Mon 13 Jul          | **Wed 15 Jul**        | Fri 17 Jul            |
| July             | Tue 4 Aug          | Fri 7 Aug                     | Wed 12 Aug          | **Fri 14 Aug**        | Tue 18 Aug            |
| August           | Wed 2 Sep          | Tue 8 Sep                     | Fri 11 Sep          | **Tue 15 Sep**        | Thu 17 Sep            |
| September        | Fri 2 Oct          | Wed 7 Oct                     | Mon 12 Oct          | **Thu 15 Oct**        | Fri 16 Oct            |
| October          | Tue 3 Nov          | Fri 6 Nov                     | Wed 11 Nov          | **Fri 13 Nov**        | Tue 17 Nov            |
| November         | Wed 2 Dec          | Mon 7 Dec                     | Thu 10 Dec          | **Tue 15 Dec**        | Wed 16 Dec            |
| December         | Tue 5 Jan 2027     | Fri 8 Jan                     | Wed 13 Jan          | **Fri 15 Jan 2027**   | Tue 19 Jan            |

#### 7. The customer report (A004)

- It goes by email to the COR and CO by the 15th, or the business day before if the 15th is not one. Print the four A004 sheets.

- It shows hours by category and cost by element for each level 3 element, with budget, for the month and to date. For each CLIN it adds funds, commitments, three months of forecast and the estimate at completion.

- An element more than 10 percent **and** \$10,000 from budget, for the month or to date, needs an explanation. The sheet marks it. Chidi writes the cause, the effect and what happens next.

- The budget is the negotiated estimate. It changes only with a contract modification. Janice approves the change.

- After sending, Tunde saves a dated copy and adds a line to the Log sheet.

#### 8. Progress and forecast

- **Progress** comes from milestones, with the weights agreed with the program office on 23 March. A milestone counts when its evidence is filed. Program management earns its monthly budget and trips earn when complete. Percent of budget spent is not a measure of progress and is not used.

- **Forecast.** By working day 5 Chidi updates hours and purchases to go for every open package. Paid-for work and received goods come out.

- **Level 4** is managed on the WP Status sheet. The budget, milestones and hours to go are all at level 4. Actuals split by the time note, so keep the notes specific.

#### 9. What we must tell the Government

| **What**                               | **When**                                                                                                                                                            | **Who sends, to whom**             |
|----------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------|
| **Limitation of funds,** 52.232-22(c)  | When cost to date plus the next 60 days passes 75 percent of a CLIN's allotment. **Due now on CLINs 0001 and 0002: Fri 12 June.** Retest every month                | Katherine, to CO. Copy ACO and COR |
| **End of funded period,** 52.232-22(d) | 60 days before 30 September, with the amount needed. By **Fri 31 July**                                                                                             | Katherine, to CO. Copy ACO and COR |
| **CLIN 0003 funds**                    | 75 percent is passed with Trip 7 on 18 November. By **Fri 18 September**                                                                                            | Katherine, to CO. Copy ACO and COR |
| **Limitation of cost,** 52.232-20      | Once a CLIN is fully funded: at 75 percent of estimated cost within 60 days, or when the total will be higher or much lower than estimated. Send a revised estimate | Katherine, to CO. Copy ACO and COR |
| **Progress report,** A001              | 15 days after quarter end: Wed 15 July, Thu 15 October, Fri 15 January 2027. Confirm the report due 15 April was sent                                               | Chidi, to COR                      |
| **Drawing package,** A003              | Fri 31 July                                                                                                                                                         | Chidi, to COR                      |
| **EDU qualification report,** A005     | Fri 18 December                                                                                                                                                     | Chidi, to COR                      |
| **Key person change,** H-1             | 15 days before. Program manager or lead optical engineer                                                                                                            | Katherine, to CO                   |
| **New subcontract or trip**            | Before award (52.244-2). Before travel (H-6)                                                                                                                        | Katherine, to CO. Chidi, to COR    |
| **Changes,** 52.243-2                  | Within 30 days of a written change order. Open a spare code first                                                                                                   | Katherine, to CO                   |
| **Rates moved,** DCMA letter 26-0119   | When actual rates differ significantly from provisional                                                                                                             | Katherine, to ACO                  |

#### 10. Other dates

| **Date**         | **What**                                                                                                                               |
|------------------|----------------------------------------------------------------------------------------------------------------------------------------|
| Mon 15 June      | New codes live. First A004 and A002 due. Baja order R-4471 stays on hold                                                               |
| Fri 19 June      | Baja quote expires. Transfers posted, old codes closed. Sabino consent requested                                                       |
| Fri 17 July      | Flight blanks due. Milestone 3 adds about \$371,000 to CLIN 0002. Trip 6                                                               |
| Fri 7 August     | New CLIN 0002 funds needed by now. Current funds last to about 13 August                                                               |
| Fri 18 September | Decide whether the November test slot holds. The vendor's 10 percent fee applies only until 60 days before the test (Mon 21 September) |
| Wed 30 September | End of the period the current funds were estimated to cover                                                                            |
| Mid-October      | CLIN 0001 reaches its allotment                                                                                                        |

**Records.** Tunde keeps exports, approvals, the correction log, receiving evidence and each issued report in the contract file for three years after final payment.

## CBET\_Cover\_Note.docx

[Open the file](output/CBET_Cover_Note.docx) · Word document, 39 KB

**To:** Janice Howell, Samuel Mitchell **From:** Cost Estimating **Date:** 12 June 2026 **Ticket:** FIN-2291

**CBET: hold the Baja order and send a funding notice today**

#### Where the job stands at 31 May

We have incurred **\$1,797,809** of cost. The forecast at completion is **\$6,087,450**, which is \$29,274 over the contract's estimated cost. The two main CLINs differ, and one cannot cover the other:

|                       | **Estimated cost** | **Spent** | **Earned** | **Forecast** | **Over (under)** | **Funds run out**   |
|-----------------------|--------------------|-----------|------------|--------------|------------------|---------------------|
| CLIN 0001, EDU        | \$2,160,814        | 56%       | 45%        | \$2,243,977  | **\$83,163**     | mid-October         |
| CLIN 0002, production | \$3,850,291        | 15%       | 17%        | \$3,799,797  | (\$50,494)       | **about 13 August** |

CLIN 0001 is over because of mirror mounts (\$33,000), drawings (\$24,000), EDU polishing (\$20,000) and the optical prescription (\$15,000), partly offset elsewhere.

**Margin.** The fee is fixed at \$420,777. We expect to keep about **\$370,000**, mainly because Manufacturing overhead is at 129.4% and we can claim only 124%. If the Government does not fund the CLIN 0001 overrun, that falls to about \$286,000. Underspending does not add to the fee.

#### What we need to do now

1.  **Today: Katherine sends the limitation of funds notice** for CLINs 0001 and 0002. Both pass 75 percent of their funds by the end of July. We need about \$699,000 more on CLIN 0002 to cover work through 30 September plus the Baja order. The draft is on the Notice sheet.

2.  **Randy does not release Baja on Monday.** See below.

3.  **Monday: the first A004 goes out,** with the A002 schedule. It tells the Government that CLIN 0001 is forecast over. Janice, please read that page first. Tunde should paste in exports run after the 10 June ledger lock, because ours were run on 8 June.

4.  **Samuel names our funding contact** to the contracting officer in writing. I suggest Katherine. It has been open since February.

5.  **Janice and Katherine:** check any voucher already billed against \$1,619,304 (cost and fee at provisional rates). Request consent for Sabino, our time-and-materials subcontract, which has none. Remove \$158,710 of unallowable cost from the posted pools before DCMA sees them.

6.  **Chidi confirms the EDU dates.** The test lab is booked for November, but his hours show alignment running into December. The report is due 18 December. Drawings are due 31 July, but his hours run through August.

#### Answers to the email thread

| **Who**       | **Answer**                                                                                                                                                                                                                                                                                                                                                                                                           |
|---------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Samuel**    | Your one page is the Summary sheet, with margin if we run over or under. **Do not buy the earned value system.** The contract does not require it, and at \$6.5 million we are well under the \$20 million DoD threshold. Only the contracting officer could add it. The milestone tracking in the workbook is enough.                                                                                               |
| **Katherine** | **We are not comfortable, and this cannot wait until fall.** The \$1.68M uses salary over 40 hours and leaves out \$213,360 of goods and work not yet invoiced. The \$3.38M includes fee and adds up three separate CLINs. A funding mod takes six to eight weeks, and CLIN 0002 has about nine.                                                                                                                     |
| **Randy**     | **Please hold R-4471.** You have consent but not funds. Baja could not be cancelled for less than \$217,140. If work stopped on 31 July, we would owe \$172,000 more than CLIN 0002 has, and \$389,000 more by 31 August. The discount saves the Government about \$28,000 and adds nothing to our fee. Ask Baja by the 19th to hold the price, or to take the order with no cancellation charge until funds arrive. |
| **Luis**      | Your crews see six codes at most, and rework has its own. The bipod crash cost **\$6,226** on the job (34 hours and \$1,975 of titanium), plus \$643 of inserts in overhead. Friday keying has to change. You and the optics lead can still key, but daily, and each person signs.                                                                                                                                   |
| **Chidi**     | **33 codes: no.** FabTrack holds 24 and the customer wants level 3. WP Status gives you all 33 packages. **Metrology: no.** It is overhead on every job, and we told the Government so. Charging it to CBET as well would bill it twice. The 122 hours and the \$4,900 calibration come off. **Percent spent: no.** It puts the EDU at 56%. The milestones you agreed with the program office put it at 45%.         |
| **Reggie**    | Use OH-MET for everything, CBET included, starting now.                                                                                                                                                                                                                                                                                                                                                              |

#### What could move these numbers

The forecast rests on Chidi's hours to go of 29 May. Costs use April year-to-date rates, held at the contract ceilings, and assume the same rates in 2027. May rates post on 16 June, after the first A004, so any change will show in July's report. Baja is in at its \$385,000 list price.
