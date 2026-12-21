# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TG-4200\_PCIe5\_loss\_budget.xlsx

[Open the file](output/TG-4200_PCIe5_loss_budget.xlsx) · Excel workbook, 57 KB

**Sheet: Start here**

| TG-4200 carrier with GE-C9: PCIe loss budget |   |
|---|---|
| Goes with the slides for the Tintic session on 2 April 2026. Tunde Cooper, Granary Embedded Systems. |   |
| How to use it |   |
| Try a change | Go to Try it. Pick a laminate at the top, type over a yellow length, read the margin and result on the same row. |
| Another laminate | Go to Materials, overwrite the three Trial rows, then pick Trial in Try it or in Results. |
| A new coupon | Paste the new lot over Coupon data, same columns. ML-9 loss per inch updates everywhere. |
| Colours |   |
| Yellow, blue text | An input you can change. |
| White | A formula or a fixed label. |
| Sheets |   |
| Results | The answer for all six channels: today, current laminate, alternate laminate, and what each needs. |
| Try it | Your experiments. Starts at the recommended build. |
| Channels | Lengths, layers, vias, connectors as routed, plus the bay link split by a retimer. |
| Materials | Loss per inch at 23 C and at the hottest board temperature. |
| Allowances | The TN-118 rev 2 table. |
| Stubs | Via stub lengths worked out from the JRC stackup. |
| Clock | Reference clock jitter with U15 and with a replacement. |
| Budget | Every line of every channel. |
| Other numbers | Throughput, bit errors, eye amplitude, panel price. |
| Coupon data | Laura's measurement and the two-length subtraction. |
| What I assumed |   |
| Today's result | Uses the GE-C9 module allowances at 16 GT/s. TN-118 gives no separate figures for GE-C7. |
| Trace loss | Coupon reading at exactly 4, 8 and 16 GHz, lot 2231, one coupon. Lot spread is in the TN-118 reserve. |
| Temperature | Trace loss rises in a straight line from 23 C to 85 C. Connector, cable and package figures are already worst case at 85 C. |
| VL-4 | The shop's own test vehicle, not a TG-4200 coupon. Thicknesses within 3 %, so stubs change by 3 % at most. |
| Vias | The board shop's 12 mil maximum is used for a backdrilled stub, not the 8 mil nominal. |
| Trace width | The budget assumes full-width trace all the way. A neck-down under the module connector costs extra. |
| Clock limits | 0.15 ps at 32 GT/s and 1.0 ps at 8 GT/s come from the PCIe Base Specification, not from your files. |

**Sheet: Results**

| Results: six channels, as routed, on both laminates |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Live. Margins in dB after the TN-118 reserve, hottest board temperature. A margin assumes the stub is within its limit; the stub column says whether it is. |   |   |   |   |   |   |   |   |   |   |   |   |
| Current laminate |   | ML-9 |   |   |   |   |   |   |   |   |   |   |
| Alternate laminate |   | VL-4 |   |   |   |   |   |   |   |   |   |   |
| Ch | Far end | Rate today | Margin today | Today | Rate wanted | Margin, current laminate | Margin, alternate laminate | Stub (mil) | Stub check | Clock, U15 | What it needs, current laminate | What it needs, alternate laminate |
| A | FPGA digitizer card | 16 | 3.4599 | PASS | 32 | -1.7064 | 2.505 | 78.9 | FAIL | FAIL | Backdrill. Loss over by 1.7 dB: cut trace to 5.2 in, lower-loss laminate, or retimer. New clock buffer. | Backdrill. New clock buffer. |
| B | SSD 1, OS + index | 16 | 10.7825 | PASS | 32 | 6.6227 | 8.426 | 0 | PASS | FAIL | New clock buffer. | New clock buffer. |
| C | SSD 2, record buffer | 16 | 4.3398 | PASS | 32 | -4.0596 | 2.2574 | 11.7 | PASS | FAIL | Loss over by 4.1 dB: cut trace to 6.9 in, lower-loss laminate, or retimer. New clock buffer. | New clock buffer. |
| D | E1.S drive bay, no retimer | 16 | 2.5241 | PASS | 32 | -7.1464 | -1.9619 | 78.9 | FAIL | FAIL | Backdrill. Loss over by 7.1 dB: cut trace to 1.0 in, lower-loss laminate, or retimer. New clock buffer. | Backdrill. Loss over by 2.0 dB: cut trace to 3.5 in, lower-loss laminate, or retimer. New clock buffer. |
| E | Quad 10GbE controller | 16 | 8.6211 | PASS | 16 | 8.6211 | 11.1865 | 78.9 | PASS | PASS | Works as routed | Works as routed |
| F | GNSS timing card | 8 | 6.1498 | PASS | 8 | 6.1498 | 8.2518 | 11.7 | PASS | PASS | Works as routed | Works as routed |
| Channel D with a retimer |   |   |   |   |   |   |   |   |   |   |   |   |
| Row | Segment |   |   |   | Rate | Margin, current laminate | Margin, alternate laminate |   |   |   |   |   |
| D-1 | Bay, module to retimer |   |   |   | 32 | 7.7202 | 10.8787 |   |   |   |   |   |
| D-2 | Bay, retimer to drive |   |   |   | 32 | 9.9682 | 11.958 |   |   |   |   |   |
| D-1 still runs on L3 with 2 vias, so it still needs the backdrill. The retimer also needs a seventh clock output. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Try it**

| Try it: change a length, a layer, a laminate or a rate |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Yellow cells are yours. They start at the recommended build: VL-4, L3 vias backdrilled, retimer on the bay, new clock buffer. Lengths start linked to Channels; type over them. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Laminate (carrier and BP1) |   | VL-4 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Clock buffer |   | New |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Links that pass |   | 7 of 7 | Counts rows A, B, C, D-1, D-2, E, F. The bay link works only if D-1 and D-2 both pass. |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   |   | Working columns (no need to touch) |
| Row | Link | Rate (GT/s) | Layer 1 | As routed (in) | Your length 1 (in) | Vias per leg | Back-drilled | Cable (m) | Length 2 (in) | Loss (dB) | Margin (dB) | Stub (mil) | Longest length 1 that passes (in) | Result | Near-end package |
| A | FPGA digitizer card | 32 | L3 | 6.4 | 6.4 | 2 | Yes | 0 | 0 | 30.495 | 2.505 | 12 | 9.3175 | PASS | 12 |
| B | SSD 1, OS + index | 32 | L1 | 2.9 | 2.9 | 0 | No | 0 | 0 | 24.574 | 8.426 | 0 | 10.8491 | PASS | 12 |
| C | SSD 2, record buffer | 32 | L10 | 9.6 | 9.6 | 2 | No | 0 | 0 | 30.7426 | 2.2574 | 11.7 | 12.2292 | PASS | 12 |
| D-1 | Bay, module to retimer | 32 | L3 | 4.8 | 4.8 | 2 | Yes | 0 | 0 | 22.1213 | 10.8787 | 12 | 17.4703 | PASS | 12 |
| D-2 | Bay, retimer to drive | 32 | L1 | 1 | 1 | 0 | No | 0.45 | 2.2 | 21.042 | 11.958 | 0 | 12.2811 | PASS | 4 |
| E | Quad 10GbE controller | 16 | L3 | 7.1 | 7.1 | 2 | No | 0 | 0 | 14.8135 | 11.1865 | 78.9 | 27.3948 | PASS | 6.8 |
| F | GNSS timing card | 8 | L10 | 10.4 | 10.4 | 2 | No | 0 | 0 | 11.7482 | 8.2518 | 11.7 | 33.2963 | PASS | 4 |
| For comparison: the bay link with no retimer |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| D | E1.S drive bay, no retimer | 32 | L3 | 5.8 | 5.8 | 2 | Yes | 0.45 | 2.2 | 34.9619 | -1.9619 | 12 | 3.515 | FAIL: loss | 12 |
| To go back to a starting value, undo, or type = and click the matching cell on Channels. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Setting an L10 via to "Yes" changes nothing: the shop cannot backdrill L10, and the stub is already inside the limit. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Channels**

| Channels as routed on TG-4200 rev C |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From TG4200\_PCIe\_channels.xlsx (2026-03-11). Longest pair in each channel. Change yellow cells to move the as-routed case; use Try it for experiments. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Row | Far end | Ref des | Port | Rate today (GT/s) | Rate wanted (GT/s) | Near end | Layer 1 | Length 1 (in) | Vias per leg | Back-drilled | CEM slots | M.2 conn. | MCIO conn. | Cable (m) | Layer 2 |
| A | FPGA digitizer card | J5 | PEG0 x8 | 16 | 32 | GE-C9 module | L3 | 6.4 | 2 | No | 1 | 0 | 0 | 0 | L1 |
| B | SSD 1, OS + index | J6 | PE08 x4 | 16 | 32 | GE-C9 module | L1 | 2.9 | 0 | No | 0 | 1 | 0 | 0 | L1 |
| C | SSD 2, record buffer | J7 | PE12 x4 | 16 | 32 | GE-C9 module | L10 | 9.6 | 2 | No | 0 | 1 | 0 | 0 | L1 |
| D | E1.S drive bay, no retimer | J8 to BP1 | PE16 x4 | 16 | 32 | GE-C9 module | L3 | 5.8 | 2 | No | 0 | 0 | 2 | 0.45 | L1 |
| E | Quad 10GbE controller | U22 | PE20 x4 | 16 | 16 | GE-C9 module | L3 | 7.1 | 2 | No | 0 | 0 | 0 | 0 | L1 |
| F | GNSS timing card | J9 | PE24 x1 | 8 | 8 | GE-C9 module | L10 | 10.4 | 2 | No | 0 | 1 | 0 | 0 | L1 |
| D-1 | Bay, module to retimer | retimer | PE16 x4 | n/a | 32 | GE-C9 module | L3 | 4.8 | 2 | No | 0 | 0 | 0 | 0 | L1 |
| D-2 | Bay, retimer to drive | J8 to BP1 | PE16 x4 | n/a | 32 | Retimer | L1 | 1 | 0 | No | 0 | 0 | 2 | 0.45 | L1 |
| D-1 and D-2 are channel D split by a retimer at the spot the layout notes allow: 4.80 in on L3 with 2 vias up to it, then 1.00 in on L1 to J8. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Length 2 is the BP1 bay board, 2.20 in on L1, same panel and laminate as the carrier. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Materials**

