# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AFE-220\_RevD\_lot\_2616\_test.csv

[Open the file](inputs/AFE-220_RevD_lot_2616_test.csv) · CSV table, 1 KB

| serial | test\_date | operator | C13\_nF | C14\_nF | C15\_nF | RC\_method | R11\_kohm | R12\_kohm | gain\_at\_1mV | offset\_uV\_RTI | noise\_uVpp\_RTI\_shorted | result | allocated |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2601 | 2026-05-14 | EL | 99.1 | 9.87 | 9.91 | first article / LCR | 4.988 | 4.991 | 494.8 | 6 | 1.1 | PASS | shop |
| 2602 | 2026-05-14 | EL | 101.4 | 10.12 | 10.01 | first article / LCR | 4.992 | 4.989 | 495.0 | -3 | 1.5 | PASS | Site 3 |
| 2603 | 2026-05-14 | EL | 98.6 | 9.58 | 10.19 | first article / LCR | 4.989 | 4.988 | 495.1 | -3 | 1.1 | PASS | Site 7 |
| 2604 | 2026-07-01 | ICT-1 | P | P | P | ICT, in tolerance | 4.990 | 4.989 | 494.8 | 1 | 1.4 | PASS | Site 1 |
| 2605 | 2026-07-01 | ICT-1 | P | P | P | ICT, in tolerance | 4.988 | 4.991 | 495.4 | -7 | 1.5 | PASS | Site 2 |
| 2606 | 2026-07-01 | ICT-1 | P | P | P | ICT, in tolerance | 4.992 | 4.990 | 494.7 | -25 | 1.1 | PASS | Site 4 |
| 2607 | 2026-07-01 | ICT-1 | P | P | P | ICT, in tolerance | 4.989 | 4.991 | 495.3 | 3 | 1.1 | PASS | Site 5 |
| 2608 | 2026-07-01 | ICT-1 | P | P | P | ICT, in tolerance | 4.992 | 4.989 | 495.3 | 24 | 1.6 | PASS | Site 6 |
| 2609 | 2026-07-01 | ICT-1 | P | P | P | ICT, in tolerance | 4.990 | 4.990 | 495.0 | 3 | 1.5 | PASS | Site 8 |
| 2610 | 2026-07-01 | ICT-1 | P | P | P | ICT, in tolerance | 4.989 | 4.990 | 494.9 | 3 | 1.2 | PASS | Site 9 |
| 2611 | 2026-07-01 | ICT-1 | P | P | P | ICT, in tolerance | 4.990 | 4.990 | 495.1 | -5 | 1.0 | PASS | Site 10 |
| 2612 | 2026-07-01 | ICT-1 | P | P | P | ICT, in tolerance | 4.987 | 4.989 | 495.0 | 9 | 1.3 | PASS | Site 11 |
| 2613 | 2026-07-01 | ICT-1 | P | P | P | ICT, in tolerance | 4.989 | 4.989 | 495.4 | -7 | 1.4 | PASS | Site 12 |
| 2614 | 2026-07-01 | ICT-1 | P | P | P | ICT, in tolerance | 4.989 | 4.990 | 494.9 | 1 | 1.4 | PASS | spare |

## ECO-1187\_AFE-220\_RevD.pdf

[Open the file](inputs/ECO-1187_AFE-220_RevD.pdf) · PDF, 40 KB

```
--- page 1 of 3 ---
Engineering change order ECO-1187
Table Rock Grading Systems, Inc.    Assembly AFE-220, load-cell front end    Rev C to Rev D    Project PRJ-2291    Raised 22 April 2026, E. Lindqvist
Ref
Rev C part
Rev D part
Note
C14, C15
1 nF, C0G, ±5%, 50 V, 0603 (31-0102-C)
10 nF, X7R, ±10%, 50 V, 0603 (31-0103-X)
Line to AGND, each side
C13
Not fitted
100 nF, X7R, ±10%, 50 V, 0805 (31-0104-X)
Across the pair. 10 x C14 ratio kept
R18
249 ohm, 0.1%, 25 ppm (30-2490-A)
100 ohm, 0.1%, 25 ppm (30-1000-A)
Gain set, U3. Gain = 1 + 49.4k / R18
R11, R12
4.99k, 0.1%, 25 ppm
No change
U3, U5
AD620B, 16-bit ADC ±5 V
No change
Artwork
220-03
220-03, no change
Uses existing pads. C13 pads already on
the board
Reduce drive interference in E readings. Pole moved from 32 kHz to 152 Hz between the lines.
Reason
AFE_GAIN in the site file changes from 199.4 to 495. Works with firmware 4.2 and 4.3.
Effect on other units
First articles 2601, 2602, 2603: capacitors measured on the LCR bridge. Balance of lot 2616 (2604 to 2614): in-circuit test to BOM
tolerance, gain, offset, noise with inputs shorted.
Test
Good for use. Not recalled. Field stock: one at each site in service, four spares in Medford.
Rev C boards
Released for pilot 29 May 2026 (M. Butler). Release for general use waits on PRJ-2291 closeout.
Status
ECO-1187   sheet 1 of 3

--- page 2 of 3 ---
J-BOX ON MACHINE FRAME
AFE-220 IN CONTROL CABINET
350 ohm
2 mV/V
EXC REG  +10.0 V
FRAME
SIG+
SIG−
CELL CABLE
OLD OR 88-2291
J4-3
J4-4
R11
4.99k 0.1%
R12
4.99k 0.1%
AGND
C14
1 nF C0G
±5%
C15
1 nF C0G
±5%
AGND
C13
not fitted
U3
AD620B
+
−
R18
249 ohm 0.1%
gain = 1 + 49.4k/R18 = 199.4
TP7
U5
16-bit ADC
±5 V
CONV from encoder,
1 per 0.500 in.
Supplies, decoupling and shield terminations not shown. AGND is tied to the cabinet ground bar at J1.
AFE-220  load-cell front end, input section
Table Rock Grading Systems, Inc., Medford, Oregon
Drawing 220-SCH-1    Rev C    11 Nov 2021
Drawn E. Lindqvist      ECO-1187 sheet 2 of 3

--- page 3 of 3 ---
J-BOX ON MACHINE FRAME
AFE-220 IN CONTROL CABINET
350 ohm
2 mV/V
EXC REG  +10.0 V
FRAME
SIG+
SIG−
CELL CABLE
88-2291
J4-3
J4-4
R11
4.99k 0.1%
R12
4.99k 0.1%
AGND
C14
10 nF X7R
±10%
C15
10 nF X7R
±10%
AGND
C13
100 nF X7R
±10%
U3
AD620B
+
−
R18
100 ohm 0.1%
gain = 1 + 49.4k/R18 = 495
TP7
U5
16-bit ADC
±5 V
CONV from encoder,
1 per 0.500 in.
Supplies, decoupling and shield terminations not shown. AGND is tied to the cabinet ground bar at J1.
AFE-220  load-cell front end, input section
Table Rock Grading Systems, Inc., Medford, Oregon
Drawing 220-SCH-1    Rev D    22 Apr 2026
Drawn E. Lindqvist      ECO-1187 sheet 3 of 3
```

## FW\_Riddle\_June\_numbers.eml

[Open the file](inputs/FW_Riddle_June_numbers.eml) · email, 2 KB

```
From: Diane Sandoval <dsandoval@tablerockgrading.com>
To: Martha Butler <mbutler@tablerockgrading.com>
Cc: Michael Mitchell <mmitchell@tablerockgrading.com>
Date: Fri, 17 Jul 2026 14:52:10 -0700
Subject: FW: Riddle June numbers

Martha,

Ron's note below for the closeout file, and I have put the weekly downgrade
totals for all twelve in the project folder. Superior (site 12) called again
this morning. They want a date.

Diane

-----Original Message-----
From: Michael Mitchell
Sent: Thursday, July 16, 2026 4:20 PM
To: Diane Sandoval
Subject: RE: Riddle June numbers

Great result. I have told Superior and Sweet Home they are first in line in
August. Can we quote the 71% in the dealer letter?

Michael

-----Original Message-----
From: Ronald Howell [mailto:rhowell@umpquaforks.com]
Sent: Wednesday, July 15, 2026 7:05 AM
To: Diane Sandoval
Subject: Riddle June numbers

Diane,

Very happy with the tester since Roy was here. Uptick in 1.8E recovery is
worth about $31,000 a month to us at current spreads. Same woods, same Doug
fir mix, same settings as the spring, so it is the machine.

Only other thing to report is the chain. The visual graders are kicking out
more knotty 1.8E than they used to, 40 or so a shift since about the middle
of June. I have put a new man on with them and we will see.

We have shipped all of June and the first week of July.

Ron Howell
Quality Control, Umpqua Forks Lumber
```

## P1\_reference\_pieces\_June.xlsx

[Open the file](inputs/P1_reference_pieces_June.xlsx) · Excel workbook, 160 KB

**Sheet: Results**

