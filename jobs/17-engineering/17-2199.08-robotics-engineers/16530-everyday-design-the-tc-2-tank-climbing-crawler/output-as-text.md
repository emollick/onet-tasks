# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TC-2\_Design\_Calculation.xlsx

[Open the file](output/TC-2_Design_Calculation.xlsx) · Excel workbook, 80 KB

**Sheet: Summary**

| TC-2 Tank Shell Crawler - Design calculation |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| DR-TC2-001 Rev B \| Work order RB-2026-014 \| Goes with drawing TC2-1000 Rev A \| All values on this sheet are live |   |   |   |   |   |   |   |
| Result |   |   |   |   |   |   |   |
| The design meets every requirement of DR-TC2-001 Rev B on all 13 TC-2 tanks. |   |   |   |   |   |   |   |
| Governing tank: TK-107, LC1 traction ratio 2.19 against 2.0. |   |   |   |   |   |   |   |
| Selected platform |   |   |   |   |   |   |   |
|   | Wheels | 4 x MW-100-40, bored 17 mm |   |   |   |   |   |
|   | Gearmotors | 4 x PG60-99-B |   |   |   |   |   |
|   | Motor drives | 2 x CD2-48-3 |   |   |   |   |   |
|   | Tether | HT-14-4E, 30 m, with TK-48E |   |   |   |   |   |
|   | Power supply | GE-750-48 |   |   |   |   |   |
|   | Wheelbase x track | 300 x 356 mm |   |   |   |   |   |
|   | Overall L x W x H | 400 x 396 x 191 mm |   |   |   |   |   |
|   | Mass, without tether | 21.76 kg |   |   |   |   |   |
|   | Purchased cost | \$9,160 |   |   |   |   |   |
| Req. | Requirement | Value | Limit | Unit | Status | Sheet | Remark |
| P1 | Travel speed at rated gearmotor speed | 7.5398 | 6 | m/min | PASS | Geometry |   |
| P2 | Mass ready to lift | 21.76 | 22.7 | kg | PASS | Mass and CG |   |
| P3 | Overall length | 400 | 480 | mm | PASS | Geometry |   |
| P3 | Overall width | 396 | 430 | mm | PASS | Geometry |   |
| P3 | Overall height | 191 | 200 | mm | PASS | Geometry |   |
| P4 | Shell clearance, curvature and crown deducted | 14.0787 | 8 | mm | PASS | Geometry | Worst tank, its own crown |
| P5 | Wheel tilt, smallest tank | 2.7894 | 3 | deg | PASS | Geometry |   |
| P6 | Clear space round the SH-210 | 35 | 10 | mm | PASS | Geometry | On centerlines, face 92 mm above shell |
| P7 | CG from centerlines, larger of the two | 1.1765 | 15 | mm | PASS | Mass and CG |   |
| P8 | Tether aft, lug forward, two handles | as drawn |   |   | see dwg | TC2-1000 | Arrangement requirement, shown on the drawing |
| P9 | Gearmotor enclosure | 65 | 65 | IP | PASS | Geometry | Rated -20 to +50 °C |
| P10 | Held by rated brakes on loss of power | 6.5925 | 12 | N·m | PASS | Load Cases | Spring-applied, see LC6 |
| LC1 | Traction / weight, heading up | 2.1934 | 2 | - | PASS | Tank Adhesion | Governing tank TK-107 |
| LC2 | Traction / weight, heading horizontally | 2.1934 | 2 | - | PASS | Tank Adhesion | Governing tank TK-107 |
| LC3 | Traction / weight, upper wheels on seam | 1.7402 | 1.5 | - | PASS | Tank Adhesion | Governing tank TK-107 |
| LC1-3 | Lowest net wheel force | 169.929 | 100 | N | PASS | Tank Adhesion | Governing tank TK-107 |
| LC4 | 1.25 x pivot torque | 25.545 | 28 | N·m | PASS | Load Cases | Tallest tank |
| LC5 | 1.5 x climb torque | 6.3844 | 12 | N·m | PASS | Load Cases | Tallest tank |
| LC6 | 2.0 x holding torque, brakes | 6.5925 | 12 | N·m | PASS | Load Cases | Tallest tank |
| E2 | Tether length | 30 | 29.0688 | m | PASS | Power Feed | Limit is tallest tank + 12 m |
| E4 | Voltage at crawler, E3 load | 41.7252 | 40 | V | PASS | Power Feed | Load 507 W |
|   | Tether current | 12.1605 | 15 | A | PASS | Power Feed | Vendor ampacity |
| E5 | Power supply rating | 750 | 608.88 | W | PASS | Power Feed |   |
| E6 | Four axes, brake control, STO | 4 | 4 | axes | PASS | Power Feed | Both drives fit E-210 |
| 6 | Lightest qualifying combination | 1 | 1 |   | PASS | Selection | Number of quoted combinations that qualify |
| 6 | Purchased cost, one crawler | 9160 | 10500 | USD | PASS | Components |   |
| 6 | Shortest delivery float | 4 | 0 | days | PASS | Components | Gearmotors arrive March 16 if released February 2 |
| Open items are on the Notes sheet. Items 1 and 2 (gearmotor shaft load, fall-arrest lug load) need answers from outside this workbook. |   |   |   |   |   |   |   |

**Sheet: Components**

| Selected components for order |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One crawler. Release Monday 2026-02-02. From TC-2\_Component\_Quotes\_2026-01-09. USD, FOB Billings, freight included |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Part no. | Order description | Vendor | Quote no. | Quote valid through | Qty | Unit | Unit price | Ext. price | Lead (wk) | Delivery | Needed | Days in hand | Status |
| Order these part numbers and quantities. Delivery = release date + quoted lead time. The wheel bore suffix -B17 matches the 17 mm gearmotor shaft. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1 | MW-100-40-B17 | Magnetic drive wheel, 100 OD x 40 wide, bored 17 mm H7, ISO key, M6 axial retaining screw. Two pairs, each pair of opposite polarity | Fluxline Magnetics | FM-26-0117 | 2026-03-06 | 4 | ea | 485 | 1940 | 4 | 2026-03-02 | 2026-03-20 | 18 | PASS |
| 2 | PG60-99-B | 48 VDC brushless planetary gearmotor, spring-applied brake, hall sensor + encoder, 17 x 45 shaft, IP65 | Corvane Motion | Q-448210-2 | 2026-02-28 | 4 | ea | 1180 | 4720 | 6 | 2026-03-16 | 2026-03-20 | 4 | PASS |
| 3 | CD2-48-3 | Brushless servo drive, 2 axes, 18-60 VDC, 2 brake outputs, safe torque off, 100 x 70 x 28. Mounts in E-210 | Corvane Motion | Q-448210-2 | 2026-02-28 | 2 | ea | 640 | 1280 | 3 | 2026-02-23 | 2026-03-20 | 25 | PASS |
| 4 | HT-14-4E | Hybrid tether, 2 x 14 AWG + 4-pair Cat 5e + aramid, PUR jacket. One continuous length | Harbormaster Cable | HC-19884 | 2026-03-31 | 30 | m | 21.5 | 645 | 3 | 2026-02-23 | 2026-03-20 | 25 | PASS |
| 5 | TK-48E | Connector and strain relief termination kit for the tether, one per cable | Harbormaster Cable | HC-19884 | 2026-03-31 | 1 | ea | 165 | 165 | 3 | 2026-02-23 | 2026-03-20 | 25 | PASS |
| 6 | GE-750-48 | Power supply, 120 VAC in, 48 VDC fixed out, 750 W. Mounts in the existing ground control case | Gallatin Electric Supply | 26-00391 | 2026-02-07 | 1 | ea | 410 | 410 | 1 | 2026-02-09 | 2026-03-20 | 39 | PASS |
|   |   | Total, one crawler |   |   |   |   |   |   | 9160 |   |   |   |   |   |
|   |   | DR-TC2-001 limit |   |   |   |   |   |   | 10500 |   |   |   |   |   |
|   |   | Left under the limit |   |   |   |   |   |   | 1340 | PASS |   |   |   |   |
|   |   | Shortest delivery float (days) |   |   |   |   |   |   |   |   |   |   | 4 |   |
| Purchase orders by quote |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Quote no. | Lines | Vendor | Order value | Terms |   |   |   |   |   |   |   |   |   |
|   | FM-26-0117 | Item 1 | Fluxline Magnetics, Tulsa, OK | 1940 | Net 30 |   |   |   |   |   |   |   |   |   |
|   | Q-448210-2 | Items 2 and 3 | Corvane Motion, Rockford, IL | 6000 | Net 30 |   |   |   |   |   |   |   |   |   |
|   | HC-19884 | Items 4 and 5 | Harbormaster Cable, Houston, TX | 810 | Net 30 |   |   |   |   |   |   |   |   |   |
|   | 26-00391 | Item 6. Quote expires 2026-02-07 | Gallatin Electric Supply, Bozeman, MT | 410 | Net 30 |   |   |   |   |   |   |   |   |   |
|   |   | Total of orders |   | 9160 |   |   |   |   |   |   |   |   |   |   |
| Before release |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1.  Gearmotors are the long lead item, 6 weeks. A release on February 2 gives Monday, March 16. A slip of more than 4 days misses March 20. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2.  Get Corvane to confirm in writing, before February 2, that the PG60-99-B shaft takes the wheel loads in Notes, open item 1. If it does not, hold items 1 and 2. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3.  Ask Corvane for the shaft key size and give it to Fluxline with the order. ISO key for a 17 mm shaft is 5 x 5 mm. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 4.  Not on this list: SH-210, E-210, couplant line and ground control case are existing. Frame, handles and lug are made in the shop. No spares are included. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Notes**

