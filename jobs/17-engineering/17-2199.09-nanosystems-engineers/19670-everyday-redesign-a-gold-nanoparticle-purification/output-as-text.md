# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CR-26-052\_GC-40\_process\_design.xlsx

[Open the file](output/CR-26-052_GC-40_process_design.xlsx) · Excel workbook, 111 KB

**Sheet: Summary**

| CR-26-052  GC-40 purification redesign |   |   |   |   |   |
|---|---|---|---|---|---|
| SK-310, 240 L batch at OD 1.0, 120 batches per year. Draft for MPI-0417 Rev G. |   |   |   |   |   |
| Targets in the request |   |   |   |   |   |
|   | Rev F | Rev G | Change | Result | Note |
| Purified water (L per batch) | 625 | 125 | -0.8 | PASS | At least 65 % less. |
| Azide waste to WT-12 (L per batch) | 502.873 | 0 | -1 | PASS | Azide is added in BV-320 at formulation, never in the skid. |
| NaOH (mol per batch) | 29.4 | 2.1 | -0.9286 |   | 0.1 N at 45 °C, half the volume per m², half the membrane. |
| BSA (g per batch) | 550 | 110 | -0.8 |   | Same 2.0 mg/mL, a fifth of the buffer. |
| Electricity (kWh per batch) | 10.5294 | 2.85 | -0.7293 |   | Mostly less PW to make. |
| Operating cost (\$ per batch) | 1812.39 | 219.913 | -0.8787 |   | Materials, energy and waste. Modules not included. |
| QS-2208 limits |   |   |   | PASS | All calculated limits pass at 3.6 µg/mL feed IgG and at 70 % permeability. |
| The tight numbers |   |   |   |   |   |
|   | Expected | Worst case | Limit | Result | Worst case means |
| Purification time (h) | 4.4684 | 4.9472 | 5 | PASS | Module at 70 %, largest logged feed. No room for scatter, so the draft changes the module at 75 %. |
| Free IgG in bulk (µg/mL) | 0.0139 | 0.0224 | 0.05 | PASS | 3.6 µg/mL feed, slowest sieving, 1 % short on buffer. |
| Z-average growth (nm) | 1.6178 | 2.5973 | 3 | PASS | Whole run at the OD 40 growth rate. |
| Gold yield (%) | 96.9473 | 95.5573 | 94 | PASS | Lowest yield in the log. |
| TK-310 level in diafiltration (L) | 4.44 | 4.44 | 4 | PASS | LIC-310 cannot hold below 4 L. |
| Per year at plan volume |   |   |   |   |   |
|   | Rev F | Rev G | Saved | Unit |   |
| Purified water | 75000 | 15000 | 60000 | L |   |
| City water | 101250 | 20250 | 81000 | L |   |
| Azide waste to WT-12 | 60344.8 | 0 | 60344.8 | L |   |
| NT-2 | 35280 | 6720 | 28560 | L |   |
| PS-3 | 5040 | 34797.9 | -29757.9 | L | Rises: azide-free permeate goes to sewer instead of the tote. |
| GR-07 | 1740 | 900 | 840 | L |   |
| BSA | 66000 | 13200 | 52800 | g |   |
| NaOH, 10 N | 352.8 | 25.2 | 327.6 | L |   |
| Electricity | 1263.52 | 342.002 | 921.522 | kWh |   |
| CO2e | 467.504 | 126.541 | 340.963 | kg |   |
| Operating cost | 217487 | 26389.6 | 191098 | \$ | Module wear, estimated: \$11,089 Rev F, \$11,606 to \$19,067 Rev G |
| Rev G in one line each |   |   |   |   |   |
| Module HF750-14, 1.4 m², at 9.8 L/min and 0.30 bar. |   |   |   |   |   |
| Concentrate 240 L to 6 L (OD 40), diafilter 6 DV with 36 L, drain, two 2.0 L chases. No second concentration. |   |   |   |   |   |
| 55 L azide-free DF buffer from TK-305. Azide goes into the bulk as 5 % stock. |   |   |   |   |   |
| PW flush 35 L before product. PW rinse 14 L, then 14 L of 0.1 N NaOH at 45 °C for 60 min. No flush before storage. |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Blue on yellow = value typed in from the source named. Everything else in the workbook is calculated. |   |   |   |
| Batch basis |   |   |   |
| Item | Value | Unit | Source |
| Feed volume | 240 | L | QS-2208 s5, fixed |
| Feed OD530 | 1 | OD | QS-2208 s5, fixed |
| Bulk OD530 target | 20 | OD | QS-2208 s2 |
| Feed free IgG, upper action limit | 3.6 | µg/mL | QS-2208 s3 |
| Largest feed volume in log | 245 | L | Batch log |
| Highest feed OD in log | 1.04 | OD | Batch log |
| Batches per year, plan | 120 | batch/yr | FY26 factors. 10 per month |
| Skid SK-310 |   |   |   |
| Item | Value | Unit | Source |
| TK-310 minimum volume | 2 | L | EQ-310 s2 |
| LIC-310 lowest level it can hold | 4 | L | EQ-310 s5 |
| LIC-310 highest level it can hold | 55 | L | EQ-310 s5 |
| Pump, piping, fittings (less lumen) | 1.3 | L | EQ-310 s2 |
| Undrained after gravity drain | 0.5 | L | EQ-310 s2 |
| Lumen volume, HF750-28 | 0.53 | L | EQ-310 s3 |
| Lumen volume, HF750-14 | 0.26 | L | EQ-310 s3 |
| Crossflow per m² at 2000 s⁻¹ | 3.5 | L/min/m² | EQ-310 s3 |
| Crossflow per m² at 4000 s⁻¹ | 7 | L/min/m² | EQ-310 s3 |
| Crossflow per m² at 6000 s⁻¹ | 10.5 | L/min/m² | EQ-310 s3 |
| TK-302 minimum, agitator covered | 60 | L | EQ-310 s2 |
| TK-305 minimum, agitator covered | 15 | L | EQ-310 s2 |
| TK-305 capacity | 100 | L | EQ-310 s2 |
| Price, HF750-28 | 4100 | \$ | EQ-310 s3. 3 on shelf |
| Price, HF750-14 | 2350 | \$ | EQ-310 s3. 2 on shelf (MB-series spares) |
| Pump P-311 power at the meter (EQ-310 s4) |   |   |   |
| Flow (L/min) | kW |   |   |
| 5 | 0.15 |   |   |
| 10 | 0.21 |   |   |
| 15 | 0.28 |   |   |
| 20 | 0.38 |   |   |
| 30 | 0.62 |   |   |
| 45 | 1.05 |   |   |
| 60 | 1.6 |   |   |
| Utility, material and waste factors (S. Stone, FY2026, rev. 2026-03-02) |   |   |   |
| Item | Value | Unit | Source |
| City water per liter of PW made | 1.35 | L/L | RO/EDI skid reject and backwash included |
| PW electricity | 0.0095 | kWh/L | RO/EDI, ambient loop and UV |
| PW supply temperature | 20 | °C | Loop return average |
| CIP heating | 0.0014 | kWh/L per °C rise | TK-310 jacket heater, losses and hold included |
| Purified water (PW) | 0.045 | \$/L | Includes city water and sewer |
| Electricity | 0.092 | \$/kWh |   |
| BSA, Fraction V | 1.85 | \$/g | RM-0211 |
| Sodium azide solution, 5 % w/v | 0.06 | \$/mL | RM-0192, stocked for MB-series bead bulk |
| NaOH, 10 N | 3.1 | \$/L | RM-0054. PW for dilution counted 1:1 with solution volume |
| Citric acid, 50 % w/v | 2.4 | \$/L | Used at NT-2. 128 mL per mol NaOH |
| Azide aqueous waste, WT-12 | 1.15 | \$/L | Hauled in 1,000 L totes, transport and treatment |
| Gold reclaim liquid, GR-07 | 0.3 | \$/L | Net of gold credit |
| Electricity emission factor | 0.37 | kg CO2e/kWh | Corporate reporting factor |
| Citric acid 50 % per mol NaOH | 128 | mL/mol | FY26 factors, citric acid row |
| Buffer and stock composition |   |   |   |
| Item | Value | Unit | Source |
| BSA in DF buffer and bulk | 2 | g/L | MPI-0417 s3, QS-2208 s2 |
| Sodium azide in finished bulk | 0.05 | % w/v | Mid-point of QS-2208 s2 range |
| Azide stock on shelf (RM-0192) | 5 | % w/v | FY26 factors |
| NaOH stock (RM-0054) | 10 | N | FY26 factors |

**Sheet: Settings**

