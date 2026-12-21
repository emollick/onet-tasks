# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## yard\_env\_db\_2026Q2.xlsx

[Open the file](output/yard_env_db_2026Q2.xlsx) · Excel workbook, 151 KB

**Sheet: README**

| Yard environmental database |   |
|---|---|
| Owner | Gulf of Maine Boatyard Cooperative, Environmental Services |
| Version | 2026Q2, closed 2026-08-11 |
| Rules | DB-01 Data Standard, rev. 3 |
| Facility | One row per member yard. |
| Material | Resins, gelcoats, coatings, solvents and other process materials, from supplier SDS. |
| Method | Application methods and emission equation terms. UEF in lb styrene per ton of material: at or under 33% styrene, 2000 x MULT x A\_LO x STYRENE\_WT; above 33%, 2000 x MULT x (A\_HI x STYRENE\_WT - B\_HI). |
| Energy\_Factor | Energy content and greenhouse gas factors. AR5 GWPs (CH4 28, N2O 265). Biogenic CO2 from wood is held in its own column. |
| Waste\_Stream | Waste streams and bulk densities. |
| Unit\_Conv | Reported unit to standard unit. |
| Material\_Use | One row per yard, quarter, material and method. Shaded columns are formulas. |
| Energy\_Use | One row per yard, quarter and energy source. Shaded columns are formulas. |
| Waste\_Out | One row per yard, quarter, waste stream and disposition. Shaded column is a formula. |
| Rolling\_12 | 12-month totals against license limits, active yards. |
| Load\_Log | One row per return loaded. |
| Revision\_Log | Every change to something already in the database. |
| License limits | Short tons in any 12 consecutive months, from each yard's Maine DEP air emission license. Blank means no limit. |

**Sheet: Facility**

| FAC\_ID | FAC\_NAME | COMPANY | STREET | TOWN | COUNTY | TYPE | NAICS | EMPLOYEES | LICENSE\_NO | LIM\_STYRENE\_TPY | LIM\_HAP\_TPY | LIM\_VOC\_TPY | PRIMARY\_HEAT | CONTACT | FIRST\_QTR |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F01 | Fore River Boat Works | Fore River Boat Works, Inc. | 88 Wharf Extension | South Portland | Cumberland | BUILD-FRP | 336612 | 34 | A-0871-71-C-R | 3.6 | 4.5 | 5 | Natural gas | Noah Nakamura | 2025Q1 |
| F02 | Cousins Narrows Yacht Yard | Cousins Narrows Yacht Yard, LLC | 14 Landing Road | Yarmouth | Cumberland | REPAIR | 811490 | 19 |   |   |   |   | No. 2 oil | Walter Zhou | 2025Q1 |
| F03 | Quahog Bay Composites | Quahog Bay Composites, Inc. | 231 Ledge Road | Harpswell | Cumberland | BUILD-FRP | 336612 | 22 | A-0934-71-B-A | 1.5 | 2 | 3 | Propane | Julie Jenkins | 2025Q1 |
| F04 | Sheepscot Marine - Wiscasset | Sheepscot Marine Corp. | 5 Ferry Road | Wiscasset | Lincoln | REPAIR | 811490 | 27 | A-0702-71-D-R |   | 1 | 3 | No. 2 oil | Duane Adams | 2025Q1 |
| F05 | Sheepscot Marine - Boothbay | Sheepscot Marine Corp. | 62 Commercial Pier | Boothbay Harbor | Lincoln | REPAIR | 811490 | 15 |   |   |   |   | Propane | Duane Adams | 2025Q1 |
| F06 | Medomak Boat Company | Medomak Boat Company | 9 Storer Lane | Waldoboro | Lincoln | BUILD-FRP | 336612 | 8 | A-0988-71-A-N | 1.5 | 2 | 3 | No. 2 oil | Yard office | 2025Q1 |
| F07 | Penobscot Hull &amp; Deck | Penobscot Hull &amp; Deck, Inc. | 400 Airport Spur | Rockland | Knox | BUILD-FRP | 336612 | 46 | A-0815-71-F-T | 6 | 7.5 | 8 | No. 2 oil | Marvin Bergstrom | 2025Q1 |
| F08 | Eggemoggin Yacht Services | Eggemoggin Yacht Services, LLC | 17 Reach Road | Brooklin | Hancock | BUILD-WOOD | 336612 | 24 |   |   |   |   | Wood pellets | Igor Pierce | 2025Q1 |
| F09 | Presumpscot Skiff Company | Presumpscot Skiff Company, LLC | 35 Millbrook Drive | Westbrook | Cumberland | BUILD-FRP | 336612 | 11 | A-1163-71-A-N | 2 | 2.5 | 3 | Natural gas | Eric Griffin | 2026Q2 |

… (more columns in the original file)

**Sheet: Material**

