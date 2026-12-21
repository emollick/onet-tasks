# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 1\_Schedule\_A\_Performance\_Measures.docx

[Open the file](output/1_Schedule_A_Performance_Measures.docx) · Word document, 46 KB

**Schedule A**

**Performance measures for the Brooklyn and Moonachie plants**

Desbrosses Lighting Works, Inc. Attached to the 2027 Plant Incentive Plan. In effect January 1 to December 31, 2027.

#### 1. The six measures

There is one definition of each measure and it applies to both plants. Measures 1 to 3 drive payment. Measures 4 to 6 are reported beside them every quarter and are not paid; they show what the payment measures could hide.

| **No.** | **Measure**                           | **What it tells us**                                                                                             | **Better** | **Use**     |
|---------|---------------------------------------|------------------------------------------------------------------------------------------------------------------|------------|-------------|
| 1       | **Delivery as acknowledged**          | Did the customer’s full order line ship when we said it would, and not too early?                                | Higher     | **Payment** |
| 2       | **Field failure rate**                | How many of the fixtures we shipped failed in the first 90 days through a fault of ours?                         | Lower      | **Payment** |
| 3       | **Conversion cost per standard hour** | What did the plant spend for each hour of work it should have taken?                                             | Lower      | **Payment** |
| 4       | **Request date acknowledged**         | How often do we accept the date the customer asked for? Shows padded dates.                                      | Higher     | Reported    |
| 5       | **First-pass yield**                  | How many fixtures pass the plant’s inspections first time? Not paid, so that finding a fault never costs anyone. | Higher     | Reported    |
| 6       | **Burn-in coverage**                  | What share of fixtures is burned in before shipment? Shows tests skipped.                                        | Higher     | Reported    |

The weights and the threshold, target and maximum levels for Measures 1 to 3 are in section 4 of the plan.

#### 2. Rules for every measure

| **Subject**                          | **Rule**                                                                                                                                                                                                                                                             |
|--------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Who calculates**                   | The Controller, from the records named below. The plants do not supply figures. Either plant may re-perform the calculation from the same records.                                                                                                                   |
| **Plant**                            | The **Plant** field on the record: BK is Brooklyn, MN is Moonachie. For returns, the **Plant Built** field.                                                                                                                                                          |
| **Quarter**                          | Calendar quarter. The date that puts a record in a quarter is stated for each measure.                                                                                                                                                                               |
| **Working day**                      | Monday to Friday, less the days both plants are closed on the closure calendar issued before January 1, 2027. A later change to the calendar does not change the count.                                                                                              |
| **When the records are read**        | Delivery, cost and Measures 4 to 6: 40 calendar days after the quarter ends. Field failure rate: May 9, 2028, which is 40 days after the 90-day window closes on fixtures shipped December 31, 2027.                                                                 |
| **How wide to pull the ERP extract** | Every order line with a first acknowledged date, current promise date or shipment in the quarter, in the twelve months before it, or after it up to the extract date; with every shipment and every promise date change on those lines. A narrower pull loses lines. |
| **Rounding**                         | Round only the final result: delivery and Measures 4 to 6 to one decimal of a percent, field failure rate to two decimals, cost to the cent. Payment is worked out on the rounded figure.                                                                            |
| **Errors found later**               | The result is corrected and reissued. The correction is carried into the next payment.                                                                                                                                                                               |

#### 3. Measure 1: Delivery as acknowledged

**Definition.** The share of customer order lines, due in the quarter, whose full quantity shipped on or before the committed date with no part shipped more than five working days before it.

**Formula.** Compliant lines ÷ lines due.

**Records.** ERP order lines, shipments and promise date change log.

##### Steps

1.  **Find the line.** One line is one sales order number and line number. If the order number ends in -B1 it is a balance order: join it to the original order of the same number and line, and add its quantity to the original. It is never counted as a line of its own. A release against a blanket order (-R1, -R2 and so on) is a line of its own.

2.  **Set the committed date.** Start with First_Ack_Ship_Date on the original line. Take the change log entries for that line in order of Log_ID. An entry moves the committed date to its New_Promise only if all three are true: Entered_By begins CS-; Cust_Ref is filled in; and Entered is on or before the committed date as it stands at that point. Ignore every other entry. Do not use the Reason or Note fields.

3.  **Decide whether the line counts.** It counts in the quarter that contains its committed date. Leave it out if Cancel_Date is on or before the committed date.

4.  **Test the quantity.** Add all shipments on the line, including its balance order, with Ship_Date on or before the committed date. The line passes if they equal or exceed the full quantity.

5.  **Test for early shipment.** For each shipment before the committed date, count the working days from the ship date to the committed date, leaving out the ship date and counting the committed date. If any shipment is more than five, the line fails.

6.  **Result.** A line that passes both tests is compliant. Divide compliant lines by all lines that count.

##### Particular cases

| **Case**                                                     | **Treatment**                                                                                                                                         |
|--------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Plant and customer agree a new date by telephone**         | The committed date does not move until Customer Service enters the customer’s own PO revision or e-mail, on or before the date it replaces.           |
| **Customer reissues the PO after the date has passed**       | Does not count. The date was already missed.                                                                                                          |
| **Customer asks for an earlier date, or for early shipment** | Counts like any other change once Customer Service has entered it with the reference. Enter it before shipping.                                       |
| **Customer cancels after the committed date**                | The line stays in and is not compliant.                                                                                                               |
| **Line not shipped when the records are read**               | The line stays in and is not compliant.                                                                                                               |
| **Late material, engineering, equipment or capacity**        | No allowance. These reasons are entered by the plant and no other record confirms them. The same causes are in the baseline the levels were set from. |
| **Balance order whose original line is not in the extract**  | Leave out. The original fell due in an earlier period.                                                                                                |

##### Worked examples

These are real lines from the August 3, 2026 extracts.

| **Order and line** | **What happened**                                                                                                                   | **Committed date** | **Result**                         |
|--------------------|-------------------------------------------------------------------------------------------------------------------------------------|--------------------|------------------------------------|
| **B509633, 5**     | 7 acknowledged for Nov 11, 2025. Customer’s e-mail of Oct 28 moved it to Jan 15. All 7 shipped Jan 14.                              | Jan 15, 2026       | Compliant                          |
| **B509935, 2**     | 9 acknowledged for Jan 5. On Dec 22 a plant scheduler moved it to Jan 15, “cust aware,” no reference. 5 shipped Jan 5, 4 on Jan 15. | Jan 5, 2026        | Missed: 4 late                     |
| **B510458, 2**     | 16 acknowledged for Apr 27. 10 shipped Apr 22. Customer reissued the PO on May 11 for May 19, and the last 6 shipped then.          | Apr 27, 2026       | Missed: 6 late                     |
| **M23095, 2**      | 18 ordered for Jan 2. 11 shipped Dec 29 and the line was closed. Balance order M23095-B1 shipped 7 on Jan 26.                       | Jan 2, 2026        | Missed: 7 late. One line, one miss |
| **M23068, 2**      | 76 acknowledged for Jan 8. All shipped Nov 24, 28 working days early.                                                               | Jan 8, 2026        | Missed: early                      |
| **B509987, 2**     | 8 acknowledged for Feb 2. Plant moved it to Feb 18. Nothing shipped. Customer cancelled Feb 24.                                     | Feb 2, 2026        | Missed: cancelled after the date   |

#### 4. Measure 2: Field failure rate

**Definition.** Fixtures returned or reported within 90 calendar days of shipment with a fault caused by the plant, per 1,000 fixtures shipped. Each failure belongs to the period in which the fixture shipped, not the period in which it came back.

**Formula.** Failed fixtures × 1,000 ÷ fixtures shipped.

**Records.** RMA log and ERP shipments.

##### Steps

1.  **Fixtures shipped.** Add Qty_Shipped for the plant for all shipments with Ship_Date in the period.

2.  **Ship date of each return.** Look up the RMA’s Ship No in the shipments. Take that Ship_Date.

3.  **Window.** Keep the RMA if Date Reported less Ship_Date is 90 days or fewer and the Ship_Date is in the period.

4.  **Cause.** Keep it if QA Finding is one of the causes marked “counts” below.

5.  **Failed fixtures.** Add the Qty of the RMAs kept. Multiply by 1,000 and divide by fixtures shipped.

| **QA finding**                                                                  | **Treatment**                   | **Reason**                                                                                                                 |
|---------------------------------------------------------------------------------|---------------------------------|----------------------------------------------------------------------------------------------------------------------------|
| **Driver failure; LED board failure; Wiring / connection; Finish / mechanical** | Counts                          | The fault was in the fixture when it left. Bought-in parts are included because the plant’s tests are there to catch them. |
| **Pending**                                                                     | Counts until QA makes a finding | No one gains from an open finding. QA has needed 38 days at most, so few should remain when the log is read.               |
| **Freight damage; Installer error; Ordering error; No fault found**             | Does not count                  | Not caused by the plant.                                                                                                   |

**Period paid.** Fixtures shipped January 1 to December 31, 2027, taken together. The rate is also reported for each quarter as its window closes, for information. It is not paid by the quarter because the number of failures in a quarter is too small to be reliable.

**Worked example.** Moonachie shipped 13,650 fixtures in January to March 2026. Within 90 days of shipment, 91 were reported with a plant-caused finding and 1 was pending. 92 × 1,000 ÷ 13,650 = **6.74**.

#### 5. Measure 3: Conversion cost per standard hour

**Definition.** What the plant spent turning material into good fixtures in the quarter, including the cost of its failures in the field, for each standard hour of work it produced. Changes in volume and in general pay rates are taken out.

**Formula.** (Conversion accounts + plant-caused RMA cost − fixed amount) ÷ standard hours + fixed amount per hour.

**Records.** Plant cost ledger, build and test log, RMA log, and the standard hours in Annex 1.

##### Steps

1.  **Conversion accounts.** Add the quarter’s charges to the twelve accounts marked “counts” below. Before adding, divide the seven labor accounts (5110, 5120, 5130, 5140, 5210, 5220, 5230) by the pay-rate factor. Take out any payment made under this plan.

2.  **Plant-caused RMA cost.** Add Total Cost from the RMA log for RMAs with Date Reported in the quarter and a QA finding that counts under Measure 2, whatever the ship date.

3.  **Standard hours.** For each lot with Date Completed in the quarter, multiply Good Qty to Stock/Ship by the hours for the item in Annex 1. Add the lots.

4.  **Result.** Put these in the formula with the plant’s constants from Annex 2.

| **Accounts**                                                                                                                                                                                                                                                                                                     | **Treatment** | **Reason**                                                                                                            |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|-----------------------------------------------------------------------------------------------------------------------|
| 5110 Direct labor; 5120 Rework labor; 5130 Overtime premium; 5140 Payroll taxes and fringe; 5210 Supervision and scheduling; 5220 Inspection and test labor; 5230 Material handling and stockroom; 5310 Shop supplies; 5320 Repairs and maintenance; 5330 Utilities; 5350 Scrap; 5360 Expedited outbound freight | Counts        | The plant decides how much it uses. Moonachie keeps rework in 5110 and Brooklyn in 5120, so both accounts must be in. |
| 5010 Direct material; 5015 Inbound freight                                                                                                                                                                                                                                                                       | Left out      | Prices are set under company-wide contracts. The plants also book inbound freight differently.                        |
| 5410 Building rent; 5420 Building depreciation; 5430 Real estate tax and insurance                                                                                                                                                                                                                               | Left out      | Property decisions. Brooklyn is leased and Moonachie is owned.                                                        |
| 5440 Equipment depreciation; 5450 Corporate services                                                                                                                                                                                                                                                             | Left out      | Set by the capital committee and by the corporate headcount split.                                                    |

