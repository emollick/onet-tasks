# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## GC-7\_datasheet\_extracts\_May2026.pdf

[Open the file](inputs/GC-7_datasheet_extracts_May2026.pdf) · PDF, 203 KB

```
--- page 1 of 7 ---
GC-7 data-sheet extracts, May 2026
Page 1
GC-7 open positions: data-sheet extracts
Collected by Hannah Clark, May 2026, from the makers' current data sheets. Each extract keeps the maker's wording
and footnotes. Extract order follows the open position list.
Extract
Covers
Data-sheet issue
1
Arrowmere AR5540-I, AR5530-I
DS-AR55xx rev 3.1, Nov 2025
2
Nexford NX-6480-I; Calder CM-1450E, LX-322-I; Pellworth P8M-Q72-I
Various, 2025
3
Hanseo HL4; Tessel TS4X; Winmark WM4
Various, 2025
4
Ostrand OS3; Corvid CE, CN; Veldt VQ
Various, 2025 and 2026
5
Kitamori KLH, KLX, KTX; Norikane NHL, NT, NPA; Elbatron ELR
Catalogs 2026
6
Kitamori KM; Sollis SC ceramics
Catalogs 2026
7
Bramwell and Dunmore chip resistors
2025
8
Larkfield and Osprey clocks
2025
9
Corwin CT508 headers
Rev H, Sep 2024
10
Halvorsen and Marlowe gap pads
2025
11
Stellmark and Ridgeway laminates
2025
12
Maspeth Circuits finishes; Brightwater and Kestrel coatings
2026
Extract 1. Arrowmere AR55xx application processors
Parameter
AR5540-I
AR5530-I
CPU
4 x Cortex-A55, 2.0 GHz
4 x Cortex-A55, 1.8 GHz
Power, maximum sustained, Tj = 100 C
6.8 W
7.1 W
Operating junction temperature
-40 to 105 C
-40 to 105 C
Thermal resistance, junction to lid top
0.90 K/W
0.95 K/W
Package
FCBGA 625, 0.5 mm pitch, 23 x 23
mm flat lid
FCBGA 625, 0.5 mm pitch, 23 x 23
mm flat lid
Height above PCB after reflow
2.85 +/- 0.15 mm
2.85 +/- 0.15 mm
Static force on lid, maximum
150 N, evenly spread
150 N, evenly spread
DRAM interface
LPDDR4, x32, 1 channel pair
LPDDR4, x32, 1 channel pair
Storage interface
PCIe Gen3 x1 root port, eMMC 5.1
PCIe Gen3 x1 root port, eMMC 5.1
Longevity program
Supply to January 2036
Supply to June 2030
Memory controller
SEC-DED ECC is provided in line. With in-line ECC enabled, one eighth of each protected region holds check bits and
cannot be addressed by software. Any region or all of memory can be protected.
Supported LPDDR4 package densities: 16, 32 and 64 Gb. The address decoder does not support non-binary die (12
Gb, 24 Gb).
Board guidelines
VDD_IN (5.0 V): at least 60 uF of ceramic capacitance within 15 mm of the package. This is effective capacitance, after
tolerance, DC bias, temperature and ageing over product life.
PCIe Gen3: PCB trace and via loss no more than 6.0 dB at 4 GHz between the processor and the endpoint ball.

--- page 2 of 7 ---
GC-7 data-sheet extracts, May 2026
Page 2
Extract 2. Other processor candidates
Parameter
NX-6480-I
CM-1450E
LX-322-I
P8M-Q72-I
Power, maximum
sustained
11.0 W
10.0 W
4.9 W
8.4 W
Junction temperature,
max
105 C
105 C
105 C
105 C
Junction to lid (or die) top
0.80 K/W
0.60 K/W (bare die)
1.20 K/W
0.85 K/W
Contact face
23 x 23 mm lid
12 x 14 mm die
23 x 23 mm lid
23 x 23 mm lid
Height after reflow
2.65 +/- 0.15 mm
1.60 +/- 0.15 mm
2.45 +/- 0.15 mm
2.60 +/- 0.15 mm
Static force, max
180 N
110 N
150 N
150 N
DRAM
LPDDR4 x32
DDR4 x72
LPDDR4 x32
LPDDR4 x32
DRAM error protection
In-line SEC-DED, 1/8 of
protected region
reserved
Side-band
SEC-DED
In-line SEC-DED, 1/8 of
protected region
reserved
None. L2 cache has
parity and ECC
LPDDR4 densities
16, 32, 64 Gb. Binary
die only
n/a
16, 32, 64 Gb. Binary
die only
16, 32, 64 Gb. Binary
die only
Storage
PCIe Gen3 x1, eMMC
5.1
PCIe Gen3 x4
PCIe Gen3 x1, eMMC
5.1
PCIe Gen3 x1
VDD_IN ceramic,
effective
80 uF
n/a (12 V core)
60 uF
70 uF
PCB loss budget at 4
GHz
6.0 dB
6.5 dB
6.0 dB
6.0 dB
Longevity
2037
2035
2036
2035
Extract 3. DRAM
Part
Density
Die
Operating Tcase
IDD max, as power
Tcase rise over local
air
HL4-32G-I
32 Gb
2 x 16 Gb
-40 to 95 C (1)
0.8 W
4.0 K/W
HL4-64G-I
64 Gb
4 x 16 Gb
-40 to 95 C (1)
1.1 W
4.0 K/W
HL4-64G-C
64 Gb
4 x 16 Gb
-25 to 85 C
1.1 W
4.0 K/W
WM4L48-IT
48 Gb
2 x 24 Gb
-40 to 95 C (1)
1.0 W
4.0 K/W
TS4X64-I
64 Gb
4 x 16 Gb
-40 to 95 C (1)
1.1 W
4.0 K/W
TS4X64-A
64 Gb
4 x 16 Gb
-40 to 105 C (1)
1.1 W
4.0 K/W
WM4D72-IT, set of 5
72 Gb
5 x 16 Gb
-40 to 95 C (1)
2.4 W (set)
3.0 K/W
(1) Above 85 C case the refresh interval tREFI must be halved. The controller reads MR4 or is set to the 2x rate by software.
All LPDDR4 parts: 200-ball FBGA, 10 x 14.5 mm, 0.8 x 0.65 mm pitch, JEDEC MO-311 ballout. Parts of equal density are drop-in
replacements for one another after memory training.
Tessel industrial and automotive memory longevity program: supply to at least 2035.

--- page 3 of 7 ---
GC-7 data-sheet extracts, May 2026
Page 3
Extract 4. Storage
Part
User
capacity
Rated
P/E
TBW (a)
WAF, 4
KB sync
(b)
Flush time,
max (c)
Operating
Tcase
Power
max
Rise over
local air
CE-64T-I
64 GB
3,000
180 TB
5.5
120 ms
-40 to 85 C
0.9 W
3.5 K/W
CE-64P-I
64 GB
(pSLC)
20,000
1,200 TB
5.5
90 ms
-40 to 85 C
0.9 W
3.5 K/W
OS3-128F-I
128 GB
3,000
360 TB
4.8
140 ms
-40 to 85 C
1.6 W
3.5 K/W
OS3-128H-I
128 GB
3,000
360 TB
2.1
0 (d)
-40 to 85 C
1.7 W
3.5 K/W
OS3-080S-I
80 GB
(pSLC)
30,000
2,300 TB
2.1
0 (d)
-40 to 85 C
1.7 W
3.5 K/W
CN-128H-C
128 GB
3,000
360 TB
2.2
0 (d)
0 to 70 C
1.7 W
3.5 K/W
VQ-256
256 GB
1,000
240 TB
5.2
160 ms
0 to 70 C
1.8 W
3.5 K/W
(a) Host terabytes written, 128 KB sequential writes, 55 C. NAND write budget is user capacity times rated P/E.
(b) Write amplification factor: 4 KB records, each followed by a flush command, drive 80 % full.
(c) Longest time from the last accepted write to all acknowledged data and mapping tables being in NAND, with board power held up. Board
power is required for the whole of this time.
(d) On-board tantalum-polymer capacitors supply the drive. Acknowledged data needs no board power once the input falls.
Ostrand OS3, power-loss protection
OS3 drives are offered with firmware or hardware power-loss protection. Firmware protection (F suffix) journals the
mapping tables so that data already in NAND is not damaged by an unexpected power cut. Writes held in the volatile
buffer are outside its scope. Hardware protection (H and S suffix) adds on-board capacitors, and acknowledged writes
in the buffer are programmed to NAND after input power is lost.
All OS3 drives: PCIe Gen3 x1 or x2, BGA 11.5 x 13 mm, one ballout across the family. Published longevity for I suffix
parts: supply to 2034.
Corvid CE and CN
CE parts: JEDEC eMMC 5.1, BGA 153. Volatile cache can be turned off by the host. Flush time with cache off is
unchanged because mapping tables are still written. CN parts: NVMe, BGA 11.5 x 13 mm, capacitors on board.

--- page 4 of 7 ---
GC-7 data-sheet extracts, May 2026
Page 4
Extract 5. Hold-up capacitors
All aluminum snap-in parts below are 22 mm diameter on 10 mm lead pitch and share one footprint.
Series
Part
uF
Tol.
Endurance (e)
H max
(mm)
Maker note
Kitamori KLH
KLH35-332
3,300
+/-20 %
5,000 h at 105 C
26.5
Long life
Kitamori KLX
KLX35-222
2,200
+/-20 %
8,000 h at 105 C
26.5
Extended life
Kitamori KTX
KTX35-182
1,800
+/-20 %
2,500 h at 125 C
26.5
High temperature
Norikane NHL
NHL35-472
4,700
+/-20 %
10,000 h at 105 C
41.5
Long life, tall can
Norikane NT
NT35-272
2,700
+/-20 %
2,500 h at 125 C
26.5
High temperature
Elbatron ELR
ELR35-332
3,300
+/-20 %
10,000 h at 105 C
26.5
Norikane NPA
NPA35-561
560
+/-20 %
5,000 h at 105 C
13.5
Conductive polymer, SMD.
Adapter land fits one per
slot
(e) At rated voltage and rated temperature. End of life: capacitance change beyond 20 % of the initial measured value, or ESR above 200 %
of the limit. All 35 V rated. Aluminum types: capacitance at -10 C is at least 92 % of the 20 C value.
Life below rated temperature: follow normal industry practice for the capacitor type, or ask the factory.
Extract 6. Ceramic capacitors
Part
Nominal
Tol.
Dielectric
At 5.0 V bias (typ.)
Rated temp.
KM1206X7R0J226M
22 uF
+/-10 %
X7R
58 %
125 C
SC0805X5R1A226
22 uF
+/-20 %
X5R
55 %
85 C
SC1206X5R0J476
47 uF
+/-20 %
X5R
52 %
85 C
KM1206X7R1A226K
22 uF
+/-10 %
X7R
80 %
125 C
KM1210X7R1C226K
22 uF
+/-10 %
X7R
91 %
125 C
SC1206X7R1E106
10 uF
+/-10 %
X7R
93 %
125 C
SC1206X7R1A226
22 uF
+/-10 %
X7R
79 %
125 C
X7R and X5R: capacitance change within +/-15 % over the rated temperature range at 0 V. Ageing: X7R 2.5 % and X5R 5 % per decade
hour, from 1 h after last heat. Case sizes are in the part number (0805, 1206, 1210).

--- page 5 of 7 ---
GC-7 data-sheet extracts, May 2026
Page 5
Extract 7. Chip resistors, 0603
Series
Element and inner
termination
Outer
termination
Qualification
Tests reported
Bramwell RC
Thick film, silver
Ni / matte Sn
Commercial
1,000 h load life, 85/85
Bramwell RCQ
Thick film, silver
Ni / matte Sn
AEC-Q200
1,000 h load life, biased 85/85,
temperature cycling, board flex
Bramwell RAS
Thick film, high-palladium silver,
sealed edge
Ni / matte Sn
AEC-Q200
As RCQ, plus ASTM B809 at 105 C,
1,000 h, change under 1 %
Dunmore DHV
Thick film, silver, double glass
overcoat
Ni / matte Sn
Commercial
3,000 h biased 85/85
Dunmore DSR
Thick film, gold
Ni / matte Sn
AEC-Q200
As RCQ, plus ASTM B809 at 105 C,
1,000 h, change under 1 %
Dunmore DTF
Thin film NiCr, no silver
Ni / matte Sn
AEC-Q200
As RCQ, 25 ppm/C
Extract 8. Real-time clocks
Part
Accuracy as shipped
Over temperature
Ageing, 12 years,
max
Ambient
LT1302
+/-10 ppm at 25 C
Crystal: -0.034 ppm/C2 about 25 C
+/-5 ppm
-40 to 85 C
LT1302S
+/-2 ppm at 25 C
Crystal: -0.034 ppm/C2 about 25 C
+/-5 ppm
-40 to 85 C
OM810
+/-5 ppm
Included, -40 to 85 C
+/-4 ppm
-40 to 85 C
LT3350
+/-3.8 ppm
Included, -40 to 85 C
+/-3 ppm
-40 to 85 C
OT-32T + OM800
+/-2.0 ppm
Included, -40 to 85 C
+/-3 ppm
-40 to 85 C
Extract 9. Corwin CT508 headers
Order code
Contact finish
Retention
Body
Flammability
Rated
CT508-24H-F-G30
Au 0.76 um over Ni
Screw flange
PA66 GF
V-0
105 C, 12 A
CT508-24H-F-GF
Au 0.10 um over Ni
Screw flange
PA66 GF
V-0
105 C, 12 A
CT508-24H-F-AG
Ag 2 um over Ni
Screw flange
PA66 GF
V-0
105 C, 12 A
CT508-24H-F-SN
Sn 4 um over Ni, reflowed
Screw flange
PA66 GF
V-0
105 C, 12 A
CT508-24H-F-SN2
Sn 4 um over Ni, reflowed
Screw flange
PA66
V-2
105 C, 12 A
CT508-24H-N-SN
Sn 4 um over Ni, reflowed
Friction only
PA66 GF
V-0
105 C, 12 A
All variants: 24 positions in two rows of 12, 5.08 mm pitch, height 12.2 mm. Contact resistance as delivered 6 milliohm max. Normal force 1.8
N minimum with CT508 plugs. Mating cycles: gold 0.76 um 200, gold 0.10 um 25, silver 50, tin 25. CT508 headers mate only with CT508
plugs. Published longevity: supply to 2035. Lubricant is not supplied.

--- page 6 of 7 ---
GC-7 data-sheet extracts, May 2026
Page 6
Extract 10. Gap pads
Part
Thickness
(mm)
Base
k
(W/mK)
Compression
limit
Volume
resistivity
TML / CVCM
HT-600S-2.5
2.50 +/- 0.15
Silicone, ceramic filled
6.0
50 %
1e12 ohm cm
0.9 / 0.4 %
HT-350S-2.0
2.00 +/- 0.15
Silicone, ceramic filled
3.5
60 %
1e12
0.8 / 0.3 %
HT-400LV-2.5
2.50 +/- 0.15
Silicone, ceramic filled,
post-cured
4.0
50 %
1e12
0.15 / 0.03 %
MA-300-2.0
2.00 +/- 0.15
Acrylic elastomer, silicone
free
3.0
50 %
1e11
0.6 / 0.1 %
MA-300-2.5
2.50 +/- 0.15
Acrylic elastomer, silicone
free
3.0
50 %
1e11
0.6 / 0.1 %
MA-300-3.0
3.00 +/- 0.15
Acrylic elastomer, silicone
free
3.0
50 %
1e11
0.6 / 0.1 %
MA-550H-2.5
2.50 +/- 0.15
Acrylic elastomer, silicone
free
5.5
50 %
1e11
0.7 / 0.1 %
Assembly pressure (kPa) at compression of
10 %
20 %
30 %
40 %
50 %
HT-600S
32
70
120
180
258
HT-350S
35
75
125
190
275
HT-400LV
38
80
134
200
285
MA-300
35
75
125
185
265
MA-550H
130
270
450
690
1020
Pressure measured at 1 mm/min, peak value, 25 x 25 mm sample, all thicknesses of a series. Thermal conductivity per ASTM D5470,
contact resistance included. TML and CVCM per ASTM E595. All pads UL 94 V-0.
Extract 11. Laminates
Material
Tg, DSC
(C)
Td, 5 % (C)
Z-axis CTE,
50-260 C
T260 / T288 (min)
Cure and filler
Loss at 4 GHz
(dB/in)
SM-135
135
310
4.3 %
12 / 1
Dicy, unfilled
0.80
SM-170D
172
308
3.6 %
14 / 2
Dicy, unfilled
0.72
RW-150F
152
336
3.2 %
45 / 8
Phenolic, filled
0.66
RW-175F
176
345
2.7 %
60 / 20
Phenolic, filled
0.58
SM-180P
180
350
2.8 %
60 / 22
Phenolic, filled
0.60
RW-LL4
185
362
2.6 %
60 / 45
Modified epoxy, filled
0.38
SM-PI85
250
405
1.7 %
60 / 60
Polyimide
0.55
Loss is stripline, 4.5 mil, reverse-treated foil. Add 0.25 dB for each via. All UL 94 V-0.

--- page 7 of 7 ---
GC-7 data-sheet extracts, May 2026
Page 7
Extract 12. Surface finishes and coatings
Maspeth Circuits, finish capability sheet
Finish
Co-planarity
Bare-board storage
Lead-free exposures
Probe pads after
assembly
Immersion silver
under 2 um
12 months, sealed bag
3
Good
Lead-free HASL
up to 25 um
12 months
3
Good
ENIG
under 3 um
12 months or more
5
Good
OSP
under 2 um
6 months
3
Bare copper. Probe pads
must be pasted
Immersion tin
under 2 um
6 months
2
Good
ENEPIG
under 3 um
12 months or more
5
Good
Conformal coatings
Coating
Type
Local removal for rework
UL 746E
Service temp.
Moisture
vapour,
relative
BW-SR40
Silicone (SR)
Siloxane solvent or cut and
peel
Yes
-60 to 200 C
High
BW-AS12
Acrylic resin with 20 %
methyl silicone
Mild solvent
Yes
-55 to 150 C
Medium
BW-AR20
Acrylic (AR)
Mild solvent
Yes
-55 to 125 C
Medium
KP-UR7
Urethane (UR)
None. Not attacked by depot
solvents
Yes
-55 to 130 C
Low
KP-XY
Parylene C (XY)
Micro-abrasion or plasma
only
Yes
-55 to 100 C
Very low
KP-AR3
Acrylic (AR)
Mild solvent
Yes
-55 to 125 C
Medium
J1, probe pads and the processor lid are masked before coating. Coating is applied after in-circuit test.
```

