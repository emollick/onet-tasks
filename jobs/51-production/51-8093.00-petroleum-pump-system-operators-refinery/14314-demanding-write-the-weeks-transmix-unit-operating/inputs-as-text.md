# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## QA-07\_product\_release\_specs\_rev9.pdf

[Open the file](inputs/QA-07_product_release_specs_rev9.pdf) · PDF, 3 KB

```
QA-07 rev 9
Page 1
QA-07 Product Release Specifications
Rev 9, effective October 1, 2025. Owner: C. Harvey, lab
Tanks are released on the house limit. The sales limit is what the customer and the regulation hold us to. A tank
between the two is not released without the operations manager signing for it.
Ultra low sulfur diesel, No. 2 (TK-21)
Property
Method
Sales limit
House release
Flash point, F
D93 A
130 min
134 min
Sulfur, ppm
D5453
15 max
14.0 max
Cloud point, F
D5773
14 max (Oct-Mar)
12 max
Distillation 90%, F
D86
540 to 640
540 to 635
API gravity
D4052
30 min
31 min
Regular gasoline, conventional, no ethanol (TK-31, TK-33)
Property
Method
Sales limit
House release
AKI (R+M)/2
D2699 / D2700
87.0 min
87.2 min
End point, F
D86
437 max
432 max
RVP, psi
D5191
13.5 max (Feb)
13.2 max
Sulfur, ppm
D5453
80 max
50 max
No. 2 heating oil (TK-22)
Property
Method
Sales limit
House release
Flash point, F
D93 A
100 min
110 min
Sulfur, ppm
D5453
500 max
450 max
Tank certification
1. Stop rundown and block the tank in. Mixer off.
2. Settle 6 hours. Draw water.
3. Sample top, middle and bottom and composite.
4. Full certificate testing is 4 hours from sample.
5. Post the certificate at the rack. No truck loads before it is posted.
Octane blends by volume on our stocks. Checked against tank certificates in 2024 and 2025, within 0.1.
```

## RE\_EF-301B\_motor.eml

[Open the file](inputs/RE_EF-301B_motor.eml) · email, 1 KB

```
From: Bryan Morris <bmorris@neusefuelrecovery.com>
To: Kenneth Hernandez <khernandez@neusefuelrecovery.com>
Cc: Anita Griffin <agriffin@neusefuelrecovery.com>, Willie Stone <wstone@neusefuelrecovery.com>
Date: Thu, 05 Feb 2026 10:42:00 -0500
Subject: RE: EF-301B motor

Motor ships tomorrow and should be here Tuesday. I've got the lift booked for
Wednesday morning, so B fan ought to be turning by about 1400 Wednesday the
11th. If the truck's late it's Thursday.

We can do it with the unit running. I'll call the board before I start it.
Pressure should go back to where it was before we lost the fan.

Bryan

> On Thu, Feb 5, 2026 at 9:15 AM, Kenneth Hernandez wrote:
>
> Any word on the motor for B fan? Willie says they've been sitting around
> 15 lb overhead since it went down. Would be nice not to run the whole
> week like that.
>
> Ken
```

## SO-301\_standing\_orders\_rev6.docx

[Open the file](inputs/SO-301_standing_orders_rev6.docx) · Word document, 37 KB

#### T-301 Transmix Unit - Standing Orders

Doc SO-301, rev 6. Effective November 12, 2025. Approved: K. Hernandez. Supersedes rev 5.

##### 1. Unit

Single atmospheric tower, two products. Transmix is charged on FIC-101 through the product exchangers E-301/E-302 to T-301. Overhead goes to the fin-fans EF-301A/B and reflux drum D-301. Net overhead is gasoline. Bottoms are distillate. Bottoms are circulated through fired heater H-301. Nothing is drawn from the side.

##### 2. How it is controlled

- TIC-301 (top temperature) resets reflux flow FIC-302.

- TIC-305 (bottoms temperature) resets fuel to H-301.

- The board sets charge, TIC-301 and TIC-305. Reflux and firing land where they have to.

- OH pressure PI-301 floats on the fin-fans. There is no pressure controller. Normal is 9 to 11 psig with both fans running.

##### 3. Base setpoints

| **Feed**                     | **Charge, bpd** | **TIC-301, F** | **TIC-305, F** | **Aim end point, F** | **Aim flash, F** |
|------------------------------|-----------------|----------------|----------------|----------------------|------------------|
| **TK-11 type**               | 2,250           | 322            | 426            | 412                  | 140              |
| **TK-12 type**               | 2,050           | 322            | 424            | 412                  | 140              |
| **TK-14 type (heating oil)** | 2,450           | 318            | 414            | 410                  | 120              |

Base setpoints are for an average batch. The weekly operating orders govern when they differ.

##### 4. Limits

| **Item**               | **Limit**                          | **Why**                        |
|------------------------|------------------------------------|--------------------------------|
| **FIC-101 charge**     | 1,500 min / 2,500 max bpd          | Heater pass flow / charge pump |
| **H-301 fired duty**   | 8.20 MMBtu/h max, hourly average   | Air permit                     |
| **TIC-305 bottoms**    | 470 F max                          | Heater film temperature        |
| **PI-301 OH pressure** | 22 psig high alarm, PSV at 35 psig | Tower design                   |
| **PDI-303 column dP**  | 3.6 psi high                       | Flooding starts about 3.9      |
| **TK-40 slop**         | 1,000 bbl working                  | Reprocessed when there is room |

##### 5. Start-up and feed changes

From feed-in, the tower takes about 4 hours to line out. Off-test material during line-out goes to TK-40. A feed swap on the run settles in about 2 hours on temperatures.

Distillate can be routed to TK-21, TK-22 or TK-40, gasoline to TK-31, TK-33 or TK-40. A second feed can be trimmed into charge on FIC-104, 0 to 25% of charge. Premium is pumped from TK-32 to TK-31 or TK-33 through the blend meter. Allow 2 hours on the tank mixer.

##### 6. Logs

Board readings every 4 hours. Remarks go in the log, not on sticky notes.

## T-301\_unit\_log\_dec-feb.xlsx

[Open the file](inputs/T-301_unit_log_dec-feb.xlsx) · Excel workbook, 38 KB

**Sheet: Dec 2025**