##### Particular cases

| **Case**                                    | **Treatment**                                                                                                                                                                                                                                                                                                               |
|---------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Why a fixed amount**                      | Some cost does not rise or fall with volume, and customers set the volume. Holding that part at its baseline amount per hour stops a busy quarter from looking efficient or a slow one wasteful.                                                                                                                            |
| **Pay-rate factor**                         | One plus the general change in the plant’s pay rates approved by the company after June 30, 2026 and in effect in the quarter, weighted by days. A 3% increase in effect all quarter gives 1.030. The Director of Human Resources issues the factors in writing before January 1, 2027. With no change the factor is 1.000. |
| **Standard hours when ERP routings change** | Annex 1 applies all year. The routing hours in ERP are not used, before or after they are revised.                                                                                                                                                                                                                          |
| **An item not in Annex 1**                  | Use the Annex 1 hours of the item in the same family with the nearest standard material cost. Keep it for the rest of the year.                                                                                                                                                                                             |
| **Pending RMAs**                            | Counted at the cost in the log when it is read.                                                                                                                                                                                                                                                                             |

**Worked example.** Moonachie, April to June 2026. Conversion accounts \$1,548,809; plant-caused RMA cost \$72,328; standard hours 21,072.5. (\$1,548,809 + \$72,328 − \$214,500) ÷ 21,072.5 = \$66.75. Add \$14.14: **\$80.89**.

#### 6. Measures 4 to 6: reported, not paid

| **Measure**                      | **Definition**                                                                                                                                                                                                                                                    | **Records and date**                               |
|----------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------|
| **4. Request date acknowledged** | Order lines with First_Ack_Ship_Date on or before Requested_Ship_Date ÷ all order lines. Leave out balance orders (-B1). Include cancelled lines.                                                                                                                 | Order lines, by First_Ack_Ship_Date in the quarter |
| **5. First-pass yield**          | 1 − (assembly inspection rejects + electrical test rejects + final inspection rejects) ÷ quantity started. Burn-in rejects are left out, so the figure does not improve when fewer fixtures are burned in. They are shown beside it per 1,000 fixtures burned in. | Build and test log, by Date Completed              |
| **6. Burn-in coverage**          | Burn-in quantity ÷ quantity started.                                                                                                                                                                                                                              | Build and test log, by Date Completed              |

#### Annex 1. Standard hours per fixture

From the 2026 time study, made at both plants by the same observers with the same method and approved by both plant managers on July 9, 2026. One figure per item, whichever plant builds it. Standard material cost is shown only to place new items.

| **Item** | **Description**                        | **Family** | **Material \$** | **Hours** |
|----------|----------------------------------------|------------|-----------------|-----------|
| DL-304   | Recessed downlight 3 in round, 900 lm  | Downlight  | 61.40           | **0.78**  |
| DL-306   | Recessed downlight 3 in square, 900 lm | Downlight  | 66.90           | **0.86**  |
| DL-412   | Recessed downlight 4 in round, 1500 lm | Downlight  | 70.20           | **0.84**  |
| DL-414   | Recessed downlight 4 in, adjustable    | Downlight  | 83.50           | **1.06**  |
| DL-618   | Recessed downlight 6 in, 2500 lm       | Downlight  | 79.80           | **0.93**  |
| DL-620   | Recessed wall-wash 6 in                | Downlight  | 88.10           | **1.02**  |
| CV-110   | Cove module 4 ft, static white         | Cove       | 52.60           | **0.72**  |
| CV-112   | Cove module 4 ft, tunable white        | Cove       | 74.30           | **0.88**  |
| CV-120   | Cove module 2 ft, RGBW                 | Cove       | 86.00           | **0.97**  |
| WS-210   | Wall sconce, ADA, frosted glass        | Sconce     | 88.70           | **1.31**  |
| WS-215   | Wall sconce, ADA, opal acrylic         | Sconce     | 79.40           | **1.22**  |
| WS-230   | Wall sconce, cast bronze               | Sconce     | 141.50          | **1.94**  |
| LN-402   | Linear slot 2.5 in, 4 ft               | Linear     | 118.20          | **1.72**  |
| LN-404   | Linear slot 2.5 in, 8 ft               | Linear     | 176.90          | **2.36**  |
| LN-412   | Linear slot, regressed, 4 ft           | Linear     | 139.00          | **2.04**  |
| LN-420   | Linear surface direct/indirect 8 ft    | Linear     | 214.30          | **2.81**  |
| LN-430   | Linear perimeter, corner mitred        | Linear     | 228.80          | **3.15**  |
| PN-501   | Pendant, spun aluminum 18 in           | Pendant    | 131.60          | **2.12**  |
| PN-505   | Pendant, spun aluminum 30 in           | Pendant    | 187.20          | **2.74**  |
| PN-520   | Pendant, blown glass cluster           | Pendant    | 296.40          | **3.65**  |
| PN-540   | Ring pendant 48 in                     | Pendant    | 342.70          | **4.10**  |
| PN-542   | Ring pendant 72 in                     | Pendant    | 431.50          | **5.02**  |
| CU-900   | Custom / modified, pendant             | Custom     | 512.00          | **6.40**  |
| CU-910   | Custom / modified, linear              | Custom     | 388.00          | **5.10**  |
| CU-920   | Historic reproduction, refurbish       | Custom     | 436.00          | **7.85**  |

#### Annex 2. Constants for Measure 3

|                               | **Brooklyn** | **Moonachie** |
|-------------------------------|--------------|---------------|
| **Fixed amount, per quarter** | \$277,200    | \$214,500     |
| **Fixed amount, per hour**    | \$25.57      | \$14.14       |

Set once from the twelve months ended June 30, 2026. The fixed amount is three times the intercept of a straight line fitted through the twelve months (conversion accounts against standard hours), to the nearest \$100. The amount per hour is the fixed amount divided by the plant’s average quarterly standard hours in that year: 10,842 for Brooklyn and 15,167 for Moonachie. The constants do not change during 2027.

#### Annex 3. Figures to test a calculation against

Anyone applying this Schedule to the records for the twelve months ended June 30, 2026 (ERP extracts run August 3, 2026; RMA log to July 31, 2026; pay-rate factor 1.000) should arrive at the figures below. The company closed both plants on July 4, September 1, November 27 and 28, December 25 and 26, 2025, and January 1, May 25 and July 3, 2026.

|                                                      | **Brooklyn** | **Moonachie** |
|------------------------------------------------------|--------------|---------------|
| Lines due                                            | 1,883        | 1,705         |
| Compliant lines                                      | 1,456        | 1,337         |
| **1. Delivery as acknowledged**                      | **77.3%**    | **78.4%**     |
| Fixtures shipped, July 2025 to March 2026            | 16,106       | 36,957        |
| Failed within 90 days (Moonachie includes 1 pending) | 46           | 194           |
| **2. Field failure rate, nine months**               | **2.86**     | **5.25**      |
| Conversion accounts                                  | \$3,492,288  | \$4,716,175   |
| Plant-caused RMA cost                                | \$83,736     | \$161,685     |
| Standard hours                                       | 43,369.3     | 60,668.3      |
| **3. Conversion cost per standard hour**             | **\$82.46**  | **\$80.40**   |
| **4. Request date acknowledged**                     | **77.4%**    | **75.5%**     |
| **5. First-pass yield**                              | **91.1%**    | **93.7%**     |
| **6. Burn-in coverage**                              | **100.0%**   | **47.2%**     |

For a full year, subtract four times the quarterly fixed amount in Measure 3. The field failure rate covers nine months because fixtures shipped April to June 2026 were still inside their 90 days when the log closed.

## 2\_Baseline\_Workbook\_FY2026.xlsx

[Open the file](output/2_Baseline_Workbook_FY2026.xlsx) · Excel workbook, 2.7 MB

**Sheet: Summary**

| Baseline for the 2027 performance measures |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Brooklyn and Moonachie, twelve months ended June 30, 2026. One set of definitions for both plants (Schedule A). |   |   |   |   |   |   |
| Twelve months | Brooklyn | Moonachie | Better plant | Pays? | June scorecard, Brooklyn | June scorecard, Moonachie |
| 1. Delivery as acknowledged | 0.7732 | 0.7842 | About even | Yes, 40% | 0.977 | 0.987 |
| 2. Field failure rate per 1,000 (nine months) | 2.8561 | 5.2493 | Brooklyn | Yes, 30% | 15.1 | 7.7 |
| 3. Conversion cost per standard hour | 82.4588 | 80.3997 | Moonachie | Yes, 30% | 207.41 | 96.2 |
| 4. Request date acknowledged | 0.7743 | 0.7552 | About even | No | none | none |
| 5. First-pass yield, three common stations | 0.9108 | 0.9371 | Moonachie | No | 0.989 | 0.983 |
| 6. Burn-in coverage | 1 | 0.4718 | Brooklyn | No | none | none |
| The scorecard columns are the nearest published figure, each plant on its own method: on-time delivery, RMA rate, cost per fixture and yield. They are not comparable with each other or with the new measure. The Bridge sheet walks from one to the other. Moonachie’s burn-in coverage has been 20% … |   |   |   |   |   |   |
| By quarter |   |   |   |   |   |   |
| Payment measures | Jul-Sep 2025 | Oct-Dec 2025 | Jan-Mar 2026 | Apr-Jun 2026 | 12 months |   |
| Delivery as acknowledged, Brooklyn | 0.7575 | 0.7942 | 0.7814 | 0.7604 | 0.7732 |   |
| Delivery as acknowledged, Moonachie | 0.7822 | 0.7764 | 0.8058 | 0.773 | 0.7842 |   |
| Field failure rate per 1,000, Brooklyn | 2.7773 | 3.0561 | 2.7759 | due Nov 2026 | 2.8561 |   |
| Field failure rate per 1,000, Moonachie | 3.87 | 4.745 | 6.7399 | due Nov 2026 | 5.2493 |   |
| Conversion cost per standard hour, Brooklyn | 82.2574 | 83.2685 | 82.0112 | 82.3644 | 82.4588 |   |
| Conversion cost per standard hour, Moonachie | 79.7932 | 79.893 | 80.6672 | 80.8922 | 80.3997 |   |
| Field failure rate: the last column is the nine months shipped July 2025 to March 2026. Fixtures shipped April to June 2026 are still inside their 90 days, so no figure is given for that quarter. |   |   |   |   |   |   |
| Order of the sheets |   |   |   |   |   |   |
| Bridge | June scorecard figures to the new measures, one change at a time |   |   |   |   |   |
| Choices | Each choice made and the reason |   |   |   |   |   |
| Delivery, Quality, Cost, Reported only | The measures by quarter, with the counts behind them |   |   |   |   |   |
| Levels | Recommended payment levels, tested on the baseline year; Draft 3 tested the same way |   |   |   |   |   |
| June scorecards | Every published June figure recalculated by the plant’s own method |   |   |   |   |   |
| Checks | Tillary’s count matched month by month; control totals |   |   |   |   |   |
| Settings | The typed-in choices that drive the formulas |   |   |   |   |   |
| Lines to Hours | The records as received, with the working added to the right |   |   |   |   |   |

