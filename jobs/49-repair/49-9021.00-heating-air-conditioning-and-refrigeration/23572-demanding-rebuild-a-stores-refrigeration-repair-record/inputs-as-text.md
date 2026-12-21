# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## REF-118-02\_conversion\_sheet.pdf

[Open the file](inputs/REF-118-02_conversion_sheet.pdf) · PDF, 3 KB

```
Sierra Loma Markets
Refrigeration Service  |  Refrigerant conversion completion sheet
Store
118 Riverside
Project
24-0931
System
REF-118-02, low temp rack
Dates
04/14/2025 to 04/16/2025
Lead tech
S. Tanaka
WO
25-006359
Old refrigerant
R-404A
New refrigerant
R-448A
Recovered
761.5 lb
Charged at startup
735.0 lb
Full charge before
780 lb
Full charge after
735 lb, to be confirmed at one
week check
Checklist
Item
Done
By
Remark
Recover old refrigerant, weigh, tag
Yes
ST
4 cylinders to reclaim
Liquid driers and suction cores changed
Yes
ST
Seals and gaskets changed (king valve, receiver, ball
valves)
Yes
ST
Hangers opened to swing liquid header, line re-hung
Yes
Helper
Hangers 3, 4, 5
Oil: existing POE kept, topped to glass
Yes
ST
1 qt
Pressure test, overnight
Yes
ST
Held
Evacuated to 400 microns
Yes
ST
380
Liquid injection kits fitted, comps 1 to 4
Yes
ST
Enable at 225 F discharge
Rack controller changed to new refrigerant
Yes
Controls contractor
Suction group, condenser, 04/16
16:40
Walk-in TXVs reset, gauges on (B-08, B-09)
Yes
ST
9 and 10 F
Case electronic valves, superheat check (B-01 to
B-07)
Yes
ST
All read 8 F at the controller. No
change needed.
Receiver label changed
Yes
ST
Cases at temperature at sign off
Yes
ST
Signed: S. Tanaka 04/16/2025
```

## REF-7\_form\_store118\_2025.xlsx

[Open the file](inputs/REF-7_form_store118_2025.xlsx) · Excel workbook, 12 KB

**Sheet: How to fill**

- REF-7  Equipment service record
- Sierra Loma Markets, Refrigeration Service.  Form rev. 06/2024
- One form per store per year.
- Service record: one line per malfunction, with every work order that belongs to it on that line. Planned work and PMs do not get a line.
- Found = first sign of the problem anywhere in the records. Fixed = day the repair was finished.
- Asset ID is the permanent number on the Equipment tab.
- Cause: pick a code from the Codes tab and add a few words of your own. Confirmed is Y or N.
- Leak log: one line per refrigerant leak on systems over 50 lb.
- Refrigerant: one line per system and refrigerant, calendar year. Figure the leak rate the way CARB does.
- Compressors: every compressor that was in a rack at any time in the year.
- CMMS import stops at an empty cell.
- Add rows as needed. Do not move or rename columns. Extra tabs are fine, the import skips them.

**Sheet: Service record**

| Line | Asset ID | Position or circuit | Found | Fixed | What was wrong | Cause code | Cause | Confirmed | Repair made | Parts replaced | Refrigerant | lb added | WO numbers | Tech |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

**Sheet: Leak log**

| Service record line | Asset ID | Location of leak | Found | Repaired | Days to repair | In time for CARB | Test after repair | Follow-up test | Refrigerant | lb added | Remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|

**Sheet: Refrigerant**

| Asset ID | Refrigerant | Full charge lb | Counted as added lb | Leak rate % | Other lb in | Other lb out | What the other lb were |
|---|---|---|---|---|---|---|---|

**Sheet: Compressors**

| Asset ID | Position | Serial | Date in | Date out | In place 12/31/25 | Why it came out |
|---|---|---|---|---|---|---|

**Sheet: Codes**

| Code | Cause |
|---|---|
| E1 | Electrical supply, contactor, wiring |
| E2 | Electrical, motor winding |
| M1 | Worn out, age |
| M2 | Vibration or rubbing |
| R1 | Liquid refrigerant floodback or slugging |
| R2 | High head or high discharge temperature |
| R3 | Restriction, dirt, debris |
| O1 | Oil loss or poor oil return |
| C1 | Control setting wrong |
| C2 | Control or sensor failed |
| K1 | Corrosion |
| S1 | Seal, packing, valve core |
| W1 | Installation or workmanship |
| D1 | Part defective as supplied |
| U1 | Not determined |

**Sheet: Equipment 12-31-24**

| Asset ID | What it is | Floor label | Refrigerant | Full charge lb | Compressor 1 | Compressor 2 | Compressor 3 | Compressor 4 | Compressor model |
|---|---|---|---|---|---|---|---|---|---|
| REF-118-01 | Medium temp parallel rack, 8 circuits | Rack B | R-407A | 1150 | 12H33051M | 12H33058M | 12H33060M | 17C20419M | 4DA3-2000-TFD |
| REF-118-02 | Low temp parallel rack, 9 circuits | Rack A | R-404A | 780 | 09D27714L | 11F60382L | 09D27719L | 16B11840L | 3DS3-1000-TFD |
| REF-118-03 | Bakery / deli walk-in condensing unit | CU-3 | R-404A | 46 | 14K77102S | none | none | none | hermetic scroll |

## WO\_export\_store118\_2025.xlsx

[Open the file](inputs/WO_export_store118_2025.xlsx) · Excel workbook, 15 KB

**Sheet: WO\_EXPORT**

