# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 25-118\_coagulant\_study\_calculations.xlsx

[Open the file](output/25-118_coagulant_study_calculations.xlsx) · Excel workbook, 86 KB

**Sheet: Summary**

| Perrin Mills WTP coagulant study: calculation workbook |   |   |   |   |   |
|---|---|---|---|---|---|
| Project 25-118.  Results below are live links to the working tabs. |   |   |   |   |   |
| Answer |   |   |   |   |   |
| Coagulant for the plant trial | Ferric chloride |   |   |   |   |
|   | Warm, May to Nov | Cold, Dec to Apr | Whole year | 2025 alum, year | Note |
| Dose, mg/L | 30 | 35 |   | 45.6051 | as anhydrous FeCl3; 2025 alum as dry alum |
| Caustic to pH 7.6, mg/L NaOH | 19.5 | 24 |   | 16.8523 |   |
| Chemical cost, \$/MG | 195.297 | 233.469 | 209.146 | 182.299 | coagulant plus caustic, Quote Q26-0388 |
| Chemical cost, \$/yr |   |   | 86849.8 | 75701.3 | 2025 monthly flows |
| TOC removal ratio | 1.2608 | 1.198 |   | 1.04 | limit 1.15; 2025 figure is the plant running annual average |
| Settled turbidity, 7 min, NTU | 0.66 | 0.81 |   |   | limit 1.0 |
| Feed rate, average / max day, gph | 2.7 / 4.1 | 2.6 / 3.3 |   |   | one pump = 6.0 gph; season average and season max day |
| Days in bulk tank, year average flow | 41.2784 | 35.3815 |   |   | target 30 |
| Chloride-to-sulfate mass ratio | 2.6669 | 3.0475 |   | 0.8 / 0.9 | 2025 alum column = warm / cold round |
| Dry solids, tons/yr |   |   | 63.9123 | 44.0402 |   |
| Lowest passing dose, mg/L |   |   |   |   |   |
| Coagulant | Round 1, warm | Round 2, cold | Passes both? |   |   |
| Alum | 60 | none | no |   |   |
| Ferric chloride | 30 | 35 | yes |   |   |
| PACl | none | none | no |   |   |
| Tabs |   |   |   |   |   |
| Inputs | Criteria, Step 1 table, constants, quote prices and properties, equipment |   |   |   |   |
| Bench, Lab, Plant2025 | Source data as received; nothing calculated on Bench or Lab |   |   |   |   |
| Raw | Raw water and required TOC removal for each round |   |   |   |   |
| Jars | The reduction: every jar, all five criteria, PODR, cost, solids |   |   |   |   |
| Screen | Lowest passing dose, PODR by series, selection, equal-metal comparison |   |   |   |   |
| Cost | Monthly and annual cost, solids by month |   |   |   |   |
| PlantFit | Pumps, storage, caustic, materials, trial totes, basin loading |   |   |   |   |
| Solids\_CSMR | Solids and chloride-to-sulfate ratio |   |   |   |   |
| DBP\_SDS | TTHM and HAA5, Round 1 |   |   |   |   |
| QC | Duplicates, blanks, margins, jars against plant, source checks |   |   |   |   |
| Charts | Dose-response, by metal and by product dose |   |   |   |   |
| Judgment calls to check |   |   |   |   |   |
| 1.  Step 1 removal table comes from the federal rule (40 CFR 141.135); the plan cites it without printing it. |   |   |   |   |   |
| 2.  Current alum for CSMR and solids by round = 45 mg/L (Round 1) and 44 mg/L (Round 2), the doses noted on the bench sheets. The annual figures use the 2025 monthly doses. |   |   |   |   |   |
| 3.  Average flow for the 30-day storage check = 2025 day-weighted average. Season averages and the busiest month are shown beside it. |   |   |   |   |   |
| 4.  R2-F jar 4 uses the re-run, 4R. Duplicates are not averaged in. |   |   |   |   |   |
| 5.  PACl metal content comes from the quoted 10.3% Al2O3; alum and ferric from formula weights. |   |   |   |   |   |
| 6.  Trial totes assume a 30-day run in each season; the plan does not set a trial length. |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |
|---|---|---|---|---|---|
| Blue = typed from a source document or a fixed constant. Black = formula. Change values here and everything downstream follows. |   |   |   |   |   |
| Screening criteria (test plan, section 4) |   |   |   |   |   |
| Criterion | Limit | Unit |   |   |   |
| TOC removal ratio, minimum | 1.15 | ratio |   |   |   |
| Settled turbidity at 7 min, maximum | 1 | NTU |   |   |   |
| Settled pH, minimum | 6.5 | pH |   |   |   |
| Settled alkalinity, minimum | 40 | mg/L CaCO3 |   |   |   |
| Dissolved aluminum, maximum | 0.1 | mg/L |   |   |   |
| Dissolved iron, maximum | 0.3 | mg/L |   |   |   |
| PODR slope, minimum | 0.3 | mg/L TOC per 10 mg/L alum |   |   |   |
| Step 1 enhanced coagulation, required TOC removal, % (40 CFR 141.135(b)(2)) |   |   |   |   |   |
| Raw TOC, mg/L | Alk 0 to 60 | Alk &gt;60 to 120 | Alk &gt;120 |   |   |
| &gt;2.0 to 4.0 | 35 | 25 | 15 |   |   |
| &gt;4.0 to 8.0 | 45 | 35 | 25 |   |   |
| &gt;8.0 | 50 | 40 | 30 |   |   |
| Standard federal table; not printed in the plan. The 2025 plant file uses the same values (checked on tab QC). |   |   |   |   |   |
| Constants |   |   |   |   |   |
| Constant | Value | Unit |   |   | Source / note |
| Pounds per MG per mg/L | 8.34 |   |   |   | Standard |
| Atomic weight, Al | 26.982 | g/mol |   |   |   |
| Atomic weight, Fe | 55.845 | g/mol |   |   |   |
| Molecular weight, alum | 594.36 | g/mol |   |   | Al2(SO4)3·14H2O, the dose basis in the plan and the quote |
| Molecular weight, FeCl3 | 162.2 | g/mol |   |   | anhydrous |
| Molecular weight, Al2O3 | 101.961 | g/mol |   |   |   |
| Solids per mg/L Al | 4.9 | mg/mg |   |   | Plan section 5 |
| Solids per mg/L Fe | 2.9 | mg/mg |   |   | Plan section 5 |
| Solids per NTU raw turbidity | 1.5 | mg/L per NTU |   |   | Plan section 5 |
| PACl Al2O3 content | 0.103 | w/w |   |   | Quote Q26-0388, typical properties |
| PACl basicity | 0.7 |   |   |   | Quote |
| Caustic price | 1.44 | \$/gal solution |   |   | Quote item 4, 25% NaOH |
| Caustic active strength | 2.67 | lb NaOH/gal |   |   | Quote |
| Caustic price, per lb NaOH | 0.5393 | \$/lb NaOH |   |   | calculated |
| Pounds per ton | 2000 | lb |   |   | Quote terms |
| Coagulant properties, per mg of the dose basis |   |   |   |   |   |
| Property | A | F | P | Unit | Source / note |
| Coagulant | Alum | Ferric chloride | PACl |   |   |
| Dose basis | dry alum, 14H2O | FeCl3, anhydrous | neat product |   | Plan section 2; stocks on the bench sheets match |
| Metal | Al | Fe | Al |   |   |
| Metal fraction of dose | 0.0908 | 0.3443 | 0.0545 | mg metal/mg | from formula weights; PACl from quoted Al2O3 |
| Metal, mmol per mg of dose | 0.0034 | 0.0062 | 0.002 | mmol/mg |   |
| Quoted price | 560 | 860 | 0.46 | \$/dry ton, \$/dry ton, \$/lb | Quote Q26-0388, Feb 24 2026, valid through June 30 2026 |
| Price per lb of dose basis | 0.28 | 0.43 | 0.46 | \$/lb |   |
| Active strength | 5.4 | 4.7 | 10.01 | lb dose basis/gal | Quote |
| Dry solids factor | 4.9 | 2.9 | 4.9 | mg/mg metal |   |
| Chloride added | 0 | 0.6557 | 0.064 | mg/mg dose | FeCl3 stoichiometric (quote: 26.2% / 40% = 0.655); PACl quote |
| Sulfate added | 0.4849 | 0 | 0 | mg/mg dose | Alum stoichiometric (quote: 23.5% / 48.5% = 0.485) |
| Dissolved metal limit | 0.1 | 0.3 | 0.1 | mg/L | Plan section 4 |
| Alkalinity used, theoretical | 0.5052 | 0.9256 | 0.091 | mg CaCO3/mg dose | for the check on tab QC |
| NSF/ANSI/CAN 60 maximum use | 150 | 100 | 250 | mg/L | Quote |
| Dissolved metal analyte in lab file | Aluminum, dissolved | Iron, dissolved | Aluminum, dissolved |   |   |
| Equipment (operating data workbook, tab Chem feed, as found 9/22/2025) |   |   |   |   |   |
| Item | Value | Unit |   |   | Note |
| Coagulant bulk tank, usable | 2500 | gal |   |   | XLPE, double wall, 2017 |
| Coagulant day tank | 125 | gal |   |   | XLPE, on scale |
| Coagulant feed pump, maximum, each | 6 | gph |   |   | 2 peristaltic, duty/standby; one pump must carry max day |
| Coagulant feed pump, minimum | 0.1 | gph |   |   |   |
| Caustic bulk tank, usable | 2000 | gal |   |   | XLPE, heat traced |
| Caustic feed pump, maximum, each | 8 | gph |   |   | 2 diaphragm |
| Plant rated capacity | 2 | MGD |   |   |   |

… (4 more rows in the original file)

**Sheet: Bench**

| Bench sheets, transcribed |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All 36 jars from 25-118\_jar\_test\_bench\_sheets.xlsx, same values, one row per jar. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Round and series conditions |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sheet | Round | Series | Date | Raw temp, C | Raw turbidity, NTU | Raw pH | Product source | Raw alk, mg/L CaCO3 | Stock, g/L | Jar volume, L |   |   | Bench notes |
| R1-A | 1 | A | 10/14/2025 | 14.1 | 4.8 | 7.72 | plant bulk tank, sampled same morning | 84 | 10 | 2 |   |   | Plant was feeding alum at 45 mg/L (dry) when the carboys were filled. |
| R1-F | 1 | F | 10/14/2025 | 14.1 | 4.8 | 7.72 | Niagara Basin sample jug, lot FC-25-0917 | 84 | 10 | 2 |   |   | Jars 5 and 6 supernatant faintly yellow before filtering; gone after filter. |
| R1-P | 1 | P | 10/15/2025 | 14.1 | 4.8 | 7.72 | Niagara Basin sample jug, lot P70-25-0842 | 84 | 10 | 2 |   |   | Run the morning after the other two. Same raw carboys, held overnight at 4 C and brought back to plant temp before dosing. No caustic needed for jar 1 to speak of (one drop). |
| R2-A | 2 | A | 02/10/2026 | 2.8 | 2.1 | 7.58 | plant bulk tank, sampled same morning | 92 | 10 | 2 |   |   | Jars run in cold water bath; temp held 2.8 to 3.4 C through settling. Plant was feeding alum at 44 mg/L (dry). |
| R2-F | 2 | F | 02/10/2026 | 2.8 | 2.1 | 7.58 | Niagara Basin sample jug, lot FC-25-0917 | 92 | 10 | 2 |   |   | Jar 4: syringe double-pumped, jar dumped. Re-run right after in the spare position as 4R, same carboy, same mix. Only 4R went to the lab. Water bath 2.8 to 3.5 C. |
| R2-P | 2 | P | 02/11/2026 | 2.8 | 2.1 | 7.58 | Niagara Basin sample jug, lot P70-25-0842 | 92 | 10 | 2 |   |   | Water bath 2.7 to 3.3 C. |
| Jars |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lab sample ID | Round | Series | Jar | Stock added, mL | First floc, min | Turbidity 7 min, NTU | Floc at end of slow mix | Turbidity 15 min, NTU | pH, settled | Alkalinity, settled | NaOH to pH 7.6, mg/L | Bench sheet |   |
| PM-R1-A1 | 1 | A | 1 | 4 | 9 | 2.6 | pin floc | 2.1 | 7.18 | 75 | 6 | R1-A |   |
| PM-R1-A2 | 1 | A | 2 | 6 | 8 | 1.7 | fine | 1.3 | 7.02 | 69 | 10 | R1-A |   |
| PM-R1-A3 | 1 | A | 3 | 8 | 7 | 1.1 | fine-med | 0.9 | 6.89 | 65 | 13.5 | R1-A |   |
| PM-R1-A4 | 1 | A | 4 | 10 | 6 | 0.82 | med | 0.65 | 6.75 | 58 | 17.5 | R1-A |   |
| PM-R1-A5 | 1 | A | 5 | 12 | 5 | 0.71 | med-large | 0.57 | 6.64 | 53 | 21 | R1-A |   |
| PM-R1-A6 | 1 | A | 6 | 14 | 4 | 0.78 | large, some carryover | 0.63 | 6.57 | 48 | 25 | R1-A |   |
| PM-R1-F1 | 1 | F | 1 | 3 | 9 | 1.9 | fine | 1.6 | 7.06 | 71 | 9 | R1-F |   |
| PM-R1-F2 | 1 | F | 2 | 4 | 8 | 1.2 | fine-med | 1 | 6.93 | 66 | 12.5 | R1-F |   |
| PM-R1-F3 | 1 | F | 3 | 5 | 7 | 0.84 | med | 0.63 | 6.82 | 60 | 16 | R1-F |   |
| PM-R1-F4 | 1 | F | 4 | 6 | 6 | 0.66 | med-large | 0.54 | 6.7 | 56 | 19.5 | R1-F |   |
| PM-R1-F5 | 1 | F | 5 | 7 | 5 | 0.61 | large, dense | 0.48 | 6.62 | 52 | 22.5 | R1-F |   |
| PM-R1-F6 | 1 | F | 6 | 8 | 4 | 0.72 | large, lt. orange tint | 0.59 | 6.52 | 47 | 26 | R1-F |   |
| PM-R1-P1 | 1 | P | 1 | 5 | 5 | 1.2 | med | 1 | 7.57 | 81 | 0.5 | R1-P |   |
| PM-R1-P2 | 1 | P | 2 | 8 | 4 | 0.74 | med | 0.58 | 7.48 | 80 | 1.5 | R1-P |   |
| PM-R1-P3 | 1 | P | 3 | 11 | 4 | 0.52 | large | 0.43 | 7.4 | 78 | 2.5 | R1-P |   |
| PM-R1-P4 | 1 | P | 4 | 14 | 3 | 0.44 | large | 0.35 | 7.33 | 78 | 3.5 | R1-P |   |
| PM-R1-P5 | 1 | P | 5 | 17 | 3 | 0.41 | large | 0.33 | 7.25 | 75 | 4.5 | R1-P |   |
| PM-R1-P6 | 1 | P | 6 | 20 | 2 | 0.47 | large, fluffy | 0.35 | 7.19 | 76 | 5.5 | R1-P |   |
| PM-R2-A1 | 2 | A | 1 | 4 | 16 | 2 | haze, no settle | 1.5 | 7.22 | 83 | 7.5 | R2-A |   |
| PM-R2-A2 | 2 | A | 2 | 6 | 14 | 1.8 | pin floc | 1.4 | 7.07 | 76 | 11 | R2-A |   |
| PM-R2-A3 | 2 | A | 3 | 8 | 13 | 1.6 | pin floc | 1.3 | 6.96 | 73 | 14.5 | R2-A |   |
| PM-R2-A4 | 2 | A | 4 | 10 | 11 | 1.4 | fine | 1.1 | 6.9 | 68 | 18.5 | R2-A | R2-F jar 4 is the re-run (4R). The spoiled jar was dumped and never sent to the lab. |
| PM-R2-A5 | 2 | A | 5 | 12 | 10 | 1.2 | fine | 1 | 6.79 | 62 | 22 | R2-A |   |
| PM-R2-A6 | 2 | A | 6 | 14 | 8 | 1.2 | fine, light | 0.9 | 6.69 | 57 | 26 | R2-A |   |
| PM-R2-F1 | 2 | F | 1 | 3 | 16 | 1.7 | pin floc | 1.5 | 7.12 | 77 | 10 | R2-F |   |
| PM-R2-F2 | 2 | F | 2 | 4 | 14 | 1.4 | fine | 1.1 | 6.99 | 74 | 13.5 | R2-F |   |
| PM-R2-F3 | 2 | F | 3 | 5 | 13 | 1.1 | fine | 0.82 | 6.9 | 68 | 17 | R2-F |   |
| PM-R2-F4R | 2 | F | 4R | 6 | 11 | 0.93 | fine-med | 0.76 | 6.84 | 64 | 20.5 | R2-F |   |
| PM-R2-F5 | 2 | F | 5 | 7 | 10 | 0.81 | med | 0.65 | 6.73 | 61 | 24 | R2-F |   |
| PM-R2-F6 | 2 | F | 6 | 8 | 8 | 0.77 | med, lt. orange tint | 0.61 | 6.68 | 55 | 27 | R2-F |   |
| PM-R2-P1 | 2 | P | 1 | 5 | 9 | 0.98 | fine-med | 0.77 | 7.51 | 89 | 1.5 | R2-P |   |
| PM-R2-P2 | 2 | P | 2 | 8 | 8 | 0.71 | med | 0.55 | 7.43 | 87 | 2.5 | R2-P |   |
| PM-R2-P3 | 2 | P | 3 | 11 | 7 | 0.55 | med | 0.47 | 7.4 | 87 | 3.5 | R2-P |   |
| PM-R2-P4 | 2 | P | 4 | 14 | 6 | 0.46 | med-large | 0.35 | 7.32 | 86 | 4.5 | R2-P |   |
| PM-R2-P5 | 2 | P | 5 | 17 | 5 | 0.43 | large | 0.32 | 7.31 | 83 | 5.5 | R2-P |   |
| PM-R2-P6 | 2 | P | 6 | 20 | 4 | 0.45 | large, fluffy | 0.36 | 7.24 | 83 | 6.5 | R2-P |   |

**Sheet: Lab**