## GC6\_write\_log\_2026-06.csv

[Open the file](inputs/GC6_write_log_2026-06.csv) · CSV table, 26 KB

| # GC-6 s/n 6-00871 | 6 cars | 41 landings | motion trace at 2 Hz. Hourly deltas | MB (1e6). nand\_MB from eMMC vendor health counters. |
|---|---|---|---|---|
| hour | trace\_MB | event\_MB | system\_MB | nand\_MB |
| 2026-06-01 00:00 | 56.4 | 6.1 | 46.6 | 587 |
| 2026-06-01 01:00 | 57.3 | 5.0 | 47.5 | 621 |
| 2026-06-01 02:00 | 57.3 | 5.2 | 45.9 | 602 |
| 2026-06-01 03:00 | 56.7 | 5.3 | 53.2 | 619 |
| 2026-06-01 04:00 | 56.6 | 5.7 | 47.5 | 620 |
| 2026-06-01 05:00 | 59.0 | 8.9 | 49.5 | 631 |
| 2026-06-01 06:00 | 60.8 | 14.8 | 46.4 | 643 |
| 2026-06-01 07:00 | 67.2 | 24.1 | 44.4 | 765 |
| 2026-06-01 08:00 | 72.0 | 29.7 | 47.3 | 843 |
| 2026-06-01 09:00 | 65.0 | 27.0 | 49.7 | 778 |
| 2026-06-01 10:00 | 65.5 | 24.9 | 44.9 | 761 |
| 2026-06-01 11:00 | 65.9 | 30.0 | 50.3 | 768 |
| 2026-06-01 12:00 | 71.2 | 28.5 | 44.3 | 776 |
| 2026-06-01 13:00 | 69.5 | 28.9 | 48.6 | 869 |
| 2026-06-01 14:00 | 63.0 | 24.3 | 48.4 | 767 |
| 2026-06-01 15:00 | 64.5 | 22.0 | 50.8 | 768 |
| 2026-06-01 16:00 | 65.8 | 22.6 | 45.7 | 736 |
| 2026-06-01 17:00 | 71.6 | 36.0 | 52.1 | 850 |
| 2026-06-01 18:00 | 70.2 | 31.5 | 44.9 | 803 |
| 2026-06-01 19:00 | 66.8 | 21.6 | 49.4 | 714 |
| 2026-06-01 20:00 | 63.6 | 22.4 | 45.9 | 686 |
| 2026-06-01 21:00 | 62.7 | 15.5 | 50.7 | 731 |
| 2026-06-01 22:00 | 61.0 | 12.2 | 49.9 | 678 |
| 2026-06-01 23:00 | 58.7 | 10.2 | 46.3 | 625 |
| 2026-06-02 00:00 | 55.3 | 6.8 | 47.9 | 621 |
| 2026-06-02 01:00 | 58.8 | 5.5 | 44.6 | 582 |
| 2026-06-02 02:00 | 56.4 | 5.2 | 50.1 | 621 |
| 2026-06-02 03:00 | 57.4 | 5.6 | 46.0 | 592 |
| 2026-06-02 04:00 | 56.5 | 4.1 | 44.3 | 575 |
| 2026-06-02 05:00 | 58.4 | 9.3 | 47.5 | 632 |
| 2026-06-02 06:00 | 61.1 | 13.7 | 48.8 | 687 |
| 2026-06-02 07:00 | 68.0 | 23.6 | 50.9 | 766 |
| 2026-06-02 08:00 | 69.4 | 33.8 | 50.3 | 767 |
| 2026-06-02 09:00 | 69.4 | 31.5 | 48.6 | 798 |
| 2026-06-02 10:00 | 67.1 | 24.8 | 46.1 | 811 |
| 2026-06-02 11:00 | 67.6 | 24.9 | 48.7 | 737 |
| 2026-06-02 12:00 | 68.9 | 29.3 | 50.5 | 788 |
| 2026-06-02 13:00 | 68.7 | 23.6 | 48.2 | 749 |
| 2026-06-02 14:00 | 64.8 | 21.9 | 51.1 | 732 |
| 2026-06-02 15:00 | 65.8 | 25.0 | 45.1 | 730 |
| 2026-06-02 16:00 | 66.6 | 23.6 | 52.1 | 785 |
| 2026-06-02 17:00 | 72.4 | 33.4 | 48.1 | 907 |
| 2026-06-02 18:00 | 69.5 | 31.8 | 45.9 | 801 |
| 2026-06-02 19:00 | 66.2 | 22.8 | 47.8 | 742 |
| 2026-06-02 20:00 | 62.5 | 17.6 | 45.9 | 678 |
| 2026-06-02 21:00 | 59.5 | 18.1 | 47.9 | 730 |
| 2026-06-02 22:00 | 60.9 | 11.4 | 48.6 | 659 |
| 2026-06-02 23:00 | 57.0 | 8.4 | 49.8 | 599 |
| 2026-06-03 00:00 | 56.5 | 6.5 | 47.8 | 599 |
| 2026-06-03 01:00 | 57.5 | 5.7 | 46.7 | 543 |
| 2026-06-03 02:00 | 56.4 | 5.1 | 48.0 | 585 |
| 2026-06-03 03:00 | 55.2 | 5.1 | 50.3 | 570 |
| 2026-06-03 04:00 | 56.8 | 6.3 | 45.0 | 563 |
| 2026-06-03 05:00 | 58.3 | 8.3 | 42.9 | 611 |
| 2026-06-03 06:00 | 60.3 | 16.1 | 51.7 | 690 |
| 2026-06-03 07:00 | 68.4 | 25.1 | 46.1 | 751 |
| 2026-06-03 08:00 | 68.5 | 31.7 | 50.8 | 830 |
| 2026-06-03 09:00 | 68.4 | 27.2 | 50.6 | 813 |

