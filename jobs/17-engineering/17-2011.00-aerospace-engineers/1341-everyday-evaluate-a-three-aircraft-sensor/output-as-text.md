# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## E-102\_PR-2026-047.docx

[Open the file](output/E-102_PR-2026-047.docx) · Word document, 41 KB

#### Project request evaluation

| **Request no.**                         | PR-2026-047                                                          | Date             | August 19, 2026                            |
|-----------------------------------------|----------------------------------------------------------------------|------------------|--------------------------------------------|
| **Customer**                            | Prairie Meridian Geospatial, LLC, Fargo, ND                          | Customer contact | Anna Howell, Director of Flight Operations |
| **Aircraft (model, registration, s/n)** | Cessna 208B: N417PM (208B1186), N528PM (208B0941), N663PM (208B2105) | Prepared by      | Kyle White, Project Engineering            |
| **Customer need date**                  | Last airplane in Fargo by Friday, March 26, 2027                     | Bid review date  | Tuesday, August 25, 2026                   |

##### 1. What the customer is asking for

[TABLE]

##### 2. Technical feasibility

| **Area**                        | **OK as asked / OK with change / No** | **Finding and controlling number**                                                                                                                                                                                                                                                                                                                               |
|---------------------------------|---------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Structure and belly opening** | OK as asked                           | Our approved 208-53-100 hatch (19 x 26 in.) gives both sensors full view with the mount working. Tightest edge: the camera, aft side, **1.05 in. clear; 0.50 in. needed**. Mount and sensors weigh 153.5 lb; the adapter carries 190 lb.                                                                                                                         |
| **Weight and balance**          | OK with change                        | Layout 1 is nose-heavy at takeoff. With an observer, N663PM is **3.16 in. past the forward limit** and N528PM 0.73 in. past. N663PM is 0.21 in. past with only a pilot and operator. Layout 2 (rack and operator aft) works in all three with either crew. Tightest: N663PM with an observer at takeoff, **0.70 in. inside the forward limit; 0.50 in. needed**. |
| **Electrical**                  | OK with change                        | Limit is 160 A (80 percent of 200 A). The mission equipment draws 61.1 A. Worst normal case: N528PM, night takeoff, **155.2 A**. N663PM in icing with everything on: **189.4 A, over the limit**. With only the GNSS/IMU receiver left on: 129.7 A.                                                                                                              |
| **Certification route**         | OK as asked                           | The hatch goes in as drawn under our STC SA03917CH, so there is no STC amendment and no 26-week FAA wait. Everything else is a major alteration on DER-approved data (8110-3), with a Form 337 for each airplane. DER approval by **December 4, 2026**.                                                                                                          |

##### 3. Producibility

Existing drawings, kits and tooling we can use; new parts; shop capacity; customer-furnished items.

[TABLE]

##### 4. Cost (ROM, contingency included)

|                        | **Hours** | **Labor (\$)** | **Material (\$)** | **ROM (\$)** |
|------------------------|-----------|----------------|-------------------|--------------|
| **One-time work**      | 695       | 116,000        | 0                 | 116,000      |
| **Aircraft 1:** N417PM | 739       | 95,000         | 29,000            | 124,000      |
| **Aircraft 2:** N528PM | 646       | 83,000         | 29,000            | 112,000      |
| **Aircraft 3:** N663PM | 583       | 75,000         | 29,000            | 104,000      |
| **Total**              | **2,664** | **370,000**    | **86,000**        | **456,000**  |

[TABLE]

##### 5. Schedule

| **Milestone**       | **Date**                  |
|---------------------|---------------------------|
| Engineering release | Friday, November 20, 2026 |
| First kit complete  | Friday, December 11, 2026 |

| **Aircraft** | **Into bay**      | **Bay work complete** | **Goes home**         | **Margin to need date** |
|--------------|-------------------|-----------------------|-----------------------|-------------------------|
| N417PM       | Mon, Dec 14, 2026 | Fri, Jan 15, 2027     | Fri, Jan 22, 2027     | 9 weeks                 |
| N528PM       | Mon, Jan 25, 2027 | Fri, Feb 12, 2027     | Fri, Feb 19, 2027     | 5 weeks                 |
| N663PM       | Mon, Feb 22, 2027 | Fri, Mar 12, 2027     | **Fri, Mar 19, 2027** | **1 week**              |

##### 6. Changes to the request, conditions and assumptions

[TABLE]

##### 7. Recommendation

☐ Bid as requested ☒ Bid with the changes in Section 6 ☐ No bid

[TABLE]

| **Bid review**     | **Name**      | **Initials / date** |
|--------------------|---------------|---------------------|
| Engineering        | B. Vasquez    |                     |
| Shop               | M. Jimenez    |                     |
| DER, structures    | L. Pena       |                     |
| Sales and Programs | T. Vandenberg |                     |

## PR-2026-047\_backup\_workbook.xlsx

[Open the file](output/PR-2026-047_backup_workbook.xlsx) · Excel workbook, 77 KB

**Sheet: Summary**

| PR-2026-047  Prairie Meridian, three 208B lidar and camera installations |   |   |   |   |   |
|---|---|---|---|---|---|
| Every number on this page is pulled from the tabs behind it. Blue = typed input, black = formula. |   |   |   |   |   |
| The call |   |   |   |   |   |
| Bid with changes: existing 208-53-100 hatch, Layout 2 in all three, N663PM sheds mission load in icing. |   |   |   |   |   |
| Can we do it? |   |   |   |   |   |
| Check | Worst value | Limit | Result | Where |   |
| Sensor view in existing hatch, least clearance (in.) | 1.0535 | 0.5 | OK | Camera, aft edge |   |
| Mount and sensors on adapter (lb) | 153.5 | 190 | OK |   |   |
| Layout 1, least CG margin (in.) | -3.1591 | 0.5 | NO | N663PM with observer, takeoff, past the forward limit |   |
| Layout 2, least CG margin (in.) | 0.7048 | 0.5 | OK | N663PM with observer, takeoff, forward limit |   |
| Electrical, mission on, no icing (A) | 155.184 | 160 | OK | N528PM takeoff and climb at night |   |
| Electrical, N663PM in icing, all on (A) | 189.384 | 160 | NO | Needs the icing load shed |   |
| Electrical, N663PM in icing, GNSS/IMU only (A) | 129.7 | 160 | OK | With the change |   |
| What does it cost? |   |   |   |   |   |
| ROM, contingency in | Hours | Labor (\$) | Material (\$) | ROM (\$) |   |
| One-time work | 695.35 | 116000 | 0 | 116000 |   |
| Aircraft 1: N417PM | 739.497 | 95000 | 29000 | 124000 |   |
| Aircraft 2: N528PM | 646.347 | 83000 | 29000 | 112000 |   |
| Aircraft 3: N663PM | 583.026 | 75000 | 29000 | 104000 |   |
| Total | 2664.22 | 370000 | 86000 | 456000 |   |
| Range, minus 10 to plus 20 percent (\$) | 410000 | 547000 |   |   |   |
| Budget less ROM, budget less high end (\$) | 19000 | -72000 |   |   |   |
| Each figure is rounded on its own, so columns can miss by \$1,000. |   |   |   |   |   |
| When does each one go home? |   |   |   |   |   |
| Engineering release | 2026-11-20 |   |   |   |   |
| First kit complete | 2026-12-11 |   |   |   |   |
| Airplane | Into bay | Bay work complete | Goes home | Margin (days) | Here by |
| N417PM | 2026-12-14 | 2027-01-15 | 2027-01-22 | 63 | 2026-12-11 |
| N528PM | 2027-01-25 | 2027-02-12 | 2027-02-19 | 35 | 2027-01-22 |
| N663PM | 2027-02-22 | 2027-03-12 | 2027-03-19 | 7 | 2027-02-19 |
| The other hatch (24 x 30) |   |   |   |   |   |
| ROM (\$) | 619000 |   |   |   |   |
| More than the existing hatch (\$) | 163000 |   |   |   |   |
| Earliest any of them goes home | 2027-07-16 |   |   |   |   |
| Days past the need date, last one | 112 |   |   |   |   |

**Sheet: Inputs**

