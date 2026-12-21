# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SVP-21\_datasheet\_DS-0021\_revA.docx

[Open the file](output/SVP-21_datasheet_DS-0021_revA.docx) · Word document, 483 KB

**SVP-21**

MEMS Pirani vacuum sensor, 0.001 to 100 Torr, TO-39

#### Features

- Measures 0.001 to 100 Torr (0.13 Pa to 13 kPa), responds to atmosphere

- 0.60 mW heater power in high vacuum at 50 °C overtemperature

- Ambient reference resistor on the chip, no external Pt1000 needed

- 4.2 ms response to a pressure step

- Glass-sealed TO-39 header usable as the vacuum feedthrough

- Works in any constant-temperature bridge, formulas and circuit included

#### Applications

- Vacuum-insulated pipe and dewars

- Freeze dryers

- Foreline monitoring

- Small leak-check instruments

- Getter-pumped packages

#### Description

The SVP-21 is a thermal conductivity (Pirani) vacuum sensor. A platinum heater, RH, sits on a thin suspended membrane. Gas between the membrane and its surroundings carries heat away, and the amount carried depends on pressure. Hold the heater at a fixed temperature above ambient, measure the power that takes, and you have the pressure.

A second platinum resistor, RA, sits on the solid silicon next to the membrane and follows ambient temperature. The bridge uses it to keep the heater a fixed amount above ambient.

The sensor is passive: two resistors. It has no internal electronics, no calibration data and no digital output.

#### Absolute maximum ratings

Going past these can damage the part. They are limits for survival, not operating conditions. The recommended overtemperature is 50 °C.

| **Parameter**                                            | **Rating**   | **Unit**   |
|----------------------------------------------------------|--------------|------------|
| Heater temperature                                       | 200          | °C         |
| Heater current without temperature control, any pressure | 2.5          | mA         |
| Heater overtemperature, continuous                       | 80           | °C         |
| Pressure, absolute                                       | 3 (2300)     | atm (Torr) |
| Voltage, any lead to case                                | 50           | V          |
| Operating ambient temperature                            | -20 to 85    | °C         |
| Storage temperature                                      | -40 to 125   | °C         |
| Bakeout, heater off                                      | 125 for 48 h | °C         |
| Lead soldering, 3 mm or more from header                 | 350 for 3 s  | °C         |
| ESD, human body model                                    | 500          | V          |

**Do not drive the heater with a constant current or voltage sized for atmosphere.** In vacuum the gas no longer cools the membrane and the heater will burn out. Use a temperature-controlled circuit such as Figure 3, or stay below 2.5 mA.

#### Characteristics

At 25 °C ambient, N2, heater 50 °C above ambient, unless stated. G is the thermal conductance of the heater to its surroundings: heater power divided by overtemperature. “Zero” means below 1 × 10⁻⁵ Torr. Basis: P = tested on every part, C = from characterization, D = by design.

