# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CSU-7\_install\_workbook\_WO-26-1187.xlsx

[Open the file](output/CSU-7_install_workbook_WO-26-1187.xlsx) · Excel workbook, 59 KB

**Sheet: Start here**

| CSU-7 install workbook, WO-26-1187 |   |   |   |
|---|---|---|---|
| Goes with the shop drawings WO-26-1187 sheets 1 to 4 and the memo of 10/08/2026. Hole, cable and circuit numbers match. |   |   |   |
| Result | Value | Check | Where it comes from |
| Tallest antenna on the roof, tip above grade, in. | 145.3 | OK | Antennas. Limit 146: 12 ft 6 in. door less 4 in. |
| Closest two antennas, in. | 30.8869 | OK | Spacing. Minimum 30 |
| VHF-1 to VHF-2 isolation, dB | 30.1245 | OK | Spacing. Minimum 28. As sold it was 12 |
| VHF-1 to MARINE isolation, dB | 29.502 | OK | Spacing. Minimum 28 |
| AIR to VHF-1 isolation, dB | 19.0631 | OK | Spacing. Minimum 18 |
| Highest coax loss below 900 MHz, dB | 1.302 | OK | Coax cut list. Limit 1.5 |
| SAT cable loss with connectors, dB | 2.072 | OK | Coax cut list. Limit 3.0 |
| Worst load on new feeder F-2, A | 44.7 | OK | 12V loads. 60 A breaker |
| Worst load on existing feeder F-1, A | 24.1 | OK | 12V loads. 60 A breaker. As sold it reached 85 A |
| Largest 12 V drop, any circuit, V | 0.3759 | OK | 12V circuits. Limit 0.5, with 0.10 kept back for breaker, fuse, relay and crimps |
| Hours to half charge, batteries in the truck, working job | 2.7004 | SHORT | Battery time. Customer wants 6. Not in our quote to fix |
| What I assumed |   |   |   |
| 1. Spacing between antennas is measured hole center to hole center, flat on the roof. |   |   |   |
| 2. Voltage drop uses the wire lengths on SB-2291-06 and the copper table. Breaker, fuse, relay and crimp drop is taken as 0.10 V in total. |   |   |   |
| 3. Talk time for the battery sum: busy positions talk 10% and hear traffic 30% of the time. Batteries hold 90% of new. Both can be changed on the Battery time tab. |   |   |   |
| 4. SX-1 sky view is taken from the top of the puck (2.2 in.). The maker does not say where to measure from. |   |   |   |
| 5. Dome lead diameter is taken as 0.20 in. for raceway fill. The catalog does not give it. |   |   |   |
| 6. Monday 10/12 is counted as a holiday for delivery dates. |   |   |   |
| 7. No prices are shown, as asked. |   |   |   |
| Colors |   |   |   |
| Blue figures | typed in. Everything else is calculated. |   |   |

**Sheet: Antennas**

| Antenna schedule |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| X is inches aft from the front edge of the roof panel. Y is inches from centerline, + curb side, - street side. Hole, cable and antenna numbers are the work order line numbers and match the drawings. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | System | Radio | Pos. | Antenna sold | Antenna to fit | Hole | X, in. | Y, in. | Hole dia., in. | Hole status | Mount | Panel | Needs metal under it? | Gain, dB (sold) | Gain, dB (fitted) |
| A1 | VHF-1 | VM-50V | P1 | GX-150-3 | QW-VHF | H1 | 36 | 12 | 3/4 | Existing EX-2, reuse | NMO-B | .090 aluminum | Yes | 3 | 0 |
| A2 | LOW | VM-110L | P1 | LB-46 | LB-46 | H2 | FB-1 | FB-1 | 3/4 | Existing punched, FB-1 | NMO-B | 1/8 steel bracket | No (body) | 0 | 0 |
| A3 | VHF-2 | VM-50V | P2 | GX-150-3 | QW-VHF | H3 | 228 | -22 | 3/4 | New | NMO-17 | .090 aluminum | Yes | 3 | 0 |
| A4 | MARINE | M25-F | P2 | MR-156-3 | QW-VHF | H4 | 222 | 9 | 3/4 | New | NMO-B | .090 aluminum | Yes | 2 | 0 |
| A5 | UHF | VM-45U | P3 | GX-450-5 | NG-450 | H5 | 91 | 31 | 3/4 | New | NMO-TK | 9/16 FRP/foam | No | 5 | 2 |
| A6 | AIR | GA-16 | P3 | AV-122H | QW-UNI | H6 | 65 | -34 | 3/4 | New | NMO-17 | .090 aluminum | Yes | 2 | 0 |
| A7 | STATE 800 | TX-835 | P4 | GX-800-3 | NG-800 | H7 | 108 | -31 | 3/4 | New | NMO-TK | 9/16 FRP/foam | No | 3 | 2 |
| A8 | BROADBAND | R5 | Rack | DM-5 | DM-5 | H8 | 124 | 31 | 1 | New | own stud | 9/16 FRP/foam | No | - | - |
| A9 | SAT | SatBox 200 | Rack | SX-1 | SX-1 | H9 | 38 | -19 | 1 | New | own stud | .090 aluminum | No | - | - |
| A10 | TIME | NT-1 | Rack | GT-A | GT-A | H10 | 60 | 32 | 3/4 | New | own stud | .090 aluminum | No | - | - |
| CAP | EX-1 | - | - | VHF-2 (per WO) | none | EX-1 | 36 | -12 | 3/4 | Existing, cap it | NMO-CAP | .090 aluminum | - | - | - |
| Why the tall antennas cannot stay |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Antenna sold | System |   | Height, in. | Limit, in. | Over by, in. |   |   |   |   |   |   |   |   |   |
|   | GX-150-3 | VHF-1, VHF-2 |   | 50.5 | 24.5 | 26 |   |   |   |   |   |   |   |   |   |
|   | LB-46 on roof | LOW |   | 49 | 24.5 | 24.5 |   |   |   |   |   |   |   |   |   |
|   | AV-122H | AIR |   | 45 | 24.5 | 20.5 |   |   |   |   |   |   |   |   |   |
|   | MR-156-3 | MARINE |   | 38.8 | 24.5 | 14.3 |   |   |   |   |   |   |   |   |   |
|   | GX-450-5 | UHF |   | 35 | 24.5 | 10.5 |   |   |   |   |   |   |   |   |   |
|   | GX-800-3 | STATE 800 |   | 14.4 | 24.5 | 0 |   |   |   |   |   |   |   |   |   |
|   | Holes: WO sold EX-1, EX-2 and 7 new. This package uses EX-2, FB-1 and 8 new (H3 to H10), and caps EX-1. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Overall heights include the 0.9 in. base and mount. No spring bases: they add 2.6 in. and would put AIR over the limit. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Coax cut list**

| Coax cut list |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Route is hole to raceway, raceway to rack drop at X 146. Cut length = route + 12 in. at the mount + 72 in. to the radio, rounded up to the next foot (Std 06 para 4.1). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cable | System | Cable type | Route | Cross, in. | Raceway run, in. | XC-1 and RW-S, in. | Cowl to RW-C, in. | Route, in. | With allowances, in. | Cut or supplied, ft | Loss, dB per 100 ft | Loss, dB | Limit, dB | Check | Antenna end |
| C1 | VHF-1 | RG-58 | Across at X 36 to RW-S, aft to X 146 | 50 | 110 | 0 | 0 | 160 | 244 | 21 | 6.2 | 1.302 | 1.5 | OK | crimp to NMO-B |
| C2 | LOW | RG-58 | FB-1, A-post, RW-C to X 129, XC-1, RW-S to X 146 | 0 | 109 | 93 | 74 | 276 | 360 | 30 | 3.2 | 0.96 | 1.5 | OK | crimp to NMO-B |
| C3 | VHF-2 | RG-58 (NMO-17) | Across at X 228 to RW-S, forward to X 146 | 16 | 82 | 0 | 0 | 98 | 182 | 17 | 6.2 | 1.054 | 1.5 | OK | factory, NMO-17 |
| C4 | MARINE | RG-58 | Across at X 222 to RW-S, forward to X 146 | 47 | 76 | 0 | 0 | 123 | 207 | 18 | 6.2 | 1.116 | 1.5 | OK | crimp to NMO-B |
| C5 | UHF | PF-240 | To RW-C, aft to X 129, XC-1, RW-S to X 146 | 7 | 38 | 93 | 0 | 138 | 222 | 19 | 5.3 | 1.007 | 1.5 | OK | crimp to NMO-TK |
| C6 | AIR | RG-58 (NMO-17) | To RW-S at X 65, aft to X 146 | 4 | 81 | 0 | 0 | 85 | 169 | 17 | 5.4 | 0.918 | 1.5 | OK | factory, NMO-17 |
| C7 | STATE 800 | PF-240 | To RW-S at X 108, aft to X 146 | 7 | 38 | 0 | 0 | 45 | 129 | 11 | 7.2 | 0.792 | 1.5 | OK | crimp to NMO-TK |
| C8 | BROADBAND | factory leads | To RW-C, aft to X 129, XC-1, RW-S to X 146 | 7 | 5 | 93 | 0 | 105 | 189 | 16.5 | - | - | - | OK reaches | factory |
| C9 | SAT | PF-240 | Across at X 38 to RW-S, aft to X 146 | 19 | 108 | 0 | 0 | 127 | 211 | 18 | 10.4 | 2.072 | 3 | OK | CN-TN24 TNC |
| C10 | TIME | factory leads | To RW-C, aft to X 129, XC-1, RW-S to X 146 | 6 | 69 | 93 | 0 | 168 | 252 | 25 | - | - | - | OK reaches | factory |
| Cable to cut from the reels, ft |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | RG-58 | C1, C2, C4 |   |   |   |   |   |   |   | 69 |   |   |   |   |   |
|   | PF-240 | C5, C7, C9 |   |   |   |   |   |   |   | 48 |   |   |   |   |   |
| SAT loss includes 0.2 dB for the connector pair. No splices or barrels (Std 06 para 4.3). The roof-to-liner space is 1-1/2 in. deep: keep cable flat in it, with bends in the horizontal plane, not under 2 in. radius for RG-58 or 3/4 in. for PF-240. Label both ends with system name and cable number. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Raceway fill at the fullest point, RW-S just forward of the rack drop |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Found | SB-2291-04 note 6 |   |   |   |   |   |   |   | 0.15 |   |   |   |   |   |
|   | Added | 6 RG-58/RG-174 sized leads, 3 PF-240, 7 dome leads taken as 0.20 in. dia. (my figure), in 3 x 2 raceway |   |   |   |   |   |   |   | 0.0855 |   |   |   |   |   |
|   | Total | Counts every cable as if all ran in RW-S forward of the drop |   |   |   |   |   |   |   | 0.2355 |   |   |   |   |   |

