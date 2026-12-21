# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## cmms\_min\_max\_upload\_template.xlsx

[Open the file](inputs/cmms_min_max_upload_template.xlsx) · Excel workbook, 6 KB

**Sheet: UPLOAD**

| STOCK\_NO | STOCK\_TYPE | MIN | MAX | ORDER\_MULT | LEAD\_DAYS | COUNT\_CODE | REMARK |
|---|---|---|---|---|---|---|---|

**Sheet: FIELDS**

| FIELD | RULE |
|---|---|
| STOCK\_NO | Every stock number in the item master, once. The load rejects the file if any are missing or repeated. |
| STOCK\_TYPE | S = stocked to min/max.  I = insurance, held at MAX, reordered by hand when used, MIN 0.  P = bought to the PM forecast only, MIN 0 MAX 0.  N = not stocked, bought when asked for, MIN 0 MAX 0.  D = discontinued, MIN 0 MAX 0; any on-hand issues down to zero or is written off. |
| MIN, MAX | Whole numbers in the unit of issue. Each weekday at 05:00 the system adds on hand and on order. At or below MIN it raises a PO line up to MAX, rounded up to ORDER\_MULT. Types I, P, N and D are skipped. |
|   | Parts on the PM forecast are requisitioned separately by the planner, for every type, and are not netted against MIN/MAX. |
| LEAD\_DAYS | Calendar days, order to dock. The value there now was keyed when the item was set up. Blank defaults to 14. |
| COUNT\_CODE | A, B or C. Frequency for each code is set in System &gt; Counts. |
| REMARK | Free text, 60 characters. Prints on the bin label and pick screen. |

## equipment\_register\_and\_where\_used.xlsx

[Open the file](inputs/equipment_register_and_where_used.xlsx) · Excel workbook, 28 KB

**Sheet: EQUIPMENT**

| EQUIP\_ID | DESCRIPTION | CLASS | CONFIGURATION / NOTES | IN\_SERVICE | RETIRED | STATUS |
|---|---|---|---|---|---|---|
| CUT1 | Float cutting line 1, large format, Kessmark KM-60 | A | Single. Feeds both tempering furnaces | 2016-03-07 |   | Active |
| CUT2 | Float cutting line 2, Kessmark KM-40 | B | Single. Small lites; CUT1 can take the work on overtime | 2011-08-22 |   | Active |
| SEM1 | Edge seamer 1 | B | Single | 2014-05-12 |   | Active |
| SEM2 | Edge seamer 2 | B | Single | 2014-05-12 |   | Active |
| SEM3 | Edge seamer 3 (remakes) | C | Single | 2009-10-05 |   | Active |
| EDG4 | CNC edger, Bovone | C | Sold to dealer, removed from site | 2008-04-14 | 2024-05-17 | Retired |
| WSH1 | Washer, furnace 1 infeed | A | Single. No bypass to TMP1 | 2015-06-01 |   | Active |
| WSH2 | Washer, furnace 2 infeed | A | Single. No bypass to TMP2 | 2018-02-19 |   | Active |
| WSH3 | Washer, IGL1 infeed | B | Single | 2012-09-10 |   | Active |
| WSH4 | Washer, IGL3 infeed | B | Single | 2019-04-15 |   | Active |
| TMP1 | Tempering furnace 1, Hallgren HT-2800 | A | Single | 2015-06-01 |   | Active |
| TMP2 | Tempering furnace 2, Hallgren HT-2800 | A | Single | 2018-02-19 |   | Active |
| QBL1 | Quench blower, furnace 1, 200 HP | A | Single. TMP1 cannot run without it | 2015-06-01 |   | Active |
| QBL2 | Quench blower, furnace 2, 200 HP | A | Single. TMP2 cannot run without it | 2018-02-19 |   | Active |
| IGL1 | IG line 1, Vetrix VX-2 | B | Single | 2012-09-10 |   | Active |
| IGL2 | IG line 2, Vetrix VX-1 | B | Line scrapped, floor cleared for IGL5 | 2006-11-06 | 2025-11-14 | Retired |
| IGL3 | IG line 3, Vetrix VX-3 | A | Single. Only line for triple-pane | 2019-04-15 |   | Active |
| IGL4 | IG line 4, Vetrix VX-4 | A | Single. Only line for oversize units | 2024-09-03 |   | Active |
| IGL5 | IG line 5, Vetrix VX-4 | A | Same model and options as IGL4. Three-shift start | 2026-04-13 |   | Installing |
| SPB1 | Spacer bender 1 | B | Single | 2017-01-09 |   | Active |
| SPB2 | Spacer bender 2 | B | Single | 2019-04-15 |   | Active |
| DSF1 | Desiccant filler | B | Single | 2017-01-09 |   | Active |
| ARG1 | Argon bulk and distribution | B | Single | 2012-09-10 |   | Active |
| CNV1 | Harp rack conveyor | B | Single | 2015-06-01 |   | Active |
| CMP1 | Air compressor 1, 150 HP | A | Lead/lag with CMP2. Either unit carries full plant load | 2017-10-02 |   | Active |
| CMP2 | Air compressor 2, 150 HP | A | Lead/lag with CMP1. Either unit carries full plant load | 2017-10-02 |   | Active |
| PWP-A | Process water pump A, 60 HP | A | Duty/standby with PWP-B, auto changeover | 2015-06-01 |   | Active |
| PWP-B | Process water pump B, 60 HP | A | Duty/standby with PWP-A, auto changeover | 2015-06-01 |   | Active |
| RO1 | Reverse osmosis skid | A | Single. 6 h treated water in tank | 2018-02-19 |   | Active |
| DCL1 | Dust collector, seaming | C | Single | 2014-05-12 |   | Active |
| MAU1 | Make-up air unit 1 | C | One of three | 2010-11-01 |   | Active |
| MAU2 | Make-up air unit 2 | C | One of three | 2010-11-01 |   | Active |
| MAU3 | Make-up air unit 3 | C | One of three | 2010-11-01 |   | Active |
| CRN1 | Bridge crane 1, 2 ton | B | Single | 2009-03-02 |   | Active |
| CRN2 | Bridge crane 2, 2 ton | B | Single | 2009-03-02 |   | Active |
| CRN3 | Bridge crane 3, 2 ton | B | Single | 2015-06-01 |   | Active |
| VLF1 | Vacuum lifter 1 | C | One of six, interchangeable | 2016-01-11 |   | Active |
| VLF2 | Vacuum lifter 2 | C | One of six, interchangeable | 2016-01-11 |   | Active |
| VLF3 | Vacuum lifter 3 | C | One of six, interchangeable | 2016-01-11 |   | Active |
| VLF4 | Vacuum lifter 4 | C | One of six, interchangeable | 2016-01-11 |   | Active |
| VLF5 | Vacuum lifter 5 | C | One of six, interchangeable | 2016-01-11 |   | Active |
| VLF6 | Vacuum lifter 6 | C | One of six, interchangeable | 2016-01-11 |   | Active |
| DOCK | Dock equipment, 8 doors | C | Eight doors | 2009-03-02 |   | Active |
| BLDG | Building and general use | C |   | 2009-03-02 |   | Active |

**Sheet: WHERE\_USED**

