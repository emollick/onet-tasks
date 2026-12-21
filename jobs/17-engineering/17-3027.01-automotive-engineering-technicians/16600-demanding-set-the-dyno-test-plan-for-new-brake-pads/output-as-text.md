# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CX-620\_dyno\_run\_sheet.xlsx

[Open the file](output/CX-620_dyno_run_sheet.xlsx) · Excel workbook, 79 KB

**Sheet: Start here**

| CX-620 dyno test: run sheet, calculations and cost |   |   |   |
|---|---|---|---|
| Sutro Resource Recovery for Altamont Brake &amp; Driveline Laboratory. Quote ALT-26-0042. January 21, 2026. |   |   |   |
| The plan in numbers |   |   |   |
|   | Value | Unit | Note |
| Machine | Dyno 4 |   | Dyno 2 cannot hold a drag or brake from below 18 mph |
| Articles | 8 | sets | 4 CX-620 production, 4 CX-410 |
| Dyno 4 hours | 77.7167 | h | Billed time at Altamont typical rates |
| Slot hours used | 78.1333 | h | of 90 held, float 11.9 h |
| Last dyno day | Thu Feb 19 |   | Slot ends Friday, February 20 |
| Expected cost | 47069.7 |   | All in: dyno, adapters, thermocouples, cabinet, report |
| Most it can cost inside the slot | 52528.3 |   | against a budget of \$60,000 |
| Descent torque, steer | 2850 | lb-ft | SY-2 step, the hardest |
| Descent power, steer | 55.594 | hp | Dyno 4 can hold 60 hp continuously. A heavier truck than about 60,900 lb would exceed it. |
| Predicted steer rotor peak | 779.871 | F | Castellan coupon data stop at 650 F |
| Checks |   |   |   |
| Worst case inside budget | OK |   |   |
| Fits the Dyno 4 slot | OK 78.1 of 90 h |   |   |
| At least 5 h of float in the slot | OK 11.9 h |   |   |
| Parts on hand | OK |   |   |
| Descent power inside Dyno 4 limit | OK 55.6 of 60 hp |   |   |
| Cabinet gets its 24 h | OK 24 h |   |   |
| Descent profiles within machine limits | OK |   |   |
| Where things are |   |   |   |
| Red tabs: for the dyno operators | Run sheet, Descent profiles, Air setting, Setup and rules, Limits |   |   |
| Green tabs: for planning | Articles and parts, Schedule, Cost |   |   |
| Gray tabs: behind the numbers | Inputs, Calcs, Truck evidence |   |   |
| To change something | Go to Inputs. Yellow cells with blue text are typed values; everything else is a formula. The two switches are at the top. |   |   |
| To try a what-if | Change truck weight, bed-in stops, block size or rates on Inputs and watch the checks above. A red CHECK means the plan no longer fits. |   |   |
| Lab readings go in | Air setting (yellow cells, article COR) and Limits (CX-410 measured pressures) |   |   |

**Sheet: Run sheet**