… (more columns in the original file)

**Sheet: 12V circuits**

| 12 V circuit schedule |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ten circuits as sold, plus one 3 A control circuit for the P2 key switch. One radio or unit to a fuse. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Circuit | Load | Fed from | Fuse, A | Fuse type | Standby, A | Worst case, A | Wire, AWG | One way, ft | Wire and cut length, each of red and black | Feeder drop, V | Branch drop, V | Total drop, V | Margin to 0.5 V | Check | Remark |
| W1 | VHF-1 | DB-2 pos 1 | 20 | ATC | 0.5 | 11 | 10 | 6 | 10 AWG, 7 ft | 0.2236 | 0.1383 | 0.3619 | 0.1381 | OK | Keep 6 in. of the supplied 12 AWG cable on the radio plug and splice to 10 AWG. |
| W2 | LOW | Battery direct | 40 | ANL | 0.5 | 26 | 6 | 18 | 6 AWG, 19 ft | 0 | 0.3759 | 0.3759 | 0.1241 | OK | Not from DB-1: needs 40 A and the block allows 30 A. The KL-8 cable (8 AWG) drops 0.59 V on this run, so use 6 AWG and keep 6 in. of KL-8 on the radio plug. ANL-H within 18 in. of the battery. Black to battery negative. |
| W3 | VHF-2 | DB-2 pos 2, K1 | 20 | ATC | 0.5 | 11 | 10 | 6 | 10 AWG, 7 ft | 0.2236 | 0.1383 | 0.3619 | 0.1381 | OK | Through relay K1, on only with the key at VHF. Keep 6 in. of the supplied cable on the plug. |
| W4 | MARINE | DB-2 pos 3, K2 | 10 | ATC | 0.4 | 5.5 | 14 | 6 | 14 AWG, 7 ft | 0.1961 | 0.1666 | 0.3627 | 0.1373 | OK | Through relay K2, on only with the key at MARINE. |
| W5 | UHF | DB-2 pos 4 | 20 | ATC | 0.5 | 11 | 10 | 6 | 10 AWG, 7 ft | 0.2236 | 0.1383 | 0.3619 | 0.1381 | OK | Keep 6 in. of the supplied 12 AWG cable on the radio plug. |
| W6 | AIR | DB-2 pos 5 | 10 | ATC | 0.5 | 5 | 14 | 6 | 14 AWG, 7 ft | 0.1976 | 0.1515 | 0.3491 | 0.1509 | OK |   |
| W7 | STATE 800 | DB-2 pos 6 | 20 | ATC | 0.7 | 10.5 | 10 | 6 | 10 AWG, 7 ft | 0.2236 | 0.132 | 0.3556 | 0.1444 | OK | No supplied cable is listed on the data sheet. Use the plug in the carton. |
| W8 | BROADBAND | DB-1 cct 7 | 5 | ATC | 1.1 | 2 | 14 | 6 | 14 AWG, 7 ft | 0.1916 | 0.0606 | 0.2522 | 0.2478 | OK | On the spare positions of DB-1, as sold. |
| W9 | SAT | DB-1 cct 8 | 5 | ATC | 1.2 | 3 | 14 | 6 | 14 AWG, 7 ft | 0.1916 | 0.0909 | 0.2825 | 0.2175 | OK | On the spare positions of DB-1, as sold. |
| W10 | TIME | DB-1 cct 9 | 3 | ATC | 0.4 | 0.4 | 14 | 6 | 14 AWG, 7 ft | 0.1916 | 0.0121 | 0.2038 | 0.2962 | OK | On the spare positions of DB-1, as sold. |
| W11 | P2 key switch control | DB-2 pos 7 | 3 | ATC | 0 | 0.2 | 14 | - | 14 AWG, 25 ft, 3 conductors | - | - | - | - | - | Key switch picks relay K1 or K2, so VHF-2 and MARINE can never both be on. P2 position is not on the body drawings: 25 ft is my allowance, cut to suit. |
| Feeders |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Feeder | Serves | From and to | Breaker, A | Type |   | Worst case, A | Wire, AWG | One way, ft | Wire and cut length |   |   |   |   | Check | Remark |
| F-1 | DB-1 | CB-1 to DB-1 | 60 | existing |   | 24.1 | 4 | 16 | existing |   |   |   |   | OK | Leave as is. Carries what it carries today plus router, satellite and time server. |
| F-2 | DB-2 (new FB-12) | CB-2 to DB-2 | 60 | CB-60, new |   | 44.7 | 2 | 16 | 2 AWG, 18 ft red, 18 ft black |   |   |   |   | OK | New, along the F-1 route. CB-2 within 18 in. of the battery. Black F-2N runs NB-1 to battery negative. |
| Drop is copper only, at the wire lengths on SB-2291-06 (16, 18 and 6 ft one way). Breaker, fuse, relay and crimp drops are not in the folder; I allow 0.10 V for them together, and every circuit still passes. Cut lengths are 1 to 2 ft longer for trimming. All radio and unit negatives go to NB-1 … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| F-2 and LOW connect at the battery, so the 11.8 V cutoff at CB-1 does not switch them. When the workstations drop out, the radios stay on and keep drawing. The crew must switch them off. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Why 10 AWG and not the supplied 12 AWG radio cables: 6 ft of 12 AWG brings the VHF and UHF radios to about 0.43 V before any breaker, fuse or relay. With the 0.10 V allowance that is over 0.5 V. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Pull and order**