**Sheet: Bridge**

| From the June scorecards to the new definitions, twelve months ended June 30, 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Each row changes one thing. The first figure is the plant’s published method; the last is the new measure. |   |   |   |   |   |
| Delivery |   |   |   |   |   |
| Step | Brooklyn | Change | Moonachie | Change | What changed |
| June scorecard, 12 months | 0.977 |   | 0.9875 |   | Brooklyn: lines completed, by last shipment. Moonachie: shipments. Both against the latest promise date. |
| Count every PO line once, in the period it was due, for its full quantity | 0.9723 | -0.0047 | 0.9008 | -0.0867 | Brings in open and cancelled lines; puts Moonachie’s balance orders back with the original line. |
| Ignore promise changes that carry no customer request | 0.8226 | -0.1497 | 0.8767 | -0.0241 | Removes changes keyed by plant schedulers, whatever the reason code. |
| Ignore customer changes entered after the date had passed | 0.8104 | -0.0122 | 0.871 | -0.0057 | Removes purchase orders reissued to match a late shipment. |
| Count a line as missed if any part ships more than five working days early | 0.7732 | -0.0372 | 0.7842 | -0.0868 | New measure: delivery as acknowledged. |
| Quality: returns per 1,000 fixtures |   |   |   |   |   |
| Step | Brooklyn | Change | Moonachie | Change | What changed |
| June scorecard, 12 months | 15.1031 |   | 7.675 |   | Brooklyn counts every RMA. Moonachie counts product faults only. Not comparable. |
| Both plants counting product faults only, by month received | 6.9812 | -8.1219 | 7.675 | 0 | On Moonachie’s own rule Brooklyn is the lower of the two. |
| Count by shipment date, reported within 90 days, shipped July 2025 to March 2026 | 2.8561 | -4.1251 | 5.2493 | -2.4257 | New measure: field failure rate. Ties each failure to the fixtures it came from. Nine months; last quarter not yet complete. |
| Cost |   |   |   |   |   |
| Step | Brooklyn | Change | Moonachie | Change | What changed |
| June scorecard, cost per fixture, 12 months | 207.406 |   | 96.1979 |   | Ledger total less material and inbound freight, per good fixture. |
| Leave out rent, property, equipment depreciation and corporate services | 155.92 | -51.4867 | 82.8533 | -13.3446 | Still per fixture. These are decided outside the plant. |
| Divide by standard hours instead of fixtures | 80.5245 | -75.3951 | 77.7371 | -5.1162 | Allows for what each plant builds. Hours from the 2026 time study. |
| Add the cost of plant-caused RMAs | 82.4588 | 1.9343 | 80.3997 | 2.6626 | New measure: conversion cost per standard hour. The volume adjustment is nil over the full baseline year. |
| For comparison: the same conversion accounts per hour at the routing hours now in ERP |   |   |   |   |   |
| Not used. Moonachie’s ERP hours run about 19% above the time study for what it built | 80.1641 |   | 65.5513 |   | ERP hours over time study: Brooklyn 0.4%, Moonachie 18.6% |
| Yield (reported, not paid) |   |   |   |   |   |
| Step | Brooklyn | Change | Moonachie | Change | What changed |
| June scorecard, 12 months | 0.9891 |   | 0.9828 |   | Brooklyn: good out over started (counts scrap only). Moonachie: final inspection only. |
| Both plants, rejects at assembly, electrical and final inspection | 0.9108 | -0.0783 | 0.9371 | -0.0458 | New measure: first-pass yield. |

**Sheet: Choices**

| Choices made, and why |   |   |   |
|---|---|---|---|
| Where the records or the comments allowed more than one answer. |   |   |   |
| No. | Question | Choice | Reason |
| 1 | Delivery: which date? | First acknowledgment sent to the customer. Not the request date, not the latest promise. | Contractors plan crews around it and it is never overwritten. About 22% of lines are requested inside lead time and acknowledged later from the start, so the request date would mark plants down for dates never agreed. The latest promise moves whenever a plant moves it. |
| 2 | Delivery: which changes move the date? | Only a change keyed by Customer Service with the customer’s PO revision or e-mail, entered on or before the date it replaces. | Customer Service has keyed the reference on every customer change since January 2025. No scheduler entry has one, so a call the customer “accepted” is our change, not theirs. 41 customer changes were entered after the date had passed; 28 of them say the PO was reissued to match our shipment. |
| 3 | Delivery: what is one line? | The PO line for its full quantity. Balance (-B1) orders are put back with the original. Each blanket release is its own line. | The customer ordered one quantity for one date. The line counts once, so it is not counted against Moonachie twice. Brooklyn’s short lines stay open and are already treated this way. |
| 4 | Delivery: early shipments | Missed if any part ships more than five working days early. | Contractors have nowhere to keep fixtures; two loads were refused in May and storage was charged. Five days is Tillary’s rule, the only written standard we have. |
| 5 | Delivery: cancelled lines | Left out if cancelled on or before the date. Missed if cancelled after it. | After the date we had already failed to ship. Same as Tillary. |
| 6 | Delivery: material and engineering delays | No allowance. | The reason is keyed by the plant’s own scheduler and nothing in the records confirms it, so Finance could not re-perform it. The baseline contains the same causes, and the levels were set against that. This is the closest call under principle 3.2. |
| 7 | Quality: which returns? | QA finding of driver, LED board, wiring or finish fault. Pending counts until a finding says otherwise. | These are faults in the fixture as it left the plant. Purchased parts are included because finding early failures is what burn-in is for. Freight, installer and ordering errors and no-fault-found are decided elsewhere. |
| 8 | Quality: how long after shipment? | 90 days, counted to the quarter of shipment. | Counting by month received mixes old fixtures with new shipments and lets rising volume hide a rising rate. Almost nothing is reported in the first 45 days. 90 days catches about half of the failures eventually reported, and can be settled within 130 days of the period end. 120 days would catch … |
| 9 | Quality: baseline period | Nine months shipped July 2025 to March 2026. | Fixtures shipped April to June 2026 had not had their 90 days when the log closed on July 31. Earlier shipments are not in the extract. The fourth quarter can be added in November, before the plan starts. |
| 10 | Cost: per what? | Standard hours from the 2026 time study, for good fixtures completed, the same hours at both plants. | Cost per fixture compares pendants with downlights. ERP hours run about 19% high at Moonachie and would cut its cost per hour on paper; they are to be replaced on January 1, 2027, which would raise it again for no reason. |
| 11 | Cost: which accounts? | Labor, fringe, supervision, test, handling, supplies, repairs, utilities, scrap, premium freight. | Left out: material and inbound freight, rent, building depreciation, real estate tax and insurance, equipment depreciation, corporate services. All are decided outside the plant. |
| 12 | Cost: field failures | Cost of plant-caused RMAs reported in the quarter is added. | It is charged to corporate cost center 900, so a plant that cut testing would show a saving while the company paid the claims. That has happened since December. |
| 13 | Cost: volume | The part of cost that does not move with volume is held at its baseline amount per hour. | Orders set volume. Without this Moonachie’s April to June 2026 cost per hour would already beat the target with no change in the work. |
| 14 | Cost: pay rates | General pay changes after June 30, 2026 are taken out. | Decided by the company. None appears in the records; the factor is 1.000 until the Director of Human Resources issues one. |
| 15 | First-pass yield: pay on it? | No. Reported only. | It rewards finding fewer faults in the plant. Moonachie’s yield held at 98% after December while field failures doubled. |
| 16 | Levels | Same figures for both plants, each better than the better plant’s baseline. | Principles 3.1 and 3.5 together. A level set off each plant’s own figure would ask less of the plant that starts behind. |

**Sheet: Delivery**

| Measure 1. Delivery as acknowledged |   |   |   |   |   |
|---|---|---|---|---|---|
| Share of order lines shipped in full by the committed date, with no part more than five working days early. Lines are counted in the quarter of the committed date. |   |   |   |   |   |
| Quarter begins | 2025-07-01 | 2025-10-01 | 2026-01-01 | 2026-04-01 | 2025-07-01 |
| Quarter ends | 2025-09-30 | 2025-12-31 | 2026-03-31 | 2026-06-30 | 2026-06-30 |
| Brooklyn |   |   |   |   |   |
| Order lines | Jul-Sep 2025 | Oct-Dec 2025 | Jan-Mar 2026 | Apr-Jun 2026 | 12 months |
| Lines due | 466 | 452 | 485 | 480 | 1883 |
| Compliant lines | 353 | 359 | 379 | 365 | 1456 |
| Delivery as acknowledged | 0.7575 | 0.7942 | 0.7814 | 0.7604 | 0.7732 |
| Missed: nothing shipped by the date | 70 | 66 | 66 | 85 | 287 |
| Missed: part of the quantity short on the date | 14 | 15 | 16 | 11 | 56 |
| Missed: cancelled by the customer after the date | 3 | 2 | 4 | 5 | 14 |
| Missed: in full, but part more than 5 working days early | 26 | 10 | 20 | 14 | 70 |
| Check: lines due less compliant less misses | 0 | 0 | 0 | 0 | 0 |
| Moonachie |   |   |   |   |   |
| Order lines | Jul-Sep 2025 | Oct-Dec 2025 | Jan-Mar 2026 | Apr-Jun 2026 | 12 months |
| Lines due | 326 | 398 | 448 | 533 | 1705 |
| Compliant lines | 255 | 309 | 361 | 412 | 1337 |
| Delivery as acknowledged | 0.7822 | 0.7764 | 0.8058 | 0.773 | 0.7842 |
| Missed: nothing shipped by the date | 19 | 12 | 13 | 19 | 63 |
| Missed: part of the quantity short on the date | 29 | 37 | 34 | 54 | 154 |
| Missed: cancelled by the customer after the date | 1 | 1 | 1 | 0 | 3 |
| Missed: in full, but part more than 5 working days early | 22 | 39 | 39 | 48 | 148 |
| Check: lines due less compliant less misses | 0 | 0 | 0 | 0 | 0 |
| Who moved promise dates in the baseline year (log entries made July 1, 2025 to June 30, 2026) |   |   |   |   |   |
| Entries | Brooklyn | Moonachie |   |   |   |
| By Customer Service, with the customer’s PO revision or e-mail | 396 | 249 |   |   |   |
| By plant schedulers, reason keyed as customer | 156 | 4 |   |   |   |
| By plant schedulers, reason keyed as material | 120 | 41 |   |   |   |
| By plant schedulers, reason keyed as capacity | 61 | 17 |   |   |   |
| By plant schedulers, reason keyed as engineering | 24 | 4 |   |   |   |
| Plant scheduler entries that carry a customer reference | 0 | 0 |   |   |   |
| Lines that missed on time or quantity and had been re-dated by the plant | 292 | 42 |   |   |   |
| Effect of other rules a reader might propose (12 months; each changes one rule, the rest as defined) |   |   |   |   |   |
| Rule | Brooklyn | Moonachie | Note |   |   |
| As defined | 0.7732 | 0.7842 | Live from the table above |   |   |
| Every promise change accepted (current promise date) | 0.893 | 0.8022 | The rule Brooklyn’s scorecard uses |   |   |
| Changes with reason keyed as customer accepted | 0.8368 | 0.7914 | Accepts scheduler entries with no customer reference |   |   |
| Customer changes entered after the date also accepted | 0.7823 | 0.7898 | Accepts purchase orders reissued to match a late shipment |   |   |
| No early limit | 0.8104 | 0.871 | Ignores early loads refused or charged for storage |   |   |
| Early limit of 10 working days | 0.7849 | 0.8024 |   |   |   |
| Missed lines the plant had moved for material or engineering left out | 0.8198 | 0.7958 | Leaves out 107 Brooklyn and 25 Moonachie lines on reasons the plants keyed themselves |   |   |
| Balance orders counted as separate lines | 0.7732 | 0.8783 | Restarts the clock on every short line |   |   |
| The alternative-rule rates were run outside the workbook on the same extracts and are typed in as values. To reproduce the early-limit rows, change the early limit on Settings. |   |   |   |   |   |