| Materials: trace loss per inch |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Loss at 23 C comes from a measurement. The sheet raises it to your hottest board temperature, in a straight line between 23 C and 85 C. |   |   |   |   |   |   |
| Hottest board temp. (C) |   | 85 | Tintic channel sheet, truck enclosure. TN-118 allowances are for 85 C and do not move with this cell. |   |   |   |
| Measured, 23 C (dB per inch) |   |   |   |   |   |   |
| Laminate | Layer | 8 GT/s (4 GHz) | 16 GT/s (8 GHz) | 32 GT/s (16 GHz) | Rise, 23 to 85 C | Source |
| ML-9 | L1 | 0.5543 | 0.8982 | 1.5016 | 0.12 | Coupon lot 2231, (10 in - 2 in) / 8 |
| ML-9 | L3 | 0.5022 | 0.8147 | 1.3541 | 0.12 | Coupon lot 2231, (10 in - 2 in) / 8 |
| ML-9 | L10 | 0.5022 | 0.8147 | 1.3541 | 0.12 | Coupon lot 2231, (10 in - 2 in) / 8. L10 = L3 per JRC Q26-0318 page 2 |
| VL-4 | L1 | 0.4 | 0.62 | 1 | 0.06 | JRC Q26-0318 section 2, shop test vehicle, already de-embedded |
| VL-4 | L3 | 0.34 | 0.52 | 0.81 | 0.06 | JRC Q26-0318 section 2, shop test vehicle, already de-embedded |
| VL-4 | L10 | 0.34 | 0.52 | 0.81 | 0.06 | JRC Q26-0318 section 2, shop test vehicle, already de-embedded |
| Trial | L1 | 0.5543 | 0.8982 | 1.5016 | 0.12 | Starts as a copy of ML-9. Overwrite with any other laminate, then pick "Trial" in Try it |
| Trial | L3 | 0.5022 | 0.8147 | 1.3541 | 0.12 | Starts as a copy of ML-9. Overwrite with any other laminate, then pick "Trial" in Try it |
| Trial | L10 | 0.5022 | 0.8147 | 1.3541 | 0.12 | Starts as a copy of ML-9. Overwrite with any other laminate, then pick "Trial" in Try it |
| At the hottest board temperature (dB per inch). The budgets use these. |   |   |   |   |   |   |
| Laminate | Layer | 8 GT/s | 16 GT/s | 32 GT/s | Key |   |
| ML-9 | L1 | 0.6208 | 1.006 | 1.6818 | ML-9\|L1 |   |
| ML-9 | L3 | 0.5625 | 0.9125 | 1.5166 | ML-9\|L3 |   |
| ML-9 | L10 | 0.5625 | 0.9125 | 1.5166 | ML-9\|L10 |   |
| VL-4 | L1 | 0.424 | 0.6572 | 1.06 | VL-4\|L1 |   |
| VL-4 | L3 | 0.3604 | 0.5512 | 0.8586 | VL-4\|L3 |   |
| VL-4 | L10 | 0.3604 | 0.5512 | 0.8586 | VL-4\|L10 |   |
| Trial | L1 | 0.6208 | 1.006 | 1.6818 | Trial\|L1 |   |
| Trial | L3 | 0.5625 | 0.9125 | 1.5166 | Trial\|L3 |   |
| Trial | L10 | 0.5625 | 0.9125 | 1.5166 | Trial\|L10 |   |

**Sheet: Allowances**

| Allowances from Granary TN-118 rev 2, section 2 |   |   |   |   |
|---|---|---|---|---|
| Insertion loss in dB at the Nyquist frequency of each rate, worst case at 85 C. |   |   |   |   |
| Item | 8 | 16 | 32 | Name in formulas |
| Total channel, die pad to die pad | 22 | 28 | 36 | a\_total |
| Reserve: crosstalk, reflections, lot spread | 2 | 2 | 3 | a\_reserve |
| GE-C9 module: SoC package, module trace, vias | 4 | 6.8 | 12 | a\_module |
| COM-HPC connector, mated | 0.3 | 0.5 | 1 | a\_comhpc |
| Signal via, each, stub within limit | 0.2 | 0.3 | 0.5 | a\_via |
| CEM slot, mated | 0.4 | 0.8 | 1.5 | a\_cem |
| CEM add-in card, edge finger to die pad | 6.5 | 8 | 9.5 | a\_card |
| M.2 connector, mated | 0.3 | 0.5 | 1 | a\_m2 |
| M.2 or E1.S device, edge finger to die pad | 3 | 4.5 | 7.5 | a\_device |
| MCIO connector, mated, each | 0.3 | 0.5 | 1 | a\_mcio |
| MCIO cable, 30 AWG, per metre | 3.2 | 4.6 | 7 | a\_cable |
| E1.S connector, mated | 0.3 | 0.5 | 1 | a\_e1s |
| Soldered-down controller, package | 2 | 3 | 4 | a\_solder |
| Retimer, package, each side | 2 | 3 | 4 | a\_retimer |
| Via stub limit (mil), TN-118 section 3 | 90 | 90 | 15 | a\_stub |
| A retimer starts a new channel: each side gets the full total and holds back the full reserve. GE-C9 supports up to two retimers per link. |   |   |   |   |

**Sheet: Stubs**

| Via stubs, from the JRC stackup |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Stub = copper barrel left hanging below the layer where the signal leaves the via. All PCIe vias start on L1 and run through to L12. |   |   |   |   |   |   |   |   |   |
| Layer | Material | Thickness (mil) | Depth to bottom of layer (mil) | Signal layer | Stub, not drilled (mil) | Stub, backdrilled, max (mil) | Ideal notch, not drilled (GHz) | Ideal notch, backdrilled (GHz) | Note |
| L1 | copper, plated | 1.9 | 1.9 | L1 | 0 | 0 | - | - | No via, no stub |
|   | prepreg | 3.6 | 5.5 | L3 | 78.9 | 12 | 19.0601 | 125.32 | JRC: 8 mil nominal, 12 mil maximum left after drilling |
| L2 | copper | 1.2 | 6.7 | L10 | 11.7 | 11.7 | 128.534 | - | Cannot be backdrilled (JRC section 3) and does not need it at 32 GT/s |
|   | core | 5 | 11.7 |   |   |   |   |   |   |
| L3 | copper | 0.6 | 12.3 | Dk used for the notch | 3.85 | ML-9 at 10 GHz. Via pads load the barrel, so the real notch sits lower than this ideal figure, often 10 to 20 %. |   |   |   |
|   | prepreg | 5.4 | 17.7 |   |   |   |   |   |   |
| L4 | copper | 1.2 | 18.9 | Ideal loss of one stub (shape only, not for the budget) |   |   |   |   |   |
|   | core | 5 | 23.9 | Freq (GHz) | L3 not drilled (dB) | L3 backdrilled (dB) | L10 (dB) |   |   |
| L5 | copper | 0.6 | 24.5 | 0.5 | 0.0018 | 0 | 0 |   |   |
|   | prepreg | 11.1 | 35.6 | 1 | 0.0074 | 0.0002 | 0.0002 |   |   |
| L6 | copper, 2 oz | 2.6 | 38.2 | 2 | 0.0299 | 0.0007 | 0.0006 |   |   |
|   | core | 14.8 | 53 | 3 | 0.0686 | 0.0015 | 0.0015 |   |   |
| L7 | copper, 2 oz | 2.6 | 55.6 | 4 | 0.1253 | 0.0027 | 0.0026 |   |   |
|   | prepreg | 11.1 | 66.7 | 5 | 0.2026 | 0.0043 | 0.0041 |   |   |
| L8 | copper | 0.6 | 67.3 | 6 | 0.3047 | 0.0062 | 0.0059 |   |   |
|   | core | 5 | 72.3 | 7 | 0.437 | 0.0084 | 0.008 |   |   |
| L9 | copper | 1.2 | 73.5 | 8 | 0.6076 | 0.011 | 0.0104 |   |   |
|   | prepreg | 5.4 | 78.9 | 9 | 0.8274 | 0.0139 | 0.0132 |   |   |
| L10 | copper | 0.6 | 79.5 | 10 | 1.1124 | 0.0172 | 0.0163 |   |   |
|   | core | 5 | 84.5 | 11 | 1.4855 | 0.0209 | 0.0198 |   |   |
| L11 | copper | 1.2 | 85.7 | 12 | 1.9804 | 0.0249 | 0.0236 |   |   |
|   | prepreg | 3.6 | 89.3 | 12.5 | 2.2885 | 0.027 | 0.0257 |   |   |
| L12 | copper, plated | 1.9 | 91.2 | 13 | 2.6481 | 0.0292 | 0.0278 |   |   |
| Total over copper |   | 91.2 | JRC states 91.2 | 13.5 | 3.0698 | 0.0316 | 0.03 |   |   |
|   |   |   |   | 14 | 3.5677 | 0.034 | 0.0323 |   |   |
|   |   |   |   | 14.5 | 4.1595 | 0.0365 | 0.0347 |   |   |
|   |   |   |   | 15 | 4.8688 | 0.0391 | 0.0372 |   |   |
|   |   |   |   | 15.5 | 5.7275 | 0.0418 | 0.0397 |   |   |
|   |   |   |   | 16 | 6.7808 | 0.0446 | 0.0424 |   |   |
|   |   |   |   | 16.5 | 8.0957 | 0.0475 | 0.0451 |   |   |
|   |   |   |   | 17 | 9.7804 | 0.0505 | 0.048 |   |   |
|   |   |   |   | 17.5 | 12.0295 | 0.0536 | 0.0509 |   |   |
|   |   |   |   | 18 | 15.2617 | 0.0568 | 0.0539 |   |   |
|   |   |   |   | 18.5 | 20.725 | 0.0601 | 0.0571 |   |   |
|   |   |   |   | 19 | 40.0832 | 0.0635 | 0.0603 |   |   |
|   |   |   |   | 19.5 | 22.8113 | 0.067 | 0.0636 |   |   |
|   |   |   |   | 20 | 16.2838 | 0.0706 | 0.067 |   |   |
|   |   |   |   | 20.5 | 12.6921 | 0.0743 | 0.0705 |   |   |
|   |   |   |   | 21 | 10.2592 | 0.0781 | 0.0741 |   |   |
|   |   |   |   | 21.5 | 8.4616 | 0.0821 | 0.0778 |   |   |
|   |   |   |   | 22 | 7.0698 | 0.0861 | 0.0817 |   |   |
|   |   |   |   | 22.5 | 5.9609 | 0.0902 | 0.0856 |   |   |
|   |   |   |   | 23 | 5.0601 | 0.0944 | 0.0896 |   |   |
|   |   |   |   | 23.5 | 4.3182 | 0.0988 | 0.0937 |   |   |
|   |   |   |   | 24 | 3.7006 | 0.1033 | 0.0979 |   |   |
|   |   |   |   | Open quarter-wave stub with the same impedance as the line. TN-118 gives no per-via figure above 15 mil at 32 GT/s, so none is used. |   |   |   |   |   |

