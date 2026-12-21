# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DF-210\_diffusion\_process\_spec\_revM.docx

[Open the file](inputs/DF-210_diffusion_process_spec_revM.docx) · Word document, 40 KB

#### DF-210 Diffusion process specification

Rev M, effective 2 Mar 2026. Owner: Arjun Lopez, Process Engineering. Released by Mary Yang, Document Control. Covers tubes T1 to T6 and benches WB1 to WB3, 100 mm wafers.

| Rev | Date        | Change                                                              |
|-----|-------------|---------------------------------------------------------------------|
| K   | 11 Aug 2025 | T5 moved to R-52. R-50 withdrawn.                                   |
| L   | 17 Nov 2025 | Queue time from clean to push cut from 4 h to 2 h.                  |
| M   | 2 Mar 2026  | Run time build updated for new controllers. D/W ambient code added. |

##### 1. Attendance

1.1 A technician must be on shift when a load is pushed, when it is pulled, and for as long as steam, POCl3 or forming gas is on.

1.2 Dry O2 and N2 soaks, ramp-downs and setpoint changes may finish with nobody on shift. The tube parks at 800 °C in N2 with the load inside until a technician pulls it. Parked time at 800 °C does not count as process time.

1.3 Product is not left in a tube over a day the site is closed.

1.4 Two technicians per shift cover all six tubes and three benches. Shift hours are on the site calendar.

##### 2. Run time build

All tubes load and unload at 800 °C. Elapsed time for a run on T1 to T5 is the sum of:

| Segment               | Time      |
|-----------------------|-----------|
| Push                  | 15 min    |
| Ramp up from 800 °C   | 10 °C/min |
| Stabilize at setpoint | 10 min    |
| Soak                  | As set    |
| Ramp down to 800 °C   | 4 °C/min  |
| Pull                  | 15 min    |

2.1 Turnaround from the end of one pull to the next push on the same tube is 30 min.

2.2 A setpoint change of more than 20 °C needs a 90 min reprofile with the tube empty. It can start as soon as the load is out and includes the turnaround.

2.3 T6 runs to a fixed 90 min cycle, push to pull.

2.4 Reading monitors takes 30 min after pull, during shift hours. It can overlap the turnaround. A lot is released when its last op has been read and is in window.

##### 3. Cleans

| Code | Bench | Content                                                                                           | Time   |
|------|-------|---------------------------------------------------------------------------------------------------|--------|
| C1   | WB1   | SC-1, 10:1 HF dip to dewet, SC-2, rinse, spin dry. The dip takes 150 Å of thermal oxide per pass. | 75 min |
| C2   | WB1   | SC-1, SC-2, rinse, spin dry. No HF. Oxide loss under 5 Å.                                         | 75 min |
| C3   | WB3   | Warm solvent, IPA, DI rinse, spin dry.                                                            | 45 min |
| W-07 | WB2   | PSG deglaze, 10:1 HF to dewet, rinse, spin dry. Back to bare Si.                                  | 45 min |

3.1 Every load gets a clean before every furnace push. Diffusion picks the clean and enters it on the traveler.

3.2 Push within 2 h of the end of the clean. If the 2 h runs out, repeat the clean.

3.3 WB1 takes one load at a time, up to 50 wafers. Lots on the same clean may share a load.

##### 4. Ambient codes and tube choice

| Code          | Meaning                                                    |
|---------------|------------------------------------------------------------|
| D             | Dry O2                                                     |
| W             | Steam (pyrogenic)                                          |
| D/W           | Either. Product is qualified on both. No deviation needed. |
| N2, FG, POCl3 | As written                                                 |

4.1 The tube printed on the route is the usual tube for the operation.

4.2 Running a D or W operation in the other ambient, going past a temperature limit, or releasing outside a window needs a deviation signed by Process Engineering and the customer. Allow three working days.

##### 5. Loads

5.1 Capacity is 50 product wafers per run on every tube, plus dummies and monitors.

5.2 Lots may share a run. One soak applies to the whole tube, and each lot is read and dispositioned against its own window.

5.3 A lot is not split between furnace runs.

5.4 Every furnace run carries monitors at source, center and load. Diffusion picks the monitors and lists them on the run plan. Stock is on the tube status workbook.

##### 6. Tube condition

6.1 T1: a DCE clean (R-12) is good for 7 calendar days. R-12 takes 4 h in total, runs at 1100 °C and leaves the tube profiled at 1100 °C.

6.2 T2: after any torch, injector or liner change, run R-22 before product. R-22 is 1100 °C, 45 min steam, monitors only, with the run time build in section 2. Read it before the first product push.

6.3 T3: source bubbler at 20.0 ± 0.2 °C. Log the level every shift.

##### 7. Recipes

| Recipe | Tube | Use                                                  | Setpoint              | Soak                 |
|--------|------|------------------------------------------------------|-----------------------|----------------------|
| R-11   | T1   | Dry oxidation                                        | 1000, 1050 or 1100 °C | Set by diffusion     |
| R-12   | T1   | DCE tube clean                                       | 1100 °C               | Fixed, 4 h total     |
| R-21   | T2   | Steam oxidation                                      | 1000, 1050 or 1100 °C | Set by diffusion     |
| R-22   | T2   | Requalification                                      | 1100 °C               | 45 min               |
| R-31   | T3   | POCl3 deposition. Load straight from C1, back dewet. | DF-211 Table 1        | DF-211 Table 1       |
| R-42   | T4   | Phosphorus drive and reox, dry O2/N2                 | 1000 °C               | 45 min               |
| R-52   | T5   | Boron drive and anneal, N2                           | 950 to 1100 °C        | Set by diffusion     |
| R-61   | T6   | Aluminum contact alloy, forming gas                  | 425 °C                | 20 min, 90 min cycle |

Charts and formulas are in DF-211. Tube fits are in the tube status workbook.

##### 8. Holds

8.1 A run that aborts is logged with the soak completed. Process Engineering dispositions the lot and reopens the operation.

8.2 Any lot that reads outside its window goes on hold and the shift lead calls Process Engineering.

## DF-211\_process\_charts\_revH.pdf

[Open the file](inputs/DF-211_process_charts_revH.pdf) · PDF, 534 KB

```
--- page 1 of 4 ---
DF-211 rev H. Uncontrolled when printed.
Page 1
DF-211 Process charts and formulas, diffusion
Rev H, effective 20 Apr 2026. Owner: A. Lopez, Process Engineering. Released by M. Yang, Document Control.
1. Oxidation
x² + A·x = B·(t + τ) x in µm, t in hours, B in µm²/h, A in µm.
A, B and τ come from the tube qualification fits and are kept with the tube records (tube status workbook, sheet "Qual fits"). Charts 1 and
2 are drawn from the same fits. They replace the rev G charts.
Time is the soak at setpoint in the main ambient. The short dry steps each side of the wet step in R-21 are already in the T2 fit.
2. Boron drive
xj = 2·√( D·t · ln( Q / (CB·√(π·D·t)) ) ) D = D0·exp(-Ea/kT)
D0 = 0.76 cm²/s, Ea = 3.46 eV, k = 8.617E-5 eV/K, T in kelvin (°C + 273.15), t in seconds, lengths in cm. Q is implant dose, CB is
substrate doping.
D0 and Ea are effective values fitted to spreading-resistance depths on finished AP and UV lots. They are for soak time only and
hold in N2, dry O2 and steam. Ramps, implant range and silicon consumed by oxide are already in the fit, so do not add them
again.
Setpoint, °C
950
1000
1050
1100
D, cm²/s
4.21e-15
1.53e-14
5.03e-14
1.52e-13
3. Phosphorus deposition
R-31 is qualified only at the setpoints and source times in Table 1. Do not interpolate between them. Sheet resistance is read on a p-type
monitor after W-07 deglaze.
Table 1. R-31 sheet resistance, Ω/sq
Setpoint
20 min
30 min
45 min
60 min
900 °C
35.8
29.2
23.9
20.7
925 °C
25.7
21.0
17.1
14.8
950 °C
20.6
16.8
13.7
11.9
975 °C
16.8
13.7
11.2
9.7
Table 2. Minimum oxide mask at source-on, Å (house margin included)
Dopant, setpoint
20 min
30 min
45 min
60 min
P, 900 °C
920
1,130
1,390
1,600
P, 925 °C
1,090
1,330
1,630
1,880
P, 950 °C
1,440
1,770
2,170
2,500
P, 975 °C
1,910
2,330
2,860
3,300
B, 900 °C
130
160
190
220
B, 925 °C
150
190
230
260
B, 950 °C
200
250
300
350
B, 975 °C
270
330
400
460

--- page 2 of 4 ---
DF-211 rev H. Uncontrolled when printed.
Page 2

--- page 3 of 4 ---
DF-211 rev H. Uncontrolled when printed.
Page 3

--- page 4 of 4 ---
DF-211 rev H. Uncontrolled when printed.
Page 4
```

