# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BI\_Bulletin\_2026.01.docx

[Open the file](inputs/BI_Bulletin_2026.01.docx) · Word document, 39 KB

**BI Bulletin**

Release 2026.01 \| Live Sunday, January 18, 2026 \| Sent Tuesday, January 13, 2026

#### The short version

- The 2026 budget loads this weekend. From Monday, January 19, every "versus budget" figure in the portal uses the 2026 plan.

- Turnover % now looks back 12 months instead of one quarter. It will look lower for most stores. Staffing has not changed; the measure has.

- Most people have nothing to do. If you open Turnover & Staffing from a saved link, see the table below.

#### What you need to do

| **If you...**                                                        | **Do this**                                                                                                                           | **By**                               |
|----------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------|
| **Open Turnover & Staffing (R-412) from a saved browser link**       | Save the link again from the portal. The page has moved and the old link will show an error.                                          | Monday, January 19                   |
| **Use Cash Over/Short (R-308) to fill in your weekly deposit sheet** | Nothing to change. Check that you read a positive figure as over and a negative figure as short; it now works that way on every page. | First deposit sheet after January 19 |
| **Do neither of these**                                              | Nothing.                                                                                                                              | \-                                   |

#### What is changing

##### Numbers

Turnover % used to count one quarter of separations and multiply by four. One bad month could double it. It now counts the last 12 months of separations against average headcount. All history back to January 2024 has been restated, so trend lines compare like with like. A printed report from before January 18 will not match the portal.

##### Reports

- **Tank Inventory & Run-Out (R-210).** Hours to Run-Out now uses the average for the same weekday over the last four weeks. A Friday is compared with Fridays. Dispatch asked for this after the Thanksgiving weekend.

- **Store Scorecard (R-102).** The page prints on one sheet of letter paper, in portrait.

##### Tools

- **Portal search.** You can search by report number as well as by name. Type R-102 or Scorecard; both work.

#### Data dictionary changes

Version 26.1 replaces version 25.12. The full dictionary is at BI Portal \> Data Dictionary.

| **Field**                | **Until January 17**            | **From January 18**                          |
|--------------------------|---------------------------------|----------------------------------------------|
| **InsideSalesBudAmt**    | 2025 budget                     | 2026 budget, by store and day                |
| **Cash Over/Short (\$)** | Sign differed between pages     | Counted less expected; positive is over      |
| **Hours to Run-Out**     | Average of the last seven days  | Average of the same weekday, last four weeks |
| **Turnover %**           | One quarter, multiplied by four | Last 12 months                               |

New fields: none. Renamed fields: none. Withdrawn fields: none.

#### Fixed

- **Promotion Results (R-110).** Two-for deals were counted as one unit. Corrected from October 1, 2025. Lift on two-for deals will read higher.

#### Coming next

Release 2026.02 is planned for Sunday, February 22.

- Lottery will come out of Inside Sales. Details, with the effect by district, in the next bulletin.

- Four reports on the legacy server will be replaced by portal reports. The people who use them will hear from us directly.

#### Release day and help

| **What**                                          | **When**                                                                                            |
|---------------------------------------------------|-----------------------------------------------------------------------------------------------------|
| **Portal, mobile app and Excel connections down** | Sunday, January 18, 6:00 to 10:00 a.m. Mountain (7:00 to 11:00 a.m. Central)                        |
| **Sunday report emails**                          | Sent once the portal is back, about 10:30 a.m. Mountain (11:30 a.m. Central)                        |
| **Drop-in session on Teams, 30 minutes**          | Wednesday, January 21, 10:00 a.m. Mountain (11:00 a.m. Central). Link: portal home page \> Training |

Questions: bi-help@alamitostores.com or ext. 4410, Monday to Friday, 7:00 a.m. to 5:00 p.m. Mountain.

## BI\_Change\_Log\_2026.02.xlsx

[Open the file](inputs/BI_Change_Log_2026.02.xlsx) · Excel workbook, 11 KB

**Sheet: Changes**

| BI change log - Release 2026.02 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Export from the BI request queue, 2/10/2026 4:12 p.m. MT |   |   |   |   |   |   |   |   |
| Ticket | Type | Object | Status | Requested by | Change | Build and test notes | Built by | Opened |
| BI-1371 | Retirement | L-014 Daily Inside Sales by Store | Approved - 2026.02 | Roy Owens | Decommission SSRS RDL. Replacement R-101 District Daily Flash. All columns carried over. L-014 PDF went out 5:45 a.m. MT; R-101 subscription default is 6:00 a.m. MT. | SSRS subscriptions do not migrate. Users set up their own on R-101 (Subscribe button on the report). L-014 stays on the v26.1 Inside Sales definition until switched off; it will not tie to R-101 after go-live. | Tariq Russell | 2025-11-18 |
| BI-1372 | Retirement | L-022 Fuel Gallons &amp; Margin Weekly | Approved - 2026.02 | Scott Kelly | Decommission SSRS RDL. Replacement R-204 Fuel Volume &amp; Margin, Weekly page. All columns carried over; Mon-Sun week on both. | L-022 'Margin CPG' equals the gross figure on R-204. SSRS subscriptions do not migrate. | Tariq Russell | 2025-11-18 |
| BI-1373 | Retirement | L-031 Waste Log Summary | Approved - 2026.02 | Roy Owens | Decommission SSRS RDL. Replacement R-305 Shrink &amp; Waste, Waste page. | Free-text comment column on L-031 is not carried over; the waste reason filter takes its place (see BI-1416). SSRS subscriptions do not migrate. | Tariq Russell | 2025-11-18 |
| BI-1374 | Retirement | L-037 Category Rank by District | Approved - 2026.02 | Steven Goldberg | Decommission SSRS RDL. Replacement R-118 Category Performance, Rank page. | 'Rank change vs prior week' is not on R-118 yet; tracked as BI-1433. L-037 stays on the v26.1 Inside Sales definition until switched off. SSRS subscriptions do not migrate. | Tariq Russell | 2025-11-18 |
| BI-1383 | Infrastructure | On-premises data gateway | Approved - 2026.02 | Tariq Russell | Gateway cluster to January build, second node added for failover. | Smoke test passed 2/4. | Tariq Russell | 2025-12-02 |
| BI-1388 | Enhancement | R-204 Fuel Volume &amp; Margin | Approved - 2026.02 | Scott Kelly | Refresh raised from 1x daily (7:00 a.m. MT) to 4x daily: 6:30 a.m., 10:30 a.m., 2:30 p.m., 6:30 p.m. MT. | Intraday gallons are POS gallons, not tank-reconciled; prior day is reconciled at the 10:30 a.m. refresh. | Tariq Russell | 2025-12-05 |
| BI-1391 | Infrastructure | Store Operations model (M-01) | Approved - 2026.02 | Tariq Russell | Incremental refresh: monthly partitions 2024 forward, 3-day rolling window. | Nightly load 71 min to 24 min. No change to report content or delivery times. | Tariq Russell | 2025-12-09 |
| BI-1394 | Rename | M-01 and M-02 measures and columns | Approved - 2026.02 | Emma Tidwell | Business-friendly names replace database names on 10 fields. Field IDs unchanged. Mapping is in the data dictionary, v26.1 against v26.2. | Portal reports, bookmarks and subscriptions repointed and tested; nothing for those users to do. Workbooks connected through Analyze in Excel: pivots drop the old field on first refresh after go-live and the user has to drag the new name back in. CUBEVALUE / CUBEMEMBER formulas need the new name … | Tariq Russell | 2025-12-11 |
| BI-1398 | Enhancement | Fuel Margin, Net of Card Fees (CPG) | Approved - 2026.02 | Scott Kelly | New measure on M-02, shown beside the gross figure on R-204 and R-601. Existing margin measure renamed to carry the word Gross (BI-1394); its calculation and values are unchanged. | Processor fees post weekly. Until a week posts, fees are estimated at the trailing four-week rate, so the latest 7 days can move slightly. | Julie Larson | 2025-12-15 |
| BI-1402 | Infrastructure | Service accounts | Approved - 2026.02 | Ethan Warren | Password rotation, svc-\* accounts; two unused accounts disabled. | Completed 2/6. | Ethan Warren | 2025-12-17 |
| BI-1407 | Defect fix | R-410 Labor Hours to Sales | Approved - 2026.02 | Alan Little | Timeclock vendor upgrade on 11/3/2025 began sending one shift row per store for employees who worked two stores in a day; hours counted twice. Dedupe on shift ID. | History corrected from 11/3/2025. January company labor hours fall 1.1%. Payroll was never affected. Inside Sales per Labor Hour on this report also moves because of BI-1412. | Tariq Russell | 2026-01-06 |
| BI-1412 | Definition change | Inside Sales and dependent measures | Approved - 2026.02 | Barbara Lane | Lottery tickets come out of Inside Sales at face value; lottery commission comes out of Inside Gross Profit and goes to Other Store Income. Lottery-only tickets come out of Inside Transactions. Margin %, Average Basket and the 2026 budget follow. | History restated from 1/1/2024. Nov-Jan parallel run attached to the ticket, store level. Reports showing the measures are marked in the report catalog. Lottery no longer appears as a category on R-118, so every other category's share of Inside Sales rises. | Julie Larson | 2026-01-07 |
| BI-1413 | Enhancement | New fields: lottery and other income | Approved - 2026.02 | Barbara Lane | Lottery Sales, Face Value (\$) and Other Store Income (\$) added to M-01 and to the R-102 Store Scorecard, Income page. | L-009 Lottery Settlement is unchanged and stays in service. | Julie Larson | 2026-01-07 |
| BI-1415 | Enhancement | R-102 Store Scorecard | Approved - 2026.02 | Roy Owens | New Daypart page: Inside Sales, Inside Transactions and Average Basket by five dayparts, with a comparison to the district average. | Store logins see their own store plus the district average. Data from 1/1/2025. | Ethan Warren | 2026-01-08 |
| BI-1416 | Enhancement | R-305 Shrink &amp; Waste | Approved - 2026.02 | Alan Little | Waste Reason filter: Expired, Over-prep, Damaged, Equipment failure, Not recorded. | Reason codes were first captured on handhelds 1/5/2026. Earlier waste shows as Not recorded. | Ethan Warren | 2026-01-08 |
| BI-1418 | New report | R-130 Vendor Fill Rate | Approved - 2026.02 | Steven Goldberg | Cases received against cases ordered by vendor, category and week, DSD and warehouse. Built on M-03. | Open to Category Management, Supply Chain, Finance and district managers. Data from 7/1/2025. Refresh weekly, Tuesday 6:00 a.m. MT. | Julie Larson | 2026-01-09 |
| BI-1420 | Enhancement | Data dictionary v26.2 | Approved - 2026.02 | Emma Tidwell | Definitions now show as hover text on field names in portal reports and in the Excel field list. Wording tidied on three fields, calculation not changed (F-0121, F-0124, F-0209). | Full dictionary stays at BI Portal &gt; Data Dictionary. | Julie Larson | 2026-01-12 |
| BI-1421 | Infrastructure | Fields withdrawn, M-01 and M-02 | Approved - 2026.02 | Tariq Russell | LegacyRegionCd (F-0118) and RackPriceOld (F-0208) dropped from the models. | Not used on any portal report. Use District in place of LegacyRegionCd and Rack Price (\$/gal) in place of RackPriceOld. An Excel pivot that still has one will lose it on refresh. | Tariq Russell | 2026-01-13 |
| BI-1424 | Enhancement | R-101 District Daily Flash | Approved - 2026.02 | Roy Owens | Phone layout for the Power BI mobile app: four headline tiles, then the store list, sorted worst to best against budget. | Desktop layout not changed. Tested on iOS and Android. | Ethan Warren | 2026-01-14 |
| BI-1425 | Definition change | Same-store flag | Deferred - 2026.03 | Barbara Lane | Same-store test moves from 12 to 13 full months open, and leaves out stores closed more than 14 days for remodel. | Moved to 2026.03: Finance wants fourth-quarter figures re-run first. | Julie Larson | 2026-01-14 |
| BI-1427 | Infrastructure | Development workspace | Approved - 2026.02 | Tariq Russell | Archive 2024 test datasets, reset deployment pipeline rules. | No production objects. | Tariq Russell | 2026-01-20 |
| BI-1429 | New report | Loyalty Member Activity | On hold | Steven Goldberg | Member visits, redemption and basket lift. | Waiting on the loyalty platform conversion. No date set; not to be announced. | Julie Larson | 2026-01-21 |
| BI-1431 | Enhancement | R-207 Competitor Price Survey | Deferred - 2026.03 | Scott Kelly | Map view with survey age by site. | Moved to 2026.03: map licence not in place in time for testing. | Ethan Warren | 2026-01-26 |
| BI-1433 | Enhancement | R-118 Category Performance | Deferred - 2026.03 | Steven Goldberg | Add 'Rank change vs prior week' to the Rank page, as on L-037. | Scheduled for 2026.03, ahead of the L-037 switch-off. | Tariq Russell | 2026-01-28 |

