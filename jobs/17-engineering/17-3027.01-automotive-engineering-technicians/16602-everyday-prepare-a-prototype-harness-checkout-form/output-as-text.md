# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## EF-112\_4471-212\_P-003.xlsx

[Open the file](output/EF-112_4471-212_P-003.xlsx) · Excel workbook, 23 KB

**Sheet: Cover**

| ROSECRANS THERMAL SYSTEMS |   |   |   |
|---|---|---|---|
| EF-112  HARNESS CHECKOUT FORM |   |   |   |
| Project | 4471, electric cooling package, 40 ft transit bus, 6-fan prototype |   |   |
| Harness assy no. | 4471-212 |   |   |
| Harness serial no. | P-003 |   |   |
| System voltage | 24 V |   |   |
| Schematic no. / rev | 4471-210 Rev C |   |   |
| Harness layout no. / rev | 4471-211 Rev C |   |   |
| Open ECNs included | ECN 2614, approved 09/24/2026 |   |   |
| Harness supplier / PO | Harbor Loom &amp; Cable / PO 60718 |   |   |
| Form prepared by / date | Isabella Boudreaux  /  \_\_\_\_\_\_\_\_\_\_\_\_\_\_ |   |   |
| Release | Name | Initials | Date |
| Bench technician | Justin Ortega |   |   |
| Test lab supervisor | Wayne Montgomery |   |   |
| Equipment | Asset no. | Cal due |   |
| Milliohm meter |   |   |   |
| Insulation tester |   |   |   |
| DMM |   |   |   |
| Bench supply |   |   |   |

**Sheet: 1 Visual**

| ROSECRANS THERMAL SYSTEMS |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| TAB 1  VISUAL |   |   |   |   |   |   |   |
| 1A  Connectors and ring terminals |   |   |   |   |   |   |   |
| Ref | Function | P/N | Cavities wired | Cavities plugged | P/F | Initials | Remarks |
| J2 | Bus interface | DT06-6S | 1, 2, 3, 4, 5 | 6  (plug 114017) |   |   |   |
| J3 | Fan controller | 776164-1 (AMPSEAL) | 1 to 17, 19 to 30  (29 wires) | 18, 31, 32, 33, 34, 35<br>(6 plugs, 770678-1) |   |   | ECN 2614: 18 is plugged,<br>30 is wired (146, gray) |
| XF1 | Rad fan 1 (fan 1) | 4471-340 kit, 2x SZ 12 + 2x SZ 16 | A, B, C, D | None |   |   |   |
| XF2 | Rad fan 2 (fan 2) | 4471-340 kit, 2x SZ 12 + 2x SZ 16 | A, B, C, D | None |   |   |   |
| XF3 | Rad fan 3 (fan 3) | 4471-340 kit, 2x SZ 12 + 2x SZ 16 | A, B, C, D | None |   |   |   |
| XF4 | CAC fan 1 (fan 4) | 4471-340 kit, 2x SZ 12 + 2x SZ 16 | A, B, C, D | None |   |   |   |
| XF5 | CAC fan 2 (fan 5) | 4471-340 kit, 2x SZ 12 + 2x SZ 16 | A, B, C, D | None |   |   |   |
| XF6 | CAC fan 3 (fan 6) | 4471-340 kit, 2x SZ 12 + 2x SZ 16 | A, B, C, D | None |   |   |   |
| XD1 | J1939 diagnostic | HD10-9-1939P | A, B, C, D, E | F, G, H, J  (4 plugs, 114017) |   |   |   |
| XT1 | J1939 terminator tap | DT04-3P | A, B, C | None |   |   |   |
| SW1 | Engine door switch | DT06-2S | 1, 2 | None |   |   |   |
| XS1 | Coolant temp | DT06-2S | 1, 2 | None |   |   |   |
| XS2 | Charge air temp | DT06-2S | 1, 2 | None |   |   |   |
| XS3 | Coolant pressure | DT06-3S | A, B, C | None |   |   | ECN 2614: A = 195D light blue,<br>B = 191 orange/white,<br>C = 194 tan/black |
| RT1 | Battery + | Ring, 2 AWG, 3/8 | Wire 101 | N/A |   |   |   |
| RT2 | Rad fan power ground | Ring, 8 AWG, 3/8 | Wire 121A | N/A |   |   |   |
| RT3 | CAC fan power ground | Ring, 8 AWG, 3/8 | Wire 122A | N/A |   |   |   |
| RT4 | Signal ground | Ring, 12-10 AWG, 5/16 | Wires 161, 162, 163 | N/A |   |   |   |
| J3 cavity numbers, looking into the mating face, left to right: top row 1 to 12, middle row 13 to 23, bottom row 24 to 35. |   |   |   |   |   |   |   |
| 1B  Fuses and relays, in fuse/relay block FRB1, P/N 4471-118 |   |   |   |   |   |   |   |
| Position | Circuit | Type | Rating to fit | Rating found | P/F | Initials | Remarks |
| F1 | Fan 1 (Rad fan 1) | ATO fuse | 25 A |   |   |   |   |
| F2 | Fan 2 (Rad fan 2) | ATO fuse | 25 A |   |   |   |   |
| F3 | Fan 3 (Rad fan 3) | ATO fuse | 25 A |   |   |   |   |
| F4 | Fan 4 (CAC fan 1) | ATO fuse | 25 A |   |   |   |   |
| F5 | Fan 5 (CAC fan 2) | ATO fuse | 25 A |   |   |   |   |
| F6 | Fan 6 (CAC fan 3) | ATO fuse | 25 A |   |   |   |   |
| F7 | Controller battery + | ATO fuse | 10 A |   |   |   | ECN 2614: 10 A, not 15 A |
| F8 | Ignition | ATO fuse | 5 A |   |   |   |   |
| F9 | Diag connector | ATO fuse | 5 A |   |   |   |   |
| K1 | Rad fan power, fans 1 to 3 | Maxi relay, 24 V | 70 A |   |   |   |   |
| K2 | CAC fan power, fans 4 to 6 | Maxi relay, 24 V | 70 A |   |   |   |   |

