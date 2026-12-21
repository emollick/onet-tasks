# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-03-09\_Garcia\_CL-4418\_test\_plan.eml

[Open the file](inputs/2026-03-09_Garcia_CL-4418_test_plan.eml) · email, 1 KB

```
From: Ruth Garcia <rgarcia@pineislandtruck.com>
To: Alan Hunt <ahunt@crosslakecooler.com>
Cc: Joe Flores <jflores@crosslakecooler.com>
Date: Mon, 09 Mar 2026 15:42:00 -0500
Subject: CL-4418 test plan

Alan,

ES-117 Rev B and the truck data went to Joe last week. Before tomorrow's meeting, this is what I need from you.

Please send me the test plan by Wednesday, March 18. I'll sign it or mark it up by Friday the 20th. Nothing should go on a rig before I have signed.

I need the test report by Friday, May 8. Our first twelve trucks start down the line June 1 and I have to release the cooler two weeks before that.

Rev B no longer gives you fixed cycle counts. The old 100,000 pressure cycles and 4 hours per axis weren't tied to anything, and the CL-4410 passed both and still cracked in a year. I want the counts in your plan to come from the truck data, with the arithmetic shown so I can follow it.

I would like to be there for the burst tests. Tuesdays and Thursdays are best for me. I'm away April 13 to 17.

If you add a test that isn't in the spec, put it in the plan and mark it as added. I'll agree the pass mark when I sign.

Ruth Garcia
Product Engineer
Pine Island Truck Equipment, Inc.
Bossier City, LA
```

## CL-4410\_field\_returns\_2024-2025.csv

[Open the file](inputs/CL-4410_field_returns_2024-2025.csv) · CSV table, 2 KB

| RMA | Date in | Serial | Customer | Months in service | Complaint | Found | Disposition |
|---|---|---|---|---|---|---|---|
| 24-031 | 02/19/2024 | 4410-0117 | Pine Island | 9 | Leak | Crack at tank to core corner, port side | Replaced |
| 24-038 | 03/11/2024 | 4410-0098 | Pine Island | 13 | Leak | Crack at tank to core corner, port side | Replaced |
| 24-052 | 05/06/2024 | 4410-0142 | Haughton Fleet | 8 | Loose / rattle | Lower bracket cracked at bend | Replaced |
| 24-067 | 06/24/2024 | 4410-0120 | Pine Island | 15 | Fan dead | Green corrosion in fan connector, water in boot | Fan replaced |
| 24-071 | 07/08/2024 | 4410-0163 | Pine Island | 10 | Leak | Crack at tank to core corner, far side | Replaced |
| 24-088 | 08/29/2024 | 4410-0155 | Keithville Oil Tools | 14 | Leak | Outer plate pinhole, white corrosion under mud | Replaced |
| 24-090 | 09/03/2024 | 4410-0171 | Pine Island | 12 | Leak | Both lower brackets cracked, core hit frame | Replaced |
| 24-104 | 10/21/2024 | 4410-0134 | Haughton Fleet | 19 | Fan dead | Water in connector. Customer pressure washes weekly | Fan replaced |
| 24-113 | 11/25/2024 | 4410-0188 | Pine Island | 11 | Leak, cold morning | Plate split between passes, bulged | Replaced |
| 25-006 | 01/14/2025 | 4410-0192 | Pine Island | 12 | Leak, cold morning | Plate split between passes, bulged | Replaced |
| 25-011 | 02/03/2025 | 4410-0159 | Keithville Oil Tools | 20 | Leak | Crack at tank to core corner, port side | Replaced |
| 25-019 | 03/17/2025 | 4410-0204 | Pine Island | 9 | Loose / rattle | Upper bracket cracked at bend | Replaced |
| 25-027 | 04/22/2025 | 4410-0211 | Haughton Fleet | 7 | Leak | Forklift tine through core | Not warranty |
| 25-040 | 06/09/2025 | 4410-0199 | Pine Island | 16 | Runs hot | Fins packed with mud. Cleaned, tested good | Returned |
| 25-046 | 07/01/2025 | 4410-0216 | Pine Island | 12 | Leak | Crack at tank to core corner, far side | Replaced |
| 25-058 | 08/18/2025 | 4410-0178 | Keithville Oil Tools | 22 | Fan dead | Water in connector, pin eaten away | Fan replaced |
| 25-063 | 09/15/2025 | 4410-0225 | Pine Island | 11 | Leak | Lower bracket cracked, tank rubbed through | Replaced |
| 25-079 | 11/10/2025 | 4410-0230 | Haughton Fleet | 13 | Leak | Crack at tank to core corner, port side | Replaced |

