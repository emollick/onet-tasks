# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CMF-PD-2217\_TS-4\_process\_flow\_data.xlsx

[Open the file](inputs/CMF-PD-2217_TS-4_process_flow_data.xlsx) · Excel workbook, 19 KB

**Sheet: Read me**

| Title | TS-4 candidate process flows: gas, chemical and energy data |
|---|---|
| Document | CMF-PD-2217 issue 3, 2026-08-05 |
| From | Catoctin MEMS Foundry, Frederick, MD. Prepared by Logan Hicks, process integration |
| For | Tregaron University, Center for Microsystems. Proposal P26-118, concepts A, B and C |
| Flows | One sheet per concept. Steps without a fluorinated gas or N2O are listed for context with the gas columns blank. |
| Flow units | sccm is referred to 0 C and 1 atm (molar volume 22,414 cm3). Flows are mass-flow-controller readings at the chamber, so there is no cylinder heel to add. |
| Time | Single-step recipes: minutes per wafer. Bosch recipes: seconds per cycle for each phase, and number of cycles. Single-wafer chambers throughout. |
| Tool factors | Utilization and by-product figures are FTIR measurements on our tools, 2024 to 2025 (report CMF-EHS-0388). Use them in place of IPCC defaults. |
| Abatement | Point-of-use units are fitted to DRIE-2 and PECVD-3 only. RIE-OX1 and ICP-MET1 exhaust to the acid scrubber, which does not destroy these gases. A unit for RIE-OX1 is in the 2028 capital plan. |
| Yield | Probe yield is our forecast at volume. Assembly and test yield is the packaging house figure supplied by Tregaron. |
| Not included | Wafer manufacture, packaging-house energy, freight. |

**Sheet: Flow A**

| Concept A: PZT PMUT |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Baseline flow, 3.0 x 3.0 mm die, 200 mm wafers, 400 um final thickness. Flows and times per wafer. |   |   |   |   |   |   |   |   |   |
| Step | Module | Tool | Description | Gas | Flow (sccm) | Time (min) | Phase time (s/cycle) | Cycles | Note |
| 1 | Start | - | SOI start: 5 um device / 1 um BOX / 725 um handle, 200 mm |   |   |   |   |   |   |
| 2 | Films | FURN-1 | Thermal oxide 0.5 um, wet |   |   |   |   |   | H2/O2 |
| 3 | Bottom electrode | SPUT-4 | TiO2 20 nm / Pt 100 nm, sputter + anneal |   |   |   |   |   | Ar, O2 |
| 4 | Piezo | SOLGEL-1 | PZT 52/48 sol-gel, 10 spin/pyrolysis layers to 2.0 um |   |   |   |   |   | Lead-bearing exhaust to HEPA; see Chemicals |
| 5 | Piezo | RTA-1 | Crystallize 650 C, O2, after every 2nd layer |   |   |   |   |   |   |
| 6 | Top electrode | LITHO-2 | Lift-off resist, expose, develop |   |   |   |   |   |   |
| 7 | Top electrode | SPUT-4 | TiW 20 nm / Au 200 nm |   |   |   |   |   |   |
| 8 | Top electrode | WET-5 | Lift-off, NMP remover, 70 C |   |   |   |   |   | See Chemicals |
| 9 | Piezo | LITHO-2 | Pattern PZT / Pt |   |   |   |   |   |   |
| 10 | Piezo | ICP-MET1 | PZT and Pt etch | CF4 | 30 | 14 |   |   | Balance Cl2/Ar. Not abated for CF4 |
| 11 | Piezo | ASH-1 | O2 plasma strip |   |   |   |   |   |   |
| 12 | Passivation | PECVD-3 | Oxide 0.4 um, SiH4/N2O | N2O | 1400 | 2.5 |   |   |   |
| 13 | Passivation | PECVD-3 | Chamber clean, remote NF3, per-wafer share | NF3 | 900 | 2 |   |   |   |
| 14 | Contacts | RIE-OX1 | Contact open, oxide | CHF3 | 40 | 5 |   |   |   |
| 14 | Contacts | RIE-OX1 | Contact open, oxide | CF4 | 12 | 5 |   |   |   |
| 15 | Contacts | ASH-1 | O2 plasma strip |   |   |   |   |   |   |
| 16 | Membrane | RIE-OX1 | Oxide open for front trench | CHF3 | 40 | 6 |   |   |   |
| 16 | Membrane | RIE-OX1 | Oxide open for front trench | CF4 | 12 | 6 |   |   |   |
| 17 | Thin | GRIND-1 | Backgrind handle 725 to 400 um, stress-relief polish |   |   |   |   |   |   |
| 18 | Cavity | PECVD-3 | Backside oxide hard mask 2.0 um, SiH4/N2O | N2O | 1400 | 9 |   |   |   |
| 19 | Cavity | PECVD-3 | Chamber clean, remote NF3, per-wafer share | NF3 | 900 | 5 |   |   |   |
| 20 | Cavity | RIE-OX1 | Hard mask open | CHF3 | 40 | 16 |   |   |   |
| 20 | Cavity | RIE-OX1 | Hard mask open | CF4 | 12 | 16 |   |   |   |
| 21 | Cavity | DRIE-2 | Bosch main etch, 0.93 um/cycle, 430 cycles - etch phase | SF6 | 800 |   | 5 | 430 | 7 s full cycle |
| 21 | Cavity | DRIE-2 | Bosch main etch, 0.93 um/cycle, 430 cycles - passivation phase | C4F8 | 420 |   | 2 | 430 | 7 s full cycle |
| 22 | Cavity | DRIE-2 | Bosch over-etch to BOX, 40 cycles - etch phase | SF6 | 800 |   | 5 | 40 | 7 s full cycle |
| 22 | Cavity | DRIE-2 | Bosch over-etch to BOX, 40 cycles - passivation phase | C4F8 | 420 |   | 2 | 40 | 7 s full cycle |
| 23 | Cavity | ASH-1 | O2 plasma, removes sidewall fluoropolymer and resist |   |   |   |   |   | 20 min; XPS F below 1 at% |
| 24 | Release | VHF-1 | BOX removal, vapor HF |   |   |   |   |   | Exhaust to wet scrubber |
| 25 | Back end | PROBE-1 | Wafer probe, capacitance and resonance |   |   |   |   |   |   |
| 26 | Back end | SAW-1 | Dice on UV tape, 100 um street |   |   |   |   |   |   |

**Sheet: Flow B**