| Run sheet, Dyno 4 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every field is set. Nothing runs on the machine default. Order is fixed. One article per printed page. Torques, inertias and pressures are live from Calcs. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step | Article | What | Count | Inertia, slug-ft2 | Brake on, mph | Brake off, mph | Control mode | Torque or pressure | Start temperature / interval (rotor, outboard face) | Air, ft/min | End the run if | Record / note | Planned day |
| 1 | COR | Mount article, thermocouples, runout, leak checks | 1 | n/a | 0 | 0 | Static only | 30 psi maximum, not turning | Room | 0 | Runout over 0.004 in, clearance outside 0.024 to 0.043 in, or any leak: fix before running | Type 24 chamber, steer adapter, caliper 1 | Mon Feb 9 |
| 2 | COR | Bed-in stops | 20 | 838 | 30 | 0 | Constant deceleration | 10 ft/s2 (about 5,100 lb-ft) | First stop at room temperature. Then every 2.0 min, start to start. No temperature hold | 1050 | Flame, loose lining, grease or air leak | Pressure and torque every stop | Mon Feb 9 |
| 3 | COR | Cool to 100 F or below | 1 | n/a | 12 | 12 | Roll, brake released | 0 psi | Until rotor is 100 F or below, or within 10 F of the room if the room is above 90 F | 2500 | Flame, loose lining, grease or air leak | Overnight cooling is fine | Mon Feb 9 |
| 4 | COR | Descent 1, profile COR | 1 | n/a, drag | 12 | 12 | CONSTANT TORQUE, constant speed | 1,810 lb-ft, 68 s<br>0, 42 s<br>2,480 lb-ft, 116 s<br>0, 58 s<br>1,520 lb-ft, 85 s | Start at 100 F or below | 1050 | Line pressure over 60 psi, torque more than 5% low for 2 s, or rotor over 950 F | Go straight to the roll | Mon Feb 9 |
| 5 | COR | Cooling roll, 150 s | 1 | n/a | 12 | 12 | Roll, brake released | 0 psi | At once after the descent | 1050 | Flame, loose lining, grease or air leak | Temperature at start and at 150 s. Fill in Air setting, column B. Time is inside the descent allowance | Mon Feb 9 |
| 6 | COR | Cool to 100 F or below | 1 | n/a | 12 | 12 | Roll, brake released | 0 psi | Until rotor is 100 F or below, or within 10 F of the room if the room is above 90 F | 2500 | Flame, loose lining, grease or air leak | Overnight cooling is fine | Mon Feb 9 |
| 7 | COR | Descent 2, profile COR | 1 | n/a, drag | 12 | 12 | CONSTANT TORQUE, constant speed | 1,810 lb-ft, 68 s<br>0, 42 s<br>2,480 lb-ft, 116 s<br>0, 58 s<br>1,520 lb-ft, 85 s | Start at 100 F or below | see Air setting | Line pressure over 60 psi, torque more than 5% low for 2 s, or rotor over 950 F | Air from the Air setting tab, cell C5 | Mon Feb 9 |
| 8 | COR | Cooling roll, 150 s | 1 | n/a | 12 | 12 | Roll, brake released | 0 psi | At once after the descent | see Air setting | Flame, loose lining, grease or air leak | Temperature at start and at 150 s. Fill in Air setting, column C. Air is then locked. Time is inside the descent allowance | Mon Feb 9 |
| 9 | COR | Cool to 200 F | 1 | n/a | 12 | 12 | Roll, brake released | 0 psi | Until rotor is 200 F | 2500 | Flame, loose lining, grease or air leak |   | Mon Feb 9 |
| 10 | 620-A | Mount article, thermocouples, runout, leak checks | 1 | n/a | 0 | 0 | Static only | 30 psi maximum, not turning | Room | 0 | Runout over 0.004 in, clearance outside 0.024 to 0.043 in, or any leak: fix before running | Type 24 chamber, steer adapter, caliper 1. GREEN PAD: no brake application while turning before the first descent | Mon Feb 9 |
| 11 | 620-A | Descent 1, profile S | 1 | n/a, drag | 12 | 12 | CONSTANT TORQUE, constant speed | 2,080 lb-ft, 68 s<br>0, 42 s<br>2,850 lb-ft, 116 s<br>0, 58 s<br>1,740 lb-ft, 85 s | Start at 100 F or below (pad never heated) | 1050 | Line pressure over 60 psi, torque more than 5% low for 2 s, or rotor over 950 F | GREEN. This run cannot be repeated. Go straight to the hot stop | Tue Feb 10 |
| 12 | 620-A | Hot stop | 1 | 838 | 12 | 0 | Constant deceleration | 10 ft/s2 (about 5,100 lb-ft) | At once after the descent, within 15 s. No cooling first | 1050 | Flame, loose lining, grease or air leak | Peak pressure. Then photo pads through the opening. Time is inside the descent allowance | Tue Feb 10 |
| 13 | 620-A | Cool to 100 F or below | 1 | n/a | 12 | 12 | Roll, brake released | 0 psi | Until rotor is 100 F or below, or within 10 F of the room if the room is above 90 F | 2500 | Flame, loose lining, grease or air leak | Overnight cooling is fine | Tue Feb 10 |
| 14 | 620-A | Descent 2, profile S | 1 | n/a, drag | 12 | 12 | CONSTANT TORQUE, constant speed | 2,080 lb-ft, 68 s<br>0, 42 s<br>2,850 lb-ft, 116 s<br>0, 58 s<br>1,740 lb-ft, 85 s | Start at 100 F or below | 1050 | Line pressure over 60 psi, torque more than 5% low for 2 s, or rotor over 950 F | Go straight to the hot stop | Tue Feb 10 |
| 15 | 620-A | Hot stop | 1 | 838 | 12 | 0 | Constant deceleration | 10 ft/s2 (about 5,100 lb-ft) | At once after the descent, within 15 s. No cooling first | 1050 | Flame, loose lining, grease or air leak | Peak pressure. Then photo pads through the opening. Time is inside the descent allowance | Tue Feb 10 |
| 16 | 620-A | Cool to 100 F or below | 1 | n/a | 12 | 12 | Roll, brake released | 0 psi | Until rotor is 100 F or below, or within 10 F of the room if the room is above 90 F | 2500 | Flame, loose lining, grease or air leak | Overnight cooling is fine | Tue Feb 10 |
| 17 | 620-A | Descent 3, profile S | 1 | n/a, drag | 12 | 12 | CONSTANT TORQUE, constant speed | 2,080 lb-ft, 68 s<br>0, 42 s<br>2,850 lb-ft, 116 s<br>0, 58 s<br>1,740 lb-ft, 85 s | Start at 100 F or below | 1050 | Line pressure over 60 psi, torque more than 5% low for 2 s, or rotor over 950 F | Go straight to the hot stop | Tue Feb 10 |
| 18 | 620-A | Hot stop | 1 | 838 | 12 | 0 | Constant deceleration | 10 ft/s2 (about 5,100 lb-ft) | At once after the descent, within 15 s. No cooling first | 1050 | Flame, loose lining, grease or air leak | Peak pressure. Then photo pads through the opening. Time is inside the descent allowance | Tue Feb 10 |
| 19 | 620-A | Cool to 200 F | 1 | n/a | 12 | 12 | Roll, brake released | 0 psi | Until rotor is 200 F | 2500 | Flame, loose lining, grease or air leak |   | Tue Feb 10 |
| 20 | 620-A | Effectiveness sweep | 12 | 838 | 12, 30, 50 | 0 | Constant pressure | 10, 20, 40, 60 psi at each speed | 150 to 200 F before each stop | 2200 | Flame, loose lining, grease or air leak, or torque over 18,000 lb-ft | Low speed first, low pressure first. Remove pads after; photo, thickness at 8 points | Tue Feb 10 |
| 21 | 410-A | Mount article, thermocouples, runout, leak checks | 1 | n/a | 0 | 0 | Static only | 30 psi maximum, not turning | Room | 0 | Runout over 0.004 in, clearance outside 0.024 to 0.043 in, or any leak: fix before running | Type 24 chamber, steer adapter, caliper 1. GREEN PAD: no brake application while turning before the first descent | Tue Feb 10 |
| 22 | 410-A | Descent 1, profile S | 1 | n/a, drag | 12 | 12 | CONSTANT TORQUE, constant speed | 2,080 lb-ft, 68 s<br>0, 42 s<br>2,850 lb-ft, 116 s<br>0, 58 s<br>1,740 lb-ft, 85 s | Start at 100 F or below (pad never heated) | 1050 | Line pressure over 60 psi, torque more than 5% low for 2 s, or rotor over 950 F | GREEN. This run cannot be repeated. Go straight to the hot stop | Tue Feb 10 |
| 23 | 410-A | Hot stop | 1 | 838 | 12 | 0 | Constant deceleration | 10 ft/s2 (about 5,100 lb-ft) | At once after the descent, within 15 s. No cooling first | 1050 | Flame, loose lining, grease or air leak | Peak pressure. Then photo pads through the opening. Time is inside the descent allowance | Tue Feb 10 |
| 24 | 410-A | Cool to 100 F or below | 1 | n/a | 12 | 12 | Roll, brake released | 0 psi | Until rotor is 100 F or below, or within 10 F of the room if the room is above 90 F | 2500 | Flame, loose lining, grease or air leak | Overnight cooling is fine | Tue Feb 10 |
| 25 | 410-A | Descent 2, profile S | 1 | n/a, drag | 12 | 12 | CONSTANT TORQUE, constant speed | 2,080 lb-ft, 68 s<br>0, 42 s<br>2,850 lb-ft, 116 s<br>0, 58 s<br>1,740 lb-ft, 85 s | Start at 100 F or below | 1050 | Line pressure over 60 psi, torque more than 5% low for 2 s, or rotor over 950 F | Go straight to the hot stop | Wed Feb 11 |
| 26 | 410-A | Hot stop | 1 | 838 | 12 | 0 | Constant deceleration | 10 ft/s2 (about 5,100 lb-ft) | At once after the descent, within 15 s. No cooling first | 1050 | Flame, loose lining, grease or air leak | Peak pressure. Then photo pads through the opening. Time is inside the descent allowance | Wed Feb 11 |
| 27 | 410-A | Cool to 100 F or below | 1 | n/a | 12 | 12 | Roll, brake released | 0 psi | Until rotor is 100 F or below, or within 10 F of the room if the room is above 90 F | 2500 | Flame, loose lining, grease or air leak | Overnight cooling is fine | Wed Feb 11 |
| 28 | 410-A | Descent 3, profile S | 1 | n/a, drag | 12 | 12 | CONSTANT TORQUE, constant speed | 2,080 lb-ft, 68 s<br>0, 42 s<br>2,850 lb-ft, 116 s<br>0, 58 s<br>1,740 lb-ft, 85 s | Start at 100 F or below | 1050 | Line pressure over 60 psi, torque more than 5% low for 2 s, or rotor over 950 F | Go straight to the hot stop | Wed Feb 11 |
| 29 | 410-A | Hot stop | 1 | 838 | 12 | 0 | Constant deceleration | 10 ft/s2 (about 5,100 lb-ft) | At once after the descent, within 15 s. No cooling first | 1050 | Flame, loose lining, grease or air leak | Peak pressure. Then photo pads through the opening. Time is inside the descent allowance | Wed Feb 11 |
| 30 | 410-A | Cool to 200 F | 1 | n/a | 12 | 12 | Roll, brake released | 0 psi | Until rotor is 200 F | 2500 | Flame, loose lining, grease or air leak |   | Wed Feb 11 |
| 31 | 410-A | Effectiveness sweep | 12 | 838 | 12, 30, 50 | 0 | Constant pressure | 10, 20, 40, 60 psi at each speed | 150 to 200 F before each stop | 2200 | Flame, loose lining, grease or air leak, or torque over 18,000 lb-ft | Low speed first, low pressure first. Remove pads after; photo, thickness at 8 points | Wed Feb 11 |
| 32 | 410-B | Mount article, thermocouples, runout, leak checks | 1 | n/a | 0 | 0 | Static only | 30 psi maximum, not turning | Room | 0 | Runout over 0.004 in, clearance outside 0.024 to 0.043 in, or any leak: fix before running | Type 24 chamber, steer adapter, caliper 1. GREEN PAD: no brake application while turning before the first descent | Wed Feb 11 |
| 33 | 410-B | Descent 1, profile S | 1 | n/a, drag | 12 | 12 | CONSTANT TORQUE, constant speed | 2,080 lb-ft, 68 s<br>0, 42 s<br>2,850 lb-ft, 116 s<br>0, 58 s<br>1,740 lb-ft, 85 s | Start at 100 F or below (pad never heated) | 1050 | Line pressure over 60 psi, torque more than 5% low for 2 s, or rotor over 950 F | GREEN. This run cannot be repeated. Go straight to the hot stop | Wed Feb 11 |
| 34 | 410-B | Hot stop | 1 | 838 | 12 | 0 | Constant deceleration | 10 ft/s2 (about 5,100 lb-ft) | At once after the descent, within 15 s. No cooling first | 1050 | Flame, loose lining, grease or air leak | Peak pressure. Then photo pads through the opening. Time is inside the descent allowance | Wed Feb 11 |
| 35 | 410-B | Cool to 100 F or below | 1 | n/a | 12 | 12 | Roll, brake released | 0 psi | Until rotor is 100 F or below, or within 10 F of the room if the room is above 90 F | 2500 | Flame, loose lining, grease or air leak | Overnight cooling is fine | Wed Feb 11 |
| 36 | 410-B | Descent 2, profile S | 1 | n/a, drag | 12 | 12 | CONSTANT TORQUE, constant speed | 2,080 lb-ft, 68 s<br>0, 42 s<br>2,850 lb-ft, 116 s<br>0, 58 s<br>1,740 lb-ft, 85 s | Start at 100 F or below | 1050 | Line pressure over 60 psi, torque more than 5% low for 2 s, or rotor over 950 F | Go straight to the hot stop | Wed Feb 11 |
| 37 | 410-B | Hot stop | 1 | 838 | 12 | 0 | Constant deceleration | 10 ft/s2 (about 5,100 lb-ft) | At once after the descent, within 15 s. No cooling first | 1050 | Flame, loose lining, grease or air leak | Peak pressure. Then photo pads through the opening. Time is inside the descent allowance | Wed Feb 11 |
| 38 | 410-B | Cool to 100 F or below | 1 | n/a | 12 | 12 | Roll, brake released | 0 psi | Until rotor is 100 F or below, or within 10 F of the room if the room is above 90 F | 2500 | Flame, loose lining, grease or air leak | Overnight cooling is fine | Wed Feb 11 |
| 39 | 410-B | Descent 3, profile S | 1 | n/a, drag | 12 | 12 | CONSTANT TORQUE, constant speed | 2,080 lb-ft, 68 s<br>0, 42 s<br>2,850 lb-ft, 116 s<br>0, 58 s<br>1,740 lb-ft, 85 s | Start at 100 F or below | 1050 | Line pressure over 60 psi, torque more than 5% low for 2 s, or rotor over 950 F | Go straight to the hot stop | Thu Feb 12 |
| 40 | 410-B | Hot stop | 1 | 838 | 12 | 0 | Constant deceleration | 10 ft/s2 (about 5,100 lb-ft) | At once after the descent, within 15 s. No cooling first | 1050 | Flame, loose lining, grease or air leak | Peak pressure. Then photo pads through the opening. Time is inside the descent allowance | Thu Feb 12 |
| 41 | 410-B | Cool to 200 F | 1 | n/a | 12 | 12 | Roll, brake released | 0 psi | Until rotor is 200 F | 2500 | Flame, loose lining, grease or air leak |   | Thu Feb 12 |
| 42 | 410-B | Effectiveness sweep | 12 | 838 | 12, 30, 50 | 0 | Constant pressure | 10, 20, 40, 60 psi at each speed | 150 to 200 F before each stop | 2200 | Flame, loose lining, grease or air leak, or torque over 18,000 lb-ft | Low speed first, low pressure first. Remove pads after; photo, thickness at 8 points | Thu Feb 12 |
| 43 | 620-B | Mount article, thermocouples, runout, leak checks | 1 | n/a | 0 | 0 | Static only | 30 psi maximum, not turning | Room | 0 | Runout over 0.004 in, clearance outside 0.024 to 0.043 in, or any leak: fix before running | Type 24 chamber, steer adapter, caliper 1. GREEN PAD: no brake application while turning before the first descent | Thu Feb 12 |
| 44 | 620-B | Descent 1, profile S | 1 | n/a, drag | 12 | 12 | CONSTANT TORQUE, constant speed | 2,080 lb-ft, 68 s<br>0, 42 s<br>2,850 lb-ft, 116 s<br>0, 58 s<br>1,740 lb-ft, 85 s | Start at 100 F or below (pad never heated) | 1050 | Line pressure over 60 psi, torque more than 5% low for 2 s, or rotor over 950 F | GREEN. This run cannot be repeated. Go straight to the hot stop | Thu Feb 12 |
| 45 | 620-B | Hot stop | 1 | 838 | 12 | 0 | Constant deceleration | 10 ft/s2 (about 5,100 lb-ft) | At once after the descent, within 15 s. No cooling first | 1050 | Flame, loose lining, grease or air leak | Peak pressure. Then photo pads through the opening. Time is inside the descent allowance | Thu Feb 12 |
| 46 | 620-B | Cool to 100 F or below | 1 | n/a | 12 | 12 | Roll, brake released | 0 psi | Until rotor is 100 F or below, or within 10 F of the room if the room is above 90 F | 2500 | Flame, loose lining, grease or air leak | Overnight cooling is fine | Thu Feb 12 |
| 47 | 620-B | Descent 2, profile S | 1 | n/a, drag | 12 | 12 | CONSTANT TORQUE, constant speed | 2,080 lb-ft, 68 s<br>0, 42 s<br>2,850 lb-ft, 116 s<br>0, 58 s<br>1,740 lb-ft, 85 s | Start at 100 F or below | 1050 | Line pressure over 60 psi, torque more than 5% low for 2 s, or rotor over 950 F | Go straight to the hot stop | Thu Feb 12 |
| 48 | 620-B | Hot stop | 1 | 838 | 12 | 0 | Constant deceleration | 10 ft/s2 (about 5,100 lb-ft) | At once after the descent, within 15 s. No cooling first | 1050 | Flame, loose lining, grease or air leak | Peak pressure. Then photo pads through the opening. Time is inside the descent allowance | Thu Feb 12 |
| 49 | 620-B | Cool to 100 F or below | 1 | n/a | 12 | 12 | Roll, brake released | 0 psi | Until rotor is 100 F or below, or within 10 F of the room if the room is above 90 F | 2500 | Flame, loose lining, grease or air leak | Overnight cooling is fine | Thu Feb 12 |
| 50 | 620-B | Descent 3, profile S | 1 | n/a, drag | 12 | 12 | CONSTANT TORQUE, constant speed | 2,080 lb-ft, 68 s<br>0, 42 s<br>2,850 lb-ft, 116 s<br>0, 58 s<br>1,740 lb-ft, 85 s | Start at 100 F or below | 1050 | Line pressure over 60 psi, torque more than 5% low for 2 s, or rotor over 950 F | Go straight to the hot stop | Thu Feb 12 |
| 51 | 620-B | Hot stop | 1 | 838 | 12 | 0 | Constant deceleration | 10 ft/s2 (about 5,100 lb-ft) | At once after the descent, within 15 s. No cooling first | 1050 | Flame, loose lining, grease or air leak | Peak pressure. Then photo pads through the opening. Time is inside the descent allowance | Thu Feb 12 |
| 52 | 620-B | Cool to 200 F | 1 | n/a | 12 | 12 | Roll, brake released | 0 psi | Until rotor is 200 F | 2500 | Flame, loose lining, grease or air leak |   | Thu Feb 12 |
| 53 | 620-B | Effectiveness sweep | 12 | 838 | 12, 30, 50 | 0 | Constant pressure | 10, 20, 40, 60 psi at each speed | 150 to 200 F before each stop | 2200 | Flame, loose lining, grease or air leak, or torque over 18,000 lb-ft | Low speed first, low pressure first. Remove pads after; photo, thickness at 8 points | Thu Feb 12 |
| 54 | 410-C | Mount article, thermocouples, runout, leak checks | 1 | n/a | 0 | 0 | Static only | 30 psi maximum, not turning | Room | 0 | Runout over 0.004 in, clearance outside 0.024 to 0.043 in, or any leak: fix before running | Type 20/24 chamber, drive adapter, caliper 2 | Thu Feb 12 |
| 55 | 410-C | Bed-in stops | 20 | 944 | 30 | 0 | Constant deceleration | 10 ft/s2 (about 5,810 lb-ft) | First stop at room temperature. Then every 2.0 min, start to start. No temperature hold | 1050 | Flame, loose lining, grease or air leak | Pressure and torque every stop | Fri Feb 13 |
| 56 | 410-C | Cool to 100 F or below | 1 | n/a | 12 | 12 | Roll, brake released | 0 psi | Until rotor is 100 F or below, or within 10 F of the room if the room is above 90 F | 2500 | Flame, loose lining, grease or air leak | Overnight cooling is fine | Fri Feb 13 |
| 57 | 410-C | Check 0 | 10 | 523 | 12 | 0 | CONSTANT PRESSURE | 17 psi | 75 to 130 F at first stop. 15 s apart | 1050 | Flame, loose lining, grease or air leak | Baseline. Mean torque of the 10 stops, and stop 1 alone | Fri Feb 13 |

