# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DC measures.docx

[Open the file](output/DC%20measures.docx) · Word document, 45 KB

Birch River Hardwood Products, Inc. \| Nitro, Grove City and Concord \| Draft of April 16, 2026 \| Starts with the April report

Starting with the April report, all three DCs use the same eight measures, figured the same way. The headline is **On time and complete**: how often the customer got the whole order by the day we promised. The other seven say why it moved, whether the order arrived right, whether we can trust the inventory, and what it cost.

This document has the definition, target and color points for each measure, and the steps to figure it. Q1 2026 is restated on this basis in the workbook “DC scorecard Q1 2026.” The Q1 counts are printed under each measure here so you can check your own pull.

#### The eight measures

| **Measure**                            | **What it counts**                                         | **Target**   | **Yellow**     | **Red**           |
|----------------------------------------|------------------------------------------------------------|--------------|----------------|-------------------|
| **1. On time and complete (headline)** | Delivered orders that were both on time and complete       | 85.0%        | 80.0% to 84.9% | Under 80.0%       |
| **2. On time**                         | Delivered orders that landed on or before the promise date | 95.0%        | 90.0% to 94.9% | Under 90.0%       |
| **3. Shipped complete**                | Orders where every line went in full on the first shipment | 90.0%        | 85.0% to 89.9% | Under 85.0%       |
| **4. Distribution claims**             | Claims we caused, per 1,000 order lines shipped            | 5.5          | 5.6 to 7.0     | Over 7.0          |
| **5. Mill claims**                     | Claims the mills caused, per 1,000 order lines shipped     | 3.5          | 3.6 to 4.4     | Over 4.4          |
| **6. Inventory accuracy**              | Bins where the first count equals the system               | 97.0%        | 94.0% to 96.9% | Under 94.0%       |
| **7. Handling cost**                   | Warehouse cost a DC manager controls, per MSF shipped      | By DC, below | Up to 5% over  | More than 5% over |
| **8. Freight cost**                    | What we pay to deliver, per MSF delivered                  | By DC, below | Up to 5% over  | More than 5% over |

| **Cost per MSF** | **Handling target** | **Handling red** | **Freight target** | **Freight red** |
|------------------|---------------------|------------------|--------------------|-----------------|
| **Nitro**        | \$78.00             | Over \$81.90     | \$208.00           | Over \$218.40   |
| **Grove City**   | \$82.00             | Over \$86.10     | \$222.00           | Over \$233.10   |
| **Concord**      | \$83.00             | Over \$87.15     | \$260.00           | Over \$273.00   |

Service, claims and inventory targets are the same for everybody. Cost targets differ because the hauls do. Mill claims are printed by DC so we can see where they land, but they are the mills’ to fix and do not count against a DC manager.

**Distributor rule.** A DC cannot be green on On time or Shipped complete if its distributor orders alone (CLASS = DIST) are under 95% or 90%. It shows yellow. Those are the levels in the 2026 distributor agreements, and a good month with dealers must not hide a miss with distributors.

#### Rules that apply to everything

1.  **One run, one file.** Run the SO line history on the 10th of the next month, or the next working day after it. April is run on Monday, May 11. One run covers all three DCs. Everybody works from that saved file, because PODs and backorders keep changing after it. Pull the claims log and cycle counts the same day. Cost and MSF come from Barbara once the month is closed.

2.  **Orders go in the month they first ship** (SHIP_DT). The whole order goes in that month, even if a backorder follows later.

3.  **Stock orders only.** TYPE = STD. Samples and displays (SMP) are out of every order, line and claim count.

4.  **Lines the customer cancelled come out** (STAT = CX and CX_RSN = CU). Judge the order on the lines that are left. If no lines are left, the order is out.

5.  **Lines we cancelled for no stock stay in as short** (CX_RSN = NS). If we cancel a whole order for no stock, it is a miss on measures 1 to 3 in the month it was promised (measure 3 only, if will call).

6.  **Will call is VIA = WILL CALL or CPU.** Concord enters it as CPU. It is out of measures 1, 2 and 8, and in everything else.

7.  **A quarter is the three months added up,** then divided. Never average three percentages.

8.  **Color goes by the number as printed:** one decimal, cents for cost. A number right on the red line is yellow.

9.  **A reported month stays closed.** Late PODs and late news do not change it.

#### How to figure each one

##### First, mark the orders (measures 1 to 3)

- Keep the lines that count under the rules above. Every order with at least one line left is an order that counts. If it is not will call, it is also a **delivered order**.

- Set the promise date. If CHG_RSN = CU, the customer asked for the change, so use PROM_CUR. Otherwise use PROM_ORIG, no matter who moved it or why.

- The order is **on time** if DELIV_DT is on or before the promise date. Early is on time. One day late is late. There are no grace days and no weather exceptions. If DELIV_DT is blank on the run date, the order is late.

- The order is **complete** if QTY_SHIP1 equals QTY_ORD on every line that counts, trim included. Do not use QTY_SHIP_TD; that includes backorders.

##### 1. On time and complete

| **Top**       | Delivered orders that are on time and complete                                                                      |
|---------------|---------------------------------------------------------------------------------------------------------------------|
| **Bottom**    | Delivered orders                                                                                                    |
| **Watch for** | It will not equal measure 2 times measure 3. Some orders are both late and short, and measure 3 includes will call. |
| **Q1 check**  | Nitro 617 / 800 = 77.1%; Grove City 576 / 807 = 71.4%; Concord 456 / 532 = 85.7%                                    |

##### 2. On time

| **Top**      | Delivered orders that are on time. A short order still counts as on time if its first shipment was. |
|--------------|-----------------------------------------------------------------------------------------------------|
| **Bottom**   | Delivered orders                                                                                    |
| **Q1 check** | Nitro 687 / 800 = 85.9%; Grove City 708 / 807 = 87.7%; Concord 497 / 532 = 93.4%                    |

##### 3. Shipped complete

| **Top**       | Orders that are complete                                                                   |
|---------------|--------------------------------------------------------------------------------------------|
| **Bottom**    | All orders that count, will call included                                                  |
| **Watch for** | A short claim against the BOL (SH) does not change this measure. It shows up in measure 4. |
| **Q1 check**  | Nitro 910 / 1,008 = 90.3%; Grove City 701 / 862 = 81.3%; Concord 543 / 599 = 90.7%         |

##### 4 and 5. Claims

| **Source**                                       | Claims log, by RECD_DT. The claim goes in the month we received it, whenever the order shipped.                                                                       |
|--------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Top, measure 4**                               | Distribution causes: HD handling, TD transit, WI wrong item, SH short against the BOL                                                                                 |
| **Top, measure 5**                               | Mill causes: MD milling, FD finish, GR grade, MC moisture                                                                                                             |
| **Which count**                                  | STAT = APPR or OPEN. Not DENY or VOID. Count claims, not dollars.                                                                                                     |
| **When an open claim is later denied or voided** | Take one off in the month that happens. Do not reopen the old month. Save each month’s open list so you can compare. Q1 leaves 12 open.                               |
| **Bottom**                                       | Order lines shipped: every stock line on orders that shipped in the month, less any cancelled line (CU or NS). A line on backorder counts once, in the order’s month. |
| **Q1 check, 4**                                  | Nitro 19 / 3,313 = 5.7; Grove City 26 / 2,850 = 9.1; Concord 9 / 1,910 = 4.7                                                                                          |
| **Q1 check, 5**                                  | Nitro 13 / 3,313 = 3.9; Grove City 13 / 2,850 = 4.6; Concord 8 / 1,910 = 4.2                                                                                          |

##### 6. Inventory accuracy

| **Source**   | Cycle count file, first counts before any adjustment, by COUNT_DT                              |
|--------------|------------------------------------------------------------------------------------------------|
| **Top**      | Counts where CNT_QTY equals SYS_QTY exactly. Wood in a bin the system says is empty is a miss. |
| **Bottom**   | All bins counted, flooring and trim. A bin counted twice in the month counts twice.            |
| **Q1 check** | Nitro 613 / 677 = 90.5%; Grove City 600 / 628 = 95.5%; Concord 507 / 546 = 92.9%               |

##### 7. Handling cost per MSF shipped

| **Top**      | Accounts 6110, 6115, 6120, 6210, 6220, 6230, 6450 and 6530. That is all warehouse wages, overtime, payroll taxes and benefits, lift trucks, pallets and wrap, repairs, contract services (agency labor included) and utilities. |
|--------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Left out** | 6510 rent, 6520 property tax and insurance, 6540 depreciation, 6910 corporate allocation                                                                                                                                        |
| **Bottom**   | MSF shipped, from Finance’s volume sheet, will call included                                                                                                                                                                    |
| **Q1 check** | Nitro \$165,286 / 2,045.2 = \$80.82; Grove City \$187,418 / 2,146.3 = \$87.32; Concord \$100,332 / 1,183.1 = \$84.80                                                                                                            |

##### 8. Freight cost per MSF delivered

| **Top**       | Accounts 6710, 6720, 6730 and 6735: common carriers, Nitro’s own trucks, and surcharges, detention and liftgate         |
|---------------|-------------------------------------------------------------------------------------------------------------------------|
| **Left out**  | 6740 transfers between DCs. 6750 freight billed to customers; do not net it off.                                        |
| **Bottom**    | MSF shipped less will call                                                                                              |
| **Watch for** | Trim has no square footage, so its cost is in the top and not in the bottom. Trim is about 3% of sales.                 |
| **Q1 check**  | Nitro \$357,954 / 1,684.1 = \$212.55; Grove City \$464,492 / 2,038.0 = \$227.92; Concord \$279,125 / 1,062.4 = \$262.73 |

#### Seven real orders, worked through

| **Order**             | **What happened**                                                                                                        | **On time?** | **Complete?** | **Headline** |
|-----------------------|--------------------------------------------------------------------------------------------------------------------------|--------------|---------------|--------------|
| **Nitro 443482**      | Promised January 30. The mill moved it to February 9, and it landed February 9. We moved the date, so January 30 stands. | No           | Yes           | Miss         |
| **Concord 443378**    | Promised January 29. The customer asked for February 5. Landed February 4.                                               | Yes          | Yes           | Hit          |
| **Grove City 443576** | Landed a day early, but 12 pieces of hickory quarter round went on a backorder two weeks later.                          | Yes          | No            | Miss         |
| **Grove City 442332** | Landed on the promise date. We cancelled one of three lines for no stock.                                                | Yes          | No            | Miss         |
| **Concord 442506**    | Landed on the promise date. The customer cancelled one of two lines, so that line is out.                                | Yes          | Yes           | Hit          |
| **Grove City 446045** | Shipped complete February 25 for March 2. No POD by the run date.                                                        | No           | Yes           | Miss         |
| **Nitro 441881**      | Will call, shipped complete. Not in measures 1 or 2.                                                                     | Not counted  | Yes           | Not counted  |

#### Why these targets, and what December takes

The target is where each DC should be by December, and the color is set against it from the April report on. I expect every DC to be out of the red by the end of June. Cost is judged in December on the year to date, since the plan is a full-year average.

**On time, 95%, and Shipped complete, 90%.** These are in the 2026 distributor agreements, so neither can be set lower. I used the same levels for every customer. One quarter in, no DC is at 95% for distributors, and only Concord is at 90%:

| **Distributor orders, Q1** | **Agreement** | **Nitro** | **Grove City** | **Concord** |
|----------------------------|---------------|-----------|----------------|-------------|
| **On time**                | 95%           | 87.8%     | 86.7%          | 94.1%       |
| **Shipped complete**       | 90%           | 84.7%     | 82.1%          | 90.3%       |

**On time and complete, 85%.** If 95% are on time and 90% are complete, about 85% is the least that can be both. Setting it at 95% would ask for something neither agreement does. Concord was at 85.7% in Q1.

**Claims, 5.5 and 3.5.** The quality plan goal is 9.0 per 1,000 lines for all causes. I split it the way Q1 claims fell, 61% distribution and 39% mill. Red starts at last year’s 11.4, split the same way, so red means worse than last year.

**Inventory, 97%.** This is the level the outside auditors want, for two straight quarters, before we can drop the year-end wall-to-wall count. Red is twice the wrong bins they allow. To drop the 2026 count, Q3 and Q4 would both have to be at 97%, starting in July. I would not plan on that from where Nitro and Concord are now, so keep the count on the calendar.

**Cost.** These are the FY26 plan numbers. All three DCs were under plan on both in March, after a January and February that normally run high.

At Q1 volume, reaching the targets looks like this, in orders, claims and bins per quarter:

| **Per quarter**         | **Nitro**             | **Grove City**        | **Concord**          |
|-------------------------|-----------------------|-----------------------|----------------------|
| **Late orders**         | 113 now, 40 at target | 99 now, 40 at target  | 35 now, 26 at target |
| **Short orders**        | 98 now, 100 at target | 161 now, 86 at target | 56 now, 59 at target |
| **Distribution claims** | 19 now, 18 at target  | 26 now, 15 at target  | 9 now, 10 at target  |
| **Wrong bins**          | 64 now, 20 at target  | 28 now, 18 at target  | 39 now, 16 at target |

On time is the hard one. The mills moved the date on 51 of Nitro’s 113 late orders, and 24 more were late by one day. If every one of those were fixed, Nitro would have 38 late orders against 40 allowed. Grove City would have 42 against 40. The DCs cannot get to 95% without the mills holding their dates.

Nitro’s short orders are inside the target overall, but its distributor orders are not: 38 of 249 went short, and 90% allows 24.

#### Calls I made where the notes were open

| **Question**                              | **What I did**                                                                      | **Why**                                                                                                                                                                                    |
|-------------------------------------------|-------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Which inventory accuracy?**             | Count equals system, bin by bin.                                                    | Cartons and pieces are whole numbers, and 5% of a 90-carton bin is 4 cartons, enough to short an order. Net dollars lets an over hide a short. The auditors’ condition is in bins correct. |
| **No proof of delivery**                  | Late, if the POD is not in by the run date. Six orders in Q1.                       | If missing paper dropped out of the count, not chasing it would raise the score. It also gives Nitro and Grove City a reason to press their carriers.                                      |
| **An order we cancel whole for no stock** | A miss on measures 1, 2 and 3 (3 only, if will call), in the month it was promised. | It is a miss under the notes. The current report does not list these orders, so Q1 may be missing some. They need to be added to the run for April.                                        |
| **Which lines go under claims?**          | Lines on orders shipped in the same month the claims came in.                       | The claim and the shipment may be in different months, but it is the same basis as the quality plan and needs no lookup.                                                                   |
| **Open claims that are later denied**     | One comes off in the month it is settled.                                           | The notes say open claims count only until settled, and also that old months stay closed. This does both.                                                                                  |
| **Distributors or all customers?**        | Same target for every order, plus the distributor rule on page 1.                   | At Nitro in Q1, 90.3% of all orders went complete but only 84.7% of distributor orders. One number alone would have shown green.                                                           |
| **Claims in the headline?**               | No. They have their own line.                                                       | Claims arrive weeks after delivery. Putting them in would mean reopening old months.                                                                                                       |
| **Utilities (6530)**                      | In handling cost, \$4 to \$6 per MSF in Q1.                                         | Barbara’s list of what stays out does not include them.                                                                                                                                    |
| **Parcel freight on samples**             | Left in cost.                                                                       | The accounts do not split it out.                                                                                                                                                          |

