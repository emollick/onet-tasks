# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DG-022\_RevF\_PR2\_design\_guide.docx

[Open the file](inputs/DG-022_RevF_PR2_design_guide.docx) · Word document, 80 KB

#### PR2 piezoresistive SOI process: design guide

For first-pass design of bulk-mass piezoresistive accelerometers built at our foundry partner on 150 mm SOI, (100) silicon, flat along \<110\>. Beams and resistors run along \<110\>. Beams are the device layer only. The proof mass is the device layer plus the full handle wafer.

##### 1. Layer stack

(picture)

Figure 1. Generic stack, µm, not to scale.

| **Layer**      | **Nominal**     | **Tolerance**                 | **Notes**                                                   |
|----------------|-----------------|-------------------------------|-------------------------------------------------------------|
| Device layer   | 15, 20 or 25 µm | ±0.5 µm                       | Stocked thicknesses. Others are 16 weeks and a 50-wafer buy |
| Buried oxide   | 1 µm            | ±5%                           |                                                             |
| Handle         | 380 µm          | ±10 µm                        |                                                             |
| Glass caps     | 400 µm each     | ±15 µm                        | Anodic bond, sealed dry N2, about 1 atm at room temperature |
| Cap recess gap | 3.0 to 20 µm    | ±0.2 µm up to 6 µm, ±5% above | Top and bottom are etched separately. Drawn in 0.5 µm steps |

##### 2. Layout rules

| **Feature**                           | **Rule**                                                  |
|---------------------------------------|-----------------------------------------------------------|
| Beam length                           | 150 µm min                                                |
| Beam width                            | 40 µm min                                                 |
| Beam length and width control         | ±1 µm                                                     |
| Open space between beams on one side  | 100 µm min                                                |
| Deep etch trench, through handle      | 30 µm min                                                 |
| Frame, each side, under the bond ring | 350 µm min                                                |
| Pad ledge, one side of the die        | 300 µm on top of the frame                                |
| Die outline for CH-30 header          | 3.0 x 3.0 mm max. Stack height is fine with standard caps |
| Corner radius at beam roots           | 5 µm, drawn                                               |

The standard arrangement is SI-64U: four beams, two on each of two opposite sides of a square mass. Each beam has one resistor at the frame end and one at the mass end. The two ends see opposite stress, and pairing beams from opposite sides in each arm cancels rocking.

##### 3. Resistors

|                                           | **Implant A**  | **Implant B**  |
|-------------------------------------------|----------------|----------------|
| Effective longitudinal coefficient, 23 °C | 62 x 10⁻¹¹ /Pa | 47 x 10⁻¹¹ /Pa |
| Sensitivity tempco, constant voltage      | -0.24 %/°C     | -0.13 %/°C     |
| Sheet resistance                          | 320 ohm/sq     | 120 ohm/sq     |
| Minimum line width                        | 5 µm           | 5 µm           |
| Contacts and leads                        | adds about 8%  | adds about 8%  |

Standard resistor is 40 µm long, starting 5 µm in from the beam root. The coefficient applies to the average stress over the resistor, not the peak at the root. An on-die span resistor can take about 0.05 %/°C off the tempco. It costs about 30% of the output.

##### 4. Material values and stress limits

| **Item**                                                      | **Value**                    |
|---------------------------------------------------------------|------------------------------|
| Young’s modulus along \<110\>                                 | 169 GPa                      |
| Density                                                       | 2330 kg/m³                   |
| Peak beam stress at full scale                                | 200 MPa max                  |
| Peak beam stress in any survivable shock, on or off the stops | 500 MPa max                  |
| N2 viscosity at 0, 23, 50 °C                                  | 1.66, 1.77, 1.89 x 10⁻⁵ Pa·s |
| N2 mean free path, 1 atm, 23 °C                               | 0.067 µm                     |

The 500 MPa limit covers our etched surfaces and has held on every production die since 2019. The caps make good stops. Flat contact on the glass at up to 12,000 g, the highest we have tested, has not cracked a cap or stuck a mass. Keep the first contact above 1.25 times rated range so the output stays linear.

