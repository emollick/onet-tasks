# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BMB-ENG-0491\_pilot\_arm\_service\_report.docx

[Open the file](inputs/BMB-ENG-0491_pilot_arm_service_report.docx) · Word document, 38 KB

#### Pilot retrieval arm, Store 3: service report

BMB-ENG-0491. Patrick Wells, Senior Service Engineer, Blue Mountain Biorepository. 28 November 2026. For Isabella Park and the Storage Steering Group.

##### 1. Summary

The pilot arm ran from 9 March to 9 November 2026 and made 1,940 picks. We stopped it because the gripper would no longer open reliably. I also cover the broken springs, the jaws-shut signal, nitrogen use and jaw setting. No samples were lost. One rack had to be recovered by hand on 6 November.

##### 2. Event log

| **Date** | **Picks** | **Event**                                                                                                                                |
|----------|-----------|------------------------------------------------------------------------------------------------------------------------------------------|
| 9 Mar    | 0         | Commissioned. Jaws set warm on the bench, as the manual says.                                                                            |
| 10 Mar   | 6         | Cold: jaw opening 3.2 mm short of the bench setting. Reset cold through the glove port. Opened out again when the store was next warmed. |
| 22 Apr   | 410       | Jaws slow to open after a long idle period. Cleared after the store was warmed for other work.                                           |
| 18 May   | 655       | Warm-up and decontamination. Film of water on the gripper for most of the day before it dried.                                           |
| 2 Jun    | 702       | Jaws slow again. Actuator current up by half.                                                                                            |
| 27 Jul   | 1,105     | Closing spring broken in two places. Replaced with the spare. The rack held.                                                             |
| 3 Sep    | 1,388     | Jaws-shut signal dropped out with the rack in hand. Probe changed. Same again next day.                                                  |
| 14 Oct   | 1,702     | Second spring broken, 597 picks after the first was replaced.                                                                            |
| 19 Oct   | 1,731     | Purge dryer fitted. Neck purge frost point went from about -41 to below -90 °C.                                                          |
| 6 Nov    | 1,933     | Jaws would not open. Actuator stalled at 320 N. Rack recovered by hand.                                                                  |
| 9 Nov    | 1,940     | Arm taken out of service.                                                                                                                |

##### 3. Rod sticking

The rod sticks cold and runs freely warm. My reading is ice. Moisture gets down the mast with the purge and freezes in the rod guide bushings. There was white frost on the outside of the gripper each time we pulled the arm, which fits. The new dryer should have dealt with it and did not, so I think there was already ice packed in behind the bushings.

The other possibility is that the UHMWPE has gone brittle and is breaking up and jamming. The rep we spoke to suggested a tougher plastic. Either way I would ask Minsi for a tougher bushing and a tighter fit to keep the moisture out. After the arm came out I ran the rod on the bench cryostat, before and after 48 hours on the dry purge. The readings are in the rod force file (BMB-ENG-0493).

##### 4. Closing spring

Both broken springs show a flat, bright, grainy break with no thinning of the wire. There was no rust on either break. Both went while the arm was cold and holding a rack.

##### 5. Jaws-shut signal

Threshold is 36.0 mT. I checked readings with the jaws shut, first with a new magnet from the spares kit on the original arm in March, then on the same magnet in November after the probe had been changed.

| **Temperature, °C** | **March, mT** | **November, mT** |
|---------------------|---------------|------------------|
| +20                 | 38.4          | 36.7             |
| -60                 | 41.5          | 39.7             |
| -100                | 42.9          | 41.3             |
| -135                | 43.6          | 41.9             |
| -160                | 40.2          | 38.5             |
| -185                | 36.9          | 35.2             |
| Back to +20         | 38.4          | 36.8             |

In November I also took the magnet out altogether. The probe still read -1.7 mT with the jaws shut, and the figure moved as the rod moved. A ferrite gauge on the rod gives 6.2 percent at the clevis end and 5.8 at the M8 thread. An offcut of the same bar that never went in the store gives 0.9. The spring pulls a magnet hard, as you would expect. We have not found anything else loose or worn in that area.

##### 6. Nitrogen use

Store 3 uses 8.6 to 9.2 litres a day more than it did before the pilot arm, mean 8.9 over 31 settled weeks, corrected for picks. The other five stores have not moved.

##### 7. Parts with no trouble

Jaws: 1,940 picks, no marks beyond light bruising on the hook. I would keep these, they are the best thing on the arm. Gripper body: sound, anodising intact. Neck seal: sealing well when I check it on the morning round. There is a light ring of frost on the neck after each automatic fill, which we wipe off. Reader window: hazy with fine lines round the screw holes but still reads tags. Body screws: two of four were loose when the arm came out warm, retightened.

## BMB-URS-014\_revC\_retrieval\_arm.pdf