## DF-214\_run\_plan\_form.xlsx

[Open the file](inputs/DF-214_run_plan_form.xlsx) · Excel workbook, 10 KB

**Sheet: Setup**

| DF-214 rev D  Diffusion run plan: setup by lot and op      Work week:            Prepared by: |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WO | Lot | Wafers | Op | Operation | Clean | Tube / bench | Recipe | Setpoint, °C | Soak, min | Expected reading | Window | Shares run with | Monitors | Basis / notes |

**Sheet: Schedule**

| DF-214 rev D  Diffusion run plan: schedule by tube and bench |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Tube / bench | Run | Date | Push / start | Steam or source off | Pull / end | Read done | WO(s) | Activity | Notes |

**Sheet: Release**

| DF-214 rev D  Diffusion run plan: release and ship |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| WO | Customer | Release needed by | Planned release | Ship date | Planned ship | Makes date (Y/N) | Notes |

## Memorial\_Day\_hours.eml

[Open the file](inputs/Memorial_Day_hours.eml) · email, 1 KB

```
From: Amber Guerrero <aguerrero@carrollcanyondetectors.com>
To: Shirley Reynolds <sreynolds@carrollcanyondetectors.com>, Sophia Hernandez <shernandez@carrollcanyondetectors.com>, Yolanda Riley <yriley@carrollcanyondetectors.com>, Layla Herrera <lherrera@carrollcanyondetectors.com>
Cc: Barbara Young <byoung@carrollcanyondetectors.com>
Date: Tue, 12 May 2026 09:15:00 -0700
Subject: Hours, week of 18 May and Memorial Day

All,

Diffusion and wet bench hours:

  Mon 18 to Thu 21 May   06:00 to 22:00, two shifts
  Fri 22 May             06:00 to 12:00, everything pulled, read and parked by noon
  Sat 23 to Mon 25 May   closed
  Tue 26 to Fri 29 May   06:00 to 22:00, two shifts

Back end works its normal single day shift. Friday 22 May counts as a full working day for back end because they are swapping hours. They are closed Monday too.

No overtime or weekend cover has been approved for either week.

Amber Guerrero
Site Operations
```

## RE\_Ardent\_WO-26-0426.eml

[Open the file](inputs/RE_Ardent_WO-26-0426.eml) · email, 2 KB

```
From: Barbara Young <byoung@carrollcanyondetectors.com>
To: Gabriel Long <glong@carrollcanyondetectors.com>, Shirley Reynolds <sreynolds@carrollcanyondetectors.com>
Cc: Yolanda Riley <yriley@carrollcanyondetectors.com>
Date: Fri, 15 May 2026 10:42:00 -0700
Subject: RE: Ardent WO-26-0426 has to ship Tue 26 May

Gabriel, thank you. If T4 can do it Monday, let's do that.

Shirley, if T4 is a no, then I need this lot first on T2 the minute it is back. I told Ardent it ships Tuesday the 26th and they have the priority 1 paperwork.

Barbara Young
Customer Programs

> From: Gabriel Long
> Sent: Friday, May 15, 2026 6:20 AM
> To: Barbara Young; Shirley Reynolds
> Subject: RE: Ardent WO-26-0426 has to ship Tue 26 May
>
> T4 has the steam bubbler on it and we used it for a reox in March. Right now it
> has nothing until the phosphorus lots come out of T3. I can put Ardent in there
> Monday morning if somebody says yes.
>
> Gabe
> Swing shift lead, diffusion
>
> > From: Barbara Young
> > Sent: Thursday, May 14, 2026 4:55 PM
> > To: Shirley Reynolds
> > Cc: Gabriel Long; Yolanda Riley
> > Subject: Ardent WO-26-0426 has to ship Tue 26 May
> >
> > Shirley,
> >
> > Ardent has the beamline vault booked for Wednesday 27 May. The parts go out
> > overnight on Tuesday 26 May. If we miss that, their next access is 15 June and
> > they lose the summer run. Anything that ships after Tuesday might as well
> > ship on 12 June.
> >
> > I hear T2 is down most of next week. What can you do?
> >
> > Barbara
```

## T2\_torch\_and\_liner\_change.eml

[Open the file](inputs/T2_torch_and_liner_change.eml) · email, 1 KB

```
From: Layla Herrera <lherrera@carrollcanyondetectors.com>
To: Shirley Reynolds <sreynolds@carrollcanyondetectors.com>
Cc: Arjun Lopez <alopez@carrollcanyondetectors.com>, Gabriel Long <glong@carrollcanyondetectors.com>
Date: Thu, 14 May 2026 15:08:00 -0700
Subject: T2 torch and liner change

Shirley,

T2 comes off at 14:00 Friday for the new torch and liner. The old torch tip is devitrified and the liner has hit its hours.

Plan:
  Mon 18 May   cool, pull liner, clean end caps
  Tue 19 May   fit liner and torch
  Wed 20 May   leak check, H2/O2 interlock test, ramp to 1100
  Thu 21 May   hand back to production at 09:00, tube empty at 800, profiled for 1100

Thursday 09:00 is my best estimate. If the leak check fails once, it moves by a few hours. If the liner does not seat, it moves by more.

The R-22 run is yours after hand-back. I have not touched any of the other tubes. T6 gets its thermocouple check Wednesday.

Layla Herrera
Equipment Maintenance
```

## WW21\_work\_orders.pdf

[Open the file](inputs/WW21_work_orders.pdf) · PDF, 61 KB