| EQUIP\_ID | STOCK\_NO | DESCRIPTION | QTY\_INSTALLED | EFFECT |
|---|---|---|---|---|
| CUT1 | 110021 | BRG BALL 6204-2RS1 20X47X14 | 18 | S |
| CUT1 | 110033 | BRG BALL 6306-2RS1 30X72X19 | 4 | S |
| CUT1 | 110105 | LINEAR BRG BLOCK SZ 25 CARRIAGE | 8 | S |
| CUT1 | 120021 | BELT TIMING HTD 1120-8M-50 | 2 | S |
| CUT1 | 130028 | SERVO MOTOR BRIDGE X-AXIS 7.5KW | 1 | S |
| CUT1 | 130029 | SERVO MOTOR HEAD Y-AXIS 1.5KW | 1 | S |
| CUT1 | 140039 | SERVO DRIVE CUTTING BRIDGE 20A | 2 | S |
| CUT1 | 140048 | SAFETY RELAY DUAL CH 24VDC | 2 | S |
| CUT1 | 140054 | ETHERNET SWITCH 8 PORT DIN | 1 | S |
| CUT1 | 150011 | RELAY 4PDT 24VDC 700-HC24Z24 | 12 | S |
| CUT1 | 150024 | CIRCUIT BREAKER 1P 10A DIN | 6 | S |
| CUT1 | 150027 | PUSHBUTTON E-STOP 40MM RED TWIST | 6 | S |
| CUT1 | 150036 | STACK LIGHT 3 COLOR 24VDC | 1 | N |
| CUT1 | 160058 | FUSE TD CLASS J 30 AMP | 9 | S |
| CUT1 | 170006 | PROX M18 PNP NO 5MM | 6 | S |
| CUT1 | 170019 | ENCODER ABS BRIDGE | 2 | S |
| CUT1 | 180006 | CYL RND 25X100 CDM2B25-100Z | 6 | S |
| CUT1 | 180020 | FRL AW30-N03BDG | 1 | S |
| CUT1 | 180021 | FILTER ELEMENT AF30P-060S | 1 | R |
| CUT1 | 180030 | SUCTION CUP 80MM LOAD ROBOT | 24 | S |
| CUT1 | 180033 | VACUUM GENERATOR VENTURI | 3 | S |
| CUT1 | 180036 | VACUUM PUMP ROTARY VANE 10HP | 1 | S |
| CUT1 | 180037 | VANE SET VT 4.40 | 1 | R |
| CUT1 | 230003 | CUTTING WHEEL 134DEG CARBIDE | 2 | S |
| CUT1 | 230004 | CUTTING WHEEL 145DEG CARBIDE THICK | 2 | S |
| CUT1 | 230007 | CUTTING HEAD ASSY | 1 | S |
| CUT1 | 230010 | CUTTING OIL EVAPORATIVE 5GAL | 2 | R |
| CUT1 | 230013 | BREAKOUT BAR AIR BLADDER | 8 | S |
| CUT1 | 230016 | TABLE FELT BLACK 72IN PER YD | 12 | R |
| CUT1 | 230019 | GANTRY BELT STEEL CORD AT10 32MM | 2 | S |
| CUT1 | 230022 | LOW-E EDGE DELETE GRINDING WHEEL 150MM | 1 | R |
| CUT1 | 230025 | SPINDLE EDGE DELETE | 1 | R |
| CUT2 | 110021 | BRG BALL 6204-2RS1 20X47X14 | 18 | S |
| CUT2 | 110033 | BRG BALL 6306-2RS1 30X72X19 | 4 | S |
| CUT2 | 110105 | LINEAR BRG BLOCK SZ 25 CARRIAGE | 8 | S |
| CUT2 | 130029 | SERVO MOTOR HEAD Y-AXIS 1.5KW | 1 | S |
| CUT2 | 140048 | SAFETY RELAY DUAL CH 24VDC | 2 | S |
| CUT2 | 150027 | PUSHBUTTON E-STOP 40MM RED TWIST | 6 | S |
| CUT2 | 180006 | CYL RND 25X100 CDM2B25-100Z | 6 | S |
| CUT2 | 180014 | VALVE SOL 5/2 120VAC SY5120-3DZ-01 | 4 | S |
| CUT2 | 180020 | FRL AW30-N03BDG | 1 | S |
| CUT2 | 180021 | FILTER ELEMENT AF30P-060S | 1 | R |
| CUT2 | 180030 | SUCTION CUP 80MM LOAD ROBOT | 24 | S |
| CUT2 | 180033 | VACUUM GENERATOR VENTURI | 3 | S |
| CUT2 | 180036 | VACUUM PUMP ROTARY VANE 10HP | 1 | S |
| CUT2 | 180037 | VANE SET VT 4.40 | 1 | R |
| CUT2 | 230003 | CUTTING WHEEL 134DEG CARBIDE | 2 | S |
| CUT2 | 230007 | CUTTING HEAD ASSY | 1 | S |
| CUT2 | 230010 | CUTTING OIL EVAPORATIVE 5GAL | 1 | R |
| CUT2 | 230013 | BREAKOUT BAR AIR BLADDER | 8 | S |
| CUT2 | 230016 | TABLE FELT BLACK 72IN PER YD | 12 | R |
| CUT2 | 230019 | GANTRY BELT STEEL CORD AT10 32MM | 2 | S |
| SEM1 | 110089 | FLANGE UNIT 2 BOLT UCFL205-16 1IN | 4 | S |
| SEM1 | 110163 | BALL BEARING DBL CONTACT SEAL 6205DDU | 6 | S |
| SEM1 | 120008 | V-BELT A42 | 1 | S |
| SEM1 | 130004 | MOTOR 1HP 1750RPM 143TC TEFC | 2 | S |
| SEM1 | 230028 | DIAMOND BELT EDGE SEAMER 120 GRIT 4X106 | 4 | S |
| SEM2 | 110089 | FLANGE UNIT 2 BOLT UCFL205-16 1IN | 4 | S |
| SEM2 | 110163 | BALL BEARING DBL CONTACT SEAL 6205DDU | 6 | S |

… (539 more rows in the original file)

**Sheet: CODES**

| EFFECT | If the part fails on that machine |
|---|---|
| S | Machine stops |
| R | Machine runs slower or with reduced quality until fixed |
| N | No effect on output |
| CLASS | See storeroom service goals, 14 Jan 2026 |
| IGL5 where-used will be loaded at handover from Vetrix. |   |
| WHERE\_USED last audited with Vetrix and Hallgren manuals, March 2022. Additions since then are by request. |   |

## item\_master\_2026-01-31.xlsx

[Open the file](inputs/item_master_2026-01-31.xlsx) · Excel workbook, 31 KB

**Sheet: ITEM\_MASTER**