**Sheet: Release plan**

| Release 2026.02 - plan and contacts |   |
|---|---|
| Item | Detail |
| Bulletin to all active BI users | Tuesday, February 17, 2026 |
| Release window | Sunday, February 22, 2026, 6:00 a.m. to 10:00 a.m. MT |
| During the window | BI Portal, mobile app and Excel connections unavailable. The legacy report server stays up. |
| Sunday 2/22 subscriptions | The 6:00 a.m. MT R-101 email for Saturday's business goes out about 10:30 a.m. MT. All other Sunday subscriptions also follow once the portal is back. |
| First normal business day on the new release | Monday, February 23, 2026 |
| Legacy reports (L-014, L-022, L-031, L-037) | Last run Tuesday, March 31, 2026. Off the report server Wednesday, April 1, 2026. |
| Legacy output already issued | PDFs from the last 24 months kept at SharePoint &gt; BI Archive &gt; Legacy Reports until March 31, 2027. |
| Drop-in session 1 (Teams, 30 min) | Tuesday, February 24, 2026, 10:00 a.m. MT. Ethan Warren. |
| Drop-in session 2 (Teams, 30 min) | Thursday, February 26, 2026, 2:00 p.m. MT. Ethan Warren. Same content as session 1; recording goes on the portal home page. |
| Session link | BI Portal home page &gt; Training |
| Help | bi-help@alamitostores.com or ext. 4410, Monday to Friday, 7:00 a.m. to 5:00 p.m. MT |
| Portal | https://bi.alamitostores.com |
| Next release | 2026.03, planned for Sunday, March 22, 2026 |
| Time zones | Districts 1 to 6, the Support Center and the warehouse are on Mountain. Districts 7 and 8 are on Central. |
| Bulletin sign-off | Emma Tidwell |

## BI\_User\_Directory.csv

[Open the file](inputs/BI_User_Directory.csv) · CSV table, 24 KB