| Umpqua Forks Lumber, Riddle OR  -  reference pieces, TR-48 s/n 0317 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 60 pcs 2x4 DF-L, pulled from the 1.8E run by mill QC 4 June 2026, weighted toward knotty pieces. 12.6% avg MC. Grade run 1.8E: low-point limit 1.48, average limit 1.80. |   |   |   |   |   |   |   |   |   |   |   |
| Static: R. Howell, QC bench, centre load on 48 in. span, flatwise, same face up. Low-point = lowest of readings taken every 4 in. and then every 1 in. about the lowest. E in million psi. |   |   |   |   |   |   |   |   |   |   |   |
| Pass 1: 5 June, as found (old cable, Rev C, fw 4.2). Pass 2: 10 June (kit 88-2291, Rev D s/n 2602, fw 4.3). Same feed end, 1,200 ft/min set. |   |   |   |   |   |   |   |   |   |   |   |
| Piece | Length, ft | Readings per pass | Static avg E | Static low-point E | Low-point location, in. from lead end | Pass 1 avg E | Pass 1 low-point E | Pass 1 result | Pass 2 avg E | Pass 2 low-point E | Pass 2 result |
| RB-01 | 16 | 289 | 1.86 | 1.56 | 86 | 1.859 | 1.419 | LP DOWN | 1.857 | 1.619 | PASS |
| RB-02 | 12 | 193 | 2.08 | 1.89 | 55 | 2.088 | 1.69 | PASS | 2.095 | 1.93 | PASS |
| RB-03 | 14 | 241 | 2.08 | 1.78 | 114 | 2.068 | 1.578 | PASS | 2.054 | 1.823 | PASS |
| RB-04 | 14 | 241 | 2.09 | 1.33 | 54 | 2.091 | 1.157 | LP DOWN | 2.075 | 1.446 | LP DOWN |
| RB-05 | 14 | 241 | 1.95 | 1.32 | 62 | 1.957 | 1.161 | LP DOWN | 1.937 | 1.42 | LP DOWN |
| RB-06 | 14 | 241 | 2.04 | 1.32 | 56 | 2.029 | 1.132 | LP DOWN | 1.995 | 1.42 | LP DOWN |
| RB-07 | 14 | 241 | 2.09 | 1.35 | 104 | 2.103 | 1.158 | LP DOWN | 2.092 | 1.495 | PASS |
| RB-08 | 12 | 193 | 1.86 | 1.67 | 84 | 1.873 | 1.462 | LP DOWN | 1.853 | 1.688 | PASS |
| RB-09 | 16 | 289 | 2.05 | 1.17 | 41 | 2.061 | 0.969 | LP DOWN | 2.061 | 1.259 | LP DOWN |
| RB-10 | 16 | 289 | 1.96 | 1.16 | 65 | 1.961 | 0.965 | LP DOWN | 1.944 | 1.279 | LP DOWN |
| RB-11 | 14 | 241 | 1.94 | 1.84 | 95 | 1.938 | 1.631 | PASS | 1.93 | 1.846 | PASS |
| RB-12 | 12 | 193 | 1.96 | 1.65 | 57 | 1.955 | 1.46 | LP DOWN | 1.931 | 1.688 | PASS |
| RB-13 | 12 | 193 | 2.07 | 1.26 | 79 | 2.077 | 1.098 | LP DOWN | 2.018 | 1.394 | LP DOWN |
| RB-14 | 14 | 241 | 2.03 | 1.89 | 100 | 2.03 | 1.752 | PASS | 2.023 | 1.92 | PASS |
| RB-15 | 14 | 241 | 1.95 | 1.64 | 42 | 1.954 | 1.477 | LP DOWN | 1.953 | 1.694 | PASS |
| RB-16 | 12 | 193 | 2.03 | 1.74 | 76 | 2.04 | 1.548 | PASS | 2.016 | 1.798 | PASS |
| RB-17 | 16 | 289 | 1.9 | 1.66 | 145 | 1.891 | 1.467 | LP DOWN | 1.895 | 1.71 | PASS |
| RB-18 | 16 | 289 | 1.89 | 1.63 | 109 | 1.873 | 1.437 | LP DOWN | 1.862 | 1.676 | PASS |
| RB-19 | 14 | 241 | 1.92 | 1.89 | 56 | 1.918 | 1.681 | PASS | 1.917 | 1.89 | PASS |
| RB-20 | 14 | 241 | 2.01 | 1.4 | 126 | 2.021 | 1.206 | LP DOWN | 2.013 | 1.493 | PASS |
| RB-21 | 14 | 241 | 2.12 | 1.37 | 86 | 2.132 | 1.183 | LP DOWN | 2.108 | 1.511 | PASS |
| RB-22 | 16 | 289 | 1.86 | 1.61 | 120 | 1.853 | 1.428 | LP DOWN | 1.84 | 1.659 | PASS |
| RB-23 | 16 | 289 | 1.93 | 1.64 | 93 | 1.927 | 1.461 | LP DOWN | 1.922 | 1.706 | PASS |
| RB-24 | 14 | 241 | 1.94 | 1.61 | 101 | 1.943 | 1.489 | PASS | 1.922 | 1.661 | PASS |
| RB-25 | 14 | 241 | 2.01 | 1.39 | 68 | 2.006 | 1.192 | LP DOWN | 1.987 | 1.51 | PASS |
| RB-26 | 14 | 241 | 1.86 | 1.63 | 120 | 1.862 | 1.449 | LP DOWN | 1.857 | 1.666 | PASS |
| RB-27 | 12 | 193 | 1.89 | 1.65 | 40 | 1.896 | 1.458 | LP DOWN | 1.906 | 1.69 | PASS |
| RB-28 | 12 | 193 | 2.07 | 1.4 | 89 | 2.082 | 1.223 | LP DOWN | 2.055 | 1.51 | PASS |
| RB-29 | 16 | 289 | 2.17 | 1.42 | 63 | 2.175 | 1.224 | LP DOWN | 2.158 | 1.548 | PASS |
| RB-30 | 14 | 241 | 2.14 | 1.66 | 71 | 2.142 | 1.473 | LP DOWN | 2.118 | 1.742 | PASS |
| RB-31 | 14 | 241 | 1.95 | 1.89 | 24 | 1.96 | 1.7 | PASS | 1.958 | 1.917 | PASS |
| RB-32 | 16 | 289 | 2.01 | 1.67 | 60 | 2.014 | 1.482 | PASS | 2.004 | 1.733 | PASS |
| RB-33 | 16 | 289 | 1.93 | 1.21 | 91 | 1.934 | 1.019 | LP DOWN | 1.919 | 1.299 | LP DOWN |
| RB-34 | 14 | 241 | 1.86 | 1.81 | 108 | 1.863 | 1.616 | PASS | 1.86 | 1.815 | PASS |
| RB-35 | 12 | 193 | 2.03 | 1.95 | 23 | 2.043 | 1.748 | PASS | 2.045 | 1.98 | PASS |
| RB-36 | 14 | 241 | 1.99 | 1.23 | 54 | 1.987 | 1.043 | LP DOWN | 1.978 | 1.368 | LP DOWN |
| RB-37 | 14 | 241 | 1.87 | 1.82 | 84 | 1.875 | 1.615 | PASS | 1.874 | 1.819 | PASS |
| RB-38 | 16 | 289 | 1.99 | 1.73 | 85 | 1.98 | 1.539 | PASS | 1.969 | 1.764 | PASS |
| RB-39 | 16 | 289 | 1.88 | 1.6 | 55 | 1.893 | 1.387 | LP DOWN | 1.895 | 1.648 | PASS |
| RB-40 | 16 | 289 | 2.13 | 1.77 | 48 | 2.138 | 1.569 | PASS | 2.142 | 1.821 | PASS |
| RB-41 | 16 | 289 | 1.87 | 1.66 | 101 | 1.873 | 1.448 | LP DOWN | 1.875 | 1.706 | PASS |
| RB-42 | 16 | 289 | 1.91 | 1.66 | 57 | 1.893 | 1.448 | LP DOWN | 1.887 | 1.697 | PASS |
| RB-43 | 14 | 241 | 2.11 | 1.27 | 80 | 2.109 | 1.091 | LP DOWN | 2.075 | 1.412 | LP DOWN |
| RB-44 | 16 | 289 | 2.15 | 1.28 | 60 | 2.156 | 1.129 | LP DOWN | 2.136 | 1.424 | LP DOWN |
| RB-45 | 16 | 289 | 2.03 | 1.27 | 154 | 2.026 | 1.08 | LP DOWN | 2.035 | 1.378 | LP DOWN |
| RB-46 | 16 | 289 | 1.9 | 1.61 | 113 | 1.908 | 1.406 | LP DOWN | 1.893 | 1.657 | PASS |
| RB-47 | 14 | 241 | 2.13 | 1.3 | 91 | 2.127 | 1.095 | LP DOWN | 2.103 | 1.426 | LP DOWN |
| RB-48 | 12 | 193 | 2.12 | 1.39 | 84 | 2.122 | 1.203 | LP DOWN | 2.075 | 1.502 | PASS |
| RB-49 | 16 | 289 | 1.93 | 1.63 | 154 | 1.941 | 1.445 | LP DOWN | 1.948 | 1.666 | PASS |
| RB-50 | 12 | 193 | 2.05 | 1.33 | 86 | 2.047 | 1.142 | LP DOWN | 2.003 | 1.45 | LP DOWN |
| RB-51 | 14 | 241 | 2.04 | 1.74 | 51 | 2.05 | 1.551 | PASS | 2.038 | 1.795 | PASS |
| RB-52 | 12 | 193 | 2.08 | 1.41 | 103 | 2.091 | 1.218 | LP DOWN | 2.083 | 1.529 | PASS |
| RB-53 | 12 | 193 | 2.02 | 1.37 | 99 | 2.022 | 1.202 | LP DOWN | 2.009 | 1.474 | LP DOWN |
| RB-54 | 12 | 193 | 1.89 | 1.65 | 104 | 1.885 | 1.456 | LP DOWN | 1.888 | 1.701 | PASS |
| RB-55 | 16 | 289 | 2.09 | 1.88 | 123 | 2.084 | 1.651 | PASS | 2.085 | 1.896 | PASS |

… (5 more rows in the original file)

**Sheet: Logger\_pass1**

