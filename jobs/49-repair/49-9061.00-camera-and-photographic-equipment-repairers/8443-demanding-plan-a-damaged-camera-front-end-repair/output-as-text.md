# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 0187\_note\_to\_Michelle.docx

[Open the file](output/0187_note_to_Michelle.docx) · Word document, 38 KB

**HSK-4 s/n 0187: front end repair**

To: Michelle Papadakis From: Jesse Shaw Date: March 12, 2026 For forwarding to Dana Harper

**0187 can be on the truck next to 0191.** It will be packed by 3:00 pm on Thursday the 26th. This depends on one thing: the new rings must be at Agua Fria by 3:00 pm on Wednesday the 18th. It is the only hard coat run that gets them back in time.

**Dana’s four points**

**1. Strip and re-black the plate: no.** The sensor sits on three coated pads on the back of this plate, and they may not be machined. Stripping and recoating would move them, and the focus with them. I will clean the plate and touch up the scuffs in black. It will look better, not new.

**2. Window from the drawer: yes.** It fits and there is no wait. It is a different glass from the original (fused silica), which on its own would shift the focus by 0.04 mm, four times what is allowed. The new ring is made to take that up.

**3. Two rings: yes, but not two the same.** The plate has to be faced down, so 0187 gets a thicker ring that fits no other camera. The one for the shelf is made to the original size for 0191. Each is marked.

**4. Packed by the end of Thursday the 26th: yes.** Infinity and the witness marks are set to the same 52.000 ±0.010 mm as 0191, and both cameras are read on the same bench on Wednesday the 25th.

**Where we leave the Hallberg drawings or manual**

|     | **Hallberg**                             | **What we do**                                                      | **Why**                                                                                     |
|-----|------------------------------------------|---------------------------------------------------------------------|---------------------------------------------------------------------------------------------|
| 1   | Seat A 24.000 ±0.010, hard coated        | Face to 23.850. Clear conversion coat on the seat and O-ring groove | Crash pressed it in. Manual allows down to 23.800. Hard coat would mean stripping the plate |
| 2   | Seat A flat within 0.008 all over        | Two dents stay, 3.8 and 4.4 mm across                               | Cutting them out goes below 23.800. Both are inside the manual’s dent limits                |
| 3   | Recess 3.1 deep, ring spigot 3.0         | Recess becomes 2.97, spigot 2.80                                    | Follows from item 1. Keeps 0.17 clearance                                                   |
| 4   | Holes H3, H4 tapped M3 in the plate      | Stainless M3 wire inserts                                           | Threads pulled out                                                                          |
| 5   | Pin D2 is 3 mm                           | 4 mm pin, plate and ring                                            | Hole is egg-shaped, 3 mm pin will not hold                                                  |
| 6   | Ring 12.000 ±0.010 thick                 | 12.231 ±0.010, for 0187 only                                        | A 12.000 ring would need 0.431 of shim. The limit is 0.40                                   |
| 7   | Rings in 6082-T6                         | Both rings in 6061-T651                                             | In stock with a cert, takes the same black hard coat                                        |
| 8   | Window N-BK7                             | Fused silica, same size, coated                                     | The only one in the drawer that fits                                                        |
| 9   | Manual 5.6: depth 52.751                 | 52.712 for this camera                                              | Follows from item 8. Goes on the build card for good                                        |
| 10  | Cowl holes 110 ±0.3 apart                | Leave at 110.34                                                     | Holes are round and unmarked, so made that way. The cowl screws have room                   |
| 11  | Manual 5.8: shock test T3 before release | Not done. Heavy lens test and a second collimator reading instead   | We have no shock rig that I know of. Its first shocks will be on the job                    |

Sizes in mm. Agua Fria comes to \$140: rings \$95, seat coating \$45. The \$185 strip and recoat is not ordered. **Item 11 is the one to think about.** If you can get time on a shock rig, Wednesday the 25th in the afternoon is free for it.

Items 1 to 11 approved: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_

## 0187\_repair\_plan.xlsx

[Open the file](output/0187_repair_plan.xlsx) · Excel workbook, 41 KB

**Sheet: Dispositions**