| Neuse Fuel Recovery, LLC - T-301 transmix unit - 4-hour board readings |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dec 2025   (spot readings as taken off the DCS; tower temps as indicated) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date/time | Feed | FIC-101 charge (bpd) | TIC-301 top temp (F) | PI-301 OH press (psig) | FIC-302 reflux (bpd) | TIC-305 btms temp (F) | H-301 fired duty (MMBtu/h) | PDI-303 column dP (psi) | Gasoline make (bpd) | Distillate make (bpd) | Gaso to | Dist to | Ambient (F) | Board | Remarks |
| 2025-12-01 | TK-11 | 2220 | 319.5 | 10.7 | 1690 | 426.8 | 8.12 | 2.86 | 1155 | 1040 | TK-31 | TK-21 | 41 | AA | Dec mo. start. TK-11 to unit. |
| 2025-12-01 04:00 | TK-11 | 2220 | 320.2 | 10.9 | 1705 | 428.5 | 8.2 | 2.91 | 1170 | 1045 | TK-31 | TK-21 | 38 | AA |   |
| 2025-12-01 08:00 | TK-11 | 2215 | 319.2 | 10.7 | 1705 | 427.1 | 8.16 | 2.81 | 1160 | 1040 | TK-31 | TK-21 | 45 | WS |   |
| 2025-12-01 12:00 | TK-11 | 2210 | 317.7 | 10.3 | 1715 | 424.8 | 8.16 | 2.9 | 1155 | 1035 | TK-31 | TK-21 | 54 | WS |   |
| 2025-12-01 16:00 | TK-11 | 2270 | 318.2 | 10.6 | 1650 | 425.3 | 8.16 | 2.76 | 1200 | 1070 | TK-31 | TK-21 | 56 | WS |   |
| 2025-12-01 20:00 | TK-11 | 2225 | 319.7 | 10.7 | 1700 | 427.2 | 8.17 | 2.87 | 1180 | 1045 | TK-31 | TK-21 | 50 | AA |   |
| 2025-12-02 | TK-11 | 2230 | 317.7 | 10.2 | 1695 | 425 | 8.2 | 2.85 | 1175 | 1040 | TK-31 | TK-21 | 50 | AA |   |
| 2025-12-02 04:00 | TK-11 | 2235 | 318.2 | 10.2 | 1675 | 424.1 | 8.18 | 2.81 | 1175 | 1040 | TK-31 | TK-21 | 48 | AA |   |
| 2025-12-02 08:00 | TK-11 | 2215 | 316.9 | 10 | 1715 | 424.8 | 8.17 | 2.95 | 1170 | 1035 | TK-31 | TK-21 | 54 | WS |   |
| 2025-12-02 12:00 | TK-11 | 2225 | 318.6 | 10.2 | 1710 | 425.6 | 8.17 | 2.89 | 1175 | 1045 | TK-31 | TK-21 | 63 | WS |   |
| 2025-12-02 16:00 | TK-11 | 2215 | 316.9 | 9.9 | 1720 | 425.8 | 8.18 | 2.91 | 1165 | 1035 | TK-31 | TK-21 | 65 | WS |   |
| 2025-12-02 20:00 | TK-11 | 2215 | 318.3 | 10 | 1695 | 424.5 | 8.15 | 2.91 | 1160 | 1040 | TK-31 | TK-21 | 59 | AA |   |
| 2025-12-03 | TK-11 | 2220 | 318.6 | 10.5 | 1700 | 426.1 | 8.17 | 2.82 | 1165 | 1045 | TK-31 | TK-21 | 47 | AA |   |
| 2025-12-03 04:00 | TK-11 | 2225 | 318.2 | 10.7 | 1695 | 427.9 | 8.19 | 2.91 | 1165 | 1040 | TK-31 | TK-21 | 45 | AA |   |
| 2025-12-03 08:00 | TK-11 | 2250 | 319.1 | 10.5 | 1670 | 425.9 | 8.14 | 2.78 | 1185 | 1055 | TK-31 | TK-21 | 51 | WS |   |
| 2025-12-03 12:00 | TK-11 | 2240 | 318.4 | 10.6 | 1695 | 427 | 8.16 | 2.85 | 1180 | 1055 | TK-31 | TK-21 | 60 | WS |   |
| 2025-12-03 16:00 | TK-11 | 2215 | 319.7 | 10.7 | 1725 | 426.7 | 8.12 | 2.88 | 1175 | 1040 | TK-31 | TK-21 | 62 | WS |   |
| 2025-12-03 20:00 | TK-11 | 2260 | 319 | 10.7 | 1670 | 427.4 | 8.17 | 2.79 | 1190 | 1055 | TK-31 | TK-21 | 56 | AA |   |
| 2025-12-04 | TK-11 | 2235 | 319.6 | 11 | 1670 | 428.3 | 8.17 | 2.8 | 1170 | 1045 | TK-31 | TK-21 | 38 | AA |   |
| 2025-12-04 04:00 | TK-11 | 2255 | 320.6 | 10.9 | 1665 | 427.9 | 8.16 | 2.77 | 1195 | 1050 | TK-31 | TK-21 | 35 | AA |   |
| 2025-12-04 08:00 | TK-12 | 2085 | 329.7 | 11 | 1700 | 425.7 | 8.2 | 2.96 | 1295 | 785 | TK-31 | TK-21 | 42 | WS |   |
| 2025-12-04 12:00 | TK-12 | 2090 | 328 | 10.9 | 1695 | 425.7 | 8.2 | 3.03 | 1300 | 790 | TK-31 | TK-21 | 50 | WS |   |
| 2025-12-04 16:00 | TK-12 | 2075 | 330.2 | 11.1 | 1680 | 426.1 | 8.11 | 3 | 1280 | 780 | TK-31 | TK-21 | 53 | WS |   |
| 2025-12-04 20:00 | TK-12 | 2080 | 328.6 | 10.8 | 1695 | 424 | 8.19 | 3.04 | 1285 | 785 | TK-31 | TK-21 | 46 | AA |   |
| 2025-12-05 | TK-12 | 2120 | 326.2 | 9.9 | 1650 | 422.1 | 8.2 | 3.08 | 1310 | 800 | TK-31 | TK-21 | 39 | JL |   |
| 2025-12-05 04:00 | TK-12 | 2080 | 326.4 | 9.9 | 1690 | 422.1 | 8.14 | 3.14 | 1285 | 785 | TK-31 | TK-21 | 36 | JL |   |
| 2025-12-05 08:00 | TK-12 | 2110 | 325.7 | 9.8 | 1650 | 421.5 | 8.18 | 3.1 | 1300 | 795 | TK-31 | TK-21 | 43 | RT |   |
| 2025-12-05 12:00 | TK-12 | 2085 | 326.8 | 9.7 | 1695 | 421.7 | 8.14 | 3.1 | 1300 | 780 | TK-31 | TK-21 | 51 | RT |   |
| 2025-12-05 16:00 | TK-12 | 2100 | 325.5 | 9.7 | 1675 | 419.8 | 8.15 | 3.15 | 1295 | 790 | TK-31 | TK-21 | 54 | RT |   |
| 2025-12-05 20:00 | TK-12 | 2095 | 325.6 | 9.7 | 1695 | 420.1 | 8.15 | 3.12 | 1295 | 795 | TK-31 | TK-21 | 47 | JL |   |
| 2025-12-06 | TK-12 | 2120 | 326.8 | 10 | 1640 | 421.2 | 8.2 | 3.09 | 1305 | 800 | TK-31 | TK-21 | 29 | JL |   |
| 2025-12-06 04:00 | TK-12 | 2110 | 327.2 | 10.2 | 1655 | 422.1 | 8.18 | 3.06 | 1300 | 790 | TK-31 | TK-21 | 27 | JL |   |
| 2025-12-06 08:00 | TK-12 | 2100 | 327.5 | 10.4 | 1665 | 424 | 8.13 | 3.12 | 1295 | 790 | TK-31 | TK-21 | 33 | RT |   |
| 2025-12-06 12:00 | TK-12 | 2080 | 327.2 | 10.2 | 1715 | 423.5 | 8.14 | 3.12 | 1295 | 785 | TK-31 | TK-21 | 42 | RT |   |
| 2025-12-06 16:00 | TK-12 | 2085 | 326.7 | 10.2 | 1715 | 424 | 8.19 | 3.03 | 1295 | 780 | TK-31 | TK-21 | 44 | RT |   |
| 2025-12-06 20:00 | TK-12 | 2105 | 327.1 | 10.4 | 1665 | 422.4 | 8.12 | 3.01 | 1300 | 790 | TK-31 | TK-21 | 38 | JL |   |
| 2025-12-07 | TK-12 | 2110 | 325.4 | 9.6 | 1630 | 421.3 | 8.1 | 3.05 | 1295 | 795 | TK-31 | TK-21 | 39 | JL |   |
| 2025-12-07 04:00 | TK-12 | 2100 | 325.1 | 9.5 | 1645 | 420 | 8.18 | 3.09 | 1285 | 785 | TK-31 | TK-21 | 37 | JL |   |
| 2025-12-07 08:00 | TK-11 | 2105 | 312.1 | 9.7 | 1870 | 438.4 | 8.2 | 3.15 | 1095 | 1005 | TK-31 | TK-21 | 43 | RT | Swap to TK-11. Dist to high side of flash for TK-21 (marine order) |
| 2025-12-07 12:00 | TK-11 | 2115 | 310.4 | 9.5 | 1860 | 436.6 | 8.2 | 3.08 | 1100 | 1010 | TK-31 | TK-21 | 52 | RT |   |
| 2025-12-07 16:00 | TK-11 | 2135 | 310.8 | 9.3 | 1820 | 435.7 | 8.18 | 3.09 | 1105 | 1010 | TK-31 | TK-21 | 54 | RT |   |
| 2025-12-07 20:00 | TK-11 | 2120 | 312.1 | 9.6 | 1855 | 437.4 | 8.17 | 3.03 | 1105 | 1005 | TK-31 | TK-21 | 48 | JL |   |
| 2025-12-08 | TK-11 | 2120 | 314.9 | 10.8 | 1845 | 441.9 | 8.14 | 2.97 | 1095 | 1005 | TK-31 | TK-21 | 46 | JL |   |
| 2025-12-08 04:00 | TK-11 | 2110 | 314.3 | 10.7 | 1855 | 441 | 8.19 | 3 | 1095 | 1000 | TK-31 | TK-21 | 43 | JL |   |
| 2025-12-08 08:00 | TK-11 | 2135 | 315.8 | 10.8 | 1825 | 440.4 | 8.2 | 2.94 | 1100 | 1010 | TK-31 | TK-21 | 50 | RT |   |
| 2025-12-08 12:00 | TK-11 | 2125 | 313.5 | 10.6 | 1850 | 440 | 8.18 | 2.97 | 1100 | 1015 | TK-31 | TK-21 | 59 | RT |   |
| 2025-12-08 16:00 | TK-11 | 2115 | 313.9 | 10.5 | 1860 | 439.6 | 8.14 | 3.07 | 1100 | 1010 | TK-31 | TK-21 | 61 | RT |   |
| 2025-12-08 20:00 | TK-11 | 2120 | 313.8 | 10.6 | 1835 | 439.2 | 8.15 | 3 | 1100 | 1000 | TK-31 | TK-21 | 54 | JL |   |
| 2025-12-09 | TK-11 | 2125 | 314.8 | 10.1 | 1835 | 438.1 | 8.17 | 3.03 | 1105 | 1010 | TK-33 | TK-21 | 35 | AA |   |
| 2025-12-09 04:00 | TK-11 | 2090 | 312 | 10 | 1910 | 439 | 8.1 | 3.09 | 1095 | 1000 | TK-33 | TK-21 | 33 | AA |   |
| 2025-12-09 08:00 | TK-11 | 2145 | 313.5 | 10.1 | 1815 | 439.9 | 8.18 | 3 | 1110 | 1020 | TK-33 | TK-21 | 39 | WS |   |
| 2025-12-09 12:00 | TK-11 | 2125 | 311.6 | 10 | 1865 | 437.5 | 8.2 | 3.04 | 1105 | 1010 | TK-33 | TK-21 | 48 | WS |   |
| 2025-12-09 16:00 | TK-11 | 2090 | 312.4 | 10 | 1900 | 437.6 | 8.17 | 3.06 | 1090 | 990 | TK-33 | TK-21 | 50 | WS |   |
| 2025-12-09 20:00 | TK-11 | 2120 | 311.3 | 10.1 | 1860 | 438.7 | 8.2 | 3.04 | 1095 | 1010 | TK-33 | TK-21 | 44 | AA |   |
| 2025-12-10 | TK-11 | 2110 | 309.8 | 9 | 1850 | 435.4 | 8.09 | 3.09 | 1095 | 1005 | TK-31 | TK-21 | 40 | AA |   |
| 2025-12-10 04:00 | TK-11 | 2120 | 310.3 | 9.2 | 1860 | 436.9 | 8.15 | 3.04 | 1105 | 1005 | TK-31 | TK-21 | 38 | AA |   |
| 2025-12-10 08:00 | TK-12 | 2065 | 329.2 | 9.1 | 1705 | 427.9 | 8.17 | 3.23 | 1275 | 775 | TK-31 | TK-21 | 44 | WS |   |

