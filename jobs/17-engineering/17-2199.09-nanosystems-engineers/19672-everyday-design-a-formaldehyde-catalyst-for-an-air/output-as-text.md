# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TR800\_catalyst\_calculations\_TCC-2601.xlsx

[Open the file](output/TR800_catalyst_calculations_TCC-2601.xlsx) · Excel workbook, 79 KB

**Sheet: Summary**

| TR-800 formaldehyde catalyst: design against TR800-CS-02 Rev B, section 2 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| All values are live. Change the blue cells on Inputs and everything here, and the batch sheet, follows. |   |   |   |   |   |   |
|   | Design | 0.5% Pt - 1% Na on TiO2, Pt 1.6 nm (fresh mean), 85 g/L washcoat on Marlow SQ-150 200/12 x 75 mm |   |   |   |   |
| Line | Item | Limit | Predicted | With line tolerances | Result | Basis |
| 2.1 | Airflow | 800 cfm actual | 800 cfm; 1.17 m/s |   | Design basis | Face velocity through 16 clear openings of 142 x 142 mm |
| 2.2 | Formaldehyde at inlet | 0.5 ppm | 0.5 ppm |   | Design basis | All tests were run at about 500 ppb |
| 2.3 | Single-pass removal, end of interval | at least 75% | 77.7% at 30% RH; 80.1% at 50%; 79.9% at 75% | 75.2% at 30% RH | OK | Aged core data, scaled from 50 to 75 mm. Tolerance case: loading 8% low and Pt 5% low |
| 2.4 | Service interval | 4,000 h | 500 h soak |   | OK | All end-of-interval figures use cores after the agreed soak |
| 2.5 | Conversion to CO2 | at least 90% | 96.3% fresh; 95.7% aged |   | OK | Lowest single P-03 powder run. Not measured on cores; checked on the pilot lot |
| 2.6 | Pressure drop | at most 0.17 in. w.c. (42.3 Pa) | 0.164 in. w.c. (40.9 Pa) | 0.167 in. w.c. (41.7 Pa) | OK | Nominal block, loading 8% high. Wall thickness at the Marlow limit would go over; block lot checked first |
| 2.7 | Blocks | 16, 150 x 150, 50 or 75 mm | 16 x 200/12, 75 mm deep | up to 75.8 mm deep | OK | Frame TR800-311 says 75 max and needs opening: see specification, section 4 |
| 2.8 | Weight of 16 coated blocks | at most 20 kg | 16.3 kg | 17.9 kg | OK | Tolerance case: block 10% heavy and loading 8% high |
| 2.9 | Precious metal in 16 blocks | at most \$800 | \$696 (10.56 g Pt) | \$789 | OK | At \$2,050 per troy ounce. Tolerance case: loading 8% high and Pt 5% high |
| 2.10 | Washcoat adhesion loss | at most 2.0% | 1.1% | 1.3% | OK | Between tested cores at 81 and 99 g/L |
| 2.11 | Not allowed | no ozone; no chloride metal salts | none used |   | OK | No lamp, heater or high voltage in the stage. Pt ammine nitrate and sodium nitrate |
| Pilot batch of 20 blocks |   |   |   |   |   |   |
|   | Platinum to weigh out, as metal | 15.00 g, worth \$988 |   |   |   |   |
|   | of which stays on the 20 blocks | 13.20 g, worth \$870 |   |   |   |   |
|   | of which goes to metal recovery | 1.80 g (12% slurry hold-up and blow-off) |   |   |   |   |
|   | Platinum solution | 378.7 g of 740 g in stock |   |   |   |   |
| Tabs |   |   |   |   |   |   |
|   | Inputs | requirements, design choices, process card, stock assays, model constants |   |   |   |   |
|   | Batch sheet | Carlos: every quantity for the 20 blocks |   |   |   |   |
|   | Block log | weights and loading, block by block |   |   |   |   |
|   | Design | the prediction, step by step, with independent checks |   |   |   |   |
|   | Options | all blocks, all powders, and the loading window |   |   |   |   |
|   | Tolerances | tolerance cases and the source of each acceptance limit |   |   |   |   |
|   | Core runs, Powders, Powder runs, TEM | test data and how it was reduced |   |   |   |   |

**Sheet: Inputs**

| Inputs, design choices and model constants |   |   |   |   |   |
|---|---|---|---|---|---|
| Blue = typed value with its source. Black = formula. |   |   |   |   |   |
| Requirements (TR800-CS-02 Rev B) |   |   |   |   |   |
| Airflow | 800 | cfm actual | 2.1 |   |   |
| Formaldehyde at inlet | 500 | ppb | 2.2 |   |   |
| Single-pass removal, minimum | 0.75 |   | 2.3, at 30 to 75% RH, end of interval |   |   |
| CO2 formed / formaldehyde removed, minimum | 0.9 |   | 2.5 |   |   |
| Pressure drop, maximum | 0.17 | in. w.c. | 2.6 |   |   |
| Weight of 16 coated blocks, maximum | 20 | kg | 2.8 |   |   |
| Precious metal in 16 blocks, maximum | 800 | \$ | 2.9 |   |   |
| Platinum price | 2050 | \$/troy oz | 2.9 |   |   |
| Palladium price | 1480 | \$/troy oz | 2.9 |   |   |
| Gold price | 4300 | \$/troy oz | 2.9 |   |   |
| Adhesion loss, maximum | 2 | % | 2.10 |   |   |
| Blocks installed | 16 |   | 2.7 |   |   |
| Blocks ordered for the pilot | 20 |   | Section 4: 16 installed, 2 spares, 2 to cut up |   |   |
| Block side | 0.15 | m | 2.7; coated over the full section |   |   |
| Clear opening per block | 0.142 | m | Section 3; all the air goes through this, not through 150 x 150 |   |   |
| Design choices |   |   |   |   |   |
| Block cell pitch | 1.8 | mm | Marlow SQ-150, 200/12 |   |   |
| Block wall | 0.3 | mm | Marlow SQ-150, 200/12 |   |   |
| Geometric surface | 1.85 | m²/L | Marlow SQ-150, 200/12 |   |   |
| Block weight per litre | 0.52 | kg/L | Marlow SQ-150, 200/12 |   |   |
| Block depth | 0.075 | m | 75 mm blocks |   |   |
| Washcoat loading | 85 | g/L | Design choice. Dry washcoat per litre of block, nominal outside dimensions |   |   |
| Platinum | 0.5 | wt% | Powder P-03 nominal; on total dry catalyst |   |   |
| Sodium | 1 | wt% | Powder P-03 nominal; on total dry catalyst |   |   |
| Process card PC-14 and stock list 6 Feb 2026 |   |   |   |   |   |
| Catalyst share of dry washcoat | 0.92 |   | PC-14: 92 parts catalyst, 8 parts binder TiO2 |   |   |
| Coating yield | 0.88 |   | PC-14: average of last nine jobs |   |   |
| Impregnation solution | 0.6 | mL/g dry TiO2 | PC-14 step 2; density 1.0 g/mL |   |   |
| Slurry solids | 0.35 |   | PC-14 step 7 |   |   |
| Maximum dry support or powder per load | 2000 | g | PC-14 steps 3, 5, 6 |   |   |
| Maximum dry washcoat per dip | 60 | g/L | PC-14 step 8 |   |   |
| Jar mill capacity | 12000 | g slurry | PC-14 step 7 |   |   |
| Furnace capacity, blocks | 24 | blocks | PC-14 step 10 |   |   |
| Loading tolerance | 0.08 |   | PC-14: block to block |   |   |
| Metal tolerance | 0.05 |   | PC-14: ICP |   |   |
| Sodium tolerance | 0.1 |   | PC-14: ICP |   |   |
| CO uptake tolerance | 0.1 |   | PC-14: repeat powder batches |   |   |
| Pt solution assay | 0.0396 | g Pt/g | Pt-014, lot 25-311 |   |   |
| NaNO3 purity | 0.99 |   | Na-002, lot 25-260 |   |   |
| Titania LOI | 0.018 |   | Ti-021, lot 25-288 (same lot as the screening powders) |   |   |
| Binder sol TiO2 | 0.2 |   | Ti-030, lot 25-301 |   |   |
| Constants |   |   |   |   |   |
| cfm to m³/s | 0.0005 |   | 0.3048³ / 60 |   |   |
| Pascal per in. w.c. | 249.089 | Pa | Water at 4 °C |   |   |
| Grams per troy ounce | 31.1035 | g |   |   |   |
| Air density | 1.184 | kg/m³ | Core test file, Notes |   |   |
| Air viscosity | 0 | Pa·s | Core test file, Notes |   |   |
| Formaldehyde diffusivity | 0 | m²/s | Core test file, Notes (0.16 cm²/s) |   |   |
| Core open diameter | 0.024 | m | Core test file |   |   |
| Core length | 0.05 | m | Core test file |   |   |
| Na / NaNO3 molar mass | 0.2705 |   | 22.990 / 84.995 |   |   |
| Model constants, least-squares fit to the core runs (residuals are live on Core runs) |   |   |   |   |   |
| Effective diffusivity in the washcoat | 0 | m²/s | From the five P-03 loadings, 60 to 151 g/L, fresh |   |   |
| Dry washcoat density | 1.15 | g/cm³ | Loading / surface / SEM thickness, mean of the P-03 cores at 60 to 119 g/L |   |   |
| Channel friction factor multiplier | 1.032 |   | On laminar square-duct theory (f·Re = 14.23); Marlow bare-block table and cores up to 119 g/L |   |   |
| Entrance and exit loss | 1.5 | velocity heads | Same fit |   |   |
| Washcoat rate constant, 1/s |   |   |   |   |   |

