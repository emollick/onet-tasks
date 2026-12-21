# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## D-4410\_DB\_outline\_RevB.pdf

[Open the file](inputs/D-4410_DB_outline_RevB.pdf) · PDF, 34 KB

```
MODEL
A
B
C
D
E
F SLOT
G
H
J
DB-14
19.25
20.50
17.75
14.00
12.00
0.44 x 0.88
11.00
5.00
1.50
DB-18
23.50
24.75
20.00
18.00
14.00
0.44 x 0.88
15.00
5.13
1.50
DB-24
30.75
31.75
24.25
24.00
17.00
0.56 x 1.00
21.50
5.50
1.88
DB-30
38.00
39.25
29.50
30.00
21.00
0.56 x 1.00
28.00
5.88
2.25
MODEL
OIL PORTS (2)
DRY WEIGHT, LB
DB-14
#16 SAE O-ring, 1-5/16-12 UN-2B
70
DB-18
#20 SAE O-ring, 1-5/8-12 UN-2B
98
DB-24
2 in SAE Code 61 4-bolt flange
172
DB-30
2-1/2 in SAE Code 61 4-bolt flange
298
NOTES:
1. ALL DIMENSIONS IN INCHES. NOT TO SCALE. VIEWS SHOW DB-24.
2. OVERALL DIMENSIONS ± 0.25. MOUNTING AND PORT DIMENSIONS ± 0.06.
3. A IS MEASURED OVER THE PORTS. C IS MEASURED OVER THE STANDARD
    THREE-PHASE TEFC MOTOR.
4. CODE 61 FLANGE HALVES AND BOLTS BY OTHERS.
5. LOWER PORT IS OIL IN. UPPER PORT IS OIL OUT.
DELRAY HEAT TRANSFER CO.
DETROIT, MI
OUTLINE, DB SERIES AIR-COOLED OIL COOLER
DRAWING NO.
D-4410
REV
B
DRAWN
B. JONES
DATE
11/19/2026
REV
DESCRIPTION
DATE
A
RELEASED FOR PROTOTYPE BUILD
08/27/2026
B
DB-30 SLOT SPACING WAS 28.00, NOW 30.00
11/19/2026
J
DISCHARGE FACE
PORT SIDE
AIR OUT
AIR IN
A
D
B
C
E
H
G
OIL OUT
OIL IN
F  SLOT (4)
```

## DB\_configuration\_Rev3.xlsx

[Open the file](inputs/DB_configuration_Rev3.xlsx) · Excel workbook, 8 KB

**Sheet: Model data**

| Item | DB-14 | DB-18 | DB-24 | DB-30 |
|---|---|---|---|---|
| Fan diameter, in | 14 | 18 | 24 | 30 |
| Motor, HP | 1/2 | 3/4 | 1-1/2 | 3 |
| Motor speed, RPM | 1750 | 1750 | 1750 | 1160 |
| NEMA frame | 56 | 56 | 145T | 213T |
| Maximum oil flow, GPM | 30 | 50 | 100 | 150 |
| Oil ports (2) | #16 SAE O-ring, 1-5/16-12 | #20 SAE O-ring, 1-5/8-12 | 2 in SAE Code 61 flange | 2-1/2 in SAE Code 61 flange |
| Oil volume, gal | 0.5 | 0.8 | 1.9 | 3.6 |
| Dry weight, lb | 70 | 98 | 172 | 298 |
| Shipping weight, lb | 92 | 124 | 214 | 361 |
| Core part no. | 31-2214 | 31-2218 | 31-2224 | 31-2230 |
| Lead time, std | Stock | Stock | Stock | 3 weeks |

**Sheet: Motors**