… (129 more rows in the original file)

**Sheet: Jan 2026**

| Neuse Fuel Recovery, LLC - T-301 transmix unit - 4-hour board readings |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Jan 2026   (spot readings as taken off the DCS; tower temps as indicated) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date/time | Feed | FIC-101 charge (bpd) | TIC-301 top temp (F) | PI-301 OH press (psig) | FIC-302 reflux (bpd) | TIC-305 btms temp (F) | H-301 fired duty (MMBtu/h) | PDI-303 column dP (psi) | Gasoline make (bpd) | Distillate make (bpd) | Gaso to | Dist to | Ambient (F) | Board | Remarks |
| 2026-01-01 | TK-11 | 2340 | 341.5 | 10.5 | 1500 | 429.9 | 8.18 | 2.67 | 1290 | 1050 | TK-31 | TK-21 | 27 | JL | Happy New Year. Quiet night |
| 2026-01-01 04:00 | TK-11 | 2310 | 340.7 | 10.8 | 1540 | 429.3 | 8.17 | 2.73 | 1265 | 1030 | TK-31 | TK-21 | 24 | JL |   |
| 2026-01-01 08:00 | TK-11 | 2310 | 341.2 | 10.5 | 1560 | 429.1 | 8.2 | 2.76 | 1270 | 1035 | TK-31 | TK-21 | 31 | RT |   |
| 2026-01-01 12:00 | TK-11 | 2335 | 340.8 | 10.6 | 1500 | 428.5 | 8.16 | 2.67 | 1275 | 1045 | TK-31 | TK-21 | 39 | RT |   |
| 2026-01-01 16:00 | TK-11 | 2340 | 341.7 | 10.4 | 1505 | 428.5 | 8.2 | 2.78 | 1280 | 1045 | TK-31 | TK-21 | 42 | RT |   |
| 2026-01-01 20:00 | TK-11 | 2330 | 341.6 | 10.5 | 1505 | 427.9 | 8.13 | 2.66 | 1270 | 1035 | TK-31 | TK-21 | 35 | JL |   |
| 2026-01-02 | TK-11 | 2355 | 337.6 | 9.6 | 1485 | 426.2 | 8.17 | 2.71 | 1290 | 1055 | TK-31 | TK-21 | 31 | AA |   |
| 2026-01-02 04:00 | TK-11 | 2320 | 337.8 | 9.7 | 1510 | 426.1 | 8.1 | 2.77 | 1265 | 1040 | TK-31 | TK-21 | 28 | AA |   |
| 2026-01-02 08:00 | TK-12 | 1950 | 321.8 | 9.7 | 1905 | 440.2 | 8.2 | 3.29 | 1200 | 745 | TK-31 | TK-21 | 35 | WS |   |
| 2026-01-02 12:00 | TK-12 | 1945 | 322.6 | 9.9 | 1895 | 440.2 | 8.14 | 3.3 | 1195 | 740 | TK-31 | TK-21 | 43 | WS |   |
| 2026-01-02 16:00 | TK-12 | 1960 | 323.9 | 10.1 | 1895 | 440.8 | 8.2 | 3.26 | 1205 | 750 | TK-31 | TK-21 | 46 | WS |   |
| 2026-01-02 20:00 | TK-12 | 1955 | 321.7 | 9.7 | 1890 | 441 | 8.15 | 3.3 | 1205 | 750 | TK-31 | TK-21 | 39 | AA |   |
| 2026-01-03 | TK-12 | 1965 | 323.1 | 9.7 | 1880 | 440.8 | 8.2 | 3.23 | 1205 | 740 | TK-31 | TK-21 | 45 | AA |   |
| 2026-01-03 04:00 | TK-12 | 1965 | 323.9 | 10 | 1870 | 440.9 | 8.2 | 3.33 | 1210 | 740 | TK-31 | TK-21 | 43 | AA |   |
| 2026-01-03 08:00 | TK-12 | 1940 | 324.1 | 9.9 | 1905 | 441.8 | 8.18 | 3.27 | 1200 | 735 | TK-31 | TK-21 | 49 | WS |   |
| 2026-01-03 12:00 | TK-12 | 1975 | 321.7 | 9.7 | 1850 | 439 | 8.16 | 3.24 | 1215 | 755 | TK-31 | TK-21 | 58 | WS |   |
| 2026-01-03 16:00 | TK-12 | 1945 | 323.1 | 9.9 | 1900 | 441.1 | 8.18 | 3.32 | 1190 | 740 | TK-31 | TK-21 | 60 | WS |   |
| 2026-01-03 20:00 | TK-12 | 1935 | 323.1 | 10.1 | 1925 | 440.7 | 8.19 | 3.3 | 1195 | 740 | TK-31 | TK-21 | 54 | AA |   |
| 2026-01-04 | TK-12 | 1950 | 326.1 | 10.8 | 1900 | 443.8 | 8.08 | 3.3 | 1200 | 740 | TK-31 | TK-21 | 37 | AA |   |
| 2026-01-04 04:00 | TK-12 | 1925 | 327.2 | 11.1 | 1915 | 444.6 | 8.2 | 3.27 | 1175 | 735 | TK-31 | TK-21 | 34 | AA |   |
| 2026-01-04 08:00 | TK-12 | 1955 | 326.9 | 10.8 | 1880 | 444.4 | 8.17 | 3.29 | 1200 | 740 | TK-31 | TK-21 | 41 | WS |   |
| 2026-01-04 12:00 | TK-12 | 1945 | 327 | 11 | 1880 | 444.8 | 8.16 | 3.2 | 1190 | 735 | TK-31 | TK-21 | 49 | WS |   |
| 2026-01-04 16:00 | TK-12 | 1935 | 327.2 | 10.8 | 1885 | 445.5 | 8.14 | 3.28 | 1185 | 735 | TK-31 | TK-21 | 52 | WS |   |
| 2026-01-04 20:00 | TK-12 | 1955 | 326.3 | 10.8 | 1860 | 444 | 8.12 | 3.12 | 1195 | 740 | TK-31 | TK-21 | 45 | AA |   |
| 2026-01-05 | TK-12 | 1955 | 320.8 | 9.4 | 1900 | 438.3 | 8.2 | 3.33 | 1195 | 745 | TK-31 | TK-21 | 36 | AA |   |
| 2026-01-05 04:00 | TK-12 | 1950 | 321.4 | 9.4 | 1895 | 438 | 8.2 | 3.37 | 1200 | 740 | TK-31 | TK-21 | 34 | AA |   |
| 2026-01-05 08:00 | TK-11 | 2075 | 318.5 | 9.2 | 1885 | 447.7 | 8.18 | 3.18 | 1105 | 960 | TK-31 | TK-21 | 40 | WS | TK-11 to unit. Bring flash up - TK-21 marine |
| 2026-01-05 12:00 | TK-11 | 2045 | 318.2 | 9.4 | 1895 | 448 | 8.12 | 3.23 | 1080 | 950 | TK-31 | TK-21 | 49 | WS |   |
| 2026-01-05 16:00 | TK-11 | 2065 | 318.6 | 9.2 | 1880 | 446.1 | 8.16 | 3.22 | 1090 | 955 | TK-31 | TK-21 | 51 | WS |   |
| 2026-01-05 20:00 | TK-11 | 2060 | 317.2 | 9.3 | 1905 | 446.1 | 8.12 | 3.16 | 1090 | 955 | TK-31 | TK-21 | 45 | AA |   |
| 2026-01-06 | TK-11 | 2050 | 322.1 | 10.3 | 1910 | 451.8 | 8.18 | 3.1 | 1090 | 945 | TK-31 | TK-21 | 36 | JL |   |
| 2026-01-06 04:00 | TK-11 | 2050 | 319.9 | 10.1 | 1915 | 449.8 | 8.18 | 3.12 | 1095 | 955 | TK-31 | TK-21 | 34 | JL |   |
| 2026-01-06 08:00 | TK-11 | 2050 | 321.6 | 10.2 | 1925 | 449.9 | 8.18 | 3.16 | 1095 | 945 | TK-31 | TK-21 | 40 | RT |   |
| 2026-01-06 12:00 | TK-11 | 2070 | 321.2 | 10 | 1900 | 448.6 | 8.17 | 3.15 | 1105 | 965 | TK-31 | TK-21 | 49 | RT |   |
| 2026-01-06 16:00 | TK-11 | 2070 | 321 | 10.3 | 1895 | 448.6 | 8.2 | 3.06 | 1095 | 955 | TK-31 | TK-21 | 51 | RT |   |
| 2026-01-06 20:00 | TK-11 | 2075 | 320.4 | 10.3 | 1875 | 449.1 | 8.2 | 3.15 | 1085 | 960 | TK-31 | TK-21 | 45 | JL |   |
| 2026-01-07 | TK-11 | 2045 | 316.3 | 9.4 | 1930 | 448.9 | 8.2 | 3.23 | 1085 | 950 | TK-31 | TK-21 | 24 | JL |   |
| 2026-01-07 04:00 | TK-11 | 2070 | 317.2 | 9.4 | 1900 | 447 | 8.17 | 3.17 | 1100 | 955 | TK-31 | TK-21 | 22 | JL |   |
| 2026-01-07 08:00 | TK-11 | 2060 | 319.3 | 9.5 | 1905 | 447.4 | 8.1 | 3.06 | 1100 | 955 | TK-31 | TK-21 | 28 | RT |   |
| 2026-01-07 12:00 | TK-11 | 2060 | 318.3 | 9.4 | 1930 | 447.3 | 8.2 | 3.17 | 1100 | 950 | TK-31 | TK-21 | 37 | RT |   |
| 2026-01-07 16:00 | TK-11 | 2060 | 318.7 | 9.5 | 1880 | 446.6 | 8.2 | 3.16 | 1090 | 955 | TK-31 | TK-21 | 39 | RT |   |
| 2026-01-07 20:00 | TK-11 | 2035 | 317.4 | 9.2 | 1930 | 446.4 | 8.14 | 3.04 | 1085 | 940 | TK-31 | TK-21 | 33 | JL |   |
| 2026-01-08 | TK-11 | 2030 | 321.9 | 10.4 | 1975 | 451.9 | 8.19 | 3.24 | 1090 | 935 | TK-31 | TK-21 | 38 | JL |   |
| 2026-01-08 04:00 | TK-11 | 2055 | 319.7 | 10.1 | 1930 | 449.4 | 8.2 | 3.23 | 1095 | 955 | TK-31 | TK-21 | 35 | JL |   |
| 2026-01-08 08:00 | TK-12 | 2045 | 311 | 10.1 | 1790 | 420.4 | 8.16 | 3.16 | 1230 | 810 | TK-31 | TK-21 | 42 | RT |   |
| 2026-01-08 12:00 | TK-12 | 2060 | 310.8 | 10 | 1780 | 418.1 | 8.18 | 3.12 | 1235 | 815 | TK-31 | TK-21 | 50 | RT |   |
| 2026-01-08 16:00 | TK-12 | 2090 | 312.5 | 10.1 | 1710 | 416.3 | 8.2 | 3.03 | 1250 | 830 | TK-31 | TK-21 | 53 | RT |   |
| 2026-01-08 20:00 | TK-12 | 2070 | 312 | 10.2 | 1740 | 418.7 | 8.14 | 3.12 | 1240 | 810 | TK-31 | TK-21 | 46 | JL |   |
| 2026-01-09 | TK-12 | 2060 | 312.5 | 10.5 | 1770 | 418.4 | 8.19 | 3.11 | 1235 | 820 | TK-33 | TK-21 | 50 | JL |   |
| 2026-01-09 04:00 | TK-12 | 2065 | 311.5 | 10.2 | 1765 | 417.6 | 8.2 | 3.13 | 1235 | 815 | TK-33 | TK-21 | 47 | JL |   |
| 2026-01-09 08:00 | TK-12 | 2055 | 313.1 | 10.2 | 1755 | 419.6 | 8.15 | 3.11 | 1240 | 805 | TK-33 | TK-21 | 54 | RT |   |
| 2026-01-09 12:00 | TK-12 | 2045 | 312 | 10.3 | 1775 | 418.8 | 8.13 | 3.1 | 1225 | 810 | TK-33 | TK-21 | 62 | RT | Permit stack check, no issues |
| 2026-01-09 16:00 | TK-12 | 2055 | 312.3 | 10.1 | 1760 | 418.1 | 8.12 | 3.16 | 1230 | 805 | TK-33 | TK-21 | 65 | RT |   |
| 2026-01-09 20:00 | TK-12 | 2045 | 312.2 | 10.2 | 1790 | 419.3 | 8.2 | 3.04 | 1230 | 805 | TK-33 | TK-21 | 58 | JL |   |
| 2026-01-10 | TK-12 | 2035 | 311.2 | 10 | 1785 | 417.8 | 8.17 | 3.19 | 1220 | 805 | TK-31 | TK-21 | 44 | AA |   |
| 2026-01-10 04:00 | TK-12 | 2060 | 311 | 9.9 | 1770 | 417.9 | 8.17 | 3.14 | 1245 | 810 | TK-31 | TK-21 | 42 | AA |   |
| 2026-01-10 08:00 | TK-12 | 2055 | 310.8 | 9.9 | 1780 | 417.4 | 8.15 | 3.16 | 1235 | 815 | TK-31 | TK-21 | 48 | WS |   |