| Pull and order list |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Order cut-off is close of business Friday 10/09/2026. Parts must be here Friday 10/23 for a Monday 10/26 start. |   |   |   |   |   |   |   |   |   |   |   |
| ORDER FRIDAY 10/09 |   |   |   |   |   |   |   |   |   |   |   |
| Part | Description | Bin | On hand | Held for others | Free | Needed | Short | Order | Lead, bus. days | Here by | Remark |
| NMO-TK | NMO mount, thick panel, less cable | A3 | 1 | 0 | 1 | 2 | 1 | 1 | 5 | 2026-10-19 | H5 and H7. Standard mounts only grip up to 1/8 in. and the middle of the roof is 9/16 in. |
| W06-BK | Wire 6 AWG black, per ft | R3 | 11 | 0 | 11 | 19 | 8 | 20 | 3 | 2026-10-15 | LOW negative. Must be ONE continuous 20 ft length. The 11 ft on the reel cannot be spliced into it. |
| QW-UNI | Antenna, quarter wave field cut 108-512 | A1 | 1 | 0 | 1 | 1 | 0 | 1 | 6 | 2026-10-20 | SPARE. Only one on the shelf and it is cut on the truck. One bad cut stops the AIR radio. |
| QW-VHF | Antenna, VHF quarter wave field cut | A1 | 4 | 1 | 3 | 3 | 0 | 1 | 3 | 2026-10-15 | SPARE. Three free, three used, all cut on the truck. |
| PF-240 | PF-240 coax, per ft | R1 | 61 | 0 | 61 | 48 | 0 | 25 | 4 | 2026-10-16 | SPARE. 13 ft would be left over, too short to redo C5 or C9 if one is damaged. |
| Not in stock file | Key switch, two-position maintained (ON-ON), SPDT, key removable, 12 V DC, 3 A or more | - | 0 | 0 | 0 | 1 | 1 | 1 | ask | ask | P2 key switch was sold (WO task 60) but no part was ever listed. |
| Not in stock file | Relay, 12 V coil, normally open, 30/40 A, sealed, with socket and 10 AWG terminals | - | 0 | 0 | 0 | 2 | 2 | 2 | ask | ask | K1 and K2. Lets a small key switch at P2 control both radios without running radio power to the seat. |
| If key switch or relays cannot be here by 10/23, tell the lead installer Friday. Arrival dates skip Monday 10/12 as a holiday. |   |   |   |   |   |   |   |   |   |   |   |
| PULL FROM STOCK |   |   |   |   |   |   |   |   |   |   |   |
| Part | Description | Bin | On hand | Held for others | Free | Needed | Short | Order | Lead, bus. days | Here by | Remark |
| QW-VHF | Antenna, VHF quarter wave field cut | A1 | 4 | 1 | 3 | 3 | 0 | 0 | - | - | A1 VHF-1, A3 VHF-2, A4 MARINE. Cut to the Antennas tab. |
| QW-UNI | Antenna, quarter wave field cut 108-512 | A1 | 1 | 0 | 1 | 1 | 0 | 0 | - | - | A6 AIR |
| LB-46 | Antenna, low band 46 MHz base loaded | A2 | 1 | 0 | 1 | 1 | 0 | 0 | - | - | A2 LOW, as sold, on FB-1 |
| NG-450 | Antenna, UHF half wave, no ground plane | A1 | 1 | 0 | 1 | 1 | 0 | 0 | - | - | A5 UHF. 12-day lead, so no second chance. Handle with care. |
| NG-800 | Antenna, 700/800 half wave, no ground plane | A1 | 2 | 0 | 2 | 1 | 0 | 0 | - | - | A7 STATE 800 |
| DM-5 | Dome, 4 cell 2 WiFi 1 GNSS, 16.5 ft leads | A4 | 1 | 0 | 1 | 1 | 0 | 0 | - | - | A8, as sold |
| SX-1 | Antenna, L-band satellite puck | A4 | 1 | 0 | 1 | 1 | 0 | 0 | - | - | A9, as sold |
| GT-A | GNSS active puck, 25 ft lead | A4 | 1 | 0 | 1 | 1 | 0 | 0 | - | - | A10, as sold |
| NMO-17 | NMO mount, 17 ft RG-58 fitted | A3 | 14 | 4 | 10 | 2 | 0 | 0 | - | - | A3, A6. Seven were sold, only these two leads reach uncut. |
| NMO-B | NMO mount, less cable | A3 | 6 | 2 | 4 | 3 | 0 | 0 | - | - | A1, A2, A4 |
| NMO-TK | NMO mount, thick panel, less cable | A3 | 1 | 0 | 1 | 1 | 0 | 0 | - | - | One of two. The other is on order, above. |
| NMO-CAP | NMO blanking cap, stainless | A3 | 9 | 0 | 9 | 1 | 0 | 0 | - | - | EX-1 |
| GSK-NMO | Gasket, NMO mount, spare | A3 | 20 | 0 | 20 | 7 | 0 | 0 | - | - | One for each NMO mount |
| BUTYL | Butyl tape roll | C3 | 6 | 1 | 5 | 2 | 0 | 0 | - | - | Roof sealing |
| RG58-BLK | RG-58A/U coax, per ft | R1 | 410 | 60 | 350 | 69 | 0 | 0 | - | - | C1 21 ft, C2 30 ft, C4 18 ft |
| PF-240 | PF-240 coax, per ft | R1 | 61 | 0 | 61 | 48 | 0 | 0 | - | - | C5 19 ft, C7 11 ft, C9 18 ft |
| CN-MU58 | Mini-UHF male crimp, RG-58 | B1 | 22 | 4 | 18 | 2 | 0 | 0 | - | - | C1, C3 |
| CN-MU24 | Mini-UHF male crimp, PF-240 | B1 | 3 | 0 | 3 | 2 | 0 | 0 | - | - | C5, C7 |
| CN-PL58 | PL-259 crimp, RG-58 | B1 | 12 | 2 | 10 | 2 | 0 | 0 | - | - | C2, C4 |
| CN-BN58 | BNC male crimp, RG-58 | B1 | 15 | 0 | 15 | 1 | 0 | 0 | - | - | C6 |
| CN-TN24 | TNC male crimp, PF-240 | B1 | 5 | 0 | 5 | 2 | 0 | 0 | - | - | C9, both ends |
| FB-12 | Fuse block, 12 position ATC | C2 | 1 | 0 | 1 | 1 | 0 | 0 | - | - | DB-2. FB-6 is back-ordered to late October. FB-12 fits the 6 x 10 space. |
| CB-60 | Breaker, surface, 60 A | C1 | 4 | 1 | 3 | 1 | 0 | 0 | - | - | CB-2 |
| ANL-H | ANL holder with cover | C1 | 2 | 1 | 1 | 1 | 0 | 0 | - | - | LOW |
| ANL-40 | ANL fuse 40 A | C1 | 6 | 0 | 6 | 1 | 0 | 0 | - | - | LOW |
| ATC-20 | ATC fuse 20 A, bag of 10 | C2 | 3 | 0 | 3 | 1 | 0 | 0 | - | - | Bag. VHF-1, VHF-2, UHF, STATE 800 |
| ATC-10 | ATC fuse 10 A, bag of 10 | C2 | 5 | 0 | 5 | 1 | 0 | 0 | - | - | Bag. MARINE, AIR |
| ATC-5 | ATC fuse 5 A, bag of 10 | C2 | 6 | 0 | 6 | 1 | 0 | 0 | - | - | Bag. BROADBAND, SAT |
| ATC-3 | ATC fuse 3 A, bag of 10 | C2 | 4 | 0 | 4 | 1 | 0 | 0 | - | - | Bag. TIME, P2 control |
| W02-RD | Wire 2 AWG red, per ft | R4 | 30 | 0 | 30 | 18 | 0 | 0 | - | - | F-2. Includes battery to CB-2. One length. |
| W02-BK | Wire 2 AWG black, per ft | R4 | 30 | 0 | 30 | 18 | 0 | 0 | - | - | F-2N. One length. |
| W06-RD | Wire 6 AWG red, per ft | R3 | 26 | 0 | 26 | 19 | 0 | 0 | - | - | LOW positive. One length. Includes battery to ANL-H. |
| W10-RD | Wire 10 AWG red, per ft | R3 | 85 | 20 | 65 | 28 | 0 | 0 | - | - | VHF-1, VHF-2, UHF, STATE 800, 7 ft each |
| W10-BK | Wire 10 AWG black, per ft | R3 | 90 | 20 | 70 | 28 | 0 | 0 | - | - | Same |
| W14-RD | Wire 14 AWG red, per ft | R3 | 240 | 0 | 240 | 110 | 0 | 0 | - | - | MARINE, AIR, router, SAT, TIME 7 ft each, plus P2 control 3 x 25 ft |
| W14-BK | Wire 14 AWG black, per ft | R3 | 225 | 0 | 225 | 37 | 0 | 0 | - | - | Same five units, plus 2 ft for relay coils |
| LG-KIT | Lug and heat-shrink assortment | C3 | 1 | 0 | 1 | 1 | 0 | 0 | - | - | Contents are not listed. Check Friday for six 2 AWG lugs, four 6 AWG lugs, two 6-to-8 and eight 10-to-12 AWG butt splices. If short, add to the order. |
| VM-50V | Halden VHF mobile 50 W | Cage | 2 | 0 | 2 | 2 | 0 | 0 | - | - | Held for this job |
| VM-45U | Halden UHF mobile 45 W | Cage | 1 | 0 | 1 | 1 | 0 | 0 | - | - | Held for this job |
| VM-110L | Halden low band mobile 110 W, KL-8 kit | Cage | 1 | 0 | 1 | 1 | 0 | 0 | - | - | Held for this job. Use only the plug end of the KL-8 kit. |
| M25-F | SeaReach marine fixed mount | Cage | 1 | 0 | 1 | 1 | 0 | 0 | - | - | Held for this job |
| GA-16 | Norvane airband ground set | Cage | 1 | 0 | 1 | 1 | 0 | 0 | - | - | Held for this job |
| TX-835 | Arcadia 700/800 trunked mobile | Cage | 1 | 0 | 1 | 1 | 0 | 0 | - | - | Held for this job |
| R5 | Pathlink vehicle router | Cage | 1 | 0 | 1 | 1 | 0 | 0 | - | - | Held for this job |
| SATBOX200 | Orbita satellite terminal | Cage | 1 | 0 | 1 | 1 | 0 | 0 | - | - | Held for this job |
| NT-1 | TickStone time server | Cage | 1 | 0 | 1 | 1 | 0 | 0 | - | - | Held for this job |

… (8 more rows in the original file)

**Sheet: Spacing**

| Spacing and clearance checks |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Center to center, in inches, calculated from the X and Y on the Antennas tab. |   |   |   |   |   |   |   |   |   |   |   |   |
|   | VHF-1 | VHF-2 | MARINE | UHF | AIR | STATE 800 | BROADBAND | SAT | TIME |   |   |   |
| VHF-1 |   | 194.987 | 186.024 | 58.1893 | 54.3783 | 83.863 | 90.0278 | 31.0644 | 31.241 |   |   |   |
| VHF-2 | 194.987 |   | 31.5753 | 146.894 | 163.441 | 120.337 | 116.726 | 190.024 | 176.465 |   |   |   |
| MARINE | 186.024 | 31.5753 |   | 132.834 | 162.782 | 120.814 | 100.439 | 186.118 | 163.625 |   |   |   |
| UHF | 58.1893 | 146.894 | 132.834 |   | 70.0071 | 64.2884 | 33 | 72.8629 | 31.0161 |   |   |   |
| AIR | 54.3783 | 163.441 | 162.782 | 70.0071 |   | 43.1045 | 87.7838 | 30.8869 | 66.1891 |   |   |   |
| STATE 800 | 83.863 | 120.337 | 120.814 | 64.2884 | 43.1045 |   | 64.0312 | 71.0211 | 79.2023 |   |   |   |
| BROADBAND | 90.0278 | 116.726 | 100.439 | 33 | 87.7838 | 64.0312 |   | 99.4786 | 64.0078 |   |   |   |
| SAT | 31.0644 | 190.024 | 186.118 | 72.8629 | 30.8869 | 71.0211 | 99.4786 |   | 55.5428 |   |   |   |
| TIME | 31.241 | 176.465 | 163.625 | 31.0161 | 66.1891 | 79.2023 | 64.0078 | 55.5428 |   |   |   |   |
| Closest pair | 30.8869 | Minimum 30 | OK |   |   |   |   |   |   |   |   |   |
| 800 to dome | 64.0312 | Minimum 36 | OK |   |   |   |   |   |   |   |   |   |
| Radios in use at once (Std 06 para 3.6, Tables 1 and 2) |   |   |   |   |   |   |   |   |   |   |   |   |
| Pair |   | Distance, in. | Distance, ft | Isolation, dB | Needed, dB | Check | Note |   |   |   |   |   |
| VHF-1 | VHF-2 | 194.987 | 16.2489 | 30.1245 | 28 | OK | Both in 136 to 174 MHz |   |   |   |   |   |
| VHF-1 | MARINE | 186.024 | 15.502 | 29.502 | 28 | OK | River jobs |   |   |   |   |   |
| AIR | VHF-1 | 54.3783 | 4.5315 | 19.0631 | 18 | OK |   |   |   |   |   |   |
| AIR | VHF-2 | 163.441 | 13.6201 | 27.81 | 18 | OK |   |   |   |   |   |   |
| AIR | MARINE | 162.782 | 13.5652 | 27.7826 | 18 | OK |   |   |   |   |   |   |
| VHF-1 | VHF-2 | 24 | 2 | 12 | 28 | FAIL | AS SOLD, on EX-1 and EX-2 |   |   |   |   |   |
| VHF-2 | MARINE | 31.5753 | 2.6313 | - | - | OK | P2 key switch: never both on, 30 in. governs |   |   |   |   |   |
| Clearance of each hole center, in inches |   |   |   |   |   |   |   |   |   |   |   |   |
| Hole | Nearest bow (3 min) | Roof edge (6 min) | Light bar (12 min) | A/C-1 (12 min) | Hatch (12 min) | A/C-2 (12 min) | Mast center (30 clear) | Walk strip | Lid swing | Body radius | On metal? | Check |
| H1 VHF-1 | 12 | 34 | 18 | 48 | 98 | 126 | 212.462 | 105.475 | 98 | 1 | Yes | OK |
| H3 VHF-2 | 12 | 24 | 210 | 104.307 | 70.7107 | 27.2029 | 52 | 5 | 77.8203 | 1 | Yes | OK |
| H4 MARINE | 6 | 37 | 204 | 98 | 64 | 20 | 31.0644 | 36 | 64.0703 | 1 | Yes | OK |
| H5 UHF | 5 | 15 | 73.0068 | 17 | 47.0106 | 73.0068 | 157.08 | 72.2011 | 43 | 1 | No | OK |
| H6 AIR | 7 | 12 | 47.1699 | 27.5862 | 72.4224 | 99.0404 | 192.585 | 69 | 82.9277 | 1 | Yes | OK |
| H7 STATE 800 | 12 | 15 | 90.0056 | 17 | 32.2025 | 56.6127 | 151.159 | 26 | 50.2494 | 1 | No | OK |
| H8 BROADBAND | 4 | 15 | 106.005 | 17 | 21.4709 | 41.6293 | 124.101 | 58.8558 | 10 | 3.05 | No | OK |
| H9 SAT | 10 | 27 | 20 | 46.2709 | 96.2549 | 124.101 | 214.767 | 96.3328 | 100.881 | 2.5 | Yes | OK |
| H10 TIME | 12 | 14 | 42.0476 | 30 | 76.6551 | 103.576 | 188.096 | 94.6414 | 74 | 1.3 | Yes | OK |
| Every hole can move up to 1/4 in. in any direction and still pass. No hole is over a raceway, over XC-1, or over cabinet OHC-1 (X 164 to 202, curb side), so every mount can be reached with the liner down. |   |   |   |   |   |   |   |   |   |   |   |   |
| SAT sky view: the maker wants clear sky from 8 degrees up, all round. No point on this roof gives that. At X 38, Y -19 the only thing above 8 degrees is the forward A/C, which covers about 32 degrees of compass to the rear and rises to 13 degrees, measured from the top of the 2.2 in. puck. The rear … |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: 12V loads**