| Inputs: customer mission, house rules, customer dates |   |   |
|---|---|---|
| Change blue cells; everything follows. |   |   |
| Mission (customer letter, section 4) |   |   |
| Start, taxi, run-up fuel (lb) | 35 | Burned before takeoff |
| Climb time (h) | 0.25 | 15 min, no distance credit: the full 220 nm is flown at transit speed as well |
| Climb fuel flow (lb/h) | 420 |   |
| Transit each way (nm) | 110 |   |
| Transit ground speed (kt) | 155 |   |
| Transit fuel flow (lb/h) | 345 |   |
| On line (h) | 3.75 | 3 h 45 min |
| On-line fuel flow (lb/h) | 310 |   |
| Reserve (h) | 0.75 | 45 min |
| Reserve fuel flow (lb/h) | 310 |   |
| Fuel at landing, reserve (lb) | 232.5 |   |
| Fuel at takeoff (lb) | 1989.68 | Climb + transit out and back + on line + reserve |
| Fuel at ramp (lb) | 2024.68 | Usable capacity 2,224 lb (332 gal) |
| Fuel at ramp (US gal) | 302.191 | 6.7 lb/gal |
| Each person (lb) | 200 |   |
| Crew seat arm (in.) | 135.5 | Handbook; pilot and right front |
| Field kit (lb) | 60 |   |
| Field kit arm (in.) | 320 |   |
| House rules (ED-112 Rev D) |   |   |
| Clearance, sensor view to opening edge (in.) | 0.5 | Section 1 |
| CG margin inside both limits (in.) | 0.5 | Section 3 |
| Generator rating (A) | 200 | Starter-generator |
| Continuous load limit | 0.8 | Section 4 |
| Standby alternator (A) | 75 |   |
| Inverter efficiency | 0.85 | Section 4 |
| Bus voltage (VDC) | 28 |   |
| Operator console AC load (W) | 240 | Equipment list item 14 |
| Learning curve | 0.85 | Section 5, unit curve |
| Inspection, share of other shop hours | 0.08 | Section 5, plus line S70 |
| Material markup | 0.15 | Section 6 |
| Contingency | 0.1 | Section 6 |
| ROM range, low | -0.1 |   |
| ROM range, high | 0.2 |   |
| First kit (open weeks after release) | 3 | Section 7 |
| DER approval after release (weeks) | 2 | Section 2, runs alongside the kit |
| STC amendment after release (weeks) | 26 | Section 1, new opening only |
| Customer dates and money |   |   |
| Purchase order | 2026-09-11 | Letter section 6. Engineering starts the Monday after |
| Last airplane needed in Fargo by | 2027-03-26 | Letter, opening paragraph |
| Budget for our work, all three (\$) | 475000 | Excludes the sensor sets |
| N417PM free from | 2026-11-09 | Letter section 1 |
| N528PM free from | 2026-12-07 | Letter section 1 |
| N663PM free from | 2027-01-18 | Letter section 1 |
| Sensor set 1 arrives by | 2026-11-30 | Letter section 5 |
| Sensor set 2 arrives by | 2027-01-08 | Letter section 5 |
| Sensor set 3 arrives by | 2027-02-05 | Letter section 5 |

**Sheet: Hatch fit**

| Hatch fit: sensor view at the outer skin |   |   |   |   |   |
|---|---|---|---|---|---|
| ED-112 Section 1. Drawings 208-53-100 Rev C and TGM-60-900 Rev B. |   |   |   |   |   |
| Geometry | Value |   |   |   | Source |
| Windows above mount base plane (in.) | 5.25 |   |   |   | TGM-60-900 note 1 |
| Mount base plane above outer skin (in.) | 2.75 |   |   |   | 208-53-100 section at FS 244 |
| Mount travel, roll and pitch (deg) | 3 |   |   |   | TGM-60-900 note 3 |
| Windows above outer skin (in.) | 8 |   |   |   |   |
| Edge of view at the skin, from mount centerline | Lidar, across | Camera, across | Lidar, forward edge | Camera, aft edge | Note |
| Window center from mount CL (in.) | 0 | 0 | 6 | 6 | Lidar 6.00 fwd, camera 6.00 aft. Inner edges point at the middle of the opening and do not control. |
| Half window (in.) | 2.5 | 2.25 | 3.5 | 2.25 |   |
| Half view angle (deg) | 29.25 | 28.1 | 8 | 21.8 |   |
| Half view plus mount travel (deg) | 32.25 | 31.1 | 11 | 24.8 |   |
| View edge at the skin (in.) | 7.5476 | 7.0759 | 11.055 | 11.9465 |   |
| Half opening needed, with clearance (in.) | 8.0476 | 7.5759 | 11.555 | 12.4465 |   |
| Smallest opening that works, centered (in.) | 16.0952 |   | 24.893 |   |   |
| Opening | Wide (in.) | Long (in.) | Clearance, across (in.) | Clearance, along (in.) | Result |
| 208-53-100 hatch as drawn, Rev C | 19 | 26 | 1.9524 | 1.0535 | OK, full view clears the rule |
| Dealer suggestion, 24 x 30 | 24 | 30 | 4.4524 | 3.0535 | OK, full view clears the rule |
| Other drawing checks |   |   |   |   |   |
| Check | Ours | Limit |   |   | Result |
| Mount and sensors on adapter 208-53-120 (lb) | 153.5 | 190 |   |   | OK |
| Cargo pod: hatch and pod cannot be fitted together (note 3). Pod comes off N528PM and stays off. |   |   |   |   |   |
| Door limit 175 KIAS open (note 5). Goes in the flight manual supplement. |   |   |   |   |   |
| STC SA03917CH covers all 208B serial numbers (note 2). Rev B added 208B2000 and on, which takes in N663PM (208B2105). |   |   |   |   |   |
| Any other opening needs an STC amendment (note 6, ED-112 Section 1). |   |   |   |   |   |

**Sheet: Weight and balance**