… (52 more rows in the original file)

**Sheet: Descent profiles**

| Descent profiles for Dyno 4 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Constant speed, CONSTANT TORQUE. Do not use the machine default (constant pressure): as friction falls, constant pressure lets torque fall and hides the fade. |   |   |   |   |   |   |   |   |
| Profile COR: steer brake, instrumented run load, 48,300 lb |   |   |   |   |   |   |   |   |
| Article COR only. Repeats the 12/13 truck run so the rig cooling can be matched to the truck. No hot stop: roll 150 s at 12 mph with the same air after step 5 and record the cooling. |   |   |   |   |   |   |   |   |
| Step | Time, s | Speed, mph | Rotor, rpm | Torque, lb-ft | Expected CX-410 line pressure, psi | Power at brake, hp | Predicted rotor at end, F | Within machine limits? |
| 1  SY-1 drag | 68 | 12 | 102.376 | 1810 | 14.9915 | 35.3767 | 258.44 | OK |
| 2  Level roll, brake released | 42 | 12 | 102.376 | 0 | 0 | 0 | 250.054 | OK |
| 3  SY-2 drag | 116 | 12 | 102.376 | 2480 | 19.3719 | 48.2996 | 601.298 | OK |
| 4  Level roll, brake released | 58 | 12 | 102.376 | 0 | 0 | 0 | 567.145 | OK |
| 5  SY-3 drag | 85 | 12 | 102.376 | 1520 | 13.0394 | 29.6177 | 691.172 | OK |
| Profile S: steer brake, worst real load, 56,200 lb |   |   |   |   |   |   |   |   |
| Articles 620-A, 620-B, 620-C, 410-A, 410-B. After step 5: release, then at once ONE hot stop, 12 mph to 0 at 10 ft/s2 (own line on the run sheet), then roll on full air. |   |   |   |   |   |   |   |   |
| Step | Time, s | Speed, mph | Rotor, rpm | Torque, lb-ft | Expected CX-410 line pressure, psi | Power at brake, hp | Predicted rotor at end, F | Within machine limits? |
| 1  SY-1 drag | 68 | 12 | 102.376 | 2080 | 16.7476 | 40.5575 | 282.489 | OK |
| 2  Level roll, brake released | 42 | 12 | 102.376 | 0 | 0 | 0 | 272.94 | OK |
| 3  SY-2 drag | 116 | 12 | 102.376 | 2850 | 21.8445 | 55.594 | 677.493 | OK |
| 4  Level roll, brake released | 58 | 12 | 102.376 | 0 | 0 | 0 | 638.299 | OK |
| 5  SY-3 drag | 85 | 12 | 102.376 | 1740 | 14.4762 | 33.8565 | 779.871 | OK |
| Profile D: drive brake, worst real load, 56,200 lb |   |   |   |   |   |   |   |   |
| Articles 620-D and 410-C, after the cabinet. No hot stop. |   |   |   |   |   |   |   |   |
| Step | Time, s | Speed, mph | Rotor, rpm | Torque, lb-ft | Expected CX-410 line pressure, psi | Power at brake, hp | Predicted rotor at end, F | Within machine limits? |
| 1  SY-1 drag | 68 | 12 | 103.426 | 1480 | 16.7476 | 29.1772 | 229.663 | OK |
| 2  Level roll, brake released | 42 | 12 | 103.426 | 0 | 0 | 0 | 222.668 | OK |
| 3  SY-2 drag | 116 | 12 | 103.426 | 2120 | 21.8445 | 41.8362 | 527.59 | OK |
| 4  Level roll, brake released | 58 | 12 | 103.426 | 0 | 0 | 0 | 498.312 | OK |
| 5  SY-3 drag | 85 | 12 | 103.426 | 1200 | 14.4762 | 23.5358 | 593.984 | OK |
| Ramp: 2 s up, 1 s down. Torque tolerance: within 3% after the ramp. Speed within 0.3 mph. Predicted temperatures assume the rig cools like the truck, room and start temperatures from Inputs. |   |   |   |   |   |   |   |   |

**Sheet: Air setting**

| Air setting (article COR) |   |   |   |
|---|---|---|---|
| Enter four readings after each COR run. The sheet sets the air for the next run and locks it for every later descent. |   |   |   |
| Reading | COR run 1 | COR run 2 | How |
| Cooling air used, ft/min | 1050 | after run 1 | Run 2 uses the figure this sheet gives. If run 1 is in band, run 2 repeats the same air. |
| Room air, F |   |   | At the start of the run |
| Rotor at start of step 1, F |   |   | Outboard face rubbing thermocouple, 100 F or below |
| Rotor at end of step 5 (peak), F |   |   | Outboard face |
| Rotor 150 s later, rolling at 12 mph, F |   |   | Same air, brake released |
| Target peak for this room and start temperature, F |   |   | Model peak for the 12/13 run, shifted for your room and start temperature |
| Band, +/- F | 30 | 30 | About 5% of the rise |
| In band? | waiting | waiting | In band means the rig heats and cools like the truck |
| Rig cooling rate, per s |   |   | From the 150 s roll: LN((peak - room)/(later - room))/150 |
| Truck cooling rate, per s | 0.0012 | 0.0012 | From the instrumented run |
| Air setting this run points to, ft/min |   |   | Assumes cooling rises with air speed to the 0.8 power. Held between 300 and 2,500. |
| LOCKED AIR for all later descents, ft/min | 1050 |   | After run 2 this is the setting whose peak came closer to target. Use it even if still out of band, and note the offset: both pads then see the same air, so the comparison holds. |
| Why not just run the default 2,200 ft/min? The truck rotor sits behind a wheel at 12 mph, so default air could cool it wrongly. But the quoted cool-down times suggest this rig sheds heat more slowly than the truck even at full air, so the answer may come out high. That is why it is measured, not … |   |   |   |

**Sheet: Setup and rules**

| Setup and rules |   |   |
|---|---|---|
| What to do without calling. Where this and the machine default differ, this wins. |   |   |
| # | Item | Do this |
| Setup |   |   |
| 1 | Green pads | 620-A, 620-B, 410-A and 410-B go from the box to descent 1 with no burnish, no warm-up and no rubbing. Hands and tools clean and dry. Static applications only, 30 psi maximum, not turning. |
| 2 | Rotors | New rotor per article, degreased with solvent and dried. Runout 0.004 in or less, mounted. Running clearance 0.024 to 0.043 in (Halvorsen 4.7). |
| 3 | Thermocouples (8) | 1 rotor outboard face, rubbing: THE CONTROL CHANNEL, because the truck run used the same. 2 rotor inboard face. 3 to 6 two in each lining, 0.04 in below the surface at mid-face. 7 room air. 8 air at the duct. |
| 4 | Data | 100 Hz for stops, 10 Hz for descents and cool-downs: torque, line pressure, speed, stroke, all temperatures. Zero torque and pressure before each article. |
| 5 | Direction | Forward rotation for the wheel end, air across the rotor as close to the truck direction as the fixture allows. Same for all articles. |
| 6 | Run order | As listed. 620-A and 410-A, then 410-B and 620-B, so slow drift in the rig does not favor one pad. |
| During the run |   |   |
| 7 | Smoke and smell | Expected from new pads on descent 1. Note the time and carry on. Open flame ends the run. |
| 8 | A descent ends early on pressure, torque or temperature | Release the brake, roll at 12 mph on full air. Note the time, step, pressure and temperature. That is a result, not a fault: do not repeat it. Cool, look at the pads. If the lining is whole, go on to the next descent. If not, end the article and mount the next. |
| 9 | Rig fault during descent 1 of a green pad | The green condition is gone. Mark descent 1 void, do NOT run it again as descent 1, and carry on from the next cool-down. Do not swap in another CX-620 set; there is no spare. |
| 10 | Rig fault at any other step | Cool to the start temperature and repeat that step once. |
| 11 | Hot stop cannot be reached within 15 s of step 5 | Run it anyway and note the delay. |
| 12 | 410-C has lost less than 10% torque from check 0 to check 3 | Run block 4 and check 4 on 410-C, and then on 620-D whatever 620-D shows. If it lost 10% or more, skip block 4 on both. |
| 13 | Cabinet | 410-C waits bagged with desiccant until 620-D is ready. Both go in together for the same 24 h, humidity only. Remount 410-C first. |
| Schedule |   |   |
| 14 | End of day | Do not start a descent, hot stop, check or sweep that will not finish. Cool-downs may run overnight. Collection blocks may stop and restart. |
| 15 | Running late | Give up work in this order: block 4; the sweep on 410-B and 620-B; descent 3 on 410-B and 620-B. Never give up a descent 1, article 620-C, or the cabinet pair. |
| 16 | Running early | Do not add work. Unused hours are not to be billed. |
| 17 | Afterwards | Keep all pads and rotors, tagged, for pickup. Report every run including void ones. |

