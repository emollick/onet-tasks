# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TU-CMS-P26-118\_RevC\_Section5\_calculations.xlsx

[Open the file](output/TU-CMS-P26-118_RevC_Section5_calculations.xlsx) · Excel workbook, 74 KB

**Sheet: Read me**

| TS-4 environmental calculations |   |
|---|---|
| Supports section 5 of design proposal TU-CMS-P26-118 Rev C. Calculated to LW-ES-014 Rev D, section 5. |   |
| Purpose | Follows every figure in section 5 of the proposal from source data to result. Change an input and all results update. |
| Order of the sheets | Factors &gt; Foundry data &gt; Gas A, Gas B, Gas C &gt; Gas summary &gt; Chemicals &gt; Films &gt; Materials &gt; Configurations &gt; Sensitivity &gt; Section 5 figures &gt; Checks |
| Colors | Blue: input copied from a source document. Black: calculation. Green: direct link to another sheet. |
| Sources | LW-ES-014 Rev D (factors, limits, method); TU-CMS-P26-118 Rev B (requirements R1 to R9, concept data, section 4 alternates); CMF-PD-2217 issue 3 (flows, tool factors, yields, electricity, chemicals); TU-CMS-P26-118-MD issue B (materials). |
| Configurations sheet | The main result sheet. Each column is one build of the module, set by the option codes in its first rows. The last column, "Trial", has drop-down lists: pick any combination and read the result. It is left out of the ranking. |
| Option codes | As proposal section 4. Baseline items that section 4 leaves unlabeled are coded here as S0 (NMP remover), J1 (connector as drawn), H1 (potted housing) and F1 (5 measurements per second at all times). Mark = ISO 11469 material mark on the housing halves. |
| Section 5 figures | Lists each calculated figure quoted in the proposal text and tables, live, with the sheet it comes from. |
| Assumption 1 | Abatement uptime (0.97) is applied as a time average, as clause 5.1 of the standard does. Emissions are not treated as zero while the abatement is down. |
| Assumption 2 | The unit that Catoctin has in its 2028 capital plan for RIE-OX1 is not counted, because it is not installed. |
| Assumption 3 | CMF-PD-2217 gives kilowatt-hours with the facility share included. No further overhead is added. Wafer manufacture, packaging-house energy and freight are outside clause 4.10. |
| Assumption 4 | Effects of section 4 alternates on margin and cost add together, as the proposal states. Where no effect is listed, none is applied. Isopropanol rinse volume is taken as unchanged with remover S1. |
| Assumption 5 | Wafer starts per year are kept as fractions (clause 5.4) and are not rounded up to whole wafers or lots. |
| Assumption 6 | Lead in PZT is calculated from the stoichiometric formula. Film masses are added to the declared packaged-transducer mass, which covers bulk silicon only. |
| Main results, live from the Configurations sheet |   |
| Selected configuration | B, recommended |
| Ten-year carbon figure | 331.5 g CO2e per shipped unit, against 565.4 for concept B as drawn |
| Process gas | 56.2 g CO2e per shipped unit, limit 60 |
| Average power | 53.6 µW, limit 150 |
| Signal margin | 4.1 dB, minimum 3.0 |
| Unit cost | \$2.60, maximum \$2.75 |

**Sheet: Factors**

| Factors, limits, requirements and alternates |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Every value here is an input from the document named in the Source column. |   |   |   |   |   |   |   |
| LW-ES-014 Rev D, Table C |   |   |   |   |   |   |   |
| Quantity | Value | Unit | Source |   |   |   |   |
| GWP, SF6 | 23500 | kg/kg | LW-ES-014 Table C |   |   |   |   |
| GWP, C4F8 | 9540 | kg/kg | LW-ES-014 Table C |   |   |   |   |
| GWP, CF4 | 6630 | kg/kg | LW-ES-014 Table C |   |   |   |   |
| GWP, CHF3 | 12400 | kg/kg | LW-ES-014 Table C |   |   |   |   |
| GWP, NF3 | 16100 | kg/kg | LW-ES-014 Table C |   |   |   |   |
| GWP, N2O | 265 | kg/kg | LW-ES-014 Table C |   |   |   |   |
| AA cell, usable energy | 2.6 | Wh | LW-ES-014 Table C |   |   |   |   |
| AA cell, carbon | 0.107 | kg CO2e | LW-ES-014 Table C |   |   |   |   |
| AA cell, mass | 23 | g | LW-ES-014 Table C |   |   |   |   |
| Limits and requirements |   |   |   |   |   |   |   |
| Quantity | Value | Unit | Source |   |   |   |   |
| 4.1 Lead limit, homogeneous material | 1000 | ppm | LW-ES-014 Table A |   |   |   |   |
| 4.3 Candidate List declaration threshold | 0.1 | % of article | LW-ES-014 4.3 |   |   |   |   |
| 4.5 Bromine limit | 900 | ppm | LW-ES-014 4.5 |   |   |   |   |
| 4.5 Chlorine limit | 900 | ppm | LW-ES-014 4.5 |   |   |   |   |
| 4.5 Bromine plus chlorine limit | 1500 | ppm | LW-ES-014 4.5 |   |   |   |   |
| 4.6 Process gas limit | 60 | g CO2e/unit | LW-ES-014 4.6 |   |   |   |   |
| 4.8 Average power limit | 150 | µW | LW-ES-014 4.8 |   |   |   |   |
| 4.9(a) Board removal time limit | 60 | s | LW-ES-014 4.9(a) |   |   |   |   |
| 4.9(b) Plastic part mass needing a mark | 5 | g | LW-ES-014 4.9(b) |   |   |   |   |
| R2 Signal margin, minimum | 3 | dB | Proposal Table 1 |   |   |   |   |
| R3 Response time, maximum | 600 | ms | Proposal Table 1 |   |   |   |   |
| R4 Ingress, minimum IPX number | 5 | IPX | Proposal Table 1 |   |   |   |   |
| R9 Unit cost, maximum | 2.75 | \$ | Proposal Table 1 |   |   |   |   |
| R6 Activations per day | 150 | 1/day | Proposal Table 1 |   |   |   |   |
| R6 Length of one activation | 12 | s | Proposal Table 1 |   |   |   |   |
| R7 Service life | 10 | years | Proposal Table 1 |   |   |   |   |
| Hours per year | 8760 | h | LW-ES-014 5.3 |   |   |   |   |
| R8 Forecast volume | 600000 | units/year | Proposal Table 1 |   |   |   |   |
| Molar volume, 0 °C and 1 atm | 22414 | cm3/mol | CMF-PD-2217 Read me |   |   |   |   |
| Concept data, baseline module (proposal Table 2) |   |   |   |   |   |   |   |
| Quantity | A | B | C | Source |   |   |   |
| Signal margin at 400 mm (dB) | 9 | 6.1 | 5.2 | Proposal Table 2 |   |   |   |
| Energy per measurement, whole module (µJ) | 12 | 21 | 17 | Proposal Table 2 |   |   |   |
| Standby power, whole module (µW) | 9 | 9 | 199 | Proposal Table 2 |   |   |   |
| Unit cost at forecast volume (\$) | 2.52 | 2.38 | 2.46 | Proposal Table 2 |   |   |   |
| Section 4 alternates |   |   |   |   |   |   |   |
| Option | Code | Margin change (dB) | Cost change (\$) | IPX number | Idle rate (1/s) | Active rate (1/s) | Source and note |
| Vent, expanded PTFE (baseline) | V1 | 0 | 0 | 7 |   |   | Table 3 |
| Vent, woven PET mesh, silicone finish | V2 | -1.4 | 0.03 | 5 |   |   | Table 3 |
| Vent, stainless steel mesh | V3 | -2.4 | 0.06 | 4 |   |   | Table 3 |
| Cavity, 400 µm, Bosch etch (baseline) | D0 | 0 | 0 |   |   |   | Table 4 |
| Cavity, 280 µm, Bosch etch | D1 | -0.6 | 0.05 |   |   |   | Table 4 |
| Cavity, KOH etch, larger die | D2 | 0 | 0.71 |   |   |   | Table 4. B only |
| Remover, NMP (baseline) | S0 | 0 | 0 |   |   |   | 4.3 |
| Remover, DMSO-based | S1 | 0 | 0.01 |   |   |   | 4.3. B only: not qualified on the gold over TiW of A |
| Connector, PBT housing (baseline) | J1 | 0 | 0 |   |   |   | 4.4 |
| Connector, LCP housing | J2 | 0 | 0.04 |   |   |   | 4.4 |
| Sealing, potted (baseline) | H1 | 0 | 0 | 7 |   |   | 4.5. IPX7 as Table 2 |
| Sealing, gasket, screws, conformal coat | H2 | 0 | 0.09 | 5 |   |   | 4.5. IPX5 shown with the port blanked |
| Schedule, 5 per second (baseline) | F1 | 0 | 0 |   | 5 | 5 | Table 2. Response 240 ms |
| Schedule, 2 idle and 8 active | F2 | 0 | 0 |   | 2 | 8 | 4.6. Response 540 ms |
| Not applicable to concept C | none | 0 | 0 |   |   |   | C has no back cavity and no lift-off step |
| Other option data |   |   |   |   |   |   |   |
| Response time, F1 (ms) | 240 | Proposal Table 2 |   |   |   |   |   |
| Response time, F2 (ms) | 540 | Proposal 4.6 |   |   |   |   |   |

… (5 more rows in the original file)

**Sheet: Foundry data**