| Process settings, Rev F and proposed Rev G |   |   |   |   |
|---|---|---|---|---|
| These cells drive every other sheet. Change a yellow cell and the run time, clearance, balance and cost all move. |   |   |   |   |
| Module and hydraulics |   |   |   |   |
| Setting | Rev F | Rev G | Unit | Why (Rev G) |
| Module | HF750-28 | HF750-14 |   | Two on the shelf, mounts with the spool kit on hand. Every volume set per m² halves. Smaller needs an order and is too slow; see Run time, section E. |
| Membrane area | 2.8 | 1.4 | m² | EQ-310 s3. |
| Feed load | 85.7143 | 171.429 | L/m² | Must stay at or below the 200 L/m² tested in DR-26-031. |
| Wall shear | 6000 | 4000 | s⁻¹ | Washout, TMP and cleaning were all measured at 4000. 2000 is over 5 h on an old module. 6000 doubles size growth at OD 40. |
| Crossflow | 29.5 | 9.8 | L/min | EQ-310 s3 crossflow per m² times area. P-311 range is 5 to 60. |
| TMP | 0.6 | 0.3 | bar | Flux has levelled off by 0.30. 0.60 gives 3 % more at OD 40 and leaves only 54 % permeability after a run, against 72 % at 0.30. |
| Concentration and diafiltration |   |   |   |   |
| Setting | Rev F | Rev G | Unit | Why (Rev G) |
| Loop volume while CV-301 feeds | 50 | 50 | L | Kept. A lower level raises OD early and slows the feed stage. |
| Loop volume for diafiltration | 24 | 6 | L | OD 40. Highest OD with low growth and the lowest volume LIC-310 can hold with a margin. |
| OD530 in diafiltration | 10 | 40 | OD | DR-26-031 tested to OD 60. Growth climbs sharply between 40 and 60. |
| Diavolumes | 10 | 6 | DV | Clears 3.6 µg/mL feed with better than 2x margin. See IgG clearance. |
| Final loop volume | 8 | 6 | L | No second concentration. OD 40 retentate is diluted to OD 20 in BV-320. |
| TK-310 level at the diafiltration volume | 22.17 | 4.44 | L | LIC-310 holds 4 to 55 L. This is the LIC-310 setpoint for 6.0 L in the loop. |
| TK-310 level while CV-301 feeds | 48.17 | 48.44 | L | LIC-310 setpoint for 50 L in the loop. |
| Chases | 2 | 2 |   | Kept. |
| Volume per chase | 1.5 | 2 | L | The heel is OD 40, not OD 30, so each chase is a little larger. It replaces adjustment buffer, so it costs nothing. |
| Buffer and azide |   |   |   |   |
| Setting | Rev F | Rev G | Unit | Why (Rev G) |
| Equilibration with DF buffer | 5 | 5 | L/m² | Kept per m². No data supports removing it. |
| DF buffer prepared | 275 | 55 | L | Covers the largest batch in the log and about one spare diavolume. |
| Azide in DF buffer | 0.05 | 0 | % w/v | Not needed before formulation (QS-2208 s4, MA-231: 8 h without preservative). |
| Azide added in BV-320 | n/a | 0.05 | % w/v | 5 % stock, 1 mL per 100 mL of finished bulk. |
| DF buffer tank | TK-302 | TK-305 |   | 55 L is under the 60 L TK-302 agitator minimum. TK-305 is idle and connects at XV-2. |
| Flush, cleaning, storage |   |   |   |   |
| Setting | Rev F | Rev G | Unit | Why (Rev G) |
| PW flush before product | 40 | 25 | L/m² | A 60-cycle module first passes at 20 L/m², with TOC 0.47 against a 0.50 limit. 25 gives 0.33. |
| PW rinse before CIP | 20 | 10 | L/m² | OD 0.008 at 10 L/m² (limit 0.05). The cleaning trials were run after a 10 L/m² rinse. |
| of which to GR-07 | 5 | 5 | L/m² | Outlet first drops under OD 0.05 at 5 L/m². |
| CIP volume | 20 | 10 | L/m² | All trials but C1 used 10. |
| CIP strength | 0.5 | 0.1 | N | Trial C4: 95 % after ten cycles (limit 90 %). Lowest strength tested. |
| CIP temperature | 45 | 45 | °C | At 22 °C, 0.1 N recovers 81 to 86 % and fails. Heat costs about \$0.05 a batch. |
| CIP time | 60 | 60 | min | 60 min (C4, 95 %) not 30 min (C5, 93 %): same caustic, slower permeability loss. |
| PW flush after CIP | 40 | 0 | L/m² | Removed. The next fill is caustic, and QS-2208 asks for the flush only before product contact. |
| Storage fill, 0.1 N NaOH | 5 | 5 | L/m² | Kept per m². Fresh solution, per QS-2208 s3. |
| Storage strength | 0.1 | 0.1 | N | Fixed by QS-2208 s3. |

**Sheet: Run time**

| Membrane sizing and run time |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| QS-2208 clock: opening the feed valve to the end of the last chase, 5.0 h maximum. |   |   |   |   |   |   |
| A. Rev F check: pilot flux model against the log (minutes) |   |   |   |   |   |   |
| Stage | Pilot rate | Log average | Share of pilot |   |   | Note |
| Concentration 1 | 57.4361 | 70.975 | 0.8092 |   |   | The skid runs slower than the pilot and slows further as the module ages. Pilot time alone would be optimistic. |
| Diafiltration | 85.8507 | 103.925 | 0.8261 |   |   |   |
| Concentration 2 | 6.6006 | 7.95 | 0.8303 |   |   |   |
| Total | 149.887 | 182.85 | 0.8197 |   |   |   |
| B. Rev G run time, corrected with the batch log |   |   |   |   |   |   |
|   | New module | Mid life | At change-out (75 %), largest feed | End of life (70 %) | End of life, largest feed | Note |
| Permeability, % of new | 100 | 85 | 75 | 70 | 70 | QS-2208 floor is 70 %. |
| Share of pilot flux (batch log fit) | 0.8776 | 0.8157 | 0.7744 | 0.7538 | 0.7538 | The log reaches down to 74 %. 70 % is a short extrapolation. |
| Feed stage, CV-301 feeding (min) | 135.352 | 145.626 | 159.19 | 157.589 | 163.549 |   |
| Concentrate 50 L to 6 L (min) | 43.1871 | 46.4655 | 49.7885 | 50.2824 | 51.1519 |   |
| Diafiltration (min) | 56.7101 | 61.0149 | 65.3413 | 66.0271 | 67.1304 |   |
| Valve changes, drain, two chases (min) | 15 | 15 | 15 | 15 | 15 | Estimate. The log has no time for these steps. |
| Purification time (h) | 4.1708 | 4.4684 | 4.822 | 4.815 | 4.9472 |   |
| QS-2208 limit (h) | 5 | 5 | 5 | 5 | 5 |   |
| Margin (min) | 49.751 | 31.8931 | 10.6798 | 11.1014 | 3.1683 | Pilot rate is 3.4 h; the log correction adds about an hour. |
| Result | PASS | PASS | PASS | PASS | PASS | Passes at 70 %, with little in hand. |
| Time if the batch runs 2 standard deviations slower than the fit (h) | 4.2958 | 4.6135 | 4.9879 | 4.9853 | 5.1225 | Over 5.0 h at 70 % with the largest feed, under it at 75 %. So the draft changes the module at 75 %. |
| Handling allowance (minutes, estimate) |   |   |   |   |   |   |
| Open XV-1 and start 3; end of feed and XV-2 change 2; drain 4; two chases 6 |   |   |   |   |   |   |
| Total | 15 |   |   |   |   |   |
| C. Crossflow choice, 1.4 m² module at end of life |   |   |   |   |   |   |
| Wall shear | Crossflow L/min | Time, end of life (h) | Growth at OD 40, 4 h (nm) | Pump kW | Result | Comment |
| 2000 | 4.9 | 6.0272 | 1.6 | below min | No | Too slow on an old module, and under the 5 L/min P-311 minimum. |
| 4000 | 9.8 | 4.815 | 2.1 | 0.2076 | OK | Chosen. All washout and cleaning data were taken here. |
| 6000 | 14.7 | 4.2426 | 4.1 | 0.2758 | No | Faster, but growth over 4 h at OD 40 is past 3.0 nm. |
| Pilot start Z-average (nm) | 58.2 |   |   |   |   |   |
| D. Where to diafilter: OD, volume and time (end of life, 3.6 µg/mL feed, bulk target half the limit) |   |   |   |   |   |   |
| OD in diafiltration | Loop L | TK-310 level L | Diavolumes needed | Buffer L | Time to end of DF (h) | Comment |
| 10 | 24 | 22.44 | 5.777 | 138.648 | 5.6634 | Rev F point. Also needs a second concentration. |
| 20 | 12 | 10.44 | 6.1268 | 73.5213 | 4.9855 | Also needs a second concentration before the chase. |
| 40 | 6 | 4.44 | 5.8018 | 34.811 | 4.5286 | Chosen. Set at 6 DV, above the calculated need. |
| 50 | 4.8 | 3.24 | 5.5192 | 26.4921 | 4.3653 | Below the 4 L that LIC-310 can hold. Growth rises. |
| E. Module choice with Rev G settings (end of life, nominal feed) |   |   |   |   |   |   |
| Module | Area m² | Load L/m² | Time (h) | PW per batch (L) | PW cut vs Rev F | Stock and verdict |
| HF750-09 | 0.93 | 258.065 | 7.122 | 101.5 | 0.8376 | Order, 3 weeks. Over the 5.0 h limit and over the 200 L/m² tested. |
| HF750-14 | 1.4 | 171.429 | 4.815 | 125 | 0.8 | 2 on shelf. Chosen. |
| HF750-21 | 2.1 | 114.286 | 3.2933 | 165 | 0.736 | Order, 3 weeks. |
| HF750-28 | 2.8 | 85.7143 | 2.5325 | 205 | 0.672 | 3 on shelf. The fallback if the -14 spares are not released. |
| HF750-42 | 4.2 | 57.1429 | 1.7717 | 280 | 0.552 | Order, 6 weeks. Misses 65 %. |
| PW for the other modules assumes buffer made up 10 % over use, rounded up to 5 L. |   |   |   |   |   |   |
| F. TMP choice (DR-26-031 sheet 1, 4000 s⁻¹) |   |   |   |   |   |   |
| TMP (bar) | Flux, OD 1 | Flux, OD 40 | OD 40 flux, share of 0.60 bar | Permeability after run, % |   |   |
| 0.2 | 72.3 | 29.7 | 0.911 | 74 |   |   |
| 0.3 | 81.8 | 31.7 | 0.9724 | 72 |   |   |
| 0.6 | 89.2 | 32.6 | 1 | 54 |   |   |
| G. Size growth while recirculating (limit 3.0 nm) |   |   |   |   |   |   |
|   | Hours | Rate, nm/h (4 h data) | Growth nm |   |   |   |
| Mid-life module: feed stage, at the OD 10 rate | 2.4271 | 0.225 | 0.5461 |   |   | Feed stage ends at OD 4.8. |
| Mid-life module: the rest, at the OD 40 rate | 2.0413 | 0.525 | 1.0717 |   |   |   |
| Expected growth |   |   | 1.6178 |   |   |   |
| Upper bound: longest run above, all at the OD 40 rate | 4.9472 | 0.525 | 2.5973 |   |   |   |
| A650/A530 upper bound, whole run at OD 40 | 4.9472 | 0.0065 | 0.1262 |   |   | Pilot start value 0.094. Limit 0.150. |
| A650/A530 expected, mid-life module |   | 0.0025 | 0.1133 |   |   |   |