| Weight and balance, each airplane, both layouts, both crews |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ED-112 Section 3. CG inches aft of datum. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Empty weight |   |   |   |   | Limits (handbook) |   |   | Usable fuel table |   |   |   | Mission fuel |   |   |   |
|   | N417PM | N528PM | N663PM |   | Item | Value |   | Gal | Weight (lb) | Moment/1000 |   | Point | Weight (lb) | Moment |   |
| As weighed (lb) | 4874 | 5175 | 5247 |   | Max ramp | 8785 |   | 0 | 0 | 0 |   | Takeoff | 1989.68 | 404587 |   |
| As weighed, moment (lb-in.) | 927085 | 979963 | 989903 |   | Max takeoff | 8750 |   | 25 | 168 | 34.4 |   | Landing | 232.5 | 47570.4 |   |
| Less cargo pod (lb) | 0 | 173 | 0 |   | Max landing | 8500 |   | 50 | 335 | 68.5 |   | Read between table lines. |   |   |   |
| pod arm (in.) | 196.5 | 196.5 | 196.5 |   | Fwd to 5,500 | 179.6 |   | 75 | 502 | 102.6 |   |   |   |   |   |
| Less cabin seats (lb) | 0 | 124 | 0 |   | Fwd at 8,000 | 193.37 |   | 100 | 670 | 136.8 |   |   |   |   |   |
| seat arm (in.) | 243 | 243 | 243 |   | Fwd at 8,750 | 199.15 |   | 125 | 838 | 171 |   |   |   |   |   |
| Empty, pod and seats off (lb) | 4874 | 4878 | 5247 |   | Aft, all | 204.35 |   | 150 | 1005 | 205 |   |   |   |   |   |
| moment (lb-in.) | 927085 | 915836 | 989903 |   |   |   |   | 175 | 1172 | 238.9 |   |   |   |   |   |
| CG (in.) | 190.21 | 187.748 | 188.661 |   |   |   |   | 200 | 1340 | 273 |   |   |   |   |   |
| Equipment added (lb) | 449 | 449 | 449 |   |   |   |   | 225 | 1508 | 307.1 |   |   |   |   |   |
| Equipped empty weight (lb) | 5323 | 5327 | 5696 |   |   |   |   | 250 | 1675 | 340.9 |   |   |   |   |   |
| moment, Layout 1 (lb-in.) | 1026067 | 1,014,818.50 | 1088885 |   |   |   |   | 275 | 1842 | 374.7 |   |   |   |   |   |
| moment, Layout 2 (lb-in.) | 1045914 | 1,034,665.50 | 1108732 |   |   |   |   | 300 | 2010 | 408.7 |   |   |   |   |   |
| empty CG, Layout 1 (in.) | 192.761 | 190.505 | 191.167 |   |   |   |   | 325 | 2178 | 442.6 |   |   |   |   |   |
| empty CG, Layout 2 (in.) | 196.49 | 194.23 | 194.651 |   |   |   |   | 332 | 2224 | 451.9 |   |   |   |   |   |
| Weighing records RRA-25-0311 (3/11/2025), RRA-24-1119 (11/19/2024), RRA-26-0122 (1/22/2026). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| B. Every case |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Airplane | Layout | People in front | Point | Equipped empty (lb) | Moment (lb-in.) | Front crew (lb) | Operator (lb) | Operator arm (in.) | Field kit (lb) | Fuel (lb) | Fuel moment | Total weight (lb) | CG (in.) | Fwd limit (in.) | Inside fwd limit by (in.) |
| N417PM | 1 | 1 | Takeoff | 5323 | 1026067 | 200 | 200 | 214 | 60 | 1989.68 | 404587 | 7772.68 | 195.525 | 192.118 | 3.4073 |
| N417PM | 1 | 1 | Landing | 5323 | 1026067 | 200 | 200 | 214 | 60 | 232.5 | 47570.4 | 6015.5 | 193.29 | 182.439 | 10.8509 |
| N417PM | 1 | 2 | Takeoff | 5323 | 1026067 | 400 | 200 | 214 | 60 | 1989.68 | 404587 | 7972.68 | 194.019 | 193.22 | 0.7999 |
| N417PM | 1 | 2 | Landing | 5323 | 1026067 | 400 | 200 | 214 | 60 | 232.5 | 47570.4 | 6215.5 | 191.431 | 183.541 | 7.8897 |
| N528PM | 1 | 1 | Takeoff | 5327 | 1,014,818.50 | 200 | 200 | 214 | 60 | 1989.68 | 404587 | 7776.68 | 193.978 | 192.14 | 1.8382 |
| N528PM | 1 | 1 | Landing | 5327 | 1,014,818.50 | 200 | 200 | 214 | 60 | 232.5 | 47570.4 | 6019.5 | 191.293 | 182.461 | 8.8317 |
| N528PM | 1 | 2 | Takeoff | 5327 | 1,014,818.50 | 400 | 200 | 214 | 60 | 1989.68 | 404587 | 7976.68 | 192.512 | 193.242 | -0.7296 |
| N528PM | 1 | 2 | Landing | 5327 | 1,014,818.50 | 400 | 200 | 214 | 60 | 232.5 | 47570.4 | 6219.5 | 189.499 | 183.563 | 5.936 |
| N663PM | 1 | 1 | Takeoff | 5696 | 1088885 | 200 | 200 | 214 | 60 | 1989.68 | 404587 | 8145.68 | 194.284 | 194.493 | -0.209 |
| N663PM | 1 | 1 | Landing | 5696 | 1088885 | 200 | 200 | 214 | 60 | 232.5 | 47570.4 | 6388.5 | 191.838 | 184.494 | 7.3439 |
| N663PM | 1 | 2 | Takeoff | 5696 | 1088885 | 400 | 200 | 214 | 60 | 1989.68 | 404587 | 8345.68 | 192.875 | 196.034 | -3.1591 |
| N663PM | 1 | 2 | Landing | 5696 | 1088885 | 400 | 200 | 214 | 60 | 232.5 | 47570.4 | 6588.5 | 190.127 | 185.595 | 4.5321 |
| N417PM | 2 | 1 | Takeoff | 5323 | 1045914 | 200 | 200 | 276 | 60 | 1989.68 | 404587 | 7772.68 | 199.674 | 192.118 | 7.556 |
| N417PM | 2 | 1 | Landing | 5323 | 1045914 | 200 | 200 | 276 | 60 | 232.5 | 47570.4 | 6015.5 | 198.651 | 182.439 | 16.2115 |
| N417PM | 2 | 2 | Takeoff | 5323 | 1045914 | 400 | 200 | 276 | 60 | 1989.68 | 404587 | 7972.68 | 198.064 | 193.22 | 4.8446 |
| N417PM | 2 | 2 | Landing | 5323 | 1045914 | 400 | 200 | 276 | 60 | 232.5 | 47570.4 | 6215.5 | 196.619 | 183.541 | 13.0779 |
| N528PM | 2 | 1 | Takeoff | 5327 | 1,034,665.50 | 200 | 200 | 276 | 60 | 1989.68 | 404587 | 7776.68 | 198.125 | 192.14 | 5.9849 |
| N528PM | 2 | 1 | Landing | 5327 | 1,034,665.50 | 200 | 200 | 276 | 60 | 232.5 | 47570.4 | 6019.5 | 196.65 | 182.461 | 14.1888 |
| N528PM | 2 | 2 | Takeoff | 5327 | 1,034,665.50 | 400 | 200 | 276 | 60 | 1989.68 | 404587 | 7976.68 | 196.555 | 193.242 | 3.3131 |
| N528PM | 2 | 2 | Landing | 5327 | 1,034,665.50 | 400 | 200 | 276 | 60 | 232.5 | 47570.4 | 6219.5 | 194.684 | 183.563 | 11.1208 |
| N663PM | 2 | 1 | Takeoff | 5696 | 1108732 | 200 | 200 | 276 | 60 | 1989.68 | 404587 | 8145.68 | 198.243 | 194.493 | 3.7498 |
| N663PM | 2 | 1 | Landing | 5696 | 1108732 | 200 | 200 | 276 | 60 | 232.5 | 47570.4 | 6388.5 | 196.885 | 184.494 | 12.3915 |
| N663PM | 2 | 2 | Takeoff | 5696 | 1108732 | 400 | 200 | 276 | 60 | 1989.68 | 404587 | 8345.68 | 196.739 | 196.034 | 0.7048 |
| N663PM | 2 | 2 | Landing | 5696 | 1108732 | 400 | 200 | 276 | 60 | 232.5 | 47570.4 | 6588.5 | 195.022 | 185.595 | 9.4265 |
| C. Smallest margin, takeoff and landing together (in.) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Airplane | Layout 1, pilot + operator | Layout 1, with observer | Layout 2, pilot + operator | Layout 2, with observer | Layout 1 | Layout 2 |   |   |   |   |   |   |   |   |   |
| N417PM | 3.4073 | 0.7999 | 4.6761 | 4.8446 | OK | OK |   |   |   |   |   |   |   |   |   |
| N528PM | 1.8382 | -0.7296 | 5.9849 | 3.3131 | NO | OK |   |   |   |   |   |   |   |   |   |
| N663PM | -0.209 | -3.1591 | 3.7498 | 0.7048 | NO | OK |   |   |   |   |   |   |   |   |   |
| All three |   |   |   |   | NO | OK |   |   |   |   |   |   |   |   |   |
| Heaviest ramp weight (lb), limit 8,785 | 8380.68 | OK |   |   |   |   |   |   |   |   |   |   |   |   |   |
| D. Layout 2 with an observer: what eats the margin at takeoff |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | N417PM | N528PM | N663PM |   | Reading |   |   |   |   |   |   |   |   |   |   |
| As planned | 4.8446 | 3.3131 | 0.7048 |   | N663PM is the tight one. Every other Layout 2 case clears by 3 in. or more. |   |   |   |   |   |   |   |   |   |   |
| Field kit left behind | 4.2505 | 2.708 | 0.2747 |   | N663PM needs the 60 lb kit at FS 320 whenever an observer flies. |   |   |   |   |   |   |   |   |   |   |
| Tanks full (332 gal less taxi) | 3.4613 | 1.9578 | -0.7116 |   | N663PM with an observer goes out the front of the envelope on full tanks. Fuel it for the mission (302 gal on the ramp), not to the top. |   |   |   |   |   |   |   |   |   |   |
| Takeoff fuel that just holds 0.50 in. (lb) | full OK | full OK | 2018.62 |   |   |   |   |   |   |   |   |   |   |   |   |
| same, US gal on the ramp, taxi fuel added | full OK | full OK | 306.511 |   |   |   |   |   |   |   |   |   |   |   |   |

… (6 more rows and more columns in the original file)

**Sheet: Electrical**