| Lilac Environmental results, as received |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every row of Lilac\_Env\_Labs\_L2510-0447\_L2602-0291.csv, unedited. Duplicates and blanks are kept for QC and not used in the jar calculations. |   |   |   |   |   |   |   |   |   |   |   |   |
| report\_no | sample\_id | lab\_id | collected | received | analyzed | method | analyte | result | units | rl | qual | comment |
| L2510-0447 | PM-R1-RAW | L2510-0447-01 | 2025-10-14 | 2025-10-15 | 2025-10-20 | SM 5310 C | Total organic carbon | 5.62 | mg/L | 0.3 |   |   |
| L2510-0447 | PM-R1-RAW | L2510-0447-01 | 2025-10-14 | 2025-10-15 | 2025-10-20 | SM 5310 C | Dissolved organic carbon | 5.24 | mg/L | 0.3 |   |   |
| L2510-0447 | PM-R1-RAW | L2510-0447-01 | 2025-10-14 | 2025-10-15 | 2025-10-15 | SM 5910 B | UV absorbance at 254 nm | 0.148 | cm-1 | 0.005 |   |   |
| L2510-0447 | PM-R1-RAW | L2510-0447-01 | 2025-10-14 | 2025-10-15 | 2025-10-18 | EPA 300.0 | Chloride | 31 | mg/L | 1 |   |   |
| L2510-0447 | PM-R1-RAW | L2510-0447-01 | 2025-10-14 | 2025-10-15 | 2025-10-18 | EPA 300.0 | Sulfate | 19 | mg/L | 1 |   |   |
| L2510-0447 | PM-R1-RAW | L2510-0447-01 | 2025-10-14 | 2025-10-15 | 2025-10-21 | SM 2340 B | Hardness, total as CaCO3 | 118 | mg/L | 5 |   |   |
| L2510-0447 | PM-R1-RAW | L2510-0447-01 | 2025-10-14 | 2025-10-15 | 2025-10-21 | EPA 200.7 | Iron, total | 214 | ug/L | 20 |   |   |
| L2510-0447 | PM-R1-RAW | L2510-0447-01 | 2025-10-14 | 2025-10-15 | 2025-10-21 | EPA 200.8 | Manganese, total | 61.2 | ug/L | 1 |   |   |
| L2510-0447 | PM-R1-A1 | L2510-0447-02 | 2025-10-14 | 2025-10-15 | 2025-10-20 | SM 5310 C | Total organic carbon | 4.72 | mg/L | 0.3 |   |   |
| L2510-0447 | PM-R1-A1 | L2510-0447-02 | 2025-10-14 | 2025-10-15 | 2025-10-15 | SM 5910 B | UV absorbance at 254 nm | 0.107 | cm-1 | 0.005 |   |   |
| L2510-0447 | PM-R1-A1 | L2510-0447-02 | 2025-10-14 | 2025-10-15 | 2025-10-21 | EPA 200.8 | Aluminum, dissolved | 62 | ug/L | 10 |   |   |
| L2510-0447 | PM-R1-A2 | L2510-0447-03 | 2025-10-14 | 2025-10-15 | 2025-10-20 | SM 5310 C | Total organic carbon | 4.28 | mg/L | 0.3 |   |   |
| L2510-0447 | PM-R1-A2 | L2510-0447-03 | 2025-10-14 | 2025-10-15 | 2025-10-15 | SM 5910 B | UV absorbance at 254 nm | 0.089 | cm-1 | 0.005 |   |   |
| L2510-0447 | PM-R1-A2 | L2510-0447-03 | 2025-10-14 | 2025-10-15 | 2025-10-21 | EPA 200.8 | Aluminum, dissolved | 51 | ug/L | 10 |   |   |
| L2510-0447 | PM-R1-A3 | L2510-0447-04 | 2025-10-14 | 2025-10-15 | 2025-10-20 | SM 5310 C | Total organic carbon | 3.86 | mg/L | 0.3 |   |   |
| L2510-0447 | PM-R1-A3 | L2510-0447-04 | 2025-10-14 | 2025-10-15 | 2025-10-15 | SM 5910 B | UV absorbance at 254 nm | 0.074 | cm-1 | 0.005 |   |   |
| L2510-0447 | PM-R1-A3 | L2510-0447-04 | 2025-10-14 | 2025-10-15 | 2025-10-21 | EPA 200.8 | Aluminum, dissolved | 44 | ug/L | 10 |   |   |
| L2510-0447 | PM-R1-A4 | L2510-0447-05 | 2025-10-14 | 2025-10-15 | 2025-10-20 | SM 5310 C | Total organic carbon | 3.51 | mg/L | 0.3 |   |   |
| L2510-0447 | PM-R1-A4 | L2510-0447-05 | 2025-10-14 | 2025-10-15 | 2025-10-15 | SM 5910 B | UV absorbance at 254 nm | 0.062 | cm-1 | 0.005 |   |   |
| L2510-0447 | PM-R1-A4 | L2510-0447-05 | 2025-10-14 | 2025-10-15 | 2025-10-21 | EPA 200.8 | Aluminum, dissolved | 38 | ug/L | 10 |   |   |
| L2510-0447 | PM-R1-A5 | L2510-0447-06 | 2025-10-14 | 2025-10-15 | 2025-10-20 | SM 5310 C | Total organic carbon | 3.27 | mg/L | 0.3 |   |   |
| L2510-0447 | PM-R1-A5 | L2510-0447-06 | 2025-10-14 | 2025-10-15 | 2025-10-15 | SM 5910 B | UV absorbance at 254 nm | 0.055 | cm-1 | 0.005 |   |   |
| L2510-0447 | PM-R1-A5 | L2510-0447-06 | 2025-10-14 | 2025-10-15 | 2025-10-21 | EPA 200.8 | Aluminum, dissolved | 41 | ug/L | 10 |   |   |
| L2510-0447 | PM-R1-A6 | L2510-0447-07 | 2025-10-14 | 2025-10-15 | 2025-10-20 | SM 5310 C | Total organic carbon | 3.12 | mg/L | 0.3 |   |   |
| L2510-0447 | PM-R1-A6 | L2510-0447-07 | 2025-10-14 | 2025-10-15 | 2025-10-15 | SM 5910 B | UV absorbance at 254 nm | 0.051 | cm-1 | 0.005 |   |   |
| L2510-0447 | PM-R1-A6 | L2510-0447-07 | 2025-10-14 | 2025-10-15 | 2025-10-21 | EPA 200.8 | Aluminum, dissolved | 46 | ug/L | 10 |   |   |
| L2510-0447 | PM-R1-F1 | L2510-0447-08 | 2025-10-14 | 2025-10-15 | 2025-10-20 | SM 5310 C | Total organic carbon | 4.22 | mg/L | 0.3 |   |   |
| L2510-0447 | PM-R1-F1 | L2510-0447-08 | 2025-10-14 | 2025-10-15 | 2025-10-15 | SM 5910 B | UV absorbance at 254 nm | 0.091 | cm-1 | 0.005 |   |   |
| L2510-0447 | PM-R1-F1 | L2510-0447-08 | 2025-10-14 | 2025-10-15 | 2025-10-21 | EPA 200.7 | Iron, dissolved | 118 | ug/L | 20 |   |   |
| L2510-0447 | PM-R1-F2 | L2510-0447-09 | 2025-10-14 | 2025-10-15 | 2025-10-20 | SM 5310 C | Total organic carbon | 3.79 | mg/L | 0.3 |   |   |
| L2510-0447 | PM-R1-F2 | L2510-0447-09 | 2025-10-14 | 2025-10-15 | 2025-10-15 | SM 5910 B | UV absorbance at 254 nm | 0.075 | cm-1 | 0.005 |   |   |
| L2510-0447 | PM-R1-F2 | L2510-0447-09 | 2025-10-14 | 2025-10-15 | 2025-10-21 | EPA 200.7 | Iron, dissolved | 92 | ug/L | 20 |   |   |
| L2510-0447 | PM-R1-F3 | L2510-0447-10 | 2025-10-14 | 2025-10-15 | 2025-10-20 | SM 5310 C | Total organic carbon | 3.44 | mg/L | 0.3 |   |   |
| L2510-0447 | PM-R1-F3 | L2510-0447-10 | 2025-10-14 | 2025-10-15 | 2025-10-15 | SM 5910 B | UV absorbance at 254 nm | 0.063 | cm-1 | 0.005 |   |   |
| L2510-0447 | PM-R1-F3 | L2510-0447-10 | 2025-10-14 | 2025-10-15 | 2025-10-21 | EPA 200.7 | Iron, dissolved | 71 | ug/L | 20 |   |   |
| L2510-0447 | PM-R1-F4 | L2510-0447-11 | 2025-10-14 | 2025-10-15 | 2025-10-20 | SM 5310 C | Total organic carbon | 3.14 | mg/L | 0.3 |   |   |
| L2510-0447 | PM-R1-F4 | L2510-0447-11 | 2025-10-14 | 2025-10-15 | 2025-10-15 | SM 5910 B | UV absorbance at 254 nm | 0.054 | cm-1 | 0.005 |   |   |
| L2510-0447 | PM-R1-F4 | L2510-0447-11 | 2025-10-14 | 2025-10-15 | 2025-10-21 | EPA 200.7 | Iron, dissolved | 58 | ug/L | 20 |   |   |
| L2510-0447 | PM-R1-F5 | L2510-0447-12 | 2025-10-14 | 2025-10-15 | 2025-10-20 | SM 5310 C | Total organic carbon | 2.98 | mg/L | 0.3 |   |   |
| L2510-0447 | PM-R1-F5 | L2510-0447-12 | 2025-10-14 | 2025-10-15 | 2025-10-15 | SM 5910 B | UV absorbance at 254 nm | 0.049 | cm-1 | 0.005 |   |   |
| L2510-0447 | PM-R1-F5 | L2510-0447-12 | 2025-10-14 | 2025-10-15 | 2025-10-21 | EPA 200.7 | Iron, dissolved | 49 | ug/L | 20 |   |   |
| L2510-0447 | PM-R1-F6 | L2510-0447-13 | 2025-10-14 | 2025-10-15 | 2025-10-20 | SM 5310 C | Total organic carbon | 2.88 | mg/L | 0.3 |   |   |
| L2510-0447 | PM-R1-F6 | L2510-0447-13 | 2025-10-14 | 2025-10-15 | 2025-10-15 | SM 5910 B | UV absorbance at 254 nm | 0.047 | cm-1 | 0.005 |   |   |
| L2510-0447 | PM-R1-F6 | L2510-0447-13 | 2025-10-14 | 2025-10-15 | 2025-10-21 | EPA 200.7 | Iron, dissolved | 55 | ug/L | 20 |   |   |
| L2510-0447 | PM-R1-P1 | L2510-0447-14 | 2025-10-15 | 2025-10-16 | 2025-10-21 | SM 5310 C | Total organic carbon | 4.71 | mg/L | 0.3 |   |   |
| L2510-0447 | PM-R1-P1 | L2510-0447-14 | 2025-10-15 | 2025-10-16 | 2025-10-16 | SM 5910 B | UV absorbance at 254 nm | 0.104 | cm-1 | 0.005 |   |   |
| L2510-0447 | PM-R1-P1 | L2510-0447-14 | 2025-10-15 | 2025-10-16 | 2025-10-22 | EPA 200.8 | Aluminum, dissolved | 58 | ug/L | 10 |   |   |
| L2510-0447 | PM-R1-P2 | L2510-0447-15 | 2025-10-15 | 2025-10-16 | 2025-10-21 | SM 5310 C | Total organic carbon | 4.3 | mg/L | 0.3 |   |   |
| L2510-0447 | PM-R1-P2 | L2510-0447-15 | 2025-10-15 | 2025-10-16 | 2025-10-16 | SM 5910 B | UV absorbance at 254 nm | 0.088 | cm-1 | 0.005 |   |   |
| L2510-0447 | PM-R1-P2 | L2510-0447-15 | 2025-10-15 | 2025-10-16 | 2025-10-22 | EPA 200.8 | Aluminum, dissolved | 47 | ug/L | 10 |   |   |
| L2510-0447 | PM-R1-P3 | L2510-0447-16 | 2025-10-15 | 2025-10-16 | 2025-10-21 | SM 5310 C | Total organic carbon | 3.97 | mg/L | 0.3 |   |   |
| L2510-0447 | PM-R1-P3 | L2510-0447-16 | 2025-10-15 | 2025-10-16 | 2025-10-16 | SM 5910 B | UV absorbance at 254 nm | 0.076 | cm-1 | 0.005 |   |   |
| L2510-0447 | PM-R1-P3 | L2510-0447-16 | 2025-10-15 | 2025-10-16 | 2025-10-22 | EPA 200.8 | Aluminum, dissolved | 39 | ug/L | 10 |   |   |
| L2510-0447 | PM-R1-P4 | L2510-0447-17 | 2025-10-15 | 2025-10-16 | 2025-10-21 | SM 5310 C | Total organic carbon | 3.73 | mg/L | 0.3 |   |   |
| L2510-0447 | PM-R1-P4 | L2510-0447-17 | 2025-10-15 | 2025-10-16 | 2025-10-16 | SM 5910 B | UV absorbance at 254 nm | 0.068 | cm-1 | 0.005 |   |   |
| L2510-0447 | PM-R1-P4 | L2510-0447-17 | 2025-10-15 | 2025-10-16 | 2025-10-22 | EPA 200.8 | Aluminum, dissolved | 33 | ug/L | 10 |   |   |
| L2510-0447 | PM-R1-P5 | L2510-0447-18 | 2025-10-15 | 2025-10-16 | 2025-10-21 | SM 5310 C | Total organic carbon | 3.55 | mg/L | 0.3 |   |   |

