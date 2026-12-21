# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## OBE\_KF-0014\_limits\_workbook.xlsx

[Open the file](output/OBE_KF-0014_limits_workbook.xlsx) · Excel workbook, 447 KB

**Sheet: Read me**

| Ohio Bend Extrusions, Permit KF-0014: categorical limit calculations |   |
|---|---|
| To test a change | Go to Inputs. Type the new production figure or flow in the yellow "Your value" column. Limits, Compliance and Sensitivity all update. Clear the cell to go back to the records. |
| Colors | Yellow cells are for you. Blue type was entered from a source document. Black is a formula. Green cells are results. |
| Limits | The permit table. |
| Inputs | Every production figure and flow, how it was classified and where it came from. |
| Tanks | Which baths and rinses are counted, and why. Switches for each. |
| Standards | The federal tables and local limits used. |
| Calc | Allowances by operation, then the combined wastestream formula. |
| Compliance | 2025 results against the new limits and the local limits. |
| Letter check | Ravi Carr's press figures rebuilt, tower quantities, and the cyanide waiver test. |
| Sensitivity | What the limits would be if a judgment call went the other way. |
| Checks | Water balance, log totals, and the CFR references to confirm before signature. |
| Gray tabs | Source records as received, with daily totals and meter conversions. |

**Sheet: Limits**

| Limits for the new KF-0014 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Live from the Calc sheet. Limits rounded to three significant figures. |   |   |   |   |   |   |   |
| Pollutant (total) | SP-02, lb/day: ENFORCEABLE |   | SP-02, mg/L: for information |   | SP-01, mg/L: ENFORCEABLE local limit, daily max | Tighter daily limit, compared in lb/day at average flow | Source |
|   | Daily maximum | Monthly average | Daily maximum | Monthly average |   |   |   |
| Chromium | 0.23 | 0.106 | 0.508 | 0.234 | 1.5 | Categorical | 467.36 + 433.17, combined |
| Cyanide | 0.117 | 0.0506 | 0.259 | 0.112 | 0.3 | Categorical | 467.36 + 433.17, combined |
| Zinc | 0.518 | 0.224 | 1.14 | 0.494 | 1.5 | Categorical | 467.36 + 433.17, combined |
| Cadmium | 0.0444 | 0.0282 | 0.0979 | 0.0623 | 0.09 | Categorical | 433.17, combined |
| Copper | 1.36 | 0.835 | 3.01 | 1.84 | 1.2 | Local | 433.17, combined |
| Lead | 0.278 | 0.173 | 0.614 | 0.383 | 0.35 | Local | 433.17, combined |
| Nickel | 1.61 | 0.96 | 3.54 | 2.12 | 1.2 | Local | 433.17, combined |
| Silver | 0.173 | 0.0968 | 0.383 | 0.214 | 0.24 | Local | 433.17, combined |
| TTO | 0.359 | - | 0.792 | - | - | Categorical | 467.36 + 433.17, combined |
| Oil &amp; grease (alternative) | 4.77 | 4.77 | 10.5 | 10.5 | - | Categorical | 467.36 alternative to TTO, 467 streams only |
| SP-02 is the clarifier effluent tap beside meter M-11. SP-01 is the final flume at manhole 14-207. The plant must meet both sets. pH stays at 6.0 to 10.0 s.u. at all times, at SP-01. |   |   |   |   |   |   |   |
| Mass for a day = composite result in mg/L x M-11 gallons that day x 8.34 / 1,000,000. Monthly average = mean of every daily mass measured that month. |   |   |   |   |   |   |   |
| Oil and grease applies only if the plant chooses it in place of TTO testing for its aluminum forming water. |   |   |   |   |   |   |   |
| Changes from today: KF-0014 carries chromium 2.77 / 1.71 and zinc 2.61 / 1.48 at SP-01. The Rules adopted May 14, 2024 set 1.50 for each, so 1.50 replaces them at SP-01. |   |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| To test a change, type in the yellow "Your value" column. It replaces the figure from the records everywhere. Clear the cell to go back. |   |   |   |   |   |   |   |   |
|   | Input | From the records | Your value | Used | Unit | Class | Goes to | Source and how it was figured |
| A. Period and constants |   |   |   |   |   |   |   |   |
| A1 | First day of the twelve months | 2025-01-01 |   | 2025-01-01 | date |   |   | Rule 5.6(a): most recent twelve months that represent current operations. Press 1 was retired 12/20/2024 and the outside-parts night shift started January 2025, so calendar 2025 is the first full year of the plant as it now runs. |
| A2 | Last day of the twelve months | 2025-12-31 |   | 2025-12-31 | date |   |   | Use month ends. The logs and meters here run July 2024 to December 2025. Bath dumps (C4) are 2025 counts, so type a new C4 if you move the period. |
| A3 | Production days in the period | 248 |   | 248 | days |   |   | Days sheet: dates with at least one press run, anodize load or CC shift. Rule 5.6(a). |
| A4 | Conversion factor | 8.34 |   | 8.34 | lb/gal |   |   | Rule 5.6(c). |
| B. Production, average per production day |   |   |   |   |   |   |   |   |
| B1 | Aluminum extruded, all presses | 83328.3 |   | 83328.3 | lb/day |   |   | Press log, "Off-press wt", P2 and P3. Off-press weight is the off-pound: metal as it leaves the press, not billet charged and not net packed. |
| B2 | Aluminum water quenched at the press | 30208 |   | 30208 | lb/day |   |   | Press log, "Off-press wt" where Quench = WQ. Air-quenched shapes touch no water. |
| B3 | Aluminum anodized | 30986.5 |   | 30986.5 | lb/day |   |   | Anodize log, "Lb racked". Every load runs the full tank sequence. All of it is the plant's own extrusion. |
| B4 | Conversion coated, own extrusions | 13928.7 |   | 13928.7 | lb/day |   |   | CC log, Material = In-house (day shift). |
| B5 | Conversion coated, outside customers' parts | 5321.73 |   | 5321.73 | lb/day |   |   | CC log, Material = Customer-owned (night shift). For information: these limits come from flow, not pounds. |
| C. Flows, average gallons per production day |   |   |   |   |   |   |   |   |
| C1 | CT-1 bleed (press quench contact water) | 5530.17 |   | 5530.17 | gal/day | 467 | EQ | Makeup M-3 divided by cycles of concentration, month by month. This water is sprayed on the hot metal, so it is regulated process water, not cooling tower dilution. |
| C2 | Die shop sump: die rinse and caustic fume scrubber | 2604.38 |   | 2604.38 | gal/day | 467 | EQ | Meters sheet, gallons in period divided by production days. M-5. Die cleaning is part of the core. |
| C3 | Anodize rinse overflows | 24502.9 |   | 24502.9 | gal/day | 467 | EQ | Meters sheet, gallons in period divided by production days. M-4, register in cu ft x 10. |
| C4 | Anodize bath dumps, tanks 1, 8 and 15 | 498.387 |   | 498.387 | gal/day | 467 | EQ | Tanks sheet: size x times emptied in 2025 (Attachment B). Not metered by M-4. |
| C5 | Anodize etch fume scrubber bleed | 5312.31 |   | 5312.31 | gal/day | 467 | EQ | Meters sheet, gallons in period divided by production days. M-6. |
| C6 | CC washer rinses, own extrusions | 6188.51 |   | 6188.51 | gal/day | 467 | EQ | CC log, rinse register end less start, in-house rows. |
| C7 | CC washer rinses, outside parts | 2594.92 |   | 2594.92 | gal/day | 433 | EQ | CC log, rinse register end less start, customer-owned rows. The register reads all rinse stages together. |
| C8 | Maintenance wash bay | 1135.4 |   | 1135.4 | gal/day | Unregulated | EQ | Meters sheet, gallons in period divided by production days. M-12. Process water from washing equipment. It carries metals (zinc 0.62, copper 0.21 mg/L), so it is not dilution, and no categorical limit names it. See Sensitivity for the stricter reading. |
| C9 | Compressor aftercooler, once-through | 2420.33 |   | 2420.33 | gal/day | Dilution | EQ | Meters sheet, gallons in period divided by production days. M-14. Noncontact cooling water. |
| C10 | Boiler blowdown | 625.879 |   | 625.879 | gal/day | Dilution | EQ | Makeup M-8 divided by cycles, month by month. |
| C11 | Softener regeneration | 2915 |   | 2915 | gal/day | Dilution | EQ | Controller count x 1,060 gal. |
| C12 | CT-2 bleed (closed-loop heat exchangers) | 6126.7 |   | 6126.7 | gal/day | Dilution | Flume | Makeup M-7 divided by cycles. Noncontact. Enters the flume below M-11 since 2022 (dye test, January 2026). |
| C13 | RO reject | 9836.09 |   | 9836.09 | gal/day | Dilution | Flume | M-9 less M-10, with the 05/14/2025 M-9 replacement accounted for. Enters the flume below M-11 since 2022 (dye test). |
| D. Meters used only as checks |   |   |   |   |   |   |   |   |
| D1 | Clarifier effluent, M-11 (SP-02) | 54508.1 |   | 54508.1 | gal/day |   |   | Meters sheet, gallons in period divided by production days. M-11. Compared with the sum of streams on the Checks sheet. |
| D2 | Final flume, M-13 (SP-01) | 70600.8 |   | 70600.8 | gal/day |   |   | Meters sheet, gallons in period divided by production days. M-13. |
|   | Class: 467 = Aluminum Forming process water; 433 = Metal Finishing process water; Unregulated = process water no categorical limit names; Dilution = cooling, boiler, softener and RO water. Goes to: EQ streams reach SP-02; Flume streams join after it. |   |   |   |   |   |   |   |
|   | If Press 4 starts: type the new total extruded pounds in B1, the new quenched pounds in B2 and the new CT-1 bleed in C1. |   |   |   |   |   |   |   |

**Sheet: Tanks**