**Sheet: Quality**

| Measure 2. Field failure rate |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Plant-caused fixtures reported within 90 days of shipment, per 1,000 fixtures shipped. Counted in the quarter the fixture shipped. |   |   |   |   |   |   |
| Quarter begins | 2025-07-01 | 2025-10-01 | 2026-01-01 | 2026-04-01 | 2025-07-01 |   |
| Quarter ends | 2025-09-30 | 2025-12-31 | 2026-03-31 | 2026-06-30 | 2026-03-31 |   |
| Brooklyn |   |   |   |   |   |   |
| Fixtures | Jul-Sep 2025 | Oct-Dec 2025 | Jan-Mar 2026 | Apr-Jun 2026 (not yet complete) | Baseline: Jul 2025 to Mar 2026 | 12 months to date (understated) |
| Fixtures shipped | 5761 | 4581 | 5764 | 5810 | 16106 | 21916 |
| Plant-caused, confirmed, within 90 days | 16 | 14 | 16 | 7 | 46 | 53 |
| Finding pending, within 90 days | 0 | 0 | 0 | 4 | 0 | 4 |
| Field failure rate per 1,000 | 2.7773 | 3.0561 | 2.7759 | 1.8933 | 2.8561 | 2.6008 |
| Moonachie |   |   |   |   |   |   |
| Fixtures | Jul-Sep 2025 | Oct-Dec 2025 | Jan-Mar 2026 | Apr-Jun 2026 (not yet complete) | Baseline: Jul 2025 to Mar 2026 | 12 months to date (understated) |
| Fixtures shipped | 9819 | 13488 | 13650 | 18157 | 36957 | 55114 |
| Plant-caused, confirmed, within 90 days | 38 | 64 | 91 | 44 | 193 | 237 |
| Finding pending, within 90 days | 0 | 0 | 1 | 24 | 1 | 25 |
| Field failure rate per 1,000 | 3.87 | 4.745 | 6.7399 | 3.7451 | 5.2493 | 4.7538 |
| Fixtures shipped April to June 2026 have until September 28, 2026 to be reported, and QA findings have taken up to 38 days. The quarter will be complete by November 7, 2026. Its rate here is a floor, not a result, so the baseline is the nine months that are complete. |   |   |   |   |   |   |
| Moonachie before and after one-in-five burn-in began on December 1, 2025 (90-day window, confirmed findings) |   |   |   |   |   |   |
| Shipped | Jul-Nov 2025, every fixture burned in | Dec 2025-Mar 2026, one in five burned in | Change, times | Brooklyn Jul-Nov 2025 | Brooklyn Dec 2025-Mar 2026 |   |
| Fixtures shipped | 18547 | 18410 |   | 8484 | 7622 |   |
| Driver failure, per 1,000 | 1.1323 | 4.2911 | 3.7899 | 1.1787 | 1.4432 |   |
| LED board failure, per 1,000 | 1.0244 | 1.6839 | 1.6437 | 0.7072 | 1.1808 |   |
| Wiring / connection, per 1,000 | 0.9705 | 0.5975 | 0.6157 | 0.4715 | 0 |   |
| Finish / mechanical, per 1,000 | 0.3235 | 0.4345 | 1.3433 | 0.2357 | 0.5248 |   |
| All plant-caused, per 1,000 | 3.4507 | 7.0071 | 2.0306 | 2.5931 | 3.1488 |   |
| What the change costs at Moonachie |   |   |   |   |   |   |
| Cost of plant-caused RMAs reported within 120 days of shipment | Jul-Nov 2025 | Dec 2025-Mar 2026 | Difference |   |   |   |
| RMA cost | 35006.3 | 71228.7 |   |   |   |   |
| Per fixture shipped | 1.8874 | 3.869 | 1.9816 |   |   |   |
| Fixtures shipped per month, Dec-Mar |   | 4602.5 |   |   |   |   |
| Extra RMA cost per month at that volume |   |   | 9120.25 |   |   |   |
| Fixtures shipped per month, Apr-Jun |   | 6052.33 |   |   |   |   |
| Extra RMA cost per month at that volume |   |   | 11993.2 |   |   |   |
| Test labor saved per month, as reported by the plant |   |   | 9000 |   |   |   |
| The extra RMA cost is a minimum: it stops at 120 days and leaves out pending items, and failures have been reported up to 280 days after shipment. The saving is consistent with the ledger: inspection and test labor (5220) ran about \$8,600 a month lower from December at the same standard hours. Only … |   |   |   |   |   |   |

**Sheet: Cost**

| Measure 3. Conversion cost per standard hour |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Conversion accounts plus the cost of plant-caused RMAs, per standard hour earned, with volume taken out. Ledger and build log months. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Brooklyn |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | 2025-07-01 | 2025-08-01 | 2025-09-01 | 2025-10-01 | 2025-11-01 | 2025-12-01 | 2026-01-01 | 2026-02-01 | 2026-03-01 | 2026-04-01 | 2026-05-01 | 2026-06-01 | 12 months |
| Total charged to plant | 746292 | 651572 | 607224 | 608838 | 631897 | 653741 | 676836 | 732151 | 566278 | 736578 | 693489 | 737937 | 8,042,833.30 |
| Conversion accounts (those marked 1 on Ledger) | 319031 | 285095 | 267749 | 267170 | 277372 | 284817 | 296590 | 312386 | 244877 | 319261 | 297498 | 320441 | 3,492,287.83 |
| Fixtures completed, good | 2154 | 1914 | 1673 | 1392 | 1803 | 1671 | 1937 | 2087 | 1649 | 1703 | 2227 | 2188 | 22398 |
| Standard hours earned (time study) | 4182.72 | 3553.62 | 3150.61 | 3169.43 | 3336.74 | 3428.78 | 3683.14 | 4017.57 | 2843.26 | 4109.36 | 3822.8 | 4071.23 | 43369.3 |
| Hours at each plant’s ERP routing | 4186.74 | 3585.15 | 3167.99 | 3188.55 | 3340.22 | 3446.09 | 3695.46 | 4038.14 | 2852.23 | 4123.93 | 3843.79 | 4095.94 | 43564.2 |
| Plant-caused RMA cost, reported in month (with pending) | 8991.19 | 3437.89 | 10048.8 | 9218.33 | 3013.35 | 8840.51 | 4826.67 | 6150.89 | 7483.18 | 8305.72 | 8308.89 | 5110.63 | 83736 |
| Conversion accounts per standard hour | 76.2736 | 80.2267 | 84.9832 | 84.296 | 83.1265 | 83.0667 | 80.5264 | 77.7551 | 86.1256 | 77.6911 | 77.822 | 78.7087 | 80.5245 |
| Conversion accounts per ERP hour (not used) | 76.2003 | 79.5211 | 84.5169 | 83.7905 | 83.0399 | 82.6495 | 80.258 | 77.359 | 85.8547 | 77.4166 | 77.397 | 78.2338 | 80.1641 |
| Moonachie |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | 2025-07-01 | 2025-08-01 | 2025-09-01 | 2025-10-01 | 2025-11-01 | 2025-12-01 | 2026-01-01 | 2026-02-01 | 2026-03-01 | 2026-04-01 | 2026-05-01 | 2026-06-01 | 12 months |
| Total charged to plant | 572292 | 587884 | 824624 | 684934 | 937478 | 883839 | 641515 | 928069 | 829648 | 1,145,498.23 | 1,128,123.52 | 1,152,564.24 | 10,316,469.52 |
| Conversion accounts (those marked 1 on Ledger) | 264578 | 270912 | 377814 | 318326 | 435156 | 401869 | 289228 | 426016 | 383467 | 512157 | 512199 | 524453 | 4,716,175.03 |
| Fixtures completed, good | 3010 | 2920 | 4388 | 3723 | 5132 | 4742 | 3519 | 5093 | 4337 | 6726 | 6491 | 6841 | 56922 |
| Standard hours earned (time study) | 3049.62 | 3138.76 | 4747.92 | 3848.53 | 5626.27 | 5266.34 | 3540.5 | 5537.41 | 4840.39 | 7079.91 | 6894.64 | 7097.97 | 60668.3 |
| Hours at each plant’s ERP routing | 3605.14 | 3732.57 | 5630.52 | 4576.27 | 6677.42 | 6233.26 | 4204.12 | 6548.46 | 5761.26 | 8393.88 | 8187.17 | 8396.22 | 71946.3 |
| Plant-caused RMA cost, reported in month (with pending) | 6241.12 | 4800.36 | 8157.15 | 7009.19 | 9014.23 | 12400 | 9968.11 | 14438.8 | 17328.3 | 21628.8 | 21795.9 | 28903.1 | 161685 |
| Conversion accounts per standard hour | 86.7578 | 86.3119 | 79.5745 | 82.7137 | 77.3436 | 76.3089 | 81.6912 | 76.9342 | 79.2223 | 72.3395 | 74.2895 | 73.8878 | 77.7371 |
| Conversion accounts per ERP hour (not used) | 73.3892 | 72.5806 | 67.101 | 69.5602 | 65.1683 | 64.4716 | 68.7963 | 65.0559 | 66.5595 | 61.0155 | 62.5612 | 62.463 | 65.5513 |
| Fixed and variable cost (least-squares line through the twelve months: conversion accounts against standard hours) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Brooklyn | Moonachie |   |   |   |   |   |   |   |   |   |   |   |
| Cost that moves with each standard hour | 54.9542 | 63.5959 |   |   |   |   |   |   |   |   |   |   |   |
| Cost per month that does not move with volume | 92413.6 | 71493.8 |   |   |   |   |   |   |   |   |   |   |   |
| Share of monthly variation explained | 0.984 | 0.9973 |   |   |   |   |   |   |   |   |   |   |   |
| Orders decide volume, not the plant. Without this step a busier quarter shows a lower cost per hour with nothing improved: Moonachie earned 93% more hours in April to June 2026 than in July to September 2025, and most of the fall in its cost per hour is that. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Quarterly results |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Quarter begins | 2025-07-01 | 2025-10-01 | 2026-01-01 | 2026-04-01 | 2025-07-01 |   |   |   |   |   |   |   |   |
| Quarter ends | 2025-09-30 | 2025-12-31 | 2026-03-31 | 2026-06-30 | 2026-06-30 |   |   |   |   |   |   |   |   |
| Brooklyn |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cost | Jul-Sep 2025 | Oct-Dec 2025 | Jan-Mar 2026 | Apr-Jun 2026 | 12 months |   |   |   |   |   |   |   |   |
| Conversion accounts | 871875 | 829359 | 853854 | 937200 | 3,492,287.83 |   |   |   |   |   |   |   |   |
| Standard hours earned | 10887 | 9934.95 | 10544 | 12003.4 | 43369.3 |   |   |   |   |   |   |   |   |
| Plant-caused RMA cost reported in the quarter | 22477.9 | 21072.2 | 18460.7 | 21725.2 | 83736 |   |   |   |   |   |   |   |   |
| Conversion accounts per standard hour, before adjustment | 80.0844 | 83.479 | 80.9803 | 78.0779 | 80.5245 |   |   |   |   |   |   |   |   |
| Same, with volume taken out | 80.1927 | 81.1475 | 80.2604 | 80.5544 | 80.528 |   |   |   |   |   |   |   |   |
| RMA cost per standard hour | 2.0647 | 2.121 | 1.7508 | 1.8099 | 1.9308 |   |   |   |   |   |   |   |   |
| Conversion cost per standard hour | 82.2574 | 83.2685 | 82.0112 | 82.3644 | 82.4588 |   |   |   |   |   |   |   |   |
| Moonachie |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cost | Jul-Sep 2025 | Oct-Dec 2025 | Jan-Mar 2026 | Apr-Jun 2026 | 12 months |   |   |   |   |   |   |   |   |
| Conversion accounts | 913304 | 1,155,350.84 | 1,098,710.65 | 1,548,809.46 | 4,716,175.03 |   |   |   |   |   |   |   |   |
| Standard hours earned | 10936.3 | 14741.1 | 13918.3 | 21072.5 | 60668.3 |   |   |   |   |   |   |   |   |
| Plant-caused RMA cost reported in the quarter | 19198.6 | 28423.5 | 41735.2 | 72327.8 | 161685 |   |   |   |   |   |   |   |   |
| Conversion accounts per standard hour, before adjustment | 83.5112 | 78.3759 | 78.94 | 73.499 | 77.7371 |   |   |   |   |   |   |   |   |
| Same, with volume taken out | 78.0377 | 77.9648 | 77.6686 | 77.4599 | 77.7346 |   |   |   |   |   |   |   |   |
| RMA cost per standard hour | 1.7555 | 1.9282 | 2.9986 | 3.4323 | 2.6651 |   |   |   |   |   |   |   |   |
| Conversion cost per standard hour | 79.7932 | 79.893 | 80.6672 | 80.8922 | 80.3997 |   |   |   |   |   |   |   |   |