**Sheet: Clock**

| Reference clock: phase jitter at the device |   |   |   |   |
|---|---|---|---|---|
| Module and buffer add as root sum of squares. ps RMS, common-clock filters. |   |   |   |   |
|   | 8 GT/s | 16 GT/s | 32 GT/s | Source |
| Limit at the device | 1 | 0.5 | 0.15 | PCIe Base Specification, common clock. 16 GT/s figure also in TG-DR-014 rule 14 |
| GE-C9 REFCLK at J1 | 0.3 | 0.22 | 0.11 | TN-118 rev 2, section 4 |
| U15 additive | 0.25 | 0.18 | 0.12 | Tintic parts sheet |
| Replacement buffer, additive (target) | 0.1 | 0.1 | 0.1 | Most a new buffer may add at 32 GT/s. Overwrite with the datasheet of the part you choose |
| Total with U15 | 0.3905 | 0.2843 | 0.1628 |   |
| Result | PASS | PASS | FAIL |   |
| Total with replacement | 0.3162 | 0.2417 | 0.1487 |   |
| Result | PASS | PASS | PASS |   |
| Most a buffer may add | 0.9539 | 0.449 | 0.102 |   |
| Clock outputs needed | 6 | J5, J6, J7, BP1, U22, J9 today |   |   |
| Retimers added | 1 | Each retimer needs its own copy of the common clock. GE-C9 does not support SRIS. |   |   |
| U15 outputs | 6 |   |   |   |
| Enough outputs on U15? | FAIL: needs 7 |   |   |   |

**Sheet: Budget**

| Loss budget, line by line (dB at Nyquist, hottest board temperature) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Nothing to type here. Via figures hold only where the stub check says PASS. Margin = total channel - reserve - loss. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Today: rate in use now, current laminate |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Row | Rate (GT/s) | Laminate | Near-end package | COM-HPC conn. | Trace 1 | Vias | CEM / M.2 conn. | MCIO conn. | Cable | Trace 2 | E1.S conn. | Far-end load | Total loss | Allowed after reserve | Margin |
| A | 16 | ML-9 | 6.8 | 0.5 | 5.8401 | 0.6 | 0.8 | 0 | 0 | 0 | 0 | 8 | 22.5401 | 26 | 3.4599 |
| B | 16 | ML-9 | 6.8 | 0.5 | 2.9175 | 0 | 0.5 | 0 | 0 | 0 | 0 | 4.5 | 15.2175 | 26 | 10.7825 |
| C | 16 | ML-9 | 6.8 | 0.5 | 8.7602 | 0.6 | 0.5 | 0 | 0 | 0 | 0 | 4.5 | 21.6602 | 26 | 4.3398 |
| D | 16 | ML-9 | 6.8 | 0.5 | 5.2926 | 0.6 | 0 | 1 | 2.07 | 2.2133 | 0.5 | 4.5 | 23.4759 | 26 | 2.5241 |
| E | 16 | ML-9 | 6.8 | 0.5 | 6.4789 | 0.6 | 0 | 0 | 0 | 0 | 0 | 3 | 17.3789 | 26 | 8.6211 |
| F | 8 | ML-9 | 4 | 0.3 | 5.8502 | 0.4 | 0.3 | 0 | 0 | 0 | 0 | 3 | 13.8502 | 20 | 6.1498 |
| Rate wanted with GE-C9, current laminate |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Row | Rate (GT/s) | Laminate | Near-end package | COM-HPC conn. | Trace 1 | Vias | CEM / M.2 conn. | MCIO conn. | Cable | Trace 2 | E1.S conn. | Far-end load | Total loss | Allowed after reserve | Margin |
| A | 32 | ML-9 | 12 | 1 | 9.7064 | 1 | 1.5 | 0 | 0 | 0 | 0 | 9.5 | 34.7064 | 33 | -1.7064 |
| B | 32 | ML-9 | 12 | 1 | 4.8773 | 0 | 1 | 0 | 0 | 0 | 0 | 7.5 | 26.3773 | 33 | 6.6227 |
| C | 32 | ML-9 | 12 | 1 | 14.5596 | 1 | 1 | 0 | 0 | 0 | 0 | 7.5 | 37.0596 | 33 | -4.0596 |
| D | 32 | ML-9 | 12 | 1 | 8.7964 | 1 | 0 | 2 | 3.15 | 3.7 | 1 | 7.5 | 40.1464 | 33 | -7.1464 |
| E | 16 | ML-9 | 6.8 | 0.5 | 6.4789 | 0.6 | 0 | 0 | 0 | 0 | 0 | 3 | 17.3789 | 26 | 8.6211 |
| F | 8 | ML-9 | 4 | 0.3 | 5.8502 | 0.4 | 0.3 | 0 | 0 | 0 | 0 | 3 | 13.8502 | 20 | 6.1498 |
| D-1 | 32 | ML-9 | 12 | 1 | 7.2798 | 1 | 0 | 0 | 0 | 0 | 0 | 4 | 25.2798 | 33 | 7.7202 |
| D-2 | 32 | ML-9 | 4 | 0 | 1.6818 | 0 | 0 | 2 | 3.15 | 3.7 | 1 | 7.5 | 23.0318 | 33 | 9.9682 |
| Rate wanted with GE-C9, alternate laminate |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Row | Rate (GT/s) | Laminate | Near-end package | COM-HPC conn. | Trace 1 | Vias | CEM / M.2 conn. | MCIO conn. | Cable | Trace 2 | E1.S conn. | Far-end load | Total loss | Allowed after reserve | Margin |
| A | 32 | VL-4 | 12 | 1 | 5.495 | 1 | 1.5 | 0 | 0 | 0 | 0 | 9.5 | 30.495 | 33 | 2.505 |
| B | 32 | VL-4 | 12 | 1 | 3.074 | 0 | 1 | 0 | 0 | 0 | 0 | 7.5 | 24.574 | 33 | 8.426 |
| C | 32 | VL-4 | 12 | 1 | 8.2426 | 1 | 1 | 0 | 0 | 0 | 0 | 7.5 | 30.7426 | 33 | 2.2574 |
| D | 32 | VL-4 | 12 | 1 | 4.9799 | 1 | 0 | 2 | 3.15 | 2.332 | 1 | 7.5 | 34.9619 | 33 | -1.9619 |
| E | 16 | VL-4 | 6.8 | 0.5 | 3.9135 | 0.6 | 0 | 0 | 0 | 0 | 0 | 3 | 14.8135 | 26 | 11.1865 |
| F | 8 | VL-4 | 4 | 0.3 | 3.7482 | 0.4 | 0.3 | 0 | 0 | 0 | 0 | 3 | 11.7482 | 20 | 8.2518 |
| D-1 | 32 | VL-4 | 12 | 1 | 4.1213 | 1 | 0 | 0 | 0 | 0 | 0 | 4 | 22.1213 | 33 | 10.8787 |
| D-2 | 32 | VL-4 | 4 | 0 | 1.06 | 0 | 0 | 2 | 3.15 | 2.332 | 1 | 7.5 | 21.042 | 33 | 11.958 |

… (more columns in the original file)

**Sheet: Other numbers**

| Other numbers used in the slides |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Link throughput, each direction (GB/s) |   |   |   |   |   |   |   |   |
| Lanes | 16 GT/s line | 32 GT/s line | 16 GT/s usable | 32 GT/s usable | Time to move 1 TB at 16 (s) | Time to move 1 TB at 32 (s) | Usable share of line rate | 0.9 |
| 4 | 7.8769 | 15.7538 | 7.0892 | 14.1785 | 141.059 | 70.5295 | Assumed, 256-byte payloads |   |
| 8 | 15.7538 | 31.5077 | 14.1785 | 28.3569 | 70.5295 | 35.2648 |   |   |
| Bit errors at the specification limit, 24 hour test |   |   |   |   |   |   |   |   |
| Rate (GT/s) | Bit error ratio | Errors per lane, per direction, per day | Seconds between errors |   |   |   |   |   |
| 16 | 0 | 1382.4 | 62.5 |   |   |   |   |   |
| 32 | 0 | 2764.8 | 31.25 |   |   |   |   |   |
| Channel A: loss from the module silicon to the mated slot, and what is left of the signal at Nyquist |   |   |   |   |   |   |   |   |
| Case | Loss (dB) | Share of amplitude left | From 800 mV (mV) |   |   |   |   |   |
| 16 GT/s today | 14.5401 | 0.1875 | 149.997 |   |   |   |   |   |
| 32 GT/s, current laminate | 25.2064 | 0.0549 | 43.9311 |   |   |   |   |   |
| 32 GT/s, alternate laminate | 20.995 | 0.0892 | 71.3408 |   |   |   |   |   |
| Panel price and lead time (JRC Q26-0318), current panel set = 1.00 |   |   |   |   |   |   |   |   |
| Build | Laminate factor | Backdrill factor | Panel price | Working days |   |   |   |   |
| ML-9, no backdrill | 1 | 1 | 1 | 15 |   |   |   |   |
| ML-9 + backdrill | 1 | 1.04 | 1.04 | 17 |   |   |   |   |
| VL-4 + backdrill | 1.38 | 1.04 | 1.4352 | 22 |   |   |   |   |
| Assumes the 4 % backdrill charge applies to the VL-4 price too. Retimer and clock buffer parts are not in these figures. |   |   |   |   |   |   |   |   |