| WO No | Created | Completed | Store | Asset | Trade | Pri | Problem | Completion Notes | Tech | Labor Hrs | Failure Code | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 25-000386 | 2025-01-06 08:00 | 2025-01-06 11:00 | 118 | RTU-1 to RTU-6 | HVAC | 4 | Quarterly PM rooftops | Filters, belts, coils checked. | Coast Air |   | HVAC PM | Closed |
| 25-000567 | 2025-01-09 07:40 | 2025-01-09 12:10 | 118 | Rack B | Refrigeration | 3 | Low receiver level alarm, cold mornings, head dropping out | Added winter charge. Receiver back to 38%. Head holding. | J. Warren | 4 | Other | Closed |
| 25-000814 | 2025-01-13 09:10 | 2025-01-13 12:10 | 118 | Restroom | General | 3 | Exhaust fan noisy | Tightened housing. | Store maint | 1 | General | Closed |
| 25-000950 | 2025-01-15 14:00 | 2025-01-15 18:00 | 118 | Self-contained case #4 | Refrigeration | 3 | Grab and go case warm | Fan blade loose on plug-in case. Tightened. | C. Meyer | 1.5 | Self-contained | Closed |
| 25-001053 | 2025-01-17 06:20 | 2025-01-21 14:30 | 118 | Rack A | Refrigeration | 2 | Leak alarm machine room | King valve on receiver leaking at stem. Repacked valve, new cap seal. Leak checked good. Added refrigerant, about 2 jugs. | J. Warren | 6.5 | Refrigerant leak | Closed |
| 25-001427 | 2025-01-23 10:00 | 2025-01-23 11:30 | 118 | Ice machine | Refrigeration | 3 | Ice machine slow | Descaled. | S. Tanaka | 1.5 | Ice machine | Closed |
| 25-001729 | 2025-01-28 08:15 | 2025-01-28 09:00 | 118 | Rack A | Refrigeration | 4 | Recheck king valve leak repair | Rechecked w/ detector, running normal. No leak. | J. Warren | 0.5 | Follow-up | Closed |
| 25-001856 | 2025-01-30 10:05 | 2025-01-30 15:20 | 118 | Walk-in dairy | Refrigeration | 2 | Dairy walk-in warm, 46F | Evap fan 2 of 4 locked up, bearings gone. Replaced motor and blade. Box at 37 when I left. | C. Meyer | 3.5 | Fan motor | Closed |
| 25-002154 | 2025-02-04 08:00 | 2025-02-04 09:30 | 118 | Cases | General | 3 | Monthly case cleaning, dairy | Done. | Store maint | 2 | Cleaning | Closed |
| 25-002286 | 2025-02-06 11:00 | 2025-02-06 15:00 | 118 | Dock door 2 | General | 3 | Door stuck half way | Spring replaced by vendor. | Vendor |   | Doors | Closed |
| 25-002571 | 2025-02-11 03:50 | 2025-02-11 09:30 | 118 | Rack A | Refrigeration | 1 | Low temp rack alarm, frozen cases warming up | Comp 2 grounded, burnout. Valved off and pumped down. Other 3 carrying load. | J. Warren | 5.5 | Compressor - burnout | Closed |
| 25-002640 | 2025-02-12 07:00 | 2025-02-12 17:30 | 118 | Rack A | Refrigeration | 1 | Replace comp 2 | Installed reman comp 2. Burnout cores in suction shell and liquid drier. Started and running, amps good. | J. Warren | 10 | Compressor - burnout | Closed |
| 25-003020 | 2025-02-18 13:30 | 2025-02-18 15:30 | 118 | RTU-2 | HVAC | 3 | Sales floor stuffy | Belt replaced. | Coast Air |   | HVAC | Closed |
| 25-003070 | 2025-02-19 08:00 | 2025-02-19 11:00 | 118 | Rack A | Refrigeration | 3 | Acid test and core change after burnout | Still a little acid. Second set of burnout cores in. | J. Warren | 3 | Follow-up | Closed |
| 25-003077 | 2025-02-19 11:20 | 2025-02-24 16:00 | 118 | Dairy case 3 | Refrigeration | 2 | Dairy multideck not holding temp, frost pattern half the coil | Coil leaking at u-bend. Brazed, pressure tested, vac, recharged approx 40 lb. Case temp OK. | S. Tanaka | 8 | Refrigerant leak | Closed |
| 25-003499 | 2025-02-26 08:10 | 2025-02-26 11:15 | 118 | Rack A | Refrigeration | 3 | Acid test after burnout | Acid test negative. Burnout cores out, standard cores in. Done. | J. Warren | 3 | Follow-up | Closed |
| 25-003571 | 2025-02-27 13:10 | 2025-02-27 15:40 | 118 | CU-3 bakery/deli | Refrigeration | 2 | Bakery walk-in 48F | Short of gas. Could not find leak. Topped off. | C. Meyer | 2.5 | Refrigerant leak | Closed |
| 25-003803 | 2025-03-03 09:00 | 2025-03-03 09:40 | 118 | Dairy case 3 | Refrigeration | 4 | Recheck leak repair dairy 3 | No leak found, case normal. | S. Tanaka | 0.5 | Follow-up | Closed |
| 25-003857 | 2025-03-04 06:50 | 2025-03-04 09:10 | 118 | Frozen doors A-03 | Refrigeration | 2 | Frozen veg doors iced up | Coil solid ice. Hot water defrost by hand. Defrost heater open, ordered. | S. Tanaka | 2.5 | Defrost | Closed |
| 25-003925 | 2025-03-05 08:00 | 2025-03-05 12:00 | 118 | Cases | General | 3 | Monthly case cleaning, meat | Done. | Store maint | 1 | Cleaning | Closed |
| 25-003983 | 2025-03-06 07:30 | 2025-03-06 11:00 | 118 | Frozen doors A-03 | Refrigeration | 2 | Install defrost heater | Heater installed, 11.8 A, defrost terminated on temp. | S. Tanaka | 3.5 | Defrost | Closed |
| 25-004309 | 2025-03-11 15:00 | 2025-03-11 17:00 | 118 | Walk-in produce | General | 3 | Door gasket torn | Gasket replaced. | Store maint | 1 | Doors | Closed |
| 25-004719 | 2025-03-18 08:00 | 2025-03-18 15:30 | 118 | Rack A | Refrigeration | 3 | Q1 leak inspection, all systems | Leak at A-06 liquid line flare to the valve, remade flare. Retested OK. Charged to level. No other leaks. | C. Meyer | 7 | Refrigerant leak | Closed |
| 25-004840 | 2025-03-20 09:20 | 2025-03-20 11:20 | 118 | Bakery proofer | General | 3 | Proofer not heating | Element replaced by vendor. | Vendor |   | Bakery | Closed |
| 25-005151 | 2025-03-25 10:00 | 2025-03-25 10:40 | 118 | Rack A | Refrigeration | 4 | Recheck A-06 flare | Good. | C. Meyer | 0.5 | Follow-up | Closed |
| 25-005268 | 2025-03-27 09:30 | 2025-03-27 13:15 | 118 | Produce case B-04 | Refrigeration | 2 | Wet rack produce 44F | TXV starving. Pulled strainer, plugged with copper scale. Cleaned strainer, new drier on the circuit. | S. Tanaka | 3.5 | Valve | Closed |
| 25-005938 | 2025-04-07 08:00 | 2025-04-07 12:00 | 118 | RTU-1 to RTU-6 | HVAC | 4 | Quarterly PM rooftops | Complete. RTU-4 low on charge, quoted. | Coast Air |   | HVAC PM | Closed |
| 25-006124 | 2025-04-10 10:30 | 2025-04-10 13:30 | 118 | Frozen doors A-05 | General | 3 | Door heater/light out | Replaced LED driver. | Store maint | 1.5 | Lighting | Closed |
| 25-006359 | 2025-04-14 05:00 | 2025-04-16 18:00 | 118 | Low temp rack | Refrigeration | Proj | Low temp rack gas conversion to R-448A (capital 24-0931) | Complete. See retrofit completion sheet. | S. Tanaka | 62 | Project | Closed |
| 25-006851 | 2025-04-22 08:00 | 2025-04-22 12:30 | 118 | Rack B | Refrigeration | Proj | One week check after conversion | Trim charge. Cases at temp. Sheet to file. | S. Tanaka | 4.5 | Project | Closed |
| 25-006966 | 2025-04-24 04:15 | 2025-04-24 07:00 | 118 | Rack B | Refrigeration | 2 | Oil level fail comp 3 | Added oil, reset. Running. | C. Meyer | 2.5 | Oil | Closed |
| 25-007297 | 2025-04-29 16:10 | 2025-04-29 20:10 | 118 | RTU-4 | HVAC | 3 | Pharmacy warm | Leak at condenser tee, repaired. Added 6 lb R-410A. | C. Meyer | 1.5 | HVAC | Closed |
| 25-007454 | 2025-05-02 05:30 | 2025-05-02 08:00 | 118 | Rack A | Refrigeration | 2 | Frozen food warm, oil fail comp 2 | Oil fail on comp 2. Reset, added oil. | J. Warren | 2.5 | Oil | Closed |
| 25-007708 | 2025-05-06 09:00 | 2025-05-06 13:00 | 118 | Rack B | Refrigeration | 4 | High receiver level, spring change over | Pulled winter charge back out. Receiver 41%. | J. Warren | 4 | Other | Closed |
| 25-007828 | 2025-05-08 08:00 | 2025-05-08 09:30 | 118 | Cases | General | 3 | Monthly case cleaning, produce | Done. | Store maint | 1.5 | Cleaning | Closed |
| 25-008151 | 2025-05-13 15:10 | 2025-05-20 15:45 | 118 | Rack A | Refrigeration | 2 | Leak alarm | Pinhole in liquid line behind the rack. Bad braze. Patched, leak checked OK. 2 jugs. | J. Warren | 7 | Refrigerant leak | Closed |
| 25-008266 | 2025-05-15 12:40 | 2025-05-15 16:40 | 118 | Ice machine | Refrigeration | 3 | No ice | Water filter plugged. | S. Tanaka | 1.5 | Ice machine | Closed |
| 25-008684 | 2025-05-22 09:00 | 2025-05-22 11:00 | 118 | Deli hood | General | 3 | Hood fan belt | Belt replaced. | Store maint | 1 | General | Closed |
| 25-008987 | 2025-05-27 08:00 | 2025-05-27 08:30 | 118 | Rack A | Refrigeration | 4 | Recheck liquid line | Good, no leak. | J. Warren | 0.5 | Follow-up | Closed |
| 25-008989 | 2025-05-27 09:00 | 2025-05-27 12:40 | 118 | Rack B | Refrigeration | 3 | Low receiver level | Access valve core leaking on suction header. New core and cap, soap tested. Topped off. | J. Warren | 3.5 | Refrigerant leak | Closed |
| 25-009204 | 2025-05-30 22:40 | 2025-05-31 01:30 | 118 | Rack B | Refrigeration | 2 | Oil level fail comp 3 | Oil low in glass. Added oil. Reset. | S. Tanaka | 3 | Oil | Closed |
| 25-009424 | 2025-06-03 12:30 | 2025-06-03 15:00 | 118 | CU-3 bakery/deli | Refrigeration | 2 | Bakery walk-in warm again | Low again. Checked all joints inside, no find. Topped off. | C. Meyer | 2.5 | Refrigerant leak | Closed |
| 25-009536 | 2025-06-05 08:00 | 2025-06-05 09:30 | 118 | Cases | General | 3 | Monthly case cleaning, frozen doors | Done. | Store maint | 1.5 | Cleaning | Closed |
| 25-009852 | 2025-06-10 13:00 | 2025-06-10 15:00 | 118 | Self-contained case #2 | Refrigeration | 3 | Energy drink cooler warm | Plug-in, R-290. Vendor swapped unit. | Vendor |   | Self-contained | Closed |
| 25-009891 | 2025-06-11 03:20 | 2025-06-11 06:10 | 118 | Rack B | Refrigeration | 2 | Oil level fail comp 3, comp 2 | Added oil. Cleaned oil regulator strainer, was clean. | C. Meyer | 3 | Oil | Closed |
| 25-010265 | 2025-06-17 07:15 | 2025-06-17 12:00 | 118 | Frozen doors B-05 | Refrigeration | 2 | Pizza/entree doors 18F, no comm to case | Case controller dead, water in the board. Replaced and set up new board. Pulling down. | C. Meyer | 4.5 | Controls | Closed |
| 25-010390 | 2025-06-19 08:00 | 2025-06-19 13:00 | 118 | Racks | Refrigeration | 3 | Q2 leak inspection, all systems | No leaks found. | C. Meyer | 5 | PM | Closed |
| 25-010781 | 2025-06-25 19:30 | 2025-06-25 21:30 | 118 | Leak panel | Refrigeration | 3 | Leak panel alarm zone 3 | Floor stripper fumes, crew stripping floor by walk-ins. Cleared, checked with handheld, nothing. | C. Meyer | 1.5 | False alarm | Closed |
| 25-011115 | 2025-07-01 05:00 | 2025-07-01 07:30 | 118 | Rack B | Refrigeration | 2 | Oil level fail comp 2 | Added oil, reset. | S. Tanaka | 2.5 | Oil | Closed |
| 25-011197 | 2025-07-02 14:20 | 2025-07-14 17:30 | 118 | Rack A condenser | Refrigeration | 3 | Condenser fan 3 not running | Motor open. Replaced motor. Also washed coil, it was packed with cottonwood and dirt. | C. Meyer | 6 | Fan motor | Closed |
| 25-011489 | 2025-07-07 08:00 | 2025-07-07 11:00 | 118 | RTU-1 to RTU-6 | HVAC | 4 | Quarterly PM rooftops | Complete. | Coast Air |   | HVAC PM | Closed |
| 25-011563 | 2025-07-08 14:20 | 2025-07-08 17:20 | 118 | RTU-5 | HVAC | 3 | Break room hot | Capacitor replaced. | Coast Air |   | HVAC | Closed |
| 25-011627 | 2025-07-09 15:35 | 2025-07-10 18:30 | 118 | Rack B | Refrigeration | 1 | Comp 3 down, frozen cases climbing | Comp 3 grounded. 112 degrees out. Replaced with reman. Running. | S. Tanaka | 13 | Compressor - overheated | Closed |
| 25-011913 | 2025-07-14 07:10 | 2025-07-14 16:30 | 118 | Rack A | Refrigeration | 1 | Comp 1 runs but no pumping | Valve plate bad. Installed valve plate kit and gaskets. Comp 1 back on. | C. Meyer | 9 | Compressor - valves | Closed |
| 25-012100 | 2025-07-17 08:00 | 2025-07-17 10:30 | 118 | Rack B | Refrigeration | 3 | Acid test after comp change | Negative. Cores changed. | S. Tanaka | 2.5 | Follow-up | Closed |
| 25-012347 | 2025-07-21 10:00 | 2025-07-21 12:00 | 118 | Walk-in freezer B-08 | General | 3 | Door not closing | Hinge cam replaced. | Store maint | 1.5 | Doors | Closed |
| 25-012544 | 2025-07-24 15:00 | 2025-07-24 17:00 | 118 | RTU-3 | HVAC | 3 | Front end hot | Economizer stuck open. Freed. | Coast Air |   | HVAC | Closed |
| 25-013261 | 2025-08-05 10:00 | 2025-08-05 14:30 | 118 | Dairy cases A-02 | Refrigeration | 2 | Dairy lineup freezing product | EPR stuck, not modulating. Replaced pilot. Set back to 28 SST. | S. Tanaka | 4.5 | Valve | Closed |
| 25-013379 | 2025-08-07 08:00 | 2025-08-07 10:00 | 118 | Cases | General | 3 | Monthly case cleaning, dairy | Done. | Store maint | 2.5 | Cleaning | Closed |

… (39 more rows in the original file)

## alarm\_log\_store118\_2025.csv

[Open the file](inputs/alarm_log_store118_2025.csv) · CSV table, 25 KB