… (662 more rows in the original file)

## GC7\_dispatch\_bench\_2026-05.csv

[Open the file](inputs/GC7_dispatch_bench_2026-05.csv) · CSV table, 1.5 MB

| # Dispatch cycle bench | build 7.0.0-rc2 | recorded hall-call trace | boards at 25 C lab ambient with bench heatsinks. M. Black 2026-05-29 |   |   |   |
|---|---|---|---|---|---|---|
| # ecc: off \| inline (LPDDR4 carve-out) \| sideband (x72). P8M-Q72 has no DRAM ECC mode. |   |   |   |   |   |   |
| run | soc | ecc | cars | landings | cycle | dispatch\_ms |
| R3103 | AR5540-I | off | 6 | 40 | 1 | 97.4 |
| R3103 | AR5540-I | off | 6 | 40 | 2 | 91.5 |
| R3103 | AR5540-I | off | 6 | 40 | 3 | 95.5 |
| R3103 | AR5540-I | off | 6 | 40 | 4 | 86.3 |
| R3103 | AR5540-I | off | 6 | 40 | 5 | 73.2 |
| R3103 | AR5540-I | off | 6 | 40 | 6 | 100.8 |
| R3103 | AR5540-I | off | 6 | 40 | 7 | 81.7 |
| R3103 | AR5540-I | off | 6 | 40 | 8 | 105.3 |
| R3103 | AR5540-I | off | 6 | 40 | 9 | 71.8 |
| R3103 | AR5540-I | off | 6 | 40 | 10 | 79.9 |
| R3103 | AR5540-I | off | 6 | 40 | 11 | 101.0 |
| R3103 | AR5540-I | off | 6 | 40 | 12 | 88.4 |
| R3103 | AR5540-I | off | 6 | 40 | 13 | 96.1 |
| R3103 | AR5540-I | off | 6 | 40 | 14 | 81.5 |
| R3103 | AR5540-I | off | 6 | 40 | 15 | 87.5 |
| R3103 | AR5540-I | off | 6 | 40 | 16 | 90.7 |
| R3103 | AR5540-I | off | 6 | 40 | 17 | 88.6 |
| R3103 | AR5540-I | off | 6 | 40 | 18 | 105.0 |
| R3103 | AR5540-I | off | 6 | 40 | 19 | 90.0 |
| R3103 | AR5540-I | off | 6 | 40 | 20 | 86.7 |
| R3103 | AR5540-I | off | 6 | 40 | 21 | 81.1 |
| R3103 | AR5540-I | off | 6 | 40 | 22 | 73.4 |
| R3103 | AR5540-I | off | 6 | 40 | 23 | 91.2 |
| R3103 | AR5540-I | off | 6 | 40 | 24 | 75.3 |
| R3103 | AR5540-I | off | 6 | 40 | 25 | 113.4 |
| R3103 | AR5540-I | off | 6 | 40 | 26 | 90.6 |
| R3103 | AR5540-I | off | 6 | 40 | 27 | 73.1 |
| R3103 | AR5540-I | off | 6 | 40 | 28 | 94.4 |
| R3103 | AR5540-I | off | 6 | 40 | 29 | 83.4 |
| R3103 | AR5540-I | off | 6 | 40 | 30 | 84.0 |
| R3103 | AR5540-I | off | 6 | 40 | 31 | 86.5 |
| R3103 | AR5540-I | off | 6 | 40 | 32 | 93.2 |
| R3103 | AR5540-I | off | 6 | 40 | 33 | 83.8 |
| R3103 | AR5540-I | off | 6 | 40 | 34 | 78.5 |
| R3103 | AR5540-I | off | 6 | 40 | 35 | 82.3 |
| R3103 | AR5540-I | off | 6 | 40 | 36 | 81.5 |
| R3103 | AR5540-I | off | 6 | 40 | 37 | 81.5 |
| R3103 | AR5540-I | off | 6 | 40 | 38 | 100.5 |
| R3103 | AR5540-I | off | 6 | 40 | 39 | 94.1 |
| R3103 | AR5540-I | off | 6 | 40 | 40 | 89.3 |
| R3103 | AR5540-I | off | 6 | 40 | 41 | 99.1 |
| R3103 | AR5540-I | off | 6 | 40 | 42 | 92.1 |
| R3103 | AR5540-I | off | 6 | 40 | 43 | 86.4 |
| R3103 | AR5540-I | off | 6 | 40 | 44 | 98.1 |
| R3103 | AR5540-I | off | 6 | 40 | 45 | 91.2 |
| R3103 | AR5540-I | off | 6 | 40 | 46 | 80.6 |
| R3103 | AR5540-I | off | 6 | 40 | 47 | 73.5 |
| R3103 | AR5540-I | off | 6 | 40 | 48 | 83.0 |
| R3103 | AR5540-I | off | 6 | 40 | 49 | 83.0 |
| R3103 | AR5540-I | off | 6 | 40 | 50 | 78.9 |
| R3103 | AR5540-I | off | 6 | 40 | 51 | 87.6 |
| R3103 | AR5540-I | off | 6 | 40 | 52 | 99.8 |
| R3103 | AR5540-I | off | 6 | 40 | 53 | 92.1 |
| R3103 | AR5540-I | off | 6 | 40 | 54 | 88.8 |
| R3103 | AR5540-I | off | 6 | 40 | 55 | 92.3 |
| R3103 | AR5540-I | off | 6 | 40 | 56 | 83.7 |
| R3103 | AR5540-I | off | 6 | 40 | 57 | 85.3 |

… (43,943 more rows in the original file)

## GCB-7\_candidate\_parts\_BL-7-03.xlsx

[Open the file](inputs/GCB-7_candidate_parts_BL-7-03.xlsx) · Excel workbook, 15 KB

**Sheet: Open positions**

| GCB-7 CPU board, open positions |   |   |   |
|---|---|---|---|
| List BL-7-03, 22 May 2026. W. Hunt, Purchasing. Everything not listed here is already frozen on the rev A BOM. |   |   |   |
| Ref | Position | Qty per board | Notes |
| U1 | Processor (SoC) | 1 | Balls differ between makers. Layout has not started, so any of the six can be taken |
| U2 | DRAM | 1 | 200-ball LPDDR4 candidates share the JEDEC footprint. U2-07 is a five-chip set |
| U3 | Main storage | 1 | Soldered, BGA. eMMC or NVMe |
| C201-C203 | Hold-up bank | 1 to 3, same part in every slot fitted | Across the 24 V bus, after the isolation diode |
| C310-C315 | 5 V bulk ceramic (VDD\_IN) | 6 | All six slots fitted |
| R (all 0603) | Chip resistors, 0603 | 214 | One series for the whole board. Price is per piece |
| U7 | Real-time clock | 1 |   |
| J1 | Field wiring header | 1 | Mates with the harness already in the cabinet |
| TP1 | Processor heat-path pad | 1 | 23 x 23 mm, processor lid to enclosure rear-plate boss. Price is per cut piece |
| PCB | Bare board laminate | 1 | 12 layers, 2.0 mm. Price is the finished bare board less surface finish |
| FIN | Surface finish | 1 | Adder to the bare-board price |
| COAT | Conformal coating | 1 | Price is material and application per board |

**Sheet: Candidates**