| **Parameter**                            | **Conditions**                    | **Min** | **Typ**  | **Max**  | **Unit**      | **Basis** |
|------------------------------------------|-----------------------------------|---------|----------|----------|---------------|-----------|
| **Electrical**                           |                                   |         |          |          |               |           |
| Heater resistance RH                     | 0.1 mA                            | 100     | 110      | 120      | Ω             | P         |
| Ambient reference resistance RA          | 0.05 mA                           | 1000    | 1100     | 1200     | Ω             | P         |
| Ratio RA / RH                            |                                   | 9.8     | 10.0     | 10.2     |               | P         |
| Temperature coefficient (TCR), RH and RA | -20 to 85 °C, ref. 25 °C          | 2700    | 2850     | 3000     | ppm/°C        | C         |
| Insulation, any lead to case             | 50 V DC                           | 100     |          |          | MΩ            | P         |
| **Thermal**                              |                                   |         |          |          |               |           |
| G at zero pressure, G0                   | zero                              | 10      | 12.1     | 14       | µW/K          | C         |
| G at atmosphere, GATM                    | 760 Torr                          | 195     | 211      | 230      | µW/K          | P         |
| Low-pressure sensitivity, S              | below 0.1 Torr, Note 1            | 29      | 31.8     | 34       | µW/K per Torr | C         |
| Transition pressure, PT                  | Note 1                            | 5.9     | 6.3      | 6.7      | Torr          | C         |
| Heater power                             | zero                              | 0.54    | 0.60     | 0.66     | mW            | C         |
| Heater power                             | 0.001 Torr                        | 0.54    | 0.60     | 0.67     | mW            | C         |
| Heater power                             | 1 Torr                            | 1.8     | 2.0      | 2.1      | mW            | C         |
| Heater power                             | 760 Torr, limits follow GATM      |         | 10.6     |          | mW            | C         |
| **Pressure measurement**                 |                                   |         |          |          |               |           |
| Accuracy after two-point calibration     | 0.001 to \<0.01 Torr, Note 2      | -32     |          | 32       | % of reading  | C         |
| Accuracy after two-point calibration     | 0.01 to 100 Torr, Note 2          | -12     |          | 12       | % of reading  | C         |
| Resolution                               | zero, 10 Hz, Note 3               |         | 8 × 10⁻⁵ |          | Torr          | C         |
| **Temperature**                          |                                   |         |          |          |               |           |
| Zero shift with ambient                  | zero, -20 to 85 °C                |         | 0.065    |          | %/°C of G0    | C         |
| Same, as a pressure                      | zero, -20 to 85 °C, Note 4        |         | 0.25     |          | mTorr/°C      | C         |
| Shift at atmosphere                      | 760 Torr, -20 to 85 °C            |         | 0.17     |          | %/°C of GATM  | C         |
| **Speed**                                |                                   |         |          |          |               |           |
| Thermal time constant, open loop         | zero                              |         | 48       | 54       | ms            | C         |
| Thermal time constant, open loop         | 760 Torr                          |         | 2.7      | 3.0      | ms            | C         |
| Step response, t90                       | 1 to 10 Torr, circuit of Figure 3 |         | 4.2      | 5.1      | ms            | C         |
| **Other gases**                          |                                   |         |          |          |               |           |
| Gas factor, argon                        | up to 1 Torr, Note 5              |         | 1.7      |          |               | C         |
| Gas factor, helium                       | up to 0.3 Torr, Note 5            |         | 0.82     |          |               | C         |
| **Package**                              |                                   |         |          |          |               |           |
| Helium leak rate, header and seals       | vacuum on cap side                |         |          | 1 × 10⁻⁹ | atm·cm³/s     | P         |

Note 1. PT is the pressure in the conversion formula below. Found for each part from its G at 1 Torr: PT = 760·(1 - Y) / (760·Y - 1), with Y = (G1 Torr - G0) / (GATM - G0) and pressures in Torr. Low-pressure sensitivity comes from the same fit: S = (GATM - G0)·(760 + PT) / (760·PT).

Note 2. Customer calibrates each part at zero and at 760 Torr N2, then converts with the typical PT from this table. Calibration and reading at the same ambient temperature, 25 °C. Errors in your own circuit and reference gauge add to this. There is no accuracy figure below 0.001 Torr, only resolution. There is none above 100 Torr because ambient temperature dominates there. Readings above 100 Torr are indication only.

Note 3. The smallest change the sensor can see. Three times the RMS noise of G, divided by the low-pressure sensitivity.

Note 4. From G. Larger if you convert from VB alone, see Ambient temperature.

Note 5. True pressure = gas factor × N2-equivalent reading. The factor stays within 5 % up to the true pressure shown. Above that use Figure 2.

#### Typical curves

(picture: Graph of thermal conductance G against nitrogen pressure from 0.001 to 760 Torr)

*Figure 1. G against N2 pressure, typical part, 25 °C*

(picture: Log-log graph of G minus G0 against true pressure in nitrogen, argon and helium)

*Figure 2. G - G0 in N2, Ar and He, typical, 25 °C. Use the curves, not the gas factors, above the pressures in the table.*

#### Converting the reading to pressure

Calibrate each part once at zero (below 1 × 10⁻⁵ Torr) and once at 760 Torr N2. With the circuit in Figure 3, G is proportional to the square of the bridge voltage VB, so the fixed circuit values cancel:

> **Y = (VB² - V0²) / (VATM² - V0²)**
>
> **Z = Y × 760 / (760 + PT)**
>
> **P = PT × Z / (1 - Z) (Torr, N2)**