… (85 more rows in the original file)

**Sheet: Raw**

| Raw water by round and required TOC removal |   |   |   |
|---|---|---|---|
| Lab values from the RAW sample of each round; field values from the bench sheets. |   |   |   |
| Parameter | Round 1, warm | Round 2, cold | Note |
| Raw sample ID | PM-R1-RAW | PM-R2-RAW |   |
| TOC, mg/L | 5.62 | 4.46 |   |
| DOC, mg/L | 5.24 | 4.21 |   |
| UV254, 1/cm | 0.148 | 0.104 |   |
| Chloride, mg/L | 31 | 38 |   |
| Sulfate, mg/L | 19 | 20 |   |
| Manganese, total, ug/L | 61.2 | 18.4 | Secondary standard is 50 ug/L. Not measured in any settled or filtered jar. |
| Iron, total, ug/L | 214 | 96 |   |
| Alkalinity, mg/L CaCO3 | 84 | 92 |   |
| Turbidity, NTU | 4.8 | 2.1 |   |
| Required TOC removal, % | 35 | 35 | Step 1 table on Inputs, picked by raw TOC and alkalinity |
| TOC a jar must reach, mg/L | 3.358 | 2.6648 | raw TOC x (1 - 1.15 x required removal) |
| SUVA, L/mg-m | 2.8244 | 2.4703 | 100 x UV254 / DOC; information |

**Sheet: Jars**

| Jar reduction: all 36 jars |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per jar. Every value is a formula back to Bench, Lab, Raw or Inputs. Pass/fail follows plan section 4. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lab sample ID | Round | Series | Coagulant | Jar | Stock added, mL | Dose, mg/L | Metal, mg/L | Metal, mmol/L | Raw TOC, mg/L | Jar TOC, mg/L | UV254, 1/cm | TOC removed, % | Required, % | TOC removal ratio | Turbidity 7 min, NTU |
| PM-R1-A1 | 1 | A | Alum | 1 | 4 | 20 | 1.8159 | 0.0673 | 5.62 | 4.72 | 0.107 | 16.0142 | 35 | 0.4575 | 2.6 |
| PM-R1-A2 | 1 | A | Alum | 2 | 6 | 30 | 2.7238 | 0.1009 | 5.62 | 4.28 | 0.089 | 23.8434 | 35 | 0.6812 | 1.7 |
| PM-R1-A3 | 1 | A | Alum | 3 | 8 | 40 | 3.6317 | 0.1346 | 5.62 | 3.86 | 0.074 | 31.3167 | 35 | 0.8948 | 1.1 |
| PM-R1-A4 | 1 | A | Alum | 4 | 10 | 50 | 4.5397 | 0.1682 | 5.62 | 3.51 | 0.062 | 37.5445 | 35 | 1.0727 | 0.82 |
| PM-R1-A5 | 1 | A | Alum | 5 | 12 | 60 | 5.4476 | 0.2019 | 5.62 | 3.27 | 0.055 | 41.8149 | 35 | 1.1947 | 0.71 |
| PM-R1-A6 | 1 | A | Alum | 6 | 14 | 70 | 6.3555 | 0.2355 | 5.62 | 3.12 | 0.051 | 44.484 | 35 | 1.271 | 0.78 |
| PM-R1-F1 | 1 | F | Ferric chloride | 1 | 3 | 15 | 5.1645 | 0.0925 | 5.62 | 4.22 | 0.091 | 24.911 | 35 | 0.7117 | 1.9 |
| PM-R1-F2 | 1 | F | Ferric chloride | 2 | 4 | 20 | 6.8859 | 0.1233 | 5.62 | 3.79 | 0.075 | 32.5623 | 35 | 0.9304 | 1.2 |
| PM-R1-F3 | 1 | F | Ferric chloride | 3 | 5 | 25 | 8.6074 | 0.1541 | 5.62 | 3.44 | 0.063 | 38.79 | 35 | 1.1083 | 0.84 |
| PM-R1-F4 | 1 | F | Ferric chloride | 4 | 6 | 30 | 10.3289 | 0.185 | 5.62 | 3.14 | 0.054 | 44.1281 | 35 | 1.2608 | 0.66 |
| PM-R1-F5 | 1 | F | Ferric chloride | 5 | 7 | 35 | 12.0504 | 0.2158 | 5.62 | 2.98 | 0.049 | 46.9751 | 35 | 1.3421 | 0.61 |
| PM-R1-F6 | 1 | F | Ferric chloride | 6 | 8 | 40 | 13.7719 | 0.2466 | 5.62 | 2.88 | 0.047 | 48.7544 | 35 | 1.393 | 0.72 |
| PM-R1-P1 | 1 | P | PACl | 1 | 5 | 25 | 1.3628 | 0.0505 | 5.62 | 4.71 | 0.104 | 16.1922 | 35 | 0.4626 | 1.2 |
| PM-R1-P2 | 1 | P | PACl | 2 | 8 | 40 | 2.1806 | 0.0808 | 5.62 | 4.3 | 0.088 | 23.4875 | 35 | 0.6711 | 0.74 |
| PM-R1-P3 | 1 | P | PACl | 3 | 11 | 55 | 2.9983 | 0.1111 | 5.62 | 3.97 | 0.076 | 29.3594 | 35 | 0.8388 | 0.52 |
| PM-R1-P4 | 1 | P | PACl | 4 | 14 | 70 | 3.816 | 0.1414 | 5.62 | 3.73 | 0.068 | 33.6299 | 35 | 0.9609 | 0.44 |
| PM-R1-P5 | 1 | P | PACl | 5 | 17 | 85 | 4.6337 | 0.1717 | 5.62 | 3.55 | 0.062 | 36.8327 | 35 | 1.0524 | 0.41 |
| PM-R1-P6 | 1 | P | PACl | 6 | 20 | 100 | 5.4514 | 0.202 | 5.62 | 3.42 | 0.058 | 39.1459 | 35 | 1.1185 | 0.47 |
| PM-R2-A1 | 2 | A | Alum | 1 | 4 | 20 | 1.8159 | 0.0673 | 4.46 | 3.8 | 0.081 | 14.7982 | 35 | 0.4228 | 2 |
| PM-R2-A2 | 2 | A | Alum | 2 | 6 | 30 | 2.7238 | 0.1009 | 4.46 | 3.47 | 0.071 | 22.1973 | 35 | 0.6342 | 1.8 |
| PM-R2-A3 | 2 | A | Alum | 3 | 8 | 40 | 3.6317 | 0.1346 | 4.46 | 3.16 | 0.062 | 29.148 | 35 | 0.8328 | 1.6 |
| PM-R2-A4 | 2 | A | Alum | 4 | 10 | 50 | 4.5397 | 0.1682 | 4.46 | 2.94 | 0.055 | 34.0807 | 35 | 0.9737 | 1.4 |
| PM-R2-A5 | 2 | A | Alum | 5 | 12 | 60 | 5.4476 | 0.2019 | 4.46 | 2.8 | 0.051 | 37.2197 | 35 | 1.0634 | 1.2 |
| PM-R2-A6 | 2 | A | Alum | 6 | 14 | 70 | 6.3555 | 0.2355 | 4.46 | 2.72 | 0.048 | 39.0135 | 35 | 1.1147 | 1.2 |
| PM-R2-F1 | 2 | F | Ferric chloride | 1 | 3 | 15 | 5.1645 | 0.0925 | 4.46 | 3.5 | 0.072 | 21.5247 | 35 | 0.615 | 1.7 |
| PM-R2-F2 | 2 | F | Ferric chloride | 2 | 4 | 20 | 6.8859 | 0.1233 | 4.46 | 3.18 | 0.062 | 28.6996 | 35 | 0.82 | 1.4 |
| PM-R2-F3 | 2 | F | Ferric chloride | 3 | 5 | 25 | 8.6074 | 0.1541 | 4.46 | 2.87 | 0.053 | 35.6502 | 35 | 1.0186 | 1.1 |
| PM-R2-F4R | 2 | F | Ferric chloride | 4R | 6 | 30 | 10.3289 | 0.185 | 4.46 | 2.71 | 0.048 | 39.2377 | 35 | 1.1211 | 0.93 |
| PM-R2-F5 | 2 | F | Ferric chloride | 5 | 7 | 35 | 12.0504 | 0.2158 | 4.46 | 2.59 | 0.044 | 41.9283 | 35 | 1.198 | 0.81 |
| PM-R2-F6 | 2 | F | Ferric chloride | 6 | 8 | 40 | 13.7719 | 0.2466 | 4.46 | 2.5 | 0.042 | 43.9462 | 35 | 1.2556 | 0.77 |
| PM-R2-P1 | 2 | P | PACl | 1 | 5 | 25 | 1.3628 | 0.0505 | 4.46 | 3.86 | 0.082 | 13.4529 | 35 | 0.3844 | 0.98 |
| PM-R2-P2 | 2 | P | PACl | 2 | 8 | 40 | 2.1806 | 0.0808 | 4.46 | 3.54 | 0.072 | 20.6278 | 35 | 0.5894 | 0.71 |
| PM-R2-P3 | 2 | P | PACl | 3 | 11 | 55 | 2.9983 | 0.1111 | 4.46 | 3.3 | 0.065 | 26.009 | 35 | 0.7431 | 0.55 |
| PM-R2-P4 | 2 | P | PACl | 4 | 14 | 70 | 3.816 | 0.1414 | 4.46 | 3.12 | 0.059 | 30.0448 | 35 | 0.8584 | 0.46 |
| PM-R2-P5 | 2 | P | PACl | 5 | 17 | 85 | 4.6337 | 0.1717 | 4.46 | 2.98 | 0.055 | 33.1839 | 35 | 0.9481 | 0.43 |
| PM-R2-P6 | 2 | P | PACl | 6 | 20 | 100 | 5.4514 | 0.202 | 4.46 | 2.88 | 0.052 | 35.426 | 35 | 1.0122 | 0.45 |
| Turbidity, TOC ratio and the other tests use unrounded values. No jar changes result if ratios are rounded to two decimals. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| PODR columns: the step from the previous jar is converted to mg/L of alum with the same moles of metal. First jar of each series has no previous step. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Screen**