[Open the file](inputs/BMB-URS-014_revC_retrieval_arm.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
BMB-URS-014 rev C   |   Blue Mountain Biorepository   |   Shared with Minsi Cryogenic Systems under agreement BMB-2024-07
Page 1
Blue Mountain Biorepository
User requirements: replacement retrieval arm, Stores 1 to 6
BMB-URS-014, revision C, 2 December 2026. Owner: Isabella Park, Director of Automation. Approved for
issue: Betty Grant, chair, Storage Steering Group.
1. Background
We hold about 2.3 million samples in six automated nitrogen-vapour stores supplied by Minsi Cryogenic
Systems. In March 2026 a pilot retrieval arm (VR60) went into Store 3. It picked 1,940 racks before we stopped
it on 9 November. The steering group has agreed to fit a corrected arm to all six stores, keeping the drive, the
neck and the general arrangement on drawing VR60-GA-102. What changes is what the cold side is made of.
2. Scope
The seventeen positions on the cold-side parts list, rev 4. The carriage, Z-axis drive, rod actuator and controller
stay as they are. Geometry marked as fixed on the parts list stays as it is.
3. How the arm lives
3.1 The arm hangs in the store all the time. The gripper end sits in nitrogen vapour. Liquid level is kept well
below it. The neck is purged with dry nitrogen.
3.2 Temperatures along the arm are held by the store, not by the arm. Use the settled readings in the Store 3
survey (BMB-ENG-0488) for the new arm as well.
3.3 Planning life is five years and 120,000 grips per arm. One grip is one opening and one closing stroke of the
rod, 9 mm each.
3.4 Each store is warmed up and decontaminated about twice a year with the arm in place, to SOP-DEC-031.
3.5 Set-up, adjustment and acceptance of each arm are done on a bench at +20 °C. "Operating" below means
settled at the survey temperatures.

--- page 2 of 2 ---
BMB-URS-014 rev C   |   Blue Mountain Biorepository   |   Shared with Minsi Cryogenic Systems under agreement BMB-2024-07
Page 2
4. Requirements
No.
Requirement
Class
R-01
Mast tubes P01 and P02 plus pull rod P03 together weigh no more than 4.30 kg per arm. Flanges,
fittings, sleeves and gripper have their own allowance. The existing Z-axis brake sets this figure.
A
R-02
A side load of 50 N at the gripper (1650 mm) moves it no more than 2.90 mm. Measured on the
bench at +20 °C, Flange A held rigid, Flange B taken as rigid, no help counted from the rod.
A
R-03
For the same actuator stroke at Flange A, full jaw opening (tip to tip) changes by no more than 0.60
mm between +20 °C and operating. Jaws are set on the bench and are not adjusted in the store.
A
R-04
Every cold-side part is suitable for continuous use at its station and for SOP-DEC-031, for the
planning life. No part may shed fragments into a rack.
A
R-05
Rod guide bushings: diametral clearance on the 14.00 mm sleeve no more than 0.10 mm at +20 °C,
so the jaws line up at acceptance, and no less than 0.02 mm at operating temperature.
A
R-06
Gripper body screws P12 keep at least 90 percent of their assembly preload at operating
temperature.
A
R-07
The jaws-shut signal is right at every temperature from +20 °C to operating, and stays right for the
planning life without resetting the threshold. Follow the probe maker's fitting note.
A
R-08
Heat conducted down the arm from Flange A to Flange B, through mast, rod and cable together, boils
off no more than 0.65 litre of liquid nitrogen per store per day.
B
R-09
All cold-side material is at Minsi's Allentown dock by Friday 5 March 2027. Orders are released on
Monday 4 January 2027.
B
R-10
The gripper rises no more than 2.00 mm through contraction of the mast between +20 °C and
operating, so that shelf positions taught warm still hold cold.
C
R-11
Parts that gave no trouble in the pilot are kept as they are where that is sound. It saves us
requalifying them.
C
5. Order of importance
Class A protects samples and the people reaching for them. Class B is running cost and programme. Class C
is convenience for our own staff. If two requirements pull against each other, the higher class stands. Any
requirement not met is to be named, with the size of the miss, the reason, and what we would do about it in
use. The steering group decides whether to accept it.
6. Materials and sizes
We expect material to come from Minsi's list of available stock. A different section or a mill run would need a
fresh look at the programme, and we do not have the time for that.
7. Revision history
Rev
Date
Change
A
14 September 2026
First issue
B
12 November 2026
R-03, R-05 and R-07 added after the pilot was stopped
C
2 December 2026
R-08 tightened from 0.80 to 0.65 litre per day. R-09 dates set. Section 5 added
```

## HP-40C\_Hall\_probe\_fitting\_note\_FN-12.pdf

[Open the file](inputs/HP-40C_Hall_probe_fitting_note_FN-12.pdf) · PDF, 3 KB

```
Orrin Sensing   |   FN-12 issue 3
Page 1
Orrin Sensing
HP-40C Hall probe: fitting note FN-12
Applies to HP-40C from serial 2400. Issue 3, May 2025.
1. Working range
Item
Value
Temperature
-200 to +80 °C
Field, linear range
5 to 120 mT
Drift of the probe itself, +20 to -196 °C
Less than 1.5% of reading
Excitation
10 mA, four wire
Switching threshold
Set in the controller, one value for all temperatures
2. Surroundings
The probe reads the total field where it sits. Anything within 40 mm that can be magnetised bends the field or
adds its own. Keep the relative permeability of every part within 40 mm at 1.05 or lower, and keep it there over
the life of the machine. This includes screws, springs, washers and pins.
3. Magnet
Choose a magnet that gives 25 to 60 mT at the probe in the "on" position and no more than half of that in the
"off" position. Set the threshold midway. Check the field at both ends of the working temperature.
4. Handling
Bond the probe with the epoxy supplied. Do not bend leads within 4 mm of the body. Cool and warm at 10 °C a
minute or slower.
```

## MDB-07\_low\_temperature\_materials\_data.xlsx

[Open the file](inputs/MDB-07_low_temperature_materials_data.xlsx) · Excel workbook, 10 KB

**Sheet: Read me**

- MDB-07 Low-temperature materials data, issue 7
- Minsi Cryogenic Systems, Inc., Materials Laboratory   \|   T. Yoshida   \|   2026-12-01
- Typical values for choosing materials. Not for certification.
- Contraction: total shortening from 293 K (20 °C) down to the temperature shown, as a percentage of the length at 293 K. Interpolate between columns.
- Conductivity: W/m·K at the temperature shown. Wrought or drawn stock in the delivered condition.
- Room-temperature mechanicals are supplier typicals at 20 °C. Moduli of the metals rise 3 to 10 percent by 88 K. We do not tabulate it, and design checks use the 20 °C figure.
- Low-temperature toughness, magnetic behaviour and chemical resistance are not in this issue. Use your own judgement or ask the lab.
- Polymers vary with grade and moulding direction. The polymer rows are our own dilatometer results, machined rings, hoop direction (reports TL-0790 to TL-0876).
- Issue 7 adds bearing-grade PEEK and 15% graphite polyimide.

**Sheet: Contraction**

| Total contraction from 293 K, percent |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Material | 77 K | 88 K | 100 K | 123 K | 150 K | 175 K | 200 K | 225 K | 250 K | 275 K | 293 K |
| 316L / 304L stainless | 0.28 | 0.272 | 0.261 | 0.238 | 0.207 | 0.174 | 0.139 | 0.103 | 0.066 | 0.028 | 0 |
| 6061-T6 aluminium | 0.389 | 0.378 | 0.365 | 0.336 | 0.295 | 0.251 | 0.203 | 0.151 | 0.097 | 0.041 | 0 |
| Ti-6Al-4V (Gr 5, Gr 23) | 0.162 | 0.158 | 0.152 | 0.138 | 0.119 | 0.099 | 0.079 | 0.057 | 0.035 | 0.014 | 0 |
| G-10CR, lengthwise (warp) | 0.21 | 0.203 | 0.195 | 0.177 | 0.154 | 0.13 | 0.105 | 0.078 | 0.05 | 0.021 | 0 |
| G-10CR, through thickness | 0.637 | 0.619 | 0.598 | 0.55 | 0.486 | 0.418 | 0.342 | 0.259 | 0.17 | 0.073 | 0 |
| Invar 36 | 0.039 | 0.038 | 0.037 | 0.034 | 0.029 | 0.024 | 0.018 | 0.013 | 0.008 | 0.003 | 0 |
| A286 | 0.269 | 0.262 | 0.252 | 0.231 | 0.2 | 0.168 | 0.134 | 0.1 | 0.064 | 0.027 | 0 |
| Nitronic 60 | 0.268 | 0.26 | 0.25 | 0.228 | 0.197 | 0.166 | 0.133 | 0.099 | 0.063 | 0.027 | 0 |
| UHMWPE | 2.02 | 1.98 | 1.93 | 1.8 | 1.62 | 1.43 | 1.21 | 0.95 | 0.64 | 0.28 | 0 |
| PTFE, 25% glass | 1.38 | 1.35 | 1.3 | 1.21 | 1.09 | 0.96 | 0.82 | 0.66 | 0.45 | 0.22 | 0 |
| PEEK, bearing grade (PTFE/graphite/carbon fibre 10/10/10) | 0.575 | 0.56 | 0.54 | 0.5 | 0.44 | 0.375 | 0.305 | 0.23 | 0.15 | 0.063 | 0 |
| Polyimide, 15% graphite | 0.6 | 0.585 | 0.565 | 0.52 | 0.455 | 0.39 | 0.32 | 0.242 | 0.158 | 0.067 | 0 |
| Acetal copolymer | 1.33 | 1.3 | 1.25 | 1.15 | 1.01 | 0.87 | 0.71 | 0.54 | 0.35 | 0.15 | 0 |
| Nylon 6 + MoS2 | 1.3 | 1.27 | 1.22 | 1.12 | 0.98 | 0.84 | 0.69 | 0.52 | 0.34 | 0.15 | 0 |

**Sheet: Conductivity**

| Thermal conductivity, W/m·K |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Material | 77 K | 100 K | 125 K | 150 K | 175 K | 200 K | 225 K | 250 K | 275 K | 300 K |
| 316L / 304L stainless | 7.9 | 9.2 | 10.3 | 11.2 | 11.9 | 12.6 | 13.3 | 14 | 14.6 | 15.3 |
| 6061-T6 aluminium | 84 | 98 | 110 | 120 | 129 | 136 | 142 | 147 | 152 | 155 |
| Ti-6Al-4V (Gr 5, Gr 23) | 3.5 | 3.8 | 4.1 | 4.6 | 5.2 | 5.7 | 6.2 | 6.6 | 7 | 7.6 |
| G-10CR, lengthwise (warp) | 0.39 | 0.45 | 0.51 | 0.57 | 0.62 | 0.67 | 0.72 | 0.77 | 0.82 | 0.86 |
| Invar 36 | 6.2 | 7.6 | 9 | 10.1 | 11.1 | 11.9 | 12.6 | 13.1 | 13.5 | 13.8 |
| Copper, ETP (wire) | 540 | 465 | 432 | 418 | 411 | 407 | 404 | 402 | 400 | 398 |
| Phosphor bronze C51000 (wire) | 25 | 28 | 31 | 34 | 37 | 39 | 41 | 44 | 46 | 48 |

**Sheet: Room temp mechanical**

| Typical properties at 20 °C |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Material | Condition | Young's modulus, GPa | Density, g/cm3 | 0.2% yield, MPa | Tensile, MPa | Hardness |
| 304L | Annealed | 193 | 7.99 | 230 | 560 | 82 HRB |
| 304 | Cold drawn bar | 193 | 7.99 | 520 | 740 | 24 HRC |
| 316L | Annealed | 193 | 7.99 | 235 | 560 | 80 HRB |
| Nitronic 60 (UNS S21800) | Annealed | 180 | 7.62 | 415 | 710 | 95 HRB |
| A286 (UNS S66286) | Solution treated and aged | 201 | 7.94 | 700 | 1060 | 32 HRC |
| 17-4PH | H900 | 197 | 7.8 | 1240 | 1380 | 43 HRC |
| 440C | Hardened, 350 °C temper | 200 | 7.65 | 1850 | 1950 | 57 HRC |
| 6061-T6 |   | 69 | 2.7 | 276 | 310 | 95 HB |
| Ti-6Al-4V Gr 5 | Annealed | 114 | 4.43 | 900 | 980 | 34 HRC |
| Ti-6Al-4V ELI Gr 23 | Annealed | 114 | 4.43 | 810 | 880 | 32 HRC |
| Invar 36 | Annealed | 141 | 8.1 | 275 | 490 | 75 HRB |
| G-10CR | Lengthwise | 27 | 1.85 | - | 415 | 110 HRM |
| G-10CR | Through thickness | 14 | 1.85 | - | - | - |
| Inconel X-750 wire | Spring temper, aged | 214 | 8.28 | 1250 | 1500 | 44 HRC |
| 17-7PH wire | CH900 | 204 | 7.8 | 1650 | 1830 | 48 HRC |
| 302 wire | Spring temper | 193 | 7.92 | 1300 | 1650 | 45 HRC |
| Music wire A228 | As drawn | 207 | 7.85 | 1600 | 1990 | 50 HRC |
| Beryllium copper C17200 wire | TH04 | 128 | 8.25 | 1140 | 1310 | 40 HRC |

## Rod\_force\_runs\_11\_and\_12.csv

[Open the file](inputs/Rod_force_runs_11_and_12.csv) · CSV table, 5 KB

| # Rod force runs on the pilot arm gripper | bench cryostat | ref BMB-ENG-0493. P. Wells | 16 to 19 Nov 2026 |   |   |
|---|---|---|---|---|---|
| # Force = pull at the actuator to move the rod through its stroke | spring removed. Gripper end only | middle and lowest bushings fitted | both within 2 C of T\_bushing. Actuator stalls at 320 N |   |   |
| # Run 11: purge as installed. Run 12: after 48 h on the new purge dryer |   |   |   |   |   |
| run | time\_min | direction | T\_bushing\_C | purge\_frost\_point\_C | rod\_force\_N |
| 11 | 0 | cooling | 18.6 | -40.1 | 14.7 |
| 11 | 6 | cooling | 13.8 | -40.8 | 13.9 |
| 11 | 12 | cooling | 10.3 | -41.2 | 12.3 |
| 11 | 18 | cooling | 5.8 | -41.4 | 14.0 |
| 11 | 24 | cooling | 1.4 | -41.7 | 13.4 |
| 11 | 30 | cooling | -1.3 | -41.1 | 13.7 |
| 11 | 36 | cooling | -6.7 | -40.8 | 13.6 |
| 11 | 42 | cooling | -9.4 | -40.6 | 13.4 |
| 11 | 48 | cooling | -13.4 | -40.0 | 13.8 |
| 11 | 54 | cooling | -18.6 | -40.5 | 13.4 |
| 11 | 60 | cooling | -21.1 | -41.4 | 13.5 |
| 11 | 66 | cooling | -25.8 | -40.1 | 14.3 |
| 11 | 72 | cooling | -30.5 | -40.7 | 14.0 |
| 11 | 78 | cooling | -34.2 | -41.6 | 14.3 |
| 11 | 84 | cooling | -38.0 | -40.8 | 14.9 |
| 11 | 90 | cooling | -41.2 | -40.5 | 13.4 |
| 11 | 96 | cooling | -46.7 | -41.3 | 16.0 |
| 11 | 102 | cooling | -50.4 | -39.4 | 13.8 |
| 11 | 108 | cooling | -54.2 | -41.4 | 14.8 |
| 11 | 114 | cooling | -57.6 | -41.8 | 15.3 |
| 11 | 120 | cooling | -61.6 | -40.3 | 15.7 |
| 11 | 126 | cooling | -65.9 | -39.8 | 15.3 |
| 11 | 132 | cooling | -69.5 | -42.1 | 13.8 |
| 11 | 138 | cooling | -73.3 | -41.0 | 17.2 |
| 11 | 144 | cooling | -78.5 | -41.3 | 22.9 |
| 11 | 150 | cooling | -82.1 | -41.1 | 29.8 |
| 11 | 156 | cooling | -85.8 | -40.8 | 36.2 |
| 11 | 162 | cooling | -89.9 | -41.2 | 42.4 |
| 11 | 168 | cooling | -94.0 | -40.4 | 48.9 |
| 11 | 174 | cooling | -97.8 | -39.3 | 55.8 |
| 11 | 180 | cooling | -101.5 | -41.5 | 61.3 |
| 11 | 186 | cooling | -106.1 | -41.1 | 67.3 |
| 11 | 192 | cooling | -110.4 | -41.5 | 70.7 |
| 11 | 198 | cooling | -114.2 | -42.2 | 74.3 |
| 11 | 204 | cooling | -117.7 | -41.4 | 84.8 |
| 11 | 210 | cooling | -121.9 | -42.0 | 88.1 |
| 11 | 216 | cooling | -126.3 | -40.5 | 91.9 |
| 11 | 222 | cooling | -129.5 | -40.3 | 98.8 |
| 11 | 228 | cooling | -133.4 | -41.6 | 102.4 |
| 11 | 234 | warming | -134.2 | -40.3 | 107.5 |
| 11 | 240 | warming | -130.2 | -41.6 | 103.0 |
| 11 | 246 | warming | -126.4 | -39.9 | 96.1 |
| 11 | 252 | warming | -121.9 | -41.2 | 92.9 |
| 11 | 258 | warming | -117.9 | -41.8 | 85.6 |
| 11 | 264 | warming | -114.4 | -40.6 | 79.1 |
| 11 | 270 | warming | -110.1 | -39.9 | 75.1 |
| 11 | 276 | warming | -106.3 | -41.1 | 69.6 |
| 11 | 282 | warming | -101.8 | -42.3 | 63.4 |
| 11 | 288 | warming | -97.6 | -43.4 | 58.7 |
| 11 | 294 | warming | -93.0 | -41.5 | 52.7 |
| 11 | 300 | warming | -90.4 | -42.0 | 45.1 |
| 11 | 306 | warming | -86.8 | -41.8 | 40.2 |
| 11 | 312 | warming | -81.3 | -42.2 | 34.5 |
| 11 | 318 | warming | -77.9 | -41.0 | 27.1 |
| 11 | 324 | warming | -75.0 | -40.7 | 20.9 |
| 11 | 330 | warming | -69.9 | -40.6 | 15.5 |

… (100 more rows in the original file)

## SOP-DEC-031\_v6\_extract.docx

[Open the file](inputs/SOP-DEC-031_v6_extract.docx) · Word document, 37 KB

#### SOP-DEC-031: Warm-up and decontamination of an automated nitrogen-vapour store

Blue Mountain Biorepository. Version 6, effective 5 August 2025. Extract: sections 4 to 7. Retrieval arm stays in place throughout.

##### 4. Warm-up

4.1 Move racks to the standby store and confirm the transfer list.

4.2 Close the liquid supply and tag it. Let the store boil dry, usually 30 to 40 hours.

4.3 Open the neck purge to full. Warm with nitrogen at no more than +45 °C until every thermocouple reads above +15 °C.

4.4 Expect standing water on cold metal as room air gets in. Mop the floor of the store. Do not wipe the arm. Drying takes 6 to 12 hours.

##### 5. Vapour cycle

5.1 Load 35 percent hydrogen peroxide solution in the generator. Check the lot date.

5.2 Dehumidify the chamber to below 30 percent relative humidity at +30 to +40 °C.

5.3 Condition, then hold at 400 to 750 ppm hydrogen peroxide vapour for 180 minutes. Concentration is logged every minute. If it falls below 400 ppm the cycle aborts and is repeated.

5.4 Some surface condensation is normal at the neck and on thick parts.

##### 6. Aeration

6.1 Run the catalytic scrubber until the store reads below 1 ppm, usually 5 to 8 hours.

6.2 Check the chemical and biological indicators. Record on form DEC-F2.

##### 7. Return to service

7.1 Reapply dry lubricant to the gripper pivots and screw threads.

7.2 Purge to a frost point below -60 °C before opening the liquid supply.

7.3 Cool at no more than 3 °C a minute. Hold 24 hours before loading racks.

## Stock\_and\_lead\_times\_2026-12-04.xlsx

[Open the file](inputs/Stock_and_lead_times_2026-12-04.xlsx) · Excel workbook, 9 KB

**Sheet: Available stock**

| VR60 cold side: what purchasing can get, with lead times |   |   |   |   |   |
|---|---|---|---|---|---|
| Compiled by Ethan Ellis, Purchasing   \|   2026-12-04   \|   Weeks from order to dock at Allentown. Orders go out Monday 2027-01-04. |   |   |   |   |   |
| These are the sizes we could get firm quotes on for six arms. Other walls and diameters are mill runs, 20 weeks or more. |   |   |   |   |   |
| Group | Ref | Material | Form and size | Condition / supplier note | Lead (weeks) |
| Mast tube | T-01 | 304L | Tube 60 x 2.0 | Annealed, ASTM A269 | 2 |
| Mast tube | T-02 | 316L | Tube 60 x 1.5 | Annealed, ASTM A269 | 2 |
| Mast tube | T-03 | 316L | Tube 60 x 2.0 | Annealed, ASTM A269 | 2 |
| Mast tube | T-04 | 316L | Tube 60 x 3.0 | Annealed, ASTM A269 | 2 |
| Mast tube | T-05 | 6061 | Tube 60 x 3.0 | T6, ASTM B210 | 1 |
| Mast tube | T-06 | 6061 | Tube 60 x 5.0 | T6, ASTM B210 | 1 |
| Mast tube | T-07 | Ti-6Al-4V Grade 5 | Tube 60 x 2.0 | Annealed, on the shelf | 1 |
| Mast tube | T-08 | Ti-6Al-4V ELI Grade 23 | Tube 60 x 2.0 | Annealed, ASTM B861 chemistry cert | 7 |
| Mast tube | T-09 | G-10CR | Tube 60 x 5.0 | Wound, warp along axis | 4 |
| Mast tube | T-10 | Invar 36 | Tube 60 x 2.0 | Annealed | 8 |
| Rod and bar | B-01 | 304 | Bar 12 dia | Cold drawn | 1 |
| Rod and bar | B-02 | 316L | Bar 12 dia | Annealed, ground | 1 |
| Rod and bar | B-03 | 316L | Tube 12 x 1.0 | Annealed | 2 |
| Rod and bar | B-04 | Ti-6Al-4V ELI Grade 23 | Bar 12 dia | Annealed, ground | 5 |
| Rod and bar | B-05 | G-10CR | Rod 12 dia | Warp along axis, ground | 3 |
| Rod and bar | B-06 | Invar 36 | Bar 12 dia | Annealed | 6 |
| Rod and bar | B-07 | 6061 | Bar 12 dia | T6 | 1 |
| Rod and bar | B-08 | 316L | Bar 8, 16, 20 dia | Annealed | 1 |
| Rod and bar | B-09 | Nitronic 60 | Bar 8, 16 dia and plate 8 thick | Annealed | 4 |
| Rod and bar | B-10 | 17-4PH | Plate 8 thick | H900 or H1150 | 2 |
| Rod and bar | B-11 | 440C | Bar 8 dia | Hardened and ground | 2 |
| Rod and bar | B-12 | 316L | Plate 8 thick | Annealed | 1 |
| Rod and bar | B-13 | A286 | Plate 8 thick | Aged | 5 |
| Rod and bar | B-14 | Ti-6Al-4V ELI Grade 23 | Bar 12 OD x 6.4 bore collars, cut to length | Annealed | 3 |
| Rod and bar | B-15 | Invar 36 | Bar 12 OD x 6.4 bore collars, cut to length | Annealed | 4 |
| Rod and bar | B-16 | 316L | Bar 12 OD x 6.4 bore collars, cut to length | Annealed | 2 |
| Bushing stock | U-01 | UHMWPE | Rod 25 dia | Virgin | 1 |
| Bushing stock | U-02 | PTFE, 25% glass | Rod 25 dia |   | 1 |
| Bushing stock | U-03 | PEEK, PTFE/graphite/carbon fibre 10/10/10 | Rod 25 dia | Stress relieved | 4 |
| Bushing stock | U-04 | Polyimide, 15% graphite | Rod 25 dia | Direct formed blank | 13 |
| Bushing stock | U-05 | Acetal copolymer | Rod 25 dia |   | 1 |
| Bushing stock | U-06 | Nylon 6 + MoS2 | Rod 25 dia | Cast | 1 |
| Bushing stock | U-07 | PTFE/lead lined wrapped bush | 14 ID, finished | Low-carbon steel back, sintered bronze layer, tin flash | 2 |
| Spring wire 2.0 | W-01 | Music wire A228 | Coil | As drawn | 1 |
| Spring wire 2.0 | W-02 | 302 | Coil | Spring temper, ASTM A313 | 1 |
| Spring wire 2.0 | W-03 | 17-7PH | Coil | CH900 after coiling. Supplier: "strongest corrosion-resistant spring wire we sell" | 3 |
| Spring wire 2.0 | W-04 | Inconel X-750 | Coil | Spring temper, age after coiling, AMS 5699 | 5 |
| Spring wire 2.0 | W-05 | Beryllium copper C17200 | Coil | Age after coiling | 4 |
| Screws | F-01 | Alloy steel 12.9 | M5, M6 | Black | 1 |
| Screws | F-02 | A4-80 (316) | M3, M5, M6 |   | 1 |
| Screws | F-03 | A286 | M5, M6 | Aged, 900 MPa | 4 |
| Screws | F-04 | Ti-6Al-4V Grade 5 | M5, M6 |   | 3 |
| Magnet 8 x 4 | M-01 | NdFeB N42SH | Disc | Nickel plated. Rated to +150 °C | 1 |
| Magnet 8 x 4 | M-02 | SmCo 2:17, grade 28 | Disc | Bare or nickel plated. Rated to +300 °C. 12% less field than M-01 at 20 °C | 5 |
| Magnet 8 x 4 | M-03 | Ferrite C8 | Disc |   | 1 |
| Sheet 3 thick | S-01 | Polycarbonate | Sheet |   | 1 |
| Sheet 3 thick | S-02 | Acrylic, cast | Sheet |   | 1 |
| Sheet 3 thick | S-03 | Carbon fibre/epoxy | Sheet | Quasi-isotropic | 2 |
| Sheet 3 thick | S-04 | G-10CR | Sheet |   | 2 |
| Sheet 3 thick | S-05 | 316L | Sheet | Annealed | 1 |
| Neck seal | R-01 | EPDM 70 | 60 x 5 | Catalogue low limit -50 °C | 1 |
| Neck seal | R-02 | FKM 75 | 60 x 5 | Catalogue low limit -20 °C | 1 |
| Neck seal | R-03 | Silicone 70 | 60 x 5 | Catalogue low limit -60 °C | 1 |
| Neck seal | R-04 | Filled PTFE jacket, cobalt-nickel alloy spring | 60 x 5 | Catalogue low limit -250 °C. Wants a shaft finish of Ra 0.4 or better | 6 |
| Cable, 16 core | C-01 | PVC jacket, tinned copper | 24 AWG, 0.205 mm2 per core | 0.084 ohm/m | 1 |
| Cable, 16 core | C-02 | FEP jacket, silver-plated copper | 24 AWG, 0.205 mm2 per core | 0.084 ohm/m | 3 |

… (9 more rows in the original file)

## Store3\_neck\_temperature\_survey.csv

[Open the file](inputs/Store3_neck_temperature_survey.csv) · CSV table, 63 KB

| # Store 3 neck and arm temperature survey | ref BMB-ENG-0488 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| # Blue Mountain Biorepository | Engineering. Logger DL-12 | type T | +/-1.0 C. Logged by P. Wells |   |   |   |   |   |   |
| # Thermocouples on the mast OD. Distance below Flange A in mm: TC1 0 \| TC2 150 \| TC3 350 \| TC4 550 \| TC5 750 \| TC6 1050 \| TC7 1350 \| TC8 1650 |   |   |   |   |   |   |   |   |   |
| # Pilot arm out of use but still hanging at home position. Lifted out 13 Nov. Auto-fill valve state in last column |   |   |   |   |   |   |   |   |   |
| # TC6 connector came off 11 Nov about 09:00 | refitted same morning |   |   |   |   |   |   |   |   |
| time | TC1\_C | TC2\_C | TC3\_C | TC4\_C | TC5\_C | TC6\_C | TC7\_C | TC8\_C | fill\_valve |
| 2026-11-10 00:00 | 15.2 | -19.0 | -64.0 | -108.2 | -150.2 | -168.9 | -179.1 | -184.9 | SHUT |
| 2026-11-10 00:05 | 15.3 | -18.6 | -63.8 | -108.1 | -150.1 | -168.7 | -178.8 | -185.0 | SHUT |
| 2026-11-10 00:10 | 15.1 | -18.6 | -63.7 | -108.0 | -150.4 | -168.6 | -178.7 | -185.4 | SHUT |
| 2026-11-10 00:15 | 15.1 | -18.7 | -64.0 | -107.7 | -150.2 | -168.8 | -178.8 | -185.3 | SHUT |
| 2026-11-10 00:20 | 14.8 | -18.7 | -64.2 | -107.5 | -149.8 | -168.6 | -178.8 | -185.4 | SHUT |
| 2026-11-10 00:25 | 14.9 | -18.4 | -64.6 | -107.2 | -149.8 | -168.8 | -178.8 | -185.5 | SHUT |
| 2026-11-10 00:30 | 14.7 | -18.3 | -64.5 | -107.3 | -149.9 | -168.7 | -178.9 | -185.3 | SHUT |
| 2026-11-10 00:35 | 15.2 | -18.8 | -64.1 | -107.6 | -149.9 | -168.9 | -179.2 | -185.4 | SHUT |
| 2026-11-10 00:40 | 15.1 | -18.8 | -64.2 | -107.4 | -150.1 | -168.9 | -179.3 | -185.1 | SHUT |
| 2026-11-10 00:45 | 15.0 | -18.8 | -64.1 | -107.4 | -149.9 | -169.0 | -179.2 | -184.9 | SHUT |
| 2026-11-10 00:50 | 15.1 | -19.0 | -64.3 | -107.5 | -149.7 | -168.9 | -179.1 | -184.9 | SHUT |
| 2026-11-10 00:55 | 15.1 | -18.9 | -64.4 | -107.5 | -149.6 | -169.0 | -179.2 | -184.8 | SHUT |
| 2026-11-10 01:00 | 15.2 | -19.3 | -64.2 | -107.6 | -149.8 | -168.9 | -179.1 | -184.9 | SHUT |
| 2026-11-10 01:05 | 14.9 | -19.2 | -64.2 | -107.7 | -149.6 | -168.6 | -179.2 | -184.9 | SHUT |
| 2026-11-10 01:10 | 15.0 | -19.2 | -64.2 | -107.5 | -149.4 | -168.8 | -179.4 | -185.1 | SHUT |
| 2026-11-10 01:15 | 15.4 | -19.1 | -64.3 | -107.6 | -149.5 | -168.7 | -179.4 | -185.3 | SHUT |
| 2026-11-10 01:20 | 15.6 | -19.2 | -64.3 | -107.8 | -149.6 | -168.5 | -179.5 | -185.0 | SHUT |
| 2026-11-10 01:25 | 15.6 | -18.7 | -64.2 | -108.0 | -149.7 | -168.8 | -179.7 | -185.0 | SHUT |
| 2026-11-10 01:30 | 15.5 | -18.5 | -64.3 | -108.2 | -150.1 | -169.1 | -179.6 | -185.3 | SHUT |
| 2026-11-10 01:35 | 15.6 | -18.3 | -64.0 | -108.0 | -149.6 | -168.7 | -179.5 | -185.3 | SHUT |
| 2026-11-10 01:40 | 15.6 | -18.3 | -63.9 | -107.9 | -149.7 | -168.8 | -179.5 | -185.3 | SHUT |
| 2026-11-10 01:45 | 15.5 | -18.3 | -63.6 | -108.2 | -149.8 | -169.0 | -179.4 | -185.1 | SHUT |
| 2026-11-10 01:50 | 15.5 | -18.2 | -63.9 | -108.4 | -149.6 | -169.0 | -179.4 | -184.9 | SHUT |
| 2026-11-10 01:55 | 15.6 | -18.2 | -64.0 | -108.2 | -149.9 | -168.7 | -179.0 | -184.8 | SHUT |
| 2026-11-10 02:00 | 15.6 | -18.1 | -63.7 | -108.3 | -150.0 | -168.5 | -178.9 | -184.7 | SHUT |
| 2026-11-10 02:05 | 15.4 | -18.3 | -63.8 | -108.2 | -150.1 | -168.7 | -179.2 | -184.9 | SHUT |
| 2026-11-10 02:10 | 15.5 | -18.3 | -63.7 | -108.0 | -150.1 | -168.4 | -179.1 | -185.2 | SHUT |
| 2026-11-10 02:15 | 15.5 | -18.2 | -64.2 | -108.5 | -150.1 | -168.6 | -179.1 | -185.1 | SHUT |
| 2026-11-10 02:20 | 15.4 | -18.3 | -64.2 | -108.4 | -149.8 | -168.8 | -178.9 | -185.2 | SHUT |
| 2026-11-10 02:25 | 15.1 | -18.1 | -64.3 | -108.3 | -149.8 | -168.9 | -178.8 | -185.0 | SHUT |
| 2026-11-10 02:30 | 15.1 | -18.4 | -64.5 | -108.5 | -149.7 | -168.7 | -178.6 | -184.9 | SHUT |
| 2026-11-10 02:35 | 14.8 | -18.4 | -64.5 | -108.5 | -149.8 | -169.0 | -178.8 | -184.9 | SHUT |
| 2026-11-10 02:40 | 15.1 | -18.4 | -64.2 | -108.7 | -150.0 | -169.0 | -178.7 | -184.6 | SHUT |
| 2026-11-10 02:45 | 15.0 | -18.5 | -64.0 | -108.7 | -149.9 | -168.8 | -178.9 | -184.6 | SHUT |
| 2026-11-10 02:50 | 15.2 | -18.3 | -64.0 | -108.9 | -149.7 | -168.9 | -179.0 | -184.6 | SHUT |
| 2026-11-10 02:55 | 15.1 | -18.5 | -63.8 | -108.9 | -149.8 | -169.1 | -179.0 | -184.6 | SHUT |
| 2026-11-10 03:00 | 15.4 | -18.9 | -63.7 | -108.8 | -149.8 | -169.2 | -179.0 | -184.3 | SHUT |
| 2026-11-10 03:05 | 15.3 | -18.8 | -63.8 | -108.3 | -150.0 | -169.1 | -178.8 | -184.3 | SHUT |
| 2026-11-10 03:10 | 15.0 | -18.6 | -63.5 | -107.9 | -150.2 | -169.0 | -178.8 | -184.4 | SHUT |
| 2026-11-10 03:15 | 14.9 | -18.4 | -63.3 | -107.9 | -150.2 | -169.2 | -179.2 | -184.7 | SHUT |
| 2026-11-10 03:20 | 15.0 | -18.1 | -63.3 | -107.9 | -150.1 | -169.0 | -179.0 | -184.9 | SHUT |
| 2026-11-10 03:25 | 15.1 | -18.2 | -63.4 | -107.7 | -150.3 | -168.7 | -178.8 | -184.9 | SHUT |
| 2026-11-10 03:30 | 15.1 | -18.2 | -64.0 | -107.7 | -150.1 | -168.6 | -178.9 | -185.0 | SHUT |
| 2026-11-10 03:35 | 15.3 | -18.5 | -63.7 | -108.0 | -150.0 | -168.5 | -178.8 | -185.0 | SHUT |
| 2026-11-10 03:40 | 15.4 | -18.5 | -64.0 | -107.8 | -150.2 | -168.7 | -178.7 | -184.9 | SHUT |
| 2026-11-10 03:45 | 15.6 | -18.6 | -64.1 | -107.7 | -150.2 | -168.8 | -178.7 | -185.1 | SHUT |
| 2026-11-10 03:50 | 15.2 | -18.6 | -63.8 | -108.0 | -150.4 | -169.2 | -178.5 | -185.6 | SHUT |
| 2026-11-10 03:55 | 15.1 | -18.4 | -63.9 | -108.1 | -150.1 | -169.2 | -178.8 | -185.4 | SHUT |
| 2026-11-10 04:00 | 15.5 | -18.6 | -63.7 | -108.3 | -150.2 | -169.2 | -178.8 | -185.5 | SHUT |
| 2026-11-10 04:05 | 15.6 | -18.5 | -64.0 | -108.2 | -149.9 | -169.1 | -179.1 | -185.1 | SHUT |
| 2026-11-10 04:10 | 15.5 | -18.3 | -64.0 | -108.2 | -150.0 | -169.2 | -179.4 | -185.2 | SHUT |
| 2026-11-10 04:15 | 15.3 | -18.4 | -63.7 | -108.3 | -149.8 | -169.4 | -179.6 | -185.2 | SHUT |
| 2026-11-10 04:20 | 15.3 | -18.4 | -63.9 | -108.2 | -149.7 | -169.1 | -179.6 | -185.2 | SHUT |
| 2026-11-10 04:25 | 15.5 | -18.0 | -63.9 | -108.1 | -149.9 | -169.0 | -179.1 | -185.1 | SHUT |

… (810 more rows in the original file)

## TL-0876\_bushing\_material\_trial.pdf

[Open the file](inputs/TL-0876_bushing_material_trial.pdf) · PDF, 4 KB

```
TL-0876   |   Minsi Cryogenic Systems, Inc.   |   MDB-07 supplement
Page 1
Minsi Cryogenic Systems, Inc., Materials Laboratory
Test report TL-0876: rod guide bushing materials
Terrence Yoshida, 30 November 2026. Requested by S. Hernandez for VR60 position P05.
What was run
Plain rings, 22 OD x 20 long, against 316L sleeves, 14.00 mm, Ra 0.2. Reciprocating, 9 mm stroke, 0.25 MPa,
40 mm/s, 2,000 m of sliding. Dry nitrogen. Cold runs at -150 °C on the bushing carrier. For the cold runs every
ring was bored to give 0.06 mm of clearance at test temperature, so that all seven could be compared on wear
and friction alone. Two rings per condition, mean values shown.
Results
Material
Wear rate, 23
°C
Wear rate,
-150 °C
Starting friction,
-150 °C
After 5
decontamination
cycles
PTFE/lead lined wrapped bush, sintered
bronze on steel back
0.4
0.3
0.09
Not run
PTFE, 25% glass
0.9
0.6
0.10
No change
PEEK, PTFE/graphite/carbon fibre
10/10/10
0.7
0.9
0.17
No change
Polyimide, 15% graphite
1.1
0.8
0.16
Weight +0.9%, OD
+0.03 mm before
drying
UHMWPE (current)
0.6
1.4
0.15
No change
Nylon 6 + MoS2
0.8
3.9
0.24
Weight +2.6%,
surface dulled
Acetal copolymer
0.5
4.6
0.26
Surface chalky,
weight -0.4%
Wear rate in 10-6 mm3/N·m. Scatter between the two rings was up to 30 percent.
Notes
1. Contraction of each polymer is in MDB-07, issue 7. The wrapped bush has a polymer layer about 0.03 mm
thick and followed its steel back, 0.20 percent from 293 K to 88 K.
2. Cycles were run in the small chamber to SOP-DEC-031 with the rings loose on a rack. The wrapped bushes
arrived too late for that batch.
3. Ranked on cold wear rate alone, the order is wrapped bush, glass-filled PTFE, polyimide, PEEK, UHMWPE,
nylon, acetal.
4. The returned pilot bushings (UHMWPE, position 1590 and 1000) were looked at under the microscope. Bore
measured 14.15 at 20 °C. No cracks, no chipping. Both bores carry a light polish all the way round.
```

## VR60-GA-102\_revD.pdf

[Open the file](inputs/VR60-GA-102_revD.pdf) · PDF, 46 KB

```
ARM IN STORE, SECTION ON CENTERLINE
Length 1:20 approx. Widths not to scale
NECK
INSULATION
Carriage and rod actuator (warm side)
750
900
FLANGE A
FLANGE B
WRIST
0  TC1
150  TC2, neck seal
350  TC3, upper bushing
550  TC4
750  TC5, Flange B
1000  middle bushing
1050  TC6
1350  TC7
1590  lowest bushing
1650  TC8, wrist and gripper
STATION, mm below Flange A
P01
P02
P03
P04
P05
P15
P13
P06
P16
16-core cable
in mast bore
DETAIL C. JAW LINKAGE (SCHEMATIC, JAWS SHUT)
Pull rod P03, 9 mm stroke, up to open
Clevis and crosshead. 1.0 lost motion, jaws shut
304 rack
handle
15.0
18.0 from pivot to tip
P07
P08
Arms 15.0 and 18.0 about the pivot. Each jaw tip moves 18/15 of rod travel. Both jaws move. Jaw opening is tip to tip.
Rod up relative to the gripper body opens the jaws.
DETAIL D. BODY TO WRIST SCREW P12 (4 PLACES)
Wrist flange of P02, tapped M6
Body wall P06
18
26 clear
P12
26.0 clear above the wall: 6.0 for the
screw head, up to 20.0 for a collar.
Head diameter 10, collar up to 12.
DETAIL E. GUIDE BUSHING (3 PLACES)
Carrier in mast bore, 316L
P05, OD 22 loose in carrier, length 20
P04 sleeve, OD 14.00, bore 12.0
P03 rod, OD 12.0
DISTANCE FROM HS1, mm
P10 magnet
5
P11 bond
5
P09 spring, P17
15
P12 screws
22
P07 jaws
25
P08 pins
28
P03 rod, clevis end
30
P14 window
35
P02 lower end
45
P04 sleeve, P05 bushing
60
MINSI CRYOGENIC SYSTEMS, INC.
Allentown, Pennsylvania
VR60 RETRIEVAL ARM, GEN. ARRANGEMENT
Drawn S. Hernandez   Chk O. Clark   2026-11-12
VR60-GA-102
Rev D   Sheet 1 of 1
mm, at 20 °C
Cold-side list rev 4
```

## VR60\_cold-side\_parts\_list\_rev4.xlsx

[Open the file](inputs/VR60_cold-side_parts_list_rev4.xlsx) · Excel workbook, 8 KB

**Sheet: Cold-side parts**

| VR60 retrieval arm: cold-side parts list |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Minsi Cryogenic Systems, Inc.   \|   Drawing VR60-GA-102 rev D   \|   List rev 4, 2026-11-30   \|   Quantities per arm, six arms |   |   |   |   |   |   |   |   |   |
| "Current" is the pilot arm as installed in Store 3. Station = distance below Flange A. HS1 = Hall probe in the gripper body. |   |   |   |   |   |   |   |   |   |
| Pos | Part | Qty | What it does | Geometry that is fixed | Current material and condition | Station (mm) / nominal temperature | Load, contact, neighbours | Distance from HS1 (mm) | Drawing office note |
| P01 | Mast tube, upper | 1 | Carries everything below it. Crosses the neck insulation. | OD 60.0 max (neck bore). 750 long, Flange A to Flange B. Wall free. | 6061-T6, 60 x 3.0 | 0 to 750 / +15 to -150 °C | Bending at the root from side load at the gripper. Seal P15 bears on the OD. | 900+ | Flanges are made in the tube material and welded on. Flange B is a bolted joint. |
| P02 | Mast tube, lower | 1 | Carries the gripper. Hangs in the vapour. | OD 60.0 max. 900 long, Flange B to gripper wrist. Wall free. | 6061-T6, 60 x 3.0 | 750 to 1650 / -150 to -185 °C | Wrist flange is tapped M6 for P12. | 45 to 900 | Need not be the same material as P01. |
| P03 | Pull rod | 1 | Opens the jaws. Runs up the bore of the mast to the actuator above Flange A. | OD 12.0. One piece, 1650 from Flange A to the clevis. Threaded M8 end fittings at both ends. | 304 bar, cold drawn, solid | 0 to 1650 / +15 to -185 °C | 120 N tension when opening, nothing when closed. | Clevis end 30 | No room in the bore for a joint or a compensator. |
| P04 | Rod journal sleeve | 3 | Running surface for the rod in the bushings. | 12.0 bore x 14.00 OD (h6) x 30. Pinned and bonded to the rod. | 304, hard chrome, Ra 0.2 | 350, 1000, 1590 | Slides in P05, 9 mm stroke each way. | 60 (lowest) |   |
| P05 | Rod guide bushing | 3 | Guides the rod in the mast bore. | OD 22, length 20. Bore to suit. Held axially in a carrier by a snap ring with 0.10 clearance on the OD. | UHMWPE, machined, bore 14.15 | 350, 1000, 1590 / lowest at -184 °C | 0.25 MPa on projected area. Dry. | 60 (lowest) | Plain ring, not split and not bonded. |
| P06 | Gripper body | 1 | Carries jaws, spring, probe and reader window. | 110 x 70 x 48, pocketed. 18 thick at the wrist face. | 6061-T6, hard anodised | 1650 / -185 °C | Bolted to wrist flange with P12. | 0 | Weight matters here. Probe sits in this part. |
| P07 | Gripper jaw | 2 | Closes under the hook of a 304 rack handle. | 6 thick, see drawing detail C. | 17-4PH, H900 | 1650 / -185 °C | Full rack 6.5 kg. Knocks against the handle on every pick. | 25 |   |
| P08 | Jaw pivot pin | 2 | Jaws turn on it, about 31 degrees a stroke. | Dia 8 g6 x 34. | 304, cold drawn | 1650 / -185 °C | Turns in the bare bore of P07. About 11 MPa on the pin. | 28 |   |
| P09 | Jaw closing spring | 1 | Holds the jaws shut with the power off. | Compression, 2.0 wire, 14 mean dia, 9 active coils. | Music wire, ASTM A228, zinc plated | 1650 / -185 °C | Corrected stress 620 MPa at full stroke. | 15 | Coil shop needs wire, not finished springs. |
| P10 | Jaw position magnet | 1 | Field read by HS1 to tell whether the jaws are shut. | Disc, 8 dia x 4, magnetised through thickness. | NdFeB N42SH, nickel plated | 1650 / -185 °C | Gap to HS1 5.0 closed, 8.5 open. | 5 |   |
| P11 | Magnet bond | 1 | Holds P10 in its pocket in the jaw link. | 0.10 to 0.15 bond line. | Cyanoacrylate | 1650 / -185 °C | Magnet to metal link. | 5 |   |
| P12 | Body to wrist screws | 4 | Clamp P06 to the wrist flange of P02. | M6. Grip is the 18 mm body wall. Assembly preload 8.0 kN each. 20 mm of free height above the body wall under each head. | A4-80 (316), no washer | 1650 / -185 °C | See requirement R-06. | 22 | Head side is open, so a longer screw or a collar under the head will fit. |
| P13 | Flange B screws | 6 | Clamp P01 to P02. | M5 x 30. Grip is 10 + 10 mm of flange. | Alloy steel class 12.9, black | 750 / -150 °C | 5.0 kN each. | 900 |   |
| P14 | Reader window | 1 | Cover over the 13.56 MHz antenna that reads the rack tag. | 60 x 40 x 3 sheet, six M3 screws to P06. | Polycarbonate | 1650 / -185 °C | Knocked now and then by rack handles. | 35 | Antenna is potted 2 mm behind it. |
| P15 | Neck seal | 1 | Wipes on P01 and keeps room air out of the neck. | 60 bore, 5 section, fixed groove. | EPDM, 70 Shore A | 150 / -20 °C | Static in the neck except for 4 mm of Z settling. | 1500 | Counted with the cold side for buying only. |
| P16 | Gripper cable | 1 | HS1, jaw switch and reader. | 16 cores, unscreened, 3.5 m with service loop. Runs down the mast bore, clamped at Flange A and Flange B. | PVC jacket, 24 AWG copper | 0 to 1650 / +15 to -185 °C | HS1 loop allows up to 12 ohm per core. Flexes 9 mm at the gripper end each stroke. | 0 |   |
| P17 | Dry lubricant | - | Pivots, clevis and screw threads. | Thin film. | MoS2 aerosol, resin bonded | 1650 / -185 °C | On P07, P08, clevis pin, P12 threads. | 15 | Reapplied at each warm-up. |