… (21 more rows in the original file)

**Sheet: Batch sheet**

| BATCH SHEET  Job TCC-2601, 20 pilot blocks for TR-800 (process card PC-14 Rev 6) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Quantities are live from Inputs. Yellow cells are for the weights actually used. Metal and Na are wt% of element on total dry catalyst; titania is the balance. |   |   |   |   |   |   |   |   |   |   |
| A. Target |   |   |   |   |   |   |   |   |   |   |
|   | Blocks to coat | 200/12 x 75 mm, Sub-202 | 20 | blocks |   |   |   |   |   |   |
|   | Loading | dry washcoat | 85 | g/L |   |   |   |   |   |   |
|   | Dry washcoat on one block | 1.6875 L per block | 143.438 | g |   |   |   |   |   |   |
|   | Dry washcoat on 20 blocks |   | 2868.75 | g |   |   |   |   |   |   |
|   | Dry solids to go in the slurry | divide by 88% coating yield | 3259.94 | g |   |   |   |   |   |   |
|   | Dry catalyst to make | 92 parts in 100 | 2999.15 | g |   |   |   |   |   |   |
|   | Powder loads (2.0 kg limit) | make A and B alike | 2 | loads |   |   |   |   |   |   |
| B. Powder: weigh out for each load (steps 1 to 6) |   |   |   |   |   |   |   |   |   |   |
| Step | Material | Stock item and lot | Load A | Load B | Total | Unit | On hand 6 Feb | Left after job | Actual, A | Actual, B |
| 1 | Dry TiO2 needed (for reference, do not weigh this) | 98.5% of catalyst | 1477.08 | 1477.08 | 2954.16 | g |   |   |   |   |
| 1 | Titania powder, as it stands | Ti-021, lot 25-288, LOI 1.8% | 1504.15 | 1504.15 | 3008.31 | g | 9400 | 6391.69 |   |   |
| 2 | Platinum ammine nitrate solution | Pt-014, lot 25-311, 3.96% Pt | 189.34 | 189.34 | 378.68 | g | 740 | 361.32 |   |   |
| 2 | Sodium nitrate | Na-002, lot 25-260, 99.0% | 55.9999 | 55.9999 | 112 | g | 1850 | 1738 |   |   |
| 2 | Finished solution, total | 0.60 mL per g dry TiO2; mL = g | 886.248 | 886.248 | 1772.5 | mL |   |   |   |   |
| 2 | DI water to make up to that total | Wa-001 | 640.908 | 640.908 | 1281.82 | g |   |   |   |   |
| 6 | Dry catalyst out of reduction | expected | 1499.57 | 1499.57 | 2999.15 | g |   |   |   |   |
|   | Platinum metal in the load | check figure | 7.4979 | 7.4979 | 14.9957 | g |   |   |   |   |
|   | Sodium metal in the load | check figure | 14.9957 | 14.9957 | 29.9915 | g |   |   |   |   |
| C. Slurry: one mill batch from loads A and B together (step 7) |   |   |   |   |   |   |   |   |   |   |
| Step | Material | Stock item and lot |   |   | Total | Unit | On hand 6 Feb | Left after job | Actual |   |
| 7 | Reduced catalyst, loads A + B | from step 6 |   |   | 2999.15 | g |   |   |   |   |
| 7 | Titania sol binder | Ti-030, lot 25-301, 20.0% TiO2 |   |   | 1303.98 | g | 6200 | 4896.02 |   |   |
| 7 | Finished slurry, 35% solids | jar limit 12,000 g |   |   | 9314.12 | g |   |   |   |   |
| 7 | Water to add in all (DI water + nitric acid) | Wa-001 and Ac-001 |   |   | 5011 | g |   |   |   |   |
| 7 | of which 10% nitric acid, set aside | Ac-001; on hand is 3.5 L |   |   | 100 | g | 3500 | 3400 |   |   |
| 7 | of which DI water, charge at the start | Wa-001 |   |   | 4911 | g |   |   |   |   |
| 7 | Dry TiO2 from the sol | check figure |   |   | 260.796 | g |   |   |   |   |
| D. Blocks and dips (steps 8 to 11) |   |   |   |   |   |   |   |   |   |   |
| Step | Item | Basis | Value | Unit |   |   | On hand 6 Feb | Left after job | Actual |   |
| 8 | Blocks, Marlow SQ-150 200/12 x 75 mm | Sub-202, boxes 4503 and 4504 | 20 | blocks |   |   | 28 | 8 |   |   |
| 8 | Dips | 60 g/L limit per dip | 2 | dips |   |   |   |   |   |   |
| 8 | Dry gain per block, each dip | weigh after 120 °C, 1 h | 71.7188 | g |   |   |   |   |   |   |
| 8 | Wet slurry per block, each dip | at 35% solids | 204.911 | g |   |   |   |   |   |   |
| 8 | Dry gain per block after the last dip | target | 143.438 | g |   |   |   |   |   |   |
| 8 / 11 | Dry gain per block, lowest to accept | 78.2 g/L | 131.963 | g |   |   |   |   |   |   |
| 8 / 11 | Dry gain per block, highest to accept | 91.8 g/L | 154.912 | g |   |   |   |   |   |   |
| 8 / 11 | Coated block, about | bare block 877.5 g by data sheet; use real tare | 1020.94 | g |   |   |   |   |   |   |
| 9, 10 | Furnace loads for blocks | 24 per load | 1 | load |   |   |   |   |   |   |
| 11 | Blocks to cut up | adhesion, Pt assay, cores | 2 | blocks |   |   |   |   |   |   |
| E. Checks before starting |   |   |   |   |   |   |   |   |   |   |
|   | Platinum solution in stock covers the job | OK |   |   |   |   |   |   |   |   |
|   | Titania, sodium nitrate and sol in stock cover the job | OK |   |   |   |   |   |   |   |   |
|   | Each load within 2.0 kg at mixer, calciner and reduction | OK |   |   |   |   |   |   |   |   |
|   | Slurry fits the jar in one batch | OK |   |   |   |   |   |   |   |   |
|   | Blocks fit the furnace in one load | OK |   |   |   |   |   |   |   |   |
|   | Pt + Na + TiO2 adds up to the catalyst weight | OK |   |   |   |   |   |   |   |   |
|   | Dry solids / slurry = 35% | OK |   |   |   |   |   |   |   |   |
| F. Notes for this job |   |   |   |   |   |   |   |   |   |   |
| • | Use Pt-014 only. Pt-009 (chloroplatinic acid) and Au-003 are chlorides and are barred by TR800-CS-02 line 2.11. |   |   |   |   |   |   |   |   |   |
| • | Titania: 1.8% LOI is from the stock list. If the drum has been open, rerun LOI and weigh dry TiO2 / (1 - LOI). |   |   |   |   |   |   |   |   |   |
| • | Reduce powder at 300 °C, no higher. P-05, the same powder reduced at 500 °C, lost 83% of its CO uptake and 83% of its rate. |   |   |   |   |   |   |   |   |   |
| • | Hold loads A and B apart until ICP (Pt 0.475 to 0.525%, Na 0.90 to 1.10%) and CO uptake (14.0 to 17.1 µmol/g) are in. Then mill together. |   |   |   |   |   |   |   |   |   |
| • | Acid: PC-14 sets the pH (3.5 to 4.0), not an amount. 100 g is an allowance. Add in small steps, then top up with DI water so acid + top-up = 100 g. If more is needed, record it. |   |   |   |   |   |   |   |   |   |
| • | If the reduced powder weighs other than planned, scale sol and water by actual catalyst / planned catalyst. Keep 8 parts binder to 92 parts catalyst. |   |   |   |   |   |   |   |   |   |
| • | Keep ICP and CO uptake samples to about 5 g per load. The quantities above carry no extra powder for samples. |   |   |   |   |   |   |   |   |   |
| • | Tare each block dry. Cordierite takes up to 19% water, so weigh straight from the drying oven, cooled in dry air. |   |   |   |   |   |   |   |   |   |
| • | Before any coating, cut one bare 75 mm core from a spare block in each Sub-202 box to be used and check its pressure drop: 33.4 Pa or less at 31.8 L/min (24 mm open diameter). Powder work does not have to wait for this. |   |   |   |   |   |   |   |   |   |

… (1 more rows in the original file)

**Sheet: Block log**

