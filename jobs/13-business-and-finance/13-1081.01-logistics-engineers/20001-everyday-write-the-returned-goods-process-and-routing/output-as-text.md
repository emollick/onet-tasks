# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LOG-PR-021\_RevA\_Returned\_Goods.docx

[Open the file](output/LOG-PR-021_RevA_Returned_Goods.docx) · Word document, 557 KB

| **Document no.** | **Revision** | **Effective date** | **Owner**                 |
|------------------|--------------|--------------------|---------------------------|
| LOG-PR-021       | A            | January 4, 2027    | Returns Center Supervisor |

| **Approval**              | **Name**       | **Signature** | **Date** |
|---------------------------|----------------|---------------|----------|
| Director of Logistics     | Rebecca Ortega |               |          |
| Returns Center Supervisor | Edward Ramos   |               |          |
| EHS Manager               | Clyde Welch    |               |          |

#### 1. Purpose and scope

This process moves every returned unit from the branch counter to its last stop: back on the shelf, back to the vendor, or out to an approved outlet. It starts when the customer hands the unit over. It ends when the credit or sale is matched and the RMA is closed. It covers all 24 branches, the transfer trucks, the Halethorpe returns center and Vendor Credits. It does not cover customer refunds and deposits.

Three things change on January 4:

- **Branches stop asking vendors for RGAs.** Vendor Credits gets the RGA after the unit is triaged, so the receipt clock no longer runs while a unit sits in a cage.

- **Returns go on every truck.** Nobody waits for the cage to fill.

- **Every outlet has pickup dates.** They are on the Calendar sheet of LOG-PR-021_RevA_Returns_Workbook.xlsx, called "the workbook" below.

Goods already in a cage or at Halethorpe on January 4 join at the step they have reached. A **business day** is Monday to Friday, except holidays. A **day** is a calendar day. The **return date** is the day the customer hands the unit over.

#### 2. Responsibilities

| **Role**                      | **Responsible for**                                                                              |
|-------------------------------|--------------------------------------------------------------------------------------------------|
| **Branch counter**            | Opens the RMA, tags the unit, writes the first condition code, checks regulated items.           |
| **Branch warehouse**          | Shelves or bins what stays at the branch. Preps and stages the rest for the next truck.          |
| **Certified technician**      | Recovers refrigerant at the branch before a failed condensing unit is loaded.                    |
| **Transfer driver**           | Loads staged returns on every run. Keeps to 14 cylinders.                                        |
| **Returns technician**        | Unloads, triages, photographs, sets the final code, sends claim sheets, packs vendor loads.      |
| **Returns Center Supervisor** | Edward Ramos. Owns this process, the floor, the hold release list and the pickup calendar.       |
| **Vendor Credits**            | Alejandra Martinez. Files claims, gets RGAs, enters hold and must-arrive dates, matches credits. |
| **EHS Manager**               | Clyde Welch. Decides on anything damaged, spilled, swollen, unmarked or out of test.             |

#### 3. Process flow

(picture: Flow diagram by role: branch counter, branch warehouse, transfer driver, returns technician, returns center supervisor, vendor credits. Seventeen numbered steps, same numbers as section 4.)

#### 4. Procedure

**At the branch and on the truck**

[TABLE]

**At Halethorpe**

[TABLE]

**How the limits meet the vendor clocks.** The claim clock runs from the return date until we file. The receipt clock runs from the RGA until the goods reach the vendor's dock. The worst case to file is **22 days**, from the Shore route (R6) with one truck missed and a holiday. The tightest claim clock is 30. The receipt figures below assume the RGA just missed a pickup, with holidays against us. Stock returns and cores have no claim clock.

| **Vendor**      | **File within** | **Worst case filed** | **Receive within** | **Worst case received** |
|-----------------|-----------------|----------------------|--------------------|-------------------------|
| **Ashgrove**    | 45 days         | 22                   | 60 days            | 36                      |
| **Kestrel**     | 30 days         | 22                   | 30 days            | 25                      |
| **Norden**      | 30 days         | 22                   | 30 days            | 21                      |
| **Marlow**      | 45 days         | 22                   | 45 days            | 36                      |
| **Linden**      | 30 days         | 22                   | 30 days            | 28                      |
| **Bellweather** | 60 days         | 22                   | 45 days            | 36                      |
| **Halyard**     | 30 days         | 22                   | 30 days            | 29                      |

**Truck days and the claim clock, by route.** Days from the return date to a filed claim, worst case. Every branch is inside 30 days even when one truck is missed.

| **Route** | **Branches**                                         | **Truck days** | **Next truck** | **One truck missed** |
|-----------|------------------------------------------------------|----------------|----------------|----------------------|
| **R1**    | Dundalk, Towson, Catonsville, Glen Burnie, Columbia  | Mon, Wed, Fri  | 12             | 14                   |
| **R2**    | Bel Air, Aberdeen, York, Westminster                 | Tue, Thu       | 13             | 18                   |
| **R3**    | Frederick, Hagerstown, Martinsburg, Chambersburg     | Tue, Fri       | 13             | 18                   |
| **R4**    | Annapolis, Waldorf, Upper Marlboro, Prince Frederick | Mon, Thu       | 13             | 16                   |
| **R5**    | Gaithersburg, Beltsville, Rockville, Alexandria      | Mon, Wed, Fri  | 12             | 14                   |
| **R6**    | Easton, Salisbury, Dover                             | Wed            | 15             | 22                   |

#### 5. Disposition rules

Find the class, go across to the condition, and use that routing code. The full table, with the dollars, the next best route and the prep for each line, is the **Routing** sheet of **LOG-PR-021_RevA_Returns_Workbook.xlsx**. A dash means none came back last year. Ask the supervisor.

| **Class**    | **Item**                 | **N1 sealed, stock** | **N2 sealed, special** | **OB opened, unused** | **WD failed, warranty** | **NW failed, no warranty** | **CR core, cylinder** |
|--------------|--------------------------|----------------------|------------------------|-----------------------|-------------------------|----------------------------|-----------------------|
| **CMP-SC**   | Scroll compressor        | SHELF                | V-ASH                  | SCRAP                 | HOLD                    | SCRAP                      | \-                    |
| **CMP-RC**   | Reciprocating compressor | SHELF                | V-ASH                  | \-                    | HOLD                    | SCRAP                      | \-                    |
| **CMP-SH**   | Semi-hermetic compressor | DCSTK                | V-ASH                  | \-                    | V-ASH                   | ALDER                      | V-CORE                |
| **EQP-CU**   | Condensing unit          | DCSTK                | V-KES                  | SEVERN                | V-KESC                  | SCRAP                      | \-                    |
| **EQP-FN**   | Gas furnace              | DCSTK                | V-KES                  | SEVERN                | HOLD                    | SCRAP                      | \-                    |
| **EQP-AH**   | Air handler              | DCSTK                | V-KES                  | SEVERN                | HOLD                    | SCRAP                      | \-                    |
| **COL-EV**   | Evaporator coil          | DCSTK                | V-NOR                  | SCRAP                 | V-NOR                   | SCRAP                      | \-                    |
| **MTR-EC**   | ECM motor                | SHELF                | V-MAR                  | BSTK                  | V-MAR                   | ALDER                      | \-                    |
| **MTR-PS**   | PSC motor                | SHELF                | V-MAR                  | BSTK                  | SCRAP \*                | SCRAP                      | \-                    |
| **CAP-RN**   | Run capacitor            | SHELF                | \-                     | \-                    | DUMP                    | DUMP                       | \-                    |
| **CTL-BD**   | Control board            | SHELF                | V-LIN                  | SEVERN                | V-LIN                   | EWASTE                     | \-                    |
| **CTL-TS**   | Thermostat, electronic   | SHELF                | \-                     | SEVERN                | EWASTE \*               | EWASTE                     | \-                    |
| **CTL-VL**   | Gas valve                | SHELF                | V-LIN                  | SCRAP                 | V-LIN                   | SCRAP                      | \-                    |
| **CTL-HG**   | Thermostat, mercury      | \-                   | \-                     | \-                    | \-                      | MERC                       | \-                    |
| **PMP-CR**   | Circulator pump          | SHELF                | V-BEL                  | V-BEL                 | V-BEL                   | SCRAP                      | \-                    |
| **PMP-CD**   | Condensate pump          | SHELF                | \-                     | V-BEL                 | SCRAP \*                | DUMP                       | \-                    |
| **TLS-VP**   | Vacuum pump              | SHELF                | \-                     | BSTK                  | V-HAL                   | SCRAP                      | \-                    |
| **TLS-LI**   | Cordless tool, lithium   | SHELF                | \-                     | SEVERN                | LITH \*                 | LITH                       | \-                    |
| **REF, all** | Recovery cylinder        | \-                   | \-                     | \-                    | \-                      | \-                         | CYL                   |

\* Photo claim first, then the code shown. No hold. HOLD is also a photo claim, and the unit stays 14 days after filing.

**What the codes mean.** SHELF: branch shelf. DUMP: branch dumpster. DCSTK: DC stock. BSTK: bench test, then B-stock at the DC outlet counter. HOLD: 14-day audit hold, then Fells. The other codes are in section 6.

**When a unit is not what the table expects:**

- Semi-hermetic core that cannot be rebuilt: ALDER. Cracked casting: SCRAP.

- Fails the bench test: ECM motor to ALDER, any other to SCRAP.

- Sealed coil that has lost its nitrogen: treat as OB.

- Opened condensing unit: if the service valves were never opened the charge stays in. If they were, recover it at the branch first (step 4).

- PSC motor that cost more than \$100, under warranty: ask Vendor Credits before it is scrapped.

- Cordless tool waiting for Severn: if the next Severn date is past its 60 days, move it to LITH.

- Cylinder of R-454B or R-32: write the real gas on the tag. Penrose quotes no price for it, so it goes at the mixed rate.

- Gas valves not going back to Linden are disabled and scrapped. They are never resold.

Nobody swaps a route at the bench. If a route looks wrong, tell the supervisor, who takes it to the Director of Logistics.

#### 6. Outbound schedule

Dates for January 4 to April 2 are on the Calendar sheet of the workbook. After that, keep the interval below.

[TABLE]

**Why summer is different.** On the standard schedule July would need 92 floor positions and we have 72. It would also put 101 cylinders in a cage that holds 90. The summer schedule brings July down to 68 and 68. Call Penrose early any time the cage reaches 70.

Catoctin takes every vendor due that Tuesday on one stop, Door 14, 1 to 4 pm. Avoid a Linden or Halyard date on the Tuesday after a Monday holiday.

#### 7. Regulated and restricted items

These rules come from EHS-B-031. The steps in section 4 already include them. Clyde Welch decides anything not covered.

| **Item**                                 | **Handling and storage**                                                                                                | **Transport**                                                                                            | **Paperwork**                                             |
|------------------------------------------|-------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------|-----------------------------------------------------------|
| **Refrigerant in units and compressors** | Never vent. A certified technician recovers it at the branch. Sealed, unused units keep their charge.                   | Failed condensing units and compressors ride evacuated. Compressors upright, both ports plugged, oil in. | RMA tag: gas, pounds, date, technician                    |
| **Recovery cylinders**                   | Never past 80% full. Damaged or test date over 5 years: quarantine, call Clyde. Outdoor cage at Halethorpe, 90 at most. | **14 per truck.** Upright, secured, valve capped. This keeps the load under 1,001 lb at 68 lb each.      | Tag: gas, net weight, date. Shipping paper in the cab     |
| **Mercury thermostats**                  | Universal waste. Whole, bulb in the housing, closed container. Broken bulb: clear the area, call Clyde.                 | In the closed container. Leaves Halethorpe twice a year or when full, always within one year.            | Label and first-in date on the container. Shipment record |
| **Lithium-ion packs**                    | Terminals taped. Eastport drum, away from the gaylords. 60 days at most.                                                | Swollen, hot, leaking or crushed: never on a truck or in the drum. Outside on concrete, call Clyde.      | First-in date on the pack and drum. Recycling certificate |
| **Run capacitors**                       | Branch dumpster only if marked "No PCBs". Otherwise set aside for Clyde.                                                | Failed ones do not ride.                                                                                 | None                                                      |
| **Gas valves**                           | Disabled before scrap. Never resold.                                                                                    | With other returns.                                                                                      | Fells weight ticket                                       |
| **Vacuum pump oil**                      | Drain at the branch into the used oil drum.                                                                             | Pump rides drained.                                                                                      | None                                                      |
| **Units of 100 lb or more**              | Lift table or forklift only.                                                                                            | Loaded with the branch forklift or pallet jack.                                                          | None                                                      |
| **Branch dumpster**                      | Only "No PCBs" capacitors and drained, plastic-body condensate pumps with the cord cut.                                 | \-                                                                                                       | None                                                      |

#### 8. Records

| **Record**                                                  | **Who keeps it**          | **How long** |
|-------------------------------------------------------------|---------------------------|--------------|
| Refrigerant recovery entry on the RMA tag, reclaim receipts | Returns Center Supervisor | 3 years      |
| Universal waste shipments, mercury and batteries            | Returns Center Supervisor | 3 years      |
| Recycling certificates, scrap weight tickets                | Returns Center Supervisor | 3 years      |
| Shipping papers for cylinders                               | Returns Center Supervisor | 2 years      |
| Severn manifests, vendor bills of lading                    | Returns Center Supervisor | 3 years      |
| Claim sheets, plate photos, RGAs, denials                   | Vendor Credits            | 3 years      |

#### 9. Revision history

| **Rev** | **Date**        | **Change**  |
|---------|-----------------|-------------|
| A       | January 4, 2027 | First issue |

## LOG-PR-021\_RevA\_Returns\_Workbook.xlsx

[Open the file](output/LOG-PR-021_RevA_Returns_Workbook.xlsx) · Excel workbook, 1.9 MB

**Sheet: Start here**

