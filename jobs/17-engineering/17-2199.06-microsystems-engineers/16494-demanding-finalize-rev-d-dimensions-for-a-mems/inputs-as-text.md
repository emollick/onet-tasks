# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AFE212\_datasheet\_extract.pdf

[Open the file](inputs/AFE212_datasheet_extract.pdf) · PDF, 4 KB

```
DS212 rev F extract    Tamarack Analog
Page 1
TAMARACK ANALOG
AFE212 Differential Capacitance Front End
Data sheet DS212 rev F (extract, pages 1, 4, 5 and 7), September 2025
Description
The AFE212 reads a differential capacitive sensor and delivers a buffered analog voltage proportional to C1 - C2. The
carrier is applied between the common electrode (PM) and both fixed electrodes. Gain is set in two steps, a coarse
gain code and a fine trim, both stored in on-chip OTP at module calibration. OTP is programmed over the two-wire test
port and can be set per unit.
Table 1. Sensor interface
Parameter
Min
Typ
Max
Unit
Note
VMOD, carrier level at sensor
2.94
3.00
3.06
V
Equivalent dc value (rms of the carrier). Present
continuously on both sides whenever VDD is on.
Fixed, not programmable
Carrier frequency
250
kHz
Sensor capacitance per side, including
pads and routing
2.0
pF
Above this the integrator slews and noise is not
guaranteed
Static mismatch C1 - C2 that can be
nulled
±60
fF
4-bit offset DAC
Output swing about mid-supply
±1.35
V
VDD = 3.3 V
Table 2. Coarse gain and input noise
Input noise is the difference C1 - C2, 10 Hz to 2 kHz, guaranteed maximum at 25 C with sensor capacitance at or
below 2.0 pF per side.
Gain code
Gain (mV/fF)
Input noise, max (aF/rtHz)
0
1.0
0.62
1
1.5
0.55
2
2.0
0.50
3
3.0
0.45
4
4.0
0.41
5
6.0
0.39
6
8.0
0.37
7
12.0
0.37
Table 3. Fine trim
Parameter
Min
Max
Step
Fine trim multiplier (after coarse gain)
0.80
1.25
0.005
Offset null resolution
8 fF
Application notes
1. Overall transfer is sensor scale factor (fF/g) x coarse gain x fine trim. 2. Noise does not change with fine trim. 3. At
power-up the carrier ramps to full level in 40 µs. 4. Removing VDD removes the carrier from all sensor nodes within 2
ms. 5. The carrier is far above any mechanical resonance, so the sensor responds to its mean-square value.
```

## Fwd\_RE\_LC7\_RevC\_lot\_results.eml

[Open the file](inputs/Fwd_RE_LC7_RevC_lot_results.eml) · email, 3 KB

```
From: Delia Elliott <d.elliott@latahcreekseismic.com>
To: MEMS Design <mems@latahcreekseismic.com>
Date: Mon, 20 Jul 2026 07:52:10 -0700
Subject: Fwd: RE: LC7 Rev C lot results / Rev D

Thread so far, oldest at the bottom.

Delia

---------- Forwarded message ----------

From: Heather Harper <h.harper@latahcreekseismic.com>
To: Ama Nunez; Jessica Kowalski; Ryan Vega
Cc: Delia Elliott; Daniel Hussain
Date: Fri, 17 Jul 2026 15:20
Subject: RE: LC7 Rev C lot results / Rev D

From the field side: the two Rev C sondes we hung in the Placer Ridge
test hole on Tuesday are the quietest thing we have ever put in that
mine. Whatever you do to the springs, please do not give that up. And
nothing may change at the recorders. We have 340 of them down there set
for 200 mV/g and I am not sending a crew around with laptops.

Heather Harper
Field Systems

---

From: Ama Nunez <a.nunez@latahcreekseismic.com>
To: Jessica Kowalski; Ryan Vega
Cc: Delia Elliott; Daniel Hussain; Heather Harper
Date: Thu, 16 Jul 2026 11:04
Subject: RE: LC7 Rev C lot results / Rev D

If the springs get stiffer we lose scale factor. Easy to buy some of it back
in the gap. OMF allows a 2.0 trench, so take g1 from 2.8 down to 2.4 and we
get about a third more signal for the same displacement. Pull-in is nowhere
close in Caleb's sheet.

I can't help from the AFE end. VMOD is fixed, and the board is done.

Rev C modules are on gain code 4 for what it's worth.

Ama

---

From: Jessica Kowalski <j.kowalski@latahcreekseismic.com>
To: Ryan Vega; Ama Nunez
Cc: Delia Elliott; Daniel Hussain
Date: Wed, 15 Jul 2026 16:41
Subject: RE: LC7 Rev C lot results / Rev D

TR-0342 is out. 7 of 12 stuck on the stops at 500 g. I'd like the
anti-stiction coating on the Rev D lot (OMF OPT-A, $6,800 and two weeks).
Ryan, can you hold a slot for it?

Jessica

---

From: Ryan Vega <rvega@owyheemicrofab.com>
To: Jessica Kowalski; Ama Nunez
Cc: Delia Elliott
Date: Mon, 13 Jul 2026 09:15
Subject: LC7 Rev C lot results / Rev D

CD-SEM for L2607 attached. Gaps and fingers came in right about where they
always do. The springs lost about 0.7 total against drawn, which is why your
resonance is low. Simplest fix from where I sit: add 0.7 to the drawn spring
width, leave everything else alone, and you are back on target. One number
to change, and it is an easy check for us.

We have you down for the 24 July write. The lot itself was well behaved and
I expect the next one to look the same.

Ryan Vega
Process Integration, Owyhee Microfab
```