| ALARM\_TIME | AREA | POINT | ALARM | VALUE | PRIORITY | ACK\_TIME | ACK\_BY |
|---|---|---|---|---|---|---|---|
| 01/04/2025 17:09 | CKT A-02 | CASE TEMP | HIGH TEMP | 17 F | MED | 01/04/2025 19:42 | NIGHT MGR |
| 01/05/2025 05:36 | CKT B-05 | CASE TEMP | HIGH TEMP | 42 F | MED | 01/05/2025 07:35 | STORE MGR |
| 01/05/2025 15:30 | RTU-1 | NET | NO COMM |   | LOW | 01/05/2025 21:41 | AUTO |
| 01/09/2025 13:04 | RTU-6 | NET | NO COMM |   | LOW | 01/09/2025 18:58 | AUTO |
| 01/11/2025 08:45 | CKT B-07 | CASE TEMP | HIGH TEMP | 42 F | MED | 01/11/2025 11:35 | NIGHT MGR |
| 01/14/2025 10:08 | CKT A-09 | CASE TEMP | HIGH TEMP | 13 F | MED | 01/14/2025 11:23 | NIGHT MGR |
| 01/15/2025 21:13 | CKT A-03 | CASE TEMP | HIGH TEMP | 18 F | MED | 01/15/2025 21:57 | STORE MGR |
| 01/17/2025 05:52 | LEAK DET | ZONE 1 | REFRIG LEAK | 140 PPM | CRIT | 01/17/2025 06:55 | JW |
| 01/17/2025 07:10 | CKT A-06 | CASE TEMP | HIGH TEMP | 10 F | MED | 01/17/2025 07:39 | NIGHT MGR |
| 01/17/2025 07:12 | BAKERY WIC | BOX TEMP | HIGH TEMP | 44 F | MED | 01/17/2025 10:12 | STORE MGR |
| 01/18/2025 22:10 | LEAK DET | ZONE 1 | REFRIG LEAK | 95 PPM | CRIT | 01/18/2025 23:01 | NIGHT MGR |
| 01/20/2025 00:05 | RTU-4 | NET | NO COMM |   | LOW | 01/20/2025 03:33 | AUTO |
| 01/20/2025 03:33 | LEAK DET | ZONE 1 | REFRIG LEAK | 110 PPM | CRIT | 01/20/2025 04:11 | NIGHT MGR |
| 01/20/2025 14:28 | CKT A-02 | CASE TEMP | HIGH TEMP | 13 F | MED | 01/20/2025 14:47 | NIGHT MGR |
| 01/20/2025 23:56 | CKT B-04 | CASE TEMP | HIGH TEMP | 46 F | MED | 01/21/2025 02:45 | NIGHT MGR |
| 01/21/2025 04:46 | CKT A-02 | CASE TEMP | HIGH TEMP | 13 F | MED | 01/21/2025 05:17 | STORE MGR |
| 01/22/2025 13:38 | CKT B-04 | CASE TEMP | HIGH TEMP | 47 F | MED | 01/22/2025 14:55 | STORE MGR |
| 01/23/2025 01:05 | PROD WIC DOOR | DOOR | DOOR AJAR | 30 MIN | LOW | 01/23/2025 01:45 | STORE MGR |
| 01/24/2025 00:11 | CKT B-01 | CASE TEMP | HIGH TEMP | 42 F | MED | 01/24/2025 01:51 | STORE MGR |
| 01/24/2025 04:14 | CKT B-07 | CASE TEMP | HIGH TEMP | 46 F | MED | 01/24/2025 06:55 | STORE MGR |
| 01/27/2025 19:07 | CKT A-06 | CASE TEMP | HIGH TEMP | 14 F | MED | 01/27/2025 20:55 | NIGHT MGR |
| 01/29/2025 03:30 | CKT A-01 | CASE TEMP | HIGH TEMP | 11 F | MED | 01/29/2025 05:47 | NIGHT MGR |
| 01/29/2025 14:54 | CKT A-09 | CASE TEMP | HIGH TEMP | 14 F | MED | 01/29/2025 16:59 | STORE MGR |
| 01/31/2025 09:29 | CKT A-03 | CASE TEMP | HIGH TEMP | 9 F | MED | 01/31/2025 09:50 | STORE MGR |
| 01/31/2025 17:20 | CKT A-02 | CASE TEMP | HIGH TEMP | 8 F | MED | 01/31/2025 20:10 | STORE MGR |
| 02/01/2025 19:14 | RTU-1 | NET | NO COMM |   | LOW | 02/01/2025 23:16 | AUTO |
| 02/03/2025 10:16 | CKT A-01 | CASE TEMP | HIGH TEMP | 12 F | MED | 02/03/2025 12:13 | NIGHT MGR |
| 02/04/2025 10:23 | CKT A-09 | CASE TEMP | HIGH TEMP | 8 F | MED | 02/04/2025 11:16 | STORE MGR |
| 02/04/2025 18:42 | CKT A-04 | CASE TEMP | HIGH TEMP | 13 F | MED | 02/04/2025 18:56 | NIGHT MGR |
| 02/06/2025 03:50 | CKT B-06 | CASE TEMP | HIGH TEMP | 45 F | MED | 02/06/2025 06:14 | STORE MGR |
| 02/09/2025 16:17 | DAIRY WIC DOOR | DOOR | DOOR AJAR | 24 MIN | LOW | 02/09/2025 16:47 | STORE MGR |
| 02/10/2025 03:37 | CKT B-03 | CASE TEMP | HIGH TEMP | 44 F | MED | 02/10/2025 05:44 | NIGHT MGR |
| 02/11/2025 03:31 | SG-A | COMP 2 | PROOF FAIL |   | CRIT | 02/11/2025 03:59 | NIGHT MGR |
| 02/11/2025 09:55 | CKT A-02 | CASE TEMP | HIGH TEMP | 16 F | MED | 02/11/2025 11:15 | NIGHT MGR |
| 02/12/2025 04:13 | CKT A-03 | CASE TEMP | HIGH TEMP | 13 F | MED | 02/12/2025 06:17 | STORE MGR |
| 02/12/2025 15:10 | SG-A | COMP 2 | OIL LEVEL FAIL |   | CRIT | 02/12/2025 15:22 | STORE MGR |
| 02/14/2025 00:54 | CKT A-04 | CASE TEMP | HIGH TEMP | 12 F | MED | 02/14/2025 03:35 | STORE MGR |
| 02/14/2025 21:49 | RTU-2 | NET | NO COMM |   | LOW | 02/15/2025 00:02 | AUTO |
| 02/19/2025 01:17 | CKT B-08 | CASE TEMP | HIGH TEMP | 47 F | MED | 02/19/2025 03:20 | STORE MGR |
| 02/23/2025 10:20 | RTU-4 | NET | NO COMM |   | LOW | 02/23/2025 11:58 | AUTO |
| 02/24/2025 00:24 | PROD WIC DOOR | DOOR | DOOR AJAR | 21 MIN | LOW | 02/24/2025 01:24 | NIGHT MGR |
| 02/28/2025 07:25 | BAKERY WIC | BOX TEMP | HIGH TEMP | 43 F | MED | 02/28/2025 09:06 | STORE MGR |
| 02/28/2025 08:11 | CKT A-05 | CASE TEMP | HIGH TEMP | 11 F | MED | 02/28/2025 09:24 | STORE MGR |
| 02/28/2025 21:08 | RTU-3 | NET | NO COMM |   | LOW | 02/28/2025 22:02 | AUTO |
| 03/04/2025 11:54 | CKT B-04 | CASE TEMP | HIGH TEMP | 46 F | MED | 03/04/2025 12:01 | STORE MGR |
| 03/05/2025 06:44 | CKT B-05 | CASE TEMP | HIGH TEMP | 42 F | MED | 03/05/2025 07:01 | STORE MGR |
| 03/06/2025 02:34 | RTU-1 | NET | NO COMM |   | LOW | 03/06/2025 04:02 | AUTO |
| 03/07/2025 00:36 | CKT B-07 | CASE TEMP | HIGH TEMP | 43 F | MED | 03/07/2025 01:25 | NIGHT MGR |
| 03/07/2025 20:59 | CKT B-07 | CASE TEMP | HIGH TEMP | 46 F | MED | 03/07/2025 22:38 | NIGHT MGR |
| 03/08/2025 04:53 | CKT A-06 | CASE TEMP | HIGH TEMP | 19 F | MED | 03/08/2025 07:31 | STORE MGR |
| 03/09/2025 03:59 | CKT A-04 | CASE TEMP | HIGH TEMP | 11 F | MED | 03/09/2025 05:51 | STORE MGR |
| 03/09/2025 18:09 | CKT A-08 | CASE TEMP | HIGH TEMP | 18 F | MED | 03/09/2025 18:56 | STORE MGR |
| 03/11/2025 07:28 | CKT A-07 | CASE TEMP | HIGH TEMP | 11 F | MED | 03/11/2025 08:55 | STORE MGR |
| 03/12/2025 16:56 | CKT A-07 | CASE TEMP | HIGH TEMP | 19 F | MED | 03/12/2025 17:02 | NIGHT MGR |
| 03/12/2025 23:08 | BAKERY WIC | BOX TEMP | HIGH TEMP | 43 F | MED | 03/12/2025 23:41 | STORE MGR |
| 03/15/2025 03:01 | CKT A-05 | CASE TEMP | HIGH TEMP | 18 F | MED | 03/15/2025 05:07 | NIGHT MGR |
| 03/15/2025 09:52 | CKT A-01 | CASE TEMP | HIGH TEMP | 8 F | MED | 03/15/2025 11:22 | STORE MGR |
| 03/18/2025 01:56 | RTU-2 | NET | NO COMM |   | LOW | 03/18/2025 05:58 | AUTO |
| 03/19/2025 01:40 | CKT A-05 | CASE TEMP | HIGH TEMP | 15 F | MED | 03/19/2025 03:44 | NIGHT MGR |

… (260 more rows in the original file)

## compressor\_core\_reports\_2025.pdf

[Open the file](inputs/compressor_core_reports_2025.pdf) · PDF, 9 KB

```
--- page 1 of 4 ---
Empire Compressor Exchange
1180 S. Mill St, Colton, CA  |  Core inspection report
Report
CI-25-0318
Customer
Sierra Loma Markets
Customer tag
Store 118 low temp #2, rack A
Serial
11F60382L
Model
3DS3-1000-TFD
Motor
460-3-60, wye, suction gas cooled, 3
bearing
Received
02/14/2025
Inspected
03/04/2025
History on this serial
OEM build. Not an Empire unit. No warranty.
As received
Rotates free by hand. Motor grounded. Oil dark, burnt smell, acid number 0.41. Oil quantity normal.
Findings
Part
Found
Stator
Phases A and B overheated evenly over their whole length, both end turns, varnish
charred. Phase C clean, original color. Ground through A near the lead exit.
Rotor
No contact marks.
Main bearing, pump end
Clearance 0.0022 in. New spec 0.0015 to 0.0030.
Main bearing, center
0.0024 in.
Main bearing, motor end
0.0023 in.
Crankshaft, rods
Bright. No scoring.
Pistons, rings
Normal for age.
Valve plate, reeds
Light varnish. Reeds whole.
Oil screen
Carbon from motor.
Inspection code
MOTOR - GROUNDED (M2)
Photos on file: 14
This report lists what was found inside the compressor. Empire does not see the system it came out of and does not state what the
system did to it. Warranty disposition, where one applies, is made after the customer returns the claim form with the cause of failure.

--- page 2 of 4 ---
Empire Compressor Exchange
1180 S. Mill St, Colton, CA  |  Core inspection report
Report
CI-25-0877
Customer
Sierra Loma Markets
Customer tag
Store 118 low temp #3, rack B
Serial
09D27719L
Model
3DS3-1000-TFD
Motor
460-3-60, wye, suction gas cooled, 3
bearing
Received
07/14/2025
Inspected
08/06/2025
History on this serial
OEM build. Not an Empire unit. No warranty.
As received
Rotor drags when turned by hand. Motor grounded. Oil 58 oz (full charge 115), light in color, acid number 0.03.
Findings
Part
Found
Stator
One burnt spot, about 1 in. across, low side of the bore, mid stack. Rest of all three phases
clean, original color.
Rotor
Polished rub over the lower arc, full length of stack.
Main bearing, pump end
Clearance 0.0028 in. New spec 0.0015 to 0.0030.
Main bearing, center
0.0071 in. Babbitt wiped.
Main bearing, motor end
0.0098 in. Babbitt wiped, backing showing.
Crankshaft
Scoring light at pump end, heavier toward the motor end.
Rods
#3 worn, #1 and #2 light.
Pistons, rings
Normal for age. No scuffing.
Valve plate, reeds
Clean. No discoloration. Reeds whole.
Oil screen
Babbitt fines.
Inspection code
MOTOR - GROUNDED (M2)
Photos on file: 17
This report lists what was found inside the compressor. Empire does not see the system it came out of and does not state what the
system did to it. Warranty disposition, where one applies, is made after the customer returns the claim form with the cause of failure.

--- page 3 of 4 ---
Empire Compressor Exchange
1180 S. Mill St, Colton, CA  |  Core inspection report
Report
CI-25-1204
Customer
Sierra Loma Markets
Customer tag
Store 118 rack B #2
Serial
RX-24-88150
Model
3DS3-1000-TFD (reman)
Motor
460-3-60, wye, suction gas cooled, 3
bearing
Received
10/07/2025
Inspected
11/13/2025
History on this serial
Empire reman. Shipped 01/27/2025, invoiced 02/12/2025. Build sheet: bearings pump 0.0019, center 0.0020,
motor end 0.0021 in. Stator new, surge tested. Run test 2 h, passed. Sister units in the same batch: 22 shipped,
no other returns.
As received
Rotor drags. Motor grounded. Oil 49 oz (full charge 115), light in color, foamed when warmed, acid number 0.04.
Findings
Part
Found
Stator
One burnt spot, low side of the bore, toward motor end. Rest of all three phases clean.
Rotor
Rub over the lower arc.
Main bearing, pump end
Clearance 0.0025 in.
Main bearing, center
0.0066 in. Babbitt wiped.
Main bearing, motor end
0.0094 in. Babbitt wiped.
Crankshaft
Scoring heavier toward the motor end.
Rods
#3 worn.
Pistons, rings
Like new.
Valve plate, reeds
Clean. No discoloration. Reeds whole.
Oil screen
Babbitt fines. No carbon.
Inspection code
MOTOR - GROUNDED (M2)
Photos on file: 21
This report lists what was found inside the compressor. Empire does not see the system it came out of and does not state what the
system did to it. Warranty disposition, where one applies, is made after the customer returns the claim form with the cause of failure.

--- page 4 of 4 ---
Empire Compressor Exchange
Core receiving notice
Receiver no.
CR-25-1466
Customer tag
Store 118 rack B #3
Serial
RX-25-10477 (Empire reman, shipped 06/30/2025)
Received
12/23/2025
Condition at dock
Will not turn by hand. Sight glass empty. Ports capped. Not opened.
Inspection
In line. Scheduled week of 01/26/2026.
```

## controller\_setpoints\_2025-12-30.txt

[Open the file](inputs/controller_setpoints_2025-12-30.txt) · text, 19 KB

