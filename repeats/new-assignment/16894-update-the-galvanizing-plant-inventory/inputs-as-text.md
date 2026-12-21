# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## GSGC\_LCI\_DB\_v2025.1.xlsx

[Open the file](inputs/GSGC_LCI_DB_v2025.1.xlsx) · Excel workbook, 136 KB

**Sheet: README**

| Gulf States Galvanizers Council |   |
|---|---|
| Member Plant Life Cycle Inventory Database |   |
| Version | v2025.1 |
| Release date | 2025-05-02 |
| Data years covered | 2022, 2023, 2024 |
| Latest data year | 2024 (6 plants) |
| Prepared by | Mei White |
| Scope | Batch hot-dip galvanizing, gate to gate, per 1,000 kg galvanized steel out |
| Rules | GSGC LCI Data Manual, current revision |
| Use | Source for the GSGC industry-average EPD model. Plant-level rows are member confidential. Only Averages may leave the Council. |
| Table | Contents |
| Plants | One row per participating plant |
| PlantYear | One row per plant and data year loaded, with burner code |
| Flows | Flow list, standard units, zinc contents |
| UnitConv | Reported unit to standard unit |
| EmisFactors | Combustion emission factors |
| Activity | Everything the plants reported, one value per row |
| Inventory | Annual total and per 1,000 kg, by plant, year and flow |
| Averages | Production-weighted average, range and count, by year and flow |
| Zn\_Balance | Zinc closure by plant and year |
| QA\_Log | Flags raised by the checks and how each was settled |
| Change\_Log | What changed in each release |

**Sheet: Plants**

| Plant\_ID | Company | City | State | Grid\_Subregion | Kettle\_LxWxD\_ft | Pickle\_Acid | LCI\_Program\_Since | First\_Data\_Year | Status | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| P01 | Buffalo Bayou Galvanizing | Houston | TX | ERCT | 50 x 6 x 10 | HCl | 2021 | 2022 | Active |   |
| P02 | Calcasieu Zinc Coaters | Sulphur | LA | SRMV | 42 x 5 x 8.5 | HCl | 2021 | 2022 | Active | Entergy Louisiana. In-house spent acid storage, two pickups a month. |
| P03 | Brenham Galvanizing Co. | Brenham | TX | ERCT | 30 x 4.5 x 7 | HCl | 2021 | 2022 | Active | Return comes in by email through Member Services. |
| P04 | Golden Triangle Galvanizers | Beaumont | TX | SRMV | 36 x 5 x 8 | HCl | 2021 | 2022 | Closed | Ceased production 2024-11-15. Last return covers 1 Jan to 15 Nov 2024. |
| P05 | Mobile River Galvanizing | Theodore | AL | SRSO | 45 x 6 x 9 | H2SO4 | 2021 | 2022 | Active | Sulfuric shop. Reports gas in Mcf with the utility's average heat content. |
| P06 | Port Allen Hot-Dip | Port Allen | LA | SRMV | 40 x 5 x 8 | HCl | 2022 | 2023 | Active | Files on the printed form. |

**Sheet: PlantYear**

| Key | Plant\_ID | Data\_Year | Burner\_Code | Return\_Ref | Return\_Format | Received | Loaded | Load\_Status |
|---|---|---|---|---|---|---|---|---|
| P01-2022 | P01 | 2022 | STD | LCI-2/2022/P01 | Excel | 2023-03-06 | 2023-05-15 | Complete |
| P02-2022 | P02 | 2022 | STD | LCI-2/2022/P02 | Excel | 2023-03-15 | 2023-05-16 | Complete |
| P03-2022 | P03 | 2022 | STD | LCI-2/2022/P03 | Email | 2023-03-30 | 2023-05-17 | Complete |
| P04-2022 | P04 | 2022 | STD | LCI-2/2022/P04 | Excel | 2023-03-09 | 2023-05-15 | Complete |
| P05-2022 | P05 | 2022 | LNB | LCI-2/2022/P05 | Excel | 2023-03-22 | 2023-05-16 | Complete |
| P01-2023 | P01 | 2023 | STD | LCI-2/2023/P01 | Excel | 2024-02-26 | 2024-04-17 | Complete |
| P02-2023 | P02 | 2023 | STD | LCI-2/2023/P02 | Excel | 2024-03-06 | 2024-04-18 | Complete |
| P03-2023 | P03 | 2023 | STD | LCI-2/2023/P03 | Email | 2024-03-21 | 2024-04-19 | Complete |
| P04-2023 | P04 | 2023 | STD | LCI-2/2023/P04 | Excel | 2024-02-29 | 2024-04-17 | Complete |
| P05-2023 | P05 | 2023 | LNB | LCI-2/2023/P05 | Excel | 2024-03-13 | 2024-04-18 | Complete |
| P06-2023 | P06 | 2023 | STD | LCI-2/2023/P06 | PDF | 2024-03-08 | 2024-04-19 | Complete |
| P01-2024 | P01 | 2024 | STD | LCI-2/2024/P01 | Excel | 2025-03-03 | 2025-04-21 | Complete |
| P02-2024 | P02 | 2024 | STD | LCI-2/2024/P02 | Excel | 2025-03-12 | 2025-04-22 | Complete |
| P03-2024 | P03 | 2024 | STD | LCI-2/2024/P03 | Email | 2025-03-27 | 2025-04-23 | Complete |
| P04-2024 | P04 | 2024 | STD | LCI-2/2024/P04 | Excel | 2025-03-06 | 2025-04-21 | Complete |
| P05-2024 | P05 | 2024 | LNB | LCI-2/2024/P05 | Excel | 2025-03-19 | 2025-04-22 | Complete |
| P06-2024 | P06 | 2024 | STD | LCI-2/2024/P06 | PDF | 2025-03-14 | 2025-04-23 | Complete |

**Sheet: Flows**

| Flow\_ID | Flow\_Name | Direction | Std\_Unit | Category | CAS | Required | Zn\_Content | Note |
|---|---|---|---|---|---|---|---|---|
| I-01 | Steel, black, to galvanizing | Input | kg | Material |   | Y |   | Weight before pickling |
| I-02 | Zinc slab, SHG | Input | kg | Material | 7440-66-6 | Y | 0.9999 | ASTM B6 Special High Grade |
| I-03 | Zinc slab, PW | Input | kg | Material | 7440-66-6 | Y | 0.985 | ASTM B6 Prime Western, nominal Zn |
| I-04 | Electricity, purchased from grid | Input | kWh | Energy |   | Y |   | Subregion is in Plants |
| I-05 | Natural gas | Input | MJ HHV | Energy |   | Y |   | Kettle furnace, dryer, tank heating |
| I-06 | Propane | Input | MJ HHV | Energy | 74-98-6 | Y |   | Forklifts |
| I-07 | Diesel | Input | MJ HHV | Energy |   | Y |   | Yard equipment only; freight is out of scope |
| I-08 | Hydrochloric acid, as 100% HCl | Input | kg | Chemical | 7647-01-0 | Y |   |   |
| I-09 | Sulfuric acid, as 100% H2SO4 | Input | kg | Chemical | 7664-93-9 | Y |   |   |
| I-10 | Sodium hydroxide, as 100% NaOH | Input | kg | Chemical | 1310-73-2 | Y |   |   |
| I-11 | Flux, zinc ammonium chloride | Input | kg | Chemical | 52628-25-8 | Y |   | Not counted in the zinc balance |
| I-12 | Tie wire, steel | Input | kg | Material |   | Y |   |   |
| I-13 | Water, municipal | Input | m3 | Water | 7732-18-5 | Y |   |   |
| I-14 | Water, well | Input | m3 | Water | 7732-18-5 | Y |   |   |
| O-01 | Steel, hot-dip galvanized (reference flow) | Output | kg | Product |   | Y |   | White weight |
| O-02 | Zinc dross, to recycling | Output | kg | By-product |   | Y | 0.95 | Net weight |
| O-03 | Zinc ash (skimmings), to recycling | Output | kg | By-product |   | Y | 0.8 | Net weight |
| O-04 | Spent pickle acid, off-site | Output | kg | Waste |   | Y |   | Solution weight |
| O-05 | Tank sludge and filter cake | Output | kg | Waste |   | Y |   | As shipped |
| O-06 | Baghouse dust | Output | kg | Waste |   | Y |   | Too small to count in the zinc balance |
| O-07 | Wire and steel scrap, to recycling | Output | kg | By-product |   | Y |   |   |
| O-08 | Wastewater, to sewer | Output | m3 | Water |   | Y |   |   |
| A-01 | Carbon dioxide, fossil | Output | kg | Air | 124-38-9 | Calc |   | From EmisFactors |
| A-02 | Methane, fossil | Output | kg | Air | 74-82-8 | Calc |   | From EmisFactors |
| A-03 | Nitrous oxide | Output | kg | Air | 10024-97-2 | Calc |   | From EmisFactors |
| A-04 | Nitrogen oxides, as NO2 | Output | kg | Air | 10102-44-0 | Calc |   | Depends on burner code in PlantYear |
| A-05 | Carbon monoxide | Output | kg | Air | 630-08-0 | Calc |   | From EmisFactors |
| A-06 | Sulfur dioxide | Output | kg | Air | 7446-09-5 | Calc |   | From EmisFactors |
| A-07 | VOC | Output | kg | Air |   | Calc |   | From EmisFactors |
| A-08 | Particulates, combustion | Output | kg | Air |   | Calc |   | Filterable + condensable |
| A-09 | Particulates, kettle | Output | kg | Air |   | Y |   | As reported by plant |
| A-10 | Hydrogen chloride | Output | kg | Air | 7647-01-0 | Y |   | As reported by plant |
| A-11 | Sulfuric acid mist | Output | kg | Air | 7664-93-9 | Y |   | As reported by plant |