##### 5. Damping test structures, run PR2-E07

Square masses, no holes, 20 µm device layer, same gap top and bottom. Natural frequency is from the vented die. Damping ratio is a second-order fit from 100 Hz to 10 kHz with the natural frequency held.

| **Structure** | **Mass, µm** | **Beams L x b, µm** | **Gap (measured), µm** | **Natural freq, kHz** | **Damping ratio** | **Phase crosses 90° at, kHz** |
|---------------|--------------|---------------------|------------------------|-----------------------|-------------------|-------------------------------|
| DT-1          | 800          | 300 x 80            | 4.0                    | 24.4                  | 0.46              | 30                            |
| DT-2          | 800          | 300 x 80            | 5.0                    | 24.6                  | 0.25              | 27                            |
| DT-3          | 1000         | 300 x 120           | 5.0                    | 23.9                  | 0.38              | 29                            |

Incompressible square-plate squeeze film, both sides, with the slip correction (1 + 6Kn), lands within about 3% of these fits. Near resonance the gas film stiffens and the peak moves up, which is the last column. It has little effect below 10 kHz.

##### 6. How hand calculations compare with parts

Against guided-beam hand calculations, measured natural frequency runs 6% low because the beam roots give a little. Measured sensitivity runs 3% low. SI-64U build CH-2611 shows both. Use 0.94 and 0.97 on new designs of the same arrangement.

##### Revision history

| **Rev** | **Date**    | **Change**                           |
|---------|-------------|--------------------------------------|
| D       | 14 Mar 2025 | 15 µm device layer stocked           |
| E       | 20 Jan 2026 | Gap floor lowered from 4.0 to 3.0 µm |
| F       | 9 Sep 2026  | Section 5 added from PR2-E07         |

## F-031\_proposal\_template.docx

[Open the file](inputs/F-031_proposal_template.docx) · Word document, 38 KB

**\[Proposal title\]**

| **Prepared for**      | **\[customer, names\]**            |
|-----------------------|------------------------------------|
| Reference             | \[customer document and revision\] |
| Proposal no. and date | SII-P-\[number\], \[date\]         |
| Contact               | \[applications engineer, email\]   |

#### Summary

\[What we propose, whether it meets the requirement, price and first date. Half a page.\]

#### Proposed design

\[How it works, sketch, main dimensions, package\]

#### Predicted performance

\[Values and what they rest on\]

#### Response to requirements

\[Table, customer line numbers\]

#### Alternatives considered

#### Risks and how we will settle them

#### Program and price

\[Phases and dates, NRE, unit price by quantity\]

#### Assumptions

Prices are budgetary, in US dollars, FOB Dayton, and valid for 60 days. Predicted values are design estimates until confirmed on prototypes.

## OSS-TR-0417\_RevB\_damped\_accelerometer.pdf

[Open the file](inputs/OSS-TR-0417_RevB_damped_accelerometer.pdf) · PDF, 84 KB