| Block weight log, 20 pilot blocks |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Fill in the yellow cells; loading and verdict fill themselves. Loading = dry washcoat / nominal block volume. |   |   |   |   |   |   |   |   |
| Target gain | 143.438 | g | Accept | 131.963 | 154.912 | g |   |   |
| Block | Bare, dry, g | After dip 1, dry, g | After dip 2, dry, g | Final, after reduction, g | Dry washcoat, g | Loading, g/L | Verdict | Use / remarks |
| TR-01 |   |   |   |   |   |   |   |   |
| TR-02 |   |   |   |   |   |   |   |   |
| TR-03 |   |   |   |   |   |   |   |   |
| TR-04 |   |   |   |   |   |   |   |   |
| TR-05 |   |   |   |   |   |   |   |   |
| TR-06 |   |   |   |   |   |   |   |   |
| TR-07 |   |   |   |   |   |   |   |   |
| TR-08 |   |   |   |   |   |   |   |   |
| TR-09 |   |   |   |   |   |   |   |   |
| TR-10 |   |   |   |   |   |   |   |   |
| TR-11 |   |   |   |   |   |   |   |   |
| TR-12 |   |   |   |   |   |   |   |   |
| TR-13 |   |   |   |   |   |   |   |   |
| TR-14 |   |   |   |   |   |   |   |   |
| TR-15 |   |   |   |   |   |   |   |   |
| TR-16 |   |   |   |   |   |   |   |   |
| TR-17 |   |   |   |   |   |   |   |   |
| TR-18 |   |   |   |   |   |   |   |   |
| TR-19 |   |   |   |   |   |   |   |   |
| TR-20 |   |   |   |   |   |   |   |   |
| Average |   |   |   |   |   |   |   |   |
| Give the two cut-up blocks, and the 16 for the unit, in the last column. Choose the 16 closest to target. |   |   |   |   |   |   |   |   |
| Measure depth too: blocks over 75.0 mm will not fit the frame as drawn (TR800-311, 75 max). |   |   |   |   |   |   |   |   |

**Sheet: Design**

| Prediction for the chosen design |   |   |   |   |   |
|---|---|---|---|---|---|
| Wall reaction and channel mass transfer in series; constants fitted to the core runs. Definitions are at the foot of the Core runs tab. |   |   |   |   |   |
| Flow |   |   |   |   |   |
| Airflow | 0.3776 | m³/s |   |   |   |
| Clear face area, 16 openings | 0.3226 | m² | 142 x 142 mm openings. The full 150 x 150 would give 1.05 m/s and flatter every prediction. |   |   |
| Face velocity | 1.1703 | m/s |   |   |   |
| Equivalent flow on a 24 mm core | 31.7651 | L/min | Flow that puts a 24 mm core at the unit face velocity |   |   |
| Coat and channel |   |   |   |   |   |
| Volume of one block | 1.6875 | L |   |   |   |
| Coat thickness | 39.953 | µm |   |   |   |
| Open channel width, coated | 1.4201 | mm |   |   |   |
| Open area, coated | 0.6224 |   |   |   |   |
| Channel mass transfer, km | 0.0377 | m/s |   |   |   |
| Surface passed per m of face velocity | 118.562 | s/m | Bare surface per m² of face, divided by face velocity |   |   |
| Predicted single-pass removal, 500 ppb, 25 °C |   |   |   |   |   |
| State and humidity | ks, m/s | NTU | Removal | Outlet, ppb | Note |
| Fresh, 50% RH | 0.024 | 1.7408 | 0.8246 | 87.6896 | 30% and 75% RH were not run on fresh cores; fresh powder at those humidities is slower than at 50% |
| End of interval, 30% RH | 0.0191 | 1.5022 | 0.7774 | 111.32 | Governs: driest point is the slowest in every aged core |
| End of interval, 50% RH | 0.0213 | 1.6145 | 0.801 | 99.4929 |   |
| End of interval, 75% RH | 0.0211 | 1.6048 | 0.7991 | 100.462 |   |
| Checks on the 30% RH figure, straight from two aged cores |   |   |   |   |   |
| Core C-3-80 (W22) scaled to 75 mm and unit velocity | 0.7733 | 81 g/L | NTU x depth ratio / velocity ratio, no model |   |   |
| Core C-3-100 (W25) scaled the same way | 0.8047 | 99 g/L |   |   |   |
| Straight line between them at the design loading | 0.7803 |   | Agrees with the model within half a point |   |   |
| Pressure drop at 800 cfm |   |   |   |   |   |
| Predicted, coated blocks | 40.9141 | Pa | Channel friction with the coat in place, plus entrance and exit losses |   |   |
| Predicted, coated blocks | 0.1643 | in. w.c. |   |   |   |
| Limit | 42.3451 | Pa |   |   |   |
| Bare 75 mm block, same model | 32.8683 | Pa |   |   |   |
| Check: Marlow 75 mm table x coat ratio from the cores | 39.7317 | Pa | Independent of the pressure model |   |   |
| Weight, metal and adhesion |   |   |   |   |   |
| Dry washcoat per block | 143.438 | g |   |   |   |
| Coated block | 1020.94 | g |   |   |   |
| 16 coated blocks | 16.335 | kg |   |   |   |
| Platinum per block | 0.6598 | g |   |   |   |
| Platinum in 16 blocks | 10.557 | g | Full 150 x 150 coated section, including the strip under the gasket |   |   |
| Platinum value, 16 blocks | 695.801 | \$ |   |   |   |
| Adhesion loss | 1.1111 | % | Interpolated between C-3-80 (1.0%) and C-3-100 (1.5%) |   |   |
| Formaldehyde converted to CO2, lowest run, fresh | 0.9632 |   | P-03 powder runs. CO2 was not measured on the cores. |   |   |
| Formaldehyde converted to CO2, lowest run, aged | 0.9569 |   |   |   |   |

**Sheet: Options**

| Other blocks, powders and loadings |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Each option is taken to the highest loading that adhesion, the pressure limit and the \$800 limit allow, then its removal is predicted. |   |   |   |   |   |   |   |   |   |   |   |
| A. Every stocked block with the chosen powder (P-03), end of interval, 30% RH |   |   |   |   |   |   |   |   |   |   |   |
| Block and depth | Pitch, mm | Wall, mm | Surface, m²/L | Max loading: adhesion, g/L | Max loading: pressure, g/L | Max loading: \$800, g/L | Highest usable loading, g/L | Removal | ΔP, Pa | Pt, \$ | Result |
| 100/17 x 50 mm | 2.54 | 0.43 | 1.31 | 106.692 | 409.889 | 146.594 | 106.692 | 0.5568 | 16.958 | 582.248 | NO, 55.7% at best |
| 100/17 x 75 mm | 2.54 | 0.43 | 1.31 | 106.692 | 306.251 | 97.7291 | 97.7291 | 0.6838 | 23.1852 | 800 | NO, 68.4% at best |
| 200/12 x 50 mm | 1.8 | 0.3 | 1.85 | 106.692 | 229.506 | 146.594 | 106.692 | 0.6772 | 30.0094 | 582.248 | NO, 67.7% at best |
| 200/12 x 75 mm | 1.8 | 0.3 | 1.85 | 106.692 | 97.9273 | 97.7291 | 97.7291 | 0.7991 | 42.3227 | 800 | OK, meets 75% |
| 300/8 x 50 mm | 1.47 | 0.2 | 2.35 | 106.692 | 162.544 | 146.594 | 106.692 | 0.7373 | 36.766 | 582.248 | NO, 73.7% at best |
| 300/8 x 75 mm | 1.47 | 0.2 | 2.35 | 106.692 | 7.9132 | 97.7291 | 7.9132 | 0.2102 | 42.3451 | 64.7763 | NO, 21.0% at best |
| Adhesion limit: 2.0% loss falls between 99 g/L (1.5%) and 119 g/L (2.8%). On 300/8, 101 g/L lost 1.6%, so the same limit is used; 100/17 was not coated and is generous to that block. |   |   |   |   |   |   |   |   |   |   |   |
| B. Every powder on the chosen block (200/12 x 75 mm), end of interval, 30% RH |   |   |   |   |   |   |   |   |   |   |   |
| Powder | Metal, wt% | Metal, \$/oz | Aged k vs P-03 | kv, 1/s | Max loading: \$800, g/L | Other limits, g/L | Highest usable loading, g/L | Removal | Lowest CO2 yield | Metal, \$ | Result |
| P-01  1.0% Pt/TiO2 | 1 | 2050 | 0.2448 | 136.354 | 48.8645 | 97.9273 | 48.8645 | 0.2867 | 0.8941 | 800 | NO: removal 29%, CO2 89% |
| P-02  1.0% Pt-1% Na/TiO2 | 1 | 2050 | 1.2413 | 691.403 | 48.8645 | 97.9273 | 48.8645 | 0.7148 | 0.9588 | 800 | NO: removal 71% |
| P-03  0.5% Pt-1% Na/TiO2 | 0.5 | 2050 | 1 | 557 | 97.7291 | 97.9273 | 97.7291 | 0.7991 | 0.9569 | 800 | OK |
| P-04  0.25% Pt-1% Na/TiO2 | 0.25 | 2050 | 0.3775 | 210.259 | 195.458 | 97.9273 | 97.9273 | 0.5755 | 0.9429 | 400.812 | NO: removal 58% |
| P-05  0.5% Pt-1% Na/TiO2, hot reduction | 0.5 | 2050 | 0.1674 | 93.2486 | 97.7291 | 97.9273 | 97.7291 | 0.3569 | 0.9206 | 800 | NO: removal 36% |
| P-06  0.5% Pt-1% Na/Al2O3 | 0.5 | 2050 | 0.3243 | 180.661 | 97.7291 | 97.9273 | 97.7291 | 0.5334 | 0.7687 | 800 | NO: removal 53%, CO2 77% |
| P-07  1.0% Pd-1% Na/TiO2 | 1 | 1480 | 0.3928 | 218.788 | 67.684 | 97.9273 | 67.684 | 0.489 | 0.9225 | 800 | NO: removal 49% |
| P-08  1.0% Au/CeO2 (dep.-precip.) | 1 | 4300 | 0.2926 | 162.957 | 23.2959 | 97.9273 | 23.2959 | 0.182 | 0.9121 | 800 | NO: removal 18% Stock gold is the chloride (2.11). |
| P-09  MnOx-CeO2 (no precious metal) | 0 | 0 | 0.0552 | 30.72 | none | 97.9273 | 97.9273 | 0.1476 | 0.8313 | 0 | NO: removal 15%, CO2 83% |
| kv for the other powders is the P-03 core value scaled by the powder rate ratio. Check: this gives P-02 within 3% of its own core fit. P-05 and P-06 are assumed to coat like P-03. |   |   |   |   |   |   |   |   |   |   |   |
| C. Loading window, P-03 on 200/12 x 75 mm |   |   |   |   |   |   |   |   |   |   |   |
| Washcoat, g/L | Coat, µm | Removal, 30% RH, aged | ΔP, Pa | Pt in 16, \$ | 16 blocks, kg | All limits met? |   |   |   |   |   |
| 65 | 30.5523 | 0.7266 | 38.8173 | 532.083 | 15.795 | NO |   |   |   |   |   |
| 70 | 32.9025 | 0.7418 | 39.3286 | 573.013 | 15.93 | NO |   |   |   |   |   |
| 75 | 35.2526 | 0.7551 | 39.8485 | 613.942 | 16.065 | OK |   |   |   |   |   |
| 80 | 37.6028 | 0.7669 | 40.3769 | 654.872 | 16.2 | OK |   |   |   |   |   |
| 85 | 39.953 | 0.7774 | 40.9141 | 695.801 | 16.335 | OK |   |   |   |   |   |
| 90 | 42.3032 | 0.7866 | 41.4603 | 736.731 | 16.47 | OK |   |   |   |   |   |
| 95 | 44.6533 | 0.7949 | 42.0157 | 777.66 | 16.605 | OK |   |   |   |   |   |
| 100 | 47.0035 | 0.8023 | 42.5803 | 818.59 | 16.74 | NO |   |   |   |   |   |
| 105 | 49.3537 | 0.809 | 43.1545 | 859.519 | 16.875 | NO |   |   |   |   |   |
| 110 | 51.7039 | 0.815 | 43.7384 | 900.448 | 17.01 | NO |   |   |   |   |   |
| The window runs from about 73 to 97 g/L. 85 g/L is its middle, and the only 5 g/L step that stays inside on both sides with the PC-14 tolerances applied (Tolerances tab). |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Tolerances**