| DISPOSITIONS, HSK-4 s/n 0187, report IR-26-031 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Actuals are copied from the report. Millimetres. “Op” is the operation on sheet F-14. Position errors are worked out as 2 × the distance from true position (sheet Dents and holes). |   |   |   |   |   |   |   |   |   |
| Of 55 lines: 42 use as is, 9 rework, 3 replace, 1 for the record only. |   |   |   |   |   |   |   |   |   |
| Line | Part | Feature | Actual | 2nd reading / note | Requirement | In or out | Disposition | Reason | Op |
| 1 | Plate HB-4112 | Seat A, height above B | see sheet Seat A | 48 points<br>Pressed in on the lower left, metal thrown up round H3 and H4, two dents | 24.000 ±0.010. Repair limit 23.800 min | OUT | Rework | Face to 23.850 from pads B. That is 0.018 under the lowest point outside the dents (23.868) and 0.050 above the limit. Cutting the dents out would need less than 23.691, under the limit. The metal thrown up at H3 and H4 goes in the same cut. | 60 |
| 2 | Plate HB-4112 | Seat A, flatness | 0.355 | all points<br>Best fit not attempted | 0.008 | OUT | Rework | Comes right with line 1. Hold 0.005, because the carrier already uses 0.013 of the 0.015 allowed at the corners. | 60 |
| 3 | Plate HB-4112 | Pads B, flatness common zone | 0.003 |   | 0.005 common zone | IN | Use as is | Good. This is the reference for the whole front end. Manual 5.4: do not machine. Also the reason the plate is not stripped. | — |
| 4 | Plate HB-4112 | Pilot bore Ø60, two directions | 60.011 | 60.017 | Ø60 H7: 60.000–60.030 | IN | Use as is | Good in both directions. The new spigot is g6, so clearance is 0.021 to 0.046. Stripping would put this fit at risk. | — |
| 5 | Plate HB-4112 | Pilot bore, squareness to B | 0.011 |   | 0.02 | IN | Use as is | Good. Used as zero for all milling and turning of the plate. | — |
| 6 | Plate HB-4112 | Pilot bore bottom (shoulder), height above B | 20.88 | 20.879 / 20.880 / 20.881 | 3.1 +0.1/0 below A = 20.80–20.90 at A 24.000 | IN, but see reason | Use as is | Good today (3.12 deep). With A at 23.850 it is only 2.97 deep and a 3.0 spigot would touch bottom. Shoulder is not cut. The new ring spigot is 2.80, clearance 0.17 (0.10 needed). | 100 |
| 7 | Plate HB-4112 | O-ring groove inner dia. | 85.94 |   | Ø86 0/−0.1 | IN | Use as is | Good. Both walls are kept when the groove is deepened. | 70 |
| 8 | Plate HB-4112 | O-ring groove width | 2.04 |   | 2.0 +0.1/0 | IN | Use as is | Good. Two plunges with the 1.9 tool, limit 2.10. | 70 |
| 9 | Plate HB-4112 | O-ring groove floor, height above B | 22.88 | 22.878–22.883 | 1.10 ±0.05 below A | IN, but see reason | Rework | 1.12 deep from the old seat. From the new seat it would be 0.97 and the O-ring would be squeezed 35 % instead of 27 %. Cut to 1.10 from the new seat, floor 22.75. | 70 |
| 10 | Plate HB-4112 | Through bore Ø56 | 56.12 |   | Ø56 ±0.3 (ISO 2768-m) | IN | Use as is | Good. No function beyond clearance. | — |
| 11 | Plate HB-4112 | Base front face, height above B | 15.97 |   | 16.0 ±0.2 (24.0 − 8.0) | IN | Use as is | Good. The boss will be 7.88 high after the skim, still inside 8.0 ±0.2. | — |
| 12 | Plate HB-4112 | Overall length | 150.38 |   | 150 ±0.5 | IN | Use as is | Good. | — |
| 13 | Plate HB-4112 | Overall height | 130.21 |   | 130 ±0.5 | IN | Use as is | Good. | — |
| 14 | Plate HB-4112 | Cowl holes, long spacing | 110.34 | Holes round, no marks. 4× Ø4.52 | 110 ±0.3 (ISO 2768-m) | OUT by 0.04 | Use as is | Not damage: holes round, no marks, Ø4.52, so it was most likely made this way. Each hole is 0.17 off and an M4 screw has 0.26 per side. Nothing to repair. | — |
| 15 | Plate HB-4112 | Cowl holes, short spacing | 99.92 |   | 100 ±0.3 | IN | Use as is | Good. | — |
| 16 | Plate HB-4112 | Pocket length | 18.17 |   | 18.0 ±0.2 | IN | Use as is | Good. | — |
| 17 | Plate HB-4112 | Pocket depth | 5.08 |   | 5.0 ±0.1 | IN | Use as is | Good. | — |
| 18 | Plate HB-4112 | H1 position X / Y | 32.469 | 13.099 | 32.451 / 13.111, Ø0.10 | IN (Ø0.043) | Use as is | Good. | — |
| 19 | Plate HB-4112 | H2 position X / Y | 13.089 | 32.466 | 13.111 / 32.451, Ø0.10 | IN (Ø0.053) | Use as is | Good. | — |
| 20 | Plate HB-4112 | H3 position X / Y | -22.539 | 26.852 | −22.498 / 26.812, Ø0.10 | OUT (Ø0.116) | Rework | Pulled by the crash. The insert hole is put back at the true position. | 30 |
| 21 | Plate HB-4112 | H4 position X / Y | -32.485 | -13.089 | −32.451 / −13.111, Ø0.10 | IN (Ø0.081) | Rework | Position passes but the thread does not (line 27). The insert hole goes to the true position. | 30 |
| 22 | Plate HB-4112 | H5 position X / Y | -13.099 | -32.423 | −13.111 / −32.451, Ø0.10 | IN (Ø0.062) | Use as is | Good. | — |
| 23 | Plate HB-4112 | H6 position X / Y | 24.779 | -24.783 | 24.749 / −24.749, Ø0.10 | IN (Ø0.091) | Use as is | Good, close to the limit. Ring hole Ø3.4 has room. | — |
| 24 | Plate HB-4112 | H1 thread gauge M3-6H | GO runs in. NO-GO ½ turn | full thread 7.4 deep from original A | M3-6H, 7.0 deep min. NO-GO two turns at most | IN | Use as is | Thread good. 7.25 deep after the skim. | 70 |
| 25 | Plate HB-4112 | H2 thread gauge M3-6H | GO runs in. NO-GO 1 turn | full thread 7.3 deep from original A | as line 24 | IN | Use as is | Thread good. 7.15 deep after the skim. | 70 |
| 26 | Plate HB-4112 | H3 thread gauge M3-6H | GO loose. NO-GO runs full depth, threads pulled | drill depth 9.1 from original A | as line 24 | OUT | Rework | Threads pulled. Stainless wire insert M3 × 1.5D (4.5 long). The old drill depth leaves 8.95 from the new seat, enough. Fitted after Agua Fria, the acid attacks steel. | 30, 250 |
| 27 | Plate HB-4112 | H4 thread gauge M3-6H | GO loose. NO-GO runs full depth, threads pulled | drill depth 9.1 from original A | as line 24 | OUT | Rework | Same as H3. | 30, 250 |
| 28 | Plate HB-4112 | H5 thread gauge M3-6H | GO runs in. NO-GO 1½ turns then stops | full thread 7.4 deep from original A | as line 24 | IN | Use as is | NO-GO stops at 1½ turns. Two are allowed for a sound thread. No insert. 7.25 deep after the skim. | 70 |
| 29 | Plate HB-4112 | H6 thread gauge M3-6H | GO runs in. NO-GO does not start | full thread 7.5 deep from original A | as line 24 | IN | Use as is | Thread good. 7.35 deep after the skim. | 70 |
| 30 | Plate HB-4112 | D1 position X / Y | -4.867 | 34.654 | −4.871 / 34.659, Ø0.02 | IN (Ø0.013) | Use as is | Good. Used to set the rotation for D2, H3 and H4. | — |
| 31 | Plate HB-4112 | D2 position X / Y | 9.095 | -33.797 | 9.059 / −33.807, Ø0.02 | OUT (Ø0.076) | Rework | Moved by the bent pin. New hole at the true position. | 40 |
| 32 | Plate HB-4112 | D1 diameter, two directions | 3.006 | 3.004 | Ø3 H7: 3.000–3.010 | IN | Use as is | Good. New 3 m6 pin. | 270 |
| 33 | Plate HB-4112 | D2 diameter, two directions | 3.006 | 3.084<br>Long axis runs along the pitch circle. Pin was bent | Ø3 H7: 3.000–3.010 | OUT (3.084) | Rework | Will not hold a 3 mm pin. Manual: repair, do not fill. Ream Ø4 H7 at the true position, pin 4 m6×12. The egg reaches 1.58 from true centre, the new hole 2.00, so it cleans up. | 40, 270 |
| 34 | Mount HB-4113 | Lens seat to back face, at K1 / K2 / K3 / K4 | 7.994 | 7.993 / 7.995 / 7.994 / 7.994 | 8.000 ±0.010, limit 7.985–8.015 | IN | Use as is | Good, mean 7.994 (7.995 in 2013). In the stack. | 260 |
| 35 | Mount HB-4113 | Lens seat flatness | 0.003 |   | 0.005 | IN | Use as is | Good. | — |
| 36 | Mount HB-4113 | Lens seat parallel to back | 0.002 |   | 0.005 | IN | Use as is | Good. | — |
| 37 | Mount HB-4113 | Throat bore Ø54 | 54.019 | 54.021 | Ø54 H7: 54.000–54.030, limit 54.035 | IN | Use as is | Good. | — |
| 38 | Mount HB-4113 | Outside dia. Ø90 | 89.952 |   | Ø90 h9: 89.913–90.000 | IN | Use as is | Good. | — |
| 39 | Mount HB-4113 | K1 diameter | 3.42 |   | Ø3.4 +0.1/0 | IN | Use as is | Good. | — |
| 40 | Mount HB-4113 | K1 position X / Y | 40.04 | 0.03 | 40 / 0, Ø0.15 at 3.40 (MMC) | IN (Ø0.100) | Use as is | Good. Allowed 0.15 + 0.02 = 0.17. | — |
| 41 | Mount HB-4113 | K2 diameter | 3.41 |   | Ø3.4 +0.1/0 | IN | Use as is | Good. | — |
| 42 | Mount HB-4113 | K2 position X / Y | -0.07 | 40.032 | 0 / 40, Ø0.15 at 3.40 (MMC) | IN (Ø0.154) | Use as is | Over 0.15, but the hole is 0.01 larger than its smallest size and the drawing gives that back (circled M). Allowed 0.16. | — |
| 43 | Mount HB-4113 | K3 diameter | 3.47 |   | Ø3.4 +0.1/0 | IN | Use as is | Good. | — |
| 44 | Mount HB-4113 | K3 position X / Y | -39.92 | -0.06 | −40 / 0, Ø0.15 at 3.40 (MMC) | IN (Ø0.200) | Use as is | Same rule as K2. Hole is 0.07 larger, allowed 0.15 + 0.07 = 0.22. The mount is not repairable and does not need it. | — |
| 45 | Mount HB-4113 | K4 diameter | 3.43 |   | Ø3.4 +0.1/0 | IN | Use as is | Good. | — |
| 46 | Mount HB-4113 | K4 position X / Y | 0.021 | -40.015 | 0 / −40, Ø0.15 at 3.40 (MMC) | IN (Ø0.052) | Use as is | Good. Allowed 0.18. | — |
| 47 | Mount HB-4113 | Pin hole P diameter | 2.507 |   | Ø2.5 H7: 2.500–2.510 | IN | Use as is | Good. New 2.5 m6×8 pin. | 280 |
| 48 | Carrier HB-4114 | Pads to image plane, UL / UR / LR / LL | 8.437 | 8.431 / 8.439 / 8.444 / 8.434<br>True depth, already corrected for looking through the cover glass | 8.451 ±0.030, limit 8.421–8.481. Corners within 0.015 | IN | Use as is | Mean 8.437 (8.438 in 2013), corners 0.013 apart. It is a true depth, so no glass correction is added to it. Only 0.002 of corner margin is left, so the other seats are held to 0.005. | 260, 290 |
| 49 | Carrier HB-4114 | Pads, flatness | 0.004 |   | No figure on the drawing | — | Use as is | 0.004 is in line with the plate pads (0.005). Wipe clean before assembly. | 280 |
| 50 | Carrier HB-4114 | Window cell depth | 1.62 |   | 1.60 +0.05/0 | IN | Use as is | Good. Takes 1.50 glass plus cushion. A 2.00 window (W-5) would stand out of it. | 220 |
| 51 | Carrier HB-4114 | Window cell length / width | 44.25 | 34.24 | 44.2 +0.1/0 / 34.2 +0.1/0 | IN | Use as is | Good. Window 44.0 × 34.0 fits. | 220 |
| 52 | Window HB-4114-09 | Condition | Cracked corner to corner, two chips | Glass dust cleaned off cover glass, cover glass good | Any crack: replace | OUT | Replace | Use W-2 from the optics drawer, the 1.501 piece. It is fused silica, not N-BK7, so it moves the image by 0.472 and not 0.511. The depth for this camera becomes 52.712 and the new ring takes it up. | 220 |
| 53 | Ring HB-4111 | Condition | Broken through holes a and f, piece between them in three bits |   | Any crack: replace | OUT | Replace | New ring SK-0187-2, for 0187 only, 12.231 thick. A 12.000 ring would need 0.431 of shim and 0.40 is the most allowed. Broken at a and f, which sit over H3 and H4. Keep the pieces until pack-out. | 90–160 |
| 54 | Ring HB-4111 | Thickness, largest piece | 12.003 |   | 12.000 ±0.010 | IN | Record | Agrees with the build card (12.004). Not used in the new stack. | — |
| 55 | Hardware | Screws, pins, O-ring | 4 of 6 ring screws bent, both 3 mm pins bent | Bagged with unit | New pins and O-ring at every assembly | OUT | Replace | All of it new: six M3×14, four M3×10, three M3×8, pins 3×12, 4×12 and 2.5×8, one O-ring 85×1.5. All in stock. The two straight ring screws go too. | 270, 280 |

