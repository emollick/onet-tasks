# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 26-117\_Aeration\_Calculations.xlsx

[Open the file](output/26-117_Aeration_Calculations.xlsx) · Excel workbook, 108 KB

**Sheet: Summary**

| Project 26-117: aeration equipment calculations, summary |   |   |   |   |
|---|---|---|---|---|
| Every figure on this sheet is drawn from the sheets behind it. To revise the duty points, change the blue cells on Inputs; everything recalculates. |   |   |   |   |
| Result | Value | Limit or offer | Test | Where and why |
| Oxygen required, winter / summer peak hour, lb/h | 73.509 | 71.837 |   | Winter demand is slightly the higher |
| Airflow required, winter peak hour, scfm | 1001.16 |   |   | Request for quotation was 1,000 scfm |
| AIRFLOW REQUIRED, summer peak hour, scfm | 1050.94 |   |   | Governs: warm water takes up less oxygen |
| Same, as volume at the blower inlet, cfm | 1568.34 |   |   | Thin, warm air at 8,900 ft |
| PRESSURE at package outlet, summer peak hour, psig | 7.6988 |   |   | Request for quotation was 7.5 psig |
| Differential across blower, psi | 8.0488 | 10 | OK | L45 limit |
| Airflow per disc at peak, scfm | 2.0526 | 2.5 | OK | Clearfield warranty limit |
| Firm capacity, one L45 out, scfm | 1155.62 | 1050.94 | OK | Largest unit out of service: Ten States Standards |
| One-train shoulder airflow, scfm (requirement; least of one L45) | 168 | 123.275 | OK | Turndown with fouled membranes |
| Same for one L80, scfm | 168 | 290.894 | NO | Why the L80 is not bought |
| Motor, 30 hp, output at site against duty, hp | 24.9091 | 23.0382 | OK | 25 hp standard motor fails |
| Generator load, three L45 and other loads, kW | 91.2884 | 100 | OK | Site rating |
| First two blowers running | 2026-11-23 | 2026-11-30 | OK | Permit schedule |
| Last two blowers running | 2027-01-25 |   |   | After holiday closure |
| Diffusers complete | 2026-11-09 | 2026-11-20 | OK | Contractor limit |
| COST, four L45 and C-256 | 330200 | 315000 | OVER | AFE 26-117 |
| Supplement needed | 15200 |   |   |   |
| Cost of fallback, three L45 and C-256 | 286150 | 315000 | OK | Firm to the load multiplier on Cases, cell B34 |
| Sheets |   |   |   |   |
| Inputs | Site, process, piping and electrical inputs with sources |   |   |   |
| Suppliers | Data as quoted |   |   |   |
| Air demand | Oxygen, SOTE and airflow for all three layouts |   |   |   |
| Pressure | Piping and diffuser losses |   |   |   |
| Kestrel | L45 and L80 duty points, turndown, motors, drives, generator, spacing |   |   |   |
| Other blowers | Nordhaus, Velora, existing B-3 |   |   |   |
| Cases | Sensitivity, first winter, fallback, over-aeration |   |   |   |
| Selection | All blower mixes and diffuser layouts |   |   |   |
| Cost | Quantities and prices |   |   |   |
| Schedule | Dates |   |   |   |
| Record | Plant daily record checks |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Blue on cream = input. Black = formula. Source of each input is in the last column. |   |   |   |   |   |   |   |   |   |   |
| 1. Choices |   |   |   |   |   |   |   |   |   |   |
| Diffuser layout carried to the blower sheets | C-256 |   | Choose C-196, C-256 or C-336 |   |   |   |   |   |   |   |
| Load multiplier on TM-3 Table 1 | 1 | x | 1.00 = design year 2036. Present loads are 0.65 (TM-3 section 4). Use this cell if loads change. |   |   |   |   |   |   |   |
| Number of L45 duty units at peak hour | 3 | units | Selected arrangement: 4 installed, 3 duty, 1 standby |   |   |   |   |   |   |   |
| 2. Site air |   |   |   |   |   |   |   |   |   |   |
| Blower room floor elevation | 8900 | ft | M-101 note 1: EL 100.00 = 8,897.4 ft; floor EL 102.60 |   |   |   |   |   |   |   |
| Standard pressure for atmosphere formula | 14.696 | psia | U.S. Standard Atmosphere, 1976 |   |   |   |   |   |   |   |
| Site barometric pressure | 10.5455 | psia | U.S. Standard Atmosphere, 1976 |   |   |   |   |   |   |   |
| Inlet loss: louver, duct, dirty filter | 0.25 | psi | Kestrel E-204 |   |   |   |   |   |   |   |
| Blower inlet pressure P1 | 10.2955 | psia |   |   |   |   |   |   |   |   |
| Package discharge silencer and check valve | 0.1 | psi | Kestrel E-204 |   |   |   |   |   |   |   |
| Relative humidity of inlet air | 0.4 | fraction | Assumed. Not in the files. Changes inlet volume by about 1 percent in summer. |   |   |   |   |   |   |   |
| Reference vapour pressure, 68 F | 0.3384 | psia | Magnus formula. scfm basis is 14.7 psia, 68 F, 36% RH (Kestrel, Clearfield) |   |   |   |   |   |   |   |
| Oxygen carried by 1 scfm | 1.035 | lb/h | 0.075 lb/cu ft (Clearfield) x 0.23 O2 by mass x 60 min |   |   |   |   |   |   |   |
| 3. Oxygen transfer |   |   |   |   |   |   |   |   |   |   |
| Alpha, fine-pore | 0.55 |   | TM-3 section 5, off-gas test February 2025 |   |   |   |   |   |   |   |
| Fouling factor F | 0.85 |   | TM-3 section 5, before annual cleaning |   |   |   |   |   |   |   |
| Beta | 0.97 |   | TM-3 section 5 |   |   |   |   |   |   |   |
| Mixed liquor dissolved oxygen | 2 | mg/L | TM-3 section 5, all conditions |   |   |   |   |   |   |   |
| C\*inf,20 at standard pressure | 10.4 | mg/L | Clearfield test report CF9-21-07 |   |   |   |   |   |   |   |
| Theta | 1.024 |   | ASCE/EWRI 2 and 18 |   |   |   |   |   |   |   |
| Pressure correction, omega | 0.7176 |   | Pb/Ps, the form given for tanks under 20 ft deep in EPA/625/1-89/023. The effective-depth form gives about 6% less air; see Cases. |   |   |   |   |   |   |   |
| Oxygen to oxidise N to nitrate | 4.57 | lb/lb | Stoichiometric |   |   |   |   |   |   |   |
| Oxygen credit for denitrification | 2.86 | lb/lb | Stoichiometric; credit allowed by TM-3 Table 1 note |   |   |   |   |   |   |   |
| Mixing floor, fine bubble full floor | 0.12 | scfm/sq ft | WEF MOP 8 and EPA/625/1-89/023. No mechanical mixers in aerobic zone (TM-3, M-201 note 5). |   |   |   |   |   |   |   |
| Aerobic floor area, each train | 1400 | sq ft | M-201 |   |   |   |   |   |   |   |
| 4. Process conditions (TM-3 Table 1) and two checks added here |   |   |   |   |   |   |   |   |   |   |
| Condition | Winter max month | Winter peak day | Winter peak hour | Summer max month | Summer peak day | Summer peak hour | Shoulder min week, 1 train | Shoulder min week, 2 trains | Shoulder peak hour, 1 train | Source |
| Water temperature, C | 7 | 6.5 | 6.5 | 15.5 | 17 | 17 | 8.5 | 8.5 | 8.5 | TM-3 Table 1 |
| BOD5 removed, as given | 535 | 662 | 40 | 431 | 555 | 37 | 190 | 190 | 275.529 | Last column derived: min week x winter peak hour / peak day ratio |
| N oxidized, as given | 131 | 164 | 9.9 | 112 | 146 | 9.7 | 42 | 42 | 60.8488 | As above |
| Nitrate-N denitrified, as given | 112 | 136 | 6.9 | 95 | 121 | 7.2 | 35 | 35 | 42.6176 | As above |
| Divide by, to give lb/h | 24 | 24 | 1 | 24 | 24 | 1 | 24 | 24 | 24 | lb/d or lb/h in TM-3 |
| Carbonaceous O2, lb/lb BOD5 | 1.2 | 1.2 | 1.2 | 1.3 | 1.3 | 1.3 | 1.2 | 1.2 | 1.2 | TM-3 section 5 |
| Outdoor air, high, F | 30 | 30 | 30 | 80 | 84 | 84 | 62 | 62 | 62 | TM-3 Table 1 |
| Outdoor air, low, F | -2 | -12 | -12 | 41 | 44 | 44 | 22 | 22 | 22 | TM-3 Table 1 |
| Water level, EL | 115.1 | 115.1 | 115.1 | 115.1 | 115.1 | 115.1 | 114.8 | 114.8 | 114.8 | M-201 note 3. Peak-hour level used for all loaded conditions (conservative). |
| Trains in service | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 1 | One train from about April 20 to June 10 and Oct 12 to Nov 12 (S. Allen; daily record) |
| Top of membrane | 100.9 | EL | M-201 note 4 |   |   |   |   |   |   |   |
| 5. Air piping (M-101) |   |   |   |   |   |   |   |   |   |   |
| Header inside diameter | 8.329 | in | M-101 note 5 |   |   |   |   |   |   |   |
| Header length | 130 | ft | M-101 schematic |   |   |   |   |   |   |   |
| Header fittings, sum of K | 2.9 |   | 4 long-radius elbows at 0.3, butterfly valve 0.5, tee branch 1.2; usual handbook values |   |   |   |   |   |   |   |
| Drop inside diameter | 6.357 | in | M-101 note 5 |   |   |   |   |   |   |   |
| Drop length | 45 | ft | M-101 schematic |   |   |   |   |   |   |   |
| Drop fittings, sum of K | 2.7 |   | 3 elbows at 0.4, butterfly valve 0.5, exit 1.0 |   |   |   |   |   |   |   |
| Flow element and modulating valve, each drop | 0.15 | psi | M-101 note 6, at design airflow |   |   |   |   |   |   |   |
| Air temperature in header, for density | 230 | F | Assumed; calculated discharge temperature at peak is 235 F (Kestrel sheet) |   |   |   |   |   |   |   |
| Pipe roughness | 0.0001 | ft | Conservative for stainless steel |   |   |   |   |   |   |   |
| Viscosity of air | 0 | lb/ft-s | At 230 F |   |   |   |   |   |   |   |
| Membrane aging and fouling allowance | 18 | in w.c. | Clearfield CA-26-319 |   |   |   |   |   |   |   |
| Water, psi per ft | 0.4333 | psi/ft | 62.4 lb/cu ft |   |   |   |   |   |   |   |
| 6. Electrical and layout |   |   |   |   |   |   |   |   |   |   |
| Altitude above which motors and drives are derated | 3300 | ft | Kestrel section 4 |   |   |   |   |   |   |   |
| Derating | 0.8303 | x | 1% per 330 ft (100 m) above 3,300 ft; NEMA MG 1 temperature-rise practice and usual drive makers' rule |   |   |   |   |   |   |   |
| Motor and drive efficiency, combined | 0.9 |   | Assumed: 93% motor x 97% drive at load |   |   |   |   |   |   |   |
| Generator site rating | 100 | kW | Electrical record, maker's rating at 8,900 ft |   |   |   |   |   |   |   |
| Other loads on generator | 34 | kW | Electrical record, Contractor load list |   |   |   |   |   |   |   |

… (2 more rows in the original file)

**Sheet: Suppliers**

| Supplier data, as quoted |   |   |   |   |
|---|---|---|---|---|
| Kestrel 26-N-1187 and E-204; Clearfield CA-26-319; Nordhaus NBS-2606-0442; Velora VT-8830. |   |   |   |   |
| 1. Kestrel E-204 |   |   |   |   |
| Item | L45 | L80 | Unit |   |
| CFR, displacement | 0.262 | 0.5 | cu ft/rev |   |
| S1, slip at 1 psi | 118 | 120 | rpm |   |
| F, friction hp at 1,000 rpm | 0.4 | 0.9 | hp |   |
| Maximum speed | 2600 | 2100 | rpm |   |
| Maximum differential pressure | 10 | 9 | psi |   |
| Maximum temperature rise | 175 | 165 | F |   |
| Maximum discharge temperature | 285 | 285 | F |   |
| Catalog rating at 8.0 psi | 594 | 880 | scfm |   |
| Catalog minimum speed | 560 | 600 | rpm |   |
| Standard motor | 25 | 50 | hp |   |
| Standard motor nameplate current | 30 | 59 | A |   |
| Next motor | 30 | 60 | hp |   |
| Next motor nameplate current | 36 | 70 | A |   |
| Standard drive | 34 | 65 | A |   |
| Next drive | 52 | 77 | A |   |
| Package width | 52 | 62 | in |   |
| Check: E-204 relation reproduces catalog rating, scfm | 593.756 | 880.294 |   |   |
| 2. Clearfield CF-9 clean water data |   |   |   |   |
| Air flow, scfm per disc | SOTE 12 ft, % | SOTE 14 ft, % | SOTE 16 ft, % | Clean loss, in w.c. |
| 0.5 | 27.8 | 32.5 | 37.1 | 9.5 |
| 1 | 25.9 | 30.2 | 34.6 | 11.5 |
| 1.5 | 24.6 | 28.7 | 32.8 | 13.5 |
| 2 | 23.5 | 27.4 | 31.4 | 15.6 |
| 2.5 | 22.7 | 26.5 | 30.2 | 17.9 |
| 3 | 22 | 25.6 | 29.3 | 20.4 |
| Layout | Discs per train | Price, both trains |   |   |
| C-196 | 196 | 69400 |   |   |
| C-256 | 256 | 88700 |   |   |
| C-336 | 336 | 112900 |   |   |
| Minimum / maximum airflow per disc, scfm | 0.5 | 2.5 |   |   |
| Discs per train, layout chosen on Inputs | 256 |   |   |   |
| 3. Velora VT-75 map (68 F inlet, maximum speed) |   |   |   |   |
| Point | Inlet flow, cfm | Pressure ratio |   |   |
| Surge limit | 690 | 1.64 |   |   |
| 2 | 800 | 1.63 |   |   |
| 3 | 950 | 1.59 |   |   |
| 4 (design) | 1100 | 1.53 |   |   |
| 5 | 1300 | 1.42 |   |   |
| Choke | 1450 | 1.31 |   |   |
| 4. Nordhaus DS 90 and existing B-3 |   |   |   |   |
| DS 90 intake volume at maximum speed, each | 675 | cfm | Same intake volume from 0.65 to 1.05 bar(a) |   |
| DS 90 tolerance on flow | 0.04 |   | ISO 1217 Annex E |   |
| DS 90 lowest flow | 0.25 | of max | At pressure ratio to 2.0 |   |
| DS 90 package input at 550 mbar, max speed | 21.8 | kW |   |   |
| B-3 test flow at inlet, full speed, 5.9 psig | 290 | cfm | May 12, 2026 |   |
| B-3 maximum differential pressure | 7.5 | psi | Nameplate; relief valve set at 7.5 psig |   |