| MAT\_ID | CLASS | SUPPLIER | PRODUCT | ALIASES | DENS\_LB\_GAL | STYRENE\_WT | MMA\_WT | OTHER\_HAP\_WT | OTHER\_HAP\_NAME | VOC\_LB\_GAL | DRUM\_LB | PAIL\_LB | SDS\_DATE | FIRST\_QTR | NOTE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RS-01 | RESIN | Norcrest Resins | 4110 Ortho Laminating Resin | 4110; GP resin | 9.15 | 0.38 | 0 | 0 |   | 0 | 500 | 50 | 2023-04-18 | 2025Q1 |   |
| RS-02 | RESIN | Norcrest Resins | 4165 DCPD Laminating Resin | 4165; DCPD | 9.12 | 0.33 | 0 | 0 |   | 0 | 500 | 50 | 2023-04-18 | 2025Q1 |   |
| RS-03 | RESIN | Norcrest Resins | 4420 Isophthalic Resin | 4420; iso resin | 9.05 | 0.43 | 0 | 0 |   | 0 | 500 | 50 | 2022-11-02 | 2025Q1 |   |
| RS-04 | RESIN | Norcrest Resins | VE-80 Vinyl Ester | VE-80; VE skin coat | 8.75 | 0.45 | 0 | 0 |   | 0 | 450 | 45 | 2024-01-15 | 2025Q1 |   |
| RS-05 | RESIN | Corbel Composites | CV-411 Infusion Vinyl Ester | 411; CV411 | 8.68 | 0.47 | 0 | 0 |   | 0 | 450 |   | 2023-09-07 | 2025Q1 |   |
| RS-06 | RESIN | Corbel Composites | T-30 Tooling Resin | T-30 | 10.1 | 0.3 | 0 | 0 |   | 0 | 550 | 55 | 2021-06-22 | 2025Q1 | Filled resin. No use since 2025Q3. |
| PY-01 | PUTTY | Corbel Composites | Bond-Fair Structural Putty | Bond-Fair; bonding putty | 9.6 | 0.18 | 0 | 0 |   | 0 |   | 48 | 2022-03-30 | 2025Q1 | Always load as HAND. |
| GC-01 | GELCOAT | Norcrest Resins | 9200 White Iso/NPG Gelcoat | 9200 white; GC white | 10.8 | 0.32 | 0.04 | 0 |   | 0 | 550 | 54 | 2023-08-11 | 2025Q1 |   |
| GC-02 | GELCOAT | Norcrest Resins | 9250 Hull Colors Gelcoat | 9250; color gelcoat | 10.6 | 0.34 | 0.05 | 0 |   | 0 | 540 | 53 | 2023-08-11 | 2025Q1 | All colors one entry. |
| GC-03 | GELCOAT | Corbel Composites | TG-10 Tooling Gelcoat | TG-10; mold gelcoat | 9.9 | 0.42 | 0 | 0 |   | 0 |   | 50 | 2021-06-22 | 2025Q1 |   |
| GC-04 | GELCOAT | Norcrest Resins | Patch Gel, waxed | patch gel | 10.4 | 0.35 | 0.03 | 0 |   | 0 |   | 52 | 2020-10-05 | 2025Q1 | SDS is over five years old; ask supplier at next renewal. |
| EP-01 | EPOXY | Larkhaven Adhesives | 105-L Epoxy Resin | epoxy part A | 9.6 | 0 | 0 | 0 |   | 0.08 |   | 48 | 2022-05-19 | 2025Q1 |   |
| EP-02 | EPOXY | Larkhaven Adhesives | 206-L Slow Hardener | epoxy part B | 8.4 | 0 | 0 | 0 |   | 0.35 |   |   | 2022-05-19 | 2025Q1 |   |
| CT-01 | COATING | Tidemark Coatings | CopperGuard Ablative Antifouling | CopperGuard; ablative | 15.2 | 0 | 0 | 0.095 | xylenes, ethylbenzene | 3.34 |   |   | 2023-02-27 | 2025Q1 |   |
| CT-02 | COATING | Tidemark Coatings | HardShell Epoxy Antifouling | HardShell | 17.1 | 0 | 0 | 0.11 | xylenes, ethylbenzene | 3.28 |   |   | 2023-02-27 | 2025Q1 |   |
| CT-03 | COATING | Beaudry Marine Finishes | Regatta Topside Urethane | Regatta; topside | 9.7 | 0 | 0 | 0.06 | xylenes, HDI | 3.5 |   |   | 2024-06-03 | 2025Q1 | Base and converter as mixed. |
| CT-04 | COATING | Beaudry Marine Finishes | Bilge &amp; Locker Enamel | bilge enamel | 9.9 | 0 | 0 | 0.03 | xylenes | 3.2 |   |   | 2021-12-14 | 2025Q1 |   |
| CT-05 | COATING | Beaudry Marine Finishes | 545 Epoxy Primer | 545; epoxy primer | 11.6 | 0 | 0 | 0.08 | xylenes, MIBK | 2.8 |   |   | 2024-06-03 | 2025Q1 | As mixed. |
| CT-06 | COATING | Beaudry Marine Finishes | Spar Varnish No. 9 | No. 9; varnish | 7.5 | 0 | 0 | 0.01 | ethylbenzene | 3.7 |   |   | 2022-08-25 | 2025Q1 |   |
| CT-07 | COATING | Beaudry Marine Finishes | R-4 Urethane Reducer | R-4; reducer; thinner | 7.35 | 0 | 0 | 0.22 | xylenes, toluene | 7.35 |   |   | 2024-06-03 | 2025Q1 |   |
| CT-08 | COATING | Tidemark Coatings | Outdrive Antifouling Spray | outdrive spray | 8.1 | 0 | 0 | 0.15 | xylenes, toluene | 5.1 |   |   | 2020-03-11 | 2025Q1 | Aerosol cans converted to gal by yard. |
| CT-09 | COATING | Tidemark Coatings | AquaGuard Waterborne Antifouling | AquaGuard; WB bottom paint | 13.4 | 0 | 0 | 0 |   | 1.15 |   |   | 2023-02-27 | 2025Q1 | VOC is as supplied. |
| SV-01 | SOLVENT | Polar Ridge Chemical | Acetone, technical | acetone | 6.6 | 0 | 0 | 0 |   | 0 | 363 | 33 | 2023-01-09 | 2025Q1 | VOC-exempt (40 CFR 51.100(s)) and not a HAP. Track usage only. |
| SV-02 | SOLVENT | Polar Ridge Chemical | Mineral Spirits, odorless | mineral spirits | 6.4 | 0 | 0 | 0 |   | 6.4 |   | 32 | 2023-01-09 | 2025Q1 |   |
| SV-03 | SOLVENT | Polar Ridge Chemical | Denatured Alcohol | alcohol; DNA | 6.65 | 0 | 0 | 0.04 | methanol | 6.65 |   | 33 | 2023-01-09 | 2025Q1 |   |
| SV-04 | SOLVENT | Beaudry Marine Finishes | 202 Dewaxer | 202; dewax | 6.7 | 0 | 0 | 0.18 | toluene, xylenes | 6.7 |   |   | 2024-06-03 | 2025Q1 |   |
| CA-01 | CATALYST | Norcrest Resins | MEKP-9 Initiator | MEKP; catalyst | 9.2 | 0 | 0 | 0 |   | 0 |   | 40 | 2022-11-02 | 2025Q1 | Consumed in cure; usage only. |
| RS-07 | RESIN | Norcrest Resins | 4190 Ultra-Low Styrene DCPD Resin | 4190 | 9.1 | 0.3 | 0 | 0 |   | 0 | 500 | 50 | 2026-02-10 | 2026Q2 | SDS gives styrene only as a range, 25-30%. Top of range used. Also sold in 2,300 lb totes. |
| GC-05 | GELCOAT | Corbel Composites | GX-220 Low-HAP Gelcoat | GX-220; low-HAP gelcoat | 10.68 | 0.312 | 0.035 | 0 |   | 0 |   | 55 | 2025-11-19 | 2026Q2 | All colors one entry. Styrene and MMA are the supplier HAP certification, SDS sec. 15. |
| CT-10 | COATING | Tidemark Coatings | Eco-Slip Copper-Free Antifouling | Eco-Slip; copper-free | 11.27 | 0 | 0 | 0 |   | 0.734 |   |   | 2026-01-22 | 2026Q2 | Waterborne. VOC is as supplied (88 g/L). No HAP. Pail net weight not on SDS. |
| SV-05 | SOLVENT | Polar Ridge Chemical | ReNu-Solv 40 Resin Cleaner | ReNu-Solv | 9.18 | 0 | 0 | 0 |   | 3.672 | 505 | 46 | 2025-12-04 | 2026Q2 | VOC is as supplied (440 g/L). Not VOC-exempt, unlike acetone. No HAP. |

**Sheet: Method**

| METH\_ID | NAME | SHOP\_TERMS | A\_LO | A\_HI | B\_HI | MULT | MMA\_FRAC | SOURCE |
|---|---|---|---|---|---|---|---|---|
| HAND | Manual resin application | bucket and roller; brush; hand lay-up; squeegee; brushed gelcoat; putty | 0.126 | 0.286 | 0.0529 | 1 | 0.75 | UEF, manual |
| VBAG | Manual lay-up, vacuum bagged after roll-out | vac-bag; bagged; wet-preg under film | 0.126 | 0.286 | 0.0529 | 0.8 | 0.75 | UEF, manual x 0.8 (covered cure after roll-out) |
| FIT | Mechanical resin, non-atomized | FIT gun; fluid impingement; flow coater; pressure-fed roller; FIT chopper | 0.107 | 0.157 | 0.0165 | 1 | 0.75 | UEF, mechanical non-atomized |
| ATOM | Mechanical resin, atomized | air-assist airless chopper; conventional spray-up | 0.169 | 0.714 | 0.18 | 1 | 0.75 | UEF, mechanical atomized |
| GCSPR | Gelcoat, atomized spray | HVLP; cup gun; gelcoat gun; air-assist gelcoat | 0.445 | 1.0365 | 0.195 | 1 | 0.75 | UEF, gelcoat atomized |
| GCNA | Gelcoat, non-atomized | FIT gelcoat tip; gelcoat flow tip | 0.185 | 0.4506 | 0.0505 | 1 | 0.75 | UEF, gelcoat non-atomized |
| INF | Closed mold / vacuum infusion | infusion; VARTM; light RTM; SCRIMP | 0.03 | 0.03 | 0 | 1 | 0.03 | AP-42 sec. 4.4, closed molding, upper end 1-3% of monomer |
| COAT | Coatings, adhesives, solvents, catalyst | brush, roll or spray paint; wipe-down; gun cleaning; epoxy | 0 | 0 | 0 | 1 | 0 | Mass balance: all VOC and HAP assumed emitted |

**Sheet: Energy\_Factor**

| EN\_ID | NAME | STD\_UNIT | MMBTU\_PER\_UNIT | KG\_CO2\_PER\_MMBTU | G\_CH4\_PER\_MMBTU | G\_N2O\_PER\_MMBTU | KG\_CO2E\_PER\_UNIT | KG\_CO2BIO\_PER\_UNIT | FACTOR\_SET | SOURCE |
|---|---|---|---|---|---|---|---|---|---|---|
| ELEC | Grid electricity, ISO New England | KWH | 0.0034 |   |   |   | 0.2451 | 0 | 2025A | eGRID2022 subregion NEWE, total output: 536.4 lb CO2, 0.063 lb CH4, 0.008 lb N2O per MWh |
| PV | On-site solar used on site | KWH | 0.0034 | 0 | 0 | 0 | 0 | 0 | 2025A | Zero at point of use |
| NG | Natural gas | THERM | 0.1 | 53.06 | 1 | 0.1 | 5.3114 | 0 | 2025A | 40 CFR 98 Tables C-1, C-2 |
| OIL2 | No. 2 heating oil | GAL | 0.138 | 73.96 | 3 | 0.6 | 10.24 | 0 | 2025A | 40 CFR 98 Tables C-1, C-2 |
| LPG | Propane | GAL | 0.091 | 62.87 | 3 | 0.6 | 5.7433 | 0 | 2025A | 40 CFR 98 Tables C-1, C-2 |
| DSL | Diesel, yard equipment | GAL | 0.138 | 73.96 | 3 | 0.6 | 10.24 | 0 | 2025A | As No. 2 oil; off-road CH4/N2O difference ignored |
| PEL | Wood pellets | TON | 17.48 | 93.8 | 7.2 | 3.6 | 20.1999 | 1639.62 | 2025A | 40 CFR 98 Tables C-1, C-2, wood and wood residuals |
| CORD | Cordwood | TON | 17.48 | 93.8 | 7.2 | 3.6 | 20.1999 | 1639.62 | 2025A | As above. No current users |

**Sheet: Waste\_Stream**