| 12 V worst-case loads and voltage drop |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Worst case: all four operators talking, router and satellite at peak. P1 and P3 talk on one radio at a time, so the other is taken at receive. |   |   |   |   |   |   |   |
| New feeder F-2 to DB-2, A, with each radio keyed in turn and the rest at worst case |   |   |   |   |   |   |   |
| Load on DB-2 | VHF-1 keyed | VHF-2 keyed | MARINE keyed | UHF keyed | AIR keyed | STATE keyed | Basis |
| VHF-1 (P1) | 11 | 11 | 11 | 11 | 11 | 11 | P1 talks on VHF-1. LOW is not on this feeder |
| VHF-2 (P2) | 11 | 11 | 0 | 11 | 11 | 11 | Off when MARINE is selected |
| MARINE (P2) | 0 | 0 | 5.5 | 0 | 0 | 0 | Off when VHF-2 is selected |
| UHF (P3) | 11 | 11 | 11 | 11 | 1.8 | 11 | P3 talks on UHF or AIR, not both |
| AIR (P3) | 1 | 1 | 1 | 1 | 5 | 1 |   |
| STATE 800 (P4) | 10.5 | 10.5 | 10.5 | 10.5 | 10.5 | 10.5 |   |
| P2 key switch control | 0.2 | 0.2 | 0.2 | 0.2 | 0.2 | 0.2 | Relay coil, my allowance |
| Total on F-2, A | 44.7 | 44.7 | 39.2 | 44.7 | 39.5 | 44.7 | 60 A breaker, 100 A block |
| F-2 wire, 2 AWG, one way ft | 16 | 16 | 16 | 16 | 16 | 16 | SB-2291-06 |
| Drop in F-2, out and back, V | 0.2236 | 0.2236 | 0.1961 | 0.2236 | 0.1976 | 0.2236 | Return taken as if F-2N carried it alone |
| Existing feeder F-1 to DB-1 |   |   |   |   |   |   |   |
| Item | Value |   |   |   |   |   |   |
| Loads as found, A | 18.7 |   |   |   |   |   |   |
| Plus router, satellite and time server at peak, A | 24.1 |   |   |   |   |   |   |
| Drop in F-1, 4 AWG, 16 ft, out and back, V | 0.1916 |   |   |   |   |   |   |
| What would have happened as sold: everything on DB-1 |   |   |   |   |   |   |   |
| Item | Value | Limit | Check |   |   |   | Basis |
| All four positions talking, LOW keyed at P1, A | 85.4 | 60 | FAIL trips CB-1 |   |   |   | CB-1 is 60 A. The block itself is rated 100 A |
| Same, VHF-1 keyed at P1, A | 70.5 | 60 | FAIL trips CB-1 |   |   |   |   |
| New circuits against spare positions on DB-1 | 10 | 6 | FAIL |   |   |   | Positions 7 to 12 are spare |
| LOW fuse on DB-1, A | 40 | 30 | FAIL |   |   |   | 30 A per circuit marked on the block |
| LOW keyed, drop in F-1 plus 20 ft of KL-8, V | 1.3324 | 0.5 | FAIL |   |   |   |   |
| LOW on KL-8 direct from the battery, 18 ft, V | 0.588 | 0.5 | FAIL |   |   |   | Even direct, the 8 AWG kit is too light |
| LOW on 6 AWG direct from the battery, 18 ft, V | 0.3759 | 0.5 | OK |   |   |   | This package |

**Sheet: Battery time**

| How long it runs quiet |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Engine and generator off, everything in the back running, workstations included. Customer wants six hours. |   |   |   |   |   |   |   |
| Average current |   |   |   |   |   |   |   |
| Load | Talking, % of time | Hearing traffic, % | Idle, % | Quiet watch, A | Working job, A | Storm, SAT busy, A | Basis |
| Workstations, gateway, lights as found | - | - | - | 18.7 | 18.7 | 18.7 | Measured, SB-2291-06 |
| VHF-1 | 0.08 | 0.3 | 0.62 | 0.5 | 1.73 | 1.73 | Duty is my assumption for a busy job |
| LOW | 0.02 | 0.1 | 0.88 | 0.5 | 1.15 | 1.15 | Duty is my assumption for a busy job |
| VHF-2 | 0.1 | 0.3 | 0.6 | 0.5 | 1.94 | 1.94 | Duty is my assumption for a busy job. P2 on VHF-2 |
| UHF | 0.08 | 0.3 | 0.62 | 0.5 | 1.73 | 1.73 | Duty is my assumption for a busy job |
| AIR | 0.02 | 0.3 | 0.68 | 0.5 | 0.74 | 0.74 | Duty is my assumption for a busy job |
| STATE 800 | 0.1 | 0.3 | 0.6 | 0.7 | 2.07 | 2.07 | Duty is my assumption for a busy job |
| BROADBAND | - | - | - | 1.1 | 1.1 | 1.1 | Average |
| SAT | - | - | - | 1.2 | 1.2 | 3 | Idle, or peak while passing traffic |
| TIME | - | - | - | 0.4 | 0.4 | 0.4 |   |
| Average current, A |   |   |   | 24.6 | 30.76 | 32.56 |   |
| Needed for six hours, Ah |   |   |   | 147.6 | 184.56 | 195.36 |   |
| Of which loads already in the truck, Ah |   |   |   | 112.2 | 112.2 | 112.2 | Before any of our radios is switched on |
| Two batteries in the truck now |   |   |   |   |   |   |   |
| Item |   |   |   | Quiet watch | Working job | Storm | Basis |
| Rated capacity at 20-hour rate, Ah |   |   |   | 210 | 210 | 210 | 2 x 105 Ah, SB-2291-06 |
| Peukert exponent |   |   |   | 1.12 | 1.12 | 1.12 | My assumption, typical for AGM |
| Condition factor, date code 04-24 |   |   |   | 0.9 | 0.9 | 0.9 | My assumption for batteries 2-1/2 years old |
| Real capacity at this current, Ah |   |   |   | 170.644 | 166.129 | 164.999 |   |
| Hours to half charge |   |   |   | 3.4684 | 2.7004 | 2.5338 | Normal working limit for AGM life |
| Hours to 80% used, about where the 11.8 V cutoff opens |   |   |   | 5.5494 | 4.3207 | 4.054 | My estimate. Cutoff drops the workstations, not the radios |
| Share of real capacity needed for six hours |   |   |   | 0.865 | 1.1109 | 1.184 | Over 100% means it cannot be done even run flat |
| Four new 105 Ah AGM batteries (420 Ah) |   |   |   |   |   |   |   |
| Item |   |   |   | Quiet watch | Working job | Storm | Basis |
| Rated capacity at 20-hour rate, Ah |   |   |   | 420 | 420 | 420 | 4 x 105 Ah Group 31 |
| Peukert exponent |   |   |   | 1.12 | 1.12 | 1.12 |   |
| Condition factor |   |   |   | 0.9 | 0.9 | 0.9 | So it still holds after two or three years |
| Real capacity at this current, Ah |   |   |   | 370.891 | 361.077 | 358.621 |   |
| Share used in six hours |   |   |   | 0.398 | 0.5111 | 0.5448 | About half charge: meets the six hours |
| Replace all four together rather than pairing two new with two that are 2-1/2 years old. Outside our quote. Scantic must confirm the battery box takes four. Until then, on a six-hour job start the generator (45 A converter) or the engine (60 A charger) by the third hour. Either one carries the … |   |   |   |   |   |   |   |

**Sheet: Channel check**