| Concept B: AlScN PMUT |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Baseline flow, 3.2 x 3.2 mm die, 200 mm wafers, 400 um final thickness. Flows and times per wafer. |   |   |   |   |   |   |   |   |   |
| Step | Module | Tool | Description | Gas | Flow (sccm) | Time (min) | Phase time (s/cycle) | Cycles | Note |
| 1 | Start | - | SOI start: 4 um device / 1 um BOX / 725 um handle, 200 mm |   |   |   |   |   |   |
| 2 | Films | FURN-1 | Thermal oxide 0.3 um, dry |   |   |   |   |   |   |
| 3 | Bottom electrode | SPUT-6 | AlN seed 25 nm / Mo 200 nm |   |   |   |   |   | Ar, N2 |
| 4 | Bottom electrode | LITHO-2 | Pattern bottom Mo |   |   |   |   |   |   |
| 5 | Bottom electrode | ICP-MET1 | Mo etch, tapered | SF6 | 35 | 1.5 |   |   | O2 added for taper |
| 6 | Bottom electrode | ASH-1 | O2/N2 plasma strip, low temperature |   |   |   |   |   |   |
| 7 | Piezo | SPUT-6 | Al0.8Sc0.2N 1.0 um, reactive co-sputter |   |   |   |   |   | Ar, N2 |
| 8 | Top electrode | LITHO-2 | Lift-off resist, expose, develop |   |   |   |   |   |   |
| 9 | Top electrode | SPUT-4 | Mo 200 nm |   |   |   |   |   |   |
| 10 | Top electrode | WET-5 | Lift-off, NMP remover, 70 C |   |   |   |   |   | See Chemicals |
| 11 | Piezo | LITHO-2 | Pattern AlScN via |   |   |   |   |   |   |
| 12 | Piezo | ICP-MET1 | AlScN etch, Cl2/BCl3/Ar |   |   |   |   |   | No GWP gas |
| 13 | Passivation | PECVD-3 | Oxide 0.4 um, SiH4/N2O | N2O | 1400 | 2.5 |   |   |   |
| 14 | Passivation | PECVD-3 | Chamber clean, remote NF3, per-wafer share | NF3 | 900 | 2 |   |   |   |
| 15 | Contacts | RIE-OX1 | Contact open, oxide | CHF3 | 40 | 5 |   |   |   |
| 15 | Contacts | RIE-OX1 | Contact open, oxide | CF4 | 12 | 5 |   |   |   |
| 16 | Contacts | SPUT-4 | Al-0.5%Cu pads 1.0 um, wet etch |   |   |   |   |   |   |
| 17 | Membrane | RIE-OX1 | Oxide open for front trench | CHF3 | 40 | 4 |   |   |   |
| 17 | Membrane | RIE-OX1 | Oxide open for front trench | CF4 | 12 | 4 |   |   |   |
| 18 | Thin | GRIND-1 | Backgrind handle 725 to 400 um, stress-relief polish |   |   |   |   |   |   |
| 19 | Cavity | PECVD-3 | Backside oxide hard mask 2.0 um, SiH4/N2O | N2O | 1400 | 9 |   |   |   |
| 20 | Cavity | PECVD-3 | Chamber clean, remote NF3, per-wafer share | NF3 | 900 | 5 |   |   |   |
| 21 | Cavity | RIE-OX1 | Hard mask open | CHF3 | 40 | 16 |   |   |   |
| 21 | Cavity | RIE-OX1 | Hard mask open | CF4 | 12 | 16 |   |   |   |
| 22 | Cavity | DRIE-2 | Bosch main etch, 0.93 um/cycle, 430 cycles - etch phase | SF6 | 800 |   | 5 | 430 | 7 s full cycle |
| 22 | Cavity | DRIE-2 | Bosch main etch, 0.93 um/cycle, 430 cycles - passivation phase | C4F8 | 420 |   | 2 | 430 | 7 s full cycle |
| 23 | Cavity | DRIE-2 | Bosch over-etch to BOX, 40 cycles - etch phase | SF6 | 800 |   | 5 | 40 | 7 s full cycle |
| 23 | Cavity | DRIE-2 | Bosch over-etch to BOX, 40 cycles - passivation phase | C4F8 | 420 |   | 2 | 40 | 7 s full cycle |
| 24 | Cavity | ASH-1 | O2 plasma, removes sidewall fluoropolymer and resist |   |   |   |   |   | 20 min; XPS F below 1 at% |
| 25 | Release | VHF-1 | BOX removal, vapor HF |   |   |   |   |   | Exhaust to wet scrubber |
| 26 | Back end | PROBE-1 | Wafer probe, capacitance and resonance |   |   |   |   |   |   |
| 27 | Back end | SAW-1 | Dice on UV tape, 100 um street |   |   |   |   |   |   |

**Sheet: Flow C**

| Concept C: Fusion-bonded CMUT |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Baseline flow, 2.8 x 2.8 mm die, 200 mm wafers, 400 um final thickness. Flows and times per wafer. |   |   |   |   |   |   |   |   |   |
| Step | Module | Tool | Description | Gas | Flow (sccm) | Time (min) | Phase time (s/cycle) | Cycles | Note |
| 1 | Start | - | Base wafer, low-resistivity Si, 200 mm |   |   |   |   |   |   |
| 2 | Start | - | Membrane SOI: 2.5 um device / 0.4 um BOX / 725 um handle |   |   |   |   |   |   |
| 3 | Cavity | FURN-1 | Thermal oxide 0.9 um, wet |   |   |   |   |   |   |
| 4 | Cavity | LITHO-2 | Pattern cavities |   |   |   |   |   |   |
| 5 | Cavity | RIE-OX1 | Cavity etch in oxide | CHF3 | 40 | 9 |   |   |   |
| 5 | Cavity | RIE-OX1 | Cavity etch in oxide | CF4 | 12 | 9 |   |   |   |
| 6 | Cavity | FURN-1 | Insulation oxide 0.2 um, dry |   |   |   |   |   |   |
| 7 | Bond | WET-2 | Pre-bond clean, SC-1 / piranha |   |   |   |   |   | See Chemicals |
| 8 | Bond | BOND-1 | Direct fusion bond, vacuum, 1050 C anneal |   |   |   |   |   |   |
| 9 | Handle removal | GRIND-1 | Grind membrane handle to 60 um |   |   |   |   |   |   |
| 10 | Handle removal | WET-3 | TMAH 25 % to BOX |   |   |   |   |   | See Chemicals |
| 11 | Handle removal | WET-5 | BOX strip, BOE |   |   |   |   |   |   |
| 12 | Contacts | LITHO-2 | Pattern isolation trench and base contact |   |   |   |   |   |   |
| 13 | Contacts | ICP-MET1 | Si trench, 2.5 um | SF6 | 40 | 1.2 |   |   |   |
| 14 | Contacts | RIE-OX1 | Oxide open to base contact | CHF3 | 40 | 10 |   |   |   |
| 14 | Contacts | RIE-OX1 | Oxide open to base contact | CF4 | 12 | 10 |   |   |   |
| 15 | Metal | SPUT-4 | Al-0.5%Cu 1.0 um |   |   |   |   |   |   |
| 16 | Metal | WET-5 | Al wet etch, resist strip in acetone |   |   |   |   |   |   |
| 17 | Passivation | PECVD-3 | Oxide 0.3 um, SiH4/N2O | N2O | 1400 | 2 |   |   |   |
| 18 | Passivation | PECVD-3 | Chamber clean, remote NF3, per-wafer share | NF3 | 900 | 1.5 |   |   |   |
| 19 | Passivation | RIE-OX1 | Pad open | CHF3 | 40 | 4 |   |   |   |
| 19 | Passivation | RIE-OX1 | Pad open | CF4 | 12 | 4 |   |   |   |
| 20 | Back end | GRIND-1 | Backgrind stack to 400 um |   |   |   |   |   |   |
| 21 | Back end | PROBE-1 | Wafer probe, C-V to 80 V |   |   |   |   |   |   |
| 22 | Back end | SAW-1 | Dice on UV tape, 100 um street |   |   |   |   |   |   |

