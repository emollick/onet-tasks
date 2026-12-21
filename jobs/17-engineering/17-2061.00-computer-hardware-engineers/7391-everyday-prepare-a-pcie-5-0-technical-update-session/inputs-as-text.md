# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Granary\_TN-118\_GE-C9\_PCIe\_numbers\_rev2.pdf

[Open the file](inputs/Granary_TN-118_GE-C9_PCIe_numbers_rev2.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Granary Embedded Systems   |   TN-118 rev 2   |   GE-C9
Page 1
TN-118 GE-C9 module: PCIe numbers for carrier
designers
Granary Embedded Systems, Salt Lake City, UT. Rev 2, 27 February 2026. Contact: Sean Stone, Applications,
sean.stone@granaryembedded.com
1. What is on the module
GE-C9 is a COM-HPC Client module, size B, and replaces GE-C7 in the same footprint. GE-C7 links run at up to 16
GT/s. On GE-C9, PEG0 (lanes 0-7) and PE08 to PE19 run at up to 32 GT/s. PE20 to PE24 stay at up to 16 GT/s.
All ports train down to any lower rate.
Port
Lanes
GE-C7 max
GE-C9 max
Splits
PEG0
8
16 GT/s
32 GT/s
x8, 2 x4
PE08-PE11
4
16 GT/s
32 GT/s
x4, 2 x2
PE12-PE15
4
16 GT/s
32 GT/s
x4, 2 x2
PE16-PE19
4
16 GT/s
32 GT/s
x4
PE20-PE23
4
16 GT/s
16 GT/s
x4, 4 x1
PE24
1
8 GT/s
16 GT/s
x1
AC coupling capacitors for module transmit pairs are on the module (220 nF, 0201). Do not add a second set on the
carrier.
2. Loss allowances
Insertion loss in dB at the Nyquist frequency of each rate, worst case at 85 C. Figures include the silicon package
where stated. Use them with your own trace loss, corrected to your hottest board temperature.
Item
8 GT/s
4 GHz
16 GT/s
8 GHz
32 GT/s
16 GHz
Total channel, die pad to die pad
22.0
28.0
36.0
Reserve to hold back for crosstalk, reflections and lot spread
2.0
2.0
3.0
GE-C9 module: SoC package, module trace, vias
4.0
6.8
12.0
COM-HPC connector, mated
0.3
0.5
1.0
Signal via, each, stub within the limit in section 3
0.2
0.3
0.5
CEM slot, mated
0.4
0.8
1.5
CEM add-in card, edge finger to die pad
6.5
8.0
9.5
M.2 connector, mated
0.3
0.5
1.0
M.2 or E1.S device, edge finger to die pad
3.0
4.5
7.5
MCIO connector, mated, each
0.3
0.5
1.0
MCIO cable, 30 AWG, per metre
3.2
4.6
7.0
E1.S connector, mated
0.3
0.5
1.0
Soldered-down controller, package
2.0
3.0
4.0
Retimer, package, each side
2.0
3.0
4.0
A retimer starts a new channel. Each side of it gets the full total and holds back the full reserve. GE-C9 supports up
to two retimers per link.

--- page 2 of 2 ---
Granary Embedded Systems   |   TN-118 rev 2   |   GE-C9
Page 2
3. Via stubs
The via figures above hold for stubs up to 90 mil at 8 and 16 GT/s and up to 15 mil at 32 GT/s. We have no usable
per-via figure for longer stubs at 32 GT/s.
4. Reference clock
The module sources one 100 MHz HCSL REFCLK pair for the carrier. Common clock, down-spread SSC 0.5 %,
can be turned off in setup. SRIS is not supported on GE-C9.
REFCLK phase jitter at J1, RMS, common clock filter
Max
8 GT/s filter
0.30 ps
16 GT/s filter
0.22 ps
32 GT/s filter
0.11 ps
Combine with the carrier buffer as root sum of squares.
5. Setup options and tools on the module
Setup, Advanced, PCIe: target link speed per port (8, 16, 32 GT/s or Auto, default Auto); transmitter preset per lane
(default P7 at 16 GT/s, P5 at 32 GT/s); precoding request (default Auto); equalization bypass to highest rate (default
Off); AER reporting to the OS (default On).
The Linux board support package 6.12-ge3 includes pciutils 3.13 with pcilmr for lane margining. The root ports
support both timing and voltage margining at 16 and 32 GT/s.
6. Revision history
Rev 2, 27 Feb 2026: production silicon loss figures, REFCLK 32 GT/s figure added. Rev 1, 3 Nov 2025: first issue
with pre-production silicon.
```

## JRC\_Q26-0318\_TG4200\_stackup.pdf

[Open the file](inputs/JRC_Q26-0318_TG4200_stackup.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
Jordan River Circuits   |   Q26-0318   |   TG-4200 carrier rev C
Page 1
TG-4200 carrier: built stackup and low-loss alternate
Jordan River Circuits, West Jordan, UT. Ref Q26-0318, 10 March 2026. Prepared by Ingrid Kowalski, CAM, for
Tintic Geophysical (J. Gonzalez).
1. Stackup as built, rev C (12 layers, ML-9 laminate)
L1  Signal + parts
L2  Ground
L3  Signal (PCIe)
L4  Ground
L5  Signal, slow
L6  Power
L7  Power
L8  Signal, slow
L9  Ground
L10  Signal (PCIe)
L11  Ground
L12  Signal + parts
Through via,
L1 to L12
91.2 mil over copper
92.4 mil over mask (93 nom.)
Layer
Use
Material
Thickness (mil)
Mask
soldermask
0.6
L1
Signal + parts
copper, plated
1.9
prepreg
3.6
L2
Ground
copper
1.2
core
5.0
L3
Signal (PCIe)
copper
0.6
prepreg
5.4
L4
Ground
copper
1.2
core
5.0
L5
Signal, slow
copper
0.6
prepreg
11.1
L6
Power
copper, 2 oz
2.6
core
14.8
L7
Power
copper, 2 oz
2.6
prepreg
11.1
L8
Signal, slow
copper
0.6
core
5.0
L9
Ground
copper
1.2
prepreg
5.4
L10
Signal (PCIe)
copper
0.6
core
5.0
L11
Ground
copper
1.2
prepreg
3.6
L12
Signal + parts
copper, plated
1.9
Mask
soldermask
0.6

--- page 2 of 2 ---
Jordan River Circuits   |   Q26-0318   |   TG-4200 carrier rev C
Page 2
L10 is the mirror of L3 (same trace width, spacing and dielectrics), so the L3 coupon result applies to L10. The
alternate in section 2 keeps the same thicknesses to within 3 %; trace widths are re-tuned to hold 85 ohm.
2. Alternate: VL-4 laminate with very smooth copper
ML-9 (current)
VL-4 (alternate)
Dk at 10 GHz
3.85
3.40
Df at 10 GHz
0.0095
0.0040
Glass
1080 / 2116
Spread, 1078 / 2116
Copper foil
RTF
HVLP
Loss rise, 23 C to 85 C board temperature
+12 %
+6 %
Price, carrier + BP1 panel set
Current price
+38 %
Lead time
15 working days
20 working days
VL-4 differential insertion loss, our test vehicle, 85 ohm pairs, 23 C, dB per inch. Measured with two-length
de-embedding, so trace only:
Frequency
L1 (outer)
L3 / L10 (inner)
4 GHz
0.40
0.34
8 GHz
0.62
0.52
16 GHz
1.00
0.81
For ML-9 use your own coupon from lot 2231. We have no better number than that.
3. Backdrill
Available on both laminates from the L12 side. Must-not-cut layer is the signal layer. Stub left after drilling: 8 mil
nominal, 12 mil maximum. Backdrill diameter is finished hole + 10 mil; keep 9 mil from the drill edge to copper on
the layers drilled through. Adds 2 working days and 4 % to the panel price. L10 vias cannot be backdrilled on this
board, there is not enough depth below L10 for the process.
4. Impedance tolerance
±10 % standard. ±7 % on request with coupons on every panel, no extra charge on 12 layers and up.
```

## Session\_questions\_2026-03-13.docx

[Open the file](inputs/Session_questions_2026-03-13.docx) · Word document, 37 KB

#### PCIe 5.0 session, 2 April: what people asked

Collected at the Friday hardware meeting, 13 March 2026. Wording is theirs, I only fixed typing. H. Lawrence

| Who                   | What they do       | Question                                                                                                                                                                           |
|-----------------------|--------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **1. Arthur Perez**   | Board design       | Is 32 GT/s still two-level signalling or is this where PAM4 comes in? What actually changed in the physical layer from 4.0, and what carried over unchanged?                       |
| **2. Juan Gonzalez**  | Layout             | We never backdrilled. The L3 vias have a long stub on a 93 mil board and 4.0 runs fine. Can I leave them? If not, why does it matter now and not before?                           |
| **3. Juan Gonzalez**  | Layout             | Which lines in TG-DR-014 do I have to rewrite and what do I put instead?                                                                                                           |
| **4. Laura Mensah**   | Lab and test       | On 4.0 I could still see some sort of eye at the connector. What will I see at 32 GT/s, and what is the receiver doing to recover it? Our scope is 25 GHz. Is it any use for this? |
| **5. Anna Carter**    | Bring-up           | My procedure is lspci, check speed and width in LnkSta, then a 24 hour copy test. What should I add for 5.0?                                                                       |
| **6. Anna Carter**    | Bring-up           | Does the clock buffer we have (U15) still pass?                                                                                                                                    |
| **7. Terrence Mason** | Systems, drive bay | What do we really gain on a x4 SSD and on the x8 digitizer card? And for the bay, is a redriver enough or does it have to be a retimer, and what does one do to the link?          |
| **8. Arthur Perez**   | Board design       | 6.0 is out already. Is there anything we should do differently on this board because of it, or do we leave it alone?                                                               |

Background: everyone has designed or tested at 8 and 16 GT/s. Nobody here has worked on a 32 GT/s link. Arthur and Juan know loss budgets. Anna and Terrence have not done one before.

## TG-DR-014\_PCIe\_routing\_rules\_revC.docx

[Open the file](inputs/TG-DR-014_PCIe_routing_rules_revC.docx) · Word document, 37 KB

#### TG-DR-014 PCIe routing rules, 16 GT/s

Tintic Geophysical, Hardware Engineering. Rev C, 16 September 2024. Owner: J. Gonzalez.  
Applies to all carrier and bay boards with PCIe links up to 16 GT/s.

| No.    | Rule                                | Requirement today                                                                             |
|--------|-------------------------------------|-----------------------------------------------------------------------------------------------|
| **1**  | Differential impedance              | 85 ohm ±10 %                                                                                  |
| **2**  | Reference planes                    | Solid ground above and below. No pair crosses a plane split or void                           |
| **3**  | Length                              | 10.5 in max on the carrier at 16 GT/s on ML-9. No separate loss calculation needed under that |
| **4**  | P/N matching in a pair              | 5 mil max. Match at the end where the mismatch arises                                         |
| **5**  | Lane to lane matching               | 1.0 in max across a link                                                                      |
| **6**  | Pair to pair spacing                | 3 x dielectric height, same direction                                                         |
| **7**  | TX and RX                           | May share a layer. 5 x dielectric height between a TX and an RX pair                          |
| **8**  | Via stubs                           | Allowed. No backdrill on 93 mil boards                                                        |
| **9**  | Signal vias                         | 4 max per leg on the carrier                                                                  |
| **10** | Ground return vias                  | One within 50 mil of each signal via pair                                                     |
| **11** | Via antipads                        | CAD default, round, 10 mil over pad                                                           |
| **12** | AC coupling caps                    | 220 nF, 0402, on the transmit side. No plane cutout required                                  |
| **13** | Glass weave                         | No rule. 1080 glass accepted on L1-L2 and L11-L12                                             |
| **14** | Reference clock                     | Common clock. Total at the device 0.5 ps RMS max (16 GT/s filter)                             |
| **15** | Test points                         | None on the pairs. Use the far-end connector with a fixture                                   |
| **16** | Breakout under the module connector | Neck-down to 3.5 mil trace allowed up to 0.5 in                                               |

Rev C: rule 5 relaxed from 0.5 in after TG-4200 rev B review. Rev B: rule 12 cap value made 220 nF for all rates. Rev A: first issue for 8 GT/s.

## TG4200\_PCIe\_channels.xlsx

[Open the file](inputs/TG4200_PCIe_channels.xlsx) · Excel workbook, 10 KB

**Sheet: Channels**

| TG-4200 recorder carrier, rev C - PCIe channels |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| From layout database 2026-03-11, J. Gonzalez. Routed length = longest pair in the channel, module connector pad to far-end pad (carrier only). Max board temperature in the truck enclosure: 85 C. |   |   |   |   |   |   |   |   |   |   |   |
| Ch | Far end | Ref des | Lanes | Rate today (GT/s) | Rate wanted with GE-C9 (GT/s) | Carrier layer | Longest pair (in) | Signal vias per pair leg | Cable | Second board | Notes |
| A | FPGA digitizer card, CEM slot | J5 | x8 (x16 slot, upper 8 not routed) | 16 | 32 | L3 | 6.4 | 2 | - | - | SMT slot, rated 32 GT/s |
| B | NVMe SSD 1 (OS + index), M.2 2280 | J6 | x4 | 16 | 32 | L1 | 2.9 | 0 | - | - | Stays on the surface all the way |
| C | NVMe SSD 2 (record buffer), M.2 2280 | J7 | x4 | 16 | 32 | L10 | 9.6 | 2 | - | - | Far corner, next to the fan tray. Cannot move, heatsink |
| D | Removable E1.S drive bay | J8 to BP1 | x4 | 16 | 32 | L3 | 5.8 | 2 | MCIO, 0.45 m | BP1 bay board, 2.20 in on L1, no vias | MCIO connector at each end of the cable, then one E1.S connector on BP1. BP1 is built in the same panel and laminate as the carrier. There is room for one BGA 1.00 in before J8: 4.80 in on L3 with 2 vias up to it, then 1.00 in on L1 to J8 |
| E | Quad 10GbE controller, soldered down | U22 | x4 | 16 | 16 | L3 | 7.1 | 2 | - | - | Controller tops out at 16 GT/s |
| F | GNSS timing card, M.2 key B | J9 | x1 | 8 | 8 | L10 | 10.4 | 2 | - | - | Card tops out at 8 GT/s |

**Sheet: Pair lengths**

| Ch | Net pair | Layer | P length (in) | N length (in) | P/N mismatch (mil) |
|---|---|---|---|---|---|
| A | PEG0\_TX0 | L3 | 5.966 | 5.963 | 3 |
| A | PEG0\_TX1 | L3 | 6.187 | 6.185 | 2 |
| A | PEG0\_TX2 | L3 | 6.199 | 6.196 | 3 |
| A | PEG0\_TX3 | L3 | 6.085 | 6.089 | 4 |
| A | PEG0\_TX4 | L3 | 6.157 | 6.155 | 2 |
| A | PEG0\_TX5 | L3 | 6.117 | 6.119 | 2 |
| A | PEG0\_TX6 | L3 | 5.949 | 5.951 | 2 |
| A | PEG0\_TX7 | L3 | 6.4 | 6.4 | 0 |
| A | PEG0\_RX0 | L3 | 6.157 | 6.153 | 4 |
| A | PEG0\_RX1 | L3 | 6.32 | 6.322 | 2 |
| A | PEG0\_RX2 | L3 | 5.865 | 5.863 | 2 |
| A | PEG0\_RX3 | L3 | 5.875 | 5.874 | 1 |
| A | PEG0\_RX4 | L3 | 6.148 | 6.145 | 3 |
| A | PEG0\_RX5 | L3 | 5.923 | 5.927 | 4 |
| A | PEG0\_RX6 | L3 | 6.257 | 6.259 | 2 |
| A | PEG0\_RX7 | L3 | 6.064 | 6.067 | 3 |
| B | PE08\_TX0 | L1 | 2.609 | 2.605 | 4 |
| B | PE08\_TX1 | L1 | 2.783 | 2.784 | 1 |
| B | PE08\_TX2 | L1 | 2.9 | 2.899 | 1 |
| B | PE08\_TX3 | L1 | 2.611 | 2.61 | 1 |
| B | PE08\_RX0 | L1 | 2.79 | 2.791 | 1 |
| B | PE08\_RX1 | L1 | 2.624 | 2.625 | 1 |
| B | PE08\_RX2 | L1 | 2.602 | 2.605 | 3 |
| B | PE08\_RX3 | L1 | 2.721 | 2.72 | 1 |
| C | PE12\_TX0 | L10 | 9.264 | 9.263 | 1 |
| C | PE12\_TX1 | L10 | 9.521 | 9.524 | 3 |
| C | PE12\_TX2 | L10 | 9.09 | 9.09 | 0 |
| C | PE12\_TX3 | L10 | 9.6 | 9.599 | 1 |
| C | PE12\_RX0 | L10 | 9.171 | 9.173 | 2 |
| C | PE12\_RX1 | L10 | 9.176 | 9.178 | 2 |
| C | PE12\_RX2 | L10 | 9.278 | 9.282 | 4 |
| C | PE12\_RX3 | L10 | 9.236 | 9.234 | 2 |
| D | PE16\_TX0 | L3 | 5.488 | 5.488 | 0 |
| D | PE16\_TX1 | L3 | 5.292 | 5.291 | 1 |
| D | PE16\_TX2 | L3 | 5.376 | 5.374 | 2 |
| D | PE16\_TX3 | L3 | 5.633 | 5.63 | 3 |
| D | PE16\_RX0 | L3 | 5.622 | 5.619 | 3 |
| D | PE16\_RX1 | L3 | 5.465 | 5.467 | 2 |
| D | PE16\_RX2 | L3 | 5.8 | 5.798 | 2 |
| D | PE16\_RX3 | L3 | 5.493 | 5.492 | 1 |
| E | PE20\_TX0 | L3 | 7.037 | 7.035 | 2 |
| E | PE20\_TX1 | L3 | 7.016 | 7.015 | 1 |
| E | PE20\_TX2 | L3 | 6.496 | 6.496 | 0 |
| E | PE20\_TX3 | L3 | 6.985 | 6.987 | 2 |
| E | PE20\_RX0 | L3 | 6.841 | 6.838 | 3 |
| E | PE20\_RX1 | L3 | 7.1 | 7.1 | 0 |
| E | PE20\_RX2 | L3 | 6.485 | 6.481 | 4 |
| E | PE20\_RX3 | L3 | 6.575 | 6.577 | 2 |
| F | PE24\_TX0 | L10 | 10.4 | 10.397 | 3 |
| F | PE24\_RX0 | L10 | 10.225 | 10.227 | 2 |

**Sheet: Parts on the links**

| Ref des | Part | What it is | Datasheet numbers we have |
|---|---|---|---|
| J1, J2 | COM-HPC module connector pair | 400 pin, 5 mm stack | Rated 32 GT/s |
| J5 | CEM x16 slot, SMT | FPGA digitizer card | Rated 32 GT/s |
| J6, J7 | M.2 key M, 67 pin | SSDs | Rated 32 GT/s |
| J8, BP1-J1 | MCIO 4i | Drive bay cable | Rated 32 GT/s |
| BP1-J2 | E1.S edge connector (SFF-TA-1002 1C) | Drive bay | Rated 32 GT/s |
| J9 | M.2 key B, 67 pin | GNSS timing card | Rated 8 GT/s |
| U15 | 100 MHz HCSL fan-out buffer, 1:6 | Buffers the module REFCLK to J5, J6, J7, BP1, U22, J9. Common clock everywhere, SSC on (-0.5 %) | Additive phase jitter, max, RMS, common clock filters: 0.25 ps at 8 GT/s, 0.18 ps at 16 GT/s, 0.12 ps at 32 GT/s |
| C201-C250 | AC coupling on the U22 transmit pairs only | 220 nF 0402 X7R 16 V | Other channels have their caps on the module or the card |

## TG4200\_coupon\_IL\_lot2231.csv

[Open the file](inputs/TG4200_coupon_IL_lot2231.csv) · CSV table, 7 KB

| ! Tintic Geophysical - HW lab - VNA export |   |   |   |   |
|---|---|---|---|---|
| ! Coupon: TG-4200 carrier rev C | fab lot 2231 | coupon SN 07 (current laminate | ML-9) |   |
| ! Date: 2026-02-24  Operator: L. Mensah  Temp: 23 C |   |   |   |   |
| ! Cal: SOLT at cable ends. Launches and coupon vias are NOT de-embedded - same launch on 2 in and 10 in traces |   |   |   |   |
| ! Traces: 85 ohm diff | same widths/spaces as the PCIe pairs on that layer. Coupon vias backdrilled. |   |   |   |
| ! Values: SDD21 in dB |   |   |   |   |
| Freq\_GHz | L1\_2in | L1\_10in | L3\_2in | L3\_10in |
| 0.1 | -0.169 | -0.654 | -0.150 | -0.610 |
| 0.2 | -0.227 | -0.952 | -0.216 | -0.877 |
| 0.3 | -0.275 | -1.187 | -0.267 | -1.104 |
| 0.4 | -0.324 | -1.390 | -0.303 | -1.284 |
| 0.5 | -0.371 | -1.595 | -0.353 | -1.463 |
| 0.6 | -0.410 | -1.752 | -0.376 | -1.625 |
| 0.7 | -0.452 | -1.924 | -0.430 | -1.770 |
| 0.8 | -0.482 | -2.080 | -0.445 | -1.910 |
| 0.9 | -0.519 | -2.228 | -0.471 | -2.043 |
| 1.0 | -0.555 | -2.368 | -0.499 | -2.182 |
| 1.1 | -0.581 | -2.519 | -0.545 | -2.306 |
| 1.2 | -0.612 | -2.643 | -0.571 | -2.433 |
| 1.3 | -0.644 | -2.778 | -0.600 | -2.560 |
| 1.4 | -0.676 | -2.918 | -0.628 | -2.669 |
| 1.5 | -0.698 | -3.046 | -0.656 | -2.800 |
| 1.6 | -0.737 | -3.167 | -0.682 | -2.909 |
| 1.7 | -0.770 | -3.285 | -0.714 | -3.024 |
| 1.8 | -0.800 | -3.413 | -0.737 | -3.129 |
| 1.9 | -0.819 | -3.533 | -0.756 | -3.238 |
| 2.0 | -0.845 | -3.663 | -0.787 | -3.355 |
| 2.1 | -0.876 | -3.776 | -0.810 | -3.443 |
| 2.2 | -0.896 | -3.880 | -0.824 | -3.560 |
| 2.3 | -0.924 | -3.988 | -0.850 | -3.657 |
| 2.4 | -0.954 | -4.104 | -0.870 | -3.752 |
| 2.5 | -0.966 | -4.215 | -0.898 | -3.847 |
| 2.6 | -0.996 | -4.338 | -0.920 | -3.961 |
| 2.7 | -1.018 | -4.439 | -0.941 | -4.051 |
| 2.8 | -1.040 | -4.537 | -0.972 | -4.150 |
| 2.9 | -1.073 | -4.640 | -0.994 | -4.247 |
| 3.0 | -1.093 | -4.744 | -1.007 | -4.338 |
| 3.1 | -1.107 | -4.841 | -1.051 | -4.430 |
| 3.2 | -1.149 | -4.961 | -1.054 | -4.537 |
| 3.3 | -1.165 | -5.058 | -1.072 | -4.623 |
| 3.4 | -1.192 | -5.161 | -1.093 | -4.705 |
| 3.5 | -1.208 | -5.266 | -1.128 | -4.809 |
| 3.6 | -1.242 | -5.363 | -1.142 | -4.897 |
| 3.7 | -1.249 | -5.450 | -1.147 | -4.991 |
| 3.8 | -1.278 | -5.559 | -1.183 | -5.069 |
| 3.9 | -1.296 | -5.660 | -1.204 | -5.157 |
| 4.0 | -1.317 | -5.751 | -1.231 | -5.249 |
| 4.1 | -1.343 | -5.849 | -1.239 | -5.339 |
| 4.2 | -1.355 | -5.946 | -1.267 | -5.422 |
| 4.3 | -1.381 | -6.038 | -1.292 | -5.514 |
| 4.4 | -1.412 | -6.143 | -1.309 | -5.611 |
| 4.5 | -1.419 | -6.235 | -1.327 | -5.679 |
| 4.6 | -1.460 | -6.321 | -1.341 | -5.776 |
| 4.7 | -1.477 | -6.421 | -1.361 | -5.843 |
| 4.8 | -1.496 | -6.506 | -1.384 | -5.937 |
| 4.9 | -1.533 | -6.602 | -1.404 | -6.029 |
| 5.0 | -1.549 | -6.694 | -1.409 | -6.117 |
| 5.1 | -1.556 | -6.794 | -1.437 | -6.194 |
| 5.2 | -1.576 | -6.875 | -1.469 | -6.283 |
| 5.3 | -1.593 | -6.981 | -1.473 | -6.358 |

… (147 more rows in the original file)
