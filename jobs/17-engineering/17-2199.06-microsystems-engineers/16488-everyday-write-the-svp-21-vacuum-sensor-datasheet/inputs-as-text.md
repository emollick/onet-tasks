# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-07-13\_Wells\_SVP-21\_questions.eml

[Open the file](inputs/2026-07-13_Wells_SVP-21_questions.eml) · email, 1 KB

```
From: Michael Wells <mwells@driftlesscryoline.com>
To: Martha Choi <martha@starkweathermicro.com>
Date: Mon, 13 Jul 2026 10:22:41 -0500
Subject: SVP-21 for annulus vacuum monitoring

Hi Martha,

Good talking to you last week. We'd like to put an SVP-21 on each section of
our vacuum-jacketed LN2 transfer line, to watch the insulating vacuum in the
annulus. Healthy is about 1 to 10 mTorr. We want an alarm at 100 mTorr.

Before I build a test spool I need the datasheet. These are the things my
group asked about:

1. How good is the reading at 5 mTorr and at 100 mTorr? What is the smallest
   change it can see?
2. The pump-out ports sit outdoors. How far does the reading wander when the
   ambient temperature changes?
3. We leak check with helium and sometimes backfill with argon. What will the
   sensor read if the leftover gas is not air?
4. We bake the annulus at 110 C for 24 hours with the sensor fitted. Okay?
5. How much power does the sensor element use at 1 mTorr and at 1 Torr? The
   loggers run on batteries.
6. Can the TO-39 header be the vacuum seal, and what size hole does it need?
7. Our electrical guy wants a circuit, the output voltage he should expect at
   a few pressures, and the math to turn it into pressure.

Thanks,
Michael

Michael Wells
Senior Mechanical Engineer
Driftless Cryoline, Inc.
Baraboo, WI
```

## 4021-03\_revB\_SVP-21\_outline.pdf

[Open the file](inputs/4021-03_revB_SVP-21_outline.pdf) · PDF, 42 KB

```
NOTES
1.  All dimensions in millimetres. Do not scale.
2.  Header: Kovar, electroless Ni with Au flash on leads; glass-sealed leads. Cap: nickel, resistance welded.
3.  Leads counted clockwise from the tab, seen from the bottom.
4.  Header to cap weld and glass seals: helium leak rate 1E-9 atm·cm³/s max.
5.  Marking on cap side: SVP-21, serial number (lot-unit).
LEADS:  1 = RH (heater)   2 = RH (heater)   3 = RA (ambient reference)   4 = RA (ambient reference).   Case isolated.
STARKWEATHER MICROSYSTEMS LLC  ·  MADISON, WI
OUTLINE, SVP-21, TO-39 4-LEAD, VENTED CAP
DWG  4021-03
REV  B
SCALE NTS
DRAWN  N. MENDEZ
2026-05-19
SHEET 1/1
Ø8.30 ±0.15
4.30 ±0.20
12.7 MIN
Ø9.20 ±0.15
4× Ø0.45 ±0.03
seating plane
1
2
3
4
Ø5.08 ±0.10
pin circle
tab 0.80 wide ×
0.90 long, at 45°
BOTTOM VIEW (leads toward viewer)
Ø3.0 port, 316L mesh,
40 µm openings
TOP VIEW
```

## DOC-007\_writing\_a\_datasheet\_revC.docx

[Open the file](inputs/DOC-007_writing_a_datasheet_revC.docx) · Word document, 39 KB

**DOC-007 Writing a datasheet**

Short version: the customer should be able to design in the part without calling us, and every number should trace to a test or a drawing.

#### 1 Layout

- Use the latest released datasheet as the pattern: same sections, same order, same table columns. Add a section if the part needs one.

- Footer carries document number, revision, date and data status. Filename: part_datasheet_document number_rev.

- Issue an editable Word file and a PDF made from it.

- Fewer than three lots characterized: the status is “Preliminary”, shown on every page, and the Notices say the limits may change. Three lots or more: “Production data”.

#### 2 Where the numbers come from

| **Basis**               | **Typ**                        | **Min and Max**                                                                                 |
|-------------------------|--------------------------------|-------------------------------------------------------------------------------------------------|
| P, tested on every part | Lot mean from characterization | Final test limits, exactly as in the test program                                               |
| C, characterized only   | Lot mean from characterization | Mean ± 3 sample standard deviations, then rounded away from the mean to two significant figures |
| D, by design            | From design notes              | From design notes                                                                               |

- Typical values: three significant figures at most, two where the data are soft. PT gets one decimal place, and that rounded value is the one used for the accuracy figures.

- Parameters measured on fewer than ten parts get a Typ only. Speed is the exception: give a Max as well, since people design to it.

- Temperature coefficients are end to end: (value at hottest - value at coldest) / temperature span / value at 25 °C.

- Accuracy: work out the error in % of reading for every part at every pressure, using the two-point calibration and the typical PT as the datasheet describes. At each pressure take \|mean error\| + 3 sample standard deviations. The published figure for a range is the worst pressure in it, rounded up to a whole percent. A pressure on the line between two ranges belongs to the upper range.

- Gas factor: true pressure divided by N2-equivalent pressure, from the mean of the parts at 0.1 Torr, two significant figures. Say up to what measured pressure it stays within 5 % of that value. Above that, send people to the curves.

- Every row states its conditions. If a condition is the same for the whole table, say it once above the table.

#### 3 Units and words

- Torr first, Pa in brackets where the range is headlined. Temperatures in °C. Dimensions in mm.

- Plain words. Say what happens if the customer ignores a warning.