| Method, assumptions and open items |   |   |
|---|---|---|
|   | Subject | Text |
| Method |   |   |
|   | LC4 pivot torque | Side scrub (0.60 x pull) acts at half the wheelbase; drive force acts at half the track. Drive force per wheel = 0.60 x pull x wheelbase / track + 0.03 x pull + weight / 4. Scrub is treated as fully sideways, as the DR states. |
|   | Overturning | Moment = crawler weight x CG height + tether and line weight x attachment height, about the wheel contact plane. It unloads the two upper wheels equally. Push-off is shared by four wheels. |
|   | Voltage | The E3 load is taken as constant power, which is how the drives behave and is the harder case. Vendor conductor resistance is taken as the 20 °C value. |
|   | Wheel data | Linear interpolation in gap and in plate thickness, as the data sheet directs. A gap over 2.00 mm or plate under 4.8 mm is outside the data and is set to zero pull. T-31A (0.189 in = 4.80 mm) is right at the end of the plate data. |
| Assumptions |   |   |
|   | Tether connector mass | The DR frame allowance names the tether connector, so the TK-48E crawler half (0.15 kg) is taken as inside the 3.0 kg. Carried separately the crawler is 21.91 kg, against a limit of 22.7 kg. |
|   | Enclosure on 15 mm standoffs | SH210-ICD-01 brings the head cables up through a 60 x 40 opening in the middle of the deck, which is under E-210. The standoffs let the cables run aft to the connector face. |
|   | Head float | Shell curvature and seam crown both push the head up toward the deck. Track is held to 356 mm so that their sum stays inside the 6 mm float on every TC-2 tank. |
|   | TK-48E size | The quote gives no dimensions. The drawing reserves 45 mm long x 50 mm wide on the deck, aft of the plug space. |
|   | Ambient and shell temperature | Hottest TC-2 shells are T-12 and T-15 at 150 °F (66 °C). Wheel limit is 70 °C. |
| Open items |   |   |
|   | 1. Gearmotor shaft load (Corvane) | The quote gives no radial or axial shaft rating. In a pivot turn each wheel puts about 759 N radial at 30 mm from the mounting face, together with 384 N axial (Load Cases, rows 55 to 57). Vendor confirmation is needed before the February 2 release. |
|   | 2. Fall-arrest lug load (Safety) | No arrest load is given in the DR. The lug is located on TC2-1000 but cannot be sized until the reel maximum arrest force is given. |
|   | 3. Frame mass (detail design) | The frame allowance is tight: the indicative build-up on Mass and CG comes to 2.9 kg. There is 0.94 kg of room in all before P2 fails. Enter the detailed frame mass and CG in Mass and CG, row 10. |
|   | 4. Coating on TK-107 (Field Planning) | TK-107 governs LC1. It passes at the 37 mil in the program and stops passing above about 44 mil. The crew should check DFT on the N and W sides before launching. |
|   | 5. Frost | At the lowest frost coefficient measured on TC-1 (0.17) the crawler slides on the governing tank (Load Cases, row 54). The JSA rule against visible frost must stay. |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Blue on cream = input, change here. Black = formula. Everything else in the workbook follows from this sheet, Vendor Data and Tank Data |   |   |   |
| Selected components (part numbers must match Vendor Data) |   |   |   |
| Wheel | MW-100-40 |   | Lightest wheel that holds on every TC-2 tank, see Selection |
| Gearmotor | PG60-99-B |   | Lightest braked IP65 gearmotor that passes LC4 with the motors clear of the scan head |
| Motor drive | CD2-48-3 |   | Two axes with brake outputs and STO, fits E-210 |
| Power supply | GE-750-48 |   | Smallest that meets E5 |
| Tether | HT-14-4E |   | Lightest that meets E4 and ampacity |
| Arrangement (as drawn on TC2-1000) |   |   |   |
| Wheelbase | 300 | mm | Window and reasons on Geometry |
| Track (wheel center to wheel center) | 356 | mm | Window and reasons on Geometry |
| Scan head mounting face above shell (deck underside) | 92 | mm | SH210-ICD-01, 92 nominal, measured with the wheels on a flat shell |
| Deck thickness | 4 | mm | Aluminum plate, for detail design |
| Enclosure standoff height | 15 | mm | Lets the scan head cables run aft from the 60 x 40 pass-through under E-210 |
| Enclosure center, x | 0 | mm | On centerline |
| Tether and couplant line attachment height above shell | 120 | mm | Tether axis at the strain relief, above the deck. Used for both lines |
| Side plate thickness | 5 | mm | Aluminum. Must be non-magnetic |
| Running gap, side plate to wheel | 5 | mm |   |
| Lowest point of frame above shell | 20 | mm | Not lower than the gearmotor bodies |
| Handle top above shell | 158 | mm |   |
| Project data (DR-TC2-001 Rev B) |   |   |   |
| Damp traction coefficient, LC1 to LC3 | 0.4 | - | Section 4 |
| Dry scrub coefficient, LC4 | 0.6 | - | Section 4 |
| Rolling resistance | 0.03 | x pull | Section 4, LC5 |
| Scan head push-off | 45 | N | SH210-ICD-01 note 2 |
| LC1 / LC2 minimum traction ratio | 2 | - | Section 4 |
| LC3 minimum traction ratio | 1.5 | - | Section 4 |
| Minimum net contact force per wheel | 100 | N | Section 4 |
| LC4 torque factor | 1.25 | - | Section 4 |
| LC5 torque factor | 1.5 | - | Section 4 |
| LC6 brake factor | 2 | - | Section 4 |
| Minimum travel speed | 6 | m/min | P1 |
| Mass limit, ready to lift, no tether | 22.7 | kg | P2 |
| Envelope length | 480 | mm | P3 |
| Envelope width | 430 | mm | P3 |
| Envelope height | 200 | mm | P3 |
| Minimum shell clearance | 8 | mm | P4 |
| Maximum CG offset | 15 | mm | P7 |
| Ground run | 12 | m | E2 |
| Scan head and electronics load | 85 | W | E3 |
| Supply voltage | 48 | V | E1 |
| Minimum voltage at crawler | 40 | V | E4 |
| Supply rating factor | 1.2 | - | E5 |
| Couplant line, full | 0.09 | kg/m | Section 3 |
| Cost limit, one crawler | 10500 | USD | Section 6 |
| Order release date | 2026-02-02 |   | Section 6 |
| Needed in Billings | 2026-03-20 |   | Section 6 |
| Gravity | 9.81 | m/s² |   |
| Scan head (SH210-ICD-01 Rev C) |   |   |   |
| Head length, along travel | 170 | mm | Note 5 |
| Head width | 200 | mm |   |
| Clear space all round | 10 | mm | Note 4 |
| Float, each way | 6 | mm | Note 3 |
| Couplant port, aft of head center | 97 | mm | 85 + 12 projection, scaled from the ICD DXF |
| Enclosure E-210 (DR section 3) |   |   |   |
| Length x (connector face aft) | 160 | mm |   |
| Width y | 240 | mm |   |
| Height | 80 | mm |   |
| Space for plugs, aft | 45 | mm |   |
| Selected component data (looked up from Vendor Data) |   |   |   |

… (31 more rows in the original file)

**Sheet: Tank Adhesion**