**Sheet: Depth stack**

| DEPTH STACK, HSK-4 s/n 0187 |   |   |   |   |
|---|---|---|---|---|
| Lens seat to image plane. Millimetres, all parts at 20 ±1 °C. The formulas are live. Yellow cells are to be filled in as the work goes. |   |   |   |   |
| A. Glass: how far each piece moves the image back.  Shift = t × (1 − 1/n) |   |   |   |   |
|   |   | Value | Tolerance | Arithmetic and source |
| A1 | Window as drawn, N-BK7, 1.50, n 1.5168 | 0.5111 | ±0.02 glass | 1.50 × (1 − 1/1.5168). HB-4114 |
| A2 | Sensor cover glass, D263T, 0.70, n 1.5230 | 0.2404 |   | 0.70 × (1 − 1/1.5230). Stays in the camera |
| A3 | Depth as drawn | 52.7515 | ±0.010 | 52.000 + A1 + A2. The manual prints 52.751 |
| A4 | Window W-2, fused silica, 1.501, n 1.4585 | 0.4719 |   | 1.501 × (1 − 1/1.4585). Index of fused silica at 588 nm from the glass tables. Thickness from the drawer note, measured again at op 220 |
| A5 | DEPTH FOR THIS CAMERA | 52.712 | ±0.010 | 52.000 + A4 + A2. Use this, not 52.751 |
| A6 | What it costs to miss this | 0.0395 |   | A3 − A5. Four times the ±0.010 allowed. The focus would be off by this much on every lens |
| B. Does the arithmetic agree with the 2013 build cards? |   |   |   |   |
|   |   | 0187 | 0191 | Arithmetic and source |
| B1 | Mount | 7.995 | 8.002 | Build card |
| B2 | Ring | 12.004 | 11.998 | Build card |
| B3 | Plate | 23.998 | 24.003 | Build card |
| B4 | Carrier, pads to image plane | 8.438 | 8.446 | Build card |
| B5 | Shims | 0.32 | 0.3 | 0.12 + 0.20 and 0.10 + 0.20 |
| B6 | Sum | 52.755 | 52.749 | B1 to B5 |
| B7 | Flange focal distance worked out | 52.0035 | 51.9975 | 52.000 + sum − A3 |
| B8 | Collimator in 2013 | 52.003 | 51.999 | Build card. Agrees within 0.002, so the method holds. 0191 read 51.999 again in November 2025 |
| C. Why the ring cannot be 12.000 again |   |   |   |   |
|   |   | Value | Tolerance | Arithmetic and source |
| C1 | Mount + 12.000 ring + plate 23.850 + carrier | 52.281 |   | 7.994 + 12.000 + 23.850 + 8.437 |
| C2 | Shim it would need | 0.431 | 0.10 to 0.40 | A5 − C1. Over 0.40, not allowed. Two 0.20 shims still leave it 0.031 short |
| D. The plan for 0187 |   |   |   |   |
|   |   | Value | Tolerance | Arithmetic and source |
| D1 | Mount HB-4113, existing | 7.994 | measured | Report line 34, mean of four |
| D2 | Plate HB-4112, seat A to pads B after the skim | 23.85 | ±0.010 | Report line 1: lowest point outside the dents 23.868. Limit 23.800. Conversion coat adds nothing (under 0.001) |
| D3 | Carrier HB-4114, pads to image plane, existing | 8.437 | measured | Report line 48, mean of four corners. True depth, no glass correction added |
| D4 | Shim, one piece HB-4115-20 | 0.2 | ±0.003 | Chosen. One thick shim is better than two. Four in bin H16. Leaves room to go thinner (0.18, 0.16) or thicker (pairs) |
| D5 | RING SK-0187-2, AFTER coating | 12.231 | ±0.010 | A5 − D1 − D2 − D3 − D4  =  52.712 − 7.994 − 23.850 − 8.437 − 0.200 |
| D6 | Stack, lens seat to image plane | 52.712 | ±0.010 | 7.994 + 0.200 + 12.231 + 23.850 + 8.437 |
| D7 | Flange focal distance | 52 | ±0.010 | 52.000 + D6 − A5 |
| E. What Benjamin cuts the ring to |   |   |   |   |
|   |   | Value | Tolerance | Arithmetic and source |
| E1 | Growth from hard coat, both faces together | 0.04 | ±0.005 | 40 ±5 µm of coat, half of it outside the old surface: 0.020 per face, two faces |
| E2 | Ring thickness BEFORE coating, plan | 12.191 | ±0.005 | D5 − E1 |
| E3 | The number on the drawing | 36.041 |   | 52.712 − 7.994 − 8.437 − 0.200 − 0.040. Ring before coating = 36.041 − A |
| E4 | Seat A as it came out, from F-14 op 80 |   | op 80 | Fill in. Empty = plan value is used |
| E5 | CUT THE RING TO | 12.191 | ±0.005 | E3 − E4. Op 140 |
| E6 | Spare ring for 0191, before coating | 11.96 | ±0.005 | 12.000 − E1. 0191 has its full-height plate and its N-BK7 window, so its ring is to the Hallberg drawing |
| F. Shim choice after coating, op 260 |   |   |   |   |
|   |   | Value | Tolerance | Arithmetic and source |
| F1 | Ring as it came back |   | op 260 | Fill in, mean of eight |
| F2 | Seat A after conversion coat |   | op 260 | Fill in |
| F3 | Shim needed | 0.2 | 0.10 to 0.40 | A5 − D1 − D3 − F1 − F2. Uses the plan values while the yellow cells are empty |
| F4 | Shim to fit | 0.20 |   | Nearest stack we have, table below. “stop” = a part is wrong, see J. Shaw |
| F5 | Expected flange focal distance | 52 | ±0.010 | 52.000 − F3 + F4. Then confirmed on the collimator, op 290 |
|   | Shims in stock | Total | Off by | Stock on 12 March |
|   | 0.16 | 0.16 | 0.04 | 1 in H14 |
|   | 0.18 | 0.18 | 0.02 | 2 in H15 |
|   | 0.20 | 0.2 | 0 | 4 in H16 |
|   | 0.10 + 0.12 | 0.22 | 0.02 | 3 in H11, 2 in H12 |
|   | 0.12 + 0.12 | 0.24 | 0.04 | 2 in H12, uses both |
|   | 0.10 + 0.16 | 0.26 | 0.06 | 3 in H11, 1 in H14 |
|   | 0.10 + 0.18 | 0.28 | 0.08 | 3 in H11, 2 in H15 |
|   | 0.10 + 0.20 | 0.3 | 0.1 | 3 in H11, 4 in H16 |
| G. Fits that change with the stack |   |   |   |   |
|   |   | Value | Tolerance | Arithmetic and source |
| G1 | Pilot recess depth from the new seat | 2.97 |   | D2 − 20.880 (line 6). Was 3.12 |

… (19 more rows in the original file)

**Sheet: F-14 Operation sheet**

