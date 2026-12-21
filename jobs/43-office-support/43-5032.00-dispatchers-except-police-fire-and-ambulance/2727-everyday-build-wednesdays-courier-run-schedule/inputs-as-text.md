# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CL-204\_Courier\_Scheduling\_Standards.pdf

[Open the file](inputs/CL-204_Courier_Scheduling_Standards.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Strathmoor Health System   Courier & Logistics   CL-204 Rev. 6   eff. 07/01/2026
Page 1
CL-204 Courier Scheduling Standards
Dispatch desk, Courier Dock C, Strathmoor Main Hospital. Questions: courierdesk@strathmoorhealth.org
1. Shifts
•
Shift is 8 hours 30 minutes clock in to clock out, including a 30 minute unpaid lunch. Couriers work their bid start
time. A courier covering another run works that run's start time.
•
First 15 minutes: pre-trip and load at Dock C. Last 15 minutes: unload, post-trip, fuel.
•
Lunch starts no earlier than 3 hours and no later than 5 hours after clock in. It can be taken at the dock or at any
stop, but not with RX, BB or VX product still on the unit.
•
At least 10 hours off between shifts. Overtime needs the manager's OK before the schedule goes up.
2. Building times
•
Use the Drive Times table. Add 5 minutes to any leg of 15 minutes or more that leaves from 0700 up to 0900, or
from 1500 up to 1800.
•
Use the on-site minutes in the route book or on the ticket. Two or more jobs at the same site on one visit: the
longest on-site time plus 5 minutes for each other job.
•
Every return to Dock C between loops is a 15 minute dock turn (unload to Core Lab, reload). On the last return
the post-trip 15 minutes covers it.
•
Windows are for the start of the stop. If a courier is early, the wait goes on the schedule. A stop can move
anywhere inside its window without asking the site.
3. What rides where
•
SP: in the Core Lab within 3 hours of leaving the pickup site, or by the time on the ticket if that is sooner.
•
RX, BB, VX: courier with the cold chain and pharmacy badge, in a unit with a powered cooler, delivered within 2
hours of leaving Dock C. Cold loads are released at the dock from 0545.
•
CC and wheeled equipment: box truck with a qualified driver. SSC, Dearborn, Downriver, Novi and Macomb
docks only. The truck makes its case cart stops in book order.
•
Everything else fits any unit. Clinic totes do not fill a van. Drop-offs come from Dock C unless the ticket names
another pickup site, and are staged the night before.
•
Freight going site to site can ride direct, or come through Dock C and go out on a later loop, same courier or
another.
4. Short days
•
Order of cover: float first, then the qualified backup. The box truck run is never dropped. When there is no one left
for a run, it comes off the board and its stops are spread over the runs that are going out.
•
Standby on the other runs is used before overtime. STATs go to the on-call vendor that day.
•
All open stops are served. A site closure or cancellation comes off the sheets completely.

--- page 2 of 2 ---
Strathmoor Health System   Courier & Logistics   CL-204 Rev. 6   eff. 07/01/2026
Page 2
5. The daily schedule
•
One Excel workbook, named Run_Schedule_YYYY-MM-DD.xlsx.
•
Board: one line per run with run, courier, unit, clock in, leave dock, lunch start, last back at dock, clock out, stops
and overtime minutes. Runs keep their book number. A run with no courier is shown as OPEN / SPLIT. Planned
clock out is the end of the shift unless the run goes over.
•
Run sheets: one tab per courier, same columns as the route book, in driving order, including dock turns, lunch
and standby. Standing stops keep their stop number. Added jobs use the ticket number, with P or D on the end
when the ticket has both a pickup and a delivery. Must print on landscape letter.
•
Call list: every standing stop whose planned arrival is more than 30 minutes earlier or later than the route book,
with site, phone, stop number, book time, new time and courier. The front desk calls these sites the afternoon
before.
```

## Change\_Log\_WED\_2026-11-18.csv

[Open the file](inputs/Change_Log_WED_2026-11-18.csv) · CSV table, 3 KB

| Ticket | Entered | Requested by | Service date | Action | Standing stop | Job | Site | Window from | Window to | On-site min | Carry | Items | Notes | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CR-11371 | 11/12/2026 14:22 | Canton Health Center | 11/18/2026 | CANCEL | 304; 710 |   | CAN |   |   |   |   |   | Clinic closed Wed 11/18, provider CME. No AM or PM service. | OPEN |
| CR-11378 | 11/13/2026 09:05 | Biomed (SSC) | 11/18/2026 | ADD |   | PICK UP | MCB | 0900 | 1400 | 15 | CC | 6 infusion pumps on wheeled stands + 1 bed scale | Macomb Receiving. Liftgate needed. Deliver SSC, see next line. | OPEN |
| CR-11378 | 11/13/2026 09:05 | Biomed (SSC) | 11/18/2026 | ADD |   | DELIVER | SSC | 0930 | 1500 | 5 | CC | 6 infusion pumps on wheeled stands + 1 bed scale | To Biomed cage, SPD dock side. | OPEN |
| CR-11384 | 11/13/2026 15:40 | Corporate HR | 11/18/2026 | ADD |   | PICK UP | DTN | 1000 | 1430 | 10 | ML | 4 boxes open enrollment packets, 25 lb ea | Mailroom LL. Deliver Dearborn, see next line. OK to cross-dock at MAIN. | OPEN |
| CR-11384 | 11/13/2026 15:40 | Corporate HR | 11/18/2026 | ADD |   | DELIVER | DBN | 1200 | 1900 | 10 | ML | 4 boxes open enrollment packets, 25 lb ea | Dock 2, attn HR table in lobby for Thu AM. | OPEN |
| CR-11389 | 11/16/2026 08:12 | WB Allergy &amp; Derm | 11/18/2026 | ADD |   | PICK UP | WBL | 1300 | 1600 | 5 | ML | Serum vial return | Withdrawn by requester 11/16 1350, going with Thu run. | WITHDRAWN |
| CR-11392 | 11/16/2026 09:47 | Ambulatory Pharmacy | 11/18/2026 | ADD |   | DELIVER | LIV | 0800 | 1400 | 5 | VX | Flu vaccine, 120 doses, 1 cooler box | From Central Pharmacy, staged with AM cold loads. | OPEN |
| CR-11393 | 11/16/2026 09:48 | Ambulatory Pharmacy | 11/18/2026 | ADD |   | DELIVER | WLD | 0800 | 1500 | 5 | VX | Flu vaccine (peds), 80 doses, 1 cooler box | From Central Pharmacy, staged with AM cold loads. | OPEN |
| CR-11396 | 11/16/2026 11:30 | Southfield Infusion | 11/18/2026 | TIME | 203 |   | SFD | 0630 | 0650 |   |   |   | Wed only. First chair moved up, drug must be in by 0650. | OPEN |
| CR-11398 | 11/16/2026 13:15 | Trenton Internal Med | 11/18/2026 | CANCEL | 404 |   | TRN |   |   |   |   |   | Closed Wed for boiler replacement. Back Thu. | OPEN |
| CR-11401 | 11/16/2026 14:58 | Clinical Research | 11/18/2026 | ADD |   | PICK UP | SFD | 1300 | 1400 | 5 | SP | Study kit on dry ice, 1 box | Suite 300. Ready 1300 not before. To Core Lab by 1530. | OPEN |
| CR-11404 | 11/16/2026 16:20 | Dearborn Periop | 11/18/2026 | ADD |   | PICK UP | NOV | 0900 | 1300 | 10 | ML | Loaner instrument trays, 2 sealed cases, 35 lb ea | Novi Receiving has them from 0900. Van OK, hand carry. Deliver Dearborn, see next line. | OPEN |
| CR-11404 | 11/16/2026 16:20 | Dearborn Periop | 11/18/2026 | ADD |   | DELIVER | DBN | 0900 | 1500 | 10 | ML | Loaner instrument trays, 2 sealed cases, 35 lb ea | Dock 2, in by 1500 for Thu first case. OK to cross-dock at MAIN. | OPEN |
| CR-11409 | 11/17/2026 08:33 | East Jefferson HC | 11/18/2026 | TIME | 609 |   | EJF | 1500 | 1600 |   |   |   | Wed only. Closing 1600 for staff meeting, nobody to let you in after. | OPEN |
| CR-11411 | 11/17/2026 09:26 | Blood Bank | 11/18/2026 | ADD |   | DELIVER | DRV | 0700 | 0930 | 10 | BB | 4 u RBC crossmatched, 1 validated cooler | Released at dock 0545. Hand to Downriver blood bank, signature. | OPEN |
| CR-11412 | 11/17/2026 10:04 | New Center BH | 11/18/2026 | ADD |   | PICK UP | NCT | 1330 | 1430 | 5 | SP | Timed lithium draws, 3 tubes | To Core Lab by 1500. | OPEN |

## Drive\_Times\_and\_Sites.xlsx

[Open the file](inputs/Drive_Times_and_Sites.xlsx) · Excel workbook, 13 KB

**Sheet: Drive Times**

| DRIVE TIMES   one-way minutes, dock to dock, off-peak   (telematics median, Aug-Oct 2026) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Same both directions. For peak-hour legs see the desk scheduling standards. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| From \\ To | MAIN | SSC | DBN | MCB | DRV | NOV | EJF | GPT | SCS | RSV | STH | WRN | HMT | NCT | DTN |
| MAIN | 0 | 29 | 20 | 31 | 24 | 40 | 15 | 22 | 24 | 24 | 29 | 23 | 12 | 8 | 8 |
| SSC | 29 | 0 | 20 | 43 | 30 | 22 | 35 | 40 | 41 | 39 | 38 | 36 | 29 | 28 | 30 |
| DBN | 20 | 20 | 0 | 40 | 19 | 33 | 27 | 33 | 35 | 35 | 37 | 32 | 22 | 20 | 20 |
| MCB | 31 | 43 | 40 | 0 | 46 | 47 | 29 | 23 | 20 | 16 | 14 | 17 | 27 | 30 | 33 |
| DRV | 24 | 30 | 19 | 46 | 0 | 43 | 28 | 36 | 38 | 39 | 44 | 38 | 28 | 24 | 22 |
| NOV | 40 | 22 | 33 | 47 | 43 | 0 | 46 | 49 | 49 | 47 | 42 | 43 | 39 | 39 | 42 |
| EJF | 15 | 35 | 27 | 29 | 28 | 46 | 0 | 16 | 19 | 21 | 28 | 21 | 16 | 16 | 15 |
| GPT | 22 | 40 | 33 | 23 | 36 | 49 | 16 | 0 | 10 | 15 | 24 | 17 | 20 | 22 | 22 |
| SCS | 24 | 41 | 35 | 20 | 38 | 49 | 19 | 10 | 0 | 11 | 22 | 15 | 21 | 24 | 25 |
| RSV | 24 | 39 | 35 | 16 | 39 | 47 | 21 | 15 | 11 | 0 | 18 | 10 | 21 | 24 | 26 |
| STH | 29 | 38 | 37 | 14 | 44 | 42 | 28 | 24 | 22 | 18 | 0 | 17 | 25 | 28 | 31 |
| WRN | 23 | 36 | 32 | 17 | 38 | 43 | 21 | 17 | 15 | 10 | 17 | 0 | 19 | 22 | 24 |
| HMT | 12 | 29 | 22 | 27 | 28 | 39 | 16 | 20 | 21 | 21 | 25 | 19 | 0 | 10 | 15 |
| NCT | 8 | 28 | 20 | 30 | 24 | 39 | 16 | 22 | 24 | 24 | 28 | 22 | 10 | 0 | 11 |
| DTN | 8 | 30 | 20 | 33 | 22 | 42 | 15 | 22 | 25 | 26 | 31 | 24 | 15 | 11 | 0 |
| TRY | 29 | 31 | 33 | 23 | 41 | 34 | 31 | 29 | 27 | 24 | 17 | 21 | 25 | 27 | 31 |
| ROY | 26 | 27 | 29 | 26 | 38 | 30 | 29 | 29 | 28 | 25 | 20 | 22 | 23 | 25 | 28 |
| SFD | 23 | 22 | 23 | 30 | 32 | 29 | 27 | 29 | 29 | 27 | 25 | 24 | 20 | 21 | 25 |
| FHL | 33 | 22 | 30 | 36 | 40 | 21 | 37 | 39 | 38 | 35 | 30 | 32 | 30 | 31 | 34 |
| WBL | 35 | 24 | 33 | 37 | 43 | 20 | 40 | 41 | 40 | 37 | 31 | 34 | 33 | 34 | 37 |
| LIV | 34 | 15 | 26 | 43 | 36 | 16 | 39 | 43 | 43 | 42 | 38 | 38 | 33 | 32 | 35 |
| CAN | 36 | 17 | 25 | 51 | 32 | 22 | 42 | 47 | 48 | 47 | 46 | 44 | 37 | 35 | 36 |
| WLD | 31 | 11 | 21 | 46 | 29 | 23 | 38 | 43 | 44 | 43 | 41 | 39 | 32 | 30 | 32 |
| RDF | 25 | 12 | 17 | 39 | 27 | 25 | 31 | 36 | 37 | 35 | 34 | 32 | 25 | 24 | 26 |
| NWD | 21 | 19 | 18 | 33 | 28 | 28 | 26 | 30 | 31 | 30 | 29 | 27 | 20 | 19 | 22 |
| LVN | 18 | 25 | 22 | 28 | 30 | 33 | 22 | 25 | 25 | 24 | 24 | 21 | 15 | 16 | 20 |
| SWD | 12 | 27 | 16 | 35 | 20 | 39 | 19 | 26 | 28 | 29 | 33 | 27 | 17 | 13 | 11 |
| ALP | 22 | 24 | 12 | 43 | 15 | 37 | 28 | 35 | 37 | 38 | 40 | 35 | 25 | 22 | 22 |
| LPK | 22 | 26 | 14 | 43 | 12 | 39 | 27 | 34 | 36 | 37 | 40 | 35 | 25 | 22 | 20 |
| TAY | 28 | 26 | 19 | 50 | 16 | 38 | 34 | 41 | 43 | 44 | 46 | 41 | 31 | 28 | 27 |
| TRN | 31 | 32 | 24 | 53 | 16 | 45 | 35 | 42 | 45 | 46 | 50 | 44 | 34 | 31 | 29 |

… (more columns in the original file)

**Sheet: Sites**

| Code | Site | Address | City | ZIP | Front desk / dock phone | Access |
|---|---|---|---|---|---|---|
| MAIN | Strathmoor Main Hospital - Courier Dock / Core Lab / Central Pharmacy / Blood Bank | 3950 Brush St, Dock C | Detroit | 48201 | 313-555-0100 | Dock C, badge reader. Core Lab window 24 hr. |
| SSC | Support Services Center (sterile processing, linen, supply, biomed) | 31780 Enterprise Dr | Livonia | 48150 | 734-555-0142 | SPD dock at rear. Front office for mail and small parts. |
| DBN | Strathmoor Dearborn Hospital | 18400 Rotunda Dr, Dock 2 | Dearborn | 48124 | 313-555-0118 | Dock 2. Lab on LL. |
| MCB | Strathmoor Macomb Hospital | 38200 Garfield Rd, Receiving | Clinton Twp | 48038 | 586-555-0120 | Receiving off Garfield. No idling at dock. |
| DRV | Strathmoor Downriver Hospital | 2260 Biddle Ave, Dock A | Wyandotte | 48192 | 734-555-0116 | Dock A. 12 ft 6 clearance. |
| NOV | Strathmoor Novi Hospital | 47100 W Ten Mile Rd, Receiving | Novi | 48374 | 248-555-0125 | Receiving, west side. |
| EJF | East Jefferson Health Center | 11900 E Jefferson Ave | Detroit | 48214 | 313-555-0158 | Lockbox, key ring D |
| GPT | Grosse Pointe Family Medicine | 20175 Mack Ave | Grosse Pointe Woods | 48236 | 313-555-0159 | Suite entrance off lot |
| SCS | St. Clair Shores Internal Medicine | 24800 Harper Ave | St. Clair Shores | 48080 | 586-555-0160 | Lockbox, key ring C |
| RSV | Roseville Pediatrics | 28125 Gratiot Ave | Roseville | 48066 | 586-555-0161 | Front desk |
| STH | Sterling Heights Medical Center | 38600 Van Dyke Ave | Sterling Heights | 48312 | 586-555-0162 | Rear door, buzz in |
| WRN | Warren Family Health | 27450 Schoenherr Rd | Warren | 48088 | 586-555-0163 | Lockbox, key ring D |
| HMT | Hamtramck Community Clinic | 9510 Joseph Campau St | Hamtramck | 48212 | 313-555-0164 | Suite entrance off lot |
| NCT | New Center Behavioral Health | 6120 Second Ave | Detroit | 48202 | 313-555-0165 | Lockbox, key ring C |
| DTN | Strathmoor Corporate Offices | 615 Shelby St, Mailroom LL | Detroit | 48226 | 313-555-0166 | Mailroom, lower level |
| TRY | Troy Infusion &amp; Specialty Pavilion | 2855 Livernois Rd | Troy | 48083 | 248-555-0167 | Rear door, buzz in |
| ROY | Royal Oak Women's Health | 3301 Coolidge Hwy | Royal Oak | 48073 | 248-555-0168 | Lockbox, key ring D |
| SFD | Southfield Medical Offices | 22250 Providence Pkwy | Southfield | 48075 | 248-555-0169 | Suite entrance off lot |
| FHL | Farmington Hills Internal Medicine | 30055 Northwestern Hwy | Farmington Hills | 48334 | 248-555-0170 | Lockbox, key ring C |
| WBL | West Bloomfield Allergy &amp; Dermatology | 6700 Orchard Lake Rd | West Bloomfield | 48322 | 248-555-0171 | Front desk |
| LIV | Livonia Family Medicine | 37595 Seven Mile Rd | Livonia | 48152 | 734-555-0172 | Rear door, buzz in |
| CAN | Canton Health Center | 42180 Ford Rd | Canton | 48187 | 734-555-0173 | Lockbox, key ring D |
| WLD | Westland Pediatrics | 35600 Warren Rd | Westland | 48185 | 734-555-0174 | Suite entrance off lot |
| RDF | Redford Family Medicine | 25905 Plymouth Rd | Redford | 48239 | 313-555-0175 | Lockbox, key ring C |
| NWD | Northwest Detroit Health Center | 18610 Grand River Ave | Detroit | 48223 | 313-555-0176 | Front desk |
| LVN | Livernois Family Medicine | 19030 Livernois Ave | Detroit | 48221 | 313-555-0177 | Rear door, buzz in |
| SWD | Southwest Community Clinic | 5640 W Vernor Hwy | Detroit | 48209 | 313-555-0178 | Lockbox, key ring D |
| ALP | Allen Park Cancer &amp; Infusion Center | 15300 Southfield Rd | Allen Park | 48101 | 313-555-0179 | Suite entrance off lot |
| LPK | Lincoln Park Dialysis | 3680 Dix Hwy | Lincoln Park | 48146 | 313-555-0180 | Lockbox, key ring C |
| TAY | Taylor Family Health | 22700 Eureka Rd | Taylor | 48180 | 734-555-0181 | Front desk |
| TRN | Trenton Internal Medicine | 2985 West Rd | Trenton | 48183 | 734-555-0182 | Rear door, buzz in |

## Roster\_and\_Fleet\_Wk47.xlsx

[Open the file](inputs/Roster_and_Fleet_Wk47.xlsx) · Excel workbook, 8 KB

**Sheet: Roster WE 11-21**

| COURIER ROSTER   Week of 11/16/2026   (posted 11/13, upd 11/16) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Courier | Emp # | Bid | Bid shift | Mon 11/16 | Tue 11/17 | Wed 11/18 | Thu 11/19 | Fri 11/20 | Remarks |
| Nathan Williamson | 40718 | R1 | 0600-1430 | R1 | R1 | R1 | R1 | R1 |   |
| Peter Griffin | 38255 | R2 | 0530-1400 | R2 | R2 | R2 | R2 | R2 |   |
| Donald Le | 36902 | R3 | 0600-1430 | R3 | R3 | R3 | R3 | R3 | Backup for R5 |
| Walter Phillips | 29417 | R4 | 0530-1400 | PTO | PTO | PTO | PTO | PTO | Deer camp, back 11/23 |
| George Wood | 31166 | R5 | 0430-1300 | R5 | R5 | R5 | R5 | R5 |   |
| Mason Howell | 42093 | R6 | 1130-2000 | R6 | R6 | R6 | R6 | R6 |   |
| Hiroshi Hernandez | 41580 | R7 | 1200-2030 | R7 | R7 | R7 | R7 | R7 |   |
| Kai Estrada | 43361 | Float | as assigned | R4 | R4 | R4 | R4 | R4 | Covering Walter, works 0530-1400 all week |
| Shifts are 8.5 hours including 30 min unpaid lunch. |   |   |   |   |   |   |   |   |   |

**Sheet: Qualifications**

| COURIER QUALIFICATIONS   as of 11/02/2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Courier | Specimen / DG (exp) | Cold chain &amp; pharmacy badge | Box truck &amp; liftgate | DOT med card (exp) | Note |
| Nathan Williamson | 06/2027 | No | No |   |   |
| Peter Griffin | 03/2027 | Yes | No |   |   |
| Donald Le | 09/2027 | No | Yes | 05/2027 |   |
| Walter Phillips | 01/2028 | Yes | No |   |   |
| George Wood | 11/2027 | No | Yes | 08/2027 |   |
| Mason Howell | 04/2028 | No | No |   | Badge class booked 12/08 |
| Hiroshi Hernandez | 02/2028 | Yes | No |   |   |
| Kai Estrada | 08/2028 | Yes | No |   | Liftgate training Jan |

**Sheet: Fleet**

| COURIER FLEET STATUS   11/17/2026 0930 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Unit | Type | Normal run | Powered cooler | Liftgate | Status | Remarks |
| V-412 | Transit 250 cargo van | R2 | Yes | No | In service |   |
| V-414 | Transit 250 cargo van | R4 | Yes | No | In service |   |
| V-415 | Transit 250 cargo van | R7 | Yes | No | OUT | Front brakes and rotor, at Fleet Garage, due back Fri 11/20 |
| V-418 | Transit Connect | R1 | No | No | In service |   |
| V-419 | Transit Connect | R3 | No | No | In service |   |
| V-421 | Transit Connect | R6 | No | No | In service | PM due 12/01 |
| V-423 | Transit Connect | Spare | No | No | In service | Hiroshi used Tue 11/17 |
| B-07 | Isuzu NPR 16 ft box | R5 | No | Yes | In service | Hospital and SSC docks only |

## Route\_Book\_WED\_Rev\_2026-10-05.xlsx

[Open the file](inputs/Route_Book_WED_Rev_2026-10-05.xlsx) · Excel workbook, 25 KB

**Sheet: INDEX**

| STRATHMOOR HEALTH SYSTEM   Courier &amp; Logistics |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| STANDING ROUTE BOOK   WEDNESDAY   Rev. 10/05/2026 |   |   |   |   |   |   |   |   |   |   |
| Times are 24-hour. Planned times use the Drive Times table and the desk scheduling standards. |   |   |   |   |   |   |   |   |   |   |
| Run | Route | Bid courier | Unit | Clock in | Leave dock | Lunch start | Last back at dock | Clock out | Stops | Standby (min) |
| R1 | East / Macomb AM | Nathan Williamson | V-418 | 06:00 | 06:15 | 09:30 | 12:29 | 14:30 | 11 | 91 |
| R2 | Oakland AM | Peter Griffin | V-412 | 05:30 | 05:45 | 08:56 | 11:06 | 14:00 | 9 | 144 |
| R3 | West Wayne AM | Donald Le | V-419 | 06:00 | 06:15 | 09:31 | 11:37 | 14:30 | 9 | 143 |
| R4 | Downriver AM | Walter Phillips | V-414 | 05:30 | 05:45 | 08:45 | 10:27 | 14:00 | 8 | 183 |
| R5 | Box Truck | George Wood | B-07 | 04:30 | 04:45 | 08:20 | 12:12 | 13:00 | 8 | 18 |
| R6 | East / North PM | Mason Howell | V-421 | 11:30 | 11:45 | 15:10 | 18:36 | 20:00 | 12 | 54 |
| R7 | West / South PM | Hiroshi Hernandez | V-415 | 12:00 | 12:15 | 15:03 | 19:58 | 20:30 | 12 | 2 |
|   |   |   |   |   |   |   |   | Total | 69 |   |
| Carry codes |   |   |   |   |   |   |   |   |   |   |
| SP | Lab specimens for Core Lab |   |   |   |   |   |   |   |   |   |
| RX | Compounded infusion, cold chain, signature |   |   |   |   |   |   |   |   |   |
| BB | Blood Bank product, cold chain, signature |   |   |   |   |   |   |   |   |   |
| VX | Vaccine, cold chain |   |   |   |   |   |   |   |   |   |
| CC | Case carts / wheeled equipment, liftgate truck |   |   |   |   |   |   |   |   |   |
| ML | Mail, records, parts |   |   |   |   |   |   |   |   |   |
| Standing stop numbers stay with the stop if it moves to another run. |   |   |   |   |   |   |   |   |   |   |
| DOCK and STANDBY lines are not stops. Standby = dock time from last return to 15 min before clock out. |   |   |   |   |   |   |   |   |   |   |

**Sheet: R1**

| STRATHMOOR HEALTH SYSTEM   Courier &amp; Logistics |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RUN SHEET   R1   East / Macomb AM   WEDNESDAY (standing) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Courier:  Nathan Williamson        Unit:  V-418        Clock in:  0600        Clock out:  1430 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Seq | Stop # | Arrive | Depart | Site | Location | Drop off / pick up | Window | On-site min | Carry | Note | Actual arr | Actual dep | Init |
|   | DOCK | 06:00 | 06:15 | MAIN | Courier Dock C | Clock in, pre-trip, load |   |   |   |   |   |   |   |
| 1 | 101 | 06:46 | 06:56 | MCB | Strathmoor Macomb Hospital, Clinton Twp | Drop inter-lab tote, mail. PU lab send-outs, micro plates | 0630-0800 | 10 | SP | Receiving desk, not ED entrance |   |   |   |
| 2 | 102 | 07:12 | 07:17 | RSV | Roseville Pediatrics, Roseville | Drop supply tote, mail. PU overnight specimens | 0700-0930 | 5 | SP | Lockbox, side door |   |   |   |
| 3 | 103 | 07:28 | 07:33 | SCS | St. Clair Shores Internal Medicine, St. Clair Shores | Drop supply tote, mail. PU overnight specimens | 0700-0930 | 5 | SP | Lockbox |   |   |   |
| 4 | 104 | 07:43 | 07:48 | GPT | Grosse Pointe Family Medicine, Grosse Pointe Woods | Drop supply tote, mail. PU overnight specimens | 0700-0930 | 5 | SP | Lockbox |   |   |   |
| 5 | 105 | 08:09 | 08:14 | EJF | East Jefferson Health Center, Detroit | Drop supply tote, mail. PU overnight specimens | 0700-0930 | 5 | SP | Ring bell before 0800 |   |   |   |
|   | DOCK | 08:34 | 08:49 | MAIN | Courier Dock C | Unload to Core Lab, reload |   |   |   |   |   |   |   |
| 6 | 106 | 09:01 | 09:06 | HMT | Hamtramck Community Clinic, Hamtramck | Drop Rx tote, mail. PU morning draws | 0900-1300 | 5 | SP |   |   |   |   |
| 7 | 107 | 09:25 | 09:30 | WRN | Warren Family Health, Warren | Drop Rx tote, mail. PU morning draws | 0900-1300 | 5 | SP |   |   |   |   |
|   | LUNCH | 09:30 | 10:00 | WRN | Warren Family Health | 30 min unpaid |   |   |   |   |   |   |   |
| 8 | 108 | 10:17 | 10:22 | STH | Sterling Heights Medical Center, Sterling Heights | Drop Rx tote, mail. PU morning draws, rad CDs | 0900-1300 | 5 | SP | Suite 110 and Suite 240 |   |   |   |
|   | DOCK | 10:51 | 11:06 | MAIN | Courier Dock C | Unload to Core Lab, reload |   |   |   |   |   |   |   |
| 9 | 110 | 11:14 | 11:19 | NCT | New Center Behavioral Health, Detroit | Drop Rx tote (signature), mail. PU drug screens | 1000-1430 | 5 | SP | Chain-of-custody form |   |   |   |
| 10 | 109 | 11:30 | 11:40 | DTN | Strathmoor Corporate Offices, Detroit | Drop / PU interoffice mail, deposit bag | 1000-1430 | 10 | ML | Deposit bag is signature only |   |   |   |
| 11 | 111 | 12:02 | 12:07 | GPT | Grosse Pointe Family Medicine, Grosse Pointe Woods | Drop records bin. PU midday draws | 1200-1430 | 5 | SP |   |   |   |   |
|   | STANDBY | 12:29 | 14:15 | MAIN | Courier Dock C | Unload to Core Lab. Dock standby / STATs |   |   |   |   |   |   |   |
|   | DOCK | 14:15 | 14:30 | MAIN | Courier Dock C | Post-trip, fuel, clock out |   |   |   |   |   |   |   |
| Rev. 10/05/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: R2**

| STRATHMOOR HEALTH SYSTEM   Courier &amp; Logistics |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RUN SHEET   R2   Oakland AM   WEDNESDAY (standing) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Courier:  Peter Griffin        Unit:  V-412        Clock in:  0530        Clock out:  1400 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Seq | Stop # | Arrive | Depart | Site | Location | Drop off / pick up | Window | On-site min | Carry | Note | Actual arr | Actual dep | Init |
|   | DOCK | 05:30 | 05:45 | MAIN | Courier Dock C | Clock in, pre-trip, load |   |   |   |   |   |   |   |
| 1 | 201 | 06:14 | 06:24 | TRY | Troy Infusion &amp; Specialty Pavilion, Troy | Deliver compounded infusions. PU overnight specimens | 0600-0730 | 10 | RX, SP | Hand to infusion RN, signature |   |   |   |
| 2 | 202 | 06:36 | 06:41 | ROY | Royal Oak Women's Health, Royal Oak | Drop supply tote, mail. PU overnight specimens | 0630-0930 | 5 | SP | Lockbox |   |   |   |
| 3 | 203 | 06:55 | 07:05 | SFD | Southfield Medical Offices, Southfield | Deliver compounded infusions. PU overnight specimens | 0630-0845 | 10 | RX, SP | 3rd fl infusion, signature |   |   |   |
| 4 | 204 | 07:18 | 07:23 | LVN | Livernois Family Medicine, Detroit | Drop supply tote, mail. PU overnight specimens | 0700-1000 | 5 | SP |   |   |   |   |
|   | DOCK | 07:46 | 08:01 | MAIN | Courier Dock C | Unload to Core Lab, reload |   |   |   |   |   |   |   |
| 5 | 207 | 08:46 | 08:56 | NOV | Strathmoor Novi Hospital, Novi | Drop inter-lab tote, mail. PU lab send-outs | 0830-1300 | 10 | SP | Receiving |   |   |   |
|   | LUNCH | 08:56 | 09:26 | NOV | Strathmoor Novi Hospital | 30 min unpaid |   |   |   |   |   |   |   |
| 6 | 206 | 09:46 | 09:51 | WBL | West Bloomfield Allergy &amp; Dermatology, West Bloomfield | Drop Rx tote, mail. PU biopsies, morning draws | 0900-1300 | 5 | SP | Biopsies upright in rack |   |   |   |
| 7 | 205 | 10:01 | 10:06 | FHL | Farmington Hills Internal Medicine, Farmington Hills | Drop Rx tote, mail. PU morning draws | 0900-1300 | 5 | SP |   |   |   |   |
| 8 | 208 | 10:25 | 10:30 | SFD | Southfield Medical Offices, Southfield | Drop Rx tote. PU morning draws | 1000-1200 | 5 | SP | Suites 100, 300 |   |   |   |
| 9 | 209 | 10:43 | 10:48 | LVN | Livernois Family Medicine, Detroit | Drop Rx tote. PU midday draws | 1030-1330 | 5 | SP |   |   |   |   |
|   | STANDBY | 11:06 | 13:45 | MAIN | Courier Dock C | Unload to Core Lab. Dock standby / STATs |   |   |   |   |   |   |   |
|   | DOCK | 13:45 | 14:00 | MAIN | Courier Dock C | Post-trip, fuel, clock out |   |   |   |   |   |   |   |
| Rev. 10/05/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: R3**

| STRATHMOOR HEALTH SYSTEM   Courier &amp; Logistics |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RUN SHEET   R3   West Wayne AM   WEDNESDAY (standing) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Courier:  Donald Le        Unit:  V-419        Clock in:  0600        Clock out:  1430 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Seq | Stop # | Arrive | Depart | Site | Location | Drop off / pick up | Window | On-site min | Carry | Note | Actual arr | Actual dep | Init |
|   | DOCK | 06:00 | 06:15 | MAIN | Courier Dock C | Clock in, pre-trip, load |   |   |   |   |   |   |   |
| 1 | 301 | 06:36 | 06:41 | NWD | Northwest Detroit Health Center, Detroit | Drop supply tote, mail. PU overnight specimens | 0630-0930 | 5 | SP | Lockbox |   |   |   |
| 2 | 302 | 06:55 | 07:00 | RDF | Redford Family Medicine, Redford | Drop supply tote, mail. PU overnight specimens | 0645-0930 | 5 | SP | Lockbox |   |   |   |
| 3 | 303 | 07:23 | 07:28 | LIV | Livonia Family Medicine, Livonia | Drop supply tote, mail. PU overnight specimens | 0700-1000 | 5 | SP |   |   |   |   |
| 4 | 304 | 07:52 | 07:57 | CAN | Canton Health Center, Canton | Drop supply tote, mail. PU overnight specimens | 0700-1000 | 5 | SP |   |   |   |   |
| 5 | 305 | 08:10 | 08:15 | WLD | Westland Pediatrics, Westland | Drop supply tote, mail. PU overnight specimens | 0700-1000 | 5 | SP |   |   |   |   |
| 6 | 306 | 08:41 | 08:51 | DBN | Strathmoor Dearborn Hospital, Dearborn | Drop inter-lab tote, mail. PU lab send-outs | 0800-1130 | 10 | SP | Dock 2 |   |   |   |
|   | DOCK | 09:16 | 09:31 | MAIN | Courier Dock C | Unload to Core Lab, reload |   |   |   |   |   |   |   |
|   | LUNCH | 09:31 | 10:01 | MAIN | Courier Dock C | 30 min unpaid |   |   |   |   |   |   |   |
| 7 | 307 | 10:30 | 10:40 | SSC | Support Services Center, Livonia | Drop / PU interoffice mail, biomed small parts | 1000-1400 | 10 | ML | Any courier; front office, not the SPD dock |   |   |   |
| 8 | 309 | 10:52 | 10:57 | RDF | Redford Family Medicine, Redford | Drop Rx tote. PU midday draws | 1030-1500 | 5 | SP |   |   |   |   |
| 9 | 308 | 11:11 | 11:16 | NWD | Northwest Detroit Health Center, Detroit | Drop Rx tote. PU midday draws | 1100-1500 | 5 | SP |   |   |   |   |
|   | STANDBY | 11:37 | 14:15 | MAIN | Courier Dock C | Unload to Core Lab. Dock standby / STATs |   |   |   |   |   |   |   |
|   | DOCK | 14:15 | 14:30 | MAIN | Courier Dock C | Post-trip, fuel, clock out |   |   |   |   |   |   |   |
| Rev. 10/05/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: R4**

| STRATHMOOR HEALTH SYSTEM   Courier &amp; Logistics |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RUN SHEET   R4   Downriver AM   WEDNESDAY (standing) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Courier:  Walter Phillips        Unit:  V-414        Clock in:  0530        Clock out:  1400 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Seq | Stop # | Arrive | Depart | Site | Location | Drop off / pick up | Window | On-site min | Carry | Note | Actual arr | Actual dep | Init |
|   | DOCK | 05:30 | 05:45 | MAIN | Courier Dock C | Clock in, pre-trip, load |   |   |   |   |   |   |   |
| 1 | 401 | 06:07 | 06:17 | ALP | Allen Park Cancer &amp; Infusion Center, Allen Park | Deliver compounded infusions. PU overnight specimens | 0600-0730 | 10 | RX, SP | Hand to infusion RN, signature |   |   |   |
| 2 | 402 | 06:26 | 06:31 | LPK | Lincoln Park Dialysis, Lincoln Park | Drop supply tote. PU pre-dialysis labs | 0600-0900 | 5 | SP | First shift on at 0530 |   |   |   |
| 3 | 403 | 06:47 | 06:52 | TAY | Taylor Family Health, Taylor | Drop supply tote, mail. PU overnight specimens | 0645-0930 | 5 | SP | Lockbox |   |   |   |
| 4 | 404 | 07:08 | 07:13 | TRN | Trenton Internal Medicine, Trenton | Drop supply tote, mail. PU overnight specimens | 0700-1000 | 5 | SP | Lockbox |   |   |   |
| 5 | 405 | 07:34 | 07:44 | DRV | Strathmoor Downriver Hospital, Wyandotte | Drop inter-lab tote, mail. PU lab send-outs | 0700-0930 | 10 | SP | Dock A |   |   |   |
|   | DOCK | 08:13 | 08:28 | MAIN | Courier Dock C | Unload to Core Lab, reload |   |   |   |   |   |   |   |
| 6 | 406 | 08:40 | 08:45 | SWD | Southwest Community Clinic, Detroit | Drop Rx tote, mail. PU morning draws | 0800-1200 | 5 | SP |   |   |   |   |
|   | LUNCH | 08:45 | 09:15 | SWD | Southwest Community Clinic | 30 min unpaid |   |   |   |   |   |   |   |
| 7 | 408 | 09:33 | 09:38 | ALP | Allen Park Cancer &amp; Infusion Center, Allen Park | Drop supply tote. PU midday draws | 0930-1330 | 5 | SP |   |   |   |   |
| 8 | 407 | 09:53 | 10:03 | DRV | Strathmoor Downriver Hospital, Wyandotte | Drop Rx tote. PU lab send-outs, path blocks | 0930-1330 | 10 | SP | Dock A |   |   |   |
|   | STANDBY | 10:27 | 13:45 | MAIN | Courier Dock C | Unload to Core Lab. Dock standby / STATs |   |   |   |   |   |   |   |
|   | DOCK | 13:45 | 14:00 | MAIN | Courier Dock C | Post-trip, fuel, clock out |   |   |   |   |   |   |   |
| Rev. 10/05/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: R5**

| STRATHMOOR HEALTH SYSTEM   Courier &amp; Logistics |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RUN SHEET   R5   Box Truck   WEDNESDAY (standing) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Courier:  George Wood        Unit:  B-07        Clock in:  0430        Clock out:  1300 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Seq | Stop # | Arrive | Depart | Site | Location | Drop off / pick up | Window | On-site min | Carry | Note | Actual arr | Actual dep | Init |
|   | DOCK | 04:30 | 04:45 | MAIN | Courier Dock C | Clock in, pre-trip, load |   |   |   |   |   |   |   |
| 1 | 501 | 05:14 | 05:34 | SSC | Support Services Center, Livonia | Load clean case carts, linen | 0500-0545 | 20 | CC | SPD dock |   |   |   |
| 2 | 502 | 05:54 | 06:09 | DBN | Strathmoor Dearborn Hospital, Dearborn | Drop 4 clean case carts, PU soiled | 0530-0630 | 15 | CC | First cases 0730, carts in by 0630 |   |   |   |
| 3 | 503 | 06:28 | 06:43 | DRV | Strathmoor Downriver Hospital, Wyandotte | Drop 3 clean case carts, PU soiled | 0600-0715 | 15 | CC | First cases 0800, carts in by 0715 |   |   |   |
| 4 | 504 | 07:13 | 07:38 | SSC | Support Services Center, Livonia | Unload soiled, load clean round 2 | 0700-1000 | 25 | CC | SPD dock |   |   |   |
| 5 | 505 | 08:05 | 08:20 | NOV | Strathmoor Novi Hospital, Novi | Drop 3 clean case carts, linen, PU soiled | 0800-1030 | 15 | CC |   |   |   |   |
|   | LUNCH | 08:20 | 08:50 | NOV | Strathmoor Novi Hospital | 30 min unpaid |   |   |   |   |   |   |   |
| 6 | 506 | 09:17 | 09:42 | SSC | Support Services Center, Livonia | Unload soiled, load clean round 3 | 0900-1300 | 25 | CC | SPD dock |   |   |   |
| 7 | 507 | 10:25 | 10:40 | MCB | Strathmoor Macomb Hospital, Clinton Twp | Drop 4 clean case carts, linen, PU soiled | 1000-1300 | 15 | CC |   |   |   |   |
| 8 | 508 | 11:23 | 11:43 | SSC | Support Services Center, Livonia | Unload soiled, return empties | 1100-1400 | 20 | CC | SPD dock |   |   |   |
|   | STANDBY | 12:12 | 12:45 | MAIN | Courier Dock C | Unload to Core Lab. Dock standby / STATs |   |   |   |   |   |   |   |
|   | DOCK | 12:45 | 13:00 | MAIN | Courier Dock C | Post-trip, fuel, clock out |   |   |   |   |   |   |   |
| Rev. 10/05/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: R6**

| STRATHMOOR HEALTH SYSTEM   Courier &amp; Logistics |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RUN SHEET   R6   East / North PM   WEDNESDAY (standing) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Courier:  Mason Howell        Unit:  V-421        Clock in:  1130        Clock out:  2000 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Seq | Stop # | Arrive | Depart | Site | Location | Drop off / pick up | Window | On-site min | Carry | Note | Actual arr | Actual dep | Init |
|   | DOCK | 11:30 | 11:45 | MAIN | Courier Dock C | Clock in, pre-trip, load |   |   |   |   |   |   |   |
| 1 | 601 | 12:11 | 12:16 | ROY | Royal Oak Women's Health, Royal Oak | Drop Rx tote. PU midday draws, Pap vials | 1200-1500 | 5 | SP |   |   |   |   |
| 2 | 602 | 12:28 | 12:33 | TRY | Troy Infusion &amp; Specialty Pavilion, Troy | Drop Rx tote. PU midday draws | 1200-1500 | 5 | SP |   |   |   |   |
| 3 | 603 | 12:52 | 12:57 | SFD | Southfield Medical Offices, Southfield | Drop records bin. PU midday draws | 1200-1500 | 5 | SP |   |   |   |   |
|   | DOCK | 13:20 | 13:35 | MAIN | Courier Dock C | Unload to Core Lab, reload |   |   |   |   |   |   |   |
| 4 | 604 | 14:04 | 14:09 | STH | Sterling Heights Medical Center, Sterling Heights | PU afternoon draws | 1400-1700 | 5 | SP |   |   |   |   |
| 5 | 605 | 14:23 | 14:33 | MCB | Strathmoor Macomb Hospital, Clinton Twp | Drop inter-lab tote. PU lab send-outs | 1400-1800 | 10 | SP | Receiving desk |   |   |   |
| 6 | 606 | 14:49 | 14:54 | RSV | Roseville Pediatrics, Roseville | PU afternoon draws, mail | 1430-1730 | 5 | SP |   |   |   |   |
| 7 | 607 | 15:05 | 15:10 | SCS | St. Clair Shores Internal Medicine, St. Clair Shores | PU afternoon draws, mail | 1500-1730 | 5 | SP |   |   |   |   |
|   | LUNCH | 15:10 | 15:40 | SCS | St. Clair Shores Internal Medicine | 30 min unpaid |   |   |   |   |   |   |   |
| 8 | 608 | 15:50 | 15:55 | GPT | Grosse Pointe Family Medicine, Grosse Pointe Woods | PU afternoon draws, mail | 1500-1730 | 5 | SP |   |   |   |   |
| 9 | 609 | 16:16 | 16:21 | EJF | East Jefferson Health Center, Detroit | PU afternoon draws, mail | 1530-1800 | 5 | SP |   |   |   |   |
|   | DOCK | 16:41 | 16:56 | MAIN | Courier Dock C | Unload to Core Lab, reload |   |   |   |   |   |   |   |
| 10 | 612 | 17:19 | 17:24 | LVN | Livernois Family Medicine, Detroit | PU end-of-day draws, mail | 1630-1900 | 5 | SP | Lockbox after 1800 |   |   |   |
| 11 | 611 | 17:50 | 17:55 | WRN | Warren Family Health, Warren | PU end-of-day draws | 1630-1900 | 5 | SP | Lockbox after 1800 |   |   |   |
| 12 | 610 | 18:19 | 18:24 | HMT | Hamtramck Community Clinic, Hamtramck | PU end-of-day draws | 1630-1900 | 5 | SP | Lockbox after 1800 |   |   |   |
|   | STANDBY | 18:36 | 19:45 | MAIN | Courier Dock C | Unload to Core Lab. Dock standby / STATs |   |   |   |   |   |   |   |
|   | DOCK | 19:45 | 20:00 | MAIN | Courier Dock C | Post-trip, fuel, clock out |   |   |   |   |   |   |   |
| Rev. 10/05/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: R7**

| STRATHMOOR HEALTH SYSTEM   Courier &amp; Logistics |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RUN SHEET   R7   West / South PM   WEDNESDAY (standing) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Courier:  Hiroshi Hernandez        Unit:  V-415        Clock in:  1200        Clock out:  2030 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Seq | Stop # | Arrive | Depart | Site | Location | Drop off / pick up | Window | On-site min | Carry | Note | Actual arr | Actual dep | Init |
|   | DOCK | 12:00 | 12:15 | MAIN | Courier Dock C | Clock in, pre-trip, load |   |   |   |   |   |   |   |
| 1 | 701 | 12:35 | 12:45 | DBN | Strathmoor Dearborn Hospital, Dearborn | Drop Rx tote. PU lab send-outs, slides | 1230-1500 | 10 | SP | Dock 2 |   |   |   |
| 2 | 702 | 13:01 | 13:06 | SWD | Southwest Community Clinic, Detroit | PU midday draws, mail | 1300-1600 | 5 | SP |   |   |   |   |
| 3 | 705 | 13:30 | 13:35 | TAY | Taylor Family Health, Taylor | PU afternoon draws, mail | 1330-1700 | 5 | SP |   |   |   |   |
| 4 | 704 | 13:51 | 14:01 | DRV | Strathmoor Downriver Hospital, Wyandotte | Drop inter-lab tote. PU lab send-outs | 1345-1700 | 10 | SP | Dock A |   |   |   |
| 5 | 703 | 14:16 | 14:26 | ALP | Allen Park Cancer &amp; Infusion Center, Allen Park | PU afternoon draws, empty infusion totes | 1400-1630 | 10 | SP |   |   |   |   |
|   | DOCK | 14:48 | 15:03 | MAIN | Courier Dock C | Unload to Core Lab, reload |   |   |   |   |   |   |   |
|   | LUNCH | 15:03 | 15:33 | MAIN | Courier Dock C | 30 min unpaid |   |   |   |   |   |   |   |
| 6 | 707 | 16:11 | 16:16 | FHL | Farmington Hills Internal Medicine, Farmington Hills | PU end-of-day draws, mail | 1600-1830 | 5 | SP |   |   |   |   |
| 7 | 708 | 16:42 | 16:52 | NOV | Strathmoor Novi Hospital, Novi | Drop inter-lab tote. PU lab send-outs | 1600-1900 | 10 | SP | Receiving |   |   |   |
| 8 | 709 | 17:13 | 17:18 | LIV | Livonia Family Medicine, Livonia | PU end-of-day draws | 1600-1900 | 5 | SP | Lockbox after 1730 |   |   |   |
| 9 | 710 | 17:42 | 17:47 | CAN | Canton Health Center, Canton | PU end-of-day draws | 1600-1900 | 5 | SP | Lockbox after 1730 |   |   |   |
| 10 | 711 | 18:00 | 18:05 | WLD | Westland Pediatrics, Westland | PU end-of-day draws | 1600-1930 | 5 | SP | Lockbox after 1730 |   |   |   |
| 11 | 706 | 18:27 | 18:32 | NWD | Northwest Detroit Health Center, Detroit | PU end-of-day draws | 1600-1930 | 5 | SP | Lockbox after 1700 |   |   |   |
|   | DOCK | 18:53 | 19:08 | MAIN | Courier Dock C | Unload to Core Lab, reload |   |   |   |   |   |   |   |
| 12 | 712 | 19:28 | 19:38 | DBN | Strathmoor Dearborn Hospital, Dearborn | Drop inter-lab tote. PU evening lab send-outs | 1700-2000 | 10 | SP | Dock 2 |   |   |   |
|   | STANDBY | 19:58 | 20:15 | MAIN | Courier Dock C | Unload to Core Lab. Dock standby / STATs |   |   |   |   |   |   |   |
|   | DOCK | 20:15 | 20:30 | MAIN | Courier Dock C | Post-trip, fuel, clock out |   |   |   |   |   |   |   |
| Rev. 10/05/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |
