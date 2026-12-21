# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CNC-Na\_process\_balance.xlsx

[Open the file](output/CNC-Na_process_balance.xlsx) · Excel workbook, 173 KB

**Sheet: Control**

| CNC-Na for Loess Ridge: balance behind the redesign report |   |   |   |   |   |
|---|---|---|---|---|---|
| Change the three yellow cells. Everything below and on the other sheets follows. Other settings are on Inputs. |   |   |   |   |   |
| Cake solids out of the centrifuge | 0.12 | Trial of 5 Feb gave 12%. Clarifier CF-201 gives 7% |   |   |   |
| Quench strength, H2SO4 in the liquor | 0.25 | 25% separates. 30% gels |   |   |   |
| Number of washes, counter-current | 3 | Whole number, 1 to 4 |   |   |   |
| Per kg of dry CNC shipped | Your number | Second half 2025 | As reported (fixed) | Live case | Live case against your number |
| City water, process streams, L | 120 | 1264.93 | 106.17 | 106.17 | Met |
| City water off the meter, with the unlogged draw, L | 120 | 1299.07 | 139.054 | 139.054 | NOT MET |
| Purchased sulfuric, 100% basis, kg | 5.7215 | 11.4431 | 6.7483 | 6.7483 | NOT MET |
| Purchased caustic, 100% basis, kg | 0.5 | 9.5811 | 0.0483 | 0.0483 | Met |
| Electricity, kWh | 12.0996 | 12.0996 | 5.2679 | 5.2679 | Met |
| Hauled off as waste, totes | 0 | 0 | 0 | 0 | Met only while Upper Volga takes the surplus liquor |
| CNC shipped per batch, kg |   | 27.4658 | 28.5126 | 28.5126 |   |
| Sulfate at MH-1, mg/L (City limit) | 1000 | 8631.67 | 688.069 | 688.069 | OK |
| Quench volume in R-101, L (limit) | 1050 |   | 964.351 | 964.351 | OK |
| Totes to Upper Volga per week (limit) | 2 | 0 | 1.2753 | 1.2753 | OK |
| Half-ester, mmol/kg (minimum) | 230 | 258.116 | 239.894 | 239.894 | OK |
| Free sulfate, wt% on CNC (limit) | 0.5 | under 0.05 | 0.4053 | 0.4053 | OK |
| Checks on the live case | All pass |   |   |   |   |
| Quench at 25% or below (soft gel above) | OK |   |   |   |   |
| Quench at 20% or above (Upper Volga minimum) | OK |   |   |   |   |
| Quench fits R-101 (1,050 L) | OK |   |   |   |   |
| Agitator (4,000 cP at 45 °C) | OK |   |   |   |   |
| Sugar in 64% acid 25 g/kg or less | OK |   |   |   |   |
| W2 and later liquor 6% acid or less (T-203, T-204 are 316L) | OK |   |   |   |   |
| Last wash loses 2% of CNC or less | OK |   |   |   |   |
| Half-ester 230 to 300 mmol/kg | OK |   |   |   |   |
| Z-average 80 to 130 nm, PDI 0.25 or less | OK |   |   |   |   |
| Free sulfate 0.50 wt% or less | OK |   |   |   |   |
| Calcium 400 mg/kg or less | OK |   |   |   |   |
| Surplus liquor iron under 50, chloride under 100 | OK |   |   |   |   |
| Two totes a week or less | OK |   |   |   |   |
| MH-1 sulfate 1,000 mg/L or less | OK |   |   |   |   |
| Batch day inside 06:00 to 16:30 | OK |   |   |   |   |
| TFF solids 5% or less, volume 350 to 2,000 L | OK |   |   |   |   |
| All W1 liquor has a home | OK |   |   |   |   |
| Loop has converged | OK |   |   |   |   |
| Sheets: Inputs (settings and sources), Calc (the balance), Cases (what-ifs), Streams, Quench, Today (second half 2025), Capital, Bench data, Batch log. |   |   |   |   |   |
| "As reported" is typed in, so you can always see how far a change has moved you from the report. |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |
|---|---|---|---|---|
| Yellow cells can be changed. Cake solids, quench strength and washes are on the Control sheet. |   |   |   |   |
| Input | Value | Unit | Where it comes from | Basis |
| Hydrolysis |   |   |   |   |
| Dry pulp per batch | 60 | kg | TP-114 rev C | Record |
| Water arriving in the pulp | 4.5 | kg | 7% moisture | Record |
| 64% acid solution to dry pulp | 6 | kg/kg | NB-27 part 1. 5:1 fails size and the agitator rating | Bench |
| Acid strength in R-101 | 0.64 | wt frac | TP-114 rev C | Record |
| Purchased acid strength | 0.93 | wt frac | Price file. 98% is 0.98 | Record |
| Quench, spins and washes |   |   |   |   |
| Fresh DI to the last wash (0 = matched to the quench) | 0 | kg | 0 sizes the wash water so that all W1 liquor is used as quench | Choice |
| CNC lost in the first spin | 0.002 | frac | NB-27 part 3 at 0.5 mol/L and above. Trial of 5 Feb: clear centrate | Bench |
| Handling loss (basket heel, lines, drums) | 0.01 | frac | Assumed. Not measured on a basket machine | Assumed |
| Cake density | 1.1 | kg/L | Quote CB-4471 | Quote |
| Basket cake capacity | 75 | L/load | Quote CB-4471 | Quote |
| Time per load | 25 | min | Quote CB-4471 | Quote |
| Diafiltration and water |   |   |   |   |
| CNC during diafiltration | 0.04 | wt frac | TFF-401 limit is 5 wt%. Flux from the run sheets | Choice |
| Stop point: sulfate in permeate | 200 | mg/L | Limit of 0.50 wt% on CNC equals about 263 mg/L at 5 wt% solids | Choice |
| Sulfate passage per diavolume | 0.95 | - | Slope of ln(permeate sulfate), three run sheets | Record |
| Product solids | 0.05 | wt frac | PS-031 | Spec |
| Disperse the cake in saved permeate? (1 yes, 0 DI) | 1 | - | Set to 0 if the trial shows a problem | Choice |
| Membrane area | 14 | m2 | Equipment register | Record |
| RO-501 recovery | 0.75 | frac | Equipment register | Record |
| CIP pre-rinse | 500 | L | TP-114 rev C | Record |
| CIP 1% caustic loop | 400 | L | TP-114 rev C | Record |
| Share of caustic loop renewed per batch | 0.08 | frac | Assumed: drag-out plus bleed. 1.0 = dumped every batch, as now | Assumed |
| CIP final rinse | 700 | L | TP-114 rev C | Record |
| Part of the final rinse kept on city water | 100 | L | Last pass only. The rest is saved permeate | Choice |
| Unlogged draw on the process meter | 937.61 | L/batch | Today sheet. Set to 0 to see the process alone | Record |
| City water quality and limits |   |   |   |   |
| Sulfate in city water | 48 | mg/L | Equipment register, City notice | Record |
| Calcium in city water | 149 | mg/L | Hardness 372 mg/L as CaCO3 x 0.4. All hardness taken as calcium | Record |
| Calcium in DI | 3 | mg/L | Assumed 98% rejection | Assumed |
| Iron in present quench liquor, high end | 5 | mg/kg | Floor notes | Record |
| Chloride in present quench liquor, high end | 10 | mg/kg | Floor notes | Record |
| Present quench liquor per batch | 5315 | kg | 480 acid + 4,800 water + pulp water + sugar | Record |
| Electricity |   |   |   |   |
| R-101 heat and agitation today | 13.2 | kWh/batch | Energy sheet, six batches | Record |
| Extra R-101 agitation as spin feed tank | 5.3 | kWh/batch | 7 h at 0.75 kW, assumed | Assumed |
| RO-501 | 1.35 | kWh/m3 DI | 24.0 kWh on 17.75 m3 | Record |
| TFF-401 pump draw | 6.9 | kW | Equipment register | Record |
| Basket centrifuge draw | 4 | kW | Quote CB-4471 | Quote |
| Chiller COP | 2.6 | - | Equipment register | Record |
| Agitators, transfer pumps, air, N-301 | 25 | kWh/batch | 12.1 + 12.9 today. Held the same, air for diaphragm pumps inside it | Assumed |
| Volumes of trade |   |   |   |   |
| Batches per week | 2 |   | Request of 9 March | Request |
| Fill per 275 gal tote | 1000 | L | 1,041 L brim | Choice |

**Sheet: Calc**

