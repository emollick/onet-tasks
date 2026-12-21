# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 4471-EIA\_S7.4\_calculation\_workbook.xlsx

[Open the file](output/4471-EIA_S7.4_calculation_workbook.xlsx) · Excel workbook, 232 KB

**Sheet: README**

| THPT EIA Section 7.4: calculation workbook |   |   |
|---|---|---|
| Project 4471. Draft for technical review, May 2026. Filed with Section 7.4. |   |   |
| Item | Description | Note |
| Purpose | Supports every calculated number in Section 7.4. Change an input and everything downstream recalculates. |   |
| Sources | CPE-THPT-BOD-001 Rev C; CPE-THPT-RES-014 r3; 4471-EIA-V1-CH5 Rev 2; 4471-MEM-022; 4471\_SN-7\_baseline\_tables; CTD cast THPT-02; D. Adams email of 8 May 2026 | No Rev A, Rev B or r2 value is used. |
| Colours | Blue on cream = typed input. Black = formula. Green = key result. |   |
| Cases | Base = r3 run 31b. High = r3 run 34. The base case sets the rating. | No low case exists in r3. |
| Options | Rev C = degasser gas to cold vent, water outlet A at 5 m. Tie-in = degasser gas to flare. Outlet B = 45 m caisson. |   |
| Sheet | Content | Used in Section 7.4 |
| Inputs | All typed inputs with source | All |
| Method | Chapter 5 thresholds and matrices | All ratings |
| Fcst\_Base, Fcst\_High | r3 daily forecast and daily methane, CO2e and ammonia | 7.4.3, 7.4.4 |
| CTD | Cast THPT-02; top of hydrate stability in the water | 7.4.2, Figure 7.4-1 |
| Hydrate | Stability below seabed; dissociation pressure | 7.4.2, Figure 7.4-1 |
| GHG | Methane and CO2 by route; tie-in saving; sensitivities | 7.4.3, Tables 7.4-3 and 7.4-4, Figure 7.4-3 |
| Water | Dilution needed, distance, rating, concentrations | 7.4.4, Tables 7.4-5 and 7.4-6, Figure 7.4-4 |
| Seabed | Distances, settlement, gas migration, fault dip sensitivity | 7.4.2, 7.4.5, Table 7.4-2, Table 7.4-7, Figure 7.4-2 |
| Unplanned | HAZID events A1 to A3 | 7.4.6, Table 7.4-8 |
| Summary | Ratings for the summary table | 7.4.8, Table 7.4-10 |
| Trace | Each calculated number in the text, with its cell and a rounding check | All |
| Checks | Internal consistency checks |   |
| Assumption | What was assumed | Why |
| Dissolved methane | Added to the free gas forecast | r3 Run notes: Qg leaves it out. The gas balance (hydrate x 172 = Qg) means this is on the high side. |
| Discharged methane | All of it is counted as reaching the air | Chapter 5 Table 5-7 |
| Ammonia in produced water | S2 mean scaled by produced salinity / formation salinity | Fresh water from hydrate carries no salt and is taken to carry no ammonia |
| Day used for the water rating | Highest-ammonia day (day 1 base, day 2 high), at 600 m3/d dilution | Conservative. Mean concentration gives the same class. |
| Discharge oxygen | Zero | Conservative |
| Dissociated zone | Cylinder over 17.0 m net sand, all hydrate broken down inside it | Simplest shape. A patchy zone is tested on Seabed. |
| Fault position | Distance taken at the mapped seabed trace | Dip is not given in the inputs. See Seabed, dip sensitivity. |
| Study area seep flux | Sum of WF-1, WF-2 and WF-3 | These are the flares mapped in the baseline survey |

**Sheet: Summary**

| Impact summary (feeds Table 7.4-10) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Base case sets the rating. The last column shows whether the high case gives a higher class. |   |   |   |   |   |   |   |   |
| Impact | Receptor | Sensitivity | Magnitude, Rev C | Significance, Rev C | Extra measure | Residual magnitude | Residual significance | High case higher? |
| Greenhouse gas, whole test | Climate | High | Low | Moderate | Degasser gas to flare | Low | Moderate | No |
| Produced water discharge | Offshore surface water and plankton | Medium | Medium | Moderate | 45 m caisson with diffuser | Low | Minor | No |
| Settlement, seep mound SM-01 | Chemosynthetic communities | High | Negligible | Negligible | None needed | Negligible | Negligible | No |
| Settlement, coral ridge CC-01 | Cold-water corals | High | Negligible | Negligible | None needed | Negligible | Negligible | No |
| Settlement, cable CB-01 | Seabed infrastructure | Medium | Negligible | Negligible | None needed | Negligible | Negligible | No |
| Settlement, at the well | Soft seabed fauna | Low | Medium | Minor | None needed | Medium | Minor | No |
| Gas migration through F-01 or GC-01 | Chemosynthetic communities | High | Negligible | Negligible | None needed; confirm fault position at S2 | Negligible | Negligible | No |
| Unplanned event | Receptor |   | Severity | Likelihood |   |   | Risk | High case higher? |
| A1 Flare flame-out | Climate |   | Negligible | Likely |   |   | Low | No |
| A2 Gas line parts | Climate |   | Negligible | Unlikely |   |   | Low | No |
| A3 Seal failure at seabed | Deep water column |   | Low | Rare |   |   | Low | No |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Every number typed into this workbook is here, on Method, on CTD or on the two forecast sheets. All other cells are formulas. Exceptions: test values for fault dip, station distances and profile depths sit on their own sheets. |   |   |   |   |   |   |   |
| Site and reservoir | Value | Unit | Source |   |   |   |   |
| Water depth at well | 1240 | m | CPE-THPT-BOD-001 Rev C Table 1 |   |   |   |   |
| Seabed temperature | 4.6 | °C | CPE-THPT-BOD-001 Rev C Table 1 |   |   |   |   |
| Geothermal gradient | 38 | °C/km | CPE-THPT-BOD-001 Rev C Table 2 |   |   |   |   |
| Pore water density for hydrostatic pressure | 1030 | kg/m3 | CPE-THPT-BOD-001 Rev C Table 2 |   |   |   |   |
| Gravity | 9.81 | m/s2 | CPE-THPT-BOD-001 Rev C Table 2 |   |   |   |   |
| Pressure at sea level | 0.101 | MPa | CPE-THPT-BOD-001 Rev C Table 2 |   |   |   |   |
| Phase boundary constant a | 0.0038 | 1/K | CPE-THPT-BOD-001 Rev C Table 2 (Dickens and Quinby-Hunt, 1994) |   |   |   |   |
| Phase boundary constant b | 0.0003 | 1/K | CPE-THPT-BOD-001 Rev C Table 2 |   |   |   |   |
| 0 °C in kelvin | 273.15 | K | Constant |   |   |   |   |
| Sand S2 top | 262 | mbsf | CPE-THPT-BOD-001 Rev C Table 2 |   |   |   |   |
| Sand S2 base | 284 | mbsf | CPE-THPT-BOD-001 Rev C Table 2 |   |   |   |   |
| BSR depth, seismic | 318 | mbsf | CPE-THPT-BOD-001 Rev C Table 2 |   |   |   |   |
| Net hydrate-bearing sand | 17 | m | CPE-THPT-BOD-001 Rev C Table 2 |   |   |   |   |
| Porosity | 0.38 | - | CPE-THPT-BOD-001 Rev C Table 2 |   |   |   |   |
| Hydrate saturation | 0.62 | - | CPE-THPT-BOD-001 Rev C Table 2 |   |   |   |   |
| Final bottom-hole pressure | 4.5 | MPa | CPE-THPT-BOD-001 Rev C Section 4 |   |   |   |   |
| Gas per m3 of hydrate | 172 | Sm3/m3 | CPE-THPT-RES-014 r3, Run notes |   |   |   |   |
| Fresh water per m3 of hydrate | 0.8 | m3/m3 | CPE-THPT-RES-014 r3, Run notes |   |   |   |   |
| Pressure front radius at day 180 (&gt;0.1 MPa drawdown), base | 290 | m | CPE-THPT-RES-014 r3, Run notes |   |   |   |   |
| Pressure front radius at day 180 (&gt;0.1 MPa drawdown), high | 345 | m | CPE-THPT-RES-014 r3, Run notes |   |   |   |   |
| Seabed slope at well | 3.2 | ° | CPE-THPT-BOD-001 Rev C Table 1 |   |   |   |   |
| Critical slide surface depth | 41 | mbsf | CPE-THPT-BOD-001 Rev C Table 1 |   |   |   |   |
| Static factor of safety | 3.9 | - | CPE-THPT-BOD-001 Rev C Table 1 |   |   |   |   |
| Factor of safety, 475-year earthquake | 1.35 | - | CPE-THPT-BOD-001 Rev C Table 1 |   |   |   |   |
| Gas and water handling | Value | Unit | Source |   |   |   |   |
| Flare: share of methane burned | 0.98 | - | CPE-THPT-BOD-001 Rev C Table 3 |   |   |   |   |
| Fugitive losses, share of gas line throughput | 0.001 | - | CPE-THPT-BOD-001 Rev C Table 3 |   |   |   |   |
| Methane in water leaving the downhole separator | 1.15 | kg/m3 | CPE-THPT-BOD-001 Rev C Table 3 |   |   |   |   |
| Methane in water leaving the degasser | 0.022 | kg/m3 | CPE-THPT-BOD-001 Rev C Table 3 |   |   |   |   |
| Water pump capacity | 600 | m3/d | CPE-THPT-BOD-001 Rev C Table 3 |   |   |   |   |
| Discharge temperature | 22 | °C | CPE-THPT-BOD-001 Rev C Table 3 |   |   |   |   |
| Cost, degasser gas to flare (tie-in) | 340000 | USD | D. Adams email, 8 May 2026 |   |   |   |   |
| Duration, tie-in | 5 | weeks | D. Adams email, 8 May 2026 |   |   |   |   |
| Cost, 45 m caisson and diffuser | 610000 | USD | D. Adams email, 8 May 2026 |   |   |   |   |
| Duration, caisson | 8 | weeks | D. Adams email, 8 May 2026 |   |   |   |   |
| Cost, second well to reinject produced water | 38000000 | USD | D. Adams email, 8 May 2026 |   |   |   |   |
| Vessel fuel conversion, duration | 11 | months | D. Adams email, 8 May 2026 |   |   |   |   |
| Longest run of current below 0.06 m/s | 31 | h | 4471-MEM-022 |   |   |   |   |
| 10th percentile current | 0.06 | m/s | 4471-MEM-022 |   |   |   |   |
| Method factors (Chapter 5 Rev 2, Tables 5-6 and 5-7) | Value | Unit | Source |   |   |   |   |
| Methane GWP100 | 29.8 | t CO2e/t | 4471-EIA-V1-CH5 Rev 2 Table 5-7 |   |   |   |   |
| Methane GWP20 | 82.5 | t CO2e/t | 4471-EIA-V1-CH5 Rev 2 Table 5-7, sensitivity only |   |   |   |   |
| CO2 from methane burned | 2.743 | t/t | 4471-EIA-V1-CH5 Rev 2 Table 5-7 |   |   |   |   |
| Methane density at 15 °C, 101.325 kPa | 0.678 | kg/Sm3 | 4471-EIA-V1-CH5 Rev 2 Table 5-7 |   |   |   |   |
| Criterion, un-ionised ammonia | 0.035 | mg/L NH3 | 4471-EIA-V1-CH5 Rev 2 Table 5-6 |   |   |   |   |
| Criterion, salinity, allowed change | 0.05 | share of ambient | 4471-EIA-V1-CH5 Rev 2 Table 5-6 |   |   |   |   |
| Criterion, temperature, allowed change | 3 | °C | 4471-EIA-V1-CH5 Rev 2 Table 5-6 |   |   |   |   |
| Criterion, minimum dissolved oxygen | 5 | mg/L | 4471-EIA-V1-CH5 Rev 2 Table 5-6 |   |   |   |   |
| Un-ionised share of total ammonia at site | 0.065 | - | 4471-EIA-V1-CH5 Rev 2 Table 5-6 (28 °C, pH 8.05, S 36) |   |   |   |   |
| Molar mass NH3 | 17.031 | g/mol | Constant |   |   |   |   |
| Molar mass CH4 | 16.043 | g/mol | Constant |   |   |   |   |
| Molar mass O2 | 31.998 | g/mol | Constant |   |   |   |   |
| Gas constant | 8.314 | J/mol/K | Constant |   |   |   |   |
| Formation water, sand S2 (4471\_SN-7\_baseline\_tables, Formation water) | Salinity g/kg | NH4 mmol/L | Sample and depth |   |   |   |   |
| S2 sample | 33.5 | 14.7 | 1X-16P, 264.2 mbsf |   |   |   |   |
| S2 sample | 33.4 | 14.9 | 1X-17P, 269.5 mbsf |   |   |   |   |
| S2 sample | 33.6 | 15.1 | 1X-19P, 275.8 mbsf |   |   |   |   |

… (66 more rows in the original file)

**Sheet: Method**