```
STORE 118 RIVERSIDE   RACK CONTROLLER SETPOINT REPORT   PRINTED 12/30/2025 09:22   BY S TANAKA
UNIT 01  FW 4.08F01   NETWORK NODES 41   ALL APPLICATIONS

--------------------------------------------------------------------------
GENERAL                           SYSTEM                  MOD 04/16/2025
  TIME ZONE           PACIFIC         DST                 AUTO
  UNITS               ENGLISH         LOG GROUPS          12
  DIAL OUT            ENABLED         ALARM HORN          OFF
--------------------------------------------------------------------------
SG-A  MEDIUM TEMP                 SUCTION GROUP           MOD 04/16/2025
  REFR TYPE           R407A           SUCT SETPT PSIG     29.5
  CTRL TYPE           PID             THROTTLE RANGE      4.0
  NUM COMPRESSORS     4               NUM CIRCUITS        8
  FLOAT SUCT          DISABLED        COMP ORDER          FIXED 1-2-3-4
  LOW SUCT CUTOUT     12.0            PUMP DOWN           DISABLED
--------------------------------------------------------------------------
COND-A                            AIR COOLED CONDENSER    MOD 04/16/2025
  REFR TYPE           R407A           CTRL TYPE           FLOAT TD
  TD SETPT F          12.0            MIN HEAD PSIG       180
  NUM FANS            4               FAN MIN OFF         0:30
  HIGH HEAD ALM       330             HIGH HEAD TRIP      375
--------------------------------------------------------------------------
SG-A COMP 1                       COMPRESSOR              MOD 03/08/2022
  HP                  20              CTRL                CONTACTOR
  PROOF               CT              MIN ON              0:02
  MIN OFF             0:03            OIL FAIL DELAY      120 SEC
  DISCH TEMP ALM F    255             DISCH TEMP TRIP F   275
--------------------------------------------------------------------------
SG-A COMP 2                       COMPRESSOR              MOD 03/08/2022
  HP                  20              CTRL                CONTACTOR
  PROOF               CT              MIN ON              0:02
  MIN OFF             0:03            OIL FAIL DELAY      120 SEC
  DISCH TEMP ALM F    255             DISCH TEMP TRIP F   275
--------------------------------------------------------------------------
SG-A COMP 3                       COMPRESSOR              MOD 03/08/2022
  HP                  20              CTRL                CONTACTOR
  PROOF               CT              MIN ON              0:02
  MIN OFF             0:03            OIL FAIL DELAY      120 SEC
  DISCH TEMP ALM F    255             DISCH TEMP TRIP F   275
--------------------------------------------------------------------------
SG-A COMP 4                       COMPRESSOR              MOD 03/08/2022
  HP                  20              CTRL                CONTACTOR
  PROOF               CT              MIN ON              0:02
  MIN OFF             0:03            OIL FAIL DELAY      120 SEC
  DISCH TEMP ALM F    255             DISCH TEMP TRIP F   275
--------------------------------------------------------------------------
SG-B  LOW TEMP                    SUCTION GROUP           MOD 04/16/2025
  REFR TYPE           R448A           SUCT SETPT PSIG     12.5
  CTRL TYPE           PID             THROTTLE RANGE      4.0
  NUM COMPRESSORS     4               NUM CIRCUITS        9
  FLOAT SUCT          DISABLED        COMP ORDER          FIXED 2-3-1-4
  LOW SUCT CUTOUT     2.0             PUMP DOWN           DISABLED
--------------------------------------------------------------------------
COND-B                            AIR COOLED CONDENSER    MOD 04/16/2025
  REFR TYPE           R448A           CTRL TYPE           FLOAT TD
  TD SETPT F          10.0            MIN HEAD PSIG       170
  NUM FANS            3               FAN MIN OFF         0:30
  HIGH HEAD ALM       375             HIGH HEAD TRIP      400
--------------------------------------------------------------------------
SG-B COMP 1                       COMPRESSOR              MOD 04/16/2025
  HP                  10              CTRL                CONTACTOR
  PROOF               CT              MIN ON              0:02
  MIN OFF             0:03            OIL FAIL DELAY      120 SEC
  DISCH TEMP ALM F    255             DISCH TEMP TRIP F   275
  LIQ INJ ENABLE F    225             LIQ INJ OUTPUT      0 PCT
--------------------------------------------------------------------------
SG-B COMP 2                       COMPRESSOR              MOD 04/16/2025
  HP                  10              CTRL                CONTACTOR
  PROOF               CT              MIN ON              0:02
  MIN OFF             0:03            OIL FAIL DELAY      120 SEC
  DISCH TEMP ALM F    255             DISCH TEMP TRIP F   275
  LIQ INJ ENABLE F    225             LIQ INJ OUTPUT      0 PCT
--------------------------------------------------------------------------
SG-B COMP 3                       COMPRESSOR              MOD 04/16/2025
  HP                  10              CTRL                CONTACTOR
  PROOF               CT              MIN ON              0:02
  MIN OFF             0:03            OIL FAIL DELAY      120 SEC
  DISCH TEMP ALM F    255             DISCH TEMP TRIP F   275
  LIQ INJ ENABLE F    225             LIQ INJ OUTPUT      0 PCT
--------------------------------------------------------------------------
SG-B COMP 4                       COMPRESSOR              MOD 04/16/2025
  HP                  10              CTRL                CONTACTOR
  PROOF               CT              MIN ON              0:02
  MIN OFF             0:03            OIL FAIL DELAY      120 SEC
  DISCH TEMP ALM F    255             DISCH TEMP TRIP F   275
  LIQ INJ ENABLE F    225             LIQ INJ OUTPUT      0 PCT
--------------------------------------------------------------------------
CKT A-01  Dairy multideck 1-4     CIRCUIT                 MOD 04/16/2025
  TEMP SETPT F        28              VALVE               EPR / TXV
  REFR TYPE           R407A           DEFROST TYPE        OFF CYCLE
  DEFROSTS/DAY        4               TERM TEMP F         48
  FAIL SAFE           0:45            DRIP                0:00
--------------------------------------------------------------------------
CKT A-02  Dairy multideck 5-9     CIRCUIT                 MOD 08/05/2025
  TEMP SETPT F        28              VALVE               EPR / TXV
  REFR TYPE           R407A           DEFROST TYPE        OFF CYCLE
  DEFROSTS/DAY        4               TERM TEMP F         48
  FAIL SAFE           0:45            DRIP                0:00
--------------------------------------------------------------------------
CKT A-03  Deli island             CIRCUIT                 MOD 04/16/2025
  TEMP SETPT F        24              VALVE               EPR / TXV
  REFR TYPE           R407A           DEFROST TYPE        OFF CYCLE
  DEFROSTS/DAY        4               TERM TEMP F         48
  FAIL SAFE           0:45            DRIP                0:00
--------------------------------------------------------------------------
CKT A-04  Wet rack produce        CIRCUIT                 MOD 04/16/2025
  TEMP SETPT F        32              VALVE               EPR / TXV
  REFR TYPE           R407A           DEFROST TYPE        OFF CYCLE
  DEFROSTS/DAY        4               TERM TEMP F         48
  FAIL SAFE           0:45            DRIP                0:00
--------------------------------------------------------------------------
CKT A-05  Produce multideck       CIRCUIT                 MOD 04/16/2025
  TEMP SETPT F        30              VALVE               EPR / TXV
  REFR TYPE           R407A           DEFROST TYPE        OFF CYCLE
  DEFROSTS/DAY        4               TERM TEMP F         48
  FAIL SAFE           0:45            DRIP                0:00
--------------------------------------------------------------------------
CKT A-06  Beverage walk-in        CIRCUIT                 MOD 04/16/2025
  TEMP SETPT F        31              VALVE               EPR / TXV
  REFR TYPE           R407A           DEFROST TYPE        OFF CYCLE
  DEFROSTS/DAY        3               TERM TEMP F         48
  FAIL SAFE           0:45            DRIP                0:00
--------------------------------------------------------------------------
CKT A-07  Service meat            CIRCUIT                 MOD 04/16/2025
  TEMP SETPT F        24              VALVE               EPR / TXV
  REFR TYPE           R407A           DEFROST TYPE        OFF CYCLE
  DEFROSTS/DAY        3               TERM TEMP F         48
  FAIL SAFE           0:45            DRIP                0:00
--------------------------------------------------------------------------
CKT A-08  Meat prep / walk-ins    CIRCUIT                 MOD 04/16/2025
  TEMP SETPT F        26              VALVE               EPR / TXV
  REFR TYPE           R407A           DEFROST TYPE        OFF CYCLE
  DEFROSTS/DAY        3               TERM TEMP F         48
  FAIL SAFE           0:45            DRIP                0:00
--------------------------------------------------------------------------
CKT B-01  Frozen dinner doors     CIRCUIT                 MOD 04/16/2025
  TEMP SETPT F        -5              VALVE               CASE CTRL CC-B01
  DEFROST TYPE        ELECTRIC        DEFROSTS/DAY        2
  TERM TEMP F         48              FAIL SAFE           0:45
  DRIP                0:05            FAN DELAY F         20
--------------------------------------------------------------------------
CKT B-02  Frozen doors breakfast  CIRCUIT                 MOD 10/23/2025
  TEMP SETPT F        -5              VALVE               CASE CTRL CC-B02
  DEFROST TYPE        ELECTRIC        DEFROSTS/DAY        2
  TERM TEMP F         48              FAIL SAFE           0:45
  DRIP                0:05            FAN DELAY F         20
--------------------------------------------------------------------------
CKT B-03  Frozen doors vegetable  CIRCUIT                 MOD 04/16/2025
  TEMP SETPT F        -5              VALVE               CASE CTRL CC-B03
  DEFROST TYPE        ELECTRIC        DEFROSTS/DAY        2
  TERM TEMP F         48              FAIL SAFE           0:45
  DRIP                0:05            FAN DELAY F         20
--------------------------------------------------------------------------
CKT B-04  Ice cream doors         CIRCUIT                 MOD 04/16/2025
  TEMP SETPT F        -12             VALVE               CASE CTRL CC-B04
  DEFROST TYPE        ELECTRIC        DEFROSTS/DAY        2
  TERM TEMP F         48              FAIL SAFE           0:45
  DRIP                0:05            FAN DELAY F         20
--------------------------------------------------------------------------
CKT B-05  Pizza / entree doors    CIRCUIT                 MOD 04/16/2025
  TEMP SETPT F        -5              VALVE               CASE CTRL CC-B05
  DEFROST TYPE        ELECTRIC        DEFROSTS/DAY        2
  TERM TEMP F         48              FAIL SAFE           0:45
  DRIP                0:05            FAN DELAY F         20
--------------------------------------------------------------------------
CKT B-06  Frozen meat coffin      CIRCUIT                 MOD 04/16/2025
  TEMP SETPT F        -5              VALVE               CASE CTRL CC-B06
  DEFROST TYPE        ELECTRIC        DEFROSTS/DAY        2
  TERM TEMP F         48              FAIL SAFE           0:45
  DRIP                0:05            FAN DELAY F         20
--------------------------------------------------------------------------
CKT B-07  Frozen seafood coffin   CIRCUIT                 MOD 04/16/2025
  TEMP SETPT F        -5              VALVE               CASE CTRL CC-B07
  DEFROST TYPE        ELECTRIC        DEFROSTS/DAY        2
  TERM TEMP F         48              FAIL SAFE           0:45
  DRIP                0:05            FAN DELAY F         20
--------------------------------------------------------------------------
CKT B-08  Walk-in freezer         CIRCUIT                 MOD 04/16/2025
  TEMP SETPT F        -5              VALVE               TXV / SOLENOID
  DEFROST TYPE        ELECTRIC        DEFROSTS/DAY        2
  TERM TEMP F         48              FAIL SAFE           0:45
  DRIP                0:05            FAN DELAY F         20
--------------------------------------------------------------------------
CKT B-09  Ice cream walk-in       CIRCUIT                 MOD 04/16/2025
  TEMP SETPT F        -12             VALVE               TXV / SOLENOID
  DEFROST TYPE        ELECTRIC        DEFROSTS/DAY        2
  TERM TEMP F         48              FAIL SAFE           0:45
  DRIP                0:05            FAN DELAY F         20
--------------------------------------------------------------------------
CC-B01                            CASE CONTROLLER         MOD 11/09/2022
  NODE                21              FW                  2.11
  VALVE TYPE          EEV BIPOLAR     VALVE STEPS         1596
  SH CTRL             ENABLED         SH SETPT F          8.0
  SH MIN F            4.0             EVAP PRESS SRC      NET SG SUCT
  REFR TYPE           R404A           COIL OUT PROBE      NTC 10K
  MAX OPEN PCT        100             START PCT           45
  RECOVERY PCT        100             PROBE OFFSET F      0.0
--------------------------------------------------------------------------
CC-B02                            CASE CONTROLLER         MOD 11/09/2022
  NODE                22              FW                  2.11
  VALVE TYPE          EEV BIPOLAR     VALVE STEPS         1596
  SH CTRL             ENABLED         SH SETPT F          8.0
  SH MIN F            4.0             EVAP PRESS SRC      NET SG SUCT
  REFR TYPE           R404A           COIL OUT PROBE      NTC 10K
  MAX OPEN PCT        100             START PCT           45
  RECOVERY PCT        100             PROBE OFFSET F      0.0
--------------------------------------------------------------------------
CC-B03                            CASE CONTROLLER         MOD 11/10/2022
  NODE                23              FW                  2.11
  VALVE TYPE          EEV BIPOLAR     VALVE STEPS         1596
  SH CTRL             ENABLED         SH SETPT F          8.0
  SH MIN F            4.0             EVAP PRESS SRC      NET SG SUCT
  REFR TYPE           R404A           COIL OUT PROBE      NTC 10K
  MAX OPEN PCT        100             START PCT           45
  RECOVERY PCT        100             PROBE OFFSET F      0.0
--------------------------------------------------------------------------
CC-B04                            CASE CONTROLLER         MOD 11/09/2022
  NODE                24              FW                  2.11
  VALVE TYPE          EEV BIPOLAR     VALVE STEPS         1596
  SH CTRL             ENABLED         SH SETPT F          8.0
  SH MIN F            4.0             EVAP PRESS SRC      NET SG SUCT
  REFR TYPE           R404A           COIL OUT PROBE      NTC 10K
  MAX OPEN PCT        100             START PCT           45
  RECOVERY PCT        100             PROBE OFFSET F      0.0
--------------------------------------------------------------------------
CC-B05                            CASE CONTROLLER         MOD 06/17/2025
  NODE                25              FW                  2.31
  VALVE TYPE          EEV BIPOLAR     VALVE STEPS         1596
  SH CTRL             ENABLED         SH SETPT F          8.0
  SH MIN F            4.0             EVAP PRESS SRC      NET SG SUCT
  REFR TYPE           R448A           COIL OUT PROBE      NTC 10K
  MAX OPEN PCT        100             START PCT           45
  RECOVERY PCT        100             PROBE OFFSET F      0.0
--------------------------------------------------------------------------
CC-B06                            CASE CONTROLLER         MOD 11/09/2022
  NODE                26              FW                  2.11
  VALVE TYPE          EEV BIPOLAR     VALVE STEPS         1596
  SH CTRL             ENABLED         SH SETPT F          8.0
  SH MIN F            4.0             EVAP PRESS SRC      NET SG SUCT
  REFR TYPE           R404A           COIL OUT PROBE      NTC 10K
  MAX OPEN PCT        100             START PCT           45
  RECOVERY PCT        100             PROBE OFFSET F      0.0
--------------------------------------------------------------------------
CC-B07                            CASE CONTROLLER         MOD 11/09/2022
  NODE                27              FW                  2.11
  VALVE TYPE          EEV BIPOLAR     VALVE STEPS         1596
  SH CTRL             ENABLED         SH SETPT F          8.0
  SH MIN F            4.0             EVAP PRESS SRC      NET SG SUCT
  REFR TYPE           R404A           COIL OUT PROBE      NTC 10K
  MAX OPEN PCT        100             START PCT           45
  RECOVERY PCT        100             PROBE OFFSET F      0.0
--------------------------------------------------------------------------
LEAK DET ZONE 1  MACHINE ROOM     ANALOG INPUT            MOD 03/08/2022
  RANGE PPM           0-1000          ALARM PPM           45
  DELAY               0:10            SENSOR              INFRARED
--------------------------------------------------------------------------
LEAK DET ZONE 2  PIPE CHASE / REAR OF RACKSANALOG INPUT            MOD 03/08/2022
  RANGE PPM           0-1000          ALARM PPM           45
  DELAY               0:10            SENSOR              INFRARED
--------------------------------------------------------------------------
LEAK DET ZONE 3  WALK-IN AREA     ANALOG INPUT            MOD 03/08/2022
  RANGE PPM           0-1000          ALARM PPM           45
  DELAY               0:10            SENSOR              INFRARED
--------------------------------------------------------------------------
LEAK DET ZONE 4  SALES FLOOR TRENCHANALOG INPUT            MOD 03/08/2022
  RANGE PPM           0-1000          ALARM PPM           45
  DELAY               0:10            SENSOR              INFRARED
--------------------------------------------------------------------------
RTU-1                             ROOFTOP UNIT            MOD 03/09/2022
  COOL SETPT F        74              HEAT SETPT F        68
  STAGES C/H          2/2             OCC SCHED           24 HR
--------------------------------------------------------------------------
RTU-2                             ROOFTOP UNIT            MOD 03/09/2022
  COOL SETPT F        74              HEAT SETPT F        68
  STAGES C/H          2/2             OCC SCHED           24 HR
--------------------------------------------------------------------------
RTU-3                             ROOFTOP UNIT            MOD 03/09/2022
  COOL SETPT F        74              HEAT SETPT F        68
  STAGES C/H          2/2             OCC SCHED           24 HR
--------------------------------------------------------------------------
RTU-4                             ROOFTOP UNIT            MOD 03/09/2022
  COOL SETPT F        74              HEAT SETPT F        68
  STAGES C/H          2/2             OCC SCHED           24 HR
--------------------------------------------------------------------------
RTU-5                             ROOFTOP UNIT            MOD 03/09/2022
  COOL SETPT F        74              HEAT SETPT F        68
  STAGES C/H          2/2             OCC SCHED           24 HR
--------------------------------------------------------------------------
RTU-6                             ROOFTOP UNIT            MOD 03/09/2022
  COOL SETPT F        74              HEAT SETPT F        68
  STAGES C/H          2/2             OCC SCHED           24 HR
--------------------------------------------------------------------------
END OF REPORT
```