| Can all four operators talk at once on the channels in the plan |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Two or more transmitters can mix and land on a channel someone else is trying to hear. Checked to fifth order for every mix of positions, channel plan v1.3. |   |   |   |   |   |   |   |   |
| Where the standing plan fails |   |   |   |   |   |   |   |   |
| Incident | What happens | VHF-1 transmit, MHz | UHF transmit, MHz | Lands on, MHz | Channel being heard | Its frequency, MHz | Off by, kHz | In plain words |
| A | UHF minus twice VHF-1 | 155.65 | 468.1 | 156.8 | MARINE 16 | 156.8 | 0 | P1 and P3 talking together put a signal exactly on the marine distress channel P2 is listening to. |
| B | Three times VHF-1 | 154.325 | - | 462.975 | MED 10 receive | 462.975 | 0 | P1 talking on its own covers the hospital channel P3 is listening to. |
| C | UHF minus twice VHF-1 | 154.265 | 468 | 159.47 | VTAC14 | 159.472 | 2.5 | P1 and P3 talking together cover the mutual aid channel P2 is listening to. |
| D | none | - | - | - | - | - | - | Clear as planned, on MED 8. |
| E | none calculated | 154.4 | - | - | VTAC12 | 154.452 | 52.5 | No mix, but P1 and P2 are only 52.5 kHz apart on one roof, the closest pair in the plan. My judgment: move it. |
| F | none | - | - | - | - | - | - | Clear as planned. |
| Picking the CMED channel: kHz between the unwanted signal and the channel being heard |   |   |   |   |   |   |   |   |
| CMED | MED channel | Transmit, MHz | Receive, MHz | A: from marine 16 | A: from marine 13 | B: from MED receive | C: from VTAC14 | Worst of the three incidents |
|   | MED 1 | 468 | 463 | 100 | 50 | 25 | 2.5 | 2.5 |
|   | MED 2 | 468.025 | 463.025 | 75 | 75 | 50 | 22.5 | 22.5 |
|   | MED 3 | 468.05 | 463.05 | 50 | 100 | 75 | 47.5 | 47.5 |
|   | MED 4 | 468.075 | 463.075 | 25 | 125 | 100 | 72.5 | 25 |
|   | MED 5 | 468.1 | 463.1 | 0 | 150 | 125 | 97.5 | 0 |
|   | MED 6 | 468.125 | 463.125 | 25 | 175 | 150 | 122.5 | 25 |
|   | MED 7 | 468.15 | 463.15 | 50 | 200 | 175 | 147.5 | 50 |
|   | MED 8 | 468.175 | 463.175 | 75 | 225 | 200 | 172.5 | 75 |
|   | MED 9 | 467.95 | 462.95 | 150 | 0 | 25 | 52.5 | 0 |
|   | MED 10 | 467.975 | 462.975 | 125 | 25 | 0 | 27.5 | 0 |
| MED 8 clears all three by the most, and D already uses it. Change A, B and C to MED 8 and P3 stays on one CMED channel on every job. CMED has said it will issue any MED channel on request. MED 8 and VTAC14 are already in the radios, so no reprogramming is needed. |   |   |   |   |   |   |   |   |
| Standing assignments to issue as v1.4 (changes shaded) |   |   |   |   |   |   |   |   |
| Type | Incident | VHF-1 (P1) | LOW (P1) | VHF-2 (P2) | MARINE (P2) | UHF (P3) | AIR (P3) | STATE 800 (P4) |
| A | River rescue | HV OPS 3 | LB 1 | off | 16, dual watch 13 | MED 8 | 123.100 | SP TAC 2 |
| B | Hazmat or highway | HV FG 2 | LB 1 | VCALL10 | off | MED 8 | 123.025 | SP HAZ 1 |
| C | Large structure fire, mutual aid | VFIRE22 | LB 1 | VTAC14 | off | MED 8 | 123.025 | ST FIRE 1 |
| D | Brush or woodland fire | VFIRE24 | LB 1 | VTAC11 | off | MED 8 | 122.900 | DEEP 4 |
| E | Planned event | HV FG 3 | LB 1 | VTAC14 | off | UTAC41 | 123.025 | ST EVENT 2 |
| F | Dispatch center outage | HV DISP | LB 2 | VTAC13 | off | UCALL40 | 121.500 | ST FIRE 1 |
| A filter is not the answer for B. The VM-50V harmonic is 70 dB down, about -23 dBm at the radio. Roughly 29 dB across the roof and 60 dB in an LP-174 leaves it near -112 dBm, still above the -119 dBm (0.25 uV) the UHF set needs to hear. Changing the channel removes it. |   |   |   |   |   |   |   |   |
| What calculation cannot show: how much a strong VHF transmitter on the same roof dulls the other VHF receiver. Spacing meets our standard. The desense test on sheet 4 is the proof. |   |   |   |   |   |   |   |   |
| Satellite: twice the State site channels 4 and 5 (808.2875 and 808.8625 MHz) falls at 1616.6 and 1617.7 MHz, in the satellite band. The antennas are 71 in. apart. Key STATE 800 during the satellite lock test. |   |   |   |   |   |   |   |   |
| Authority to transmit, against license WQHV482 (reference copy 09/29/2026) |   |   |   |   |   |   |   |   |
|   | Radio | Covered? | Basis |   |   |   |   |   |
|   | VHF-1, VHF-2 local channels | Yes | 153.950, 155.650, 154.325, 154.400 listed at 50 W |   |   |   |   |   |
|   | VHF and UHF national channels | Yes | License conditions, nationwide interoperability channels |   |   |   |   |   |
|   | LOW | Yes | 46.18, 46.22, 46.34, 46.46 listed at 110 W |   |   |   |   |   |
|   | UHF, MED 1 to MED 10 | Yes | All ten mobile frequencies listed at 45 W. MED 8 is 468.175 |   |   |   |   |   |
|   | STATE 800 | By agreement | State user agreement, not this call sign. J. Hunter has it in writing |   |   |   |   |   |
|   | MARINE | NO | Nothing listed and no associated call signs. Lock transmit, leave MMSI blank |   |   |   |   |   |
|   | AIR | NO | Nothing listed and no associated call signs. Lock transmit for the whole set |   |   |   |   |   |

**Sheet: Data**

| Figures used by the other tabs |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Blue figures are typed in from the folder, with the source shown. Change one here and every tab follows. |   |   |   |   |   |   |   |
| Height |   |   |   |   |   |   |   |
| Item | Value | Unit |   |   |   |   | Source |
| Bay 3 door, clear height | 150 | in. |   |   |   |   | J. Hunter email 10/05, answer 1 (12 ft 6 in.) |
| Clearance the customer wants | 4 | in. |   |   |   |   | J. Hunter email 10/05, answer 1 |
| Roof skin above grade | 121.5 | in. |   |   |   |   | SB-2291-02, curb weight |
| FB-1 cowl bracket above grade | 62 | in. |   |   |   |   | SB-2291-02 |
| Tallest antenna allowed above the roof skin | 24.5 | in. |   |   |   |   | Calculated |
| Coax loss, dB per 100 ft |   |   |   |   |   |   |   |
| Cable | 46 MHz | 122 MHz | 155 MHz | 460 MHz | 820 MHz | 1620 MHz | Source |
| RG-58 | 3.2 | 5.4 | 6.2 | 11.4 | 15.8 | 24 | Grantline catalog, page 2 |
| PF-240 | 1.7 | 2.7 | 3.1 | 5.3 | 7.2 | 10.4 | Grantline catalog, page 2 |
| Frequency, MHz | 46 | 122 | 155 | 460 | 820 | 1620 | Nearest listed frequency, Std 06 para 4.2 |
| Coax allowances and limits |   |   |   |   |   |   |   |
| Item | Value | Unit |   |   |   |   | Source |
| Allowance at the mount | 12 | in. |   |   |   |   | Std 06 para 4.1 |
| Allowance, raceway to radio | 72 | in. |   |   |   |   | Std 06 para 4.1 |
| Cable loss limit below 900 MHz | 1.5 | dB |   |   |   |   | Std 06 para 4.2 |
| Cable loss limit, SAT at 1626 MHz | 3 | dB |   |   |   |   | SatBox 200 sheet, connectors included |
| SAT connector pair | 0.2 | dB |   |   |   |   | SatBox 200 sheet |
| Rack drop from RW-S, X | 146 | in. |   |   |   |   | SB-2291-04 note 5 |
| Raceway offset from centerline, Y | 38 | in. |   |   |   |   | SB-2291-04 note 1 |
| Crossover XC-1, X | 129 | in. |   |   |   |   | SB-2291-04 note 2 |
| FB-1 to RW-C at X 20 | 74 | in. |   |   |   |   | SB-2291-02 |
| RW-C entry from A-post, X | 20 | in. |   |   |   |   | SB-2291-04 |
| Copper wire resistance, milliohm per ft, one conductor at 68 F |   |   |   |   |   |   |   |
| AWG | mohm/ft |   |   |   |   |   | Source |
| 14 | 2.525 |   |   |   |   |   | Standard copper wire table |
| 12 | 1.588 |   |   |   |   |   | Standard copper wire table |
| 10 | 0.9989 |   |   |   |   |   | Standard copper wire table |
| 8 | 0.6282 |   |   |   |   |   | Standard copper wire table |
| 6 | 0.3951 |   |   |   |   |   | Standard copper wire table |
| 4 | 0.2485 |   |   |   |   |   | Standard copper wire table |
| 2 | 0.1563 |   |   |   |   |   | Standard copper wire table |
| Shop Standard 06, Table 2: isolation against spacing, VHF quarter waves on a roof |   |   |   |   |   |   |   |
| Spacing, ft | Isolation, dB |   |   |   |   |   |   |
| 2 | 12 |   |   |   |   |   |   |
| 2.5 | 14 |   |   |   |   |   |   |
| 3 | 15 |   |   |   |   |   |   |
| 4 | 18 |   |   |   |   |   |   |
| 5 | 20 |   |   |   |   |   |   |
| 6 | 21 |   |   |   |   |   |   |
| 8 | 24 |   |   |   |   |   |   |
| 10 | 26 |   |   |   |   |   |   |
| 12 | 27 |   |   |   |   |   |   |
| 14 | 28 |   |   |   |   |   |   |
| 16 | 30 |   |   |   |   |   |   |
| 18 | 31 |   |   |   |   |   |   |
| Radio and unit currents, A at 13.6 V |   |   |   |   |   |   |   |
| Unit | Standby | Receive | Transmit / peak | Fuse, A |   |   | Source |
| VHF-1 | 0.5 | 1.8 | 11 | 20 |   |   | Equipment data sheets |
| LOW | 0.5 | 1.9 | 26 | 40 |   |   | Equipment data sheets |
| VHF-2 | 0.5 | 1.8 | 11 | 20 |   |   | Equipment data sheets |
| MARINE | 0.4 | 1.2 | 5.5 | 10 |   |   | Equipment data sheets |
| UHF | 0.5 | 1.8 | 11 | 20 |   |   | Equipment data sheets |
| AIR | 0.5 | 1 | 5 | 10 |   |   | Equipment data sheets |
| STATE 800 | 0.7 | 2 | 10.5 | 20 |   |   | Equipment data sheets |
| BROADBAND | 1.1 | 1.1 | 2 | 5 |   |   | Equipment data sheets. Average is used as standby for BROADBAND |
| SAT | 1.2 | 1.2 | 3 | 5 |   |   | Equipment data sheets |

… (10 more rows in the original file)

**Sheet: Stock file**