## L2607\_wafer\_probe.csv

[Open the file](inputs/L2607_wafer_probe.csv) · CSV table, 2 KB

| # Latah Creek Seismic - LC7 Rev C - lot L2607 - wafer-level probe 2026-07-10 - op: JK |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| # f0\_Hz: laser vibrometer | PM to both stators biased 1.0 Vdc | 50 mVac drive. Uncapped die | N2 backfill chamber at package pressure |   |   |   |   |   |   |   |
| # C1/C2: LCR 100 kHz at 0 V | raw. Open-pad structure on same wafers reads 0.412 pF per side (not subtracted) |   |   |   |   |   |   |   |   |   |
| # SF: d(C1-C2)/dg from +1 g / -1 g flip on the AFE212 eval card | VMOD on (3.00 V) |   |   |   |   |   |   |   |   |   |
| # t\_dev: device layer thickness | FTIR |   |   |   |   |   |   |   |   |   |
| wafer | site | x\_mm | y\_mm | t\_dev\_um | f0\_Hz | Q | C1\_raw\_pF | C2\_raw\_pF | SF\_fF\_per\_g | note |
| 1 | 1 | 0 | 0 | 25.16 | 2012 | 0.69 | 1.757 | 1.749 | 40.5 |   |
| 1 | 2 | 22 | 0 | 25.16 | 1947 | 0.67 | 1.74 | 1.737 | 42.6 |   |
| 1 | 3 | 0 | 22 | 25.11 | 1984 | 0.68 | 1.753 | 1.747 | 41.8 |   |
| 1 | 4 | -22 | 0 | 25.1 | 1925 | 0.67 | 1.742 | 1.74 | 43.8 |   |
| 1 | 5 | 0 | -22 | 25.1 | 1910 | 0.67 | 1.735 | 1.737 | 44.2 |   |
| 1 | 6 | 45 | 0 | 25.11 | 1892 | 0.67 | 1.748 | 1.74 | 45.3 |   |
| 1 | 7 | 0 | 45 | 25.19 | 1800 | 0.63 | 1.73 | 1.73 | 51.2 |   |
| 1 | 8 | -45 | 0 | 25.22 | 1946 | 0.7 | 1.754 | 1.747 | 42.4 |   |
| 1 | 9 | 0 | -45 | 25.14 | 1887 | 0.64 | 1.736 | 1.742 | 45.5 |   |
| 1 | 10 | 48 | 48 | 25.11 | 1675 | 0.59 | 1.72 | 1.718 | 59.2 |   |
| 1 | 11 | -48 | 48 | 25.24 | 1673 | 0.59 | 1.727 | 1.728 | 59.2 |   |
| 1 | 12 | -48 | -48 | 25.16 | 1710 | 0.59 | 1.722 | 1.724 | 56.0 |   |
| 1 | 13 | 48 | -48 | 25.19 | 1675 | 0.59 | 1.722 | 1.714 | 60.0 |   |
| 2 | 1 | 0 | 0 | 25.03 | 1929 | 0.67 | 1.735 | 1.736 | 43.6 |   |
| 2 | 2 | 22 | 0 | 24.95 | 1909 | 0.66 | 1.731 | 1.736 | 44.6 |   |
| 2 | 3 | 0 | 22 | 25.01 | 1828 | 0.63 | 1.721 | 1.731 | 48.1 |   |
| 2 | 4 | -22 | 0 | 24.96 | 1942 | 0.66 | 1.733 | 1.736 | 43.7 |   |
| 2 | 5 | 0 | -22 | 24.99 | 1897 | 0.66 | 1.735 | 1.728 | 44.4 | re-probed, contact on C2 first pass |
| 2 | 6 | 45 | 0 | 24.95 | 1825 | 0.64 | 1.725 | 1.723 | 49.3 |   |
| 2 | 7 | 0 | 45 | 25.01 | 1756 | 0.62 | 1.725 | 1.73 | 51.9 |   |
| 2 | 8 | -45 | 0 | 24.98 | 1840 | 0.65 | 1.727 | 1.721 | 47.9 |   |
| 2 | 9 | 0 | -45 | 25.08 | 1742 | 0.6 | 1.725 | 1.72 | 53.1 |   |
| 2 | 10 | 48 | 48 | 25.0 | 1634 | 0.55 | 1.706 | 1.705 | 61.5 |   |
| 2 | 11 | -48 | 48 | 24.98 | 1621 | 0.55 | 1.697 | 1.702 | 63.1 |   |
| 2 | 12 | -48 | -48 | 25.08 | 1646 | 0.55 | 1.714 | 1.712 | 62.1 |   |
| 2 | 13 | 48 | -48 | 25.05 | 1601 | 0.54 | 1.708 | 1.71 | 65.5 |   |
| 3 | 1 | 0 | 0 | 25.14 | 1909 | 0.65 | 1.738 | 1.739 | 44.6 |   |
| 3 | 2 | 22 | 0 | 25.14 | 1873 | 0.62 | 1.735 | 1.736 | 46.0 |   |
| 3 | 3 | 0 | 22 | 25.16 | 1888 | 0.66 | 1.745 | 1.74 | 44.9 |   |
| 3 | 4 | -22 | 0 | 25.13 | 1850 | 0.64 | 1.74 | 1.736 | 47.5 |   |
| 3 | 5 | 0 | -22 | 25.09 | 1913 | 0.66 | 1.738 | 1.738 | 43.7 |   |
| 3 | 6 | 45 | 0 | 25.14 | 1731 | 0.57 | 1.725 | 1.718 | 55.4 |   |
| 3 | 7 | 0 | 45 | 25.15 | 1789 | 0.64 | 1.727 | 1.726 | 52.2 |   |
| 3 | 8 | -45 | 0 | 25.08 | 1760 | 0.62 | 1.721 | 1.719 | 52.7 |   |
| 3 | 9 | 0 | -45 | 25.13 | 1780 | 0.64 | 1.726 | 1.732 | 52.0 |   |
| 3 | 10 | 48 | 48 | 25.1 | 1580 | 0.55 | 1.701 | 1.707 | 67.4 |   |
| 3 | 11 | -48 | 48 | 25.15 | 1597 | 0.55 | 1.704 | 1.707 | 65.1 |   |
| 3 | 12 | -48 | -48 | 25.1 | 1582 | 0.55 | 1.707 | 1.704 | 67.0 |   |
| 3 | 13 | 48 | -48 | 25.16 | 1506 | 0.53 | 1.701 | 1.71 | 75.5 |   |