| WST\_ID | NAME | WASTE\_CODES | LB\_GAL | LB\_CY | USUAL\_DISPO |
|---|---|---|---|---|---|
| W01 | Spent acetone / resin solvent | F003, D001 | 7 |   | HAZ |
| W02 | FRP trim, offcuts and scrap | non-haz |   | 400 | LANDFILL |
| W03 | Shrink wrap (LDPE film) | non-haz |   | 60 | RECYCLE |
| W04 | Bottom-paint sanding dust and blast grit | test D008; normally non-haz special |   | 1900 | LANDFILL |
| W05 | Wash-pad solids and sludge | non-haz special | 9.2 |   | LANDFILL |
| W06 | Used oil | used oil | 7.3 |   | RECYCLE |
| W07 | Paint-related waste, liquid | D001, F005 | 8 |   | HAZ |
| W08 | Wood scrap, clean | non-haz |   | 300 | ENERGY |

**Sheet: Unit\_Conv**

| KEY | DOMAIN | UNIT | BASIS | FACTOR | TO |
|---|---|---|---|---|---|
| MAT\|LB | MAT | LB | MASS | 1 | lb |
| MAT\|KG | MAT | KG | MASS | 2.2046 | lb |
| MAT\|TON | MAT | TON | MASS | 2000 | lb; short ton |
| MAT\|GAL | MAT | GAL | VOL | 1 | gal |
| MAT\|QT | MAT | QT | VOL | 0.25 | gal |
| MAT\|PT | MAT | PT | VOL | 0.125 | gal |
| MAT\|L | MAT | L | VOL | 0.2642 | gal |
| MAT\|DRUM | MAT | DRUM | DRUM | 1 | x DRUM\_LB in Material |
| MAT\|PAIL | MAT | PAIL | PAIL | 1 | x PAIL\_LB in Material |
| EN\|KWH | EN | KWH |   | 1 | kWh |
| EN\|MWH | EN | MWH |   | 1000 | kWh |
| EN\|THERM | EN | THERM |   | 1 | therm |
| EN\|CCF | EN | CCF |   | 1.026 | therm; 1,026 Btu/scf |
| EN\|GAL | EN | GAL |   | 1 | gal |
| EN\|L | EN | L |   | 0.2642 | gal |
| EN\|TON | EN | TON |   | 1 | short ton |
| EN\|BAG40 | EN | BAG40 |   | 0.02 | short ton; 40 lb bag |
| WST\|LB | WST | LB | MASS | 1 | lb |
| WST\|TON | WST | TON | MASS | 2000 | lb; short ton |
| WST\|KG | WST | KG | MASS | 2.2046 | lb |
| WST\|GAL | WST | GAL | VOL | 1 | gal |
| WST\|DRUM | WST | DRUM | VOL | 55 | gal |
| WST\|CY | WST | CY | CY | 1 | x LB\_CY in Waste\_Stream |

**Sheet: Material\_Use**