| Tank-by-tank adhesion check, LC1 to LC3 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each TC-2 tank on its own highest coating reading, thinnest course and full shell height. Values from different tanks are not combined |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tank | Method | Dia. (ft) | Shell ht. (ft) | Plate (mm) | Coating gap (mm) | Seam crown (mm) | Shell temp. (°C) | Pull at gap, 10 mm plate (N) | Plate factor | Wheel pull (N) | Tether + line (kg) | Total weight (N) | LC1/LC2 traction (N) | LC1/LC2 ratio | LC3 traction (N) |
| Limit |   |   |   |   |   | 3.2 | 70 |   |   |   |   |   |   | 2 |   |
| TK-101 | TC-2 | 120 | 48 | 7.6708 | 0.4064 | 2.3813 | 32.2222 | 517.459 | 0.9577 | 495.547 | 4.3891 | 256.523 | 774.876 | 3.0207 | 616.301 |
| TK-104 | TC-2 | 100 | 48 | 7.5184 | 0.4318 | 2.3813 | 32.2222 | 510.55 | 0.9519 | 486.013 | 4.3891 | 256.523 | 759.621 | 2.9612 | 604.097 |
| TK-107 | TC-2 | 45 | 40 | 6.1722 | 0.9398 | 3.175 | 32.2222 | 396.04 | 0.8915 | 353.066 | 3.6576 | 249.347 | 546.906 | 2.1934 | 433.925 |
| TK-108 | Manual | 30 | 24 |   |   |   |   |   |   |   |   |   |   |   |   |
| T-12 | TC-2 | 140 | 56 | 8.7376 | 0.3556 | 2.3813 | 65.5556 | 531.277 | 0.9811 | 521.216 | 5.1206 | 263.699 | 815.947 | 3.0942 | 649.157 |
| T-15 | TC-2 | 140 | 56 | 8.5852 | 0.381 | 2.3813 | 65.5556 | 524.368 | 0.9788 | 513.24 | 5.1206 | 263.699 | 803.184 | 3.0458 | 638.947 |
| T-22 | TC-2 | 80 | 48 | 6.6548 | 0.381 | 1.5875 | 32.2222 | 524.368 | 0.9196 | 482.185 | 4.3891 | 256.523 | 753.496 | 2.9373 | 599.197 |
| T-31A | TC-2 | 24 | 24 | 4.8006 | 0.4572 | 1.5875 | 48.8889 | 503.642 | 0.78 | 392.865 | 2.1946 | 234.994 | 610.584 | 2.5983 | 484.867 |
| T-31B | Manual | 24 | 24 |   |   |   |   |   |   |   |   |   |   |   |   |
| 500-3 | TC-2 | 110 | 40 | 6.5532 | 0.7366 | 3.175 | 26.6667 | 437.109 | 0.9157 | 400.28 | 3.6576 | 249.347 | 622.448 | 2.4963 | 494.359 |
| 500-4 | TC-2 | 110 | 40 | 6.6294 | 0.6858 | 3.175 | 26.6667 | 448.894 | 0.9186 | 412.356 | 3.6576 | 249.347 | 641.769 | 2.5738 | 509.815 |
| W-2 | TC-2 | 30 | 24 | 5.1054 | 0.5588 | 2.3813 | 21.1111 | 478.358 | 0.8048 | 384.989 | 2.1946 | 234.994 | 597.983 | 2.5447 | 474.786 |
| B-6 | TC-2 | 40 | 32 | 5.8928 | 0.3302 | 2.3813 | 26.6667 | 538.186 | 0.8688 | 467.57 | 2.9261 | 242.17 | 730.112 | 3.0149 | 580.49 |
| B-7 | TC-2 | 40 | 32 | 5.9436 | 0.3556 | 2.3813 | 26.6667 | 531.277 | 0.8729 | 463.761 | 2.9261 | 242.17 | 724.017 | 2.9897 | 575.614 |
| AS-1 | Manual | 50 | 40 |   |   |   |   |   |   |   |   |   |   |   |   |
| G-210 | TC-2 | 35 | 32 | 5.8166 | 0.4064 | 2.3813 | 26.6667 | 517.459 | 0.8626 | 446.36 | 2.9261 | 242.17 | 696.176 | 2.8747 | 553.34 |
| Lowest LC1/LC2 ratio |   |   | 2.1934 |   | Governing tank is shaded. Wheel pull = catalog pull at the coating gap x plate factor. Traction = coefficient x (sum of wheel pulls less 45 N push-off). LC3 puts the upper two wheels at 60% pull. |   |   |   |   |   |   |   |   |   |   |
| on tank |   |   | TK-107 |   | Net force is at the upper wheels: pull less a quarter of the push-off less moment / (2 x wheelbase) heading up, or / (2 x track) heading horizontally. |   |   |   |   |   |   |   |   |   |   |
| Lowest LC3 ratio |   |   | 1.7402 |   | Last column is the coating reading at which the tank would just meet every LC1 to LC3 limit. 79 mil is the end of the wheel data (2.00 mm) and is a cap, not a result. Use it to judge a spot reading higher than the 653 report. |   |   |   |   |   |   |   |   |   |   |
| on tank |   |   | TK-107 |   | TK-104: the crawler stops below the wind girder at 45 ft. The full 48 ft is used, as the DR requires. |   |   |   |   |   |   |   |   |   |   |
| Lowest net force (N) |   |   | 169.929 |   |   |   |   |   |   |   |   |   |   |   |   |
| on tank |   |   | TK-107 |   |   |   |   |   |   |   |   |   |   |   |   |
| TC-2 tanks checked |   |   | 13 |   |   |   |   |   |   |   |   |   |   |   |   |
| TC-2 tanks that pass |   |   | 13 |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Load Cases**

| Load cases LC1 to LC6 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| DR-TC2-001 section 4. Acceptance is the DR limit; margin = value / limit (or capacity / demand) |   |   |   |   |   |   |
| Result | Value | Unit | Limit | Margin | Status | Basis |
| LC1 Heading up: traction / total weight | 2.1934 | - | 2 | 1.0967 | PASS | Governing tank TK-107 |
| LC2 Heading horizontally: traction / total weight | 2.1934 | - | 2 | 1.0967 | PASS | Same total traction and weight as LC1 |
| LC3 Upper wheels on horizontal seam: traction / total weight | 1.7402 | - | 1.5 | 1.1602 | PASS | Governing tank TK-107 |
| LC1-LC3 Overturning: lowest net wheel force | 169.929 | N | 100 | 1.6993 | PASS | Governing tank TK-107, LC3, upper wheels |
| LC4 Pivot turn: 1.25 x wheel torque | 25.545 | N·m | 28 | 1.0961 | PASS | Intermittent rating of the gearmotor |
| LC5 Continuous climb: 1.5 x wheel torque | 6.3844 | N·m | 12 | 1.8796 | PASS | Continuous rating of the gearmotor |
| LC6 Power off: 2.0 x wheel torque | 6.5925 | N·m | 12 | 1.8203 | PASS | Rated brake holding torque |
| Weight on the tallest TC-2 tank (LC4, LC5, LC6) |   |   |   |   |   |   |
| Tallest TC-2 tank | 56 | ft | Manual tanks excluded |   |   |   |
| Tallest TC-2 tank | 17.0688 | m |   |   |   |   |
| Crawler | 21.76 | kg | Mass and CG |   |   |   |
| Tether and couplant line | 5.1206 | kg | (tether + couplant line) kg/m x full shell height |   |   |   |
| Total weight | 263.699 | N |   |   |   |   |
| Weight per wheel | 65.9248 | N | Shared equally, DR section 4 |   |   |   |
| Wheel radius | 0.05 | m |   |   |   |   |
| LC4 Pivot turn in place on a dry vertical shell |   |   |   |   |   |   |
| Full catalog wheel pull | 640 | N | Zero gap, 10 mm plate; no push-off |   |   |   |
| Side scrub force per wheel | 384 | N | 0.60 x pull |   |   |   |
| Scrub resisting moment, all four wheels | 230.4 | N·m | Side force acts at half the wheelbase from the turning center |   |   |   |
| Drive force per wheel to overcome scrub | 323.596 | N | Drive force acts at half the track, so force = scrub x wheelbase / track |   |   |   |
| Wheelbase / track | 0.8427 | - |   |   |   |   |
| Rolling resistance per wheel | 19.2 | N | 0.03 x pull |   |   |   |
| Weight per wheel | 65.9248 | N |   |   |   |   |
| Drive force per wheel | 408.72 | N |   |   |   |   |
| Share of dry tread grip used (information) | 1.0469 | - | 0.61 = mean dry pull along the wheel, TC-1 bench tests. Near 1.0 the treads start to slip as well as scrub, which still turns the crawler |   |   |   |
| Wheel torque | 20.436 | N·m |   |   |   |   |
| LC5 Continuous climb |   |   |   |   |   |   |
| Drive force per wheel | 85.1248 | N | Rolling resistance + weight |   |   |   |
| Wheel torque | 4.2562 | N·m |   |   |   |   |
| LC6 Power off |   |   |   |   |   |   |
| Force per wheel | 65.9248 | N | Weight only |   |   |   |
| Wheel torque | 3.2962 | N·m |   |   |   |   |
| Worked figures for the tank that governs LC1 |   |   |   |   |   |   |
| Tank | TK-107 |   |   |   |   |   |
| Coating gap | 0.9398 | mm | Highest spot reading |   |   |   |
| Plate | 6.1722 | mm | Thinnest course |   |   |   |
| Wheel pull | 353.066 | N | Interpolated pull x plate factor |   |   |   |
| Total weight | 249.347 | N | Crawler + tether and line over the shell height |   |   |   |
| Traction, all wheels on plate | 546.906 | N | 0.40 x (4 x pull - 45) |   |   |   |
| Traction, upper pair on crown | 433.925 | N | 0.40 x (2 x 0.6 x pull + 2 x pull - 45) |   |   |   |
| Overturning moment | 18.3964 | N·m | Crawler weight at CG height + tether weight at attachment height |   |   |   |
| Lowest net wheel force | 169.929 | N |   |   |   |   |
| Information only, not DR acceptance cases |   |   |   |   |   |   |
| Traction ratio on visible frost, governing tank | 0.9322 | - | Lowest frost result, TC-1 bench tests. Below 1.0 the crawler slides. The JSA already keeps crawlers off frost |   |   |   |
| Radial load on gearmotor shaft, LC4 | 759.376 | N | Wheel pull and drive force combined, acting at the wheel center |   |   |   |
| Distance from gearmotor face to wheel center | 30 | mm |   |   |   |   |
| Side (axial) load on gearmotor shaft, LC4 | 384 | N | Corvane quote gives no radial or axial shaft rating. Ask before release, see Notes |   |   |   |
| Radial load on wheel / rating | 0.5424 | - | Fluxline max. radial load |   |   |   |