**Sheet: Limits**

| Limits |   |   |   |   |   |
|---|---|---|---|---|---|
| Each CX-620 set has to pass on its own. Averages are used only for the CX-410 side of the comparison. |   |   |   |   |   |
| Line pressure limits during a descent |   |   |   |   |   |
|   | Steer, profile S | SY-1 | SY-2 | SY-3 | Meaning |
|   | Torque held, lb-ft | 2080 | 2850 | 1740 |   |
|   | CX-410 expected, psi (type the measured 410-A and 410-B mean here later) | 16.7476 | 21.8445 | 14.4762 | Compare like with like: same descent number, same grade, highest 2 s mean after the first 5 s |
|   | MATCH: highest allowed, psi | 18.8098 | 24.6711 | 16.1976 | More pedal than today by 15% of the pressure above threshold |
|   | MATCH: lowest allowed, psi | 14.6855 | 19.0178 | 12.7548 | A grabbier pedal than today by the same amount |
|   | FLOOR: never above, psi | 23.8895 | 31.6226 | 20.4749 | Friction down to 0.25. Crossing it at any moment is a fail, whatever CX-410 did |
|   | Drive, profile D (after cabinet) | SY-1 | SY-2 | SY-3 | Meaning |
|   | Torque held, lb-ft | 1480 | 2120 | 1200 |   |
|   | CX-410 expected, psi (type the measured 410-C here later) | 16.7476 | 21.8445 | 14.4762 | As above |
|   | MATCH: highest allowed, psi | 18.5098 | 24.3711 | 15.8976 | As above |
|   | MATCH: lowest allowed, psi | 14.9855 | 19.3178 | 13.0548 | As above |
|   | FLOOR: never above, psi | 22.8364 | 30.5495 | 19.462 | As above |
| All limits |   |   |   |   |   |
| # | Measure | Applies to | Limit | CX-410 value expected | Basis |
| 1 | Friction at any moment of a descent, from torque and pressure | All CX-620 descents | not below 0.25 | 0.38 | At that friction a 60 psi pedal still slows a 56,200 lb truck on SY-2 at 5.4 ft/s2, about as firm as a normal collection stop |
| 2 | Pressure above threshold on SY-2 and SY-3, against CX-410 | 620-A, B, C, D | within 15% | 18.8445 | Drivers reported a long pedal where brake force was 20 to 24% down. 15% stays inside what they notice |
| 3 | Hot stop line pressure, against CX-410 | 620-A, B, C | within 15% | 36.7133 | Same basis. Also covered by the friction floor |
| 4 | Descent 3 pressure against descent 1, same set | 620-A, B, C | not more than 10% higher |   | Fade should wash out with use, not grow |
| 5 | Sweep torque at 20, 40 and 60 psi, against CX-410 mean | 620-A, B, C | within 15% | 2572.93 | Ordinary pedal feel once used. 10 psi is recorded only; too close to threshold to judge. Expected value shown is at 20 psi |
| 6 | Check 5: mean torque of first ten stops after the cabinet, against CX-410 | 620-D | within 15% | 1513.49 | The long-pedal question. Counts only if CX-410 itself lost 10% or more, which shows the dyno made the glaze we see on the trucks. Expected value is before glazing |
| 7 | Check 6 against check 0, same set | 620-D | at least 90% |   | It comes back after one hot run, as our pads do after ten hard stops |
| 8 | Condition | All CX-620 | No flame, no lining loose from the plate, no crack through to the plate, no lost piece over 0.5 in |   | Judgment |
| 9 | Agreement between two sets of the same pad | 620-A with B; 410-A with B | within 10% |   | If wider, judge CX-620 by its worse set and say so in the report |
| 10 | Pad and rotor wear | All | Record only |   | Runs are far too short to predict life |
|   | Friction from the rig: steer = torque / (Kt x 24 x (psi - 3)); drive = torque / (Kt x 20 x (psi - 5)). Kt = | 16.5953 |   |   |   |
| What the results mean |   |   |   |   |   |
|   | Result |   |   |   | Decision |
|   | 620-A and 620-B pass every limit; 620-C and 620-D pass |   |   |   | Approve. Bed-in still advised, not required. |
|   | 620-A or 620-B is outside the match band but above the friction floor, and 620-C passes |   |   |   | Approve only with a written bed-in before release. |
|   | 620-A or 620-B drops below the friction floor |   |   |   | Do not approve for Summit trucks, even if 620-C passes. One missed bed-in would put a driver on the hill with it. |
|   | 620-C or 620-D is outside the match band or below the floor |   |   |   | Do not approve. Back to Castellan with the data. |
|   | 410-C lost under 10% even after block 4 |   |   |   | Cold-pedal question not answered by the dyno. Settle it on a truck before fleet release. |

**Sheet: Articles and parts**

| Articles and parts |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Eight articles. Everything comes from the cage 4 count of 01/12/2026. No spare CX-620 production set exists. |   |   |   |   |   |   |   |
| Article | Pad | Pad lot | Rotor | Wheel end | Chamber | Caliper | What it is for |
| COR | CX-410 | 25-K117 | Used, ex-4107 | Steer | Type 24 | 1 | Set the cooling air by repeating the truck run. Proves the rig before any CX-620 goes on. |
| 620-A | CX-620 | 26-A014 | New | Steer | Type 24 | 1 | New pad, no bed-in, straight down the hill |
| 410-A | CX-410 | 25-K117 | New | Steer | Type 24 | 1 | Same test, today's pad |
| 410-B | CX-410 | 25-K117 | New | Steer | Type 24 | 1 | Same test, today's pad, second set |
| 620-B | CX-620 | 26-A014 | New | Steer | Type 24 | 1 | New pad, no bed-in, second set |
| 410-C | CX-410 | 25-K117 | New | Drive | Type 20/24 | 2 | Light stops, overnight damp, first stops, hill: today's pad |
| 620-D | CX-620 | 26-A014 | New | Drive | Type 20/24 | 2 | Light stops, overnight damp, first stops, hill: new pad |
| 620-C | CX-620 | 26-A014 | New | Steer | Type 24 | 1 | Does a 20-stop bed-in prevent first-descent fade? |
| Parts needed against parts on hand |   |   |   |   |   |   |   |
|   | Part | Lot / source | On hand | Needed | Left | Check | Note |
|   | CX-620 pads | 26-A014 | 4 | 4 | 0 | OK | Production press. All four used. |
|   | CX-620 pads | 25-X207 | 2 | 0 | 2 | OK | DO NOT SHIP. R&amp;D press and scorched: not the pad we would buy, and scorching hides first-use fade. |
|   | CX-410 pads | 25-K117 | 4 | 4 | 0 | OK | All four used. |
|   | Rotor AD-225, new | Heat 8841 | 7 | 7 | 0 | OK | One new rotor per scored article: a rotor keeps the film of the pad it ran with. |
|   | Rotor AD-225, used | off 4107 front | 2 | 1 | 1 | OK | 1.74 and 1.75 in. Ship both; second is a spare for COR. |
|   | Caliper AD-225 | rebuilt | 3 | 2 | 1 | OK | No. 1 for all steer articles, No. 2 for both drive articles, No. 3 spare. |
|   | Chamber Type 24 | new | 2 | 1 | 1 | OK | Ship both. |
|   | Chamber Type 20/24 | new | 2 | 1 | 1 | OK | Ship both. |
| Delivery: first use is Monday, February 9. Altamont wants articles two working days ahead, so everything is at Livermore by end of day Wednesday, February 4. Tag each pad set and rotor with its article number before it leaves Summit. |   |   |   |   |   |   |   |

**Sheet: Schedule**