| Candidate parts, quotes valid to 30 Sep 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Headline figures only, from the first page of each data sheet. Lifecycle is the distributor portal status on 22 May 2026. Lead time is weeks after receipt of order. Stock is distributor stock we can reserve. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ref | Candidate | Maker | Part number | Description | Headline figures | Temp range (C) | Lifecycle 22-May-26 | AVL | USD each @500 | USD each @1k | USD each @10k | Lead (wk) | Stock | Notes |
| U1 | U1-01 | Calder Micro | CM-1450E | SoC, x86-64 quad, 1.8 GHz | 10 W; DDR4 x72 ECC; PCIe Gen3; FCBGA 1090 | -40..105 Tj | Active | Approved | 61 | 58.5 | 55 | 12 | 0 | Mei has the eval board |
| U1 | U1-02 | Nexford Semiconductor | NX-6480-I | SoC, 2x A76 + 4x A55, 2.2/1.8 GHz | 11 W; LPDDR4; PCIe Gen3 x1; eMMC 5.1 | -40..105 Tj | Active | Approved | 31.4 | 29.9 | 27.2 | 10 | 220 | Fastest on the bench. Good pricing from the NY rep |
| U1 | U1-03 | Arrowmere Semiconductor | AR5530-I | SoC, quad A55, 1.8 GHz | 7.1 W; LPDDR4; PCIe Gen3 x1; eMMC 5.1 | -40..105 Tj | Active | Approved | 29.9 | 28.4 | 26.1 | 9 | 400 | Previous generation of AR5540 |
| U1 | U1-04 | Pellworth Devices | P8M-Q72-I | SoC, quad A72, 1.6 GHz | 8.4 W; LPDDR4; PCIe Gen3 x1 | -40..105 Tj | Active | Approved | 33.2 | 31.6 | 29.5 | 11 | 90 |   |
| U1 | U1-05 | Arrowmere Semiconductor | AR5540-I | SoC, quad A55, 2.0 GHz | 6.8 W; LPDDR4; PCIe Gen3 x1; eMMC 5.1 | -40..105 Tj | Active | Approved | 34.85 | 33.1 | 30.4 | 11 | 130 |   |
| U1 | U1-06 | Calder Micro | LX-322-I | SoC, dual A55, 1.8 GHz | 4.9 W; LPDDR4; PCIe Gen3 x1; eMMC 5.1 | -40..105 Tj | Active | Approved | 22.6 | 21.35 | 19.8 | 8 | 600 | Lowest power |
| U2 | U2-01 | Hanseo Memory | HL4-32G-I | LPDDR4-3200 32 Gb (4 GB) x32, 200-ball | 4 GB | -40..95 Tc | Active | Approved | 15.2 | 14.45 | 13.3 | 9 | 2100 |   |
| U2 | U2-02 | Hanseo Memory | HL4-64G-I | LPDDR4-3200 64 Gb (8 GB) x32, 200-ball | 8 GB | -40..95 Tc | Active | Approved | 23.9 | 22.8 | 21.2 | 8 | 1400 | Same family as GC-6 |
| U2 | U2-03 | Winmark Memory | WM4L48-IT | LPDDR4-3200 48 Gb (6 GB) x32, 200-ball | 6 GB | -40..95 Tc | Active | Approved | 20.4 | 19.5 | 18.1 | 8 | 950 | Nice middle option |
| U2 | U2-04 | Hanseo Memory | HL4-64G-C | LPDDR4-3200 64 Gb (8 GB) x32, 200-ball | 8 GB | -25..85 Tc | Active | Approved | 21.9 | 20.9 | 19.4 | 6 | 3800 |   |
| U2 | U2-05 | Tessel Semiconductor | TS4X64-A | LPDDR4-3200 64 Gb (8 GB) x32, 200-ball, automotive | 8 GB | -40..105 Tc | Active | Approved | 41.5 | 39.8 | 37.5 | 16 | 12 |   |
| U2 | U2-06 | Tessel Semiconductor | TS4X64-I | LPDDR4-3200 64 Gb (8 GB) x32, 200-ball | 8 GB | -40..95 Tc | Active | Approved | 28.6 | 27.3 | 25.6 | 26 | 0 | Allocation. Quoted 26 wk ARO, firm |
| U2 | U2-07 | Winmark Memory | WM4D72-IT (set of 5) | DDR4-2666 x72 set, 8 GB + ECC | 8 GB + ECC | -40..95 Tc | Active | Approved | 36 | 34.4 | 32 | 10 | 500 | Only with CM-1450E |
| U3 | U3-01 | Corvid Flash | CE-64T-I | eMMC 5.1, 64 GB, 3D TLC | 64 GB; TBW 180 TB | -40..85 Tc | Active | Approved | 17.9 | 17 | 15.9 | 8 | 700 | Same family as GC-6 |
| U3 | U3-02 | Veldt Storage | VQ-256 | NVMe BGA SSD, 256 GB, QLC | 256 GB; TBW 240 TB | 0..70 Tc | Active | Approved | 27 | 25.8 | 24.2 | 6 | 1500 |   |
| U3 | U3-03 | Ostrand Storage | OS3-128F-I | NVMe BGA SSD, 128 GB, 3D TLC | 128 GB; TBW 360 TB; power-loss protection | -40..85 Tc | Active | Approved | 30.8 | 29.4 | 27.6 | 9 | 310 |   |
| U3 | U3-04 | Corvid Flash | CE-64P-I | eMMC 5.1, 64 GB, pSLC | 64 GB; TBW 1,200 TB | -40..85 Tc | Active | Approved | 31.5 | 30.1 | 28.4 | 10 | 160 | Endurance is enormous |
| U3 | U3-05 | Corvid Flash | CN-128H-C | NVMe BGA SSD, 128 GB, 3D TLC | 128 GB; TBW 360 TB; power-loss protection | 0..70 Tc | Active | Approved | 33.9 | 32.4 | 30.5 | 8 | 420 |   |
| U3 | U3-06 | Ostrand Storage | OS3-128H-I | NVMe BGA SSD, 128 GB, 3D TLC | 128 GB; TBW 360 TB; power-loss protection | -40..85 Tc | Active | Approved | 39.6 | 37.9 | 35.8 | 10 | 85 |   |
| U3 | U3-07 | Ostrand Storage | OS3-080S-I | NVMe BGA SSD, 80 GB, pSLC | 80 GB; TBW 2,300 TB; power-loss protection | -40..85 Tc | Active | Approved | 57 | 54.6 | 51.9 | 12 | 40 |   |
| C201-C203 | C2-01 | Kitamori Capacitor | KLH35-332 | Al electrolytic, snap-in, 3,300 uF 35 V | 5,000 h / 105 C; 22 dia | -40..105 | Active | Approved | 1.84 | 1.72 | 1.49 | 8 | 5200 | On GC-6 today |
| C201-C203 | C2-02 | Kitamori Capacitor | KLX35-222 | Al electrolytic, snap-in, 2,200 uF 35 V | 8,000 h / 105 C; 22 dia | -40..105 | Active | Approved | 2.3 | 2.15 | 1.88 | 9 | 2400 |   |
| C201-C203 | C2-03 | Elbatron | ELR35-332 | Al electrolytic, snap-in, 3,300 uF 35 V | 10,000 h / 105 C; 22 dia | -40..105 | Active | Not on AVL | 2.1 | 1.95 | 1.71 | 5 | 9000 | Rep dropped samples in April |
| C201-C203 | C2-04 | Norikane | NHL35-472 | Al electrolytic, snap-in, 4,700 uF 35 V | 10,000 h / 105 C; 22 dia | -40..105 | Active | Approved | 3.45 | 3.2 | 2.85 | 10 | 800 |   |
| C201-C203 | C2-05 | Norikane | NT35-272 | Al electrolytic, snap-in, 2,700 uF 35 V | 2,500 h / 125 C; 22 dia | -40..125 | Active | Approved | 3.8 | 3.55 | 3.12 | 18 | 160 |   |
| C201-C203 | C2-06 | Kitamori Capacitor | KTX35-182 | Al electrolytic, snap-in, 1,800 uF 35 V | 2,500 h / 125 C; 22 dia | -40..125 | Active | Approved | 2.95 | 2.75 | 2.44 | 14 | 600 |   |
| C201-C203 | C2-07 | Norikane | NPA35-561 | Conductive polymer, SMD, 560 uF 35 V | 5,000 h / 105 C; 12.5 dia | -55..105 | Active | Approved | 1.5 | 1.38 | 1.2 | 8 | 12000 |   |
| C310-C315 | C3-01 | Kitamori Capacitor | KM1206X7R0J226M | MLCC 22 uF 6.3 V 1206 +/-10% | X7R | -55..125 | Active | Approved | 0.108 | 0.098 | 0.081 | 10 | 60000 |   |
| C310-C315 | C3-02 | Sollis Ceramics | SC0805X5R1A226 | MLCC 22 uF 10 V 0805 +/-20% | X5R | -55..85 | Active | Approved | 0.068 | 0.061 | 0.048 | 8 | 120000 |   |
| C310-C315 | C3-03 | Sollis Ceramics | SC1206X5R0J476 | MLCC 47 uF 6.3 V 1206 +/-20% | X5R | -55..85 | Active | Approved | 0.155 | 0.142 | 0.119 | 8 | 44000 | Most microfarads per slot |
| C310-C315 | C3-04 | Kitamori Capacitor | KM1206X7R1A226K | MLCC 22 uF 10 V 1206 +/-10% | X7R | -55..125 | Active | Approved | 0.204 | 0.187 | 0.158 | 11 | 8000 |   |
| C310-C315 | C3-05 | Kitamori Capacitor | KM1210X7R1C226K | MLCC 22 uF 16 V 1210 +/-10% | X7R | -55..125 | Active | Approved | 0.335 | 0.31 | 0.262 | 11 | 15000 |   |
| C310-C315 | C3-06 | Sollis Ceramics | SC1206X7R1E106 | MLCC 10 uF 25 V 1206 +/-10% | X7R | -55..125 | Active | Approved | 0.128 | 0.117 | 0.096 | 8 | 90000 |   |
| C310-C315 | C3-07 | Sollis Ceramics | SC1206X7R1A226 | MLCC 22 uF 10 V 1206 +/-10% | X7R | -55..125 | Active | Approved | 0.224 | 0.205 | 0.173 | 11 | 20000 |   |
| R | R-01 | Bramwell Resistive | RC0603 series | Thick film chip 0603 1% | General purpose | -55..155 | Active | Approved | 0.0031 | 0.0025 | 0.0014 | 6 | reels | On GC-6 today |
| R | R-02 | Bramwell Resistive | RCQ0603 series | Thick film chip 0603 1% | AEC-Q200 | -55..155 | Active | Approved | 0.0048 | 0.004 | 0.0026 | 6 | reels |   |
| R | R-03 | Dunmore Components | DTF0603 series | Thin film chip 0603 0.5% | 25 ppm/C | -55..155 | Active | Approved | 0.052 | 0.044 | 0.031 | 12 | reels |   |
| R | R-04 | Bramwell Resistive | RAS0603 series | Thick film chip 0603 1% | AEC-Q200; ASTM B809 tested | -55..155 | Active | Approved | 0.014 | 0.0118 | 0.0079 | 8 | reels |   |
| R | R-05 | Dunmore Components | DHV0603 series | Thick film chip 0603 1%, double glass overcoat | Moisture load-life grade | -55..155 | Active | Approved | 0.0066 | 0.0055 | 0.0035 | 8 | reels | Good humidity numbers |
| R | R-06 | Dunmore Components | DSR0603 series | Thick film chip 0603 1% | AEC-Q200; ASTM B809 tested | -55..155 | Active | Approved | 0.0158 | 0.0132 | 0.0091 | 9 | reels |   |
| U7 | U7-01 | Larkfield Timing | LT1302 | RTC with integrated 32.768 kHz crystal | +/-10 ppm at 25 C | -40..85 | Active | Approved | 0.92 | 0.86 | 0.74 | 6 | 11000 | On GC-6 today |
| U7 | U7-02 | Larkfield Timing | LT1302S | RTC with integrated crystal, selected | +/-2 ppm at 25 C | -40..85 | Active | Approved | 1.35 | 1.27 | 1.1 | 8 | 3000 |   |
| U7 | U7-03 | Osprey MEMS | OM810 | RTC with MEMS resonator | +/-5 ppm -40..85 | -40..85 | Active | Approved | 2.35 | 2.2 | 1.95 | 8 | 2600 |   |
| U7 | U7-04 | Larkfield Timing | LT3350 | RTC with temperature-compensated crystal | +/-3.8 ppm -40..85 | -40..85 | Active | Approved | 2.95 | 2.8 | 2.45 | 9 | 1900 |   |
| U7 | U7-05 | Osprey MEMS | OT-32T + OM800 | TCXO module plus RTC | +/-2.0 ppm -40..85 | -40..85 | Active | Approved | 6.4 | 6.05 | 5.5 | 10 | 700 |   |
| J1 | J1-01 | Corwin Interconnect | CT508-24H-F-G30 | Header, 24 pos, 5.08 mm, screw flange | Gold 0.76 um over Ni | -40..105 | Active | Approved | 6.9 | 6.55 | 5.9 | 9 | 340 | Joe's pick |
| J1 | J1-02 | Corwin Interconnect | CT508-24H-F-GF | Header, 24 pos, 5.08 mm, screw flange | Gold flash 0.10 um over Ni | -40..105 | Active | Approved | 5.2 | 4.9 | 4.4 | 7 | 1500 | On GC-6 today |
| J1 | J1-03 | Corwin Interconnect | CT508-24H-F-AG | Header, 24 pos, 5.08 mm, screw flange | Silver 2 um over Ni | -40..105 | Active | Approved | 4.9 | 4.65 | 4.2 | 10 | 200 |   |
| J1 | J1-04 | Corwin Interconnect | CT508-24H-N-SN | Header, 24 pos, 5.08 mm, no flange | Tin 4 um over Ni, reflowed | -40..105 | Active | Approved | 3.4 | 3.2 | 2.85 | 6 | 2600 |   |
| J1 | J1-05 | Corwin Interconnect | CT508-24H-F-SN2 | Header, 24 pos, 5.08 mm, screw flange, economy body | Tin 4 um over Ni, reflowed | -40..105 | Active | Approved | 3.55 | 3.35 | 2.95 | 6 | 1900 |   |
| J1 | J1-06 | Corwin Interconnect | CT508-24H-F-SN | Header, 24 pos, 5.08 mm, screw flange | Tin 4 um over Ni, reflowed | -40..105 | Active | Approved | 4.15 | 3.9 | 3.5 | 8 | 900 | On GC-5 |
| TP1 | TP-01 | Halvorsen Thermal | HT-600S-2.5 | Gap pad 2.5 mm, silicone | 6.0 W/mK | -50..180 | Active | Approved | 2.1 | 1.95 | 1.7 | 5 | 4000 | Best k for the money |
| TP1 | TP-02 | Halvorsen Thermal | HT-350S-2.0 | Gap pad 2.0 mm, silicone | 3.5 W/mK | -50..180 | Active | Approved | 1.55 | 1.42 | 1.25 | 5 | 6000 |   |
| TP1 | TP-03 | Marlowe Materials | MA-300-2.0 | Gap pad 2.0 mm, acrylic elastomer | 3.0 W/mK | -40..125 | Active | Approved | 3.7 | 3.45 | 3.05 | 8 | 900 |   |
| TP1 | TP-04 | Marlowe Materials | MA-300-2.5 | Gap pad 2.5 mm, acrylic elastomer | 3.0 W/mK | -40..125 | Active | Approved | 4.35 | 4.05 | 3.6 | 9 | 350 |   |
| TP1 | TP-05 | Marlowe Materials | MA-300-3.0 | Gap pad 3.0 mm, acrylic elastomer | 3.0 W/mK | -40..125 | Active | Approved | 4.95 | 4.6 | 4.1 | 9 | 300 |   |
| TP1 | TP-06 | Halvorsen Thermal | HT-400LV-2.5 | Gap pad 2.5 mm, low-outgassing silicone | 4.0 W/mK | -50..180 | Active | Approved | 2.9 | 2.7 | 2.35 | 6 | 1800 | Low bleed |