| Screening result and selection |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Dose for each round = lowest tested dose that meets all five criteria. One coagulant has to pass both rounds. |   |   |   |   |   |   |   |   |   |   |
| By series and round |   |   |   |   |   |   |   |   |   |   |
| Coagulant | Series | Round | Jars passing | Lowest passing dose, mg/L | Same, mmol/L metal | Chemical cost at that dose, \$/MG | PODR, mg/L | Best TOC ratio in series | Lowest 7-min turbidity, NTU | Highest tested dose fails on |
| Alum | A | 1 | 2 | 60 | 0.2019 | 234.57 | 50 | 1.271 | 0.71 | passes |
| Alum | A | 2 | 0 | none | none | none | 40 | 1.1147 | 1.2 | TOC, turbidity, metal |
| Ferric chloride | F | 1 | 3 | 30 | 0.185 | 195.297 | 30 | 1.393 | 0.61 | passes |
| Ferric chloride | F | 2 | 2 | 35 | 0.2158 | 233.469 | 25 | 1.2556 | 0.77 | passes |
| PACl | P | 1 | 0 | none | none | none | 55 | 1.1185 | 0.41 | TOC |
| PACl | P | 2 | 0 | none | none | none | 40 | 1.0122 | 0.43 | TOC |
| Selection |   |   |   |   |   |   |   |   |   |   |
| Coagulant | Series | Passes both rounds? | Round 1 dose | Round 2 dose | Average of the two rounds, \$/MG | Selected |   |   |   |   |
| Alum | A | no | 60 | none |   |   |   |   |   |   |
| Ferric chloride | F | yes | 30 | 35 | 214.382 | SELECTED |   |   |   |   |
| PACl | P | no | none | none |   |   |   |   |   |   |
| Selected series | F |   |   |   |   |   |   |   |   |   |
| Name | Ferric chloride |   |   |   |   |   |   |   |   |   |
| Warm dose, mg/L | 30 |   |   |   |   |   |   |   |   |   |
| Cold dose, mg/L | 35 |   |   |   |   |   |   |   |   |   |
| Warm NaOH, mg/L | 19.5 |   |   |   |   |   |   |   |   |   |
| Cold NaOH, mg/L | 24 |   |   |   |   |   |   |   |   |   |
| Selected jars against the criteria |   |   |   |   |   |   |   |   |   |   |
| Round | Dose, mg/L | TOC ratio | Turbidity 7 min | Settled pH | Settled alk | Dissolved metal | Jar TOC, mg/L | TOC needed, mg/L | Margin, mg/L TOC |   |
| 1 | 30 | 1.2608 | 0.66 | 6.7 | 56 | 0.058 | 3.14 | 3.358 | 0.218 |   |
| 2 | 35 | 1.198 | 0.81 | 6.73 | 61 | 0.082 | 2.59 | 2.6648 | 0.0748 |   |
| Same metal, three coagulants (0.20 to 0.22 mmol/L, near the top of every series) |   |   |   |   |   |   |   |   |   |   |
| Coagulant | Round | Dose, mg/L | Metal, mmol/L | TOC removed, % | Settled pH | Chemical, \$/MG |   |   |   |   |
| Alum | 1 | 60 | 0.2019 | 41.8149 | 6.64 | 234.57 |   |   |   |   |
| Ferric chloride | 1 | 35 | 0.2158 | 46.9751 | 6.62 | 226.721 |   |   |   |   |
| PACl | 1 | 100 | 0.202 | 39.1459 | 7.19 | 408.379 |   |   |   |   |
| Alum | 2 | 60 | 0.2019 | 37.2197 | 6.79 | 239.067 |   |   |   |   |
| Ferric chloride | 2 | 35 | 0.2158 | 41.9283 | 6.73 | 233.469 |   |   |   |   |
| PACl | 2 | 100 | 0.202 | 35.426 | 7.24 | 412.877 |   |   |   |   |
| Price of the metal itself |   |   |   |   |   |   |   |   |   |   |
| Coagulant | Series | \$ per lb-mol of metal | Against ferric chloride |   |   |   |   |   |   |   |
| Alum | A | 83.2104 | 1.193 |   |   |   |   |   |   |   |
| Ferric chloride | F | 69.746 | 1 |   |   |   |   |   |   |   |
| PACl | P | 227.68 | 3.2644 |   |   |   |   |   |   |   |

**Sheet: Charts**

| Dose-response charts |   |   |   |   |
|---|---|---|---|---|
| Live from tab Jars. Top rows: by metal dose, all three on one scale. Lower rows: by product dose. |   |   |   |   |
|   | Limit lines |   |   |   |
|   | 0 | 0 | 1.15 | 1 |
|   | 0.3 | 120 | 1.15 | 1 |

(8 charts on this sheet)

**Sheet: Cost**