| Schedule, Dyno 4 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Hours from Altamont typical times. A descent, hot stop or sweep is never split over two days, so the sheet pushes it to the next morning if it will not fit. |   |   |   |   |   |   |   |   |   |   |   |
| Step | Article | What | Count | Time each | Unit | Split OK? (0 = no) | Dyno hours | Start, slot h | Finish, slot h | Day | Date / note |
| 1 | COR | Mount article, thermocouples, runout, leak checks | 1 | 3.5 | h | 1 | 3.5 | 0 | 3.5 | 1 | Mon Feb 9 |
| 2 | COR | Bed-in stops | 20 | 2 | min | 0 | 0.6667 | 3.5 | 4.1667 | 1 | Mon Feb 9 |
| 3 | COR | Cool to 100 F or below | 1 | 1.1 | h | 1 | 1.1 | 4.1667 | 5.2667 | 1 | Mon Feb 9 |
| 4 | COR | Descent 1, profile COR | 1 | 0.25 | h | 0 | 0.25 | 5.2667 | 5.5167 | 1 | Mon Feb 9 |
| 5 | COR | Cooling roll, 150 s | 1 | 0 | h | 1 | 0 | 5.5167 | 5.5167 | 1 | Mon Feb 9 |
| 6 | COR | Cool to 100 F or below | 1 | 1.1 | h | 1 | 1.1 | 5.5167 | 6.6167 | 1 | Mon Feb 9 |
| 7 | COR | Descent 2, profile COR | 1 | 0.25 | h | 0 | 0.25 | 6.6167 | 6.8667 | 1 | Mon Feb 9 |
| 8 | COR | Cooling roll, 150 s | 1 | 0 | h | 1 | 0 | 6.8667 | 6.8667 | 1 | Mon Feb 9 |
| 9 | COR | Cool to 200 F | 1 | 0.6 | h | 1 | 0.6 | 6.8667 | 7.4667 | 1 | Mon Feb 9 |
| 10 | 620-A | Mount article, thermocouples, runout, leak checks | 1 | 3.5 | h | 1 | 3.5 | 7.4667 | 10.9667 | 1 | Mon Feb 9 |
| 11 | 620-A | Descent 1, profile S | 1 | 0.25 | h | 0 | 0.25 | 10.9667 | 11.2167 | 2 | Tue Feb 10 |
| 12 | 620-A | Hot stop | 1 | 0 | h | 1 | 0 | 11.2167 | 11.2167 | 2 | Tue Feb 10 |
| 13 | 620-A | Cool to 100 F or below | 1 | 1.1 | h | 1 | 1.1 | 11.2167 | 12.3167 | 2 | Tue Feb 10 |
| 14 | 620-A | Descent 2, profile S | 1 | 0.25 | h | 0 | 0.25 | 12.3167 | 12.5667 | 2 | Tue Feb 10 |
| 15 | 620-A | Hot stop | 1 | 0 | h | 1 | 0 | 12.5667 | 12.5667 | 2 | Tue Feb 10 |
| 16 | 620-A | Cool to 100 F or below | 1 | 1.1 | h | 1 | 1.1 | 12.5667 | 13.6667 | 2 | Tue Feb 10 |
| 17 | 620-A | Descent 3, profile S | 1 | 0.25 | h | 0 | 0.25 | 13.6667 | 13.9167 | 2 | Tue Feb 10 |
| 18 | 620-A | Hot stop | 1 | 0 | h | 1 | 0 | 13.9167 | 13.9167 | 2 | Tue Feb 10 |
| 19 | 620-A | Cool to 200 F | 1 | 0.6 | h | 1 | 0.6 | 13.9167 | 14.5167 | 2 | Tue Feb 10 |
| 20 | 620-A | Effectiveness sweep | 1 | 1 | h | 0 | 1 | 14.5167 | 15.5167 | 2 | Tue Feb 10 |
| 21 | 410-A | Mount article, thermocouples, runout, leak checks | 1 | 3.5 | h | 1 | 3.5 | 15.5167 | 19.0167 | 2 | Tue Feb 10 |
| 22 | 410-A | Descent 1, profile S | 1 | 0.25 | h | 0 | 0.25 | 19.0167 | 19.2667 | 2 | Tue Feb 10 |
| 23 | 410-A | Hot stop | 1 | 0 | h | 1 | 0 | 19.2667 | 19.2667 | 2 | Tue Feb 10 |
| 24 | 410-A | Cool to 100 F or below | 1 | 1.1 | h | 1 | 1.1 | 19.2667 | 20.3667 | 2 | Tue Feb 10 |
| 25 | 410-A | Descent 2, profile S | 1 | 0.25 | h | 0 | 0.25 | 20.3667 | 20.6167 | 3 | Wed Feb 11 |
| 26 | 410-A | Hot stop | 1 | 0 | h | 1 | 0 | 20.6167 | 20.6167 | 3 | Wed Feb 11 |
| 27 | 410-A | Cool to 100 F or below | 1 | 1.1 | h | 1 | 1.1 | 20.6167 | 21.7167 | 3 | Wed Feb 11 |
| 28 | 410-A | Descent 3, profile S | 1 | 0.25 | h | 0 | 0.25 | 21.7167 | 21.9667 | 3 | Wed Feb 11 |
| 29 | 410-A | Hot stop | 1 | 0 | h | 1 | 0 | 21.9667 | 21.9667 | 3 | Wed Feb 11 |
| 30 | 410-A | Cool to 200 F | 1 | 0.6 | h | 1 | 0.6 | 21.9667 | 22.5667 | 3 | Wed Feb 11 |
| 31 | 410-A | Effectiveness sweep | 1 | 1 | h | 0 | 1 | 22.5667 | 23.5667 | 3 | Wed Feb 11 |
| 32 | 410-B | Mount article, thermocouples, runout, leak checks | 1 | 3.5 | h | 1 | 3.5 | 23.5667 | 27.0667 | 3 | Wed Feb 11 |
| 33 | 410-B | Descent 1, profile S | 1 | 0.25 | h | 0 | 0.25 | 27.0667 | 27.3167 | 3 | Wed Feb 11 |
| 34 | 410-B | Hot stop | 1 | 0 | h | 1 | 0 | 27.3167 | 27.3167 | 3 | Wed Feb 11 |
| 35 | 410-B | Cool to 100 F or below | 1 | 1.1 | h | 1 | 1.1 | 27.3167 | 28.4167 | 3 | Wed Feb 11 |
| 36 | 410-B | Descent 2, profile S | 1 | 0.25 | h | 0 | 0.25 | 28.4167 | 28.6667 | 3 | Wed Feb 11 |
| 37 | 410-B | Hot stop | 1 | 0 | h | 1 | 0 | 28.6667 | 28.6667 | 3 | Wed Feb 11 |
| 38 | 410-B | Cool to 100 F or below | 1 | 1.1 | h | 1 | 1.1 | 28.6667 | 29.7667 | 3 | Wed Feb 11 |
| 39 | 410-B | Descent 3, profile S | 1 | 0.25 | h | 0 | 0.25 | 30 | 30.25 | 4 | Thu Feb 12 |
| 40 | 410-B | Hot stop | 1 | 0 | h | 1 | 0 | 30.25 | 30.25 | 4 | Thu Feb 12 |
| 41 | 410-B | Cool to 200 F | 1 | 0.6 | h | 1 | 0.6 | 30.25 | 30.85 | 4 | Thu Feb 12 |
| 42 | 410-B | Effectiveness sweep | 1 | 1 | h | 0 | 1 | 30.85 | 31.85 | 4 | Thu Feb 12 |
| 43 | 620-B | Mount article, thermocouples, runout, leak checks | 1 | 3.5 | h | 1 | 3.5 | 31.85 | 35.35 | 4 | Thu Feb 12 |
| 44 | 620-B | Descent 1, profile S | 1 | 0.25 | h | 0 | 0.25 | 35.35 | 35.6 | 4 | Thu Feb 12 |
| 45 | 620-B | Hot stop | 1 | 0 | h | 1 | 0 | 35.6 | 35.6 | 4 | Thu Feb 12 |
| 46 | 620-B | Cool to 100 F or below | 1 | 1.1 | h | 1 | 1.1 | 35.6 | 36.7 | 4 | Thu Feb 12 |
| 47 | 620-B | Descent 2, profile S | 1 | 0.25 | h | 0 | 0.25 | 36.7 | 36.95 | 4 | Thu Feb 12 |
| 48 | 620-B | Hot stop | 1 | 0 | h | 1 | 0 | 36.95 | 36.95 | 4 | Thu Feb 12 |
| 49 | 620-B | Cool to 100 F or below | 1 | 1.1 | h | 1 | 1.1 | 36.95 | 38.05 | 4 | Thu Feb 12 |
| 50 | 620-B | Descent 3, profile S | 1 | 0.25 | h | 0 | 0.25 | 38.05 | 38.3 | 4 | Thu Feb 12 |
| 51 | 620-B | Hot stop | 1 | 0 | h | 1 | 0 | 38.3 | 38.3 | 4 | Thu Feb 12 |
| 52 | 620-B | Cool to 200 F | 1 | 0.6 | h | 1 | 0.6 | 38.3 | 38.9 | 4 | Thu Feb 12 |
| 53 | 620-B | Effectiveness sweep | 1 | 1 | h | 0 | 1 | 38.9 | 39.9 | 4 | Thu Feb 12 |
| 54 | 410-C | Mount article, thermocouples, runout, leak checks | 1 | 3.5 | h | 1 | 3.5 | 39.9 | 43.4 | 4 | Thu Feb 12 |
| 55 | 410-C | Bed-in stops | 20 | 2 | min | 0 | 0.6667 | 43.4 | 44.0667 | 5 | Fri Feb 13 |
| 56 | 410-C | Cool to 100 F or below | 1 | 1.1 | h | 1 | 1.1 | 44.0667 | 45.1667 | 5 | Fri Feb 13 |
| 57 | 410-C | Check 0 | 10 | 15 | s | 0 | 0.0417 | 45.1667 | 45.2083 | 5 | Fri Feb 13 |

… (50 more rows in the original file)

**Sheet: Cost**