| Motor code | Power supply, 60 Hz | DB-14, FLA | DB-18, FLA | DB-24, FLA | DB-30, FLA |
|---|---|---|---|---|---|
| 1 | 115/230 V, 1 phase | 8.0/4.0 | 10.4/5.2 | not offered | not offered |
| 3 | 208-230/460 V, 3 phase | 2.1-2.0/1.0 | 2.8-2.6/1.3 | 4.9-4.6/2.3 | 9.4-9.0/4.5 |
| 5 | 575 V, 3 phase | 0.8 | 1.0 | 1.8 | 3.6 |
| FLA is nameplate full load amps. TEFC, 1.15 SF. Starter and overloads by others. |   |   |   |   |   |

**Sheet: Order code**

| Format:  DB-18 - 1 - 00 - 140 - E |   |   |   |
|---|---|---|---|
| Position | Code | Meaning | Available on |
| 1 Model | DB-14, DB-18, DB-24, DB-30 | Cooler size by fan diameter | All |
| 2 Motor | 1 | 115/230 V, 1 phase, 60 Hz | DB-14, DB-18 |
| 2 Motor | 3 | 208-230/460 V, 3 phase, 60 Hz | All |
| 2 Motor | 5 | 575 V, 3 phase, 60 Hz | All |
| 3 Bypass valve | 00 | None | All |
| 3 Bypass valve | 30 | Internal bypass, opens at 30 psi | DB-14, DB-18, DB-24 |
| 3 Bypass valve | 60 | Internal bypass, opens at 60 psi | DB-14, DB-18, DB-24 |
| 4 Fan thermostat | 000 | None, fan runs with the motor supply | All |
| 4 Fan thermostat | 120 | Switch in the oil inlet, closes at 120 °F rising, opens at 105 °F | All |
| 4 Fan thermostat | 140 | Switch in the oil inlet, closes at 140 °F rising, opens at 125 °F | All |
| 5 Finish | S | Standard polyester powder coat on steel, bare core | All |
| 5 Finish | E | Epoxy-coated core and shroud, for washdown and coolant mist | All |
| Thermostat is a pilot switch, 10 A at 120 VAC. It operates the motor starter coil. It does not carry motor current. |   |   |   |

**Sheet: Revisions**

| Rev | Date | By | Change |
|---|---|---|---|
| 1 | 10/02/2026 | C. Pena | First issue |
| 2 | 10/30/2026 | C. Pena | Added code 5, 575 V |
| 3 | 12/02/2026 | C. Pena | Removed internal bypass from DB-30. Released. |

## DB\_isometric.png

[Open the file](inputs/DB_isometric.png) · picture, 394 KB

Picture, 1102 x 1092 pixels (394 KB).

## DB\_outline\_views.png

[Open the file](inputs/DB_outline_views.png) · picture, 219 KB

Picture, 2250 x 1200 pixels (219 KB).

## ER-0612\_DB\_release\_notes.docx

[Open the file](inputs/ER-0612_DB_release_notes.docx) · Word document, 38 KB

**Delray Heat Transfer Co.**

**Engineering release notes ER-0612**

To: Monique Tesfaye, Abebe Miller  
From: Chidi Pena, Engineering Manager  
Date: December 3, 2026  
Re: DB Series, what can go in print

The DB Series is released at DB-14, DB-18, DB-24 and DB-30. Testing finished November 20. Bradley's lab workbook, the configuration workbook and drawing D-4410 Rev B are all current. Anything in this note can be published, apart from the last section. The test report itself stays in house.

#### Construction and limits

| **Item**                 | **DB Series**                                                           |
|--------------------------|-------------------------------------------------------------------------|
| Core                     | Vacuum-brazed aluminum, bar-and-plate, two-pass on the oil side         |
| Shroud, base, guard      | Carbon steel, polyester powder coat, RAL 7035 gray                      |
| Maximum working pressure | 300 psi                                                                 |
| Factory pressure test    | Every core, 450 psi                                                     |
| Maximum oil temperature  | 250 °F                                                                  |
| Ambient temperature      | 104 °F maximum (motor limit)                                            |
| Fan and guard            | Polypropylene axial fan, OSHA-style wire guard                          |
| Airflow                  | Fan blows through the core. The motor sits in the entering air.         |
| Motors                   | TEFC, 1.15 service factor, UL recognized and CSA certified. 60 Hz only. |

