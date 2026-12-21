# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MR-07\_Robot\_Service\_Records.docx

[Open the file](inputs/MR-07_Robot_Service_Records.docx) · Word document, 38 KB

#### MR-07 Robot and Automation Service Records

| Rev D                             | Effective 03/03/25               | Owner: Maintenance  | Approved: B. Mills, Quality    |
|-----------------------------------|----------------------------------|---------------------|--------------------------------|
| Record: Robot_Service_Record.xlsx | Covers: R-01 to R-05, C-01, S-01 | Form: MR-07A ticket | Keep: life of asset plus 3 yrs |

##### 1. Service Log

- One running log. Post in ticket order and carry the line numbers on. One line per asset per ticket, so a ticket with two assets gets two lines under the same ticket number. A voided ticket gets one VOID line so every number is accounted for.

- Date is the day the work was finished. PM credit runs from that date and that meter.

- Meter comes off the ticket, source T. If the ticket has none, use the Monday reading for that week, source M.

- Down hrs is time from production stopped to back in production, counting plant production hours only: Monday to Friday 06:00 to 22:00, not holidays or shutdown. Count straight through breaks. Nearest quarter hour. If the ticket shows none lost, enter 0. Charge it to the asset that failed, not to the ones waiting on it.

- Labor hrs is our own people. Vendor visits go on our ticket number, with the vendor report number in Work done.

- Parts by stock number and quantity. Grease, oil, sealant and tape are not tracked.

- Use the types and fail codes on the Codes tab.

##### 2. PM credit

- Credit a PM line only when the whole task, as worded on the PM Schedule, has been done. It does not matter whether it was done as a PM or during a repair.

- If only part of the task was done, log what was done, leave Last done alone, and carry the rest as an open item.

- Next due is the earlier of calendar and projected meter date. The sheet works this out from Last done, the Meters tab and the run rate.

##### 3. Backups

- Take a full backup after any change to program, parameters, payload, mastering or rev counters, before the asset goes back to production. Put the file name in Work done and the newest one on the Assets tab.

- Any full backup counts as the backup PM.

##### 4. Corrections

- A posted line is never changed or deleted. Post a COR line on the day you find it, under the original ticket number and the right asset. Give the line number being corrected, what it said and what is right. Leave labor, parts and down hours blank.

- Then put the PM Schedule right for every asset the mistake touched.

##### 5. Meters and run rate

- Read every meter Monday at first shift and enter it on the Meters tab, with RUN or SHUTDOWN for the week just ended.

- Refresh the run rates on the Assets tab at each monthly posting. Run rate is the average of the last eight RUN weeks, to 0.1 hr.

- Set the PM Schedule as-of date to the latest Monday reading.

##### 6. Spares

- On hand is the last count plus received less used. Below minimum shows REORDER. Keep the On order column current. Physical count is every June and December.

##### 7. Open Items

- One row per thing still needed. Ticket follow-ups go here unless an item is already open for it, in which case add a dated progress note to that row. Number by year opened: OI-25-01, OI-26-01.

- Close an item only when all of it is done, with the date and the ticket that closed it. Never delete a row.

##### 8. PM Due List

- Issued to the production manager with each monthly posting. Lists every PM Schedule line showing OVERDUE or DUE (six weeks out), earliest first, next due only. One landscape page.

- Say whether the parts are on hand. Where part of a task has already been done, say what is left.

## Parts\_received\_PTucker\_2026-01-16.eml

[Open the file](inputs/Parts_received_PTucker_2026-01-16.eml) · email, 1 KB

```
From: Peggy Tucker <ptucker@overlandcastings.com>
To: Terry Snyder <tsnyder@overlandcastings.com>
Date: Fri, 16 Jan 2026 14:22:08 -0700
Subject: RE: maintenance parts received since the December count

Terry,

Everything put away for maintenance since the 12/12 count:

12/17  PO 5519   30-301   Slurry jacket, M-710iC, with cuff           1
1/6    PO 5523   40-402   Contact wheel, 14 x 2, 70 duro serrated     1
1/8    PO 5531   20-201   Vacuum cup, 40 mm, 2.5 bellows, silicone   12
1/14   PO 5519   30-302   Air filter, IRC5 cabinet                    4
1/15   PO 5534   50-503   Bearing, tank turntable                     2
1/15   PO 5534   50-504   Lip seal, tank turntable                    2

PO 5519, 5523, 5531 and 5534 are complete and closed.

Still open: PO 5527, the FANUC CMOS battery (10-102), qty 2.
Back ordered, supplier now says it will be here Wednesday 2/4.

Nothing else is on order for you. Send me stock numbers for anything that is
short and I will get it on a PO Monday or Tuesday.

Peggy

Peggy Tucker
Purchasing, Overland Investment Castings


-----Original Message-----
From: Terry Snyder
Sent: Friday, January 16, 2026 1:05 PM
To: Peggy Tucker
Subject: maintenance parts received since the December count

Peggy, can you list what has come in for maintenance since we counted
on 12/12? Need it to close out the robot record.

Terry
```

## Robot\_Service\_Record.xlsx

[Open the file](inputs/Robot_Service_Record.xlsx) · Excel workbook, 52 KB

**Sheet: Assets**

| Asset | Shop name | Make / model | Controller | Serial no. | Installed | Location / job | Run rate hr/wk | Last backup file | Backup date | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| R-01 | Dip robot | FANUC M-710iC/70 | R-30iA | F-128846 | 2012-05-14 | Shell room. Dips trees in slurry tanks 1 and 2, stuccos at S-01. | 68.9 | R01\_2025-10-28 | 2025-10-28 | Keep jacket on at all times. Max tree length 22 in. |
| R-02 | Press 2 cobot | Universal Robots UR10e | e-Series CB | 20215301187 | 2021-03-08 | Wax room. Unloads patterns from injection press 2. | 54.8 | R02\_2025-08-12 | 2025-08-12 |   |
| R-03 | Press 4 cobot | Universal Robots UR10e | e-Series CB | 20225302094 | 2022-02-21 | Wax room. Unloads patterns from injection press 4. | 43.2 | R03\_2025-09-09 | 2025-09-09 |   |
| R-04 | Saw robot | ABB IRB 4600-60/2.05 | IRC5 single cabinet | 4600-105512 | 2014-09-22 | Finishing. Cuts gates off trees at the abrasive saw. | 50.1 | R04\_2025-10-21 | 2025-10-21 | Area scanner at pallet aisle. |
| R-05 | Belt robot | ABB IRB 4600-60/2.05 | IRC5 single cabinet | 4600-109870 | 2018-04-16 | Finishing. Gate grind at the 14 in. backstand. | 58.1 | R05\_2025-10-21 | 2025-10-21 |   |
| C-01 | Dry room line | Overhead chain conveyor, 36 carriers | A-B CompactLogix L35E | OIC-C01 | 2012-06-04 | Dry room. Indexes shells between coats. | 84 | C01\_2025-01-03 | 2025-01-03 | Shear pin drive. |
| S-01 | Sander / tanks | Rainfall sander and two slurry tanks | Relay panel | RS-2207 | 2012-06-04 | Shell room. Rainfall sander with slurry tanks 1 and 2. | 70 |   |   | No program to back up. |
|   |   |   |   |   |   | Run rates last refreshed 12/15/25 (TS) |   |   |   |   |

**Sheet: Service Log**