| ESTRELLA TEST IMAGING   OPERATION SHEET |   |   |   |   |   |   |   |   |   | Form ETI-F-14 rev 6 |
|---|---|---|---|---|---|---|---|---|---|---|
| Unit / s/n |   | HSK-4 s/n 0187 |   |   | Work order | (number not given, please enter) |   |   |   |   |
| Written by / date |   | J. Shaw / 12 Mar 2026 |   |   | Approved by / date | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_  (M. Papadakis) |   |   |   |   |
| Op | Part no. | Operation | Machine / set-up, located from | Size to hold, with tolerance | Tool or process | Check or hold point | By | Date | Est. h | Sign |
| 10 | — | Release the plan. Order from Agua Fria on AF-26-0388: item 2 (two rings, \$95) and item 4 (plate, brushed, \$45). Tell Kevin item 1 is not ordered. Send him SK-0187-4. | Office | — | — | HOLD. Plan signed by M. Papadakis before 7:00 Monday | J. Shaw | Fri 13 Mar | 0.5 |   |
| 15 | HB-4113-02, HB-4114-04, HB-4114 | Look at what the report does not list: PL lock ring, window frame and its cushion, M3 carrier threads in the back of the plate, flex connectors, cowl. Carrier stays in its antistatic box, window side down, away from the shop. | Bench, strap on | No cracks, lock ring runs free, threads pass GO | Gauge T09 | Anything bad goes to M. Papadakis the same day | J. Shaw | Mon 16 Mar | 0.75 |   |
| 20 | HB-4112 plate | 7:00. Wash in isopropanol. Make sure no pin, screw or steel is left in it. Wipe the three pads B clean. | Bench | Pads B: no chip, no dirt | Isopropanol, lint-free cloth. No alkaline cleaner, no stone | Compare with IR-26-031: pads flat 0.003 | B. Howard | Mon 16 Mar | 0.25 |   |
| 30 | HB-4112 plate | H3 and H4: open to drill 3.2, tap STI M3×0.5, plug tap then bottoming tap. Do NOT fit the inserts now. | Bridgeport. Pads B down on the clean table, clamps on the base face over the pads. Zero on pilot bore, rotation from D1 (X −4.867, Y +34.654) | H3 X −22.498 Y +26.812<br>H4 X −32.451 Y −13.111<br>position Ø0.10<br>Drill bottom not below 14.90 above B. Full STI thread to 17.35 above B or lower | Kit H41 | SK-0187-1 detail Y. Go to the table position, not to the old hole | B. Howard | Mon 16 Mar | 1 |   |
| 40 | HB-4112 plate | D2: plunge at the true position, then ream for a 4 mm pin. | Same setting as op 30 | Ø4 H7 (4.000–4.012)<br>X +9.059 Y −33.807, position Ø0.02<br>Floor 15.85 ±0.2 above B | End mill 3.8, reamer 4 H7 (T05) | Hole clean all round. Dowel 4 m6 will not drop in loose | B. Howard | Mon 16 Mar | 0.75 |   |
| 50 | HB-4112 plate | Set up on the faceplate. | Hardinge, faceplate. Pads B on the plate, three light clamps on the base face over the pads (▲ on the drawing) | Faceplate runs true within 0.002 at R38; light cut if not<br>Pilot bore true within 0.005 TIR | Indicator 0.001 | 0.02 feeler does not enter at any pad. Indicator moves 0.002 at most as each clamp goes down | B. Howard | Mon 16 Mar | 1 |   |
| 60 | HB-4112 plate | Face seat A, Ø100 to Ø60. First cut 0.06, then 0.05, 0.03, 0.01. Recut the 0.3×45° chamfer at the bore.<br>Dents 1 and 2 stay. | Same setting | BEFORE conversion coat: A to B 23.850 ±0.010<br>AFTER: same (film under 0.001)<br>Flat 0.005, parallel to B 0.005, Ra 0.8 | Sharp carbide for aluminium | If a spot other than the two dents is not clean: 0.010 more at a time, stop at 23.820. Do not chase the dents. Pads and Ø60 bore are not cut | B. Howard | Mon 16 Mar | 1 |   |
| 70 | HB-4112 plate | Deepen the O-ring groove from the new seat. Two plunges so both walls are kept. Break edges 0.2, also at H and D holes. Chase H1, H2, H5, H6 by hand. | Same setting, then bench | Depth 1.10 ±0.05 from new A (floor 22.75 above B)<br>Width 2.00–2.10, inner Ø85.94<br>Floor Ra 0.8 | Face grooving tool 1.9 (T12) | Nothing stands above the seat. Check depth before the clamps come off | B. Howard | Mon 16 Mar | 0.75 |   |
| 80 | HB-4112 plate | Measure seat A after one hour at 20 °C: 48 points as before, two dents, groove, D2, and the depth of D1 (6.1 at least).<br>A = \_\_\_\_\_\_\_\_\_\_ (mean of the points outside the dents)<br>Ring thickness before coating = 36.041 − A = \_\_\_\_\_\_\_\_\_\_ | Granite plate and CMM, on pads B | A 23.850 ±0.010 (23.820 at the lowest)<br>Flat and parallel 0.005; up to 0.008 passes, write it down | CMM, bore gauge, comparator | HOLD 1. Sign here before op 140. Benjamin goes on with ops 90–130 meanwhile | O. Rice | Mon 16 Mar | 0.75 |   |
| 90 | Both rings | Saw two blanks 108 mm (4¼ in) long from rack A4, 0.625 plate. Keep the rest as a spare blank until op 260. | Band saw | 108 × 114 × 15.9 | — | Alloy 6061-T651, cert in binder. Not A2 (2024), not A6 (held for 26-041) | B. Howard | Mon 16 Mar | 0.5 |   |
| 100 | Both rings | First side, ring 0187 first. In one setting: face F, spigot, root, bore, outside. | Hardinge, 4-jaw, grip 3.5 mm on the blank edge | BEFORE coating: spigot Ø59.937–59.945<br>Spigot length 0187: 2.80 0/−0.10; spare: 3.00 0/−0.10<br>Bore Ø55.09 ±0.04<br>Outside Ø97.96 ±0.20, 11.5 long<br>F flat 0.005<br>AFTER: 59.971–59.990, 55.00–55.10, 98.0 ±0.3 | Sharp carbide for aluminium | Mike the spigot at 20 °C. Square to F 0.015. Root R0.2 max | B. Howard | Mon 16 Mar | 2.5 |   |
| 110 | Both rings | Second side rough. Take off the square flange. | Hardinge, soft jaws bored to Ø97.96 with a step. Face F on the step | Leave 0.30 on the mount face:<br>0187: 12.49 ±0.05<br>spare: 12.26 ±0.05 | Carbide | Leave the chuck on the machine until op 140 is done | B. Howard | Tue 17 Mar | 1.5 |   |
| 120 | Both rings | From the mount side: a–f through with counterbore, k1–k4, p. Ream b and e to 3 H7 first and leave them so, they give the rotation for op 130. | Bridgeport, soft jaws, F down on parallels. Zero on the bore. Use the X MOUNT SIDE column | a–f Ø3.45 ±0.05 (b, e at op 130), counterbore Ø6.25 ±0.10<br>k M3-6H, p Ø2.5 H7<br>Depths above F, 0187 / spare:<br>counterbore floor 8.791 / 8.560<br>k thread 5.69 / 5.46, drill 4.19 / 3.96<br>p floor 7.19 / 6.96 | Drill no. 29 (3.45), ¼ in end mill (6.35 is in tolerance), M3 tap, reamer 2.5 H7 | Position a–f, k Ø0.10; p Ø0.02. If op 80 gives another A, move the 0187 depths by the same amount as the thickness | B. Howard | Tue 17 Mar | 3.5 |   |
| 130 | Both rings | From the spigot side: g and h. Then open b and e to 3.45. | Turn over. Zero on the bore, rotation from pins in b and e. Use the X SPIGOT SIDE column | g Ø3 H7, 6.0 deep<br>h: 0187 ring Ø4 H7, spare ring Ø3 H7, 6.0 deep<br>position Ø0.02 | Reamers 3 H7, 4 H7 | Stop and look at which ring is on the table before reaming h | B. Howard | Tue 17 Mar | 1.75 |   |
| 140 | Both rings | Finish the mount face. 0187 first. | Hardinge, same soft jaws, F on the step | BEFORE coating: 0187 = 36.041 − A, ±0.005 (12.191 at A = 23.850); spare 11.960 ±0.005<br>AFTER: 0187 = 36.081 − A, ±0.010 (12.231); spare 12.000 ±0.010<br>Parallel to F 0.005 | Sharp carbide | Needs A from op 80. Mike at four places at 20 °C | B. Howard | Wed 18 Mar | 1 |   |
| 150 | Both rings | Break edges R0.2, deburr, chamfer holes lightly. Engrave the spigot end face: 0187 ONLY / 0191 SPARE. Wash in isopropanol. | Bench | No burr on F or on the mount face | Scraper, engraver | Sharp edges chip in the hard coat | B. Howard | Wed 18 Mar | 0.75 |   |
| 160 | Both rings | Measure all before-coating sizes on SK-0187-2 and -3. Write them down. | Granite plate, CMM | Before column on the drawings | Micrometers, pin gauges, M3 GO/NO-GO | HOLD 2, done by 10:30. Nothing goes for coating unsigned | O. Rice | Wed 18 Mar | 0.5 |   |
| 170 | HB-4112 plate + 0187 ring | Try the ring on the plate, no O-ring. Pin gauges in D1 and D2, not dowels (they would not come out again). M3×14 by hand in H1, H2, H5, H6. | Bench | Ring goes down by hand and bears on A all round | Pin gauges Ø2.99 and Ø3.99, feeler | 0.02 feeler at four places does not enter. Mount and one 0.20 shim lie flat, pin hole P lines up | B. Howard | Wed 18 Mar | 0.5 |   |
| 180 | HB-4112 plate + rings | Soft plugs in H1–H6, D1, D2. Wrap plate and rings apart. Pack SK-0187-4 with them. | Bench | — | Plugs T14 | No steel in any part. Ready by 12:00. If the spare is not ready, 0187 goes alone | B. Howard | Wed 18 Mar | 0.5 |   |
| 190 | HB-4112 plate + rings | Drive to Agua Fria. Leave by 1:00, hand over by 2:00. | Finisher run | Their limit is 3:00 | — | ONE CHANCE. The next Type III run is Tue 24 Mar and comes back Thu 26 Mar at noon, too late | J. Shaw | Wed 18 Mar | 1 |   |
| 200 | Both rings | AGUA FRIA, quote item 2. Type III Class 2 black hard coat. Mask g, h, k1–k4, p. Rack inside b and e. Ready Mon 23 Mar at noon. | Agua Fria, Type III run | Coat 40 ±5 µm. Adds 0.020 per surface | MIL-PRF-8625 | SK-0187-4. Both rings on one rack | Agua Fria | Thu 19 Mar |   |   |
| 210 | HB-4112 plate | AGUA FRIA, quote item 4. Brush conversion coat on seat A, groove, dents, chamfer. Rest not touched. In the door since Wed, ready 3:00 pm. | Agua Fria, by hand | No change of size | MIL-DTL-5541 Type II Class 3 clear | Solvent wipe only. No strip, no etch, no dip. 8 plugs stay in | Agua Fria | Thu 19 Mar |   |   |
| 220 | HB-4114 carrier | Change the window. Use W-2, the 1.501 piece (fused silica). Clean nitrogen. Check cover glass against a lamp. | Clean room, strap on. Carrier in its box before and after | 44.0 × 34.0 × 1.50 in cell 44.25 × 34.24 × 1.62 | Frame HB-4114-04, no adhesive | Measure the glass again: 1.50 ±0.02. Both faces must look coated. Frame holds it, no rattle. NOT W-5 (2.00 thick) and not W-7 | J. Shaw | Thu 19 Mar | 1.5 |   |
| 230 | HB-4112 plate + rings | Fetch plate and rings after noon. | Finisher run | — | — | Look before leaving: even black, masked holes bare, no rack mark outside b and e, grey area all covered | J. Shaw | Mon 23 Mar | 1.5 |   |
| 240 | HB-4112 plate + rings | Plugs out. Wash in isopropanol, dry. Touch up scuffs on the outside of the plate with matt black pen. Not on A, B, the bore or the holes. Leave all parts in the clean room overnight. | Clean room | — | Matt black touch-up pen (buy one by then) | No lint or crumbs of plug in the blind holes | J. Shaw | Mon 23 Mar | 1 |   |
| 250 | HB-4112 plate | 7:00. Wire inserts in H3 and H4. Break off and take out the tangs. | Bench | Top coil 0.4–0.6 below A. Nothing above A | Inserts H40, tool from kit H41 | M3-6H: GO runs in, NO-GO two turns at most. Both tangs counted | B. Howard | Tue 24 Mar | 0.5 |   |
| 260 | All stack parts | Measure after coating: ring thickness (8 places), spigot, seat A, mount, shim. Put them in the yellow cells on sheet Depth stack. Read off the shim.<br>Shim = 52.712 − (mount + ring + plate + carrier) = \_\_\_\_\_\_\_\_ | Granite plate, 20 ±1 °C, parts there overnight | Ring 36.081 − A, ±0.010. Flat and parallel 0.005<br>Spigot Ø59.971–59.990<br>Shim expected: one 0.20 | CMM, micrometer | HOLD 3. If thickness is off, the shim takes it: sheet Depth stack, table F. If the spigot is over 59.990 but still goes down by hand, use it. Spare ring: tag with its thickness, to the shelf | O. Rice | Tue 24 Mar | 1.5 |   |
| 270 | HB-4112 plate + 0187 ring | New pins: 3×12 in D1, 4×12 in D2. New O-ring, light grease. Ring on. Six new M3×14, one small drop of threadlocker each, crosswise in two passes. | Clean room | 1.2 Nm | H20, H23, H31, H32. Torque driver | Ring goes down by hand. 0.02 feeler does not enter at four places. Screw heads below the ring face | J. Shaw | Tue 24 Mar | 1 |   |
| 280 | Front end | New 2.5×8 pin, shim, mount: four new M3×10, dry. Carrier: three new M3×8, dry. Plug in both flex cables. Cowl stays off. Stand overnight, 4 h is the minimum. | Clean room, strap on | Mount 1.2 Nm, carrier 1.0 Nm | H13–H16, H21, H22, H30 | Wipe pads B and carrier pads first. One shim, never more than two | J. Shaw | Tue 24 Mar | 1 |   |
| 290 | 0187 | Run at 1000 pictures/s for 30 minutes, port capped. Read the collimator at centre and four corners. Read 0191 on the same bench. | Collimator bench, zeroed on the 52.000 master, 20 ±0.5 °C | Centre 52.000 ±0.010<br>Corners within 0.015 of each other | Collimator, f 300 | HOLD 4. Reads high: thinner shim. Reads low: thicker. Change and read again. If the corners differ by more than 0.015, stop: it is a seat, not a shim. Tell M. Papadakis | O. Rice | Wed 25 Mar | 2.5 |   |
| 300 | 0187 | Focus at infinity with a lens of 2 kg or more, held and not held. Then lock the mount and carrier screws: one out at a time, one drop, back in. Seal the mount screws. | Bench | Mount 1.2 Nm, carrier 1.0 Nm | Medium threadlocker | No visible change of focus between held and not held | J. Shaw | Wed 25 Mar | 1 |   |
| 310 | 0187 | 8:00. Read the collimator again, centre and corners, after locking and lens loading. | Collimator bench, ours until 12:00 | As op 290. Change 0.005 at most | Collimator, f 300 | HOLD 5. T3 shock test is NOT done, see note item 11. M. Papadakis signs for it here | O. Rice | Thu 26 Mar | 1 |   |
| 320 | 0187 | Cowl on, four M4×8. Picture level against the cowl. One clip: no crack, no dust, no flare at the edge. Fill in the build card: all sizes, window, shim, 52.712, readings. | Bench | Cowl 2.0 Nm<br>Level within 0.2° | — | Build card: ring 0187 ONLY, D2 pin 4 mm, window fused silica | J. Shaw | Thu 26 Mar | 1.5 |   |
| 330 | 0187 | PACK OUT by 3:00 (limit 5:00), port capped, next to 0191. Copy of the build card in the case. Truck leaves Fri 27 Mar at 5:30 am. | Packing | — | — | HOLD. Release signature | J. Shaw | Thu 26 Mar | 1 |   |
| Ops are done in the order written. Nobody works past a hold point until it is signed. Sizes before and after finishing are both given. |   |   |   |   |   |   |   |   |   |   |
| Drawings: SK-0187-1 to -4. “BEFORE” and “AFTER” are before and after finishing. Orange: hold point. Blue: at Agua Fria. Hours at Agua Fria are theirs. |   |   |   |   |   |   |   |   |   |   |
| Benjamin, hours planned / hours he has (half an hour lunch taken off): |   |   |   |   |   |   |   |   |   |   |
|   |   | Mon 16 Mar | 7.75 of 8.00 |   |   |   |   |   |   |   |
|   |   | Tue 17 Mar | 6.75 of 8.00 |   |   |   |   |   |   |   |
|   |   | Wed 18 Mar | 2.75 of 5.00 |   |   |   |   |   |   |   |
|   |   | Tue 24 Mar | 0.50 of 8.00 |   |   |   |   |   |   |   |