**Sheet: Coupon data**

| Coupon data, lot 2231, SN 07, ML-9, 23 C (SDD21, dB) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Copied unchanged from TG4200\_coupon\_IL\_lot2231.csv (L. Mensah, 2026-02-24). Launches and coupon vias are still in these numbers. |   |   |   |   |   |   |
| Columns F and G subtract the 2 in trace from the 10 in trace and divide by 8 in, so the launches cancel. |   |   |   |   |   |   |
| Freq (GHz) | L1, 2 in | L1, 10 in | L3, 2 in | L3, 10 in | L1 loss, dB/in | L3 loss, dB/in |
| 0.1 | -0.169 | -0.654 | -0.15 | -0.61 | 0.0606 | 0.0575 |
| 0.2 | -0.227 | -0.952 | -0.216 | -0.877 | 0.0906 | 0.0826 |
| 0.3 | -0.275 | -1.187 | -0.267 | -1.104 | 0.114 | 0.1046 |
| 0.4 | -0.324 | -1.39 | -0.303 | -1.284 | 0.1333 | 0.1226 |
| 0.5 | -0.371 | -1.595 | -0.353 | -1.463 | 0.153 | 0.1388 |
| 0.6 | -0.41 | -1.752 | -0.376 | -1.625 | 0.1678 | 0.1561 |
| 0.7 | -0.452 | -1.924 | -0.43 | -1.77 | 0.184 | 0.1675 |
| 0.8 | -0.482 | -2.08 | -0.445 | -1.91 | 0.1998 | 0.1831 |
| 0.9 | -0.519 | -2.228 | -0.471 | -2.043 | 0.2136 | 0.1965 |
| 1 | -0.555 | -2.368 | -0.499 | -2.182 | 0.2266 | 0.2104 |
| 1.1 | -0.581 | -2.519 | -0.545 | -2.306 | 0.2422 | 0.2201 |
| 1.2 | -0.612 | -2.643 | -0.571 | -2.433 | 0.2539 | 0.2328 |
| 1.3 | -0.644 | -2.778 | -0.6 | -2.56 | 0.2667 | 0.245 |
| 1.4 | -0.676 | -2.918 | -0.628 | -2.669 | 0.2802 | 0.2551 |
| 1.5 | -0.698 | -3.046 | -0.656 | -2.8 | 0.2935 | 0.268 |
| 1.6 | -0.737 | -3.167 | -0.682 | -2.909 | 0.3038 | 0.2784 |
| 1.7 | -0.77 | -3.285 | -0.714 | -3.024 | 0.3144 | 0.2888 |
| 1.8 | -0.8 | -3.413 | -0.737 | -3.129 | 0.3266 | 0.299 |
| 1.9 | -0.819 | -3.533 | -0.756 | -3.238 | 0.3392 | 0.3103 |
| 2 | -0.845 | -3.663 | -0.787 | -3.355 | 0.3523 | 0.321 |
| 2.1 | -0.876 | -3.776 | -0.81 | -3.443 | 0.3625 | 0.3291 |
| 2.2 | -0.896 | -3.88 | -0.824 | -3.56 | 0.373 | 0.342 |
| 2.3 | -0.924 | -3.988 | -0.85 | -3.657 | 0.383 | 0.3509 |
| 2.4 | -0.954 | -4.104 | -0.87 | -3.752 | 0.3937 | 0.3603 |
| 2.5 | -0.966 | -4.215 | -0.898 | -3.847 | 0.4061 | 0.3686 |
| 2.6 | -0.996 | -4.338 | -0.92 | -3.961 | 0.4178 | 0.3801 |
| 2.7 | -1.018 | -4.439 | -0.941 | -4.051 | 0.4276 | 0.3887 |
| 2.8 | -1.04 | -4.537 | -0.972 | -4.15 | 0.4371 | 0.3972 |
| 2.9 | -1.073 | -4.64 | -0.994 | -4.247 | 0.4459 | 0.4066 |
| 3 | -1.093 | -4.744 | -1.007 | -4.338 | 0.4564 | 0.4164 |
| 3.1 | -1.107 | -4.841 | -1.051 | -4.43 | 0.4667 | 0.4224 |
| 3.2 | -1.149 | -4.961 | -1.054 | -4.537 | 0.4765 | 0.4354 |
| 3.3 | -1.165 | -5.058 | -1.072 | -4.623 | 0.4866 | 0.4439 |
| 3.4 | -1.192 | -5.161 | -1.093 | -4.705 | 0.4961 | 0.4515 |
| 3.5 | -1.208 | -5.266 | -1.128 | -4.809 | 0.5072 | 0.4601 |
| 3.6 | -1.242 | -5.363 | -1.142 | -4.897 | 0.5151 | 0.4694 |
| 3.7 | -1.249 | -5.45 | -1.147 | -4.991 | 0.5251 | 0.4805 |
| 3.8 | -1.278 | -5.559 | -1.183 | -5.069 | 0.5351 | 0.4858 |
| 3.9 | -1.296 | -5.66 | -1.204 | -5.157 | 0.5455 | 0.4941 |
| 4 | -1.317 | -5.751 | -1.231 | -5.249 | 0.5543 | 0.5022 |
| 4.1 | -1.343 | -5.849 | -1.239 | -5.339 | 0.5633 | 0.5125 |
| 4.2 | -1.355 | -5.946 | -1.267 | -5.422 | 0.5739 | 0.5194 |
| 4.3 | -1.381 | -6.038 | -1.292 | -5.514 | 0.5821 | 0.5278 |
| 4.4 | -1.412 | -6.143 | -1.309 | -5.611 | 0.5914 | 0.5377 |
| 4.5 | -1.419 | -6.235 | -1.327 | -5.679 | 0.602 | 0.544 |
| 4.6 | -1.46 | -6.321 | -1.341 | -5.776 | 0.6076 | 0.5544 |
| 4.7 | -1.477 | -6.421 | -1.361 | -5.843 | 0.618 | 0.5603 |
| 4.8 | -1.496 | -6.506 | -1.384 | -5.937 | 0.6262 | 0.5691 |
| 4.9 | -1.533 | -6.602 | -1.404 | -6.029 | 0.6336 | 0.5781 |
| 5 | -1.549 | -6.694 | -1.409 | -6.117 | 0.6431 | 0.5885 |
| 5.1 | -1.556 | -6.794 | -1.437 | -6.194 | 0.6548 | 0.5946 |
| 5.2 | -1.576 | -6.875 | -1.469 | -6.283 | 0.6624 | 0.6018 |
| 5.3 | -1.593 | -6.981 | -1.473 | -6.358 | 0.6735 | 0.6106 |
| 5.4 | -1.625 | -7.057 | -1.482 | -6.424 | 0.679 | 0.6178 |
| 5.5 | -1.644 | -7.152 | -1.515 | -6.522 | 0.6885 | 0.6259 |
| 5.6 | -1.655 | -7.251 | -1.541 | -6.601 | 0.6995 | 0.6325 |

… (144 more rows in the original file)

(1 chart on this sheet)

## TG-4200\_PCIe5\_session.pptx

[Open the file](output/TG-4200_PCIe5_session.pptx) · PowerPoint slides, 1.0 MB

**Slide 1**

Moving the TG-4200 from PCIe 4.0 to 5.0

Technical session for the hardware group, Tintic Geophysical  
2 April 2026  
Tunde Cooper, Granary Embedded Systems

Where your question is answered

| Q | From | About | Slide |
|---|---|---|---|
| 1 | Arthur | Two-level or PAM4, what changed | 3 |
| 2 | Juan | Leaving the L3 via stubs | 8 |
| 3 | Juan | TG-DR-014, line by line | 11, 12 |
| 4 | Laura | The eye, and the 25 GHz scope | 13 |
| 5 | Anna | What to add to bring-up | 14 |
| 6 | Anna | Clock buffer U15 | 10 |
| 7 | Terrence | What we gain; redriver or retimer | 15, 9 |
| 8 | Arthur | Designing for 6.0 | 3 |

The worked example is your board: six channels, slides 4 to 7.  
The numbers come from the loss budget workbook, where you can change any length or laminate:  
TG-4200\_PCIe5\_loss\_budget.xlsx

*Speaker notes:* Time: 1 minute.<br>This session is about one thing: taking the TG-4200 recorder carrier from PCIe 4.0 (16 GT/s) to PCIe 5.0 (32 GT/s) with the GE-C9 module. The worked example is your own board.<br>If you are reading this without the talk: start with slide 2 for the answer, then use the table on this slide to find your own question. Slides 4 to 7 build the loss budget in order and are written for people who have not done one before. The notes under each slide carry the detail that would be spoken.<br>Words used throughout. Nyquist frequency is half the bit rate, 8 GHz at 16 GT/s and 16 GHz at 32 GT/s; loss is always quoted there. ML-9 is the laminate in the board today. VL-4 is the low-loss alternate Jordan River Circuits (JRC) quoted. TN-118 is the Granary note with the GE-C9 figures.

---

**Slide 2**

All four links can reach 32 GT/s, but the board needs four changes

The short answer

Sources: loss budget workbook (Results, Clock); TN-118 rev 2; JRC Q26-0318.

‹#›

1

Backdrill the L3 vias  
They leave a 79 mil stub. The limit is 90 mil at 16 GT/s and 15 mil at 32 GT/s. Affects A and D.

