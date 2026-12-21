# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BI-TPL-04\_report\_specification\_template.docx

[Open the file](inputs/BI-TPL-04_report_specification_template.docx) · Word document, 40 KB

**Report Specification**

\[Report name\] \| \[BR number\]

*Grey text is guidance. Delete it before the document goes out. Keep the section numbers. If a section does not apply, say so in one line.*

| **Spec number**      | Same number as the request, e.g. BI-SPEC-2026-000 |
|----------------------|---------------------------------------------------|
| **Version / status** |                                                   |
| **Author**           |                                                   |
| **Sponsor**          |                                                   |
| **Developer**        |                                                   |
| **Date**             |                                                   |

| **Version** | **Date** | **Author** | **Change** |
|-------------|----------|------------|------------|
|             |          |            |            |

#### 1. Purpose and audience

*What decision or routine the report supports, who uses it and how often, and what it replaces.*

#### 2. Scope

*In scope and out of scope. Name what was asked for and left out.*

#### 3. Data sources and model

*Every table used, its grain, how it joins (column to column, cardinality), and where it loads from. Name the fact table and the date that drives the calendar.*

#### 4. Row rules

*Which rows are kept, which are dropped, and how quantities are prepared before anything is summed. Give table, column and code for each rule. Number the rules R1, R2 and so on, in the order they are applied, so that section 5 can refer to them.*

#### 5. Measures

*One block per measure, numbered M1, M2 and so on. The formula must be complete enough to code from without asking anyone. A measure that appears on a page and not here will not be built.*

| **M#**                | Name exactly as shown on the report                                          |
|-----------------------|------------------------------------------------------------------------------|
| **Definition**        | Plain language, one or two sentences a user would understand                 |
| **Formula**           | Pseudocode, SQL or DAX, using table and column names and the R and M numbers |
| **How it totals**     | How it behaves across DCs, weeks and other groupings                         |
| **Zero or missing**   | What shows when the denominator is zero or a value is NULL                   |
| **Format**            | Decimals, unit, sign                                                         |
| **Target and status** | Source and rule, or None                                                     |
| **Business owner**    |                                                                              |

#### 6. Pages and visuals

*One table per page. Use the visual numbers on the mock-up.*

| **Visual** | **Type** | **Fields and measures** | **Filters and sort** | **On click** |
|------------|----------|-------------------------|----------------------|--------------|
|            |          |                         |                      |              |

#### 7. Filters and interactions

*Each slicer: source column, default, single or multiple choice, pages it applies to. Then drill-through and export.*

#### 8. Refresh, history and delivery

*Schedule with time zone, what the refresh depends on, how far back data goes and what can still change, and how the report reaches people.*

#### 9. Security

*Each role, its group, and the row filter as table, column and value.*

| **Role** | **Security group** | **Sees** | **Row filter** |
|----------|--------------------|----------|----------------|
|          |                    |          |                |

#### 10. Differences from the report it replaces

*Old rule, new rule, and which way each change tends to move the number. Show both results on the validation data.*

| **Rule** | **Old report** | **New report** | **Effect on the rate** |
|----------|----------------|----------------|------------------------|
|          |                |                |                        |

#### 11. Validation

*Expected values on the validation extract for every base measure, in total and at each level that has a target. Cases and dollars to two decimals, rates to two decimals. The developer has to match these before user testing starts. State the extract used. Then list the acceptance checks, each with a pass condition.*

| **Check** | **How to run it** | **Pass condition** |
|-----------|-------------------|--------------------|
|           |                   |                    |

#### 12. Dependencies and open items

*Owner and date for each. Say whether it holds up the build.*

| **Item** | **Owner** | **Due** | **Holds up build?** |
|----------|-----------|---------|---------------------|
|          |           |         |                     |

#### 13. Sign-off

| **Role**        | **Name** | **Signature** | **Date** |
|-----------------|----------|---------------|----------|
| Sponsor         |          |               |          |
| Business owners |          |               |          |
| BI manager      |          |               |          |
| Developer       |          |               |          |

## BR-2026-041\_meeting\_notes\_2026-07-09.docx

[Open the file](inputs/BR-2026-041_meeting_notes_2026-07-09.docx) · Word document, 41 KB

**Fill Rate Dashboard: requirements meeting**

Request BR-2026-041. Thursday, July 9, 2026, 1:00 to 2:40 pm, Manzano conference room. Corrections through July 13 are included.

| **Present** | Hector Gray (VP Supply Chain, sponsor), Carl Coleman (Purchasing), Samuel Schultz (Warehouse Operations), Jamal Ortega (Contract Sales), Tyrone Chavez (EDW), Marcus Howell (Power BI), Leticia Jimenez (BI) |
|-------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Absent**  | Sean Wells (Contract Sales)                                                                                                                                                                                  |
| **Notes**   | L. Jimenez                                                                                                                                                                                                   |

##### 1. What it replaces

- The dashboard replaces the Excel Shorts Report (RPT-117) that goes out on Mondays. Hector: the Shorts Report always says 98 and change, and customers tell him otherwise.

- **Decided:** RPT-117 keeps going out for four weeks after go-live (FY26 W33 to W36) and then stops.

- Hector will be asked why the number dropped. He wants the spec to list every way the new fill rate is worked out differently from RPT-117, and to show both numbers on the same data.

##### 2. Which orders count

- **Decided:** regular route orders and add-ons only. Will call is out, although Hector's request had it in. Samuel: will-call shorts get settled at the dock and nobody keys them properly. Credits, samples and transfers are out.

- **Decided:** lines cancelled before cutoff are out. Special-order and drop-ship items are out; we don't stock them, so we can't run short of them. Internal accounts (employee purchase, test kitchen) are out.

- **Decided:** if the customer cuts the line after cutoff, or is on credit hold, that isn't our short. Treat what shipped as what was ordered. If nothing shipped, drop the line completely.

- **Decided:** an order belongs to the week it was scheduled to ship, not the week it was invoiced.

##### 3. What counts as ordered and shipped

- Carl: buyers and customer service trim the order when they already know the item is out, so the short never shows. Tyrone has kept the cutoff quantity since March 2025.

- **Decided:** ordered means the quantity at cutoff. Later trimming is ignored, apart from the customer cuts in item 2.

- **Decided:** everything is in cases. Split-case lines convert to a fraction of a case. Don't round along the way; round only what's displayed.

- **Decided:** a line can't fill above 100%. If the picker loads an extra case, count what was ordered. The same cap applies when a substitute is added in.

##### 4. The rates

- **Decided:** Fill rate is the headline. Original item shipped over ordered. Substitutes don't count.

- **Decided:** Fill rate with subs sits beside it, the same thing with substitutes counted as filled.

- **Decided:** Adjusted fill rate is for Carl and Samuel. It leaves out the cases we were short because of the vendor, so it shows what we could have controlled. Substitutes don't count here either.

- **Decided:** Line fill rate is the share of lines where the original item shipped in full.

- **Decided:** a total is always total cases over total cases. No averaging of DC percentages or line percentages.

- Percentages show one decimal, cases show whole numbers, dollars show whole dollars. Differences between rates are in points (pts), not percent.

##### 5. Reasons for shorts

- **Decided:** report by reason group: Vendor, Warehouse, Purchasing, Unassigned. Codes show one level down.

- **Decided:** a short with no reason keyed shows as Unassigned, together with code 99. It stays in as ours until somebody codes it. Samuel wants it visible so the shifts clean it up.

- The line's whole short goes to its one reason code, whether or not a substitute went out.

##### 6. Lost sales

- **Decided:** lost sales is the short at invoice price, after taking off whatever a substitute covered. It is sales, not margin. Price by the pound for catch-weight items uses the average case weight.

##### 7. Targets and status

- **Decided:** use the FY2026 targets Hector set, already in the EDW: one for the company and one for each DC on fill rate, and a company-only target on adjusted. Adjusted is judged against that company figure whichever DC is picked. No targets on the other measures. Targets don't vary by customer class.

- **Decided:** status is green at or above target, amber if below by up to and including 1.0 point, red if below by more than that. Status is worked out on the unrounded rate.

- If more than one DC is picked, but not all three, use the company target.

##### 8. Contract accounts

- Jamal: each contract says how fill is measured, and they aren't the same. The basis is in the contract log and now in the EDW.

- **Decided:** page 3 measures each contract on its own basis against its own target, for the week, fiscal period to date and fiscal quarter to date. Contracts are settled quarterly, so status follows quarter to date. The colors use the same bands as item 7.

- Show only contracts in effect on the last day of the chosen week.

##### 9. Timing

- **Decided:** refresh every day at 5:30 am Mountain. The EDW load is normally done by 4:10.

- **Decided:** the dashboard opens on the latest completed fiscal week, Sunday to Saturday. The week in progress can't be picked.

- DCs finish keying reasons by Monday 3:00 pm. So the last completed week shows as Preliminary on Sunday and Monday, and as Final from Tuesday's refresh.

- **Decided:** page 1 is emailed as a PDF, all DCs, on Tuesdays at 7:00 am Mountain to PBI-FILL-ALL (see item 10). DC managers and account executives open the dashboard itself. Hector asked for Monday in the request and agreed to Tuesday.

- **Decided:** history starts at FY25 W14 (March 30, 2025), the first full quarter with cutoff quantities. No backfill before that. Keep three fiscal years in all once we have them.

- Tyrone reloads the trailing 14 days every night, so the last two weeks can move. Anything older is fixed.

##### 10. Who sees what