**Sheet: IgG clearance**

| Diafiltration and free IgG clearance |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Limit 0.050 µg/mL in the OD 20 bulk, with feed free IgG up to 3.6 µg/mL (QS-2208). |   |   |   |   |   |   |   |
| A. Sieving from the pilot washout: ln(C) falls by S per diavolume |   |   |   |   |   |   |   |
| Diavolumes | ln C, OD 10 | ln C, OD 20 | ln C, OD 40 |   |   | Note |   |
| 0 | 1.2208 | 1.2726 | 1.3376 |   |   | 8 DV is below the assay LOQ (0.010) and is not used. |   |
| 1 | 0.3075 | 0.392 | 0.5481 |   |   |   |   |
| 2 | -0.5906 | -0.5058 | -0.2549 |   |   |   |   |
| 3 | -1.5279 | -1.3509 | -1.1026 |   |   |   |   |
| 4 | -2.4651 | -2.273 | -1.9105 |   |   |   |   |
| 5 | -3.3814 | -3.1236 | -2.7646 |   |   |   |   |
| 6 | -4.2687 | -4.0174 | -3.5756 |   |   |   |   |
| S, straight-line fit, 0 to 6 DV | 0.9186 | 0.881 | 0.8222 |   |   | An unhindered solute would give S = 1. Assuming that would undersize the step. |   |
| S, slowest single diavolume | 0.8873 | 0.8451 | 0.7895 |   |   |   |   |
| S used for design (the slowest) | 0.8873 | 0.8451 | 0.7895 |   |   |   |   |
| Lowest pilot feed free IgG (µg/mL) | 2.9 |   |   |   |   | DR-26-031 Summary: 2.9 to 3.2. The low end gives the highest build-up. |   |
| Build-up of free IgG on concentration (x) | 1.169 | 1.231 | 1.3138 |   |   | Retentate at 0 DV is above feed because some IgG is held back. |   |
| B. Rev G at the top of the feed range |   |   |   |   |   |   |   |
|   | Expected | Worst case |   |   |   | Note |   |
| Feed free IgG (µg/mL) | 2.985 | 3.6 |   |   |   | Log average; upper action limit. |   |
| Retentate at start of DF (µg/mL) | 3.7288 | 4.7297 |   |   |   | Expected case uses the mid pilot feed, 3.05. |   |
| S at OD 40 | 0.8222 | 0.7895 |   |   |   |   |   |
| Diavolumes delivered | 6 | 5.94 |   |   |   | FI-318 reads within 1 %. |   |
| Retentate at end of DF (µg/mL) | 0.0269 | 0.0435 |   |   |   | Under 0.050 even before dilution. |   |
| Dilution to bulk, loop L / bulk L | 0.5157 | 0.5157 |   |   |   | Chase and adjustment buffer carry no IgG. |   |
| Free IgG in OD 20 bulk (µg/mL) | 0.0139 | 0.0224 |   |   |   | Limit 0.050. |   |
| Margin to limit (x) | 3.6086 | 2.2305 |   |   |   |   |   |
| Lowest S that still passes | 0.6083 | 0.6545 |   |   |   | How far sieving could fall on a fouled module before the bulk fails. |   |
| C. How many diavolumes (3.6 µg/mL feed, OD 40, worst-case S) |   |   |   |   |   |   |   |
| Diavolumes | Buffer L | Retentate µg/mL | Bulk µg/mL | Margin x | Added time, end of life (min) | Comment | Limit |
| 4 | 24 | 0.2075 | 0.107 | 0.4672 | -22.009 | Fails. | 0.05 |
| 5 | 30 | 0.095 | 0.049 | 1.0208 | -11.0045 | Passes on paper with almost nothing in hand. | 0.05 |
| 6 | 36 | 0.0435 | 0.0224 | 2.2305 | 0 | Chosen. | 0.05 |
| 7 | 42 | 0.0199 | 0.0103 | 4.8737 | 11.0045 | 6 L more buffer and about 11 min for margin already in hand. | 0.05 |
| 8 | 48 | 0.0091 | 0.0047 | 10.649 | 22.009 |   | 0.05 |
| 10 | 60 | 0.0019 | 0.001 | 50.8402 | 44.0181 | Rev F count. | 0.05 |
| The log cannot show whether sieving falls with module age: 10 DV at OD 10 leaves the bulk under the LOQ either way. The pilot washout is the only evidence, so Rev G samples the retentate at 5 and 6 DV in the engineering batches. |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Flush, CIP, module life**

| Flush, rinse, CIP and module life |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| DR-26-031 sheets 5 and 6 against QS-2208 section 3. |   |   |   |   |   |   |   |   |   |
| A. Flush before product: conductivity ≤ 10 µS/cm, pH 6.0 to 8.0, TOC ≤ 0.50 mg/L |   |   |   |   |   |   |   |   |   |
| PW (L/m²) | New: cond. | New: pH | New: TOC | New | 60-cycle: cond. | 60-cycle: pH | 60-cycle: TOC | 60-cycle | Comment |
| 10 | 31 | 8.9 | 1.45 | fail | 58 | 9.4 | 2.3 | fail |   |
| 15 | 8.2 | 7.6 | 0.62 | fail | 14.1 | 8.1 | 0.94 | fail | New module still fails TOC. |
| 20 | 4.1 | 7.1 | 0.36 | pass | 6.3 | 7.3 | 0.47 | pass | First pass on the aged module, TOC 0.47. |
| 25 | 3 | 6.9 | 0.27 | pass | 3.9 | 7 | 0.33 | pass | Setpoint. Next step up, 34 % under the TOC limit. |
| 30 | 2.6 | 6.8 | 0.24 | pass | 3.1 | 6.9 | 0.28 | pass |   |
| 40 | 2.4 | 6.8 | 0.22 | pass | 2.6 | 6.8 | 0.24 | pass |   |
| B. Rinse before CIP: outlet OD530 ≤ 0.05 |   |   |   |   |   |   |   |   |   |
| PW (L/m²) | OD530 | Result |   |   |   |   |   |   |   |
| 2.5 | 0.41 | fail |   |   |   |   |   |   |   |
| 5 | 0.044 | pass |   |   |   |   |   |   | GR-07 to PS-3 switch, after an outlet OD check. |
| 7.5 | 0.017 | pass |   |   |   |   |   |   |   |
| 10 | 0.008 | pass |   |   |   |   |   |   | Setpoint. CIP trials were run after this rinse. |
| C. CIP trials for the 1.4 m² module: at least 90 % after ten cycles |   |   |   |   |   |   |   |   |   |
| Trial | NaOH N | Temp °C | Time min | L/m² | Result % | Passes | NaOH mol | Heat kWh | Comment |
| C1 | 0.5 | 45 | 60 | 20 | 98 | yes | 14 | 1.015 |   |
| C2 | 0.5 | 45 | 30 | 10 | 97 | yes | 7 | 0.5075 |   |
| C3 | 0.25 | 45 | 30 | 10 | 96 | yes | 3.5 | 0.5075 | Step up to this if permeability falls too fast. |
| C4 | 0.1 | 45 | 60 | 10 | 95 | yes | 1.4 | 0.5075 | Chosen. Lowest caustic, 5 points over the limit. |
| C5 | 0.1 | 45 | 30 | 10 | 93 | yes | 1.4 | 0.5075 | Passes. Same caustic, loses permeability 40 % faster. |
| C6 | 0.1 | 22 | 30 | 10 | 81 | no | 1.4 | 0 | Fails. |
| C7 | 0.1 | 22 | 60 | 10 | 86 | no | 1.4 | 0 | Fails. |
| C8 | 0.25 | 22 | 60 | 10 | 91 | yes | 3.5 | 0 | Passes by one point at 2.5x the caustic, to save \$0.05 of heat. |
| C9 | 0.5 | 22 | 60 | 10 | 94 | yes | 7 | 0 |   |
| D. How long a module lasts (estimate, for planning spares) |   |   |   |   |   |   |   |   |   |
|   | Rev F | Rev G, low | Rev G, high |   |   |   |   |   | Basis |
| Ten-cycle loss for the CIP used (points) | 2 | 5 | 5 |   |   |   |   |   | C1 and C4 above. |
| Permeability lost in a run (points) | 46 | 46 | 28 |   |   |   |   |   | 0.60 and 0.30 bar. The low case takes no credit for the lower TMP. |
| Loss per batch (points) | 0.6761 | 1.6903 | 1.0289 |   |   |   |   |   | Rev F from the batch log, scaled by the two rows above. |
| Batches per module | 44.3697 | 14.7899 | 24.2977 |   |   |   |   |   | Rev F to 70 %. Rev G to the 75 % change-out. |
| Modules per year | 2.7045 | 8.1136 | 4.9387 |   |   |   |   |   |   |
| Module cost per year (\$) | 11088.6 | 19067 | 11606 |   |   |   |   |   | Not in the batch cost; shown beside it on Materials and cost. |
| Months the two shelf modules last | n/a | 2.958 | 4.8595 |   |   |   |   |   | At 10 batches a month. |