2

Build the carrier and BP1 in VL-4  
On ML-9, A is 1.7 dB over budget and C is 4.1 dB over. On VL-4 both pass at today's lengths.

3

Add a retimer to the drive bay link  
D is over budget on either laminate: by 7.1 dB on ML-9 and 2.0 dB on VL-4.

4

Replace clock buffer U15  
It gives 0.163 ps at 32 GT/s against a limit of 0.15 ps, and the retimer needs a seventh output.

| Link | As routed | With the four changes |
|---|---|---|
| A  Digitizer card | Not at 32 | 32 GT/s |
| B  SSD 1 | Needs the clock buffer only | 32 GT/s |
| C  SSD 2, record buffer | Not at 32 | 32 GT/s |
| D  Drive bay | Not at 32 | 32 GT/s |
| E  10GbE controller | Works at 16 GT/s | 16 GT/s, unchanged |
| F  GNSS card | Works at 8 GT/s | 8 GT/s, unchanged |

ML-9 is the laminate you build in now. VL-4 is the low-loss alternate Jordan River quoted: +38 % on the panel set, 20 working days instead of 15. Backdrill adds 4 % and 2 days.

*Speaker notes:* Time: 3 minutes.<br>The board can do what you want. Channels A, B, C and D can all run at 32 GT/s, with four changes.<br>First, backdrill the vias that drop from the surface to L3. They leave 78.9 mil of unused barrel below L3. That was inside the 90 mil limit at 16 GT/s. The limit at 32 GT/s is 15 mil. This affects the digitizer card (A) and the drive bay (D).<br>Second, change the laminate. On ML-9 the digitizer card is 1.7 dB over its budget and the record buffer SSD is 4.1 dB over. On VL-4 both pass with the routing you have.<br>Third, put a retimer in the drive bay link. No laminate choice rescues that link by itself. It has a cable, a second board and three connectors beyond the module.<br>Fourth, replace the clock buffer, U15. This one is easy to miss because it has nothing to do with routing. It affects all four 32 GT/s links, including SSD 1, which needs nothing else.<br>Channels E and F are not moving up. The 10GbE controller tops out at 16 GT/s and the GNSS card at 8, so they work as routed on either laminate and with U15.<br>The right-hand table is strict about "as routed": it means no change to the board at all. That is why B is amber. Its loss is fine, but the clock is not.

---

**Slide 3**

5.0 is still two-level. PAM4 arrives with 6.0, which this board can ignore

Questions 1 and 8, Arthur

Sources: PCIe Base Specification 4.0, 5.0, 6.0; GE-C9 limits from TN-118 rev 2. Orange cells changed from the column to their left.

‹#›

|   | 4.0, today | 5.0, this respin | 6.0 |
|---|---|---|---|
| Rate per lane | 16 GT/s | 32 GT/s | 64 GT/s |
| Signalling | Two-level (NRZ) | Two-level (NRZ) | Four-level (PAM4) |
| Symbol time | 62.5 ps | 31.25 ps | 31.25 ps |
| Nyquist frequency | 8 GHz | 16 GHz | 16 GHz |
| Channel loss allowed | 28 dB | 36 dB | 32 dB |
| Reference receiver | CTLE + 2-tap DFE | CTLE + 3-tap DFE | CTLE + 16-tap DFE |
| Clock jitter limit | 0.5 ps | 0.15 ps | 0.10 ps |
| Precoding | No | Optional | Yes |
| Line coding | 128b/130b | 128b/130b | Fixed-size FLITs with error correction |

Carried over from 4.0

128b/130b coding and scrambling  
The link training states and equalization phases 0 to 3  
Transmit presets P0 to P10  
Bit error target of 1 in 10¹²  
Up to two retimers in a link  
The same slot and module footprints, in parts rated for 32 GT/s

6.0: leave it alone  
GE-C9 stops at 32 GT/s, so nothing on this carrier could use it.  
6.0 allows less loss at the same 16 GHz. Channel A on VL-4 uses 30.5 of 32 dB before any reserve.  
What helps 5.0 (low loss, short stubs) is what 6.0 would want. Spend nothing extra on it.

CTLE: analog high-frequency boost. DFE: subtracts the smear of earlier bits.

*Speaker notes:* Time: 3 minutes.<br>Arthur asked two questions and one table answers both.<br>PCIe 5.0 is still two-level signalling, also called NRZ. PAM4, with four voltage levels, arrives with 6.0. So the jump from 4.0 to 5.0 is a doubling of frequency with the same kind of signal. Everything hard about 5.0 follows from the Nyquist frequency going from 8 to 16 GHz: boards lose more, short via stubs start to matter, and the time for one bit halves to 31.25 ps.<br>What changed in the physical layer: the loss allowance went from 28 to 36 dB; the reference receiver gained a third DFE tap; the clock limit tightened from 0.5 to 0.15 ps; and precoding became available. Precoding is a simple transform of the bits that stops one DFE mistake from running on into a long burst. The two ends negotiate it, so leave it on Auto. 5.0 also added an option to skip the middle equalization rates during training. Leave that off during bring-up, which is the GE-C9 default.<br>What carried over: the 128b/130b code, the training states, the equalization phases, the transmit presets, the error target and the two-retimer limit. Links still train down to lower rates.<br>On 6.0, leave this board alone. GE-C9 cannot use it. 6.0 keeps the 16 GHz Nyquist frequency but packs four levels in, so it has less noise margin and allows less loss, 32 dB. Channel A on the better laminate uses 30.5 dB before any reserve, so it would not be a safe 6.0 channel anyway. A 6.0 carrier would be a new design with a new module, clock and cards.

---

**Slide 4**

At 32 GT/s, ML-9 costs 1.52 dB per inch on a hot board and VL-4 costs 0.86

Worked example, step 1: trace loss

Sources: TG4200\_coupon\_IL\_lot2231.csv (L. Mensah, SN 07); JRC Q26-0318 sections 1 and 2. Workbook sheets Coupon data and Materials.

‹#›

(chart)

Trace loss at 23 C, launches removed

L3 at 16 GHz, from the coupon to the budget

| Step | Result |
|---|---|
| 10 in trace minus 2 in trace: 14.102 − 3.269 | 10.833 dB |
| Divide by the 8 in between them | 1.354 dB/in |
| Add 12 % for a board at 85 C | 1.517 dB/in |

Loss the budgets use, 85 C (dB/in)

|   | 8 GT/s | 16 GT/s | 32 GT/s |
|---|---|---|---|
| ML-9, L1 | 0.62 | 1.01 | 1.68 |
| ML-9, L3 and L10 | 0.56 | 0.91 | 1.52 |
| VL-4, L1 | 0.42 | 0.66 | 1.06 |
| VL-4, L3 and L10 | 0.36 | 0.55 | 0.86 |

Dividing the 10 in trace by 10 gives 1.41 dB/in, because the probe launches and coupon vias are still in it. Subtracting the 2 in trace takes them out.

*Speaker notes:* Time: 3 minutes.<br>A loss budget needs one number from the board: how many dB each inch of trace costs. Laura measured it on a coupon from lot 2231. The coupon has a 2 inch and a 10 inch trace on each layer.<br>Both traces have the same probe launches and the same coupon vias, and the file says these were not removed. If you divide the 10 inch result by 10 you get 1.41 dB per inch at 16 GHz on L3, which is too high, because the launches are in it. Subtract the 2 inch trace from the 10 inch trace instead. The launches cancel and what is left is 8 inches of plain trace: 10.833 dB, or 1.354 dB per inch.<br>That was at 23 C. Your enclosure takes the board to 85 C, and JRC says ML-9 loses 12 % more there. So the budget uses 1.517 dB per inch. Leaving out temperature would make channel A look 1 dB better than it is.<br>For VL-4 the figures come from JRC's own test vehicle, already corrected for launches, with a 6 % rise for heat. That gives 0.859 dB per inch on L3, 43 % less than ML-9.<br>L10 uses the L3 figure, because JRC confirms it is a mirror image of L3.<br>One caution. The coupon vias are backdrilled. So this measurement says nothing about the stubs on the real board, which is slide 8.

---

**Slide 5**

Channel A: 16 GT/s leaves 3.5 dB, 32 GT/s on ML-9 runs 1.7 dB over, VL-4 fits

Worked example, step 2: one budget, line by line

Sources: TN-118 rev 2 section 2; TG4200\_PCIe\_channels.xlsx row A. Workbook sheet Budget. The 32 GT/s columns assume the vias are backdrilled.

‹#›

| dB | 16 GT/s, ML-9 (today) | 32 GT/s, ML-9 | 32 GT/s, VL-4 |
|---|---|---|---|
| GE-C9 module | 6.80 | 12.00 | 12.00 |
| COM-HPC connector | 0.50 | 1.00 | 1.00 |
| 6.4 in of L3 trace | 5.84 | 9.71 | 5.50 |
| 2 signal vias | 0.60 | 1.00 | 1.00 |
| CEM slot | 0.80 | 1.50 | 1.50 |
| Digitizer card | 8.00 | 9.50 | 9.50 |
| Total loss | 22.54 | 34.71 | 30.50 |
| Allowed: total less reserve | 26.00 | 33.00 | 33.00 |
| Margin | +3.46 | −1.71 | +2.50 |

Allowed is 28 − 2 = 26 dB at 16 GT/s and 36 − 3 = 33 dB at 32 GT/s. The module and the card take 21.5 dB of that 33 before the board gets any.

(chart)

allowed 26

allowed 33

allowed 33