```
--- page 1 of 11 ---
Carroll Canyon Detectors, Inc.  Sorrento Valley, San Diego
WW21 diffusion packet, sheet 1 of 11
Carroll Canyon Detectors, Inc.
WORK ORDER / TRAVELER
WO-26-0377
Issued 27 Apr 2026
Lot
D2610-04
Product
PD-036 photodiode, 3.6 mm
Customer
Kestrel Dosimetry
Customer PO
KD-88214
Wafers
22 (25 started; 3 scrapped op 30, 85)
Drawing
DWG 036-11 rev F
Material
100 mm, n-type float zone, <100>, 3-6 kΩ·cm, 380 µm, DSP
Priority code
3
Ship date
Thu 21 May 2026
Process spec
DF-210
ROUTE (ops closed before those shown are on the lot history)
Op
Operation
Tube /
area
Recipe
Amb.
Specification
Status
80
Al front metal, 1.0 µm
sputtered
MET
M-04
-
10,000 ± 800 Å
DONE 05/13 9,870
Å
85
Metal etch, strip, inspect
PHO
P-22
-
No bridging
DONE 05/14
90
Pre-furnace clean
C1/C2/C3
(diffusion to
enter)
-
-
OPEN
95
Contact alloy
T6
R-61
FG
Fixed recipe, 425 °C 20 min.
Contact R < 5 Ω on test strip
OPEN
100
Release to back end
-
-
-
-
OPEN
NOTES
- Front metal is aluminum, no barrier. Back metal goes on after alloy.
- Test strip wafer is slot 25.
Op
Run no.
Tube
In (date/time)
Out (date/time)
Reading
Tech
Ambient codes: see DF-210 section 4. Form PL-030 rev J. Traveler stays with the lot.

--- page 2 of 11 ---
Carroll Canyon Detectors, Inc.  Sorrento Valley, San Diego
WW21 diffusion packet, sheet 2 of 11
Carroll Canyon Detectors, Inc.
WORK ORDER / TRAVELER
WO-26-0398
Issued 13 May 2026
Lot
D2613-05
Product
AP-075 alpha detector, 7.5 cm²
Customer
Rincon Air Monitoring
Customer PO
4500031877
Wafers
24
Drawing
DWG 075-03 rev C
Material
100 mm, n-type float zone, <100>, 3-6 kΩ·cm, 380 µm, DSP
Priority code
2
Ship date
Fri 29 May 2026
Process spec
DF-210
ROUTE (ops closed before those shown are on the lot history)
Op
Operation
Tube /
area
Recipe
Amb.
Specification
Status
20
Open windows front and back,
strip resist
PHO
P-10
-
Bare Si front
DONE 05/11
30
Boron implant, front, 60 keV
(outside)
-
-
5.0E14 cm-2
DONE 05/13
35
Pre-furnace clean
C1/C2/C3
(diffusion to
enter)
-
-
OPEN
40
Drive / anneal
T5
R-52
N2
1050 °C. Time: diffusion to enter
OPEN
45
Pre-furnace clean
C1/C2/C3
(diffusion to
enter)
-
-
OPEN
50
Passivation oxide
T2
R-21
W
3,000 ± 150 Å. 1000 °C only. Time:
diffusion to enter
OPEN
60
Release to back end
-
-
-
Junction depth at release 1.20 ±
0.08 µm
OPEN
NOTES
- Substrate doping by C-V: 1.1E12 cm-3.
- Junction depth is checked by spreading resistance on slot 24 after op 50. Shallow lots lose alpha window; deep lots lose resolution. No rework
either way.
Op
Run no.
Tube
In (date/time)
Out (date/time)
Reading
Tech
Ambient codes: see DF-210 section 4. Form PL-030 rev J. Traveler stays with the lot.

--- page 3 of 11 ---
Carroll Canyon Detectors, Inc.  Sorrento Valley, San Diego
WW21 diffusion packet, sheet 3 of 11
Carroll Canyon Detectors, Inc.
WORK ORDER / TRAVELER
WO-26-0401
Issued 4 May 2026
Lot
D2614-07
Product
SP-225 beta spectrometer diode
Customer
Palomar Radiometric
Customer PO
PR-26-0119
Wafers
25
Drawing
DWG 225-02 rev B
Material
100 mm, n-type float zone, <111>, 4-8 kΩ·cm, 400 µm, DSP
Priority code
2
Ship date
Tue 26 May 2026
Process spec
DF-210
ROUTE (ops closed before those shown are on the lot history)
Op
Operation
Tube /
area
Recipe
Amb.
Specification
Status
20
Field oxide
T2
R-21
W
6,400 ± 350 Å
DONE 05/05 6,430
Å
30
Strip back oxide, front
protected
PHO
P-31
-
Bare Si back
DONE 05/13
35
Pre-furnace clean
C1/C2/C3
(diffusion to
enter)
-
-
OPEN
40
Back n+ deposition
T3
R-31
POCl3
11.5 ± 1.5 Ω/sq. Setpoint and time:
diffusion to enter
OPEN
45
PSG deglaze
WB2
W-07
-
Dewet, back
OPEN
50
Pre-furnace clean
C1/C2/C3
(diffusion to
enter)
-
-
OPEN
55
n+ drive / reox
T4
R-42
D
Fixed recipe
OPEN
60
Release to back end
-
-
-
-
OPEN
NOTES
- Front oxide masks the front during op 40.
Op
Run no.
Tube
In (date/time)
Out (date/time)
Reading
Tech
Ambient codes: see DF-210 section 4. Form PL-030 rev J. Traveler stays with the lot.

--- page 4 of 11 ---
Carroll Canyon Detectors, Inc.  Sorrento Valley, San Diego
WW21 diffusion packet, sheet 4 of 11
Carroll Canyon Detectors, Inc.
WORK ORDER / TRAVELER
WO-26-0403
Issued 30 Apr 2026
Lot
D2614-02
Product
QD-118 quadrant diode
Customer
Sable Point Optics
Customer PO
SPO-7731
Wafers
12
Drawing
DWG 118-06 rev D
Material
100 mm, n-type float zone, <100>, 3-6 kΩ·cm, 380 µm, DSP
Priority code
3
Ship date
Fri 29 May 2026
Process spec
DF-210
ROUTE (ops closed before those shown are on the lot history)
Op
Operation
Tube /
area
Recipe
Amb.
Specification
Status
10
Pad oxide
T1
R-11
D
1,300 ± 60 Å
DONE 05/06 1,310
Å
20
Alignment mark implant, strip
resist
(outside)
-
-
-
DONE 05/13
25
Pre-furnace clean
C1/C2/C3
(diffusion to
enter)
-
-
OPEN
30
Field oxide, over pad
T2
R-21
W
6,500 ± 300 Å total. Setpoint and
time: diffusion to enter
OPEN
40
Release to back end
-
-
-
-
OPEN
NOTES
- Pad oxide stays on. Oxide call is total thickness.
- Half lot. 12 wafers is the whole PO.
Op
Run no.
Tube
In (date/time)
Out (date/time)
Reading
Tech
Ambient codes: see DF-210 section 4. Form PL-030 rev J. Traveler stays with the lot.

--- page 5 of 11 ---
Carroll Canyon Detectors, Inc.  Sorrento Valley, San Diego
WW21 diffusion packet, sheet 5 of 11
Carroll Canyon Detectors, Inc.
WORK ORDER / TRAVELER
WO-26-0405
Issued 8 May 2026
Lot
D2615-03
Product
XP-430 X-ray PIN
Customer
Corriente Security Imaging
Customer PO
CSI-20611
Wafers
24
Drawing
DWG 430-09 rev A
Material
100 mm, n-type float zone, <111>, 4-8 kΩ·cm, 400 µm, DSP
Priority code
2
Ship date
Wed 27 May 2026
Process spec
DF-210
ROUTE (ops closed before those shown are on the lot history)
Op
Operation
Tube /
area
Recipe
Amb.
Specification
Status
20
Mask oxide
T1
R-11
D
2,400 ± 100 Å
DONE 05/01 2,390
Å
30
Strip back oxide, front
protected
PHO
P-31
-
Bare Si back
DONE 05/07
Front 2,180 Å
after strip
35
Pre-furnace clean
C1/C2/C3
(diffusion to
enter)
-
-
OPEN
40
Back n+ deposition
T3
R-31
POCl3
16.5 ± 2.0 Ω/sq. Setpoint and time:
diffusion to enter
OPEN
45
PSG deglaze
WB2
W-07
-
Dewet, back
OPEN
50
Pre-furnace clean
C1/C2/C3
(diffusion to
enter)
-
-
OPEN
55
n+ drive / reox
T4
R-42
D
Fixed recipe
OPEN
60
Release to back end
-
-
-
-
OPEN
NOTES
- Front oxide masks the front during op 40. Front must stay n- (guard ring leakage).
Op
Run no.
Tube
In (date/time)
Out (date/time)
Reading
Tech
Ambient codes: see DF-210 section 4. Form PL-030 rev J. Traveler stays with the lot.

--- page 6 of 11 ---
Carroll Canyon Detectors, Inc.  Sorrento Valley, San Diego
WW21 diffusion packet, sheet 6 of 11
Carroll Canyon Detectors, Inc.
WORK ORDER / TRAVELER
WO-26-0409
Issued 11 May 2026
Lot
D2616-01
Product
UV-021 UV photodiode
Customer
Vantage UV Metrology
Customer PO
VUV-5502
Wafers
18
Drawing
DWG 021-04 rev G
Material
100 mm, n-type float zone, <100>, 3-6 kΩ·cm, 380 µm, DSP
Priority code
2
Ship date
Fri 22 May 2026
Process spec
DF-210
ROUTE (ops closed before those shown are on the lot history)
Op
Operation
Tube /
area
Recipe
Amb.
Specification
Status
50
p+ window anneal
T5
R-52
N2
-
DONE 05/12
60
Open AR window to bare Si
PHO
P-14
-
Dewet
DONE 05/15
65
Pre-furnace clean
C1/C2/C3
(diffusion to
enter)
-
-
OPEN
70
AR oxide
T1
R-11
D
1,050 ± 50 Å. 1000 °C only. Time:
diffusion to enter
OPEN
80
Release to back end
-
-
-
-
OPEN
NOTES
- AR oxide sets the 254 nm response. Dry only.
Op
Run no.
Tube
In (date/time)
Out (date/time)
Reading
Tech
Ambient codes: see DF-210 section 4. Form PL-030 rev J. Traveler stays with the lot.

--- page 7 of 11 ---
Carroll Canyon Detectors, Inc.  Sorrento Valley, San Diego
WW21 diffusion packet, sheet 7 of 11
Carroll Canyon Detectors, Inc.
WORK ORDER / TRAVELER
WO-26-0412
Issued 12 May 2026
Lot
D2617-03
Product
SP-210 beta spectrometer diode
Customer
Kestrel Dosimetry
Customer PO
KD-88240
Wafers
25
Drawing
DWG 210-01 rev E
Material
100 mm, n-type float zone, <100>, 3-6 kΩ·cm, 380 µm, DSP
Priority code
2
Ship date
Wed 27 May 2026
Process spec
DF-210
ROUTE (ops closed before those shown are on the lot history)
Op
Operation
Tube /
area
Recipe
Amb.
Specification
Status
10
Incoming inspect, laser scribe
INC
I-01
-
-
DONE 05/14
15
Pre-furnace clean
C1/C2/C3
(diffusion to
enter)
-
-
OPEN
20
Field oxide
T2
R-21
W
6,700 ± 250 Å. Setpoint and time:
diffusion to enter
OPEN
30
Release to back end
-
-
-
-
OPEN
NOTES
- Starts bare.
Op
Run no.
Tube
In (date/time)
Out (date/time)
Reading
Tech
Ambient codes: see DF-210 section 4. Form PL-030 rev J. Traveler stays with the lot.

--- page 8 of 11 ---
Carroll Canyon Detectors, Inc.  Sorrento Valley, San Diego
WW21 diffusion packet, sheet 8 of 11
Carroll Canyon Detectors, Inc.
WORK ORDER / TRAVELER
WO-26-0415
Issued 12 May 2026
Lot
D2617-06
Product
XP-440 X-ray PIN
Customer
Lindmark X-Ray Systems
Customer PO
LXS-0093-2
Wafers
24
Drawing
DWG 440-02 rev B
Material
100 mm, n-type float zone, <111>, 4-8 kΩ·cm, 400 µm, DSP
Priority code
2
Ship date
Thu 28 May 2026
Process spec
DF-210
ROUTE (ops closed before those shown are on the lot history)
Op
Operation
Tube /
area
Recipe
Amb.
Specification
Status
10
Incoming inspect, laser scribe
INC
I-01
-
-
DONE 05/14
15
Pre-furnace clean
C1/C2/C3
(diffusion to
enter)
-
-
OPEN
20
Field oxide
T2
R-21
W
6,800 ± 300 Å. Setpoint and time:
diffusion to enter
OPEN
30
Release to back end
-
-
-
-
OPEN
NOTES
- Starts bare.
Op
Run no.
Tube
In (date/time)
Out (date/time)
Reading
Tech
Ambient codes: see DF-210 section 4. Form PL-030 rev J. Traveler stays with the lot.

--- page 9 of 11 ---
Carroll Canyon Detectors, Inc.  Sorrento Valley, San Diego
WW21 diffusion packet, sheet 9 of 11
Carroll Canyon Detectors, Inc.
WORK ORDER / TRAVELER
WO-26-0419
Issued 13 May 2026
Lot
D2618-02
Product
PD-050 photodiode, 5.0 mm
Customer
Harborlight Medical Imaging
Customer PO
HMI-114902
Wafers
36
Drawing
DWG 050-08 rev H
Material
100 mm, n-type float zone, <100>, 3-6 kΩ·cm, 380 µm, DSP
Priority code
2
Ship date
Thu 28 May 2026
Process spec
DF-210
ROUTE (ops closed before those shown are on the lot history)
Op
Operation
Tube /
area
Recipe
Amb.
Specification
Status
10
Incoming inspect, laser scribe
INC
I-01
-
-
DONE 05/15
15
Pre-furnace clean
C1/C2/C3
(diffusion to
enter)
-
-
OPEN
20
Field oxide
T2
R-21
W
6,000 ± 250 Å. Setpoint and time:
diffusion to enter
OPEN
30
Release to back end
-
-
-
-
OPEN
NOTES
- Starts bare. One and a half boats. Keep the lot together through furnace (customer lot traceability).
Op
Run no.
Tube
In (date/time)
Out (date/time)
Reading
Tech
Ambient codes: see DF-210 section 4. Form PL-030 rev J. Traveler stays with the lot.

--- page 10 of 11 ---
Carroll Canyon Detectors, Inc.  Sorrento Valley, San Diego
WW21 diffusion packet, sheet 10 of 11
Carroll Canyon Detectors, Inc.
WORK ORDER / TRAVELER
WO-26-0421
Issued 13 May 2026
Lot
D2618-05
Product
PD-050S photodiode, thick field
Customer
STOCK
Customer PO
MRP auto-release
Wafers
25
Drawing
DWG 050-12 rev B
Material
100 mm, n-type float zone, <100>, 3-6 kΩ·cm, 380 µm, DSP
Priority code
1
Ship date
Fri 29 May 2026 (to stores)
Process spec
DF-210
ROUTE (ops closed before those shown are on the lot history)
Op
Operation
Tube /
area
Recipe
Amb.
Specification
Status
10
Incoming inspect, laser scribe
INC
I-01
-
-
DONE 05/15
15
Pre-furnace clean
C1/C2/C3
(diffusion to
enter)
-
-
OPEN
20
Field oxide
T2
R-21
W
10,000 ± 500 Å. Setpoint and time:
diffusion to enter
OPEN
30
Release to back end
-
-
-
-
OPEN
NOTES
- Starts bare.
Op
Run no.
Tube
In (date/time)
Out (date/time)
Reading
Tech
Ambient codes: see DF-210 section 4. Form PL-030 rev J. Traveler stays with the lot.

--- page 11 of 11 ---
Carroll Canyon Detectors, Inc.  Sorrento Valley, San Diego
WW21 diffusion packet, sheet 11 of 11
Carroll Canyon Detectors, Inc.
WORK ORDER / TRAVELER
WO-26-0426
Issued 14 May 2026
Lot
D2619-01
Product
XP-512 pad detector, 12 channel
Customer
Ardent Beamline Instruments
Customer PO
ABI-3317
Wafers
25
Drawing
DWG 512-01 rev A
Material
100 mm, n-type float zone, <111>, 4-8 kΩ·cm, 400 µm, DSP
Priority code
1
Ship date
Tue 26 May 2026
Process spec
DF-210
ROUTE (ops closed before those shown are on the lot history)
Op
Operation
Tube /
area
Recipe
Amb.
Specification
Status
10
Incoming inspect, laser scribe
INC
I-01
-
-
DONE 05/15
15
Pre-furnace clean
C1/C2/C3
(diffusion to
enter)
-
-
OPEN
20
Field oxide
T2
R-21
D/W
5,000 ± 200 Å. Setpoint and time:
diffusion to enter
OPEN
30
Release to back end
-
-
-
-
OPEN
NOTES
- Starts bare. First build of rev A.
Op
Run no.
Tube
In (date/time)
Out (date/time)
Reading
Tech
Ambient codes: see DF-210 section 4. Form PL-030 rev J. Traveler stays with the lot.
```