| login | title | department | district | location | mailbox | account\_status |
|---|---|---|---|---|---|---|
| e22578 | BI Support Analyst | Business Intelligence |   | Support Center, El Paso | ewarren@alamitostores.com | Active |
| e29341 | BI Manager | Business Intelligence |   | Support Center, El Paso | etidwell@alamitostores.com | Active |
| e32360 | BI Analyst | Business Intelligence |   | Support Center, El Paso | e32360@alamitostores.com | Active |
| e39456 | Senior BI Analyst | Business Intelligence |   | Support Center, El Paso | jlarson@alamitostores.com | Active |
| e46996 | BI Developer | Business Intelligence |   | Support Center, El Paso | trussell@alamitostores.com | Active |
| e21521 | Director, Category Management | Category Management |   | Support Center, El Paso | sgoldberg@alamitostores.com | Active |
| e22407 | Category Analyst | Category Management |   | Support Center, El Paso | e22407@alamitostores.com | Active |
| e22427 | Category Manager, Tobacco | Category Management |   | Support Center, El Paso | e22427@alamitostores.com | Active |
| e22965 | Category Manager, Beer &amp; Wine | Category Management |   | Support Center, El Paso | e22965@alamitostores.com | Active |
| e25216 | Pricing Coordinator | Category Management |   | Support Center, El Paso | e25216@alamitostores.com | Active |
| e26900 | Category Analyst | Category Management |   | Support Center, El Paso | e26900@alamitostores.com | Active |
| e29860 | Category Manager, Grocery &amp; HBC | Category Management |   | Support Center, El Paso | e29860@alamitostores.com | Active |
| e33390 | Category Manager, General Merchandise | Category Management |   | Support Center, El Paso | e33390@alamitostores.com | Disabled |
| e37605 | Pricing Coordinator | Category Management |   | Support Center, El Paso | e37605@alamitostores.com | Active |
| e38281 | Category Manager, Snacks &amp; Candy | Category Management |   | Support Center, El Paso | e38281@alamitostores.com | Active |
| e39120 | Category Manager, Packaged Beverages | Category Management |   | Support Center, El Paso | e39120@alamitostores.com | Active |
| e45171 | Space Planning Analyst | Category Management |   | Support Center, El Paso | e45171@alamitostores.com | Active |
| e27874 | General Counsel | Executive |   | Support Center, El Paso | e27874@alamitostores.com | Active |
| e41707 | COO | Executive |   | Support Center, El Paso | e41707@alamitostores.com | Active |
| e41942 | President &amp; CEO | Executive |   | Support Center, El Paso | e41942@alamitostores.com | Active |
| e30296 | Maintenance Planner | Facilities |   | Support Center, El Paso | e30296@alamitostores.com | Active |
| e39402 | Facilities Director | Facilities |   | Support Center, El Paso | e39402@alamitostores.com | Active |
| e41318 | Car Wash Program Manager | Facilities |   | Support Center, El Paso | e41318@alamitostores.com | Active |
| e20869 | Financial Analyst | Finance |   | Support Center, El Paso | e20869@alamitostores.com | Active |
| e22379 | Controller | Finance |   | Support Center, El Paso | blane@alamitostores.com | Active |
| e25339 | Store Accountant | Finance |   | Support Center, El Paso | e25339@alamitostores.com | Active |
| e29699 | Director, FP&amp;A | Finance |   | Support Center, El Paso | e29699@alamitostores.com | Active |
| e31121 | Store Accounting Manager | Finance |   | Support Center, El Paso | e31121@alamitostores.com | Active |
| e36094 | CFO | Finance |   | Support Center, El Paso | e36094@alamitostores.com | Active |
| e36311 | Treasury Manager | Finance |   | Support Center, El Paso | e36311@alamitostores.com | Active |
| e36662 | Lottery &amp; Money Order Accountant | Finance |   | Support Center, El Paso | e36662@alamitostores.com | Active |
| e37069 | Senior Financial Analyst | Finance |   | Support Center, El Paso | e37069@alamitostores.com | Active |
| e38278 | Store Accountant | Finance |   | Support Center, El Paso | e38278@alamitostores.com | Active |
| e39695 | Financial Analyst | Finance |   | Support Center, El Paso | e39695@alamitostores.com | Disabled |
| e39945 | Store Accountant | Finance |   | Support Center, El Paso | e39945@alamitostores.com | Active |
| e41268 | Accounts Payable Manager | Finance |   | Support Center, El Paso | e41268@alamitostores.com | Active |
| e43884 | Assistant Controller | Finance |   | Support Center, El Paso | e43884@alamitostores.com | Active |
| e43976 | Senior Financial Analyst | Finance |   | Support Center, El Paso | e43976@alamitostores.com | Active |
| e46261 | Internal Auditor | Finance |   | Support Center, El Paso | e46261@alamitostores.com | Active |
| e20127 | Menu &amp; Recipe Coordinator | Foodservice |   | Support Center, El Paso | e20127@alamitostores.com | Active |
| e26188 | Commissary Manager | Foodservice |   | Support Center, El Paso | e26188@alamitostores.com | Active |
| e26591 | Foodservice Analyst | Foodservice |   | Support Center, El Paso | e26591@alamitostores.com | Active |
| e31456 | Director, Foodservice | Foodservice |   | Support Center, El Paso | e31456@alamitostores.com | Active |
| e36502 | Field Foodservice Trainer | Foodservice |   | Support Center, El Paso | e36502@alamitostores.com | Active |
| e37950 | Foodservice Manager, Texas | Foodservice |   | Support Center, El Paso | e37950@alamitostores.com | Active |
| e45794 | Foodservice Manager, New Mexico | Foodservice |   | Support Center, El Paso | e45794@alamitostores.com | Active |
| e21399 | Director, Fuel Pricing &amp; Supply | Fuel |   | Support Center, El Paso | skelly@alamitostores.com | Active |
| e22722 | Fuel Dispatcher | Fuel |   | Support Center, El Paso | e22722@alamitostores.com | Active |
| e23309 | Fuel Supply Manager | Fuel |   | Support Center, El Paso | e23309@alamitostores.com | Active |
| e23626 | Environmental Compliance Manager | Fuel |   | Support Center, El Paso | e23626@alamitostores.com | Active |
| e26251 | Fuel Pricing Analyst | Fuel |   | Support Center, El Paso | e26251@alamitostores.com | Active |
| e33503 | Fuel Accountant | Fuel |   | Support Center, El Paso | e33503@alamitostores.com | Active |
| e40386 | Fuel Dispatcher | Fuel |   | Support Center, El Paso | e40386@alamitostores.com | Active |
| e43744 | Fuel Pricing Analyst | Fuel |   | Support Center, El Paso | e43744@alamitostores.com | Active |
| e47230 | Fuel Pricing Analyst | Fuel |   | Support Center, El Paso | e47230@alamitostores.com | Disabled |
| e21757 | Recruiting Manager | Human Resources |   | Support Center, El Paso | e21757@alamitostores.com | Active |
| e28078 | HR Business Partner | Human Resources |   | Support Center, El Paso | e28078@alamitostores.com | Active |
| e32070 | HR Business Partner | Human Resources |   | Support Center, El Paso | e32070@alamitostores.com | Active |
| e41872 | VP Human Resources | Human Resources |   | Support Center, El Paso | e41872@alamitostores.com | Active |

… (194 more rows in the original file)

## Data\_Dictionary\_v26.1\_v26.2.xlsx

[Open the file](inputs/Data_Dictionary_v26.1_v26.2.xlsx) · Excel workbook, 16 KB

**Sheet: v26.1 (current)**