## cylinder\_log\_2025.xlsx

[Open the file](inputs/cylinder_log_2025.xlsx) · Excel workbook, 15 KB

**Sheet: 2025**

| Refrigerant cylinder log - Inland district trucks |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Weights are gross, lb, off the truck scale. OUT = put in system. REC = recovered from system. RET = recovered gas put back. |   |   |   |   |   |   |   |   |   |   |   |
| Date | Cylinder | Refrigerant | New / Recov | Store | System | Wt before | Wt after | Move | Tech | WO | Remarks |
| 2025-01-03 | V4-2409 | R-404A | New | 104 | Rack C | 30.5 | 27 | OUT | ST | 25-000193 |   |
| 2025-01-07 | V8-2409 | R-448A | New | 122 | WIF | 31.5 | 22.5 | OUT | CM | 25-000453 |   |
| 2025-01-09 | V7-2408 | R-407A | New | 118 | Rack B | 31 | 6 | OUT | JW | 25-000567 | winter chg |
| 2025-01-09 | V7-2418 | R-407A | New | 118 | Rack B | 32 | 7 | OUT | JW | 25-000567 | winter chg |
| 2025-01-09 | V7-2422 | R-407A | New | 118 | Rack B | 31 | 26 | OUT | JW | 25-000567 | winter chg |
| 2025-01-13 | V4-2409 | R-404A | New | 104 | CU-1 | 27 | 6.5 | OUT | ST | 25-000794 |   |
| 2025-01-13 | V4-2417 | R-404A | New | 104 | CU-1 | 31 | 26 | OUT | ST | 25-000794 |   |
| 2025-01-20 | V4-2422 | R-404A | New | 104 | Rack A | 30 | 6 | OUT | CM | 25-001245 |   |
| 2025-01-20 | V4-2430 | R-404A | New | 104 | Rack A | 30 | 29.5 | OUT | CM | 25-001245 |   |
| 2025-01-21 | V4-2437 | R-404A | New | 118 | Rack A | 30.5 | 6.5 | OUT | JW | 25-001053 |   |
| 2025-01-21 | V4-2443 | R-404A | New | 118 | Rack A | 31 | 8 | OUT | JW | 25-001053 |   |
| 2025-01-21 | V4-2443 | R-404A | New | 122 | WIF | 8 | 7 | OUT | JW |   |   |
| 2025-01-21 | V4-2453 | R-404A | New | 122 | WIF | 30.5 | 18 | OUT | JW |   |   |
| 2025-01-22 | V34-2408 | R-134a | New | 131 | bev cooler | 36 | 30.5 | OUT | ST | 25-001348 |   |
| 2025-01-27 | V8-2414 | R-448A | New | 139 | WIF | 31.5 | 6.5 | OUT | ST | 25-001684 |   |
| 2025-01-27 | V8-2423 | R-448A | New | 139 | WIF | 32 | 29.5 | OUT | ST | 25-001684 |   |
| 2025-01-31 | V8-2423 | R-448A | New | 139 | Rack C | 29.5 | 8.5 | OUT | ST | 25-001908 |   |
| 2025-02-07 | V10-2411 | R-410A | New | 104 | RTU-1 | 31.5 | 27 | OUT | ST | 25-002333 |   |
| 2025-02-11 | V8-2409 | R-448A | New | 139 | Rack B | 22.5 | 18.5 | OUT | CM | 25-002613 |   |
| 2025-02-12 | R4-111 | R-404A | Recov | 118 | Rack A | 26.5 | 37.5 | REC | JW | 25-002640 | comp 2 swap |
| 2025-02-12 | R4-111 | R-404A | Recov | 118 | Rack A | 37.5 | 26.5 | RET | JW | 25-002640 | put back |
| 2025-02-12 | V8-2409 | R-448A | New | 131 | Rack C | 18.5 | 8 | OUT | CM | 25-002661 |   |
| 2025-02-18 | V10-2417 | R-410A | New | 104 | RTU-2 | 32 | 25.5 | OUT | JW | 25-003003 |   |
| 2025-02-18 | V4-2417 | R-404A | New | 131 | prod WIC | 26 | 18 | OUT | ST | 25-003014 |   |
| 2025-02-19 | V4-2417 | R-404A | New | 104 | CU-1 | 18 | 7 | OUT | ST |   |   |
| 2025-02-19 | V4-2457 | R-404A | New | 104 | CU-1 | 30.5 | 13 | OUT | ST |   |   |
| 2025-02-21 | V34-2408 | R-134a | New | 122 | floral | 30.5 | 26.5 | OUT | ST | 25-003185 |   |
| 2025-02-24 | V7-2431 | R-407A | New | 118 | Dairy 3 | 32 | 7 | OUT | ST | 25-003077 |   |
| 2025-02-24 | V7-2435 | R-407A | New | 118 | Dairy 3 | 31 | 17.5 | OUT | ST | 25-003077 |   |
| 2025-02-26 | V4-2430 | R-404A | New | 131 | prod WIC | 29.5 | 20 | OUT | CM | 25-003510 |   |
| 2025-02-26 | V8-2430 | R-448A | New | 139 | Rack B | 31.5 | 28 | OUT | JW |   |   |
| 2025-02-27 | V4-2430 | R-404A | New | 118 | bakery | 20 | 10.5 | OUT | CM |   |   |
| 2025-03-03 | V4-2453 | R-404A | New | 131 | dairy | 18 | 6.5 | OUT | JW | 25-003801 |   |
| 2025-03-03 | V4-2466 | R-404A | New | 131 | dairy | 30.5 | 8.5 | OUT | JW | 25-003801 |   |
| 2025-03-04 | V10-2425 | R-410A | New | 131 | RTU-1 | 31 | 24 | OUT | CM |   |   |
| 2025-03-05 | V7-2422 | R-407A | New | 122 | Rack C | 26 | 6 | OUT | JW | 25-003930 |   |
| 2025-03-05 | V7-2444 | R-407A | New | 122 | Rack C | 32 | 28.5 | OUT | JW | 25-003930 |   |
| 2025-03-18 | V4-2430 | R-404A | New | 118 | A-06 | 10.5 | 6 | OUT | CM | 25-004719 |   |
| 2025-03-18 | V4-2472 | R-404A | New | 118 | A-06 | 30.5 | 6.5 | OUT | CM | 25-004719 |   |
| 2025-03-18 | V4-2481 | R-404A | New | 118 | A-06 | 30.5 | 25.5 | OUT | CM | 25-004719 |   |
| 2025-03-24 | V8-2409 | R-448A | New | 131 | A rack | 8 | 6.5 | OUT | CM | 25-005092 |   |
| 2025-03-24 | V8-2435 | R-448A | New | 131 | A rack | 32 | 7 | OUT | CM | 25-005092 |   |
| 2025-03-24 | V8-2445 | R-448A | New | 131 | A rack | 32 | 23 | OUT | CM | 25-005092 |   |
| 2025-03-26 | V8-2430 | R-448A | New | 122 | Rack A | 28 | 23 | OUT | JW | 25-005208 |   |
| 2025-03-27 | V7-2435 | R-407A | New | 131 | Rack B | 17.5 | 6 | OUT | ST |   |   |
| 2025-03-27 | V7-2449 | R-407A | New | 131 | Rack B | 31 | 17 | OUT | ST |   |   |
| 2025-03-31 | V4-2457 | R-404A | New | 104 | WIF | 13 | 6.5 | OUT | ST | 25-005493 |   |
| 2025-03-31 | V4-2488 | R-404A | New | 104 | WIF | 30 | 18.5 | OUT | ST | 25-005493 |   |
| 2025-04-01 | V4-2488 | R-404A | New | 131 | Rack A | 18.5 | 6 | OUT | ST |   |   |
| 2025-04-01 | V4-2493 | R-404A | New | 131 | Rack A | 30 | 10.5 | OUT | ST |   |   |
| 2025-04-04 | V7-2449 | R-407A | New | 139 | prod WIC | 17 | 6 | OUT | ST | 25-005761 |   |
| 2025-04-04 | V7-2457 | R-407A | New | 139 | prod WIC | 32 | 7 | OUT | ST | 25-005761 |   |
| 2025-04-04 | V7-2465 | R-407A | New | 139 | prod WIC | 31 | 29 | OUT | ST | 25-005761 |   |
| 2025-04-10 | V7-2444 | R-407A | New | 131 | A rack | 28.5 | 7 | OUT | JW |   |   |
| 2025-04-10 | V7-2472 | R-407A | New | 131 | A rack | 32 | 29 | OUT | JW |   |   |
| 2025-04-14 | R4-B018 | R-404A | Recov | 118 | LT rack conv | 74.5 | 279.5 | REC | ST | 25-006359 | to reclaim |
| 2025-04-14 | R4-B022 | R-404A | Recov | 118 | LT rack conv | 75 | 285.5 | REC | ST | 25-006359 | to reclaim |

… (122 more rows in the original file)

## low\_temp\_rack\_trend\_3wks.csv

[Open the file](inputs/low_temp_rack_trend_3wks.csv) · CSV table, 244 KB