| Electrical loads, each airplane, every phase |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| ED-112 Section 4. Continuous amps at 28 VDC. Base loads copied from 208B\_electrical\_loads.xlsx. |   |   |   |   |   |   |   |   |
| A. Mission equipment |   |   |   |   |   |   |   |   |
| Item | Continuous (A) | Peak under 5 s (A) | Stay on in icing? (1 = yes) |   |   |   |   |   |
| Lidar head, Corvane LX-1500 | 11.5 | 14 | 0 |   |   |   |   |   |
| Camera, Ostrava 150 MP, 50 mm lens | 3.2 | 3.8 | 0 |   |   |   |   |   |
| Gyro mount, 2-axis, Tellmark GM-60 (incl. controller) | 6.5 | 11 | 0 |   |   |   |   |   |
| Lidar control unit | 13 | 16.5 | 0 |   |   |   |   |   |
| Data recorder / storage | 6.8 | 8 | 0 |   |   |   |   |   |
| GNSS/IMU receiver | 1.4 | 1.6 | 1 |   |   |   |   |   |
| Datalink transceiver | 4.5 | 9 | 0 |   |   |   |   |   |
| Static inverter, 28 VDC to 115 VAC | 10.084 | 10.084 | 0 |   |   |   |   |   |
| Rack cooling fan | 2.6 | 4 | 0 |   |   |   |   |   |
| Pilot guidance display | 1.5 | 1.8 | 0 |   |   |   |   |   |
| Total | 61.084 | 79.784 | 1.4 |   |   |   |   |   |
| Inverter input = 240 W / (28 V x 0.85). It feeds the console, monitor and keyboard. |   |   |   |   |   |   |   |   |
| B. Result, airplane plus mission equipment |   |   |   |   |   |   |   |   |
| Airplane and phase | Airplane (A) | Mission (A) | Total (A) | Share of generator | Limit (A) | Spare (A) | Result | Note |
| N417PM taxi, night | 62.7 | 61.084 | 123.784 | 0.6189 | 160 | 36.216 | OK |   |
| N417PM takeoff and climb, night | 84.7 | 61.084 | 145.784 | 0.7289 | 160 | 14.216 | OK |   |
| N417PM cruise, night | 61.1 | 61.084 | 122.184 | 0.6109 | 160 | 37.816 | OK |   |
| N528PM taxi, night | 68.2 | 61.084 | 129.284 | 0.6464 | 160 | 30.716 | OK |   |
| N528PM takeoff and climb, night | 94.1 | 61.084 | 155.184 | 0.7759 | 160 | 4.816 | OK |   |
| N528PM cruise, night | 66.6 | 61.084 | 127.684 | 0.6384 | 160 | 32.316 | OK |   |
| N663PM taxi, night | 87.1 | 61.084 | 148.184 | 0.7409 | 160 | 11.816 | OK |   |
| N663PM takeoff and climb, night | 85.8 | 61.084 | 146.884 | 0.7344 | 160 | 13.116 | OK |   |
| N663PM cruise, night | 85.5 | 61.084 | 146.584 | 0.7329 | 160 | 13.416 | OK |   |
| N663PM cruise in icing, all mission on | 128.3 | 61.084 | 189.384 | 0.9469 | 160 | -29.384 | NO | As the letter has it: over the limit |
| N663PM cruise in icing, GNSS/IMU only | 128.3 | 1.4 | 129.7 | 0.6485 | 160 | 30.3 | OK | With the change: icing switch sheds the rest |
| N663PM climb in icing, GNSS/IMU only | 141.6 | 1.4 | 143 | 0.715 | 160 | 17 | OK | No column for this in the records: climb loads plus the anti-ice items |
| N417PM generator off, standby alternator | 25.6 | 0 | 25.6 | 0.3413 | 75 | 49.4 | OK | Mission bus drops off by itself |
| N528PM generator off, standby alternator | 25.6 | 0 | 25.6 | 0.3413 | 75 | 49.4 | OK | Mission bus drops off by itself |
| N663PM generator off, standby alternator | 39.3 | 0 | 39.3 | 0.524 | 75 | 35.7 | OK | Mission bus drops off by itself |
| Amps free in icing cruise before the limit (N663PM) | 31.7 | Other items can be flagged to stay on in column D above, up to this total. |   |   |   |   |   |   |
| Worst short peak, N528PM takeoff (A), against 200 A | 173.884 | For information: every peak at once still under the generator rating. |   |   |   |   |   |   |
| C. Electrical load analysis, N417PM, s/n 208B1186, as received |   |   |   |   |   |   |   |   |
| Load | Bus | Taxi, night (A) | Takeoff and climb, night (A) | Cruise, night (A) | Generator off, standby alternator (A) |   |   |   |
| Nav/com 1 (receive) | Avionics 1 | 2.9 | 2.9 | 2.9 | 2.9 |   |   |   |
| Nav/com 2 (receive) | Avionics 2 | 2.6 | 2.6 | 2.6 |   |   |   |   |
| Transponder, ADS-B | Avionics 1 | 1.1 | 1.1 | 1.1 | 1.1 |   |   |   |
| Audio panel, intercom | Avionics 1 | 0.8 | 0.8 | 0.8 | 0.8 |   |   |   |
| Attitude and turn instruments | Bus 1 | 1 | 1 | 1 | 1 |   |   |   |
| Autopilot | Avionics 2 |   |   | 4.5 |   |   |   |   |
| Weather radar | Avionics 2 |   | 3.2 | 3.2 |   |   |   |   |
| Engine and fuel instruments | Bus 1 | 1.8 | 1.8 | 1.8 | 1.8 |   |   |   |
| Avionics inverter | Bus 1 | 2.4 | 2.4 | 2.4 | 2.4 |   |   |   |
| Battery charging | Bus 1 | 14 | 11 | 8 |   |   |   |   |
| Cabin heat blower | Bus 2 | 9.5 | 9.5 | 9.5 |   |   |   |   |
| Ventilation fans | Bus 2 | 7.2 | 7.2 |   |   |   |   |   |
| Navigation lights | Bus 1 | 5.6 | 5.6 | 5.6 | 5.6 |   |   |   |
| Beacon | Bus 2 | 2.5 | 2.5 | 2.5 |   |   |   |   |
| Strobes | Bus 2 |   | 5.2 | 5.2 |   |   |   |   |
| Landing lights | Bus 1/2 |   | 17.9 |   |   |   |   |   |
| Taxi/recognition lights | Bus 2 | 7.1 |   |   |   |   |   |   |
| Panel and flood lights | Bus 1 | 4.2 | 4.2 | 4.2 | 4.2 |   |   |   |
| Pitot/static heat | Bus 1 |   | 5.8 | 5.8 | 5.8 |   |   |   |
| Total, continuous |   | 62.7 | 84.7 | 61.1 | 25.6 |   |   |   |
| C. Electrical load analysis, N528PM, s/n 208B0941, as received |   |   |   |   |   |   |   |   |
| Load | Bus | Taxi, night (A) | Takeoff and climb, night (A) | Cruise, night (A) | Generator off, standby alternator (A) |   |   |   |
| Nav/com 1 (receive) | Avionics 1 | 2.9 | 2.9 | 2.9 | 2.9 |   |   |   |

… (51 more rows in the original file)

**Sheet: Equipment**

| Equipment list, one aircraft set |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Copied from PR-2026-047\_equipment\_list.xlsx, 8/14/2026. |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Description | Supplied by | Qty | Installed weight (lb) | Arm, Layout 1 fwd (in.) | Arm, Layout 2 aft (in.) | LRU for wiring count | Continuous current (A) | Peak, under 5 s (A) | Notes | Moment, Layout 1 | Moment, Layout 2 |
| 1 | Belly hatch kit w/ sliding door (P/N 208-53-100-1) | Nokomis | 1 | 47 | 244 | 244 | No |   |   | STC SA03917CH hatch, door and doublers | 11468 | 11468 |
| 2 | Lidar head, Corvane LX-1500 | PMG | 1 | 81.5 | 244 | 244 | Yes | 11.5 | 14 | On mount | 19886 | 19886 |
| 3 | Camera, Ostrava 150 MP, 50 mm lens | PMG | 1 | 14 | 244 | 244 | Yes | 3.2 | 3.8 | On mount | 3416 | 3416 |
| 4 | Gyro mount, 2-axis, Tellmark GM-60 (incl. controller) | PMG | 1 | 58 | 244 | 244 | Yes | 6.5 | 11 |   | 14152 | 14152 |
| 5 | Mount adapter plate and isolators | Nokomis | 1 | 19 | 244 | 244 | No |   |   | 208-53-120 family | 4636 | 4636 |
| 6 | Equipment rack, 19 in. bare | Nokomis | 1 | 36 | 192 | 304 | No |   |   | LRUs 7 to 12 mount in this rack | 6912 | 10944 |
| 7 | Lidar control unit | PMG | 1 | 44.5 | 192 | 304 | Yes | 13 | 16.5 |   | 8544 | 13528 |
| 8 | Data recorder / storage | PMG | 1 | 23 | 192 | 304 | Yes | 6.8 | 8 |   | 4416 | 6992 |
| 9 | GNSS/IMU receiver | PMG | 1 | 7.5 | 192 | 304 | Yes | 1.4 | 1.6 | Runs from engine start | 1440 | 2280 |
| 10 | Datalink transceiver | PMG | 1 | 6 | 192 | 304 | Yes | 4.5 | 9 | Peak is transmit burst | 1152 | 1824 |
| 11 | Static inverter, 28 VDC to 115 VAC | Nokomis | 1 | 9 | 192 | 304 | Yes | 10.084 |   | Feeds item 14 only. Input current to be worked from the AC load | 1728 | 2736 |
| 12 | Rack cooling fan | Nokomis | 1 | 4 | 192 | 304 | Yes | 2.6 | 4 |   | 768 | 1216 |
| 13 | Operator seat, TSO-C39 | Nokomis | 1 | 33 | 214 | 276 | No |   |   | On existing seat rails | 7062 | 9108 |
| 14 | Operator console, monitor and keyboard | Nokomis | 1 | 27.5 | 198 | 260 | Yes | via item 11 |   | 240 W at 115 VAC, from item 11 | 5445 | 7150 |
| 15 | Pilot guidance display | PMG | 1 | 3.5 | 120 | 120 | Yes | 1.5 | 1.8 |   | 420 | 420 |
| 16 | GNSS antenna | PMG | 1 | 1 | 226 | 226 | No |   |   |   | 226 | 226 |
| 17 | Datalink antenna | PMG | 1 | 2.5 | 262 | 262 | No |   |   |   | 655 | 655 |
| 18 | Wiring, breakers, connectors, mission master relay | Nokomis | 1 | 32 | 208 | 256 | No |   |   | Distributed; single point arm | 6656 | 8192 |
|   | Total, one set |   |   | 449 |   |   |   | 61.084 |   |   | 98982 | 118829 |
|   | Average arm (in.) |   |   |   | 220.45 | 264.653 |   |   |   |   |   |   |
|   | LRUs for wiring count |   |   |   |   |   | 11 |   |   |   |   |   |
|   | External antennas (items 16, 17) |   |   |   |   |   | 2 |   |   |   |   |   |
|   | On the mount: lidar, camera, gyro mount (lb) |   |   | 153.5 | Adapter 208-53-120 carries 190 lb (dwg note 4) |   |   |   |   |   |   |   |

**Sheet: Estimating data**