**Sheet: Balance**

| Step-by-step volume balance, Rev F and Rev G side by side (L per batch) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Nominal batch, 240 L at OD 1.0. "Held" is what is in the skid at the end of the step. A cycle starts and ends with the skid full of storage solution. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | REV F |   |   |   |   |   |   |   |   |   | REV G |   |   |   |   |
| Step | PW in | DF buf. in | NaOH soln in | Feed or azide in | to WT-12 | to PS-3 | to NT-2 | to GR-07 | to bulk | Held | PW in | DF buf. in | NaOH soln in | Feed or azide in | to WT-12 |
| Start of cycle (storage solution in skid) |   |   |   |   |   |   |   |   |   | 14 |   |   |   |   |   |
| Drain storage solution |   |   |   |   |   |   | 14 |   |   | 0 |   |   |   |   |   |
| PW flush before product | 112 |   |   |   |   |   | 112 |   |   | 0 | 35 |   |   |   |   |
| Equilibrate with DF buffer |   | 14 |   |   | 14 |   |   |   |   | 0 |   | 7 |   |   |   |
| Feed and concentrate |   |   |   | 240 | 216 |   |   |   |   | 24 |   |   |   | 240 |   |
| Diafilter |   | 240 |   |   | 240 |   |   |   |   | 24 |   | 36 |   |   |   |
| Final concentration |   |   |   |   | 16 |   |   |   |   | 8 |   |   |   |   |   |
| Drain loop to BV-320 |   |   |   |   |   |   |   |   | 7.5 | 0.5 |   |   |   |   |   |
| Chase |   | 3 |   |   |   |   |   |   | 3 | 0.5 |   | 4 |   |   |   |
| Adjust to OD 20 in BV-320 |   | 1.1268 |   |   |   |   |   |   | 1.1268 | 0.5 |   | 2.0173 |   |   |   |
| Add 5 % azide in BV-320 |   |   |   |   |   |   |   |   |   | 0.5 |   |   |   | 0.1163 |   |
| Unused DF buffer discarded |   | 16.8732 |   |   | 16.8732 |   |   |   |   | 0.5 |   | 5.9827 |   |   |   |
| PW rinse to GR-07 (with heel) | 14 |   |   |   |   |   |   | 14.5 |   | 0 | 7 |   |   |   |   |
| PW rinse, balance | 42 |   |   |   |   | 42 |   |   |   | 0 | 7 |   |   |   |   |
| CIP |   |   | 56 |   |   |   | 56 |   |   | 0 |   |   | 14 |   |   |
| PW flush after CIP | 112 |   |   |   |   |   | 112 |   |   | 0 | 0 |   |   |   |   |
| Fill with storage solution |   |   | 14 |   |   |   |   |   |   | 14 |   |   | 7 |   |   |
| Total | 280 | 275 | 70 | 240 | 502.873 | 42 | 294 | 14.5 | 11.6268 |   | 49 | 55 | 21 | 240.116 | 0 |
| In minus out (should be zero) | 0 |   |   |   |   |   |   |   |   |   | 0 |   |   |   |   |
| Purified water demand |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| PW straight to skid | 280 |   |   |   |   |   |   |   |   |   | 49 |   |   |   |   |
| DF buffer made up | 275 |   |   |   |   |   |   |   |   |   | 55 |   |   |   |   |
| NaOH solutions made up (counted 1:1) | 70 |   |   |   |   |   |   |   |   |   | 21 |   |   |   |   |
| PW per batch | 625 |   |   |   |   |   |   |   |   |   | 125 |   |   |   |   |
| Gold balance (OD·L) and bulk volume |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gold in feed | 240 |   |   |   |   |   |   |   |   |   | 240 |   |   |   |   |
| Heel OD after drain | 30 |   |   |   |   |   |   |   |   |   | 40 |   |   |   |   |
| Gold left in heel after chases | 0.9375 |   |   |   |   |   |   |   |   |   | 0.8 |   |   |   |   |
| Other losses (Rev F log average, less heel) | 6.5265 |   |   |   |   |   |   |   |   |   | 6.5265 |   |   |   |   |
| Gold in bulk | 232.536 |   |   |   |   |   |   |   |   |   | 232.673 |   |   |   |   |
| Step yield (%) | 96.89 |   |   |   |   |   |   |   |   |   | 96.9473 |   |   |   |   |
| Yield in the worst logged batch (%) | 95.5 |   |   |   |   |   |   |   |   |   | 95.5573 |   |   |   |   |
| Bulk at OD 20 (L) | 11.6268 |   |   |   |   |   |   |   |   |   | 11.6337 |   |   |   |   |
| DF buffer used (L) | 258.127 |   |   |   |   |   |   |   |   |   | 49.0173 |   |   |   |   |
| DF buffer used, largest batch (L) | 258.844 |   |   |   |   |   |   |   |   |   | 49.7347 |   |   |   |   |
| Spare in the tank, largest batch (L) | 16.1562 |   |   |   |   |   |   |   |   |   | 5.2653 |   |   |   |   |
| Smallest bulk in log range, less drain and chase (L) | 0.3288 |   |   |   |   |   |   |   |   |   | 1.3288 |   |   |   |   |
| Rev F WT-12 total of 503 L matches MPI-0417 section 7; the log average is 507 L. Rev F GR-07 is 14.5 L, not 14, because the 0.5 L heel goes with the first rinse. Last row: a feed 4 % low in gold at the 94 % yield limit still leaves room for adjustment buffer, so the chase volume cannot over-dilute … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Materials and cost**

