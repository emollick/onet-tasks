# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AQ-2641\_panel\_quote.pdf

[Open the file](inputs/AQ-2641_panel_quote.pdf) · PDF, 4 KB

```
Audubon Panel & Controls   Henderson, Kentucky   AQ-2641
Page 1
Audubon Panel & Controls
Henderson, Kentucky
Quote AQ-2641, July 2, 2026. Prepared by Gabriel Nguyen for Pond River Chemical Co.
Control panel LCP-200, Unit 200 neutralizer
1. Included
Item
Qty
Description
Enclosure
1
NEMA 4X, 304 stainless, 36 x 30 x 12 in., with heater
Controller
1
PLC with 8 free card slots after power and CPU
Operator screen
1
12 in. color, mounted in door. Trends, alarm log, setpoint entry
Analog input
16
4-20 mA, 2-wire loop powered or 4-wire, 16 bit, HART pass-through
Analog output
8
4-20 mA, 16 bit
Discrete input
16
24 VDC dry contact
Discrete output
16
Relay, 120 VAC or 24 VDC, 2 A
Power supply
1
24 VDC, 10 A, with 30 min battery for controller, screen and instruments
Emergency stop
1
Door mounted, hardwired to drop pump starters and solenoids, one contact to the PLC
Alarm horn and light
1
One output each
Added I/O cards: 8 analog input $640, 4 analog output $585, 16 discrete input $310, 16 relay output $345. Field
wiring and instruments by owner.
2. How our controller works
PID is the ISA standard form. Gain is in percent output per percent of PV range, reset in minutes per repeat,
derivative in minutes. PV and output are scaled 0 to 100% over the range you give us. Ratio, bias, feed-forward
multiply and cascade blocks are standard, with bumpless transfer and external reset so loops do not wind up.
We tune by lambda unless told otherwise: closed-loop time constant equal to three times the dead time, reset equal
to the process time constant, no derivative.
Alarms: high-high, high, low, low-low and fault on each analog input, 1% deadband, adjustable delay. Trips latch
until the operator resets them. A signal below 3.6 mA or above 21 mA is treated as a failed instrument.
3. Starting values we load when you do not give us any
Loop type
Gain
Reset, min/repeat
Notes
Liquid flow
0.40
0.15
PV filter 2 s
Tank level on outlet flow
2.0
15
Checked at startup
Anything else
We need numbers from you
4. Schedule and price
Panel, program and one day of checkout at your site: $31,850. Six weeks from receipt of the instrument list, P&ID
and loop data. Startup help billed at $115 per hour.
```

## DB-201\_revB\_design\_basis.pdf