| LOG-PR-021 Rev A: returns routing, pickup calendar and capacity check |   |   |
|---|---|---|
| Dorsey &amp; Locke Supply Co. Effective Monday, January 4, 2027. Goes with LOG-PR-021\_RevA\_Returned\_Goods.docx. |   |   |
| Result |   | Where |
| Recovered a year on the new routing, N1 left out | 2,183,795.29 | Routing |
| Same units on the next best route (zero where there is none) | 528925 | Routing |
| Units a year behind that | 13674 | Routing |
| N1 restock at full cost, less DC handling | 510964 | Routing |
| N1 units a year | 2797 | Routing |
| Worst case, return date to claim filed (tightest clock is 30) | 22 | Clock check |
| Fewest days to spare on any receipt clock, January to April | 5 | Clock check |
| Floor positions, average week, of 72 | 68 | Capacity |
| Floor positions, July, if the standard schedule stayed | 92 | Capacity |
| Floor positions, July, on the summer schedule | 68 | Capacity |
| Technician hours, average week, of 85 | 50.7446 | Capacity |
| Technician hours, July | 70.621 | Capacity |
| Sheets |   |   |
| Routing | Where each class and condition goes. Use this one at the bench. |   |
| Calendar / Calendar wall | Pickups January 4 to April 2 by date and outlet. The wall version prints on one page. |   |
| Capacity / Floor by month | Floor, cage, technician hours and truck space, average week and July. Why the schedule changes in summer. |   |
| Clock check / Clock grid | Both vendor clocks, worst case, for every route and every return date in 2027. |   |
| Options | All routes considered for each line, with the arithmetic and what rules a route out. Column N switches a route on or off. |   |
| Freight check | Whether paying for part pallets changes any route. |   |
| Rates, Plan | Inputs. Blue on cream can be changed, everything else is a formula. |   |
| Weeks, Log | Last year's RMA log with the routing looked up for each line. |   |
| Assumptions to know about |   |   |
| Opened vacuum pumps (TLS-VP OB) are read as pumps that can be bench tested, so they go to B-stock. If the bench cannot test them, set that row on Options to N and they go to the Severn lot. |   |   |
| Route values use the class average cost. Marlow states no term for PSC motors over \$100. The class averages \$96, so some items will be over. The process has the crew ask Vendor Credits first. |   |   |
| OPEN lines count, because the goods are in hand. VOID lines do not. |   |   |
| Holidays are assumed. Change them on Plan and every date check follows. |   |   |
| Ashgrove core credit assumes 8 or more per shipment. The free freight is counted for core pallets only. |   |   |
| Cylinder prices are for R-410A, R-22 and mixed. Penrose gives no price for R-454B or R-32, so those go as mixed for now. |   |   |
| Goods already in the building on January 4 are not in the log by location, so first loads may run heavier than the calendar shows. |   |   |

**Sheet: Routing**

|   | Routing table: where every class and condition goes |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|   | One line for every class and condition on the RMA log, last year's units (Nov 2025 to Oct 2026, voids out). Net is per unit, after freight, fees and our labor. Arithmetic is on the Options sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | A. Everything except N1 restock |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Key | Class | Description | Cond | Code | Where it goes | Net per unit | Next best permitted route | Next best nets | We gain per unit | Hold, prep and limits | Units last year | Dollars last year | Dollars at next best | Rides to Halethorpe | Claim sheet |
| CMP-SC\|N2 | CMP-SC | Scroll compressor, hermetic, 1.5-5 ton | N2 | V-ASH | Return to Ashgrove Compressor | 321.633 | Severn liquidation lot | 99.15 | 222.483 | Keep sealed. Upright, ports plugged, strapped. RGA before it ships. | 60 | 19298 | 5949 | Yes | RGA |
| CMP-SC\|OB | CMP-SC | Scroll compressor, hermetic, 1.5-5 ton | OB | SCRAP | Fells scrap | 10.98 | None. No other permitted route | n/a | n/a | Ports plugged, upright, oil in. Straight to the scrap lane, no hold. | 45 | 494.1 | 0 | Yes | No |
| CMP-SC\|WD | CMP-SC | Scroll compressor, hermetic, 1.5-5 ton | WD | HOLD | Claim on photo, hold 14 days, then Fells scrap | 419.68 | Fells scrap | 10.98 | 408.7 | Evacuated, both ports plugged, oil in, upright. Do not return. Hold until 14 days after filing, then scrap. | 980 | 411286 | 10760.4 | Yes | Claim on photo |
| CMP-SC\|NW | CMP-SC | Scroll compressor, hermetic, 1.5-5 ton | NW | SCRAP | Fells scrap | 10.98 | None. No other permitted route | n/a | n/a | Evacuated, ports plugged, oil in, upright. No hold. | 420 | 4611.6 | 0 | Yes | No |
| CMP-RC\|N2 | CMP-RC | Reciprocating compressor, hermetic, under 3 ton | N2 | V-ASH | Return to Ashgrove Compressor | 161.4 | Severn liquidation lot | 50.65 | 110.75 | Keep sealed. Upright, ports plugged, strapped. RGA before it ships. | 25 | 4035 | 1266.25 | Yes | RGA |
| CMP-RC\|WD | CMP-RC | Reciprocating compressor, hermetic, under 3 ton | WD | HOLD | Claim on photo, hold 14 days, then Fells scrap | 222.32 | Fells scrap | 7.62 | 214.7 | Evacuated, both ports plugged, oil in, upright. Do not return. Hold until 14 days after filing, then scrap. | 260 | 57803.2 | 1981.2 | Yes | Claim on photo |
| CMP-RC\|NW | CMP-RC | Reciprocating compressor, hermetic, under 3 ton | NW | SCRAP | Fells scrap | 7.62 | None. No other permitted route | n/a | n/a | Evacuated, ports plugged, oil in, upright. No hold. | 180 | 1371.6 | 0 | Yes | No |
| CMP-SH\|N2 | CMP-SH | Semi-hermetic compressor, 5-20 HP | N2 | V-ASH | Return to Ashgrove Compressor | 1901.4 | Severn liquidation lot | 581.45 | 1319.95 | Keep sealed. Upright, ports plugged, strapped. RGA before it ships. | 14 | 26619.6 | 8140.3 | Yes | RGA |
| CMP-SH\|WD | CMP-SH | Semi-hermetic compressor, 5-20 HP | WD | V-ASH | Return to Ashgrove Compressor | 2253.9 | Alder Ridge core sale | 303.4 | 1950.5 | Ports plugged, oil in, upright, strapped. Ashgrove refuses open ports. RGA before it ships. | 62 | 139742 | 18810.8 | Yes | Claim, RGA |
| CMP-SH\|NW | CMP-SH | Semi-hermetic compressor, 5-20 HP | NW | ALDER | Alder Ridge core sale | 303.4 | Fells scrap | 59.6 | 243.8 | Ports plugged. Cracked casting: Alder Ridge will not take it, send to SCRAP. | 88 | 26699.2 | 5244.8 | Yes | No |
| CMP-SH\|CR | CMP-SH | Semi-hermetic compressor, 5-20 HP | CR | V-CORE | Ashgrove core return, 8 or more per shipment | 412.9 | Alder Ridge core sale | 303.4 | 109.5 | Must be rebuildable. Wait for 8 cores, then ask for the RGA. Not rebuildable: ALDER. Cracked casting: SCRAP. | 128 | 52851.2 | 38835.2 | Yes | RGA |
| EQP-CU\|N2 | EQP-CU | Split-system condensing unit, 1.5-5 ton | N2 | V-KES | Return to Kestrel Climate | 1080.9 | Severn liquidation lot | 585.95 | 494.95 | Keep sealed, factory charge stays in. RGA before it ships. | 52 | 56206.8 | 30469.4 | Yes | RGA |
| EQP-CU\|OB | EQP-CU | Split-system condensing unit, 1.5-5 ton | OB | SEVERN | Severn liquidation lot | 437.95 | Fells scrap | 24.1 | 413.85 | Unused and complete. Service valves never opened: charge stays in. Opened: recover at the branch first. Lots of 6 pallets or more. | 38 | 16642.1 | 915.8 | Yes | No |
| EQP-CU\|WD | EQP-CU | Split-system condensing unit, 1.5-5 ton | WD | V-KESC | Return to Kestrel Climate, freight collect | 1467.9 | Fells scrap | 24.1 | 1443.8 | Recover the charge at the branch, write it on the tag. Ship freight collect, on its own pallets. RGA before it ships. | 190 | 278901 | 4579 | Yes | Claim, RGA |
| EQP-CU\|NW | EQP-CU | Split-system condensing unit, 1.5-5 ton | NW | SCRAP | Fells scrap | 24.1 | None. No other permitted route | n/a | n/a | Recover the charge at the branch. Pull the capacitor and any board, cut the cord. No hold. | 60 | 1446 | 0 | Yes | No |
| EQP-FN\|N2 | EQP-FN | Gas furnace, 40-120 MBH | N2 | V-KES | Return to Kestrel Climate | 639.233 | Severn liquidation lot | 349.95 | 289.283 | Keep sealed. RGA before it ships. | 36 | 23012.4 | 12598.2 | Yes | RGA |
| EQP-FN\|OB | EQP-FN | Gas furnace, 40-120 MBH | OB | SEVERN | Severn liquidation lot | 260.95 | Fells scrap | 6.1 | 254.85 | Keep it complete, valve and board in place. Lots of 6 pallets or more. | 30 | 7828.5 | 183 | Yes | No |
| EQP-FN\|WD | EQP-FN | Gas furnace, 40-120 MBH | WD | HOLD | Claim on photo, hold 14 days, then Fells scrap | 892.8 | Fells scrap | 6.1 | 886.7 | Do not return. Hold until 14 days after filing. Then pull capacitors and boards, disable any gas valve, scrap. | 120 | 107136 | 732 | Yes | Claim on photo |
| EQP-FN\|NW | EQP-FN | Gas furnace, 40-120 MBH | NW | SCRAP | Fells scrap | 6.1 | None. No other permitted route | n/a | n/a | Pull capacitors and boards, disable any gas valve, cut cords. No hold. | 34 | 207.4 | 0 | Yes | No |
| EQP-AH\|N2 | EQP-AH | Air handler, 1.5-5 ton | N2 | V-KES | Return to Kestrel Climate | 535.233 | Severn liquidation lot | 297.95 | 237.283 | Keep sealed. RGA before it ships. | 26 | 13916.1 | 7746.7 | Yes | RGA |
| EQP-AH\|OB | EQP-AH | Air handler, 1.5-5 ton | OB | SEVERN | Severn liquidation lot | 221.95 | Fells scrap | 4.1 | 217.85 | Keep it complete, valve and board in place. Lots of 6 pallets or more. | 22 | 4882.9 | 90.2 | Yes | No |
| EQP-AH\|WD | EQP-AH | Air handler, 1.5-5 ton | WD | HOLD | Claim on photo, hold 14 days, then Fells scrap | 760.8 | Fells scrap | 4.1 | 756.7 | Do not return. Hold until 14 days after filing. Then pull capacitors and boards, disable any gas valve, scrap. | 84 | 63907.2 | 344.4 | Yes | Claim on photo |
| EQP-AH\|NW | EQP-AH | Air handler, 1.5-5 ton | NW | SCRAP | Fells scrap | 4.1 | None. No other permitted route | n/a | n/a | Pull capacitors and boards, disable any gas valve, cut cords. No hold. | 28 | 114.8 | 0 | Yes | No |
| COL-EV\|N2 | COL-EV | Evaporator coil, cased and uncased | N2 | V-NOR | Return to Norden Coil | 252.017 | Severn liquidation lot | 87.4 | 164.617 | Nitrogen charge must still be in. If it is released, treat as OB. RGA before it ships. | 40 | 10080.7 | 3496 | Yes | RGA |
| COL-EV\|OB | COL-EV | Evaporator coil, cased and uncased | OB | SCRAP | Fells scrap | 61.8 | Severn liquidation lot | 50.9 | 10.9 | Scrap nets more than the Severn lot. No hold. | 46 | 2842.8 | 2341.4 | Yes | No |
| COL-EV\|WD | COL-EV | Evaporator coil, cased and uncased | WD | V-NOR | Return to Norden Coil | 343.267 | Claim on photo, then Fells scrap | 241 | 102.267 | Plug the stubs, keep it clean for leak analysis. RGA before it ships. | 520 | 178499 | 125320 | Yes | Claim, RGA |
| COL-EV\|NW | COL-EV | Evaporator coil, cased and uncased | NW | SCRAP | Fells scrap | 61.8 | None. No other permitted route | n/a | n/a | No hold. | 96 | 5932.8 | 0 | Yes | No |
| MTR-EC\|N2 | MTR-EC | ECM blower motor with module | N2 | V-MAR | Return to Marlow Motor Works | 228.008 | Severn liquidation lot | 63.15 | 164.858 | Keep sealed. RGA before it ships. | 60 | 13680.5 | 3789 | Yes | RGA |
| MTR-EC\|OB | MTR-EC | ECM blower motor with module | OB | BSTK | Bench test, B-stock at DC outlet counter | 123 | Severn liquidation lot | 36.35 | 86.65 | Bench test within 5 business days. Fails the bench: ALDER. | 190 | 23370 | 6906.5 | Yes | No |
| MTR-EC\|WD | MTR-EC | ECM blower motor with module | WD | V-MAR | Return to Marlow Motor Works | 228.008 | Claim on photo, then Alder Ridge core sale | 215.3 | 12.7083 | Return motor and module together. RGA before it ships. | 860 | 196087 | 185158 | Yes | Claim, RGA |
| MTR-EC\|NW | MTR-EC | ECM blower motor with module | NW | ALDER | Alder Ridge core sale | 17.6 | Fells scrap | 0.62 | 16.98 | Plug, tag and stage as a core. Keep it out of the Fells gaylords. | 340 | 5984 | 210.8 | Yes | No |
| MTR-PS\|N2 | MTR-PS | PSC motor, condenser fan and blower | N2 | V-MAR | Return to Marlow Motor Works | 73.2083 | Severn liquidation lot | 20.15 | 53.0583 | Keep sealed. RGA before it ships. | 40 | 2928.33 | 806 | Yes | RGA |
| MTR-PS\|OB | MTR-PS | PSC motor, condenser fan and blower | OB | BSTK | Bench test, B-stock at DC outlet counter | 37 | Severn liquidation lot | 10.55 | 26.45 | Bench test within 5 business days. Fails the bench: SCRAP. | 230 | 8510 | 2426.5 | Yes | No |
| MTR-PS\|WD | MTR-PS | PSC motor, condenser fan and blower | WD | SCRAP | Claim on photo, then Fells scrap | 84.28 | Fells scrap | 1.18 | 83.1 | Claim on photo, no hold. Motor that cost over \$100: ask Vendor Credits before it is scrapped. | 620 | 52253.6 | 731.6 | Yes | Claim on photo |
| MTR-PS\|NW | MTR-PS | PSC motor, condenser fan and blower | NW | SCRAP | Fells scrap | 1.18 | None. No other permitted route | n/a | n/a | Cut the leads. No hold. | 410 | 483.8 | 0 | Yes | No |
| CAP-RN\|WD | CAP-RN | Run capacitor, single and dual | WD | DUMP | Branch dumpster | 0 | None. No other permitted route | n/a | n/a | Only if marked "No PCBs". No mark: set aside for Clyde. Do not send. | 540 | 0 | 0 | No | No |
| CAP-RN\|NW | CAP-RN | Run capacitor, single and dual | NW | DUMP | Branch dumpster | 0 | None. No other permitted route | n/a | n/a | Only if marked "No PCBs". No mark: set aside for Clyde. Do not send. | 390 | 0 | 0 | No | No |
| CTL-BD\|N2 | CTL-BD | Control board, furnace and heat pump | N2 | V-LIN | Return to Linden Controls | 88.9417 | Severn liquidation lot | 31.65 | 57.2917 | Keep sealed, antistatic bag. RGA before it ships. | 110 | 9783.58 | 3481.5 | Yes | RGA |
| CTL-BD\|OB | CTL-BD | Control board, furnace and heat pump | OB | SEVERN | Severn liquidation lot | 17.45 | Brightwater e-waste | -1.68 | 19.13 | Antistatic bag. Lots of 6 pallets or more. | 380 | 6631 | -638.4 | Yes | No |
| CTL-BD\|WD | CTL-BD | Control board, furnace and heat pump | WD | V-LIN | Return to Linden Controls | 131.542 | Brightwater e-waste | -1.68 | 133.222 | Antistatic bag. RGA before it ships. | 940 | 123649 | -1579.2 | Yes | Claim, RGA |
| CTL-BD\|NW | CTL-BD | Control board, furnace and heat pump | NW | EWASTE | Brightwater e-waste | -1.68 | None. No other permitted route | n/a | n/a | No batteries, no mercury in the lot. Never in a dumpster. | 360 | -604.8 | 0 | Yes | No |
| CTL-TS\|OB | CTL-TS | Thermostat, electronic, line-powered (no battery) | OB | SEVERN | Severn liquidation lot | 15.35 | Brightwater e-waste | -3.03 | 18.38 | Keep complete in the box. Lots of 6 pallets or more. | 240 | 3684 | -727.2 | Yes | No |
| CTL-TS\|WD | CTL-TS | Thermostat, electronic, line-powered (no battery) | WD | EWASTE | Claim on photo, then Brightwater e-waste | 121.67 | Brightwater e-waste | -3.03 | 124.7 | Do not return. Claim on photo, no hold. No batteries, no mercury in the lot. | 430 | 52318.1 | -1302.9 | Yes | Claim on photo |
| CTL-TS\|NW | CTL-TS | Thermostat, electronic, line-powered (no battery) | NW | EWASTE | Brightwater e-waste | -3.03 | None. No other permitted route | n/a | n/a | No batteries, no mercury in the lot. Never in a dumpster. | 150 | -454.5 | 0 | Yes | No |
| CTL-VL\|N2 | CTL-VL | Gas valve | N2 | V-LIN | Return to Linden Controls | 71.8625 | Fells scrap | -1.725 | 73.5875 | Keep sealed. RGA before it ships. | 40 | 2874.5 | -69 | Yes | RGA |
| CTL-VL\|OB | CTL-VL | Gas valve | OB | SCRAP | Fells scrap | -1.725 | None. No other permitted route | n/a | n/a | Disable the valve before it goes in the gaylord. Never resold. | 70 | -120.75 | 0 | Yes | No |
| CTL-VL\|WD | CTL-VL | Gas valve | WD | V-LIN | Return to Linden Controls | 107.263 | Fells scrap | -1.725 | 108.987 | RGA before it ships. | 290 | 31106.1 | -500.25 | Yes | Claim, RGA |
| CTL-VL\|NW | CTL-VL | Gas valve | NW | SCRAP | Fells scrap | -1.725 | None. No other permitted route | n/a | n/a | Disable the valve before it goes in the gaylord. Never resold. | 110 | -189.75 | 0 | Yes | No |
| CTL-HG\|NW | CTL-HG | Mercury-bulb thermostat, contractor take-back | NW | MERC | Mercury take-back container, mailed | -3.3 | None. No other permitted route | n/a | n/a | Whole, bulb in the housing, closed labeled container with its start date. Ships twice a year or when full. | 620 | -2046 | 0 | Yes | No |
| PMP-CR\|N2 | PMP-CR | Hydronic circulator pump | N2 | V-BEL | Return to Bellweather Pump | 118.817 | Severn liquidation lot | 37.15 | 81.6667 | Keep sealed. RGA before it ships. | 24 | 2851.6 | 891.6 | Yes | RGA |
| PMP-CR\|OB | PMP-CR | Hydronic circulator pump | OB | V-BEL | Return to Bellweather Pump | 94.2167 | Bench test, B-stock at DC outlet counter | 71 | 23.2167 | Must be complete. RGA before it ships. | 48 | 4522.4 | 3408 | Yes | RGA |
| PMP-CR\|WD | PMP-CR | Hydronic circulator pump | WD | V-BEL | Return to Bellweather Pump | 151.617 | Claim on photo, then Fells scrap | 144.08 | 7.5367 | Drained. RGA before it ships. | 230 | 34871.8 | 33138.4 | Yes | Claim, RGA |
| PMP-CR\|NW | PMP-CR | Hydronic circulator pump | NW | SCRAP | Fells scrap | -0.22 | None. No other permitted route | n/a | n/a | Drained, cord cut. No hold. | 120 | -26.4 | 0 | Yes | No |
| PMP-CD\|OB | PMP-CD | Condensate pump, plastic body | OB | V-BEL | Return to Bellweather Pump | 17.1479 | Bench test, B-stock at DC outlet counter | 11 | 6.1479 | Must be complete. RGA before it ships. | 64 | 1097.47 | 704 | Yes | RGA |
| PMP-CD\|WD | PMP-CD | Condensate pump, plastic body | WD | SCRAP | Claim on photo, then Fells scrap | 34.4 | Return to Bellweather Pump | 32.5479 | 1.8521 | Drained. Claim on photo, then cut the cord. No hold. Photo is taken at Halethorpe, so it must ride. | 380 | 13072 | 12368.2 | Yes | Claim on photo |
| PMP-CD\|NW | PMP-CD | Condensate pump, plastic body | NW | DUMP | Branch dumpster | 0 | Fells scrap | -1.9 | 1.9 | Drained, cord cut. Do not send. | 210 | 0 | -399 | No | No |