| REC\_ID | QTR | FAC\_ID | MAT\_ID | METH\_ID | QTY\_REP | UNIT\_REP | QTY\_LB | QTY\_GAL | UEF\_LB\_TON | STYRENE\_LB | MMA\_LB | OTHER\_HAP\_LB | HAP\_LB | VOC\_LB | SOURCE\_REF |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| M0001 | 2025Q1 | F01 | RS-01 | FIT | 12130 | LB | 12130 | 1325.68 | 86.32 | 523.531 | 0 | 0 | 523.531 | 523.531 | RET-2025Q1-F01 |
| M0002 | 2025Q1 | F01 | RS-01 | HAND | 5050 | LB | 5050 | 551.913 | 111.56 | 281.689 | 0 | 0 | 281.689 | 281.689 | RET-2025Q1-F01 |
| M0003 | 2025Q1 | F01 | RS-04 | HAND | 4.5 | DRUM | 2025 | 231.429 | 151.6 | 153.495 | 0 | 0 | 153.495 | 153.495 | RET-2025Q1-F01 |
| M0004 | 2025Q1 | F01 | GC-01 | GCSPR | 1300 | LB | 1300 | 120.37 | 284.8 | 185.12 | 39 | 0 | 224.12 | 224.12 | RET-2025Q1-F01 |
| M0005 | 2025Q1 | F01 | PY-01 | HAND | 12 | PAIL | 576 | 60 | 45.36 | 13.0637 | 0 | 0 | 13.0637 | 13.0637 | RET-2025Q1-F01 |
| M0006 | 2025Q1 | F01 | CT-05 | COAT | 21 | GAL | 243.6 | 21 | 0 | 0 | 0 | 19.488 | 19.488 | 58.8 | RET-2025Q1-F01 |
| M0007 | 2025Q1 | F01 | CT-03 | COAT | 17 | GAL | 164.9 | 17 | 0 | 0 | 0 | 9.894 | 9.894 | 59.5 | RET-2025Q1-F01 |
| M0008 | 2025Q1 | F01 | SV-01 | COAT | 4.5 | DRUM | 1633.5 | 247.5 | 0 | 0 | 0 | 0 | 0 | 0 | RET-2025Q1-F01 |
| M0009 | 2025Q1 | F01 | CA-01 | COAT | 310 | LB | 310 | 33.6957 | 0 | 0 | 0 | 0 | 0 | 0 | RET-2025Q1-F01 |
| M0010 | 2025Q1 | F02 | CT-01 | COAT | 54 | GAL | 820.8 | 54 | 0 | 0 | 0 | 77.976 | 77.976 | 180.36 | RET-2025Q1-F02 |
| M0011 | 2025Q1 | F02 | CT-02 | COAT | 16 | GAL | 273.6 | 16 | 0 | 0 | 0 | 30.096 | 30.096 | 52.48 | RET-2025Q1-F02 |
| M0012 | 2025Q1 | F02 | CT-03 | COAT | 15 | GAL | 145.5 | 15 | 0 | 0 | 0 | 8.73 | 8.73 | 52.5 | RET-2025Q1-F02 |
| M0013 | 2025Q1 | F02 | CT-06 | COAT | 14 | GAL | 105 | 14 | 0 | 0 | 0 | 1.05 | 1.05 | 51.8 | RET-2025Q1-F02 |
| M0014 | 2025Q1 | F02 | CT-07 | COAT | 4 | GAL | 29.4 | 4 | 0 | 0 | 0 | 6.468 | 6.468 | 29.4 | RET-2025Q1-F02 |
| M0015 | 2025Q1 | F02 | EP-01 | COAT | 11 | GAL | 105.6 | 11 | 0 | 0 | 0 | 0 | 0 | 0.88 | RET-2025Q1-F02 |
| M0016 | 2025Q1 | F02 | EP-02 | COAT | 3 | GAL | 25.2 | 3 | 0 | 0 | 0 | 0 | 0 | 1.05 | RET-2025Q1-F02 |
| M0017 | 2025Q1 | F02 | SV-01 | COAT | 19 | GAL | 125.4 | 19 | 0 | 0 | 0 | 0 | 0 | 0 | RET-2025Q1-F02 |
| M0018 | 2025Q1 | F02 | SV-02 | COAT | 10 | GAL | 64 | 10 | 0 | 0 | 0 | 0 | 0 | 64 | RET-2025Q1-F02 |
| M0019 | 2025Q1 | F02 | CT-04 | COAT | 6 | GAL | 59.4 | 6 | 0 | 0 | 0 | 1.782 | 1.782 | 19.2 | RET-2025Q1-F02 |
| M0020 | 2025Q1 | F03 | RS-05 | INF | 3930 | KG | 8664.16 | 998.175 | 28.2 | 122.165 | 0 | 0 | 122.165 | 122.165 | RET-2025Q1-F03 |
| M0021 | 2025Q1 | F03 | RS-04 | VBAG | 4.5 | DRUM | 2025 | 231.429 | 121.28 | 122.796 | 0 | 0 | 122.796 | 122.796 | RET-2025Q1-F03 |
| M0022 | 2025Q1 | F03 | GC-02 | GCSPR | 840 | LB | 840 | 79.2453 | 314.793 | 132.213 | 31.5 | 0 | 163.713 | 163.713 | RET-2025Q1-F03 |
| M0023 | 2025Q1 | F03 | PY-01 | HAND | 5 | PAIL | 240 | 25 | 45.36 | 5.4432 | 0 | 0 | 5.4432 | 5.4432 | RET-2025Q1-F03 |
| M0024 | 2025Q1 | F03 | SV-01 | COAT | 56 | GAL | 369.6 | 56 | 0 | 0 | 0 | 0 | 0 | 0 | RET-2025Q1-F03 |
| M0025 | 2025Q1 | F03 | CT-05 | COAT | 11 | GAL | 127.6 | 11 | 0 | 0 | 0 | 10.208 | 10.208 | 30.8 | RET-2025Q1-F03 |
| M0026 | 2025Q1 | F03 | CA-01 | COAT | 60 | KG | 132.277 | 14.378 | 0 | 0 | 0 | 0 | 0 | 0 | RET-2025Q1-F03 |
| M0027 | 2025Q1 | F04 | CT-01 | COAT | 58 | GAL | 881.6 | 58 | 0 | 0 | 0 | 83.752 | 83.752 | 193.72 | RET-2025Q1-F04 |
| M0028 | 2025Q1 | F04 | CT-03 | COAT | 16 | GAL | 155.2 | 16 | 0 | 0 | 0 | 9.312 | 9.312 | 56 | RET-2025Q1-F04 |
| M0029 | 2025Q1 | F04 | CT-05 | COAT | 11 | GAL | 127.6 | 11 | 0 | 0 | 0 | 10.208 | 10.208 | 30.8 | RET-2025Q1-F04 |
| M0030 | 2025Q1 | F04 | CT-07 | COAT | 5 | GAL | 36.75 | 5 | 0 | 0 | 0 | 8.085 | 8.085 | 36.75 | RET-2025Q1-F04 |
| M0031 | 2025Q1 | F04 | RS-03 | HAND | 430 | LB | 430 | 47.5138 | 140.16 | 30.1344 | 0 | 0 | 30.1344 | 30.1344 | RET-2025Q1-F04 |
| M0032 | 2025Q1 | F04 | GC-04 | HAND | 2 | PAIL | 104 | 10 | 94.4 | 4.9088 | 2.34 | 0 | 7.2488 | 7.2488 | RET-2025Q1-F04 |
| M0033 | 2025Q1 | F04 | SV-01 | COAT | 39 | GAL | 257.4 | 39 | 0 | 0 | 0 | 0 | 0 | 0 | RET-2025Q1-F04 |
| M0034 | 2025Q1 | F04 | SV-03 | COAT | 10 | GAL | 66.5 | 10 | 0 | 0 | 0 | 2.66 | 2.66 | 66.5 | RET-2025Q1-F04 |
| M0035 | 2025Q1 | F05 | CT-01 | COAT | 30 | GAL | 456 | 30 | 0 | 0 | 0 | 43.32 | 43.32 | 100.2 | RET-2025Q1-F05 |
| M0036 | 2025Q1 | F05 | CT-09 | COAT | 6 | GAL | 80.4 | 6 | 0 | 0 | 0 | 0 | 0 | 6.9 | RET-2025Q1-F05 |
| M0037 | 2025Q1 | F05 | CT-06 | COAT | 34 | QT | 63.75 | 8.5 | 0 | 0 | 0 | 0.6375 | 0.6375 | 31.45 | RET-2025Q1-F05 |
| M0038 | 2025Q1 | F05 | CT-08 | COAT | 2 | GAL | 16.2 | 2 | 0 | 0 | 0 | 2.43 | 2.43 | 10.2 | RET-2025Q1-F05 |
| M0039 | 2025Q1 | F05 | RS-01 | HAND | 31 | GAL | 283.65 | 31 | 111.56 | 15.822 | 0 | 0 | 15.822 | 15.822 | RET-2025Q1-F05 |
| M0040 | 2025Q1 | F05 | SV-01 | COAT | 15 | GAL | 99 | 15 | 0 | 0 | 0 | 0 | 0 | 0 | RET-2025Q1-F05 |
| M0041 | 2025Q1 | F05 | SV-02 | COAT | 8 | GAL | 51.2 | 8 | 0 | 0 | 0 | 0 | 0 | 51.2 | RET-2025Q1-F05 |
| M0042 | 2025Q1 | F06 | RS-01 | HAND | 3990 | LB | 3990 | 436.066 | 111.56 | 222.562 | 0 | 0 | 222.562 | 222.562 | RET-2025Q1-F06 |
| M0043 | 2025Q1 | F06 | GC-01 | GCSPR | 440 | LB | 440 | 40.7407 | 284.8 | 62.656 | 13.2 | 0 | 75.856 | 75.856 | RET-2025Q1-F06 |
| M0044 | 2025Q1 | F06 | PY-01 | HAND | 4 | PAIL | 192 | 20 | 45.36 | 4.3546 | 0 | 0 | 4.3546 | 4.3546 | RET-2025Q1-F06 |
| M0045 | 2025Q1 | F06 | SV-01 | COAT | 42 | GAL | 277.2 | 42 | 0 | 0 | 0 | 0 | 0 | 0 | RET-2025Q1-F06 |
| M0046 | 2025Q1 | F06 | CT-04 | COAT | 9 | GAL | 89.1 | 9 | 0 | 0 | 0 | 2.673 | 2.673 | 28.8 | RET-2025Q1-F06 |
| M0047 | 2025Q1 | F06 | CA-01 | COAT | 60 | LB | 60 | 6.5217 | 0 | 0 | 0 | 0 | 0 | 0 | RET-2025Q1-F06 |
| M0048 | 2025Q1 | F07 | RS-02 | FIT | 20790 | LB | 20790 | 2279.61 | 70.62 | 734.095 | 0 | 0 | 734.095 | 734.095 | RET-2025Q1-F07 |
| M0049 | 2025Q1 | F07 | RS-03 | HAND | 24 | DRUM | 12000 | 1325.97 | 140.16 | 840.96 | 0 | 0 | 840.96 | 840.96 | RET-2025Q1-F07 |
| M0050 | 2025Q1 | F07 | RS-04 | HAND | 10 | DRUM | 4500 | 514.286 | 151.6 | 341.1 | 0 | 0 | 341.1 | 341.1 | RET-2025Q1-F07 |
| M0051 | 2025Q1 | F07 | GC-01 | GCSPR | 3120 | LB | 3120 | 288.889 | 284.8 | 444.288 | 93.6 | 0 | 537.888 | 537.888 | RET-2025Q1-F07 |
| M0052 | 2025Q1 | F07 | GC-02 | GCSPR | 1030 | LB | 1030 | 97.1698 | 314.793 | 162.118 | 38.625 | 0 | 200.743 | 200.743 | RET-2025Q1-F07 |
| M0053 | 2025Q1 | F07 | PY-01 | HAND | 31 | PAIL | 1488 | 155 | 45.36 | 33.7478 | 0 | 0 | 33.7478 | 33.7478 | RET-2025Q1-F07 |
| M0054 | 2025Q1 | F07 | SV-01 | COAT | 6.5 | DRUM | 2359.5 | 357.5 | 0 | 0 | 0 | 0 | 0 | 0 | RET-2025Q1-F07 |
| M0055 | 2025Q1 | F07 | SV-04 | COAT | 9 | GAL | 60.3 | 9 | 0 | 0 | 0 | 10.854 | 10.854 | 60.3 | RET-2025Q1-F07 |
| M0056 | 2025Q1 | F07 | CT-05 | COAT | 34 | GAL | 394.4 | 34 | 0 | 0 | 0 | 31.552 | 31.552 | 95.2 | RET-2025Q1-F07 |
| M0057 | 2025Q1 | F07 | CA-01 | COAT | 680 | LB | 680 | 73.913 | 0 | 0 | 0 | 0 | 0 | 0 | RET-2025Q1-F07 |
| M0058 | 2025Q1 | F07 | GC-03 | GCSPR | 2 | PAIL | 100 | 10.101 | 480.626 | 24.0313 | 0 | 0 | 24.0313 | 24.0313 | RET-2025Q1-F07 |
| M0059 | 2025Q1 | F07 | RS-06 | HAND | 3 | DRUM | 1650 | 163.366 | 75.6 | 62.37 | 0 | 0 | 62.37 | 62.37 | RET-2025Q1-F07 |

… (340 more rows and more columns in the original file)

**Sheet: Energy\_Use**