| What the line tolerances do, and where the acceptance limits come from |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| A. Design with the line tolerances applied |   |   |   |   |   |   |
| Case | Loading, g/L | Pt, wt% | Removal, aged, 30% RH | ΔP, Pa | Pt in 16, \$ | Comment |
| Nominal | 85 | 0.5 | 0.7774 | 40.9141 | 695.801 |   |
| Loading low | 78.2 | 0.5 | 0.7629 | 40.1857 | 640.137 | All 16 blocks at the bottom of the block-to-block range |
| Loading and platinum both low | 78.2 | 0.475 | 0.7523 | 40.1857 | 608.13 | Rate taken as proportional to platinum |
| Loading high | 91.8 | 0.5 | 0.7897 | 41.6592 | 751.465 |   |
| Loading and platinum both high | 91.8 | 0.525 | 0.7984 | 41.6592 | 789.038 | Highest metal cost the line should make |
| Powder 10% slow (CO uptake tolerance), loading low | 78.2 | 0.5 | 0.7407 | 40.1857 | 640.137 | Can miss 75%. This is why every lot has a removal test on a cut core as well as a CO uptake limit. |
| B. Marlow block tolerances and pressure drop, at 85 g/L |   |   |   |   |   |   |
| Case | Pitch, mm | Wall, mm | Removal, aged, 30% RH | ΔP, Pa | Limit, Pa | Comment |
| Nominal block | 1.8 | 0.3 | 0.7774 | 40.9141 | 42.3451 |   |
| Wall 10% thick | 1.8 | 0.33 | 0.7764 | 44.7718 | 42.3451 | Over the limit. Check the block lot before coating (item 1 of the acceptance checks) |
| Wall 10% thin | 1.8 | 0.27 | 0.7783 | 37.4698 | 42.3451 |   |
| Cell density 3% high | 1.7736 | 0.3 | 0.7811 | 42.6093 | 42.3451 |   |
| Cell density 3% low | 1.8276 | 0.3 | 0.7735 | 39.2503 | 42.3451 |   |
| C. Acceptance limits |   |   |   |   |   |   |
| Loading, low | 78.2 | g/L | PC-14 block-to-block range |   |   |   |
| Loading, high | 91.8 | g/L |   |   |   |   |
| Washcoat per block, low | 131.963 | g |   |   |   |   |
| Washcoat per block, high | 154.912 | g |   |   |   |   |
| Platinum in powder, low | 0.475 | wt% | PC-14 |   |   |   |
| Platinum in powder, high | 0.525 | wt% |   |   |   |   |
| Sodium in powder, low | 0.9 | wt% | PC-14 |   |   |   |
| Sodium in powder, high | 1.1 | wt% |   |   |   |   |
| CO uptake of powder, low | 13.95 | µmol/g | P-03 value with the PC-14 repeat tolerance. This is the routine check on particle size and on over-reduction. |   |   |   |
| CO uptake of powder, high | 17.05 | µmol/g |   |   |   |   |
| Platinum per litre of block, high | 0.4496 | g/L | The \$800 limit spread over 27 L. Average of the two assayed blocks. |   |   |   |
| Platinum per litre of block, low | 0.3417 | g/L | Loading and platinum both low |   |   |   |
| Aged ks (30% RH) / fresh ks (50% RH), C-3-80 | 0.7964 |   | 30 L/min runs W22 and W05 |   |   |   |
| Aged ks (30% RH) / fresh ks (50% RH), C-3-100 | 0.7923 |   | W25 and W08 |   |   |   |
| Aged ks (30% RH) / fresh ks (50% RH), C-3-100H | 0.8067 |   | W28 and W17 |   |   |   |
| Lowest of the three | 0.7923 |   |   |   |   |   |
| Aged ks needed for 75% removal | 0.0169 | m/s | At the unit velocity and 75 mm depth |   |   |   |
| Fresh removal limit on a 75 mm core, 50% RH | 0.8017 |   | A fresh core at or above this is predicted to hold 75% at 30% RH at the end of the interval |   |   |   |
| Predicted fresh removal on that core | 0.8246 |   | So a normal lot clears the limit |   |   |   |
| Same limit if the rig only takes a 50 mm core, at 30 L/min | 0.6863 |   | Same wall rate, shorter core and test-rig flow |   |   |   |
| Bare core limit, 75 mm, at the unit velocity | 33.4095 | Pa | Coated limit divided by the coat effect at the top of the loading range. Marlow table gives 32.2 Pa. |   |   |   |
| Air that may bypass the blocks, nominal design | 0.0352 | of flow | Removal x (1 - bypass) = 75% |   |   |   |
| Air that may bypass the blocks, loading and Pt both low | 0.003 | of flow |   |   |   |   |

**Sheet: Core runs**

