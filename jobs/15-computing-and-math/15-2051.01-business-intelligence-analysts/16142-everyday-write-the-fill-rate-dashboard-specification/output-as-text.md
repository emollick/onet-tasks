# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BI-SPEC-2026-041.docx

[Open the file](output/BI-SPEC-2026-041.docx) · Word document, 191 KB

**Report Specification**

Fill Rate Dashboard \| BR-2026-041

| **Spec number**      | BI-SPEC-2026-041             |
|----------------------|------------------------------|
| **Version / status** | 1.0, draft for review        |
| **Author**           | Soo-ah Dubois                |
| **Sponsor**          | Hector Gray, VP Supply Chain |
| **Developer**        | Marcus Howell                |
| **Date**             | July 17, 2026                |

| **Version** | **Date**      | **Author**    | **Change**                                                   |
|-------------|---------------|---------------|--------------------------------------------------------------|
| 1.0         | July 17, 2026 | Soo-ah Dubois | First version. Draft for the design review on July 20, 2026. |

**In short.** On the same 65 customers in FY26 W27, the Shorts Report method gives 98.94% and the new fill rate gives 96.33%. Section 10 explains each step between the two. Business owners: read section 1, the decisions in section 2, the Definition row of your measures in section 5 (the index there names each owner), and the items with your name in section 12. Developer: sections 3 to 9 are the build, and section 11 is what it has to match.

#### 1. Purpose and audience

The Fill Rate Dashboard gives one fill rate, every week, for the company and for each distribution center (DC). It shows what customers ordered, what went on the truck, and why the rest did not. It replaces the Excel Shorts Report (RPT-117), which is put together by hand on Mondays. RPT-117 keeps going out for four weeks after go-live (FY26 W33 to W36) and then stops.

| **Question from the request**                                                        | **Where it is answered**                         |
|--------------------------------------------------------------------------------------|--------------------------------------------------|
| Are we shipping what customers order, at each DC, and is it getting better or worse? | Page 1: cards 1A to 1F, trend 1G, DC table 1H    |
| When we are short, is it the vendor, the warehouse or our own buying?                | Page 2: 2A by reason group, 2B by reason code    |
| Which items and vendors cause most of it?                                            | Page 2: 2C top 25 items, 2D top 10 vendors       |
| Are we keeping the fill commitments in our contracts?                                | Page 3: 3A to 3C                                 |
| What is it costing us in sales?                                                      | Page 1: card 1F. Page 2: lost sales in 2C and 2D |

| **Who**                                            | **People** | **What they use it for**                                      |
|----------------------------------------------------|------------|---------------------------------------------------------------|
| Executive team                                     | 9          | Page 1 as a PDF, in the Tuesday operations meeting at 8:00 am |
| Purchasing, led by Carl Coleman                    | 14         | Vendor calls on Wednesdays, buying decisions daily            |
| DC managers and shift leads, led by Samuel Schultz | 11         | Weekly shift review, own DC only                              |
| Contract Sales, led by Jamal Ortega                | 6          | Quarterly contract reviews                                    |
| Finance                                            | 2          | Contract penalty accrual at quarter end                       |

#### 2. Scope

**In scope.** Three report pages (Summary, Shorts, Contract Accounts) and a hidden Line Detail page reached by drill-through. Fill rate, fill rate with subs, adjusted fill rate, line fill rate, short cases and lost sales, for regular route orders and add-ons shipped from stock, from FY25 W14 (March 30, 2025) on. FY2026 targets and contract commitments. A Tuesday PDF of page 1.

**Out of scope, for a phase 2 request.** On-time delivery, vendor scorecards, forecasts, and fill rate by route or driver.

##### What changed from the request

Where the request of June 22 and the July 9 meeting differ, the July 9 decision stands.