| Foundry data |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Copied from CMF-PD-2217 issue 3, sheets Tool factors and Wafer data. Rows D1 and D2 are from proposal Table 4. |   |   |   |   |   |   |   |   |   |
| Measured gas factors and abatement |   |   |   |   |   |   |   |   |   |
| Tool | Gas fed | Molar mass (g/mol) | Unreacted fraction, 1-U | CF4 formed, B (kg/kg) | Abatement fitted | Destruction, gas fed, a | Destruction, CF4, aCF4 | Abatement uptime, u | Note |
| DRIE-2 | SF6 | 146.06 | 0.28 | 0 | Yes | 0.95 | 0 | 0.97 | No CF4 formed, so aCF4 is not used |
| DRIE-2 | C4F8 | 200.03 | 0.14 | 0.11 | Yes | 0.98 | 0.88 | 0.97 |   |
| RIE-OX1 | CHF3 | 70.01 | 0.42 | 0.07 | No | 0 | 0 | 0 | Blank in source, entered as 0: no abatement |
| RIE-OX1 | CF4 | 88 | 0.72 | 0 | No | 0 | 0 | 0 | Blank in source, entered as 0: no abatement |
| ICP-MET1 | SF6 | 146.06 | 0.35 | 0 | No | 0 | 0 | 0 | Blank in source, entered as 0: no abatement |
| ICP-MET1 | CF4 | 88 | 0.7 | 0 | No | 0 | 0 | 0 | Blank in source, entered as 0: no abatement |
| PECVD-3 | N2O | 44.01 | 0.8 | 0 | Yes | 0.5 | 0 | 0.97 | No CF4 formed, so aCF4 is not used |
| PECVD-3 | NF3 | 71 | 0.03 | 0.01 | Yes | 0.97 | 0.88 | 0.97 |   |
| Die count, yield and electricity, with shipped units per wafer |   |   |   |   |   |   |   |   |   |
| Flow | Die side (mm) | Street (mm) | Gross die per wafer | Probe yield | Assembly and test yield | Electricity (kWh/wafer) | Grid factor (kg CO2e/kWh) | Shipped units per wafer | Source |
| A\|D0 | 3 | 0.1 | 2937 | 0.8 | 0.96 | 655 | 0.3 | 2255.62 | CMF-PD-2217 Wafer data |
| A\|D1 | 3 | 0.1 | 2937 | 0.8 | 0.96 | 651 | 0.3 | 2255.62 | Die and yield as D0; electricity proposal Table 4 |
| B\|D0 | 3.2 | 0.1 | 2583 | 0.82 | 0.96 | 560 | 0.3 | 2033.34 | CMF-PD-2217 Wafer data |
| B\|D1 | 3.2 | 0.1 | 2583 | 0.82 | 0.96 | 556 | 0.3 | 2033.34 | Die and yield as D0; electricity proposal Table 4 |
| B\|D2 | 4.5 | 0.1 | 1303 | 0.82 | 0.96 | 572 | 0.3 | 1025.72 | Proposal Table 4; yields unchanged |
| C\|none | 2.8 | 0.1 | 3376 | 0.78 | 0.96 | 480 | 0.3 | 2527.95 | CMF-PD-2217 Wafer data |

**Sheet: Gas A**

| Process gas emissions per wafer, Concept A: PZT PMUT |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E = C x (1-U) x (1 - a x u) x GWP + C x B x (1 - aCF4 x u) x GWP(CF4).  C = flow x time / 22,414 x molar mass.  Gas-using steps only; step numbers as CMF-PD-2217. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step | Module | Tool | Description | Gas | Flow (sccm) | Time (min) | Phase (s/cycle) | Cycles | Run time (min) | Molar mass | 1-U | B | a | aCF4 | u |
| 10 | Piezo | ICP-MET1 | PZT and Pt etch | CF4 | 30 | 14 |   |   | 14 | 88 | 0.7 | 0 | 0 | 0 | 0 |
| 12 | Passivation | PECVD-3 | Oxide 0.4 um, SiH4/N2O | N2O | 1400 | 2.5 |   |   | 2.5 | 44.01 | 0.8 | 0 | 0.5 | 0 | 0.97 |
| 13 | Passivation | PECVD-3 | Chamber clean, remote NF3, per-wafer share | NF3 | 900 | 2 |   |   | 2 | 71 | 0.03 | 0.01 | 0.97 | 0.88 | 0.97 |
| 14 | Contacts | RIE-OX1 | Contact open, oxide | CHF3 | 40 | 5 |   |   | 5 | 70.01 | 0.42 | 0.07 | 0 | 0 | 0 |
| 14 | Contacts | RIE-OX1 | Contact open, oxide | CF4 | 12 | 5 |   |   | 5 | 88 | 0.72 | 0 | 0 | 0 | 0 |
| 16 | Membrane | RIE-OX1 | Oxide open for front trench | CHF3 | 40 | 6 |   |   | 6 | 70.01 | 0.42 | 0.07 | 0 | 0 | 0 |
| 16 | Membrane | RIE-OX1 | Oxide open for front trench | CF4 | 12 | 6 |   |   | 6 | 88 | 0.72 | 0 | 0 | 0 | 0 |
| 18 | Cavity | PECVD-3 | Backside oxide hard mask 2.0 um, SiH4/N2O | N2O | 1400 | 9 |   |   | 9 | 44.01 | 0.8 | 0 | 0.5 | 0 | 0.97 |
| 19 | Cavity | PECVD-3 | Chamber clean, remote NF3, per-wafer share | NF3 | 900 | 5 |   |   | 5 | 71 | 0.03 | 0.01 | 0.97 | 0.88 | 0.97 |
| 20 | Cavity | RIE-OX1 | Hard mask open | CHF3 | 40 | 16 |   |   | 16 | 70.01 | 0.42 | 0.07 | 0 | 0 | 0 |
| 20 | Cavity | RIE-OX1 | Hard mask open | CF4 | 12 | 16 |   |   | 16 | 88 | 0.72 | 0 | 0 | 0 | 0 |
| 21 | Cavity | DRIE-2 | Bosch main etch, 0.93 um/cycle, 430 cycles - etch phase | SF6 | 800 |   | 5 | 430 | 35.8333 | 146.06 | 0.28 | 0 | 0.95 | 0 | 0.97 |
| 21 | Cavity | DRIE-2 | Bosch main etch, 0.93 um/cycle, 430 cycles - passivation phase | C4F8 | 420 |   | 2 | 430 | 14.3333 | 200.03 | 0.14 | 0.11 | 0.98 | 0.88 | 0.97 |
| 22 | Cavity | DRIE-2 | Bosch over-etch to BOX, 40 cycles - etch phase | SF6 | 800 |   | 5 | 40 | 3.3333 | 146.06 | 0.28 | 0 | 0.95 | 0 | 0.97 |
| 22 | Cavity | DRIE-2 | Bosch over-etch to BOX, 40 cycles - passivation phase | C4F8 | 420 |   | 2 | 40 | 1.3333 | 200.03 | 0.14 | 0.11 | 0.98 | 0.88 | 0.97 |
|   |   |   | Total per wafer |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Gas B**

| Process gas emissions per wafer, Concept B: AlScN PMUT |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E = C x (1-U) x (1 - a x u) x GWP + C x B x (1 - aCF4 x u) x GWP(CF4).  C = flow x time / 22,414 x molar mass.  Gas-using steps only; step numbers as CMF-PD-2217. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step | Module | Tool | Description | Gas | Flow (sccm) | Time (min) | Phase (s/cycle) | Cycles | Run time (min) | Molar mass | 1-U | B | a | aCF4 | u |
| 5 | Bottom electrode | ICP-MET1 | Mo etch, tapered | SF6 | 35 | 1.5 |   |   | 1.5 | 146.06 | 0.35 | 0 | 0 | 0 | 0 |
| 13 | Passivation | PECVD-3 | Oxide 0.4 um, SiH4/N2O | N2O | 1400 | 2.5 |   |   | 2.5 | 44.01 | 0.8 | 0 | 0.5 | 0 | 0.97 |
| 14 | Passivation | PECVD-3 | Chamber clean, remote NF3, per-wafer share | NF3 | 900 | 2 |   |   | 2 | 71 | 0.03 | 0.01 | 0.97 | 0.88 | 0.97 |
| 15 | Contacts | RIE-OX1 | Contact open, oxide | CHF3 | 40 | 5 |   |   | 5 | 70.01 | 0.42 | 0.07 | 0 | 0 | 0 |
| 15 | Contacts | RIE-OX1 | Contact open, oxide | CF4 | 12 | 5 |   |   | 5 | 88 | 0.72 | 0 | 0 | 0 | 0 |
| 17 | Membrane | RIE-OX1 | Oxide open for front trench | CHF3 | 40 | 4 |   |   | 4 | 70.01 | 0.42 | 0.07 | 0 | 0 | 0 |
| 17 | Membrane | RIE-OX1 | Oxide open for front trench | CF4 | 12 | 4 |   |   | 4 | 88 | 0.72 | 0 | 0 | 0 | 0 |
| 19 | Cavity | PECVD-3 | Backside oxide hard mask 2.0 um, SiH4/N2O | N2O | 1400 | 9 |   |   | 9 | 44.01 | 0.8 | 0 | 0.5 | 0 | 0.97 |
| 20 | Cavity | PECVD-3 | Chamber clean, remote NF3, per-wafer share | NF3 | 900 | 5 |   |   | 5 | 71 | 0.03 | 0.01 | 0.97 | 0.88 | 0.97 |
| 21 | Cavity | RIE-OX1 | Hard mask open | CHF3 | 40 | 16 |   |   | 16 | 70.01 | 0.42 | 0.07 | 0 | 0 | 0 |
| 21 | Cavity | RIE-OX1 | Hard mask open | CF4 | 12 | 16 |   |   | 16 | 88 | 0.72 | 0 | 0 | 0 | 0 |
| 22 | Cavity | DRIE-2 | Bosch main etch, 0.93 um/cycle, 430 cycles - etch phase | SF6 | 800 |   | 5 | 430 | 35.8333 | 146.06 | 0.28 | 0 | 0.95 | 0 | 0.97 |
| 22 | Cavity | DRIE-2 | Bosch main etch, 0.93 um/cycle, 430 cycles - passivation phase | C4F8 | 420 |   | 2 | 430 | 14.3333 | 200.03 | 0.14 | 0.11 | 0.98 | 0.88 | 0.97 |
| 23 | Cavity | DRIE-2 | Bosch over-etch to BOX, 40 cycles - etch phase | SF6 | 800 |   | 5 | 40 | 3.3333 | 146.06 | 0.28 | 0 | 0.95 | 0 | 0.97 |
| 23 | Cavity | DRIE-2 | Bosch over-etch to BOX, 40 cycles - passivation phase | C4F8 | 420 |   | 2 | 40 | 1.3333 | 200.03 | 0.14 | 0.11 | 0.98 | 0.88 | 0.97 |
|   |   |   | Total per wafer |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Gas C**

