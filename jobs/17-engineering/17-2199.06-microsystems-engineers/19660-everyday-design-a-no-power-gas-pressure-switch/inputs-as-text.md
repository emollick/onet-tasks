# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CM-SG1\_design\_guide\_rev4.1.pdf

[Open the file](inputs/CM-SG1_design_guide_rev4.1.pdf) · PDF, 130 KB

```
--- page 1 of 2 ---
Cedar Mesa Microfabrication  |  CM-SG1 Design Guide Rev 4.1  |  Released to customers under NDA
Page 1
CM-SG1 Silicon-on-Glass Sensor Process
Design guide Rev 4.1, February 2026. Customer contact: Raymond Hunter, process integration.
1. Process overview
CM-SG1 builds clamped silicon diaphragms over a shallow glass recess. The diaphragm is the device
layer of an SOI wafer. A deep etch through the handle, stopping on the buried oxide, sets its outline.
The glass carries the fixed contacts, leads and pads. Anodic bonding joins the two wafers, and the
silicon is then sawn back to expose the pad shelf.
Figure 1. Section through one element and the pad shelf. Not to scale.
2. Process flow
Step
Operation
Sets
1
SOI wafer in, device layer p-type (100), 0.01 to 0.02 ohm·cm
Diaphragm thickness
2
Sputter and pattern AuNi5 on device layer, 60 µm disc at each diaphragm
center
Moving contact
3
Etch recess and lead channels in glass
Contact gap
4
Sputter and pattern AuNi5 leads, pads and 40 µm contact bump
Fixed contact
5
Anodic bond, silicon to glass, 350 °C
6
Deep reactive ion etch of handle, stop on oxide; oxide stripped in cavity
Cavity radius
7
Saw silicon over pad shelf, then dice glass
Die outline
3. Stock wafers and gap depths
Item
Stock values
Tolerance
SOI device layer thickness
5, 10, 15 or 25 µm
±0.4 µm
Contact gap, metal to metal, after both metals
1.0, 1.5, 2.0 or 3.0 µm
±0.15 µm
Handle thickness
400 µm
±10 µm
Any wafer may be combined with any gap depth. One gap depth per glass wafer. Other values need a
custom run with a 14-week lead time.
The recess floor around the bump sits 0.6 µm below the top of the fixed contact. Past the contact point,
the diaphragm rests on the floor and is supported there. The floor carries stop dimples, so diaphragms
release cleanly.

--- page 2 of 2 ---
Cedar Mesa Microfabrication  |  CM-SG1 Design Guide Rev 4.1  |  Released to customers under NDA
Page 2
4. Dimensional control
Feature
Bias, as built minus drawn
Tolerance
Cavity radius (handle etch)
+5 µm
±6 µm
Recess radius (glass etch)
0, compensated at mask
±3 µm
Alignment, silicon to glass
0
±5 µm
All tolerances in this guide are 3-sigma limits, wafer to wafer and within wafer combined.
5. Material data for design
Property
Value
Note
Young's modulus, diaphragm in
bending
160 GPa ±2%
Use with Poisson ratio below. Fits our circular
test diaphragms, 0.5 to 2.5 mm radius.
Poisson's ratio
0.22
Density, silicon
2,330 kg/m³
Residual stress in bonded diaphragm
0 ±0.5 MPa
Includes glass mismatch from -40 to +60 °C
Modulus drift with temperature
-60 ppm/K
Reference 23 °C
Working stress limit, silicon
350 MPa
Peak stress at the clamped edge, deep-etched
and oxide-stripped surface
Leakage, contact to silicon, open
less than 5 nA at 3.6 V
85% RH, 60 °C
6. Layout rules that affect sizing
Rule
Description
Value
SG.1
Recess radius over drawn cavity radius. The handle edge then
sets the clamp.
+30 µm, fixed
SG.2
Bond frame between a recess and the edge of the silicon, and
between two recesses
400 µm minimum
SG.3
Pad shelf, along one edge of the die
600 µm wide, full edge length
SG.4
Pads on the shelf
150 × 150 µm, 300 µm minimum pitch,
100 µm minimum to die edge
SG.5
Lead from contact to pad
40 µm wide, 0.2 µm thick, centered in a
100 µm wide channel of recess depth
SG.6
Vent. The lead channel runs through the bond frame to the
shelf and stays open above the lead, so it also vents the
reference side.
One channel per recess
SG.7
Common contact to silicon, metal pad pressed to the device
layer in the bond frame
100 × 100 µm, one per die
SG.8
Mask grid
1 µm
The bond frame in SG.2 is measured from the recess edge, not the cavity edge. Die size is the finished
size after dicing.
7. What we need to start layout
Please give the wafer and gap selection, drawn cavity and recess radii, element centers from a die
corner, die outline, pad names and positions, and a plan and section.
```