… (129 more rows in the original file)

**Sheet: Feb 2026**

| Neuse Fuel Recovery, LLC - T-301 transmix unit - 4-hour board readings |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Feb 2026   (spot readings as taken off the DCS; tower temps as indicated) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date/time | Feed | FIC-101 charge (bpd) | TIC-301 top temp (F) | PI-301 OH press (psig) | FIC-302 reflux (bpd) | TIC-305 btms temp (F) | H-301 fired duty (MMBtu/h) | PDI-303 column dP (psi) | Gasoline make (bpd) | Distillate make (bpd) | Gaso to | Dist to | Ambient (F) | Board | Remarks |
| 2026-02-01 | TK-11 | 2265 | 341.9 | 15.2 | 1650 | 441.7 | 8.18 | 2.61 | 1195 | 1070 | TK-31 | TK-21 | 42 | JL |   |
| 2026-02-01 04:00 | TK-11 | 2225 | 341.9 | 15.1 | 1680 | 441 | 8.13 | 2.57 | 1170 | 1040 | TK-31 | TK-21 | 40 | JL |   |
| 2026-02-01 08:00 | TK-11 | 2215 | 342.9 | 15.1 | 1710 | 442.8 | 8.15 | 2.63 | 1175 | 1035 | TK-31 | TK-21 | 46 | RT |   |
| 2026-02-01 12:00 | TK-11 | 2265 | 342.8 | 15 | 1640 | 439.6 | 8.2 | 2.59 | 1195 | 1065 | TK-31 | TK-21 | 55 | RT |   |
| 2026-02-01 16:00 | TK-11 | 2220 | 343.2 | 15.2 | 1705 | 442.1 | 8.19 | 2.67 | 1175 | 1040 | TK-31 | TK-21 | 57 | RT |   |
| 2026-02-01 20:00 | TK-11 | 2240 | 342.8 | 15.3 | 1685 | 442.5 | 8.2 | 2.58 | 1180 | 1045 | TK-31 | TK-21 | 51 | JL |   |
| 2026-02-02 | TK-11 | 2255 | 342.5 | 15.3 | 1650 | 441.7 | 8.19 | 2.62 | 1180 | 1055 | TK-31 | TK-21 | 41 | JL |   |
| 2026-02-02 04:00 | TK-11 | 2235 | 342.7 | 15.3 | 1705 | 441 | 8.2 | 2.62 | 1185 | 1050 | TK-31 | TK-21 | 38 | JL |   |
| 2026-02-02 08:00 | TK-12 | 2045 | 348.8 | 15.2 | 1685 | 438.8 | 8 | 2.78 | 1260 | 780 | TK-31 | TK-21 | 45 | RT |   |
| 2026-02-02 12:00 | TK-12 | 2045 | 349.3 | 15.3 | 1690 | 440.3 | 8.13 | 2.72 | 1255 | 775 | TK-31 | TK-21 | 53 | RT |   |
| 2026-02-02 16:00 | TK-12 | 2050 | 349 | 15.2 | 1605 | 440.2 | 7.89 | 2.52 | 1275 | 775 | TK-31 | TK-21 | 56 | RT |   |
| 2026-02-02 20:00 | TK-12 | 2050 | 349.2 | 15.2 | 1630 | 439.8 | 7.95 | 2.73 | 1260 | 775 | TK-31 | TK-21 | 49 | JL |   |
| 2026-02-03 | TK-12 | 2055 | 348.7 | 15.1 | 1665 | 440.5 | 8 | 2.73 | 1280 | 780 | TK-31 | TK-21 | 24 | AA |   |
| 2026-02-03 04:00 | TK-12 | 1505 | 347.4 | 14.7 | 815 | 404.6 | 5.12 | 1.11 | 905 | 585 | TK-31 | TK-21 | 22 | AA | H-301 tripped 0220 on low fuel gas press. Relit 0305. Bottoms temp way down |
| 2026-02-03 08:00 | TK-12 | 2055 | 349.2 | 15 | 1605 | 438.2 | 7.97 | 2.6 | 1270 | 780 | TK-31 | TK-40 | 28 | WS | Dist was still lined to TK-21 - flash bad per lab. Swung to TK-40 0910 |
| 2026-02-03 12:00 | TK-12 | 2055 | 349.7 | 15.1 | 1690 | 438.7 | 8.07 | 2.82 | 1275 | 780 | TK-31 | TK-21 | 37 | WS | Lined out. Dist back to TK-21 1230 |
| 2026-02-03 16:00 | TK-12 | 2050 | 349.2 | 15.1 | 1660 | 439.3 | 7.99 | 2.69 | 1260 | 780 | TK-31 | TK-21 | 39 | WS |   |
| 2026-02-03 20:00 | TK-12 | 2055 | 349.8 | 14.9 | 1630 | 438.8 | 7.98 | 2.69 | 1270 | 775 | TK-31 | TK-21 | 33 | AA |   |
| 2026-02-04 | TK-12 | 2055 | 346.3 | 14.2 | 1725 | 437 | 8.15 | 2.89 | 1265 | 780 | TK-31 | TK-21 | 43 | AA |   |
| 2026-02-04 04:00 | TK-12 | 2045 | 346.5 | 14.3 | 1640 | 436.6 | 7.98 | 2.75 | 1265 | 775 | TK-31 | TK-21 | 41 | AA |   |
| 2026-02-04 08:00 | TK-12 | 2050 | 345.9 | 14.1 | 1630 | 437.3 | 7.93 | 2.8 | 1260 | 775 | TK-31 | TK-21 | 47 | WS |   |
| 2026-02-04 12:00 | TK-12 | 2055 | 346.9 | 14.3 | 1615 | 437.7 | 7.96 | 2.75 | 1265 | 780 | TK-31 | TK-21 | 56 | WS |   |
| 2026-02-04 16:00 | TK-12 | 2050 | 347.7 | 14 | 1555 | 435.5 | 7.84 | 2.62 | 1265 | 775 | TK-31 | TK-21 | 58 | WS | Feed out at 1640. Unit down for E-302 cleaning |