| STOCK\_NO | DESCRIPTION | MFR | MFR\_PART\_NO | UOM | BIN | VENDOR | UNIT\_COST | ON\_HAND | ON\_ORDER | MIN | MAX | ORDER\_MULT | LEAD\_DAYS | LAST\_ISSUED | CREATED |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 110012 | BRG BALL 6205-2RS1 25X52X15 SEALED | SKF | 6205-2RS1 | EA | 11-05-A6 | NORLINE | 11.4 | 12 | 0 | 6 | 18 | 1 | 14 | 2025-12-12 | 2015-06-29 |
| 110018 | BRG BALL 6203-2RS1 17X40X12 | SKF | 6203-2RS1 | EA | 11-12-B6 | NORLINE | 7.2 | 3 | 0 | 2 | 6 | 1 | 14 | 2025-11-15 | 2019-06-10 |
| 110021 | BRG BALL 6204-2RS1 20X47X14 | SKF | 6204-2RS1 | EA | 11-10-B2 | NORLINE | 8.3 | 6 | 0 | 2 | 9 | 1 | 3 | 2026-01-02 | 2012-01-30 |
| 110026 | BRG BALL 6206-2RS1 30X62X16 | SKF | 6206-2RS1 | EA | 11-10-A6 | NORLINE | 14.9 | 7 | 0 | 3 | 13 | 1 | 3 | 2026-01-19 | 2015-07-10 |
| 110033 | BRG BALL 6306-2RS1 30X72X19 | SKF | 6306-2RS1 | EA | 11-02-E1 | NORLINE | 21.7 | 1 | 1 | 1 | 2 | 1 | 14 | 2026-01-26 | 2012-01-30 |
| 110034 | BRG BALL 6306-2RS1/C3 30X72X19 | SKF | 6306-2RS1/C3 | EA | 11-18-E4 | NORLINE | 22.9 | 2 | 0 | 1 | 2 | 1 | 14 | 2025-08-11 | 2017-02-06 |
| 110040 | BRG BALL 6308-2Z/C3 40X90X23 | SKF | 6308-2Z/C3 | EA | 11-14-D5 | NORLINE | 34.5 | 2 | 0 | 1 | 2 | 1 | 14 | 2026-01-05 | 2015-06-24 |
| 110044 | BRG BALL 6313/C3 OPEN 65X140X33 | SKF | 6313/C3 | EA | 11-08-D4 | NORLINE | 88 | 3 | 0 | 1 | 2 | 1 | 14 | 2025-05-01 | 2012-01-18 |
| 110047 | BEARING, BALL, 6205LLU | NTN | 6205LLU | EA | 11-16-A3 | NORLINE | 9.85 | 6 | 0 | 2 | 6 | 1 | 3 | 2025-12-28 | 2012-09-10 |
| 110055 | BRG BALL 6205-2Z 25X52X15 SHIELDED | SKF | 6205-2Z | EA | 11-11-D4 | NORLINE | 9.1 | 4 | 0 | 2 | 4 | 1 | 14 | 2024-09-24 | 2012-01-09 |
| 110061 | BRG SPHER RLR 22210 E | SKF | 22210 E | EA | 11-18-C2 | NORLINE | 96.5 | 4 | 0 | 2 | 4 | 1 | 14 | 2024-07-01 | 2014-05-27 |
| 110066 | BRG SPHER RLR 22222 EK/C3 QUENCH FAN | SKF | 22222 EK/C3 | EA | 11-05-B2 | NORLINE | 512 | 5 | 0 | 2 | 4 | 1 | 14 | 2025-06-05 | 2015-07-20 |
| 110071 | ADAPTER SLEEVE H 322 | SKF | H 322 | EA | 11-07-C3 | NORLINE | 94 | 3 | 0 | 2 | 4 | 1 | 21 | 2025-05-20 | 2015-07-13 |
| 110080 | PILLOW BLOCK UCP205-16 1IN | NTN | UCP205-16 | EA | 11-09-B3 | NORLINE | 38.4 | 3 | 0 | 1 | 3 | 1 | 14 | 2025-09-29 | 2012-09-14 |
| 110083 | PILLOW BLOCK UCP205 25MM | NTN | UCP205 | EA | 11-08-C1 | NORLINE | 36.9 | 2 | 0 | 1 | 2 | 1 | 14 | 2024-03-12 | 2019-04-29 |
| 110088 | FLANGE UNIT 4 BOLT UCF205-16 1IN | NTN | UCF205-16 | EA | 11-16-B5 | NORLINE | 39.8 | 2 | 0 | 1 | 2 | 1 | 14 | 2024-09-26 | 2015-07-03 |
| 110089 | FLANGE UNIT 2 BOLT UCFL205-16 1IN | NTN | UCFL205-16 | EA | 11-10-A1 | NORLINE | 35.2 | 2 | 0 | 1 | 2 | 1 | 14 | 2025-10-08 | 2014-07-07 |
| 110092 | PILLOW BLOCK UCP208-24 1-1/2IN | NTN | UCP208-24 | EA | 11-08-A2 | NORLINE | 56 | 2 | 0 | 1 | 2 | 1 | 14 | 2025-10-31 | 2014-06-16 |
| 110101 | CAM FOLLOWER CF-1-1/2-SB | MCGILL | CF 1 1/2 SB | EA | 11-11-B4 | NORLINE | 62.3 | 5 | 0 | 2 | 5 | 1 | 14 | 2025-10-09 | 2012-01-19 |
| 110105 | LINEAR BRG BLOCK SZ 25 CARRIAGE | THK | HSR25A1SS | EA | 11-16-D2 | NORLINE | 118 | 3 | 0 | 2 | 4 | 1 | 14 | 2025-09-09 | 2012-02-16 |
| 110107 | LINEAR BRG BLOCK SZ 35 CARRIAGE VX-4 HEAD | THK | HSR35A1SS | EA | 11-07-B3 | NORLINE | 204 | 2 | 0 | 1 | 2 | 1 | 14 | 2025-09-12 | 2024-09-30 |
| 110118 | BRG 6308ZZC3 MOTOR DE | NSK | 6308ZZC3 | EA | 11-06-C5 | NORLINE | 31.2 | 2 | 0 | 1 | 2 | 1 | 5 | 2025-03-20 | 2015-07-17 |
| 110163 | BALL BEARING DBL CONTACT SEAL 6205DDU | NSK | 6205DDU | EA | 11-05-D5 | NORLINE | 10.6 | 5 | 0 | 3 | 7 | 1 | 14 | 2026-01-28 | 2012-02-03 |
| 110191 | BRG UNIT P/BLOCK CAST IRON 1" BORE SET SCREW UCP205-16 | FYH | UCP205-16 | EA | 11-04-C4 | NORLINE | 33.75 | 6 | 0 | 2 | 5 | 1 | 14 | 2025-04-19 | 2015-06-03 |
| 120005 | V-BELT B68 HI-POWER II | GATES | B68 | EA | 12-03-B5 | NORLINE | 16.8 | 6 | 0 | 3 | 6 | 1 | 14 | 2025-06-20 | 2015-06-23 |
| 120008 | V-BELT A42 | GATES | A42 | EA | 12-06-B2 | NORLINE | 9.2 | 4 | 0 | 1 | 3 | 1 | 14 | 2025-08-21 | 2012-02-09 |
| 120011 | V-BELT 5VX900 | GATES | 5VX900 | EA | 12-12-A1 | NORLINE | 38.6 | 8 | 0 | 4 | 8 | 1 | 14 | 2025-10-14 | 2014-06-02 |
| 120014 | V-BELT 8V2500 SUPER HC | GATES | 8V2500 | EA | 12-10-D5 | NORLINE | 214 | 9 | 0 | 4 | 8 | 1 | 14 | 2025-08-18 | 2015-06-22 |
| 120017 | V-BELT 5V1250 SUPER HC | GATES | 5V1250 | EA | 12-15-D3 | NORLINE | 58.3 | 4 | 0 | 3 | 6 | 1 | 14 | 2025-02-26 | 2015-06-04 |
| 120020 | BELT TIMING HTD 1120-8M-30 | GATES | 1120-8M-30 | EA | 12-17-E4 | NORLINE | 47.2 | 2 | 0 | 1 | 3 | 1 | 14 | 2025-12-22 | 2017-01-19 |
| 120021 | BELT TIMING HTD 1120-8M-50 | GATES | 1120-8M-50 | EA | 12-11-D1 | NORLINE | 71.8 | 3 | 0 | 1 | 2 | 1 | 14 | 2025-05-13 | 2016-04-22 |
| 120024 | BELT TIMING HTD 1440-8M-30 SQUARING ARM | GATES | 1440-8M-30 | EA | 12-10-B3 | NORLINE | 58.9 | 2 | 0 | 1 | 2 | 1 | 6 | 2025-02-06 | 2024-10-15 |
| 120027 | BELT TIMING HTD 800-8M-20 | GATES | 800-8M-20 | EA | 12-04-D5 | NORLINE | 29.4 | 2 | 0 | 1 | 2 | 1 | 14 | 2025-11-24 | 2017-03-03 |
| 120031 | CONV BELT IGL1 INFEED ENDLESS PU 3300X60 | VETRIX | VX2-60133 | EA | 12-16-B3 | VETRIX | 186 | 4 | 0 | 2 | 4 | 1 | 42 | 2024-03-04 | 2012-10-22 |
| 120032 | CONV BELT IGL2 INFEED ENDLESS PU 2900X60 | VETRIX | VX1-60129 | EA | 12-10-E6 | VETRIX | 174 | 14 | 0 | 7 | 14 | 1 | 63 | 2024-12-27 | 2012-02-24 |
| 120033 | CONV BELT PRESS OUTFEED PU 4100X80 VX-3 | VETRIX | VX3-60141 | EA | 12-12-B1 | VETRIX | 232 | 6 | 0 | 2 | 4 | 1 | 42 | 2025-09-29 | 2019-04-16 |
| 120034 | CONV BELT PRESS OUTFEED PU 4100X80 VX-4 | VETRIX | VX4-60141 | EA | 12-09-C1 | VETRIX | 248 | 2 | 0 | 1 | 2 | 1 | 42 | 2025-07-03 | 2024-10-07 |
| 120040 | ROLLER CHAIN RS60 RIVETED 10FT | TSUBAKI | RS60-1RB | EA | 12-09-A5 | NORLINE | 58.4 | 2 | 0 | 1 | 2 | 1 | 14 | 2026-01-20 | 2015-06-08 |
| 120043 | ROLLER CHAIN RS60-2 DOUBLE STRAND 10FT | TSUBAKI | RS60-2RB | EA | 12-07-C4 | NORLINE | 121 | 2 | 0 | 1 | 2 | 1 | 14 | 2024-06-08 | 2018-03-26 |
| 120046 | CHAIN LINK CONNECTING #60 | TSUBAKI | 60-1CL | EA | 12-10-D4 | NORLINE | 2.1 | 15 | 0 | 2 | 20 | 10 | 3 | 2026-01-03 | 2015-07-31 |
| 120050 | CHAIN #40 RIVETED 10FT | TSUBAKI | RS40-1RB | EA | 12-05-E1 | NORLINE | 31.6 | 2 | 0 | 1 | 2 | 1 | 14 | 2025-03-08 | 2012-11-01 |
| 120055 | SPROCKET 60B18 1-1/4 BORE | MARTIN | 60BS18 1 1/4 | EA | 12-04-B5 | NORLINE | 34.7 | 2 | 0 | 1 | 2 | 1 | 5 | 2023-06-23 | 2015-07-27 |
| 120058 | SPROCKET 40B20 1IN BORE | MARTIN | 40BS20 1 | EA | 12-05-A5 | NORLINE | 21.8 | 2 | 0 | 1 | 2 | 1 | 5 |   | 2012-09-25 |
| 120061 | COUPLING INSERT L-100 NBR | LOVEJOY | L100 NBR | EA | 12-18-B6 | NORLINE | 11.9 | 2 | 0 | 1 | 3 | 1 | 3 | 2025-08-11 | 2015-07-06 |
| 120064 | BUSHING QD SK 2-1/8 | MARTIN | SK 2 1/8 | EA | 12-14-C3 | NORLINE | 48.2 | 4 | 0 | 2 | 4 | 1 | 5 |   | 2014-07-03 |
| 120068 | ROUND BELT 1/4 PU GREEN TEXTURED PER FT | EAGLE |   | FT | 12-17-C4 | NORLINE | 1.85 | 91 | 0 | 12 | 100 | 50 | 14 | 2025-03-10 | 2012-10-08 |
| 120077 | BELT, V, CLASSICAL, 5/8 X 71 OC | BROWNING | B68 | EA | 12-12-D1 | NORLINE | 15.1 | 6 | 0 | 3 | 6 | 1 | 14 | 2024-09-02 | 2012-01-23 |
| 120086 | CHAIN #60-1R ANSI SGL STRAND 10 FT BOX | DIAMOND | 60 RIV | EA | 12-01-A4 | NORLINE | 49.9 | 2 | 0 | 1 | 4 | 1 | 3 | 2025-12-04 | 2012-01-19 |
| 130004 | MOTOR 1HP 1750RPM 143TC TEFC | BALDOR | VM3546T | EA | 13-12-D5 | VALLEY MR | 438 | 2 | 0 | 1 | 2 | 1 | 14 | 2023-12-26 | 2014-06-24 |
| 130007 | MOTOR 5HP 1750RPM 184T TEFC | BALDOR | EM3615T | EA | 13-02-D3 | VALLEY MR | 712 | 2 | 0 | 1 | 2 | 1 | 10 | 2025-05-30 | 2015-07-30 |
| 130010 | MOTOR 10HP 1760RPM 215T TEFC | BALDOR | EM3774T | EA | 13-01-E6 | VALLEY MR | 1188 | 3 | 0 | 2 | 3 | 1 | 14 | 2025-05-09 | 2014-05-19 |
| 130013 | MOTOR 60HP 1780RPM 364T TEFC PROCESS WATER | BALDOR | EM4314T | EA | FLOOR-1 | VALLEY MR | 6240 | 2 | 0 | 1 | 2 | 1 | 14 | 2024-11-16 | 2015-06-09 |
| 130016 | MOTOR 200HP 1785RPM 447T QUENCH BLOWER | BALDOR | EM4407T | EA | FLOOR-2 | VALLEY MR | 19850 | 1 | 0 | 1 | 1 | 1 | 168 |   | 2018-10-22 |
| 130019 | GEARMOTOR R37 DT71D4 0.5HP 45.2:1 | SEW | R37DT71D4 | EA | 13-18-E2 | NORLINE | 1285 | 2 | 1 | 2 | 3 | 1 | 14 | 2026-01-22 | 2012-11-07 |
| 130022 | GEARMOTOR R47 DRE80M4 1HP 28.8:1 ROLLER BED VX-4 | VETRIX | VX4-44160 | EA | 13-10-C6 | VETRIX | 2310 | 2 | 0 | 1 | 2 | 1 | 42 | 2025-01-06 | 2024-10-02 |
| 130025 | GEARBOX MAIN DRIVE OSC. CERAMIC ROLL BED | HALLGREN | HT-71020 | EA | FLOOR-6 | HALLGREN | 11420 | 1 | 0 | 1 | 1 | 1 | 154 |   | 2015-07-30 |
| 130028 | SERVO MOTOR BRIDGE X-AXIS 7.5KW | KESSMARK | KM-30044 | EA | FLOOR-6 | KESSMARK | 7930 | 1 | 0 | 1 | 1 | 1 | 133 |   | 2016-04-25 |
| 130029 | SERVO MOTOR HEAD Y-AXIS 1.5KW | KESSMARK | KM-30061 | EA | 13-04-B3 | KESSMARK | 3460 | 4 | 0 | 2 | 4 | 1 | 30 | 2024-05-23 | 2012-02-06 |
| 130031 | SERVO MOTOR IGL2 PRESS 3KW | VETRIX | VX1-30112 | EA | 13-05-E2 | VETRIX | 4980 | 2 | 0 | 1 | 2 | 1 | 90 | 2025-11-04 | 2012-02-13 |