## GM6-ICD-03\_RevC\_header\_interface.pdf

[Open the file](inputs/GM6-ICD-03_RevC_header_interface.pdf) · PDF, 44 KB

```
PLAN, HEADER POCKET (seen from gas side)
Die envelope, maximum
7.00 × 5.00 mm finished
pad shelf along this edge
7.20
5.20
HIGH
COM
LOW
SECTION, DIE IN HEADER (not to scale)
gas in
silicon up
glass down
gas boss, sealed to the
edge of the silicon
wire bond to shelf
Header interior is open to atmosphere through the module vent membrane.
SENSE LINES
R pull-up
MCU pin P1.3
LOW contact
R pull-up
MCU pin P1.4
HIGH contact
VBAT
COM / ground
Drawn with no pressure applied. Pull-ups stay powered at all times.
ELECTRICAL
Cell voltage, VBAT
3.0 V at end of life to 3.6 V fresh
Logic high at pin, minimum
0.70 × VBAT
Logic low at pin, maximum
0.30 × VBAT
Pin leakage, worst case over temperature
±50 nA
Board and open-switch leakage, per line
20 nA maximum
Pull-up values in stock, 1%, 0402
4.7, 6.8, 8.2, 10, 15, 22 MΩ
Pull-up value
Same on both lines
LOUP VALLEY MEASUREMENT CO.
Grand Island, Nebraska
Dimensions in mm. Pocket tolerance ±0.05.
TITLE
GM-6 pressure switch
header and sense lines
DRAWING
GM6-ICD-03  Rev C
DRAWN
J. Park
2026-06-24
CHECKED
T. Day
2026-06-26
```

## LVM-T-2291\_contact\_coupon\_data.xlsx

[Open the file](inputs/LVM-T-2291_contact_coupon_data.xlsx) · Excel workbook, 21 KB

**Sheet: Test notes**

| Report | LVM-T-2291, contact coupon characterization |
|---|---|
| Run by | Kathryn Miller, test lab |
| Period | 2026-05-18 to 2026-06-15 |
| Coupons | Cedar Mesa lot SG1-0412, AuNi5 bump 40 um diameter on AuNi5 pad, same metal stack as the CM-SG1 contact module |
| Rig | Instrumented indenter, force +/-2 uN, four-wire resistance |
| Circuit | 3.6 V open circuit, current limited to 1 uA |
| Atmosphere | Filtered room air, 23 C, 45 to 52 % RH. Same exposure the vented reference side will see. |
| Force ramp | Each contact ramped once through all peak forces at cycle 1, then again after 1,000 and 10,000 closures at 1,000 uN. Pull-off is the tension needed to part the contact when unloading from that peak force. |
| Dwell | Eight separate contacts held closed at 1,500 uN for 336 h, to stand in for a switch that sits closed for months. |
| C07 | Bond wire lifted in run 7 at cycle 1. Rebonded and repeated as C07R the next day; use C07R. |
| OPEN | Meter over range, above 1 Mohm. |