V0 and VATM are the two calibration readings. VB is the reading now. PT is 6.3 Torr.

Example. V0 = 0.4944 V, VATM = 2.0697 V, reading VB = 0.5547 V. Y = (0.30769 - 0.24443) / (4.28366 - 0.24443) = 0.01566. Z = 0.01566 × 760 / 766.3 = 0.01553. P = 6.3 × 0.01553 / 0.98447 = 0.099 Torr, or 99 mTorr.

How good the answer is: at 5 mTorr, ±32 % is ±1.6 mTorr. At 100 mTorr, ±12 % is ±12 mTorr.

Below about 0.1 Torr the zero matters more than anything else. A zero taken at a higher pressure makes every later low-pressure reading low by that pressure. Read VB to 0.1 mV or better: near zero, 1 mV is about 1.5 mTorr. Repeat the zero reading when you can, and whenever ambient temperature has moved by more than a few degrees.

#### Ambient temperature

RA keeps the heater a fixed amount above ambient, but G itself changes with temperature. At low pressure the reading moves by about 0.25 mTorr for each °C, up when it gets warmer. A 20 °C rise adds about 5 mTorr, as much as the whole reading at 5 mTorr.

The shift is larger if you convert from VB alone, because the hot resistance of RH also follows ambient. By calculation the total with Figure 3 is about 0.37 mTorr/°C, or 7 mTorr for 20 °C. To remove the extra part, also measure the voltage VH on pin 1 and use VH × (VB - VH) in place of VB² in all three readings.

Take the zero at the ambient temperature of use. If ambient will vary, take V0 at several temperatures before installation and use the one that matches. If you ignore this, ambient changes look like pressure changes. The shift was measured at zero and at 760 Torr. It is not characterized at pressures in between, or below -20 °C at any pressure.

#### Other gases

The formula gives the N2-equivalent pressure. For dry air use it unchanged: G in dry air was within 1 % of G in N2 at 0.01, 1, 100 and 760 Torr. The accuracy figures were measured in N2. In argon the sensor reads low, in helium it reads high:

| **True pressure (Torr)** | **Reading in argon, typ (Torr)** | **Reading in helium, typ (Torr)** |
|--------------------------|----------------------------------|-----------------------------------|
| 0.01                     | 0.0060                           | 0.012                             |
| 0.1                      | 0.060                            | 0.12                              |
| 1                        | 0.58                             | 1.4                               |
| 10                       | 4.2                              | no valid reading                  |
| 100                      | 11                               | no valid reading                  |
| 760                      | 13                               | no valid reading                  |

Example. The reading is 0.060 Torr and the gas is argon. True pressure = 1.7 × 0.060 = 0.10 Torr. An alarm set at 0.1 Torr for N2 would not trip in argon until about 0.17 Torr.

**Do not use this sensor to control a backfill with argon or helium.** Argon at 760 Torr reads only about 13 Torr, so filling until the reading reaches atmosphere will overpressure the vessel. In helium above about 6 Torr, G is higher than in N2 at atmosphere and the formula gives a negative or meaningless number. Use a gauge that does not depend on the gas.

Water vapour, hydrogen, carbon dioxide and gas mixtures are not characterized.

#### Application circuit

(picture: Circuit diagram of the constant-temperature bridge with op amp U1, transistor Q1, resistors R1 to R4 and the SVP-21)

*Figure 3. Constant-temperature bridge, 50 °C overtemperature*

The amplifier drives the bridge until RH / R1 = (RA + R3) / R2. Pick R2 / R1 equal to RA / RH at 25 °C. The overtemperature is then R1 × R3 / (R2 × RH × TCR). With typical parts this is 50 °C and RH is 126 Ω when hot. It varies by a few degrees from part to part, and the two-point calibration takes that out. R4 makes sure the bridge starts. Connect the case to circuit ground.

R1 to R3 must be 10 ppm/°C parts, or their drift will read as a pressure change. Keep R1 and Q1 at least 20 mm from the sensor. They warm the header and shift the reading.