- Curves are labelled typical, with gas, temperature and units on the axes.

#### 4 Keep out

- Foundry names, film stack and membrane thickness.

- Lot numbers, serial numbers, yield, how many parts were tested or lost. Quantities in the reliability table are fine.

- Customer names.

- Anything we have not measured or designed for. Leave it out or say it is not characterized.

## SVP-11\_datasheet\_DS-0011\_revD.docx

[Open the file](inputs/SVP-11_datasheet_DS-0011_revD.docx) · Word document, 300 KB

**SVP-11**

MEMS Pirani vacuum sensor, 0.01 to 100 Torr, TO-39

#### Features

- Measures 0.01 to 100 Torr (1.3 Pa to 13 kPa), responds to atmosphere

- 1.7 mW heater power in high vacuum at 60 °C overtemperature

- 9 ms response to a pressure step

- Glass-sealed TO-39 header usable as the vacuum feedthrough

- Works in any constant-temperature bridge, formulas and circuit included

#### Applications

- Roughing lines and foreline monitoring

- Freeze dryers

- Vacuum furnaces and ovens

- Leak and pump-down checks

#### Description

The SVP-11 is a thermal conductivity (Pirani) vacuum sensor. A platinum heater sits on a thin suspended membrane. Gas between the membrane and its surroundings carries heat away, and the amount carried depends on pressure. Hold the heater at a fixed temperature above ambient, measure the power that takes, and you have the pressure.

The sensor is a passive resistor. It has no internal electronics, no calibration data and no digital output. Ambient temperature compensation needs an external Pt1000 bonded to the header.

#### Absolute maximum ratings

Going past these can damage the part. They are limits for survival, not operating conditions.

| **Parameter**                                            | **Rating**  | **Unit**   |
|----------------------------------------------------------|-------------|------------|
| Heater temperature                                       | 250         | °C         |
| Heater current without temperature control, any pressure | 3.0         | mA         |
| Heater overtemperature, continuous                       | 100         | °C         |
| Pressure, absolute                                       | 3 (2300)    | atm (Torr) |
| Voltage, any lead to case                                | 50          | V          |
| Operating ambient temperature                            | -20 to 70   | °C         |
| Storage temperature                                      | -40 to 125  | °C         |
| Lead soldering, 3 mm or more from header                 | 350 for 3 s | °C         |
| ESD, human body model                                    | 500         | V          |

**Do not drive the heater with a constant current or voltage sized for atmosphere.** In vacuum the gas no longer cools the membrane and the heater will burn out. Use a temperature-controlled circuit such as Figure 3, or stay below 3.0 mA.

#### Characteristics

At 25 °C ambient, N2, heater 60 °C above ambient, unless stated. G is the thermal conductance of the heater to its surroundings: heater power divided by overtemperature. “Zero” means below 1 × 10⁻⁵ Torr. Basis: P = tested on every part, C = from characterization, D = by design.

| **Parameter**                        | **Conditions**                    | **Min** | **Typ**  | **Max** | **Unit**      | **Basis** |
|--------------------------------------|-----------------------------------|---------|----------|---------|---------------|-----------|
| **Electrical**                       |                                   |         |          |         |               |           |
| Heater resistance RH                 |                                   | 165     | 180      | 195     | Ω             | P         |
| Heater temperature coefficient       | -20 to 70 °C, ref. 25 °C          | 2200    | 2400     | 2600    | ppm/°C        | C         |
| Insulation, lead to case             | 50 V DC                           | 100     |          |         | MΩ            | P         |
| **Thermal**                          |                                   |         |          |         |               |           |
| G at zero pressure, G0               | zero                              | 24      | 28       | 32      | µW/K          | C         |
| G at atmosphere, GATM                | 760 Torr                          | 215     | 240      | 265     | µW/K          | P         |
| Low-pressure sensitivity, S          | below 0.1 Torr                    | 21      | 24       | 27      | µW/K per Torr | C         |
| Transition pressure, PT              | Note 1                            | 8.2     | 9.0      | 9.8     | Torr          | C         |
| Heater power                         | zero                              |         | 1.7      |         | mW            | C         |
| Heater power                         | 760 Torr                          |         | 14       |         | mW            | C         |
| **Pressure measurement**             |                                   |         |          |         |               |           |
| Accuracy after two-point calibration | 0.01 to \<0.1 Torr, Note 2        | -30     |          | 30      | % of reading  | C         |
| Accuracy after two-point calibration | 0.1 to 100 Torr, Note 2           | -15     |          | 15      | % of reading  | C         |
| Resolution                           | zero, 10 Hz, Note 3               |         | 3 × 10⁻⁴ |         | Torr          | C         |
| **Temperature**                      |                                   |         |          |         |               |           |
| Zero shift with ambient              | zero, -20 to 70 °C                |         | 0.11     |         | %/°C of G0    | C         |
| Same, as a pressure                  |                                   |         | 1.3      |         | mTorr/°C      | C         |
| Shift at atmosphere                  | 760 Torr, -20 to 70 °C            |         | 0.21     |         | %/°C of GATM  | C         |
| **Speed**                            |                                   |         |          |         |               |           |
| Thermal time constant, open loop     | zero                              |         | 50       | 60      | ms            | C         |
| Thermal time constant, open loop     | 760 Torr                          |         | 5.8      | 7.0     | ms            | C         |
| Step response, t90                   | 1 to 10 Torr, circuit of Figure 3 |         | 9        | 12      | ms            | C         |
| **Other gases**                      |                                   |         |          |         |               |           |
| Gas factor, argon                    | up to 1 Torr, Note 4              |         | 1.7      |         |               | C         |
| Gas factor, helium                   | up to 0.3 Torr, Note 4            |         | 0.85     |         |               | C         |