## lot\_history\_WW17-WW20.csv

[Open the file](inputs/lot_history_WW17-WW20.csv) · CSV table, 19 KB

| txn\_time | lot | wo | product | material | op | op\_desc | tool | recipe | setpt\_C | soak\_min | result | unit | tech | comment |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-04-24 11:01 | D2609-21 | WO-26-0331 | XP-440 | 100N-FZ&lt;111&gt; | 10 | Incoming inspect, scribe | INC | I-01 |   |   | Pass |   | KD |   |
| 2026-04-24 11:10 | D2609-20 | WO-26-0330 | SP-210 | 100N-FZ&lt;100&gt; | 10 | Incoming inspect, scribe | INC | I-01 |   |   | Pass |   | KD |   |
| 2026-04-27 06:44 | D2609-20 | WO-26-0330 | SP-210 | 100N-FZ&lt;100&gt; | 15 | Pre-furnace clean | WB1 | C1 |   |   |   |   | KD |   |
| 2026-04-27 11:20 | D2609-22 | WO-26-0332 | PD-050 | 100N-FZ&lt;100&gt; | 10 | Incoming inspect, scribe | INC | I-01 |   |   | Pass |   | KD |   |
| 2026-04-27 11:40 | D2609-20 | WO-26-0330 | SP-210 | 100N-FZ&lt;100&gt; | 20 | Field oxide | T2 | R-21 | 1050 | 94 | 6700 | A | KD |   |
| 2026-04-27 13:10 | D2609-21 | WO-26-0331 | XP-440 | 100N-FZ&lt;111&gt; | 15 | Pre-furnace clean | WB1 | C1 |   |   |   |   | JS |   |
| 2026-04-27 18:46 | D2609-21 | WO-26-0331 | XP-440 | 100N-FZ&lt;111&gt; | 20 | Field oxide | T2 | R-21 | 1050 | 85 | 6770 | A | TP |   |
| 2026-04-28 06:24 | D2609-22 | WO-26-0332 | PD-050 | 100N-FZ&lt;100&gt; | 15 | Pre-furnace clean | WB1 | C1 |   |   |   |   | RM |   |
| 2026-04-28 11:01 | D2609-22 | WO-26-0332 | PD-050 | 100N-FZ&lt;100&gt; | 20 | Field oxide | T2 | R-21 | 1050 | 78 | 6030 | A | VN |   |
| 2026-04-28 11:41 | D2609-24 | WO-26-0334 | PD-036 | 100N-FZ&lt;100&gt; | 10 | Incoming inspect, scribe | INC | I-01 |   |   | Pass |   | JS |   |
| 2026-04-28 11:42 | D2609-23 | WO-26-0333 | XP-430 | 100N-FZ&lt;111&gt; | 10 | Incoming inspect, scribe | INC | I-01 |   |   | Pass |   | TP |   |
| 2026-04-28 13:20 | D2610-04 | WO-26-0377 | PD-036 | 100N-FZ&lt;100&gt; | 15 | Pre-furnace clean | WB1 | C1 |   |   |   |   | GL |   |
| 2026-04-28 19:12 | D2610-04 | WO-26-0377 | PD-036 | 100N-FZ&lt;100&gt; | 20 | Field oxide | T2 | R-21 | 1050 | 67 | 5520 | A | VN |   |
| 2026-04-29 06:26 | D2609-23 | WO-26-0333 | XP-430 | 100N-FZ&lt;111&gt; | 15 | Pre-furnace clean | WB1 | C1 |   |   |   |   | TP |   |
| 2026-04-29 11:25 | D2610-25 | WO-26-0335 | SP-225 | 100N-FZ&lt;111&gt; | 10 | Incoming inspect, scribe | INC | I-01 |   |   | Pass |   | TP |   |
| 2026-04-29 11:55 | D2610-26 | WO-26-0336 | AP-075 | 100N-FZ&lt;100&gt; | 10 | Incoming inspect, scribe | INC | I-01 |   |   | Pass |   | GL |   |
| 2026-04-29 13:47 | D2609-23 | WO-26-0333 | XP-430 | 100N-FZ&lt;111&gt; | 20 | Mask oxide | T1 | R-11 | 1050 | 276 | 2380 | A | KD |   |
| 2026-04-29 13:58 | D2609-24 | WO-26-0334 | PD-036 | 100N-FZ&lt;100&gt; | 15 | Pre-furnace clean | WB1 | C1 |   |   |   |   | VN |   |
| 2026-04-29 16:55 | D2609-21 | WO-26-0331 | XP-440 | 100N-FZ&lt;111&gt; | 30 | Photo, oxide window | PHO | P-10 |   |   | Pass |   | GL |   |
| 2026-04-29 18:30 | D2609-24 | WO-26-0334 | PD-036 | 100N-FZ&lt;100&gt; | 20 | Field oxide | T2 | R-21 | 1050 | 67 | 5530 | A | RM |   |
| 2026-04-30 06:08 | D2610-25 | WO-26-0335 | SP-225 | 100N-FZ&lt;111&gt; | 15 | Pre-furnace clean | WB1 | C1 |   |   |   |   | TP |   |
| 2026-04-30 10:05 | D2610-04 | WO-26-0377 | PD-036 | 100N-FZ&lt;100&gt; | 30 | Photo, oxide window | PHO | P-10 |   |   | Pass |   | JS | Slots 4 and 17 broken at aligner |
| 2026-04-30 11:04 | D2610-27 | WO-26-0337 | UV-021 | 100N-FZ&lt;100&gt; | 10 | Incoming inspect, scribe | INC | I-01 |   |   | Pass |   | JS |   |
| 2026-04-30 11:06 | D2610-25 | WO-26-0335 | SP-225 | 100N-FZ&lt;111&gt; | 20 | Field oxide | T2 | R-21 | 1050 | 76 | 6370 | A | VN |   |
| 2026-04-30 11:32 | D2609-20 | WO-26-0330 | SP-210 | 100N-FZ&lt;100&gt; | 30 | Photo, oxide window | PHO | P-10 |   |   | Pass |   | TP | Slot 11 broken at load |
| 2026-04-30 11:43 | D2609-21 | WO-26-0331 | XP-440 | 100N-FZ&lt;111&gt; | 40 | Oxide etch, strip resist | WET | W-03 |   |   | Dewet |   | JS | Reread, ok |
| 2026-04-30 11:51 | D2610-28 | WO-26-0338 | XP-440 | 100N-FZ&lt;111&gt; | 10 | Incoming inspect, scribe | INC | I-01 |   |   | Pass |   | TP |   |
| 2026-04-30 13:25 | D2610-26 | WO-26-0336 | AP-075 | 100N-FZ&lt;100&gt; | 15 | Pre-furnace clean | WB1 | C1 |   |   |   |   | JS |   |
| 2026-04-30 16:04 | D2609-22 | WO-26-0332 | PD-050 | 100N-FZ&lt;100&gt; | 30 | Photo, oxide window | PHO | P-10 |   |   | Pass |   | JS | Slot 11 broken at load |
| 2026-04-30 18:11 | D2610-26 | WO-26-0336 | AP-075 | 100N-FZ&lt;100&gt; | 20 | Field oxide | T2 | R-21 | 1050 | 67 | 5520 | A | VN |   |
| 2026-05-01 06:52 | D2610-27 | WO-26-0337 | UV-021 | 100N-FZ&lt;100&gt; | 15 | Pre-furnace clean | WB1 | C1 |   |   |   |   | RM |   |
| 2026-05-01 08:05 | D2615-03 | WO-26-0405 | XP-430 | 100N-FZ&lt;111&gt; | 15 | Pre-furnace clean | WB1 | C1 |   |   |   |   | RM |   |
| 2026-05-01 09:23 | D2609-20 | WO-26-0330 | SP-210 | 100N-FZ&lt;100&gt; | 40 | Oxide etch, strip resist | WET | W-03 |   |   | Dewet |   | KD | Waited on metrology |
| 2026-05-01 11:12 | D2610-27 | WO-26-0337 | UV-021 | 100N-FZ&lt;100&gt; | 20 | Field oxide | T2 | R-21 | 1050 | 57 | 4980 | A | KD |   |
| 2026-05-01 11:20 | D2610-29 | WO-26-0339 | PD-050 | 100N-FZ&lt;100&gt; | 10 | Incoming inspect, scribe | INC | I-01 |   |   | Pass |   | TP |   |
| 2026-05-01 11:25 | D2610-30 | WO-26-0340 | SP-210 | 100N-FZ&lt;100&gt; | 10 | Incoming inspect, scribe | INC | I-01 |   |   | Pass |   | KD |   |
| 2026-05-01 11:59 | D2609-23 | WO-26-0333 | XP-430 | 100N-FZ&lt;111&gt; | 30 | Photo, oxide window | PHO | P-10 |   |   | Pass |   | TP |   |
| 2026-05-01 13:25 | D2610-28 | WO-26-0338 | XP-440 | 100N-FZ&lt;111&gt; | 15 | Pre-furnace clean | WB1 | C1 |   |   |   |   | KD |   |
| 2026-05-01 13:38 | D2609-24 | WO-26-0334 | PD-036 | 100N-FZ&lt;100&gt; | 30 | Photo, oxide window | PHO | P-10 |   |   | Pass |   | KD |   |
| 2026-05-01 16:48 | D2615-03 | WO-26-0405 | XP-430 | 100N-FZ&lt;111&gt; | 20 | Mask oxide | T1 | R-11 | 1050 | 276 | 2390 | A | GL |   |
| 2026-05-01 18:20 | D2610-28 | WO-26-0338 | XP-440 | 100N-FZ&lt;111&gt; | 20 | Field oxide | T2 | R-21 | 1050 | 85 | 6740 | A | VN |   |
| 2026-05-04 06:19 | D2610-29 | WO-26-0339 | PD-050 | 100N-FZ&lt;100&gt; | 15 | Pre-furnace clean | WB1 | C1 |   |   |   |   | KD |   |
| 2026-05-04 09:07 | D2609-21 | WO-26-0331 | XP-440 | 100N-FZ&lt;111&gt; | 45 | Implant, outside service | OUT |   |   |   | Received |   | KD | Slot 11 broken at load |
| 2026-05-04 09:15 | D2610-26 | WO-26-0336 | AP-075 | 100N-FZ&lt;100&gt; | 30 | Photo, oxide window | PHO | P-10 |   |   | Pass |   | TP |   |
| 2026-05-04 09:28 | D2609-23 | WO-26-0333 | XP-430 | 100N-FZ&lt;111&gt; | 40 | Oxide etch, strip resist | WET | W-03 |   |   | Dewet |   | VN |   |
| 2026-05-04 09:40 | D2610-27 | WO-26-0337 | UV-021 | 100N-FZ&lt;100&gt; | 30 | Photo, oxide window | PHO | P-10 |   |   | Pass |   | JS | Haze on slot 3, cleaned |
| 2026-05-04 09:55 | D2610-25 | WO-26-0335 | SP-225 | 100N-FZ&lt;111&gt; | 30 | Photo, oxide window | PHO | P-10 |   |   | Pass |   | VN |   |
| 2026-05-04 11:00 | D2611-31 | WO-26-0341 | XP-440 | 100N-FZ&lt;111&gt; | 10 | Incoming inspect, scribe | INC | I-01 |   |   | Pass |   | RM |   |
| 2026-05-04 11:45 | D2610-29 | WO-26-0339 | PD-050 | 100N-FZ&lt;100&gt; | 20 | Field oxide | T2 | R-21 | 1050 | 78 | 6050 | A | GL |   |
| 2026-05-04 11:50 | D2609-20 | WO-26-0330 | SP-210 | 100N-FZ&lt;100&gt; | 45 | Implant, outside service | OUT |   |   |   | Received |   | TP |   |
| 2026-05-04 13:25 | D2610-30 | WO-26-0340 | SP-210 | 100N-FZ&lt;100&gt; | 15 | Pre-furnace clean | WB1 | C1 |   |   |   |   | KD |   |
| 2026-05-04 16:11 | D2610-28 | WO-26-0338 | XP-440 | 100N-FZ&lt;111&gt; | 30 | Photo, oxide window | PHO | P-10 |   |   | Pass |   | RM | Haze on slot 3, cleaned |
| 2026-05-04 16:19 | D2609-24 | WO-26-0334 | PD-036 | 100N-FZ&lt;100&gt; | 40 | Oxide etch, strip resist | WET | W-03 |   |   | Dewet |   | JS |   |
| 2026-05-04 18:29 | D2610-30 | WO-26-0340 | SP-210 | 100N-FZ&lt;100&gt; | 20 | Field oxide | T2 | R-21 | 1050 | 94 | 6690 | A | TP |   |
| 2026-05-04 19:14 | D2609-22 | WO-26-0332 | PD-050 | 100N-FZ&lt;100&gt; | 40 | Oxide etch, strip resist | WET | W-03 |   |   | Dewet |   | JS | Waited on metrology |
| 2026-05-05 07:25 | D2614-07 | WO-26-0401 | SP-225 | 100N-FZ&lt;111&gt; | 15 | Pre-furnace clean | WB1 | C1 |   |   |   |   | TP |   |
| 2026-05-05 09:53 | D2609-23 | WO-26-0333 | XP-430 | 100N-FZ&lt;111&gt; | 45 | Implant, outside service | OUT |   |   |   | Received |   | GL |   |
| 2026-05-05 11:19 | D2610-25 | WO-26-0335 | SP-225 | 100N-FZ&lt;111&gt; | 40 | Oxide etch, strip resist | WET | W-03 |   |   | Dewet |   | RM | Slot 11 broken at load |
| 2026-05-05 11:43 | D2611-32 | WO-26-0342 | PD-050 | 100N-FZ&lt;100&gt; | 10 | Incoming inspect, scribe | INC | I-01 |   |   | Pass |   | VN |   |