| **N2 pressure (Torr)** | **G, typ (µW/K)** | **VB, typ (V)** |
|------------------------|-------------------|-----------------|
| zero                   | 12.1              | 0.494           |
| 0.001                  | 12.1              | 0.495           |
| 0.01                   | 12.4              | 0.501           |
| 0.1                    | 15.2              | 0.555           |
| 1                      | 39.5              | 0.895           |
| 10                     | 138               | 1.670           |
| 100                    | 201               | 2.020           |
| 760                    | 211               | 2.070           |

VB is calculated from the typical G with an ideal bridge. Your parts will differ by several percent. Use the table to check that the circuit works, not as a calibration.

**Output limit.** On a 5 V supply VB cannot go above about 4.0 V. Nitrogen and argon stay well below that. Helium reaches it at about 60 Torr, and above that VB stays at 4.0 V whatever the pressure.

**Battery supply.** The bridge draws more than the heater alone. By calculation it takes about 2.4 mA from the supply in high vacuum, 4.4 mA at 1 Torr and 10 mA at 760 Torr, plus the op amp. At 5 V, 2.4 mA is 12 mW. Settling time after switching the bridge on is not characterized.

#### Package and pins

(picture: Outline drawing of the TO-39 package: side view, bottom view with pin numbers, and top view with mesh-covered port)

*Figure 4. TO-39, 4-lead, vented cap. Dimensions in mm*

| **Pin** | **Name** | **Function**                         |
|---------|----------|--------------------------------------|
| 1       | RH       | Heater                               |
| 2       | RH       | Heater (either way round)            |
| 3       | RA       | Ambient reference                    |
| 4       | RA       | Ambient reference (either way round) |
| Case    |          | Isolated. Connect to circuit ground. |

Leads are counted clockwise from the tab, seen from the bottom. The side of the cap is marked SVP-21 and the serial number.

#### Mounting and handling

- The membrane is open to the gas through the port. The mesh stops lint and solder balls. It does not stop flux, liquid or compressed air, and any of these can ruin the membrane. Never blow compressed air into the port, never touch or wash it, and keep flux away from it.

- ESD sensitive. Use a grounded bench and tools.

- Hand solder the leads at 350 °C for 3 s at most, 3 mm or more from the header. Do not reflow or wave solder.

- The header can be the vacuum seal. Make an 8.6 mm hole, put the cap through it into the vacuum, seat the flange on the atmosphere side and seal around it with a low-outgassing epoxy. Leak check your epoxy joint. The leak rate in the table covers the sensor only.

- Bake out at 125 °C or less for up to 48 h, heater off. 110 °C for 24 h is inside this limit. Check that your epoxy and wiring can take the same bake. Repeat the zero afterwards if you can.

- Orientation does not matter below 100 Torr.

- For clean, dry, non-corrosive gas. Avoid condensation. Liquid can ruin the membrane.

#### Materials exposed to vacuum

Silicon, silicon nitride, silicon dioxide, platinum, gold, die attach epoxy, nickel, 316L stainless steel mesh, nickel and gold plated Kovar, sealing glass.

#### Reliability

| **Test**            | **Condition**                                              | **Result**                           |
|---------------------|------------------------------------------------------------|--------------------------------------|
| Temperature cycling | -40 to 125 °C, 100 cycles                                  | 0 failures in 12                     |
| Mechanical shock    | 500 g, 1 ms, 3 axes                                        | 0 failures in 12                     |
| Fast venting        | 760 to 0.01 Torr and back, vent in 0.1 s, 10,000 cycles    | 0 failures in 6                      |
| Operating life      | 1000 h, 50 °C overtemperature, 25 °C ambient, rough vacuum | G0 moved 0.4 % max, 10 parts         |
| Damp heat           | 40 °C, 93 % RH, 500 h, unpowered                           | 0 failures in 10, G0 moved 0.6 % max |
| Bakeout             | 125 °C, 48 h, heater off                                   | G0 moved less than 0.3 %, 6 parts    |

Each 0.1 % change in G0 moves a low-pressure reading by about 0.4 mTorr until the zero is repeated.

#### Ordering information

| **Order code** | **Description**                                  |
|----------------|--------------------------------------------------|
| SVP-21-10      | SVP-21 sensor, tray of 10                        |
| SVP-21-100     | SVP-21 sensor, 10 trays of 10                    |
| EVB-21         | Evaluation board with one SVP-21 and USB readout |