```
--- page 1 of 2 ---
Ostrander Safety Systems, Plymouth, Michigan
OSS-TR-0417 Rev B
Released 24 Nov 2026
Page 1
Requirements for a damped 2000 g accelerometer
Head, chest and pelvis locations, frontal and side impact dummies
Technical contact: Susan Peterson, Instrumentation. Commercial contact: Gregory Flores, Purchasing.
1. Why we want it
Our dummies ship with undamped piezoresistive accelerometers. When the head or pelvis strikes metal, the sensor
rings at its own resonance. The ringing is far above anything we report, but it overloads the recorder input before the
anti-alias filter and the channel is lost. We also lose sensors outright in these hits. We want a damped sensor that
drops into the blocks and mounts we already have. Data is filtered to CFC 1000 or lower per SAE J211-1.
2. Requirements
“Must” values apply to every delivered unit. “Target” values are what we would like and will weigh when we compare
proposals. Damping ratio and natural frequency are from a second-order fit to amplitude and phase between 100 Hz
and 10 kHz.
No.
Characteristic
Must
Target
1
Range
±2000 g
2
Sensitivity at 23 °C
0.015 mV/V/g min
0.020 mV/V/g min
3
Amplitude response re 100 Hz
±5%, up to 5000 Hz
4
Undamped natural frequency
18 kHz min
5
Damping ratio at 23 °C
0.3 to 0.8
0.4 to 0.7
6
Damping ratio, 0 to 50 °C
0.3 to 0.8
7
Time delay, 100 to 1650 Hz
15 µs max
8
Overrange shock, powered, half sine 0.3 ms, 5
hits each direction on all 3 axes
10,000 g. Zero change 2 mV max at 10 V,
sensitivity change 1% max
9
Nonlinearity, up to 2000 g
±1% of full scale
10
Transverse sensitivity
3% max
2% max
11
Zero output at 10 V
±25 mV
12
Zero shift, 0 to 50 °C, at 10 V
±3 mV
13
Sensitivity change with temperature, 0 to 50 °C,
no external parts
±0.15%/°C
±0.10%/°C
14
Excitation
2 to 10 V DC
15
Input and output resistance
1.5 to 6 kohm
16
Envelope and mounting
Figure 1
17
Mass without cable
1.2 g max
1.0 g max
18
Cable
4-conductor shielded, 3 m, strain relieved

--- page 2 of 2 ---
Ostrander Safety Systems, Plymouth, Michigan
OSS-TR-0417 Rev B
Released 24 Nov 2026
Page 2
Figure 1. Envelope and mounting, mm. Two M1.4 screws.
3. Quantities and commercial
Item
Requirement
Annual quantity
1,500 expected. Also price 600 and 3,000
Target unit price
$420 at 1,500 per year
Development charge (NRE)
$200,000 budgeted, one time
Prototypes
12 working units by 30 September 2027
Production release
By 31 March 2028
Our purchase order
1 February 2027, if we go ahead
4. What the proposal needs to contain
•  A description of the proposed sensing element and package, with a sketch that shows how it works and its main
dimensions.
•  Predicted performance, and what each prediction rests on.
•  A line-by-line answer to Section 2: meets, meets in part or does not meet, for both must and target.
•  Other approaches you considered and why you passed on them.
•  The main technical risks and how you will settle them.
•  Budgetary unit price at the three quantities, NRE, and the main dates from order to production release.
Proposals are due 18 December 2026. Budgetary pricing is fine at this stage.
Revision history
Rev
Date
Change
A
2 Oct 2026
First issue
B
24 Nov 2026
Response raised from 4000 to 5000 Hz. Damping over temperature added (line 6). Excitation floor
lowered to 2 V for in-dummy recorders.
```

## Ostrander\_call\_notes\_2026-12-03.eml

[Open the file](inputs/Ostrander_call_notes_2026-12-03.eml) · email, 2 KB

```
From: Ashley Ramos <ashley.ramos@stillwater-impact.com>
To: Wayne Whitfield <wayne.whitfield@stillwater-impact.com>, Floyd Tesfaye <floyd.tesfaye@stillwater-impact.com>
Date: Thu, 03 Dec 2026 16:12:08 -0500
Subject: Ostrander call notes, damped 2000 g

Hi both,

Notes from this afternoon's call with Ostrander. Susan Peterson (instrumentation) and Gregory Flores (purchasing) were on.

- They buy about 1,500 SI-64U a year from us now. Same blocks, same screws, so it has to be a straight swap.
- The complaint is head strikes on bare metal. The SI-64U rings at 26 kHz and clips the recorder. Susan showed a trace with three lost channels out of nine.
- Breakage: 7 of 60 sensors died in one series last spring, all head and pelvis. They estimate those hits peaked at 7,000 to 9,000 g at the mount. We rate the part at 5,000.
- About half their dummies now have in-dummy recorders with a fixed 5 V supply. More output helps there. She can live with the must number but the target would let them keep their gain settings.
- She won't take oil damping. They had it years ago and it drifted with temperature.
- Susan asked straight out: can't you just close up the gaps on the part I already buy? I said we'd answer that in the proposal.
- They have Corvane and Orrin quotes coming too.
- Gregory reads the first page and the price table. Susan reads everything and will check the math, so show her what the numbers rest on.

The proposal number is SII-P-2658. I'm the contact on it.

Ashley

Ashley Ramos
Applications Engineering
Stillwater Impact Instruments, Dayton, OH
```