## CL-4418\_duty\_and\_road\_data.xlsx

[Open the file](inputs/CL-4418_duty_and_road_data.xlsx) · Excel workbook, 10 KB

**Sheet: Trucks**

| PITE logged duty for CL-4418 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Reduced 02/06/2026 by R. Garcia from truck loggers. Goes with ES-117 Rev B. |   |   |   |   |   |   |   |
| Truck | Body | Chassis GVWR, lb | Working area | Logged from | Logged to | Operating days logged | Remarks |
| 31 | 30-ton winch | 54,600 | DeSoto Parish | 11/03/2025 | 12/05/2025 | 24 | Most PTO work |
| 44 | 15-ton crane | 40,000 | Caddo and Bossier | 11/03/2025 | 12/19/2025 | 33 | Frame accelerometer failed 11/20, replaced 11/21. Bad day removed |
| 52 | Hot-oil unit | 58,000 | Panola County, TX | 11/10/2025 | 12/19/2025 | 28 | Most highway |
| Channels: cooler inlet pressure and oil temperature at 100 Hz, frame rail acceleration at the cooler brackets at 2,000 Hz, GPS speed. |   |   |   |   |   |   |   |
| Swings were counted by rainflow and put in classes. Each class is listed at its largest value. |   |   |   |   |   |   |   |
| Average per operating day in all tables. |   |   |   |   |   |   |   |
| Highest pressure seen in any file was 185 psig, truck 44, 12/02/2025, oil at 31 °F. |   |   |   |   |   |   |   |

**Sheet: Pressure**

| Pressure swings at cooler inlet, events per operating day |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Class | Event | Low, psig | High, psig | Swing, psi | Truck 31 | Truck 44 | Truck 52 |
| P1 | Cold start, first pressurization of the day or after long shutdown | 0 | 185 | 185 | 3 | 4 | 3 |
| P2 | Hot restart | 0 | 120 | 120 | 13 | 11 | 16 |
| P3 | Idle to PTO / governed speed and back | 20 | 110 | 90 | 410 | 355 | 268 |
| P4 | Range shift, converter lockup on/off | 60 | 105 | 45 | 880 | 620 | 1040 |
| P5 | Ripple, below 25 psi swing, listed at 20 | 80 | 100 | 20 | 8600 | 9900 | 11200 |

**Sheet: Thermal**

| Oil temperature swings at cooler inlet, events per operating day |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Class | Event | Low, °F | High, °F | Swing, °F | Truck 31 | Truck 44 | Truck 52 |
| T1 | Cold start to working temperature | 65 | 215 | 150 | 1.6 | 2 | 1.8 |
| T2 | Work / idle cool-down between picks or stops | 145 | 215 | 70 | 9 | 7 | 8 |
| T3 | Small swing with fan cycling | 165 | 190 | 25 | 58 | 64 | 71 |

**Sheet: Road hours**

| Moving hours per operating day by surface |   |   |   |   |
|---|---|---|---|---|
| Surface | Typical speed, mph | Truck 31 | Truck 44 | Truck 52 |
| Lease road | 10 to 25 | 1.1 | 0.8 | 0.9 |
| Parish gravel | 30 to 45 | 1.2 | 1.4 | 0.9 |
| Highway | 55 to 70 | 2.4 | 2.1 | 3.2 |
| Parked with PTO running: frame level under 0.05 g rms on all three trucks, left out. |   |   |   |   |

**Sheet: Frame PSD**