**Sheet: UnitConv**

| Conv\_ID | Applies\_To | From\_Unit | To\_Unit | Factor | Basis |
|---|---|---|---|---|---|
| C-00 | Any | (std unit) | (std unit) | 1 | Already in the standard unit |
| C-01 | Any mass | lb | kg | 0.4536 | Exact |
| C-02 | Any mass | short ton | kg | 907.185 | Exact |
| C-03 | Natural gas | MMBtu | MJ HHV | 1055.06 | 1 Btu(IT) = 1055.056 J. Same factor for Dth |
| C-04 | Natural gas | Mcf | MJ HHV | 1082.49 | Default heat content 1,026 Btu/scf, 40 CFR 98 Table C-1 |
| C-05 | Natural gas | Ccf | MJ HHV | 108.249 | Default heat content 1,026 Btu/scf, 40 CFR 98 Table C-1 |
| C-06 | Propane | gal | MJ HHV | 96.0101 | 0.091 MMBtu/gal, 40 CFR 98 Table C-1 |
| C-07 | Diesel | gal | MJ HHV | 145.598 | 0.138 MMBtu/gal (No. 2), 40 CFR 98 Table C-1 |
| C-08 | HCl 22 Be | gal | kg (100%) | 1.5699 | 9.83 lb/gal, 35.21% HCl |
| C-09 | H2SO4 66 Be | gal | kg (100%) | 6.4674 | 15.30 lb/gal, 93.19% H2SO4 |
| C-10 | NaOH 50% liquid | gal | kg (100%) | 2.8939 | 12.76 lb/gal, 50% NaOH |
| C-11 | NaOH dry bead | lb | kg (100%) | 0.4445 | 98% NaOH |
| C-12 | Water | 1,000 gal | m3 | 3.7854 | Exact to 7 figures |
| C-13 | Spent pickle acid | gal | kg | 4.5359 | Default 10.0 lb/gal when no manifest weight |
| C-14 | Water | 100 cu ft | m3 | 2.8317 | Exact to 7 figures |
| C-15 | Natural gas, P05 2022 | Mcf | MJ HHV | 1087.76 | Utility average 1,031 Btu/cf |
| C-16 | Natural gas, P05 2023 | Mcf | MJ HHV | 1085.65 | Utility average 1,029 Btu/cf |
| C-17 | Natural gas, P05 2024 | Mcf | MJ HHV | 1089.87 | Utility average 1,033 Btu/cf |

**Sheet: EmisFactors**

| EF\_ID | Flow\_ID | Fuel\_Flow\_ID | Burner\_Code | Source\_Value | Source\_Unit | kg\_per\_MJ\_HHV | Source |
|---|---|---|---|---|---|---|---|
| EF-01 | A-01 | I-05 | ANY | 53.06 | kg/MMBtu HHV | 0.0503 | 40 CFR 98 Table C-1 |
| EF-02 | A-01 | I-06 | ANY | 62.87 | kg/MMBtu HHV | 0.0596 | 40 CFR 98 Table C-1 |
| EF-03 | A-01 | I-07 | ANY | 73.96 | kg/MMBtu HHV | 0.0701 | 40 CFR 98 Table C-1 |
| EF-04 | A-02 | I-05 | ANY | 0.001 | kg/MMBtu HHV | 0 | 40 CFR 98 Table C-2 |
| EF-05 | A-02 | I-06 | ANY | 0.003 | kg/MMBtu HHV | 0 | 40 CFR 98 Table C-2 |
| EF-06 | A-02 | I-07 | ANY | 0.003 | kg/MMBtu HHV | 0 | 40 CFR 98 Table C-2 |
| EF-07 | A-03 | I-05 | ANY | 0.0001 | kg/MMBtu HHV | 0 | 40 CFR 98 Table C-2 |
| EF-08 | A-03 | I-06 | ANY | 0.0006 | kg/MMBtu HHV | 0 | 40 CFR 98 Table C-2 |
| EF-09 | A-03 | I-07 | ANY | 0.0006 | kg/MMBtu HHV | 0 | 40 CFR 98 Table C-2 |
| EF-10 | A-04 | I-05 | STD | 100 | lb/10^6 scf | 0 | AP-42 Section 1.4, Table 1.4-1 (7/98), at 1,020 Btu/scf |
| EF-11 | A-04 | I-05 | LNB | 50 | lb/10^6 scf | 0 | AP-42 Section 1.4, Table 1.4-1 (7/98), at 1,020 Btu/scf |
| EF-12 | A-05 | I-05 | ANY | 84 | lb/10^6 scf | 0 | AP-42 Section 1.4, Table 1.4-1 (7/98), at 1,020 Btu/scf |
| EF-13 | A-06 | I-05 | ANY | 0.6 | lb/10^6 scf | 0 | AP-42 Section 1.4, Table 1.4-2 (7/98), at 1,020 Btu/scf |
| EF-14 | A-07 | I-05 | ANY | 5.5 | lb/10^6 scf | 0 | AP-42 Section 1.4, Table 1.4-2 (7/98), at 1,020 Btu/scf |
| EF-15 | A-08 | I-05 | ANY | 7.6 | lb/10^6 scf | 0 | AP-42 Section 1.4, Table 1.4-2 (7/98), at 1,020 Btu/scf |

**Sheet: Activity**