| Materials, energy, waste and cost |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Per batch and per year at plan volume (120 batches). Borate salts have no price in the FY26 factors and are left out of both columns. |   |   |   |   |   |   |   |   |   |
| Item | Rev F per batch | Rev G per batch | Change | Unit | Rev F per year | Rev G per year | Saved per year | Unit | Basis |
| Water |   |   |   |   |   |   |   |   |   |
| PW metered, batch log average | 642.075 | 125 | -0.8053 | L | 77049 | 15000 | 62049 | L | Log average includes one repeated flush and one overfill. |
| Purified water, calculated | 625 | 125 | -0.8 | L | 75000 | 15000 | 60000 | L | Balance. Rev F is the basis for the 65 % target. |
| City water drawn | 843.75 | 168.75 | -0.8 | L | 101250 | 20250 | 81000 | L | RO/EDI reject included. |
| Materials |   |   |   |   |   |   |   |   |   |
| DF buffer | 275 | 55 | -0.8 | L | 33000 | 6600 | 26400 | L |   |
| BSA | 550 | 110 | -0.8 | g | 66000 | 13200 | 52800 | g | 2.0 mg/mL in the buffer, as Rev F. No data supports less. |
| Sodium azide, as solid | 137.5 | 5.8168 | -0.9577 | g | 16500 | 698.02 | 15802 | g | Rev G: all of it stays in the bulk. |
| Azide stock, 5 % | 2750 | 116.337 | -0.9577 | mL | 330000 | 13960.4 | 316040 | mL |   |
| NaOH | 29.4 | 2.1 | -0.9286 | mol | 3528 | 252 | 3276 | mol |   |
| NaOH stock, 10 N | 2.94 | 0.21 | -0.9286 | L | 352.8 | 25.2 | 327.6 | L |   |
| Citric acid, 50 %, at NT-2 | 3.7632 | 0.2688 | -0.9286 | L | 451.584 | 32.256 | 419.328 | L |   |
| Energy |   |   |   |   |   |   |   |   |   |
| Pump P-311 | 2.5619 | 1.155 | -0.5491 | kWh | 307.424 | 138.602 | 168.822 | kWh | Rev F: log average run time. Rev G: mid-life run time. Plus CIP and flushes. |
| CIP heating | 2.03 | 0.5075 | -0.75 | kWh | 243.6 | 60.9 | 182.7 | kWh | From 20 °C PW to 45 °C. |
| Making PW | 5.9375 | 1.1875 | -0.8 | kWh | 712.5 | 142.5 | 570 | kWh |   |
| Electricity, total | 10.5294 | 2.85 | -0.7293 | kWh | 1263.52 | 342.002 | 921.522 | kWh | Tank agitators not included, no data. |
| CO2e from electricity | 3.8959 | 1.0545 | -0.7293 | kg | 467.504 | 126.541 | 340.963 | kg |   |
| Waste streams |   |   |   |   |   |   |   |   |   |
| WT-12, azide waste | 502.873 | 0 | -1 | L | 60344.8 | 0 | 60344.8 | L | Hauled. |
| PS-3, process sewer (azide-free) | 42 | 289.983 | 5.9043 | L | 5040 | 34797.9 | -29757.9 | L | Rev G permeate, spare buffer and late rinse. |
| NT-2, caustic and rinses | 294 | 56 | -0.8095 | L | 35280 | 6720 | 28560 | L | Then to PS-3. Citric acid not added in. |
| GR-07, gold reclaim | 14.5 | 7.5 | -0.4828 | L | 1740 | 900 | 840 | L |   |
| Cost (\$) |   |   |   |   |   |   |   |   |   |
| Purified water | 28.125 | 5.625 | -0.8 | \$ | 3375 | 675 | 2700 | \$ |   |
| BSA | 1017.5 | 203.5 | -0.8 | \$ | 122100 | 24420 | 97680 | \$ |   |
| Azide stock | 165 | 6.9802 | -0.9577 | \$ | 19800 | 837.625 | 18962.4 | \$ |   |
| NaOH | 9.114 | 0.651 | -0.9286 | \$ | 1093.68 | 78.12 | 1015.56 | \$ |   |
| Citric acid | 9.0317 | 0.6451 | -0.9286 | \$ | 1083.8 | 77.4144 | 1006.39 | \$ |   |
| Electricity | 0.9687 | 0.2622 | -0.7293 | \$ | 116.244 | 31.4642 | 84.78 | \$ |   |
| WT-12 disposal | 578.304 | 0 | -1 | \$ | 69396.5 | 0 | 69396.5 | \$ |   |
| GR-07 reclaim | 4.35 | 2.25 | -0.4828 | \$ | 522 | 270 | 252 | \$ |   |
| Operating cost | 1812.39 | 219.913 | -0.8787 | \$ | 217487 | 26389.6 | 191098 | \$ | Sewer is in the PW price. |
| Module wear, for information | 92.4053 | 127.805 | 0.3831 | \$ | 11088.6 | 15336.5 | -4247.9 | \$ | Estimate, mid-point of the range on the module life section. |

(1 chart on this sheet)

**Sheet: QS-2208 check**

| Rev G against every QS-2208 limit |   |   |   |   |   |
|---|---|---|---|---|---|
| Worst case means 3.6 µg/mL feed IgG, 70 % permeability and the largest logged feed where they matter. |   |   |   |   |   |
| Limit | Requirement | Rev G expected | Rev G worst case | Result | Evidence |
| Bulk OD530 | 20.0 ± 1.0 | 20 | set in step 18 | Set | Adjusted in BV-320 on a reading, as Rev F. |
| Bulk free IgG | ≤ 0.050 µg/mL | 0.0139 | 0.0224 | PASS | IgG clearance, section B. |
| Bulk Z-average | ≤ 65 nm | 59.8178 | 60.7973 | PASS | Pilot start value 58.2 nm plus growth. Rev F bulk averaged 59.8. |
| Bulk A650/A530 | ≤ 0.150 | 0.1133 | 0.1262 | PASS | Whole run taken at OD 40. The effect of adding 5 % azide stock is not tested; see Assumptions. |
| Bulk BSA | 2.0 ± 0.3 mg/mL | 1.98 | 1.98 | PASS | DF buffer unchanged. The azide stock dilutes it by 1 %. |
| Bulk borate and pH | 5 mM, 8.5 ± 0.2 | as Rev F | as Rev F | By design | Feed buffer is replaced over 6 DV, then diluted with DF buffer. Confirm pH in the engineering batches. |
| Bulk sodium azide | 0.045 to 0.055 % w/v | 0.05 | 0.0475 | PASS | 1 mL of 5 % stock per 100 mL bulk. Worst case is 5 % short on the dose; same room on the high side. |
| Gold step yield | ≥ 94 % | 96.9473 | 95.5573 | PASS | Rev F log, corrected for the heel. Worst case is the lowest logged yield. |
| Purification time | ≤ 5.0 h | 4.4684 | 4.9472 | PASS | Run time, section B. Margin is thin at 70 %, so the draft changes the module at 75 %. |
| Z-average growth | ≤ 3.0 nm | 1.6178 | 2.5973 | PASS | Worst case puts the whole run at the OD 40 rate. |
| OD inside tested range | ≤ 60 | 40 | 42.4667 | PASS | DR-26-031 sheets 2 and 4. |
| Feed load inside tested range | ≤ 200 L/m² | 171.429 | 175 | PASS | DR-26-031 Summary. |
| Membrane permeability | ≥ 70 % of new, on PW, before product | measured | measured | Step 4 | Moved to the end of the pre-use flush. Below 70 % the batch does not start. |
| Cleaning | ≥ 90 % after ten cycles | 95 | 95 | PASS | Trial C4. |
| Flush: conductivity | ≤ 10 µS/cm | 3 | 3.9 | PASS | 25 L/m². New and 60-cycle modules. |
| Flush: pH | 6.0 to 8.0 | 6.9 | 7 | PASS | Same. |
| Flush: TOC | ≤ 0.50 mg/L | 0.27 | 0.33 | PASS | Same. |
| Rinse before CIP | outlet OD530 ≤ 0.05 | 0.008 | 0.008 | PASS | 10 L/m². |
| Module storage | 0.1 N NaOH, fresh, ≤ 14 days | as required | as required | By design | Step 25. |
| Time without preservative | ≤ 8 h, 18 to 24 °C | under 8 h | under 8 h | Step 6 | Clock starts when the buffer is made up and stops when azide is in the bulk. |
| Skid and EHS-114 |   |   |   |   |   |
| TK-310 level in diafiltration | LIC-310 holds 4 to 55 L | 4.44 | 4.44 | PASS | 0.44 L above the low end. Watch the level for the first few minutes of diafiltration. |
| Recirculated volume | ≥ 3.56 L (2.0 + 1.3 + 0.26) | 6 | 6 | PASS | EQ-310 s2. |
| Crossflow | P-311: 5 to 60 L/min | 9.8 | 9.8 | PASS |   |
| DF buffer volume | TK-305: 15 to 100 L | 55 | 55 | PASS | Too small for TK-302 (60 L to cover the agitator). |
| NT-2 batch volume | ≤ 300 L | 56 | 56 | PASS | Rev F sits at 294 L. |
| Azide to WT-12 | as near zero as possible | 0 | 0 | PASS | No azide enters the skid. |

**Sheet: Assumptions**

| Assumptions, gaps and things to confirm |   |
|---|---|
| 1 | Rev F is costed at its written volumes (625 L PW). The FQ-31 average is 642 L. The 65 % target is judged on 625 L, the harder basis. |
| 2 | Production flux is taken as a share of pilot flux that falls in a straight line with module permeability, fitted to 38 of 40 logged batches. Batches 013 (feed held) and 034 (pump air lock) are left out. The log stops at 74 %, so 70 % is an extrapolation. |
| 3 | Rev F ran at 0.60 bar and the pilot flux curve at 0.30 bar. Pilot flux is raised to 0.60 bar before comparing with the log. Skipping this would put Rev G end-of-life time about 12 min lower. |
| 4 | The same flux share is applied to the 1.4 m² module at 4000 s⁻¹ and 0.30 bar. No production data exist for that combination. Pilot runs at 200 L/m² cover the higher load. |
| 5 | Logged stage minutes are taken as the whole stage. Fifteen minutes is added for filling, valve changes, drain and chase. |
| 6 | Free IgG worst case stacks four things: feed at 3.6 µg/mL, the highest build-up the pilot allows, the slowest single diavolume, and FI-318 reading 1 % high. |
| 7 | No data exist on IgG sieving through an aged module. It would have to fall from 0.82 to about 0.65 before the bulk failed at 3.6 µg/mL. Rev G samples the retentate at 5 and 6 DV to check. |
| 8 | FI-318 is good to 1 %, which is 2.3 L on the 234 L of concentration permeate and too coarse to find a 6 L end point. Rev G stops concentration on LIC-310 level and uses FI-318 only as a cross-check. |
| 9 | BSA stays at 2.0 mg/mL in the buffer. Diafiltering without BSA and adding it later would save more, but nobody has tested the conjugate that way. |
| 10 | Adding 5 % azide stock to finished bulk has not been tested on GC-40. Try it on a bench sample (1 mL into 99 mL, A650/A530 and Z-average) before the first engineering batch. |
| 11 | Rev F does not say at what TMP to measure water permeability. The draft sets 0.10 bar and 5 L/min so that the crew has one repeatable condition. Change it if the site has a method. Module 1207 readings are not comparable with it. |
| 12 | Module life under Rev G (Flush, CIP, module life, section D) is an estimate. It scales the logged Rev F loss by pilot cleaning and fouling results. Trend the permeability reading from the first batch. |
| 13 | A Rev G run holds the skid longer than Rev F: about 4.5 h against 3.3 h on a mid-life module, with the same 15 min of handling in both. |
| 14 | Changeover flushes before the first Rev G batch (about 50 L PW to WT-12, once) are not in the per-batch figures. BV-320 is cleaned outside MPI-0417 and is in neither column. |
| 15 | PW electricity is costed separately because the PW price basis lists only city water and sewer. If it is already included, each batch is overstated by less than a dollar in Rev F and by about ten cents in Rev G. |
| 16 | Rev F sends azide to places EHS-114 does not allow: the 0.5 L heel left after the last chase (about 0.25 g azide) goes to GR-07 and PS-3 with the pre-CIP rinse. Rev G ends this. |

