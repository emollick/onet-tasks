# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LP-212-PL1\_calculations.xlsx

[Open the file](output/LP-212-PL1_calculations.xlsx) · Excel workbook, 216 KB

**Sheet: Summary**

| LP-212-PL1: recommended formula and FD-3 cycle, calculation summary |   |   |   |   |
|---|---|---|---|---|
| Every number on this sheet is read from the calculation sheets behind it. Blue = typed input from a source document; black = formula. |   |   |   |   |
| Expected from lot LP-212-PL1 | Value | Requirement | Result | Where calculated |
| Milled powder, kg | 41.3314 | 40 | PASS | Batch |
| Count, CFU/g | 279,900,391,319.82 | 250000000000 | PASS | Batch |
| Moisture, % KF | 2.8 | 3.5 | PASS | Batch; Secondary hold |
| Water activity, 25 °C | 0.13 | 0.15 | PASS | Secondary hold (25 °C, 6 h) |
| Storage loss 25 °C, 12 weeks, log10 | 0.2301 | 0.3 | PASS | Formula choice (bench pan powder) |
| Storage loss 37 °C, 4 weeks, log10 | 0.7999 | 1 | PASS | Formula choice (bench pan powder) |
| Ingredient cost, USD per kg milled powder | 3.3385 |   |   | Batch |
| Ingredient cost, USD for the lot | 137.986 |   |   | Batch |
| Recommended settings | Value | Limit | Result | Where calculated |
| Formula and ratio | P-7 at 2:1 |   |   | Formula choice; Cycle options |
| Solution to make, kg | 63 |   |   | Batch |
| Filler set weight, kg per tray | 7.39 |   |   | Batch |
| Fill depth, mm | 9.5111 | 12 | PASS | Batch |
| Primary shelf, °C | -5 |   |   | Cycle options, run BL-26-043 |
| Chamber pressure, mTorr | 100 |   |   | Cycle options |
| Expected plateau product temperature, °C | -29 | -28.5 | PASS | Log readings; Cycle options |
| Peak vapor load, kg/h | 8.64 | 10.5 | PASS | Cycle options |
| Ice load, kg | 134.89 | 180 | PASS | Batch |
| Primary drying on FD-3, h, ramp included | 24 |   |   | Cycle options |
| Slot use, h, 1.0 h soak included | 42.0333 | 44 | PASS | FD-3 schedule |
| Slot spare, h | 1.9667 |   |   | FD-3 schedule |
| Read from the dryer logs |   |   |   |   |
| Run | Plateau product temp., °C | Primary drying time, h | FD-3 result |   |
| BL-26-041: P-7, -15 °C, 100 mTorr | -31.4 | 27.83 | FAIL | over the slot |
| BL-26-042: P-8, -15 °C, 100 mTorr | -31.2 | 27.83 | FAIL | over the slot |
| BL-26-043: P-7, -5 °C, 100 mTorr | -29 | 20 | PASS |   |
| BL-26-044: P-8, -5 °C, 100 mTorr | -28.8 | 20 | FAIL | product too warm |
| BL-26-045: P-7, 5 °C, 100 mTorr | -27 | 15.83 | FAIL | product too warm, over vapor limit |
| BL-26-046R: P-8, -25 °C, 100 mTorr | -34 | 47.5 | FAIL | over the slot |
| BL-26-047: P-7, -5 °C, 200 mTorr | -25.9 | 19 | FAIL | product too warm |

**Sheet: Inputs**

| Inputs used by the calculations |   |   |   |
|---|---|---|---|
| Blue values are typed from the source named in column D. Change them here and everything recalculates. |   |   |   |
| Item | Value | Unit | Source |
| Client requirements |   |   |   |
| Count at release, minimum | 250000000000 | CFU/g | FEN-PR-031 rev B s.2 |
| Moisture, maximum | 3.5 | % KF | FEN-PR-031 rev B s.2 |
| Water activity, maximum | 0.15 | 25 °C | FEN-PR-031 rev B s.2 |
| Storage loss at 25 °C, 12 weeks, maximum | 0.3 | log10 | FEN-PR-031 rev B s.2 |
| Storage loss at 37 °C, 4 weeks, maximum | 1 | log10 | FEN-PR-031 rev B s.2 |
| Milled powder from pilot lot, minimum | 40 | kg | FEN-PR-031 rev B s.2 |
| Pilot lot |   |   |   |
| Cell concentrate, net | 120 | kg | FEN-PR-031 rev B s.3 |
| Concentrate solids, target | 20 | % | FEN-PR-031 rev B s.3 (range 19.5 to 20.5) |
| Concentrate solids, low end | 19.5 | % | FEN-PR-031 rev B s.3 |
| Concentrate solids, high end | 20.5 | % | FEN-PR-031 rev B s.3 |
| Concentrate count, target | 140000000000 | CFU/g | FEN-PR-031 rev B s.3 |
| Concentrate count, low end | 135000000000 | CFU/g | FEN-PR-031 rev B s.3 |
| Concentrate count, high end | 145000000000 | CFU/g | FEN-PR-031 rev B s.3 |
| FD-3 slot | 44 | h | FEN-PR-031 rev B s.3, Mon 9 Nov 06:00 to Wed 11 Nov 02:00 |
| Slot start | 2026-11-09 06:00 |   | FEN-PR-031 rev B s.3 |
| FD-3 suite |   |   |   |
| Trays | 24 |   | TP-DS-014 rev 6 s.1 |
| Tray inside area | 0.72 | m² | TP-DS-014 rev 6 s.1 |
| Total tray area | 17.28 | m² | calculated: trays × tray area |
| Fill depth, maximum | 12 | mm | TP-DS-014 rev 6 s.1 |
| Fill depth of the bench tray runs | 10 | mm | BPL-2026-118 bench data, Dryer runs |
| Shelf uniformity, ± | 1.5 | °C | TP-DS-014 rev 6 s.1 |
| Shelf cooling rate, loaded, maximum | 0.4 | °C/min | TP-DS-014 rev 6 s.1 |
| Shelf heating rate, loaded, maximum | 0.5 | °C/min | TP-DS-014 rev 6 s.1 |
| Evacuation to 100 mTorr | 0.7 | h | TP-DS-014 rev 6 s.1 |
| Condenser capacity | 180 | kg ice | TP-DS-014 rev 6 s.1 |
| Vapor rate limit at 100 mTorr | 10.5 | kg/h | TP-DS-014 rev 6 s.1 |
| Vapor rate limit at 200 mTorr | 16 | kg/h | TP-DS-014 rev 6 s.1 |
| Load 24 trays, close door | 1.5 | h | TP-DS-014 rev 6 s.2 |
| Vacuum break and unload | 1.25 | h | TP-DS-014 rev 6 s.2 |
| Heel in T-210 and transfer line | 3 | kg | TP-DS-014 rev 6 s.3 |
| Heel in T-215 and tray filler | 2.5 | kg | TP-DS-014 rev 6 s.3 |
| Milling loss, of cake weight | 0.03 |   | TP-DS-014 rev 6 s.3 |
| Margin below collapse onset | 3 | °C | TP-DS-014 rev 6 s.4a |
| Scale factor, bench primary time to FD-3 | 1.2 | × | TP-DS-014 rev 6 s.4b |
| Cycle steps carried over from the bench runs |   |   |   |
| Shelf at loading | 5 | °C | TP-DS-014 rev 6 s.2; BPL-2026-118 bench data |
| Freeze shelf | -45 | °C | BPL-2026-118 bench data, Dryer runs |
| Freeze hold | 3 | h | BPL-2026-118 bench data, Dryer runs |
| Secondary shelf | 25 | °C | BPL-2026-118 bench data, Dryer runs and Secondary |
| Ramp to secondary | 0.2 | °C/min | BPL-2026-118 bench data, Dryer runs |
| Secondary hold | 6 | h | BPL-2026-118 bench data, Dryer runs and Secondary |
| Endpoint soak on FD-3 | 1 | h | Added here. Run 043 ran 0.83 h past its endpoint before the secondary ramp; 0.83 × 1.20 = 1.0 h |
| Materials |   |   |   |
| Trehalose dihydrate, MW | 378.3 | g/mol | Price list, RM-1140 |
| Trehalose anhydrous, MW | 342.3 | g/mol | Dihydrate less two waters (2 × 18.0) |
| RM-1140 price: Trehalose dihydrate, food grade | 9.8 | USD/kg | Toll materials price list, 1 Oct 2026 |
| RM-1102 price: Sucrose, fine granulated, food grade | 1.45 | USD/kg | Toll materials price list, 1 Oct 2026 |
| RM-1127 price: Maltodextrin DE 10, corn, non-GMO | 2.15 | USD/kg | Toll materials price list, 1 Oct 2026 |
| RM-1155 price: Monosodium glutamate monohydrate, food grade | 4.6 | USD/kg | Toll materials price list, 1 Oct 2026 |
| RM-1163 price: Sodium ascorbate, FCC, crystalline | 21.5 | USD/kg | Toll materials price list, 1 Oct 2026 |