## LC7-DWG-011\_RevC\_plan\_view.pdf

[Open the file](inputs/LC7-DWG-011_RevC_plan_view.pdf) · PDF, 58 KB

```
--- page 1 of 2 ---
−1000
−750
−500
−250
0
250
500
750
1000
−1000
−750
−500
−250
0
250
500
750
1000
PM plate (moving mass)
1,252.8 x 800
PM anchor
PM anchor
C1 bank, 32 finger pairs
C2 bank, 32 finger pairs
C1 bank, 32 finger pairs
C2 bank, 32 finger pairs
Folded spring
FLD (handle potential)
Folded spring
FLD (handle potential)
Folded spring
FLD (handle potential)
Folded spring
FLD (handle potential)
Full die. Sense axis = x. Hatched = METAL1. White squares = release holes (8 x 8)
LC7-DWG-011 Rev C   LC7 accelerometer die, DEVICE layer plan view   C. Fernandez 2026-05-11   Drawn dimensions, micrometres   Sheet 1 of 2
Latah Creek Seismic, Inc., Spokane WA

--- page 2 of 2 ---
600
650
700
750
800
850
0
100
200
300
400
outer beam 3.6
inner beam 3.6
fold gap 20
plate to beam 30
beam to field 40
beam length 300
truss 20
FLD
PM tab
PM anchor
stop bumps
A. Upper right spring bay
30
40
50
60
70
395
400
405
410
415
420
425
430
435
440
g1 2.8
g2 8.0
finger 4.0
pitch 18.8
PM finger
C1 finger
tip gap 15
B. Sense fingers, C1 bank, at the plate edge
650
655
660
665
670
675
680
685
690
15
20
25
30
35
40
45
stop gap 2.0
12
PM tab
PM anchor
C. Stop bump, upper, right side
Details, right-hand side. The other three corners are mirror images
LC7-DWG-011 Rev C   LC7 accelerometer die, DEVICE layer plan view   C. Fernandez 2026-05-11   Drawn dimensions, micrometres   Sheet 2 of 2
Latah Creek Seismic, Inc., Spokane WA
```

## LC7\_RevC\_design\_calc.xlsx

[Open the file](inputs/LC7_RevC_design_calc.xlsx) · Excel workbook, 41 KB

**Sheet: Inputs**

| LC7 Rev C design calc |   |   |   |
|---|---|---|---|
| C. Fernandez | 2026-04-29 |   |   |
| Parameter | Value | Unit | Source |
| Beam width, drawn | 3.6 | um | layout |
| Beam length, drawn | 300 | um | layout |
| Device thickness | 25 | um | OMF-DR-025 |
| Young's modulus | 160 | GPa | Rev A sheet |
| Density | 2330 | kg/m3 |   |
| Plate width (x) | 1252.8 | um | layout |
| Plate height (y) | 800 | um | layout |
| Tab area, total | 8064 | um2 | 2 tabs, 33.6 x 120 |
| Release hole side | 8 | um | layout |
| Release holes, count | 1313 |   | layout |
| Finger width | 4 | um | layout |
| Finger length | 215 | um | layout |
| Finger overlap | 200 | um | layout |
| Fingers per bank | 32 |   | layout, 4 banks, 2 banks per side |
| Sense gap g1 | 2.8 | um | layout |
| Back gap g2 | 8 | um | layout |
| Stop gap | 2 | um | layout |
| VMOD | 3 | V | AFE212 |
| eps0 | 0 | F/m |   |
| g | 9.8066 | m/s2 |   |