**Sheet: Tool factors**

| Measured gas factors and point-of-use abatement |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Fractions by mass. CMF-EHS-0388, FTIR campaign Nov 2024 to Feb 2025. |   |   |   |   |   |   |   |   |   |
| Tool | Type | Gas fed | Molar mass (g/mol) | Fraction leaving chamber unreacted (1-U) | CF4 formed, kg per kg gas fed (B) | Point-of-use abatement | Destruction efficiency, gas fed | Destruction efficiency, CF4 by-product | Abatement uptime while tool runs |
| DRIE-2 | Deep silicon etcher, Bosch | SF6 | 146.06 | 0.28 | 0 | Yes | 0.95 |   | 0.97 |
| DRIE-2 | Deep silicon etcher, Bosch | C4F8 | 200.03 | 0.14 | 0.11 | Yes | 0.98 | 0.88 | 0.97 |
| RIE-OX1 | Oxide RIE | CHF3 | 70.01 | 0.42 | 0.07 | No |   |   |   |
| RIE-OX1 | Oxide RIE | CF4 | 88 | 0.72 | 0 | No |   |   |   |
| ICP-MET1 | ICP etcher, metal / piezo / Si | SF6 | 146.06 | 0.35 | 0 | No |   |   |   |
| ICP-MET1 | ICP etcher, metal / piezo / Si | CF4 | 88 | 0.7 | 0 | No |   |   |   |
| PECVD-3 | PECVD oxide | N2O | 44.01 | 0.8 | 0 | Yes | 0.5 |   | 0.97 |
| PECVD-3 | PECVD oxide | NF3 | 71 | 0.03 | 0.01 | Yes | 0.97 | 0.88 | 0.97 |

**Sheet: Wafer data**

| Die count, yield and fab electricity |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Baseline flows. Values for the process alternates are in the proposal, section 4. |   |   |   |   |   |   |   |
| Concept | Die size (mm) | Street (mm) | Gross die per 200 mm wafer | Probe yield | Assembly and test yield | Fab electricity (kWh per wafer, facility share included) | Grid factor, location-based (kg CO2e/kWh) |
| A | 3.0 x 3.0 | 0.1 | 2937 | 0.8 | 0.96 | 655 | 0.3 |
| B | 3.2 x 3.2 | 0.1 | 2583 | 0.82 | 0.96 | 560 | 0.3 |
| C | 2.8 x 2.8 | 0.1 | 3376 | 0.78 | 0.96 | 480 | 0.3 |

**Sheet: Chemicals**

| Process chemicals by concept |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Net consumption per wafer started, baseline flows. |   |   |   |   |   |   |   |
| Concept | Step(s) | Use | Chemical | CAS no. | Litres per wafer | Waste route | Note |
| A | 4 | PZT 52/48 sol-gel, 15 wt% | 2-methoxyethanol | 109-86-4 | 0.06 | Lead-bearing solvent waste, drummed, hazardous | Carrier solvent. About 85 % spun off |
| A | 4 | PZT 52/48 sol-gel, 15 wt% | Lead(II) acetate trihydrate | 6080-56-4 |   | With the above | Precursor in the same solution, about 13 g per wafer |
| A | 6, 9, 14 | Positive and lift-off resists | PGMEA | 108-65-6 | 0.032 | Solvent waste, fuel blending |   |
| A | 6, 9, 14 | Developer | TMAH 2.38 % | 75-59-2 | 1.6 | pH treatment, on site |   |
| A | 8 | Lift-off remover | N-methyl-2-pyrrolidone (NMP) | 872-50-4 | 0.9 | Solvent waste, fuel blending | 70 C bath, 8 h life |
| A | 8, 24 | Rinse | Isopropanol | 67-63-0 | 0.7 | Solvent waste, fuel blending |   |
| A | 24 | Vapor HF | Hydrogen fluoride | 7664-39-3 | 0.004 | Wet scrubber, fluoride precipitation | As anhydrous liquid equivalent |
| B | 4, 8, 11, 15 | Positive and lift-off resists | PGMEA | 108-65-6 | 0.034 | Solvent waste, fuel blending |   |
| B | 4, 8, 11, 15 | Developer | TMAH 2.38 % | 75-59-2 | 1.75 | pH treatment, on site | Short puddle, AlScN slowly attacked |
| B | 10 | Lift-off remover | N-methyl-2-pyrrolidone (NMP) | 872-50-4 | 0.9 | Solvent waste, fuel blending | 70 C bath, 8 h life |
| B | 10, 25 | Rinse | Isopropanol | 67-63-0 | 0.7 | Solvent waste, fuel blending |   |
| B | 16 | Aluminum etch | Phosphoric / acetic / nitric mix | 7664-38-2 (main) | 0.35 | Acid neutralization, on site |   |
| B | 25 | Vapor HF | Hydrogen fluoride | 7664-39-3 | 0.004 | Wet scrubber, fluoride precipitation | As anhydrous liquid equivalent |
| C | 4, 12, 16, 19 | Positive resist | PGMEA | 108-65-6 | 0.03 | Solvent waste, fuel blending |   |
| C | 4, 12, 16, 19 | Developer | TMAH 2.38 % | 75-59-2 | 1.6 | pH treatment, on site |   |
| C | 7 | Piranha | Sulfuric acid / hydrogen peroxide | 7664-93-9 / 7722-84-1 | 0.8 | Acid neutralization, on site | Two wafers per bonded pair, total |
| C | 7 | SC-1 | Ammonium hydroxide / hydrogen peroxide | 1336-21-6 / 7722-84-1 | 0.6 | pH treatment, on site |   |
| C | 10 | Silicon etch | TMAH 25 % | 75-59-2 | 0.55 | Drummed, hazardous | 85 C batch |
| C | 11 | BOE 7:1 | Ammonium fluoride / hydrofluoric acid | 12125-01-8 / 7664-39-3 | 0.25 | Fluoride precipitation |   |
| C | 16 | Aluminum etch | Phosphoric / acetic / nitric mix | 7664-38-2 (main) | 0.35 | Acid neutralization, on site |   |
| C | 16 | Resist strip | Acetone | 67-64-1 | 0.6 | Solvent waste, fuel blending |   |

## LW-ES-014\_RevD\_Environmental\_Design\_Requirements.pdf

[Open the file](inputs/LW-ES-014_RevD_Environmental_Design_Requirements.pdf) · PDF, 42 KB

