# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TDD-0417\_Client\_SLA\_Scorecard\_v0.4.docx

[Open the file](output/TDD-0417_Client_SLA_Scorecard_v0.4.docx) · Word document, 182 KB

Technical design document, version 0.3 (draft 0.4 (peer reviewed, for peer review)BI Manager sign-off)

#### 1. Document control

| **Version** | **Date**   | **Author**    | **Change**                                                                                                                                                       |
|-------------|------------|---------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 0.1         | 2026-08-18 | Miguel Rose   | First outline                                                                                                                                                    |
| 0.2         | 2026-08-27 | Miguel Rose   | Views and target table added                                                                                                                                     |
| 0.3         | 2026-09-03 | Miguel Rose   | Measures, refresh, security, validation added. Ready for peer review.                                                                                            |
| 0.4         | 2026-09-18 | Peer reviewer | Peer review. Brought up to BRD v1.1. SQL, DAX, refresh, security and validation corrected. Expected results filled in (11.2). Every change is in the review log. |

| **Role**         | **Name**                                       | **Sign-off** |
|------------------|------------------------------------------------|--------------|
| Author           | Miguel Rose, BI Analyst                        | 2026-09-03   |
| Peer reviewer    |                                                |              |
| BI Manager       | Katherine Baker                                |              |
| Data Engineering | Abebe McCoy                                    |              |
| Business owner   | Christine Wheeler, Director of Client Services |              |
| Report developer | Bradley Rios, BI Developer                     | n/a          |

Log 1Reference documents: BRD-0417 Client SLA Scorecard v1.0 (2026-08-12); v1.1 (2026-09-04); EDW data dictionary; dictionary (exported 2026-09-08); BI design standards and review guide.guide v4.

#### 2. Purpose and scope

Client Services builds the monthly SLA scorecards by hand from WMS screens and spreadsheets, about 160 of them, and it ties up the whole team for the first two business days of the month. This design replaces the spreadsheets with one Power BI report fed from the EDW. It covers four contract measures per client and facility: on-time ship (OTS), unit fill rate (UFR), dock to stock (D2S) and inventory accuracy (INV).

Out of scope: dollar value of SLA credits (stays with Contract Administration), carrier transit performance, and returns.

#### 3. Solution overview

(picture)

(picture: Data flow: EDW tables to RPT views to the two RPT tables loaded by SLA_LOAD, then the Power BI model, which also reads the client, facility and SEC\_ tables directly)

- Snowflake views in the RPT schema turn order, receipt and count data into one row per order or receipt, and then into monthly figures.counts.

- A Snowflake task, SLA_LOAD, writes the figures counts and contract targets to RPT.SLA_SCORECARD_MONTHLY.RPT.SLA_SCORECARD_MONTHLY, and the late orders and receipts to RPT.SLA_MISSED_ITEM. Final months are locked and not rebuilt.

- Log 2A Power BI import model reads that one table plus those two tables, the date, client and facility dimensions.dimensions and the two SEC\_ tables. The date table is built in the model.

- Expected size: 160 active clients x about 2.3 facilities x 4 metrics x 12 months, metrics, roughly 1,470 scorecard rows a month, or 19,100 for 13 months. Final months are kept, so the table grows by about 17,700 rows.rows a year.

#### 4. Source objects

| Log 2**Source table (EDW)** | **Used for**                                                 | **Join to**                                                                      |
|-----------------------------|--------------------------------------------------------------|----------------------------------------------------------------------------------|
| DIM_CLIENT                  | Client name, account managername                             | CLIENT_ID                                                                        |
| DIM_FACILITY                | Facility namename, time zone (TZ_NAME)                       | FACILITY_CD                                                                      |
| DIM_CLIENT_SLA              | Target and credit floor per metricmetric, D2S contract hours | CLIENT_ID, METRIC_CDMETRIC_CD, reporting month between EFF_FROM_DT and EFF_TO_DT |
| FACT_ORDER_HDR              | Ship-by date, status, holdsholds, late reason                | ORDER_ID                                                                         |
| FACT_ORDER_LINE             | Units ordered and shipped                                    | ORDER_ID                                                                         |
| FACT_SHIPMENT               | Ship confirm timetime; the last shipment counts              | ORDER_ID                                                                         |
| FACT_RECEIPT                | Receiving Dock arrival and putaway timestimes, delay reason  | CLIENT_ID, FACILITY_CD                                                           |
| FACT_CYCLE_COUNT            | Cycle count results                                          | CLIENT_ID, FACILITY_CD                                                           |
| SEC_USER_CLIENT             | Row-level security: account managers, primary and backup     | CLIENT_ID                                                                        |
| SEC_USER_FACILITY           | Row-level security: site general managers                    | FACILITY_CD                                                                      |

#### 5. Target table5. Target tables

Create these four tables before the views in section 6. Two of the views and the load read them.

##### 5.1 RPT.SLA_SCORECARD_MONTHLY

RPT.SLA_SCORECARD_MONTHLY. One row per reporting month, client, facility and metric. Primary key: REPORT_MONTH, CLIENT_ID, FACILITY_CD, METRIC_CD. Percentages are not stored; section 7 works them out from the counts. A client has rows for every facility where it had activity in the month or the 12 months before. A metric with no activity has 0 in both count columns.

