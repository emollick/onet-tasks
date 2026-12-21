# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## WVB-114\_engineering\_lot\_memo.docx

[Open the file](output/WVB-114_engineering_lot_memo.docx) · Word document, 174 KB

| **To**      | Margaret Luna, Tech Transfer Review             |
|-------------|-------------------------------------------------|
| **From**    | Cheyenne Morrison and Liam Berry                |
| **Date**    | DRAFT, June 18, 2026, for the review on June 25 |
| **Working** | WVB-114_engineering_lot_working.xlsx            |

#### The answer

**Run FD-05C, the trehalose formula, at a 2.0 mL fill in LYO-4, as one load of 24,000 vials.** The cycle takes 64.6 hours from first vial on to last vial off. The slot is 68 hours, so 3.4 hours are spare.

**Set the moisture limit at 1.5 %, for any single vial tested at release.** We expect about 0.8 %.

**Fit a new pressure gauge to LYO-4 first.** The gauge on its panel reads 60 % high while vials are drying. This is the one item with a lead time, so it should be ordered as soon as the review agrees. LYO-4 is open the weeks of August 10 and 17.

Two limits drive all of this. If the ice gets warmer than about -28 °C the cake collapses, and if drying runs past 68 hours we lose the second load that week. This is the only combination we found that stays inside both with room to spare and is backed by pilot and stability data.

(picture: Left: lowest pressure LYO-4 and LYO-6 can hold against vapour load. Right: predicted ice temperature in LYO-4 against the collapse limit.)

Left: lowest pressure each dryer held in its qualification tests. Right: our drying model for this cycle, built from the pilot runs.

#### What goes in the vial

Each vial gets 10,600 IU in 2.0 mL (10,000 IU label plus the standard 6 %). The batch is 51.0 L: 48.0 L filled and 3.0 L hold-up. Excipients must be compendial grade and not animal-derived.

| **Weigh out for the lot** | **Amount**             | **Note**                                                                               |
|---------------------------|------------------------|----------------------------------------------------------------------------------------|
| Drug substance DS26-017   | **18.61 kg (18.32 L)** | At 62.0 mg/mL and 238 IU/mg. We have 26.4 L; three of the four bags if they are equal. |
| Trehalose dihydrate       | **5,100 g**            | 100 mg/mL, weighed as the dihydrate                                                    |
| L-histidine, free base    | **50.7 g**             | 10 mM in total. The drug substance already brings 183 of the 510 mmol.                 |
| Polysorbate 80            | **5.10 g**             | 0.1 mg/mL                                                                              |
| Water for injection       | **to 52.89 kg total**  | About 29.1 kg. Set pH to 6.5 with HCl or NaOH before the final top-up.                 |
| Fill weight               | **2.074 g per vial**   | Accept 2.043 to 2.105 g (±1.5 %)                                                       |

#### The cycle to key into LYO-4

Shelf temperatures are fluid inlet set points. Pressures are true pressures on the **new** gauge, PT-403. Do not key them on the old panel gauge, PT-401.

| **Step** | **What happens**           | **Shelf (°C)** | **Ramp (°C/min)** | **Time (h:mm)** | **Ends at (h)** | **Pressure** |
|----------|----------------------------|----------------|-------------------|-----------------|-----------------|--------------|
| 1        | Load                       | 5              |                   | 5:00            | 5.0             | Atm.         |
| 2        | Even out                   | 5              |                   | 0:30            | 5.5             | Atm.         |
| 3        | Freeze                     | 5 to -45       | 0.5               | 1:40            | 7.2             | Atm.         |
| 4        | Hold                       | -45            |                   | 2:00            | 9.2             | Atm.         |
| 5        | Anneal: warm up            | -45 to -20     | 0.5               | 0:50            | 10.0            | Atm.         |
| 6        | Anneal: hold               | -20            |                   | 3:00            | 13.0            | Atm.         |
| 7        | Refreeze                   | -20 to -45     | 0.5               | 0:50            | 13.8            | Atm.         |
| 8        | Hold                       | -45            |                   | 1:30            | 15.3            | Atm.         |
| 9        | Pull vacuum                | -45            |                   | 0:30            | 15.8            | to 70 mTorr  |
| 10       | Primary drying: ramp       | -45 to -21     | 0.5               | 0:48            | 16.6            | 70 mTorr     |
| 11       | **Primary drying: hold**   | **-21**        |                   | **28:12**       | 44.8            | **70 mTorr** |
| 12       | Secondary drying: ramp     | -21 to 40      | 0.15              | 6:47            | 51.6            | 70 mTorr     |
| 13       | **Secondary drying: hold** | **40**         |                   | **8:00**        | 59.6            | 70 mTorr     |
| 14       | Cool, backfill, stopper    | 40 to 5        | 0.5               | 1:30            | 61.1            | 500 Torr N2  |
| 15       | Unload                     | 5              |                   | 3:30            | 64.6            | Atm.         |

**Before leaving step 11,** check that every temperature probe has come within 2 °C of the shelf, and that PT-401 has read 75 mTorr or less for an hour. PT-401 starts near 112 and falls to 70 as the water goes. If either check fails, keep holding. Three more hours still makes the slot.

#### What has to be fitted to LYO-4

Water vapour makes this type of panel gauge (a Pirani) read high. The same thing caught us in the pilot plant: from February 10 on, the runs logged at 100 mTorr were really at about 62. The new gauge reads true pressure in any gas. Keeping the old one beside it also shows us when the ice has gone, because the two then agree.

| **For Ebony**            | **Specification**                                                                                                                                                                                                                                      |
|--------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Buy**                  | **Two** identical heated capacitance manometers, absolute pressure. One to fit, one calibrated spare. (The pilot gauge of this type drifted and was away for 12 weeks.)                                                                                |
| **Range and accuracy**   | 0 to 1 Torr full scale (1,000 mTorr). ±0.25 % of reading or better, the same as LYO-6. Resolves 0.1 mTorr.                                                                                                                                             |
| **Connection**           | 1.5 in sanitary clamp, for port N3 (chamber side wall). Self-draining. 316L or nickel-alloy wetted parts. Steam-rated gasket and clamp.                                                                                                                |
| **Sterilizing**          | Steamed in place at 121 to 125 °C on every load without removal. Must take full vacuum and 3 bar absolute without losing calibration.                                                                                                                  |
| **Signal and power**     | 0 to 10 V DC, linear, with its own power supply and cable. Add a signal converter if the PIC-401 input card takes 4 to 20 mA. **Check the card and the cable run before ordering**; our documents do not give them.                                    |
| **Certificate**          | Traceable calibration at 10, 50, 70, 100, 200 and 1,000 mTorr                                                                                                                                                                                          |
| **Also buy**             | 2 in to 1.5 in sanitary clamp adapter, so the validation gauge (VM-0231) can go on port N7 for the comparison below                                                                                                                                    |
| **Change on the dryer**  | Tag it PT-403. Make it the input to pressure controller PIC-401 and the recipe. Keep PT-401 as a second reading and trend both.                                                                                                                        |
| **Prove before the lot** | Steam-in-place check at N3. Leak rate at or below 0.020 mbar·L/s. Hold 70 ± 5 mTorr **with ice on the shelves** at 2.8 kg/h or more; a dry nitrogen test will not show the fault. Compare with VM-0231, recalibrated first (last done September 2024). |

It needs to be fitted and proven by August 7, or August 14 for the second week. If it is late we would move the lot, not run on the old gauge. LYO-4 is due for requalification in September, so we should not slip past August.

#### Why 1.5 % moisture

We stored vials at six moisture levels for three months. At 40 °C nothing changed up to 1.2 %. At 1.7 % aggregates had risen from 1.5 % to 1.9 %, and it got steadily worse from there. We set the limit between those two points. No vial was tested at exactly 1.5 %, so the six-month results due in August and September should confirm it. Eight hours at 40 °C gave 0.8 % in the pilot run, and four hours was already at 1.3 %.

#### What we would give up, and why not the other ideas

We give up the sucrose formula and its longer stability record (six months against three), Miguel’s preference for LYO-6, and some reconstitution speed (71 seconds against about 35; the limit is 120). We keep the 68 hours, the single load of 24,000, and the margin against collapse.

| **Suggestion**                                      | **Why not**                                                                                                                                                                                                                                                                                                                                         |
|-----------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **FD-03, sucrose, 4 mL (Leticia’s lead)**           | It collapses at -31.4 °C, so it has to be dried colder. At the same safety margin it needs about 120 hours. Its better 40 °C results are down to water: the FD-05 lot it was compared with went into storage at 4.4 % moisture after a chiller trip. Dried properly, the two match (96.3 % and 96.4 % activity after three months at 40 °C).        |
| **Sucrose at 2 mL**                                 | Never made. We estimate about 80 hours.                                                                                                                                                                                                                                                                                                             |
| **Leticia’s backup: the P-18 settings as they are** | Right formula, and our cycle is built on it. But “100 mTorr” was really 62, and LYO-4 can only get down to about 65 at the start of drying at -19 °C. Running at -21 °C and a true 70 fixes that and adds 0.7 °C of margin. We have the hours.                                                                                                      |
| **Skip annealing and dry at 30 °C**                 | It saves about 10 hours we do not need. Pilot vials froze at -6 to -9.5 °C. In LYO-4’s cleaner air they froze at about -17 °C, which makes finer ice that dries slower and warmer. We estimate the outer row would collapse. Annealing undoes most of that. Annealed cake also needs the 40 °C step: at 30 °C it was still at 1.9 % after 12 hours. |
| **LYO-6 (Miguel)**                                  | Its long, narrow duct cannot carry the vapour. At our peak rate it can hold no lower than about 210 mTorr. Our settings would just fit (67.5 hours), but with pressure out of control and 0.4 °C of margin. Running colder to win the margin back takes about 75 hours. No port fitting changes this.                                               |
| **Trehalose at 2.5, 3 or 4 mL**                     | About 72, 79 and 89 hours. More water and a deeper cake. The 2.5 and 3 mL fills have never been made.                                                                                                                                                                                                                                               |
| **FD-06, mannitol, 4 mL**                           | Dries fast enough, but projects to 4.4 % aggregates at 24 months (limit 3.0 %) and 87 % of label activity (limit 90 %).                                                                                                                                                                                                                             |
| **FD-01, 02, 04, 07**                               | Each misses a requirement: lost activity, aggregates, osmolality, or lactose reacting with the enzyme.                                                                                                                                                                                                                                              |