| Field ID | Field name | Model | Format | Definition | Calculation | Source | Steward | Last revised |
|---|---|---|---|---|---|---|---|---|
| F-0101 | Store Number | M-01 Store Operations | Text | Four-digit store number assigned at opening. Never reused. | - | Store master | Roy Owens | 2024-03-11 |
| F-0102 | District | M-01 Store Operations | Text | Current district, 1 to 8. History follows the store's current district. | - | Store master | Roy Owens | 2024-03-11 |
| F-0103 | InsideSalesAmt | M-01 Store Operations | \$ whole | All sales rung inside the store, net of discounts, refunds and sales tax. Includes merchandise, foodservice and lottery tickets at face value. Excludes fuel. | Merchandise + Foodservice + Lottery at face value | POS | Barbara Lane | 2024-03-11 |
| F-0104 | InsideGPAmt | M-01 Store Operations | \$ whole | InsideSalesAmt less cost of goods. Lottery contributes its sales commission. | InsideSalesAmt - Cost of Goods (lottery cost = face value less commission) | POS, item cost | Barbara Lane | 2024-03-11 |
| F-0105 | InsideMgnPct | M-01 Store Operations | 0.0% | Gross profit as a percent of inside sales, with lottery in both. | InsideGPAmt / InsideSalesAmt | Calculated | Barbara Lane | 2024-03-11 |
| F-0106 | InsideTransCnt | M-01 Store Operations | Count | Register transactions with at least one inside item, lottery tickets included. | Count of transactions with any inside line | POS | Barbara Lane | 2024-03-11 |
| F-0107 | AvgBasket | M-01 Store Operations | \$0.00 | Average inside spend per inside transaction, lottery included. | InsideSalesAmt / InsideTransCnt | Calculated | Steven Goldberg | 2024-03-11 |
| F-0108 | Merchandise Sales (\$) | M-01 Store Operations | \$ whole | Packaged merchandise sales, net of discounts, refunds and sales tax. | Sum of merchandise lines | POS | Steven Goldberg | 2024-03-11 |
| F-0109 | Foodservice Sales (\$) | M-01 Store Operations | \$ whole | Prepared food, roller grill, bakery and dispensed beverage sales, net. | Sum of foodservice lines | POS | Steven Goldberg | 2024-03-11 |
| F-0110 | InsideSalesBudAmt | M-01 Store Operations | \$ whole | Approved 2026 budget for inside sales by store and day, lottery at face value included. | Annual budget spread by day-of-week curve | Budget load | Barbara Lane | 2026-01-18 |
| F-0111 | Inside Sales vs Budget % | M-01 Store Operations | 0.0% | Inside sales over or under budget. | Inside sales / inside sales budget - 1 | Calculated | Barbara Lane | 2024-03-11 |
| F-0112 | Same-Store Flag | M-01 Store Operations | Y/N | Y when the store has been open 12 full calendar months. | Open date test | Store master | Barbara Lane | 2024-06-03 |
| F-0113 | WasteAmt | M-01 Store Operations | \$ whole | Prepared food written off, at cost. | Waste units x item cost | Handheld waste log | Alan Little | 2025-04-14 |
| F-0114 | Store Open Date | M-01 Store Operations | Date | First day of trading. | - | Store master | Roy Owens | 2024-03-11 |
| F-0115 | Store Status | M-01 Store Operations | Text | Open, Closed - remodel, or Closed. | - | Store master | Roy Owens | 2024-03-11 |
| F-0116 | Car Wash Sales (\$) | M-01 Store Operations | \$ whole | Car wash sales, net of tax. Not part of inside sales. | Sum of car wash lines | POS | Roy Owens | 2024-03-11 |
| F-0117 | Car Washes Sold | M-01 Store Operations | Count | Washes sold, including those bundled with fuel. | Count | POS | Roy Owens | 2024-03-11 |
| F-0118 | LegacyRegionCd | M-01 Store Operations | Text | Region code in use before the 2024 move to eight districts. | - | Store master | Roy Owens | 2024-03-11 |
| F-0119 | Shrink (\$) | M-01 Store Operations | \$ whole | Book inventory less counted inventory, at retail. | Book - count | Inventory counts | Alan Little | 2024-03-11 |
| F-0120 | Last Inventory Date | M-01 Store Operations | Date | Date of the most recent full count. | - | Inventory counts | Alan Little | 2024-03-11 |
| F-0121 | Shrink % | M-01 Store Operations | 0.00% | Shrink dollars as pct of merch sales since the last count. | Shrink (\$) / Merchandise Sales (\$) | Calculated | Alan Little | 2024-03-11 |
| F-0122 | Safe Drops | M-01 Store Operations | Count | Number of drops to the smart safe. | Count | Smart safe feed | Alan Little | 2024-03-11 |
| F-0123 | Voids and No-Sales | M-01 Store Operations | Count | Voided transactions and no-sale drawer openings. | Count | POS | Alan Little | 2024-03-11 |
| F-0124 | Cash Over/Short (\$) | M-01 Store Operations | \$0.00 | Over/short = counted cash less POS expected cash. | Counted - expected | Smart safe feed, POS | Alan Little | 2026-01-18 |
| F-0201 | GalSold | M-02 Fuel | Gallons | Gallons dispensed through company pumps, all grades and diesel. | Sum of pump gallons | POS | Scott Kelly | 2024-03-11 |
| F-0202 | FuelMgnCPG | M-02 Fuel | 0.0 cents | Fuel margin per gallon after product cost, freight and fuel taxes, before card fees. | (Fuel revenue - product cost - freight - fuel taxes) / gallons | POS, supplier invoices | Scott Kelly | 2024-03-11 |
| F-0203 | TransportCst | M-02 Fuel | \$ whole | Freight paid to move fuel from terminal to store. | Sum of carrier invoices | Carrier invoices | Scott Kelly | 2024-03-11 |
| F-0204 | Fuel Grade | M-02 Fuel | Text | Regular, Midgrade, Premium, Diesel, DEF. | - | POS | Scott Kelly | 2024-03-11 |
| F-0205 | Street Price (\$/gal) | M-02 Fuel | \$0.000 | Posted price per gallon at close of day. | - | Price sign system | Scott Kelly | 2024-03-11 |
| F-0206 | Competitor Price (\$/gal) | M-02 Fuel | \$0.000 | Latest surveyed price at assigned competitor sites. | Latest survey | Price survey | Scott Kelly | 2024-03-11 |
| F-0207 | Rack Price (\$/gal) | M-02 Fuel | \$0.0000 | Average terminal rack price for the day, by terminal and grade. | Daily average | Rack price feed | Scott Kelly | 2025-01-20 |
| F-0208 | RackPriceOld | M-02 Fuel | \$0.0000 | Rack price from the feed replaced in January 2025. Not updated since. | - | Retired feed | Scott Kelly | 2025-01-20 |
| F-0209 | Tank Ullage (gal) | M-02 Fuel | Gallons | Room left in tank up to 90 pct. | 90% of capacity - measured volume | Tank gauges | Scott Kelly | 2024-03-11 |
| F-0210 | Hours to Run-Out | M-02 Fuel | 0.0 | Hours of supply left at the average rate of the same weekday over four weeks. | Measured volume / average hourly gallons | Tank gauges, POS | Scott Kelly | 2026-01-18 |
| F-0211 | Fuel Revenue (\$) | M-02 Fuel | \$ whole | Pump sales including fuel taxes, net of loyalty cents-off. | Sum of fuel lines | POS | Scott Kelly | 2024-03-11 |
| F-0301 | Item Number | M-03 Merchandising | Text | Price book item number. | - | Price book | Steven Goldberg | 2024-03-11 |
| F-0302 | Category | M-03 Merchandising | Text | Price book category, level 2. | - | Price book | Steven Goldberg | 2024-03-11 |
| F-0303 | Unit Retail (\$) | M-03 Merchandising | \$0.00 | Current price book retail. | - | Price book | Steven Goldberg | 2024-03-11 |
| F-0304 | Unit Cost (\$) | M-03 Merchandising | \$0.0000 | Current landed cost, net of off-invoice allowances. | - | Price book | Steven Goldberg | 2024-03-11 |
| F-0305 | Promo Lift % | M-03 Merchandising | 0.0% | Units in promotion weeks against the average of the four weeks before. | Promo units / base units - 1 | Calculated | Steven Goldberg | 2024-03-11 |
| F-0306 | Authorized Items | M-03 Merchandising | Count | Items on the store's planogram. | Count | Planogram file | Steven Goldberg | 2024-03-11 |
| F-0307 | Out-of-Stock Days | M-03 Merchandising | Count | Days an authorized item had zero on hand at close. | Count | Perpetual inventory | Steven Goldberg | 2025-09-15 |
| F-0308 | Delivery Type | M-03 Merchandising | Text | DSD or Warehouse. | - | Vendor master | Steven Goldberg | 2024-03-11 |
| F-0309 | Vendor | M-03 Merchandising | Text | Vendor name as set up in accounts payable. | - | Vendor master | Barbara Lane | 2024-03-11 |
| F-0401 | Labor Hours | M-04 Workforce | 0.0 | Hours worked from timeclock shifts, including overtime and training. | Sum of shift hours | Timeclock | Alan Little | 2024-03-11 |
| F-0402 | Overtime Hours | M-04 Workforce | 0.0 | Hours over 40 in the Monday to Sunday work week. | Sum | Timeclock | Alan Little | 2024-03-11 |
| F-0403 | Inside Sales per Labor Hour (\$) | M-04 Workforce | \$0.00 | Inside sales divided by labor hours. | Inside sales / Labor Hours | Calculated | Alan Little | 2024-03-11 |
| F-0404 | Scheduled Hours | M-04 Workforce | 0.0 | Hours on the posted schedule. | Sum | Scheduling system | Alan Little | 2024-03-11 |
| F-0405 | Turnover % | M-04 Workforce | 0.0% | Separations over the last 12 months as a percent of average headcount. | Separations / average headcount | HR system | Alan Little | 2026-01-18 |
| F-0406 | Open Positions | M-04 Workforce | Count | Approved positions not filled. | Count | HR system | Alan Little | 2024-03-11 |
| F-0501 | Account | M-05 Finance | Text | General ledger account number. | - | General ledger | Barbara Lane | 2024-03-11 |
| F-0502 | GL Amount (\$) | M-05 Finance | \$ whole | Posted ledger amount for the period. | Sum | General ledger | Barbara Lane | 2024-03-11 |
| F-0503 | GL Budget (\$) | M-05 Finance | \$ whole | Approved budget by ledger account. | Sum | Budget load | Barbara Lane | 2024-03-11 |
| F-0504 | Store Contribution (\$) | M-05 Finance | \$ whole | Store profit before Support Center allocation. | Sum of store accounts | General ledger | Barbara Lane | 2024-03-11 |
| F-0505 | Card Fees, All Tender (\$) | M-05 Finance | \$ whole | Processor and network fees, fuel and inside together. | Sum | Processor statements | Barbara Lane | 2024-03-11 |
| F-0506 | Tender Type | M-05 Finance | Text | Cash, credit, debit, fleet, EBT, mobile. | - | POS | Barbara Lane | 2024-03-11 |

**Sheet: v26.2 (live 2-22-26)**

