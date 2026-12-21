# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CC-101\_grain\_flow\_r3.pdf

[Open the file](inputs/CC-101_grain_flow_r3.pdf) · PDF, 42 KB

```
HEAD FLOOR
GALLERY
BOOT BASEMENT
TUNNEL
DRYER PIT
ANNEX (outdoors)
CONCRETE HOUSE BINS
2.2 million bu
L-1   75 hp
L-2   75 hp
C-1
pit 1 drag
C-2
pit 2 drag
PIT 1
PIT 2
C-3 GALLERY BELT
to house bins
C-5 TUNNEL RECLAIM BELT
L-3   125 hp, drive
RAIL LOADOUT
scale and spout
L-4   50 hp
C-6
wet corn drag
WET BINS
180,000 bu
DRYER
L-5   60 hp, outside leg
ANNEX PIT
C-4
annex fill drag
ANNEX BINS
520,000 bu
NOTES
1. MCC building (not shown) is a separate block building 160 ft south of the
    house. It holds the starters, the L-3 drive, the old panel and the LW-64.
2. L-3 and L-4 heads are on the same head floor as L-1 and L-2.
3. Elevator legs pass through the floors. Casings are dust tight.
4. Annex bins empty by gravity to trucks. Not shown.
GRAIN FLOW AND EQUIPMENT ROOMS
Cross Creek Farmers Cooperative, Rossville, KS
Not to scale
Wakarusa Instrument & Controls, Inc., Topeka, KS
DWG CC-101   REV 3   9/22/26   J. ALVAREZ
```

## CC-310\_cause\_and\_effect\_r2.xlsx

[Open the file](inputs/CC-310_cause_and_effect_r2.xlsx) · Excel workbook, 7 KB

**Sheet: Cause and effect**

| CC-310 Cause and effect, shutdowns |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Rev 2, 22 Sep 2026, J. Lopez. S = motor stops at once. Machines downstream of the fault keep running to clear themselves. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Fault on | Group | Cause | L-1<br>K1 | C-1<br>K2 | L-2<br>K3 | C-2<br>K4 | C-3<br>K5 | L-3<br>K6 | C-5<br>K7 | L-4<br>K8 | C-6<br>K9 | L-5<br>K10 | C-4<br>K11 |
| L-1 | A | Low speed, bearing shutdown temperature, or alignment fault past its delay | S | S |   |   |   |   |   |   |   |   |   |
| C-1 | A | Low speed, bearing shutdown temperature, or plug switch |   | S |   |   |   |   |   |   |   |   |   |
| L-2 | B | Low speed, bearing shutdown temperature, or alignment fault past its delay |   |   | S | S |   |   |   |   |   |   |   |
| C-2 | B | Low speed, bearing shutdown temperature, or plug switch |   |   |   | S |   |   |   |   |   |   |   |
| C-3 | C | Low speed, bearing shutdown temperature, or alignment fault past its delay | S | S | S | S | S |   |   |   |   |   |   |
| L-3 | D | Low speed, bearing shutdown temperature, or alignment fault past its delay |   |   |   |   |   | S | S |   |   |   |   |
| C-5 | D | Low speed, bearing shutdown temperature, or alignment fault past its delay |   |   |   |   |   |   | S |   |   |   |   |
| L-4 | E | Low speed, bearing shutdown temperature, or alignment fault past its delay |   |   |   |   |   |   |   | S | S |   |   |
| C-6 | E | Low speed, bearing shutdown temperature, or plug switch |   |   |   |   |   |   |   |   | S |   |   |
| L-5 | F | Low speed, bearing shutdown temperature, or alignment fault past its delay |   |   |   |   |   |   |   |   |   | S |   |
| C-4 | F | Low speed, bearing shutdown temperature, or plug switch |   |   |   |   |   |   |   |   |   | S | S |
| ALL | - | Emergency stop string open, or LW-64 loses power | S | S | S | S | S | S | S | S | S | S | S |
| K1 to K11 are the LW-64 shutdown relays, one per motor, contact in series with the starter coil. The LW-64 ties the relays together in its own logic, so a stop passes from one machine to another only if both motors are on the LW-64. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Groups**

| Equipment groups for changeover |   |   |   |   |
|---|---|---|---|---|
| Machines in a group stop each other, so a group is changed over in one outage and is not left part landed. |   |   |   |   |
| Group | Machines | LW-64 points | Motors | Speed points |
| A | L-1 and C-1 (pit 1 side) | 15 | 2 | 2 |
| B | L-2 and C-2 (pit 2 side) | 15 | 2 | 2 |
| C | C-3 (gallery belt) | 9 | 1 | 1 |
| D | L-3 and C-5 (shipping) | 18 | 2 | 2 |
| E | L-4 and C-6 (dryer) | 15 | 2 | 2 |
| F | L-5 and C-4 (annex) | 15 | 2 | 2 |
| System | Outdoor air sensor, emergency stop, loss of power | 1 | - | - |

## CC-310\_site\_survey.xlsx

[Open the file](inputs/CC-310_site_survey.xlsx) · Excel workbook, 14 KB

**Sheet: Machines**