#### How sure we are

**Formula and dryer: very sure.** Sucrose misses the slot by many hours, the other formulas fail on stability or time, and LYO-6 cannot hold the pressure.

**The cycle: fairly sure. We would put it at about four in five to pass first time.** That is our judgment, not a calculation. The same drying model, with one resistance curve, matches pilot runs P-18 and P-19 to within 0.1 hour and 0.3 °C in the centre of the tray. The curve came from those two runs, so this shows the model is consistent, not that it is proven in a new dryer. For LYO-4 it predicts that an average vial dries in 23 of the 29 hours allowed, and that the outer row peaks at -29.9 °C, 2 °C below collapse. We then made the cake resist 25 % more and put vials in the worst spots on the shelf. The slowest took 27.4 hours and the hottest stayed 0.6 °C below collapse.

**What could prove us wrong:** FD-05C has never been dried in LYO-4. Heat transfer there was measured at one pressure only. We have not shown that annealing fully makes up for the colder freezing. FD-05C has three months of stability data, not six.

#### What the engineering lot has to show

| **Check**                                                                             | **Pass**                                                                                                                                                     |
|---------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Pressure**                                                                          | PT-403 at 65 to 75 mTorr from the start of primary to the end of secondary, with the nitrogen bleed never fully shut                                         |
| **Product temperature, 16 probes on shelves 1, 4 and 8, at least 9 in the outer row** | None above -28.9 °C while ice remains                                                                                                                        |
| **Drying time**                                                                       | Last centre probe finishes 20 to 27 hours after primary starts, and the two gauges agree at least 1 hour before the hold ends. Whole cycle 68 hours or less. |
| **Cake, every vial, outer rows counted separately**                                   | No collapse or melt-back. Slight shrinkage is allowed.                                                                                                       |
| **Moisture, at least 72 vials across all 8 shelves**                                  | Every vial at or below 1.5 %; average at or below 1.0 %                                                                                                      |
| **Release tests**                                                                     | Activity 95 to 115 % of label; aggregates at or below 1.5 %; clear in 120 seconds; osmolality 240 to 420 mOsm/kg; pH 6.2 to 7.6                              |
| **Stability**                                                                         | At three months and 40 °C, within 2 % activity and 0.3 % aggregates of pilot run P-18                                                                        |

If all of that holds, the cycle is good enough to take into validation. One lot will not show that it repeats. **From the review we need three things:** agreement on formula and dryer, approval to buy and fit the gauge, and the LYO-4 slot for the week of August 10, with August 17 held as backup.

## WVB-114\_engineering\_lot\_working.xlsx

[Open the file](output/WVB-114_engineering_lot_working.xlsx) · Excel workbook, 1.3 MB

**Sheet: Summary**

| WVB-114 engineering lot: working behind the recommendation |   |   |   |
|---|---|---|---|
| DRAFT, 18 June 2026. Goes with the memo to M. Luna. Every number on this sheet is read from the sheet named beside it. |   |   |   |
| Answer | Value | Unit | Where it comes from |
| Formula and fill | FD-05C, 2.0 mL |   | Formulas; Cases 1, 15 to 21 |
| Dryer | LYO-4 |   | Dryers, section 1 |
| Shelf in primary, fluid inlet | -21 | °C | Recipe |
| Chamber pressure, true | 70 | mTorr | Recipe |
| Whole cycle, first on to last off | 64.6111 | h | Recipe |
| Spare in the 68 h slot | 3.3889 | h | Recipe |
| Average centre vial dry | 22.7951 | h | Sim\_run, from start of primary ramp |
| Peak front temperature, centre | -30.7679 | °C | Sim\_run |
| Peak front temperature, edge | -29.8994 | °C | Sim\_run |
| Edge margin below collapse | 1.9994 | °C | Sim\_run |
| Edge margin, hottest vial, 25 % more resistance | 0.5719 | °C | Cases, no. 4 |
| Peak sublimation rate | 2.8075 | kg/h | Sim\_run |
| Lowest pressure LYO-4 can hold at that rate | 62.0817 | mTorr | Dryers, section 1 |
| Lowest pressure LYO-6 can hold at that rate | 213.988 | mTorr | Dryers, section 1 |
| Moisture limit, any vial at release | 1.5 | % KF | Moisture, section 1 |
| Moisture expected | 0.8 | % KF | Moisture, section 2 (8 h at 40 °C, annealed) |
| Drug substance DS26-017 | 18.6111 | kg | Batch |
| Trehalose dihydrate | 5.1 | kg | Batch |
| L-histidine to add | 50.7062 | g | Batch |
| Polysorbate 80 | 5.1 | g | Batch |
| Final batch mass | 52.887 | kg | Batch, 51.0 L |
| Checks |   |   |   |
| Check | Result |   | What is tested |
| Slot | OK |   | Cycle is inside 68 h |
| Pressure | OK |   | LYO-4 can hold the recipe pressure at the peak rate |
| Margin | OK |   | Edge row is at least 2 °C below collapse onset (to 0.1 °C) |
| Hold | OK |   | Primary is longer than the slowest-vial case |
| Model, P-18 time | OK |   | Within 0.5 h of the pilot run |
| Model, P-19 time | OK |   | Within 0.5 h of the pilot run |
| Water balance | OK |   | All seven runs within 5 % of each other, and near 1.00 |
| Drug substance | OK |   | Enough DS26-017 |
| Saved cases | OK |   | Saved result for case 1 still matches the live simulation. If not, Cases needs re-saving. |
| Order to read the sheets |   |   |   |
| Inputs | Constants and source values |   |   |
| Recipe | The cycle to key, slot, end point, alarms |   |   |
| Batch | Quantities to weigh |   |   |
| Formulas | Screen against PR-114; matched-moisture comparison |   |   |
| Moisture | Limit and secondary drying |   |   |
| Kv | Heat transfer from the weighed vials |   |   |
| Gauges | True pressure against Pirani readings |   |   |
| Rp\_summary | Resistance fits and water balance |   |   |
| Dryers | Lowest pressure, shelf lag, freezing |   |   |
| Sim\_run | Primary drying, recommended recipe |   |   |
| Cases | All options compared |   |   |
| Sim\_case | Re-run any case |   |   |
| Data\_notes | Data problems and assumptions |   |   |
| Lot\_checks | What to measure on the engineering lot |   |   |
| Rp\_data | Resistance, 10-minute working |   |   |
| Raw\_historian | Historian export, unchanged |   |   |
| Blue = typed input. Black = formula. Yellow = key setting or result. Grey = saved result. |   |   |   |

**Sheet: Inputs**

| Inputs and constants |   |   |   |
|---|---|---|---|
| Blue = typed in from a source document or chosen. Black = calculated. Every other sheet reads these cells, so change them here. |   |   |   |
| Item | Value | Unit | Source or reason |
| Vial and physical constants |   |   |   |
| Vial outside diameter | 24 | mm | PR-114 section 2 |
| Vial inside diameter | 22 | mm | PR-114 section 2 |
| Vial outside cross-section | 0.0005 | m² | Heat comes in over this area. Same basis as the LYO-6 OQ. |
| Product (inside) cross-section | 0.0004 | m² | Vapour leaves over this area |
| Heat of sublimation of ice | 2838 | J/g | Textbook value near -35 °C |
| Thermal conductivity of the frozen layer | 2.3 | W/m·K | Textbook value for ice near -30 °C. Low sensitivity. |
| Density of ice | 0.918 | g/cm³ | Textbook |
| Ice vapour pressure, constant A | 26980000000 | Torr | P = A·exp(-B/T), T in kelvin. Standard fit for ice. |
| Ice vapour pressure, constant B | 6144.96 | K | As above |
| Curvature of Kv with pressure | 0.0012 | 1/mTorr | Least-squares value over K1 to K4, centre and edge together. Residuals are on sheet Kv. |
| Load |   |   |   |
| Vials per lot | 24000 | vials | PR-114 section 3. One dryer load. |
| Share of load in the outermost row | 0.08 | - | E-401 Summary: "about 8% of the load" |
| Batch |   |   |   |
| Fill volume | 2 | mL | Recommended fill. PR-114 allows 2.0 to 4.0 mL. |
| Fill target | 10600 | IU/vial | PR-114 section 3. Includes the 6 % overage; add no other. |
| Tank, filter and line hold-up | 3 | L | PR-114 section 3 |
| Trehalose dihydrate | 100 | mg/mL | FD-05C, FS-0288 |
| Histidine, total | 10 | mM | FD-05C, FS-0288 |
| Polysorbate 80 | 0.1 | mg/mL | FD-05C, FS-0288 |
| Density of filled solution, 20 °C | 1.037 | g/mL | FD-05C, FS-0288 |
| Total dissolved solids | 0.11 | w/w | FD-05C, FS-0288 (anhydrous basis) |
| Drug substance protein | 62 | mg/mL | CoA DS26-017 |
| Drug substance specific activity | 238 | IU/mg | CoA DS26-017 |
| Drug substance histidine | 10 | mM | CoA DS26-017 |
| Drug substance density | 1.016 | g/mL | CoA DS26-017 |
| Drug substance available | 26.4 | L | CoA DS26-017, four bags |
| Molar mass, L-histidine (free base) | 155.15 | g/mol | Textbook |
| Slot and fixed times (R. Ferguson 10 June, M. Estrada 11 June) |   |   |   |
| Longest slot, first vial on to last vial off | 68 | h | M. Estrada, 11 June |
| Load, shelves at 5 °C | 5 | h | R. Ferguson, 10 June |
| Even out at 5 °C | 0.5 | h | R. Ferguson, 10 June |
| Pull vacuum after freezing | 0.5 | h | R. Ferguson, 10 June |
| Cool to 5 °C, backfill, stopper | 1.5 | h | R. Ferguson, 10 June |
| Unload | 3.5 | h | R. Ferguson, 10 June |
| Shelf ramp, freezing and to primary | 0.5 | °C/min | Both dryers proven at full load; pilot used the same |
| Shelf ramp to secondary | 0.15 | °C/min | Every pilot run |
| Product temperature rule |   |   |   |
| Design margin: front temperature below collapse onset, edge vials | 2 | °C | Our choice for the design point. FDM sd is 0.3 °C. P-18 edge vials ran about 0.7 °C below onset and gave 3 slightly shrunken vials. |
| Names: each value above is a named cell (for example dH\_sub, A\_out, N\_vials), and formulas elsewhere use those names. |   |   |   |