| TIME | SG\_SUCT\_PSIG | SG\_SST\_F | SG\_RGT\_F | SG\_DISCH\_PSIG | C2\_DISCH\_F | C3\_DISCH\_F | C2\_SUMP\_F | C3\_SUMP\_F | LIQ\_INJ\_PCT | CC01\_COILOUT\_F | CC01\_SH\_F | CC02\_COILOUT\_F | CC02\_SH\_F | CC03\_COILOUT\_F | CC03\_SH\_F |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 03/10/2025 00:00 | 15.6 | -21.7 | 11.5 | 193 | 192 | 195 | 109 | 108 | 0 | -13.4 | 8.3 | -13.6 | 8.1 | -15.1 | 6.6 |
| 03/10/2025 00:15 | 15.5 | -21.9 | 11.4 | 192 | 193 | 196 | 111 | 108 | 0 | -14.8 | 7.1 | -13.9 | 8.0 | -12.9 | 9.0 |
| 03/10/2025 00:30 | 15.8 | -21.4 | 11.5 | 197 | 195 | 198 | 106 | 107 | 0 | -13.4 | 8.1 | -14.2 | 7.2 | -14.1 | 7.3 |
| 03/10/2025 00:45 | 15.7 | -21.6 | 6.2 | 187 | 189 | 194 | 108 | 107 | 0 | -12.8 | 8.9 | -11.7 | 9.9 | -13.8 | 7.8 |
| 03/10/2025 01:00 | 15.7 | -21.5 | 8.2 | 194 | 194 | 195 | 111 | 103 | 0 | 33.2 | DEF | -13.2 | 8.3 | -15.0 | 6.5 |
| 03/10/2025 01:15 | 16.3 | -20.7 | 6.0 | 188 | 196 | 191 | 106 | 107 | 0 | 39.0 | DEF | -12.5 | 8.1 | -12.4 | 8.3 |
| 03/10/2025 01:30 | 15.9 | -21.2 | 8.2 | 182 | 192 | 191 | 110 | 109 | 0 | 36.6 | DEF | -13.1 | 8.1 | -14.2 | 7.0 |
| 03/10/2025 01:45 | 16.0 | -21.1 | 6.0 | 188 | 196 | 194 | 109 | 108 | 0 | -16.4 | 4.8 | -11.8 | 9.3 | -11.8 | 9.3 |
| 03/10/2025 02:00 | 15.4 | -21.9 | 2.8 | 188 | 191 | 193 | 103 | 108 | 0 | -15.8 | 6.1 | 33.6 | DEF | -14.6 | 7.4 |
| 03/10/2025 02:15 | 16.0 | -21.1 | 7.4 | 186 | 196 | 192 | 106 | 107 | 0 | -13.0 | 8.1 | 30.8 | DEF | -12.9 | 8.2 |
| 03/10/2025 02:30 | 16.0 | -21.1 | 10.1 | 187 | 193 | 196 | 107 | 106 | 0 | -12.4 | 8.7 | 47.6 | DEF | -13.0 | 8.1 |
| 03/10/2025 02:45 | 16.3 | -20.7 | 7.7 | 189 | 193 | 197 | 105 | 104 | 0 | -12.2 | 8.6 | -15.5 | 5.2 | -11.9 | 8.9 |
| 03/10/2025 03:00 | 16.2 | -20.9 | 10.1 | 185 | 193 | 191 | 108 | 104 | 0 | -14.2 | 6.7 | -15.8 | 5.1 | 39.0 | DEF |
| 03/10/2025 03:15 | 15.5 | -21.9 | 5.9 | 191 | 194 | 196 | 106 | 106 | 0 | -15.0 | 6.8 | -14.0 | 7.8 | 39.4 | DEF |
| 03/10/2025 03:30 | 15.9 | -21.2 | 11.1 | 195 | 192 | 198 | 105 | 106 | 0 | -13.3 | 7.9 | -13.1 | 8.1 | 39.6 | DEF |
| 03/10/2025 03:45 | 15.9 | -21.2 | 7.7 | 189 | 194 | 197 | 106 | 102 | 0 | -14.4 | 6.7 | -13.0 | 8.2 | -15.9 | 5.3 |
| 03/10/2025 04:00 | 15.6 | -21.7 | 3.6 | 188 | 194 | 192 | 108 | 107 | 0 | -13.7 | 8.0 | -12.6 | 9.1 | -17.0 | 4.7 |
| 03/10/2025 04:15 | 15.9 | -21.3 | 6.4 | 189 | 191 | 192 | 109 | 108 | 0 | -13.3 | 8.0 | -13.1 | 8.2 | -13.8 | 7.5 |
| 03/10/2025 04:30 | 15.4 | -22.0 | 9.2 | 189 | 193 | 193 | 108 | 104 | 0 | -14.3 | 7.6 | -13.5 | 8.4 | -13.3 | 8.7 |
| 03/10/2025 04:45 | 15.3 | -22.1 | 7.2 | 185 | 193 | 195 | 108 | 104 | 0 | -15.0 | 7.1 | -14.9 | 7.2 | -13.2 | 8.9 |
| 03/10/2025 05:00 | 16.2 | -20.8 | 4.2 | 191 | 192 | 193 | 110 | 106 | 0 | -13.1 | 7.8 | -12.4 | 8.4 | -12.6 | 8.2 |
| 03/10/2025 05:15 | 15.7 | -21.5 | 5.2 | 192 | 193 | 199 | 108 | 107 | 0 | -13.8 | 7.8 | -14.0 | 7.5 | -12.5 | 9.0 |
| 03/10/2025 05:30 | 15.9 | -21.2 | 10.7 | 188 | 194 | 197 | 108 | 108 | 0 | -13.1 | 8.1 | -13.1 | 8.2 | -13.3 | 8.0 |
| 03/10/2025 05:45 | 15.8 | -21.4 | 6.8 | 185 | 195 | 197 | 108 | 105 | 0 | -13.5 | 7.9 | -14.8 | 6.6 | -12.9 | 8.5 |
| 03/10/2025 06:00 | 15.9 | -21.2 | 5.6 | 193 | 197 | 194 | 106 | 104 | 0 | -13.5 | 7.8 | -13.3 | 7.9 | -13.4 | 7.8 |
| 03/10/2025 06:15 | 16.0 | -21.2 | 6.9 | 193 | 197 | 197 | 107 | 109 | 0 | -13.0 | 8.1 | -14.0 | 7.1 | -13.5 | 7.6 |
| 03/10/2025 06:30 | 16.4 | -20.5 | 13.1 | 192 | 197 | 202 | 109 | 109 | 0 | -12.4 | 8.1 | -13.2 | 7.3 | -13.5 | 7.0 |
| 03/10/2025 06:45 | 15.9 | -21.2 | 6.4 | 193 | 198 | 196 | 110 | 104 | 0 | -11.8 | 9.5 | -13.2 | 8.1 | -12.3 | 8.9 |
| 03/10/2025 07:00 | 15.5 | -21.8 | 6.6 | 194 | 198 | 196 | 112 | 111 | 0 | -12.8 | 9.1 | -14.6 | 7.3 | -14.3 | 7.5 |
| 03/10/2025 07:15 | 16.1 | -21.0 | 5.1 | 198 | 195 | 198 | 110 | 106 | 0 | -12.8 | 8.2 | -13.7 | 7.3 | -11.5 | 9.5 |
| 03/10/2025 07:30 | 15.9 | -21.3 | 12.7 | 196 | 195 | 198 | 110 | 108 | 0 | -13.7 | 7.6 | -13.6 | 7.7 | -13.1 | 8.2 |
| 03/10/2025 07:45 | 16.5 | -20.4 | 12.8 | 196 | 194 | 198 | 109 | 109 | 0 | -12.6 | 7.8 | -11.2 | 9.2 | -12.3 | 8.1 |
| 03/10/2025 08:00 | 16.5 | -20.4 | 13.3 | 195 | 198 | 201 | 110 | 112 | 0 | -11.6 | 8.9 | -13.0 | 7.5 | -12.7 | 7.8 |
| 03/10/2025 08:15 | 16.1 | -21.0 | 12.2 | 192 | 198 | 194 | 112 | 105 | 0 | -14.2 | 6.8 | -13.2 | 7.8 | -13.0 | 8.0 |
| 03/10/2025 08:30 | 16.4 | -20.5 | 14.0 | 202 | 200 | 195 | 110 | 112 | 0 | -13.2 | 7.3 | -12.4 | 8.1 | -12.8 | 7.7 |
| 03/10/2025 08:45 | 15.6 | -21.8 | 11.6 | 202 | 199 | 200 | 107 | 110 | 0 | -13.4 | 8.3 | -13.6 | 8.2 | -13.1 | 8.6 |
| 03/10/2025 09:00 | 16.3 | -20.6 | 12.1 | 202 | 200 | 199 | 111 | 113 | 0 | -13.2 | 7.4 | -11.5 | 9.1 | -12.5 | 8.1 |
| 03/10/2025 09:15 | 16.0 | -21.2 | 14.4 | 202 | 201 | 199 | 109 | 110 | 0 | -13.3 | 7.9 | -13.0 | 8.2 | -12.6 | 8.5 |
| 03/10/2025 09:30 | 15.7 | -21.6 | 13.5 | 203 | 199 | 200 | 114 | 112 | 0 | -12.8 | 8.8 | -14.4 | 7.2 | -14.2 | 7.4 |
| 03/10/2025 09:45 | 15.8 | -21.4 | 12.0 | 205 | 201 | 200 | 111 | 111 | 0 | -13.8 | 7.6 | -12.5 | 8.9 | -13.3 | 8.1 |
| 03/10/2025 10:00 | 16.6 | -20.3 | 12.8 | 212 | 202 | 201 | 112 | 110 | 0 | -11.9 | 8.4 | -12.4 | 7.9 | -10.6 | 9.7 |
| 03/10/2025 10:15 | 16.3 | -20.7 | 14.5 | 208 | 203 | 206 | 112 | 110 | 0 | -13.6 | 7.1 | -13.7 | 7.1 | -12.5 | 8.2 |
| 03/10/2025 10:30 | 15.8 | -21.4 | 12.5 | 210 | 201 | 204 | 112 | 112 | 0 | -13.3 | 8.1 | -13.5 | 7.9 | -13.3 | 8.0 |
| 03/10/2025 10:45 | 16.3 | -20.8 | 16.4 | 211 | 201 | 204 | 114 | 112 | 0 | -13.5 | 7.3 | -12.4 | 8.4 | -11.5 | 9.3 |
| 03/10/2025 11:00 | 16.2 | -20.8 | 15.9 | 212 | 202 | 204 | 116 | 117 | 0 | -13.0 | 7.8 | -11.9 | 8.9 | -12.0 | 8.8 |
| 03/10/2025 11:15 | 16.2 | -20.8 | 14.2 | 216 | 204 | 199 | 116 | 112 | 0 | -11.6 | 9.3 | -13.7 | 7.2 | -12.2 | 8.6 |
| 03/10/2025 11:30 | 16.0 | -21.1 | 13.1 | 215 | 202 | 206 | 115 | 112 | 0 | -12.5 | 8.6 | -12.2 | 8.8 | -11.6 | 9.5 |
| 03/10/2025 11:45 | 16.3 | -20.7 | 14.0 | 214 | 203 | 201 | 115 | 115 | 0 | -13.1 | 7.7 | -12.7 | 8.0 | -12.9 | 7.8 |
| 03/10/2025 12:00 | 16.0 | -21.1 | 13.7 | 218 | 203 | 205 | 114 | 113 | 0 | -13.7 | 7.4 | -14.5 | 6.6 | -11.9 | 9.2 |
| 03/10/2025 12:15 | 16.6 | -20.2 | 16.9 | 213 | 205 | 202 | 116 | 111 | 0 | -12.5 | 7.7 | -12.1 | 8.1 | -11.9 | 8.3 |
| 03/10/2025 12:30 | 16.3 | -20.6 | 12.4 | 215 | 204 | 206 | 116 | 114 | 0 | -12.3 | 8.3 | -12.5 | 8.1 | -12.3 | 8.3 |
| 03/10/2025 12:45 | 16.3 | -20.7 | 8.8 | 215 | 206 | 206 | 110 | 117 | 0 | -11.6 | 9.1 | -13.3 | 7.4 | -12.8 | 7.9 |
| 03/10/2025 13:00 | 16.3 | -20.6 | 12.6 | 220 | 209 | 201 | 121 | 113 | 0 | 29.2 | DEF | -13.8 | 6.8 | -13.2 | 7.4 |
| 03/10/2025 13:15 | 16.6 | -20.3 | 13.0 | 218 | 202 | 208 | 117 | 116 | 0 | 39.7 | DEF | -11.8 | 8.5 | -12.6 | 7.7 |
| 03/10/2025 13:30 | 17.0 | -19.7 | 16.2 | 223 | 205 | 206 | 118 | 119 | 0 | 33.2 | DEF | -12.6 | 7.1 | -11.3 | 8.4 |
| 03/10/2025 13:45 | 16.4 | -20.5 | 12.4 | 218 | 204 | 210 | 117 | 114 | 0 | -16.6 | 3.9 | -10.6 | 9.9 | -11.9 | 8.6 |
| 03/10/2025 14:00 | 16.2 | -20.9 | 9.7 | 224 | 203 | 208 | 118 | 113 | 0 | -15.4 | 5.5 | 28.6 | DEF | -13.1 | 7.8 |
| 03/10/2025 14:15 | 17.0 | -19.7 | 12.8 | 221 | 205 | 207 | 116 | 116 | 0 | -12.0 | 7.7 | 45.3 | DEF | -10.4 | 9.3 |
| 03/10/2025 14:30 | 16.1 | -21.0 | 19.0 | 222 | 207 | 204 | 121 | 112 | 0 | -12.7 | 8.3 | 35.7 | DEF | -13.9 | 7.1 |