**Sheet: Calc**

| Quantity | Value | Unit | Note |
|---|---|---|---|
| Plate area | 926272 | um2 | less holes |
| Finger area | 110080 | um2 | moving fingers only |
| Moving mass | 0 | kg | springs and trusses neglected |
| Spring constant, one corner | 3.456 | N/m | two guided beams in series |
| Spring constant, total | 13.824 | N/m | four corners in parallel |
| Resonance | 2408.44 | Hz | target 2,350 |
| Electrode area per side | 0 | m2 | two banks |
| C per side | 1.366 | pF | no pads, no fringe |
| dC/dx, both sides | 0 | F/m |   |
| Displacement at 1 g | 42.8243 | nm |   |
| Scale factor | 27.1607 | fF/g |   |
| Static pull-in, parallel plate | 5.6334 | V | OK if &gt; 1.5 x VMOD |
| Pull-in / VMOD | 1.8778 |   |   |

**Sheet: Notes**

| Date | Note |
|---|---|
| 2026-02-11 | Moved springs to fold spacing 20 to keep the trusses easy to see in the prober. No electrical effect. |
| 2026-03-04 | g1 at 2.8, stop at 2.0. 0.8 between stop and finger contact. |
| 2026-04-20 | Checked with H. Harper: 32 pairs per bank is enough for noise. |
| 2026-04-29 | Released to layout. Resonance a bit above target, fine for a first lot. |
| 2026-05-11 | Layout sent to OMF. Lot L2607. |

## LC7\_RevC\_layout.dxf

[Open the file](inputs/LC7_RevC_layout.dxf) · CAD drawing (DXF), 293 KB

```
Drawing with 1,633 objects on the layers 0, Defpoints, DIE_OUTLINE, SOI_DEVICE, SOI_HOLES, METAL1, TEXT_NONMASK
Text in the drawing:
PM
FLD
C1
FLD
C2
PM
FLD
C2
FLD
C1
LC7 ACCEL DIE - LATAH CREEK SEISMIC
Rev C  2026-05-11  UNITS um  SOI_DEVICE = silicon kept, overlapping shapes merge  SOI_HOLES = etched
```

## OMF-DR-025\_SOI25\_design\_rules\_v3.2.pdf

[Open the file](inputs/OMF-DR-025_SOI25_design_rules_v3.2.pdf) · PDF, 8 KB