## SI-64U\_characterization\_CH-2611.xlsx

[Open the file](inputs/SI-64U_characterization_CH-2611.xlsx) · Excel workbook, 11 KB

**Sheet: Product**

| SI-64U uniaxial accelerometer, undamped |   |
|---|---|
| Characterization build CH-2611, Oct-Nov 2026. Test: M. Dominguez |   |
| Die (mask set M-118) |   |
| Device layer / beam thickness, µm | 20 |
| Beam length, µm | 240 |
| Beam width, µm | 74 |
| Beams | 4, two on each of two opposite sides of the mass |
| Mass, µm | 1000 x 1000, full wafer thickness |
| Cap gaps, top and bottom, µm | 20 |
| Implant | B, 8 resistors, 2 in series per arm |
| Die outline, mm | 2.18 x 2.10 |
| Product |   |
| Range, g | ±2000 |
| Rated overrange, any axis, g | 5000 |
| Housing | HS-64, anodized 6061, 10.2 x 10.2 x 5.1 mm, two #0-80 (or M1.4) clearance holes |
| Mass less cable, g | 0.95 |
| Header | CH-30 ceramic, die cavity 3.0 x 3.0 x 1.6 mm |
| Cable | 4-conductor shielded, 30 AWG, PFA jacket, 3 m |
| List price, 1,000 and up | 340 |

**Sheet: Data**