**Sheet: Power Feed**

| Power feed |   |   |   |   |   |
|---|---|---|---|---|---|
| DR-TC2-001 section 5, E1 to E6. Constant-power load at the crawler, tether loop resistance out and back |   |   |   |   |   |
| Item | Value | Unit | Limit | Status | Basis |
| Tallest TC-2 tank + ground run | 29.0688 | m |   |   | E2 |
| Tether length to order | 30 | m |   |   | Next stock length, 5 m steps |
| Motor load, four at intermittent current | 422.4 | W |   |   | 4 x intermittent current x 48 V |
| Scan head and electronics | 85 | W |   |   | E3 |
| E3 design load at the crawler | 507.4 | W |   |   |   |
| Loop resistance | 0.516 | ohm |   |   | Two conductors, full ordered length, vendor resistance |
| E4 Voltage at the crawler | 41.7252 | V | 40 | PASS | Constant power load: V = (Vs + sqrt(Vs² - 4 R P)) / 2. Current rises as the voltage falls |
| Tether current | 12.1605 | A | 15 | PASS | Limit is the vendor ampacity |
| E5 Power supply rating | 750 | W | 608.88 | PASS | Limit is 1.2 x E3 load |
| Power supply output including tether loss | 583.705 | W | 750 | PASS | Supply must also cover the loss in the tether |
| E6 Drive axes | 4 | - | 4 | PASS | One axis per gearmotor |
| E6 Drive continuous current per axis | 3 | A | 1.3 | PASS | Limit is gearmotor continuous current |
| E6 Drive peak current per axis | 6 | A | 2.2 | PASS | Limit is gearmotor intermittent current |
| E6 Brake output / safe torque off | Yes, 2 ch. / Yes |   |   | PASS | Both required |
| Cross-checks (information) |   |   |   |   |   |
| Voltage if the load draws constant current | 42.5455 | V |   |   | Less severe than the constant-power figure used above |
| Voltage with conductors at 50 °C | 40.8319 | V | 40 | PASS | Vendor resistance taken as 20 °C. Tether in the sun or left on the reel |
| Travel speed at the E4 voltage | 6.5542 | m/min | 6 | PASS | Speed scaled with voltage |
| All four tether gauges at the E3 load |   |   |   |   |   |
| Tether | Voltage at crawler (V) | Current (A) | Ampacity (A) | Meets E4 | Tether + line on tallest tank (kg) |
| HT-16-4E | 36.2386 | 14.0016 | 10 | FAIL | 4.2672 |
| HT-14-4E | 41.7252 | 12.1605 | 15 | PASS | 5.1206 |
| HT-12-4E | 44.288 | 11.4568 | 20 | PASS | 6.4861 |
| HT-10-4E | 45.7368 | 11.0939 | 30 | PASS | 8.5344 |

**Sheet: Mass and CG**

| Mass and center of gravity |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Datum: x forward from mid-wheelbase, y to port from mid-track, z out from the shell. mm, kg |   |   |   |   |   |   |   |   |   |   |
| Item | Qty | Unit mass (kg) | Mass (kg) | x (mm) | y (mm) | z (mm) | m·x | m·y | m·z | Source |
| Magnetic wheels | 4 | 1.5 | 6 | 0 | 0 | 50 | 0 | 0 | 300 | Fluxline data sheet. Symmetric set of four |
| Gearmotors | 4 | 1.65 | 6.6 | 0 | 0 | 50 | 0 | 0 | 330 | Corvane quote. CG taken at the wheel axis; four units are symmetric about both centerlines |
| SH-210 scan head, wet | 1 | 3.2 | 3.2 | -8 | 0 | 42 | -25.6 | 0 | 134.4 | SH210-ICD-01: CG 8 mm aft of head center, 42 mm above shell |
| Enclosure E-210 | 1 | 2.6 | 2.6 | 0 | 0 | 151 | 0 | 0 | 392.6 | DR section 3: 40 mm above its base, centered |
| Motor drives, in E-210 | 2 | 0.18 | 0.36 | 0 | 0 | 151 | 0 | 0 | 54.36 | Corvane quote. Taken at the enclosure CG |
| Frame, deck, hubs, handles, lug, fasteners, wiring, tether connector | 1 | 3 | 3 | 0 | 0 | 75 | 0 | 0 | 225 | DR section 3 fixed allowance. REPLACE with detailed frame mass and CG |
| TK-48E termination, crawler half | 0 | 0.15 | 0 | -150 | 0 | 120 | 0 | 0 | 0 | Taken as the "tether connector" inside the 3.0 kg allowance, so qty is 0. Set qty to 1 to carry it separately |
| Crawler ready to lift, without tether |   |   | 21.76 | -1.1765 | 0 | 66.0092 | -25.6 | 0 | 1436.36 | CG position in the bold row |
| Check |   | Value | Limit | Unit | Status |   |   |   |   |   |
| P2 Mass ready to lift |   | 21.76 | 22.7 | kg | PASS |   |   |   |   |   |
| P7 CG from mid-wheelbase |   | 1.1765 | 15 | mm | PASS |   |   |   |   |   |
| P7 CG from mid-track |   | 0 | 15 | mm | PASS |   |   |   |   |   |
| Room for the frame to move in detail design |   |   |   |   |   |   |   |   |   |   |
| Mass left under the 22.7 kg limit |   | 0.94 | kg | Frame total may not exceed the allowance plus this |   |   |   |   |   |   |
| Largest fore-aft offset of the frame CG that keeps P7 |   | 100.267 | mm | At the frame mass entered above |   |   |   |   |   |   |
| Mass with TK-48E carried separately |   | 21.91 | kg | Still under P2 |   |   |   |   |   |   |
| Tether and couplant line, tallest TC-2 tank |   | 5.1206 | kg | Not part of the lift mass; carried on the shell, see Load Cases |   |   |   |   |   |   |
| Can the frame be built inside 3.0 kg? Indicative only, sized from TC2-1000 outline; not used in any check |   |   |   |   |   |   |   |   |   |   |
| Part | Qty | Volume basis (mm) | Each (kg) | Total (kg) |   |   |   |   |   |   |
| Deck, 372 x 306 plate | 1 | x deck thk. | 1.2294 | 1.2294 |   |   |   |   |   |   |
| Side plates, 372 x 72 | 2 | x side thk. | 0.3616 | 0.7232 |   |   |   |   |   |   |
| Cross members, 296 x 30 x 4 | 2 |   | 0.0959 | 0.1918 |   |   |   |   |   |   |
| Lightening and cut-outs | 1 | estimate | -0.25 | -0.25 |   |   |   |   |   |   |
| Handles | 2 | estimate | 0.12 | 0.24 |   |   |   |   |   |   |
| Lug and tether bracket | 1 | estimate | 0.1 | 0.1 |   |   |   |   |   |   |
| Standoffs, fasteners, wheel keys and retainers | 1 | estimate | 0.25 | 0.25 |   |   |   |   |   |   |
| Wiring | 1 | estimate | 0.25 | 0.25 |   |   |   |   |   |   |
| Tether connector (TK-48E crawler half) | 1 | quote | 0.15 | 0.15 |   |   |   |   |   |   |
| Indicative frame total |   |   |   | 2.8844 | within allowance |   |   |   |   |   |

**Sheet: Geometry**