| Hours and cost |   |   |   |   |   |
|---|---|---|---|---|---|
| Prices from quote ALT-26-0042. Altamont bills actual time. |   |   |   |   |   |
| Item | Quantity | Unit | Price | Cost | Note |
| Dyno 4 with operator | 77.7167 | h | 460 | 35749.7 | From Schedule |
| Adapters, steer and drive | 2 | each | 1900 | 3800 | One of each, ordered with the January 23 release |
| Thermocouples | 8 | article | 380 | 3040 | All eight articles |
| Cabinet, 24 h | 2 | article | 140 | 280 | 410-C and 620-D |
| Data package and report | 1 | job | 4200 | 4200 |   |
| Recommended plan |   |   |   | 47069.7 |   |
| Reserve: all remaining slot hours used | 11.8667 | h | 460 | 5458.67 | For reruns and overruns. Block 4 comes out of this if needed |
| Option: federal sequence on Dyno 2 | Quantity | Unit | Price | Cost | Counted only when the switch is 1 |
| Dyno 2: mount, 400 burnish stops, power and recovery | 18.75 | h | 305 | 5718.75 | One CX-620 set, 620-A, after its Dyno 4 work |
| Second drive adapter | 1 | each | 1900 | 1900 | The first is needed on Dyno 4 the same week |
| Thermocouples | 1 | article | 380 | 380 | Refit for the second machine |
| Option price |   |   |   | 7998.75 |   |
| Expected cost |   |   |   | 47069.7 |   |
| Most it can cost inside the held slot |   |   |   | 52528.3 |   |
| Budget |   |   |   | 60000 |   |
| Left over, expected |   |   |   | 12930.3 |   |
| Left over if every slot hour is used |   |   |   | 7471.67 |   |
| Checks |   |   |   |   |   |
| Worst case inside budget | OK |   |   |   |   |
| Fits the Dyno 4 slot | OK 78.1 of 90 h |   |   |   |   |
| At least 5 h of float in the slot | OK 11.9 h |   |   |   |   |
| Parts on hand | OK |   |   |   |   |
| Descent power inside Dyno 4 limit | OK 55.6 of 60 hp |   |   |   |   |
| Cabinet gets its 24 h | OK 24 h |   |   |   |   |
| For comparison: the Castellan proposal at the same prices |   |   |   |   |   |
| Item | Quantity | Unit | Price | Cost | Note |
| Dyno 2 with operator | 63 | h | 305 | 19215 | Castellan figure, "about 63 hours" |
| Adapter, drive | 1 | each | 1900 | 1900 |   |
| Thermocouples | 3 | article | 380 | 1140 |   |
| Data package and report | 1 | job | 4200 | 4200 |   |
| Castellan plan |   |   |   | 26455 | Cheaper, but answers neither of our questions |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Yellow cells with blue text are the only typed numbers that drive the plan. Change them here; everything else follows. |   |   |   |
| Switches |   |   |   |
| Item | Value | Unit | Where it comes from |
| Add a 4th block of 500 collection stops (1 = yes, 0 = no) | 0 | switch | Set to 1 if article 410-C has lost less than 10% torque by check 3. See Setup and rules, line 12. |
| Add the federal (FMVSS 121) sequence on Dyno 2 (1 = yes, 0 = no) | 0 | switch | Not recommended. Priced so the choice is visible. Reasons are in the Word report, section 2. |
| Truck and hill |   |   |   |
| Item | Value | Unit | Where it comes from |
| Truck weight for the descent tests | 56200 | lb | Heaviest of 983 scale tickets is 56,180 lb: unit 4105, 11/12/2025, 5:38 AM, an overnight load. NOT the telematics mass, which still reads its 40,200 lb start-up value on the exit road. |
| Truck weight in the 12/13 instrumented run | 48300 | lb | Scale ticket 519226, 12/13/2025 |
| Average weight on route | 46320 | lb | Midpoint of mean tare 40,193 and mean gross 52,447 lb on the tickets. Telematics mean once settled: 46,277 lb. |
| Speed held on the exit road | 12 | mph | Posted limit; instrumented run held 12.0 |
| SY-1 length | 1200 | ft | Telematics notes, surveyed |
| SY-1 drop | 144 | ft | Telematics notes, surveyed |
| SY-2 length | 2050 | ft | Telematics notes, surveyed |
| SY-2 drop | 338 | ft | Telematics notes, surveyed |
| SY-3 length | 1500 | ft | Telematics notes, surveyed |
| SY-3 drop | 150 | ft | Telematics notes, surveyed |
| Level roll between SY-1 and SY-2 | 42 | s | Instrumented run |
| Level roll between SY-2 and SY-3 | 58 | s | Instrumented run |
| Rolling resistance | 0.01 | lb per lb | Fitted to the instrumented run (best fit 0.0107 with friction 0.376) |
| Collection stops per truck per day | 1052 | stops | Telematics daily duty, mean |
| Collection stop entry speed | 9.5 | mph | Telematics daily duty, mean |
| Speed where the pads take over from regen | 4 | mph | Telematics daily duty, mean (range 3.6 to 4.4) |
| Collection stop deceleration | 4.72 | ft/s2 | Telematics daily duty, mean |
| Regen share of braking energy in collection | 0.874 |   | Telematics daily duty, mean |
| Brake (Halvorsen HE66-BBS-04 Rev D, sections 4.1 to 4.3) |   |   |   |
| Item | Value | Unit | Where it comes from |
| Steer axle rating | 20000 | lb | Unrestricted rating |
| Drive axle rating | 23000 | lb | Unrestricted rating (65 mph) |
| Drive axle intermittent rating | 24500 | lb | 35 mph maximum. Used in the Castellan proposal; not used here. |
| Steer tire static loaded radius | 19.7 | in | 4.2 |
| Drive tire static loaded radius | 19.5 | in | 4.2 |
| Steer chamber effective area | 24 | sq in | 4.3 |
| Drive chamber effective area, service side | 20 | sq in | 4.3 |
| Steer brake threshold | 3 | psi | 4.3 |
| Drive brake threshold | 5 | psi | 4.3 |
| Lever ratio | 15.8 |   | 4.3 |
| Mechanical efficiency | 0.92 |   | 4.3 |
| Effective radius | 6.85 | in | 4.3 |
| CX-410 friction | 0.38 |   | 4.3 nominal. The instrumented run works out to 0.378 to 0.379 at 1.0% rolling resistance. |
| Rotor weight | 75 | lb | 4.3 |
| Rotor heating, fitted to the 12/13 instrumented run |   |   |   |
| Item | Value | Unit | Where it comes from |
| Rotor heat capacity per lb | 0.133 | BTU/lb-F | Least-squares fit, steer axle, all 564 s; matches within 4 F. Normal for gray iron. |
| Truck cooling rate at 12 mph | 0.0012 | per s | Same fit. Drive axle alone gives 0.00110. |
| Ambient, instrumented run | 57 | F | File header |
| Steer rotor start, instrumented run | 89 | F | Mean of left and right, first 45 s |
| Drive rotor start, instrumented run | 80 | F | Mean of left and right, first 45 s |
| Dyno room temperature for predictions | 85 | F | Altamont: 75 to 95 F |
| Rotor start temperature for predictions | 95 | F | Start limit on the run sheet is 100 F |
| Test choices (my judgment; the report gives the reasons) |   |   |   |
| Item | Value | Unit | Where it comes from |
| Bed-in stops | 20 | stops | Short enough for a night crew: about 40 minutes |
| Bed-in speed | 30 | mph | A speed a truck can hold on a yard or industrial street |
| Bed-in deceleration | 10 | ft/s2 | Same rate as the federal burnish |
| Collection stops per block | 500 | stops | Three blocks = about a day and a half of route |
| Check stops | 10 | stops | Same count as the shop recheck |
| Check stop speed | 12 | mph | 15 mph or below so they time as low-energy stops |
| Lowest friction allowed on a descent | 0.25 |   | Judgment. At this friction a 60 psi pedal still slows a fully loaded truck on SY-2. See Limits. |

… (40 more rows in the original file)

**Sheet: Calcs**

| Calculations |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Units: lb, ft, s, psi, lb-ft, slug-ft2, F, BTU. Every number here is a formula on the Inputs tab. |   |   |   |   |   |   |   |
| A. Brake model: line pressure to torque |   |   |   |   |   |   |   |
| Torque per psi per sq in of chamber, per unit friction | 16.5953 | lb-ft | lever x efficiency x 2 pad faces x effective radius |   |   |   |   |
| Steer wheel end: torque per psi above threshold | 151.349 | lb-ft/psi | CX-410 |   |   |   |   |
| Drive wheel end: torque per psi above threshold | 126.124 | lb-ft/psi | CX-410 |   |   |   |   |
| Steer wheel end: road force per psi | 92.1922 | lb/psi |   |   |   |   |   |
| Drive wheel end: road force per psi | 77.6148 | lb/psi |   |   |   |   |   |
| Whole truck: road force per psi | 494.844 | lb/psi | 2 steer ends + 4 drive ends |   |   |   |   |
| Whole truck: force lost to thresholds | 2105.45 | lb | so total force = (road force per psi x line pressure) - this |   |   |   |   |
| Hill speed | 17.6 | ft/s |   |   |   |   |   |
| Steer rotor speed at hill speed | 102.376 | rpm | on static loaded radius, the federal dyno convention |   |   |   |   |
| Drive rotor speed at hill speed | 103.426 | rpm |   |   |   |   |   |
| B. Holding 12 mph on the exit road with no regen |   |   |   |   |   |   |   |
| Worst real load | SY-1 | SY-2 | SY-3 |   |   |   | Notes |
| Grade, drop over distance | 0.12 | 0.1649 | 0.1 |   |   |   |   |
| Brake force needed, whole truck (lb) | 6182 | 8704.15 | 5058 | weight x (grade - rolling resistance) |   |   |   |
| Line pressure, all six brakes (psi) | 16.7476 | 21.8445 | 14.4762 | same service pressure at every axle |   |   |   |
| Steer wheel-end torque (lb-ft) | 2080.69 | 2852.09 | 1736.91 |   |   |   |   |
| Drive wheel-end torque (lb-ft) | 1481.66 | 2124.49 | 1195.18 |   |   |   |   |
| Steer wheel-end power (hp) | 40.5575 | 55.594 | 33.8565 | compare with the 60 hp continuous limit of Dyno 4 |   |   |   |
| Drive wheel-end power (hp) | 29.1772 | 41.8362 | 23.5358 |   |   |   |   |
| Time on grade (s) | 68.1818 | 116.477 | 85.2273 |   |   |   |   |
| Instrumented run load | SY-1 | SY-2 | SY-3 |   |   |   | Notes |
| Grade, drop over distance | 0.12 | 0.1649 | 0.1 |   |   |   |   |
| Brake force needed, whole truck (lb) | 5313 | 7480.61 | 4347 | weight x (grade - rolling resistance) |   |   |   |
| Line pressure, all six brakes (psi) | 14.9915 | 19.3719 | 13.0394 | same service pressure at every axle |   |   |   |
| Steer wheel-end torque (lb-ft) | 1814.9 | 2477.87 | 1519.45 |   |   |   |   |
| Drive wheel-end torque (lb-ft) | 1260.17 | 1812.64 | 1013.96 |   |   |   |   |
| Steer wheel-end power (hp) | 35.3767 | 48.2996 | 29.6177 | compare with the 60 hp continuous limit of Dyno 4 |   |   |   |
| Drive wheel-end power (hp) | 24.8156 | 35.6951 | 19.9672 |   |   |   |   |
| Time on grade (s) | 68.1818 | 116.477 | 85.2273 |   |   |   |   |
| C. Rotor temperature through the descent (all heat into the rotor, cooling proportional to temperature above air) |   |   |   |   |   |   |   |
| Rotor heat capacity | 9.975 | BTU/F |   |   |   |   |   |
| Steer, 12/13 run as driven | Start | SY-1 end | Level end | SY-2 end | Level end | SY-3 end | Notes |
| Heat rate, one rotor (BTU/s) |   | 25.0038 | 0 | 34.1375 | 0 | 20.9334 |   |
| Duration (s) |   | 68.1818 | 42 | 116.477 | 58 | 85.2273 |   |
| Rotor temperature (F) | 89 | 250.74 | 241.372 | 590.135 | 554.868 | 677.391 |   |
| Drive, 12/13 run as driven | Start | SY-1 end | Level end | SY-2 end | Level end | SY-3 end | Notes |
| Heat rate, one rotor (BTU/s) |   | 17.5394 | 0 | 25.2288 | 0 | 14.1125 |   |
| Duration (s) |   | 68.1818 | 42 | 116.477 | 58 | 85.2273 |   |
| Rotor temperature (F) | 80 | 193.412 | 186.816 | 445.392 | 419.7 | 499.712 |   |
| Profile S on the dyno: steer, worst load | Start | SY-1 end | Level end | SY-2 end | Level end | SY-3 end | Notes |
| Heat rate, one rotor (BTU/s) |   | 28.6655 | 0 | 39.2931 | 0 | 23.9293 |   |
| Duration (s) |   | 68.1818 | 42 | 116.477 | 58 | 85.2273 |   |
| Rotor temperature (F) | 95 | 282.489 | 272.94 | 677.493 | 638.299 | 779.871 |   |
| Profile D on the dyno: drive, worst load | Start | SY-1 end | Level end | SY-2 end | Level end | SY-3 end | Notes |
| Heat rate, one rotor (BTU/s) |   | 20.6221 | 0 | 29.5692 | 0 | 16.6348 |   |
| Duration (s) |   | 68.1818 | 42 | 116.477 | 58 | 85.2273 |   |
| Rotor temperature (F) | 95 | 229.663 | 222.668 | 527.59 | 498.312 | 593.984 |   |
| D. Does the model match the truck? (instrumented run, unit 4107, 48,300 lb, regen off) |   |   |   |   |   |   |   |
|   | Model | Measured | Difference |   |   |   | Measured value is |
| SY-1 line pressure (psi) | 14.9915 | 15.04 | -0.0485 | mean over the grade |   |   |   |
| SY-2 line pressure (psi) | 19.3719 | 19.45 | -0.0781 | mean over the grade |   |   |   |
| SY-3 line pressure (psi) | 13.0394 | 13.05 | -0.0106 | mean over the grade |   |   |   |
| Steer rotor, end of SY-1 (F) | 250.74 | 251 | -0.2604 | mean of left and right |   |   |   |
| Steer rotor, end of SY-2 (F) | 590.135 | 590 | 0.1353 | mean of left and right |   |   |   |
| Steer rotor, end of SY-3 (F) | 677.391 | 676 | 1.3907 | mean of left and right; hottest single reading 682 |   |   |   |
| Drive rotor, end of SY-3 (F) | 499.712 | 501 | -1.2882 | mean of left and right, forward drive |   |   |   |
| E. Inertia, one wheel end = (axle load / 2 / 32.174) x static loaded radius squared |   |   |   |   |   |   |   |