… (32 more rows and more columns in the original file)

**Sheet: Calendar**

| Outbound pickup calendar, January 4 to April 2, 2027 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Door 14, 1 to 4 pm. Catoctin takes all its vendors on one Tuesday stop. Expected loads are last year's returns for the same weeks, moved forward 364 days. They are a guide, not a forecast. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Outlet | Carrier | What goes | Book by | Cut-off, staged by noon | Minimum load | Takes goods ready since | Expected units | Expected pallets | Expected lb | Meets the minimum? | Pickups at Door 14 that day | Note |
| 2027-01-05 | Ashgrove Compressor | Catoctin | Semi-hermetic claims, stock returns. Cores only when 8 have RGAs | 2026-12-31 | 2027-01-04 | None. 8 cores for free core freight | 2026-12-08 | 16 | 8 | 4202 | No minimum | 1 | Changeover load: anything with an RGA already running. Skip a vendor with nothing to ship |
| 2027-01-05 | Kestrel Climate | Catoctin | Condensing unit claims (collect) and stock returns (prepaid), separate pallets | 2026-12-31 | 2027-01-04 | None | 2026-12-22 | 17 | 8 | 2855 | No minimum | 1 | Changeover load: anything with an RGA already running. Skip a vendor with nothing to ship |
| 2027-01-05 | Norden Coil | Catoctin | Coil claims, stock returns | 2026-12-31 | 2027-01-04 | None | 2026-12-22 | 10 | 1 | 420 | No minimum | 1 | Changeover load: anything with an RGA already running. Skip a vendor with nothing to ship |
| 2027-01-05 | Marlow Motor Works | Catoctin | ECM claims, motor stock returns | 2026-12-31 | 2027-01-04 | None | 2026-12-08 | 53 | 2 | 746 | No minimum | 1 | Changeover load: anything with an RGA already running. Skip a vendor with nothing to ship |
| 2027-01-05 | Linden Controls | Catoctin | Board and valve claims, stock returns | 2026-12-31 | 2027-01-04 | None | 2026-12-15 | 62 | 1 | 120.4 | No minimum | 1 | Changeover load: anything with an RGA already running. Skip a vendor with nothing to ship |
| 2027-01-05 | Bellweather Pump | Catoctin | Circulator claims, opened and sealed pumps | 2026-12-31 | 2027-01-04 | None | 2026-12-08 | 47 | 1 | 505 | No minimum | 1 | Changeover load: anything with an RGA already running. Skip a vendor with nothing to ship |
| 2027-01-05 | Halyard Tool | Catoctin | Vacuum pump claims, oil drained | 2026-12-31 | 2027-01-04 | None | 2026-12-15 | 5 | 1 | 130 | No minimum | 1 | Changeover load: anything with an RGA already running. Skip a vendor with nothing to ship |
| 2027-01-07 | Fells Metals | Outlet truck | Scrap lane plus units released from HOLD | 2027-01-05 | 2027-01-06 | 2,000 lb | 2026-12-31 | 58 | 7 | 3099.5 | Yes | 1 |   |
| 2027-01-12 | Kestrel Climate | Catoctin | Condensing unit claims (collect) and stock returns (prepaid), separate pallets | 2027-01-08 | 2027-01-11 | None | 2027-01-05 | 3 | 2 | 450 | No minimum | 1 |   |
| 2027-01-12 | Norden Coil | Catoctin | Coil claims, stock returns | 2027-01-08 | 2027-01-11 | None | 2027-01-05 | 3 | 1 | 126 | No minimum | 1 |   |
| 2027-01-12 | Linden Controls | Catoctin | Board and valve claims, stock returns | 2027-01-08 | 2027-01-11 | None | 2027-01-05 | 37 | 1 | 81.2 | No minimum | 1 |   |
| 2027-01-12 | Halyard Tool | Catoctin | Vacuum pump claims, oil drained | 2027-01-08 | 2027-01-11 | None | 2027-01-05 | 1 | 1 | 26 | No minimum | 1 |   |
| 2027-01-14 | Fells Metals | Outlet truck | Scrap lane plus units released from HOLD | 2027-01-12 | 2027-01-13 | 2,000 lb | 2027-01-07 | 63 | 7 | 2866 | Yes | 2 |   |
| 2027-01-14 | Penrose | Outlet truck | Tagged, weighed cylinders. Take empties back | 2027-01-12 | 2027-01-13 | 24 cylinders | 2026-12-24 | 38 | 3 | 2154 | Yes | 2 |   |
| 2027-01-15 | Eastport Battery | Outlet truck | Lithium drum, terminals taped | 2027-01-13 | 2027-01-14 | 250 lb | 2026-11-20 | 59 | 1 | 354 | Yes | 1 | Put in every pack with no date or more than 60 days old |
| 2027-01-21 | Fells Metals | Outlet truck | Scrap lane plus units released from HOLD | 2027-01-19 | 2027-01-20 | 2,000 lb | 2027-01-14 | 52 | 7 | 2903 | Yes | 1 |   |
| 2027-01-22 | Severn Auction | Outlet truck | Opened unused goods, with manifest | 2027-01-20 | 2027-01-21 | 6 pallets | 2026-11-27 | 98 | 6 | 1575.1 | Yes | 1 | First lot. Clears the north wall boards and thermostats, which are extra to the expected load |
| 2027-01-26 | Ashgrove Compressor | Catoctin | Semi-hermetic claims, stock returns. Cores only when 8 have RGAs | 2027-01-22 | 2027-01-25 | None. 8 cores for free core freight | 2027-01-05 | 6 | 3 | 1602 | No minimum | 1 |   |
| 2027-01-26 | Kestrel Climate | Catoctin | Condensing unit claims (collect) and stock returns (prepaid), separate pallets | 2027-01-22 | 2027-01-25 | None | 2027-01-12 | 7 | 4 | 1295 | No minimum | 1 |   |
| 2027-01-26 | Norden Coil | Catoctin | Coil claims, stock returns | 2027-01-22 | 2027-01-25 | None | 2027-01-12 | 13 | 2 | 546 | No minimum | 1 |   |
| 2027-01-26 | Marlow Motor Works | Catoctin | ECM claims, motor stock returns | 2027-01-22 | 2027-01-25 | None | 2027-01-05 | 33 | 1 | 464 | No minimum | 1 |   |
| 2027-01-26 | Bellweather Pump | Catoctin | Circulator claims, opened and sealed pumps | 2027-01-22 | 2027-01-25 | None | 2027-01-05 | 44 | 1 | 442 | No minimum | 1 |   |
| 2027-01-28 | Fells Metals | Outlet truck | Scrap lane plus units released from HOLD | 2027-01-26 | 2027-01-27 | 2,000 lb | 2027-01-21 | 61 | 6 | 3111.5 | Yes | 1 |   |
| 2027-01-29 | Mercury container | Parcel | By the parcel counter, not Door 14 | 2027-01-27 | 2027-01-28 | None | 2026-07-31 | 157 | 1 | 109.9 | No minimum | 0 | Starts the twice-a-year cycle. Next is July 30 |
| 2027-02-02 | Linden Controls | Catoctin | Board and valve claims, stock returns | 2027-01-29 | 2027-02-01 | None | 2027-01-12 | 111 | 1 | 197.6 | No minimum | 1 |   |
| 2027-02-02 | Halyard Tool | Catoctin | Vacuum pump claims, oil drained | 2027-01-29 | 2027-02-01 | None | 2027-01-12 | 7 | 1 | 182 | No minimum | 1 |   |
| 2027-02-04 | Fells Metals | Outlet truck | Scrap lane plus units released from HOLD | 2027-02-02 | 2027-02-03 | 2,000 lb | 2027-01-28 | 44 | 4 | 1791.5 | Short | 2 |   |
| 2027-02-04 | Penrose | Outlet truck | Tagged, weighed cylinders. Take empties back | 2027-02-02 | 2027-02-03 | 24 cylinders | 2027-01-14 | 35 | 3 | 1994 | Yes | 2 |   |
| 2027-02-09 | Kestrel Climate | Catoctin | Condensing unit claims (collect) and stock returns (prepaid), separate pallets | 2027-02-05 | 2027-02-08 | None | 2027-01-26 | 8 | 4 | 1440 | No minimum | 1 |   |
| 2027-02-09 | Norden Coil | Catoctin | Coil claims, stock returns | 2027-02-05 | 2027-02-08 | None | 2027-01-26 | 13 | 2 | 546 | No minimum | 1 |   |
| 2027-02-10 | Alder Ridge | Outlet truck | Semi-hermetics and ECM motors, ports plugged | 2027-02-08 | 2027-02-09 | 3 pallets | 2027-01-04 | 25 | 3 | 1238 | Yes | 1 | First load ever. Confirm which Wednesdays Alder Ridge is in the area |
| 2027-02-11 | Fells Metals | Outlet truck | Scrap lane plus units released from HOLD | 2027-02-09 | 2027-02-10 | 2,000 lb | 2027-02-04 | 54 | 7 | 3104 | Yes | 1 |   |
| 2027-02-18 | Fells Metals | Outlet truck | Scrap lane plus units released from HOLD | 2027-02-16 | 2027-02-17 | 2,000 lb | 2027-02-11 | 46 | 4 | 1667 | Short | 1 |   |
| 2027-02-23 | Ashgrove Compressor | Catoctin | Semi-hermetic claims, stock returns. Cores only when 8 have RGAs | 2027-02-19 | 2027-02-22 | None. 8 cores for free core freight | 2027-01-26 | 11 | 4 | 2152 | No minimum | 1 |   |
| 2027-02-23 | Kestrel Climate | Catoctin | Condensing unit claims (collect) and stock returns (prepaid), separate pallets | 2027-02-19 | 2027-02-22 | None | 2027-02-09 | 10 | 5 | 1650 | No minimum | 1 |   |
| 2027-02-23 | Norden Coil | Catoctin | Coil claims, stock returns | 2027-02-19 | 2027-02-22 | None | 2027-02-09 | 22 | 2 | 924 | No minimum | 1 |   |
| 2027-02-23 | Marlow Motor Works | Catoctin | ECM claims, motor stock returns | 2027-02-19 | 2027-02-22 | None | 2027-01-26 | 32 | 1 | 454 | No minimum | 1 |   |
| 2027-02-23 | Linden Controls | Catoctin | Board and valve claims, stock returns | 2027-02-19 | 2027-02-22 | None | 2027-02-02 | 119 | 1 | 191.1 | No minimum | 1 |   |
| 2027-02-23 | Bellweather Pump | Catoctin | Circulator claims, opened and sealed pumps | 2027-02-19 | 2027-02-22 | None | 2027-01-26 | 33 | 1 | 351 | No minimum | 1 |   |
| 2027-02-23 | Halyard Tool | Catoctin | Vacuum pump claims, oil drained | 2027-02-19 | 2027-02-22 | None | 2027-02-02 | 5 | 1 | 130 | No minimum | 1 |   |
| 2027-02-25 | Fells Metals | Outlet truck | Scrap lane plus units released from HOLD | 2027-02-23 | 2027-02-24 | 2,000 lb | 2027-02-18 | 76 | 8 | 3689.5 | Yes | 2 |   |
| 2027-02-25 | Penrose | Outlet truck | Tagged, weighed cylinders. Take empties back | 2027-02-23 | 2027-02-24 | 24 cylinders | 2027-02-04 | 37 | 3 | 2118 | Yes | 2 |   |
| 2027-03-04 | Fells Metals | Outlet truck | Scrap lane plus units released from HOLD | 2027-03-02 | 2027-03-03 | 2,000 lb | 2027-02-25 | 55 | 5 | 2421 | Yes | 1 |   |
| 2027-03-09 | Kestrel Climate | Catoctin | Condensing unit claims (collect) and stock returns (prepaid), separate pallets | 2027-03-05 | 2027-03-08 | None | 2027-02-23 | 10 | 5 | 1730 | No minimum | 1 |   |
| 2027-03-09 | Norden Coil | Catoctin | Coil claims, stock returns | 2027-03-05 | 2027-03-08 | None | 2027-02-23 | 24 | 2 | 1008 | No minimum | 1 |   |
| 2027-03-10 | Alder Ridge | Outlet truck | Semi-hermetics and ECM motors, ports plugged | 2027-03-08 | 2027-03-09 | 3 pallets | 2027-02-10 | 20 | 4 | 2056 | Yes | 1 |   |
| 2027-03-11 | Fells Metals | Outlet truck | Scrap lane plus units released from HOLD | 2027-03-09 | 2027-03-10 | 2,000 lb | 2027-03-04 | 60 | 6 | 2992.5 | Yes | 1 |   |
| 2027-03-12 | Eastport Battery | Outlet truck | Lithium drum, terminals taped | 2027-03-10 | 2027-03-11 | 250 lb | 2027-01-15 | 38 | 1 | 228 | Short | 1 | 56 days after the last one. Goes even if it is under 250 lb (\$110) |
| 2027-03-16 | Linden Controls | Catoctin | Board and valve claims, stock returns | 2027-03-12 | 2027-03-15 | None | 2027-02-23 | 112 | 1 | 180.4 | No minimum | 1 |   |
| 2027-03-16 | Halyard Tool | Catoctin | Vacuum pump claims, oil drained | 2027-03-12 | 2027-03-15 | None | 2027-02-23 | 10 | 1 | 260 | No minimum | 1 |   |
| 2027-03-18 | Fells Metals | Outlet truck | Scrap lane plus units released from HOLD | 2027-03-16 | 2027-03-17 | 2,000 lb | 2027-03-11 | 53 | 6 | 2640 | Yes | 2 |   |
| 2027-03-18 | Penrose | Outlet truck | Tagged, weighed cylinders. Take empties back | 2027-03-16 | 2027-03-17 | 24 cylinders | 2027-02-25 | 46 | 3 | 2624 | Yes | 2 |   |
| 2027-03-19 | Severn Auction | Outlet truck | Opened unused goods, with manifest | 2027-03-17 | 2027-03-18 | 6 pallets | 2027-01-22 | 132 | 9 | 2638 | Yes | 1 | 56 days after the last one. Keeps lithium tools inside 60 days |
| 2027-03-23 | Ashgrove Compressor | Catoctin | Semi-hermetic claims, stock returns. Cores only when 8 have RGAs | 2027-03-19 | 2027-03-22 | None. 8 cores for free core freight | 2027-02-23 | 16 | 8 | 4202 | No minimum | 1 |   |
| 2027-03-23 | Kestrel Climate | Catoctin | Condensing unit claims (collect) and stock returns (prepaid), separate pallets | 2027-03-19 | 2027-03-22 | None | 2027-03-09 | 7 | 4 | 1255 | No minimum | 1 |   |
| 2027-03-23 | Norden Coil | Catoctin | Coil claims, stock returns | 2027-03-19 | 2027-03-22 | None | 2027-03-09 | 13 | 2 | 546 | No minimum | 1 |   |
| 2027-03-23 | Marlow Motor Works | Catoctin | ECM claims, motor stock returns | 2027-03-19 | 2027-03-22 | None | 2027-02-23 | 53 | 2 | 748 | No minimum | 1 |   |