| Calc: the whole balance, one column per case |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Column D is the live case. Other columns change one setting from the reported design so you can compare. All per batch unless marked. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line |   | Unit | Live case | As reported | Cake 7% | Cake 10% | Cake 15% | Quench 20% | Quench 22% | Quench 30% | 2 washes | 4 washes | 98% acid | Acid 7:1 | Acid 6.5:1 |
| Case settings (column D follows the Control and Inputs sheets) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cake solids | cs | wt frac | 0.12 | 0.12 | 0.07 | 0.1 | 0.15 | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 |
| Quench strength | xq | wt frac | 0.25 | 0.25 | 0.25 | 0.25 | 0.25 | 0.2 | 0.22 | 0.3 | 0.25 | 0.25 | 0.25 | 0.25 | 0.25 |
| Washes | N |   | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 2 | 4 | 3 | 3 | 3 |
| Purchased acid strength | af | wt frac | 0.93 | 0.93 | 0.93 | 0.93 | 0.93 | 0.93 | 0.93 | 0.93 | 0.93 | 0.93 | 0.98 | 0.93 | 0.93 |
| Acid to pulp | ra | kg/kg | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 7 | 6.5 |
| Diafiltration solids | df | wt frac | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| Hydrolysis recipe |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 64% acid charged to R-101 | M | kg | 360 | 360 | 360 | 360 | 360 | 360 | 360 | 360 | 360 | 360 | 360 | 420 | 390 |
| H2SO4 in it | AM | kg | 230.4 | 230.4 | 230.4 | 230.4 | 230.4 | 230.4 | 230.4 | 230.4 | 230.4 | 230.4 | 230.4 | 268.8 | 249.6 |
| Strong liquor reused in T-102 | y | kg | 153.529 | 153.529 | 153.529 | 153.529 | 153.529 | 143.014 | 147.042 | 165.714 | 153.529 | 153.529 | 167.671 | 179.118 | 166.323 |
| Purchased acid, as supplied | fr | kg | 206.471 | 206.471 | 206.471 | 206.471 | 206.471 | 216.986 | 212.958 | 194.286 | 206.471 | 206.471 | 192.329 | 240.882 | 223.677 |
| Bench yield at this acid ratio | Y0 | frac | 0.492 | 0.492 | 0.492 | 0.492 | 0.492 | 0.492 | 0.492 | 0.492 | 0.492 | 0.492 | 0.492 | 0.498 | 0.495 |
| Loop solution, pass 1 of 12 (replaces a circular reference) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CNC leaving hydrolysis | C0 | kg | 29.52 | 29.52 | 29.52 | 29.52 | 29.52 | 29.52 | 29.52 | 29.52 | 29.52 | 29.52 | 29.52 | 29.88 | 29.7 |
| Liquor held in each cake | L0 | kg | 216.48 | 216.48 | 392.194 | 265.68 | 167.28 | 216.48 | 216.48 | 216.48 | 216.48 | 216.48 | 216.48 | 219.12 | 217.8 |
| Wash ratio, wash water to held liquor | R0 | kg/kg | 3.2336 | 3.2336 | 1.7848 | 2.6347 | 4.1846 | 3.2336 | 3.2336 | 3.2336 | 3.2336 | 3.2336 | 3.2336 | 3.1946 | 3.214 |
| W1 liquor strength over quench strength | r10 | - | 0.3029 | 0.3029 | 0.5122 | 0.3664 | 0.2365 | 0.3029 | 0.3029 | 0.3029 | 0.2882 | 0.3073 | 0.3029 | 0.3064 | 0.3046 |
| Liquor before quench: acid, pulp water, sugar | H0 | kg | 394.98 | 394.98 | 394.98 | 394.98 | 394.98 | 394.98 | 394.98 | 394.98 | 394.98 | 394.98 | 394.98 | 454.62 | 424.8 |
| Acid before quench, less acid bound as half-ester | A0 | kg | 229.687 | 229.687 | 229.687 | 229.687 | 229.687 | 229.687 | 229.687 | 229.687 | 229.687 | 229.687 | 229.687 | 268.054 | 248.87 |
| Quench liquor if all from W1 | Qa0 | kg | 751.331 | 751.331 | 1073.76 | 826.646 | 685.991 | 1080.81 | 931.047 | 531.677 | 735.839 | 756.121 | 751.331 | 890.382 | 820.683 |
| Fresh DI to the last wash | W0 | kg | 751.331 | 751.331 | 1073.76 | 826.646 | 685.991 | 1080.81 | 931.047 | 531.677 | 735.839 | 756.121 | 751.331 | 890.382 | 820.683 |
| Quench liquor total | Q0 | kg | 751.331 | 751.331 | 1073.76 | 826.646 | 685.991 | 1080.81 | 931.047 | 531.677 | 735.839 | 756.121 | 751.331 | 890.382 | 820.683 |
| Liquor after quench | T0 | kg | 1146.31 | 1146.31 | 1468.74 | 1221.63 | 1080.97 | 1475.79 | 1326.03 | 926.657 | 1130.82 | 1151.1 | 1146.31 | 1345 | 1245.48 |
| Sugar in quenched liquor | s00 | frac | 0.0398 | 0.0398 | 0.0398 | 0.0398 | 0.0398 | 0.0303 | 0.034 | 0.0508 | 0.0398 | 0.0398 | 0.0406 | 0.0337 | 0.0365 |
| Sugar in the 64% acid | sg0 | g/kg | 16.9871 | 16.9871 | 16.9871 | 16.9871 | 16.9871 | 12.0432 | 13.8793 | 23.3877 | 16.9871 | 16.9871 | 18.9011 | 14.3828 | 15.5845 |
| Loop solution, pass 2 of 12 (replaces a circular reference) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CNC leaving hydrolysis | C1 | kg | 29.2791 | 29.2791 | 29.2791 | 29.2791 | 29.2791 | 29.3663 | 29.334 | 29.1861 | 29.2791 | 29.2791 | 29.2454 | 29.6827 | 29.4826 |
| Liquor held in each cake | L1 | kg | 214.714 | 214.714 | 388.994 | 263.512 | 165.915 | 215.353 | 215.116 | 214.032 | 214.714 | 214.714 | 214.466 | 217.673 | 216.205 |
| Wash ratio, wash water to held liquor | R1 | kg/kg | 3.4992 | 3.4992 | 2.7603 | 3.137 | 4.1346 | 5.0188 | 4.3281 | 2.4841 | 3.4271 | 3.5215 | 3.5033 | 4.0905 | 3.7959 |
| W1 liquor strength over quench strength | r11 | - | 0.281 | 0.281 | 0.3511 | 0.3117 | 0.2393 | 0.198 | 0.2288 | 0.3864 | 0.2738 | 0.2826 | 0.2807 | 0.2418 | 0.2599 |
| Liquor before quench: acid, pulp water, sugar | H1 | kg | 395.221 | 395.221 | 395.221 | 395.221 | 395.221 | 395.134 | 395.166 | 395.314 | 395.221 | 395.221 | 395.255 | 454.817 | 425.017 |
| Acid before quench, less acid bound as half-ester | A1 | kg | 229.693 | 229.693 | 229.693 | 229.693 | 229.693 | 229.69 | 229.691 | 229.695 | 229.693 | 229.693 | 229.693 | 268.059 | 248.876 |
| Quench liquor if all from W1 | Qa1 | kg | 728.145 | 728.145 | 806.822 | 760.603 | 688.21 | 939.286 | 841.451 | 603.591 | 720.895 | 729.831 | 727.79 | 814.283 | 770.803 |
| Fresh DI to the last wash | W1 | kg | 736.26 | 736.26 | 900.249 | 783.718 | 687.433 | 988.819 | 872.809 | 578.422 | 726.126 | 739.033 | 736.029 | 840.917 | 788.261 |
| Quench liquor total | Q1 | kg | 728.145 | 728.145 | 806.822 | 760.603 | 688.024 | 939.286 | 841.451 | 593.865 | 720.895 | 729.831 | 727.79 | 814.283 | 770.803 |
| Liquor after quench | T1 | kg | 1123.37 | 1123.37 | 1202.04 | 1155.82 | 1083.24 | 1334.42 | 1236.62 | 989.178 | 1116.12 | 1125.05 | 1123.04 | 1269.1 | 1195.82 |
| Sugar in quenched liquor | s01 | frac | 0.0401 | 0.0401 | 0.0401 | 0.0401 | 0.0401 | 0.0305 | 0.0342 | 0.0514 | 0.0401 | 0.0401 | 0.0409 | 0.0339 | 0.0368 |
| Sugar in the 64% acid | sg1 | g/kg | 17.1208 | 17.1208 | 17.1208 | 17.1208 | 17.1208 | 12.1037 | 13.9637 | 23.6428 | 17.1208 | 17.1208 | 19.0707 | 14.4767 | 15.696 |
| Loop solution, pass 3 of 12 (replaces a circular reference) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CNC leaving hydrolysis | C2 | kg | 29.2768 | 29.2768 | 29.2768 | 29.2768 | 29.2768 | 29.3653 | 29.3325 | 29.1831 | 29.2768 | 29.2768 | 29.2424 | 29.681 | 29.4806 |
| Liquor held in each cake | L2 | kg | 214.696 | 214.696 | 388.963 | 263.491 | 165.902 | 215.345 | 215.105 | 214.01 | 214.696 | 214.696 | 214.444 | 217.661 | 216.191 |
| Wash ratio, wash water to held liquor | R2 | kg/kg | 3.4293 | 3.4293 | 2.3145 | 2.9744 | 4.1436 | 4.5918 | 4.0576 | 2.7028 | 3.3821 | 3.4422 | 3.4323 | 3.8634 | 3.6461 |
| W1 liquor strength over quench strength | r12 | - | 0.2864 | 0.2864 | 0.4116 | 0.3276 | 0.2388 | 0.216 | 0.2437 | 0.358 | 0.277 | 0.289 | 0.2862 | 0.2555 | 0.2701 |
| Liquor before quench: acid, pulp water, sugar | H2 | kg | 395.223 | 395.223 | 395.223 | 395.223 | 395.223 | 395.135 | 395.168 | 395.317 | 395.223 | 395.223 | 395.258 | 454.819 | 425.019 |
| Acid before quench, less acid bound as half-ester | A2 | kg | 229.693 | 229.693 | 229.693 | 229.693 | 229.693 | 229.69 | 229.691 | 229.695 | 229.693 | 229.693 | 229.694 | 268.059 | 248.876 |
| Quench liquor if all from W1 | Qa2 | kg | 733.716 | 733.716 | 889.713 | 778.643 | 687.75 | 960.885 | 857.927 | 576.804 | 724.117 | 736.394 | 733.431 | 829.3 | 781.628 |
| Fresh DI to the last wash | W2 | kg | 734.607 | 734.607 | 893.401 | 780.419 | 687.639 | 970.662 | 863.136 | 577.37 | 724.82 | 737.317 | 734.34 | 833.366 | 783.95 |
| Quench liquor total | Q2 | kg | 733.716 | 733.716 | 889.713 | 778.643 | 687.723 | 960.885 | 857.927 | 576.804 | 724.117 | 736.394 | 733.431 | 829.3 | 781.628 |
| Liquor after quench | T2 | kg | 1128.94 | 1128.94 | 1284.94 | 1173.87 | 1082.95 | 1356.02 | 1253.09 | 972.121 | 1119.34 | 1131.62 | 1128.69 | 1284.12 | 1206.65 |
| Sugar in quenched liquor | s02 | frac | 0.0401 | 0.0401 | 0.0401 | 0.0401 | 0.0401 | 0.0305 | 0.0342 | 0.0514 | 0.0401 | 0.0401 | 0.0409 | 0.0339 | 0.0368 |
| Sugar in the 64% acid | sg2 | g/kg | 17.1221 | 17.1221 | 17.1221 | 17.1221 | 17.1221 | 12.1041 | 13.9644 | 23.6451 | 17.1221 | 17.1221 | 19.0726 | 14.4775 | 15.697 |
| Loop solution, pass 4 of 12 (replaces a circular reference) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CNC leaving hydrolysis | C3 | kg | 29.2767 | 29.2767 | 29.2767 | 29.2767 | 29.2767 | 29.3653 | 29.3325 | 29.1831 | 29.2767 | 29.2767 | 29.2423 | 29.681 | 29.4806 |
| Liquor held in each cake | L3 | kg | 214.696 | 214.696 | 388.962 | 263.491 | 165.902 | 215.345 | 215.105 | 214.009 | 214.696 | 214.696 | 214.444 | 217.661 | 216.191 |
| Wash ratio, wash water to held liquor | R3 | kg/kg | 3.4216 | 3.4216 | 2.2969 | 2.9618 | 4.1449 | 4.5075 | 4.0126 | 2.6979 | 3.376 | 3.4342 | 3.4244 | 3.8287 | 3.6262 |
| W1 liquor strength over quench strength | r13 | - | 0.2871 | 0.2871 | 0.4143 | 0.3289 | 0.2387 | 0.22 | 0.2463 | 0.3586 | 0.2774 | 0.2897 | 0.2868 | 0.2577 | 0.2716 |

… (227 more rows and more columns in the original file)

**Sheet: Cases**