| Cross Creek Farmers Cooperative, Rossville elevator: machine survey |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Job CC-310. Taken by M. Torres and crew, 19 Aug to 25 Sep 2026. Shaft speeds with TI-16 contact tach after 15 min of steady running. |   |   |   |   |   |   |   |   |   |   |   |   |
| Machine | Service | Motor hp | Starter | Head pulley dia, in. | Boot pulley dia, in. | New speed sensor looks at | Shaft speed there, rpm | Targets on that shaft | Start to full speed, s | Running with | Date | Notes |
| L-1 | Receiving leg, pit 1 | 75 | Across the line | 72 | 42 | Boot shaft | 64 | 4 | 9 | Loaded, corn | 08/19/26 | 4 bolt heads on hub |
| C-1 | Pit 1 drag | 25 | Across the line |   |   | Tail shaft | 38 | 4 | 4 | Loaded, corn | 08/19/26 |   |
| L-2 | Receiving leg, pit 2 | 75 | Across the line | 72 | 42 | Boot shaft | 63 | 1 | 9 | Loaded, corn | 08/20/26 | 3-7/16 in. shaft, smooth. One clamp-on flag |
| C-2 | Pit 2 drag | 25 | Across the line |   |   | Tail shaft | 38 | 4 | 4 | Loaded, corn | 08/20/26 |   |
| C-3 | Gallery belt, 36 in. | 40 | Across the line |   |   | Tail pulley shaft | 79.5 | 4 | 8 | Loaded, corn | 08/27/26 |   |
| L-3 | Shipping leg | 125 | VFD | 84 | 42 | Boot shaft | 56 | 4 | 22 | Loaded, old-crop beans | 09/02/26 | Drive keypad 48.0 Hz |
| C-5 | Tunnel reclaim belt, 42 in. | 50 | Across the line |   |   | Tail pulley shaft | 87.5 | 4 | 10 | Loaded, old-crop beans | 09/02/26 |   |
| L-4 | Dryer leg | 50 | Across the line | 48 | 30 | Head shaft | 52 | 4 | 8 | Loaded, wet corn | 09/16/26 | 4 bolts on coupling flange. Boot shaft 2-15/16 in. |
| C-6 | Wet corn drag to L-4 | 20 | Across the line |   |   | Tail shaft | 32 | 4 | 4 | Loaded, wet corn | 09/16/26 |   |
| L-5 | Annex leg | 60 | Across the line | 48 | 30 | Boot shaft | 78 | 2 | 12 | Loaded, corn | 09/23/26 | Two flags at 180 deg |
| C-4 | Annex fill drag | 30 | Across the line |   |   | Tail shaft | 35 | 4 | 5 | Loaded, corn | 09/23/26 |   |
| Pulley diameters are over the lagging, from the co-op's belt records. Pulleys measured on the legs only. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Points**