## lab\_memo\_2026-02-05.docx

[Open the file](inputs/lab_memo_2026-02-05.docx) · Word document, 37 KB

#### Lab memo

To: Kenneth Hernandez  
From: Cheryl Harvey, lab  
Cc: Anita Griffin, Margaret Boyd  
Date: Thursday, February 5, 2026  
Re: Feed tank results and recommendations for the week of Feb 9

All three feed tanks were sampled top/middle/bottom this morning and composited. Product tank comps are from the same round. Everything below is also in the LIMS export.

| **Feed tank** | **Sulfur, ppm** | **Gasoline cut, vol %** | **Jet/kero est., vol %** | **Distillate, vol %** | **API** | **Gasoline AKI at 410 EP** |
|---------------|-----------------|-------------------------|--------------------------|-----------------------|---------|----------------------------|
| **TK-11**     | 8.0             | 52.5                    | 2.0                      | 45.5                  | 52.8    | 86.4                       |
| **TK-12**     | 8.1             | 61.0                    | 1.9                      | 37.1                  | 55.1    | 86.9                       |
| **TK-14**     | 64              | 48.5                    | 12.0                     | 39.5                  | 50.6    | 85.0                       |

Gasoline cut is from SimDis at our usual 410 F gasoline end point. Sulfur is on the whole sample. Last column is from a lab still cut on each comp. Water is trace in TK-11 and TK-12, and TK-14 had its water drawn off Tuesday.