**Sheet: Reported only**

| Measures 4 to 6. Reported, not paid |   |   |   |   |   |
|---|---|---|---|---|---|
| These show what the payment measures could hide: padded dates, faults found late, and tests skipped. |   |   |   |   |   |
| Quarter begins | 2025-07-01 | 2025-10-01 | 2026-01-01 | 2026-04-01 | 2025-07-01 |
| Quarter ends | 2025-09-30 | 2025-12-31 | 2026-03-31 | 2026-06-30 | 2026-06-30 |
| Brooklyn |   |   |   |   |   |
| Measure | Jul-Sep 2025 | Oct-Dec 2025 | Jan-Mar 2026 | Apr-Jun 2026 | 12 months |
| Lines first acknowledged to ship in the period (no balance orders) | 471 | 462 | 484 | 484 | 1901 |
| Of these, acknowledged on or before the date requested | 352 | 364 | 389 | 367 | 1472 |
| 4. Request date acknowledged | 0.7473 | 0.7879 | 0.8037 | 0.7583 | 0.7743 |
| Fixtures started | 5812 | 4904 | 5731 | 6198 | 22645 |
| Rejects at assembly, electrical and final inspection | 531 | 455 | 476 | 557 | 2019 |
| 5. First-pass yield, three common stations | 0.9086 | 0.9072 | 0.9169 | 0.9101 | 0.9108 |
| Fixtures burned in | 5812 | 4904 | 5731 | 6198 | 22645 |
| 6. Burn-in coverage | 1 | 1 | 1 | 1 | 1 |
| Burn-in rejects | 138 | 111 | 121 | 138 | 508 |
| Burn-in rejects per 1,000 burned in | 23.744 | 22.6346 | 21.1132 | 22.2652 | 22.4332 |
| First-pass yield with burn-in rejects also counted | 0.8849 | 0.8846 | 0.8958 | 0.8879 | 0.8884 |
| Moonachie |   |   |   |   |   |
| Measure | Jul-Sep 2025 | Oct-Dec 2025 | Jan-Mar 2026 | Apr-Jun 2026 | 12 months |
| Lines first acknowledged to ship in the period (no balance orders) | 338 | 403 | 464 | 539 | 1744 |
| Of these, acknowledged on or before the date requested | 228 | 304 | 358 | 427 | 1317 |
| 4. Request date acknowledged | 0.6746 | 0.7543 | 0.7716 | 0.7922 | 0.7552 |
| Fixtures started | 10375 | 13668 | 13021 | 20151 | 57215 |
| Rejects at assembly, electrical and final inspection | 643 | 886 | 824 | 1247 | 3600 |
| 5. First-pass yield, three common stations | 0.938 | 0.9352 | 0.9367 | 0.9381 | 0.9371 |
| Fixtures burned in | 10375 | 9875 | 2656 | 4090 | 26996 |
| 6. Burn-in coverage | 1 | 0.7225 | 0.204 | 0.203 | 0.4718 |
| Burn-in rejects | 196 | 174 | 42 | 60 | 472 |
| Burn-in rejects per 1,000 burned in | 18.8916 | 17.6203 | 15.8133 | 14.6699 | 17.4841 |
| First-pass yield with burn-in rejects also counted | 0.9191 | 0.9224 | 0.9335 | 0.9351 | 0.9288 |
| First-pass yield leaves burn-in out because Moonachie burns in one fixture in five and Brooklyn every one; counting burn-in rejects would make the plant that tests less look better. Rejects equal reworked plus scrapped fixtures in every lot, so a fixture is counted once. |   |   |   |   |   |

**Sheet: Levels**

| Payment levels, tested on the baseline year |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Straight-line payment between levels; nothing below threshold; 150% at most. |   |   |   |   |   |   |   |
| Recommended levels |   |   |   |   |   |   |   |
| Measure | Weight | Threshold 50% | Target 100% | Maximum 150% | Brooklyn baseline | Moonachie baseline | How set |
| 1. Delivery as acknowledged | 0.4 | 0.85 | 0.9 | 0.95 | 0.7732 | 0.7842 | Target is the 90% our largest customer requires. Best plant-quarter in the baseline was 80.6%. |
| 2. Field failure rate per 1,000 (lower is better) | 0.3 | 2.4 | 2 | 1.6 | 2.8561 | 5.2493 | Threshold is 16% better than Brooklyn, the better plant. Equal steps of 0.4. |
| 3. Conversion cost per standard hour (lower is better) | 0.3 | 78.5 | 77 | 75.5 | 82.4588 | 80.3997 | About 2%, 4% and 6% better than Moonachie, the better plant: the steps in Draft 3. |
| Improvement needed from each plant’s baseline |   |   |   |   |   |   |   |
|   | Brooklyn to threshold | Brooklyn to target | Moonachie to threshold | Moonachie to target |   |   |   |
| 1. Delivery as acknowledged | 0.0768 | 0.1268 | 0.0658 | 0.1158 |   |   |   |
| 2. Field failure rate per 1,000 (lower is better) | -0.1597 | -0.2997 | -0.5428 | -0.619 |   |   |   |
| 3. Conversion cost per standard hour (lower is better) | -0.048 | -0.0662 | -0.0236 | -0.0423 |   |   |   |
| Delivery in percentage points; the other two as a percentage of the baseline. |   |   |   |   |   |   |   |
| Test A. What the recommended levels would have paid for the baseline year (must be nil: principle 3.5) |   |   |   |   |   |   |   |
| Payment, % of target | Jul-Sep 2025 | Oct-Dec 2025 | Jan-Mar 2026 | Apr-Jun 2026 | Year |   |   |
| Brooklyn: delivery | 0 | 0 | 0 | 0 | 0 |   |   |
| Brooklyn: conversion cost | 0 | 0 | 0 | 0 | 0 |   |   |
| Brooklyn: field failure rate (paid once, on the year) |   |   |   |   | 0 |   |   |
| Moonachie: delivery | 0 | 0 | 0 | 0 | 0 |   |   |
| Moonachie: conversion cost | 0 | 0 | 0 | 0 | 0 |   |   |
| Moonachie: field failure rate (paid once, on the year) |   |   |   |   | 0 |   |   |
| Test B. What Draft 3 would have paid for the same year, on the plants’ own methods |   |   |   |   |   |   |   |
| Draft 3 levels | Weight | Threshold | Target | Maximum |   |   |   |
| On-time delivery | 0.4 | 0.97 | 0.98 | 0.99 |   |   |   |
| First-pass yield | 0.3 | 0.98 | 0.985 | 0.99 |   |   |   |
| Cost per fixture, reduction from the plant’s average | 0.3 | 0.02 | 0.04 | 0.06 |   |   |   |
| Pool at target, per plant per quarter | 30000 |   |   |   |   |   |   |
| On the plants’ own methods | Jul-Sep 2025 | Oct-Dec 2025 | Jan-Mar 2026 | Apr-Jun 2026 | Year |   |   |
| Brooklyn: on-time delivery | 0.973 | 0.973 | 0.981 | 0.981 |   |   |   |
| Brooklyn: yield | 0.988 | 0.992 | 0.99 | 0.987 |   |   |   |
| Brooklyn: cost per fixture | 202.086 | 229.688 | 201.332 | 200.31 |   |   |   |
| Brooklyn: payment, % of target | 0.8424 | 0.71 | 1.0899 | 1.0367 | 0.9197 |   |   |
| Brooklyn: payment, \$ | 25271.2 | 21300 | 32695.6 | 31102.1 | 110369 |   |   |
| Moonachie: on-time delivery | 0.978 | 0.987 | 0.99 | 0.992 |   |   |   |
| Moonachie: yield | 0.983 | 0.981 | 0.985 | 0.983 |   |   |   |
| Moonachie: cost per fixture | 106.92 | 98.9373 | 99.5143 | 86.6841 |   |   |   |
| Moonachie: payment, % of target | 0.6 | 0.72 | 0.9 | 1.29 | 0.8775 |   |   |
| Moonachie: payment, \$ | 18000 | 21600 | 27000 | 38700 | 105300 |   |   |
| Both plants, year |   |   |   |   | 215669 |   |   |
| Test C. Why quality is paid on the year, not the quarter |   |   |   |   |   |   |   |
| Chance that a plant still running at Brooklyn’s baseline rate would pass the threshold by luck | One quarter | Half year | Full year |   |   |   |   |
| Fixtures shipped (Brooklyn, baseline year) | 5479 | 10958 | 21916 |   |   |   |   |
| Failures expected at the baseline rate | 15.6485 | 31.2969 | 62.5938 |   |   |   |   |
| Most failures that still pass the threshold | 13 | 26 | 52 |   |   |   |   |
| Chance of passing | 0.3041 | 0.1976 | 0.0984 |   |   |   |   |
| Failures are few, so a quarter at Brooklyn (about 16 failures) can look good or bad by chance. Poisson probability. |   |   |   |   |   |   |   |