**Sheet: Batch log**

| SK-310 batch log, January to April 2026, against the pilot flux model |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to T as logged. U to Z are calculated: pilot-rate minutes divided by logged minutes = share of pilot flux the production module delivered. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Batch | Date | Module | NWP % of new | Feed L | Feed OD | Feed IgG | Conc 1 min | DF min | Conc 2 min | Bulk L | Bulk OD | Yield % | A650 /A530 | Z-avg nm | Bulk IgG |
| GC40-26-001 | 2026-01-05 | HF750-28-1163 | 86 | 238 | 1 | 3 | 70 | 102 | 8 | 11.4 | 20 | 96.2 | 0.107 | 59.2 | &lt;0.010 |
| GC40-26-002 | 2026-01-06 | HF750-28-1163 | 85 | 240 | 1.04 | 2.9 | 73 | 107 | 8 | 12.2 | 19.7 | 96.5 | 0.114 | 59.7 | &lt;0.010 |
| GC40-26-003 | 2026-01-08 | HF750-28-1163 | 85 | 244 | 1.02 | 3.2 | 76 | 108 | 8 | 12 | 20.4 | 97.7 | 0.109 | 59.9 | &lt;0.010 |
| GC40-26-004 | 2026-01-09 | HF750-28-1163 | 84 | 244 | 1 | 2.8 | 71 | 102 | 8 | 11.6 | 20.2 | 96.6 | 0.109 | 60.3 | &lt;0.010 |
| GC40-26-005 | 2026-01-12 | HF750-28-1163 | 84 | 241 | 0.98 | 2.9 | 71 | 104 | 8 | 11.4 | 20.4 | 97.9 | 0.115 | 59.9 | &lt;0.010 |
| GC40-26-006 | 2026-01-14 | HF750-28-1163 | 83 | 237 | 1.02 | 2.7 | 72 | 106 | 8 | 11.4 | 20.4 | 96.9 | 0.112 | 59.7 | &lt;0.010 |
| GC40-26-007 | 2026-01-20 | HF750-28-1163 | 82 | 245 | 0.98 | 2.6 | 74 | 106 | 8 | 12 | 19.5 | 97.5 | 0.106 | 60.3 | &lt;0.010 |
| GC40-26-008 | 2026-01-27 | HF750-28-1163 | 82 | 238 | 0.99 | 2.5 | 72 | 106 | 8 | 11.7 | 19.7 | 97.6 | 0.111 | 59.3 | &lt;0.010 |
| GC40-26-009 | 2026-01-28 | HF750-28-1163 | 81 | 236 | 0.98 | 3.1 | 72 | 107 | 8 | 11.2 | 20.3 | 97.6 | 0.121 | 59.5 | &lt;0.010 |
| GC40-26-010 | 2026-02-03 | HF750-28-1163 | 80 | 238 | 0.99 | 3 | 72 | 106 | 8 | 11.7 | 19.5 | 97.2 | 0.116 | 59.9 | &lt;0.010 |
| GC40-26-011 | 2026-02-19 | HF750-28-1163 | 80 | 239 | 1.03 | 2.4 | 75 | 110 | 8 | 11.7 | 20.2 | 95.7 | 0.107 | 59.7 | &lt;0.010 |
| GC40-26-012 | 2026-02-24 | HF750-28-1163 | 79 | 242 | 0.98 | 3.2 | 74 | 107 | 8 | 11.5 | 20 | 97 | 0.113 | 59.9 | &lt;0.010 |
| GC40-26-013 | 2026-02-27 | HF750-28-1163 | 78 | 245 | 0.99 | 3.1 | 77 | 110 | 8 | 11.5 | 20.4 | 97 | 0.11 | 59.9 | &lt;0.010 |
| GC40-26-014 | 2026-03-02 | HF750-28-1163 | 77 | 236 | 1.03 | 2.9 | 72 | 107 | 8 | 11.7 | 20.1 | 96.2 | 0.117 | 60.3 | &lt;0.010 |
| GC40-26-015 | 2026-03-05 | HF750-28-1163 | 77 | 244 | 1.02 | 2.8 | 75 | 108 | 8 | 11.9 | 20.2 | 96.2 | 0.121 | 60.2 | &lt;0.010 |
| GC40-26-016 | 2026-03-09 | HF750-28-1163 | 76 | 236 | 1.03 | 3.2 | 73 | 109 | 8 | 12.1 | 19.6 | 97.6 | 0.114 | 60.2 | &lt;0.010 |
| GC40-26-017 | 2026-03-10 | HF750-28-1163 | 75 | 242 | 1.01 | 3.2 | 77 | 112 | 9 | 11.5 | 20.2 | 95.5 | 0.117 | 59.8 | &lt;0.010 |
| GC40-26-018 | 2026-03-11 | HF750-28-1163 | 74 | 241 | 0.97 | 3.3 | 75 | 109 | 8 | 11.4 | 19.7 | 96 | 0.114 | 59.3 | &lt;0.010 |
| GC40-26-019 | 2026-03-12 | HF750-28-1207 | 98 | 240 | 1.02 | 3.4 | 69 | 100 | 8 | 12 | 19.6 | 95.9 | 0.107 | 59.4 | &lt;0.010 |
| GC40-26-020 | 2026-03-17 | HF750-28-1207 | 98 | 235 | 1.01 | 3.5 | 65 | 96 | 7 | 11.3 | 20.1 | 95.5 | 0.112 | 59.9 | &lt;0.010 |
| GC40-26-021 | 2026-03-19 | HF750-28-1207 | 97 | 239 | 0.97 | 3.5 | 66 | 97 | 7 | 11.5 | 19.5 | 96.9 | 0.109 | 59.4 | &lt;0.010 |
| GC40-26-022 | 2026-03-24 | HF750-28-1207 | 96 | 240 | 1.04 | 2.8 | 68 | 99 | 8 | 11.9 | 20.1 | 96.2 | 0.121 | 59.9 | &lt;0.010 |
| GC40-26-023 | 2026-03-25 | HF750-28-1207 | 96 | 238 | 1.01 | 3.6 | 67 | 98 | 8 | 11.5 | 20.2 | 96.8 | 0.123 | 59.7 | &lt;0.010 |
| GC40-26-024 | 2026-03-27 | HF750-28-1207 | 95 | 240 | 0.99 | 2.8 | 70 | 101 | 8 | 11.6 | 20 | 98.1 | 0.122 | 60.1 | &lt;0.010 |
| GC40-26-025 | 2026-03-30 | HF750-28-1207 | 94 | 237 | 1.03 | 2.8 | 68 | 100 | 8 | 11.8 | 20.1 | 97.2 | 0.117 | 60.2 | &lt;0.010 |
| GC40-26-026 | 2026-03-31 | HF750-28-1207 | 94 | 239 | 1.01 | 2.8 | 68 | 100 | 8 | 11.2 | 20.4 | 95.6 | 0.119 | 59.7 | &lt;0.010 |
| GC40-26-027 | 2026-04-01 | HF750-28-1207 | 93 | 244 | 0.97 | 2.9 | 68 | 98 | 7 | 11.2 | 20.5 | 96.2 | 0.116 | 59.6 | &lt;0.010 |
| GC40-26-028 | 2026-04-02 | HF750-28-1207 | 93 | 243 | 0.98 | 2.7 | 68 | 98 | 8 | 11.9 | 19.5 | 97.9 | 0.122 | 59.5 | &lt;0.010 |
| GC40-26-029 | 2026-04-03 | HF750-28-1207 | 92 | 235 | 0.98 | 3.1 | 67 | 100 | 8 | 11.1 | 20.1 | 97.8 | 0.119 | 60.2 | &lt;0.010 |
| GC40-26-030 | 2026-04-06 | HF750-28-1207 | 91 | 238 | 1.03 | 3 | 69 | 101 | 8 | 11.8 | 20 | 96.7 | 0.109 | 60.1 | &lt;0.010 |
| GC40-26-031 | 2026-04-08 | HF750-28-1207 | 91 | 241 | 1.04 | 3.2 | 70 | 102 | 8 | 12.2 | 19.9 | 97.3 | 0.112 | 59.7 | &lt;0.010 |
| GC40-26-032 | 2026-04-10 | HF750-28-1207 | 90 | 239 | 1.02 | 3 | 68 | 100 | 8 | 12 | 19.9 | 97.7 | 0.111 | 60.3 | &lt;0.010 |
| GC40-26-033 | 2026-04-14 | HF750-28-1207 | 89 | 238 | 0.97 | 2.6 | 69 | 102 | 8 | 11.1 | 20.4 | 97.6 | 0.114 | 59.2 | &lt;0.010 |
| GC40-26-034 | 2026-04-16 | HF750-28-1207 | 89 | 237 | 1 | 2.9 | 69 | 113 | 8 | 11.4 | 20 | 96.3 | 0.114 | 60 | &lt;0.010 |
| GC40-26-035 | 2026-04-17 | HF750-28-1207 | 88 | 236 | 1.04 | 2.5 | 69 | 103 | 8 | 12.2 | 19.7 | 97.7 | 0.117 | 59.2 | &lt;0.010 |
| GC40-26-036 | 2026-04-20 | HF750-28-1207 | 87 | 238 | 1.04 | 3.5 | 71 | 105 | 8 | 12.3 | 19.8 | 98 | 0.106 | 60.2 | &lt;0.010 |
| GC40-26-037 | 2026-04-21 | HF750-28-1207 | 86 | 243 | 1.01 | 2.8 | 72 | 103 | 8 | 11.9 | 19.9 | 96.3 | 0.115 | 59.2 | &lt;0.010 |
| GC40-26-038 | 2026-04-24 | HF750-28-1207 | 86 | 242 | 1.03 | 3.2 | 73 | 105 | 8 | 12.5 | 19.6 | 98 | 0.108 | 59.4 | &lt;0.010 |
| GC40-26-039 | 2026-04-27 | HF750-28-1207 | 85 | 238 | 1.03 | 3.2 | 70 | 102 | 8 | 11.7 | 20.2 | 96.8 | 0.112 | 59.5 | &lt;0.010 |
| GC40-26-040 | 2026-04-30 | HF750-28-1207 | 84 | 239 | 1.01 | 2.8 | 74 | 108 | 8 | 11.8 | 19.8 | 96.2 | 0.115 | 59.4 | &lt;0.010 |
| Straight-line fit: flux share = a + b x (NWP % of new) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Batches in fit (013 feed hold and 034 air lock left out) |   |   |   | 38 |   |   |   |   |   |   |   |   |   |   |   |
| Mean NWP |   |   |   | 86.6579 |   |   |   |   |   |   |   |   |   |   |   |
| Mean flux share |   |   |   | 0.8225 |   |   |   |   |   |   |   |   |   |   |   |
| Slope b |   |   |   | 0.0041 |   |   |   |   |   |   |   |   |   |   |   |
| Intercept a |   |   |   | 0.4648 |   |   |   |   |   |   |   |   |   |   |   |
| Residual standard deviation |   |   |   | 0.0136 |   |   |   |   |   |   |   |   |   |   |   |
| Permeability loss per batch, module 1163 (18 batches) |   |   |   | 0.6894 |   |   |   |   |   |   |   |   |   |   |   |
| Permeability loss per batch, module 1207 (22 batches) |   |   |   | 0.6629 |   |   |   |   |   |   |   |   |   |   |   |
| Average permeability loss per batch, Rev F |   |   |   | 0.6761 |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