*Speaker notes:* Time: 3 minutes.<br>This is a whole budget for one channel. Anna and Terrence, this is all there is to it: add up what the signal loses between the two chips, and compare it with what the specification allows.<br>Read the first column downwards. At 16 GT/s the module takes 6.8 dB, the module connector 0.5, the 6.4 inches of trace 5.84, two vias 0.6, the slot 0.8 and the digitizer card 8.0. That is 22.54 dB. The channel may lose 28 dB, but TN-118 tells us to hold back 2 dB for things a loss budget does not see: crosstalk, reflections and lot-to-lot spread. That leaves 26 dB allowed. The margin is 26 minus 22.54, or 3.46 dB. The link passes, as you know from the field.<br>Now the second column. At 32 GT/s the allowance rises by only 7 dB, to 33. The trace alone goes up by nearly 4 dB and the module by more than 5. The total is 34.71 dB, so the link is 1.71 dB over.<br>The third column is the same routing on VL-4. The trace falls from 9.71 to 5.50 dB, and the link passes with 2.50 dB in hand.<br>The trace is the only large item in your control. The module, connectors and card are fixed. That is why the choice is between less length, better laminate, or a retimer.<br>The 32 GT/s columns assume the two vias are backdrilled. The 0.5 dB per via figure is not valid with today's stubs.<br>The figure called "16 GT/s today" uses the GE-C9 module allowance. TN-118 gives no separate figure for GE-C7.

---

**Slide 6**

As routed, E and F work, B needs a clock buffer, and A, C and D need more

Worked example, step 3: all six channels

Margin in dB after the TN-118 reserve, board at 85 C. Margins at 32 GT/s assume the via stub is within 15 mil. Workbook sheet Results.

‹#›

| Channel | Longest route | Today, ML-9 | Rate wanted | ML-9 margin | VL-4 margin | Via stub | What it needs at the rate wanted |
|---|---|---|---|---|---|---|---|
| A  Digitizer card | L3, 6.4 in | +3.5 at 16 | 32 GT/s | −1.7 | +2.5 | 79 mil, too long | Backdrill. VL-4, or trace cut to 5.2 in on ML-9. New clock buffer. |
| B  SSD 1, OS + index | L1, 2.9 in | +10.8 at 16 | 32 GT/s | +6.6 | +8.4 | No vias | New clock buffer. Nothing else. |
| C  SSD 2, record buffer | L10, 9.6 in | +4.3 at 16 | 32 GT/s | −4.1 | +2.3 | 12 mil, OK | VL-4. On ML-9 it needs a retimer, or stays at 16. New clock buffer. |
| D  E1.S drive bay | L3, 5.8 in + 0.45 m cable + 2.2 in | +2.5 at 16 | 32 GT/s | −7.1 | −2.0 | 79 mil, too long | Retimer before J8, on either laminate. Backdrill. New clock buffer. |
| E  10GbE controller | L3, 7.1 in | No change | 16 GT/s | +8.6 | +11.2 | 79 mil, OK at 16 | Nothing. Works as routed. |
| F  GNSS timing card | L10, 10.4 in | No change | 8 GT/s | +6.1 | +8.3 | 12 mil, OK | Nothing. Works as routed. |

With the retimer, D becomes two channels that both pass: module to retimer +7.7 dB on ML-9, +10.9 on VL-4; retimer to drive +10.0 dB on ML-9, +12.0 on VL-4.  
Reading a margin: zero or above passes. The 2 or 3 dB reserve for crosstalk, reflections and lot spread is already taken out.

*Speaker notes:* Time: 4 minutes.<br>This is the result for all six channels. Green passes, red fails.<br>A, digitizer card. Passes today with 3.5 dB. At 32 GT/s on ML-9 it is 1.7 dB over; on VL-4 it passes with 2.5 dB. It runs on L3, so it needs backdrilling on either laminate. Staying on ML-9 means cutting the longest pair to 5.2 inches.<br>B, SSD 1. It stays on the surface for 2.9 inches and has no vias. It passes on both laminates. All it needs is the new clock buffer.<br>C, SSD 2, the record buffer. The longest route on the board at 32 GT/s. It is 4.1 dB over on ML-9, and it would have to shrink from 9.6 to 6.9 inches, which the fixed SSD position does not allow. On VL-4 it passes with 2.3 dB. Its L10 vias need no work.<br>D, drive bay. It fails on both laminates, by 7.1 and 2.0 dB. With a retimer at the spot Juan reserved, it becomes two separate channels and both pass easily. The first part still runs on L3 and still needs backdrilling. Without a retimer on VL-4, the carrier trace would have to shrink from 5.8 to 3.5 inches, or the cable from 0.45 m to about 0.17 m.<br>E, the 10GbE controller, stays at 16 GT/s because the part does. Its L3 stub of 79 mil is inside the 90 mil limit for that rate. F, the GNSS card, stays at 8 GT/s.<br>The margin column and the via stub column are separate tests, and a link must pass both. A on VL-4 shows +2.5 dB, but with today's stubs it would still fail.<br>All margins use the longest pair in each channel. The shorter lanes have a little more.

---

**Slide 7**

VL-4 gets all four links to 32 GT/s. ML-9 leaves the record buffer at 16

Worked example, step 4: two ways to build it

Sources: JRC Q26-0318 sections 2 and 3; workbook sheets Results and Other numbers. Retimer and buffer part costs are not quoted yet.

‹#›

|   | Stay on ML-9 | Move to VL-4 (recommended) |
|---|---|---|
| A  Digitizer card | Shorten the longest pair from 6.4 in to 5.2 in, then 32 GT/s | 32 GT/s at today's length, +2.5 dB |
| B  SSD 1 | 32 GT/s, +6.6 dB | 32 GT/s, +8.4 dB |
| C  SSD 2, record buffer | Stays at 16 GT/s, +4.3 dB. The SSD cannot move, and no space for a retimer has been identified | 32 GT/s at today's length, +2.3 dB |
| D  Drive bay | 32 GT/s with a retimer, +7.7 and +10.0 dB | 32 GT/s with a retimer, +10.9 and +12.0 dB |
| E, F | No change | No change |
| Also needed | Backdrill L3 (A and D), new clock buffer, fix for the 1080 glass | Backdrill L3 (A and D), new clock buffer |
| Panel price, now = 1.00 | 1.04 | 1.44  (1.38 × 1.04) |
| Board lead time | 17 working days | 22 working days |

The carrier and BP1 share a panel, so both move to VL-4 or neither does. If only B and D matter to you, ML-9 is enough. The case for VL-4 is the record buffer, plus keeping channel A's placement.

*Speaker notes:* Time: 3 minutes.<br>There are two sensible ways to build this board.<br>Stay on ML-9. B runs at 32 GT/s. D runs at 32 with the retimer. A runs at 32 only if Juan can take 1.2 inches out of its longest pair. C stays at 16 GT/s, where it works today. A second retimer could rescue C, but the layout notes only reserve space near J8, and it would need an eighth clock output.<br>Move to VL-4. All four links run at 32 with today's placement. D still needs the retimer.<br>On cost, JRC quotes VL-4 at 38 % more for the carrier and BP1 panel set. Backdrilling adds 4 % and two working days on either laminate. I have assumed the 4 % applies to the VL-4 price, which gives 1.44 times what you pay now and 22 working days. Retimer and clock buffer costs are not in these figures.<br>My recommendation is VL-4, for two reasons. The record buffer SSD probably sets how fast the recorder can record, and it is the link ML-9 cannot fix. Also, the digitizer keeps its placement.<br>If Terrence finds that the record buffer does not need more than about 7 GB/s, the case for VL-4 becomes much weaker, and ML-9 with backdrill is a reasonable board.<br>BP1 is built on the same panel as the carrier, so you cannot mix laminates between the two.

---

**Slide 8**

No, the L3 stubs cannot stay: at 32 GT/s they swallow the signal. L10 is fine

Question 2, Juan

Sources: JRC Q26-0318 sections 1 and 3; TN-118 section 3. Curves are an ideal stub (workbook sheet Stubs): they show the shape and are not budget figures.

‹#›

Where the signal leaves each via

L1

L3

L10

L12

L3 today  
79 mil stub

L3 backdrilled  
12 mil at most

L10 today  
11.7 mil stub

Teal carries signal. Red is the stub, a dead end. White is drilled out.

Loss added by one stub (dB)

(chart)

Why now: a stub cancels the signal at the frequency where it is a quarter wave long. For 79 mil that is 19 GHz in theory, and 15 to 17 GHz once the pads load it. At 8 GHz it cost little. At 16 GHz you are on it.  
What to do: backdrill L3 on A and D from the L12 side, leaving 12 mil at most. TN-118 has no usable loss figure above 15 mil.  
L10 needs nothing. The shop cannot backdrill it, but its stub is already under 15 mil. E stays as it is at 16 GT/s.

*Speaker notes:* Time: 4 minutes.<br>Juan asked whether the L3 via stubs can stay. On A and D they cannot.<br>A via that starts on the surface and leaves on L3 still has copper barrel going all the way down to L12. From the JRC stackup, the bottom of L3 is 12.3 mil down in a board that is 91.2 mil over copper, so 78.9 mil of barrel hangs there unused.<br>A signal goes down that barrel, reflects off the open end and comes back. When the stub is a quarter of a wavelength long, the reflection returns exactly upside down and cancels the signal. For 79 mil in this material the simple formula gives 19 GHz. Pads and nearby planes slow the wave in a real via, so expect 15 to 17 GHz. At 16 GT/s you work at 8 GHz, well below it, and lose about half a dB. At 32 GT/s you work at 16 GHz, in the notch. That is why it matters now and did not before.<br>The curves show an ideal stub, so you can see the shape. Do not put those dB values in a budget. TN-118 has no usable per-via figure for a stub above 15 mil at 32 GT/s, so the rule is simply to keep stubs under 15.<br>Backdrilling from the L12 side leaves 8 mil typically and 12 at most. Both are fine.<br>L10 is the good news. JRC cannot backdrill L10 vias. But a signal leaving on L10 has only 11.7 mil of barrel below it, so nothing needs drilling. Channel C passes this test as it is. L10 is the better layer for any new 32 GT/s route if you want to avoid backdrilling.<br>Channel E also has 79 mil stubs on L3, but it stays at 16 GT/s, where 90 mil is allowed. Leave it.

---

**Slide 9**

At 32 GT/s the bay needs a retimer. A redriver buys back no budget

Question 7, Terrence: the bay

Sources: TN-118 section 2; channel sheet note on J8; workbook rows D, D-1 and D-2. Retimer latency and power are typical figures, not from a datasheet.