- **Decided:** executives, Purchasing, Finance, BI and Jamal see everything. Group PBI-FILL-ALL.

- **Decided:** each DC's managers and shift leads see only their own DC. Groups PBI-FILL-ABQ, PBI-FILL-ELP, PBI-FILL-LBB. A contract can ship from two DCs, so page 3 needs a footnote for them that the rate covers their DC only.

- **Decided:** contract account executives see only lines for contracts they carry, by sign-in address. Group PBI-FILL-CONTRACT.

- Line detail can be exported to Excel by anyone who can see it.

##### 11. Pages

- Walked through Marcus's first mock-up. He will send version 2 with the changes from today. Three pages and a line-detail drill-through. Trends run 13 weeks.

##### 12. Not in this release

- On-time delivery (Hector's request, waits for the telematics feed), vendor scorecards, forecasts, and fill rate by route or driver. These go to a phase 2 request.

##### 13. Owners

- Each measure needs a named business owner who approves changes to it. Agreed: Hector for ordered, shipped, fill rate, fill rate with subs and the targets. Carl for adjusted fill rate. Samuel for line fill rate, short cases and reason codes. Jamal for lost sales and the contract measures.

##### Dates and actions

| **Who**                                    | **What**                                                                                 | **When**            |
|--------------------------------------------|------------------------------------------------------------------------------------------|---------------------|
| T. Chavez                                  | Pull a validation extract for FY26 W27 that both the old and the new logic can be run on | July 13             |
| M. Howell                                  | Mock-up version 2                                                                        | July 13             |
| BI                                         | Specification to design review                                                           | Review July 20      |
| T. Chavez                                  | Add buyer to the item table (EDW-588). The buyer filter on page 2 depends on it          | July 24             |
| M. Howell                                  | Build in the BI-Dev workspace                                                            | July 21 to August 7 |
| H. Gray, C. Coleman, S. Schultz, J. Ortega | User acceptance testing                                                                  | August 10 to 14     |
| BI                                         | Go-live, first week shown is FY26 W33                                                    | August 18           |
| S. Wells                                   | Confirm by email that the sign-in addresses in the contract table are current            | July 22             |

## BR-2026-041\_mockup\_v2.pdf

[Open the file](inputs/BR-2026-041_mockup_v2.pdf) · PDF, 76 KB

```
--- page 1 of 4 ---
Fill Rate Dashboard: 1 Summary
Final / Preliminary   |   Data as of yyyy-mm-dd hh:mm MT
Fiscal week  ▾
DC  ▾
Customer class  ▾
BR-2026-041 mock-up, version 2, July 13, 2026, M. Howell.  Page 1 of 4.  Numbers are placeholders.
Notes
1A
Fill rate
##.#%
target, ± pts, status
± pts vs prior week
1B
Fill rate with subs
##.#%
± pts vs prior week
1C
Adjusted fill rate
##.#%
target, ± pts, status
± pts vs prior week
1D
Line fill rate
##.#%
± pts vs prior week
1E
Short cases
#,###
± cases vs prior week
1F
Lost sales
$##,###
± $ vs prior week
1G
Fill rate and adjusted fill rate, 13 weeks
target
W15
W16
W17
W18
W19
W20
W21
W22
W23
W24
W25
W26
W27
1I
Fill rate by customer class
STREET
CHAIN
K12
HLTH
GOV
1H
By distribution center
DC
Ordered
Shipped
Short
Fill rate
With subs
Adjusted
Line fill
Target
Var to target
Status
Albuquerque
#,###
#,###
#,###
##.#%
##.#%
##.#%
##.#%
##.#%
±#.# pts
El Paso
#,###
#,###
#,###
##.#%
##.#%
##.#%
##.#%
##.#%
±#.# pts
Lubbock
#,###
#,###
#,###
##.#%
##.#%
##.#%
##.#%
##.#%
±#.# pts
Company
#,###
#,###
#,###
##.#%
##.#%
##.#%
##.#%
##.#%
±#.# pts
1A and 1C carry the status color. The
other cards stay neutral.
1G: the 13 weeks ending with the
chosen week. The target line is the
fill rate target, and follows the DC
slicer.
1H: DC rows in fixed order ABQ, ELP,
LBB, total last. The total row reads
Company, or Selected DCs when the
slicer or the user's role cuts the
list. Target, variance and status are
for fill rate.
1I: sorted lowest fill rate first.
Clicking a DC in 1H or a class in 1I
filters the rest of the page.
Clicking a week in 1G does nothing;
use the slicer.
Right-click a DC row in 1H or a bar
in 1I to drill through to Line
Detail.
Fiscal week is single choice. DC and
customer class allow several.
Fiscal week and DC carry across pages
1 to 3. Customer class applies to
pages 1 and 2.
Landscape, fits one printed page for
the Tuesday PDF.

--- page 2 of 4 ---
Fill Rate Dashboard: 2 Shorts
Final / Preliminary   |   Data as of yyyy-mm-dd hh:mm MT
Fiscal week  ▾
DC  ▾
Customer class  ▾
Temp zone  ▾
Buyer  ▾
BR-2026-041 mock-up, version 2, July 13, 2026, M. Howell.  Page 2 of 4.  Numbers are placeholders.
Notes
2A
Short cases by reason group, 13 weeks
W15
W16
W17
W18
W19
W20
W21
W22
W23
W24
W25
W26
W27
Vendor
Warehouse
Purchasing
Unassigned
2B
Short cases by reason code, chosen week
MFR OUT
NOT IN SLOT
UNDERBOUGHT
VENDOR LATE
LEFT ON DOCK
…
2C
Top 25 items by short cases
Item
Description
Vendor
Short
Lost sales $
Customers
Main reason
xxxxxx
xxxxxx
xxxxxx
#,###
$#,###
#,###
xxxxxx
xxxxxx
xxxxxx
xxxxxx
#,###
$#,###
#,###
xxxxxx
xxxxxx
xxxxxx
xxxxxx
#,###
$#,###
#,###
xxxxxx
xxxxxx
xxxxxx
xxxxxx
#,###
$#,###
#,###
xxxxxx
xxxxxx
xxxxxx
xxxxxx
#,###
$#,###
#,###
xxxxxx
xxxxxx
xxxxxx
xxxxxx
#,###
$#,###
#,###
xxxxxx
xxxxxx
xxxxxx
xxxxxx
#,###
$#,###
#,###
xxxxxx
xxxxxx
xxxxxx
xxxxxx
#,###
$#,###
#,###
xxxxxx
xxxxxx
xxxxxx
xxxxxx
#,###
$#,###
#,###
xxxxxx
xxxxxx
xxxxxx
xxxxxx
#,###
$#,###
#,###
xxxxxx
xxxxxx
xxxxxx
xxxxxx
#,###
$#,###
#,###
xxxxxx
2D
Top 10 vendors, vendor-caused shorts
Vendor
Short
Lost sales $
Share
xxxxxx
#,###
$#,###
##.#%
xxxxxx
#,###
$#,###
##.#%
xxxxxx
#,###
$#,###
##.#%
xxxxxx
#,###
$#,###
##.#%
xxxxxx
#,###
$#,###
##.#%
xxxxxx
#,###
$#,###
##.#%
xxxxxx
#,###
$#,###
##.#%
xxxxxx
#,###
$#,###
##.#%
xxxxxx
#,###
$#,###
##.#%
xxxxxx
#,###
$#,###
##.#%
2A: stacked, one column per fiscal
week, groups in the order shown.
2B: most cases first. Only codes with
shorts in the week appear. No reason
keyed counts with code 99.
2C: most short cases first, ties by
lost sales. Customers is the number
of different accounts shorted on the
item. Main reason is the reason code
with the most short cases for the
item.
2D: vendor reason group only. Share
is the vendor's part of all vendor-
caused short cases, not only the ten
shown.
Clicking a reason group in 2A or a
code in 2B filters 2C and 2D.
Clicking a vendor in 2D filters 2C.
Right-click an item, vendor or reason
to drill through to Line Detail.
Temp zone and buyer allow several
choices and apply to this page only.
Buyer waits for EDW-588. Leave the
slicer off until the column is there;
nothing else on the page needs it.

--- page 3 of 4 ---
Fill Rate Dashboard: 3 Contract Accounts
Final / Preliminary   |   Data as of yyyy-mm-dd hh:mm MT
Fiscal week  ▾
DC  ▾
Contract  ▾
BR-2026-041 mock-up, version 2, July 13, 2026, M. Howell.  Page 3 of 4.  Numbers are placeholders.
Notes
3A
Contract fill against commitment
Contract
Name
Basis
Target
Week
PTD
QTD
Var QTD
Status
Short
xxxxxx
xxxxxx
xxxxxx
##.#%
##.#%
##.#%
##.#%
±#.# pts
#,###
xxxxxx
xxxxxx
xxxxxx
##.#%
##.#%
##.#%
##.#%
±#.# pts
#,###
xxxxxx
xxxxxx
xxxxxx
##.#%
##.#%
##.#%
##.#%
±#.# pts
#,###
xxxxxx
xxxxxx
xxxxxx
##.#%
##.#%
##.#%
##.#%
±#.# pts
#,###
xxxxxx
xxxxxx
xxxxxx
##.#%
##.#%
##.#%
##.#%
±#.# pts
#,###
xxxxxx
xxxxxx
xxxxxx
##.#%
##.#%
##.#%
##.#%
±#.# pts
#,###
3B
Chosen contract, 13 weeks
target
W15
W16
W17
W18
W19
W20
W21
W22
W23
W24
W25
W26
W27
3C
Ship-to accounts for chosen contract
Account
Name
Week
QTD
Short
xxxxxx
xxxxxx
##.#%
##.#%
#,###
xxxxxx
xxxxxx
##.#%
##.#%
#,###
xxxxxx
xxxxxx
##.#%
##.#%
#,###
xxxxxx
xxxxxx
##.#%
##.#%
#,###
xxxxxx
xxxxxx
##.#%
##.#%
#,###
xxxxxx
xxxxxx
##.#%
##.#%
#,###
xxxxxx
xxxxxx
##.#%
##.#%
#,###
DC users only: "Rates on this page cover shipments from your distribution center only."
3A: one row per contract. Rates use
the contract's own basis. Basis shows
in words: Original item, Subs count,
Vendor shorts excused.
3A: sorted by variance, worst first.
Short is short cases for the week.
PTD and QTD run from the first week
of the fiscal period or quarter
through the chosen week.
Clicking a contract in 3A sets 3B and
3C. With none chosen, 3B and 3C show
"Choose a contract".
3B: weekly rate on the contract's
basis with its target line.
3C: lowest QTD first, same basis as
the contract.
Contract allows one choice and
applies to this page only.
Right-click a contract or an account
to drill through to Line Detail.
Footnote appears for the DC roles
only.

--- page 4 of 4 ---
Fill Rate Dashboard: Line Detail (drill-through)
Final / Preliminary   |   Data as of yyyy-mm-dd hh:mm MT
Filters carried over  ▾
BR-2026-041 mock-up, version 2, July 13, 2026, M. Howell.  Page 4 of 4.  Numbers are placeholders.
Notes
4A
Order lines
Ship date
Order
Line
DC
Customer
Item
Description
UOM
Cutoff qty
Shipped
Sub
Short
Lost sales $
Reason
xxxxxx
xxxxxx
xx
xx
xxxxxx
xxxxxx
xxxxxx
xx
#,###
#,###
#,###
#,###
$#,###
xxxxxx
xxxxxx
xxxxxx
xx
xx
xxxxxx
xxxxxx
xxxxxx
xx
#,###
#,###
#,###
#,###
$#,###
xxxxxx
xxxxxx
xxxxxx
xx
xx
xxxxxx
xxxxxx
xxxxxx
xx
#,###
#,###
#,###
#,###
$#,###
xxxxxx
xxxxxx
xxxxxx
xx
xx
xxxxxx
xxxxxx
xxxxxx
xx
#,###
#,###
#,###
#,###
$#,###
xxxxxx
xxxxxx
xxxxxx
xx
xx
xxxxxx
xxxxxx
xxxxxx
xx
#,###
#,###
#,###
#,###
$#,###
xxxxxx
xxxxxx
xxxxxx
xx
xx
xxxxxx
xxxxxx
xxxxxx
xx
#,###
#,###
#,###
#,###
$#,###
xxxxxx
xxxxxx
xxxxxx
xx
xx
xxxxxx
xxxxxx
xxxxxx
xx
#,###
#,###
#,###
#,###
$#,###
xxxxxx
xxxxxx
xxxxxx
xx
xx
xxxxxx
xxxxxx
xxxxxx
xx
#,###
#,###
#,###
#,###
$#,###
xxxxxx
xxxxxx
xxxxxx
xx
xx
xxxxxx
xxxxxx
xxxxxx
xx
#,###
#,###
#,###
#,###
$#,###
xxxxxx
xxxxxx
xxxxxx
xx
xx
xxxxxx
xxxxxx
xxxxxx
xx
#,###
#,###
#,###
#,###
$#,###
xxxxxx
xxxxxx
xxxxxx
xx
xx
xxxxxx
xxxxxx
xxxxxx
xx
#,###
#,###
#,###
#,###
$#,###
xxxxxx
xxxxxx
xxxxxx
xx
xx
xxxxxx
xxxxxx
xxxxxx
xx
#,###
#,###
#,###
#,###
$#,###
xxxxxx
xxxxxx
xxxxxx
xx
xx
xxxxxx
xxxxxx
xxxxxx
xx
#,###
#,###
#,###
#,###
$#,###
xxxxxx
xxxxxx
xxxxxx
xx
xx
xxxxxx
xxxxxx
xxxxxx
xx
#,###
#,###
#,###
#,###
$#,###
xxxxxx
xxxxxx
xxxxxx
xx
xx
xxxxxx
xxxxxx
xxxxxx
xx
#,###
#,###
#,###
#,###
$#,###
xxxxxx
xxxxxx
xxxxxx
xx
xx
xxxxxx
xxxxxx
xxxxxx
xx
#,###
#,###
#,###
#,###
$#,###
xxxxxx
xxxxxx
xxxxxx
xx
xx
xxxxxx
xxxxxx
xxxxxx
xx
#,###
#,###
#,###
#,###
$#,###
xxxxxx
xxxxxx
xxxxxx
xx
xx
xxxxxx
xxxxxx
xxxxxx
xx
#,###
#,###
#,###
#,###
$#,###
xxxxxx
xxxxxx
xxxxxx
xx
xx
xxxxxx
xxxxxx
xxxxxx
xx
#,###
#,###
#,###
#,###
$#,###
xxxxxx
xxxxxx
xxxxxx
xx
xx
xxxxxx
xxxxxx
xxxxxx
xx
#,###
#,###
#,###
#,###
$#,###
xxxxxx
Hidden page. Reached by right-click
from pages 1 to 3. Back button at top
left.
One row per order line. Opens with
short lines only; a Short lines / All
lines toggle shows the rest.
Cutoff qty, shipped and sub are in
the unit ordered. Short is in cases
to two decimals, because a split-case
short is a fraction.
Cutoff qty is the quantity as keyed,
before any customer-cut adjustment.
Sorted by short cases, largest first.
Export to Excel is on.
Show the substitute's item number in
the tooltip on Sub.
```

## BR-2026-041\_report\_request.pdf

[Open the file](inputs/BR-2026-041_report_request.pdf) · PDF, 4 KB

```
Business Intelligence: Report Request
Tijeras Provision Company, 6100 Broadway Commerce Rd SE, Albuquerque, NM
Request number
BR-2026-041
Submitted
June 22, 2026, 10:14 am
Requested by
Hector Gray, VP Supply Chain
Department
Supply Chain
Type
New dashboard, replaces an existing report (RPT-117 Shorts Report)
Wanted by
Mid August 2026
Priority
High
Assigned to
S. Dubois
What do you need?
One fill rate number I can trust, every week, for the company and for each DC. The Shorts Report says we run about 98.5.
My customers don't see 98.5 and neither do I when I ride routes. I want to see what was ordered, what went on the truck,
and why the rest didn't.
What questions should it answer?
1. Are we shipping what customers order, at each DC, and is it getting better or worse?
2. When we're short, is it the vendor, the warehouse or our own buying?
3. Which items and vendors cause most of it?
4. Are we keeping the fill commitments in our contracts? Two contracts have penalties this year.
5. What is it costing us in sales?
Details
Measures wanted
Fill rate, fill rate counting substitutes, lines filled, short cases, lost sales, on-time delivery
Break down by
DC, customer class, vendor, item, buyer, contract
Orders to include
All of them, including will call
Targets
The FY2026 fill targets I set in December. Red, yellow, green against target.
How often
Weekly, in my inbox Monday by 7:00 am
Current report's problem
Put together by hand. No trend. Total doesn't look right to me.
Who will use it?
Executive team
9 people. Page 1 in the Tuesday operations meeting, 8:00 am.
Purchasing
14 people, led by Carl Coleman. Vendor calls on Wednesdays, buying decisions daily.
DC managers and shift
leads
11 people across Albuquerque, El Paso and Lubbock, led by Samuel Schultz. Weekly shift
review.
Contract Sales
6 people, led by Jamal Ortega. Quarterly contract reviews.
Finance
2 people. Contract penalty accrual at quarter end.
BI review
Reviewed
L. Jimenez, June 25, 2026. Accepted. Requirements meeting set for July 9.
Platform
Power BI, on EDW Sales Orders
Developer
M. Howell
```

## EDW\_data\_dictionary\_Sales\_Orders\_v3.4.xlsx

[Open the file](inputs/EDW_data_dictionary_Sales_Orders_v3.4.xlsx) · Excel workbook, 16 KB

**Sheet: About**

| EDW data dictionary: Sales Orders subject area |   |
|---|---|
| Owner | Tyrone Chavez, Enterprise Data Warehouse |
| Version | 3.4, July 10, 2026 |
| Server / database | SQL Server 2022, TPC-EDW01 / EDW, schema sales |
| Load window | Starts 01:30, normally done by 04:10 Mountain Time, seven days a week |
| Tabs | Tables, Columns, Codes, Reason codes, Change log |

**Sheet: Tables**

| Table | Kind | Grain | Primary key | Load | Source system | Size |
|---|---|---|---|---|---|---|
| sales.fact\_order\_line | Fact | One row per order line, per order. Substitutions sit on the original line, not on a row of their own. | order\_nbr, line\_nbr | Nightly; trailing 14 days by sched\_ship\_date reloaded | Order management (Entrée OMS) and WMS | approx. 118,000 rows a week |
| sales.dim\_item | Dimension | One row per item number. | item\_nbr | Nightly, full | Item master | 9,412 rows |
| sales.dim\_customer | Dimension | One row per ship-to account. | cust\_nbr | Nightly, full | OMS customer master | 5,038 rows |
| sales.dim\_vendor | Dimension | One row per vendor. | vendor\_nbr | Nightly, full | Purchasing | 611 rows |
| sales.dim\_dc | Dimension | One row per distribution center. | dc\_id | On change | EDW | 3 rows |
| sales.dim\_short\_reason | Dimension | One row per short reason code. | reason\_cd | On change | WMS code table; groups kept by EDW | 14 rows |
| sales.dim\_contract | Dimension | One row per supply contract, with its fill commitment. | contract\_id | Weekly, Sunday | Contract Sales contract log | 7 rows |
| sales.dim\_date | Dimension | One row per calendar date, with the fiscal calendar. | date\_key | Yearly | Finance calendar | 2023-12-31 to 2028-12-30 |
| sales.ref\_kpi\_target | Reference | One row per KPI, DC and date range. | kpi\_cd, dc\_id, eff\_from | On change | Set by VP Supply Chain each fiscal year | 10 rows |

**Sheet: Columns**

| Table | Column | Type | Nullable | Description | Notes |
|---|---|---|---|---|---|
| sales.fact\_order\_line | order\_nbr | int | N | Order number. | PK part 1 |
| sales.fact\_order\_line | line\_nbr | smallint | N | Line on the order, from 1. | PK part 2 |
| sales.fact\_order\_line | order\_type | char(2) | N | Type of order. | See Codes |
| sales.fact\_order\_line | line\_status | char(1) | N | A = active at order cutoff. X = cancelled before cutoff. | See Codes |
| sales.fact\_order\_line | dc\_id | tinyint | N | Distribution center that shipped (or should have shipped) the line. | FK dim\_dc |
| sales.fact\_order\_line | cust\_nbr | int | N | Ship-to account. | FK dim\_customer |
| sales.fact\_order\_line | item\_nbr | int | N | Item ordered. Stays the original item when a substitute ships. | FK dim\_item |
| sales.fact\_order\_line | order\_ts | datetime2(0) | N | When the order was entered, local time of the DC. |   |
| sales.fact\_order\_line | sched\_ship\_date | date | N | Date the line was scheduled to go out on a route (or be picked up). | FK dim\_date |
| sales.fact\_order\_line | invoice\_date | date | Y | Date the order was invoiced. Usually the ship date, later over a weekend or holiday. | FK dim\_date |
| sales.fact\_order\_line | uom | char(2) | N | Unit the line was ordered in: CS = case, EA = each (split case). All quantities on the row are in this unit. | To get cases from EA, divide by dim\_item.units\_per\_case |
| sales.fact\_order\_line | qty\_ordered\_orig | int | Y | Quantity on the line at order cutoff (18:00 DC local time, day before ship). Frozen at cutoff. For line\_status X, the last quantity entered. | Populated for ship dates from 2025-03-16. NULL before that and cannot be rebuilt. |
| sales.fact\_order\_line | qty\_ordered\_final | int | N | Quantity on the line when it was released to the warehouse. Customer service and buyers may lower it after cutoff, often when the item is already known to be out. 0 for line\_status X. | Used by Shorts Report (RPT-117) |
| sales.fact\_order\_line | qty\_shipped | int | N | Quantity of the original item loaded. 0 if none. Does not include substitutes. Can exceed the order when the picker rounds up. | Negative on CR |
| sales.fact\_order\_line | sub\_item\_nbr | int | Y | Item sent in place of the original. NULL if none. | FK dim\_item |
| sales.fact\_order\_line | sub\_qty\_shipped | int | Y | Quantity of the substitute loaded, stated in the original line's uom. NULL if none. |   |
| sales.fact\_order\_line | short\_reason\_cd | tinyint | Y | Reason keyed by the DC for the unshipped quantity. One per line. NULL on lines with no short, and on short lines not yet coded. | FK dim\_short\_reason |
| sales.fact\_order\_line | unit\_price | decimal(9,2) | N | Invoice price per uom. For catch-weight items, price per POUND. | See dim\_item.catch\_weight\_flag |
| sales.fact\_order\_line | ext\_sales\_amt | decimal(11,2) | Y | Invoiced sales for the line, including the substitute. | Shipped value only; no use for shorts |
| sales.fact\_order\_line | line\_fill\_pct | decimal(5,2) | Y | Line fill percent as calculated by the OMS. | DEPRECATED 2025-03. Do not use in new reports. |
| sales.fact\_order\_line | route\_nbr | varchar(8) | Y | Delivery route. |   |
| sales.fact\_order\_line | etl\_load\_ts | datetime2(0) | N | When the row was last loaded (Mountain Time). | Use MAX() for a data-as-of stamp |
| sales.dim\_item | item\_nbr | int | N | Item number. | PK |
| sales.dim\_item | item\_desc | varchar(40) | N | Item description. |   |
| sales.dim\_item | pack\_size | varchar(16) | N | Pack and size as printed on the guide. | Text; do not parse |
| sales.dim\_item | units\_per\_case | smallint | N | Number of eaches in one case. |   |
| sales.dim\_item | temp\_zone | char(1) | N | D = dry, C = cooler, F = freezer. | See Codes |
| sales.dim\_item | vendor\_nbr | char(5) | N | Primary vendor. | FK dim\_vendor |
| sales.dim\_item | stock\_type | char(1) | N | S = stocked, N = non-stock special order, D = drop ship from vendor. | See Codes |
| sales.dim\_item | split\_flag | char(1) | N | Y if the item may be sold by the each. |   |
| sales.dim\_item | catch\_weight\_flag | char(1) | N | Y if the item is priced by the pound and sold by the case. |   |
| sales.dim\_item | avg\_case\_wt\_lb | decimal(6,1) | Y | Average case weight. Filled only for catch-weight items. |   |
| sales.dim\_item | item\_status | char(1) | N | A = active, I = inactive. |   |
| sales.dim\_item | buyer\_cd | char(3) | N | Buyer responsible for the item. | PLANNED, due 2026-07-24 (EDW-588). Not in the table yet. |
| sales.dim\_customer | cust\_nbr | int | N | Ship-to account number. | PK |
| sales.dim\_customer | cust\_name | varchar(60) | N | Ship-to name. |   |
| sales.dim\_customer | cust\_class | varchar(6) | N | Customer class. | See Codes |
| sales.dim\_customer | dc\_id | tinyint | N | Home DC of the account. | Report on fact\_order\_line.dc\_id, not this one |
| sales.dim\_customer | ship\_to\_state | char(2) | N | Ship-to state. |   |
| sales.dim\_customer | contract\_id | char(6) | Y | Contract the account buys under. NULL for non-contract accounts. | FK dim\_contract |
| sales.dim\_vendor | vendor\_nbr | char(5) | N | Vendor number. | PK |
| sales.dim\_vendor | vendor\_name | varchar(40) | N | Vendor name. |   |
| sales.dim\_dc | dc\_id | tinyint | N | Distribution center number. | PK |
| sales.dim\_dc | dc\_cd | char(3) | N | ABQ, ELP, LBB. |   |
| sales.dim\_dc | dc\_name | varchar(20) | N | City name. |   |
| sales.dim\_dc | time\_zone | char(2) | N | MT or CT. |   |
| sales.dim\_short\_reason | reason\_cd | tinyint | N | Short reason code. | PK |
| sales.dim\_short\_reason | reason\_short | varchar(16) | N | Label on the pick exception screen. |   |
| sales.dim\_short\_reason | reason\_desc | varchar(60) | N | Meaning. |   |
| sales.dim\_short\_reason | reason\_group | varchar(12) | N | Vendor, Warehouse, Purchasing, Customer or Unassigned. | Group by this in reports |
| sales.dim\_short\_reason | active\_flag | char(1) | N | N if the code can no longer be keyed. | Old rows may still carry it |
| sales.dim\_contract | contract\_id | char(6) | N | Contract number. | PK |
| sales.dim\_contract | contract\_name | varchar(60) | N | Contract holder. |   |
| sales.dim\_contract | cust\_class | varchar(6) | N | Customer class of the holder. |   |
| sales.dim\_contract | fill\_target\_pct | decimal(4,1) | N | Committed fill rate, in percent (97.0 means 97.0%). | Divide by 100 before comparing with a ratio |
| sales.dim\_contract | fill\_basis\_cd | varchar(4) | N | Which fill rate the contract is measured on. | See Codes |
| sales.dim\_contract | eff\_from | date | N | First day in effect. |   |
| sales.dim\_contract | eff\_to | date | N | Last day in effect. |   |
| sales.dim\_contract | acct\_exec\_email | varchar(60) | N | Account executive's sign-in address. |   |

… (14 more rows in the original file)

**Sheet: Codes**

| Column | Code | Meaning |
|---|---|---|
| order\_type | RG | Regular route order |
| order\_type | AD | Add-on to a route order, entered before cutoff |
| order\_type | WC | Will call, customer picks up at the dock |
| order\_type | CR | Credit or return |
| order\_type | SM | Sales sample, no charge |
| order\_type | XF | Transfer between DCs |
| line\_status | A | Active at cutoff |
| line\_status | X | Cancelled before cutoff |
| uom | CS | Case |
| uom | EA | Each |
| stock\_type | S | Stocked |
| stock\_type | N | Non-stock, special order |
| stock\_type | D | Drop ship, never enters a DC |
| temp\_zone | D | Dry |
| temp\_zone | C | Cooler |
| temp\_zone | F | Freezer |
| cust\_class | STREET | Independent restaurants |
| cust\_class | CHAIN | Chain and franchise restaurants |
| cust\_class | K12 | Schools |
| cust\_class | HLTH | Hospitals and senior living |
| cust\_class | GOV | Government and corrections |
| cust\_class | INT | Internal: employee purchase, test kitchen |
| fill\_basis\_cd | ORIG | Original item only; substitutes do not count |
| fill\_basis\_cd | SUBS | Substitutes count as filled. The OMS only offers substitutes the customer has approved |
| fill\_basis\_cd | ADJ | Original item only; vendor-caused shorts excused |
| kpi\_cd | FILL | Fill rate |
| kpi\_cd | FILL\_ADJ | Adjusted fill rate |

**Sheet: Reason codes**

| reason\_cd | reason\_short | reason\_desc | reason\_group | active\_flag |
|---|---|---|---|---|
| 10 | MFR OUT | Manufacturer out of stock | Vendor | Y |
| 11 | MFR OUT (OLD) | Replaced by 10, Jan 2024 | Vendor | N |
| 12 | VENDOR LATE | Inbound PO past due at pick | Vendor | Y |
| 15 | ALLOCATION | Vendor allocation below order | Vendor | Y |
| 18 | RECALL/HOLD | Recall or vendor quality hold | Vendor | Y |
| 20 | NOT IN SLOT | On hand in WMS, not found at slot | Warehouse | Y |
| 22 | DAMAGED | Damaged at pick or staging | Warehouse | Y |
| 25 | MISPICK | Wrong item or count picked | Warehouse | Y |
| 28 | LEFT ON DOCK | Not loaded, incl. truck cubed out | Warehouse | Y |
| 30 | UNDERBOUGHT | Buyer order below demand | Purchasing | Y |
| 32 | ITEM SETUP | Item not set up or not slotted in time | Purchasing | Y |
| 40 | CREDIT HOLD | Customer on credit hold at release | Customer | Y |
| 45 | CUST CANCEL | Customer cut or cancelled after cutoff | Customer | Y |
| 99 | UNASSIGNED | No reason keyed | Unassigned | Y |

**Sheet: Change log**

| Date | By | Change |
|---|---|---|
| 2024-01-08 | T. Chavez | Reason code 11 closed, replaced by 10. |
| 2025-03-16 | T. Chavez | qty\_ordered\_orig added to fact\_order\_line. line\_fill\_pct deprecated. |
| 2025-12-22 | T. Chavez | FY2026 targets loaded to ref\_kpi\_target. |
| 2026-03-30 | T. Chavez | dim\_contract added; contract\_id added to dim\_customer. |
| 2026-07-10 | T. Chavez | buyer\_cd listed as planned on dim\_item (EDW-588). |

## EDW\_validation\_extract\_FY26W27.xlsx

[Open the file](inputs/EDW_validation_extract_FY26W27.xlsx) · Excel workbook, 168 KB

**Sheet: About**

| Validation extract FY26 W27 |   |
|---|---|
| Source | EDW (SQL Server, database EDW, schema sales), tables as named on each tab |
| Pulled | 2026-07-13 07:40 MT by T. Chavez, after the 04:10 load. Reason codes for the week were closed. |
| Week | FY26 W27, Sunday 2026-06-28 to Saturday 2026-07-04. No routes ran Sunday or Saturday. |
| Rows | 2,100 order lines. Every line for 65 customers where sched\_ship\_date OR invoice\_date falls in the week. It is a slice of customers, not the whole company, so totals will not match anything published. |
| Why both dates | The current Shorts Report runs on invoice\_date and the new dashboard runs on sched\_ship\_date. Both can be run from this file. |
| Dimension tabs | Cut to the rows this slice uses, except dim\_short\_reason, dim\_contract, dim\_dc and ref\_kpi\_target, which are complete. |
| Left out | route\_nbr, ext\_sales\_amt, line\_fill\_pct and etl\_load\_ts from fact\_order\_line. dim\_date is not included; the week above is all you need from it. |
| Blanks | A blank cell is a NULL in the table. |

**Sheet: fact\_order\_line**

| order\_nbr | line\_nbr | order\_type | line\_status | dc\_id | cust\_nbr | item\_nbr | order\_ts | sched\_ship\_date | invoice\_date | uom | qty\_ordered\_orig | qty\_ordered\_final | qty\_shipped | sub\_item\_nbr | sub\_qty\_shipped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4418232 | 1 | RG | A | 1 | 105440 | 211859 | 2026-06-26 15:21 | 2026-06-27 | 2026-06-29 | CS | 2 | 2 | 2 |   |   |
| 4418232 | 2 | RG | A | 1 | 105440 | 210485 | 2026-06-26 15:21 | 2026-06-27 | 2026-06-29 | CS | 2 | 2 | 2 |   |   |
| 4418232 | 3 | RG | A | 1 | 105440 | 211487 | 2026-06-26 15:21 | 2026-06-27 | 2026-06-29 | CS | 3 | 3 | 3 |   |   |
| 4418232 | 4 | RG | A | 1 | 105440 | 210879 | 2026-06-26 15:21 | 2026-06-27 | 2026-06-29 | CS | 2 | 2 | 2 |   |   |
| 4418232 | 5 | RG | A | 1 | 105440 | 211670 | 2026-06-26 15:21 | 2026-06-27 | 2026-06-29 | CS | 1 | 1 | 1 |   |   |
| 4418232 | 6 | RG | A | 1 | 105440 | 211559 | 2026-06-26 15:21 | 2026-06-27 | 2026-06-29 | CS | 6 | 6 | 6 |   |   |
| 4418232 | 7 | RG | A | 1 | 105440 | 210916 | 2026-06-26 15:21 | 2026-06-27 | 2026-06-29 | CS | 2 | 2 | 2 |   |   |
| 4418240 | 1 | RG | A | 1 | 105498 | 210693 | 2026-06-26 17:23 | 2026-06-27 | 2026-06-29 | CS | 12 | 12 | 12 |   |   |
| 4418240 | 2 | RG | A | 1 | 105498 | 211276 | 2026-06-26 17:23 | 2026-06-27 | 2026-06-29 | CS | 1 | 1 | 1 |   |   |
| 4418240 | 3 | RG | A | 1 | 105498 | 210832 | 2026-06-26 17:23 | 2026-06-27 | 2026-06-29 | CS | 3 | 3 | 3 |   |   |
| 4418240 | 4 | RG | A | 1 | 105498 | 211511 | 2026-06-26 17:23 | 2026-06-27 | 2026-06-29 | CS | 4 | 4 | 4 |   |   |
| 4418240 | 5 | RG | A | 1 | 105498 | 210429 | 2026-06-26 17:23 | 2026-06-27 | 2026-06-29 | CS | 1 | 1 | 1 |   |   |
| 4418240 | 6 | RG | A | 1 | 105498 | 210529 | 2026-06-26 17:23 | 2026-06-27 | 2026-06-29 | EA | 4 | 4 | 4 |   |   |
| 4418240 | 7 | RG | A | 1 | 105498 | 211160 | 2026-06-26 17:23 | 2026-06-27 | 2026-06-29 | CS | 3 | 3 | 3 |   |   |
| 4418240 | 8 | RG | A | 1 | 105498 | 211474 | 2026-06-26 17:23 | 2026-06-27 | 2026-06-29 | EA | 3 | 3 | 3 |   |   |
| 4418240 | 9 | RG | A | 1 | 105498 | 210751 | 2026-06-26 17:23 | 2026-06-27 | 2026-06-29 | CS | 2 | 2 | 2 |   |   |
| 4418240 | 10 | RG | A | 1 | 105498 | 210492 | 2026-06-26 17:23 | 2026-06-27 | 2026-06-29 | CS | 1 | 0 | 0 |   |   |
| 4418240 | 11 | RG | A | 1 | 105498 | 210255 | 2026-06-26 17:23 | 2026-06-27 | 2026-06-29 | CS | 2 | 2 | 2 |   |   |
| 4418240 | 12 | RG | A | 1 | 105498 | 210711 | 2026-06-26 17:23 | 2026-06-27 | 2026-06-29 | CS | 4 | 0 | 0 | 210693 | 4 |
| 4418240 | 13 | RG | A | 1 | 105498 | 210958 | 2026-06-26 17:23 | 2026-06-27 | 2026-06-29 | CS | 2 | 2 | 2 |   |   |
| 4418240 | 14 | RG | A | 1 | 105498 | 210629 | 2026-06-26 17:23 | 2026-06-27 | 2026-06-29 | CS | 5 | 5 | 5 |   |   |
| 4418249 | 1 | RG | A | 1 | 105750 | 211184 | 2026-06-26 08:42 | 2026-06-27 | 2026-06-29 | CS | 2 | 2 | 2 |   |   |
| 4418249 | 2 | RG | A | 1 | 105750 | 211487 | 2026-06-26 08:42 | 2026-06-27 | 2026-06-29 | CS | 1 | 1 | 1 |   |   |
| 4418249 | 3 | RG | A | 1 | 105750 | 211251 | 2026-06-26 08:42 | 2026-06-27 | 2026-06-29 | CS | 3 | 3 | 3 |   |   |
| 4418249 | 4 | RG | A | 1 | 105750 | 210461 | 2026-06-26 08:42 | 2026-06-27 | 2026-06-29 | CS | 1 | 1 | 1 |   |   |
| 4418249 | 5 | RG | A | 1 | 105750 | 211454 | 2026-06-26 08:42 | 2026-06-27 | 2026-06-29 | CS | 1 | 1 | 1 |   |   |
| 4418249 | 6 | RG | A | 1 | 105750 | 211054 | 2026-06-26 08:42 | 2026-06-27 | 2026-06-29 | CS | 2 | 2 | 2 |   |   |
| 4418249 | 7 | RG | A | 1 | 105750 | 210554 | 2026-06-26 08:42 | 2026-06-27 | 2026-06-29 | CS | 4 | 4 | 4 |   |   |
| 4418249 | 8 | RG | A | 1 | 105750 | 210814 | 2026-06-26 08:42 | 2026-06-27 | 2026-06-29 | EA | 3 | 3 | 3 |   |   |
| 4418249 | 9 | RG | A | 1 | 105750 | 210429 | 2026-06-26 08:42 | 2026-06-27 | 2026-06-29 | CS | 1 | 1 | 1 |   |   |
| 4418249 | 10 | RG | A | 1 | 105750 | 211969 | 2026-06-26 08:42 | 2026-06-27 | 2026-06-29 | CS | 3 | 3 | 3 |   |   |
| 4418249 | 11 | RG | A | 1 | 105750 | 210662 | 2026-06-26 08:42 | 2026-06-27 | 2026-06-29 | CS | 3 | 0 | 0 |   |   |
| 4418249 | 12 | RG | A | 1 | 105750 | 211391 | 2026-06-26 08:42 | 2026-06-27 | 2026-06-29 | CS | 5 | 5 | 5 |   |   |
| 4418249 | 13 | RG | A | 1 | 105750 | 211859 | 2026-06-26 08:42 | 2026-06-27 | 2026-06-29 | CS | 9 | 9 | 9 |   |   |
| 4418249 | 14 | RG | A | 1 | 105750 | 210843 | 2026-06-26 08:42 | 2026-06-27 | 2026-06-29 | CS | 2 | 2 | 2 |   |   |
| 4418255 | 1 | RG | A | 2 | 106099 | 210832 | 2026-06-26 16:56 | 2026-06-27 | 2026-06-29 | CS | 3 | 3 | 3 |   |   |
| 4418255 | 2 | RG | A | 2 | 106099 | 211083 | 2026-06-26 16:56 | 2026-06-27 | 2026-06-29 | EA | 3 | 3 | 3 |   |   |
| 4418255 | 3 | RG | A | 2 | 106099 | 211072 | 2026-06-26 16:56 | 2026-06-27 | 2026-06-29 | EA | 4 | 4 | 4 |   |   |
| 4418255 | 4 | RG | A | 2 | 106099 | 211590 | 2026-06-26 16:56 | 2026-06-27 | 2026-06-29 | CS | 3 | 3 | 3 |   |   |
| 4418255 | 5 | RG | A | 2 | 106099 | 211294 | 2026-06-26 16:56 | 2026-06-27 | 2026-06-29 | CS | 2 | 2 | 2 |   |   |
| 4418255 | 6 | RG | X | 2 | 106099 | 211367 | 2026-06-26 16:56 | 2026-06-27 | 2026-06-29 | CS | 3 | 0 | 0 |   |   |
| 4418255 | 7 | RG | A | 2 | 106099 | 211566 | 2026-06-26 16:56 | 2026-06-27 | 2026-06-29 | CS | 4 | 4 | 4 |   |   |
| 4418255 | 8 | RG | A | 2 | 106099 | 211325 | 2026-06-26 16:56 | 2026-06-27 | 2026-06-29 | CS | 1 | 1 | 1 |   |   |
| 4418255 | 9 | RG | A | 2 | 106099 | 212095 | 2026-06-26 16:56 | 2026-06-27 | 2026-06-29 | CS | 2 | 2 | 0 |   |   |
| 4418258 | 1 | RG | A | 2 | 106180 | 210321 | 2026-06-26 14:29 | 2026-06-27 | 2026-06-29 | CS | 3 | 3 | 3 |   |   |
| 4418258 | 2 | RG | A | 2 | 106180 | 211474 | 2026-06-26 14:29 | 2026-06-27 | 2026-06-29 | EA | 4 | 4 | 4 |   |   |
| 4418258 | 3 | RG | A | 2 | 106180 | 211109 | 2026-06-26 14:29 | 2026-06-27 | 2026-06-29 | EA | 5 | 5 | 5 |   |   |
| 4418258 | 4 | RG | A | 2 | 106180 | 210669 | 2026-06-26 14:29 | 2026-06-27 | 2026-06-29 | CS | 5 | 5 | 5 |   |   |
| 4418258 | 5 | RG | A | 2 | 106180 | 210989 | 2026-06-26 14:29 | 2026-06-27 | 2026-06-29 | CS | 1 | 1 | 1 |   |   |
| 4418258 | 6 | RG | A | 2 | 106180 | 210405 | 2026-06-26 14:29 | 2026-06-27 | 2026-06-29 | CS | 4 | 4 | 4 |   |   |
| 4418258 | 7 | RG | A | 2 | 106180 | 211841 | 2026-06-26 14:29 | 2026-06-27 | 2026-06-29 | EA | 8 | 8 | 0 |   |   |
| 4418258 | 8 | RG | A | 2 | 106180 | 210352 | 2026-06-26 14:29 | 2026-06-27 | 2026-06-29 | CS | 1 | 0 | 0 |   |   |
| 4418258 | 9 | RG | A | 2 | 106180 | 211883 | 2026-06-26 14:29 | 2026-06-27 | 2026-06-29 | CS | 7 | 7 | 7 |   |   |
| 4418258 | 10 | RG | A | 2 | 106180 | 210536 | 2026-06-26 14:29 | 2026-06-27 | 2026-06-29 | CS | 3 | 3 | 3 |   |   |
| 4418258 | 11 | RG | A | 2 | 106180 | 210832 | 2026-06-26 14:29 | 2026-06-27 | 2026-06-29 | CS | 1 | 1 | 1 |   |   |
| 4418265 | 1 | RG | A | 3 | 106562 | 210640 | 2026-06-26 16:50 | 2026-06-27 | 2026-06-29 | EA | 3 | 3 | 3 |   |   |
| 4418265 | 2 | RG | A | 3 | 106562 | 211883 | 2026-06-26 16:50 | 2026-06-27 | 2026-06-29 | CS | 2 | 2 | 2 |   |   |
| 4418265 | 3 | RG | A | 3 | 106562 | 211616 | 2026-06-26 16:50 | 2026-06-27 | 2026-06-29 | CS | 2 | 2 | 2 |   |   |
| 4418265 | 4 | RG | A | 3 | 106562 | 211367 | 2026-06-26 16:50 | 2026-06-27 | 2026-06-29 | CS | 2 | 2 | 2 |   |   |

… (2,041 more rows and more columns in the original file)

**Sheet: dim\_item**

| item\_nbr | item\_desc | pack\_size | units\_per\_case | temp\_zone | vendor\_nbr | stock\_type | split\_flag | catch\_weight\_flag | avg\_case\_wt\_lb | item\_status |
|---|---|---|---|---|---|---|---|---|---|---|
| 210147 | CHEESE CHEDDAR MILD SHRD | 4/5 LB | 4 | C | V1037 | S | Y | N |   | A |
| 210154 | CHEESE MONTEREY JACK SHRD | 4/5 LB | 4 | C | V1037 | S | Y | N |   | A |
| 210165 | CHEESE AMERICAN SLCD 160CT | 4/5 LB | 4 | C | V1037 | S | Y | N |   | A |
| 210183 | CHEESE MOZZ LMPS SHRD | 6/5 LB | 6 | C | V1172 | S | Y | N |   | A |
| 210201 | CHEESE PARMESAN GRATED | 4/5 LB | 4 | C | V1172 | S | Y | N |   | A |
| 210212 | CHEESE COTIJA CRUMBLED | 6/2 LB | 6 | C | V1037 | S | Y | N |   | A |
| 210219 | MILK 1% HALF PINT | 50/8 OZ | 50 | C | V1022 | S | N | N |   | A |
| 210237 | MILK CHOC FF HALF PINT | 50/8 OZ | 50 | C | V1022 | S | N | N |   | A |
| 210255 | MILK 2% GALLON | 4/1 GAL | 4 | C | V1022 | S | Y | N |   | A |
| 210279 | SOUR CREAM CULTURED | 4/5 LB | 4 | C | V1022 | S | Y | N |   | A |
| 210303 | BUTTER SOLID SALTED | 36/1 LB | 36 | C | V1022 | S | Y | N |   | A |
| 210321 | CREAM HEAVY WHIPPING 36% | 12/32 OZ | 12 | C | V1022 | S | Y | N |   | A |
| 210339 | YOGURT STRAWBERRY LF CUP | 48/4 OZ | 48 | C | V1022 | S | N | N |   | A |
| 210352 | EGGS SHELL LARGE LOOSE | 15 DZ | 15 | C | V1014 | S | N | N |   | A |
| 210370 | EGG LIQUID WHOLE | 15/2 LB | 15 | C | V1014 | S | Y | N |   | A |
| 210394 | BEEF GROUND 80/20 FINE | 8/10 LB | 8 | C | V1041 | S | N | N |   | A |
| 210405 | BEEF PATTY 4/1 80/20 FZ | 40/4 OZ | 40 | F | V1041 | S | N | N |   | A |
| 210418 | BEEF RIBEYE LIPON CH | 5/14 UP | 1 | C | V1041 | S | N | Y | 74.5 | A |
| 210429 | BEEF BRISKET PACKER CH | 5/13 UP | 1 | C | V1041 | S | N | Y | 71 | A |
| 210436 | BEEF INSIDE SKIRT | 4/15 AVG | 1 | C | V1041 | S | N | Y | 58 | A |
| 210443 | BEEF SHREDDED COOKED | 2/5 LB | 2 | F | V1041 | S | N | N |   | A |
| 210461 | PORK BUTT BONELESS | 6/10 AVG | 1 | C | V1167 | S | N | Y | 62 | A |
| 210485 | PORK CARNITA MEAT DICED | 4/10 AVG | 1 | C | V1167 | S | N | Y | 40.5 | A |
| 210492 | PORK LOIN BONELESS CC | 6/9 AVG | 1 | C | V1167 | S | N | Y | 54 | A |
| 210505 | BACON LAYFLAT 14/18 | 1/15 LB | 1 | C | V1167 | S | N | N |   | A |
| 210529 | SAUSAGE CHORIZO BULK | 6/2 LB | 6 | F | V1167 | S | Y | N |   | A |
| 210536 | HAM PIT BUFFET | 2/13 AVG | 1 | C | V1167 | S | N | Y | 26.5 | A |
| 210554 | CHICKEN BRST RNDM BNLS | 4/10 LB | 4 | C | V1058 | S | N | N |   | A |
| 210561 | CHICKEN WING JMBO 1ST/2ND | 4/10 LB | 4 | C | V1058 | S | N | N |   | A |
| 210568 | CHICKEN THIGH BNLS SKLS | 4/10 LB | 4 | C | V1058 | S | N | N |   | A |
| 210579 | CHICKEN TENDER BRD FC | 2/5 LB | 2 | F | V1058 | S | N | N |   | A |
| 210592 | CHICKEN PATTY BRD WG CN | 148/3.49 OZ | 148 | F | V1058 | S | N | N |   | A |
| 210616 | CHICKEN NUGGET WG CN | 5/6.05 LB | 5 | F | V1058 | S | N | N |   | A |
| 210629 | TURKEY BREAST SLCD 1 OZ | 6/2 LB | 6 | C | V1058 | S | Y | N |   | A |
| 210640 | SHRIMP WHITE P&amp;D 26/30 | 5/2 LB | 5 | F | V1063 | S | Y | N |   | A |
| 210651 | COD LOIN 4 OZ | 1/10 LB | 1 | F | V1063 | S | N | N |   | A |
| 210662 | TILAPIA FILLET 5-7 OZ | 1/10 LB | 1 | F | V1063 | S | N | N |   | A |
| 210669 | CATFISH FILLET 5-7 OZ | 1/15 LB | 1 | F | V1063 | S | N | N |   | A |
| 210693 | FRY STRAIGHT 3/8 XLF | 6/5 LB | 6 | F | V1079 | S | N | N |   | A |
| 210711 | FRY CRINKLE 1/2 OVENABLE | 6/5 LB | 6 | F | V1079 | S | N | N |   | A |
| 210718 | HASHBROWN PATTY OVAL | 6/5 LB | 6 | F | V1079 | S | N | N |   | A |
| 210731 | TATER BARREL FZ | 6/5 LB | 6 | F | V1079 | S | N | N |   | A |
| 210738 | POTATO MASHED PEARLS | 12/28 OZ | 12 | D | V1079 | S | Y | N |   | A |
| 210751 | CHILE GREEN DICED MEDIUM FZ | 6/5 LB | 6 | F | V1085 | S | Y | N |   | A |
| 210758 | CHILE GREEN WHOLE ROASTED | 6/5 LB | 6 | F | V1085 | S | Y | N |   | A |
| 210776 | CHILE GREEN DICED HOT FZ | 6/5 LB | 6 | F | V1085 | S | Y | N |   | A |
| 210783 | CHILE RED PUREE FZ | 6/5 LB | 6 | F | V1085 | S | Y | N |   | A |
| 210790 | CHILE RED POD GROUND | 6/2 LB | 6 | D | V1085 | S | Y | N |   | A |
| 210814 | SALSA ROJA FIRE ROASTED | 4/1 GAL | 4 | C | V1085 | S | Y | N |   | A |
| 210832 | ENCHILADA SAUCE RED | 6/#10 | 6 | D | V1085 | S | Y | N |   | A |
| 210843 | TORTILLA FLOUR 6 IN | 24/12 CT | 24 | D | V1090 | S | N | N |   | A |
| 210850 | TORTILLA FLOUR 10 IN | 12/12 CT | 12 | D | V1090 | S | N | N |   | A |
| 210861 | TORTILLA FLOUR 12 IN | 6/12 CT | 6 | D | V1090 | S | N | N |   | A |
| 210879 | TORTILLA CORN YELLOW 6 IN | 12/60 CT | 12 | D | V1090 | S | N | N |   | A |
| 210892 | TORTILLA CHIP TRI CUT RAW | 1/30 LB | 1 | D | V1090 | S | N | N |   | A |
| 210905 | TAMALE PORK RED 5 OZ | 48/5 OZ | 48 | F | V1090 | S | N | N |   | A |
| 210916 | SOPAIPILLA DOUGH 4X4 | 144/1.5 OZ | 144 | F | V1090 | S | N | N |   | A |
| 210923 | BUN HAMBURGER WG 4 IN | 12/12 CT | 12 | F | V1121 | S | N | N |   | A |
| 210947 | BUN HOAGIE 6 IN SLCD | 12/6 CT | 12 | F | V1121 | S | N | N |   | A |

… (78 more rows in the original file)

**Sheet: dim\_customer**

| cust\_nbr | cust\_name | cust\_class | dc\_id | ship\_to\_state | contract\_id |
|---|---|---|---|---|---|
| 104213 | Belen Crossing Elementary Summer Meals | K12 | 1 | NM | C-2214 |
| 104240 | Los Cerros Middle School | K12 | 1 | NM | C-2214 |
| 104306 | Bosque Farms Central Kitchen | K12 | 1 | NM | C-2214 |
| 104364 | Socorro Vista Schools Commissary | K12 | 1 | NM | C-2214 |
| 104430 | Isleta Road Academy | K12 | 1 | NM | C-2214 |
| 104457 | Caprock Central Kitchen | K12 | 3 | TX | C-2240 |
| 104484 | Yellow House Elementary Summer Meals | K12 | 3 | TX | C-2240 |
| 104550 | Slaton Road Middle School | K12 | 3 | TX | C-2240 |
| 104608 | High Mesa Medical Center - Main | HLTH | 1 | NM | C-2231 |
| 104635 | High Mesa Rehabilitation Hospital | HLTH | 1 | NM | C-2231 |
| 104701 | High Mesa Westside | HLTH | 1 | NM | C-2231 |
| 104714 | High Mesa Las Cruces | HLTH | 2 | NM | C-2231 |
| 104741 | Adobe Skillet #04 Coors | CHAIN | 1 | NM | C-2252 |
| 104799 | Adobe Skillet #07 Menaul | CHAIN | 1 | NM | C-2252 |
| 104865 | Adobe Skillet #11 Rio Rancho | CHAIN | 1 | NM | C-2252 |
| 104931 | Adobe Skillet #12 Santa Fe | CHAIN | 1 | NM | C-2252 |
| 104972 | Adobe Skillet #18 Mesa Hills | CHAIN | 2 | TX | C-2252 |
| 105030 | Adobe Skillet #21 Zaragoza | CHAIN | 2 | TX | C-2252 |
| 105088 | Adobe Skillet #23 Las Cruces | CHAIN | 2 | NM | C-2252 |
| 105101 | Adobe Skillet #30 Slide Rd | CHAIN | 3 | TX | C-2252 |
| 105159 | EPD Clovis Facility Kitchen | GOV | 3 | NM | C-2257 |
| 105200 | EPD Roswell Facility Kitchen | GOV | 3 | NM | C-2257 |
| 105213 | EPD Estancia Facility Kitchen | GOV | 1 | NM | C-2257 |
| 105226 | Franklin Senior Living - Kern Place | HLTH | 2 | TX | C-2263 |
| 105267 | Franklin Senior Living - Horizon | HLTH | 2 | TX | C-2263 |
| 105333 | Franklin Senior Living - Mesilla Park | HLTH | 2 | NM | C-2263 |
| 105399 | La Puerta Azul | STREET | 1 | NM |   |
| 105440 | Nob Hill Griddle | STREET | 1 | NM |   |
| 105498 | Casa Orilla Restaurante | STREET | 1 | NM |   |
| 105539 | Tia Berta's Kitchen | STREET | 1 | NM |   |
| 105580 | The Copper Ladle | STREET | 1 | NM |   |
| 105638 | Barelas Street Cafe | STREET | 1 | NM |   |
| 105696 | Rosario's on Fourth | STREET | 1 | NM |   |
| 105709 | Cottonwood Taproom | STREET | 1 | NM |   |
| 105750 | Smokehouse 66 | STREET | 1 | NM |   |
| 105777 | Canyon Rim Bistro | STREET | 1 | NM |   |
| 105790 | Plaza Vieja Cantina | STREET | 1 | NM |   |
| 105848 | Turquoise Trail Diner | STREET | 1 | NM |   |
| 105861 | Placitas Wood Fired Pizza | STREET | 1 | NM |   |
| 105888 | Jemez Crossing Cafe | STREET | 1 | NM |   |
| 105946 | Gallup Junction Grill | STREET | 1 | NM |   |
| 105959 | El Vado Breakfast House | STREET | 1 | NM |   |
| 106000 | Corrales Barn Kitchen | STREET | 1 | NM |   |
| 106058 | Monte Largo Golf Club | STREET | 1 | NM |   |
| 106099 | Los Dos Primos | STREET | 2 | TX |   |
| 106140 | Mariscos Costa Brava | STREET | 2 | TX |   |
| 106167 | Sunland BBQ | STREET | 2 | TX |   |
| 106180 | Cafe Montoya | STREET | 2 | TX |   |
| 106207 | Segundo Barrio Tacos | STREET | 2 | TX |   |
| 106234 | Mesa Street Pizza | STREET | 2 | TX |   |
| 106300 | Anthony Gap Steakhouse | STREET | 2 | TX |   |
| 106327 | Organ Mountain Brewpub | STREET | 2 | NM |   |
| 106354 | Upper Valley Creamery Cafe | STREET | 2 | TX |   |
| 106395 | Hatch Road Chile Stop | STREET | 2 | NM |   |
| 106422 | Broadway Smokehouse | STREET | 3 | TX |   |
| 106480 | Depot District Tavern | STREET | 3 | TX |   |
| 106521 | Cotton Row Cafe | STREET | 3 | TX |   |
| 106562 | Buffalo Lake Catfish | STREET | 3 | TX |   |
| 106603 | Hub City Pancake House | STREET | 3 | TX |   |

… (6 more rows in the original file)

**Sheet: dim\_vendor**

| vendor\_nbr | vendor\_name |
|---|---|
| V1014 | Harvest Crown Foods |
| V1022 | Two Forks Dairy Co-op |
| V1037 | Pecos Valley Cheese Co. |
| V1041 | Bluestem Beef Packers |
| V1058 | Cardwell Poultry |
| V1063 | Northport Seafood Importers |
| V1079 | Golden Acre Potato |
| V1085 | Mesilla Chile Products |
| V1090 | Tres Lunas Tortilla |
| V1102 | Brightwater Beverage |
| V1116 | Allied Paper &amp; Packaging |
| V1121 | Sunfold Bakery Products |
| V1134 | Orchard Lane Canning |
| V1140 | Kessler Oils &amp; Shortening |
| V1153 | Clearline Chemical |
| V1167 | Prairie Rose Pork |
| V1172 | Valmonte Italian Foods |
| V1188 | Greenway Produce Brokers |
| V1195 | Delmar Frozen Desserts |
| V1203 | Summit Spice &amp; Seasoning |

**Sheet: dim\_dc**

| dc\_id | dc\_cd | dc\_name | time\_zone |
|---|---|---|---|
| 1 | ABQ | Albuquerque | MT |
| 2 | ELP | El Paso | MT |
| 3 | LBB | Lubbock | CT |

**Sheet: dim\_short\_reason**

| reason\_cd | reason\_short | reason\_desc | reason\_group | active\_flag |
|---|---|---|---|---|
| 10 | MFR OUT | Manufacturer out of stock | Vendor | Y |
| 11 | MFR OUT (OLD) | Replaced by 10, Jan 2024 | Vendor | N |
| 12 | VENDOR LATE | Inbound PO past due at pick | Vendor | Y |
| 15 | ALLOCATION | Vendor allocation below order | Vendor | Y |
| 18 | RECALL/HOLD | Recall or vendor quality hold | Vendor | Y |
| 20 | NOT IN SLOT | On hand in WMS, not found at slot | Warehouse | Y |
| 22 | DAMAGED | Damaged at pick or staging | Warehouse | Y |
| 25 | MISPICK | Wrong item or count picked | Warehouse | Y |
| 28 | LEFT ON DOCK | Not loaded, incl. truck cubed out | Warehouse | Y |
| 30 | UNDERBOUGHT | Buyer order below demand | Purchasing | Y |
| 32 | ITEM SETUP | Item not set up or not slotted in time | Purchasing | Y |
| 40 | CREDIT HOLD | Customer on credit hold at release | Customer | Y |
| 45 | CUST CANCEL | Customer cut or cancelled after cutoff | Customer | Y |
| 99 | UNASSIGNED | No reason keyed | Unassigned | Y |

**Sheet: dim\_contract**

| contract\_id | contract\_name | cust\_class | fill\_target\_pct | fill\_basis\_cd | eff\_from | eff\_to | acct\_exec\_email |
|---|---|---|---|---|---|---|---|
| C-2214 | Rio Abajo Schools Purchasing Cooperative | K12 | 97 | SUBS | 2025-07-01 | 2027-06-30 | swells@tijerasprovision.com |
| C-2231 | High Mesa Health Partners GPO | HLTH | 96 | ORIG | 2024-10-01 | 2026-09-30 | swells@tijerasprovision.com |
| C-2240 | Llano Estacado School Nutrition Group | K12 | 96.5 | SUBS | 2025-07-01 | 2026-12-31 | swells@tijerasprovision.com |
| C-2252 | Adobe Skillet Restaurants (franchise supply) | CHAIN | 98.5 | ADJ | 2025-03-01 | 2028-02-29 | jortega@tijerasprovision.com |
| C-2257 | Eastern Plains Detention Food Service | GOV | 95 | SUBS | 2026-01-01 | 2026-12-31 | jortega@tijerasprovision.com |
| C-2263 | Franklin Senior Living Communities | HLTH | 97 | ADJ | 2026-04-01 | 2029-03-31 | jortega@tijerasprovision.com |
| C-2187 | Vado Verde Cafes (expired, not renewed) | CHAIN | 97.5 | ORIG | 2023-01-01 | 2025-12-31 | jortega@tijerasprovision.com |

**Sheet: ref\_kpi\_target**

| kpi\_cd | dc\_id | target\_pct | eff\_from | eff\_to |
|---|---|---|---|---|
| FILL | 0 | 96 | 2024-12-29 | 2025-12-27 |
| FILL | 1 | 96.5 | 2024-12-29 | 2025-12-27 |
| FILL | 2 | 96 | 2024-12-29 | 2025-12-27 |
| FILL | 3 | 94 | 2024-12-29 | 2025-12-27 |
| FILL\_ADJ | 0 | 98 | 2024-12-29 | 2025-12-27 |
| FILL | 0 | 96.5 | 2025-12-28 | 2026-12-26 |
| FILL | 1 | 97 | 2025-12-28 | 2026-12-26 |
| FILL | 2 | 96.5 | 2025-12-28 | 2026-12-26 |
| FILL | 3 | 95 | 2025-12-28 | 2026-12-26 |
| FILL\_ADJ | 0 | 98.5 | 2025-12-28 | 2026-12-26 |

## RPT-117\_Shorts\_Report.sql

[Open the file](inputs/RPT-117_Shorts_Report.sql) · SQL code, 2 KB

```
/* ------------------------------------------------------------------
   RPT-117  Shorts Report (weekly, Excel)
   Database:  EDW        Schema: sales
   Run:       Mondays by hand, results pasted into Shorts_Report.xlsx
   Sent to:   Supply Chain, Purchasing, DC managers, Contract Sales

   2021-11-02  C. Coleman   first version
   2022-06-14  T. Chavez    moved from OMS copy to EDW
   2023-02-27  T. Chavez    dropped credits (CR)
   2024-09-09  T. Chavez    ISNULL on sub_qty_shipped

   Tab 1 (Fill by DC) is query 1. The "Company" line on tab 1 is an
   Excel formula: =AVERAGE() of the three DC fill percents.
   Tab 2 (Shorts) is query 2.
------------------------------------------------------------------- */
DECLARE @wk_start date = '2026-06-28';
DECLARE @wk_end   date = '2026-07-04';

/* 1. Fill by DC */
SELECT  d.dc_cd,
        SUM(f.qty_ordered_final)                              AS ordered,
        SUM(f.qty_shipped + ISNULL(f.sub_qty_shipped, 0))     AS shipped,
        100.0 * SUM(f.qty_shipped + ISNULL(f.sub_qty_shipped, 0))
              / NULLIF(SUM(f.qty_ordered_final), 0)           AS fill_pct
FROM    sales.fact_order_line f
JOIN    sales.dim_dc d ON d.dc_id = f.dc_id
WHERE   f.invoice_date BETWEEN @wk_start AND @wk_end
  AND   f.order_type <> 'CR'
GROUP BY d.dc_cd
ORDER BY d.dc_cd;

/* 2. Shorts list */
SELECT  d.dc_cd, f.order_nbr, c.cust_name, i.item_nbr, i.item_desc,
        f.qty_ordered_final, f.qty_shipped, f.sub_qty_shipped,
        f.qty_ordered_final - f.qty_shipped
          - ISNULL(f.sub_qty_shipped, 0)                      AS short_qty,
        r.reason_short
FROM    sales.fact_order_line f
JOIN    sales.dim_dc d            ON d.dc_id    = f.dc_id
JOIN    sales.dim_customer c      ON c.cust_nbr = f.cust_nbr
JOIN    sales.dim_item i          ON i.item_nbr = f.item_nbr
LEFT JOIN sales.dim_short_reason r ON r.reason_cd = f.short_reason_cd
WHERE   f.invoice_date BETWEEN @wk_start AND @wk_end
  AND   f.order_type <> 'CR'
  AND   f.qty_ordered_final > f.qty_shipped + ISNULL(f.sub_qty_shipped, 0)
ORDER BY d.dc_cd, short_qty DESC;
```