**Sheet: Formula choice**

| Which formula and ratio meet the powder requirements |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Storage loss = log10(week 0) − log10(pull). Stage 1 is 2:1 only; stage 2 compares ratios for P-7 and P-8. |   |   |   |   |   |   |   |   |   |   |
| Stage 1 screen, 2:1 concentrate to solution |   |   |   |   |   |   |   |   |   |   |
| Solution | Code | 25 °C wk 0 | 25 °C wk 12 | 37 °C wk 0 | 37 °C wk 4 | Loss 25 °C, log10 | Loss 37 °C, log10 | Powder moisture, % | aw | Result |
| No-protectant control (0.1% peptone water) | P-0 | 40300000000 | 2430000000 | 40300000000 | 32000000 | 1.2197 | 3.1002 | 4.45 | 0.245 | FAIL: count |
| Skim milk reference (lab comparison only) | P-1 | 353000000000 | 218000000000 | 353000000000 | 64200000000 | 0.2093 | 0.7402 | 3 | 0.14 | FAIL: dairy, lab reference only |
| Sucrose / MSG | P-2 | 276000000000 | 105000000000 | 276000000000 | 6620000000 | 0.4197 | 1.6201 | 3.45 | 0.175 | FAIL: storage |
| Trehalose / MSG | P-3 | 285000000000 | 127000000000 | 285000000000 | 13900000000 | 0.351 | 1.3118 | 3.2 | 0.16 | FAIL: storage |
| Maltodextrin only | P-4 | 134000000000 | 35400000000 | 134000000000 | 1860000000 | 0.5781 | 1.8576 | 2.7 | 0.12 | FAIL: count |
| Sucrose / maltodextrin / MSG | P-5 | 268000000000 | 114000000000 | 268000000000 | 14400000000 | 0.3712 | 1.2698 | 2.95 | 0.14 | FAIL: storage |
| Trehalose / maltodextrin / MSG | P-6 | 277000000000 | 126000000000 | 277000000000 | 18300000000 | 0.3421 | 1.18 | 2.9 | 0.14 | FAIL: storage |
| Trehalose / maltodextrin / MSG / ascorbate | P-7 | 288000000000 | 170000000000 | 288000000000 | 46700000000 | 0.2289 | 0.7901 | 2.75 | 0.125 | PASS |
| Sucrose / maltodextrin / MSG / ascorbate | P-8 | 274000000000 | 151000000000 | 274000000000 | 37000000000 | 0.2588 | 0.8695 | 3 | 0.14 | PASS |
| Stage 2 loading study |   |   |   |   |   |   |   |   |   |   |
| Formula and ratio | Conc. parts per 1 solution | 25 °C wk 0 | 25 °C wk 12 | 37 °C wk 0 | 37 °C wk 4 | Loss 25 °C, log10 | Loss 37 °C, log10 | Powder moisture, % | aw | Result on powder |
| P-7 at 3:1 | 3 | 272000000000 | 116000000000 | 272000000000 | 16400000000 | 0.3701 | 1.2197 | 2.85 | 0.135 | FAIL: storage |
| P-7 at 2:1 | 2 | 282000000000 | 166000000000 | 282000000000 | 44700000000 | 0.2301 | 0.7999 | 2.9 | 0.14 | PASS |
| P-7 at 1:1 | 1 | 213000000000 | 141000000000 | 213000000000 | 46700000000 | 0.1792 | 0.6591 | 2.95 | 0.14 | FAIL: count |
| P-8 at 3:1 | 3 | 262000000000 | 102000000000 | 262000000000 | 10900000000 | 0.4097 | 1.3809 | 3 | 0.145 | FAIL: storage |
| P-8 at 2:1 | 2 | 276000000000 | 152000000000 | 276000000000 | 36400000000 | 0.2591 | 0.8798 | 2.9 | 0.135 | PASS |
| P-8 at 1:1 | 1 | 210000000000 | 129000000000 | 210000000000 | 39000000000 | 0.2116 | 0.7312 | 3 | 0.14 | FAIL: count |
| The same ratios on FD-3 with the whole 120 kg of concentrate |   |   |   |   |   |   |   |   |   |   |
| Formula and ratio | Solution solids, % | Solution blended, kg | Blend, kg | Feed solids, % | Feed density, kg/L | Filled, kg | Fill depth, mm | Milled powder, kg | Ingredient cost, USD/kg powder | Result on FD-3 |
| P-7 at 3:1 | 30 | 40 | 160 | 22.5 | 1.075 | 157.5 | 8.4787 | 35.3828 | 2.6622 | FAIL: under 40 kg |
| P-7 at 2:1 | 30 | 60 | 180 | 23.3333 | 1.08 | 177.5 | 9.5111 | 41.374 | 3.3356 | PASS |
| P-7 at 1:1 | 30 | 120 | 240 | 25 | 1.09 | 237.5 | 12.6094 | 59.3444 | 4.5403 | FAIL: over 12 mm, will not fit |
| P-8 at 3:1 | 30 | 40 | 160 | 22.5 | 1.075 | 157.5 | 8.4787 | 35.4375 | 1.2352 | FAIL: under 40 kg |
| P-8 at 2:1 | 30 | 60 | 180 | 23.3333 | 1.08 | 177.5 | 9.5111 | 41.374 | 1.5501 | PASS |
| P-8 at 1:1 | 30 | 120 | 240 | 25 | 1.09 | 237.5 | 12.6094 | 59.375 | 2.1089 | FAIL: over 12 mm, will not fit |
| Only P-7 and P-8 at 2:1 pass both tables. 3:1 is short on storage and on kilograms. 1:1 is under the count and is too deep for one load. The choice between P-7 and P-8 is made on the dryer: see Cycle options. |   |   |   |   |   |   |   |   |   |   |
| Powder moisture here is from the bench pans. The Batch sheet uses the tray-run moisture (2.8%) for the recommended option, so its yield differs slightly from this screening table. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Log readings**