| Chapter 5 Rev 2 rating tables |   |   |   |   |   |
|---|---|---|---|---|---|
| Thresholds and matrices used by the rating formulas. 4471-EIA-V1-CH5 Rev 2. |   |   |   |   |   |
| Table 5-1 Receptor | Sensitivity |   |   |   |   |
| Climate | High |   |   |   |   |
| Offshore surface water and plankton | Medium |   |   |   |   |
| Deep water column | Low |   |   |   |   |
| Chemosynthetic communities | High |   |   |   |   |
| Cold-water corals | High |   |   |   |   |
| Seabed infrastructure (cables) | Medium |   |   |   |   |
| Soft seabed fauna | Low |   |   |   |   |
| Table 5-2 Class limits | Upper, Negligible | Upper, Low | Upper, Medium |   | Note |
| Greenhouse gas (t CO2e) | 1000 | 25000 | 100000 |   | Negligible is below the first limit |
| Water quality: distance at which all criteria are met (m) | 25 | 100 | 500 |   |   |
| Seabed settlement (cm) | 1 | 5 | 20 |   | Negligible also needs slope change below 0.05° |
| Slope change limit for Negligible (°) | 0.05 |   |   |   |   |
| Gas migration: distance, edge of zone to fault (m) | 250 | 100 | 25 |   | Lower limits. Low also applies if the pressure front reaches the fault |
| Methane to deep water (share of one year of seep flux) | 0.25 | 1 | 5 |   |   |
| Table 5-3 Significance | Negligible | Low | Medium | High |   |
| Low | Negligible | Minor | Minor | Moderate |   |
| Medium | Negligible | Minor | Moderate | Major |   |
| High | Negligible | Moderate | Major | Major |   |
| Table 5-4 Likelihood: lower limit of class (per test) | Rare | Unlikely | Possible | Likely |   |
| Lower limit | 0 | 0.0001 | 0.01 | 0.3 | "Likely" is above 0.3 |
| Table 5-5 Risk (severity down) | Rare | Unlikely | Possible | Likely |   |
| Negligible | Low | Low | Low | Low |   |
| Low | Low | Low | Medium | Medium |   |
| Medium | Low | Medium | Medium | High |   |
| High | Medium | Medium | High | High |   |

**Sheet: Fcst\_Base**

| Production forecast r3, base case, with daily methane and ammonia |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to I are copied from CPE-THPT-RES-014 r3, sheet Base. Columns J onward are formulas. Row 5 holds totals, means or peaks. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Day | Date | BHP (MPa) | Qg (Sm3/d) | Qw (m3/d) | Salinity (g/kg) | Cum. gas r3 (Sm3) | Cum. water r3 (m3) | Cum. hydrate r3 (m3) | CH4 in gas line (t) | Fugitive CH4 (t) | Flare slip CH4 (t) | CH4 burned (t) | CH4 in water line (t) | Degasser off-gas CH4 (t) | CH4 left in discharge (t) |
| Total or peak |   |   | 4593430 | 60241.1 | 21.6209 |   |   | 26706 | 3114.35 | 3.1143 | 62.2246 | 3049.01 | 69.2773 | 67.952 | 1.3253 |
| 1 | 2027-03-01 | 12 | 6900 | 147.4 | 26.2 | 6900 | 147.4 | 40.1 | 4.6782 | 0.0047 | 0.0935 | 4.5801 | 0.1695 | 0.1663 | 0.0032 |
| 2 | 2027-03-02 | 12 | 6940 | 147 | 26.1 | 13840 | 294.4 | 80.5 | 4.7053 | 0.0047 | 0.094 | 4.6066 | 0.1691 | 0.1658 | 0.0032 |
| 3 | 2027-03-03 | 10 | 15630 | 254.4 | 23.9 | 29470 | 548.8 | 171.3 | 10.5971 | 0.0106 | 0.2117 | 10.3748 | 0.2926 | 0.287 | 0.0056 |
| 4 | 2027-03-04 | 10 | 15620 | 252.9 | 23.9 | 45090 | 801.7 | 262.2 | 10.5904 | 0.0106 | 0.2116 | 10.3682 | 0.2908 | 0.2853 | 0.0056 |
| 5 | 2027-03-05 | 8 | 23620 | 334 | 22.5 | 68710 | 1135.7 | 399.5 | 16.0144 | 0.016 | 0.32 | 15.6784 | 0.3841 | 0.3768 | 0.0073 |
| 6 | 2027-03-06 | 8 | 23720 | 334 | 22.4 | 92430 | 1469.7 | 537.4 | 16.0822 | 0.0161 | 0.3213 | 15.7448 | 0.3841 | 0.3768 | 0.0073 |
| 7 | 2027-03-07 | 6 | 31440 | 400.1 | 21.3 | 123870 | 1869.8 | 720.2 | 21.3163 | 0.0213 | 0.4259 | 20.8691 | 0.4601 | 0.4513 | 0.0088 |
| 8 | 2027-03-08 | 6 | 30890 | 401 | 21.5 | 154760 | 2270.8 | 899.8 | 20.9434 | 0.0209 | 0.4184 | 20.504 | 0.4612 | 0.4523 | 0.0088 |
| 9 | 2027-03-09 | 4.5 | 36210 | 443.2 | 20.8 | 190970 | 2714 | 1110.3 | 24.5504 | 0.0246 | 0.4905 | 24.0353 | 0.5097 | 0.4999 | 0.0098 |
| 10 | 2027-03-10 | 4.5 | 36320 | 436.2 | 20.5 | 227290 | 3150.2 | 1321.5 | 24.625 | 0.0246 | 0.492 | 24.1083 | 0.5016 | 0.492 | 0.0096 |
| 11 | 2027-03-11 | 4.5 | 36010 | 434 | 20.6 | 263300 | 3584.2 | 1530.8 | 24.4148 | 0.0244 | 0.4878 | 23.9026 | 0.4991 | 0.4896 | 0.0095 |
| 12 | 2027-03-12 | 4.5 | 36000 | 432.7 | 20.5 | 299300 | 4016.9 | 1740.1 | 24.408 | 0.0244 | 0.4877 | 23.8959 | 0.4976 | 0.4881 | 0.0095 |
| 13 | 2027-03-13 | 4.5 | 36010 | 426.4 | 20.3 | 335310 | 4443.3 | 1949.5 | 24.4148 | 0.0244 | 0.4878 | 23.9026 | 0.4904 | 0.481 | 0.0094 |
| 14 | 2027-03-14 | 4.5 | 35460 | 426 | 20.5 | 370770 | 4869.3 | 2155.6 | 24.0419 | 0.024 | 0.4804 | 23.5375 | 0.4899 | 0.4805 | 0.0094 |
| 15 | 2027-03-15 | 4.5 | 35400 | 421 | 20.4 | 406170 | 5290.3 | 2361.5 | 24.0012 | 0.024 | 0.4795 | 23.4977 | 0.4842 | 0.4749 | 0.0093 |
| 16 | 2027-03-16 | 4.5 | 34950 | 423.6 | 20.6 | 441120 | 5713.9 | 2564.7 | 23.6961 | 0.0237 | 0.4734 | 23.199 | 0.4871 | 0.4778 | 0.0093 |
| 17 | 2027-03-17 | 4.5 | 34490 | 422.9 | 20.8 | 475610 | 6136.8 | 2765.2 | 23.3842 | 0.0234 | 0.4672 | 22.8936 | 0.4863 | 0.477 | 0.0093 |
| 18 | 2027-03-18 | 4.5 | 34630 | 420.7 | 20.7 | 510240 | 6557.5 | 2966.5 | 23.4791 | 0.0235 | 0.4691 | 22.9865 | 0.4838 | 0.4745 | 0.0093 |
| 19 | 2027-03-19 | 4.5 | 34580 | 414.3 | 20.5 | 544820 | 6971.8 | 3167.6 | 23.4452 | 0.0234 | 0.4684 | 22.9534 | 0.4764 | 0.4673 | 0.0091 |
| 20 | 2027-03-20 | 4.5 | 34010 | 413.8 | 20.7 | 578830 | 7385.6 | 3365.3 | 23.0588 | 0.0231 | 0.4607 | 22.575 | 0.4759 | 0.4668 | 0.0091 |
| 21 | 2027-03-21 | 4.5 | 34120 | 413.8 | 20.7 | 612950 | 7799.4 | 3563.7 | 23.1334 | 0.0231 | 0.4622 | 22.648 | 0.4759 | 0.4668 | 0.0091 |
| 22 | 2027-03-22 | 4.5 | 33630 | 408.8 | 20.7 | 646580 | 8208.2 | 3759.2 | 22.8011 | 0.0228 | 0.4556 | 22.3228 | 0.4701 | 0.4611 | 0.009 |
| 23 | 2027-03-23 | 4.5 | 33420 | 406.8 | 20.7 | 680000 | 8615 | 3953.5 | 22.6588 | 0.0227 | 0.4527 | 22.1834 | 0.4678 | 0.4589 | 0.0089 |
| 24 | 2027-03-24 | 4.5 | 33340 | 405.7 | 20.7 | 713340 | 9020.7 | 4147.3 | 22.6045 | 0.0226 | 0.4516 | 22.1303 | 0.4666 | 0.4576 | 0.0089 |
| 25 | 2027-03-25 | 4.5 | 33600 | 403 | 20.5 | 746940 | 9423.7 | 4342.7 | 22.7808 | 0.0228 | 0.4552 | 22.3029 | 0.4634 | 0.4546 | 0.0089 |
| 26 | 2027-03-26 | 4.5 | 32950 | 403.1 | 20.8 | 779890 | 9826.8 | 4534.2 | 22.3401 | 0.0223 | 0.4464 | 21.8714 | 0.4636 | 0.4547 | 0.0089 |
| 27 | 2027-03-27 | 4.5 | 32630 | 399.6 | 20.8 | 812520 | 10226.4 | 4724 | 22.1231 | 0.0221 | 0.442 | 21.659 | 0.4595 | 0.4507 | 0.0088 |
| 28 | 2027-03-28 | 4.5 | 32640 | 400.1 | 20.8 | 845160 | 10626.5 | 4913.7 | 22.1299 | 0.0221 | 0.4422 | 21.6656 | 0.4601 | 0.4513 | 0.0088 |
| 29 | 2027-03-29 | 4.5 | 32210 | 399.5 | 20.9 | 877370 | 11026 | 5101 | 21.8384 | 0.0218 | 0.4363 | 21.3802 | 0.4594 | 0.4506 | 0.0088 |
| 30 | 2027-03-30 | 4.5 | 32220 | 395.3 | 20.8 | 909590 | 11421.3 | 5288.3 | 21.8452 | 0.0218 | 0.4365 | 21.3868 | 0.4546 | 0.4459 | 0.0087 |
| 31 | 2027-03-31 | 4.5 | 32280 | 394.6 | 20.8 | 941870 | 11815.9 | 5476 | 21.8858 | 0.0219 | 0.4373 | 21.4267 | 0.4538 | 0.4451 | 0.0087 |
| 32 | 2027-04-01 | 4.5 | 32150 | 392 | 20.7 | 974020 | 12207.9 | 5662.9 | 21.7977 | 0.0218 | 0.4355 | 21.3404 | 0.4508 | 0.4422 | 0.0086 |
| 33 | 2027-04-02 | 4.5 | 31770 | 390.7 | 20.8 | 1005790 | 12598.6 | 5847.6 | 21.5401 | 0.0215 | 0.4304 | 21.0881 | 0.4493 | 0.4407 | 0.0086 |
| 34 | 2027-04-03 | 4.5 | 31420 | 390.8 | 21 | 1037210 | 12989.4 | 6030.3 | 21.3028 | 0.0213 | 0.4256 | 20.8558 | 0.4494 | 0.4408 | 0.0086 |
| 35 | 2027-04-04 | 4.5 | 31300 | 384.5 | 20.8 | 1068510 | 13373.9 | 6212.3 | 21.2214 | 0.0212 | 0.424 | 20.7762 | 0.4422 | 0.4337 | 0.0085 |
| 36 | 2027-04-05 | 4.5 | 31680 | 385.1 | 20.7 | 1100190 | 13759 | 6396.5 | 21.479 | 0.0215 | 0.4292 | 21.0284 | 0.4429 | 0.4344 | 0.0085 |
| 37 | 2027-04-06 | 4.5 | 30910 | 387.5 | 21.1 | 1131100 | 14146.5 | 6576.2 | 20.957 | 0.021 | 0.4187 | 20.5173 | 0.4456 | 0.4371 | 0.0085 |
| 38 | 2027-04-07 | 4.5 | 30920 | 384.5 | 21 | 1162020 | 14531 | 6755.9 | 20.9638 | 0.021 | 0.4189 | 20.5239 | 0.4422 | 0.4337 | 0.0085 |
| 39 | 2027-04-08 | 4.5 | 30680 | 380.6 | 20.9 | 1192700 | 14911.6 | 6934.3 | 20.801 | 0.0208 | 0.4156 | 20.3646 | 0.4377 | 0.4293 | 0.0084 |
| 40 | 2027-04-09 | 4.5 | 30370 | 376 | 20.9 | 1223070 | 15287.6 | 7110.9 | 20.5909 | 0.0206 | 0.4114 | 20.1589 | 0.4324 | 0.4241 | 0.0083 |
| 41 | 2027-04-10 | 4.5 | 30350 | 378.2 | 21 | 1253420 | 15665.8 | 7287.3 | 20.5773 | 0.0206 | 0.4111 | 20.1456 | 0.4349 | 0.4266 | 0.0083 |
| 42 | 2027-04-11 | 4.5 | 30530 | 381.6 | 21 | 1283950 | 16047.4 | 7464.8 | 20.6993 | 0.0207 | 0.4136 | 20.2651 | 0.4388 | 0.4304 | 0.0084 |
| 43 | 2027-04-12 | 4.5 | 30060 | 377.6 | 21.1 | 1314010 | 16425 | 7639.6 | 20.3807 | 0.0204 | 0.4072 | 19.9531 | 0.4342 | 0.4259 | 0.0083 |
| 44 | 2027-04-13 | 4.5 | 30000 | 374.1 | 21 | 1344010 | 16799.1 | 7814 | 20.34 | 0.0203 | 0.4064 | 19.9133 | 0.4302 | 0.422 | 0.0082 |
| 45 | 2027-04-14 | 4.5 | 29700 | 370.4 | 21 | 1373710 | 17169.5 | 7986.7 | 20.1366 | 0.0201 | 0.4023 | 19.7141 | 0.426 | 0.4178 | 0.0081 |
| 46 | 2027-04-15 | 4.5 | 29690 | 369.8 | 21 | 1403400 | 17539.3 | 8159.3 | 20.1298 | 0.0201 | 0.4022 | 19.7075 | 0.4253 | 0.4171 | 0.0081 |
| 47 | 2027-04-16 | 4.5 | 29700 | 369.5 | 21 | 1433100 | 17908.8 | 8332 | 20.1366 | 0.0201 | 0.4023 | 19.7141 | 0.4249 | 0.4168 | 0.0081 |
| 48 | 2027-04-17 | 4.5 | 29790 | 369.9 | 21 | 1462890 | 18278.7 | 8505.2 | 20.1976 | 0.0202 | 0.4035 | 19.7739 | 0.4254 | 0.4172 | 0.0081 |
| 49 | 2027-04-18 | 4.5 | 29470 | 370.6 | 21.1 | 1492360 | 18649.3 | 8676.5 | 19.9807 | 0.02 | 0.3992 | 19.5615 | 0.4262 | 0.418 | 0.0082 |
| 50 | 2027-04-19 | 4.5 | 29400 | 367.3 | 21 | 1521760 | 19016.6 | 8847.4 | 19.9332 | 0.0199 | 0.3983 | 19.515 | 0.4224 | 0.4143 | 0.0081 |
| 51 | 2027-04-20 | 4.5 | 29170 | 366.1 | 21.1 | 1550930 | 19382.7 | 9017 | 19.7773 | 0.0198 | 0.3951 | 19.3623 | 0.421 | 0.413 | 0.0081 |
| 52 | 2027-04-21 | 4.5 | 29250 | 366.7 | 21.1 | 1580180 | 19749.4 | 9187.1 | 19.8315 | 0.0198 | 0.3962 | 19.4154 | 0.4217 | 0.4136 | 0.0081 |
| 53 | 2027-04-22 | 4.5 | 29010 | 365.6 | 21.1 | 1609190 | 20115 | 9355.8 | 19.6688 | 0.0197 | 0.393 | 19.2561 | 0.4204 | 0.4124 | 0.008 |
| 54 | 2027-04-23 | 4.5 | 28730 | 364.1 | 21.2 | 1637920 | 20479.1 | 9522.8 | 19.4789 | 0.0195 | 0.3892 | 19.0703 | 0.4187 | 0.4107 | 0.008 |
| 55 | 2027-04-24 | 4.5 | 28460 | 364.6 | 21.3 | 1666380 | 20843.7 | 9688.3 | 19.2959 | 0.0193 | 0.3855 | 18.8911 | 0.4193 | 0.4113 | 0.008 |
| 56 | 2027-04-25 | 4.5 | 28610 | 361.5 | 21.2 | 1694990 | 21205.2 | 9854.6 | 19.3976 | 0.0194 | 0.3876 | 18.9906 | 0.4157 | 0.4078 | 0.008 |