… (121 more rows in the original file)

## open\_orders\_2026-05-15.xlsx

[Open the file](inputs/open_orders_2026-05-15.xlsx) · Excel workbook, 9 KB

**Sheet: Open orders**

| Open orders, run Fri 15 May 2026 11:05, Y. Riley |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| WO | Customer | PO | Product | Wafers | Priority code | Ship date | Customer note | Area now |
| WO-26-0330 | Tidewater Spectrometry | 93389 | SP-210 | 12 | 3 | 2026-05-29 |   | Back end |
| WO-26-0331 | Harborlight Medical Imaging | 55400 | XP-440 | 25 | 2 | 2026-05-29 |   | Back end |
| WO-26-0332 | Oro Verde Instruments | 77342 | PD-050 | 24 | 2 | 2026-06-08 |   | Back end |
| WO-26-0333 | Kestrel Dosimetry | 94303 | XP-430 | 25 | 2 | 2026-05-26 |   | Back end |
| WO-26-0334 | Palomar Radiometric | 55200 | PD-036 | 25 | 2 | 2026-06-05 |   | Back end |
| WO-26-0335 | Kestrel Dosimetry | 45535 | SP-225 | 25 | 3 | 2026-05-26 |   | Back end |
| WO-26-0336 | Corriente Security Imaging | 38232 | AP-075 | 12 | 2 | 2026-05-28 |   | Back end |
| WO-26-0337 | Vantage UV Metrology | 29880 | UV-021 | 12 | 3 | 2026-05-26 |   | Back end |
| WO-26-0338 | Harborlight Medical Imaging | 38969 | XP-440 | 12 | 2 | 2026-05-26 |   | Back end |
| WO-26-0339 | Palomar Radiometric | 92381 | PD-050 | 25 | 2 | 2026-06-04 |   | Back end |
| WO-26-0340 | Vantage UV Metrology | 37293 | SP-210 | 12 | 2 | 2026-05-21 |   | Back end |
| WO-26-0341 | Vantage UV Metrology | 88563 | XP-440 | 12 | 2 | 2026-05-26 |   | Back end |
| WO-26-0342 | Tidewater Spectrometry | 85593 | PD-050 | 12 | 2 | 2026-06-05 |   | Photo / back end |
| WO-26-0343 | Lindmark X-Ray Systems | 56860 | XP-440 | 25 | 2 | 2026-05-27 |   | Photo / back end |
| WO-26-0344 | Oro Verde Instruments | 16082 | PD-036 | 25 | 3 | 2026-06-05 |   | Photo / back end |
| WO-26-0345 | Harborlight Medical Imaging | 14973 | SP-225 | 12 | 2 | 2026-06-02 |   | Photo / back end |
| WO-26-0346 | Corriente Security Imaging | 79550 | AP-075 | 24 | 2 | 2026-06-02 |   | Photo / back end |
| WO-26-0347 | Lindmark X-Ray Systems | 97025 | UV-021 | 25 | 3 | 2026-05-28 |   | Photo / back end |
| WO-26-0348 | Tidewater Spectrometry | 48407 | XP-430 | 12 | 2 | 2026-06-08 |   | Photo / back end |
| WO-26-0349 | Palomar Radiometric | 73798 | PD-050 | 25 | 2 | 2026-05-27 |   | Photo / back end |
| WO-26-0350 | Harborlight Medical Imaging | 50866 | SP-210 | 25 | 2 | 2026-06-10 |   | Photo / back end |
| WO-26-0351 | Corriente Security Imaging | 96757 | XP-440 | 25 | 2 | 2026-06-02 |   | Photo / back end |
| WO-26-0352 | Lindmark X-Ray Systems | 65723 | PD-050 | 12 | 3 | 2026-06-01 |   | Photo / back end |
| WO-26-0353 | Vantage UV Metrology | 82929 | XP-430 | 25 | 3 | 2026-06-02 |   | Photo / back end |
| WO-26-0377 | Kestrel Dosimetry | KD-88214 | PD-036 | 22 | 3 | 2026-05-21 |   | Diffusion |
| WO-26-0398 | Rincon Air Monitoring | 4500031877 | AP-075 | 24 | 2 | 2026-05-29 | Build starts 2 Jun. One week of float at their end if told early. | Diffusion |
| WO-26-0401 | Palomar Radiometric | PR-26-0119 | SP-225 | 25 | 2 | 2026-05-26 |   | Diffusion |
| WO-26-0403 | Sable Point Optics | SPO-7731 | QD-118 | 12 | 3 | 2026-05-29 | Ship complete. Line stops 1 Jun without these. | Diffusion |
| WO-26-0405 | Corriente Security Imaging | CSI-20611 | XP-430 | 24 | 2 | 2026-05-27 |   | Diffusion |
| WO-26-0409 | Vantage UV Metrology | VUV-5502 | UV-021 | 18 | 2 | 2026-05-22 | Will-call, Friday afternoon | Diffusion |
| WO-26-0412 | Kestrel Dosimetry | KD-88240 | SP-210 | 25 | 2 | 2026-05-27 |   | Diffusion |
| WO-26-0415 | Lindmark X-Ray Systems | LXS-0093-2 | XP-440 | 24 | 2 | 2026-05-28 | Late charge 2% per day | Diffusion |
| WO-26-0419 | Harborlight Medical Imaging | HMI-114902 | PD-050 | 36 | 2 | 2026-05-28 | Kanban, customer holds 3 days | Diffusion |
| WO-26-0421 | STOCK | MRP | PD-050S | 25 | 1 | 2026-05-29 | MRP auto-release, below reorder point | Diffusion |
| WO-26-0426 | Ardent Beamline Instruments | ABI-3317 | XP-512 | 25 | 1 | 2026-05-26 | See B. Young | Diffusion |