| Line | Ticket | Date | Asset | Meter hrs | Meter source | Type | Symptom / reason | Fail code | Work done | PM credited | Parts used | Labor hrs | Down hrs | Tech | Open item |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2601 | 3061 | 2025-01-03 | C-01 | 58047 | T | PM | Scheduled PM | PM | Drive gearbox oil changed, sprocket and shear pin OK. PLC and HMI backup C01\_2025-01-03. | C01-B, C01-E |   | 2.5 | 0 | T. Papadakis |   |
| 2602 | 3062 | 2025-01-03 | S-01 | 33814 | T | PM | Scheduled PM | PM | Monthly. Elevator belt OK, hopper clear, scrapers adjusted, guard interlock OK. Gearbox oil changed, tanks 1 and 2. New turntable bearings and lip seals, tanks 1 and 2. | S01-A, S01-B, S01-C | 50-503 x 2; 50-504 x 2 | 8.5 | 0 | T. Snyder |   |
| 2603 | 3063 | 2025-01-10 | R-01 | 44245 | T | PM | Scheduled PM | PM | Monthly. Washed down, cuff tight, hoses OK, E-stop and gate OK. Quarterly: brakes held all 6, witness marks good, fans and filter cleaned. Replaced 4 x D encoder batteries, power on. Zero positions good after. New slurry jacket fitted. Full backup R01\_2025-01-10. | R01-A, R01-B, R01-C, R01-E, R01-H | 10-101 x 4; 30-301 x 1 | 6.5 | 0 | T. Snyder |   |
| 2604 | 3064 | 2025-01-15 | R-05 | 21044 | T | PM | Scheduled PM | PM | New contact wheel, spindle bearings quiet, tracking set. | R05-G | 40-402 x 1 | 2 | 0 | T. Papadakis |   |
| 2605 | 3065 | 2025-01-17 | C-01 | 58211 | T | PM | Scheduled PM | PM | Monthly. Chain lubed, take-up mid travel, 36 carriers walked. | C01-A |   | 1 | 0 | T. Snyder |   |
| 2606 | 3066 | 2025-01-21 | R-02 | 10945 | T | PM | Scheduled PM | PM | Monthly. Wiped wax off arm and tool flange, cable OK, E-stop and protective stop OK. Replaced 4 cups and filter element. Vacuum OK at wrist gauge. | R02-A, R02-C | 20-201 x 4; 20-202 x 1 | 1 | 0 | T. Snyder |   |
| 2607 | 3066 | 2025-01-21 | R-03 | 7948 | T | PM | Scheduled PM | PM | Monthly done, no findings. | R03-A |   | 0.5 | 0 | T. Snyder |   |
| 2608 | 3067 | 2025-01-22 | R-01 | 44367 | T | CM | SRVO-050 Collision Detect J6, tank 1 exit | ENV | Dried slurry ridge on cuff fouling J6. Chipped off, cuff re-taped. |   |   | 1 | 1.25 | T. Papadakis |   |
| 2609 | 3068 | 2025-01-23 | R-04 | 27456 | T | PM | Scheduled PM | PM | Monthly. Blew down arm, harness and stops OK, scanner and E-stop OK. Full backup R04\_2025-01-23. | R04-A, R04-F |   | 1.25 | 0 | T. Snyder |   |
| 2610 | 3068 | 2025-01-23 | R-05 | 21120 | T | PM | Scheduled PM | PM | Monthly done, no findings. Full backup R05\_2025-01-23. | R05-A, R05-F |   | 1.25 | 0 | T. Papadakis |   |
| 2611 | 3069 | 2025-01-28 | R-04 | 27486 | T | PM | Scheduled PM | PM | Annual: oil levels OK A1-A6, no leaks, dampers OK, brakes held, sync marks aligned. New saw belt set, spindle bearings greased, runout 0.0015. | R04-B, R04-G | 40-401 x 1 | 6 | 0 | T. Papadakis |   |
| 2612 | 3070 | 2025-02-04 | R-03 | 8042 | T | PM | Scheduled PM | PM | Replaced 4 cups and filter element. Vacuum OK at wrist gauge. | R03-C | 20-201 x 4; 20-202 x 1 | 0.5 | 0 | T. Papadakis |   |
| 2613 | 3071 | 2025-02-04 | S-01 | 34131 | T | PM | Scheduled PM | PM | Monthly done, no findings. Interlock OK. | S01-A |   | 1 | 0 | T. Snyder |   |
| 2614 | 3072 | 2025-02-06 | R-05 | 21242 | T | CM | Belt walks off on heavy gates | MEC | Tracking idler bracket loose. Tightened, Loctite 243, tracking reset. |   |   | 1.5 | 1.5 | T. Snyder |   |
| 2615 | 3073 | 2025-02-07 | R-01 | 44526 | T | PM | Scheduled PM | PM | Monthly done. Slurry built up under cuff, cleaned. Stops OK. | R01-A |   | 1 | 0 | T. Snyder |   |
| 2616 | 3074 | 2025-02-11 | R-02 | 11119 | T | PM | Scheduled PM | PM | Annual: joint bolts to torque, rings OK, stop times in limits. Safety checksum recorded on cell card. Backup R02\_2025-02-11. | R02-B, R02-D | 60-601 x 1 | 4 | 0 | T. Snyder |   |
| 2617 | 3075 | 2025-02-13 | R-04 | 27613 | T | CM | Saw guard switch open, cell will not start | ELE | Chips packed in guard switch. Cleaned, realigned actuator. |   |   | 0.75 | 0.75 | T. Snyder |   |
| 2618 | 3076 | 2025-02-14 | S-01 | 34253 | T | PM | Scheduled PM | PM | New sieve screen. | S01-D | 50-505 x 1 | 1 | 0 | T. Snyder |   |
| 2619 | 3077 | 2025-02-17 | C-01 | 58590 | T | PM | Scheduled PM | PM | Monthly done. Take-up moved in 1/2 in. Carriers OK. | C01-A |   | 1 | 0 | T. Snyder |   |
| 2620 | 3078 | 2025-02-18 | C-01 | 58624 | T | CM | Line stop, photo-eye 3 blocked | SEN | Eye knocked out of line by carrier. Re-aimed, bracket pinned. |   |   | 0.75 | 0.5 | T. Papadakis | OI-25-01 |
| 2621 | 3079 | 2025-02-20 | R-02 | 11199 | T | PM | Scheduled PM | PM | Monthly done, no findings. | R02-A |   | 0.5 | 0 | T. Snyder |   |
| 2622 | 3079 | 2025-02-20 | R-03 | 8153 | T | PM | Scheduled PM | PM | Monthly done. Wax in gripper slides, cleaned. Stops OK. | R03-A |   | 0.5 | 0 | T. Papadakis |   |
| 2623 | 3080 | 2025-02-20 | R-01 | 44657 | T | CM | Gripper closed not seen | SEN | Prox face worn thru from sand. Replaced prox, set gap 1.5 mm. |   | 20-205 x 1 | 1 | 1.5 | T. Snyder |   |
| 2624 | 3081 | 2025-02-21 | R-04 | 27675 | T | PM | Scheduled PM | PM | Monthly done, no findings. | R04-A |   | 0.75 | 0 | T. Snyder |   |
| 2625 | 3081 | 2025-02-21 | R-05 | 21369 | T | PM | Scheduled PM | PM | Monthly done. Harness sleeve chafed at A3, taped. Scanner OK. | R05-A |   | 0.75 | 0 | T. Snyder |   |
| 2626 | 3082 | 2025-02-25 | R-05 | 21393 | T | PM | Scheduled PM | PM | Annual: oil levels OK A1-A6, no leaks, dampers OK, brakes held, sync marks aligned. | R05-B |   | 4 | 0 | T. Papadakis |   |
| 2627 | 3083 | 2025-02-27 | R-02 | 11264 | T | CM | Vacuum low fault, dropped pattern | PNE | One cup split. Changed the one cup only. |   | 20-201 x 1 | 0.25 | 0.5 | T. Papadakis |   |
| 2628 | 3084 | 2025-03-05 | S-01 | 34452 | T | PM | Scheduled PM | PM | Monthly done. Tank 2 scraper blade flipped. | S01-A |   | 1 | 0 | T. Snyder |   |
| 2629 | 3085 | 2025-03-06 | S-01 | 34468 | T | CM | Sand elevator slipping, light stucco | MEC | Took up elevator belt, cleaned boot pulley. |   |   | 1.5 | 2 | T. Snyder |   |
| 2630 | 3086 | 2025-03-10 | R-01 | 44827 | T | PM | Scheduled PM | PM | Monthly done, no findings. E-stops and gate tested OK. | R01-A |   | 1 | 0 | T. Snyder |   |
| 2631 | 3087 | 2025-03-11 | R-03 | 8269 | T | PM | Scheduled PM | PM | Annual: joint bolts to torque, rings OK, stop times in limits. Safety checksum recorded on cell card. Backup R03\_2025-03-11. | R03-B, R03-D | 60-601 x 1 | 4 | 0 | T. Snyder |   |
| 2632 | 3088 | 2025-03-18 | C-01 | 58972 | T | PM | Scheduled PM | PM | Monthly done, no findings. 6 photo-eyes cleaned and tested. | C01-A, C01-D |   | 1.5 | 0 | T. Snyder | OI-25-01 |
| 2633 | 3089 | 2025-03-19 | R-01 | 44937 | T | CM | SRVO-230 Chain 1 Abnormal | ELE | Gate switch actuator bent, channels not switching together. Straightened and realigned, chain fault reset. |   |   | 1.5 | 1.75 | T. Snyder |   |
| 2634 | 3090 | 2025-03-20 | R-02 | 11429 | T | PM | Scheduled PM | PM | Monthly done. Wax in gripper slides, cleaned. Stops OK. | R02-A |   | 0.5 | 0 | T. Snyder |   |
| 2635 | 3090 | 2025-03-20 | R-03 | 8337 | T | PM | Scheduled PM | PM | Monthly. Wiped wax off arm and tool flange, cable OK, E-stop and protective stop OK. | R03-A |   | 0.5 | 0 | T. Snyder |   |
| 2636 | 3091 | 2025-03-21 | R-05 | 21618 | T | CM | Servo disconnect at A3 hard turn | ELE | Harness sleeve chafed to shield, no wire damage. Re-dressed harness with new clamps. |   |   | 2.5 | 2.75 | T. Snyder | OI-25-02 |
| 2637 | 3092 | 2025-03-24 | R-04 | 27900 | T | PM | Scheduled PM | PM | Monthly done. Harness sleeve chafed at A3, taped. Scanner OK. | R04-A |   | 0.75 | 0 | T. Snyder |   |
| 2638 | 3092 | 2025-03-24 | R-05 | 21629 | T | PM | Scheduled PM | PM | Monthly. Blew down arm, harness and stops OK, scanner and E-stop OK. | R05-A |   | 0.75 | 0 | T. Snyder |   |
| 2639 | 3093 | 2025-03-25 | R-02 | 11466 | T | PM | Scheduled PM | PM | Replaced 4 cups and filter element. Vacuum OK at wrist gauge. | R02-C | 20-201 x 4; 20-202 x 1 | 0.5 | 0 | T. Snyder |   |
| 2640 | 3094 | 2025-03-27 | R-03 | 8389 | T | CM | Will not handshake with press 4 | COM | Loose M12 at press side I/O block. Reseated, cable tied off. |   |   | 0.5 | 0.75 | T. Papadakis |   |
| 2641 | 3095 | 2025-04-04 | S-01 | 34777 | T | PM | Scheduled PM | PM | Monthly. Elevator belt OK, hopper clear, scrapers adjusted, guard interlock OK. | S01-A |   | 1 | 0 | T. Snyder |   |
| 2642 | 3096 | 2025-04-08 | R-01 | 45135 | T | PM | Scheduled PM | PM | Monthly. Jacket thin at J5 elbow, watch. Stops OK. Quarterly: brakes held all 6, witness marks good, fans and filter cleaned. Full backup R01\_2025-04-08. | R01-A, R01-B, R01-H |   | 3.5 | 0 | T. Snyder |   |
| 2643 | 3097 | 2025-04-10 | R-04 | 28035 | T | CM | Coolant on floor scanner, random stops | ENV | Coolant drip onto scanner window. Cleaned window, added drip lip over scanner. |   |   | 1 | 1 | T. Snyder | OI-25-03 |
| 2644 | 3098 | 2025-04-15 | R-02 | 11644 | T | CM | Protective stop at press platen | OPR | Platen guard left down, arm touched it. No damage. Jogged clear, ran stop check OK. |   |   | 0.25 | 0.25 | T. Papadakis |   |
| 2645 | 3099 | 2025-04-16 | R-05 | 21838 | T | PM | Scheduled PM | PM | New contact wheel, spindle bearings quiet, tracking set. | R05-G | 40-402 x 1 | 2 | 0 | T. Snyder |   |
| 2646 | 3100 | 2025-04-17 | C-01 | 59361 | T | PM | Scheduled PM | PM | Monthly. Chain lubed, take-up mid travel, 36 carriers walked. | C01-A |   | 1 | 0 | T. Snyder |   |
| 2647 | 3101 | 2025-04-21 | R-02 | 11683 | T | PM | Scheduled PM | PM | Monthly. Wiped wax off arm and tool flange, cable OK, E-stop and protective stop OK. | R02-A |   | 0.5 | 0 | T. Papadakis |   |
| 2648 | 3101 | 2025-04-21 | R-03 | 8538 | T | PM | Scheduled PM | PM | Monthly done, no findings. | R03-A |   | 0.5 | 0 | T. Snyder |   |
| 2649 | 3102 | 2025-04-22 | R-03 | 8547 | T | PM | Scheduled PM | PM | Replaced 4 cups and filter element. Vacuum OK at wrist gauge. | R03-C | 20-201 x 4; 20-202 x 1 | 0.5 | 0 | T. Snyder |   |
| 2650 | 3103 | 2025-04-23 | R-04 | 28123 | T | PM | Scheduled PM | PM | Monthly. Blew down arm, harness and stops OK, scanner and E-stop OK. Full backup R04\_2025-04-23. | R04-A, R04-F |   | 1.25 | 0 | T. Snyder |   |
| 2651 | 3103 | 2025-04-23 | R-05 | 21898 | T | PM | Scheduled PM | PM | Monthly done, no findings. Full backup R05\_2025-04-23. | R05-A, R05-F |   | 1.25 | 0 | T. Papadakis | OI-25-02 |
| 2652 | 3104 | 2025-04-29 | C-01 | 59507 | T | CM | Drive shear pin broke | MEC | Carrier 22 hook caught on dry room door. New pin, door track adjusted. |   |   | 2 | 2.25 | T. Snyder | OI-25-04 |
| 2653 | 3105 | 2025-05-05 | S-01 | 35090 | T | PM | Scheduled PM | PM | Monthly done, no findings. Interlock OK. | S01-A |   | 1 | 0 | T. Papadakis |   |
| 2654 | 3106 | 2025-05-06 | R-01 | 45433 | T | CM | Jacket cuff torn at J5 | ENV | Cuff patched with jacket repair kit. |   |   | 0.75 | 0.5 | T. Papadakis |   |
| 2655 | 3107 | 2025-05-09 | R-01 | 45462 | T | PM | Scheduled PM | PM | Monthly. Washed down, cuff tight, hoses OK, E-stop and gate OK. | R01-A |   | 1 | 0 | T. Papadakis |   |
| 2656 | 3108 | 2025-05-13 | S-01 | 35184 | T | PM | Scheduled PM | PM | New sieve screen. | S01-D | 50-505 x 1 | 1 | 0 | T. Snyder |   |
| 2657 | 3109 | 2025-05-14 | R-03 | 8691 | T | CM | Vacuum slow to make | PNE | Wax dust in filter bowl. Bowl cleaned, element left in. |   |   | 0.25 | 0.25 | T. Snyder |   |
| 2658 | 3110 | 2025-05-15 | S-01 | 35216 | T | CM | Tank 1 turntable stopped | ELE | Overload tripped. Slurry skinned over after scraper hung up. Cleared skin, reset overload, amps normal. |   |   | 1.5 | 2.5 | T. Snyder |   |
| 2659 | 3111 | 2025-05-19 | C-01 | 59746 | T | PM | Scheduled PM | PM | Monthly done. Take-up moved in 1/2 in. Carriers OK. | C01-A |   | 1 | 0 | T. Snyder | OI-25-04 |