| **Product tank**      | **Flash, F**     | **Sulfur, ppm** | **AKI** | **End point, F** | **RVP, psi** |
|-----------------------|------------------|-----------------|---------|------------------|--------------|
| **TK-21 ULSD**        | 112 (retest 112) | 10.5            | \-      | \-               | \-           |
| **TK-22 heating oil** | 138              | 172             | \-      | \-               | \-           |
| **TK-31 regular**     | \-               | 9.2             | 86.2    | 414              | 11.5         |
| **TK-32 premium**     | \-               | 8.0             | 93.4    | 389              | 12.1         |

##### Recommendations

1.  **TK-14.** Cut it in at 10% of charge with TK-11 starting Monday. The blended charge works out to 13.6 ppm (0.9 x 8.0 + 0.1 x 64), which is inside 15, so the distillate can go to TK-21 as ULSD and we are not selling it as heating oil. It also gets TK-14 moving early ahead of the Saturday receipt. We saw higher sulfur on the January trial, but that TK-14 batch was dirtier (70 ppm) and I am not convinced the lines were clean.

2.  **End point.** Gasoline has been averaging around 412 F against a limit of 437. I would bring the top temperature up and run 428 to 430. That is about 1.5% of charge we are leaving in the distillate, and gasoline is the tighter order on volume.

3.  **TK-21 flash.** The heel from Tuesday's trip is confirmed at 112 F. Rundown will need to be on the high side to bring the tank up before Friday.

4.  **Sampling.** We will stay on 0000 / 0800 / 1600 for both streams. Flash and sulfur are about 2 hours from sample to phone call, end point about 1.5 hours, octane is day shift only. Extra samples any time if the board calls first.

Cheryl

## lab\_results\_dec-feb.csv

[Open the file](inputs/lab_results_dec-feb.csv) · CSV table, 74 KB