… (20 more rows in the original file)

## HD-2217\_field\_harness.pdf

[Open the file](inputs/HD-2217_field_harness.pdf) · PDF, 42 KB

```
TREMONT & VAIL ELEVATOR COMPANY, NEW YORK NY
FIELD HARNESS, GROUP CONTROLLER J1
Drawing HD-2217   rev F
Sheet 1 of 1
Drawn L. Vargas / A. Ellis   9 OCT 2019
Scale NTS
P1 PLUG, WIRE SIDE
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
Flange screws, M2.5, 2 pl.
24 conductors to cabinet terminal rail TB4, 1.8 m, 18 AWG stranded tinned copper, 300 V, in gray loom
Pin
Signal
Pin
Signal
Pin
Signal
1
24 V field +
9
Hall call row 5
17
Car position 3
2
24 V field return
10
Hall call row 6
18
Car position 4
3
Hall call col A
11
Hall call row 7
19
Lantern strobe
4
Hall call col B
12
Hall call row 8
20
Fire service phase I
5
Hall call row 1
13
Landing lock group
21
Lobby panel A
6
Hall call row 2
14
Car position 0
22
Lobby panel B
7
Hall call row 3
15
Car position 1
23
Spare
8
Hall call row 4
16
Car position 2
24
Shield
PARTS
Item
Qty
Part
Maker
Finish / material
1
1
CT508-24P-F plug housing
Corwin
PA66 GF, V-0, with flange screws
2
24
CT508-C18-SN crimp contact
Corwin
CuSn, 3 to 5 um Sn over Ni, reflowed
3
24
Wire, 18 AWG, 300 V
Any UL 1015
Tinned copper
4
1
Loom, 16 mm
Any
Gray
5
2
Marker HD-2217-F
T&V
NOTES
1. Installed at the job. Crimp with CT508 hand tool, pull test 1 in 10.
2. Signals 5 to 24 V DC, 5 to 80 mA. Pins 1 and 2: 3 A maximum.
3. Same harness for GC-5, GC-6 and later. Plug and contacts cannot
    be replaced without re-terminating.
4. Cabinet door slam and rail vibration reach the plug. Tighten
    both flange screws to 0.3 N m.
5. Rev F: contact finish note clarified, no change to parts.
```

## ME-7-011\_GCB-7\_floor\_plan\_and\_stack.pdf

[Open the file](inputs/ME-7-011_GCB-7_floor_plan_and_stack.pdf) · PDF, 43 KB

```
--- page 1 of 2 ---
TREMONT & VAIL ELEVATOR COMPANY, NEW YORK NY
GCB-7 FLOOR PLAN, OPEN POSITIONS
Drawing ME-7-011   rev B
Sheet 1 of 2
Drawn A. Ellis   17 JUN 2026
Scale 1.4:1 (mm)
ZONE A
ZONE B
ZONE C
U1
rear side
U2
rear side
C310 to C315
1206 max, rear side
C201
dia 22
C202
dia 22
C203
dia 22
U3
BGA
U7
J1
2 x 12 pos, 5.08 mm, harness side
PWR
frozen
ETH
frozen
PCIe x1
190
150
NOTES
1. Viewed from the top (door) side. Board mounts upright, zone A up.
2. Top side parts 28.0 mm high at most. Inside of door at 31.
3. C201 to C203: one 22 mm snap-in land per slot, 10 mm lead
pitch. Fit one, two or three. Parts fitted are in parallel.
No room for a fourth.
4. C310 to C315: six 1206 lands, all on VDD_IN, within 15 mm
of U1. Land will take 0805 or 1206.
5. PCIe pair from U1 to U3: 7.8 in. routed, ball to ball, with
four vias in the path.
6. Chip resistors, 214 pieces 0603, both sides, all zones.
7. U1, U2 and C310 to C315 are on the rear side and shown
through the board. U1 faces the rear plate. See sheet 2.
8. U1 lid, J1 and probe pads are masked from coating.
9. U1 pattern shown for the 625 ball package. Pattern follows
the processor chosen. Lid contact center does not move.

--- page 2 of 2 ---
TREMONT & VAIL ELEVATOR COMPANY, NEW YORK NY
PROCESSOR TO REAR PLATE STACK
Drawing ME-7-011   rev B
Sheet 2 of 2
Drawn A. Ellis   17 JUN 2026
Scale NTS (mm)
REAR PLATE, 5 mm ALUMINUM
BOSS, 26 x 26, FLAT 0.05
TP1 (gap pad)
U1
PCB, rear side up
H = 4.20 +/- 0.20
h (U1)
NOTES
1. H is boss face to PCB rear surface at U1 with the four corner standoffs seated and screws at 0.6 N m. Tolerance covers standoffs, board flatness and boss machining.
2. h is U1 height above the PCB after reflow, from the processor maker.
3. Pad is cut 23 x 23 and covers the full lid.
4. Nothing else touches the rear plate. The plate is fixed. Boss height cannot change in field enclosures.
```

## PCN\_register\_GC-7\_2026-07-09.pdf

[Open the file](inputs/PCN_register_GC-7_2026-07-09.pdf) · PDF, 41 KB

```
PCN register extract, 9 July 2026
Page 1
PCN register, notices touching GC-7 candidate parts
Printed by Wanda Hunt, Purchasing, 9 July 2026. Three notices. Supplier text is reproduced as received.
Arrowmere Semiconductor PCN 26-0417
Field
Entry
Issued
12 June 2026
Parts
AR5540-I, AR5540-C (all speed grades)
Title
Second assembly site and lid change
Effective
All shipments with date code 2628 and later
Class
Minor. No change to die, ballout, firmware or data sheet electrical limits
Assembly is added at our Penang site. Both sites move to a thinner nickel-plated copper lid, 23 x 23 mm, flatness 0.05
mm. Junction-to-lid thermal resistance is unchanged at 0.90 K/W. Package height above PCB after reflow is now 2.45
+/- 0.15 mm (was 2.85 +/- 0.15 mm). Maximum static lid force is unchanged. Old-lid stock is exhausted and cannot be
ordered. The data sheet will be updated at its next revision.
Hanseo Memory EOL 26-08
Field
Entry
Issued
1 June 2026
Parts
HL4-64G-I, HL4-64G-C
Title
End of life, 1x nm LPDDR4 64 Gb
Last-time-buy
orders
30 November 2026, non-cancellable
Last shipments
31 May 2027
Replacement
None in LPDDR4. Hanseo recommends LPDDR5
Capacity on this node is moving to other products. The 32 Gb parts (HL4-32G) are not affected and are in production
with no end date announced. Distributor stock is sold as is until gone.
Ostrand Storage PCN 2026-11
Field
Entry
Issued
20 May 2026
Parts
OS3 family, all suffixes
Title
Firmware 4.2.1 shipped from factory
Effective
August 2026 date codes
Class
Minor
Corrects the reported temperature in SMART attribute 2, which read 3 C low. No change to performance, endurance,
power-loss behavior or interface.
```