| Rec\_ID | Plant\_ID | Data\_Year | Flow\_ID | Flow\_Name | Rep\_Value | Rep\_Unit | Conv\_ID | Conv\_Factor | Std\_Value | Std\_Unit | DQ | Source\_Ref | Rev | Status | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R0001 | P01 | 2022 | I-01 | Steel, black, to galvanizing | 34110 | short ton | C-02 | 907.185 | 30,944,071.48 | kg | M | LCI-2/2022/P01 B1 | 1 | A |   |
| R0002 | P01 | 2022 | I-02 | Zinc slab, SHG | 4542860 | lb | C-01 | 0.4536 | 2,060,606.63 | kg | M | LCI-2/2022/P01 C1 | 1 | A |   |
| R0003 | P01 | 2022 | I-03 | Zinc slab, PW | 0 | lb | C-01 | 0.4536 | 0 | kg | M | LCI-2/2022/P01 C2 | 1 | A |   |
| R0004 | P01 | 2022 | I-04 | Electricity, purchased from grid | 1507860 | kWh | C-00 | 1 | 1507860 | kWh | M | LCI-2/2022/P01 D1 | 1 | A |   |
| R0005 | P01 | 2022 | I-05 | Natural gas | 52215 | MMBtu | C-03 | 1055.06 | 55,089,749.04 | MJ HHV | M | LCI-2/2022/P01 D2 | 1 | A |   |
| R0006 | P01 | 2022 | I-06 | Propane | 9927 | gal | C-06 | 96.0101 | 953092 | MJ HHV | M | LCI-2/2022/P01 D3 | 1 | A |   |
| R0007 | P01 | 2022 | I-07 | Diesel | 13945 | gal | C-07 | 145.598 | 2,030,360.32 | MJ HHV | M | LCI-2/2022/P01 D4 | 1 | A |   |
| R0008 | P01 | 2022 | I-08 | Hydrochloric acid, as 100% HCl | 188170 | gal | C-08 | 1.5699 | 295417 | kg | M | LCI-2/2022/P01 E1 | 1 | A |   |
| R0009 | P01 | 2022 | I-09 | Sulfuric acid, as 100% H2SO4 | 0 | gal | C-09 | 6.4674 | 0 | kg | M | LCI-2/2022/P01 E2 | 1 | A |   |
| R0010 | P01 | 2022 | I-10 | Sodium hydroxide, as 100% NaOH | 8650 | gal | C-10 | 2.8939 | 25032.4 | kg | M | LCI-2/2022/P01 E3 | 1 | A |   |
| R0011 | P01 | 2022 | I-11 | Flux, zinc ammonium chloride | 136800 | lb | C-01 | 0.4536 | 62051.4 | kg | M | LCI-2/2022/P01 E4 | 1 | A |   |
| R0012 | P01 | 2022 | I-12 | Tie wire, steel | 114820 | lb | C-01 | 0.4536 | 52081.5 | kg | M | LCI-2/2022/P01 E5 | 1 | A |   |
| R0013 | P01 | 2022 | I-13 | Water, municipal | 986 | 1,000 gal | C-12 | 3.7854 | 3732.42 | m3 | M | LCI-2/2022/P01 F1 | 1 | A |   |
| R0014 | P01 | 2022 | I-14 | Water, well | 0 | 1,000 gal | C-12 | 3.7854 | 0 | m3 | M | LCI-2/2022/P01 F2 | 1 | A |   |
| R0015 | P01 | 2022 | O-01 | Steel, hot-dip galvanized (reference flow) | 35887 | short ton | C-02 | 907.185 | 32,556,138.76 | kg | M | LCI-2/2022/P01 B2 | 1 | A |   |
| R0016 | P01 | 2022 | O-02 | Zinc dross, to recycling | 487840 | lb | C-01 | 0.4536 | 221281 | kg | M | LCI-2/2022/P01 G1 | 1 | A |   |
| R0017 | P01 | 2022 | O-03 | Zinc ash (skimmings), to recycling | 576700 | lb | C-01 | 0.4536 | 261587 | kg | M | LCI-2/2022/P01 G2 | 1 | A |   |
| R0018 | P01 | 2022 | O-04 | Spent pickle acid, off-site | 2233060 | lb | C-01 | 0.4536 | 1,012,898.98 | kg | M | LCI-2/2022/P01 G3 | 1 | A |   |
| R0019 | P01 | 2022 | O-05 | Tank sludge and filter cake | 81180 | lb | C-01 | 0.4536 | 36822.6 | kg | M | LCI-2/2022/P01 G4 | 1 | A |   |
| R0020 | P01 | 2022 | O-06 | Baghouse dust | 25670 | lb | C-01 | 0.4536 | 11643.7 | kg | M | LCI-2/2022/P01 G5 | 1 | A |   |
| R0021 | P01 | 2022 | O-07 | Wire and steel scrap, to recycling | 165960 | lb | C-01 | 0.4536 | 75278.2 | kg | M | LCI-2/2022/P01 G6 | 1 | A |   |
| R0022 | P01 | 2022 | O-08 | Wastewater, to sewer | 0 | 1,000 gal | C-12 | 3.7854 | 0 | m3 | M | LCI-2/2022/P01 F3 | 1 | A |   |
| R0023 | P01 | 2022 | A-09 | Particulates, kettle | 4154 | lb | C-01 | 0.4536 | 1884.22 | kg | C | LCI-2/2022/P01 H1 | 1 | A |   |
| R0024 | P01 | 2022 | A-10 | Hydrogen chloride | 2248 | lb | C-01 | 0.4536 | 1019.68 | kg | C | LCI-2/2022/P01 H2 | 1 | A |   |
| R0025 | P01 | 2022 | A-11 | Sulfuric acid mist | 0 | lb | C-01 | 0.4536 | 0 | kg | C | LCI-2/2022/P01 H3 | 1 | A |   |
| R0026 | P02 | 2022 | I-01 | Steel, black, to galvanizing | 22840 | short ton | C-02 | 907.185 | 20,720,099.46 | kg | M | LCI-2/2022/P02 B1 | 1 | A |   |
| R0027 | P02 | 2022 | I-02 | Zinc slab, SHG | 3033750 | lb | C-01 | 0.4536 | 1,376,085.85 | kg | M | LCI-2/2022/P02 C1 | 1 | A |   |
| R0028 | P02 | 2022 | I-03 | Zinc slab, PW | 0 | lb | C-01 | 0.4536 | 0 | kg | M | LCI-2/2022/P02 C2 | 1 | A |   |
| R0029 | P02 | 2022 | I-04 | Electricity, purchased from grid | 1223160 | kWh | C-00 | 1 | 1223160 | kWh | M | LCI-2/2022/P02 D1 | 1 | A |   |
| R0030 | P02 | 2022 | I-05 | Natural gas | 40638 | Mcf | C-04 | 1082.49 | 43,990,125.24 | MJ HHV | M | LCI-2/2022/P02 D2 | 1 | A |   |
| R0031 | P02 | 2022 | I-06 | Propane | 7446 | gal | C-06 | 96.0101 | 714891 | MJ HHV | M | LCI-2/2022/P02 D3 | 1 | A |   |
| R0032 | P02 | 2022 | I-07 | Diesel | 7328 | gal | C-07 | 145.598 | 1,066,940.15 | MJ HHV | M | LCI-2/2022/P02 D4 | 1 | A |   |
| R0033 | P02 | 2022 | I-08 | Hydrochloric acid, as 100% HCl | 135660 | gal | C-08 | 1.5699 | 212979 | kg | M | LCI-2/2022/P02 E1 | 1 | A |   |
| R0034 | P02 | 2022 | I-09 | Sulfuric acid, as 100% H2SO4 | 0 | gal | C-09 | 6.4674 | 0 | kg | M | LCI-2/2022/P02 E2 | 1 | A |   |
| R0035 | P02 | 2022 | I-10 | Sodium hydroxide, as 100% NaOH | 73350 | lb | C-11 | 0.4445 | 32605.6 | kg | M | LCI-2/2022/P02 E3 | 1 | A |   |
| R0036 | P02 | 2022 | I-11 | Flux, zinc ammonium chloride | 100950 | lb | C-01 | 0.4536 | 45790.1 | kg | M | LCI-2/2022/P02 E4 | 1 | A |   |
| R0037 | P02 | 2022 | I-12 | Tie wire, steel | 88810 | lb | C-01 | 0.4536 | 40283.5 | kg | E | LCI-2/2022/P02 E5 | 1 | A |   |
| R0038 | P02 | 2022 | I-13 | Water, municipal | 850.6 | 1,000 gal | C-12 | 3.7854 | 3219.87 | m3 | M | LCI-2/2022/P02 F1 | 1 | A |   |
| R0039 | P02 | 2022 | I-14 | Water, well | 0 | 1,000 gal | C-12 | 3.7854 | 0 | m3 | M | LCI-2/2022/P02 F2 | 1 | A |   |
| R0040 | P02 | 2022 | O-01 | Steel, hot-dip galvanized (reference flow) | 24071 | short ton | C-02 | 907.185 | 21,836,843.88 | kg | M | LCI-2/2022/P02 B2 | 1 | A |   |
| R0041 | P02 | 2022 | O-02 | Zinc dross, to recycling | 291180 | lb | C-01 | 0.4536 | 132077 | kg | M | LCI-2/2022/P02 G1 | 1 | A |   |
| R0042 | P02 | 2022 | O-03 | Zinc ash (skimmings), to recycling | 207 | short ton | C-02 | 907.185 | 187787 | kg | M | LCI-2/2022/P02 G2 | 1 | A |   |
| R0043 | P02 | 2022 | O-04 | Spent pickle acid, off-site | 1834540 | lb | C-01 | 0.4536 | 832133 | kg | M | LCI-2/2022/P02 G3 | 1 | A |   |
| R0044 | P02 | 2022 | O-05 | Tank sludge and filter cake | 74980 | lb | C-01 | 0.4536 | 34010.4 | kg | M | LCI-2/2022/P02 G4 | 1 | A |   |
| R0045 | P02 | 2022 | O-06 | Baghouse dust | 14110 | lb | C-01 | 0.4536 | 6400.19 | kg | M | LCI-2/2022/P02 G5 | 1 | A |   |
| R0046 | P02 | 2022 | O-07 | Wire and steel scrap, to recycling | 131340 | lb | C-01 | 0.4536 | 59574.8 | kg | M | LCI-2/2022/P02 G6 | 1 | A |   |
| R0047 | P02 | 2022 | O-08 | Wastewater, to sewer | 224.4 | 1,000 gal | C-12 | 3.7854 | 849.447 | m3 | M | LCI-2/2022/P02 F3 | 1 | A |   |
| R0048 | P02 | 2022 | A-09 | Particulates, kettle | 3351 | lb | C-01 | 0.4536 | 1519.99 | kg | C | LCI-2/2022/P02 H1 | 1 | A |   |
| R0049 | P02 | 2022 | A-10 | Hydrogen chloride | 2017 | lb | C-01 | 0.4536 | 914.896 | kg | C | LCI-2/2022/P02 H2 | 1 | A |   |
| R0050 | P02 | 2022 | A-11 | Sulfuric acid mist | 0 | lb | C-01 | 0.4536 | 0 | kg | C | LCI-2/2022/P02 H3 | 1 | A |   |
| R0051 | P03 | 2022 | I-01 | Steel, black, to galvanizing | 12960 | short ton | C-02 | 907.185 | 11,757,114.23 | kg | M | LCI-2/2022/P03 B1 | 1 | A |   |
| R0052 | P03 | 2022 | I-02 | Zinc slab, SHG | 1755020 | lb | C-01 | 0.4536 | 796064 | kg | M | LCI-2/2022/P03 C1 | 1 | A |   |
| R0053 | P03 | 2022 | I-03 | Zinc slab, PW | 0 | lb | C-01 | 0.4536 | 0 | kg | M | LCI-2/2022/P03 C2 | 1 | A |   |
| R0054 | P03 | 2022 | I-04 | Electricity, purchased from grid | 606500 | kWh | C-00 | 1 | 606500 | kWh | M | LCI-2/2022/P03 D1 | 1 | A |   |
| R0055 | P03 | 2022 | I-05 | Natural gas | 27007 | MMBtu | C-03 | 1055.06 | 28,493,897.39 | MJ HHV | M | LCI-2/2022/P03 D2 | 1 | A |   |
| R0056 | P03 | 2022 | I-06 | Propane | 5316 | gal | C-06 | 96.0101 | 510390 | MJ HHV | M | LCI-2/2022/P03 D3 | 1 | A |   |
| R0057 | P03 | 2022 | I-07 | Diesel | 5727 | gal | C-07 | 145.598 | 833838 | MJ HHV | M | LCI-2/2022/P03 D4 | 1 | A |   |
| R0058 | P03 | 2022 | I-08 | Hydrochloric acid, as 100% HCl | 70150 | gal | C-08 | 1.5699 | 110132 | kg | M | LCI-2/2022/P03 E1 | 1 | A |   |
| R0059 | P03 | 2022 | I-09 | Sulfuric acid, as 100% H2SO4 | 0 | gal | C-09 | 6.4674 | 0 | kg | M | LCI-2/2022/P03 E2 | 1 | A |   |

… (366 more rows in the original file)

**Sheet: Inventory**