| Annual chemical cost: selected coagulant against 2025 alum |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Coagulant plus caustic at Quote Q26-0388 prices, 2025 monthly flows. Bench Round 1 dose May to November, Round 2 dose December to April. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Bench round | Volume, MG | 2025 alum, mg/L | 2025 caustic, mg/L | 2025 alum, \$ | 2025 caustic, \$ | 2025 total, \$ | New dose, mg/L | New caustic, mg/L | New coagulant, \$ | New caustic, \$ | New total, \$ | Solids 2025, lb dry | Solids new, lb dry |
| Jan | 2 | 30.38 | 44 | 16.5 | 3121.51 | 2254.7 | 5376.21 | 35 | 24 | 3813.21 | 3279.57 | 7092.77 | 5871.85 | 9766.41 |
| Feb | 2 | 28 | 44 | 16 | 2876.97 | 2015.09 | 4892.06 | 35 | 24 | 3514.48 | 3022.64 | 6537.12 | 5271.73 | 8861.19 |
| Mar | 2 | 30.69 | 44 | 16.5 | 3153.36 | 2277.71 | 5431.07 | 35 | 24 | 3852.12 | 3313.03 | 7165.15 | 6392.48 | 10326.8 |
| Apr | 2 | 30.9 | 45 | 17 | 3247.1 | 2362.79 | 5609.88 | 35 | 24 | 3878.48 | 3335.7 | 7214.18 | 7130.71 | 10977.3 |
| May | 1 | 35.34 | 45 | 17 | 3713.67 | 2702.29 | 6415.96 | 30 | 19.5 | 3802.09 | 3099.69 | 6901.78 | 7580.59 | 10508.5 |
| Jun | 1 | 39.6 | 45 | 17 | 4161.33 | 3028.04 | 7189.36 | 30 | 19.5 | 4260.41 | 3473.34 | 7733.74 | 8048.52 | 11329.3 |
| Jul | 1 | 45.26 | 46 | 16.5 | 4861.79 | 3359.04 | 8220.84 | 30 | 19.5 | 4869.34 | 3969.78 | 8839.12 | 9196.96 | 12778.8 |
| Aug | 1 | 43.71 | 47 | 17 | 4797.36 | 3342.31 | 8139.68 | 30 | 19.5 | 4702.58 | 3833.83 | 8536.41 | 9317.58 | 12614.5 |
| Sep | 1 | 36.6 | 48 | 17.5 | 4102.48 | 2880.95 | 6983.43 | 30 | 19.5 | 3937.65 | 3210.21 | 7147.85 | 8532.98 | 11157.8 |
| Oct | 1 | 33.79 | 47 | 17.5 | 3708.6 | 2659.77 | 6368.37 | 30 | 19.5 | 3635.33 | 2963.74 | 6599.07 | 7963.84 | 10512.5 |
| Nov | 1 | 30.3 | 46 | 17 | 3254.8 | 2316.91 | 5571.71 | 30 | 19.5 | 3259.86 | 2657.63 | 5917.49 | 6574 | 8971.89 |
| Dec | 2 | 30.69 | 45 | 16.5 | 3225.03 | 2277.71 | 5502.74 | 35 | 24 | 3852.12 | 3313.03 | 7165.15 | 6199.21 | 10019.6 |
| Total |   | 415.26 |   |   | 44224 | 31477.3 | 75701.3 |   |   | 47377.6 | 39472.2 | 86849.8 | 88080.5 | 127825 |
| Result |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | 2025 alum | Selected | Change | Change, % |   |   |   |   |   |   |   |   |
| Coagulant, \$/yr |   |   | 44224 | 47377.6 | 3153.65 | 0.0713 |   |   |   |   |   |   |   |   |
| Caustic, \$/yr |   |   | 31477.3 | 39472.2 | 7994.86 | 0.254 |   |   |   |   |   |   |   |   |
| Total, \$/yr |   |   | 75701.3 | 86849.8 | 11148.5 | 0.1473 |   |   |   |   |   |   |   |   |
| Total, \$/MG |   |   | 182.299 | 209.146 | 26.8471 | 0.1473 |   |   |   |   |   |   |   |   |
| Dry solids, tons/yr |   |   | 44.0402 | 63.9123 | 19.8721 | 0.4512 |   |   |   |   |   |   |   |   |
| Coagulant solution, gal/yr |   |   | 29248.7 | 23442.7 | -5806 | -0.1985 |   |   |   |   |   |   |   |   |
| By season |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Season |   |   | 2025 alum, \$/MG | Selected, \$/MG | Change, \$/MG |   |   |   |   |   |   |   |   |   |
| May to November |   |   | 184.767 | 195.297 | 10.5295 |   |   |   |   |   |   |   |   |   |
| December to April |   |   | 177.963 | 233.469 | 55.5051 |   |   |   |   |   |   |   |   |   |
| Not included: solids handling, quill and strainer replacement, tote deposits, lab work for the trial, tank cleaning. No prices for these were supplied. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2025 cost is what the 2025 doses would cost at the quoted prices, not what the Village was invoiced. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: PlantFit**

| Plant fit: pumps, storage, materials |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Feed rates and storage for the selected coagulant (plan section 6), then caustic, then what the losing options would have needed. |   |   |   |   |   |   |   |   |   |
| Selected coagulant |   |   |   |   |   |   |   |   |   |
| Case | Flow, MGD | Dose, mg/L | Active, lb/d | Solution, gal/d | Solution, gph | % of one pump | One pump carries it? | Days in full tank | 30 days stored? |
| Warm dose, average flow for the year | 1.1377 | 30 | 284.652 | 60.5643 | 2.5235 | 0.4206 | yes | 41.2784 | yes |
| Warm dose, May to November average | 1.2364 | 30 | 309.359 | 65.8212 | 2.7425 | 0.4571 | yes | 37.9817 | yes |
| Warm dose, busiest month average | 1.46 | 30 | 365.292 | 77.7217 | 3.2384 | 0.5397 | yes | 32.166 | yes |
| Warm dose, maximum day | 1.84 | 30 | 460.368 | 97.9506 | 4.0813 | 0.6802 | yes | n/a | n/a |
| Cold dose, average flow for the year | 1.1377 | 35 | 332.094 | 70.6583 | 2.9441 | 0.4907 | yes | 35.3815 | yes |
| Cold dose, December to April average | 0.9977 | 35 | 291.243 | 61.9665 | 2.5819 | 0.4303 | yes | 40.3444 | yes |
| Cold dose, maximum cold-season day | 1.26 | 35 | 367.794 | 78.254 | 3.2606 | 0.5434 | yes | n/a | n/a |
| Stress: cold dose on the year's maximum day | 1.84 | 35 | 537.096 | 114.276 | 4.7615 | 0.7936 | yes | n/a | n/a |
| Stress: cold dose at plant rating | 2 | 35 | 583.8 | 124.213 | 5.1755 | 0.8626 | yes | n/a | n/a |
| Caustic with the selected coagulant |   |   |   |   |   |   |   |   |   |
| Case | Flow, MGD | Dose, mg/L | Active, lb/d | Solution, gal/d | Solution, gph | % of one pump | One pump carries it? | Days in full tank | 30 days stored? |
| 2025 practice, average flow for the year | 1.1377 | 16.8523 | 159.902 | 59.8884 | 2.4953 | 0.3119 | yes | 33.3955 | yes |
| Warm dose, May to November average | 1.2364 | 19.5 | 201.084 | 75.3122 | 3.138 | 0.3923 | yes | 26.5561 | NO |
| Warm dose, maximum day | 1.84 | 19.5 | 299.239 | 112.075 | 4.6698 | 0.5837 | yes | n/a | n/a |
| Cold dose, December to April average | 0.9977 | 24 | 199.709 | 74.7975 | 3.1166 | 0.3896 | yes | 26.7389 | NO |
| Cold dose, maximum cold-season day | 1.26 | 24 | 252.202 | 94.4575 | 3.9357 | 0.492 | yes | n/a | n/a |
| The 30-day target in the plan is for the coagulant. Caustic is shown because the selected coagulant uses more of it. |   |   |   |   |   |   |   |   |   |
| For comparison, on the maximum day |   |   |   |   |   |   |   |   |   |
| Case | Flow, MGD | Dose, mg/L | Active, lb/d | Solution, gal/d | Solution, gph | % of one pump | One pump carries it? | Days in full tank | 30 days stored? |
| 2025 alum, July dose | 1.84 | 46 | 705.898 | 130.722 | 5.4467 | 0.9078 | yes | n/a | n/a |
| Alum at its Round 1 passing dose | 1.84 | 60 | 920.736 | 170.507 | 7.1044 | 1.1841 | NO | n/a | n/a |
| PACl at the highest dose tested | 1.84 | 100 | 1534.56 | 153.303 | 6.3876 | 1.0646 | NO | n/a | n/a |
| Wetted materials against the supplier list for ferric chloride (Quote Q26-0388) |   |   |   |   |   |   |   |   |   |
| Part, as found | Material |   | On supplier list? | Action |   |   |   |   |   |
| Bulk tank and day tank | XLPE |   | yes | Confirm bulk tank design specific gravity is 1.41 or higher (alum is 1.335) |   |   |   |   |   |
| Piping, 1/2 in. Sch 80 | PVC |   | yes | Keep |   |   |   |   |   |
| Pipe seals | EPDM |   | yes | Keep |   |   |   |   |   |
| Injection quill | 316 SS |   | NO | Replace before any ferric is fed: titanium, Hastelloy C or PVC |   |   |   |   |   |
| Foot strainer | 316 SS |   | NO | Replace before any ferric is fed: PVC |   |   |   |   |   |
| Feed pump tube | Santoprene |   | not listed | Get written confirmation from the pump or tube maker |   |   |   |   |   |
| Trial supply from totes, 30 days |   |   |   |   |   |   |   |   |   |
| Season | Flow, MGD | Dose, mg/L | Gallons in 30 d | Totes | Days per tote | Coagulant, \$ | Tote deposits, \$ |   |   |
| Warm run (May to November average flow) | 1.2364 | 30 | 1974.63 | 8 | 4.178 | 4446.2 | 1480 |   |   |
| Cold run (December to April average flow) | 0.9977 | 35 | 1859 | 7 | 4.4379 | 3890.43 | 1295 |   |   |
| Basin loading the 7-minute jar reading stands for |   |   |   |   |   |   |   |   |   |
| Tap depth below water line, cm | 10 |   |   |   |   |   |   |   |   |
| Settling rate at 7 min, gpm/sq ft | 0.3506 |   |   |   |   |   |   |   |   |
| Plant flow with the same basin loading, MGD | 1.1511 |   |   |   |   |   |   |   |   |
| Basin loading on the 2025 maximum day, gpm/sq ft | 0.5604 |   |   |   |   |   |   |   |   |
| The 7-minute reading matches average flow. On the maximum day the basins are loaded harder than the jars were, so settled turbidity at high flow has to be proved in the trial. |   |   |   |   |   |   |   |   |   |