| REC\_ID | QTR | FAC\_ID | EN\_ID | QTY\_REP | UNIT\_REP | QTY\_STD | MMBTU | CO2E\_T | CO2BIO\_T | SOURCE\_REF | QA\_FLAG | STATUS | LOAD\_DATE | NOTE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E0001 | 2025Q1 | F01 | ELEC | 70380 | KWH | 70380 | 240.137 | 17.248 | 0 | RET-2025Q1-F01 | BASE | ACTIVE | 2025-05-12 |   |
| E0002 | 2025Q1 | F01 | NG | 3075 | CCF | 3154.95 | 315.495 | 16.7574 | 0 | RET-2025Q1-F01 | BASE | ACTIVE | 2025-05-12 |   |
| E0003 | 2025Q1 | F01 | DSL | 122 | GAL | 122 | 16.836 | 1.2493 | 0 | RET-2025Q1-F01 | BASE;EST | ACTIVE | 2025-05-12 |   |
| E0004 | 2025Q1 | F02 | ELEC | 22420 | KWH | 22420 | 76.497 | 5.4944 | 0 | RET-2025Q1-F02 | BASE | ACTIVE | 2025-05-12 |   |
| E0005 | 2025Q1 | F02 | OIL2 | 1443 | GAL | 1443 | 199.134 | 14.7763 | 0 | RET-2025Q1-F02 | BASE | ACTIVE | 2025-05-12 |   |
| E0006 | 2025Q1 | F02 | LPG | 87 | GAL | 87 | 7.917 | 0.4997 | 0 | RET-2025Q1-F02 | BASE | ACTIVE | 2025-05-12 |   |
| E0007 | 2025Q1 | F02 | DSL | 105 | GAL | 105 | 14.49 | 1.0752 | 0 | RET-2025Q1-F02 | BASE;EST | ACTIVE | 2025-05-12 |   |
| E0008 | 2025Q1 | F03 | ELEC | 44420 | KWH | 44420 | 151.561 | 10.886 | 0 | RET-2025Q1-F03 | BASE | ACTIVE | 2025-05-12 |   |
| E0009 | 2025Q1 | F03 | PV | 15200 | KWH | 15200 | 51.8624 | 0 | 0 | RET-2025Q1-F03 | BASE | ACTIVE | 2025-05-12 |   |
| E0010 | 2025Q1 | F03 | LPG | 2726 | GAL | 2726 | 248.066 | 15.6562 | 0 | RET-2025Q1-F03 | BASE | ACTIVE | 2025-05-12 |   |
| E0011 | 2025Q1 | F04 | ELEC | 26550 | KWH | 26550 | 90.5886 | 6.5066 | 0 | RET-2025Q1-F04 | BASE | ACTIVE | 2025-05-12 |   |
| E0012 | 2025Q1 | F04 | OIL2 | 2037 | GAL | 2037 | 281.106 | 20.8589 | 0 | RET-2025Q1-F04 | BASE | ACTIVE | 2025-05-12 |   |
| E0013 | 2025Q1 | F04 | DSL | 128 | GAL | 128 | 17.664 | 1.3107 | 0 | RET-2025Q1-F04 | BASE | ACTIVE | 2025-05-12 |   |
| E0014 | 2025Q1 | F05 | ELEC | 13280 | KWH | 13280 | 45.3114 | 3.2545 | 0 | RET-2025Q1-F05 | BASE | ACTIVE | 2025-05-12 |   |
| E0015 | 2025Q1 | F05 | LPG | 1430 | GAL | 1430 | 130.13 | 8.2129 | 0 | RET-2025Q1-F05 | BASE | ACTIVE | 2025-05-12 |   |
| E0016 | 2025Q1 | F05 | DSL | 46 | GAL | 46 | 6.348 | 0.471 | 0 | RET-2025Q1-F05 | BASE | ACTIVE | 2025-05-12 |   |
| E0017 | 2025Q1 | F06 | ELEC | 10210 | KWH | 10210 | 34.8365 | 2.5022 | 0 | RET-2025Q1-F06 | BASE | ACTIVE | 2025-05-12 |   |
| E0018 | 2025Q1 | F06 | OIL2 | 1107 | GAL | 1107 | 152.766 | 11.3357 | 0 | RET-2025Q1-F06 | BASE | ACTIVE | 2025-05-12 |   |
| E0019 | 2025Q1 | F07 | ELEC | 107020 | KWH | 107020 | 365.152 | 26.2273 | 0 | RET-2025Q1-F07 | BASE | ACTIVE | 2025-05-12 |   |
| E0020 | 2025Q1 | F07 | OIL2 | 6561 | GAL | 6561 | 905.418 | 67.1847 | 0 | RET-2025Q1-F07 | BASE | ACTIVE | 2025-05-12 |   |
| E0021 | 2025Q1 | F07 | LPG | 412 | GAL | 412 | 37.492 | 2.3662 | 0 | RET-2025Q1-F07 | BASE | ACTIVE | 2025-05-12 |   |
| E0022 | 2025Q1 | F08 | ELEC | 22540 | KWH | 22540 | 76.9065 | 5.5239 | 0 | RET-2025Q1-F08 | BASE | ACTIVE | 2025-05-12 |   |
| E0023 | 2025Q1 | F08 | PEL | 281 | BAG40 | 5.62 | 98.2376 | 0.1135 | 9.2147 | RET-2025Q1-F08 | BASE | ACTIVE | 2025-05-12 |   |
| E0024 | 2025Q1 | F08 | LPG | 214 | GAL | 214 | 19.474 | 1.2291 | 0 | RET-2025Q1-F08 | BASE | ACTIVE | 2025-05-12 |   |
| E0025 | 2025Q1 | F08 | DSL | 35 | GAL | 35 | 4.83 | 0.3584 | 0 | RET-2025Q1-F08 | BASE;EST | ACTIVE | 2025-05-12 |   |
| E0026 | 2025Q2 | F01 | ELEC | 59040 | KWH | 59040 | 201.445 | 14.4689 | 0 | RET-2025Q2-F01 | BASE | ACTIVE | 2025-08-11 |   |
| E0027 | 2025Q2 | F01 | NG | 1170 | CCF | 1200.42 | 120.042 | 6.376 | 0 | RET-2025Q2-F01 | BASE | ACTIVE | 2025-08-11 |   |
| E0028 | 2025Q2 | F01 | DSL | 130 | GAL | 130 | 17.94 | 1.3312 | 0 | RET-2025Q2-F01 | BASE;EST | ACTIVE | 2025-08-11 |   |
| E0029 | 2025Q2 | F02 | ELEC | 19290 | KWH | 19290 | 65.8175 | 4.7274 | 0 | RET-2025Q2-F02 | BASE | ACTIVE | 2025-08-11 |   |
| E0030 | 2025Q2 | F02 | OIL2 | 456 | GAL | 456 | 62.928 | 4.6694 | 0 | RET-2025Q2-F02 | BASE | ACTIVE | 2025-08-11 |   |
| E0031 | 2025Q2 | F02 | LPG | 90 | GAL | 90 | 8.19 | 0.5169 | 0 | RET-2025Q2-F02 | BASE | ACTIVE | 2025-08-11 |   |
| E0032 | 2025Q2 | F02 | DSL | 230 | GAL | 230 | 31.74 | 2.3552 | 0 | RET-2025Q2-F02 | BASE;EST | ACTIVE | 2025-08-11 |   |
| E0033 | 2025Q2 | F03 | ELEC | 39380 | KWH | 39380 | 134.365 | 9.6508 | 0 | RET-2025Q2-F03 | BASE | ACTIVE | 2025-08-11 |   |
| E0034 | 2025Q2 | F03 | PV | 20430 | KWH | 20430 | 69.7072 | 0 | 0 | RET-2025Q2-F03 | BASE | ACTIVE | 2025-08-11 |   |
| E0035 | 2025Q2 | F03 | LPG | 1065 | GAL | 1065 | 96.915 | 6.1166 | 0 | RET-2025Q2-F03 | BASE | ACTIVE | 2025-08-11 |   |
| E0036 | 2025Q2 | F04 | ELEC | 22330 | KWH | 22330 | 76.19 | 5.4724 | 0 | RET-2025Q2-F04 | BASE | ACTIVE | 2025-08-11 |   |
| E0037 | 2025Q2 | F04 | OIL2 | 601 | GAL | 601 | 82.938 | 6.1542 | 0 | RET-2025Q2-F04 | BASE | ACTIVE | 2025-08-11 |   |
| E0038 | 2025Q2 | F04 | DSL | 290 | GAL | 290 | 40.02 | 2.9696 | 0 | RET-2025Q2-F04 | BASE | ACTIVE | 2025-08-11 |   |
| E0039 | 2025Q2 | F05 | ELEC | 11250 | KWH | 11250 | 38.385 | 2.757 | 0 | RET-2025Q2-F05 | BASE | ACTIVE | 2025-08-11 |   |
| E0040 | 2025Q2 | F05 | LPG | 570 | GAL | 570 | 51.87 | 3.2737 | 0 | RET-2025Q2-F05 | BASE | ACTIVE | 2025-08-11 |   |
| E0041 | 2025Q2 | F05 | DSL | 110 | GAL | 110 | 15.18 | 1.1264 | 0 | RET-2025Q2-F05 | BASE | ACTIVE | 2025-08-11 |   |
| E0042 | 2025Q2 | F06 | ELEC | 8600 | KWH | 8600 | 29.3432 | 2.1076 | 0 | RET-2025Q2-F06 | BASE | ACTIVE | 2025-08-11 |   |
| E0043 | 2025Q2 | F06 | OIL2 | 330 | GAL | 330 | 45.54 | 3.3792 | 0 | RET-2025Q2-F06 | BASE | ACTIVE | 2025-08-11 |   |
| E0044 | 2025Q2 | F07 | ELEC | 97940 | KWH | 97940 | 334.171 | 24.0021 | 0 | RET-2025Q2-F07 | BASE | ACTIVE | 2025-08-11 |   |
| E0045 | 2025Q2 | F07 | OIL2 | 2055 | GAL | 2055 | 283.59 | 21.0432 | 0 | RET-2025Q2-F07 | BASE | ACTIVE | 2025-08-11 |   |
| E0046 | 2025Q2 | F07 | LPG | 440 | GAL | 440 | 40.04 | 2.527 | 0 | RET-2025Q2-F07 | BASE | ACTIVE | 2025-08-11 |   |
| E0047 | 2025Q2 | F08 | ELEC | 20830 | KWH | 20830 | 71.072 | 5.1048 | 0 | RET-2025Q2-F08 | BASE | ACTIVE | 2025-08-11 |   |
| E0048 | 2025Q2 | F08 | PEL | 84 | BAG40 | 1.68 | 29.3664 | 0.0339 | 2.7546 | RET-2025Q2-F08 | BASE | ACTIVE | 2025-08-11 |   |
| E0049 | 2025Q2 | F08 | LPG | 200 | GAL | 200 | 18.2 | 1.1487 | 0 | RET-2025Q2-F08 | BASE | ACTIVE | 2025-08-11 |   |
| E0050 | 2025Q2 | F08 | DSL | 80 | GAL | 80 | 11.04 | 0.8192 | 0 | RET-2025Q2-F08 | BASE;EST | ACTIVE | 2025-08-11 |   |
| E0051 | 2025Q3 | F01 | ELEC | 57610 | KWH | 57610 | 196.565 | 14.1184 | 0 | RET-2025Q3-F01 | BASE | ACTIVE | 2025-11-10 |   |
| E0052 | 2025Q3 | F01 | NG | 605 | CCF | 620.73 | 62.073 | 3.297 | 0 | RET-2025Q3-F01 | BASE | ACTIVE | 2025-11-10 |   |
| E0053 | 2025Q3 | F01 | DSL | 131 | GAL | 131 | 18.078 | 1.3414 | 0 | RET-2025Q3-F01 | BASE;EST | ACTIVE | 2025-11-10 |   |
| E0054 | 2025Q3 | F02 | ELEC | 19270 | KWH | 19270 | 65.7492 | 4.7225 | 0 | RET-2025Q3-F02 | BASE | ACTIVE | 2025-11-10 |   |
| E0055 | 2025Q3 | F02 | OIL2 | 66 | GAL | 66 | 9.108 | 0.6758 | 0 | RET-2025Q3-F02 | BASE | ACTIVE | 2025-11-10 |   |
| E0056 | 2025Q3 | F02 | LPG | 83 | GAL | 83 | 7.553 | 0.4767 | 0 | RET-2025Q3-F02 | BASE | ACTIVE | 2025-11-10 |   |
| E0057 | 2025Q3 | F02 | DSL | 54 | GAL | 54 | 7.452 | 0.553 | 0 | RET-2025Q3-F02 | BASE;EST | ACTIVE | 2025-11-10 |   |
| E0058 | 2025Q3 | F03 | ELEC | 39830 | KWH | 39830 | 135.9 | 9.7611 | 0 | RET-2025Q3-F03 | BASE | ACTIVE | 2025-11-10 |   |
| E0059 | 2025Q3 | F03 | PV | 20540 | KWH | 20540 | 70.0825 | 0 | 0 | RET-2025Q3-F03 | BASE | ACTIVE | 2025-11-10 |   |