## PRS-GC7-014\_revD\_CPU\_board\_requirements.docx

[Open the file](inputs/PRS-GC7-014_revD_CPU_board_requirements.docx) · Word document, 41 KB

#### PRS-GC7-014 rev D: GC-7 group controller, CPU board GCB-7

Owner: Rebecca Morris, program manager. Engineering: Karen Franklin. Dispatch software: Mei Black. Approved by the Change Board 24 June 2026.

| **Rev** | **Date**    | **Change**                                                    |
|---------|-------------|---------------------------------------------------------------|
| A       | 12 Jan 2026 | First issue                                                   |
| B       | 3 Mar 2026  | Memory raised from 2 GB to 4 GB. Motion trace raised to 10 Hz |
| C       | 11 May 2026 | Service life 12 years (was 10). Section 9 added               |
| D       | 24 Jun 2026 | Material cost ceiling set at \$146.00. Pilot quantity 40      |

##### 1. What it is

GC-7 replaces the CPU board inside the group controller that assigns hall calls to cars, for groups of two to eight cars and up to 60 landings. It goes into new cabinets and into the GC-5 and GC-6 cabinets already in the field. In a field upgrade the mechanic swaps the CPU board only. The enclosure, the RIO-4 relay board, the COM-2 board, the 24 V supply and the field harness all stay. Each controller runs around the clock.

Volumes: 40 pilot boards, then 900 boards a year from first production in February 2027 through December 2033.

##### 2. Documents that go with this one

SP-112 component selection and sourcing; TR-0388 enclosure thermal test; HD-2217 field harness; GCB-7 floor plan ME-7-011; IPC-4101 (laminates); IPC-6012 class 2; UL 94; UL 746E. Elevator controller listing to ASME A17.5 / CSA B44.1 is handled at cabinet level and is not part of this board-level selection.

##### 3. Environment

| **No.** | **Requirement**                                                                                                                                                                                                                | **Class** | **Verify**           |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------|----------------------|
| 3.1     | Air in the cabinet around the enclosure: -10 to +50 C.                                                                                                                                                                         | 1         | Analysis, test       |
| 3.2     | For wear-out calculations use this profile of cabinet air temperature: 25 C for 30 % of the time, 40 C for 45 %, 50 C for 25 %.                                                                                                | 1         | Analysis             |
| 3.3     | Humidity 10 to 95 %, non-condensing. Enclosure is gasketed (IP54), with no fan and no vents. No fan may be added.                                                                                                              | 1         | Inspection           |
| 3.4     | Machine rooms include penthouses, basements and sub-basements, some next to laundries and sewage ejector pits. The board shall not fail through corrosion in any machine-room atmosphere where our controllers are in service. | 1         | Analysis, field data |
| 3.5     | Nothing on the CPU board shall degrade another assembly in the same enclosure over the service life.                                                                                                                           | 1         | Analysis             |

##### 4. Function

| **No.** | **Requirement**                                                                                                                                                                                                                                                                | **Class** | **Verify**     |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------|----------------|
| 4.1     | Dispatch cycle time at eight cars and 60 landings: 99.9th percentile no more than 250 ms, in the configuration shipped.                                                                                                                                                        | 1         | Bench data     |
| 4.2     | Memory protected by single-error-correcting ECC across the whole of main memory.                                                                                                                                                                                               | 1         | Analysis       |
| 4.3     | Memory available to software, after any ECC overhead, at least 4.0 GB. (Measured peak on 7.0.0-rc2 is 3.3 GB. The rest is for growth. Memory is soldered and cannot be added in the field.)                                                                                    | 2         | Analysis       |
| 4.4     | User storage at least 40 GB.                                                                                                                                                                                                                                                   | 2         | Inspection     |
| 4.5     | Storage shall not reach its rated write endurance within the service life, with eight cars, motion trace at 10 Hz. Trace volume scales with sample rate and with cars. Event volume scales with cars. System volume does not change.                                           | 1         | Analysis       |
| 4.6     | The board shall ride through a 24 V interruption of 40 ms without a reset.                                                                                                                                                                                                     | 1         | Analysis, test |
| 4.7     | When 24 V is lost, every record the software has committed shall survive. If the storage device needs board power to finish this, the board shall supply it for 15 ms (detection) plus the device maximum flush time. 4.6 and 4.7 run concurrently. Both apply at end of life. | 1         | Analysis, test |
| 4.8     | With no network time source, clock error shall stay within 60 s in any 90-day period, over the full temperature range, at any point in the service life, without recalibration.                                                                                                | 2         | Analysis       |
| 4.9     | 5 V bulk capacitance per the SoC maker's minimum, worst case.                                                                                                                                                                                                                  | 1         | Analysis       |

##### 5. Life and margins

| **No.** | **Requirement**                                                                                                                                                                           | **Class** | **Verify**           |
|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------|----------------------|
| 5.1     | Service life 12 years of continuous operation with no scheduled replacement of any part on the board.                                                                                     | 1         | Analysis             |
| 5.2     | At 50 C cabinet air and maximum sustained power, every part shall be at least 5 C below its maximum rated temperature, at the point where the maker rates it (junction, case or ambient). | 1         | Analysis             |
| 5.3     | Field wiring contacts at J1: no more than 20 milliohm per contact for 12 years with no re-seating.                                                                                        | 1         | Analysis, field data |

##### 6. Mechanical and materials

| **No.** | **Requirement**                                                                                                                                                                                            | **Class** | **Verify** |
|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------|------------|
| 6.1     | Parts on the top side no taller than 28.0 mm. Positions, slots and stack-up per ME-7-011.                                                                                                                  | 1         | Inspection |
| 6.2     | J1 mates with and is retained by the harness plug in HD-2217. The harness is not changed.                                                                                                                  | 1         | Inspection |
| 6.3     | Plastic parts UL 94 V-0.                                                                                                                                                                                   | 1         | Data sheet |
| 6.4     | RoHS compliant, lead-free assembly. The laminate shall meet the minimum properties of IPC-4101/126 or IPC-4101/129.                                                                                        | 1         | Data sheet |
| 6.5     | Surface finish: co-planarity within 10 um for 0.5 mm pitch BGA, bare-board storage of 12 months, and three lead-free exposures. Bare probe pads stay accessible to the in-circuit tester.                  | 1         | Data sheet |
| 6.6     | Board is conformally coated, UL 746E recognized. The Maspeth depot must be able to remove the coating locally, rework and recoat.                                                                          | 1         | Data sheet |
| 6.7     | Processor heat-path pad: compression between 10 % and 50 % of pad thickness at every tolerance extreme, including the pad's own. Force on the processor within its maker's limit. Electrically insulating. | 1         | Analysis   |
| 6.8     | PCB trace loss on the NVMe link within the SoC maker's budget, if NVMe is used.                                                                                                                            | 2         | Analysis   |

##### 7. Cost and supply

| **No.** | **Requirement**                                                                                                           | **Class** | **Verify**         |
|---------|---------------------------------------------------------------------------------------------------------------------------|-----------|--------------------|
| 7.1     | Material cost of the twelve open positions, added together, no more than \$146.00 per board, priced as set out in SP-112. | 2         | BOM roll-up        |
| 7.2     | Pilot material for 40 boards on our dock by 2 October 2026. Production material on our dock by 1 February 2027.           | 2         | Purchasing         |
| 7.3     | Supply assured through December 2033.                                                                                     | 2         | Supplier documents |

##### 8. How to calculate

Use each maker's maximum sustained power for temperature and life alike. Dispatch load is steady, so there is no duty-cycle credit. Include conversion loss. Use maximum or minimum data-sheet values, not typical ones, where both are given. Ignore placement attrition and freight in the cost roll-up.

##### 9. Deviations

Class 1 requirements cover safety, data integrity, field life and fit with the installed base. They are not open to deviation. Class 2 requirements may be deviated by the Change Board on a written request that states the requirement, the size of the miss, the options and what each costs over the life of the product. The program manager signs for the Change Board.

##### Appendix A. Fixed board facts for selection

| **Item**                                                                      | **Value**                                            |
|-------------------------------------------------------------------------------|------------------------------------------------------|
| Everything on GCB-7 outside the open positions (Ethernet, supervisors, logic) | 1.9 W                                                |
| Conversion efficiency, 24 V bus to all loads on GCB-7                         | 88 %                                                 |
| 24 V bus, lowest steady value at the board                                    | 21.6 V                                               |
| 24 V regulator input at which the board drops out                             | 10.0 V                                               |
| Loads on the hold-up bank                                                     | GCB-7 only. A diode isolates it from RIO-4 and COM-2 |
| Ripple current in the hold-up bank                                            | Below 0.2 A rms. Self-heating can be ignored         |
| RTC, MLCC, resistor, coating and J1 power                                     | Negligible                                           |
| First and second side reflow plus selective solder                            | Three lead-free exposures                            |

## RE\_GC-7\_board\_what\_service\_would\_change.eml

[Open the file](inputs/RE_GC-7_board_what_service_would_change.eml) · email, 2 KB

```
From: Joe Edwards <jedwards@tremontvail.com>
To: Karen Franklin <kfranklin@tremontvail.com>
Cc: Rebecca Morris <rmorris@tremontvail.com>, Adam Ellis <aellis@tremontvail.com>
Date: Tue, 07 Jul 2026 08:22:41 -0400
Subject: RE: GC-7 board - what service would change

Karen,

You asked what my guys would change on the new CPU board. Returns log is attached to the GC-7 folder, three years' worth. Short version:

1. The field connector. We get GC-6 boards back for flaky hall calls, the mechanic unplugs J1 and plugs it back in and it's fixed, for a while. GC-6 went to the gold flash header in 2022. I think the flash is just too thin and it wears through. Go to the proper heavy gold (the G30 version, I had Wanda quote it) and be done with it. It's under two bucks more.

2. Moisture. Basement rooms are killing resistors. The techs see dark crud on the ends of the little ones and they go high or open. Neither board is coated today. Use the silicone coating we put on the outdoor lift boards. It goes on thick and we've never had water get through it.

3. Hold-up caps. On GC-5 they dry out. Put the biggest ones you can fit.

4. Please don't touch the harness. There are 3,250 cabinets out there and the plugs are crimped on in the machine room. Nobody is re-terminating 24 wires per job.

On cost, a visit runs us a bit over eleven hundred dollars all in, so a few dollars on the board is nothing to me. I know that's not how Rebecca's number works.

Joe

Joe Edwards
Field Service, Tremont & Vail Elevator Company
Maspeth Service Center


-----Original Message-----
From: Karen Franklin <kfranklin@tremontvail.com>
Sent: Thursday, July 2, 2026 4:51 PM
To: Joe Edwards <jedwards@tremontvail.com>
Cc: Rebecca Morris <rmorris@tremontvail.com>; Adam Ellis <aellis@tremontvail.com>
Subject: GC-7 board - what service would change

Joe, we're about to pick the open parts on the GC-7 CPU board. If there's anything that keeps coming back to your bench, now's the time. Can you put the returns log in the folder too?

Karen
```