| Service logger export, ADC counts, tare removed. Board Rev C. One column per piece, one row per encoder trigger. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Reading | RB-01 | RB-02 | RB-03 | RB-04 | RB-05 | RB-06 | RB-07 | RB-08 | RB-09 | RB-10 | RB-11 | RB-12 | RB-13 | RB-14 | RB-15 |
| 1 | 3351 | 3310 | 3343 | 4078 | 3808 | 4026 | 3638 | 3635 | 3155 | 3472 | 3245 | 3147 | 3866 | 3951 | 3144 |
| 2 | 2877 | 3837 | 3685 | 3646 | 3417 | 3482 | 3331 | 3003 | 3735 | 3231 | 3711 | 3808 | 4072 | 3352 | 3603 |
| 3 | 3418 | 3474 | 3973 | 3463 | 3199 | 3788 | 3828 | 3629 | 3178 | 3763 | 3065 | 3198 | 3499 | 3592 | 3046 |
| 4 | 3338 | 3184 | 3453 | 3907 | 3777 | 4126 | 3941 | 3196 | 3233 | 3700 | 3653 | 3620 | 4010 | 3932 | 3173 |
| 5 | 2876 | 3731 | 3451 | 4099 | 3511 | 3587 | 3413 | 3298 | 3547 | 3209 | 3337 | 3443 | 3939 | 3331 | 3586 |
| 6 | 3429 | 3655 | 3970 | 3682 | 3149 | 3595 | 3524 | 3553 | 2882 | 3542 | 3264 | 3331 | 3509 | 3565 | 2983 |
| 7 | 3334 | 3163 | 3660 | 3452 | 3703 | 4121 | 4005 | 3019 | 3354 | 3855 | 3713 | 3722 | 4112 | 3905 | 3182 |
| 8 | 2889 | 3558 | 3314 | 3869 | 3584 | 3756 | 3702 | 3661 | 3165 | 3348 | 3077 | 3139 | 3790 | 3309 | 3519 |
| 9 | 3457 | 3765 | 3807 | 4122 | 3120 | 3477 | 3363 | 3074 | 2785 | 3319 | 3664 | 3808 | 3595 | 3543 | 2927 |
| 10 | 3333 | 3215 | 3874 | 3683 | 3656 | 4048 | 3819 | 3434 | 3353 | 3857 | 3346 | 3186 | 4171 | 3890 | 3183 |
| 11 | 2890 | 3347 | 3339 | 3442 | 3656 | 3927 | 3986 | 3397 | 2726 | 3558 | 3280 | 3625 | 3650 | 3290 | 3463 |
| 12 | 3456 | 3818 | 3568 | 3841 | 3129 | 3459 | 3457 | 3089 | 2851 | 3200 | 3704 | 3442 | 3721 | 3515 | 2858 |
| 13 | 3329 | 3362 | 3967 | 4113 | 3574 | 3883 | 3519 | 3650 | 3088 | 3684 | 3077 | 3327 | 4143 | 3861 | 3197 |
| 14 | 2901 | 3193 | 3478 | 3708 | 3715 | 4050 | 4024 | 2993 | 2434 | 3776 | 3673 | 3725 | 3538 | 3270 | 3406 |
| 15 | 3469 | 3752 | 3348 | 3423 | 3152 | 3494 | 3772 | 3548 | 2962 | 3241 | 3320 | 3126 | 3872 | 3487 | 2816 |
| 16 | 3330 | 3545 | 3906 | 3795 | 3483 | 3686 | 3365 | 3246 | 2676 | 3461 | 3296 | 3789 | 4054 | 3830 | 3175 |
| 17 | 2898 | 3125 | 3716 | 4062 | 3755 | 4119 | 3815 | 3184 | 2386 | 3875 | 3686 | 3174 | 3477 | 3251 | 3322 |
| 18 | 3482 | 3605 | 3269 | 3669 | 3181 | 3612 | 4025 | 3564 | 2907 | 3415 | 3083 | 3605 | 4013 | 3462 | 2726 |
| 19 | 3327 | 3677 | 3710 | 3365 | 3391 | 3529 | 3501 | 2961 | 2272 | 3250 | 3694 | 3422 | 3920 | 3823 | 3180 |
| 20 | 2920 | 3141 | 3895 | 3706 | 3788 | 4056 | 3529 | 3612 | 2470 | 3794 | 3296 | 3274 | 3511 | 3231 | 3245 |
| 21 | 3489 | 3414 | 3343 | 3997 | 3247 | 3779 | 4041 | 3100 | 2628 | 3657 | 3331 | 3697 | 4116 | 3435 | 2683 |
| 22 | 3318 | 3764 | 3446 | 3614 | 3304 | 3406 | 3826 | 3321 | 2023 | 3194 | 3691 | 3084 | 3776 | 3803 | 3152 |
| 23 | 2927 | 3236 | 3933 | 3259 | 3796 | 3912 | 3386 | 3449 | 2565 | 3604 | 3085 | 3749 | 3587 | 3220 | 3139 |
| 24 | 3515 | 3222 | 3531 | 3592 | 3303 | 3894 | 3813 | 2997 | 2219 | 3835 | 3707 | 3127 | 4155 | 3423 | 2607 |
| 25 | 3308 | 3770 | 3288 | 3885 | 3226 | 3364 | 4081 | 3595 | 2017 | 3290 | 3279 | 3546 | 3628 | 3782 | 3123 |
| 26 | 2934 | 3408 | 3822 | 3523 | 3778 | 3714 | 3567 | 2979 | 2510 | 3381 | 3346 | 3387 | 3724 | 3215 | 3044 |
| 27 | 3509 | 3087 | 3769 | 3143 | 3378 | 3950 | 3536 | 3438 | 1864 | 3865 | 3669 | 3226 | 4131 | 3408 | 2553 |
| 28 | 3305 | 3626 | 3254 | 3434 | 3165 | 3383 | 4061 | 3280 | 2150 | 3500 | 3088 | 3624 | 3536 | 3777 | 3098 |
| 29 | 2937 | 3560 | 3593 | 3753 | 3744 | 3461 | 3884 | 3066 | 2249 | 3212 | 3721 | 3014 | 3892 | 3191 | 2935 |
| 30 | 3516 | 3067 | 3918 | 3393 | 3450 | 3902 | 3423 | 3563 | 1707 | 3739 | 3276 | 3675 | 4051 | 3402 | 2507 |
| 31 | 3301 | 3449 | 3381 | 2994 | 3106 | 3448 | 3818 | 2911 | 2314 | 3730 | 3352 | 3069 | 3487 | 3755 | 3092 |
| 32 | 2945 | 3674 | 3366 | 3249 | 3653 | 3228 | 4107 | 3511 | 1919 | 3217 | 3643 | 3465 | 4021 | 3176 | 2852 |
| 33 | 3527 | 3117 | 3893 | 3588 | 3516 | 3760 | 3629 | 3135 | 1813 | 3515 | 3072 | 3306 | 3904 | 3386 | 2488 |
| 34 | 3295 | 3232 | 3617 | 3250 | 3067 | 3528 | 3529 | 3169 | 2284 | 3852 | 3727 | 3125 | 3503 | 3758 | 3057 |
| 35 | 2948 | 3709 | 3244 | 2831 | 3567 | 3060 | 4073 | 3475 | 1656 | 3352 | 3246 | 3518 | 4127 | 3176 | 2773 |
| 36 | 3535 | 3248 | 3734 | 3071 | 3547 | 3532 | 3951 | 2915 | 2053 | 3282 | 3355 | 2904 | 3751 | 3388 | 2475 |
| 37 | 3277 | 3067 | 3832 | 3427 | 3006 | 3572 | 3469 | 3575 | 2090 | 3809 | 3626 | 3560 | 3602 | 3761 | 3047 |
| 38 | 2962 | 3616 | 3281 | 3110 | 3447 | 2988 | 3800 | 2999 | 1623 | 3570 | 3067 | 2945 | 4153 | 3178 | 2703 |
| 39 | 3557 | 3405 | 3501 | 2648 | 3561 | 3230 | 4149 | 3306 | 2279 | 3159 | 3716 | 3340 | 3609 | 3382 | 2485 |
| 40 | 3285 | 2968 | 3915 | 2855 | 2989 | 3557 | 3680 | 3350 | 1846 | 3614 | 3217 | 3179 | 3739 | 3770 | 3073 |
| 41 | 2950 | 3446 | 3461 | 3211 | 3295 | 2981 | 3551 | 2964 | 1863 | 3730 | 3373 | 2995 | 4110 | 3178 | 2681 |
| 42 | 3567 | 3548 | 3313 | 2927 | 3558 | 2936 | 4082 | 3544 | 2319 | 3167 | 3610 | 3398 | 3513 | 3387 | 2550 |
| 43 | 3265 | 2975 | 3850 | 2471 | 2947 | 3416 | 3998 | 2914 | 1703 | 3326 | 3060 | 2780 | 3894 | 3760 | 3122 |
| 44 | 2969 | 3242 | 3695 | 2644 | 3147 | 3022 | 3506 | 3420 | 2204 | 3752 | 3707 | 3427 | 4031 | 3191 | 2663 |
| 45 | 3561 | 3592 | 3243 | 3029 | 3494 | 2684 | 3809 | 3202 | 2196 | 3295 | 3203 | 2792 | 3477 | 3389 | 2611 |
| 46 | 3267 | 3071 | 3662 | 2781 | 2926 | 3203 | 4178 | 3094 | 1835 | 3067 | 3382 | 3179 | 4027 | 3765 | 3166 |
| 47 | 2962 | 3024 | 3865 | 2303 | 2965 | 3032 | 3733 | 3507 | 2486 | 3577 | 3596 | 3033 | 3898 | 3184 | 2678 |
| 48 | 3571 | 3548 | 3327 | 2440 | 3427 | 2524 | 3550 | 2871 | 2037 | 3435 | 3044 | 2842 | 3504 | 3388 | 2703 |
| 49 | 3262 | 3216 | 3441 | 2830 | 2912 | 2902 | 4090 | 3516 | 2169 | 2938 | 3687 | 3266 | 4121 | 3781 | 3212 |
| 50 | 2981 | 2895 | 3927 | 2613 | 2810 | 3043 | 4059 | 3057 | 2592 | 3256 | 3158 | 2618 | 3725 | 3201 | 2689 |
| 51 | 3571 | 3416 | 3549 | 2141 | 3324 | 2434 | 3553 | 3217 | 2001 | 3504 | 3375 | 3260 | 3598 | 3400 | 2793 |
| 52 | 3255 | 3346 | 3268 | 2256 | 2885 | 2591 | 3795 | 3408 | 2574 | 2945 | 3546 | 2659 | 4139 | 3783 | 3272 |
| 53 | 2986 | 2831 | 3804 | 2673 | 2666 | 2968 | 4204 | 2910 | 2482 | 2912 | 3033 | 3029 | 3592 | 3198 | 2731 |
| 54 | 3563 | 3208 | 3755 | 2488 | 3191 | 2445 | 3800 | 3572 | 2213 | 3408 | 3680 | 2895 | 3732 | 3394 | 2898 |
| 55 | 3233 | 3464 | 3268 | 2014 | 2851 | 2308 | 3577 | 2958 | 2867 | 3029 | 3136 | 2695 | 4100 | 3796 | 3306 |
| 56 | 2998 | 2903 | 3595 | 2126 | 2496 | 2812 | 4082 | 3349 | 2382 | 2664 | 3374 | 3125 | 3479 | 3196 | 2742 |
| 57 | 3596 | 2997 | 3911 | 2553 | 3036 | 2491 | 4102 | 3274 | 2615 | 3126 | 3523 | 2501 | 3885 | 3398 | 2981 |
| 58 | 3233 | 3478 | 3403 | 2405 | 2839 | 2110 | 3596 | 2999 | 2966 | 3127 | 3041 | 3170 | 4014 | 3785 | 3353 |

… (231 more rows and more columns in the original file)

**Sheet: Logger\_pass2**