| One change at a time from the reported design |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Live. The first two rows are your case and the design in the report. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | CNC shipped, kg/batch | City water, process, L/kg | City water, meter, L/kg | Acid bought, kg/kg | Caustic bought, kg/kg | Electricity, kWh/kg | MH-1 sulfate, mg/L | R-101 volume, L | Half-ester, mmol/kg | Z-average, nm | Totes per week | Batch day, h | Checks failed | Failed checks |
| Live case | 28.5126 | 106.17 | 139.054 | 6.7483 | 0.0483 | 5.2679 | 688.069 | 964.351 | 239.894 | 116.787 | 1.2753 | 9.9167 | 0 |   |
| As reported | 28.5126 | 106.17 | 139.054 | 6.7483 | 0.0483 | 5.2679 | 688.069 | 964.351 | 239.894 | 116.787 | 1.2753 | 9.9167 | 0 |   |
| Cake 7% | 28.7341 | 163.764 | 196.394 | 6.6962 | 0.1541 | 7.6196 | 1392.38 | 1097.77 | 239.894 | 116.787 | 1.2503 | 14.9167 | 3 | R-101 too full; MH-1; day length; |
| Cake 10% | 28.6541 | 125.664 | 158.386 | 6.7149 | 0.0693 | 6.0637 | 830.892 | 1002.71 | 239.894 | 116.787 | 1.2703 | 11.5833 | 1 | day length; |
| Cake 15% | 27.7502 | 102.267 | 136.055 | 6.9336 | 0.0343 | 4.6752 | 471.897 | 925.203 | 239.894 | 116.787 | 1.2788 | 9.9167 | 1 | last-wash loss; |
| Quench 20% | 26.7648 | 115.712 | 150.744 | 7.5543 | 0.033 | 4.8118 | 429.708 | 1201.43 | 240.363 | 116.787 | 1.7436 | 9.9167 | 2 | R-101 too full; last-wash loss; |
| Quench 22% | 27.7157 | 110.258 | 144.087 | 7.16 | 0.0376 | 4.9548 | 512.033 | 1093.96 | 240.189 | 116.787 | 1.5313 | 9.9167 | 2 | R-101 too full; last-wash loss; |
| Quench 30% | 28.6323 | 123.247 | 155.994 | 6.3243 | 0.0806 | 5.9277 | 951.093 | 803.569 | 238.942 | 116.787 | 0.9575 | 9.9167 | 1 | over 25%; |
| 2 washes | 28.8031 | 145.47 | 178.022 | 6.6802 | 0.1172 | 6.3154 | 1213.66 | 956.149 | 239.894 | 116.787 | 1.2589 | 8.3333 | 1 | MH-1; |
| 4 washes | 25.5808 | 106.043 | 142.696 | 7.5216 | 0.0309 | 4.7855 | 399.637 | 966.634 | 239.894 | 116.787 | 1.2799 | 11.5 | 2 | last-wash loss; day length; |
| 98% acid | 28.4773 | 106.143 | 139.068 | 6.6324 | 0.0482 | 5.2694 | 687.804 | 963.877 | 239.711 | 116.787 | 1.2513 | 9.9167 | 0 |   |
| Acid 7:1 | 28.5422 | 108.235 | 141.085 | 7.8625 | 0.0419 | 5.1189 | 582.962 | 1098.64 | 248.102 | 107.274 | 1.4942 | 9.9167 | 2 | R-101 too full; last-wash loss; |
| Acid 6.5:1 | 28.5555 | 106.973 | 139.807 | 7.2985 | 0.0447 | 5.1845 | 631.234 | 1031.56 | 244.006 | 112.031 | 1.3848 | 9.9167 | 0 |   |
| Acid 8:1 | 28.3588 | 111.416 | 144.478 | 9.0419 | 0.0376 | 5.2687 | 509.02 | 1232.35 | 252.683 | 102.353 | 1.7126 | 11.5833 | 3 | R-101 too full; last-wash loss; day length; |
| TFF at 3% | 28.5126 | 117.68 | 150.564 | 6.7483 | 0.0483 | 5.2283 | 595.27 | 964.351 | 239.894 | 116.787 | 1.2753 | 9.9167 | 0 |   |
| TFF at 4.5% | 28.5126 | 104.825 | 137.709 | 6.7483 | 0.0483 | 5.3997 | 701.263 | 964.351 | 239.894 | 116.787 | 1.2753 | 9.9167 | 0 |   |

**Sheet: Streams**

| Stream table, kg per batch, steady state (live case) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Numbers match the flow diagram in the report. CNC lost to wash liquor is booked out with the surplus liquor: no credit is taken for catching it again. |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Stream | From | To | Total, kg | Water | H2SO4 | Sugar | CNC, dry | Sulfate salts (as Na2SO4) | NaOH | Litres, about | Remarks |
| 1 | Dissolving pulp, as received | Store | R-101 | 64.5 | 4.5 | 0 | 0 | 60 | 0 | 0 |   | Dry pulp shown in the CNC column |
| 2 | Purchased acid | Tote | T-102 | 206.471 | 14.4529 | 192.018 | 0 | 0 | 0 | 0 | 112.826 |   |
| 3 | Strong liquor reused | T-211 | T-102 | 153.625 | 108.983 | 38.3824 | 6.164 | 0.096 | 0 | 0 | 128.578 |   |
| 4 | 64% acid | T-102 | R-101 | 360.096 | 123.436 | 230.4 | 6.164 | 0.096 | 0 | 0 | 233.766 | Titrate. Sugar upsets the density check |
| 5 | W1 liquor to quench | T-212 | R-101 | 734.837 | 673.236 | 52.7181 | 8.4662 | 0.4176 | 0 | 0 | 699.447 | 8 to 10 °C |
| 6 | Quenched slurry | R-101 | CF-202 | 1159.43 | 801.879 | 282.411 | 45.3534 | 29.7904 | 0 | 0 | 964.351 | 20 °C or below |
| 7 | Strong liquor | CF-202 | T-211 | 915.519 | 649.477 | 228.737 | 36.7337 | 0.5722 | 0 | 0 | 766.249 |   |
| 8 | Surplus strong liquor | T-211 | Upper Volga | 761.894 | 540.494 | 190.354 | 30.5697 | 0.4762 | 0 | 0 | 637.672 | In 275 gal totes |
| 9 | First cake | CF-202 | T-210 | 243.914 | 152.402 | 53.674 | 8.6197 | 29.2182 | 0 | 0 | 221.793 |   |
| 10 | DI to last wash | RO-501 | T-210 | 734.42 | 734.42 | 0 | 0 | 0 | 0 | 0 | 734.42 |   |
| 11 | W3 liquor | CF-202 | T-204 | 734.42 | 730.625 | 3.2699 | 0.5251 | 0 | 0 | 0 | 734.42 | Used as W2 water. With four washes the W4 liquor (not listed) feeds W3 |
| 12 | W2 liquor | CF-202 | T-203 | 734.42 | 717.643 | 14.4554 | 2.3214 | 0 | 0 | 0 | 734.42 | Used as W1 water |
| 13 | Washed cake | CF-202 | TFF-401 | 243.497 | 213.587 | 0.9559 | 0.1535 | 28.8006 | 0 | 0 | 232.696 |   |
| 14 | 50% NaOH to pH 7 | Drum | TFF-401 | 2.112 | 1.056 | 0 | 0 | 0 | 0 | 1.056 | 1.3804 |   |
| 15 | Saved permeate to disperse cake | T-201 | TFF-401 | 474.406 | 474.239 | 0 | 0 | 0 | 0.1663 | 0 | 474.406 | Last and cleanest cut |
| 16 | DI to diafiltration | RO-501 | TFF-401 | 1436.97 | 1436.97 | 0 | 0 | 0 | 0 | 0 | 1436.97 |   |
| 17 | Permeate, all | TFF-401 | T-201 | 1580.97 | 1579.44 | 0 | 0.1535 | 0 | 1.378 | 0 | 1580.97 | Split: 15, 19 and the small balance to N-301 |
| 18 | Product shipped, 5 wt% slurry | TFF-401 | Drums | 570.251 | 541.568 | 0 | 0 | 28.5126 | 0.1709 | 0 | 570.251 |   |
| 19 | Saved permeate to CIP | T-201 | CIP | 1100 | 1098.8 | 0 | 0 | 0 | 1.2046 | 0 | 1100 | First cuts |
| 20 | City water to CIP | Meter | CIP | 132 | 132 | 0 | 0 | 0 | 0 | 0 | 132 |   |
| 21 | 50% NaOH to CIP loop | Drum | CIP | 0.64 | 0.32 | 0 | 0 | 0 | 0 | 0.32 | 0.4183 | 8% of the loop per batch |
| 22 | RO reject | RO-501 | N-301 | 723.796 | 723.591 | 0 | 0 | 0 | 0.2055 | 0 | 723.796 |   |
| 23 | 93% acid to N-301 | Tote | N-301 | 0.4219 | 0.0295 | 0.3923 | 0 | 0 | 0 | 0 | 0.2305 | To pH 7 to 8 |
| 24 | Treated water to MH-1 | N-301 | City sewer | 1962.36 | 1959.92 | 0 | 0.1535 | 0.288 | 1.9965 | 0 | 1962.36 | One release per batch, after a sulfate test |
| 25 | City water to RO-501 | Meter | RO-501 | 2895.19 | 2894.98 | 0 | 0 | 0 | 0.2055 | 0 | 2895.19 |   |
| 26 | Slurry left on equipment | TFF-401 | CIP | 5.7601 | 5.4704 | 0 | 0 | 0.288 | 0.0017 | 0 | 5.7601 | 1% handling loss, rinsed out in CIP |
| Closures, in less out, kg |   |   |   |   |   |   |   |   |   |   |   |   |
|   | T-102 total: 2 + 3 - 4 |   |   | 0 |   |   |   |   |   |   |   |   |
|   | R-101 total: 1 + 4 + 5 - 6 (plus DI top-up, if any) |   |   | 0 |   |   |   |   |   |   |   |   |
|   | First spin total: 6 - 7 - 9 |   |   | 0 |   |   |   |   |   |   |   |   |
|   | Washes total: 9 + 10 - 5 - 13 (less W1 liquor with no home) |   |   | 0 |   |   |   |   |   |   |   |   |
|   | T-211 total: 7 - 3 - 8 |   |   | 0 |   |   |   |   |   |   |   |   |
|   | TFF-401 total: 13 + 14 + 15 + 16 - 17 - 18 - 26 |   |   | -0 |   |   |   |   |   |   |   |   |
|   | Sulfuric acid, whole plant: 2 - 8 - 13 - bound as half-ester |   |   | 0 |   |   |   |   |   |   |   |   |
|   | Sulfate in water: 13 + 23 + city water - 18 - 24, as SO4 |   |   | 0 |   |   |   |   |   |   |   |   |
|   | TFF-401 total is taken with 1 L of permeate at 1 kg. Sulfuric acid bound as half-ester (about 0.7 kg) appears under Water in stream 6. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Quench**