## SP-112\_iss7\_component\_selection.docx

[Open the file](inputs/SP-112_iss7_component_selection.docx) · Word document, 39 KB

#### SP-112 issue 7: Component selection and sourcing

Applies to every new or changed electronic assembly built at Maspeth or by our contract assemblers. Owner: Wanda Hunt, Purchasing. Quality reviewer: Rosa Crawford.

##### 1. Approved makers

Parts for production come from makers on the approved manufacturer list (AVL). Adding a maker takes an audit and lot qualification, 20 weeks as a planning figure. A maker that is not on the list on the day of release cannot be released.

##### 2. Lifecycle

A part with an end-of-life or last-time-buy notice in force on the release date is not released for production, whatever the distributor portal says. Supplier notices are filed in the PCN register and take precedence over data sheets and portal status from their effective date.

The engineer confirms that supply runs to the end of planned production. A published longevity date is enough. For commodity parts with no published date, an active part and a drop-in second source are enough. For anything single-sourced with no published date, say so in the selection record.

##### 3. Second source

Name a backup for each position where an approved one exists. A backup has to meet every requirement the first choice meets, in the same footprint and quantity pads, though it may cost more. If there is none, write "none" and say what follows from that. Cost roll-ups use the first choice.

##### 4. Price

Use the quoted price break reached by one year of production usage of that part: boards per year times quantity per board. Do not mix pilot quantities into the break. Breaks are at 500, 1,000 and 10,000 pieces. Below 500 use the 500 price. Round the board total to the cent.

##### 5. Lead time and stock

Count lead time from the day purchase orders can go out. For GC-7 that is Monday 13 July 2026. Distributor stock can be reserved the same day and ships in a week. Purchasing needs the part number, the quantity and the last safe order date for anything that cannot make the date on quoted lead time.

##### 6. Pilot builds

A pilot build may use a temporary substitute in the same footprint. It needs a line in the selection record that names the substitute, the quantity and the board serials. Pilot boards stay in service at the host building unless the program says otherwise, so a substitute has to meet the Class 1 requirements.

##### 7. Selection record

The record shows, for each position, the part chosen, the calculated or rated value against the limit, the source of each number, the backup, and the reason each rejected candidate was rejected. Calculations stay live in the workbook so a reviewer can change an input.

| **Issue** | **Date**    | **Change**                  |
|-----------|-------------|-----------------------------|
| 6         | 30 Sep 2024 | PCN register made mandatory |
| 7         | 17 Nov 2025 | Price break rule clarified  |

## TR-0388\_enclosure\_thermal\_test.pdf

[Open the file](inputs/TR-0388_enclosure_thermal_test.pdf) · PDF, 43 KB

```
--- page 1 of 2 ---
TR-0388, 2 April 2026
Page 1
TR-0388: Temperature rise in the group controller enclosure
Tremont & Vail Elevator Company, Maspeth laboratory. Test 11 to 19 March 2026. Report 2 April 2026. Tested by
Soo-ah Okafor, reviewed by Adam Ellis.
1. Purpose
To give the GC-7 team the air and wall temperatures inside the existing enclosure (E-4410, painted steel door, 5 mm
aluminum rear plate) as a function of total heat released inside it.
2. Set-up
A heater board in the CPU position reproduced the GCB-7 layout: one heater block on the rear-plate boss and film
heaters elsewhere, in the proportions expected of a processor board. The other two boards were the production parts,
powered and running.
In the enclosure
Board
Condition during test
Heat released
CPU position
Heater board
Set to reach the total in
the table
As set
Lower left
RIO-4 relay board, 16 plug-in PCB relays (flux-protected type,
AgSnO2 contacts) driving hall lanterns and position signals at
24 V, 10 to 80 mA
8 of 16 relays energized
5.6 W
Lower right
COM-2 communications board
All ports active
2.2 W
RIO-4 and COM-2 figures are the same in service. "Total heat" below is everything released in the enclosure,
measured at the 24 V input. It includes conversion losses on each board.
3. Thermocouple locations
Zone A: air 10 mm from the board, upper third. Zone B: air at the hold-up capacitor slots, middle. Zone C: air at the
storage site, lower third. Boss: rear plate at the center of the processor boss. Zones are marked on ME-7-011.
4. Results, mounted in the machine-room cabinet, door shut
Rise above cabinet air, in kelvin, after four hours. This is the arrangement in all field units.
Total heat (W)
Zone A
Zone B
Zone C
Boss
10
18.5
15.6
12.2
11.7
12.5
22.0
18.7
14.6
14.0
15
25.5
21.5
17.0
16.2
17.5
28.7
24.4
19.2
18.5
20
32.1
27.1
21.3
20.4
22.5
35.2
29.9
23.4
22.5
25
38.4
32.4
25.4
24.4
27.5
41.4
34.9
27.5
26.3
30
44.4
37.5
29.6
28.3
5. Results, enclosure alone on an open bench
Run first, for comparison with the 2021 test of the GC-6.
Total heat (W)
Zone A
Zone B
Zone C
Boss
10
13.9
11.4
9.1
8.7
15
19.1
15.8
12.7
12.0
20
24.0
20.0
15.9
15.1
25
28.6
23.9
18.9
18.1
30
33.1
27.6
22.0
20.9

--- page 2 of 2 ---
TR-0388, 2 April 2026
Page 2
6. Notes
Rises were repeated at 40 C cabinet air for the 20 W case and agreed within 0.6 K, so the table is used at all cabinet
temperatures. Straight-line interpolation between rows is good to 0.3 K. Thermocouple uncertainty is 0.8 K.
A mixing fan was tried on 18 March and cut the Zone A rise by 7 K at 20 W. It was removed. The enclosure has no
provision for one.
```

## controller\_returns\_FY24-FY26.xlsx

[Open the file](inputs/controller_returns_FY24-FY26.xlsx) · Excel workbook, 20 KB

**Sheet: Returns**