… (89 more rows in the original file)

**Sheet: PM Schedule**

| PM Schedule |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| As of (Monday reading) |   |   | 2025-12-15 | Shaded cells are entered by hand, the rest calculate. |   |   |   |   |   |   |   |   |   |   |   |
| PM ID | Asset | Task | Every hrs | Every months | Est hrs | Cell down | Parts | Last done | Last done meter | Last ticket | Due by calendar | Due at meter | Meter now | Hrs left | Projected date |
| R01-A | R-01 | Monthly: wash down and inspect arm, jacket, J5/J6 cuff, hoses and cables; E-stop and gate check |   | 1 | 1 | Y |   | 2025-12-02 | 47479 | 3179 | 2026-01-02 |   | 47608 |   |   |
| R01-B | R-01 | Quarterly: brake hold test all axes, witness-mark check, clean controller fans and filter | 960 | 3 | 2 | Y |   | 2025-09-30 | 46851 | 3158 | 2025-12-30 | 47811 | 47608 | 203 | 2026-01-04 |
| R01-C | R-01 | Replace encoder batteries (4 x D), controller powered ON |   | 12 | 0.5 | Y | 10-101 x 4 | 2025-01-10 | 44245 | 3063 | 2026-01-10 |   | 47608 |   |   |
| R01-D | R-01 | Replace reducer grease J1 thru J6, sample old grease for iron | 11520 | 36 | 12 | Y |   | 2023-01-05 | 37020 | 2214 | 2026-01-05 | 48540 | 47608 | 932 | 2026-03-19 |
| R01-E | R-01 | Replace slurry jacket |   | 6 | 2.5 | Y | 30-301 x 1 | 2025-07-02 | 45972 | 3126 | 2026-01-02 |   | 47608 |   |   |
| R01-F | R-01 | Replace gripper rotary union seal kit, inspect jaws | 2000 |   | 2 | Y | 20-203 x 1 | 2025-06-11 | 45786 | 3119 |   | 47786 | 47608 | 178 | 2026-01-02 |
| R01-G | R-01 | Replace controller main board (CMOS) battery, full backup first |   | 48 | 1 | Y | 10-102 x 1 | 2022-02-16 | 33790 | 1873 | 2026-02-16 |   | 47608 |   |   |
| R01-H | R-01 | Full controller backup (all files + image) |   | 3 | 0.5 | N |   | 2025-10-28 | 47147 | 3167 | 2026-01-28 |   | 47608 |   |   |
| R02-A | R-02 | Monthly: clean and inspect arm, gripper, cable; E-stop and protective stop check |   | 1 | 0.5 | Y |   | 2025-11-20 | 13381 | 3177 | 2025-12-20 |   | 13552 |   |   |
| R02-B | R-02 | Annual: joint bolt torque and flat ring check, stop time test, record safety checksum |   | 12 | 3.5 | Y | 60-601 x 1 | 2025-02-11 | 11119 | 3074 | 2026-02-11 |   | 13552 |   |   |
| R02-C | R-02 | Replace vacuum cups (set of 4) and filter element | 500 |   | 0.5 | Y | 20-201 x 4; 20-202 x 1 | 2025-12-03 | 13473 | 3181 |   | 13973 | 13552 | 421 | 2026-02-06 |
| R02-D | R-02 | Program and installation backup |   | 6 | 0.5 | N |   | 2025-08-12 | 12570 | 3139 | 2026-02-12 |   | 13552 |   |   |
| R03-A | R-03 | Monthly: clean and inspect arm, gripper, cable; E-stop and protective stop check |   | 1 | 0.5 | Y |   | 2025-11-20 | 9880 | 3177 | 2025-12-20 |   | 10014 |   |   |
| R03-B | R-03 | Annual: joint bolt torque and flat ring check, stop time test, record safety checksum |   | 12 | 3.5 | Y | 60-601 x 1 | 2025-03-11 | 8269 | 3087 | 2026-03-11 |   | 10014 |   |   |
| R03-C | R-03 | Replace vacuum cups (set of 4) and filter element | 500 |   | 0.5 | Y | 20-201 x 4; 20-202 x 1 | 2025-09-24 | 9501 | 3156 |   | 10001 | 10014 | -13 | 2025-12-12 |
| R03-D | R-03 | Program and installation backup |   | 6 | 0.5 | N |   | 2025-09-09 | 9398 | 3150 | 2026-03-09 |   | 10014 |   |   |
| R04-A | R-04 | Monthly: clean and inspect arm, harness, hard stops; E-stop and area scanner check |   | 1 | 0.75 | Y |   | 2025-11-21 | 29626 | 3178 | 2025-12-21 |   | 29776 |   |   |
| R04-B | R-04 | Annual: gearbox oil level and leak check A1 thru A6, dampers, brake test, sync marks |   | 12 | 4 | Y |   | 2025-01-28 | 27486 | 3069 | 2026-01-28 |   | 29776 |   |   |
| R04-C | R-04 | Replace SMB battery, update rev counters |   | 36 | 1 | Y | 10-103 x 1 | 2022-12-14 | 21990 | 2197 | 2025-12-14 |   | 29776 |   |   |
| R04-D | R-04 | Change gearbox oil A1 thru A6 | 20000 |   | 10 | Y |   | 2021-08-10 | 18480 | 1702 |   | 38480 | 29776 | 8704 | 2029-04-14 |
| R04-E | R-04 | Replace controller air filter |   | 6 | 0.25 | Y | 30-302 x 1 | 2025-06-24 | 28562 | 3123 | 2025-12-24 |   | 29776 |   |   |
| R04-F | R-04 | Full system backup |   | 3 | 0.5 | N |   | 2025-10-21 | 29385 | 3165 | 2026-01-21 |   | 29776 |   |   |
| R04-G | R-04 | Replace saw spindle belt set, grease spindle bearings, check runout | 1000 |   | 2 | Y | 40-401 x 1 | 2025-09-25 | 29199 | 3157 |   | 30199 | 29776 | 423 | 2026-02-12 |
| R05-A | R-05 | Monthly: clean and inspect arm, harness, hard stops; E-stop and area scanner check |   | 1 | 0.75 | Y |   | 2025-11-21 | 23676 | 3178 | 2025-12-21 |   | 23850 |   |   |
| R05-B | R-05 | Annual: gearbox oil level and leak check A1 thru A6, dampers, brake test, sync marks |   | 12 | 4 | Y |   | 2025-02-25 | 21393 | 3082 | 2026-02-25 |   | 23850 |   |   |
| R05-C | R-05 | Replace SMB battery, update rev counters |   | 36 | 1 | Y | 10-103 x 1 | 2024-06-12 | 19240 | 2861 | 2027-06-12 |   | 23850 |   |   |
| R05-D | R-05 | Change gearbox oil A1 thru A6 | 20000 |   | 10 | Y |   | 2023-10-03 | 17110 | 2498 |   | 37110 | 23850 | 13260 | 2030-04-30 |
| R05-E | R-05 | Replace controller air filter |   | 6 | 0.25 | Y | 30-302 x 1 | 2025-06-24 | 22435 | 3123 | 2025-12-24 |   | 23850 |   |   |
| R05-F | R-05 | Full system backup |   | 3 | 0.5 | N |   | 2025-10-21 | 23397 | 3165 | 2026-01-21 |   | 23850 |   |   |
| R05-G | R-05 | Replace contact wheel, check spindle bearings, set belt tracking | 750 |   | 2 | Y | 40-402 x 1 | 2025-10-08 | 23284 | 3161 |   | 24034 | 23850 | 184 | 2026-01-06 |
| C01-A | C-01 | Monthly: lube chain, check take-up, walk all 36 carriers |   | 1 | 1 | Y |   | 2025-11-18 | 61947 | 3174 | 2025-12-18 |   | 62251 |   |   |
| C01-B | C-01 | Change drive gearbox oil, check drive sprocket and shear pin | 4000 | 6 | 2 | Y |   | 2025-07-02 | 60247 | 3125 | 2026-01-02 | 64247 | 62251 | 1996 | 2026-05-30 |
| C01-C | C-01 | Replace PLC battery, PLC powered ON |   | 24 | 0.5 | N | 10-104 x 1 | 2024-01-03 | 53480 | 2655 | 2026-01-03 |   | 62251 |   |   |
| C01-D | C-01 | Clean and test photo-eyes (6) |   | 3 | 0.5 | Y |   | 2025-09-18 | 61182 | 3152 | 2025-12-18 |   | 62251 |   |   |
| C01-E | C-01 | PLC and HMI program backup |   | 12 | 0.5 | N |   | 2025-01-03 | 58047 | 3061 | 2026-01-03 |   | 62251 |   |   |
| S01-A | S-01 | Monthly: inspect bucket elevator, sand hopper, tank scrapers; guard interlock check |   | 1 | 1 | Y |   | 2025-12-03 | 37257 | 3180 | 2026-01-03 |   | 37374 |   |   |
| S01-B | S-01 | Change tank turntable gearbox oil, tanks 1 and 2 |   | 6 | 1.5 | Y |   | 2025-07-02 | 35683 | 3127 | 2026-01-02 |   | 37374 |   |   |
| S01-C | S-01 | Replace tank turntable bearing and lip seal, tanks 1 and 2 | 4000 |   | 6 | Y | 50-503 x 2; 50-504 x 2 | 2025-01-03 | 33814 | 3062 |   | 37814 | 37374 | 440 | 2026-01-28 |
| S01-D | S-01 | Replace sand sieve screen |   | 3 | 1 | Y | 50-505 x 1 | 2025-11-13 | 37083 | 3173 | 2026-02-13 |   | 37374 |   |   |