| Point list, new LW-64 system |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Job CC-310. Whip = cable from the sensor to its junction box, 22 AWG stranded pair, length as pulled. |   |   |   |   |   |   |   |   |   |   |
| All sensors below are mounted and wired to the junction boxes. Home runs are pulled and tagged at the LW-64 but not landed. |   |   |   |   |   |   |   |   |   |   |
| Tag | Machine | Group | Point | Room | Sensor | Junction box | Whip, ft | LW-64 input | Mounted | Notes |
| SE-101 | L-1 | A | Speed, boot shaft | Boot basement | Inductive prox, 10-30 Vdc, dust-ignitionproof | JB-1 | 27 | SP1 | 08/19/26 |   |
| TE-101 | L-1 | A | Head bearing temperature, drive side | Head floor | PT100, 2-wire, 3/8-16 bearing stud | JB-2 | 39 | RT1 | 08/19/26 |   |
| TE-102 | L-1 | A | Head bearing temperature, off side | Head floor | PT100, 2-wire, 3/8-16 bearing stud | JB-2 | 32 | RT2 | 08/19/26 |   |
| TE-103 | L-1 | A | Boot bearing temperature, drive side | Boot basement | PT100, 2-wire, 3/8-16 bearing stud | JB-1 | 28 | RT3 | 08/19/26 |   |
| TE-104 | L-1 | A | Boot bearing temperature, off side | Boot basement | PT100, 2-wire, 3/8-16 bearing stud | JB-1 | 42 | RT4 | 08/19/26 |   |
| ZS-101 | L-1 | A | Head belt alignment, left | Head floor | Alignment switch, NC contact | JB-2 | 33 | DI1 | 08/19/26 |   |
| ZS-102 | L-1 | A | Head belt alignment, right | Head floor | Alignment switch, NC contact | JB-2 | 43 | DI2 | 08/19/26 |   |
| ZS-103 | L-1 | A | Boot belt alignment, left | Boot basement | Alignment switch, NC contact | JB-1 | 37 | DI3 | 08/19/26 |   |
| ZS-104 | L-1 | A | Boot belt alignment, right | Boot basement | Alignment switch, NC contact | JB-1 | 24 | DI4 | 08/19/26 |   |
| SE-1101 | C-1 | A | Speed, tail shaft | Boot basement | Inductive prox, 10-30 Vdc, dust-ignitionproof | JB-1 | 32 | SP2 | 08/19/26 |   |
| TE-1101 | C-1 | A | Head bearing temperature, drive side | Boot basement | PT100, 2-wire, 3/8-16 bearing stud | JB-1 | 35 | RT5 | 08/19/26 |   |
| TE-1102 | C-1 | A | Head bearing temperature, off side | Boot basement | PT100, 2-wire, 3/8-16 bearing stud | JB-1 | 42 | RT6 | 08/19/26 |   |
| TE-1103 | C-1 | A | Tail bearing temperature, drive side | Boot basement | PT100, 2-wire, 3/8-16 bearing stud | JB-1 | 64 | RT7 | 08/19/26 |   |
| TE-1104 | C-1 | A | Tail bearing temperature, off side | Boot basement | PT100, 2-wire, 3/8-16 bearing stud | JB-1 | 54 | RT8 | 08/19/26 |   |
| LS-1101 | C-1 | A | Plug switch, discharge | Boot basement | Plug switch, NC contact | JB-1 | 12 | DI5 | 08/19/26 |   |
| SE-201 | L-2 | B | Speed, boot shaft | Boot basement | Inductive prox, 10-30 Vdc, dust-ignitionproof | JB-1 | 39 | SP3 | 08/20/26 |   |
| TE-201 | L-2 | B | Head bearing temperature, drive side | Head floor | PT100, 2-wire, 3/8-16 bearing stud | JB-2 | 33 | RT9 | 08/20/26 |   |
| TE-202 | L-2 | B | Head bearing temperature, off side | Head floor | PT100, 2-wire, 3/8-16 bearing stud | JB-2 | 60 | RT10 | 08/20/26 |   |
| TE-203 | L-2 | B | Boot bearing temperature, drive side | Boot basement | PT100, 2-wire, 3/8-16 bearing stud | JB-1 | 19 | RT11 | 08/20/26 |   |
| TE-204 | L-2 | B | Boot bearing temperature, off side | Boot basement | PT100, 2-wire, 3/8-16 bearing stud | JB-1 | 46 | RT12 | 08/20/26 |   |
| ZS-201 | L-2 | B | Head belt alignment, left | Head floor | Alignment switch, NC contact | JB-2 | 45 | DI6 | 08/20/26 |   |
| ZS-202 | L-2 | B | Head belt alignment, right | Head floor | Alignment switch, NC contact | JB-2 | 19 | DI7 | 08/20/26 |   |
| ZS-203 | L-2 | B | Boot belt alignment, left | Boot basement | Alignment switch, NC contact | JB-1 | 19 | DI8 | 08/20/26 |   |
| ZS-204 | L-2 | B | Boot belt alignment, right | Boot basement | Alignment switch, NC contact | JB-1 | 38 | DI9 | 08/20/26 |   |
| SE-1201 | C-2 | B | Speed, tail shaft | Boot basement | Inductive prox, 10-30 Vdc, dust-ignitionproof | JB-1 | 25 | SP4 | 08/20/26 |   |
| TE-1201 | C-2 | B | Head bearing temperature, drive side | Boot basement | PT100, 2-wire, 3/8-16 bearing stud | JB-1 | 28 | RT13 | 08/20/26 |   |
| TE-1202 | C-2 | B | Head bearing temperature, off side | Boot basement | PT100, 2-wire, 3/8-16 bearing stud | JB-1 | 34 | RT14 | 08/20/26 |   |
| TE-1203 | C-2 | B | Tail bearing temperature, drive side | Boot basement | PT100, 2-wire, 3/8-16 bearing stud | JB-1 | 59 | RT15 | 08/20/26 |   |
| TE-1204 | C-2 | B | Tail bearing temperature, off side | Boot basement | PT100, 2-wire, 3/8-16 bearing stud | JB-1 | 62 | RT16 | 08/20/26 |   |
| LS-1201 | C-2 | B | Plug switch, discharge | Boot basement | Plug switch, NC contact | JB-1 | 31 | DI10 | 08/20/26 |   |
| SE-1301 | C-3 | C | Speed, tail pulley shaft | Gallery | Inductive prox, 10-30 Vdc, dust-ignitionproof | JB-4 | 33 | SP5 | 08/27/26 |   |
| TE-1301 | C-3 | C | Head bearing temperature, drive side | Gallery | PT100, 2-wire, 3/8-16 bearing stud | JB-3 | 21 | RT17 | 08/27/26 |   |
| TE-1302 | C-3 | C | Head bearing temperature, off side | Gallery | PT100, 2-wire, 3/8-16 bearing stud | JB-3 | 25 | RT18 | 08/27/26 |   |
| TE-1303 | C-3 | C | Tail bearing temperature, drive side | Gallery | PT100, 2-wire, 3/8-16 bearing stud | JB-4 | 55 | RT19 | 08/27/26 |   |
| TE-1304 | C-3 | C | Tail bearing temperature, off side | Gallery | PT100, 2-wire, 3/8-16 bearing stud | JB-4 | 20 | RT20 | 08/27/26 |   |
| ZS-1301 | C-3 | C | Head belt alignment, left | Gallery | Alignment switch, NC contact | JB-3 | 28 | DI11 | 08/27/26 |   |
| ZS-1302 | C-3 | C | Head belt alignment, right | Gallery | Alignment switch, NC contact | JB-3 | 42 | DI12 | 08/27/26 |   |
| ZS-1303 | C-3 | C | Tail belt alignment, left | Gallery | Alignment switch, NC contact | JB-4 | 24 | DI13 | 08/27/26 |   |
| ZS-1304 | C-3 | C | Tail belt alignment, right | Gallery | Alignment switch, NC contact | JB-4 | 41 | DI14 | 08/27/26 |   |
| SE-301 | L-3 | D | Speed, boot shaft | Boot basement | Inductive prox, 10-30 Vdc, dust-ignitionproof | JB-1 | 38 | SP6 | 09/02/26 |   |
| TE-301 | L-3 | D | Head bearing temperature, drive side | Head floor | PT100, 2-wire, 3/8-16 bearing stud | JB-2 | 31 | RT21 | 09/02/26 |   |
| TE-302 | L-3 | D | Head bearing temperature, off side | Head floor | PT100, 2-wire, 3/8-16 bearing stud | JB-2 | 22 | RT22 | 09/02/26 |   |
| TE-303 | L-3 | D | Boot bearing temperature, drive side | Boot basement | PT100, 2-wire, 3/8-16 bearing stud | JB-1 | 64 | RT23 | 09/02/26 |   |
| TE-304 | L-3 | D | Boot bearing temperature, off side | Boot basement | PT100, 2-wire, 3/8-16 bearing stud | JB-1 | 41 | RT24 | 09/02/26 |   |
| ZS-301 | L-3 | D | Head belt alignment, left | Head floor | Alignment switch, NC contact | JB-2 | 38 | DI15 | 09/02/26 |   |
| ZS-302 | L-3 | D | Head belt alignment, right | Head floor | Alignment switch, NC contact | JB-2 | 30 | DI16 | 09/02/26 |   |
| ZS-303 | L-3 | D | Boot belt alignment, left | Boot basement | Alignment switch, NC contact | JB-1 | 19 | DI17 | 09/02/26 |   |
| ZS-304 | L-3 | D | Boot belt alignment, right | Boot basement | Alignment switch, NC contact | JB-1 | 32 | DI18 | 09/02/26 |   |
| SE-1501 | C-5 | D | Speed, tail pulley shaft | Tunnel | Inductive prox, 10-30 Vdc, dust-ignitionproof | JB-5 | 36 | SP7 | 09/02/26 |   |
| TE-1501 | C-5 | D | Head bearing temperature, drive side | Tunnel | PT100, 2-wire, 3/8-16 bearing stud | JB-5 | 19 | RT25 | 09/02/26 |   |
| TE-1502 | C-5 | D | Head bearing temperature, off side | Tunnel | PT100, 2-wire, 3/8-16 bearing stud | JB-5 | 25 | RT26 | 09/02/26 |   |
| TE-1503 | C-5 | D | Tail bearing temperature, drive side | Tunnel | PT100, 2-wire, 3/8-16 bearing stud | JB-5 | 24 | RT27 | 09/02/26 |   |
| TE-1504 | C-5 | D | Tail bearing temperature, off side | Tunnel | PT100, 2-wire, 3/8-16 bearing stud | JB-5 | 27 | RT28 | 09/02/26 |   |
| ZS-1501 | C-5 | D | Head belt alignment, left | Tunnel | Alignment switch, NC contact | JB-5 | 37 | DI19 | 09/02/26 |   |
| ZS-1502 | C-5 | D | Head belt alignment, right | Tunnel | Alignment switch, NC contact | JB-5 | 43 | DI20 | 09/02/26 |   |
| ZS-1503 | C-5 | D | Tail belt alignment, left | Tunnel | Alignment switch, NC contact | JB-5 | 20 | DI21 | 09/02/26 |   |