| **Subject**         | **Request, June 22**              | **Decided July 9**                                                                                                                                                                     | **Where**              |
|---------------------|-----------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------|
| Orders counted      | All of them, including will call  | Regular route orders and add-ons only. Will call is out: those shorts are settled at the dock and nobody keys them properly. Credits, samples and transfers are out too.               | R2                     |
| Lines counted       | All                               | Also out: lines cancelled before cutoff, special-order and drop-ship items, and internal accounts. A line the customer cut after cutoff, or that was on credit hold, is not our short. | R3 to R6               |
| Delivery            | Hector's inbox, Monday by 7:00 am | Page 1 as a PDF, Tuesday 7:00 am Mountain, to PBI-FILL-ALL. Reasons are not complete until Monday 3:00 pm. Hector agreed. The data refreshes daily.                                    | Section 8              |
| On-time delivery    | Wanted                            | Not in this release. It waits for the telematics feed.                                                                                                                                 | Phase 2                |
| Substitutes         | Fill rate counting substitutes    | Shown beside the headline, not as the headline. Fill rate itself does not count substitutes.                                                                                           | M4, M5                 |
| Red, yellow, green  | Against target                    | Only on fill rate and adjusted fill rate, and on contracts against their own targets. The other measures have no target. Yellow is called amber.                                       | M13, M14, M32          |
| Breakdown by buyer  | Wanted                            | A filter on page 2 only, once the buyer column is in the EDW (EDW-588).                                                                                                                | Section 7              |
| Breakdown by vendor | Wanted                            | Vendor-caused shorts on page 2. Vendor scorecards are phase 2.                                                                                                                         | 2D                     |
| Added               | Not in the request                | Adjusted fill rate, contract rates on each contract's own basis, and Line Detail with export to Excel.                                                                                 | M6, M26 to M33, page 4 |

#### 3. Data sources and model

Power BI import model on SQL Server 2022, server TPC-EDW01, database EDW, schema sales (EDW data dictionary v3.4). The fact table is sales.fact_order_line. The calendar runs on fact_order_line.sched_ship_date, so an order belongs to the week it was scheduled to ship. invoice_date is not used and is not loaded.

##### Tables

| **EDW table (sales.)** | **One row per**                                                           | **Columns to load**                                                                                                                         | **Loaded in the EDW, from**                                           |
|------------------------|---------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------|
| fact_order_line        | Order line (order_nbr, line_nbr). A substitute sits on the original line. | As FillLine, by Listing 1 in section 4                                                                                                      | Nightly, trailing 14 days by sched_ship_date. From Entrée OMS and WMS |
| dim_date               | Calendar date (date_key)                                                  | date_key, fiscal_year, fiscal_quarter, fiscal_period, fiscal_week, fiscal_week_label, week_start_date, week_end_date, and week_pick (below) | Yearly. Finance calendar                                              |
| dim_dc                 | DC (dc_id)                                                                | dc_id, dc_cd, dc_name                                                                                                                       | On change. EDW                                                        |
| dim_item               | Item (item_nbr)                                                           | item_nbr, item_desc, temp_zone, vendor_nbr, and buyer_cd once EDW-588 is done                                                               | Nightly, full. Item master                                            |
| dim_vendor             | Vendor (vendor_nbr)                                                       | vendor_nbr, vendor_name                                                                                                                     | Nightly, full. Purchasing                                             |
| dim_customer           | Ship-to account (cust_nbr)                                                | cust_nbr, cust_name, cust_class, contract_id                                                                                                | Nightly, full. OMS customer master                                    |
| dim_contract           | Supply contract (contract_id)                                             | All but cust_class                                                                                                                          | Weekly, Sunday. Contract log                                          |
| dim_short_reason       | Reason code (reason_cd)                                                   | reason_cd, reason_short, reason_desc, reason_group                                                                                          | On change. WMS code table, groups kept by EDW                         |
| ref_kpi_target         | KPI, DC and date range (kpi_cd, dc_id, eff_from)                          | All                                                                                                                                         | On change. Set by Hector each fiscal year                             |

##### Joins

All joins are many to one and filter in one direction, from the one side to the many side.

| **Many side**                                                | **One side**                                                                               |
|--------------------------------------------------------------|--------------------------------------------------------------------------------------------|
| FillLine\[sched_ship_date\]                                  | dim_date\[date_key\]                                                                       |
| FillLine\[dc_id\]                                            | dim_dc\[dc_id\]                                                                            |
| FillLine\[item_nbr\]                                         | dim_item\[item_nbr\]                                                                       |
| FillLine\[cust_nbr\]                                         | dim_customer\[cust_nbr\]                                                                   |
| FillLine\[reason_cd\] (NULL on lines that are not short)     | dim_short_reason\[reason_cd\]                                                              |
| dim_item\[vendor_nbr\]                                       | dim_vendor\[vendor_nbr\]                                                                   |
| dim_customer\[contract_id\] (NULL for non-contract accounts) | dim_contract\[contract_id\]                                                                |
| ref_kpi_target                                               | No join. Looked up in M9 and M10, because the company row (dc_id 0) has no match in dim_dc |