| **Column**         | **Type**               | **Source**                      | **Rule**                                                                        |
|--------------------|------------------------|---------------------------------|---------------------------------------------------------------------------------|
| REPORT_MONTH       | DATE                   | Views in section 6              | First day of the month                                                          |
| CLIENT_ID          | VARCHAR(8)             | Views in section 6              | Direct                                                                          |
| CLIENT_NAME        | VARCHAR(80)            | DIM_CLIENT.CLIENT_NAME          | Direct                                                                          |
| FACILITY_CD        | VARCHAR(6)             | Views in section 6              | Direct                                                                          |
| METRIC_CD          | CHAR(3)                | Constant per view               | OTS, UFR, D2S, INV                                                              |
| ACTUAL_PCT         | NUMBER(7,4)            | Views in section 6              | Metric result as a fraction, e.g. 0.9850                                        |
| Log 4NUMERATOR     | NUMBER(12,0)           | RPT.VW_SLA_METRIC_MONTH         | Orders on time, units shipped (capped), receipts within hours, or units correct |
| DENOMINATOR        | NUMBER(12,0)           | RPT.VW_SLA_METRIC_MONTH         | Orders due, units ordered, receipts, or units on system                         |
| Log 5TARGET_PCT    | NUMBER(5,2)NUMBER(7,4) | DIM_CLIENT_SLA.TARGET_PCT       | DirectDivided by 100 and stored as a fraction, e.g. 98.00 becomes 0.9800        |
| CREDIT_FLOOR_PCT   | NUMBER(5,2)NUMBER(7,4) | DIM_CLIENT_SLA.CREDIT_FLOOR_PCT | DirectDivided by 100 and stored as a fraction, e.g. 98.00 becomes 0.9800        |
| Log 20MONTH_STATUS | CHAR(1)                | SLA_LOAD                        | P preliminary, F final, R restated                                              |
| LOAD_TS            | TIMESTAMP_NTZ          | System                          | CURRENT_TIMESTAMP()SYSDATE() (UTC)                                              |

##### Log 235.2 RPT.SLA_MISSED_ITEM

One row per late order or receipt and reporting month. Primary key: REPORT_MONTH, METRIC_CD, ITEM_NBR. For every OTS and D2S row in 5.1, the number of rows here equals DENOMINATOR minus NUMERATOR.

| **Column**     | **Type**      | **Source**                                    | **Rule**                                              |
|----------------|---------------|-----------------------------------------------|-------------------------------------------------------|
| REPORT_MONTH   | DATE          | Views in section 6                            | First day of the month                                |
| CLIENT_ID      | VARCHAR(8)    | Views in section 6                            | Direct                                                |
| FACILITY_CD    | VARCHAR(6)    | Views in section 6                            | Direct                                                |
| METRIC_CD      | CHAR(3)       | Constant                                      | OTS or D2S                                            |
| ITEM_NBR       | NUMBER(10,0)  | ORDER_ID or RECEIPT_ID                        | Direct                                                |
| DUE_LOCAL      | TIMESTAMP_NTZ | SHIP_BY_DT, or DOCK_ARRIVAL_TS plus SLA_HOURS | Facility time. For orders, 23:59 on the ship-by date. |
| FINISHED_LOCAL | TIMESTAMP_NTZ | Last shipment, or PUTAWAY_COMPLETE_TS         | Facility time. Null if not finished.                  |
| REASON_CD      | CHAR(2)       | LATE_REASON_CD or DELAY_REASON_CD             | Direct                                                |
| LOAD_TS        | TIMESTAMP_NTZ | System                                        | SYSDATE() (UTC)                                       |

##### Log 205.3 RPT.SLA_MONTH_CONTROL

One row per reporting month. Primary key: REPORT_MONTH. The EDW has no business-day calendar, so BI enters CLOSE_DT once a year from the company holiday calendar.

| **Column**   | **Type**      | **Source**    | **Rule**                                                                 |
|--------------|---------------|---------------|--------------------------------------------------------------------------|
| REPORT_MONTH | DATE          | Entered by BI | First day of the month                                                   |
| CLOSE_DT     | DATE          | Entered by BI | Business day 2 of the next month, Pacific. August 2026: 2026-09-02.      |
| FINAL_TS     | TIMESTAMP_NTZ | SLA_LOAD      | Null while the month is open. Set by the load that makes it final (UTC). |

##### Log 205.4 RPT.SLA_RESTATEMENT

One row per approved request to restate one client and month. Primary key: REPORT_MONTH, CLIENT_ID, REQUEST_REF. Adding a row is the only way to change a final month. The next load rebuilds that client and month and leaves every other client alone.

| **Column**   | **Type**      | **Source** | **Rule**                                 |
|--------------|---------------|------------|------------------------------------------|
| REPORT_MONTH | DATE          | Request    | Month to restate                         |
| CLIENT_ID    | VARCHAR(8)    | Request    | Client to restate                        |
| REQUEST_REF  | VARCHAR(40)   | Request    | Ticket number                            |
| APPROVED_BY  | VARCHAR(80)   | Request    | Approver in Client Services              |
| APPROVED_DT  | DATE          | Request    | Date approved                            |
| APPLIED_TS   | TIMESTAMP_NTZ | SLA_LOAD   | Null until the load has applied it (UTC) |