| Build CH-2611. 10.00 V excitation, 23 °C unless noted. Sensitivity at 100 Hz, 10 g back-to-back. Shock linearity on the Hopkinson bar, 200 to 2000 g. |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S/N | Wafer | Natural freq, kHz | Damping ratio | Sensitivity, mV/g | Nonlinearity, % FS | Transverse, % | Zero output, mV | Zero shift 0-50 °C, mV | Sens. tempco, %/°C | Input resistance, kohm | Zero change after 5000 g, mV | Note |
| CH001 | 4 | 26.26 | 0.007 | 0.203 | 0.42 | 1 | 1.2 | -0.18 | -0.13 | 2.1 | -0.11 |   |
| CH002 | 4 | 26.24 | 0.007 | 0.2004 | 0.39 | 1.7 | -2.5 | -1.03 | -0.131 | 2.12 | 0.08 |   |
| CH003 | 4 | 26.45 | 0.006 | 0.204 | 0.35 | 1 | -13.9 | 1 | -0.128 | 2.11 | 0.2 |   |
| CH004 | 4 | 27.21 | 0.007 | 0.1908 | 0.43 | 1.6 | 1.8 | 0.38 | -0.131 | 2.16 | 0.35 |   |
| CH005 | 4 | 26.6 | 0.007 | 0.1943 | 0.31 | 1.9 | -1.2 | 0.17 | -0.13 | 2.07 | 0.1 | Natural freq repeated, first mount loose |
| CH006 | 4 | 26.41 | 0.007 | 0.2002 | 0.19 | 2 | 4.4 | 1.9 | -0.122 | 2.07 | 0.08 |   |
| CH007 | 4 | 26.45 | 0.007 | 0.1989 | 0.33 | 1.6 | 1.5 | 0.66 | -0.13 | 2.09 | -0.11 |   |
| CH008 | 4 | 26.33 | 0.007 | 0.1978 | 0.35 | 2 | 7.5 | 0.27 | -0.125 | 2.09 | 0.11 |   |
| CH009 | 4 | 27 | 0.007 | 0.2016 | 0.31 | 1.7 | -13.4 | -0.65 | -0.13 | 2.14 | 0.07 |   |
| CH010 | 4 | 26.46 | 0.006 | 0.2022 | 0.55 | 1.9 | 1.5 | -0.45 | -0.127 | 2.09 | 0.32 |   |
| CH011 | 4 | 26.41 | 0.006 | 0.1979 | 0.31 | 1.8 | 14.1 | -1.62 | -0.132 | 2.12 | -0.1 |   |
| CH012 | 7 | 25.89 | 0.007 | 0.2031 | 0.32 | 1.4 | -0.4 | 0.51 | -0.131 | 2.1 | 0.06 |   |
| CH013 | 7 | 26.12 | 0.007 | 0.1998 | 0.35 | 0.8 | 3.9 | -0.91 | -0.133 | 2.07 | 0.02 |   |
| CH014 | 7 | 25.88 | 0.007 | 0.2034 | 0.41 | 1.1 | 1.6 | -2.1 | -0.137 | 2.07 | 0 |   |
| CH015 | 7 | 26.36 | 0.008 | 0.2021 | 0.2 | 1.4 | -1.3 | -0.51 | -0.131 | 2.13 | -0.09 |   |
| CH016 | 7 | 26.24 | 0.007 | 0.203 | 0.28 | 2.1 | -5.2 | -0.19 | -0.133 | 2.08 | -0.14 |   |
| CH017 | 7 |   |   |   |   |   |   |   |   |   |   | Open bridge at incoming, bond lifted. Not tested. |
| CH018 | 7 | 25.89 | 0.006 | 0.2073 | 0.4 | 1.2 | 0.5 | -0.26 | -0.133 | 2.14 | -0.05 |   |
| CH019 | 7 | 26.46 | 0.006 | 0.1969 | 0.38 | 0.7 | 3.4 | 1.09 | -0.13 | 2.11 | -0.08 |   |
| CH020 | 7 | 25.88 | 0.007 | 0.2056 | 0.26 | 1.9 | 6.9 | 1.99 | -0.13 | 2.1 | 0.01 |   |
| CH021 | 7 | 26.25 | 0.007 | 0.1968 | 0.46 | 1.9 | -24.4 | -0.45 | -0.123 | 2.15 | 0.16 |   |
| CH022 | 7 | 26.23 | 0.007 | 0.2048 | 0.39 | 1.4 | 0.9 | 0.43 | -0.132 | 2.04 | 0.05 |   |
| CH023 | 9 | 26.45 | 0.006 | 0.2035 | 0.22 | 1.8 | 7.9 | 0.23 | -0.126 | 2.1 |   | Cable pulled out at shock fixture, no post-shock reading |
| CH024 | 9 | 26.67 | 0.006 | 0.2009 | 0.28 | 1.7 | -2.1 | -0.05 | -0.136 | 2.09 | -0.07 |   |
| CH025 | 9 | 26.41 | 0.007 | 0.2042 | 0.33 | 1.2 | 11.3 | 0.45 | -0.135 | 2.08 | -0.03 |   |
| CH026 | 9 | 26.26 | 0.008 | 0.2004 | 0.21 | 1.7 | -9.6 | -0.32 | -0.123 | 2.14 | 0.12 |   |
| CH027 | 9 | 26.79 | 0.008 | 0.1973 | 0.24 | 2 | 2.9 | 1.77 | -0.129 | 2.11 | 0.01 |   |
| CH028 | 9 | 26.51 | 0.007 | 0.1983 | 0.27 | 2.1 | 1.8 | -0.37 | -0.133 | 2.08 | 0.05 |   |
| CH029 | 9 | 26.58 | 0.006 | 0.1969 | 0.4 | 1.4 | 4.7 | 0.1 | -0.128 | 2.08 | 0.08 |   |
| CH030 | 9 | 26.43 | 0.007 | 0.205 | 0.4 | 0.9 | -3.5 | 1.08 | -0.131 | 2.08 | 0.17 |   |
| CH031 | 9 | 26.58 | 0.007 | 0.1999 | 0.21 | 1.6 | -7.8 | 0.54 | -0.127 | 2.09 | 0.11 |   |
| CH032 | 9 | 26.64 | 0.006 | 0.1993 | 0.42 | 0.9 | -4 | 1.48 | -0.127 | 2.07 | 0 |   |
| Mean |   | 26.3981 | 0.0068 | 0.2006 | 0.3345 | 1.529 | -0.371 | 0.16 | -0.1298 | 2.099 | 0.0457 |   |
| Min |   | 25.88 | 0.006 | 0.1908 | 0.19 | 0.7 | -24.4 | -2.1 | -0.137 | 2.04 | -0.14 |   |
| Max |   | 27.21 | 0.008 | 0.2073 | 0.55 | 2.1 | 14.1 | 1.99 | -0.122 | 2.16 | 0.35 |   |