| Service logger export, ADC counts, tare removed. Board Rev D. One column per piece, one row per encoder trigger. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Reading | RB-01 | RB-02 | RB-03 | RB-04 | RB-05 | RB-06 | RB-07 | RB-08 | RB-09 | RB-10 | RB-11 | RB-12 | RB-13 | RB-14 | RB-15 |
| 1 | 7956 | 8735 | 9060 | 9394 | 8614 | 9412 | 9114 | 8304 | 8537 | 8811 | 8446 | 8588 | 9482 | 9074 | 8153 |
| 2 | 7977 | 8722 | 9096 | 9377 | 8627 | 9430 | 9130 | 8295 | 8429 | 8795 | 8439 | 8599 | 9462 | 9068 | 8130 |
| 3 | 7989 | 8728 | 9092 | 9407 | 8625 | 9372 | 9115 | 8270 | 8303 | 8781 | 8477 | 8617 | 9457 | 9053 | 8127 |
| 4 | 8007 | 8723 | 9030 | 9413 | 8602 | 9376 | 9128 | 8290 | 8216 | 8792 | 8457 | 8611 | 9479 | 9016 | 8049 |
| 5 | 8009 | 8710 | 9051 | 9411 | 8614 | 9407 | 9179 | 8302 | 8091 | 8801 | 8461 | 8640 | 9464 | 9012 | 8070 |
| 6 | 8023 | 8711 | 9038 | 9410 | 8584 | 9411 | 9158 | 8288 | 7967 | 8791 | 8486 | 8605 | 9455 | 8990 | 8047 |
| 7 | 7986 | 8693 | 9051 | 9436 | 8622 | 9419 | 9157 | 8242 | 7826 | 8760 | 8468 | 8593 | 9494 | 8957 | 7989 |
| 8 | 8008 | 8712 | 9014 | 9413 | 8602 | 9408 | 9149 | 8255 | 7713 | 8774 | 8470 | 8581 | 9482 | 8923 | 7970 |
| 9 | 7988 | 8690 | 9016 | 9414 | 8601 | 9391 | 9174 | 8251 | 7556 | 8786 | 8490 | 8594 | 9449 | 8944 | 7955 |
| 10 | 8027 | 8671 | 9001 | 9441 | 8607 | 9407 | 9186 | 8241 | 7472 | 8799 | 8483 | 8611 | 9467 | 8904 | 7901 |
| 11 | 8049 | 8660 | 9001 | 9391 | 8594 | 9400 | 9184 | 8249 | 7311 | 8776 | 8494 | 8599 | 9469 | 8860 | 7866 |
| 12 | 8029 | 8634 | 9005 | 9406 | 8577 | 9376 | 9201 | 8280 | 7153 | 8783 | 8483 | 8588 | 9448 | 8865 | 7857 |
| 13 | 8021 | 8649 | 8983 | 9385 | 8590 | 9383 | 9225 | 8236 | 7001 | 8770 | 8501 | 8583 | 9484 | 8810 | 7798 |
| 14 | 8035 | 8667 | 8975 | 9378 | 8559 | 9403 | 9211 | 8223 | 6882 | 8813 | 8465 | 8557 | 9458 | 8808 | 7776 |
| 15 | 8024 | 8659 | 8992 | 9334 | 8594 | 9400 | 9229 | 8191 | 6741 | 8842 | 8500 | 8608 | 9476 | 8804 | 7726 |
| 16 | 8021 | 8627 | 8951 | 9282 | 8593 | 9401 | 9241 | 8199 | 6603 | 8800 | 8511 | 8593 | 9494 | 8775 | 7705 |
| 17 | 8042 | 8634 | 8963 | 9285 | 8607 | 9328 | 9273 | 8214 | 6498 | 8790 | 8478 | 8570 | 9479 | 8751 | 7636 |
| 18 | 8052 | 8634 | 8948 | 9240 | 8575 | 9342 | 9239 | 8158 | 6355 | 8805 | 8479 | 8542 | 9462 | 8714 | 7592 |
| 19 | 8042 | 8619 | 8937 | 9219 | 8579 | 9314 | 9246 | 8155 | 6211 | 8799 | 8503 | 8520 | 9426 | 8689 | 7586 |
| 20 | 8033 | 8615 | 8909 | 9169 | 8582 | 9293 | 9256 | 8175 | 6095 | 8791 | 8508 | 8522 | 9461 | 8706 | 7532 |
| 21 | 8070 | 8566 | 8921 | 9118 | 8568 | 9241 | 9299 | 8150 | 5976 | 8748 | 8497 | 8505 | 9465 | 8664 | 7486 |
| 22 | 8054 | 8591 | 8916 | 9047 | 8561 | 9242 | 9329 | 8163 | 5851 | 8782 | 8511 | 8484 | 9447 | 8698 | 7399 |
| 23 | 8066 | 8567 | 8913 | 8981 | 8562 | 9211 | 9319 | 8139 | 5733 | 8819 | 8499 | 8466 | 9464 | 8661 | 7391 |
| 24 | 8093 | 8567 | 8868 | 8958 | 8558 | 9159 | 9316 | 8130 | 5633 | 8793 | 8466 | 8428 | 9458 | 8650 | 7335 |
| 25 | 8054 | 8558 | 8927 | 8825 | 8553 | 9126 | 9335 | 8064 | 5474 | 8819 | 8472 | 8405 | 9464 | 8627 | 7271 |
| 26 | 8091 | 8510 | 8909 | 8739 | 8576 | 9114 | 9332 | 8104 | 5402 | 8808 | 8494 | 8386 | 9462 | 8616 | 7171 |
| 27 | 8097 | 8508 | 8893 | 8684 | 8540 | 9018 | 9353 | 8107 | 5332 | 8804 | 8494 | 8357 | 9423 | 8605 | 7176 |
| 28 | 8087 | 8502 | 8882 | 8605 | 8549 | 8998 | 9359 | 8131 | 5216 | 8819 | 8503 | 8354 | 9460 | 8641 | 7157 |
| 29 | 8074 | 8479 | 8880 | 8537 | 8509 | 8921 | 9375 | 8069 | 5116 | 8795 | 8484 | 8340 | 9467 | 8600 | 7058 |
| 30 | 8118 | 8471 | 8870 | 8398 | 8504 | 8844 | 9387 | 8098 | 5041 | 8812 | 8514 | 8297 | 9463 | 8607 | 7047 |
| 31 | 8087 | 8446 | 8874 | 8304 | 8498 | 8779 | 9381 | 8078 | 4973 | 8818 | 8475 | 8269 | 9469 | 8593 | 6975 |
| 32 | 8073 | 8446 | 8895 | 8218 | 8464 | 8715 | 9424 | 8040 | 4920 | 8809 | 8450 | 8227 | 9438 | 8594 | 6968 |
| 33 | 8110 | 8392 | 8843 | 8102 | 8463 | 8631 | 9413 | 8031 | 4926 | 8768 | 8472 | 8181 | 9469 | 8595 | 6893 |
| 34 | 8123 | 8366 | 8870 | 7985 | 8437 | 8548 | 9457 | 8022 | 4852 | 8804 | 8466 | 8159 | 9419 | 8549 | 6850 |
| 35 | 8126 | 8399 | 8855 | 7882 | 8406 | 8479 | 9453 | 8067 | 4803 | 8765 | 8463 | 8118 | 9478 | 8580 | 6854 |
| 36 | 8112 | 8349 | 8847 | 7810 | 8356 | 8367 | 9428 | 8056 | 4842 | 8755 | 8445 | 8073 | 9472 | 8556 | 6833 |
| 37 | 8119 | 8332 | 8863 | 7680 | 8317 | 8283 | 9446 | 8006 | 4798 | 8737 | 8440 | 8040 | 9458 | 8552 | 6847 |
| 38 | 8134 | 8351 | 8881 | 7559 | 8278 | 8170 | 9464 | 8005 | 4821 | 8703 | 8469 | 7978 | 9446 | 8592 | 6833 |
| 39 | 8081 | 8291 | 8835 | 7453 | 8251 | 8077 | 9462 | 8003 | 4848 | 8692 | 8441 | 7910 | 9417 | 8543 | 6840 |
| 40 | 8132 | 8265 | 8821 | 7341 | 8210 | 7966 | 9512 | 8037 | 4879 | 8682 | 8426 | 7861 | 9465 | 8549 | 6845 |
| 41 | 8121 | 8235 | 8854 | 7241 | 8129 | 7843 | 9495 | 7999 | 4940 | 8622 | 8456 | 7809 | 9410 | 8552 | 6856 |
| 42 | 8104 | 8234 | 8860 | 7098 | 8053 | 7771 | 9530 | 8001 | 4901 | 8596 | 8410 | 7758 | 9413 | 8548 | 6863 |
| 43 | 8117 | 8190 | 8851 | 7012 | 8038 | 7663 | 9519 | 7982 | 5026 | 8523 | 8411 | 7746 | 9435 | 8584 | 6915 |
| 44 | 8144 | 8198 | 8847 | 6882 | 7920 | 7542 | 9524 | 7988 | 5092 | 8472 | 8433 | 7670 | 9415 | 8575 | 6920 |
| 45 | 8149 | 8162 | 8877 | 6736 | 7889 | 7424 | 9501 | 7978 | 5176 | 8422 | 8414 | 7587 | 9428 | 8602 | 6991 |
| 46 | 8119 | 8123 | 8826 | 6658 | 7802 | 7287 | 9557 | 7993 | 5254 | 8333 | 8408 | 7579 | 9423 | 8619 | 6981 |
| 47 | 8132 | 8104 | 8853 | 6533 | 7734 | 7191 | 9532 | 7981 | 5344 | 8285 | 8416 | 7519 | 9423 | 8620 | 7048 |
| 48 | 8127 | 8079 | 8882 | 6389 | 7650 | 7071 | 9567 | 7980 | 5468 | 8215 | 8389 | 7449 | 9396 | 8571 | 7046 |
| 49 | 8144 | 8020 | 8866 | 6292 | 7540 | 7000 | 9566 | 7978 | 5553 | 8103 | 8394 | 7390 | 9418 | 8589 | 7115 |
| 50 | 8185 | 7986 | 8863 | 6192 | 7516 | 6844 | 9576 | 7999 | 5673 | 8047 | 8404 | 7331 | 9387 | 8581 | 7147 |
| 51 | 8083 | 7971 | 8866 | 6112 | 7379 | 6753 | 9584 | 7993 | 5774 | 7988 | 8371 | 7276 | 9426 | 8606 | 7225 |
| 52 | 8149 | 7969 | 8874 | 6011 | 7318 | 6614 | 9584 | 7964 | 5908 | 7838 | 8387 | 7254 | 9436 | 8624 | 7310 |
| 53 | 8138 | 7930 | 8878 | 5885 | 7274 | 6552 | 9618 | 7969 | 6010 | 7741 | 8375 | 7215 | 9461 | 8600 | 7284 |
| 54 | 8139 | 7881 | 8886 | 5848 | 7148 | 6412 | 9614 | 8006 | 6191 | 7650 | 8336 | 7143 | 9433 | 8638 | 7391 |
| 55 | 8125 | 7874 | 8909 | 5757 | 7097 | 6297 | 9629 | 8015 | 6267 | 7519 | 8328 | 7128 | 9396 | 8617 | 7379 |
| 56 | 8109 | 7854 | 8916 | 5682 | 6982 | 6216 | 9623 | 8010 | 6444 | 7439 | 8310 | 7085 | 9427 | 8637 | 7451 |
| 57 | 8150 | 7856 | 8903 | 5615 | 6908 | 6120 | 9670 | 7994 | 6554 | 7324 | 8313 | 7074 | 9407 | 8633 | 7500 |
| 58 | 8141 | 7826 | 8896 | 5607 | 6831 | 6015 | 9688 | 7996 | 6676 | 7219 | 8313 | 7016 | 9367 | 8623 | 7548 |