… (32 more rows in the original file)

**Sheet: Junction boxes**

| Junction boxes and home runs |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Home run = multi-pair cable from the junction box to the LW-64 in the MCC building. 18 AWG stranded copper pairs, overall shield. Lengths from the reel footage marks. |   |   |   |   |   |   |   |
| Junction box | Room | Home run | Pairs | Length, ft | Spare pairs | Megger, 500 Vdc | Date |
| JB-1 | Boot basement | HR-01 | 36 | 240 | 4 | &gt; 500 Mohm | 09/24/26 |
| JB-2 | Head floor | HR-02 | 24 | 610 | 6 | &gt; 500 Mohm | 09/24/26 |
| JB-3 | Gallery, west end | HR-03 | 12 | 680 | 8 | &gt; 500 Mohm | 09/24/26 |
| JB-4 | Gallery, east end | HR-04 | 12 | 905 | 6 | &gt; 500 Mohm | 09/24/26 |
| JB-5 | Tunnel | HR-05 | 16 | 540 | 6 | &gt; 500 Mohm | 09/24/26 |
| JB-6 | Dryer pit | HR-06 | 24 | 420 | 13 | &gt; 500 Mohm | 09/25/26 |
| JB-7 | Annex, grade | HR-07 | 12 | 735 | 6 | &gt; 500 Mohm | 09/25/26 |
| JB-8 | Annex, head platform | HR-08 | 24 | 960 | 13 | &gt; 500 Mohm | 09/25/26 |

## CC-310\_time\_standards\_and\_test\_gear.xlsx

[Open the file](inputs/CC-310_time_standards_and_test_gear.xlsx) · Excel workbook, 9 KB

**Sheet: Outage hours**

| Shop time standards, LW-64 retrofit work |   |   |   |   |
|---|---|---|---|---|
| Rev 11, M. Torres, 3 Aug 2026. Clock hours for our usual crew of two plus electrician, not man-hours. Work goes in the order shown unless the job says otherwise. |   |   |   |   |
| Code | Task | Unit | Hours | Notes |
| T1 | Lock out, sweep down, permit, walk the job with the co-op | per visit | 1 | Every visit that opens or touches a machine |
| T2 | Land home-run pairs, load settings | per point | 0.1 |   |
| T3 | Motor stop circuit: lift the old-panel contact out of the starter coil circuit, land the LW-64 relay contact | per motor | 0.75 | Needs the electrician |
| T4 | Point check, sensor to LW-64 display | per point | 0.15 | Two people, one each end |
| T5 | Cause and effect check at the starters | per motor in the group | 0.25 | Needs the electrician |
| T6 | Low-speed shutdown test | per speed point, per running speed | 0.5 |   |
| T7 | Loaded run and speed check | per group | 1 |   |
| T8 | Put back, final settings printout, sign-off | per group | 0.5 |   |
| T9 | Whole-system test: emergency stop string, loss of power, restart | once | 2 | All changed-over motors, house idle. Needs the electrician |
| Extras |   |   |   |   |
| X1 | Swap a bearing sensor | each | 0.5 |   |
| X2 | Add a junction box, surface mount | each | 2.5 | Plus cable |
| X3 | Fit a split target wheel to a shaft | each | 2 | Guard off and on, gap set |
| X4 | Move a speed sensor to another shaft | each | 3 | Clamp bracket, split target wheel, new whip to nearest box |
| X5 | Megger and re-terminate a home run | each | 0.75 |   |
| X6 | Bring in a 4-20 mA signal from a drive or transmitter | each | 1 | Needs the electrician. Pair must already be in the tray |
| X7 | Swap an alignment switch | each | 0.5 |   |
| X8 | Replace LW-64 input card | each | 0.75 | Panel off |

**Sheet: Test gear**

| Test gear going to Cross Creek |   |   |   |   |
|---|---|---|---|---|
| Packing list, M. Torres, 5 Oct 2026 |   |   |   |   |
| Tag | Item | Hazardous location listing | Accuracy | Calibration due |
| TI-04 | Function and pulse generator, 0.1 Hz to 20 kHz, 24 V output | Not listed for hazardous locations | 0.1 % | 02/11/27 |
| TI-07 | Dry-block heater for bearing studs, 95 to 400 deg F, 120 Vac | Not listed for hazardous locations | 1.0 deg F | 03/02/27 |
| TI-09 | Resistance decade box, 0 to 1,111 ohm in 0.1 ohm steps | Passive, no battery. Factory Mutual letter on file for Class II Div 1 | 0.1 ohm | 01/20/27 |
| TI-12 | Multimeter, intrinsically safe | Class I, II, III Div 1 | 0.5 % | 04/15/27 |
| TI-15 | Photo tachometer, laser | Not listed for hazardous locations | 0.05 % | 05/06/27 |
| TI-16 | Contact tachometer, mechanical dial | No electrical parts | 1 % | 05/06/27 |
| TI-18 | Laptop with LW-64 settings software | Not listed for hazardous locations | - | - |
| TI-19 | Two-way radios, four | Class I, II, III Div 1 | - | - |
| TI-21 | Insulation tester, 500 and 1000 V | Not listed for hazardous locations | 3 % | 06/30/27 |
| TI-22 | Glass thermometer, 20 to 220 deg F, with vacuum flask | No electrical parts | 1 deg F | 07/19/27 |
| TI-25 | Feeler gauges, non-sparking set | No electrical parts | - | - |

**Sheet: Shop stock for the job**

| Set aside for CC-310 |   |   |   |
|---|---|---|---|
| Stock check 5 Oct 2026, M. Williams |   |   |   |
| Part | Description | On shelf | Reorder time |
| TW-8 | Split target wheel, 8 targets, split hub for 2-7/16 to 3-15/16 in. shafts | 2 | 5 weeks |
| BK-21 | Clamp bracket for prox sensor, no drilling | 3 | 1 week |
| PX-18 | Inductive prox sensor, spare | 2 | 2 weeks |
| RS-38 | PT100 bearing stud sensor, spare | 4 | 2 weeks |
| AS-5 | Alignment switch, spare | 2 | 2 weeks |
| CB-22 | 22 AWG shielded pair, ft | 350 | 1 week |
| RC-6 | Relay card for LW-64 | 1 | 3 weeks |