| Plant\_ID | Data\_Year | Flow\_ID | Flow\_Name | Std\_Unit | Annual\_Total | Per\_1000kg |
|---|---|---|---|---|---|---|
| P01 | 2022 | I-01 | Steel, black, to galvanizing | kg | 30,944,071.48 | 950.484 |
| P01 | 2022 | I-02 | Zinc slab, SHG | kg | 2,060,606.63 | 63.294 |
| P01 | 2022 | I-03 | Zinc slab, PW | kg | 0 | 0 |
| P01 | 2022 | I-04 | Electricity, purchased from grid | kWh | 1507860 | 46.3157 |
| P01 | 2022 | I-05 | Natural gas | MJ HHV | 55,089,749.04 | 1692.15 |
| P01 | 2022 | I-06 | Propane | MJ HHV | 953092 | 29.2753 |
| P01 | 2022 | I-07 | Diesel | MJ HHV | 2,030,360.32 | 62.3649 |
| P01 | 2022 | I-08 | Hydrochloric acid, as 100% HCl | kg | 295417 | 9.0741 |
| P01 | 2022 | I-09 | Sulfuric acid, as 100% H2SO4 | kg | 0 | 0 |
| P01 | 2022 | I-10 | Sodium hydroxide, as 100% NaOH | kg | 25032.4 | 0.7689 |
| P01 | 2022 | I-11 | Flux, zinc ammonium chloride | kg | 62051.4 | 1.906 |
| P01 | 2022 | I-12 | Tie wire, steel | kg | 52081.5 | 1.5997 |
| P01 | 2022 | I-13 | Water, municipal | m3 | 3732.42 | 0.1146 |
| P01 | 2022 | I-14 | Water, well | m3 | 0 | 0 |
| P01 | 2022 | O-01 | Steel, hot-dip galvanized (reference flow) | kg | 32,556,138.76 | 1000 |
| P01 | 2022 | O-02 | Zinc dross, to recycling | kg | 221281 | 6.7969 |
| P01 | 2022 | O-03 | Zinc ash (skimmings), to recycling | kg | 261587 | 8.0349 |
| P01 | 2022 | O-04 | Spent pickle acid, off-site | kg | 1,012,898.98 | 31.1124 |
| P01 | 2022 | O-05 | Tank sludge and filter cake | kg | 36822.6 | 1.1311 |
| P01 | 2022 | O-06 | Baghouse dust | kg | 11643.7 | 0.3577 |
| P01 | 2022 | O-07 | Wire and steel scrap, to recycling | kg | 75278.2 | 2.3123 |
| P01 | 2022 | O-08 | Wastewater, to sewer | m3 | 0 | 0 |
| P01 | 2022 | A-01 | Carbon dioxide, fossil | kg | 2,969,651.32 | 91.2163 |
| P01 | 2022 | A-02 | Methane, fossil | kg | 60.6983 | 0.0019 |
| P01 | 2022 | A-03 | Nitrous oxide | kg | 6.9182 | 0.0002 |
| P01 | 2022 | A-04 | Nitrogen oxides, as NO2 | kg | 2321.99 | 0.0713 |
| P01 | 2022 | A-05 | Carbon monoxide | kg | 1950.47 | 0.0599 |
| P01 | 2022 | A-06 | Sulfur dioxide | kg | 13.932 | 0.0004 |
| P01 | 2022 | A-07 | VOC | kg | 127.71 | 0.0039 |
| P01 | 2022 | A-08 | Particulates, combustion | kg | 176.471 | 0.0054 |
| P01 | 2022 | A-09 | Particulates, kettle | kg | 1884.22 | 0.0579 |
| P01 | 2022 | A-10 | Hydrogen chloride | kg | 1019.68 | 0.0313 |
| P01 | 2022 | A-11 | Sulfuric acid mist | kg | 0 | 0 |
| P02 | 2022 | I-01 | Steel, black, to galvanizing | kg | 20,720,099.46 | 948.86 |
| P02 | 2022 | I-02 | Zinc slab, SHG | kg | 1,376,085.85 | 63.0167 |
| P02 | 2022 | I-03 | Zinc slab, PW | kg | 0 | 0 |
| P02 | 2022 | I-04 | Electricity, purchased from grid | kWh | 1223160 | 56.0136 |
| P02 | 2022 | I-05 | Natural gas | MJ HHV | 43,990,125.24 | 2014.49 |
| P02 | 2022 | I-06 | Propane | MJ HHV | 714891 | 32.7378 |
| P02 | 2022 | I-07 | Diesel | MJ HHV | 1,066,940.15 | 48.8596 |
| P02 | 2022 | I-08 | Hydrochloric acid, as 100% HCl | kg | 212979 | 9.7532 |
| P02 | 2022 | I-09 | Sulfuric acid, as 100% H2SO4 | kg | 0 | 0 |
| P02 | 2022 | I-10 | Sodium hydroxide, as 100% NaOH | kg | 32605.6 | 1.4931 |
| P02 | 2022 | I-11 | Flux, zinc ammonium chloride | kg | 45790.1 | 2.0969 |
| P02 | 2022 | I-12 | Tie wire, steel | kg | 40283.5 | 1.8448 |
| P02 | 2022 | I-13 | Water, municipal | m3 | 3219.87 | 0.1475 |
| P02 | 2022 | I-14 | Water, well | m3 | 0 | 0 |
| P02 | 2022 | O-01 | Steel, hot-dip galvanized (reference flow) | kg | 21,836,843.88 | 1000 |
| P02 | 2022 | O-02 | Zinc dross, to recycling | kg | 132077 | 6.0484 |
| P02 | 2022 | O-03 | Zinc ash (skimmings), to recycling | kg | 187787 | 8.5996 |
| P02 | 2022 | O-04 | Spent pickle acid, off-site | kg | 832133 | 38.1069 |
| P02 | 2022 | O-05 | Tank sludge and filter cake | kg | 34010.4 | 1.5575 |
| P02 | 2022 | O-06 | Baghouse dust | kg | 6400.19 | 0.2931 |
| P02 | 2022 | O-07 | Wire and steel scrap, to recycling | kg | 59574.8 | 2.7282 |
| P02 | 2022 | O-08 | Wastewater, to sewer | m3 | 849.447 | 0.0389 |
| P02 | 2022 | A-01 | Carbon dioxide, fossil | kg | 2,329,707.76 | 106.687 |
| P02 | 2022 | A-02 | Methane, fossil | kg | 46.7611 | 0.0021 |
| P02 | 2022 | A-03 | Nitrous oxide | kg | 5.1828 | 0.0002 |
| P02 | 2022 | A-04 | Nitrogen oxides, as NO2 | kg | 1854.15 | 0.0849 |

… (502 more rows in the original file)

**Sheet: Averages**

| Data\_Year | Flow\_ID | Flow\_Name | Std\_Unit | Wtd\_Avg\_per\_1000kg | Min\_nonzero | Max | N\_Plants\_nonzero |
|---|---|---|---|---|---|---|---|
| 2022 | I-01 | Steel, black, to galvanizing | kg | 949.763 | 948.59 | 951.472 | 5 |
| 2022 | I-02 | Zinc slab, SHG | kg | 43.6742 | 20.5195 | 64.4233 | 4 |
| 2022 | I-03 | Zinc slab, PW | kg | 20.7173 | 46.2549 | 64.6173 | 2 |
| 2022 | I-04 | Electricity, purchased from grid | kWh | 49.8194 | 45.1601 | 56.4109 | 5 |
| 2022 | I-05 | Natural gas | MJ HHV | 2003.87 | 1692.15 | 2305.94 | 5 |
| 2022 | I-06 | Propane | MJ HHV | 32.7666 | 29.2753 | 41.3045 | 5 |
| 2022 | I-07 | Diesel | MJ HHV | 59.647 | 48.8596 | 67.4803 | 5 |
| 2022 | I-08 | Hydrochloric acid, as 100% HCl | kg | 7.2482 | 8.9127 | 10.4569 | 4 |
| 2022 | I-09 | Sulfuric acid, as 100% H2SO4 | kg | 2.7341 | 11.5276 | 11.5276 | 1 |
| 2022 | I-10 | Sodium hydroxide, as 100% NaOH | kg | 0.9286 | 0.6723 | 1.4931 | 5 |
| 2022 | I-11 | Flux, zinc ammonium chloride | kg | 1.9745 | 1.8569 | 2.23 | 5 |
| 2022 | I-12 | Tie wire, steel | kg | 1.8108 | 1.5997 | 2.2876 | 5 |
| 2022 | I-13 | Water, municipal | m3 | 0.1116 | 0.0639 | 0.1475 | 5 |
| 2022 | I-14 | Water, well | m3 | 0.0202 | 0.0851 | 0.0851 | 1 |
| 2022 | O-01 | Steel, hot-dip galvanized (reference flow) | kg | 1000 | 1000 | 1000 | 5 |
| 2022 | O-02 | Zinc dross, to recycling | kg | 7.1358 | 6.0484 | 8.0121 | 5 |
| 2022 | O-03 | Zinc ash (skimmings), to recycling | kg | 8.449 | 8.0349 | 9.0984 | 5 |
| 2022 | O-04 | Spent pickle acid, off-site | kg | 33.0131 | 28.2371 | 38.1069 | 5 |
| 2022 | O-05 | Tank sludge and filter cake | kg | 1.539 | 1.1311 | 2.0154 | 5 |
| 2022 | O-06 | Baghouse dust | kg | 0.3432 | 0.2823 | 0.3977 | 5 |
| 2022 | O-07 | Wire and steel scrap, to recycling | kg | 2.5934 | 2.3123 | 3.0185 | 5 |
| 2022 | O-08 | Wastewater, to sewer | m3 | 0.0251 | 0.0382 | 0.0544 | 3 |
| 2022 | A-01 | Carbon dioxide, fossil | kg | 106.911 | 91.2163 | 123.16 | 5 |
| 2022 | A-02 | Methane, fossil | kg | 0.0022 | 0.0019 | 0.0025 | 5 |
| 2022 | A-03 | Nitrous oxide | kg | 0.0002 | 0.0002 | 0.0003 | 5 |
| 2022 | A-04 | Nitrogen oxides, as NO2 | kg | 0.074 | 0.044 | 0.0972 | 5 |
| 2022 | A-05 | Carbon monoxide | kg | 0.0709 | 0.0599 | 0.0816 | 5 |
| 2022 | A-06 | Sulfur dioxide | kg | 0.0005 | 0.0004 | 0.0006 | 5 |
| 2022 | A-07 | VOC | kg | 0.0046 | 0.0039 | 0.0053 | 5 |
| 2022 | A-08 | Particulates, combustion | kg | 0.0064 | 0.0054 | 0.0074 | 5 |
| 2022 | A-09 | Particulates, kettle | kg | 0.0683 | 0.0579 | 0.0874 | 5 |
| 2022 | A-10 | Hydrogen chloride | kg | 0.0314 | 0.0313 | 0.0546 | 4 |
| 2022 | A-11 | Sulfuric acid mist | kg | 0.0028 | 0.0116 | 0.0116 | 1 |
| 2023 | I-01 | Steel, black, to galvanizing | kg | 949.361 | 947.407 | 952.384 | 6 |
| 2023 | I-02 | Zinc slab, SHG | kg | 46.7842 | 20.1017 | 66.4246 | 5 |
| 2023 | I-03 | Zinc slab, PW | kg | 17.7853 | 45.3134 | 66.9963 | 2 |
| 2023 | I-04 | Electricity, purchased from grid | kWh | 48.2059 | 43.9974 | 55.479 | 6 |
| 2023 | I-05 | Natural gas | MJ HHV | 1955.4 | 1682.9 | 2218.06 | 6 |
| 2023 | I-06 | Propane | MJ HHV | 34.9458 | 28.3612 | 48.2322 | 6 |
| 2023 | I-07 | Diesel | MJ HHV | 56.8041 | 45.8116 | 67.3489 | 6 |
| 2023 | I-08 | Hydrochloric acid, as 100% HCl | kg | 7.5131 | 8.6811 | 10.4778 | 5 |
| 2023 | I-09 | Sulfuric acid, as 100% H2SO4 | kg | 2.4232 | 11.5163 | 11.5163 | 1 |
| 2023 | I-10 | Sodium hydroxide, as 100% NaOH | kg | 0.9345 | 0.6834 | 1.5474 | 6 |
| 2023 | I-11 | Flux, zinc ammonium chloride | kg | 2.0374 | 1.8399 | 2.3996 | 6 |
| 2023 | I-12 | Tie wire, steel | kg | 1.871 | 1.6709 | 2.2508 | 6 |
| 2023 | I-13 | Water, municipal | m3 | 0.1111 | 0.0622 | 0.1471 | 6 |
| 2023 | I-14 | Water, well | m3 | 0.0178 | 0.0844 | 0.0844 | 1 |
| 2023 | O-01 | Steel, hot-dip galvanized (reference flow) | kg | 1000 | 1000 | 1000 | 6 |
| 2023 | O-02 | Zinc dross, to recycling | kg | 7.07 | 6.5862 | 8.3962 | 6 |
| 2023 | O-03 | Zinc ash (skimmings), to recycling | kg | 8.4197 | 7.9737 | 8.9498 | 6 |
| 2023 | O-04 | Spent pickle acid, off-site | kg | 33.4222 | 27.6099 | 38.7571 | 6 |
| 2023 | O-05 | Tank sludge and filter cake | kg | 1.565 | 1.1626 | 2.09 | 6 |
| 2023 | O-06 | Baghouse dust | kg | 0.339 | 0.2945 | 0.3922 | 6 |
| 2023 | O-07 | Wire and steel scrap, to recycling | kg | 2.5597 | 2.2905 | 2.9217 | 6 |
| 2023 | O-08 | Wastewater, to sewer | m3 | 0.0254 | 0.0318 | 0.0535 | 4 |
| 2023 | A-01 | Carbon dioxide, fossil | kg | 104.404 | 90.5045 | 118.876 | 6 |
| 2023 | A-02 | Methane, fossil | kg | 0.0021 | 0.0018 | 0.0024 | 6 |
| 2023 | A-03 | Nitrous oxide | kg | 0.0002 | 0.0002 | 0.0003 | 6 |
| 2023 | A-04 | Nitrogen oxides, as NO2 | kg | 0.0736 | 0.0418 | 0.0935 | 6 |