… (more columns in the original file)

**Sheet: Due List**

| PM Due List |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| As of 12/15/25, through 01/26/26.  To: R. Foster |   |   |   |   |   |   |   |   |   |
| Due | Status | PM ID | Asset | Task | Est hrs | Cell down | Parts | Parts on hand? | Note |
| 2025-12-12 | OVERDUE | R03-C | R-03 | Replace vacuum cups (set of 4) and filter element | 0.5 | Y | 20-201 x 4; 20-202 x 1 | Yes | Will do next time press 4 is down. |
| 2025-12-14 | OVERDUE | R04-C | R-04 | Replace SMB battery, update rev counters | 1 | Y | 10-103 x 1 | Yes | Low battery warning since 12/8. Do this week. |
| 2025-12-18 | DUE | C01-A | C-01 | Monthly: lube chain, check take-up, walk all 36 carriers | 1 | Y |   |   |   |
| 2025-12-18 | DUE | C01-D | C-01 | Clean and test photo-eyes (6) | 0.5 | Y |   |   |   |
| 2025-12-20 | DUE | R02-A | R-02 | Monthly: clean and inspect arm, gripper, cable; E-stop and protective stop check | 0.5 | Y |   |   |   |
| 2025-12-20 | DUE | R03-A | R-03 | Monthly: clean and inspect arm, gripper, cable; E-stop and protective stop check | 0.5 | Y |   |   |   |
| 2025-12-21 | DUE | R04-A | R-04 | Monthly: clean and inspect arm, harness, hard stops; E-stop and area scanner check | 0.75 | Y |   |   |   |
| 2025-12-21 | DUE | R05-A | R-05 | Monthly: clean and inspect arm, harness, hard stops; E-stop and area scanner check | 0.75 | Y |   |   |   |
| 2025-12-24 | DUE | R04-E | R-04 | Replace controller air filter | 0.25 | Y | 30-302 x 1 | Yes | One filter in stock, R-05 needs one too. PO 5519. |
| 2025-12-24 | DUE | R05-E | R-05 | Replace controller air filter | 0.25 | Y | 30-302 x 1 | Yes | One filter in stock, R-04 needs one too. PO 5519. |
| 2025-12-30 | DUE | R01-B | R-01 | Quarterly: brake hold test all axes, witness-mark check, clean controller fans and filter | 2 | Y |   |   |   |
| 2026-01-02 | DUE | C01-B | C-01 | Change drive gearbox oil, check drive sprocket and shear pin | 2 | Y |   |   |   |
| 2026-01-02 | DUE | R01-A | R-01 | Monthly: wash down and inspect arm, jacket, J5/J6 cuff, hoses and cables; E-stop and gate check | 1 | Y |   |   |   |
| 2026-01-02 | DUE | R01-E | R-01 | Replace slurry jacket | 2.5 | Y | 30-301 x 1 | Yes | Second jacket on PO 5519. |
| 2026-01-02 | DUE | R01-F | R-01 | Replace gripper rotary union seal kit, inspect jaws | 2 | Y | 20-203 x 1 | Yes |   |
| 2026-01-02 | DUE | S01-B | S-01 | Change tank turntable gearbox oil, tanks 1 and 2 | 1.5 | Y |   |   |   |
| 2026-01-03 | DUE | C01-C | C-01 | Replace PLC battery, PLC powered ON | 0.5 | N | 10-104 x 1 | Yes |   |
| 2026-01-03 | DUE | C01-E | C-01 | PLC and HMI program backup | 0.5 | N |   |   |   |
| 2026-01-03 | DUE | S01-A | S-01 | Monthly: inspect bucket elevator, sand hopper, tank scrapers; guard interlock check | 1 | Y |   |   |   |
| 2026-01-05 | DUE | R01-D | R-01 | Replace reducer grease J1 thru J6, sample old grease for iron | 12 | Y |   |   | St. Vrain booked 12/29-12/30. |
| 2026-01-06 | DUE | R05-G | R-05 | Replace contact wheel, check spindle bearings, set belt tracking | 2 | Y | 40-402 x 1 | Yes | Spare on PO 5523. |
| 2026-01-10 | DUE | R01-C | R-01 | Replace encoder batteries (4 x D), controller powered ON | 0.5 | Y | 10-101 x 4 | Yes | St. Vrain to do with the grease. |
| 2026-01-21 | DUE | R04-F | R-04 | Full system backup | 0.5 | N |   |   |   |
| 2026-01-21 | DUE | R05-F | R-05 | Full system backup | 0.5 | N |   |   |   |

**Sheet: Meters**