## CCFC\_contractor\_safety\_rules\_CS-07.docx

[Open the file](inputs/CCFC_contractor_safety_rules_CS-07.docx) · Word document, 38 KB

#### Contractor Safety Rules, Rossville Elevator

Beverly Kennedy, Safety Director. These rules apply to every contractor who goes past the scale house. Your foreman signs the last page before work starts.

##### 1. Coming and going

- Sign in at the scale house. Hours on site are 6:00 am to 8:00 pm.

- Hard hat, safety glasses and steel toes past the scale. High-visibility vest anywhere trucks or rail cars move.

- Review the emergency action plan with the location manager on the first day. The evacuation horn is tested Mondays at 10:00 am.

- No smoking, vaping, lighters or matches past the scale house.

##### 2. Classified rooms

Grain dust is Class II, Group G. This is how we treat each area.

| Area                                                      | We treat it as                         | What is there                         |
|-----------------------------------------------------------|----------------------------------------|---------------------------------------|
| Inside any leg casing, drag, belt enclosure, spout or bin | Division 1                             | Never opened with the machine running |
| Boot basement                                             | Division 2                             | L-1, L-2, L-3 boots, C-1, C-2         |
| Head floor                                                | Division 2                             | L-1, L-2, L-3, L-4 heads and drives   |
| Gallery                                                   | Division 2                             | C-3                                   |
| Tunnel                                                    | Division 2                             | C-5                                   |
| Dryer pit                                                 | Division 2                             | L-4 boot, C-6                         |
| Annex, grade and head platform                            | Division 2 within 10 ft of L-5 and C-4 | L-5, C-4                              |
| MCC building                                              | Unclassified                           | Starters, L-3 drive, monitor panels   |
| Scale house, office, shop                                 | Unclassified                           |                                       |

##### 3. Tools and instruments in classified rooms

- Anything that plugs in or has a battery stays out of a classified room unless it is listed for Class II, Group G, or is covered by a hot work permit. That includes phones, laptops, cordless drills and meters.

- A permit for a room is written only when every machine in that room is locked out, the floor and ledges are swept clean, and the co-op's fire watch is present. It ends when any machine in the room starts, and at the end of the shift in any case.

- Passive items with no power of their own, and hand tools, do not need a permit. Use non-sparking tools on casings.

- Welding, cutting and grinding are by separate permit, with two days' notice to the Safety Director.

##### 4. Lockout

- Each person puts on their own lock. The location manager locks first and comes off last.

- Lock out the machine being worked on, the machine feeding it and anything it discharges into that could turn it.

- Lockout is at the starter disconnect in the MCC building. The L-3 drive needs fifteen minutes after power is off before the cabinet is opened.

- A machine may be unlocked for a test run only after a head count and with all guards and covers back on.

##### 5. Housekeeping

- Dust on floors within 35 feet of a leg is kept under 1/8 inch. If you raise it, you sweep it.

- No compressed air for blowing down while anything in the room is running.

- Parts, wire ends and packaging are counted in and counted out. Metal in the grain stream is an incident.

##### 6. Monitoring systems

- No one bypasses, jumpers or silences a motion, alignment or bearing monitor on a machine that is running.

- Any machine found to be running without one is reported to the location manager and the Safety Director the same day.

- A choked leg is dug out by hand. It is not bumped or jogged.

##### 7. Confined space

- Bins, pits under grating and leg boots are entered only under our entry permit, with an attendant. Reaching through an inspection door with the leg locked out is not entry.

##### Sign-off

Company \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Foreman \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_\_\_

## LW-64\_Settings\_and\_Operation\_48-1108\_revF.pdf

[Open the file](inputs/LW-64_Settings_and_Operation_48-1108_revF.pdf) · PDF, 53 KB