**Sheet: Back-end days**

| Back-end days from diffusion release to ship, S. Hernandez, May 2026 |   |   |
|---|---|---|
| Product | Working days | Steps |
| AP-075 | 4 | Photo, contact, metal, alloy, probe, dice, pack |
| PD-036 | 2 | Back metal, probe, dice, pack (after alloy) |
| PD-050 | 3 | Photo, contact, metal, probe, dice, pack |
| PD-050S | 4 | Photo x2, contact, metal, probe, dice, pack |
| QD-118 | 4 | Photo x2, contact, metal, probe, dice, pack |
| SP-210 | 3 | Photo, contact, metal, probe, pack |
| SP-225 | 3 | Photo, contact, metal, probe, pack |
| UV-021 | 2 | Contact, metal, probe, pack |
| XP-430 | 3 | Photo, contact, metal, probe, pack |
| XP-440 | 4 | Photo x2, contact, metal, probe, pack |
| XP-512 | 4 | Photo x2, contact, metal, probe, pack |
| Day 1 is the first working day after the day diffusion releases the lot. The lot ships on the last day listed. |   |   |
| These are the best we can do with parts waiting. They are not padded. Steps that use T6 are already in the count. |   |   |

**Sheet: Stock**

| Finished goods stock, 15 May 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Product | On hand, die | Use, die/week | Reorder point | Safety stock | Open stock WO |
| PD-036S | 2240 | 180 | 1600 | 900 |   |
| PD-050S | 1310 | 150 | 1400 | 600 | WO-26-0421 |
| QD-118S | 95 | 10 | 80 | 40 |   |
| UV-021S | 460 | 35 | 300 | 150 |   |