… (212 more rows in the original file)

## norline\_supply\_agreement\_extract.pdf

[Open the file](inputs/norline_supply_agreement_extract.pdf) · PDF, 3 KB

```
Norline Industrial Supply, Fargo ND   Agreement SVG-2024-117   Sections 6 to 9
Page 1
Supply Agreement SVG-2024-117
Norline Industrial Supply ("Seller") and Sheyenne Valley Glass, Inc., Fargo plant ("Buyer"). Term 1 July 2024 to 30
June 2027. Extract: sections 6 to 9.
6. Delivery
6.1 Items held at the Fargo branch are delivered on the weekday route. Items drawn from the manufacturer are
delivered on the lead time quoted at order.
6.2 Orders marked RUSH are filled from any branch or by courier. A 12% premium applies. RUSH delivery is not
offered on drives above 10 HP, motors or processors.
7. Cancellation
7.1 Buyer may cancel any catalog item at no charge before it ships. Configured or cut items cannot be cancelled
once acknowledged.
8. Returns
8.1 Seller will accept unused catalog items for credit within twelve months of the date Buyer received them. Seller
must issue a return number first.
8.2 Items must be in the original packaging. Electronic items must have the factory seal unbroken.
8.3 A restocking charge of 15% of the price paid applies.
8.4 Return lines under $100 are not accepted. Belts, abrasives, hose, seals, rubber goods, lubricants, adhesives
and cut lengths are not returnable.
8.5 Credit is issued within 30 days of receipt at the Fargo branch.
9. Stocking support
9.1 Seller keeps at the Fargo branch any catalog item that Buyer has ordered three or more times in the past
twelve months, up to one month of Buyer's usage.
9.2 Seller will place bins at Buyer's site on consignment for fasteners, fittings and tubing on request. Other items
are by separate agreement.
9.3 Seller makes no statement on fitness of substitute items. Selection is the responsibility of Buyer.
```

## pm\_parts\_forecast\_2026.xlsx

[Open the file](inputs/pm_parts_forecast_2026.xlsx) · Excel workbook, 12 KB

**Sheet: PM\_2026**