```
--- page 1 of 3 ---
LW-ES-014 Rev D   Larkmoor Washroom Products, Hagerstown, MD
Page 1
Environmental Design Requirements for Electronic
Components and Modules
Standard
Revision
Effective
Owner
Approved
LW-ES-014
D
March 2, 2026
Product Sustainability
Lisa Carter, VP Engineering
1. Purpose and scope
This standard sets the environmental requirements for electronic components and modules designed for, or selected
for, Larkmoor Washroom Products. It applies to new designs from the concept stage. Larkmoor sells in the United
States, Canada, the United Kingdom and the European Union, and one design serves all of them.
Product safety, potable-water contact and wireless approvals are covered by other standards.
2. Terms
Homogeneous material. A material of uniform composition throughout that cannot be mechanically separated into
different materials. A plating, a coating, a solder joint and a deposited film are each homogeneous materials.
Article. A part as supplied to the assembler: one packaged transducer, one resistor, one connector, one housing.
Custom part. A part designed for a Larkmoor product. All other parts are catalog parts.
Intentionally added PFAS. Any substance with at least one fully fluorinated methyl or methylene carbon atom, put
into a delivered part to give it a property. Process residues that a later cleaning step removes are not counted.
Process gases. SF6, NF3, N2O and all fluorocarbon gases used in wafer fabrication, with any CF4 formed from them.
Shipped unit. One module that passes final test. Units per wafer = gross die x probe yield x assembly and test yield.
3. How the requirements are applied
3.1  Every concept that is offered to Larkmoor is assessed against every requirement in section 4.
3.2  A concept that does not meet a requirement as first drawn may still be recommended, if the recommendation
includes the design or process change that brings it into line and the functional requirements are still met with
that change in place.
3.3  Where more than one configuration meets every requirement, Larkmoor prefers the one with the lowest
ten-year carbon figure under 4.10.
4. Requirements
4.1  Restricted substances. No homogeneous material may contain a Table A substance above its limit, except as
allowed by 4.2.
4.2  Exemptions. Larkmoor limits its use of the exemptions in Annex III of the EU RoHS Directive:
(a)  In custom parts, no exemption is accepted. This includes lead in piezoelectric ceramics and films, in glass
and in high-melting solder.
(b)  In catalog parts, an exemption is accepted if the supplier's declaration names it. The part is then listed in
the environmental section.
4.3  Candidate List substances. Any substance on the REACH Candidate List above 0.1 % by weight of an article is
declared, with the article, substance, CAS number and concentration. Declaration is not a bar to use.

--- page 2 of 3 ---
LW-ES-014 Rev D   Larkmoor Washroom Products, Hagerstown, MD
Page 2
4.4  PFAS. Delivered parts contain no intentionally added PFAS.
4.5  Halogens. In plastics, laminates and encapsulants: bromine not above 900 ppm, chlorine not above 900 ppm, and
the two together not above 1,500 ppm, by homogeneous material.
4.6  Process gas emissions. Not above 60 g CO2e per shipped unit, calculated by 5.1.
4.7  Process chemicals. Table B chemicals are not used in a new process. For all other liquid process chemicals, give
the annual quantity at forecast volume and the waste route.
4.8  Energy in use. Average power drawn by a battery-powered sensor module is not above 150 µW over the
design-use profile. Give the number of AA cells the sensor consumes over the service life.
4.9  End of life.
(a)  The circuit board can be taken out of its housing in under 60 seconds with common hand tools. Boards are
not potted or permanently bonded in.
(b)  Plastic parts over 5 g carry an ISO 11469 material mark.
(c)  Batteries are not sealed into the module.
4.10  Ten-year carbon figure. State the sum, per shipped unit, of process gas emissions, fab electricity, and batteries
consumed by the sensor, calculated by section 5. There is no limit. Materials, packaging and freight are added
by Larkmoor and are left out.
5. Calculation rules
5.1  Process gas emissions per wafer are summed over every step and gas:
E = C x (1 - U) x (1 - a x u) x GWPgas + C x B x (1 - aCF4 x u) x GWPCF4
where C is the mass of gas fed (kg), 1 - U the fraction leaving the chamber unreacted, B the CF4 formed per
kg of gas fed, a and aCF4 the destruction efficiencies of the point-of-use abatement for the gas and for CF4,
and u the fraction of tool running time with abatement working. Where a tool has no abatement, a and
aCF4 are zero. Use measured factors from the producing fab where it has them. Divide by shipped units per
wafer.
5.2  Fab electricity uses the location-based grid factor for the producing site.
5.3  Battery consumption is average sensor power x service life / usable energy per cell. Fractions of a cell are kept.
Cell self-discharge is ignored. Service life is ten years of 8,760 hours.
5.4  Wafer starts per year = forecast units / shipped units per wafer.
Table C. Factors
Quantity
Value
Source
GWP, SF6
23,500
IPCC AR5, 100-year, no climate-carbon feedback
GWP, C4F8
9,540
As above
GWP, CF4
6,630
As above
GWP, CHF3
12,400
As above
GWP, NF3
16,100
As above
GWP, N2O
265
As above
AA alkaline cell, usable energy
2.6 Wh
Larkmoor battery test LW-TR-231, to 0.9 V at low drain
AA alkaline cell, carbon
0.107 kg CO2e
Larkmoor LCA 2024, cradle to grave
AA alkaline cell, mass
23 g
Larkmoor battery test LW-TR-231

--- page 3 of 3 ---
LW-ES-014 Rev D   Larkmoor Washroom Products, Hagerstown, MD
Page 3
6. The environmental section of a design proposal
The proposer writes the environmental section. It contains, in this order:
(a)  Scope: concepts assessed, data used, revision of this standard.
(b)  A compliance table: each requirement 4.1 to 4.9 against each concept as first drawn, with the figure or
finding behind each result.
(c)  Substances: restricted, Candidate List, PFAS and halogen findings by part, with exemptions relied on.
(d)  Process gases and chemicals: emissions per wafer and per shipped unit, by tool or step; annual totals at
forecast volume.
(e)  Energy in use: average power and AA cells over the service life.
(f)  End of life.
(g)  Ten-year carbon figure for each concept, and for the alternates considered.
(h)  Recommendation: the concept, each change it needs, the effect of those changes on the functional
requirements and on unit cost, and the results of the recommended configuration against 4.1 to 4.10.
(i)  Anything still to be confirmed before design freeze.
The calculation workbook is supplied with it, with live formulas, so that Larkmoor can follow each figure from source
data to result.
Table A. Restricted substances (limit by homogeneous material)
Substance
Limit
Substance
Limit
Lead
1,000 ppm
Polybrominated diphenyl ethers
1,000 ppm
Mercury
1,000 ppm
DEHP
1,000 ppm
Cadmium
100 ppm
BBP
1,000 ppm
Hexavalent chromium
1,000 ppm
DBP
1,000 ppm
Polybrominated biphenyls
1,000 ppm
DIBP
1,000 ppm
Table B. Chemicals not used in new processes
Chemical
CAS no.
Common use
N-methyl-2-pyrrolidone (NMP)
872-50-4
Resist remover
N,N-dimethylformamide; N,N-dimethylacetamide
68-12-2; 127-19-5
Solvent
2-methoxyethanol; 2-ethoxyethanol, and their acetates
109-86-4; 110-80-5; 110-49-6;
111-15-9
Sol-gel and resist carrier
Trichloroethylene
79-01-6
Degreasing
Chromium(VI) compounds
various
Chrome etch, plating
Photo-chemicals containing PFOS or PFOA
various
Antireflective coats
Revision record. C, June 2023: battery factors added. D, March 2026: PFAS requirement 4.4 added; process gas limit
4.6 added; exemptions no longer accepted in custom parts.
```