#### 6. Transformation logic

##### 6.1 Orders: OTS and UFR

Log 7 to 13Both order metrics come from one view so the shipment and line tables are read once. RPT.VW_SLA_ORDER_DETAIL has one row per order due. The month view and the missed item list both read it, so they cannot disagree. Cancelled orders (status 99) and client holds (hold codes C1 to C3) are left out. Warehouse holds stay in. Voided shipments are ignored. Shipped units are capped at ordered units per line. An order belongs to the month of its ship-by date. It is on time when it is shipped and closed (status 90) and its last shipment left on or before the ship-by date, facility time. An order with nothing shipped or a balance open stays in and is late. SHIP_BY_DT is already a facility date and is not converted.

[TABLE]

[TABLE]

RPT.VW_SLA_ORDER_MONTH has one row per client, facility and month.

[TABLE]

OTS = ORDERS_ON_TIME / ORDERS_DUE. UFR = UNITS_SHIPPED / UNITS_ORDERED. Section 7 does the division.

##### 6.2 Receipts: D2S

Log 13 to 17A receipt passes when it is put away within 24 hours. Receipts that are still open have no putaway time and count as not passed.RPT.VW_SLA_RECEIPT_DETAIL has one row per receipt. A receipt passes when it is put away within the client's contract hours (SLA_HOURS in force for the month it arrived), counted in minutes from dock arrival to last unit put away. The month is the month of arrival, facility time. During the month, a receipt that is still open and inside its hours is not counted yet. From the close date on, every receipt counts and one that is still open is late.

[TABLE]

[TABLE]

RPT.VW_SLA_RECEIPT_MONTH has one row per client, facility and month.

[TABLE]

D2S = RECEIPTS_IN_SLA / RECEIPTS.

##### 6.3 Cycle counts: INV

Log 18RPT.VW_SLA_COUNT_MONTH has one row per client, facility and month. Final counts only (status F). Recounts ordered and voids are left out. Each difference is made positive before it is added up, so overs and shorts do not cancel out. COUNT_DT is already a facility date and is not converted.

[TABLE]

INV = 1 - (VARIANCE_UNITS / SYSTEM_UNITS). Stored as units correct (SYSTEM_UNITS less VARIANCE_UNITS) over SYSTEM_UNITS.

##### 6.4 Combined view and load6.4 Combined view, load and check

Log 4, 6RPT.VW_SLA_METRIC_MONTH stacks the three views (UNION ALL) into one row per client, facility, month and metric, with ACTUAL_PCT worked out as above. Task SLA_LOAD then rebuilds the table each night.RPT.VW_SLA_METRIC_MONTH stacks the three views (UNION ALL) into one row per client, facility, month and metric, with the numerator and denominator.

[TABLE]

[TABLE]

Log 19 to 23Task SLA_LOAD then runs the block below. Each run rebuilds the months that are still open, for every client: the current month, and the prior month until its close date. The first run on or after CLOSE_DT writes the prior month with status F and locks it. After that nothing changes a month except an approved row in RPT.SLA_RESTATEMENT. Targets come from the contract row in force for the reporting month and are stored with the figures, so a later contract correction does not reach a final month.

[TABLE]

RPT.VW_SLA_LOAD_CHECK has one row per problem found. It should be empty. SLA_LOAD reads it after the COMMIT, and any row goes to the on-call BI analyst by email (section 9).

[TABLE]

##### 6.5 First load and history

Before the first run, RPT.SLA_MONTH_CONTROL gets a row for the current month and each of the 13 months before it, all with FINAL_TS null. The first run then loads the history with the same logic and locks it.

Log 29. Open: Christine Wheeler to decide.The EDW holds orders and receipts as they stand now, not as they stood at each month-end close. A rebuilt month can therefore differ from the scorecard the client was sent. Build and test with the rebuilt history. Client Services decides before go-live whether the past months should show the issued figures instead (OI-4). If so, those figures are loaded as rows with status F and FINAL_TS is set before the first run. Nothing else in this design changes, but those months would have no missed item list, and the load check would have to start at the first live month.

#### 7. Semantic model and measures

Log 2, 23, 26Import mode. Star schema: Scorecard (SLA_SCORECARD_MONTHLY) joined many-to-one to Date on REPORT_MONTH, Client on CLIENT_ID and Facility on FACILITY_CD. Single-direction filters. Metric is a small label table joined on METRIC_CD for names and sort order. Missed Item (SLA_MISSED_ITEM) joins to Client, Facility and Metric, and to Reason on REASON_CD. It does not join to Date; Show Item picks its months. Reason is a small label table with the seven LATE_REASON_CD and DELAY_REASON_CD codes and their meanings from the data dictionary. Client holds CLIENT_ID and CLIENT_NAME only. Sec User Client and Sec User Facility (the SEC\_ tables) join to nothing and are hidden.

[TABLE]

[TABLE]

Log 4, 21, 22Measures. Percentages come from summed counts, so a client total or year to date is never an average of percentages. A metric with no activity shows "n/a" and has no status.

[TABLE]

All percentages use format 0.0%. Status compares the unrounded values. Year to date shows the actual only.

#### 8. Report pages