**Sheet: Recipe**

| LYO-4 recipe and slot: WVB-114 FD-05C, 2.0 mL, 24,000 vials |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Yellow cells are the settings to key. Shelf = fluid inlet set point (TT-410). Pressure = true pressure on the new capacitance gauge, PT-403. Do not key these pressures on PT-401. |   |   |   |   |   |   |   |   |   |   |
| Step | What happens | Shelf from (°C) | Shelf to (°C) | Ramp (°C/min) | Time (h) | Time (h:mm) | Starts at (h) | Ends at (h) | Pressure, PT-403 (mTorr) | Notes |
| 1 | Load | 5 | 5 |   | 5 | 5:00:00 | 0 | 5 | Atmospheric | 5 h for a full load (R. Ferguson). |
| 2 | Even out | 5 | 5 |   | 0.5 | 0:30:00 | 5 | 5.5 | Atmospheric |   |
| 3 | Freeze, ramp | 5 | -45 | 0.5 | 1.6667 | 1:40:00 | 5.5 | 7.1667 | Atmospheric | As every pilot run. |
| 4 | Freeze, hold | -45 | -45 |   | 2 | 2:00:00 | 7.1667 | 9.1667 | Atmospheric | As every pilot run. |
| 5 | Anneal, warm up | -45 | -20 | 0.5 | 0.8333 | 0:50:00 | 9.1667 | 10 | Atmospheric | Do not skip annealing. See Data\_notes item 5. |
| 6 | Anneal, hold | -20 | -20 |   | 3 | 3:00:00 | 10 | 13 | Atmospheric | As P-15, P-18, P-19. |
| 7 | Refreeze, ramp | -20 | -45 | 0.5 | 0.8333 | 0:50:00 | 13 | 13.8333 | Atmospheric |   |
| 8 | Refreeze, hold | -45 | -45 |   | 1.5 | 1:30:00 | 13.8333 | 15.3333 | Atmospheric | As P-15, P-18, P-19. Condenser at or below -50 °C before the next step. |
| 9 | Pull vacuum | -45 | -45 |   | 0.5 | 0:30:00 | 15.3333 | 15.8333 | 70 | Switch PIC-401 to PT-403 before this step. |
| 10 | Primary, ramp | -45 | -21 | 0.5 | 0.8 | 0:48:00 | 15.8333 | 16.6333 | 70 | Pressure in control before the shelf moves. |
| 11 | Primary, hold | -21 | -21 |   | 28.2 | 1 day, 4:12:00 | 16.6333 | 44.8333 | 70 | End-point check before leaving this step: see below. |
| 12 | Secondary, ramp | -21 | 40 | 0.15 | 6.7778 | 6:47:00 | 44.8333 | 51.6111 | 70 | Keep to 0.15 °C/min. |
| 13 | Secondary, hold | 40 | 40 |   | 8 | 8:00:00 | 51.6111 | 59.6111 | 70 |   |
| 14 | Cool, backfill, stopper | 40 | 5 | 0.5 | 1.5 | 1:30:00 | 59.6111 | 61.1111 | 500 Torr N2 | 1 h 10 min cooling at 0.5 °C/min, then sterile nitrogen to 500 Torr and stopper at 5 °C. LYO-4 can stopper from 200 to 700 Torr. |
| 15 | Unload | 5 | 5 |   | 3.5 | 3:30:00 | 61.1111 | 64.6111 | Atmospheric |   |
|   | Total, first vial on to last vial off |   |   |   | 64.6111 | 2 days, 16:37:00 |   |   |   |   |
|   | Slot |   |   |   | 68 |   |   |   |   |   |
|   | Spare |   |   |   | 3.3889 |   |   |   |   |   |
|   | Planned primary, ramp + hold (h) | 29 | Chosen. The slowest vial (Cases no. 3) needs 27.4 h. The average centre vial needs 22.8 h. |   |   |   |   |   |   |   |
|   | Planned primary ÷ average centre vial | 1.2722 | Used to size every other option in Cases the same way. |   |   |   |   |   |   |   |
| End-point check at the end of step 11 |   |   |   |   |   |   |   |   |   |   |
|   | Go on to step 12 when both are true: (1) every product probe has left its plateau and is within 2 °C of the shelf; (2) PT-401 has read no more than 75 mTorr for 1 hour with PT-403 at 70. In step 11 PT-401 starts near 112. |   |   |   |   |   |   |   |   |   |
|   | If not, stay in step 11. The cycle can wait up to 3 hours and still make the slot (see Spare). Record the extra time. |   |   |   |   |   |   |   |   |   |
|   | If it has not finished after 3 extra hours, keep holding. A late lot is better than warming one that still has ice in it. |   |   |   |   |   |   |   |   |   |
| Alarms and what to do |   |   |   |   |   |   |   |   |   |   |
|   | Signal | Setting |   | Action |   |   |   |   |   |   |
|   | PT-403 in primary | 70 ± 10 mTorr for 10 min |   | If high with the nitrogen bleed shut, the condenser or duct is at its limit: lower the shelf 5 °C and hold until pressure recovers. |   |   |   |   |   |   |
|   | PT-403 fails or reads open | - |   | Move PIC-401 back to PT-401 and key 112 for the rest of primary (70 true in water vapour). True pressure will then creep up toward 112 as the vials finish. Key 70 before starting secondary. Record as a deviation. |   |   |   |   |   |   |
|   | Any product probe above -29 °C while still on its plateau | -29.0 °C |   | Lower the shelf 2 °C. Collapse starts at about -27.9 °C. |   |   |   |   |   |   |
|   | Condenser coil | Warmer than -50 °C |   | Stop the shelf ramp. Lower the shelf to -35 °C. |   |   |   |   |   |   |

**Sheet: Batch**

| What to weigh out: engineering lot, FD-05C at 2.0 mL |   |   |   |
|---|---|---|---|
| Quantities for one lot of 24,000 vials using drug substance DS26-017. All formulas live from sheet Inputs. |   |   |   |
| Item | Value | Unit | How |
| Batch |   |   |   |
| Filled volume | 48 | L | vials × fill |
| Batch volume | 51 | L | + 3.0 L hold-up |
| Enzyme concentration | 5300 | IU/mL | 10,600 IU ÷ fill volume |
| Enzyme needed | 270.3 | million IU |   |
| Enzyme protein | 1135.71 | g | ÷ 238 IU/mg |
| Protein concentration | 22.2689 | mg/mL | FS-0288 lists 22.3 for FD-05C |
| Weigh |   |   |   |
| Drug substance DS26-017, volume | 18.318 | L | ÷ 62.0 mg/mL |
| Drug substance DS26-017, mass | 18.6111 | kg | × 1.016 g/mL |
| Trehalose dihydrate | 5100 | g | 100 mg/mL, weighed as the dihydrate |
| Histidine already in the drug substance | 183.18 | mmol | Counts toward the formula (PR-114) |
| L-histidine (free base) to add | 50.7062 | g | 10 mM × batch volume, less the line above |
| Polysorbate 80 | 5.1 | g | 0.1 mg/mL. None detected in the drug substance. |
| Batch mass, final | 52.887 | kg | × 1.037 g/mL. Bring to this mass with WFI. |
| Water for injection, about | 29.1201 | kg | By difference. Hold some back for the acid or base used to set pH. |
| pH | 6.5 |   | HCl or NaOH, as FS-0288 |
| Fill |   |   |   |
| Fill weight | 2.074 | g |   |
| Lower limit | 2.0429 | g | filling line ±1.5 % at 2 mL |
| Upper limit | 2.1051 | g |   |
| Checks |   |   |   |
| Drug substance on hand | 26.4 | L |   |
| Left over | 8.082 | L |   |
| Bags to thaw, if the four are equal | 3 | of 4 | Bag volumes are not on the CoA. Weigh on receipt. |
| Expected strength after drying | 10282 | IU/vial | × 97.0 % recovered (FD-05C, FS-0288) |
| as % of 10,000 IU label | 1.0282 |   | PR-114: 95 to 115 % at release |
| Dissolved solids, cross-check | 0.1103 | w/w | FS-0288 lists 11 %. Trehalose taken as anhydrous. |

**Sheet: Formulas**