#### Ratings

Use the LX rules. Reduce the lab data to HP at 40 °F ETD with the 210 constant, then publish 95% of tested heat rejection. Publish pressure drop and sound as tested. Show each point at its nominal flow. The flow was held close enough that no correction is needed.

Testing was on ISO VG 46 at 140 °F average, which is 100 SSU. The bar-and-plate core reacts to thick oil differently from the LX tube core, so it has its own factors:

| **Average oil viscosity, SSU** | **50** | **100** | **200** | **300** | **400** | **500** |
|--------------------------------|--------|---------|---------|---------|---------|---------|
| Heat load multiplier           | 0.95   | 1.00    | 1.11    | 1.20    | 1.28    | 1.35    |
| Pressure drop multiplier       | 0.77   | 1.00    | 1.60    | 2.20    | 2.80    | 3.40    |

The oil viscosity table in LX-214 is only oil data and can be reused as it is.

#### Installation

- Clearance is the same rule as LX: one fan diameter on the motor side, two on the discharge side. Please give it in inches for each size.

- Standard mounting is upright with air moving horizontally. Air straight up is also fine. Do not mount it with air blowing down, because the motor then sits in rising hot air when the fan is off.

- Oil enters the lower port and leaves the upper port. In the air-up position, pipe the outlet so the core stays full and bleed air at start-up.

- Use flexible hose at both ports. The aluminum ports must not carry pipe load. Use a backup wrench on the SAE O-ring fittings.

- Recommend a bypass valve for cold starts below 50 °F and for return lines with surges. The internal bypass fits DB-14, DB-18 and DB-24. DB-30 needs an external relief valve by the customer.

- Cleaning: blow out from the core face against normal airflow, 60 psi air maximum, nozzle square to the fins. Water and mild soap are fine. No caustic or acid cleaners on aluminum.

#### Fluids

Petroleum and PAO hydraulic and lubricating oils are approved. Water glycol needs a factory review. Do not use with plain water or phosphate ester. Published ratings are for oil only.

#### Replacing LX units

LX stays available as a spare through December 31, 2027. The normal replacements are below. The slot pattern and port types differ, so each change needs the adapter rail kit and new port fittings. DB has a higher pressure drop than LX at the same flow, so check it.

| **LX model** | **DB replacement** | **Adapter rail kit** |
|--------------|--------------------|----------------------|
| LX-12        | DB-14              | ARK-1214             |
| LX-16        | DB-18              | ARK-1618             |
| LX-20        | DB-24              | ARK-2024             |
| LX-26        | DB-30              | ARK-2630             |

#### Not in print, please

We have no ASME code stamp, CE mark or hazardous location rating on this product, so the bulletin should not suggest any. The warranty wording is the same as LX.

Chidi

## Kevin\_DB\_bulletin\_questions.eml

[Open the file](inputs/Kevin_DB_bulletin_questions.eml) · email, 1 KB

```
From: Kevin Jacobs <kjacobs@delrayheattransfer.com>
To: Abebe Miller <amiller@delrayheattransfer.com>
Cc: Monique Tesfaye <mtesfaye@delrayheattransfer.com>
Date: Fri, 04 Dec 2026 10:42:00 -0500
Subject: DB bulletin, what people ask me on the phone

Hi Abebe,

Monique said you are doing the DB bulletin, so here is what I get asked every week. If the answers are in print, my phone gets quieter.

1. Do you have 575 V? (Windsor, always Windsor.)
2. How close can I put it to a wall?
3. Can I lay it down so the air blows up?
4. What replaces my LX-20, and will it bolt to the same holes?
5. Do I need a bypass valve?
6. Does the fan thermostat wire straight to the motor?

For the sizing example, here is a real one from Jeffrey Lockhart at Wyandotte Fluid Power. It is about as ordinary as they come. Please leave his name and the customer's out of it.

- 60 HP hydraulic power unit on a trim press, no measured heat load
- 40 GPM return line, ISO VG 68
- Oil entering the cooler no hotter than 125 F, so about 120 F average
- Plant gets to 90 F in July
- Return line can stand 20 psi through the cooler
- 460 V, 3 phase
- Wants the 30 psi bypass, the 120 F thermostat and standard finish

It would be nice if the example ended with the full order code.

Thanks,
Kevin

Kevin Jacobs
Inside Sales, Delray Heat Transfer Co.
(313) 555-0148 x112
```