#### Still to confirm

None of these holds up the April report. Until there is an answer, use the rule as written.

| **Who**            | **What**                                                                                                                                                                                                                                                          |
|--------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Barbara Green**  | Were the plan’s handling numbers built with utilities in? The plan says “occupancy” is out but does not define it. If utilities are out of the plan, take them out of this measure. Q1 would be \$76.37 Nitro, \$82.55 Grove City and \$79.11 Concord.            |
| **Barbara Green**  | Do the auditors read “correct” as an exact match, and do they want 97% at each DC or across all three?                                                                                                                                                            |
| **Marisol Hanson** | How does Schedule C itself define on time and complete? I had only the summary line in the plan. If it allows a grace day or leaves out will call, our distributor numbers could read differently from the contract’s.                                            |
| **Sara Sandoval**  | Can Customer Service spot-check the CU code each month at all three DCs? It resets the promise date, so the score is only as good as the code. The field also holds one reason per order, so a date we moved first and the customer moved later shows only as CU. |

## DC scorecard Q1 2026.xlsx

[Open the file](output/DC%20scorecard%20Q1%202026.xlsx) · Excel workbook, 2.0 MB

**Sheet: Scorecard**

| DC scorecard: first quarter 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Birch River Hardwood Products, Inc.  \|  All three DCs figured the same way  \|  Order data as run April 10, 2026; costs with March closed |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Service: the customer got the whole order by the day we promised 77% of the time. Concord is best at 85.7%, then Nitro 77.1% and Grove City 71.4%. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Late or short: Nitro's misses are late orders more than short ones, and the mills moved the date on 51 of its 113. Grove City has both problems: 152 delivered orders short, 99 late. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Distributors: all three DCs are under the 95% on-time level in the 2026 agreements. Nitro and Grove City are also under the 90% complete level. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Grove City also has the highest claims and handling cost. Nitro's inventory is the least accurate. March handling and freight cost were both under plan at every DC. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Measure | Target for December | Red if worse than | Nitro |   |   |   | Grove City |   |   |   | Concord |   |   |   | All three |
|   |   |   | Jan | Feb | Mar | Q1 | Jan | Feb | Mar | Q1 | Jan | Feb | Mar | Q1 | Q1 |
| Did the customer get the whole order when we said? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1  On time and complete | 0.85 | 0.8 | 0.7033 | 0.7895 | 0.8125 | 0.7712 | 0.6987 | 0.684 | 0.747 | 0.7138 | 0.8193 | 0.9079 | 0.8505 | 0.8571 | 0.7709 |
| If not, was it late or was it short? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2  On time | 0.95 | 0.9 | 0.813 | 0.8684 | 0.8889 | 0.8588 | 0.8734 | 0.844 | 0.9055 | 0.8773 | 0.9157 | 0.9803 | 0.9159 | 0.9342 | 0.8845 |
| 3  Shipped complete | 0.9 | 0.85 | 0.8729 | 0.9088 | 0.9214 | 0.9028 | 0.8041 | 0.8106 | 0.8215 | 0.8132 | 0.893 | 0.9143 | 0.9114 | 0.9065 | 0.8724 |
| Did it arrive right and undamaged? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 4  Distribution claims per 1,000 lines | 5.5 | 7 | 5.0556 | 5.3957 | 6.6007 | 5.735 | 11.7035 | 7.7778 | 8.4674 | 9.1228 | 4.9505 | 5.3191 | 4.0541 | 4.712 | 6.689 |
| 5  Mill claims per 1,000 lines (the mills' to fix) | 3.5 | 4.4 | 4.0445 | 4.4964 | 3.3003 | 3.9239 | 6.502 | 3.3333 | 4.2337 | 4.5614 | 3.3003 | 7.0922 | 2.7027 | 4.1885 | 4.2116 |
| Can we trust the inventory? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 6  Bins counted that matched exactly | 0.97 | 0.94 | 0.8667 | 0.9196 | 0.9298 | 0.9055 | 0.9621 | 0.9569 | 0.9471 | 0.9554 | 0.9396 | 0.9081 | 0.9385 | 0.9286 | 0.9292 |
| What does it cost us to handle it and to deliver it? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 7  Handling \$ per MSF shipped | 78 / 82 / 83 | 81.90 / 86.10 / 87.15 | 91.0849 | 79.0321 | 74.5879 | 80.8168 | 101.296 | 87.019 | 78.4292 | 87.3214 | 85.324 | 91.6816 | 79.2247 | 84.804 | 84.292 |
| 8  Freight \$ per MSF delivered | 208 / 222 / 260 | 218.40 / 233.10 / 273.00 | 227.037 | 206.994 | 206.028 | 212.549 | 246.929 | 227.581 | 215.42 | 227.916 | 257.327 | 276.545 | 257.731 | 262.73 | 230.237 |
| Behind the headline: where delivered orders missed (orders, not measures) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Delivered orders |   |   | 246 | 266 | 288 | 800 | 229 | 250 | 328 | 807 | 166 | 152 | 214 | 532 | 2139 |
| Late, but complete |   |   | 39 | 31 | 30 | 100 | 22 | 33 | 24 | 79 | 11 | 2 | 15 | 28 | 207 |
| On time, but short |   |   | 27 | 21 | 22 | 70 | 40 | 40 | 52 | 132 | 16 | 11 | 14 | 41 | 243 |
| Late and short |   |   | 7 | 4 | 2 | 13 | 7 | 6 | 7 | 20 | 3 | 1 | 3 | 7 | 40 |
| Late orders where the mill moved the date |   |   | 18 | 18 | 15 | 51 | 4 | 13 | 8 | 25 | 4 | 1 | 7 | 12 | 88 |
| Distributor orders only, against the 2026 agreements (Schedule C) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| On time | 0.95 |   | 0.8305 | 0.8795 | 0.9125 | 0.8784 | 0.83 | 0.8347 | 0.9167 | 0.8674 | 0.9032 | 1 | 0.9355 | 0.9412 | 0.8869 |
| Shipped complete | 0.9 |   | 0.8507 | 0.8617 | 0.8295 | 0.8474 | 0.8155 | 0.8065 | 0.8354 | 0.821 | 0.8636 | 0.9423 | 0.9118 | 0.9032 | 0.8475 |
| Green: at target or better.  Yellow: past target.  Red: past the red point.  On time and Shipped complete show yellow, not green, when distributor orders alone are under the agreement level. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cost targets run Nitro / Grove City / Concord. They are full-year averages, and January and February normally run above them. There is no all-DC cost target. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A month is a small sample for claims: one claim moves a DC by 0.8 to 1.8. Read the quarter. Definitions are in "DC measures"; calculations are on the Calc sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Then and now**

| Then and now |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| What each DC turned in on April 7, next to the same quarter on the new basis, and why it moved. The Walk sheet has the steps in between. |   |   |   |   |   |   |   |   |   |   |   |   |
| March on time, the number that started this: turned in as 98.1% Nitro, 98.3% Grove City, 79.6% Concord. Figured the same way it is 88.9%, 90.5% and 91.6%. |   |   |   |   |   |   |   |   |   |   |   |   |
| DC | Turned in as | Jan | Feb | Mar | Q1 | Now | Jan | Feb | Mar | Q1 | Q1 change | Why it moved |
| Nitro | Shipped on time % | 0.984 | 0.993 | 0.981 | 0.986 | On time | 0.813 | 0.8684 | 0.8889 | 0.8588 | -12.7 | Orders the mill, warehouse or a carrier re-dated were measured against the new date (8.3 points). Nitro also used the day the truck left, not the day it landed (3.7). Samples, now out, were worth 0.7. |
|   | Fill rate % | 1 | 1 | 0.997 | 0.999 | Shipped complete | 0.8729 | 0.9088 | 0.9214 | 0.9028 | -9.6 | Was pieces shipped to date, so a backorder that went later counted as filled. Now the whole order has to go the first time, and one short line fails it (6.7 of the 9.6 points). |
|   | Inventory accuracy % | 0.951 | 0.955 | 0.961 | 0.956 | Bins matched exactly | 0.8667 | 0.9196 | 0.9298 | 0.9055 | -5.1 | Was within 5% either way. 34 bins that were off by 5% or less no longer pass. |
|   | Warehouse \$/MSF | 52.56 | 44.72 | 42.86 | 46.26 | Handling \$/MSF | 91.0849 | 79.0321 | 74.5879 | 80.8168 | 34.5568 | Was wages and overtime only. Adds payroll taxes and benefits (\$12.68), lift trucks, pallets and repair (\$15.89), and contract services and utilities (\$5.98). |
|   | Freight \$/MSF | 86.05 | 70.76 | 75.75 | 76.98 | Freight \$/MSF | 227.037 | 206.994 | 206.028 | 212.549 | 135.569 | Was common carrier bills only. Adds our own trucks (\$91.92) and surcharges (\$6.12), and divides by what we delivered, leaving out what customers picked up (\$37.53). |
|   | Damage claims | 0 | 2 | 2 | 4 | Distribution claims / 1,000 lines | 5.0556 | 5.3957 | 6.6007 | 5.735 | Not comparable | Was 4 approved warehouse damage claims. Adds 12 for transit damage, wrong item and short shipment, and 3 still open: 19 claims on 3,313 lines. |
| Grove City | On-time delivery % | 0.964 | 0.971 | 0.983 | 0.974 | On time | 0.8734 | 0.844 | 0.9055 | 0.8773 | -9.7 | Was measured against the current date plus a working day. The grace day was worth 4.0 points and the re-dated orders 4.8. Counting whole orders, and missing PODs as misses, takes 0.9 more. |
|   | Line fill % | 0.947 | 0.948 | 0.948 | 0.947 | Shipped complete | 0.8041 | 0.8106 | 0.8215 | 0.8132 | -13.4 | Was lines, now whole orders: one short line fails the order (12.6 points). Lines we cancelled for no stock now count as misses (0.8). |
|   | Bin accuracy % | 0.962 | 0.957 | 0.947 | 0.955 | Bins matched exactly | 0.9621 | 0.9569 | 0.9471 | 0.9554 | 0 | No change. Grove City already counted it this way. |
|   | Warehouse cost per MSF | 84.46 | 71.29 | 63.3 | 71.54 | Handling \$/MSF | 101.296 | 87.019 | 78.4292 | 87.3214 | 15.7814 | Left out agency labor, \$33,876 in the quarter (\$15.78 per MSF). Everything else was already in. |
|   | Net freight per MSF | 185.71 | 175.55 | 164.99 | 174.05 | Freight \$/MSF | 246.929 | 227.581 | 215.42 | 227.916 | 53.8656 | Was net of freight billed to customers. Now it is what we pay, so about \$54 goes back in. |
|   | Claims, \$ credited | 14299.5 | 8683.62 | 6700.31 | 29683.5 | Distribution claims / 1,000 lines | 11.7035 | 7.7778 | 8.4674 | 9.1228 | Not comparable | Was dollars credited, all causes. Now a count: 39 claims approved or open, 13 of them the mills', which leaves 26 on 2,850 lines. |
| Concord | On-time delivery % | 0.799 | 0.856 | 0.796 | 0.815 | On time | 0.9157 | 0.9803 | 0.9159 | 0.9342 | 11.9 | Went up. Concord held itself to the first date even when the customer asked for a new one (8.7 points), and counted will call (4.0). Taking samples out gives back 0.7. |
|   | Complete orders % | 0.876 | 0.906 | 0.882 | 0.887 | Shipped complete | 0.893 | 0.9143 | 0.9114 | 0.9065 | 2 | Went up. A line the customer cancelled no longer fails the order (2.3 points). Taking samples out gives back 0.4. |
|   | Inventory accuracy % | 0.988 | 0.983 | 0.983 | 0.993 | Bins matched exactly | 0.9396 | 0.9081 | 0.9385 | 0.9286 | -6.4 | Was net dollars, so bins that were over cancelled out bins that were short. Counted bin by bin, 39 of 546 were wrong. |
|   | Total DC cost per MSF | 209.97 | 235.74 | 186.69 | 208.42 | Handling \$/MSF | 85.324 | 91.6816 | 79.2247 | 84.804 | -123.616 | Was every account. Rent, property tax and insurance, and depreciation come out (\$94.96), and so does corporate allocation (\$28.65). |
|   | Freight per MSF | 268.79 | 273.52 | 273.69 | 272.02 | Freight \$/MSF | 257.327 | 276.545 | 257.731 | 262.73 | -9.2898 | Transfers between DCs come out (\$36.10). Dividing by MSF delivered, not shipped, puts \$26.80 back. |
|   | Claims per 100 orders | 3.09 | 4.97 | 2.86 | 3.55 | Distribution claims / 1,000 lines | 4.9505 | 5.3191 | 4.0541 | 4.712 | Not comparable | Was every claim logged, per 100 orders. 5 denied claims come out and 8 go to the mills, which leaves 9 on 1,910 lines. |
| New this quarter, with nothing turned in to compare |   |   |   |   |   |   |   |   |   |   |   |   |
| DC |   |   |   |   |   | Measure | Jan | Feb | Mar | Q1 |   |   |
| Nitro |   |   |   |   |   | On time and complete | 0.7033 | 0.7895 | 0.8125 | 0.7712 |   |   |
| Nitro |   |   |   |   |   | Mill claims / 1,000 lines | 4.0445 | 4.4964 | 3.3003 | 3.9239 |   |   |
| Grove City |   |   |   |   |   | On time and complete | 0.6987 | 0.684 | 0.747 | 0.7138 |   |   |
| Grove City |   |   |   |   |   | Mill claims / 1,000 lines | 6.502 | 3.3333 | 4.2337 | 4.5614 |   |   |
| Concord |   |   |   |   |   | On time and complete | 0.8193 | 0.9079 | 0.8505 | 0.8571 |   |   |
| Concord |   |   |   |   |   | Mill claims / 1,000 lines | 3.3003 | 7.0922 | 2.7027 | 4.1885 |   |   |

**Sheet: Walk**

| Walk |   |   |   |   |   |
|---|---|---|---|---|---|
| From the number each DC turned in to the restated Q1 number, one change at a time. The first line of each block rebuilds the DC's own figure from the raw data. Order of steps affects the size of each step, not the end. |   |   |   |   |   |
| DC | Measure | Step | Q1 | Change | Check |
| Nitro | On time | As turned in: left the dock by the current date on the order, samples in, will call out | 0.9857 |   | Ties to turned in |
| Nitro | On time | Use the day it was delivered, not the day it left | 0.9487 | -0.0369 |   |
| Nitro | On time | Hold us to the first date unless the customer moved it | 0.8653 | -0.0834 |   |
| Nitro | On time | Take samples out | 0.8588 | -0.0066 | Ties to Scorecard |
| Grove City | On time | As turned in: lines, current date plus one working day, orders with no POD left out | 0.9741 |   | Ties to turned in |
| Grove City | On time | Take away the grace day | 0.9344 | -0.0397 |   |
| Grove City | On time | Hold us to the first date unless the customer moved it | 0.8864 | -0.048 |   |
| Grove City | On time | Count orders, not lines | 0.8806 | -0.0058 |   |
| Grove City | On time | Count an order with no POD as a miss | 0.8773 | -0.0033 | Ties to Scorecard |
| Concord | On time | As turned in: first date, no matter who moved it, will call and samples in | 0.8145 |   | Ties to turned in |
| Concord | On time | Take samples out | 0.808 | -0.0065 |   |
| Concord | On time | Take will call out | 0.8477 | 0.0397 |   |
| Concord | On time | When the customer asked for a new date, use the new date | 0.9342 | 0.0865 | Ties to Scorecard |
| Nitro | Complete | As turned in: pieces and cartons shipped to date over ordered | 0.9987 |   | Ties to turned in |
| Nitro | Complete | Count only what went on the first shipment | 0.9833 | -0.0154 |   |
| Nitro | Complete | Count lines shipped in full, not pieces; samples out | 0.9731 | -0.0102 |   |
| Nitro | Complete | Count lines we cancelled for no stock as misses | 0.9693 | -0.0038 |   |
| Nitro | Complete | Count orders: one short line fails the order | 0.9028 | -0.0666 | Ties to Scorecard |
| Grove City | Complete | As turned in: lines in full on the first shipment, all cancelled lines out | 0.9474 |   | Ties to turned in |
| Grove City | Complete | Count lines we cancelled for no stock as misses | 0.9391 | -0.0082 |   |
| Grove City | Complete | Count orders: one short line fails the order | 0.8132 | -0.1259 | Ties to Scorecard |
| Concord | Complete | As turned in: every line in full the first time, any cancelled line fails the order, samples in | 0.8871 |   | Ties to turned in |
| Concord | Complete | Take samples out | 0.8831 | -0.004 |   |
| Concord | Complete | Leave out lines the customer cancelled | 0.9065 | 0.0234 | Ties to Scorecard |
| Nitro | Inventory | As turned in: bins within 5% either way | 0.9557 |   | Ties to turned in |
| Nitro | Inventory | Count must equal the system | 0.9055 | -0.0502 | Ties to Scorecard |
| Grove City | Inventory | As turned in: count equals the system | 0.9554 |   | Ties to turned in |
| Grove City | Inventory | No change | 0.9554 | 0 | Ties to Scorecard |
| Concord | Inventory | As turned in: 100% less net dollar variance over system dollars | 0.9925 |   | Ties to turned in |
| Concord | Inventory | Count bins that match; overs no longer cancel shorts | 0.9286 | -0.0639 | Ties to Scorecard |
| Nitro | Handling \$/MSF | As turned in: wages and overtime only | 46.2631 |   | Ties to turned in |
| Nitro | Handling \$/MSF | Add payroll taxes and benefits | 58.9435 | 12.6805 |   |
| Nitro | Handling \$/MSF | Add lift trucks, pallets and wrap, and equipment repair | 74.8351 | 15.8916 |   |
| Nitro | Handling \$/MSF | Add contract services and utilities | 80.8168 | 5.9816 | Ties to Scorecard |
| Grove City | Handling \$/MSF | As turned in: accounts 6110 to 6230 and utilities | 71.5382 |   | Ties to turned in |
| Grove City | Handling \$/MSF | Add agency labor (6450) | 87.3214 | 15.7832 | Ties to Scorecard |
| Concord | Handling \$/MSF | As turned in: every 61xx to 65xx account plus corporate allocation | 208.416 |   | Ties to turned in |
| Concord | Handling \$/MSF | Take out corporate allocation | 179.762 | -28.6535 |   |
| Concord | Handling \$/MSF | Take out rent, property tax and insurance, and depreciation | 84.804 | -94.9582 | Ties to Scorecard |
| Nitro | Freight \$/MSF | As turned in: common carrier bills over MSF shipped | 76.9799 |   | Ties to turned in |
| Nitro | Freight \$/MSF | Add our own trucks (6720, 6730) | 168.904 | 91.924 |   |
| Nitro | Freight \$/MSF | Add fuel surcharge, detention and liftgate | 175.022 | 6.1177 |   |
| Nitro | Freight \$/MSF | Divide by MSF delivered: will call out | 212.549 | 37.5277 | Ties to Scorecard |
| Grove City | Freight \$/MSF | As turned in: carriers and surcharges less freight billed to customers, over MSF delivered | 174.054 |   | Ties to turned in |
| Grove City | Freight \$/MSF | Stop netting off what we bill customers | 227.916 | 53.8617 | Ties to Scorecard |
| Concord | Freight \$/MSF | As turned in: transfers in, over MSF shipped | 272.022 |   | Ties to turned in |
| Concord | Freight \$/MSF | Take transfers between DCs out | 235.926 | -36.0958 |   |
| Concord | Freight \$/MSF | Divide by MSF delivered: will call out | 262.73 | 26.8038 | Ties to Scorecard |
| Nitro | Claims | As turned in: approved warehouse damage claims (count) | 4 |   | Ties to turned in |
| Nitro | Claims | Add transit damage, wrong item and short shipment (count) | 16 |   |   |
| Nitro | Claims | Add open claims (count) | 19 |   |   |
| Nitro | Claims | Per 1,000 order lines shipped | 5.735 |   | Ties to Scorecard |
| Grove City | Claims | As turned in: dollars credited, every cause (\$) | 29683.5 |   | Ties to turned in |
| Grove City | Claims | Count approved claims instead of dollars (count) | 35 |   |   |
| Grove City | Claims | Add open claims (count) | 39 |   |   |
| Grove City | Claims | Mill causes go to their own line (count) | 26 |   |   |
| Grove City | Claims | Per 1,000 order lines shipped | 9.1228 |   | Ties to Scorecard |

… (5 more rows in the original file)

**Sheet: Calls and checks**

| Calls and checks |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| What the bigger calls are worth: what I did, and what Q1 would have been the other way. All figures are Q1. The full list of calls is in "DC measures". |   |   |   |   |   |   |   |   |   |
| Measure | What I did | The other way | Nitro as done | Nitro other way | Grove City as done | Grove City other way | Concord as done | Concord other way | Why |
| On time | No proof of delivery by the run date is a miss | Leave those orders out | 0.8588 | 0.862 | 0.8773 | 0.8806 | 0.9342 | 0.9342 | Six orders in the quarter. If missing paper drops out, the cheapest way to look better is to not chase it. |
| On time | A customer-requested date (code CU) becomes the promise, as the notes say | Hold those orders to the first date too | 0.8588 | 0.8225 | 0.8773 | 0.8278 | 0.9342 | 0.8477 | Not a call, but worth seeing. Concord codes CU on 12% of delivered orders; Nitro 5% and Grove City 6%. The code has to be right before anybody is paid on this. |
| On time | No weather exception, as Steven said | Leave out orders shipped the week of January 26 | 0.8588 | 0.8652 | 0.8773 | 0.8886 | 0.9342 | 0.9348 | I took the ice week as January 26 to 30, the worst week in the data for Grove City. The notes do not give the dates. It changes no color for the quarter. |
| Inventory | A bin is right only if the count equals the system | Within 5% either way | 0.9055 | 0.9557 | 0.9554 | 0.9793 | 0.9286 | 0.956 | We count cartons and pieces, which are whole numbers. 5% of a 90-carton bin is 4 cartons, enough to short an order. It is also the plain reading of the auditors' "bins correct". |
| Inventory | A bin is right only if the count equals the system | Within one carton or piece | 0.9055 | 0.9409 | 0.9554 | 0.9729 | 0.9286 | 0.9451 | Shown because somebody will ask. Only Grove City would reach 97% this way. |
| Distribution claims | Open claims count until settled | Approved only | 5.735 | 4.8295 | 9.1228 | 8.0702 | 4.712 | 4.712 | The notes settle this. Shown because six of the twelve open claims are distribution's. |
| Handling cost | Utilities (6530) go in | Utilities out | 80.8168 | 76.3717 | 87.3214 | 82.5528 | 84.804 | 79.1088 | Barbara's list of what stays out does not name utilities. The plan page says "occupancy" is out and does not define it. If the plan numbers were built without utilities, the targets and this line do not match. Barbara needs to confirm. |
| Checks |   |   |   |   |   |   |   |   |   |
| Check | Expected | Found | Result |   |   |   |   |   |   |
| Order lines loaded | 8407 | 8407 | OK |   |   |   |   |   |   |
| Every line belongs to an order row | 8407 | 8407 | OK |   |   |   |   |   |   |
| Lines that count, by order and by line | 8120 | 8120 | OK |   |   |   |   |   |   |
| Delivered orders = on time and complete + late + short + both | 2139 | 2139 | OK |   |   |   |   |   |   |
| Late orders = the four reasons | 247 | 247 | OK |   |   |   |   |   |   |
| Claims: counted + denied + void = all logged | 117 | 117 | OK |   |   |   |   |   |   |
| Bins counted | 1851 | 1851 | OK |   |   |   |   |   |   |
| GL: handling + freight + left out = every account, \$ | 1,885,934.77 | 1,885,934.77 | OK |   |   |   |   |   |   |
| Turned-in Q1 numbers rebuilt from raw data (of 18) | 18 | 18 | OK |   |   |   |   |   |   |
| Walks that end on the Scorecard number (of 18) | 18 | 18 | OK |   |   |   |   |   |   |

**Sheet: Calc**

| Calc |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every number on the Scorecard, as a count over a count. Quarter = the three months' tops over the three months' bottoms, never the average of three percentages. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | What it is | Nitro | Nitro | Nitro | Nitro | Grove City | Grove City | Grove City | Grove City | Concord | Concord | Concord | Concord | All three |
|   | DC code | 10 | 10 | 10 | 10 | 20 | 20 | 20 | 20 | 40 | 40 | 40 | 40 |   |
|   | Month | 1 | 2 | 3 | Q1 | 1 | 2 | 3 | Q1 | 1 | 2 | 3 | Q1 | Q1 |
| Service |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Delivered orders | Orders that count, will call out | 246 | 266 | 288 | 800 | 229 | 250 | 328 | 807 | 166 | 152 | 214 | 532 | 2139 |
| of which on time | First shipment delivered on or before the promise | 200 | 231 | 256 | 687 | 200 | 211 | 297 | 708 | 152 | 149 | 196 | 497 | 1892 |
| of which on time and complete |   | 173 | 210 | 234 | 617 | 160 | 171 | 245 | 576 | 136 | 138 | 182 | 456 | 1649 |
| All orders | Orders that count, will call in | 299 | 340 | 369 | 1008 | 245 | 264 | 353 | 862 | 187 | 175 | 237 | 599 | 2469 |
| of which complete | Every line that counts went in full on the first shipment | 261 | 309 | 340 | 910 | 197 | 214 | 290 | 701 | 167 | 160 | 216 | 543 | 2154 |
| 1  On time and complete | row 10 / row 8 | 0.7033 | 0.7895 | 0.8125 | 0.7712 | 0.6987 | 0.684 | 0.747 | 0.7138 | 0.8193 | 0.9079 | 0.8505 | 0.8571 | 0.7709 |
| 2  On time | row 9 / row 8 | 0.813 | 0.8684 | 0.8889 | 0.8588 | 0.8734 | 0.844 | 0.9055 | 0.8773 | 0.9157 | 0.9803 | 0.9159 | 0.9342 | 0.8845 |
| 3  Shipped complete | row 12 / row 11 | 0.8729 | 0.9088 | 0.9214 | 0.9028 | 0.8041 | 0.8106 | 0.8215 | 0.8132 | 0.893 | 0.9143 | 0.9114 | 0.9065 | 0.8724 |
| Distributor orders only (CLASS = DIST), for the Schedule C rule |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Delivered distributor orders |   | 59 | 83 | 80 | 222 | 100 | 121 | 156 | 377 | 62 | 46 | 62 | 170 | 769 |
| of which on time |   | 49 | 73 | 73 | 195 | 83 | 101 | 143 | 327 | 56 | 46 | 58 | 160 | 682 |
| All distributor orders |   | 67 | 94 | 88 | 249 | 103 | 124 | 164 | 391 | 66 | 52 | 68 | 186 | 826 |
| of which complete |   | 57 | 81 | 73 | 211 | 84 | 100 | 137 | 321 | 57 | 49 | 62 | 168 | 700 |
| Distributor on time | row 18 / row 17 | 0.8305 | 0.8795 | 0.9125 | 0.8784 | 0.83 | 0.8347 | 0.9167 | 0.8674 | 0.9032 | 1 | 0.9355 | 0.9412 | 0.8869 |
| Distributor complete | row 20 / row 19 | 0.8507 | 0.8617 | 0.8295 | 0.8474 | 0.8155 | 0.8065 | 0.8354 | 0.821 | 0.8636 | 0.9423 | 0.9118 | 0.9032 | 0.8475 |
| Where the misses came from |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Late only | Delivered orders | 39 | 31 | 30 | 100 | 22 | 33 | 24 | 79 | 11 | 2 | 15 | 28 | 207 |
| Short only |   | 27 | 21 | 22 | 70 | 40 | 40 | 52 | 132 | 16 | 11 | 14 | 41 | 243 |
| Late and short |   | 7 | 4 | 2 | 13 | 7 | 6 | 7 | 20 | 3 | 1 | 3 | 7 | 40 |
| Late: mill moved the date | CHG\_RSN MP | 18 | 18 | 15 | 51 | 4 | 13 | 8 | 25 | 4 | 1 | 7 | 12 | 88 |
| Late: warehouse or carrier moved the date | CHG\_RSN WH or CR | 9 | 10 | 4 | 23 | 4 | 8 | 6 | 18 | 3 | 2 | 3 | 8 | 49 |
| Late: date not moved by us | Blank or CU | 17 | 6 | 13 | 36 | 21 | 17 | 15 | 53 | 7 | 0 | 8 | 15 | 104 |
| Late: no proof of delivery | DELIV\_DT blank at the run date | 2 | 1 | 0 | 3 | 0 | 1 | 2 | 3 | 0 | 0 | 0 | 0 | 6 |
| Claims |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Order lines shipped | Stock lines on orders shipped in the month, cancelled lines out | 989 | 1112 | 1212 | 3313 | 769 | 900 | 1181 | 2850 | 606 | 564 | 740 | 1910 | 8073 |
| Distribution claims | Approved and open, month received | 5 | 6 | 8 | 19 | 9 | 7 | 10 | 26 | 3 | 3 | 3 | 9 | 54 |
| Mill claims | Approved and open, month received | 4 | 5 | 4 | 13 | 5 | 3 | 5 | 13 | 2 | 4 | 2 | 8 | 34 |
| 4  Distribution claims per 1,000 lines | row 33 / row 32 x 1,000 | 5.0556 | 5.3957 | 6.6007 | 5.735 | 11.7035 | 7.7778 | 8.4674 | 9.1228 | 4.9505 | 5.3191 | 4.0541 | 4.712 | 6.689 |
| 5  Mill claims per 1,000 lines | row 34 / row 32 x 1,000 | 4.0445 | 4.4964 | 3.3003 | 3.9239 | 6.502 | 3.3333 | 4.2337 | 4.5614 | 3.3003 | 7.0922 | 2.7027 | 4.1885 | 4.2116 |
| Inventory |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Bins counted | First counts | 225 | 224 | 228 | 677 | 211 | 209 | 208 | 628 | 182 | 185 | 179 | 546 | 1851 |
| of which count equals system |   | 195 | 206 | 212 | 613 | 203 | 200 | 197 | 600 | 171 | 168 | 168 | 507 | 1720 |
| 6  Inventory accuracy | row 39 / row 38 | 0.8667 | 0.9196 | 0.9298 | 0.9055 | 0.9621 | 0.9569 | 0.9471 | 0.9554 | 0.9396 | 0.9081 | 0.9385 | 0.9286 | 0.9292 |
| Cost |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Handling \$ | Cost and volume, column L = Handling | 53138.9 | 55393.6 | 56754 | 165286 | 58144.1 | 60373.8 | 68900 | 187418 | 33370.2 | 31025.1 | 35936.3 | 100332 | 453036 |
| MSF shipped |   | 583.4 | 700.9 | 760.9 | 2045.2 | 574 | 693.8 | 878.5 | 2146.3 | 391.1 | 338.4 | 453.6 | 1183.1 | 5374.6 |
| Freight \$ | Cost and volume, column L = Freight | 112928 | 114198 | 130828 | 357954 | 135465 | 153094 | 175933 | 464492 | 92277.3 | 80198 | 106649 | 279125 | 1,101,570.87 |
| MSF delivered | MSF shipped less will call | 497.4 | 551.7 | 635 | 1684.1 | 548.6 | 672.7 | 816.7 | 2038 | 358.6 | 290 | 413.8 | 1062.4 | 4784.5 |
| 7  Handling cost per MSF shipped | row 42 / row 43 | 91.0849 | 79.0321 | 74.5879 | 80.8168 | 101.296 | 87.019 | 78.4292 | 87.3214 | 85.324 | 91.6816 | 79.2247 | 84.804 | 84.292 |
| 8  Freight cost per MSF delivered | row 44 / row 45 | 227.037 | 206.994 | 206.028 | 212.549 | 246.929 | 227.581 | 215.42 | 227.916 | 257.327 | 276.545 | 257.731 | 262.73 | 230.237 |
| Color: G green, Y yellow, R red (limits on the Targets sheet) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| On time and complete |   | R | R | Y | R | R | R | R | R | Y | G | G | G | R |
| On time |   | R | R | R | R | R | R | Y | R | Y | G | Y | Y | R |
| Shipped complete |   | Y | Y | Y | Y | R | R | R | R | Y | G | G | G | Y |
| Distribution claims |   | G | G | Y | Y | R | R | R | R | G | G | G | G | Y |
| Mill claims |   | Y | R | G | Y | R | G | Y | R | G | R | G | Y | Y |
| Inventory accuracy |   | R | R | R | R | Y | Y | Y | Y | Y | R | R | R | R |
| Handling cost |   | R | Y | G | Y | R | R | G | R | Y | R | G | Y | - |
| Freight cost |   | R | G | G | Y | R | Y | G | Y | G | R | G | Y | - |

**Sheet: Targets**

| Targets |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Green at the target or better. Yellow past the target. Red past the red point. Change a blue number and the colors follow. |   |   |   |   |   |   |
| Measure | Applies to | Target | Red if worse than | Better is | Where the target comes from | Why red is there |
| On time and complete | All three | 0.85 | 0.8 | Higher | If 95% are on time and 90% are complete, no fewer than 85% can be both. | Five points under |
| On time | All three | 0.95 | 0.9 | Higher | Distributor agreements 2026, Schedule C | Five points under: twice the misses the agreements allow |
| Shipped complete | All three | 0.9 | 0.85 | Higher | Distributor agreements 2026, Schedule C | Five points under |
| Distribution claims per 1,000 lines | All three | 5.5 | 7 | Lower | Quality plan goal of 9.0 for all causes, split 5.5 distribution and 3.5 mill in line with Q1 (61% / 39%) | FY25 actual of 11.4, split the same way: red is worse than last year |
| Mill claims per 1,000 lines | All three | 3.5 | 4.4 | Lower | The other part of the 9.0 | The other part of the 11.4 |
| Inventory accuracy | All three | 0.97 | 0.94 | Higher | Outside auditors' condition for dropping the wall-to-wall count | Twice the wrong bins the auditors allow |
| Handling cost per MSF | Nitro | 78 | 81.9 | Lower | FY26 plan, page 14 | 5% over plan |
| Handling cost per MSF | Grove City | 82 | 86.1 | Lower | FY26 plan, page 14 | 5% over plan |
| Handling cost per MSF | Concord | 83 | 87.15 | Lower | FY26 plan, page 14 | 5% over plan |
| Freight cost per MSF | Nitro | 208 | 218.4 | Lower | FY26 plan, page 14 | 5% over plan |
| Freight cost per MSF | Grove City | 222 | 233.1 | Lower | FY26 plan, page 14 | 5% over plan |
| Freight cost per MSF | Concord | 260 | 273 | Lower | FY26 plan, page 14 | 5% over plan |
| Extra rule for On time and Shipped complete: a DC cannot be green if its distributor orders alone are under the Schedule C level. It shows yellow. |   |   |   |   |   |   |
| Colors are set on the number as shown (one decimal; cents for cost), so nobody has to argue about the second decimal. |   |   |   |   |   |   |

**Sheet: Orders**

| Orders |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per order, built from Order lines by formula. Columns R to V feed the measures; W to AC are used only on the Walk sheet, to rebuild what each DC turned in. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| SO\_NO | Row in Order lines | DC | TYPE | CLASS | VIA | PROM\_ORIG | PROM\_CUR | CHG\_RSN | SHIP\_DT | DELIV\_DT | Ship month | Lines that count | Lines short | Order counts? | Will call? |
| 441871 | 1 | 10 | STD | DIST | BRH FLEET | 2025-12-24 | 2026-01-06 | MP | 2026-01-02 | 2026-01-06 | 1 | 3 | 0 | 1 | 0 |
| 441872 | 4 | 10 | STD | DLR | WILL CALL | 2025-12-22 | 2026-01-02 | CU | 2026-01-02 | 2026-01-02 | 1 | 3 | 0 | 1 | 1 |
| 441880 | 7 | 10 | STD | DLR | BRH FLEET | 2026-01-05 | 2026-01-08 | MP | 2026-01-02 | 2026-01-05 | 1 | 3 | 0 | 1 | 0 |
| 441881 | 10 | 10 | STD | DLR | WILL CALL | 2025-12-30 | 2026-01-06 | MP | 2026-01-06 | 2026-01-06 | 1 | 2 | 0 | 1 | 1 |
| 441895 | 12 | 10 | STD | DLR | BRH FLEET | 2026-01-06 | 2026-01-06 |   | 2026-01-02 | 2026-01-06 | 1 | 2 | 0 | 1 | 0 |
| 441896 | 14 | 10 | STD | DLR | WILL CALL | 2025-12-30 | 2025-12-30 |   | 2026-01-02 | 2026-01-02 | 1 | 3 | 0 | 1 | 1 |
| 441897 | 17 | 10 | STD | DLR | MTN STATE LTL | 2026-01-06 | 2026-01-06 |   | 2026-01-02 | 2026-01-06 | 1 | 3 | 0 | 1 | 0 |
| 441913 | 20 | 10 | STD | DIST | BRH FLEET | 2026-01-06 | 2026-01-06 |   | 2026-01-05 | 2026-01-06 | 1 | 3 | 0 | 1 | 0 |
| 441916 | 23 | 10 | STD | DLR | MTN STATE LTL | 2026-01-02 | 2026-01-02 |   | 2026-01-12 | 2026-01-13 | 1 | 2 | 0 | 1 | 0 |
| 441918 | 25 | 10 | STD | DLR | BRH FLEET | 2026-01-02 | 2026-01-08 | MP | 2026-01-07 | 2026-01-08 | 1 | 4 | 0 | 1 | 0 |
| 441924 | 29 | 10 | STD | DLR | BRH FLEET | 2025-12-31 | 2026-01-09 | MP | 2026-01-06 | 2026-01-09 | 1 | 3 | 0 | 1 | 0 |
| 441946 | 32 | 10 | STD | DLR | BRH FLEET | 2026-01-12 | 2026-01-12 |   | 2026-01-05 | 2026-01-07 | 1 | 2 | 1 | 1 | 0 |
| 441954 | 34 | 10 | STD | DLR | BRH FLEET | 2026-01-06 | 2026-01-13 | MP | 2026-01-09 | 2026-01-12 | 1 | 4 | 1 | 1 | 0 |
| 441958 | 38 | 10 | STD | DLR | BRH FLEET | 2026-01-09 | 2026-01-09 |   | 2026-01-07 | 2026-01-09 | 1 | 1 | 0 | 1 | 0 |
| 441977 | 39 | 10 | STD | DLR | BRH FLEET | 2026-01-08 | 2026-01-08 |   | 2026-01-06 | 2026-01-08 | 1 | 1 | 0 | 1 | 0 |
| 441984 | 40 | 10 | STD | DLR | BRH FLEET | 2026-01-02 | 2026-01-07 | WH | 2026-01-06 | 2026-01-07 | 1 | 6 | 0 | 1 | 0 |
| 441986 | 46 | 10 | STD | BLDR | BRH FLEET | 2026-01-05 | 2026-01-05 |   |   |   | 0 | 0 | 0 | 0 | 0 |
| 441988 | 48 | 10 | SMP | DLR | UPS GRD | 2026-01-08 | 2026-01-08 |   | 2026-01-07 | 2026-01-08 | 1 | 0 | 0 | 0 | 0 |
| 441990 | 49 | 10 | STD | DIST | BRH FLEET | 2026-01-08 | 2026-01-08 |   | 2026-01-05 | 2026-01-07 | 1 | 4 | 0 | 1 | 0 |
| 441991 | 53 | 10 | STD | DLR | KV CARTAGE | 2026-01-05 | 2026-01-05 |   | 2026-01-02 | 2026-01-05 | 1 | 3 | 0 | 1 | 0 |
| 441996 | 56 | 10 | STD | DLR | BRH FLEET | 2026-01-07 | 2026-01-16 | CU | 2026-01-14 | 2026-01-16 | 1 | 4 | 0 | 1 | 0 |
| 442007 | 60 | 10 | STD | DIST | MTN STATE LTL | 2026-01-05 | 2026-01-05 |   | 2026-01-02 | 2026-01-05 | 1 | 4 | 0 | 1 | 0 |
| 442013 | 64 | 10 | STD | DLR | BRH FLEET | 2026-01-05 | 2026-01-05 |   | 2026-01-05 | 2026-01-06 | 1 | 4 | 0 | 1 | 0 |
| 442025 | 68 | 10 | STD | DIST | MTN STATE LTL | 2026-01-09 | 2026-01-09 |   | 2026-01-08 |   | 1 | 3 | 0 | 1 | 0 |
| 442052 | 71 | 10 | STD | DLR | BRH FLEET | 2025-12-30 | 2026-01-09 | MP | 2026-01-05 | 2026-01-07 | 1 | 3 | 0 | 1 | 0 |
| 442056 | 74 | 10 | STD | DLR | BRH FLEET | 2026-01-12 | 2026-01-12 |   | 2026-01-08 | 2026-01-09 | 1 | 7 | 1 | 1 | 0 |
| 442057 | 81 | 10 | STD | DLR | KV CARTAGE | 2026-01-08 | 2026-01-08 |   | 2026-01-07 | 2026-01-08 | 1 | 2 | 0 | 1 | 0 |
| 442059 | 83 | 10 | STD | DIST | MTN STATE LTL | 2026-01-08 | 2026-01-08 |   | 2026-01-02 | 2026-01-06 | 1 | 2 | 0 | 1 | 0 |
| 442076 | 85 | 10 | STD | DIST | MTN STATE LTL | 2026-01-07 | 2026-01-07 |   |   |   | 0 | 0 | 0 | 0 | 0 |
| 442080 | 88 | 10 | STD | DLR | MTN STATE LTL | 2026-01-09 | 2026-01-14 | MP | 2026-01-13 | 2026-01-14 | 1 | 3 | 0 | 1 | 0 |
| 442087 | 91 | 10 | STD | DLR | BRH FLEET | 2026-01-08 | 2026-01-08 |   | 2026-01-07 | 2026-01-08 | 1 | 1 | 0 | 1 | 0 |
| 442092 | 92 | 10 | STD | DLR | WILL CALL | 2025-12-30 | 2026-01-05 | MP | 2026-01-02 | 2026-01-02 | 1 | 6 | 0 | 1 | 1 |
| 442094 | 98 | 10 | STD | DLR | MTN STATE LTL | 2026-01-09 | 2026-01-12 | WH | 2026-01-09 | 2026-01-12 | 1 | 3 | 1 | 1 | 0 |
| 442101 | 101 | 10 | STD | DLR | BRH FLEET | 2026-01-09 | 2026-01-09 |   | 2026-01-08 | 2026-01-09 | 1 | 2 | 0 | 1 | 0 |
| 442112 | 103 | 10 | STD | DLR | BRH FLEET | 2026-01-12 | 2026-01-12 |   | 2026-01-06 | 2026-01-08 | 1 | 4 | 0 | 1 | 0 |
| 442114 | 107 | 10 | STD | DLR | BRH FLEET | 2026-01-09 | 2026-01-09 |   | 2026-01-06 | 2026-01-09 | 1 | 5 | 0 | 1 | 0 |
| 442121 | 112 | 10 | STD | DLR | WILL CALL | 2026-01-07 | 2026-01-15 | MP | 2026-01-13 | 2026-01-13 | 1 | 5 | 0 | 1 | 1 |
| 442122 | 117 | 10 | STD | DIST | BRH FLEET | 2026-01-06 | 2026-01-06 |   | 2026-01-02 | 2026-01-05 | 1 | 2 | 0 | 1 | 0 |
| 442131 | 119 | 10 | STD | DLR | WILL CALL | 2025-12-31 | 2025-12-31 |   | 2026-01-05 | 2026-01-05 | 1 | 3 | 0 | 1 | 1 |
| 442137 | 122 | 10 | STD | DLR | WILL CALL | 2026-01-08 | 2026-01-08 |   | 2026-01-08 | 2026-01-08 | 1 | 2 | 0 | 1 | 1 |
| 442145 | 124 | 10 | STD | DLR | WILL CALL | 2026-01-12 | 2026-01-12 |   | 2026-01-12 | 2026-01-12 | 1 | 2 | 0 | 1 | 1 |
| 442151 | 126 | 10 | STD | DIST | BRH FLEET | 2026-01-13 | 2026-01-13 |   | 2026-01-09 | 2026-01-13 | 1 | 5 | 1 | 1 | 0 |
| 442155 | 131 | 10 | STD | DLR | BRH FLEET | 2026-01-06 | 2026-01-09 | MP | 2026-01-09 | 2026-01-12 | 1 | 1 | 0 | 1 | 0 |
| 442162 | 132 | 10 | STD | BLDR | MTN STATE LTL | 2026-01-08 | 2026-01-08 |   | 2026-01-08 | 2026-01-12 | 1 | 2 | 0 | 1 | 0 |
| 442166 | 135 | 10 | STD | DLR | BRH FLEET | 2026-01-14 | 2026-01-14 |   | 2026-01-07 | 2026-01-09 | 1 | 3 | 0 | 1 | 0 |
| 442167 | 138 | 10 | STD | DLR | MTN STATE LTL | 2026-01-09 | 2026-01-09 |   | 2026-01-08 | 2026-01-09 | 1 | 3 | 0 | 1 | 0 |
| 442181 | 141 | 10 | STD | DLR | BRH FLEET | 2026-01-07 | 2026-01-07 |   | 2026-01-02 | 2026-01-07 | 1 | 1 | 1 | 1 | 0 |
| 442183 | 142 | 10 | STD | DIST | BRH FLEET | 2026-01-13 | 2026-01-13 |   | 2026-01-08 | 2026-01-09 | 1 | 3 | 0 | 1 | 0 |
| 442190 | 145 | 10 | STD | BLDR | BRH FLEET | 2026-01-14 | 2026-01-14 |   | 2026-01-08 | 2026-01-09 | 1 | 2 | 1 | 1 | 0 |
| 442191 | 147 | 10 | STD | DLR | BRH FLEET | 2026-01-13 | 2026-01-13 |   | 2026-01-09 | 2026-01-12 | 1 | 5 | 1 | 1 | 0 |
| 442194 | 152 | 10 | STD | DLR | MTN STATE LTL | 2026-01-14 | 2026-01-14 |   | 2026-01-09 | 2026-01-14 | 1 | 3 | 0 | 1 | 0 |
| 442202 | 155 | 10 | STD | DLR | WILL CALL | 2026-01-09 | 2026-01-09 |   | 2026-01-09 | 2026-01-09 | 1 | 4 | 0 | 1 | 1 |
| 442208 | 159 | 10 | STD | DLR | MTN STATE LTL | 2026-01-08 | 2026-01-08 |   | 2026-01-07 | 2026-01-08 | 1 | 6 | 0 | 1 | 0 |
| 442219 | 165 | 10 | SMP | DLR | UPS GRD | 2026-01-12 | 2026-01-12 |   | 2026-01-05 | 2026-01-08 | 1 | 0 | 0 | 0 | 0 |
| 442223 | 167 | 10 | STD | DLR | BRH FLEET | 2026-01-16 | 2026-01-16 |   | 2026-01-12 | 2026-01-15 | 1 | 6 | 0 | 1 | 0 |
| 442237 | 173 | 10 | STD | DIST | BRH FLEET | 2026-01-05 | 2026-01-05 |   | 2026-01-02 | 2026-01-05 | 1 | 5 | 0 | 1 | 0 |
| 442248 | 179 | 10 | STD | DIST | BRH FLEET | 2026-01-12 | 2026-01-15 | MP | 2026-01-14 | 2026-01-15 | 1 | 3 | 0 | 1 | 0 |

… (2,538 more rows and more columns in the original file)

**Sheet: Order lines**

| Order lines |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SO line history as run 04/10/2026, untouched, in columns A to X. Columns Y to AB are the tests each line goes through. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| DC | SO\_NO | LN | TYPE | CUST\_NO | CUST\_NAME | CLASS | ORD\_DT | PROM\_ORIG | PROM\_CUR | CHG\_RSN | VIA | SHIP\_DT | DELIV\_DT | ITEM | DESC |
| 10 | 441871 | 1 | STD | 101244 | Mountaineer Flooring Whse | DIST | 2025-12-10 | 2025-12-24 | 2026-01-06 | MP | BRH FLEET | 2026-01-02 | 2026-01-06 | RO500CHRPEW | Red Oak 5" Character Pewter |
| 10 | 441871 | 2 | STD | 101244 | Mountaineer Flooring Whse | DIST | 2025-12-10 | 2025-12-24 | 2026-01-06 | MP | BRH FLEET | 2026-01-02 | 2026-01-06 | HK500NO1UNF | Hickory 5" No 1 Com Unfin |
| 10 | 441871 | 3 | STD | 101244 | Mountaineer Flooring Whse | DIST | 2025-12-10 | 2025-12-24 | 2026-01-06 | MP | BRH FLEET | 2026-01-02 | 2026-01-06 | MP314SELUNF | Hard Maple 3-1/4" Select Unfin |
| 10 | 441872 | 1 | STD | 101595 | Hurricane Design Floors | DLR | 2025-12-12 | 2025-12-22 | 2026-01-02 | CU | WILL CALL | 2026-01-02 | 2026-01-02 | HK500NO1UNF | Hickory 5" No 1 Com Unfin |
| 10 | 441872 | 2 | STD | 101595 | Hurricane Design Floors | DLR | 2025-12-12 | 2025-12-22 | 2026-01-02 | CU | WILL CALL | 2026-01-02 | 2026-01-02 | RO214NO1COF | Red Oak 2-1/4" No 1 Com Coffee |
| 10 | 441872 | 3 | STD | 101595 | Hurricane Design Floors | DLR | 2025-12-12 | 2025-12-22 | 2026-01-02 | CU | WILL CALL | 2026-01-02 | 2026-01-02 | WO214CHRUNF | White Oak 2-1/4" Character Unfin |
| 10 | 441880 | 1 | STD | 101208 | Summersville Lumber Co | DLR | 2025-12-17 | 2026-01-05 | 2026-01-08 | MP | BRH FLEET | 2026-01-02 | 2026-01-05 | RO214SELPEW | Red Oak 2-1/4" Select Pewter |
| 10 | 441880 | 2 | STD | 101208 | Summersville Lumber Co | DLR | 2025-12-17 | 2026-01-05 | 2026-01-08 | MP | BRH FLEET | 2026-01-02 | 2026-01-05 | AC314NO1COF | Am Cherry 3-1/4" No 1 Com Coffee |
| 10 | 441880 | 3 | STD | 101208 | Summersville Lumber Co | DLR | 2025-12-17 | 2026-01-05 | 2026-01-08 | MP | BRH FLEET | 2026-01-02 | 2026-01-05 | WO-SN78 | White Oak Stair Nose 78" Nat |
| 10 | 441881 | 1 | STD | 101077 | Elkview Building Supply | DLR | 2025-12-17 | 2025-12-30 | 2026-01-06 | MP | WILL CALL | 2026-01-06 | 2026-01-06 | HK314SELPEW | Hickory 3-1/4" Select Pewter |
| 10 | 441881 | 2 | STD | 101077 | Elkview Building Supply | DLR | 2025-12-17 | 2025-12-30 | 2026-01-06 | MP | WILL CALL | 2026-01-06 | 2026-01-06 | RO214CHRSAD | Red Oak 2-1/4" Character Saddle |
| 10 | 441895 | 1 | STD | 101582 | Ashland Tile &amp; Wood | DLR | 2025-12-17 | 2026-01-06 | 2026-01-06 |   | BRH FLEET | 2026-01-02 | 2026-01-06 | HK314SELPEW | Hickory 3-1/4" Select Pewter |
| 10 | 441895 | 2 | STD | 101582 | Ashland Tile &amp; Wood | DLR | 2025-12-17 | 2026-01-06 | 2026-01-06 |   | BRH FLEET | 2026-01-02 | 2026-01-06 | HK314SELGUN | Hickory 3-1/4" Select Gunstock |
| 10 | 441896 | 1 | STD | 101338 | Pocatalico Builders Supply | DLR | 2025-12-17 | 2025-12-30 | 2025-12-30 |   | WILL CALL | 2026-01-02 | 2026-01-02 | HK500NO1GUN | Hickory 5" No 1 Com Gunstock |
| 10 | 441896 | 2 | STD | 101338 | Pocatalico Builders Supply | DLR | 2025-12-17 | 2025-12-30 | 2025-12-30 |   | WILL CALL | 2026-01-02 | 2026-01-02 | MP214SELSAD | Hard Maple 2-1/4" Select Saddle |
| 10 | 441896 | 3 | STD | 101338 | Pocatalico Builders Supply | DLR | 2025-12-17 | 2025-12-30 | 2025-12-30 |   | WILL CALL | 2026-01-02 | 2026-01-02 | AC314SELGUN | Am Cherry 3-1/4" Select Gunstock |
| 10 | 441897 | 1 | STD | 101692 | Logan Home &amp; Hardware | DLR | 2025-12-17 | 2026-01-06 | 2026-01-06 |   | MTN STATE LTL | 2026-01-02 | 2026-01-06 | MP214SELCOF | Hard Maple 2-1/4" Select Coffee |
| 10 | 441897 | 2 | STD | 101692 | Logan Home &amp; Hardware | DLR | 2025-12-17 | 2026-01-06 | 2026-01-06 |   | MTN STATE LTL | 2026-01-02 | 2026-01-06 | RO314SELGUN | Red Oak 3-1/4" Select Gunstock |
| 10 | 441897 | 3 | STD | 101692 | Logan Home &amp; Hardware | DLR | 2025-12-17 | 2026-01-06 | 2026-01-06 |   | MTN STATE LTL | 2026-01-02 | 2026-01-06 | MP214SELSAD | Hard Maple 2-1/4" Select Saddle |
| 10 | 441913 | 1 | STD | 101164 | Bluestone Hardwood Dist | DIST | 2025-12-18 | 2026-01-06 | 2026-01-06 |   | BRH FLEET | 2026-01-05 | 2026-01-06 | RO314CHRUNF | Red Oak 3-1/4" Character Unfin |
| 10 | 441913 | 2 | STD | 101164 | Bluestone Hardwood Dist | DIST | 2025-12-18 | 2026-01-06 | 2026-01-06 |   | BRH FLEET | 2026-01-05 | 2026-01-06 | RO500SELSAD | Red Oak 5" Select Saddle |
| 10 | 441913 | 3 | STD | 101164 | Bluestone Hardwood Dist | DIST | 2025-12-18 | 2026-01-06 | 2026-01-06 |   | BRH FLEET | 2026-01-05 | 2026-01-06 | WO214NO1SAD | White Oak 2-1/4" No 1 Com Saddle |
| 10 | 441916 | 1 | STD | 101582 | Ashland Tile &amp; Wood | DLR | 2025-12-18 | 2026-01-02 | 2026-01-02 |   | MTN STATE LTL | 2026-01-12 | 2026-01-13 | HK500NO1GUN | Hickory 5" No 1 Com Gunstock |
| 10 | 441916 | 2 | STD | 101582 | Ashland Tile &amp; Wood | DLR | 2025-12-18 | 2026-01-02 | 2026-01-02 |   | MTN STATE LTL | 2026-01-12 | 2026-01-13 | RO214NO1COF | Red Oak 2-1/4" No 1 Com Coffee |
| 10 | 441918 | 1 | STD | 101119 | Tri-County Floor Covering | DLR | 2025-12-19 | 2026-01-02 | 2026-01-08 | MP | BRH FLEET | 2026-01-07 | 2026-01-08 | RO500SELSAD | Red Oak 5" Select Saddle |
| 10 | 441918 | 2 | STD | 101119 | Tri-County Floor Covering | DLR | 2025-12-19 | 2026-01-02 | 2026-01-08 | MP | BRH FLEET | 2026-01-07 | 2026-01-08 | RO500CHRSAD | Red Oak 5" Character Saddle |
| 10 | 441918 | 3 | STD | 101119 | Tri-County Floor Covering | DLR | 2025-12-19 | 2026-01-02 | 2026-01-08 | MP | BRH FLEET | 2026-01-07 | 2026-01-08 | RO314SELSAD | Red Oak 3-1/4" Select Saddle |
| 10 | 441918 | 4 | STD | 101119 | Tri-County Floor Covering | DLR | 2025-12-19 | 2026-01-02 | 2026-01-08 | MP | BRH FLEET | 2026-01-07 | 2026-01-08 | HK-TM78 | Hickory T-Mould 78" Nat |
| 10 | 441924 | 1 | STD | 101460 | Beckley Carpet Mart | DLR | 2025-12-19 | 2025-12-31 | 2026-01-09 | MP | BRH FLEET | 2026-01-06 | 2026-01-09 | MP314NO1NAT | Hard Maple 3-1/4" No 1 Com Natural |
| 10 | 441924 | 2 | STD | 101460 | Beckley Carpet Mart | DLR | 2025-12-19 | 2025-12-31 | 2026-01-09 | MP | BRH FLEET | 2026-01-06 | 2026-01-09 | HK314SELGUN | Hickory 3-1/4" Select Gunstock |
| 10 | 441924 | 3 | STD | 101460 | Beckley Carpet Mart | DLR | 2025-12-19 | 2025-12-31 | 2026-01-09 | MP | BRH FLEET | 2026-01-06 | 2026-01-09 | RO500SELSAD | Red Oak 5" Select Saddle |
| 10 | 441946 | 1 | STD | 101582 | Ashland Tile &amp; Wood | DLR | 2025-12-19 | 2026-01-12 | 2026-01-12 |   | BRH FLEET | 2026-01-05 | 2026-01-07 | RO500SELSAD | Red Oak 5" Select Saddle |
| 10 | 441946 | 2 | STD | 101582 | Ashland Tile &amp; Wood | DLR | 2025-12-19 | 2026-01-12 | 2026-01-12 |   | BRH FLEET | 2026-01-05 | 2026-01-07 | WO214NO1SAD | White Oak 2-1/4" No 1 Com Saddle |
| 10 | 441954 | 1 | STD | 101066 | Kanawha City Interiors | DLR | 2025-12-22 | 2026-01-06 | 2026-01-13 | MP | BRH FLEET | 2026-01-09 | 2026-01-12 | RO314CHRUNF | Red Oak 3-1/4" Character Unfin |
| 10 | 441954 | 2 | STD | 101066 | Kanawha City Interiors | DLR | 2025-12-22 | 2026-01-06 | 2026-01-13 | MP | BRH FLEET | 2026-01-09 | 2026-01-12 | RO500SELUNF | Red Oak 5" Select Unfin |
| 10 | 441954 | 3 | STD | 101066 | Kanawha City Interiors | DLR | 2025-12-22 | 2026-01-06 | 2026-01-13 | MP | BRH FLEET | 2026-01-09 | 2026-01-12 | HK314SELGUN | Hickory 3-1/4" Select Gunstock |
| 10 | 441954 | 4 | STD | 101066 | Kanawha City Interiors | DLR | 2025-12-22 | 2026-01-06 | 2026-01-13 | MP | BRH FLEET | 2026-01-09 | 2026-01-12 | WO214SELCOF | White Oak 2-1/4" Select Coffee |
| 10 | 441958 | 1 | STD | 101208 | Summersville Lumber Co | DLR | 2025-12-22 | 2026-01-09 | 2026-01-09 |   | BRH FLEET | 2026-01-07 | 2026-01-09 | RO214NO1COF | Red Oak 2-1/4" No 1 Com Coffee |
| 10 | 441977 | 1 | STD | 101789 | Princeton Floor Center | DLR | 2025-12-22 | 2026-01-08 | 2026-01-08 |   | BRH FLEET | 2026-01-06 | 2026-01-08 | HK314SELPEW | Hickory 3-1/4" Select Pewter |
| 10 | 441984 | 1 | STD | 101119 | Tri-County Floor Covering | DLR | 2025-12-22 | 2026-01-02 | 2026-01-07 | WH | BRH FLEET | 2026-01-06 | 2026-01-07 | HK500NO1UNF | Hickory 5" No 1 Com Unfin |
| 10 | 441984 | 2 | STD | 101119 | Tri-County Floor Covering | DLR | 2025-12-22 | 2026-01-02 | 2026-01-07 | WH | BRH FLEET | 2026-01-06 | 2026-01-07 | RO-TM78 | Red Oak T-Mould 78" Nat |
| 10 | 441984 | 3 | STD | 101119 | Tri-County Floor Covering | DLR | 2025-12-22 | 2026-01-02 | 2026-01-07 | WH | BRH FLEET | 2026-01-06 | 2026-01-07 | WO-QR78 | White Oak Qtr Round 78" Nat |
| 10 | 441984 | 4 | STD | 101119 | Tri-County Floor Covering | DLR | 2025-12-22 | 2026-01-02 | 2026-01-07 | WH | BRH FLEET | 2026-01-06 | 2026-01-07 | RO-SN78 | Red Oak Stair Nose 78" Nat |
| 10 | 441984 | 5 | STD | 101119 | Tri-County Floor Covering | DLR | 2025-12-22 | 2026-01-02 | 2026-01-07 | WH | BRH FLEET | 2026-01-06 | 2026-01-07 | RO-QR78 | Red Oak Qtr Round 78" Nat |
| 10 | 441984 | 6 | STD | 101119 | Tri-County Floor Covering | DLR | 2025-12-22 | 2026-01-02 | 2026-01-07 | WH | BRH FLEET | 2026-01-06 | 2026-01-07 | RO214NO1NAT | Red Oak 2-1/4" No 1 Com Natural |
| 10 | 441986 | 1 | STD | 101816 | S &amp; R Hardwood Installers | BLDR | 2025-12-22 | 2026-01-05 | 2026-01-05 |   | BRH FLEET |   |   | HK500CHRUNF | Hickory 5" Character Unfin |
| 10 | 441986 | 2 | STD | 101816 | S &amp; R Hardwood Installers | BLDR | 2025-12-22 | 2026-01-05 | 2026-01-05 |   | BRH FLEET |   |   | RO-SN78 | Red Oak Stair Nose 78" Nat |
| 10 | 441988 | 1 | SMP | 101066 | Kanawha City Interiors | DLR | 2025-12-22 | 2026-01-08 | 2026-01-08 |   | UPS GRD | 2026-01-07 | 2026-01-08 | SMP-CHAIN | Sample chain 6x9 |
| 10 | 441990 | 1 | STD | 101520 | Big Sandy Floor Supply | DIST | 2025-12-22 | 2026-01-08 | 2026-01-08 |   | BRH FLEET | 2026-01-05 | 2026-01-07 | RO214SELPEW | Red Oak 2-1/4" Select Pewter |
| 10 | 441990 | 2 | STD | 101520 | Big Sandy Floor Supply | DIST | 2025-12-22 | 2026-01-08 | 2026-01-08 |   | BRH FLEET | 2026-01-05 | 2026-01-07 | WO-SN78 | White Oak Stair Nose 78" Nat |
| 10 | 441990 | 3 | STD | 101520 | Big Sandy Floor Supply | DIST | 2025-12-22 | 2026-01-08 | 2026-01-08 |   | BRH FLEET | 2026-01-05 | 2026-01-07 | WO-RD78 | White Oak Reducer 78" Nat |
| 10 | 441990 | 4 | STD | 101520 | Big Sandy Floor Supply | DIST | 2025-12-22 | 2026-01-08 | 2026-01-08 |   | BRH FLEET | 2026-01-05 | 2026-01-07 | RO214NO1COF | Red Oak 2-1/4" No 1 Com Coffee |
| 10 | 441991 | 1 | STD | 101692 | Logan Home &amp; Hardware | DLR | 2025-12-22 | 2026-01-05 | 2026-01-05 |   | KV CARTAGE | 2026-01-02 | 2026-01-05 | MP314SELPEW | Hard Maple 3-1/4" Select Pewter |
| 10 | 441991 | 2 | STD | 101692 | Logan Home &amp; Hardware | DLR | 2025-12-22 | 2026-01-05 | 2026-01-05 |   | KV CARTAGE | 2026-01-02 | 2026-01-05 | RO-SN78 | Red Oak Stair Nose 78" Nat |
| 10 | 441991 | 3 | STD | 101692 | Logan Home &amp; Hardware | DLR | 2025-12-22 | 2026-01-05 | 2026-01-05 |   | KV CARTAGE | 2026-01-02 | 2026-01-05 | HK314SELGUN | Hickory 3-1/4" Select Gunstock |
| 10 | 441996 | 1 | STD | 101417 | Lewisburg Floor Gallery | DLR | 2025-12-22 | 2026-01-07 | 2026-01-16 | CU | BRH FLEET | 2026-01-14 | 2026-01-16 | MP500SELUNF | Hard Maple 5" Select Unfin |
| 10 | 441996 | 2 | STD | 101417 | Lewisburg Floor Gallery | DLR | 2025-12-22 | 2026-01-07 | 2026-01-16 | CU | BRH FLEET | 2026-01-14 | 2026-01-16 | RO314CHRUNF | Red Oak 3-1/4" Character Unfin |

… (8,350 more rows and more columns in the original file)

**Sheet: Claims**

| Claims |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Claims log as received, untouched, in columns A to P. Columns Q to S apply the rules: month received; approved and open count; denied and void do not. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CLAIM\_NO | DC | RECD\_DT | SO\_NO | LN | SHIP\_DT | CUST\_NO | CUST\_NAME | ITEM | REASON | QTY | UOM | CR\_REQ | CR\_APPR | STAT | NOTE |
| C26-0001 | 10 | 2026-01-02 | 439908 | 1 | 2025-11-25 | 101318 | Guyandotte Floors Inc | WO314CHRCOF | TD | 24 | CTN | 2341.64 | 2341.64 | APPR | shifted load, ends broken |
| C26-0002 | 10 | 2026-01-02 | 440411 | 3 | 2025-12-08 | 101595 | Hurricane Design Floors | RO314CHRUNF | WI | 9 | CTN | 562.58 | 562.58 | APPR | wrong width, swap pending |
| C26-0003 | 20 | 2026-01-02 | 440437 | 2 | 2025-12-05 | 201536 | Westerville Design Floors | HK314SELGUN | WI | 9 | CTN | 986.1 | 0 | DENY | pallet tag mix-up |
| C26-0004 | 10 | 2026-01-05 | 440581 | 3 | 2025-12-08 | 101066 | Kanawha City Interiors | AC314SELGUN | FD | 11 | CTN | 1588.87 | 0 | DENY | finish peel |
| C26-0005 | 20 | 2026-01-05 | 441218 | 3 | 2025-12-26 | 201427 | Maumee Contract Interiors | RO500CHRSAD | HD | 3 | CTN | 323.8 | 161.9 | APPR | ctns crushed bottom tier |
| C26-0006 | 20 | 2026-01-06 | 441430 | 2 | 2025-12-26 | 201690 | Kokomo Floor Covering | WO214CHRUNF | TD | 25 | CTN | 2024.21 | 2024.21 | APPR | load shifted, photos on file |
| C26-0007 | 10 | 2026-01-07 | 441377 | 1 | 2025-12-26 | 101816 | S &amp; R Hardwood Installers | RO314SELSAD | HD | 4 | CTN | 398.45 | 0 | VOID | dup entry |
| C26-0008 | 10 | 2026-01-07 | 441057 | 1 | 2025-12-23 | 101275 | Ripley Home Center | HK500NO1GUN | SH | 10 | CTN | 1281.69 | 0 | DENY | one pallet missing at delivery |
| C26-0009 | 40 | 2026-01-07 | 441360 | 2 | 2025-12-24 | 401343 | Spartan Floor Supply | AC500SELSAD | MD | 26 | CTN | 5317.59 | 5317.59 | APPR | overwood at joints |
| C26-0010 | 20 | 2026-01-08 | 441205 | 2 | 2025-12-22 | 201086 | Buckeye Lake Interiors | RO214CHRSAD | HD | 10 | CTN | 771.34 | 771.34 | APPR | ctns crushed bottom tier |
| C26-0011 | 40 | 2026-01-08 | 440451 | 2 | 2025-12-02 | 401371 | Foothills Interiors | RO500CHRSAD | TD | 16 | CTN | 1726.95 | 0 | DENY | shifted load, ends broken |
| C26-0012 | 20 | 2026-01-09 | 441233 | 1 | 2025-12-31 | 201086 | Buckeye Lake Interiors | RO214SELPEW | HD | 27 | CTN | 2721.76 | 2721.76 | APPR | banding cut into top row |
| C26-0013 | 20 | 2026-01-12 | 441486 | 1 | 2025-12-31 | 201536 | Westerville Design Floors | MP314SELUNF | SH | 22 | CTN | 2066.53 | 2066.53 | APPR | one pallet missing at delivery |
| C26-0014 | 20 | 2026-01-12 | 441133 | 2 | 2025-12-24 | 201004 | Ohio Valley Floor Supply | RO214CHRSAD | HD | 5 | CTN | 385.67 | 385.67 | APPR | ctns crushed bottom tier |
| C26-0015 | 40 | 2026-01-12 | 441067 | 1 | 2025-12-19 | 401583 | Blue Ridge Floor Co - Hky | HK500CHRCOF | HD | 6 | CTN | 712.36 | 712.36 | APPR | wet cartons, dock door 4 |
| C26-0016 | 10 | 2026-01-13 | 441309 | 1 | 2025-12-26 | 101488 | New River Contract Floors | RO500CHRPEW | FD | 25 | CTN | 2698.36 | 0 | VOID | dup entry |
| C26-0017 | 20 | 2026-01-13 | 440937 | 1 | 2025-12-19 | 201786 | Richmond Ind Carpet &amp; Wd | RO500SELUNF | GR | 20 | CTN | 2313.18 | 2313.18 | APPR | excess character for grade |
| C26-0018 | 10 | 2026-01-15 | 440700 | 3 | 2025-12-12 | 101632 | Spencer Millwork | RO214SELPEW | TD | 29 | CTN | 2923.37 | 2923.37 | APPR | rain damage, tarp |
| C26-0019 | 10 | 2026-01-15 | 441519 | 1 | 2025-12-30 | 101244 | Mountaineer Flooring Whse | RO500CHRPEW | MC | 11 | CTN | 1187.28 | 593.64 | APPR | cupping after 2 wks |
| C26-0020 | 10 | 2026-01-15 | 441153 | 2 | 2025-12-26 | 101582 | Ashland Tile &amp; Wood | RO214CHRSAD | MD | 7 | CTN | 539.94 | 539.94 | APPR | overwood at joints |
| C26-0021 | 10 | 2026-01-16 | 441259 | 3 | 2025-12-23 | 101703 | Point Pleasant Lumber | MP500SELSAD | FD | 11 | CTN | 1784.27 | 1784.27 | APPR | finish peel |
| C26-0022 | 20 | 2026-01-16 | 441578 | 1 | 2025-12-31 | 201536 | Westerville Design Floors | RO500CHRPEW | MD | 8 | CTN | 863.47 | 431.74 | APPR | end match off |
| C26-0023 | 40 | 2026-01-16 | 441361 | 3 | 2025-12-30 | 401409 | Gaston Carpet &amp; Wood | HK314SELPEW | TD | 8 | CTN | 876.54 | 876.54 | APPR | load shifted, photos on file |
| C26-0024 | 20 | 2026-01-19 | 441987 | 1 | 2026-01-02 | 201427 | Maumee Contract Interiors | MP314NO1NAT | TD | 6 | CTN | 567.77 | 567.77 | APPR | shifted load, ends broken |
| C26-0025 | 40 | 2026-01-19 | 441659 | 1 | 2025-12-31 | 401501 | Sandhills Home Ctr | RO214NO1COF | FD | 15 | CTN | 1249.24 | 1249.24 | APPR | finish peel |
| C26-0026 | 20 | 2026-01-20 | 440986 | 1 | 2025-12-23 | 201160 | Miami Valley Wood Floors | AC314SELGUN | MD | 11 | CTN | 1588.87 | 0 | VOID | dup entry |
| C26-0027 | 20 | 2026-01-21 | 442035 | 2 | 2026-01-05 | 201570 | Licking Cty Bldg Supply | MP-QR78 | SH | 1 | PC | 9.14 | 9.14 | APPR | trim not on truck |
| C26-0028 | 20 | 2026-01-21 | 442741 | 3 | 2026-01-14 | 201056 | Scioto Hardwood Distributors | WO214CHRUNF | MC | 37 | CTN | 2995.83 | 0 | DENY | cupping after 2 wks |
| C26-0029 | 10 | 2026-01-22 | 442979 | 2 | 2026-01-15 | 101520 | Big Sandy Floor Supply | MP214SELSAD | SH | 6 | CTN | 695.57 | 695.57 | APPR | trim not on truck |
| C26-0030 | 10 | 2026-01-22 | 442322 | 4 | 2026-01-13 | 101208 | Summersville Lumber Co | RO314CHRUNF | TD | 5 | CTN | 312.54 | 0 | DENY | carton corners crushed on arrival |
| C26-0031 | 40 | 2026-01-23 | 441928 | 2 | 2026-01-06 | 401013 | Piedmont Wood Floor Dist | RO500CHRSAD | WI | 8 | CTN | 863.47 | 863.47 | APPR | wrong grade shipped |
| C26-0032 | 10 | 2026-01-27 | 442443 | 4 | 2026-01-12 | 101026 | Teays Valley Carpet &amp; Floor | RO214SELPEW | WI | 1 | CTN | 100.81 | 100.81 | APPR | wrong width, swap pending |
| C26-0033 | 20 | 2026-01-27 | 441012 | 3 | 2025-12-17 | 201716 | Delaware Millwork &amp; Floor | HK314SELGUN | HD | 8 | CTN | 876.54 | 438.27 | APPR | fork damage to pallet corner |
| C26-0034 | 20 | 2026-01-28 | 442542 | 4 | 2026-01-14 | 201264 | Olentangy Builders Grp | RO500SELUNF | MC | 9 | CTN | 1040.93 | 1040.93 | APPR | cupping after 2 wks |
| C26-0035 | 20 | 2026-01-28 | 443326 | 1 | 2026-01-22 | 201371 | Great Lakes Flooring Whse | WO214SELCOF | GR | 11 | CTN | 1419.39 | 709.7 | APPR | excess character for grade |
| C26-0036 | 20 | 2026-01-28 | 442732 | 5 | 2026-01-13 | 201056 | Scioto Hardwood Distributors | HK314SELGUN | MD | 6 | CTN | 657.4 | 657.4 | APPR | overwood at joints |
| C26-0037 | 10 | 2026-01-30 | 442274 | 6 | 2026-01-13 | 101066 | Kanawha City Interiors | HK500NO1UNF | GR | 2 | CTN | 210.22 | 105.11 | APPR | short boards over allowance |
| C26-0038 | 20 | 2026-02-02 | 442491 | 1 | 2026-01-15 | 201741 | Mad River Flooring | HK500NO1UNF | TD | 1 | CTN | 105.11 | 105.11 | APPR | rain damage, tarp |
| C26-0039 | 20 | 2026-02-02 | 441201 | 1 | 2025-12-30 | 201786 | Richmond Ind Carpet &amp; Wd | RO214NO1NAT | WI | 13 | CTN | 1082.68 | 541.34 | APPR | rec'd wrong color |
| C26-0040 | 10 | 2026-02-03 | 441638 | 1 | 2025-12-30 | 101520 | Big Sandy Floor Supply | HK500CHRUNF | FD | 27 | CTN | 2628.59 | 2628.59 | APPR | color variation between lots |
| C26-0041 | 10 | 2026-02-04 | 441450 | 2 | 2025-12-30 | 101077 | Elkview Building Supply | HK314SELGUN | MD | 5 | CTN | 547.84 | 0 | VOID | dup entry |
| C26-0042 | 20 | 2026-02-04 | 442828 | 1 | 2026-01-20 | 201427 | Maumee Contract Interiors | AC314SELGUN | HD | 4 | CTN | 577.77 | 577.77 | APPR | fork damage to pallet corner |
| C26-0043 | 10 | 2026-02-05 | 443067 | 2 | 2026-01-23 | 101789 | Princeton Floor Center | RO314SELGUN | FD | 10 | CTN | 996.13 | 996.13 | APPR | color variation between lots |
| C26-0044 | 10 | 2026-02-06 | 443191 | 4 | 2026-01-22 | 101318 | Guyandotte Floors Inc | RO-TM78 | HD | 2 | PC | 37.49 | 37.49 | APPR | fork damage to pallet corner |
| C26-0045 | 20 | 2026-02-09 | 442890 | 1 | 2026-01-20 | 201716 | Delaware Millwork &amp; Floor | RO214NO1COF | FD | 27 | CTN | 2248.64 | 2248.64 | APPR | color variation between lots |
| C26-0046 | 10 | 2026-02-10 | 442822 | 2 | 2026-01-13 | 101338 | Pocatalico Builders Supply | WO-RD78 | TD | 9 | PC | 227.36 | 227.36 | APPR | shifted load, ends broken |
| C26-0047 | 40 | 2026-02-10 | 443072 | 1 | 2026-01-19 | 401409 | Gaston Carpet &amp; Wood | RO314CHRUNF | FD | 9 | CTN | 562.58 |   | OPEN | color variation between lots |
| C26-0048 | 10 | 2026-02-12 | 444195 | 1 | 2026-01-30 | 101244 | Mountaineer Flooring Whse | RO214SELPEW | WI | 11 | CTN | 1108.86 | 1108.86 | APPR | rec'd wrong color |
| C26-0049 | 40 | 2026-02-12 | 443208 | 1 | 2026-01-16 | 401240 | Queen City Hardwoods | RO500CHRPEW | MD | 10 | CTN | 1079.34 | 1079.34 | APPR | overwood at joints |
| C26-0050 | 10 | 2026-02-13 | 444296 | 3 | 2026-02-04 | 101275 | Ripley Home Center | MP-SN78 | GR | 11 | PC | 386.13 |   | OPEN | excess character for grade |
| C26-0051 | 10 | 2026-02-16 | 443274 | 1 | 2026-01-22 | 101318 | Guyandotte Floors Inc | WO214NO1PEW | WI | 14 | CTN | 1492.39 | 1492.39 | APPR | pallet tag mix-up |
| C26-0052 | 10 | 2026-02-16 | 443892 | 1 | 2026-02-04 | 101520 | Big Sandy Floor Supply | RO214NO1COF | MD | 4 | CTN | 333.13 | 333.13 | APPR | tongue broken / chipout |
| C26-0053 | 20 | 2026-02-16 | 443485 | 3 | 2026-01-27 | 201264 | Olentangy Builders Grp | MP214SELCOF | WI | 5 | CTN | 579.64 | 289.82 | APPR | rec'd wrong color |
| C26-0054 | 20 | 2026-02-16 | 443436 | 1 | 2026-01-22 | 201786 | Richmond Ind Carpet &amp; Wd | RO500SELUNF | SH | 7 | CTN | 809.61 | 0 | DENY | one pallet missing at delivery |
| C26-0055 | 20 | 2026-02-16 | 443607 | 2 | 2026-01-30 | 201371 | Great Lakes Flooring Whse | MP314CHRPEW | MD | 12 | CTN | 1051.88 | 1051.88 | APPR | overwood at joints |
| C26-0056 | 20 | 2026-02-16 | 443133 | 6 | 2026-01-20 | 201160 | Miami Valley Wood Floors | RO214CHRCOF | FD | 4 | CTN | 308.54 | 0 | DENY | color variation between lots |
| C26-0057 | 40 | 2026-02-16 | 443657 | 3 | 2026-02-02 | 401185 | Uwharrie Builders Supply | RO-TM78 | GR | 1 | PC | 18.74 |   | OPEN | short boards over allowance |

… (60 more rows and more columns in the original file)

**Sheet: Cycle counts**

| Cycle counts |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| First counts, before adjustment, untouched, in columns A to I. Column K is the test used; L to O are for the Walk and for pricing the other ways of doing it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| DC | COUNT\_DT | BIN | ITEM | ABC | UOM | SYS\_QTY | CNT\_QTY | UNIT\_COST | Month | Count equals system? | Within 5% either way? | Within 1 unit? | Net \$ variance | System \$ |
| 10 | 2026-01-02 | A14-4 | RO500SELSAD | A | CTN | 53 | 53 | 99.33 | 1 | 1 | 1 | 1 | 0 | 5264.49 |
| 10 | 2026-01-02 | D10-4 | RO314CHRUNF | A | CTN | 83 | 83 | 44.02 | 1 | 1 | 1 | 1 | 0 | 3653.66 |
| 10 | 2026-01-02 | G07-2 | AC314SELGUN | A | CTN | 42 | 42 | 101.72 | 1 | 1 | 1 | 1 | 0 | 4272.24 |
| 10 | 2026-01-02 | G14-3 | MP314SELUNF | A | CTN | 26 | 26 | 66.15 | 1 | 1 | 1 | 1 | 0 | 1719.9 |
| 10 | 2026-01-02 | G24-4 | HK314SELGUN | A | CTN | 45 | 45 | 77.16 | 1 | 1 | 1 | 1 | 0 | 3472.2 |
| 10 | 2026-01-02 | H10-2 | MP314SELUNF | A | CTN | 62 | 62 | 66.15 | 1 | 1 | 1 | 1 | 0 | 4101.3 |
| 10 | 2026-01-05 | A03-2 | RO-SN78 | C | PC | 54 | 54 | 21.5 | 1 | 1 | 1 | 1 | 0 | 1161 |
| 10 | 2026-01-05 | B20-1 | AC314SELGUN | A | CTN | 75 | 75 | 101.72 | 1 | 1 | 1 | 1 | 0 | 7629 |
| 10 | 2026-01-05 | E14-2 | WO214SELCOF | A | CTN | 70 | 70 | 90.87 | 1 | 1 | 1 | 1 | 0 | 6360.9 |
| 10 | 2026-01-05 | F06-2 | HK314SELGUN | A | CTN | 94 | 93 | 77.16 | 1 | 0 | 1 | 1 | -77.16 | 7253.04 |
| 10 | 2026-01-05 | F24-2 | AC314SELGUN | A | CTN | 75 | 75 | 101.72 | 1 | 1 | 1 | 1 | 0 | 7629 |
| 10 | 2026-01-05 | G05-3 | WO214NO1PEW | A | CTN | 68 | 68 | 75.07 | 1 | 1 | 1 | 1 | 0 | 5104.76 |
| 10 | 2026-01-05 | H12-1 | RO314SELGUN | B | CTN | 47 | 47 | 70.15 | 1 | 1 | 1 | 1 | 0 | 3297.05 |
| 10 | 2026-01-06 | A02-3 | HK500NO1UNF | A | CTN | 85 | 85 | 74.02 | 1 | 1 | 1 | 1 | 0 | 6291.7 |
| 10 | 2026-01-06 | A22-2 | AC314SELGUN | A | CTN | 47 | 47 | 101.72 | 1 | 1 | 1 | 1 | 0 | 4780.84 |
| 10 | 2026-01-06 | B10-4 | RO214SELPEW | A | CTN | 7 | 7 | 70.99 | 1 | 1 | 1 | 1 | 0 | 496.93 |
| 10 | 2026-01-06 | B22-2 | MP314SELUNF | A | CTN | 87 | 87 | 66.15 | 1 | 1 | 1 | 1 | 0 | 5755.05 |
| 10 | 2026-01-06 | D19-1 | RO500SELSAD | A | CTN | 68 | 68 | 99.33 | 1 | 1 | 1 | 1 | 0 | 6754.44 |
| 10 | 2026-01-06 | E20-3 | MP314NO1NAT | A | CTN | 7 | 7 | 66.64 | 1 | 1 | 1 | 1 | 0 | 466.48 |
| 10 | 2026-01-06 | F13-1 | MP500SELUNF | B | CTN | 70 | 70 | 93.67 | 1 | 1 | 1 | 1 | 0 | 6556.9 |
| 10 | 2026-01-06 | G11-1 | RO214SELPEW | A | CTN | 14 | 14 | 70.99 | 1 | 1 | 1 | 1 | 0 | 993.86 |
| 10 | 2026-01-06 | H20-3 | RO314SELSAD | B | CTN | 81 | 81 | 70.15 | 1 | 1 | 1 | 1 | 0 | 5682.15 |
| 10 | 2026-01-06 | H21-4 | HK314SELGUN | A | CTN | 83 | 83 | 77.16 | 1 | 1 | 1 | 1 | 0 | 6404.28 |
| 10 | 2026-01-07 | B05-1 | MP314SELPEW | B | CTN | 56 | 56 | 80.67 | 1 | 1 | 1 | 1 | 0 | 4517.52 |
| 10 | 2026-01-07 | C13-4 | RO214CHRCOF | A | CTN | 82 | 82 | 54.32 | 1 | 1 | 1 | 1 | 0 | 4454.24 |
| 10 | 2026-01-07 | D23-3 | AC314SELSAD | B | CTN | 36 | 36 | 101.72 | 1 | 1 | 1 | 1 | 0 | 3661.92 |
| 10 | 2026-01-07 | H14-2 | RO214CHRSAD | A | CTN | 40 | 40 | 54.32 | 1 | 1 | 1 | 1 | 0 | 2172.8 |
| 10 | 2026-01-08 | A14-4 | RO214NO1COF | A | CTN | 90 | 90 | 58.65 | 1 | 1 | 1 | 1 | 0 | 5278.5 |
| 10 | 2026-01-08 | B03-4 | HK500NO1UNF | A | CTN | 30 | 30 | 74.02 | 1 | 1 | 1 | 1 | 0 | 2220.6 |
| 10 | 2026-01-08 | C09-2 | RO214NO1COF | A | CTN | 86 | 86 | 58.65 | 1 | 1 | 1 | 1 | 0 | 5043.9 |
| 10 | 2026-01-08 | C17-3 | HK500NO1UNF | A | CTN | 4 | 4 | 74.02 | 1 | 1 | 1 | 1 | 0 | 296.08 |
| 10 | 2026-01-08 | C18-1 | MP500SELUNF | B | CTN | 23 | 23 | 93.67 | 1 | 1 | 1 | 1 | 0 | 2154.41 |
| 10 | 2026-01-08 | D05-2 | AC314SELGUN | A | CTN | 27 | 27 | 101.72 | 1 | 1 | 1 | 1 | 0 | 2746.44 |
| 10 | 2026-01-08 | D09-2 | HK-QR78 | C | PC | 44 | 44 | 6.16 | 1 | 1 | 1 | 1 | 0 | 271.04 |
| 10 | 2026-01-08 | D12-1 | RO500SELSAD | A | CTN | 42 | 42 | 99.33 | 1 | 1 | 1 | 1 | 0 | 4171.86 |
| 10 | 2026-01-08 | E09-3 | RO314CHRUNF | A | CTN | 16 | 16 | 44.02 | 1 | 1 | 1 | 1 | 0 | 704.32 |
| 10 | 2026-01-08 | F11-3 | RO314CHRUNF | A | CTN | 10 | 10 | 44.02 | 1 | 1 | 1 | 1 | 0 | 440.2 |
| 10 | 2026-01-08 | F18-1 | HK500NO1GUN | B | CTN | 74 | 74 | 90.26 | 1 | 1 | 1 | 1 | 0 | 6679.24 |
| 10 | 2026-01-08 | H13-2 | WO214NO1PEW | A | CTN | 90 | 90 | 75.07 | 1 | 1 | 1 | 1 | 0 | 6756.3 |
| 10 | 2026-01-08 | H16-2 | HK314SELPEW | A | CTN | 24 | 24 | 77.16 | 1 | 1 | 1 | 1 | 0 | 1851.84 |
| 10 | 2026-01-09 | C15-3 | AC314SELGUN | A | CTN | 42 | 42 | 101.72 | 1 | 1 | 1 | 1 | 0 | 4272.24 |
| 10 | 2026-01-09 | D10-2 | RO314CHRUNF | A | CTN | 41 | 41 | 44.02 | 1 | 1 | 1 | 1 | 0 | 1804.82 |
| 10 | 2026-01-09 | D12-2 | RO214CHRCOF | A | CTN | 15 | 10 | 54.32 | 1 | 0 | 0 | 0 | -271.6 | 814.8 |
| 10 | 2026-01-09 | D19-4 | RO500SELSAD | A | CTN | 9 | 9 | 99.33 | 1 | 1 | 1 | 1 | 0 | 893.97 |
| 10 | 2026-01-09 | E13-4 | HK314SELGUN | A | CTN | 95 | 95 | 77.16 | 1 | 1 | 1 | 1 | 0 | 7330.2 |
| 10 | 2026-01-09 | E14-2 | MP214SELSAD | B | CTN | 89 | 89 | 81.64 | 1 | 1 | 1 | 1 | 0 | 7265.96 |
| 10 | 2026-01-09 | E19-3 | WO214NO1SAD | B | CTN | 77 | 77 | 75.07 | 1 | 1 | 1 | 1 | 0 | 5780.39 |
| 10 | 2026-01-09 | H14-1 | WO-SN78 | C | PC | 16 | 16 | 27.52 | 1 | 1 | 1 | 1 | 0 | 440.32 |
| 10 | 2026-01-09 | H19-4 | RO214CHRSAD | A | CTN | 17 | 17 | 54.32 | 1 | 1 | 1 | 1 | 0 | 923.44 |
| 10 | 2026-01-09 | H21-3 | RO-RD78 | C | PC | 94 | 94 | 13.9 | 1 | 1 | 1 | 1 | 0 | 1306.6 |
| 10 | 2026-01-12 | A14-2 | AC314CHRUNF | B | CTN | 18 | 24 | 63.83 | 1 | 0 | 0 | 0 | 382.98 | 1148.94 |
| 10 | 2026-01-12 | B10-3 | RO314CHRUNF | A | CTN | 56 | 56 | 44.02 | 1 | 1 | 1 | 1 | 0 | 2465.12 |
| 10 | 2026-01-12 | B14-3 | WO214NO1SAD | B | CTN | 91 | 91 | 75.07 | 1 | 1 | 1 | 1 | 0 | 6831.37 |
| 10 | 2026-01-12 | B18-1 | RO214CHRSAD | A | CTN | 0 | 52 | 54.32 | 1 | 0 | 0 | 0 | 2824.64 | 0 |
| 10 | 2026-01-12 | B23-2 | MP314SELPEW | B | CTN | 34 | 34 | 80.67 | 1 | 1 | 1 | 1 | 0 | 2742.78 |
| 10 | 2026-01-12 | C08-1 | MP314NO1NAT | A | CTN | 65 | 65 | 66.64 | 1 | 1 | 1 | 1 | 0 | 4331.6 |
| 10 | 2026-01-12 | C18-1 | RO314CHRUNF | A | CTN | 66 | 67 | 44.02 | 1 | 0 | 1 | 1 | 44.02 | 2905.32 |

… (1,794 more rows in the original file)

**Sheet: Cost and volume**

| Cost and volume |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GL by DC, B. Green, 04/09/2026, March closed. Amounts untouched. Column L says where each account goes; change it and every cost number follows. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Acct | Description | Nitro Jan | Nitro Feb | Nitro Mar | Grove City Jan | Grove City Feb | Grove City Mar | Concord Jan | Concord Feb | Concord Mar | Goes to | Why | Note on the GL |
| 6110 | Warehouse wages | 26597.1 | 27510.2 | 28450.8 | 23365 | 24042.6 | 26645 | 16349.5 | 15740.3 | 18215.9 | Handling | Warehouse account |   |
| 6115 | Warehouse overtime | 4065 | 3834.31 | 4159.73 | 2828.99 | 2708.18 | 3438.98 | 1909.82 | 1527.27 | 1857.72 | Handling | Warehouse account |   |
| 6120 | Payroll taxes &amp; benefits, warehouse | 8196.15 | 8912.71 | 8825.2 | 7755.52 | 7895.05 | 8849.02 | 5329.64 | 5318.53 | 5916.44 | Handling | Warehouse account |   |
| 6210 | Lift truck lease &amp; propane | 4726.16 | 5009.48 | 4987.16 | 5088.03 | 5145.72 | 5589.82 | 2997.77 | 2749.98 | 3142.49 | Handling | Warehouse account |   |
| 6220 | Pallets, wrap, strapping | 3827.31 | 4518.36 | 4603.23 | 4206.38 | 5034.82 | 6023.24 | 2613.13 | 2381.97 | 3047.42 | Handling | Warehouse account |   |
| 6230 | Equipment repair | 1408.55 | 1649.18 | 1772.15 | 1350.03 | 1518.11 | 1823.08 | 822.94 | 753.68 | 936.44 | Handling | Warehouse account |   |
| 6450 | Contract services | 897.41 | 1095.43 | 1149.78 | 9665.74 | 10915.3 | 13294.6 | 665.69 | 587.42 | 729.51 | Handling | Agency labor goes in. Same account everywhere, so all of it goes in | DC 20: agency labor on the floor. DC 10 and 40: snow removal, pest control, dock door service. |
| 6510 | Building rent | 21400 | 21400 | 21400 | 33250 | 33250 | 33250 | 29800 | 29800 | 29800 | Left out | Rent |   |
| 6520 | Property tax &amp; insurance | 4385 | 4385 | 4385 | 3120 | 3120 | 3120 | 2960 | 2960 | 2960 | Left out | Property tax and insurance |   |
| 6530 | Utilities | 3421.22 | 2863.95 | 2805.87 | 3884.45 | 3114 | 3236.34 | 2681.69 | 1965.93 | 2090.37 | Handling | Not on the list to leave out. Warehouse account, so it goes in |   |
| 6540 | Depreciation, racking &amp; equipment | 3942.17 | 3942.17 | 3942.17 | 5210.5 | 5210.5 | 5210.5 | 4688.33 | 4688.33 | 4688.33 | Left out | Depreciation |   |
| 6710 | Outbound freight, common carrier | 50200.5 | 49597.6 | 57641.3 | 128086 | 144672 | 166314 | 87095.4 | 75789 | 100859 | Freight | What we pay to deliver |   |
| 6720 | Fleet, driver wages &amp; benefits | 34129 | 36038 | 41081.9 | 0 | 0 | 0 | 0 | 0 | 0 | Freight | Nitro's own trucks are freight | Nitro trucks only |
| 6730 | Fleet, fuel, lease &amp; repair | 24697.9 | 24558.5 | 27497.5 | 0 | 0 | 0 | 0 | 0 | 0 | Freight | Nitro's own trucks are freight | Nitro trucks only |
| 6735 | Fuel surcharge, detention, liftgate | 3900.91 | 4004.17 | 4606.92 | 7378.95 | 8422.07 | 9619.73 | 5181.87 | 4408.97 | 5790.3 | Freight | What we pay to deliver |   |
| 6740 | Interbranch transfer freight | 7136.85 | 5925.16 | 4948.24 | 8361.56 | 8603.69 | 10481.7 | 12845.8 | 12360.5 | 17498.7 | Left out | Transfers are a planning decision | Charged to the receiving DC |
| 6750 | Freight billed to customers | -18450.1 | -18297.3 | -20642.3 | -33585.2 | -34998.1 | -41186.9 | -18139.8 | -15033.2 | -20769.4 | Left out | Freight is what we pay, before billing back | Credit |
| 6910 | Corporate allocation | 18600 | 18600 | 18600 | 16100 | 16100 | 16100 | 11300 | 11300 | 11300 | Left out | Corporate allocation |   |
|   | Handling | 53138.9 | 55393.6 | 56754 | 58144.1 | 60373.8 | 68900 | 33370.2 | 31025.1 | 35936.3 |   |   |   |
|   | Freight | 112928 | 114198 | 130828 | 135465 | 153094 | 175933 | 92277.3 | 80198 | 106649 |   |   |   |
|   | Left out | 37013.9 | 35955 | 32633.2 | 32456.8 | 31286.1 | 26975.3 | 43454.3 | 46075.6 | 45477.6 |   |   |   |
|   | All accounts | 203081 | 205547 | 220215 | 226066 | 244753 | 271809 | 169102 | 157299 | 188063 |   |   |   |
| Flooring shipped, MSF, from invoicing. All shipments in the month, backorders included. No trim. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| DC | Month | MSF shipped | Will call MSF | MSF delivered |   |   |   |   |   |   |   |   |   |
| Nitro | Jan | 583.4 | 86 | 497.4 |   |   |   |   |   |   |   |   |   |
| Nitro | Feb | 700.9 | 149.2 | 551.7 |   |   |   |   |   |   |   |   |   |
| Nitro | Mar | 760.9 | 125.9 | 635 |   |   |   |   |   |   |   |   |   |
| Grove City | Jan | 574 | 25.4 | 548.6 |   |   |   |   |   |   |   |   |   |
| Grove City | Feb | 693.8 | 21.1 | 672.7 |   |   |   |   |   |   |   |   |   |
| Grove City | Mar | 878.5 | 61.8 | 816.7 |   |   |   |   |   |   |   |   |   |
| Concord | Jan | 391.1 | 32.5 | 358.6 |   |   |   |   |   |   |   |   |   |
| Concord | Feb | 338.4 | 48.4 | 290 |   |   |   |   |   |   |   |   |   |
| Concord | Mar | 453.6 | 39.8 | 413.8 |   |   |   |   |   |   |   |   |   |

**Sheet: As submitted**

| As submitted |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| The three scorecards as turned in on 04/07/2026, with each DC's own description of how it figures the number. |   |   |   |   |   |   |
| DC | Measure | Jan | Feb | Mar | Q1 | How they figure it |
| Nitro | Shipped on time % | 98.4 | 99.3 | 98.1 | 98.6 | Orders that left the dock on or before the promise date in the system, samples included. Will call not counted. |
| Nitro | Fill rate % | 100 | 100 | 99.7 | 99.9 | Pieces and cartons shipped to date over ordered. Cancelled lines not counted. |
| Nitro | Inventory accuracy % | 95.1 | 95.5 | 96.1 | 95.6 | Bins counted within 5% of the system |
| Nitro | Warehouse \$/MSF | 52.56 | 44.72 | 42.86 | 46.26 | Wages and overtime (6110, 6115) over MSF shipped |
| Nitro | Freight \$/MSF | 86.05 | 70.76 | 75.75 | 76.98 | Common carrier bills (6710) over MSF shipped |
| Nitro | Damage claims | 0 | 2 | 2 | 4 | Number of approved claims for warehouse damage |
| Grove City | On-time delivery % | 96.4 | 97.1 | 98.3 | 97.4 | Order lines delivered by the current promise date plus one working day. Excludes will call, samples, cancelled lines and orders with no POD. |
| Grove City | Line fill % | 94.7 | 94.8 | 94.8 | 94.7 | Order lines shipped in full on the first shipment. Excludes samples and all cancelled lines. |
| Grove City | Bin accuracy % | 96.2 | 95.7 | 94.7 | 95.5 | Bins where the count matched the system exactly |
| Grove City | Warehouse cost per MSF | 84.46 | 71.29 | 63.3 | 71.54 | Accounts 6110 to 6230 plus 6530, over MSF shipped. Agency labor is not in here. |
| Grove City | Net freight per MSF | 185.71 | 175.55 | 164.99 | 174.05 | 6710 and 6735 less freight billed to customers, over MSF delivered (no will call) |
| Grove City | Claims, \$ credited | 14299.5 | 8683.62 | 6700.31 | 29683.5 | Credits approved on claims received in the month |
| Concord | On-time delivery % | 79.9 | 85.6 | 79.6 | 81.5 | Orders delivered or picked up by the first date promised, no matter who moved it. Every order with a delivery date counts, will call and samples too. |
| Concord | Complete orders % | 87.6 | 90.6 | 88.2 | 88.7 | Orders shipped in the month where every line went in full the first time, samples included. Any cancelled line fails the order. |
| Concord | Inventory accuracy % | 98.8 | 98.3 | 98.3 | 99.3 | 100% less the net dollar variance on counts, over system dollars counted |
| Concord | Total DC cost per MSF | 209.97 | 235.74 | 186.69 | 208.42 | All 61xx to 65xx accounts plus corporate allocation, over MSF shipped |
| Concord | Freight per MSF | 268.79 | 273.52 | 273.69 | 272.02 | 67xx before customer billing, transfers included, over MSF shipped |
| Concord | Claims per 100 orders | 3.09 | 4.97 | 2.86 | 3.55 | Every claim logged, whatever its status, over orders shipped |