| Process gas emissions per wafer, Concept C: fusion-bonded CMUT |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E = C x (1-U) x (1 - a x u) x GWP + C x B x (1 - aCF4 x u) x GWP(CF4).  C = flow x time / 22,414 x molar mass.  Gas-using steps only; step numbers as CMF-PD-2217. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step | Module | Tool | Description | Gas | Flow (sccm) | Time (min) | Phase (s/cycle) | Cycles | Run time (min) | Molar mass | 1-U | B | a | aCF4 | u |
| 5 | Cavity | RIE-OX1 | Cavity etch in oxide | CHF3 | 40 | 9 |   |   | 9 | 70.01 | 0.42 | 0.07 | 0 | 0 | 0 |
| 5 | Cavity | RIE-OX1 | Cavity etch in oxide | CF4 | 12 | 9 |   |   | 9 | 88 | 0.72 | 0 | 0 | 0 | 0 |
| 13 | Contacts | ICP-MET1 | Si trench, 2.5 um | SF6 | 40 | 1.2 |   |   | 1.2 | 146.06 | 0.35 | 0 | 0 | 0 | 0 |
| 14 | Contacts | RIE-OX1 | Oxide open to base contact | CHF3 | 40 | 10 |   |   | 10 | 70.01 | 0.42 | 0.07 | 0 | 0 | 0 |
| 14 | Contacts | RIE-OX1 | Oxide open to base contact | CF4 | 12 | 10 |   |   | 10 | 88 | 0.72 | 0 | 0 | 0 | 0 |
| 17 | Passivation | PECVD-3 | Oxide 0.3 um, SiH4/N2O | N2O | 1400 | 2 |   |   | 2 | 44.01 | 0.8 | 0 | 0.5 | 0 | 0.97 |
| 18 | Passivation | PECVD-3 | Chamber clean, remote NF3, per-wafer share | NF3 | 900 | 1.5 |   |   | 1.5 | 71 | 0.03 | 0.01 | 0.97 | 0.88 | 0.97 |
| 19 | Passivation | RIE-OX1 | Pad open | CHF3 | 40 | 4 |   |   | 4 | 70.01 | 0.42 | 0.07 | 0 | 0 | 0 |
| 19 | Passivation | RIE-OX1 | Pad open | CF4 | 12 | 4 |   |   | 4 | 88 | 0.72 | 0 | 0 | 0 | 0 |
|   |   |   | Total per wafer |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Gas summary**

| Process gas emissions: summary |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| By tool, per wafer, per shipped unit and per year. Links to the three gas sheets. |   |   |   |   |   |   |
| Quantity | A\|D0 | A\|D1 | B\|D0 | B\|D1 | B\|D2 | C\|none |
| DRIE-2 (kg CO2e per wafer) | 115.611 | 83.8791 | 115.611 | 83.8791 | 0 | 0 |
| RIE-OX1 (kg CO2e per wafer) | 25.2064 | 25.2064 | 23.3393 | 23.3393 | 23.3393 | 21.4721 |
| ICP-MET1 (kg CO2e per wafer) | 7.6529 | 7.6529 | 2.8139 | 2.8139 | 2.8139 | 2.5727 |
| PECVD-3 (kg CO2e per wafer) | 4.2148 | 4.2148 | 4.2148 | 4.2148 | 4.2148 | 0.7638 |
| Total (kg CO2e per wafer) | 152.685 | 120.953 | 145.978 | 114.247 | 30.368 | 24.8087 |
| Shipped units per wafer | 2255.62 | 2255.62 | 2033.34 | 2033.34 | 1025.72 | 2527.95 |
| Emissions per shipped unit (g CO2e) | 67.6909 | 53.6231 | 71.7926 | 56.187 | 29.6065 | 9.8138 |
| Limit 4.6 (g CO2e) | 60 | 60 | 60 | 60 | 60 | 60 |
| Result | Does not meet | Meets | Does not meet | Meets | Meets | Meets |
| Wafer starts per year | 266.003 | 266.003 | 295.081 | 295.081 | 584.954 | 237.347 |
| Emissions per year (t CO2e) | 40.6145 | 32.1739 | 43.0755 | 33.7122 | 17.7639 | 5.8883 |
| DRIE-2 share of total | 0.7572 | 0.6935 | 0.792 | 0.7342 | 0 | 0 |
| Fab electricity (kWh per wafer) | 655 | 651 | 560 | 556 | 572 | 480 |
| Fab electricity (g CO2e per unit) | 87.1159 | 86.5839 | 82.6228 | 82.0326 | 167.297 | 56.9632 |
| Fab electricity per year (MWh) | 174.232 | 173.168 | 165.246 | 164.065 | 334.594 | 113.926 |
| Gas fed to the tools per year (kg), and by-gas share of emissions per wafer |   |   |   |   |   |   |
| Gas | A\|D0 fed (kg/yr) | B\|D0 fed (kg/yr) | C fed (kg/yr) | A\|D0 (kg CO2e/wafer) | B\|D0 (kg CO2e/wafer) | C (kg CO2e/wafer) |
| SF6 | 54.3131 | 60.3514 | 0.0742 | 105.466 | 108.28 | 2.5727 |
| C4F8 | 15.6202 | 17.3278 | 0 | 10.1441 | 10.1441 | 0 |
| CF4 | 0.777 | 0.3476 | 0.2572 | 13.7252 | 5.6225 | 5.1727 |
| CHF3 | 0.8973 | 0.9217 | 0.682 | 19.1341 | 17.7168 | 16.2994 |
| NF3 | 5.3084 | 5.8887 | 1.015 | 0.7634 | 0.7634 | 0.1636 |
| N2O | 8.409 | 9.3282 | 1.3049 | 3.4514 | 3.4514 | 0.6003 |
| Gas fed is the quantity delivered to the chamber. CF4 formed from C4F8, CHF3 and NF3 is counted in the CO2e columns under the gas that was fed. |   |   |   |   |   |   |

**Sheet: Chemicals**

| Process chemicals |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Litres per wafer from CMF-PD-2217 sheet Chemicals; S1 and D2 from proposal section 4. Annual quantity = per wafer x wafer starts per year. |   |   |   |   |   |   |   |   |   |   |   |
| Concept | Used with | Use | Chemical | CAS no. | Per wafer | Unit | Wafers per year, D0/D1 | Quantity per year | Table B chemical? | Waste route | Note |
| A | flow | PZT 52/48 sol-gel, 15 wt% | 2-methoxyethanol | 109-86-4 | 0.06 | L | 266.003 | 15.9602 | Y | Lead-bearing solvent waste, drummed, hazardous | Carrier solvent. About 85 % spun off |
| A | flow | PZT 52/48 sol-gel, 15 wt% | Lead(II) acetate trihydrate | 6080-56-4 | 0.013 | kg | 266.003 | 3.458 | N | With the above | Source: about 13 g per wafer, in the same solution |
| A | flow | Positive and lift-off resists | PGMEA | 108-65-6 | 0.032 | L | 266.003 | 8.5121 | N | Solvent waste, fuel blending |   |
| A | flow | Developer | TMAH 2.38 % | 75-59-2 | 1.6 | L | 266.003 | 425.604 | N | pH treatment, on site |   |
| A | S0 | Lift-off remover | N-methyl-2-pyrrolidone (NMP) | 872-50-4 | 0.9 | L | 266.003 | 239.403 | Y | Solvent waste, fuel blending | 70 C bath, 8 h life |
| A | flow | Rinse | Isopropanol | 67-63-0 | 0.7 | L | 266.003 | 186.202 | N | Solvent waste, fuel blending |   |
| A | flow | Vapor HF | Hydrogen fluoride | 7664-39-3 | 0.004 | L | 266.003 | 1.064 | N | Wet scrubber, fluoride precipitation | As anhydrous liquid equivalent |
| B | flow | Positive and lift-off resists | PGMEA | 108-65-6 | 0.034 | L | 295.081 | 10.0328 | N | Solvent waste, fuel blending |   |
| B | flow | Developer | TMAH 2.38 % | 75-59-2 | 1.75 | L | 295.081 | 516.392 | N | pH treatment, on site | Short puddle, AlScN slowly attacked |
| B | S0 | Lift-off remover | N-methyl-2-pyrrolidone (NMP) | 872-50-4 | 0.9 | L | 295.081 | 265.573 | Y | Solvent waste, fuel blending | 70 C bath, 8 h life |
| B | flow | Rinse | Isopropanol | 67-63-0 | 0.7 | L | 295.081 | 206.557 | N | Solvent waste, fuel blending |   |
| B | flow | Aluminum etch | Phosphoric / acetic / nitric mix | 7664-38-2 (main) | 0.35 | L | 295.081 | 103.278 | N | Acid neutralization, on site |   |
| B | flow | Vapor HF | Hydrogen fluoride | 7664-39-3 | 0.004 | L | 295.081 | 1.1803 | N | Wet scrubber, fluoride precipitation | As anhydrous liquid equivalent |
| C | flow | Positive resist | PGMEA | 108-65-6 | 0.03 | L | 237.347 | 7.1204 | N | Solvent waste, fuel blending |   |
| C | flow | Developer | TMAH 2.38 % | 75-59-2 | 1.6 | L | 237.347 | 379.755 | N | pH treatment, on site |   |
| C | flow | Piranha | Sulfuric acid / hydrogen peroxide | 7664-93-9 / 7722-84-1 | 0.8 | L | 237.347 | 189.877 | N | Acid neutralization, on site | Two wafers per bonded pair, total |
| C | flow | SC-1 | Ammonium hydroxide / hydrogen peroxide | 1336-21-6 / 7722-84-1 | 0.6 | L | 237.347 | 142.408 | N | pH treatment, on site |   |
| C | flow | Silicon etch | TMAH 25 % | 75-59-2 | 0.55 | L | 237.347 | 130.541 | N | Drummed, hazardous | 85 C batch |
| C | flow | BOE 7:1 | Ammonium fluoride / hydrofluoric acid | 12125-01-8 / 7664-39-3 | 0.25 | L | 237.347 | 59.3366 | N | Fluoride precipitation |   |
| C | flow | Aluminum etch | Phosphoric / acetic / nitric mix | 7664-38-2 (main) | 0.35 | L | 237.347 | 83.0713 | N | Acid neutralization, on site |   |
| C | flow | Resist strip | Acetone | 67-64-1 | 0.6 | L | 237.347 | 142.408 | N | Solvent waste, fuel blending |   |
| B | S1 | Lift-off remover, option S1 | DMSO-based remover | 67-68-5 | 1.1 | L | 295.081 | 324.589 | N | Solvent waste, fuel blending | Replaces NMP |
| B | D2 | Cavity etch, option D2 | Potassium hydroxide 30 % | 1310-58-3 | 0.6 | L | 584.954 | 350.972 | N | Acid neutralization, on site | Replaces both DRIE steps. Wafer starts are for the larger die. CAS no. added here; it is not in the proposal |