| Which formulas can meet PR-114? |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From FS-0288 (Compositions, Thermal, Post-lyo, Stability\_6mo) and ST-0291. 24-month figures are straight-line from the 5 °C data and are a screen, not a shelf life. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Screen. Red = fails a PR-114 requirement. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Code | Fill (mL) | Activity kept on drying (%) | At release (% label) | HMW at start (%) | Activity, 5 °C, 6 mo (% of t0) | HMW, 5 °C, 6 mo (%) | Projected 24 mo (% label) | Projected HMW 24 mo (%) | Osmolality (mOsm/kg) | Collapse onset (°C) | Recon. time (s) | pH after recon. | Outcome |
| FD-01 | 4 | 78.4 | 83.104 | 5.9 | 89 | 9 | 46.5382 | 18.3 | 471 | none to -3 | 14 | 6.6 | Out. Loses a fifth of its activity on drying; HMW and osmolality over the limit. |
| FD-02 | 4 | 91.2 | 96.672 | 2.4 | 97.9 | 2.9 | 88.5516 | 4.4 | 338 | -31.6 | 31 | 7 | Out. HMW projects past 3.0 % before expiry. |
| FD-03 | 4 | 97.1 | 102.926 | 0.9 | 99.4 | 1 | 100.456 | 1.3 | 309 | -31.4 | 33 | 6.5 | Stable, but collapses 3.5 °C colder than FD-05C. The cycle is far too long at 4 mL. |
| FD-04 | 4 | 95 | 100.7 | 1.3 |   |   | not stored | not stored | 502 | -40.2 | 36 | 6.5 | Out. Osmolality over the limit; part melted at the base. |
| FD-05 | 4 | 96.8 | 102.608 | 1 | 99.1 | 1.1 | 98.9141 | 1.4 | 284 | -28 | 35 | 6.5 | Stable once dried properly. The cycle is too long at 4 mL. |
| FD-06 | 4 | 94.1 | 99.746 | 1.6 | 96.8 | 2.3 | 86.9785 | 4.4 | 396 | none to -9 | 18 | 6.5 | Fast to dry, but HMW and activity project out of limits. Cracked 2 of 240 vials in P-14. |
| FD-07 | 4 | 96.5 | 102.29 | 1 | 98.9 | 1.2 | 97.7892 | 1.8 | 297 | -27.1 | 34 | 6.5 | Out. Lactose reacts with the enzyme (+324 Da adduct, yellowing) and is normally milk-derived. |
| FD-05C | 2 | 97 | 102.82 | 1 | 99.8 | 1 | 101.175 | 1 | 286 | -27.9 | 71 | 6.5 | Recommended. The 5 °C figures are at 3 months. |
| 2. Is trehalose really less stable than sucrose? Compare at matched moisture, 40 °C for 3 months |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Formula |   | Moisture (% KF) |   | Activity (% of t0) | HMW (%) | Source |   |   |   |   |   |   |   |
| FD-03 |   | 0.7 |   | 96.3 | 1.5 | FS-0288, sucrose |   |   |   |   |   |   |   |
| FD-05B |   | 0.8 |   | 96.4 | 1.5 | ST-0291, trehalose 4 mL, dried properly in P-15 |   |   |   |   |   |   |   |
| FD-05C |   | 0.8 |   | 96.2 | 1.5 | ST-0291, trehalose 2 mL, P-18 |   |   |   |   |   |   |   |
| FD-05 |   | 4.4 |   | 89.9 | 3.2 | FS-0288, trehalose. Bench chiller tripped, so it went on stability wet. |   |   |   |   |   |   |   |
| FD-05C |   | 4.5 |   | 89.7 | 3.3 | ST-0291, good vials wetted on purpose |   |   |   |   |   |   |   |
| FD-05 looked worse than FD-03 because the screening lot was wet (4.4 %). Dry trehalose matches sucrose, and good trehalose vials wetted to 4.5 % fall to the same figures as the screening lot. The gap is water, not sugar. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Assay sd is 0.8 % activity and 0.1 % HMW. Trehalose lots have 3 months of data; sucrose has 6. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Moisture**

| Moisture limit and secondary drying |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| From ST-0291, Moisture\_arm and Thief\_KF. FD-05C vials from P-18. |   |   |   |   |   |   |
| 1. Effect of moisture after 3 months |   |   |   |   |   |   |
| Moisture (% KF) | Activity 25 °C (% of t0) | Activity 40 °C (% of t0) | HMW 40 °C (%) | Cake | Activity 40 °C, change from 0.8 % | HMW 40 °C, change from 0.8 % |
| 0.8 | 98.7 | 96.2 | 1.5 | Intact | 0 | 0 |
| 1.2 | 98.8 | 95.9 | 1.5 | Intact | -0.3 | 0 |
| 1.7 | 98.1 | 94.6 | 1.9 | Intact | -1.6 | 0.4 |
| 2.5 | 97.4 | 92.8 | 2.4 | Intact | -3.4 | 0.9 |
| 3.4 | 96.8 | 91.3 | 2.8 | Slight shrink | -4.9 | 1.3 |
| 4.5 | 96 | 89.7 | 3.3 | Shrunken | -6.5 | 1.8 |
| Read off at 1.5 % (straight line between 1.2 and 1.7) |   |   |   |   |   |   |
| 1.5 | 98.38 | 95.12 | 1.74 |   | -1.08 | 0.24 |
| Limit: no vial above 1.5 % KF at release. There is no change up to 1.2 %. The first clear change is at 1.7 % (HMW +0.4 %, four times the assay sd). 1.5 % sits below that, and costs about 1 % activity and 0.2 % HMW after 3 months at 40 °C. |   |   |   |   |   |   |
| No vial was tested at 1.5 %, so this is an interpolation. At 2 to 8 °C the effect is far smaller. Confirm on the 6-month pulls due August and September 2026. |   |   |   |   |   |   |
| 2. Moisture during secondary drying (% KF, mean of 3) |   |   |   |   |   |   |
| Hours at temperature | Not annealed, 30 °C (P-17) | Not annealed, 40 °C (P-17 set B) | Annealed, 30 °C (P-18 set B) | Annealed, 40 °C (P-18) | Limit |   |
| 0 | 3.1 | 1.9 | 4.6 | 3.2 | 1.5 |   |
| 2 | 1.7 | 0.9 | 3.4 | 1.9 | 1.5 |   |
| 4 | 1.2 | 0.7 | 2.8 | 1.3 | 1.5 |   |
| 6 | 1 | 0.6 | 2.4 | 1 | 1.5 |   |
| 8 |   |   | 2.2 | 0.8 | 1.5 |   |
| 12 |   |   | 1.9 | 0.7 | 1.5 |   |
| Annealed cake gives up water more slowly, because annealing leaves coarser pores with less surface. The 1.0 % in 6 h at 30 °C quoted from P-17 is for cake that was not annealed. Annealed cake at 30 °C is still at 1.9 % after 12 h. |   |   |   |   |   |   |
| At 40 °C annealed cake is at 1.3 % by 4 h and 0.8 % at 8 h, so 8 h leaves about 4 h in hand against the 1.5 % limit. Activity after 12 h at 40 °C is 96.9 %, the same as at 30 °C, and the dry cake Tg is 96 °C. |   |   |   |   |   |   |

(2 charts on this sheet)

**Sheet: Kv**

| Vial heat transfer coefficient, Kv |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Kv = mass lost × heat of sublimation ÷ (time × outside area × (shelf surface − vial bottom)). Shelf surface, not fluid inlet. |   |   |   |   |   |   |   |   |   |   |   |
| 1. Run conditions (from the two workbooks) |   |   |   |   |   |   |   |   |   |   |   |
| Run | Dryer | Shelf surface (°C) | True pressure (mTorr) | Steady window (h) | Vial bottom centre (°C) | Vial bottom edge (°C) |   |   |   |   |   |
| K1 | LYO-P | -10 | 50 | 6.5 | -40.1 | -38.7 |   |   |   |   |   |
| K2 | LYO-P | -10 | 100 | 6.5 | -35.5 | -34.7 |   |   |   |   |   |
| K3 | LYO-P | -10 | 150 | 6 | -32.5 | -32 |   |   |   |   |   |
| K4 | LYO-P | -10 | 200 | 6 | -30.2 | -29.7 |   |   |   |   |   |
| E401B | LYO-4 | -10 | 100 | 5.5 | -35.7 | -34.9 |   |   |   |   |   |
| 2. Mean Kv by run |   |   |   |   |   |   |   |   |   |   |   |
| Run | Dryer | True pressure (mTorr) | Centre n | Centre Kv (W/m²K) | Centre RSD | Edge n | Edge Kv (W/m²K) | Edge RSD |   | Edge ÷ centre |   |
| K1 | LYO-P | 50 | 18 | 12.9232 | 0.0383 | 18 | 17.521 | 0.0409 |   | 1.3558 |   |
| K2 | LYO-P | 100 | 17 | 14.7101 | 0.0211 | 18 | 19.0818 | 0.0359 |   | 1.2972 |   |
| K3 | LYO-P | 150 | 18 | 16.5791 | 0.043 | 18 | 21.2955 | 0.0393 |   | 1.2845 |   |
| K4 | LYO-P | 200 | 18 | 18.0754 | 0.0377 | 18 | 22.3501 | 0.0516 |   | 1.2365 |   |
| E401B | LYO-4 | 100 | 24 | 14.6604 | 0.0406 | 24 | 18.217 | 0.0343 |   | 1.2426 |   |
| OQ sec. 5 | LYO-6 | 100 | 24 | 14.5 | 0.04 | 24 | 17.8 | 0.05 |   | 1.2276 |   |
| LYO-6 values are quoted from VAL-OQ-1302 section 5 on the same area basis. K2-C06 is left out (stopper fell in). K3-E04 (chipped flange) is kept; its weight loss is normal. |   |   |   |   |   |   |   |   |   |   |   |
| 3. Kv against pressure: Kv = a + b·P/(1 + c·P) |   |   |   |   |   |   |   |   |   |   |   |
| Run | P (mTorr) | P/(1+cP) | Centre measured | Centre fitted | Residual | Edge measured | Edge fitted | Residual |   |   |   |
| K1 | 50 | 47.1698 | 12.9232 | 12.8824 | -0.0407 | 17.521 | 17.4662 | -0.0547 |   |   |   |
| K2 | 100 | 89.2857 | 14.7101 | 14.8008 | 0.0906 | 19.0818 | 19.3178 | 0.236 |   |   |   |
| K3 | 150 | 127.119 | 16.5791 | 16.524 | -0.0551 | 21.2955 | 20.981 | -0.3145 |   |   |   |
| K4 | 200 | 161.29 | 18.0754 | 18.0805 | 0.0051 | 22.3501 | 22.4833 | 0.1332 |   |   |   |
| Dryer |   | a centre | b centre | a edge | b edge | Kv centre at 62.5 | Kv centre at 70 | Kv edge at 70 |   | Centre at 100 |   |
| LYO-P |   | 10.7339 | 0.0455 | 15.3925 | 0.044 | 13.3821 | 13.6753 | 18.2315 |   | 14.8008 |   |
| LYO-4 |   | 10.5935 | 0.0455 | 14.2918 | 0.044 | 13.2417 | 13.5348 | 17.1307 |   | 14.6604 |   |
| LYO-6 |   | 10.4331 | 0.0455 | 13.8747 | 0.044 | 13.0813 | 13.3745 | 16.7137 |   | 14.5 |   |
| LYO-4 and LYO-6 were each measured at one pressure only (100 mTorr). The pressure term (b, c) belongs to the gas and the vial, so it is carried over from LYO-P; the contact term (a) is set so each dryer matches its own 100 mTorr result. |   |   |   |   |   |   |   |   |   |   |   |
| What it shows: centre vials take heat at the same rate in all three dryers (14.5 to 14.7 at 100 mTorr). Edge vials in LYO-4 run about 4 % lower than in the pilot dryer, so LYO-4 is slightly kinder to the outer row. |   |   |   |   |   |   |   |   |   |   |   |
| 4. Weights, vial by vial (grams). Columns A to I are copied from the two workbooks. |   |   |   |   |   |   |   |   |   |   |   |
| Vial | Run | Tray row | Tray col | Position | Tare (g) | Gross before (g) | Gross after (g) | Remark | Use? (1/0) | Mass lost (g) | Kv (W/m²K) |
| K1-C01 | K1 | 9 | 6 | centre | 11.503 | 16.493 | 15.124 |   | 1 | 1.369 | 12.1933 |
| K1-C02 | K1 | 6 | 12 | centre | 11.705 | 16.724 | 15.211 |   | 1 | 1.513 | 13.4759 |
| K1-C03 | K1 | 6 | 9 | centre | 11.662 | 16.681 | 15.258 |   | 1 | 1.423 | 12.6743 |
| K1-C04 | K1 | 11 | 7 | centre | 11.763 | 16.757 | 15.208 |   | 1 | 1.549 | 13.7965 |
| K1-C05 | K1 | 9 | 5 | centre | 11.516 | 16.511 | 15.115 |   | 1 | 1.396 | 12.4338 |
| K1-C06 | K1 | 7 | 6 | centre | 11.693 | 16.692 | 15.242 |   | 1 | 1.45 | 12.9147 |
| K1-C07 | K1 | 11 | 8 | centre | 11.802 | 16.804 | 15.397 |   | 1 | 1.407 | 12.5318 |
| K1-C08 | K1 | 7 | 9 | centre | 11.785 | 16.777 | 15.382 |   | 1 | 1.395 | 12.4249 |
| K1-C09 | K1 | 6 | 10 | centre | 11.411 | 16.431 | 14.931 |   | 1 | 1.5 | 13.3601 |
| K1-C10 | K1 | 7 | 5 | centre | 11.571 | 16.579 | 15.15 |   | 1 | 1.429 | 12.7277 |
| K1-C11 | K1 | 9 | 5 | centre | 11.555 | 16.574 | 15.115 |   | 1 | 1.459 | 12.9949 |
| K1-C12 | K1 | 9 | 12 | centre | 11.71 | 16.738 | 15.223 |   | 1 | 1.515 | 13.4937 |
| K1-C13 | K1 | 7 | 10 | centre | 11.699 | 16.708 | 15.162 |   | 1 | 1.546 | 13.7698 |
| K1-C14 | K1 | 8 | 8 | centre | 11.466 | 16.461 | 14.993 |   | 1 | 1.468 | 13.0751 |
| K1-C15 | K1 | 9 | 9 | centre | 11.49 | 16.514 | 15.049 |   | 1 | 1.465 | 13.0483 |
| K1-C16 | K1 | 9 | 6 | centre | 11.654 | 16.647 | 15.26 |   | 1 | 1.387 | 12.3536 |
| K1-C17 | K1 | 10 | 10 | centre | 11.581 | 16.573 | 15.176 |   | 1 | 1.397 | 12.4427 |
| K1-C18 | K1 | 6 | 8 | centre | 11.652 | 16.676 | 15.227 |   | 1 | 1.449 | 12.9058 |
| K1-E01 | K1 | 1 | 13 | edge | 11.593 | 16.599 | 14.65 |   | 1 | 1.949 | 18.206 |
| K1-E02 | K1 | 15 | 6 | edge | 11.672 | 16.678 | 14.769 |   | 1 | 1.909 | 17.8323 |
| K1-E03 | K1 | 9 | 1 | edge | 11.383 | 16.405 | 14.577 |   | 1 | 1.828 | 17.0757 |
| K1-E04 | K1 | 13 | 16 | edge | 11.557 | 16.567 | 14.694 |   | 1 | 1.873 | 17.4961 |
| K1-E05 | K1 | 1 | 7 | edge | 11.645 | 16.647 | 14.777 |   | 1 | 1.87 | 17.468 |
| K1-E06 | K1 | 15 | 6 | edge | 11.682 | 16.674 | 14.678 |   | 1 | 1.996 | 18.645 |
| K1-E07 | K1 | 13 | 1 | edge | 11.705 | 16.694 | 14.814 |   | 1 | 1.88 | 17.5614 |
| K1-E08 | K1 | 4 | 16 | edge | 11.761 | 16.76 | 14.809 |   | 1 | 1.951 | 18.2247 |
| K1-E09 | K1 | 1 | 16 | edge | 11.607 | 16.608 | 14.662 |   | 1 | 1.946 | 18.178 |
| K1-E10 | K1 | 15 | 1 | edge | 11.462 | 16.446 | 14.511 |   | 1 | 1.935 | 18.0752 |