… (7 more rows in the original file)

**Sheet: Calendar wall**

| Wall calendar, January 4 to April 2, 2027 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Built from the Calendar sheet. Change a date there and it moves here. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Week of | Ashgrove | Kestrel | Norden | Marlow | Linden | Bellweather | Halyard | Alder Ridge | Fells | Penrose | Severn | Eastport | Brightwater | Mercury |
| Carrier | Catoctin | Catoctin | Catoctin | Catoctin | Catoctin | Catoctin | Catoctin | Their truck | Their truck | Their truck | Their truck | Their truck | Their truck | Parcel |
| 2027-01-04 | 2027-01-05 | 2027-01-05 | 2027-01-05 | 2027-01-05 | 2027-01-05 | 2027-01-05 | 2027-01-05 |   | 2027-01-07 |   |   |   |   |   |
| 2027-01-11 |   | 2027-01-12 | 2027-01-12 |   | 2027-01-12 |   | 2027-01-12 |   | 2027-01-14 | 2027-01-14 |   | 2027-01-15 |   |   |
| 2027-01-18 |   |   |   |   |   |   |   |   | 2027-01-21 |   | 2027-01-22 |   |   |   |
| 2027-01-25 | 2027-01-26 | 2027-01-26 | 2027-01-26 | 2027-01-26 |   | 2027-01-26 |   |   | 2027-01-28 |   |   |   |   | 2027-01-29 |
| 2027-02-01 |   |   |   |   | 2027-02-02 |   | 2027-02-02 |   | 2027-02-04 | 2027-02-04 |   |   |   |   |
| 2027-02-08 |   | 2027-02-09 | 2027-02-09 |   |   |   |   | 2027-02-10 | 2027-02-11 |   |   |   |   |   |
| 2027-02-15 |   |   |   |   |   |   |   |   | 2027-02-18 |   |   |   |   |   |
| 2027-02-22 | 2027-02-23 | 2027-02-23 | 2027-02-23 | 2027-02-23 | 2027-02-23 | 2027-02-23 | 2027-02-23 |   | 2027-02-25 | 2027-02-25 |   |   |   |   |
| 2027-03-01 |   |   |   |   |   |   |   |   | 2027-03-04 |   |   |   |   |   |
| 2027-03-08 |   | 2027-03-09 | 2027-03-09 |   |   |   |   | 2027-03-10 | 2027-03-11 |   |   | 2027-03-12 |   |   |
| 2027-03-15 |   |   |   |   | 2027-03-16 |   | 2027-03-16 |   | 2027-03-18 | 2027-03-18 | 2027-03-19 |   |   |   |
| 2027-03-22 | 2027-03-23 | 2027-03-23 | 2027-03-23 | 2027-03-23 |   | 2027-03-23 |   |   | 2027-03-25 |   |   |   |   |   |
| 2027-03-29 |   |   |   |   |   |   |   |   | 2027-04-01 |   |   |   | 2027-04-02 |   |
| No pickups on January 18, February 15 or March 26. Every vendor load needs its RGA by noon the business day before. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Thursday Fells: print the release list by noon Wednesday. Under 2,000 lb, skip to the next week. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Capacity**

| Capacity check: average week and July |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Last year's volume through the new routing. Floor counts are the day before each pickup with every lane at its fullest on the same day, part pallets rounded up, so they are a ceiling. |   |   |   |   |   |   |   |   |   |   |   |
| The answer |   |   |   |   |   |   |   |   |   |   |   |
|   | Limit | Average week, standard | July, standard | July, summer schedule | Result |   |   |   |   |   |   |
| Floor positions | 72 | 68 | 92 | 68 | Fits in July only on the summer schedule |   |   |   |   |   |   |
| Cylinders in the cage | 90 | 58 | 101 | 68 | Fits in July only on the summer schedule |   |   |   |   |   |   |
| Technician hours per week | 85 | 50.7446 | 70.621 | 70.621 | Fits all year |   |   |   |   |   |   |
| Truck space, fullest route, share of open spaces | 1 | 0.3556 | 0.5447 | 0.5447 | Fits all year |   |   |   |   |   |   |
| Cylinders per run, fullest route | 14 | 2.0521 | 3.2366 | 3.2366 | Fits all year |   |   |   |   |   |   |
| Pickup frequency has to change in summer. From Monday, May 3 to Friday, September 3, 2027: Ashgrove and Kestrel weekly, Fells twice a week (Monday and Thursday), Alder Ridge every 2 weeks, Penrose every 2 weeks. The Monday Fells stop runs only with 2,000 lb ready. Without it July still needs no … |   |   |   |   |   |   |   |   |   |   |   |
| 1. Floor positions |   |   |   |   |   |   |   |   |   |   |   |
| Lane | Goes to | Pallets/week, average | Pallets/week, July | Days between pickups, standard | Days between pickups, summer | Positions, average week, standard | Positions, July, standard | Positions, July, summer |   |   |   |
| V-ASH | Ashgrove, claims and stock returns | 0.8966 | 1.957 | 28 | 7 | 5 | 10 | 4 |   |   |   |
| V-CORE | Ashgrove, rebuildable cores, 8 or more | 1.2274 | 2.5968 | 28 | 7 | 10 | 17 | 9 |   |   |   |
| V-KESC | Kestrel, warranty condensing units, collect | 1.8219 | 2.371 | 14 | 7 | 6 | 7 | 5 |   |   |   |
| V-KES | Kestrel, stock returns, prepaid | 0.895 | 1.2043 | 14 | 7 | 3 | 4 | 3 |   |   |   |
| V-NOR | Norden | 0.895 | 1.2984 | 14 | 14 | 3 | 4 | 4 |   |   |   |
| V-MAR | Marlow | 0.3836 | 0.6492 | 28 | 28 | 2 | 4 | 4 |   |   |   |
| V-LIN | Linden | 0.1235 | 0.1247 | 21 | 21 | 1 | 1 | 1 |   |   |   |
| V-BEL | Bellweather | 0.1093 | 0.0772 | 28 | 28 | 1 | 1 | 1 |   |   |   |
| V-HAL | Halyard | 0.0767 | 0.0659 | 21 | 21 | 1 | 1 | 1 |   |   |   |
| HOLD | Audit hold, then Fells | 3.8079 | 5.7455 | 7 | 4 | 14 | 20 | 18 |   |   |   |
| SCRAP | Fells, no hold | 3.0565 | 4.2381 | 7 | 4 | 4 | 5 | 3 |   |   |   |
| ALDER | Alder Ridge | 0.9797 | 1.3831 | 28 | 14 | 4 | 6 | 3 |   |   |   |
| SEVERN | Severn lot | 0.754 | 0.5306 | 56 | 56 | 7 | 5 | 5 |   |   |   |
| EWASTE | Brightwater | 0.0658 | 0.0715 | 91 | 91 | 1 | 1 | 1 |   |   |   |
| LITH | Eastport drum | 0.0959 | 0.0828 | 56 | 56 | 1 | 1 | 1 |   |   |   |
| MERC | Mercury container |   |   |   |   | 1 | 1 | 1 |   |   |   |
| DCSTK | N1 waiting for DC put-away, 1 day |   |   |   |   | 1 | 1 | 1 |   |   |   |
| BSTK | Bench test queue, 5 days |   |   |   |   | 1 | 1 | 1 |   |   |   |
| EHS | Set aside for Clyde: unmarked capacitors, problem goods |   |   |   |   | 2 | 2 | 2 |   |   |   |
| Total |   | 15.1887 | 22.3959 |   |   | 68 | 92 | 68 |   |   |   |
| Spare against 72 |   |   |   |   |   | 4 | -20 | 4 |   |   |   |
| Cores wait for 8, so that lane carries up to 7 on top of the flow. The receiving lane and triage bench are separate and not counted. Month-by-month floor is on the next sheet and sets the summer dates. |   |   |   |   |   |   |   |   |   |   |   |
| 2. Cylinder cage |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Cylinders/week, average | Cylinders/week, July | Days, standard | Days, summer | In the cage, average, standard | In the cage, July, standard | In the cage, July, summer |   |   |   |
| CYL | Penrose, day before pickup | 19.1781 | 33.6452 | 21 | 14 | 58 | 101 | 68 |   |   |   |
| 3. Technician hours per week |   |   |   |   |   |   |   |   |   |   |   |
| Work |   | Average week | July | Share of average |   |   |   |   |   |   |   |
| Vendor returns: claims, stock returns, cores |   | 23.4043 | 30.6871 | 0.4612 |   |   |   |   |   |   |   |
| Claim, hold, scrap |   | 12.9727 | 21.1957 | 0.2556 |   |   |   |   |   |   |   |
| Alder Ridge cores |   | 1.2069 | 2.0774 | 0.0238 |   |   |   |   |   |   |   |
| B-stock bench |   | 2.8256 | 3.9892 | 0.0557 |   |   |   |   |   |   |   |
| Severn lots |   | 1.7842 | 1.2231 | 0.0352 |   |   |   |   |   |   |   |
| E-waste |   | 2.6274 | 3.1161 | 0.0518 |   |   |   |   |   |   |   |
| Lithium and mercury |   | 2.3781 | 2.2581 | 0.0469 |   |   |   |   |   |   |   |
| Cylinders |   | 2.8767 | 5.0468 | 0.0567 |   |   |   |   |   |   |   |
| DC put-away |   | 0.6687 | 1.0274 | 0.0132 |   |   |   |   |   |   |   |
| Hours needed, triage included |   | 50.7446 | 70.621 |   |   |   |   |   |   |   |   |
| Productive hours on hand |   | 85 | 85 |   |   |   |   |   |   |   |   |
| Busy share |   | 0.597 | 0.8308 |   |   |   |   |   |   |   |   |
| Busiest single week of the year |   |   | 75.0833 |   |   |   |   |   |   |   |   |
| July hours on hand with one full-time tech away |   |   | 51 | Not enough |   |   |   |   |   |   |   |
| The study has no standard for loading outbound trucks, the release list, or pulling boards and capacitors out of scrap equipment. Those come out of the spare hours. |   |   |   |   |   |   |   |   |   |   |   |
| 4. Truck space by route, per run |   |   |   |   |   |   |   |   |   |   |   |
| Route | Area | Open pallet spaces | Pallets per run, average | Pallets per run, July | Share of space, July | Branches on the route | Cylinders per run, average | Cylinders per run, July | Most cylinders in one week | Cylinder limit per run | Result |
| R1 | Baltimore metro | 5 | 1.778 | 2.7233 | 0.5447 | 5 | 1.8731 | 3.2366 | 18 | 14 | OK if branches share pallets |
| R2 | North | 6 | 1.3229 | 1.7432 | 0.2905 | 4 | 1.4288 | 2.8226 | 8 | 14 | OK |
| R3 | West | 6 | 1.0797 | 2.0242 | 0.3374 | 4 | 1.0932 | 2.7097 | 13 | 14 | OK |
| R4 | South | 6 | 1.4079 | 2.077 | 0.3462 | 4 | 1.3137 | 1.9194 | 9 | 14 | OK |