**Sheet: June scorecards**

| June 2026 scorecards, recalculated by each plant’s own method |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every published figure is reproduced, so the differences on the Bridge sheet come from definitions and not from data. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Brooklyn |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | 2025-07-01 | 2025-08-01 | 2025-09-01 | 2025-10-01 | 2025-11-01 | 2025-12-01 | 2026-01-01 | 2026-02-01 | 2026-03-01 | 2026-04-01 | 2026-05-01 | 2026-06-01 | 12 months |
| On-time delivery, published | 0.978 | 0.959 | 0.981 | 0.966 | 0.959 | 0.988 | 0.987 | 0.975 | 0.983 | 0.974 | 0.98 | 0.988 | 0.977 |
| On-time delivery, recalculated | 0.9775 | 0.9592 | 0.9808 | 0.966 | 0.959 | 0.9883 | 0.9867 | 0.9747 | 0.9826 | 0.974 | 0.9801 | 0.9878 | 0.977 |
| Difference after rounding | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Yield, published | 0.99 | 0.984 | 0.989 | 0.989 | 0.992 | 0.995 | 0.99 | 0.988 | 0.993 | 0.991 | 0.985 | 0.986 | 0.989 |
| Yield, recalculated | 0.9903 | 0.9841 | 0.9888 | 0.9893 | 0.9923 | 0.9946 | 0.9898 | 0.9877 | 0.9928 | 0.9913 | 0.9845 | 0.9865 | 0.9891 |
| Difference after rounding | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| RMA rate per 1,000 (all RMAs), published | 15.1 | 12.5 | 13.8 | 26.3 | 12.9 | 15.1 | 11.9 | 12.9 | 8.8 | 14.5 | 24.2 | 15.3 | 15.1 |
| RMA rate per 1,000 (all RMAs), recalculated | 15.0659 | 12.5142 | 13.8371 | 26.2971 | 12.9179 | 15.07 | 11.9048 | 12.9333 | 8.8154 | 14.5414 | 24.1805 | 15.2707 | 15.1031 |
| Difference after rounding | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Cost per fixture, published | 192.73 | 199.16 | 217.48 | 260.97 | 207.14 | 227.96 | 202.73 | 195.73 | 206.78 | 243.9 | 176.74 | 190.38 | 207.41 |
| Cost per fixture, recalculated | 192.726 | 199.161 | 217.483 | 260.97 | 207.139 | 227.958 | 202.731 | 195.729 | 206.778 | 243.899 | 176.739 | 190.375 | 207.406 |
| Difference after rounding | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Fixtures shipped, published | 2124 | 1758 | 1879 | 1407 | 1316 | 1858 | 2016 | 1933 | 1815 | 1788 | 1861 | 2161 | 21916 |
| Fixtures shipped, recalculated | 2124 | 1758 | 1879 | 1407 | 1316 | 1858 | 2016 | 1933 | 1815 | 1788 | 1861 | 2161 | 21916 |
| Difference after rounding | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Moonachie |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | 2025-07-01 | 2025-08-01 | 2025-09-01 | 2025-10-01 | 2025-11-01 | 2025-12-01 | 2026-01-01 | 2026-02-01 | 2026-03-01 | 2026-04-01 | 2026-05-01 | 2026-06-01 | 12 months |
| On-time delivery, published | 0.983 | 0.974 | 0.978 | 0.993 | 0.986 | 0.982 | 0.993 | 0.994 | 0.984 | 0.995 | 0.99 | 0.991 | 0.987 |
| On-time delivery, recalculated | 0.9828 | 0.9739 | 0.9778 | 0.9931 | 0.986 | 0.9816 | 0.9934 | 0.9935 | 0.9836 | 0.9948 | 0.9898 | 0.991 | 0.9875 |
| Difference after rounding | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| First-pass yield (final inspection only), published | 0.988 | 0.98 | 0.981 | 0.981 | 0.981 | 0.982 | 0.984 | 0.984 | 0.986 | 0.981 | 0.983 | 0.985 | 0.983 |
| First-pass yield (final inspection only), recalculated | 0.9881 | 0.9795 | 0.9807 | 0.981 | 0.9806 | 0.9817 | 0.9836 | 0.984 | 0.9865 | 0.9812 | 0.983 | 0.9846 | 0.9828 |
| Difference after rounding | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| RMA rate per 1,000 (product fault found), published | 5.3 | 4.4 | 5.4 | 4.5 | 5.1 | 6.7 | 6.7 | 8.7 | 8.5 | 9.3 | 11.3 | 10.7 | 7.7 |
| RMA rate per 1,000 (product fault found), recalculated | 5.3092 | 4.4293 | 5.4318 | 4.5056 | 5.0708 | 6.7227 | 6.6821 | 8.7032 | 8.5222 | 9.3398 | 11.3446 | 10.6545 | 7.675 |
| Difference after rounding | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Cost per fixture, published | 108.93 | 114.46 | 100.53 | 102.51 | 97.13 | 98.1 | 100.18 | 96.08 | 103.01 | 85.56 | 88.66 | 85.92 | 96.2 |
| Cost per fixture, recalculated | 108.93 | 114.456 | 100.527 | 102.505 | 97.127 | 98.0954 | 100.178 | 96.0762 | 103.013 | 85.5571 | 88.6611 | 85.9163 | 96.1979 |
| Difference after rounding | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Fixtures shipped, published | 3202 | 2935 | 3682 | 3995 | 4733 | 4760 | 3891 | 4596 | 5163 | 6210 | 5377 | 6570 | 55114 |
| Fixtures shipped, recalculated | 3202 | 2935 | 3682 | 3995 | 4733 | 4760 | 3891 | 4596 | 5163 | 6210 | 5377 | 6570 | 55114 |
| Difference after rounding | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

**Sheet: Checks**

| Checks |   |   |   |   |   |
|---|---|---|---|---|---|
| Every check should read OK. |   |   |   |   |   |
| Outside check: our delivery rule against Tillary Electric Supply’s own count (report VPR-26H1-30418) |   |   |   |   |   |
| Month due | Lines due: workbook | Lines due: Tillary | Compliant: workbook | Compliant: Tillary |   |
| Brooklyn, January 2026 | 20 | 20 | 16 | 16 | OK |
| Brooklyn, February 2026 | 15 | 15 | 12 | 12 | OK |
| Brooklyn, March 2026 | 16 | 16 | 12 | 12 | OK |
| Brooklyn, April 2026 | 12 | 12 | 7 | 7 | OK |
| Brooklyn, May 2026 | 3 | 3 | 2 | 2 | OK |
| Brooklyn, June 2026 | 9 | 9 | 7 | 7 | OK |
| Moonachie, January 2026 | 14 | 14 | 11 | 11 | OK |
| Moonachie, February 2026 | 12 | 12 | 6 | 6 | OK |
| Moonachie, March 2026 | 15 | 15 | 13 | 13 | OK |
| Moonachie, April 2026 | 11 | 11 | 9 | 9 | OK |
| Moonachie, May 2026 | 8 | 8 | 7 | 7 | OK |
| Moonachie, June 2026 | 21 | 21 | 17 | 17 | OK |
| Both plants, half year | 156 | 156 | 119 | 119 | OK |
| Data and arithmetic |   |   |   |   |   |
| Check | Value | Should be |   | Result |   |
| Order lines loaded | 4302 | 4302 |   | OK |   |
| Shipments loaded | 4350 | 4350 |   | OK |   |
| Promise changes loaded | 1270 | 1270 |   | OK |   |
| RMAs loaded | 737 | 737 |   | OK |   |
| Build lots loaded | 1251 | 1251 |   | OK |   |
| Balance orders | 169 | 169 |   | OK |   |
| Shipments on balance orders whose original line shipped before the extract begins (left out) | 3 | 3 |   | OK |   |
| Brooklyn ledger total against the Controller’s total | 8,042,833.30 | 8,042,833.30 |   | OK |   |
| Moonachie ledger total against the Controller’s total | 10,316,469.52 | 10,316,469.52 |   | OK |   |
| Build log: rejects less reworked less scrapped, all lots | 0 | 0 |   | OK |   |
| RMAs with no matching shipment (fixtures shipped before July 2025) | 110 | 110 |   | OK |   |
| Largest difference from any published June scorecard figure (absolute, all months) | 0 | 0 |   | OK |   |
| Volume adjustment over the full year, Brooklyn (nil to the cent rounding) | 0.0035 | 0 |   | OK |   |
| Volume adjustment over the full year, Moonachie | -0.0025 | 0 |   | OK |   |
| Recommended levels: total paid for the baseline year | 0 | 0 |   | OK |   |
| Tillary since the half year (lines due in July 2026) |   |   |   |   |   |
| Plant | Lines due | Compliant | Rate |   |   |
| Brooklyn | 9 | 9 | 1 |   |   |
| Moonachie | 15 | 13 | 0.8667 |   |   |
| Both | 24 | 22 | 0.9167 |   |   |
| Tillary sales shipped in the baseline year |   |   |   |   |   |
| Shipped quantity at unit net price, customer C1042 | 1982926 |   |   |   |   |
| All customers | 22541922 |   |   |   |   |
| Share | 0.088 |   |   |   |   |
| Sales figures were totalled outside the workbook from the shipment and order line extracts. Tillary is the largest customer. |   |   |   |   |   |

**Sheet: Settings**