## damped\_2000g\_market\_notes.xlsx

[Open the file](inputs/damped_2000g_market_notes.xlsx) · Excel workbook, 8 KB

**Sheet: Competitors**

| 2000 g class accelerometers sold for dummies and sleds. From data sheets and quotes, fall 2026. A. Ramos |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Maker | Model | Sensing | Damping ratio (data sheet) | Sensitivity, mV/V/g | Natural freq, kHz | ±5% response, Hz | Overrange, g | Sens. tempco, %/°C | Mass, g | Price at 1,000, \$ | Notes |
| Stillwater (us) | SI-64U | PR MEMS | undamped (0.007) | 0.02 | 26 | 5000 | 5000 | -0.13 | 0.95 | 340 | What Ostrander buys now |
| Corvane Sensors | 7300-2K | PR MEMS | 0.05 typ | 0.02 | 26 | 5000 | 10000 | -0.2 | 1 | 465 | The default in older labs |
| Corvane Sensors | 7360D-2K | PR MEMS | 0.3 to 0.9 | 0.012 | 17 | 3000 | 10000 | -0.2 | 1.3 | 610 | Gas damped. Low output is the usual complaint |
| Halbrecht Messtechnik | BM12-2000 | Bonded gage, oil | 0.7 nom | 0.01 | 9 | 2000 | 5000 | -0.06 | 2.6 | 540 | Damping moves a lot with temperature. Too big for head blocks |
| Hayasaka Keiki | TK-S2K | PR MEMS | 0.02 | 0.016 | 30 | 6000 | 10000 | -0.17 | 0.8 | 395 |   |
| Orrin Dynamics | OD-220 | PR MEMS | 0.4 to 1.0 | 0.015 | 18 | 4000 | 8000 | -0.15 | 1.1 | 575 | New in 2025. 20-week lead time reported by two labs |

**Sheet: Lab survey**

| Phone and booth survey, Sept-Nov 2026: what would you need from a damped 2000 g part? Ostrander not included. |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Lab | Kind | Excitation, V | Smallest usable output, mV/g | Damping ratio wanted | ±5% response needed, Hz | Overrange, g | 2000 g units per year | Comments |
| L01 | OEM sled | 10 | 0.15 | 0.3 to 0.8 | 4000 | 10000 | 220 |   |
| L02 | OEM barrier | 5 | 0.1 | 0.3 to 0.8 | 4000 | 10000 | 310 | In-dummy recorder, fixed 5 V |
| L03 | Tier 1, airbags | 5 | 0.1 | 0.3 to 0.8 | 5000 | 10000 | 180 |   |
| L04 | Tier 1, seats | 10 | 0.1 | any | 3000 | 5000 | 90 | Happy with undamped too |
| L05 | University | 10 | 0.15 | 0.3 to 0.8 | 3000 | 5000 | 12 |   |
| L06 | Contract test lab | 5 | 0.1 | 0.3 to 0.8 | 4000 | 10000 | 240 | Wants drop-in for 10.2 mm footprint |
| L07 | Contract test lab | 10 | 0.2 | 0.3 to 0.8 | 4000 | 10000 | 160 |   |
| L08 | Helmet test lab | 5 | 0.15 | 0.3 to 0.8 | 5000 | 10000 | 60 | Would rather have a 500 g part |
| L09 | OEM sled | 5 | 0.1 | 0.3 to 0.8 | 4000 | 10000 | 275 |   |
| L10 | Government lab | 10 | 0.2 | 0.3 to 0.8 | 4000 | 10000 | 130 |   |
| L11 | Child seat maker | 10 | 0.15 | 0.3 to 0.8 | 3000 | 5000 | 40 |   |
| L12 | Tier 1, airbags | 5 | 0.1 | 0.3 to 0.8 | 4000 | 10000 | 200 |   |
| L13 | Rail equipment | 10 | 0.05 | any | 1000 | 5000 | 25 |   |
| L14 | Aircraft seat lab | 10 | 0.1 | 0.3 to 0.8 | 3000 | 5000 | 55 |   |
| L15 | Barrier, outdoor | 5 | 0.1 | 0.3 to 0.8 | 4000 | 20000 | 70 | 20,000 g because they drop them on concrete |
| L16 | Dummy rental and service | 5 | 0.1 | 0.3 to 0.8 | 5000 | 10000 | 150 |   |