… (164 more rows in the original file)

(1 chart on this sheet)

**Sheet: Gauges**

| What the pressure gauges really read |   |   |   |   |   |
|---|---|---|---|---|---|
| A Pirani gauge is calibrated on dry nitrogen and reads high in water vapour. During primary drying the chamber is nearly all water vapour. |   |   |   |   |   |
| 1. Pilot dryer LYO-P: PT-101 (capacitance, true) against PT-102 (Pirani) |   |   |   |   |   |
| Run | Controller PV (mTorr) | Pirani PT-102 (mTorr) | Pirani ÷ PV | Gauge in control | Comment |
| Primary drying, nitrogen bleed below 5 % (nearly pure water vapour) |   |   |   |   |   |
| P-12 | 60.032 | 95.9737 | 1.5987 | PT-101 | True pressure is the PV |
| P-13 | 59.9842 | 96.0011 | 1.6004 | PT-101 | True pressure is the PV |
| P-14 | 100.029 | 160.065 | 1.6002 | PT-101 | True pressure is the PV |
| P-15 | 59.9422 | 95.9876 | 1.6013 | PT-101 | True pressure is the PV |
| P-17 | 100.041 | 100.041 | 1 | PT-102 | Controller was reading the Pirani, so PV and PT-102 are the same signal. True pressure = reading ÷ ratio. |
| P-18 | 99.949 | 99.949 | 1 | PT-102 | Controller was reading the Pirani, so PV and PT-102 are the same signal. True pressure = reading ÷ ratio. |
| P-19 | 99.9148 | 99.9148 | 1 | PT-102 | Controller was reading the Pirani, so PV and PT-102 are the same signal. True pressure = reading ÷ ratio. |
| Secondary drying (nearly pure nitrogen) |   |   |   |   |   |
| P-12 | 60.2083 | 60.0306 | 0.997 | PT-101 | Both gauges agree once the water has gone |
| P-13 | 60.0972 | 59.9528 | 0.9976 | PT-101 | Both gauges agree once the water has gone |
| P-14 | 100.106 | 99.9278 | 0.9982 | PT-101 | Both gauges agree once the water has gone |
| P-15 | 60.1125 | 60.0417 | 0.9988 | PT-101 | Both gauges agree once the water has gone. PT-101 had not yet drifted at the end of P-15, so P-15 pressure is usable. |
| Ratio used for pilot runs P-17 to P-19 |   |   | 1.6002 |   |   |
| True pressure when "100 mTorr" was set |   |   | 62.4934 | mTorr |   |
| The 9 February loop check did not catch this because it was done on dry nitrogen, where the two gauges agree. |   |   |   |   |   |
| 2. LYO-4: panel gauge PT-401 (Pirani) against portable capacitance gauge VM-0231 |   |   |   |   |   |
| Test | Sublimation rate (kg/h) | True, VM-0231 (mTorr) | Panel, PT-401 (mTorr) | Panel ÷ true | Source |
| OQ 6.1 | 1.1 | 39 | 62 | 1.5897 | VAL-OQ-1187 section 6, Sept 2024 |
| OQ 6.2 | 2 | 51 | 82 | 1.6078 | VAL-OQ-1187 section 6, Sept 2024 |
| OQ 6.3 | 3.1 | 66 | 105 | 1.5909 | VAL-OQ-1187 section 6, Sept 2024 |
| OQ 6.4 | 4.2 | 81 | 130 | 1.6049 | VAL-OQ-1187 section 6, Sept 2024 |
| OQ 6.5 | 5.3 | 96 | 153 | 1.5938 | VAL-OQ-1187 section 6, Sept 2024 |
| E-401 part B |   | 100 | 159 | 1.59 | E-401 Summary, April 2026. The ratio is unchanged since the OQ, so neither gauge has moved although VM-0231 was last calibrated on 3 Sept 2024. |
| Mean ratio, LYO-4 panel gauge |   |   |   | 1.5962 |   |
| PT-401 should read this in primary at the recipe pressure |   |   |   | 111.734 | mTorr. Robert can use this as a cross-check. It falls to the true pressure as primary drying finishes. |

**Sheet: Rp\_summary**