‹#›

GE-C9  
module

Retimer

J8

BP1-J1

E1.S  
drive

4.80 in, L3  
2 vias

1.00 in, L1

0.45 m cable

2.20 in, L1

Channel 1: +7.7 dB on ML-9, +10.9 on VL-4

Channel 2: +10.0 dB on ML-9, +12.0 on VL-4

As one channel, without a retimer: −7.1 dB on ML-9, −2.0 dB on VL-4

|   | Redriver | Retimer |
|---|---|---|
| What it is | An analog amplifier with a boost | Receives the bits and sends them out clean |
| Noise and jitter | Amplified along with the signal | Left behind. A new channel starts |
| Link training | Takes no part, tuned by hand | Trains on both sides, and lspci can see it |
| In the budget | No allowance in TN-118 | Full 36 dB again on each side |
| Cost to the link | Low delay, low power | Tens of ns each way, a few watts, setup data |

What the retimer adds to the board

One copy of the common clock. U15 has none spare, and GE-C9 does not support SRIS (separate clocks).  
220 nF capacitors on its own transmit pairs, both directions: 16 for an x4.  
Power, reset, and its setup memory.  
One BGA position, 1.00 in before J8. The vias ahead of it still need backdrilling.

*Speaker notes:* Time: 4 minutes.<br>Terrence asked whether a redriver is enough for the drive bay. It is not.<br>The bay link goes through the carrier, a connector, 0.45 m of cable, another connector, the BP1 board and the drive connector. As one channel it is 7.1 dB over on ML-9 and 2.0 dB over on VL-4.<br>A redriver is an amplifier. It makes the signal bigger, but it makes the noise and the jitter bigger too, and it takes no part in link training. The link is still one channel and has to meet one budget. TN-118 gives no allowance for one, so nothing in this budget can be credited to it.<br>A retimer is a full receiver and transmitter. It recovers the bits and sends new ones, so noise and jitter stop there. The link becomes two channels. Each gets the full 36 dB and holds back its own 3 dB.<br>The layout notes reserve space for one device 1.00 inch before J8. With the retimer there, the first channel has 7.7 dB in hand on ML-9 and 10.9 on VL-4. The second has 10.0 and 12.0.<br>What it does to the link: it adds a small delay, typically tens of nanoseconds each way, which an SSD will not notice. The software sees the same drive. lspci shows that a retimer is present, and lane margining can test the retimer's own receivers.<br>What it costs the board: power, a reset, a setup memory, and a clock. The clock is the catch. GE-C9 supports only a common clock, so the retimer must get a copy of the same 100 MHz, and U15 has no output free. It also needs AC capacitors on its own transmit pairs, four pairs in each direction, so 16 capacitors. This does not break the TN-118 rule against a second set. That rule covers the module's own pairs, which already have theirs.

---

**Slide 10**

U15 passes at 8 and 16 GT/s and fails at 32: 0.163 ps against 0.15

Question 6, Anna

Sources: TN-118 section 4; U15 figures from the Tintic parts sheet; limits from the PCIe Base Specification. Workbook sheet Clock.

‹#›

| ps RMS | 8 GT/s | 16 GT/s | 32 GT/s |
|---|---|---|---|
| GE-C9 clock at J1 | 0.30 | 0.22 | 0.11 |
| U15 adds | 0.25 | 0.18 | 0.12 |
| Total, root sum of squares | 0.391 | 0.284 | 0.163 |
| Limit at the device | 1.00 | 0.50 | 0.15 |
| Result with U15 | Pass | Pass | Fail |

Root sum of squares: √(0.11² + 0.12²) = 0.163 ps.  
The limit applies at each device running at 32 GT/s: J5, J6, J7, the bay and the retimer. U22 and the GNSS card at J9 are still fine.  
B passes on loss, but it fails here like the rest. No link is within the specification at 32 GT/s on U15.

Jitter as a share of the limit, with U15 (over 100 % fails)

(chart)

What to look for in the replacement  
Adds 0.10 ps or less with the 32 GT/s common-clock filter. Less is better: at 0.10 the total is already 0.149 ps.  
At least 7 outputs. U15 has 6, all used, and the retimer needs one.  
100 MHz HCSL, and passes spread spectrum (SSC) through.

*Speaker notes:* Time: 2 minutes.<br>Anna asked whether U15 still passes. At 8 and 16 GT/s it does. At 32 GT/s it does not.<br>The clock's jitter at each device is made of two parts: what the module sends, and what the buffer adds. They are independent, so they combine as a root sum of squares, not a plain sum. At 32 GT/s that is 0.11 and 0.12, which gives 0.163 ps. The limit for a common-clock system is 0.15 ps.<br>That is 9 % over. It may well appear to work on the bench, because these are worst-case figures. It would be a poor thing to find in the field.<br>This is a limit on the device receiving the clock, at the rate it runs. The 10GbE controller at 16 GT/s and the GNSS card at 8 GT/s are fine with U15.<br>For the replacement: with 0.11 ps already used by the module, the most a buffer may add is 0.102 ps. Ask for 0.10 or less, measured with the 32 GT/s common-clock filter. A part that adds 0.05 ps would bring the total to 0.12.<br>U15 is a one-to-six buffer and all six outputs are in use: J5, J6, J7, BP1, U22 and J9. The retimer needs a seventh. So even a better six-output part will not do.<br>The 0.15 ps figure comes from the PCIe Base Specification. TG-DR-014 has only the 16 GT/s limit.

---

**Slide 11**

TG-DR-014, rules 1 to 8: five change and three stay

Question 3, Juan (1 of 2)

Applies to links at 32 GT/s. Links at 16 GT/s and below keep rev C, apart from rule 3. "Practice" = a starting value from common 32 GT/s practice, to confirm in a field solver.

‹#›

| Rule | Rev C today | At 32 GT/s |   | Why, and where it comes from |
|---|---|---|---|---|
| 1  Impedance | 85 ohm ±10 % | 85 ohm ±7 % | Changes | JRC offers it free on 12 layers, with a coupon on every panel |
| 2  Reference planes | Solid ground above and below, no splits or voids | Same. On L1 and L12: solid ground on the next layer in | Stays | Wording only. An outer layer has one plane |
| 3  Length | 10.5 in max on ML-9, no calculation under that | No blanket length. Run the workbook for each link. Max on ML-9 / VL-4: A 5.2 / 9.3, B 6.8 / 10.8, C 6.9 / 12.2, D to retimer 9.8 / 17.4 in | Changes | Calculated. At 16 GT/s, 10.5 is also too long for the slot (10.1) and the cabled bay (8.5) |
| 4  P/N matching | 5 mil max, matched where it arises | Same | Stays | 5 mil is under 1 ps. Your worst pair is 4 mil |
| 5  Lane to lane | 1.0 in max across a link | Same | Stays | 1 in is 0.17 ns, against the 5 ns the receiver tolerates |
| 6  Pair to pair | 3 × dielectric height | 5 × dielectric height: 25 mil on L3 and L10, 18 mil on L1 | Changes | Practice. The received signal is weaker, so crosstalk counts for more |
| 7  TX and RX | May share a layer, 5 × height apart | Separate layers where there is room. If shared: grouped, not interleaved, 8 × height (40 mil) | Changes | Practice. A strong transmitter beside a weak receiver is the worst case |
| 8  Via stubs | Allowed, no backdrill | 15 mil max. Backdrill L3 vias from L12, 12 mil max left. L10 as is. Up to 90 mil still allowed at 16 GT/s and below | Changes | TN-118 section 3 and JRC section 3 |

*Speaker notes:* Time: 3 minutes.<br>Juan asked which lines of TG-DR-014 to rewrite. Of 16 rules, 12 change and 4 stay. This slide has the first eight.<br>The last column says where each value comes from. Where it says "Practice", the number is a starting value from common 32 GT/s practice. It does not come from TN-118 or the specification, so check it in a field solver with JRC's stackup before you freeze rev D.<br>Rule 1: JRC holds 7 % at no extra charge on this board, so take it.<br>Rule 3 is the biggest change in habit. At 32 GT/s there is no safe length that covers every link, because the connectors and cards differ so much. Use the workbook. The lengths on the slide are for this board at 85 C, rounded down, with the other items in each link as they are now.<br>Rule 3 also has a problem at 16 GT/s. It says 10.5 inches needs no calculation. With GE-C9 figures on ML-9, a route to the slot passes up to 10.1 inches, and the cabled bay link up to 8.5. None of your current routes is affected, but the rule should be corrected.<br>Rules 4 and 5 stay. Matching within a pair is already tight enough, and your worst pair is 4 mil. Lane-to-lane matching could be far looser than 1 inch, so do not add serpentines to improve it. They only add loss.<br>Rules 6 and 7: the received signal at 32 GT/s can be 8 dB weaker than at 16, so the same crosstalk does more harm. Your files do not give the spacing used on the board, so I could not check it. Juan should. Breakout areas under connectors are exempt, but keep them short.<br>Rule 8 is covered on slide 8. The old 90 mil still applies to links at 16 GT/s and below.

---

**Slide 12**

TG-DR-014, rules 9 to 16: seven change and one stays

Question 3, Juan (2 of 2)

Applies to links at 32 GT/s. Links at 16 GT/s and below keep rev C, apart from rule 3. "Practice" = a starting value from common 32 GT/s practice, to confirm in a field solver.

‹#›