| Which baths and rinses earn an allowance |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| From Attachment B, tables B.3 and B.4, and the site visit notes. One count per bath and per rinse; a counterflow set is one rinse; parallel tanks are one bath. |   |   |   |   |   |   |   |   |   |   |
| Line | Tank or stage | Contents | Operation | How it is emptied | Goes to EQ? (Y/N) | Counted | Size, gal | Times emptied in 2025 | Gallons to EQ in 2025 | Why |
| Anodize | 1 | Alkaline cleaner, 5% | Bath | Batch to EQ | Y | 1 | 3200 | 12 | 38400 | Bath, discharged |
| Anodize | 2, 3 | Two-stage counterflow rinse | Rinse | Overflow to EQ | Y | 1 |   |   | 0 | Two stages in series are one rinse |
| Anodize | 4, 5 | Caustic etch, 6-8% NaOH | Bath | Pumped out by hauler | N | 0 |   |   | 0 | Hauled, never discharged: no allowance |
| Anodize | 6, 7 | Two-stage counterflow rinse | Rinse | Overflow to EQ | Y | 1 |   |   | 0 | Two stages in series are one rinse |
| Anodize | 8 | Desmut / deoxidizer | Bath | Batch to EQ | Y | 1 | 3000 | 6 | 18000 | Bath, discharged |
| Anodize | 9 | Rinse | Rinse | Overflow to EQ | Y | 1 |   |   | 0 | One rinse |
| Anodize | 10, 11, 12 | Sulfuric acid anodize, 15% | Bath | Acid recovery; decant hauled | N | 0 |   |   | 0 | Hauled, never discharged: no allowance |
| Anodize | 13, 14 | Two-stage counterflow rinse | Rinse | Overflow to EQ | Y | 1 |   |   | 0 | Two stages in series are one rinse |
| Anodize | 15 | Nickel acetate seal | Bath | Batch to EQ | Y | 1 | 2800 | 24 | 67200 | Bath, discharged; followed by rinse 16 |
| Anodize | 16 | DI rinse | Rinse | Overflow to EQ | Y | 1 |   |   | 0 | One rinse |
| Anodize | Etch fume scrubber (M-6) | Wet scrubber shared by tanks 4 and 5 | Scrubber | Bleed to EQ | Y | 1 |   |   | 0 | One scrubber for the etch step |
| CC in-house | 1 | Alkaline cleaner | Bath | Pumped out by hauler | N | 0 |   |   | 0 | Hauled, never discharged: no allowance |
| CC in-house | 2 | Rinse | Rinse | Overflow to EQ | Y | 1 |   |   | 0 | One rinse |
| CC in-house | 3 | Deoxidizer | Bath | Pumped out by hauler | N | 0 |   |   | 0 | Hauled, never discharged: no allowance |
| CC in-house | 4, 5 | Two-stage counterflow rinse | Rinse | Overflow to EQ | Y | 1 |   |   | 0 | Two stages in series are one rinse |
| CC in-house | 6 | Chromate conversion coat, AK-1200 | Bath | Pumped out by hauler | N | 0 |   |   | 0 | Hauled, never discharged: no allowance |
| CC in-house | 7, 8 | Rinse, then DI rinse, counterflow | Rinse | Overflow to EQ | Y | 1 |   |   | 0 | Two stages in series are one rinse |
|   |   |   |   |   |   |   |   | Total | 123600 |   |
| Outside parts on the night shift use the same washer but are Metal Finishing (433), which is set by flow and concentration, so they need no bath or rinse count. If a hauled bath is ever sent to EQ instead, set its cell to Y and add size and dump count. The die shop bath, rinse and scrubber are … |   |   |   |   |   |   |   |   |   |   |

**Sheet: Standards**

| Standards used |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Transcribed from KPC\_standards\_tables\_467\_433\_413.pdf (desk reference, sheet 7, last checked against the CFR 11/2025) and Rules Table 5-1. |   |   |   |   |   |   |   |   |   |   |   |
| 40 CFR 467.36, Aluminum Forming, Subpart C, new sources (PSNS). Pounds per million off-pounds. USED. |   |   |   |   |   |   |   |   |   |   |   |
| Operation | Per mass of | Cr, max day | Cr, mo avg | CN, max day | CN, mo avg | Zn, max day | Zn, mo avg | TTO, max day | O&amp;G, max day | O&amp;G, mo avg | Applies here? |
| Core | aluminum extruded | 0.13 | 0.051 | 0.07 | 0.03 | 0.35 | 0.15 | 0.24 | 3.4 | 3.4 | Yes |
| Extrusion press leakage | aluminum extruded | 0.11 | 0.045 | 0.06 | 0.024 | 0.31 | 0.13 | 0.21 | 2.98 | 2.98 | No: leakage goes out with used oil |
| Direct chill casting contact cooling water | aluminum cast | 0.49 | 0.2 | 0.27 | 0.11 | 1.36 | 0.56 | 0.92 | 13.29 | 13.29 | No: no casting since 2019 |
| Press heat treatment contact cooling water | aluminum quenched | 0.76 | 0.31 | 0.41 | 0.16 | 2.08 | 0.86 | 1.41 | 20.37 | 20.37 | Yes: quenched (WQ) weight only |
| Solution heat treatment contact cooling water | aluminum quenched | 0.76 | 0.31 | 0.41 | 0.16 | 2.08 | 0.86 | 1.41 | 20.37 | 20.37 | No: no separate solution heat treatment |
| Cleaning or etching bath | aluminum cleaned or etched | 0.067 | 0.027 | 0.036 | 0.015 | 0.18 | 0.075 | 0.12 | 1.79 | 1.79 | Yes |
| Cleaning or etching rinse | aluminum cleaned or etched | 0.52 | 0.21 | 0.28 | 0.11 | 1.42 | 0.59 | 0.96 | 13.91 | 13.91 | Yes |
| Cleaning or etching scrubber | aluminum cleaned or etched | 0.72 | 0.29 | 0.39 | 0.16 | 1.97 | 0.81 | 1.34 | 19.33 | 19.33 | Yes: etch fume scrubber |
| 40 CFR 467.35, Subpart C, existing sources (PSES). Shown only to check the letter and for the Sensitivity sheet. NOT USED. |   |   |   |   |   |   |   |   |   |   |   |
| Operation | Per mass of | Cr, max day | Cr, mo avg | CN, max day | CN, mo avg | Zn, max day | Zn, mo avg | TTO, max day | O&amp;G, max day | O&amp;G, mo avg | Applies here? |
| Core | aluminum extruded | 0.15 | 0.061 | 0.098 | 0.041 | 0.49 | 0.21 | 0.23 | 6.8 | 4.08 | - |
| Extrusion press leakage | aluminum extruded | 0.65 | 0.27 | 0.43 | 0.18 | 2.16 | 0.9 | 1.02 | 29.56 | 17.74 | - |
| Direct chill casting contact cooling water | aluminum cast | 0.59 | 0.24 | 0.39 | 0.16 | 1.94 | 0.81 | 0.92 | 26.58 | 15.95 | - |
| Press heat treatment contact cooling water | aluminum quenched | 0.9 | 0.37 | 0.59 | 0.25 | 2.98 | 1.25 | 1.41 | 40.74 | 24.44 | - |
| Solution heat treatment contact cooling water | aluminum quenched | 0.9 | 0.37 | 0.59 | 0.25 | 2.98 | 1.25 | 1.41 | 40.74 | 24.44 | - |
| Cleaning or etching bath | aluminum cleaned or etched | 0.079 | 0.032 | 0.052 | 0.022 | 0.26 | 0.11 | 0.12 | 3.58 | 2.15 | - |
| Cleaning or etching rinse | aluminum cleaned or etched | 0.61 | 0.25 | 0.41 | 0.17 | 2.03 | 0.85 | 0.96 | 27.82 | 16.69 | - |
| Cleaning or etching scrubber | aluminum cleaned or etched | 0.85 | 0.35 | 0.56 | 0.23 | 2.82 | 1.18 | 1.34 | 38.66 | 23.2 | - |
| 40 CFR 433 Metal Finishing, and Commission local limits, mg/L |   |   |   |   |   |   |   |   |   |   |   |
| Pollutant |   | 433.17 PSNS max day (USED) | 433.17 PSNS mo avg (USED) | 433.15 PSES max day | 433.15 PSES mo avg | Local limit, Rule 5.4, daily max | KF-0014 daily max today | KF-0014 mo avg today |   |   |   |
| Cadmium (total) |   | 0.11 | 0.07 | 0.69 | 0.26 | 0.09 | 0.09 | 0.07 |   |   |   |
| Chromium (total) |   | 2.77 | 1.71 | 2.77 | 1.71 | 1.5 | 2.77 | 1.71 |   |   |   |
| Copper (total) |   | 3.38 | 2.07 | 3.38 | 2.07 | 1.2 | 1.2 | - |   |   |   |
| Lead (total) |   | 0.69 | 0.43 | 0.69 | 0.43 | 0.35 | 0.35 | - |   |   |   |
| Nickel (total) |   | 3.98 | 2.38 | 3.98 | 2.38 | 1.2 | 1.2 | - |   |   |   |
| Silver (total) |   | 0.43 | 0.24 | 0.43 | 0.24 | 0.24 | 0.24 | 0.24 |   |   |   |
| Zinc (total) |   | 2.61 | 1.48 | 2.61 | 1.48 | 1.5 | 2.61 | 1.48 |   |   |   |
| Cyanide (total) |   | 1.2 | 0.65 | 1.2 | 0.65 | 0.3 | 0.3 | - |   |   |   |
| TTO |   | 2.13 | - | 2.13 | - | - | 2.13 | - |   |   |   |
| Part 413 (existing job shops) is not used. The outside-parts work began in 2025 on a line built in 2011, and the plant is not an existing job shop, so Metal Finishing new-source standards apply to it. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Calc**