| Quench in R-101, minute by minute (live case) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| W1 liquor goes into the hydrolysis mass with the jacket on glycol. Shows temperature, strength and half-ester lost. |   |   |   |   |   |   |   |   |   |   |   |   |
| W1 liquor fed over | 20 | min | 1 in. pump, about 35 L/min |   | Peak temperature, °C | 46.6393 |   |   |   |   |   |   |
| W1 liquor temperature | 10 | °C | Held cold in R-101 between batches |   | Minutes to 20 °C | 27 |   |   |   |   |   |   |
| Jacket coefficient, glycol | 0.25 | kW/m2/K | Assumed for glass-lined steel. Measure it |   | Half-ester lost in quench, % | 1.3358 |   |   |   |   |   |   |
| Chiller duty available | 25 | kW | 35 kW nameplate less other loads |   | Lost while waiting for the first spin, % | 0.2478 |   |   |   |   |   |   |
| Jacket shut off at | 15 | °C |   |   | Total half-ester lost, fraction | 0.0158 |   |   |   |   |   |   |
|   |   |   |   |   | Heat removed by 90 min, kWh | 16.3037 |   |   |   |   |   |   |
| Above 35 wt% the bench has no data. The 35% rate is used there. The reaction is still running at that point in any case, so prove this on the bench loop. |   |   |   |   |   |   |   |   |   |   |   |   |
| Minute | Share fed | H2SO4, kg | Water, kg | Sugar + CNC, kg | Heat of mixing, kJ | Jacket duty, kWh | Temp, °C | Liquor strength, wt% | ln loss, %/4 h | Loss rate, %/h | Cumulative loss, % | Integral heat, kJ |
| 0 | 0 | 229.693 | 128.643 | 66.164 | 0 | 0 | 45 | 58.1172 | 3.4047 | 7.5265 | 0 | 110085 |
| 1 | 0.05 | 232.329 | 162.305 | 66.5873 | 8147.42 | 0.3258 | 46.6393 | 53.7867 | 3.4842 | 8.149 | 0.1306 | 120191 |
| 2 | 0.1 | 234.964 | 195.967 | 67.0106 | 6090.59 | 0.3614 | 46.2343 | 50.1348 | 3.4646 | 7.9912 | 0.2651 | 128239 |
| 3 | 0.15 | 237.6 | 229.629 | 67.4339 | 4725.34 | 0.3826 | 44.9055 | 47.0136 | 3.4001 | 7.4919 | 0.3942 | 134922 |
| 4 | 0.2 | 240.236 | 263.291 | 67.8572 | 3772.88 | 0.3959 | 43.1825 | 44.3153 | 3.3157 | 6.8851 | 0.514 | 140653 |
| 5 | 0.25 | 242.872 | 296.952 | 68.2805 | 3082.02 | 0.4047 | 41.3256 | 41.9593 | 3.2236 | 6.2796 | 0.6237 | 145692 |
| 6 | 0.3 | 245.508 | 330.614 | 68.7038 | 2565 | 0.4108 | 39.465 | 39.8844 | 3.1302 | 5.7199 | 0.7237 | 150215 |
| 7 | 0.35 | 248.144 | 364.276 | 69.1271 | 2168.01 | 0.4154 | 37.6646 | 38.0431 | 3.0389 | 5.2204 | 0.8148 | 154341 |
| 8 | 0.4 | 250.78 | 397.938 | 69.5505 | 1856.57 | 0.4167 | 35.9581 | 36.3981 | 2.9513 | 4.7825 | 0.8982 | 158155 |
| 9 | 0.45 | 253.416 | 431.599 | 69.9738 | 1607.74 | 0.4167 | 34.3575 | 34.9196 | 2.8605 | 4.3678 | 0.9744 | 161721 |
| 10 | 0.5 | 256.052 | 465.261 | 70.3971 | 1405.79 | 0.4167 | 32.8634 | 33.5835 | 2.6508 | 3.5413 | 1.0404 | 165084 |
| 11 | 0.55 | 258.688 | 498.923 | 70.8204 | 1239.64 | 0.4167 | 31.4721 | 32.3702 | 2.4509 | 2.8996 | 1.094 | 168282 |
| 12 | 0.6 | 261.324 | 532.585 | 71.2437 | 1101.31 | 0.4167 | 30.1775 | 31.2635 | 2.2605 | 2.397 | 1.1382 | 171341 |
| 13 | 0.65 | 263.959 | 566.246 | 71.667 | 984.906 | 0.4167 | 28.9729 | 30.2499 | 2.0794 | 1.9999 | 1.1748 | 174283 |
| 14 | 0.7 | 266.595 | 599.908 | 72.0903 | 886.032 | 0.4167 | 27.8511 | 29.3182 | 1.854 | 1.5963 | 1.2048 | 177127 |
| 15 | 0.75 | 269.231 | 633.57 | 72.5136 | 801.334 | 0.4167 | 26.8053 | 28.4588 | 1.6167 | 1.2591 | 1.2286 | 179886 |
| 16 | 0.8 | 271.867 | 667.232 | 72.9369 | 728.228 | 0.4167 | 25.8291 | 27.6637 | 1.3862 | 0.9999 | 1.2474 | 182572 |
| 17 | 0.85 | 274.503 | 700.894 | 73.3602 | 664.689 | 0.4167 | 24.9166 | 26.9258 | 1.1629 | 0.7998 | 1.2624 | 185194 |
| 18 | 0.9 | 277.139 | 734.555 | 73.7836 | 609.118 | 0.4167 | 24.0622 | 26.2392 | 0.9468 | 0.6444 | 1.2744 | 187761 |
| 19 | 0.95 | 279.775 | 768.217 | 74.2069 | 560.237 | 0.4167 | 23.2611 | 25.5988 | 0.7379 | 0.5229 | 1.2842 | 190279 |
| 20 | 1 | 282.411 | 801.879 | 74.6302 | 517.013 | 0.4167 | 22.5087 | 25 | 0.5362 | 0.4274 | 1.2921 | 192754 |
| 21 | 1 | 282.411 | 801.879 | 74.6302 | 0 | 0.4167 | 22.1203 | 25 | 0.4981 | 0.4114 | 1.2991 | 192754 |
| 22 | 1 | 282.411 | 801.879 | 74.6302 | 0 | 0.4167 | 21.7319 | 25 | 0.4599 | 0.396 | 1.3058 | 192754 |
| 23 | 1 | 282.411 | 801.879 | 74.6302 | 0 | 0.4167 | 21.3435 | 25 | 0.4216 | 0.3811 | 1.3123 | 192754 |
| 24 | 1 | 282.411 | 801.879 | 74.6302 | 0 | 0.4167 | 20.9551 | 25 | 0.3831 | 0.3667 | 1.3185 | 192754 |
| 25 | 1 | 282.411 | 801.879 | 74.6302 | 0 | 0.4167 | 20.5667 | 25 | 0.3446 | 0.3529 | 1.3245 | 192754 |
| 26 | 1 | 282.411 | 801.879 | 74.6302 | 0 | 0.4134 | 20.1814 | 25 | 0.3063 | 0.3396 | 1.3303 | 192754 |
| 27 | 1 | 282.411 | 801.879 | 74.6302 | 0 | 0.406 | 19.8029 | 25 | 0.2686 | 0.327 | 1.3358 | 192754 |
| 28 | 1 | 282.411 | 801.879 | 74.6302 | 0 | 0.3987 | 19.4313 | 25 | 0.2314 | 0.3151 | 1.3412 | 192754 |
| 29 | 1 | 282.411 | 801.879 | 74.6302 | 0 | 0.3916 | 19.0662 | 25 | 0.1948 | 0.3038 | 1.3463 | 192754 |
| 30 | 1 | 282.411 | 801.879 | 74.6302 | 0 | 0.3846 | 18.7077 | 25 | 0.1588 | 0.293 | 1.3513 | 192754 |
| 31 | 1 | 282.411 | 801.879 | 74.6302 | 0 | 0.3777 | 18.3556 | 25 | 0.1234 | 0.2828 | 1.3561 | 192754 |
| 32 | 1 | 282.411 | 801.879 | 74.6302 | 0 | 0.371 | 18.0098 | 25 | 0.0885 | 0.2731 | 1.3607 | 192754 |
| 33 | 1 | 282.411 | 801.879 | 74.6302 | 0 | 0.3644 | 17.6701 | 25 | 0.0541 | 0.2639 | 1.3652 | 192754 |
| 34 | 1 | 282.411 | 801.879 | 74.6302 | 0 | 0.3578 | 17.3366 | 25 | 0.0203 | 0.2551 | 1.3695 | 192754 |
| 35 | 1 | 282.411 | 801.879 | 74.6302 | 0 | 0.3515 | 17.009 | 25 | -0.013 | 0.2468 | 1.3737 | 192754 |
| 36 | 1 | 282.411 | 801.879 | 74.6302 | 0 | 0.3452 | 16.6872 | 25 | -0.0458 | 0.2388 | 1.3778 | 192754 |
| 37 | 1 | 282.411 | 801.879 | 74.6302 | 0 | 0.339 | 16.3712 | 25 | -0.078 | 0.2312 | 1.3817 | 192754 |
| 38 | 1 | 282.411 | 801.879 | 74.6302 | 0 | 0.3329 | 16.0608 | 25 | -0.1098 | 0.224 | 1.3855 | 192754 |
| 39 | 1 | 282.411 | 801.879 | 74.6302 | 0 | 0.327 | 15.756 | 25 | -0.1411 | 0.2171 | 1.3892 | 192754 |
| 40 | 1 | 282.411 | 801.879 | 74.6302 | 0 | 0.3212 | 15.4566 | 25 | -0.1718 | 0.2105 | 1.3927 | 192754 |
| 41 | 1 | 282.411 | 801.879 | 74.6302 | 0 | 0.3154 | 15.1626 | 25 | -0.2021 | 0.2043 | 1.3962 | 192754 |
| 42 | 1 | 282.411 | 801.879 | 74.6302 | 0 | 0.3098 | 14.8738 | 25 | -0.2319 | 0.1983 | 1.3995 | 192754 |
| 43 | 1 | 282.411 | 801.879 | 74.6302 | 0 | 0 | 14.8738 | 25 | -0.2319 | 0.1983 | 1.4028 | 192754 |
| 44 | 1 | 282.411 | 801.879 | 74.6302 | 0 | 0 | 14.8738 | 25 | -0.2319 | 0.1983 | 1.4061 | 192754 |
| 45 | 1 | 282.411 | 801.879 | 74.6302 | 0 | 0 | 14.8738 | 25 | -0.2319 | 0.1983 | 1.4094 | 192754 |
| 46 | 1 | 282.411 | 801.879 | 74.6302 | 0 | 0 | 14.8738 | 25 | -0.2319 | 0.1983 | 1.4127 | 192754 |
| 47 | 1 | 282.411 | 801.879 | 74.6302 | 0 | 0 | 14.8738 | 25 | -0.2319 | 0.1983 | 1.416 | 192754 |
| 48 | 1 | 282.411 | 801.879 | 74.6302 | 0 | 0 | 14.8738 | 25 | -0.2319 | 0.1983 | 1.4194 | 192754 |
| 49 | 1 | 282.411 | 801.879 | 74.6302 | 0 | 0 | 14.8738 | 25 | -0.2319 | 0.1983 | 1.4227 | 192754 |

… (41 more rows in the original file)

**Sheet: Today**

| What the plant did, July to December 2025 |   |   |   |
|---|---|---|---|
| Every figure is a live sum over the Batch log sheet. The lost batch (LR-25-041) is in the totals because you paid for it. |   |   |   |
| Item | Value | Unit | How |
| Batches started | 44 |   | Log |
| Batches shipped | 43 |   | LR-25-041 over-cooked after the power cut, dumped |
| Dry CNC shipped | 1181.03 | kg | Slurry x solids |
| Dry CNC per good batch | 27.4658 | kg |   |
| Sulfuric acid, 100% basis, per kg shipped | 11.4431 | kg/kg | 93% acid, all 44 batches |
| Caustic, 100% basis, per kg shipped | 9.5811 | kg/kg | 50% NaOH column plus 4 kg CIP per shipped batch |
| Electricity per kg shipped | 12.0996 | kWh/kg | Process submeters, all 44 batches |
| City water, first reading to last | 1,534,234.97 | L | One run of the meter, 7 July to 18 December |
| City water off the meter per kg shipped | 1299.07 | L/kg | This is the number your targets use |
| Average draw between one batch end and the next start | 247.69 | gal | 42 gaps. No log entry explains it |
| Same, litres | 937.61 | L/batch |   |
| Same, per kg shipped today | 34.1374 | L/kg | Lost in the noise today. Large against a 120 target |
| Batches started per batch shipped | 1.0233 |   | Used to carry a lost batch into the signed numbers |
| Half-ester, average | 258.116 | mmol/kg |   |
| Half-ester, batch-to-batch standard deviation | 4.0072 | mmol/kg |   |
| Z-average, average | 103.861 | nm |   |
| Sulfate at MH-1, average of six composites | 8631.67 | mg/L | City limit is 1,000 from 1 July 2026 |
| BOD5 at MH-1, average of six composites | 904.167 | mg/L |   |
| Flow through MH-1 per batch, average of six | 34.9667 | m3 |   |