… (124 more rows and more columns in the original file)

**Sheet: Fcst\_High**

| Production forecast r3, high case, with daily methane and ammonia |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to I are copied from CPE-THPT-RES-014 r3, sheet High. Columns J onward are formulas. Row 5 holds totals, means or peaks. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Day | Date | BHP (MPa) | Qg (Sm3/d) | Qw (m3/d) | Salinity (g/kg) | Cum. gas r3 (Sm3) | Cum. water r3 (m3) | Cum. hydrate r3 (m3) | CH4 in gas line (t) | Fugitive CH4 (t) | Flare slip CH4 (t) | CH4 burned (t) | CH4 in water line (t) | Degasser off-gas CH4 (t) | CH4 left in discharge (t) |
| Total or peak |   |   | 6884350 | 77066.4 | 19.5853 |   |   | 40025.3 | 4667.59 | 4.6676 | 93.2584 | 4569.66 | 88.6264 | 86.9309 | 1.6955 |
| 1 | 2027-03-01 | 12 | 10340 | 187.6 | 24.9 | 10340 | 187.6 | 60.1 | 7.0105 | 0.007 | 0.1401 | 6.8634 | 0.2157 | 0.2116 | 0.0041 |
| 2 | 2027-03-02 | 12 | 10300 | 187.9 | 25 | 20640 | 375.5 | 120 | 6.9834 | 0.007 | 0.1395 | 6.8369 | 0.2161 | 0.212 | 0.0041 |
| 3 | 2027-03-03 | 10 | 23850 | 325.9 | 22.1 | 44490 | 701.4 | 258.7 | 16.1703 | 0.0162 | 0.3231 | 15.831 | 0.3748 | 0.3676 | 0.0072 |
| 4 | 2027-03-04 | 10 | 23440 | 322.2 | 22.2 | 67930 | 1023.6 | 394.9 | 15.8923 | 0.0159 | 0.3175 | 15.5589 | 0.3705 | 0.3634 | 0.0071 |
| 5 | 2027-03-05 | 8 | 35940 | 430.5 | 20.5 | 103870 | 1454.1 | 603.9 | 24.3673 | 0.0244 | 0.4869 | 23.8561 | 0.4951 | 0.4856 | 0.0095 |
| 6 | 2027-03-06 | 8 | 35590 | 421.6 | 20.3 | 139460 | 1875.7 | 810.8 | 24.13 | 0.0241 | 0.4821 | 23.6238 | 0.4848 | 0.4756 | 0.0093 |
| 7 | 2027-03-07 | 6 | 46800 | 514.9 | 19.3 | 186260 | 2390.6 | 1082.9 | 31.7304 | 0.0317 | 0.634 | 31.0647 | 0.5921 | 0.5808 | 0.0113 |
| 8 | 2027-03-08 | 6 | 46810 | 503.2 | 19 | 233070 | 2893.8 | 1355.1 | 31.7372 | 0.0317 | 0.6341 | 31.0713 | 0.5787 | 0.5676 | 0.0111 |
| 9 | 2027-03-09 | 4.5 | 54930 | 561 | 18.2 | 288000 | 3454.8 | 1674.4 | 37.2425 | 0.0372 | 0.7441 | 36.4612 | 0.6452 | 0.6328 | 0.0123 |
| 10 | 2027-03-10 | 4.5 | 54380 | 559.4 | 18.4 | 342380 | 4014.2 | 1990.6 | 36.8696 | 0.0369 | 0.7367 | 36.0961 | 0.6433 | 0.631 | 0.0123 |
| 11 | 2027-03-11 | 4.5 | 54000 | 558.9 | 18.4 | 396380 | 4573.1 | 2304.5 | 36.612 | 0.0366 | 0.7315 | 35.8439 | 0.6427 | 0.6304 | 0.0123 |
| 12 | 2027-03-12 | 4.5 | 53860 | 552.5 | 18.3 | 450240 | 5125.6 | 2617.7 | 36.5171 | 0.0365 | 0.7296 | 35.751 | 0.6354 | 0.6232 | 0.0122 |
| 13 | 2027-03-13 | 4.5 | 53670 | 553.2 | 18.4 | 503910 | 5678.8 | 2929.7 | 36.3883 | 0.0364 | 0.727 | 35.6248 | 0.6362 | 0.624 | 0.0122 |
| 14 | 2027-03-14 | 4.5 | 52670 | 547 | 18.5 | 556580 | 6225.8 | 3235.9 | 35.7103 | 0.0357 | 0.7135 | 34.9611 | 0.629 | 0.617 | 0.012 |
| 15 | 2027-03-15 | 4.5 | 52550 | 544.1 | 18.5 | 609130 | 6769.9 | 3541.5 | 35.6289 | 0.0356 | 0.7119 | 34.8814 | 0.6257 | 0.6137 | 0.012 |
| 16 | 2027-03-16 | 4.5 | 52120 | 541.6 | 18.5 | 661250 | 7311.5 | 3844.5 | 35.3374 | 0.0353 | 0.706 | 34.596 | 0.6228 | 0.6109 | 0.0119 |
| 17 | 2027-03-17 | 4.5 | 52190 | 537.8 | 18.4 | 713440 | 7849.3 | 4147.9 | 35.3848 | 0.0354 | 0.707 | 34.6424 | 0.6185 | 0.6066 | 0.0118 |
| 18 | 2027-03-18 | 4.5 | 51560 | 534.7 | 18.5 | 765000 | 8384 | 4447.7 | 34.9577 | 0.035 | 0.6985 | 34.2243 | 0.6149 | 0.6031 | 0.0118 |
| 19 | 2027-03-19 | 4.5 | 51230 | 529.3 | 18.4 | 816230 | 8913.3 | 4745.5 | 34.7339 | 0.0347 | 0.694 | 34.0052 | 0.6087 | 0.5971 | 0.0116 |
| 20 | 2027-03-20 | 4.5 | 51330 | 527.2 | 18.3 | 867560 | 9440.5 | 5044 | 34.8017 | 0.0348 | 0.6953 | 34.0716 | 0.6063 | 0.5947 | 0.0116 |
| 21 | 2027-03-21 | 4.5 | 51320 | 529.3 | 18.4 | 918880 | 9969.8 | 5342.3 | 34.795 | 0.0348 | 0.6952 | 34.065 | 0.6087 | 0.5971 | 0.0116 |
| 22 | 2027-03-22 | 4.5 | 50050 | 525.5 | 18.7 | 968930 | 10495.3 | 5633.3 | 33.9339 | 0.0339 | 0.678 | 33.222 | 0.6043 | 0.5928 | 0.0116 |
| 23 | 2027-03-23 | 4.5 | 50030 | 522.3 | 18.6 | 1018960 | 11017.6 | 5924.2 | 33.9203 | 0.0339 | 0.6777 | 33.2087 | 0.6006 | 0.5892 | 0.0115 |
| 24 | 2027-03-24 | 4.5 | 50090 | 514.5 | 18.3 | 1069050 | 11532.1 | 6215.4 | 33.961 | 0.034 | 0.6785 | 33.2485 | 0.5917 | 0.5804 | 0.0113 |
| 25 | 2027-03-25 | 4.5 | 49720 | 516.5 | 18.5 | 1118770 | 12048.6 | 6504.5 | 33.7102 | 0.0337 | 0.6735 | 33.0029 | 0.594 | 0.5826 | 0.0114 |
| 26 | 2027-03-26 | 4.5 | 49790 | 511.7 | 18.3 | 1168560 | 12560.3 | 6794 | 33.7576 | 0.0338 | 0.6745 | 33.0494 | 0.5885 | 0.5772 | 0.0113 |
| 27 | 2027-03-27 | 4.5 | 49450 | 509.6 | 18.4 | 1218010 | 13069.9 | 7081.5 | 33.5271 | 0.0335 | 0.6699 | 32.8237 | 0.586 | 0.5748 | 0.0112 |
| 28 | 2027-03-28 | 4.5 | 48860 | 508 | 18.5 | 1266870 | 13577.9 | 7365.5 | 33.1271 | 0.0331 | 0.6619 | 32.4321 | 0.5842 | 0.573 | 0.0112 |
| 29 | 2027-03-29 | 4.5 | 49120 | 509.3 | 18.5 | 1315990 | 14087.2 | 7651.1 | 33.3034 | 0.0333 | 0.6654 | 32.6047 | 0.5857 | 0.5745 | 0.0112 |
| 30 | 2027-03-30 | 4.5 | 49140 | 507.2 | 18.4 | 1365130 | 14594.4 | 7936.8 | 33.3169 | 0.0333 | 0.6657 | 32.6179 | 0.5833 | 0.5721 | 0.0112 |
| 31 | 2027-03-31 | 4.5 | 48420 | 505.6 | 18.6 | 1413550 | 15100 | 8218.3 | 32.8288 | 0.0328 | 0.6559 | 32.14 | 0.5814 | 0.5703 | 0.0111 |
| 32 | 2027-04-01 | 4.5 | 47740 | 501.2 | 18.7 | 1461290 | 15601.2 | 8495.9 | 32.3677 | 0.0324 | 0.6467 | 31.6886 | 0.5764 | 0.5654 | 0.011 |
| 33 | 2027-04-02 | 4.5 | 48050 | 498.3 | 18.5 | 1509340 | 16099.5 | 8775.2 | 32.5779 | 0.0326 | 0.6509 | 31.8944 | 0.573 | 0.5621 | 0.011 |
| 34 | 2027-04-03 | 4.5 | 47470 | 497.2 | 18.6 | 1556810 | 16596.7 | 9051.2 | 32.1847 | 0.0322 | 0.643 | 31.5094 | 0.5718 | 0.5608 | 0.0109 |
| 35 | 2027-04-04 | 4.5 | 47350 | 494.3 | 18.6 | 1604160 | 17091 | 9326.5 | 32.1033 | 0.0321 | 0.6414 | 31.4298 | 0.5684 | 0.5576 | 0.0109 |
| 36 | 2027-04-05 | 4.5 | 46890 | 493.9 | 18.7 | 1651050 | 17584.9 | 9599.1 | 31.7914 | 0.0318 | 0.6352 | 31.1244 | 0.568 | 0.5571 | 0.0109 |
| 37 | 2027-04-06 | 4.5 | 46730 | 489.3 | 18.6 | 1697780 | 18074.2 | 9870.8 | 31.6829 | 0.0317 | 0.633 | 31.0182 | 0.5627 | 0.5519 | 0.0108 |
| 38 | 2027-04-07 | 4.5 | 46720 | 486.4 | 18.5 | 1744500 | 18560.6 | 10142.4 | 31.6762 | 0.0317 | 0.6329 | 31.0116 | 0.5594 | 0.5487 | 0.0107 |
| 39 | 2027-04-08 | 4.5 | 45910 | 484.6 | 18.7 | 1790410 | 19045.2 | 10409.4 | 31.127 | 0.0311 | 0.6219 | 30.4739 | 0.5573 | 0.5466 | 0.0107 |
| 40 | 2027-04-09 | 4.5 | 46290 | 485.1 | 18.6 | 1836700 | 19530.3 | 10678.5 | 31.3846 | 0.0314 | 0.6271 | 30.7262 | 0.5579 | 0.5472 | 0.0107 |
| 41 | 2027-04-10 | 4.5 | 45530 | 481.5 | 18.8 | 1882230 | 20011.8 | 10943.2 | 30.8693 | 0.0309 | 0.6168 | 30.2217 | 0.5537 | 0.5431 | 0.0106 |
| 42 | 2027-04-11 | 4.5 | 45700 | 480 | 18.7 | 1927930 | 20491.8 | 11208.9 | 30.9846 | 0.031 | 0.6191 | 30.3345 | 0.552 | 0.5414 | 0.0106 |
| 43 | 2027-04-12 | 4.5 | 45020 | 482.4 | 19 | 1972950 | 20974.2 | 11470.6 | 30.5236 | 0.0305 | 0.6099 | 29.8832 | 0.5548 | 0.5441 | 0.0106 |
| 44 | 2027-04-13 | 4.5 | 44840 | 478.5 | 18.9 | 2017790 | 21452.7 | 11731.3 | 30.4015 | 0.0304 | 0.6074 | 29.7637 | 0.5503 | 0.5397 | 0.0105 |
| 45 | 2027-04-14 | 4.5 | 44950 | 476.6 | 18.8 | 2062740 | 21929.3 | 11992.7 | 30.4761 | 0.0305 | 0.6089 | 29.8367 | 0.5481 | 0.5376 | 0.0105 |
| 46 | 2027-04-15 | 4.5 | 44740 | 479.3 | 19 | 2107480 | 22408.6 | 12252.8 | 30.3337 | 0.0303 | 0.6061 | 29.6973 | 0.5512 | 0.5407 | 0.0105 |
| 47 | 2027-04-16 | 4.5 | 44410 | 471.6 | 18.8 | 2151890 | 22880.2 | 12511 | 30.11 | 0.0301 | 0.6016 | 29.4783 | 0.5423 | 0.532 | 0.0104 |
| 48 | 2027-04-17 | 4.5 | 43860 | 472.6 | 19 | 2195750 | 23352.8 | 12766 | 29.7371 | 0.0297 | 0.5941 | 29.1132 | 0.5435 | 0.5331 | 0.0104 |
| 49 | 2027-04-18 | 4.5 | 44070 | 472.3 | 19 | 2239820 | 23825.1 | 13022.2 | 29.8795 | 0.0299 | 0.597 | 29.2526 | 0.5431 | 0.5328 | 0.0104 |
| 50 | 2027-04-19 | 4.5 | 43850 | 469.1 | 18.9 | 2283670 | 24294.2 | 13277.2 | 29.7303 | 0.0297 | 0.594 | 29.1066 | 0.5395 | 0.5291 | 0.0103 |
| 51 | 2027-04-20 | 4.5 | 43590 | 467.6 | 19 | 2327260 | 24761.8 | 13530.6 | 29.554 | 0.0296 | 0.5905 | 28.934 | 0.5377 | 0.5275 | 0.0103 |
| 52 | 2027-04-21 | 4.5 | 43640 | 466.6 | 18.9 | 2370900 | 25228.4 | 13784.3 | 29.5879 | 0.0296 | 0.5912 | 28.9672 | 0.5366 | 0.5263 | 0.0103 |
| 53 | 2027-04-22 | 4.5 | 43440 | 470.6 | 19.1 | 2414340 | 25699 | 14036.9 | 29.4523 | 0.0295 | 0.5885 | 28.8344 | 0.5412 | 0.5308 | 0.0104 |
| 54 | 2027-04-23 | 4.5 | 43360 | 461.2 | 18.9 | 2457700 | 26160.2 | 14289 | 29.3981 | 0.0294 | 0.5874 | 28.7813 | 0.5304 | 0.5202 | 0.0101 |
| 55 | 2027-04-24 | 4.5 | 43510 | 464.4 | 18.9 | 2501210 | 26624.6 | 14541.9 | 29.4998 | 0.0295 | 0.5894 | 28.8809 | 0.5341 | 0.5238 | 0.0102 |
| 56 | 2027-04-25 | 4.5 | 42650 | 464.5 | 19.2 | 2543860 | 27089.1 | 14789.9 | 28.9167 | 0.0289 | 0.5778 | 28.31 | 0.5342 | 0.524 | 0.0102 |