| Reading date | Week just ended | R-01 | R-02 | R-03 | R-04 | R-05 | C-01 | S-01 |
|---|---|---|---|---|---|---|---|---|
| 2024-12-30 | SHUTDOWN | 44182 | 10811 | 7842 | 27318 | 20957 | 58044 | 33812 |
| 2025-01-06 | SHUTDOWN | 44186 | 10814 | 7845 | 27320 | 20960 | 58048 | 33815 |
| 2025-01-13 | RUN | 44260 | 10873 | 7891 | 27373 | 21020 | 58142 | 33893 |
| 2025-01-20 | RUN | 44328 | 10933 | 7939 | 27427 | 21081 | 58228 | 33963 |
| 2025-01-27 | RUN | 44399 | 10992 | 7984 | 27476 | 21146 | 58320 | 34038 |
| 2025-02-03 | RUN | 44467 | 11053 | 8033 | 27525 | 21204 | 58407 | 34115 |
| 2025-02-10 | RUN | 44541 | 11107 | 8079 | 27580 | 21263 | 58501 | 34195 |
| 2025-02-17 | RUN | 44611 | 11167 | 8125 | 27634 | 21323 | 58590 | 34268 |
| 2025-02-24 | RUN | 44682 | 11221 | 8171 | 27685 | 21380 | 58683 | 34344 |
| 2025-03-03 | RUN | 44750 | 11277 | 8215 | 27737 | 21444 | 58776 | 34424 |
| 2025-03-10 | RUN | 44827 | 11334 | 8259 | 27790 | 21506 | 58860 | 34495 |
| 2025-03-17 | RUN | 44900 | 11392 | 8308 | 27845 | 21568 | 58954 | 34568 |
| 2025-03-24 | RUN | 44976 | 11454 | 8356 | 27900 | 21629 | 59042 | 34640 |
| 2025-03-31 | RUN | 45048 | 11514 | 8400 | 27951 | 21687 | 59125 | 34719 |
| 2025-04-07 | RUN | 45120 | 11568 | 8449 | 28001 | 21750 | 59218 | 34791 |
| 2025-04-14 | RUN | 45194 | 11624 | 8494 | 28052 | 21814 | 59306 | 34862 |
| 2025-04-21 | RUN | 45267 | 11683 | 8538 | 28103 | 21875 | 59398 | 34934 |
| 2025-04-28 | RUN | 45335 | 11742 | 8581 | 28152 | 21933 | 59482 | 35014 |
| 2025-05-05 | RUN | 45405 | 11799 | 8628 | 28201 | 21995 | 59566 | 35090 |
| 2025-05-12 | RUN | 45476 | 11859 | 8671 | 28256 | 22060 | 59659 | 35168 |
| 2025-05-19 | RUN | 45547 | 11914 | 8717 | 28305 | 22124 | 59746 | 35247 |
| 2025-05-26 | RUN | 45622 | 11976 | 8762 | 28359 | 22188 | 59836 | 35319 |
| 2025-06-02 | RUN | 45680 | 12022 | 8798 | 28400 | 22238 | 59905 | 35378 |
| 2025-06-09 | RUN | 45753 | 12083 | 8841 | 28449 | 22302 | 59995 | 35457 |
| 2025-06-16 | RUN | 45828 | 12143 | 8887 | 28502 | 22360 | 60080 | 35534 |
| 2025-06-23 | RUN | 45898 | 12203 | 8936 | 28551 | 22423 | 60162 | 35607 |
| 2025-06-30 | RUN | 45972 | 12262 | 8980 | 28605 | 22481 | 60247 | 35683 |
| 2025-07-07 | SHUTDOWN | 45975 | 12263 | 8981 | 28606 | 22483 | 60251 | 35686 |
| 2025-07-14 | RUN | 46052 | 12321 | 9029 | 28655 | 22545 | 60340 | 35763 |
| 2025-07-21 | RUN | 46128 | 12383 | 9078 | 28704 | 22605 | 60430 | 35838 |
| 2025-07-28 | RUN | 46204 | 12441 | 9121 | 28756 | 22665 | 60524 | 35915 |
| 2025-08-04 | RUN | 46271 | 12499 | 9166 | 28811 | 22723 | 60618 | 35991 |
| 2025-08-11 | RUN | 46342 | 12559 | 9213 | 28862 | 22781 | 60711 | 36069 |
| 2025-08-18 | RUN | 46412 | 12615 | 9258 | 28911 | 22843 | 60800 | 36147 |
| 2025-08-25 | RUN | 46486 | 12671 | 9303 | 28963 | 22901 | 60882 | 36227 |
| 2025-09-01 | RUN | 46561 | 12726 | 9351 | 29017 | 22964 | 60967 | 36299 |
| 2025-09-08 | RUN | 46620 | 12772 | 9388 | 29059 | 23012 | 61038 | 36358 |
| 2025-09-15 | RUN | 46690 | 12829 | 9437 | 29112 | 23075 | 61132 | 36431 |
| 2025-09-22 | RUN | 46761 | 12885 | 9482 | 29167 | 23136 | 61215 | 36509 |
| 2025-09-29 | RUN | 46837 | 12946 | 9529 | 29221 | 23199 | 61309 | 36584 |
| 2025-10-06 | RUN | 46908 | 13001 | 9576 | 29271 | 23260 | 61395 | 36661 |
| 2025-10-13 | RUN | 46984 | 13056 | 9621 | 29325 | 23321 | 61488 | 36737 |
| 2025-10-20 | RUN | 47057 | 13114 | 9668 | 29375 | 23385 | 61579 | 36814 |
| 2025-10-27 | RUN | 47132 | 13174 | 9713 | 29426 | 23445 | 61662 | 36889 |
| 2025-11-03 | RUN | 47204 | 13229 | 9761 | 29480 | 23506 | 61752 | 36962 |
| 2025-11-10 | RUN | 47272 | 13290 | 9807 | 29534 | 23568 | 61846 | 37039 |
| 2025-11-17 | RUN | 47349 | 13344 | 9852 | 29583 | 23627 | 61930 | 37112 |
| 2025-11-24 | RUN | 47421 | 13405 | 9899 | 29637 | 23688 | 62017 | 37183 |
| 2025-12-01 | RUN | 47465 | 13440 | 9927 | 29670 | 23726 | 62072 | 37229 |
| 2025-12-08 | RUN | 47534 | 13495 | 9971 | 29724 | 23786 | 62159 | 37300 |
| 2025-12-15 | RUN | 47608 | 13552 | 10014 | 29776 | 23850 | 62251 | 37374 |

**Sheet: Spares**

| Stock no. | Description | Used on | Unit | Bin | Min | Count 12/12/25 | Received since | Used since | On hand | Status | On order |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 10-101 | Battery, D alkaline, encoder pack | R-01 | ea | A-01 | 8 | 8 | 0 | 0 | 8 |   |   |
| 10-102 | Battery, CMOS, FANUC A98L-0031-0028 | R-01 | ea | A-01 | 1 | 0 | 0 | 0 | 0 | REORDER | PO 5527 |
| 10-103 | Battery pack, SMB, ABB 3HAC044075-001 | R-04, R-05 | ea | A-02 | 1 | 2 | 0 | 0 | 2 |   |   |
| 10-104 | Battery, PLC, A-B 1769-BA | C-01 | ea | A-02 | 1 | 1 | 0 | 0 | 1 |   |   |
| 20-201 | Vacuum cup, 40 mm, 2.5 bellows, silicone | R-02, R-03 | ea | B-01 | 8 | 14 | 0 | 0 | 14 |   |   |
| 20-202 | Vacuum filter element, 20 micron | R-02, R-03 | ea | B-01 | 2 | 3 | 0 | 0 | 3 |   |   |
| 20-203 | Seal kit, gripper rotary union | R-01 | kit | B-03 | 1 | 1 | 0 | 0 | 1 |   |   |
| 20-204 | Jaw set, tree gripper | R-01 | set | B-03 | 1 | 0 | 0 | 0 | 0 | REORDER |   |
| 20-205 | Prox switch, M12 PNP NO, 4-pin | R-01, S-01 | ea | B-04 | 2 | 3 | 0 | 0 | 3 |   |   |
| 20-206 | Fitting, 1/2 push-lock swivel | all | ea | B-05 | 4 | 6 | 0 | 0 | 6 |   |   |
| 20-207 | Air hose, 1/2 push-lock | all | ft | B-05 | 25 | 40 | 0 | 0 | 40 |   |   |
| 30-301 | Slurry jacket, M-710iC, with cuff | R-01 | ea | C-01 | 1 | 1 | 0 | 0 | 1 |   | PO 5519 |
| 30-302 | Air filter, IRC5 cabinet | R-04, R-05 | ea | C-02 | 2 | 1 | 0 | 0 | 1 | REORDER | PO 5519 |
| 30-303 | Door fan, R-30iA cabinet | R-01 | ea | C-02 | 1 | 1 | 0 | 0 | 1 |   |   |
| 40-401 | V-belt set, saw spindle (matched 3) | R-04 | set | D-01 | 1 | 2 | 0 | 0 | 2 |   |   |
| 40-402 | Contact wheel, 14 x 2, 70 duro serrated | R-05 | ea | D-01 | 1 | 1 | 0 | 0 | 1 |   | PO 5523 |
| 50-501 | Trolley wheel assembly, carrier | C-01 | ea | E-01 | 2 | 3 | 0 | 0 | 3 |   |   |
| 50-503 | Bearing, tank turntable | S-01 | ea | E-02 | 1 | 0 | 0 | 0 | 0 | REORDER |   |
| 50-504 | Lip seal, tank turntable | S-01 | ea | E-02 | 1 | 0 | 0 | 0 | 0 | REORDER |   |
| 50-505 | Sieve screen, 18 mesh stainless | S-01 | ea | E-03 | 1 | 1 | 0 | 0 | 1 |   |   |
| 50-506 | Photo-eye, retroreflective, M18 | C-01 | ea | E-03 | 1 | 2 | 0 | 0 | 2 |   |   |
| 60-601 | Annual kit, UR joint lids and flat rings | R-02, R-03 | kit | F-01 | 1 | 1 | 0 | 0 | 1 |   |   |
| 60-602 | Teach pendant cable, 10 m | R-01 | ea | F-01 | 0 | 1 | 0 | 0 | 1 |   |   |

**Sheet: Open Items**