| DUE | EQUIP\_ID | PM | STOCK\_NO | DESCRIPTION | QTY |
|---|---|---|---|---|---|
| 2026-02-10 | IGL2 | Semi-annual | 180021 | FILTER ELEMENT AF30P-060S | 2 |
| 2026-02-10 | IGL2 | Semi-annual | 240003 | SEAL KIT SECONDARY SEALANT DRUM PUMP | 2 |
| 2026-02-11 | CNV1 | Monthly | 310003 | GREASE EP2 LITHIUM 14OZ CART | 6 |
| 2026-02-13 | CMP1 | Quarterly | 320006 | OIL FILTER COMPRESSOR | 2 |
| 2026-02-13 | CMP1 | Quarterly | 320007 | AIR FILTER COMPRESSOR | 1 |
| 2026-02-13 | QBL2 | Quarterly | 310004 | GREASE HIGH TEMP POLYUREA 14OZ ELEC MOTOR | 3 |
| 2026-02-13 | RO1 | Monthly | 220027 | RO PREFILTER 5 MIC 20IN | 12 |
| 2026-02-13 | TMP2 | Quarterly | 310007 | GREASE KLUBER FURNACE BRG 400G | 2 |
| 2026-02-13 | WSH1 | Quarterly | 180040 | AIR KNIFE BLOWER FILTER 12X24 | 2 |
| 2026-02-13 | WSH1 | Monthly | 310003 | GREASE EP2 LITHIUM 14OZ CART | 4 |
| 2026-02-16 | CUT1 | Monthly | 230010 | CUTTING OIL EVAPORATIVE 5GAL | 2 |
| 2026-02-16 | MAU1 | Quarterly | 310016 | AIR FILTER PANEL 24X24X2 MERV 8 | 24 |
| 2026-02-16 | PWP-A | Quarterly | 310004 | GREASE HIGH TEMP POLYUREA 14OZ ELEC MOTOR | 1 |
| 2026-02-16 | WSH2 | Monthly | 310003 | GREASE EP2 LITHIUM 14OZ CART | 4 |
| 2026-02-16 | WSH4 | Quarterly | 180040 | AIR KNIFE BLOWER FILTER 12X24 | 1 |
| 2026-02-17 | CUT2 | Monthly | 230010 | CUTTING OIL EVAPORATIVE 5GAL | 1 |
| 2026-02-18 | DCL1 | Monthly | 310003 | GREASE EP2 LITHIUM 14OZ CART | 2 |
| 2026-03-09 | CMP1 | Annual | 320010 | SEPARATOR ELEMENT COMPRESSOR | 1 |
| 2026-03-09 | CMP1 | Annual | 320013 | COMPRESSOR FLUID 5GAL | 3 |
| 2026-03-09 | CRN1 | Annual | 310010 | GEAR OIL ISO 220 SYN 5GAL | 1 |
| 2026-03-09 | CRN2 | Annual | 310010 | GEAR OIL ISO 220 SYN 5GAL | 1 |
| 2026-03-09 | CRN3 | Annual | 310010 | GEAR OIL ISO 220 SYN 5GAL | 1 |
| 2026-03-09 | CUT1 | Annual | 180037 | VANE SET VT 4.40 | 1 |
| 2026-03-09 | CUT2 | Annual | 180037 | VANE SET VT 4.40 | 1 |
| 2026-03-09 | WSH1 | Annual | 220004 | BRUSH CYLINDRICAL WASHER 3300MM LOW-E SOFT | 4 |
| 2026-03-11 | CNV1 | Monthly | 310003 | GREASE EP2 LITHIUM 14OZ CART | 6 |
| 2026-03-11 | IGL3 | Semi-annual | 180021 | FILTER ELEMENT AF30P-060S | 2 |
| 2026-03-11 | IGL3 | Semi-annual | 240003 | SEAL KIT SECONDARY SEALANT DRUM PUMP | 2 |
| 2026-03-13 | RO1 | Monthly | 220027 | RO PREFILTER 5 MIC 20IN | 12 |
| 2026-03-13 | WSH1 | Monthly | 310003 | GREASE EP2 LITHIUM 14OZ CART | 4 |
| 2026-03-16 | CMP2 | Quarterly | 320006 | OIL FILTER COMPRESSOR | 2 |
| 2026-03-16 | CMP2 | Quarterly | 320007 | AIR FILTER COMPRESSOR | 1 |
| 2026-03-16 | CUT1 | Monthly | 230010 | CUTTING OIL EVAPORATIVE 5GAL | 2 |
| 2026-03-16 | WSH2 | Quarterly | 180040 | AIR KNIFE BLOWER FILTER 12X24 | 2 |
| 2026-03-16 | WSH2 | Monthly | 310003 | GREASE EP2 LITHIUM 14OZ CART | 4 |
| 2026-03-17 | CUT2 | Monthly | 230010 | CUTTING OIL EVAPORATIVE 5GAL | 1 |
| 2026-03-17 | MAU2 | Quarterly | 310016 | AIR FILTER PANEL 24X24X2 MERV 8 | 24 |
| 2026-03-17 | PWP-B | Quarterly | 310004 | GREASE HIGH TEMP POLYUREA 14OZ ELEC MOTOR | 1 |
| 2026-03-18 | DCL1 | Monthly | 310003 | GREASE EP2 LITHIUM 14OZ CART | 2 |
| 2026-04-13 | BLDG | Quarterly | 310016 | AIR FILTER PANEL 24X24X2 MERV 8 | 24 |
| 2026-04-13 | CNV1 | Monthly | 310003 | GREASE EP2 LITHIUM 14OZ CART | 6 |
| 2026-04-13 | IGL4 | Semi-annual | 240004 | SEAL KIT SEALANT DRUM PUMP VX-4 | 2 |
| 2026-04-13 | QBL1 | Quarterly | 310004 | GREASE HIGH TEMP POLYUREA 14OZ ELEC MOTOR | 3 |
| 2026-04-13 | RO1 | Monthly | 220027 | RO PREFILTER 5 MIC 20IN | 12 |
| 2026-04-13 | TMP1 | Quarterly | 310007 | GREASE KLUBER FURNACE BRG 400G | 2 |
| 2026-04-13 | TMP1 | Semi-annual | 310010 | GEAR OIL ISO 220 SYN 5GAL | 1 |
| 2026-04-13 | WSH1 | Monthly | 310003 | GREASE EP2 LITHIUM 14OZ CART | 4 |
| 2026-04-14 | WSH2 | Monthly | 310003 | GREASE EP2 LITHIUM 14OZ CART | 4 |
| 2026-04-15 | WSH3 | Quarterly | 180040 | AIR KNIFE BLOWER FILTER 12X24 | 1 |
| 2026-04-16 | CUT1 | Monthly | 230010 | CUTTING OIL EVAPORATIVE 5GAL | 2 |
| 2026-04-17 | CUT2 | Monthly | 230010 | CUTTING OIL EVAPORATIVE 5GAL | 1 |
| 2026-04-20 | DCL1 | Monthly | 310003 | GREASE EP2 LITHIUM 14OZ CART | 2 |
| 2026-04-20 | MAU3 | Quarterly | 310016 | AIR FILTER PANEL 24X24X2 MERV 8 | 16 |
| 2026-04-20 | SPB1 | Semi-annual | 180021 | FILTER ELEMENT AF30P-060S | 1 |
| 2026-04-20 | SPB1 | Semi-annual | 240027 | PIB EXTRUDER PISTON SEAL SET | 1 |
| 2026-05-11 | CNV1 | Monthly | 310003 | GREASE EP2 LITHIUM 14OZ CART | 6 |
| 2026-05-11 | SPB2 | Semi-annual | 180021 | FILTER ELEMENT AF30P-060S | 1 |
| 2026-05-11 | SPB2 | Semi-annual | 240027 | PIB EXTRUDER PISTON SEAL SET | 1 |
| 2026-05-13 | CMP1 | Quarterly | 320006 | OIL FILTER COMPRESSOR | 2 |

… (158 more rows in the original file)

## purchase\_orders\_2023-02\_to\_2026-01.csv

[Open the file](inputs/purchase_orders_2023-02_to_2026-01.csv) · CSV table, 70 KB