… (124 more rows and more columns in the original file)

**Sheet: CTD**

| Cast THPT-02 and hydrate stability in the water column |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Columns A to E are the cast of 27 Sep 2025. Pressure in MPa = dbar / 100 + sea-level pressure. |   |   |   |   |   |   |   |   |   |
| Depth (m) | Pressure (dbar) | Temp. (°C) | Salinity (PSU) | O2 (mg/L) | Pressure (MPa abs) | Hydrate limit (°C) | Margin (°C), + = stable | Result | Value |
| 2 | 2 | 28.348 | 35.423 | 6.25 | 0.121 | -26.2103 | -54.5583 | Rows shallower than the stability limit | 313 |
| 4 | 4 | 28.295 | 35.429 | 6.26 | 0.141 | -25.0585 | -53.3535 | Top of hydrate stability in the water column (m) | 626.532 |
| 6 | 6 | 28.294 | 35.439 | 6.28 | 0.161 | -24.051 | -52.345 |   |   |
| 8 | 8.1 | 28.304 | 35.449 | 6.29 | 0.182 | -23.1125 | -51.4165 | Ambient temperature at outlet A, 5 m (°C), mean of 4 and 6 m | 28.2945 |
| 10 | 10.1 | 28.314 | 35.459 | 6.3 | 0.202 | -22.3088 | -50.6228 | Ambient salinity at outlet A, 5 m, mean of 4 and 6 m | 35.434 |
| 12 | 12.1 | 28.341 | 35.472 | 6.32 | 0.222 | -21.5765 | -49.9175 |   |   |
| 14 | 14.1 | 28.354 | 35.484 | 6.32 | 0.242 | -20.9038 | -49.2578 | Ambient temperature at outlet B, 45 m (°C), mean of 44 and 46 m | 28.1935 |
| 16 | 16.1 | 28.35 | 35.501 | 6.3 | 0.262 | -20.2813 | -48.6313 | Ambient salinity at outlet B, 45 m, mean of 44 and 46 m | 36.0065 |
| 18 | 18.1 | 28.345 | 35.53 | 6.29 | 0.282 | -19.7018 | -48.0468 |   |   |
| 20 | 20.2 | 28.349 | 35.556 | 6.3 | 0.303 | -19.1335 | -47.4825 | Bottom temperature, cast THPT-02 (°C) | 4.603 |
| 22 | 22.2 | 28.327 | 35.587 | 6.29 | 0.323 | -18.6256 | -46.9526 |   |   |
| 24 | 24.2 | 28.316 | 35.627 | 6.3 | 0.343 | -18.1463 | -46.4623 |   |   |
| 26 | 26.2 | 28.322 | 35.668 | 6.29 | 0.363 | -17.6926 | -46.0146 |   |   |
| 28 | 28.2 | 28.345 | 35.71 | 6.28 | 0.383 | -17.2617 | -45.6067 |   |   |
| 30 | 30.2 | 28.326 | 35.75 | 6.3 | 0.403 | -16.8514 | -45.1774 |   |   |
| 32 | 32.2 | 28.309 | 35.793 | 6.31 | 0.423 | -16.4597 | -44.7687 |   |   |
| 34 | 34.3 | 28.296 | 35.838 | 6.31 | 0.444 | -16.0668 | -44.3628 |   |   |
| 36 | 36.3 | 28.303 | 35.873 | 6.32 | 0.464 | -15.7084 | -44.0114 |   |   |
| 38 | 38.3 | 28.281 | 35.909 | 6.33 | 0.484 | -15.3641 | -43.6451 |   |   |
| 40 | 40.3 | 28.285 | 35.936 | 6.33 | 0.504 | -15.033 | -43.318 |   |   |
| 42 | 42.3 | 28.241 | 35.964 | 6.29 | 0.524 | -14.714 | -42.955 |   |   |
| 44 | 44.3 | 28.211 | 35.99 | 6.28 | 0.544 | -14.4061 | -42.6171 |   |   |
| 46 | 46.3 | 28.176 | 36.023 | 6.27 | 0.564 | -14.1087 | -42.2847 |   |   |
| 48 | 48.4 | 28.131 | 36.052 | 6.25 | 0.585 | -13.8068 | -41.9378 |   |   |
| 50 | 50.4 | 28.063 | 36.087 | 6.25 | 0.605 | -13.5286 | -41.5916 |   |   |
| 52 | 52.4 | 27.928 | 36.121 | 6.26 | 0.625 | -13.2589 | -41.1869 |   |   |
| 54 | 54.4 | 27.791 | 36.152 | 6.25 | 0.645 | -12.9972 | -40.7882 |   |   |
| 56 | 56.4 | 27.671 | 36.175 | 6.23 | 0.665 | -12.7429 | -40.4139 |   |   |
| 58 | 58.4 | 27.529 | 36.205 | 6.26 | 0.685 | -12.4957 | -40.0247 |   |   |
| 60 | 60.5 | 27.375 | 36.236 | 6.24 | 0.706 | -12.2433 | -39.6183 |   |   |
| 62 | 62.5 | 27.269 | 36.268 | 6.23 | 0.726 | -12.0094 | -39.2784 |   |   |
| 64 | 64.5 | 27.14 | 36.292 | 6.23 | 0.746 | -11.7814 | -38.9214 |   |   |
| 66 | 66.5 | 27.001 | 36.319 | 6.23 | 0.766 | -11.5591 | -38.5601 |   |   |
| 68 | 68.5 | 26.834 | 36.343 | 6.21 | 0.786 | -11.3422 | -38.1762 |   |   |
| 70 | 70.5 | 26.689 | 36.368 | 6.22 | 0.806 | -11.1303 | -37.8193 |   |   |
| 72 | 72.6 | 26.511 | 36.398 | 6.21 | 0.827 | -10.9131 | -37.4241 |   |   |
| 74 | 74.6 | 26.353 | 36.42 | 6.2 | 0.847 | -10.711 | -37.064 |   |   |
| 76 | 76.6 | 26.152 | 36.443 | 6.2 | 0.867 | -10.5133 | -36.6653 |   |   |
| 78 | 78.6 | 25.949 | 36.468 | 6.2 | 0.887 | -10.3198 | -36.2688 |   |   |
| 80 | 80.6 | 25.764 | 36.486 | 6.19 | 0.907 | -10.1303 | -35.8943 |   |   |
| 82 | 82.6 | 25.56 | 36.505 | 6.16 | 0.927 | -9.9448 | -35.5048 |   |   |
| 84 | 84.6 | 25.381 | 36.524 | 6.13 | 0.947 | -9.7629 | -35.1439 |   |   |
| 86 | 86.7 | 25.193 | 36.544 | 6.12 | 0.968 | -9.5757 | -34.7687 |   |   |
| 88 | 88.7 | 24.983 | 36.558 | 6.08 | 0.988 | -9.401 | -34.384 |   |   |
| 90 | 90.7 | 24.795 | 36.578 | 6.06 | 1.008 | -9.2296 | -34.0246 |   |   |
| 92 | 92.7 | 24.6 | 36.602 | 6.02 | 1.028 | -9.0613 | -33.6613 |   |   |
| 94 | 94.7 | 24.433 | 36.614 | 5.98 | 1.048 | -8.896 | -33.329 |   |   |
| 96 | 96.7 | 24.239 | 36.636 | 5.95 | 1.068 | -8.7336 | -32.9726 |   |   |
| 98 | 98.8 | 24.056 | 36.654 | 5.92 | 1.089 | -8.5662 | -32.6222 |   |   |
| 100 | 100.8 | 23.908 | 36.669 | 5.9 | 1.109 | -8.4095 | -32.3175 |   |   |
| 102 | 102.8 | 23.78 | 36.694 | 5.86 | 1.129 | -8.2555 | -32.0355 |   |   |
| 104 | 104.8 | 23.642 | 36.712 | 5.82 | 1.149 | -8.104 | -31.746 |   |   |
| 106 | 106.8 | 23.466 | 36.722 | 5.77 | 1.169 | -7.9549 | -31.4209 |   |   |
| 108 | 108.8 | 23.293 | 36.736 | 5.74 | 1.189 | -7.8082 | -31.1012 |   |   |
| 110 | 110.9 | 23.143 | 36.752 | 5.71 | 1.21 | -7.6566 | -30.7996 |   |   |
| 112 | 112.9 | 22.962 | 36.763 | 5.69 | 1.23 | -7.5145 | -30.4765 |   |   |
| 114 | 114.9 | 22.766 | 36.777 | 5.65 | 1.25 | -7.3745 | -30.1405 |   |   |

… (559 more rows in the original file)

**Sheet: Hydrate**