| Field ID | Field name | Model | Format | Definition | Calculation | Source | Steward | Last revised |
|---|---|---|---|---|---|---|---|---|
| F-0101 | Store Number | M-01 Store Operations | Text | Four-digit store number assigned at opening. Never reused. | - | Store master | Roy Owens | 2024-03-11 |
| F-0102 | District | M-01 Store Operations | Text | Current district, 1 to 8. History follows the store's current district. | - | Store master | Roy Owens | 2024-03-11 |
| F-0103 | Inside Sales (\$) | M-01 Store Operations | \$ whole | All merchandise and foodservice sales rung inside the store, net of discounts, refunds and sales tax. Excludes lottery tickets and fuel. | Merchandise Sales + Foodservice Sales | POS | Barbara Lane | 2026-02-22 |
| F-0104 | Inside Gross Profit (\$) | M-01 Store Operations | \$ whole | Inside Sales less cost of goods. Lottery commission is not included; it is in Other Store Income. | Inside Sales - Cost of Goods | POS, item cost | Barbara Lane | 2026-02-22 |
| F-0105 | Inside Margin % | M-01 Store Operations | 0.0% | Inside Gross Profit as a percent of Inside Sales. Lottery is in neither. | Inside Gross Profit / Inside Sales | Calculated | Barbara Lane | 2026-02-22 |
| F-0106 | Inside Transactions | M-01 Store Operations | Count | Register transactions with at least one merchandise or foodservice item. A ticket with lottery only, or lottery and fuel only, does not count. | Count of transactions with any merchandise or foodservice line | POS | Barbara Lane | 2026-02-22 |
| F-0107 | Average Basket (\$) | M-01 Store Operations | \$0.00 | Average Inside Sales per Inside Transaction. Lottery excluded from both. | Inside Sales / Inside Transactions | Calculated | Steven Goldberg | 2026-02-22 |
| F-0108 | Merchandise Sales (\$) | M-01 Store Operations | \$ whole | Packaged merchandise sales, net of discounts, refunds and sales tax. | Sum of merchandise lines | POS | Steven Goldberg | 2024-03-11 |
| F-0109 | Foodservice Sales (\$) | M-01 Store Operations | \$ whole | Prepared food, roller grill, bakery and dispensed beverage sales, net. | Sum of foodservice lines | POS | Steven Goldberg | 2024-03-11 |
| F-0110 | Inside Sales Budget (\$) | M-01 Store Operations | \$ whole | Approved 2026 budget for Inside Sales by store and day, re-cut to exclude lottery. | Annual budget less lottery plan, spread by day-of-week curve | Budget load | Barbara Lane | 2026-02-22 |
| F-0111 | Inside Sales vs Budget % | M-01 Store Operations | 0.0% | Inside sales over or under budget. | Inside sales / inside sales budget - 1 | Calculated | Barbara Lane | 2024-03-11 |
| F-0112 | Same-Store Flag | M-01 Store Operations | Y/N | Y when the store has been open 12 full calendar months. | Open date test | Store master | Barbara Lane | 2024-06-03 |
| F-0113 | Foodservice Waste at Cost (\$) | M-01 Store Operations | \$ whole | Prepared food written off, at cost. | Waste units x item cost | Handheld waste log | Alan Little | 2026-02-22 |
| F-0114 | Store Open Date | M-01 Store Operations | Date | First day of trading. | - | Store master | Roy Owens | 2024-03-11 |
| F-0115 | Store Status | M-01 Store Operations | Text | Open, Closed - remodel, or Closed. | - | Store master | Roy Owens | 2024-03-11 |
| F-0116 | Car Wash Sales (\$) | M-01 Store Operations | \$ whole | Car wash sales, net of tax. Not part of inside sales. | Sum of car wash lines | POS | Roy Owens | 2024-03-11 |
| F-0117 | Car Washes Sold | M-01 Store Operations | Count | Washes sold, including those bundled with fuel. | Count | POS | Roy Owens | 2024-03-11 |
| F-0119 | Shrink (\$) | M-01 Store Operations | \$ whole | Book inventory less counted inventory, at retail. | Book - count | Inventory counts | Alan Little | 2024-03-11 |
| F-0120 | Last Inventory Date | M-01 Store Operations | Date | Date of the most recent full count. | - | Inventory counts | Alan Little | 2024-03-11 |
| F-0121 | Shrink % | M-01 Store Operations | 0.00% | Shrink dollars as a percent of merchandise sales since the last full count. | Shrink (\$) / Merchandise Sales (\$) | Calculated | Alan Little | 2026-02-22 |
| F-0122 | Safe Drops | M-01 Store Operations | Count | Number of drops to the smart safe. | Count | Smart safe feed | Alan Little | 2024-03-11 |
| F-0123 | Voids and No-Sales | M-01 Store Operations | Count | Voided transactions and no-sale drawer openings. | Count | POS | Alan Little | 2024-03-11 |
| F-0124 | Cash Over/Short (\$) | M-01 Store Operations | \$0.00 | Cash counted less the cash the register expected. A positive figure is over. | Counted - expected | Smart safe feed, POS | Alan Little | 2026-02-22 |
| F-0125 | Lottery Sales, Face Value (\$) | M-01 Store Operations | \$ whole | Lottery tickets sold, at the price printed on the ticket. Not part of Inside Sales. | Sum of lottery lines | POS | Barbara Lane | 2026-02-22 |
| F-0126 | Other Store Income (\$) | M-01 Store Operations | \$ whole | Lottery commission, money order fees and ATM fees earned by the store. | Sum | POS, lottery settlement, ATM statements | Barbara Lane | 2026-02-22 |
| F-0127 | Daypart | M-01 Store Operations | Text | Time of sale, store local time: Overnight 10 p.m.-5 a.m., Morning 5-10 a.m., Midday 10 a.m.-2 p.m., Afternoon 2-6 p.m., Evening 6-10 p.m. | - | POS time stamp | Roy Owens | 2026-02-22 |
| F-0128 | Waste Reason | M-01 Store Operations | Text | Why prepared food was written off: Expired, Over-prep, Damaged, Equipment failure, Not recorded. | - | Handheld waste log | Alan Little | 2026-02-22 |
| F-0201 | Gallons Sold | M-02 Fuel | Gallons | Gallons dispensed through company pumps, all grades and diesel. | Sum of pump gallons | POS | Scott Kelly | 2026-02-22 |
| F-0202 | Fuel Margin, Gross (CPG) | M-02 Fuel | 0.0 cents | Fuel margin per gallon after product cost, freight and fuel taxes, before card fees. | (Fuel revenue - product cost - freight - fuel taxes) / gallons | POS, supplier invoices | Scott Kelly | 2026-02-22 |
| F-0203 | Freight Cost (\$) | M-02 Fuel | \$ whole | Freight paid to move fuel from terminal to store. | Sum of carrier invoices | Carrier invoices | Scott Kelly | 2026-02-22 |
| F-0204 | Fuel Grade | M-02 Fuel | Text | Regular, Midgrade, Premium, Diesel, DEF. | - | POS | Scott Kelly | 2024-03-11 |
| F-0205 | Street Price (\$/gal) | M-02 Fuel | \$0.000 | Posted price per gallon at close of day. | - | Price sign system | Scott Kelly | 2024-03-11 |
| F-0206 | Competitor Price (\$/gal) | M-02 Fuel | \$0.000 | Latest surveyed price at assigned competitor sites. | Latest survey | Price survey | Scott Kelly | 2024-03-11 |
| F-0207 | Rack Price (\$/gal) | M-02 Fuel | \$0.0000 | Average terminal rack price for the day, by terminal and grade. | Daily average | Rack price feed | Scott Kelly | 2025-01-20 |
| F-0209 | Tank Ullage (gal) | M-02 Fuel | Gallons | Gallons that can still be delivered before the tank reaches 90% of capacity. | 90% of capacity - measured volume | Tank gauges | Scott Kelly | 2026-02-22 |
| F-0210 | Hours to Run-Out | M-02 Fuel | 0.0 | Hours of supply left at the average rate of the same weekday over four weeks. | Measured volume / average hourly gallons | Tank gauges, POS | Scott Kelly | 2026-01-18 |
| F-0211 | Fuel Revenue (\$) | M-02 Fuel | \$ whole | Pump sales including fuel taxes, net of loyalty cents-off. | Sum of fuel lines | POS | Scott Kelly | 2024-03-11 |
| F-0212 | Card Fees on Fuel (\$) | M-02 Fuel | \$ whole | Processor and network fees on fuel bought by card. Latest week estimated until fees post. | Sum of posted fees; trailing four-week rate until posted | Processor statements | Scott Kelly | 2026-02-22 |
| F-0213 | Fuel Margin, Net of Card Fees (CPG) | M-02 Fuel | 0.0 cents | Fuel Margin, Gross less card fees on fuel, per gallon. | Fuel Margin, Gross - (Card Fees on Fuel / Gallons Sold) | Calculated | Scott Kelly | 2026-02-22 |
| F-0301 | Item Number | M-03 Merchandising | Text | Price book item number. | - | Price book | Steven Goldberg | 2024-03-11 |
| F-0302 | Category | M-03 Merchandising | Text | Price book category, level 2. | - | Price book | Steven Goldberg | 2024-03-11 |
| F-0303 | Unit Retail (\$) | M-03 Merchandising | \$0.00 | Current price book retail. | - | Price book | Steven Goldberg | 2024-03-11 |
| F-0304 | Unit Cost (\$) | M-03 Merchandising | \$0.0000 | Current landed cost, net of off-invoice allowances. | - | Price book | Steven Goldberg | 2024-03-11 |
| F-0305 | Promo Lift % | M-03 Merchandising | 0.0% | Units in promotion weeks against the average of the four weeks before. | Promo units / base units - 1 | Calculated | Steven Goldberg | 2024-03-11 |
| F-0306 | Authorized Items | M-03 Merchandising | Count | Items on the store's planogram. | Count | Planogram file | Steven Goldberg | 2024-03-11 |
| F-0307 | Out-of-Stock Days | M-03 Merchandising | Count | Days an authorized item had zero on hand at close. | Count | Perpetual inventory | Steven Goldberg | 2025-09-15 |
| F-0308 | Delivery Type | M-03 Merchandising | Text | DSD or Warehouse. | - | Vendor master | Steven Goldberg | 2024-03-11 |
| F-0309 | Vendor | M-03 Merchandising | Text | Vendor name as set up in accounts payable. | - | Vendor master | Barbara Lane | 2024-03-11 |
| F-0310 | Cases Ordered | M-03 Merchandising | Count | Cases on purchase orders due in the week. | Sum | Purchase orders | Steven Goldberg | 2026-02-22 |
| F-0311 | Cases Received | M-03 Merchandising | Count | Cases received against those orders within two days of the due date. | Sum | Receiving | Steven Goldberg | 2026-02-22 |
| F-0312 | Vendor Fill Rate % | M-03 Merchandising | 0.0% | Cases received as a percent of cases ordered. | Cases Received / Cases Ordered | Calculated | Steven Goldberg | 2026-02-22 |
| F-0401 | Labor Hours | M-04 Workforce | 0.0 | Hours worked from timeclock shifts, including overtime and training. | Sum of shift hours | Timeclock | Alan Little | 2024-03-11 |
| F-0402 | Overtime Hours | M-04 Workforce | 0.0 | Hours over 40 in the Monday to Sunday work week. | Sum | Timeclock | Alan Little | 2024-03-11 |
| F-0403 | Inside Sales per Labor Hour (\$) | M-04 Workforce | \$0.00 | Inside sales divided by labor hours. | Inside sales / Labor Hours | Calculated | Alan Little | 2024-03-11 |
| F-0404 | Scheduled Hours | M-04 Workforce | 0.0 | Hours on the posted schedule. | Sum | Scheduling system | Alan Little | 2024-03-11 |
| F-0405 | Turnover % | M-04 Workforce | 0.0% | Separations over the last 12 months as a percent of average headcount. | Separations / average headcount | HR system | Alan Little | 2026-01-18 |
| F-0406 | Open Positions | M-04 Workforce | Count | Approved positions not filled. | Count | HR system | Alan Little | 2024-03-11 |
| F-0501 | Account | M-05 Finance | Text | General ledger account number. | - | General ledger | Barbara Lane | 2024-03-11 |
| F-0502 | GL Amount (\$) | M-05 Finance | \$ whole | Posted ledger amount for the period. | Sum | General ledger | Barbara Lane | 2024-03-11 |