| Envelope, clearance, wheel tilt and scan head fit |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| DR-TC2-001 section 2, P3 to P8, and SH210-ICD-01 Rev C |   |   |   |   |   |   |   |   |   |   |
| Item | Value | Unit | Limit | Status | Basis |   |   |   |   |   |
| P3 Overall length | 400 | mm | 480 | PASS | Over the wheels. Frame, lug and tether clamp stay inside this |   |   |   |   |   |
| P3 Overall width | 396 | mm | 430 | PASS | Over the wheels |   |   |   |   |   |
| P3 Overall height | 191 | mm | 200 | PASS | Top of E-210 |   |   |   |   |   |
| P1 Travel speed at rated gearmotor speed | 7.5398 | m/min | 6 | PASS | Fluxline peripheral limit is 20 m/min |   |   |   |   |   |
| P4 Lowest clearance on any TC-2 tank | 14.0787 | mm | 8 | PASS | Tank-by-tank table below. Gearmotor and frame height above the wheel contact plane, less shell curvature across the track, less that tank's own seam crown |   |   |   |   |   |
| P5 Highest wheel tilt on any TC-2 tank | 2.7894 | deg | 3 | PASS | asin(half track / shell radius), crawler heading vertical |   |   |   |   |   |
| P9 Gearmotor enclosure | 65 | IP | 65 | PASS | IP65 or better |   |   |   |   |   |
| P6 Gap from head to gearmotor bodies | 35 | mm | 10 | PASS | ICD note 4 |   |   |   |   |   |
| P6 Gap from head to side plates | 48 | mm | 10 | PASS | ICD note 4 |   |   |   |   |   |
| P6 Head float used, shell curvature plus crown | 5.9213 | mm | 6 | PASS | Shell comes closer to the head on small tanks. ICD allows 6 mm up |   |   |   |   |   |
| Space aft of the couplant port to the gearmotor body | 23 | mm | 20 | PASS | Room for the 6 mm line or an elbow. No ICD limit; 20 mm used |   |   |   |   |   |
| Wheel rims, front to rear | 200 | mm | 25 | PASS | Fluxline handling note |   |   |   |   |   |
| Gap between opposite gearmotors at mid-track | 12 | mm | 10 | PASS | Gearmotors are in line across the crawler. 10 mm used |   |   |   |   |   |
| Shaft length in the wheel hub | 33 | mm | 25.5 | PASS | Shaft ends 3 mm inside the hub so the M6 retaining screw and washer clamp the wheel. At least 1.5 x shaft diameter used |   |   |   |   |   |
| Gearmotor top to deck underside | 12 | mm | 5 | PASS | Radial cable exit and deck fasteners |   |   |   |   |   |
| How the wheelbase was set |   |   |   |   |   |   |   |   |   |   |
| Shortest: gearmotors clear of the head float zone | 250 | mm |   |   | Head 170 + 2 x 10 + body diameter |   |   |   |   |   |
| Shortest: with 20 mm behind the couplant port | 294 | mm |   |   | Governs the lower end |   |   |   |   |   |
| Longest: LC4 at this track | 336.416 | mm |   |   | Longer makes the pivot harder |   |   |   |   |   |
| Wheelbase used | 300 | mm |   |   | Near the short end, to keep pivot torque down (TC-1 stalled in pivot turns) |   |   |   |   |   |
| How the track was set |   |   |   |   |   |   |   |   |   |   |
| Narrowest: gearmotors in line, 10 mm between | 354 | mm |   |   |   |   |   |   |   |   |
| Widest: 3.0° wheel tilt on the smallest tank | 382.848 | mm |   |   |   |   |   |   |   |   |
| Widest: transport case | 390 | mm |   |   |   |   |   |   |   |   |
| Track used | 356 | mm |   |   | Widest even figure that keeps curvature plus crown inside the 6 mm head float on every tank; leaves tilt margin for wheel alignment |   |   |   |   |   |
| Clearance, tilt and head float by tank, crawler heading vertical |   |   |   |   |   |   |   |   |   |   |
| Lowest part above wheel contact plane | 20 | mm |   |   |   |   |   |   |   |   |
| Curvature = R - sqrt(R² - (track/2)²), taken at mid-track where it is greatest. Heading horizontally it is taken across the wheelbase and is smaller. |   |   |   |   |   |   |   |   |   |   |
| Tank | Method | Shell radius (mm) | Curvature (mm) | Seam crown (mm) | Head float left (mm) | Wheel tilt (deg) | Curvature + crown (mm) | Clearance (mm) | Status | (radius, TC-2) |
| TK-101 | TC-2 | 18288 | 0.8663 | 2.3813 | 2.7525 | 0.5577 | 3.2475 | 16.7525 | PASS | 18288 |
| TK-104 | TC-2 | 15240 | 1.0395 | 2.3813 | 2.5792 | 0.6692 | 3.4208 | 16.5792 | PASS | 15240 |
| TK-107 | TC-2 | 6858 | 2.3104 | 3.175 | 0.5146 | 1.4873 | 5.4854 | 14.5146 | PASS | 6858 |
| TK-108 | Manual | 4572 |   |   |   |   |   |   | not TC-2 |   |
| T-12 | TC-2 | 21336 | 0.7425 | 2.3813 | 2.8762 | 0.478 | 3.1238 | 16.8762 | PASS | 21336 |
| T-15 | TC-2 | 21336 | 0.7425 | 2.3813 | 2.8762 | 0.478 | 3.1238 | 16.8762 | PASS | 21336 |
| T-22 | TC-2 | 12192 | 1.2994 | 1.5875 | 3.1131 | 0.8365 | 2.8869 | 17.1131 | PASS | 12192 |
| T-31A | TC-2 | 3657.6 | 4.3338 | 1.5875 | 0.0787 | 2.7894 | 5.9213 | 14.0787 | PASS | 3657.6 |
| T-31B | Manual | 3657.6 |   |   |   |   |   |   | not TC-2 |   |
| 500-3 | TC-2 | 16764 | 0.945 | 3.175 | 1.88 | 0.6084 | 4.12 | 15.88 | PASS | 16764 |
| 500-4 | TC-2 | 16764 | 0.945 | 3.175 | 1.88 | 0.6084 | 4.12 | 15.88 | PASS | 16764 |
| W-2 | TC-2 | 4572 | 3.4663 | 2.3813 | 0.1524 | 2.2312 | 5.8476 | 14.1524 | PASS | 4572 |
| B-6 | TC-2 | 6096 | 2.5993 | 2.3813 | 1.0194 | 1.6732 | 4.9806 | 15.0194 | PASS | 6096 |
| B-7 | TC-2 | 6096 | 2.5993 | 2.3813 | 1.0194 | 1.6732 | 4.9806 | 15.0194 | PASS | 6096 |
| AS-1 | Manual | 7620 |   |   |   |   |   |   | not TC-2 |   |
| G-210 | TC-2 | 5334 | 2.9708 | 2.3813 | 0.6479 | 1.9124 | 5.3521 | 14.6479 | PASS | 5334 |

**Sheet: Selection**