```
--- page 1 of 7 ---
LW-64 LegWatch
Hazard monitor for bucket elevators and conveyors
Settings and Operation
Document 48-1108, Revision F. Firmware 4.2 and later.
Companion documents
48-1107
Installation and Sensor Mounting
48-1109
Control Drawings and Terminal Layouts
48-1112
LW-Link Settings Software
Wakarusa Instrument & Controls, Inc.
Topeka, Kansas

--- page 2 of 7 ---
LW-64 Settings and Operation   48-1108 Rev F   April 2026
Page 2
1. What the LW-64 does
The LW-64 reads shaft speed, bearing temperature and switch inputs on up to twelve machines. It sounds an
alarm when a reading leaves its normal range and opens the shutdown relay for that machine when the
reading reaches the shutdown level. Each shutdown relay has one contact, wired in series with the coil of the
motor starter. Relays are closed when all is well and open on a fault, on loss of power and on a processor fault.
The LW-64 enclosure is general purpose, NEMA 12. It goes in an unclassified room. Field wiring to sensors in
classified areas is covered in 48-1109.
2. Inputs and outputs
Terminals
Number
Type
Use
SP1 to SP12
12
Pulse, 10 to 30 Vdc prox, sourcing or
sinking
Shaft speed. 0.1 to 200 pulses per second
RT1 to RT48
48
PT100, 100.0 ohm at 0 deg C, 2-wire
Bearing and air temperature. Minus 40 to 450
deg F
DI1 to DI32
32
Dry contact, 24 Vdc wetting
Alignment, plug and rub switches. Normally
closed
AI1 to AI4
4
4 to 20 mA, 250 ohm
General purpose
K1 to K12
12
Form A relay, 5 A 250 Vac
Motor shutdown
K13, K14
2
Form C relay
Horn, remote alarm
ES
1
Dry contact string
Emergency stop. Opens K1 to K12 directly,
not through the processor
Input scan
Switch and temperature inputs are scanned every 0.25 s. Speed inputs are counted all the time by a separate
counter on each channel.

--- page 3 of 7 ---
LW-64 Settings and Operation   48-1108 Rev F   April 2026
Page 3
3. Speed channels
Each speed channel has the settings below. All can be changed from the front panel in PROGRAM or from
LW-Link.
Setting
Meaning
Range
Factory
TARGETS
Number of targets passing the sensor per turn of the shaft
1 to 60
1
NORMAL
Normal speed of the sensed shaft, rpm
0.1 to 999.9
0.0 (channel
off)
GATE
Counting time, seconds
1 to 20, whole
seconds
5
ALARM
Percent of NORMAL. A reading below this sounds the alarm
50 to 99, whole
percent
90
SHUTDOWN
Percent of NORMAL. Readings below this open the relay, subject
to CONFIRM
50 to 99, whole
percent
80
CONFIRM
Number of readings in a row below SHUTDOWN before the relay
opens
1 to 5
2
INHIBIT
Time after the motor starts during which low speed is ignored,
seconds. At the end of INHIBIT a new gate begins
0 to 60
10
MODE
FIX or REF. See 3.3
FIX
3.1 How a speed reading is made
The channel counts pulses from the moment the gate opens until it closes. At the close of the gate it works out
rpm = pulses counted x 60 / (GATE x TARGETS)
shows the result, compares it with ALARM and SHUTDOWN, clears the count and opens the next gate. Gates
run end to end and are not timed to the pulses. Between gates the display holds the last reading.
3.2 How a shutdown is made
When CONFIRM readings in a row are below SHUTDOWN, the processor opens the shutdown relay of that
machine and of any machine tied to it in the cause and effect table. The relay is open within 0.5 s of the close
of the deciding gate. One reading at or above SHUTDOWN starts the CONFIRM count again. Shutdowns latch
until RESET is pressed.
3.3 MODE
In FIX, NORMAL is the figure entered. In REF, the working NORMAL is the figure entered multiplied by the
signal on a chosen analog input, where 4 mA is zero and 20 mA is 1.00. ALARM and SHUTDOWN follow the
working NORMAL. REF has a floor, REF MIN, 10 to 90 percent, factory 25. With the signal below 3.6 mA the
channel goes to alarm and the working NORMAL is the figure entered. A change in the signal takes effect at
the start of the next gate.
3.4 LEARN
Holding LEARN for five seconds with the machine running stores the average of the last ten readings as
NORMAL. LEARN is not available in REF.

--- page 4 of 7 ---
LW-64 Settings and Operation   48-1108 Rev F   April 2026
Page 4
4. Temperature channels
Setting
Meaning
Range
Factory
USE
OFF, BEARING or AMBIENT. One channel may be set to
AMBIENT
OFF
LEAD
Field wiring resistance, whole loop, ohms. Taken off the
measured resistance before it is turned into temperature
0.0 to 25.0
0.0
RISE ALARM
Degrees F above AMBIENT that sounds the alarm
10 to 150
50
RISE SHUTDOWN
Degrees F above AMBIENT that opens the relay
20 to 200
80
HIGH SHUTDOWN
Actual temperature, deg F, that opens the relay whatever
AMBIENT reads
100 to 250
175
DELAY
Seconds a reading must stay past a limit before anything
happens
1 to 60
5
4.1 Reading
The input measures the resistance across its two terminals, takes off LEAD and converts the rest on the
standard 0.00385 curve. Accuracy of the input is 1 deg F with LEAD set correctly. An open loop reads OPEN
and alarms. A shorted loop reads SHORT and alarms.
4.2 Ambient
If the AMBIENT channel fails, RISE limits use the last good value for one hour and then 100 deg F.
5. Switch channels
Setting
Meaning
Range
Factory
USE
OFF, ALIGN, PLUG or GENERAL
OFF
ALARM DELAY
Seconds from switch opening to alarm
0 to 30
0
STOP DELAY
Seconds from switch opening to relay opening
0 to 60, or NONE
5
Switches are wired normally closed. A broken wire therefore acts as a fault.
6. Cause and effect table
The table sets which relays open for a fault on each machine. A row and a column for a motor do nothing until
its relay is marked IN SERVICE. Factory setting for every relay is NOT IN SERVICE, in which case the relay
stays closed and the channels assigned to it display only.

--- page 5 of 7 ---
LW-64 Settings and Operation   48-1108 Rev F   April 2026
Page 5
7. Operating modes
7.1 RUN
Normal mode. Readings, alarms and shutdowns are all active.
7.2 PROGRAM
Opens the settings of one channel at a time. That channel keeps its old settings until SAVE is pressed. All
other channels stay in RUN. SAVE restarts the channel with a new gate. PROGRAM closes itself after ten
minutes without a key.
7.3 TEST
TEST lets the technician work every input and see the response on the display. Each alarm and shutdown that
would have happened is shown and written to the log with a T beside it. While the LW-64 is in TEST, relays K1
to K12 are held closed and K13 and K14 are silent. Press RUN to leave TEST. If it is left alone, TEST goes
back to RUN after 60 minutes. The emergency stop string works in every mode.
7.4 SIMULATE
Puts a typed value into one channel in place of its input. The channel treats the value as real and its alarms
and relays work. SIMULATE ends when the key is released or after two minutes. Other channels are not
affected. SIMULATE does not check the sensor or its wiring.
7.5 HOLD
Freezes one channel at its last reading for up to 15 minutes so a sensor can be changed. A held channel
cannot alarm or shut down. The display flashes HOLD and the event is logged.
8. Front panel
The main page lists every machine IN SERVICE with its speed, its hottest bearing and the state of its switches.
Arrow keys move between machines. Press ENTER on a machine to see its channels.
Key
What it does
ACK
Silences the horn. The fault stays on the display
RESET
Clears a latched shutdown once the cause is gone. The motor does not restart by itself
MODE
RUN, PROGRAM, TEST. Asks for the technician code
LOG
Last 2,000 events with time and date
PRINT
Sends all settings, or the log, to a USB stick

--- page 6 of 7 ---
LW-64 Settings and Operation   48-1108 Rev F   April 2026
Page 6
9. Settings record
PRINT SETTINGS writes one line per channel, in terminal order, with every setting and the date of last change.
Keep the printout from the day of acceptance with the job file. A later printout can be laid beside it to show what
has been changed.
Column
Speed
Temperature
Switch
1
Terminal
Terminal
Terminal
2
Tag
Tag
Tag
3
Machine
Machine
Machine
4
TARGETS
USE
USE
5
NORMAL
LEAD
ALARM DELAY
6
GATE
RISE ALARM
STOP DELAY
7
CONFIRM
RISE SHUTDOWN
8
ALARM
HIGH SHUTDOWN
9
SHUTDOWN
DELAY
10
INHIBIT
11
MODE, analog input, REF MIN
10. Fault messages
Message
Meaning
OPEN RTnn
Temperature loop open
SHORT RTnn
Temperature loop below 60 ohm
NO PULSE SPnn
No pulses for three gates with the motor running and INHIBIT over
FAST SPnn
Reading over 130 percent of NORMAL
REF LOST SPnn
Analog signal under 3.6 mA
AMB FAIL
Ambient channel open or shorted
24V LOW
Sensor supply under 20 V. All relays open
CPU
Processor fault. All relays open
ES OPEN
Emergency stop string open

--- page 7 of 7 ---
LW-64 Settings and Operation   48-1108 Rev F   April 2026
Page 7
11. Specifications
Item
Value
Supply
120 Vac, 60 Hz, 90 VA
Operating temperature
Minus 20 to 140 deg F
Sensor supply
24 Vdc, 3 A total
Timebase
Crystal, 50 parts per million
Restart after loss of power
25 s to RUN. K1 to K12 stay open until RESET
Enclosure
NEMA 12, 30 x 24 x 10 in., 62 lb
Log storage
2,000 events, kept without power for ten years
12. Revisions
Rev
Date
Change
D
Nov 2023
Firmware 4.0. REF mode added
E
Feb 2025
SIMULATE added. Relays ship NOT IN SERVICE
F
Apr 2026
REF MIN added. Settings printout columns reordered. Editorial. D. Cruz
```