… (4 more rows in the original file)

## Parallel\_Run\_Inside\_Sales\_Nov25-Jan26.csv

[Open the file](inputs/Parallel_Run_Inside_Sales_Nov25-Jan26.csv) · CSV table, 33 KB

| month | store | district | district\_name | store\_status | inside\_sales\_v26\_1 | inside\_sales\_v26\_2 | inside\_gp\_v26\_1 | inside\_gp\_v26\_2 | inside\_trans\_v26\_1 | inside\_trans\_v26\_2 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2025-11 | 1001 | 1 | El Paso East | Open | 177363 | 154750 | 57678 | 56547 | 19999 | 18679 |
| 2025-11 | 1003 | 3 | El Paso West &amp; Upper Valley | Open | 156996 | 147958 | 54555 | 54103 | 19969 | 19262 |
| 2025-11 | 1005 | 2 | El Paso Central | Open | 165092 | 150412 | 53384 | 52650 | 18698 | 17851 |
| 2025-11 | 1006 | 4 | Las Cruces | Open | 160630 | 152639 | 50333 | 49854 | 18897 | 18374 |
| 2025-11 | 1008 | 5 | Alamogordo &amp; Ruidoso | Open | 117898 | 110163 | 40094 | 39630 | 14088 | 13551 |
| 2025-11 | 1010 | 4 | Las Cruces | Open | 164767 | 155545 | 58114 | 57561 | 20868 | 20154 |
| 2025-11 | 1011 | 5 | Alamogordo &amp; Ruidoso | Open | 162031 | 152665 | 56006 | 55444 | 20111 | 19280 |
| 2025-11 | 1012 | 6 | Carlsbad &amp; Hobbs | Open | 224947 | 213101 | 76329 | 75618 | 24304 | 23454 |
| 2025-11 | 1013 | 4 | Las Cruces | Open | 191312 | 174617 | 61848 | 60846 | 21544 | 20663 |
| 2025-11 | 1014 | 7 | Midland &amp; Odessa | Open | 226057 | 202627 | 75736 | 74564 | 27070 | 25940 |
| 2025-11 | 1015 | 5 | Alamogordo &amp; Ruidoso | Open | 105437 | 101337 | 36845 | 36599 | 13275 | 12928 |
| 2025-11 | 1016 | 1 | El Paso East | Open | 166395 | 154607 | 57572 | 56983 | 19500 | 18720 |
| 2025-11 | 1017 | 2 | El Paso Central | Open | 137818 | 127509 | 44482 | 43967 | 17958 | 17058 |
| 2025-11 | 1018 | 7 | Midland &amp; Odessa | Open | 256149 | 228661 | 84544 | 83170 | 28137 | 26424 |
| 2025-11 | 1019 | 7 | Midland &amp; Odessa | Open | 259754 | 235060 | 86593 | 85358 | 28698 | 26793 |
| 2025-11 | 1020 | 7 | Midland &amp; Odessa | Open | 313639 | 286829 | 103837 | 102497 | 38874 | 37007 |
| 2025-11 | 1022 | 3 | El Paso West &amp; Upper Valley | Open | 210794 | 199232 | 71688 | 71110 | 24990 | 24097 |
| 2025-11 | 1023 | 2 | El Paso Central | Open | 224373 | 203124 | 71552 | 70490 | 22604 | 21593 |
| 2025-11 | 1024 | 1 | El Paso East | Open | 177716 | 162691 | 60796 | 60045 | 19769 | 18753 |
| 2025-11 | 1026 | 4 | Las Cruces | Open | 239049 | 230325 | 82520 | 81997 | 28339 | 27724 |
| 2025-11 | 1027 | 1 | El Paso East | Open | 236321 | 222322 | 78190 | 77490 | 27214 | 26352 |
| 2025-11 | 1028 | 2 | El Paso Central | Open | 154869 | 143924 | 52947 | 52400 | 18046 | 17268 |
| 2025-11 | 1029 | 7 | Midland &amp; Odessa | Open | 242647 | 225505 | 82992 | 82135 | 27324 | 26080 |
| 2025-11 | 1033 | 6 | Carlsbad &amp; Hobbs | Open | 166017 | 155235 | 51876 | 51229 | 15549 | 14944 |
| 2025-11 | 1034 | 1 | El Paso East | Open | 260440 | 226449 | 82851 | 81151 | 25994 | 24288 |
| 2025-11 | 1035 | 1 | El Paso East | Open | 146652 | 130207 | 47623 | 46801 | 16743 | 15820 |
| 2025-11 | 1036 | 3 | El Paso West &amp; Upper Valley | Open | 193995 | 181534 | 64997 | 64374 | 20851 | 19898 |
| 2025-11 | 1037 | 3 | El Paso West &amp; Upper Valley | Open | 167658 | 152122 | 57916 | 57139 | 19225 | 18379 |
| 2025-11 | 1038 | 6 | Carlsbad &amp; Hobbs | Open | 178682 | 167692 | 61109 | 60450 | 20682 | 19946 |
| 2025-11 | 1039 | 8 | Pecos &amp; Fort Stockton | Open | 250727 | 236376 | 84967 | 84249 | 27900 | 26878 |
| 2025-11 | 1040 | 7 | Midland &amp; Odessa | Open | 236433 | 209671 | 82951 | 81613 | 31747 | 29711 |
| 2025-11 | 1042 | 3 | El Paso West &amp; Upper Valley | Open | 278411 | 261594 | 94719 | 93878 | 31808 | 30671 |
| 2025-11 | 1044 | 3 | El Paso West &amp; Upper Valley | Open | 201150 | 182824 | 60855 | 59939 | 22415 | 21341 |
| 2025-11 | 1045 | 1 | El Paso East | Open | 165994 | 145544 | 54019 | 52997 | 18984 | 17805 |
| 2025-11 | 1046 | 8 | Pecos &amp; Fort Stockton | Open | 347195 | 323516 | 112893 | 111709 | 37594 | 36179 |
| 2025-11 | 1047 | 6 | Carlsbad &amp; Hobbs | Open | 181618 | 167630 | 62154 | 61315 | 22113 | 21157 |
| 2025-11 | 1048 | 7 | Midland &amp; Odessa | Open | 295775 | 267559 | 92197 | 90786 | 31707 | 30209 |
| 2025-11 | 1050 | 2 | El Paso Central | Open | 147187 | 130662 | 45726 | 44900 | 14950 | 13927 |
| 2025-11 | 1051 | 7 | Midland &amp; Odessa | Open | 343175 | 315263 | 104606 | 103210 | 35081 | 33398 |
| 2025-11 | 1052 | 8 | Pecos &amp; Fort Stockton | Open | 293172 | 283314 | 106281 | 105788 | 35381 | 34675 |
| 2025-11 | 1053 | 2 | El Paso Central | Open | 155572 | 141264 | 51728 | 51013 | 18977 | 18036 |
| 2025-11 | 1054 | 6 | Carlsbad &amp; Hobbs | Open | 269643 | 247103 | 89265 | 87913 | 31646 | 29949 |
| 2025-11 | 1055 | 5 | Alamogordo &amp; Ruidoso | Open | 149603 | 140896 | 50615 | 50093 | 16874 | 16282 |
| 2025-11 | 1057 | 6 | Carlsbad &amp; Hobbs | Open | 263756 | 241718 | 89509 | 88187 | 30232 | 28940 |
| 2025-11 | 1058 | 3 | El Paso West &amp; Upper Valley | Open | 246636 | 229367 | 78584 | 77721 | 25336 | 24137 |
| 2025-11 | 1059 | 3 | El Paso West &amp; Upper Valley | Open | 197365 | 185496 | 65221 | 64628 | 19300 | 18706 |
| 2025-11 | 1060 | 5 | Alamogordo &amp; Ruidoso | Open | 208241 | 197609 | 69372 | 68734 | 24120 | 23380 |
| 2025-11 | 1061 | 6 | Carlsbad &amp; Hobbs | Open | 200089 | 182756 | 64723 | 63683 | 23013 | 22039 |
| 2025-11 | 1065 | 7 | Midland &amp; Odessa | Open | 282551 | 267830 | 95841 | 95105 | 36740 | 35654 |
| 2025-11 | 1066 | 8 | Pecos &amp; Fort Stockton | Open | 271834 | 261105 | 89989 | 89453 | 35615 | 34628 |
| 2025-11 | 1067 | 6 | Carlsbad &amp; Hobbs | Open | 206171 | 187404 | 63059 | 61933 | 21393 | 20287 |
| 2025-11 | 1070 | 7 | Midland &amp; Odessa | Open | 368357 | 332520 | 120271 | 118479 | 42070 | 39648 |
| 2025-11 | 1071 | 7 | Midland &amp; Odessa | Open | 369418 | 328343 | 119431 | 117377 | 44347 | 42046 |
| 2025-11 | 1072 | 1 | El Paso East | Open | 242249 | 211175 | 78768 | 77214 | 26191 | 24391 |
| 2025-11 | 1073 | 6 | Carlsbad &amp; Hobbs | Open | 255613 | 240016 | 83825 | 82889 | 27981 | 26924 |
| 2025-11 | 1074 | 2 | El Paso Central | Open | 141666 | 131522 | 50145 | 49638 | 15633 | 15016 |
| 2025-11 | 1075 | 2 | El Paso Central | Open | 160630 | 137386 | 46659 | 45497 | 16858 | 15800 |
| 2025-11 | 1076 | 4 | Las Cruces | Open | 196125 | 185143 | 65658 | 64999 | 19152 | 18564 |
| 2025-11 | 1077 | 6 | Carlsbad &amp; Hobbs | Open | 216297 | 201469 | 74937 | 74047 | 26994 | 26026 |