| Item | Opened | Asset | What is needed | From ticket | Owner | Status | Closed | Closed by ticket | Progress notes |
|---|---|---|---|---|---|---|---|---|---|
| OI-25-01 | 2025-02-18 | C-01 | Guard for photo-eye 3 bracket | 3078 | Terry | CLOSED | 2025-03-18 | 3088 | Guard fitted at monthly. |
| OI-25-02 | 2025-03-21 | R-05 | Order harness clamps for A3 re-dress | 3091 | Peggy | CLOSED | 2025-04-23 | 3103 | Clamps fitted. |
| OI-25-03 | 2025-04-10 | R-04 | Permanent drip lip over scanner | 3097 | Terry | CLOSED | 2025-05-23 | 3115 | Stainless lip made in finishing. |
| OI-25-04 | 2025-04-29 | C-01 | Dry room door clearance to carriers | 3104 | Roy | CLOSED | 2025-05-19 | 3111 | Door track moved 2 in. |
| OI-25-05 | 2025-09-16 | R-01 | Add jaw bolts to R01-A checklist | 3151 | Terry | CLOSED | 2025-09-30 | 3158 | Added to cell checklist. |
| OI-25-06 | 2025-10-28 | R-01 | Max tree length sign at load station | 3167 | Graciela | CLOSED | 2025-11-03 | 3169 | Sign up, 22 in max. |
| OI-25-07 | 2025-11-03 | R-01 | 3-yr reducer grease due 1/5/26. Book St. Vrain for shutdown week | 3169 | Terry | OPEN |   |   | 12/4: booked 12/29-12/30. |
| OI-25-08 | 2025-11-12 | R-04 | Bollard at scanner corner | 3172 | Roy | OPEN |   |   | 12/1: Roy getting a price. |
| OI-25-09 | 2025-11-19 | R-05 | A6 flange oil weep, wipe and check monthly | 3176 | Terry | OPEN |   |   | 11/21: no change. |
| OI-25-10 | 2025-12-02 | R-01 | Jacket thin at J5, fit new one at shutdown | 3179 | Terry | OPEN |   |   | Jacket in stock. |
| OI-25-11 | 2025-12-05 | C-01 | Carrier 14 trolley wheel needs changing | 3182 | Tyrone | OPEN |   |   | Wheel in stock. |
| OI-25-12 | 2025-12-08 | R-04 | SMB battery low warning, replace | 3183 | Terry | OPEN |   |   | Keep arm powered until done. |

**Sheet: Downtime**

| Month | R-01 | R-02 | R-03 | R-04 | R-05 | C-01 | S-01 | Total |
|---|---|---|---|---|---|---|---|---|
| 2025-01-01 | 1.25 | 0 | 0 | 0 | 0 | 0 | 0 | 1.25 |
| 2025-02-01 | 1.5 | 0.5 | 0 | 0.75 | 1.5 | 0.5 | 0 | 4.75 |
| 2025-03-01 | 1.75 | 0 | 0.75 | 0 | 2.75 | 0 | 2 | 7.25 |
| 2025-04-01 | 0 | 0.25 | 0 | 1 | 0 | 2.25 | 0 | 3.5 |
| 2025-05-01 | 0.5 | 0 | 0.25 | 0 | 0.75 | 0 | 2.5 | 4 |
| 2025-06-01 | 2.25 | 0.75 | 0 | 0 | 0 | 0.75 | 0 | 3.75 |
| 2025-07-01 | 0 | 0 | 0 | 0.5 | 0 | 0 | 1 | 1.5 |
| 2025-08-01 | 1.25 | 0 | 0.25 | 0 | 0.25 | 0.5 | 0 | 2.25 |
| 2025-09-01 | 2 | 1.25 | 0 | 0 | 0.5 | 0 | 0 | 3.75 |
| 2025-10-01 | 3.5 | 0 | 0.25 | 0 | 0 | 1.25 | 0.75 | 5.75 |
| 2025-11-01 | 1 | 0.25 | 0 | 1.25 | 0 | 0 | 0 | 2.5 |
| 2025-12-01 | 0 | 0 | 0 | 0.5 | 1 | 0 | 0.5 | 2 |
| 2026-01-01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-02-01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-03-01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-04-01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-05-01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-06-01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

**Sheet: Codes**

| Kind | Code | Use for |
|---|---|---|
| Type | PM | Scheduled PM from the PM Schedule |
| Type | CM | Repair. Something faulted, failed or was found worn |
| Type | INSP | Looked at or tested only, nothing repaired or changed |
| Type | MOD | Program, parameter or hardware change that is not a repair |
| Type | COR | Correction to a line already posted |
| Type | VOID | Voided ticket |
| Fail code | PM | PM lines |
| Fail code | BAT | Encoder, SMB, CMOS or PLC battery |
| Fail code | COM | Network, handshake, I/O link |
| Fail code | ELE | Motor, drive, wiring, switchgear, pendant |
| Fail code | ENV | Slurry, sand, wax, coolant, heat |
| Fail code | MEC | Broken, loose or jammed mechanical part |
| Fail code | OPR | Handling, collision, vehicle or operator |
| Fail code | PNE | Air or vacuum |
| Fail code | SEN | Prox, photo-eye, guard switch, scanner |
| Fail code | SET | Program, payload, offset, parameter |
| Fail code | WEAR | Worn out in normal service |

## Shop\_Tickets\_3187-3207.pdf

[Open the file](inputs/Shop_Tickets_3187-3207.pdf) · PDF, 54 KB