**Sheet: Air demand**

| Oxygen demand and airflow, three diffuser layouts |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| SOTR = AOR / { alpha F theta^(T-20) (beta omega tau C\*inf,20 - DO) / C\*inf,20 }. Airflow is found by six repeated trials because SOTE falls as airflow per disc rises. |   |   |   |   |   |   |   |   |   |   |
| Condition | Winter max month | Winter peak day | Winter peak hour | Summer max month | Summer peak day | Summer peak hour | Shoulder min week, 1 train | Shoulder min week, 2 trains | Shoulder peak hour, 1 train | Basis |
| 1. Oxygen demand and standard transfer rate |   |   |   |   |   |   |   |   |   |   |
| Carbonaceous oxygen, lb/h | 26.75 | 33.1 | 48 | 23.3458 | 30.0625 | 48.1 | 9.5 | 9.5 | 13.7764 |   |
| Nitrification oxygen, lb/h | 24.9446 | 31.2283 | 45.243 | 21.3267 | 27.8008 | 44.329 | 7.9975 | 7.9975 | 11.5866 |   |
| Denitrification credit, lb/h | -13.3467 | -16.2067 | -19.734 | -11.3208 | -14.4192 | -20.592 | -4.1708 | -4.1708 | -5.0786 |   |
| Actual oxygen requirement AOR, lb/h | 38.3479 | 48.1217 | 73.509 | 33.3517 | 43.4442 | 71.837 | 13.3267 | 13.3267 | 20.2845 | Highest at winter peak hour, as TM-3 section 7 says |
| Tau, saturation at T / at 20 C | 1.3351 | 1.3519 | 1.3519 | 1.0972 | 1.063 | 1.063 | 1.2868 | 1.2868 | 1.2868 | Benson and Krause (Standard Methods 4500-O) |
| Site saturation, beta omega tau C\*inf,20, mg/L | 9.6646 | 9.7863 | 9.7863 | 7.9424 | 7.6947 | 7.6947 | 9.315 | 9.315 | 9.315 |   |
| Field/standard transfer ratio | 0.2531 | 0.2541 | 0.2541 | 0.2401 | 0.2384 | 0.2384 | 0.2503 | 0.2503 | 0.2503 |   |
| Standard oxygen transfer rate SOTR, lb/h | 151.496 | 189.37 | 289.275 | 138.917 | 182.227 | 301.322 | 53.2366 | 53.2366 | 81.0311 | Highest at summer peak hour: warm water holds less oxygen |
| Submergence, ft | 14.2 | 14.2 | 14.2 | 14.2 | 14.2 | 14.2 | 13.9 | 13.9 | 13.9 |   |
| 2. SOTE at this submergence, percent, by airflow per disc |   |   |   |   |   |   |   |   |   |   |
| 0.5 | 32.96 | 32.96 | 32.96 | 32.96 | 32.96 | 32.96 | 32.265 | 32.265 | 32.265 | Straight line between Clearfield depths |
| 1 | 30.64 | 30.64 | 30.64 | 30.64 | 30.64 | 30.64 | 29.985 | 29.985 | 29.985 |   |
| 1.5 | 29.11 | 29.11 | 29.11 | 29.11 | 29.11 | 29.11 | 28.495 | 28.495 | 28.495 |   |
| 2 | 27.8 | 27.8 | 27.8 | 27.8 | 27.8 | 27.8 | 27.205 | 27.205 | 27.205 |   |
| 2.5 | 26.87 | 26.87 | 26.87 | 26.87 | 26.87 | 26.87 | 26.31 | 26.31 | 26.31 |   |
| 3 | 25.97 | 25.97 | 25.97 | 25.97 | 25.97 | 25.97 | 25.42 | 25.42 | 25.42 |   |
| 3. Layout C-196 |   |   |   |   |   |   |   |   |   |   |
| Discs in service | 392 | 392 | 392 | 392 | 392 | 392 | 196 | 392 | 196 |   |
| Trial 1, scfm | 522.761 | 653.451 | 998.188 | 479.353 | 628.804 | 1039.76 | 183.701 | 183.701 | 279.611 | Start at SOTE = 28% |
| Trial 2, scfm | 494.182 | 638.123 | 1043.41 | 448.022 | 610.547 | 1094.66 | 169.919 | 159.418 | 272.66 |   |
| Trial 3, scfm | 490.488 | 635.851 | 1051.56 | 444.394 | 607.974 | 1105.14 | 168.138 | 159.418 | 271.66 |   |
| Trial 4, scfm | 490.014 | 635.516 | 1053.04 | 443.978 | 607.613 | 1107.16 | 167.91 | 159.418 | 271.517 |   |
| Trial 5, scfm | 489.954 | 635.466 | 1053.31 | 443.93 | 607.563 | 1107.55 | 167.881 | 159.418 | 271.496 |   |
| Trial 6, scfm | 489.946 | 635.459 | 1053.36 | 443.925 | 607.556 | 1107.63 | 167.877 | 159.418 | 271.493 |   |
| Airflow for oxygen, scfm | 489.946 | 635.459 | 1053.36 | 443.925 | 607.556 | 1107.63 | 167.877 | 159.418 | 271.493 | Total, trains in service |
| Airflow for mixing, scfm | 336 | 336 | 336 | 336 | 336 | 336 | 168 | 336 | 168 | 0.12 scfm/sq ft |
| Airflow for least disc rate, scfm | 196 | 196 | 196 | 196 | 196 | 196 | 98 | 196 | 98 | 0.5 scfm per disc, Clearfield |
| AIRFLOW REQUIRED, scfm | 489.946 | 635.459 | 1053.36 | 443.925 | 607.556 | 1107.63 | 168 | 336 | 271.493 | Largest of the three |
| Airflow per disc, scfm | 1.2499 | 1.6211 | 2.6872 | 1.1325 | 1.5499 | 2.8256 | 0.8571 | 0.8571 | 1.3852 |   |
| Disc rate within 0.5 to 2.5? | OK | OK | OVER | OK | OK | OVER | OK | OK | OK | Clearfield: over 2.5 is not warranted |
| SOTE, percent | 29.8754 | 28.7928 | 26.5331 | 30.2347 | 28.9793 | 26.284 | 30.6364 | 30.6364 | 28.8372 |   |
| Blower inlet volume, cfm at high air temperature | 645.84 | 837.654 | 1388.53 | 655.776 | 906.669 | 1652.94 | 237.715 | 475.429 | 384.154 | At Pin and outdoor high; this, not scfm, sizes a blower |
| Dissolved oxygen at airflow required, mg/L | 2 | 2 | 1.9999 | 2 | 2 | 1.9999 | 2.0047 | 5.6598 | 2 | Above 2.0 where mixing governs |
| 4. Layout C-256 |   |   |   |   |   |   |   |   |   |   |
| Discs in service | 512 | 512 | 512 | 512 | 512 | 512 | 256 | 512 | 256 |   |
| Trial 1, scfm | 522.761 | 653.451 | 998.188 | 479.353 | 628.804 | 1039.76 | 183.701 | 183.701 | 279.611 | Start at SOTE = 28% |
| Trial 2, scfm | 478.724 | 614.091 | 1000.62 | 433.862 | 588.022 | 1049.4 | 164.476 | 159.418 | 263.516 |   |
| Trial 3, scfm | 473.063 | 609.281 | 1001.06 | 428.156 | 583.274 | 1050.72 | 162.695 | 159.418 | 261.864 |   |
| Trial 4, scfm | 472.28 | 608.698 | 1001.14 | 427.451 | 582.726 | 1050.91 | 162.531 | 159.418 | 261.696 |   |
| Trial 5, scfm | 472.172 | 608.628 | 1001.16 | 427.364 | 582.663 | 1050.93 | 162.516 | 159.418 | 261.679 |   |
| Trial 6, scfm | 472.157 | 608.619 | 1001.16 | 427.353 | 582.656 | 1050.94 | 162.515 | 159.418 | 261.677 |   |
| Airflow for oxygen, scfm | 472.157 | 608.619 | 1001.16 | 427.353 | 582.656 | 1050.94 | 162.515 | 159.418 | 261.677 | Total, trains in service |
| Airflow for mixing, scfm | 336 | 336 | 336 | 336 | 336 | 336 | 168 | 336 | 168 | 0.12 scfm/sq ft |
| Airflow for least disc rate, scfm | 256 | 256 | 256 | 256 | 256 | 256 | 128 | 256 | 128 | 0.5 scfm per disc, Clearfield |
| AIRFLOW REQUIRED, scfm | 472.157 | 608.619 | 1001.16 | 427.353 | 582.656 | 1050.94 | 168 | 336 | 261.677 | Largest of the three |
| Airflow per disc, scfm | 0.9222 | 1.1887 | 1.9554 | 0.8347 | 1.138 | 2.0526 | 0.6562 | 0.6562 | 1.0222 |   |
| Disc rate within 0.5 to 2.5? | OK | OK | OK | OK | OK | OK | OK | OK | OK | Clearfield: over 2.5 is not warranted |
| SOTE, percent | 31.0011 | 30.0625 | 27.9169 | 31.4071 | 30.2177 | 27.7021 | 31.5525 | 31.5525 | 29.9189 |   |
| Blower inlet volume, cfm at high air temperature | 622.391 | 802.274 | 1319.72 | 631.297 | 869.51 | 1568.34 | 237.715 | 475.429 | 370.265 | At Pin and outdoor high; this, not scfm, sizes a blower |
| Dissolved oxygen at airflow required, mg/L | 2 | 2 | 2 | 2 | 2 | 2 | 2.2169 | 5.7659 | 2 | Above 2.0 where mixing governs |
| 5. Layout C-336 |   |   |   |   |   |   |   |   |   |   |
| Discs in service | 672 | 672 | 672 | 672 | 672 | 672 | 336 | 672 | 336 |   |
| Trial 1, scfm | 522.761 | 653.451 | 998.188 | 479.353 | 628.804 | 1039.76 | 183.701 | 183.701 | 279.611 | Start at SOTE = 28% |
| Trial 2, scfm | 462.175 | 594.662 | 958.655 | 419.825 | 569.085 | 1004.38 | 160.478 | 159.418 | 254.602 |   |
| Trial 3, scfm | 456.15 | 586.919 | 952.772 | 414.496 | 561.6 | 999.544 | 159.418 | 159.418 | 251.823 |   |
| Trial 4, scfm | 455.56 | 585.914 | 951.903 | 414.026 | 560.676 | 998.788 | 159.418 | 159.418 | 251.518 |   |

… (11 more rows in the original file)

**Sheet: Pressure**

| Discharge pressure |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| For the layout chosen on Inputs. Darcy-Weisbach with Swamee-Jain friction factor; air density at header temperature and pressure. |   |   |   |   |   |   |   |   |   |   |
| Condition | Winter max month | Winter peak day | Winter peak hour | Summer max month | Summer peak day | Summer peak hour | Shoulder min week, 1 train | Shoulder min week, 2 trains | Shoulder peak hour, 1 train | Basis |
| Airflow, total, scfm | 472.157 | 608.619 | 1001.16 | 427.353 | 582.656 | 1050.94 | 168 | 336 | 261.677 | From Air demand |
| Airflow in each drop, scfm | 236.078 | 304.31 | 500.58 | 213.677 | 291.328 | 525.468 | 168 | 168 | 261.677 |   |
| Static head over membrane, psi | 6.1529 | 6.1529 | 6.1529 | 6.1529 | 6.1529 | 6.1529 | 6.0229 | 6.0229 | 6.0229 |   |
| Diffuser loss, clean, psi | 0.404 | 0.4425 | 0.5565 | 0.3914 | 0.4352 | 0.572 | 0.3656 | 0.3656 | 0.4184 | Clearfield table |
| Membrane aging and fouling, psi | 0.65 | 0.65 | 0.65 | 0.65 | 0.65 | 0.65 | 0.65 | 0.65 | 0.65 | 18 in w.c. |
| Header pressure for density, psia | 18.0523 | 18.0908 | 18.2048 | 18.0397 | 18.0835 | 18.2204 | 17.8839 | 17.8839 | 17.9368 |   |
| Air density in pipe, lb/cu ft | 0.0707 | 0.0708 | 0.0712 | 0.0706 | 0.0708 | 0.0713 | 0.07 | 0.07 | 0.0702 |   |
| Header velocity, ft/min | 1324.69 | 1703.92 | 2785.34 | 1199.83 | 1631.89 | 2921.33 | 475.782 | 951.563 | 738.895 |   |
| Header friction factor | 0.0201 | 0.0193 | 0.0179 | 0.0205 | 0.0194 | 0.0177 | 0.0248 | 0.0215 | 0.0226 |   |
| Header loss, psi | 0.0248 | 0.0401 | 0.1035 | 0.0205 | 0.0369 | 0.1135 | 0.0036 | 0.0132 | 0.0082 |   |
| Drop velocity, ft/min | 1137.01 | 1462.51 | 2390.72 | 1029.84 | 1400.69 | 2507.45 | 816.75 | 816.75 | 1268.42 |   |
| Drop friction factor | 0.0221 | 0.0211 | 0.0194 | 0.0225 | 0.0212 | 0.0192 | 0.0236 | 0.0236 | 0.0216 |   |
| Drop loss, psi | 0.013 | 0.0211 | 0.055 | 0.0107 | 0.0194 | 0.0604 | 0.0068 | 0.0068 | 0.0159 |   |
| Flow element and modulating valve, psi | 0.0303 | 0.0503 | 0.1361 | 0.0248 | 0.0461 | 0.15 | 0.0153 | 0.0153 | 0.0372 | 0.15 psi at largest drop flow; falls as flow squared |
| PRESSURE AT PACKAGE OUTLET, psig, fouled | 7.2749 | 7.3569 | 7.654 | 7.2502 | 7.3404 | 7.6988 | 7.0641 | 7.0737 | 7.1526 | Sets capacity, power and temperature rise |
| Pressure at package outlet, psig, clean membranes | 6.6249 | 6.7069 | 7.004 | 6.6003 | 6.6905 | 7.0488 | 6.4142 | 6.4238 | 6.5026 | First season |
| DIFFERENTIAL ACROSS BLOWER, psi, fouled | 7.6249 | 7.7069 | 8.004 | 7.6002 | 7.6904 | 8.0488 | 7.4141 | 7.4237 | 7.5026 | Adds package discharge 0.10 and inlet 0.25 (E-204) |
| Differential across blower, psi, clean | 6.9749 | 7.0569 | 7.354 | 6.9503 | 7.0405 | 7.3988 | 6.7642 | 6.7738 | 6.8526 |   |
| Pressure ratio at blower flanges, fouled | 1.7406 | 1.7486 | 1.7774 | 1.7382 | 1.747 | 1.7818 | 1.7201 | 1.7211 | 1.7287 |   |