… (384 more rows in the original file)

## RE\_BI-1412\_approval\_to\_announce.eml

[Open the file](inputs/RE_BI-1412_approval_to_announce.eml) · email, 3 KB

```
From: Barbara Lane <blane@alamitostores.com>
To: Julie Larson <jlarson@alamitostores.com>
Cc: Emma Tidwell <etidwell@alamitostores.com>, Roy Owens <rowens@alamitostores.com>
Date: Mon, 09 Feb 2026 14:36:00 -0700
Subject: RE: BI-1412 Inside Sales without lottery: approval to announce

Julie,

I have checked the November to January parallel run against the ledger and
it ties. Approved to announce, on these conditions.

1. It is a change of definition, effective February 22, with history
restated back to January 1, 2024. It is not a correction and nobody is to
call it one. The ledger and our lender reporting are not affected. Anything
before 2024 is not restated and should not be set beside the new figures.

2. The reason, in one sentence: the ledger has always booked lottery at our
commission only, and from now on Inside Sales in the portal will match
merchandise plus foodservice on the Monthly Store P&L.

3. No dollar figures and no margin levels in anything that goes out, for the
company or for a district. Percent changes, and point changes for margin,
are fine. This goes to every store.

4. The 2026 Inside Sales budget has been re-cut on the same basis and loads
in the same release. Performance against budget stays like for like. Please
say so, because it is the first thing the district managers will ask.

5. First-quarter 2026 store and district bonuses will be paid on the old
definition, from an extract Finance is holding. Second quarter moves to the
new one. HR has agreed this.

Roy's worry is a fair one: district managers will see margin go up by better
than two points overnight and think they had a great month, or see sales
drop and think the opposite. Put the January effect by district where they
cannot miss it, and say plainly that no store sold more or less than it did
the day before.

Barbara

Barbara Lane
Controller, Alamito Stores, LP
Support Center, El Paso, TX | ext. 2105


-----Original Message-----
From: Julie Larson <jlarson@alamitostores.com>
Sent: Friday, February 6, 2026 10:12 AM
To: Barbara Lane <blane@alamitostores.com>
Cc: Emma Tidwell <etidwell@alamitostores.com>; Roy Owens
<rowens@alamitostores.com>
Subject: BI-1412 Inside Sales without lottery: approval to announce

Barbara,

The parallel run for November, December and January is finished, store by
store, old definition beside new. The file is on the ticket. May we announce
this in the February 17 bulletin, and is there anything you need it to say
or not say?

Julie
```

## Report\_Catalog.xlsx

[Open the file](inputs/Report_Catalog.xlsx) · Excel workbook, 9 KB

**Sheet: Reports**

| Report ID | Report name | Platform | Data model | Owner | Audience | Refresh / run (MT) | Status | Shows Inside Sales measures (F-0103 to F-0107) | Content |
|---|---|---|---|---|---|---|---|---|---|
| R-101 | District Daily Flash | Power BI | M-01 Store Operations | Roy Owens | District managers, stores (own store), Store Ops, executives | Daily 5:30 a.m. | Active | Y | Yesterday's Inside Sales, Inside Margin %, Average Basket and gallons by store, against budget |
| R-102 | Store Scorecard | Power BI | M-01 Store Operations | Roy Owens | Stores, district managers | Daily 5:30 a.m. | Active | Y | One-page store view: Inside Sales, Inside Transactions, Average Basket, waste, cash, labor |
| R-104 | Monthly Store P&amp;L | Power BI | M-05 Finance | Barbara Lane | District managers, Finance | Monthly, business day 6 | Active | N | Ledger-based profit and loss by store. Lottery booked at commission |
| R-107 | Same-Store Sales Trend | Power BI | M-01 Store Operations | Barbara Lane | Finance, executives | Weekly, Monday | Active | Y | Inside Sales growth, stores open 12 months or more |
| R-110 | Promotion Results | Power BI | M-03 Merchandising | Steven Goldberg | Category Management, Marketing | Weekly, Tuesday | Active | N | Units and lift by promotion |
| R-118 | Category Performance | Power BI | M-01 Store Operations | Steven Goldberg | Category Management, district managers | Daily 5:30 a.m. | Active | Y | Inside Sales, Inside Gross Profit and share of Inside Sales by category; Rank page by district |
| R-121 | Price Book Exceptions | Power BI | M-03 Merchandising | Steven Goldberg | Category Management | Daily 5:30 a.m. | Active | N | Items with retail below cost or no cost |
| R-126 | Planogram &amp; Out-of-Stocks | Power BI | M-03 Merchandising | Steven Goldberg | Category Management, Supply Chain | Daily 5:30 a.m. | Active | N | Authorized items with zero on hand |
| R-130 | Vendor Fill Rate | Power BI | M-03 Merchandising | Steven Goldberg | Category Management, Supply Chain, Finance, district managers | Weekly, Tuesday 6:00 a.m. | Launches 2/22/2026 | N | Cases received against ordered by vendor |
| R-204 | Fuel Volume &amp; Margin | Power BI | M-02 Fuel | Scott Kelly | Fuel, district managers | Daily 7:00 a.m. | Active | N | Gallons and margin by store and grade; Daily and Weekly pages |
| R-207 | Competitor Price Survey | Power BI | M-02 Fuel | Scott Kelly | Fuel | Hourly | Active | N | Street price against assigned competitors |
| R-210 | Tank Inventory &amp; Run-Out | Power BI | M-02 Fuel | Scott Kelly | Fuel, Supply Chain | Every 30 minutes | Active | N | Ullage and hours to run-out by tank |
| R-215 | Freight &amp; Terminal | Power BI | M-02 Fuel | Scott Kelly | Fuel, Finance | Daily 7:00 a.m. | Active | N | Freight by carrier and terminal |
| R-305 | Shrink &amp; Waste | Power BI | M-01 Store Operations | Alan Little | Loss Prevention, Foodservice, district managers, stores (own store) | Daily 5:30 a.m. | Active | N | Shrink by count cycle; Waste page by item and store |
| R-308 | Cash Over/Short | Power BI | M-01 Store Operations | Alan Little | Loss Prevention, Finance, stores | Daily 5:30 a.m. | Active | N | Over/short, voids, safe drops |
| R-410 | Labor Hours to Sales | Power BI | M-04 Workforce | Alan Little | District managers, Workforce Planning | Daily 5:30 a.m. | Active | Y | Labor Hours and Inside Sales per Labor Hour by store |
| R-412 | Turnover &amp; Staffing | Power BI | M-04 Workforce | Alan Little | HR, district managers | Weekly, Monday | Active | N | Turnover and open positions |
| R-501 | Ledger Budget vs Actual | Power BI | M-05 Finance | Barbara Lane | Finance, executives | Monthly, business day 6 | Active | N | Ledger accounts against budget |
| R-505 | Card Fees &amp; Tender Mix | Power BI | M-05 Finance | Barbara Lane | Finance, Fuel | Weekly, Wednesday | Active | N | Processor fees by tender, all sales |
| R-601 | Executive Monthly | Power BI | M-01, M-02 | Emma Tidwell | Executives | Monthly, business day 4 | Active | Y | Inside Sales, Inside Margin %, gallons, fuel margin, stores open |
| R-605 | Car Wash Performance | Power BI | M-01 Store Operations | Roy Owens | Store Ops, Facilities | Daily 5:30 a.m. | Active | N | Car wash sales and downtime |
| L-009 | Lottery Settlement | Legacy (SSRS) | Direct to POS | Barbara Lane | Finance, stores | Weekly, Wednesday | Active - stays in service | N | Tickets sold, cashes, commission and draft by store |
| L-014 | Daily Inside Sales by Store | Legacy (SSRS) | Direct to POS | Roy Owens | District managers, stores | Daily 5:45 a.m. | Retires 3/31/2026 | Y | Replaced by R-101 |
| L-022 | Fuel Gallons &amp; Margin Weekly | Legacy (SSRS) | Direct to fuel system | Scott Kelly | Fuel, district managers | Weekly, Monday 7:00 a.m. | Retires 3/31/2026 | N | Replaced by R-204 |
| L-031 | Waste Log Summary | Legacy (SSRS) | Direct to waste log | Roy Owens | Foodservice, stores | Weekly, Monday 7:00 a.m. | Retires 3/31/2026 | N | Replaced by R-305 |
| L-037 | Category Rank by District | Legacy (SSRS) | Direct to POS | Steven Goldberg | Category Management, district managers | Weekly, Monday 7:00 a.m. | Retires 3/31/2026 | Y | Replaced by R-118 |
| L-045 | Money Order Reconciliation | Legacy (SSRS) | Direct to POS | Barbara Lane | Finance | Daily 5:45 a.m. | Active - stays in service | N | Money orders sold and remitted |
| L-050 | Tank Compliance Log | Legacy (SSRS) | Direct to tank gauges | Scott Kelly | Fuel, Facilities | Monthly, day 2 | Active - stays in service | N | Monthly release-detection record by tank |