## PGM\_letter\_2026-10-08.pdf

[Open the file](inputs/PGM_letter_2026-10-08.pdf) · PDF, 46 KB

```
--- page 1 of 2 ---
Prairie Grain Mutual Insurance Company
Loss Control Department   Salina, Kansas
Policy PGM-40-11873   Cross Creek Farmers Cooperative, Rossville
1
October 8, 2026
Joan Lopez, Engineering Manager
Wakarusa Instrument & Controls, Inc.
Topeka, Kansas
Hazard monitoring replacement, Rossville elevator. Conditions for acceptance
Dear Ms. Lopez:
Cross Creek Farmers Cooperative has told us that your firm will replace the hazard monitoring system
at its Rossville elevator this fall. The house has 2.9 million bushels of permanent storage and five
bucket elevators. Four of them, L-1 through L-4, are inside legs. L-5 stands outside beside the annex.
The present system was a condition of coverage and the new one will be too. These are the terms on
which we will accept it.
1.   Plan. We need your written changeover and test plan in hand at least ten business days before the
first changeover. By changeover we mean moving any motor's shutdown circuit from the old
system to the new one.
2.   Protection during the work. Any machine that is running must have working shutdown protection
at all times, from one system or the other, including the stops it receives from other machines. A
machine that does not have it is to be locked out.
3.   Belt slip, all five legs. The shutdown relay must be open within 10 seconds after belt speed falls to
80 percent of normal operating speed. That is a worst-case figure, not an average. We will ask to
see how you arrived at it.
4.   Conveyor low speed. Same 80 percent, within 30 seconds.
5.   Bearings. Alarm at 50 deg F above outdoor air temperature. Shutdown at 80 deg F above outdoor
air temperature, or at 175 deg F, whichever comes first. The displayed temperature must be within
5 deg F of the true temperature at the sensor.
6.   Belt alignment. Alarm at once. Shutdown if the fault lasts 5 seconds. Plug switches the same.
7.   False shutdowns. A system that stops good machines gets bypassed. Settings must hold through a
normal speed drop of 3 percent under heavy load. Two unexplained shutdowns on one machine in
the first 30 days will reopen our acceptance of it.
8.   Records. One signed sheet per equipment group, showing for every point the expected value, the
value found, the value left and the initials of the person who tested it. Limits are to be on the sheet
before the test, not filled in afterward.
9.   Witness. I will witness the low-speed shutdown test on L-3 and on one of the two receiving legs, on
the equipment as finally left. I can be in Rossville on November 12, 18 and 19, from 9:00 am to
4:00 pm. I have no other days before the deadline below.

--- page 2 of 2 ---
Policy PGM-40-11873   Cross Creek Farmers Cooperative, Rossville
2
10.   Deadline. Every machine is to be tested and signed off by the close of business on Friday,
November 20, 2026, or locked out from that time until it is. The endorsement on the December 1
renewal depends on it.
If you need to depart from any of these, tell us in the plan and give your reason. We would sooner settle
it on paper than in the boot pit.
Sincerely,
Carol Zhou
Senior Loss Control Representative
czhou@prairiegrainmutual.com
cc: Beverly Kennedy, Safety Director, Cross Creek Farmers Cooperative
Douglas Vasquez, Location Manager, Rossville
```

## crew\_dates\_Williams.eml

[Open the file](inputs/crew_dates_Williams.eml) · email, 1 KB

```
From: Marilyn Williams <mwilliams@wakarusainstrument.com>
To: Joan Lopez <jlopez@wakarusainstrument.com>
Cc: Matthew Torres <mtorres@wakarusainstrument.com>
Date: Mon, 12 Oct 2026 16:18:40 -0500
Subject: CC-310 crew and electrician dates

Joan,

What I have on the board for Cross Creek:

Crew. One crew for this job, Matthew and Jordan Alvarez. They are open Oct 26 through Nov 6 and Nov 12 through Nov 24, and they can do Sunday the 8th. They are in Salina Nov 9, 10 and 11 for the flour mill startup and that one can't move. No second crew until December.

Electrician. Joshua Dubois (Dubois Electric) is holding Nov 5, 8, 12, 16, 18, 19, 20 and 24 for us. He is on a school job the last week of October and Nov 2 and 3 and can't get loose. Matthew says he only has to have Joshua when somebody is in a starter or the drive cabinet.

Parts. Everything on the packing list is in the cage. What is on the shelf is what we have, I would not count on anything else turning up in time.

Matthew wants no more than a twelve-hour day on site, and ten hours off between days.

Two of the beds at the motel in St. Marys fell through but that is my problem, not yours.

Marilyn
```