| Standard hours, rates, material, realization |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Copied from Estimating\_data\_2026.xlsx. Realization worked at the bottom per ED-112 Section 5. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Task | Description | Dept | Type | Hours are per | Std hours | Learning curve applies | Where |   |   |   |   |   |   |   |   |
| E10 | Project setup, certification plan, conformity plan | ENG | One-time | project | 44 |   |   |   |   |   |   |   |   |   |   |
| E20 | Hatch STC applicability and compatibility review | ENG | One-time | project | 26 |   |   |   |   |   |   |   |   |   |   |
| E22 | New or enlarged belly opening: design, loads, static and DT substantiation | ENG | One-time | opening | 430 |   |   |   |   |   |   |   |   |   |   |
| E23 | STC amendment application and ACO support | CERT | One-time | project | 165 |   |   |   |   |   |   |   |   |   |   |
| E30 | Rack and console design and substantiation (9g/emergency landing loads) | ENG | One-time | project | 118 |   |   |   |   |   |   |   |   |   |   |
| E31 | Sensor mount adapter design and substantiation | ENG | One-time | project | 72 |   |   |   |   |   |   |   |   |   |   |
| E32 | Operator seat installation data | ENG | One-time | project | 34 |   |   |   |   |   |   |   |   |   |   |
| E33 | External antenna installation data | ENG | One-time | antenna | 20 |   |   |   |   |   |   |   |   |   |   |
| E40 | Wiring diagrams, interface and breaker sizing | ENG | One-time | LRU | 8.5 |   |   |   |   |   |   |   |   |   |   |
| E41 | Electrical load analysis update | ENG | One-time | aircraft | 12 |   |   |   |   |   |   |   |   |   |   |
| E50 | Weight and balance, flight manual supplement, ICA | ENG | One-time | project | 56 |   |   |   |   |   |   |   |   |   |   |
| E60 | EMI/ground and flight test plans and reports | ENG | One-time | project | 48 |   |   |   |   |   |   |   |   |   |   |
| E70 | DER finding, structures (8110-3) | CERT | One-time | project | 26 |   |   |   |   |   |   |   |   |   |   |
| E71 | DER finding, electrical (8110-3) | CERT | One-time | project | 18 |   |   |   |   |   |   |   |   |   |   |
| S10 | Induct aircraft, strip and protect interior | MECH | Each aircraft | aircraft | 28 | Yes | HGR |   |   |   |   |   |   |   |   |
| S11 | Remove cargo pod, blank fittings and preserve | MECH | Each aircraft | pod | 9 | No | HGR |   |   |   |   |   |   |   |   |
| S20 | Fabricate hatch kit 208-53-100-1 | SHEET | Each aircraft | aircraft | 92 | Yes | KIT |   |   |   |   |   |   |   |   |
| S21 | Install hatch kit 208-53-100-1 | SHEET | Each aircraft | aircraft | 164 | Yes | HGR |   |   |   |   |   |   |   |   |
| S22 | Fabricate and install non-standard opening | SHEET | Each aircraft | aircraft | 348 | Yes | HGR |   |   |   |   |   |   |   |   |
| S30 | Fabricate rack and console | FAB | Each aircraft | aircraft | 58 | Yes | KIT |   |   |   |   |   |   |   |   |
| S31 | Install rack, console and seat | MECH | Each aircraft | aircraft | 27 | Yes | HGR |   |   |   |   |   |   |   |   |
| S32 | Fabricate sensor mount adapter | FAB | Each aircraft | aircraft | 24 | Yes | KIT |   |   |   |   |   |   |   |   |
| S33 | Install and level sensor mount | MECH | Each aircraft | aircraft | 14 | Yes | HGR |   |   |   |   |   |   |   |   |
| S40 | Build harnesses | AVI | Each aircraft | LRU | 5 | Yes | KIT |   |   |   |   |   |   |   |   |
| S41 | Install wiring and equipment | AVI | Each aircraft | LRU | 8 | Yes | HGR |   |   |   |   |   |   |   |   |
| S42 | Install external antenna with doubler | SHEET | Each aircraft | antenna | 11 | Yes | HGR |   |   |   |   |   |   |   |   |
| S50 | Close up, weigh, compute new empty weight | MECH | Each aircraft | aircraft | 16 | Yes | HGR |   |   |   |   |   |   |   |   |
| S60 | Ground and EMI test | AVI | Each aircraft | aircraft | 22 | No | TEST |   |   |   |   |   |   |   |   |
| S61 | Flight test support (two flights) | MECH | Each aircraft | aircraft | 12 | No | TEST |   |   |   |   |   |   |   |   |
| S70 | Form 337, logbook, return to service | QA | Each aircraft | aircraft | 10 | No | TEST |   |   |   |   |   |   |   |   |
| Rates and material |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Code | Description | Per | Cost or rate (\$) |   |   |   |   |   |   |   |   |   |   |   |   |
| ENG | Engineering | hour | 148 |   |   |   |   |   |   |   |   |   |   |   |   |
| CERT | Certification and DER | hour | 195 |   |   |   |   |   |   |   |   |   |   |   |   |
| SHEET | Sheet metal | hour | 118 |   |   |   |   |   |   |   |   |   |   |   |   |
| FAB | Fabrication | hour | 112 |   |   |   |   |   |   |   |   |   |   |   |   |
| AVI | Avionics | hour | 124 |   |   |   |   |   |   |   |   |   |   |   |   |
| MECH | Mechanics | hour | 108 |   |   |   |   |   |   |   |   |   |   |   |   |
| QA | Inspection | hour | 116 |   |   |   |   |   |   |   |   |   |   |   |   |
| M20 | Hatch kit 208-53-100-1 material | aircraft | 6480 |   |   |   |   |   |   |   |   |   |   |   |   |
| M22 | Non-standard opening material | aircraft | 9900 |   |   |   |   |   |   |   |   |   |   |   |   |
| M30 | Rack, console and seat material | aircraft | 7350 |   |   |   |   |   |   |   |   |   |   |   |   |
| M32 | Mount adapter and isolators | aircraft | 2240 |   |   |   |   |   |   |   |   |   |   |   |   |
| M40 | Wire, connectors, breakers | LRU | 285 |   |   |   |   |   |   |   |   |   |   |   |   |
| M42 | Antenna doubler, sealant, hardware | antenna | 190 |   |   |   |   |   |   |   |   |   |   |   |   |
| M60 | Inverter, relay and fan set | aircraft | 3180 |   |   |   |   |   |   |   |   |   |   |   |   |
| Realization: closed jobs, class Sensor/hatch |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Job | Title | Class | Status | Closed | ENG Q | ENG A | CERT Q | CERT A | SHEET Q | SHEET A | FAB Q | FAB A | AVI Q | AVI A | MECH Q |
| 24-031 | 208B belly camera hatch, 1 a/c | Sensor/hatch | Closed | 2024-09-20 | 148 | 171 | 14 | 15 | 266 | 290 | 52 | 54 | 84 | 97 | 88 |
| 24-044 | PA-31 panel refit | Avionics | Closed | 2024-11-08 | 96 | 92 | 10 | 10 | 18 | 22 | 12 | 12 | 210 | 239 | 60 |
| 24-052 | B200 EO/IR turret provisions | Sensor/hatch | Closed | 2025-01-31 | 612 | 704 | 72 | 80 | 188 | 197 | 96 | 101 | 164 | 185 | 104 |
| 25-006 | 208B interior, 9-pax commuter | Interior | Closed | 2025-03-14 | 134 | 140 | 16 | 14 | 40 | 44 | 148 | 163 | 36 | 35 | 176 |
| 25-011 | 208B lidar hatch and rack, 2 a/c | Sensor/hatch | Closed | 2025-05-02 | 386 | 437 | 40 | 44 | 498 | 541 | 148 | 160 | 262 | 290 | 170 |
| 25-019 | C-208 float fitting repair | Structural repair | Closed | 2025-06-27 | 58 | 66 | 8 | 12 | 140 | 171 | 22 | 20 | 0 | 0 | 64 |
| 25-023 | PC-12 stretcher and O2 provisions | Interior | Closed | 2025-08-15 | 226 | 241 | 30 | 33 | 34 | 36 | 88 | 95 | 42 | 47 | 98 |
| 25-030 | B200 belly radome and antenna farm | Sensor/hatch | Closed | 2025-10-24 | 428 | 489 | 54 | 58 | 236 | 258 | 64 | 66 | 146 | 169 | 92 |
| 25-037 | King Air 350 dual FMS | Avionics | Closed | 2025-12-12 | 118 | 127 | 16 | 16 | 12 | 10 | 10 | 11 | 246 | 262 | 44 |

… (13 more rows and more columns in the original file)

**Sheet: Estimate**