**Sheet: Kestrel**

| Kestrel L45 and L80 at site conditions |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| All from Data Sheet E-204 relations. Fouled membranes, outdoor high temperature, unless stated. |   |   |   |   |   |   |   |   |   |   |
| Condition | Winter max month | Winter peak day | Winter peak hour | Summer max month | Summer peak day | Summer peak hour | Shoulder min week, 1 train | Shoulder min week, 2 trains | Shoulder peak hour, 1 train | Basis |
| Airflow required, scfm | 472.157 | 608.619 | 1001.16 | 427.353 | 582.656 | 1050.94 | 168 | 336 | 261.677 |   |
| Differential pressure dP, psi | 7.6249 | 7.7069 | 8.004 | 7.6002 | 7.6904 | 8.0488 | 7.4141 | 7.4237 | 7.5026 |   |
| Inlet temperature T1, deg R | 489.67 | 489.67 | 489.67 | 539.67 | 543.67 | 543.67 | 521.67 | 521.67 | 521.67 |   |
| Inlet cfm per scfm | 1.3182 | 1.3182 | 1.3182 | 1.4772 | 1.4923 | 1.4923 | 1.415 | 1.415 | 1.415 |   |
| L45 |   |   |   |   |   |   |   |   |   |   |
| Slip S, rpm | 374.945 | 376.955 | 384.153 | 392.986 | 396.774 | 405.912 | 381.617 | 381.863 | 383.886 |   |
| Full speed airflow, each, scfm | 442.247 | 441.848 | 440.417 | 391.435 | 386.81 | 385.206 | 410.763 | 410.717 | 410.343 |   |
| Units running | 2 | 2 | 3 | 2 | 2 | 3 | 1 | 1 | 1 | Fewest that meet the airflow |
| Speed N, rpm | 1562.71 | 1908.01 | 2063.18 | 1597.75 | 2056.14 | 2401.25 | 1288.92 | 2196.48 | 1797.11 |   |
| Shaft power, each, hp | 14.2364 | 17.5608 | 19.6891 | 14.5106 | 18.8856 | 23.0382 | 11.4319 | 19.5053 | 16.1207 |   |
| Temperature rise, F | 141.103 | 135.027 | 138.051 | 156.271 | 148.761 | 150.916 | 158.025 | 134.812 | 143.065 | Limit 175 F |
| Discharge temperature, F | 171.103 | 165.027 | 168.051 | 236.271 | 232.761 | 234.916 | 220.025 | 196.812 | 205.065 | Limit 285 F |
| Within temperature limits? | OK | OK | OK | OK | OK | OK | OK | OK | OK |   |
| Lowest speed at temperature-rise limit, rpm | 968.466 | 989.766 | 1072.99 | 1203.04 | 1263.71 | 1432.28 | 1047.38 | 1050.31 | 1074.96 | Solved from E-204 relations |
| Lowest airflow, one unit, scfm | 117.967 | 121.801 | 136.912 | 143.67 | 152.205 | 180.195 | 123.275 | 123.772 | 127.962 |   |
| Lowest airflow, as percent of requirement | 0.2498 | 0.2001 | 0.1368 | 0.3362 | 0.2612 | 0.1715 | 0.7338 | 0.3684 | 0.489 |   |
| L80 |   |   |   |   |   |   |   |   |   |   |
| Slip S, rpm | 381.3 | 383.344 | 390.664 | 399.647 | 403.499 | 412.792 | 388.086 | 388.336 | 390.393 |   |
| Full speed airflow, each, scfm | 651.918 | 651.143 | 648.366 | 575.523 | 568.41 | 565.296 | 604.931 | 604.842 | 604.115 |   |
| Units running | 1 | 1 | 2 | 1 | 2 | 2 | 1 | 1 | 1 | Fewest that meet the airflow |
| Speed N, rpm | 1626.08 | 1987.89 | 1710.38 | 1662.24 | 1273.01 | 1981.13 | 863.515 | 1339.19 | 1130.92 |   |
| Shaft power, each, hp | 28.4925 | 35.1876 | 31.3832 | 29.0369 | 22.4879 | 36.5445 | 14.734 | 22.8784 | 19.5147 |   |
| Temperature rise, F | 141.201 | 135.281 | 146.696 | 156.355 | 177.136 | 159.594 | 203.671 | 158.126 | 173.186 | Limit 165 F |
| Discharge temperature, F | 171.201 | 165.281 | 176.696 | 236.355 | 261.136 | 243.594 | 265.671 | 220.126 | 235.186 | Limit 285 F |
| Within temperature limits? | OK | OK | OK | OK | TRIPS | OK | TRIPS | OK | TRIPS |   |
| Lowest speed at temperature-rise limit, rpm | 1105.53 | 1133.42 | 1244.13 | 1426.17 | 1512.79 | 1761.81 | 1211.3 | 1215.23 | 1248.41 | Solved from E-204 relations |
| Lowest airflow, one unit, scfm | 274.706 | 284.509 | 323.729 | 347.451 | 371.666 | 451.987 | 290.894 | 292.195 | 303.195 |   |
| Lowest airflow, as percent of requirement | 0.5818 | 0.4675 | 0.3234 | 0.813 | 0.6379 | 0.4301 | 1.7315 | 0.8696 | 1.1587 |   |
| Firm capacity at peak hour, one unit out of service |   |   |   |   |   |   |   |   |   |   |
| Case | Summer peak hour | Winter peak hour |   |   |   |   |   |   |   |   |
| Airflow required, scfm | 1050.94 | 1001.16 |   |   |   |   |   |   |   |   |
| L45, duty units at full speed, scfm | 1155.62 | 1321.25 |   |   |   |   |   |   |   |   |
| Margin | 0.0996 | 0.3197 |   |   |   |   |   |   |   |   |
| L80, two duty units at full speed, scfm | 1130.59 | 1296.73 |   |   |   |   |   |   |   |   |
| One L80 + one L45, scfm | 950.502 | 1088.78 |   |   |   |   |   |   |   |   |
| Motor, drive and generator (summer peak hour) |   |   |   |   |   |   |   |   |   |   |
| Item | L45 std | L45 next | L80 std | L80 next |   |   |   |   |   |   |
| Motor nameplate, hp | 25 | 30 | 50 | 60 |   |   |   |   |   |   |
| Motor output available at site, hp | 20.7576 | 24.9091 | 41.5152 | 49.8182 |   |   |   |   |   |   |
| Shaft power at duty, hp | 23.0382 | 23.0382 | 36.5445 | 36.5445 |   |   |   |   |   |   |
| Shaft power at full speed and same pressure, hp | 24.9451 | 24.9451 | 38.7373 | 38.7373 |   |   |   |   |   |   |
| Motor adequate at duty? | NO | OK | OK | OK |   |   |   |   |   |   |
| Motor nameplate current, A | 30 | 36 | 59 | 70 |   |   |   |   |   |   |
| Drive output at site, standard drive, A | 28.2303 | 28.2303 | 53.9697 | 53.9697 |   |   |   |   |   |   |
| Drive output at site, next drive, A | 43.1758 | 43.1758 | 63.9333 | 63.9333 |   |   |   |   |   |   |
| Standard drive covers motor nameplate? | NO | NO | NO | NO |   |   |   |   |   |   |
| Next drive covers motor nameplate? | OK | OK | OK | NO | A drive is sized to the motor nameplate current (NFPA 70, Article 430), not to the expected load |   |   |   |   |   |
| Blower load on generator, duty units at duty, kW | 57.2884 |   | 60.5827 |   |   |   |   |   |   |   |
| With other loads, kW | 91.2884 |   | 94.5827 |   |   |   |   |   |   |   |
| Within generator site rating? | OK |   | OK |   |   |   |   |   |   |   |
| Four L45 running, with other loads, kW | 110.385 | Lock out 4th unit |   |   |   |   |   |   |   |   |
| Clear space between two packages side by side, in | 38 |   | 28 |   |   |   |   |   |   |   |
| Meets 2 ft-6 in? | OK |   | NO |   |   |   |   |   |   |   |
| Operating points written into the specification (L45, each unit) |   |   |   |   |   |   |   |   |   |   |
| Point | 1 Summer peak hour | 2 Winter peak hour | 3 Guarantee point | 4 One train, 62 F | 5 One train, 84 F | 6 One train, 22 F | 7 Two trains, mixing | 8 Two trains, winter night |   |   |
| Units running | 3 | 3 | 3 | 1 | 1 | 1 | 1 | 1 |   |   |
| Airflow each, scfm | 350.312 | 333.72 | 365 | 168 | 168 | 168 | 336 | 336 |   |   |

… (21 more rows in the original file)

**Sheet: Other blowers**

| Nordhaus, Velora and existing B-3 on the same basis |   |   |   |   |
|---|---|---|---|---|
| Requirement for the layout chosen on Inputs. |   |   |   |   |
| 1. Nordhaus DS 90, two duty and one standby |   |   |   |   |
| Item | Summer peak hour | Winter peak hour |   | Remark |
| Inlet volume required, cfm | 1568.34 | 1319.72 |   |   |
| Two units at full speed, cfm, as quoted | 1350 | 1350 |   | Quoted "1,350 cfm" is inlet volume, not scfm |
| Same, less 4% tolerance, cfm | 1296 | 1296 |   |   |
| Surplus or shortfall, as quoted | -0.1392 | 0.0229 |   | Claimed reserve was 35%: 1,350 cfm set against 1,000 scfm |
| Surplus or shortfall, with tolerance | -0.1736 | -0.018 |   |   |
| Equivalent airflow of two units, scfm | 904.63 | 1024.13 |   |   |
| Units on duty needed | 3 | 3 |   | So four machines, not three, with a standby |
| Lowest flow of one unit, scfm at 62 F | 119.261 |   |   | Good turndown; not the objection |
| 2. Velora VT-75, one duty and one standby |   |   |   |   |
| Item | Summer peak hour, 84 F | Shoulder, clean, 62 F | Coldest night, -12 F | Remark |
| Pressure ratio required | 1.7721 | 1.6473 | 1.7677 | Discharge absolute / inlet absolute, after inlet loss |
| Highest pressure ratio on map, 68 F inlet | 1.64 | 1.64 | 1.64 | At the surge line |
| Same, corrected to inlet temperature | 1.6178 | 1.6487 | 1.7792 | Constant head at maximum speed |
| Can the machine deliver air? | NO | Only at surge | Only at surge | Needs a margin below surge to run at all |
| Pressure ratio at design flow (1,100 cfm) | 1.53 | 1.53 | 1.53 |   |
| Least flow without blow-off, scfm (45% of design) | 495 | 495 | 495 | Above our requirement for most of the year |
| 3. Existing B-3 as permanent standby to L45 units |   |   |   |   |
| Item | Summer peak hour | Winter peak hour |   | Remark |
| B-3 at full speed, scfm, no more than | 194.328 | 219.999 |   | From May 12, 2026 test. Flow falls further at higher pressure. |
| One L45 at full speed, scfm | 385.206 | 440.417 |   |   |
| Two L45 + B-3, scfm (one L45 out) | 964.739 | 1100.83 |   |   |
| Airflow required, scfm | 1050.94 | 1001.16 |   |   |
| Surplus or shortfall | -0.082 | 0.0996 |   |   |
| Differential pressure required, fouled, psi | 8.0488 | 8.004 |   |   |
| B-3 rating, psi | 7.5 | 7.5 |   | Relief valve set at 7.5 psig |
| B-3 able to run? | NO | NO |   |   |
| 4. Power, L45 against DS 90, at 550 mbar (7.98 psi) |   |   |   |   |
| L45 input, kW per 100 cfm inlet, full speed | 3.5646 |   |   |   |
| DS 90 input, kW per 100 cfm inlet | 3.2296 |   |   |   |
| DS 90 saving | 0.094 |   |   |   |
| Worth, kW average at winter maximum month, design year | 2.0849 |   |   |   |

**Sheet: Cases**