**Sheet: Sizes before and after**

| SIZES BEFORE AND AFTER FINISHING |   |   |   |   |
|---|---|---|---|---|
| Agua Fria does not measure to our drawings. These sizes are ours. Hard coat 40 ±5 µm, half of it growth: 0.0175 to 0.0225 per surface. |   |   |   |   |
| Feature | Cut to (before) | After finishing | Hallberg drawing | How |
| RING 0187, SK-0187-2 |   |   |   |   |
| Thickness | 36.041 − A ±0.005 (12.191) | 36.081 − A ±0.010 (12.231) | 12.000 ±0.010 | Two coated faces: + 0.040 ±0.005 |
| Spigot diameter | 59.937–59.945 | 59.972–59.990 | Ø60 g6: 59.971–59.990 | + 0.035 to + 0.045 on diameter |
| Spigot length | 2.80 0/−0.10 | 2.80 0/−0.10 | 3.0 0/−0.1 | Both faces grow the same way, no change |
| Bore | 55.05–55.13 | 55.005–55.095 | Ø55 +0.1/0 | − 0.035 to − 0.045 |
| Outside | 97.96 ±0.20 | 98.00 ±0.21 | Ø98 ±0.3 | + 0.040 |
| Holes a–f / counterbore | 3.45 ±0.05 / 6.25 ±0.10 | 3.41 ±0.06 / 6.21 ±0.11 | Ø3.4 / Ø6.2 | − 0.040. Counterbore depth 3.40 ±0.10 does not change |
| Holes g / h | 3 H7 / 4 H7 | same | 3 H7 / 3 H7 | Masked. h is larger to suit D2 |
| Holes k, p | M3-6H, 2.5 H7 | same | same | Masked |
| SPARE RING 0191, SK-0187-3 |   |   |   |   |
| Thickness | 11.960 ±0.005 | 12.000 ±0.010 | 12.000 ±0.010 | + 0.040 ±0.005 |
| Spigot length | 3.00 0/−0.10 | 3.00 0/−0.10 | 3.0 0/−0.1 | No change |
| Hole h | 3 H7 | same | 3 H7 | Masked |
| All other sizes | as ring 0187 | as ring 0187 | as ring 0187 |   |
| PLATE, SK-0187-1 |   |   |   |   |
| Seat A to pads B | 23.850 ±0.010 | 23.850 ±0.010 | 24.000 ±0.010 | Conversion coat is under 0.001 and is not counted |
| O-ring groove depth / floor above B | 1.10 ±0.05 / 22.75 | same | 1.10 ±0.05 | From the new seat |
| D2 | Ø4 H7 | same | Ø3 H7 | Plugged |
| H3, H4 | STI M3×0.5 | M3-6H in the insert | M3-6H | Plugged. Insert after finishing |
| Pads B, bore Ø60 | not cut | not finished | hard coat | Old black hard coat stays |