**Sheet: Solids\_CSMR**

| Dry solids and chloride-to-sulfate mass ratio |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Plan section 5. Current alum = the dose the plant was feeding when each round's raw water was collected (bench sheet notes). |   |   |   |   |   |   |   |
| Case | Round | Dose, mg/L | Chloride, mg/L | Sulfate, mg/L | CSMR | Metal, mg/L | Dry solids, mg/L |
| Raw water | 1 | 0 | 31 | 19 | 1.6316 |   |   |
| Current alum | 1 | 45 | 31 | 40.8186 | 0.7595 | 4.0857 | 27.22 |
| Selected coagulant | 1 | 30 | 50.6718 | 19 | 2.6669 | 10.3289 | 37.1539 |
| For information: PACl at highest tested dose | 1 | 100 | 37.4 | 19 | 1.9684 | 5.4514 | 33.9118 |
| Raw water | 2 | 0 | 38 | 20 | 1.9 |   |   |
| Current alum | 2 | 44 | 38 | 41.3337 | 0.9193 | 3.9949 | 22.7251 |
| Selected coagulant | 2 | 35 | 60.9505 | 20 | 3.0475 | 12.0504 | 38.0962 |
| For information: PACl at highest tested dose | 2 | 100 | 44.4 | 20 | 2.22 | 5.4514 | 29.8618 |
| Solids increase, selected over current, Round 1 | 0.3649 |   |   |   |   |   |   |
| Solids increase, selected over current, Round 2 | 0.6764 |   |   |   |   |   |   |
| Solids increase over the year (tab Cost) | 0.4512 |   |   |   |   |   |   |
| Lagoon cleaning interval now, years | 3 |   |   |   |   |   |   |
| Same solids volume reached in, years | 2.0672 |   |   |   |   |   |   |
| Interval now: lagoons were cleaned in 2021 and 2024. Assumes solids fill rate is what sets the cleaning date. |   |   |   |   |   |   |   |
| A CSMR above about 0.5 to 0.6 is the range usually linked to higher lead release from lead solder and galvanic lead-copper joints (industry literature, not the test plan). |   |   |   |   |   |   |   |
| Chlorine feed and other chemicals are not counted, per the plan convention. |   |   |   |   |   |   |   |

**Sheet: DBP\_SDS**

| Simulated distribution system DBPs, Round 1 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| 72 h, 20 C, pH 7.6. Jars 3 and 5 only. Jar doses between them are straight-line estimates. |   |   |   |   |   |   |   |
| SDS sample | Series | Jar | Dose, mg/L | Jar TOC, mg/L | TTHM, ug/L | HAA5, ug/L | TTHM per mg TOC |
| PM-R1-A3-SDS | A | 3 | 40 | 3.86 | 84.1 | 61.7 | 21.7876 |
| PM-R1-A5-SDS | A | 5 | 60 | 3.27 | 69.3 | 48.2 | 21.1927 |
| PM-R1-F3-SDS | F | 3 | 25 | 3.44 | 73.5 | 50.9 | 21.3663 |
| PM-R1-F5-SDS | F | 5 | 35 | 2.98 | 61.2 | 41.4 | 20.5369 |
| PM-R1-P3-SDS | P | 3 | 55 | 3.97 | 87.6 | 64 | 22.0655 |
| PM-R1-P5-SDS | P | 5 | 85 | 3.55 | 77.4 | 55.1 | 21.8028 |
| Estimates between tested jars |   |   |   |   |   |   |   |
| Case |   |   | Dose, mg/L |   | TTHM, ug/L | HAA5, ug/L |   |
| Alum at the dose fed that day |   |   | 45 |   | 80.4 | 58.325 |   |
| Ferric chloride at 30 mg/L |   |   | 30 |   | 67.35 | 46.15 |   |
| Change |   |   |   |   | -0.1623 | -0.2087 |   |
| The SDS test ranks coagulants. It does not predict the Tannery Rd number: summer water is warmer and older than the test. |   |   |   |   |   |   |   |

… (2 more sheets in the original file: Plant2025, QC)

## 25-118\_coagulant\_study\_memo.docx

[Open the file](output/25-118_coagulant_study_memo.docx) · Word document, 285 KB

**To:** Jason Moore, Water Superintendent, Village of Perrin Mills

**From:** Lorraine Payne and Minh Soto, Genesee Basin Water Services, Inc.

**Date:** March 13, 2026

**Subject:** Coagulant study results: take ferric chloride to a plant trial

#### The answer

We recommend a plant trial of **ferric chloride, starting at 30 mg/L in warm water and 35 mg/L in cold**. It was the only one of the three coagulants to pass all five of the study’s tests in both seasons. Alum passed in warm water only. PACl did not pass in either.

| **Question**                  | **Short answer**                                                                                                                                                          |
|-------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Dose**                      | 30 mg/L May through November, 35 mg/L December through April (as FeCl3)                                                                                                   |
| **Cost against 2025 alum**    | About \$86,850 a year against \$75,700, for coagulant plus caustic at quoted prices. That is **\$11,150 a year more (15%)**, or about \$4 a year per service line.        |
| **Pumps and tank**            | Both are big enough. One feed pump covers the maximum day at 68% of its capacity, and the bulk tank holds at least 35 days at average flow.                               |
| **Fix before feeding any**    | The 316 stainless injection quill and foot strainer. Ferric chloride attacks stainless.                                                                                   |
| **Settle before feeding any** | **Lead.** Ferric chloride more than triples the water’s chloride-to-sulfate ratio, and the Village has 37 lead service lines. Talk to the County Health Department first. |

The bench study supports a trial. It does not support a permanent change, which needs review by the Livingston County Department of Health and NYSDOH.

#### What we tested

Cheyenne Warren and Kwame Porter ran 36 jars: six doses of each coagulant on October water (14 C, TOC 5.62 mg/L) and again on February water (2.8 C, TOC 4.46 mg/L). A dose had to meet every limit in Table 1. The dose for each season is the lowest one tested that did. Because you have one bulk tank, the winner had to pass in both seasons.

The TOC removal ratio is the removal achieved divided by the 35% the rule required for both waters. Your 2025 running annual average was 1.04, with eight of twelve months below 1.0, so a target of 1.15 leaves some room.

The alum jars behaved like your plant. At the plant’s own dose they came within 2 percentage points of its TOC removal and 0.1 NTU of its settled turbidity, in both October and February. That is good reason to trust the other jars too.

Table 1. Ferric at the recommended doses, and the best the others could do (red misses the limit)

| **Test**                 | **Limit**        | **Ferric 30, warm** | **Ferric 35, cold** | **Alum 60, warm** | **Alum 70, cold** | **PACl 100, warm** | **PACl 100, cold** |
|--------------------------|------------------|---------------------|---------------------|-------------------|-------------------|--------------------|--------------------|
| TOC removal ratio        | 1.15 or more     | 1.26                | 1.20                | 1.19              | 1.11              | 1.12               | 1.01               |
| Settled turbidity, NTU   | 1.0 or less      | 0.66                | 0.81                | 0.71              | 1.2               | 0.47               | 0.45               |
| Settled pH               | 6.5 or more      | 6.70                | 6.73                | 6.64              | 6.69              | 7.19               | 7.24               |
| Settled alkalinity, mg/L | 40 or more       | 56                  | 61                  | 53                | 57                | 76                 | 83                 |
| Dissolved metal, mg/L    | Al 0.10, Fe 0.30 | 0.058               | 0.082               | 0.041             | 0.117             | 0.034              | 0.051              |
| Result                   |                  | **Pass**            | **Pass**            | **Pass**          | **Fail**          | **Fail**           | **Fail**           |
| Chemicals, \$/MG         |                  | \$195               | \$233               | \$235             | \$280             | \$408              | \$413              |

Turbidity is the 7-minute reading, the one matched to your basins. Chemicals are coagulant plus caustic. Alum 60 is alum’s lowest passing warm dose. Alum 70 and PACl 100 are the highest doses tested.

Figure 1. Dose response by product dose

(picture: Six panels: TOC removal ratio and settled turbidity against product dose for alum, ferric chloride and PACl, in warm and cold water, with the pass limits and the recommended ferric doses circled.)

Only ferric gets both lines into the green on both tests. Cold alum never gets there on either. PACl is strong on turbidity but stays below the TOC line.

#### Why the others lost

##### Alum

More alum fixes the warm season, not the winter. In October water it passed at 60 mg/L, up from the 47 you averaged that month. At that dose it costs \$235 per million gallons against \$195 for ferric. It would also need 7.1 gph on your maximum day, and each pump tops out at 6.0.