| Calculation |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Full precision throughout; only the last two columns of part C are rounded, to three significant figures (Rule 5.6(c)). |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Production-based allowances, 40 CFR 467.36. Allowance in lb/day = lb/day through the operation x number of operations x limit / 1,000,000 |   |   |   |   |   |   |   |   |   |   |   |   |
| Operation | Lb/day through it | Number of operations | Off-lb/day | Cr, max day | Cr, mo avg | CN, max day | CN, mo avg | Zn, max day | Zn, mo avg | TTO, max day | O&amp;G, max day | O&amp;G, mo avg |
| Core (includes die cleaning) | 83328.3 | 1 | 83328.3 | 0.0108 | 0.0042 | 0.0058 | 0.0025 | 0.0292 | 0.0125 | 0.02 | 0.2833 | 0.2833 |
| Press heat treatment contact cooling water | 30208 | 1 | 30208 | 0.023 | 0.0094 | 0.0124 | 0.0048 | 0.0628 | 0.026 | 0.0426 | 0.6153 | 0.6153 |
| Anodize baths discharged | 30986.5 | 3 | 92959.4 | 0.0062 | 0.0025 | 0.0033 | 0.0014 | 0.0167 | 0.007 | 0.0112 | 0.1664 | 0.1664 |
| Anodize rinses | 30986.5 | 5 | 154932 | 0.0806 | 0.0325 | 0.0434 | 0.017 | 0.22 | 0.0914 | 0.1487 | 2.1551 | 2.1551 |
| Anodize etch scrubber | 30986.5 | 1 | 30986.5 | 0.0223 | 0.009 | 0.0121 | 0.005 | 0.061 | 0.0251 | 0.0415 | 0.599 | 0.599 |
| Conversion coat baths discharged, own extrusions | 13928.7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Conversion coat rinses, own extrusions | 13928.7 | 3 | 41786.1 | 0.0217 | 0.0088 | 0.0117 | 0.0046 | 0.0593 | 0.0247 | 0.0401 | 0.5812 | 0.5812 |
| Total 467 allowance, lb/day |   |   |   | 0.1646 | 0.0664 | 0.0887 | 0.0353 | 0.4491 | 0.1866 | 0.3041 | 4.4004 | 4.4004 |
| B. Flows at SP-02, the clarifier effluent (EQ streams only) |   |   |   |   |   |   |   |   |   |   |   |   |
| 467 process flow | 44636.7 | gal/day |   | Combined wastestream formula, 40 CFR 403.6(e):<br>mass limit = (sum of category allowances) x (FT less FD) / (flow regulated for that pollutant)<br>concentration = mass limit / (FT x 8.34 / 1,000,000)<br>433 allowance = 433.17 concentration x 433 flow x 8.34 / 1,000,000<br>Cr, CN, Zn and TTO are … |   |   |   |   |   |   |   |   |
| 433 process flow | 2594.92 | gal/day |   |   |   |   |   |   |   |   |   |   |
| Unregulated process flow | 1135.4 | gal/day |   |   |   |   |   |   |   |   |   |   |
| Dilution flow, FD | 5961.21 | gal/day |   |   |   |   |   |   |   |   |   |   |
| Total flow, FT | 54328.2 | gal/day |   |   |   |   |   |   |   |   |   |   |
| Process flow, FT less FD | 48367 | gal/day |   |   |   |   |   |   |   |   |   |   |
| C. Limits at SP-02 |   |   |   |   |   |   |   |   |   |   |   |   |
| Pollutant and limit | 433.17, mg/L | 467 allowance, lb/day | 433 allowance, lb/day | Sum, lb/day | Regulated flow, gal/day | (FT - FD) / regulated flow | Mass limit, lb/day, unrounded | Concentration, mg/L, unrounded | MASS LIMIT, lb/day | CONC., mg/L |   |   |
| Chromium, daily maximum | 2.77 | 0.1646 | 0.0599 | 0.2246 | 47231.6 | 1.024 | 0.23 | 0.5075 | 0.23 | 0.508 |   |   |
| Chromium, monthly average | 1.71 | 0.0664 | 0.037 | 0.1034 | 47231.6 | 1.024 | 0.1059 | 0.2338 | 0.106 | 0.234 |   |   |
| Cyanide, daily maximum | 1.2 | 0.0887 | 0.026 | 0.1147 | 47231.6 | 1.024 | 0.1175 | 0.2592 | 0.117 | 0.259 |   |   |
| Cyanide, monthly average | 0.65 | 0.0353 | 0.0141 | 0.0494 | 47231.6 | 1.024 | 0.0506 | 0.1116 | 0.0506 | 0.112 |   |   |
| Zinc, daily maximum | 2.61 | 0.4491 | 0.0565 | 0.5056 | 47231.6 | 1.024 | 0.5178 | 1.1427 | 0.518 | 1.14 |   |   |
| Zinc, monthly average | 1.48 | 0.1866 | 0.032 | 0.2186 | 47231.6 | 1.024 | 0.2239 | 0.4942 | 0.224 | 0.494 |   |   |
| TTO, daily maximum | 2.13 | 0.3041 | 0.0461 | 0.3502 | 47231.6 | 1.024 | 0.3586 | 0.7915 | 0.359 | 0.792 |   |   |
| Cadmium, daily maximum | 0.11 | 0 | 0.0024 | 0.0024 | 2594.92 | 18.6391 | 0.0444 | 0.0979 | 0.0444 | 0.0979 |   |   |
| Cadmium, monthly average | 0.07 | 0 | 0.0015 | 0.0015 | 2594.92 | 18.6391 | 0.0282 | 0.0623 | 0.0282 | 0.0623 |   |   |
| Copper, daily maximum | 3.38 | 0 | 0.0731 | 0.0731 | 2594.92 | 18.6391 | 1.3634 | 3.0091 | 1.36 | 3.01 |   |   |
| Copper, monthly average | 2.07 | 0 | 0.0448 | 0.0448 | 2594.92 | 18.6391 | 0.835 | 1.8429 | 0.835 | 1.84 |   |   |
| Lead, daily maximum | 0.69 | 0 | 0.0149 | 0.0149 | 2594.92 | 18.6391 | 0.2783 | 0.6143 | 0.278 | 0.614 |   |   |
| Lead, monthly average | 0.43 | 0 | 0.0093 | 0.0093 | 2594.92 | 18.6391 | 0.1735 | 0.3828 | 0.173 | 0.383 |   |   |
| Nickel, daily maximum | 3.98 | 0 | 0.0861 | 0.0861 | 2594.92 | 18.6391 | 1.6055 | 3.5433 | 1.61 | 3.54 |   |   |
| Nickel, monthly average | 2.38 | 0 | 0.0515 | 0.0515 | 2594.92 | 18.6391 | 0.96 | 2.1189 | 0.96 | 2.12 |   |   |
| Silver, daily maximum | 0.43 | 0 | 0.0093 | 0.0093 | 2594.92 | 18.6391 | 0.1735 | 0.3828 | 0.173 | 0.383 |   |   |
| Silver, monthly average | 0.24 | 0 | 0.0052 | 0.0052 | 2594.92 | 18.6391 | 0.0968 | 0.2137 | 0.0968 | 0.214 |   |   |
| Oil &amp; grease (alternative), daily maximum | - | 4.4004 | 0 | 4.4004 | 44636.7 | 1.0836 | 4.7681 | 10.5234 | 4.77 | 10.5 |   |   |
| Oil &amp; grease (alternative), monthly average | - | 4.4004 | 0 | 4.4004 | 44636.7 | 1.0836 | 4.7681 | 10.5234 | 4.77 | 10.5 |   |   |
| Oil and grease is the 467.36 alternative to TTO for the 467 streams only. The 433 rinse has no oil and grease standard, so it counts as unregulated process water in those two rows. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Compliance**

| Where the plant stands: 2025 results against the new limits |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| 2025 samples were taken at SP-01. Nobody has sampled SP-02, so treat this as a forecast, not a finding. |   |   |   |   |   |   |   |   |   |
| A. New categorical limits, lb/day |   |   |   |   |   |   |   |   |   |
| Pollutant | Highest day 2025 | Daily max limit | Percent of limit | Days over | Highest month 2025 | Monthly avg limit | Percent of limit | Months over | Reading |
| Chromium | 0.1502 | 0.23 | 0.6532 | 0 | 0.1316 | 0.106 | 1.2419 | 5 | OVER |
| Cyanide | 0.0306 | 0.117 | 0.2617 | 0 | 0.0275 | 0.0506 | 0.543 | 0 | Meets |
| Zinc | 0.1699 | 0.518 | 0.3281 | 0 | 0.1612 | 0.224 | 0.7198 | 0 | Meets |
| Cadmium | 0.0026 | 0.0444 | 0.0588 | 0 | 0.0019 | 0.0282 | 0.0672 | 0 | Meets |
| Copper | 0.0753 | 1.36 | 0.0554 | 0 | 0.074 | 0.835 | 0.0886 | 0 | Meets |
| Lead | 0.0087 | 0.278 | 0.0315 | 0 | 0.007 | 0.173 | 0.0404 | 0 | Meets |
| Nickel | 0.4846 | 1.61 | 0.301 | 0 | 0.4806 | 0.96 | 0.5006 | 0 | Meets |
| Silver | 0.0031 | 0.173 | 0.0178 | 0 | 0.0031 | 0.0968 | 0.0317 | 0 | Meets |
| TTO | 0.0307 | 0.359 | 0.0856 | 0 | - | - | - | - | Meets |
| Oil &amp; grease (alternative to TTO) | 4.0209 | 4.77 | 0.843 | 0 | 4.0209 | 4.77 | 0.843 | 0 | Meets |
| B. Local limits at SP-01, mg/L, daily maximum |   |   |   |   |   |   |   |   |   |
| Pollutant | Highest day 2025 | Local limit | Percent of limit | Days over | Reading |   |   |   |   |
| Cadmium | 0.0044 | 0.09 | 0.0489 | 0 | Meets |   |   |   |   |
| Chromium | 0.253 | 1.5 | 0.1687 | 0 | Meets |   |   |   |   |
| Copper | 0.129 | 1.2 | 0.1075 | 0 | Meets |   |   |   |   |
| Lead | 0.015 | 0.35 | 0.0429 | 0 | Meets |   |   |   |   |
| Nickel | 0.83 | 1.2 | 0.6917 | 0 | Meets |   |   |   |   |
| Silver | 0.005 | 0.24 | 0.0208 | 0 | Meets |   |   |   |   |
| Zinc | 0.29 | 1.5 | 0.1933 | 0 | Meets |   |   |   |   |
| Cyanide | 0.052 | 0.3 | 0.1733 | 0 | Meets |   |   |   |   |
| C. Chromium, month by month, lb/day |   |   |   |   |   |   |   |   |   |
| Month | Monthly average | Limit | Percent of limit | Over? | Highest day | Daily max limit | Cut needed | Months over in the six ending here |   |
| 2025-01-01 | 0.0825 | 0.106 | 0.7782 | No | 0.0913 | 0.23 | 0 | - |   |
| 2025-02-01 | 0.0929 | 0.106 | 0.8767 | No | 0.1 | 0.23 | 0 | - |   |
| 2025-03-01 | 0.1228 | 0.106 | 1.1584 | Yes | 0.138 | 0.23 | 0.1368 | - |   |
| 2025-04-01 | 0.0964 | 0.106 | 0.9096 | No | 0.107 | 0.23 | 0 | - |   |
| 2025-05-01 | 0.0869 | 0.106 | 0.8203 | No | 0.0944 | 0.23 | 0 | - |   |
| 2025-06-01 | 0.1272 | 0.106 | 1.1997 | Yes | 0.1466 | 0.23 | 0.1665 | 2 |   |
| 2025-07-01 | 0.0937 | 0.106 | 0.8839 | No | 0.1008 | 0.23 | 0 | 2 |   |
| 2025-08-01 | 0.1235 | 0.106 | 1.165 | Yes | 0.1333 | 0.23 | 0.1416 | 3 |   |
| 2025-09-01 | 0.1316 | 0.106 | 1.2419 | Yes | 0.1502 | 0.23 | 0.1948 | 3 |   |
| 2025-10-01 | 0.0951 | 0.106 | 0.8974 | No | 0.1098 | 0.23 | 0 | 3 |   |
| 2025-11-01 | 0.1226 | 0.106 | 1.1566 | Yes | 0.1376 | 0.23 | 0.1354 | 4 |   |
| 2025-12-01 | 0.0846 | 0.106 | 0.7984 | No | 0.0923 | 0.23 | 0 | 3 |   |
| 2025 mean of all samples | 0.105 | 0.106 | 0.9905 |   |   |   |   |   |   |
| Most chromium RO reject and CT-2 could add at SP-01, lb/day (at the 0.005 mg/L reporting limit) |   |   |   |   |   | 0.0007 |   |   |   |