| Hydrate stability below the seabed |   |   |   |   |   |
|---|---|---|---|---|---|
| Pressure is hydrostatic before the test. Temperature is seabed temperature plus gradient times depth. |   |   |   |   |   |
| Level | Depth (mbsf) | Pressure (MPa) | Temperature (°C) | Hydrate limit (°C) | Margin (°C) |
| Seabed | 0 | 12.6303 | 4.6 | 14.3468 | 9.7468 |
| Top of sand S2 | 262 | 15.2777 | 14.556 | 16.293 | 1.737 |
| Middle of sand S2 | 273 | 15.3888 | 14.974 | 16.3676 | 1.3936 |
| Base of sand S2 | 284 | 15.5 | 15.392 | 16.4418 | 1.0498 |
| BSR (seismic) | 318 | 15.8435 | 16.684 | 16.6679 | -0.0161 |
| Single results | Value | Rows used |   |   | Note |
| Base of hydrate stability from the phase boundary (mbsf) | 317.488 | 64 |   |   | Interpolated in the profile below |
| Difference from BSR (m) | -0.5119 |   |   |   | Small difference supports the gradient and the boundary |
| Hydrate limit at final BHP (°C) | 4.2317 |   |   |   | Sand is far warmer than this, so hydrate breaks down |
| Pressure at which hydrate in mid S2 starts to break down (MPa) | 13.4329 |   |   |   | At in-situ temperature |
| Drawdown needed before breakdown starts, mid S2 (MPa) | 1.9559 |   |   |   |   |
| BHP on day 86, third day of ESP change-out (MPa) | 14.1 |   |   |   | From r3 |
| Vertical distance, slide surface to top of S2 (m) | 221 |   |   |   |   |
| Clay between S2 and BSR (m) | 34 |   |   |   |   |
| Profile for Figure 7.4-1 | Depth (mbsf) | Pressure (MPa) | Temperature (°C) | Hydrate limit (°C) | Margin (°C) |
|   | 0 | 12.6303 | 4.6 | 14.3468 | 9.7468 |
|   | 5 | 12.6809 | 4.79 | 14.3874 | 9.5974 |
|   | 10 | 12.7314 | 4.98 | 14.4278 | 9.4478 |
|   | 15 | 12.7819 | 5.17 | 14.468 | 9.298 |
|   | 20 | 12.8324 | 5.36 | 14.5081 | 9.1481 |
|   | 25 | 12.8829 | 5.55 | 14.5481 | 8.9981 |
|   | 30 | 12.9335 | 5.74 | 14.5879 | 8.8479 |
|   | 35 | 12.984 | 5.93 | 14.6276 | 8.6976 |
|   | 40 | 13.0345 | 6.12 | 14.6671 | 8.5471 |
|   | 45 | 13.085 | 6.31 | 14.7065 | 8.3965 |
|   | 50 | 13.1355 | 6.5 | 14.7458 | 8.2458 |
|   | 55 | 13.1861 | 6.69 | 14.7849 | 8.0949 |
|   | 60 | 13.2366 | 6.88 | 14.8239 | 7.9439 |
|   | 65 | 13.2871 | 7.07 | 14.8627 | 7.7927 |
|   | 70 | 13.3376 | 7.26 | 14.9014 | 7.6414 |
|   | 75 | 13.3882 | 7.45 | 14.94 | 7.49 |
|   | 80 | 13.4387 | 7.64 | 14.9784 | 7.3384 |
|   | 85 | 13.4892 | 7.83 | 15.0167 | 7.1867 |
|   | 90 | 13.5397 | 8.02 | 15.0548 | 7.0348 |
|   | 95 | 13.5902 | 8.21 | 15.0929 | 6.8829 |
|   | 100 | 13.6408 | 8.4 | 15.1308 | 6.7308 |
|   | 105 | 13.6913 | 8.59 | 15.1685 | 6.5785 |
|   | 110 | 13.7418 | 8.78 | 15.2062 | 6.4262 |
|   | 115 | 13.7923 | 8.97 | 15.2437 | 6.2737 |
|   | 120 | 13.8428 | 9.16 | 15.281 | 6.121 |
|   | 125 | 13.8934 | 9.35 | 15.3183 | 5.9683 |
|   | 130 | 13.9439 | 9.54 | 15.3554 | 5.8154 |
|   | 135 | 13.9944 | 9.73 | 15.3924 | 5.6624 |
|   | 140 | 14.0449 | 9.92 | 15.4293 | 5.5093 |
|   | 145 | 14.0955 | 10.11 | 15.4661 | 5.3561 |
|   | 150 | 14.146 | 10.3 | 15.5027 | 5.2027 |
|   | 155 | 14.1965 | 10.49 | 15.5392 | 5.0492 |
|   | 160 | 14.247 | 10.68 | 15.5756 | 4.8956 |
|   | 165 | 14.2975 | 10.87 | 15.6119 | 4.7419 |
|   | 170 | 14.3481 | 11.06 | 15.648 | 4.588 |
|   | 175 | 14.3986 | 11.25 | 15.6841 | 4.4341 |
|   | 180 | 14.4491 | 11.44 | 15.72 | 4.28 |
|   | 185 | 14.4996 | 11.63 | 15.7558 | 4.1258 |
|   | 190 | 14.5501 | 11.82 | 15.7915 | 3.9715 |
|   | 195 | 14.6007 | 12.01 | 15.827 | 3.817 |
|   | 200 | 14.6512 | 12.2 | 15.8625 | 3.6625 |
|   | 205 | 14.7017 | 12.39 | 15.8978 | 3.5078 |

… (39 more rows in the original file)

**Sheet: GHG**

| Greenhouse gas emissions, whole test |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Rev C = degasser off-gas to cold vent. Tie-in = degasser off-gas to flare header. GWP100 unless stated. |   |   |   |   |   |   |
| Item | Rev C, base | Rev C, high | Tie-in, base | Tie-in, high | Unit | How |
| Free gas to gas line | 4593430 | 6884350 | 4593430 | 6884350 | Sm3 | Sum of Qg |
| Water to water line | 60241.1 | 77066.4 | 60241.1 | 77066.4 | m3 | Sum of Qw |
| Methane in gas line | 3114.35 | 4667.59 | 3114.35 | 4667.59 | t | Volume x density |
| Methane in water line at separator | 69.2773 | 88.6264 | 69.2773 | 88.6264 | t | Not in Qg, so added |
| Total methane brought up | 3183.62 | 4756.22 | 3183.62 | 4756.22 | t |   |
| Methane to air, by route |   |   |   |   |   |   |
| Flare slip (gas line gas not burned) | 62.2246 | 93.2584 | 62.2246 | 93.2584 | t | (Gas line - fugitive) x 2% |
| Degasser off-gas reaching air | 67.952 | 86.9309 | 1.359 | 1.7386 | t | Rev C: all vented. Tie-in: 2% slips through flare |
| Fugitive losses, valves and seals | 3.1143 | 4.6676 | 3.1143 | 4.6676 | t | 0.1% of gas line throughput |
| Left in discharged water, counted to air | 1.3253 | 1.6955 | 1.3253 | 1.6955 | t | Chapter 5 Table 5-7 convention |
| Total methane to air | 134.616 | 186.552 | 68.0233 | 101.36 | t |   |
| Methane burned | 3049.01 | 4569.66 | 3115.6 | 4654.86 | t | Total less methane to air |
| Share of all methane that is burned | 0.9577 | 0.9608 | 0.9786 | 0.9787 | - |   |
| Degasser share of methane to air | 0.5048 | 0.466 | 0.02 | 0.0172 | - |   |
| CO2 equivalent |   |   |   |   |   |   |
| CO2 from burned methane | 8363.42 | 12534.6 | 8546.09 | 12768.3 | t CO2 |   |
| Flare slip (methane) | 1854.29 | 2779.1 | 1854.29 | 2779.1 | t CO2e | x GWP100 |
| Degasser off-gas (methane) | 2024.97 | 2590.54 | 40.4994 | 51.8108 | t CO2e | x GWP100 |
| Fugitive losses (methane) | 92.8075 | 139.094 | 92.8075 | 139.094 | t CO2e | x GWP100 |
| Discharged water (methane) | 39.4941 | 50.5247 | 39.4941 | 50.5247 | t CO2e | x GWP100 |
| All methane to air | 4011.56 | 5559.26 | 2027.09 | 3020.53 | t CO2e |   |
| Total, GWP100 | 12375 | 18093.8 | 10573.2 | 15788.8 | t CO2e | Used for rating |
| Total, GWP20 (sensitivity only) | 19469.3 | 27925.2 | 14158 | 21130.5 | t CO2e | Not used for rating |
| Share of total that is CO2 from burning | 0.6758 | 0.6928 | 0.8083 | 0.8087 | - |   |
| Magnitude | Low | Low | Low | Low |   | Table 5-2 |
| Significance | Moderate | Moderate | Moderate | Moderate |   | Table 5-3, climate = High |
| What the tie-in changes | Base | High |   |   | Unit | How |
| Methane kept out of air | 66.5929 | 85.1923 |   |   | t |   |
| Share of Rev C methane | 0.4947 | 0.4567 |   |   | - |   |
| Extra CO2 from burning it | 182.664 | 233.682 |   |   | t CO2 |   |
| Net saving, GWP100 | 1801.8 | 2305.05 |   |   | t CO2e |   |
| Share of Rev C total | 0.1456 | 0.1274 |   |   | - |   |
| Net saving, GWP20 | 5311.25 | 6794.68 |   |   | t CO2e |   |
| Cost per tonne CO2e saved, GWP100 | 188.7 | 147.502 |   |   | USD/t | No cost limit is set in Chapter 5 |
| Cost per tonne CO2e saved, GWP20 | 64.015 | 50.0391 |   |   | USD/t | Sensitivity |
| Sensitivities | Base | High |   |   | Unit | How |
| Rise in Rev C total per 1 point fall in flare efficiency | 841.806 | 1261.65 |   |   | t CO2e |   |
| Flare efficiency at which Rev C reaches Medium | 0.83 | 0.9253 |   |   | - | Solves total = 25,000 t |
| Flare efficiency at which tie-in design reaches Medium | 0.8123 | 0.9083 |   |   | - | Flare feed includes degasser gas |
| Extra dissolved methane while BHP is above 4.5 MPa, upper bound | 2.7884 | 3.5618 |   |   | t | Dissolved methane scaled linearly with BHP |
| Same, as CO2e if vented | 83.0937 | 106.142 |   |   | t CO2e |   |
| Average methane vented per day, Rev C degasser | 0.3905 | 0.4996 |   |   | t/d | Off-gas / flowing days |
| Average CO2e per flowing day, tie-in design | 60.7654 | 90.7402 |   |   | t CO2e/d |   |
| Methane still tied to the water after tie-in (flare slip of off-gas + discharge) | 2.6843 | 3.4341 |   |   | t | Most that reinjection could save |
| Same, as CO2e | 79.9934 | 102.335 |   |   | t CO2e |   |
| High case gas / base case gas | 1.4987 | 1.4987 |   |   | - |   |
| Flowing days | 174 | 174 |   |   | d |   |

**Sheet: Water**

| Produced water discharge |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Outlet A = existing line, 5 m. Outlet B = 45 m caisson, four-port diffuser. C = Ca + (C0 - Ca)/D, where D is total dilution. Slack = 10th percentile current. |   |   |   |   |   |   |   |
| 1 Discharge before dilution | Base | High |   |   |   |   | How |
| Water volume, whole test (m3) | 60241.1 | 77066.4 |   |   |   |   |   |
| Highest daily rate (m3/d) | 443.2 | 561 |   |   |   |   | Below pump capacity of 600 m3/d used in the dilution runs |
| Lowest salinity (g/kg) | 20.3 | 18.2 |   |   |   |   | Worst day for the salinity criterion |
| Highest salinity (g/kg) | 26.2 | 25 |   |   |   |   | Least fresh hydrate water, so highest ammonia |
| Day of highest salinity | 1 | 2 |   |   |   |   |   |
| Mean salinity, volume-weighted (g/kg) | 21.6209 | 19.5853 |   |   |   |   |   |
| Share of formation water, mean | 0.6454 | 0.5846 |   |   |   |   | Produced salinity / S2 salinity |
| Share from hydrate, check by volume | 0.3547 | 0.4155 |   |   |   |   | Hydrate volume x 0.80 / water volume. Should equal 1 - row above |
| Total ammonia, highest day (mmol/L) | 11.7313 | 11.194 |   |   |   |   | S2 mean x formation water share |
| Total ammonia, mean (mmol/L) | 9.681 | 8.7695 |   |   |   |   |   |
| Un-ionised ammonia before dilution, highest day (mg/L NH3) | 12.9868 | 12.392 |   |   |   |   | At site pH, 6.5% un-ionised |
| Un-ionised ammonia before dilution, mean (mg/L NH3) | 10.717 | 9.708 |   |   |   |   |   |
| Times the criterion, highest day | 371.051 | 354.056 |   |   |   |   |   |
| Dissolved methane (mg/L) | 22 | 22 |   |   |   |   | After the degasser |
| Dissolved methane (nmol/L) | 1,371,314.59 | 1,371,314.59 |   |   |   |   |   |
| Oxygen needed to oxidise the methane (mg/L) | 87.7586 | 87.7586 |   |   |   |   | CH4 + 2 O2. Discharge itself assumed to hold no oxygen |
| Oxygen needed to oxidise the ammonia (mg/L) | 750.759 | 716.373 |   |   |   |   | NH4 + 2 O2. Counted at 500 m and beyond only |
| Total ammonia discharged, whole test (t NH3) | 9.9324 | 11.5102 |   |   |   |   |   |
| 2 Ambient seawater | Outlet A | Outlet B |   |   |   |   | How |
| Temperature (°C) | 28.2945 | 28.1935 |   |   |   |   | CTD |
| Salinity (g/kg) | 35.434 | 36.0065 |   |   |   |   | CTD |
| Dissolved oxygen (mg/L) | 6.28 | 6.28 |   |   |   |   | Bottles |
| Un-ionised ammonia (mg/L NH3) | 0.0002 | 0.0003 |   |   |   |   | Bottles |
| Dissolved methane (nmol/L) | 2.6 | 3.4 |   |   |   |   | Bottles |
| 3 Dilution needed to meet each criterion | A, base | A, high | B, base | B, high |   |   | How |
| Un-ionised ammonia, highest day | 373.406 | 356.303 | 374.596 | 357.438 |   |   |   |
| Salinity, lowest-salinity day | 8.5421 | 9.7274 | 8.7243 | 9.8907 |   |   |   |
| Temperature | 2.0982 | 2.0982 | 2.0645 | 2.0645 |   |   |   |
| Dissolved oxygen, methane oxidation counted | 73.4677 | 73.4677 | 73.4677 | 73.4677 |   |   |   |
| Governing dilution (highest of the four) | 373.406 | 356.303 | 374.596 | 357.438 |   |   | Un-ionised ammonia governs |
| Un-ionised ammonia, mean concentration | 308.143 | 279.131 | 309.123 | 280.019 |   |   | Shows the result does not depend on day 1 |
| 4 Distance at which criteria are met, and rating | A, base | A, high | B, base | B, high |   |   | How: log-log interpolation. 25 means 25 m or less |
| Slack current: un-ionised ammonia (m) | 162.765 | 156.433 | 46.0918 | 44.1849 |   |   |   |
| Slack current: dissolved oxygen (m) | 43.0793 | 43.0793 | 25 | 25 |   |   |   |
| Slack current: salinity and temperature (m) | 25 | 25 | 25 | 25 |   |   |   |
| Slack current: all criteria (m) | 162.765 | 156.433 | 46.0918 | 44.1849 |   |   | Used for rating |
| Magnitude, slack current | Medium | Medium | Low | Low |   |   | Table 5-2 |
| Significance | Moderate | Moderate | Minor | Minor |   |   | Table 5-3, surface water = Medium |
| Median current: all criteria (m) | 54.4562 | 52.7206 | 25 | 25 |   |   | Reported beside the rating |
| Median current: un-ionised ammonia (m) | 54.4562 | 52.7206 | 25 | 25 |   |   |   |
| Median current: dissolved oxygen (m) | 25 | 25 | 25 | 25 |   |   |   |
| Median current: salinity and temperature (m) | 25 | 25 | 25 | 25 |   |   |   |
| Magnitude, median current | Low | Low | Negligible | Negligible |   |   | For information |
| Slack current, mean concentration: all criteria (m) | 138.34 | 127.234 | 38.7646 | 35.4596 |   |   | Sensitivity |
| Slack current, dilution 50% lower: all criteria (m) | 289.299 | 278.851 | 95.7496 | 91.0316 |   |   | Sensitivity, lower end of model error |
| Magnitude, dilution 50% lower | Medium | Medium | Low | Low |   |   | Sensitivity |
| Slack current, highest S2 ammonia with no hydrate water (m) | 203.791 | 203.791 | 60.3969 | 60.3969 |   |   | Bounding sensitivity |
| Times the criterion at 100 m, slack current, highest day | 1.7732 | 1.6923 | 0.4852 | 0.4634 |   |   |   |
| Times the criterion at 100 m, slack current, mean | 1.4644 | 1.3271 | 0.402 | 0.3651 |   |   |   |
| 5a Un-ionised ammonia, base, highest day (mg/L NH3) | A slack | A median | A fast | B slack | B median | B fast |   |
| 25 m | 0.342 | 0.1001 | 0.0543 | 0.0687 | 0.0235 | 0.0136 |   |
| 50 m | 0.1478 | 0.0396 | 0.0222 | 0.032 | 0.0108 | 0.0064 |   |
| 100 m | 0.0621 | 0.0147 | 0.0083 | 0.017 | 0.0048 | 0.003 |   |
| 250 m | 0.0212 | 0.005 | 0.003 | 0.0065 | 0.002 | 0.0013 |   |
| 500 m | 0.0089 | 0.0023 | 0.0014 | 0.0031 | 0.0011 | 0.0008 |   |
| 1000 m | 0.0038 | 0.0011 | 0.0007 | 0.0016 | 0.0007 | 0.0005 |   |
| 5b Dissolved oxygen, base (mg/L); ammonia oxidation counted from 500 m | A slack | A median | A fast | B slack | B median | B fast |   |