| Sensitivity, present loads and first winter |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each column is a separate calculation. Cells in blue may be changed. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Base: summer peak hour | Alpha 0.50 | SOTE 5% low | DO 2.5 mg/L | Effective-depth omega | RH 60% | Winter 2026-27 peak hour, F 0.85 | Winter 2026-27 peak hour, F 1.00 | Three L45 only: 65% load | Three L45 only: 75% load | Three L45 only: 80% load | Present shoulder, one train | Present shoulder, one train, 128 scfm |
| Load multiplier | 1 | 1 | 1 | 1 | 1 | 1 | 0.65 | 0.65 | 0.65 | 0.75 | 0.8 | 0.65 | 0.65 |
| Alpha | 0.55 | 0.5 | 0.55 | 0.55 | 0.55 | 0.55 | 0.55 | 0.55 | 0.55 | 0.55 | 0.55 | 0.55 | 0.55 |
| Fouling factor F | 0.85 | 0.85 | 0.85 | 0.85 | 0.85 | 0.85 | 0.85 | 1 | 0.85 | 0.85 | 0.85 | 0.85 | 0.85 |
| SOTE multiplier | 1 | 1 | 0.95 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Dissolved oxygen, mg/L | 2 | 2 | 2 | 2.5 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| Omega | 0.7176 | 0.7176 | 0.7176 | 0.7176 | 0.7473 | 0.7176 | 0.7176 | 0.7176 | 0.7176 | 0.7176 | 0.7176 | 0.7176 | 0.7176 |
| AOR, lb/h | 71.837 | 71.837 | 71.837 | 71.837 | 71.837 | 71.837 | 47.7809 | 47.7809 | 46.694 | 53.8777 | 57.4696 | 8.6623 | 8.6623 |
| Water temperature, C | 17 | 17 | 17 | 17 | 17 | 17 | 6.5 | 6.5 | 17 | 17 | 17 | 8.5 | 8.5 |
| SOTR, lb/h | 301.322 | 331.454 | 301.322 | 330.324 | 285.363 | 301.322 | 188.029 | 159.824 | 195.859 | 225.991 | 241.057 | 34.6038 | 34.6038 |
| Discs in service | 512 | 512 | 512 | 512 | 512 | 512 | 512 | 512 | 512 | 512 | 512 | 256 | 256 |
| Trial 1, scfm | 1039.76 | 1143.73 | 1039.76 | 1139.84 | 984.688 | 1039.76 | 648.822 | 551.499 | 675.842 | 779.818 | 831.806 | 119.406 | 119.406 |
| Trial 2, scfm | 1049.4 | 1170.27 | 1104.63 | 1165.68 | 984.647 | 1049.4 | 609.177 | 507.894 | 638 | 751.644 | 809.163 | 103.622 | 103.622 |
| Trial 3, scfm | 1050.72 | 1174.41 | 1114.09 | 1169.69 | 984.639 | 1050.72 | 604.375 | 503.37 | 633.172 | 747.572 | 805.919 | 103.622 | 103.622 |
| Trial 4, scfm | 1050.91 | 1175.06 | 1115.49 | 1170.32 | 984.638 | 1050.91 | 603.798 | 502.698 | 632.561 | 746.949 | 805.457 | 103.622 | 103.622 |
| Trial 5, scfm | 1050.93 | 1175.16 | 1115.69 | 1170.41 | 984.638 | 1050.93 | 603.729 | 502.598 | 632.484 | 746.855 | 805.391 | 103.622 | 103.622 |
| Trial 6, scfm | 1050.94 | 1175.17 | 1115.72 | 1170.43 | 984.638 | 1050.94 | 603.721 | 502.583 | 632.474 | 746.84 | 805.381 | 103.622 | 103.622 |
| Airflow for oxygen, scfm | 1050.94 | 1175.17 | 1115.72 | 1170.43 | 984.638 | 1050.94 | 603.721 | 502.583 | 632.474 | 746.84 | 805.381 | 103.622 | 103.622 |
| Airflow supplied, scfm (not less than mixing floor) | 1050.94 | 1175.17 | 1115.72 | 1170.43 | 984.638 | 1050.94 | 603.721 | 502.583 | 632.474 | 746.84 | 805.381 | 168 | 128 |
| Airflow per disc, scfm | 2.0526 | 2.2953 | 2.1791 | 2.286 | 1.9231 | 2.0526 | 1.1791 | 0.9816 | 1.2353 | 1.4587 | 1.573 | 0.6562 | 0.5 |
| Duty units available with one unit out | 3 | 3 | 3 | 3 | 3 | 3 | 1 | 1 | 2 | 2 | 2 | 1 | 1 |
| Their capacity at full speed, scfm | 1155.62 | 1155.62 | 1155.62 | 1155.62 | 1155.62 | 1142.38 | 660.416 | 660.416 | 770.411 | 770.411 | 770.411 | 410.763 | 410.763 |
| Margin | 0.0996 | -0.0166 | 0.0358 | -0.0127 | 0.1736 | 0.087 | 0.0939 | 0.314 | 0.2181 | 0.0316 | -0.0434 | 1.445 | 2.2091 |
| Dissolved oxygen at airflow supplied, mg/L | 2 | 2 | 2 | 2.5 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 4.7012 | 3.3932 |
| Winter 2026-27: capacity is one new L45 plus existing B-3 (the other new L45 out of service). B-3 differential with clean membranes is checked below. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Three L45 only: capacity is two L45 with the third out. This is the fallback if no supplement is approved. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Present shoulder: mixing air alone exceeds oxygen demand at today's loads, so dissolved oxygen rises above 2.0 mg/L with any blower. At 128 scfm (0.5 scfm per disc) it is lower but still above 2.0. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| B-3 differential pressure, winter 2026-27, clean membranes, psi | 7.354 | OK | At full design airflow (conservative) |   |   |   |   |   |   |   |   |   |   |
| Load multiplier at which two L45 are fully used, summer peak hour | 0.7697 |   | Straight line between the 65% and 80% cases. One spare unit is kept below this load. |   |   |   |   |   |   |   |   |   |   |
| One L80 in one-train shoulder operation (fouled membranes, 62 F) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Least airflow of one L80, scfm | 290.894 |   |   |   |   |   |   |   |   |   |   |   |   |
| Requirement, scfm | 168 |   |   |   |   |   |   |   |   |   |   |   |   |
| Excess air | 0.7315 |   |   |   |   |   |   |   |   |   |   |   |   |
| Dissolved oxygen that results, design shoulder load, mg/L | 4.9421 |   |   |   |   |   |   |   |   |   |   |   |   |
| Recycle flow of one train, MGD | 0.49 |   | TM-3 section 2: 5 x maximum month flow, constant speed; half assumed per train |   |   |   |   |   |   |   |   |   |   |
| Total nitrogen at risk, mg/L per 1 mg/L excess DO, upper bound | 2.0156 |   | Oxygen returned / 2.86, over shoulder flow 0.085 MGD. Assumes all of it displaces nitrate. |   |   |   |   |   |   |   |   |   |   |
| Least airflow of one L80 with clean membranes, 62 F, scfm | 216.622 |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Selection**

| Blower combinations and diffuser layouts tested |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Every Kestrel mix of up to four units; all with the same options and C-256 diffusers. AFE limit from L. Owens, July 17, 2026. |   |   |   |   |   |   |   |   |   |   |
| Combination | L45 | L80 | Firm scfm, summer peak | Required, scfm | Firm capacity met? | Least airflow, scfm (62 F, fouled) | Turndown met? | Spacing met? | Cost with C-256, \$ | Cost if all three pass, \$ |
| 4 x L45 | 4 | 0 | 1155.62 | 1050.94 | OK | 123.275 | OK | OK | 330200 | 330200 |
| 3 x L45 | 3 | 0 | 770.411 | 1050.94 | NO | 123.275 | OK | OK | 286150 |   |
| 2 x L45 + 1 x L80 | 2 | 1 | 770.411 | 1050.94 | NO | 123.275 | OK | OK | 295600 |   |
| 1 x L45 + 2 x L80 | 1 | 2 | 950.502 | 1050.94 | NO | 123.275 | OK | OK | 305050 |   |
| 3 x L80 | 0 | 3 | 1130.59 | 1050.94 | OK | 290.894 | NO | NO | 314500 |   |
| 2 x L80 | 0 | 2 | 565.296 | 1050.94 | NO | 290.894 | NO | OK | 261000 |   |
| 3 x L45 + 1 x L80 | 3 | 1 | 1155.62 | 1050.94 | OK | 123.275 | OK | OK | 339650 | 339650 |
| 2 x L45 + 2 x L80 | 2 | 2 | 1335.71 | 1050.94 | OK | 123.275 | OK | OK | 349100 | 349100 |
| 1 x L45 + 3 x L80 | 1 | 3 | 1515.8 | 1050.94 | OK | 123.275 | OK | NO | 358550 |   |
| 4 x L80 | 0 | 4 | 1695.89 | 1050.94 | OK | 290.894 | NO | NO | 368000 |   |
| Two L80 units can be set in bays that are not adjacent; three in four bays cannot. Motor of the L80 may stay at 50 hp; its drive must be the larger one. |   |   |   |   |   |   |   |   |   |   |
| Cheapest combination that passes all three tests: 4 x L45, \$330,200 |   |   |   |   |   |   |   |   |   |   |
| Diffuser layout | Discs | Summer peak, scfm | scfm per disc, summer peak | scfm per disc, winter peak | Within 2.5? | Least air, 1 train: disc limit, scfm | Above or below mixing floor | Price + freight, \$ | Result |   |
| C-196 | 392 | 1107.63 | 2.8256 | 2.6872 | NO | 98 | Below | 73300 | Rejected: over 2.5 at both peaks |   |
| C-256 | 512 | 1050.94 | 2.0526 | 1.9554 | OK | 128 | Below | 92600 | Selected |   |
| C-336 | 672 | 998.652 | 1.4861 | 1.4163 | OK | 168 | At or above | 116800 | Works, no margin at low air, +\$24,200 |   |

**Sheet: Cost**

| Cost of each offer against the authorization |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| US dollars, quoted prices, taxes excluded. Quantities in blue. |   |   |   |   |   |   |   |   |   |   |   |
| Item | Supplier | Unit price | RECOMMENDED 4 x L45, C-256 | Fallback 3 x L45, C-256 | 3 x L80, C-256 | 4 x L45, C-196 | 4 x L45, C-336 | 3 x L45 + keep B-3, C-256 | 4 x L45, no split, no test | Nordhaus 3 as quoted, C-256 | Velora 2 as quoted, C-256 |
| Quantities |   |   |   |   |   |   |   |   |   |   |   |
| L45 package, standard motor and drive | Kestrel | 39800 | 4 | 3 | 0 | 4 | 4 | 3 | 4 | 0 | 0 |
| L80 package, standard motor and drive | Kestrel | 50400 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| L45 next larger motor, 30 hp | Kestrel | 1350 | 4 | 3 | 0 | 4 | 4 | 3 | 4 | 0 | 0 |
| L45 next larger drive, 40 hp, 52 A | Kestrel | 2900 | 4 | 3 | 0 | 4 | 4 | 3 | 4 | 0 | 0 |
| L80 next larger drive, 60 hp, 77 A | Kestrel | 3100 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| Master control panel with DO control | Kestrel | 36500 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 0 |
| Factory performance test, one unit | Kestrel | 7500 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 0 |
| Freight to Red River | Kestrel | 6400 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 0 |
| Startup and training | Kestrel | 6200 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 0 |
| Second shipment charge | Kestrel | 4800 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 0 |
| Diffusers, C-196 | Clearfield | 69400 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| Diffusers, C-256 | Clearfield | 88700 | 1 | 1 | 1 | 0 | 0 | 1 | 1 | 1 | 1 |
| Diffusers, C-336 | Clearfield | 112900 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| Freight, diffusers | Clearfield | 3900 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| DS 90 package | Nordhaus | 81400 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 |
| Group controller | Nordhaus | 41000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| Freight, duty paid | Nordhaus | 14200 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| Startup and training | Nordhaus | 8900 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| VT-75 package | Velora | 118000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| Master controller | Velora | 29500 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| Freight and startup | Velora | 16800 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| Blower supplier order |   |   | 237600 | 193550 | 221900 | 237600 | 237600 | 193550 | 225300 | 308300 | 282300 |
| Clearfield order |   |   | 92600 | 92600 | 92600 | 73300 | 116800 | 92600 | 92600 | 92600 | 92600 |
| TOTAL |   |   | 330200 | 286150 | 314500 | 310900 | 354400 | 286150 | 317900 | 400900 | 374900 |
| Authorization, AFE 26-117 |   | 315000 | 315000 | 315000 | 315000 | 315000 | 315000 | 315000 | 315000 | 315000 | 315000 |
| Over (under) authorization |   |   | 15200 | -28850 | -500 | -4100 | 39400 | -28850 | 2900 | 85900 | 59900 |
| Why not chosen |   |   | Chosen | Sound at present loads; 4th unit needed before 2028-29 | Trips at shoulder airflow; packages too close | Discs overloaded at peak | Works; \$24,200 more; no low-air margin | B-3 too small and under-rated for pressure | Nothing new runs by Nov 30; temporary air needed | Short of air in summer; arrives 2027 | Cannot reach the pressure |
| Fourth L45 bought with this order, \$ |   |   | 44050 |   |   |   |   |   |   |   |   |
| Same unit bought alone later, today's prices, \$ |   |   | 56650 | Adds one freight and one startup charge |   |   |   |   |   |   |   |
| Extra cost of waiting, \$ |   |   | 12600 |   |   |   |   |   |   |   |   |

**Sheet: Schedule**