| Frame rail acceleration at cooler brackets, g²/Hz |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Envelope of the three trucks, straight lines between points on log-log axes. |   |   |   |   |   |   |   |   |   |   |   |
| Vertical axis |   |   |   |   |   |   |   |   |   |   |   |
| Surface | 5 Hz | 8 Hz | 15 Hz | 25 Hz | 40 Hz | 60 Hz | 100 Hz | 200 Hz | 350 Hz | 500 Hz | Overall g rms, 5 to 500 Hz |
| Lease road | 0.02 | 0.03 | 0.03 | 0.012 | 0.008 | 0.008 | 0.005 | 0.002 | 0.001 | 0.0005 | 1.29 |
| Parish gravel | 0.009 | 0.013 | 0.012 | 0.005 | 0.0035 | 0.0035 | 0.0022 | 0.001 | 0.0005 | 0.0002 | 0.86 |
| Highway | 0.002 | 0.0028 | 0.0024 | 0.0012 | 0.001 | 0.0012 | 0.001 | 0.0005 | 0.0002 | 0.0001 | 0.51 |
| Lateral axis |   |   |   |   |   |   |   |   |   |   |   |
| Surface | 5 Hz | 8 Hz | 15 Hz | 25 Hz | 40 Hz | 60 Hz | 100 Hz | 200 Hz | 350 Hz | 500 Hz | Overall g rms, 5 to 500 Hz |
| Lease road | 0.01 | 0.014 | 0.012 | 0.006 | 0.0045 | 0.005 | 0.003 | 0.0012 | 0.0006 | 0.0003 | 0.95 |
| Parish gravel | 0.0042 | 0.006 | 0.005 | 0.0026 | 0.002 | 0.0022 | 0.0013 | 0.0006 | 0.0003 | 0.0001 | 0.64 |
| Highway | 0.0008 | 0.0011 | 0.001 | 0.0006 | 0.0005 | 0.0006 | 0.0005 | 0.0003 | 0.0001 | 0.0001 | 0.37 |
| Longitudinal axis |   |   |   |   |   |   |   |   |   |   |   |
| Surface | 5 Hz | 8 Hz | 15 Hz | 25 Hz | 40 Hz | 60 Hz | 100 Hz | 200 Hz | 350 Hz | 500 Hz | Overall g rms, 5 to 500 Hz |
| Lease road | 0.007 | 0.009 | 0.008 | 0.005 | 0.004 | 0.0042 | 0.0026 | 0.001 | 0.0005 | 0.0002 | 0.86 |
| Parish gravel | 0.003 | 0.004 | 0.0036 | 0.0022 | 0.0018 | 0.0018 | 0.0012 | 0.0005 | 0.0002 | 0.0001 | 0.58 |
| Highway | 0.0006 | 0.0008 | 0.0008 | 0.0005 | 0.0004 | 0.0005 | 0.0004 | 0.0002 | 0.0001 | 0.0001 | 0.33 |

## CL-4418\_outline\_rev2.pdf

[Open the file](inputs/CL-4418_outline_rev2.pdf) · PDF, 6 KB

```
22.0
20.00 mounting
14.0 core
17.5
11.50 mounting
A  OIL IN
B  OIL OUT
FRONT VIEW (FAN SIDE, GUARD FITTED)
7.4
2.25
ISOLATOR, 4 PL
AIR
FAN, PULLER
J1 FAN / S1 CONNECTOR
LEFT SIDE VIEW
NOTES
1. Dimensions in inches. ±0.06 unless noted.
2. Core: brazed plate-fin, 3003 with 4045 clad.
    Tanks 5052, welded to core after braze.
3. Ports A, B: SAE J1926-1, -12 ORB. Torque 70 lbf·ft.
4. Isolators: M10, neoprene 60 durometer, 4 places.
    Torque 35 lbf·ft. Brackets 10 ga steel.
5. Weight 21.4 lb dry, 24.5 lb with oil.
    Oil volume 0.45 gal.
6. Fan 13 in. puller, 12 V, 19 A nominal at 13.5 V.
7. Thermoswitch S1 in tank B: on 180 °F, off 165 °F.
    Jumper J1 pins 3 and 4 to run fan without S1.
8. Calculated heat rejection at ES-117 para 4.1
    point: 47,500 BTU/h. Airflow 1,400 cfm.
9. Calculated pressure drop at para 4.2 point: 9 psi.
CROSS LAKE COOLER WORKS LLC
Shreveport, Louisiana
OUTLINE, AUX TRANSMISSION OIL COOLER WITH FAN
Customer: Pine Island Truck Equipment    Spec: ES-117
DRAWN  K. Mendez  02/20/2026
DWG NO.  CL-4418   REV 2
CHECKED  A. Hunt  02/24/2026
SCALE  NONE      SHEET 1 OF 1
REV 1  02/06/2026  First issue
REV 2  02/24/2026  Tank corner radius 0.12 to 0.38. Brackets 12 ga to 10 ga,
              gusset added. Fan connector moved to sealed 4-way J1.
```