… (40 more rows in the original file)

**Sheet: Zn\_Balance**

| Plant\_ID | Data\_Year | Zn\_In\_kg | Zn\_On\_Product\_kg | Zn\_In\_Dross\_kg | Zn\_In\_Ash\_kg | Zn\_Out\_kg | Closure | Result |
|---|---|---|---|---|---|---|---|---|
| P01 | 2022 | 2,060,400.57 | 1,612,067.28 | 210216 | 209269 | 2,031,553.14 | 0.986 | Pass |
| P02 | 2022 | 1,375,948.24 | 1,116,744.41 | 125473 | 150230 | 1,392,447.38 | 1.012 | Pass |
| P03 | 2022 | 795984 | 599649 | 91655.1 | 82430.4 | 773735 | 0.972 | Pass |
| P04 | 2022 | 1,047,124.77 | 821002 | 125223 | 119748 | 1,065,973.82 | 1.018 | Pass |
| P05 | 2022 | 1,709,404.95 | 1,329,932.83 | 186827 | 175551 | 1,692,310.49 | 0.99 | Pass |
| P01 | 2023 | 2,119,874.19 | 1,692,806.72 | 214302 | 221244 | 2,128,352.47 | 1.004 | Pass |
| P02 | 2023 | 1,482,472.83 | 1,173,897.05 | 139900 | 159810 | 1,473,606.85 | 0.994 | Pass |
| P03 | 2023 | 804048 | 607995 | 91232.8 | 89499.2 | 788727 | 0.9809 | Pass |
| P04 | 2023 | 1,040,297.84 | 813745 | 125740 | 110176 | 1,049,660.82 | 1.009 | Pass |
| P05 | 2023 | 1,743,491.74 | 1,387,085.47 | 186344 | 171806 | 1,745,235.65 | 1.001 | Pass |
| P06 | 2023 | 1,040,219.14 | 806487 | 102221 | 109668 | 1,018,376.11 | 0.979 | Pass |
| P01 | 2024 | 2,203,286.02 | 1,733,630.04 | 382202 | 216795 | 2,332,627.79 | 1.0587 | Flag |
| P02 | 2024 | 1,395,863.49 | 1,127,630.63 | 129205 | 148778 | 1,405,613.81 | 1.007 | Pass |
| P03 | 2024 | 824390 | 616523 | 92603.2 | 89680.7 | 798807 | 0.969 | Pass |
| P04 | 2024 | 771796 | 582413 | 90905.4 | 85355.2 | 758673 | 0.983 | Pass |
| P05 | 2024 | 1,771,851.09 | 1,378,920.80 | 195169 | 171182 | 1,745,271.94 | 0.985 | Pass |
| P06 | 2024 | 1,073,985.72 | 812838 | 112356 | 121940 | 1,047,133.86 | 0.975 | Pass |

**Sheet: QA\_Log**

| QA\_ID | Plant\_ID | Data\_Year | Flow\_ID | Check | Result | Finding | Resolution or question to plant | Status | Opened | Closed |
|---|---|---|---|---|---|---|---|---|---|---|
| Q-2023-01 | P02 | 2023 | I-06 | C3 | +47.3% | Propane per 1,000 kg well up on 2022. | Plant: three battery forklifts retired in January 2023 and replaced with propane units. Loaded as reported. | Closed | 2024-04-19 | 2024-04-19 |
| Q-2023-02 | P04 | 2023 | O-05 | C1 | Missing | Line G4 blank. Contractor's tickets for 2023 could not be found. | Gap-filled at the 2022 rate times 2023 production, DQ E. | Closed | 2024-04-18 | 2024-04-26 |
| Q-2024-01 | P01 | 2024 | O-02 | C3 | +74.5% | Dross per 1,000 kg far above 2023 with zinc use and ash flat. | Asked Richard Munoz to check the 2024 dross pickups against the recycler's settlements. Loaded as reported. | Open | 2025-04-22 |   |
| Q-2024-02 | P01 | 2024 |   | C2 | 105.9% | Zinc out exceeds zinc in by more than 5%. Looks like the same cause as Q-2024-01. | See Q-2024-01. | Open | 2025-04-22 |   |
| Q-2024-03 | P04 | 2024 | I-05 | C3 | +36.2% | Natural gas per 1,000 kg well up on 2023. | Plant: kettle held at temperature through low-volume months before the November closure. Loaded as reported. | Closed | 2025-04-21 | 2025-04-24 |

**Sheet: Change\_Log**

| Version | Date | Table | Change | Reason | By |
|---|---|---|---|---|---|
| v2023.1 | 2023-06-09 | All | First release. Data year 2022, plants P01 to P05. | Start of program | MW |
| v2024.1 | 2024-05-03 | PlantYear, Activity, Inventory, Averages, Zn\_Balance | Added data year 2023. | Annual update | MW |
| v2024.1 | 2024-05-03 | Plants | Added P06 Port Allen Hot-Dip. | Joined program | MW |
| v2024.1 | 2024-05-03 | UnitConv | Added C-16, P05 2023 gas heat content. | Plant-specific value reported | MW |
| v2025.1 | 2025-05-02 | PlantYear, Activity, Inventory, Averages, Zn\_Balance | Added data year 2024. | Annual update | MW |
| v2025.1 | 2025-05-02 | Plants | P04 status changed from Active to Closed. | Plant ceased production 2024-11-15 | MW |
| v2025.1 | 2025-05-02 | UnitConv | Added C-17, P05 2024 gas heat content. | Plant-specific value reported | MW |

## GSGC\_LCI\_Data\_Manual\_rev5.docx

[Open the file](inputs/GSGC_LCI_Data_Manual_rev5.docx) · Word document, 39 KB

Gulf States Galvanizers Council, Houston. Revision 5, January 2026. Covers the Member Plant Life Cycle Inventory Database.

#### 1. Scope

One unit process, batch hot-dip galvanizing, gate to gate. The reference flow is 1,000 kg of galvanized steel leaving the plant, zinc included. Freight, fabrication and purchased-power generation are outside the gate. No burden is allocated to dross, ash or scrap. They are recorded by mass and cut off at the gate.