| Delivery and installation dates |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Calendar weeks. Order date and review time in blue. Install durations from Enchanted Circle, July 14, 2026. |   |   |   |   |   |   |
| Order date | 2026-08-03 | T. OBrien: not sooner |   |   |   |   |
| Our submittal review, weeks | 1 | S. Allen |   |   |   |   |
| Permit: in continuous operation by | 2026-11-30 | Permit Part I, Section B |   |   |   |   |
| Diffusers complete before | 2026-11-20 | Enchanted Circle |   |   |   |   |
| Last working day before holiday closure | 2026-12-18 | Enchanted Circle: no work Dec 19 to Jan 3 |   |   |   |   |
| Work resumes | 2027-01-04 | Enchanted Circle |   |   |   |   |
| Step | L45, first two units | L45, other two units | L45, single shipment | Nordhaus | Velora | Clearfield |
| Weeks, order to submittals | 2 | 2 | 2 | 3 | 0 | 0 |
| Weeks, review | 1 | 1 | 1 | 1 | 0 | 0 |
| Weeks, release (or order) to shipment | 9 | 14 | 14 | 20 | 26 | 8 |
| Weeks in transit | 1 | 1 | 1 | 3 | 0 | 0 |
| Weeks to install and commission | 3 | 3 | 5 | 3 | 3 | 4 |
| Submittals received | 2026-08-17 | 2026-08-17 | 2026-08-17 | 2026-08-24 |   |   |
| Submittals released | 2026-08-24 | 2026-08-24 | 2026-08-24 | 2026-08-31 |   |   |
| Ships | 2026-10-26 | 2026-11-30 | 2026-11-30 | 2027-01-18 | 2027-02-01 | 2026-09-28 |
| Arrives | 2026-11-02 | 2026-12-07 | 2026-12-07 | 2027-02-08 | 2027-02-01 | 2026-09-28 |
| Installation starts | 2026-11-02 | 2027-01-04 | 2027-01-04 | 2027-02-08 | 2027-02-01 | 2026-10-12 |
| RUNNING | 2026-11-23 | 2027-01-25 | 2027-02-08 | 2027-03-01 | 2027-02-22 | 2026-11-09 |
| Days before (after) permit date; Clearfield: before Nov 20 | 7 | -56 | -70 | -91 | -84 | 11 |
| In time? | YES | NO | NO | NO | NO | YES |
| First two units go in Bays 1 and 4 with B-2 and B-3 still connected. Other two go in Bays 2 and 3 from January 4; B-3 stays until the last week. |   |   |   |   |   |   |
| Velora quotes 26 weeks after order; any submittal or transit time would add to it. Nordhaus could be set in two groups of 3 weeks; the first is shown. |   |   |   |   |   |   |
| Diffusers: Train 2 from October 12 to 25, Train 1 from October 26 to November 8, within the season in which the plant has run on one train each year. |   |   |   |   |   |   |
| "First two units of either size ship 9 weeks" is read as two units in all, not two of each size. |   |   |   |   |   |   |
| Fourth unit bought later: order to running takes 2 + 1 + 14 + 1 + 3 = 21 weeks at the present quotation. To run by November 1, 2028 the order is due by: |   |   |   |   |   |   |
| Latest order date for a deferred fourth unit | 2028-06-07 |   |   |   |   |   |

**Sheet: Record**

| Plant daily record, figures used |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Columns copied from the plant record, July 2023 to June 2026. |   |   |   |   |   |   |   |   |
| Date | Flow, MGD | BOD5 in, mg/L | Air high, F | Basin temp, C | Trains | Check | Value | Compare |
| 2023-07-01 | 0.104 | 319 | 80 | 16.5 | 2 | Highest day, MGD | 0.158 | TM-3: design winter peak day 0.243 MGD |
| 2023-07-02 | 0.102 |   | 80 | 16.6 | 2 | Date of highest day | 2025-12-27 | TM-3: December 27, 2025 |
| 2023-07-03 | 0.085 |   | 82 | 16.5 | 2 | Ratio to design winter peak day | 0.6502 | TM-3: 65 percent |
| 2023-07-04 | 0.088 | 363 | 80 | 17 | 2 | Days on one train | 252 | Six periods, spring and fall |
| 2023-07-05 | 0.087 |   | 67 | 17 | 2 | Average flow on one train, MGD | 0.0556 | Design shoulder 0.085 MGD |
| 2023-07-06 | 0.087 |   | 79 | 16.8 | 2 | Hottest air while on one train, F | 84 | TM-3 shoulder: 62 F. The 84 F case is therefore checked on Kestrel. |
| 2023-07-07 | 0.087 |   | 84 | 17 | 2 | One-train days hotter than 62 F | 104 |   |
| 2023-07-08 | 0.099 | 363 | 85 | 17 | 2 |   |   |   |
| 2023-07-09 | 0.101 |   | 84 | 17.1 | 2 |   |   |   |
| 2023-07-10 | 0.087 |   | 81 | 17.1 | 2 |   |   |   |
| 2023-07-11 | 0.085 | 339 | 86 | 17.1 | 2 |   |   |   |
| 2023-07-12 | 0.086 |   | 77 | 17.1 | 2 |   |   |   |
| 2023-07-13 | 0.086 |   | 82 | 17.1 | 2 |   |   |   |
| 2023-07-14 | 0.083 |   | 73 | 17 | 2 |   |   |   |
| 2023-07-15 | 0.127 | 323 | 75 | 17.1 | 2 |   |   |   |
| 2023-07-16 | 0.117 |   | 78 | 16.8 | 2 |   |   |   |
| 2023-07-17 | 0.085 |   | 69 | 17.1 | 2 |   |   |   |
| 2023-07-18 | 0.086 | 332 | 76 | 17.1 | 2 |   |   |   |
| 2023-07-19 | 0.085 |   | 79 | 16.8 | 2 |   |   |   |
| 2023-07-20 | 0.087 |   | 79 | 17.1 | 2 |   |   |   |
| 2023-07-21 | 0.084 |   | 80 | 17.1 | 2 |   |   |   |
| 2023-07-22 | 0.102 | 318 | 80 | 17.1 | 2 |   |   |   |
| 2023-07-23 | 0.102 |   | 86 | 17.1 | 2 |   |   |   |
| 2023-07-24 | 0.087 |   | 85 | 17.1 | 2 |   |   |   |
| 2023-07-25 | 0.088 | 352 | 69 | 17.1 | 2 |   |   |   |
| 2023-07-26 | 0.084 |   | 76 | 17.1 | 2 |   |   |   |
| 2023-07-27 | 0.083 |   | 78 | 17.1 | 2 |   |   |   |
| 2023-07-28 | 0.081 |   | 76 | 17.1 | 2 |   |   |   |
| 2023-07-29 | 0.102 | 352 | 70 | 17.1 | 2 |   |   |   |
| 2023-07-30 | 0.102 |   | 76 | 17.1 | 2 |   |   |   |
| 2023-07-31 | 0.091 |   | 64 | 17 | 2 |   |   |   |
| 2023-08-01 | 0.087 | 359 | 74 | 17.1 | 2 |   |   |   |
| 2023-08-02 | 0.086 |   | 76 | 17.1 | 2 |   |   |   |
| 2023-08-03 | 0.089 |   | 76 | 17.1 | 2 |   |   |   |
| 2023-08-04 | 0.086 |   | 79 | 17.1 | 2 |   |   |   |
| 2023-08-05 | 0.103 | 338 | 80 | 17.1 | 2 |   |   |   |
| 2023-08-06 | 0.103 |   | 78 | 17.1 | 2 |   |   |   |
| 2023-08-07 | 0.086 |   | 76 | 17.1 | 2 |   |   |   |
| 2023-08-08 | 0.086 |   | 86 | 17.1 | 2 |   |   |   |
| 2023-08-09 | 0.085 |   | 74 | 17.1 | 2 |   |   |   |
| 2023-08-10 | 0.085 |   | 72 | 17.1 | 2 |   |   |   |
| 2023-08-11 | 0.087 |   | 75 | 17.1 | 2 |   |   |   |
| 2023-08-12 | 0.118 | 340 | 74 | 17 | 2 |   |   |   |
| 2023-08-13 | 0.124 |   | 79 | 17.1 | 2 |   |   |   |
| 2023-08-14 | 0.089 |   | 85 | 17.1 | 2 |   |   |   |
| 2023-08-15 | 0.088 | 342 | 86 | 17.1 | 2 |   |   |   |
| 2023-08-16 | 0.086 |   | 78 | 17.1 | 2 |   |   |   |
| 2023-08-17 | 0.087 |   | 73 | 17.1 | 2 |   |   |   |
| 2023-08-18 | 0.086 |   | 74 | 17.1 | 2 |   |   |   |
| 2023-08-19 | 0.104 | 361 | 71 | 17.1 | 2 |   |   |   |
| 2023-08-20 | 0.1 |   | 78 | 17.1 | 2 |   |   |   |
| 2023-08-21 | 0.089 |   | 83 | 17.1 | 2 |   |   |   |
| 2023-08-22 | 0.087 | 334 | 69 | 17.1 | 2 |   |   |   |
| 2023-08-23 | 0.088 |   | 69 | 17.1 | 2 |   |   |   |
| 2023-08-24 | 0.09 |   | 72 | 17.1 | 2 |   |   |   |
| 2023-08-25 | 0.081 |   | 84 | 17.1 | 2 |   |   |   |
| 2023-08-26 | 0.103 | 332 | 79 | 16.7 | 2 |   |   |   |

… (1,039 more rows in the original file)

## 26-117\_Purchase\_Specification.docx

[Open the file](output/26-117_Purchase_Specification.docx) · Word document, 51 KB

**Purchase Specification**

**Owner-Furnished Aeration Blowers and Diffusers**

| **Project**           | 26-117, Nitrogen Removal Upgrade                                              |
|-----------------------|-------------------------------------------------------------------------------|
| **Plant**             | Rito Escondido Water Reclamation Facility, Red River, Taos County, New Mexico |
| **Owner**             | Cabresto Basin Resort Company (CBRC)                                          |
| **Prepared under**    | CBRC Purchasing Procedure P-14, Attachment B, Rev. 3                          |
| **Revision and date** | Rev. 0, July 23, 2026                                                         |
| **Part A supplier**   | Kestrel Blower Company, Proposal 26-N-1187, Rev. 0, June 19, 2026             |
| **Part B supplier**   | Clearfield Aeration Products, Proposal CA-26-319, June 25, 2026               |

This specification is part of each purchase order. Where it differs from the supplier's proposal, this specification controls. Paragraphs marked **\[A\]** bind Kestrel only, **\[B\]** Clearfield only. Unmarked paragraphs bind both. Neither supplier is responsible for the other's scope.

##### Approval for release to Purchasing

| **Requesting department** | Utilities and Environmental Compliance                              |
|---------------------------|---------------------------------------------------------------------|
| **Name and title**        | Virginia Hudson, Director of Utilities and Environmental Compliance |
| **Signature**             |                                                                     |
| **Date**                  |                                                                     |

#### 1. General

##### 1.1 Scope of supply

**Part A. Kestrel Blower Company \[A\]**

| **Item** | **Description, with options by the names used in the proposal**                               | **Quantity**   |
|----------|-----------------------------------------------------------------------------------------------|----------------|
| A1       | Package model L45, three-lobe rotary positive displacement blower, complete as in section 3.1 | 4              |
| A2       | Next larger motor, 30 hp, in place of the standard 25 hp motor                                | 4 (one per A1) |
| A3       | Next larger VFD, 40 hp, 52 A, in place of the standard 25 hp, 34 A VFD                        | 4 (one per A1) |
| A4       | Master control panel with dissolved oxygen control, set up for four blowers                   | 1              |
| A5       | Factory performance test, one unit, with certified report (section 4.1)                       | 1              |
| A6       | Freight to the plant, in two shipments, including second shipment charge                      | 1 lot          |
| A7       | Startup and training, in two visits, one for each shipment                                    | 1 lot          |

**Part B. Clearfield Aeration Products \[B\]**

| **Item** | **Description, with options by the names used in the proposal**                                                     | **Quantity**        |
|----------|---------------------------------------------------------------------------------------------------------------------|---------------------|
| B1       | Layout C-256 full-floor grid, 256 CF-9 nine-inch EPDM membrane disc diffusers per train, complete as in section 3.5 | 2 trains, 512 discs |
| B2       | Spare discs, 2 percent, complete with membrane and retaining hardware                                               | 11                  |
| B3       | Field supervision of installation and leak testing, one visit for each train                                        | 1 lot               |
| B4       | Freight to the plant, one shipment                                                                                  | 1 lot               |

##### 1.2 Work and items by others

a\. Unloading, storage, setting, anchor bolts, grout, piping and flexible connectors beyond the package discharge flange, inlet duct to the package inlet connection, power and control wiring between items, and removal of old equipment: the installing Contractor, Enchanted Circle Mechanical, Inc.

b\. Feeder breakers in MCC-2, dissolved oxygen probes and transmitters, the air flow element and modulating valve on each drop, and the 8-inch header and 6-inch drops down to the existing flange: Owner or Contractor.

c\. Existing blower B-3 stays in temporary service until January 2027 under its own controls. It is not connected to item A4.

##### 1.3 Codes and standards

The edition in force on the order date applies. NFPA 70 (National Electrical Code); UL 508A for control panels; NEMA MG 1, including Part 31 for motors on drives; NEMA 250 for enclosures; ISO 1217, Annex E, for blower performance tests; ISO 2151 for sound; ASCE/EWRI 2 for oxygen transfer in clean water; OSHA 29 CFR 1910 for guards.

##### 1.4 Order acknowledgement and submittals

a\. Within five working days of the order the supplier shall accept this specification in writing or list each exception. The prices in the proposal are taken to include everything in this specification. An exception has no effect unless the Owner accepts it in writing.

b\. Submittals are due **14 calendar days after the order**. For an order dated August 3, 2026, that is August 17, 2026. Send them as PDF to the Purchasing Manager and the Plant Superintendent.

c\. The Owner will return submittals within 7 calendar days. Fabrication of Part A begins on release. Part B submittals do not extend the Part B delivery date.

d\. **\[A\]** Submittals: dimensioned drawings with weights and connection sizes; performance at points 1 to 8 of Table 2; motor and VFD data showing output at 8,900 ft; the temperature inside the sound enclosure and confirmation that the motor is rated for it; VFD input harmonic data; relief valve data; panel drawings, input and output list and written control description; factory test procedure; storage instructions; recommended spare parts with prices.

e\. **\[B\]** Submittals: grid layout on the M-201 dimensions with disc count; levels and drop pipe details; materials; clean water test report CF9-21-07; disc airflow and pressure loss data; installation, leak test and cleaning instructions.

f\. Operation and maintenance manuals are due with the first shipment: two paper copies and one PDF, with the completed data sheets of section 5.

##### 1.5 Delivery and shipping

**Table 1. Delivery, for an order dated August 3, 2026**

| **Shipment** | **Contents**                                                                      | **Ship no later than** | **On site**                                         |
|--------------|-----------------------------------------------------------------------------------|------------------------|-----------------------------------------------------|
| A, first     | Two L45 packages with motors and VFDs; the complete master control panel; manuals | October 26, 2026       | **No later than November 2, 2026**                  |
| A, second    | Two L45 packages with motors and VFDs                                             | November 30, 2026      | **December 7 to 11, 2026**                          |
| B            | All Part B items, both trains                                                     | As needed              | **September 28, 2026**, and no later than October 2 |

a\. **The November 2 date governs the order.** The first two blowers must be in continuous operation by November 30, 2026, under the Owner's discharge permit. Part A shall not be consolidated into one shipment.