**Sheet: Force ramp**

| Run | Contact | Cycle | Date | Peak force (uN) | R closed (ohm) | Pull-off (uN) | Remark |
|---|---|---|---|---|---|---|---|
| 1 | C01 | 1 | 2026-05-18 | 10 | 122 | 4.6 |   |
| 1 | C01 | 1 | 2026-05-18 | 20 | 86.49 | 8.5 |   |
| 1 | C01 | 1 | 2026-05-18 | 40 | 16.12 | 11.4 |   |
| 1 | C01 | 1 | 2026-05-18 | 60 | 5.13 | 11.4 |   |
| 1 | C01 | 1 | 2026-05-18 | 80 | 4.32 | 13.8 |   |
| 1 | C01 | 1 | 2026-05-18 | 100 | 2.49 | 13.6 |   |
| 1 | C01 | 1 | 2026-05-18 | 200 | 1.58 | 15.5 |   |
| 1 | C01 | 1 | 2026-05-18 | 500 | 1.06 | 21.9 |   |
| 1 | C01 | 1 | 2026-05-18 | 1000 | 0.75 | 28.3 |   |
| 1 | C01 | 1 | 2026-05-18 | 2000 | 0.65 | 36.4 |   |
| 1 | C01 | 1 | 2026-05-18 | 5000 | 0.59 | 40.2 |   |
| 1 | C01 | 1 | 2026-05-18 | 10000 | 0.57 | 52.9 |   |
| 1 | C01 | 1 | 2026-05-18 | 20000 | 0.56 | 72.7 |   |
| 1 | C01 | 1 | 2026-05-18 | 50000 | 0.55 | 85.6 |   |
| 2 | C02 | 1 | 2026-05-18 | 10 | 66.07 | 6.8 |   |
| 2 | C02 | 1 | 2026-05-18 | 20 | 24.7 | 10.1 |   |
| 2 | C02 | 1 | 2026-05-18 | 40 | 12.38 | 11.2 |   |
| 2 | C02 | 1 | 2026-05-18 | 60 | 6.45 | 11.9 |   |
| 2 | C02 | 1 | 2026-05-18 | 80 | 5.68 | 15 |   |
| 2 | C02 | 1 | 2026-05-18 | 100 | 2.77 | 13.9 |   |
| 2 | C02 | 1 | 2026-05-18 | 200 | 1.84 | 20.3 |   |
| 2 | C02 | 1 | 2026-05-18 | 500 | 0.96 | 26.2 |   |
| 2 | C02 | 1 | 2026-05-18 | 1000 | 0.77 | 28 |   |
| 2 | C02 | 1 | 2026-05-18 | 2000 | 0.65 | 35.9 |   |
| 2 | C02 | 1 | 2026-05-18 | 5000 | 0.6 | 49.3 |   |
| 2 | C02 | 1 | 2026-05-18 | 10000 | 0.58 | 57.3 |   |
| 2 | C02 | 1 | 2026-05-18 | 20000 | 0.56 | 71.2 |   |
| 2 | C02 | 1 | 2026-05-18 | 50000 | 0.56 | 107.2 |   |
| 3 | C03 | 1 | 2026-05-18 | 10 | OPEN | 4.2 |   |
| 3 | C03 | 1 | 2026-05-18 | 20 | 54.99 | 9.2 |   |
| 3 | C03 | 1 | 2026-05-18 | 40 | 22.15 | 12 |   |
| 3 | C03 | 1 | 2026-05-18 | 60 | 22.39 | 14.6 |   |
| 3 | C03 | 1 | 2026-05-18 | 80 | 5.06 | 14.5 |   |
| 3 | C03 | 1 | 2026-05-18 | 100 | 3.38 | 16.9 |   |
| 3 | C03 | 1 | 2026-05-18 | 200 | 1.95 | 17.5 |   |
| 3 | C03 | 1 | 2026-05-18 | 500 | 1.04 | 23.7 |   |
| 3 | C03 | 1 | 2026-05-18 | 1000 | 0.85 | 29.1 |   |
| 3 | C03 | 1 | 2026-05-18 | 2000 | 0.67 | 37.4 |   |
| 3 | C03 | 1 | 2026-05-18 | 5000 | 0.59 | 54.5 |   |
| 3 | C03 | 1 | 2026-05-18 | 10000 | 0.58 | 58.2 |   |
| 3 | C03 | 1 | 2026-05-18 | 20000 | 0.56 | 70.4 |   |
| 3 | C03 | 1 | 2026-05-18 | 50000 | 0.56 | 95.8 |   |
| 4 | C04 | 1 | 2026-05-18 | 10 | 52.46 | 5.3 |   |
| 4 | C04 | 1 | 2026-05-18 | 20 | 53.49 | 7.6 |   |
| 4 | C04 | 1 | 2026-05-18 | 40 | 11.18 | 10.9 |   |
| 4 | C04 | 1 | 2026-05-18 | 60 | 10.41 | 11.5 |   |
| 4 | C04 | 1 | 2026-05-18 | 80 | 6.29 | 11.4 |   |
| 4 | C04 | 1 | 2026-05-18 | 100 | 2.96 | 13.8 |   |
| 4 | C04 | 1 | 2026-05-18 | 200 | 1.5 | 16.3 |   |
| 4 | C04 | 1 | 2026-05-18 | 500 | 0.91 | 22.8 |   |
| 4 | C04 | 1 | 2026-05-18 | 1000 | 0.78 | 28.1 |   |
| 4 | C04 | 1 | 2026-05-18 | 2000 | 0.67 | 31.1 |   |
| 4 | C04 | 1 | 2026-05-18 | 5000 | 0.6 | 40.8 |   |
| 4 | C04 | 1 | 2026-05-18 | 10000 | 0.57 | 51.8 |   |
| 4 | C04 | 1 | 2026-05-18 | 20000 | 0.56 | 62.4 |   |
| 4 | C04 | 1 | 2026-05-18 | 50000 | 0.55 | 87.5 |   |
| 5 | C05 | 1 | 2026-05-18 | 10 | 134 | 5.2 |   |
| 5 | C05 | 1 | 2026-05-18 | 20 | 63.97 | 8.6 |   |
| 5 | C05 | 1 | 2026-05-18 | 40 | 15.02 | 10 |   |