**Sheet: Capital**

| Equipment in place, against \$75,000 |   |   |   |   |   |
|---|---|---|---|---|---|
| Item | Use | Qty | Each, \$ | Total, \$ | Source |
| Refurbished 30 in. basket centrifuge, Halar lined (CF-202) | All four spins | 1 | 46800 | 46800 | CB-4471 item 1 |
| Freight, rigging, hook-up |   | 1 | 6900 | 6900 | CB-4471 item 1 |
| Vertical tank, 1,000 L HDPE | T-210 reslurry, T-211 strong liquor, T-212 W1 liquor | 3 | 1380 | 4140 | Driftless, Jan 2026 |
| Containment basin | Under T-211 and T-212 | 2 | 690 | 1380 | Driftless, Jan 2026 |
| Diaphragm pump, PVDF and PTFE | P-210 slurry, P-211 liquors | 2 | 2150 | 4300 | Driftless, Jan 2026 |
| Diaphragm pump, 316L and EPDM | P-203, weak liquors and permeate | 1 | 980 | 980 | Driftless, Jan 2026 |
| Acid piping kit, CPVC |   | 1 | 3900 | 3900 | Driftless, Jan 2026 |
| In-line conductivity cell | On the CF-202 centrate line | 1 | 1240 | 1240 | Driftless, Jan 2026 |
| IBC tote, reconditioned, UN rated | Seven for liquor, one for the CIP caustic loop | 8 | 165 | 1320 | Price file |
| Committed to quotes |   |   |   | 70960 |   |
| Held back for surprises |   |   |   | 4040 |   |
| Ceiling |   |   |   | 75000 |   |
| Release |   |   |   |   |   |
| Stage | When |   |   | Amount, \$ | What for |
| 1 | 27 March |   |   | 21480 | 40% with the basket order. CB-4471 terms, taken on the installed price |
| 2 | 24 April |   |   | 17260 | Tanks, pumps, piping, cell, totes. Two weeks from stock |
| 3 | 8 May |   |   | 32220 | Basket balance, before shipment |
| 4 | As needed |   |   | 4040 | Held back. Spent only with your agreement |
|   |   |   |   | 75000 | Total |

**Sheet: Bench data**

| Data the balance looks up |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bench study NB-27, TFF-401 run sheets, and handbook densities. Change only if new data come in. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| NB-27 part 1, replicate averages at 45 °C, 90 min, 64.0 wt% acid |   |   |   |   |   | TFF-401 flux at 1.5 bar, 25 °C (average of LR-25-049, 057, 065) |   | NB-27 part 2, half-ester lost in 4 h, % |   |   |   |   |   |   |   |
| Acid:pulp, kg/kg | CNC yield, % of pulp | Half-ester, mmol/kg | Z-avg, nm | PDI | Viscosity, cP | CNC, wt% | Flux, L/m2/h | Temp, °C | 1000/T(K) | 15 wt% | 20 wt% | 25 wt% | 30 wt% | 35 wt% | ln 15 |
| 5 | 45.9 | 232.5 | 144.5 | 0.285 | 5200 | 1.38 | 40.61 | 15 | 3.4704 | 0.4 | 0.5 | 0.9 | 3.4 | 6.3 | -0.9163 |
| 6 | 49.2 | 246.333 | 118.667 | 0.2133 | 2900 | 2 | 31.83 | 25 | 3.354 | 0.7 | 1.1 | 1.8 | 5.1 | 9.6 | -0.3567 |
| 7 | 49.8 | 254.5 | 109 | 0.195 | 2100 | 2.5 | 26.3 | 35 | 3.2452 | 2.1 | 3.4 | 5.7 | 11.3 | 19.2 | 0.7419 |
| 8 | 50.35 | 259 | 104 | 0.185 | 1500 | 3 | 22.27 | 45 | 3.1432 | 5.6 | 8.3 | 13.9 | 22 |   | 1.7228 |
|   |   |   |   |   |   | 3.5 | 18.2 |   |   |   |   |   |   |   |   |
| NB-27 part 4, sugar in the 64% acid |   |   |   |   |   | 4 | 15.03 | Strength, wt% | 15 | 20 | 25 | 30 | 35 |   |   |
| Sugar, g/kg | CNC yield, % | Half-ester, mmol/kg | Colour, APHA |   |   | 4.5 | 12.03 | Slope | -8.2339 | -8.7487 | -8.5668 | -5.8449 | -4.932 |   |   |
| 0 | 50.2 | 259 | 18 |   |   | 5 | 9.63 | Intercept | 27.4963 | 29.5842 | 29.5115 | 21.3989 | 18.907 |   |   |
| 10 | 50 | 257 | 22 |   |   |   |   |   |   |   |   |   |   |   |   |
| 20 | 49.7 | 256 | 27 |   |   | Sulfuric acid density, 20 °C (handbook) |   |   |   |   |   |   |   |   |   |
| 25 | 49.6 | 255 | 31 |   |   | H2SO4, wt% | kg/L |   |   |   |   |   |   |   |   |
| 35 | 48.4 | 251 | 58 |   |   | 0 | 0.998 |   |   |   |   |   |   |   |   |
| 50 | 46.9 | 247 | 112 |   |   | 5 | 1.032 |   |   |   |   |   |   |   |   |
| 100 | 42.3 | 236 | 310 |   |   | 10 | 1.066 |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   | 15 | 1.102 |   |   |   |   |   |   |   |   |
| NB-27 part 3, CNC lost to centrate in one spin (sorted low to high acid) |   |   |   |   |   | 20 | 1.139 |   |   |   |   |   |   |   |   |
| H2SO4, g/L | CNC lost, % | ln(acid) | ln(loss) |   |   | 25 | 1.178 |   |   |   |   |   |   |   |   |
| 0.2 | 46 | -1.6094 | 3.8286 |   |   | 30 | 1.218 |   |   |   |   |   |   |   |   |
| 0.49 | 27 | -0.7133 | 3.2958 |   |   | 40 | 1.303 |   |   |   |   |   |   |   |   |
| 0.98 | 14.2 | -0.0202 | 2.6532 |   |   | 50 | 1.395 |   |   |   |   |   |   |   |   |
| 1.47 | 9.1 | 0.3853 | 2.2083 |   |   | 64 | 1.54 |   |   |   |   |   |   |   |   |
| 2.45 | 4.4 | 0.8961 | 1.4816 |   |   |   |   |   |   |   |   |   |   |   |   |
| 3.43 | 2.1 | 1.2326 | 0.7419 |   |   |   |   |   |   |   |   |   |   |   |   |
| 4.9 | 0.8 | 1.5892 | -0.2231 |   |   |   |   |   |   |   |   |   |   |   |   |
| 6.87 | 0.5 | 1.9272 | -0.6931 |   |   |   |   |   |   |   |   |   |   |   |   |
| 9.81 | 0.3 | 2.2834 | -1.204 |   |   |   |   |   |   |   |   |   |   |   |   |
| 19.62 | 0.2 | 2.9765 | -1.6094 |   |   |   |   |   |   |   |   |   |   |   |   |
| 49.04 | 0.2 | 3.8926 | -1.6094 |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Batch log**