b\. Dates rest on release of Part A submittals by August 24, 2026. If the Owner releases later, the ship dates move by the same number of days.

c\. The supplier shall report progress in writing every two weeks from release, and at once when a date is at risk, with the cause and the recovery plan.

d\. Give the Contractor and the Plant Superintendent the arrival date at least five working days ahead. Deliver on a weekday.

e\. Ship to: Rito Escondido Water Reclamation Facility, Red River, New Mexico. The blower room door is 6 ft wide by 8 ft high.

f\. **\[A\]** The second shipment will be stored indoors until work resumes on January 4, 2027. Protect it for at least 60 days in an unheated space: openings sealed, rotors and bearings preserved, desiccant in the panels and enclosures.

g\. **\[A\]** Tag the packages BL-1 and BL-4 (first shipment) and BL-2 and BL-3 (second shipment), by the bay in which each will stand.

h\. **\[B\]** Pack and mark the material separately for Train 1 and Train 2. Train 2 will be installed first, from October 12, 2026. Protect membranes from sunlight.

i\. The receiving party will check quantities, tags, nameplates and visible damage against sections 1.1 and 5 and report any difference within five working days. Signing a freight bill is not acceptance.

##### 1.6 Warranty

a\. **\[A\]** 24 months from startup or 30 months from shipment, whichever is first, counted separately for each package. Operation within sections 2.2 to 2.4 is normal operation at this site and does not void the warranty.

b\. **\[B\]** 24 months from startup of each train or 30 months from delivery, whichever is first, covering materials, workmanship and the guarantees of section 2.3, for airflow from 0.5 to 2.5 scfm per disc and with air off for idle periods.

c\. Defective parts shall be repaired or replaced at the supplier's cost, including freight and the supplier's field labor.

#### 2. Service conditions and performance

##### 2.1 Site conditions

| **Condition**                                                                      | **Value**                                                                          |
|------------------------------------------------------------------------------------|------------------------------------------------------------------------------------|
| Elevation, blower room floor                                                       | 8,900 ft                                                                           |
| Barometric pressure, design                                                        | 10.55 psia                                                                         |
| Pressure at blower inlet flange (after 0.25 psi for louver, duct and dirty filter) | 10.30 psia                                                                         |
| Outdoor air, which the blowers draw through a duct from the north louver           | -12 F to 84 F, design                                                              |
| Blower room temperature, at motors and VFDs                                        | Up to 104 F (40 C)                                                                 |
| Relative humidity used for Table 2                                                 | 40 percent                                                                         |
| Power                                                                              | 480 V, 3 phase, 60 Hz                                                              |
| Standby generator                                                                  | Diesel, 100 kW continuous at site; 34 kW taken by other loads                      |
| Space                                                                              | Four bays on 7 ft-6 in. centers; 2 ft-6 in. clear required between packages        |
| Aeration basins                                                                    | Two trains; aerobic zone of each 25 ft x 56 ft; domestic wastewater, 6.5 C to 17 C |
| Water level / top of membrane                                                      | EL 115.10 at peak, EL 114.80 in shoulder season / EL 100.90                        |
| Submergence of membrane                                                            | 14.2 ft at peak, 13.9 ft in shoulder season                                        |

**Units.** "scfm" is air at 14.7 psia, 68 F and 36 percent relative humidity (0.075 lb per cu ft). "Inlet cfm" is the actual volume at the blower inlet flange. "Differential" is discharge flange less inlet flange pressure; it is the pressure at the package outlet plus 0.10 psi for the package silencer and check valve plus 0.25 psi at the inlet.

##### 2.2 Blower operating points \[A\]

Every package shall run continuously at each point below. The plant needs 1,051 scfm in total at the summer peak hour, from three packages with the fourth in reserve. All points except 3 are system duties; point 3 is the guarantee.

**Table 2. Operating points, each package. Differentials include aged and fouled membranes**

| **Point**                  | **Units on** | **scfm each** | **Inlet temp., F** | **Inlet cfm** | **Differential, psi** | **Outlet, psig** | **Speed, rpm** | **Shaft hp** | **Temp. rise, F** |
|----------------------------|--------------|---------------|--------------------|---------------|-----------------------|------------------|----------------|--------------|-------------------|
| 1 Summer peak hour         | 3            | 351           | 84                 | 523           | 8.05                  | 7.70             | 2,401          | 23.0         | 151               |
| 2 Winter peak hour         | 3            | 334           | 30                 | 440           | 8.00                  | 7.65             | 2,063          | 19.7         | 138               |
| 3 **Guarantee point**      | 3            | 365           | 84                 | 545           | 8.10                  | 7.75             | 2,486          | 24.0         | 151               |
| 4 One train in service     | 1            | 168           | 62                 | 238           | 7.41                  | 7.06             | 1,289          | 11.4         | 158               |
| 5 One train, hot day       | 1            | 168           | 84                 | 251           | 7.41                  | 7.06             | 1,346          | 11.9         | 163               |
| 6 One train, cold day      | 1            | 168           | 22                 | 218           | 7.41                  | 7.06             | 1,197          | 10.6         | 148               |
| 7 Two trains, mixing       | 1            | 336           | 62                 | 475           | 7.42                  | 7.07             | 2,196          | 19.5         | 135               |
| 8 Two trains, winter night | 1            | 336           | -12                | 404           | 7.42                  | 7.07             | 1,895          | 16.8         | 118               |

Speed, shaft power and temperature rise are expected values from Data Sheet E-204, Rev. 7. With clean membranes the differentials are 0.65 psi lower.

##### 2.3 Guarantees

a\. **\[A\] Airflow:** at point 3 each package shall deliver not less than **365 scfm (545 inlet cfm)** at 8.1 psi differential, 84 F inlet air and 10.30 psia, at no more than 2,600 rpm. No minus tolerance applies.

b\. **\[A\] Power:** shaft power at point 3 shall not exceed 24.9 hp, the output of the 30 hp motor at this elevation.

c\. **\[A\] Turndown:** one package shall deliver **168 scfm** continuously at points 4, 5 and 6 with a temperature rise of no more than 175 F.

d\. **\[A\] Sound:** no more than 74 dBA at 1 m from the closed enclosure, at full speed.

e\. **\[B\] Oxygen transfer:** standard oxygen transfer efficiency in clean water, uniform full-floor coverage, not less than the values in Table 3.

f\. **\[B\] Pressure:** clean diffuser loss (dynamic wet pressure plus orifice) not more than the values in Table 3. Added loss from aging and fouling not more than 18 in. w.c. before cleaning, with cleaning once a year.

**Table 3. Diffuser guarantees \[B\]**

| **scfm per disc** | **SOTE at 12 ft, percent** | **SOTE at 14 ft, percent** | **SOTE at 16 ft, percent** | **Clean loss, in. w.c.** |
|-------------------|----------------------------|----------------------------|----------------------------|--------------------------|
| 0.5               | 27.8                       | 32.5                       | 37.1                       | 9.5                      |
| 1.0               | 25.9                       | 30.2                       | 34.6                       | 11.5                     |
| 1.5               | 24.6                       | 28.7                       | 32.8                       | 13.5                     |
| 2.0               | 23.5                       | 27.4                       | 31.4                       | 15.6                     |
| 2.5               | 22.7                       | 26.5                       | 30.2                       | 17.9                     |

Straight-line interpolation applies between values.

| **Diffuser duty \[B\]** | **Airflow, total scfm** | **Discs in service** | **scfm per disc** |
|-------------------------|-------------------------|----------------------|-------------------|
| Summer peak hour        | 1,051                   | 512                  | 2.05              |
| Winter peak hour        | 1,001                   | 512                  | 1.96              |
| Two trains, mixing      | 336                     | 512                  | 0.66              |
| One train, mixing       | 168                     | 256                  | 0.66              |
| One train, highest      | 640                     | 256                  | 2.50              |
| One train, lowest       | 128                     | 256                  | 0.50              |

##### 2.4 Limits in operation

| **Limit**                                       | **Value**                            | **Applies to** |
|-------------------------------------------------|--------------------------------------|----------------|
| Highest speed                                   | 2,600 rpm                            | A              |
| Lowest speed, set in the VFD                    | 1,200 rpm                            | A              |
| Highest differential pressure, continuous       | 10.0 psi                             | A              |
| Highest temperature rise                        | 175 F, at all speeds                 | A              |
| Highest discharge temperature                   | 285 F                                | A              |
| Discharge temperature switch, trip setting      | 260 F                                | A              |
| Relief valve setting, at package discharge      | 9.0 psig                             | A              |
| Motor electronic overload and VFD current limit | 30 A                                 | A              |
| Packages running together on utility power      | No fixed limit; three needed at peak | A              |
| Packages running on the standby generator       | No more than three                   | A              |
| Airflow per disc                                | 0.5 to 2.5 scfm                      | B              |
| Air at PVC manifold / at top of drop pipe       | 150 F / 285 F                        | B              |

#### 3. Equipment

##### 3.1 Blower packages \[A\]

a\. Three-lobe rotary positive displacement blower, belt driven, oil-lubricated gears and bearings, oil-free air. The complete package is factory assembled on one base.

b\. Each package includes the items named in the proposal: inlet filter-silencer, discharge silencer, sound enclosure, relief valve, check valve, isolation butterfly valve, gauges, discharge temperature switch and bearing sensors.

c\. Displacement 0.262 cu ft per revolution. Belt drive ratio chosen so that 2,600 rpm at the blower is reached within the motor and VFD speed range. Guards to OSHA 29 CFR 1910.

d\. Inlet connection suitable for duct from the north louver. Air shall not be drawn from the room.

e\. Package no larger than 4 ft-4 in. wide x 4 ft-10 in. long x 5 ft-0 in. high, and about 1,980 lb.

f\. Steel parts shop primed and finish coated in the maker's standard system. Stainless steel nameplate giving tag, model, serial number, speed, inlet cfm, differential and motor data.

##### 3.2 Motors \[A\]

a\. 30 hp, TEFC, premium efficiency, 460 V, 3 phase, 60 Hz, Class F insulation, inverter duty to NEMA MG 1 Part 31, nameplate current 36 A, service factor 1.0 on VFD power.

b\. Output at 8,900 ft and 40 C not less than 24.9 hp (1 percent less per 330 ft above 3,300 ft). The motor shall be rated for the temperature inside the sound enclosure when the room is at 104 F.

##### 3.3 Variable frequency drives \[A\]

a\. One 40 hp VFD for each package, 52 A continuous at 40 C and 3,300 ft, 6-pulse with 5 percent line reactor, in a wall-mounted enclosure.

b\. Continuous output at 8,900 ft and 40 C not less than 36 A, the motor nameplate current.

c\. Settings: lowest speed 1,200 rpm at the blower; highest 2,600 rpm; current limit and motor overload 30 A. Settings shall be protected by password and listed in the manual.

d\. Local speed control and start/stop at the VFD shall work if the master control panel is out of service.

##### 3.4 Master control panel, controls and interlocks \[A\]

a\. One UL 508A panel set up from the start for four packages. It shall run the first two alone and accept the other two in January 2027 without new hardware or programming.

b\. **Dissolved oxygen control.** Hold an adjustable setpoint in each train (initially 2.0 mg/L) by setting airflow to that train through its modulating valve, and total airflow through blower speed and number.

c\. **Airflow limits for each train in service.** Minimum adjustable from 128 to 200 scfm, initially 168. Maximum 640 scfm. A train can be selected out of service, which closes its valve and removes it from the total.

d\. **Timed air-off.** An operator-selected mode that stops air for an adjustable period and restarts it, with an adjustable limit on starts per hour. Off when delivered.

e\. **Staging.** Add a package when those running reach 95 percent of full speed. Remove one when the rest can carry the load below 90 percent of full speed. Run all duty packages at equal speed. Rotate duty by running hours. Start the reserve package when a duty package fails.

f\. **Standby power.** On a contact from the transfer switch, stop all packages, then restart those needed one at a time, 20 seconds apart. No more than three may run on the generator.

g\. **Trips, each package:** high discharge temperature (260 F), motor overload, VFD fault, bearing sensor high-high. A tripped package stays off until reset at the panel.

h\. **Alarms:** every trip; low and high dissolved oxygen; train airflow below minimum; blower at minimum speed for more than 30 minutes; loss of a dissolved oxygen or airflow signal. One common alarm contact for the plant system.

i\. If a dissolved oxygen signal is lost, hold the last 24-hour average airflow to that train, not less than its minimum. If an airflow signal is lost, hold speed.

j\. Display for each package: status, speed, current, hours, starts and trip history. For each train: dissolved oxygen, airflow and valve position. Provide an unlocked copy of the program to the Owner.

##### 3.5 Diffusers, piping and supports \[B\]

a\. CF-9 nine-inch EPDM membrane disc diffusers, active area 0.41 sq ft each, 256 in each train, spread evenly over the whole 25 ft x 56 ft aerobic floor.

b\. Top of every membrane at EL 100.90, which is 0.90 ft above the floor. Supports adjustable to bring every disc within 1/4 in. of this level.

c\. PVC manifolds and distributors; fixed stainless steel supports and anchors; moisture purge assembly for each grid.

d\. One stainless steel drop pipe in each train, from the existing 6-inch flange to 3 ft above the floor, sized for 640 scfm and for air at 285 F at the top. Air reaching the PVC shall not exceed 150 F.

e\. All hardware below water stainless steel. Membranes shall close on loss of air and tolerate idle periods.

#### 4. Testing and acceptance

##### 4.1 Factory performance test \[A\]

a\. Test one complete L45 package from the first shipment, with its own motor and VFD, to ISO 1217, Annex E. Complete the test no later than October 19, 2026. Give the Owner seven days' notice; the Owner may attend.

b\. The test is run near sea level. Results shall be converted to the site with the relations of Data Sheet E-204, using the slip measured in the test. At test inlet conditions of 14.7 psia and 68 F the results must meet Table 4. At other inlet conditions the supplier shall convert them to this basis and show the calculation.

**Table 4. Factory test acceptance**