```
--- page 1 of 2 ---
OMF-DR-025 v3.2    Owyhee Microfab, Boise ID    Confidential
Page 1
OWYHEE MICROFAB
SOI25 Process: Design Rules and Mask Data Guide
Document OMF-DR-025, version 3.2, effective 2 March 2026. Owyhee Microfab, Boise, Idaho. Customer use under
NDA.
1. Process summary
SOI25 is a multi-customer process for lateral (in-plane) microstructures in a thick single-crystal device layer on 150
mm SOI. Four reticles: DEVICE (layers SOI_DEVICE and SOI_HOLES), METAL1, PAD and CAPSEAL. Structures
are defined by one through-layer DRIE step that stops on the buried oxide, then freed by timed vapor HF from the front
side. There is no backside etch.
Item
Value
Notes
Device layer
25.0 ± 0.5 µm, p-type, 0.01-0.02 ohm-cm
(100) silicon. Primary flat is <110>. Die x axis runs parallel to
the flat, die y axis perpendicular to it.
Buried oxide
2.0 ± 0.1 µm
Handle
500 µm, n-type
Reached through FLD contacts. FLD silicon is at handle
potential.
Metal
20 nm Cr / 500 nm Au
Lift-off before DRIE. Not allowed on released silicon.
Release
Vapor HF, timed
Undercut 18 ± 2 µm laterally from every etched edge.
Cap
Glass frit, N2 backfill 0.05-1 atm
Backfill pressure set by customer at order.
2. Sequence
Step
Module
Remark
10
Incoming SOI, thickness map by FTIR
Map supplied with lot
20
METAL1 lift-off
1x stepper, overlay to DEVICE ±0.4 µm
30
DEVICE lithography
5x stepper, 0.05 µm address grid
40
DRIE, switched SF6/C4F8
One recipe for all customers. Etch time is set so the narrowest allowed
trench clears everywhere on the wafer, with fixed overetch
50
Strip, polymer clean
60
CD-SEM
Five-micron line/trench structures (LT-5.0) and requested product
features
70
Vapor HF release
Timed
80
Cap, dice, inspect
3. DEVICE layer rules
All dimensions are drawn dimensions. A violation holds the lot until a waiver is signed. Waivers are not given for
DEV.1, REL.1 or REL.2.
Rule
Description
Limit (µm)
GRID.1
Vertex address grid, all layers
0.05
DEV.1
Minimum trench width, any two device silicon edges
2.0
DEV.2
Minimum silicon line width
3.0
DEV.3
Spacing between a suspended flexure and any neighbouring silicon, other than where the
flexure joins
≥ 4.0
DEV.4
Isolation trench between anchored silicon on different nets
≥ 8.0
DEV.5
Length to width of a clamped-free finger
≤ 55
DEV.6
Minimum release hole, side
5.0

--- page 2 of 2 ---
OMF-DR-025 v3.2    Owyhee Microfab, Boise ID    Confidential
Page 2
Rule
Description
Limit (µm)
REL.1
Silicon that must release: no point further than this from an etched edge
15
REL.2
Silicon that must stay anchored: minimum width in both directions
50
MET.1
METAL1 enclosed by anchored DEVICE silicon
≥ 10.0
MET.2
Minimum METAL1 width / space
10 / 10
DIE.1
DEVICE silicon to die outline
≥ 50
4. What the etch does to drawn dimensions
Silicon lines finish narrower than drawn and trenches finish wider. The typical loss is 0.15 µm per edge, measured as
the average of top and bottom width, for general layout in the 2 to 4 µm range. Loss and sidewall profile depend on
trench width and on the surrounding open area. OMF does not correct customer data for this and applies no global
bias: the reticle is written exactly as supplied. Measured results for each lot are delivered as a CD-SEM export.
Parameter
Typical
Comment
Edge loss, average of top and bottom
0.15 per edge
General guidance only. Use lot data for critical
dimensions
Lot to lot repeat of the lot mean
± 0.01 per edge
Last 14 lots
Within-wafer pattern
Radial, more loss toward the
edge
Sidewall angle
89.4 to 89.95 deg
Trench dependent
Scallop
< 60 nm p-p
5. Mask data submission
Submit DXF (R2010 or later) or GDSII. Units micrometres. Closed polylines only; no splines, hatches or open paths.
Overlapping shapes on one layer are merged at fracture. SOI_DEVICE is drawn as silicon that remains. SOI_HOLES
is drawn as silicon removed and is subtracted from SOI_DEVICE. Shapes on TEXT_NONMASK and DIE_OUTLINE
are ignored. Keep the layer names of the previous revision when only one reticle is re-cut.
A re-cut of a single reticle must register to the reticles already in house. Origin is die centre. Reticle write slot closes at
noon Mountain time on the date in the quote. Data received later moves to the next slot, normally six weeks.
6. Options
Code
Option
Adder
Lead time
OPT-A
Anti-stiction monolayer (vapor, after release)
$6,800 per lot
+2 weeks
OPT-B
Dimples on the buried oxide side, extra reticle
$11,400 NRE
+5 weeks
OPT-C
Device layer 25.0 ± 0.25 µm, selected wafers
$2,150 per lot
none
OPT-D
CD-SEM on up to 12 extra product features
$900 per lot
none
7. Revision record
Version
Date
Change
3.2
2 Mar 2026
DEV.3 raised from 3.0 to 4.0. Option prices updated
3.1
18 Aug 2025
REL.2 raised from 40 to 50
3.0
6 Jan 2025
5x stepper for DEVICE, grid 0.05
```

## OMF\_L2607\_CD-SEM.csv

[Open the file](inputs/OMF_L2607_CD-SEM.csv) · CSV table, 19 KB