## field\_log\_Torres.txt

[Open the file](inputs/field_log_Torres.txt) · text, 3 KB

```
CC-310  CROSS CREEK / ROSSVILLE   FIELD LOG   M. TORRES
typed up from the notebook 9/28

8/17 Mon   Site walk w/ D. Vasquez and B. Kennedy. Contractor orientation, all three of us.
           Old panel is in the MCC building on the east wall. LW-64 goes beside it, good
           clearance. MCC building is its own block building, pressurized, no grain in it.

8/18 Tue   Set the LW-64 enclosure. Conduit to tray. Traced the old panel.
           Old panel: one relay per motor, contact in series with that motor's starter coil.
           It sees one speed pickup per machine and the alignment switches. No bearing temps.
           Its relays are tied together inside the old panel same as our C&E. A C-3 fault
           drops C-3, L-1, C-1, L-2, C-2. All its pickups are separate from ours, we don't
           have to pull any of them to hang new sensors.

8/19 Wed   L-1 and C-1. Boot basement. Bolt heads on the L-1 boot hub make 4 good targets.
           Speeds taken loaded.

8/20 Thu   L-2 and C-2. Boot shaft on L-2 is smooth, nothing to look at, so I clamped a
           flag on it and the LW-64 prox picks it up fine on the bench supply. Old panel's
           pickup is on the far end of the same shaft with its own toothed wheel.
           Hot. 101 at the head floor by 2 pm.

8/26 Wed   Pulled HR-01 and HR-02. 

8/27 Thu   C-3. Alignment switches at both ends. Long walk. JB-4 is at the far east end.

9/2  Wed   L-3 and C-5. L-3 is the one on a drive, it is in the MCC building next to our
           panel. They were turning old-crop beans. Keypad said 48.0 the whole time I was
           there. Drive has a spare 4-20 output, AO1, 20 mA at 60 Hz. Ships set to follow output
           frequency, menu will also let it send the speed command. Nothing wired to it.
           There is a spare shielded pair in the tray between the drive and the LW-64.

9/3  Thu   HR-03, HR-04, HR-05. Short a connector, got it from Dubois.

9/9-9/11   Not on site. Seneca job.

9/16 Wed   L-4 and C-6. Dryer had just started up for the season. Boot is down in the dryer
           pit and it is tight, guard on one side and a drain line on the other. Went up to
           the head floor instead and put SE-401 on the head shaft next to the old panel's
           pickup, looking at the same 4 coupling bolts. Clean signal. Whip to JB-2.
           Bearing sensors and alignment switches at both ends like the others.

9/17 Thu   HR-06. Boot shaft on L-4 is open at the off side if anybody ever wants it,
           about 5 in. of shaft past the bearing.

9/23 Wed   L-5 and C-4. L-5 stands outside by the annex, boot is at grade. Shaft has a
           keyway collar with two flags on it already, 180 apart. Used those.

9/24 Thu   Meggered HR-01 to HR-05. All good.

9/25 Fri   HR-07, HR-08, meggered 06 to 08. Outdoor air sensor on the north wall of the MCC
           building. Cleaned up. LW-64 powered from the bench supply, factory settings, no
           faults, nothing landed. Old panel still has the house.
```

## outage\_dates\_Vasquez.eml

[Open the file](inputs/outage_dates_Vasquez.eml) · email, 3 KB

```
From: Douglas Vasquez <dvasquez@crosscreekcoop.com>
To: Joan Lopez <jlopez@wakarusainstrument.com>
Cc: Beverly Kennedy <bkennedy@crosscreekcoop.com>
Date: Fri, 09 Oct 2026 06:52:14 -0500
Subject: RE: Dates for the monitor changeover

Joan,

Here is what I can give you. These are the hours your people can have the equipment locked out, gate to gate. If it is not on the list, plan on it running.

Fri Oct 30    8:00 am - 1:00 pm    L-4 and C-6. Dryer is down for screen cleaning.
Tue Nov 3     6:00 am - 6:00 pm    One pit side (L-1 and C-1, or L-2 and C-2). Not both.
Thu Nov 5     6:00 am - 4:00 pm    One pit side. Not both.
Sun Nov 8     7:00 am - 5:00 pm    House is closed. Both pit sides, C-3, L-3 and C-5. Dryer still running, annex still running.
Tue Nov 10    8:00 am - 1:00 pm    L-4 and C-6, screen cleaning again.
Thu Nov 12    6:00 am - 6:00 pm    One pit side, or L-5 and C-4. Your pick, not two.
Mon Nov 16    6:00 am - 6:00 pm    Anything except L-3 and C-5. We are staging for the train.
Wed Nov 18    9:00 am - 6:00 pm    Anything except L-3 and C-5. They are cleaning up behind the train.
Thu Nov 19    6:00 am - 6:00 pm    Anything.
Fri Nov 20    7:00 am - 11:00 am   Whole house idle, for your all-stop test.
Tue Nov 24    6:00 am - 6:00 pm    Anything.

How we are set:

Pits. We take corn, beans and milo six days a week, dark to dark, through Saturday Nov 14. I have to have one pit open every one of those days. After the 14th it drops to ten or fifteen trucks a day and I could get along with one pit, but nothing from either pit gets to a bin without C-3.

Dryer. L-4 runs day and night through the 14th. After that it is daytime only, but with the late milo I expect to need it right up to Christmas.

Annex. Two of our bigger growers are hauling straight to the annex pit through Sunday the 8th, which is why I can't give you L-5 that day. It should be all but full by the 11th. I will leave room at the top and hold off sealing until the 13th in case you take the 12th. Once it is sealed and fumigated we don't touch it until February.

Trains. 110 cars of corn placed Tuesday Nov 17 at 5:00 am, fifteen hours free time. The next one is the week of Nov 30. L-3 and C-5 are the only way to load one.

L-3 runs at 60 on the keypad for corn and milo and 48 for beans so we don't split them. The bins that feed it change from day to day, so it can be either one in the same shift.

When you need grain for a loaded run we can circulate some corn through whatever you are working on, in the same window.

Don't plan on anything before 6 am or after 8 pm. There is one man here at night.

Douglas Vasquez
Location Manager, Rossville
Cross Creek Farmers Cooperative
```