| CNC-Na for Loess Ridge (PS-031) - batch log, July to December 2025 (copied unchanged; columns AB and AC added) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Batch | Start date | Pulp lot | Pulp as received, kg | Pulp moisture, % | 93% H2SO4 charged, kg | DI to acid make-down, L | Hydrolysis temp, °C | Hydrolysis time, min | Quench water (city), L | Decant to N-301, L | W1 water (city), L | W2 water (city), L | W3 water (city), L | 50% NaOH, total for batch, kg | DI to TFF, L |
| LR-25-023 | 2025-07-07 | SP-1187 | 64.5 | 6.9 | 331.3 | 152 | 45 | 90 | 4750 | 2960 | 1480 | 1490 | 1500 | 502 | 17650 |
| LR-25-024 | 2025-07-10 | SP-1187 | 64.4 | 6.9 | 330.3 | 149 | 45 | 90 | 4850 | 2930 | 1510 | 1530 | 1500 | 505 | 17700 |
| LR-25-025 | 2025-07-14 | SP-1187 | 64.9 | 7.2 | 330.7 | 149 | 45 | 90 | 4840 | 3060 | 1470 | 1520 | 1480 | 507 | 17490 |
| LR-25-026 | 2025-07-17 | SP-1187 | 64.5 | 6.9 | 330.5 | 150 | 45 | 90 | 4850 | 2920 | 1500 | 1490 | 1490 | 505 | 17600 |
| LR-25-027 | 2025-07-21 | SP-1187 | 64.3 | 7 | 329.5 | 150 | 45 | 90 | 4830 | 2990 | 1510 | 1530 | 1490 | 515 | 17510 |
| LR-25-028 | 2025-07-24 | SP-1187 | 64.9 | 7.2 | 330.9 | 150 | 45 | 90 | 4780 | 2990 | 1490 | 1510 | 1500 | 505 | 17580 |
| LR-25-029 | 2025-07-28 | SP-1187 | 64 | 6.5 | 329.6 | 149 | 45 | 90 | 4790 | 2970 | 1490 | 1460 | 1520 | 509 | 17550 |
| LR-25-030 | 2025-07-31 | SP-1187 | 64.4 | 7.2 | 330.1 | 151 | 45 | 90 | 4780 | 3080 | 1490 | 1480 | 1470 | 507 | 17580 |
| LR-25-031 | 2025-08-04 | SP-1187 | 64.2 | 6.9 | 331.8 | 150 | 45 | 90 | 4820 | 3080 | 1490 | 1520 | 1520 | 514 | 17570 |
| LR-25-032 | 2025-08-07 | SP-1187 | 64.8 | 7.4 | 330.2 | 149 | 45 | 90 | 4820 | 3060 | 1470 | 1480 | 1470 | 507 | 17640 |
| LR-25-033 | 2025-08-18 | SP-1187 | 64.7 | 7.2 | 331.9 | 150 | 45 | 90 | 4860 | 3000 | 1500 | 1480 | 1500 | 505 | 17640 |
| LR-25-034 | 2025-08-21 | SP-1187 | 64.6 | 6.8 | 331 | 152 | 45 | 90 | 4880 | 2980 | 1480 | 1460 | 1550 | 502 | 17620 |
| LR-25-035 | 2025-08-25 | SP-1187 | 64.4 | 6.8 | 329.9 | 149 | 45 | 90 | 4790 | 3080 | 1510 | 1490 | 1510 | 501 | 17580 |
| LR-25-036 | 2025-08-28 | SP-1187 | 64.7 | 7.2 | 329.4 | 150 | 45 | 90 | 4800 | 2990 | 1490 | 1490 | 1520 | 505 | 17590 |
| LR-25-037 | 2025-09-04 | SP-1187 | 64.8 | 7.3 | 332 | 149 | 45 | 90 | 4720 | 2900 | 1500 | 1470 | 1490 | 507 | 17630 |
| LR-25-038 | 2025-09-08 | SP-1204 | 64.7 | 7.3 | 329.4 | 150 | 45 | 90 | 4800 | 3010 | 1480 | 1480 | 1540 | 512 | 17530 |
| LR-25-039 | 2025-09-11 | SP-1204 | 64.3 | 6.7 | 330 | 149 | 45 | 90 | 4850 | 3130 | 1500 | 1520 | 1490 | 507 | 17620 |
| LR-25-040 | 2025-09-15 | SP-1204 | 65.1 | 7.3 | 330.8 | 150 | 45 | 90 | 4850 | 3000 | 1520 | 1510 | 1540 | 504 | 17680 |
| LR-25-041 | 2025-09-18 | SP-1204 | 64.7 | 7.1 | 329.6 | 149 | 45 | 90 | 4800 |   |   |   |   | 498 |   |
| LR-25-042 | 2025-09-22 | SP-1204 | 64.7 | 7.4 | 330.9 | 149 | 45 | 90 | 4790 | 3020 | 1500 | 1520 | 1500 | 511 | 17670 |
| LR-25-043 | 2025-09-25 | SP-1204 | 64.4 | 6.8 | 331.1 | 150 | 45 | 90 | 4780 | 3010 | 1500 | 1500 | 1480 | 508 | 17690 |
| LR-25-044 | 2025-09-29 | SP-1204 | 64.5 | 7.1 | 330.8 | 149 | 45 | 90 | 4780 | 2940 | 1520 | 1500 | 1510 | 504 | 17520 |
| LR-25-045 | 2025-10-02 | SP-1219 | 64.4 | 7 | 328.8 | 150 | 45 | 90 | 4820 | 3020 | 1530 | 1510 | 1510 | 501 | 17560 |
| LR-25-046 | 2025-10-06 | SP-1219 | 64.4 | 6.9 | 329.5 | 150 | 45 | 90 | 4820 | 2930 | 1500 | 1500 | 1490 | 501 | 17550 |
| LR-25-047 | 2025-10-09 | SP-1219 | 64.2 | 6.7 | 330.9 | 151 | 45 | 90 | 4910 | 2950 | 1500 | 1490 | 1500 | 505 | 17680 |
| LR-25-048 | 2025-10-13 | SP-1219 | 64.5 | 6.7 | 331.8 | 151 | 45 | 90 | 4770 | 3010 | 1500 | 1500 | 1520 | 508 | 17560 |
| LR-25-049 | 2025-10-16 | SP-1219 | 64.3 | 7 | 329.7 | 149 | 45 | 90 | 4860 | 2920 | 1500 | 1490 | 1470 | 509 | 17570 |
| LR-25-050 | 2025-10-20 | SP-1219 | 64.4 | 6.9 | 328.6 | 149 | 45 | 90 | 4860 | 3010 | 1500 | 1440 | 1480 | 512 | 17620 |
| LR-25-051 | 2025-10-23 | SP-1219 | 64.7 | 7.4 | 328.6 | 149 | 45 | 90 | 4830 | 2940 | 1500 | 1500 | 1500 | 507 | 17610 |
| LR-25-052 | 2025-10-27 | SP-1219 | 64.7 | 6.6 | 330 | 149 | 45 | 90 | 4820 | 2920 | 1530 | 1470 | 1510 | 503 | 17630 |
| LR-25-053 | 2025-10-30 | SP-1219 | 64.3 | 6.8 | 328.6 | 150 | 45 | 90 | 4780 | 3110 | 1500 | 1460 | 1470 | 506 | 17700 |
| LR-25-054 | 2025-11-03 | SP-1219 | 64.4 | 6.9 | 330.5 | 150 | 45 | 90 | 4880 | 2970 | 1460 | 1460 | 1510 | 513 | 17580 |
| LR-25-055 | 2025-11-06 | SP-1219 | 64.4 | 6.9 | 330.5 | 150 | 45 | 90 | 4780 | 2940 | 1500 | 1470 | 1500 | 511 | 17580 |
| LR-25-056 | 2025-11-10 | SP-1219 | 64.9 | 7.5 | 330.5 | 151 | 45 | 90 | 4780 | 2980 | 1490 | 1540 | 1520 | 514 | 17530 |
| LR-25-057 | 2025-11-13 | SP-1219 | 64.7 | 7.2 | 329.5 | 151 | 45 | 90 | 4770 | 3000 | 1520 | 1480 | 1520 | 505 | 17580 |
| LR-25-058 | 2025-11-17 | SP-1219 | 64.2 | 6.9 | 331.6 | 151 | 45 | 90 | 4830 | 2990 | 1480 | 1500 | 1500 | 509 | 17630 |
| LR-25-059 | 2025-11-20 | SP-1219 | 64.6 | 6.9 | 329.5 | 150 | 45 | 90 | 4780 | 3130 | 1520 | 1500 | 1510 | 505 | 17520 |
| LR-25-060 | 2025-11-24 | SP-1230 | 64.5 | 7.1 | 329.9 | 150 | 45 | 90 | 4730 | 3020 | 1510 | 1460 | 1520 | 508 | 17600 |
| LR-25-061 | 2025-12-01 | SP-1230 | 64 | 6.5 | 331.1 | 149 | 45 | 90 | 4790 | 3090 | 1470 | 1500 | 1490 | 496 | 17630 |
| LR-25-062 | 2025-12-04 | SP-1230 | 64.6 | 7 | 331.3 | 149 | 45 | 90 | 4830 | 2980 | 1500 | 1510 | 1480 | 503 | 17590 |
| LR-25-063 | 2025-12-08 | SP-1230 | 64.5 | 6.7 | 329.3 | 150 | 45 | 90 | 4780 | 3030 | 1550 | 1480 | 1510 | 511 | 17520 |
| LR-25-064 | 2025-12-11 | SP-1230 | 64.5 | 7.1 | 330.1 | 149 | 45 | 90 | 4770 | 2990 | 1500 | 1500 | 1440 | 506 | 17540 |
| LR-25-065 | 2025-12-15 | SP-1230 | 64.6 | 7.2 | 329.9 | 151 | 45 | 90 | 4870 | 2990 | 1490 | 1530 | 1500 | 506 | 17690 |
| LR-25-066 | 2025-12-18 | SP-1230 | 64.1 | 6.8 | 329.9 | 150 | 45 | 90 | 4770 | 2980 | 1510 | 1500 | 1500 | 508 | 17550 |
| City meter reads US gallons and covers the process side only (RO/DI feed, quench, washes, CIP). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 50% NaOH column is N-301 plus cake neutralization. CIP caustic is extra, 4 kg (100% basis) per batch, drawn from the same drum stock. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Solids are dry CNC. Half-ester, Z-avg and free sulfate per PS-031 methods (N. Nichols). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

## CNC-Na\_process\_redesign\_report.docx

[Open the file](output/CNC-Na_process_redesign_report.docx) · Word document, 508 KB

To: Teresa Moore, Loess Ridge Seed Finishing, Inc. From: Process engineering, Creamery Street Colloids LLC Cc: Frances Hill  
20 March 2026

**Recommendation.** Put \$75,000 into a lined centrifuge, three tanks and pumps, so the plant reuses the acid and wash water it now neutralizes and sends to the sewer. The new process meets your caustic and electricity numbers. It meets your waste number as long as an ethanol plant takes our surplus acid. It starts above your water number, and it cannot reach your acid number.

**Per kg of dry CNC (cellulose nanocrystals) shipped**

|                             | **Your number** | **July to Dec 2025** | **New process, calculated**        | **I will put my name to**                                 | **Result**            |
|-----------------------------|-----------------|----------------------|------------------------------------|-----------------------------------------------------------|-----------------------|
| City water off the meter, L | 120             | 1,299                | 139, of which the process uses 106 | **150** on 1 July, **120** once an unlogged draw is found | Not met at first      |
| Sulfuric acid bought, kg    | 5.7             | 11.4                 | 6.7                                | **7.0**                                                   | Not met               |
| Caustic bought, kg          | 0.5             | 9.6                  | 0.05                               | **0.15**                                                  | Met                   |
| Electricity, kWh            | 12.1            | 12.1                 | 5.3                                | **7**                                                     | Met                   |
| Hauled off as waste         | None            | None                 | None                               | **None**, while the ethanol plant takes the acid          | Met, with a condition |

**Why water starts high.** The process needs 106 L/kg. But the city meter also records about 940 L between batches that no log explains. That is 33 L/kg at the new scale. We start tracing it on Monday. It costs nothing to look.

**Why acid stops at 7.0, a cut of about 40%.** Reused acid comes back at 25% strength and the reaction needs 64%. Fresh strong acid has to make up the difference. Only an evaporator closes that gap, and the one quoted costs \$162,200.

**Three things you did not ask about**

- **The present process must stop on 30 June.** From 1 July the City limits sulfate at our manhole to 1,000 mg/L. We discharge about 8,600 today. The new process discharges about 690.

- **The plan leans on one outside company.** Upper Volga Renewable Fuels has offered in writing to take the surplus acid at no charge. Nothing is signed. If they stop, our totes hold about five weeks of liquor. After that it is hauled as waste at \$685 a tote, a little over one tote a week.

- **Free sulfate in your slurry goes up,** from under 0.05% to about 0.4% of dry CNC. Your limit is 0.50%. Your coating trials need to look at it.

**What we need from you.** Release \$21,480 by **Friday 27 March**, provided three things are in hand that week: the bench chemistry repeated on reused acid, one full-size filter run, and a signed letter from Upper Volga. Section 9 has the pass marks. That date gives running on 1 July, with your four-week coating trials finished the same day and no days to spare. The other \$53,520 follows in stages, and \$4,040 of it is held for surprises. If the order goes in later, shipments on the new process slip by the same number of days.

#### 1. What changes, and why

Today each batch uses 480 kg of 64% acid, drowns it in 4,800 L of city water, and neutralizes all of it with caustic. Then it runs 17,600 L of DI through the filter. The new process makes five changes.

1.  **Less acid at the start.** 6 kg of 64% acid per kg of pulp, down from 8. Three bench runs gave 49.2% yield, 246 mmol/kg half-ester and 119 nm. At 5 to 1 the crystals come out at 142 to 147 nm, over your 130 limit, and the mass is too thick for the agitator (5,200 cP against 4,000).

2.  **A strong quench.** The batch is quenched inside R-101 to 25% acid, using the first wash liquor from the batch before. At 25% the crystals flock and spin out clear, so the acid can be reused. At 30% they gel.

3.  **A lined basket centrifuge (CF-202).** It gave 12% cake from 25% acid in the 5 February trial. Our clarifier CF-201 and the idle holding tanks are 316L stainless. Our record with that steel stops at 6% acid, and I will not put 25% in it.

4.  **Three washes that run backwards.** Fresh DI goes only to the last wash. Each wash liquor then washes the cake before it, and the strongest becomes the next quench. Wash water falls from 4,500 L to 734 L.