| # Owyhee Microfab - CD-SEM export - lot L2607 - process SOI25 - customer LCS - device LC7 Rev C (DEVICE layer etch) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| # LT-5.0 = line/trench qualification structure: 5.00 um drawn line with the same drawn trench on both sides |   |   |   |   |   |   |   |   |   |   |   |
| # cd\_top at wafer surface | cd\_bot 1 um above BOX. Sidewall straight between the two within 0.03 um. All values um. Repeatability 0.008 (1 s) |   |   |   |   |   |   |   |   |   |   |
| # SPR/FINGER/GAP/REL rows are on the LC7 product die at the same site. Site x/y from wafer centre in mm | flat down |   |   |   |   |   |   |   |   |   |   |
| date | wafer | site | x\_mm | y\_mm | structure | type | drawn\_um | trench\_each\_side\_um | cd\_top\_um | cd\_bot\_um | note |
| 2026-07-07 | 1 | 1 | 0 | 0 | LT-5.0 | line | 5.0 | 2.0 | 4.802 | 4.764 |   |
| 2026-07-07 | 1 | 1 | 0 | 0 | LT-5.0 | line | 5.0 | 3.0 | 4.788 | 4.741 |   |
| 2026-07-07 | 1 | 1 | 0 | 0 | LT-5.0 | line | 5.0 | 5.0 | 4.779 | 4.697 |   |
| 2026-07-07 | 1 | 1 | 0 | 0 | LT-5.0 | line | 5.0 | 8.0 | 4.789 | 4.627 |   |
| 2026-07-07 | 1 | 1 | 0 | 0 | LT-5.0 | line | 5.0 | 12.0 | 4.773 | 4.502 |   |
| 2026-07-07 | 1 | 1 | 0 | 0 | LT-5.0 | line | 5.0 | 20.0 | 4.788 | 4.392 |   |
| 2026-07-07 | 1 | 1 | 0 | 0 | LT-5.0 | line | 5.0 | 40.0 | 4.684 | 4.199 |   |
| 2026-07-07 | 1 | 1 | 0 | 0 | SPR-OUTER | line | 3.6 |   | 3.353 | 2.913 |   |
| 2026-07-07 | 1 | 1 | 0 | 0 | SPR-INNER | line | 3.6 |   | 3.366 | 2.956 |   |
| 2026-07-07 | 1 | 1 | 0 | 0 | FINGER | line | 4.0 |   | 3.789 | 3.686 |   |
| 2026-07-07 | 1 | 1 | 0 | 0 | GAP-SENSE | trench | 2.8 |   | 3.005 | 3.051 |   |
| 2026-07-07 | 1 | 1 | 0 | 0 | GAP-STOP | trench | 2.0 |   | 2.196 | 2.232 |   |
| 2026-07-07 | 1 | 1 | 0 | 0 | REL-HOLE | trench | 8.0 |   | 8.208 | 8.368 |   |
| 2026-07-07 | 1 | 2 | 22 | 0 | LT-5.0 | line | 5.0 | 2.0 | 4.789 | 4.754 |   |
| 2026-07-07 | 1 | 2 | 22 | 0 | LT-5.0 | line | 5.0 | 3.0 | 4.764 | 4.718 |   |
| 2026-07-07 | 1 | 2 | 22 | 0 | LT-5.0 | line | 5.0 | 5.0 | 4.774 | 4.688 |   |
| 2026-07-07 | 1 | 2 | 22 | 0 | LT-5.0 | line | 5.0 | 8.0 | 4.757 | 4.592 |   |
| 2026-07-07 | 1 | 2 | 22 | 0 | LT-5.0 | line | 5.0 | 12.0 | 4.734 | 4.475 |   |
| 2026-07-07 | 1 | 2 | 22 | 0 | LT-5.0 | line | 5.0 | 20.0 | 4.724 | 4.322 |   |
| 2026-07-07 | 1 | 2 | 22 | 0 | LT-5.0 | line | 5.0 | 40.0 | 4.703 | 4.175 |   |
| 2026-07-07 | 1 | 3 | 0 | 22 | LT-5.0 | line | 5.0 | 2.0 | 4.791 | 4.752 |   |
| 2026-07-07 | 1 | 3 | 0 | 22 | LT-5.0 | line | 5.0 | 3.0 | 4.78 | 4.73 |   |
| 2026-07-07 | 1 | 3 | 0 | 22 | LT-5.0 | line | 5.0 | 5.0 | 4.778 | 4.691 |   |
| 2026-07-07 | 1 | 3 | 0 | 22 | LT-5.0 | line | 5.0 | 8.0 | 4.789 | 4.624 |   |
| 2026-07-07 | 1 | 3 | 0 | 22 | LT-5.0 | line | 5.0 | 12.0 | 4.733 | 4.463 |   |
| 2026-07-07 | 1 | 3 | 0 | 22 | LT-5.0 | line | 5.0 | 20.0 | 4.714 | 4.349 |   |
| 2026-07-07 | 1 | 3 | 0 | 22 | LT-5.0 | line | 5.0 | 40.0 | 4.66 | 4.186 |   |
| 2026-07-07 | 1 | 3 | 0 | 22 | SPR-OUTER | line | 3.6 |   | 3.312 | 2.872 |   |
| 2026-07-07 | 1 | 3 | 0 | 22 | SPR-INNER | line | 3.6 |   | 3.334 | 2.924 |   |
| 2026-07-07 | 1 | 3 | 0 | 22 | FINGER | line | 4.0 |   | 3.79 | 3.687 |   |
| 2026-07-07 | 1 | 3 | 0 | 22 | GAP-SENSE | trench | 2.8 |   | 3.012 | 3.058 |   |
| 2026-07-07 | 1 | 3 | 0 | 22 | GAP-STOP | trench | 2.0 |   | 2.211 | 2.247 |   |
| 2026-07-07 | 1 | 3 | 0 | 22 | REL-HOLE | trench | 8.0 |   | 8.236 | 8.396 |   |
| 2026-07-07 | 1 | 4 | -22 | 0 | LT-5.0 | line | 5.0 | 2.0 | 4.787 | 4.754 |   |
| 2026-07-07 | 1 | 4 | -22 | 0 | LT-5.0 | line | 5.0 | 3.0 | 4.768 | 4.719 |   |
| 2026-07-07 | 1 | 4 | -22 | 0 | LT-5.0 | line | 5.0 | 5.0 | 4.755 | 4.668 |   |
| 2026-07-07 | 1 | 4 | -22 | 0 | LT-5.0 | line | 5.0 | 8.0 | 4.746 | 4.58 |   |
| 2026-07-07 | 1 | 4 | -22 | 0 | LT-5.0 | line | 5.0 | 12.0 | 4.718 | 4.475 |   |
| 2026-07-07 | 1 | 4 | -22 | 0 | LT-5.0 | line | 5.0 | 20.0 | 4.663 | 4.301 |   |
| 2026-07-07 | 1 | 4 | -22 | 0 | LT-5.0 | line | 5.0 | 40.0 | 4.655 | 4.174 |   |
| 2026-07-07 | 1 | 5 | 0 | -22 | LT-5.0 | line | 5.0 | 2.0 | 4.777 | 4.743 |   |
| 2026-07-07 | 1 | 5 | 0 | -22 | LT-5.0 | line | 5.0 | 3.0 | 4.763 | 4.717 |   |
| 2026-07-07 | 1 | 5 | 0 | -22 | LT-5.0 | line | 5.0 | 5.0 | 4.76 | 4.664 |   |
| 2026-07-07 | 1 | 5 | 0 | -22 | LT-5.0 | line | 5.0 | 8.0 | 4.75 | 4.584 |   |
| 2026-07-07 | 1 | 5 | 0 | -22 | LT-5.0 | line | 5.0 | 12.0 | 4.73 | 4.483 |   |
| 2026-07-07 | 1 | 5 | 0 | -22 | LT-5.0 | line | 5.0 | 20.0 | 4.681 | 4.297 |   |
| 2026-07-07 | 1 | 5 | 0 | -22 | LT-5.0 | line | 5.0 | 40.0 | 4.639 | 4.16 |   |
| 2026-07-07 | 1 | 6 | 45 | 0 | LT-5.0 | line | 5.0 | 2.0 | 4.785 | 4.748 |   |
| 2026-07-07 | 1 | 6 | 45 | 0 | LT-5.0 | line | 5.0 | 3.0 | 4.761 | 4.715 |   |
| 2026-07-07 | 1 | 6 | 45 | 0 | LT-5.0 | line | 5.0 | 5.0 | 4.736 | 4.653 |   |
| 2026-07-07 | 1 | 6 | 45 | 0 | LT-5.0 | line | 5.0 | 8.0 | 4.748 | 4.592 |   |
| 2026-07-07 | 1 | 6 | 45 | 0 | LT-5.0 | line | 5.0 | 12.0 | 4.702 | 4.45 |   |
| 2026-07-07 | 1 | 6 | 45 | 0 | LT-5.0 | line | 5.0 | 20.0 | 4.626 | 4.262 |   |
| 2026-07-07 | 1 | 6 | 45 | 0 | LT-5.0 | line | 5.0 | 40.0 | 4.498 | 4.0 |   |
| 2026-07-07 | 1 | 7 | 0 | 45 | LT-5.0 | line | 5.0 | 2.0 | 4.761 | 4.723 |   |