| Group controller returns, 1 Jul 2023 to 30 Jun 2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| RMA | Date | Unit | Serial | Site | Borough | Location | Symptom from field | Bench finding | Action | Tech | Visit cost (USD) |
| RMA-4108 | 2023-07-07 | GC-5 | 5-01166 | Queens Blvd 98-40 | Queens | penthouse MR | Lantern stuck on | Relay contact worn, 1.1M operations | Relay replaced | RP | 1085 |
| RMA-4110 | 2023-07-21 | GC-5 | 5-00667 | Queens Blvd 98-40 | Queens | penthouse MR | USB port broken | RJ45 bent pins | Port replaced | TK | 735 |
| RMA-4113 | 2023-08-08 | GC-5 | 5-00436 | Grand Concourse 2160 | Bronx | basement MR | Resets on every utility dip | Bulk cap low and high ESR, no bulge | Cap replaced | RP | 1350 |
| RMA-4116 | 2023-08-11 | GC-5 | 5-00532 | Bay St 120 | Staten Island | basement MR, laundry next door | Boots, then watchdog resets | 0603 chip open circuit, blackened terminations, board otherwise dry and clean | Resistor row replaced | TK | 1275 |
| RMA-4120 | 2023-09-01 | GC-5 | 5-01595 | Broad St 75 | Manhattan | sub-basement MR | Boots, then watchdog resets | R117 10k reads 46k. Dark crystals at the edge of the end caps, under the glass edge | Board scrapped | TK | 1180 |
| RMA-4122 | 2023-09-19 | GC-6 | 6-00236 | Bay St 120 | Staten Island | basement MR, laundry next door | Dead inputs on 4 channels | Two 0603 pull-ups open. Grey-black growth where end cap meets overglaze | Resistor row replaced | RP | 1690 |
| RMA-4125 | 2023-09-21 | GC-6 | 6-01237 | Fordham Rd 340 | Bronx | basement MR, laundry next door | Random hall call inputs, cleared when cabinet door was shut hard | No fault on bench after J1 re-mated. Dark specks on both halves at the wipe mark | Cleaned, returned to stock | TK | 775 |
| RMA-4128 | 2023-09-24 | GC-6 | 6-01040 | E 34th St 415 | Manhattan | basement MR, beside ejector pit | Boots, then watchdog resets | 0603 chip open circuit, blackened terminations, board otherwise dry and clean | Resistors replaced | DM | 1675 |
| RMA-4132 | 2023-09-28 | GC-6 | 6-00794 | Fordham Rd 340 | Bronx | basement MR, laundry next door | Boots, then watchdog resets | R204 open. No burn mark. Others in the row reading 5 to 20 percent high | Resistors replaced | DM | 1420 |
| RMA-4134 | 2023-10-02 | GC-6 | 6-01058 | Bay St 120 | Staten Island | basement MR, laundry next door | Hall calls drop out on one riser, come back | No fault on bench after J1 re-mated. Dark specks on both halves at the wipe mark | Cleaned, returned to stock | LV | 950 |
| RMA-4137 | 2023-10-03 | GC-6 | 6-00098 | Lenox Av 560 | Manhattan | penthouse MR | Boot loop after 5 years | eMMC read only, spare blocks gone | eMMC replaced | LV | 1230 |
| RMA-4140 | 2023-10-11 | GC-5 | 5-00093 | Grand Concourse 2160 | Bronx | basement MR | No power | Supply brick failed | Supply replaced | DM | 895 |
| RMA-4144 | 2023-10-14 | GC-5 | 5-01079 | E 34th St 415 | Manhattan | basement MR, beside ejector pit | Controller will not boot | R204 open. No burn mark. Others in the row reading 5 to 20 percent high | Resistor row replaced | LV | 1820 |
| RMA-4146 | 2023-10-18 | GC-6 | 6-00578 | Steinway St 31-10 | Queens | basement MR | Lantern stuck on | Relay welded, lamp load short at site | Relay replaced | DM | 1105 |
| RMA-4149 | 2023-10-29 | GC-6 | 6-00366 | Fulton St 1368 | Brooklyn | basement MR, beside ejector pit | Log partition read only | eMMC read only, spare blocks gone | Board scrapped | RP | 1020 |
| RMA-4152 | 2023-11-08 | GC-5 | 5-00852 | Broad St 75 | Manhattan | sub-basement MR | Ethernet dead | Port torn off | Port replaced | TK | 1000 |
| RMA-4156 | 2023-11-10 | GC-6 | 6-01210 | Queens Blvd 98-40 | Queens | penthouse MR | Intermittent fault reported | No fault found, 48 h soak | Returned to stock | RP | 820 |
| RMA-4158 | 2023-11-14 | GC-5 | 5-01335 | Water St 180 | Manhattan | sub-basement MR, beside ejector pit | No power | Supply brick failed | Supply replaced | TK | 775 |
| RMA-4161 | 2023-11-25 | GC-6 | 6-01158 | Ocean Pkwy 855 | Brooklyn | penthouse MR | Lost landing lantern feedback, intermittent | J1 pins read 80 mohm to 4 ohm. Fine black powder at the contact spot. Reads 6 mohm after unplugging and re-seating | Re-seated, returned to stock | DM | 1110 |
| RMA-4164 | 2023-12-02 | GC-6 | 6-01029 | E 34th St 415 | Manhattan | basement MR, beside ejector pit | Boots, then watchdog resets | 0603 chip open circuit, blackened terminations, board otherwise dry and clean | Resistors replaced | RP | 1410 |
| RMA-4168 | 2023-12-04 | GC-6 | 6-01104 | Fordham Rd 340 | Bronx | basement MR, laundry next door | Lost landing lantern feedback, intermittent | No fault on bench after J1 re-mated. Dark specks on both halves at the wipe mark | Re-seated, returned to stock | DM | 780 |
| RMA-4170 | 2023-12-08 | GC-5 | 5-00874 | Lenox Av 560 | Manhattan | penthouse MR | Dead after storm | COM-2 transceivers blown | Board scrapped | DM | 1995 |
| RMA-4173 | 2023-12-30 | GC-6 | 6-00852 | Bay St 120 | Staten Island | basement MR, laundry next door | Unit resets in damp weather | Black film creeping out from exposed pads on to the mask, shorts 2 test points | Board scrapped | DM | 1360 |
| RMA-4176 | 2024-01-06 | GC-6 | 6-00987 | Fordham Rd 340 | Bronx | basement MR, laundry next door | Ghost inputs | Dark feathery growth between bare vias near board edge, 200 kohm leakage | Board scrapped | TK | 1705 |
| RMA-4180 | 2024-01-19 | GC-6 | 6-00419 | Grand Concourse 2160 | Bronx | basement MR | Dead after storm | Surge damage at 24 V input | Board scrapped | LV | 1545 |
| RMA-4182 | 2024-01-27 | GC-6 | 6-00942 | Fulton St 1368 | Brooklyn | basement MR, beside ejector pit | Lantern stuck on | Relay contact worn, 1.1M operations | Relay replaced | RP | 730 |
| RMA-4185 | 2024-02-01 | GC-5 | 5-00530 | W 57th St 301 | Manhattan | penthouse MR | Resets on every utility dip | Bulk cap low and high ESR, no bulge | Cap replaced | RP | 1235 |
| RMA-4188 | 2024-02-25 | GC-6 | 6-00488 | W 57th St 301 | Manhattan | penthouse MR | Lost landing lantern feedback, intermittent | Black debris at J1 contact points, pins otherwise bright | Header replaced | RP | 820 |
| RMA-4192 | 2024-02-28 | GC-5 | 5-01817 | Steinway St 31-10 | Queens | basement MR | Suspect controller | No fault found, 48 h soak | Returned to stock | LV | 675 |
| RMA-4194 | 2024-03-07 | GC-5 | 5-01202 | Bay St 120 | Staten Island | basement MR, laundry next door | Intermittent fault reported | No fault found, 48 h soak | Returned to stock | DM | 770 |
| RMA-4197 | 2024-03-11 | GC-6 | 6-01125 | Jamaica Av 161-02 | Queens | penthouse MR | Boot loop after 5 years | eMMC read only, spare blocks gone | eMMC replaced | DM | 1200 |
| RMA-4200 | 2024-03-15 | GC-5 | 5-00477 | Bay St 120 | Staten Island | basement MR, laundry next door | Dead after storm | Surge damage at 24 V input | Board scrapped | TK | 1905 |
| RMA-4204 | 2024-03-17 | GC-6 | 6-01192 | 3rd Av 805 | Manhattan | penthouse MR | Random hall call inputs, cleared when cabinet door was shut hard | J1 contact resistance wanders when harness is flexed. Wiped clean, OK | Header replaced | TK | 1015 |
| RMA-4206 | 2024-03-28 | GC-6 | 6-01236 | Water St 180 | Manhattan | sub-basement MR, beside ejector pit | Will not boot | eMMC life indicator at end of life | eMMC replaced | RP | 1515 |
| RMA-4209 | 2024-04-03 | GC-6 | 6-00050 | Queens Blvd 98-40 | Queens | penthouse MR | Log partition read only | eMMC life indicator at end of life | Board scrapped | LV | 1345 |
| RMA-4212 | 2024-04-17 | GC-6 | 6-00231 | E 34th St 415 | Manhattan | basement MR, beside ejector pit | Dead inputs on 4 channels | 0603 chip open circuit, blackened terminations, board otherwise dry and clean | Board scrapped | DM | 1350 |
| RMA-4216 | 2024-04-22 | GC-5 | 5-01691 | Amsterdam Av 1140 | Manhattan | penthouse MR | USB port broken | Port torn off | Port replaced | TK | 895 |
| RMA-4218 | 2024-04-27 | GC-5 | 5-01826 | Water St 180 | Manhattan | sub-basement MR, beside ejector pit | Will not boot | eMMC read only, spare blocks gone | eMMC replaced | LV | 895 |
| RMA-4221 | 2024-04-30 | GC-5 | 5-00165 | Queens Blvd 98-40 | Queens | penthouse MR | Resets on every utility dip | Bulk cap at 41 percent of marking | Cap replaced | RP | 1185 |
| RMA-4224 | 2024-05-22 | GC-6 | 6-00080 | Bay St 120 | Staten Island | basement MR, laundry next door | Comms port dead | 0603 chip open circuit, blackened terminations, board otherwise dry and clean | Board scrapped | RP | 1025 |
| RMA-4228 | 2024-06-28 | GC-5 | 5-01527 | Bay St 120 | Staten Island | basement MR, laundry next door | No power | Supply brick output 19.8 V | Supply replaced | TK | 685 |
| RMA-4230 | 2024-06-29 | GC-6 | 6-01050 | W 57th St 301 | Manhattan | penthouse MR | 24 V low | Supply brick output 19.8 V | Supply replaced | TK | 825 |
| RMA-4233 | 2024-07-01 | GC-6 | 6-00334 | Broad St 75 | Manhattan | sub-basement MR | Random hall call inputs, cleared when cabinet door was shut hard | No fault on bench after J1 re-mated. Dark specks on both halves at the wipe mark | Header replaced | LV | 1060 |
| RMA-4236 | 2024-07-05 | GC-6 | 6-00916 | Water St 180 | Manhattan | sub-basement MR, beside ejector pit | Controller will not boot | 0603 chip open circuit, blackened terminations, board otherwise dry and clean | Board scrapped | RP | 1140 |
| RMA-4240 | 2024-07-25 | GC-6 | 6-00320 | Fulton St 1368 | Brooklyn | basement MR, beside ejector pit | Comms port dead | R117 10k reads 46k. Dark crystals at the edge of the end caps, under the glass edge | Resistor row replaced | RP | 1690 |
| RMA-4242 | 2024-08-01 | GC-5 | 5-00286 | Grand Concourse 2160 | Bronx | basement MR | Resets on every utility dip | Bulk cap low and high ESR, no bulge | Cap replaced | RP | 1285 |
| RMA-4245 | 2024-08-03 | GC-6 | 6-01083 | Livingston St 210 | Brooklyn | basement MR | Random hall call inputs, cleared when cabinet door was shut hard | J1 contact resistance wanders when harness is flexed. Wiped clean, OK | Re-seated, returned to stock | RP | 1160 |
| RMA-4248 | 2024-08-08 | GC-5 | 5-01758 | Grand Concourse 2160 | Bronx | basement MR | Intermittent fault reported | No fault found, 48 h soak | Returned to stock | TK | 920 |
| RMA-4252 | 2024-08-24 | GC-6 | 6-00203 | Broad St 75 | Manhattan | sub-basement MR | Lost landing lantern feedback, intermittent | J1 pins read 80 mohm to 4 ohm. Fine black powder at the contact spot. Reads 6 mohm after unplugging and re-seating | Header replaced | RP | 910 |
| RMA-4254 | 2024-09-24 | GC-5 | 5-01335 | Grand Concourse 2160 | Bronx | basement MR | Wrong car load reading | 0603 chip open circuit, blackened terminations, board otherwise dry and clean | Resistor row replaced | LV | 1150 |
| RMA-4257 | 2024-09-24 | GC-6 | 6-01227 | Lenox Av 560 | Manhattan | penthouse MR | Boot loop after 5 years | eMMC read only, spare blocks gone | Board scrapped | LV | 855 |
| RMA-4260 | 2024-10-01 | GC-6 | 6-00231 | Livingston St 210 | Brooklyn | basement MR | Dead after storm | COM-2 transceivers blown | Board scrapped | DM | 1175 |
| RMA-4264 | 2024-10-06 | GC-6 | 6-00375 | Fulton St 1368 | Brooklyn | basement MR, beside ejector pit | Wrong car load reading | Two 0603 pull-ups open. Grey-black growth where end cap meets overglaze | Resistor row replaced | RP | 1370 |
| RMA-4266 | 2024-10-25 | GC-6 | 6-00107 | Amsterdam Av 1140 | Manhattan | penthouse MR | Lost landing lantern feedback, intermittent | No fault on bench after J1 re-mated. Dark specks on both halves at the wipe mark | Header replaced | LV | 1370 |
| RMA-4269 | 2024-10-25 | GC-6 | 6-00886 | 3rd Av 805 | Manhattan | penthouse MR | Boot loop after 5 years | eMMC life indicator at end of life | eMMC replaced | LV | 1115 |
| RMA-4272 | 2024-11-05 | GC-6 | 6-00711 | Fulton St 1368 | Brooklyn | basement MR, beside ejector pit | Comms port dead | R117 10k reads 46k. Dark crystals at the edge of the end caps, under the glass edge | Board scrapped | LV | 1475 |
| RMA-4276 | 2024-11-06 | GC-5 | 5-00529 | Lenox Av 560 | Manhattan | penthouse MR | Lantern stuck on | Relay contact worn, 1.1M operations | Relay replaced | DM | 1095 |
| RMA-4278 | 2024-11-07 | GC-5 | 5-00235 | E 34th St 415 | Manhattan | basement MR, beside ejector pit | Suspect controller | No fault found, 48 h soak | Returned to stock | TK | 820 |

… (116 more rows in the original file)

**Sheet: Fleet and build**

| Item | GC-5 | GC-6 |
|---|---|---|
| Built | 2011 to 2021 | 2022 to date |
| Units in service, 30 Jun 2026 | 1940 | 1310 |
| Average age in service (years) | 8.9 | 2.3 |
| J1 header | CT508-24H-F-SN | CT508-24H-F-GF |
| 0603 resistors | RC0603 series | RC0603 series |
| Board finish | LF-HASL | Immersion silver |
| Conformal coating | none | none |
| Hold-up capacitor | 2 x 2,200 uF 35 V, 2,000 h / 105 C | 2 x KLH35-332 |
| Main storage | CompactFlash 8 GB | eMMC 16 GB TLC |
| Visit cost covers | mechanic, helper, travel, swap unit freight | same |