5.  **A filter step that stops on sulfate.** Diafiltration runs at 4% solids and stops when permeate sulfate reaches 200 mg/L. That takes 2.1 diavolumes of a 691 L charge, against 8 of 2,000 L.

Two habits in the present procedure cost the most and do the least. Figure 1 shows both.

(picture)

**Figure 1.** Left: conductivity levels off near 206 µS/cm because the crystals carry sodium of their own, so a 200 stop point is never reached and every batch runs to 8 diavolumes. Sulfate is what PS-031 limits. Right: crystals slip through the spin once acid falls below about 5 g/L. Our third wash runs at 1.4 g/L and loses 2.7 kg of CNC a batch. The new third wash ends at 4.5 g/L.

The new process ships 28.5 kg of CNC a batch, against 27.5 today. The 6 to 1 recipe makes slightly less, but the washes lose far less. That figure allows 1% for handling on the new machine, which is my assumption.

**Where the 25% comes from.** It is the strongest quench that still separates. It also sets the batch: at 22% the quenched slurry no longer fits R-101 (1,094 L against 1,050 L), and the same is true at 7 kg of acid per kg of pulp.

#### 2. Flow diagram and streams

(picture)

**Figure 2.** Proposed process, amounts per batch of 60 kg dry pulp once the loop has settled. Each wash is one vessel sequence: T-210 reslurry, R-101 feed, CF-202 spin. Stream 26 (6 kg of slurry left on equipment) is not drawn.

**Table 2. Streams, kg per batch**

| **No.** | **Stream**                      | **From and to**      | **Total** | **Water** | **H2SO4** | **Sugar** | **CNC** | **Sulfate salts** | **NaOH** |
|---------|---------------------------------|----------------------|-----------|-----------|-----------|-----------|---------|-------------------|----------|
| 1       | Dissolving pulp, as received    | Store to R-101       | 64.5      | 4.5       |           |           | 60.0    |                   |          |
| 2       | Purchased acid                  | Tote to T-102        | 206       | 14.5      | 192.0     |           |         |                   |          |
| 3       | Strong liquor reused            | T-211 to T-102       | 154       | 109       | 38.4      | 6.2       | 0.1     |                   |          |
| 4       | 64% acid                        | T-102 to R-101       | 360       | 123       | 230.4     | 6.2       | 0.1     |                   |          |
| 5       | W1 liquor to quench             | T-212 to R-101       | 735       | 673       | 52.7      | 8.5       | 0.4     |                   |          |
| 6       | Quenched slurry                 | R-101 to CF-202      | 1,159     | 802       | 282.4     | 45.4      | 29.8    |                   |          |
| 7       | Strong liquor                   | CF-202 to T-211      | 916       | 649       | 228.7     | 36.7      | 0.6     |                   |          |
| 8       | Surplus strong liquor           | T-211 to Upper Volga | 762       | 540       | 190.4     | 30.6      | 0.5     |                   |          |
| 9       | First cake                      | CF-202 to T-210      | 244       | 152       | 53.7      | 8.6       | 29.2    |                   |          |
| 10      | DI to last wash                 | RO-501 to T-210      | 734       | 734       |           |           |         |                   |          |
| 11      | W3 liquor                       | CF-202 to T-204      | 734       | 731       | 3.3       | 0.5       |         |                   |          |
| 12      | W2 liquor                       | CF-202 to T-203      | 734       | 718       | 14.5      | 2.3       |         |                   |          |
| 13      | Washed cake                     | CF-202 to TFF-401    | 243       | 214       | 1.0       | 0.2       | 28.8    |                   |          |
| 14      | 50% NaOH to pH 7                | Drum to TFF-401      | 2.1       | 1.1       |           |           |         |                   | 1.06     |
| 15      | Saved permeate to disperse cake | T-201 to TFF-401     | 474       | 474       |           |           |         | 0.17              |          |
| 16      | DI to diafiltration             | RO-501 to TFF-401    | 1,437     | 1,437     |           |           |         |                   |          |
| 17      | Permeate, all                   | TFF-401 to T-201     | 1,581     | 1,579     |           | 0.2       |         | 1.38              |          |
| 18      | Product shipped, 5 wt% slurry   | TFF-401 to Drums     | 570       | 542       |           |           | 28.5    | 0.17              |          |
| 19      | Saved permeate to CIP           | T-201 to CIP         | 1,100     | 1,099     |           |           |         | 1.20              |          |
| 20      | City water to CIP               | Meter to CIP         | 132       | 132       |           |           |         |                   |          |
| 21      | 50% NaOH to CIP loop            | Drum to CIP          | 0.6       | 0.3       |           |           |         |                   | 0.32     |
| 22      | RO reject                       | RO-501 to N-301      | 724       | 724       |           |           |         | 0.21              |          |
| 23      | 93% acid to N-301               | Tote to N-301        | 0.4       | 0.0       | 0.4       |           |         |                   |          |
| 24      | Treated water to MH-1           | N-301 to City sewer  | 1,962     | 1,960     |           | 0.2       | 0.3     | 2.00              |          |
| 25      | City water to RO-501            | Meter to RO-501      | 2,895     | 2,895     |           |           |         | 0.21              |          |
| 26      | Slurry left on equipment        | TFF-401 to CIP       | 5.8       | 5.5       |           |           | 0.3     |                   |          |

Every vessel balance closes to zero in the workbook. Dry pulp is shown under CNC. Salts are counted as sodium sulfate. CNC that slips into wash liquor is booked as lost to the surplus liquor, although some will be caught in the next wash. With 1% of the filter charge on the equipment, stream 18 is what reaches your drums.

**Where the acid goes.** We buy 192.4 kg a batch (100% basis). 190 kg leaves for Upper Volga, about 1 kg stays in the washed cake, 0.7 kg is bound to the crystals, and 0.4 kg neutralizes cleaning caustic. So nearly all of what we buy is used twice: here, then in place of acid Upper Volga would have bought.

#### 3. How the crew runs it

Two operators, the same shifts, two batches a week. Only TFF-401 runs unattended, as now, and it no longer runs over the weekend.

| **Day**                 | **Work**                                                                                                                                                                                              |
|-------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Monday and Thursday** | One whole batch, from hydrolysis to the start of diafiltration. Filter runs overnight and stops itself.                                                                                               |
| **Tuesday and Friday**  | Test permeate and slurry, pack, clean TFF-401, test and release N-301. Fill totes. Make down acid for the next batch from 154 kg of strong liquor and 206 kg of 93% acid, at 60 kg/h or less (3.5 h). |
| **Wednesday**           | Clear. Catch-up day, tote pickup, maintenance.                                                                                                                                                        |

**Batch day**

| **Time**  | **Step**                                                                                                                                               | **What to watch**                                                                    |
|-----------|--------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------|
| **06:00** | Pump the cold W1 liquor from R-101 to T-212. Drain R-101 fully. Move in 360 kg of 64% acid and heat to 45 °C.                                          | A 5 kg heel takes the acid below its 63.7% limit                                     |
| **06:40** | Feed pulp over 15 min. Hold 90 min at 45 °C.                                                                                                           | Lower level than today: agitator must stay covered                                   |
| **08:25** | Quench: pump in 735 kg of W1 liquor over 20 min with glycol on the jacket. Cool to 20 °C or below.                                                     | Under 25% is fine, over is not. Calculated peak 47 °C, 20 °C reached in under 30 min |
| **09:10** | First spin, 3 loads of 25 min. Liquor to T-211. Cake drops into T-210, onto the W2 liquor.                                                             | Centrate clear                                                                       |
| **10:25** | Wash 1: pump to R-101, mix 20 min, spin 3 loads. Liquor to T-212.                                                                                      | About 7% acid. Never to T-203 or T-204                                               |
| **12:00** | Wash 2, on W3 liquor. Liquor to T-203.                                                                                                                 | About 2% acid, 20 °C or below                                                        |
| **13:35** | Wash 3, on fresh DI. Liquor to T-204.                                                                                                                  | 4 to 6 g/L. If it goes milky, stop                                                   |
| **15:10** | Pump the cake to TFF-401 with 474 L of saved permeate. Caustic to pH 7, in TFF-401 only. Start diafiltration. Put the W1 liquor back in R-101 at 8 °C. | Meter in the DI. Next morning: permeate sulfate 200 mg/L or less                     |
| **15:55** | Done. 35 min in hand.                                                                                                                                  | Filter finishes before midnight                                                      |

##### When things go wrong

- **Cake under 11.8%.** The basket needs a fourth load per spin and the day runs to 17:35. Stop after wash 2, hold the cake in W3 liquor in R-101 at 10 °C, and finish in the morning. The filter then runs the next night, or over the weekend as it does now.

- **Batch over-cooked, as on 18 September.** Quench it to 25% and spin it. The liquor goes to totes and is tested. It never goes to N-301.

- **Permeate above 250 mg/L in the morning.** Add DI and run on before packing. Nothing is lost.

- **N-301 above 900 mg/L sulfate.** Hold it. The tank has room for three batches. Find the cause before release.

- **Acid check at T-102.** Titrate. Sugar in the reused liquor throws off the density reading.

#### 4. What we buy

| **Item**                                                   | **Use**                                              | **Qty** | **In place, \$** |
|------------------------------------------------------------|------------------------------------------------------|---------|------------------|
| Refurbished 30 in. basket centrifuge, Halar lined (CF-202) | All four spins                                       | 1       | 46,800           |
| Freight, rigging, hook-up                                  |                                                      | 1       | 6,900            |
| Vertical tank, 1,000 L HDPE                                | T-210 reslurry, T-211 strong liquor, T-212 W1 liquor | 3       | 4,140            |
| Containment basin                                          | Under T-211 and T-212                                | 2       | 1,380            |
| Diaphragm pump, PVDF and PTFE                              | P-210 slurry, P-211 liquors                          | 2       | 4,300            |
| Diaphragm pump, 316L and EPDM                              | P-203, weak liquors and permeate                     | 1       | 980              |
| Acid piping kit, CPVC                                      |                                                      | 1       | 3,900            |
| In-line conductivity cell                                  | On the CF-202 centrate line                          | 1       | 1,240            |
| IBC tote, reconditioned, UN rated                          | Seven for liquor, one for the CIP caustic loop       | 8       | 1,320            |
| **Committed to quotes**                                    |                                                      |         | **70,960**       |
| **Held back for surprises**                                |                                                      |         | **4,040**        |
| **Your ceiling**                                           |                                                      |         | **75,000**       |

Prices are from the February quotes and the January price list. The basket machine draws 5 hp, so it stays under the 10 hp that would trigger the co-op upgrade. It takes 1.6 by 2.1 m of the 3.5 by 4 m clear beside CF-201. Tanks and basins take the rest, with the caustic tote next to TFF-401. The crew fits the poly, pumps and piping.

**What is thin.** \$4,040 is 5% of the total, which is not much for a used machine. If it runs out we stop and tell you. We do not ask for more. Freight to Upper Volga (41 miles) is an operating cost that we carry. We have no quote for it yet.

#### 5. Today against the new process