… (46 more rows in the original file)

**Sheet: Seabed**

| Seabed settlement, gas migration and distances |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Settlement is interpolated linearly between r3 distances. Beyond 1,500 m the 1,500 m value is used as an upper bound. |   |   |   |   |   |   |   |   |   |   |
| Receptor or feature | Distance from well (m) | Bearing (°) | Settlement base (cm) | Settlement high (cm) | Slope change base (°) | Slope change high (°) | Sensitivity | Magnitude base | Magnitude high | Significance |
| F-01 fault (not a receptor; for reference) | 409.766 | 117.941 | 1.2221 | 1.7607 | 0.0028 | 0.0041 |   |   |   |   |
| SM-01 seep mound A | 639.707 | 62.0329 | 0.4307 | 0.621 | 0.0014 | 0.002 | High | Negligible | Negligible | Negligible |
| GC-01 gas chimney (for reference) | 690.383 | 60.0184 | 0.3544 | 0.5108 | 0.0009 | 0.0012 |   |   |   |   |
| SM-02 seep mound B | 1465.03 | 48.0157 | 0.0442 | 0.0656 | 0.0001 | 0.0001 | High | Negligible | Negligible | Negligible |
| CC-01 carbonate ridge, coral | 1179.92 | 338 | 0.0868 | 0.1252 | 0.0001 | 0.0002 | High | Negligible | Negligible | Negligible |
| CC-02 carbonate blocks, octocorals | 1920.03 | 304.99 | 0.04 | 0.06 | 0.0001 | 0.0001 | High | Negligible | Negligible | Negligible |
| MV-01 mud volcano (for reference) | 3240.15 | 20.9969 | 0.04 | 0.06 | 0.0001 | 0.0001 |   |   |   |   |
| CB-01 fibre-optic cable | 2410.4 | 197.007 | 0.04 | 0.06 | 0.0001 | 0.0001 | Medium | Negligible | Negligible | Negligible |
| PA-01 National Natural Park boundary | 38600.4 | 118 |   |   |   |   |   |   |   |   |
| Soft seabed fauna at the well | 0 |   | 7.1 | 10.2 | 0.0128 | 0.0181 | Low | Medium | Medium | Minor |
| Distance to settlement contours | Base | High | Unit | How |   |   |   |   |   |   |
| Distance at which settlement falls to 5 cm | 140.138 | 213.889 | m | Linear interpolation |   |   |   |   |   |   |
| Distance at which settlement falls to 1 cm | 455.102 | 533.6 | m | Linear interpolation |   |   |   |   |   |   |
| Gas migration | Base | High | Unit | How |   |   | Gradient table: from (m) | Gradient base (cm/m) | Gradient high (cm/m) |   |
| Hydrate broken down by day 180 (m3) | 26706 | 40025.3 | m3 | CPE-THPT-RES-014 r3 |   |   | 0 | 0.0036 | 0.0052 |   |
| Radius of dissociated zone | 46.0699 | 56.4001 | m | Cylinder: volume / (pi x net sand x porosity x saturation) |   |   | 25 | 0.01 | 0.0144 |   |
| Well to fault F-01, mapped at seabed | 409.766 | 409.766 | m |   |   |   | 50 | 0.0156 | 0.0224 |   |
| Edge of dissociated zone to F-01 | 363.696 | 353.366 | m |   |   |   | 75 | 0.0196 | 0.0284 |   |
| Edge of dissociated zone to chimney GC-01 | 644.313 | 633.983 | m |   |   |   | 100 | 0.0219 | 0.0314 |   |
| Pressure front radius | 290 | 345 | m | &gt;0.1 MPa drawdown |   |   | 137 | 0.0223 | 0.0315 |   |
| Pressure front stops short of F-01 by | 119.766 | 64.7658 | m |   |   |   | 150 | 0.021 | 0.0304 |   |
| Pressure front stops short of SM-01 by | 349.707 | 294.707 | m |   |   |   | 200 | 0.0176 | 0.0252 |   |
| Magnitude | Negligible | Negligible |   | Table 5-2 |   |   | 250 | 0.0138 | 0.0196 |   |
| Significance | Negligible | Negligible |   | Receptor: chemosynthetic communities = High |   |   | 300 | 0.0089 | 0.0128 |   |
| Radius if only one third of the hydrate in the zone breaks down | 79.7954 | 97.6879 | m | Sensitivity: patchy breakdown |   |   | 400 | 0.0049 | 0.0071 |   |
| Edge to F-01 in that case | 329.97 | 312.078 | m |   |   |   | 500 | 0.0025 | 0.0036 |   |
| SM-01 to the line of F-01, trend at right angles to the well-fault line | 51.1951 | 51.1951 | m | Trend about 028 degrees, consistent with NNE in the baseline table |   |   | 640 | 0.0015 | 0.0022 |   |
|   |   |   |   |   |   |   | 700 | 0.001 | 0.0015 |   |
|   |   |   |   |   |   |   | 800 | 0.0006 | 0.0008 |   |
|   |   |   |   |   |   |   | 1000 | 0.0002 | 0.0004 |   |
|   |   |   |   |   |   |   | 1250 | 0.0001 | 0.0002 |   |
| Fault dip sensitivity: F-01 dipping toward the well | Shift at S2 (m) | Fault to well at S2 (m) | Edge distance base (m) | Edge distance high (m) | Magnitude base | Magnitude high | Significance base | Significance high |   |   |
| Dip 50° | 229.074 | 180.692 | 134.622 | 124.291 | Low | Low | Moderate | Moderate |   |   |
| Dip 60° | 157.617 | 252.149 | 206.079 | 195.749 | Low | Low | Moderate | Moderate |   |   |
| Dip 70° | 99.3639 | 310.402 | 264.332 | 254.002 | Negligible | Low | Negligible | Moderate |   |   |
| Dip 80° | 48.1373 | 361.628 | 315.559 | 305.228 | Negligible | Negligible | Negligible | Negligible |   |   |
| Dip 90° | 0 | 409.766 | 363.696 | 353.366 | Negligible | Negligible | Negligible | Negligible |   |   |
| Lowest dip toward the well that keeps the Negligible rating (°) | 67.3898 | 76.654 | Base in column B, high in column C. The inputs do not state the dip. |   |   |   |   |   |   |   |
| Action levels for M-10 (high case at station, rounded up) | Station (m) | High case (cm) | Action level (cm) |   |   |   |   |   |   |   |
| Station at 50 m | 50 | 9.71 | 10 |   |   |   |   |   |   |   |
| Station at 150 m | 150 | 6.87 | 7 |   |   |   |   |   |   |   |
| Station at 400 m | 400 | 1.83 | 2 |   |   |   |   |   |   |   |
| Station at 650 m | 650 | 0.5983 | 1 |   |   |   |   |   |   |   |

**Sheet: Unplanned**

| Unplanned releases A1 to A3 |   |   |   |   |
|---|---|---|---|---|
| One event each. Severity from Table 5-2, likelihood from Table 5-4, risk from Table 5-5. |   |   |   |   |
| A1 Flare flame-out | Base | High | Unit | How |
| Peak gas rate | 36320 | 54930 | Sm3/d | Highest day in r3 |
| Methane released in one event, Rev C | 12.3125 | 18.6213 | t | Peak rate x 12 h, none burned |
| CO2e of one event, Rev C | 366.912 | 554.914 | t CO2e |   |
| Degasser methane also released if tied into the flare | 0.25 | 0.3164 | t | Peak water rate x 12 h |
| CO2e of one event, with tie-in | 374.361 | 564.343 | t CO2e |   |
| Severity | Negligible | Negligible |   | Climate, with tie-in |
| Likelihood | Likely | Likely |   |   |
| Risk | Low | Low |   |   |
| Both expected events together, with tie-in | 748.722 | 1128.69 | t CO2e | For information; the method rates one event |
| Planned total plus both events, with tie-in (upper bound) | 11321.9 | 16917.5 | t CO2e | CO2 not formed is not deducted |
| Magnitude of that total | Low | Low |   |   |
| A2 Gas line parts near the surface | Value |   | Unit | How |
| Line volume | 12.1752 |   | m3 |   |
| Methane in line | 387.206 |   | kg | n = PV/ZRT, all released |
| CO2e | 11.5387 |   | t CO2e |   |
| Severity | Negligible |   |   | Climate |
| Likelihood | Unlikely |   |   |   |
| Risk | Low |   |   |   |
| A3 Wellhead or casing seal fails after shut-in | Value |   | Unit | How |
| Methane released at seabed | 18.0348 |   | t | Flow x days x density |
| Share of one year of natural seep flux | 0.4008 |   | - | Seep flux 45 t/yr, three flares |
| Severity | Low |   |   | Methane to deep water column |
| Likelihood | Rare |   |   |   |
| Risk | Low |   |   |   |
| Sensitivity: share if natural flux is three times lower | 1.2023 |   | - |   |
| Severity in that case | Medium |   |   |   |
| Risk in that case | Low |   |   |   |
| Risk if likelihood were also one class higher | Medium |   |   | Frequency is just below the 0.0001 limit |
| CO2e if all of it reached the air | 537.437 |   | t CO2e | Not expected; bubbles dissolve below the top of stability |
| Release depth below top of hydrate stability | 613.468 |   | m |   |

… (2 more sheets in the original file: Trace, Checks)

## 4471-EIA\_S7.4\_Methane\_produced\_water\_seabed.docx

[Open the file](output/4471-EIA_S7.4_Methane_produced_water_seabed.docx) · Word document, 786 KB

#### 7.4 Methane, produced water and seabed

Tierrabomba Hydrate Production Test (THPT) EIA, Chapter 7. Project 4471. Client: Caribe Profundo Energía S.A.S. (CPE). **Draft for technical review, May 2026.** Calculations: 4471-EIA_S7.4_calculation_workbook.xlsx.

##### 7.4.1 Scope and pathways

CPE plans to produce gas for 180 days from a sand that holds methane hydrate, an ice-like solid made of water and methane. The sand lies 262 to 284 m below the seafloor (mbsf), in 1,240 m of water. A pump lowers the pressure in the well. The hydrate then breaks down, and gas and water flow to the vessel. No gas is exported. This section assesses four pathways:

- Methane and carbon dioxide (CO₂) reach the air from the flare, the degasser, small leaks and the discharged water. The degasser is the tank that removes dissolved methane from the produced water.

- Produced water is discharged near the sea surface.

- The seabed settles as the sand loses pressure, and gas could move through the sediment.

- Three accidental releases, A1 to A3, were passed on by the hazard identification (HAZID) workshop of 9 April 2026.

Vessel exhaust is in Section 7.2, drill cuttings and anchoring in 7.3, noise in 7.5 and cumulative impacts in Chapter 8.

The method is Chapter 5 (4471-EIA-V1-CH5 Rev 2). The design is the Basis of Design (CPE-THPT-BOD-001 Rev C), called “Rev C” below. Production rates are from forecast CPE-THPT-RES-014 r3. Its base case sets every rating. Its high case is reported alongside, and it does not raise any rating.

Two design points were open at Rev C. Table 7.4-1 gives the answers; Sections 7.4.3 and 7.4.4 give the reasoning.

Table 7.4-1 Answers to the two open design points (base case; high case in brackets)