… (375 more rows in the original file)

**Sheet: Dwell**

| Contact | Hold force (uN) | Hold start | Hold time (h) | R at release (ohm) | Pull-off after hold (uN) |
|---|---|---|---|---|---|
| D01 | 1500 | 2026-06-01 | 336 | 0.75 | 49 |
| D02 | 1500 | 2026-06-01 | 336 | 0.73 | 55 |
| D03 | 1500 | 2026-06-01 | 336 | 0.81 | 43 |
| D04 | 1500 | 2026-06-01 | 336 | 0.94 | 57 |
| D05 | 1500 | 2026-06-01 | 336 | 0.97 | 61 |
| D06 | 1500 | 2026-06-01 | 336 | 0.86 | 47 |
| D07 | 1500 | 2026-06-01 | 336 | 0.92 | 54 |
| D08 | 1500 | 2026-06-01 | 336 | 1.02 | 50 |

## PRS-0417\_RevB\_pressure\_switch\_requirements.docx

[Open the file](inputs/PRS-0417_RevB_pressure_switch_requirements.docx) · Word document, 39 KB

| **Document**               | **Owner**                        | **Approved**                     | **Project**           |
|----------------------------|----------------------------------|----------------------------------|-----------------------|
| PRS-0417 Rev B, 2026-07-08 | Evelyn Bailey, Metering Products | Jason Baker, Quality, 2026-07-09 | GM-6 gas meter module |