**Sheet: Models**

| Model ID | Model name | Owner | Open to Excel connection | Content |
|---|---|---|---|---|
| M-01 | Store Operations | Roy Owens | Y | Store sales, transactions, waste, shrink, cash, car wash |
| M-02 | Fuel | Scott Kelly | Y | Gallons, margin, prices, freight, tanks |
| M-03 | Merchandising | Steven Goldberg | Y | Price book, promotions, planogram, vendors |
| M-04 | Workforce | Alan Little | Y | Timeclock, scheduling, turnover |
| M-05 | Finance | Barbara Lane | Y | General ledger, budget, card fees |

## Report\_Usage\_2025-11-13\_to\_2026-02-10.csv

[Open the file](inputs/Report_Usage_2025-11-13_to_2026-02-10.csv) · CSV table, 50 KB

| login | object\_id | object\_name | channel | events | last\_event | subscription\_status |
|---|---|---|---|---|---|---|
| e25339 | L-009 | Lottery Settlement | Legacy server | 12 | 2026-02-03 |   |
| e31121 | L-009 | Lottery Settlement | Legacy server | 9 | 2026-01-09 |   |
| e36662 | L-009 | Lottery Settlement | Legacy server | 8 | 2026-02-08 |   |
| e38278 | L-009 | Lottery Settlement | Legacy server | 6 | 2026-02-04 |   |
| e39945 | L-009 | Lottery Settlement | Legacy server | 8 | 2026-01-15 |   |
| e41268 | L-009 | Lottery Settlement | Legacy server | 10 | 2025-12-21 |   |
| st1001 | L-009 | Lottery Settlement | Legacy server | 10 | 2025-12-16 |   |
| st1011 | L-009 | Lottery Settlement | Legacy server | 11 | 2025-12-10 |   |
| st1013 | L-009 | Lottery Settlement | Legacy server | 4 | 2026-02-05 |   |
| st1015 | L-009 | Lottery Settlement | Legacy server | 7 | 2026-02-08 |   |
| st1016 | L-009 | Lottery Settlement | Legacy server | 8 | 2026-02-07 |   |
| st1017 | L-009 | Lottery Settlement | Legacy server | 11 | 2026-02-04 |   |
| st1019 | L-009 | Lottery Settlement | Legacy server | 4 | 2026-01-31 |   |
| st1020 | L-009 | Lottery Settlement | Legacy server | 5 | 2026-02-01 |   |
| st1028 | L-009 | Lottery Settlement | Legacy server | 7 | 2026-02-09 |   |
| st1029 | L-009 | Lottery Settlement | Legacy server | 7 | 2026-01-30 |   |
| st1033 | L-009 | Lottery Settlement | Legacy server | 12 | 2026-02-10 |   |
| st1034 | L-009 | Lottery Settlement | Legacy server | 8 | 2025-11-28 |   |
| st1039 | L-009 | Lottery Settlement | Legacy server | 4 | 2026-02-09 |   |
| st1040 | L-009 | Lottery Settlement | Legacy server | 4 | 2026-02-07 |   |
| st1045 | L-009 | Lottery Settlement | Legacy server | 8 | 2026-02-10 |   |
| st1046 | L-009 | Lottery Settlement | Legacy server | 11 | 2026-02-04 |   |
| st1047 | L-009 | Lottery Settlement | Legacy server | 8 | 2026-02-09 |   |
| st1053 | L-009 | Lottery Settlement | Legacy server | 12 | 2026-01-28 |   |
| st1054 | L-009 | Lottery Settlement | Legacy server | 6 | 2026-02-05 |   |
| st1071 | L-009 | Lottery Settlement | Legacy server | 4 | 2025-12-26 |   |
| st1082 | L-009 | Lottery Settlement | Legacy server | 6 | 2026-02-09 |   |
| st1086 | L-009 | Lottery Settlement | Legacy server | 10 | 2026-02-01 |   |
| st1087 | L-009 | Lottery Settlement | Legacy server | 8 | 2026-02-09 |   |
| st1089 | L-009 | Lottery Settlement | Legacy server | 11 | 2025-12-10 |   |
| st1093 | L-009 | Lottery Settlement | Legacy server | 6 | 2026-02-01 |   |
| st1111 | L-009 | Lottery Settlement | Legacy server | 9 | 2026-01-25 |   |
| st1113 | L-009 | Lottery Settlement | Legacy server | 11 | 2026-02-08 |   |
| st1116 | L-009 | Lottery Settlement | Legacy server | 13 | 2026-01-17 |   |
| st1119 | L-009 | Lottery Settlement | Legacy server | 8 | 2026-02-07 |   |
| st1121 | L-009 | Lottery Settlement | Legacy server | 6 | 2026-02-10 |   |
| st1127 | L-009 | Lottery Settlement | Legacy server | 11 | 2026-02-04 |   |
| st1131 | L-009 | Lottery Settlement | Legacy server | 7 | 2025-12-15 |   |
| st1135 | L-009 | Lottery Settlement | Legacy server | 12 | 2026-02-10 |   |
| st1136 | L-009 | Lottery Settlement | Legacy server | 12 | 2026-02-05 |   |
| st1141 | L-009 | Lottery Settlement | Legacy server | 4 | 2025-12-16 |   |
| st1143 | L-009 | Lottery Settlement | Legacy server | 11 | 2026-01-26 |   |
| st1144 | L-009 | Lottery Settlement | Legacy server | 7 | 2026-02-01 |   |
| st1145 | L-009 | Lottery Settlement | Legacy server | 8 | 2026-01-28 |   |
| st1148 | L-009 | Lottery Settlement | Legacy server | 4 | 2026-01-27 |   |
| st1150 | L-009 | Lottery Settlement | Legacy server | 8 | 2026-02-09 |   |
| st1151 | L-009 | Lottery Settlement | Legacy server | 6 | 2026-02-09 |   |
| st1152 | L-009 | Lottery Settlement | Legacy server | 9 | 2026-01-29 |   |
| st1153 | L-009 | Lottery Settlement | Legacy server | 12 | 2026-01-30 |   |
| st1155 | L-009 | Lottery Settlement | Legacy server | 9 | 2026-01-14 |   |
| st1158 | L-009 | Lottery Settlement | Legacy server | 9 | 2026-02-06 |   |
| st1159 | L-009 | Lottery Settlement | Legacy server | 8 | 2026-02-06 |   |
| st1161 | L-009 | Lottery Settlement | Legacy server | 7 | 2026-02-05 |   |
| st1171 | L-009 | Lottery Settlement | Legacy server | 9 | 2026-01-31 |   |
| st1173 | L-009 | Lottery Settlement | Legacy server | 10 | 2026-01-08 |   |
| st1178 | L-009 | Lottery Settlement | Legacy server | 13 | 2026-01-30 |   |
| st1183 | L-009 | Lottery Settlement | Legacy server | 5 | 2026-02-09 |   |
| st1185 | L-009 | Lottery Settlement | Legacy server | 10 | 2026-01-30 |   |
| st1194 | L-009 | Lottery Settlement | Legacy server | 11 | 2026-02-01 |   |

… (810 more rows in the original file)