| sample\_id | sampled | stream | test | method | result | units | comment |
|---|---|---|---|---|---|---|---|
| 25-4101 | 11/30/2025 19:00 | TK-11 feed | Sulfur | D5453 | 8.1 | ppm |   |
| 25-4101 | 11/30/2025 19:00 | TK-11 feed | Gasoline cut | SimDis D2887 | 52.8 | vol % |   |
| 25-4101 | 11/30/2025 19:00 | TK-11 feed | Jet/kero est. | SimDis D2887 | 2.0 | vol % |   |
| 25-4101 | 11/30/2025 19:00 | TK-11 feed | API gravity | D4052 | 54.5 | API |   |
| 25-4102 | 12/01/2025 00:00 | OH gasoline | Dist. end point | D86 | 405 | F |   |
| 25-4103 | 12/01/2025 00:00 | Distillate rundown | Flash | D93A | 139 | F |   |
| 25-4103 | 12/01/2025 00:00 | Distillate rundown | Sulfur | D5453 | 6.9 | ppm |   |
| 25-4104 | 12/01/2025 08:00 | OH gasoline | Dist. end point | D86 | 406 | F |   |
| 25-4104 | 12/01/2025 08:00 | OH gasoline | Dist. 50% | D86 | 208 | F |   |
| 25-4104 | 12/01/2025 08:00 | OH gasoline | RVP (DVPE) | D5191 | 11.3 | psi |   |
| 25-4104 | 12/01/2025 08:00 | OH gasoline | AKI (R+M)/2 | D2699/D2700 | 86.5 |   |   |
| 25-4104 | 12/01/2025 08:00 | OH gasoline | Sulfur | D5453 | 9.2 | ppm |   |
| 25-4105 | 12/01/2025 08:00 | Distillate rundown | Flash | D93A | 140 | F |   |
| 25-4105 | 12/01/2025 08:00 | Distillate rundown | Sulfur | D5453 | 7.2 | ppm |   |
| 25-4105 | 12/01/2025 08:00 | Distillate rundown | API gravity | D4052 | 36.2 | API |   |
| 25-4105 | 12/01/2025 08:00 | Distillate rundown | Dist. 90% | D86 | 597 | F |   |
| 25-4105 | 12/01/2025 08:00 | Distillate rundown | Cloud | D5773 | 7 | F |   |
| 25-4106 | 12/01/2025 16:00 | OH gasoline | Dist. end point | D86 | 404 | F |   |
| 25-4107 | 12/01/2025 16:00 | Distillate rundown | Flash | D93A | 138 | F |   |
| 25-4107 | 12/01/2025 16:00 | Distillate rundown | Sulfur | D5453 | 7.1 | ppm |   |
| 25-4108 | 12/02/2025 00:00 | OH gasoline | Dist. end point | D86 | 405 | F |   |
| 25-4109 | 12/02/2025 00:00 | Distillate rundown | Flash | D93A | 139 | F |   |
| 25-4109 | 12/02/2025 00:00 | Distillate rundown | Sulfur | D5453 | 7.0 | ppm |   |
| 25-4110 | 12/02/2025 08:00 | OH gasoline | Dist. end point | D86 | 405 | F |   |
| 25-4110 | 12/02/2025 08:00 | OH gasoline | Dist. 50% | D86 | 210 | F |   |
| 25-4110 | 12/02/2025 08:00 | OH gasoline | RVP (DVPE) | D5191 | 11.5 | psi |   |
| 25-4110 | 12/02/2025 08:00 | OH gasoline | AKI (R+M)/2 | D2699/D2700 | 86.6 |   |   |
| 25-4110 | 12/02/2025 08:00 | OH gasoline | Sulfur | D5453 | 8.7 | ppm |   |
| 25-4111 | 12/02/2025 08:00 | Distillate rundown | Flash | D93A | 138 | F |   |
| 25-4111 | 12/02/2025 08:00 | Distillate rundown | Sulfur | D5453 | 7.2 | ppm |   |
| 25-4111 | 12/02/2025 08:00 | Distillate rundown | API gravity | D4052 | 35.9 | API |   |
| 25-4111 | 12/02/2025 08:00 | Distillate rundown | Dist. 90% | D86 | 605 | F |   |
| 25-4111 | 12/02/2025 08:00 | Distillate rundown | Cloud | D5773 | 5 | F |   |
| 25-4112 | 12/02/2025 16:00 | OH gasoline | Dist. end point | D86 | 410 | F |   |
| 25-4113 | 12/02/2025 16:00 | Distillate rundown | Flash | D93A | 139 | F |   |
| 25-4113 | 12/02/2025 16:00 | Distillate rundown | Sulfur | D5453 | 7.2 | ppm |   |
| 25-4114 | 12/03/2025 00:00 | OH gasoline | Dist. end point | D86 | 407 | F |   |
| 25-4115 | 12/03/2025 00:00 | Distillate rundown | Flash | D93A | 137 | F |   |
| 25-4115 | 12/03/2025 00:00 | Distillate rundown | Sulfur | D5453 | 7.2 | ppm |   |
| 25-4116 | 12/03/2025 08:00 | OH gasoline | Dist. end point | D86 | 406 | F |   |
| 25-4116 | 12/03/2025 08:00 | OH gasoline | Dist. 50% | D86 | 212 | F |   |
| 25-4116 | 12/03/2025 08:00 | OH gasoline | RVP (DVPE) | D5191 | 11.4 | psi |   |
| 25-4116 | 12/03/2025 08:00 | OH gasoline | AKI (R+M)/2 | D2699/D2700 | 86.5 |   |   |
| 25-4116 | 12/03/2025 08:00 | OH gasoline | Sulfur | D5453 | 9.1 | ppm |   |
| 25-4117 | 12/03/2025 08:00 | Distillate rundown | Flash | D93A | 137 | F |   |
| 25-4117 | 12/03/2025 08:00 | Distillate rundown | Sulfur | D5453 | 7.2 | ppm |   |
| 25-4117 | 12/03/2025 08:00 | Distillate rundown | API gravity | D4052 | 36.0 | API |   |
| 25-4117 | 12/03/2025 08:00 | Distillate rundown | Dist. 90% | D86 | 603 | F |   |
| 25-4117 | 12/03/2025 08:00 | Distillate rundown | Cloud | D5773 | 5 | F |   |
| 25-4118 | 12/03/2025 16:00 | OH gasoline | Dist. end point | D86 | 404 | F |   |
| 25-4119 | 12/03/2025 16:00 | Distillate rundown | Flash | D93A | 141 | F |   |
| 25-4119 | 12/03/2025 16:00 | Distillate rundown | Sulfur | D5453 | 7.2 | ppm |   |
| 25-4120 | 12/04/2025 00:00 | OH gasoline | Dist. end point | D86 | 406 | F |   |
| 25-4121 | 12/04/2025 00:00 | Distillate rundown | Flash | D93A | 141 | F |   |
| 25-4121 | 12/04/2025 00:00 | Distillate rundown | Sulfur | D5453 | 7.4 | ppm |   |
| 25-4122 | 12/04/2025 03:00 | TK-12 feed | Sulfur | D5453 | 7.9 | ppm |   |
| 25-4122 | 12/04/2025 03:00 | TK-12 feed | Gasoline cut | SimDis D2887 | 61.2 | vol % |   |
| 25-4122 | 12/04/2025 03:00 | TK-12 feed | Jet/kero est. | SimDis D2887 | 1.8 | vol % |   |
| 25-4122 | 12/04/2025 03:00 | TK-12 feed | API gravity | D4052 | 57.4 | API |   |

… (1,101 more rows in the original file)

## maintenance\_packet\_2026-02-05.pdf

[Open the file](inputs/maintenance_packet_2026-02-05.pdf) · PDF, 3 KB

```
T-301 maintenance packet, February 5, 2026
Page 1
Maintenance packet - T-301
Compiled by Bryan Morris, maintenance, for the Feb 5 planning meeting
Calibration record CR-26-011
Tag: TT-301, tower top temperature (feeds TIC-301)
Date: January 21, 2026, 0800 to 1000. Tech: contract I&E
Reason: routine, last done August 2025. Reference: dry block, certificate DB-2217
Block, F
As found, F
As left (new element and transmitter), F
250.0
241.9
250.1
300.0
291.8
300.2
325.0
316.8
325.1
350.0
341.7
350.0
375.0
366.7
374.8
Thermocouple sheath was cracked and wet. Element and transmitter replaced. Returned to auto 1000.
Calibration record CR-26-012
Same visit. Tags checked and left as found:
Tag
Service
Largest error found
TT-305
Bottoms temperature
+0.4 F at 450 F
PT-301
OH pressure
-0.1 psi at 15 psig
FT-101
Charge
0.3% of reading
FT-302
Reflux
0.6% of reading
Work order WO-26-058
Equipment: EF-301B fin-fan, overhead condenser
Opened: January 27, 2026. Status: OPEN, waiting on parts
Tripped on high vibration 0455. Outboard motor bearing failed, shaft scored. Fan locked out. EF-301A running at full
speed with louvers open. Replacement motor on order.
Work order WO-26-066
Equipment: E-302 feed/bottoms exchanger
Opened: February 3, 2026. Scheduled February 5 to 7
Tube-side leak test and gasket. Not fouled, cleaning is routine. Unit back to operations Sunday February 8, 1200.
Work order WO-26-064
Equipment: H-301 fuel gas regulator
Opened: February 3, 2026. Status: CLOSED February 4
Heater tripped 0220 on low fuel gas pressure. Regulator diaphragm replaced and tested.
```