| Cake resistance by run: Rp = R0 + A1·L/(1 + A2·L) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| L is the dry layer depth in cm. R0 and A1 are fitted live from sheet Rp\_data. A2 is one least-squares value per formula group, typed in. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Fits |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Formula | Fill (mL) | Annealed? | Last centre TC leaves plateau (h) | Water per vial (g) | First centre TC leaves plateau (h) | A2 | R0 centre | A1 centre | R0 edge | A1 edge | Rp at end of run, centre | Peak front temp. centre (°C) | Peak front temp. edge (°C) |
| P-12 | FD-03 | 4 | No | 58.5 | 3.8311 | 57.17 | 0.32 | 1.4204 | 11.7248 | 1.5307 | 13.1077 | 10.9461 | -32.5523 | -31.2902 |
| P-13 | FD-05 | 4 | No | 48.8 | 3.8399 | 47.67 | 0.32 | 1.4113 | 11.5294 | 1.486 | 12.353 | 10.794 | -31.2227 | -29.8075 |
| P-14 | FD-06 | 4 | -18 °C, 4 h | 24.7 | 3.8491 | 24 | 0.21 | 1.1259 | 6.2237 | 1.1418 | 6.3375 | 6.6998 | -27.7669 | -26.3738 |
| P-15 | FD-05 | 4 | -20 °C, 3 h | 40.2 | 3.8399 | 39.17 | 0.32 | 1.0575 | 9.2264 | 1.135 | 9.9149 | 8.5661 | -31.3424 | -29.8443 |
| P-17 | FD-05C | 2 | No | 21.2 | 1.8459 | 21.17 | 0.5 | 2.1206 | 26.6421 | 2.1632 | 27.0974 | 13.2655 | -28.5452 | -27.6786 |
| P-18 | FD-05C | 2 | -20 °C, 3 h | 19.5 | 1.8459 | 19.17 | 0.5 | 1.6344 | 21.4033 | 1.7108 | 21.8607 | 10.5879 | -29.766 | -28.6421 |
| P-19 | FD-05C | 2 | -20 °C, 3 h | 15.7 | 1.8459 | 15.33 | 0.5 | 1.6577 | 21.3785 | 1.655 | 21.6091 | 10.6008 | -27.9997 | -26.5573 |
| Water per vial = fill × density × (1 − dissolved solids), FS-0288. Column E is from the pilot run log. Column G is the first 10-minute point more than 0.6 °C above the median of the hour before it. Runs P-12 to P-15 at true 60/60/100/60 mTorr; P-17 to P-19 at true 62.5. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Values carried forward to the simulation |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Set |   |   | Meaning |   |   |   | A2 | R0 | A1 |   |   |   |   |   |
| C-ann |   |   | FD-05C annealed: P-18 and P-19, centre and edge |   |   |   | 0.5 | 1.6645 | 21.5629 |   |   |   |   |   |
| C-un |   |   | FD-05C not annealed: P-17 |   |   |   | 0.5 | 2.1419 | 26.8698 |   |   |   |   |   |
| 05-ann |   |   | FD-05 annealed, 4 mL: P-15 |   |   |   | 0.32 | 1.0962 | 9.5706 |   |   |   |   |   |
| 05-un |   |   | FD-05 not annealed, 4 mL: P-13 |   |   |   | 0.32 | 1.4486 | 11.9412 |   |   |   |   |   |
| 03-un |   |   | FD-03 not annealed, 4 mL: P-12 |   |   |   | 0.32 | 1.4755 | 12.4163 |   |   |   |   |   |
| 06-ann |   |   | FD-06 annealed, 4 mL: P-14 |   |   |   | 0.21 | 1.1338 | 6.2806 |   |   |   |   |   |
| 3. Checks |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Calculated water removed ÷ water filled, at first centre TC break |   |   | Same, if the logged pressure were true |   | Reading |   |   |   |   |   |   |   |   |
| P-12 | 1.0027 |   |   | 1.0027 |   | Balance closes |   |   |   |   |   |   |   |   |
| P-13 | 1.0054 |   |   | 1.0054 |   | Balance closes |   |   |   |   |   |   |   |   |
| P-14 | 0.9921 |   |   | 0.9921 |   | Balance closes |   |   |   |   |   |   |   |   |
| P-15 | 0.9986 |   |   | 0.9986 |   | Balance closes |   |   |   |   |   |   |   |   |
| P-17 | 1.0102 |   |   | 1.1174 |   | Closes at 62.5 mTorr. At 100 mTorr the vials would have lost more water than was put in them. |   |   |   |   |   |   |   |   |
| P-18 | 0.9962 |   |   | 1.1017 |   | Closes at 62.5 mTorr. At 100 mTorr the vials would have lost more water than was put in them. |   |   |   |   |   |   |   |   |
| P-19 | 0.9857 |   |   | 1.0902 |   | Closes at 62.5 mTorr. At 100 mTorr the vials would have lost more water than was put in them. |   |   |   |   |   |   |   |   |
| Effect of annealing on resistance (not annealed ÷ annealed), at the bottom of the cake |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FD-05C |   |   | P-17 ÷ P-18 |   |   |   |   | 1.2529 |   |   |   |   |   |   |
| FD-05 |   |   | P-13 ÷ P-15 |   |   |   |   | 1.2601 |   |   |   |   |   |   |
| This is the gain for vials that froze at -6 to -9.5 °C in the open pilot bay. LYO-4 vials froze at about -17 °C (sheet Dryers), which makes finer ice and higher resistance if they are not annealed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

(2 charts on this sheet)

**Sheet: Dryers**

| What each production dryer can do |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Lowest pressure it can hold against water vapour, shelf temperature lag under load, and how vials freeze. |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Lowest pressure each dryer can hold (true mTorr) |   |   |   |   |   |   |   |   |   |   |   |   |
| LYO-4 OQ 1187 sec. 6 | Rate (kg/h) | Lowest true pressure |   | LYO-6 OQ 1302 sec. 6 | Rate (kg/h) | Lowest true pressure |   |   | Rate | LYO-4 min | LYO-6 min | Recipe |
| Test 6.1 | 1.1 | 39 |   | Test 6.1 | 0.5 | 74 |   |   | 0.5 | 30.7305 | 74.6412 | 70 |
| Test 6.2 | 2 | 51 |   | Test 6.2 | 0.9 | 100 |   |   | 3.5 | 71.4913 | 255.811 | 70 |
| Test 6.3 | 3.1 | 66 |   | Test 6.3 | 1.4 | 128 |   |   |   |   |   |   |
| Test 6.4 | 4.2 | 81 |   | Test 6.4 | 1.9 | 160 |   |   |   |   |   |   |
| Test 6.5 | 5.3 | 96 |   | Test 6.5 | 2.4 | 189 |   |   |   |   |   |   |
| Intercept (mTorr) |   | 23.9371 |   | Intercept (mTorr) |   | 44.4463 |   |   |   |   |   |   |
| Slope (mTorr per kg/h) |   | 13.5869 |   | Slope (mTorr per kg/h) |   | 60.3899 |   |   |   |   |   |   |
| Our cycle against those limits |   |   |   |   |   |   |   |   |   |   |   |   |
| Peak rate, our cycle on LYO-4 (kg/h) |   | 2.8075 |   | Lowest LYO-6 can hold at the same rate |   | 213.988 |   |   |   |   |   |   |
| Lowest LYO-4 can hold at that rate |   | 62.0817 |   | Rate LYO-6 could take at recipe pressure (kg/h) |   | 0.4231 |   |   |   |   |   |   |
| Recipe pressure |   | 70 |   | Hours for LYO-6 to take the water at that rate |   | 104.694 |   |   |   |   |   |   |
| Rate LYO-4 could take at recipe pressure (kg/h) |   | 3.3902 |   |   |   |   |   |   |   |   |   |   |
| Spare rate |   | 0.2076 |   |   |   |   |   |   |   |   |   |   |
| LYO-6 sits behind 5.8 m of DN 350 duct with two elbows and a valve. The duct sets its limit, and no port fitting changes that. |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Shelf surface minus fluid inlet under load |   |   |   |   |   |   |   |   |   |   |   |   |
| LYO-4 OQ sec. 5: rate (kg/h) | Offset (°C) |   |   | LYO-6 OQ sec. 5: rate (kg/h) | Offset (°C) |   |   |   |   |   |   |   |
| 1 | -0.6 |   |   | 1 | -0.6 |   |   |   |   |   |   |   |
| 2 | -1.2 |   |   | 2 | -1.1 |   |   |   |   |   |   |   |
| 3 | -1.7 |   |   |   |   |   |   |   |   |   |   |   |
| 4.2 | -2.4 |   |   |   |   |   |   |   |   |   |   |   |
| Slope through zero (°C per kg/h) | -0.5746 |   |   | Slope through zero (°C per kg/h) | -0.56 |   |   |   |   |   |   |   |
| Recipes are keyed as fluid inlet. The pilot dryer surface ran a steady 0.4 °C below inlet (Raw\_historian, TT202 against TIC201). |   |   |   |   |   |   |   |   |   |   |   |   |
| 3. Dryer constants used by the simulation |   |   |   |   |   |   |   |   |   |   |   |   |
| Dryer | Kv a centre | Kv b centre | Kv a edge | Kv b edge | Offset, fixed (°C) | Offset per kg/h | Min. pressure intercept | Min. pressure slope |   |   |   |   |
| LYO-4 | 10.5935 | 0.0455 | 14.2918 | 0.044 | 0 | -0.5746 | 23.9371 | 13.5869 |   |   |   |   |
| LYO-6 | 10.4331 | 0.0455 | 13.8747 | 0.044 | 0 | -0.56 | 44.4463 | 60.3899 |   |   |   |   |
| LYO-P | 10.7339 | 0.0455 | 15.3925 | 0.044 | -0.4 | 0 | 0 | 0 |   |   |   |   |
| 4. Freezing temperature of vials in LYO-4, E-401 part A (2.0 mL of 10 % trehalose placebo) |   |   |   |   |   |   |   |   |   |   |   |   |
| TC | Shelf | Position | Nucleation (°C) | Shelf inlet (°C) |   | LYO-4 mean, °C |   | -16.5542 |   |   |   |   |
| W01 | 1 | centre | -15.6 | -24.4 |   | LYO-4 range | -13.1 | -19.4 |   |   |   |   |
| W02 | 1 | centre | -16.5 | -24.1 |   | Pilot range | -6 | -9.5 |   |   |   |   |
| W03 | 1 | centre | -15.8 | -21.3 |   | LYO-4 colder by, °C |   | 8.8042 |   |   |   |   |
| W04 | 1 | centre | -19.4 | -25.6 |   |   |   |   |   |   |   |   |
| W05 | 1 | centre | -17.5 | -23.3 |   | Grade A air has no particles to start the ice, so vials |   |   |   |   |   |   |
| W06 | 1 | edge | -17.3 | -24.5 |   | supercool about 9 °C further than in the pilot bay. |   |   |   |   |   |   |
| W07 | 1 | edge | -18.5 | -25.5 |   | Annealing grows the ice back and removes most of that history. |   |   |   |   |   |   |
| W08 | 1 | edge | -17.2 | -23 |   |   |   |   |   |   |   |   |
| W09 | 4 | centre | -16.6 | -23.6 |   |   |   |   |   |   |   |   |
| W10 | 4 | centre | -15.6 | -22.7 |   |   |   |   |   |   |   |   |
| W11 | 4 | centre | -17.8 | -25.6 |   |   |   |   |   |   |   |   |
| W12 | 4 | centre | -19.1 | -27.1 |   |   |   |   |   |   |   |   |
| W13 | 4 | centre | -15.6 | -22.4 |   |   |   |   |   |   |   |   |
| W14 | 4 | edge | -13.1 | -19.4 |   |   |   |   |   |   |   |   |
| W15 | 4 | edge | -16 | -21.6 |   |   |   |   |   |   |   |   |
| W16 | 4 | edge | -16.1 | -22.6 |   |   |   |   |   |   |   |   |
| W17 | 8 | centre | -18 | -23.7 |   |   |   |   |   |   |   |   |
| W18 | 8 | centre | -15.9 | -23.7 |   |   |   |   |   |   |   |   |
| W19 | 8 | centre | -13.6 | -18.9 |   |   |   |   |   |   |   |   |
| W20 | 8 | centre | -19.4 | -25.1 |   |   |   |   |   |   |   |   |
| W21 | 8 | centre | -14.6 | -23.4 |   |   |   |   |   |   |   |   |
| W22 | 8 | edge | -19.4 | -25.2 |   |   |   |   |   |   |   |   |
| W23 | 8 | edge | -13.8 | -21.5 |   |   |   |   |   |   |   |   |
| W24 | 8 | edge | -14.9 | -23.3 |   |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Sim\_run**