## LR-2611\_DB\_thermal\_test.xlsx

[Open the file](inputs/LR-2611_DB_thermal_test.xlsx) · Excel workbook, 9 KB

**Sheet: Test info**

| DB Series thermal test, lab report LR-2611 |   |
|---|---|
| Item | Detail |
| Lab | Delray Heat Transfer Co., test cell 2 |
| Tested by | Bradley Gomez |
| Dates | November 9 to November 20, 2026 |
| Test fluid | ISO VG 46 hydraulic oil, 100 SSU at 140 °F |
| Average oil temperature | Held at 140 °F ± 2 °F |
| Oil flow | Turbine meter TM-07, cal due 04/2027 |
| Temperatures | 4-wire RTD pairs, oil in and oil out. Air in is the average of 4 thermocouples at the fan inlet. |
| Pressure drop | Differential transmitter across the ports |
| Motor | Standard 3-phase motor, 460 V, 60 Hz |
| Barometer | 29.2 to 29.5 in Hg |
| Heat rejection formula | Q (Btu/h) = 210 × GPM × (oil in − oil out).  1 HP = 2,545 Btu/h |
| ETD | Oil in − air in |
| Note | Raw readings only. Nothing in this workbook has been converted to 40 °F ETD or derated. |

**Sheet: Thermal runs**

| Run | Date | Model | Nominal flow, GPM | Measured flow, GPM | Oil in, °F | Oil out, °F | Air in, °F | Pressure drop, psi | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| 14-01 | 2026-11-09 | DB-14 | 5 | 4.9 | 150.76 | 128.39 | 74.67 | 1.4 |   |
| 14-02 | 2026-11-09 | DB-14 | 10 | 10.1 | 145.99 | 132.61 | 77.5 | 3.4 |   |
| 14-03 | 2026-11-09 | DB-14 | 15 | 15 | 144.35 | 134.25 | 77.05 | 5.9 |   |
| 14-04 | 2026-11-10 | DB-14 | 20 | 19.9 | 144.68 | 136 | 74.6 | 9 |   |
| 14-05 | 2026-11-10 | DB-14 | 25 | 25.1 | 144.19 | 137.08 | 75.63 | 12.9 |   |
| 14-06 | 2026-11-10 | DB-14 | 30 | 30 | 142.25 | 136.27 | 75.97 | 16.9 |   |
| 18-01 | 2026-11-11 | DB-18 | 10 | 10.1 | 152.01 | 126.48 | 75.48 | 1.8 |   |
| 18-02 | 2026-11-11 | DB-18 | 20 | 20.1 | 148.48 | 132.42 | 75.88 | 4.7 |   |
| 18-03 | 2026-11-11 | DB-18 | 30 | 30 | 145.31 | 133.6 | 88.42 | 8.5 | VOID. Air thermocouple 2 fell into the discharge stream. Rerun as 18-03R. |
| 18-03R | 2026-11-11 | DB-18 | 30 | 30.1 | 145.37 | 133.62 | 75.44 | 8.5 | Replaces 18-03 |
| 18-04 | 2026-11-12 | DB-18 | 40 | 39.9 | 144.31 | 134.83 | 74.81 | 13.2 |   |
| 18-05 | 2026-11-12 | DB-18 | 50 | 50 | 143.48 | 135.74 | 75.77 | 19.2 |   |
| 24-01 | 2026-11-16 | DB-24 | 20 | 20.1 | 152.61 | 126.7 | 73.62 | 1.7 |   |
| 24-02 | 2026-11-16 | DB-24 | 40 | 40 | 148.27 | 132.19 | 74.98 | 4.4 |   |
| 24-03 | 2026-11-16 | DB-24 | 60 | 60 | 145.52 | 133.69 | 74.44 | 8.1 |   |
| 24-04 | 2026-11-17 | DB-24 | 80 | 80 | 144.29 | 135.03 | 75.31 | 12.9 |   |
| 24-05 | 2026-11-17 | DB-24 | 100 | 99.9 | 144.16 | 136.62 | 77.08 | 18.3 |   |
| 30-01 | 2026-11-18 | DB-30 | 30 | 29.9 | 155.57 | 124.54 | 76.76 | 1.8 |   |
| 30-02 | 2026-11-18 | DB-30 | 60 | 60 | 148.62 | 129.97 | 77.43 | 4.8 |   |
| 30-03 | 2026-11-18 | DB-30 | 90 | 90.1 | 146.78 | 132.93 | 76.98 | 8.8 |   |
| 30-04 | 2026-11-19 | DB-30 | 120 | 120 | 145.54 | 134.01 | 73.85 | 14 |   |
| 30-05 | 2026-11-19 | DB-30 | 150 | 150 | 144.69 | 135.22 | 75.3 | 20.5 | Steady state took 50 min |