**Sheet: Films**

| Thin films on the die |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Thickness, coverage and density from TU-CMS-P26-118-MD sheet Film stacks. Mass = die area x thickness x coverage x density. |   |   |   |   |   |   |   |
| Concept | Film (homogeneous material) | Function | Thickness (µm) | Coverage (%) | Density (g/cm3) | Die side (mm) | Mass per die (mg) |
| A | Silicon dioxide | BOX, mask and passivation | 1.5 | 90 | 2.2 | 3 | 0.0267 |
| A | TiO2 / Pt bottom electrode | Electrode | 0.12 | 100 | 21 | 3 | 0.0227 |
| A | PZT 52/48, Pb(Zr0.52Ti0.48)O3 | Piezoelectric layer | 2 | 70 | 7.7 | 3 | 0.097 |
| A | TiW / Au top electrode and pads | Electrode | 0.22 | 45 | 19 | 3 | 0.0169 |
| B | Silicon dioxide | BOX, mask and passivation | 1.5 | 90 | 2.2 | 3.2 | 0.0304 |
| B | AlN seed / Mo bottom electrode | Electrode | 0.225 | 85 | 9.8 | 3.2 | 0.0192 |
| B | Al0.8Sc0.2N | Piezoelectric layer | 1 | 95 | 3.4 | 3.2 | 0.0331 |
| B | Mo top electrode | Electrode | 0.2 | 50 | 10.2 | 3.2 | 0.0104 |
| B | Al-0.5%Cu pads | Contact | 1 | 6 | 2.7 | 3.2 | 0.0017 |
| C | Silicon dioxide | Cavity wall, insulation, passivation | 1.4 | 80 | 2.2 | 2.8 | 0.0193 |
| C | Silicon membrane | Moving plate | 2.5 | 95 | 2.33 | 2.8 | 0.0434 |
| C | Al-0.5%Cu | Electrode and pads | 1 | 30 | 2.7 | 2.8 | 0.0064 |
| Lead in PZT 52/48, Pb(Zr0.52Ti0.48)O3 |   |   |   |   |   |   |   |
| Element | Atoms per formula unit | Atomic mass | Mass |   |   |   |   |
| Pb | 1 | 207.2 | 207.2 |   |   |   |   |
| Zr | 0.52 | 91.224 | 47.4365 |   |   |   |   |
| Ti | 0.48 | 47.867 | 22.9762 |   |   |   |   |
| O | 3 | 15.999 | 47.997 |   |   |   |   |
| Lead, % by weight of PZT |   |   | 63.6345 |   |   |   |   |
| Lead, ppm of PZT |   |   | 636345 |   |   |   |   |
| PZT mass per transducer (mg) |   |   | 0.097 |   |   |   |   |
| Packaged transducer A, with films (mg) |   |   | 57.8634 |   |   |   |   |
| PZT, % by weight of packaged transducer A |   |   | 0.1677 |   |   |   |   |
| Lead in PbO, fraction by weight |   |   | 0.9283 |   |   |   |   |

**Sheet: Materials**