| **Page**         | **Content**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | **Source**           |
|------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------|
| 8.1 Scorecard    | Log 20, 24One client per page. Matrix: facilities down, four metrics across, with actual, target and status color. facilities down, four metrics across, with count (Count Text), actual (Actual Text) and status as a word and a color. A row above the facilities shows the contract target and credit floor for each metric. Client total row and YTD column. Current month titled "Preliminary" until final. YTD shows the actual only (YTD Text), no target or status. No total across metrics. Title uses Month Label: "Preliminary" until final, "R" if restated. Total Note sits under the matrix. Client and month slicers list only items where Scorecard Rows is above 0. Landscape letter, set up for PDF export. | Scorecard            |
| 8.2 Trend        | Log 22Line per metric with target line, rolling 12 months, facility slicer.Line per metric (Trend Actual %) with target line (Trend Target %), 13 months ending with the month picked in the Trend End Month slicer, facility slicer. The axis is Month Start from Date. Restated Note sits under the chart.                                                                                                                                                                                                                                                                                                                                                                                                                  | Scorecard            |
| 8.3 Missed items | Log 23Drillthrough from any OTS or D2S figure. Drillthrough from any OTS or D2S figure, on Client, Facility, Metric and Month Start. Table: order or receipt number, due date, actual date and time.order or receipt number, due (Due), actual date and time (Finished, facility time), late reason. Filter: Show Item is 1. The Period slicer (Month, Year to date) covers a YTD figure.                                                                                                                                                                                                                                                                                                                                     | ScorecardMissed Item |
| 8.4 Definitions  | Plain wording of each metric, from the BRD.BRD v1.1.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | Static text          |

#### 9. Refresh and scheduling

| **Step**                 | **Schedule (Pacific)**                                                                                                                                                                                                                                                                    | **Run time**     |
|--------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------|
| Snowflake task SLA_LOAD  | Log 25Daily 04:30, cronDaily, started by the scheduler on EDW_DAILY_COMPLETE (usually 05:45, no later than 06:05). The task has no schedule of its own.                                                                                                                                   | About 10 minutes |
| Power BI dataset refresh | Daily 04:50, scheduled refreshDaily, called by the last step of SLA_LOAD, after the COMMIT and the load check. No scheduled refresh in Power BI. Done by about 06:30. Data Engineering sets up the event trigger and the refresh call.                                                    | About 15 minutes |
| Month-end final          | The refresh on business day 2 is the final version. Client Services exports PDFs from 08:00.The first run on or after CLOSE_DT (business day 2) is the final version. It includes the count adjustments posted on the evening of business day 1. Client Services exports PDFs from 08:00. |                  |

If a step fails, the on-call BI analyst gets an email from the scheduler and reruns it by hand. A rerun waits for EDW_DAILY_COMPLETE, because a run on business day 2 locks the month. The scheduler also emails if EDW_DAILY_COMPLETE has not arrived by 06:30 or if RPT.VW_SLA_LOAD_CHECK returns a row. After 06:35 a start can no longer meet the 07:00 deadline.

#### 10. Security

Log 26Access is through the Client Services Power BI app. One row-level security role:Three row-level security roles. Both filtered roles act on Scorecard and Missed Item, so someone in both sees the rows of both.

| **Role**             | **Table**                    | **Filter**                                                                                                                                            |
|----------------------|------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|
| Account Manager      | ClientScorecard, Missed Item | \[ACCT_MGR_EMAIL\] = USERPRINCIPALNAME()CLIENT_ID is in SEC_USER_CLIENT for the signed-in user. Covers primary (P) and backup (B), at every facility. |
| Site General Manager | Scorecard, Missed Item       | FACILITY_CD is in SEC_USER_FACILITY for the signed-in user. Every client at that facility.                                                            |
| All Clients          | None                         | No filter. Members: Client Services leadership, Contract Administration and the BI team.                                                              |

[TABLE]

Client Services leadership and the BI team are outside the role and see every client.Everyone who opens the app is in a role. Power BI shows no data to an app reader who is in none, so leadership needs the All Clients role. App readers do not get Build permission. A site general manager's client total covers their own site only, and Total Note says so on the page.

#### 11. Validation

##### 11.1 Approach

Log 27, 28Bradley runs the finished report for August 2026, clients C1047 (Alder & Finch Home) and C1122 (Pinecrest Pet Supply), and compares it with the manual scorecards Client Services issued on September 2. Test passes if each percentage is within 1 point of the manual scorecard.Bradley loads the August extract (EDW_extract_Aug2026_C1047_C1122.xlsx) into test copies of the EDW tables, adds July 2026 to the current month to RPT.SLA_MONTH_CONTROL, runs SLA_LOAD, and compares the finished report for clients C1047 (Alder & Finch Home) and C1122 (Pinecrest Pet Supply) with 11.2. The live EDW tables will not do for this, because orders open at the August close have moved on since. Test passes if every count is equal, every percentage is the same to one decimal and every status is the same. Section 11.3 lists the other tests.

##### 11.2 Expected results, August 2026

To be filled in at peer review from the reviewed logic and the August extract. Filled in at peer review: the SQL in section 6, run on the August extract (close position, 2026-09-02). Bradley builds to these numbers. All 24 rows match the manual scorecards issued on September 2: same counts, same percentages to one decimal, same targets and same status. INV is units correct over units on system. Status is judged before rounding.