| PO\_NO | LINE | STOCK\_NO | VENDOR | PRIORITY | ORDERED | PROMISED | RECEIVED | QTY\_ORD | QTY\_RCVD | UNIT\_PRICE | STATUS | NOTE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 45015 | 1 | 110033 | NORLINE | STD | 2023-02-01 | 2023-02-06 | 2023-02-06 | 1 | 1 | 20.07 | CLOSED |   |
| 45015 | 2 | 110047 | NORLINE | STD | 2023-02-01 | 2023-02-06 | 2023-02-06 | 6 | 6 | 9.11 | CLOSED |   |
| 45015 | 3 | 110061 | NORLINE | STD | 2023-02-01 | 2023-02-06 | 2023-02-06 | 2 | 2 | 89.26 | CLOSED |   |
| 45015 | 4 | 110092 | NORLINE | STD | 2023-02-01 | 2023-02-06 | 2023-02-06 | 1 | 1 | 51.8 | CLOSED |   |
| 45015 | 5 | 110105 | NORLINE | STD | 2023-02-01 | 2023-02-14 | 2023-02-16 | 2 | 2 | 109.15 | CLOSED |   |
| 45015 | 6 | 110118 | NORLINE | STD | 2023-02-01 | 2023-02-07 | 2023-02-07 | 1 | 1 | 28.86 | CLOSED |   |
| 45015 | 7 | 120024 | NORLINE | STD | 2023-02-01 | 2023-02-06 | 2023-02-06 | 1 | 1 | 54.48 | CLOSED |   |
| 45020 | 1 | 120031 | VETRIX | STD | 2023-02-01 | 2023-03-06 | 2023-03-07 | 2 | 2 | 172.05 | CLOSED |   |
| 45020 | 2 | 120033 | VETRIX | STD | 2023-02-01 | 2023-03-10 | 2023-03-13 | 2 | 2 | 214.6 | CLOSED |   |
| 45025 | 1 | 120040 | NORLINE | STD | 2023-02-01 | 2023-02-06 | 2023-02-06 | 1 | 1 | 54.02 | CLOSED |   |
| 45025 | 2 | 120055 | NORLINE | STD | 2023-02-01 | 2023-02-06 | 2023-02-07 | 1 | 1 | 32.1 | CLOSED |   |
| 45028 | 1 | 130010 | VALLEY MR | STD | 2023-02-01 | 2023-02-13 | 2023-02-14 | 1 | 1 | 1098.9 | CLOSED |   |
| 45029 | 1 | 130022 | VETRIX | STD | 2023-02-01 | 2023-03-13 | 2023-03-17 | 1 | 1 | 2136.75 | CLOSED |   |
| 45029 | 2 | 130034 | VETRIX | STD | 2023-02-01 | 2023-03-14 | 2023-03-13 | 2 | 2 | 3811.0 | CLOSED |   |
| 45034 | 1 | 140028 | NORLINE | STD | 2023-02-01 | 2023-03-13 | 2023-03-20 | 2 | 2 | 3681.5 | CLOSED |   |
| 45037 | 1 | 140031 | VETRIX | STD | 2023-02-01 | 2023-03-08 | 2023-03-14 | 1 | 1 | 3959.0 | CLOSED |   |
| 45037 | 2 | 140034 | VETRIX | STD | 2023-02-01 | 2023-03-13 | 2023-03-16 | 1 | 1 | 3098.75 | CLOSED |   |
| 45037 | 3 | 140035 | VETRIX | STD | 2023-02-01 | 2023-03-07 | 2023-03-09 | 1 | 1 | 3441.0 | CLOSED |   |
| 45040 | 1 | 140042 | NORLINE | STD | 2023-02-01 | 2023-02-13 | 2023-02-14 | 1 | 1 | 264.55 | CLOSED |   |
| 45042 | 1 | 140045 | HALLGREN | STD | 2023-02-01 | 2023-05-01 | 2023-05-10 | 2 | 2 | 4504.75 | CLOSED |   |
| 45045 | 1 | 150004 | NORLINE | STD | 2023-02-01 | 2023-02-08 | 2023-02-08 | 2 | 2 | 116.55 | CLOSED |   |
| 45045 | 2 | 150008 | NORLINE | STD | 2023-02-01 | 2023-02-10 | 2023-02-10 | 1 | 1 | 318.2 | CLOSED |   |
| 45045 | 3 | 150015 | NORLINE | STD | 2023-02-01 | 2023-02-06 | 2023-02-06 | 2 | 2 | 8.23 | CLOSED |   |
| 45045 | 4 | 150021 | NORLINE | STD | 2023-02-01 | 2023-02-13 | 2023-02-13 | 1 | 1 | 381.1 | CLOSED |   |
| 45045 | 5 | 150030 | NORLINE | STD | 2023-02-01 | 2023-02-07 | 2023-02-07 | 2 | 2 | 25.44 | CLOSED |   |
| 45045 | 6 | 150036 | NORLINE | STD | 2023-02-01 | 2023-02-06 | 2023-02-07 | 1 | 1 | 131.35 | CLOSED |   |
| 45045 | 7 | 150042 | NORLINE | STD | 2023-02-01 | 2023-02-17 | 2023-02-20 | 1 | 1 | 632.7 | CLOSED |   |
| 45045 | 8 | 150048 | NORLINE | STD | 2023-02-01 | 2023-02-06 | 2023-02-06 | 4 | 4 | 19.7 | CLOSED |   |
| 45047 | 1 | 170007 | VETRIX | STD | 2023-02-01 | 2023-03-14 | 2023-03-13 | 1 | 1 | 381.1 | CLOSED |   |
| 45049 | 1 | 170010 | NORLINE | STD | 2023-02-01 | 2023-02-06 | 2023-02-07 | 1 | 1 | 89.73 | CLOSED |   |
| 45050 | 1 | 170013 | VETRIX | STD | 2023-02-01 | 2023-03-08 | 2023-03-13 | 1 | 1 | 358.9 | CLOSED |   |
| 45050 | 2 | 170014 | VETRIX | STD | 2023-02-01 | 2023-03-06 | 2023-03-09 | 1 | 1 | 394.05 | CLOSED |   |
| 45055 | 1 | 170033 | NORLINE | STD | 2023-02-01 | 2023-02-08 | 2023-02-09 | 1 | 1 | 172.05 | CLOSED |   |
| 45055 | 2 | 170042 | NORLINE | STD | 2023-02-01 | 2023-02-07 | 2023-02-08 | 1 | 1 | 118.4 | CLOSED |   |
| 45056 | 1 | 180009 | VETRIX | STD | 2023-02-01 | 2023-03-13 | 2023-03-16 | 1 | 1 | 632.7 | CLOSED |   |
| 45061 | 1 | 180014 | NORLINE | STD | 2023-02-01 | 2023-02-08 | 2023-02-09 | 1 | 1 | 55.22 | CLOSED |   |
| 45061 | 2 | 180026 | NORLINE | STD | 2023-02-01 | 2023-02-06 | 2023-02-06 | 2 | 2 | 24.98 | CLOSED |   |
| 45061 | 3 | 180043 | NORLINE | STD | 2023-02-01 | 2023-02-13 | 2023-02-13 | 1 | 1 | 20.72 | CLOSED |   |
| 45061 | 4 | 180046 | NORLINE | STD | 2023-02-01 | 2023-02-08 | 2023-02-08 | 1 | 1 | 218.3 | CLOSED |   |
| 45061 | 5 | 220010 | NORLINE | STD | 2023-02-01 | 2023-02-27 | 2023-03-01 | 1 | 1 | 1147.0 | CLOSED |   |
| 45061 | 6 | 220017 | NORLINE | STD | 2023-02-01 | 2023-02-06 | 2023-02-06 | 20 | 20 | 11.47 | CLOSED |   |
| 45062 | 1 | 220020 | HALLGREN | STD | 2023-02-01 | 2023-04-28 | 2023-04-24 | 2 | 2 | 2534.5 | CLOSED |   |
| 45065 | 1 | 220033 | WESTBEND | STD | 2023-02-01 | 2023-02-21 | 2023-02-21 | 1 | 1 | 449.55 | CLOSED |   |
| 45067 | 1 | 230019 | KESSMARK | STD | 2023-02-01 | 2023-04-17 | 2023-04-21 | 2 | 2 | 632.7 | CLOSED |   |
| 45070 | 1 | 240004 | VETRIX | STD | 2023-02-01 | 2023-03-07 | 2023-03-06 | 1 | 1 | 414.4 | CLOSED |   |
| 45070 | 2 | 240020 | VETRIX | STD | 2023-02-01 | 2023-03-15 | 2023-03-14 | 1 | 1 | 1285.75 | CLOSED |   |
| 45070 | 3 | 240027 | VETRIX | STD | 2023-02-01 | 2023-02-28 | 2023-03-06 | 4 | 4 | 255.3 | CLOSED |   |
| 45070 | 4 | 240037 | VETRIX | STD | 2023-02-01 | 2023-02-27 | 2023-03-02 | 4 | 4 | 40.7 | CLOSED |   |
| 45070 | 5 | 240042 | VETRIX | STD | 2023-02-01 | 2023-03-13 | 2023-03-10 | 1 | 1 | 645.65 | CLOSED |   |
| 45070 | 6 | 240118 | VETRIX | STD | 2023-02-01 | 2023-03-09 | 2023-03-14 | 2 | 2 | 843.6 | CLOSED |   |
| 45075 | 1 | 310010 | CASS SUPPLY | STD | 2023-02-01 | 2023-02-06 | 2023-02-06 | 3 | 3 | 227.55 | CLOSED |   |
| 45077 | 1 | 310025 | NORLINE | STD | 2023-02-01 | 2023-02-06 | 2023-02-06 | 2 | 2 | 31.45 | CLOSED |   |
| 45078 | 1 | 320010 | PRAIRIE AIR | STD | 2023-02-01 | 2023-02-07 | 2023-02-08 | 2 | 2 | 362.6 | CLOSED |   |
| 45078 | 2 | 320019 | PRAIRIE AIR | STD | 2023-02-01 | 2023-02-09 | 2023-02-09 | 1 | 1 | 381.1 | CLOSED |   |
| 45083 | 1 | 330003 | CASS SUPPLY | STD | 2023-02-01 | 2023-02-09 | 2023-02-09 | 1 | 1 | 118.4 | CLOSED |   |
| 45083 | 2 | 330009 | CASS SUPPLY | STD | 2023-02-01 | 2023-02-16 | 2023-02-16 | 1 | 1 | 782.55 | CLOSED |   |
| 45083 | 3 | 330012 | CASS SUPPLY | STD | 2023-02-01 | 2023-02-13 | 2023-02-13 | 2 | 2 | 57.35 | CLOSED |   |
| 45083 | 4 | 330015 | CASS SUPPLY | STD | 2023-02-01 | 2023-02-13 | 2023-02-13 | 1 | 1 | 386.65 | CLOSED |   |
| 45083 | 5 | 330018 | CASS SUPPLY | STD | 2023-02-01 | 2023-02-06 | 2023-02-06 | 1 | 1 | 88.8 | CLOSED |   |

… (829 more rows in the original file)

## storeroom\_service\_goals\_2026-01-14.docx

[Open the file](inputs/storeroom_service_goals_2026-01-14.docx) · Word document, 37 KB

#### Storeroom service goals

Sheyenne Valley Glass, Fargo plant. Agreed 14 January 2026: Jonathan Palmer (plant manager), Roy Porter (maintenance), Katherine Howard (industrial engineering).

##### What we want from the shelf

The goal is the chance that the shelf covers everything asked for between the day we order a part and the day it lands. It is judged on the effect on the plant if we run out, not on what the part costs.

| If we run out                                                                  | Goal |
|--------------------------------------------------------------------------------|------|
| A class A machine stops                                                        | 98%  |
| A class B machine stops, or a class A machine slows down or makes poorer glass | 95%  |
| Anything else                                                                  | 90%  |

A part used in several places takes the highest goal that applies.

##### Machine classes

| Class | Meaning                                                                     | Cost of an hour down                                                  |
|-------|-----------------------------------------------------------------------------|-----------------------------------------------------------------------|
| A     | Orders ship late the same day. Nothing else in the plant can take the work. | Tempering \$4,100. IG lines 3 and 4 \$2,300. IG line 5 the same as 4. |
| B     | Work can be moved or caught up inside a shift or two.                       | \$350 to \$900                                                        |
| C     | No effect on shipments for a week or more.                                  | Under \$100                                                           |

Classes were set machine by machine from the equipment register. Class and configuration are both on the register.

##### July shutdown

Both furnaces come down for overhaul from Monday 6 July to Friday 17 July 2026. Roy wants every overhaul part in the building and counted by Friday 26 June.

##### IG line 5

Vetrix is on site from 2 March. First production is Monday 13 April, three shifts, the same pattern IG line 4 has run since it started. No spares were included in the machine order.

##### Requests for this year

Stay with the three of us in the storeroom we have now. One set of rules that Beverly's crew can run without an engineer. A person on nights should be able to tell from the screen whether a part is ours to stock and what to do when it is gone.

## storeroom\_transactions\_2023-02\_to\_2026-01.csv

[Open the file](inputs/storeroom_transactions_2023-02_to_2026-01.csv) · CSV table, 106 KB