| Material declarations tested against 4.1 to 4.5 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Copied from TU-CMS-P26-118-MD issue B. "Fitted with" links each row to the option or concept that uses it. Flags are 1 when true. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Fitted with | Part | Part no. | Type | Qty | Declaration ref. | Homogeneous material | Material mass (mg) | Substance | CAS no. | Conc. in material (%) | Exemption cited | Candidate List | Part mass (mg) | Plastic, laminate or encapsulant | PFAS added |
| all | Sensor board, 4-layer, 22 x 14 x 0.8 mm | TU-26118-PCB-03 | Custom | 1 | EC-1752-0917 | FR-4 laminate, halogen-free | 430 | Bromine, total | 7726-95-6 | 0.012 |   | N | 560 | Y | 0 |
| all | Sensor board, 4-layer, 22 x 14 x 0.8 mm | TU-26118-PCB-03 | Custom | 1 | EC-1752-0917 | FR-4 laminate, halogen-free | 430 | Chlorine, total | 7782-50-5 | 0.034 |   | N | 560 | Y | 0 |
| all | Sensor board, 4-layer, 22 x 14 x 0.8 mm | TU-26118-PCB-03 | Custom | 1 | EC-1752-0917 | Copper, ENIG finish | 118 | none to declare |   |   |   | N | 560 | N | 0 |
| all | Sensor board, 4-layer, 22 x 14 x 0.8 mm | TU-26118-PCB-03 | Custom | 1 | EC-1752-0917 | Solder mask | 12 | Chlorine, total | 7782-50-5 | 0.061 |   | N | 560 | Y | 0 |
| all | Solder paste, SAC305, reflowed | IS-305-T4 | Material | 1 | IS-COC-26-044 | Sn-3.0Ag-0.5Cu | 38 | Lead | 7439-92-1 | 0.031 |   | Y | 38 | N | 0 |
| all | Ultrasonic front-end IC, QFN-24 | PX4410-Q24 | Catalog | 1 | PX-MCD-4410 | Mold compound | 22 | Bromine, total | 7726-95-6 | 0.003 |   | N | 41 | Y | 0 |
| all | Ultrasonic front-end IC, QFN-24 | PX4410-Q24 | Catalog | 1 | PX-MCD-4410 | Leadframe, die, wire, plating | 19 | none to declare |   |   |   | N | 41 | N | 0 |
| all | Chip resistor, 0402, thick film, 1 % | RK04-series | Catalog | 11 | DP-ENV-RK04-7 | Resistor element and overcoat glass | 0.03 | Lead monoxide (22.3 % as Pb) | 1317-36-8 | 24 | 7(c)-I | Y | 0.6 | N | 0 |
| all | Chip resistor, 0402, thick film, 1 % | RK04-series | Catalog | 11 | DP-ENV-RK04-7 | Alumina body, Ni/Sn terminations | 0.57 | none to declare |   |   |   | N | 0.6 | N | 0 |
| all | Ceramic capacitor, X7R, 0402 / 0603 | CX-series | Catalog | 9 | DP-ENV-CX-12 | Barium titanate dielectric, Ni electrodes | 2.1 | none to declare |   |   |   | N | 2.1 | N | 0 |
| all | Schottky diode, SOD-323 | SB140-323 | Catalog | 2 | PX-MCD-SB140 | Die-attach solder | 0.12 | Lead | 7439-92-1 | 92.5 | 7(a) | Y | 4.6 | N | 0 |
| all | Schottky diode, SOD-323 | SB140-323 | Catalog | 2 | PX-MCD-SB140 | Mold compound, leadframe, die | 4.48 | Bromine, total | 7726-95-6 | 0.004 |   | N | 4.6 | Y | 0 |
| all | Boost inductor, 10 uH, shielded | LF30-100 | Catalog | 1 | DP-ENV-LF30-2 | Ferrite, copper, epoxy | 78 | none to declare |   |   |   | N | 78 | N | 0 |
| J1 | Board connector J1, 6-way header, 1.25 mm | HB125-06V | Catalog | 1 | SI-RD-0456 | PBT housing, 30 % glass | 215 | Bromine, total (polymeric flame retardant) | 7726-95-6 | 5.9 |   | N | 310 | Y | 0 |
| J1 | Board connector J1, 6-way header, 1.25 mm | HB125-06V | Catalog | 1 | SI-RD-0456 | Phosphor bronze contacts, tin plated | 95 | Lead | 7439-92-1 | 0.018 |   | Y | 310 | N | 0 |
| V1 | Acoustic vent V1, 8 mm dia., adhesive ring | AV-T080 | Catalog | 1 | NF-PFAS-2026-03 | Membrane, expanded PTFE, 20 um | 4.1 | Polytetrafluoroethylene | 9002-84-0 | 100 |   | N | 9.4 | N | 1 |
| V1 | Acoustic vent V1, 8 mm dia., adhesive ring | AV-T080 | Catalog | 1 | NF-PFAS-2026-03 | Acrylic adhesive, PET carrier | 5.3 | none to declare |   |   |   | N | 9.4 | Y | 0 |
| H1 | Module housing, front and rear | TU-26118-HSG-02 | Custom | 1 | EC-1752-0921 | Polypropylene, 20 % talc, grey | 14200 | none to declare |   |   |   | N | 14200 | Y | 0 |
| H1 | Potting compound, fills rear half | VU-2240 | Material | 1 | VP-SUB-2240 | Polyurethane, two-part, cured | 9500 | Diisononyl phthalate (DINP) | 28553-12-0 | 7.8 |   | N | 9500 | Y | 0 |
| all | Label, laser marked | LB-PP-22 | Material | 1 | EC-1752-0921 | PP film, acrylic adhesive | 140 | none to declare |   |   |   | N | 140 | Y | 0 |
| A | Packaged transducer, concept A | TU-26118-XD-A | Custom | 1 | TU-MD-XDA-B | Silicon die, bulk (films listed separately) | 7.8 | none to declare |   |   |   | N | 57.7 | N | 0 |
| A | Packaged transducer, concept A | TU-26118-XD-A | Custom | 1 | TU-MD-XDA-B | PZT 52/48 film | 0.097 | Lead titanium zirconium oxide | 12626-81-2 | 100 |   | Y | 57.8634 | N | 0 |
| A | Packaged transducer, concept A | TU-26118-XD-A | Custom | 1 | TU-MD-XDA-B | LGA substrate, BT resin, halogen-free | 22.4 | Bromine, total | 7726-95-6 | 0.008 |   | N | 57.7 | Y | 0 |
| A | Packaged transducer, concept A | TU-26118-XD-A | Custom | 1 | TU-MD-XDA-B | Lid, stainless steel 304, acoustic port 1.2 mm | 25.6 | none to declare |   |   |   | N | 57.7 | N | 0 |
| A | Packaged transducer, concept A | TU-26118-XD-A | Custom | 1 | TU-MD-XDA-B | Die attach, silicone | 0.6 | Octamethylcyclotetrasiloxane (D4) | 556-67-2 | 0.011 |   | Y | 57.7 | Y | 0 |
| A | Packaged transducer, concept A | TU-26118-XD-A | Custom | 1 | TU-MD-XDA-B | Bond wire, gold 25 um | 0.1 | none to declare |   |   |   | N | 57.7 | N | 0 |
| A | Packaged transducer, concept A | TU-26118-XD-A | Custom | 1 | TU-MD-XDA-B | Lid attach, silver-filled epoxy | 1.2 | Chlorine, total | 7782-50-5 | 0.042 |   | N | 57.7 | Y | 0 |
| B | Packaged transducer, concept B | TU-26118-XD-B | Custom | 1 | TU-MD-XDB-B | Silicon die, bulk (films listed separately) | 8.9 | none to declare |   |   |   | N | 62.7 | N | 0 |
| B | Packaged transducer, concept B | TU-26118-XD-B | Custom | 1 | TU-MD-XDB-B | LGA substrate, BT resin, halogen-free | 24.6 | Bromine, total | 7726-95-6 | 0.008 |   | N | 62.7 | Y | 0 |
| B | Packaged transducer, concept B | TU-26118-XD-B | Custom | 1 | TU-MD-XDB-B | Lid, stainless steel 304, acoustic port 1.2 mm | 27.3 | none to declare |   |   |   | N | 62.7 | N | 0 |
| B | Packaged transducer, concept B | TU-26118-XD-B | Custom | 1 | TU-MD-XDB-B | Die attach, silicone | 0.6 | Octamethylcyclotetrasiloxane (D4) | 556-67-2 | 0.011 |   | Y | 62.7 | Y | 0 |
| B | Packaged transducer, concept B | TU-26118-XD-B | Custom | 1 | TU-MD-XDB-B | Bond wire, gold 25 um | 0.1 | none to declare |   |   |   | N | 62.7 | N | 0 |
| B | Packaged transducer, concept B | TU-26118-XD-B | Custom | 1 | TU-MD-XDB-B | Lid attach, silver-filled epoxy | 1.2 | Chlorine, total | 7782-50-5 | 0.042 |   | N | 62.7 | Y | 0 |
| C | Packaged transducer, concept C | TU-26118-XD-C | Custom | 1 | TU-MD-XDC-B | Silicon die, bulk (films listed separately) | 8.1 | none to declare |   |   |   | N | 55.2 | N | 0 |
| C | Packaged transducer, concept C | TU-26118-XD-C | Custom | 1 | TU-MD-XDC-B | LGA substrate, BT resin, halogen-free | 21 | Bromine, total | 7726-95-6 | 0.008 |   | N | 55.2 | Y | 0 |
| C | Packaged transducer, concept C | TU-26118-XD-C | Custom | 1 | TU-MD-XDC-B | Lid, stainless steel 304, acoustic port 1.2 mm | 24.2 | none to declare |   |   |   | N | 55.2 | N | 0 |
| C | Packaged transducer, concept C | TU-26118-XD-C | Custom | 1 | TU-MD-XDC-B | Die attach, silicone | 0.6 | Octamethylcyclotetrasiloxane (D4) | 556-67-2 | 0.011 |   | Y | 55.2 | Y | 0 |
| C | Packaged transducer, concept C | TU-26118-XD-C | Custom | 1 | TU-MD-XDC-B | Bond wire, gold 25 um | 0.1 | none to declare |   |   |   | N | 55.2 | N | 0 |
| C | Packaged transducer, concept C | TU-26118-XD-C | Custom | 1 | TU-MD-XDC-B | Lid attach, silver-filled epoxy | 1.2 | Chlorine, total | 7782-50-5 | 0.042 |   | N | 55.2 | Y | 0 |
| V2 | Acoustic vent, woven PET mesh, 8 mm dia. | AV-P080H | Catalog | 1 | NF-PFAS-2026-04 | PET mesh, silicone water-repellent finish | 6.3 | Octamethylcyclotetrasiloxane (D4) | 556-67-2 | 0.014 |   | Y | 11.2 | Y | 0 |
| V3 | Acoustic vent, 304 stainless mesh, 8 mm dia. | AV-S080 | Catalog | 1 | NF-PFAS-2026-05 | Stainless steel 304, uncoated | 33 | none to declare |   |   |   | N | 38 | N | 0 |
| J2 | Board connector, 6-way header, 1.25 mm | HB125-06L | Catalog | 1 | SI-RD-0461 | LCP housing, 35 % glass | 200 | Bromine, total | 7726-95-6 | 0.004 |   | N | 295 | Y | 0 |
| J2 | Board connector, 6-way header, 1.25 mm | HB125-06L | Catalog | 1 | SI-RD-0461 | Phosphor bronze contacts, tin plated | 95 | Lead | 7439-92-1 | 0.018 |   | Y | 295 | N | 0 |
| H2 | Gasket | TU-26118-GSK-01 | Custom | 1 | VP-SUB-0417 | Silicone, 40 Shore A | 1100 | Dodecamethylcyclohexasiloxane (D6) | 540-97-6 | 0.06 |   | Y | 1100 | Y | 0 |
| H2 | Gasket | TU-26118-GSK-01 | Custom | 1 | VP-SUB-0417 | Silicone, 40 Shore A | 1100 | Octamethylcyclotetrasiloxane (D4) | 556-67-2 | 0.02 |   | Y | 1100 | Y | 0 |
| H2 | Gasket | TU-26118-GSK-01 | Custom | 1 | VP-SUB-0417 | Silicone, 40 Shore A | 1100 | Decamethylcyclopentasiloxane (D5) | 541-02-6 | 0.03 |   | Y | 1100 | Y | 0 |
| H2 | Conformal coat | VC-110 | Material | 1 | VP-SUB-0110 | Acrylic, cured | 120 | none to declare |   |   |   | N | 120 | Y | 0 |
| H2 | Screws, 2 off, M2.5 thread-forming | SS-M25-8TF | Catalog | 2 | EC-1752-0933 | Stainless steel 304 | 350 | none to declare |   |   |   | N | 350 | N | 0 |
| H2 | Module housing for gasket, front and rear | TU-26118-HSG-03 | Custom | 1 | EC-1752-0921 | Polypropylene, 20 % talc, grey | 15100 | none to declare |   |   |   | N | 15100 | Y | 0 |
| Plastic housing parts and the 5 g marking threshold (4.9(b)) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Fitted with | Part | Part no. | Type |   |   |   | Part mass (g) | Mark needed? |   |   |   |   |   |   |   |
| H1 | Front housing | TU-26118-HSG-02 | Custom |   |   |   | 8.1 | 1 |   |   |   |   |   |   |   |
| H1 | Rear housing | TU-26118-HSG-02 | Custom |   |   |   | 6.1 | 1 |   |   |   |   |   |   |   |
| H2 | Front housing | TU-26118-HSG-03 | Custom |   |   |   | 8.6 | 1 |   |   |   |   |   |   |   |
| H2 | Rear housing | TU-26118-HSG-03 | Custom |   |   |   | 6.5 | 1 |   |   |   |   |   |   |   |
| D5 CAS no. 541-02-6 is added here. The declaration names D5 in a note without a CAS no. The note gives D4 0.02 % and D5 0.03 % for the gasket; they have their own rows above. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Configurations**