… (3 more rows in the original file)

**Sheet: Floor by month**

| Floor positions by month, standard against summer schedule |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Same method as the Capacity sheet, one month of last year's returns at a time. This is what sets the May 3 to September 3 dates. |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | 2025-11-01 | 2025-12-01 | 2026-01-01 | 2026-02-01 | 2026-03-01 | 2026-04-01 | 2026-05-01 | 2026-06-01 | 2026-07-01 | 2026-08-01 | 2026-09-01 | 2026-10-01 |
| Days | 30 | 31 | 31 | 28 | 31 | 30 | 31 | 30 | 31 | 31 | 30 | 31 |
| Summary |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 2025-11-01 | 2025-12-01 | 2026-01-01 | 2026-02-01 | 2026-03-01 | 2026-04-01 | 2026-05-01 | 2026-06-01 | 2026-07-01 | 2026-08-01 | 2026-09-01 | 2026-10-01 |
| Standard schedule | 46 | 56 | 52 | 51 | 58 | 68 | 71 | 89 | 92 | 86 | 69 | 71 |
| Summer schedule | 39 | 44 | 44 | 43 | 48 | 53 | 56 | 68 | 68 | 68 | 56 | 56 |
| Limit | 72 | 72 | 72 | 72 | 72 | 72 | 72 | 72 | 72 | 72 | 72 | 72 |
| Cylinders, 3 weeks (limit 90) | 30 | 34 | 40 | 30 | 45 | 54 | 79 | 87 | 101 | 74 | 66 | 53 |
| Cylinders, 2 weeks (limit 90) | 20 | 23 | 27 | 20 | 30 | 36 | 53 | 58 | 68 | 49 | 44 | 35 |
| Schedule in force | Standard | Standard | Standard | Standard | Standard | Standard | Summer | Summer | Summer | Summer | Standard | Standard |
| Positions on the standard schedule |   |   |   |   |   |   |   |   |   |   |   |   |
| V-ASH | 3 | 6 | 2 | 2 | 4 | 6 | 4 | 7 | 10 | 5 | 6 | 4 |
| V-CORE | 6 | 9 | 8 | 6 | 8 | 12 | 11 | 11 | 17 | 13 | 10 | 8 |
| V-KESC | 3 | 4 | 5 | 4 | 3 | 7 | 7 | 8 | 7 | 5 | 7 | 7 |
| V-KES | 2 | 2 | 3 | 3 | 3 | 3 | 4 | 3 | 4 | 3 | 4 | 3 |
| V-NOR | 2 | 2 | 2 | 2 | 3 | 2 | 4 | 5 | 4 | 5 | 3 | 3 |
| V-MAR | 2 | 2 | 2 | 1 | 2 | 2 | 3 | 3 | 4 | 3 | 3 | 2 |
| V-LIN | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| V-BEL | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| V-HAL | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| HOLD | 8 | 10 | 9 | 10 | 11 | 12 | 14 | 20 | 20 | 20 | 14 | 14 |
| SCRAP | 3 | 3 | 3 | 3 | 2 | 4 | 3 | 5 | 5 | 4 | 4 | 4 |
| ALDER | 2 | 2 | 1 | 3 | 4 | 3 | 5 | 10 | 6 | 7 | 3 | 5 |
| SEVERN | 5 | 4 | 6 | 7 | 8 | 7 | 6 | 6 | 5 | 11 | 5 | 9 |
| EWASTE | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 2 | 1 | 1 | 1 | 2 |
| LITH | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2 |
| Fixed lanes | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |
| Total | 46 | 56 | 52 | 51 | 58 | 68 | 71 | 89 | 92 | 86 | 69 | 71 |
| Positions on the summer schedule |   |   |   |   |   |   |   |   |   |   |   |   |
| V-ASH | 1 | 2 | 1 | 1 | 2 | 3 | 2 | 3 | 4 | 2 | 3 | 2 |
| V-CORE | 5 | 6 | 5 | 5 | 5 | 7 | 7 | 7 | 9 | 8 | 6 | 5 |
| V-KESC | 2 | 3 | 4 | 3 | 2 | 5 | 4 | 5 | 5 | 3 | 5 | 4 |
| V-KES | 2 | 1 | 2 | 2 | 2 | 2 | 3 | 2 | 3 | 2 | 3 | 2 |
| V-NOR | 2 | 2 | 2 | 2 | 3 | 2 | 4 | 5 | 4 | 5 | 3 | 3 |
| V-MAR | 2 | 2 | 2 | 1 | 2 | 2 | 3 | 3 | 4 | 3 | 3 | 2 |
| V-LIN | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| V-BEL | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| V-HAL | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| HOLD | 7 | 9 | 8 | 8 | 10 | 10 | 12 | 18 | 18 | 18 | 13 | 12 |
| SCRAP | 2 | 2 | 2 | 2 | 2 | 3 | 2 | 3 | 3 | 2 | 3 | 2 |
| ALDER | 1 | 1 | 1 | 2 | 2 | 2 | 3 | 5 | 3 | 4 | 2 | 3 |
| SEVERN | 5 | 4 | 6 | 7 | 8 | 7 | 6 | 6 | 5 | 11 | 5 | 9 |
| EWASTE | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 2 | 1 | 1 | 1 | 2 |
| LITH | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2 |
| Fixed lanes | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |
| Pallets per week arriving in each lane | 39 | 44 | 44 | 43 | 48 | 53 | 56 | 68 | 68 | 68 | 56 | 56 |
| V-ASH | 0.4861 | 1.0412 | 0.3073 | 0.3681 | 0.7401 | 1.1861 | 0.6586 | 1.2833 | 1.957 | 0.8844 | 1.1148 | 0.6962 |
| V-CORE | 0.35 | 1.0161 | 0.7903 | 0.375 | 0.7903 | 1.75 | 1.4677 | 1.5167 | 2.5968 | 1.9194 | 1.2833 | 0.7903 |
| V-KESC | 1.05 | 1.2419 | 1.6935 | 1.25 | 1.0161 | 2.2167 | 2.1452 | 2.6833 | 2.371 | 1.5806 | 2.45 | 2.1452 |
| V-KES | 0.7 | 0.3763 | 0.828 | 0.7083 | 0.9032 | 0.9722 | 1.2043 | 0.9333 | 1.2043 | 0.9032 | 1.1278 | 0.8656 |
| V-NOR | 0.5833 | 0.621 | 0.3952 | 0.6875 | 0.7903 | 0.7 | 1.0726 | 1.4194 | 1.2984 | 1.4113 | 0.8944 | 0.8468 |
| V-MAR | 0.2431 | 0.3105 | 0.2211 | 0.2031 | 0.2587 | 0.35 | 0.5034 | 0.5736 | 0.6492 | 0.5269 | 0.4229 | 0.3246 |
| V-LIN | 0.0987 | 0.1237 | 0.144 | 0.1833 | 0.1454 | 0.1094 | 0.12 | 0.0856 | 0.1247 | 0.112 | 0.1327 | 0.1058 |
| V-BEL | 0.1123 | 0.1303 | 0.2235 | 0.1521 | 0.0889 | 0.1283 | 0.0522 | 0.0467 | 0.0772 | 0.0955 | 0.087 | 0.12 |
| V-HAL | 0.0486 | 0.0847 | 0.1035 | 0.0521 | 0.1223 | 0.0681 | 0.1035 | 0.0486 | 0.0659 | 0.0659 | 0.0972 | 0.0565 |
| HOLD | 2.1778 | 2.9104 | 2.5027 | 2.6597 | 3.0233 | 3.3185 | 3.7948 | 5.7815 | 5.7455 | 5.6828 | 4.0315 | 3.9579 |
| SCRAP | 2.1523 | 2.4447 | 2.2803 | 2.0981 | 1.9954 | 3.5214 | 2.9657 | 4.8707 | 4.2381 | 3.1445 | 3.7615 | 3.1796 |
| ALDER | 0.4229 | 0.3246 | 0.1929 | 0.6927 | 0.9832 | 0.6903 | 1.1243 | 2.3333 | 1.3831 | 1.7124 | 0.7243 | 1.1526 |

… (3 more rows in the original file)

(1 chart on this sheet)

**Sheet: Clock check**