… (231 more rows and more columns in the original file)

## P2\_captures\_Burnt\_Ranch.csv

[Open the file](inputs/P2_captures_Burnt_Ranch.csv) · CSV table, 71 KB

| # Trinity Summit | Burnt Ranch CA  TR-48 s/n 0322   R. Little   setup bar (1.802 | 2x4 setting) clamped in span | rolls and encoder turning | no wood |   |   |
|---|---|---|---|---|---|---|
| # S0 = 4 June 2026 | as found: old cable | Rev C   S1 = 15 June | kit fitted | Rev C still in   S2 = 16 June | kit + Rev D s/n 2603 |   |
| # \_900 / \_1050 = line speed ft/min | held on drive readout. 2048 readings each. logger ADC counts | tare removed |   |   |   |   |
| reading | S0\_900 | S0\_1050 | S1\_900 | S1\_1050 | S2\_900 | S2\_1050 |
| 1 | 2902 | 2945 | 3038 | 2998 | 7282 | 7551 |
| 2 | 2869 | 3068 | 3039 | 3035 | 7269 | 7714 |
| 3 | 2906 | 2990 | 3028 | 2994 | 7473 | 7691 |
| 4 | 2989 | 3033 | 2999 | 3034 | 7664 | 7548 |
| 5 | 3101 | 3045 | 2993 | 2989 | 7662 | 7347 |
| 6 | 3169 | 2992 | 2983 | 3044 | 7500 | 7247 |
| 7 | 3174 | 3080 | 2991 | 2999 | 7321 | 7341 |
| 8 | 3116 | 2940 | 3003 | 3040 | 7289 | 7538 |
| 9 | 3013 | 3111 | 3023 | 2985 | 7460 | 7710 |
| 10 | 2913 | 2903 | 3041 | 3026 | 7662 | 7675 |
| 11 | 2873 | 3145 | 3037 | 2988 | 7686 | 7534 |
| 12 | 2883 | 2884 | 3020 | 3030 | 7506 | 7333 |
| 13 | 2946 | 3165 | 3017 | 3007 | 7287 | 7251 |
| 14 | 3055 | 2864 | 3003 | 3028 | 7296 | 7347 |
| 15 | 3148 | 3169 | 3003 | 3003 | 7502 | 7537 |
| 16 | 3177 | 2850 | 2992 | 3019 | 7696 | 7682 |
| 17 | 3134 | 3161 | 3017 | 3008 | 7722 | 7687 |
| 18 | 3033 | 2871 | 3031 | 3011 | 7524 | 7520 |
| 19 | 2925 | 3166 | 3048 | 3015 | 7313 | 7320 |
| 20 | 2856 | 2890 | 3049 | 3013 | 7280 | 7265 |
| 21 | 2863 | 3131 | 3040 | 3029 | 7494 | 7335 |
| 22 | 2927 | 2920 | 3022 | 3009 | 7689 | 7538 |
| 23 | 3034 | 3084 | 3009 | 3028 | 7689 | 7718 |
| 24 | 3122 | 2948 | 3001 | 2991 | 7534 | 7698 |
| 25 | 3162 | 3052 | 2999 | 3033 | 7301 | 7553 |
| 26 | 3141 | 3006 | 3016 | 2996 | 7295 | 7348 |
| 27 | 3067 | 3004 | 3036 | 3053 | 7507 | 7265 |
| 28 | 2966 | 3039 | 3036 | 2991 | 7695 | 7355 |
| 29 | 2889 | 2970 | 3039 | 3049 | 7707 | 7562 |
| 30 | 2858 | 3082 | 3042 | 2994 | 7518 | 7705 |
| 31 | 2906 | 2923 | 3032 | 3050 | 7333 | 7714 |
| 32 | 2998 | 3125 | 3014 | 2996 | 7326 | 7571 |
| 33 | 3104 | 2896 | 3002 | 3045 | 7502 | 7347 |
| 34 | 3171 | 3154 | 3004 | 3011 | 7705 | 7285 |
| 35 | 3170 | 2871 | 3005 | 3048 | 7701 | 7387 |
| 36 | 3095 | 3183 | 3026 | 3010 | 7485 | 7562 |
| 37 | 2994 | 2860 | 3044 | 3039 | 7314 | 7745 |
| 38 | 2897 | 3178 | 3046 | 3014 | 7306 | 7702 |
| 39 | 2861 | 2875 | 3041 | 3027 | 7474 | 7565 |
| 40 | 2896 | 3171 | 3034 | 3022 | 7700 | 7370 |
| 41 | 2986 | 2888 | 3016 | 3028 | 7679 | 7290 |
| 42 | 3094 | 3159 | 2994 | 3036 | 7492 | 7360 |
| 43 | 3155 | 2907 | 2990 | 3017 | 7279 | 7554 |
| 44 | 3181 | 3125 | 3009 | 3036 | 7275 | 7699 |
| 45 | 3133 | 2938 | 3028 | 3011 | 7485 | 7700 |
| 46 | 3037 | 3086 | 3033 | 3023 | 7645 | 7524 |
| 47 | 2930 | 2978 | 3030 | 3007 | 7673 | 7358 |
| 48 | 2879 | 3049 | 3036 | 3041 | 7485 | 7273 |
| 49 | 2883 | 3025 | 3027 | 3007 | 7291 | 7345 |
| 50 | 2952 | 2999 | 3010 | 3044 | 7282 | 7540 |
| 51 | 3080 | 3061 | 2990 | 2995 | 7477 | 7716 |
| 52 | 3154 | 2966 | 2993 | 3041 | 7654 | 7699 |
| 53 | 3183 | 3105 | 2993 | 2992 | 7693 | 7549 |
| 54 | 3140 | 2915 | 3006 | 3043 | 7493 | 7359 |
| 55 | 3055 | 3141 | 3030 | 3001 | 7275 | 7263 |
| 56 | 2941 | 2894 | 3048 | 3047 | 7284 | 7348 |

… (1,992 more rows in the original file)

## PRJ-2291\_closeout\_report\_iss1.pdf

[Open the file](inputs/PRJ-2291_closeout_report_iss1.pdf) · PDF, 296 KB

```
--- page 1 of 3 ---
PRJ-2291 closeout report, issue 1, 10 July 2026
Page 1
Table Rock Grading Systems, Inc.   Medford, Oregon
Project closeout report: load-cell interference on TR-48 testers
PRJ-2291  |  Issue 1, 10 July 2026  |  Prepared by Emeka Lindqvist, project engineer  |  For approval: Martha
Butler
1. Summary
Mills that fitted new variable-frequency feed drives over the winter began to see too many low-point
downgrades. The cause is electrical interference on the load-cell signal. The project has produced a three-part
package: a new cell cable kit (88-2291), a revised front-end board (AFE-220 Rev D, ECO-1187) and firmware 4.3.
The package has run at two pilot mills since June. Low-point downgrades at pilot 1 have fallen from 9.9% to
2.9%, a 71% reduction, and at pilot 2 from 8.1% to 3.0%. On the bench the interference is down by better than
99%.
All PRS-048 requirements touched by the change are met. I recommend that the project be closed and the full
package shipped to the other ten sites starting 10 August.
2. Problem
The TR-48 bends each piece over a 48 in. span and reports E every half inch. A piece is dropped a grade if its
lowest reading is under the low-point limit. Ripple on the signal pulls the lowest reading down, so good pieces
fail. All twelve machines in the field had new feed drives between November 2025 and March 2026, and
complaints started within a week or two at most of them. Customer support has 31 open cases.
3. Cause
With the old cable laid beside a motor lead on the bench, the E trace carries a strong line at 160 Hz and a weaker
one at 60 Hz (encoder simulator at 1,200 ft/min, drive at 4 kHz). Both vanish with the drive off. The 60 Hz is
mains pickup. I have not been able to tie the 160 Hz to anything in the drive or the motor. It moves when the line
speed is changed, which first made me suspect the rolls, but it is there with the rolls stopped. Whatever it is, it
comes in on the cell cable, and the package removes it.
4. What was changed
Part
Change
Reason
Cable kit 88-2291
Twisted pair, foil and braid shield clamped all round
at both ends, ferrite core at the cabinet entry
Keeps the motor-lead field out of the signal pair.
The old cable was untwisted and its shield was tied
at the cabinet only.
AFE-220 Rev D
Input filter capacitors C14, C15 from 1 nF to 10 nF,
C13 (100 nF) fitted across the pair, R18 from 249 to
100 ohm
Removes what the cable lets through. More gain
puts more of the signal above ADC noise. C13 is
ten times C14 and C15, which is the usual ratio, so
mismatch between C14 and C15 does not matter.
Firmware 4.3
32-reading moving average on E before grading
32 readings at 480 per second puts a null at 15 Hz
and at every multiple, so it takes out 60 Hz
completely and most of everything else.
The Rev D filter corner is 152 Hz. I checked that it does not blur the E profile: the delay is about 1 ms, a quarter
inch of travel at 1,200 ft/min.
5. Results
5.1 Bench, 19 May
Cell simulator at 1.800 million psi on the 2x4 setting, drive at 4 kHz, encoder at 1,200 ft/min. Peak interference in
the E reading after firmware:

--- page 2 of 3 ---
PRJ-2291 closeout report, issue 1, 10 July 2026
Page 2
Table Rock Grading Systems, Inc.   Medford, Oregon
Configuration
Interference, million psi peak
Old cable, Rev C, fw 4.2
0.235
Kit, Rev C, fw 4.2
0.035
Kit, Rev D, fw 4.2
0.0013
Kit, Rev D, fw 4.3 (full package)
below 0.001
Figure 1. Bench traces before and after. The 2 kHz and 8 kHz carrier runs are in the capture file and look the same.
5.2 Pilot 1, Umpqua Forks Lumber, Riddle (site 3)
Installed 8 June. 1,200 ft/min, 4 kHz carrier, 2x4 and 2x6. The mill made no change to grade settings. Average-E
downgrades did not move.
Figure 2. Low-point downgrades at pilot 1, percent of pieces graded, by week ending.
The mill also gave us 60 reference pieces with static bench values. They went through the tester on 5 June as
found and again on 10 June with the package in. Low-point downgrades among the 60 went from 40 to 14.
Average E agrees with the static bench as well as before (r² 0.99 before, 0.97 after; mean difference below 0.01).
Mean low-point error went from −0.19 to +0.07 million psi. The small positive offset that remains is about the
size of the scatter on the static set-up and I do not regard it as significant.
5.3 Pilot 2, Trinity Summit Lumber, Burnt Ranch (site 7)
Installed 15 and 16 June. 900 ft/min, 4 kHz carrier. Downgrades from 8.1% to 3.0%. The raw logger channel
shows one leftover ripple of about 0.054 that repeats every 3.0 in. of travel at 900 ft/min (Figure 3). The rolls
turn while the setup bar is clamped, so I put this down to feed-roll run-out coming through the frame. It is
mechanical and outside this project. The averaging takes it down to 0.003 and it has no effect on grading.

--- page 3 of 3 ---
PRJ-2291 closeout report, issue 1, 10 July 2026
Page 3
Table Rock Grading Systems, Inc.   Medford, Oregon
Figure 3. Pilot 2, 16 June, setup bar, 900 ft/min, spectrum of the raw E channel.
6. Requirements check (PRS-048 Rev F)
Clause
Subject
Result
Basis
4.3
Interference in any reading
Met
Bench 5.1, pilot traces after averaging
4.4
Average E accuracy
Met
60 reference pieces
4.5
Low-point accuracy
Met
Mean error down from 0.19 to 0.07, same pieces
4.6
Full scale
Met
Highest signal at either pilot 2.6 V of 5 V
4.7
Interchangeability
Met
Three first articles and eleven production boards passed test
7. Release plan
Kits, boards and firmware are in stock for all ten remaining sites. Rev D boards have been tested and allocated
by serial number. One technician day per site. Two sites a week, starting with sites 12 and 6 because they have
the worst downgrade figures:
Week of
Sites
10 August
12, 6
17 August
4, 10
24 August
5, 1
31 August
2, 9
14 September
8, 11
No open actions. Remaining budget $11,400 to be returned.
```