| Washcoated core tests: raw data (A to L) and reduction (M to Y) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: TCC-2601\_coupon\_tests.xlsx, all 33 runs. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Date | Core | Powder | Block | Washcoat, g/L | State | RH, % | Flow, L/min | HCHO in, ppb | HCHO out, ppb | ΔP, Pa | Face velocity, m/s | Coat, µm | Open channel, mm | Open area |
| W01 | 2026-01-12 | C-3-60 | P-03 | 200/12 | 60 | Fresh | 50 | 20 | 498 | 104 | 15.7 | 0.7368 | 28 | 1.444 | 0.6436 |
| W02 | 2026-01-12 | C-3-60 | P-03 | 200/12 | 60 | Fresh | 50 | 30 | 503 | 174 | 24.5 | 1.1052 | 28 | 1.444 | 0.6436 |
| W03 | 2026-01-12 | C-3-60 | P-03 | 200/12 | 60 | Fresh | 50 | 45 | 495 | 248 | 38.1 | 1.6579 | 28 | 1.444 | 0.6436 |
| W04 | 2026-01-12 | C-3-80 | P-03 | 200/12 | 81 | Fresh | 50 | 20 | 497 | 81 | 17.1 | 0.7368 | 38 | 1.424 | 0.6259 |
| W05 | 2026-01-12 | C-3-80 | P-03 | 200/12 | 81 | Fresh | 50 | 30 | 496 | 147 | 26 | 1.1052 | 38 | 1.424 | 0.6259 |
| W06 | 2026-01-12 | C-3-80 | P-03 | 200/12 | 81 | Fresh | 50 | 45 | 501 | 217 | 41.5 | 1.6579 | 38 | 1.424 | 0.6259 |
| W07 | 2026-01-13 | C-3-100 | P-03 | 200/12 | 99 | Fresh | 50 | 20 | 488 | 69 | 17.6 | 0.7368 | 46 | 1.408 | 0.6119 |
| W08 | 2026-01-13 | C-3-100 | P-03 | 200/12 | 99 | Fresh | 50 | 30 | 501 | 132 | 27 | 1.1052 | 46 | 1.408 | 0.6119 |
| W09 | 2026-01-13 | C-3-100 | P-03 | 200/12 | 99 | Fresh | 50 | 45 | 505 | 204 | 43.4 | 1.6579 | 46 | 1.408 | 0.6119 |
| W10 | 2026-01-13 | C-3-120 | P-03 | 200/12 | 119 | Fresh | 50 | 20 | 502 | 63 | 18.9 | 0.7368 | 56 | 1.388 | 0.5946 |
| W11 | 2026-01-13 | C-3-120 | P-03 | 200/12 | 119 | Fresh | 50 | 30 | 508 | 123 | 29.2 | 1.1052 | 56 | 1.388 | 0.5946 |
| W12 | 2026-01-13 | C-3-120 | P-03 | 200/12 | 119 | Fresh | 50 | 45 | 498 | 189 | 45.5 | 1.6579 | 56 | 1.388 | 0.5946 |
| W13 | 2026-01-14 | C-3-150 | P-03 | 200/12 | 151 | Fresh | 50 | 20 | 496 | 54 | 23.1 | 0.7368 | 72 | 1.356 | 0.5675 |
| W14 | 2026-01-14 | C-3-150 | P-03 | 200/12 | 151 | Fresh | 50 | 30 | 495 | 110 | 35.6 | 1.1052 | 72 | 1.356 | 0.5675 |
| W15 | 2026-01-14 | C-3-150 | P-03 | 200/12 | 151 | Fresh | 50 | 45 | 498 | 179 | 55 | 1.6579 | 72 | 1.356 | 0.5675 |
| W16 | 2026-01-14 | C-3-100H | P-03 | 300/8 | 101 | Fresh | 50 | 20 | 511 | 46 | 22.2 | 0.7368 | 38 | 1.194 | 0.6597 |
| W17 | 2026-01-14 | C-3-100H | P-03 | 300/8 | 101 | Fresh | 50 | 30 | 505 | 102 | 34.9 | 1.1052 | 38 | 1.194 | 0.6597 |
| W18 | 2026-01-14 | C-3-100H | P-03 | 300/8 | 101 | Fresh | 50 | 45 | 499 | 167 | 52.5 | 1.6579 | 38 | 1.194 | 0.6597 |
| W19 | 2026-01-15 | C-2-80 | P-02 | 200/12 | 79 | Fresh | 50 | 20 | 494 | 60 | 16.7 | 0.7368 | 38 | 1.424 | 0.6259 |
| W20 | 2026-01-15 | C-2-80 | P-02 | 200/12 | 79 | Fresh | 50 | 30 | 507 | 119 | 26.2 | 1.1052 | 38 | 1.424 | 0.6259 |
| W21 | 2026-01-15 | C-2-80 | P-02 | 200/12 | 79 | Fresh | 50 | 45 | 499 | 186 | 42 | 1.6579 | 38 | 1.424 | 0.6259 |
| W22 | 2026-02-05 | C-3-80 | P-03 | 200/12 | 81 | Aged | 30 | 30 | 496 | 174 | 25.9 | 1.1052 | 38 | 1.424 | 0.6259 |
| W23 | 2026-02-05 | C-3-80 | P-03 | 200/12 | 81 | Aged | 50 | 30 | 487 | 157 | 25.9 | 1.1052 | 38 | 1.424 | 0.6259 |
| W24 | 2026-02-05 | C-3-80 | P-03 | 200/12 | 81 | Aged | 75 | 30 | 496 | 161 | 25.5 | 1.1052 | 38 | 1.424 | 0.6259 |
| W25 | 2026-02-05 | C-3-100 | P-03 | 200/12 | 99 | Aged | 30 | 30 | 491 | 155 | 27 | 1.1052 | 46 | 1.408 | 0.6119 |
| W26 | 2026-02-06 | C-3-100 | P-03 | 200/12 | 99 | Aged | 50 | 30 | 507 | 147 | 27.4 | 1.1052 | 46 | 1.408 | 0.6119 |
| W27 | 2026-02-06 | C-3-100 | P-03 | 200/12 | 99 | Aged | 75 | 30 | 505 | 148 | 26.8 | 1.1052 | 46 | 1.408 | 0.6119 |
| W28 | 2026-02-06 | C-3-100H | P-03 | 300/8 | 101 | Aged | 30 | 30 | 505 | 127 | 33.7 | 1.1052 | 38 | 1.194 | 0.6597 |
| W29 | 2026-02-06 | C-3-100H | P-03 | 300/8 | 101 | Aged | 50 | 30 | 498 | 113 | 33.6 | 1.1052 | 38 | 1.194 | 0.6597 |
| W30 | 2026-02-09 | C-3-100H | P-03 | 300/8 | 101 | Aged | 75 | 30 | 496 | 113 | 34.2 | 1.1052 | 38 | 1.194 | 0.6597 |
| W31 | 2026-02-09 | C-2-80 | P-02 | 200/12 | 79 | Aged | 30 | 30 | 498 | 155 | 26.9 | 1.1052 | 38 | 1.424 | 0.6259 |
| W32 | 2026-02-09 | C-2-80 | P-02 | 200/12 | 79 | Aged | 50 | 30 | 496 | 142 | 25.8 | 1.1052 | 38 | 1.424 | 0.6259 |
| W33 | 2026-02-09 | C-2-80 | P-02 | 200/12 | 79 | Aged | 75 | 30 | 504 | 147 | 25.7 | 1.1052 | 38 | 1.424 | 0.6259 |
| Core | Block | Washcoat, g/L | Coat, µm | Adhesion loss, % | Dips | Density, g/cm³ | Remarks |   |   |   |   |   |   |   |   |
| C-3-60 | 200/12 | 60 | 28 | 0.8 | 2 | 1.1583 |   |   |   |   |   |   |   |   |   |
| C-3-80 | 200/12 | 81 | 38 | 1 | 2 | 1.1522 |   |   |   |   |   |   |   |   |   |
| C-3-100 | 200/12 | 99 | 46 | 1.5 | 2 | 1.1633 |   |   |   |   |   |   |   |   |   |
| C-3-120 | 200/12 | 119 | 56 | 2.8 | 3 | 1.1486 | Some mud-cracking at corners |   |   |   |   |   |   |   |   |
| C-3-150 | 200/12 | 151 | 72 | 6.9 | 3 | 1.1336 | Cracked; 7 of 140 cells blocked |   |   |   |   |   |   |   |   |
| C-3-100H | 300/8 | 101 | 38 | 1.6 | 2 | 1.131 |   |   |   |   |   |   |   |   |   |
| C-2-80 | 200/12 | 79 | 38 | 1.1 | 2 | 1.1238 |   |   |   |   |   |   |   |   |   |
| How the numbers are built |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Face velocity = flow / open core face. Per-litre surface is the bare Marlow value, so K and ks are per m² of bare wall. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| NTU = -ln(out/in) = K x surface x length / face velocity. 1/K = 1/km + 1/ks. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| km = Sh x D / channel width, with Sh = 2.976 (1 + 0.095 Gz)^0.45 for a square channel with a developing concentration layer. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ks = sqrt(kv De) tanh(coat thickness x sqrt(kv/De)): first-order reaction with diffusion in the coat. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Check on the method: ks comes out the same at 20, 30 and 45 L/min, and the same on 200/12 and 300/8 at equal coat thickness (38 µm). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Powders**

| Powder screening, reduced |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Rate constant k = -ln(out/in) x flow / catalyst mass, first order. Averages of duplicate runs from the Powder runs tab. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Powder | Description | Metal, wt% | Na, wt% | CO uptake, µmol/g | k fresh 30% RH | k fresh 50% RH | k fresh 75% RH | k aged 30% RH | k aged 50% RH | k aged 75% RH | CO2 yield, lowest fresh | CO2 yield, lowest aged | Mean size fresh, nm | Mean size aged, nm | Dispersion, CO/metal |
| P-00 | TiO2, as received, calcined 400 °C |   |   |   | 0.0037 | 0.0035 | 0.0027 | not run | not run | not run | n/a | n/a | n/a | n/a | n/a |
| P-01 | 1.0% Pt/TiO2 | 0.98 | 0.01 | 20.6 | 0.2149 | 0.274 | 0.2553 | 0.1276 | 0.164 | 0.1571 | 0.8955 | 0.8941 | 2.506 | 3.216 | 0.4101 |
| P-02 | 1.0% Pt-1% Na/TiO2 | 1.01 | 0.97 | 25.3 | 0.8509 | 0.9846 | 0.9478 | 0.6468 | 0.739 | 0.721 | 0.9592 | 0.9588 | 2.098 | 2.77 | 0.4887 |
| P-03 | 0.5% Pt-1% Na/TiO2 | 0.49 | 1.02 | 15.5 | 0.5999 | 0.6908 | 0.6681 | 0.5211 | 0.6044 | 0.582 | 0.9632 | 0.9569 | 1.6 | 1.848 | 0.6171 |
| P-04 | 0.25% Pt-1% Na/TiO2 | 0.25 | 0.99 | 8.8 | 0.2561 | 0.2992 | 0.2936 | 0.1967 | 0.2246 | 0.2179 | 0.9536 | 0.9429 | 1.386 | 1.802 | 0.6867 |
| P-05 | 0.5% Pt-1% Na/TiO2, hot reduction | 0.5 | 1 | 2.7 | 0.1095 | 0.1186 | 0.1122 | 0.0872 | 0.1033 | 0.0991 | 0.9206 | 0.9273 | 1.806 | 1.99 | 0.1053 |
| P-06 | 0.5% Pt-1% Na/Al2O3 | 0.51 | 1.03 | 16.1 | 0.2564 | 0.3324 | 0.2974 | 0.169 | 0.2101 | 0.1863 | 0.7687 | 0.7719 | 1.704 | 2.098 | 0.6158 |
| P-07 | 1.0% Pd-1% Na/TiO2 | 0.99 | 0.98 | 33.3 | 0.3434 | 0.4118 | 0.3856 | 0.2047 | 0.2484 | 0.2263 | 0.9282 | 0.9225 | 2.828 | 3.912 | 0.358 |
| P-08 | 1.0% Au/CeO2 (dep.-precip.) | 0.93 | 0.04 |   | 0.3413 | 0.3756 | 0.3667 | 0.1524 | 0.1674 | 0.1595 | 0.9146 | 0.9121 | 2.982 | 4.728 | n/a |
| P-09 | MnOx-CeO2 (no precious metal) | 0 | 0.06 |   | 0.0929 | 0.0946 | 0.0449 | 0.0287 | 0.0296 | 0.0146 | 0.8403 | 0.8313 | n/a | n/a | n/a |
| k in m³ of air per kg catalyst per second. Dispersion assumes one CO per surface metal atom. TiO2 calcined without metal (P-00) has a k too small for its CO2 yield to mean anything. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Powder runs**