**Sheet: Air and sound**

| Model | Airflow through clean core, CFM | Fan speed, RPM | Core static, in H2O | Front, dBA | Right, dBA | Left, dBA | Rear, dBA | Average, dBA |
|---|---|---|---|---|---|---|---|---|
| DB-14 | 940 | 1750 | 0.38 | 72 | 71 | 73 | 72 | 72 |
| DB-18 | 1980 | 1750 | 0.44 | 77 | 76 | 77 | 78 | 77 |
| DB-24 | 3860 | 1750 | 0.52 | 82 | 81 | 82 | 83 | 82 |
| DB-30 | 7050 | 1160 | 0.5 | 81 | 80 | 81 | 82 | 81 |
| Sound measured 3 ft from each side of the unit in open shop area. Background 58 dBA. |   |   |   |   |   |   |   |   |

## LX-214\_bulletin\_Rev2.docx

[Open the file](inputs/LX-214_bulletin_Rev2.docx) · Word document, 424 KB

| (picture) | **BULLETIN LX-214** |
|-----------------------|---------------------|

**LX Series Air-Cooled Oil Coolers**

AC motor driven \| 5 to 120 GPM \| 3 to 40 HP heat rejection at 40 °F ETD

[TABLE]

#### Specifications

|                           | **LX-12** | **LX-16** | **LX-20** | **LX-26** |
|---------------------------|-----------|-----------|-----------|-----------|
| Fan diameter, in          | 12        | 16        | 20        | 26        |
| Airflow, CFM              | 720       | 1,500     | 2,750     | 5,000     |
| Fan speed, RPM            | 1,750     | 1,750     | 1,750     | 1,160     |
| Motor, HP                 | 1/3       | 1/2       | 1         | 2         |
| Sound level, dBA at 3 ft  | 70        | 75        | 79        | 80        |
| Maximum oil flow, GPM     | 25        | 50        | 80        | 120       |
| Oil ports (2), NPT female | 1 in      | 1-1/4 in  | 1-1/2 in  | 2 in      |
| Oil volume, gal           | 0.4       | 0.7       | 1.4       | 2.7       |
| Dry weight, lb            | 52        | 81        | 134       | 226       |

| **Ratings and materials**   | **All sizes**                                      |
|-----------------------------|----------------------------------------------------|
| Maximum working pressure    | 250 psi                                            |
| Maximum oil temperature     | 300 °F                                             |
| Maximum ambient temperature | 104 °F (motor limit)                               |
| Core                        | Copper tubes, aluminum plate fins, steel headers   |
| Shroud, base and guard      | Carbon steel, polyester powder coat, RAL 7035 gray |

#### Performance