**Sheet: 2 Continuity**

| ROSECRANS THERMAL SYSTEMS |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TAB 2  CONTINUITY |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Setup: fuses, relays and terminator plug TP1 out. Every connector unmated. 4-wire milliohm meter. Splices are sealed, so spliced lines are probed end to end. BAT STUD is the battery stud on block FRB1; F and K points are fuse and relay terminals in FRB1 (F2-1 = fuse F2, terminal 1). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Wire | From | To | Function | AWG | Color | Length mm | Splices | Limit mΩ max | Measured mΩ | P/F | Initials | Remarks |
| 1 | 101 | RT1 | BAT STUD | Battery + feed to block FRB1 | 2 | Red | 1650 | 0 | 11 |   |   |   |   |
| 2 | 111 | F1-2 | XF1-A | Fan 1 (Rad 1) +24 V | 12 | Red | 3250 | 0 | 29 |   |   |   |   |
| 3 | 112 | F2-2 | XF2-A | Fan 2 (Rad 2) +24 V | 12 | Red | 3660 | 0 | 32 |   |   |   |   |
| 4 | 113 | F3-2 | XF3-A | Fan 3 (Rad 3) +24 V | 12 | Red | 4070 | 0 | 34 |   |   |   |   |
| 5 | 114 | F4-2 | XF4-A | Fan 4 (CAC 1) +24 V | 12 | Red | 4200 | 0 | 35 |   |   |   |   |
| 6 | 115 | F5-2 | XF5-A | Fan 5 (CAC 2) +24 V | 12 | Red | 4610 | 0 | 37 |   |   |   |   |
| 7 | 116 | F6-2 | XF6-A | Fan 6 (CAC 3) +24 V | 12 | Red | 5020 | 0 | 40 |   |   |   |   |
| 8 | 121A+121B | RT2 | XF1-B | Fan 1 (Rad 1) power ground | 8+12 | Black | 900 | 1 | 17 |   |   |   | Splice S101: 400 + 500 mm |
| 9 | 121A+121C | RT2 | XF2-B | Fan 2 (Rad 2) power ground | 8+12 | Black | 1310 | 1 | 20 |   |   |   | Splice S101: 400 + 910 mm |
| 10 | 121A+121D | RT2 | XF3-B | Fan 3 (Rad 3) power ground | 8+12 | Black | 1720 | 1 | 22 |   |   |   | Splice S101: 400 + 1320 mm |
| 11 | 122A+122B | RT3 | XF4-B | Fan 4 (CAC 1) power ground | 8+12 | Black | 950 | 1 | 17 |   |   |   | Splice S102: 450 + 500 mm |
| 12 | 122A+122C | RT3 | XF5-B | Fan 5 (CAC 2) power ground | 8+12 | Black | 1360 | 1 | 20 |   |   |   | Splice S102: 450 + 910 mm |
| 13 | 122A+122D | RT3 | XF6-B | Fan 6 (CAC 3) power ground | 8+12 | Black | 1770 | 1 | 22 |   |   |   | Splice S102: 450 + 1320 mm |
| 14 | 131 | J3-5 | XF1-C | Fan 1 (Rad 1) PWM command | 18 | White | 2700 | 0 | 73 |   |   |   |   |
| 15 | 132 | J3-6 | XF2-C | Fan 2 (Rad 2) PWM command | 18 | White | 3110 | 0 | 82 |   |   |   |   |
| 16 | 133 | J3-7 | XF3-C | Fan 3 (Rad 3) PWM command | 18 | White | 3520 | 0 | 92 |   |   |   |   |
| 17 | 134 | J3-8 | XF4-C | Fan 4 (CAC 1) PWM command | 18 | White | 3650 | 0 | 95 |   |   |   |   |
| 18 | 135 | J3-9 | XF5-C | Fan 5 (CAC 2) PWM command | 18 | White | 4060 | 0 | 104 |   |   |   |   |
| 19 | 136 | J3-10 | XF6-C | Fan 6 (CAC 3) PWM command | 18 | White | 4470 | 0 | 114 |   |   |   |   |
| 20 | 141 | J3-13 | XF1-D | Fan 1 (Rad 1) diag feedback | 20 | Gray | 2700 | 0 | 110 |   |   |   |   |
| 21 | 142 | J3-14 | XF2-D | Fan 2 (Rad 2) diag feedback | 20 | Gray | 3110 | 0 | 125 |   |   |   |   |
| 22 | 143 | J3-15 | XF3-D | Fan 3 (Rad 3) diag feedback | 20 | Gray | 3520 | 0 | 140 |   |   |   |   |
| 23 | 144 | J3-16 | XF4-D | Fan 4 (CAC 1) diag feedback | 20 | Gray | 3650 | 0 | 145 |   |   |   |   |
| 24 | 145 | J3-17 | XF5-D | Fan 5 (CAC 2) diag feedback | 20 | Gray | 4060 | 0 | 160 |   |   |   |   |
| 25 | 146 | J3-30 | XF6-D | Fan 6 (CAC 3) diag feedback | 20 | Gray | 4470 | 0 | 175 |   |   |   | ECN 2614: J3-30, not J3-18 |
| 26 | 151 | F7-2 | J3-1 | Controller battery + | 16 | Red | 1250 | 0 | 29 |   |   |   |   |
| 27 | 152 | F9-2 | XD1-B | Diag connector +24 V | 18 | Red | 1280 | 0 | 40 |   |   |   |   |
| 28 | 153 | J2-1 | F8-1 | Ignition in, to fuse F8 | 18 | Pink | 1050 | 0 | 35 |   |   |   |   |
| 29 | 154A+154B | F8-2 | J3-2 | Ignition to controller | 18 | Pink/black | 1250 | 1 | 42 |   |   |   | Splice S103: 750 + 500 mm |
| 30 | 154A+154C | F8-2 | SW1-1 | Ignition to door switch | 18 | Pink/black | 3050 | 1 | 84 |   |   |   | Splice S103: 750 + 2300 mm |
| 31 | 155A+155B | SW1-2 | K1-86 | Door switch to K1 coil | 18 | Orange | 3050 | 1 | 84 |   |   |   | Splice S108: 2900 + 150 mm |
| 32 | 155A+155C | SW1-2 | K2-86 | Door switch to K2 coil | 18 | Orange | 3050 | 1 | 84 |   |   |   | Splice S108: 2900 + 150 mm |
| 33 | 156 | K1-85 | J3-11 | K1 (Rad fan) relay driver | 18 | Brown | 1250 | 0 | 39 |   |   |   |   |
| 34 | 157 | K2-85 | J3-12 | K2 (CAC fan) relay driver | 18 | Brown/white | 1250 | 0 | 39 |   |   |   |   |
| 35 | 161 | J3-3 | RT4 | Controller ground 1 | 16 | Black | 850 | 0 | 23 |   |   |   |   |
| 36 | 162 | J3-4 | RT4 | Controller ground 2 | 16 | Black | 850 | 0 | 23 |   |   |   |   |
| 37 | 163 | XD1-A | RT4 | Diag connector ground | 18 | Black | 880 | 0 | 31 |   |   |   |   |
| 38 | 171A+171B | J2-2 | J3-27 | CAN\_H, J2 to controller | 18 | Yellow | 2200 | 1 | 64 |   |   |   | Splice S105: 1650 + 550 mm |
| 39 | 171A+171C | J2-2 | XT1-A | CAN\_H, J2 to terminator tap | 18 | Yellow | 4600 | 1 | 120 |   |   |   | Splice S105: 1650 + 2950 mm |
| 40 | 171A+171D | J2-2 | XD1-C | CAN\_H, J2 to diag | 18 | Yellow | 2230 | 1 | 65 |   |   |   | Splice S105: 1650 + 580 mm |
| 41 | 172A+172B | J2-3 | J3-28 | CAN\_L, J2 to controller | 18 | Green | 2280 | 1 | 66 |   |   |   | Splice S106: 1690 + 590 mm |
| 42 | 172A+172C | J2-3 | XT1-B | CAN\_L, J2 to terminator tap | 18 | Green | 4600 | 1 | 120 |   |   |   | Splice S106: 1690 + 2910 mm |
| 43 | 172A+172D | J2-3 | XD1-D | CAN\_L, J2 to diag | 18 | Green | 2310 | 1 | 67 |   |   |   | Splice S106: 1690 + 620 mm |
| 44 | 173A+173B | J2-4 | J3-29 | CAN shield, J2 to controller | 20 | Bare (drain) | 2360 | 1 | 101 |   |   |   | Splice S107: 1730 + 630 mm |
| 45 | 173A+173C | J2-4 | XT1-C | CAN shield, J2 to terminator tap | 20 | Bare (drain) | 4600 | 1 | 183 |   |   |   | Splice S107: 1730 + 2870 mm |
| 46 | 173A+173D | J2-4 | XD1-E | CAN shield, J2 to diag | 20 | Bare (drain) | 2390 | 1 | 102 |   |   |   | Splice S107: 1730 + 660 mm |
| 47 | 181 | J2-5 | J3-19 | AFSS (fire) shutdown | 20 | Violet | 1800 | 0 | 77 |   |   |   |   |
| 48 | 191 | J3-20 | XS3-B | Coolant pressure +5 V | 20 | Orange/white | 1770 | 0 | 76 |   |   |   | ECN 2614: XS3-B, not A |
| 49 | 192 | J3-21 | XS1-1 | Coolant temp signal | 20 | Tan | 1700 | 0 | 73 |   |   |   |   |
| 50 | 193 | J3-22 | XS2-1 | Charge air temp signal | 20 | Tan/white | 4280 | 0 | 168 |   |   |   |   |
| 51 | 194 | J3-23 | XS3-C | Coolant pressure signal | 20 | Tan/black | 1770 | 0 | 76 |   |   |   | ECN 2614: XS3-C, not B |
| 52 | 195A+195B | J3-24 | XS1-2 | Coolant temp return | 20 | Light blue | 1700 | 1 | 76 |   |   |   | Splice S104: 1130 + 570 mm |
| 53 | 195A+195C | J3-24 | XS2-2 | Charge air temp return | 20 | Light blue | 4280 | 1 | 171 |   |   |   | Splice S104: 1130 + 3150 mm |
| 54 | 195A+195D | J3-24 | XS3-A | Coolant pressure return | 20 | Light blue | 1770 | 1 | 79 |   |   |   | Splice S104: 1130 + 640 mm<br>ECN 2614: XS3-A, not C |
| 55 | 199 | J3-25 | J3-26 | 6-fan config loop at J3 | 20 | White/black | 150 | 0 | 16 |   |   |   |   |
| 56 | Bus bar | BAT STUD | K1-30 | Battery bus to K1 contact | - | - | - | - | 5 |   |   |   |   |