## PITE\_ES-117\_RevB\_aux\_trans\_cooler.pdf

[Open the file](inputs/PITE_ES-117_RevB_aux_trans_cooler.pdf) · PDF, 8 KB

```
--- page 1 of 2 ---
PINE ISLAND TRUCK EQUIPMENT, INC.
Bossier City, Louisiana
Engineering Specification ES-117
Revision B    02/12/2026
Property of Pine Island Truck Equipment. Supplier use only.
Page 1
Auxiliary Transmission Oil Cooler, Frame Mounted, Electric Fan
Rev
Date
Change
By
-
06/18/2021
First release
S. Pruitt
A
09/07/2023
Proof pressure was 250 psig. Section 7 added.
R. Garcia
B
02/12/2026
Section 5 rewritten around logged truck duty. Fixed cycle counts deleted. Para
4.8 added.
R. Garcia
1. Scope
This specification covers the remote transmission oil cooler fitted to PITE winch, crane and hot-oil trucks built on
33,000 to 60,000 lb GVWR chassis with Allison 3000 and 4000 series automatic transmissions. The cooler bolts to
stand-off brackets outside the left frame rail behind the cab, with 8 in. clear behind the core for air, in series after the
radiator cooler.
2. Referenced documents
ASTM B117, Operating Salt Spray (Fog) Apparatus
ISO 20653, Road vehicles, Degrees of protection (IP code)
SAE J1455, Environmental Practices for Electronic Equipment in Heavy-Duty Vehicles (guidance only)
MIL-STD-810H, Method 514.8, Vibration (guidance only)
The duty data that goes with this specification is the PITE file CL-4418_duty_and_road_data.xlsx.
3. Service conditions
Item
Value
Fluid
Synthetic ATF approved to Allison TES 668
Oil temperature at cooler inlet
250 °F maximum continuous; 265 °F short term
Ambient
0 to 110 °F. Air reaching the cooler can be 5 °F over ambient
Oil flow
8.0 gpm at governed speed
Working pressure
120 psig maximum, oil hot. Higher for a few seconds on a cold start (see duty data)
Supply voltage at fan connector
13.5 V nominal, 12 V system
Location
Open frame rail. Lease-road dust and mud, produced-water splash, pressure washing
about weekly
Design life
8 years at 260 operating days per year
4. Requirements
4.1   Heat rejection. Not less than 42,000 BTU/h with oil entering at 250 °F and 8.0 gpm, air on to the core at 115 °F
at sea-level pressure, fan at 13.5 V, guard fitted. Inlet temperature difference (oil in minus air on) is 135 °F at
this point. If the test is run with air at another temperature, correct the result to 135 °F and account for the
difference in air density. Test at least three units. Every unit shall pass.
4.2   Oil pressure drop. Not more than 14 psi port to port at 8.0 gpm with oil entering at 200 °F.
4.3   Leakage. None at 150 psig air, part under water, 60 seconds minimum. Every unit.
4.4   Proof. 300 psig for 2 minutes with no leak and no permanent set over 0.020 in. across the tanks. Every unit.

--- page 2 of 2 ---
PINE ISLAND TRUCK EQUIPMENT, INC.
Bossier City, Louisiana
Engineering Specification ES-117
Revision B    02/12/2026
Property of Pine Island Truck Equipment. Supplier use only.
Page 2
4.5   Burst. Not less than 600 psig at room temperature. Two new units, and every unit that completes pressure
cycling.
4.6   Corrosion. 500 hours to ASTM B117, two units, then 4.3. No perforation, no loss of fan function.
4.7   Fan. Draws not more than 22 A at 13.5 V and runs after every durability test. Bearing and brush life are covered
by the fan maker's 8,000 hour certificate and need not be repeated.
4.8   Retained performance. After thermal cycling and after vibration, each unit shall keep at least 90% of its own
heat rejection measured before the test.
5. Durability validation
5.1   Pressure cycling, thermal cycling and vibration are each validated to 90% reliability at 90% confidence at one
design life, with no failures. A failure is any leak at 4.3, any crack in the core, tanks, ports or mounts, or any
loss of fan function.
5.2   One design life is 2,080 operating days at the design duty. Design duty is the highest of the three logged
trucks, taken separately for each event class or road surface.
5.3   Fewer units may be run for longer, using a Weibull slope of 2.0 for all three tests. Not fewer than three units,
and not more than three design lives per unit.
5.4   Service duty may be converted to a smaller number of more severe test cycles by Miner's rule, using the
exponents and limits below.
Test
Damage goes as
Limit on test severity
Pressure cycling
Pressure swing to the 5th power
Peak not over 80% of proof pressure. Oil at 250 °F ± 10
Thermal cycling
Oil temperature swing to the 4th power
Oil not over 265 °F
Vibration
Overall g rms to the 7.5 power (PSD level
to the 3.75 power)
Keep the spectrum shape of the roughest surface in each
axis. Not over 2.0 times its g rms. 5 to 500 Hz. Three axes,
full life in each
5.5   A unit counts toward one durability test only. Heat rejection, pressure drop, leak and proof tests do not use up a
unit.
5.6   Units shall be production intent, mounted by their own brackets and isolators, with no supports that the truck
does not have.
6. Supplier test plan
The plan is submitted to PITE Engineering for signature before testing starts. For each test it shall give the
requirement paragraph, units used, mounting and setup, test conditions with tolerances, instruments, duration or
cycles with the working that led to them, inspection points, and pass/fail criteria. It shall show the order of tests for
every serial number and the calendar.
7. Records
Keep raw data and tested units for 12 months after the report. Instruments shall be in calibration on the day they are
used.
```