| Settings used by every calculation |   |   |   |   |
|---|---|---|---|---|
| Yellow cells are typed in. Change one and the workbook recalculates. Blue cells are calculated. |   |   |   |   |
| Period and limits | Value |   | Where it comes from | Plant closure days |
| First day of the baseline year | 2025-07-01 |   | Request: twelve months ended June 30, 2026 | 2025-07-04 |
| Last day of the baseline year | 2026-06-30 |   | Same | 2025-09-01 |
| Last day of the quality baseline | 2026-03-31 |   | Latest quarter whose 90-day window had closed by the end of the RMA log (July 31, 2026) | 2025-11-27 |
| Early limit, working days | 5 |   | Tillary vendor report: no part more than five working days ahead | 2025-11-28 |
| Field-failure window, days from shipment | 90 |   | Chosen; see Choices no. 8 | 2025-12-25 |
| Fixtures per rate unit | 1000 |   | Same unit as the June scorecards | 2025-12-26 |
| Start of one-in-five burn-in at Moonachie | 2025-12-01 |   | S. Carter, August 6; confirmed by the build and test log | 2026-01-01 |
|   |   |   |   | 2026-05-25 |
|   |   |   |   | 2026-07-03 |
| QA finding | Counts (1 = yes) |   | Reason |   |
| Driver failure | 1 |   | Fault in the fixture as it left the plant |   |
| LED board failure | 1 |   | Fault in the fixture as it left the plant |   |
| Wiring / connection | 1 |   | Assembly fault |   |
| Finish / mechanical | 1 |   | Assembly or finish fault |   |
| Pending | 1 |   | Counts until QA finds otherwise (QA findings have taken 38 days at most) |   |
| Freight damage | 0 |   | Happened after the fixture left; carrier claim |   |
| Installer error | 0 |   | Customer or installer |   |
| Ordering error | 0 |   | Customer |   |
| No fault found | 0 |   | Nothing wrong with the fixture |   |
| Cost constants | Brooklyn | Moonachie | How set |   |
| Fixed amount per quarter | 277200 | 214500 | Three times the monthly intercept on the Cost sheet, to the nearest \$100 |   |
| Fixed amount per hour at baseline volume | 25.57 | 14.14 | Fixed amount divided by average quarterly standard hours in the baseline year |   |
| Pay-rate factor | 1 | 1 | 1.000 in the baseline year. In 2027, removes company-wide pay changes made after June 30, 2026 |   |

**Sheet: Lines**

| Order lines: extract of August 3, 2026, with the delivery working |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dark blue = extract as received. Mid blue = calculated. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Plant | SO\_No | Line | Cust\_No | Customer | Cust\_PO | Item | Family | Qty\_Ordered | Unit\_Net\_Price | Order\_Date | Requested\_Ship\_Date | First\_Ack\_Ship\_Date | Current\_Promise\_Date | Line\_Status | Cancel\_Date |
| BK | B508544 | 1 | C1166 | Lackawanna Lighting Reps | LA-4676 | WS-230 | Sconce | 23 | 438 | 2024-12-23 | 2025-03-03 | 2025-03-03 | 2025-07-01 | Closed |   |
| BK | B508685 | 1 | C1239 | Schermerhorn Builders Supply | 30877 | CV-112 | Cove | 12 | 198 | 2025-02-07 | 2025-04-08 | 2025-04-08 | 2025-07-29 | Closed |   |
| BK | B508670 | 2 | C1110 | Hutchinson River Supply Co. | 49436 | CU-900 | Custom | 1 | 1840 | 2025-02-17 | 2025-04-14 | 2025-04-14 | 2025-07-09 | Closed |   |
| BK | B508745 | 1 | C1042 | Tillary Electric Supply | TI-5152 | DL-414 | Downlight | 10 | 236 | 2025-02-24 | 2025-03-27 | 2025-04-07 | 2025-07-15 | Closed |   |
| BK | B508827 | 3 | C1296 | Tri-County Facilities Supply | 95037 | LN-420 | Linear | 4 | 638 | 2025-02-28 | 2025-05-05 | 2025-05-12 | 2025-07-16 | Closed |   |
| BK | B508734 | 2 | C1042 | Tillary Electric Supply | 24118 | WS-210 | Sconce | 27 | 264 | 2025-03-04 | 2025-04-22 | 2025-04-30 | 2025-06-27 | Closed |   |
| BK | B508664 | 4 | C1015 | Five Borough Electrical Distributors | 97730 | WS-215 | Sconce | 29 | 243 | 2025-03-05 | 2025-04-28 | 2025-04-28 | 2025-07-07 | Closed |   |
| BK | B508917 | 1 | C1110 | Hutchinson River Supply Co. | HU-5611 | PN-542 | Pendant | 7 | 1385 | 2025-03-06 | 2025-05-09 | 2025-05-09 | 2025-07-29 | Closed |   |
| BK | B508731 | 2 | C1015 | Five Borough Electrical Distributors | FI-6564 | WS-215 | Sconce | 12 | 243 | 2025-03-11 | 2025-04-28 | 2025-04-28 | 2025-07-17 | Closed |   |
| BK | B508925 | 1 | C1110 | Hutchinson River Supply Co. | 57574 | CV-110 | Cove | 4 | 142 | 2025-03-12 | 2025-05-19 | 2025-05-19 | 2025-07-02 | Cancelled | 2025-07-17 |
| BK | B508871 | 1 | C1225 | Ironbound Electric | 97845 | CU-910 | Custom | 4 | 1390 | 2025-03-18 | 2025-04-29 | 2025-05-07 | 2025-07-10 | Closed |   |
| BK | B508871 | 2 | C1225 | Ironbound Electric | 97845 | LN-420 | Linear | 14 | 638 | 2025-03-18 | 2025-04-29 | 2025-05-07 | 2025-07-25 | Closed |   |
| BK | B508991 | 1 | C1239 | Schermerhorn Builders Supply | SC-1670 | LN-404 | Linear | 6 | 512 | 2025-03-20 | 2025-06-02 | 2025-06-02 | 2025-07-08 | Closed |   |
| BK | B508780 | 1 | C1183 | Stuyvesant Hospitality Furnishings | 53594 | CU-900 | Custom | 3 | 1840 | 2025-03-21 | 2025-05-27 | 2025-05-27 | 2025-08-25 | Closed |   |
| BK | B508780 | 3 | C1183 | Stuyvesant Hospitality Furnishings | 53594 | LN-430 | Linear | 6 | 702 | 2025-03-21 | 2025-05-27 | 2025-05-27 | 2025-07-29 | Closed |   |
| BK | B508887 | 1 | C1190 | Cold Spring Contract | CO-7056 | CU-900 | Custom | 18 | 1840 | 2025-03-25 | 2025-05-29 | 2025-05-29 | 2025-07-10 | Closed |   |
| BK | B508923 | 1 | C1007 | Gansevoort Lighting &amp; Electric | 88799 | DL-412 | Downlight | 20 | 189 | 2025-03-26 | 2025-05-07 | 2025-05-28 | 2025-07-01 | Closed |   |
| BK | B508851 | 2 | C1204 | Ditmars Electrical Contracting | 17849 | LN-420 | Linear | 8 | 638 | 2025-03-28 | 2025-05-30 | 2025-05-30 | 2025-07-07 | Closed |   |
| BK | B508878 | 5 | C1110 | Hutchinson River Supply Co. | HU-7811 | WS-230 | Sconce | 18 | 438 | 2025-04-01 | 2025-05-06 | 2025-05-15 | 2025-07-11 | Closed |   |
| BK | B508817 | 4 | C1134 | Pell Street Electric | 38745 | PN-520 | Pendant | 4 | 946 | 2025-04-02 | 2025-05-12 | 2025-05-12 | 2025-07-01 | Closed |   |
| BK | B508817 | 5 | C1134 | Pell Street Electric | 38745 | CU-910 | Custom | 2 | 1390 | 2025-04-02 | 2025-05-12 | 2025-05-12 | 2025-09-09 | Closed |   |
| BK | B508850 | 1 | C1093 | Passaic Valley Electric Supply | PA-2227 | CV-110 | Cove | 8 | 142 | 2025-04-02 | 2025-04-30 | 2025-05-19 | 2025-07-01 | Closed |   |
| BK | B508939 | 3 | C1178 | Meridian &amp; Beck Interiors | ME-2462 | WS-230 | Sconce | 19 | 438 | 2025-04-02 | 2025-05-16 | 2025-06-09 | 2025-08-05 | Cancelled | 2025-08-05 |
| BK | B509046 | 1 | C1280 | Atlantic Yards Electric | 19561 | PN-505 | Pendant | 13 | 588 | 2025-04-04 | 2025-05-21 | 2025-06-09 | 2025-06-09 | Closed |   |
| BK | B509046 | 2 | C1280 | Atlantic Yards Electric | 19561 | WS-230 | Sconce | 22 | 438 | 2025-04-04 | 2025-05-21 | 2025-06-09 | 2025-07-10 | Closed |   |
| BK | B509003 | 1 | C1204 | Ditmars Electrical Contracting | 55570 | DL-304 | Downlight | 20 | 168 | 2025-04-08 | 2025-06-17 | 2025-06-17 | 2025-08-06 | Closed |   |
| BK | B509003 | 2 | C1204 | Ditmars Electrical Contracting | 55570 | WS-210 | Sconce | 12 | 264 | 2025-04-08 | 2025-06-17 | 2025-06-17 | 2025-07-09 | Closed |   |
| BK | B509034 | 3 | C1225 | Ironbound Electric | IR-7218 | CV-110 | Cove | 14 | 142 | 2025-04-08 | 2025-06-19 | 2025-06-19 | 2025-07-11 | Closed |   |
| BK | B508929 | 3 | C1042 | Tillary Electric Supply | TI-6407 | LN-420 | Linear | 13 | 638 | 2025-04-09 | 2025-05-23 | 2025-05-23 | 2025-07-01 | Closed |   |
| BK | B508975 | 3 | C1212 | Harmon Cove Contractors Supply | 28924 | LN-402 | Linear | 11 | 348 | 2025-04-09 | 2025-06-13 | 2025-06-13 | 2025-07-30 | Closed |   |
| BK | B508782 | 1 | C1225 | Ironbound Electric | IR-4562 | LN-420 | Linear | 11 | 638 | 2025-04-10 | 2025-05-27 | 2025-05-27 | 2025-08-05 | Closed |   |
| BK | B508980 | 3 | C1015 | Five Borough Electrical Distributors | FI-5031 | LN-430 | Linear | 3 | 702 | 2025-04-11 | 2025-05-16 | 2025-06-09 | 2025-08-08 | Closed |   |
| BK | B509043 | 1 | C1166 | Lackawanna Lighting Reps | 44387 | CU-910 | Custom | 2 | 1390 | 2025-04-14 | 2025-06-24 | 2025-06-24 | 2025-08-08 | Closed |   |
| BK | B508949 | 1 | C1268 | Merrick Road Lighting | 74577 | CV-120 | Cove | 16 | 231 | 2025-04-15 | 2025-06-19 | 2025-06-19 | 2025-07-17 | Closed |   |
| BK | B508961 | 1 | C1093 | Passaic Valley Electric Supply | 18093 | LN-430 | Linear | 7 | 702 | 2025-04-15 | 2025-06-06 | 2025-06-06 | 2025-07-02 | Closed |   |
| BK | B508961 | 2 | C1093 | Passaic Valley Electric Supply | 18093 | WS-210 | Sconce | 11 | 264 | 2025-04-15 | 2025-06-06 | 2025-06-06 | 2025-07-03 | Closed |   |
| BK | B508965 | 3 | C1225 | Ironbound Electric | 68598 | WS-210 | Sconce | 9 | 264 | 2025-04-15 | 2025-06-09 | 2025-06-09 | 2025-07-25 | Closed |   |
| BK | B509008 | 1 | C1225 | Ironbound Electric | 69955 | LN-420 | Linear | 4 | 638 | 2025-04-15 | 2025-06-12 | 2025-06-12 | 2025-07-15 | Closed |   |
| BK | B508875 | 1 | C1311 | Wallkill Electric | WA-1416 | LN-412 | Linear | 4 | 411 | 2025-04-16 | 2025-05-29 | 2025-05-29 | 2025-07-10 | Closed |   |
| BK | B508932 | 1 | C1042 | Tillary Electric Supply | TI-1417 | PN-520 | Pendant | 3 | 946 | 2025-04-18 | 2025-05-19 | 2025-06-09 | 2025-08-08 | Closed |   |
| BK | B509035 | 2 | C1134 | Pell Street Electric | PE-8262 | DL-412 | Downlight | 16 | 189 | 2025-04-18 | 2025-06-24 | 2025-06-24 | 2025-07-21 | Closed |   |
| BK | B509035 | 3 | C1134 | Pell Street Electric | PE-8262 | CU-900 | Custom | 7 | 1840 | 2025-04-18 | 2025-06-24 | 2025-06-24 | 2025-07-14 | Closed |   |
| BK | B508983 | 2 | C1134 | Pell Street Electric | PE-6310 | CV-120 | Cove | 32 | 231 | 2025-04-21 | 2025-06-26 | 2025-06-26 | 2025-07-10 | Closed |   |
| BK | B508983 | 4 | C1134 | Pell Street Electric | PE-6310 | LN-404 | Linear | 7 | 512 | 2025-04-21 | 2025-06-26 | 2025-06-26 | 2025-07-17 | Closed |   |
| BK | B509047 | 1 | C1015 | Five Borough Electrical Distributors | 22832 | PN-540 | Pendant | 18 | 1090 | 2025-04-21 | 2025-06-10 | 2025-06-27 | 2025-08-13 | Closed |   |
| BK | B509019 | 2 | C1303 | Saugatuck Design Source | SA-2496 | PN-501 | Pendant | 11 | 422 | 2025-04-22 | 2025-06-23 | 2025-06-23 | 2025-07-14 | Closed |   |
| BK | B509036 | 2 | C1042 | Tillary Electric Supply | 97692 | LN-430 | Linear | 15 | 702 | 2025-04-22 | 2025-06-17 | 2025-06-17 | 2025-07-15 | Closed |   |
| BK | B509036 | 3 | C1042 | Tillary Electric Supply | 97692 | WS-230 | Sconce | 23 | 438 | 2025-04-22 | 2025-06-17 | 2025-06-17 | 2025-07-11 | Closed |   |
| BK | B509036 | 4 | C1042 | Tillary Electric Supply | 97692 | CU-920 | Custom | 1 | 2060 | 2025-04-22 | 2025-06-17 | 2025-06-17 | 2025-06-17 | Closed |   |
| BK | B508986 | 1 | C1015 | Five Borough Electrical Distributors | 95071 | CU-900 | Custom | 1 | 1840 | 2025-04-24 | 2025-06-10 | 2025-06-23 | 2025-07-31 | Closed |   |
| BK | B509125 | 1 | C1280 | Atlantic Yards Electric | 17524 | PN-501 | Pendant | 17 | 422 | 2025-04-24 | 2025-07-03 | 2025-07-03 | 2025-07-14 | Closed |   |
| BK | B509125 | 2 | C1280 | Atlantic Yards Electric | 17524 | DL-304 | Downlight | 8 | 168 | 2025-04-24 | 2025-07-03 | 2025-07-03 | 2025-07-03 | Closed |   |
| BK | B509162 | 1 | C1015 | Five Borough Electrical Distributors | 73804 | CU-910 | Custom | 1 | 1390 | 2025-04-24 | 2025-07-08 | 2025-07-08 | 2025-07-08 | Closed |   |
| BK | B509162 | 2 | C1015 | Five Borough Electrical Distributors | 73804 | PN-540 | Pendant | 22 | 1090 | 2025-04-24 | 2025-07-08 | 2025-07-08 | 2025-07-08 | Closed |   |
| BK | B508994 | 1 | C1121 | Northway Contract Lighting | 95453 | DL-412 | Downlight | 3 | 189 | 2025-04-25 | 2025-05-20 | 2025-06-11 | 2025-07-01 | Closed |   |
| BK | B509149 | 1 | C1244 | Quassaick Electric Supply | QU-4524 | CV-110 | Cove | 24 | 142 | 2025-04-25 | 2025-06-23 | 2025-07-07 | 2025-09-08 | Closed |   |
| BK | B509149 | 2 | C1244 | Quassaick Electric Supply | QU-4524 | PN-520 | Pendant | 7 | 946 | 2025-04-25 | 2025-06-23 | 2025-07-07 | 2025-07-07 | Closed |   |