| Powder screening runs: raw data (A to J) and reduction (K to L) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: TCC-2601\_powder\_screening.xlsx, all 114 runs. |   |   |   |   |   |   |   |   |   |   |   |
| Run | Date | Powder | State | RH, % | Catalyst, mg | Flow, L/min | HCHO in, ppb | HCHO out, ppb | CO2 formed, ppb | k, m³/(kg·s) | CO2 / HCHO removed |
| R101 | 2025-12-08 | P-00 | Fresh | 30 | 199.4 | 2 | 505 | 493 | 7 | 0.004 | 0.5833 |
| R102 | 2025-12-08 | P-00 | Fresh | 50 | 200 | 2 | 514 | 504 | 6 | 0.0033 | 0.6 |
| R103 | 2025-12-08 | P-00 | Fresh | 75 | 199.4 | 2 | 500 | 493 | 4 | 0.0024 | 0.5714 |
| R104 | 2025-12-08 | P-00 | Fresh | 30 | 200.4 | 2 | 512 | 502 | 6 | 0.0033 | 0.6 |
| R105 | 2025-12-08 | P-00 | Fresh | 50 | 199.7 | 2 | 497 | 486 | 7 | 0.0037 | 0.6364 |
| R106 | 2025-12-08 | P-00 | Fresh | 75 | 199 | 2 | 506 | 497 | 5 | 0.003 | 0.5556 |
| R107 | 2025-12-08 | P-01 | Fresh | 30 | 40.2 | 2 | 498 | 386 | 101 | 0.2112 | 0.9018 |
| R108 | 2025-12-08 | P-01 | Fresh | 50 | 39.4 | 2 | 500 | 363 | 125 | 0.2709 | 0.9124 |
| R109 | 2025-12-08 | P-01 | Fresh | 75 | 40.7 | 2 | 504 | 370 | 122 | 0.2531 | 0.9104 |
| R110 | 2025-12-08 | P-01 | Fresh | 30 | 40.1 | 2 | 506 | 389 | 106 | 0.2186 | 0.906 |
| R111 | 2025-12-08 | P-01 | Fresh | 50 | 40.2 | 2 | 500 | 358 | 128 | 0.277 | 0.9014 |
| R112 | 2025-12-08 | P-01 | Fresh | 75 | 40.2 | 2 | 502 | 368 | 120 | 0.2575 | 0.8955 |
| R113 | 2025-12-09 | P-02 | Fresh | 30 | 40.3 | 2 | 498 | 179 | 311 | 0.8463 | 0.9749 |
| R114 | 2025-12-09 | P-02 | Fresh | 50 | 40.4 | 2 | 500 | 151 | 340 | 0.9879 | 0.9742 |
| R115 | 2025-12-09 | P-02 | Fresh | 75 | 40 | 2 | 502 | 159 | 329 | 0.9581 | 0.9592 |
| R116 | 2025-12-09 | P-02 | Fresh | 30 | 40 | 2 | 508 | 182 | 317 | 0.8554 | 0.9724 |
| R117 | 2025-12-09 | P-02 | Fresh | 50 | 39.8 | 2 | 497 | 154 | 331 | 0.9813 | 0.965 |
| R118 | 2025-12-09 | P-02 | Fresh | 75 | 40.9 | 2 | 496 | 157 | 333 | 0.9375 | 0.9823 |
| R119 | 2025-12-09 | P-03 | Fresh | 30 | 40.2 | 2 | 506 | 245 | 256 | 0.6014 | 0.9808 |
| R120 | 2025-12-09 | P-03 | Fresh | 50 | 39.6 | 2 | 508 | 223 | 277 | 0.693 | 0.9719 |
| R121 | 2025-12-09 | P-03 | Fresh | 75 | 39.1 | 2 | 499 | 227 | 262 | 0.6715 | 0.9632 |
| R122 | 2025-12-09 | P-03 | Fresh | 30 | 39.4 | 2 | 499 | 246 | 249 | 0.5984 | 0.9842 |
| R123 | 2025-12-09 | P-03 | Fresh | 50 | 39.8 | 2 | 496 | 218 | 270 | 0.6885 | 0.9712 |
| R124 | 2025-12-09 | P-03 | Fresh | 75 | 39.7 | 2 | 501 | 227 | 264 | 0.6647 | 0.9635 |
| R125 | 2025-12-10 | P-04 | Fresh | 30 | 40.4 | 2 | 499 | 366 | 129 | 0.2558 | 0.9699 |
| R126 | 2025-12-10 | P-04 | Fresh | 50 | 39.6 | 2 | 498 | 347 | 145 | 0.3041 | 0.9603 |
| R127 | 2025-12-10 | P-04 | Fresh | 75 | 40.4 | 2 | 504 | 353 | 144 | 0.2938 | 0.9536 |
| R128 | 2025-12-10 | P-04 | Fresh | 30 | 39.7 | 2 | 494 | 364 | 125 | 0.2564 | 0.9615 |
| R129 | 2025-12-10 | P-04 | Fresh | 50 | 40.5 | 2 | 499 | 349 | 145 | 0.2943 | 0.9667 |
| R130 | 2025-12-10 | P-04 | Fresh | 75 | 39.5 | 2 | 487 | 344 | 138 | 0.2934 | 0.965 |
| R131 | 2025-12-10 | P-05 | Fresh | 30 | 39.9 | 2 | 494 | 434 | 57 | 0.1082 | 0.95 |
| R132 | 2025-12-10 | P-05 | Fresh | 50 | 39.5 | 2 | 504 | 441 | 58 | 0.1127 | 0.9206 |
| R133 | 2025-12-10 | P-05 | Fresh | 75 | 40.3 | 2 | 497 | 438 | 55 | 0.1045 | 0.9322 |
| R134 | 2025-12-10 | P-05 | Fresh | 30 | 40.3 | 2 | 502 | 439 | 58 | 0.1109 | 0.9206 |
| R135 | 2025-12-10 | P-05 | Fresh | 50 | 39.5 | 2 | 503 | 434 | 64 | 0.1245 | 0.9275 |
| R136 | 2025-12-10 | P-05 | Fresh | 75 | 39.6 | 2 | 497 | 431 | 61 | 0.1199 | 0.9242 |
| R137 | 2025-12-11 | P-06 | Fresh | 30 | 39.5 | 2 | 503 | 372 | 102 | 0.2546 | 0.7786 |
| R138 | 2025-12-11 | P-06 | Fresh | 50 | 40.3 | 2 | 498 | 333 | 129 | 0.3329 | 0.7818 |
| R139 | 2025-12-11 | P-06 | Fresh | 75 | 39.6 | 2 | 496 | 349 | 114 | 0.2959 | 0.7755 |
| R140 | 2025-12-11 | P-06 | Fresh | 30 | 40 | 2 | 503 | 369 | 103 | 0.2582 | 0.7687 |
| R141 | 2025-12-11 | P-06 | Fresh | 50 | 39.3 | 2 | 494 | 334 | 123 | 0.332 | 0.7688 |
| R142 | 2025-12-11 | P-06 | Fresh | 75 | 40.4 | 2 | 500 | 348 | 118 | 0.299 | 0.7763 |
| R143 | 2025-12-11 | P-07 | Fresh | 30 | 39.5 | 2 | 509 | 340 | 158 | 0.3405 | 0.9349 |
| R144 | 2025-12-11 | P-07 | Fresh | 50 | 39.6 | 2 | 506 | 311 | 181 | 0.4097 | 0.9282 |
| R145 | 2025-12-11 | P-07 | Fresh | 75 | 40.6 | 2 | 500 | 314 | 175 | 0.382 | 0.9409 |
| R146 | 2025-12-11 | P-07 | Fresh | 30 | 39.7 | 2 | 509 | 337 | 160 | 0.3462 | 0.9302 |
| R147 | 2025-12-11 | P-07 | Fresh | 50 | 40.5 | 2 | 501 | 303 | 184 | 0.4139 | 0.9293 |
| R148 | 2025-12-11 | P-07 | Fresh | 75 | 39.9 | 2 | 502 | 315 | 175 | 0.3893 | 0.9358 |
| R149 | 2025-12-12 | P-08 | Fresh | 30 | 39.7 | 2 | 495 | 328 | 155 | 0.3455 | 0.9281 |
| R150 | 2025-12-12 | P-08 | Fresh | 50 | 40.3 | 2 | 498 | 314 | 172 | 0.3815 | 0.9348 |
| R151 | 2025-12-12 | P-08 | Fresh | 75 | 39.8 | 2 | 495 | 320 | 161 | 0.3654 | 0.92 |
| R152 | 2025-12-12 | P-08 | Fresh | 30 | 39.7 | 2 | 496 | 332 | 150 | 0.3371 | 0.9146 |
| R153 | 2025-12-12 | P-08 | Fresh | 50 | 39 | 2 | 504 | 327 | 162 | 0.3698 | 0.9153 |
| R154 | 2025-12-12 | P-08 | Fresh | 75 | 40.1 | 2 | 506 | 325 | 169 | 0.368 | 0.9337 |
| R155 | 2025-12-12 | P-09 | Fresh | 30 | 201 | 2 | 512 | 290 | 190 | 0.0943 | 0.8559 |
| R156 | 2025-12-12 | P-09 | Fresh | 50 | 201.2 | 2 | 505 | 283 | 188 | 0.0959 | 0.8468 |
| R157 | 2025-12-12 | P-09 | Fresh | 75 | 200.1 | 2 | 504 | 385 | 101 | 0.0449 | 0.8487 |