| Wheel, gearmotor and tether combinations |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every quoted wheel with every quoted gearmotor, each given its own best-case wheelbase and track. Lightest combination that meets everything is used |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Net traction per wheel and tank, independent of weight: coefficient x (pulls - push-off), N |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tank | Shell ht. (m) | MW-080-40 LC1 | MW-100-40 LC1 | MW-100-50 LC1 | MW-125-50 LC1 | MW-080-40 LC3 | MW-100-40 LC3 | MW-100-50 LC3 | MW-125-50 LC3 | Gap (mm) | Plate factor |   |   |   |   |
| TK-101 | 14.6304 | 474.381 | 774.876 | 977.118 | 1252.52 | 375.905 | 616.301 | 778.094 | 998.418 | 0.4064 | 0.9577 |   |   |   |   |
| TK-104 | 14.6304 | 463.86 | 759.621 | 958.181 | 1229.16 | 367.488 | 604.097 | 762.944 | 979.725 | 0.4318 | 0.9519 |   |   |   |   |
| TK-107 | 12.192 | 318.894 | 546.906 | 693.666 | 902.448 | 251.515 | 433.925 | 551.333 | 718.358 | 0.9398 | 0.8915 |   |   |   |   |
| TK-108 | 7.3152 | 1000000000 | 1000000000 | 1000000000 | 1000000000 | 1000000000 | 1000000000 | 1000000000 | 1000000000 | 0 | 0 |   |   |   |   |
| T-12 | 17.0688 | 502.046 | 815.947 | 1028.24 | 1316.11 | 398.037 | 649.157 | 818.988 | 1049.29 | 0.3556 | 0.9811 |   |   |   |   |
| T-15 | 17.0688 | 493.038 | 803.184 | 1012.43 | 1296.78 | 390.83 | 638.947 | 806.346 | 1033.82 | 0.381 | 0.9788 |   |   |   |   |
| T-22 | 14.6304 | 462.117 | 753.496 | 950.084 | 1217.22 | 366.093 | 599.197 | 756.467 | 970.178 | 0.381 | 0.9196 |   |   |   |   |
| T-31A | 7.3152 | 370.637 | 610.584 | 771.261 | 991.024 | 292.91 | 484.867 | 613.409 | 789.219 | 0.4572 | 0.78 |   |   |   |   |
| T-31B | 7.3152 | 1000000000 | 1000000000 | 1000000000 | 1000000000 | 1000000000 | 1000000000 | 1000000000 | 1000000000 | 0 | 0 |   |   |   |   |
| 500-3 | 12.192 | 369.1 | 622.448 | 787.649 | 1018.94 | 291.68 | 494.359 | 626.519 | 811.553 | 0.7366 | 0.9157 |   |   |   |   |
| 500-4 | 12.192 | 382.553 | 641.769 | 811.667 | 1048.46 | 302.442 | 509.815 | 645.733 | 835.167 | 0.6858 | 0.9186 |   |   |   |   |
| W-2 | 7.3152 | 359.756 | 597.983 | 755.993 | 973.92 | 284.205 | 474.786 | 601.195 | 775.536 | 0.5588 | 0.8048 |   |   |   |   |
| B-6 | 9.7536 | 449.452 | 730.112 | 920.367 | 1177.84 | 355.962 | 580.49 | 732.693 | 938.674 | 0.3302 | 0.8688 |   |   |   |   |
| B-7 | 9.7536 | 444.719 | 724.017 | 912.905 | 1169.05 | 352.176 | 575.614 | 726.724 | 931.639 | 0.3556 | 0.8729 |   |   |   |   |
| AS-1 | 12.192 | 1000000000 | 1000000000 | 1000000000 | 1000000000 | 1000000000 | 1000000000 | 1000000000 | 1000000000 | 0 | 0 |   |   |   |   |
| G-210 | 9.7536 | 425.508 | 696.176 | 878.343 | 1126.41 | 336.806 | 553.34 | 699.074 | 897.529 | 0.4064 | 0.8626 |   |   |   |   |
| B. Lightest tether that meets E4 and ampacity, by gearmotor |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gearmotor | E3 load (W) | V, 16 AWG | V, 14 AWG | V, 12 AWG | V, 10 AWG | Lightest OK, row | kg/m | Price (USD/m) |   |   |   |   |   |   |   |
| PG52-71-B | 392.2 | 39.702 | 43.3294 | 45.1879 | 46.2709 | 2 | 0.21 | 21.5 |   |   |   |   |   |   |   |
| PG60-99 | 507.4 | 36.2386 | 41.7252 | 44.288 | 45.7368 | 2 | 0.21 | 21.5 |   |   |   |   |   |   |   |
| PG60-99-B | 507.4 | 36.2386 | 41.7252 | 44.288 | 45.7368 | 2 | 0.21 | 21.5 |   |   |   |   |   |   |   |
| PG60-139-B | 507.4 | 36.2386 | 41.7252 | 44.288 | 45.7368 | 2 | 0.21 | 21.5 |   |   |   |   |   |   |   |
| PG75-100-B | 1006.6 | 0 | 31.5229 | 39.807 | 43.2524 | 4 | 0.41 | 36.4 |   |   |   |   |   |   |   |
| WG63-80 | 680.2 | 26.1522 | 39.0006 | 42.8578 | 44.9103 | 3 | 0.29 | 27.8 |   |   |   |   |   |   |   |
| C. Combinations. Wheelbase as short and track as wide as geometry allows, so a FAIL here cannot be arranged away |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Wheel | Gearmotor | Crawler mass (kg) | Crawler + tether, tallest tank (kg) | Shortest wheel-base (mm) | Widest track (mm) | LC1 ratio | LC3 ratio | LC4 1.25 x T (N·m) | LC5 1.5 x T (N·m) | LC6 2 x T (N·m) | Speed (m/min) | Shell clear. (mm) | Motors fit in line (mm) | Purchase cost (USD) | Adhes. |
| MW-080-40 | PG52-71-B | 17.68 | 22.8006 | 242 | 382.848 | 1.5235 | 1.2016 | 11.1858 | 4.0931 | 4.4735 | 6.5345 | 5.8158 | 30.424 | 7940 | X |
| MW-080-40 | PG60-99 | 18.64 | 23.7606 | 250 | 382.848 | 1.4579 | 1.1498 | 11.5606 | 4.2344 | 4.6618 | 6.0319 | 1.8158 | 43.424 | 7560 | X |
| MW-080-40 | PG60-99-B | 19.56 | 24.6806 | 250 | 382.848 | 1.4001 | 1.1043 | 11.6734 | 4.3698 | 4.8423 | 6.0319 | 1.8158 | 19.424 | 8800 | X |
| MW-080-40 | PG60-139-B | 20.08 | 25.2006 | 250 | 382.848 | 1.3694 | 1.0801 | 11.7371 | 4.4463 | 4.9444 | 4.2726 | 1.8158 | 11.424 | 9040 | X |
| MW-080-40 | PG75-100-B | 23.96 | 32.4944 | 265 | 382.848 | 1.0815 | 0.853 | 13.1134 | 5.5196 | 6.3754 | 6.2832 | -5.6842 | -14.576 | 11307 | X |
| MW-080-40 | WG63-80 | 23.36 | 29.8461 | 280 | 382.848 | 1.1613 | 0.9159 | 13.2706 | 5.1299 | 5.8558 | 4.0212 | -13.1842 | -2.576 | 7309 | X |
| MW-100-40 | PG52-71-B | 19.88 | 25.0006 | 242 | 382.848 | 2.3685 | 1.8792 | 20.2026 | 6.0386 | 6.1314 | 8.1681 | 15.8158 | 30.424 | 8300 | ok |
| MW-100-40 | PG60-99 | 20.84 | 25.9606 | 250 | 382.848 | 2.2757 | 1.8056 | 20.8513 | 6.2151 | 6.3668 | 7.5398 | 11.8158 | 43.424 | 7920 | ok |
| MW-100-40 | PG60-99-B | 21.76 | 26.8806 | 250 | 382.848 | 2.1934 | 1.7402 | 20.9923 | 6.3844 | 6.5925 | 7.5398 | 11.8158 | 19.424 | 9160 | ok |
| MW-100-40 | PG60-139-B | 22.28 | 27.4006 | 250 | 382.848 | 2.1494 | 1.7054 | 21.072 | 6.48 | 6.72 | 5.3407 | 11.8158 | 11.424 | 9400 | ok |
| MW-100-40 | PG75-100-B | 26.16 | 34.6944 | 265 | 382.848 | 1.7284 | 1.3713 | 23.1303 | 7.8216 | 8.5088 | 7.854 | 4.3158 | -14.576 | 11667 | X |
| MW-100-40 | WG63-80 | 25.56 | 32.0461 | 280 | 382.848 | 1.8465 | 1.465 | 23.6647 | 7.3345 | 7.8593 | 5.0265 | -3.1842 | -2.576 | 7669 | X |
| MW-100-50 | PG52-71-B | 21.68 | 26.8006 | 242 | 380 | 2.7907 | 2.2181 | 24.7133 | 6.7296 | 6.5729 | 8.1681 | 15.8901 | 24 | 8800 | ok |
| MW-100-50 | PG60-99 | 22.64 | 27.7606 | 250 | 380 | 2.6888 | 2.1371 | 25.492 | 6.9062 | 6.8083 | 7.5398 | 11.8901 | 37 | 8420 | ok |
| MW-100-50 | PG60-99-B | 23.56 | 28.6806 | 250 | 380 | 2.598 | 2.0649 | 25.633 | 7.0754 | 7.0339 | 7.5398 | 11.8901 | 13 | 9660 | ok |
| MW-100-50 | PG60-139-B | 24.08 | 29.2006 | 250 | 380 | 2.5493 | 2.0262 | 25.7128 | 7.1711 | 7.1615 | 5.3407 | 11.8901 | 5 | 9900 | ok |
| MW-100-50 | PG75-100-B | 27.96 | 36.4944 | 265 | 380 | 2.0763 | 1.6503 | 28.015 | 8.5127 | 8.9503 | 7.854 | 4.3901 | -21 | 12167 | ok |
| MW-100-50 | WG63-80 | 27.36 | 33.8461 | 280 | 380 | 2.2102 | 1.7567 | 28.7932 | 8.0256 | 8.3008 | 5.0265 | -3.1099 | -9 | 8169 | ok |
| MW-125-50 | PG52-71-B | 25.08 | 30.2006 | 242 | 380 | 3.2011 | 2.5481 | 38.3042 | 9.7844 | 9.2584 | 10.2102 | 28.3901 | 24 | 9740 | ok |
| MW-125-50 | PG60-99 | 26.04 | 31.1606 | 250 | 380 | 3.0976 | 2.4658 | 39.4848 | 10.0051 | 9.5527 | 9.4248 | 24.3901 | 37 | 9360 | ok |
| MW-125-50 | PG60-99-B | 26.96 | 32.0806 | 250 | 380 | 3.0046 | 2.3917 | 39.6611 | 10.2167 | 9.8347 | 9.4248 | 24.3901 | 13 | 10600 | ok |
| MW-125-50 | PG60-139-B | 27.48 | 32.6006 | 250 | 380 | 2.9544 | 2.3517 | 39.7607 | 10.3362 | 9.9941 | 6.6759 | 24.3901 | 5 | 10840 | ok |
| MW-125-50 | PG75-100-B | 31.36 | 39.8944 | 265 | 380 | 2.456 | 1.955 | 43.0271 | 12.0132 | 12.2301 | 9.8175 | 16.8901 | -21 | 13107 | ok |
| MW-125-50 | WG63-80 | 30.76 | 37.2461 | 280 | 380 | 2.5992 | 2.069 | 44.3885 | 11.4043 | 11.4183 | 6.2832 | 9.3901 | -9 | 9109 | ok |
| Combinations that pass |   |   |   | 1 |   |   |   |   |   |   |   |   |   |   |   |
| Lightest combination that passes |   |   |   | MW-100-40 + PG60-99-B |   |   |   |   |   |   |   |   |   |   |   |
| Matches the selected parts |   |   |   | PASS |   |   |   |   |   |   |   |   |   |   |   |
| WG63-80 is rejected on enclosure (IP54) and because the vendor does not rate its back-drive resistance. Its two dimensions in the body columns are the housing height and the length along the motor axis. Clearance column uses the worst curvature with the worst crown, which is harder than the … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Vendor Data**