## Sabine\_lab\_capability\_and\_openings.pdf

[Open the file](inputs/Sabine_lab_capability_and_openings.pdf) · PDF, 4 KB

```
SABINE ENVIRONMENTAL TEST LAB
Marshall, Texas     Vibration  |  Corrosion  |  Water and dust ingress
Capability sheet, issued 03/05/2026 to Cross Lake Cooler Works. Prices on separate quote.
Page 1
Joe, here is what we have and when it is open. Holds are free until March 20. Martha Abernathy, scheduling
Electrodynamic shaker, system V-2
Parameter
Value
Force
2,000 lbf sine peak; 1,500 lbf rms random
Frequency
5 to 2,000 Hz
Stroke
2.0 in. peak to peak
Velocity
70 in/s peak
Moving weight, less fixture and
parts
Vertical on 30 x 30 in. head expander: 102 lb. Horizontal on slip table: 138 lb
Fixture on the shelf
24 x 26 in. magnesium plate with risers, 52 lb, first mode 690 Hz. Takes three CL-44xx coolers
side by side. Customer drills it
Control
Closed loop random, 1 to 4 control accelerometers, average or maximum. Usual tolerance ±3
dB, overall ±10% g rms
Extra channels
8 response accelerometers
Services to the part
12 V supply, 0 to 15 V, 80 A. Oil-filled parts allowed with drip tray. Up to 60 psig static on the
part. No hot oil
Running
Round the clock with alarm shutdown on over-test, open channel or customer pressure switch.
Axis change 3 to 4 hours
Salt fog cabinet, SF-1 (ASTM B117)
Parameter
Value
Work space
48 x 30 x 30 in.
Load
Two CL-44xx size parts
Conditions
5% NaCl, 95 °F, collection 1.0 to 2.0 mL/h per 80 cm², pH 6.5 to 7.2, logged daily
Starts
Mondays. Runs through weekends
Water ingress, WB-1 (ISO 20653)
Code
What we run
IPX6K
75 L/min at about 145 psi, 6.3 mm nozzle, at least 3 minutes
IPX9K
176 °F water, 14 to 16 L/min at 1,160 to 1,450 psi, 4 to 6 in. away, at 0, 30, 60 and 90 degrees,
30 seconds each, turntable 5 rpm
Services
12 V supply on the part while spraying. Current logged
Open
Tuesdays and Wednesdays, half-day bookings
Openings as of 03/05/2026
Equipment
Open
V-2 shaker
Mon Apr 6, 8 am to Sat Apr 11, 8 pm
V-2 shaker
Mon Apr 20, 8 am to Fri Apr 24, 5 pm
SF-1
Any Monday from Mar 30
WB-1
Any Tuesday or Wednesday from Mar 31
We pick up in Shreveport on Mondays and Thursdays if you give us a day's notice. Reports go out five working days
after the test ends.
```