| **Question**                                    | **Answer**                                                   | **What it changes**                                                                                                                                                                                                                                                                                                                                          | **Cost and time**    |
|-------------------------------------------------|--------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------|
| Does the degasser gas go to the flare?          | **Yes.** Connect it to the flare header before mobilisation. | Methane to air falls from 135 to 68.0 t (187 to 101 t). Total greenhouse gas falls from 12,400 to 10,600 t CO₂e (18,100 to 15,800 t). **The rating does not change: Moderate with or without it.** It is needed because a Moderate impact must be as low as reasonably practicable, and leaving out a practicable measure of this size would fail that test. | USD 340,000; 5 weeks |
| Does the water outlet move to the 45 m caisson? | **Yes.** Fit the caisson and diffuser before mobilisation.   | In slack current, all water quality criteria are met 46.1 m from the outlet instead of 163 m (44.2 instead of 156 m). **The rating falls from Moderate to Minor.**                                                                                                                                                                                           | USD 610,000; 8 weeks |

##### 7.4.2 Baseline

###### Hydrate stability

Hydrate is stable only at high pressure and low temperature. Figure 7.4-1 compares the site with the stability limit given in Rev C. In the sea, hydrate can exist below about 627 m. In the sediment it can exist down to 317 mbsf. The bottom-simulating reflector (BSR), a seismic echo that marks the base of hydrate, is at 318 mbsf. Calculation and seismic data therefore agree.

The middle of sand S2 is at 15.4 MPa and 15.0 °C, only 1.39 °C inside the limit. Hydrate there starts to break down when the pressure falls to 13.4 MPa. The test lowers it to 4.5 MPa. Two points follow for this section:

- Breakdown depends on the pump. If the pump stops, water refills the well and the pressure returns. In the forecast, well pressure is back to 14.1 MPa on the third day of the pump change-out, above the 13.4 MPa needed to keep hydrate stable.

- All of the sediment above S2 is cold enough for hydrate once pressure is normal. Gas moving up through it would tend to freeze back into hydrate.

(picture: Two plots. Left: water and sediment temperature against depth with the hydrate stability limit; hydrate is stable between 627 m water depth and about 317 m below seafloor, and sand S2 lies just inside the base. Right: pressure in S2 falls from 15.4 to 4.5 MPa, crossing the limit at 13.4 MPa.)

Figure 7.4-1 Hydrate stability at the THPT site. Left: temperature with depth and the stability limit. Right: pressure in sand S2 during the test.

###### Water column, seeps and receptors

The surface water is warm and poor in nutrients. At 5 m it is 28.3 °C with a salinity of 35.4 g/kg and 6.28 mg/L of oxygen. Total ammonia is 0.2 µmol/L. Dissolved methane rises from 2.6 nmol/L at 5 m to 22.4 nmol/L near the seabed (cast THPT-02, 27 September 2025).

The study area already leaks methane. Three natural gas plumes release about 45 t a year in total, uncertain by a factor of two to three either way. The highest was seen to rise to 655 m below the surface, just below the top of hydrate stability.

Table 7.4-2 Receptors and features used in the assessment

| **Feature**               | **Type**                                                                           | **From the well**       | **Sensitivity**                                     |
|---------------------------|------------------------------------------------------------------------------------|-------------------------|-----------------------------------------------------|
| F-01                      | Fault, nearest point mapped at the seabed; cuts S2; no bubbles on three passes     | 410 m ESE               | Possible gas route, not a receptor                  |
| SM-01                     | Seep mound with live mussels and tubeworms (chemosynthetic: they live on seep gas) | 640 m ENE               | High                                                |
| GC-01                     | Gas chimney (a column of gassy sediment) beneath SM-01                             | 690 m ENE               | Possible gas route, not a receptor                  |
| SM-02                     | Seep mound with scattered tubeworms                                                | 1,470 m NE              | High                                                |
| CC-01, CC-02              | Cold-water coral on carbonate                                                      | 1,180 m NNW; 1,920 m NW | High                                                |
| CB-01                     | Fibre-optic cable in service                                                       | 2,410 m SSW             | Medium                                              |
| Soft seabed fauna         | Mud around the well; widespread habitat                                            | At the well             | Low                                                 |
| Surface water, 0 to 100 m | Plankton; turtles and tuna larvae in season                                        | At the outlet           | Medium                                              |
| Deep water, below 600 m   | Large volume; natural methane present                                              | At the well             | Low                                                 |
| Climate                   | By convention in Chapter 5                                                         | Global                  | High                                                |
| PA-01                     | Corales del Rosario y San Bernardo National Natural Park, nearest boundary         | 38,600 m ESE            | Reference only: beyond every effect calculated here |

Sensitivity from Chapter 5, Table 5-1. Distances from 4471_SN-7_baseline_tables.

(picture: Left: map of the well with a 46 m zone of broken-down hydrate, a 290 m pressure front, fault F-01 at 410 m, seep mound SM-01 at 640 m, coral ridge CC-01 at 1,180 m and seep mound SM-02 at 1,470 m. Right: settlement falls from 7.1 cm at the well to below 1 cm at about 455 m in the base case.)

Figure 7.4-2 Features near the well (left) and seabed settlement with distance (right) on day 180. Receptor markers are for the base case.

##### 7.4.3 Greenhouse gas emissions

###### Where the methane goes

The forecast gives 4,590,000 standard cubic metres (Sm³, at 15 °C) of free gas in the base case (6,880,000 Sm³ in the high case). It leaves out methane that travels dissolved in the produced water, so that is added here: 69.3 t, or 88.6 t in the high case. This is a small share of the 3,180 t brought up. It matters because Rev C sends almost all of it to a vent without burning it.

The flare burns 98% of the gas it receives, so 95.8% of all the methane becomes CO₂. The rest reaches the air as methane, which warms the climate 29.8 times as much as the same mass of CO₂ over 100 years (GWP100). The degasser vent is the largest single source, at 50.5% of the methane released (Figure 7.4-3). Results are in tonnes of CO₂ equivalent (t CO₂e).

(picture: Flow diagram: of about 3,180 t of methane brought up in the base case, 3,050 t is burned in the flare; 62.2 t passes the flare unburned, 68.0 t leaves by the degasser vent, 3.11 t leaks and 1.33 t stays in the water. Bars: methane to air falls from 135 to 68.0 t in the base case and from 187 to 101 t in the high case with the tie-in.)

Figure 7.4-3 Where the methane goes over the whole test, and what connecting the degasser to the flare (“tie-in”) changes.

Table 7.4-3 Greenhouse gas emissions, whole test

| **Item**                                     | **Rev C, base** | **Rev C, high** | **With tie-in, base** | **With tie-in, high** |
|----------------------------------------------|-----------------|-----------------|-----------------------|-----------------------|
| Methane: unburned in the flare (t)           | 62.2            | 93.3            | 62.2                  | 93.3                  |
| Methane: degasser gas (t)                    | 68.0            | 86.9            | 1.36                  | 1.74                  |
| Methane: leaks from valves and seals (t)     | 3.11            | 4.67            | 3.11                  | 4.67                  |
| Methane: left in discharged water (t)        | 1.33            | 1.70            | 1.33                  | 1.70                  |
| **All methane to air (t)**                   | **135**         | **187**         | **68.0**              | **101**               |
| CO₂ from burned methane (t)                  | 8,360           | 12,500          | 8,550                 | 12,800                |
| All methane to air (t CO₂e)                  | 4,010           | 5,560           | 2,030                 | 3,020                 |
| **Total, GWP100 (t CO₂e)**                   | **12,400**      | **18,100**      | **10,600**            | **15,800**            |
| Total, GWP20, sensitivity only (t CO₂e)      | 19,500          | 27,900          | 14,200                | 21,100                |
| Magnitude                                    | Low             | Low             | Low                   | Low                   |
| **Significance (climate: High sensitivity)** | **Moderate**    | **Moderate**    | **Moderate**          | **Moderate**          |

GWP20 is the warming effect over 20 years. Totals may differ from the sum of rounded values. Methane left in discharged water is counted as reaching the air (Chapter 5, Table 5-7).

All four totals fall in the Low magnitude class (1,000 to 25,000 t CO₂e). With High sensitivity, the impact on climate is **Moderate** at Rev C and stays **Moderate** with the tie-in.

###### Design point 1: degasser gas to the flare

**The degasser gas needs to go to the flare.** The tie-in keeps 66.6 t of methane out of the air (49.5% of the Rev C methane) and adds 183 t of CO₂ from burning it. The net saving is 1,800 t CO₂e, or 14.6% of the Rev C total. In the high case it is 2,310 t. CPE has confirmed that the flare burns 98% of the combined stream.

The saving costs USD 189 per t CO₂e in the base case and USD 148 in the high case. Chapter 5 sets no cost limit, and this section does not argue that the measure is cheap per tonne. The argument is that it removes the largest single source of methane with a small blower, takes 5 weeks and can be ready before mobilisation.

###### Is the remaining impact as low as reasonably practicable (ALARP)?

Moderate impacts are acceptable only if no further reasonable measure is left. Table 7.4-4 lists what was considered.

Table 7.4-4 Options to reduce greenhouse gas emissions

| **Option**                             | **Effect**                                                                     | **Decision and reason**                                                                                                   |
|----------------------------------------|--------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------|
| Degasser gas to the flare              | Saves 1,800 t CO₂e                                                             | **Adopt (M-1).** Practicable before mobilisation.                                                                         |
| Keep the flare lit and measure the gas | Each 1-point fall in flare efficiency adds 842 t CO₂e (base) or 1,260 t (high) | **Adopt (M-3, M-4).** Flare performance is the factor that matters most.                                                  |
| Use the gas as vessel fuel             | Would use some of the gas instead of flaring it                                | **Reject.** The generators burn diesel only. Conversion takes about 11 months, so it would miss the March 2027 start.     |
| Reinject the produced water            | After the tie-in, saves at most 2.68 t of methane (80.0 t CO₂e)                | **Reject.** Needs a second well at about USD 38,000,000. Cost is out of proportion to the gain.                           |
| Strip more methane from the water      | Saves at most 39.5 t CO₂e                                                      | **Reject.** Negligible gain.                                                                                              |
| Shorten the test                       | Saves about 60.8 t CO₂e for each day not produced                              | **Reject.** The test must show whether the sand can hold a stable gas rate for long enough. CPE has set this at 180 days. |

With M-1, M-3 and M-4 in place, 80.8% of the remaining impact is CO₂ from burning the produced gas. While gas is produced and cannot be exported or used on board, burning it is the least harmful way to dispose of it. On this basis the residual impact, **Moderate**, is ALARP.

This conclusion depends on the flare. In the high case, the total would reach the Medium class, and the impact would become Major, if flare efficiency averaged below 92.5% at Rev C or 90.8% with the tie-in. In the base case the figures are 83.0% and 81.2%.

##### 7.4.4 Produced water discharge

###### What is discharged

The test produces 60,200 m³ of water in the base case and 77,100 m³ in the high case. The highest daily rates are 443 and 561 m³/d, below the pump capacity of 600 m³/d used in the dilution model. On average 64.5% of the water is formation water, and the rest is fresh water released by the hydrate. No chemicals are added. No oil hydrocarbons were detected in the formation water.

The substance of concern is ammonia, which occurs naturally in this formation water at 15.0 mmol/L. Part of it is in the un-ionised form (NH₃), which is the form most toxic to marine life. Fresh water from the hydrate dilutes it, so the discharge is strongest on the day with the highest salinity. That is day 1 in the base case, with 11.7 mmol/L of total ammonia and 13.0 mg/L in the un-ionised form at sea pH. This is 371 times the criterion before dilution. The high case releases more fresh water, so its peak is slightly lower, at 12.4 mg/L.

Two outlets were modelled (4471-MEM-022). **Outlet A** is the existing overboard line at 5 m, as in Rev C. **Outlet B** is a 45 m caisson, a vertical pipe, ending in a four-port diffuser. Dilution is the total volume of mixed water per volume of discharge. The rating uses slack current (0.06 m/s, exceeded 90% of the time). The median current (0.21 m/s) is shown beside it.

Table 7.4-5 Dilution needed and distance (m) at which each criterion is met, base case

| **Criterion**                       | **Before dilution**              | **Dilution needed** | **A, slack** | **A, median** | **B, slack** | **B, median**  |
|-------------------------------------|----------------------------------|---------------------|--------------|---------------|--------------|----------------|
| Un-ionised ammonia, 0.035 mg/L NH₃  | 13.0 mg/L                        | 373                 | 163          | 54.5          | 46.1         | 25 or less     |
| Oxygen, at least 5.0 mg/L           | None; methane takes up 87.8 mg/L | 73.5                | 43.1         | 25 or less    | 25 or less   | 25 or less     |
| Salinity, within 5% of ambient      | 20.3 g/kg, lowest day            | 8.54                | 25 or less   | 25 or less    | 25 or less   | 25 or less     |
| Temperature, within 3 °C of ambient | 22 °C                            | 2.10                | 25 or less   | 25 or less    | 25 or less   | 25 or less     |
| **All criteria**                    |                                  |                     | **163**      | **54.5**      | **46.1**     | **25 or less** |
| **Magnitude**                       |                                  |                     | **Medium**   | **Low**       | **Low**      | **Negligible** |

The dilutions shown are for outlet A; those for B differ by less than 3%. 25 m is the closest distance modelled. Only the slack-current columns set the rating.

(picture)

Figure 7.4-4 Un-ionised ammonia along the plume centreline, base case, highest day. Shading is the ±50% uncertainty of the model in slack current.

Table 7.4-6 Concentrations at 100 m and 500 m from the outlet, base case

| **Parameter**                            | **Distance** | **A, slack** | **A, median** | **B, slack** | **B, median** |
|------------------------------------------|--------------|--------------|---------------|--------------|---------------|
| Un-ionised ammonia (mg/L NH₃)            | 100 m        | 0.0621       | 0.0147        | 0.0170       | 0.00481       |
|                                          | 500 m        | 0.00888      | 0.00225       | 0.00310      | 0.00110       |
| Dissolved oxygen (mg/L)                  | 100 m        | 5.83         | 6.18          | 6.16         | 6.25          |
|                                          | 500 m        | 5.72         | 6.15          | 6.10         | 6.23          |
| Dissolved methane above ambient (nmol/L) | 100 m        | 6,530        | 1,520         | 1,760        | 473           |
|                                          | 500 m        | 914          | 214           | 292          | 80.7          |