| Primary drying on LYO-4 with the recommended recipe |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Reads the shelf temperature and pressure from sheet Recipe. Change them there and the result updates. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| What goes in | Value | Dryer constants |   |   |   | What comes out | Value |   | Collapse onset for chart |   |   |   |   |   |   |
| Shelf inlet set point (°C) | -21 | Kv a centre |   | 10.5935 |   | Centre vials dry (h from start of ramp) | 22.7951 |   | 0 | -27.9 |   |   |   |   |   |
| Pressure set point, true (mTorr) | 70 | Kv b centre |   | 0.0455 |   | Edge vials dry (h) | 19.8761 |   | 30 | -27.9 |   |   |   |   |   |
| Dryer | LYO-4 | Kv a edge |   | 14.2918 |   | Peak front temperature, centre (°C) | -30.7679 |   |   |   |   |   |   |   |   |
| Water per vial (g) | 1.8459 | Kv b edge |   | 0.044 |   | Peak front temperature, edge (°C) | -29.8994 |   |   |   |   |   |   |   |   |
| R0 | 1.6645 | Offset fixed |   | 0 |   | Margin below collapse onset, centre (°C) | 2.8679 |   |   |   |   |   |   |   |   |
| A1 | 21.5629 | Offset per kg/h |   | -0.5746 |   | Margin below collapse onset, edge (°C) | 1.9994 |   |   |   |   |   |   |   |   |
| A2 | 0.5 | Min P intercept |   | 23.9371 |   | Peak sublimation rate (kg/h) | 2.8075 |   |   |   |   |   |   |   |   |
| Resistance factor | 1 | Min P slope |   | 13.5869 |   | Lowest pressure dryer can hold then (mTorr) | 62.0817 |   |   |   |   |   |   |   |   |
| Kv factor | 1 |   |   |   |   | Highest chamber pressure reached (mTorr) | 70 |   |   |   |   |   |   |   |   |
| Shelf deviation (°C) | 0 |   |   |   |   | Ice load (kg) | 44.3006 |   |   |   |   |   |   |   |   |
| Collapse onset (°C) | -27.9 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Time step (h) | 0.1667 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Each row is one time step. Front temperature is the value at which heat reaching the ice equals heat taken by sublimation (three Newton steps). Shelf surface and pressure use the mean rate of the last two rows. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The ramp starts at -45 °C. A blank means that group of vials is dry. Centre and edge vials are followed separately; the total rate weights them by the share of the load in each. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   | Centre vials |   |   |   |   |   |   |   |
| Time (h) | Inlet (°C) | Rate used for lag (kg/h) | Shelf surface (°C) | Chamber pressure (mTorr) | Kv (W/m²K) | Dry layer (cm) | Rp | Thermal resistance (K/W) | Step 1 (°C) | Step 2 (°C) | Front temp. (°C) | Rate (g/h) | Water gone (g) | Kv (W/m²K) | Dry layer (cm) |
| 0 | -45 | 0 | -45 | 70 | 13.5348 | 0 | 1.6645 | 169.368 | -43.3646 | -43.4551 | -43.4554 | 0 | 0 | 17.1307 | 0 |
| 0.1667 | -40 | 0 | -40 | 70 | 13.5348 | 0 | 1.6645 | 169.368 | -41.9431 | -42.0236 | -42.0238 | 0.0152 | 0 | 17.1307 | 0 |
| 0.3333 | -35 | 0.1844 | -35.106 | 70 | 13.5348 | 0.0007 | 1.6801 | 169.36 | -40.6826 | -40.7481 | -40.7482 | 0.0423 | 0.0025 | 17.1307 | 0.0008 |
| 0.5 | -30 | 0.6989 | -30.4016 | 70 | 13.5348 | 0.0027 | 1.7235 | 169.337 | -39.5274 | -39.5827 | -39.5829 | 0.0688 | 0.0096 | 17.1307 | 0.0032 |
| 0.6667 | -25 | 1.3519 | -25.7768 | 70 | 13.5348 | 0.006 | 1.794 | 169.299 | -38.4018 | -38.4542 | -38.4543 | 0.095 | 0.021 | 17.1307 | 0.0071 |
| 0.8333 | -21 | 1.9943 | -22.1459 | 70 | 13.5348 | 0.0106 | 1.8911 | 169.247 | -37.4883 | -37.5238 | -37.5239 | 0.1153 | 0.0369 | 17.1307 | 0.0125 |
| 1 | -21 | 2.5606 | -22.4713 | 70 | 13.5348 | 0.0161 | 2.0082 | 169.185 | -37.3973 | -37.3979 | -37.3979 | 0.1119 | 0.0561 | 17.1307 | 0.019 |
| 1.1667 | -21 | 2.7662 | -22.5894 | 70 | 13.5348 | 0.0214 | 2.1213 | 169.123 | -37.2431 | -37.244 | -37.244 | 0.1099 | 0.0747 | 17.1307 | 0.0254 |
| 1.3333 | -21 | 2.7002 | -22.5515 | 70 | 13.5348 | 0.0267 | 2.2318 | 169.063 | -37.0649 | -37.0662 | -37.0662 | 0.1089 | 0.093 | 17.1307 | 0.0315 |
| 1.5 | -21 | 2.6627 | -22.53 | 70 | 13.5348 | 0.0319 | 2.3408 | 169.004 | -36.8988 | -36.8999 | -36.8999 | 0.1079 | 0.1112 | 17.1307 | 0.0376 |
| 1.6667 | -21 | 2.6369 | -22.5152 | 70 | 13.5348 | 0.037 | 2.4481 | 168.945 | -36.7417 | -36.7426 | -36.7426 | 0.1068 | 0.1292 | 17.1307 | 0.0437 |
| 1.8333 | -21 | 2.611 | -22.5002 | 70 | 13.5348 | 0.0421 | 2.5539 | 168.887 | -36.5913 | -36.5922 | -36.5922 | 0.1058 | 0.147 | 17.1307 | 0.0496 |
| 2 | -21 | 2.5859 | -22.4858 | 70 | 13.5348 | 0.0472 | 2.6582 | 168.829 | -36.4474 | -36.4481 | -36.4481 | 0.1049 | 0.1646 | 17.1307 | 0.0555 |
| 2.1667 | -21 | 2.562 | -22.4721 | 70 | 13.5348 | 0.0522 | 2.7611 | 168.771 | -36.3094 | -36.3101 | -36.3101 | 0.104 | 0.1821 | 17.1307 | 0.0613 |
| 2.3333 | -21 | 2.5391 | -22.459 | 70 | 13.5348 | 0.0572 | 2.8626 | 168.715 | -36.1769 | -36.1776 | -36.1776 | 0.1031 | 0.1994 | 17.1307 | 0.0671 |
| 2.5 | -21 | 2.5172 | -22.4464 | 70 | 13.5348 | 0.0621 | 2.9627 | 168.658 | -36.0496 | -36.0502 | -36.0502 | 0.1023 | 0.2166 | 17.1307 | 0.0728 |
| 2.6667 | -21 | 2.4962 | -22.4343 | 70 | 13.5348 | 0.067 | 3.0616 | 168.602 | -35.927 | -35.9276 | -35.9276 | 0.1015 | 0.2337 | 17.1307 | 0.0784 |
| 2.8333 | -21 | 2.4761 | -22.4227 | 70 | 13.5348 | 0.0718 | 3.1593 | 168.547 | -35.8089 | -35.8094 | -35.8094 | 0.1007 | 0.2506 | 17.1307 | 0.084 |
| 3 | -21 | 2.4567 | -22.4116 | 70 | 13.5348 | 0.0766 | 3.2558 | 168.492 | -35.695 | -35.6955 | -35.6955 | 0.1 | 0.2674 | 17.1307 | 0.0896 |
| 3.1667 | -21 | 2.438 | -22.4008 | 70 | 13.5348 | 0.0814 | 3.3511 | 168.437 | -35.585 | -35.5855 | -35.5855 | 0.0993 | 0.2841 | 17.1307 | 0.095 |
| 3.3333 | -21 | 2.4199 | -22.3905 | 70 | 13.5348 | 0.0861 | 3.4453 | 168.383 | -35.4787 | -35.4791 | -35.4791 | 0.0986 | 0.3006 | 17.1307 | 0.1005 |
| 3.5 | -21 | 2.4025 | -22.3805 | 70 | 13.5348 | 0.0909 | 3.5384 | 168.329 | -35.3758 | -35.3762 | -35.3762 | 0.0979 | 0.317 | 17.1307 | 0.1059 |
| 3.6667 | -21 | 2.3857 | -22.3708 | 70 | 13.5348 | 0.0955 | 3.6305 | 168.276 | -35.2762 | -35.2766 | -35.2766 | 0.0973 | 0.3334 | 17.1307 | 0.1112 |
| 3.8333 | -21 | 2.3695 | -22.3615 | 70 | 13.5348 | 0.1002 | 3.7215 | 168.222 | -35.1797 | -35.18 | -35.18 | 0.0967 | 0.3496 | 17.1307 | 0.1165 |
| 4 | -21 | 2.3537 | -22.3524 | 70 | 13.5348 | 0.1048 | 3.8116 | 168.17 | -35.086 | -35.0863 | -35.0863 | 0.0961 | 0.3657 | 17.1307 | 0.1218 |
| 4.1667 | -21 | 2.3385 | -22.3437 | 70 | 13.5348 | 0.1094 | 3.9007 | 168.117 | -34.9951 | -34.9954 | -34.9954 | 0.0955 | 0.3817 | 17.1307 | 0.127 |
| 4.3333 | -21 | 2.3237 | -22.3352 | 70 | 13.5348 | 0.1139 | 3.9889 | 168.065 | -34.9069 | -34.9071 | -34.9071 | 0.0949 | 0.3976 | 17.1307 | 0.1322 |
| 4.5 | -21 | 2.3094 | -22.327 | 70 | 13.5348 | 0.1185 | 4.0762 | 168.013 | -34.8211 | -34.8213 | -34.8213 | 0.0943 | 0.4134 | 17.1307 | 0.1374 |
| 4.6667 | -21 | 2.2955 | -22.319 | 70 | 13.5348 | 0.123 | 4.1626 | 167.962 | -34.7376 | -34.7379 | -34.7379 | 0.0938 | 0.4291 | 17.1307 | 0.1425 |
| 4.8333 | -21 | 2.282 | -22.3112 | 70 | 13.5348 | 0.1275 | 4.2482 | 167.91 | -34.6564 | -34.6567 | -34.6567 | 0.0933 | 0.4448 | 17.1307 | 0.1476 |
| 5 | -21 | 2.2688 | -22.3036 | 70 | 13.5348 | 0.1319 | 4.3329 | 167.859 | -34.5774 | -34.5776 | -34.5776 | 0.0928 | 0.4603 | 17.1307 | 0.1526 |
| 5.1667 | -21 | 2.256 | -22.2963 | 70 | 13.5348 | 0.1363 | 4.4168 | 167.809 | -34.5003 | -34.5005 | -34.5005 | 0.0923 | 0.4758 | 17.1307 | 0.1576 |
| 5.3333 | -21 | 2.2436 | -22.2891 | 70 | 13.5348 | 0.1407 | 4.4999 | 167.758 | -34.4252 | -34.4254 | -34.4254 | 0.0918 | 0.4912 | 17.1307 | 0.1626 |
| 5.5 | -21 | 2.2315 | -22.2822 | 70 | 13.5348 | 0.1451 | 4.5822 | 167.708 | -34.352 | -34.3522 | -34.3522 | 0.0913 | 0.5064 | 17.1307 | 0.1676 |
| 5.6667 | -21 | 2.2197 | -22.2754 | 70 | 13.5348 | 0.1495 | 4.6637 | 167.658 | -34.2805 | -34.2807 | -34.2807 | 0.0908 | 0.5217 | 17.1307 | 0.1725 |
| 5.8333 | -21 | 2.2082 | -22.2688 | 70 | 13.5348 | 0.1538 | 4.7446 | 167.609 | -34.2108 | -34.2109 | -34.2109 | 0.0904 | 0.5368 | 17.1307 | 0.1774 |
| 6 | -21 | 2.1969 | -22.2623 | 70 | 13.5348 | 0.1581 | 4.8247 | 167.559 | -34.1426 | -34.1428 | -34.1428 | 0.0899 | 0.5519 | 17.1307 | 0.1823 |
| 6.1667 | -21 | 2.186 | -22.256 | 70 | 13.5348 | 0.1624 | 4.9041 | 167.51 | -34.076 | -34.0762 | -34.0762 | 0.0895 | 0.5669 | 17.1307 | 0.1871 |
| 6.3333 | -21 | 2.1753 | -22.2499 | 70 | 13.5348 | 0.1667 | 4.9827 | 167.461 | -34.011 | -34.0111 | -34.0111 | 0.0891 | 0.5818 | 17.1307 | 0.1919 |
| 6.5 | -21 | 2.1648 | -22.2439 | 70 | 13.5348 | 0.171 | 5.0608 | 167.413 | -33.9473 | -33.9475 | -33.9475 | 0.0887 | 0.5966 | 17.1307 | 0.1967 |
| 6.6667 | -21 | 2.1546 | -22.238 | 70 | 13.5348 | 0.1752 | 5.1381 | 167.364 | -33.8851 | -33.8852 | -33.8852 | 0.0883 | 0.6114 | 17.1307 | 0.2015 |