## order\_confirmations\_feb13-16.pdf

[Open the file](inputs/order_confirmations_feb13-16.pdf) · PDF, 6 KB

```
--- page 1 of 3 ---
Neuse Fuel Recovery, LLC - sales order confirmations
Page 1
Neuse Fuel Recovery, LLC
4418 Rock Quarry Rd, Raleigh, NC 27610
SALES ORDER CONFIRMATION SO-26-0117
Date: January 28, 2026
Buyer: Triangle Municipal Fuel Cooperative, Raleigh, NC
Attention: Raul Chapman, fuel buyer
Seller contact: Margaret Boyd, scheduling
Item
Detail
Product
Ultra low sulfur No. 2 diesel, S15, undyed, ASTM D975
Quantity
4,800 net bbl, plus or minus 5% at Seller's option
Delivery
FOB Seller's rack, buyer's trucks, Friday February 13, 2026, first truck 0600
Price
Raleigh low rack average on day of lift, less $0.015/gal
Quality
Flash 130 F min (D93). Sulfur 15 ppm max (D5453). Cloud 14 F max. Other properties per
D975
Terms
1. Seller's tank certificate governs quality at loading. Buyer may retain and test samples.
2. Product outside the quality limits may be rejected. Seller then bears the cost of return and of replacement product
bought the same day.
3. Seller will tell Buyer the final quantity by noon on the day before first lift.
4. If Seller delivers less than the low end of the quantity range, Seller pays Buyer the difference between contract
price and Buyer's replacement cost on the barrels below the low end.
5. Barrels may not be carried to a later date without Buyer's written agreement.

--- page 2 of 3 ---
Neuse Fuel Recovery, LLC - sales order confirmations
Page 2
Neuse Fuel Recovery, LLC
4418 Rock Quarry Rd, Raleigh, NC 27610
SALES ORDER CONFIRMATION SO-26-0119
Date: January 29, 2026
Buyer: Wake County Heating Oil Service, Garner, NC
Attention: Dispatch
Seller contact: Margaret Boyd, scheduling
Item
Detail
Product
No. 2 heating oil, dyed, ASTM D396
Quantity
1,500 net bbl, plus or minus 10% at Buyer's option
Delivery
FOB Seller's rack, Monday February 16, 2026, first truck 0700
Price
ULSD Raleigh low rack average less $0.19/gal
Quality
Flash 100 F min. Sulfur 500 ppm max
Terms
1. Dye injected at Seller's rack.
2. Seller's tank certificate governs quality at loading.

--- page 3 of 3 ---
Neuse Fuel Recovery, LLC - sales order confirmations
Page 3
Neuse Fuel Recovery, LLC
4418 Rock Quarry Rd, Raleigh, NC 27610
SALES ORDER CONFIRMATION SO-26-0121
Date: February 2, 2026
Buyer: Crossroads Petroleum Marketers, Cary, NC
Attention: Doris Cunningham, supply
Seller contact: Margaret Boyd, scheduling
Item
Detail
Product
Regular unleaded gasoline, conventional, no ethanol
Quantity
5,400 net bbl minimum, up to 5,700 if available
Delivery
FOB Seller's rack, Saturday February 14, 2026, first truck 0600
Price
Raleigh low rack average, regular E0, less $0.02/gal
Quality
AKI 87.0 min. RVP 13.5 psi max. End point 437 F max. Sulfur 80 ppm max
Terms
1. Seller's tank certificate governs quality at loading.
2. Delivery below the minimum is settled at Buyer's replacement cost.
```

## tanks\_and\_schedule\_wk\_feb09.xlsx

[Open the file](inputs/tanks_and_schedule_wk_feb09.xlsx) · Excel workbook, 7 KB

**Sheet: Tanks**

| Tank status - projected to Mon Feb 9 0600 |   |   |   |   |   |
|---|---|---|---|---|---|
| Gauged Thu Feb 5 0600, unit down so no change expected. M. Boyd |   |   |   |   |   |
| Tank | Service | Pumpable on hand (bbl) | Max pumpable fill (bbl) | Last gauge | Notes |
| TK-11 | Transmix feed | 8050 | 9600 | 27'-4 1/4" | Full tank, mixed Wed |
| TK-12 | Transmix feed | 5600 | 6500 | 25'-1 1/2" | Gasoline-heavy, truck rack and line wash |
| TK-14 | Interface feed | 3100 | 3400 | 21'-9" | Jet interface. Keep separate from 11 and 12 in storage |
| TK-21 | ULSD | 1300 | 7800 | 4'-11 3/4" | Heel. Includes what went in during the Feb 3 trip |
| TK-22 | No. 2 heating oil | 650 | 2850 | 5'-2" | Dye is injected at the rack |
| TK-31 | Regular gasoline (E0) | 900 | 7300 | 3'-10 1/2" |   |
| TK-32 | Premium blendstock | 1000 | 3000 | 8'-0 1/4" | Next premium truck is Wed Feb 18 |
| TK-33 | Gasoline, second tank | 0 | 4600 | - | Empty and clean |
| TK-40 | Slop | 210 | 1000 | 2'-3" |   |
| Pumpable figures are net at 60 F. Unpumpable bottoms are small, figure them as zero. |   |   |   |   |   |
| A tank that is being settled, tested or loaded out does not take rundown. |   |   |   |   |   |

**Sheet: Week of Feb 9**

| Commitments and receipts - week of Mon Feb 9 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Rev 2, Thu Feb 5. M. Boyd ext 114 |   |   |   |   |   |   |
| When | What | Product | Bbl | Tank | Ref | Notes |
| Mon Feb 9 0600 | Feed-in | - |   | - |   | Crew circulating hot Sunday night. First feed choice is per operating orders |
| Fri Feb 13 0600 | First truck, loading through about 1800 | ULSD | 4800 | TK-21 | SO-26-0117 | Certificate has to be in hand before first truck |
| Sat Feb 14 0600 | First truck, loading through about 1800 | Regular E0 | 5400 | TK-31 | SO-26-0121 | Certificate before first truck |
| Sat Feb 14 1800 | RECEIPT, trucks through Sunday | Jet interface | 2900 | TK-14 | PO-26-0038 | TK-14 has to be empty |
| Mon Feb 16 0600 | End of this schedule | - |   | - |   | Unit keeps running into next week |
| Mon Feb 16 0700 | First truck | No. 2 heating oil | 1500 | TK-22 | SO-26-0119 |   |
| No other lifts this week. ULSD and gasoline made after the Friday/Saturday lifts goes to inventory. |   |   |   |   |   |   |