#### Revision history

| **Rev** | **Date**   | **Change**                 |
|---------|------------|----------------------------|
| A       | 2026-07-17 | First release, preliminary |

#### Notices

This is a preliminary datasheet. Characterization is not complete, and the typical values and limits may change. Typical values are averages from characterization and are not guaranteed. Min and Max values apply to parts used within the stated conditions. This part is not qualified for use in life support, aircraft or safety shutdown systems. Not certified for explosive atmospheres. Specifications may change without notice. Starkweather Microsystems LLC, Madison, Wisconsin. sales@starkweathermicro.com. © Starkweather Microsystems LLC.

## SVP-21\_datasheet\_DS-0021\_revA.pdf

[Open the file](output/SVP-21_datasheet_DS-0021_revA.pdf) · PDF, 581 KB

```
--- page 1 of 7 ---
STARKWEATHER MICROSYSTEMS LLC
SVP-21 MEMS Pirani Vacuum Sensor
SVP-21
MEMS Pirani vacuum sensor, 0.001 to 100 Torr, TO-39
Features

Measures 0.001 to 100 Torr (0.13 Pa to 13 kPa), responds to atmosphere

0.60 mW heater power in high vacuum at 50 °C overtemperature

Ambient reference resistor on the chip, no external Pt1000 needed

4.2 ms response to a pressure step

Glass-sealed TO-39 header usable as the vacuum feedthrough

Works in any constant-temperature bridge, formulas and circuit included
Applications

Vacuum-insulated pipe and dewars

Freeze dryers

Foreline monitoring

Small leak-check instruments

Getter-pumped packages
Description
The SVP-21 is a thermal conductivity (Pirani) vacuum sensor. A platinum heater, RH, sits on a thin suspended 
membrane. Gas between the membrane and its surroundings carries heat away, and the amount carried depends on 
pressure. Hold the heater at a fixed temperature above ambient, measure the power that takes, and you have the 
pressure.
A second platinum resistor, RA, sits on the solid silicon next to the membrane and follows ambient temperature. The 
bridge uses it to keep the heater a fixed amount above ambient.
The sensor is passive: two resistors. It has no internal electronics, no calibration data and no digital output.
Absolute maximum ratings
Going past these can damage the part. They are limits for survival, not operating conditions. The recommended 
overtemperature is 50 °C.
Parameter
Rating
Unit
Heater temperature
200
°C
Heater current without temperature control, any pressure
2.5
mA
Heater overtemperature, continuous
80
°C
Pressure, absolute
3 (2300)
atm (Torr)
Voltage, any lead to case
50
V
Operating ambient temperature
-20 to 85
°C
Storage temperature
-40 to 125
°C
Bakeout, heater off
125 for 48 h
°C
Lead soldering, 3 mm or more from header
350 for 3 s
°C
ESD, human body model
500
V
Do not drive the heater with a constant current or voltage sized for atmosphere. In vacuum the gas no longer 
cools the membrane and the heater will burn out. Use a temperature-controlled circuit such as Figure 3, or stay below 
2.5 mA.
DS-0021  Rev A  ·  17 July 2026  ·  Preliminary
Page 1 of 7

--- page 2 of 7 ---
STARKWEATHER MICROSYSTEMS LLC
SVP-21 MEMS Pirani Vacuum Sensor
Characteristics
At 25 °C ambient, N2, heater 50 °C above ambient, unless stated. G is the thermal conductance of the heater to its 
surroundings: heater power divided by overtemperature. “Zero” means below 1 × 10−5 Torr. Basis: P = tested on every 
part, C = from characterization, D = by design.
Parameter
Conditions
Min
Typ
Max
Unit
Basis
Electrical
Heater resistance RH
0.1 mA
100
110
120
Ω
P
Ambient reference resistance RA
0.05 mA
1000
1100
1200
Ω
P
Ratio RA / RH
9.8
10.0
10.2
P
Temperature coefficient (TCR), RH and 
RA
-20 to 85 °C, ref. 25 °C
2700
2850
3000
ppm/°C
C
Insulation, any lead to case
50 V DC
100
MΩ
P
Thermal
G at zero pressure, G0
zero
10
12.1
14
µW/K
C
G at atmosphere, GATM
760 Torr
195
211
230
µW/K
P
Low-pressure sensitivity, S
below 0.1 Torr, Note 1
29
31.8
34
µW/K per Torr
C
Transition pressure, PT
Note 1
5.9
6.3
6.7
Torr
C
Heater power
zero
0.54
0.60
0.66
mW
C
Heater power
0.001 Torr
0.54
0.60
0.67
mW
C
Heater power
1 Torr
1.8
2.0
2.1
mW
C
Heater power
760 Torr, limits follow GATM
10.6
mW
C
Pressure measurement
Accuracy after two-point calibration
0.001 to <0.01 Torr, Note 2
-32
32
% of reading
C
Accuracy after two-point calibration
0.01 to 100 Torr, Note 2
-12
12
% of reading
C
Resolution
zero, 10 Hz, Note 3
8 × 10−5
Torr
C
Temperature
Zero shift with ambient
zero, -20 to 85 °C
0.065
%/°C of G0
C
Same, as a pressure
zero, -20 to 85 °C, Note 4
0.25
mTorr/°C
C
Shift at atmosphere
760 Torr, -20 to 85 °C
0.17
%/°C of GATM
C
Speed
Thermal time constant, open loop
zero
48
54
ms
C
Thermal time constant, open loop
760 Torr
2.7
3.0
ms
C
Step response, t90
1 to 10 Torr, circuit of Figure 3
4.2
5.1
ms
C
Other gases
Gas factor, argon
up to 1 Torr, Note 5
1.7
C
Gas factor, helium
up to 0.3 Torr, Note 5
0.82
C
Package
Helium leak rate, header and seals
vacuum on cap side
1 × 10−9
atm·cm³/s
P
Note 1. PT is the pressure in the conversion formula below. Found for each part from its G at 1 Torr: PT = 760·(1 - Y) / (760·Y - 1), 
with Y = (G1 Torr - G0) / (GATM - G0) and pressures in Torr. Low-pressure sensitivity comes from the same fit: S = (GATM - 
G0)·(760 + PT) / (760·PT).
Note 2. Customer calibrates each part at zero and at 760 Torr N2, then converts with the typical PT from this table. Calibration and 
reading at the same ambient temperature, 25 °C. Errors in your own circuit and reference gauge add to this. There is no accuracy 
figure below 0.001 Torr, only resolution. There is none above 100 Torr because ambient temperature dominates there. Readings 
above 100 Torr are indication only.
Note 3. The smallest change the sensor can see. Three times the RMS noise of G, divided by the low-pressure sensitivity.
Note 4. From G. Larger if you convert from VB alone, see Ambient temperature.
Note 5. True pressure = gas factor × N2-equivalent reading. The factor stays within 5 % up to the true pressure shown. Above that 
use Figure 2.
DS-0021  Rev A  ·  17 July 2026  ·  Preliminary
Page 2 of 7

--- page 3 of 7 ---
STARKWEATHER MICROSYSTEMS LLC
SVP-21 MEMS Pirani Vacuum Sensor
Typical curves
Figure 1. G against N2 pressure, typical part, 25 °C
Figure 2. G - G0 in N2, Ar and He, typical, 25 °C. Use the curves, not the gas factors, above the pressures in the table.
Converting the reading to pressure
Calibrate each part once at zero (below 1 × 10−5 Torr) and once at 760 Torr N2. With the circuit in Figure 3, G is 
proportional to the square of the bridge voltage VB, so the fixed circuit values cancel:
Y = (VB² - V0²) / (VATM² - V0²)
Z = Y × 760 / (760 + PT)
P = PT × Z / (1 - Z)     (Torr, N2)
V0 and VATM are the two calibration readings. VB is the reading now. PT is 6.3 Torr.
Example. V0 = 0.4944 V, VATM = 2.0697 V, reading VB = 0.5547 V. Y = (0.30769 - 0.24443) / (4.28366 - 0.24443) = 
0.01566. Z = 0.01566 × 760 / 766.3 = 0.01553. P = 6.3 × 0.01553 / 0.98447 = 0.099 Torr, or 99 mTorr.
How good the answer is: at 5 mTorr, ±32 % is ±1.6 mTorr. At 100 mTorr, ±12 % is ±12 mTorr.
Below about 0.1 Torr the zero matters more than anything else. A zero taken at a higher pressure makes every later 
low-pressure reading low by that pressure. Read VB to 0.1 mV or better: near zero, 1 mV is about 1.5 mTorr. Repeat 
the zero reading when you can, and whenever ambient temperature has moved by more than a few degrees.
DS-0021  Rev A  ·  17 July 2026  ·  Preliminary
Page 3 of 7

--- page 4 of 7 ---
STARKWEATHER MICROSYSTEMS LLC
SVP-21 MEMS Pirani Vacuum Sensor
Ambient temperature
RA keeps the heater a fixed amount above ambient, but G itself changes with temperature. At low pressure the 
reading moves by about 0.25 mTorr for each °C, up when it gets warmer. A 20 °C rise adds about 5 mTorr, as much 
as the whole reading at 5 mTorr.
The shift is larger if you convert from VB alone, because the hot resistance of RH also follows ambient. By calculation 
the total with Figure 3 is about 0.37 mTorr/°C, or 7 mTorr for 20 °C. To remove the extra part, also measure the 
voltage VH on pin 1 and use VH × (VB - VH) in place of VB² in all three readings.
Take the zero at the ambient temperature of use. If ambient will vary, take V0 at several temperatures before 
installation and use the one that matches. If you ignore this, ambient changes look like pressure changes. The shift 
was measured at zero and at 760 Torr. It is not characterized at pressures in between, or below -20 °C at any 
pressure.
Other gases
The formula gives the N2-equivalent pressure. For dry air use it unchanged: G in dry air was within 1 % of G in N2 at 
0.01, 1, 100 and 760 Torr. The accuracy figures were measured in N2. In argon the sensor reads low, in helium it 
reads high:
True pressure (Torr)
Reading in argon, typ (Torr)
Reading in helium, typ (Torr)
0.01
0.0060
0.012
0.1
0.060
0.12
1
0.58
1.4
10
4.2
no valid reading
100
11
no valid reading
760
13
no valid reading
Example. The reading is 0.060 Torr and the gas is argon. True pressure = 1.7 × 0.060 = 0.10 Torr. An alarm set at 0.1 
Torr for N2 would not trip in argon until about 0.17 Torr.
Do not use this sensor to control a backfill with argon or helium. Argon at 760 Torr reads only about 13 Torr, so 
filling until the reading reaches atmosphere will overpressure the vessel. In helium above about 6 Torr, G is higher 
than in N2 at atmosphere and the formula gives a negative or meaningless number. Use a gauge that does not 
depend on the gas.
Water vapour, hydrogen, carbon dioxide and gas mixtures are not characterized.
DS-0021  Rev A  ·  17 July 2026  ·  Preliminary
Page 4 of 7

--- page 5 of 7 ---
STARKWEATHER MICROSYSTEMS LLC
SVP-21 MEMS Pirani Vacuum Sensor
Application circuit
Figure 3. Constant-temperature bridge, 50 °C overtemperature
The amplifier drives the bridge until RH / R1 = (RA + R3) / R2. Pick R2 / R1 equal to RA / RH at 25 °C. The 
overtemperature is then R1 × R3 / (R2 × RH × TCR). With typical parts this is 50 °C and RH is 126 Ω when hot. It 
varies by a few degrees from part to part, and the two-point calibration takes that out. R4 makes sure the bridge 
starts. Connect the case to circuit ground.
R1 to R3 must be 10 ppm/°C parts, or their drift will read as a pressure change. Keep R1 and Q1 at least 20 mm from 
the sensor. They warm the header and shift the reading.
N2 pressure (Torr)
G, typ (µW/K)
VB, typ (V)
zero
12.1
0.494
0.001
12.1
0.495
0.01
12.4
0.501
0.1
15.2
0.555
1
39.5
0.895
10
138
1.670
100
201
2.020
760
211
2.070
VB is calculated from the typical G with an ideal bridge. Your parts will differ by several percent. Use the table to 
check that the circuit works, not as a calibration.
Output limit. On a 5 V supply VB cannot go above about 4.0 V. Nitrogen and argon stay well below that. Helium 
reaches it at about 60 Torr, and above that VB stays at 4.0 V whatever the pressure.
Battery supply. The bridge draws more than the heater alone. By calculation it takes about 2.4 mA from the supply in 
high vacuum, 4.4 mA at 1 Torr and 10 mA at 760 Torr, plus the op amp. At 5 V, 2.4 mA is 12 mW. Settling time after 
switching the bridge on is not characterized.
DS-0021  Rev A  ·  17 July 2026  ·  Preliminary
Page 5 of 7

--- page 6 of 7 ---
STARKWEATHER MICROSYSTEMS LLC
SVP-21 MEMS Pirani Vacuum Sensor
Package and pins
Figure 4. TO-39, 4-lead, vented cap. Dimensions in mm
Pin
Name
Function
1
RH
Heater
2
RH
Heater (either way round)
3
RA
Ambient reference
4
RA
Ambient reference (either way round)
Case
Isolated. Connect to circuit ground.
Leads are counted clockwise from the tab, seen from the bottom. The side of the cap is marked SVP-21 and the serial 
number.
Mounting and handling

The membrane is open to the gas through the port. The mesh stops lint and solder balls. It does not stop flux, 
liquid or compressed air, and any of these can ruin the membrane. Never blow compressed air into the port, 
never touch or wash it, and keep flux away from it.

ESD sensitive. Use a grounded bench and tools.

Hand solder the leads at 350 °C for 3 s at most, 3 mm or more from the header. Do not reflow or wave solder.

The header can be the vacuum seal. Make an 8.6 mm hole, put the cap through it into the vacuum, seat the 
flange on the atmosphere side and seal around it with a low-outgassing epoxy. Leak check your epoxy joint. The 
leak rate in the table covers the sensor only.

Bake out at 125 °C or less for up to 48 h, heater off. 110 °C for 24 h is inside this limit. Check that your epoxy and 
wiring can take the same bake. Repeat the zero afterwards if you can.

Orientation does not matter below 100 Torr.

For clean, dry, non-corrosive gas. Avoid condensation. Liquid can ruin the membrane.
Materials exposed to vacuum
Silicon, silicon nitride, silicon dioxide, platinum, gold, die attach epoxy, nickel, 316L stainless steel mesh, nickel and 
gold plated Kovar, sealing glass.
DS-0021  Rev A  ·  17 July 2026  ·  Preliminary
Page 6 of 7

--- page 7 of 7 ---
STARKWEATHER MICROSYSTEMS LLC
SVP-21 MEMS Pirani Vacuum Sensor
Reliability
Test
Condition
Result
Temperature cycling
-40 to 125 °C, 100 cycles
0 failures in 12
Mechanical shock
500 g, 1 ms, 3 axes
0 failures in 12
Fast venting
760 to 0.01 Torr and back, vent in 0.1 s, 10,000 cycles
0 failures in 6
Operating life
1000 h, 50 °C overtemperature, 25 °C ambient, rough 
vacuum
G0 moved 0.4 % max, 10 parts
Damp heat
40 °C, 93 % RH, 500 h, unpowered
0 failures in 10, G0 moved 0.6 % 
max
Bakeout
125 °C, 48 h, heater off
G0 moved less than 0.3 %, 6 parts
Each 0.1 % change in G0 moves a low-pressure reading by about 0.4 mTorr until the zero is repeated.
Ordering information
Order code
Description
SVP-21-10
SVP-21 sensor, tray of 10
SVP-21-100
SVP-21 sensor, 10 trays of 10
EVB-21
Evaluation board with one SVP-21 and USB readout
Revision history
Rev
Date
Change
A
2026-07-17
First release, preliminary
Notices
This is a preliminary datasheet. Characterization is not complete, and the typical values and limits may change. Typical values are averages 
from characterization and are not guaranteed. Min and Max values apply to parts used within the stated conditions. This part is not qualified 
for use in life support, aircraft or safety shutdown systems. Not certified for explosive atmospheres. Specifications may change without 
notice. Starkweather Microsystems LLC, Madison, Wisconsin. sales@starkweathermicro.com. © Starkweather Microsystems LLC.
DS-0021  Rev A  ·  17 July 2026  ·  Preliminary
Page 7 of 7
```