| **Test**                          | **Blower speed** | **Differential** | **Accept if**                                                                   |
|-----------------------------------|------------------|------------------|---------------------------------------------------------------------------------|
| Airflow at full speed             | 2,600 rpm        | 8.1 psi          | **Inlet volume is 569 cfm or more** (E-204 gives 593). Equals 365 scfm at site. |
| Package input power at full speed | 2,600 rpm        | 8.1 psi          | 21.8 kW or less                                                                 |
| Temperature rise at low speed     | 1,350 rpm        | 7.4 psi          | 108 F or less (equals about 171 F at site, point 5)                             |
| Sound                             | 2,600 rpm        | 8.1 psi          | 74 dBA or less at 1 m, to ISO 2151                                              |
| Mechanical run                    | 2,600 rpm        | 8.1 psi          | Two hours with steady bearing temperature, no leaks, no unusual vibration       |

a\. The measured value decides, with no further tolerance. Send the certified report, signed by the test engineer, within three working days of the test. **The first shipment shall not leave before the Owner accepts the report,** which the Owner will do or answer within two working days.

b\. **If the unit fails,** the supplier shall correct it and repeat the test at no charge, and make the same correction to all four packages. The delivery dates do not change. If it fails a second time the Owner may reject the packages and cancel Part A with refund of all payments, or accept them at a reduced price agreed in writing.

c\. The other three packages shall have the maker's standard run test, with records in the manual.

##### 4.2 Field tests of blowers and controls \[A\]

The supplier's engineer shall direct these tests at each visit, on the packages of that shipment, using the plant airflow elements.

| **Test**                                                                | **Accept if**                                                                                                                                                     |
|-------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Airflow at full speed, each package alone, at the conditions of the day | Airflow is at least 93 percent of the E-204 value for the measured inlet pressure, inlet temperature and differential. The 7 percent covers the airflow element.  |
| Turndown, each package alone, one train valve open                      | Runs at 168 scfm for two hours with a temperature rise of 175 F or less                                                                                           |
| Continuous run, each package                                            | 24 hours with no trip. Motor current 30 A or less. Vibration 0.40 in. per second rms or less on the bearing housings.                                             |
| Relief valve                                                            | Opens within 3 percent of 9.0 psig and reseats                                                                                                                    |
| Control functions of section 3.4                                        | Each shown once, including loss of signal and start of the reserve package                                                                                        |
| Standby power, by transfer test                                         | Restart 20 seconds apart; generator load 100 kW or less; fourth package locked out. Tested with the packages installed at each visit, and complete at the second. |
| Training                                                                | Four hours for operators at the first visit, two at the second                                                                                                    |

**If a field test fails,** the supplier shall begin correction within two working days and complete it within 14 days at no charge, then repeat the test. The startup payment in the proposal (10 percent) is not due for a package until it has passed. If it cannot be made to pass within 60 days the Owner may return it for refund or have it replaced.

##### 4.3 Field tests of diffusers \[B\]

| **Test, each train**                                                | **Accept if**                                                   |
|---------------------------------------------------------------------|-----------------------------------------------------------------|
| Level, basin empty                                                  | Every disc within 1/4 in. of EL 100.90                          |
| Leaks, clean water 2 to 6 in. over the membranes, at about 168 scfm | No bubbles from pipe, joints or disc seats                      |
| Pattern, same water level, at 128 scfm and at 350 scfm              | Every disc gives air; no dead areas or boils                    |
| Pressure loss, at working water level                               | Clean loss within 10 percent of Table 3 at the measured airflow |
| Moisture purge                                                      | Each assembly clears water                                      |

a\. **If a test fails,** the supplier shall supply replacement parts and direct the repair within five calendar days at no charge, and the test shall be repeated. Each train must return to service within its two weeks, and both before November 20, 2026.

b\. No oxygen transfer test is bought with this order. Certified report CF9-21-07 is accepted as proof of type. If a test to ASCE/EWRI 2, paid for by the Owner during the warranty, shows efficiency below 95 percent of Table 3, the supplier shall correct the grid or replace the discs at no charge and pay for the repeat test.

##### 4.4 Final acceptance

Each shipment is accepted when the Owner states in writing that its tests are passed, the manuals and data sheets are complete, and the listed spares are received. Use of the equipment before then, to meet the permit date, is not acceptance.

#### 5. Data sheets

##### 5.1 L45 blower package \[A\]

| **Item**                                                                                      | **Data**                                                                                                                                        |
|-----------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------|
| **Tags**                                                                                      | BL-1, BL-2, BL-3, BL-4                                                                                                                          |
| **Number; normal peak operation**                                                             | 4; three running, one in reserve                                                                                                                |
| **Maker, model**                                                                              | Kestrel Blower Company, L45, three-lobe, belt driven                                                                                            |
| **Design point (summer peak hour), each**                                                     | 351 scfm, 523 inlet cfm, 84 F, 8.05 psi, about 2,401 rpm, 23.0 hp                                                                               |
| **Guarantee point, each**                                                                     | 365 scfm, 545 inlet cfm, 84 F, 8.1 psi, 2,600 rpm or less, 24.9 hp or less                                                                      |
| **Least continuous airflow guaranteed**                                                       | 168 scfm, from 22 F to 84 F                                                                                                                     |
| **Inlet / barometric pressure**                                                               | 10.30 / 10.55 psia                                                                                                                              |
| **Displacement; slip at 1 psi**                                                               | 0.262 cu ft per revolution; 118 rpm                                                                                                             |
| **Speed range set in VFD**                                                                    | 1,200 to 2,600 rpm                                                                                                                              |
| **Highest differential; relief valve**                                                        | 10.0 psi; 9.0 psig                                                                                                                              |
| **Highest temperature rise; discharge**                                                       | 175 F; 285 F (switch trips at 260 F)                                                                                                            |
| **Sound**                                                                                     | 74 dBA at 1 m                                                                                                                                   |
| **Size and weight**                                                                           | 4 ft-4 in. W x 4 ft-10 in. L x 5 ft-0 in. H; 1,980 lb                                                                                           |
| **Accessories**                                                                               | Inlet filter-silencer, discharge silencer, enclosure, relief, check and isolation valves, gauges, discharge temperature switch, bearing sensors |
| **Serial numbers; oil type and quantity; belt and filter part numbers; discharge connection** | Supplier to complete in the manual                                                                                                              |

##### 5.2 Motor and VFD \[A\]

| **Item**                        | **Motor**                                                                   | **VFD**                                       |
|---------------------------------|-----------------------------------------------------------------------------|-----------------------------------------------|
| **Quantity**                    | 4                                                                           | 4                                             |
| **Rating**                      | 30 hp, 460 V, 3 phase, 60 Hz                                                | 40 hp, 480 V, 52 A to 3,300 ft                |
| **Output at 8,900 ft, 40 C**    | 24.9 hp                                                                     | 43 A (36 A required)                          |
| **Current**                     | 36 A nameplate; overload set at 30 A                                        | Current limit 30 A                            |
| **Type**                        | TEFC, premium efficiency, Class F, inverter duty, service factor 1.0 on VFD | 6-pulse, 5 percent line reactor, wall mounted |
| **Location**                    | In package enclosure; room to 104 F                                         | Blower room; to 104 F                         |
| **Maker, model, serial, frame** | Supplier to complete                                                        | Supplier to complete                          |

##### 5.3 Master control panel \[A\]

| **Item**                                        | **Data**                                                                                                        |
|-------------------------------------------------|-----------------------------------------------------------------------------------------------------------------|
| **Quantity; capacity**                          | 1; four blowers                                                                                                 |
| **Standard**                                    | UL 508A                                                                                                         |
| **Dissolved oxygen setpoint, initial**          | 2.0 mg/L, each train                                                                                            |
| **Airflow per train: minimum / maximum**        | 168 scfm initial, adjustable 128 to 200 / 640 scfm                                                              |
| **Standby power**                               | Three packages at most; restart 20 seconds apart                                                                |
| **Signals in**                                  | Dissolved oxygen, airflow and valve position, two trains; transfer switch contact; package switches and sensors |
| **Signals out**                                 | Speed and start to four VFDs; position to two valves; common alarm                                              |
| **Controller model, program revision, network** | Supplier to complete                                                                                            |

##### 5.4 Diffusers \[B\]

| **Item**                                                   | **Data**                                                                         |
|------------------------------------------------------------|----------------------------------------------------------------------------------|
| **Maker, model, layout**                                   | Clearfield Aeration Products, CF-9, C-256                                        |
| **Discs**                                                  | 256 each train, 512 in all, and 11 spare                                         |
| **Membrane**                                               | EPDM, nine-inch, 0.41 sq ft active area                                          |
| **Floor served**                                           | 1,400 sq ft each train; 5.5 sq ft per disc                                       |
| **Top of membrane; submergence**                           | EL 100.90; 14.2 ft at peak, 13.9 ft in shoulder season                           |
| **Airflow per disc: limits / at peak / at mixing minimum** | 0.5 to 2.5 / 2.05 / 0.66 scfm                                                    |
| **Efficiency (SOTE) at 2.05 scfm per disc, 14.2 ft**       | 27.7 percent                                                                     |

… (the rest is in the original file)

## 26-117\_Selection\_Report.pdf

[Open the file](output/26-117_Selection_Report.pdf) · PDF, 338 KB