## Test\_room\_equipment.xlsx

[Open the file](inputs/Test_room_equipment.xlsx) · Excel workbook, 9 KB

**Sheet: Rigs**

| Cross Lake Cooler Works test room, rigs |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Updated 03/06/2026  R. Tidwell |   |   |   |   |   |   |
| ID | Rig | What it does | Limits | Stations | Notes | Free from |
| HB-1 | Hot oil bench | Heat rejection and pressure drop. Oil loop with nozzle airflow chamber | Oil 2 to 15 gpm, to 275 °F, 24 kW heater. Air 400 to 2,500 cfm | 1 | Air comes from the room and is not heated. Room runs 70 to 80 °F in spring. Booster blower holds zero static at the cooler so the cooler fan does its own work. About 2.5 hours per unit for heat rejection plus pressure drop | 03/25/2026 |
| PR-1 | Pressure cycle rig | Pressure pulses with hot oil | 0 to 400 psig, 0.1 to 1.0 Hz, oil to 265 °F. Total part volume 2.0 gal | 4 | 0.5 Hz gives a clean square wave on this size of cooler. At 1 Hz the peak falls short. Runs unattended, trips on low pressure or low tank level | 03/25/2026 |
| TR-1 | Thermal cycle rig | Switches parts between hot and chilled oil | Hot tank to 270 °F. Cold tank down to 60 °F. 4 gpm per station | 3 | CL-4410 size takes 4.0 minutes per full cycle, oil out within 5 °F of oil in at both ends. Runs unattended. Trips on leak or tank temperature | 03/30/2026 |
| BH-1 | Hydrostatic pump | Proof and burst | 0 to 1,500 psig, water-glycol | 1 | In the steel box behind the shop. Remote gauge and camera | Any time |
| LT-1 | Leak tank | Air under water | 0 to 200 psig regulated | 1 |   | Any time |
| Rigs run nights and weekends. Raul checks them at 7 am and 9 pm. Count 90% running time on anything longer than two days. |   |   |   |   |   |   |

**Sheet: Instruments**