… (57 more rows in the original file)

**Sheet: TEM**

| Metal particle counts (HAADF-STEM, 200 particles per sample) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: TCC-2601\_powder\_screening.xlsx, TEM tab. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Bin centre, nm | P-01 fresh | P-01 aged | P-02 fresh | P-02 aged | P-03 fresh | P-03 aged | P-04 fresh | P-04 aged | P-05 fresh | P-05 aged | P-06 fresh | P-06 aged | P-07 fresh | P-07 aged | P-08 fresh |
| 0.6 | 0 | 0 | 0 | 0 | 1 | 0 | 6 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 | 0 | 29 | 10 | 64 | 19 | 8 | 2 | 15 | 3 | 0 | 0 | 0 |
| 1.4 | 10 | 1 | 32 | 3 | 82 | 51 | 79 | 58 | 59 | 36 | 72 | 26 | 2 | 0 | 3 |
| 1.8 | 33 | 5 | 60 | 17 | 55 | 77 | 36 | 61 | 73 | 71 | 71 | 64 | 17 | 1 | 15 |
| 2.2 | 51 | 22 | 57 | 39 | 24 | 39 | 12 | 35 | 45 | 58 | 32 | 60 | 41 | 7 | 31 |
| 2.6 | 45 | 41 | 33 | 56 | 8 | 16 | 3 | 18 | 12 | 25 | 8 | 29 | 50 | 17 | 43 |
| 3 | 39 | 40 | 10 | 37 | 1 | 5 | 0 | 5 | 3 | 6 | 2 | 12 | 34 | 23 | 34 |
| 3.4 | 12 | 35 | 5 | 29 | 0 | 1 | 0 | 2 | 0 | 1 | 0 | 4 | 31 | 36 | 35 |
| 3.8 | 5 | 24 | 2 | 9 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 12 | 32 | 18 |
| 4.2 | 4 | 15 | 0 | 7 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 6 | 27 | 11 |
| 4.6 | 0 | 6 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 26 | 5 |
| 5 | 1 | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 9 | 3 |
| 5.4 | 0 | 2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 1 |
| 5.8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 6 | 0 |
| 6.2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| 6.6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 |
| 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 7.4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| 7.8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| 8.2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 8.6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 9.4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Particles counted | 200 | 200 | 200 | 200 | 200 | 200 | 200 | 200 | 200 | 200 | 200 | 200 | 200 | 200 | 200 |
| Number mean, nm | 2.506 | 3.216 | 2.098 | 2.77 | 1.6 | 1.848 | 1.386 | 1.802 | 1.806 | 1.99 | 1.704 | 2.098 | 2.828 | 3.912 | 2.982 |
| Surface mean, nm | 2.827 | 3.6379 | 2.3581 | 3.09 | 1.823 | 2.0962 | 1.6167 | 2.1354 | 1.992 | 2.1963 | 1.8952 | 2.3621 | 3.2091 | 4.4547 | 3.4249 |
| Std deviation, nm | 0.6302 | 0.8167 | 0.5182 | 0.6607 | 0.4225 | 0.472 | 0.3998 | 0.5402 | 0.4118 | 0.45 | 0.4035 | 0.5198 | 0.7224 | 1.0178 | 0.8073 |

… (more columns in the original file)

## TR800\_catalyst\_design\_specification.docx

[Open the file](output/TR800_catalyst_design_specification.docx) · Word document, 151 KB

Formaldehyde catalyst stage, frame TR800-311. Written against TR800-CS-02 Rev B. Issue 1, 20 February 2026.  
Supplier: Town Creek Catalyst LLC, Tupelo, Mississippi. Job TCC-2601. For: Trace Ridge Air Systems.

#### 1. The design

| **Catalyst**               | 0.5 wt% platinum and 1.0 wt% sodium on titania (fumed, 80/20 anatase/rutile). Screening powder P-03. Loadings are on total dry catalyst. |
|----------------------------|------------------------------------------------------------------------------------------------------------------------------------------|
| **Platinum particle size** | 1.6 nm number mean, fresh (standard deviation 0.4 nm); 1.8 nm after the 500 h soak. Reduced at 300 °C, never higher.                     |
| **Washcoat**               | 85 g dry washcoat per litre of block, in two dips; 92% catalyst and 8% titania binder. About 40 µm thick on the walls. 143 g per block.  |
| **Block**                  | Marlow SQ-150 cordierite, 200 cells/in², 12 mil wall, 150 x 150 x 75 mm. 16 per unit, one layer, coated over the full section.           |
| **Platinum**               | 0.66 g per block; 10.56 g in 16 blocks.                                                                                                  |

This design meets every line of section 2, with line tolerances on loading and platinum included. The tightest lines are removal at 30% humidity and pressure drop. Two points need attention before the blocks are coated or the frame is finished: **the frame depth of 75 mm leaves no room for the block tolerance** (section 4), and **block walls at the thick end of Marlow's tolerance would push the pressure drop over the limit**, so the block lot is checked first (section 5, check 1).

#### 2. Performance against TR800-CS-02, section 2

| **Line** | **Requirement**                                      | **Predicted**                                                                                      | **Line tolerances applied**                              | **Meets** |
|----------|------------------------------------------------------|----------------------------------------------------------------------------------------------------|----------------------------------------------------------|-----------|
| 2.1, 2.2 | 800 cfm at 25 °C, 1 atm; 0.5 ppm formaldehyde        | Design basis. 1.17 m/s through 16 clear openings of 142 x 142 mm                                   |                                                          | Basis     |
| 2.3      | Removal 75% or better, 30 to 75% RH, end of interval | **77.7% at 30% RH**, 80.1% at 50%, 79.9% at 75%. Fresh, 50% RH: 82.5%                              | 75.2% at 30% RH (loading 8% low, platinum 5% low)        | Yes       |
| 2.4      | 4,000 h, by the agreed 500 h soak                    | All end-of-interval figures come from soaked cores and powders                                     |                                                          | Yes       |
| 2.5      | 90% or more of removed formaldehyde to CO2           | 96% fresh, 96% aged (lowest single powder runs)                                                    |                                                          | Yes       |
| 2.6      | 0.17 in. w.c. (42.3 Pa) or less                      | **0.164 in. w.c. (40.9 Pa)**                                                                       | 0.167 in. w.c. (41.7 Pa), loading 8% high, nominal block | Yes       |
| 2.7      | 16 blocks, 150 x 150 mm, one layer, 50 or 75 mm deep | 16 blocks, 75 mm deep                                                                              | Depth ±0.8 mm; see section 4                             | Yes       |
| 2.8      | 20 kg or less                                        | 16.3 kg (1.02 kg per block)                                                                        | 17.9 kg (blocks 10% heavy, loading 8% high)              | Yes       |
| 2.9      | \$800 or less at \$2,050/oz                          | **\$696** (10.56 g platinum)                                                                       | \$789 (loading 8% high, platinum 5% high)                | Yes       |
| 2.10     | Adhesion loss 2.0% or less                           | 1.1%                                                                                               | 1.3% (loading 8% high)                                   | Yes       |
| 2.11     | No ozone; no chloride-bearing metal salts            | No lamp, heater or high voltage in the stage. Made from platinum ammine nitrate and sodium nitrate |                                                          | Yes       |

##### How the predictions were made

Helen Le's core tests were reduced to two steps in series: formaldehyde crossing the channel to the wall, then reacting in the coat. The same constants reproduce all 33 core runs, at three flows, two cell densities and five loadings, to 1.2% (RMS) in wall rate. As a check without the model, scaling the two nearest aged cores (81 and 99 g/L) by depth and velocity gives 78.0% at 85 g/L, against 77.7%. Pressure drop uses Marlow's table and the coated-core readings; a second route gives 39.7 Pa, against 40.9 Pa.

##### What has not been measured

- **75 mm depth.** All cores were 50 mm long. Removal and pressure drop at 75 mm are calculated.