| **Client** | **Facility** | **Metric** | **Numerator** | **Denominator** | **Actual %** | **Target %** | **Status** |
|------------|--------------|------------|---------------|-----------------|--------------|--------------|------------|
| C1047      | CMH1         | OTS        | 293           | 297             | 98.7%        | 98.0%        | Met        |
| C1047      | CMH1         | UFR        | 8,967         | 9,004           | 99.6%        | 99.0%        | Met        |
| C1047      | CMH1         | D2S        | 36            | 39              | 92.3%        | 95.0%        | Missed     |
| C1047      | CMH1         | INV        | 17,289        | 17,324          | 99.8%        | 99.5%        | Met        |
| C1047      | RNO2         | OTS        | 407           | 418             | 97.4%        | 98.0%        | Missed     |
| C1047      | RNO2         | UFR        | 13,238        | 13,324          | 99.4%        | 99.0%        | Met        |
| C1047      | RNO2         | D2S        | 45            | 47              | 95.7%        | 95.0%        | Met        |
| C1047      | RNO2         | INV        | 24,919        | 24,996          | 99.7%        | 99.5%        | Met        |
| C1047      | Total        | OTS        | 700           | 715             | 97.9%        | 98.0%        | Missed     |
| C1047      | Total        | UFR        | 22,205        | 22,328          | 99.4%        | 99.0%        | Met        |
| C1047      | Total        | D2S        | 81            | 86              | 94.2%        | 95.0%        | Missed     |
| C1047      | Total        | INV        | 42,208        | 42,320          | 99.7%        | 99.5%        | Met        |
| C1122      | CMH1         | OTS        | 159           | 171             | 93.0%        | 96.0%        | Credit     |
| C1122      | CMH1         | UFR        | 6,157         | 6,266           | 98.3%        | 98.5%        | Missed     |
| C1122      | CMH1         | D2S        | 25            | 28              | 89.3%        | 92.0%        | Missed     |
| C1122      | CMH1         | INV        | 11,145        | 11,200          | 99.5%        | 99.7%        | Missed     |
| C1122      | RNO2         | OTS        | 246           | 254             | 96.9%        | 96.0%        | Met        |
| C1122      | RNO2         | UFR        | 8,711         | 8,861           | 98.3%        | 98.5%        | Missed     |
| C1122      | RNO2         | D2S        | 34            | 35              | 97.1%        | 92.0%        | Met        |
| C1122      | RNO2         | INV        | 17,157        | 17,208          | 99.7%        | 99.7%        | Met        |
| C1122      | Total        | OTS        | 405           | 425             | 95.3%        | 96.0%        | Missed     |
| C1122      | Total        | UFR        | 14,868        | 15,127          | 98.3%        | 98.5%        | Missed     |
| C1122      | Total        | D2S        | 59            | 63              | 93.7%        | 92.0%        | Met        |
| C1122      | Total        | INV        | 28,302        | 28,408          | 99.6%        | 99.7%        | Missed     |

##### Log 2811.3 Other acceptance tests

| **No.** | **BRD ref**        | **Data**                                                                                                                                                                   | **Expected result**                                                                                                                           | **Pass mark**                                 |
|---------|--------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------|
| T1      | R-02 to R-09, R-16 | August extract                                                                                                                                                             | 24 rows in 11.2                                                                                                                               | Counts equal, percentages and status the same |
| T2      | R-11               | August extract                                                                                                                                                             | Missed items, OTS / D2S: C1047 CMH1 4 / 3, RNO2 11 / 2; C1122 CMH1 12 / 3, RNO2 8 / 1                                                         | 44 rows, each with a late reason              |
| T3      | R-07               | August extract                                                                                                                                                             | C1047 OTS target and floor: July 97.0% / 95.0%, August 98.0% / 96.0%                                                                          | Same                                          |
| T4      | R-13               | August extract after the August final. Set order 84512357 to status 90, SHIPPED_QTY equal to ORDERED_QTY. Run SLA_LOAD. Then add a C1047 August restatement and run again. | First run: no August row changes. Second run: C1047 RNO2 OTS 408 / 418 and UFR 13,286 / 13,324, title shows "R". C1122 unchanged.             | Same                                          |
| T5      | R-15               | August extract loaded without the C1122 CMH1 cycle counts                                                                                                                  | C1122 CMH1 INV "n/a", no status. Client total 17,157 / 17,208, 99.7%, Met.                                                                    | Same                                          |
| T6      | R-12               | Live EDW, any day before the close date                                                                                                                                    | VW_SLA_ORDER_DETAIL: no SHIP_BY_DT of today or later. VW_SLA_RECEIPT_DETAIL: no open receipt of the current month with DUE_LOCAL still ahead. | 0 rows each                                   |
| T7      | R-12               | Live EDW, five business days in a row, and one business day 2                                                                                                              | Refresh done by 07:00 Pacific, title shows Preliminary. Business day 2: final by 08:00 Pacific.                                               | Every day                                     |
| T8      | R-14               | Test users from the SEC\_ tables: a primary and a backup account manager, a site general manager, a user in both tables, and a user in All Clients                         | Rows seen equal the clients and facilities listed for the user. The user in both sees the rows of both. All Clients sees everything.          | No row missing, no row extra                  |
| T9      | R-10               | Live EDW after the first load                                                                                                                                              | Trend ending August 2026 runs from August 2025 to August 2026                                                                                 | 13 months, each with the target in force      |
| T10     | R-01, R-17         | August scorecards for C1047 and C1122 as PDF                                                                                                                               | One landscape letter page per client, plus the definitions page                                                                               | Same                                          |