## TU-CMS-P26-118-MD\_material\_declarations.xlsx

[Open the file](inputs/TU-CMS-P26-118-MD_material_declarations.xlsx) · Excel workbook, 16 KB

**Sheet: Read me**

| Title | TS-4 sensor module: material declaration summary |
|---|---|
| Document | TU-CMS-P26-118-MD, issue B, 2026-08-06 |
| Prepared by | Leticia Bennett, Center for Microsystems, Tregaron University |
| Sources | Supplier declarations (IPC-1752 class D or supplier letter) on file under the references shown. Candidate List status is the one on the supplier declaration. |
| Masses | Milligrams per part. Multiply by quantity for the module. |
| Concentration | Percent by weight of the homogeneous material named in the same row. 0.1 % = 1,000 ppm. |
| Rows | Substances that appear in LW-ES-014 or on the Candidate List are listed, plus main constituents. Materials with nothing to declare carry one row marked "none to declare". |
| Common parts | Used with all three concepts. |
| Transducers | Packaged transducer (die + substrate + lid) for each concept. Thin films on the die are on the Film stacks sheet because the foundry gives them as thicknesses, not masses. |
| Alternates | Parts offered in section 4 of the proposal. |

**Sheet: Common parts**

| Common parts, baseline module |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TU-CMS-P26-118-MD issue B |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Part | Part no. | Type | Supplier | Qty per module | Part mass (mg) | Homogeneous material | Material mass (mg) | Substance | CAS no. | Conc. (% w/w) | Exemption cited | On Candidate List | Declaration ref. | Declaration date |
| 1 | Sensor board, 4-layer, 22 x 14 x 0.8 mm | TU-26118-PCB-03 | Custom | Elkridge Circuits | 1 | 560 | FR-4 laminate, halogen-free | 430 | Bromine, total | 7726-95-6 | 0.012 |   | N | EC-1752-0917 | 2026-04-14 |
| 1 | Sensor board, 4-layer, 22 x 14 x 0.8 mm | TU-26118-PCB-03 | Custom | Elkridge Circuits | 1 | 560 | FR-4 laminate, halogen-free | 430 | Chlorine, total | 7782-50-5 | 0.034 |   | N | EC-1752-0917 | 2026-04-14 |
| 1 | Sensor board, 4-layer, 22 x 14 x 0.8 mm | TU-26118-PCB-03 | Custom | Elkridge Circuits | 1 | 560 | Copper, ENIG finish | 118 | none to declare |   |   |   | N | EC-1752-0917 | 2026-04-14 |
| 1 | Sensor board, 4-layer, 22 x 14 x 0.8 mm | TU-26118-PCB-03 | Custom | Elkridge Circuits | 1 | 560 | Solder mask | 12 | Chlorine, total | 7782-50-5 | 0.061 |   | N | EC-1752-0917 | 2026-04-14 |
| 2 | Solder paste, SAC305, reflowed | IS-305-T4 | Material | Ironside Solder | 1 | 38 | Sn-3.0Ag-0.5Cu | 38 | Lead | 7439-92-1 | 0.031 |   | Y | IS-COC-26-044 | 2026-02-09 |
| 3 | Ultrasonic front-end IC, QFN-24 | PX4410-Q24 | Catalog | Pellworth Semiconductor | 1 | 41 | Mold compound | 22 | Bromine, total | 7726-95-6 | 0.003 |   | N | PX-MCD-4410 | 2025-11-18 |
| 3 | Ultrasonic front-end IC, QFN-24 | PX4410-Q24 | Catalog | Pellworth Semiconductor | 1 | 41 | Leadframe, die, wire, plating | 19 | none to declare |   |   |   | N | PX-MCD-4410 | 2025-11-18 |
| 4 | Chip resistor, 0402, thick film, 1 % | RK04-series | Catalog | Dunmore Passives | 11 | 0.6 | Resistor element and overcoat glass | 0.03 | Lead monoxide (22.3 % as Pb) | 1317-36-8 | 24 | 7(c)-I | Y | DP-ENV-RK04-7 | 2026-01-22 |
| 4 | Chip resistor, 0402, thick film, 1 % | RK04-series | Catalog | Dunmore Passives | 11 | 0.6 | Alumina body, Ni/Sn terminations | 0.57 | none to declare |   |   |   | N | DP-ENV-RK04-7 | 2026-01-22 |
| 5 | Ceramic capacitor, X7R, 0402 / 0603 | CX-series | Catalog | Dunmore Passives | 9 | 2.1 | Barium titanate dielectric, Ni electrodes | 2.1 | none to declare |   |   |   | N | DP-ENV-CX-12 | 2026-01-22 |
| 6 | Schottky diode, SOD-323 | SB140-323 | Catalog | Pellworth Semiconductor | 2 | 4.6 | Die-attach solder | 0.12 | Lead | 7439-92-1 | 92.5 | 7(a) | Y | PX-MCD-SB140 | 2025-09-30 |
| 6 | Schottky diode, SOD-323 | SB140-323 | Catalog | Pellworth Semiconductor | 2 | 4.6 | Mold compound, leadframe, die | 4.48 | Bromine, total | 7726-95-6 | 0.004 |   | N | PX-MCD-SB140 | 2025-09-30 |
| 7 | Boost inductor, 10 uH, shielded | LF30-100 | Catalog | Dunmore Passives | 1 | 78 | Ferrite, copper, epoxy | 78 | none to declare |   |   |   | N | DP-ENV-LF30-2 | 2026-01-22 |
| 8 | Board connector J1, 6-way header, 1.25 mm | HB125-06V | Catalog | Sefton Interconnect | 1 | 310 | PBT housing, 30 % glass | 215 | Bromine, total (polymeric flame retardant) | 7726-95-6 | 5.9 |   | N | SI-RD-0456 | 2025-12-03 |
| 8 | Board connector J1, 6-way header, 1.25 mm | HB125-06V | Catalog | Sefton Interconnect | 1 | 310 | Phosphor bronze contacts, tin plated | 95 | Lead | 7439-92-1 | 0.018 |   | Y | SI-RD-0456 | 2025-12-03 |
| 9 | Acoustic vent V1, 8 mm dia., adhesive ring | AV-T080 | Catalog | Norcastle Filtration | 1 | 9.4 | Membrane, expanded PTFE, 20 um | 4.1 | Polytetrafluoroethylene | 9002-84-0 | 100 |   | N | NF-PFAS-2026-03 | 2026-03-11 |
| 9 | Acoustic vent V1, 8 mm dia., adhesive ring | AV-T080 | Catalog | Norcastle Filtration | 1 | 9.4 | Acrylic adhesive, PET carrier | 5.3 | none to declare |   |   |   | N | NF-PFAS-2026-03 | 2026-03-11 |
| 10 | Module housing, front and rear | TU-26118-HSG-02 | Custom | Elkridge Circuits (molding) | 1 | 14200 | Polypropylene, 20 % talc, grey | 14200 | none to declare |   |   |   | N | EC-1752-0921 | 2026-04-14 |
| 11 | Potting compound, fills rear half | VU-2240 | Material | Verity Polymers | 1 | 9500 | Polyurethane, two-part, cured | 9500 | Diisononyl phthalate (DINP) | 28553-12-0 | 7.8 |   | N | VP-SUB-2240 | 2025-10-07 |
| 12 | Label, laser marked | LB-PP-22 | Material | Elkridge Circuits | 1 | 140 | PP film, acrylic adhesive | 140 | none to declare |   |   |   | N | EC-1752-0921 | 2026-04-14 |