## PRS-048\_RevF\_extract.pdf

[Open the file](inputs/PRS-048_RevF_extract.pdf) · PDF, 37 KB

```
--- page 1 of 2 ---
PRS-048 Rev F, extract
Page 1
Table Rock Grading Systems, Inc.   Medford, Oregon
PRS-048 TR-48 in-line lumber tester: product requirements
Revision F, 14 March 2025. Owner: Engineering. Extract: sections 2 to 5 (sections 1 and 6 to 9 cover guarding,
hydraulics, HMI and shipping).
2. How the machine measures
2.1 Lumber runs flatwise, lengthwise, through three roll sets. The outer sets are 48 in. apart. The centre roll
holds a fixed deflection of 0.300 in. and the load cell under it measures the force needed. For a piece of width b
and thickness t (inches), with I = b t³ / 12:
    F = 48 E I d / L³    with d = 0.300 in., L = 48 in., F in lbf, E in psi
Size
b, in.
t, in.
Force per 1.0 million psi, lbf
2x4
3.50
1.50
128.2
2x6
5.50
1.50
201.4
2x8
7.25
1.50
265.5
2x10
9.25
1.50
338.7
2x12
11.25
1.50
412.0
2.2 Load cell: 350 ohm bridge, 2.0 mV/V, 2,000 lbf rated. Excitation 10.0 V from a regulator in the junction box
on the machine, referenced to the machine frame. One cell per machine. Cell output is therefore 10.0 µV per lbf.
2.3 The signal pair runs to the AFE-220 front-end board in the control cabinet. The ADC is 16-bit, ±5 V. The
encoder triggers one conversion for every 0.500 in. of lumber travel. The sample clock is the lumber, there is no
fixed time base.
2.4 Feed and centre rolls are 8.0 in. diameter. The first valid reading is at 24 in. from the lead end and the last at
24 in. from the trail end.
3. Grading rule
3.1 A piece makes grade if its average E is at or above the average limit and its low-point E is at or above the
low-point limit. Low-point E is the lowest E reading along the piece.
3.2 Limits are set per grade by the mill. The factory default for the low-point limit is 0.82 times grade E (1.48 for
1.8E), average limit equal to grade E.
4. Performance
4.1 Line speed 600 to 2,000 ft/min. Sizes 2x4 to 2x12.
4.2 E range 0.8 to 3.2 million psi, any single reading.
4.3 Interference. Electrical interference shall not move any single E reading used for grading by more than 0.020
million psi peak. This is the total from all sources. It applies at the narrowest size the site runs and at every speed
its operators use.
4.4 Average E. Within ±0.05 million psi of static average for 95% of reference pieces.
4.5 Low-point E. Within ±0.06 million psi of static low-point on the same 48 in. span for at least 95% of reference
pieces, 50 pieces minimum.
4.6 Full scale. The signal chain shall stay linear, without clipping, up to E = 3.2 million psi at the widest size the
site runs.

--- page 2 of 2 ---
PRS-048 Rev F, extract
Page 2
Table Rock Grading Systems, Inc.   Medford, Oregon
4.7 Interchangeability. Any board built to the released bill of materials shall meet 4.3 to 4.6 at the site it is sent
to. Boards shall not need selecting or matching to a site.
4.8 Environment. Cabinet −10 to +50 °C. Machine-mounted parts −20 to +60 °C.
5. Configuration
5.1 Cable, front-end board and firmware are separately replaceable. Board gain is entered as AFE_GAIN in the
site calibration file. Any released cable, board and firmware may be used together provided AFE_GAIN matches
the board and a setup-bar check is done.
5.2 The service logger stores ADC counts with tare removed, before any processing in firmware.
```

## TR48\_site\_survey\_June\_2026.xlsx

[Open the file](inputs/TR48_site_survey_June_2026.xlsx) · Excel workbook, 9 KB

**Sheet: Survey**

| TR-48 installed base  -  electrical site survey for PRJ-2291 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R. Little, field service. 27 May to 26 June 2026. All readings with the original cable and Rev C board in place (sites 3 and 7 measured before pilot work). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | Mill | Location | TR-48 s/n | Line speed, ft/min | Speed trim used by operators, +/- % | Sizes run through tester | Feed drive installed | Drive carrier, kHz | TP7 ripple at carrier, mV pk | TP7 at 60 Hz, mV pk | J4 to AGND common-mode, 60 Hz, mV rms | Cell cable, ft | AFE-220 rev | Firmware | Survey date |
| 1 | Galice Creek Lumber | Glendale, OR | 0309 | 1000 | 3 | 2x4, 2x6 | 2025-12-15 | 4 | 24 | 0.5 | 38 | 85 | C | 4.2 | 2026-06-11 |
| 2 | Siuslaw Bend Timber | Mapleton, OR | 0315 | 1500 | 3 | 2x4, 2x6, 2x8 | 2026-02-09 | 2 | 41 | 0.3 | 2.4 | 60 | C | 4.2 | 2026-06-18 |
| 3 | Umpqua Forks Lumber | Riddle, OR | 0317 | 1200 | 3 | 2x4, 2x6 | 2026-02-02 | 4 | 52 | 0.3 | 3 | 70 | C | 4.2 | 2026-05-27 |
| 4 | Cowlitz Prairie Mills | Toledo, WA | 0326 | 1600 | 3 | 2x4, 2x6, 2x8, 2x10 | 2026-01-19 | 2.5 | 58 | 0.2 | 2.1 | 95 | C | 4.2 | 2026-06-22 |
| 5 | Scott Bar Forest Products | Yreka, CA | 0311 | 850 | 4 | 2x4, 2x6 | 2026-03-02 | 8 | 44 | 0.4 | 27 | 80 | C | 4.2 | 2026-06-09 |
| 6 | Calapooya Stud &amp; Dimension | Sweet Home, OR | 0304 | 1800 | 3 | 2x4, 2x6 | 2025-12-08 | 2 | 66 | 0.9 | 61 | 140 | C | 4.2 | 2026-06-17 |
| 7 | Trinity Summit Lumber | Burnt Ranch, CA | 0322 | 900 | 4 | 2x4, 2x6 | 2026-01-26 | 4 | 24 | 0.7 | 47 | 120 | C | 4.2 | 2026-06-04 |
| 8 | Clearwater Fork Sawmill | Orofino, ID | 0331 | 1250 | 2 | 2x6, 2x8, 2x10, 2x12 | 2026-02-16 | 4 | 40 | 0.4 | 19 | 75 | C | 4.2 | 2026-06-24 |
| 9 | Nehalem Ridge Lumber | Vernonia, OR | 0338 | 1400 | 3 | 2x4, 2x6, 2x8 | 2026-03-09 | 3 | 49 | 0.2 | 1.8 | 55 | C | 4.2 | 2026-06-19 |
| 10 | Ochoco Rim Timber | Prineville, OR | 0312 | 1100 | 3 | 2x4, 2x6 | 2026-01-12 | 2.5 | 37 | 0.6 | 33 | 110 | C | 4.2 | 2026-06-25 |
| 11 | Willapa Head Lumber | Raymond, WA | 0340 | 1650 | 3 | 2x4, 2x6, 2x8, 2x10 | 2026-03-16 | 5 | 22 | 0.3 | 12 | 90 | C | 4.2 | 2026-06-23 |
| 12 | Bitterroot Divide Mills | Superior, MT | 0306 | 2000 | 2 | 2x4, 2x6, 2x8, 2x10, 2x12 | 2025-11-24 | 2 | 74 | 1.5 | 85 | 145 | C | 4.2 | 2026-06-26 |

… (more columns in the original file)

**Sheet: How measured**

| TP7 | Output of the instrument amplifier on AFE-220, ahead of the ADC. Scope, x10 probe, spring ground, feed drive at line speed, no wood in machine. Value is the line at the carrier frequency from the scope FFT, converted to volts peak. |
|---|---|
| J4 common-mode, 60 Hz | DMM on AC mV with 1 kHz low-pass on. J4-3 and J4-4 tied through 2 x 10k, midpoint to AGND, signal leads still connected. A temporary strap was put across both ends of the cable shield for this reading so that it matches how the kit leaves the cable. |
| J4 common-mode, carrier | Checked with scope and strap on at all 12. Under 1 mV pk everywhere, so not tabulated. The carrier ripple is arriving between the two signal wires, not on both together. |
| Sizes | From mill QC, all sizes graded through the TR-48 in the last 12 months. |
| Speed trim | What the operators actually use, off the HMI log. Speed does not move within a piece but does move from piece to piece. |
| Instruments | Scope 3034T s/n MY57220418 cal due 11/2026. DMM 87V s/n 41180263 cal due 02/2027. |

## field\_service\_log\_pilots.txt

[Open the file](inputs/field_service_log_pilots.txt) · text, 1 KB