| Configurations: results against LW-ES-014 and the functional requirements |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Set the option codes in rows 6 to 13. All rows below are calculated. The Trial column has drop-down lists. |   |   |   |   |   |   |   |   |   |   |   |
| Configuration | A as drawn | A, all usable changes | B as drawn | B, thick wafer kept | B, 5 per second kept | B, recommended | B, KOH cavity | B, steel mesh vent | C as drawn | C, all usable changes | Trial |
| Concept | A | A | B | B | B | B | B | B | C | C | B |
| Vent | V1 | V2 | V1 | V2 | V2 | V2 | V2 | V3 | V1 | V2 | V2 |
| Back cavity | D0 | D1 | D0 | D0 | D1 | D1 | D2 | D1 | none | none | D1 |
| Remover | S0 | S0 | S0 | S1 | S1 | S1 | S1 | S1 | none | none | S1 |
| Connector | J1 | J2 | J1 | J2 | J2 | J2 | J2 | J2 | J1 | J2 | J2 |
| Sealing | H1 | H2 | H1 | H2 | H2 | H2 | H2 | H2 | H1 | H2 | H2 |
| Schedule | F1 | F2 | F1 | F2 | F1 | F2 | F2 | F2 | F1 | F2 | F2 |
| Housing mark (Y/N) | N | Y | N | Y | Y | Y | Y | Y | N | Y | Y |
| Is this combination offered in section 4? | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Functional |   |   |   |   |   |   |   |   |   |   |   |
| Signal margin (dB) | 9 | 7 | 6.1 | 4.7 | 4.1 | 4.1 | 4.7 | 3.1 | 5.2 | 3.8 | 4.1 |
| Response time (ms) | 240 | 540 | 240 | 540 | 240 | 540 | 540 | 540 | 240 | 540 | 540 |
| Ingress rating (IPX number) | 7 | 5 | 7 | 5 | 5 | 5 | 5 | 4 | 7 | 5 | 5 |
| Unit cost (\$) | 2.52 | 2.73 | 2.38 | 2.55 | 2.6 | 2.6 | 3.26 | 2.63 | 2.46 | 2.62 | 2.6 |
| Process and energy |   |   |   |   |   |   |   |   |   |   |   |
| Flow key | A\|D0 | A\|D1 | B\|D0 | B\|D0 | B\|D1 | B\|D1 | B\|D2 | B\|D1 | C\|none | C\|none | B\|D1 |
| Process gas (kg CO2e per wafer) | 152.685 | 120.953 | 145.978 | 145.978 | 114.247 | 114.247 | 30.368 | 114.247 | 24.8087 | 24.8087 | 114.247 |
| Shipped units per wafer | 2255.62 | 2255.62 | 2033.34 | 2033.34 | 2033.34 | 2033.34 | 1025.72 | 2033.34 | 2527.95 | 2527.95 | 2033.34 |
| Wafer starts per year | 266.003 | 266.003 | 295.081 | 295.081 | 295.081 | 295.081 | 584.954 | 295.081 | 237.347 | 237.347 | 295.081 |
| Process gas (t CO2e per year) | 40.6145 | 32.1739 | 43.0755 | 43.0755 | 33.7122 | 33.7122 | 17.7639 | 33.7122 | 5.8883 | 5.8883 | 33.7122 |
| Mean measurement rate (1/s) | 5 | 2.125 | 5 | 2.125 | 5 | 2.125 | 2.125 | 2.125 | 5 | 2.125 | 2.125 |
| Average power (µW) | 69 | 34.5 | 114 | 53.625 | 114 | 53.625 | 53.625 | 53.625 | 284 | 235.125 | 53.625 |
| AA cells over service life | 2.3248 | 1.1624 | 3.8409 | 1.8068 | 3.8409 | 1.8068 | 1.8068 | 1.8068 | 9.5686 | 7.9219 | 1.8068 |
| AA cells over service life (g) | 53.4697 | 26.7348 | 88.3412 | 41.5553 | 88.3412 | 41.5553 | 41.5553 | 41.5553 | 220.078 | 182.204 | 41.5553 |
| Ten-year carbon, 4.10 |   |   |   |   |   |   |   |   |   |   |   |
| Process gas (g CO2e per unit) | 67.6909 | 53.6231 | 71.7926 | 71.7926 | 56.187 | 56.187 | 29.6065 | 56.187 | 9.8138 | 9.8138 | 56.187 |
| Fab electricity (g CO2e per unit) | 87.1159 | 86.5839 | 82.6228 | 82.6228 | 82.0326 | 82.0326 | 167.297 | 82.0326 | 56.9632 | 56.9632 | 82.0326 |
| Batteries (g CO2e per unit) | 248.75 | 124.375 | 410.979 | 193.322 | 410.979 | 193.322 | 193.322 | 193.322 | 1023.84 | 847.644 | 193.322 |
| Ten-year carbon figure, 4.10 (g CO2e per unit) | 403.557 | 264.582 | 565.394 | 347.738 | 549.198 | 331.542 | 390.226 | 331.542 | 1090.62 | 914.421 | 331.542 |
| Ten-year figure x forecast volume (t CO2e per production year) | 242.134 | 158.749 | 339.236 | 208.643 | 329.519 | 198.925 | 234.135 | 198.925 | 654.371 | 548.652 | 198.925 |
| Result against each requirement |   |   |   |   |   |   |   |   |   |   |   |
| 4.1, 4.2(a) Restricted substances | Does not meet | Does not meet | Meets | Meets | Meets | Meets | Meets | Meets | Meets | Meets | Meets |
| 4.2(b) Exemptions relied on (count of parts) | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| 4.3 Candidate List declarations (count of articles) | 3 | 3 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| 4.4 PFAS | Does not meet | Meets | Does not meet | Meets | Meets | Meets | Meets | Meets | Does not meet | Meets | Meets |
| 4.5 Halogens | Does not meet | Meets | Does not meet | Meets | Meets | Meets | Meets | Meets | Does not meet | Meets | Meets |
| 4.6 Process gas | Does not meet | Meets | Does not meet | Does not meet | Meets | Meets | Meets | Meets | Meets | Meets | Meets |
| 4.7 Table B chemicals | Does not meet | Does not meet | Does not meet | Meets | Meets | Meets | Meets | Meets | Meets | Meets | Meets |
| 4.8 Average power | Meets | Meets | Meets | Meets | Meets | Meets | Meets | Meets | Does not meet | Does not meet | Meets |
| 4.9(a) Board removal | Does not meet | Meets | Does not meet | Meets | Meets | Meets | Meets | Meets | Does not meet | Meets | Meets |
| 4.9(b) Material mark | Does not meet | Meets | Does not meet | Meets | Meets | Meets | Meets | Meets | Does not meet | Meets | Meets |
| 4.9(c) No battery in module | Meets | Meets | Meets | Meets | Meets | Meets | Meets | Meets | Meets | Meets | Meets |
| R2 Signal margin | Meets | Meets | Meets | Meets | Meets | Meets | Meets | Meets | Meets | Meets | Meets |
| R3 Response time | Meets | Meets | Meets | Meets | Meets | Meets | Meets | Meets | Meets | Meets | Meets |
| R4 Ingress | Meets | Meets | Meets | Meets | Meets | Meets | Meets | Does not meet | Meets | Meets | Meets |
| R9 Unit cost | Meets | Meets | Meets | Meets | Meets | Meets | Does not meet | Meets | Meets | Meets | Meets |
| Requirements not met (count) | 7 | 2 | 6 | 1 | 0 | 0 | 1 | 1 | 5 | 1 | 0 |
| Meets everything and is offered? | No | No | No | No | Yes | Yes | No | No | No | No | Yes |
| Carbon rank among those that meet everything (3.3) | - | - | - | - | 2 | 1 | - | - | - | - | not ranked |
| Selected by clause 3.3 |   |   |   |   |   |   |   |   |   |   |   |
| Lowest ten-year figure that meets everything | B, recommended |   |   |   |   |   |   |   |   |   |   |

**Sheet: Sensitivity**

| How much room the recommended configuration has under the 60 g limit |   |   |
|---|---|---|
| Concept B, option D1. Clause 4.6 limit against abatement uptime and yield. |   |   |
| Quantity | Value | Note |
| Process gas, now (g per unit) | 56.187 |   |
| Limit expressed per wafer (kg CO2e) | 122 |   |
| DRIE-2 emissions, now (kg CO2e per wafer) | 83.8791 |   |
| DRIE-2 emissions if its abatement were never running (kg CO2e per wafer) | 1062.74 | Unabated D0 figure scaled by D1 cycles |
| All other tools (kg CO2e per wafer) | 30.368 |   |
| DRIE-2 abatement uptime, measured | 0.97 | CMF-EHS-0388 |
| Reduction per unit of uptime (kg CO2e per wafer) | 1009.14 | E is linear in u |
| Lowest DRIE-2 uptime that still meets 60 g | 0.9623 | Only DRIE-2 uptime varied |
| Process gas at 100 % DRIE-2 uptime (g per unit) | 41.2981 | Etcher interlocked so it cannot run without abatement |
| Same, with the thick wafer D0 (g per unit) | 51.2712 | For information. An interlock is not a section 4 option |
| Overall yield now (probe x assembly and test) | 0.7872 |   |
| Lowest overall yield that still meets 60 g | 0.7372 |   |
| Same, as probe yield with assembly and test yield at 96 % | 0.7679 |   |
| Process gas per unit at other DRIE-2 uptimes |   |   |
| DRIE-2 abatement uptime | g CO2e/unit | Result |
| 0.94 | 71.0759 | Does not meet |
| 0.95 | 66.1129 | Does not meet |
| 0.96 | 61.1499 | Does not meet |
| 0.965 | 58.6685 | Meets |
| 0.97 | 56.187 | Meets |
| 0.98 | 51.224 | Meets |
| 0.99 | 46.2611 | Meets |
| 1 | 41.2981 | Meets |

… (2 more sheets in the original file: Section 5 figures, Checks)

## TU-CMS-P26-118\_RevC\_Section5\_Environmental.docx

[Open the file](output/TU-CMS-P26-118_RevC_Section5_Environmental.docx) · Word document, 244 KB

#### 5 Environmental considerations

We recommend **concept B, the AlScN PMUT, with six changes from section 4 and a material mark on the housing**. In that form it meets every requirement of LW-ES-014 Rev D and every functional requirement in section 2. Its unit cost is \$2.60 and its ten-year carbon figure is 331.5 g CO2e per shipped unit, 41 % below concept B as first drawn.

No concept complies as first drawn, and only B can be brought into line. **Concept A does not suit Larkmoor:** its piezoelectric film is a lead compound, and two of its process solvents are on Larkmoor's list of chemicals not used in new processes. **Concept C does not suit Larkmoor:** its bias supply alone draws more power than the standard allows for the whole module. Section 4 has no alternate that cures either problem.

One result needs watching. The recommended configuration emits 56.2 g CO2e of process gas per unit against a limit of 60 g, and that depends on how reliably the foundry runs its gas abatement. Section 5.9 says what to settle, and which points come before the housing tool is ordered.

##### 5.1 Scope

This section assesses concepts A, B and C against every requirement in section 4 of LW-ES-014 Rev D (March 2, 2026), and follows the contents list in section 6 of that standard. "As first drawn" means the baseline module of Table 2. Alternates carry their section 4 codes. The data come from three documents:

- Gas flows, tool factors, yields, electricity and chemicals: CMF-PD-2217 issue 3. Gas factors are Catoctin's own measurements, which clause 5.1 asks for.

- Materials: TU-CMS-P26-118-MD issue B, from supplier declarations.

- Signal margin, energy, cost and the effect of each alternate: sections 2 to 4 of this proposal.

Global warming potentials, battery factors and calculation rules are those of the standard. Materials, packaging and freight are left out, as clause 4.10 directs. Every calculation is in the workbook TU-CMS-P26-118_RevC_Section5_calculations.xlsx.

##### 5.2 Compliance as first drawn

Table 5. Compliance of each concept as first drawn