| Vendor data |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Fluxline MW-DS-07 Rev 4; Corvane Q-448210-2; Gallatin 26-00391; Harbormaster HC-19884 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Wheels: catalog pull (N) on flat plate 10 mm or thicker, by gap (mm) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Model | OD (mm) | Width (mm) | Mass (kg) | Hub length (mm) | Max radial load (N) | Price (USD) | Lead (wk) | Pull at gap: |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   | gap (mm) &gt; | 0 | 0.25 | 0.5 | 0.75 | 1 | 1.5 | 2 |
| MW-080-40 | 80 | 40 | 0.95 | 36 | 900 | 395 | 4 |   | 410 | 352 | 303 | 262 | 228 | 174 | 135 |
| MW-100-40 | 100 | 40 | 1.5 | 36 | 1400 | 485 | 4 |   | 640 | 560 | 492 | 434 | 384 | 303 | 243 |
| MW-100-50 | 100 | 50 | 1.95 | 46 | 1800 | 610 | 4 |   | 800 | 702 | 618 | 546 | 484 | 383 | 308 |
| MW-125-50 | 125 | 50 | 2.8 | 46 | 2500 | 845 | 4 |   | 1010 | 893 | 791 | 703 | 627 | 502 | 407 |
| Thin plate factor (applies at any gap) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Plate (mm) | 4.8 | 6.4 | 8 | 10 |   |   |   |   |   |   |   |   |   |   |   |
| Factor | 0.78 | 0.91 | 0.97 | 1 |   |   |   |   |   |   |   |   |   |   |   |
| Wheel limits |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Weld crown factor | 0.6 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Max. crown rated (mm) | 3.2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Max. wheel tilt (deg) | 3 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Max. shell temp. (°C) | 70 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Max. peripheral speed (m/min) | 20 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Min. rim-to-rim gap (mm) | 25 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gearmotors (48 VDC, all values at gearbox output) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part no. | Type | Cont. torque (N·m) | Interm. torque (N·m) | Rated speed (rpm) | Cont. current (A) | Interm. current (A) | Brake hold torque at output (N·m) | Body dia. (mm) | Body length (mm) | Shaft dia. x length (mm) | Mass (kg) | Enclosure | Unit price (USD) | Lead (wk) |   |
| PG52-71-B | Planetary, spring-applied brake | 7 | 18 | 26 | 0.9 | 1.6 | 10 | 52 | 131 | 15 x 40 | 1.18 | IP65 | 965 | 5 |   |
| PG60-99 | Planetary, no brake | 12 | 28 | 24 | 1.3 | 2.2 | 0 | 60 | 118 | 17 x 45 | 1.42 | IP65 | 870 | 4 |   |
| PG60-99-B | Planetary, spring-applied brake | 12 | 28 | 24 | 1.3 | 2.2 | 12 | 60 | 142 | 17 x 45 | 1.65 | IP65 | 1180 | 6 |   |
| PG60-139-B | Planetary, spring-applied brake | 16 | 34 | 17 | 1.3 | 2.2 | 14 | 60 | 150 | 17 x 45 | 1.78 | IP65 | 1240 | 6 |   |
| PG75-100-B | Planetary, spring-applied brake | 24 | 55 | 25 | 2.6 | 4.8 | 25 | 75 | 176 | 20 x 50 | 2.75 | IP65 | 1695 | 9 |   |
| WG63-80 | Worm, right angle, self-locking | 15 | 30 | 16 | 1.9 | 3.1 | 0 | 90 | 164 | 17 x 45 | 2.6 | IP54 | 760 | 3 |   |
| Brake torque 0 = no rated brake. Intermittent rating is 60 s on, 25% duty. Body length is mounting face to rear, brake included. Brake current is included. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Motor drives |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part no. | Axes | Input range (VDC) | Cont. current per axis (A) | Peak current per axis (A) | Brake output | Safe torque off | Size L x W x H (mm) | Mass (kg) | Unit price (USD) | Lead (wk) |   |   |   |   |   |
| CD2-24-5 | 2 | 12-36 | 5 | 10 | Yes | No | 95 x 60 x 25 | 0.15 | 465 | 2 |   |   |   |   |   |
| CD2-48-3 | 2 | 18-60 | 3 | 6 | Yes, 2 ch. | Yes | 100 x 70 x 28 | 0.18 | 640 | 3 |   |   |   |   |   |
| CD1-48-3 | 1 | 18-60 | 3 | 6 | No | Yes | 85 x 55 x 25 | 0.12 | 355 | 2 |   |   |   |   |   |
| CD2-48-10 | 2 | 18-60 | 10 | 20 | Yes, 2 ch. | Yes | 130 x 85 x 40 | 0.46 | 985 | 4 |   |   |   |   |   |
| Enclosure E-210 has mounting provision for two drives up to 100 x 70 x 30 mm each. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Power supplies (ground side) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part no. | Output (VDC) | Rated output (W) | Adjustment | Size (mm) | Mass (kg) | Unit price (USD) | Lead (wk) |   |   |   |   |   |   |   |   |
| GE-480-48 | 48 | 480 | Fixed | 125 x 85 x 130 | 1.1 | 265 | 1 |   |   |   |   |   |   |   |   |
| GE-750-48 | 48 | 750 | Fixed | 125 x 110 x 130 | 1.6 | 410 | 1 |   |   |   |   |   |   |   |   |
| GE-1000-48 | 48 | 1000 | Fixed | 125 x 150 x 130 | 2.3 | 590 | 2 |   |   |   |   |   |   |   |   |
| Tether |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part no. | Power conductors (AWG) | Conductor resistance (ohm/km per conductor) | Ampacity (A) | OD (mm) | Mass (kg/m) | Min. bend radius (mm) | Working load (N) | Price (USD/m) | Lead (wk) |   |   |   |   |   |   |
| HT-16-4E | 16 | 14 | 10 | 10.5 | 0.16 | 84 | 900 | 17.2 | 3 |   |   |   |   |   |   |
| HT-14-4E | 14 | 8.6 | 15 | 11.5 | 0.21 | 92 | 900 | 21.5 | 3 |   |   |   |   |   |   |
| HT-12-4E | 12 | 5.4 | 20 | 13 | 0.29 | 104 | 1100 | 27.8 | 3 |   |   |   |   |   |   |
| HT-10-4E | 10 | 3.4 | 30 | 15 | 0.41 | 120 | 1100 | 36.4 | 3 |   |   |   |   |   |   |
| Stock step (m) | 5 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| TK-48E price | 165 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| TK-48E mass (kg) | 0.15 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Tank Data**