… (more columns in the original file)

**Sheet: Transducers**

| Packaged transducers by concept |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Lead-free assembly. Reflow SAC305. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Part | Part no. | Type | Supplier | Qty per module | Part mass (mg) | Homogeneous material | Material mass (mg) | Substance | CAS no. | Conc. (% w/w) | Exemption cited | On Candidate List | Declaration ref. | Declaration date |
| 21 | Packaged transducer, concept A | TU-26118-XD-A | Custom | Catoctin / Elkridge | 1 | 57.7 | Silicon die, bulk (films listed separately) | 7.8 | none to declare |   |   |   | N | TU-MD-XDA-B | 2026-08-06 |
| 21 | Packaged transducer, concept A | TU-26118-XD-A | Custom | Catoctin / Elkridge | 1 | 57.7 | LGA substrate, BT resin, halogen-free | 22.4 | Bromine, total | 7726-95-6 | 0.008 |   | N | TU-MD-XDA-B | 2026-08-06 |
| 21 | Packaged transducer, concept A | TU-26118-XD-A | Custom | Catoctin / Elkridge | 1 | 57.7 | Lid, stainless steel 304, acoustic port 1.2 mm | 25.6 | none to declare |   |   |   | N | TU-MD-XDA-B | 2026-08-06 |
| 21 | Packaged transducer, concept A | TU-26118-XD-A | Custom | Catoctin / Elkridge | 1 | 57.7 | Die attach, silicone | 0.6 | Octamethylcyclotetrasiloxane (D4) | 556-67-2 | 0.011 |   | Y | TU-MD-XDA-B | 2026-08-06 |
| 21 | Packaged transducer, concept A | TU-26118-XD-A | Custom | Catoctin / Elkridge | 1 | 57.7 | Bond wire, gold 25 um | 0.1 | none to declare |   |   |   | N | TU-MD-XDA-B | 2026-08-06 |
| 21 | Packaged transducer, concept A | TU-26118-XD-A | Custom | Catoctin / Elkridge | 1 | 57.7 | Lid attach, silver-filled epoxy | 1.2 | Chlorine, total | 7782-50-5 | 0.042 |   | N | TU-MD-XDA-B | 2026-08-06 |
| 22 | Packaged transducer, concept B | TU-26118-XD-B | Custom | Catoctin / Elkridge | 1 | 62.7 | Silicon die, bulk (films listed separately) | 8.9 | none to declare |   |   |   | N | TU-MD-XDB-B | 2026-08-06 |
| 22 | Packaged transducer, concept B | TU-26118-XD-B | Custom | Catoctin / Elkridge | 1 | 62.7 | LGA substrate, BT resin, halogen-free | 24.6 | Bromine, total | 7726-95-6 | 0.008 |   | N | TU-MD-XDB-B | 2026-08-06 |
| 22 | Packaged transducer, concept B | TU-26118-XD-B | Custom | Catoctin / Elkridge | 1 | 62.7 | Lid, stainless steel 304, acoustic port 1.2 mm | 27.3 | none to declare |   |   |   | N | TU-MD-XDB-B | 2026-08-06 |
| 22 | Packaged transducer, concept B | TU-26118-XD-B | Custom | Catoctin / Elkridge | 1 | 62.7 | Die attach, silicone | 0.6 | Octamethylcyclotetrasiloxane (D4) | 556-67-2 | 0.011 |   | Y | TU-MD-XDB-B | 2026-08-06 |
| 22 | Packaged transducer, concept B | TU-26118-XD-B | Custom | Catoctin / Elkridge | 1 | 62.7 | Bond wire, gold 25 um | 0.1 | none to declare |   |   |   | N | TU-MD-XDB-B | 2026-08-06 |
| 22 | Packaged transducer, concept B | TU-26118-XD-B | Custom | Catoctin / Elkridge | 1 | 62.7 | Lid attach, silver-filled epoxy | 1.2 | Chlorine, total | 7782-50-5 | 0.042 |   | N | TU-MD-XDB-B | 2026-08-06 |
| 23 | Packaged transducer, concept C | TU-26118-XD-C | Custom | Catoctin / Elkridge | 1 | 55.2 | Silicon die, bulk (films listed separately) | 8.1 | none to declare |   |   |   | N | TU-MD-XDC-B | 2026-08-06 |
| 23 | Packaged transducer, concept C | TU-26118-XD-C | Custom | Catoctin / Elkridge | 1 | 55.2 | LGA substrate, BT resin, halogen-free | 21 | Bromine, total | 7726-95-6 | 0.008 |   | N | TU-MD-XDC-B | 2026-08-06 |
| 23 | Packaged transducer, concept C | TU-26118-XD-C | Custom | Catoctin / Elkridge | 1 | 55.2 | Lid, stainless steel 304, acoustic port 1.2 mm | 24.2 | none to declare |   |   |   | N | TU-MD-XDC-B | 2026-08-06 |
| 23 | Packaged transducer, concept C | TU-26118-XD-C | Custom | Catoctin / Elkridge | 1 | 55.2 | Die attach, silicone | 0.6 | Octamethylcyclotetrasiloxane (D4) | 556-67-2 | 0.011 |   | Y | TU-MD-XDC-B | 2026-08-06 |
| 23 | Packaged transducer, concept C | TU-26118-XD-C | Custom | Catoctin / Elkridge | 1 | 55.2 | Bond wire, gold 25 um | 0.1 | none to declare |   |   |   | N | TU-MD-XDC-B | 2026-08-06 |
| 23 | Packaged transducer, concept C | TU-26118-XD-C | Custom | Catoctin / Elkridge | 1 | 55.2 | Lid attach, silver-filled epoxy | 1.2 | Chlorine, total | 7782-50-5 | 0.042 |   | N | TU-MD-XDC-B | 2026-08-06 |

… (more columns in the original file)

**Sheet: Film stacks**