##### Small tables to add in the model

| **Table**             | **Contents**                                                                                                               | **Why**                                                                                            |
|-----------------------|----------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------|
| dim_date\[week_pick\] | Added column. "Latest week" for the last completed week, otherwise fiscal_week_label. Sort by week_end_date, newest first. | Lets the week slicer open on the latest week every time without anyone resetting it                |
| TrendWeek             | One row per fiscal week in dim_date: week_end_date, fiscal_week_label. No join to anything.                                | Axis for 1G, 2A and 3B. The week slicer would otherwise cut these charts to one week               |
| LoadInfo              | One row: SELECT MAX(etl_load_ts) AS data_as_of FROM sales.fact_order_line                                                  | Page header (M40, M41)                                                                             |
| RoleFlag              | Column role with three rows: ALL, DC, CONTRACT. No join.                                                                   | Each security role sees its own row (section 9). Drives the page 3 footnote and the 1H total label |

Load dim_date only from week_start_date 2025-03-30 through the last completed Saturday. That keeps the week in progress out of the slicer.

**Do not use.** fact_order_line.line_fill_pct (deprecated), fact_order_line.ext_sales_amt (shipped value only), fact_order_line.qty_ordered_final (trimmed after cutoff), dim_customer.dc_id (home DC, not the DC that shipped).

#### 4. Row rules

The rules run in this order, line by line, before anything is summed. The last column counts the lines left after each rule for FY26 W27 in the validation extract, which starts with 2,100 lines.

[TABLE]

Three traps. (1) short_reason_cd is NULL on most lines, so join dim_short_reason with a LEFT JOIN and never write reason_group \<\> 'Customer' on its own: it drops every line without a code. (2) Quantities and units_per_case are whole-number types, so SQL Server cuts off the fraction unless one side is cast. (3) Load the case and dollar columns as Decimal number, not Fixed decimal, which rounds to four places.

##### Listing 1. Source query for FillLine (T-SQL)

Use it as a native query with no further steps, or have it saved as a view in the EDW, which incremental refresh would need. It was run on the validation extract outside SQL Server (SQLite, with only the date cast changed) and gives the values in section 11. The DAX in section 5 has not been run yet.

[TABLE]

#### 5. Measures

Formulas are in DAX on the tables in section 3. FillLine columns come from Listing 1, and the line above each formula gives the EDW table and column. R and M numbers refer to section 4 and to this section. A name in square brackets is the measure with that name in the code.

**Rules for every measure.** Rates are stored as ratios (0.963) and displayed in percent. Differences between rates are in points (pts). Targets are stored in percent in the EDW and divided by 100. Where a block says "empty", a card shows an en dash (–), a table cell is blank, and a line has a gap. Never show 0% or 100% for a missing rate.

**13-week charts.** 1G, 2A and 3B use TrendWeek on the axis and wrap the measure X like this, so each point is the plain measure for that week with the same DC, class and contract choices:

[TABLE]

##### Index