| Hours and price: existing 208-53-100 hatch (the recommended way) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ED-112 Sections 5 and 6. Hours are after realization and learning curve. |   |   |   |   |   |   |   |   |   |   |   |
| Unit in bay order |   |   |   |   |   |   |   |   | 1 | 2 | 3 |
| Task | Description | Dept | Type | Where | Std hours | Quantity | Curve | One-time (h) | N417PM (h) | N528PM (h) | N663PM (h) |
| E10 | Project setup, certification plan, conformity plan | ENG | One-time | office | 44 | 1 |   | 50.16 |   |   |   |
| E20 | Hatch STC applicability and compatibility review | ENG | One-time | office | 26 | 1 |   | 29.64 |   |   |   |
| E22 | New or enlarged belly opening: design, loads, static and DT substantiation | ENG | One-time | office | 430 | 0 |   | 0 |   |   |   |
| E23 | STC amendment application and ACO support | CERT | One-time | office | 165 | 0 |   | 0 |   |   |   |
| E30 | Rack and console design and substantiation (9g/emergency landing loads) | ENG | One-time | office | 118 | 1 |   | 134.52 |   |   |   |
| E31 | Sensor mount adapter design and substantiation | ENG | One-time | office | 72 | 1 |   | 82.08 |   |   |   |
| E32 | Operator seat installation data | ENG | One-time | office | 34 | 1 |   | 38.76 |   |   |   |
| E33 | External antenna installation data | ENG | One-time | office | 20 | 2 |   | 45.6 |   |   |   |
| E40 | Wiring diagrams, interface and breaker sizing | ENG | One-time | office | 8.5 | 11 |   | 106.59 |   |   |   |
| E41 | Electrical load analysis update | ENG | One-time | office | 12 | 3 |   | 41.04 |   |   |   |
| E50 | Weight and balance, flight manual supplement, ICA | ENG | One-time | office | 56 | 1 |   | 63.84 |   |   |   |
| E60 | EMI/ground and flight test plans and reports | ENG | One-time | office | 48 | 1 |   | 54.72 |   |   |   |
| E70 | DER finding, structures (8110-3) | CERT | One-time | office | 26 | 1 |   | 28.6 |   |   |   |
| E71 | DER finding, electrical (8110-3) | CERT | One-time | office | 18 | 1 |   | 19.8 |   |   |   |
| S10 | Induct aircraft, strip and protect interior | MECH | Each | HGR | 28 | 1 | Yes |   | 29.4 | 24.99 | 22.7237 |
| S11 | Remove cargo pod, blank fittings and preserve | MECH | Each | HGR | 9 | 1 | No |   | 0 | 9.45 | 0 |
| S20 | Fabricate hatch kit 208-53-100-1 | SHEET | Each | KIT | 92 | 1 | Yes |   | 99.36 | 84.456 | 76.7968 |
| S21 | Install hatch kit 208-53-100-1 | SHEET | Each | HGR | 164 | 1 | Yes |   | 177.12 | 150.552 | 136.899 |
| S22 | Fabricate and install non-standard opening | SHEET | Each | HGR | 348 | 0 | Yes |   | 0 | 0 | 0 |
| S30 | Fabricate rack and console | FAB | Each | KIT | 58 | 1 | Yes |   | 61.48 | 52.258 | 47.5188 |
| S31 | Install rack, console and seat | MECH | Each | HGR | 27 | 1 | Yes |   | 28.35 | 24.0975 | 21.9121 |
| S32 | Fabricate sensor mount adapter | FAB | Each | KIT | 24 | 1 | Yes |   | 25.44 | 21.624 | 19.663 |
| S33 | Install and level sensor mount | MECH | Each | HGR | 14 | 1 | Yes |   | 14.7 | 12.495 | 11.3618 |
| S40 | Build harnesses | AVI | Each | KIT | 5 | 11 | Yes |   | 62.15 | 52.8275 | 48.0367 |
| S41 | Install wiring and equipment | AVI | Each | HGR | 8 | 11 | Yes |   | 99.44 | 84.524 | 76.8587 |
| S42 | Install external antenna with doubler | SHEET | Each | HGR | 11 | 2 | Yes |   | 23.76 | 20.196 | 18.3645 |
| S50 | Close up, weigh, compute new empty weight | MECH | Each | HGR | 16 | 1 | Yes |   | 16.8 | 14.28 | 12.985 |
| S60 | Ground and EMI test | AVI | Each | TEST | 22 | 1 | No |   | 24.86 | 24.86 | 24.86 |
| S61 | Flight test support (two flights) | MECH | Each | TEST | 12 | 1 | No |   | 12.6 | 12.6 | 12.6 |
| QA | Inspection, 8 percent of the shop hours above | QA | Each | with work |   |   |   |   | 54.0368 | 47.1368 | 42.4464 |
| S70 | Form 337, logbook, return to service | QA | Each | TEST | 10 | 1 | No |   | 10 | 10 | 10 |
|   | Total hours |   |   |   |   |   |   | 695.35 | 739.497 | 646.347 | 583.026 |
|   | Engineering hours that set the release date (ENG lines) |   |   |   |   |   |   | 646.95 |   |   |   |
|   | Hours in the bay (HGR lines) |   |   |   |   |   |   |   | 389.57 | 340.584 | 301.104 |
| Labor (\$) |   |   |   |   |   |   |   |   |   |   |   |
| Dept | Rate (\$/h) |   |   |   |   |   |   | One-time | N417PM | N528PM | N663PM |
| ENG | 148 |   |   |   |   |   |   | 95748.6 | 0 | 0 | 0 |
| CERT | 195 |   |   |   |   |   |   | 9438 | 0 | 0 | 0 |
| SHEET | 118 |   |   |   |   |   |   | 0 | 35428.3 | 30114.1 | 27383.1 |
| FAB | 112 |   |   |   |   |   |   | 0 | 9735.04 | 8274.78 | 7524.36 |
| AVI | 124 |   |   |   |   |   |   | 0 | 23119.8 | 20114.2 | 18569.7 |
| MECH | 108 |   |   |   |   |   |   | 0 | 10999.8 | 10574.5 | 8810.93 |
| QA | 116 |   |   |   |   |   |   | 0 | 7428.27 | 6627.87 | 6083.78 |
| Material (\$, at cost) |   |   |   |   |   |   |   |   |   |   |   |
| Code | Description | Per | Cost |   |   | Quantity |   | One-time | N417PM | N528PM | N663PM |
| M20 | Hatch kit 208-53-100-1 material | aircraft | 6480 |   |   | 1 |   | 0 | 6480 | 6480 | 6480 |
| M22 | Non-standard opening material | aircraft | 9900 |   |   | 0 |   | 0 | 0 | 0 | 0 |
| M30 | Rack, console and seat material | aircraft | 7350 |   |   | 1 |   | 0 | 7350 | 7350 | 7350 |
| M32 | Mount adapter and isolators | aircraft | 2240 |   |   | 1 |   | 0 | 2240 | 2240 | 2240 |
| M40 | Wire, connectors, breakers | LRU | 285 |   |   | 11 |   | 0 | 3135 | 3135 | 3135 |
| M42 | Antenna doubler, sealant, hardware | antenna | 190 |   |   | 2 |   | 0 | 380 | 380 | 380 |
| M60 | Inverter, relay and fan set | aircraft | 3180 |   |   | 1 |   | 0 | 3180 | 3180 | 3180 |
| Price (\$) |   |   |   |   |   |   |   |   |   |   |   |
|   | Line |   |   |   |   |   | Total | One-time | N417PM | N528PM | N663PM |
|   | Labor |   |   |   |   |   | 335975 | 105187 | 86711.2 | 75705.5 | 68371.8 |
|   | Material with 15 percent markup |   |   |   |   |   | 78539.2 | 0 | 26179.8 | 26179.8 | 26179.8 |

… (13 more rows in the original file)

**Sheet: Schedule**