| Stock file of 10/05/2026, prices left out |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Copied from stock\_2026-10-05.csv. The Pull and order tab reads from here. |   |   |   |   |   |   |   |
| Part | Description | Bin | On hand | Committed other jobs | On order | Lead, business days | Note |
| AV-122H | Antenna, airband half wave 118-137 | A2 | 1 | 1 | 0 | 7 |   |
| CB-40 | Breaker, surface, 40 A | C1 | 3 | 0 | 0 | 5 |   |
| CB-50 | Breaker, surface, 50 A | C1 | 1 | 0 | 0 | 5 |   |
| CB-60 | Breaker, surface, 60 A | C1 | 4 | 1 | 0 | 5 |   |
| CB-80 | Breaker, surface, 80 A | C1 | 1 | 1 | 0 | 5 | Held for WO-26-1179 |
| CB-100 | Breaker, surface, 100 A | C1 | 0 | 0 | 0 | 5 |   |
| CB-120 | Breaker, surface, 120 A | C1 | 0 | 0 | 0 | 5 |   |
| CB-150 | Breaker, surface, 150 A | C1 | 1 | 0 | 0 | 5 |   |
| ANL-H | ANL holder with cover | C1 | 2 | 1 | 0 | 4 |   |
| ANL-40 | ANL fuse 40 A | C1 | 6 | 0 | 0 | 4 |   |
| ANL-50 | ANL fuse 50 A | C1 | 5 | 0 | 0 | 4 |   |
| ANL-100 | ANL fuse 100 A | C1 | 3 | 0 | 0 | 4 |   |
| ATC-3 | ATC fuse 3 A, bag of 10 | C2 | 4 | 0 | 0 | 2 |   |
| ATC-5 | ATC fuse 5 A, bag of 10 | C2 | 6 | 0 | 0 | 2 |   |
| ATC-10 | ATC fuse 10 A, bag of 10 | C2 | 5 | 0 | 0 | 2 |   |
| ATC-20 | ATC fuse 20 A, bag of 10 | C2 | 3 | 0 | 0 | 2 |   |
| ATC-30 | ATC fuse 30 A, bag of 10 | C2 | 3 | 0 | 0 | 2 |   |
| DM-5 | Dome, 4 cell 2 WiFi 1 GNSS, 16.5 ft leads | A4 | 1 | 0 | 0 | 9 |   |
| FB-6 | Fuse block, 6 position ATC | C2 | 0 | 0 | 2 | 15 | Backorder, supplier says late October |
| FB-12 | Fuse block, 12 position ATC | C2 | 1 | 0 | 0 | 6 |   |
| GT-A | GNSS active puck, 25 ft lead | A4 | 1 | 0 | 0 | 8 |   |
| GX-150-3 | Antenna, VHF 5/8 wave 3 dB | A1 | 4 | 2 | 0 | 5 |   |
| GX-450-5 | Antenna, UHF collinear 5 dB | A1 | 2 | 0 | 0 | 5 |   |
| GX-800-3 | Antenna, 800 collinear 3 dB | A1 | 3 | 1 | 0 | 5 |   |
| HP-400 | Filter, high pass, 400-900 MHz | B3 | 1 | 0 | 0 | 8 |   |
| LB-46 | Antenna, low band 46 MHz base loaded | A2 | 1 | 0 | 0 | 10 |   |
| LP-174 | Filter, low pass, 0-174 MHz | B3 | 2 | 1 | 0 | 8 |   |
| MR-156-3 | Antenna, marine half wave | A2 | 2 | 1 | 0 | 5 |   |
| NF-FM | Filter, FM broadcast notch | B3 | 1 | 0 | 0 | 8 |   |
| NG-150H | Antenna, VHF half wave, no ground plane | A1 | 2 | 0 | 0 | 5 |   |
| NG-450 | Antenna, UHF half wave, no ground plane | A1 | 1 | 0 | 0 | 12 |   |
| NG-800 | Antenna, 700/800 half wave, no ground plane | A1 | 2 | 0 | 0 | 12 |   |
| NMO-17 | NMO mount, 17 ft RG-58 fitted | A3 | 14 | 4 | 0 | 3 |   |
| NMO-B | NMO mount, less cable | A3 | 6 | 2 | 0 | 3 |   |
| NMO-CAP | NMO blanking cap, stainless | A3 | 9 | 0 | 0 | 3 |   |
| NMO-TK | NMO mount, thick panel, less cable | A3 | 1 | 0 | 0 | 5 |   |
| QW-450 | Antenna, UHF quarter wave | A1 | 9 | 3 | 0 | 3 |   |
| QW-800 | Antenna, 700/800 quarter wave | A1 | 5 | 2 | 0 | 3 |   |
| QW-UNI | Antenna, quarter wave field cut 108-512 | A1 | 1 | 0 | 0 | 6 |   |
| QW-VHF | Antenna, VHF quarter wave field cut | A1 | 4 | 1 | 0 | 3 |   |
| SX-1 | Antenna, L-band satellite puck | A4 | 1 | 0 | 0 | 9 |   |
| RG58-BLK | RG-58A/U coax, per ft | R1 | 410 | 60 | 0 | 3 |   |
| PF-240 | PF-240 coax, per ft | R1 | 61 | 0 | 0 | 4 |   |
| PF-400 | PF-400 coax, per ft | R2 | 220 | 0 | 0 | 4 |   |
| CN-MU58 | Mini-UHF male crimp, RG-58 | B1 | 22 | 4 | 0 | 3 |   |
| CN-MU24 | Mini-UHF male crimp, PF-240 | B1 | 3 | 0 | 0 | 4 |   |
| CN-PL58 | PL-259 crimp, RG-58 | B1 | 12 | 2 | 0 | 3 |   |
| CN-PL24 | PL-259 crimp, PF-240 | B1 | 4 | 0 | 0 | 3 |   |
| CN-BN58 | BNC male crimp, RG-58 | B1 | 15 | 0 | 0 | 3 |   |
| CN-TN24 | TNC male crimp, PF-240 | B1 | 5 | 0 | 0 | 4 |   |
| CN-SM24 | SMA male crimp, PF-240 | B1 | 6 | 0 | 0 | 4 |   |
| W14-RD | Wire 14 AWG red, per ft | R3 | 240 | 0 | 0 | 2 |   |
| W14-BK | Wire 14 AWG black, per ft | R3 | 225 | 0 | 0 | 2 |   |
| W10-RD | Wire 10 AWG red, per ft | R3 | 85 | 20 | 0 | 2 |   |
| W10-BK | Wire 10 AWG black, per ft | R3 | 90 | 20 | 0 | 2 |   |
| W08-RD | Wire 8 AWG red, per ft | R3 | 40 | 0 | 0 | 2 |   |
| W08-BK | Wire 8 AWG black, per ft | R3 | 40 | 0 | 0 | 2 |   |

… (18 more rows in the original file)

## CSU-7\_memo\_to\_C\_Vega.docx

[Open the file](output/CSU-7_memo_to_C_Vega.docx) · Word document, 40 KB

**MEMO**

**To:** Carolyn Vega **From:** Lead installer **Date:** Thursday, October 8, 2026

**Re:** WO-26-1187, Hockanum Valley CSU-7: what changes, what is outside the quote, what we need first

CSU-7 can start on the 26th, but not as quoted. All ten systems stay. Six of the seven radio antennas change type, the low band antenna moves off the roof, the holes move, and the radios need their own power feed. Two answers to Judith are no: the batteries will not run six hours, and all four operators cannot work at once on the channel plan as written. The plan is fixed by changing four channel assignments. Six hours takes new batteries.

##### Answers for Judith

**Can all four operators talk at the same time?** Not on the plan as written. When certain radios talk, their signals land on a channel another operator is trying to hear. Four assignments change, and all the channels are already in the radios:

| **Incident**                | **Change**               | **Why**                                                                                       |
|-----------------------------|--------------------------|-----------------------------------------------------------------------------------------------|
| **A. River rescue**         | P3: MED 5 to **MED 8**   | VHF-1 and UHF talking together land exactly on marine 16, the distress channel.               |
| **B. Hazmat or highway**    | P3: MED 10 to **MED 8**  | VHF-1 on its own lands exactly on MED 10 and covers the hospitals.                            |
| **C. Large structure fire** | P3: MED 1 to **MED 8**   | VHF-1 and UHF talking together land on VTAC14, the mutual aid channel.                        |
| **E. Planned event**        | P2: VTAC12 to **VTAC14** | My judgment, not a calculated hit. VTAC12 is too close to HV FG 3 for two radios on one roof. |

D and F stay as they are. If CMED ever has to assign something else, it must not be MED 5 or 9 on a river job, MED 10 on B, or MED 1 on C. With these changes and the new antenna spacing, the answer becomes yes on paper: four operators, four conversations. P1 and P3 each have one microphone, so each talks on one radio at a time. Our listening test on the truck is the proof. Until the licenses below are in hand, P2 cannot talk on marine and P3 cannot talk to aircraft.

**The door.** The tallest antenna tip will be 145.3 in. off the ground. That leaves 4.7 in. under the 150 in. door, with no fold-overs. Only 24.5 in. fits above the roof, and all but one of the radio antennas we quoted stand 35 to 50 in. tall. The shorter ones give up some range against what was sold, about 3 dB on the main VHF and UHF radios.

**The holes.** One old hole is used, the other is capped, and there are eight new ones. For the council: “The two old holes are only 24 inches apart, too close for two radios to work at once, so we use one, cap the other, and give each remaining antenna its own hole, spaced so one radio does not shut down the next as happened on CSU-6.”

**Six hours quiet.** No. Please take it out of the council report. With everything running and normal radio traffic, the two batteries reach half charge in about 2-3/4 hours, and the workstations would cut off after roughly 4-1/4. The radios are not on that cutoff, so the crew must switch them off by hand. Those times rest on my estimate of talk time and battery condition. The equipment already in the truck uses more than half the batteries’ rating in six hours before our radios are switched on. Six hours needs four new batteries of the same size (420 Ah). Until then, start the generator or engine by the third hour.

**FCC paperwork.** The license covers the local VHF, low band and medical channels, and the national channels. State 800 is covered by the State agreement. Nothing covers transmitting on the marine or aircraft radio. Both need FCC authority, and the marine one brings the radio’s nine-digit identity number (MMSI), which can be entered only once. We will fit both radios, set them to receive only, and leave the number blank.

##### What changes from the work order

| **Work order**                           | **Now**                                                                                                          | **Why**                                                                                                                                                                           |
|------------------------------------------|------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **VHF-1 and VHF-2 on the two old holes** | VHF-1 on EX-2. VHF-2 and MARINE on the rear metal roof. EX-1 capped                                              | The old holes give 12 dB of separation and our standard needs 28. Now 30 dB, and 29.5 to MARINE.                                                                                  |
| **High-gain antennas**                   | Short whips: QW-VHF (3), QW-UNI, NG-450, NG-800                                                                  | Door height. Also the middle of the roof is fiberglass and foam, where antennas that need metal under them will not work.                                                         |
| **Low band on the roof**                 | Same antenna on the spare cowl bracket, tip at 111 in.                                                           | 49 in. tall. No new hole, and Scantic has checked the sight lines.                                                                                                                |
| **SAT and TIME share a hole**            | Separate holes, SAT moved forward                                                                                | Antennas need 30 in. between them. SAT sees far more sky up front.                                                                                                                |
| **Seven NMO-17 mounts with 17 ft cable** | Two used. The rest are other mounts with cable cut to length                                                     | Cable does not reach, loses too much, or the mount will not grip the 9/16 in. roof.                                                                                               |
| **Ten circuits from DB-1**               | Three stay on DB-1. Six radios on a new block with a new 2 AWG feed. Low band straight from the battery on 6 AWG | DB-1 has six spare positions and a 60 A breaker. Everyone talking would pull 85 A. Low band needs a 40 A fuse; DB-1 allows 30. Its KL-8 cable drops 0.59 V against our 0.5 limit. |

**One exception to accept.** The satellite maker wants clear sky all round from 8 degrees up, and no spot on this roof has it. In the best spot the forward A/C blocks about 32 degrees of compass, up to 13 degrees high. Expect an occasional short dropout. The 30-minute lock test will tell us.

##### Outside the quote (needs a signed change before the work)