#### 2. Loading a return

- Each plant and data year gets one row in PlantYear and one Activity row per reported flow. Rep_Value and Rep_Unit hold what the plant reported. Conversion is done by the formula columns through UnitConv, never by hand.

- A line reported as zero, or stated as not used, is loaded as 0. Every flow marked Y under Required in Flows must have a row for every plant and year.

- Zinc, by grade, is loaded as metal consumed: on hand 1 January plus purchases less on hand 31 December.

- Production is loaded twice, black (I-01) and white (O-01). If a plant gives only black weight and pickup, white weight is black weight times one plus the pickup.

- Monthly tables are loaded as the annual total.

- Gas is on a higher heating value basis. Where a plant gives the heat content from its bills, use it, with its own UnitConv row for that plant and year. Otherwise use the default.

- Acids and caustic are stored at 100% strength. Use the table below and add a UnitConv row if the strength is new.

- Spent acid is stored as solution weight. Use manifest weight if there is one, otherwise the default density in C-13.

- If a plant reports a material or an energy source that is not in Flows, open a new flow with the next free number in its series, Required = N. Zinc-bearing metal needs a Zn_Content, which is how it gets into Zn_Balance. Plants that do not use the flow need no row.

| **Solution**    | **lb/gal at 60 °F** | **Strength, wt %** |
|-----------------|---------------------|--------------------|
| HCl 18° Bé      | 9.52                | 27.92              |
| HCl 20° Bé      | 9.67                | 31.45              |
| HCl 22° Bé      | 9.83                | 35.21              |
| H2SO4 60° Bé    | 14.22               | 77.67              |
| H2SO4 66° Bé    | 15.30               | 93.19              |
| NaOH 50% liquid | 12.76               | 50.0               |

#### 3. Data quality codes

| **Code** | **Use for**                                                                                                  |
|----------|--------------------------------------------------------------------------------------------------------------|
| M        | Metered, weighed, counted or invoiced, including sums and stock adjustments of such figures                  |
| C        | Worked out from another figure with a factor: permit calculations, default density, white weight from pickup |
| E        | Estimated by the plant, or gap-filled by us                                                                  |

#### 4. Checks

| **Check**             | **Test**                                                                                                                                                                                                       | **Flag when**                                                                              |
|-----------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------|
| C1 Complete           | Every required flow has a reported value                                                                                                                                                                       | Value missing                                                                              |
| C2 Zinc balance       | Zinc on product (white less black) plus zinc in dross and ash, over zinc metal in. Zinc contents are in Flows. Flux and baghouse dust are left out                                                             | Closure below 95% or above 105%                                                            |
| C3 Change             | Each reported flow per 1,000 kg against the same plant's previous data year. Corrected values are used where there are any. Zinc metal is checked as the total of all grades, and water as municipal plus well | More than 20% up or down                                                                   |
| C3 for a first return | Each reported flow per 1,000 kg against the range of non-zero plant values for the previous data year, with the same totals for zinc and water                                                                 | More than 20% below the lowest or above the highest. A flow reported as zero is not tested |

C3 is run on reported flows only, not on the calculated combustion emissions.

- Every flag gets a QA_Log row, numbered Q-\[data year\]-\[nn\].

- If the plant's return explains the flag, load as reported, record the explanation and close it.

- If not, load as reported, leave it Open and write the question for the plant. Open flags do not hold up a release and the value stays in the averages.

- A missing value is gap-filled at the plant's rate per 1,000 kg for the previous data year times current production, coded E, and the log row is closed.

#### 5. Correcting an earlier year

Released rows are not overwritten. Set the old Activity row to Status S (superseded) and append a new row with Rev one higher and Status A. The formulas pick up status A only. Record the old and new values in Change_Log, with the old and new average for that flow and year, and close the QA_Log rows it settles.

#### 6. Calculated emissions

A-01 to A-08 are calculated in Inventory from fuel use and EmisFactors. Carbon dioxide, methane and nitrous oxide cover all three fuels. The others cover stationary gas combustion only. NOx follows the burner code in PlantYear: STD for conventional, LNB for low-NOx. Use the code for the burners in service during the data year.

#### 7. Release

- Versions are numbered by release year, v2026.1, v2026.2 and so on. The file name is GSGC_LCI_DB\_\[version\].xlsx.

- New rows are appended below the existing ones in each table. Rec_ID, Conv_ID, QA_ID and flow numbers carry on from the last one used.

- Inventory carries every flow in Flows for each new plant and year, including flows opened in this release. Averages carries every flow for the new year. Earlier years do not need rows for a new flow.

- Conversions, inventory, averages and balances stay as live formulas.

- Plants, README and Change_Log are brought up to date with every release.

## LCI-2\_2025\_P01\_Buffalo\_Bayou.xlsx

[Open the file](inputs/LCI-2_2025_P01_Buffalo_Bayou.xlsx) · Excel workbook, 10 KB

**Sheet: LCI-2**

| Gulf States Galvanizers Council |   |   |   |   |   |
|---|---|---|---|---|---|
| Form LCI-2   Annual plant data return   Data year 2025 (1 January to 31 December) |   |   |   |   |   |
| A. Plant |   |   |   |   |   |
|   | Company | Buffalo Bayou Galvanizing |   |   |   |
|   | Plant address | 8810 Clinton Dr, Houston, TX |   |   |   |
|   | Completed by | Richard Munoz, Plant Engineer |   |   |   |
|   | Date | 2026-03-09 |   |   |   |
|   | Electricity supply | ERCOT retail contract |   |   |   |
|   | Kettle, L x W x D, ft | 50 x 6 x 10 |   |   |   |
|   | Kettle furnace burners | Conventional |   |   |   |
|   | Pickle acid | Hydrochloric |   |   |   |
| B. Production |   |   |   |   |   |
| Line | Item | Quantity | Unit | Basis | Comment |
| B1 | Black steel into process (before pickling) | 36905 | short ton | Scale tickets |   |
| B2 | Galvanized steel shipped (white weight) | 38806 | short ton | Scale tickets |   |
| C. Zinc metal, lb |   |   |   |   |   |
| Line | Grade | On hand 1 Jan | Purchased | On hand 31 Dec | Comment |
| C1 | Special High Grade slab | 264480 | 4897650 | 247100 |   |
| C2 | Prime Western slab | 0 | 0 | 0 |   |
| C3 | Other zinc metal (describe in notes) | 0 | 0 | 0 |   |
| D. Electricity and natural gas by month, from utility bills |   |   |   |   |   |
|   | Month | D1 Electricity, kWh | D2 Natural gas, MMBtu |   |   |
|   | Jan 2025 | 134627 | 4867 |   |   |
|   | Feb 2025 | 121785 | 4438 |   |   |
|   | Mar 2025 | 149312 | 4664 |   |   |
|   | Apr 2025 | 128048 | 5072 |   |   |
|   | May 2025 | 138175 | 4790 |   |   |
|   | Jun 2025 | 135429 | 4462 |   |   |
|   | Jul 2025 | 128872 | 5011 |   |   |
|   | Aug 2025 | 152028 | 4873 |   |   |
|   | Sep 2025 | 141749 | 4543 |   |   |
|   | Oct 2025 | 148318 | 4801 |   |   |
|   | Nov 2025 | 133568 | 4314 |   |   |
|   | Dec 2025 | 129669 | 4432 |   |   |
|   | Total | 1641580 | 56267 |   |   |
| D. Other energy, year total |   |   |   |   |   |
| Line | Item | Quantity | Unit | Basis | Comment |
| D3 | Propane | 10141 | gal | Invoices |   |
| D4 | Diesel, yard equipment | 14348 | gal | Invoices |   |
| D5 | Other energy (describe in notes) | 0 |   |   |   |
| E. Chemicals |   |   |   |   |   |
| Line | Item | Quantity | Unit | Basis | Comment |
| E1 | Hydrochloric acid | 203580 | gal | Delivery tickets | 22 Be |
| E2 | Sulfuric acid, 66 Be | 0 | gal |   |   |
| E3 | Caustic soda | 9530 | gal | Delivery tickets | 50% liquid |
| E4 | Zinc ammonium chloride flux, dry | 155500 | lb | Invoices |   |
| E5 | Tie wire | 131410 | lb | Invoices |   |
| F. Water |   |   |   |   |   |
| Line | Item | Quantity | Unit | Basis | Comment |
| F1 | Municipal water | 1005.3 | 1,000 gal | City bills |   |
| F2 | Well water | 0 | 1,000 gal |   |   |
| F3 | Wastewater to sewer | 0 | 1,000 gal |   |   |
| G. By-products and waste, net weight shipped |   |   |   |   |   |
| Line | Item | Quantity | Unit | Basis | Comment |
| G1 | Zinc dross | 560260 | lb | Recycler settlements |   |
| G2 | Zinc skimmings (ash) | 645500 | lb | Recycler settlements |   |
| G3 | Spent pickle acid | 2419240 | lb | Manifests, scale weight |   |
| G4 | Tank sludge and filter cake | 82940 | lb | Manifests |   |
| G5 | Baghouse dust | 28290 | lb | Manifests |   |
| G6 | Wire and steel scrap | 176280 | lb | Scrap tickets |   |

… (8 more rows in the original file)

## LCI-2\_2025\_P02\_Calcasieu.xlsx

[Open the file](inputs/LCI-2_2025_P02_Calcasieu.xlsx) · Excel workbook, 10 KB

**Sheet: LCI-2**