(1 chart on this sheet)

**Sheet: Flux model**

| Flux model: time to concentrate and diafilter, from pilot flux |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Trapezoid integration of 1/flux. Flux interpolated on ln(OD) from DR-26-031 sheet 2, then scaled for TMP from sheet 1. Results here are pilot rate, before the batch-log correction. |   |   |   |   |   |   |   |   |   |
| Rev F, nominal batch |   |   |   |   |   |   |   |   |   |
| Feed L | Feed OD | Loop L, feed | Loop L, DF | Area m² | Shear s⁻¹ | TMP bar | DV |   | Loop L, final |
| 240 | 1 | 50 | 24 | 2.8 | 6000 | 0.6 | 10 |   | 8 |
| Node | Permeate L | OD | Table row | Pilot flux | TMP factor | Flux used | h per L | Minutes |   |
| Feed stage, level held, CV-301 feeding |   |   |   |   |   |   |   |   |   |
| 0 | 0 | 1 | 1 | 92.2 | 1.0905 | 100.541 | 0.0036 | 0 |   |
| 1 | 19 | 1.38 | 1 | 87.5998 | 1.0828 | 94.8527 | 0.0038 | 4.1709 |   |
| 2 | 38 | 1.76 | 1 | 84.1258 | 1.077 | 90.6039 | 0.0039 | 4.393 |   |
| 3 | 57 | 2.14 | 2 | 81.2154 | 1.0724 | 87.0914 | 0.0041 | 4.5843 |   |
| 4 | 76 | 2.52 | 2 | 78.5951 | 1.0685 | 83.9756 | 0.0043 | 4.7616 |   |
| 5 | 95 | 2.9 | 2 | 76.3435 | 1.0651 | 81.3146 | 0.0044 | 4.9277 |   |
| 6 | 114 | 3.28 | 3 | 74.7694 | 1.0622 | 79.4188 | 0.0045 | 5.0668 |   |
| 7 | 133 | 3.66 | 3 | 73.5033 | 1.0596 | 77.8822 | 0.0046 | 5.1771 |   |
| 8 | 152 | 4.04 | 3 | 72.3624 | 1.0572 | 76.5031 | 0.0047 | 5.2748 |   |
| 9 | 171 | 4.42 | 3 | 71.3241 | 1.0551 | 75.2527 | 0.0047 | 5.3661 |   |
| 10 | 190 | 4.8 | 3 | 70.3715 | 1.0531 | 74.1095 | 0.0048 | 5.4521 |   |
| CV-301 empty, concentrate to DF volume |   |   |   |   |   |   |   |   |   |
| 0 | 190 | 4.8 | 3 | 70.3715 | 1.0531 | 74.1095 | 0.0048 | 0 |   |
| 1 | 193.538 | 5.1656 | 4 | 69.297 | 1.0514 | 72.8569 | 0.0049 | 1.0319 |   |
| 2 | 196.826 | 5.559 | 4 | 67.9384 | 1.0496 | 71.3097 | 0.005 | 0.9776 |   |
| 3 | 199.882 | 5.9823 | 4 | 66.5798 | 1.0479 | 69.7674 | 0.0051 | 0.9283 |   |
| 4 | 202.721 | 6.4379 | 4 | 65.2212 | 1.0461 | 68.2297 | 0.0052 | 0.8818 |   |
| 5 | 205.359 | 6.9282 | 4 | 63.8626 | 1.0444 | 66.6968 | 0.0054 | 0.8381 |   |
| 6 | 207.81 | 7.4558 | 4 | 62.504 | 1.0426 | 65.1687 | 0.0055 | 0.7969 |   |
| 7 | 210.089 | 8.0237 | 5 | 61.1556 | 1.0409 | 63.656 | 0.0056 | 0.7579 |   |
| 8 | 212.205 | 8.6347 | 5 | 60.0514 | 1.0391 | 62.4017 | 0.0057 | 0.7197 |   |
| 9 | 214.172 | 9.2923 | 5 | 58.9471 | 1.0374 | 61.1512 | 0.0058 | 0.6824 |   |
| 10 | 216 | 10 | 5 | 57.8429 | 1.0356 | 59.9047 | 0.006 | 0.6472 |   |
| Diafilter at constant volume |   |   |   |   |   |   |   |   |   |
| 0 | 240 | 10 | 5 | 57.8429 | 1.0356 | 59.9047 | 0.006 | 85.8507 |   |
| Final concentration |   |   |   |   |   |   |   |   |   |
| 0 | 216 | 10 | 5 | 57.8429 | 1.0356 | 59.9047 | 0.006 | 0 |   |
| 1 | 218.497 | 11.1612 | 5 | 56.1901 | 1.0351 | 58.1606 | 0.0061 | 0.9066 |   |
| 2 | 220.734 | 12.4573 | 6 | 54.5216 | 1.0345 | 56.4023 | 0.0063 | 0.8371 |   |
| 3 | 222.739 | 13.9039 | 6 | 52.8226 | 1.0339 | 54.6143 | 0.0065 | 0.774 |   |
| 4 | 224.535 | 15.5185 | 6 | 51.1235 | 1.0333 | 52.8282 | 0.0068 | 0.7166 |   |
| 5 | 226.144 | 17.3205 | 6 | 49.4245 | 1.0328 | 51.0442 | 0.007 | 0.6641 |   |
| 6 | 227.585 | 19.3318 | 6 | 47.7255 | 1.0322 | 49.262 | 0.0072 | 0.6162 |   |
| 7 | 228.877 | 21.5767 | 7 | 45.8338 | 1.0316 | 47.2831 | 0.0076 | 0.5736 |   |
| 8 | 230.034 | 24.0822 | 7 | 43.8559 | 1.031 | 45.2174 | 0.0079 | 0.5364 |   |
| 9 | 231.071 | 26.8788 | 7 | 41.8779 | 1.0305 | 43.154 | 0.0083 | 0.5031 |   |
| 10 | 232 | 30 | 8 | 39.9 | 1.0299 | 41.0929 | 0.0087 | 0.4729 |   |
| Rev G, nominal batch |   |   |   |   |   |   |   |   |   |
| Feed L | Feed OD | Loop L, feed | Loop L, DF | Area m² | Shear s⁻¹ | TMP bar | DV |   |   |
| 240 | 1 | 50 | 6 | 1.4 | 4000 | 0.3 | 6 |   |   |
| Node | Permeate L | OD | Table row | Pilot flux | TMP factor | Flux used | h per L | Minutes |   |
| Feed stage, level held, CV-301 feeding |   |   |   |   |   |   |   |   |   |
| 0 | 0 | 1 | 1 | 81 | 1 | 81 | 0.0088 | 0 |   |
| 1 | 19 | 1.38 | 1 | 77.1897 | 1 | 77.1897 | 0.0093 | 10.301 |   |
| 2 | 38 | 1.76 | 1 | 74.3123 | 1 | 74.3123 | 0.0096 | 10.7534 |   |
| 3 | 57 | 2.14 | 2 | 71.9824 | 1 | 71.9824 | 0.0099 | 11.135 |   |
| 4 | 76 | 2.52 | 2 | 70.007 | 1 | 70.007 | 0.0102 | 11.4719 |   |
| 5 | 95 | 2.9 | 2 | 68.3097 | 1 | 68.3097 | 0.0105 | 11.776 |   |
| 6 | 114 | 3.28 | 3 | 66.5724 | 1 | 66.5724 | 0.0107 | 12.076 |   |
| 7 | 133 | 3.66 | 3 | 64.9415 | 1 | 64.9415 | 0.011 | 12.3852 |   |
| 8 | 152 | 4.04 | 3 | 63.4719 | 1 | 63.4719 | 0.0113 | 12.6839 |   |
| 9 | 171 | 4.42 | 3 | 62.1344 | 1 | 62.1344 | 0.0115 | 12.9672 |   |
| 10 | 190 | 4.8 | 3 | 60.9073 | 1 | 60.9073 | 0.0117 | 13.2372 |   |