… (289 more rows and more columns in the original file)

(1 chart on this sheet)

**Sheet: Cases**

| Every option, sized with the same model and the same rule |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| White columns are live inputs. Grey columns are results saved from sheet Sim\_case: to check any line, type its number in Sim\_case!B3 and compare. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Case | Dryer | Shelf inlet (°C) | Pressure set, true (mTorr) | Fill (mL) | Water per vial (g) | R0 | A1 | A2 | Resistance factor | Kv factor | Shelf deviation (°C) | Collapse onset (°C) | Annealed? | Secondary (°C) |
| 1 | Recommended cycle | LYO-4 | -21 | 70 | 2 | 1.8459 | 1.6645 | 21.5629 | 0.5 | 1 | 1 | 0 | -27.9 | Yes | 40 |
| 2 | Same, resistance 25 % higher | LYO-4 | -21 | 70 | 2 | 1.8459 | 1.6645 | 21.5629 | 0.5 | 1.25 | 1 | 0 | -27.9 | Yes | 40 |
| 3 | Same, slowest vial: resistance +25 %, Kv -12 % (3 sd), shelf 0.6 °C cold | LYO-4 | -21 | 70 | 2 | 1.8459 | 1.6645 | 21.5629 | 0.5 | 1.25 | 0.88 | -0.6 | -27.9 | Yes | 40 |
| 4 | Same, hottest vial: resistance +25 %, Kv +8 % (2 sd), shelf 0.6 °C warm | LYO-4 | -21 | 70 | 2 | 1.8459 | 1.6645 | 21.5629 | 0.5 | 1.25 | 1.08 | 0.6 | -27.9 | Yes | 40 |
| 5 | Same, resistance 15 % lower | LYO-4 | -21 | 70 | 2 | 1.8459 | 1.6645 | 21.5629 | 0.5 | 0.85 | 1 | 0 | -27.9 | Yes | 40 |
| 6 | Same, shelf -19 °C | LYO-4 | -19 | 70 | 2 | 1.8459 | 1.6645 | 21.5629 | 0.5 | 1 | 1 | 0 | -27.9 | Yes | 40 |
| 7 | Same, shelf -23 °C | LYO-4 | -23 | 70 | 2 | 1.8459 | 1.6645 | 21.5629 | 0.5 | 1 | 1 | 0 | -27.9 | Yes | 40 |
| 8 | Check: pilot run P-18 | LYO-P | -19 | 62.4934 | 2 | 1.8459 | 1.6645 | 21.5629 | 0.5 | 1 | 1 | 0 | -27.9 | Yes | 40 |
| 9 | Check: pilot run P-19 | LYO-P | -14 | 62.4934 | 2 | 1.8459 | 1.6645 | 21.5629 | 0.5 | 1 | 1 | 0 | -27.9 | Yes | 40 |
| 10 | P-18 settings as they are: -19 °C and 100 on the panel gauge | LYO-4 | -19 | 62.4934 | 2 | 1.8459 | 1.6645 | 21.5629 | 0.5 | 1 | 1 | 0 | -27.9 | Yes | 40 |
| 11 | P-18 settings, annealing dropped, 30 °C for 6 h | LYO-4 | -19 | 62.4934 | 2 | 1.8459 | 2.1419 | 26.8698 | 0.5 | 1 | 1 | 0 | -27.9 | No | 30 |
| 12 | Same, with resistance for vials that freeze 9 °C colder | LYO-4 | -19 | 62.4934 | 2 | 1.8459 | 2.1419 | 26.8698 | 0.5 | 1.25 | 1 | 0 | -27.9 | No | 30 |
| 13 | Our recipe in LYO-6 | LYO-6 | -21 | 70 | 2 | 1.8459 | 1.6645 | 21.5629 | 0.5 | 1 | 1 | 0 | -27.9 | Yes | 40 |
| 14 | LYO-6, shelf lowered to regain the same margin | LYO-6 | -24 | 70 | 2 | 1.8459 | 1.6645 | 21.5629 | 0.5 | 1 | 1 | 0 | -27.9 | Yes | 40 |
| 15 | FD-05, 4 mL, annealed | LYO-4 | -20 | 70 | 4 | 3.8399 | 1.0962 | 9.5706 | 0.32 | 1 | 1 | 0 | -28 | Yes | 40 |
| 16 | FD-03 sucrose, 4 mL, as run in P-12 (not annealed) | LYO-4 | -28 | 60 | 4 | 3.8311 | 1.4755 | 12.4163 | 0.32 | 1 | 1 | 0 | -31.4 | No | 30 |
| 17 | FD-03 sucrose, 4 mL, if annealed | LYO-4 | -27 | 60 | 4 | 3.8311 | 1.171 | 9.8534 | 0.32 | 1 | 1 | 0 | -31.4 | Yes | 40 |
| 18 | FD-03 sucrose, 2 mL at double strength | LYO-4 | -28 | 60 | 2 | 1.8459 | 1.6645 | 21.5629 | 0.5 | 1 | 1 | 0 | -31.4 | Yes | 40 |
| 19 | FD-05, 2.5 mL | LYO-4 | -21 | 70 | 2.5 | 2.345 | 1.4372 | 16.766 | 0.428 | 1 | 1 | 0 | -28 | Yes | 40 |
| 20 | FD-05, 3.0 mL | LYO-4 | -21 | 70 | 3 | 2.8435 | 1.2856 | 13.5681 | 0.38 | 1 | 1 | 0 | -28 | Yes | 40 |
| 21 | FD-06 mannitol, 4 mL, P-14 settings | LYO-4 | -10 | 100 | 4 | 3.8491 | 1.1338 | 6.2806 | 0.21 | 1 | 1 | 0 | -9 | Yes | 40 |
| 22 | Our recipe in LYO-6, resistance 25 % higher | LYO-6 | -21 | 70 | 2 | 1.8459 | 1.6645 | 21.5629 | 0.5 | 1.25 | 1 | 0 | -27.9 | Yes | 40 |
| Planned primary = centre-vial time × the same ratio used for the recommended cycle (Recipe!C24). Cases 2 to 5 run inside the same 29 h as case 1, 8 and 9 are pilot checks, and 22 is a stress test, so no slot is given. Column AD shows the slot if primary stopped the moment the average centre vial … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FD-05 and FD-03 cases use the shelf temperature that gives the edge row at least the same 2 °C margin below that formula's own collapse onset. Cases 10 to 12 use the settings proposed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| For LYO-6 the dryer, not the set point, decides the pressure: compare columns E and Y. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

… (5 more sheets in the original file: Sim\_case, Data\_notes, Lot\_checks, Rp\_data, Raw\_historian)