… (34 more rows in the original file)

**Sheet: Truck evidence**

| Truck evidence |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Values copied from the telematics, charger, scale and shop files. Telematics times are UTC and were moved to Pacific time before matching to tickets. |   |   |   |   |   |   |   |   |   |   |
| A. Every Summit departure with no regen, 11/03/2025 to 01/09/2026 (SY-2 grade) |   |   |   |   |   |   |   |   |   |   |
| Date | Unit | Left, Pacific | Charge, % | Ticket time | Ticket lb | Weight used, lb | SY-2 line psi, measured | SY-2 line psi, model | Steer rotor peak, F (SY-3) | New steer pads the night before? |
| 2025-11-07 | 4102 | 05:24 | 98.4 | 05:55 | 55200 | 55200 | 21.8 | 21.5315 | no sensor |   |
| 2025-11-12 | 4105 | 05:09 | 98.4 | 05:38 | 56180 | 56180 | 21.5 | 21.8382 | no sensor | YES |
| 2025-11-12 | 4106 | 05:20 | 97.2 | 05:59 | 50960 | 50960 | 20.2 | 20.2044 | no sensor |   |
| 2025-11-13 | 4102 | 05:04 | 99.5 | 05:45 | 52180 | 52180 | 20.6 | 20.5863 | no sensor |   |
| 2025-11-17 | 4104 | 05:18 | 97.8 | 05:52 | 51720 | 51720 | 20.8 | 20.4423 | no sensor |   |
| 2025-11-18 | 4102 | 05:03 | 98.3 | 05:34 | 49800 | 49800 | 19.3 | 19.8414 | no sensor |   |
| 2025-11-18 | 4107 | 05:25 | 97.6 | 06:01 | 50440 | 50440 | 19.6 | 20.0417 | 678 |   |
| 2025-11-20 | 4107 | 05:28 | 98.4 | 06:09 | 52500 | 52500 | 20.8 | 20.6864 | 711 |   |
| 2025-11-21 | 4105 | 05:27 | 97.4 | 05:57 | 53080 | 53080 | 21 | 20.868 | no sensor |   |
| 2025-11-24 | 4106 | 05:28 | 97.8 | empty |   | 39900 | 17.4 | 16.7428 | no sensor |   |
| 2025-11-25 | 4103 | 05:20 | 97.9 | 05:57 | 52940 | 52940 | 20.9 | 20.8241 | 704 |   |
| 2025-11-25 | 4105 | 05:23 | 97.2 | 06:00 | 53000 | 53000 | 22.3 | 20.8429 | no sensor |   |
| 2025-11-26 | 4107 | 05:06 | 99.5 | 05:40 | 50260 | 50260 | 21 | 19.9853 | 671 |   |
| 2025-11-28 | 4104 | 05:05 | 97.7 | empty |   | 40220 | 17.5 | 16.843 | no sensor |   |
| 2025-11-28 | 4106 | 05:26 | 98.6 | 06:00 | 53440 | 53440 | 20.6 | 20.9806 | no sensor |   |
| 2025-12-01 | 4101 | 05:16 | 99.5 | empty |   | 40160 | 16.4 | 16.8242 | no sensor |   |
| 2025-12-02 | 4104 | 05:07 | 98.4 | 05:46 | 54900 | 54900 | 20.5 | 21.4376 | no sensor |   |
| 2025-12-03 | 4103 | 05:24 | 97.4 | empty |   | 40340 | 16.3 | 16.8805 | 558 |   |
| 2025-12-04 | 4103 | 05:07 | 99.5 | empty |   | 40340 | 16.4 | 16.8805 | 563 |   |
| 2025-12-09 | 4101 | 05:03 | 98.3 | 05:40 | 52500 | 52500 | 21.7 | 20.6864 | no sensor |   |
| 2025-12-09 | 4106 | 05:15 | 99.4 | 05:54 | 53620 | 53620 | 21.7 | 21.037 | no sensor |   |
| 2025-12-10 | 4104 | 05:03 | 97.9 | 05:42 | 54860 | 54860 | 21.7 | 21.4251 | no sensor |   |
| 2025-12-10 | 4102 | 05:25 | 98.9 | 05:57 | 52940 | 52940 | 21.8 | 20.8241 | no sensor |   |
| 2025-12-10 | 4103 | 05:27 | 99.3 | empty |   | 40340 | 16.1 | 16.8805 | 552 |   |
| 2025-12-11 | 4101 | 05:16 | 99.2 | empty |   | 40160 | 16.4 | 16.8242 | no sensor |   |
| 2025-12-16 | 4103 | 05:11 | 98.7 | empty |   | 40340 | 17 | 16.8805 | 561 |   |
| 2025-12-19 | 4106 | 05:21 | 97.9 | 05:52 | 55160 | 55160 | 21.9 | 21.519 | no sensor | YES |
| 2025-12-30 | 4101 | 05:02 | 98.2 | 05:37 | 50360 | 50360 | 20.4 | 20.0166 | no sensor |   |
| 2025-12-31 | 4106 | 05:07 | 97.6 | empty |   | 39900 | 16.4 | 16.7428 | no sensor |   |
| 2026-01-02 | 4102 | 05:16 | 98 | empty |   | 39940 | 17.6 | 16.7554 | no sensor |   |
| 2026-01-09 | 4106 | 05:16 | 98.3 | 06:00 | 54180 | 54180 | 21.9 | 21.2122 | no sensor |   |
| No-regen departures |   |   |   | 31 |   |   |   |   |   |   |
| of which loaded (early scale ticket) |   |   |   | 21 |   |   |   |   |   |   |
| Summit departures in the period |   |   |   | 313 |   |   |   |   |   |   |
| Share of departures with no regen |   |   |   | 0.099 |   |   |   |   |   |   |
| Share loaded with no regen |   |   |   | 0.0671 |   |   |   |   |   |   |
| Heaviest |   |   |   | 56180 |   |   |   |   |   |   |
| Mean model error, psi |   |   |   | -0.1424 |   |   |   |   |   |   |
| Departures cut to 40% regen by a pack under 50 F |   |   |   | 25 |   |   |   |   |   |   |
| B. Drive pads that read low on the roller tester, then again after scuffing or hard stops |   |   |   |   |   |   |   |   |   |   |
| Date | Unit | Axle | First, % | Recheck, % | Loss | Long pedal reported? |   |   |   |   |
| 2025-09-09 | 4103 | Drive 1 | 40 | 52 | 0.2308 | YES |   |   |   |   |
| 2025-09-09 | 4103 | Drive 2 | 33 | 45 | 0.2667 |   |   |   |   |   |
| 2025-09-11 | 4105 | Drive 1 | 33 | 44 | 0.25 |   |   |   |   |   |
| 2025-09-24 | 4110 | Drive 1 | 33 | 42 | 0.2143 |   |   |   |   |   |
| 2025-09-24 | 4110 | Drive 2 | 41 | 51 | 0.1961 |   |   |   |   |   |
| 2025-10-03 | 4102 | Drive 2 | 34 | 43 | 0.2093 |   |   |   |   |   |
| 2025-10-03 | 4106 | Drive 1 | 36 | 46 | 0.2174 |   |   |   |   |   |
| 2025-10-03 | 4106 | Drive 2 | 41 | 52 | 0.2115 | YES |   |   |   |   |
| 2025-10-08 | 4108 | Drive 1 | 39 | 51 | 0.2353 |   |   |   |   |   |
| 2025-10-08 | 4108 | Drive 2 | 35 | 44 | 0.2045 |   |   |   |   |   |
| 2025-10-17 | 4107 | Drive 1 | 34 | 45 | 0.2444 | YES |   |   |   |   |
| 2025-10-17 | 4107 | Drive 2 | 34 | 45 | 0.2444 |   |   |   |   |   |
| 2025-10-20 | 4109 | Drive 2 | 33 | 44 | 0.25 |   |   |   |   |   |
| 2025-10-28 | 4101 | Drive 1 | 41 | 52 | 0.2115 |   |   |   |   |   |
| 2025-10-28 | 4111 | Drive 1 | 34 | 44 | 0.2273 |   |   |   |   |   |

… (22 more rows in the original file)

## CX-620\_test\_recommendation.docx

[Open the file](output/CX-620_test_recommendation.docx) · Word document, 162 KB

To: Linda Black. This page is for Christine Hicks, Fleet Safety. From: Keisha Pena. January 21, 2026

#### The answer

**We should not accept Castellan's plan as written.** Test the new pad the way our trucks use it instead: a brand-new set, fully loaded, holding 12 mph down the Summit exit road with no help from the electric motors, next to the pad we run today. Then test whether the first stops of a damp morning get better or worse. The work takes 78 hours on one Altamont machine and should end February 19. It should cost **\$47,100** all in, and no more than \$52,500 if we use every hour being held for us.

#### Why that test

Most of the day the motors slow these trucks and the pads barely work. A truck that leaves Summit fully charged is different: the battery cannot take the energy, so the pads do all the work on a long hill that reaches 16.5%. Between November 3 and January 9 that happened on 31 of 313 Summit departures, and 21 of those trucks were carrying a load from the day before. Front rotors reached 711 F on the two trucks that have sensors.

We also fit pads at night and send the truck out at 5. Both times we changed front pads at Summit in that period, the next morning was a loaded, fully charged trip down that hill. Castellan's plan first makes 400 warm-up stops, so it could never show how an unused pad behaves there.

#### What we will and won't know at the end

| **We will know**                                                                                        | **We won't know**                                                                                                             |
|---------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------|
| Whether a new CX-620, straight from the box, can hold our heaviest truck (56,200 lb) on the Summit hill | How long the pads last. Castellan's 30% longer life is not tested                                                             |
| If it struggles, whether 20 firm stops before release would prevent it                                  | Whole-truck stopping distance, or how the pedal feels to a driver. This is one brake on a machine                             |
| Whether the first stops after light use and a damp night need more or less pedal than today's pad       | How it behaves at 40 to 55 F. The lab is at 75 to 95 F                                                                        |
| Whether ordinary stops at 12, 30 and 50 mph need more or less pedal than today's pad                    | How much pads vary. All our sets are one batch, and we have one or two per test: enough to find a big problem, not a rare one |