- **Ours to add:** second fuse block, 60 A breaker and 2 AWG feed; 6 AWG low band feed with its own fuse; low-loss cable for UHF, STATE 800 and SAT; two thick-panel mounts; one more new hole than sold (eight, not seven); cowl mounting and a 30 ft run for low band. This adds labor. I have not put hours on it.

- **In the quote but never listed as parts:** the P2 key switch and its two relays. Peggy has no stock number for them.

- **Not ours:** batteries (Scantic must say if the box takes four), FCC licenses, the State’s programming.

- **Coming off:** two GX-150-3, one each MR-156-3, GX-450-5, AV-122H and GX-800-3, and five NMO-17.

##### What we need before the 26th

| **Who**                        | **What**                                                                                                                                                       | **By**    |
|--------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------|
| **Doris Dominguez**            | Signed change order. Without it Amber does not drill.                                                                                                          | Wed 10/21 |
| **Deepa Welch**                | Channel plan v1.4 with the four changes, after CMED agrees to MED 8 for A, B and C.                                                                            | Wed 10/21 |
| **Judith Hunter**              | Decision on batteries. Any marine or aircraft license she finds. A date for the State to load STATE 800 that week: it cannot transmit or be tested without it. | Wed 10/21 |
| **Scantic (Deborah Gonzalez)** | Photo of the negative bus: we need 11 free studs. Whether the battery box takes four.                                                                          | Fri 10/16 |
| **You**                        | Sign the release box on sheet 1 before you leave. Our standard allows no hole without it.                                                                      | Fri 10/23 |

Peggy’s order goes in Friday, before the change is signed. It is small: one mount, 20 ft of wire, the key switch and relays, and three spares.

## CSU-7\_shop\_drawings\_WO-26-1187.pdf

[Open the file](output/CSU-7_shop_drawings_WO-26-1187.pdf) · PDF, 61 KB