```
--- page 1 of 11 ---
OVERLAND INVESTMENT CASTINGS   Maintenance ticket
No. 3187
ASSET
R-02 Press 2 cobot
OPENED
12/15/25 09:10
FINISHED
12/15/25 09:55
REPORTED BY
F. Vandenberg
TECH
T. Snyder
RUN METER (HRS)
13,555
PRODUCTION STOPPED (leave blank if none lost)
12/15/25 09:10
BACK IN PRODUCTION
12/15/25 09:55
PROBLEM / REQUEST
Vacuum low fault, dropped 3 patterns in an hour.
WORK DONE
All 4 cups hard and cracked. Changed set of 4 and the filter element, vacuum OK at wrist gauge. These were NOT 12 days
old. Ticket 3181 (12/3) was done on R-03, not R-02, Tyrone confirms. R-03 meter that night was 9,953. Log needs correcting.
PARTS USED (stock no. x qty)
20-201 vacuum cup x 4, 20-202 vacuum filter element x 1
LABOR HRS
0.75
RELEASED BY
F. Vandenberg
FOLLOW-UP NEEDED
Form MR-07A
OVERLAND INVESTMENT CASTINGS   Maintenance ticket
No. 3188
ASSET
R-01 Dip robot
OPENED
12/16/25 19:40
FINISHED
12/17/25 07:25
REPORTED BY
G. Park
TECH
T. Papadakis / T. Snyder
RUN METER (HRS)
47,637
PRODUCTION STOPPED (leave blank if none lost)
12/16/25 19:40
BACK IN PRODUCTION
12/17/25 07:25
PROBLEM / REQUEST
Dip robot faulted coming out of tank 1. SRVO-050 Collision Detect, J5.
WORK DONE
Jacket split at J5 and slurry set up hard inside the cuff. Chipped out what I could, still tripping at 22:00, left for days. TS: cuff
off, cleaned to bare arm, re-taped. Ran 5 trees at full speed no alarm. Collision setting not touched.
PARTS USED (stock no. x qty)
LABOR HRS
3.50
RELEASED BY
G. Park
FOLLOW-UP NEEDED
Jacket change at shutdown as planned.
Form MR-07A

--- page 2 of 11 ---
OVERLAND INVESTMENT CASTINGS   Maintenance ticket
No. 3189
ASSET
R-04 Saw robot
OPENED
12/17/25 13:30
FINISHED
12/17/25 14:45
REPORTED BY
B. Weber
TECH
T. Snyder
RUN METER (HRS)
29,802
PRODUCTION STOPPED (leave blank if none lost)
12/17/25 13:30
BACK IN PRODUCTION
12/17/25 14:45
PROBLEM / REQUEST
38213 Battery charge low, now steady.
WORK DONE
Swapped SMB battery. Jogged to sync marks, updated rev counters all 6 axes, marks line up. Ran one tree in manual, then
auto. Full backup R04_2025-12-17.
PARTS USED (stock no. x qty)
10-103 battery pack x 1
LABOR HRS
1.25
RELEASED BY
B. Weber
FOLLOW-UP NEEDED
Form MR-07A
OVERLAND INVESTMENT CASTINGS   Maintenance ticket
No. 3190
ASSET
C-01 Dry room line
OPENED
12/18/25 05:00
FINISHED
12/18/25 06:00
REPORTED BY
PM
TECH
T. Snyder
RUN METER (HRS)
62,306
PRODUCTION STOPPED (leave blank if none lost)
BACK IN PRODUCTION
PROBLEM / REQUEST
Monthly + quarterly eyes.
WORK DONE
Chain lubed, take-up OK, walked 36 carriers. 14 still noisy, leave till it gets its wheel. All 6 photo-eyes cleaned and tested.
PARTS USED (stock no. x qty)
LABOR HRS
1.50
RELEASED BY
T. Snyder
FOLLOW-UP NEEDED
Form MR-07A

--- page 3 of 11 ---
OVERLAND INVESTMENT CASTINGS   Maintenance ticket
No. 3191
ASSET
R-05 Belt robot
OPENED
12/19/25 15:05
FINISHED
12/19/25 17:20
REPORTED BY
B. Weber
TECH
T. Papadakis
RUN METER (HRS)
23,904
PRODUCTION STOPPED (leave blank if none lost)
12/19/25 15:05
BACK IN PRODUCTION
12/19/25 17:20
PROBLEM / REQUEST
Belt robot chattering, marks on parts.
WORK DONE
Contact wheel chunked on one edge. New wheel on. Spindle bearings quiet, 0.002 runout. Tracking set, ran 2 parts, Bobby
OK with finish.
PARTS USED (stock no. x qty)
40-402 contact wheel x 1
LABOR HRS
2.25
RELEASED BY
B. Weber
FOLLOW-UP NEEDED
Form MR-07A
OVERLAND INVESTMENT CASTINGS   Maintenance ticket
No. 3192
ASSET
R-02 Press 2 cobot
OPENED
12/22/25 20:15
FINISHED
REPORTED BY
TECH
T. Papadakis
RUN METER (HRS)
PRODUCTION STOPPED (leave blank if none lost)
BACK IN PRODUCTION
PROBLEM / REQUEST
VOID. Started for R-02 only, redone on 3193 with both.
WORK DONE
PARTS USED (stock no. x qty)
LABOR HRS
RELEASED BY
FOLLOW-UP NEEDED
Form MR-07A
VOID

--- page 4 of 11 ---
OVERLAND INVESTMENT CASTINGS   Maintenance ticket
No. 3193
ASSET
R-02 Press 2 cobot, R-03 Press 4 cobot
OPENED
12/22/25 20:15
FINISHED
12/22/25 21:15
REPORTED BY
PM
TECH
T. Papadakis
RUN METER (HRS)
R-02: 13,619, R-03: 10,068
PRODUCTION STOPPED (leave blank if none lost)
BACK IN PRODUCTION
PROBLEM / REQUEST
Monthly, both press cobots. Presses were down for tool change.
WORK DONE
Both arms cleaned, grippers and cables OK, E-stop and protective stop checked on both. R-03 slides had wax packed in,
cleaned.
PARTS USED (stock no. x qty)
LABOR HRS
R-02: 0.50, R-03: 0.50
RELEASED BY
F. Vandenberg
FOLLOW-UP NEEDED
Form MR-07A
OVERLAND INVESTMENT CASTINGS   Maintenance ticket
No. 3194
ASSET
S-01 Sander / tanks
OPENED
12/23/25 07:50
FINISHED
12/23/25 08:20
REPORTED BY
G. Park
TECH
T. Snyder
RUN METER (HRS)
37,462
PRODUCTION STOPPED (leave blank if none lost)
12/23/25 07:50
BACK IN PRODUCTION
12/23/25 08:20
PROBLEM / REQUEST
Rainfall sander stopped, guard interlock.
WORK DONE
Sand packed in the guard track so door not closing all the way. Cleaned out, interlock makes every time.
PARTS USED (stock no. x qty)
LABOR HRS
0.50
RELEASED BY
G. Park
FOLLOW-UP NEEDED
Form MR-07A

--- page 5 of 11 ---
OVERLAND INVESTMENT CASTINGS   Maintenance ticket
No. 3195
ASSET
R-04 Saw robot, R-05 Belt robot
OPENED
12/23/25 20:30
FINISHED
12/23/25 22:00
REPORTED BY
PM
TECH
T. Papadakis
RUN METER (HRS)
R-04: 29,847, R-05: 23,929
PRODUCTION STOPPED (leave blank if none lost)
BACK IN PRODUCTION
PROBLEM / REQUEST
Monthly both ABBs. Cabinet filters due too. Finishing done for the year at 20:00.
WORK DONE
Monthly done on both, scanners and E-stops OK. R-05 A6 weep no worse, wiped. Only one cabinet filter on the shelf: new
one in R-05, R-04 filter blown out and put back.
PARTS USED (stock no. x qty)
30-302 air filter x 1
LABOR HRS
R-04: 0.75, R-05: 1.00
RELEASED BY
T. Papadakis
FOLLOW-UP NEEDED
R-04 needs a new filter when they come in.
Form MR-07A
OVERLAND INVESTMENT CASTINGS   Maintenance ticket
No. 3196
ASSET
R-01 Dip robot
OPENED
12/29/25 08:00
FINISHED
12/30/25 15:30
REPORTED BY
PM
TECH
St. Vrain (J. Kaplan) / T. Snyder
RUN METER (HRS)
47,707
PRODUCTION STOPPED (leave blank if none lost)
BACK IN PRODUCTION
PROBLEM / REQUEST
3-yr grease and encoder batteries. Vendor in for shutdown.
WORK DONE
See St. Vrain report FSR-25-1148. J4 not done, drain plug seized. Batteries out of our stock. Full backup R01_2025-12-30.
PARTS USED (stock no. x qty)
10-101 battery x 4
LABOR HRS
2.00
RELEASED BY
T. Snyder
FOLLOW-UP NEEDED
J4 grease still to do. J3 re-sample at next quarterly.
Form MR-07A

--- page 6 of 11 ---
OVERLAND INVESTMENT CASTINGS   Maintenance ticket
No. 3197
ASSET
R-01 Dip robot
OPENED
01/02/26 07:00
FINISHED
01/02/26 12:30
REPORTED BY
PM
TECH
T. Snyder
RUN METER (HRS)
47,708
PRODUCTION STOPPED (leave blank if none lost)
BACK IN PRODUCTION
PROBLEM / REQUEST
New jacket, monthly, quarterly.
WORK DONE
Old jacket off, arm washed, new jacket and cuff on. Hoses and cables OK. Brakes held all 6, witness marks good, fans and
filter cleaned. E-stops and gate OK.
PARTS USED (stock no. x qty)
30-301 slurry jacket x 1
LABOR HRS
5.50
RELEASED BY
G. Park
FOLLOW-UP NEEDED
Form MR-07A
OVERLAND INVESTMENT CASTINGS   Maintenance ticket
No. 3198
ASSET
S-01 Sander / tanks
OPENED
01/02/26 07:30
FINISHED
01/02/26 11:00
REPORTED BY
PM
TECH
T. Papadakis
RUN METER (HRS)
37,475
PRODUCTION STOPPED (leave blank if none lost)
BACK IN PRODUCTION
PROBLEM / REQUEST
Monthly + tank gearbox oil.
WORK DONE
Elevator, hopper, scrapers OK, interlock OK. Oil changed in both tank gearboxes. Tank 2 turntable bearing is rough when
turned by hand.
PARTS USED (stock no. x qty)
LABOR HRS
3.00
RELEASED BY
G. Park
FOLLOW-UP NEEDED
Order bearings and seals, change tank 2 soon as they land.
Form MR-07A

--- page 7 of 11 ---
OVERLAND INVESTMENT CASTINGS   Maintenance ticket
No. 3199
ASSET
C-01 Dry room line
OPENED
01/02/26 12:00
FINISHED
01/02/26 15:30
REPORTED BY
PM
TECH
T. Papadakis
RUN METER (HRS)
62,378
PRODUCTION STOPPED (leave blank if none lost)
BACK IN PRODUCTION
PROBLEM / REQUEST
6-mo gearbox oil, PLC battery, yearly backup.
WORK DONE
Drive oil changed, sprocket good, shear pin good. PLC and HMI backed up first, C01_2026-01-02, then PLC battery changed
with power on. No faults.
PARTS USED (stock no. x qty)
10-104 battery x 1
LABOR HRS
3.00
RELEASED BY
G. Park
FOLLOW-UP NEEDED
Form MR-07A
OVERLAND INVESTMENT CASTINGS   Maintenance ticket
No. 3200
ASSET
R-03 Press 4 cobot
OPENED
01/05/26 06:05
FINISHED
01/05/26 07:50
REPORTED BY
F. Vandenberg
TECH
T. Snyder
RUN METER (HRS)
10,081
PRODUCTION STOPPED (leave blank if none lost)
01/05/26 06:05
BACK IN PRODUCTION
01/05/26 07:50
PROBLEM / REQUEST
Press 4 cobot protective stops, position deviates from path, elbow. Every 2nd or 3rd pick.
WORK DONE
New steel gripper fingers went on before shutdown and nobody changed the payload. Was 2.8 kg, weighed it at 4.1. Payload
and CoG corrected in the installation. 20 picks no stop. Backup R03_2026-01-05.
PARTS USED (stock no. x qty)
LABOR HRS
1.75
RELEASED BY
F. Vandenberg
FOLLOW-UP NEEDED
R-02 got the same fingers. Check its payload.
Form MR-07A

--- page 8 of 11 ---
OVERLAND INVESTMENT CASTINGS   Maintenance ticket
No. 3201
ASSET
R-04 Saw robot
OPENED
01/07/26 10:20
FINISHED
01/07/26 12:35
REPORTED BY
B. Weber
TECH
T. Snyder
RUN METER (HRS)
29,877
PRODUCTION STOPPED (leave blank if none lost)
01/07/26 10:20
BACK IN PRODUCTION
01/07/26 12:35
PROBLEM / REQUEST
Saw squealing and bogging in the cut.
WORK DONE
Belts glazed, one cracked. New matched set, tensioned. Spindle bearings greased, runout 0.0015. Cut 2 trees OK.
PARTS USED (stock no. x qty)
40-401 v-belt set x 1
LABOR HRS
2.25
RELEASED BY
B. Weber
FOLLOW-UP NEEDED
Form MR-07A
OVERLAND INVESTMENT CASTINGS   Maintenance ticket
No. 3202
ASSET
R-05 Belt robot
OPENED
01/08/26 16:45
FINISHED
01/08/26 17:45
REPORTED BY
B. Weber
TECH
T. Papadakis
RUN METER (HRS)
PRODUCTION STOPPED (leave blank if none lost)
01/08/26 16:45
BACK IN PRODUCTION
01/08/26 17:45
PROBLEM / REQUEST
Air blowing at the belt head, low air fault.
WORK DONE
Swivel fitting let go at the head. New fitting and 3 ft of hose.
PARTS USED (stock no. x qty)
20-206 fitting x 1, 20-207 air hose x 3
LABOR HRS
1.00
RELEASED BY
B. Weber
FOLLOW-UP NEEDED
Form MR-07A

--- page 9 of 11 ---
OVERLAND INVESTMENT CASTINGS   Maintenance ticket
No. 3203
ASSET
R-05 Belt robot
OPENED
01/09/26 04:45
FINISHED
01/09/26 06:00
REPORTED BY
B. Weber
TECH
T. Snyder
RUN METER (HRS)
23,979
PRODUCTION STOPPED (leave blank if none lost)
BACK IN PRODUCTION
PROBLEM / REQUEST
Touch up grind path for the new contact wheel.
WORK DONE
Full backup before, R05_2026-01-09_PRE. Moved 6 points on part 4410 path, added wheel dia offset. Proved at 25% then
auto on 1 part. Full backup after, R05_2026-01-09.
PARTS USED (stock no. x qty)
LABOR HRS
1.25
RELEASED BY
B. Weber
FOLLOW-UP NEEDED
Form MR-07A
OVERLAND INVESTMENT CASTINGS   Maintenance ticket
No. 3204
ASSET
C-01 Dry room line
OPENED
01/12/26 21:15
FINISHED
01/13/26 07:00
REPORTED BY
G. Park
TECH
T. Papadakis / T. Snyder
RUN METER (HRS)
62,486
PRODUCTION STOPPED (leave blank if none lost)
01/12/26 21:15
BACK IN PRODUCTION
01/13/26 07:00
PROBLEM / REQUEST
Dry room line jammed at north turn.
WORK DONE
Carrier 14 wheel locked up and dragged. Carrier off the chain at 22:00. TS: new trolley wheel assembly on first thing, chain
and track looked over at the turn, no damage. Full lap OK.
PARTS USED (stock no. x qty)
50-501 trolley wheel assembly x 1
LABOR HRS
2.00
RELEASED BY
G. Park
FOLLOW-UP NEEDED
Form MR-07A

--- page 10 of 11 ---
OVERLAND INVESTMENT CASTINGS   Maintenance ticket
No. 3205
ASSET
R-01 Dip robot
OPENED
01/13/26 08:15
FINISHED
01/13/26 10:45
REPORTED BY
G. Park
TECH
T. Snyder
RUN METER (HRS)
47,794
PRODUCTION STOPPED (leave blank if none lost)
01/13/26 08:15
BACK IN PRODUCTION
01/13/26 10:45
PROBLEM / REQUEST
Gripper slow to close, tree slipped.
WORK DONE
Rotary union leaking by. New seal kit, holds 10 min. Jaws about 60% worn, OK to run. TCP checked on the pointer, no
change.
PARTS USED (stock no. x qty)
20-203 seal kit x 1
LABOR HRS
2.50
RELEASED BY
G. Park
FOLLOW-UP NEEDED
Order a jaw set, none on shelf.
Form MR-07A
OVERLAND INVESTMENT CASTINGS   Maintenance ticket
No. 3206
ASSET
R-04 Saw robot
OPENED
01/14/26 14:10
FINISHED
01/14/26 14:40
REPORTED BY
B. Weber
TECH
T. Snyder
RUN METER (HRS)
29,930
PRODUCTION STOPPED (leave blank if none lost)
01/14/26 14:10
BACK IN PRODUCTION
01/14/26 14:40
PROBLEM / REQUEST
Pallet jack into the scanner bracket again.
WORK DONE
Bracket straightened, scanner re-aimed. Function check walked at 4 points, OK.
PARTS USED (stock no. x qty)
LABOR HRS
0.50
RELEASED BY
B. Weber
FOLLOW-UP NEEDED
Bollard!! 2nd hit.
Form MR-07A

--- page 11 of 11 ---
OVERLAND INVESTMENT CASTINGS   Maintenance ticket
No. 3207
ASSET
S-01 Sander / tanks
OPENED
01/16/26 06:30
FINISHED
01/16/26 11:00
REPORTED BY
G. Park
TECH
T. Snyder / T. Papadakis
RUN METER (HRS)
37,624
PRODUCTION STOPPED (leave blank if none lost)
01/16/26 06:30
BACK IN PRODUCTION
01/16/26 11:00
PROBLEM / REQUEST
Tank 2 turntable bearing, parts are in.
WORK DONE
Tank 2 pumped to totes. New bearing and lip seal. Turns free, amps down to 2.1. Tank 1 feels good by hand, not touched
today.
PARTS USED (stock no. x qty)
50-503 bearing x 1, 50-504 lip seal x 1
LABOR HRS
6.00
RELEASED BY
G. Park
FOLLOW-UP NEEDED
Tank 1 bearing and seal still to do on the 4,000 hr line.
Form MR-07A
```