**The result will be one of three:** approve; approve only with a bed-in before release; or do not approve. The limits are set now, before anyone sees data (section 5). Even after a pass, I would repeat December's hill run on unit 4107 with the new pads before they go fleet-wide. That covers part of the right-hand column.

**About the pedal comments.** The shop log has five "long pedal" notes since September, not two, on five trucks, four of them from Summit. All are drive axles with glazed pads, so the problem is in today's pad and how little it works. The new pad may not fix it.

**One thing to do now.** Charge any Summit truck holding an overnight load to 90%, not 100%. Three trucks left that way; brake pressure on the steep grade averaged 5 to 6 psi instead of about 21. Dispatch needs to confirm the range is enough.

#### 1. What the trucks told us

(picture)

Unit 4107, December 13, regen off. The dashed line is a brake and heat model that matches the measured run within 0.1 psi and 2 F at the end of each grade.

- **The steer brake is the hard-working one, not the drive.** All six get the same air pressure, but the steer chambers are bigger and start to clamp at 3 psi instead of 5. The steer rotors ended at 676 F, the drive rotors at 501 F.

- **The December run was not the worst case.** It was ballasted to 48,300 lb. The heaviest morning ticket is 56,180 lb: unit 4105, November 12, at 98% charge, on steer pads fitted the night before. At that weight the model gives about 765 F on the truck, or 780 F in a warmer lab.

- **Telematics weight can't be used here.** It still reads its 40,200 lb start-up value on the exit road. I matched departures to early scale tickets instead. Only 25 of the 37 early tickets are marked CO, so I used ticket time, not the remark.

- **Halvorsen's 85 to 90% regen is right on average and misleading on the hill.** Our stops average 87%. But one loaded exit with no regen puts about 1.8 times as much heat into the pads as a whole day of collection stops.

- **The other problem is too little work.** Of 44 drive-axle checks on worn-in pads, 32 read low, then recovered after scuffing or hard stops. The loss averaged 23%. The CNG trucks, with normal pad work, had none.

#### 2. Castellan's plan

Dmitri is right that the federal sequence (FMVSS 121) is the recognized benchmark, and it is cheaper at about \$26,500. Its fade portion also puts more heat into a rotor than our hill, by about 1.3 times. It still answers a different question from ours:

| **What he proposes**            | **Problem for us**                                                                                                                                                              |
|---------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **400-stop burnish first**      | Cures the pad before it is tested. We never do that, and neither does Halvorsen ask for it (4.7).                                                                               |
| **No CX-410 for comparison**    | We could not say whether the pedal got better or worse. His friction data are from a one-inch, post-cured coupon, stop at 650 F, and show CX-620 falling from 0.41 to 0.33.     |
| **Federal pressure limits**     | Too loose to help. On our drive brake a pad passes the 100 psi limit with friction as low as 0.17, against 0.38 today.                                                          |
| **Drive wheel end, Dyno 2**     | The steer end runs hotter. Dyno 2 cannot hold a drag at all and cannot start a stop below 18 mph; our hill is 12 mph.                                                           |
| **Inertia for 24,500 lb**       | That rating is for 35 mph or less. A 50 mph test should use 23,000 lb: 944 slug-ft², not 1,005.                                                                                 |
| **"Several times more severe"** | About 1.3 times on heat, on a pad already cured. Not a safe stand-in for a new pad.                                                                                             |
| **Six sets supplied**           | Only four are production pads (26-A014). The two 25-X207 sets came from an R&D press and were scorched, which removes the very effect we are looking for. Leave them at Summit. |

I would not add the federal sequence. It costs \$8,000 with a second adapter, and if we also needed every held hour on Dyno 4 we would be about \$500 over budget. If you want it for the file, there is a switch for it in the workbook.

#### 3. The tests, in run order

All on Dyno 4. "620" is CX-620 and "410" is today's pad. Every compared set gets its own new rotor, because a rotor keeps the film of the pad it ran with. That uses all four production CX-620 sets, all four CX-410 sets and all seven new rotors.

| **Article**                    | **Wheel end**     | **What happens**                                                                                                                              | **What it tells us**                                                                                   |
|--------------------------------|-------------------|-----------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------|
| **COR (410)**                  | Steer, used rotor | Repeat the December run at 48,300 lb, twice                                                                                                   | Sets cooling air so the machine heats and cools like the truck. Proves the rig before a CX-620 goes on |
| **620-A, 410-A, 410-B, 620-B** | Steer             | Straight from the box: three loaded descents with a hot stop after each, cooling to 100 F between. Then a pressure sweep at 12, 30 and 50 mph | First-trip fade, whether it goes away with use, and normal pedal afterwards                            |
| **410-C, 620-D**               | Drive             | 20 bed-in stops, 1,500 light collection stops, 24 h in a humid cabinet, ten cold stops, one loaded descent, ten more stops                    | The long first pedal: better, worse or the same. Then a glazed, rusty pad on the hill                  |
| **620-C**                      | Steer             | 20 bed-in stops, then the same as 620-A                                                                                                       | Whether a bed-in the shop could do prevents fade                                                       |

#### 4. Conditions, and why

| **Condition**            | **Setting**                                     | **Why**                                                                                                                                                           |
|--------------------------|-------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Load and speed**       | 56,200 lb, 12 mph                               | Heaviest real ticket; posted speed. Needs 55.6 hp at the steer brake, inside Dyno 4's 60 hp. The truck's 66,000 lb rating would need 65 hp, so it can't be run    |
| **Steer descent torque** | 2,080 / 2,850 / 1,740 lb-ft for 68 / 116 / 85 s | SY-1, SY-2 and SY-3, with the level stretches between them. Drive: 1,480 / 2,120 / 1,200                                                                          |
| **Control**              | Constant torque                                 | A driver holding 12 mph adds pedal as friction drops. The machine default, constant pressure, would let torque fall and hide the fade                             |
| **Start temperature**    | 100 F or below                                  | A 5 AM truck. The default is 150 to 200 F                                                                                                                         |
| **Cooling air**          | 1,050 ft/min to start, then set by COR          | 12 mph is 1,056 ft/min. Altamont's cool-down times hint that the rig sheds heat more slowly than the truck, so we measure it, then lock one setting for both pads |
| **Light stops**          | 4 mph to 0 at 4.7 ft/s², 1,500 per set          | The speed where pads take over from regen; the fleet average stop. About a day and a half of route                                                                |
| **Bed-in**               | 20 stops from 30 mph, 2 min apart               | About 40 minutes. On a truck, regen has to be switched off or the pads won't heat                                                                                 |

**Extra stops if needed.** If today's pad has not lost 10% of its torque after 1,500 light stops, the lab adds 500 to both sets. That takes 4.2 hours from the float. If it still hasn't, the dyno did not reproduce our glaze and the cold-pedal question stays open.

##### Why these sample numbers

Parts set the ceiling. Two sets of each pad go on the first-trip test because that is the biggest risk and we need to see whether two sets agree. The bed-in and cold-pedal tests get one CX-620 set each, so treat those as a strong hint, not proof. Two passes out of two do not rule out an occasional bad set. There is no spare CX-620, so a rig fault on a first descent can't be repeated.

#### 5. Pass and fail

| **Measure**                                | **Limit for each CX-620 set**                                                            | **Basis**                                                                                                   |
|--------------------------------------------|------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------|
| **Friction on any descent**                | Never below 0.25 (steer: 31.6 psi on SY-2)                                               | At 0.25, 60 psi of pedal still slows a full truck on SY-2 at 5.4 ft/s², about like a normal collection stop |
| **Pedal on descents, hot stops and sweep** | Within 15% of CX-410, up or down (SY-2: about 19.0 to 24.7 psi)                          | Drivers complained where the loss was 20 to 24%. A grabbier pedal counts too                                |
| **First ten cold stops**                   | Torque at 17 psi within 15% of CX-410; back to 90% of its own baseline after the descent | Same basis. Counts only if CX-410 itself lost 10%                                                           |
| **Third descent against first**            | Pressure not more than 10% higher                                                        | Fade should wash out, not grow                                                                              |
| **Condition**                              | No flame, loose lining or through cracks                                                 | Judgment                                                                                                    |

| **Result**                                                  | **Decision**                                                                                              |
|-------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------|
| **All pass**                                                | Approve. Bed-in advised                                                                                   |
| **620-A or B outside 15% but above 0.25, and 620-C passes** | Approve only with a written bed-in before release                                                         |
| **620-A or B below 0.25**                                   | Do not approve for Summit, even if bed-in works. One missed bed-in would put a driver on the hill with it |
| **620-C or D fails**                                        | Do not approve. Back to Castellan with the data                                                           |

The full list is on the Limits tab of the workbook. The 0.25 and 15% limits are my judgment. I'd like you and Christine to agree to them before February 9. Pressures are worked from our brake model; the final comparison uses what CX-410 measures on the dyno.

#### 6. Time and money

| **Item**                                                       | **Amount**               |
|----------------------------------------------------------------|--------------------------|
| Dyno 4, 77.7 h at \$460                                        | \$35,750                 |
| Two adapters, thermocouples for eight articles, cabinet        | \$7,120                  |
| Data package and report                                        | \$4,200                  |
| **Expected total**                                             | **\$47,070**             |
| Reserve: the other 11.9 h in the slot, for overruns and reruns | \$5,460                  |
| **Most it can cost in the held slot**                          | **\$52,530 of \$60,000** |

I would leave the remaining \$7,500 unspent. There is no second request, and no more pads or rotors to test with.

#### 7. What has to happen, and what I assumed

| **Who**        | **What**                                                                                                                             | **By**     |
|----------------|--------------------------------------------------------------------------------------------------------------------------------------|------------|
| **Linda**      | Confirm the Dyno 4 plan with Ruth, order two adapters, release Dyno 2                                                                | Fri Jan 23 |
| **Ruth**       | Confirm 15 minutes per descent run (my estimate, not in her quote), a humidity-only cabinet cycle, and adapters ready for February 9 | Fri Jan 23 |
| **Dmitri**     | Confirm 26-A014 is finished exactly as production pads will be                                                                       | Fri Jan 30 |
| **Graciela**   | Tag and deliver parts; keep 25-X207 at Summit. Say whether a 30 mph bed-in with regen off is workable at night                       | Wed Feb 4  |
| **Purchasing** | Price a last CX-410 buy before June, and check California copper rules allow it. If CX-620 fails, that is our cover                  | End of Feb |

I assumed early tickets mean the load was aboard overnight; brake pressures on those mornings fit the ticket weights. The federal test details are from my knowledge of FMVSS 121, not a document in the folder, so check the current text before quoting them to Castellan. Full calculations, the run sheet and the departure list are in CX-620_dyno_run_sheet.xlsx.