#### 1. Purpose

The GM-6 module rides on residential and farm gas meters and runs for 20 years on one lithium cell. Today it powers a pressure transducer every 15 minutes to check delivery pressure. That averages 1.9 µA and still misses short events. PRS-0417 replaces the transducer check with a pressure switch die that needs no supply of its own. Gas pressure does the work, and the radio wakes only when a contact changes state.

The die carries two independent switch elements, LOW and HIGH. Both are normally open with no pressure applied and close on rising pressure. At normal delivery pressure LOW is therefore closed and HIGH is open.

#### 2. Service conditions

| **Item**        | **Value**                                                                                                            |
|-----------------|----------------------------------------------------------------------------------------------------------------------|
| Gas             | Natural gas or propane vapor, odorized, dry. Gas is on the silicon side only; the contacts see filtered outside air. |
| Normal delivery | 7.0 inWC nominal, 6.0 to 8.5 inWC in service                                                                         |
| Proof pressure  | 5 psig for 10 minutes at module leak test and after a regulator failure                                              |
| Reference       | Atmosphere, through the module vent membrane (gauge reading)                                                         |
| Temperature     | -40 to +60 °C                                                                                                        |
| Mounting        | Any orientation, vibration to 2 g                                                                                    |

#### 3. Requirements

| **No.** | **Requirement**                                                                                        | **Limit**                                      |
|---------|--------------------------------------------------------------------------------------------------------|------------------------------------------------|
| R1      | LOW opens on falling pressure. This is after a long spell closed at normal delivery pressure.          | 4.0 ± 0.5 inWC                                 |
| R2      | HIGH closes on rising pressure                                                                         | 14.0 ± 1.75 inWC                               |
| R3      | Contact force on either element once pressure is 0.5 inWC beyond its closing pressure                  | At or above the contact-made force (section 4) |
| R4      | Closing pressure minus opening pressure, either element, including after proof pressure                | 1.0 inWC or less                               |
| R5      | Diaphragm stress at proof pressure                                                                     | At or below the foundry working limit          |
| R6      | Setpoint change from orientation and vibration                                                         | 0.05 inWC or less                              |
| R7      | Average current for the whole pressure watch at normal delivery pressure, both sense lines, worst case | 0.50 µA or less                                |
| R8      | Sense line reads a valid logic high with the contact open, over the full cell voltage range            | Per GM-6 interface sheet                       |
| R9      | Die fits the GM-6 header                                                                               | Per GM-6 interface sheet                       |

#### 4. Design conventions

- 1 inWC = 249.1 Pa. 1 psi = 6,895 Pa.

- Setpoint limits in R1 and R2 cover die-to-die spread. Treat foundry tolerances as independent 3-sigma limits and combine them by root sum of squares.

- Contact-made force is the lowest coupon force in LVM-T-2291 at which every contact, at every cycle count, reads 10 ohm or less.

- Use stock wafers and stock gap depths from the CM-SG1 design guide. Both elements share one wafer and one gap depth.

- If more than one stock combination meets R1 to R9, take the smaller die.

#### 5. Related documents

| **Number**       | **Title**                                                                 |
|------------------|---------------------------------------------------------------------------|
| CM-SG1 Rev 4.1   | Cedar Mesa Microfabrication, silicon-on-glass sensor process design guide |
| LVM-T-2291       | Contact coupon data, AuNi5 on AuNi5                                       |
| GM6-ICD-03 Rev C | GM-6 pressure switch header and sense line interface                      |

#### 6. Revision history

| **Rev** | **Date**   | **Change**                                                                                                         |
|---------|------------|--------------------------------------------------------------------------------------------------------------------|
| A       | 2026-06-02 | First issue                                                                                                        |
| B       | 2026-07-08 | HIGH setpoint moved from 12.0 to 14.0 inWC after the Hall County field trial. R4 extended to cover proof pressure. |