| TXN\_NO | TXN\_DATE | TYPE | STOCK\_NO | QTY | WO\_NO | EQUIP\_ID | BADGE |
|---|---|---|---|---|---|---|---|
| 904118 | 2023-02-01 | ISS | 110047 | 2 | 118206 | SPB1 | 0917 |
| 904119 | 2023-02-01 | ISS | 150048 | 2 | 118205 | BLDG | 0618 |
| 904120 | 2023-02-06 | ISS | 120077 | 3 | 118210 | MAU1 | 0744 |
| 904121 | 2023-02-06 | ISS | 210018 | 5 | 118216 | TMP2 | 0851 |
| 904122 | 2023-02-06 | ISS | 510021 | 4 | 118209 | BLDG | 0917 |
| 904123 | 2023-02-07 | ISS | 110034 | 1 | 118224 | SPB2 | 0618 |
| 904125 | 2023-02-07 | ISS | 120020 | 1 | 118221 | IGL3 | 0727 |
| 904127 | 2023-02-07 | ISS | 210006 | 2 | 118227 | TMP1 | 0851 |
| 904129 | 2023-02-07 | ISS | 510021 | 1 | 118219 | BLDG | 0926 |
| 904130 | 2023-02-09 | ISS | 340015 | 1 | 118228 | VLF1 | 0412 |
| 904132 | 2023-02-10 | ISS | 180021 | 2 | 118232 | IGL2 | 0744 |
| 904134 | 2023-02-10 | ISS | 230004 | 4 | 118229 | CUT1 | 0412 |
| 904136 | 2023-02-10 | ISS | 230022 | 1 | 118230 | CUT1 | 0727 |
| 904137 | 2023-02-10 | ISS | 240003 | 2 | 118232 | IGL2 | 0917 |
| 904138 | 2023-02-10 | ISS | 410010 | 1 | 118233 | SPB1 | 0618 |
| 904140 | 2023-02-11 | ISS | 170029 | 4 | 118234 | IGL3 | 0727 |
| 904142 | 2023-02-12 | ISS | 150018 | 1 | 118239 | WSH1 | 0917 |
| 904143 | 2023-02-13 | ISS | 180040 | 2 | 118248 | WSH1 | 0727 |
| 904145 | 2023-02-13 | ISS | 220027 | 12 | 118244 | RO1 | 0902 |
| 904146 | 2023-02-13 | ISS | 310003 | 6 | 118241 | CNV1 | 0809 |
| 904147 | 2023-02-13 | ISS | 310003 | 4 | 118248 | WSH1 | 0902 |
| 904148 | 2023-02-13 | ISS | 310004 | 3 | 118243 | QBL2 | 0926 |
| 904149 | 2023-02-13 | ISS | 310007 | 2 | 118247 | TMP2 | 0744 |
| 904150 | 2023-02-13 | ISS | 310013 | 2 | 118242 | DOCK | 0926 |
| 904152 | 2023-02-13 | ISS | 320006 | 2 | 118240 | CMP1 | 0744 |
| 904153 | 2023-02-13 | ISS | 320007 | 1 | 118240 | CMP1 | 0744 |
| 904154 | 2023-02-14 | ISS | 140048 | 1 | 118254 | IGL1 | 0926 |
| 904155 | 2023-02-14 | RET | 170029 | 2 | 118234 | IGL3 | 0902 |
| 904156 | 2023-02-14 | ISS | 180020 | 1 | 118251 | CUT1 | 0809 |
| 904157 | 2023-02-14 | ISS | 230004 | 4 | 118253 | CUT1 | 0618 |
| 904159 | 2023-02-14 | ISS | 310003 | 4 | 118258 | WSH2 | 0902 |
| 904161 | 2023-02-16 | ISS | 180040 | 1 | 118274 | WSH4 | 0533 |
| 904163 | 2023-02-16 | ISS | 230007 | 1 | 118264 | CUT1 | 0533 |
| 904164 | 2023-02-16 | ISS | 230010 | 2 | 118267 | CUT1 | 0618 |
| 904165 | 2023-02-16 | ISS | 240006 | 1 | 118270 | IGL3 | 0917 |
| 904167 | 2023-02-16 | ISS | 310004 | 1 | 118273 | PWP-A | 0412 |
| 904169 | 2023-02-16 | ISS | 310016 | 24 | 118272 | MAU1 | 0727 |
| 904170 | 2023-02-16 | ISS | 330003 | 1 | 118271 | MAU1 | 0926 |
| 904171 | 2023-02-17 | ISS | 230010 | 1 | 118275 | CUT2 | 0412 |
| 904172 | 2023-02-20 | ISS | 160041 | 1 | 118285 | IGL1 | 0902 |
| 904173 | 2023-02-20 | ISS | 170029 | 2 | 118286 | IGL3 | 0851 |
| 904174 | 2023-02-20 | ISS | 310003 | 2 | 118282 | DCL1 | 0618 |
| 904175 | 2023-02-21 | ISS | 340009 | 1 | 118289 | CRN2 | 0809 |
| 904176 | 2023-02-23 | ISS | 110118 | 1 | 118297 | TMP1 | 0533 |
| 904177 | 2023-02-23 | ISS | 120077 | 3 | 118294 | MAU1 | 0809 |
| 904179 | 2023-02-24 | ISS | 110021 | 2 | 118309 | CUT2 | 0902 |
| 904180 | 2023-02-24 | ISS | 110101 | 2 | 118303 | CRN1 | 0412 |
| 904182 | 2023-02-25 | ISS | 180013 | 1 | 118311 | IGL1 | 0744 |
| 904183 | 2023-02-27 | ISS | 150021 | 1 | 118319 | WSH1 | 0618 |
| 904185 | 2023-02-27 | ISS | 180025 | 1 | 118314 | BLDG | 0902 |
| 904186 | 2023-02-27 | ISS | 230028 | 4 | 118318 | SEM3 | 0744 |
| 904187 | 2023-03-01 | ISS | 310022 | 2 | 118322 | BLDG | 0917 |
| 904188 | 2023-03-02 | ISS | 140071 | 1 | 118327 | SPB2 | 0618 |
| 904189 | 2023-03-02 | ISS | 230028 | 4 | 118326 | SEM1 | 0926 |
| 904190 | 2023-03-02 | ISS | 240036 | 8 | 118310 | IGL3 | 0851 |
| 904192 | 2023-03-03 | ISS | 310028 | 1 | 118330 | BLDG | 0917 |
| 904193 | 2023-03-05 | ISS | 150042 | 1 | 118340 | WSH2 | 0902 |
| 904195 | 2023-03-05 | ISS | 240051 | 1 | 118338 | IGL2 | 0926 |
| 904196 | 2023-03-06 | ISS | 150003 | 1 | 118345 | WSH3 | 0917 |

… (2,160 more rows in the original file)

## storeroom\_value\_at\_30\_june.eml

[Open the file](inputs/storeroom_value_at_30_june.eml) · email, 2 KB

```
From: Andre Mendoza <andre.mendoza@sheyennevalleyglass.com>
To: Katherine Howard <katherine.howard@sheyennevalleyglass.com>
Cc: Jonathan Palmer <jonathan.palmer@sheyennevalleyglass.com>
Date: Thu, 05 Feb 2026 15:42:00 -0600
Subject: Storeroom value at 30 June

Hi Katherine,

Thanks for taking this on. Here is what I need from the finance side.

Spare parts stood at $723,506 on 31 January. That is on hand times unit cost
in the item master. The number I have given the bank is $620,000 or less at
the close of our fiscal year, 30 June.

How it is counted: a part goes on the books the day it is received, whatever
it was bought for. It comes off the day it is used on a work order. Parts
pulled and staged for a job still count until they are used.

There is $45,000 left in the obsolescence reserve for this fiscal year.
Write-offs at book value and vendor restocking charges both come out of it.
I can't add to it before 1 July. The FY27 reserve gets set in the May budget,
so if you will want some of that, tell me how much. Scrap dealers have
offered nothing worth counting, and Wahpeton and Jamestown run different
equipment, so a transfer does not help.

My own quick sort was anything with stock and no issue since 1 February 2024.
That gives 42 stock numbers worth $281,854. I have been calling that the
obsolete list, and it would more than get us there. I am glad to be corrected
by people who know the parts.

For any order-size sums, use $60 to raise and receive a PO line and 20% a
year to hold stock.

Andre

Andre Mendoza
Plant Controller, Sheyenne Valley Glass, Inc.
Fargo, ND
```

## storeroom\_walk\_round\_2026-01-29.docx

[Open the file](inputs/storeroom_walk_round_2026-01-29.docx) · Word document, 37 KB

#### Storeroom walk-round

Beverly Collins, storeroom lead. 28 and 29 January 2026. Katherine asked me to write down how things are kept now.

##### People and counting

Three of us: me, Karen Mason and Christopher Haddad. Days only, 05:30 to 14:00, Monday to Friday. Second and third shift take parts from the cage and write them on the clipboard. We key the clipboard each morning. Some weeks it has gaps.

The last full count was the weekend of 15 November. 38 of the 268 bins with stock or a label were off by more than one. We fixed the numbers that Monday. We have never had a regular count. We could give it about 45 minutes a day, which is around 10 bins.

##### Floor and heavy rack