… (1,957 more rows and more columns in the original file)

## meat\_coil\_backorder\_2025-08-28.eml

[Open the file](inputs/meat_coil_backorder_2025-08-28.eml) · email, 1 KB

```
From: Citrus Belt Refrigeration Supply <insidesales@citrusbeltsupply.com>
To: Sara Tanaka <sara.tanaka@sierralomamarkets.com>
Cc: Danielle Wright <danielle.wright@sierralomamarkets.com>
Date: Thu, 28 Aug 2025 10:37:02 -0700
Subject: RE: 118 service meat coil - need ASAP

Sara,

Got your order for the 12 ft service meat coil, coated, for store 118. None on the shelf here, and I called our Ontario and San Diego branches and the factory warehouse. Nobody has one.

Factory is building them the first week of September. Ship date they gave me is 9/12, so figure it is here 9/17 and you can have it 9/18. No substitute fits that case.

I will call if it moves up.

Inside sales
Citrus Belt Refrigeration Supply

> On Aug 28, 2025, at 8:05 AM, Sara Tanaka wrote:
> Need an evap coil for the 12 ft service meat at 118, it is leaking
> refrigerant and I can't patch it. Fastest you can get one?
```

## parts\_invoices\_store118\_2025.pdf

[Open the file](inputs/parts_invoices_store118_2025.pdf) · PDF, 31 KB

```
--- page 1 of 24 ---
Citrus Belt Refrigeration Supply
2655 Durahart St, Riverside, CA
Invoice
CB-88613
Date
01/21/2025
Sold to
Sierra Loma Markets, Refrigeration Service
Job / PO
118 / JW pickup
Qty
Description
Each
Amount
1
King valve packing and cap kit 1-5/8
38.60
38.60
Subtotal
38.60
Sales tax 8.75%
3.38
Total
41.98

--- page 2 of 24 ---
Citrus Belt Refrigeration Supply
2655 Durahart St, Riverside, CA
Invoice
CB-89279
Date
01/30/2025
Sold to
Sierra Loma Markets, Refrigeration Service
Job / PO
118 / CM pickup
Qty
Description
Each
Amount
1
Evap fan motor 1/15 HP 115V ECM
148.20
148.20
1
Blade 14 in. CCW
21.75
21.75
Subtotal
169.95
Sales tax 8.75%
14.87
Total
184.82

--- page 3 of 24 ---
Empire Compressor Exchange
1180 S. Mill St, Colton, CA
Invoice
ECE-41303
Date
02/12/2025
Sold to
Sierra Loma Markets, Refrigeration Service
Job / PO
118 / 25-002640
Qty
Description
Each
Amount
1
3DS3-1000-TFD reman compressor, S/N RX-24-88150
3,940.00
3,940.00
1
Core deposit
600.00
600.00
Subtotal
4,540.00
Sales tax 8.75%
344.75
Total
4,884.75
Reman compressors: 12 months from install against defects in material and workmanship. Not covered: liquid refrigerant damage, loss
of oil, electrical supply or control faults, contamination. Core deposit credited when core is received and accepted.

--- page 4 of 24 ---
Citrus Belt Refrigeration Supply
2655 Durahart St, Riverside, CA
Invoice
CB-89717
Date
02/12/2025
Sold to
Sierra Loma Markets, Refrigeration Service
Job / PO
118 / 25-002640
Qty
Description
Each
Amount
4
Burnout core RC-4864-HH
46.30
185.20
1
Contactor 3P 40A 120V coil, comp #2
112.40
112.40
2
Acid test kit
14.95
29.90
Subtotal
327.50
Sales tax 8.75%
28.66
Total
356.16

--- page 5 of 24 ---
Citrus Belt Refrigeration Supply
2655 Durahart St, Riverside, CA
Invoice
CB-90395
Date
03/06/2025
Sold to
Sierra Loma Markets, Refrigeration Service
Job / PO
118 / 25-003983
Qty
Description
Each
Amount
1
Defrost heater 208V 1600W
131.00
131.00
Subtotal
131.00
Sales tax 8.75%
11.46
Total
142.46

--- page 6 of 24 ---
Empire Compressor Exchange
1180 S. Mill St, Colton, CA
Credit memo
ECE-41575
Date
03/07/2025
Sold to
Sierra Loma Markets, Refrigeration Service
Job / PO
118 / core
Qty
Description
Each
Amount
1
Core credit, S/N 11F60382L
-600.00
-600.00
Subtotal
-600.00
Sales tax 8.75%
0.00
Total
-600.00
Reman compressors: 12 months from install against defects in material and workmanship. Not covered: liquid refrigerant damage, loss
of oil, electrical supply or control faults, contamination. Core deposit credited when core is received and accepted.

--- page 7 of 24 ---
Citrus Belt Refrigeration Supply
2655 Durahart St, Riverside, CA
Invoice
CB-91095
Date
03/27/2025
Sold to
Sierra Loma Markets, Refrigeration Service
Job / PO
118 / 25-005268
Qty
Description
Each
Amount
1
Liquid drier 1/2 ODF
34.15
34.15
Subtotal
34.15
Sales tax 8.75%
2.99
Total
37.14

--- page 8 of 24 ---
Citrus Belt Refrigeration Supply
2655 Durahart St, Riverside, CA
Invoice
CB-91749
Date
06/17/2025
Sold to
Sierra Loma Markets, Refrigeration Service
Job / PO
118 / 25-010265
Qty
Description
Each
Amount
1
EEV case controller board, blank, FW 2.31
486.00
486.00
Subtotal
486.00
Sales tax 8.75%
42.53
Total
528.53

--- page 9 of 24 ---
Empire Compressor Exchange
1180 S. Mill St, Colton, CA
Invoice
ECE-41638
Date
07/10/2025
Sold to
Sierra Loma Markets, Refrigeration Service
Job / PO
118 / 25-011627
Qty
Description
Each
Amount
1
3DS3-1000-TFD reman compressor, S/N RX-25-10477
4,015.00
4,015.00
1
Core deposit
600.00
600.00
Subtotal
4,615.00
Sales tax 8.75%
351.31
Total
4,966.31
Reman compressors: 12 months from install against defects in material and workmanship. Not covered: liquid refrigerant damage, loss
of oil, electrical supply or control faults, contamination. Core deposit credited when core is received and accepted.

--- page 10 of 24 ---
Citrus Belt Refrigeration Supply
2655 Durahart St, Riverside, CA
Invoice
CB-92429
Date
07/14/2025
Sold to
Sierra Loma Markets, Refrigeration Service
Job / PO
118 / 25-011913
Qty
Description
Each
Amount
1
Valve plate and gasket kit, 4DA3
412.00
412.00
Subtotal
412.00
Sales tax 8.75%
36.05
Total
448.05

--- page 11 of 24 ---
Citrus Belt Refrigeration Supply
2655 Durahart St, Riverside, CA
Invoice
CB-92502
Date
07/14/2025
Sold to
Sierra Loma Markets, Refrigeration Service
Job / PO
118 / 25-011197
Qty
Description
Each
Amount
1
Condenser fan motor 1-1/2 HP 460V
338.50
338.50
2
Coil cleaner, gal
24.80
49.60
Subtotal
388.10
Sales tax 8.75%
33.96
Total
422.06

--- page 12 of 24 ---
Citrus Belt Refrigeration Supply
2655 Durahart St, Riverside, CA
Invoice
CB-93042
Date
08/05/2025
Sold to
Sierra Loma Markets, Refrigeration Service
Job / PO
118 / 25-013261
Qty
Description
Each
Amount
1
EPR pilot assembly
203.75
203.75
Subtotal
203.75
Sales tax 8.75%
17.83
Total
221.58

--- page 13 of 24 ---
Empire Compressor Exchange
1180 S. Mill St, Colton, CA
Credit memo
ECE-41800
Date
08/08/2025
Sold to
Sierra Loma Markets, Refrigeration Service
Job / PO
118 / core
Qty
Description
Each
Amount
1
Core credit, S/N 09D27719L
-600.00
-600.00
Subtotal
-600.00
Sales tax 8.75%
0.00
Total
-600.00
Reman compressors: 12 months from install against defects in material and workmanship. Not covered: liquid refrigerant damage, loss
of oil, electrical supply or control faults, contamination. Core deposit credited when core is received and accepted.

--- page 14 of 24 ---
Citrus Belt Refrigeration Supply
2655 Durahart St, Riverside, CA
Invoice
CB-93666
Date
08/21/2025
Sold to
Sierra Loma Markets, Refrigeration Service
Job / PO
118 / 25-014232
Qty
Description
Each
Amount
1
Suction pressure transducer 0-100 psig
119.00
119.00
Subtotal
119.00
Sales tax 8.75%
10.41
Total
129.41

--- page 15 of 24 ---
Citrus Belt Refrigeration Supply
2655 Durahart St, Riverside, CA
Invoice
CB-93965
Date
09/18/2025
Sold to
Sierra Loma Markets, Refrigeration Service
Job / PO
118 / 25-014611
Qty
Description
Each
Amount
1
Evaporator coil, service meat 12 ft, coated
1,864.00
1,864.00
Subtotal
1,864.00
Sales tax 8.75%
163.10
Total
2,027.10

--- page 16 of 24 ---
Citrus Belt Refrigeration Supply
2655 Durahart St, Riverside, CA
Invoice
CB-94221
Date
09/30/2025
Sold to
Sierra Loma Markets, Refrigeration Service
Job / PO
118 / JW pickup
Qty
Description
Each
Amount
2
Flare nut 1/2 short forged
3.85
7.70
Subtotal
7.70
Sales tax 8.75%
0.67
Total
8.37

--- page 17 of 24 ---
Empire Compressor Exchange
1180 S. Mill St, Colton, CA
Invoice
ECE-42070
Date
10/04/2025
Sold to
Sierra Loma Markets, Refrigeration Service
Job / PO
118 / 25-016876
Qty
Description
Each
Amount
1
3DS3-1000-TFD reman compressor, S/N RX-25-13902
4,015.00
4,015.00
1
Core deposit
600.00
600.00
Subtotal
4,615.00
Sales tax 8.75%
351.31
Total
4,966.31
Reman compressors: 12 months from install against defects in material and workmanship. Not covered: liquid refrigerant damage, loss
of oil, electrical supply or control faults, contamination. Core deposit credited when core is received and accepted.

--- page 18 of 24 ---
Citrus Belt Refrigeration Supply
2655 Durahart St, Riverside, CA
Invoice
CB-94834
Date
10/06/2025
Sold to
Sierra Loma Markets, Refrigeration Service
Job / PO
118 / 25-017036
Qty
Description
Each
Amount
1
Condenser coil CU, epoxy coated
1,238.00
1,238.00
Subtotal
1,238.00
Sales tax 8.75%
108.33
Total
1,346.33

--- page 19 of 24 ---
Citrus Belt Refrigeration Supply
2655 Durahart St, Riverside, CA
Invoice
CB-95456
Date
10/23/2025
Sold to
Sierra Loma Markets, Refrigeration Service
Job / PO
118 / 25-018075
Qty
Description
Each
Amount
1
Defrost termination sensor NTC 10K
27.40
27.40
Subtotal
27.40
Sales tax 8.75%
2.40
Total
29.80

--- page 20 of 24 ---
Citrus Belt Refrigeration Supply
2655 Durahart St, Riverside, CA
Invoice
CB-96003
Date
11/12/2025
Sold to
Sierra Loma Markets, Refrigeration Service
Job / PO
118 / 25-018878
Qty
Description
Each
Amount
6
Cushion clamp 1-3/8
9.85
59.10
10
Copper ACR 1-3/8 hard, ft
11.20
112.00
2
Coupling 1-3/8
7.10
14.20
Subtotal
185.30
Sales tax 8.75%
16.21
Total
201.51

--- page 21 of 24 ---
Citrus Belt Refrigeration Supply
2655 Durahart St, Riverside, CA
Invoice
CB-96469
Date
11/18/2025
Sold to
Sierra Loma Markets, Refrigeration Service
Job / PO
118 / 25-019668
Qty
Description
Each
Amount
1
Contactor 3P 30A 120V coil
74.10
74.10
Subtotal
74.10
Sales tax 8.75%
6.48
Total
80.58

--- page 22 of 24 ---
Citrus Belt Refrigeration Supply
2655 Durahart St, Riverside, CA
Invoice
CB-96683
Date
12/10/2025
Sold to
Sierra Loma Markets, Refrigeration Service
Job / PO
118 / 25-020943
Qty
Description
Each
Amount
1
Relief valve 3/4 x 1, 400 psig
168.00
168.00
Subtotal
168.00
Sales tax 8.75%
14.70
Total
182.70

--- page 23 of 24 ---
Empire Compressor Exchange
1180 S. Mill St, Colton, CA
Invoice
ECE-42218
Date
12/19/2025
Sold to
Sierra Loma Markets, Refrigeration Service
Job / PO
118 / 25-021481
Qty
Description
Each
Amount
1
3DS3-1000-TFD reman compressor, S/N RX-25-16231
4,180.00
4,180.00
1
Core deposit
600.00
600.00
Subtotal
4,780.00
Sales tax 8.75%
365.75
Total
5,145.75
Reman compressors: 12 months from install against defects in material and workmanship. Not covered: liquid refrigerant damage, loss
of oil, electrical supply or control faults, contamination. Core deposit credited when core is received and accepted.

--- page 24 of 24 ---
Citrus Belt Refrigeration Supply
2655 Durahart St, Riverside, CA
Invoice
CB-96898
Date
12/22/2025
Sold to
Sierra Loma Markets, Refrigeration Service
Job / PO
118 / 25-021746
Qty
Description
Each
Amount
1
Evap fan motor 1/15 HP 208V
152.90
152.90
Subtotal
152.90
Sales tax 8.75%
13.38
Total
166.28
```