```
--- page 1 of 6 ---
Aeration blowers and diffusers: selection report
Rito Escondido Water Reclamation Facility, Nitrogen Removal Upgrade, Project 26-117
To: Virginia Hudson, Director of Utilities and Environmental Compliance
From: Caleb Crabtree, Water and Wastewater Engineer          Date: July 23, 2026
Summary for the Capital Committee
The Committee is asked to release purchases of $330,200 and to approve a supplement of $15,200 to the 
$315,000 authorized under AFE 26-117. No offer we hold meets the full requirement within $315,000.
New permit limits on ammonia and total nitrogen take effect on December 1, 2026. The treatment process that 
meets them depends on a steady supply of air to the basins. One of the three existing blowers has failed and a 
second is unreliable. The permit requires the new air equipment to be in continuous operation by November 30.
What we are to buy
Supplier
Cost
Four L45 blowers (three to run at peak load, one spare), each with the larger motor 
and drive needed at 8,900 ft
Kestrel
$176,200
Control panel $36,500; factory test $7,500; freight $6,400; startup $6,200; second 
shipment $4,800
Kestrel
$61,400
512 fine-bubble diffusers, layout C-256 $88,700; freight $3,900
Clearfield
$92,600
Total (taxes and installation are carried elsewhere)
$330,200
Authorized under AFE 26-117
$315,000
Supplement needed
$15,200
When it will be running. The diffusers and the first two blowers will be running by November 23, one week 
before the permit date. Two new blowers, with existing blower B-3 as spare, carry this winter's load. The other 
two blowers will be running by January 25, 2027, after the holiday construction closure.
What the supplement buys. It completes the fourth blower. Without it we would buy three for $286,150 and 
still meet the December 1 date. Three leave us a spare only while loads stay below about 77 percent of design; 
they are at 65 percent now, and the first new lodge is expected in the 2028-29 season. The fourth blower would 
then have to be ordered by early June 2028 for at least $56,650 at today's prices, against $44,050 now. I 
recommend the supplement.
Why the other offers were not chosen (costs include the same diffusers unless noted)
Offer
Cost
Reason
Three larger Kestrel L80 blowers
$314,500 Overheat and shut down at the low airflows of spring and fall, and 
stand too close together in our room
Four L45 with fewer diffusers (C-196)
$310,900 Diffusers are loaded beyond the supplier's warranty at peak
Three L45, with old B-3 kept as the spare
$286,150 B-3 is too small and is not rated for the pressure once the diffusers 
age
Three Nordhaus screw blowers
$400,900 14 percent short of air on a summer peak; running in March 2027
Two Velora turbo blowers
$374,900 Cannot push air to the bottom of our basins at this elevation; 
running in February 2027
Main risk. There is one week of float before the permit date, and it depends on the order going out on August 3. 
A longer slip would put us out of compliance with the permit schedule, and only a permit modification can 
extend the date. The purchases are timed, tested and shipped to protect that week.
Cabresto Basin Resort Company    Project 26-117, aeration equipment selection    Page 1 of 6

--- page 2 of 6 ---
1. Basis and method
The process loads are those of Technical Memorandum TM-3, Rev. 1, and have not been altered. The request for 
quotation used 1,000 scfm at 7.5 psig. TM-3 calls that a budget figure, worked out for the winter peak hour only, 
and asks that it be superseded. I have calculated the airflow for every condition in Table 1 of TM-3 and put each 
supplier's rating on one basis: air as it arrives at the blower, at 8,900 ft.
Site barometric pressure is 10.55 psia (U.S. Standard Atmosphere). After a 0.25 psi inlet loss, 10.30 psia reaches 
the blower, against 14.7 psia in the catalogs. On an 84 F day each standard cubic foot of air fills 1.49 cubic feet at 
the blower inlet. The quotations use three different units of flow (scfm at sea level, inlet cfm, and m3/h), so their 
headline figures cannot be compared as printed.
The workbook holds every step with live formulas and the source of each input. References below in brackets 
are to its sheets.
2. Airflow
Oxygen demand is the carbonaceous demand, plus 4.57 lb per lb of nitrogen oxidized, less 2.86 lb per lb of 
nitrate denitrified. It is converted to the clean-water rate (SOTR) by the method of ASCE/EWRI 2 and 18 with the 
TM-3 factors: alpha 0.55, fouling 0.85, beta 0.97 and dissolved oxygen 2.0 mg/L. Transfer efficiency is read from 
the Clearfield test table at the actual submergence (14.2 ft at peak, 13.9 ft in the shoulder season) and airflow 
per disc. Airflow may not fall below 0.12 scfm per sq ft of floor, the usual minimum for mixing with fine-bubble 
grids (WEF Manual of Practice 8; EPA/625/1-89/023), since the aerobic zones have no mixers. That is 168 scfm 
per train. [Air demand]
Table 1. Duty points, layout C-256, design year 2036 (for the operations manual)
Quantity
Winter max 
month
Winter peak 
day
Winter peak 
hour
Summer 
max month
Summer 
peak day
Summer 
peak hour
Shoulder, 
one train
Oxygen required, lb/h
38.3
48.1
73.5
33.4
43.4
71.8
13.3
SOTR, lb/h
151
189
289
139
182
301
53
Airflow, scfm
472
609
1,001
427
583
1,051
168
Airflow per disc, scfm
0.92
1.19
1.96
0.83
1.14
2.05
0.66
Inlet volume, cfm
622
802
1,320
631
870
1,568
238
Pressure at package, psig
7.27
7.36
7.65
7.25
7.34
7.70
7.06
Differential, psi
7.62
7.71
8.00
7.60
7.69
8.05
7.41
L45 units running
2
2
3
2
2
3
1
Speed, rpm
1,563
1,908
2,063
1,598
2,056
2,401
1,289
Shaft power each, hp
14.2
17.6
19.7
14.5
18.9
23.0
11.4
Temperature rise, F
141
135
138
156
149
151
158
Inlet air is at the TM-3 high temperature. Pressures include 18 in. w.c. for membrane aging. Shoulder airflow is set by mixing; 
oxygen alone needs 163 scfm.
The summer peak hour governs, not the winter. Winter has slightly the higher oxygen demand (73.5 against 
71.8 lb/h), as TM-3 says. But water at 17 C holds less oxygen than water at 6.5 C, so it takes more air to dissolve 
nearly the same amount: 1,051 scfm against 1,001. Summer air is also thinner, so the blowers must move 1,568 
inlet cfm against 1,320. A selection made on the winter figure alone would be short on festival weekends. My 
winter figure agrees with the 1,000 scfm in TM-3, which supports the method.
Cabresto Basin Resort Company    Project 26-117, aeration equipment selection    Page 2 of 6

--- page 3 of 6 ---
Table 2. Worked check, summer peak hour, layout C-256
Step
Calculation
Result
Oxygen required
1.30 x 37.0 + 4.57 x 9.7 - 2.86 x 7.2
71.8 lb/h
Saturation at site
0.97 x (10.546 / 14.696) x 1.063 x 10.4 mg/L
7.70 mg/L
Field / standard ratio
0.55 x 0.85 x 1.024^(17-20) x (7.70 - 2.0) / 10.4
0.238
SOTR
71.8 / 0.238
301 lb/h
Airflow
301 / (1.035 lb O2 per h per scfm x 0.277 SOTE at 2.05 scfm per disc)
1,051 scfm
Inlet volume
1,051 x (14.58 / 10.06) x (543.7 / 527.7), dry-air pressures
1,568 cfm
Speed, each of three
523 / 0.262 + slip of 118 x (8.05 x 14.7/10.30 x 543.7/528)^0.5
2,401 rpm
Shaft power, each
0.00436 x 0.262 x 2,401 x 8.05 + 0.40 x 2.401
23.0 hp
Temperature rise
23.0 x 543.7 / (0.01542 x 10.30 x 523)
151 F (limit 175)
3. Pressure
At the summer peak hour the pressure at the package outlet is 7.70 psig: 6.15 static head, 0.57 clean diffuser 
loss, 0.65 membrane aging and fouling (Clearfield's 18 in. allowance), 0.11 header, 0.06 drop pipe, and 0.15 for 
the flow element and valve (M-101, note 6). The blower itself works against 8.05 psi, because 0.10 for the 
package silencer and check valve and 0.25 for the inlet are added. With new, clean membranes the figures are 
0.65 psi lower. [Pressure]
4. Blowers
Three tests decide the number and size. First, peak airflow must be met with the largest unit out of service (Ten 
States Standards, chapter 90; permit Part III, B.4, on adequate backup). Second, one unit must turn down to 168 
scfm when one train is in service. Third, packages must stand 2 ft 6 in. apart (M-101, note 3). Performance is 
from the relations in Kestrel data sheet E-204, which reproduce its catalog ratings exactly. [Kestrel, Selection]
Figure 1. Airflow each arrangement can deliver without overheating, on a summer day
Kestrel combination
Firm airflow, scfm 
(1,051 needed)
Least airflow, scfm 
(168 needed)
Spacing
Cost with C-
256
Result
4 x L45
1,156
123 38 in., meets
$330,200 Selected
3 x L80
1,131
291 28 in., fails
$314,500 Fails two tests
2 x L80 + 1 x L45
951
123 Meets
$305,050 9.6% short
3 x L45
770
123 Meets
$286,150 Short at design load
3 x L45 + 1 x L80
1,156
123 Meets
$339,650 Passes, $9,450 more
2 x L80 + 2 x L45
1,336
123 Meets
$349,100 Passes, $18,900 more
Least airflow is at 62 F with fouled membranes.
Why a lobe blower cannot simply be slowed down. Leakage past the lobes (slip) stays constant as speed falls, so 
less air is left to carry away the heat. At 8,900 ft slip is greater and the air carries less heat. Kestrel's catalog 
minimum of 600 rpm for the L80 is for sea level. Here an L80 at 600 rpm would be far past its limit. At 168 scfm it 
Cabresto Basin Resort Company    Project 26-117, aeration equipment selection    Page 3 of 6

--- page 4 of 6 ---
would run at 864 rpm with a temperature rise of 204 F against a limit of 165 F, and would trip. Its least airflow is 
291 scfm with fouled membranes and 217 with clean ones. Two L80 units also leave a gap between 568 and 743 
scfm, and the summer peak day (583 scfm) falls in it. One L45 at 168 scfm runs at 1,289 rpm with a rise of 158 F 
against 175 F, and at 163 F on the hottest one-train day in the plant record (84 F).
Margin. Three L45 units at full speed deliver 10 percent more than the summer peak hour. That still covers a 
transfer efficiency 5 percent below the test table. It does not quite cover alpha falling to 0.50 or dissolved oxygen 
held at 2.5 mg/L; either would leave three units under 2 percent short, and the fourth would then run on utility 
power. The pressure correction used for oxygen saturation is conservative by about 6 percent in airflow. [Cases]
5. Diffusers
Layout
Discs
Summer 
peak, scfm
Per disc, summer / winter 
peak (limit 2.5)
Disc minimum, 
one train, scfm
Price and 
freight
Result
C-196
392
1,108
2.83 / 2.69
98
$73,300 Outside warranty
C-256
512
1,051
2.05 / 1.96
128
$92,600 Selected
C-336
672
999
1.49 / 1.42
168
$116,800 Works, $24,200 more
C-196 would exceed Clearfield's 2.5 scfm limit at both peak hours. C-336 saves 5 percent of peak air, but three 
L45 units are needed on duty with either layout, so it saves no blower. Its minimum of 0.5 scfm per disc equals 
the mixing minimum exactly, leaving no room to go lower. With one train in service C-256 can take 640 scfm, 
against 262 at the design shoulder-season peak hour. [Selection]
6. Options to be written into the order
Option
Decision
Reason
30 hp motor ($1,350 each)
Take
Duty is 23.0 hp. Derated 1 percent per 330 ft above 3,300 ft, a 25 hp motor gives 
20.8 hp here and a 30 hp motor 24.9 hp.
40 hp, 52 A drive ($2,900 each)
Take
The motor is rated 36 A. The standard 34 A drive gives 28 A at this elevation; the 
larger one gives 43 A. Drives are sized to motor nameplate current (NFPA 70, 
Article 430).
Control panel, four blowers
Take
Needed for dissolved oxygen control, the mixing minimum and restart on the 
generator.
Factory test ($7,500)
Take
Every rating is a conversion from sea level and the margin is 10 percent. A 
shortfall must be found before shipment; after November there is no time to 
correct it. Omitting it would still leave us $7,700 over.
Second shipment ($4,800)
Take
A single shipment arrives December 7 and misses the permit date.
Table 3. The two orders, at quoted prices, taxes excluded
Kestrel Blower Company, proposal 26-N-1187
Quantity
Unit price
Amount
L45 package with standard motor and drive
4
$39,800
$159,200
Next larger motor, 30 hp
4
$1,350
$5,400
Next larger VFD, 40 hp, 52 A
4
$2,900
$11,600
Master control panel with dissolved oxygen control
1
$36,500
$36,500
Factory performance test, one unit, certified report
1
$7,500
$7,500
Freight to Red River
1
$6,400
$6,400
Startup and training
1
$6,200
$6,200
Second shipment charge
1
$4,800
$4,800
Kestrel order
$237,600
Clearfield CA-26-319: layout C-256, both trains
1
$88,700
$88,700
Freight
1
$3,900
$3,900
Clearfield order
$92,600
Total of both orders
$330,200
Standby power. Three L45 units at peak duty draw 57 kW. With the other 34 kW this is 91 kW against the 
generator's 100 kW site rating. Four would draw 110 kW, so the panel is to allow no more than three on the 
Cabresto Basin Resort Company    Project 26-117, aeration equipment selection    Page 4 of 6

--- page 5 of 6 ---
generator and to start them 20 seconds apart. Motor and drive efficiency is taken as 90 percent. MCC-2 has the 
four spaces required. [Kestrel]
7. Delivery and the first winter
Figure 2. Dates, with the order placed on August 3

First two blowers. Submittals August 17, our review complete August 24, shipment October 26, arrival 
November 2, running November 23. They go in Bays 1 and 4 while B-2 and B-3 stay connected. The control 
panel comes with them.

Other two blowers. They arrive December 7. Three weeks of work cannot finish before December 19, so 
under the Contractor's letter it starts January 4 and finishes January 25. The units must be stored under 
cover at the plant for four weeks. B-3 stays until the last week.

Diffusers. They arrive September 28. Train 2 is fitted October 12 to 25 and Train 1 October 26 to November 
8, in the season when the plant has run on one train every year, and 11 days before the Contractor's 
November 20 limit. The last week overlaps the first blower week; the Contractor should confirm that the 
crew can do both.

December and January cover. At 65 percent of design load the winter peak hour needs about 604 scfm. Two 
L45 deliver 881. With one of them out, the other and B-3 give up to 660. While the membranes are clean the 
differential is 7.4 psi or less, within B-3's 7.5 psi rating.
The permit wording. Part I, Section B requires "the aeration improvements needed to attain the final limitations" 
to be in continuous operation by November 30. I read two blowers and all the diffusers as meeting this, since 
they carry present loads with a spare. You may wish to confirm that reading with EPA Region 6 beforehand. The 
compliance report is due December 14 and should say that two further units follow in January.
8. The other offers
Nordhaus DS 90, three units. The quoted 1,350 cfm for two machines is inlet volume. We need 1,568 cfm at the 
inlet on a summer peak, so two machines are 14 percent short, or 17 percent with the stated 4 percent 
tolerance. Nordhaus says the speed cannot be raised. Four machines would be needed, at $482,300 with 
diffusers. Delivery is 20 weeks from approval plus 3 weeks in transit, so the first could not run before March 1, 
2027. [Other blowers]
Velora VT-75, two units. A turbo blower raises pressure by a fixed ratio, and at 8,900 ft it starts from a lower 
pressure. We need a ratio of 1.77. The machine's highest is 1.64 at 68 F, and 1.62 on an 84 F day. Even with clean 
membranes at low flow the need is 1.65. It could approach our pressure only in the coldest air and at its surge 
line, where it cannot run steadily. Delivery takes 26 weeks, to February 1, 2027.
One Kestrel shipment, or no factory test. Dropping both still costs $317,900, and nothing new would be running 
on November 30.
Cabresto Basin Resort Company    Project 26-117, aeration equipment selection    Page 5 of 6

--- page 6 of 6 ---
9. Answers to colleagues
Stephen Allen. You keep your one-train cleaning periods in spring and fall, and that is the main reason for the 
smaller blowers. The 600 rpm you quote for the larger unit is a sea-level figure; at our elevation it would trip in 
May. Three machines would be less to maintain than four, but the four are identical, can be rotated, and share 
parts. B-3 cannot be the permanent spare: it gives at most 194 scfm on a summer peak against 385 for an L45, 
which leaves us 8 percent short, and its 7.5 psi rating is below the 8.05 psi needed once the membranes age. It is 
our spare this winter. I agree that B-2 should not be counted on. Submittals reach you on August 17 and must be 
returned by August 24.
Timothy Oliver. The Velora was given serious consideration. The reason you can repeat is this: at 8,900 feet the 
air is more than a quarter thinner than at sea level, and that machine cannot compress it enough to reach the 
bottom of our basins. The savings it reports and the $14,000 rebate do not arise if it delivers no air. The 
Nordhaus would use about 9 percent less power than the L45, or some 2 kW on average at the winter maximum 
month, but its 35 percent reserve compares two different units of flow, and it is in fact short in summer. For your 
sustainability report, the fine-bubble diffusers replace coarse-bubble ones, and they are normally the larger 
saving.
Lorraine Owens. The exact supplement is $15,200. It buys the fourth blower, of which $28,850 is already 
covered by the authorization. Without it the plan is three blowers at $286,150, as set out on the first page. The 
cheaper combinations that fit within $315,000 each fail in service. There is no contingency in the figures. 
Kestrel's prices hold to August 14 and Clearfield's to August 31.
Tammy OBrien. The ratings are now on one basis (sections 4 and 8). Two orders are needed on August 3: Kestrel 
$237,600 and Clearfield $92,600. After August 14 both the Kestrel price and its held castings lapse.
10. Assumptions and points to watch

Excess air at low load. At today's shoulder-season loads, mixing needs more air than the process does. With 
one train in service dissolved oxygen would rise to about 4.7 mg/L with any blower, and more would be 
carried to the anoxic zone. TM-3 assumes 2.0, and the total nitrogen margin is modest (13 to 14 mg/L 
against 15). The panel is therefore to allow a lower minimum (128 scfm per train) and timed air-off periods, 
which Clearfield permits. Mr. Boudreaux should advise on these and on reducing the recycle before April 
2027. The L80 would have made this worse: about 4.9 mg/L even at design load.

First two units. Kestrel says the first two units "of either size" ship in 9 weeks. I have read this as two units in 
all.

Supplier confirmations. The specification states some things the proposals leave open: two startup visits 
within Kestrel's price, a test code and acceptance figures, panel functions, and a Clearfield warranty of 24 
months. Each supplier must accept or object within five working days of the order, so that a difference 
shows by August 10.

Delay. Neither proposal offers damages for late delivery and I have not added them. The specification 
requires progress reports every two weeks instead.

Judgments of mine. Summer inlet humidity 40 percent (effect about 1 percent); usual handbook fitting 
losses; relief valves at 9.0 psig; a drive minimum speed of 1,200 rpm as a backstop.
Cabresto Basin Resort Company    Project 26-117, aeration equipment selection    Page 6 of 6
```