| Gulf States Galvanizers Council |   |   |   |   |   |
|---|---|---|---|---|---|
| Form LCI-2   Annual plant data return   Data year 2025 (1 January to 31 December) |   |   |   |   |   |
| A. Plant |   |   |   |   |   |
|   | Company | Calcasieu Zinc Coaters |   |   |   |
|   | Plant address | 2450 Ruth St, Sulphur, LA |   |   |   |
|   | Completed by | Nicole Sullivan, EHS Manager |   |   |   |
|   | Date | 2026-03-18 |   |   |   |
|   | Electricity supply | Entergy Louisiana |   |   |   |
|   | Kettle, L x W x D, ft | 42 x 5 x 8.5 |   |   |   |
|   | Kettle furnace burners | Conventional |   |   |   |
|   | Pickle acid | Hydrochloric |   |   |   |
| B. Production |   |   |   |   |   |
| Line | Item | Quantity | Unit | Basis | Comment |
| B1 | Black steel into process (before pickling) | 23420 | short ton | Scale tickets |   |
| B2 | Galvanized steel shipped (white weight) | 24699 | short ton | Scale tickets |   |
| C. Zinc metal, lb |   |   |   |   |   |
| Line | Grade | On hand 1 Jan | Purchased | On hand 31 Dec | Comment |
| C1 | Special High Grade slab | 305960 | 3161780 | 304860 |   |
| C2 | Prime Western slab | 0 | 0 | 0 |   |
| C3 | Other zinc metal (describe in notes) | 0 | 0 | 0 |   |
| D. Electricity and natural gas by month, from utility bills |   |   |   |   |   |
|   | Month | D1 Electricity, kWh | D2 Natural gas, Mcf |   |   |
|   | Jan 2025 | 111194 | 3337 |   |   |
|   | Feb 2025 | 101827 | 3327 |   |   |
|   | Mar 2025 | 107092 | 3532 |   |   |
|   | Apr 2025 | 103311 | 3402 |   |   |
|   | May 2025 | 98529 | 3401 |   |   |
|   | Jun 2025 | 95956 | 3388 |   |   |
|   | Jul 2025 | 92830 | 3396 |   |   |
|   | Aug 2025 | 99522 | 3767 |   |   |
|   | Sep 2025 | 108925 | 3572 |   |   |
|   | Oct 2025 | 112765 | 3709 |   |   |
|   | Nov 2025 | 103024 | 3444 |   |   |
|   | Dec 2025 | 105765 | 3411 |   |   |
|   | Total | 1240740 | 41686 |   |   |
| D. Other energy, year total |   |   |   |   |   |
| Line | Item | Quantity | Unit | Basis | Comment |
| D3 | Propane | 10999 | gal | Invoices |   |
| D4 | Diesel, yard equipment | 7531 | gal | Invoices |   |
| D5 | Other energy (describe in notes) | 0 |   |   |   |
| E. Chemicals |   |   |   |   |   |
| Line | Item | Quantity | Unit | Basis | Comment |
| E1 | Hydrochloric acid | 191940 | gal | Delivery tickets | 22 Be |
| E2 | Sulfuric acid, 66 Be | 0 | gal |   |   |
| E3 | Caustic soda | 70250 | lb | Delivery tickets | Dry bead, 98% |
| E4 | Zinc ammonium chloride flux, dry | 111600 | lb | Invoices |   |
| E5 | Tie wire | 95730 | lb | Estimate |   |
| F. Water |   |   |   |   |   |
| Line | Item | Quantity | Unit | Basis | Comment |
| F1 | Municipal water | 824 | 1,000 gal | City bills |   |
| F2 | Well water | 0 | 1,000 gal |   |   |
| F3 | Wastewater to sewer | 254.1 | 1,000 gal | Sewer meter |   |
| G. By-products and waste, net weight shipped |   |   |   |   |   |
| Line | Item | Quantity | Unit | Basis | Comment |
| G1 | Zinc dross | 308920 | lb | Recycler settlements |   |
| G2 | Zinc skimmings (ash) | 220.1 | short ton | Recycler settlements |   |
| G3 | Spent pickle acid | 2315980 | lb | Manifests, scale weight |   |
| G4 | Tank sludge and filter cake | 77820 | lb | Manifests |   |
| G5 | Baghouse dust | 14650 | lb | Manifests |   |
| G6 | Wire and steel scrap | 133640 | lb | Scrap tickets |   |

… (9 more rows in the original file)

## LCI-2\_2025\_P03\_Brenham.eml

[Open the file](inputs/LCI-2_2025_P03_Brenham.eml) · email, 2 KB

```
From: Joseph Kennedy <jkennedy@gsgcouncil.org>
To: Mei White <mwhite@gsgcouncil.org>
Date: Thu, 09 Apr 2026 08:52:17 -0500
Subject: FW: 2025 numbers for the life cycle thing

Mei,

Brenham's numbers are below. Janet doesn't do the form, same as every year.
She's good for questions if you have any, just send them through me.

Joe

Joseph Kennedy
Member Services
Gulf States Galvanizers Council


---------- Forwarded message ----------
From: Janet Cooper, Brenham Galvanizing Co.
Date: Wed, Apr 8, 2026 at 4:41 PM
Subject: 2025 numbers for the life cycle thing
To: Joseph Kennedy

Joe,

Here's 2025, January through December. Weights are off our scale or the
hauler's, the rest is from invoices and bills unless I say otherwise.

Production
Black steel through the shop: 13,740 tons
Average pickup: 5.1% on black weight. We don't weigh everything
going out, so that's from the job sheets.

Zinc (all SHG)
On hand Jan 1: 192,880 lb
Bought: 1,895,870 lb
On hand Dec 31: 239,340 lb

Energy
Electric: 671,200 kWh
Gas: 22,422 MMBtu
Propane: 6,078 gal
Diesel for the yard: 6,350 gal

Chemicals
Muriatic, 22 degree: 74,530 gal (no sulfuric here)
Caustic, 50%: 4,210 gal
Flux, zinc ammonium chloride: 64,950 lb
Tie wire: 64,520 lb

Water
City water: 332.4 thousand gal
No well. Nothing goes to the sewer.

Out the door
Dross: 212,920 lb
Skimmings: 251,360 lb
Spent acid: 95,670 gal (the hauler doesn't weigh it)
Sludge: 38,060 lb
Baghouse dust: 7,960 lb
Wire and scrap steel: 87,460 lb, my estimate

Air, from the permit calcs
Kettle particulate: 2,346 lb
HCl: 1,396 lb

One change you'll see in the gas. We put in the new kettle furnace over the
Christmas shutdown, low-NOx burners, and it has been running since January 2,
2025. Same kettle.

Janet
```

## LCI-2\_2025\_P05\_Mobile\_River.xlsx

[Open the file](inputs/LCI-2_2025_P05_Mobile_River.xlsx) · Excel workbook, 10 KB

**Sheet: LCI-2**

| Gulf States Galvanizers Council |   |   |   |   |   |
|---|---|---|---|---|---|
| Form LCI-2   Annual plant data return   Data year 2025 (1 January to 31 December) |   |   |   |   |   |
| A. Plant |   |   |   |   |   |
|   | Company | Mobile River Galvanizing |   |   |   |
|   | Plant address | 6120 Rangeline Rd, Theodore, AL |   |   |   |
|   | Completed by | Arjun Alexander, Operations Manager |   |   |   |
|   | Date | 2026-03-11 |   |   |   |
|   | Electricity supply | Alabama Power |   |   |   |
|   | Kettle, L x W x D, ft | 45 x 6 x 9 |   |   |   |
|   | Kettle furnace burners | Low-NOx |   |   |   |
|   | Pickle acid | Sulfuric |   |   |   |
| B. Production |   |   |   |   |   |
| Line | Item | Quantity | Unit | Basis | Comment |
| B1 | Black steel into process (before pickling) | 28115 | short ton | Scale tickets |   |
| B2 | Galvanized steel shipped (white weight) | 29650 | short ton | Scale tickets |   |
| C. Zinc metal, lb |   |   |   |   |   |
| Line | Grade | On hand 1 Jan | Purchased | On hand 31 Dec | Comment |
| C1 | Special High Grade slab | 149900 | 1350830 | 290320 |   |
| C2 | Prime Western slab | 186420 | 2803810 | 261700 |   |
| C3 | Other zinc metal (describe in notes) | 0 | 0 | 0 |   |
| D. Electricity and natural gas by month, from utility bills |   |   |   |   |   |
|   | Month | D1 Electricity, kWh | D2 Natural gas, Mcf |   |   |
|   | Jan 2025 | 100087 | 4824 |   |   |
|   | Feb 2025 | 93079 | 4517 |   |   |
|   | Mar 2025 | 97477 | 4364 |   |   |
|   | Apr 2025 | 93851 | 4632 |   |   |
|   | May 2025 | 87636 | 4215 |   |   |
|   | Jun 2025 | 154339 | 4248 |   |   |
|   | Jul 2025 | 150527 | 4116 |   |   |
|   | Aug 2025 | 144146 | 4468 |   |   |
|   | Sep 2025 | 147176 | 4488 |   |   |
|   | Oct 2025 | 147940 | 4442 |   |   |
|   | Nov 2025 | 150382 | 4345 |   |   |
|   | Dec 2025 | 135240 | 4211 |   |   |
|   | Total | 1501880 | 52870 |   |   |
| D. Other energy, year total |   |   |   |   |   |
| Line | Item | Quantity | Unit | Basis | Comment |
| D3 | Propane | 8407 | gal | Invoices |   |
| D4 | Diesel, yard equipment | 10151 | gal | Invoices |   |
| D5 | Other energy (describe in notes) | 0 |   |   |   |
| E. Chemicals |   |   |   |   |   |
| Line | Item | Quantity | Unit | Basis | Comment |
| E1 | Hydrochloric acid | 0 | gal |   |   |
| E2 | Sulfuric acid, 66 Be | 48410 | gal | Delivery tickets |   |
| E3 | Caustic soda | 6360 | gal | Delivery tickets | 50% liquid |
| E4 | Zinc ammonium chloride flux, dry | 109350 | lb | Invoices |   |
| E5 | Tie wire | 98410 | lb | Invoices |   |
| F. Water |   |   |   |   |   |
| Line | Item | Quantity | Unit | Basis | Comment |
| F1 | Municipal water | 444.4 | 1,000 gal | City bills |   |
| F2 | Well water | 619.9 | 1,000 gal | Well meter |   |
| F3 | Wastewater to sewer | 252.8 | 1,000 gal | Sewer meter |   |
| G. By-products and waste, net weight shipped |   |   |   |   |   |
| Line | Item | Quantity | Unit | Basis | Comment |
| G1 | Zinc dross | 445200 | lb | Recycler settlements |   |
| G2 | Zinc skimmings (ash) | 476960 | lb | Recycler settlements |   |
| G3 | Spent pickle acid | 1734940 | lb | Manifests, scale weight |   |
| G4 | Tank sludge and filter cake | 121520 | lb | Manifests |   |
| G5 | Baghouse dust | 23410 | lb | Manifests |   |
| G6 | Wire and steel scrap | 141040 | lb | Scrap tickets |   |