Oxygen counts full oxidation of methane at both distances, and of ammonia at 500 m only (Chapter 5, Table 5-6). There is no criterion for methane.

###### Rating

**Outlet A** exceeds the ammonia criterion at 100 m by a factor of 1.77 in slack current, and meets it by 163 m. Magnitude is Medium and the impact is **Moderate**. **Outlet B** meets all criteria within 46.1 m. Magnitude is Low and the impact is **Minor**. The high case gives the same classes.

These results hold under two tests. First, with the average ammonia level in place of the peak, outlet A needs 138 m and outlet B 38.8 m. Second, if slack-current dilution is 50% lower than modelled, outlet A needs 289 m and outlet B 95.7 m. The classes do not change in either test, but outlet B then passes at 100 m with little to spare. M-6 therefore checks the plume at sea.

The exceedance at outlet A is local and intermittent. The longest run of current below 0.06 m/s in 12 months of data was 31 hours, and in median current outlet A meets all criteria by 54.5 m. The discharge is lighter than seawater, so it does not sink to the seabed communities. The park boundary is 38,600 m away, so no effect on park waters is expected.

Chapter 5 sets no criterion for nutrients, barium or iodide. For information, total ammonia at 500 m in slack current is 6.45 µmol/L above ambient for outlet A and 2.06 µmol/L for outlet B, against about 0.2 µmol/L naturally. Some local extra plankton growth is possible while the test runs. Barium and iodide leave the outlet at up to 39.9 and 460 µmol/L.

###### Design point 2: water outlet to 45 m

**The outlet needs to move to the 45 m caisson.** It brings the distance at which all criteria are met in slack current from 163 to 46.1 m, and the impact from Moderate to Minor. Keeping the 5 m line would leave a Moderate impact, and that could not be shown to be ALARP. An alternative exists at USD 610,000, takes 8 weeks and can be ready before mobilisation. Reinjection would avoid the discharge, but needs a second well at about USD 38,000,000 and is not proportionate to a Minor impact.

##### 7.4.5 Seabed settlement and gas migration

###### Settlement

As pressure in the sand falls, the sand compacts and the seabed above it settles. Table 7.4-7 gives the forecast settlement on day 180 at each receptor.

Table 7.4-7 Seabed settlement on day 180

| **Receptor**                   | **Base (cm)**  | **High (cm)**  | **Sensitivity** | **Magnitude** | **Significance** |
|--------------------------------|----------------|----------------|-----------------|---------------|------------------|
| Soft seabed fauna, at the well | 7.10           | 10.2           | Low             | Medium        | Minor            |
| SM-01 seep mound               | 0.431          | 0.621          | High            | Negligible    | Negligible       |
| CC-01 coral ridge              | 0.0868         | 0.125          | High            | Negligible    | Negligible       |
| SM-02 seep mound               | 0.0442         | 0.0656         | High            | Negligible    | Negligible       |
| CC-02 coral blocks             | less than 0.04 | less than 0.06 | High            | Negligible    | Negligible       |
| CB-01 cable                    | less than 0.04 | less than 0.06 | Medium          | Negligible    | Negligible       |

Source: CPE-THPT-RES-014 r3, interpolated. Beyond 1,500 m the 1,500 m value is an upper limit. The high case gives the same magnitude for every receptor.

Settlement is more than 5 cm only within 140 m of the well (214 m in the high case). This ground is ordinary mud with widespread fauna, and the impact there is **Minor**. At the seep mounds, the corals and the cable, settlement is below 1 cm and the impact is **Negligible**.

The largest change in seabed slope is 0.0128° (0.0181° in the high case), against a natural slope of 3.2°. Rev C gives the slope a factor of safety of 3.9 at rest and 1.35 in a 475-year earthquake; failure is expected below 1. The weakest surface is at 41 mbsf, 221 m above the sand. Lower pressure in the sand does not push that surface towards failure. This section relies on the Rev C factors and has not recalculated them.

###### Gas migration

If the hydrate within the zone breaks down completely, 26,700 m³ of hydrate fills a cylinder of 46.1 m radius around the well (56.4 m in the high case). The edge of this zone is 364 m from fault F-01 (353 m) and 644 m from chimney GC-01. The pressure front, where the pressure drop exceeds 0.1 MPa, reaches 290 m (345 m). It stops 120 m short of the fault (65 m) and 350 m short of SM-01.

Both tests for the lowest class are met, so magnitude and impact are **Negligible**. If only one third of the hydrate in the zone breaks down, the radius grows to 79.8 m and the rating is the same. During the test, flow is towards the well, not away from it. After the test, pressure recovers and leftover gas tends to freeze back into hydrate.

**One condition applies to this rating.** The distance to F-01 is measured at the seabed, as mapped. The fault cuts S2, and the available data do not say which way it slopes or how steeply. If it slopes towards the well at less than about 67° from horizontal (77° in the high case), it is closer at the depth of S2. At 60°, for example, it would be 252 m from the well, and the pressure front would reach it. Magnitude would then be Low and the impact **Moderate**. The line of F-01 also passes about 51 m from SM-01 if its trend holds, so the fault could be a route to that community. M-7 asks CPE to settle this before the EIA is filed.

##### 7.4.6 Unplanned releases

Each event is rated once, by severity and likelihood (Chapter 5, Tables 5-4 and 5-5). Table 7.4-8 gives the results with the tie-in fitted.

Table 7.4-8 HAZID release events

| **Event**                                                    | **Methane released**                    | **Measure of severity**                         | **Severity** | **Frequency per test** | **Likelihood** | **Risk** |
|--------------------------------------------------------------|-----------------------------------------|-------------------------------------------------|--------------|------------------------|----------------|----------|
| A1 Flare goes out, gas still flowing for 12 hours            | 12.3 t (18.6 t high) up the flare stack | 374 t CO₂e (564 t high), including degasser gas | Negligible   | 2                      | Likely         | **Low**  |
| A2 Gas line parts near the surface                           | 387 kg, the contents of the line        | 11.5 t CO₂e                                     | Negligible   | 0.002                  | Unlikely       | **Low**  |
| A3 Wellhead or casing seal fails at the seabed after shut-in | 18.0 t over 14 days into deep water     | 40.1% of one year of natural seepage            | Low          | 0.00008                | Rare           | **Low**  |

**A1.** Two flame-outs are expected in the test. Both together would add up to 749 t CO₂e in the base case and 1,130 t in the high case. The planned total would stay in the Low class.

**A2.** Valves at the deck and in the well close at once, so only the gas already in the line is lost. Risk to people on the vessel is outside this section.

**A3.** During the test the well is below seabed pressure, so a failed seal would draw seawater in. Gas could escape only after shut-in, when pressure has recovered. Bubbles would start 613 m below the top of hydrate stability, where the natural plumes also dissolve. Little or no methane is expected to reach the air; if all of it did, it would add 537 t CO₂e. If natural seepage is three times lower than estimated, A3 equals 120% of a year and severity is Medium, but risk is still Low. The frequency is just under the limit for Rare. If both were one class higher, the risk would be Medium, which is why M-11 is included.

##### 7.4.7 Mitigation and monitoring commitments

Table 7.4-9 lists the commitments proposed for CPE. The design already has four pressure and tilt stations and a temperature fibre in the well, but no methane sensors.

Table 7.4-9 Commitments

| **No.** | **Commitment**                                                                                                                 | **Action level and response**                                                                                                                                 | **Owner**       | **Timing**                                                                     |
|---------|--------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------|--------------------------------------------------------------------------------|
| M-1     | CPE will send degasser gas to the flare header through a blower. The cold vent will be a backup only.                          | Hours on the cold vent will be logged and added to the M-4 account.                                                                                           | CPE project     | Fitted and tested before mobilisation                                          |
| M-2     | CPE will discharge produced water through a 45 m caisson with a four-port diffuser.                                            | The 5 m line will not be used for produced water.                                                                                                             | CPE project     | Fitted before mobilisation                                                     |
| M-3     | CPE will monitor the flare flame continuously.                                                                                 | If the flare goes out and cannot be relit, the pump will be tripped within 12 hours at most.                                                                  | CPE operations  | All producing days                                                             |
| M-4     | CPE will meter gas, water and degasser gas, sample dissolved methane weekly, and keep a monthly greenhouse gas account.        | If the projected total passes the high case with the tie-in, 15,800 t CO₂e, CPE will tell ANLA and review the remaining test.                                 | CPE operations  | Daily metering; monthly account                                                |
| M-5     | CPE will test the discharge for total ammonia, salinity, temperature, pH and dissolved methane.                                | Above 12.2 mmol/L total ammonia, CPE will resample the same day, cut the water rate and repeat M-6.                                                           | CPE operations  | Daily on days 1 to 14 and for a week after each restart; then weekly           |
| M-6     | CPE will sample the plume at 25, 50, 100 and 500 m, including in slack current.                                                | If un-ionised ammonia exceeds 0.035 mg/L at 100 m, CPE will cut the water rate until it is met.                                                               | CPE environment | First 30 days; again if M-5 is triggered                                       |
| M-7     | CPE will confirm from its seismic data the depth, direction and steepness of F-01 where it cuts S2.                            | If the pressure front reaches the fault or the 250 m distance is not met, gas migration will be re-rated with an ALARP case.                                  | CPE subsurface  | Before the EIA is filed                                                        |
| M-8     | CPE will place methane sensors on the seabed at the well, at F-01 and at SM-01.                                                | If readings stay above the highest pre-test value for 24 hours, an ROV (remotely operated vehicle) will inspect within 48 hours.                              | CPE environment | 30 days before start-up to 30 days after shut-in                               |
| M-9     | CPE will survey the well, F-01 and SM-01 by ROV for bubbles and changes in the fauna. CC-01 will be surveyed before and after. | If there are new bubbles, CPE will decide the response within 24 hours and tell ANLA. If they are at the well, the pump will stay on until the plug is ready. | CPE environment | Before start-up; every two weeks in the test; weekly for 30 days after shut-in |
| M-10    | CPE will place the planned 400 m station towards F-01 and the 650 m station beside SM-01.                                      | Settlement above 10, 7, 2 or 1 cm at 50, 150, 400 or 650 m will trigger a review within 7 days.                                                               | CPE subsurface  | 30 days before start-up to 30 days after shut-in                               |
| M-11    | CPE will have cement plug materials and equipment on board before the pump is stopped for the last time.                       | On a confirmed leak, the plug will be set within 14 days, the period assumed for A3.                                                                          | CPE operations  | Before shut-in                                                                 |

ROV surveys are to be planned within the 12 hours a week CPE has offered during the test. CPE needs to confirm that the ROV stays for the 30 days after shut-in. The action level in M-5 is the discharge strength that still meets the criterion at 100 m from outlet B if dilution is 50% lower than modelled. Levels in M-10 are the high case rounded up.

##### 7.4.8 Impact summary

Table 7.4-10 Impact summary (base case; no class is higher in the high case)

| **Impact**                               | **Receptor**               | **Sensitivity** | **Magnitude, Rev C** | **Significance, Rev C** | **Mitigation**            | **Residual**                      |
|------------------------------------------|----------------------------|-----------------|----------------------|-------------------------|---------------------------|-----------------------------------|
| Methane and CO₂ to air                   | Climate                    | High            | Low                  | Moderate                | M-1, M-3, M-4             | **Moderate**, ALARP case in 7.4.3 |
| Produced water discharge                 | Surface water and plankton | Medium          | Medium               | Moderate                | M-2, M-5, M-6             | **Minor**                         |
| Settlement at the well                   | Soft seabed fauna          | Low             | Medium               | Minor                   | Monitoring: M-10          | Minor                             |
| Settlement at the seep mounds            | Chemosynthetic communities | High            | Negligible           | Negligible              | Monitoring: M-9, M-10     | Negligible                        |
| Settlement at the coral ridge and blocks | Cold-water corals          | High            | Negligible           | Negligible              | Monitoring: M-9           | Negligible                        |
| Settlement at the cable                  | Cable CB-01                | Medium          | Negligible           | Negligible              | None needed               | Negligible                        |
| Gas migration by F-01 or GC-01           | Chemosynthetic communities | High            | Negligible           | Negligible              | M-7; monitoring: M-8, M-9 | Negligible, subject to M-7        |
| A1 Flare goes out                        | Climate                    |                 | Severity Negligible  | Risk Low                | M-3                       | Low                               |
| A2 Gas line parts                        | Climate                    |                 | Severity Negligible  | Risk Low                | Shut-off valves in Rev C  | Low                               |
| A3 Seal fails at the seabed              | Deep water                 |                 | Severity Low         | Risk Low                | M-8, M-9, M-11            | Low                               |

Moderate impacts need an ALARP case. Minor and Negligible impacts need good practice only. A1 to A3 are unplanned and are rated by risk.

###### Uncertainties

- **Forecast.** The high case has 1.50 times the gas of the base case and changes no rating. Forecast r3 has no low case. A low case would lower emissions but could raise peak ammonia slightly, because less fresh water would be released.

- **Flare.** The 98% efficiency is a design value, not a measurement. It is the assumption that most affects the climate result.

- **Dissolved methane.** One design value is used for all days. Water holds more methane at higher pressure, so the first days and the restart could add up to 2.79 t of methane before degassing. This does not affect any rating.

- **Dilution.** The model is good to about ±50% in slack current. It uses currents measured at 12 m for an outlet at 45 m, and one cast taken in September, while the test is planned for March to August. M-6 tests it at sea.

- **Ammonia.** The 6.5% un-ionised share applies at sea pH. The pH of the discharge itself has not been measured, so levels within a few metres of the outlet are less certain. M-5 measures it.

- **Fault F-01.** Its position at the depth of S2 is not confirmed (M-7). This is the only uncertainty found that could raise a rating at the seabed.

- **Settlement.** The model runs to day 180 and was not extended into the shut-in period. The stations record for 30 days after shut-in.

- **Natural seepage.** The annual flux is uncertain by a factor of two to three. It affects only A3, which stays Low.