… (92 more rows in the original file)

**Sheet: Waste\_Out**

| REC\_ID | QTR | FAC\_ID | WST\_ID | QTY\_REP | UNIT\_REP | QTY\_LB | DISPO | SOURCE\_REF | QA\_FLAG | STATUS | LOAD\_DATE | NOTE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| W0001 | 2025Q1 | F01 | W01 | 2 | DRUM | 770 | HAZ | RET-2025Q1-F01 | BASE | ACTIVE | 2025-05-12 |   |
| W0002 | 2025Q1 | F01 | W02 | 2.2 | TON | 4400 | LANDFILL | RET-2025Q1-F01 | BASE | ACTIVE | 2025-05-12 |   |
| W0003 | 2025Q1 | F02 | W03 | 2200 | LB | 2200 | RECYCLE | RET-2025Q1-F02 | BASE | ACTIVE | 2025-05-12 |   |
| W0004 | 2025Q1 | F02 | W04 | 0.5 | CY | 950 | LANDFILL | RET-2025Q1-F02 | BASE;EST | ACTIVE | 2025-05-12 |   |
| W0005 | 2025Q1 | F02 | W05 | 1.5 | DRUM | 759 | LANDFILL | RET-2025Q1-F02 | BASE | ACTIVE | 2025-05-12 |   |
| W0006 | 2025Q1 | F02 | W06 | 44 | GAL | 321.2 | RECYCLE | RET-2025Q1-F02 | BASE | ACTIVE | 2025-05-12 |   |
| W0007 | 2025Q1 | F03 | W01 | 1.5 | DRUM | 577.5 | HAZ | RET-2025Q1-F03 | BASE | ACTIVE | 2025-05-12 |   |
| W0008 | 2025Q1 | F03 | W02 | 4 | CY | 1600 | LANDFILL | RET-2025Q1-F03 | BASE;EST | ACTIVE | 2025-05-12 |   |
| W0009 | 2025Q1 | F04 | W03 | 2980 | LB | 2980 | RECYCLE | RET-2025Q1-F04 | BASE | ACTIVE | 2025-05-12 |   |
| W0010 | 2025Q1 | F04 | W04 | 0.5 | CY | 950 | LANDFILL | RET-2025Q1-F04 | BASE | ACTIVE | 2025-05-12 |   |
| W0011 | 2025Q1 | F04 | W06 | 51 | GAL | 372.3 | RECYCLE | RET-2025Q1-F04 | BASE | ACTIVE | 2025-05-12 |   |
| W0012 | 2025Q1 | F04 | W07 | 1 | DRUM | 440 | HAZ | RET-2025Q1-F04 | BASE | ACTIVE | 2025-05-12 |   |
| W0013 | 2025Q1 | F05 | W03 | 1300 | LB | 1300 | RECYCLE | RET-2025Q1-F05 | BASE | ACTIVE | 2025-05-12 |   |
| W0014 | 2025Q1 | F05 | W06 | 24 | GAL | 175.2 | RECYCLE | RET-2025Q1-F05 | BASE | ACTIVE | 2025-05-12 |   |
| W0015 | 2025Q1 | F06 | W02 | 3 | CY | 1200 | LANDFILL | RET-2025Q1-F06 | BASE | ACTIVE | 2025-05-12 |   |
| W0016 | 2025Q1 | F07 | W01 | 4 | DRUM | 1540 | HAZ | RET-2025Q1-F07 | BASE | ACTIVE | 2025-05-12 |   |
| W0017 | 2025Q1 | F07 | W02 | 7.4 | TON | 14800 | LANDFILL | RET-2025Q1-F07 | BASE | ACTIVE | 2025-05-12 |   |
| W0018 | 2025Q1 | F08 | W08 | 5 | CY | 1500 | ENERGY | RET-2025Q1-F08 | BASE;EST | ACTIVE | 2025-05-12 |   |
| W0019 | 2025Q1 | F08 | W03 | 570 | LB | 570 | RECYCLE | RET-2025Q1-F08 | BASE | ACTIVE | 2025-05-12 |   |
| W0020 | 2025Q1 | F08 | W07 | 0.5 | DRUM | 220 | HAZ | RET-2025Q1-F08 | BASE | ACTIVE | 2025-05-12 |   |
| W0021 | 2025Q2 | F01 | W01 | 2 | DRUM | 770 | HAZ | RET-2025Q2-F01 | BASE | ACTIVE | 2025-08-11 |   |
| W0022 | 2025Q2 | F01 | W02 | 2.3 | TON | 4600 | LANDFILL | RET-2025Q2-F01 | BASE | ACTIVE | 2025-08-11 |   |
| W0023 | 2025Q2 | F02 | W03 | 5180 | LB | 5180 | RECYCLE | RET-2025Q2-F02 | BASE | ACTIVE | 2025-08-11 |   |
| W0024 | 2025Q2 | F02 | W04 | 0.5 | CY | 950 | LANDFILL | RET-2025Q2-F02 | BASE;EST | ACTIVE | 2025-08-11 |   |
| W0025 | 2025Q2 | F02 | W05 | 3 | DRUM | 1518 | LANDFILL | RET-2025Q2-F02 | BASE | ACTIVE | 2025-08-11 |   |
| W0026 | 2025Q2 | F02 | W06 | 279 | GAL | 2036.7 | RECYCLE | RET-2025Q2-F02 | BASE | ACTIVE | 2025-08-11 |   |
| W0027 | 2025Q2 | F03 | W01 | 1.5 | DRUM | 577.5 | HAZ | RET-2025Q2-F03 | BASE | ACTIVE | 2025-08-11 |   |
| W0028 | 2025Q2 | F03 | W02 | 4 | CY | 1600 | LANDFILL | RET-2025Q2-F03 | BASE;EST | ACTIVE | 2025-08-11 |   |
| W0029 | 2025Q2 | F04 | W03 | 6500 | LB | 6500 | RECYCLE | RET-2025Q2-F04 | BASE | ACTIVE | 2025-08-11 |   |
| W0030 | 2025Q2 | F04 | W04 | 1.5 | CY | 2850 | LANDFILL | RET-2025Q2-F04 | BASE | ACTIVE | 2025-08-11 |   |
| W0031 | 2025Q2 | F04 | W06 | 360 | GAL | 2628 | RECYCLE | RET-2025Q2-F04 | BASE | ACTIVE | 2025-08-11 |   |
| W0032 | 2025Q2 | F04 | W07 | 1 | DRUM | 440 | HAZ | RET-2025Q2-F04 | BASE | ACTIVE | 2025-08-11 |   |
| W0033 | 2025Q2 | F05 | W03 | 2890 | LB | 2890 | RECYCLE | RET-2025Q2-F05 | BASE | ACTIVE | 2025-08-11 |   |
| W0034 | 2025Q2 | F05 | W06 | 150 | GAL | 1095 | RECYCLE | RET-2025Q2-F05 | BASE | ACTIVE | 2025-08-11 |   |
| W0035 | 2025Q2 | F06 | W02 | 3 | CY | 1200 | LANDFILL | RET-2025Q2-F06 | BASE | ACTIVE | 2025-08-11 |   |
| W0036 | 2025Q2 | F07 | W01 | 4.5 | DRUM | 1732.5 | HAZ | RET-2025Q2-F07 | BASE | ACTIVE | 2025-08-11 |   |
| W0037 | 2025Q2 | F07 | W02 | 7 | TON | 14000 | LANDFILL | RET-2025Q2-F07 | BASE | ACTIVE | 2025-08-11 |   |
| W0038 | 2025Q2 | F08 | W08 | 5 | CY | 1500 | ENERGY | RET-2025Q2-F08 | BASE;EST | ACTIVE | 2025-08-11 |   |
| W0039 | 2025Q2 | F08 | W03 | 1320 | LB | 1320 | RECYCLE | RET-2025Q2-F08 | BASE | ACTIVE | 2025-08-11 |   |
| W0040 | 2025Q2 | F08 | W07 | 0.5 | DRUM | 220 | HAZ | RET-2025Q2-F08 | BASE | ACTIVE | 2025-08-11 |   |
| W0041 | 2025Q3 | F01 | W01 | 2 | DRUM | 770 | HAZ | RET-2025Q3-F01 | BASE | ACTIVE | 2025-11-10 |   |
| W0042 | 2025Q3 | F01 | W02 | 2.1 | TON | 4200 | LANDFILL | RET-2025Q3-F01 | BASE | ACTIVE | 2025-11-10 |   |
| W0043 | 2025Q3 | F02 | W03 | 1220 | LB | 1220 | RECYCLE | RET-2025Q3-F02 | BASE | ACTIVE | 2025-11-10 |   |
| W0044 | 2025Q3 | F02 | W04 | 0.5 | CY | 950 | LANDFILL | RET-2025Q3-F02 | BASE;EST | ACTIVE | 2025-11-10 |   |
| W0045 | 2025Q3 | F02 | W05 | 0.5 | DRUM | 253 | LANDFILL | RET-2025Q3-F02 | BASE | ACTIVE | 2025-11-10 |   |
| W0046 | 2025Q3 | F02 | W06 | 159 | GAL | 1160.7 | RECYCLE | RET-2025Q3-F02 | BASE | ACTIVE | 2025-11-10 |   |
| W0047 | 2025Q3 | F03 | W01 | 1.5 | DRUM | 577.5 | HAZ | RET-2025Q3-F03 | BASE | ACTIVE | 2025-11-10 |   |
| W0048 | 2025Q3 | F03 | W02 | 3.5 | CY | 1400 | LANDFILL | RET-2025Q3-F03 | BASE;EST | ACTIVE | 2025-11-10 |   |
| W0049 | 2025Q3 | F04 | W03 | 1650 | LB | 1650 | RECYCLE | RET-2025Q3-F04 | BASE | ACTIVE | 2025-11-10 |   |
| W0050 | 2025Q3 | F04 | W04 | 0.5 | CY | 950 | LANDFILL | RET-2025Q3-F04 | BASE | ACTIVE | 2025-11-10 |   |
| W0051 | 2025Q3 | F04 | W06 | 216 | GAL | 1576.8 | RECYCLE | RET-2025Q3-F04 | BASE | ACTIVE | 2025-11-10 |   |
| W0052 | 2025Q3 | F04 | W07 | 1 | DRUM | 440 | HAZ | RET-2025Q3-F04 | BASE | ACTIVE | 2025-11-10 |   |
| W0053 | 2025Q3 | F05 | W03 | 750 | LB | 750 | RECYCLE | RET-2025Q3-F05 | BASE | ACTIVE | 2025-11-10 |   |
| W0054 | 2025Q3 | F05 | W06 | 94 | GAL | 686.2 | RECYCLE | RET-2025Q3-F05 | BASE | ACTIVE | 2025-11-10 |   |
| W0055 | 2025Q3 | F06 | W02 | 2.5 | CY | 1000 | LANDFILL | RET-2025Q3-F06 | BASE | ACTIVE | 2025-11-10 |   |
| W0056 | 2025Q3 | F07 | W01 | 4 | DRUM | 1540 | HAZ | RET-2025Q3-F07 | BASE | ACTIVE | 2025-11-10 |   |
| W0057 | 2025Q3 | F07 | W02 | 6.4 | TON | 12800 | LANDFILL | RET-2025Q3-F07 | BASE | ACTIVE | 2025-11-10 |   |
| W0058 | 2025Q3 | F08 | W08 | 5 | CY | 1500 | ENERGY | RET-2025Q3-F08 | BASE;EST | ACTIVE | 2025-11-10 |   |
| W0059 | 2025Q3 | F08 | W03 | 340 | LB | 340 | RECYCLE | RET-2025Q3-F08 | BASE | ACTIVE | 2025-11-10 |   |