| Product temperatures and drying times read from the LD-1 logs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Read by formula from the Log data sheet, using the definitions in the lab notes. Run 046 (pump failure) is in the log but not used. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Formula | Primary shelf, °C | Chamber, mTorr | Primary starts, elapsed h | Last log line with P−CM above 5, h | Primary drying time, h | C1 breaks away, h | C2 breaks away, h | E1 (edge) breaks away, h | Plateau C1, °C | Plateau C2, °C | Plateau product temp., °C | Edge E1 plateau, °C | C1 below shelf at endpoint, °C | C2 below shelf at endpoint, °C |
| BL-26-041 | P-7 | -15 | 100 | 5.17 | 27.66 | 27.83 | 25.5 | 25 | 21.66 | -31.4 | -31.6 | -31.4 | -31 | 1.6 | 1.1 |
| BL-26-042 | P-8 | -15 | 100 | 5.17 | 27.66 | 27.83 | 25.66 | 25.16 | 21.83 | -31.2 | -31.5 | -31.2 | -30.8 | 1.9 | 1.2 |
| BL-26-043 | P-7 | -5 | 100 | 5.17 | 19.83 | 20 | 17.83 | 17.5 | 15.16 | -29 | -29.3 | -29 | -28.7 | 2.5 | 1.9 |
| BL-26-044 | P-8 | -5 | 100 | 5.17 | 19.83 | 20 | 18 | 17.66 | 15.33 | -28.8 | -29.1 | -28.8 | -28.5 | 2.9 | 2.2 |
| BL-26-045 | P-7 | 5 | 100 | 5.17 | 15.66 | 15.83 | 13.83 | 13.5 | 11.83 | -27 | -27.4 | -27 | -26.7 | 3.8 | 2.8 |
| BL-26-046R | P-8 | -25 | 100 | 5.17 | 47.33 | 47.5 | 44.66 | 43.83 | 38 | -34 | -34.3 | -34 | -33.6 | 0.8 | 0.6 |
| BL-26-047 | P-7 | -5 | 200 | 5.17 | 18.83 | 19 | 16.66 | 16.33 | 14.16 | -25.9 | -26.2 | -25.9 | -25.5 | 1.9 | 1.4 |
| How each reading is made |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Primary drying time: first PRIMARY line (start of the ramp out of −45 °C) to the first line where Pirani − CM is 5 mTorr or less and stays there to the end of PRIMARY. The shelf ramp is inside this time. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Breakaway: first 10-minute step, with the shelf at setpoint, where the probe rises more than 1.0 °C. On the plateau no step is larger than 0.4 °C. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Plateau product temperature: highest reading of each center probe up to its breakaway; the warmer of C1 and C2 is carried forward. E1 is shown because the FD-3 rule is written for the warmest probe, and FD-3 will carry two edge probes. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Columns O and P show why the endpoint is followed by a soak: at the Pirani endpoint the centers were still about 2 °C or more below a −5 °C shelf in run 043, and came within about 1 °C by the time the ramp started. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

(1 chart on this sheet)

**Sheet: Cycle options**

| Which tested cycle fits FD-3 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each bench run scaled with the FD-3 working rules. A cycle has to pass all three: product temperature, vapor load and slot time. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Formula | Primary shelf, °C | Chamber, mTorr | Collapse onset Tc, °C | Highest allowed product temp., °C | Plateau product temp., °C | Margin below Tc, °C | Peak sublimation, kg/m²·h | Peak vapor load, kg/h | Vapor rate limit, kg/h | Bench primary, h | FD-3 primary, h | Ramp to 25 °C, h | Slot use incl. soak, h | Slot spare, h |
| BL-26-041 | P-7 | -15 | 100 | -25.5 | -28.5 | -31.4 | 5.9 | 0.36 | 6.2208 | 10.5 | 27.83 | 33.396 | 3.3333 | 52.2627 | -8.2627 |
| BL-26-042 | P-8 | -15 | 100 | -28 | -31 | -31.2 | 3.2 | 0.36 | 6.2208 | 10.5 | 27.83 | 33.396 | 3.3333 | 52.2627 | -8.2627 |
| BL-26-043 | P-7 | -5 | 100 | -25.5 | -28.5 | -29 | 3.5 | 0.5 | 8.64 | 10.5 | 20 | 24 | 2.5 | 42.0333 | 1.9667 |
| BL-26-044 | P-8 | -5 | 100 | -28 | -31 | -28.8 | 0.8 | 0.5 | 8.64 | 10.5 | 20 | 24 | 2.5 | 42.0333 | 1.9667 |
| BL-26-045 | P-7 | 5 | 100 | -25.5 | -28.5 | -27 | 1.5 | 0.65 | 11.232 | 10.5 | 15.83 | 18.996 | 1.6667 | 36.196 | 7.804 |
| BL-26-046R | P-8 | -25 | 100 | -28 | -31 | -34 | 6 | 0.21 | 3.6288 | 10.5 | 47.5 | 57 | 4.1667 | 76.7 | -32.7 |
| BL-26-047 | P-7 | -5 | 200 | -25.5 | -28.5 | -25.9 | 0.4 | 0.54 | 9.3312 | 16 | 19 | 22.8 | 2.5 | 40.8333 | 3.1667 |
| What the bench powders looked like |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Formula | Powder count |   | Moisture, % | aw | Survival | Observation |   |   |   |   |   |   |   |   |
| BL-26-041 | P-7 | 283000000000 |   | 2.7 | 0.12 | 0.7311 | Good cake, full height |   |   |   |   |   |   |   |   |
| BL-26-042 | P-8 | 274000000000 |   | 2.9 | 0.14 | 0.6987 | Good cake, full height |   |   |   |   |   |   |   |   |
| BL-26-043 | P-7 | 281000000000 |   | 2.8 | 0.13 | 0.7189 | Good cake, full height. Crumbles through 20 mesh |   |   |   |   |   |   |   |   |
| BL-26-044 | P-8 | 232000000000 |   | 4.6 | 0.26 | 0.6099 | Collapsed layer at tray base, sticky, about a third of tray |   |   |   |   |   |   |   |   |
| BL-26-045 | P-7 | 249000000000 |   | 3.3 | 0.17 | 0.641 | Shrinkage along two edges, glassy spots at base |   |   |   |   |   |   |   |   |
| BL-26-046R | P-8 | 277000000000 |   | 2.7 | 0.12 | 0.7102 | Repeat of 046. Good cake, full height |   |   |   |   |   |   |   |   |
| BL-26-047 | P-7 | 264000000000 |   | 3 | 0.14 | 0.679 | Slight shrinkage at tray base |   |   |   |   |   |   |   |   |
| Room on either side of the −5 °C setpoint (straight-line between tested runs) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Quantity |   |   |   | Value | Unit | How |   |   |   |   |   |   |   |   |   |
| P-7 product temp. per °C of shelf, −15 to −5 |   |   |   | 0.24 | °C/°C | runs 041 and 043 |   |   |   |   |   |   |   |   |   |
| P-7 product temp. per °C of shelf, −5 to +5 |   |   |   | 0.2 | °C/°C | runs 043 and 045 |   |   |   |   |   |   |   |   |   |
| P-7 product temp. per 10 mTorr |   |   |   | 0.31 | °C | runs 043 and 047 |   |   |   |   |   |   |   |   |   |
| Bench primary hours per °C of shelf, −15 to −5 |   |   |   | 0.783 | h/°C | runs 041 and 043 |   |   |   |   |   |   |   |   |   |
| FD-3 slot hours per °C colder shelf |   |   |   | 1.0229 | h/°C | primary × 1.20 plus longer ramp to 25 °C |   |   |   |   |   |   |   |   |   |
| P-7: coldest shelf that still fits 44 h with the soak |   |   |   | -6.9226 | °C | spare hours divided by hours per °C |   |   |   |   |   |   |   |   |   |
| P-7: warmest shelf that keeps the 3 °C margin |   |   |   | -2.5 | °C | spare temperature divided by °C per °C |   |   |   |   |   |   |   |   |   |
| P-8: warmest shelf that keeps the 3 °C margin |   |   |   | -14.1667 | °C | runs 042 and 044 |   |   |   |   |   |   |   |   |   |
| P-8: slot hours at that shelf, without the soak |   |   |   | 50.4102 | h | over 44 h, so no shelf setting works for P-8 |   |   |   |   |   |   |   |   |   |
| P-7 has a usable shelf window of about −7 to −2.5 °C, and −5 °C is the tested point inside it. P-8 has none: cold enough to be safe is too slow for the slot. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Secondary hold**