Ratings are for petroleum oil at 100 SSU average viscosity and sea level air. ETD is the entering temperature difference: oil entering the cooler minus air entering the cooler.

(picture)

**Table 1. Heat rejection and oil pressure drop**

| **Model** |     | **5** | **10** | **15** | **20** | **25** | **30** | **40** | **50** | **60** | **80** | **90** | **120** |
|-----------|-----|-------|--------|--------|--------|--------|--------|--------|--------|--------|--------|--------|---------|
| LX-12     | HP  | 3.5   | 4.6    | 5.2    | 5.6    | 5.9    | –      | –      | –      | –      | –      | –      | –       |
|           | psi | 0.9   | 2.3    | 4.0    | 6.2    | 8.8    | –      | –      | –      | –      | –      | –      | –       |
| LX-16     | HP  | –     | 7.4    | –      | 9.7    | –      | 11.0   | 11.9   | 12.5   | –      | –      | –      | –       |
|           | psi | –     | 1.3    | –      | 3.2    | –      | 5.9    | 9.4    | 13.5   | –      | –      | –      | –       |
| LX-20     | HP  | –     | –      | –      | 13.9   | –      | –      | 18.2   | –      | 20.6   | 22.1   | –      | –       |
|           | psi | –     | –      | –      | 1.3    | –      | –      | 3.4    | –      | 6.3    | 10.0   | –      | –       |
| LX-26     | HP  | –     | –      | –      | –      | –      | 25.0   | –      | –      | 32.9   | –      | 37.3   | 40.2    |
|           | psi | –     | –      | –      | –      | –      | 1.3    | –      | –      | 3.6    | –      | 6.8    | 10.8    |

*Column headings are oil flow in GPM. HP is heat rejection at 40 °F ETD. psi is oil pressure drop at 100 SSU. Published heat rejection is 95% of tested capacity.*

**Table 2. Viscosity correction factors, LX Series core**

| **Average oil viscosity, SSU** | **50** | **100** | **200** | **300** | **400** | **500** |
|--------------------------------|--------|---------|---------|---------|---------|---------|
| Heat load multiplier           | 0.96   | 1.00    | 1.09    | 1.16    | 1.22    | 1.28    |
| Pressure drop multiplier       | 0.80   | 1.00    | 1.50    | 2.00    | 2.50    | 3.00    |

**Table 3. Typical oil viscosity, SSU**

| **Oil grade** | **100 °F** | **110 °F** | **120 °F** | **130 °F** | **140 °F** | **160 °F** |
|---------------|------------|------------|------------|------------|------------|------------|
| ISO VG 32     | 165        | 130        | 110        | 90         | 80         | 60         |
| ISO VG 46     | 235        | 185        | 150        | 120        | 100        | 75         |
| ISO VG 68     | 355        | 270        | 210        | 165        | 135        | 95         |
| ISO VG 100    | 520        | 390        | 300        | 235        | 185        | 125        |

#### How to size a cooler

1.  Find the heat load in HP. Use a measured value if you have one: HP = GPM × 210 × oil temperature change (°F) ÷ 2,545. If not, use 30% of the input horsepower for a typical hydraulic power unit.

2.  Find the ETD. Subtract the highest expected ambient temperature from the highest oil temperature you will accept at the cooler inlet.

3.  Convert the heat load to the 40 °F rating basis. Rated HP needed = heat load × 40 ÷ ETD.

4.  Correct for viscosity. Multiply by the heat load multiplier in Table 2.

5.  Choose the model. In Table 1, pick the smallest model whose HP at your oil flow is equal to or above the result.

6.  Check the pressure drop. Multiply the Table 1 value by the pressure drop multiplier in Table 2 and compare it with what the line can stand.

##### Example

A 25 HP power unit returns 20 GPM of ISO VG 100 oil. Oil entering the cooler must stay at or below 145 °F in a 100 °F room. Average viscosity is about 200 SSU.