… (61 more rows in the original file)

**Sheet: Rolling\_12**

| 12-month rolling totals |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Window | 2025Q3 | 2025Q4 | 2026Q1 | 2026Q2 |   | Change B2:E2 to move the window. Short tons, except energy (MMBtu) and CO2e (metric tons, fossil and grid only). |   |   |   |   |   |   |   |
| FAC\_ID | FAC\_NAME | STYRENE\_T | HAP\_T | VOC\_T | LIM\_STYRENE | LIM\_HAP | LIM\_VOC | PCT\_STYRENE | PCT\_HAP | PCT\_VOC | STATUS | MMBTU | CO2E\_T |
| F01 | Fore River Boat Works | 2.4645 | 2.609 | 2.7912 | 3.6 | 4.5 | 5 | 0.6846 | 0.5798 | 0.5582 | OK | 1750.06 | 110.518 |
| F02 | Cousins Narrows Yacht Yard | 0 | 0.2428 | 0.8581 |   |   |   |   |   |   | NO LIMIT | 800.88 | 58.3762 |
| F03 | Quahog Bay Composites | 0.7689 | 0.8507 | 0.9498 | 1.5 | 2 | 3 | 0.5126 | 0.4253 | 0.3166 | OK | 1426.59 | 80.2616 |
| F04 | Sheepscot Marine - Wiscasset | 0.0739 | 0.3394 | 0.9456 |   | 1 | 3 |   | 0.3394 | 0.3152 | OK | 1115.63 | 81.9669 |
| F05 | Sheepscot Marine - Boothbay | 0.0324 | 0.1214 | 0.4261 |   |   |   |   |   |   | NO LIMIT | 504.007 | 33.6324 |
| F07 | Penobscot Hull &amp; Deck | 5.1297 | 5.4811 | 5.7081 | 6 | 7.5 | 8 | 0.855 | 0.7308 | 0.7135 | WATCH | 3654.49 | 265.955 |
| F08 | Eggemoggin Yacht Services | 0 | 0.139 | 0.7746 |   |   |   |   |   |   | NO LIMIT | 624.376 | 29.1872 |
| F09 | Presumpscot Skiff Company | 0.1802 | 0.191 | 0.2369 | 2 | 2.5 | 3 |   |   |   | PARTIAL | 87.5094 | 5.6025 |

**Sheet: Load\_Log**