## St\_Vrain\_FSR-25-1148.pdf

[Open the file](inputs/St_Vrain_FSR-25-1148.pdf) · PDF, 35 KB

```
St. Vrain Robot Service, LLC
Longmont, Colorado
Field Service Report FSR-25-1148
Customer
Overland Investment Castings, Fort Collins
Customer PO / ticket
PO 5508 / ticket 3196
On site
12/29/25 08:00 to 16:30
12/30/25 08:00 to 15:30
Engineer
Jordan Kaplan
Robot
FANUC M-710iC/70, R-30iA
Serial no.
F-128846 (customer tag R-01)
Servo-on hours
In 47,706, out 47,707
St. Vrain hours
15.0 labor, 2.0 travel
Scope
3-year reducer grease replacement J1 thru J6 with iron powder check of the old grease. Replace encoder batteries. Full
backup on completion.
Grease replacement
Axis
Grease
Charge
Iron, this visit
Iron, Jan 2023
Result
J1
Vigogrease RE0
2,200 g
220 ppm
150 ppm
Replaced
J2
Vigogrease RE0
1,470 g
360 ppm
240 ppm
Replaced
J3
Vigogrease RE0
1,190 g
870 ppm
410 ppm
Replaced. Iron has doubled, see note 2.
J4
Not sampled
190 ppm
NOT DONE. Outlet plug seized, see note 1.
J5
Vigogrease RE0
780 g
310 ppm
220 ppm
Replaced
J6
Vigogrease RE0
600 g
280 ppm
200 ppm
Replaced
Arm postured for each axis, outlet opened first, charged until new grease showed at the outlet. Axes run 20 minutes with
outlets open to relieve pressure, then plugs fitted with new seals. Grease supplied by St. Vrain.
Encoder batteries and backup
Replaced 4 x D alkaline cells from customer stock with the controller powered on and E-stop pressed. No BZAL or BLAL alarm
on restart. All six axes sent to zero, witness marks in line, no remastering needed. Full backup, all files and image, saved to
the customer USB and laptop as R01_2025-12-30.
Notes and recommendations
1. J4 grease outlet plug is seized and the hex is rounded. Did not charge J4 with the outlet closed, that risks blowing the seal.
Plug has to be drilled out and the port chased. Return visit about 3 hours with the cell down. We bring the plug, seal washer
and grease. Quote SV-Q-0093 to follow. J4 is fine to run until then, no noise or backlash felt.
2. J3 iron is under the 1,000 ppm action level but is climbing. Sample J3 again at the next quarterly service. If it is over 1,000,
call us about the reducer.
3. Main board battery is labelled 2/16/22. It was not in this scope and was not changed.
4. Brake hold test was not in this scope.
Engineer: Jordan Kaplan, 12/30/25
Accepted for customer: Terry Snyder, 12/30/25
```

## meter\_readings\_2025-12-15\_to\_2026-01-19.csv

[Open the file](inputs/meter_readings_2025-12-15_to_2026-01-19.csv) · CSV table, 1 KB

| read\_date | asset | run\_hours | week\_just\_ended | read\_by |
|---|---|---|---|---|
| 2025-12-15 | R-01 | 47608 | RUN | TS |
| 2025-12-15 | R-02 | 13552 | RUN | TS |
| 2025-12-15 | R-03 | 10014 | RUN | TS |
| 2025-12-15 | R-04 | 29776 | RUN | TS |
| 2025-12-15 | R-05 | 23850 | RUN | TS |
| 2025-12-15 | C-01 | 62251 | RUN | TS |
| 2025-12-15 | S-01 | 37374 | RUN | TS |
| 2025-12-22 | R-01 | 47678 | RUN | TS |
| 2025-12-22 | R-02 | 13609 | RUN | TS |
| 2025-12-22 | R-03 | 10059 | RUN | TS |
| 2025-12-22 | R-04 | 29828 | RUN | TS |
| 2025-12-22 | R-05 | 23907 | RUN | TS |
| 2025-12-22 | C-01 | 62343 | RUN | TS |
| 2025-12-22 | S-01 | 37446 | RUN | TS |
| 2025-12-29 | R-01 | 47706 | SHUTDOWN | TP |
| 2025-12-29 | R-02 | 13630 | SHUTDOWN | TP |
| 2025-12-29 | R-03 | 10078 | SHUTDOWN | TP |
| 2025-12-29 | R-04 | 29847 | SHUTDOWN | TP |
| 2025-12-29 | R-05 | 23929 | SHUTDOWN | TP |
| 2025-12-29 | C-01 | 62375 | SHUTDOWN | TP |
| 2025-12-29 | S-01 | 37474 | SHUTDOWN | TP |
| 2026-01-05 | R-01 | 47709 | SHUTDOWN | TS |
| 2026-01-05 | R-02 | 13633 | SHUTDOWN | TS |
| 2026-01-05 | R-03 | 10080 | SHUTDOWN | TS |
| 2026-01-05 | R-04 | 29850 | SHUTDOWN | TS |
| 2026-01-05 | R-05 | 23931 | SHUTDOWN | TS |
| 2026-01-05 | C-01 | 62380 | SHUTDOWN | TS |
| 2026-01-05 | S-01 | 37478 | SHUTDOWN | TS |
| 2026-01-12 | R-01 | 47777 | RUN | TP |
| 2026-01-12 | R-02 | 13695 | RUN | TP |
| 2026-01-12 | R-03 | 10124 | RUN | TP |
| 2026-01-12 | R-04 | 29905 | RUN | TP |
| 2026-01-12 | R-05 | 23991 | RUN | TP |
| 2026-01-12 | C-01 | 62467 | RUN | TP |
| 2026-01-12 | S-01 | 37557 | RUN | TP |
| 2026-01-19 | R-01 | 47844 | RUN | TS |
| 2026-01-19 | R-02 | 13752 | RUN | TS |
| 2026-01-19 | R-03 | 10169 | RUN | TS |
| 2026-01-19 | R-04 | 29955 | RUN | TS |
| 2026-01-19 | R-05 | 24048 | RUN | TS |
| 2026-01-19 | C-01 | 62557 | RUN | TS |
| 2026-01-19 | S-01 | 37635 | RUN | TS |