| Thin films on the die |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Nominal as-built. Die sizes: A 3.0 x 3.0 mm, B 3.2 x 3.2 mm, C 2.8 x 2.8 mm. |   |   |   |   |   |   |   |
| Concept | Film (homogeneous material) | Function | Thickness (um) | Coverage (% of die area) | Film density (g/cm3) | CAS no. | Note |
| A | Silicon dioxide | BOX, mask and passivation | 1.5 | 90 | 2.2 | 7631-86-9 |   |
| A | TiO2 / Pt bottom electrode | Electrode | 0.12 | 100 | 21 | 7440-06-4 | Film density dominated by Pt |
| A | PZT 52/48, Pb(Zr0.52Ti0.48)O3 | Piezoelectric layer | 2 | 70 | 7.7 | 12626-81-2 | Lead titanium zirconium oxide. On Candidate List. Stoichiometric after anneal |
| A | TiW / Au top electrode and pads | Electrode | 0.22 | 45 | 19 | 7440-57-5 |   |
| B | Silicon dioxide | BOX, mask and passivation | 1.5 | 90 | 2.2 | 7631-86-9 |   |
| B | AlN seed / Mo bottom electrode | Electrode | 0.225 | 85 | 9.8 | 7439-98-7 |   |
| B | Al0.8Sc0.2N | Piezoelectric layer | 1 | 95 | 3.4 | 24304-00-5 (AlN) | Sc is 20 % of metal sites |
| B | Mo top electrode | Electrode | 0.2 | 50 | 10.2 | 7439-98-7 |   |
| B | Al-0.5%Cu pads | Contact | 1 | 6 | 2.7 | 7429-90-5 |   |
| C | Silicon dioxide | Cavity wall, insulation, passivation | 1.4 | 80 | 2.2 | 7631-86-9 |   |
| C | Silicon membrane | Moving plate | 2.5 | 95 | 2.33 | 7440-21-3 |   |
| C | Al-0.5%Cu | Electrode and pads | 1 | 30 | 2.7 | 7429-90-5 |   |

**Sheet: Alternates**

| Alternate parts |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Offered in section 4 of the proposal. Same footprint as the part replaced unless noted. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Option | Part | Part no. | Type | Supplier | Qty per module | Part mass (mg) | Homogeneous material | Material mass (mg) | Substance | CAS no. | Conc. (% w/w) | Exemption cited | On Candidate List | Declaration ref. | Declaration date |
| V2 | Acoustic vent, woven PET mesh, 8 mm dia. | AV-P080H | Catalog | Norcastle Filtration | 1 | 11.2 | PET mesh, silicone water-repellent finish | 6.3 | Octamethylcyclotetrasiloxane (D4) | 556-67-2 | 0.014 |   | Y | NF-PFAS-2026-04 | 2026-03-11 |
| V3 | Acoustic vent, 304 stainless mesh, 8 mm dia. | AV-S080 | Catalog | Norcastle Filtration | 1 | 38 | Stainless steel 304, uncoated | 33 | none to declare |   |   |   | N | NF-PFAS-2026-05 | 2026-03-11 |
| J2 | Board connector, 6-way header, 1.25 mm | HB125-06L | Catalog | Sefton Interconnect | 1 | 295 | LCP housing, 35 % glass | 200 | Bromine, total | 7726-95-6 | 0.004 |   | N | SI-RD-0461 | 2026-02-17 |
| J2 | Board connector, 6-way header, 1.25 mm | HB125-06L | Catalog | Sefton Interconnect | 1 | 295 | Phosphor bronze contacts, tin plated | 95 | Lead | 7439-92-1 | 0.018 |   | Y | SI-RD-0461 | 2026-02-17 |
| H2 | Gasket | TU-26118-GSK-01 | Custom | Verity Polymers | 1 | 1100 | Silicone, 40 Shore A | 1100 | Dodecamethylcyclohexasiloxane (D6) | 540-97-6 | 0.06 |   | Y | VP-SUB-0417 | 2026-05-20 |
| H2 | Conformal coat | VC-110 | Material | Verity Polymers | 1 | 120 | Acrylic, cured | 120 | none to declare |   |   |   | N | VP-SUB-0110 | 2026-05-20 |
| H2 | Screws, 2 off, M2.5 thread-forming | SS-M25-8TF | Catalog | Elkridge Circuits | 2 | 350 | Stainless steel 304 | 350 | none to declare |   |   |   | N | EC-1752-0933 | 2026-05-27 |
| H2 | Module housing for gasket, front and rear | TU-26118-HSG-03 | Custom | Elkridge Circuits (molding) | 1 | 15100 | Polypropylene, 20 % talc, grey | 15100 | none to declare |   |   |   | N | EC-1752-0921 | 2026-04-14 |

… (more columns in the original file)

## TU-CMS-P26-118\_RevB\_design\_proposal.docx

[Open the file](inputs/TU-CMS-P26-118_RevB_design_proposal.docx) · Word document, 152 KB

Design Proposal

**TS-4 Touchless Hand Sensor Module: MEMS Ultrasonic Transducer Concepts**

| **Proposal**   | **Revision** | **Date**       | **Prepared for**                           |
|----------------|--------------|----------------|--------------------------------------------|
| TU-CMS-P26-118 | B (draft)    | August 6, 2026 | Larkmoor Washroom Products, Hagerstown, MD |

Prepared by the Center for Microsystems, Tregaron University, Washington, DC.

Proposal lead: Gabriel Luna. Transducer design: Deepa Armstrong. Electronics: Nicholas Ferguson. Materials data: Leticia Bennett. Foundry partner: Catoctin MEMS Foundry, Frederick, MD (Logan Hicks).

#### 1 Introduction

Larkmoor plans to replace the infrared hand sensor in its battery-powered faucets, soap dispensers and towel dispensers with one ultrasonic module, TS-4. Infrared sensors miss dark sleeves and trigger on polished basins. An ultrasonic time-of-flight sensor does neither.

This proposal offers three MEMS transducer concepts that fit the same module. Sections 3 and 4 describe the concepts and the alternates available to them. Section 5 assesses them against Larkmoor standard LW-ES-014 Rev D. The concept recommendation is made in section 5, because clauses 3.2 and 3.3 of that standard decide how it is reached. Section 6 gives the development plan.

#### 2 Functional requirements

Agreed with Larkmoor at the June 23, 2026 review.

Table 1. Functional requirements

| **No.** | **Requirement**                                                    | **Value**                                                                                    |
|---------|--------------------------------------------------------------------|----------------------------------------------------------------------------------------------|
| R1      | Detection range, adult hand                                        | 40 to 400 mm                                                                                 |
| R2      | Echo signal margin above detection threshold at 400 mm, 5 to 45 °C | 3.0 dB or more                                                                               |
| R3      | Time from hand entering the zone to valve or motor signal          | 600 ms or less                                                                               |
| R4      | Water ingress, installed module face                               | IPX5                                                                                         |
| R5      | Supply                                                             | 3.0 V nominal from the fixture's pack of four AA alkaline cells (2 in series, 2 in parallel) |
| R6      | Design-use profile                                                 | 150 activations per day, 12 s each, every day of the year                                    |
| R7      | Service life                                                       | 10 years                                                                                     |
| R8      | Forecast volume                                                    | 600,000 modules per year from 2028, all fixture types together                               |
| R9      | Module unit cost at forecast volume                                | \$2.75 or less                                                                               |

The battery pack sits in the fixture behind its own door, and the user replaces it. The module plugs in through connector J1 and holds no battery.

#### 3 Concepts

##### 3.1 Common module

All three concepts use the same sensor board, front-end IC, housing and vent. The housing is a two-part polypropylene molding. The rear half is filled with polyurethane potting after the board goes in, which provides the water seal and strain relief. An expanded PTFE membrane covers the sound port. Figure 1 shows the arrangement. Part numbers and materials are in TU-CMS-P26-118-MD.

(picture)

Figure 1. Common module, section. Not to scale.

##### 3.2 Concept A: PZT PMUT