| Rule | Rev C today | At 32 GT/s |   | Why, and where it comes from |
|---|---|---|---|---|
| 9  Signal vias | 4 max per leg | 2 max per leg | Changes | Each costs 0.5 dB, now 0.3. Every channel already uses 2 or none |
| 10  Ground vias | One within 50 mil of each pair | Two per pair, one on each side, within 35 mil | Changes | Practice. Keep them clear of the backdrill |
| 11  Antipads | Round, 10 mil over pad | One oval opening for the pair. On drilled-through layers, at least finished hole + 28 mil (36 for an 8 mil hole) | Changes | JRC: drill is hole + 10, with 9 mil clear all round. Tune the oval in a field solver |
| 12  AC capacitors | 220 nF, 0402, transmit side, no cutout | 220 nF, 0201, with the plane cut out under the pads. Only on the retimer's transmit pairs | Changes | Module pairs have theirs on the module: add none. U22 keeps 0402 at 16 GT/s |
| 13  Glass weave | No rule, 1080 accepted | Spread glass (1067, 1078, 1086) or 2116 beside 32 GT/s pairs. No 1080. If it must stay, route at 10° or more to the weave | Changes | Practice. VL-4 is quoted with 1078 and 2116 |
| 14  Clock | Common clock, 0.5 ps max (16 GT/s filter) | Common clock, 0.15 ps max (32 GT/s filter) | Changes | PCIe Base Specification. U15 fails it |
| 15  Test points | None on the pairs, use a far-end fixture | Same. Add lane margining as the in-system check | Stays | A test pad is another stub |
| 16  Breakout | 3.5 mil neck-down, up to 0.5 in | 3.5 mil neck-down, up to 0.25 in | Changes | Practice. Narrow trace loses more, and the budget assumes full width |

*Speaker notes:* Time: 3 minutes.<br>Rules 9 to 16. Seven change and one stays.<br>Rule 9: a via costs 0.5 dB at 32 GT/s, the same as a third of an inch of ML-9. No channel uses more than two per leg, so two is a limit you already meet.<br>Rule 10: the return current has to change planes next to the signal. One ground via on each side of the pair keeps it symmetrical. 35 mil is close enough to work and still leaves room for the backdrill.<br>Rule 11 follows from backdrilling. The drill is 10 mil wider than the finished hole, and JRC wants 9 mil from its edge to any copper on the layers it passes. That makes the opening at least the finished hole plus 28 mil. For an 8 mil hole that is 36 mil. Compare it with the CAD default for your pad size. It also applies to traces: anything on L5, L8 or L10 near a backdrilled via needs the same 9 mil.<br>Rule 12: A, B and C need no capacitors on the carrier. They are on the module for one direction and on the card or drive for the other. The retimer is the exception. The smaller 0201 part and the cutout under its pads reduce the impedance dip. U22 can keep its 0402 parts. The parts sheet lists C201 to C250 for the U22 transmit pairs, which is 50 positions where an x4 needs 8. Please check that range.<br>Rule 13: in an open glass such as 1080, one side of a pair can run over glass and the other over resin. They then travel at different speeds. At 31 ps per bit that skew matters. Channel B is on L1, over the glass your rule accepts today, so this applies to B if you stay on ML-9.<br>Rule 14: see slide 10.<br>Rule 15 stays.<br>Rule 16: the budget assumes full-width trace. A narrow neck-down loses more per inch, so keep it short.

---

**Slide 13**

At the slot the 32 GT/s eye is closed. The open eye exists only inside the chip

Question 4, Laura

Pictures: a simulation of channel A from its loss figures, with transmit equalization and no noise, crosstalk or reflections. Read the shape, not the millivolts.

‹#›

What you will see  
From the silicon to the slot, 16 GT/s loses 14.5 dB at Nyquist and keeps 19 % of its amplitude. At 32 GT/s on VL-4 it loses 21.0 dB and keeps 9 %. On a scope that is a closed, noisy band, even on a good link.

What the receiver does  
CTLE boosts the high frequencies the board ate. DFE takes off the smear of the last three bits. Training picks the transmit preset to suit. If DFE errors come in bursts, precoding limits them.

Your 25 GHz scope  
Yes for 16 GT/s and below, sidebands, and "is this lane alive". Not for judging a 32 GT/s eye: that takes about 50 GHz. Judge 32 GT/s with lane margining and your VNA.

*Speaker notes:* Time: 3 minutes.<br>Laura asked what she will see at 32 GT/s. At the connector she will see a closed eye, and that is normal.<br>Take channel A, from the silicon on the module to the slot. At 16 GT/s it loses 14.5 dB at the Nyquist frequency, so 19 % of the amplitude of the fastest bits is left. At 32 GT/s on VL-4 it loses 21 dB and 9 % is left. Slow bits arrive much larger than fast ones, they smear into each other, and the eye closes.<br>The three pictures are a simulation of that channel from its loss figures. Left: today's link at the slot. Middle: 32 GT/s at the slot on VL-4. Right: the same 32 GT/s signal at the digitizer chip after the receiver has worked on it. The steps at the edges of the right-hand eye are the DFE switching between bits. All three use a typical transmit preset. Noise, crosstalk and reflections are left out, so real eyes will be worse.<br>The receiver does two things. CTLE, continuous-time linear equalization, is an analog filter that lifts the high frequencies the board took away. DFE, decision feedback equalization, remembers the last three bits and subtracts their leftover tails. The result exists only inside the chip, so no probe can reach it.<br>On the 25 GHz scope: a 32 GT/s signal has its fundamental at 16 GHz and its next harmonic at 48. The scope passes the first and misses the second. Transmitter tests at 32 GT/s are usually done at about 50 GHz, so hire one or use a test house if you need formal results. The scope is still right for 16 GT/s and below. Do not use it to pass the reference clock either. At 0.15 ps the scope's own jitter is likely to be as large, so use a phase noise analyser.<br>Two better tools are to hand. Lane margining, on the next slide, measures the eye inside the receiver. Your VNA export reaches 20 GHz, which covers the 16 GHz point, so it can check the first VL-4 coupons.

---

**Slide 14**

Add error counters, lane margining, heat and cold starts to your procedure

Question 5, Anna

Sources: TN-118 section 5 (pcilmr in BSP 6.12-ge3, AER on by default). Pass values in steps 3 and 6 are a starting proposal, not a specification.

‹#›

|   | Step | How | Passes when |
|---|---|---|---|
| 1 | Speed and width (you do this) | lspci -vv, LnkSta at both ends | 32 GT/s, x8 on A, x4 on B, C and D |
| 2 | Equalization finished | lspci -vv, Phy32Sta line | EquComplete+, and phases 1, 2 and 3 all + |
| 3 | Error counters, before and after | aer\_dev\_correctable and aer\_dev\_fatal / nonfatal in /sys/bus/pci/devices/… | No uncorrectable errors. 10 or fewer correctable per link per day |
| 4 | Margin every lane, cold and hot | pcilmr on each link, saved to a file | No lane stands out from its neighbours. The file is the baseline for later boards |
| 5 | 24 hour copy test (you do this), hot | Enclosure at its hottest, counters logged every minute | Data good, speed never drops, step 3 still passes |
| 6 | Cold starts | 50 power cycles, LnkSta logged each time | Full speed and width, 50 out of 50 |

Why the copy test is not enough  
PCIe resends a damaged packet, so the copy comes out right. A lane at the specification's error limit makes about 2,765 bit errors a day in each direction, and your files still match.

GE-C9 on a rev C board  
Ports default to Auto and will try for 32 GT/s over stubs and U15. In Setup, Advanced, PCIe, set target link speed to 16 GT/s for A to D. You can practise margining there at 16.

*Speaker notes:* Time: 3 minutes.<br>Anna's procedure is a good base. Steps 1 and 5 are hers, and four steps are new.<br>Step 1. lspci should show 32 GT/s and full width at both ends. The digitizer sits in a x16 slot with 8 lanes routed, so lspci may say "downgraded" on width. x8 is correct there.<br>Step 2. Newer lspci versions decode the 32 GT/s status on a line called Phy32Sta. A plus sign after each phase means equalization finished properly.<br>Step 3. AER, advanced error reporting, counts errors the link has repaired. Read the counters on both ends before and after each test. Ten correctable errors per link per day is a suggested starting gate, not a specification number. At the specification limit of one error in 10¹² bits, one lane at 32 GT/s makes about 2,765 errors per day in each direction. A healthy link makes few or none.<br>This is why the copy test alone is not enough. PCIe checks every packet and resends the bad ones. A marginal link copies perfectly, only slightly slower, until a hot day.<br>Step 4. Lane margining moves the receiver's sampling point sideways and up and down until errors start. That tells you how big the real eye is. pcilmr does this and is in the GE-C9 Linux package. Both ends and the retimer have receivers to test. Run it on an idle link with ASPM power saving off. Do not margin SSD 1 while the system is running from it: boot from something else first. Look for a lane that is clearly worse than its neighbours, which usually means a via, solder or glass problem on that lane. Check the options with pcilmr's help page, since they change between versions.<br>Step 5. Run it hot, because loss rises with temperature.<br>Step 6. Training runs afresh on every start, so a link can pass once and fail one time in thirty.<br>On the orange box: GE-C9 fits today's rev C board. Left on Auto, it will try 32 GT/s on links that are not ready for it. Set A to D to 16 GT/s there.

---

**Slide 15**

Both links double, but only for long transfers between two 32 GT/s ends

Question 7, Terrence: what we gain

Workbook sheet Other numbers. GB/s in each direction. "Usable" assumes 90 % of line rate with 256-byte payloads.

‹#›

Usable throughput (GB/s)

(chart)

|   | 16 GT/s | 32 GT/s |
|---|---|---|
| x4 line rate | 7.9 GB/s | 15.8 GB/s |
| x8 line rate | 15.8 GB/s | 31.5 GB/s |
| 1 TB over x4, at the link's limit | 141 s | 71 s |

SSD: long sequential copies get faster  
Offloading a bay drive can take half the time, if the drive itself can keep up. Small random reads barely change, because the flash sets that time.

Digitizer: more room, if the card can use it  
The gain is real only if the card's FPGA runs at 32 GT/s and it produces more than about 14 GB/s. If not, A is fine as it is today.

The record buffer sets the recording rate  
At 32 GT/s the x8 digitizer can deliver 28 GB/s and one x4 SSD can accept 14. With C left at 16, that falls to 7. This is the reason to fix channel C.

The bay can still run at 16 GT/s  
As routed it passes there with 2.5 dB in hand. If 7 GB/s to a removable drive is enough, you can leave the retimer out.


… (the rest is in the original file)