In February water no alum dose passed. Settled turbidity stalled at 1.2 NTU, the floc stayed fine and light, TOC removal fell short even at 70 mg/L, and dissolved aluminum was over 0.10 mg/L in every jar.

##### PACl

What you heard at the conference is fair as far as it goes. PACl made the clearest settled water of the three, about 0.5 NTU at 55 mg/L even at 2.8 C. It barely moved pH and needed about a quarter of the caustic. If settled turbidity were your only problem, it would be a serious candidate.

Your problem is also TOC, and there it fell short at every dose:

- **Chemistry.** This product is 70% neutralized before it reaches you, so it leaves the water near pH 7.2. TOC comes out better at the 6.6 to 6.8 that alum and ferric produce. With the same amount of aluminum in the jar, PACl removed 39% of the TOC in warm water and alum 42%. Ferric, at about 7% more metal, removed 47% (Figure 2).

- **Margin.** The warm miss at 100 mg/L was narrow, about the size of normal lab scatter. The cold miss was more than three times that. A higher dose might pass, but we did not test one.

- **Cost.** At 100 mg/L it runs \$408 per million gallons in warm water, about twice ferric, because the metal in it costs about three times as much. That dose would also outrun one feed pump on the maximum day.

PACl would not get you around the two problems ferric brings. It adds chloride and no sulfate, and the supplier rules out stainless for it as well.

Figure 2. TOC removal with all three on an equal-metal basis

(picture)

At the higher doses ferric removes the most TOC for the metal fed, and it is also the cheapest source of metal.

#### How firm the ferric doses are

**Warm, 30 mg/L: firm.** It cleared the TOC target by 0.22 mg/L, about three times the largest difference between duplicate samples (0.07 mg/L).

**Cold, 35 mg/L: a starting point.** It cleared by only 0.07 mg/L. The 30 mg/L jar just missed on TOC, and the 40 mg/L jar passed with more room. Expect to adjust between 30 and 40 during a cold trial.

The point of diminishing returns, where the last step up still earned its keep on TOC, was 30 mg/L warm and 25 cold for ferric. For alum it was 50 and 40, and for PACl 55 and 40. In winter you would be feeding past that point, because it takes the extra to meet the turbidity and TOC limits.

**Disinfection byproducts should come down.** In the 72-hour simulated distribution test on October water (Table 2), ferric at 30 mg/L works out to about 67 µg/L TTHM, against 80 for alum at the 45 you were feeding that day. That is 16% lower, with HAA5 about 21% lower. Both are estimates between tested jars. The test ranks coagulants; it does not predict the August number at Tannery Road, which was 97 µg/L in 2025.

Table 2. Simulated distribution system results, October water, µg/L

|          | **Alum 40** | **Alum 60** | **Ferric 25** | **Ferric 35** | **PACl 55** | **PACl 85** |
|----------|-------------|-------------|---------------|---------------|-------------|-------------|
| **TTHM** | 84.1        | 69.3        | 73.5          | 61.2          | 87.6        | 77.4        |
| **HAA5** | 61.7        | 48.2        | 50.9          | 41.4          | 64.0        | 55.1        |

#### What it costs

Table 3. Annual chemical cost at 2025 flows and quoted prices

|                                        | **2025 alum** | **Ferric chloride** | **Change**          |
|----------------------------------------|---------------|---------------------|---------------------|
| Coagulant                              | \$44,224      | \$47,378            | +\$3,154            |
| Caustic to pH 7.6                      | \$31,477      | \$39,472            | +\$7,995            |
| **Total per year**                     | **\$75,701**  | **\$86,850**        | **+\$11,149 (15%)** |
| Per million gallons, May to November   | \$184.80      | \$195.30            | +\$10.50            |
| Per million gallons, December to April | \$178.00      | \$233.50            | +\$55.50            |

Most of the increase is caustic, and three-quarters of it falls in the five cold months. Four things to know about these numbers:

- Both columns use Niagara Basin quote Q26-0388, not your 2025 invoices. The quote expires June 30, 2026.

- In October the jars needed about 1 mg/L less caustic than your plant did. If that holds all warm season, add about \$1,400 a year.

- Dry solids rise about 45%, from 44 to 64 tons a year. If solids are what fill the lagoons, a three-year cleaning cycle becomes about two. That cost is not in the table.

- New parts, tote deposits, and trial sampling are also extra. We have no prices for the parts or the sampling.

#### Will your equipment handle it?

Table 4. Plant fit for ferric chloride (40% solution)

| **Item**                       | **Needed**                                      | **You have**                   | **Fits?**                                                                         |
|--------------------------------|-------------------------------------------------|--------------------------------|-----------------------------------------------------------------------------------|
| Feed pump, warm (30 mg/L)      | 2.7 gph average, 4.1 gph maximum day (1.84 MGD) | 6.0 gph each, duty and standby | Yes                                                                               |
| Feed pump, cold (35 mg/L)      | 2.6 gph average, 3.3 gph maximum day (1.26 MGD) | Same                           | Yes                                                                               |
| Bulk tank, 30 days at 1.14 MGD | 1,820 gal warm, 2,120 gal cold                  | 2,500 gal usable               | Yes: 41 and 35 days                                                               |
| Caustic pump                   | 4.7 gph maximum day                             | 8.0 gph each                   | Yes                                                                               |
| Caustic tank                   | About 75 gal/day in season                      | 2,000 gal usable               | 27 days, down from 33: order sooner                                               |
| Tanks, pipe, seals             | XLPE, PVC or EPDM                               | XLPE, PVC, EPDM                | Yes, but confirm the bulk tank is rated for specific gravity 1.41 (alum is 1.335) |
| Quill and foot strainer        | No stainless                                    | 316 stainless                  | **No: replace both**                                                              |
| Pump tube                      | Not on the supplier’s list                      | Santoprene                     | Get it confirmed in writing                                                       |

For setting the pump, figure 2.2 gph per MGD at 30 mg/L and 2.6 gph per MGD at 35. You would be pumping about 20% fewer gallons over the year than with alum.

#### What to sort out before the trial

**1. Lead, with the County.** This is the item most likely to stop the project. Alum adds sulfate; ferric chloride adds chloride. The chloride-to-sulfate ratio would go from about 0.8 to 2.7 in warm water and from 0.9 to 3.0 in cold. Ratios above roughly 0.5 to 0.6 are associated with more lead release where lead pipe or solder meets copper. The Village has 37 lead lines and 212 galvanized lines requiring replacement. Your 2024 90th percentile for lead was low, 6.1 µg/L, and the zinc orthophosphate may keep it there, but nobody has tested it against this water.

Trial water goes to customers, so ask the County, before the trial and not after, what approval and what lead and copper sampling it wants. We suggest baseline samples at lead-line homes first, then repeats during the trial. A month of good results would not settle the question for a permanent change. If chloride proves to be the sticking point, ferric sulfate would be worth a round of jars. We have not tested it.

**2. Parts.** Replace the quill (titanium or Hastelloy C) and the foot strainer (PVC). Get the pump tube and the bulk tank rating confirmed.

**3. Feed the trial from totes.** Keep alum in the bulk tank so you can go back to it the same day. A 30-day run takes about eight 275-gallon totes in warm water and seven in cold, roughly four days each, with a \$185 deposit per tote. Empty and clean the day tank and flush the lines at each changeover. The supplier advises against mixing alum with ferric residue.

**4. Lagoons and discharge permit.** Check the SPDES permit for iron, pH, and chloride limits on the decant, and check how much room the lagoons have.

**5. Manganese.** Ferric chloride can carry it as an impurity, and your raw water already had 61 µg/L in October. Ask Niagara Basin for a certificate of analysis that reports it, and sample your finished water now for a baseline.

**Timing.** We suggest at least 30 days in late summer or early fall, when TOC and TTHM run high, then at least 30 days in January or February. The cold run matters more, since that is where alum fails and where ferric’s margin is thin. Ask Niagara Basin to hold its price past June 30.

#### What to watch during the trial

Table 5. Trial watch list

| **Watch**                                | **Target**                                         | **Why**                                                                                                        |
|------------------------------------------|----------------------------------------------------|----------------------------------------------------------------------------------------------------------------|
| Settled pH and alkalinity                | pH 6.5 or more, alkalinity 40 mg/L or more         | An overfeed shows up here first. Go back to alum if you cannot hold them.                                      |
| Settled turbidity on high-flow days      | 1.0 NTU or less                                    | The 7-minute jar reading matches about 1.15 MGD. Above that, your basins are loaded harder than the jars were. |
| Filter effluent turbidity and run length | No worse than with alum                            | The jars cannot show how the filters will take iron floc.                                                      |
| Finished iron, color, and manganese      | Iron 0.3 mg/L or less, manganese 0.05 mg/L or less | Stains and complaints.                                                                                         |
| Finished pH and phosphate                | pH 7.6, PO4 1.0 mg/L                               | Corrosion control depends on both, and caustic feed will be higher.                                            |
| Raw and filtered TOC, weekly             | Ratio 1.15 or more                                 | This is the reason for the change.                                                                             |
| Lead and copper                          | As agreed with the County                          | See item 1 above.                                                                                              |

#### What we need from you

1.  Your go-ahead to open the conversation with the County.

2.  Your go-ahead to price the quill, the strainer, and a tote setup.

3.  The bulk tank’s specific gravity rating, the lagoon levels, and a copy of the SPDES permit.

Jar-by-jar results and calculations: 25-118_coagulant_study_calculations.xlsx