| Week-by-week schedule: existing hatch |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ED-112 Section 7. Mark: change blue cells (capacity, open flag, PO date, hold dates) and the dates move. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Dates |   |   | Holds (optional) |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Date |   | Put a date in a blue cell below to keep an airplane out of the bay until then. |   |   |   |   |   |   |   |   |   |   |   |   |
| Purchase order | 2026-09-11 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Engineering starts | 2026-09-14 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Engineering hours | 646.95 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Engineering release | 2026-11-20 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| DER approval (8110-3) | 2026-12-04 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| First kit complete | 2026-12-11 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Airplanes, in bay order |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Airplane | Free from | Sensor set by | Hold until | Bay hours | Into bay (Mon) | Bay work complete (Fri) | Test week (Mon) | Goes home (Fri) | Margin (days) | Margin (weeks) | Check |   |   |   |   |
| N417PM | 2026-11-09 | 2026-11-30 |   | 389.57 | 2026-12-14 | 2027-01-15 | 2027-01-18 | 2027-01-22 | 63 | 9 | OK |   |   |   |   |
| N528PM | 2026-12-07 | 2027-01-08 |   | 340.584 | 2027-01-25 | 2027-02-12 | 2027-02-15 | 2027-02-19 | 35 | 5 | OK |   |   |   |   |
| N663PM | 2027-01-18 | 2027-02-05 |   | 301.104 | 2027-02-22 | 2027-03-12 | 2027-03-15 | 2027-03-19 | 7 | 1 | OK |   |   |   |   |
| Reading this |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Into bay = first Monday Bay 3 has crew hours, after the kit, the DER approval and the airplane are all in hand. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part weeks count whole. Test week is the next open week, airplane still in the bay, home that Friday. Next airplane the following Monday. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Bay hours are the HGR lines only. The 8 percent inspection has no bay line in the estimating table; counting it in the bay does not move a date (What-if dates). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The closed week of December 28 does not count as a kit, bay or test week. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Dates each airplane must be here: the Friday before it goes into the bay. It can keep working until then. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gray weeks (after May 10, 2027) are past the end of the shop load sheet and carry its last line forward. Only the 24 x 30 case uses them. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Latest hand-over |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| N417PM | 2026-12-11 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| N528PM | 2027-01-22 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| N663PM | 2027-02-19 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Week by week |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Capacity from M. Jimenez, 8/17/2026. |   |   |   |   |   |   |   |   |   |   |   | Helper columns for the What-if tab |   |   |   |
| Week (Mon) | Friday | Shop open (1/0) | Eng hours open | Eng hours used | Open weeks to date | Bay 3 hours open | N417PM bay h | N528PM bay h | N663PM bay h | What is happening | Notes | Eng, running | Bay 3, running | Bay 3 without third mechanic | same, running |
| 2026-08-24 | 2026-08-28 | 1 | 24 | 0 | 1 | 0 | 0 | 0 | 0 |   | Bay 3 booked, job 26-015, through Dec 11 | 24 | 0 | 0 | 0 |
| 2026-08-31 | 2026-09-04 | 1 | 24 | 0 | 2 | 0 | 0 | 0 | 0 |   |   | 48 | 0 | 0 | 0 |
| 2026-09-07 | 2026-09-11 | 1 | 30 | 0 | 3 | 0 | 0 | 0 | 0 |   | Labor Day week | 78 | 0 | 0 | 0 |
| 2026-09-14 | 2026-09-18 | 1 | 56 | 56 | 4 | 0 | 0 | 0 | 0 | Engineering |   | 134 | 0 | 0 | 0 |
| 2026-09-21 | 2026-09-25 | 1 | 60 | 60 | 5 | 0 | 0 | 0 | 0 | Engineering |   | 194 | 0 | 0 | 0 |
| 2026-09-28 | 2026-10-02 | 1 | 60 | 60 | 6 | 0 | 0 | 0 | 0 | Engineering |   | 254 | 0 | 0 | 0 |
| 2026-10-05 | 2026-10-09 | 1 | 64 | 64 | 7 | 0 | 0 | 0 | 0 | Engineering |   | 318 | 0 | 0 | 0 |
| 2026-10-12 | 2026-10-16 | 1 | 68 | 68 | 8 | 0 | 0 | 0 | 0 | Engineering |   | 386 | 0 | 0 | 0 |
| 2026-10-19 | 2026-10-23 | 1 | 72 | 72 | 9 | 0 | 0 | 0 | 0 | Engineering |   | 458 | 0 | 0 | 0 |
| 2026-10-26 | 2026-10-30 | 1 | 72 | 72 | 10 | 0 | 0 | 0 | 0 | Engineering |   | 530 | 0 | 0 | 0 |
| 2026-11-02 | 2026-11-06 | 1 | 76 | 76 | 11 | 0 | 0 | 0 | 0 | Engineering |   | 606 | 0 | 0 | 0 |
| 2026-11-09 | 2026-11-13 | 1 | 76 | 76 | 12 | 0 | 0 | 0 | 0 | Engineering |   | 682 | 0 | 0 | 0 |
| 2026-11-16 | 2026-11-20 | 1 | 76 | 42.95 | 13 | 0 | 0 | 0 | 0 | Engineering |   | 758 | 0 | 0 | 0 |
| 2026-11-23 | 2026-11-27 | 1 | 40 | 0 | 14 | 0 | 0 | 0 | 0 | First kit | Thanksgiving week | 798 | 0 | 0 | 0 |
| 2026-11-30 | 2026-12-04 | 1 | 80 | 0 | 15 | 0 | 0 | 0 | 0 | First kit |   | 878 | 0 | 0 | 0 |
| 2026-12-07 | 2026-12-11 | 1 | 80 | 0 | 16 | 0 | 0 | 0 | 0 | First kit |   | 958 | 0 | 0 | 0 |
| 2026-12-14 | 2026-12-18 | 1 | 80 | 0 | 17 | 112 | 112 | 0 | 0 | N417PM in bay | Bay 3 opens | 1038 | 112 | 112 | 112 |
| 2026-12-21 | 2026-12-25 | 1 | 24 | 0 | 18 | 60 | 60 | 0 | 0 | N417PM in bay | Short week | 1062 | 172 | 60 | 172 |
| 2026-12-28 | 2027-01-01 | 0 | 0 | 0 | 18 | 0 | 0 | 0 | 0 | Closed | Shop closed all week | 1062 | 172 | 0 | 172 |
| 2027-01-04 | 2027-01-08 | 1 | 80 | 0 | 19 | 136 | 136 | 0 | 0 | N417PM in bay | Third mechanic joins Bay 3 crew | 1142 | 308 | 112 | 284 |
| 2027-01-11 | 2027-01-15 | 1 | 72 | 0 | 20 | 136 | 81.57 | 0 | 0 | N417PM in bay |   | 1214 | 444 | 112 | 396 |
| 2027-01-18 | 2027-01-22 | 1 | 72 | 0 | 21 | 136 | 0 | 0 | 0 | N417PM test, home Fri |   | 1286 | 580 | 112 | 508 |
| 2027-01-25 | 2027-01-29 | 1 | 72 | 0 | 22 | 136 | 0 | 136 | 0 | N528PM in bay |   | 1358 | 716 | 112 | 620 |
| 2027-02-01 | 2027-02-05 | 1 | 72 | 0 | 23 | 136 | 0 | 136 | 0 | N528PM in bay |   | 1430 | 852 | 112 | 732 |
| 2027-02-08 | 2027-02-12 | 1 | 72 | 0 | 24 | 136 | 0 | 68.5845 | 0 | N528PM in bay |   | 1502 | 988 | 112 | 844 |
| 2027-02-15 | 2027-02-19 | 1 | 72 | 0 | 25 | 136 | 0 | 0 | 0 | N528PM test, home Fri |   | 1574 | 1124 | 112 | 956 |
| 2027-02-22 | 2027-02-26 | 1 | 72 | 0 | 26 | 136 | 0 | 0 | 136 | N663PM in bay |   | 1646 | 1260 | 112 | 1068 |
| 2027-03-01 | 2027-03-05 | 1 | 72 | 0 | 27 | 136 | 0 | 0 | 136 | N663PM in bay |   | 1718 | 1396 | 112 | 1180 |
| 2027-03-08 | 2027-03-12 | 1 | 72 | 0 | 28 | 136 | 0 | 0 | 29.1044 | N663PM in bay |   | 1790 | 1532 | 112 | 1292 |
| 2027-03-15 | 2027-03-19 | 1 | 72 | 0 | 29 | 136 | 0 | 0 | 0 | N663PM test, home Fri |   | 1862 | 1668 | 112 | 1404 |
| 2027-03-22 | 2027-03-26 | 1 | 72 | 0 | 30 | 136 | 0 | 0 | 0 |   |   | 1934 | 1804 | 112 | 1516 |

… (31 more rows in the original file)

**Sheet: Alt 24x30 price**