```
--- page 1 of 4 ---
ROOF DRILL PLAN, VIEWED FROM ABOVE
Drill eight new holes: H3 to H10. Reuse EX-2. Cap EX-1. Work from this sheet only.
LIGHT BAR
A/C-1
13 high
HATCH
2-1/2 high
A/C-2
13 high
MAST
CAMERA R30 KEEP CLEAR
LID SWING
KEEP CLEAR
WALK STRIP, KEEP CLEAR
CABINET BELOW
NO ACCESS, NO HOLES
.090 ALUMINUM
9/16 FRP AND FOAM SANDWICH
.090 ALUMINUM
FRONT
REAR
CURB SIDE (+Y)
STREET SIDE (-Y)
BOW 24
BOW 48
BOW 72
BOW 96
BOW 120
BOW 144
BOW 168
BOW 192
BOW 216
BOW 240
X = 0
X = 0
36
H1
12
228
H3
22
222
H4
9
91
H5
31
65
H6
34
108
H7
31
124
H8
31
38
H9
19
60
H10
32
EX-1 CAP
H1 VHF-1
H3 VHF-2
H4 MARINE
H5 UHF
H6 AIR
H7 STATE 800
H8 BROADBAND
H9 SAT
H10 TIME
H2 LOW is on FB-1,
curb cowl. See sheet 3.
0
1
2
3
4
5
FEET. Bar is 3-1/8 in. at full size.
Hole
System
X from front
edge
Y from
centerline
Check: from roof
edge
Drill
Status
Mount
Antenna
Panel
Nearest antenna,
in.
H1
VHF-1
36
12 to curb
34 from curb
none
EX-2, reuse
NMO-B
QW-VHF
.090 alum.
SAT 31.1
H2
LOW
on FB-1
on FB-1
-
none
punched 3/4
NMO-B
LB-46
1/8 steel
-
H3
VHF-2
228
22 to street
24 from street
3/4 in.
NEW
NMO-17
QW-VHF
.090 alum.
MARINE 31.6
H4
MARINE
222
9 to curb
37 from curb
3/4 in.
NEW
NMO-B
QW-VHF
.090 alum.
VHF-2 31.6
H5
UHF
91
31 to curb
15 from curb
3/4 in.
NEW
NMO-TK
NG-450
9/16 FRP
TIME 31.0
H6
AIR
65
34 to street
12 from street
3/4 in.
NEW
NMO-17
QW-UNI
.090 alum.
SAT 30.9
H7
STATE 800
108
31 to street
15 from street
3/4 in.
NEW
NMO-TK
NG-800
9/16 FRP
AIR 43.1
H8
BROADBAND
124
31 to curb
15 from curb
1 in.
NEW
own stud
DM-5
9/16 FRP
UHF 33.0
H9
SAT
38
19 to street
27 from street
1 in.
NEW
own stud
SX-1
.090 alum.
AIR 30.9
H10
TIME
60
32 to curb
14 from curb
3/4 in.
NEW
own stud
GT-A
.090 alum.
UHF 31.0
-
none
36
12 to street
34 from street
none
EX-1, cap
NMO-CAP
none
.090 alum.
-
Dimensions are in inches to hole center. X from the front edge of the roof panel, Y from the vehicle centerline. Every hole may move up to 1/4 in. and still pass Standard 06. More than that: stop.
1. Do not drill until this sheet is signed in the box below, with the date of the signed customer change.
2. Snap the centerline from both roof edges (46 in. each side) before marking. Mark all holes, check each X, Y and
edge figure, then drill.
3. From inside, confirm bows at 24 in. centers. No hole nearer than 3 in. to a bow centerline.
4. H8 and H9 are 1 in. All other new holes are 3/4 in. Deburr. On aluminum, scrape paint off the underside where
the mount bites. On H5, H7 and H8 seal the cut foam edge; do not crush the panel.
5. Seal each with butyl and a gasket. Keep antennas off the walk strip and out of the camera circle.
RELEASE TO DRILL (Standard 06, 2.1)
Signed ______________________  Date ___________   Customer change signed, date ___________
Park River Two-Way & Upfit LLC
WO-26-1187
ROOF DRILL PLAN
SHEET 1 OF 4
Hockanum Valley RFCC, unit CSU-7
Scale: 5/8 in. = 1 ft. Print at 100%
Issue 1, 10/08/2026
Prepared: ____________
Released: ____________

--- page 2 of 4 ---
ANTENNA AND 12 V SINGLE-LINE DIAGRAMS
ANTENNA SYSTEMS
12 V SYSTEM
ANTENNA
HOLE, MOUNT
COAX
CONNECTOR
RADIO
POS.
ROOF OR COWL LINE
A1
QW-VHF  0 dB
whip 18.1 in., 155 MHz
H1
NMO-B
C1  RG-58, 21 ft
1.30 dB at 155 MHz, limit 1.5
mini-UHF
VHF-1
VM-50V, 50 W
P1
A2
LB-46  0 dB
tune 46.32 MHz
FB-1, H2
NMO-B
C2  RG-58, 30 ft
0.96 dB at 46 MHz, limit 1.5
PL-259
LOW
VM-110L, 110 W
P1
A3
QW-VHF  0 dB
whip 18.1 in., 155 MHz
H3
NMO-17
C3  RG-58, 17 ft (NMO-17 lead)
1.05 dB at 155 MHz, limit 1.5
mini-UHF
VHF-2
VM-50V, 50 W
P2
A4
QW-VHF  0 dB
whip 17.9 in., 156.8 MHz
H4
NMO-B
C4  RG-58, 18 ft
1.12 dB at 155 MHz, limit 1.5
PL-259
MARINE
M25-F, 25 W
P2
A5
NG-450  2 dB
450 to 470 MHz, no cut
H5
NMO-TK
C5  PF-240, 19 ft
1.01 dB at 460 MHz, limit 1.5
mini-UHF
UHF
VM-45U, 45 W
P3
A6
QW-UNI  0 dB
whip 22.9 in., 122.3 MHz
H6
NMO-17
C6  RG-58, 17 ft (NMO-17 lead)
0.92 dB at 122 MHz, limit 1.5
BNC
AIR
GA-16, 16 W PEP
P3
A7
NG-800  2 dB
746 to 870 MHz, no cut
H7
NMO-TK
C7  PF-240, 11 ft
0.79 dB at 820 MHz, limit 1.5
mini-UHF
STATE 800
TX-835, 35 W
P4
A8
DM-5 dome
4 cell, 2 WiFi, 1 GNSS
H8
own stud
C8  factory leads, 16.5 ft
do not cut or extend
SMA, RP-SMA
BROADBAND
Pathlink R5
Rack
A9
SX-1 puck
1616 to 1626.5 MHz
H9
own stud
C9  PF-240, 18 ft
2.07 dB at 1620 MHz, limit 3.0
TNC, both ends
SAT
SatBox 200, 7 W
Rack
A10 GT-A puck
GPS L1, active
H10
own stud
C10  factory lead, 25 ft
do not cut, coil surplus
SMA
TIME
TickStone NT-1
Rack
AIR: RECEIVE ONLY until licensed
MARINE: RECEIVE ONLY until licensed
No splices or barrel connectors. No spring bases. Label both ends with system name and cable number.
HB-1
105 Ah AGM
HB-2
105 Ah AGM
+ side shown. In parallel.
BATTERY POSITIVE
CB-1 60 A
existing
F-1  4 AWG, 16 ft
worst case 24.1 A
existing, no change
DB-1
existing
LOAD
WORST CASE
1 to 4
5 A
Workstations 1 to 4
2.8 A each
5
7.5 A
Gateway and switch
3.5 A
6
10 A
Interior lights
4.0 A
7
5 A
14 AWG, 6 ft
W8 BROADBAND
2.0 A
8
5 A
14 AWG, 6 ft
W9 SAT
3.0 A
9
3 A
14 AWG, 6 ft
W10 TIME
0.4 A
10 to 12 spare
CB-2 60 A
CB-60, NEW
F-2  2 AWG, 16 ft
worst case 44.7 A
0.22 V drop out and back
within 18 in.
of battery
DB-2
FB-12, NEW
1
20 A
10 AWG, 6 ft
W1 VHF-1
11.0 A
2
20 A
W3 VHF-2
11.0 A
K1
10 AWG, 6 ft
3
10 A
W4 MARINE
5.5 A
K2
14 AWG, 6 ft
4
20 A
10 AWG, 6 ft
W5 UHF
11.0 A
5
10 A
14 AWG, 6 ft
W6 AIR
5.0 A
6
20 A
10 AWG, 6 ft
W7 STATE 800
10.5 A
7
3 A
14 AWG
W11 P2 KEY SWITCH
0.2 A
8 to 12 spare
P2 KEY SWITCH, so VHF-2 and MARINE can never both be on
W11, 3 A
key switch at P2
VHF
MARINE
K1 coil
NB-1
feeds W3 VHF-2 only
K2 coil
NB-1
feeds W4 MARINE only
K1, K2: 30/40 A normally open relays in sockets beside DB-2, one radio each, after its own fuse.
ANL 40 A
ANL-H, NEW
W2  6 AWG, 18 ft by curb chase to rack. Not via DB-1.
0.38 V drop. Its 6 AWG black returns to battery negative.
within 18 in. of battery
W2 LOW
26.0 A
NB-1 NEG. BUS
F-1N 4 AWG existing, plus F-2N 2 AWG NEW, 16 ft
BATTERY NEGATIVE
Negatives of W1 and W3 to W11 land here,
same wire size as the positive.
1. No body return. One radio to a fuse.
2. Keep the last 6 in. of the maker's cable on the radio plug and splice to
the wire shown.
3. F-2 and W2 are not switched by the 11.8 V cutoff at CB-1. Radios must
be switched off by hand.
4. Limit is 0.5 V at each radio plug, keyed. Copper drop is 0.38 V at most.
Measure it: sheet 4.
Park River Two-Way & Upfit LLC
WO-26-1187
SINGLE-LINE DIAGRAMS
SHEET 2 OF 4
Hockanum Valley RFCC, unit CSU-7
Scale: none
Issue 1, 10/08/2026
Prepared: ____________
Released: ____________

--- page 3 of 4 ---
CABLE ROUTES, CEILING VIEWED FROM ABOVE
Same holes as sheet 1, shown through the roof. Rack drop for every cable is X 146, street side.
A/C-1 PLENUM
NO CABLES
HATCH WELL
NO CABLES
A/C-2 PLENUM
NO CABLES
CABINET OHC-1, NO ACCESS
RW-C
RW-S
XC-1
CURB SIDE
STREET SIDE
FRONT
REAR
C1 VHF-1
C3 VHF-2
C4 MARINE
C5 UHF
C6 AIR
C7 STATE 800
C8 BROADBAND
C9 SAT
C10 TIME
C2 LOW from FB-1, up curb A-post, 74 in.
RACK DROP X 146, down to R-1, 72 in. allowed
Cable
System
Type
Route, in.
Cut, ft
Radio end
C1
VHF-1
RG-58
50 across + 110 = 160
21
mini-UHF
C2
LOW
RG-58
74 + 109 + 76 + 17 = 276
30
PL-259
C3
VHF-2
NMO-17 lead
16 across + 82 = 98
17 as supplied
mini-UHF
C4
MARINE
RG-58
47 across + 76 = 123
18
PL-259
C5
UHF
PF-240
7 + 38 + 76 + 17 = 138
19
mini-UHF
C6
AIR
NMO-17 lead
4 + 81 = 85
17 as supplied
BNC
C7
STATE 800
PF-240
7 + 38 = 45
11
mini-UHF
C8
BROADBAND
factory lead
7 + 5 + 76 + 17 = 105
16.5 as supplied
SMA, RP-SMA
C9
SAT
PF-240
19 across + 108 = 127
18
TNC, both ends
C10
TIME
factory lead
6 + 69 + 76 + 17 = 168
25 as supplied
SMA
CUT LIST
Cut length = route + 12 in. at the mount + 72 in. to the radio, rounded up. Dome leads have only 9 in. to spare: follow the route exactly.
C1, C9, C3 and C4 cross between the bows they sit between. Keep coax flat above the liner (1-1/2 in. deep). Bend RG-58 no tighter than 2
in., PF-240 no tighter than 3/4 in.
MOUNTS (not to scale)
NMO-B or NMO-17
.090 aluminum, 3/4 hole
H1, H3, H4, H6; H2 on FB-1
NMO-TK
9/16 FRP, 3/4 hole
H5, H7
DM-5, SX-1, GT-A
own stud and nut
H8, H9: 1 in.  H10: 3/4 in.
1. Dark strip is gasket on butyl tape. Liner goes back 1-1/2 in. below the panel.
2. Standard NMO mounts grip 1/8 in. at most. Never use one on the FRP.
3. NMO-B on FB-1: the bracket is 1/8 in., the thickest it takes. Scrape to bare metal under the
mount.
HEIGHT CHECK (elevation, sketch)
DOOR 150 in.
LIMIT 146
ROOF SKIN 121-1/2 in.
LOW 111
VHF-1 140.5
AIR 145.3
VHF-2 140.5
After fitting, measure AIR: tip no more
than 24-1/2 in. above the roof skin.
Park River Two-Way & Upfit LLC
WO-26-1187
ROUTES, CUT LIST, MOUNTS
SHEET 3 OF 4
Hockanum Valley RFCC, unit CSU-7
Scale: plan 5/8 in. = 1 ft
Issue 1, 10/08/2026
Prepared: ____________
Released: ____________

--- page 4 of 4 ---
INSTALL ORDER, SETTINGS AND TESTS
BEFORE ANY DRILLING (Monday 10/26)
1. [ ] Sheet 1 is signed in the release box. [ ] Customer change is signed. If either is missing, do
only: receive, photograph, pull liner, rack the equipment.
2. [ ] Measure grade to roof skin at the AIR hole, X 65. Scantic has 121-1/2 in. at normal tire
pressure. Over 122 in., stop: AIR would not leave 4 in. under the door.
3. [ ] Measure bows from inside. Each must be within 1/4 in. of 24, 48, 72 and so on.
4. [ ] Count free studs on NB-1. You need nine for radios and units, one for the two relay coils and
one for F-2N.
ORDER OF WORK
1. Liner down. Snap centerline, mark H3 to H10 and have the second person re-measure every one.
Drill, deburr, seal.
2. Cap EX-1. Fit NMO-B in EX-2 and on FB-1.
3. Run and label C1 to C10 to sheet 3. Terminate at the radio end.
4. Cut whips. Cut long, trim on the analyzer: VHF-1 and VHF-2 at 155 MHz, MARINE at 156.8, AIR at
122.3 (start no longer than 23.6 in.), LOW tuned in place at 46.32 with the doors shut.
5. 12 V with the batteries disconnected: CB-2, F-2, F-2N, DB-2, relays, then W1 to W11, then ANL-H
and W2. Fit fuses last.
6. Rack radios with 2 in. clear behind the VM-50V fans. Rack router, satellite and time server.
7. Settings below, then tests. Liner up only after the tests pass.
SETTINGS
1. AIR: lock transmit for the whole set. The customer holds no license to transmit on it. Receive
works. Dual watch 121.500.
2. MARINE: transmit inhibit ON, all channels. Do NOT enter an MMSI. It can be entered once
only. Channel 16, dual watch 13.
3. VHF-1, VHF-2, LOW, UHF: check that every channel in the customer plan is loaded. Plan v1.4 (at
right) changes assignments only: MED 8 and VTAC14 are already in the radios.
4. STATE 800: State codeplug only. It will not transmit until it affiliates.
5. P2 key switch: key to VHF, only VHF-2 powers up. Key to MARINE, only MARINE powers up. Check
both ways.
IF SOMETHING DOES NOT FIT OR DOES NOT PASS
1. Do not move a hole more than 1/4 in., change an antenna, or add a filter. Write down what you
found, photograph it, leave that system off and carry on with the others.
2. A whip cut too short is scrap. One spare QW-VHF and one spare QW-UNI are on order for the job.
TEST RECORD
System
VSWR test points, MHz (whip cut at center)
Limit
VSWR read
Power at antenna, W (no
less than)
Read, W
Volts lost, battery to plug, keyed (0.50
max)
VHF-1
151.1375 / 155 / 159.4725
2.0 / 1.5 / 2.0
50 (35)
LOW
46.18 / 46.32 / 46.46
2.0
110 (78)
VHF-2
151.1375 / 155 / 159.4725
2.0 / 1.5 / 2.0
50 (35)
MARINE
156.45 / 156.8 / 157.1
2.0 / 1.5 / 2.0
analyzer only
transmit locked
UHF
458.2125 / 463 / 468.175
2.0 / 1.5 / 2.0
45 (32)
AIR
121.5 / 122.3 / 123.1
2.0 / 1.5 / 2.0
analyzer only
transmit locked
STATE 800
806.0125 / 807.5125 / 808.8625
2.0 / 1.5 / 2.0
35 (25)
Read volts with the radio keyed and the other three positions keyed at the same time: battery posts to radio plug, positive plus negative. Powers are radio rating and, in brackets, 1.5 dB below it.
DESENSE. Key the radio across the top. Write the loss in 12 dB SINAD sensitivity, in dB, for the radio down the side. Under 3 dB passes.
Listening
VHF-1
LOW
VHF-2
MARINE
UHF
AIR
STATE 800
VHF-1
locked
locked
LOW
locked
locked
VHF-2
locked
MARINE
locked
UHF
locked
AIR
locked
STATE 800
locked
locked
Gray: same operator, one microphone or one key switch, never both. "locked": no transmit until the license is in hand, then test. Run the matrix on the channels below for incidents A, B and D, the closest VHF pairs. Also
key two at once: A, VHF-1 and UHF together, listen on marine 16 and 13. C, VHF-1 and UHF together, listen on VTAC14. B, VHF-1 alone, listen on MED 8.
CHANNELS TO TEST ON, plan v1.4 (changed from v1.3 in bold)
Incident
VHF-1
LOW
VHF-2
MARINE
UHF
AIR
STATE 800
A River rescue
HV OPS 3
LB 1
off
16, watch 13
MED 8
123.100
SP TAC 2
B Hazmat, highway
HV FG 2
LB 1
VCALL10
off
MED 8
123.025
SP HAZ 1
C Structure fire
VFIRE22
LB 1
VTAC14
off
MED 8
123.025
ST FIRE 1
D Brush fire
VFIRE24
LB 1
VTAC11
off
MED 8
122.900
DEEP 4
E Planned event
HV FG 3
LB 1
VTAC14
off
UTAC41
123.025
ST EVENT 2
F Dispatch outage
HV DISP
LB 2
VTAC13
off
UCALL40
121.500
ST FIRE 1
SATELLITE, ROUTER, TIME: locked 30 minutes, outdoors, with each transmitter keyed in turn
Unit
Start
End
Dropped out? When, and which radio was keyed
SAT
BROADBAND
TIME
SAT is the one to watch. The forward A/C covers part of its view to the rear, and STATE 800 is the radio most likely to
disturb it. File this sheet, the sweep plots and photographs under WO-26-1187.
Park River Two-Way & Upfit LLC
WO-26-1187
INSTALL ORDER AND TESTS
SHEET 4 OF 4
Hockanum Valley RFCC, unit CSU-7
Scale: none
Issue 1, 10/08/2026
Prepared: ____________
Released: ____________
```