| Secondary hold: which setting meets moisture, water activity and count |   |   |   |   |   |
|---|---|---|---|---|---|
| P-7 at 2:1, thief samples from trays dried at −5 °C and 100 mTorr. Hour 0 = shelf reaches setpoint. |   |   |   |   |   |
| Shelf, °C | Hold, h | Moisture, % | aw | Count, CFU/g | Result |
| 20 | 0 | 7.3 | 0.45 | 284000000000 | FAIL: moisture, aw |
| 20 | 2 | 5.6 | 0.33 | 287000000000 | FAIL: moisture, aw |
| 20 | 4 | 4.7 | 0.27 | 288000000000 | FAIL: moisture, aw |
| 20 | 6 | 4.1 | 0.22 | 288000000000 | FAIL: moisture, aw |
| 20 | 8 | 3.7 | 0.19 | 285000000000 | FAIL: moisture, aw |
| 25 | 0 | 6.8 | 0.42 | 284000000000 | FAIL: moisture, aw |
| 25 | 2 | 4.6 | 0.26 | 287000000000 | FAIL: moisture, aw |
| 25 | 4 | 3.5 | 0.18 | 284000000000 | FAIL: aw |
| 25 | 6 | 2.8 | 0.13 | 280000000000 | PASS |
| 25 | 8 | 2.5 | 0.11 | 269000000000 | PASS |
| 30 | 0 | 6.1 | 0.37 | 278000000000 | FAIL: moisture, aw |
| 30 | 2 | 3.7 | 0.19 | 266000000000 | FAIL: moisture, aw |
| 30 | 4 | 2.8 | 0.13 | 245000000000 | FAIL: count |
| 30 | 6 | 2.4 | 0.1 | 231000000000 | FAIL: count |
| 30 | 8 | 2.2 | 0.09 | 215000000000 | FAIL: count |
| Two settings pass. 25 °C for 6 h keeps more count than 8 h and leaves 2 h of room to extend. 4 h at 25 °C meets moisture but not water activity, so the hold must not be cut short. |   |   |   |   |   |

**Sheet: Batch**

| Weigh-out, tray loading, yield, count and cost: P-7 at 2:1 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Solution is made 3.0 kg over the 60.0 kg needed because that much stays in T-210 and the line. |   |   |   |   |   |   |   |
| Protectant solution P-7 |   |   |   |   |   |   |   |
| Solution needed at the blend, kg | 60 | 120.0 kg concentrate ÷ 2 |   |   |   |   |   |
| Solution to make, kg | 63 | plus T-210 and line heel |   |   |   |   |   |
| Material | Item | g per 100 g (bench basis) | Exact, kg | Weigh, kg | Price, USD/kg | Cost, USD | Note |
| Process water, RO (total) | RM-1902 | 70 | 43.2718 | 43.27 | 0 | 0 | Bench water less the crystal water brought by RM-1140 |
| Maltodextrin DE 10 | RM-1127 | 12.5 | 7.875 | 7.88 | 2.15 | 16.942 | As-is weight. Not RM-1128 (DE 18) |
| Trehalose dihydrate | RM-1140 | 12.5 | 8.7032 | 8.7 | 9.8 | 85.26 | Bench figure is anhydrous; × 378.3/342.3 |
| Monosodium glutamate monohydrate | RM-1155 | 3 | 1.89 | 1.89 | 4.6 | 8.694 | As-is weight |
| Sodium ascorbate | RM-1163 | 2 | 1.26 | 1.26 | 21.5 | 27.09 | As-is weight, added cold |
| Total |   | 100 | 63 | 63 |   | 137.986 | Weighed total must equal solution to make |
| First water charge, 90% of total | RM-1902 |   | 38.9446 | 38.9 |   |   | Per lab notes |
| Water held back, then to final weight | RM-1902 |   |   | 4.37 |   |   | Plus whatever boils off at 90 °C |
| Blend and trays |   |   |   |   |   |   |   |
| Blend weight, kg | 180 | concentrate + solution |   |   |   |   |   |
| Feed solids, % | 23.3333 | bench measured 23.3% |   |   |   |   |   |
| Filled to trays, kg | 177.5 | less T-215 and filler heel |   |   |   |   |   |
| Average per tray, kg | 7.3958 |   |   |   |   |   |   |
| Filler set weight, kg | 7.39 | rounded down so the last tray is not short |   |   |   |   |   |
| Last tray at set weight, kg | 7.53 | takes what is left |   |   |   |   |   |
| Feed density, kg/L at 8 °C | 1.08 | bench data, Loading |   |   |   |   |   |
| Fill depth, mm | 9.5111 | bench runs were 10 mm; FD-3 maximum 12 mm |   |   |   |   |   |
| Weight that gives 10 mm in one tray, kg | 7.776 | upper limit set for any tray |   |   |   |   |   |
| Blend volume in T-215, L | 166.667 | working range 100 to 400 L |   |   |   |   |   |
| Expected output |   |   |   |   |   |   |   |
| Powder moisture, % | 2.8 | run 043 and the 25 °C / 6 h thief sample, both 2.8% |   |   |   |   |   |
| Dry solids in trays, kg | 41.4167 |   |   |   |   |   |   |
| Dried cake, kg | 42.6097 |   |   |   |   |   |   |
| Milled powder, kg | 41.3314 | less 3% milling loss |   |   |   |   |   |
| Over the 40 kg minimum by, kg | 1.3314 |   |   |   |   |   |   |
| Milled powder from one tray, kg | 1.7221 | losing one tray takes the lot below 40 kg |   |   |   |   |   |
| Milled powder if one tray is lost, kg | 39.6093 |   |   |   |   |   |   |
| Ice to condenser, kg | 134.89 | condenser capacity 180 kg |   |   |   |   |   |
| Feed count at target concentrate, CFU/g | 93,333,333,333.33 |   |   |   |   |   |   |
| Powder count per feed count, run 043 | 2.9989 | 2.81E+11 ÷ 9.37E+10 |   |   |   |   |   |
| Expected powder count, CFU/g | 279,900,391,319.82 | at 1.40E+11 concentrate |   |   |   |   |   |
| at 1.35E+11 concentrate | 269,903,948,772.68 |   |   |   |   |   |   |
| at 1.45E+11 concentrate | 289,896,833,866.95 |   |   |   |   |   |   |
| Survival through drying, run 043 | 0.7189 | per g dry solids |   |   |   |   |   |
| Ingredient cost, USD for the lot | 137.986 | by weight used, including the heel |   |   |   |   |   |
| Ingredient cost, USD per kg milled powder | 3.3385 |   |   |   |   |   |   |
| P-8 at 2:1, cost for comparison |   |   |   |   |   |   |   |
| Ingredient cost, USD for the lot | 64.134 | sucrose in place of trehalose |   |   |   |   |   |
| Ingredient cost, USD per kg milled powder | 1.5517 | same yield assumed |   |   |   |   |   |
| Extra for P-7, USD for the lot | 73.852 |   |   |   |   |   |   |
| Range |   |   |   |   |   |   |   |
| Milled powder at 19.5% concentrate solids, kg | 40.741 | low end of delivery range |   |   |   |   |   |
| Milled powder at 20.5% concentrate solids, kg | 41.9219 | high end of delivery range |   |   |   |   |   |
| Concentrate solids at which the lot drops to 40 kg, % | 18.8725 |   |   |   |   |   |   |
| Concentrate count at which powder drops to 2.5E+11, CFU/g | 125,044,483,985.76 |   |   |   |   |   |   |

**Sheet: FD-3 schedule**