| **Requirement**             | **A: PZT PMUT**                                                                        | **B: AlScN PMUT**                                                            | **C: CMUT**                          |
|-----------------------------|----------------------------------------------------------------------------------------|------------------------------------------------------------------------------|--------------------------------------|
| 4.1, 4.2(a) Restricted      | **Does not meet.** PZT film is 63.6 % lead (limit 0.1 %). Custom part, so no exemption | Meets. Highest lead content outside exempted parts is 310 ppm, in the solder | Meets. As B                          |
| 4.2(b) Exemptions           | Meets. Two catalog parts rely on exemptions that their suppliers name (Table 7)        |                                                                              |                                      |
| 4.3 Candidate List          | Declared: three articles                                                               | Declared: two articles                                                       | Declared: two articles               |
| 4.4 PFAS                    | **Does not meet.** Acoustic vent V1 is expanded PTFE                                   |                                                                              |                                      |
| 4.5 Halogens                | **Does not meet.** Connector J1 housing holds 59,000 ppm bromine (limit 900 ppm)       |                                                                              |                                      |
| 4.6 Process gas, 60 g limit | **Does not meet.** 67.7 g CO2e                                                         | **Does not meet.** 71.8 g CO2e                                               | Meets. 9.8 g CO2e                    |
| 4.7 Process chemicals       | **Does not meet.** Uses NMP and 2-methoxyethanol                                       | **Does not meet.** Uses NMP                                                  | Meets. No Table B chemical is listed |
| 4.8 Power, 150 µW limit     | Meets. 69 µW                                                                           | Meets. 114 µW                                                                | **Does not meet.** 284 µW            |
| 4.9(a) Board removal        | **Does not meet.** The board is potted into the rear housing                           |                                                                              |                                      |
| 4.9(b) Material mark        | **Does not meet.** Housing halves are over 5 g (8.1 g and 6.1 g) and carry no mark     |                                                                              |                                      |
| 4.9(c) Batteries            | Meets. The module holds no battery                                                     |                                                                              |                                      |

Four of these failures belong to the common module, so they apply to all three concepts and the same three alternates cure them: vent V2, connector J2 and gasket sealing H2 with a mark. The failures under 4.1, 4.6, 4.7 and 4.8 belong to the transducers and decide the choice.

##### 5.3 Substances

Table 6. Findings by part

| **Part**                                | **Finding**                                                                | **Clause**  | **Outcome**                                                                             |
|-----------------------------------------|----------------------------------------------------------------------------|-------------|-----------------------------------------------------------------------------------------|
| Transducer A, PZT film                  | Lead, 636,000 ppm of the film                                              | 4.1, 4.2(a) | **Does not meet.** No lead-free version is offered                                      |
| Chip resistors RK04, 11 per module      | Lead in glass, 223,000 ppm                                                 | 4.2(b)      | Accepted. Supplier names exemption 7(c)-I                                               |
| Schottky diodes SB140-323, 2 per module | Lead in die-attach solder, 925,000 ppm                                     | 4.2(b)      | Accepted. Supplier names exemption 7(a)                                                 |
| Solder; connector contacts              | Lead, 310 ppm; 180 ppm                                                     | 4.1         | Meets                                                                                   |
| Acoustic vent V1                        | Expanded PTFE membrane                                                     | 4.4         | **Does not meet.** Vent V2 cures it: supplier letter states no intentionally added PFAS |
| Connector J1 housing                    | Bromine, 59,000 ppm. No PBB or PBDE                                        | 4.5         | **Does not meet.** Connector J2 cures it: 40 ppm                                        |
| Sensor board                            | Laminate: bromine 120 ppm, chlorine 340 ppm. Solder mask: chlorine 610 ppm | 4.5         | Meets                                                                                   |
| Transducer package, all concepts        | Substrate: bromine 80 ppm. Lid adhesive: chlorine 420 ppm                  | 4.5         | Meets                                                                                   |

Table 7. Candidate List declarations, and exemptions relied on

| **Article**              | **Substance**                 | **CAS no.** | **% by weight of article** | **Concepts** | **RoHS exemption**          |
|--------------------------|-------------------------------|-------------|----------------------------|--------------|-----------------------------|
| Chip resistor RK04       | Lead monoxide                 | 1317-36-8   | 1.2                        | A, B, C      | 7(c)-I, lead in glass       |
| Schottky diode SB140-323 | Lead                          | 7439-92-1   | 2.4                        | A, B, C      | 7(a), high-melting solder   |
| Packaged transducer A    | Lead titanium zirconium oxide | 12626-81-2  | 0.17                       | A only       | None accepted (custom part) |

Other Candidate List substances are below 0.1 % of their article and need no declaration. The highest are in the silicone gasket of option H2: the siloxanes D4, D5 and D6 at 0.02, 0.03 and 0.06 %. The threshold applies to each substance separately; we mention them because together they come to 0.11 %.

The deep etch used for A and B coats the cavity walls with a fluoropolymer while it runs. An oxygen plasma step then removes it, and Catoctin measures less than 1 atomic % fluorine on the surface afterward. The standard does not count process residues that a later step cleans off, so this does not affect the PFAS result.

##### 5.4 Process gases and chemicals

**Where the wafer figures come from.** The transducers are made some 2,000 to 2,500 at a time on silicon wafers 200 mm across. Several steps etch the wafer with fluorinated gases. Only grams escape per wafer, but they count for a lot: 1 kg of SF6 has the warming effect of 23,500 kg of CO2. Concepts A and B need a cavity cut through 400 µm of silicon behind each membrane. The etcher does this in 430 short cycles, each using SF6 to cut and C4F8 to protect the walls. Concept C has no such cavity, which is why its figure is small.

Figure 3 follows the largest single item, the SF6 in that etch for concept B. Gas flow multiplied by time gives the mass fed. The foundry data then give the share that leaves the chamber unreacted (28 %) and the share of that which the abatement unit on the exhaust destroys (95 %, for the 97 % of the time it is working). The result is divided by the modules from that wafer that pass final test: 2,583 die x 82 % x 96 % = 2,033. Every other gas is treated the same way, with an addition for CF4 formed inside the chamber.

(picture: Flow diagram: 187 g SF6 fed, 52.3 g unreacted, 4.1 g released, 96.5 kg CO2e per wafer, 47.5 g CO2e per unit)

Figure 3. From gas fed to carbon per unit: SF6 in the main cavity etch, concept B as first drawn.

Table 8 gives the totals. The deep etch makes up 79 % of the total for B. Option D1, a thinner wafer, shortens it and brings B to 56.2 g. Option D2, a wet etch, removes it, but its larger die halves the number of modules per wafer. Gas falls to 29.6 g while fab electricity per unit doubles, from 82.6 to 167.3 g CO2e. Abatement that Catoctin plans for RIE-OX1 in 2028 is not counted, because it is not installed.

Table 8. Process gas emissions by tool

| **Quantity**                                   | **A**     | **A with D1** | **B**     | **B with D1** | **B with D2** | **C**    |
|------------------------------------------------|-----------|---------------|-----------|---------------|---------------|----------|
| Deep etcher DRIE-2, abated (kg CO2e per wafer) | 115.6     | 83.9          | 115.6     | 83.9          | 0.0           | 0.0      |
| Oxide etcher RIE-OX1, not abated (kg)          | 25.2      | 25.2          | 23.3      | 23.3          | 23.3          | 21.5     |
| Metal etcher ICP-MET1, not abated (kg)         | 7.7       | 7.7           | 2.8       | 2.8           | 2.8           | 2.6      |
| Oxide deposition PECVD-3, abated (kg)          | 4.2       | 4.2           | 4.2       | 4.2           | 4.2           | 0.8      |
| **Total per wafer (kg CO2e)**                  | **152.7** | **121.0**     | **146.0** | **114.2**     | **30.4**      | **24.8** |
| Shipped units per wafer                        | 2,256     | 2,256         | 2,033     | 2,033         | 1,026         | 2,528    |
| **Per shipped unit (g CO2e), limit 60**        | **67.7**  | **53.6**      | **71.8**  | **56.2**      | **29.6**      | **9.8**  |
| Wafer starts per year                          | 266       | 266           | 295       | 295           | 585           | 237      |
| Annual total at 600,000 units (t CO2e)         | 40.6      | 32.2          | 43.1      | 33.7          | 17.8          | 5.9      |

Table 9 lists the liquid chemicals. Option S1 takes NMP out of concept B. It is qualified for the molybdenum that B uses. It cannot be used for A, because it leaves metal flags on A's gold electrode and no qualification is planned. No alternate is offered for the 2-methoxyethanol that carries the PZT solution. Concept A therefore fails 4.7 in every version.

Table 9. Process chemicals at 600,000 units per year (liters unless stated)

| **Chemical**                              | **A** | **B as drawn** | **B with S1** | **C** | **Waste route**                                |
|-------------------------------------------|-------|----------------|---------------|-------|------------------------------------------------|
| **N-methyl-2-pyrrolidone (NMP), Table B** | 239   | 266            | 0             | –     | Solvent waste, fuel blending                   |
| **2-methoxyethanol, Table B**             | 16    | –              | –             | –     | Lead-bearing solvent waste, hazardous, drummed |
| Lead(II) acetate trihydrate (kg)          | 3.5   | –              | –             | –     | With the above                                 |
| DMSO-based remover (S1)                   | –     | –              | 325           | –     | Solvent waste, fuel blending                   |
| Isopropanol                               | 186   | 207            | 207           | –     | Solvent waste, fuel blending                   |
| Acetone                                   | –     | –              | –             | 142   | Solvent waste, fuel blending                   |
| PGMEA (resist solvent)                    | 9     | 10             | 10            | 7     | Solvent waste, fuel blending                   |
| TMAH 2.38 % (developer)                   | 426   | 516            | 516           | 380   | pH treatment, on site                          |
| TMAH 25 % (silicon etch)                  | –     | –              | –             | 131   | Hazardous, drummed                             |
| Phosphoric / acetic / nitric etch         | –     | 103            | 103           | 83    | Acid neutralization, on site                   |
| Sulfuric acid / peroxide (piranha)        | –     | –              | –             | 190   | Acid neutralization, on site                   |
| Ammonium hydroxide / peroxide (SC-1)      | –     | –              | –             | 142   | pH treatment, on site                          |
| Buffered oxide etch 7:1                   | –     | –              | –             | 59    | Fluoride precipitation                         |
| Hydrogen fluoride (as liquid)             | 1.1   | 1.2            | 1.2           | –     | Wet scrubber, fluoride precipitation           |