… (9 more rows in the original file)

**Sheet: 3 Isolation**

| ROSECRANS THERMAL SYSTEMS |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| TAB 3  ISOLATION |   |   |   |   |   |   |   |   |   |   |
| Setup: fuses, relays and terminator plug TP1 out. Every connector unmated. Tie RT2, RT3 and RT4 together; that is ground. Battery + is RT1. Insulation tester at 50 V DC. Ground circuits 121, 122, 161, 162 and 163 are the reference, so they have no line. |   |   |   |   |   |   |   |   |   |   |
| 3A  Circuits |   |   |   |   |   |   |   |   |   |   |
| Line | Circuit | Function | Probe at | To ground, min MΩ | Measured MΩ | To battery +, min MΩ | Measured MΩ | P/F | Initials | Remarks |
| 1 | 101 + battery bus | Battery +: stud, K1-30, K2-30, F7-1, F9-1 | RT1 | 10 |   | N/A |   |   |   |   |
| 2 | K1 output bus | K1-87 to F1-1, F2-1, F3-1 | K1-87 | 10 |   | 10 |   |   |   |   |
| 3 | K2 output bus | K2-87 to F4-1, F5-1, F6-1 | K2-87 | 10 |   | 10 |   |   |   |   |
| 4 | 111 | Fan 1 (Rad 1) +24 V, after fuse | XF1-A | 10 |   | 10 |   |   |   |   |
| 5 | 112 | Fan 2 (Rad 2) +24 V, after fuse | XF2-A | 10 |   | 10 |   |   |   |   |
| 6 | 113 | Fan 3 (Rad 3) +24 V, after fuse | XF3-A | 10 |   | 10 |   |   |   |   |
| 7 | 114 | Fan 4 (CAC 1) +24 V, after fuse | XF4-A | 10 |   | 10 |   |   |   |   |
| 8 | 115 | Fan 5 (CAC 2) +24 V, after fuse | XF5-A | 10 |   | 10 |   |   |   |   |
| 9 | 116 | Fan 6 (CAC 3) +24 V, after fuse | XF6-A | 10 |   | 10 |   |   |   |   |
| 10 | 131 | Fan 1 (Rad 1) PWM command | J3-5 | 10 |   | 10 |   |   |   |   |
| 11 | 132 | Fan 2 (Rad 2) PWM command | J3-6 | 10 |   | 10 |   |   |   |   |
| 12 | 133 | Fan 3 (Rad 3) PWM command | J3-7 | 10 |   | 10 |   |   |   |   |
| 13 | 134 | Fan 4 (CAC 1) PWM command | J3-8 | 10 |   | 10 |   |   |   |   |
| 14 | 135 | Fan 5 (CAC 2) PWM command | J3-9 | 10 |   | 10 |   |   |   |   |
| 15 | 136 | Fan 6 (CAC 3) PWM command | J3-10 | 10 |   | 10 |   |   |   |   |
| 16 | 141 | Fan 1 (Rad 1) diag feedback | J3-13 | 10 |   | 10 |   |   |   |   |
| 17 | 142 | Fan 2 (Rad 2) diag feedback | J3-14 | 10 |   | 10 |   |   |   |   |
| 18 | 143 | Fan 3 (Rad 3) diag feedback | J3-15 | 10 |   | 10 |   |   |   |   |
| 19 | 144 | Fan 4 (CAC 1) diag feedback | J3-16 | 10 |   | 10 |   |   |   |   |
| 20 | 145 | Fan 5 (CAC 2) diag feedback | J3-17 | 10 |   | 10 |   |   |   |   |
| 21 | 146 | Fan 6 (CAC 3) diag feedback | J3-30 | 10 |   | 10 |   |   |   |   |
| 3A  Circuits, continued |   |   |   |   |   |   |   |   |   |   |
| Line | Circuit | Function | Probe at | To ground, min MΩ | Measured MΩ | To battery +, min MΩ | Measured MΩ | P/F | Initials | Remarks |
| 22 | 151 | Controller battery +, after F7 | J3-1 | 10 |   | 10 |   |   |   |   |
| 23 | 152 | Diag connector +24 V, after F9 | XD1-B | 10 |   | 10 |   |   |   |   |
| 24 | 153 | Ignition in, before F8 | J2-1 | 10 |   | 10 |   |   |   |   |
| 25 | 154 (A, B, C) | Ignition, after F8 | J3-2 | 10 |   | 10 |   |   |   |   |
| 26 | 155 (A, B, C) | Door switch to relay coils | SW1-2 | 10 |   | 10 |   |   |   |   |
| 27 | 156 | K1 (Rad fan) relay driver | J3-11 | 10 |   | 10 |   |   |   |   |
| 28 | 157 | K2 (CAC fan) relay driver | J3-12 | 10 |   | 10 |   |   |   |   |
| 29 | 171 (A, B, C, D) | CAN\_H | J2-2 | 10 |   | 10 |   |   |   |   |
| 30 | 172 (A, B, C, D) | CAN\_L | J2-3 | 10 |   | 10 |   |   |   |   |
| 31 | 173 (A, B, C, D) | CAN shield | J2-4 | 10 |   | 10 |   |   |   |   |
| 32 | 181 | AFSS (fire) shutdown | J3-19 | 10 |   | 10 |   |   |   |   |
| 33 | 191 | Coolant pressure +5 V | J3-20 | 10 |   | 10 |   |   |   |   |
| 34 | 192 | Coolant temp signal | J3-21 | 10 |   | 10 |   |   |   |   |
| 35 | 193 | Charge air temp signal | J3-22 | 10 |   | 10 |   |   |   |   |
| 36 | 194 | Coolant pressure signal | J3-23 | 10 |   | 10 |   |   |   |   |
| 37 | 195 (A, B, C, D) | Sensor return | J3-24 | 10 |   | 10 |   |   |   |   |
| 38 | 199 | 6-fan config loop, J3-25 to J3-26 | J3-25 | 10 |   | 10 |   |   |   |   |
| 3B  Pairs |   |   |   |   |   |   |   |   |   |   |
| Line | Pair | Function | From | To | Min MΩ | Measured MΩ | P/F | Initials | Remarks |   |
| 1 | CAN\_H to CAN\_L | CAN data pair | J2-2 | J2-3 | 10 |   |   |   |   |   |
| 2 | CAN\_H to shield | CAN data to drain | J2-2 | J2-4 | 10 |   |   |   |   |   |
| 3 | CAN\_L to shield | CAN data to drain | J2-3 | J2-4 | 10 |   |   |   |   |   |
| 4 | 131 to 141 | Fan 1 (Rad 1) command to feedback | XF1-C | XF1-D | 10 |   |   |   |   |   |
| 5 | 132 to 142 | Fan 2 (Rad 2) command to feedback | XF2-C | XF2-D | 10 |   |   |   |   |   |
| 6 | 133 to 143 | Fan 3 (Rad 3) command to feedback | XF3-C | XF3-D | 10 |   |   |   |   |   |
| 7 | 134 to 144 | Fan 4 (CAC 1) command to feedback | XF4-C | XF4-D | 10 |   |   |   |   |   |
| 8 | 135 to 145 | Fan 5 (CAC 2) command to feedback | XF5-C | XF5-D | 10 |   |   |   |   |   |
| 9 | 136 to 146 | Fan 6 (CAC 3) command to feedback | XF6-C | XF6-D | 10 |   |   |   |   |   |
| 3C  CAN termination |   |   |   |   |   |   |   |   |   |   |
| Setup: as above, then fit terminator plug TP1 (120 Ω) to XT1. Use the DMM, not the insulation tester. The bus end terminator is not in this harness, so one 120 Ω resistor is read, not 60 Ω. Take TP1 off when done. |   |   |   |   |   |   |   |   |   |   |
| Line | Terminator fitted | Between | And | Expected Ω | Min Ω | Max Ω | Measured Ω | P/F | Initials | Remarks |
| 1 | TP1 on XT1 (A to B) | J2-2 (CAN\_H) | J2-3 (CAN\_L) | 120 | 114 | 126 |   |   |   |   |