- **CO2 on coated cores.** The CO2 figures come from powder runs.

- **The pilot block boxes.** The tested 200/12 cores came from other Marlow stock. Box to box, wall thickness may vary by 10%.

- **Activity of the pilot powder.** If a batch came out 10% slow and the loading 8% low together, removal would be about 74%.

Checks 1 and 12 to 14 in section 5 test all four on the pilot lot before any block ships.

#### 3. Why this design

##### Catalyst and particle size

Each powder was taken to the highest loading that the \$800, pressure and adhesion limits allow on the chosen block. Only P-03 reaches 75% removal.

**Table 3.1. Powders on the 200/12 x 75 mm block, end of interval, 30% RH**

| **Powder**                      | **Metal size, nm, fresh / aged** | **Aged rate, P-03 = 1** | **Lowest CO2 yield** | **Best removal in limits** | **Reading**                                                   |
|---------------------------------|----------------------------------|-------------------------|----------------------|----------------------------|---------------------------------------------------------------|
| P-01 1% Pt/TiO2                 | 2.5 / 3.2                        | 0.24                    | 89%                  | 29%                        | No sodium: a third of the P-02 rate when fresh                |
| P-02 1% Pt-1% Na/TiO2           | 2.1 / 2.8                        | 1.24                    | 96%                  | 71%                        | Faster, but costs twice the platinum for 24% more aged rate   |
| P-03 0.5% Pt-1% Na/TiO2         | 1.6 / 1.8                        | 1.00                    | 96%                  | 80%                        | **Chosen.** Best aged rate per metal dollar                   |
| P-04 0.25% Pt-1% Na/TiO2        | 1.4 / 1.8                        | 0.38                    | 94%                  | 58%                        | Smallest particles, but less active per surface atom          |
| P-05 0.5% Pt-1% Na/TiO2, 500 °C | 1.8 / 2.0                        | 0.17                    | 92%                  | 36%                        | P-03 reduced at 500 °C: titania film covers the platinum      |
| P-06 0.5% Pt-1% Na/Al2O3        | 1.7 / 2.1                        | 0.32                    | 77%                  | 53%                        | Alumina support: formaldehyde only part converted             |
| P-07 1% Pd-1% Na/TiO2           | 2.8 / 3.9                        | 0.39                    | 92%                  | 49%                        | Under 40% of the P-03 rate at twice the metal                 |
| P-08 1% Au/CeO2                 | 3.0 / 4.7                        | 0.29                    | 91%                  | 18%                        | Over half its rate lost on the soak; stock gold is a chloride |
| P-09 MnOx-CeO2                  | \-                               | 0.06                    | 83%                  | 15%                        | Poor at 75% RH; fails on CO2 and after the soak               |

Smaller is not better here. At 1.4 nm (P-04) the rate per surface platinum atom is a quarter lower than at 1.6 nm, and those particles grow to 1.8 nm on the soak anyway. Larger particles (P-02, 2.1 nm) waste metal. Size alone is not enough to accept a lot: P-05 looks much the same as P-03 under the microscope (1.8 nm), yet it lost 83% of its CO uptake and 83% of its rate. So CO uptake is checked on every powder load.

##### Block

**Table 3.2. All stocked blocks with P-03, each at its highest usable loading**

| **Block**      | **Highest loading, g/L** | **Removal, aged, 30% RH** | **Pressure drop, Pa** | **Platinum, 16 blocks** | **What stops it**                                      |
|----------------|--------------------------|---------------------------|-----------------------|-------------------------|--------------------------------------------------------|
| 100/17 x 50 mm | 107                      | 56%                       | 17.0                  | \$582                   | Adhesion limits loading; too little surface            |
| 100/17 x 75 mm | 98                       | 68%                       | 23.2                  | \$800                   | \$800 limits loading; too little surface               |
| 200/12 x 50 mm | 107                      | 68%                       | 30.0                  | \$582                   | Adhesion limits loading; too shallow                   |
| 200/12 x 75 mm | 98                       | 80%                       | 42.3                  | \$800                   | **Chosen block**                                       |
| 300/8 x 50 mm  | 107                      | 74%                       | 36.8                  | \$582                   | 75% would take about 115 g/L; adhesion fails above 107 |
| 300/8 x 75 mm  | 8                        | 21%                       | 42.3                  | \$65                    | Bare block alone takes about 41 Pa: no room for a coat |

##### Washcoat loading

On this block the usable window is 73 to 97 g/L: below it removal falls short, above it the platinum passes \$800 and the pressure drop passes 42.3 Pa. 85 g/L is the middle. It is the only 5 g/L step that stays inside every limit with loading 8% and platinum 5% off in either direction. It also stays in two dips, where adhesion was good; the three-dip cores cracked.

(picture)

**Figure 1.** 200/12 x 75 mm block with P-03. Band: line tolerance on loading, 78 to 92 g/L.

#### 4. For the frame (TR800-311)

- **Depth: please open the block space to 76 mm clear.** The drawing says 75 max. Marlow's depth tolerance is ±0.8 mm, and the coat can add about 0.1 mm, so a good block can measure 75.9 mm. Let the gasket take up the slack. If the frame cannot change, tell us and we will pick blocks of 75.0 mm or less, but that depends on what the boxes hold.

- **No 25 mm spacer.** That was for 50 mm blocks.

- **Section:** blocks are 149 to 151 mm. Keep the 142 x 142 mm clear opening; a smaller one raises both velocity and pressure drop.

- **Seal:** air that slips past a block is untreated. Each 1% of bypass costs about 0.8 point of removal. The nominal design can spare 3.5%; a lot at the low end of tolerance can spare only 0.3%. Please use a continuous gasket on every block.

- **Load:** 1.02 kg per coated block, 16.3 kg for 16. Allow 18 kg.

- **Blower:** allow 41 Pa (0.16 in. w.c.) for the stage at 800 cfm. Frame losses outside the blocks are not included.

- **Orientation:** either face can be upstream.

#### 5. Acceptance checks for each coated lot

| **No.** | **Check**                                                          | **Sample**                                    | **Limit**                                                                      | **Limit from**                 |
|---------|--------------------------------------------------------------------|-----------------------------------------------|--------------------------------------------------------------------------------|--------------------------------|
| 1       | Bare block pressure drop, at 31.8 L/min on a 24 mm core (1.17 m/s) | One 75 mm core per Marlow box, before coating | 33.4 Pa or less                                                                | Line 2.6, less the coat effect |
| 2       | Metal salts                                                        | Lot record                                    | Platinum ammine nitrate and sodium nitrate only                                | Line 2.11                      |
| 3       | Platinum in powder (ICP)                                           | Every powder load                             | 0.475 to 0.525 wt%                                                             | PC-14, ±5%                     |
| 4       | Sodium in powder (ICP)                                             | Every powder load                             | 0.90 to 1.10 wt%                                                               | PC-14, ±10%                    |
| 5       | CO uptake (35 °C, after 200 °C re-reduction)                       | Every powder load                             | 14.0 to 17.1 µmol/g                                                            | P-03, ±10% (PC-14)             |
| 6       | Platinum size (STEM, 200 particles)                                | First lot, and after any process change       | Mean 1.4 to 1.8 nm                                                             | P-03; proposed                 |
| 7       | Washcoat loading, by weight                                        | Every block                                   | 78.2 to 91.8 g/L (132 to 155 g per block)                                      | PC-14, ±8%                     |
| 8       | Blocked channels, by eye against light                             | Every block                                   | 1% or less (69 of about 6,900)                                                 | Proposed                       |
| 9       | Block depth and section                                            | Every block                                   | Depth 75.9 mm or less; 75.0 if the frame stays as drawn. Section 149 to 151 mm | Marlow; frame drawing          |
| 10      | Adhesion, 30 min ultrasonic                                        | Two cut blocks                                | 2.0% loss or less on each                                                      | Line 2.10                      |
| 11      | Platinum assay of coated block                                     | Two cut blocks                                | 0.342 to 0.450 g per litre of block, average                                   | Line 2.9; lot tolerances       |
| 12      | Fresh removal, 500 ppb, 50% RH, 25 °C, 31.8 L/min                  | 75 mm core from each cut block                | **80.2% or better**                                                            | Line 2.3, with measured aging  |
| 13      | CO2 formed, same cores                                             | As 12                                         | 90% or more of formaldehyde removed                                            | Line 2.5                       |
| 14      | Coated pressure drop, same cores and flow                          | As 12                                         | 42.3 Pa (0.17 in. w.c.) or less                                                | Line 2.6                       |
| 15      | Weight of 16 blocks                                                | The set for the unit                          | 20 kg or less                                                                  | Line 2.8                       |

Check 12 is a fresh test that stands for end-of-interval performance. On the aged P-03 cores, wall rate at 30% RH was 79% or more of the fresh rate at 50% RH. A fresh core at 80.2% is therefore predicted to hold 75% at the end of the interval; the design should read about 82.5%. If the test rig takes only 50 mm cores, the same limit is 68.6% at 30 L/min. Checks 6 and 8 carry limits we propose; TR800-CS-02 has none.

##### Sign-off

|                       | **Name** | **Signature** | **Date** |
|-----------------------|----------|---------------|----------|
| Prepared, Town Creek  |          |               |          |
| Checked, Town Creek   |          |               |          |
| Accepted, Trace Ridge |          |               |          |