## tube\_status\_WW20.xlsx

[Open the file](inputs/tube_status_WW20.xlsx) · Excel workbook, 11 KB

**Sheet: Tubes**

| Diffusion tube status, WW20, for WW21 planning |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Tube | Normal work | Gases plumbed | Setpoint now, °C | Setpoint range, °C | Capacity, product wafers | Thickness spread in tube | Status Fri 15 May |
| T1 | Dry oxidation | O2, N2, DCE | 1000 | 950-1100 | 50 | ±1.5% | Up |
| T2 | Steam oxidation | H2/O2 torch, O2, N2 |   | 950-1100 | 50 | ±2.0% | Down from 14:00 Fri 15 May, torch and liner |
| T3 | POCl3 deposition | POCl3, O2, N2 | 950 | 900-975 | 50 | ±4% (Rs) | Up |
| T4 | Phosphorus drive and reox, lots from T3 | O2, N2, H2O bubbler | 1000 | 900-1050 | 50 | ±2.5% | Up |
| T5 | Boron drive and anneal | N2, O2 | 1050 | 950-1100 | 50 | - | Up. N2 MFC replaced 14 May, flow checked |
| T6 | Aluminum alloy | Forming gas, N2 | 425 | 400-450 | 50 | - | Up |

**Sheet: Qual fits**