The 200 HP quench motor (130016) came in October 2018 with the furnace 2 job. It is on its shipping skid by the compressor room wall with the two 60 HP pump motors (130013). You can feel the compressors through the floor there. Nobody has turned them that I know of. There is no card on them.

The quench blower drive (140009) is in its crate from the same delivery. The crate has not been opened since receiving. The 75 HP pump drive (140012) and most of the PowerFlex boxes are on the top shelf in bay 14.

The spare blower impeller and shaft (210027) lies across two timbers. Ceramic rollers are in the Hallgren rack, in their sleeves.

##### Bearings, belts and seals

Bearings are in 11-03 to 11-12. The big ones stand on edge like books. A few are out of the box and paper because somebody checked a number and put them back.

V-belts hang on single pegs along the south wall. The gas unit heater blows across the last two rows. The 8V2500 belts are there. Some belts have dates chalked on and the oldest I could read was 2017.

O-rings and seal kits are in open trays next to the weld bench window. We top the trays up from new bags. No dates.

##### Batteries, grease and the lean-to

The furnace UPS batteries (210033), 24 of them, are in the boxes on the bottom shelf. The date codes run from March 2023. We do not charge them.

EP2 and Polyrex cartridges share a shelf by the door. There is one grease gun for each shift, and whoever is greasing loads what is nearest.

RO membranes (220026) and the RO prefilters are in the lean-to because they are bulky. It has a roof and no heat.

##### Other things you asked about

The August promotion from Norline was five of the 5 HP drives, four of the 2 HP, four HMIs, four power supplies and five encoders. All still have the factory tape on.

Cut lengths, belts and rubber we would not expect to send back. Norline is the only vendor that takes anything back. Vetrix, Hallgren, Kessmark and the others do not.

Everything for IG line 2 is still in its bins. The line went for scrap in November and the dealer did not want the spares. The CNC edger parts are in the same state.

## work\_orders\_2023-02\_to\_2026-01.csv

[Open the file](inputs/work_orders_2023-02_to_2026-01.csv) · CSV table, 172 KB

| WO\_NO | OPENED | EQUIP\_ID | WO\_TYPE | DESCRIPTION |
|---|---|---|---|---|
| 118205 | 2023-02-01 | BLDG | Corrective | CHANGE OUT EMERGENCY LIGHT BATTERY 6V 12AH |
| 118206 | 2023-02-01 | SPB1 | Breakdown | REPLACE WORN BEARING, BALL, 6205LLU |
| 118207 | 2023-02-01 | WSH2 | Breakdown | CHECK NOISE, NO FAULT FOUND |
| 118208 | 2023-02-03 | QBL1 | Breakdown | TRAINING ASSIST |
| 118209 | 2023-02-06 | BLDG | Breakdown | SWAP GLASS RACK CASTER 8IN SWIVEL POLY |
| 118210 | 2023-02-06 | MAU1 | Breakdown | REPLACE WORN BELT, V, CLASSICAL, 5/8 X 71 OC |
| 118211 | 2023-02-06 | MAU1 | Breakdown | CHECK NOISE, NO FAULT FOUND |
| 118213 | 2023-02-06 | SEM2 | Preventive | LUBE AND INSPECT |
| 118216 | 2023-02-06 | TMP2 | Breakdown | REPLACE DRIVE ROUND BELT QUENCH SECTION PU |
| 118219 | 2023-02-07 | BLDG | Corrective | CHANGE OUT GLASS RACK CASTER 8IN SWIVEL POLY |
| 118220 | 2023-02-07 | BLDG | Breakdown | RESET FAULT |
| 118221 | 2023-02-07 | IGL3 | Breakdown | REPLACE BELT TIMING HTD 1120-8M-30 |
| 118224 | 2023-02-07 | SPB2 | Corrective | REPLACE FAILED BRG BALL 6306-2RS1/C3 30X72X19 |
| 118227 | 2023-02-07 | TMP1 | Breakdown | REPLACE HEATING ELEMENT ROOF ZONE 4.5KW |
| 118228 | 2023-02-09 | VLF1 | Breakdown | R&amp;R VACUUM LIFTER BATTERY 12V 35AH |
| 118229 | 2023-02-10 | CUT1 | Corrective | SWAP CUTTING WHEEL 145DEG CARBIDE THICK |
| 118230 | 2023-02-10 | CUT1 | Breakdown | REPLACE LOW-E EDGE DELETE GRINDING WHEEL 1 |
| 118232 | 2023-02-10 | IGL2 | Preventive | SCHEDULED PM IGL2 |
| 118233 | 2023-02-10 | SPB1 | Breakdown | REPLACED OIL SEAL 35X52X7 NBR |
| 118234 | 2023-02-11 | IGL3 | Breakdown | REPLACE CORDSET M12 4P 5M RA |
| 118237 | 2023-02-12 | CRN3 | Breakdown | LUBE AND INSPECT |
| 118239 | 2023-02-12 | WSH1 | Breakdown | REPLACE OVERLOAD RELAY E1 PLUS 3.2-16A |
| 118240 | 2023-02-13 | CMP1 | Preventive | SCHEDULED PM CMP1 |
| 118241 | 2023-02-13 | CNV1 | Preventive | SCHEDULED PM CNV1 |
| 118242 | 2023-02-13 | DOCK | Corrective | REPLACE HYD OIL AW46 5GAL |
| 118243 | 2023-02-13 | QBL2 | Preventive | SCHEDULED PM QBL2 |
| 118244 | 2023-02-13 | RO1 | Preventive | SCHEDULED PM RO1 |
| 118247 | 2023-02-13 | TMP2 | Preventive | SCHEDULED PM TMP2 |
| 118248 | 2023-02-13 | WSH1 | Preventive | SCHEDULED PM WSH1 |
| 118251 | 2023-02-14 | CUT1 | Breakdown | R&amp;R FRL AW30-N03BDG |
| 118253 | 2023-02-14 | CUT1 | Breakdown | REPLACE WORN CUTTING WHEEL 145DEG CARBIDE THICK |
| 118254 | 2023-02-14 | IGL1 | Breakdown | REPLACE SAFETY RELAY DUAL CH 24VDC |
| 118255 | 2023-02-14 | MAU2 | Preventive | LEAK, TIGHTEN FITTING |
| 118256 | 2023-02-14 | SEM1 | Corrective | CLEAN SENSOR |
| 118257 | 2023-02-14 | VLF6 | Corrective | RESET FAULT |
| 118258 | 2023-02-14 | WSH2 | Preventive | SCHEDULED PM WSH2 |
| 118259 | 2023-02-15 | SPB1 | Corrective | TRAINING ASSIST |
| 118262 | 2023-02-16 | CRN3 | Breakdown | LUBE AND INSPECT |
| 118264 | 2023-02-16 | CUT1 | Breakdown | SWAP CUTTING HEAD ASSY |
| 118267 | 2023-02-16 | CUT1 | Preventive | SCHEDULED PM CUT1 |
| 118270 | 2023-02-16 | IGL3 | Breakdown | REPLACE WORN GEAR PUMP METERING SILICONE B COMP |
| 118271 | 2023-02-16 | MAU1 | Corrective | REPLACE BURNER IGNITER MAU |
| 118272 | 2023-02-16 | MAU1 | Preventive | SCHEDULED PM MAU1 |
| 118273 | 2023-02-16 | PWP-A | Preventive | SCHEDULED PM PWP-A |
| 118274 | 2023-02-16 | WSH4 | Preventive | SCHEDULED PM WSH4 |
| 118275 | 2023-02-17 | CUT2 | Preventive | SCHEDULED PM CUT2 |
| 118276 | 2023-02-17 | RO1 | Corrective | TIGHTEN FASTENERS |
| 118279 | 2023-02-17 | TMP1 | Breakdown | ADJUST TRACKING |
| 118281 | 2023-02-19 | VLF3 | Corrective | RESET FAULT |
| 118282 | 2023-02-20 | DCL1 | Preventive | SCHEDULED PM DCL1 |
| 118285 | 2023-02-20 | IGL1 | Breakdown | REPLACE WORN FUSE AJT30 600VAC |
| 118286 | 2023-02-20 | IGL3 | Breakdown | REPLACE WORN CORDSET M12 4P 5M RA |
| 118287 | 2023-02-20 | WSH3 | Corrective | RESET FAULT |
| 118289 | 2023-02-21 | CRN2 | Corrective | REPLACE WORN PENDANT CONTROL 6 BUTTON |
| 118292 | 2023-02-21 | EDG4 | Preventive | LEAK, TIGHTEN FITTING |
| 118293 | 2023-02-22 | EDG4 | Preventive | ALIGN BELT |
| 118294 | 2023-02-23 | MAU1 | Breakdown | REPLACE FAILED BELT, V, CLASSICAL, 5/8 X 71 OC |
| 118297 | 2023-02-23 | TMP1 | Breakdown | R&amp;R BRG 6308ZZC3 MOTOR DE |
| 118298 | 2023-02-24 | BLDG | Breakdown | ALIGN BELT |

… (2,759 more rows in the original file)