| Clock check: do the time limits keep every vendor inside both clocks? |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Worst case, calendar days. The claim clock runs from the return date to filing. The receipt clock runs from the RGA to the vendor's dock. |   |   |   |   |   |   |   |   |   |
| 1. Claim clock, by route |   |   |   |   |   |   |   |   |   |
| Route | Area | Worst case, next truck | Worst case, one truck missed | Tightest claim clock | Days to spare, one truck missed | Result |   |   |   |
| R1 | Baltimore metro | 12 | 14 | 30 | 16 | Inside |   |   |   |
| R2 | North | 13 | 18 | 30 | 12 | Inside |   |   |   |
| R3 | West | 13 | 18 | 30 | 12 | Inside |   |   |   |
| R4 | South | 13 | 16 | 30 | 14 | Inside |   |   |   |
| R5 | DC suburbs | 12 | 14 | 30 | 16 | Inside |   |   |   |
| R6 | Shore | 15 | 22 | 30 | 8 | Inside |   |   |   |
| 2. Both clocks, by vendor, any branch |   |   |   |   |   |   |   |   |   |
| Vendor | File within, days | Worst case filed, any route | Days to spare | Receive within, days | Worst case on this calendar | Worst case, standard interval, any week | Worst case, summer interval, any week | Days to spare, worst of the three | Result |
| Ashgrove Compressor | 45 | 22 | 23 | 60 | 35 | 36 | 15 | 24 | Inside both |
| Kestrel Climate | 30 | 22 | 8 | 30 | 22 | 25 | 18 | 5 | Inside both |
| Norden Coil | 30 | 22 | 8 | 30 | 17 | 21 | 21 | 9 | Inside both |
| Marlow Motor Works | 45 | 22 | 23 | 45 | 35 | 36 | 36 | 9 | Inside both |
| Linden Controls | 30 | 22 | 8 | 30 | 24 | 28 | 28 | 2 | Inside both |
| Bellweather Pump | 60 | 22 | 38 | 45 | 35 | 36 | 36 | 9 | Inside both |
| Halyard Tool | 30 | 22 | 8 | 30 | 25 | 29 | 29 | 1 | Inside both |
| "Any week" assumes a Monday holiday before the missed pickup (RGA issued 4 days ahead of it) and another in transit. Four weeks would put Linden and Halyard past 30 days, so three is the longest interval they can have. Stock returns and cores have no claim clock and use the receipt clock only. |   |   |   |   |   |   |   |   |   |
| 3. Receipt clock, every vendor pickup from January 4 |   |   |   |   |   |   |   |   |   |
| Vendor | Pickup | Pickup before | RGA just misses it, issued | Transit, business days | At the vendor's dock | Days on the receipt clock | Limit | Days to spare |   |
| Ashgrove Compressor | 2027-01-05 | Changeover load |   | 3 | 2027-01-08 |   | 60 |   |   |
| Ashgrove Compressor | 2027-01-26 | 2027-01-05 | 2027-01-04 | 3 | 2027-01-29 | 25 | 60 | 35 |   |
| Ashgrove Compressor | 2027-02-23 | 2027-01-26 | 2027-01-25 | 3 | 2027-02-26 | 32 | 60 | 28 |   |
| Ashgrove Compressor | 2027-03-23 | 2027-02-23 | 2027-02-22 | 3 | 2027-03-29 | 35 | 60 | 25 |   |
| Ashgrove Compressor | 2027-04-20 | 2027-03-23 | 2027-03-22 | 3 | 2027-04-23 | 32 | 60 | 28 |   |
| Kestrel Climate | 2027-01-05 | Changeover load |   | 4 | 2027-01-11 |   | 30 |   |   |
| Kestrel Climate | 2027-01-12 | 2027-01-05 | 2027-01-04 | 4 | 2027-01-19 | 15 | 30 | 15 |   |
| Kestrel Climate | 2027-01-26 | 2027-01-12 | 2027-01-11 | 4 | 2027-02-01 | 21 | 30 | 9 |   |
| Kestrel Climate | 2027-02-09 | 2027-01-26 | 2027-01-25 | 4 | 2027-02-16 | 22 | 30 | 8 |   |
| Kestrel Climate | 2027-02-23 | 2027-02-09 | 2027-02-08 | 4 | 2027-03-01 | 21 | 30 | 9 |   |
| Kestrel Climate | 2027-03-09 | 2027-02-23 | 2027-02-22 | 4 | 2027-03-15 | 21 | 30 | 9 |   |
| Kestrel Climate | 2027-03-23 | 2027-03-09 | 2027-03-08 | 4 | 2027-03-30 | 22 | 30 | 8 |   |
| Kestrel Climate | 2027-04-06 | 2027-03-23 | 2027-03-22 | 4 | 2027-04-12 | 21 | 30 | 9 |   |
| Norden Coil | 2027-01-05 | Changeover load |   | 2 | 2027-01-07 |   | 30 |   |   |
| Norden Coil | 2027-01-12 | 2027-01-05 | 2027-01-04 | 2 | 2027-01-14 | 10 | 30 | 20 |   |
| Norden Coil | 2027-01-26 | 2027-01-12 | 2027-01-11 | 2 | 2027-01-28 | 17 | 30 | 13 |   |
| Norden Coil | 2027-02-09 | 2027-01-26 | 2027-01-25 | 2 | 2027-02-11 | 17 | 30 | 13 |   |
| Norden Coil | 2027-02-23 | 2027-02-09 | 2027-02-08 | 2 | 2027-02-25 | 17 | 30 | 13 |   |
| Norden Coil | 2027-03-09 | 2027-02-23 | 2027-02-22 | 2 | 2027-03-11 | 17 | 30 | 13 |   |
| Norden Coil | 2027-03-23 | 2027-03-09 | 2027-03-08 | 2 | 2027-03-25 | 17 | 30 | 13 |   |
| Norden Coil | 2027-04-06 | 2027-03-23 | 2027-03-22 | 2 | 2027-04-08 | 17 | 30 | 13 |   |
| Marlow Motor Works | 2027-01-05 | Changeover load |   | 3 | 2027-01-08 |   | 45 |   |   |
| Marlow Motor Works | 2027-01-26 | 2027-01-05 | 2027-01-04 | 3 | 2027-01-29 | 25 | 45 | 20 |   |
| Marlow Motor Works | 2027-02-23 | 2027-01-26 | 2027-01-25 | 3 | 2027-02-26 | 32 | 45 | 13 |   |
| Marlow Motor Works | 2027-03-23 | 2027-02-23 | 2027-02-22 | 3 | 2027-03-29 | 35 | 45 | 10 |   |
| Marlow Motor Works | 2027-04-20 | 2027-03-23 | 2027-03-22 | 3 | 2027-04-23 | 32 | 45 | 13 |   |
| Linden Controls | 2027-01-05 | Changeover load |   | 2 | 2027-01-07 |   | 30 |   |   |
| Linden Controls | 2027-01-12 | 2027-01-05 | 2027-01-04 | 2 | 2027-01-14 | 10 | 30 | 20 |   |
| Linden Controls | 2027-02-02 | 2027-01-12 | 2027-01-11 | 2 | 2027-02-04 | 24 | 30 | 6 |   |
| Linden Controls | 2027-02-23 | 2027-02-02 | 2027-02-01 | 2 | 2027-02-25 | 24 | 30 | 6 |   |
| Linden Controls | 2027-03-16 | 2027-02-23 | 2027-02-22 | 2 | 2027-03-18 | 24 | 30 | 6 |   |
| Linden Controls | 2027-04-06 | 2027-03-16 | 2027-03-15 | 2 | 2027-04-08 | 24 | 30 | 6 |   |
| Bellweather Pump | 2027-01-05 | Changeover load |   | 3 | 2027-01-08 |   | 45 |   |   |
| Bellweather Pump | 2027-01-26 | 2027-01-05 | 2027-01-04 | 3 | 2027-01-29 | 25 | 45 | 20 |   |
| Bellweather Pump | 2027-02-23 | 2027-01-26 | 2027-01-25 | 3 | 2027-02-26 | 32 | 45 | 13 |   |
| Bellweather Pump | 2027-03-23 | 2027-02-23 | 2027-02-22 | 3 | 2027-03-29 | 35 | 45 | 10 |   |
| Bellweather Pump | 2027-04-20 | 2027-03-23 | 2027-03-22 | 3 | 2027-04-23 | 32 | 45 | 13 |   |
| Halyard Tool | 2027-01-05 | Changeover load |   | 3 | 2027-01-08 |   | 30 |   |   |

… (6 more rows in the original file)

**Sheet: Options**

| Options: every route considered, with the arithmetic |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Net = vendor credit + outlet proceeds - freight - fees - labor. Change column N to Y or N and the Routing, Calendar and Capacity sheets follow. Rank 1 is the route used, rank 2 the next best. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Key | Class | Cond | Code | Route | Vendor credit | Outlet proceeds | LTL freight | Fees we pay | Labor, min | Labor, \$ | Net per unit | Rank | Permitted | Why, or what rules it out | Lookup |
| CMP-SC\|N1 | CMP-SC | N1 | SHELF | Back on the branch shelf | 0 | 412 | 0 | 0 | 0 | 0 | 412 | 1 | Y | Stock point is Branch. Never rides to Halethorpe | CMP-SC\|N1\|1 |
| CMP-SC\|N1 | CMP-SC | N1 | V-ASH | Return to Ashgrove Compressor | 350.2 | 0 | 18.6667 | 0 | 18 | 9.9 | 321.633 | 2 | Y | Ashgrove takes sealed stock returns, our freight | CMP-SC\|N1\|2 |
| CMP-SC\|N1 | CMP-SC | N1 | SEVERN | Severn liquidation lot | 0 | 103 | 0 | 0 | 7 | 3.85 | 99.15 | 3 | Y | Sealed goods accepted | CMP-SC\|N1\|3 |
| CMP-SC\|N1 | CMP-SC | N1 | SCRAP | Fells scrap | 0 | 14.28 | 0 | 0 | 6 | 3.3 | 10.98 | 4 | Y | Accepted | CMP-SC\|N1\|4 |
| CMP-SC\|N2 | CMP-SC | N2 | V-ASH | Return to Ashgrove Compressor | 350.2 | 0 | 18.6667 | 0 | 18 | 9.9 | 321.633 | 1 | Y | Ashgrove takes sealed stock returns, our freight | CMP-SC\|N2\|1 |
| CMP-SC\|N2 | CMP-SC | N2 | SEVERN | Severn liquidation lot | 0 | 103 | 0 | 0 | 7 | 3.85 | 99.15 | 2 | Y | Sealed goods accepted | CMP-SC\|N2\|2 |
| CMP-SC\|N2 | CMP-SC | N2 | SCRAP | Fells scrap | 0 | 14.28 | 0 | 0 | 6 | 3.3 | 10.98 | 3 | Y | Accepted | CMP-SC\|N2\|3 |
| CMP-SC\|OB | CMP-SC | OB | V-ASH | Return to Ashgrove Compressor | 0 | 0 | 18.6667 | 0 | 18 | 9.9 | -28.5667 |   | N | Ashgrove: opened goods not accepted | CMP-SC\|OB\| |
| CMP-SC\|OB | CMP-SC | OB | BSTK | Bench test, B-stock at DC outlet counter | 0 | 206 | 0 | 0 | 20 | 11 | 195 |   | N | No bench test for this class | CMP-SC\|OB\| |
| CMP-SC\|OB | CMP-SC | OB | SEVERN | Severn liquidation lot | 0 | 61.8 | 0 | 0 | 7 | 3.85 | 57.95 |   | N | Severn takes no opened compressors | CMP-SC\|OB\| |
| CMP-SC\|OB | CMP-SC | OB | SCRAP | Fells scrap | 0 | 14.28 | 0 | 0 | 6 | 3.3 | 10.98 | 1 | Y | Accepted | CMP-SC\|OB\|1 |
| CMP-SC\|WD | CMP-SC | WD | V-ASH | Return to Ashgrove Compressor | 0 | 0 | 18.6667 | 0 | 18 | 9.9 | -28.5667 |   | N | Ashgrove: do not return | CMP-SC\|WD\| |
| CMP-SC\|WD | CMP-SC | WD | HOLD | Claim on photo, hold 14 days, then Fells scrap | 412 | 14.28 | 0 | 0 | 12 | 6.6 | 419.68 | 1 | Y | Ashgrove: claim on photo, 14-day audit hold | CMP-SC\|WD\|1 |
| CMP-SC\|WD | CMP-SC | WD | SCRAP | Fells scrap | 0 | 14.28 | 0 | 0 | 6 | 3.3 | 10.98 | 2 | Y | Scrap with no claim | CMP-SC\|WD\|2 |
| CMP-SC\|NW | CMP-SC | NW | SCRAP | Fells scrap | 0 | 14.28 | 0 | 0 | 6 | 3.3 | 10.98 | 1 | Y | Accepted | CMP-SC\|NW\|1 |
| CMP-RC\|N1 | CMP-RC | N1 | SHELF | Back on the branch shelf | 0 | 218 | 0 | 0 | 0 | 0 | 218 | 1 | Y | Stock point is Branch. Never rides to Halethorpe | CMP-RC\|N1\|1 |
| CMP-RC\|N1 | CMP-RC | N1 | V-ASH | Return to Ashgrove Compressor | 185.3 | 0 | 14 | 0 | 18 | 9.9 | 161.4 | 2 | Y | Ashgrove takes sealed stock returns, our freight | CMP-RC\|N1\|2 |
| CMP-RC\|N1 | CMP-RC | N1 | SEVERN | Severn liquidation lot | 0 | 54.5 | 0 | 0 | 7 | 3.85 | 50.65 | 3 | Y | Sealed goods accepted | CMP-RC\|N1\|3 |
| CMP-RC\|N1 | CMP-RC | N1 | SCRAP | Fells scrap | 0 | 10.92 | 0 | 0 | 6 | 3.3 | 7.62 | 4 | Y | Accepted | CMP-RC\|N1\|4 |
| CMP-RC\|N2 | CMP-RC | N2 | V-ASH | Return to Ashgrove Compressor | 185.3 | 0 | 14 | 0 | 18 | 9.9 | 161.4 | 1 | Y | Ashgrove takes sealed stock returns, our freight | CMP-RC\|N2\|1 |
| CMP-RC\|N2 | CMP-RC | N2 | SEVERN | Severn liquidation lot | 0 | 54.5 | 0 | 0 | 7 | 3.85 | 50.65 | 2 | Y | Sealed goods accepted | CMP-RC\|N2\|2 |
| CMP-RC\|N2 | CMP-RC | N2 | SCRAP | Fells scrap | 0 | 10.92 | 0 | 0 | 6 | 3.3 | 7.62 | 3 | Y | Accepted | CMP-RC\|N2\|3 |
| CMP-RC\|WD | CMP-RC | WD | V-ASH | Return to Ashgrove Compressor | 0 | 0 | 14 | 0 | 18 | 9.9 | -23.9 |   | N | Ashgrove: do not return | CMP-RC\|WD\| |
| CMP-RC\|WD | CMP-RC | WD | HOLD | Claim on photo, hold 14 days, then Fells scrap | 218 | 10.92 | 0 | 0 | 12 | 6.6 | 222.32 | 1 | Y | Ashgrove: claim on photo, 14-day audit hold | CMP-RC\|WD\|1 |
| CMP-RC\|WD | CMP-RC | WD | SCRAP | Fells scrap | 0 | 10.92 | 0 | 0 | 6 | 3.3 | 7.62 | 2 | Y | Scrap with no claim | CMP-RC\|WD\|2 |
| CMP-RC\|NW | CMP-RC | NW | SCRAP | Fells scrap | 0 | 10.92 | 0 | 0 | 6 | 3.3 | 7.62 | 1 | Y | Accepted | CMP-RC\|NW\|1 |
| CMP-SH\|N1 | CMP-SH | N1 | DCSTK | Ride back, put away in DC stock | 0 | 2350 | 0 | 0 | 11 | 6.05 | 2343.95 | 1 | Y | Stock point is DC | CMP-SH\|N1\|1 |
| CMP-SH\|N1 | CMP-SH | N1 | V-ASH | Return to Ashgrove Compressor | 1997.5 | 0 | 84 | 0 | 22 | 12.1 | 1901.4 | 2 | Y | Ashgrove takes sealed stock returns, our freight | CMP-SH\|N1\|2 |
| CMP-SH\|N1 | CMP-SH | N1 | SEVERN | Severn liquidation lot | 0 | 587.5 | 0 | 0 | 11 | 6.05 | 581.45 | 3 | Y | Sealed goods accepted | CMP-SH\|N1\|3 |
| CMP-SH\|N1 | CMP-SH | N1 | SCRAP | Fells scrap | 0 | 65.1 | 0 | 0 | 10 | 5.5 | 59.6 | 4 | Y | Accepted | CMP-SH\|N1\|4 |
| CMP-SH\|N2 | CMP-SH | N2 | V-ASH | Return to Ashgrove Compressor | 1997.5 | 0 | 84 | 0 | 22 | 12.1 | 1901.4 | 1 | Y | Ashgrove takes sealed stock returns, our freight | CMP-SH\|N2\|1 |
| CMP-SH\|N2 | CMP-SH | N2 | SEVERN | Severn liquidation lot | 0 | 587.5 | 0 | 0 | 11 | 6.05 | 581.45 | 2 | Y | Sealed goods accepted | CMP-SH\|N2\|2 |
| CMP-SH\|N2 | CMP-SH | N2 | SCRAP | Fells scrap | 0 | 65.1 | 0 | 0 | 10 | 5.5 | 59.6 | 3 | Y | Accepted | CMP-SH\|N2\|3 |
| CMP-SH\|WD | CMP-SH | WD | V-ASH | Return to Ashgrove Compressor | 2350 | 0 | 84 | 0 | 22 | 12.1 | 2253.9 | 1 | Y | Ashgrove: return, our freight | CMP-SH\|WD\|1 |
| CMP-SH\|WD | CMP-SH | WD | ALDER | Alder Ridge core sale | 0 | 310 | 0 | 0 | 12 | 6.6 | 303.4 | 2 | Y | Sale with no claim | CMP-SH\|WD\|2 |
| CMP-SH\|WD | CMP-SH | WD | SCRAP | Fells scrap | 0 | 65.1 | 0 | 0 | 10 | 5.5 | 59.6 | 3 | Y | Scrap with no claim | CMP-SH\|WD\|3 |
| CMP-SH\|NW | CMP-SH | NW | V-CORE | Ashgrove core return | 0 | 425 | 0 | 0 | 22 | 12.1 | 412.9 |   | N | Ashgrove core credit is for CR only | CMP-SH\|NW\| |
| CMP-SH\|NW | CMP-SH | NW | ALDER | Alder Ridge core sale | 0 | 310 | 0 | 0 | 12 | 6.6 | 303.4 | 1 | Y | Failed units taken as cores | CMP-SH\|NW\|1 |
| CMP-SH\|NW | CMP-SH | NW | SCRAP | Fells scrap | 0 | 65.1 | 0 | 0 | 10 | 5.5 | 59.6 | 2 | Y | Accepted | CMP-SH\|NW\|2 |
| CMP-SH\|CR | CMP-SH | CR | V-CORE | Ashgrove core return, 8 or more per shipment | 0 | 425 | 0 | 0 | 22 | 12.1 | 412.9 | 1 | Y | Ashgrove pays freight at 8 or more. Must be rebuildable | CMP-SH\|CR\|1 |
| CMP-SH\|CR | CMP-SH | CR | ALDER | Alder Ridge core sale | 0 | 310 | 0 | 0 | 12 | 6.6 | 303.4 | 2 | Y | Failed or opened semi-hermetics accepted | CMP-SH\|CR\|2 |
| CMP-SH\|CR | CMP-SH | CR | SCRAP | Fells scrap | 0 | 65.1 | 0 | 0 | 10 | 5.5 | 59.6 | 3 | Y | Accepted | CMP-SH\|CR\|3 |
| EQP-CU\|N1 | EQP-CU | N1 | DCSTK | Ride back, put away in DC stock | 0 | 1480 | 0 | 0 | 11 | 6.05 | 1473.95 | 1 | Y | Stock point is DC | EQP-CU\|N1\|1 |
| EQP-CU\|N1 | EQP-CU | N1 | V-KES | Return to Kestrel Climate | 1184 | 0 | 91 | 0 | 22 | 12.1 | 1080.9 | 2 | Y | Kestrel takes sealed stock returns, our freight | EQP-CU\|N1\|2 |
| EQP-CU\|N1 | EQP-CU | N1 | SEVERN | Severn liquidation lot | 0 | 592 | 0 | 0 | 11 | 6.05 | 585.95 | 3 | Y | Sealed goods accepted | EQP-CU\|N1\|3 |
| EQP-CU\|N1 | EQP-CU | N1 | SCRAP | Fells scrap | 0 | 29.6 | 0 | 0 | 10 | 5.5 | 24.1 | 4 | Y | Accepted | EQP-CU\|N1\|4 |
| EQP-CU\|N2 | EQP-CU | N2 | V-KES | Return to Kestrel Climate | 1184 | 0 | 91 | 0 | 22 | 12.1 | 1080.9 | 1 | Y | Kestrel takes sealed stock returns, our freight | EQP-CU\|N2\|1 |
| EQP-CU\|N2 | EQP-CU | N2 | SEVERN | Severn liquidation lot | 0 | 592 | 0 | 0 | 11 | 6.05 | 585.95 | 2 | Y | Sealed goods accepted | EQP-CU\|N2\|2 |
| EQP-CU\|N2 | EQP-CU | N2 | SCRAP | Fells scrap | 0 | 29.6 | 0 | 0 | 10 | 5.5 | 24.1 | 3 | Y | Accepted | EQP-CU\|N2\|3 |
| EQP-CU\|OB | EQP-CU | OB | V-KES | Return to Kestrel Climate | 0 | 0 | 91 | 0 | 22 | 12.1 | -103.1 |   | N | Kestrel: opened goods not accepted | EQP-CU\|OB\| |
| EQP-CU\|OB | EQP-CU | OB | BSTK | Bench test, B-stock at DC outlet counter | 0 | 740 | 0 | 0 | 24 | 13.2 | 726.8 |   | N | No bench test for this class | EQP-CU\|OB\| |
| EQP-CU\|OB | EQP-CU | OB | SEVERN | Severn liquidation lot | 0 | 444 | 0 | 0 | 11 | 6.05 | 437.95 | 1 | Y | Opened unused goods accepted | EQP-CU\|OB\|1 |
| EQP-CU\|OB | EQP-CU | OB | SCRAP | Fells scrap | 0 | 29.6 | 0 | 0 | 10 | 5.5 | 24.1 | 2 | Y | Accepted | EQP-CU\|OB\|2 |
| EQP-CU\|WD | EQP-CU | WD | V-KESC | Return to Kestrel Climate, freight collect | 1480 | 0 | 0 | 0 | 22 | 12.1 | 1467.9 | 1 | Y | Kestrel: return, freight collect | EQP-CU\|WD\|1 |
| EQP-CU\|WD | EQP-CU | WD | SCRAP | Fells scrap | 0 | 29.6 | 0 | 0 | 10 | 5.5 | 24.1 | 2 | Y | Scrap with no claim | EQP-CU\|WD\|2 |
| EQP-CU\|NW | EQP-CU | NW | SCRAP | Fells scrap | 0 | 29.6 | 0 | 0 | 10 | 5.5 | 24.1 | 1 | Y | Accepted | EQP-CU\|NW\|1 |
| EQP-FN\|N1 | EQP-FN | N1 | DCSTK | Ride back, put away in DC stock | 0 | 890 | 0 | 0 | 11 | 6.05 | 883.95 | 1 | Y | Stock point is DC | EQP-FN\|N1\|1 |