A piezoelectric micromachined transducer with a 2.0 µm sol-gel PZT film on a 5 µm silicon membrane. Seven elements in a hexagonal array resonate at 175 kHz. PZT has the highest transmit output of the three, so concept A has the largest signal margin and the lowest energy per measurement. Platinum and gold electrodes are needed to survive the 650 °C crystallization and to limit fatigue.

##### 3.3 Concept B: AlScN PMUT

The same array layout with a 1.0 µm aluminum scandium nitride film, 20 % scandium on metal sites, on a 4 µm membrane with molybdenum electrodes. The film is sputtered below 400 °C. Its transverse piezoelectric coefficient is much smaller than that of PZT, and the drive circuit makes up part of the difference with a 32 V burst. Receive sensitivity is good because the permittivity is low.

##### 3.4 Concept C: fusion-bonded CMUT

A capacitive transducer with a 2.5 µm silicon membrane over a vacuum gap, made by direct wafer bonding. There is no piezoelectric film and no backside cavity. The device needs a 62 V bias from a charge pump. We looked at switching the bias off between measurements and ruled it out: cycling the bias moves charge in the insulating oxide, and the detection threshold drifted by more than 3 dB in 400 hours on test devices. The bias therefore stays on.

(picture)

Figure 2. Transducer cross-sections, one element. Not to scale.

##### 3.5 Comparison as first drawn

Values are for the baseline module: ePTFE vent V1, 400 µm wafer thickness, 5 measurements per second at all times.

Table 2. Concept data, baseline module

| **Quantity**                              | **A: PZT PMUT** | **B: AlScN PMUT** | **C: CMUT**            |
|-------------------------------------------|-----------------|-------------------|------------------------|
| Die size (mm)                             | 3.0 x 3.0       | 3.2 x 3.2         | 2.8 x 2.8              |
| Signal margin at 400 mm (dB)              | 9.0             | 6.1               | 5.2                    |
| Energy per measurement, whole module (µJ) | 12              | 21                | 17                     |
| Standby power, whole module (µW)          | 9               | 9                 | 199, of which bias 190 |
| Response time (ms)                        | 240             | 240               | 240                    |
| Ingress rating                            | IPX7            | IPX7              | IPX7                   |
| Unit cost at forecast volume              | \$2.52          | \$2.38            | \$2.46                 |

Average power is energy per measurement multiplied by the mean measurement rate, plus standby power. Energy per measurement covers drive, receive, conversion and processing. Standby power covers the clock, the regulator and, in concept C, the bias.

Gas, chemical, yield and energy data for the three wafer flows are in foundry document CMF-PD-2217 issue 3.

#### 4 Design and process alternates

Each alternate below has been built or tested by us, Catoctin or the part supplier. Changes in signal margin and unit cost are relative to the baseline item and add together. Where no effect is listed, there is none.

##### 4.1 Acoustic vent

Table 3. Vent options, all concepts

| **Option**    | **Vent**                                        | **Ingress rating** | **Signal margin** | **Unit cost** |
|---------------|-------------------------------------------------|--------------------|-------------------|---------------|
| V1 (baseline) | Expanded PTFE membrane                          | IPX7               | 0                 | 0             |
| V2            | Woven PET mesh, silicone water-repellent finish | IPX5               | -1.4 dB           | +\$0.03       |
| V3            | Stainless steel mesh, uncoated                  | IPX4               | -2.4 dB           | +\$0.06       |

##### 4.2 Back cavity, concepts A and B

The baseline etches the cavity through a 400 µm handle in the DRIE tool.

Table 4. Back cavity options

| **Option**    | **Change**                                                                                                                                                                                    | **Effect**                                                                                                                                                                                                                                                                          |
|---------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| D0 (baseline) | Backgrind to 400 µm, Bosch etch 430 cycles plus 40 over-etch                                                                                                                                  | Baseline                                                                                                                                                                                                                                                                            |
| D1            | Backgrind to 280 µm. Main etch falls from 430 to 301 cycles with the same recipe; the 40 over-etch cycles stay.                                                                               | Shorter cavity tube costs 0.6 dB of signal margin. Fab electricity 651 kWh per wafer for A, 556 for B. Die count and yields unchanged over two pilot lots. +\$0.05.                                                                                                                 |
| D2            | KOH etch from the back, with a sealed chuck to protect the front. Both DRIE steps and the plasma clean that follows them are removed. Hard-mask deposition, chamber clean and mask open stay. | Sloped (111) walls need a larger die: 4.5 x 4.5 mm for B, 1,303 gross die per wafer. Probe and assembly yields unchanged. Fab electricity 572 kWh per wafer. KOH 30 %, 0.60 L per wafer, acid neutralization on site. +\$0.71. Not offered for A, because the PZT edge is attacked. |

##### 4.3 Lift-off remover, concepts A and B

Option S1 replaces NMP with a DMSO-based remover (dimethyl sulfoxide, CAS 67-68-5), 1.10 L per wafer, to solvent waste and fuel blending. Catoctin qualified it for molybdenum and aluminum lift-off in October 2025. It left metal flags on gold over TiW, and no qualification for that metal is planned. Unit cost +\$0.01.

##### 4.4 Board connector, all concepts

Option J2 is the same header from the same supplier with a liquid-crystal polymer housing, part HB125-06L. The footprint and mating half are the same. Unit cost +\$0.04.

##### 4.5 Module sealing, all concepts

Option H2 replaces the potting with a silicone gasket, two stainless thread-forming screws and an acrylic conformal coat on the board. Six modules passed IPX5 in May 2026 with the port blanked. The board came out in 25 to 35 seconds with a Torx T8 driver. A new housing tool is needed, and the development price in section 6 includes it. The drawing can still be changed, for example to add marking, at no cost until the tool is ordered. Unit cost +\$0.09.

##### 4.6 Measurement schedule, all concepts

Option F2 measures twice a second while no hand is present and eight times a second during each activation (12 s by R6). It is a firmware change. The longest response time becomes 540 ms. Unit cost is unchanged.

#### 5 Environmental considerations

*\[To be added at revision C. Contents as LW-ES-014 Rev D, section 6.\]*

#### 6 Development plan and price

The work runs in three stages from the date of Larkmoor's order. The price is the same for each concept.

Table 5. Stages

| **Stage**     | **Content**                                                                                  | **Duration** | **Price** |
|---------------|----------------------------------------------------------------------------------------------|--------------|-----------|
| 1\. Design    | Layout, process freeze, housing tool order, module design review                             | 14 weeks     | \$212,000 |
| 2\. Prototype | Two wafer lots, 400 modules, range and ingress tests                                         | 26 weeks     | \$486,000 |
| 3\. Pilot     | Three wafer lots, 5,000 modules, 1,000 h reliability tests, transfer to Larkmoor's assembler | 30 weeks     | \$655,000 |

This proposal is open for acceptance until October 30, 2026.

#### 7 Referenced documents

- LW-ES-014 Rev D, Environmental Design Requirements for Electronic Components and Modules, Larkmoor, March 2, 2026

- CMF-PD-2217 issue 3, TS-4 candidate process flows: gas, chemical and energy data, Catoctin MEMS Foundry, August 5, 2026

- TU-CMS-P26-118-MD issue B, TS-4 sensor module: material declaration summary, Tregaron University, August 6, 2026