| FD-3 cycle against the 44 h slot |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Durations from the working rules; clock times run from the slot start on Inputs. |   |   |   |   |   |   |   |   |   |   |
| Step | Segment | Shelf from, °C | Shelf to, °C | Rate, °C/min | Chamber, mTorr | Time, h | Elapsed at end, h | Starts | Ends | Basis |
| 0 | Load 24 trays, close door | 5 | 5 |   | atm | 1.5 | 1.5 | 2026-11-09 06:00 | 2026-11-09 07:30 | Data sheet s.2 |
| 1 | Freeze ramp | 5 | -45 | 0.4 | atm | 2.0833 | 3.5833 | 2026-11-09 07:30 | 2026-11-09 09:35 | FD-3 maximum; bench was 0.5 |
| 2 | Freeze hold | -45 | -45 |   | atm | 3 | 6.5833 | 2026-11-09 09:35 | 2026-11-09 12:35 | As bench |
| 3 | Evacuate | -45 | -45 |   | to 100 | 0.7 | 7.2833 | 2026-11-09 12:35 | 2026-11-09 13:17 | Data sheet s.1 |
| 4 | Primary ramp | -45 | -5 | 0.5 | 100 | 1.3333 | 8.6167 | 2026-11-09 13:17 | 2026-11-09 14:37 | As bench; counted inside the primary time |
| 5 | Primary hold | -5 | -5 |   | 100 | 22.6667 | 31.2833 | 2026-11-09 14:37 | 2026-11-10 13:17 | Run 043 × 1.20, less the ramp |
| 6 | Endpoint soak | -5 | -5 |   | 100 | 1 | 32.2833 | 2026-11-10 13:17 | 2026-11-10 14:17 | Run 043 ran 0.83 h past endpoint; × 1.20 |
| 7 | Ramp to secondary | -5 | 25 | 0.2 | 100 | 2.5 | 34.7833 | 2026-11-10 14:17 | 2026-11-10 16:47 | As bench |
| 8 | Secondary hold | 25 | 25 |   | 100 | 6 | 40.7833 | 2026-11-10 16:47 | 2026-11-10 22:47 | Secondary hold sheet |
| 9 | Nitrogen break, unload | 25 | 25 |   | N2 to atm | 1.25 | 42.0333 | 2026-11-10 22:47 | 2026-11-11 00:02 | Data sheet s.2 |
|   | Total slot use |   |   |   |   | 42.0333 |   |   |   |   |
|   | Slot spare |   |   |   |   | 1.9667 |   |   |   | Held in reserve for a slow primary |
|   | Slot use by the data sheet rules alone (no soak) |   |   |   |   | 41.0333 |   |   |   |   |
|   | Latest start of the secondary ramp |   |   |   |   |   | 34.25 |   | 2026-11-10 16:15 | Keeps the full 6 h hold and the unload |
|   | Latest endpoint with a 0.5 h soak |   |   |   |   |   | 33.75 |   | 2026-11-10 15:45 |   |
|   | Primary time available up to that point |   |   |   |   | 26.4667 |   |   |   |   |
|   | as a multiple of the bench time |   |   |   |   | 1.3233 |   |   |   | The rule is 1.20 |
| What to expect to see in primary (run 043 times × 1.20) |   |   |   |   |   |   |   |   |   |   |
|   | Event |   |   |   |   | Primary, h |   |   | Clock |   |
|   | Edge probes climb away toward the shelf |   |   |   |   | 18.192 |   |   | 2026-11-10 07:28 |   |
|   | First center probe climbs away |   |   |   |   | 21 |   |   | 2026-11-10 10:17 |   |
|   | Last center probe climbs away |   |   |   |   | 21.396 |   |   | 2026-11-10 10:40 |   |
|   | Pirani endpoint |   |   |   |   | 24 |   |   | 2026-11-10 13:17 |   |
| Effect of the likely upsets at the −5 °C setpoint |   |   |   |   |   |   |   |   |   |   |
|   | Case |   |   |   |   | Value |   |   |   | Comment |
|   | Center product temp., shelf +1.5 °C (uniformity limit), °C |   |   |   |   | -28.7 |   |   |   | Limit −28.5 °C. Slope from runs 043 and 045 (−5 to +5 °C) |
|   | Center product temp., chamber at 110 mTorr, °C |   |   |   |   | -28.69 |   |   |   | Reason for the ±10 mTorr band |
|   | Edge product temp. in run 043, °C |   |   |   |   | -28.7 |   |   |   | 0.2 °C inside the limit: the edge probes will reach it first |
|   | Edge product temp., shelf +1.5 °C, °C |   |   |   |   | -28.4 |   |   |   | Just over the limit, still 2.9 °C below Tc. This is why the limits table has a shelf step |
|   | Product temp. change for a 2 °C colder shelf, °C |   |   |   |   | -0.48 |   |   |   | First response in the limits table |
|   | Slot hours used if the shelf is 2 °C colder for all of primary |   |   |   |   | 2.0459 |   |   |   | About the whole reserve; less if the step is made late |

**Sheet: Log data**