| **M#** | **Name**                            | **Where**          | **Owner**           |
|--------|-------------------------------------|--------------------|---------------------|
| M1     | Ordered                             | 1H                 | Hector Gray         |
| M2     | Shipped                             | 1H                 | Hector Gray         |
| M3     | Short cases                         | 1E, 1H, 2A, 2B, 2C | Samuel Schultz      |
| M4     | Fill rate                           | 1A, 1G, 1H, 1I     | Hector Gray         |
| M5     | Fill rate with subs                 | 1B, 1H             | Hector Gray         |
| M6     | Adjusted fill rate                  | 1C, 1G, 1H         | Carl Coleman        |
| M7     | Line fill rate                      | 1D, 1H             | Samuel Schultz      |
| M8     | Lost sales                          | 1F, 2C             | Jamal Ortega        |
| M9     | Target (fill rate)                  | 1A, 1G, 1H         | Hector Gray         |
| M10    | Target (adjusted fill rate)         | 1C                 | Hector Gray         |
| M11    | Var to target (fill rate)           | 1A, 1H             | Hector Gray         |
| M12    | Var to target (adjusted fill rate)  | 1C                 | Carl Coleman        |
| M13    | Status (fill rate)                  | 1A, 1H             | Hector Gray         |
| M14    | Status (adjusted fill rate)         | 1C                 | Carl Coleman        |
| M15    | vs prior week (fill rate)           | 1A                 | Hector Gray         |
| M16    | vs prior week (fill rate with subs) | 1B                 | Hector Gray         |
| M17    | vs prior week (adjusted fill rate)  | 1C                 | Carl Coleman        |
| M18    | vs prior week (line fill rate)      | 1D                 | Samuel Schultz      |
| M19    | vs prior week (short cases)         | 1E                 | Samuel Schultz      |
| M20    | vs prior week (lost sales)          | 1F                 | Jamal Ortega        |
| M21    | Short (vendor-caused)               | 2D                 | Samuel Schultz      |
| M22    | Lost sales \$ (vendor-caused)       | 2D                 | Jamal Ortega        |
| M23    | Share                               | 2D                 | Samuel Schultz      |
| M24    | Customers                           | 2C                 | Samuel Schultz      |
| M25    | Main reason                         | 2C                 | Samuel Schultz      |
| M26    | Basis                               | 3A                 | Jamal Ortega        |
| M27    | Target (contract)                   | 3A, 3B             | Jamal Ortega        |
| M28    | Week                                | 3A, 3B, 3C         | Jamal Ortega        |
| M29    | PTD                                 | 3A                 | Jamal Ortega        |
| M30    | QTD                                 | 3A, 3C             | Jamal Ortega        |
| M31    | Var QTD                             | 3A                 | Jamal Ortega        |
| M32    | Status (contract)                   | 3A                 | Jamal Ortega        |
| M33    | Short (contract)                    | 3A, 3C             | Jamal Ortega        |
| M34    | Cutoff qty                          | 4A                 | Hector Gray         |
| M35    | Shipped                             | 4A                 | Hector Gray         |
| M36    | Sub                                 | 4A                 | Hector Gray         |
| M37    | Short                               | 4A                 | Samuel Schultz      |
| M38    | Lost sales \$                       | 4A                 | Jamal Ortega        |
| M39    | Reason                              | 4A                 | Samuel Schultz      |
| M40    | Final / Preliminary (page header)   | Header, all pages  | Not named (see M40) |
| M41    | Data as of (page header)            | Header, all pages  | Not named (see M40) |
| M42    | DC (row name in 1H)                 | 1H                 | Hector Gray         |

##### Base measures

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

##### Targets, variances and status

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

##### Change from the prior week

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

##### Vendors and items (page 2)

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

##### Contracts (page 3)

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

##### Line Detail (page 4)

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

##### Page header and labels

[TABLE]

[TABLE]

[TABLE]

#### 6. Pages and visuals

Visual numbers are those on mock-up version 2 (July 13, 2026). The mock-up pages are reproduced here, and their numbers are placeholders. Unless a table says otherwise, a click changes nothing else on the page. Set those interactions to None.

##### Page 1. Summary

(picture: Mock-up of page 1, Summary)

Mock-up v2, page 1. Placeholder numbers.