| **Step**          | **Calculation**                           | **Result** |
|-------------------|-------------------------------------------|------------|
| 1\. Heat load     | 25 HP × 0.30                              | 7.5 HP     |
| 2\. ETD           | 145 − 100                                 | 45 °F      |
| 3\. Rating basis  | 7.5 × 40 ÷ 45                             | 6.7 HP     |
| 4\. Viscosity     | 6.67 × 1.09                               | 7.3 HP     |
| 5\. Model         | At 20 GPM: LX-12 = 5.6 HP, LX-16 = 9.7 HP | LX-16      |
| 6\. Pressure drop | 3.2 × 1.50                                | 4.8 psi    |

#### Electrical data

| **Motor code** | **Power supply, 60 Hz** | **LX-12, 1/3 HP** | **LX-16, 1/2 HP** | **LX-20, 1 HP** | **LX-26, 2 HP** |
|----------------|-------------------------|-------------------|-------------------|-----------------|-----------------|
| 1              | 115/230 V, 1 phase      | 6.0/3.0 A         | 8.0/4.0 A         | –               | –               |
| 3              | 208-230/460 V, 3 phase  | 1.5-1.4/0.7 A     | 2.1-2.0/1.0 A     | 3.4-3.2/1.6 A   | 6.8-6.4/3.2 A   |

*Values are nameplate full load amps. All motors are TEFC with 1.15 service factor. Motor starter and overload protection by others.*

#### How to order

**LX-16 - 3 - 30 - 140**

| **Position**   | **Code**                   | **Meaning**                                     |
|----------------|----------------------------|-------------------------------------------------|
| Model          | LX-12, LX-16, LX-20, LX-26 | Cooler size                                     |
| Motor          | 1                          | 115/230 V, 1 phase, 60 Hz. LX-12 and LX-16 only |
|                | 3                          | 208-230/460 V, 3 phase, 60 Hz                   |
| Bypass valve   | 00                         | None                                            |
|                | 30                         | 30 psi bypass                                   |
| Fan thermostat | 000                        | None                                            |
|                | 140                        | Starts fan at 140 °F oil                        |

#### Dimensions

(picture)

| **Model** | **A** | **B** | **C** | **D** | **E** | **F slot**  | **G** | **H** | **J** |
|-----------|-------|-------|-------|-------|-------|-------------|-------|-------|-------|
| LX-12     | 17.00 | 18.25 | 16.25 | 12.50 | 10.50 | 0.44 x 0.88 | 9.50  | 4.75  | 1.75  |
| LX-16     | 21.25 | 22.50 | 18.25 | 16.50 | 12.50 | 0.44 x 0.88 | 13.50 | 4.75  | 1.75  |
| LX-20     | 26.00 | 27.25 | 21.00 | 20.50 | 14.50 | 0.56 x 1.00 | 17.75 | 5.00  | 2.00  |
| LX-26     | 32.50 | 33.75 | 25.75 | 26.50 | 18.00 | 0.56 x 1.00 | 23.75 | 5.25  | 2.25  |

*Dimensions in inches. Overall dimensions ± 0.25. Request a certified drawing before building pipe or bases.*

#### Installation and care

- Mount on a level, rigid base using all four slots. Leave one fan diameter clear on the motor side and two fan diameters clear on the discharge side.

- Pipe oil in at the lower port and out at the upper port so the core purges air. Use flexible hose at both ports.

- Use a bypass valve where cold oil or return line surges are expected.

- Wire to NEC and local codes. Check fan rotation before start-up. Air leaves through the core face.

- Blow dust out of the fins from the core face, opposite to normal airflow. Do this monthly in dirty plants.

#### Fluids

Suitable for petroleum and PAO hydraulic and lubricating oils. Consult the factory for water glycol and other fluids.

#### Warranty

Delray Heat Transfer Co. warrants the LX Series against defects in material and workmanship for 18 months from shipment or 12 months from start-up, whichever comes first. The warranty covers repair or replacement at our option. It does not cover corrosion, freezing, pressure above rating or damage from improper installation.

*Specifications may change without notice.*