| 2026 shell UT program, Rev 3 (2026-01-06) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Copied from 2026\_Tank\_Shell\_UT\_Program\_R3.xlsx. Change here if a new program revision is issued |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tank ID | Client | Site | Dia. (ft) | Shell ht. (ft) | Bottom course thk. (in) | Thinnest course thk., min. measured (in) | Exterior coating | Ext. DFT min (mil) | Ext. DFT max (mil) | Horiz. seam crown, max (in) | Max shell temp. (°F) | Method | Field window 2026 | Remarks |
| TK-101 | Pryor Creek Terminals | Billings, MT | 120 | 48 | 0.75 | 0.302 | Epoxy/urethane | 10 | 16 | 0.0938 | 90 | TC-2 | Apr 20 - Apr 24 |   |
| TK-104 | Pryor Creek Terminals | Billings, MT | 100 | 48 | 0.625 | 0.296 | Epoxy/urethane | 11 | 17 | 0.0938 | 90 | TC-2 | Apr 27 - May 1 | Floating roof; wind girder at 45 ft, crawler stops below girder |
| TK-107 | Pryor Creek Terminals | Billings, MT | 45 | 40 | 0.312 | 0.243 | Alkyd, overcoated x3 | 24 | 37 | 0.125 | 90 | TC-2 | May 4 - May 6 | Heavy recoat build-up N and W sides |
| TK-108 | Pryor Creek Terminals | Billings, MT | 30 | 24 | 0.25 | 0.215 | Unknown | 15 | 40 |   | 90 | Manual | May 7 | Riveted shell. Scaffold UT |
| T-12 | Clarks Fork Refining | Laurel, MT | 140 | 56 | 1 | 0.344 | Epoxy/urethane | 9 | 14 | 0.0938 | 150 | TC-2 | May 18 - May 22 | Tallest shell on the program |
| T-15 | Clarks Fork Refining | Laurel, MT | 140 | 56 | 1 | 0.338 | Epoxy/urethane | 9 | 15 | 0.0938 | 150 | TC-2 | May 25 - May 29 |   |
| T-22 | Clarks Fork Refining | Laurel, MT | 80 | 48 | 0.5 | 0.262 | Epoxy/urethane | 10 | 15 | 0.0625 | 90 | TC-2 | Jun 1 - Jun 3 |   |
| T-31A | Clarks Fork Refining | Laurel, MT | 24 | 24 | 0.25 | 0.189 | Epoxy | 12 | 18 | 0.0625 | 120 | TC-2 | Jun 4 |   |
| T-31B | Clarks Fork Refining | Laurel, MT | 24 | 24 | 0.25 | 0.187 | None (304L) | 0 | 0 | 0.0625 | 120 | Manual | Jun 5 | Stainless shell |
| 500-3 | Makoshika Pipeline | Glendive, MT | 110 | 40 | 0.625 | 0.258 | Alkyd, overcoated | 18 | 29 | 0.125 | 80 | TC-2 | Jun 15 - Jun 18 | TC-1 lost traction here 10/2025, N side, wet |
| 500-4 | Makoshika Pipeline | Glendive, MT | 110 | 40 | 0.625 | 0.261 | Alkyd, overcoated | 18 | 27 | 0.125 | 80 | TC-2 | Jun 22 - Jun 25 |   |
| W-2 | Makoshika Pipeline | Glendive, MT | 30 | 24 | 0.25 | 0.201 | Epoxy | 14 | 22 | 0.0938 | 70 | TC-2 | Jun 26 |   |
| B-6 | Judith Gap Co-op Fuels | Lewistown, MT | 40 | 32 | 0.25 | 0.232 | Alkyd | 8 | 13 | 0.0938 | 80 | TC-2 | Jul 6 - Jul 7 |   |
| B-7 | Judith Gap Co-op Fuels | Lewistown, MT | 40 | 32 | 0.25 | 0.234 | Alkyd | 8 | 14 | 0.0938 | 80 | TC-2 | Jul 8 - Jul 9 |   |
| AS-1 | Hi-Line Paving Supply | Havre, MT | 50 | 40 | 0.312 | 0.247 | Insulated/jacketed |   |   |   | 325 | Manual | Jul 20 - Jul 22 | UT at insulation ports only |
| G-210 | Hi-Line Paving Supply | Havre, MT | 35 | 32 | 0.25 | 0.229 | Epoxy/urethane | 10 | 16 | 0.0938 | 80 | TC-2 | Jul 23 - Jul 24 |   |
| Thinnest course is the top course on every tank except TK-108. Method TC-2 = crawler scan, full shell height. Manual = crawler not used; those tanks are listed but not assessed. Blank = no data in the program. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

## TC2-1000\_RevA\_General\_Arrangement.dxf

[Open the file](output/TC2-1000_RevA_General_Arrangement.dxf) · CAD drawing (DXF), 173 KB

```
Drawing with 556 objects on the layers 0, Defpoints, BORDER, TITLE, VISIBLE, HIDDEN, CENTER, DIM, TEXT
Text in the drawing:
4
4
3
3
2
2
1
1
A
A
B
B
APPROVED

DATE

SAFETY

DATE

CHECKED

DATE

DRAWN

DATE

UNLESS NOTED: DIMENSIONS IN mm
LINEAR ±0.5   ANGULAR ±0.5°
BEARTOOTH INDUSTRIAL INSPECTION, INC.
ROBOTICS GROUP  -  BILLINGS, MONTANA
TITLE
TC-2 TANK SHELL CRAWLER
GENERAL ARRANGEMENT
SIZE
B
DWG NO.
TC2-1000
REV
A
SCALE
1:4
MASS
21.8 kg
SHEET
1 OF 1
REV
DESCRIPTION
DATE
BY
FWD
PLAN VIEW
SIDE VIEW
VIEW FROM AFT
BRAKE + MOTOR
60 DIA.
14.1 LEAST CLEARANCE, T-31A (24 ft DIA., 1/16 CROWN).
8 REQUIRED
SIDE PLATE 5, 5 GAP TO WHEEL
M6 AXIAL SCREW, SHAFT END
3 INSIDE HUB
WHEEL CONTACT PLANE
SECTION AT AXLE, SCALE 1:2
PORT AND STARBOARD, FWD AND AFT THE SAME
1
2
3
6
8
4
5
7
10
PARTS LIST
ITEM
QTY
PART NO.
DESCRIPTION
TOTAL kg
SOURCE
1
1
TBD
FRAME, DECK, HANDLES, LUG, WIRING
3.00
MAKE
2
4
MW-100-40-B17
MAGNETIC WHEEL, 17 mm BORE
6.00
FLUXLINE
3
4
PG60-99-B
GEARMOTOR, 48 VDC, WITH BRAKE
6.60
CORVANE
4
2
CD2-48-3
SERVO DRIVE, 2 AXES, INSIDE ITEM 6
0.36
CORVANE
5
1
SH-210
UT SCAN HEAD, SH210-ICD-01 REV C
3.20
EXISTING
6
1
E-210
ELECTRONICS ENCLOSURE
2.60
EXISTING
7
30 m
HT-14-4E
TETHER, 14 AWG + CAT 5e, 11.5 OD
-
HARBORMASTER
8
1
TK-48E
CONNECTOR AND STRAIN RELIEF KIT
IN 1
HARBORMASTER
9
1
GE-750-48
48 VDC SUPPLY, GROUND, NOT SHOWN
-
GALLATIN
10
A/R
-
COUPLANT LINE, STRAPPED TO TETHER
-
EXISTING



CRAWLER, WITHOUT TETHER
21.76

NOTES:
1. HEIGHTS ARE FROM THE WHEEL CONTACT PLANE ON A FLAT SHELL.
2. WHEELBASE, TRACK, HEAD, E-210, TETHER AND LUG POSITIONS ARE FIXED.
    FRAME OUTLINE AND PLATE THICKNESS (5 SIDES, 4 DECK) ARE FOR DETAIL.
3. SH-210 BOLTS TO DECK UNDERSIDE ON BOTH CENTERLINES. KEEP THE
    190 x 220 ZONE BELOW THE DECK CLEAR. E-210 SCREWS FLUSH THERE.
4. NO FRAME PART LOWER THAN 20 ABOVE THE CONTACT PLANE.
5. FRAME NON-MAGNETIC. WHEEL PLANES SQUARE TO DECK WITHIN 0.15°.
    TILT IS 2.79° ON THE 24 ft TANK, 3.0° ALLOWED.
6. ITEM 1 ALLOWANCE 3.00 kg, CG 75 ABOVE SHELL. CRAWLER 22.7 kg MAX.
    CALCULATED CRAWLER CG: 1 AFT OF MID-WHEELBASE, 66 ABOVE SHELL.
7. E-210 ON FOUR 15 HIGH M5 STANDOFFS, CONNECTORS AFT. HEAD
    CABLES RISE THROUGH THE 60 x 40 DECK OPENING AND RUN AFT UNDER
    E-210. MAX. 4 HIGH HEAD SCREWS UNDER E-210.
8. TETHER BEND RADIUS 92 MIN AT THE STRAIN RELIEF. ITEM 8 OUTLINE IS
    SPACE RESERVED. CONFIRM AGAINST THE KIT.
9. LUG HOLE 168 FWD, 122 ABOVE CONTACT PLANE. HOLE SIZE AND
    THICKNESS ON HOLD UNTIL SAFETY CONFIRMS THE REEL ARREST FORCE.
10. OPENING 20 x 16 AFT OF THE HEAD PORT TAKES THE COUPLANT LINE
    THROUGH THE DECK, CENTERED 108 AFT, 40 TO STARBOARD.
11. HIDDEN LINES: GEARMOTORS, SH-210. PHANTOM LINES: HEAD CLEARANCE
    ZONE, PLUG SPACE.
12. HANDLES 16 DIA., 120 CLEAR GRIP, 75 MIN FROM GRIP TO WHEEL RIMS.
A
INITIAL ISSUE FOR DESIGN REVIEW
```

## TC2-1000\_RevA\_General\_Arrangement.pdf

[Open the file](output/TC2-1000_RevA_General_Arrangement.pdf) · PDF, 401 KB

1 drawn or scanned page (401 KB).