#### 12. Requirement traceability

Numbers follow BRD v1.0.v1.1.

| **BRD ref** | **Requirement**                          | **Design section** | **Reviewer check**       |
|-------------|------------------------------------------|--------------------|--------------------------|
| R-01        | Monthly scorecard by client and facility | 5, 8.15.1, 8.1     | OK                       |
| R-02        | On-time ship                             | 6.1                | Fixed, log 7 to 12       |
| R-03        | Unit fill rate                           | 6.1                | Fixed, log 8, 11         |
| R-04        | Dock to stock                            | 6.2                | Fixed, log 14 to 17      |
| R-05        | Inventory accuracy                       | 6.3                | Fixed, log 18            |
| R-06        | Exclusions                               | 6.1                | OK, see log 31           |
| R-07        | Contract targets                         | 6.46.4, 8.1        | Fixed, log 5, 15, 19, 24 |
| R-08        | Status                                   | 77, 8.1            | Fixed, log 5, 21, 24     |
| R-09        | Roll-ups and YTD                         | 75.1, 7            | Fixed, log 4             |
| R-10        | Trend                                    | 8.26.5, 7, 8.2     | Fixed, log 22            |
| R-11        | Missed item list                         | 8.35.2, 6.4, 8.3   | Fixed, log 23            |
| R-12        | Timing                                   | 96.1, 6.2, 9       | Fixed, log 13, 25        |
| R-13        | (not in v1.0)Month lock and restatement  | 5.3, 5.4, 6.4      | Added, log 20            |
| R-14        | Access                                   | 10                 | Fixed, log 26            |
| R-15        | No activity                              | See OI-16.4, 7     | Fixed, log 21            |
| R-16        | Acceptance                               | 11                 | Fixed, log 27, 28        |
| R-17        | One page per client, PDF                 | 8.18.1, 8.4        | OK                       |

#### 13. Open items

| **No.**    | **Question**                                                                                                                                                                   | **Raised** | **Answer**                                                                        |
|------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------|-----------------------------------------------------------------------------------|
| OI-1       | Facility had no receipts (or orders, or counts) in a month. Show 0%, 100% or blank?                                                                                            | 2026-08-27 | Show "n/a" with no status. Not 0%, not 100% (R-15). Built in 6.4 and 7.           |
| OI-2       | If a target changes mid-year, which one does the YTD column get compared with?                                                                                                 | 2026-09-01 | None. Year to date shows the actual only, no target or status (R-09).             |
| OI-3       | Some lines ship more than was ordered (full-case rounding). Capped at ordered for now. OK?                                                                                     | 2026-09-01 | Yes. Count a line only up to the quantity ordered (R-03).                         |
| Log 29OI-4 | Should the months before go-live show the figures clients were sent, or figures rebuilt from the EDW? The EDW no longer holds the close position, so the two can differ (6.5). | 2026-09-18 | Open. Christine Wheeler to decide before go-live. The build does not wait for it. |

## TDR\_review\_log\_TDD-0417\_v0.3.xlsx

[Open the file](output/TDR_review_log_TDD-0417_v0.3.xlsx) · Excel workbook, 12 KB

**Sheet: Review log**