… (184 more rows in the original file)

**Sheet: Freight check**

| Freight check: does a part pallet change any route? |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| The routing comparison uses rate divided by units per pallet. Catoctin bills a part pallet as a whole one. This sheet tests the routes against what we will be billed on the standard schedule. |   |   |   |   |   |   |   |   |   |
| Vendor | Prepaid pallets per year | Shipments per year | Pallets per shipment, average | Pallets billed per year | Freight billed | Freight in the routing table | Extra for part pallets | Gain over next best route, before freight | Still worth shipping? |
| Ashgrove Compressor | 46.75 | 13.0357 | 3.5863 | 52.1429 | 8760 | 7854 | 906 | 163382 | Yes |
| Kestrel Climate | 46.6667 | 26.0714 | 1.79 | 52.1429 | 9490 | 8493.33 | 996.667 | 50814.3 | Yes |
| Norden Coil | 46.6667 | 26.0714 | 1.79 | 52.1429 | 7404.29 | 6626.67 | 777.619 | 66390 | Yes |
| Marlow Motor Works | 20 | 13.0357 | 1.5342 | 26.0714 | 4119.29 | 3160 | 959.286 | 26103 | Yes |
| Linden Controls | 6.4375 | 17.381 | 0.3704 | 17.381 | 2329.05 | 862.625 | 1466.42 | 166943 | Yes |
| Bellweather Pump | 5.7 | 13.0357 | 0.4373 | 13.0357 | 1942.32 | 849.3 | 1093.02 | 6050.6 | Yes |
| Halyard Tool | 4 | 17.381 | 0.2301 | 17.381 | 2711.43 | 624 | 2087.43 | 26411.5 | Yes |
| Total | 176.221 |   |   | 230.298 | 36756.4 | 28469.9 | 8286.44 | 506094 |   |
| The two closest calls |   |   |   |   |   |   |   |   |   |
| Line | Return nets, at table freight | Claim on photo nets | Gain | Table freight per unit | Billed freight per unit | Gain at billed freight |   |   |   |
| MTR-EC WD, returned to Marlow Motor Works | 228.008 | 215.3 | 12.7083 | 3.2917 | 4.2909 | 11.7091 |   |   |   |
| PMP-CR WD, returned to Bellweather Pump | 151.617 | 144.08 | 7.5367 | 2.4833 | 5.6793 | 4.3407 |   |   |   |
| Both still favor the return at 4-week shipments. At 2 weeks the Bellweather pallet runs half as full and circulator claims would do better on the photo. |   |   |   |   |   |   |   |   |   |
| Cores: fewer than 8 in a shipment |   |   |   |   |   |   |   |   |   |
| Ashgrove core, 8 or more (they pay freight) | 412.9 |   |   |   |   |   |   |   |   |
| Ashgrove core, fewer than 8 (we pay) | 328.9 |   |   |   |   |   |   |   |   |
| Alder Ridge | 303.4 |   |   |   |   |   |   |   |   |
| Ashgrove is still the better outlet under 8, by the difference above. We wait for 8 because cores have no claim clock. |   |   |   |   |   |   |   |   |   |

**Sheet: Rates**

| Rates and vendor terms |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every dollar in Options comes from this sheet. Blue on cream is an input taken from the source file named above the block. |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Classes (returns\_center\_data.xlsx) and vendor terms (vendor\_return\_terms.docx, Nov 9, 2026) |   |   |   |   |   |   |   |   |   |   |   |   |
| Class | Description | Vendor | Avg cost, \$/unit | Gross wt, lb | Units per pallet | Stock point | WD credit if returned | WD credit on photo, kept | N2 sealed credit | OB opened credit | Who pays WD freight | Triage min |
| CMP-SC | Scroll compressor, hermetic, 1.5-5 ton | Ashgrove Compressor | 412 | 68 | 9 | Branch |   | 1 | 0.85 |   |   | 4 |
| CMP-RC | Reciprocating compressor, hermetic, under 3 ton | Ashgrove Compressor | 218 | 52 | 12 | Branch |   | 1 | 0.85 |   |   | 4 |
| CMP-SH | Semi-hermetic compressor, 5-20 HP | Ashgrove Compressor | 2350 | 310 | 2 | DC | 1 |   | 0.85 |   | Us | 8 |
| EQP-CU | Split-system condensing unit, 1.5-5 ton | Kestrel Climate | 1480 | 185 | 2 | DC | 1 |   | 0.8 |   | Vendor | 8 |
| EQP-FN | Gas furnace, 40-120 MBH | Kestrel Climate | 890 | 145 | 3 | DC |   | 1 | 0.8 |   |   | 8 |
| EQP-AH | Air handler, 1.5-5 ton | Kestrel Climate | 760 | 120 | 3 | DC |   | 1 | 0.8 |   |   | 8 |
| COL-EV | Evaporator coil, cased and uncased | Norden Coil | 365 | 42 | 12 | DC | 1 | 0.5 | 0.75 |   | Us | 4 |
| MTR-EC | ECM blower motor with module | Marlow Motor Works | 268 | 14 | 48 | Branch | 0.9 | 0.75 | 0.9 |   | Us | 4 |
| MTR-PS | PSC motor, condenser fan and blower | Marlow Motor Works | 96 | 16 | 48 | Branch |   | 0.9 | 0.9 |   |   | 4 |
| CAP-RN | Run capacitor, single and dual | Marlow Motor Works | 9 | 0.8 | 500 | Branch |   |   | 0.9 |   |   | 4 |
| CTL-BD | Control board, furnace and heat pump | Linden Controls | 142 | 1.2 | 240 | Branch | 1 |   | 0.7 |   | Us | 4 |
| CTL-TS | Thermostat, electronic, line-powered (no battery) | Linden Controls | 128 | 0.9 | 300 | Branch |   | 1 | 0.7 |   |   | 4 |
| CTL-VL | Gas valve | Linden Controls | 118 | 3.5 | 160 | Branch | 1 |   | 0.7 |   | Us | 4 |
| CTL-HG | Mercury-bulb thermostat, contractor take-back | (take-back, any make) | 0 | 0.7 | 400 | n/a |   |   |   |   |   | 4 |
| PMP-CR | Hydronic circulator pump | Bellweather Pump | 164 | 11 | 60 | Branch | 1 | 0.9 | 0.8 | 0.65 | Us | 4 |
| PMP-CD | Condensate pump, plastic body | Bellweather Pump | 44 | 5 | 96 | Branch | 1 | 0.9 | 0.8 | 0.65 | Us | 4 |
| TLS-VP | Vacuum pump, 4-8 CFM | Halyard Tool | 289 | 26 | 24 | Branch | 1 |   |   |   | Us | 4 |
| TLS-LI | Cordless tool with lithium-ion pack | Halyard Tool | 179 | 6 | 60 | Branch |   | 1 |   |   |   | 4 |
| REF-RA | Recovery cylinder, 50 lb, R-410A | Penrose Refrigerants | 0 | 58 | 16 | n/a |   |   |   |   |   | 4 |
| REF-RB | Recovery cylinder, 50 lb, R-22 | Penrose Refrigerants | 0 | 56 | 16 | n/a |   |   |   |   |   | 4 |
| REF-MX | Recovery cylinder, 50 lb, mixed or unknown gas | Penrose Refrigerants | 0 | 54 | 16 | n/a |   |   |   |   |   | 4 |
| Blank credit = the vendor does not offer it. Avg cost is the Oct 2026 class average. |   |   |   |   |   |   |   |   |   |   |   |   |
| B. LTL from Halethorpe (outlet\_and\_freight\_rates.xlsx) |   |   |   |   |   |   |   |   |   |   |   |   |
| Vendor | Return dock | \$/pallet | Transit, business days | File within, days | Receive within, days |   |   |   |   |   |   |   |
| Ashgrove Compressor | Lima, OH | 168 | 3 | 45 | 60 |   |   |   |   |   |   |   |
| Kestrel Climate | Greenville, SC | 182 | 4 | 30 | 30 |   |   |   |   |   |   |   |
| Norden Coil | Erie, PA | 142 | 2 | 30 | 30 |   |   |   |   |   |   |   |
| Marlow Motor Works | Fort Wayne, IN | 158 | 3 | 45 | 45 |   |   |   |   |   |   |   |
| Linden Controls | Rochester, NY | 134 | 2 | 30 | 30 |   |   |   |   |   |   |   |
| Bellweather Pump | Providence, RI | 149 | 3 | 60 | 45 |   |   |   |   |   |   |   |
| Halyard Tool | Charlotte, NC | 156 | 3 | 30 | 30 |   |   |   |   |   |   |   |
| C. Outlet prices (outlet\_and\_freight\_rates.xlsx) |   |   |   |   |   |   |   |   |   |   |   |   |
| Item |   | Price | Unit |   |   |   |   |   |   |   |   |   |
| Fells: compressors |   | 0.21 | \$/lb |   |   |   |   |   |   |   |   |   |
| Fells: condensing units |   | 0.16 | \$/lb |   |   |   |   |   |   |   |   |   |
| Fells: furnaces and air handlers |   | 0.08 | \$/lb |   |   |   |   |   |   |   |   |   |
| Fells: coils |   | 1.55 | \$/lb |   |   |   |   |   |   |   |   |   |
| Fells: motors and pumps |   | 0.28 | \$/lb |   |   |   |   |   |   |   |   |   |
| Fells: gas valves |   | 0.45 | \$/lb |   |   |   |   |   |   |   |   |   |
| Alder Ridge: semi-hermetic core |   | 310 | \$/unit |   |   |   |   |   |   |   |   |   |
| Alder Ridge: ECM core |   | 22 | \$/unit |   |   |   |   |   |   |   |   |   |
| Brightwater: control boards |   | 1.35 | \$/lb |   |   |   |   |   |   |   |   |   |
| Brightwater: thermostats |   | 0.3 | \$/lb |   |   |   |   |   |   |   |   |   |
| Eastport: lithium tools, we pay |   | 0.6 | \$/lb |   |   |   |   |   |   |   |   |   |
| Ashgrove core credit |   | 425 | \$/core |   |   |   |   |   |   |   |   |   |
| B-stock, DC outlet counter |   | 0.5 | of avg cost |   |   |   |   |   |   |   |   |   |
| D. Labor (Sept 2026 stopwatch study) |   |   |   |   |   |   |   |   |   |   |   |   |
| Operation |   | Min/unit |   |   |   |   |   |   |   |   |   |   |
| Receive and triage, under 100 lb |   | 4 |   |   |   |   |   |   |   |   |   |   |
| Receive and triage, 100 lb or more |   | 8 |   |   |   |   |   |   |   |   |   |   |
| Put away to DC stock |   | 3 |   |   |   |   |   |   |   |   |   |   |
| Ship to vendor (photo, sheet, pack, label, stage) |   | 14 |   |   |   |   |   |   |   |   |   |   |
| Claim without return (photo, sheet, hold tag) |   | 6 |   |   |   |   |   |   |   |   |   |   |
| Bench test and B-stock tag |   | 16 |   |   |   |   |   |   |   |   |   |   |
| Sort to scrap metal |   | 2 |   |   |   |   |   |   |   |   |   |   |
| Prep for core buyer |   | 4 |   |   |   |   |   |   |   |   |   |   |