**Sheet: Seat A check**

| SEAT A, 48 POINTS AGAINST THE NEW SEAT HEIGHT |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| New seat | 23.85 | Lowest outside the dents |   |   | 23.868 |   |
|   |   | Cut there |   |   | 0.018 |   |
|   |   | Points that do not clean up (the two dents) |   |   | 2 |   |
| Point | Angle ° | Radius | Height above B | Cut at new seat | Result | Remark in report |
| 1 | 0 | 32 | 24 | 0.15 | cleans up |   |
| 2 | 22.5 | 32 | 24.001 | 0.151 | cleans up |   |
| 3 | 45 | 32 | 24.002 | 0.152 | cleans up |   |
| 4 | 67.5 | 32 | 24.001 | 0.151 | cleans up |   |
| 5 | 90 | 32 | 23.998 | 0.148 | cleans up |   |
| 6 | 112.5 | 32 | 24.001 | 0.151 | cleans up |   |
| 7 | 135 | 32 | 24.046 | 0.196 | cleans up | raised edge, H3 side |
| 8 | 157.5 | 32 | 23.955 | 0.105 | cleans up |   |
| 9 | 180 | 32 | 23.918 | 0.068 | cleans up |   |
| 10 | 202.5 | 32 | 24.031 | 0.181 | cleans up | raised edge, H4 side |
| 11 | 225 | 32 | 23.92 | 0.07 | cleans up |   |
| 12 | 247.5 | 32 | 23.963 | 0.113 | cleans up |   |
| 13 | 270 | 32 | 23.993 | 0.143 | cleans up |   |
| 14 | 292.5 | 32 | 24 | 0.15 | cleans up |   |
| 15 | 315 | 32 | 24 | 0.15 | cleans up |   |
| 16 | 337.5 | 32 | 24.003 | 0.153 | cleans up |   |
| 17 | 0 | 39.5 | 24.002 | 0.152 | cleans up |   |
| 18 | 22.5 | 39.5 | 24.002 | 0.152 | cleans up |   |
| 19 | 45 | 39.5 | 24.001 | 0.151 | cleans up |   |
| 20 | 67.5 | 39.5 | 24.004 | 0.154 | cleans up |   |
| 21 | 90 | 39.5 | 24.004 | 0.154 | cleans up |   |
| 22 | 112.5 | 39.5 | 24.002 | 0.152 | cleans up |   |
| 23 | 135 | 39.5 | 24.018 | 0.168 | cleans up | raised |
| 24 | 157.5 | 39.5 | 23.742 | -0.108 | stays low | in dent 1 |
| 25 | 180 | 39.5 | 23.904 | 0.054 | cleans up |   |
| 26 | 202.5 | 39.5 | 23.885 | 0.035 | cleans up |   |
| 27 | 225 | 39.5 | 23.691 | -0.159 | stays low | in dent 2 |
| 28 | 247.5 | 39.5 | 23.959 | 0.109 | cleans up |   |
| 29 | 270 | 39.5 | 23.995 | 0.145 | cleans up |   |
| 30 | 292.5 | 39.5 | 24.004 | 0.154 | cleans up |   |
| 31 | 315 | 39.5 | 24.001 | 0.151 | cleans up |   |
| 32 | 337.5 | 39.5 | 24.001 | 0.151 | cleans up |   |
| 33 | 0 | 47 | 24.004 | 0.154 | cleans up |   |
| 34 | 22.5 | 47 | 24 | 0.15 | cleans up |   |
| 35 | 45 | 47 | 24.002 | 0.152 | cleans up |   |
| 36 | 67.5 | 47 | 24 | 0.15 | cleans up |   |
| 37 | 90 | 47 | 23.999 | 0.149 | cleans up |   |
| 38 | 112.5 | 47 | 23.999 | 0.149 | cleans up |   |
| 39 | 135 | 47 | 23.988 | 0.138 | cleans up |   |
| 40 | 157.5 | 47 | 23.943 | 0.093 | cleans up |   |
| 41 | 180 | 47 | 23.891 | 0.041 | cleans up |   |
| 42 | 202.5 | 47 | 23.868 | 0.018 | cleans up |   |
| 43 | 225 | 47 | 23.899 | 0.049 | cleans up |   |
| 44 | 247.5 | 47 | 23.952 | 0.102 | cleans up |   |
| 45 | 270 | 47 | 23.995 | 0.145 | cleans up |   |
| 46 | 292.5 | 47 | 24.002 | 0.152 | cleans up |   |
| 47 | 315 | 47 | 24.003 | 0.153 | cleans up |   |
| 48 | 337.5 | 47 | 23.999 | 0.149 | cleans up |   |

**Sheet: Dents and holes**

| DENTS AND HOLE POSITIONS |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Dents (third sheet of the report) |   |   |   |   |   |   |   |   |   |
| Dent | At | Across / lowest | Depth left at A = 23.850 | Nearest groove wall | Nearest hole edge | Limit (manual 5.4) | Disposition | Reason | Op |
| 1 | 157.5°, R39.5 | 3.8 / 23.742 | 0.108 | 1.57 | 14.5 | two at most, 5 across, clear of groove, 3 from holes | Use as is | Inside every manual limit. Leave it. Not filled and not chased. The metal round it is cut flush with the seat. | 60 |
| 2 | 225°, R39.5 | 4.4 / 23.691 | 0.159 | 1.27 | 11.5 | two at most, 5 across, clear of groove, 3 from holes | Use as is | Inside every manual limit. Leave it. Not filled and not chased. The metal round it is cut flush with the seat. | 60 |
| Hole position check |   |   |   |   |   |   |   |   |   |
| Hole | Part | True X | True Y | Measured X | Measured Y | Position Ø | Allowed Ø | How | Result |
| H1 | Plate | 32.4514 | 13.1112 | 32.469 | 13.099 | 0.0428 | 0.1 | Angle 22°, radius 35. Tolerance fixed. | in |
| H2 | Plate | 13.1112 | 32.4514 | 13.089 | 32.466 | 0.0532 | 0.1 | Angle 68°, radius 35. Tolerance fixed. | in |
| H3 | Plate | -22.4976 | 26.8116 | -22.539 | 26.852 | 0.1158 | 0.1 | Angle 130°, radius 35. Tolerance fixed. | OUT |
| H4 | Plate | -32.4514 | -13.1112 | -32.485 | -13.089 | 0.0805 | 0.1 | Angle 202°, radius 35. Tolerance fixed. | in |
| H5 | Plate | -13.1112 | -32.4514 | -13.099 | -32.423 | 0.0619 | 0.1 | Angle 248°, radius 35. Tolerance fixed. | in |
| H6 | Plate | 24.7487 | -24.7487 | 24.779 | -24.783 | 0.0914 | 0.1 | Angle 315°, radius 35. Tolerance fixed. | in |
| D1 | Plate | -4.8711 | 34.6594 | -4.867 | 34.654 | 0.0135 | 0.02 | Angle 98°, radius 35. Tolerance fixed. | in |
| D2 | Plate | 9.0587 | -33.8074 | 9.095 | -33.797 | 0.0756 | 0.02 | Angle 285°, radius 35. Tolerance fixed. | OUT |
| K1 | Mount | 40 | 0 | 40.04 | 0.03 | 0.1 | 0.17 | Angle 0°, radius 40. 0.15 + hole size − 3.40 (MMC) | in |
| K2 | Mount | 0 | 40 | -0.07 | 40.032 | 0.1539 | 0.16 | Angle 90°, radius 40. 0.15 + hole size − 3.40 (MMC) | in |
| K3 | Mount | -40 | 0 | -39.92 | -0.06 | 0.2 | 0.22 | Angle 180°, radius 40. 0.15 + hole size − 3.40 (MMC) | in |
| K4 | Mount | -0 | -40 | 0.021 | -40.015 | 0.0516 | 0.18 | Angle 270°, radius 40. 0.15 + hole size − 3.40 (MMC) | in |

**Sheet: Assumptions**