**Sheet: 4 Power-up**

| ROSECRANS THERMAL SYSTEMS |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TAB 4  POWER-UP |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Setup: TP1 off. Fit all fuses and relays. Every other connector unmated (no controller, fans or sensors). Supply 24.0 V, limit 2 A: supply + to RT1, supply – to RT2, RT3 and RT4. Ignition is fed from supply + through a switched lead to J2-1. Black DMM lead on RT4. Expected 24: accept 23.5 to 24.5 … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Test point | Function | Wire | A exp V | A meas V | B exp V | B meas V | C exp V | C meas V | D exp V | D meas V | E exp V | E meas V | F exp V | F meas V |
| 1 | J3-1 | Controller battery +, F7 | 151 | 24 |   | 24 |   | 24 |   | 24 |   | 24 |   | 24 |   |
| 2 | XD1-B | Diag connector +24 V, F9 | 152 | 24 |   | 24 |   | 24 |   | 24 |   | 24 |   | 24 |   |
| 3 | J3-2 | Controller ignition, F8 | 154B | 0 |   | 24 |   | 24 |   | 24 |   | 24 |   | 24 |   |
| 4 | SW1-1 | Door switch in, F8 | 154C | 0 |   | 24 |   | 24 |   | 24 |   | 24 |   | 24 |   |
| 5 | SW1-2 | Door switch out | 155A | 0 |   | 0 |   | 24 |   | 24 |   | 24 |   | 0 |   |
| 6 | J3-11 | K1 driver, through K1 coil | 156 | 0 |   | 0 |   | 24 |   | 0 |   | 24 |   | 0 |   |
| 7 | J3-12 | K2 driver, through K2 coil | 157 | 0 |   | 0 |   | 24 |   | 24 |   | 0 |   | 0 |   |
| 8 | XF1-A | Fan 1 (Rad 1) +24 V, K1, F1 | 111 | 0 |   | 0 |   | 0 |   | 24 |   | 0 |   | 0 |   |
| 9 | XF2-A | Fan 2 (Rad 2) +24 V, K1, F2 | 112 | 0 |   | 0 |   | 0 |   | 24 |   | 0 |   | 0 |   |
| 10 | XF3-A | Fan 3 (Rad 3) +24 V, K1, F3 | 113 | 0 |   | 0 |   | 0 |   | 24 |   | 0 |   | 0 |   |
| 11 | XF4-A | Fan 4 (CAC 1) +24 V, K2, F4 | 114 | 0 |   | 0 |   | 0 |   | 0 |   | 24 |   | 0 |   |
| 12 | XF5-A | Fan 5 (CAC 2) +24 V, K2, F5 | 115 | 0 |   | 0 |   | 0 |   | 0 |   | 24 |   | 0 |   |
| 13 | XF6-A | Fan 6 (CAC 3) +24 V, K2, F6 | 116 | 0 |   | 0 |   | 0 |   | 0 |   | 24 |   | 0 |   |
| States A to F, from ES-0417 section 7. Take the states in order, A first. Use fused jumper leads, 1 A. Read a jumpered cavity with its jumper in place. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| State | Ignition lead to J2-1 |   | Door switch connector SW1 |   |   |   |   | Relay driver cavities at J3 |   |   |   |   |   |   |   |
| A | Off |   | SW1-1 and SW1-2 open |   |   |   |   | J3-11 open, J3-12 open |   |   |   |   |   |   |   |
| B | On |   | SW1-1 and SW1-2 open |   |   |   |   | J3-11 open, J3-12 open |   |   |   |   |   |   |   |
| C | On |   | Jumper SW1-1 to SW1-2 |   |   |   |   | J3-11 open, J3-12 open |   |   |   |   |   |   |   |
| D | On |   | Jumper SW1-1 to SW1-2 |   |   |   |   | Jumper J3-11 to ground (RT4), J3-12 open |   |   |   |   |   |   |   |
| E | On |   | Jumper SW1-1 to SW1-2 |   |   |   |   | Take the J3-11 jumper off, then jumper J3-12 to ground (RT4) |   |   |   |   |   |   |   |
| F | On |   | Take the SW1 jumper off, open |   |   |   |   | Jumper J3-11 and J3-12 both to ground (RT4) |   |   |   |   |   |   |   |

… (more columns in the original file)