| Technical design review log |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Document |   | TDD-0417 Client SLA Scorecard |   | Version reviewed | v0.3 |   |   |
| Author |   | Miguel Rose |   | Version returned | v0.4 |   |   |
| Reviewer |   |   |   | BRD version used | v1.1 (2026-09-04) |   |   |
| Review date |   | 2026-09-18 |   | Outcome | Approved with changes |   |   |
| Outcome note |   | Bradley can start Monday, from v0.4. All 19 Blockers and 8 Majors are fixed in the document. The corrected SQL matches all 24 figures on the August manual scorecards. One minor item is open (29): Christine Wheeler decides before go-live how to show past months. The build does not wait for it. The … |   |   |   |   |   |
| No. | TDD section | BRD ref | Severity | Finding | Change made in the design | Effect / evidence | Status |
| 1 | 1, 12 | All | Major | Written against BRD v1.0. The approved version is v1.1 (2026-09-04), which changes R-10, R-11, R-13, R-14 and R-16. | Reference, version, document control and traceability moved to v1.1. The content gaps are logged below (20, 22, 23, 26, 27). | Standard 1. | Fixed |
| 2 | 3, 4, 7 | n/a | Major | Sources incomplete. The model uses a Date dimension that is neither in section 4 nor in the data dictionary. The facility time zone, contract hours, late reasons and SEC\_ tables are missing. | Section 4 completed. Date is now a calculated table in the model, with its DAX in 7. Diagram redrawn. | Standard 2. Data dictionary, Tables and Columns sheets. | Fixed |
| 3 | 5 | n/a | Minor | LOAD\_TS uses CURRENT\_TIMESTAMP(), which is session time. Columns ending \_TS are UTC. | SYSDATE(), which is UTC. | Dictionary, About sheet. | Fixed |
| 4 | 5, 7 | R-09 | Blocker | The table keeps only a rounded percentage, so Client total and YTD average the percentages. | ACTUAL\_PCT replaced by NUMERATOR and DENOMINATOR. Actual % and YTD Actual % divide summed counts. | C1047 OTS total would show 98.0%, Met. Correct: 700 / 715 = 97.9%, Missed. Standard 5. | Fixed |
| 5 | 5, 6.4 | R-07, R-08 | Blocker | Targets are stored in percentage points (98.00) but actuals are fractions (0.985). No actual can reach its target. | Both divided by 100 in the load. Columns changed to NUMBER(7,4). | Every figure with a single target row would show Credit. Standard 6. | Fixed |
| 6 | 6 | n/a | Major | Grain not stated for the views. RPT.VW\_SLA\_METRIC\_MONTH is described but has no SQL. | Grain stated for every view. SQL written out in full. | Standard 3. | Fixed |
| 7 | 6.1 | R-02 | Blocker | Joining order lines before counting makes COUNT(\*) count lines, not orders. | Lines are summed per order before the join. | Alone: C1047 RNO2 OTS 967 / 986, 98.1%, Met. Correct: 407 / 418, 97.4%, Missed. | Fixed |
| 8 | 6.1 | R-02, R-03 | Blocker | Orders are put in the month they shipped, not the month of the ship-by date. | REPORT\_MONTH comes from SHIP\_BY\_DT. | Alone: C1122 CMH1 OTS 159 / 175 instead of 159 / 171. UFR 99.2%, Met, instead of 98.3%, Missed. | Fixed |
| 9 | 6.1 | R-02 | Blocker | Ship time is compared with the ship-by date in UTC. A late-afternoon shipment in Sparks counts as the next day. | Converted to facility time with TZ\_NAME before taking the date. SHIP\_BY\_DT is already a facility date and is left alone. | Alone: C1047 RNO2 OTS 187 / 418, 44.7%. Correct: 407 / 418, 97.4%. Standard 4. | Fixed |
| 10 | 6.1 | R-02 | Blocker | MIN(SHIP\_CONFIRM\_TS) takes the first shipment. The last one counts. | MAX. | Alone: C1047 OTS total 703 / 715, 98.3%, Met. Correct: 700 / 715, 97.9%, Missed. | Fixed |
| 11 | 6.1 | R-02, R-03 | Blocker | Inner join to shipments drops orders that have not shipped. They are late and their units are short. | LEFT JOIN. Orders with no shipment stay in and are late. | 3 August orders (169 units) dropped. Alone: C1122 UFR total 99.4%, Met. Correct: 98.3%, Missed. | Fixed |
| 12 | 6.1 | R-02 | Blocker | An order with a balance still open (status 85) passes on its first shipment. | On time requires status 90. | 5 August orders. Alone: C1122 OTS total 408 / 425, 96.0%, Met. Correct: 405 / 425, 95.3%, Missed. | Fixed |
| 13 | 6.1, 6.2 | R-12 | Blocker | No month-to-date rule. Once unshipped orders are kept (11), orders not yet due and receipts still inside their hours would count as late. | Orders: ship-by date before today, Pacific. Receipts: put away or past contract hours, and all receipts from the close date on. | Simulated the runs of September 1 and 2 on the extract. Both rules held. | Fixed |
| 14 | 6.2 | R-04 | Blocker | The clock starts at UNLOAD\_COMPLETE\_TS. It starts when the trailer is checked in. | DOCK\_ARRIVAL\_TS. | Alone: C1122 CMH1 27 / 28, 96.4%, Met. Correct: 25 / 28, 89.3%, Missed. | Fixed |
| 15 | 6.2 | R-04, R-07 | Blocker | 24 hours is typed into the code. Hours are set by contract. C1122 has 48, changing to 36 on 2026-10-01. | SLA\_HOURS from the DIM\_CLIENT\_SLA row in force for the month of arrival. | Alone: C1122 D2S total 23 / 63, 36.5%. Correct: 59 / 63, 93.7%. Standard 7. | Fixed |
| 16 | 6.2 | R-04 | Blocker | DATEDIFF('HOUR') counts hour marks crossed, not time elapsed. In at 10:05 and put away at 10:55 the next day is 24 h 50 min, but returns 24 and passes. | Difference in minutes, compared with SLA\_HOURS x 60. | No August receipt changes, so the August test would not have caught this. Standard 8. | Fixed |
| 17 | 6.2 | R-04 | Blocker | Arrival month is taken in UTC. | Converted to facility time before taking the month. | 8 receipts land in the wrong month: 4 July arrivals in August, 4 August arrivals in September. August counts match only by chance. Standard 4. | Fixed |
| 18 | 6.3 | R-05 | Blocker | ABS(SUM(...)) lets overs and shorts cancel out. | SUM(ABS(...)). | C1122 INV total would show 99.9%, Met. Correct: 99.6%, Missed. At C1122 RNO2, 51 units of difference net to 1. | Fixed |
| 19 | 6.4 | R-07 | Blocker | The contract join has no date. A client with two contract periods gets two rows per month and no single target. | Joined on the reporting month between EFF\_FROM\_DT and EFF\_TO\_DT. | Hits 3 of the 8 client and metric pairs in the extract: C1047 OTS, C1122 D2S, C1122 INV. Target comes back blank and Status reads Met. | Fixed |
| 20 | 5, 6.4, 9 | R-13 | Blocker | The load empties and rebuilds the table every night, so final months change whenever source data or targets do. No restatement route. New in v1.1. | Month lock (5.3), restatement by client and month (5.4), status P, F or R on each row. Load rewritten. Month Label shows "Preliminary" or "R". Assumed: BI enters the business day 2 dates each year, as the EDW has no business calendar. | Tested on the extract: a source fix and a target fix after the final changed nothing. A C1047 restatement changed C1047 only. | Fixed |
| 21 | 6.4, 7, 13 | R-15 | Blocker | With no activity there is no row, and Status reads "Met", because DAX treats blank as equal to blank. | The load writes all four metrics for a facility, with 0 and 0 where there was no activity. The report shows "n/a" and no status. Assumed: a facility serves a client if it had activity in the month or the 12 before. Answers OI-1. | Tested on the extract without the C1122 CMH1 counts: 0 and 0 for the site, client total still right. | Fixed |
| 22 | 6.4, 7, 8.2 | R-10 | Major | Trend holds 12 months. v1.1 asks for the reporting month and the 12 before it. | History load covers 13 months. Trend Actual % and Trend Target % show the 13 months ending with the month picked. | v0.3 also counted the current month, so a final month had 10 months before it. | Fixed |
| 23 | 5, 6.4, 8.3 | R-11 | Major | The missed item page reads the monthly table, which has no orders or receipts in it. Late reason is missing (new in v1.1). | New table RPT.SLA\_MISSED\_ITEM, loaded and locked with the figures. Page 8.3 shows due, finished (facility time) and late reason. | August: 35 orders and 9 receipts, the same as the late counts in 11.2. All have a reason. | Fixed |
| 24 | 8.1 | R-07, R-08 | Major | Credit floor is not on the page. Status is a color only, which is lost in a black and white PDF. Counts are not shown, so the acceptance test cannot be read off the page. | Target and credit floor row added. Status shown as a word and a color. Count Text added. | The manual scorecards show all three. | Fixed |
| 25 | 9 | R-12 | Blocker | The load starts at 04:30 by the clock. Orders finish loading at 04:40, shipments at 05:15 and counts at 05:40, so figures would be built on part of the data. | Started by EDW\_DAILY\_COMPLETE. The dataset refresh is called by the last load step. Ready by about 06:30. | 05:45 to 06:05, plus 10 and 15 minutes. Standard 9. Run times are from v0.3 and not tested. | Fixed |
| 26 | 10 | R-14 | Blocker | Only primary account managers are covered. Backups and site general managers could get in only outside the role, where v0.3 says people see every client. Contract Administration is missing. | Three roles: Account Manager (SEC\_USER\_CLIENT), Site General Manager (SEC\_USER\_FACILITY) and All Clients. DAX written out. Total Note tells site managers that their total covers one site. | Standard 10. Dictionary: ACCT\_MGR\_EMAIL is the primary only. | Fixed |
| 27 | 11.1 | R-16 | Major | Pass mark is within 1 point. v1.1 asks for exact counts and percentages equal to one decimal. | Pass mark changed. 11.2 filled in from the corrected SQL. | The INV error (18) is under 0.5 points everywhere and would have passed. 24 of 24 rows now match the manual scorecards. | Fixed |
| 28 | 11.1, 11.3 | R-16 | Major | The test runs against the live EDW, which no longer holds the August close position. Nothing tests the lock, access, timing, n/a or month to date. | Test runs on the August extract. Tests T1 to T10 added, each with data, expected result and pass mark. | 8 August orders were still open at close. Standard 11. | Fixed |
| 29 | 6.5, 13 | R-10, R-13 | Minor | Months before go-live can only be rebuilt from the EDW as it stands now, so they can differ from the scorecards clients were sent. Should the trend and YTD show the rebuilt or the issued figures? | 6.5 loads rebuilt history for build and test, and says what changes if the answer is the issued figures. Raised as OI-4. | Christine Wheeler to decide, before go-live. The build is the same either way. Example: if the open August orders later ship in full, C1122 UFR goes from 98.3%, Missed, to 99.8%, Met. | Open |
| 30 | 13 | R-03, R-09, R-15 | Minor | OI-1, OI-2 and OI-3 have no answer. | Answered from the BRD: "n/a"; YTD is compared with nothing; capping at ordered is right. | R-15, R-09, R-03. | Fixed |
| 31 | 6.1 | R-06 | Minor | HOLD\_CD keeps only the last hold. An order held by the client and later by the warehouse stays in, and the EDW cannot show the first hold. | None. The design uses what the EDW has. | August matches the manual scorecards exactly, so there is no effect in the test month. | No change |

**Sheet: Lists**

| Severity | Status | Outcome |
|---|---|---|
| Blocker | Fixed | Approved |
| Major | Open | Approved with changes |
| Minor | No change | Returned for rework |