| WHAT I ASSUMED |   |   |
|---|---|---|
| No. | Assumed | If it is wrong |
| 1 | Half the hard coat thickness is growth (0.020 per surface at 40 µm). Usual for Type III on 6061. The quote does not say. | Ring thickness: the shim takes it. Spigot: measured at op 260, 0.021 clearance in hand at the tight end. |
| 2 | Index of fused silica 1.4585 (glass tables, 588 nm). Cover glass is 0.70 as drawn, it was not measured. | 0.02 on the cover glass moves focus 0.007. The collimator at op 290 shows the true figure and the shim corrects it. |
| 3 | W-2 is coated on both faces. The drawer note does not say. | Seen at op 220 by reflection. If a face is bare, M. Papadakis hears it before the window goes in. |
| 4 | Window frame HB-4114-04, its cushion, the PL lock ring, carrier threads and cowl are good. The report does not mention them. | Looked at on Monday, op 15, a week before they are needed. |
| 5 | The M3 threads for the carrier are in the back of the plate, at the pads. They are not on HB-4112. | Op 15. No work planned on them. |
| 6 | Pads B sit on Ø76 at 90°, 210°, 330°. Scaled from the drawing, it gives no figure. | Benjamin sees the pads when he puts the plate down. Clamps go over them. |
| 7 | D1 is 8.0 deep as drawn. It was not measured. | It needs 6.1 at least from the new seat, or the 12 mm pin stands out too far for the ring. Measured at op 80. If it is less, shorten the pin. |
| 8 | A NO-GO gauge may enter two turns in a sound thread (ISO 1502). | Only H5 is near it, at 1½ turns. |
| 9 | J. Shaw does assembly and the finisher runs, O. Rice measures and runs the collimator. The calendar gives hours for Benjamin only. | Change the names on F-14. The dates stay. |
| 10 | Half an hour of lunch in Benjamin’s day. Hours per operation are my estimates. | Monday is full, 15 minutes spare. Tuesday has 1.25 h and Wednesday 2.25 h before noon, so rings can run over from Monday. |
| 11 | Agua Fria is under an hour away. Wednesday’s plate waits there overnight for the 10:00 am cut-off on Thursday. | Both parts are then ready well before Monday’s pick-up. |
| 12 | 0191 is in the building on Wed 25 March so both cameras can be read on one bench. | Without it, 0187 is compared with the 51.999 on its card. |
| 13 | The 300 mm lens sent to Burbank is not in this plan. Any lens of 2 kg or more serves for op 300. | Marks are right if the flange distance is right. |
| 14 | A 3.8 mm end mill and a matt black touch-up pen can be had. They are not on the stock list. | 3.7 or 3.9 does as well. The pen is needed by Mon 23 March. |
| 15 | We have no shock rig. None is on the machine list. | If there is one, run T3 (10 pulses) on Wed 25 March after op 300, then op 310 as written. Item 11 of the note falls away. |
| 16 | The work order number was not given. | Please enter it on F-14. |

## 0187\_shop\_drawings\_SK-0187.pdf

[Open the file](output/0187_shop_drawings_SK-0187.pdf) · PDF, 81 KB

