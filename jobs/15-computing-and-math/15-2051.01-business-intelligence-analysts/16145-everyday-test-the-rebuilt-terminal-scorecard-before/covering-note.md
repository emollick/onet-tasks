**BI-4817: Terminal Service Scorecard, build 1.0 RC2. Recommendation: do not promote.**

Beverly,

I've completed the BI-F-12 form and added the evidence tabs. All 21 requirements were tested: 10 passed and 11 failed. Five Severity 2 defects and one Severity 3 are open, and BI-STD-07 allows no open Severity 2.

| Defect | Severity | What is wrong | Rows affected |
|---|---|---|---|
| D-0263-01 | 2 | Shipments with delay code CR (held at customer request) still count in on-time %. System shows 94.6, down 0.7 from January; it should be 95.7, up 0.4. | 15 |
| D-0263-02 | 2 | Presidents' Day is counted as an operating day in transit days. System shows 1.75; it should be 1.67. | 16 |
| D-0263-03 | 2 | Region and System revenue per cwt is a simple average of the terminal values. System shows 24.96; it should be 22.73. | 4 |
| D-0263-04 | 2 | Six claims ($1,181) under the old Spartanburg code SPA are dropped. | 3 |
| D-0263-05 | 2 | On-time of exactly 97.0 shows Yellow instead of Green (Asheville). | 1 |
| D-0263-06 | 3 | GSP is labelled "Greenville" instead of "Greenville-Spartanburg". | 1 |

**Status and incentives:** Six statuses are wrong, all too low. Five are terminals whose managers' incentive uses the status: Asheville, Greenville-Spartanburg, Knoxville, Charlotte and Charleston. The sixth is the Georgia-Tennessee total.

**What is right:** Shipments, weight, revenue and prior-month on-time % agree on all 16 rows. The extracts match their control totals. For the five Severity 2 defects, applying the suspected wrong rule to the extracts gives the reported figure on every row.

**Retest**
- **Use February data again.** March has no company holiday, so a March run would look right even if the transit-day defect were not fixed.
- **Add test values.** No February row sits at exactly 94.0 on-time, and no February record carries the old codes GVL or MCN. The Defect Log lists the values to add.
- **March scorecard.** If the retest has not passed by the time it is prepared, it should come from the hand-built workbook again.

**Before you file it**
- The test dates are the ticket's open and due dates; please correct them if testing ran on other days.
- The tester sign-off is marked as awaiting Kayla Esposito's signature. Your line and Donna's are blank.

The file is `output/BI-4817_UAT_Test_Results.xlsx`.