(1 chart on this sheet)

**Sheet: Letter check**

| Check of the press figures and quantities in the February 4, 2026 letter |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| A. The press allowance: the letter, our rebuild of it, and the figure on the right basis (467 allowance, lb/day, before the combined formula) |   |   |   |   |   |   |
|   | Chromium, max day | Chromium, mo avg | Zinc, max day | Zinc, mo avg | Cyanide, max day | Cyanide, mo avg |
| Letter, total for core + quench, as printed | 0.1995 | 0.0819 | 0.6593 | 0.2774 | 0.1307 | 0.0553 |
| Rebuilt: 190,000 lb/day, all quenched, existing-source table | 0.1995 | 0.0819 | 0.6593 | 0.2774 | 0.1307 | 0.0553 |
| Right basis: 2025 average, quenched pounds only, new-source table | 0.0338 | 0.0136 | 0.092 | 0.0385 | 0.0182 | 0.0073 |
| Letter divided by right basis | 5.904 | 6.0158 | 7.1665 | 7.2093 | 7.1741 | 7.5411 |
| Rated capacity in the letter, lb/day | 190000 |   |   |   |   |   |
| Actual 2025 average, lb/day, and as a share of rated | 83328.3 | 0.4386 |   |   |   |   |
| B. Cooling tower and RO quantities |   |   |   |   |   |   |
|   | Makeup, gal/day | Blowdown or reject, gal/day | Cycles | Zinc, mg/L, 01/15/2026 | Letter |   |
| CT-1 | 21977 | 5530.17 | 3.974 | 0.11 | Towers: "roughly 53,000" makeup |   |
| CT-2 | 30882.3 | 6126.7 | 5.0406 | 0.18 | "3.4 mg/L zinc" in 2023 |   |
| Both towers | 52859.3 | 11656.9 |   |   |   |   |
| RO reject |   | 9836.09 |   | 0.02 | "another 10,000" |   |
| The 2023 zinc sample predates March 12, 2024, when CT-2 was drained and changed from a zinc treatment (AG-Z20) to an all-organic one (AG-450). |   |   |   |   |   |   |
| C. Cyanide waiver test, 40 CFR 467.03(a): both must be true |   |   |   |   |   |   |
| First sample of the year, mg/L (01/10/2025); must be under 0.07 | 0.031 | Met |   |   |   |   |
| Owner certifies cyanide is not and will not be used; AK-1200 is 10-20% potassium ferricyanide | 800 lb on hand | Not met |   |   |   |   |
| Total cyanide in washer stage 7 rinse, mg/L (01/15/2026) | 0.44 | Rerun 0.46 |   |   |   |   |

**Sheet: Sensitivity**

| What each judgment call is worth |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each row changes one thing and leaves the rest alone. Lb/day. Live: rows follow the Inputs sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Extruded lb/day | Quenched lb/day | Bath off-lb | Rinse off-lb | Scrubber off-lb | 433 flow | 433 flow for cyanide | Regulated flow | FT less FD | 467 table (36 new, 35 existing) | Cr max | Cr avg | CN max | CN avg | Zn max |
| Recommended basis | 83328.3 | 30208 | 92959.4 | 196718 | 30986.5 | 2594.92 | 2594.92 | 47231.6 | 48367 | 36 | 0.23 | 0.106 | 0.117 | 0.0506 | 0.518 |
| Our calls, the other way |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hauled baths also given an allowance | 83328.3 | 30208 | 196718 | 196718 | 30986.5 | 2594.92 | 2594.92 | 47231.6 | 48367 | 36 | 0.237 | 0.109 | 0.121 | 0.0522 | 0.537 |
| Wash bay read as core maintenance water, or as dilution | 83328.3 | 30208 | 92959.4 | 196718 | 30986.5 | 2594.92 | 2594.92 | 47231.6 | 47231.6 | 36 | 0.225 | 0.103 | 0.115 | 0.0494 | 0.506 |
| Total flow taken from M-11 instead of the sum of streams | 83328.3 | 30208 | 92959.4 | 196718 | 30986.5 | 2594.92 | 2594.92 | 47231.6 | 48546.9 | 36 | 0.231 | 0.106 | 0.118 | 0.0508 | 0.52 |
| Cyanide on one third of the outside-parts rinse (stage 7-8 only) | 83328.3 | 30208 | 92959.4 | 196718 | 30986.5 | 2594.92 | 864.973 | 47231.6 | 48367 | 36 | 0.23 | 0.106 | 0.0997 | 0.041 | 0.518 |
| No outside-parts work at all | 83328.3 | 30208 | 92959.4 | 196718 | 30986.5 | 0 | 0 | 44636.7 | 45772.1 | 36 | 0.169 | 0.0681 | 0.091 | 0.0362 | 0.461 |
| The letter's requests, one at a time |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Existing-source table for the 467 operations | 83328.3 | 30208 | 92959.4 | 196718 | 30986.5 | 2594.92 | 2594.92 | 47231.6 | 48367 | 35 | 0.259 | 0.119 | 0.159 | 0.0693 | 0.715 |
| Presses at rated 190,000 lb/day, same quenched share | 190000 | 68878.4 | 92959.4 | 196718 | 30986.5 | 2594.92 | 2594.92 | 47231.6 | 48367 | 36 | 0.274 | 0.124 | 0.141 | 0.0602 | 0.638 |
| All press production treated as quenched | 83328.3 | 83328.3 | 92959.4 | 196718 | 30986.5 | 2594.92 | 2594.92 | 47231.6 | 48367 | 36 | 0.271 | 0.123 | 0.14 | 0.0593 | 0.631 |
| Red figures are what changed in that row. The chromium finding holds under every one of our own calls, and also on the existing-source table. Only inflated production figures shrink it. The months count is left out where the outside work is removed, because the 2025 samples include that work. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Checks**