##### 5.5 Energy in use

Average power is energy per measurement multiplied by the mean measurement rate, plus standby power. As first drawn the rate is 5 per second. Option F2 measures 8 times a second for the 1,800 seconds a day that a hand is present and twice a second otherwise, a mean of 2.125 per second. Cells consumed are for ten years at 2.6 Wh per AA cell.

Table 10. Average power and AA cells over the ten-year service life

| **Quantity**                    | **A** | **A with F2** | **B** | **B with F2** | **C**             | **C with F2**     |
|---------------------------------|-------|---------------|-------|---------------|-------------------|-------------------|
| Average power (µW), limit 150   | 69.0  | 34.5          | 114.0 | 53.6          | **284.0**         | **235.1**         |
| Result against 4.8              | Meets | Meets         | Meets | Meets         | **Does not meet** | **Does not meet** |
| AA cells consumed by the sensor | 2.32  | 1.16          | 3.84  | 1.81          | 9.57              | 7.92              |
| Mass of those cells (g)         | 53    | 27            | 88    | 42            | 220               | 182               |

Concept C fails whatever the schedule. Its bias must stay on (section 3.4) and takes 190 µW, 40 µW over the limit before a single measurement is made. B complies at either rate; F2 is included for its effect on the ten-year carbon figure.

##### 5.6 End of life

- **Board removal, 4.9(a).** The potting in the baseline module bonds the board in. With option H2 the board came out in 25 to 35 seconds with a Torx T8 driver, against a limit of 60 seconds.

- **Material mark, 4.9(b).** Both halves of the H2 housing are over 5 g (8.6 g and 6.5 g), and its drawing carries no mark yet. Each half needs an ISO 11469 mark; for polypropylene with 20 % talc we expect \>PP‑TD20\<. It costs nothing if it is added before the tool is ordered.

- **Batteries, 4.9(c).** The cells sit in the fixture behind their own door, and the user replaces them. None is sealed into the module.

##### 5.7 Ten-year carbon figure

Batteries are the largest part in every version, so the measurement schedule matters most: F2 alone takes 218 g off concept B. With every usable change concept A would have a lower figure than B, 264.6 g. Clause 3.3 compares only configurations that meet every requirement, and A does not.

Table 11. Ten-year carbon figure (g CO2e per shipped unit)

| **Configuration**     | **Fitted with**            | **Process gas** | **Fab electricity** | **Batteries** | **Total**   | **Meets all?** |
|-----------------------|----------------------------|-----------------|---------------------|---------------|-------------|----------------|
| A as drawn            | V1, potted, 5 per second   | 67.7            | 87.1                | 248.8         | **403.6**   | No: Table 5    |
| A, all usable changes | V2, D1, J2, H2, F2         | 53.6            | 86.6                | 124.4         | **264.6**   | No: 4.1, 4.7   |
| B as drawn            | V1, potted, 5 per second   | 71.8            | 82.6                | 411.0         | **565.4**   | No: Table 5    |
| B, thick wafer kept   | V2, S1, J2, H2, F2         | 71.8            | 82.6                | 193.3         | **347.7**   | No: 4.6        |
| B, 5 per second kept  | V2, D1, S1, J2, H2         | 56.2            | 82.0                | 411.0         | **549.2**   | Yes            |
| B, KOH cavity         | V2, D2, S1, J2, H2, F2     | 29.6            | 167.3               | 193.3         | **390.2**   | No: R9, cost   |
| **B, recommended**    | **V2, D1, S1, J2, H2, F2** | **56.2**        | **82.0**            | **193.3**     | **331.5**   | **Yes**        |
| C as drawn            | V1, potted, 5 per second   | 9.8             | 57.0                | 1,023.8       | **1,090.6** | No: Table 5    |
| C, all usable changes | V2, J2, H2, F2             | 9.8             | 57.0                | 847.6         | **914.4**   | No: 4.8        |

(picture: Stacked bars of process gas, fab electricity and batteries for eight configurations)

Figure 4. Ten-year carbon figure by source.

##### 5.8 Recommendation

**Concept B with options V2, D1, S1, J2, H2 and F2, and ISO 11469 marks on both housing halves.**

Table 12. Changes needed to concept B

| **Change**                    | **Why it is needed**               | **Signal margin** | **Unit cost** | **Other effect**                           |
|-------------------------------|------------------------------------|-------------------|---------------|--------------------------------------------|
| Concept B as first drawn      |                                    | 6.1 dB            | \$2.38        | IPX7, 240 ms                               |
| V2, woven PET vent            | 4.4: removes PTFE                  | -1.4 dB           | +\$0.03       | IPX5                                       |
| D1, 280 µm wafer              | 4.6: shortens the deep etch        | -0.6 dB           | +\$0.05       | None                                       |
| S1, DMSO-based remover        | 4.7: replaces NMP                  | 0                 | +\$0.01       | None                                       |
| J2, LCP connector             | 4.5: removes bromine               | 0                 | +\$0.04       | Same footprint and mating half             |
| H2, gasket and screws         | 4.9(a): board can be removed       | 0                 | +\$0.09       | New housing tool, in section 6 price. IPX5 |
| Mark on both halves           | 4.9(b)                             | 0                 | 0             | Before the tool order                      |
| F2, adaptive schedule         | 3.3: lowest ten-year carbon figure | 0                 | 0             | Response 540 ms                            |
| **Recommended configuration** |                                    | **4.1 dB**        | **\$2.60**    | **IPX5, 540 ms**                           |

We considered and did not choose these alternates:

- **Vent V3, steel mesh.** Rated IPX4; R4 needs IPX5.

- **Cavity D2, KOH etch.** Lowest process gas for B, but the unit cost would be \$3.26 against a maximum of \$2.75. Its ten-year figure is also higher, at 390.2 g.

- **Keeping the 400 µm wafer.** Process gas stays at 71.8 g, over the limit.

- **Keeping 5 measurements per second.** This meets every requirement, but the ten-year figure is 549.2 g, so clause 3.3 prefers F2.

At the forecast volume, the recommended configuration saves 140 t CO2e over ten years of use for each year of production, compared with concept B as first drawn (199 t against 339 t).

Table 13 gives the results. The requirements in Table 1 that it does not list are unaffected by these changes.

Table 13. Results of the recommended configuration

| **Requirement**                   | **Limit**              | **Result**                                    | **Finding**    |
|-----------------------------------|------------------------|-----------------------------------------------|----------------|
| 4.1, 4.2(a) Restricted substances | Table A limits         | No exceedance outside exempted catalog parts  | Meets          |
| 4.2(b) Exemptions                 | Catalog parts only     | 7(c)-I, chip resistors; 7(a), Schottky diodes | Meets          |
| 4.3 Candidate List                | Declare above 0.1 %    | Lead monoxide in resistors, lead in diodes    | Declared       |
| 4.4 PFAS                          | None added             | None declared; vent supplier letter held      | Meets          |
| 4.5 Halogens                      | 900 / 900 / 1,500 ppm  | Highest: chlorine 610 ppm, solder mask        | Meets          |
| 4.6 Process gas                   | 60 g CO2e              | 56.2 g CO2e                                   | Meets; see 5.9 |
| 4.7 Process chemicals             | No Table B             | NMP replaced; quantities in Table 9           | Meets          |
| 4.8 Average power                 | 150 µW                 | 53.6 µW; 1.81 AA cells in ten years           | Meets          |
| 4.9 End of life                   | 60 s; mark; no battery | 35 s at most; both halves marked; none        | Meets          |
| 4.10 Ten-year carbon              | No limit               | 331.5 g CO2e                                  | Stated         |
| R2 Signal margin                  | 3.0 dB or more         | 4.1 dB                                        | Meets          |
| R3 Response time                  | 600 ms or less         | 540 ms                                        | Meets          |
| R4 Water ingress                  | IPX5                   | IPX5, vent and housing each shown separately  | Meets; see 5.9 |
| R9 Unit cost                      | \$2.75 or less         | \$2.60                                        | Meets          |

##### 5.9 To be confirmed before design freeze

The first two points should be closed before the housing tool is ordered in stage 1. Section 6 places the ingress tests in stage 2, so the first one needs to be brought forward.

Table 14. Open points

| **Point**                                              | **Why it matters**                                                                                                                                                                                                                       | **Who**                     | **When**              |
|--------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------|-----------------------|
| Ingress with vent and gasket together                  | H2 passed IPX5 with the sound port blanked, and V2 is rated as a part. The two have not been tested together. We propose to refit the May 2026 modules with V2 and repeat the test                                                       | Tregaron                    | Before the tool order |
| Material marks on the housing drawing, TU-26118-HSG-03 | Free now, a tool change later. The molder should confirm the mark text                                                                                                                                                                   | Tregaron, Elkridge Circuits | Before the tool order |
| Abatement uptime on DRIE-2                             | At the 97 % Catoctin reports, the result is 56.2 g. Below 96.2 % it passes 60 g. If the etcher were interlocked so that it cannot run without abatement, it would be 41.3 g. We propose to ask for an interlock, or an uptime commitment | Catoctin                    | Process freeze        |
| Yield at volume                                        | Probe yield is a forecast. The gas limit holds while overall yield stays above 73.7 %; the forecast is 78.7 %                                                                                                                            | Catoctin                    | Pilot lots            |
| Signal margin from 5 to 45 °C                          | R2 applies over this range. Table 2 does not state a temperature, and V2 and D1 together leave 1.1 dB in hand                                                                                                                            | Tregaron                    | Process freeze        |
| Photo-chemicals                                        | Table B bars those containing PFOS or PFOA. The foundry data list solvents and do not mention either                                                                                                                                     | Catoctin                    | Process freeze        |
| RoHS exemptions 7(c)-I and 7(a)                        | Exemptions are time-limited and volume supply starts in 2028. If either will have lapsed, we would specify lead-free resistors or diodes                                                                                                 | Tregaron, part suppliers    | Design review         |
| Declarations                                           | The V2 declaration has no entry for its adhesive ring. Written no-PFAS statements are still needed for the H2 gasket and conformal coat. All parts should be checked against the current Candidate List                                  | Tregaron, part suppliers    | Design review         |