## rack\_names\_2025-04-17.eml

[Open the file](inputs/rack_names_2025-04-17.eml) · email, 1 KB

```
From: Pacific Crest Controls Service <service@pacificcrestcontrols.com>
To: Stephen Fields <stephen.fields@sierralomamarkets.com>
Cc: Sara Tanaka <sara.tanaka@sierralomamarkets.com>, Chidi Meyer <chidi.meyer@sierralomamarkets.com>
Date: Thu, 17 Apr 2025 08:12:44 -0700
Subject: 118 rack controller - done, names changed

Hi Stephen,

Wrapped up at 118 yesterday at 4:40 pm. The suction group and condenser for the low temp rack are set up for the new gas and the rack was pulling down normally when I left.

While I was in there I put the names on your company standard, like we did at 104. Medium temp is now A and low temp is now B. It was the other way round at 118, so:

  REF-118-01  medium temp   was Rack B, now Rack A   circuits B-01..B-08 are now A-01..A-08
  REF-118-02  low temp      was Rack A, now Rack B   circuits A-01..A-09 are now B-01..B-09

Circuit and compressor numbers did not change, only the letter. Alarm names follow the new letters from yesterday 4:40 pm on. Older alarms keep the old letters. The stickers on the racks themselves are still the old ones, somebody should swap those.

Invoice to follow.

Pacific Crest Controls
Service Desk
```

## tech\_notebooks\_2025.docx

[Open the file](inputs/tech_notebooks_2025.docx) · Word document, 40 KB

#### Technician pocket notebooks, 2025

Typed up from photos of the books by B. Knight, 1/13/2026. I typed what I could read, in their words. I left out pages that were only other stores, but if 118 shared a page I typed the whole page. Dates are theirs.

##### James Warren

**1/9** 118. Rack B receiver down in the mud, cold mornings and head falling out. Put the winter gas in, same as last winter. Comes back out in the spring.

**1/14** 131. Walk-in freezer door heater. Waiting on part.

**1/17** 118. Leak alarm. Smelled oil at the receiver on rack A, king valve stem is wet. No packing kit on the truck.

**1/21** 118. King valve repacked and new seal cap. Detector and bubbles, dry. Gas in. Receiver 45.

**1/28** 118. King valve still dry, rack running normal. Stopped by on the way to 104.

**2/4** 104. Rack C comp 1 unloader. Not it. Was the pressure switch.

**2/11** 118, 4 am. Low temp rack, \#2 grounded to the can. Stinks. Valved it off and pumped down, left it on three.

**2/12** 118. New \#2 in, reman. Burnout cores both sides. Swapped the contactor in the \#2 bucket while the panel was open, one pole was burnt clean off, other two ok. Old comp tagged and sent back for core. Frozen food never got over 5.

**2/19** 118. Acid kit still pink. Second set of burnout cores.

**2/26** 118. Acid kit clean, no color. Std cores in. Oil clear. Calling that one done.

**3/12** 122. Condenser wash, both racks.

**4/3** 139. Meat walk-in fan motors x2.

**5/2** 118. Rack A \#2 out on oil, frozen food was getting soft. Half gallon in and reset. Glass came right up.

**5/6** 118. Pulled the winter gas off rack B, all 55 that went in. Clean gas, back to stock.

**5/13** 118. Leak panel, the back of rack zone. Hissing somewhere up behind rack A, dark back there. Got to come back with a ladder and nitrogen.

**5/20** 118. Found it. Liquid line behind the rack, head high, 4th hanger from the receiver. Pinhole. Silver soldered a patch over it. Held 150 nitrogen, then bubbles on gas, no leak. Two jugs and some.

**5/27** 118. Looked at the liquid line patch, dry. Same trip rack B receiver was low, suction header access port spitting past the core. New core and brass cap, soaped it, good. About a jug in.

**6/24** 104. Rack B, moved to the new letters there too. Everybody else calls it something else now. Ok I get it, medium is A, low is B.

**7/16** 131. Cond fan, 3 of them. Heat is killing motors everywhere.

**9/9** 118. Low temp rack \#2 oil again. 1 gal. Third different guy to put oil in this thing.

**9/30** 118. Ice cream doors B-04. Liquid flare at the electronic valve, nut split down the side, somebody leaned on it. New nut, remade it, bubbles ok.

**10/7** 118. B-04 flare dry.

**11/5** 118. Leak panel back of rack again. Going to need pipe. Isolated what I could.

**11/12** 118. Same liquid line, 4th hanger again. Cut out 4 ft this time. Pipe is worn flat and shiny right where the strut clamp sits, no rubber in the clamp, bare steel on copper. My patch and Chidi's braze an inch apart right on the rub. \#3 and \#5 the same, no rubber. Must not have gone back in when the hangers got opened up for the conversion. Cushion clamps on 3, 4, 5. Nitrogen, bubbles, good. You can see the line jump when the comps start.

**11/19** 118. Liquid line dry, normal run.

**12/18** 118, 4:30. Low temp \#3 locked. Glass empty. Frost right across the suction ends of 2 and 3. Took the drain plug out and what came out was thin and foamed up in the pail like root beer. Valved off and pumped down, nothing to recover.

**12/19** 118. New \#3 in, reman. Oil charge came with it. Running. 2 and 3 frosting up at the bell again before I was done cleaning up.

##### Chidi Meyer

**1/15** 118. Plug-in case by the deli, loose fan blade. 10 min.

**1/30** 118. Dairy walk-in. \#2 evap fan seized, bearing balls on the floor of the pan. Motor is from when the store opened. New motor and blade.

**2/27** 118. Bakery box, CU-3 short. Electronic detector on everything inside, nothing. 9.5 in. Roof was wet, did not go up.

**3/18** 118. Q1 leak check. Low temp circuit 6 liquid flare to the TXV oily. Flare was egg shaped, never made right. Cut back, remade. Bubbles ok. Gas to level. Everything else dry.

**3/25** 118. Ckt 6 flare ok.

**4/24** 118. B3 off on oil. 1/2 gal. Frost on the bell, figured the marine layer.

**4/29** 118. RTU-4 tee.

**5/8** 122. Rack A oil separator float.

**6/3** 118. CU-3 again. Did all the inside joints again. 14 in. Didn't have the roof key.

**6/11** 118. B3 and B2 both, oil. 1 gal total. Pulled the regulator strainer thinking plugged, clean as new.

**6/17** 118. B-05 pizza doors, board drowned, defrost drain had backed up on it. New board comes blank so had to walk the whole setup. Valve type, gas, superheat 8, probes. Hunted about an hour then settled. Coil outlet sits warmer than the old one did but doors are holding temp fine.

**6/25** 118. Leak panel zone 3, floor stripper. No leak.

**7/2** 118. Rack A condenser \#3 fan dead, motor open. Coil is a sweater. Motor on order.

**7/14** 118. Rack A \#1 pumping nothing. Pulled the head. Valve plate blued, discharge reeds burnt and one gone, rings worn some. Saw 268 on the discharge in the log. Recovered what was in the body and put it back. Valve plate kit. Then fan 3 motor and washed the coil, head came down 90 lb. Cooked itself.

**8/8** 118. B2 and B3 oil. 1-1/2 gal. Put a regulator on 2 since we had one.

**8/14** 118. Leak panel beeping, night crew says it has been a while and they just silence it. Zone 2. Receiver way down. Need scaffold to get up there, Tue.

**8/19** 118. Liquid line behind the racks, 4th hanger. Pinhole right beside somebody's patch. Cleaned it, brazed, 150 nitrogen held, bubbles good. 75 or so.

**9/22** 118. CU-3. Finally got on the roof. Bottom two rows of the condenser coil are green and white and crumbling, oil all over. Sprinkler from the planter on the roof deck hits it. 12 in to hold it.

**10/3** 118. B2 grounded. Not 8 months old. Junk. Same outfit as the July one. Told Danielle go after them. Valved off, pumped down, nothing to recover.

**10/4** 118. New B2 in. Same reman outfit, only one open Saturday.

**10/6** 118. CU-3 coil in. Triple vac. All its gas back plus a couple lb.

**10/10** 118. Acid ok on B.

**10/14** 118. Plug-in case fan.

**11/18** 118. Rack A cond fan 1 contactor buzzing, points black. New one.

**12/2** 118. B3 and B2 oil. 1-1/2 gal. I make it about 9 gal this year between us and no puddle anywhere. Where is it going.

**12/22** 118. WIF fan 1, motor open winding. 2009 date on it. New motor.

##### Sara Tanaka

**2/19** 118. Dairy 3 half frosted. Oil at the return bend, detector pegs. Fan shroud edge has been sitting on that bend and sawed into it. Need to empty the case.

**2/24** 118. Dairy 3 u-bend brazed, shroud trimmed and screwed back so it can't touch. Pressure test held, vac, gas in. Retest ok.

**3/3** 118. Dairy 3 ok.

**3/4** 118. Frozen veg doors, block of ice. Heater open, no amps. Ordered.

**3/6** 118. Heater in. Old one had a burnt spot at the bend. 11.8 A.

**3/27** 118. Wet rack. TXV strainer full of copper scale. Looks left over from when they re-piped produce in 2022, nobody blew it out. New drier on the branch.

**4/14** 118. Conversion day 1. Recovering 404A.

**4/15** 118. Day 2. Driers, gaskets, POE topped. Started charging.

**4/16** 118. Day 3. All 735 in. Rack up by 2. Controls guy did his thing at 4:40, new names. Superheats all reading 8. The two walk-in TXVs opened 1/2 turn with gauges on.

**4/22** 118. One week check. 20 more to get the receiver where it belongs with all loads on, so 755 is the full charge. Redid the sticker on the receiver.

**5/15** 118. Ice machine filter.

**5/30** 118. B3 low in the glass, 1 gal. Comp bodies cold to the touch.

**6/12** 139. Rack A EPRs x2.

**7/1** 118. B2 oil. 1 gal.

**7/9** 118. 112 out. B3 grounded, megs zero. Head 318, has been fine all week on B. I guess the heat got it. 16 years old anyway.

**7/10** 118. New B3 in. Recovered what was in the line set and put back. Oil that came out of the old one was light colored, no acid smell.

**7/17** 118. B acid test neg. Cores.

**8/5** 118. Dairy lineup 2 freezing milk. EPR wide open, pilot stuck, seat scored with grit. New pilot, 28.

**8/21** 118. B-03 veg doors. Wanted to see why B keeps using oil. My gauges at the case, 12.6 lb, 448A dew is -14.6. Pipe thermometer on coil outlet -18.3. Controller says 8 superheat. Mine comes out negative which can't be right. Swapped the suction transducer, reads 12.5, same thing. Leaving it, controller says 8 and the other doors all say 8 too.

**8/27** 118. Service meat. Pinholes in the coil, five or six, tubes are blue-green under the pans. Meat dept sprays the pans down with the vinegar stuff. Has to be a new coil.

**8/28** 118. Coil ordered, back ordered, see email. Gas in to carry it, valved the circuit down as far as it will hold temp.

**9/16** 118. Q3 leak check. Walked all of it. Nothing new, still waiting on the meat coil.

**9/18** 118. Meat coil in. 200 nitrogen, vac, gas. Bubbles at the joints good. Told the meat manager no more vinegar.

**9/25** 118. Meat coil ok, normal temp.

**10/21** 118. B-02 doors iced. Term sensor says 90 sitting in ice. Wire nicked at the clip, wet inside. Ordered.

**10/23** 118. Sensor in. Terminates 48.

**11/20** 118. B3 oil. 1 gal. Receiver good for winter, the new fan drives hold head so no winter gas this year.

**12/9** 118. Q4 leak check. Rack A receiver relief weeping out the vent, the seat will not reseat, popped in July I bet. Rest is dry.

**12/10** 118. Relief valve in. Bubbles ok. Gas to level.

**12/30** 118. Backed up the controller and printed it.