… (292 more rows in the original file)

## REQ-004\_LC7\_RevD\_requirements\_r4.docx

[Open the file](inputs/REQ-004_LC7_RevD_requirements_r4.docx) · Word document, 38 KB

#### LC7 Accelerometer Die: Rev D Requirements

REQ-004, revision 4, 16 July 2026. Owner: Daniel Hussain. Latah Creek Seismic, Inc., Spokane, WA.

##### 1. Use

LC7 is the sensing die in the DeepTrace borehole sonde. Sondes are grouted into drill holes around active stopes and record rock bursts and blasting at close range. Once grouted they cannot be recovered or serviced. One die measures one axis (die x).

##### 2. Performance

| **Item** | **Requirement**                                                                                                                           | **Why / where it comes from**                                                                                                                         |
|----------|-------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|
| R1       | Resonance 2,350 ± 200 Hz with the front end running                                                                                       | The network deconvolves every channel with one common response. A die outside the band puts event magnitudes off by more than 0.1. Rev C missed this. |
| R2       | Electronics noise referred to input ≤ 15 µg/√Hz, every die shipped                                                                        | Smallest events the Placer Ridge contract pays for. Electronics part only. The gas damping part is handled through the backfill.                      |
| R3       | Module output 200 mV/g ± 1% after calibration, ± 5 g range                                                                                | Recorder input. 340 recorders are installed underground with this value in firmware.                                                                  |
| R4       | 500 g, 0.5 ms half sine, every axis and direction, front end running. Output back within 1% of pre-shock value inside 1 s, no power cycle | Development rounds. Power to a string cannot be cycled per sonde.                                                                                     |
| R5       | Sense scale factor 45 fF/g or better at the die, d(C1 − C2)/dg                                                                            | Carried over from the Rev C lot median at H. Harper’s request, so that nothing changes for the installed recorders.                                   |
| R6       | Static pull-in at least 1.5 × VMOD                                                                                                        | Carried over from Rev A                                                                                                                               |
| R7       | Sensor capacitance within the AFE212 limit                                                                                                | Same AFE, same board                                                                                                                                  |

##### 3. Where the limits apply

R1, R2 and R4 apply to every die in the process window. For Rev D the window is the DEVICE edge loss measured on lot L2607, lot mean ± 3σ over all sites, with the device layer at 25.0 ± 0.5 µm. OMF runs the same recipe and tool for Rev D.

##### 4. What may change