… (198 more rows in the original file)

… (1 more sheets in the original file: Pilot data)

## MPI-0417\_RevG\_DRAFT\_GC-40\_TFF\_purification.docx

[Open the file](output/MPI-0417_RevG_DRAFT_GC-40_TFF_purification.docx) · Word document, 108 KB

#### 1. Purpose and scope

Concentrates and purifies GC-40 gold conjugate from conjugation (MPI-0416) and formulates it as OD 20 bulk for dispensing (MPI-0419). Removes free IgG and conjugation salts. One batch is 240 L at OD530 1.0.

**DRAFT for engineering batches under CR-26-052. Azide goes into the bulk at step 19 and nowhere else. No azide enters the skid.**

#### 2. References

QS-2208 GC-40 purification and bulk limits. EQ-310 skid data sheet. EHS-114 liquid waste routing. DR-26-031 TFF characterization. MPI-0416 Conjugation. MPI-0419 Bulk filtration and fill.

#### 3. Equipment and materials

| **Item**            | **ID / part**                                                   | **Quantity per batch**                                |
|---------------------|-----------------------------------------------------------------|-------------------------------------------------------|
| TFF skid            | SK-310, recirculation tank TK-310                               | 1                                                     |
| Hollow fiber module | HF750-14, 750 kDa mPES, 1.4 m², lumen 0.26 L                    | 1 installed                                           |
| DF buffer tank      | TK-305, portable, 100 L, connected at XV-2. TK-302 is not used. | 1                                                     |
| DF buffer           | 5 mM borate, pH 8.5, BSA 2.0 mg/mL. NO AZIDE.                   | 55 L (BSA RM-0211, 110 g)                             |
| Azide stock         | Sodium azide 5 % w/v, RM-0192. For BV-320 only.                 | about 120 mL                                          |
| CIP solution        | 0.1 N NaOH, made in TK-310                                      | 14 L (140 mL of 10 N)                                 |
| Storage solution    | 0.1 N NaOH, fresh, made in TK-310                               | 7 L (70 mL of 10 N)                                   |
| NaOH stock          | 10 N, RM-0054                                                   | 210 mL                                                |
| Citric acid         | 50 % w/v, for NT-2                                              | about 270 mL                                          |
| Purified water      | PW drop, meter FQ-31                                            | 49 L to skid, plus make-up of the above. 125 L in all |

#### 4. Process settings

| **Setting**              | **Value**                                                                                                                                     | **Control**                                 |
|--------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------|
| Crossflow                | 9.8 L/min (4000 s⁻¹)                                                                                                                          | FI-312 / P-311 VFD                          |
| TMP                      | 0.30 bar = (PI-313 + PI-315)/2 − PI-317                                                                                                       | PCV-316                                     |
| TK-310 level, feed stage | 50 L in the loop = 48.4 L on LIC-310, held while CV-301 feeds                                                                                 | LIC-310 on XV-1                             |
| Concentration            | 240 L to 6.0 L in the loop (OD 40) = 4.4 L on LIC-310                                                                                         | LIC-310. FI-318 total as a cross-check only |
| Diafiltration            | 6 diavolumes at 6.0 L, constant volume (36 L)                                                                                                 | LIC-310 on XV-2, FI-318 total               |
| Final concentration      | None. OD 40 is diluted to OD 20 in BV-320.                                                                                                    | —                                           |
| Recovery chase           | 2 × 2.0 L DF buffer, 5 L/min                                                                                                                  | XV-2, FI-312                                |
| Purification time        | 5.0 h maximum, XV-1 open to end of last chase                                                                                                 | Clock                                       |
| Expected stage times     | Feed stage 135 to 160 min. Concentration 43 to 50 min. Diafiltration 57 to 65 min. New module at the low end, module at 75 % at the high end. | Clock                                       |
| Time without azide       | 8 h maximum, buffer make-up (step 6) to azide in bulk (step 19)                                                                               | Clock                                       |
| Temperature              | 18 to 24 °C                                                                                                                                   | Room                                        |

Loop volume = LIC-310 level + 1.3 L piping + 0.26 L lumen. The offset is 1.56 L with this module. It was 1.83 L with HF750-28.

#### 5. Process flow

(picture: Rev G process flow: flush and equilibrate, concentrate 240 to 6 L, diafilter 6 DV, drain chase adjust and add azide, rinse CIP and store, with inputs above and outlets below each box.)

*Figure 1. Rev G process flow with nominal volumes per batch. The storage solution left in the skid (7 L) goes to NT-2 at the start of the next batch. Nothing goes to WT-12.*

#### 6. Procedure

[TABLE]

**Stop and call process engineering if:**

| **What you see**                                             | **What to do**                                                                                               |
|--------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------|
| Permeate pink or red, or OD530 above 0.05                    | Close the permeate valve. Stop P-311. No gold to PS-3. A fiber may be broken. Do not restart on this module. |
| LIC-310 below 4.0 L in step 13                               | Close the permeate valve until XV-2 brings the level back to 4.4 L. Call if it happens twice.                |
| Purification will pass 5.0 h, or azide will not be in by 8 h | Finish the stage you are in. Record the time. Hold the bulk for Quality.                                     |
| Azide found in TK-305 or the skid                            | Do not open the PS-3 or NT-2 valve. That liquid goes to WT-12.                                               |
| OD530 in step 17 below 20                                    | Add no buffer. Hold the bulk.                                                                                |

#### 7. Waste

WT-12 receives nothing from a normal Rev G batch. Permeate, equilibration buffer and spare buffer are azide-free and go to PS-3, about 290 L per batch with the late rinse. Storage solution, flush and spent CIP go to NT-2, about 56 L. Neutralize NT-2 to pH 6.0 to 9.0 with 50 % citric acid before release to PS-3. The drained heel and first rinse go to GR-07, about 7.5 L. Return GR-07 to the refiner when full.

Any liquid that has touched azide goes to WT-12 only, at any concentration. That includes spilled stock, leftover stock and bulk samples. Never put it in NT-2, where acid is added.

| **Steps**   | **Outlet**                      |
|-------------|---------------------------------|
| A to E      | WT-12 for step C, then NT-2     |
| 2 to 5      | NT-2                            |
| 7 to 14     | Outlet header to PS-3           |
| 15 to 16    | XV-5 to BV-320, permeate closed |
| 21 (TK-305) | PS-3 direct                     |
| 22          | XV-5 to GR-07, permeate closed  |
| 23          | PS-3                            |
| 24          | NT-2. 25 stays in the skid      |

#### 8. Revision history

| **Rev** | **Date**         | **Change**                                                                                                                                                                                                                                                                                                                                                                                                                                                              | **Author** |
|---------|------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------|
| D       | 2021-11-08       | First issue on SK-310. Settings scaled from bead line MPI-0388.                                                                                                                                                                                                                                                                                                                                                                                                         | J. Tanaka  |
| E       | 2023-02-27       | Second chase added. Yield limit raised to 94 %.                                                                                                                                                                                                                                                                                                                                                                                                                         | J. Tanaka  |
| F       | 2024-09-16       | Module changed from HF750-42 to HF750-28. Volumes per m² kept.                                                                                                                                                                                                                                                                                                                                                                                                          | A. White   |
| G       | DRAFT 2026-05-20 | CR-26-052. Module HF750-28 to HF750-14. Crossflow 29.5 to 9.8 L/min, TMP 0.60 to 0.30 bar. Diafiltration at 6 L and 6 DV (was 24 L and 10 DV); second concentration removed. Chases 1.5 to 2.0 L. DF buffer azide-free, 275 to 55 L, TK-302 to TK-305; azide added in BV-320. Permeate to PS-3, not WT-12. PW flush 40 to 25 L/m², pre-CIP rinse 20 to 10 L/m², post-CIP flush removed. Permeability test moved ahead of product. CIP 0.5 N, 20 L/m² to 0.1 N, 10 L/m². | H. Pierce  |