… (4,245 more rows and more columns in the original file)

… (6 more sheets in the original file: Shipments, Changes, RMA, Build log, Ledger, Hours)

## 3\_Memorandum\_to\_Walter\_Wood.docx

[Open the file](output/3_Memorandum_to_Walter_Wood.docx) · Word document, 40 KB

**MEMORANDUM**

**To:** Walter Wood

**From:** Linda Tesfaye, Vice President, Operations

**Date:** August 21, 2026

**Subject:** How the two plants compare, and changes to the 2027 Plant Incentive Plan

Measured the same way, Brooklyn and Moonachie are about even on delivery and close on cost. On quality they are not: Moonachie’s fixtures fail in the field at nearly twice Brooklyn’s rate, and its rate has doubled since December, when it cut back burn-in (running each fixture under power before it ships). Please agree to restore that testing now, and to the plan changes below before the Compensation Committee meets on August 26.

#### How the plants compare, twelve months ended June 30, 2026

| **Same definition at both plants**                                                                                                                                       | **Brooklyn** | **Moonachie** | **June scorecards said**       |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------|---------------|--------------------------------|
| **Delivery.** Order lines shipped in full by the date we first acknowledged, or a later date the customer asked for in writing, and no more than five working days early | **77.3%**    | **78.4%**     | 97.7% and 98.7% on time        |
| **Quality.** Fixtures per 1,000 that failed within 90 days through a fault of the plant (shipped July to March)                                                          | **2.86**     | **5.25**      | 15.1 and 7.7 returns per 1,000 |
| **Cost.** Conversion cost (plant labor, supplies, upkeep and field failures) per standard hour, the time the work should take by time study                              | **\$82.46**  | **\$80.40**   | \$207.41 and \$96.20 a fixture |

**Delivery.** The scorecards measured against dates the plants could move. Brooklyn’s schedulers moved promises themselves; undoing that alone takes 15 points off its figure. Moonachie moved few dates, but it closed short lines and counted the balance as a new order, and it shipped 148 lines more than a week early, 100 of them on the last working day of a month. Our rule gives exactly the count that Tillary Electric Supply reported for each plant in each month from January to June.

**Quality.** Brooklyn’s scorecard counts every return and Moonachie’s only product faults. Both set the month’s returns against the month’s shipments. Moonachie’s shipments have doubled in a year, which hid part of the rise. Its first-pass yield did not move because it covers final inspection only.

**Cost.** Brooklyn’s cost per fixture is double because it builds pendants and custom work and pays rent. For the same hour of work the gap is about \$2. The hours now in our ERP system should not be used for this: they run 19% high at Moonachie and would make it look \$15 an hour cheaper than Brooklyn.

#### What to act on before January

1.  **Restore burn-in of every fixture at Moonachie now.** Since December 1 it has burned in one in five. Field failures went from 3.5 to 7.0 per 1,000 and driver failures nearly quadrupled; Brooklyn, which burns in everything, shows no comparable rise. The plant saves about \$9,000 a month in test labor. The extra returns cost at least \$9,100 a month at winter volumes and \$12,000 at spring volumes, charged to a corporate account the plant does not see. Shirley Carter has suggested that Brooklyn do the same. It should not.

2.  **Keep Tillary.** It is our largest customer, at \$2.0 million or 9% of sales. It has us on conditional status: 76.3% of lines compliant against a requirement of 90%. A second half year below 90% ends our place in its stock-and-flow programs, and that half closes December 31. July was 22 lines of 24. From September 1 it will also charge \$45 a pallet a week for goods that arrive early. Both plants should stop shipping more than five working days early unless the customer asks in writing.

3.  **Stop the plants re-dating orders as customer changes.** Brooklyn’s schedulers entered 156 changes in the year to June as the customer’s, with no customer request on file. Only Customer Service should enter a customer change; the planners who move dates are in the bonus plan. Both managers should also hear from us, before January, why their delivery figures will drop by about 20 points: the definition has changed, not the work.

#### Changes I recommend to Draft 3 of the plan

Draft 3 would have paid the plants about **\$216,000 of a \$240,000 target for the year ended June 30**. The Committee’s principle is that repeating that year earns nothing. The levels below would have paid nothing for it. They are the same for both plants, and each starts beyond the better plant’s result.

| **Payment measure**                   | **Weight** | **Year to June: Brooklyn / Moonachie** | **Threshold (50%)** | **Target (100%)** | **Maximum (150%)** |
|---------------------------------------|------------|----------------------------------------|---------------------|-------------------|--------------------|
| **Delivery as acknowledged**          | 40%        | 77.3% / 78.4%                          | **85.0%**           | **90.0%**         | **95.0%**          |
| **Field failures per 1,000 fixtures** | 30%        | 2.86 / 5.25                            | **2.40**            | **2.00**          | **1.60**           |
| **Conversion cost per standard hour** | 30%        | \$82.46 / \$80.40                      | **\$78.50**         | **\$77.00**       | **\$75.50**        |

The delivery target is Tillary’s requirement. The cost steps are Matthew Drummond’s 2%, 4% and 6%, taken from the better plant. The quality steps are my judgment; no record shows how fast this rate can fall.

1.  **Replace all three measures (section 4).** Use field failures in place of first-pass yield, which pays for finding fewer faults. Use cost per standard hour in place of cost per fixture. Take out volume and general pay increases, which the plants do not decide: on volume alone, Moonachie’s spring quarter would have beaten the cost target.

2.  **Pay quality once, for the year (section 5).** Failures take weeks to appear, so no true quality figure exists within the 45 days Finance asked for. In a single quarter Brooklyn’s count is so small that it would pass the threshold by luck three times in ten; over a year, one in ten. Delivery and cost stay quarterly, within 45 days (\$21,000 a plant at target). Quality (\$36,000 a plant at target) is paid by May 23, 2028. The total pool does not change.

3.  **Correct errors (section 5).** Draft 3 makes payments final. An error found later should be adjusted in the next payment.

4.  **Send disputes to you, not to me (section 6).** I am responsible for both plants.

5.  **Attach the definitions as Schedule A** and fix the standard hours in it for the year, because new hours load into the ERP system on January 1.

#### What you should know before agreeing

Moonachie must more than halve its failure rate to earn anything on quality; full burn-in alone would bring it back only to about 3.5. Brooklyn has further to go on cost, 4.8% to threshold against Moonachie’s 2.4%. Late material and engineering changes still count as missed deliveries, because only the plants’ own entries show them. Leaving them out would lift Brooklyn to 82.0% and Moonachie to 79.6%. The quality baseline covers nine months, since fixtures shipped from April to June are still inside their 90 days. I will confirm it by mid-November, while the Committee can still amend the plan.