## new\_die\_cost\_basis\_Nov2026.xlsx

[Open the file](inputs/new_die_cost_basis_Nov2026.xlsx) · Excel workbook, 7 KB

**Sheet: Unit cost**

| Cost basis for new-die quotes, accelerometers in HS-64 housing |   |   |   |   |   |
|---|---|---|---|---|---|
| V. Ward, updated 17 Nov 2026. Internal. Good through end of Q1 2027. |   |   |   |   |   |
| Item | Basis | 600/yr | 1,500/yr | 3,000/yr | Note |
| Finished wafer, PR2, capped | \$ per wafer | 3150 | 3150 | 3150 | Foundry quote, 12-wafer minimum lot |
| Wafer lots charged | lots per year | 1 | 1 | 1 | Charge the whole lot to the year as long as one lot covers the volume. If not, add lots. |
| Wafer probe + die attach yield | fraction | 0.55 | 0.55 | 0.55 | First-year number for a new die. 140 mm usable diameter, 0.10 mm streets. |
| Ceramic header CH-30 | \$ each | 11.4 | 9.8 | 8.9 |   |
| Housing HS-64 and lid | \$ each | 29 | 24.5 | 21 | Existing tooling |
| Cable assembly, 3 m | \$ each | 26 | 23.5 | 22 |   |
| Adhesives, wire, label, box | \$ each | 7 | 6 | 5.2 |   |
| Assembly labor | min each | 38 | 38 | 38 |   |
| Trim and electrical test | min each | 14 | 14 | 14 |   |
| Calibration, 100 Hz + shock linearity | min each | 22 | 22 | 22 |   |
| Final inspection and cert | min each | 8 | 8 | 8 |   |
| Burdened labor rate | \$ per hour | 68 | 68 | 68 |   |
| Final test yield | fraction | 0.88 | 0.88 | 0.88 | Divide everything above by this |
| Gross margin for budgetary quotes | fraction of price | 0.48 | 0.48 | 0.48 | Price = cost / (1 - margin), round to nearest \$5 |

**Sheet: NRE and durations**

| Standard custom-die program, new mask set, existing housing |   |   |   |   |
|---|---|---|---|---|
| Line | Qty | Unit | Rate, \$ | Note |
| Die design, simulation, layout, reviews | 320 | h | 112 |   |
| Package and assembly engineering | 60 | h | 112 | HS-64 reuse. Add 200 h and tooling for a new housing |
| Test and calibration development | 120 | h | 112 |   |
| Characterization | 160 | h | 112 |   |
| Mask set | 8 | masks | 1650 |   |
| Engineering lots | 12 | wafers | 3900 | Two lots of 6, small-lot rate |
| Test fixtures | 1 | lot | 9500 |   |
| Qualification, shock and thermal, outside lab | 1 | lot | 14000 |   |
| Quote NRE at cost plus 15%, round to nearest \$1,000. |   |   |   |   |
| Phase | Weeks |   |   | Note |
| Design through critical design review | 7 |   |   | Starts at PO |
| Masks | 3 |   |   |   |
| Engineering lot 1 | 13 |   |   |   |
| Assembly and characterization, first prototypes ship at the end | 6 |   |   | Lot 1 gives far more parts than anybody needs for prototypes |
| Engineering lot 2, with any mask fix | 13 |   |   |   |
| Qualification and production release | 7 |   |   | Phases run one after another |