| Instruments |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| ID | Type | Make / model | Range | Accuracy | Where | Cal date | Cal due | Notes |
| FM-01 | Coriolis flow meter | Micro Motion F050 | 0 to 20 gpm | ±0.2% rdg | HB-1 | 11/12/2025 | 11/12/2026 |   |
| FM-02 | Turbine flow meter | Hoffer HO 3/4 | 3 to 25 gpm | ±1.0% rdg | TR-1 | 04/10/2025 | 04/10/2026 |   |
| RT-11 | RTD, 4-wire, pair with RT-12 | Omega P-M-1/10 | 0 to 400 °F | ±0.2 °F, matched pair ±0.1 °F | HB-1 oil in | 09/22/2025 | 09/22/2026 |   |
| RT-12 | RTD, 4-wire, pair with RT-11 | Omega P-M-1/10 | 0 to 400 °F | ±0.2 °F, matched pair ±0.1 °F | HB-1 oil out | 09/22/2025 | 09/22/2026 |   |
| TG-03 | Air-on grid, 9 type T thermocouples | Shop made | 32 to 200 °F | ±0.9 °F | HB-1 | 01/15/2026 | 01/15/2027 |   |
| TG-04 | Air-off grid, 9 type T thermocouples | Shop made | 32 to 250 °F | ±0.9 °F | HB-1 | 01/15/2026 | 01/15/2027 |   |
| DP-02 | Differential pressure | Rosemount 3051CD | 0 to 36 psi | ±0.1 psi | HB-1 oil | 08/04/2025 | 08/04/2026 |   |
| DP-05 | Differential pressure, nozzles | Setra 264 | 0 to 5 in. H2O | ±1% FS | HB-1 air | 08/04/2025 | 08/04/2026 |   |
| DP-06 | Static at cooler face | Setra 264 | ±0.5 in. H2O | ±1% FS | HB-1 air | 08/04/2025 | 08/04/2026 |   |
| BR-01 | Barometer | Vaisala PTB110 | 800 to 1,060 hPa | ±0.3 hPa | Test room | 06/17/2025 | 06/17/2026 |   |
| PT-07 | Pressure transducer | Kulite ETM-375 | 0 to 500 psig | ±0.5% FS | PR-1 manifold | 03/31/2025 | 03/31/2026 |   |
| PT-08 | Pressure transducer | Kulite ETM-375 | 0 to 500 psig | ±0.5% FS | PR-1 far port / spare | 12/09/2025 | 12/09/2026 |   |
| PT-12 | Pressure transducer | Ashcroft G2 | 0 to 2,000 psig | ±1% FS | BH-1 | 10/28/2025 | 10/28/2026 |   |
| PG-04 | Test gauge | Ashcroft 1082 | 0 to 600 psig | ±0.25% FS | BH-1 proof | 10/28/2025 | 10/28/2026 |   |
| PG-09 | Test gauge | Ashcroft 1082 | 0 to 200 psig | ±0.25% FS | LT-1 | 10/28/2025 | 10/28/2026 |   |
| TC-21 to 28 | Type K thermocouples | Omega | to 500 °F | ±2 °F | PR-1, TR-1 | 02/02/2026 | 02/02/2027 |   |
| DL-01 | Data logger, 40 channel | Keysight 34972A |   |   | HB-1 | 07/21/2025 | 07/21/2026 |   |
| DL-02 | Data logger, 16 channel | Graphtec GL840 | 1 kHz max on 4 ch |   | PR-1 or TR-1 | 07/21/2025 | 07/21/2026 |   |
| DL-03 | Data logger | Fluke 2625A |   |   | Shelf |   |   | Dead display. Do not use |
| PS-02 | DC supply | Sorensen DCS | 0 to 20 V, 50 A | ±0.1% V | HB-1 fan | 05/19/2025 | 05/19/2026 |   |
| CM-01 | DC clamp meter | Fluke 376 | 0 to 999 A | ±2% rdg | Roving | 05/19/2025 | 05/19/2026 |   |
| DI-06 | Dial indicator with bridge | Starrett 25-441 | 0 to 1.000 in. | ±0.001 in. | BH-1 | 01/08/2026 | 01/08/2027 | For set across tanks |
| TW-03 | Torque wrench | CDI 2503MFRPH | 25 to 250 lbf·ft | ±4% | Bench | 02/17/2026 | 02/17/2027 |   |
| VS-01 | Dye penetrant kit | Magnaflux SK-816 |   |   | Bench |   |   | Exp 08/2027 |
| Calibration goes to Longview. One week door to door for any item. |   |   |   |   |   |   |   |   |

**Sheet: ATF**

| Synthetic ATF, TES 668, properties from oil supplier sheet |   |   |   |
|---|---|---|---|
| Temp, °F | Density, lb/gal | Specific heat, BTU/lb·°F | Viscosity, cSt |
| 60 | 7.16 | 0.47 | 84 |
| 100 | 7.05 | 0.49 | 34 |
| 150 | 6.91 | 0.515 | 14.6 |
| 200 | 6.76 | 0.54 | 8.1 |
| 220 | 6.7 | 0.55 | 6.8 |
| 240 | 6.64 | 0.56 | 5.8 |
| 250 | 6.61 | 0.565 | 5.4 |