| Checks on the data |   |   |   |   |
|---|---|---|---|---|
| Check | This side | That side | Difference | What it tells you |
| Streams to EQ added up, against clarifier meter M-11, gal/day | 54328.2 | 54508.1 | -0.0033 | Every stream is accounted for and the units are right |
| RO reject + CT-2 bleed, against M-13 less M-11, gal/day | 15962.8 | 16092.7 | -0.0081 | Confirms the dye test: both join below the clarifier |
| CC washer register: gallons by shift, against first-to-last register | 2767440 | 2767440 | 0 | No gaps or overlaps between shifts |
| Off-press lb in Days sheet, against press log total | 33078862 | 33078862 | 0 | No press run missed |
| Anodize lb in Days sheet, against load sheet total | 10381409 | 10381409 | 0 | No load missed |
| CC lb in Days sheet, against washer log total | 6107869 | 6107869 | 0 | No shift missed |
| Limits sheet and Sensitivity base row agree: chromium monthly average | 0.106 | 0.106 | 0 | Two separate formula paths, same answer |
| The first two checks compare the records as they stand. They will show a difference while you are testing a changed flow in Inputs. |   |   |   |   |
| Section references to confirm before signature |   |   |   |   |
| Desk reference sheet 7 carries only the numeric tables. These references come from working knowledge of the CFR and were not looked up for this file: |   |   |   |   |
| - 40 CFR 403.3: new source means construction began after the proposed standard. Proposal dates: Aluminum Forming, November 22, 1982; Metal Finishing, August 31, 1982. |   |   |   |   |
| - 40 CFR 403.6(b): new sources must meet the standard within 90 days of starting to discharge. |   |   |   |   |
| - 40 CFR 403.6(c): equivalent limits use long-term average production, not design capacity; notice of a production change. |   |   |   |   |
| - 40 CFR 403.6(d) and (e): dilution prohibition, mass limits, combined wastestream formula and its definitions of regulated, unregulated and dilution flow. |   |   |   |   |
| - 40 CFR 403.8(f)(2): significant noncompliance (66 percent and 33 percent tests over six months). |   |   |   |   |
| - 40 CFR 403.12(j): notice of changed discharge. |   |   |   |   |
| - 40 CFR 433.12: TTO certification; cyanide sampled before dilution, or the limit adjusted. |   |   |   |   |
| - 40 CFR 467.02 and 467.31: off-pound, cleaning or etching (including anodizing and conversion coating of the plant's own forming work), and what the core covers. |   |   |   |   |
| - 40 CFR 467.03: cyanide waiver conditions; oil and grease as the alternative to TTO. |   |   |   |   |

**Sheet: 2025 samples**

| 2025 sampling in concentration and in mass |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mass = mg/L x flume flow that day x 8.34 / 1,000,000. Pounds do not change when clean water joins, so flume mass is a fair stand-in for mass at SP-02. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Chromium, total | Cyanide, total | Zinc, total | Cadmium, total | Copper, total | Lead, total | Nickel, total | Silver, total | Total toxic organics (sum &gt;0.01 mg/L) | Oil &amp; grease (HEM) |   |   |   |   |
| A. Every sample |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | mg/L at SP-01 | mg/L at SP-01 | mg/L at SP-01 | mg/L at SP-01 | mg/L at SP-01 | mg/L at SP-01 | mg/L at SP-01 | mg/L at SP-01 | mg/L at SP-01 | mg/L at SP-01 | lb/day | lb/day | lb/day | lb/day |
| Date | Flume flow, gal | Chromium | Cyanide | Zinc | Cadmium | Copper | Lead | Nickel | Silver | TTO | Oil &amp; grease | Chromium | Cyanide | Zinc | Cadmium |
| 2025-01-10 | 66400 | 0.133 | 0.031 | 0.163 | 0.002 | 0.048 | 0.011 | 0.74 | 0.005 |   | 6 | 0.0737 | 0.0172 | 0.0903 | 0.0011 |
| 2025-01-24 | 67600 | 0.162 | 0.024 | 0.215 | 0.002 | 0.111 | 0.014 | 0.545 | 0.005 |   |   | 0.0913 | 0.0135 | 0.1212 | 0.0011 |
| 2025-02-07 | 70500 | 0.17 | 0.052 | 0.179 | 0.002 | 0.076 | 0.005 | 0.463 | 0.005 |   |   | 0.1 | 0.0306 | 0.1052 | 0.0012 |
| 2025-02-21 | 69600 | 0.148 | 0.042 | 0.283 | 0.002 | 0.082 | 0.005 | 0.512 | 0.005 |   |   | 0.0859 | 0.0244 | 0.1643 | 0.0012 |
| 2025-03-07 | 72900 | 0.227 | 0.021 | 0.265 | 0.002 | 0.043 | 0.005 | 0.649 | 0.005 |   |   | 0.138 | 0.0128 | 0.1611 | 0.0012 |
| 2025-03-24 | 70100 | 0.184 | 0.051 | 0.276 | 0.002 | 0.074 | 0.005 | 0.622 | 0.005 |   |   | 0.1076 | 0.0298 | 0.1614 | 0.0012 |
| 2025-04-07 | 70900 | 0.181 | 0.043 | 0.234 | 0.002 | 0.123 | 0.005 | 0.806 | 0.005 | 0.052 | 6.8 | 0.107 | 0.0254 | 0.1384 | 0.0012 |
| 2025-04-23 | 70000 | 0.147 | 0.029 | 0.273 | 0.002 | 0.129 | 0.005 | 0.83 | 0.005 |   |   | 0.0858 | 0.0169 | 0.1594 | 0.0012 |
| 2025-05-07 | 73300 | 0.13 | 0.032 | 0.18 | 0.002 | 0.066 | 0.005 | 0.479 | 0.005 |   |   | 0.0795 | 0.0196 | 0.11 | 0.0012 |
| 2025-05-22 | 74000 | 0.153 | 0.044 | 0.27 | 0.004 | 0.056 | 0.005 | 0.609 | 0.005 |   |   | 0.0944 | 0.0272 | 0.1666 | 0.0025 |
| 2025-06-06 | 69800 | 0.185 | 0.033 | 0.204 | 0.002 | 0.068 | 0.012 | 0.745 | 0.005 |   |   | 0.1077 | 0.0192 | 0.1188 | 0.0012 |
| 2025-06-23 | 70900 | 0.248 | 0.048 | 0.168 | 0.002 | 0.066 | 0.009 | 0.651 | 0.005 |   |   | 0.1466 | 0.0284 | 0.0993 | 0.0012 |
| 2025-07-14 | 71100 | 0.17 | 0.029 | 0.177 | 0.002 | 0.101 | 0.012 | 0.746 | 0.005 |   | 5.2 | 0.1008 | 0.0172 | 0.105 | 0.0012 |
| 2025-07-25 | 73100 | 0.142 | 0.043 | 0.242 | 0.0026 | 0.1 | 0.005 | 0.716 | 0.005 |   |   | 0.0866 | 0.0262 | 0.1475 | 0.0016 |
| 2025-08-07 | 72000 | 0.222 | 0.051 | 0.283 | 0.002 | 0.085 | 0.005 | 0.669 | 0.005 |   |   | 0.1333 | 0.0306 | 0.1699 | 0.0012 |
| 2025-08-22 | 72500 | 0.188 | 0.039 | 0.224 | 0.002 | 0.058 | 0.013 | 0.647 | 0.005 |   |   | 0.1137 | 0.0236 | 0.1354 | 0.0012 |
| 2025-09-08 | 71200 | 0.253 | 0.051 | 0.192 | 0.0044 | 0.047 | 0.005 | 0.483 | 0.005 |   |   | 0.1502 | 0.0303 | 0.114 | 0.0026 |
| 2025-09-23 | 70600 | 0.192 | 0.029 | 0.187 | 0.002 | 0.049 | 0.0096 | 0.776 | 0.005 |   |   | 0.1131 | 0.0171 | 0.1101 | 0.0012 |
| 2025-10-07 | 70400 | 0.187 | 0.037 | 0.188 | 0.002 | 0.126 | 0.005 | 0.56 | 0.005 | 0.038 | 6.7 | 0.1098 | 0.0217 | 0.1104 | 0.0012 |
| 2025-10-23 | 69900 | 0.138 | 0.036 | 0.29 | 0.002 | 0.122 | 0.015 | 0.673 | 0.005 |   |   | 0.0804 | 0.021 | 0.1691 | 0.0012 |
| 2025-11-06 | 72100 | 0.179 | 0.038 | 0.173 | 0.002 | 0.088 | 0.011 | 0.626 | 0.005 |   |   | 0.1076 | 0.0228 | 0.104 | 0.0012 |
| 2025-11-19 | 69600 | 0.237 | 0.044 | 0.158 | 0.002 | 0.09 | 0.005 | 0.795 | 0.005 |   |   | 0.1376 | 0.0255 | 0.0917 | 0.0012 |
| 2025-12-04 | 65900 | 0.14 | 0.04 | 0.248 | 0.002 | 0.09 | 0.005 | 0.684 | 0.005 |   |   | 0.0769 | 0.022 | 0.1363 | 0.0011 |
| 2025-12-18 | 67500 | 0.164 | 0.035 | 0.155 | 0.002 | 0.051 | 0.005 | 0.678 | 0.005 |   |   | 0.0923 | 0.0197 | 0.0873 | 0.0011 |
| B. Monthly averages (mean of the days sampled) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Samples | Chromium | Cyanide | Zinc | Cadmium | Copper | Lead | Nickel | Silver | TTO | Oil &amp; grease | Chromium | Cyanide | Zinc | Cadmium |
| 2025-01-01 | 2 | 0.1475 | 0.0275 | 0.189 | 0.002 | 0.0795 | 0.0125 | 0.6425 | 0.005 |   | 6 | 0.0825 | 0.0153 | 0.1057 | 0.0011 |
| 2025-02-01 | 2 | 0.159 | 0.047 | 0.231 | 0.002 | 0.079 | 0.005 | 0.4875 | 0.005 |   |   | 0.0929 | 0.0275 | 0.1348 | 0.0012 |
| 2025-03-01 | 2 | 0.2055 | 0.036 | 0.2705 | 0.002 | 0.0585 | 0.005 | 0.6355 | 0.005 |   |   | 0.1228 | 0.0213 | 0.1612 | 0.0012 |
| 2025-04-01 | 2 | 0.164 | 0.036 | 0.2535 | 0.002 | 0.126 | 0.005 | 0.818 | 0.005 | 0.052 | 6.8 | 0.0964 | 0.0212 | 0.1489 | 0.0012 |
| 2025-05-01 | 2 | 0.1415 | 0.038 | 0.225 | 0.003 | 0.061 | 0.005 | 0.544 | 0.005 |   |   | 0.0869 | 0.0234 | 0.1383 | 0.0018 |
| 2025-06-01 | 2 | 0.2165 | 0.0405 | 0.186 | 0.002 | 0.067 | 0.0105 | 0.698 | 0.005 |   |   | 0.1272 | 0.0238 | 0.109 | 0.0012 |
| 2025-07-01 | 2 | 0.156 | 0.036 | 0.2095 | 0.0023 | 0.1005 | 0.0085 | 0.731 | 0.005 |   | 5.2 | 0.0937 | 0.0217 | 0.1262 | 0.0014 |
| 2025-08-01 | 2 | 0.205 | 0.045 | 0.2535 | 0.002 | 0.0715 | 0.009 | 0.658 | 0.005 |   |   | 0.1235 | 0.0271 | 0.1527 | 0.0012 |
| 2025-09-01 | 2 | 0.2225 | 0.04 | 0.1895 | 0.0032 | 0.048 | 0.0073 | 0.6295 | 0.005 |   |   | 0.1316 | 0.0237 | 0.1121 | 0.0019 |
| 2025-10-01 | 2 | 0.1625 | 0.0365 | 0.239 | 0.002 | 0.124 | 0.01 | 0.6165 | 0.005 | 0.038 | 6.7 | 0.0951 | 0.0214 | 0.1397 | 0.0012 |
| 2025-11-01 | 2 | 0.208 | 0.041 | 0.1655 | 0.002 | 0.089 | 0.008 | 0.7105 | 0.005 |   |   | 0.1226 | 0.0242 | 0.0979 | 0.0012 |
| 2025-12-01 | 2 | 0.152 | 0.0375 | 0.2015 | 0.002 | 0.0705 | 0.005 | 0.681 | 0.005 |   |   | 0.0846 | 0.0208 | 0.1118 | 0.0011 |

… (more columns in the original file)

**Sheet: Meters**

| Meter readings, tower and boiler blowdown |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Readings from OBE\_water\_meters\_Jul2024-Dec2025.xlsx. Conductivity from TriCounty\_water\_service\_summary\_2025.pdf. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Month-end registers, as read |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Read date | M-1 | M-3 | M-4 | M-5 | M-6 | M-7 | M-8 | M-9 | M-10 | M-11 | M-12 | M-13 | M-14 |   |   |
| Reads | City water master (vault, Distillery Rd) | CT-1 makeup | Anodize line rinse overflow header to EQ | Die shop drain sump pump to EQ | Anodize etch-tank fume scrubber blowdown to EQ | CT-2 makeup | Boiler makeup (softened) | RO skid feed | RO skid permeate to DI storage | Clarifier effluent magmeter | Maintenance wash bay sump pump to EQ | Final flume totalizer (SP-01) | Air compressor aftercooler, once-through, to EQ |   |   |
| Register unit | ccf | gal x 100 | cu ft x 10 | gal | gal | gal x 100 | gal | gal x 10 | gal x 10 | gal x 100 | gal | gal x 1000 | gal |   |   |
| Gallons per count | 748.052 | 100 | 74.8052 | 1 | 1 | 100 | 1 | 10 | 10 | 100 | 1 | 1000 | 1 |   |   |
| 2024-06-30 | 88120 | 402210 | 611930 | 1290440 | 2207310 | 377140 | 846020 | 931870 | 1204410 | 716300 | 318870 | 21406 | 1533900 |   |   |
| 2024-07-31 | 90405 | 405741 | 615790 | 1333057 | 2270354 | 382123 | 944906 | 967100 | 1227509 | 723128 | 337302 | 22318 | 1571823 |   |   |
| 2024-08-31 | 93546 | 410075 | 621223 | 1389885 | 2358432 | 389103 | 1078351 | 1015848 | 1260024 | 732526 | 362188 | 23558 | 1625407 |   |   |
| 2024-09-30 | 96639 | 415271 | 626201 | 1444636 | 2440365 | 395623 | 1213672 | 1061140 | 1289814 | 741501 | 385701 | 24748 | 1676420 |   |   |
| 2024-10-31 | 100024 | 420537 | 631894 | 1506143 | 2534919 | 402984 | 1365397 | 1111705 | 1323881 | 751678 | 413622 | 26078 | 1732701 |   |   |
| 2024-11-30 | 102812 | 424993 | 636415 | 1555055 | 2608321 | 409049 | 1487136 | 1152683 | 1350941 | 759770 | 435714 | 27148 | 1779215 |   |   |
| 2024-12-31 | 105187 | 427964 | 640483 | 1601450 | 2675281 | 414543 | 1599448 | 1189596 | 1375286 | 766925 | 455556 | 28095 | 1822325 |   |   |
| 2025-01-31 | 108213 | 431790 | 646356 | 1652346 | 2768796 | 420599 | 1718876 | 1242396 | 1410430 | 776772 | 477355 | 29374 | 1868485 |   |   |
| 2025-02-28 | 111410 | 436346 | 652766 | 1704961 | 2872914 | 426720 | 1843954 | 1299976 | 1448790 | 787498 | 499750 | 30764 | 1916428 |   |   |
| 2025-03-31 | 114953 | 440954 | 660118 | 1762486 | 2990430 | 433429 | 1978671 | 1365513 | 1492790 | 799623 | 524206 | 32334 | 1970557 |   |   |
| 2025-04-30 | 118545 | 445483 | 667544 | 1818222 | 3108908 | 440377 | 2119535 | 1432962 | 1537225 | 811716 | 549232 | 33905 | 2024618 |   |   |
| 2025-05-31 | 122064 | 450430 | 674784 | 1874261 | 3225985 | 446926 | 2247236 | 36161 | 1580556 | 823697 | 573386 | 35468 | 2076067 |   |   |
| 2025-06-30 | 125675 | 455418 | 682007 | 1931688 | 3346163 | 453700 | 2388634 | 100611 | 1623782 | 835815 | 599076 | 37035 | 2129876 |   |   |
| 2025-07-31 | 128511 | 459565 | 687675 | 1976579 | 3438226 | 458970 | 2491996 | 151668 | 1657700 | 845359 | 618227 | 38265 | 2171480 |   |   |
| 2025-08-31 | 131944 | 464122 | 694780 | 2031025 | 3554057 | 465255 | 2622550 | 215017 | 1700219 | 857105 | 641864 | 39766 | 2222749 |   |   |
| 2025-09-30 | 135531 | 469045 | 701963 | 2087286 | 3673164 | 471934 | 2760648 | 280453 | 1743204 | 868970 | 666086 | 41313 | 2276553 |   |   |
| 2025-10-31 | 139508 | 474335 | 710022 | 2152058 | 3802730 | 479679 | 2921020 | 352437 | 1791433 | 882407 | 695574 | 43055 | 2334508 |   |   |
| 2025-11-30 | 142465 | 478711 | 715911 | 2197571 | 3897333 | 485207 | 3031375 | 405116 | 1826674 | 892323 | 716149 | 44337 | 2378518 |   |   |
| 2025-12-31 | 145436 | 482467 | 721717 | 2247337 | 3992735 | 491131 | 3151407 | 457120 | 1861423 | 902105 | 737134 | 45604 | 2422567 |   |   |
| M-9 replaced 05/14/2025 | Old register pulled at |   | 1462548 | New meter set at |   | 0 |   |   |   |   |   |   |   | Gal per softener regen | 1060 |
| B. Gallons used each month |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month ending | In period? | M-1 | M-3 | M-4 | M-5 | M-6 | M-7 | M-8 | M-9 | M-10 | M-11 | M-12 | M-13 | M-14 | Softener regens |
| 2024-07-31 | 0 | 1,709,298.82 | 353100 | 288748 | 42617 | 63044 | 498300 | 98886 | 352300 | 230990 | 682800 | 18432 | 912000 | 37923 | 44 |
| 2024-08-31 | 0 | 2,349,631.33 | 433400 | 406417 | 56828 | 88078 | 698000 | 133445 | 487480 | 325150 | 939800 | 24886 | 1240000 | 53584 | 60 |
| 2024-09-30 | 0 | 2,313,724.84 | 519600 | 372380 | 54751 | 81933 | 652000 | 135321 | 452920 | 297900 | 897500 | 23513 | 1190000 | 51013 | 57 |
| 2024-10-31 | 0 | 2,532,156.02 | 526600 | 425866 | 61507 | 94554 | 736100 | 151725 | 505650 | 340670 | 1017700 | 27921 | 1330000 | 56281 | 66 |
| 2024-11-30 | 0 | 2,085,568.98 | 445600 | 338194 | 48912 | 73402 | 606500 | 121739 | 409780 | 270600 | 809200 | 22092 | 1070000 | 46514 | 51 |
| 2024-12-31 | 0 | 1,776,623.50 | 297100 | 304308 | 46395 | 66960 | 549400 | 112312 | 369130 | 243450 | 715500 | 19842 | 947000 | 43110 | 48 |
| 2025-01-31 | 1 | 2,263,605.35 | 382600 | 439331 | 50896 | 93515 | 605600 | 119428 | 528000 | 351440 | 984700 | 21799 | 1279000 | 46160 | 52 |
| 2025-02-28 | 1 | 2,391,522.24 | 455600 | 479501 | 52615 | 104118 | 612100 | 125078 | 575800 | 383600 | 1072600 | 22395 | 1390000 | 47943 | 54 |
| 2025-03-31 | 1 | 2,650,348.24 | 460800 | 549968 | 57525 | 117516 | 670900 | 134717 | 655370 | 440000 | 1212500 | 24456 | 1570000 | 54129 | 62 |
| 2025-04-30 | 1 | 2,687,002.78 | 452900 | 555503 | 55736 | 118478 | 694800 | 140864 | 674490 | 444350 | 1209300 | 25026 | 1571000 | 54061 | 59 |
| 2025-05-31 | 1 | 2,632,394.99 | 494700 | 541590 | 56039 | 117077 | 654900 | 127701 | 657470 | 433310 | 1198100 | 24154 | 1563000 | 51449 | 58 |
| 2025-06-30 | 1 | 2,701,215.77 | 498800 | 540318 | 57427 | 120178 | 677400 | 141398 | 644500 | 432260 | 1211800 | 25690 | 1567000 | 53809 | 62 |
| 2025-07-31 | 1 | 2,121,475.47 | 414700 | 423996 | 44891 | 92063 | 527000 | 103362 | 510570 | 339180 | 954400 | 19151 | 1230000 | 41604 | 47 |
| 2025-08-31 | 1 | 2,568,062.52 | 455700 | 531491 | 54446 | 115831 | 628500 | 130554 | 633490 | 425190 | 1174600 | 23637 | 1501000 | 51269 | 58 |
| 2025-09-30 | 1 | 2,683,262.52 | 492300 | 537326 | 56261 | 119107 | 667900 | 138098 | 654360 | 429850 | 1186500 | 24222 | 1547000 | 53804 | 59 |
| 2025-10-31 | 1 | 2,975,002.80 | 529000 | 602855 | 64772 | 129566 | 774500 | 160372 | 719840 | 482290 | 1343700 | 29488 | 1742000 | 57955 | 68 |
| 2025-11-30 | 1 | 2,211,989.76 | 437600 | 440528 | 45513 | 94603 | 552800 | 110355 | 526790 | 352410 | 991600 | 20575 | 1282000 | 44010 | 50 |
| 2025-12-31 | 1 | 2,222,462.49 | 375600 | 434319 | 49766 | 95402 | 592400 | 120032 | 520040 | 347490 | 978200 | 20985 | 1267000 | 44049 | 53 |
| C. Blowdown = makeup x (makeup conductivity / basin conductivity). Drift is negligible and there were no leaks, per Tri-County. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month ending | In period? | Makeup, uS/cm | CT-1 basin | CT-2 basin | Boiler water | CT-1 cycles | CT-2 cycles | Boiler cycles | CT-1 bleed, gal | CT-2 bleed, gal | Boiler blowdown, gal | RO reject, gal (M-9 less M-10) |   |   |   |
| 2024-07-31 | 0 | 338 | 1390 | 1635 | 3350 | 4.1124 | 4.8373 | 9.9112 | 85861.7 | 103012 | 9977.15 | 121310 |   |   |   |
| 2024-08-31 | 0 | 331 | 1295 | 1650 | 3430 | 3.9124 | 4.9849 | 10.3625 | 110776 | 140023 | 12877.6 | 162330 |   |   |   |
| 2024-09-30 | 0 | 342 | 1405 | 1715 | 3380 | 4.1082 | 5.0146 | 9.883 | 126479 | 130020 | 13692.2 | 155020 |   |   |   |
| 2024-10-31 | 0 | 355 | 1410 | 1785 | 3560 | 3.9718 | 5.0282 | 10.0282 | 132584 | 146395 | 15129.9 | 164980 |   |   |   |
| 2024-11-30 | 0 | 322 | 1260 | 1600 | 3340 | 3.913 | 4.9689 | 10.3727 | 113876 | 122058 | 11736.5 | 139180 |   |   |   |
| 2024-12-31 | 0 | 342 | 1390 | 1745 | 3510 | 4.0643 | 5.1023 | 10.2632 | 73099.4 | 107676 | 10943.2 | 125680 |   |   |   |
| 2025-01-31 | 1 | 338 | 1320 | 1735 | 3480 | 3.9053 | 5.1331 | 10.2959 | 97968.8 | 117979 | 11599.6 | 176560 |   |   |   |
| 2025-02-28 | 1 | 342 | 1390 | 1775 | 3300 | 4.0643 | 5.1901 | 9.6491 | 112097 | 117937 | 12962.6 | 192200 |   |   |   |
| 2025-03-31 | 1 | 347 | 1335 | 1730 | 3590 | 3.8473 | 4.9856 | 10.3458 | 119773 | 134568 | 13021.4 | 215370 |   |   |   |
| 2025-04-30 | 1 | 338 | 1325 | 1730 | 3260 | 3.9201 | 5.1183 | 9.645 | 115532 | 135747 | 14604.9 | 230140 |   |   |   |
| 2025-05-31 | 1 | 338 | 1295 | 1680 | 3370 | 3.8314 | 4.9704 | 9.9704 | 129119 | 131760 | 12808 | 224160 |   |   |   |

… (7 more rows and more columns in the original file)

… (6 more sheets in the original file: Days, Press log, Anodize log, CC log, SP-01 data, Side streams)

## OBE\_KF-0014\_statement\_of\_basis.docx

[Open the file](output/OBE_KF-0014_statement_of_basis.docx) · Word document, 91 KB

**To:** Winona Stewart, Pretreatment Coordinator, Kings Ferry Water & Sewer Commission  
**From:** Tariq Schultz, Kentuckiana Pretreatment Circuit  
**Date:** February 24, 2026  
**Workbook:** OBE_KF-0014_limits_workbook.xlsx

#### 1. The short answer

Ohio Bend is an aluminum forming plant and a new source under federal rules. Its limits belong under 40 CFR 467.36, with a share for Metal Finishing (433.17) because of the outside customers' parts it has coated at night since January 2025. The Metal Finishing concentrations in today's permit do not fit the plant.

**We recommend** enforcing the categorical limits in pounds per day at a new sampling point, SP-02, at the clarifier effluent. Your local limits stay enforceable in mg/L at the flume, SP-01. Both take effect with the permit on April 1, 2026.

**Going by 2025 sampling, the plant meets every new limit but one.** Its chromium monthly average would have been over 0.106 lb/day in five of twelve months, by as much as 24 percent. We recommend a consent order with a schedule for chromium, signed with the permit, and no phase-in within the permit itself.

#### 2. Limits for the permit

**Table 1. Effluent limitations**

| **Pollutant (total)**            | **SP-02, lb/day (enforceable)** |                     | **SP-02, mg/L (for information)** |                     | **SP-01, mg/L (enforceable)**     |
|----------------------------------|---------------------------------|---------------------|-----------------------------------|---------------------|-----------------------------------|
|                                  | **Daily maximum**               | **Monthly average** | **Daily maximum**                 | **Monthly average** | **Daily maximum**                 |
| **Chromium**                     | **0.230**                       | **0.106**           | 0.508                             | 0.234               | **1.50**                          |
| **Cyanide**                      | **0.117**                       | **0.0506**          | 0.259                             | 0.112               | **0.30**                          |
| **Zinc**                         | **0.518**                       | **0.224**           | 1.14                              | 0.494               | **1.50**                          |
| **Cadmium**                      | **0.0444**                      | **0.0282**          | 0.0979                            | 0.0623              | **0.09**                          |
| **Copper**                       | **1.36**                        | **0.835**           | 3.01                              | 1.84                | **1.20**                          |
| **Lead**                         | **0.278**                       | **0.173**           | 0.614                             | 0.383               | **0.35**                          |
| **Nickel**                       | **1.61**                        | **0.960**           | 3.54                              | 2.12                | **1.20**                          |
| **Silver**                       | **0.173**                       | **0.0968**          | 0.383                             | 0.214               | **0.24**                          |
| **TTO ¹**                        | **0.359**                       | **–**               | 0.792                             | –                   | **–**                             |
| **Oil & grease (alternative) ¹** | **4.77**                        | **4.77**            | 10.5                              | 10.5                | **–**                             |
| **pH**                           | **–**                           | **–**               | –                                 | –                   | **6.0 to 10.0 s.u. at all times** |

SP-02: clarifier effluent tap beside meter M-11. SP-01: final flume at manhole 14-207. Daily mass = result in mg/L x that day's M-11 gallons x 8.34 / 1,000,000. Monthly average = mean of all daily masses measured in the month. Samples are 24-hour composites; cyanide, TTO and oil and grease are grabs.  
¹ Oil and grease applies only if the permittee elects it in place of TTO testing for its aluminum forming water.

#### 3. Where each limit applies, and in what form

**SP-02 for the categorical limits.** Anthony's dye test showed that the RO reject and the CT-2 bleed now drop into the flume box, just above the SP-01 strainer. Together they add about 16,000 gallons of nearly clean water a day, 23 percent of the flume flow, after treatment is finished. SP-02 sees the treated process water before that happens.

**Pounds per day as the enforceable form.** The aluminum forming standards are written as pounds per million pounds of metal. A mass limit cannot be met by adding water, and M-11 gives the flow needed to figure it. The mg/L figures hold only at the average flow of 54,328 gal/day, so they are for information. At the flume, the same chromium limit would read 0.39 mg/L instead of 0.508 because of the added water. The five metals regulated only under 433 start as concentrations. We put them in pounds too, so one rule covers SP-02.

**Local limits stay separate.** Section 5.4 applies at the sewer connection and in addition to federal standards, so the plant must meet both. Compared in pounds, the categorical daily maximum is tighter for chromium, cyanide, zinc and cadmium. The local limit is tighter for copper, lead, nickel and silver. Local limits have no monthly average, so those are all categorical. KF-0014 still shows chromium at 2.77 and zinc at 2.61 mg/L at SP-01. Your May 2024 Rules set 1.50 for each, and that is what the new permit should carry.

#### 4. How the limits were figured

**Which rules.** Ground was broken in September 1996. The aluminum forming standards were proposed in November 1982 and metal finishing in August 1982, so every line here is a new source. Anodizing and conversion coating of the plant's own extrusions count as aluminum forming "cleaning or etching." Coating of outside parts, which are not formed here, is metal finishing. Part 413 does not apply, because it covers only job shops that existed in 1982.

**Which year.** Calendar 2025, under Rule 5.6(a). Press 1 retired December 20, 2024 and the outside work began in January, so 2025 is the first full year of the plant as it runs now. It had 248 production days. All averages below are divided by that number.

**Table 2. Water, average gallons per production day, 2025**

| **Stream**                                          | **Gal/day** | **Treated as**         | **Why**                                                        |
|-----------------------------------------------------|-------------|------------------------|----------------------------------------------------------------|
| CT-1 bleed (press quench)                           | 5,530       | Regulated, 467         | Sprayed on hot metal. Makeup divided by cycles, month by month |
| Die shop sump, M-5                                  | 2,604       | Regulated, 467         | Die cleaning is part of the core                               |
| Anodize rinses, M-4; bath dumps; etch scrubber, M-6 | 30,314      | Regulated, 467         | 24,503 rinse, 498 dumps, 5,312 scrubber                        |
| Coating washer rinse, own extrusions                | 6,189       | Regulated, 467         | Day shift washer register                                      |
| Coating washer rinse, outside parts                 | 2,595       | Regulated, 433         | Night shift washer register                                    |
| Maintenance wash bay, M-12                          | 1,135       | Unregulated process    | Dirty process water with no standard of its own                |
| Compressor, boiler blowdown, softener               | 5,961       | Dilution               | Cooling and utility water, sent to EQ                          |
| **Total at SP-02**                                  | **54,328**  |                        | M-11 read 54,508, within 0.3 percent                           |
| RO reject and CT-2 bleed                            | 15,963      | Dilution, not at SP-02 | Join at the flume. M-13 less M-11 gives 16,093                 |

**Table 3. Production allowances under 40 CFR 467.36 (limits in lb per million off-pounds)**

| **Operation**                                                        | **Lb/day** | **Count** | **Cr max / avg**    | **CN max / avg**    | **Zn max / avg**    | **TTO max** | **O&G**   |
|----------------------------------------------------------------------|------------|-----------|---------------------|---------------------|---------------------|-------------|-----------|
| Core, metal extruded                                                 | 83,328     | 1         | 0.13 / 0.051        | 0.07 / 0.03         | 0.35 / 0.15         | 0.24        | 3.4       |
| Press quench, water-quenched metal only                              | 30,208     | 1         | 0.76 / 0.31         | 0.41 / 0.16         | 2.08 / 0.86         | 1.41        | 20.37     |
| Anodize baths that are discharged                                    | 30,986     | 3         | 0.067 / 0.027       | 0.036 / 0.015       | 0.18 / 0.075        | 0.12        | 1.79      |
| Anodize rinses                                                       | 30,986     | 5         | 0.52 / 0.21         | 0.28 / 0.11         | 1.42 / 0.59         | 0.96        | 13.91     |
| Anodize etch scrubber                                                | 30,986     | 1         | 0.72 / 0.29         | 0.39 / 0.16         | 1.97 / 0.81         | 1.34        | 19.33     |
| Coating rinses, own extrusions                                       | 13,929     | 3         | 0.52 / 0.21         | 0.28 / 0.11         | 1.42 / 0.59         | 0.96        | 13.91     |
| **Allowance, lb/day** (lb/day x count x limit / 1,000,000, added up) |            |           | **0.1646 / 0.0664** | **0.0887 / 0.0353** | **0.4491 / 0.1866** | **0.3041**  | **4.400** |
| **Add 433.17** (mg/L x 2,595 gal/day x 8.34 / 1,000,000)             |            |           | 0.0599 / 0.0370     | 0.0260 / 0.0141     | 0.0565 / 0.0320     | 0.0461      | none      |

Pounds are off-press weight, the metal as it leaves the press, not billet charged or net packed. A counterflow set is one rinse. Baths that a hauler pumps out (caustic etch, anodize acid, all three coating baths) get no allowance because they are never discharged. The etch and anodize tanks are parallel sets, so each rack passes through one of them. Press leakage, casting and solution heat treatment have no discharge here and earn nothing.

**Combined wastestream formula, 40 CFR 403.6(e).** Mass limit = allowance x (total flow less dilution) / regulated flow. For chromium, daily maximum: (0.1646 + 0.0599) x 48,367 / 47,232 = **0.230 lb/day**. Divided by (54,328 x 8.34 / 1,000,000), that is 0.508 mg/L. Cadmium, copper, lead, nickel and silver are regulated only in the 433 water. For those, 467 water counts as unregulated process water and the regulated flow is 2,595 gal/day. For nickel: 3.98 mg/L x 0.021642 x 48,367 / 2,595 = 1.61 lb/day. Oil and grease uses the 467 flow, 44,637 gal/day, as its regulated flow.

#### 5. Ravi Carr's eight requests

| **Request**                                                 | **Answer**  | **Reason**                                                                                                                                                                                                                                                                                                                                                                  |
|-------------------------------------------------------------|-------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1\. Use rated capacity, plus Press 4                        | **No**      | Rule 5.6(a) calls for actual average production. The 2025 average was 83,328 lb/day, 44 percent of the 190,000 rated. Press 4 is not built. The permit can be reopened when it nears startup, and the workbook will show the new limits in minutes.                                                                                                                         |
| 2\. Existing source                                         | **No**      | "Existing" means construction began before the 1982 proposals, not before this renewal. This site broke ground in 1996, and the presses, anodize line (2004) and coating line (2011) all came later.                                                                                                                                                                        |
| 3\. Keep finishing lines on Metal Finishing numbers         | **In part** | The night-shift outside parts are Metal Finishing, and their 2.77 / 1.71 chromium and 2.61 / 1.48 zinc are built into Table 1. The plant's own anodizing and coating are aluminum forming, and earn pound allowances for each discharged bath and rinse.                                                                                                                    |
| 4\. Count cooling towers and RO as unregulated process flow | **No**      | CT-2 and RO reject are cooling and utility water, which is dilution, and they bypass treatment. CT-2 zinc was 0.18 mg/L in January. The 3.4 in 2023 came before the zinc treatment was dropped in March 2024. CT-1 does better than he asked: it is regulated quench water with its own allowance. The 53,000 gal/day is makeup. Blowdown from both towers is about 11,700. |
| 5\. Drop cyanide sampling                                   | **No**      | The waiver needs two things. The first sample of the year was under 0.07 mg/L (0.031), so that one is met. The other is a certificate that cyanide is not used, and he cannot sign it: the AK-1200 coating powder is 10 to 20 percent potassium ferricyanide, and washer rinse had 0.44 mg/L (0.46 on rerun). Changing that product would reopen the question.              |
| 6\. Certify for TTO, plant-wide                             | **In part** | Certification with a solvent plan is available for the Metal Finishing water only. For aluminum forming water the alternative is the oil and grease limit. Testing is his easier road: 2025 TTO was at most 9 percent of the limit, and oil and grease reached 84 percent.                                                                                                  |
| 7\. Leave sampling at the flume                             | **In part** | SP-01 stays for local limits, pH and total flow, and keeps its history. Categorical samples move to SP-02, above the clean water. The tap and meter are there. He will need a sampler, power and a flowing sample line.                                                                                                                                                     |
| 8\. Phase in over 18 months                                 | **No**      | New-source standards have no phase-in, and a permit cannot grant one. Time to fix chromium can come through an order (Section 7). Nothing else needs it.                                                                                                                                                                                                                    |

**His press figures** (chromium 0.1995, zinc 0.6593, cyanide 0.1307 lb/day, daily maximum) are 6 to 7 times too high. They use rated capacity, the existing-source table, and quench allowance on all metal, when 36 percent is water quenched. On the right basis they are 0.0338, 0.0920 and 0.0182.

#### 6. Where the plant stands

Nobody has sampled at SP-02, so this is a forecast. We turned each 2025 flume result into pounds using that day's flume flow. Clean water added at the flume does not change the pounds, and the RO and CT-2 water could add no more than 0.0007 lb/day of chromium. July to December results came in ug/L and were converted. Each monthly average rests on two samples, except TTO and oil and grease.

**Table 4. 2025 results against the new limits**

| **Pollutant** | **Highest day, lb/day** | **Percent of daily max** | **Highest month, lb/day** | **Percent of monthly avg** | **Months over** | **Highest SP-01 result, mg/L** | **Percent of local limit** |
|---------------|-------------------------|--------------------------|---------------------------|----------------------------|-----------------|--------------------------------|----------------------------|
| **Chromium**  | **0.150**               | **65%**                  | **0.132**                 | **124%**                   | **5**           | **0.253**                      | **17%**                    |
| Cyanide       | 0.0306                  | 26%                      | 0.0275                    | 54%                        | 0               | 0.052                          | 17%                        |
| Zinc          | 0.170                   | 33%                      | 0.161                     | 72%                        | 0               | 0.29                           | 19%                        |
| Cadmium       | 0.00261                 | 6%                       | 0.00190                   | 7%                         | 0               | 0.0044                         | 5%                         |
| Copper        | 0.0753                  | 6%                       | 0.0740                    | 9%                         | 0               | 0.129                          | 11%                        |
| Lead          | 0.00874                 | 3%                       | 0.00699                   | 4%                         | 0               | 0.015                          | 4%                         |
| Nickel        | 0.485                   | 30%                      | 0.481                     | 50%                        | 0               | 0.83                           | 69%                        |
| Silver        | 0.00309                 | 2%                       | 0.00307                   | 3%                         | 0               | 0.005                          | 2%                         |
| TTO           | 0.0307                  | 9%                       | –                         | –                          | –               | –                              | –                          |
| Oil & grease  | 4.02                    | 84%                      | 4.02                      | 84%                        | 0               | –                              | –                          |

**Figure 1. Chromium monthly average, 2025**

(picture)

**Chromium.** March, June, August, September and November would have been over. The year averaged 0.105 lb/day, right at the limit, so this is the plant's normal running. From June to November four of six months were over, which would meet the 66 percent test for significant noncompliance if your review window fell there. The plant met its chromium limits in KF-0014 all year.

**Nickel.** The flume reached 0.830 mg/L against the local 1.20. Without the clean water it would have been about 1.08. No more clean water should go to the flume.

#### 7. What we recommend you do

1.  **Issue the permit April 1** with Table 1 in force from the first day.

2.  **Have Ohio Bend sample SP-02 weekly in March** for total, dissolved and hexavalent chromium, with M-11 flow, and confirm M-11's calibration. We have seen no calibration record.

3.  **Offer a consent order for chromium, signed with the permit** (Section 5.14). Suggested dates: cause and treatment report by April 30; operating fixes by June 30; any new equipment running and the limit met by September 30, 2026. Set a working target of 0.085 lb/day, and require weekly chromium samples until three months in a row are under 0.106. If March samples average under 0.085, hold the order. If Ohio Bend will not sign, use an administrative order with the same dates.

4.  **Point them at the likely fixes, cheapest first:** catch drag-out between the coating bath and its rinse, which carried 6.84 mg/L chromium; check bisulfite dose and lime pH; filter the pin floc leaving the clarifier; or switch to a coating free of chromium and cyanide.

5.  **Settle the unreported changes.** The RO and CT-2 lines were moved to the flume in 2022, and outside work began in January 2025. Nothing we were sent shows notice under Part 3 and Section 5.9, and the application still carries the 2019 drawing. Please check your file. If there was no notice, send a notice of violation without a fine, asking for a written account and a corrected drawing within 30 days.

6.  **Set monitoring.** SP-02: chromium, cyanide and zinc twice a month; nickel monthly; cadmium, copper, lead and silver quarterly; TTO twice a year. Cyanide should be four grabs spread over both shifts. SP-01: nickel twice a month, other local metals and cyanide monthly, pH and flow as now.

7.  **Require advance notice** of Press 4, any lasting production change of 20 percent or more, any hauled bath sent to EQ, any stream moved to or from the flume, and any change in outside work. That work supplies over a third of the chromium monthly limit, so the limit must be refigured if it stops.

#### 8. What we assumed, and what to confirm

- **Judgment calls.** The chromium finding of five months over holds under each of these. Allowing for hauled baths would make the monthly limit 0.109. Reading the wash bay as core or dilution water would make it 0.103. Even the existing-source table would give 0.119, still with five months over.

- **Cyanide.** The washer register reads all rinse stages together, so we counted the full night-shift flow. The cyanide is in the last rinse set only. If that is a third of the flow and only it counts, the limits drop to 0.0997 and 0.0410 lb/day. 2025 results would still meet them. A meter on stage 7 would settle it.

- **Federal text.** Our desk sheet has only the numeric tables. The definitions and general rules cited here are from working knowledge. Please have the sections listed on the workbook's Checks sheet read against the current CFR before you sign. We also did not have your enforcement response plan, which guides the choice in items 3 and 5.