| The other way: new 24 x 30 opening, price |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Same sums as the Estimate tab; only the hatch lines change. Date is on the What-if dates tab. |   |   |   |   |   |   |   |   |   |   |   |
| Unit in bay order |   |   |   |   |   |   |   |   | 1 | 2 | 3 |
| Task | Description | Dept | Type | Where | Std hours | Quantity | Curve | One-time (h) | N417PM (h) | N528PM (h) | N663PM (h) |
| E10 | Project setup, certification plan, conformity plan | ENG | One-time | office | 44 | 1 |   | 50.16 |   |   |   |
| E20 | Hatch STC applicability and compatibility review | ENG | One-time | office | 26 | 0 |   | 0 |   |   |   |
| E22 | New or enlarged belly opening: design, loads, static and DT substantiation | ENG | One-time | office | 430 | 1 |   | 490.2 |   |   |   |
| E23 | STC amendment application and ACO support | CERT | One-time | office | 165 | 1 |   | 181.5 |   |   |   |
| E30 | Rack and console design and substantiation (9g/emergency landing loads) | ENG | One-time | office | 118 | 1 |   | 134.52 |   |   |   |
| E31 | Sensor mount adapter design and substantiation | ENG | One-time | office | 72 | 1 |   | 82.08 |   |   |   |
| E32 | Operator seat installation data | ENG | One-time | office | 34 | 1 |   | 38.76 |   |   |   |
| E33 | External antenna installation data | ENG | One-time | office | 20 | 2 |   | 45.6 |   |   |   |
| E40 | Wiring diagrams, interface and breaker sizing | ENG | One-time | office | 8.5 | 11 |   | 106.59 |   |   |   |
| E41 | Electrical load analysis update | ENG | One-time | office | 12 | 3 |   | 41.04 |   |   |   |
| E50 | Weight and balance, flight manual supplement, ICA | ENG | One-time | office | 56 | 1 |   | 63.84 |   |   |   |
| E60 | EMI/ground and flight test plans and reports | ENG | One-time | office | 48 | 1 |   | 54.72 |   |   |   |
| E70 | DER finding, structures (8110-3) | CERT | One-time | office | 26 | 1 |   | 28.6 |   |   |   |
| E71 | DER finding, electrical (8110-3) | CERT | One-time | office | 18 | 1 |   | 19.8 |   |   |   |
| S10 | Induct aircraft, strip and protect interior | MECH | Each | HGR | 28 | 1 | Yes |   | 29.4 | 24.99 | 22.7237 |
| S11 | Remove cargo pod, blank fittings and preserve | MECH | Each | HGR | 9 | 1 | No |   | 0 | 9.45 | 0 |
| S20 | Fabricate hatch kit 208-53-100-1 | SHEET | Each | KIT | 92 | 0 | Yes |   | 0 | 0 | 0 |
| S21 | Install hatch kit 208-53-100-1 | SHEET | Each | HGR | 164 | 0 | Yes |   | 0 | 0 | 0 |
| S22 | Fabricate and install non-standard opening | SHEET | Each | HGR | 348 | 1 | Yes |   | 375.84 | 319.464 | 290.492 |
| S30 | Fabricate rack and console | FAB | Each | KIT | 58 | 1 | Yes |   | 61.48 | 52.258 | 47.5188 |
| S31 | Install rack, console and seat | MECH | Each | HGR | 27 | 1 | Yes |   | 28.35 | 24.0975 | 21.9121 |
| S32 | Fabricate sensor mount adapter | FAB | Each | KIT | 24 | 1 | Yes |   | 25.44 | 21.624 | 19.663 |
| S33 | Install and level sensor mount | MECH | Each | HGR | 14 | 1 | Yes |   | 14.7 | 12.495 | 11.3618 |
| S40 | Build harnesses | AVI | Each | KIT | 5 | 11 | Yes |   | 62.15 | 52.8275 | 48.0367 |
| S41 | Install wiring and equipment | AVI | Each | HGR | 8 | 11 | Yes |   | 99.44 | 84.524 | 76.8587 |
| S42 | Install external antenna with doubler | SHEET | Each | HGR | 11 | 2 | Yes |   | 23.76 | 20.196 | 18.3645 |
| S50 | Close up, weigh, compute new empty weight | MECH | Each | HGR | 16 | 1 | Yes |   | 16.8 | 14.28 | 12.985 |
| S60 | Ground and EMI test | AVI | Each | TEST | 22 | 1 | No |   | 24.86 | 24.86 | 24.86 |
| S61 | Flight test support (two flights) | MECH | Each | TEST | 12 | 1 | No |   | 12.6 | 12.6 | 12.6 |
| QA | Inspection, 8 percent of the shop hours above | QA | Each | with work |   |   |   |   | 61.9856 | 53.8933 | 48.5901 |
| S70 | Form 337, logbook, return to service | QA | Each | TEST | 10 | 1 | No |   | 10 | 10 | 10 |
|   | Total hours |   |   |   |   |   |   | 1337.41 | 846.806 | 737.559 | 665.967 |
|   | Engineering hours that set the release date (ENG lines) |   |   |   |   |   |   | 1107.51 |   |   |   |
|   | Hours in the bay (HGR lines) |   |   |   |   |   |   |   | 588.29 | 509.497 | 454.698 |
| Labor (\$) |   |   |   |   |   |   |   |   |   |   |   |
| Dept | Rate (\$/h) |   |   |   |   |   |   | One-time | N417PM | N528PM | N663PM |
| ENG | 148 |   |   |   |   |   |   | 163911 | 0 | 0 | 0 |
| CERT | 195 |   |   |   |   |   |   | 44830.5 | 0 | 0 | 0 |
| SHEET | 118 |   |   |   |   |   |   | 0 | 47152.8 | 40079.9 | 36445.1 |
| FAB | 112 |   |   |   |   |   |   | 0 | 9735.04 | 8274.78 | 7524.36 |
| AVI | 124 |   |   |   |   |   |   | 0 | 23119.8 | 20114.2 | 18569.7 |
| MECH | 108 |   |   |   |   |   |   | 0 | 10999.8 | 10574.5 | 8810.93 |
| QA | 116 |   |   |   |   |   |   | 0 | 8350.33 | 7411.62 | 6796.45 |
| Material (\$, at cost) |   |   |   |   |   |   |   |   |   |   |   |
| Code | Description | Per | Cost |   |   | Quantity |   | One-time | N417PM | N528PM | N663PM |
| M20 | Hatch kit 208-53-100-1 material | aircraft | 6480 |   |   | 0 |   | 0 | 0 | 0 | 0 |
| M22 | Non-standard opening material | aircraft | 9900 |   |   | 1 |   | 0 | 9900 | 9900 | 9900 |
| M30 | Rack, console and seat material | aircraft | 7350 |   |   | 1 |   | 0 | 7350 | 7350 | 7350 |
| M32 | Mount adapter and isolators | aircraft | 2240 |   |   | 1 |   | 0 | 2240 | 2240 | 2240 |
| M40 | Wire, connectors, breakers | LRU | 285 |   |   | 11 |   | 0 | 3135 | 3135 | 3135 |
| M42 | Antenna doubler, sealant, hardware | antenna | 190 |   |   | 2 |   | 0 | 380 | 380 | 380 |
| M60 | Inverter, relay and fan set | aircraft | 3180 |   |   | 1 |   | 0 | 3180 | 3180 | 3180 |
| Price (\$) |   |   |   |   |   |   |   |   |   |   |   |
|   | Line |   |   |   |   |   | Total | One-time | N417PM | N528PM | N663PM |
|   | Labor |   |   |   |   |   | 472701 | 208742 | 99357.8 | 86455.1 | 78146.5 |
|   | Material with 15 percent markup |   |   |   |   |   | 90338.2 | 0 | 30112.8 | 30112.8 | 30112.8 |

… (12 more rows in the original file)

**Sheet: What-if dates**

| What-if dates: the 24 x 30 opening, and what uses up the spare week |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each row runs the ED-112 Section 7 rules on its own, from the capacity on the Schedule tab. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Bay 3 weekly hours without the third mechanic | 112 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Purchase order | Eng hours | Bay h, N417PM | Bay h, N528PM | Bay h, N663PM | Bay 3 not before | FAA wait (weeks) | Release | First kit complete | FAA issue | N417PM into bay | N417PM bay done | N417PM home | N528PM into bay | N528PM bay done |
| Recommended: existing hatch | 2026-09-11 | 646.95 | 389.57 | 340.584 | 301.104 |   | 0 | 2026-11-20 | 2026-12-11 |   | 2026-12-14 | 2027-01-15 | 2027-01-22 | 2027-01-25 | 2027-02-12 |
| 24 x 30 opening, STC amendment | 2026-09-11 | 1107.51 | 588.29 | 509.497 | 454.698 |   | 26 | 2027-01-15 | 2027-02-05 | 2027-07-16 | 2027-02-08 | 2027-03-12 | 2027-07-16 | 2027-03-22 | 2027-04-16 |
| 24 x 30 opening, with E20 kept in | 2026-09-11 | 1137.15 | 588.29 | 509.497 | 454.698 |   | 26 | 2027-01-22 | 2027-02-12 | 2027-07-23 | 2027-02-15 | 2027-03-19 | 2027-07-23 | 2027-03-29 | 2027-04-23 |
| PO one week late | 2026-09-18 | 646.95 | 389.57 | 340.584 | 301.104 |   | 0 | 2026-11-27 | 2026-12-18 |   | 2026-12-21 | 2027-01-22 | 2027-01-29 | 2027-02-01 | 2027-02-19 |
| PO two weeks late | 2026-09-25 | 646.95 | 389.57 | 340.584 | 301.104 |   | 0 | 2026-12-04 | 2026-12-25 |   | 2027-01-04 | 2027-01-22 | 2027-01-29 | 2027-02-01 | 2027-02-19 |
| PO three weeks late | 2026-10-02 | 646.95 | 389.57 | 340.584 | 301.104 |   | 0 | 2026-12-11 | 2027-01-08 |   | 2027-01-11 | 2027-01-29 | 2027-02-05 | 2027-02-08 | 2027-02-26 |
| Third mechanic does not start January 4 | 2026-09-11 | 646.95 | 389.57 | 340.584 | 301.104 |   | 0 | 2026-11-20 | 2026-12-11 |   | 2026-12-14 | 2027-01-15 | 2027-01-22 | 2027-01-25 | 2027-02-19 |
| Job 26-015 holds Bay 3 one more week | 2026-09-11 | 646.95 | 389.57 | 340.584 | 301.104 | 2026-12-21 | 0 | 2026-11-20 | 2026-12-11 |   | 2026-12-21 | 2027-01-22 | 2027-01-29 | 2027-02-01 | 2027-02-19 |
| Job 26-015 holds Bay 3 two more weeks | 2026-09-11 | 646.95 | 389.57 | 340.584 | 301.104 | 2026-12-28 | 0 | 2026-11-20 | 2026-12-11 |   | 2027-01-04 | 2027-01-22 | 2027-01-29 | 2027-02-01 | 2027-02-19 |
| 8 percent inspection counted as bay hours | 2026-09-11 | 646.95 | 443.607 | 387.721 | 343.551 |   | 0 | 2026-11-20 | 2026-12-11 |   | 2026-12-14 | 2027-01-15 | 2027-01-22 | 2027-01-25 | 2027-02-12 |
| Check: first row matches the Schedule tab | OK |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 24 x 30 opening against the existing hatch |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Existing hatch | 24 x 30 | Difference |   |   |   |   |   |   |   |   |   |   |   |   |
| ROM (\$) | 456000 | 619000 | 163000 |   |   |   |   |   |   |   |   |   |   |   |   |
| First one home | 2027-01-22 | 2027-07-16 | 25 |   |   |   |   |   |   |   |   |   |   |   |   |
| Last one home | 2027-03-19 | 2027-07-16 | 17 |   |   |   |   |   |   |   |   |   |   |   |   |
| 24 x 30: the dates are the earliest allowed. The airplanes are cut and tested before the FAA issues, then all three wait on the ground for it (ED-112 Section 1: none goes back to service on a pending amendment). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| PO cases move only the order date. A PO up to two weeks late still lands on the need date, with nothing to spare. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)