```
--- page 1 of 4 ---
ESTRELLA TEST IMAGING
Camera HSK-4 s/n 0187   IR-26-031
Title
Front plate, rework (not a new part)
Part
HB-4112 rev D, s/n 0187
Scale
1:1, details 5:1
Material
EN AW-6082-T6 (existing part)
Units / general tolerance
mm / ISO 2768-mK
Finish
Seat A: clear conversion coat. Rest of plate: leave
Drawing no.  /  sheet
SK-0187-1   1 of 4
Do not scale. Sheet size 11 × 17 in. Angles counter-clockwise from 3 o’clock in the view they are given for.
Dated 12 Mar 2026
Approved (M. Papadakis):
H1
H2
H3
H4
H5
H6
D1
D2
Dent 1 stays
Dent 2 stays
H3, H4: insert, detail Y
D2: Ø4 H7, detail Z
▲ Clamp here, 3 places, on the base face. Dashed circles are the pads B on the back, on Ø76 (scaled off HB-4112).
Dents after the skim: centres R39.5 at 157.5° and 225°, at most 3.8 and 4.4 across, 1.2 clear of the groove, 11 clear of any hole.
Seen from the lens side (same view as HB-4112)
110.34 as measured, leave
Section, 1:1
23.850 ±0.010
A
B
C
0.005 B
0.005
Ra 0.8
20.88
shoulder, existing, do not cut
3 pads,
do not cut
old A
1.10 ±0.05
2.00 to 2.10
floor Ra 0.8
W  O-ring groove 5:1
Inner wall Ø85.94 existing (86 0/−0.1).
Floor is 22.75 above B, was 22.88. Two
plunges, walls kept, no step over 0.02.
2.97 result
0.3×45°, recut
X  Pilot recess 5:1
Bore Ø60.011/60.017 and shoulder are good.
Do not touch them. The short ring spigot
gives the clearance.
6.5 min full STI
8.95 max
0.4–0.6
Y  H3, H4 wire insert 4:1
Drill 3.2, tap STI M3×0.5. Insert 1.5D (4.5 long), bin H40.
Insert goes in AFTER the finisher, op 250. Tang out.
Ø4 H7 (4.000–4.012)
8.0 ±0.2
Z  D2, oversize pin 4:1
Plunge 3.8 end mill at the table position, then
ream 4 H7. Do not follow the egg.
Hole
Angle
X
Y
Make it
H1
22°
+32.451
+13.111
leave
H2
68°
+13.111
+32.451
leave
H3
130°
−22.498
+26.812
M3 insert, detail Y
H4
202°
−32.451
−13.111
M3 insert, detail Y
H5
248°
−13.111
−32.451
leave
H6
315°
+24.749
−24.749
leave
D1
98°
−4.871
+34.659
leave (Ø3.004–3.006)
D2
285°
+9.059
−33.807
Ø4 H7, detail Z
Zero = pilot bore. Set rotation so that D1 reads X −4.867, Y +34.654.
H3, H4
Ø0.10 B C
D2
Ø0.02 B C
Notes
1. Work to F-14 ops 20–80. Mill H3, H4 and D2 first, face seat A last.
2. Locate on the three pads B only. 0.02 feeler must not enter at any pad. Indicator on the
plate may not move more than 0.002 when the clamps go down.
3. Pads B, bore Ø60 and its shoulder stay as they are. No stone, no cloth.
4. Face seat A to 23.850. Two dents stay. They will be about 0.11 and 0.16 deep. No metal
may stand above the seat.
5. Islands of old black coat flush with the seat on the lower left are all right. Loose coat is not,
pick it out.
6. If any spot other than the two dents has not cleaned up, go down in steps of 0.010. Stop at
23.820. Never below. Groove, detail W, follows the seat.
7. Write the seat height A that comes out on F-14 op 80. The ring thickness is worked out
from it.
8. Break sharp edges 0.2, also at H and D holes. Chase H1, H2, H5, H6 clean with an M3 tap
by hand.
9. No steel in the plate when it leaves for Agua Fria.

--- page 2 of 4 ---
ESTRELLA TEST IMAGING
Camera HSK-4 s/n 0187   IR-26-031
Title
Intermediate ring, thick, 0187 only
Part
HB-4111 modified, make 1
Scale
1.45:1 and 4:1
Material
6061-T651 plate, rack A4 (0.625 in, cert in binder)
Units / general tolerance
mm / ISO 2768-mK
Finish
Hard anodise 40 ±5 µm black, MIL-PRF-8625 Type III Cl 2
Drawing no.  /  sheet
SK-0187-2   2 of 4
Do not scale. Sheet size 11 × 17 in. Angles counter-clockwise from 3 o’clock in the view they are given for.
Dated 12 Mar 2026
Approved (M. Papadakis):
a
b
c
d
e
f
g
h
k1
k2
k3
k4
p
Seen from the SPIGOT side, as HB-4111. The mount side is the mirror image.
h: Ø4 H7 on this ring only
Engrave on the spigot end face,
before coating, 2 high:
0187 ONLY
Ø97.96 ±0.20
Ø55.09 ±0.04
Ø59.941 ±0.004
Ø0.015 F
G
12.191 ±0.005
F
0.005
0.005 F
mount
side
plate side
All sizes on the views
are BEFORE coating
Ø6.25 ±0.10
Ø3.45 ±0.05
3.40 ±0.10
2.80 0/−0.10
0.3×45°
corner R0.2 max
Holes a–f, 4:1
F
drill 8.0
M3 6.5
k1–k4
5.0 ±0.1
p  Ø2.5 H7
6.0 ±0.2
g  Ø3 H7
6.0 ±0.2
h  Ø4 H7
Blind holes, 4:1. They are masked, not coated
mount side
face F
Hole
Angle*
X spigot side
X mount side
Y
PCD
a
50°
+22.498
−22.498
+26.812
Ø70
b
112°
−13.111
+13.111
+32.451
Ø70
c
158°
−32.451
+32.451
+13.111
Ø70
d
225°
−24.749
+24.749
−24.749
Ø70
e
292°
+13.111
−13.111
−32.451
Ø70
f
338°
+32.451
−32.451
−13.111
Ø70
g
82°
+4.871
−4.871
+34.659
Ø70
h
255°
−9.059
+9.059
−33.807
Ø70
k1
0°
+40.000
−40.000
0.000
Ø80
k2
90°
0.000
0.000
+40.000
Ø80
k3
180°
−40.000
+40.000
0.000
Ø80
k4
270°
0.000
0.000
−40.000
Ø80
p
144°
−32.361
+32.361
+23.511
Ø80
* counter-clockwise seen from the spigot side. Mill a–f, k, p from the mount side: use that X column.
a–f, k
Ø0.10 F G
g, h, p
Ø0.02 F G
Size
Machine to, before coating
After coating
Thickness, F to mount face
12.191 ±0.005 †
12.231 ±0.010 †
Spigot diameter
59.937–59.945
59.971–59.990 (60 g6)
Spigot length
2.80 0/−0.10
2.80 0/−0.10
Bore
55.05–55.13
55.00–55.10
Outside diameter
97.96 ±0.20
98.0 ±0.3
a–f through / counterbore
3.45 ±0.05 / 6.25 ±0.10
3.4 ±0.1 / 6.2 ±0.2
g, h, k, p
to size
same, masked
† Thickness follows the plate: before coating = 36.041 − A, from F-14 op 80
A measured
23.860
23.850
23.840
23.830
23.820
Machine to ±0.005
12.181
12.191
12.201
12.211
12.221
After coating ±0.010
12.221
12.231
12.241
12.251
12.261
Notes
1. Coating adds 0.020 to each surface, half of 40 µm. Depths and the spigot length do not change.
2. Face F, spigot, bore and outside in one setting. F is the stop for every later setting.
3. Break sharp edges R0.2. No burr on either face.
4. Depths are from the finished mount face. While 0.30 is still on that face, set them up from F:
counterbore floor 8.791, k thread 5.69, k drill 4.19, p floor 7.19 (for A = 23.850; change by the
same amount as the thickness).
5. For 0187 only. Too thick for any other camera.
6. Rack contact: inside through holes b and e only.

--- page 3 of 4 ---
ESTRELLA TEST IMAGING
Camera HSK-4 s/n 0187   IR-26-031
Title
Intermediate ring, spare for 0191
Part
HB-4111 rev C, make 1
Scale
1.45:1 and 4:1
Material
6061-T651 plate, rack A4 (0.625 in, cert in binder)
Units / general tolerance
mm / ISO 2768-mK
Finish
Hard anodise 40 ±5 µm black, MIL-PRF-8625 Type III Cl 2
Drawing no.  /  sheet
SK-0187-3   3 of 4
Do not scale. Sheet size 11 × 17 in. Angles counter-clockwise from 3 o’clock in the view they are given for.
Dated 12 Mar 2026
Approved (M. Papadakis):
a
b
c
d
e
f
g
h
k1
k2
k3
k4
p
Seen from the SPIGOT side, as HB-4111. The mount side is the mirror image.
Engrave on the spigot end face,
before coating, 2 high:
0191 SPARE
Ø97.96 ±0.20
Ø55.09 ±0.04
Ø59.941 ±0.004
Ø0.015 F
G
11.960 ±0.005
F
0.005
0.005 F
mount
side
plate side
All sizes on the views
are BEFORE coating
Ø6.25 ±0.10
Ø3.45 ±0.05
3.40 ±0.10
3.00 0/−0.10
0.3×45°
corner R0.2 max
Holes a–f, 4:1
F
drill 8.0
M3 6.5
k1–k4
5.0 ±0.1
p  Ø2.5 H7
6.0 ±0.2
g  Ø3 H7
6.0 ±0.2
h  Ø3 H7
Blind holes, 4:1. They are masked, not coated
mount side
face F
Hole
Angle*
X spigot side
X mount side
Y
PCD
a
50°
+22.498
−22.498
+26.812
Ø70
b
112°
−13.111
+13.111
+32.451
Ø70
c
158°
−32.451
+32.451
+13.111
Ø70
d
225°
−24.749
+24.749
−24.749
Ø70
e
292°
+13.111
−13.111
−32.451
Ø70
f
338°
+32.451
−32.451
−13.111
Ø70
g
82°
+4.871
−4.871
+34.659
Ø70
h
255°
−9.059
+9.059
−33.807
Ø70
k1
0°
+40.000
−40.000
0.000
Ø80
k2
90°
0.000
0.000
+40.000
Ø80
k3
180°
−40.000
+40.000
0.000
Ø80
k4
270°
0.000
0.000
−40.000
Ø80
p
144°
−32.361
+32.361
+23.511
Ø80
* counter-clockwise seen from the spigot side. Mill a–f, k, p from the mount side: use that X column.
a–f, k
Ø0.10 F G
g, h, p
Ø0.02 F G
Size
Machine to, before coating
After coating
Thickness, F to mount face
11.960 ±0.005
12.000 ±0.010
Spigot diameter
59.937–59.945
59.971–59.990 (60 g6)
Spigot length
3.00 0/−0.10
3.00 0/−0.10
Bore
55.05–55.13
55.00–55.10
Outside diameter
97.96 ±0.20
98.0 ±0.3
a–f through / counterbore
3.45 ±0.05 / 6.25 ±0.10
3.4 ±0.1 / 6.2 ±0.2
g, h, k, p
to size
same, masked
Notes
1. Same as Hallberg HB-4111 rev C except the alloy. For 0191 or any camera with a full-height
plate. Does NOT fit 0187.
2. Runs second at every step. If it is not ready by noon Wed 18 Mar, the 0187 ring leaves without
it.
3. Coating adds 0.020 to each surface, half of 40 µm. Depths and the spigot length do not change.
4. Face F, spigot, bore and outside in one setting. F is the stop for every later setting.
5. Break sharp edges R0.2. No burr on either face.
6. Depths are from the finished mount face. While 0.30 is still on that face, set them up from F:
counterbore floor 8.560, k thread 5.46, k drill 3.96, p floor 6.96.
7. Rack contact: inside through holes b and e only.

--- page 4 of 4 ---
ESTRELLA TEST IMAGING
Camera HSK-4 s/n 0187   IR-26-031
Title
Finishing: masking and racking
Part
Rings SK-0187-2, -3; plate HB-4112
Scale
rings 1:1
Material
Rings 6061-T651. Plate 6082-T6, already hard coated
Units / general tolerance
mm / ISO 2768-mK
Finish
See the two boxes. Quotation AF-26-0388, items 2 and 4
Drawing no.  /  sheet
SK-0187-4   4 of 4
Do not scale. Sheet size 11 × 17 in. Angles counter-clockwise from 3 o’clock in the view they are given for.
Dated 12 Mar 2026
Approved (M. Papadakis):
RINGS, 2 pieces. Quote item 2: Type III Class 2 black, 40 ±5 µm
a
b
c
d
e
f
g
h
Spigot side
a
b
c
d
e
f
k1
k2
k3
k4
p
Mount side
● mask, 7 blind holes: g, h on the spigot side, k1–k4 and p on the mount side.   ✕ rack here only: inside through holes b and e.
Everything else is coated, including the bore. Ring 0187 (marked 0187 ONLY): hole h is Ø4. Ring 0191: hole h is Ø3.
PLATE, 1 piece. Quote item 4: MIL-DTL-5541 Type II Class 3 clear, BRUSHED on one face
H1
H2
H3
H4
H5
H6
D1
D2
Grey = brush here only: seat A,
O-ring groove, the two dents and
the small chamfer at the bore.
No bare aluminium left on the grey.
● plug all 8 holes, H1–H6, D1, D2.
We send it with the plugs in.
Black hard coat stays on the rest. Pads
on the back and bore Ø60: no chemistry.
Instructions to Agua Fria Metal Finishing
1. Quote item 1 (strip and recoat the plate) is NOT ordered. Do not strip the plate.
2. Rings: in your door Wednesday 18 March by 3:00 pm, for the Thursday 19 March
Type III run. Pick-up Monday 23 March after noon.
3. Both rings on the same rack, same run. We need 40 ±5 µm. We have cut both
rings 0.020 small per side for the growth.
4. Rings are 6061-T651. They have no steel in them.
5. Plate: arrives with the rings on Wednesday. Brush it Thursday 19 March. Pick-up
Monday with the rings.
6. Plate: clean the grey face by solvent wipe. No alkaline cleaner, no etch, no dip, no
abrasive pad. The old black hard coat must not be attacked.
7. Brush, rinse and dry with the plugs in. Keep the seat face up and do not stack
anything on it.
8. If anything looks wrong, stop and phone Jesse Shaw at Estrella before you run it.
Sizes, for our own check
Before
After
Ring 0187, thickness
12.191 ±0.005
12.231 ±0.010
Ring 0191, thickness
11.960 ±0.005
12.000 ±0.010
Both rings, spigot
59.941 ±0.004
59.971–59.990
Plate, seat A above pads B
23.850 ±0.010
no change
0187 ring thickness moves with the plate, see SK-0187-2 †.
```