| run\_id | formula | timestamp | elapsed\_h | step | shelf\_sp\_C | shelf\_C | TC\_C1\_C | TC\_C2\_C | TC\_E1\_C | CM\_mTorr | Pirani\_mTorr | condenser\_C | primary\_h | Pirani\_minus\_CM | C1\_rise\_next10min |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BL-26-041 | P-7 | 2026-07-20 13:10 | 0 | FREEZE RAMP | 5 | 4.8 | 4.9 | 5 | 5.2 |   |   | -61.6 |   |   |   |
| BL-26-041 | P-7 | 2026-07-20 13:20 | 0.17 | FREEZE RAMP | 0 | -0.1 | 5 | 4.9 | 5.2 |   |   | -61.7 |   |   |   |
| BL-26-041 | P-7 | 2026-07-20 13:30 | 0.33 | FREEZE RAMP | -5 | -5 | 4.1 | 4 | 4.2 |   |   | -62.3 |   |   |   |
| BL-26-041 | P-7 | 2026-07-20 13:40 | 0.5 | FREEZE RAMP | -10 | -10 | -1 | -1.2 | -0.9 |   |   | -62 |   |   |   |
| BL-26-041 | P-7 | 2026-07-20 13:50 | 0.67 | FREEZE RAMP | -15 | -15.1 | -5.1 | -5.2 | -4.9 |   |   | -61.7 |   |   |   |
| BL-26-041 | P-7 | 2026-07-20 14:00 | 0.83 | FREEZE RAMP | -20 | -20 | -5.1 | -5.3 | -4.8 |   |   | -62 |   |   |   |
| BL-26-041 | P-7 | 2026-07-20 14:10 | 1 | FREEZE RAMP | -25 | -24.8 | -5.1 | -5.2 | -4.9 |   |   | -62.4 |   |   |   |
| BL-26-041 | P-7 | 2026-07-20 14:20 | 1.17 | FREEZE RAMP | -30 | -30 | -5 | -5.1 | -4.8 |   |   | -61.9 |   |   |   |
| BL-26-041 | P-7 | 2026-07-20 14:30 | 1.33 | FREEZE RAMP | -35 | -35 | -5.1 | -5.2 | -4.9 |   |   | -62.3 |   |   |   |
| BL-26-041 | P-7 | 2026-07-20 14:40 | 1.5 | FREEZE RAMP | -40 | -40 | -10.7 | -10.8 | -10.4 |   |   | -62.6 |   |   |   |
| BL-26-041 | P-7 | 2026-07-20 14:50 | 1.67 | FREEZE RAMP | -45 | -45 | -17 | -17.1 | -16.9 |   |   | -62.3 |   |   |   |
| BL-26-041 | P-7 | 2026-07-20 15:00 | 1.83 | FREEZE HOLD | -45 | -44.7 | -23.2 | -23.4 | -23.2 |   |   | -62 |   |   |   |
| BL-26-041 | P-7 | 2026-07-20 15:10 | 2 | FREEZE HOLD | -45 | -45.1 | -29.7 | -29.7 | -29.5 |   |   | -62.3 |   |   |   |
| BL-26-041 | P-7 | 2026-07-20 15:20 | 2.17 | FREEZE HOLD | -45 | -44.9 | -36.1 | -36.2 | -35.8 |   |   | -61.8 |   |   |   |
| BL-26-041 | P-7 | 2026-07-20 15:30 | 2.33 | FREEZE HOLD | -45 | -44.8 | -42.4 | -42.4 | -42.2 |   |   | -61.9 |   |   |   |
| BL-26-041 | P-7 | 2026-07-20 15:40 | 2.5 | FREEZE HOLD | -45 | -45 | -44.6 | -44.6 | -44.4 |   |   | -62.4 |   |   |   |
| BL-26-041 | P-7 | 2026-07-20 15:50 | 2.67 | FREEZE HOLD | -45 | -45.1 | -44.6 | -44.6 | -44.4 |   |   | -62 |   |   |   |
| BL-26-041 | P-7 | 2026-07-20 16:00 | 2.83 | FREEZE HOLD | -45 | -45 | -44.5 | -44.7 | -44.5 |   |   | -62.1 |   |   |   |
| BL-26-041 | P-7 | 2026-07-20 16:10 | 3 | FREEZE HOLD | -45 | -45 | -44.6 | -44.7 | -44.5 |   |   | -61.8 |   |   |   |
| BL-26-041 | P-7 | 2026-07-20 16:20 | 3.17 | FREEZE HOLD | -45 | -44.9 | -44.6 | -44.7 | -44.4 |   |   | -61.6 |   |   |   |
| BL-26-041 | P-7 | 2026-07-20 16:30 | 3.33 | FREEZE HOLD | -45 | -45.1 | -44.5 | -44.7 | -44.4 |   |   | -62.3 |   |   |   |
| BL-26-041 | P-7 | 2026-07-20 16:40 | 3.5 | FREEZE HOLD | -45 | -44.8 | -44.6 | -44.7 | -44.4 |   |   | -61.5 |   |   |   |
| BL-26-041 | P-7 | 2026-07-20 16:50 | 3.67 | FREEZE HOLD | -45 | -45 | -44.5 | -44.7 | -44.5 |   |   | -62.3 |   |   |   |
| BL-26-041 | P-7 | 2026-07-20 17:00 | 3.83 | FREEZE HOLD | -45 | -45.2 | -44.6 | -44.7 | -44.4 |   |   | -61.7 |   |   |   |
| BL-26-041 | P-7 | 2026-07-20 17:10 | 4 | FREEZE HOLD | -45 | -45 | -44.6 | -44.6 | -44.4 |   |   | -62.2 |   |   |   |
| BL-26-041 | P-7 | 2026-07-20 17:20 | 4.17 | FREEZE HOLD | -45 | -45.2 | -44.6 | -44.7 | -44.4 |   |   | -61.9 |   |   |   |
| BL-26-041 | P-7 | 2026-07-20 17:30 | 4.33 | FREEZE HOLD | -45 | -45.2 | -44.6 | -44.6 | -44.5 |   |   | -62.2 |   |   |   |
| BL-26-041 | P-7 | 2026-07-20 17:40 | 4.5 | FREEZE HOLD | -45 | -45.3 | -44.6 | -44.6 | -44.4 |   |   | -62 |   |   |   |
| BL-26-041 | P-7 | 2026-07-20 17:50 | 4.67 | FREEZE HOLD | -45 | -45 | -44.6 | -44.7 | -44.4 |   |   | -61.7 |   |   |   |
| BL-26-041 | P-7 | 2026-07-20 18:00 | 4.83 | EVACUATE | -45 | -45.3 | -44.6 | -44.5 | -44.3 | 176 | 263 | -62.5 |   |   |   |
| BL-26-041 | P-7 | 2026-07-20 18:10 | 5 | EVACUATE | -45 | -45 | -44.5 | -44.5 | -44.3 | 114 | 171 | -61.9 |   |   |   |
| BL-26-041 | P-7 | 2026-07-20 18:20 | 5.17 | PRIMARY | -45 | -45 | -44.5 | -44.5 | -44.5 | 100 | 158 | -61.8 | 0 | 58 |   |
| BL-26-041 | P-7 | 2026-07-20 18:30 | 5.33 | PRIMARY | -40 | -40 | -42.5 | -42.7 | -42.3 | 100 | 159 | -62.8 | 0.16 | 59 |   |
| BL-26-041 | P-7 | 2026-07-20 18:40 | 5.5 | PRIMARY | -35 | -35.1 | -39.7 | -39.9 | -39.2 | 100 | 160 | -62 | 0.33 | 60 |   |
| BL-26-041 | P-7 | 2026-07-20 18:50 | 5.67 | PRIMARY | -30 | -30 | -37.8 | -38.1 | -37.3 | 100 | 159 | -61.3 | 0.5 | 59 |   |
| BL-26-041 | P-7 | 2026-07-20 19:00 | 5.83 | PRIMARY | -25 | -25.2 | -36.9 | -37.1 | -36.4 | 100 | 158 | -61.4 | 0.66 | 58 |   |
| BL-26-041 | P-7 | 2026-07-20 19:10 | 6 | PRIMARY | -20 | -19.9 | -36 | -36.3 | -35.4 | 99 | 157 | -61 | 0.83 | 58 |   |
| BL-26-041 | P-7 | 2026-07-20 19:20 | 6.17 | PRIMARY | -15 | -15.1 | -35.1 | -35.3 | -34.6 | 100 | 159 | -60.7 | 1 | 59 | 0.2 |
| BL-26-041 | P-7 | 2026-07-20 19:30 | 6.33 | PRIMARY | -15 | -15.2 | -34.9 | -35.2 | -34.5 | 100 | 159 | -61.1 | 1.16 | 59 | 0.2 |
| BL-26-041 | P-7 | 2026-07-20 19:40 | 6.5 | PRIMARY | -15 | -14.9 | -34.7 | -35.1 | -34.4 | 100 | 159 | -61.4 | 1.33 | 59 | 0.1 |
| BL-26-041 | P-7 | 2026-07-20 19:50 | 6.67 | PRIMARY | -15 | -15.1 | -34.6 | -34.9 | -34.1 | 100 | 159 | -61.1 | 1.5 | 59 | 0.1 |
| BL-26-041 | P-7 | 2026-07-20 20:00 | 6.83 | PRIMARY | -15 | -15.1 | -34.5 | -34.9 | -34.2 | 100 | 159 | -60.4 | 1.66 | 59 | 0.1 |
| BL-26-041 | P-7 | 2026-07-20 20:10 | 7 | PRIMARY | -15 | -15 | -34.4 | -34.8 | -33.9 | 100 | 159 | -61.1 | 1.83 | 59 | 0.1 |
| BL-26-041 | P-7 | 2026-07-20 20:20 | 7.17 | PRIMARY | -15 | -15.2 | -34.3 | -34.7 | -33.8 | 99 | 159 | -60.5 | 2 | 60 | 0 |
| BL-26-041 | P-7 | 2026-07-20 20:30 | 7.33 | PRIMARY | -15 | -14.9 | -34.3 | -34.6 | -33.8 | 100 | 159 | -60.6 | 2.16 | 59 | 0.1 |
| BL-26-041 | P-7 | 2026-07-20 20:40 | 7.5 | PRIMARY | -15 | -14.9 | -34.2 | -34.5 | -33.7 | 100 | 160 | -60.9 | 2.33 | 60 | 0.2 |
| BL-26-041 | P-7 | 2026-07-20 20:50 | 7.67 | PRIMARY | -15 | -15.2 | -34 | -34.4 | -33.7 | 100 | 159 | -61 | 2.5 | 59 | -0.1 |
| BL-26-041 | P-7 | 2026-07-20 21:00 | 7.83 | PRIMARY | -15 | -15.3 | -34.1 | -34.4 | -33.6 | 101 | 160 | -61.1 | 2.66 | 59 | 0.2 |
| BL-26-041 | P-7 | 2026-07-20 21:10 | 8 | PRIMARY | -15 | -14.8 | -33.9 | -34.2 | -33.5 | 100 | 159 | -61.4 | 2.83 | 59 | 0 |
| BL-26-041 | P-7 | 2026-07-20 21:20 | 8.17 | PRIMARY | -15 | -14.9 | -33.9 | -34.1 | -33.4 | 100 | 159 | -61.4 | 3 | 59 | 0 |
| BL-26-041 | P-7 | 2026-07-20 21:30 | 8.33 | PRIMARY | -15 | -15 | -33.9 | -34.1 | -33.3 | 100 | 159 | -61 | 3.16 | 59 | 0.1 |
| BL-26-041 | P-7 | 2026-07-20 21:40 | 8.5 | PRIMARY | -15 | -15.1 | -33.8 | -34.1 | -33.3 | 100 | 159 | -61.3 | 3.33 | 59 | 0.2 |
| BL-26-041 | P-7 | 2026-07-20 21:50 | 8.67 | PRIMARY | -15 | -15 | -33.6 | -34 | -33.2 | 100 | 158 | -60.9 | 3.5 | 58 | -0.1 |
| BL-26-041 | P-7 | 2026-07-20 22:00 | 8.83 | PRIMARY | -15 | -14.9 | -33.7 | -34 | -33.2 | 100 | 159 | -61.1 | 3.66 | 59 | 0.1 |
| BL-26-041 | P-7 | 2026-07-20 22:10 | 9 | PRIMARY | -15 | -14.9 | -33.6 | -34 | -33.1 | 100 | 159 | -60.7 | 3.83 | 59 | 0 |
| BL-26-041 | P-7 | 2026-07-20 22:20 | 9.17 | PRIMARY | -15 | -15.2 | -33.6 | -33.9 | -33.1 | 100 | 159 | -61.4 | 4 | 59 | 0.1 |
| BL-26-041 | P-7 | 2026-07-20 22:30 | 9.33 | PRIMARY | -15 | -15 | -33.5 | -33.7 | -33 | 100 | 159 | -60.9 | 4.16 | 59 | 0.1 |
| BL-26-041 | P-7 | 2026-07-20 22:40 | 9.5 | PRIMARY | -15 | -15.2 | -33.4 | -33.8 | -32.9 | 99 | 158 | -60.6 | 4.33 | 59 | 0.1 |
| BL-26-041 | P-7 | 2026-07-20 22:50 | 9.67 | PRIMARY | -15 | -15 | -33.3 | -33.8 | -32.9 | 100 | 159 | -61 | 4.5 | 59 | 0 |