… (17 more rows in the original file)

**Sheet: Plan**

| Plan inputs: pickup plan, trucks, crew, floor, holidays |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Blue on cream is an input. The pickup plan is the decision this workbook tests. |   |   |   |   |   |   |   |
| A. Pickup plan, in days between pickups |   |   |   |   |   |   |   |
| Lane (routing code) | Goes to | Standard, days | Summer, days | Days on the floor before it can go | Longest | Typical days, return to ready | Pickup day |
| V-ASH | Ashgrove, claims and stock returns | 28 | 7 | 6 | 34 | 10 | Tue |
| V-CORE | Ashgrove, rebuildable cores, 8 or more | 28 | 7 | 6 | 34 | 10 | Tue |
| V-KESC | Kestrel, warranty condensing units, collect | 14 | 7 | 6 | 20 | 10 | Tue |
| V-KES | Kestrel, stock returns, prepaid | 14 | 7 | 6 | 20 | 10 | Tue |
| V-NOR | Norden | 14 | 14 | 6 | 20 | 10 | Tue |
| V-MAR | Marlow | 28 | 28 | 6 | 34 | 10 | Tue |
| V-LIN | Linden | 21 | 21 | 6 | 27 | 10 | Tue |
| V-BEL | Bellweather | 28 | 28 | 6 | 34 | 10 | Tue |
| V-HAL | Halyard | 21 | 21 | 6 | 27 | 10 | Tue |
| HOLD | Audit hold, then Fells | 7 | 4 | 17 | 24 | 21 | Thu (summer Mon, Thu) |
| SCRAP | Fells, no hold | 7 | 4 | 0 | 7 | 6 | Thu (summer Mon, Thu) |
| ALDER | Alder Ridge | 28 | 14 | 0 | 28 | 6 | Wed |
| SEVERN | Severn lot | 56 | 56 | 0 | 56 | 6 | Fri |
| EWASTE | Brightwater | 91 | 91 | 0 | 91 | 6 | Fri |
| LITH | Eastport drum | 56 | 56 | 0 | 56 | 6 | Fri |
| CYL | Penrose, outdoor cage | 21 | 14 | 0 | 21 | 6 | Thu |
| MERC | Mercury container, mailed | 182 | 182 | 0 | 182 | 6 | Fri |
| Vendor lanes wait up to 6 days: next-day filing plus 3 business days for the RGA. HOLD waits 17: up to 3 to file, then 14. "Summer 4 days" is the longer gap between Monday and Thursday pickups. |   |   |   |   |   |   |   |
| B. Transfer trucks (transfer\_truck\_schedule.xlsx) |   |   |   |   |   |   |   |
| Route | Area | Branches | Runs per week | Run days | Open pallet spaces per run | Non-run days, Mon to Sun (1 = no run) |   |
| R1 | Baltimore metro | 5 | 3 | Mon / Wed / Fri | 5 | 0101011 |   |
| R2 | North | 4 | 2 | Tue / Thu | 6 | 1010111 |   |
| R3 | West | 4 | 2 | Tue / Fri | 6 | 1011011 |   |
| R4 | South | 4 | 2 | Mon / Thu | 6 | 0110111 |   |
| R5 | DC suburbs | 4 | 3 | Mon / Wed / Fri | 4 | 0101011 |   |
| R6 | Shore | 3 | 1 | Wed | 7 | 1101111 |   |
| Recovery cylinders allowed per truck (EHS-B-031) |   | 14 |   |   |   |   |   |
| C. Returns center (returns\_center\_data.xlsx) |   |   |   |   |   |   |   |
| Marked floor positions |   | 72 |   |   |   |   |   |
| Cylinder cage, cylinders |   | 90 |   |   |   |   |   |
| Returns technicians, full-time equivalents |   | 2.5 |   |   |   |   |   |
| Paid hours per full-time tech per week |   | 40 |   |   |   |   |   |
| Productive share |   | 0.85 |   |   |   |   |   |
| Outbound pickups per afternoon, Door 14 |   | 2 |   |   |   |   |   |
| Cores per Ashgrove shipment for free freight |   | 8 |   |   |   |   |   |
| Days in the log year |   | 365 |   |   |   |   |   |
| Days in July |   | 31 |   |   |   |   |   |
| D. Process limits used in the clock check, business days |   |   |   |   |   |   |   |
| Unload after the truck is back |   | 1 |   |   |   |   |   |
| Triage after unloading |   | 2 |   |   |   |   |   |
| Claim filed after the sheet is sent |   | 1 |   |   |   |   |   |
| E. Days not worked (assumed, the source files list none) |   |   |   |   |   |   |   |
| Holiday |   | Date |   |   |   |   |   |
| Christmas Day |   | 2026-12-25 |   |   |   |   |   |
| New Year's Day |   | 2027-01-01 |   |   |   |   |   |
| Martin Luther King Jr. Day |   | 2027-01-18 |   |   |   |   |   |
| Presidents' Day |   | 2027-02-15 |   |   |   |   |   |
| Good Friday |   | 2027-03-26 |   |   |   |   |   |
| Memorial Day |   | 2027-05-31 |   |   |   |   |   |
| Juneteenth, observed |   | 2027-06-18 |   |   |   |   |   |
| Independence Day, observed |   | 2027-07-05 |   |   |   |   |   |
| Labor Day |   | 2027-09-06 |   |   |   |   |   |
| Thanksgiving |   | 2027-11-25 |   |   |   |   |   |
| Day after Thanksgiving |   | 2027-11-26 |   |   |   |   |   |
| Christmas, observed |   | 2027-12-24 |   |   |   |   |   |
| New Year's, observed |   | 2027-12-31 |   |   |   |   |   |

… (26 more rows in the original file)

**Sheet: Weeks**

| Week by week: technician hours and cylinders by route |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Last year's returns by the week they were handed in. Feeds the busiest-week figures on the Capacity sheet. |   |   |   |   |   |   |   |   |
| Week starting | Tech hours | R1 cylinders | R2 cylinders | R3 cylinders | R4 cylinders | R5 cylinders | R6 cylinders | All cylinders |
| 2025-10-27 | 5.4 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| 2025-11-03 | 39.4667 | 7 | 2 | 2 | 1 | 1 | 0 | 13 |
| 2025-11-10 | 37.95 | 5 | 2 | 2 | 1 | 3 | 1 | 14 |
| 2025-11-17 | 34.4167 | 1 | 1 | 0 | 1 | 2 | 0 | 5 |
| 2025-11-24 | 28.2333 | 3 | 1 | 0 | 3 | 0 | 2 | 9 |
| 2025-12-01 | 39.2833 | 3 | 1 | 0 | 2 | 6 | 0 | 12 |
| 2025-12-08 | 37.4333 | 7 | 2 | 1 | 1 | 2 | 2 | 15 |
| 2025-12-15 | 41.0167 | 0 | 3 | 0 | 0 | 4 | 0 | 7 |
| 2025-12-22 | 42.1333 | 4 | 1 | 2 | 1 | 4 | 1 | 13 |
| 2025-12-29 | 29.7833 | 2 | 1 | 0 | 2 | 2 | 0 | 7 |
| 2026-01-05 | 39.5 | 3 | 1 | 0 | 2 | 2 | 1 | 9 |
| 2026-01-12 | 44.5833 | 5 | 3 | 3 | 6 | 0 | 0 | 17 |
| 2026-01-19 | 44.15 | 1 | 2 | 2 | 3 | 4 | 2 | 14 |
| 2026-01-26 | 43.9833 | 8 | 1 | 1 | 2 | 3 | 0 | 15 |
| 2026-02-02 | 42.9333 | 5 | 1 | 1 | 1 | 0 | 0 | 8 |
| 2026-02-09 | 34.3833 | 5 | 2 | 0 | 2 | 0 | 1 | 10 |
| 2026-02-16 | 47.2333 | 2 | 2 | 1 | 1 | 4 | 2 | 12 |
| 2026-02-23 | 43.3833 | 2 | 2 | 1 | 0 | 3 | 1 | 9 |
| 2026-03-02 | 47.55 | 4 | 2 | 0 | 3 | 6 | 2 | 17 |
| 2026-03-09 | 46.9833 | 0 | 1 | 4 | 3 | 3 | 0 | 11 |
| 2026-03-16 | 47.0167 | 4 | 0 | 4 | 7 | 1 | 1 | 17 |
| 2026-03-23 | 39.45 | 4 | 2 | 1 | 4 | 5 | 0 | 16 |
| 2026-03-30 | 46.3 | 2 | 5 | 2 | 1 | 0 | 1 | 11 |
| 2026-04-06 | 53.7 | 8 | 2 | 1 | 4 | 3 | 2 | 20 |
| 2026-04-13 | 48.3833 | 5 | 3 | 2 | 4 | 2 | 1 | 17 |
| 2026-04-20 | 44.0667 | 3 | 0 | 2 | 1 | 3 | 7 | 16 |
| 2026-04-27 | 56.4333 | 10 | 3 | 3 | 1 | 4 | 3 | 24 |
| 2026-05-04 | 59.2167 | 9 | 3 | 1 | 0 | 7 | 2 | 22 |
| 2026-05-11 | 53.5833 | 18 | 1 | 5 | 3 | 9 | 3 | 39 |
| 2026-05-18 | 52.8 | 6 | 0 | 2 | 4 | 5 | 7 | 24 |
| 2026-05-25 | 66.3333 | 7 | 3 | 3 | 6 | 3 | 3 | 25 |
| 2026-06-01 | 62.0167 | 7 | 4 | 6 | 3 | 10 | 6 | 36 |
| 2026-06-08 | 60.5167 | 2 | 3 | 4 | 8 | 7 | 3 | 27 |
| 2026-06-15 | 64.4667 | 4 | 2 | 1 | 1 | 8 | 4 | 20 |
| 2026-06-22 | 58.05 | 4 | 5 | 3 | 3 | 3 | 8 | 26 |
| 2026-06-29 | 71.9833 | 11 | 7 | 7 | 9 | 1 | 0 | 35 |
| 2026-07-06 | 75.0833 | 15 | 8 | 7 | 5 | 3 | 6 | 44 |
| 2026-07-13 | 66.45 | 4 | 4 | 1 | 3 | 7 | 3 | 22 |
| 2026-07-20 | 69.7667 | 10 | 4 | 2 | 2 | 14 | 3 | 35 |
| 2026-07-27 | 62.9 | 8 | 5 | 13 | 2 | 2 | 2 | 32 |
| 2026-08-03 | 63.5333 | 8 | 0 | 1 | 4 | 3 | 2 | 18 |
| 2026-08-10 | 61.9 | 11 | 5 | 0 | 2 | 7 | 2 | 27 |
| 2026-08-17 | 66.3167 | 3 | 5 | 3 | 5 | 7 | 3 | 26 |
| 2026-08-24 | 62.35 | 9 | 4 | 4 | 5 | 4 | 6 | 32 |
| 2026-08-31 | 52.4667 | 6 | 4 | 0 | 1 | 3 | 0 | 14 |
| 2026-09-07 | 55.4667 | 5 | 8 | 1 | 3 | 8 | 5 | 30 |
| 2026-09-14 | 52.7667 | 7 | 3 | 3 | 3 | 6 | 1 | 23 |
| 2026-09-21 | 50.5 | 6 | 6 | 4 | 1 | 0 | 1 | 18 |
| 2026-09-28 | 58.9333 | 8 | 7 | 0 | 0 | 3 | 0 | 18 |
| 2026-10-05 | 50.7833 | 1 | 2 | 1 | 3 | 5 | 3 | 15 |
| 2026-10-12 | 50.2833 | 8 | 2 | 4 | 1 | 4 | 1 | 20 |
| 2026-10-19 | 46.0833 | 5 | 3 | 0 | 1 | 2 | 0 | 11 |
| 2026-10-26 | 46.2667 | 8 | 5 | 2 | 2 | 2 | 3 | 22 |
| Most in a week | 75.0833 | 18 | 8 | 13 | 9 | 14 | 8 | 44 |

… (2 more sheets in the original file: Clock grid, Log)