… (7 more rows in the original file)

## LCI-2\_2025\_P06\_Port\_Allen.pdf

[Open the file](inputs/LCI-2_2025_P06_Port_Allen.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
GSGC Form LCI-2, rev. 2026-01   Port Allen Hot-Dip
Page 1
Gulf States Galvanizers Council
Form LCI-2   Annual plant data return   Data year 2025 (1 January to 31 December)
A. Plant
Company
Port Allen Hot-Dip
Plant address
3300 Commercial Dr, Port Allen, LA
Completed by
Joyce Morris, Office Manager
Date
2026-03-25
Electricity supply
Entergy Louisiana
Kettle, L x W x D, ft
40 x 5 x 8
Kettle furnace burners
Conventional
Pickle acid
Hydrochloric
B. Production
Line
Item
Quantity
Unit
Basis
Comment
B1
Black steel into process (before pickling)
18,265
short ton
Scale tickets
B2
Galvanized steel shipped (white weight)
19,191
short ton
Scale tickets
C. Zinc metal, lb
Line
Grade
On hand 1 Jan
Purchased
On hand 31 Dec
Comment
C1
Special High Grade slab
262,220
2,299,420
154,360
C2
Prime Western slab
0
0
0
C3
Other zinc metal (describe in notes)
0
0
0
D. Electricity and natural gas by month, from utility bills
Month
D1 Elec., kWh
D2 Gas, Ccf
Jan 2025
81,153
26,239
Feb 2025
69,311
23,685
Mar 2025
74,510
26,188
Apr 2025
79,108
25,521
May 2025
74,347
28,805
Jun 2025
72,398
26,702
Jul 2025
74,499
26,580
Aug 2025
74,857
28,420
Sep 2025
77,468
24,771
Oct 2025
76,197
29,013
Nov 2025
71,099
23,954
Dec 2025
69,413
23,939
Total
894,360
313,817
D. Other energy, year total
Line
Item
Quantity
Unit
Basis
Comment
D3
Propane
6,129
gal
Invoices
D4
Diesel, yard equipment
5,924
gal
Invoices
D5
Other energy (describe in notes)
0

--- page 2 of 2 ---
GSGC Form LCI-2, rev. 2026-01   Port Allen Hot-Dip
Page 2
E. Chemicals
Line
Item
Quantity
Unit
Basis
Comment
E1
Hydrochloric acid
105,810
gal
Delivery tickets
22 Be
E2
Sulfuric acid, 66 Be
0
gal
E3
Caustic soda
5,210
gal
Delivery tickets
50% liquid
E4
Zinc ammonium chloride flux, dry
80,700
lb
Invoices
E5
Tie wire
67,540
lb
Invoices
F. Water
Line
Item
Quantity
Unit
Basis
Comment
F1
Municipal water
1,000 gal
Meter failed, see
notes
F2
Well water
0
1,000 gal
F3
Wastewater to sewer
144.9
1,000 gal
Sewer meter
G. By-products and waste, net weight shipped
Line
Item
Quantity
Unit
Basis
Comment
G1
Zinc dross
261,720
lb
Recycler settlements
G2
Zinc skimmings (ash)
166,320
lb
Recycler settlements
G3
Spent pickle acid
140,910
gal
Manifests, gallons
G4
Tank sludge and filter cake
55,760
lb
Manifests
G5
Baghouse dust
11,990
lb
Manifests
G6
Wire and steel scrap
99,280
lb
Scrap tickets
H. Process air emissions
Line
Item
Quantity
Unit
Basis
Comment
H1
Particulates, kettle
3,036
lb
Calculation, permit factor
H2
Hydrogen chloride
1,472
lb
Calculation, permit factor
H3
Sulfuric acid mist
0
lb
I. Notes
City water meter failed in February and was not replaced until November. The city billed a flat minimum, so there is no usable 2025 figure.
Please fill it in the usual way.
Spent acid is from the hauler's gallons. No weights on the manifests.
```

## LCI-2\_2025\_P07\_Coastal\_Bend.xlsx

[Open the file](inputs/LCI-2_2025_P07_Coastal_Bend.xlsx) · Excel workbook, 10 KB

**Sheet: LCI-2**

| Gulf States Galvanizers Council |   |   |   |   |   |
|---|---|---|---|---|---|
| Form LCI-2   Annual plant data return   Data year 2025 (1 January to 31 December) |   |   |   |   |   |
| A. Plant |   |   |   |   |   |
|   | Company | Coastal Bend Galvanizing |   |   |   |
|   | Plant address | 1705 County Road 44, Robstown, TX |   |   |   |
|   | Completed by | Jeanette Espinoza, General Manager |   |   |   |
|   | Date | 2026-04-02 |   |   |   |
|   | Electricity supply | ERCOT retail contract |   |   |   |
|   | Kettle, L x W x D, ft | 32 x 5 x 7.5 |   |   |   |
|   | Kettle furnace burners | Low-NOx |   |   |   |
|   | Pickle acid | Hydrochloric |   |   |   |
| B. Production |   |   |   |   |   |
| Line | Item | Quantity | Unit | Basis | Comment |
| B1 | Black steel into process (before pickling) | 10880 | short ton | Scale tickets |   |
| B2 | Galvanized steel shipped (white weight) | 11446 | short ton | Scale tickets |   |
| C. Zinc metal, lb |   |   |   |   |   |
| Line | Grade | On hand 1 Jan | Purchased | On hand 31 Dec | Comment |
| C1 | Special High Grade slab | 174920 | 1136960 | 281820 |   |
| C2 | Prime Western slab | 0 | 0 | 0 |   |
| C3 | Other zinc metal (describe in notes) | 235720 | 405570 | 243540 | Secondary ingot |
| D. Electricity and natural gas by month, from utility bills |   |   |   |   |   |
|   | Month | D1 Electricity, kWh | D2 Natural gas, MMBtu |   |   |
|   | Jan 2025 | 28528 | 1681 |   |   |
|   | Feb 2025 | 24678 | 1655 |   |   |
|   | Mar 2025 | 25738 | 1809 |   |   |
|   | Apr 2025 | 27187 | 1698 |   |   |
|   | May 2025 | 28532 | 1882 |   |   |
|   | Jun 2025 | 26264 | 1810 |   |   |
|   | Jul 2025 | 23926 | 1595 |   |   |
|   | Aug 2025 | 25886 | 1725 |   |   |
|   | Sep 2025 | 26728 | 1786 |   |   |
|   | Oct 2025 | 25389 | 1935 |   |   |
|   | Nov 2025 | 24503 | 1621 |   |   |
|   | Dec 2025 | 23321 | 1588 |   |   |
|   | Total | 310680 | 20785 |   |   |
| D. Other energy, year total |   |   |   |   |   |
| Line | Item | Quantity | Unit | Basis | Comment |
| D3 | Propane | 3985 | gal | Invoices |   |
| D4 | Diesel, yard equipment | 4014 | gal | Invoices |   |
| D5 | Other energy (describe in notes) | 268340 | kWh | Inverter meter | Rooftop solar |
| E. Chemicals |   |   |   |   |   |
| Line | Item | Quantity | Unit | Basis | Comment |
| E1 | Hydrochloric acid | 71290 | gal | Delivery tickets | 20 Be |
| E2 | Sulfuric acid, 66 Be | 0 | gal |   |   |
| E3 | Caustic soda | 3050 | gal | Delivery tickets | 50% liquid |
| E4 | Zinc ammonium chloride flux, dry | 50350 | lb | Invoices |   |
| E5 | Tie wire | 43330 | lb | Invoices |   |
| F. Water |   |   |   |   |   |
| Line | Item | Quantity | Unit | Basis | Comment |
| F1 | Municipal water | 272.7 | 1,000 gal | City bills |   |
| F2 | Well water | 0 | 1,000 gal |   |   |
| F3 | Wastewater to sewer | 0 | 1,000 gal |   |   |
| G. By-products and waste, net weight shipped |   |   |   |   |   |
| Line | Item | Quantity | Unit | Basis | Comment |
| G1 | Zinc dross | 171040 | lb | Recycler settlements |   |
| G2 | Zinc skimmings (ash) | 194860 | lb | Recycler settlements |   |
| G3 | Spent pickle acid | 82840 | gal | Manifests, gallons |   |
| G4 | Tank sludge and filter cake | 30080 | lb | Manifests |   |
| G5 | Baghouse dust | 6450 | lb | Manifests |   |
| G6 | Wire and steel scrap | 60780 | lb | Scrap tickets |   |

… (10 more rows in the original file)