[Open the file](inputs/DB-201_revB_design_basis.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
DB-201 Rev B   06/30/2026   Unit 200 continuous neutralizer
Page 1
DB-201 Rev B: Design basis, Unit 200 continuous neutralizer
Pond River Chemical Co., Calhoun, Kentucky. Issued 06/30/2026. Prepared by N. Myers, checked by J. Bishop
(maintenance).
1. Service
Continuous neutralization of glacial acetic acid with 45% potassium hydroxide to make 50 wt% potassium acetate
solution for deicer customers. Replaces batch tank N-102. One 10-hour shift a day, four or five days a week, one
operator. The unit starts and stops every day on a heel of product left in N-201.
Product rate (as 50 wt% solution)
lb/h
Normal
6,000
Maximum
6,600
Minimum
3,000
Product release: 49.0 to 51.0 wt% potassium acetate, target 50.0. pH 10.0 to 11.0 neat at 77 °F, target 10.5. The
operator sets the product rate. Everything else should follow it.
2. Feeds
Feed
Source
Strength
Temp, °F
SG
Notes
Glacial acetic acid
T-101
99.7 wt%
85
1.04
Tank and line heat traced. Freezes at 61 °F
Potassium hydroxide
T-102
45.0 wt% nominal
80
1.45
Each load assayed by the lab. See
LR-26-014 sheet 5
City water
Header
60 to 80
1.00
60 psig at the battery limit
3. Equipment (bought or on order)
Tag
Item
Data
N-201
Neutralizer tank
316L, flat bottom, 42 in. ID x 72 in. straight side, vented to scrubber S-210.
Normal level 46.7 in. (280 gal). Overflow nozzle at 66 in. 6.0 gal per inch. Spare
top nozzles: 3 in. and 1-1/2 in. Side thermowell nozzle 1 in. at 10 in.
E-201
Plate heat exchanger
66 ft2, 316L plates. Rating in section 5
P-201
Acid feed pump
Sealless centrifugal, 316SS, 1 hp. Flat curve over the range used
P-202
Main KOH feed pump
Sealless centrifugal, 316SS, 1 hp. Flat curve over the range used
P-203
Recirculation pump
Centrifugal, 316SS, 5 hp, 75 gpm. Needs 12 in. of level over the suction nozzle
P-204
KOH trim pump
Metering pump, 0 to 15 gph, speed 4-20 mA, linear from zero, own drive. Run
command, running and fault contacts
T-101, T-102, T-210
Acid, KOH and product
storage
Existing. Own level gauges, not part of this job
P-201, P-202 and P-203 have across-the-line starters in the existing MCC. Each takes one 120 V run command
and gives back one running contact and one overload contact. The cooling tower pump P-305 has its own starter
and stays on all day. A running contact is available from it.
N-201 is to run at 130 °F. Do not let the contents go over 170 °F (limit of the recirculation hoses and the pH probe).

--- page 2 of 2 ---
DB-201 Rev B   06/30/2026   Unit 200 continuous neutralizer
Page 2
4. Line pressures for valve sizing
Line loss includes fittings, meter and exchanger but not the control valve. It is the loss at 6,000 lb/h of product and
varies with flow squared.
Line
Service
Supply
pressure, psig
End pressure,
psig
Static lift,
psi
Line loss at
6,000 lb/h, psi
L201
Acetic acid to N-201
38
0
5
4
L202
Main KOH to N-201
40
0
7
6
L204
City water to N-201
60
0
4
2
L208
Product to T-210 (off P-203
discharge)
32
0
9
5
L211/L212
Cooling water through E-201
45 (supply
header)
15 (return
header)
0
9
Product at 130 °F: SG 1.26, 1.8 cP. Cooling water for L211/L212 at 6,000 lb/h is the 85 °F case below.
5. E-201 rating, N-201 at 130 °F
Product rate, lb/h
CW in, °F
Duty, Btu/h
CW flow, gpm
CW out, °F
CW side drop, psi
3,000
85
295,500
15.9
122
0.6
6,000
85
591,000
45.7
111
5.0
6,600
85
650,100
55.3
109
7.3
3,000
60
295,500
9.3
123
0.2
The 60 °F case is a winter day at minimum rate.
6. Site
Unit stands outdoors under a canopy. General purpose area, unclassified. Enclosures NEMA 4X, stainless or
fiberglass. Instrument air 80 psig, dry to -40 °F. Wetted parts 316SS for acid, KOH and product. Carbon steel is
acceptable on cooling water.
```

## LR-26-014\_lab\_results.xlsx

[Open the file](inputs/LR-26-014_lab_results.xlsx) · Excel workbook, 10 KB

**Sheet: 1 Titration**

| LR-26-014  Titration of glacial acetic acid with 45% KOH |   |   |   |
|---|---|---|---|
| Run 03/24/2026, H. Cunningham. Notebook PRC-11 pp. 42-47. Average of two titrations. |   |   |   |
| Charge: 100.00 g glacial acetic acid (99.7 wt%, lot GA-0318) + 19.0 g DI water. Titrant: KOH drum lot K-7742, 45.1 wt% KOH, 0.40 wt% K2CO3. |   |   |   |
| Closed, stirred cell on ice bath, brought back to 77 F for each reading. pH read neat with the high-alkali electrode, cal 7/10/12.45. |   |   |   |
| Product window is pH 10.0 to 11.0 at 77 F, target 10.5. |   |   |   |
| KOH soln added, g | g KOH soln per g acid | pH at 77 F (neat) | Remarks |
| 60 | 0.6 | 4.34 |   |
| 100 | 1 | 4.7 |   |
| 140 | 1.4 | 5.05 |   |
| 170 | 1.7 | 5.4 |   |
| 190 | 1.9 | 5.81 |   |
| 198 | 1.98 | 6.14 |   |
| 202 | 2.02 | 6.47 |   |
| 204 | 2.04 | 6.81 |   |
| 205 | 2.05 | 7.15 |   |
| 205.4 | 2.054 | 7.44 |   |
| 205.6 | 2.056 | 7.72 | 0.1 g steps through the break |
| 205.7 | 2.057 | 7.97 |   |
| 205.8 | 2.058 | 8.47 |   |
| 205.9 | 2.059 | 9.13 |   |
| 206 | 2.06 | 9.52 |   |
| 206.1 | 2.061 | 9.79 |   |
| 206.2 | 2.062 | 10.01 |   |
| 206.3 | 2.063 | 10.25 |   |
| 206.39 | 2.0639 | 10.5 | Target pH. Interpolated from the two runs. |
| 206.45 | 2.0645 | 10.68 |   |
| 206.5 | 2.065 | 10.88 |   |
| 206.6 | 2.066 | 11.35 |   |
| 206.7 | 2.067 | 11.68 |   |
| 206.8 | 2.068 | 11.9 |   |
| 207 | 2.07 | 12.15 |   |
| 207.5 | 2.075 | 12.47 | slow to settle, about 3 min |
| 208.5 | 2.085 | 12.76 |   |
| 210 | 2.1 | 13.03 |   |

**Sheet: 2 Density**

| LR-26-014  Density of potassium acetate solution |   |   |   |   |   |
|---|---|---|---|---|---|
| Run 03/31 and 04/01/2026, H. Cunningham. Oscillating-tube bench meter, checked with DI water each morning. Values are g/cm3. |   |   |   |   |   |
| Strength by evaporation to dryness at 230 F, corrected for residual KOH. All samples adjusted to pH 10.5 at 77 F first. |   |   |   |   |   |
| Sample | wt% KAc | 68 F | 100 F | 130 F | 150 F |
| D-1 | 40.12 | 1.2202 | 1.2106 | 1.2014 | 1.1955 |
| D-2 | 44.93 | 1.247 | 1.2374 | 1.2286 | 1.2224 |
| D-3 | 47.46 | 1.2616 | 1.2521 | 1.243 | 1.237 |
| D-4 | 49.06 | 1.271 | 1.2614 | 1.2522 | 1.2464 |
| D-5 | 50.02 | 1.2768 | 1.2668 | 1.2581 | 1.252 |
| D-6 | 50.97 | 1.2822 | 1.2729 | 1.2637 | 1.2575 |
| D-7 | 52.55 | 1.2917 | 1.2821 | 1.2731 | 1.2672 |
| D-8 | 55.08 | 1.307 | 1.2975 | 1.2886 | 1.2823 |

**Sheet: 3 pH vs temp**

| LR-26-014  Effect of temperature on product pH |   |   |   |   |
|---|---|---|---|---|
| Run 04/02/2026, H. Cunningham. One 50.0 wt% sample per row, sealed, warmed in the bath. Electrode temperature compensation ON. |   |   |   |   |
| Sample | 77 F | 100 F | 130 F | 150 F |
| T-1 | 10.02 | 9.87 | 9.68 | 9.55 |
| T-2 | 10.5 | 10.35 | 10.16 | 10.03 |
| T-3 | 10.97 | 10.83 | 10.64 | 10.49 |
| Probe compensation fixes the electrode slope only. The shift above is the solution itself. COAs are always reported at 77 F. |   |   |   |   |

**Sheet: 4 Heat**

| LR-26-014  Heat of reaction, glacial acid + 45% KOH + water to 50 wt% KAc |   |   |   |   |
|---|---|---|---|---|
| Run 04/07/2026, H. Cunningham. 1 L reaction calorimeter, 77 F, KOH fed over 40 min. Includes heat of dilution. |   |   |   |   |
| Run | Acid charged, g | Heat released, kJ | kJ per mol acid | Btu per lb of 50% product |
| C-1 | 150 | 155.4 | 62.4 | 136.7 |
| C-2 | 150.2 | 153.9 | 61.7 | 135.1 |
| C-3 | 149.9 | 154.8 | 62.2 | 136.2 |
| Average |   |   | 62.1 | 136 |
| Product heat capacity 0.75 Btu/lb-F (two runs, 0.74 and 0.76). |   |   |   |   |

**Sheet: 5 KOH lots**

| LR-26-014  Assay of 45% KOH tank truck receipts, last 8 loads |   |   |   |   |
|---|---|---|---|---|
| Titrated on receipt, H. Cunningham. |   |   |   |   |
| Received | Load | wt% KOH | wt% K2CO3 | SG at 80 F |
| 01/14/2026 | K-7611 | 45.3 | 0.31 | 1.453 |
| 02/09/2026 | K-7660 | 44.9 | 0.35 | 1.449 |
| 02/27/2026 | K-7698 | 45.6 | 0.28 | 1.456 |
| 03/18/2026 | K-7739 | 45.1 | 0.41 | 1.451 |
| 04/15/2026 | K-7790 | 44.7 | 0.44 | 1.447 |
| 05/06/2026 | K-7826 | 45.2 | 0.36 | 1.452 |
| 06/02/2026 | K-7871 | 45 | 0.38 | 1.45 |
| 06/24/2026 | K-7903 | 45.4 | 0.3 | 1.454 |

## OVF\_valve\_quote\_Q60718.pdf

[Open the file](inputs/OVF_valve_quote_Q60718.pdf) · PDF, 5 KB

```
Ohio Valley Flow Products   Owensboro, Kentucky   Quote Q60718   07/09/2026
Page 1
Ohio Valley Flow Products
Owensboro, Kentucky
Quote Q60718, July 9, 2026. Valid 60 days.
To: Nathan Myers, Pond River Chemical Co. From: Amanda Vandenberg, inside sales
Nathan, this is everything we hold in 316 that could suit your neutralizer. Tell me trim numbers and fail action and I
can ship in two weeks.
Globe control valves, equal percentage trim
Table gives Cv at percent travel. Full open is the 100% column.
Trim
Body
10%
20%
30%
40%
50%
60%
70%
80%
90%
100%
Price,
$
LF-012
1/2"
0.004
0.005
0.008
0.011
0.017
0.025
0.037
0.055
0.081
0.120
1,180
LF-020
1/2"
0.006
0.009
0.013
0.019
0.028
0.042
0.062
0.091
0.135
0.200
1,180
LF-030
1/2"
0.009
0.013
0.019
0.029
0.042
0.063
0.093
0.137
0.203
0.300
1,180
LF-050
1/2"
0.015
0.022
0.032
0.048
0.071
0.105
0.155
0.229
0.338
0.500
1,180
LF-075
1/2"
0.022
0.033
0.049
0.072
0.106
0.157
0.232
0.343
0.507
0.750
1,210
GV-12
1/2"
0.035
0.052
0.078
0.115
0.170
0.251
0.371
0.549
0.811
1.20
1,340
GV-20
3/4"
0.059
0.087
0.129
0.191
0.283
0.418
0.618
0.915
1.35
2.00
1,395
GV-30
3/4"
0.089
0.131
0.194
0.287
0.424
0.627
0.928
1.37
2.03
3.00
1,395
GV-50
1"
0.148
0.219
0.323
0.478
0.707
1.05
1.55
2.29
3.38
5.00
1,490
GV-75
1"
0.222
0.328
0.485
0.717
1.06
1.57
2.32
3.43
5.07
7.50
1,490
GV-120
1"
0.355
0.525
0.776
1.15
1.70
2.51
3.71
5.49
8.11
12.0
1,560
GV-200
1-1/2"
0.592
0.875
1.29
1.91
2.83
4.18
6.18
9.15
13.5
20.0
1,875
GV-300
1-1/2"
0.887
1.31
1.94
2.87
4.24
6.27
9.28
13.7
20.3
30.0
1,940
GV-470
2"
1.39
2.06
3.04
4.49
6.65
9.83
14.5
21.5
31.8
47.0
2,280
All sizes: 316SS body and trim, PTFE packing, Class 150, NPT through 1 in. and flanged above, shutoff Class IV.
FL 0.90. Spring-return diaphragm actuator, 20 psig supply, built air-to-open (fail closed) or air-to-close (fail open) at
no difference in price. Price includes 4-20 mA positioner and filter regulator. Minimum controllable travel 10%.
Carbon steel bodies for GV-200 and up: deduct $310.
On-off valves
Model
Size
Description
Price, $
BV-050-SR
1/2"
316SS ball valve, PTFE seats, spring return, 24 VDC solenoid, open and closed
limit switches
615
BV-100-SR
1"
Same
690
BV-150-SR
1-1/2"
Same
845
On-off valves can be set up fail closed or fail open. Close in under 3 seconds.
```

## PFD-201\_revB.dxf

[Open the file](inputs/PFD-201_revB.dxf) · CAD drawing (DXF), 50 KB

```
Drawing with 100 objects on the layers 0, Defpoints, EQUIP, PROCESS, UTILITY, TEXT, BORDER
Text in the drawing:
T-101
ACETIC ACID
(EXISTING)
P-201
1"-AA-L201-316SS
T-102
45% KOH
(EXISTING)
P-202
1"-KH-L202-316SS
P-204
1/2"-KH-L203-316SS
CITY WATER
1/2"-WA-L204-316SS
N-201
NEUTRALIZER
NORMAL LEVEL
VENT TO
SCRUBBER S-210
2"-VT-L209-PVC
P-203
2"-KA-L205
2"-KA-L206-316SS
E-201
2"-KA-L207-316SS
EDUCTOR
CWS
1-1/2"-L211-CS
CWR
1-1/2"-L212-CS
1"-KA-L208-316SS
T-210
50% KAc PRODUCT
(EXISTING)
NOTES
1. EQUIPMENT AND MAIN LINES ONLY. INSTRUMENTS, CONTROL VALVES AND
    AUTOMATIC SHUTOFFS NOT SHOWN.
2. MANUAL VALVES, DRAINS AND STRAINERS NOT SHOWN.
3. FLOWS, PRESSURES AND EQUIPMENT DATA: SEE DB-201 REV B.
4. P-204 DISCHARGE (L203) TIES INTO THE RECIRC RETURN AHEAD OF THE EDUCTOR.
POND RIVER CHEMICAL CO.   CALHOUN, KENTUCKY
UNIT 200 CONTINUOUS NEUTRALIZER - FLOW DIAGRAM
DWG PFD-201   REV B   06/30/2026
SCALE: NONE
```

## PFD-201\_revB.pdf

[Open the file](inputs/PFD-201_revB.pdf) · PDF, 133 KB

1 drawn or scanned page (133 KB).

## PR-26-03\_pilot\_run\_summary.docx

[Open the file](inputs/PR-26-03_pilot_run_summary.docx) · Word document, 39 KB

#### PR-26-03 Pilot neutralizer run summary

Pond River Chemical Co., Calhoun, Kentucky  
Runs P-01 to P-13, May 11 to June 12, 2026  
Written by Zachary Begay, June 26, 2026. Lab numbers by Hannah Cunningham.

##### 1. What was run

Glacial acetic acid, 45% KOH and city water were fed continuously to a 9.3 gal recirculated tank and the 50% potassium acetate product was drawn off at constant level. Normal rate was 200 lb/h of product, which is 1/30 of the plant unit at 6,000 lb/h.

The pilot was laid out to match N-201 on everything that sets how fast it responds:

|                                | **Pilot** | **N-201** |
|--------------------------------|-----------|-----------|
| Product rate, lb/h             | 200       | 6,000     |
| Working volume, gal            | 9.3       | 280       |
| Residence time, min            | 29        | 29        |
| Recirculation, gpm             | 2.5       | 75        |
| Recirc turnover, min           | 3.7       | 3.7       |
| Transit time, tank to probe, s | about 20  | about 20  |
| Exchanger area, ft2            | 2.2       | 66        |

So dead times and time constants in minutes carry over to the plant as they are. Flow-based gains carry over per pound of product: 1 gpm or 1 lb/h on the pilot is 30 on the plant.

##### 2. Run log

Averages over the last hour of each run. KOH was drum lot K-7742 (45.1%) throughout. Main KOH was set at 98% of the lab ratio from LR-26-014 from run P-04 on, with the last 2% or so fed by the small trim pump. Trim is given in percent of the lab ratio.

| **Run** | **Date** | **Product lb/h** | **Acid lb/h** | **Main KOH lb/h** | **Trim %** | **Water lb/h** | **CW gpm** | **Temp F** | **Inline pH**  | **Lab pH 77 F** | **Lab wt% KAc** |
|---------|----------|------------------|---------------|-------------------|------------|----------------|------------|------------|----------------|-----------------|-----------------|
| P-01    | 05/11    | 200              | 61.4          | 126.7             | off        | 12.0           | 1.52       | 130        | 10.18          | 10.52           | 50.0            |
| P-02    | 05/13    | 200              | 61.4          | 126.7             | off        | 12.0           | 1.52       | 130        | 8.6-11.9 swing | n/a             | 50.0            |
| P-03    | 05/15    | 200              | 61.4          | 126.8             | off        | 14.0           | 1.45       | 131        | 9.0-11.6 swing | n/a             | 49.5            |
| P-04    | 05/19    | 200              | 61.4          | 124.1             | 2.00       | 12.0           | 1.52       | 130        | 10.12          | 10.53           | 50.0            |
| P-05    | 05/21    | 200              | 61.4          | 124.1             | 1.90       | 12.0           | 1.40       | 132        | 9.63           | 9.98            | 50.0            |
| P-06    | 05/26    | 200              | 61.4          | 124.1             | 2.06       | 11.0           | 1.70       | 128        | 10.62          | 10.95           | 50.3            |
| P-07    | 05/28    | 200              | 61.4          | 124.1             | 2.00       | 12.0           | 1.52       | see 3      | see 3          | n/a             | n/a             |
| P-08    | 06/02    | 200              | 61.4          | 124.1             | 2.00       | 12.5           | 1.52       | 130        | 10.13          | 10.51           | 49.8            |
| P-09    | 06/04    | 100              | 30.7          | 62.1              | 2.00       | 6.0            | 0.53       | 130        | 10.14          | 10.49           | 49.9            |
| P-10    | 06/05    | 220              | 67.5          | 136.5             | 2.02       | 13.2           | 1.84       | 130        | 10.29          | 10.65           | 50.0            |
| P-11    | 06/09    | 200              | 61.4          | 124.1             | 1.96       | 12.0           | 1.52       | 130        | 9.94           | 10.29           | 50.0            |
| P-12    | 06/11    | 200              | 61.4          | 124.1             | 2.00       | 12.0           | 1.52       | 130        | 10.18          | 10.49           | 49.9            |
| P-13    | 06/12    | 200              | 61.4          | 124.1             | 2.00       | 12.0           | 1.52       | 130        | 10.16          | 10.52           | 49.9            |

P-11, P-12 and P-13 are the step tests (conditions shown are before the step). The logger files are in Pilot_step_tests_June2026.xlsx.

##### 3. What we learned

1.  pH cannot be held with one KOH valve. In P-02 and P-03 the main KOH valve was on pH control by itself and the smallest move it would make took pH across the whole window. With the main flow held in ratio to acid and only the trim pump on pH, it stayed within 0.1 all day. Trim never had to go outside 1 to 3%.

2.  The inline probe reads lower than the bench at running temperature. Use the table in LR-26-014 to go between the two.

3.  The magnetic flowmeter on the acid line never gave a reading. Glacial acid does not conduct. We put a Coriolis meter on it and it was fine. The magmeters on KOH and city water worked.

4.  In P-07 the recirculation pump tripped on overload with the feeds still on. The thermowell in the tank went from 130 to 143 F in 3 minutes before I shut the feeds. The temperature probe on the recirc line hardly moved because nothing was flowing past it.

5.  The tank level transmitter was a differential pressure cell. It shifted about 2 inches between startup on water and running on product. There is a light foam for the first 20 minutes, then none.

6.  pH probe: a general-purpose probe plugged at the reference junction in six days. The double junction, high-pH glass probe lasted the rest of the program with a weekly rinse and calibration. Product dries to a crust on anything left open to air.

7.  Density on the product draw tracked the bench strength within 0.2 wt% once it was corrected for temperature.

8.  Startup was always on a heel of finished product, recirculation and cooling first, then acid and KOH together.

## Pilot\_step\_tests\_June2026.xlsx

[Open the file](inputs/Pilot_step_tests_June2026.xlsx) · Excel workbook, 45 KB

**Sheet: ST-1 pH**

| ST-1  pH response to KOH trim, pilot neutralizer, 200 lb/h product |   |   |   |   |
|---|---|---|---|---|
| 06/09/2026, run P-11, Z. Begay. Main KOH held at 98.00% of lab ratio. Trim stepped 1.96 to 2.04% of lab ratio at 15 min. |   |   |   |   |
| Logger interval 30 s. Everything else in manual and held. |   |   |   |   |
| Clock | Elapsed, min | KOH trim, % of lab ratio | Inline pH (not corrected to 77 F) | Neutralizer temp, F |
| 2026-06-09 09:10 | 0 | 1.96 | 9.93 | 130 |
| 2026-06-09 09:10 | 0.5 | 1.96 | 9.94 | 129.9 |
| 2026-06-09 09:11 | 1 | 1.96 | 9.93 | 130 |
| 2026-06-09 09:11 | 1.5 | 1.96 | 9.93 | 130.1 |
| 2026-06-09 09:12 | 2 | 1.96 | 9.94 | 130 |
| 2026-06-09 09:12 | 2.5 | 1.96 | 9.93 | 129.9 |
| 2026-06-09 09:13 | 3 | 1.96 | 9.93 | 129.9 |
| 2026-06-09 09:13 | 3.5 | 1.96 | 9.93 | 129.9 |
| 2026-06-09 09:14 | 4 | 1.96 | 9.94 | 130 |
| 2026-06-09 09:14 | 4.5 | 1.96 | 9.95 | 130.1 |
| 2026-06-09 09:15 | 5 | 1.96 | 9.93 | 130.1 |
| 2026-06-09 09:15 | 5.5 | 1.96 | 9.95 | 130.2 |
| 2026-06-09 09:16 | 6 | 1.96 | 9.93 | 130.1 |
| 2026-06-09 09:16 | 6.5 | 1.96 | 9.94 | 130.1 |
| 2026-06-09 09:17 | 7 | 1.96 | 9.93 | 130.2 |
| 2026-06-09 09:17 | 7.5 | 1.96 | 9.95 | 130.4 |
| 2026-06-09 09:18 | 8 | 1.96 | 9.96 | 130.3 |
| 2026-06-09 09:18 | 8.5 | 1.96 | 9.96 | 130.3 |
| 2026-06-09 09:19 | 9 | 1.96 | 9.94 | 130.4 |
| 2026-06-09 09:19 | 9.5 | 1.96 | 9.94 | 130.4 |
| 2026-06-09 09:20 | 10 | 1.96 | 9.93 | 130.2 |
| 2026-06-09 09:20 | 10.5 | 1.96 | 9.91 | 130.2 |
| 2026-06-09 09:21 | 11 | 1.96 | 9.93 | 130.2 |
| 2026-06-09 09:21 | 11.5 | 1.96 | 9.93 | 130.2 |
| 2026-06-09 09:22 | 12 | 1.96 | 9.94 | 130.3 |
| 2026-06-09 09:22 | 12.5 | 1.96 | 9.94 | 130.2 |
| 2026-06-09 09:23 | 13 | 1.96 | 9.94 | 130.1 |
| 2026-06-09 09:23 | 13.5 | 1.96 | 9.94 | 130.1 |
| 2026-06-09 09:24 | 14 | 1.96 | 9.94 | 130.2 |
| 2026-06-09 09:24 | 14.5 | 1.96 | 9.93 | 130.2 |
| 2026-06-09 09:25 | 15 | 2.04 | 9.94 | 129.9 |
| 2026-06-09 09:25 | 15.5 | 2.04 | 9.91 | 130 |
| 2026-06-09 09:26 | 16 | 2.04 | 9.94 | 130.1 |
| 2026-06-09 09:26 | 16.5 | 2.04 | 9.92 | 129.8 |
| 2026-06-09 09:27 | 17 | 2.04 | 9.93 | 130 |
| 2026-06-09 09:27 | 17.5 | 2.04 | 9.94 | 130.2 |
| 2026-06-09 09:28 | 18 | 2.04 | 9.95 | 130.2 |
| 2026-06-09 09:28 | 18.5 | 2.04 | 9.93 | 130.2 |
| 2026-06-09 09:29 | 19 | 2.04 | 9.95 | 130.1 |
| 2026-06-09 09:29 | 19.5 | 2.04 | 9.97 | 130.1 |
| 2026-06-09 09:30 | 20 | 2.04 | 9.98 | 130.2 |
| 2026-06-09 09:30 | 20.5 | 2.04 | 9.98 | 130.1 |
| 2026-06-09 09:31 | 21 | 2.04 | 9.99 | 130.1 |
| 2026-06-09 09:31 | 21.5 | 2.04 | 9.99 | 130.1 |
| 2026-06-09 09:32 | 22 | 2.04 | 9.99 | 130 |
| 2026-06-09 09:32 | 22.5 | 2.04 | 10.01 | 130 |
| 2026-06-09 09:33 | 23 | 2.04 | 10.01 | 130 |
| 2026-06-09 09:33 | 23.5 | 2.04 | 10 | 129.9 |
| 2026-06-09 09:34 | 24 | 2.04 | 10.01 | 129.9 |
| 2026-06-09 09:34 | 24.5 | 2.04 | 10.04 | 129.9 |
| 2026-06-09 09:35 | 25 | 2.04 | 10.03 | 129.8 |
| 2026-06-09 09:35 | 25.5 | 2.04 | 10.03 | 129.7 |
| 2026-06-09 09:36 | 26 | 2.04 | 10.03 | 129.7 |
| 2026-06-09 09:36 | 26.5 | 2.04 | 10.05 | 129.6 |
| 2026-06-09 09:37 | 27 | 2.04 | 10.08 | 129.6 |
| 2026-06-09 09:37 | 27.5 | 2.04 | 10.07 | 129.6 |

… (295 more rows in the original file)

**Sheet: ST-2 strength**

| ST-2  Product density response to dilution water, pilot neutralizer, 200 lb/h product |   |   |   |   |
|---|---|---|---|---|
| 06/11/2026, run P-12, Z. Begay. Water stepped 12.0 to 15.0 lb/h at 15 min. Acid and KOH flows held. |   |   |   |   |
| Logger interval 30 s. Density and temperature are straight from the Coriolis meter on the product draw. |   |   |   |   |
| Clock | Elapsed, min | Dilution water, lb/h | Density, g/cm3 | Meter temp, F |
| 2026-06-11 08:45 | 0 | 12 | 1.258 | 130 |
| 2026-06-11 08:45 | 0.5 | 12 | 1.258 | 130 |
| 2026-06-11 08:46 | 1 | 12 | 1.2581 | 130 |
| 2026-06-11 08:46 | 1.5 | 12 | 1.2577 | 130.1 |
| 2026-06-11 08:47 | 2 | 12 | 1.2579 | 130.1 |
| 2026-06-11 08:47 | 2.5 | 12 | 1.2577 | 130.2 |
| 2026-06-11 08:48 | 3 | 12 | 1.2576 | 130.1 |
| 2026-06-11 08:48 | 3.5 | 12 | 1.258 | 130.1 |
| 2026-06-11 08:49 | 4 | 12 | 1.2579 | 130 |
| 2026-06-11 08:49 | 4.5 | 12 | 1.2578 | 130 |
| 2026-06-11 08:50 | 5 | 12 | 1.2582 | 129.9 |
| 2026-06-11 08:50 | 5.5 | 12 | 1.2579 | 130 |
| 2026-06-11 08:51 | 6 | 12 | 1.2578 | 129.9 |
| 2026-06-11 08:51 | 6.5 | 12 | 1.258 | 129.8 |
| 2026-06-11 08:52 | 7 | 12 | 1.2578 | 129.8 |
| 2026-06-11 08:52 | 7.5 | 12 | 1.2579 | 129.7 |
| 2026-06-11 08:53 | 8 | 12 | 1.258 | 129.7 |
| 2026-06-11 08:53 | 8.5 | 12 | 1.2578 | 129.8 |
| 2026-06-11 08:54 | 9 | 12 | 1.258 | 129.8 |
| 2026-06-11 08:54 | 9.5 | 12 | 1.258 | 129.9 |
| 2026-06-11 08:55 | 10 | 12 | 1.258 | 129.8 |
| 2026-06-11 08:55 | 10.5 | 12 | 1.2579 | 129.8 |
| 2026-06-11 08:56 | 11 | 12 | 1.2581 | 129.7 |
| 2026-06-11 08:56 | 11.5 | 12 | 1.2577 | 129.6 |
| 2026-06-11 08:57 | 12 | 12 | 1.258 | 129.8 |
| 2026-06-11 08:57 | 12.5 | 12 | 1.258 | 129.8 |
| 2026-06-11 08:58 | 13 | 12 | 1.2578 | 129.9 |
| 2026-06-11 08:58 | 13.5 | 12 | 1.2578 | 129.8 |
| 2026-06-11 08:59 | 14 | 12 | 1.2581 | 129.7 |
| 2026-06-11 08:59 | 14.5 | 12 | 1.2583 | 129.8 |
| 2026-06-11 09:00 | 15 | 15 | 1.258 | 129.7 |
| 2026-06-11 09:00 | 15.5 | 15 | 1.2579 | 129.6 |
| 2026-06-11 09:01 | 16 | 15 | 1.2581 | 129.6 |
| 2026-06-11 09:01 | 16.5 | 15 | 1.2585 | 129.6 |
| 2026-06-11 09:02 | 17 | 15 | 1.2581 | 129.7 |
| 2026-06-11 09:02 | 17.5 | 15 | 1.2578 | 129.7 |
| 2026-06-11 09:03 | 18 | 15 | 1.2583 | 129.5 |
| 2026-06-11 09:03 | 18.5 | 15 | 1.2582 | 129.5 |
| 2026-06-11 09:04 | 19 | 15 | 1.2581 | 129.4 |
| 2026-06-11 09:04 | 19.5 | 15 | 1.2579 | 129.3 |
| 2026-06-11 09:05 | 20 | 15 | 1.2579 | 129.2 |
| 2026-06-11 09:05 | 20.5 | 15 | 1.2577 | 129.4 |
| 2026-06-11 09:06 | 21 | 15 | 1.2575 | 129.5 |
| 2026-06-11 09:06 | 21.5 | 15 | 1.2579 | 129.5 |
| 2026-06-11 09:07 | 22 | 15 | 1.2578 | 129.5 |
| 2026-06-11 09:07 | 22.5 | 15 | 1.2573 | 129.6 |
| 2026-06-11 09:08 | 23 | 15 | 1.2575 | 129.6 |
| 2026-06-11 09:08 | 23.5 | 15 | 1.2574 | 129.7 |
| 2026-06-11 09:09 | 24 | 15 | 1.2571 | 129.7 |
| 2026-06-11 09:09 | 24.5 | 15 | 1.2572 | 129.8 |
| 2026-06-11 09:10 | 25 | 15 | 1.2571 | 130 |
| 2026-06-11 09:10 | 25.5 | 15 | 1.2569 | 130.2 |
| 2026-06-11 09:11 | 26 | 15 | 1.2568 | 130.1 |
| 2026-06-11 09:11 | 26.5 | 15 | 1.2568 | 130.1 |
| 2026-06-11 09:12 | 27 | 15 | 1.2567 | 130 |
| 2026-06-11 09:12 | 27.5 | 15 | 1.2567 | 130 |

… (295 more rows in the original file)

**Sheet: ST-3 temp**

| ST-3  Neutralizer temperature response to cooling water, pilot neutralizer, 200 lb/h product |   |   |   |
|---|---|---|---|
| 06/12/2026, run P-13, Z. Begay. Cooling water stepped 1.52 to 1.72 gpm at 10 min, back to 1.52 gpm at 70 min. |   |   |   |
| Logger interval 10 s. Cooling water supply held at 85 F with the tempering valve. |   |   |   |
| Clock | Elapsed, min | Cooling water, gpm | Neutralizer temp, F |
| 2026-06-12 10:00 | 0 | 1.52 | 130.02 |
| 2026-06-12 10:00 | 0.17 | 1.52 | 129.92 |
| 2026-06-12 10:00 | 0.33 | 1.52 | 130 |
| 2026-06-12 10:00 | 0.5 | 1.52 | 129.9 |
| 2026-06-12 10:00 | 0.67 | 1.52 | 129.92 |
| 2026-06-12 10:00 | 0.83 | 1.52 | 129.97 |
| 2026-06-12 10:01 | 1 | 1.52 | 129.84 |
| 2026-06-12 10:01 | 1.17 | 1.52 | 129.97 |
| 2026-06-12 10:01 | 1.33 | 1.52 | 130.07 |
| 2026-06-12 10:01 | 1.5 | 1.52 | 130.01 |
| 2026-06-12 10:01 | 1.67 | 1.52 | 130.01 |
| 2026-06-12 10:01 | 1.83 | 1.52 | 130.05 |
| 2026-06-12 10:02 | 2 | 1.52 | 130.02 |
| 2026-06-12 10:02 | 2.17 | 1.52 | 129.99 |
| 2026-06-12 10:02 | 2.33 | 1.52 | 130.02 |
| 2026-06-12 10:02 | 2.5 | 1.52 | 130.02 |
| 2026-06-12 10:02 | 2.67 | 1.52 | 130.07 |
| 2026-06-12 10:02 | 2.83 | 1.52 | 129.9 |
| 2026-06-12 10:03 | 3 | 1.52 | 129.94 |
| 2026-06-12 10:03 | 3.17 | 1.52 | 129.93 |
| 2026-06-12 10:03 | 3.33 | 1.52 | 129.92 |
| 2026-06-12 10:03 | 3.5 | 1.52 | 130.08 |
| 2026-06-12 10:03 | 3.67 | 1.52 | 130.08 |
| 2026-06-12 10:03 | 3.83 | 1.52 | 130.14 |
| 2026-06-12 10:04 | 4 | 1.52 | 130.03 |
| 2026-06-12 10:04 | 4.17 | 1.52 | 129.99 |
| 2026-06-12 10:04 | 4.33 | 1.52 | 129.91 |
| 2026-06-12 10:04 | 4.5 | 1.52 | 130.07 |
| 2026-06-12 10:04 | 4.67 | 1.52 | 130.06 |
| 2026-06-12 10:04 | 4.83 | 1.52 | 130.08 |
| 2026-06-12 10:05 | 5 | 1.52 | 130.06 |
| 2026-06-12 10:05 | 5.17 | 1.52 | 130.11 |
| 2026-06-12 10:05 | 5.33 | 1.52 | 129.95 |
| 2026-06-12 10:05 | 5.5 | 1.52 | 129.9 |
| 2026-06-12 10:05 | 5.67 | 1.52 | 129.97 |
| 2026-06-12 10:05 | 5.83 | 1.52 | 129.99 |
| 2026-06-12 10:06 | 6 | 1.52 | 130.13 |
| 2026-06-12 10:06 | 6.17 | 1.52 | 130.05 |
| 2026-06-12 10:06 | 6.33 | 1.52 | 130.13 |
| 2026-06-12 10:06 | 6.5 | 1.52 | 130.15 |
| 2026-06-12 10:06 | 6.67 | 1.52 | 130.09 |
| 2026-06-12 10:06 | 6.83 | 1.52 | 129.99 |
| 2026-06-12 10:07 | 7 | 1.52 | 130.2 |
| 2026-06-12 10:07 | 7.17 | 1.52 | 130.16 |
| 2026-06-12 10:07 | 7.33 | 1.52 | 129.96 |
| 2026-06-12 10:07 | 7.5 | 1.52 | 129.96 |
| 2026-06-12 10:07 | 7.67 | 1.52 | 130.12 |
| 2026-06-12 10:07 | 7.83 | 1.52 | 130.01 |
| 2026-06-12 10:08 | 8 | 1.52 | 130.06 |
| 2026-06-12 10:08 | 8.17 | 1.52 | 130.03 |
| 2026-06-12 10:08 | 8.33 | 1.52 | 130.09 |
| 2026-06-12 10:08 | 8.5 | 1.52 | 130.14 |
| 2026-06-12 10:08 | 8.67 | 1.52 | 130.11 |
| 2026-06-12 10:08 | 8.83 | 1.52 | 130.01 |
| 2026-06-12 10:09 | 9 | 1.52 | 130.25 |
| 2026-06-12 10:09 | 9.17 | 1.52 | 130.06 |

… (725 more rows in the original file)