| **Visual**                                    | **Type**               | **Fields and measures**                                                                                                                                                                                | **Filters and sort**                                                           | **On click**                                                            |
|-----------------------------------------------|------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------|-------------------------------------------------------------------------|
| Header                                        | Text                   | Page title. At right: fiscal_week_label of the chosen week, M40, M41                                                                                                                                   | None                                                                           | Nothing                                                                 |
| Slicers                                       | Dropdown               | Fiscal week, DC, customer class                                                                                                                                                                        | See section 7                                                                  | Filters the page                                                        |
| 1A Fill rate                                  | Card with status color | M4 large. Below: M9, M11, M13 as a word. Then M15.                                                                                                                                                     | Page slicers                                                                   | Nothing                                                                 |
| 1B Fill rate with subs                        | Card, neutral          | M5 large. Below: M16.                                                                                                                                                                                  | Page slicers                                                                   | Nothing                                                                 |
| 1C Adjusted fill rate                         | Card with status color | M6 large. Below: M10, M12, M14 as a word. Then M17.                                                                                                                                                    | Page slicers. The target stays the company's                                   | Nothing                                                                 |
| 1D Line fill rate                             | Card, neutral          | M7 large. Below: M18.                                                                                                                                                                                  | Page slicers                                                                   | Nothing                                                                 |
| 1E Short cases                                | Card, neutral          | M3 large. Below: M19.                                                                                                                                                                                  | Page slicers                                                                   | Nothing                                                                 |
| 1F Lost sales                                 | Card, neutral          | M8 large. Below: M20.                                                                                                                                                                                  | Page slicers                                                                   | Nothing                                                                 |
| 1G Fill rate and adjusted fill rate, 13 weeks | Line chart             | Axis: TrendWeek\[fiscal_week_label\], as FY26 W27. Lines: M4, M6, and M9 dashed, labeled "target". The target line is for fill rate, follows the DC choice, and uses the target in force in each week. | 13 weeks ending with the chosen week. Oldest first, sorted by week_end_date    | Nothing. Use the week slicer                                            |
| 1H By distribution center                     | Table (matrix)         | Rows: M42 (on dim_dc\[dc_id\]). Columns: M1, M2, M3, M4, M5, M6, M7, M9 "Target", M11 "Var to target", M13 "Status" as a colored dot with the word as tooltip. The last three are for fill rate.       | Fixed order ABQ, ELP, LBB (dc_id), total last. Hide a DC with no lines in view | A DC filters 1A to 1G and 1I. Right-click: drill through to Line Detail |
| 1I Fill rate by customer class                | Bar chart, horizontal  | Axis: dim_customer\[cust_class\] (STREET, CHAIN, K12, HLTH, GOV). Bar: M4 with data label. One neutral color, no target.                                                                               | Lowest fill rate first. INT never appears (R5)                                 | A class filters 1A to 1H. Right-click: drill through to Line Detail     |

Page 1 is landscape and must fit one printed page, because it is the Tuesday PDF.

##### Page 2. Shorts

(picture: Mock-up of page 2, Shorts)

Mock-up v2, page 2. Placeholder numbers.

| **Visual**                                 | **Type**              | **Fields and measures**                                                                                                                                      | **Filters and sort**                                                                                                                 | **On click**                                                                                                                   |
|--------------------------------------------|-----------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------|
| Header                                     | Text                  | Page title. At right: fiscal_week_label of the chosen week, M40, M41                                                                                         | None                                                                                                                                 | Nothing                                                                                                                        |
| Slicers                                    | Dropdown              | Fiscal week, DC, customer class, temp zone, buyer (buyer after EDW-588)                                                                                      | See section 7                                                                                                                        | Filters the page                                                                                                               |
| 2A Short cases by reason group, 13 weeks   | Stacked column        | Axis: TrendWeek\[fiscal_week_label\]. Stack: dim_short_reason\[reason_group\]. Value: M3.                                                                    | 13 weeks ending with the chosen week. Stack and legend order: Vendor, Warehouse, Purchasing, Unassigned. Customer never appears (R6) | A group filters 2C and 2D, which stay on the chosen week. Right-click: drill through to Line Detail                            |
| 2B Short cases by reason code, chosen week | Bar chart, horizontal | Axis: dim_short_reason\[reason_short\]. Bar: M3 with data label.                                                                                             | M3 \> 0. Most cases first. No reason keyed is in UNASSIGNED (99)                                                                     | A code filters 2C and 2D. Right-click: drill through to Line Detail                                                            |
| 2C Top 25 items by short cases             | Table                 | dim_item\[item_nbr\] "Item", item_desc "Description", dim_vendor\[vendor_name\] "Vendor", M3 "Short", M8 "Lost sales \$", M24 "Customers", M25 "Main reason" | Top 25. Most short cases first, ties by M8, then lowest item_nbr. Rank on ROUND(M3, 6) so ties are true ties                         | Nothing. Right-click: drill through to Line Detail                                                                             |
| 2D Top 10 vendors, vendor-caused shorts    | Table                 | dim_vendor\[vendor_name\] "Vendor", M21 "Short", M22 "Lost sales \$", M23 "Share"                                                                            | M21 \> 0. Top 10. Most short cases first, ties by M22, then lowest vendor_nbr. Rank on ROUND(M21, 6)                                 | A vendor filters 2C, which then lists all that vendor's short items, for any reason. Right-click: drill through to Line Detail |

2D covers vendor reasons only, so it is empty when a Warehouse, Purchasing or Unassigned group or code is clicked. The vendor is the item's primary vendor today (dim_item.vendor_nbr), not the vendor on a purchase order.

##### Page 3. Contract Accounts

(picture: Mock-up of page 3, Contract Accounts)