| **Per batch**                               | **Today**  | **New**   | **What changed**                           |
|---------------------------------------------|------------|-----------|--------------------------------------------|
| CNC shipped, kg                             | 27.5       | 28.5      | Third-wash loss falls from 2.7 to 0.3 kg   |
| City water: make-down, quench and washes, L | 9,500      | 979       | One dose of DI, used four times            |
| City water: DI for the filter, L            | 23,470     | 1,916     | Stops on sulfate, at higher solids         |
| City water: cleaning, L                     | 1,600      | 132       | 1,100 L of saved permeate does most of it  |
| Unlogged draw on the meter, L               | 940        | 940       | Not yet found                              |
| **City water, total, L**                    | **35,510** | **3,965** |                                            |
| Sulfuric bought, 100%, kg                   | 307        | 192       | Lower ratio, reused liquor                 |
| Caustic bought, 100%, kg                    | 257        | 1.4       | Acid is reused or sold on, not neutralized |
| Electricity, kWh                            | 325 to 335 | 150       | Filter pump runs 7.7 h, not 32 h           |
| Sulfate at the manhole, mg/L                | 8,630      | 688       | City limit 1,000 from 1 July               |
| Surplus liquor, totes a week                | 0          | 1.3       | Upper Volga can take two                   |

The 2025 numbers on page 1 include batch LR-25-041, which was lost, because you asked what we used. They come from the whole run of the city meter, 7 July to 18 December, so they are a little higher than a sum of single batches. My signed acid number also allows for one lost batch in 44.

**What moves the answer (one change at a time, from the workbook)**

| **Case**                               | **Process water, L/kg** | **Acid, kg/kg** | **CNC, kg a batch** | **Sewer sulfate, mg/L** | **Verdict**                             |
|----------------------------------------|-------------------------|-----------------|---------------------|-------------------------|-----------------------------------------|
| Design: 12% cake, 25% quench, 3 washes | 106                     | 6.7             | 28.5                | 688                     | Passes every check                      |
| Cake 10%                               | 126                     | 6.7             | 28.7                | 831                     | Four loads a spin: day too long         |
| Cake 7%, what CF-201 makes             | 164                     | 6.7             | 28.7                | 1,392                   | Quench does not fit, sewer limit broken |
| Quench 22%                             | 110                     | 7.2             | 27.7                | 512                     | Quench does not fit R-101               |
| 2 washes                               | 145                     | 6.7             | 28.8                | 1,214                   | Sewer limit broken                      |
| 4 washes                               | 106                     | 7.5             | 25.6                | 400                     | Fourth wash loses 11% of the CNC        |

#### 6. Product against PS-031

| **Property**         | **Limit**    | **Today**      | **New, expected** | **Basis and risk**                                                                                              |
|----------------------|--------------|----------------|-------------------|-----------------------------------------------------------------------------------------------------------------|
| Solids, wt%          | 4.5 to 5.5   | 5.0            | 5.0               | Same final step                                                                                                 |
| Sodium form, mol/mol | 0.95 or more | Not in the log | 0.95 or more      | Brought to pH 7 with caustic. Confirm by ICP                                                                    |
| Half-ester, mmol/kg  | 230 to 300   | 258            | 240               | **Tightest property.** 246 on the bench, less 1% for sugar and 1.6% lost in the quench. Batches vary by about 4 |
| Z-average, nm        | 80 to 130    | 104            | 117               | Bench 117 to 120                                                                                                |
| Polydispersity       | 0.25 or less | Not in the log | 0.21              | Bench                                                                                                           |
| Free sulfate, wt%    | 0.50 or less | Under 0.05     | 0.41              | Set by the stop point. Stopping at 150 mg/L gives 0.30 and adds 9 L/kg of water                                 |
| Colour, APHA         | 40 or less   | Not in the log | About 26          | Bench, with 17 g/kg sugar in the acid. Stays low up to 25                                                       |
| Calcium, mg/kg       | 400 or less  | Not in the log | Under 180         | Holds only because the last wash is DI. City water would give over 1,200                                        |
| Iron, mg/kg          | 25 or less   | Not in the log | About 5           | From liquor left in the cake                                                                                    |

No biocide, hypochlorite or chlorite is used at any step. Saved permeate is held at 8 °C and used within four days, or dumped to N-301.

#### 7. The sewer and the acid outlet

**City limit.** N-301 becomes a hold tank. Permeate, cleaning water and RO reject collect there, are brought to pH 7 to 8, tested for sulfate in 20 minutes, and released once per batch: about 1,962 L at 688 mg/L. Without the RO reject it would be 978 mg/L, so we are not leaning on dilution, but it is close. The City wants our compliance plan by 1 May. This section and Figure 2 are the draft.

**Cleaning caustic was the hidden problem.** Once there is no waste acid in N-301, the 4 kg of caustic from each clean needs fresh acid to neutralize it. That alone would put the manhole at about 2,500 mg/L. So the caustic stays in its own tote and is reused, with about 8% renewed per batch. That 8% is my assumption. It has to stay under 20%.

**Upper Volga.** Their terms, in Fatima Vargas's note of 3 March, against what we will send:

| **Their term**                                                 | **Our liquor**                                                                    |
|----------------------------------------------------------------|-----------------------------------------------------------------------------------|
| 20% acid or stronger                                           | 25%                                                                               |
| Two 275 gal totes a week at most                               | 1.3 a week                                                                        |
| Iron under 50 mg/kg, chloride under 100                        | At most 35 and 69, scaled up from today's decant. Needs a real analysis           |
| No caustic-treated or salty material                           | Caustic is never used upstream of TFF-401. CF-202 is rinsed with wash liquor only |
| Feed-safety sign-off, monthly meeting                          | Samples and SDS go to them by 27 March                                            |
| Earliest mid June. Closed one week in April and one in October | Seven totes hold about five weeks                                                 |

Their trial is six months, month to month. I would not build on it without the signed letter in section 9. The shipments are a corrosive by-product, so we also need written confirmation from the state that they count as a product used in place of acid and not as a waste.

#### 8. What I turned down

| **Option**                                                 | **Why not**                                                                                                                                                                                                                                                                        |
|------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Keep the plant and trim the washes and the filter time** | Saves water. Still neutralizes all the acid: caustic stays above 9 kg/kg and the City limit is broken on day one.                                                                                                                                                                  |
| **Norland vacuum acid concentrator, \$162,200**            | The only quoted route to your acid number. Twice your ceiling, delivered in late August, and about 50 kW, so it needs the co-op upgrade. Treating all our surplus takes 14 kWh/kg. The quote is for clean acid. Ours would reach about 100 g/kg sugar, which charred on the bench. |
| **Norland diffusion dialysis, \$68,500**                   | Returns acid at 21%. We already have more 25% acid than we can reuse. Strength is what we lack. It would leave no money for the centrifuge, and it makes a 4% acid stream with no home.                                                                                            |
| **Upgrade CF-201, \$11,900**                               | Still 316L stainless, so it cannot take 25% acid. Cake expected at 10%.                                                                                                                                                                                                            |
| **Lime in place of caustic (Donald Medina's question)**    | Cheaper than caustic, but it makes about 540 kg of dry gypsum a batch to haul at the present acid use. Water saturated with gypsum carries about 1,400 mg/L sulfate, over the limit. It also brings calcium near your product.                                                     |
| **98% acid**                                               | Saves only 0.1 kg/kg. It freezes near 37 °F and our totes stand outside, unheated.                                                                                                                                                                                                 |
| **Strong liquor in idle tanks T-203 and T-204**            | 316L stainless. They are used for the weak wash liquors, which is free.                                                                                                                                                                                                            |
| **City water in the last wash**                            | Saves about 245 L a batch and breaks your calcium limit.                                                                                                                                                                                                                           |

#### 9. What must be proven before you release money

**Stage 1: \$21,480, Friday 27 March. Basket order, 40% down**

| **Test**                                                                                                                         | **Who**         | **Pass**                                                                                       |
|----------------------------------------------------------------------------------------------------------------------------------|-----------------|------------------------------------------------------------------------------------------------|
| Five linked bench batches at 6 to 1, each quenched and made down with liquor from the one before                                 | Natalie Nichols | Half-ester 235 or more, size 125 nm or less, colour 40 or less, yield 48% or more              |
| One filter run at 4% solids on the Monday 23 March batch, dosed with sodium sulfate to 1,500 mg/L, then finished at 8 diavolumes | Donald Medina   | 200 mg/L within 2.5 diavolumes, flux 12 L/m2/h or more. Batch held unless you agree to take it |
| Letter of intent from Upper Volga, with our analysis and SDS in their hands                                                      | Frances Hill    | Signed. Two totes a week, 20% acid or stronger, six months                                     |

**Stage 2: \$17,260, Friday 24 April, stock items. Stage 3: \$32,220, Friday 8 May, basket balance**

| **Test**                                                                    | **Who**             | **Pass**                                                                                          |
|-----------------------------------------------------------------------------|---------------------|---------------------------------------------------------------------------------------------------|
| Four spins in a row at Cedar Bend on our slurry, including all three washes | Process engineering | Cake 11.8% or more each time, 25 min a load, third-wash loss 2% or less                           |
| R-101 at low level (about 275 L) and a timed cool-down                      | Bryan Miller        | Agitator covered. 20 °C within 45 min                                                             |
| Upper Volga feed-safety sign-off                                            | Frances Hill        | In writing, April or May meeting                                                                  |
| City agrees the compliance plan, due 1 May                                  | Frances Hill        | In writing                                                                                        |
| Meter read at the start and end of every shift, from 23 March               | Donald Medina       | Unlogged draw found, and cut to 325 L a batch or less. This sets your water number, not the order |

**If one fails.** Half-ester low: run 6.5 to 1. It fits R-101 and costs 0.6 kg/kg more acid. Filter slow: run at 3% solids, at 118 L/kg. Cake at 10%: 126 L/kg, and washing finishes next morning. No letter from Upper Volga: do not order.

**Dates**

| **When**                   | **What**                                                                           |
|----------------------------|------------------------------------------------------------------------------------|
| **27 March**               | Order placed. Delivery is seven weeks                                              |
| **15 to 20 May**           | Basket arrives, hook-up, water test                                                |
| **21 May**                 | Priming batch on fresh DI. Not for sale                                            |
| **26 May, 28 May, 1 June** | Three trial lots for PS-031, note 4. Shipped 3 June                                |
| **4 to 25 June**           | Old process fills your orders while you run coating trials. Last old batch 25 June |
| **29 June**                | New process takes over. Surplus liquor starts moving to Upper Volga                |
| **1 July**                 | Four-week trials end. First commercial shipment if you approve. City limit starts  |

There is no slack in this. If you would sooner have every test in hand before spending anything, the order goes in around mid May. The plant then stands idle from 1 July until about the middle of July, and nothing made on the new process can ship until the middle of August. The basket quote also lapses on 19 April.

#### 10. What I assumed

- Handling loss of 1%, caustic loop renewal of 8% and DI at 98% hardness removal are judgments, not measurements. All three are inputs in the workbook.

- Half-ester loss in the quench is calculated minute by minute from the four-hour hold data and an assumed jacket coefficient. Above 35% acid there are no data.

- The plant has enough compressed air for three diaphragm pumps. The equipment register does not list a compressor. Bryan Miller to confirm by 27 March.

- Cedar Bend's "40% with order" is taken on the full \$53,700, the safer reading. Their cake discharge height over T-210 needs a drawing check before we order.

- Surplus liquor volume, sugar and colour are for a settled loop. By the third trial lot the sugar is within about 2% of settled.