| **Held for Rev D**                                                                                                                                         | **Open**                                                                                                     |
|------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------|
| METAL1, PAD and CAPSEAL reticles. They are in house at OMF and are not being re-cut. Die size, pad positions and everything on METAL1 stay where they are. | Spring beam width and length, and the silicon around the springs (anchor, field, plate edge, truss position) |
| Plate height (800 µm), finger length (215 µm), finger overlap (200 µm) and finger width (4.0 µm)                                                           | Plate width, number of fingers, sense gap and back gap                                                       |
| Four-corner folded springs, one fold each, PM anchors on the die x axis                                                                                    | Stop gap, release hole size and spacing                                                                      |
| AFE212, board, cap and package                                                                                                                             | AFE212 gain code and trim, which are set at module calibration                                               |

##### 5. Schedule

One DEVICE reticle re-cut is budgeted (\$7,900, OMF quote Q-26-118). The write slot closes noon Mountain time, Friday 24 July 2026. The next slot is 4 September. Placer Ridge takes delivery of 60 sondes in December and the Rev D lot has to start in August to make that.

##### Revisions

| **Rev** | **Date**    | **Change**                                                                 |
|---------|-------------|----------------------------------------------------------------------------|
| 4       | 16 Jul 2026 | R5 added. R4 wording: front end running. Window in section 3 tied to L2607 |
| 3       | 12 Jan 2026 | R1 band widened from ± 150 Hz                                              |
| 2       | 3 Sep 2025  | First single-crystal version (Rev C)                                       |
| 1       | 14 Nov 2024 | Rev A polysilicon die                                                      |

## TR-0342\_RevC\_powered\_shock.pdf

[Open the file](inputs/TR-0342_RevC_powered_shock.pdf) · PDF, 5 KB

```
TR-0342    Latah Creek Seismic, Inc., Spokane WA
Page 1
LATAH CREEK SEISMIC, INC.
TR-0342 LC7 Rev C Powered Shock Test
Author: Jessica Kowalski. Test dates 13-14 July 2026. Lot L2607, units C-01 to C-12.
Purpose
Check LC7 Rev C against REQ-004 item R4: 500 g, 0.5 ms half sine, each axis in both directions, with the front end
running. Twelve die from L2607 were bonded into standard ceramic carriers on AFE212 eval cards. Die were picked
to cover the f0 range seen at wafer probe.
Setup
Lansmont-type drop table with a 1-inch programmer, reference accelerometer S/N 20881 (cal due 11/2026). VDD 3.3
V, VMOD measured 3.00 V at the sensor pins. Output logged at 50 kS/s. Three events per direction. Sensors were at
22 C, package backfill nominal. Pulse as recorded 488-521 g, 0.48-0.53 ms.
Results
Unit
Wafer/site
f0 at 1 V
(Hz)
SF
before
(fF/g)
±y, ±z
+x
-x
Output after event
After power
cycle, SF change
C-01
W1/1
2,012
40.5
ok
ok
ok
Settled in < 10 ms
n/a, -0.2%
C-02
W2/12
1,646
62.1
ok
LATCH
ok
Railed until power removed
+0.3%
C-03
W1/12
1,710
56.0
ok
ok
LATCH
Railed until power removed
-0.4%
C-04
W3/13
1,506
75.5
ok
LATCH
ok
Railed until power removed
-0.6%
C-05
W1/7
1,800
51.2
ok
LATCH
LATCH
Railed 20 min, power
removed
+0.5%
C-06
W2/7
1,756
51.9
ok
LATCH
ok
Railed until power removed
-0.3%
C-07
W1/2
1,947
42.6
ok
ok
ok
Settled in < 10 ms
n/a, +0.0%
C-08
W2/8
1,840
47.9
ok
ok
LATCH
Railed until power removed
+0.3%
C-09
W1/6
1,892
45.3
ok
ok
ok
Settled in < 10 ms
n/a, +0.3%
C-10
W1/5
1,910
44.2
ok
ok
ok
Settled in < 10 ms
n/a, -0.2%
C-11
W2/13
1,601
65.5
ok
LATCH
ok
Railed until power removed
+0.4%
C-12
W3/3
1,888
44.9
ok
ok
ok
Settled in < 10 ms
n/a, +0.2%
Seven of twelve units latched at least once, always on an x-axis event. In each case the output went to the rail and
stayed there. Tapping the carrier did not free them. All seven came back when VDD was removed and restored, with
scale factor within 1% of the starting value. No cracks seen at 50x.
Three spare die (W2/4, W3/7, W3/11) were dropped the same way on the x axis with no power applied, as a fixture
check before the run. They measured normally afterwards.
Two units (C-04, C-11) were looked at under the vibrometer while latched. The mass sits against the stop bumps on
one side. The sense fingers are close but do not touch, and C1-PM and C2-PM leakage stays below 1 nA.
Conclusion
Rev C does not meet R4. The mass sticks to the stops after x-axis shock. Recommend treating as stop stiction:
anti-stiction coating (OMF OPT-A) on the next lot, or dimples if budget allows. Cracking is not a concern at this level.
Distribution: D. Elliott, D. Hussain, A. Nunez.
```