… (1,726 more rows and more columns in the original file)

## LP-212-PL1\_formula\_and\_cycle\_sheet.docx

[Open the file](output/LP-212-PL1_formula_and_cycle_sheet.docx) · Word document, 143 KB

Cane Run Fermentation & Nutrition for Fairlead Equine Nutrition. October 2026, for sign-off. Requirements: FEN-PR-031 rev B. Bench data: BPL-2026-118. Dryer: TP-DS-014 rev 6. Calculations: LP-212-PL1_calculations.xlsx.

#### 1. Recommendation

Use **protectant P-7** (trehalose, maltodextrin, MSG, ascorbate) at **2 parts concentrate to 1 part solution**. Dry at **−5 °C shelf and 100 mTorr**, then **25 °C for 6 hours**. This is the only tested combination that meets every powder requirement, keeps the product cold enough and fits the 44 h slot. The cycle takes 42.0 h and leaves 2.0 h in reserve.

| **Expected from the lot** | **Expected**                                                            | **Required**        |
|---------------------------|-------------------------------------------------------------------------|---------------------|
| Milled powder             | 41.3 kg (40.7 to 41.9 over the concentrate solids range)                | at least 40 kg      |
| Count at release          | 2.8 × 10¹¹ CFU/g (2.7 to 2.9 over the concentrate count range)          | at least 2.5 × 10¹¹ |
| Moisture; water activity  | 2.8%; 0.13                                                              | at most 3.5%; 0.15  |
| Storage loss              | 0.23 log₁₀ at 25 °C, 12 weeks; 0.80 log₁₀ at 37 °C, 4 weeks             | at most 0.30; 1.00  |
| Ingredient cost           | **\$3.34 per kg milled powder** (\$138 for the lot, October price list) | none set            |

**The yield margin is less than one tray.** The lot is 1.3 kg over the minimum and each tray gives 1.7 kg, so losing one tray leaves 39.6 kg. All 120 kg of concentrate and all 24 trays have to go in.

#### 2. Weigh-out: 63.0 kg of P-7 solution for 120.0 kg of concentrate

The blend takes 60.0 kg. The other 3.0 kg stays in T-210 and the transfer line.

| **Add** | **Item** | **Material**                            | **Formula, % w/w** | **Weigh, kg** | **Cost, USD** |
|---------|----------|-----------------------------------------|--------------------|---------------|---------------|
| 1       | RM-1902  | Process water, RO, first charge         | 70.0 in total      | 38.9          | 0.00          |
| 2       | RM-1127  | Maltodextrin DE 10 (not RM-1128, DE 18) | 12.5               | 7.88          | 16.94         |
| 3       | RM-1140  | Trehalose **dihydrate**                 | 12.5 as anhydrous  | 8.70          | 85.26         |
| 4       | RM-1155  | Monosodium glutamate monohydrate        | 3.0                | 1.89          | 8.69          |
| 5       | RM-1163  | Sodium ascorbate (after cooling)        | 2.0                | 1.26          | 27.09         |
| 6       | RM-1902  | Process water, RO, cold, to 63.0 kg net |                    | 4.37          | 0.00          |
|         |          | **Total**                               | **100.0**          | **63.00**     | **137.99**    |

The lab formula is written for anhydrous trehalose. RM-1140 carries crystal water, so 7.875 kg becomes 8.70 kg and the water is cut by the same 0.83 kg. Stock on hand covers every item.

#### 3. Make-up and order of addition

| **When**             | **Step**                                                                                                                                                                                                       |
|----------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Sun 8 Nov 15:00**  | Receive four 30 kg totes at 2 to 8 °C. Check net weights, solids (19.5 to 20.5%) and count (1.35 to 1.45 × 10¹¹ CFU/g) on the lot certificate. Call Ama if any is outside. Keep at 2 to 8 °C; use within 24 h. |
| **Mon 9 Nov 00:30†** | **T-210.** Charge 38.9 kg water and warm to 50 °C. Sift in maltodextrin with good agitation, then add trehalose, then MSG, each dissolved before the next.                                                     |
|                      | Hold at 90 °C for 10 min. Cool to 10 °C.                                                                                                                                                                       |
|                      | Under nitrogen, add the ascorbate **only now**; added before the heat step it turned a bench batch brown. Bring to 63.0 kg net with cold water (4.37 kg plus whatever boiled off).                             |
| **by 04:15**         | **T-215**, jacket at 8 °C. Charge all 120.0 kg of concentrate, slow stirring.                                                                                                                                  |
| **04:30**            | Add 60.0 kg of solution over 10 to 15 min at 8 °C, slow stirring. If net concentrate is not 120.0 kg, add half its weight.                                                                                     |
| **04:45**            | Rest 30 min. Take a feed sample for solids and count.                                                                                                                                                          |
| **05:15 to 06:45†**  | Fill trays. **The freeze ramp must start within 4 h of 04:30**, so by 08:30. Planned start is 07:30.                                                                                                           |

#### 4. Tray loading

| **Trays**           | 24, all six shelves, 4 per shelf (17.28 m²)                                                                                               |
|---------------------|-------------------------------------------------------------------------------------------------------------------------------------------|
| **Filler setpoint** | **7.39 kg per tray**; the last tray takes what is left, about 7.5 kg. Total to trays 177.5 kg after the 2.5 kg T-215 and filler heel      |
| **Fill depth**      | 9.5 mm. Bench trays were 10 mm, so no tray goes over 7.75 kg (10 mm)                                                                      |
| **Midway check**    | After tray 12, compare the weight dispensed with the weight left and trim the setpoint if the last tray would fall outside 7.0 to 7.75 kg |
| **Probes**          | Centers on shelves 1, 3, 4 and 6. Edges on shelves 1 and 6, 30 mm from the tray edge as on the bench                                      |

#### 5. FD-3 cycle

Times are planned; steps 5, 6 and 8 also have conditions that must be met before moving on.

| **Step** | **Segment**            | **Shelf setpoint, °C** | **Ramp, °C/min** | **Chamber, mTorr** | **Time, h:min** | **Planned end** | **Move on when**                                                                            |
|----------|------------------------|------------------------|------------------|--------------------|-----------------|-----------------|---------------------------------------------------------------------------------------------|
| 0        | Load, close door       | +5                     | hold             | atm                | 1:30            | Mon 07:30       | Door closed, all 6 probes reading                                                           |
| 1        | Freeze ramp            | +5 to −45              | 0.4              | atm                | 2:05            | Mon 09:35       | Shelf at −45                                                                                |
| 2        | Freeze hold            | −45                    | hold             | atm                | 3:00            | Mon 12:35       | 3 h done and all probes at −42 or colder†                                                   |
| 3        | Evacuate               | −45                    | hold             | to 100             | 0:42            | Mon 13:17       | CM-301 steady at 100                                                                        |
| 4        | Primary ramp           | −45 to −5              | 0.5              | 100                | 1:20            | Mon 14:37       | Shelf at −5                                                                                 |
| 5        | Primary hold           | −5                     | hold             | 100                | 22:40           | Tue 13:17       | Time done **and** Pirani − CM at 5 mTorr or less                                            |
| 6        | Endpoint soak          | −5                     | hold             | 100                | 1:00            | Tue 14:17       | Pirani − CM stayed at 5 or less throughout **and** all 4 center probes within 2 °C of shelf |
| 7        | Ramp to secondary      | −5 to +25              | 0.2              | 100                | 2:30            | Tue 16:47       | Shelf at +25                                                                                |
| 8        | Secondary hold         | +25                    | hold             | 100                | 6:00            | Tue 22:47       | 6 h from shelf reaching +25, not less                                                       |
| 9        | Nitrogen break, unload | +25                    | hold             | N₂ to atm          | 1:15            | Wed 00:02       | Cake in foil-lined drums                                                                    |