Note 1. Pressure in the conversion formula below. Found for each part from its G at 1 Torr: PT = 760·(1 - Y) / (760·Y - 1), with Y = (G1 Torr - G0) / (GATM - G0) and pressures in Torr. Low-pressure sensitivity comes from the same fit: S = (GATM - G0)·(760 + PT) / (760·PT).

Note 2. Customer calibrates each part at zero and at 760 Torr N2, then converts with the typical PT from this table. Calibration and reading at the same ambient temperature, 25 °C. There is no accuracy figure above 100 Torr because ambient temperature dominates there. Readings above 100 Torr are indication only.

Note 3. Three times the RMS noise of G, divided by the low-pressure sensitivity.

Note 4. True pressure = gas factor × N2-equivalent reading.

#### Typical curves

(picture)

*Figure 1. G against N2 pressure, typical part, 25 °C*

(picture)

*Figure 2. G - G0 in N2, Ar and He, 25 °C. Use the curves, not the gas factors, above the pressures in the table.*

#### Converting the reading to pressure

Calibrate each part once at zero (below 1 × 10⁻⁵ Torr) and once at 760 Torr N2. With the circuit in Figure 3, G is proportional to the square of the bridge voltage VB, so the fixed circuit values cancel:

> **Y = (VB² - V0²) / (VATM² - V0²)**
>
> **Z = Y × 760 / (760 + PT)**
>
> **P = PT × Z / (1 - Z) (Torr, N2)**

V0 and VATM are the two calibration readings. VB is the reading now.

Example. V0 = 1.10 V, VATM = 3.22 V, reading VB = 1.60 V. Y = (2.560 - 1.210) / (10.368 - 1.210) = 0.1474. Z = 0.1474 × 760 / 769 = 0.1457. P = 9.0 × 0.1457 / 0.8543 = 1.53 Torr.

Below about 0.1 Torr the zero matters more than anything else. Repeat the zero reading when you can, and whenever ambient temperature has moved by more than a few degrees.

#### Application circuit

(picture)

*Figure 3. Constant-temperature bridge, 60 °C overtemperature*

The amplifier drives the bridge until RH / R1 = (RA + R3) / R2. Pick R2 / R1 equal to RA / RH at 25 °C. The overtemperature is then R1 × R3 / (R2 × RH × TCR). R4 makes sure the bridge starts. Connect the case to circuit ground.

| **N2 pressure (Torr)** | **G, typ (µW/K)** | **VB, typ (V)** |
|------------------------|-------------------|-----------------|
| zero                   | 28.0              | 1.099           |
| 0.01                   | 28.2              | 1.103           |
| 0.1                    | 30.4              | 1.144           |
| 1                      | 49.5              | 1.460           |
| 10                     | 141               | 2.464           |
| 100                    | 225               | 3.113           |
| 760                    | 240               | 3.216           |

#### Package and pins

(picture)

*Figure 4. TO-39, 4-lead. Dimensions in mm*

| **Pin** | **Name** | **Function**                         |
|---------|----------|--------------------------------------|
| 1       | RH       | Heater                               |
| 2       | RH       | Heater (either way round)            |
| 3       | NC       | Not connected                        |
| 4       | NC       | Not connected                        |
| Case    |          | Isolated. Connect to circuit ground. |

#### Mounting and handling

- The membrane is open to the gas. Never blow compressed air into the port, never touch or wash it, and keep flux away from it.

- ESD sensitive. Use a grounded bench and tools.

- Hand solder the leads at 350 °C for 3 s at most, 3 mm or more from the header. Do not reflow or wave solder.

- To use the header as a feedthrough, seat the flange on the atmosphere side of an 8.6 mm hole and seal around it with a low-outgassing epoxy.

- Bake out at 125 °C or less for up to 48 h, heater off.

- For clean, dry, non-corrosive gas. Avoid condensation.

#### Materials exposed to vacuum

Silicon, silicon nitride, silicon dioxide, platinum, gold, die attach epoxy, nickel, nickel and gold plated Kovar, sealing glass.

#### Reliability

| **Test**            | **Condition**                                              | **Result**                   |
|---------------------|------------------------------------------------------------|------------------------------|
| Temperature cycling | -40 to 125 °C, 100 cycles                                  | 0 failures in 12             |
| Mechanical shock    | 500 g, 1 ms, 3 axes                                        | 0 failures in 12             |
| Operating life      | 1000 h, 60 °C overtemperature, 25 °C ambient, rough vacuum | G0 moved 0.5 % max, 10 parts |

#### Ordering information

| **Order code** | **Description**                                  |
|----------------|--------------------------------------------------|
| SVP-11-10      | SVP-11 sensor, tray of 10                        |
| SVP-11-100     | SVP-11 sensor, 10 trays of 10                    |
| EVB-11         | Evaluation board with one SVP-11 and USB readout |

#### Revision history

| **Rev** | **Date**   | **Change**                                                    |
|---------|------------|---------------------------------------------------------------|
| A       | 2021-09-20 | First release, preliminary                                    |
| B       | 2022-06-03 | Three lots characterized, limits updated, Preliminary removed |
| C       | 2023-10-17 | Helium and argon data added                                   |
| D       | 2025-02-11 | EVB-11 added, conversion example added                        |

#### Notices