Mock-up v2, page 3. Placeholder numbers.

| **Visual**                              | **Type**   | **Fields and measures**                                                                                                                                                                      | **Filters and sort**                                                                                                                                                                                           | **On click**                                                         |
|-----------------------------------------|------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------|
| Header                                  | Text       | Page title. At right: fiscal_week_label of the chosen week, M40, M41                                                                                                                         | None                                                                                                                                                                                                           | Nothing                                                              |
| Slicers                                 | Dropdown   | Fiscal week, DC, contract                                                                                                                                                                    | See section 7                                                                                                                                                                                                  | Filters the page                                                     |
| 3A Contract fill against commitment     | Table      | dim_contract\[contract_id\] "Contract", contract_name "Name", M26, M27, M28 "Week", M29 "PTD", M30 "QTD", M31 "Var QTD", M32 "Status" as a colored dot with the word as tooltip, M33 "Short" | In effect on the last day of the chosen week: eff_from \<= week_end_date \<= eff_to. Worst M31 first. Contracts with no quarter-to-date lines last (sort on a hidden COALESCE(\[Var QTD\], 999)). No total row | A contract sets 3B and 3C. Right-click: drill through to Line Detail |
| 3B Chosen contract, 13 weeks            | Line chart | Axis: TrendWeek\[fiscal_week_label\]. Lines: M28 and M27 (dashed, labeled "target").                                                                                                         | 13 weeks ending with the chosen week. One contract                                                                                                                                                             | Nothing                                                              |
| 3C Ship-to accounts for chosen contract | Table      | dim_customer\[cust_nbr\] "Account", cust_name "Name", M28 "Week", M30 "QTD", M33 "Short". Rates use the contract's basis.                                                                    | One contract. Lowest M30 first. Accounts with no quarter-to-date lines are not listed                                                                                                                          | Nothing. Right-click: drill through to Line Detail                   |
| Footnote                                | Text       | "Rates on this page cover shipments from your distribution center only."                                                                                                                     | Shown when RoleFlag has the DC row and not the ALL row                                                                                                                                                         | Nothing                                                              |

With no contract chosen, 3B and 3C show the text "Choose a contract" (test: HASONEVALUE(dim_contract\[contract_id\]) is false). Show the contract list in the slicer with the same in-effect filter as 3A.

##### Page 4. Line Detail (drill-through, hidden)

(picture: Mock-up of page 4, Line Detail)

Mock-up v2, page 4. Placeholder numbers.

| **Visual**              | **Type**                      | **Fields and measures**                                                                                                                                                                                                                            | **Filters and sort**                                                                                             | **On click**                                |
|-------------------------|-------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------|---------------------------------------------|
| Header                  | Text and button               | Back button top left. Page title. At right: fiscal_week_label, M40, M41                                                                                                                                                                            | None                                                                                                             | Back returns to the page the user came from |
| Filters carried over    | Text                          | Lists the filters that came with the drill-through                                                                                                                                                                                                 | See section 7                                                                                                    | Nothing                                     |
| Short lines / All lines | Toggle                        | Two choices. All lines means all lines left by R1 to R6.                                                                                                                                                                                           | Opens on Short lines: FillLine\[short_cs\] \> 0                                                                  | Switches 4A                                 |
| 4A Order lines          | Table, one row per order line | FillLine\[sched_ship_date\] "Ship date", order_nbr "Order", line_nbr "Line", dim_dc\[dc_cd\] "DC", dim_customer\[cust_name\] "Customer", dim_item\[item_nbr\] "Item", item_desc "Description", FillLine\[uom\] "UOM", M34, M35, M36, M37, M38, M39 | Filters carried over, chosen week. Most short cases first, then order_nbr, line_nbr. Totals for M37 and M38 only | Nothing. Export to Excel is on              |

#### 7. Filters and interactions

| **Slicer**     | **Source column**                                                | **Opens on**                        | **Choice**             | **Pages**                                                     |
|----------------|------------------------------------------------------------------|-------------------------------------|------------------------|---------------------------------------------------------------|
| Fiscal week    | dim_date\[week_pick\]                                            | Latest week: the last completed one | Single                 | 1, 2, 3 (synced)                                              |
| DC             | dim_dc\[dc_name\]                                                | All                                 | Several                | 1, 2, 3 (synced)                                              |

… (the rest is in the original file)