| LOAD\_ID | LOAD\_DATE | QTR | FAC\_ID | SOURCE\_REF | N\_MAT | N\_EN | N\_WST | N\_VAR | N\_NEW | N\_EST | LOADED\_BY | COMMENT |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| L-2025Q1-F01 | 2025-05-12 | 2025Q1 | F01 | RET-2025Q1-F01 | 9 | 3 | 2 | 0 | 0 | 1 | SM | First load. No prior year, so no VAR or NEW tests in 2025. |
| L-2025Q1-F02 | 2025-05-12 | 2025Q1 | F02 | RET-2025Q1-F02 | 10 | 4 | 4 | 0 | 0 | 3 | SM |   |
| L-2025Q1-F03 | 2025-05-12 | 2025Q1 | F03 | RET-2025Q1-F03 | 7 | 3 | 2 | 0 | 0 | 1 | SM |   |
| L-2025Q1-F04 | 2025-05-12 | 2025Q1 | F04 | RET-2025Q1-F04 | 8 | 3 | 4 | 0 | 0 | 0 | SM |   |
| L-2025Q1-F05 | 2025-05-12 | 2025Q1 | F05 | RET-2025Q1-F05 | 7 | 3 | 2 | 0 | 0 | 0 | SM |   |
| L-2025Q1-F06 | 2025-05-12 | 2025Q1 | F06 | RET-2025Q1-F06 | 6 | 2 | 1 | 0 | 0 | 0 | SM |   |
| L-2025Q1-F07 | 2025-05-12 | 2025Q1 | F07 | RET-2025Q1-F07 | 12 | 3 | 2 | 0 | 0 | 0 | SM |   |
| L-2025Q1-F08 | 2025-05-12 | 2025Q1 | F08 | RET-2025Q1-F08 | 8 | 4 | 3 | 0 | 0 | 2 | SM |   |
| L-2025Q2-F01 | 2025-08-11 | 2025Q2 | F01 | RET-2025Q2-F01 | 9 | 3 | 2 | 0 | 0 | 1 | SM |   |
| L-2025Q2-F02 | 2025-08-11 | 2025Q2 | F02 | RET-2025Q2-F02 | 9 | 4 | 4 | 0 | 0 | 3 | SM |   |
| L-2025Q2-F03 | 2025-08-11 | 2025Q2 | F03 | RET-2025Q2-F03 | 7 | 3 | 2 | 0 | 0 | 1 | SM |   |
| L-2025Q2-F04 | 2025-08-11 | 2025Q2 | F04 | RET-2025Q2-F04 | 8 | 3 | 4 | 0 | 0 | 0 | SM |   |
| L-2025Q2-F05 | 2025-08-11 | 2025Q2 | F05 | RET-2025Q2-F05 | 7 | 3 | 2 | 0 | 0 | 0 | SM |   |
| L-2025Q2-F06 | 2025-08-11 | 2025Q2 | F06 | RET-2025Q2-F06 | 6 | 2 | 1 | 0 | 0 | 0 | SM |   |
| L-2025Q2-F07 | 2025-08-11 | 2025Q2 | F07 | RET-2025Q2-F07 | 10 | 3 | 2 | 0 | 0 | 0 | SM |   |
| L-2025Q2-F08 | 2025-08-11 | 2025Q2 | F08 | RET-2025Q2-F08 | 8 | 4 | 3 | 0 | 0 | 2 | SM |   |
| L-2025Q3-F01 | 2025-11-10 | 2025Q3 | F01 | RET-2025Q3-F01 | 9 | 3 | 2 | 0 | 0 | 1 | SM |   |
| L-2025Q3-F02 | 2025-11-10 | 2025Q3 | F02 | RET-2025Q3-F02 | 9 | 4 | 4 | 0 | 0 | 3 | SM |   |
| L-2025Q3-F03 | 2025-11-10 | 2025Q3 | F03 | RET-2025Q3-F03 | 7 | 3 | 2 | 0 | 0 | 1 | SM | QUERY: infusion resin high for hulls reported. Asked Julie Jenkins 2025-11-12. Closed 2026-01-22, see R-001. |
| L-2025Q3-F04 | 2025-11-10 | 2025Q3 | F04 | RET-2025Q3-F04 | 8 | 3 | 4 | 0 | 0 | 0 | SM |   |
| L-2025Q3-F05 | 2025-11-10 | 2025Q3 | F05 | RET-2025Q3-F05 | 7 | 3 | 2 | 0 | 0 | 0 | SM |   |
| L-2025Q3-F06 | 2025-11-10 | 2025Q3 | F06 | RET-2025Q3-F06 | 6 | 2 | 1 | 0 | 0 | 0 | SM |   |
| L-2025Q3-F07 | 2025-11-10 | 2025Q3 | F07 | RET-2025Q3-F07 | 12 | 3 | 2 | 0 | 0 | 0 | SM |   |
| L-2025Q3-F08 | 2025-11-10 | 2025Q3 | F08 | RET-2025Q3-F08 | 8 | 4 | 3 | 0 | 0 | 2 | SM |   |
| L-2025Q4-F01 | 2026-02-09 | 2025Q4 | F01 | RET-2025Q4-F01 | 9 | 3 | 2 | 0 | 0 | 1 | SM |   |
| L-2025Q4-F02 | 2026-02-09 | 2025Q4 | F02 | RET-2025Q4-F02 | 10 | 4 | 4 | 0 | 0 | 3 | SM |   |
| L-2025Q4-F03 | 2026-02-09 | 2025Q4 | F03 | RET-2025Q4-F03 | 7 | 3 | 2 | 0 | 0 | 1 | SM |   |
| L-2025Q4-F04 | 2026-02-09 | 2025Q4 | F04 | RET-2025Q4-F04 | 8 | 3 | 4 | 0 | 0 | 0 | SM |   |
| L-2025Q4-F05 | 2026-02-09 | 2025Q4 | F05 | RET-2025Q4-F05 | 7 | 3 | 2 | 0 | 0 | 0 | SM |   |
| L-2025Q4-F06 | 2026-02-09 | 2025Q4 | F06 | RET-2025Q4-F06 | 6 | 2 | 1 | 0 | 0 | 0 | SM |   |
| L-2025Q4-F07 | 2026-02-09 | 2025Q4 | F07 | RET-2025Q4-F07 | 10 | 3 | 2 | 0 | 0 | 0 | SM | Return arrived 2026-02-03, two weeks late. |
| L-2025Q4-F08 | 2026-02-09 | 2025Q4 | F08 | RET-2025Q4-F08 | 8 | 4 | 3 | 0 | 0 | 2 | SM |   |
| L-2026Q1-F01 | 2026-05-11 | 2026Q1 | F01 | RET-2026Q1-F01 | 9 | 3 | 2 | 0 | 0 | 1 | SM |   |
| L-2026Q1-F02 | 2026-05-11 | 2026Q1 | F02 | RET-2026Q1-F02 | 10 | 4 | 4 | 0 | 0 | 3 | SM |   |
| L-2026Q1-F03 | 2026-05-11 | 2026Q1 | F03 | RET-2026Q1-F03 | 7 | 3 | 2 | 0 | 0 | 1 | SM |   |
| L-2026Q1-F04 | 2026-05-11 | 2026Q1 | F04 | RET-2026Q1-F04 | 8 | 3 | 4 | 1 | 0 | 0 | SM |   |
| L-2026Q1-F05 | 2026-05-11 | 2026Q1 | F05 | RET-2026Q1-F05 | 7 | 3 | 2 | 0 | 0 | 0 | SM |   |
| L-2026Q1-F06 | 2026-05-11 | 2026Q1 | F06 | RET-2026Q1-F06 | 6 | 2 | 1 | 0 | 0 | 0 | SM | Yard office says this may be their last season in the co-op. |
| L-2026Q1-F07 | 2026-05-11 | 2026Q1 | F07 | RET-2026Q1-F07 | 10 | 3 | 2 | 0 | 0 | 0 | SM |   |
| L-2026Q1-F08 | 2026-05-11 | 2026Q1 | F08 | RET-2026Q1-F08 | 8 | 4 | 3 | 0 | 0 | 2 | SM |   |
| L-2026Q2-F01 | 2026-08-11 | 2026Q2 | F01 | RET-2026Q2-F01 | 10 | 3 | 2 | 0 | 1 | 1 |   |   |
| L-2026Q2-F02 | 2026-08-11 | 2026Q2 | F02 | RET-2026Q2-F02 | 10 | 4 | 4 | 1 | 1 | 3 |   | QUERY: Walter, your 2026Q2 return shows 9 gal of R-4 reducer, used for mixing and gun cleaning. In 2025Q2 it was 5 gal, so that is up 80%. Over the same period Regatta topside only went from 18 to 21 gal. Is 9 gal the right figure? If it is, what drove the increase? If it is not, please send me the … |
| L-2026Q2-F03 | 2026-08-11 | 2026Q2 | F03 | RET-2026Q2-F03 | 9 | 3 | 2 | 2 | 2 | 1 |   |   |
| L-2026Q2-F04 | 2026-08-11 | 2026Q2 | F04 | RET-2026Q2-F04 | 8 | 3 | 4 | 3 | 0 | 0 |   |   |
| L-2026Q2-F05 | 2026-08-11 | 2026Q2 | F05 | RET-2026Q2-F05 | 7 | 3 | 2 | 1 | 0 | 0 |   | QUERY: Duane, your stores export shows 27 gal of AquaGuard waterborne issued at Boothbay in 2026Q2: 8 gal on April 15, 5 on April 23, 9 on May 28 and 5 on June 16, with nothing returned to stores. In 2025Q2 it was 13 gal, so that is up 108%. Is 27 gal the right figure for what was used? If it is, … |
| L-2026Q2-F07 | 2026-08-11 | 2026Q2 | F07 | RET-2026Q2-F07 | 12 | 3 | 2 | 1 | 2 | 0 |   |   |
| L-2026Q2-F08 | 2026-08-11 | 2026Q2 | F08 | RET-2026Q2-F08 | 8 | 4 | 3 | 1 | 0 | 2 |   |   |
| L-2026Q2-F09 | 2026-08-11 | 2026Q2 | F09 | RET-2026Q2-F09 | 6 | 2 | 1 | 0 | 9 | 1 |   |   |

… (1 more sheets in the original file: Revision\_Log)