Typical values are averages from characterization and are not guaranteed. Min and Max values apply to parts used within the stated conditions. This part is not qualified for use in life support, aircraft or safety shutdown systems. Not certified for explosive atmospheres. Specifications may change without notice. Starkweather Microsystems LLC, Madison, Wisconsin. sales@starkweathermicro.com. © Starkweather Microsystems LLC.

## SVP-21\_characterization\_lot2614.xlsx

[Open the file](inputs/SVP-21_characterization_lot2614.xlsx) · Excel workbook, 20 KB

**Sheet: Info**

| SVP-21 characterization, lot 2614 |   |
|---|---|
| Run by | Keisha Carter |
| Dates | 2026-06-08 to 2026-06-26 |
| Parts | 32 packaged, 30 characterized. 2614-07 lifted wire bond at assembly, 2614-23 used for the burn-out test. Neither appears on the other sheets. |
| Setup |   |
| Chamber | 6 in cube, turbo pumped, base &lt; 1E-5 Torr. Base counts as zero pressure. |
| Reference gauges | Capacitance diaphragm gauges, 1 Torr and 1000 Torr heads, cal due 2027-02. Lowest usable reference point 0.001 Torr. |
| Set points | Pressures held to 0.3 % of the value shown. Gas is N2 unless the sheet says otherwise. Parts at 25.0 °C unless the sheet says otherwise. |
| Drive | Source meter in constant-temperature mode, heater 50 °C above ambient (heater temperature from RH and that part's own TCR). |
| G | Thermal conductance = heater power / temperature rise, in µW/K. This is what we use for everything instead of bridge voltage, since it does not depend on the circuit. |
| Sheets |   |
| DC\_R | RH and RA at three temperatures, 0.1 mA sense current (RA at 0.05 mA), N2 at 760 Torr |
| G\_vs\_P | Main pressure sweep, N2, all 30 parts |
| Gas | N2, Ar, He on five parts. N2 rows are the same readings as on G\_vs\_P. |
| Temp | G at zero and at 760 Torr from -20 to 85 °C, eight parts |
| Dynamics | Thermal time constant and pressure-step response, eight parts |
| Noise | RMS noise of G at zero pressure, eight parts |
| FT\_limits | Final test program limits (every part shipped) |
| Log |   |
| 2026-06-11 | 2614-19, first pass at 1 Torr taken before the valve settled. Repeated the whole sweep the same afternoon, repeat is what is in G\_vs\_P. |
| 2026-06-17 | He sweep: source meter range changed by hand between 10 and 30 Torr. Checked against a fixed resistor, no step. |
| 2026-06-24 | Dry room air instead of N2 on 2614-04, -11 and -26 at 0.01, 1, 100 and 760 Torr: G within 1 % of the N2 reading every time. |

**Sheet: DC\_R**

| DC resistance |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Ω. RH = heater on the membrane (pins 1-2), RA = ambient reference on the substrate (pins 3-4). |   |   |   |   |   |   |
| S/N | RH @ -20 °C | RH @ 25 °C | RH @ 85 °C | RA @ -20 °C | RA @ 25 °C | RA @ 85 °C |
| 2614-01 | 95.92 | 110.17 | 128.79 | 962.1 | 1105.7 | 1293.3 |
| 2614-02 | 97.97 | 112.69 | 131.89 | 980 | 1126.4 | 1317.9 |
| 2614-03 | 97.9 | 112.41 | 131.38 | 977.2 | 1122 | 1310.9 |
| 2614-04 | 94.98 | 109.14 | 127.61 | 951.4 | 1093.3 | 1278.7 |
| 2614-05 | 95.3 | 109.53 | 128.14 | 955.4 | 1098.5 | 1285.8 |
| 2614-06 | 95.07 | 109.09 | 127.44 | 950.1 | 1090.4 | 1273.9 |
| 2614-08 | 96.7 | 111.18 | 130.12 | 969.6 | 1114.6 | 1304 |
| 2614-09 | 95.76 | 109.99 | 128.62 | 961.5 | 1104.6 | 1291.5 |
| 2614-10 | 97 | 111.52 | 130.48 | 970 | 1114.9 | 1304.6 |
| 2614-11 | 92.84 | 106.58 | 124.57 | 926.1 | 1063.5 | 1242.6 |
| 2614-12 | 98.26 | 113.07 | 132.42 | 984.8 | 1132.7 | 1326.2 |
| 2614-13 | 95.58 | 109.91 | 128.64 | 957.2 | 1100.7 | 1288.2 |
| 2614-14 | 96.98 | 111.41 | 130.24 | 973.9 | 1118.8 | 1308.1 |
| 2614-15 | 95.52 | 109.84 | 128.54 | 951.5 | 1093.8 | 1280.3 |
| 2614-16 | 95.06 | 109.37 | 128.11 | 948.9 | 1091.8 | 1278.6 |
| 2614-17 | 96.38 | 110.98 | 130.08 | 961.8 | 1107 | 1297 |
| 2614-18 | 97.39 | 111.65 | 130.34 | 968.4 | 1110.4 | 1296 |
| 2614-19 | 95.4 | 109.73 | 128.43 | 954.5 | 1098.1 | 1286 |
| 2614-20 | 95.53 | 109.79 | 128.49 | 957.4 | 1100.6 | 1287.8 |
| 2614-21 | 96.97 | 111.41 | 130.27 | 968.1 | 1111.6 | 1299.4 |
| 2614-22 | 94.5 | 108.45 | 126.66 | 949.8 | 1090.3 | 1273.8 |
| 2614-24 | 93.17 | 107.21 | 125.57 | 934.8 | 1076 | 1260.2 |
| 2614-25 | 96.63 | 110.85 | 129.44 | 968.5 | 1111.5 | 1298.4 |
| 2614-26 | 94.64 | 108.84 | 127.34 | 948.3 | 1090.4 | 1275.9 |
| 2614-27 | 92.5 | 106.46 | 124.69 | 928.7 | 1068.6 | 1251.3 |
| 2614-28 | 94.67 | 108.56 | 126.69 | 943.1 | 1080.9 | 1261.3 |
| 2614-29 | 95.09 | 109.22 | 127.65 | 953.1 | 1095 | 1280.4 |
| 2614-30 | 94 | 107.83 | 125.91 | 941.9 | 1081.2 | 1262.8 |
| 2614-31 | 93.31 | 107.27 | 125.47 | 928.2 | 1066.5 | 1247.3 |
| 2614-32 | 95.71 | 110.17 | 129.06 | 958.9 | 1103.6 | 1292.7 |

**Sheet: G\_vs\_P**

| G (µW/K) against N2 pressure, 25 °C, 50 °C overtemperature |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Column headings are pressure in Torr. "Zero" = base pressure, &lt; 1E-5 Torr. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| S/N | Zero | 0.001 | 0.003 | 0.01 | 0.03 | 0.1 | 0.3 | 1 | 3 | 10 | 30 | 100 | 300 | 500 | 760 |
| 2614-01 | 12.101 | 12.1331 | 12.1892 | 12.4086 | 13.015 | 15.1155 | 20.8799 | 38.628 | 75.2806 | 133.084 | 173.148 | 193.903 | 201.195 | 202.75 | 203.576 |
| 2614-02 | 11.6719 | 11.7035 | 11.7661 | 11.9826 | 12.5991 | 14.7292 | 20.5761 | 38.6714 | 76.394 | 137.065 | 180.03 | 202.463 | 210.306 | 212.065 | 213.075 |
| 2614-03 | 12.1794 | 12.2132 | 12.2746 | 12.4979 | 13.1131 | 15.2632 | 21.1525 | 39.3468 | 77.0814 | 137.241 | 179.414 | 201.275 | 209.006 | 210.66 | 211.514 |
| 2614-04 | 12.8096 | 12.8393 | 12.8996 | 13.1242 | 13.7571 | 15.9435 | 21.9401 | 40.4249 | 78.8271 | 140.001 | 182.91 | 205.155 | 212.89 | 214.627 | 215.541 |
| 2614-05 | 11.6297 | 11.664 | 11.7239 | 11.9441 | 12.5708 | 14.7429 | 20.6866 | 39.0398 | 76.9317 | 136.998 | 178.804 | 200.418 | 207.939 | 209.62 | 210.535 |
| 2614-06 | 12.1629 | 12.1882 | 12.2616 | 12.479 | 13.1163 | 15.3033 | 21.3056 | 39.8279 | 78.0841 | 138.515 | 180.497 | 202.2 | 209.651 | 211.302 | 212.258 |
| 2614-08 | 11.947 | 11.9781 | 12.0423 | 12.2607 | 12.8601 | 14.9826 | 20.7685 | 38.6085 | 75.5339 | 134.142 | 174.91 | 196.013 | 203.391 | 204.987 | 205.923 |
| 2614-09 | 12.1136 | 12.1466 | 12.2069 | 12.4278 | 13.0453 | 15.201 | 21.093 | 39.3273 | 77.1859 | 137.793 | 180.388 | 202.602 | 210.321 | 212 | 212.954 |
| 2614-10 | 11.4525 | 11.4817 | 11.5456 | 11.7616 | 12.3809 | 14.525 | 20.4071 | 38.542 | 76.1013 | 135.814 | 177.509 | 199.096 | 206.562 | 208.285 | 209.167 |
| 2614-11 | 11.6709 | 11.6971 | 11.7712 | 11.9906 | 12.6305 | 14.8419 | 20.8976 | 39.5447 | 77.9967 | 138.602 | 180.508 | 202.147 | 209.717 | 211.334 | 212.258 |
| 2614-12 | 12.2017 | 12.2343 | 12.2988 | 12.5184 | 13.1379 | 15.2857 | 21.1896 | 39.4274 | 77.3244 | 137.952 | 180.563 | 202.7 | 210.523 | 212.202 | 213.148 |
| 2614-13 | 12.0364 | 12.0647 | 12.134 | 12.353 | 12.9813 | 15.1458 | 21.1058 | 39.4374 | 77.3565 | 137.441 | 179.226 | 200.852 | 208.309 | 210.055 | 210.923 |
| 2614-14 | 12.5902 | 12.6237 | 12.6864 | 12.9072 | 13.5386 | 15.7382 | 21.767 | 40.3208 | 78.6375 | 139.129 | 181.136 | 202.89 | 210.448 | 212.132 | 213.064 |
| 2614-15 | 11.8179 | 11.8491 | 11.9139 | 12.1381 | 12.7789 | 14.9923 | 21.0502 | 39.7146 | 78.0515 | 138.307 | 179.81 | 201.15 | 208.599 | 210.264 | 211.109 |
| 2614-16 | 12.1065 | 12.1428 | 12.2021 | 12.429 | 13.0694 | 15.3207 | 21.4332 | 40.267 | 79.0523 | 140.11 | 182.379 | 203.93 | 211.563 | 213.299 | 214.166 |
| 2614-17 | 12.8087 | 12.8462 | 12.9038 | 13.1398 | 13.7764 | 15.9979 | 22.1076 | 40.8906 | 79.5287 | 140.35 | 182.283 | 203.83 | 211.431 | 213.117 | 214.003 |
| 2614-18 | 11.7976 | 11.832 | 11.8958 | 12.1246 | 12.7755 | 15.0295 | 21.1976 | 40.0774 | 78.6639 | 138.424 | 179.018 | 199.64 | 206.783 | 208.411 | 209.241 |
| 2614-19 | 11.7517 | 11.7828 | 11.8451 | 12.0585 | 12.674 | 14.7882 | 20.6122 | 38.572 | 75.8772 | 135.347 | 177.094 | 198.795 | 206.355 | 208.034 | 208.879 |
| 2614-20 | 12.0388 | 12.0755 | 12.1364 | 12.3609 | 13.0098 | 15.2383 | 21.3399 | 40.1901 | 79.2427 | 141.268 | 184.709 | 207.025 | 214.901 | 216.63 | 217.544 |
| 2614-21 | 12.0359 | 12.0636 | 12.1359 | 12.3522 | 12.9829 | 15.1765 | 21.1621 | 39.6337 | 77.7155 | 137.81 | 179.474 | 200.977 | 208.435 | 210.069 | 211.001 |
| 2614-22 | 12.329 | 12.3614 | 12.4235 | 12.644 | 13.2795 | 15.4588 | 21.4352 | 39.8994 | 78.237 | 139.43 | 182.392 | 204.696 | 212.487 | 214.276 | 215.176 |
| 2614-24 | 12.0927 | 12.1254 | 12.1868 | 12.4069 | 13.042 | 15.2167 | 21.1965 | 39.6447 | 77.8099 | 138.376 | 180.664 | 202.573 | 210.216 | 211.939 | 212.802 |
| 2614-25 | 11.7992 | 11.8289 | 11.9014 | 12.1139 | 12.7346 | 14.8835 | 20.7566 | 38.8993 | 76.4547 | 136.037 | 177.556 | 198.935 | 206.526 | 208.226 | 209.147 |
| 2614-26 | 12.1203 | 12.153 | 12.2255 | 12.4486 | 13.0995 | 15.3476 | 21.4754 | 40.3174 | 78.7501 | 138.273 | 178.744 | 199.296 | 206.382 | 207.992 | 208.828 |
| 2614-27 | 12.8101 | 12.8437 | 12.9065 | 13.128 | 13.7625 | 15.9592 | 21.9681 | 40.5052 | 78.7594 | 139.099 | 180.93 | 202.5 | 210.059 | 211.639 | 212.602 |
| 2614-28 | 12.4713 | 12.4953 | 12.5651 | 12.7843 | 13.4118 | 15.5847 | 21.5393 | 39.8993 | 77.9499 | 138.374 | 180.535 | 202.456 | 210.056 | 211.844 | 212.661 |
| 2614-29 | 11.291 | 11.3251 | 11.3831 | 11.6073 | 12.2217 | 14.3717 | 20.2523 | 38.4522 | 76.3518 | 137.101 | 179.908 | 202.227 | 209.982 | 211.822 | 212.791 |
| 2614-30 | 12.0031 | 12.0324 | 12.096 | 12.3006 | 12.8985 | 14.9654 | 20.6321 | 38.1507 | 74.7081 | 133.347 | 174.885 | 196.55 | 204.14 | 205.813 | 206.708 |
| 2614-31 | 11.7624 | 11.7902 | 11.8473 | 12.0772 | 12.6746 | 14.7776 | 20.5566 | 38.4052 | 75.5136 | 134.983 | 176.881 | 198.639 | 206.311 | 207.972 | 208.918 |
| 2614-32 | 12.2565 | 12.2907 | 12.3512 | 12.5795 | 13.2195 | 15.4536 | 21.5388 | 40.2635 | 78.7149 | 138.881 | 180.186 | 201.427 | 208.712 | 210.369 | 211.232 |

**Sheet: Gas**

| G (µW/K) in N2, Ar and He, 25 °C, 50 °C overtemperature |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Column headings are true pressure in Torr from the diaphragm gauges (not gas dependent). |   |   |   |   |   |   |   |   |   |   |   |   |
| S/N | Gas | Zero | 0.01 | 0.03 | 0.1 | 0.3 | 1 | 3 | 10 | 30 | 100 | 760 |
| 2614-03 | N2 | 12.1794 | 12.4979 | 13.1131 | 15.2632 | 21.1525 | 39.3468 | 77.0814 | 137.241 | 179.414 | 201.275 | 211.514 |
| 2614-03 | Ar | 12.1794 | 12.3738 | 12.7579 | 14.0782 | 17.7384 | 29.089 | 52.8454 | 92.1399 | 122.644 | 139.796 | 147.562 |
| 2614-03 | He | 12.1794 | 12.5615 | 13.3193 | 15.9574 | 23.4034 | 48.7884 | 115.473 | 297.474 | 585.904 | 899.46 | 1128.42 |
| 2614-10 | N2 | 11.4525 | 11.7616 | 12.3809 | 14.525 | 20.4071 | 38.542 | 76.1013 | 135.814 | 177.509 | 199.096 | 209.167 |
| 2614-10 | Ar | 11.4525 | 11.6419 | 12.0276 | 13.3546 | 17.0145 | 28.3594 | 52.0198 | 91.1153 | 121.217 | 138.04 | 145.679 |
| 2614-10 | He | 11.4525 | 11.8256 | 12.5889 | 15.2162 | 22.681 | 48.0604 | 114.721 | 296.29 | 584.544 | 897.901 | 1124.49 |
| 2614-15 | N2 | 11.8179 | 12.1381 | 12.7789 | 14.9923 | 21.0502 | 39.7146 | 78.0515 | 138.307 | 179.81 | 201.15 | 211.109 |
| 2614-15 | Ar | 11.8179 | 12.0138 | 12.4001 | 13.7658 | 17.4918 | 29.0461 | 53.083 | 92.3711 | 122.443 | 139.275 | 146.896 |
| 2614-15 | He | 11.8179 | 12.2126 | 12.9904 | 15.7349 | 23.4713 | 49.7784 | 118.731 | 305.195 | 596.922 | 909.725 | 1132.46 |
| 2614-20 | N2 | 12.0388 | 12.3609 | 13.0098 | 15.2383 | 21.3399 | 40.1901 | 79.2427 | 141.268 | 184.709 | 207.025 | 217.544 |
| 2614-20 | Ar | 12.0388 | 12.2382 | 12.6352 | 14.0171 | 17.8063 | 29.5481 | 54.0326 | 94.1722 | 125.113 | 142.135 | 150 |
| 2614-20 | He | 12.0388 | 12.4433 | 13.2355 | 16.0084 | 23.899 | 50.6793 | 120.957 | 311.692 | 611.668 | 936.218 | 1168.09 |
| 2614-29 | N2 | 11.291 | 11.6073 | 12.2217 | 14.3717 | 20.2523 | 38.4522 | 76.3518 | 137.101 | 179.908 | 202.227 | 212.791 |
| 2614-29 | Ar | 11.291 | 11.4823 | 11.8519 | 13.1839 | 16.7824 | 28.0551 | 51.7379 | 91.1881 | 122.108 | 139.58 | 147.486 |
| 2614-29 | He | 11.291 | 11.6743 | 12.4275 | 15.084 | 22.5859 | 48.1429 | 115.345 | 298.794 | 590.4 | 909.887 | 1142.04 |

**Sheet: Temp**

| G (µW/K) against ambient temperature, 50 °C overtemperature, N2 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Eight parts. 25 °C values are from the main sweep. |   |   |   |   |   |   |   |   |   |   |
| S/N | Zero, -20 °C | Zero, 0 °C | Zero, 25 °C | Zero, 50 °C | Zero, 85 °C | 760 Torr, -20 °C | 760 Torr, 0 °C | 760 Torr, 25 °C | 760 Torr, 50 °C | 760 Torr, 85 °C |
| 2614-01 | 11.765 | 11.9105 | 12.101 | 12.3008 | 12.6027 | 187.437 | 194.654 | 203.576 | 212.296 | 224.284 |
| 2614-05 | 11.3133 | 11.4505 | 11.6297 | 11.8193 | 12.1008 | 194.83 | 201.844 | 210.535 | 219.021 | 230.649 |
| 2614-11 | 11.3583 | 11.4957 | 11.6709 | 11.858 | 12.1396 | 196.21 | 203.396 | 212.258 | 220.928 | 232.918 |
| 2614-14 | 12.2486 | 12.3964 | 12.5902 | 12.7944 | 13.1041 | 196.664 | 203.951 | 213.064 | 221.942 | 234.145 |
| 2614-18 | 11.4731 | 11.614 | 11.7976 | 11.9945 | 12.2843 | 193.331 | 200.442 | 209.241 | 217.867 | 229.658 |
| 2614-24 | 11.7583 | 11.9025 | 12.0927 | 12.2933 | 12.5939 | 195.955 | 203.489 | 212.802 | 221.945 | 234.464 |
| 2614-28 | 12.1032 | 12.2614 | 12.4713 | 12.693 | 13.018 | 195.428 | 203.125 | 212.661 | 221.991 | 234.812 |
| 2614-32 | 11.9339 | 12.0717 | 12.2565 | 12.4517 | 12.7434 | 194.822 | 202.189 | 211.232 | 220.134 | 232.27 |

**Sheet: Dynamics**

| Speed |   |   |   |
|---|---|---|---|
| Thermal time constant: open loop, small current step, 63 %.  Step response: EVB-21 closed loop, N2 step 1 to 10 Torr through the fast valve, time to 90 %. |   |   |   |
| S/N | Thermal time constant, zero pressure (ms) | Thermal time constant, 760 Torr N2 (ms) | Step response t90, EVB-21 (ms) |
| 2614-01 | 48.6 | 2.85 | 4.1 |
| 2614-05 | 50.1 | 2.67 | 4.1 |
| 2614-11 | 49.7 | 2.71 | 4.6 |
| 2614-14 | 46.1 | 2.76 | 4.4 |
| 2614-18 | 49.2 | 2.76 | 4.3 |
| 2614-24 | 47.1 | 2.7 | 3.8 |
| 2614-28 | 46.8 | 2.75 | 4.4 |
| 2614-32 | 45.6 | 2.73 | 3.8 |

**Sheet: Noise**

| RMS noise of G at zero pressure |   |
|---|---|
| EVB-21, 10 Hz bandwidth, 60 s record. |   |
| S/N | G noise, rms (nW/K) |
| 2614-01 | 0.89 |
| 2614-05 | 0.79 |
| 2614-11 | 0.97 |
| 2614-14 | 0.76 |
| 2614-18 | 0.93 |
| 2614-24 | 0.9 |
| 2614-28 | 0.75 |
| 2614-32 | 0.84 |

**Sheet: FT\_limits**

| Final test limits, program FT-21 rev 2 (2026-06-30) |   |   |   |   |
|---|---|---|---|---|
| 100 % tested at 25 °C. Guard band is already in these numbers. |   |   |   |   |
| Parameter | Condition | Min | Max | Unit |
| RH | 0.1 mA | 100 | 120 | Ω |
| RA | 0.05 mA | 1000 | 1200 | Ω |
| RA / RH | from the two above | 9.8 | 10.2 |   |
| G at 760 Torr | N2, 50 °C overtemperature | 195 | 230 | µW/K |
| Insulation, any lead to case | 50 V DC | 100 |   | MΩ |
| Helium leak, header and seals | cap side evacuated, mesh masked |   | 0 | atm·cm³/s |

## SVP-21\_reference\_circuit.png

[Open the file](inputs/SVP-21_reference_circuit.png) · picture, 118 KB

Picture, 1804 x 1122 pixels (118 KB).

## SVP-21\_release\_notes.docx

[Open the file](inputs/SVP-21_release_notes.docx) · Word document, 40 KB

**SVP-21 release notes**

Everything about the part that is not in Keisha’s workbook or on the outline drawing. Datasheet number is DS-0021, first issue is Rev A.

#### What it is

Same idea as the SVP-11, smaller membrane, shallower cavity. Two changes a customer will notice. It goes ten times lower, 0.001 Torr instead of 0.01. And the ambient reference resistor RA is now on the chip, on the solid silicon next to the membrane, same platinum as the heater, so nobody has to glue a Pt1000 to the header. Still a passive part: no electronics, no stored calibration.

Range we claim: 0.001 to 100 Torr, N2 and dry air. Split the accuracy into 0.001 to 0.01 and 0.01 to 100. It keeps responding up to atmosphere, but above 100 Torr it is indication only, same as the SVP-11 and for the same reason. We have no reference below 0.001 Torr, so no accuracy there either, only resolution.

Who wants it: vacuum-insulated pipe and dewars, freeze dryers, foreline monitoring, small leak-check instruments, getter-pumped packages.

#### Ratings

| **Parameter**                                            | **Rating**                             | **Where it comes from**                              |
|----------------------------------------------------------|----------------------------------------|------------------------------------------------------|
| Heater temperature, absolute max                         | 200 °C                                 | Burn-out test failed at 340 °C, derated              |
| Heater current with no temperature control, any pressure | 2.5 mA                                 | Keeps heater below 200 °C in vacuum at 85 °C ambient |
| Overtemperature, continuous                              | 80 °C max, 50 °C recommended           | Design. All data are at 50 °C                        |
| Absolute pressure                                        | 3 atm (2300 Torr)                      | Proof test                                           |
| Voltage, any lead to case                                | 50 V                                   | Design                                               |
| Operating ambient                                        | -20 to 85 °C                           | Characterized                                        |
| Storage                                                  | -40 to 125 °C                          | Temperature cycling                                  |
| Bakeout, heater off                                      | 125 °C, 48 h                           | Tested on 6 parts, G0 moved less than 0.3 %          |
| Hand solder                                              | 350 °C, 3 s, at least 3 mm from header | Same header as SVP-11                                |
| ESD, human body model                                    | 500 V                                  | Tested                                               |

#### Reference circuit

PNG is in the folder. It is the EVB-21 front end. With typical parts it holds the heater at 50 °C over ambient and RH sits at 126 Ω when hot. RA / RH varies a little from part to part, which moves the overtemperature by a few degrees. That is fine because the zero and atmosphere calibration takes it out.

On a 5 V supply VB tops out at about 4.0 V. Nitrogen and argon never get near that. Helium does, somewhere around 60 Torr, and the output just sits there. Please say so. Keisha’s helium data above that came from the source meter, not the board.

R1 and R3 must be the 10 ppm parts. Keep R1 and Q1 a couple of centimetres from the sensor, they warm the header.

#### Qualification

| **Test**            | **Condition**                                              | **Result**                         |
|---------------------|------------------------------------------------------------|------------------------------------|
| Temperature cycling | -40 to 125 °C, 100 cycles                                  | 0 of 12 failed                     |
| Mechanical shock    | 500 g, 1 ms, 3 axes                                        | 0 of 12 failed                     |
| Fast venting        | 760 to 0.01 Torr and back, vent in 0.1 s, 10,000 cycles    | 0 of 6 failed                      |
| Operating life      | 1000 h, 50 °C overtemperature, 25 °C ambient, rough vacuum | G0 moved 0.4 % max, 10 parts       |
| Damp heat           | 40 °C, 93 % RH, 500 h, unpowered                           | 0 of 10 failed, G0 moved 0.6 % max |

#### Handling and materials

- Mounting and handling are the same as the SVP-11, including the 8.6 mm hole and the epoxy. The mesh stops lint and solder balls. It does not stop flux, liquid or compressed air.

- Orientation does not matter below 100 Torr.

- Exposed to the vacuum: silicon, silicon nitride, silicon dioxide, platinum, gold, die attach epoxy, nickel cap, 316L stainless mesh, nickel and gold plated Kovar, sealing glass.

- Clean, dry, non-corrosive gas only. Water vapour, hydrogen and CO2 have not been measured.

#### Order codes

| **Code**   | **What**                                         |
|------------|--------------------------------------------------|
| SVP-21-10  | Tray of 10                                       |
| SVP-21-100 | 10 trays of 10                                   |
| EVB-21     | Evaluation board, one SVP-21 fitted, USB readout |

#### Not for customers

Membrane is 0.9 µm nitride/oxide/nitride over a 60 µm cavity, run at Lakeshore MEMS Foundry. One lot so far, 2614. Lots 2 and 3 are due in September and November.