Primary drying (steps 4 and 5) is 24.0 h: 20.0 h in bench run BL-26-043, shelf ramp included, × 1.20 for FD-3. The slot ends Wed 02:00.

**Latest start for step 7 is Tue 16:15.** If primary runs late, the soak may be cut to 30 min, so the endpoint has to be reached by 15:45. If it will be later than that, stay at −5 °C and 100 mTorr and call Ama. Do not raise the shelf, skip the endpoint or shorten step 8 to catch up. If the shelf has been stepped down to −7 °C, step 7 starts from there and takes 2:40, so its latest start is 16:05.

#### 6. Limits to hold during the run

| **Watch**                                     | **Expect**                                        | **Limit**                            | **If it goes past**                                                                                                                        |
|-----------------------------------------------|---------------------------------------------------|--------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------|
| **Warmest probe still in ice, steps 4 and 5** | Centers −29.0 °C, edges −28.7 °C at their warmest | **−28.5 °C**                         | Lower the shelf 2 °C to −7 °C, log the time, call Ama; she decides any further step. At −27.5 °C† set the shelf to −15 °C and call at once |
| **Chamber pressure, CM-301**                  | 100 mTorr                                         | 90 to 110 mTorr†                     | Over 110 for 10 min: shelf to −15 °C until control returns. Over 150, or pump failure: shelf to −45 °C. Call Ama                           |
| **Shelf**                                     | Setpoint                                          | ± 1.5 °C                             | Correct; treat as a probe alarm if the product warms                                                                                       |
| **Vapor and ice load**                        | 8.6 kg/h at peak; 135 kg ice                      | 10.5 kg/h; 180 kg                    | Shows up as rising pressure: act as above                                                                                                  |
| **Condenser**                                 | −60 °C                                            | −50 °C†                              | Call Ama at once                                                                                                                           |
| **Secondary hold**                            | Probes about 24 °C after 3 h                      | 6 to 8 h; never above 25 °C setpoint | Over 8 h or 25 °C costs count. Under 6 h misses water activity                                                                             |

**Telling a dry probe from a warm one.** In ice, a probe creeps up by a few tenths of a degree per 10 min at most. When its spot is dry it climbs more than 1 °C in 10 min toward the shelf, and the −28.5 °C limit no longer applies to it. Expect edges to do this from about Tue 07:30 and centers from about 10:15 to 10:40. A climb many hours earlier on one probe alone usually means it has come loose: go by the others.

**What the probes should show: bench run BL-26-043 with its times × 1.20, on the FD-3 clock**

(picture: Shelf, center and edge probe temperatures and Pirani minus CM through primary drying for run BL-26-043, times scaled by 1.20, with the -28.5 C limit and the 5 mTorr endpoint)

**After unloading.** Check every tray. Keep any shrunken, glassy or sticky cake out of the mill and call Ama. Mill through 20 mesh and pack in foil, under nitrogen throughout. In open air at 45% RH the powder went from 2.8% to 4.1% moisture in 25 min. Test moisture, water activity and count before release.

#### 7. Why this formula and this cycle

**Formula.** Only P-7 and P-8, the two with ascorbate, passed both storage limits among the dairy-free solutions. The same formulas without it lost 0.34 to 0.37 log at 25 °C. P-8 uses sucrose and would save \$74 on the lot (\$1.55 per kg), but it starts to collapse at −28.0 °C against −25.5 °C for P-7. With the 3 °C margin P-8 must stay below −31.0 °C, and interpolating between its runs, the warmest shelf that does so is about −14 °C, which needs 50 h.

**Ratio.** At 3:1, P-7 lost 0.37 log at 25 °C and 1.22 at 37 °C, and the lot would give only 35 kg. At 1:1 the count was 2.1 × 10¹¹, and the batch would be 12.6 mm deep against a 12 mm maximum.

**Cycle.** Each bench run, scaled to FD-3 with the data sheet rules:

| **Run** | **Formula, shelf, pressure** | **Product, °C** | **Limit, °C** | **Bench primary, h** | **FD-3 slot, h** | **Peak vapor, kg/h** | **Result**                             |
|---------|------------------------------|-----------------|---------------|----------------------|------------------|----------------------|----------------------------------------|
| 041     | P-7, −15 °C, 100 mTorr       | −31.4           | −28.5         | 27.8                 | 52.3             | 6.2                  | Over the slot                          |
| **043** | **P-7, −5 °C, 100 mTorr**    | **−29.0**       | **−28.5**     | **20.0**             | **42.0**         | **8.6**              | **Meets all; good cake**               |
| 045     | P-7, +5 °C, 100 mTorr        | −27.0           | −28.5         | 15.8                 | 36.2             | 11.2                 | Too warm, over 10.5 kg/h; glassy spots |
| 047     | P-7, −5 °C, 200 mTorr        | −25.9           | −28.5         | 19.0                 | 40.8             | 9.3                  | Too warm; shrank at base               |
| 042     | P-8, −15 °C, 100 mTorr       | −31.2           | −31.0         | 27.8                 | 52.3             | 6.2                  | Over the slot                          |
| 044     | P-8, −5 °C, 100 mTorr        | −28.8           | −31.0         | 20.0                 | 42.0             | 8.6                  | Too warm; a third collapsed            |
| 046R    | P-8, −25 °C, 100 mTorr       | −34.0           | −31.0         | 47.5                 | 76.7             | 3.6                  | Over the slot                          |

A P-7 shelf colder than about −7 °C would not fit the slot, and one warmer than about −2.5 °C would use up the temperature margin. −5 °C sits between them and is the point we tested. Slot hours include a 1 h soak that is not in the data sheet rules: run 043 also ran on for 0.83 h past its endpoint before warming.

**Secondary.** 25 °C for 6 h gave 2.8% moisture, 0.13 water activity and 2.80 × 10¹¹ CFU/g. Stopping at 4 h missed water activity (0.18), 20 °C was still at 3.7% moisture after 8 h, and 30 °C for 4 h dropped the count to 2.45 × 10¹¹.

#### 8. What is still uncertain

- **Product temperature is the tightest limit.** Centers have 0.5 °C in hand and edges 0.2 °C. A shelf running 1.5 °C warm would put the edges at about −28.4 °C, just over our limit but still 2.9 °C below collapse. The 2 °C shelf step is there for that; used for all of primary it costs about 2 h, which is the whole reserve.

- **Storage was measured on powder from 5 mm pans**, not from trays. The tray powder matched it on count, moisture and water activity, but the pilot stability pulls will be the first storage data on tray-dried powder.

- **For Hector to confirm by 2 November:** 90 min to fill 24 trays, 3¾ h for the kettle batch, and whether the 11 November booking could start a few hours late if primary runs long.

#### 9. Sign-off

Signing approves the formula, ratio, weigh-out and FD-3 cycle above for lot LP-212-PL1.

| **Name**       | **Role**                                               | **Signature** | **Date** |
|----------------|--------------------------------------------------------|---------------|----------|
| Linda Guerrero | Product Development, Fairlead Equine Nutrition         |               |          |
| Ama Johnston   | Bioprocess Engineer, Cane Run Fermentation & Nutrition |               |          |