```
FIELD SERVICE LOG   R. LITTLE   PRJ-2291 PILOTS

04 JUN Thu  SITE 7 Burnt Ranch, s/n 0322
  Survey readings and S0 captures. Setup bar, 900 and 1050.
  J4 60 Hz common-mode 47 mV w/ temp strap. TP7 ripple 24 mV pk.
  Cabinet in filing room on its own rod. Told millwright, he knows.

05 JUN Fri  SITE 3 Riddle, s/n 0317
  Ran Ron's 60 ref pieces as found. Logger on. 1 pc jammed at outfeed
  (RB-31), reran, OK. Exported.

08 JUN Mon  SITE 3 Riddle
  0430 start. Kit 88-2291 in, both shield clamps torqued, ferrite at
  cabinet entry. Rev C s/n 1871 out, Rev D s/n 2602 in. AFE_GAIN 495.
  fw 4.3 loaded. Setup bar 1.801. J4 60 Hz CM 3 mV.
  Running lumber 0640. 1871 bagged, left in bottom of cabinet.

10 JUN Wed  SITE 3 Riddle
  Same 60 pcs through again, same end first. Exported.

15 JUN Mon  SITE 7 Burnt Ranch
  Kit in, clamps both ends. Rev C s/n 1902 still in, fw 4.2.
  Setup bar 1.803. J4 60 Hz CM 46 mV. TP7 carrier 3.6 mV pk.
  S1 captures 900 and 1050. No lumber run today.

16 JUN Tue  SITE 7 Burnt Ranch
  Rev C 1902 out, Rev D s/n 2603 in. AFE_GAIN 495. Setup bar 1.802 avg.
  S2 captures 900 and 1050. Then fw 4.3. Setup bar 1.802.
  J4 60 Hz CM 46 mV, no change. 1902 bagged, left in cabinet.
  Running 1510.

  Both sites: fw 4.2 still on HMI disk. Nothing else touched.
```

## fw\_4.3\_release\_notes.txt

[Open the file](inputs/fw_4.3_release_notes.txt) · text, 2 KB

```
TR-48 TESTER FIRMWARE 4.3  -  RELEASE NOTES
Build 4.3.0.1182   2 June 2026   E. Lindqvist
Previous release: 4.2 (build 4.2.3.1040, Sept 2024)

1. E READING
   4.2   One conversion per encoder trigger. Each conversion is converted to E
         and used as it stands. No averaging.
   4.3   32-reading moving average, equal weights, applied to E.
         At reading n the output is the mean of readings n-31 to n.
         Output starts at reading 32. Readings 1 to 31 only fill the window
         and are not graded on their own.
         The average restarts on every piece.

2. GRADING
   Low-point E is the lowest output of item 1. Average E is the mean of the
   outputs of item 1. Limits and the grade rule are not changed from 4.2.

3. WHY 32
   At 480 readings a second the first null is at 15 Hz and there is one at
   every 15 Hz after that, which catches 60 and 120 Hz. Between nulls the
   response is at least 13 dB down.

4. SERVICE LOGGER
   No change. Stores ADC counts, tare removed, ahead of item 1.
     E (million psi) = counts x (5 / 32768) / (AFE_GAIN x 10.0e-6 x F1)
     F1 = lbf per million psi for the size, PRS-048 table 2.1

5. CALIBRATION FILE
   Format not changed. 4.2 and 4.3 both read AFE_GAIN.
     Rev C board   199.4
     Rev D board   495

6. OTHER
   - Shift totals no longer roll over at 65,535 pieces.
   - HMI: Spanish text for alarm 31 corrected.
   - Reject paint output unchanged.

7. INSTALL / GO BACK
   USB at the HMI, about 20 minutes either way. 4.2 stays on the HMI disk and
   can be reloaded from the service menu. Shift totals are kept.
   Run the setup bar afterwards.
```

## low\_point\_downgrades\_weekly.xlsx

[Open the file](inputs/low_point_downgrades_weekly.xlsx) · Excel workbook, 24 KB

**Sheet: Weekly**

| Low-point downgrades by site, 1.8E runs, from HMI shift totals. Pulled 17 July 2026, D. Sandoval, customer support. |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Week ending | Site | Mill | Pieces graded | Low-point downgrades | Average-E downgrades | Firmware at end of week | Note |
| 2025-11-07 | 1 | Galice Creek Lumber | 101288 | 5013 | 1285 | 4.2 |   |
| 2025-11-07 | 2 | Siuslaw Bend Timber | 161111 | 6840 | 2280 | 4.2 |   |
| 2025-11-07 | 3 | Umpqua Forks Lumber | 116328 | 7201 | 1213 | 4.2 |   |
| 2025-11-07 | 4 | Cowlitz Prairie Mills | 339759 | 18987 | 4002 | 4.2 |   |
| 2025-11-07 | 5 | Scott Bar Forest Products | 91652 | 5951 | 1227 | 4.2 |   |
| 2025-11-07 | 6 | Calapooya Stud &amp; Dimension | 193325 | 9167 | 2171 | 4.2 |   |
| 2025-11-07 | 7 | Trinity Summit Lumber | 86742 | 5108 | 1150 | 4.2 |   |
| 2025-11-07 | 8 | Clearwater Fork Sawmill | 260601 | 18032 | 3721 | 4.2 |   |
| 2025-11-07 | 9 | Nehalem Ridge Lumber | 137312 | 6879 | 1850 | 4.2 |   |
| 2025-11-07 | 10 | Ochoco Rim Timber | 112435 | 6745 | 1440 | 4.2 |   |
| 2025-11-07 | 11 | Willapa Head Lumber | 336303 | 16829 | 3974 | 4.2 |   |
| 2025-11-07 | 12 | Bitterroot Divide Mills | 224510 | 12880 | 3221 | 4.2 |   |
| 2025-11-14 | 1 | Galice Creek Lumber | 110211 | 5211 | 1773 | 4.2 |   |
| 2025-11-14 | 2 | Siuslaw Bend Timber | 162697 | 7498 | 2355 | 4.2 |   |
| 2025-11-14 | 3 | Umpqua Forks Lumber | 129002 | 8096 | 2035 | 4.2 |   |
| 2025-11-14 | 4 | Cowlitz Prairie Mills | 313999 | 18568 | 4903 | 4.2 |   |
| 2025-11-14 | 5 | Scott Bar Forest Products | 94367 | 6418 | 937 | 4.2 |   |
| 2025-11-14 | 6 | Calapooya Stud &amp; Dimension | 177413 | 8063 | 2158 | 4.2 |   |
| 2025-11-14 | 7 | Trinity Summit Lumber | 99097 | 5925 | 1162 | 4.2 |   |
| 2025-11-14 | 8 | Clearwater Fork Sawmill | 263901 | 19164 | 4547 | 4.2 |   |
| 2025-11-14 | 9 | Nehalem Ridge Lumber | 155135 | 7198 | 1953 | 4.2 |   |
| 2025-11-14 | 10 | Ochoco Rim Timber | 106757 | 6540 | 1809 | 4.2 |   |
| 2025-11-14 | 11 | Willapa Head Lumber | 319417 | 16186 | 4128 | 4.2 |   |
| 2025-11-14 | 12 | Bitterroot Divide Mills | 208619 | 11172 | 2786 | 4.2 |   |
| 2025-11-21 | 1 | Galice Creek Lumber | 102066 | 5380 | 1071 | 4.2 |   |
| 2025-11-21 | 2 | Siuslaw Bend Timber | 162037 | 7123 | 2074 | 4.2 |   |
| 2025-11-21 | 3 | Umpqua Forks Lumber | 129165 | 8068 | 1668 | 4.2 |   |
| 2025-11-21 | 4 | Cowlitz Prairie Mills | 315975 | 17702 | 3803 | 4.2 |   |
| 2025-11-21 | 5 | Scott Bar Forest Products | 85465 | 5463 | 1099 | 4.2 |   |
| 2025-11-21 | 6 | Calapooya Stud &amp; Dimension | 199468 | 9868 | 2681 | 4.2 |   |
| 2025-11-21 | 7 | Trinity Summit Lumber | 90738 | 5208 | 1261 | 4.2 |   |
| 2025-11-21 | 8 | Clearwater Fork Sawmill | 256766 | 19186 | 2761 | 4.2 |   |
| 2025-11-21 | 9 | Nehalem Ridge Lumber | 140985 | 6220 | 2149 | 4.2 |   |
| 2025-11-21 | 10 | Ochoco Rim Timber | 111269 | 6772 | 1414 | 4.2 |   |
| 2025-11-21 | 11 | Willapa Head Lumber | 350596 | 18899 | 5298 | 4.2 |   |
| 2025-11-21 | 12 | Bitterroot Divide Mills | 211107 | 11762 | 2413 | 4.2 |   |
| 2025-11-28 | 1 | Galice Creek Lumber | 81941 | 4370 | 875 | 4.2 |   |
| 2025-11-28 | 2 | Siuslaw Bend Timber | 123085 | 5617 | 1576 | 4.2 |   |
| 2025-11-28 | 3 | Umpqua Forks Lumber | 100713 | 5992 | 1282 | 4.2 |   |
| 2025-11-28 | 4 | Cowlitz Prairie Mills | 264752 | 15107 | 3876 | 4.2 |   |
| 2025-11-28 | 5 | Scott Bar Forest Products | 72642 | 4772 | 1031 | 4.2 |   |
| 2025-11-28 | 6 | Calapooya Stud &amp; Dimension | 148629 | 6661 | 2162 | 4.2 |   |
| 2025-11-28 | 7 | Trinity Summit Lumber | 74621 | 4272 | 897 | 4.2 |   |
| 2025-11-28 | 8 | Clearwater Fork Sawmill | 211724 | 15643 | 2669 | 4.2 |   |
| 2025-11-28 | 9 | Nehalem Ridge Lumber | 122595 | 5677 | 1925 | 4.2 |   |
| 2025-11-28 | 10 | Ochoco Rim Timber | 89932 | 5989 | 1238 | 4.2 |   |
| 2025-11-28 | 11 | Willapa Head Lumber | 283683 | 14304 | 3186 | 4.2 |   |
| 2025-11-28 | 12 | Bitterroot Divide Mills | 157262 | 17427 | 2330 | 4.2 | new feed drive started up |
| 2025-12-05 | 1 | Galice Creek Lumber | 99222 | 5172 | 1352 | 4.2 |   |
| 2025-12-05 | 2 | Siuslaw Bend Timber | 152181 | 6900 | 2241 | 4.2 |   |
| 2025-12-05 | 3 | Umpqua Forks Lumber | 118466 | 7308 | 1893 | 4.2 |   |
| 2025-12-05 | 4 | Cowlitz Prairie Mills | 316901 | 17856 | 3736 | 4.2 |   |
| 2025-12-05 | 5 | Scott Bar Forest Products | 81440 | 5500 | 1076 | 4.2 |   |
| 2025-12-05 | 6 | Calapooya Stud &amp; Dimension | 188576 | 9225 | 2483 | 4.2 |   |
| 2025-12-05 | 7 | Trinity Summit Lumber | 87303 | 4895 | 1114 | 4.2 |   |
| 2025-12-05 | 8 | Clearwater Fork Sawmill | 272143 | 19701 | 4296 | 4.2 |   |
| 2025-12-05 | 9 | Nehalem Ridge Lumber | 144399 | 6647 | 1888 | 4.2 |   |
| 2025-12-05 | 10 | Ochoco Rim Timber | 122231 | 7850 | 1857 | 4.2 |   |