| Oxidation fits by tube: x² + A·x = B·(t + tau), x in µm, t in h |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Tube | Ambient | Qual date | Setpoint, °C | A, µm | B, µm²/h | tau, h | Monitor lot | Monitor material | Fit residual | Signed |
| T1 | Dry | 2026-04-09 | 1000 | 0.277 | 0.0117 | 0.37 | MW-2240 | 100 mm CZ, n, &lt;100&gt;, 2-5 ohm-cm | 0.6% | A. Lopez |
| T1 | Dry | 2026-04-09 | 1050 | 0.197 | 0.018 | 0.17 | MW-2240 | 100 mm CZ, n, &lt;100&gt;, 2-5 ohm-cm | 0.6% | A. Lopez |
| T1 | Dry | 2026-04-09 | 1100 | 0.15 | 0.0268 | 0.08 | MW-2240 | 100 mm CZ, n, &lt;100&gt;, 2-5 ohm-cm | 0.6% | A. Lopez |
| T2 | Steam | 2026-04-14 | 1000 | 0.23 | 0.3 | 0 | MW-2231 | 100 mm CZ, n, &lt;111&gt;, 2-5 ohm-cm | 0.7% | A. Lopez |
| T2 | Steam | 2026-04-14 | 1050 | 0.158 | 0.402 | 0 | MW-2231 | 100 mm CZ, n, &lt;111&gt;, 2-5 ohm-cm | 0.7% | A. Lopez |
| T2 | Steam | 2026-04-14 | 1100 | 0.112 | 0.523 | 0 | MW-2231 | 100 mm CZ, n, &lt;111&gt;, 2-5 ohm-cm | 0.7% | A. Lopez |

**Sheet: Monitor log**

| Oxidation run monitors, WW18 to WW20 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Read | Tube | Recipe | Setpoint, °C | Soak, min | Monitor lot | Mean oxide, Å |
| 2026-04-27 11:51 | T2 | R-21 | 1050 | 94 | MW-2231 | 7250 |
| 2026-04-27 18:42 | T2 | R-21 | 1050 | 85 | MW-2231 | 6830 |
| 2026-04-28 11:31 | T2 | R-21 | 1050 | 78 | MW-2231 | 6470 |
| 2026-04-28 19:12 | T2 | R-21 | 1050 | 67 | MW-2231 | 5990 |
| 2026-04-29 13:32 | T1 | R-11 | 1050 | 276 | MW-2240 | 2090 |
| 2026-04-29 18:50 | T2 | R-21 | 1050 | 67 | MW-2231 | 5960 |
| 2026-04-30 11:28 | T2 | R-21 | 1050 | 76 | MW-2231 | 6400 |
| 2026-04-30 18:38 | T2 | R-21 | 1050 | 67 | MW-2231 | 5940 |
| 2026-05-01 11:06 | T2 | R-21 | 1050 | 57 | MW-2231 | 5460 |
| 2026-05-01 16:48 | T1 | R-11 | 1050 | 276 | MW-2240 | 2110 |
| 2026-05-01 18:05 | T2 | R-21 | 1050 | 85 | MW-2231 | 6800 |
| 2026-05-04 11:33 | T2 | R-21 | 1050 | 78 | MW-2231 | 6510 |
| 2026-05-04 18:42 | T2 | R-21 | 1050 | 94 | MW-2231 | 7170 |
| 2026-05-05 12:18 | T2 | R-21 | 1100 | 55 | MW-2231 | 6320 |
| 2026-05-05 18:53 | T2 | R-21 | 1050 | 85 | MW-2231 | 6740 |
| 2026-05-06 11:22 | T2 | R-21 | 1050 | 78 | MW-2231 | 6470 |
| 2026-05-06 14:05 | T1 | R-11 | 1050 | 132 | MW-2240 | 1300 |
| 2026-05-06 18:16 | T2 | R-21 | 1050 | 85 | MW-2231 | 6850 |
| 2026-05-07 11:51 | T2 | R-21 | 1050 | 67 | MW-2231 | 5980 |
| 2026-05-07 15:02 | T1 | R-11 | 1000 | 183 | MW-2240 | 1050 |
| 2026-05-08 11:10 | T2 | R-21 | 1050 | 76 | MW-2231 | 6430 |
| 2026-05-08 18:37 | T2 | R-21 | 1050 | 67 | MW-2231 | 5960 |
| 2026-05-11 15:59 | T1 | R-11 | 1000 | 183 | MW-2240 | 1050 |
| 2026-05-11 18:16 | T2 | R-21 | 1050 | 57 | MW-2231 | 5460 |
| 2026-05-12 13:37 | T1 | R-11 | 1050 | 276 | MW-2240 | 2100 |
| 2026-05-13 11:53 | T2 | R-21 | 1050 | 78 | MW-2231 | 6500 |
| 2026-05-13 18:58 | T2 | R-21 | 1050 | 94 | MW-2231 | 7200 |
| 2026-05-14 11:45 | T2 | R-21 | 1050 | 85 | MW-2231 | 6770 |
| 2026-05-14 15:03 | T1 | R-11 | 1000 | 123 | MW-2240 | 790 |
| 2026-05-14 18:59 | T2 | R-21 | 1050 | 78 | MW-2231 | 6520 |
| 2026-05-15 13:08 | T1 | R-11 | 1050 | 276 | MW-2240 | 2120 |

**Sheet: Maintenance**

| Tube maintenance |   |   |   |   |
|---|---|---|---|---|
| Tube | Item | Last done | Interval | Next / planned |
| T1 | DCE clean, R-12 | 2026-05-11 06:30 | 7 days | Due. Do it before the first product push in WW21 |
| T2 | Torch and liner change | 2025-06-03 14:00 | Hours | 15 to 21 May, see L. Herrera |
| T3 | Bubbler change | 2026-05-04 10:00 | 6 weeks | 15 Jun |
| T4 | Bubbler DI change | 2026-03-09 09:00 | On use | - |
| T5 | Profile thermocouple | 2026-04-22 13:00 | 3 months | Jul |
| T6 | Thermocouple check | 2026-02-19 08:00 | 3 months | Wed 20 May, 08:00 to 12:00 |

**Sheet: Monitor stock**

| Monitor wafer stock, counted 15 May |   |   |   |
|---|---|---|---|
| Monitor lot | Material | Surface | Wafers on hand |
| MW-2231 | 100 mm CZ, n, &lt;111&gt;, 2-5 ohm-cm | Bare | 64 |
| MW-2240 | 100 mm CZ, n, &lt;100&gt;, 2-5 ohm-cm | Bare | 88 |
| MW-2240-P | 100 mm CZ, n, &lt;100&gt;, 2-5 ohm-cm | 1,310 Å dry oxide, ran with D2614-02 | 5 |
| MW-2236 | 100 mm CZ, p, &lt;100&gt;, 10-20 ohm-cm | Bare, for R-31 sheet resistance | 41 |
| MW-2210 | 100 mm FZ, n, &lt;100&gt;, 3-6 kohm-cm | Bare, for spreading resistance | 9 |
| MW-2199 | 100 mm CZ, p, &lt;100&gt;, Al test strip | Patterned | 6 |