… (386 more rows in the original file)

## shop\_captures\_2026-05-19.csv

[Open the file](inputs/shop_captures_2026-05-19.csv) · CSV table, 132 KB

| # PRJ-2291 bench matrix  19 May 2026  E. Lindqvist  Medford shop | bay 2 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| # load cell simulator set to 1.800 (2x4). encoder simulator 240.0 in/s | trigger every 0.500 in. 2048 readings per run |   |   |   |   |   |   |   |   |   |   |   |
| # drive: 30 hp | motor lead laid parallel to cell cable for 22 ft. ripple set to 60 mVpk at TP7 with old cable + Rev C at each carrier setting |   |   |   |   |   |   |   |   |   |   |   |
| # OLD = original cable  KIT = 88-2291 fitted  C = AFE-220 Rev C (gain 199.4)  D = AFE-220 Rev D s/n 2601 (gain 495)  2k/4k/8k = carrier | Hz |   |   |   |   |   |   |   |   |   |   |   |
| # values are logger ADC counts | +/-5 V = +/-32768. drive | bench and simulator on one ground bar |   |   |   |   |   |   |   |   |   |   |
| reading | OLD-C\_2k | KIT-C\_2k | OLD-D\_2k | KIT-D\_2k | OLD-C\_4k | KIT-C\_4k | OLD-D\_4k | KIT-D\_4k | OLD-C\_8k | KIT-C\_8k | OLD-D\_8k | KIT-D\_8k |
| 1 | 2962 | 3092 | 7435 | 7494 | 3136 | 2954 | 7530 | 7486 | 3405 | 3045 | 7489 | 7475 |
| 2 | 2641 | 2970 | 7513 | 7508 | 3276 | 3025 | 7471 | 7489 | 2848 | 3012 | 7483 | 7472 |
| 3 | 2718 | 2901 | 7571 | 7487 | 2635 | 3060 | 7490 | 7491 | 2794 | 2987 | 7475 | 7505 |
| 4 | 3086 | 2936 | 7525 | 7479 | 3134 | 2957 | 7533 | 7468 | 3409 | 3045 | 7495 | 7489 |
| 5 | 3385 | 3049 | 7454 | 7466 | 3288 | 3027 | 7482 | 7497 | 2862 | 3019 | 7489 | 7478 |
| 6 | 3317 | 3128 | 7420 | 7470 | 2630 | 3058 | 7461 | 7485 | 2773 | 2995 | 7478 | 7486 |
| 7 | 2932 | 3093 | 7439 | 7482 | 3131 | 2956 | 7513 | 7477 | 3404 | 3039 | 7471 | 7498 |
| 8 | 2638 | 2981 | 7499 | 7506 | 3283 | 3025 | 7486 | 7492 | 2868 | 3012 | 7488 | 7474 |
| 9 | 2721 | 2895 | 7549 | 7506 | 2634 | 3057 | 7463 | 7487 | 2755 | 2992 | 7463 | 7485 |
| 10 | 3104 | 2937 | 7534 | 7494 | 3122 | 2965 | 7514 | 7484 | 3403 | 3045 | 7501 | 7493 |
| 11 | 3391 | 3059 | 7468 | 7466 | 3296 | 3032 | 7482 | 7506 | 2891 | 3026 | 7487 | 7490 |
| 12 | 3311 | 3131 | 7423 | 7463 | 2640 | 3062 | 7464 | 7491 | 2759 | 2988 | 7456 | 7472 |
| 13 | 2922 | 3094 | 7443 | 7492 | 3111 | 2955 | 7515 | 7481 | 3399 | 3030 | 7482 | 7498 |
| 14 | 2634 | 2969 | 7518 | 7524 | 3300 | 3032 | 7466 | 7487 | 2902 | 3024 | 7492 | 7482 |
| 15 | 2732 | 2901 | 7539 | 7490 | 2641 | 3055 | 7456 | 7461 | 2741 | 2988 | 7452 | 7474 |
| 16 | 3103 | 2944 | 7531 | 7467 | 3110 | 2961 | 7531 | 7478 | 3393 | 3044 | 7491 | 7498 |
| 17 | 3393 | 3063 | 7463 | 7466 | 3301 | 3013 | 7485 | 7489 | 2912 | 3019 | 7474 | 7500 |
| 18 | 3302 | 3131 | 7409 | 7475 | 2646 | 3059 | 7461 | 7479 | 2731 | 2989 | 7460 | 7482 |
| 19 | 2911 | 3086 | 7450 | 7490 | 3097 | 2961 | 7520 | 7500 | 3387 | 3041 | 7495 | 7495 |
| 20 | 2632 | 2971 | 7518 | 7503 | 3314 | 3023 | 7482 | 7514 | 2928 | 3023 | 7508 | 7498 |
| 21 | 2736 | 2891 | 7560 | 7504 | 2644 | 3062 | 7466 | 7480 | 2730 | 2989 | 7468 | 7474 |
| 22 | 3110 | 2943 | 7522 | 7465 | 3087 | 2958 | 7501 | 7472 | 3386 | 3032 | 7469 | 7482 |
| 23 | 3392 | 3065 | 7438 | 7452 | 3313 | 3026 | 7471 | 7505 | 2943 | 3018 | 7490 | 7463 |
| 24 | 3290 | 3129 | 7417 | 7456 | 2650 | 3056 | 7439 | 7482 | 2710 | 2985 | 7486 | 7495 |
| 25 | 2906 | 3090 | 7443 | 7505 | 3083 | 2960 | 7510 | 7478 | 3389 | 3043 | 7487 | 7487 |
| 26 | 2634 | 2952 | 7513 | 7501 | 3319 | 3021 | 7479 | 7508 | 2956 | 3017 | 7501 | 7488 |
| 27 | 2745 | 2910 | 7540 | 7507 | 2652 | 3059 | 7475 | 7502 | 2707 | 2995 | 7465 | 7495 |
| 28 | 3134 | 2950 | 7524 | 7479 | 3068 | 2968 | 7510 | 7465 | 3379 | 3035 | 7472 | 7480 |
| 29 | 3405 | 3066 | 7448 | 7450 | 3327 | 3014 | 7473 | 7486 | 2967 | 3014 | 7517 | 7490 |
| 30 | 3281 | 3137 | 7404 | 7444 | 2653 | 3062 | 7461 | 7489 | 2699 | 2986 | 7476 | 7485 |
| 31 | 2894 | 3077 | 7453 | 7487 | 3066 | 2962 | 7502 | 7470 | 3376 | 3030 | 7468 | 7475 |
| 32 | 2634 | 2957 | 7520 | 7497 | 3342 | 3023 | 7492 | 7482 | 2985 | 3025 | 7510 | 7487 |
| 33 | 2754 | 2900 | 7544 | 7493 | 2648 | 3058 | 7456 | 7496 | 2692 | 2989 | 7471 | 7478 |
| 34 | 3140 | 2955 | 7524 | 7495 | 3058 | 2960 | 7524 | 7483 | 3369 | 3032 | 7494 | 7505 |
| 35 | 3398 | 3069 | 7449 | 7469 | 3332 | 3019 | 7487 | 7514 | 2997 | 3025 | 7496 | 7486 |
| 36 | 3279 | 3134 | 7418 | 7483 | 2664 | 3061 | 7429 | 7492 | 2681 | 2988 | 7479 | 7496 |
| 37 | 2892 | 3077 | 7478 | 7502 | 3052 | 2964 | 7525 | 7472 | 3360 | 3040 | 7478 | 7474 |
| 38 | 2621 | 2960 | 7517 | 7500 | 3335 | 3015 | 7479 | 7487 | 3007 | 3021 | 7497 | 7476 |
| 39 | 2763 | 2890 | 7569 | 7499 | 2655 | 3062 | 7455 | 7474 | 2670 | 2994 | 7458 | 7480 |
| 40 | 3147 | 2944 | 7540 | 7470 | 3039 | 2963 | 7497 | 7484 | 3354 | 3040 | 7490 | 7479 |
| 41 | 3400 | 3072 | 7467 | 7448 | 3343 | 3010 | 7507 | 7490 | 3030 | 3027 | 7495 | 7488 |
| 42 | 3261 | 3133 | 7418 | 7461 | 2668 | 3055 | 7462 | 7499 | 2667 | 2990 | 7470 | 7486 |
| 43 | 2877 | 3084 | 7456 | 7498 | 3038 | 2968 | 7520 | 7490 | 3349 | 3033 | 7479 | 7500 |
| 44 | 2628 | 2957 | 7523 | 7509 | 3344 | 3021 | 7482 | 7495 | 3035 | 3027 | 7513 | 7488 |
| 45 | 2767 | 2900 | 7542 | 7511 | 2668 | 3065 | 7455 | 7478 | 2668 | 2993 | 7473 | 7482 |
| 46 | 3153 | 2953 | 7529 | 7473 | 3028 | 2967 | 7507 | 7487 | 3343 | 3027 | 7471 | 7488 |
| 47 | 3398 | 3073 | 7450 | 7445 | 3349 | 3017 | 7497 | 7484 | 3050 | 3026 | 7492 | 7491 |
| 48 | 3261 | 3131 | 7421 | 7483 | 2671 | 3057 | 7462 | 7472 | 2655 | 2983 | 7472 | 7493 |
| 49 | 2868 | 3068 | 7442 | 7492 | 3025 | 2957 | 7531 | 7490 | 3336 | 3031 | 7485 | 7479 |
| 50 | 2628 | 2948 | 7523 | 7514 | 3356 | 3012 | 7500 | 7484 | 3058 | 3031 | 7492 | 7478 |
| 51 | 2780 | 2901 | 7562 | 7487 | 2679 | 3071 | 7449 | 7473 | 2654 | 2991 | 7467 | 7488 |
| 52 | 3172 | 2958 | 7535 | 7482 | 3017 | 2970 | 7525 | 7480 | 3325 | 3031 | 7481 | 7493 |
| 53 | 3413 | 3081 | 7438 | 7465 | 3363 | 3021 | 7493 | 7475 | 3079 | 3031 | 7508 | 7490 |
| 54 | 3249 | 3135 | 7410 | 7484 | 2680 | 3074 | 7455 | 7471 | 2645 | 2997 | 7483 | 7478 |

… (1,994 more rows in the original file)
