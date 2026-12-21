# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CF-31\_Calculations.xlsx

[Open the file](output/CF-31_Calculations.xlsx) · Excel workbook, 162 KB

**Sheet: Summary**

| CF-31 drilling and treating program: calculations |   |   |   |
|---|---|---|---|
| Cedar Fork storage field, Henderson County, Texas. Goes with the CF-31 program document. Blue cells are typed inputs, black are live formulas, yellow are choices and key results. |   |   |   |
| Key result | Value | Unit | Where |
| Nacatoch pressure, latest | 10.7557 | ppg | Nacatoch (prognosis sheet says 8.7) |
| Nacatoch pressure, at drilling date | 10.8889 | ppg | Nacatoch |
| Gap that rules out the CF-27 casing scheme | 0.8 | ppg | MudWindow |
| Tangent angle | 28.5627 | deg | Survey |
| Total depth MD | 5279.86 | ft | Survey |
| Lowest separation factor, CF-09 | 1.7656 |   | AntiCollision |
| Lowest separation factor, CF-30 | 1.5232 |   | AntiCollision |
| Storage pressure, 31 March 2028 | 1021.23 | psia | Storage |
| Same, if book inventory were right | 1095.18 | psia | Storage |
| Book inventory not seen in pressure | 0.7236 | Bcf | Storage |
| Wellhead pressure at 28 MMscf/d, 5-1/2 in. | 655.649 | psig | Tubing (need 550) |
| Wellhead pressure at 28 MMscf/d, 4-1/2 in. | 331.131 | psig | Tubing |
| Gas velocity, 5-1/2 in. | 0.8387 | of limit | Tubing |
| Gas velocity, 4-1/2 in. | 1.2813 | of limit | Tubing |
| Rig days with contingency | 46 | days | Schedule (60 firm) |
| H2S load on station beds, 31 March, with CF-31, nothing added | 702.739 | lb/d | H2S (nameplate 450) |
| Same, with pad beds | 321.269 | lb/d | H2S |
| Dehydration capacity, 31 March | 151.817 | MMscf/d | Dehydration (178 needed) |
| Same, with new train | 189.772 | MMscf/d | Dehydration |
| Heat needed at CF-31, 1 November | 1.0875 | MMBtu/h | Heater |
| Standard clauses checked / passed (one deviation, 5.2a) | 24 checked, 23 passed |   |   |
| Sheet |   |   | What it does |
| Inputs |   |   | Depth references, formation table with sources, setting depths, mud weights |
| Nacatoch |   |   | OB-3 pressure history, annulus and kick cross-checks, projection, CF-09 exposure |
| Storage |   |   | Pressure against book inventory, pressure forecasts, Woodbine fracture |
| MudWindow |   |   | Safe mud range by section; test of the CF-27 scheme |
| Tubing |   |   | Wellhead pressure and erosional velocity by tubing size |
| Survey |   |   | Planned survey listing, live |
| OffsetSurveys |   |   | Pad C surveys |
| AntiCollision |   |   | Separation factor at every station |
| Casing |   |   | Burst, collapse, tension, drift, sour service |
| Cement |   |   | Densities and volumes |
| WellControl |   |   | MASP, kick tolerance, shoe tests |
| Schedule |   |   | Rig days |
| Procurement |   |   | Yard pipe and order-by dates |
| H2S |   |   | Trend and bed load |
| Dehydration |   |   | Contactor capacity, new train, compression |
| Heater |   |   | Choke cooling, heater, flowline, methanol |
| Standard |   |   | Clause-by-clause check |

**Sheet: Inputs**

| Inputs: depths, formation table, design criteria |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Blue = typed from the source named. Black = formula. All depths below Rig 14 kelly bushing (KB) unless marked subsea. |   |   |   |   |   |   |
| Item | Value | Unit | Source |   |   |   |
| Ground elevation | 412 | ft | Basis memo; GAU determination |   |   |   |
| Rig 14 KB above ground | 25 | ft | Rig 14 inventory, substructure |   |   |   |
| KB elevation | 437 | ft | Calculated |   |   |   |
| Surface E | 12480 | ft grid | Basis memo, slot C-6 |   |   |   |
| Surface N | 8915 | ft grid | Basis memo, slot C-6 |   |   |   |
| Base of usable-quality water, below ground | 1825 | ft | GAU 311 874 |   |   |   |
| Base of usable-quality water, TVD KB | 1850 | ft | Calculated |   |   |   |
| Minimum surface shoe TVD (UQW + 50 ft) | 1900 | ft | STD-UGS-204 5.1 |   |   |   |
| Maximum storage pressure at zone top | 2350 | psia | STD-UGS-204 3.2 |   |   |   |
| Required rate | 28 | MMscf/d | Basis memo |   |   |   |
| Required flowing wellhead pressure | 550 | psig | Basis memo |   |   |   |
| Gas gravity | 0.6 |   | Lab workbook |   |   |   |
| Atmospheric pressure | 14.7 | psi |   |   |   |   |
| Hydrostatic constant | 0.052 | psi/ft/ppg |   |   |   |   |
| Deliverability C | 1.2 |   | CF-27 test 11 Mar 2026 |   |   |   |
| Deliverability n | 0.8 |   | CF-27 test 11 Mar 2026 |   |   |   |
| Formation tops and pressures used for design (clause 3.1) |   |   |   |   |   |   |
| Interval | Subsea top, ft | TVD KB, ft | Source and comment | Pore, ppg | Fracture / loss, ppg | Prognosis fracture, ppg |
| Wilcox | 412 | 25 | Pore and fracture: regional, 2008. CF-27 surface job circulated about 13.1 ppg equivalent at the base with full returns, so 11.5 is conservative | 8.5 | 11.5 | 11.5 |
| Midway shale | -1413 | 1850 | FIT/LOT 13.6 to 13.9 at three Pad C surface shoes; lowest used | 8.7 | 13.6 | 13.7 |
| Navarro group | -1983 | 2420 | As Midway | 8.7 | 13.6 |   |
| Nacatoch sand, top | -2203 | 2640 | Pore: OB-3 pressure projected to drilling date (sheet Nacatoch). Prognosis 8.7 is a 2008 figure and is NOT used. Fracture: prognosis | 10.8889 | 13.4 | 13.4 |
| Nacatoch sand, base | -2262 | 2699 |   | 10.8889 | 13.4 | 13.4 |
| Taylor marl | -2523 | 2960 | Fracture: Eaton 14.1; CF-18 LOT 14.2 at 3,105 ft | 8.8 | 14.1 | 14.1 |
| Pecan Gap chalk, top | -3043 | 3480 | Eaton 12.9, same log that over-read the Austin by 1.4 ppg. Not relied on. Took 11.2 ECD without loss in CF-29 and CF-30 | 8.8 | 11.6 | 12.9 |
| Pecan Gap chalk, base | -3183 | 3620 |   | 8.8 | 14.1 |   |
| Austin chalk, top | -3543 | 3980 | Loss gradient from CF-29 and CF-30: seepage at ECD 11.2, heavy losses 11.3, total 11.35. Prognosis 12.6 (Eaton 2008) is NOT used | 8.8 | 11.2 | 12.6 |
| Eagle Ford (caprock), top | -3983 | 4420 | FIT 12.8 at CF-30, 12.9 at CF-27 | 9 | 12.8 | 13.5 |
| EF-2 marker | -4423 | 4860 | Casing-point marker; 45 ft above Woodbine | 9 | 12.8 | 13.5 |
| Woodbine storage sand, top | -4468 | 4905 | Varies with storage (sheet Storage). +/- 12 ft at target |   |   |   |
| Woodbine storage sand, base | -4548 | 4985 | 6 ft shale below, then water sand |   |   |   |
| Chosen setting depths and mud |   |   |   |   |   |   |
| Item | Value | Unit | Reason |   |   |   |
| 30 in. conductor | 100 | ft | Pre-set before rig; yard stock |   |   |   |
| 20 in. surface shoe, TVD = MD | 1950 | ft | 100 ft below base of usable water, in Midway, above any pressured sand |   |   |   |
| 13-3/8 in. intermediate shoe, TVD | 3300 | ft | Taylor marl: below Nacatoch, above Pecan Gap and Austin chalks |   |   |   |
| 9-5/8 in. production shoe, TVD | 4885 | ft | 25 ft below EF-2, 20 ft above Woodbine (5.3 allows 10 to 30) |   |   |   |
| Total depth, TVD | 4973 | ft | 12 ft above base of storage sand (memo: at least 10) |   |   |   |
| Mud, 26 in. hole | 9.2 | ppg | Offsets 9.1; 0.5 over Midway |   |   |   |
| Mud, 17-1/2 in. hole | 11.5 | ppg | Nacatoch + 0.6 |   |   |   |
| Mud, 12-1/4 in. hole | 10.3 | ppg | Above Eagle Ford stability minimum, below chalk loss limit |   |   |   |
| Drill-in fluid, 8-1/2 in. hole | 8.6 | ppg | As offsets |   |   |   |
| ECD allowance | 0.3 | ppg | STD-UGS-204 5.2 |   |   |   |

**Sheet: Nacatoch**

| Nacatoch sand pressure from OB-3, and what it does to the mud weight |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| OB-3 bottomhole pressure = wellhead psig + 0.448 x (2,612 - fluid level). EMW is referred to the Nacatoch top in CF-31. |   |   |   |   |   |   |   |   |
| Date | Wellhead, psig | Fluid level, ft below ground | Pressure at perfs, psig | EMW at CF-31, ppg | OB-3 reduction | Value | Note |   |
| 2009-01-07 | 0 | 15 | 1163.46 | 8.4751 | Perforation top, ft below ground | 2612 |   |   |
| 2009-02-08 | 0 | 20 | 1161.22 | 8.4587 | Formation water gradient, psi/ft | 0.448 |   |   |
| 2009-03-04 | 0 | 14 | 1163.9 | 8.4783 | Average 2009 to 2011, psig | 1163.68 |   |   |
| 2009-04-07 | 0 | 11 | 1165.25 | 8.4881 | Average 2009 to 2011, ppg | 8.4767 |   |   |
| 2009-05-08 | 0 | 12 | 1164.8 | 8.4848 | Latest reading, psig | 1476.54 |   |   |
| 2009-06-03 | 0 | 25 | 1158.98 | 8.4424 | Latest reading, ppg | 10.7557 |   |   |
| 2009-07-09 | 0 | 9 | 1166.14 | 8.4946 | Rise over last 36 readings, psi/yr | 28.1404 |   |   |
| 2009-08-04 | 0 | 21 | 1160.77 | 8.4555 | Planning date for 17-1/2 in. hole | 2027-05-01 |   |   |
| 2009-09-05 | 0 | 11 | 1165.25 | 8.4881 | Projected pressure at planning date, psig | 1494.82 |   |   |
| 2009-10-06 | 0 | 16 | 1163.01 | 8.4718 | Projected EMW, ppg | 10.8889 |   |   |
| 2009-11-04 | 0 | 23 | 1159.87 | 8.449 | Minimum static mud (+0.5), ppg | 11.4 |   |   |
| 2009-12-03 | 0 | 23 | 1159.87 | 8.449 | Planned mud, ppg | 11.5 |   |   |
| 2010-01-03 | 0 | 14 | 1163.9 | 8.4783 | Highest Nacatoch EMW planned mud can cover, ppg | 11 |   |   |
| 2010-02-10 | 0 | 28 | 1157.63 | 8.4326 | Same, as OB-3 pressure at perfs, psig | 1510.08 |   |   |
| 2010-03-10 | 0 | 14 | 1163.9 | 8.4783 |   |   |   |   |
| 2010-04-05 | 0 | 21 | 1160.77 | 8.4555 |   |   |   |   |
| 2010-05-11 | 0 | 11 | 1165.25 | 8.4881 | Cross-check 1: Pad C annuli, August 2026 | CF-27 | CF-29 | CF-30 |
| 2010-06-06 | 0 | 12 | 1164.8 | 8.4848 | Mud left behind 9-5/8 in. casing, ppg | 9.8 | 10.3 | 10.6 |
| 2010-07-10 | 0 | 16 | 1163.01 | 8.4718 | B-annulus, psig | 134 | 69 | 30 |
| 2010-08-11 | 0 | 12 | 1164.8 | 8.4848 | Nacatoch top, ft TVD (well KB) | 2637 | 2641 | 2641 |
| 2010-09-06 | 0 | 15 | 1163.46 | 8.4751 | Implied Nacatoch pressure, psig | 1477.82 | 1483.52 | 1485.72 |
| 2010-10-05 | 0 | 10 | 1165.7 | 8.4914 | Implied EMW at CF-31, ppg | 10.765 | 10.8065 | 10.8225 |
| 2010-11-09 | 0 | 22 | 1160.32 | 8.4522 | First non-zero annulus reading | 2021-08-18 | 2024-08-14 | 2025-11-14 |
| 2010-12-09 | 0 | 12 | 1164.8 | 8.4848 | Date OB-3 first passed that mud weight | 2021-09-08 | 2024-10-03 | 2025-12-05 |
| 2011-01-04 | 0 | 19 | 1161.66 | 8.462 | Three annuli and OB-3 agree within about 10 psi. Pressure in each annulus began when the sand passed the weight of the mud left behind pipe. |   |   |   |
| 2011-02-09 | 0 | 12 | 1164.8 | 8.4848 |   |   |   |   |
| 2011-03-09 | 0 | 7 | 1167.04 | 8.5012 | Cross-check 2: CF-30 kick, 4 June 2023 | Value |   |   |
| 2011-04-06 | 0 | 9 | 1166.14 | 8.4946 | SIDP, psi | 70 |   |   |
| 2011-05-03 | 0 | 8 | 1166.59 | 8.4979 | Mud, ppg | 9.6 |   |   |
| 2011-06-07 | 0 | 8 | 1166.59 | 8.4979 | Depth TVD, ft | 2655 |   |   |
| 2011-07-12 | 0 | 12 | 1164.8 | 8.4848 | Kick pore pressure, ppg | 10.107 |   |   |
| 2011-08-07 | 0 | 10 | 1165.7 | 8.4914 | OB-3 EMW on 9 June 2023, ppg | 10.07 |   |   |
| 2011-09-03 | 0 | 8 | 1166.59 | 8.4979 |   |   |   |   |
| 2011-10-06 | 0 | 12 | 1164.8 | 8.4848 | CF-09: can the Nacatoch move up the old hole? | Value | Note |   |
| 2011-11-05 | 0 | 14 | 1163.9 | 8.4783 | Mud between plugs, ppg | 9.5 | Form W-3, 1984 |   |
| 2011-12-09 | 0 | 16 | 1163.01 | 8.4718 | Nacatoch top, CF-09 KB, ft | 2627 | Form G-1 |   |
| 2012-01-12 | 2 | 1 | 1171.73 | 8.5353 | Mud pressure opposite Nacatoch, psig | 1297.74 |   |   |
| 2012-02-12 | 0 | 22 | 1160.32 | 8.4522 | Nacatoch pressure now, less mud, psi | 178.798 |   |   |
| 2012-03-04 | 0 | 10 | 1165.7 | 8.4914 | Date OB-3 first passed this | 2019-09-12 |   |   |
| 2012-04-03 | 0 | 19 | 1161.66 | 8.462 | 8-5/8 in. shoe, ft KB | 1410 |   |   |
| 2012-05-05 | 0 | 5 | 1167.94 | 8.5077 | Base of usable water, ft CF-09 KB | 1837 | Carried level from CF-31 by subsea |   |
| 2012-06-06 | 0 | 11 | 1165.25 | 8.4881 | Usable-water sands open in CF-09, ft | 427 | Shoe to base of usable water. Plug 3 covers only 1,410 to 1,465 of it |   |
| 2012-07-10 | 0 | 15 | 1163.46 | 8.4751 |   |   |   |   |
| 2012-08-07 | 0 | 13 | 1164.35 | 8.4816 |   |   |   |   |
| 2012-09-03 | 0 | 11 | 1165.25 | 8.4881 |   |   |   |   |
| 2012-10-12 | 0 | 16 | 1163.01 | 8.4718 |   |   |   |   |
| 2012-11-08 | 0 | 18 | 1162.11 | 8.4653 |   |   |   |   |
| 2012-12-07 | 0 | 2 | 1169.28 | 8.5175 |   |   |   |   |
| 2013-01-09 | 0 | 9 | 1166.14 | 8.4946 |   |   |   |   |
| 2013-02-04 | 0 | 4 | 1168.38 | 8.511 |   |   |   |   |
| 2013-04-04 | 0 | 4 | 1168.38 | 8.511 |   |   |   |   |
| 2013-05-06 | 2 | 3 | 1170.83 | 8.5288 |   |   |   |   |
| 2013-06-12 | 8 | 7 | 1175.04 | 8.5594 |   |   |   |   |
| 2013-07-06 | 0 | 5 | 1167.94 | 8.5077 |   |   |   |   |
| 2013-08-03 | 2 | 1 | 1171.73 | 8.5353 |   |   |   |   |
| 2013-09-12 | 10 | 3 | 1178.83 | 8.5871 |   |   |   |   |
| 2013-10-08 | 15 | 7 | 1182.04 | 8.6104 |   |   |   |   |

… (154 more rows in the original file)

(1 chart on this sheet)

**Sheet: Storage**

| Storage zone: book inventory against measured pressure |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Shut-in surveys. The first four surveys (2009 to 2010) set the original line of p/z against book inventory; later surveys are tested against it. |   |   |   |   |   |   |   |   |   |   |   |   |
| Survey | Book inventory, Bcf | Pressure, psia | z | p/z, psia | Inventory from 2009-10 line, Bcf | Book less measured, Bcf | Reduction | Value | Note |   |   |   |
| 2009-04-09 | 12.35 | 1125 | 0.9058 | 1242 | 12.3493 | 0.0007 | Slope, psi per Bcf | 101.149 |   |   |   |   |
| 2009-11-05 | 26.4 | 2299 | 0.863 | 2663.96 | 26.4074 | -0.0074 | Intercept, psi | -7.1149 |   |   |   |   |
| 2010-04-14 | 11.9 | 1087 | 0.9084 | 1196.61 | 11.9005 | -0.0005 | Average book less measured, last four surveys, Bcf | 0.7236 |   |   |   |   |
| 2010-11-04 | 26.75 | 2328 | 0.8629 | 2697.88 | 26.7428 | 0.0072 | Growth since 2013, Bcf/yr | 0.0555 |   |   |   |   |
| 2011-05-12 | 12.25 | 1120 | 0.9062 | 1235.93 | 12.2893 | -0.0393 | p from p/z: quadratic a (z table on this sheet) | -0 |   |   |   |   |
| 2011-11-08 | 26.1 | 2270 | 0.8632 | 2629.75 | 26.0692 | 0.0308 | b | 0.8462 |   |   |   |   |
| 2012-04-18 | 15.2 | 1362 | 0.8915 | 1527.76 | 15.1745 | 0.0255 | c | 81.7473 |   |   |   |   |
| 2012-11-06 | 26.85 | 2333 | 0.8629 | 2703.67 | 26.8 | 0.05 |   |   |   |   |   |   |
| 2013-04-10 | 11.7 | 1068 | 0.9096 | 1174.14 | 11.6784 | 0.0216 | Pressure forecast | Date | Book, Bcf | Less shortfall, Bcf | p/z, psia | Pressure, psia |
| 2013-11-07 | 26.55 | 2309 | 0.863 | 2675.55 | 26.522 | 0.028 | Woodbine opened, plan | 2027-05-14 | 14.7839 | 13.9562 | 1404.53 | 1259.9 |
| 2014-04-09 | 11.15 | 1018 | 0.9131 | 1114.88 | 11.0926 | 0.0574 | Woodbine opened, all contingency used | 2027-05-20 | 15.2484 | 14.4198 | 1451.43 | 1298.88 |
| 2014-11-12 | 26.75 | 2315 | 0.8629 | 2682.81 | 26.5938 | 0.1562 | First withdrawal, 1 Nov 2027 | 2027-11-01 | 26.6 | 25.7463 | 2597.09 | 2244.02 |
| 2015-04-15 | 12.6 | 1131 | 0.9054 | 1249.17 | 12.4202 | 0.1798 | Mid December 2027 | 2027-12-15 | 23.6516 | 22.7913 | 2298.19 | 1998.76 |
| 2015-11-05 | 26.9 | 2324 | 0.8629 | 2693.24 | 26.6969 | 0.2031 | 20 January 2028 | 2028-01-20 | 19.3548 | 18.489 | 1863.02 | 1640.02 |
| 2016-04-13 | 14.85 | 1317 | 0.894 | 1473.15 | 14.6346 | 0.2154 | 15 February 2028 | 2028-02-15 | 16.0379 | 15.1681 | 1527.12 | 1361.75 |
| 2016-11-09 | 26.7 | 2304 | 0.863 | 2669.76 | 26.4647 | 0.2353 | 31 March 2028 (the requirement) | 2028-03-31 | 12 | 11.1234 | 1118 | 1021.23 |
| 2017-04-12 | 13.3 | 1182 | 0.9022 | 1310.13 | 13.0229 | 0.2771 |   |   |   |   |   |   |
| 2017-11-08 | 26.45 | 2271 | 0.8632 | 2630.91 | 26.0807 | 0.3693 | 31 March pressure if book inventory were right, psia | 1095.18 |   |   |   |   |
| 2018-04-11 | 11.45 | 1025 | 0.9126 | 1123.16 | 11.1744 | 0.2756 | Difference, psi | 73.9506 |   |   |   |   |
| 2018-11-07 | 26.6 | 2282 | 0.8631 | 2643.96 | 26.2097 | 0.3903 |   |   |   |   |   |   |
| 2019-04-14 | 12.06 | 1070 | 0.9095 | 1176.47 | 11.7014 | 0.3586 | Woodbine fracture against storage pressure | Value | Note |   |   |   |
| 2019-11-06 | 26.8 | 2294 | 0.863 | 2658.17 | 26.3502 | 0.4498 | CF-18 parting pressure, psi | 3180 | at 2,290 psia, 4,905 ft |   |   |   |
| 2020-04-15 | 13.9 | 1219 | 0.8999 | 1354.6 | 13.4625 | 0.4375 | CF-29 closure, psi | 2455 | at 1,075 psia, 4,905 ft |   |   |   |
| 2020-11-05 | 26.85 | 2293 | 0.863 | 2657.01 | 26.3387 | 0.5113 | Change in fracture per psi of storage pressure | 0.5967 |   |   |   |   |
| 2021-04-14 | 11.35 | 1000 | 0.9144 | 1093.61 | 10.8823 | 0.4677 | Fracture on plan date, ppg | 10.0578 |   |   |   |   |
| 2021-11-10 | 26.35 | 2246 | 0.8634 | 2601.34 | 25.7884 | 0.5616 | Pore pressure on plan date, ppg | 4.882 |   |   |   |   |
| 2022-04-13 | 12.05 | 1055 | 0.9105 | 1158.7 | 11.5258 | 0.5242 | ECD if 12-1/4 in. mud reached the Woodbine, ppg | 10.6 | above fracture: do not drill into the sand with 10.3 mud |   |   |   |
| 2022-11-09 | 26.7 | 2274 | 0.8632 | 2634.38 | 26.115 | 0.585 |   |   |   |   |   |   |
| 2023-04-12 | 13.75 | 1196 | 0.9013 | 1326.97 | 13.1894 | 0.5606 |   |   |   |   |   |   |
| 2023-11-08 | 26.8 | 2278 | 0.8631 | 2639.32 | 26.1638 | 0.6362 |   |   |   |   |   |   |
| 2024-04-10 | 13.1 | 1135 | 0.9052 | 1253.87 | 12.4666 | 0.6334 |   |   |   |   |   |   |
| 2024-11-06 | 26.65 | 2260 | 0.8632 | 2618.16 | 25.9547 | 0.6953 |   |   |   |   |   |   |
| 2025-04-09 | 11.8 | 1013 | 0.9134 | 1109.04 | 11.0348 | 0.7652 |   |   |   |   |   |   |
| 2025-11-05 | 26.5 | 2244 | 0.8634 | 2599.03 | 25.7655 | 0.7345 |   |   |   |   |   |   |
| 2026-04-15 | 12.6 | 1087 | 0.9084 | 1196.61 | 11.9005 | 0.6995 |   |   |   |   |   |   |

**Sheet: MudWindow**

| Mud weight window, section by section |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Clause 5.2: static at least 0.5 over highest pore pressure; static + 0.3 ECD at least 0.3 under lowest fracture or loss gradient. Stability from the prognosis. |   |   |   |   |   |   |   |   |   |   |
| Section | From TVD | To TVD | Highest pore, ppg | Lowest fracture / loss, ppg | Minimum by pore + 0.5 | Minimum by stability | Maximum static (fracture - 0.6) | Planned static | Planned ECD | Check |
| 26 in. surface | 100 | 1950 | 8.7 | 11.5 | 9.2 | 9 | 10.9 | 9.2 | 9.5 | OK |
| 17-1/2 in. intermediate | 1950 | 3300 | 10.8889 | 13.4 | 11.3889 | 9.1713 | 12.8 | 11.5 | 11.8 | OK |
| 12-1/4 in. production | 3300 | 4885 | 9 | 11.2 | 9.5 | 10.0425 | 10.6 | 10.3 | 10.6 | OK |
| 8-1/2 in. storage zone (Woodbine) | 4885 | 4973 | 4.882 | 10.0578 | 5.382 | 0 | 9.4578 | 8.6 | 8.9 | OK |
| 8-1/2 in., 20 ft of Eagle Ford | 4885 | 4905 | 9 | 10.0578 | 9.5 | 10.0425 | 9.4578 | 8.6 | 8.9 | DEVIATION: no weight meets both |
| Test of the CF-27 concept: one 12-1/4 in. section from 1,950 ft to the caprock |   |   |   |   |   |   |   |   |   |   |
| CF-27 concept, 2027 pressures | 1950 | 4885 | 10.8889 | 11.2 | 11.3889 | 10.0425 | 10.6 | none |   | FAIL: no mud weight works |
| Gap between lowest safe and highest safe mud, ppg | 0.8 |   |   |   |   |   |   |   |   |   |
| CF-27 itself, 2011 pressures | 1948 | 4891 | 9 | 11.2 | 9.5 | 9.8 | 10.6 | 9.8 | 10.1 | OK in 2011, sand was 8.5 ppg |
| Stability table (prognosis) | Inclination | Midway/Navarro/Taylor | Eagle Ford |   |   |   |   |   |   |   |
|   | 0 | 9 | 9.5 |   |   |   |   |   |   |   |
|   | 15 | 9 | 9.6 |   |   |   |   |   |   |   |
|   | 25 | 9.1 | 9.9 |   |   |   |   |   |   |   |
|   | 30 | 9.2 | 10.1 |   |   |   |   |   |   |   |
|   | 35 | 9.3 | 10.4 |   |   |   |   |   |   |   |
|   | 40 | 9.5 | 10.8 |   |   |   |   |   |   |   |
|   | 45 | 9.7 | 11.3 |   |   |   |   |   |   |   |
|   | 50 | 9.9 | 11.8 |   |   |   |   |   |   |   |
| Planned tangent angle, deg | 28.5627 | 9.1713 | 10.0425 |   |   |   |   |   |   |   |

**Sheet: Tubing**

| Tubing size: rate, wellhead pressure and erosional velocity |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Marches up the tubing in ten steps from the deliverability curve. Papay z-factor, Swamee-Jain friction, 0.0018 in. roughness. |   |   |   |   |   |   |   |   |   |
| Case | 5-1/2 in. 31 Mar | 4-1/2 in. 31 Mar | 3-1/2 in. 31 Mar | 5-1/2 in. 1 Nov | 5-1/2 in. mid Dec | 5-1/2 in. 20 Jan | 5-1/2 in. 15 Feb | Most it can flow at 550 psig, 31 Mar | Same, if book inventory were right |
| Storage pressure, psia | 1021.23 | 1021.23 | 1021.23 | 2244.02 | 1998.76 | 1640.02 | 1361.75 | 1021.23 | 1095.18 |
| Rate, MMscf/d | 28 | 28 | 28 | 28 | 28 | 28 | 28 | 33.6 | 38.5 |
| Tubing ID, in. | 4.892 | 3.958 | 2.992 | 4.892 | 4.892 | 4.892 | 4.892 | 4.892 | 4.892 |
| Flowing pressure at zone, psia | 868.636 | 868.636 | 868.636 | 2178.82 | 1925.27 | 1549.61 | 1251.4 | 825.053 | 877.516 |
| Friction factor (Moody) | 0.0158 | 0.0165 | 0.0175 | 0.0158 | 0.0158 | 0.0158 | 0.0158 | 0.0157 | 0.0157 |
| Depth MD to zone, ft | 5202.44 | 5202.44 | 5202.44 | 5202.44 | 5202.44 | 5202.44 | 5202.44 | 5202.44 | 5202.44 |
| Depth TVD to zone, ft | 4905 | 4905 | 4905 | 4905 | 4905 | 4905 | 4905 | 4905 | 4905 |
| Bottom temperature, F | 141 | 141 | 141 | 141 | 141 | 141 | 141 | 141 | 141 |
| Wellhead temperature, F | 84 | 84 | 84 | 95 | 95 | 90 | 87 | 84 | 84 |
| Pressure up the tubing |   |   |   |   |   |   |   |   |   |
| Pressure at 10% of depth from zone, psia | 848.998 | 826.587 | 705.385 | 2151.57 | 1900.23 | 1527.54 | 1231.14 | 800.147 | 848.22 |
| Pressure at 20% of depth from zone, psia | 829.331 | 783.45 | 495.348 | 2124.31 | 1875.21 | 1505.5 | 1210.91 | 775.06 | 818.628 |
| Pressure at 30% of depth from zone, psia | 809.632 | 739.015 | 0 | 2097.04 | 1850.2 | 1483.48 | 1190.7 | 749.769 | 788.702 |
| Pressure at 40% of depth from zone, psia | 789.896 | 693.009 | 0 | 2069.78 | 1825.21 | 1461.47 | 1170.52 | 724.248 | 758.394 |
| Pressure at 50% of depth from zone, psia | 770.117 | 645.068 | 0 | 2042.5 | 1800.23 | 1439.49 | 1150.35 | 698.466 | 727.649 |
| Pressure at 60% of depth from zone, psia | 750.289 | 594.69 | 0 | 2015.23 | 1775.26 | 1417.53 | 1130.22 | 672.387 | 696.4 |
| Pressure at 70% of depth from zone, psia | 730.407 | 541.15 | 0 | 1987.94 | 1750.32 | 1395.59 | 1110.1 | 645.968 | 664.565 |
| Pressure at 80% of depth from zone, psia | 710.462 | 483.337 | 0 | 1960.66 | 1725.39 | 1373.67 | 1090.01 | 619.159 | 632.043 |
| Pressure at 90% of depth from zone, psia | 690.446 | 419.402 | 0 | 1933.37 | 1700.48 | 1351.78 | 1069.95 | 591.898 | 598.709 |
| Pressure at 100% of depth from zone, psia | 670.349 | 345.831 | 0 | 1906.08 | 1675.59 | 1329.91 | 1049.91 | 564.109 | 564.403 |
| Flowing wellhead pressure, psig | 655.649 | 331.131 | 0 | 1891.38 | 1660.89 | 1315.21 | 1035.21 | 549.409 | 549.703 |
| Margin over 550 psig, psi | 105.649 | -218.869 | -550 | 1341.38 | 1110.89 | 765.214 | 485.209 | -0.5912 | -0.2973 |
| Rate and pressure check | OK | FAIL | FAIL | OK | OK | OK | OK | At 550 psig | At 550 psig |
| Lowest wellhead pressure for velocity check, psig | 550 | 550 | 550 | 550 | 550 | 550 | 550 | 550 | 550 |
| z at wellhead | 0.915 | 0.915 | 0.915 | 0.9209 | 0.9209 | 0.9183 | 0.9167 | 0.915 | 0.915 |
| Gas density, lb/ft3 | 1.8378 | 1.8378 | 1.8378 | 1.79 | 1.79 | 1.8113 | 1.8244 | 1.8378 | 1.8378 |
| Erosional velocity (C = 100), ft/s | 73.7658 | 73.7658 | 73.7658 | 74.7441 | 74.7441 | 74.3019 | 74.0346 | 73.7658 | 73.7658 |
| Gas velocity, ft/s | 61.8704 | 94.5158 | 165.399 | 63.5225 | 63.5225 | 62.773 | 62.3222 | 74.2445 | 85.0718 |
| Velocity as % of limit | 0.8387 | 1.2813 | 2.2422 | 0.8499 | 0.8499 | 0.8448 | 0.8418 | 1.0065 | 1.1533 |
| Highest rate at C = 100, MMscf/d | 33.3834 | 21.8529 | 12.4876 | 32.9464 | 32.9464 | 33.1425 | 33.2621 | 33.3834 | 33.3834 |
| Velocity check | OK | FAIL | FAIL | OK | OK | OK | OK | Trial rate | Trial rate |
| Reading: 5-1/2 in. makes 28 MMscf/d with over 100 psi to spare on 31 March. 4-1/2 in. cannot reach 550 psig and runs about 30% over the velocity limit. 3-1/2 in. cannot flow the rate (0 = will not flow). |   |   |   |   |   |   |   |   |   |
| Velocity is checked at 550 psig in every column because that is the lowest wellhead pressure at which the rate is required (clause 4.2). |   |   |   |   |   |   |   |   |   |
| Rates in the last two columns are trial values set so wellhead pressure comes to 550 psig. They show what 74 psi of storage pressure costs one 5-1/2 in. well. |   |   |   |   |   |   |   |   |   |
| Loss of capacity from the inventory shortfall | 0.1273 |   |   |   |   |   |   |   |   |

**Sheet: Survey**

| Planned survey listing (minimum curvature) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Build and hold from slot C-6 to the north-west part of the target box. Change the blue cells and the listing follows. |   |   |   |   |   |   |   |   |   |   |   |
| Plan input | Value | Unit | Note |   |   |   |   |   |   |   |   |
| Target E at Woodbine top | 13015 | ft grid | Box is 12,960 to 13,560 |   |   |   |   |   |   |   |   |
| Target N at Woodbine top | 10060 | ft grid | Box is 9,615 to 10,115 |   |   |   |   |   |   |   |   |
| Kick-off point | 2000 | ft | 50 ft below 20 in. shoe. Offsets kicked off at 2,050 to 2,100, too deep here |   |   |   |   |   |   |   |   |
| Build rate | 2.5 | deg/100 ft | Limit 3.0 (7.1) |   |   |   |   |   |   |   |   |
| Displacement to target | 1263.82 | ft |   |   |   |   |   |   |   |   |   |
| Azimuth, grid | 25.0443 | deg |   |   |   |   |   |   |   |   |   |
| Tangent inclination | 28.5627 | deg | Limit 45 in caprock (7.2) |   |   |   |   |   |   |   |   |
| End of build MD | 3142.51 | ft |   |   |   |   |   |   |   |   |   |
| 13-3/8 in. shoe MD | 3375.04 | ft |   |   |   |   |   |   |   |   |   |
| Woodbine top MD | 5202.44 | ft |   |   |   |   |   |   |   |   |   |
| 9-5/8 in. shoe MD | 5179.67 | ft |   |   |   |   |   |   |   |   |   |
| Total depth MD | 5279.86 | ft |   |   |   |   |   |   |   |   |   |
| Grid to magnetic | 0.9 | deg | Grid azimuth = magnetic + 0.9, April 2027 (well list, Grid tab) |   |   |   |   |   |   |   |   |
| Distance from W / N box edge | 55 | ft |   | 55 |   |   |   |   |   |   |   |
| Position uncertainty at target | 52.0244 | ft | 10 ft per 1,000 ft MD (7.3): smaller than the distance to either edge |   |   |   |   |   |   |   |   |
| Point | MD, ft | Inclination, deg | Azimuth grid, deg | Azimuth magnetic, deg | TVD, ft | Subsea, ft | E, ft | N, ft | Displacement, ft | Dogleg, deg/100 ft | Section |
|   | 0 | 0 | 0 | 0 | 0 | 437 | 12480 | 8915 | 0 | 0 | 26 in. hole |
|   | 250 | 0 | 0 | 0 | 250 | 187 | 12480 | 8915 | 0 | 0 | 26 in. hole |
|   | 500 | 0 | 0 | 0 | 500 | -63 | 12480 | 8915 | 0 | 0 | 26 in. hole |
|   | 750 | 0 | 0 | 0 | 750 | -313 | 12480 | 8915 | 0 | 0 | 26 in. hole |
|   | 1000 | 0 | 0 | 0 | 1000 | -563 | 12480 | 8915 | 0 | 0 | 26 in. hole |
|   | 1250 | 0 | 0 | 0 | 1250 | -813 | 12480 | 8915 | 0 | 0 | 26 in. hole |
|   | 1500 | 0 | 0 | 0 | 1500 | -1063 | 12480 | 8915 | 0 | 0 | 26 in. hole |
|   | 1750 | 0 | 0 | 0 | 1750 | -1313 | 12480 | 8915 | 0 | 0 | 26 in. hole |
| 20 in. shoe | 1950 | 0 | 0 | 0 | 1950 | -1513 | 12480 | 8915 | 0 | 0 | 26 in. hole |
| Kick-off | 2000 | 0 | 0 | 0 | 2000 | -1563 | 12480 | 8915 | 0 | 0 | 17-1/2 in. hole |
|   | 2050 | 1.25 | 25.0443 | 24.1443 | 2050 | -1613 | 12480.2 | 8915.49 | 0.5454 | 2.5 | 17-1/2 in. hole |
|   | 2100 | 2.5 | 25.0443 | 24.1443 | 2099.97 | -1662.97 | 12480.9 | 8916.98 | 2.1813 | 2.5 | 17-1/2 in. hole |
|   | 2150 | 3.75 | 25.0443 | 24.1443 | 2149.89 | -1712.89 | 12482.1 | 8919.45 | 4.907 | 2.5 | 17-1/2 in. hole |
|   | 2200 | 5 | 25.0443 | 24.1443 | 2199.75 | -1762.75 | 12483.7 | 8922.9 | 8.7211 | 2.5 | 17-1/2 in. hole |
|   | 2250 | 6.25 | 25.0443 | 24.1443 | 2249.5 | -1812.5 | 12485.8 | 8927.34 | 13.6219 | 2.5 | 17-1/2 in. hole |
|   | 2300 | 7.5 | 25.0443 | 24.1443 | 2299.14 | -1862.14 | 12488.3 | 8932.76 | 19.6069 | 2.5 | 17-1/2 in. hole |
|   | 2350 | 8.75 | 25.0443 | 24.1443 | 2348.64 | -1911.64 | 12491.3 | 8939.17 | 26.6735 | 2.5 | 17-1/2 in. hole |
|   | 2400 | 10 | 25.0443 | 24.1443 | 2397.97 | -1960.97 | 12494.7 | 8946.54 | 34.8181 | 2.5 | 17-1/2 in. hole |
|   | 2450 | 11.25 | 25.0443 | 24.1443 | 2447.11 | -2010.11 | 12498.6 | 8954.9 | 44.0369 | 2.5 | 17-1/2 in. hole |
|   | 2500 | 12.5 | 25.0443 | 24.1443 | 2496.04 | -2059.04 | 12503 | 8964.22 | 54.3255 | 2.5 | 17-1/2 in. hole |
|   | 2550 | 13.75 | 25.0443 | 24.1443 | 2544.74 | -2107.74 | 12507.8 | 8974.5 | 65.6791 | 2.5 | 17-1/2 in. hole |
|   | 2600 | 15 | 25.0443 | 24.1443 | 2593.17 | -2156.17 | 12513.1 | 8985.75 | 78.0923 | 2.5 | 17-1/2 in. hole |
| Nacatoch top | 2648.62 | 16.2156 | 25.0443 | 24.1443 | 2640 | -2203 | 12518.6 | 8997.6 | 91.1744 | 2.5 | 17-1/2 in. hole |
|   | 2700 | 17.5 | 25.0443 | 24.1443 | 2689.17 | -2252.17 | 12524.9 | 9011.1 | 106.073 | 2.5 | 17-1/2 in. hole |
| Nacatoch base | 2710.32 | 17.7579 | 25.0443 | 24.1443 | 2699 | -2262 | 12526.2 | 9013.93 | 109.198 | 2.5 | 17-1/2 in. hole |
|   | 2750 | 18.75 | 25.0443 | 24.1443 | 2736.68 | -2299.68 | 12531.5 | 9025.19 | 121.627 | 2.5 | 17-1/2 in. hole |
|   | 2800 | 20 | 25.0443 | 24.1443 | 2783.85 | -2346.85 | 12538.5 | 9040.22 | 138.214 | 2.5 | 17-1/2 in. hole |
|   | 2850 | 21.25 | 25.0443 | 24.1443 | 2830.65 | -2393.65 | 12546 | 9056.18 | 155.827 | 2.5 | 17-1/2 in. hole |
|   | 2900 | 22.5 | 25.0443 | 24.1443 | 2877.05 | -2440.05 | 12553.9 | 9073.05 | 174.455 | 2.5 | 17-1/2 in. hole |
|   | 2950 | 23.75 | 25.0443 | 24.1443 | 2923.03 | -2486.03 | 12562.2 | 9090.84 | 194.092 | 2.5 | 17-1/2 in. hole |
|   | 3000 | 25 | 25.0443 | 24.1443 | 2968.57 | -2531.57 | 12570.9 | 9109.54 | 214.727 | 2.5 | 17-1/2 in. hole |
|   | 3050 | 26.25 | 25.0443 | 24.1443 | 3013.65 | -2576.65 | 12580.1 | 9129.13 | 236.35 | 2.5 | 17-1/2 in. hole |
|   | 3100 | 27.5 | 25.0443 | 24.1443 | 3058.25 | -2621.25 | 12589.6 | 9149.61 | 258.952 | 2.5 | 17-1/2 in. hole |
| End of build | 3142.51 | 28.5627 | 25.0443 | 24.1443 | 3095.77 | -2658.77 | 12598.1 | 9167.7 | 278.928 | 2.5 | 17-1/2 in. hole |
|   | 3150 | 28.5627 | 25.0443 | 24.1443 | 3102.35 | -2665.35 | 12599.6 | 9170.95 | 282.511 | 0 | 17-1/2 in. hole |
|   | 3200 | 28.5627 | 25.0443 | 24.1443 | 3146.27 | -2709.27 | 12609.7 | 9192.61 | 306.417 | 0 | 17-1/2 in. hole |
|   | 3250 | 28.5627 | 25.0443 | 24.1443 | 3190.18 | -2753.18 | 12619.8 | 9214.27 | 330.323 | 0 | 17-1/2 in. hole |
|   | 3300 | 28.5627 | 25.0443 | 24.1443 | 3234.1 | -2797.1 | 12630 | 9235.92 | 354.229 | 0 | 17-1/2 in. hole |
|   | 3350 | 28.5627 | 25.0443 | 24.1443 | 3278.01 | -2841.01 | 12640.1 | 9257.58 | 378.135 | 0 | 17-1/2 in. hole |
| 13-3/8 in. shoe | 3375.04 | 28.5627 | 25.0443 | 24.1443 | 3300 | -2863 | 12645.1 | 9268.43 | 390.106 | 0 | 17-1/2 in. hole |
|   | 3400 | 28.5627 | 25.0443 | 24.1443 | 3321.92 | -2884.92 | 12650.2 | 9279.24 | 402.041 | 0 | 12-1/4 in. hole |

… (40 more rows in the original file)

**Sheet: OffsetSurveys**

| Pad C offset surveys |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Copied from CF\_Well\_List\_and\_Surveys.xlsx, with subsea depth added so wells with different KB can be compared. |   |   |   |   |   |   |   |
| Well | MD, ft | Inc, deg | Azi, deg | TVD, ft | E, ft | N, ft | Depth below sea level, ft |
| CF-27 | 0 | 0 | 358 | 0 | 12360 | 8915 | -434 |
| CF-27 | 500 | 0.31 | 294 | 500 | 12358.8 | 8915.6 | 66 |
| CF-27 | 1000 | 0.41 | 304.1 | 1000 | 12356 | 8917.1 | 566 |
| CF-27 | 1500 | 0.48 | 237 | 1500 | 12352.8 | 8917 | 1066 |
| CF-27 | 2000 | 0.26 | 75.5 | 2000 | 12352.1 | 8916.1 | 1566 |
| CF-27 | 2095 | 0.43 | 61.7 | 2095 | 12352.6 | 8916.3 | 1661 |
| CF-27 | 2190 | 2.21 | 150.9 | 2189.9 | 12353.8 | 8914.9 | 1755.9 |
| CF-27 | 2285 | 4.6 | 151.5 | 2284.8 | 12356.5 | 8909.9 | 1850.8 |
| CF-27 | 2380 | 6.88 | 151.7 | 2379.3 | 12361.1 | 8901.6 | 1945.3 |
| CF-27 | 2475 | 9.37 | 151.1 | 2473.3 | 12367.5 | 8889.8 | 2039.3 |
| CF-27 | 2570 | 11.84 | 151.2 | 2566.7 | 12376 | 8874.5 | 2132.7 |
| CF-27 | 2665 | 14.06 | 149.8 | 2659.3 | 12386.5 | 8856 | 2225.3 |
| CF-27 | 2760 | 16.51 | 150.6 | 2750.9 | 12398.9 | 8834.2 | 2316.9 |
| CF-27 | 2855 | 18.98 | 151.2 | 2841.4 | 12413 | 8808.9 | 2407.4 |
| CF-27 | 2950 | 21.1 | 151.6 | 2930.6 | 12428.5 | 8780.3 | 2496.6 |
| CF-27 | 3045 | 21.92 | 151.3 | 3019 | 12445.2 | 8749.7 | 2585 |
| CF-27 | 3140 | 21.98 | 151.2 | 3107.1 | 12462.3 | 8718.6 | 2673.1 |
| CF-27 | 3235 | 21.78 | 150.9 | 3195.3 | 12479.4 | 8687.6 | 2761.3 |
| CF-27 | 3330 | 21.86 | 151 | 3283.5 | 12496.5 | 8656.7 | 2849.5 |
| CF-27 | 3425 | 22.16 | 151.9 | 3371.5 | 12513.6 | 8625.5 | 2937.5 |
| CF-27 | 3520 | 21.99 | 150.9 | 3459.6 | 12530.7 | 8594.1 | 3025.6 |
| CF-27 | 3615 | 21.87 | 150.7 | 3547.7 | 12548 | 8563.1 | 3113.7 |
| CF-27 | 3710 | 21.84 | 151.1 | 3635.9 | 12565.2 | 8532.3 | 3201.9 |
| CF-27 | 3805 | 21.85 | 151.2 | 3724 | 12582.3 | 8501.3 | 3290 |
| CF-27 | 3900 | 21.85 | 150.6 | 3812.2 | 12599.5 | 8470.4 | 3378.2 |
| CF-27 | 3995 | 21.84 | 151.7 | 3900.4 | 12616.5 | 8439.5 | 3466.4 |
| CF-27 | 4090 | 21.87 | 150.6 | 3988.6 | 12633.6 | 8408.5 | 3554.6 |
| CF-27 | 4185 | 21.92 | 150.9 | 4076.7 | 12650.9 | 8377.6 | 3642.7 |
| CF-27 | 4280 | 21.92 | 150.9 | 4164.9 | 12668.1 | 8346.6 | 3730.9 |
| CF-27 | 4375 | 21.79 | 151.6 | 4253 | 12685.1 | 8315.6 | 3819 |
| CF-27 | 4470 | 22.04 | 150.6 | 4341.2 | 12702.3 | 8284.5 | 3907.2 |
| CF-27 | 4565 | 21.92 | 151.3 | 4429.3 | 12719.6 | 8253.5 | 3995.3 |
| CF-27 | 4660 | 22.12 | 150.3 | 4517.3 | 12737 | 8222.4 | 4083.3 |
| CF-27 | 4755 | 22.11 | 151.5 | 4605.3 | 12754.3 | 8191.1 | 4171.3 |
| CF-27 | 4850 | 21.84 | 151.1 | 4693.4 | 12771.4 | 8159.9 | 4259.4 |
| CF-27 | 4945 | 21.94 | 150.9 | 4781.6 | 12788.6 | 8129 | 4347.6 |
| CF-27 | 5040 | 22.13 | 151.2 | 4869.6 | 12805.8 | 8097.8 | 4435.6 |
| CF-27 | 5135 | 21.79 | 149.3 | 4957.7 | 12823.5 | 8066.9 | 4523.7 |
| CF-27 | 5146 | 22.06 | 149.9 | 4968 | 12825.6 | 8063.4 | 4534 |
| CF-29 | 0 | 0 | 56.1 | 0 | 12400 | 8915 | -438 |
| CF-29 | 500 | 0.22 | 61.3 | 500 | 12400.8 | 8915.5 | 62 |
| CF-29 | 1000 | 0.35 | 172.7 | 1000 | 12401.9 | 8914.4 | 562 |
| CF-29 | 1500 | 0.4 | 21.9 | 1500 | 12402.7 | 8914.5 | 1062 |
| CF-29 | 2000 | 0.27 | 7.6 | 2000 | 12403.5 | 8917.2 | 1562 |
| CF-29 | 2095 | 1.16 | 82.8 | 2095 | 12404.5 | 8917.6 | 1657 |
| CF-29 | 2190 | 3.35 | 228.7 | 2189.9 | 12403.4 | 8915.9 | 1751.9 |
| CF-29 | 2285 | 5.86 | 231.3 | 2284.6 | 12397.5 | 8911 | 1846.6 |
| CF-29 | 2380 | 8.47 | 228.4 | 2378.9 | 12388.5 | 8903.3 | 1940.9 |
| CF-29 | 2475 | 10.4 | 229.7 | 2472.6 | 12376.7 | 8893.1 | 2034.6 |
| CF-29 | 2570 | 12.92 | 228.4 | 2565.6 | 12362.3 | 8880.5 | 2127.6 |
| CF-29 | 2665 | 15.29 | 229.3 | 2657.7 | 12344.8 | 8865.3 | 2219.7 |
| CF-29 | 2760 | 17.59 | 229.9 | 2748.8 | 12324.3 | 8847.9 | 2310.8 |
| CF-29 | 2855 | 20.28 | 230.5 | 2838.7 | 12300.6 | 8828.2 | 2400.7 |
| CF-29 | 2950 | 22.51 | 228.6 | 2927.2 | 12274.3 | 8805.7 | 2489.2 |
| CF-29 | 3045 | 24.63 | 229.7 | 3014.2 | 12245.5 | 8780.9 | 2576.2 |
| CF-29 | 3140 | 25.1 | 229.7 | 3100.4 | 12215.1 | 8755.1 | 2662.4 |
| CF-29 | 3235 | 25.19 | 229.5 | 3186.4 | 12184.3 | 8728.9 | 2748.4 |

… (60 more rows in the original file)

**Sheet: AntiCollision**

| Separation factor along the planned path |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SF = center distance / (planned-well uncertainty + offset uncertainty). Minimum 1.5 (clause 7.3). Planned well 10 ft/1,000 ft MD; gyro offsets 3 ft/1,000 ft; CF-09 from its own inclination record. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CF-09 record: depth, ft KB | Accumulated displacement, ft |   | CF-09 has no directional survey. Its 1966 Form W-12 gives angle but not direction, so the hole can be anywhere inside a circle of this radius round the surface location. The full radius is used as its uncertainty. |   |   |   |   |   |   |   |   |   |   |   |   |
| 0 | 0 |   | CF-09 surface E |   | 13078 |   |   |   |   |   |   |   |   |   |   |
| 500 | 4.4 |   | CF-09 surface N |   | 9549 |   |   |   |   |   |   |   |   |   |   |
| 1000 | 10.9 |   | CF-09 KB |   | 424 |   |   |   |   |   |   |   |   |   |   |
| 1500 | 19.6 |   | Reading allowance (sensitivity), deg |   | 0.25 | Totco charts read to the nearest quarter degree; shown as a sensitivity only |   |   |   |   |   |   |   |   |   |
| 2000 | 30.5 |   | OB-3 E / N at depth |   | 12792 | 9446 |   |   |   |   |   |   |   |   |   |
| 2500 | 45.8 |   | OB-3 KB, TD |   | 413 | 2690 |   |   |   |   |   |   |   |   |   |
| 3000 | 63.3 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3500 | 82.9 |   | Result | Lowest SF | At MD, ft | Distance there, ft | Check |   | Alternatives tested (same method, checked in a separate 3-D run) |   |   |   | CF-09 SF | CF-30 SF | Result |
| 4000 | 104.7 |   | CF-09 | 1.7656 | 4400 | 278.411 | OK |   | Box center 13,260 / 9,865, kick-off 2,000 |   |   |   | 0.38 | 1.54 | FAIL |
| 4500 | 128.7 |   | CF-09 + reading | 1.5823 | 4400 | 278.411 | OK |   | East side 13,500 / 9,865, kick-off 2,000 |   |   |   | 0.38 | 1.54 | FAIL |
| 4962 | 148.8 |   | CF-27 | 4.4631 | 2300 | 133.399 | OK |   | Plan 13,015 / 10,060, kick-off 2,100 as CF-27 |   |   |   | 1.74 | 1.48 | FAIL |
|   |   |   | CF-29 | 2.8003 | 2150 | 78.2769 | OK |   | Plan 13,015 / 10,060, kick-off 2,050 |   |   |   | 1.75 | 1.49 | FAIL |
|   |   |   | CF-30 | 1.5232 | 2100 | 41.5867 | OK |   | Plan 13,015 / 10,060, kick-off 2,000 |   |   |   | 1.77 | 1.52 | OK |
|   |   |   | OB-3 | 12.5122 | 3000 | 476.339 | OK |   |   |   |   |   |   |   |   |
|   |   |   | Least room to drift toward CF-09, ft | 41.8814 |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | CF-30 SF at that depth with gyro in both wells | 3.3005 |   |   |   |   |   |   |   |   |   |   |   |
| MD, ft | Depth below sea level, ft | E, ft | N, ft | Own uncertainty, ft | CF-09 radius, ft | CF-09 distance, ft | CF-09 SF | CF-09 SF with reading allowance | Room to drift toward CF-09 before SF 1.5, ft | CF-27 row | CF-27 distance, ft | CF-27 SF | CF-29 row | CF-29 distance, ft | CF-29 SF |
| 250 | -187 | 12480 | 8915 | 2.5 | 2.0856 | 871.527 | 190.057 | 155.084 | 864.649 | 1 | 120.593 | 37.2086 | 1 | 79.5988 | 24.4694 |
| 500 | 63 | 12480 | 8915 | 5 | 4.2856 | 871.527 | 93.858 | 76.3791 | 857.599 | 1 | 121.194 | 18.6711 | 2 | 79.1994 | 12.1789 |
| 750 | 313 | 12480 | 8915 | 7.5 | 7.481 | 871.527 | 58.1755 | 47.8946 | 849.056 | 2 | 122.591 | 12.585 | 2 | 78.6478 | 8.064 |
| 1000 | 563 | 12480 | 8915 | 10 | 10.731 | 871.527 | 42.0398 | 34.8087 | 840.431 | 2 | 124.001 | 9.5451 | 3 | 78.1007 | 6.0064 |
| 1250 | 813 | 12480 | 8915 | 12.5 | 15.0238 | 871.527 | 31.6645 | 26.4731 | 830.242 | 3 | 125.597 | 7.7334 | 3 | 77.7003 | 4.7807 |
| 1500 | 1063 | 12480 | 8915 | 15 | 19.3738 | 871.527 | 25.3544 | 21.3285 | 819.967 | 3 | 127.197 | 6.5259 | 4 | 77.3 | 3.9635 |
| 1750 | 1313 | 12480 | 8915 | 17.5 | 24.7666 | 871.527 | 20.6198 | 17.4845 | 808.128 | 4 | 127.555 | 5.609 | 4 | 76.9032 | 3.3799 |
| 1950 | 1513 | 12480 | 8915 | 19.5 | 29.1266 | 871.527 | 17.9229 | 15.2689 | 798.587 | 4 | 127.831 | 5.0444 | 4 | 76.6029 | 3.0215 |
| 2000 | 1563 | 12480 | 8915 | 20 | 30.2166 | 871.527 | 17.3554 | 14.8001 | 796.202 | 4 | 127.901 | 4.921 | 5 | 76.5212 | 2.9428 |
| 2050 | 1613 | 12480.2 | 8915.49 | 20.5 | 31.6321 | 871.01 | 16.7077 | 14.2741 | 792.811 | 5 | 127.885 | 4.8003 | 5 | 76.2183 | 2.8597 |
| 2100 | 1662.97 | 12480.9 | 8916.98 | 21 | 33.1612 | 869.457 | 16.0531 | 13.7426 | 788.215 | 6 | 128.3 | 4.7012 | 6 | 76.4943 | 2.8017 |
| 2150 | 1712.89 | 12482.1 | 8919.45 | 21.5 | 34.6889 | 866.87 | 15.4278 | 13.232 | 782.586 | 6 | 128.88 | 4.6126 | 6 | 78.2769 | 2.8003 |
| 2200 | 1762.75 | 12483.7 | 8922.9 | 22 | 36.2144 | 863.251 | 14.8288 | 12.7406 | 775.929 | 7 | 129.966 | 4.5458 | 7 | 81.3199 | 2.8431 |
| 2250 | 1812.5 | 12485.8 | 8927.34 | 22.5 | 37.737 | 858.604 | 14.2538 | 12.2665 | 768.248 | 7 | 131.265 | 4.4892 | 7 | 87.3668 | 2.9867 |
| 2300 | 1862.14 | 12488.3 | 8932.76 | 23 | 39.256 | 852.932 | 13.7004 | 11.8084 | 759.548 | 8 | 133.399 | 4.4631 | 8 | 95.1144 | 3.1809 |
| 2350 | 1911.64 | 12491.3 | 8939.17 | 23.5 | 40.7706 | 846.242 | 13.1669 | 11.3648 | 749.836 | 8 | 136.297 | 4.4631 | 8 | 105.454 | 3.4517 |
| 2400 | 1960.97 | 12494.7 | 8946.54 | 24 | 42.2802 | 838.538 | 12.6514 | 10.9346 | 739.118 | 9 | 140.627 | 4.5091 | 9 | 117.873 | 3.7779 |
| 2450 | 2010.11 | 12498.6 | 8954.9 | 24.5 | 43.7839 | 829.828 | 12.1526 | 10.5168 | 727.402 | 9 | 146.619 | 4.6054 | 9 | 132.754 | 4.168 |
| 2500 | 2059.04 | 12503 | 8964.22 | 25 | 45.2811 | 820.121 | 11.6692 | 10.1105 | 714.699 | 10 | 154.614 | 4.7595 | 10 | 149.87 | 4.6114 |
| 2550 | 2107.74 | 12507.8 | 8974.5 | 25.5 | 46.9108 | 809.426 | 11.1783 | 9.6986 | 700.81 | 10 | 164.851 | 4.9753 | 10 | 169.185 | 5.1038 |
| 2600 | 2156.17 | 12513.1 | 8985.75 | 26 | 48.6059 | 797.753 | 10.6929 | 9.2909 | 685.844 | 11 | 177.494 | 5.2541 | 11 | 191.014 | 5.6516 |
| 2648.62 | 2203 | 12518.6 | 8997.6 | 26.4862 | 50.245 | 785.476 | 10.2367 | 8.9063 | 670.379 | 11 | 192.18 | 5.5846 | 11 | 214.23 | 6.2223 |
| 2700 | 2252.17 | 12524.9 | 9011.1 | 27 | 51.9658 | 771.526 | 9.7704 | 8.5117 | 653.078 | 12 | 210.338 | 5.9962 | 12 | 241.301 | 6.8754 |
| 2710.32 | 2262 | 12526.2 | 9013.93 | 27.1032 | 52.31 | 768.605 | 9.6786 | 8.4339 | 649.486 | 12 | 214.329 | 6.0867 | 12 | 247.018 | 7.0115 |
| 2750 | 2299.68 | 12531.5 | 9025.19 | 27.5 | 53.629 | 757.001 | 9.3308 | 8.1386 | 635.308 | 12 | 230.505 | 6.4519 | 12 | 269.408 | 7.5369 |
| 2800 | 2346.85 | 12538.5 | 9040.22 | 28 | 55.2798 | 741.558 | 8.9044 | 7.7756 | 616.638 | 13 | 253.325 | 6.9644 | 13 | 300.226 | 8.2493 |
| 2850 | 2393.65 | 12546 | 9056.18 | 28.5 | 56.9176 | 725.216 | 8.4902 | 7.422 | 597.089 | 13 | 278.411 | 7.5202 | 13 | 332.514 | 8.9765 |
| 2900 | 2440.05 | 12553.9 | 9073.05 | 29 | 58.5416 | 707.996 | 8.0875 | 7.0772 | 576.684 | 14 | 306.087 | 8.1256 | 14 | 367.623 | 9.7534 |
| 2950 | 2486.03 | 12562.2 | 9090.84 | 29.5 | 60.151 | 689.924 | 7.6957 | 6.7409 | 555.448 | 14 | 335.714 | 8.7617 | 14 | 403.944 | 10.5359 |
| 3000 | 2531.57 | 12570.9 | 9109.54 | 30 | 61.7449 | 671.029 | 7.3141 | 6.4127 | 533.411 | 15 | 367.362 | 9.4285 | 15 | 443.046 | 11.3634 |
| 3050 | 2576.65 | 12580.1 | 9129.13 | 30.5 | 63.3255 | 651.341 | 6.942 | 6.0919 | 510.602 | 15 | 400.493 | 10.1114 | 16 | 483.103 | 12.1883 |
| 3100 | 2621.25 | 12589.6 | 9149.61 | 31 | 65.0738 | 630.898 | 6.5668 | 5.7689 | 486.787 | 16 | 434.968 | 10.8061 | 16 | 525.046 | 13.0336 |
| 3142.51 | 2658.77 | 12598.1 | 9167.7 | 31.4251 | 66.5446 | 612.956 | 6.2566 | 5.5013 | 466.001 | 16 | 465.16 | 11.4013 | 16 | 561.282 | 13.7458 |
| 3150 | 2665.35 | 12599.6 | 9170.95 | 31.5 | 66.8026 | 609.751 | 6.2028 | 5.4548 | 462.297 | 16 | 470.55 | 11.5063 | 17 | 567.739 | 13.871 |
| 3200 | 2709.27 | 12609.7 | 9192.61 | 32 | 68.524 | 588.481 | 5.8541 | 5.1533 | 437.694 | 17 | 506.565 | 12.1955 | 17 | 611.029 | 14.6969 |
| 3250 | 2753.18 | 12619.8 | 9214.27 | 32.5 | 70.2455 | 567.42 | 5.5226 | 4.866 | 413.301 | 17 | 542.72 | 12.8671 | 18 | 654.35 | 15.4983 |
| 3300 | 2797.1 | 12630 | 9235.92 | 33 | 71.9669 | 546.593 | 5.2073 | 4.5924 | 389.142 | 18 | 578.959 | 13.5206 | 18 | 697.671 | 16.2755 |
| 3350 | 2841.01 | 12640.1 | 9257.58 | 33.5 | 73.6884 | 526.028 | 4.9075 | 4.3318 | 365.245 | 18 | 615.291 | 14.1568 | 19 | 741.037 | 17.0307 |
| 3375.04 | 2863 | 12645.1 | 9268.43 | 33.7504 | 74.5504 | 515.838 | 4.763 | 4.206 | 353.387 | 19 | 633.57 | 14.4703 | 19 | 762.822 | 17.402 |
| 3400 | 2884.92 | 12650.2 | 9279.24 | 34 | 75.4098 | 505.757 | 4.6226 | 4.0837 | 341.642 | 19 | 651.848 | 14.7795 | 19 | 784.546 | 17.7669 |

… (40 more rows and more columns in the original file)

**Sheet: Casing**

| Casing and tubing design |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Load cases from STD-UGS-204 clause 5.6. Ratings from its Appendix B. Minimum factors: burst 1.15, collapse 1.10, tension 1.60. |   |   |   |   |   |   |   |
|   | 20 in. surface | 13-3/8 in. upper | 13-3/8 in. lower | 9-5/8 in. production | 5-1/2 in. tubing | 9-5/8 in. 47# P-110 (rejected) | 9-5/8 in. 43.5# N-80Q (rejected) |
| Weight, lb/ft | 94 | 54.5 | 68 | 47 | 17 | 47 | 43.5 |
| Grade | K-55 | K-55 | K-55 | L-80 Type 1 | L-80 Type 1 | P-110 | N-80Q |
| Connection | BTC | BTC | BTC | Premium | Premium | Premium | Premium |
| ID, in. | 19.124 | 12.615 | 12.415 | 8.681 | 4.892 | 8.681 | 8.755 |
| API drift, in. | 18.936 | 12.459 | 12.259 | 8.525 | 4.767 | 8.525 | 8.599 |
| Next bit, in. | 17.5 | 12.25 | 12.25 | 8.5 |   | 8.5 | 8.5 |
| Burst rating, psi | 2110 | 2730 | 3450 | 6870 | 7740 | 9440 | 6330 |
| Collapse rating, psi | 520 | 1130 | 1950 | 4750 | 6290 | 5300 | 3810 |
| Body yield, 1,000 lb | 1480 | 853 | 1069 | 1086 | 397 | 1493 | 1005 |
| Top, ft MD | 0 | 0 | 1500 | 0 | 0 | 0 | 0 |
| Bottom, ft MD | 1950 | 1500 | 3375.04 | 5179.67 | 5089.67 | 5179.67 | 5179.67 |
| Length below ground, ft | 1925 | 1475 | 1875.04 | 5154.67 | 5064.67 | 5154.67 | 5154.67 |
| Burst, psi |   |   |   |   |   |   |   |
| Kick pore pressure at next TD, psi | 1868.53 | 2286.18 | 2286.18 |   |   |   |   |
| Gas to surface (0.10 psi/ft), psi | 1538.53 | 1797.68 | 1797.68 |   |   |   |   |
| Limit: fracture at shoe less gas, psi | 1214.46 | 2089.56 | 2089.56 |   |   |   |   |
| Burst load at surface (8.6 ppg backup), psi | 1214.46 | 1797.68 | 1797.68 | 2078.79 | 2078.79 | 2078.79 | 2078.79 |
| Burst factor | 1.7374 | 1.5186 | 1.9191 | 3.3048 | 3.7233 | 4.5411 | 3.045 |
| Burst check | OK | OK | OK | OK | OK | OK | OK |
| Maximum storage pressure at surface (gas column), psig |   |   |   | 2078.79 |   |   |   |
| Collapse, psi |   |   |   |   |   |   |   |
| Outside pressure at critical depth, psi | 1135.16 | 897 | 1973.4 | 2616.41 | 4263.37 | 2616.41 | 2616.41 |
| Inside pressure, psi | 932.88 | 96.408 | 1060.49 | 0 | 0 | 0 | 0 |
| Collapse load, psi | 202.28 | 800.592 | 912.912 | 2616.41 | 4263.37 | 2616.41 | 2616.41 |
| Collapse factor | 2.5707 | 1.4115 | 2.136 | 1.8155 | 1.4754 | 2.0257 | 1.4562 |
| Collapse check | OK | OK | OK | OK | OK | OK | OK |
| Case | Cement outside, mud inside | At 1,500 ft, level at 40% TVD | At shoe, level at 40% TVD | Empty inside, mud outside | Gas + packer fluid outside | Empty inside, mud outside | Empty inside, mud outside |
| Tension (buoyancy ignored) |   |   |   |   |   |   |   |
| String weight, 1,000 lb | 183.3 | 209.252 | 127.502 | 243.445 | 86.5244 | 243.445 | 225.316 |
| Tension factor, pipe body | 8.0742 | 4.0764 | 8.3841 | 4.461 | 4.5883 | 6.1328 | 4.4604 |
| Tension check | OK | OK | OK | OK | OK | OK | OK |
| Other gates |   |   |   |   |   |   |   |
| Next bit passes API drift | OK | OK | OK | OK | n/a | OK | OK |
| Gas-tight connection where needed (5.4) | OK BTC allowed | OK BTC allowed | OK BTC allowed | OK | OK | OK | OK |
| Sour service at 68 to 141 F (5.5) | OK K-55 | OK K-55 | OK K-55 | OK L-80 T1 | OK L-80 T1 | FAIL: P-110 needs 175 F+ | FAIL: N-80Q needs 150 F+ |
| Other yard pipe looked at |   |   |   |   |   |   |   |
| 13-3/8 in. 72# L-80, 3,362 ft: API drift 12.191 in. is smaller than the 12-1/4 in. bit. Standard drift, so not usable here. |   |   |   |   |   |   |   |
| 9-5/8 in. 40# L-80, 5,706 ft: buttress thread, not gas-tight. Not allowed for production casing (5.4). |   |   |   |   |   |   |   |
| 5-1/2 in. 17# P-110, 5,430 ft: same sour-service problem as the P-110 casing. |   |   |   |   |   |   |   |
| 7 in. 26# / 29# and 4-1/2 in. tubing: fails on rate and velocity (sheet Tubing). 5-1/2 in. tubing inside 7 in. is not an approved combination. |   |   |   |   |   |   |   |
| Sour-service test (NACE MR0175 / ISO 15156) |   |   |   |   |   |   |   |
| H2S partial pressure threshold, psia | 0.05 |   |   |   |   |   |   |
| March 2026 Pad C: 60 ppm at 1,073 psia, psia | 0.0644 |   |   |   |   |   |   |
| Forecast March 2028, psia | 0.0764 |   |   |   |   |   |   |
| Forecast November 2027, psia | 0.061 |   |   |   |   |   |   |
| Result | Sour: treat as sour service |   |   |   |   |   |   |
| H2S is rising every year, so the 30-year case is well into sour service at temperatures below 150 F. |   |   |   |   |   |   |   |

**Sheet: Cement**

| Cement design: densities and volumes |   |   |   |   |
|---|---|---|---|---|
| Clause 6.2: equivalent density including 0.3 ppg friction stays at least 0.2 ppg below fracture at every open interval. |   |   |   |   |
|   | 20 in. | 13-3/8 in. | 9-5/8 in. | Note |
| Hole size, in. | 26 | 17.5 | 12.25 |   |
| Casing OD, in. | 20 | 13.375 | 9.625 |   |
| Shoe MD, ft | 1950 | 3375.04 | 5179.67 |   |
| Shoe TVD, ft | 1950 | 3300 | 4885 |   |
| Lead density, ppg | 11 | 12.5 | 10.5 | 20 in. and 9-5/8 in. leads are glass-bubble lightweight; one blend family, one lab program |
| Tail density, ppg | 14.8 | 15.2 | 15.2 | Production tail must be 15.0 or more (6.3) |
| Tail top, ft TVD | 1850 | 2500 | 4489.77 | 20 in.: base of Wilcox. 13-3/8 in.: 140 ft above Nacatoch. 9-5/8 in.: 450 ft MD above shoe |
| Tail top, ft MD | 1850 | 2504.05 | 4729.67 |   |
| Mud in hole, ppg | 9.2 | 11.5 | 10.3 |   |
| Excess on gauge | 0.6 | 0.4 | 0.25 | Clause 6.6; replace with caliper |
| Equivalent density at each weak point, friction included, ppg |   |   |   |   |
| Weak point | Depth TVD, ft | Equivalent, ppg | Limit (fracture - 0.2) | Check |
| 20 in.: base of Wilcox | 1850 | 11.3 | 11.3 | OK |
| 20 in.: shoe, Midway | 1950 | 11.4949 | 13.4 | OK |
| 13-3/8 in.: 20 in. shoe, Midway | 1950 | 12.8 | 13.4 | OK |
| 13-3/8 in.: base of Nacatoch | 2699 | 12.9991 | 13.2 | OK |
| 13-3/8 in.: shoe, Taylor | 3300 | 13.4545 | 13.9 | OK |
| 9-5/8 in.: top of Austin chalk | 3980 | 10.8 | 11 | OK |
| 9-5/8 in.: base of Austin chalk | 4420 | 10.8 | 11 | OK |
| 9-5/8 in.: shoe, Eagle Ford | 4885 | 11.1803 | 12.6 | OK |
| Highest lead density the Austin chalk allows on 9-5/8 in., ppg |   | 10.7 |   |   |
| CF-27 surface job, static equivalent at 1,846 ft, ppg | 13.1446 |   |   | Full returns to surface: shows the Wilcox stands more than the regional 11.5 ppg |
| 13-3/8 in. lead at least mud; 9-5/8 in. lead at least mud (6.3) | OK |   |   |   |
| Volumes, bbl |   |   |   |   |
|   | 20 in. | 13-3/8 in. | 9-5/8 in. | Note |
| Previous casing shoe MD, ft | 100 | 1950 | 3375.04 |   |
| Previous casing ID, in. | 29 | 19.124 | 12.415 | 30 in. conductor ID taken as 29.0 in. |
| Open-hole annulus, bbl/ft | 0.2681 | 0.1237 | 0.0558 |   |
| Cased annulus, bbl/ft | 0.4284 | 0.1815 | 0.0597 |   |
| Lead, bbl | 782.859 | 445.357 | 294.571 |   |
| Tail, bbl (with 80 ft shoe track) | 71.3213 | 162.842 | 37.2339 |   |
| Total slurry, bbl | 854.18 | 608.199 | 331.805 |   |
| Displacement, bbl | 34.6358 | 500.661 | 373.334 | 20 in. is displaced through a 5 in. drill pipe inner string |
| Excess returned at surface if hole is gauge, bbl | 297.61 | 70.5234 | 25.1665 |   |

**Sheet: WellControl**

| Well control: surface pressure and kick tolerance |   |   |   |   |
|---|---|---|---|---|
| MASP (8.2) = highest pore pressure less 0.10 psi/ft to surface. Kick tolerance (8.3) = 25 bbl swabbed gas from section TD, circulated to the shoe as one bubble. |   |   |   |   |
|   | 17-1/2 in. | 12-1/4 in. | 8-1/2 in. | Note |
| Section TD, ft TVD | 3300 | 4885 | 4973 |   |
| Shoe, ft TVD | 1950 | 3300 | 4885 |   |
| Mud, ppg | 11.5 | 10.3 | 8.6 |   |
| Fracture at shoe, ppg | 13.6 | 14.1 | 12.8 | Offset FIT/LOT; to be confirmed by our own test |
| Pore pressure that governs, psi | 1494.82 | 2286.18 | 2335.3 | 17-1/2 in.: Nacatoch. 8-1/2 in.: maximum storage pressure, the life-of-well case |
| At depth, ft TVD | 2640 | 4885 | 4905 |   |
| MASP, psi | 1230.82 | 1797.68 | 1844.8 |   |
| Stack working pressure, psi | 2000 | 5000 | 5000 |   |
| MASP check | OK | OK | OK |   |
| Stack | 21-1/4 in. 2M, rental | Rig 13-5/8 in. 5M | Rig 13-5/8 in. 5M |   |
| Annulus capacity at shoe, bbl/ft | 0.2732 | 0.1215 | 0.0459 |   |
| Influx, bbl | 25 | 25 | 25 |   |
| Bottomhole pressure, psi | 1973.4 | 2616.41 | 2223.93 | Swabbed kick: pore pressure cannot exceed mud, so mud pressure is used (worst case) |
| Pressure at shoe with bubble at shoe, psi | 1238.7 | 1891.47 | 2215.13 | 8-1/2 in.: 25 bbl is longer than the 88 ft section, so gas fills the open hole |
| Equivalent at shoe, ppg | 12.2159 | 11.0226 | 8.7203 |   |
| Margin to fracture, ppg | 1.3841 | 3.0774 | 4.0797 |   |
| Kick tolerance check | OK | OK | OK |   |
| Shoe test values |   |   |   |   |
|   | 17-1/2 in. | 12-1/4 in. | 8-1/2 in. | Note |
| Lowest acceptable test, ppg | 13 | 11.1 | 9.4 | Highest of: kick tolerance, mud + 0.6, cement job at that shoe + 0.2, maximum storage pressure + 0.2 |
| Test to, ppg | 13.6 | 13 | 12.5 | Stop at this value or at first leak-off |
| Surface pressure for test with section mud, psi | 212.94 | 463.32 | 990.678 |   |
| Maximum annulus pressure at first shut-in, psi (at test value) | 212.94 | 463.32 | 990.678 |   |
| Mud volume and barite |   |   |   |   |
| 26 in. hole volume to 1,960 ft, bbl | 1287.12 |   |   | Rig active system is 820 bbl: rent extra tanks |
| 17-1/2 in. hole full plus 700 bbl in tanks, bbl | 1816.75 |   |   |   |
| Barite to take it from 9.2 to 11.5 ppg, 100 lb sacks | 2613.81 |   |   |   |
| Barite in reserve to raise 1.0 ppg, sacks | 1186.95 |   |   | Two 1,000 cu ft tanks hold about 2,700 sacks |

… (6 more sheets in the original file: Schedule, Procurement, H2S, Dehydration, Heater, Standard)

## CF-31\_Drilling\_and\_Treating\_Program.docx

[Open the file](output/CF-31_Drilling_and_Treating_Program.docx) · Word document, 623 KB

Cedar Fork storage field, Henderson County, Texas. Sabine Crest Rig 14, April 2027. For approval.

##### Summary for Astrid Gardner

CF-31 can make its 28 MMscf/d on 31 March 2028, and Rig 14 can drill it inside its 60 days. But it cannot be a copy of CF-27, and Cedar Fork Station cannot treat its gas without new equipment. Approval is asked for the well, one deviation from our storage well standard, and three pieces of station equipment.

**What differs from the basis memo, and why**

- **One more string of casing.** A shallow salt-water sand, the Nacatoch, has been filling with gas since about 2013. Drilling fluid heavy enough to hold that gas back now breaks the chalk below it, so steel pipe has to separate the two. CF-27 was drilled before the pressure built up. CF-29 and CF-30 were not, and both fought gas and lost fluid.

- **A different spot in the target box.** A straight line to the center of the box passes about 60 ft from the mapped position of CF-09, a 1966 well plugged in 1984. Its bottom could be 149 ft from where the map shows it. We aim for the northwest part of the box instead, which drains equally well.

- **Three additions at the station.** Gas dryers lose capacity as pressure falls. With today’s two, only about 2 of CF-31’s 28 MMscf/d could be dried on 31 March. We need a third dryer, hydrogen sulfide removal beds on Pad C, and a gas heater for CF-31.

**What we need from you**

| **Decision**                                             | **When**             | **Why then**                                                                                                                                                                 |
|----------------------------------------------------------|----------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Approve the well; release the 9-5/8 in. casing order** | Order by 9 Oct 2026  | 26-week delivery. After 25 Oct 2026 the pipe misses the rig.                                                                                                                 |
| **Release the third dryer order**                        | Order by 30 Oct 2026 | 44 weeks to build and install. After 28 Dec 2026 it misses 1 November 2027.                                                                                                  |
| **Sign the deviation to clause 5.2(a) (section 12)**     | With this approval   | For about three days, lighter fluid than the rule allows against 20 ft of shale. Heavier fluid risks breaking the storage sand. All three Pad C wells were drilled this way. |

**Two things that are bigger than this well**

- **Gas appears to be leaving the storage zone.** Pressure surveys show about 0.7 Bcf less gas than the books. Over the same years the Nacatoch has gained pressure, and three Pad C wells now show pressure in the outer annulus. The path is not proven. CF-09’s old plugs also leave about 430 ft of fresh-water sand open to the gas below. CF-31 neither causes nor cures this. Regulatory Affairs should have it this week, ahead of your approval, because reporting time limits may already be running.

- **The other 150 MMscf/d needs checking.** The same shortfall puts 31 March pressure about 74 psi below what the books imply. If the 150 was worked from the books, it could be as much as 19 MMscf/d too high. Emma should confirm it before anyone relies on 178.

**What you would be approving**

A well to 5,280 ft, with four strings of pipe cemented to surface. Rig 14 moves in on 12 April 2027 and leaves about 28 May, two weeks inside its term. The station equipment goes in by 1 November, with a short flowline laid from yard pipe. The biggest schedule risk is the dryer: without it, CF-31 adds almost nothing on the day the contract needs it.

Approved: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_ Deviation 5.2(a) approved: \_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### 1. Decisions and departures from the basis memo

| **Item**              | **Basis memo**                            | **This program**                                                                           | **Reason**                                                                                                               |
|-----------------------|-------------------------------------------|--------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------|
| **Casing**            | Three strings: 13-3/8, 9-5/8, gravel pack | Four: 20, 13-3/8, 9-5/8 in., 8-1/2 in. gravel pack                                         | Nacatoch needs at least 11.4 ppg mud. Austin chalk allows no more than 10.6. No single mud weight works (section 3).     |
| **Target**            | Box centered on 13,260 / 9,865            | E 13,015, N 10,060, inside the box                                                         | Center line gives a separation factor of 0.4 to CF-09. This gives 1.77.                                                  |
| **Kick-off**          | CF-27 used 2,100 ft                       | 2,000 ft, no deeper than 2,010 ft                                                          | At 2,050 ft or below, separation from CF-30 (40 ft away) drops under 1.5.                                                |
| **Tubing**            | 5-1/2 in.; 4-1/2 in. not sized            | 5-1/2 in. 17# L-80 Type 1                                                                  | 4-1/2 in. reaches only 331 psig at 28 MMscf/d against 550 needed, and runs at 128% of the velocity limit.                |
| **Wellhead**          | CF-27 type, already bought                | New 20 in. head and spool; tubing head, tree, safety valve and screens still used          | 13-3/8 in. casing is no longer the surface string. Casing head TY-1601 goes back to stock.                               |
| **31 March pressure** | From inventory plan, 12.0 Bcf             | 1,021 psia, not 1,095                                                                      | Surveys show 0.7 Bcf less than book. The well still makes the rate: 656 psig at 28 MMscf/d, most 34 MMscf/d at 550 psig. |
| **Station**           | None sized                                | Dryer 50 MMscf/d; H2S beds 60 MMscf/d and 500 lb/d; heater 1.5 MMBtu/h; new 6 in. flowline | Section 11.                                                                                                              |

#### 2. Settle before spud, and who needs to know

| **What**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | **Who**                                          | **By**                                               |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------|------------------------------------------------------|
| **Nacatoch gas and storage shortfall.** Give Regulatory Affairs the OB-3 record, the Pad C annulus readings and the p/z table (workbook sheets Nacatoch and Storage). Decide what is reportable under 16 TAC 3.96 and 49 CFR Parts 191 and 192. Find the source: isotope samples from OB-3, the three annuli and storage gas; noise and temperature logs on CF-27, CF-29 and CF-30. CF-27 is first, because its cement stops at 3,310 ft and the rise began within two years of its drilling. That is a lead, not a finding. | Billy Bailey, Regulatory Affairs, Astrid Gardner | Report decision this week. Samples by 31 Oct 2026    |
| **CF-09.** It has 9.5 ppg mud between plugs, and the Nacatoch passed that pressure in September 2019. It is now about 179 psi over. The plugs at 2,930 to 3,035 ft and 1,355 to 1,465 ft do not cover the Nacatoch (2,627 ft) or the usable water between the 8-5/8 in. shoe at 1,410 ft and 1,837 ft. Sample nearby Wilcox water wells, run a soil-gas survey at the well and agree re-entry and re-plugging with the RRC District Office.                                                                                  | Regulatory Affairs, Storage Wells                | Sampling by 15 Dec 2026; re-plug plan by 28 Feb 2027 |
| **Shallow gas.** If Wilcox samples show gas, the 26 in. hole is re-planned before spud. The program already has a diverter on the conductor.                                                                                                                                                                                                                                                                                                                                                                                 | Joshua, Storage Wells                            | 28 Feb 2027                                          |
| **The 150 MMscf/d from ten wells.** Confirm it was worked at about 1,021 psia. One 5-1/2 in. well loses 13% of its capacity between the two pressures. Also confirm it survives if CF-27 has to come off for repair.                                                                                                                                                                                                                                                                                                         | Emma Cooper, Roy Jacobs                          | 15 Oct 2026                                          |
| **Pad C shut in.** CF-27, CF-29 and CF-30 are out of injection from 12 April to about 28 May, at latest 11 June. May injection of 2.4 Bcf (77 MMscf/d) then rests on the seven Pad A and B wells. No Pad A or B shut-in is needed by plan. Give 48 hours’ notice on 3 May, so CF-22 can be shut in if the storage zone takes fluid.                                                                                                                                                                                          | Roy Jacobs                                       | Agree by 31 Jan 2027                                 |
| **Permits.** New-drill permit with the directional path and the new target, and any storage permit amendment. GAU 311 874 stands: same slot and purpose. It quotes 5,100 ft total depth; ours is 4,973 ft TVD, 5,280 ft MD. Ask whether RRC wants that corrected.                                                                                                                                                                                                                                                            | Regulatory Affairs                               | File by 30 Nov 2026                                  |
| **Prognosis.** Reissue the Pressure tab. Nacatoch 8.7 ppg and Austin chalk 12.6 ppg are from 2008 and unsafe to drill on. Put a geologist on site for the EF-2 pick.                                                                                                                                                                                                                                                                                                                                                         | Alejandra Medina                                 | 31 Oct 2026                                          |
| **Station figures we could not check:** compressor capacity at 178 MMscf/d (CF-31 adds about 800 hp on 31 March), slug catcher and meter at 190 MMscf/d, and the pressure behind V-210’s 220 MMscf/d hydraulic rating. If that rating is at 900 psig, V-210 passes only about 167 at 525 psig against 178 needed.                                                                                                                                                                                                            | Jeanette Martinez                                | 15 Oct 2026, before the dryer order                  |

#### 3. Pressures and mud weights

**The Nacatoch is not a normal-pressure water sand any more.** OB-3 is perforated in it, 610 ft from the CF-31 slot. Its pressure held steady at 8.5 ppg until about 2012 and has climbed ever since. It is 10.8 ppg now and will be about 10.9 when we drill it. Three other records agree: the CF-30 kick in June 2023 gives 10.1 ppg against 10.1 from OB-3, and each Pad C annulus began to show pressure when the sand passed the weight of the mud left behind its casing.

(picture)

*Figure 1. Nacatoch pressure from OB-3. Dots mark when it passed the mud weight in each old well.*

**The Austin chalk is weaker than the prognosis.** CF-29 seeped at 11.2 ppg ECD and lost 45 bbl/hr at 11.3. CF-30 lost everything at 11.35. The design uses 11.2, not 12.6. The Pecan Gap figure (12.9) comes from the same 2008 log, so we cut it to 11.6 and set casing above it.

**So the hole has to be split between them.** The standard needs 11.4 ppg or more for the Nacatoch and 10.6 or less for the chalk. The gap is 0.8 ppg. The 13-3/8 in. shoe goes at 3,300 ft TVD in Taylor marl, where CF-18 tested 14.2 ppg. Below it, 10.3 ppg holds the Eagle Ford at our angle (minimum 10.0) and stays clear of the chalk.

##### Pore and fracture pressure by interval (clause 3.1)

| **Interval**              | **TVD, ft**    | **Subsea, ft** | **Pore, ppg** | **Fracture or loss, ppg** | **Source**                                                                                   |
|---------------------------|----------------|----------------|---------------|---------------------------|----------------------------------------------------------------------------------------------|
| **Wilcox**                | 25             | +412           | 8.5           | 11.5                      | Regional 2008. CF-27 surface cement stood at 13.1 ppg with full returns                      |
| **Midway, Navarro**       | 1,850          | -1,413         | 8.7           | 13.6                      | Lowest of three Pad C shoe tests (13.6 to 13.9)                                              |
| **Nacatoch**              | 2,640 to 2,699 | -2,203         | **10.9**      | 13.4                      | Pore: OB-3 projected to 1 May 2027. Fracture: prognosis                                      |
| **Taylor marl**           | 2,960          | -2,523         | 8.8           | 14.1                      | Eaton; CF-18 leak-off 14.2 at 3,105 ft                                                       |
| **Pecan Gap chalk**       | 3,480 to 3,620 | -3,043         | 8.8           | 11.6                      | Eaton 12.9 less the error seen in the Austin                                                 |
| **Austin chalk**          | 3,980          | -3,543         | 8.8           | **11.2**                  | CF-29 and CF-30 losses                                                                       |
| **Eagle Ford**            | 4,420          | -3,983         | 9.0           | 12.8                      | CF-30 FIT 12.8; CF-27 12.9                                                                   |
| **Woodbine storage sand** | 4,905 to 4,985 | -4,468         | 4.9           | 10.1                      | 1,260 psia forecast for 13 May; fracture from CF-18 and CF-29 tests, scaled to that pressure |

##### Mud program

| **Hole**       | **Interval MD, ft** | **Static, ppg** | **ECD, ppg** | **Allowed static, ppg** | **Fluid and notes**                                                                                                  |
|----------------|---------------------|-----------------|--------------|-------------------------|----------------------------------------------------------------------------------------------------------------------|
| **26 in.**     | 100 to 1,960        | 9.2             | 9.5          | 9.2 to 10.9             | Spud mud, high viscosity. Hole holds 1,290 bbl and the rig has 820 active: rent two extra tanks                      |
| **17-1/2 in.** | 1,960 to 3,380      | 11.5            | 11.8         | 11.4 to 12.8            | Water-based, gypsum or KCl inhibited. At 11.5 **before** drilling below 2,450 ft. Keep 1,200 sacks of barite on site |
| **12-1/4 in.** | 3,380 to 5,180      | 10.3            | 10.6         | 10.0 to 10.6            | Inhibited. PWD alarm 11.0 ppg ECD, stop at 11.1                                                                      |
| **8-1/2 in.**  | 5,180 to 5,280      | 8.6             | 8.9          | storage sand 5.4 to 9.4 | KCl/polymer with sized carbonate. See deviation, section 12                                                          |

**Reset the 17-1/2 in. mud weight from OB-3.** Read OB-3 on 1 April and again the morning we drill out the 20 in. shoe. Pressure at the perforations = wellhead psig + 0.448 x (2,612 - fluid level in ft). Today that is 1,477 psig. If it is above 1,510 psig, raise the mud 0.1 ppg for every 14 psi over.

(picture)

*Figure 2. Mud window. Dotted lines are the prognosis values we do not use.*

#### 4. Casing and tubing

| **String**       | **Hole**   | **Pipe**                                         | **Connection**      | **MD, ft**     | **TVD, ft** | **Subsea, ft** | **Cement top** |
|------------------|------------|--------------------------------------------------|---------------------|----------------|-------------|----------------|----------------|
| **Conductor**    | Pre-set    | 30 in. 118# X-42                                 | Welded              | 100            | 100         | +337           | Surface        |
| **Surface**      | 26 in.     | 20 in. 94# K-55                                  | BTC                 | 1,950          | 1,950       | -1,513         | Surface        |
| **Intermediate** | 17-1/2 in. | 13-3/8 in. 54.5# K-55 to 1,500 ft, then 68# K-55 | BTC                 | 3,375          | 3,300       | -2,863         | Surface        |
| **Production**   | 12-1/4 in. | 9-5/8 in. 47# L-80 Type 1                        | Premium, metal seal | 5,180          | 4,885       | -4,448         | Surface        |
| **Open hole**    | 8-1/2 in.  | 5-1/2 in. 316L screens, gravel pack              |                     | 5,280          | 4,973       | -4,536         |                |
| **Tubing**       |            | 5-1/2 in. 17# L-80 Type 1                        | Premium, metal seal | 5,090 (packer) | 4,806       | -4,369         |                |

- **20 in. at 1,950 ft:** 100 ft below the base of usable water (1,825 ft below ground, 1,850 ft below KB), in Midway shale, 690 ft above the Nacatoch.

- **13-3/8 in. at 3,300 ft TVD:** shuts off the Nacatoch before any chalk is opened.

- **9-5/8 in. at 4,885 ft TVD:** 20 ft above the prognosed storage sand. **Set it on the EF-2 marker, not on depth:** EF-2 plus 25 ft TVD. CF-29 missed the marker, drilled into the sand early and lost all returns.

- **Total depth:** 68 ft TVD below the actual top of the storage sand (4,973 ft if it comes in on prognosis). That leaves 12 ft above its base.

##### Design factors

| **String**                    | **Burst (1.15)** | **Collapse (1.10)** | **Tension (1.60)** | **Governing load**                                                         |
|-------------------------------|------------------|---------------------|--------------------|----------------------------------------------------------------------------|
| **20 in. 94# K-55**           | 1.74             | 2.57                | 8.1                | Burst: gas kick, limited by the shoe. Collapse: cement outside, mud inside |
| **13-3/8 in. 54.5# K-55**     | 1.52             | 1.41                | 4.1                | Burst: 1,798 psi. Collapse: mud level fallen to 1,320 ft                   |
| **13-3/8 in. 68# K-55**       | 1.92             | 2.14                | 8.4                | As above, at the shoe                                                      |
| **9-5/8 in. 47# L-80 Type 1** | 3.30             | 1.82                | 4.5                | Burst: tubing leak at 2,079 psig. Collapse: casing empty                   |
| **5-1/2 in. 17# L-80 Type 1** | 3.72             | 1.48                | 4.6                | Collapse: gas plus packer fluid in annulus, tubing empty                   |

##### Pipe in the yard we must not use

- **P-110 (TY-1204 casing, TY-1402 tubing).** Pad C gas was at 0.064 psia H2S partial pressure in March 2026, over the 0.05 limit in NACE MR0175, and it rises every year. P-110 needs 175 F or hotter. CF-31 is 68 to 141 F. It is the same size as the right pipe, so **tag it and keep it off the location**. N-80Q (TY-1202) needs 150 F and fails too.

- **13-3/8 in. 72# L-80 (TY-1103).** Standard drift is 12.191 in. A 12-1/4 in. bit does not pass.

- **9-5/8 in. 40# (TY-1201).** Buttress thread, not gas-tight.

- **The 16 red-tagged joints in TY-1203** (638 ft). That leaves 3,274 ft good against 5,335 ft needed.

##### Why 5-1/2 in. tubing

| **At 28 MMscf/d, 31 March 2028**             | **5-1/2 in. 17#** | **4-1/2 in. 12.6#** | **Need**     |
|----------------------------------------------|-------------------|---------------------|--------------|
| **Flowing wellhead pressure**                | 656 psig          | 331 psig            | 550 psig     |
| **Gas velocity against API RP 14E, C = 100** | 84%               | 128%                | 100% or less |
| **Highest rate within the velocity limit**   | 33.4 MMscf/d      | 21.9 MMscf/d        | 28 MMscf/d   |

That settles the slimmer well. With an extra string it would be 13-3/8, 9-5/8 and 7 in., use the rig’s own stack and save money, but 7 in. casing only takes 4-1/2 in. tubing.

(picture)

*Figure 3. CF-31 as designed.*

#### 5. Directional plan

| **Point**                 | **MD, ft** | **Incl., deg** | **Azi. grid** | **Azi. mag.** | **TVD, ft** | **Subsea, ft** | **E, ft** | **N, ft** | **Out, ft** |
|---------------------------|------------|----------------|---------------|---------------|-------------|----------------|-----------|-----------|-------------|
| **20 in. shoe**           | 1,950      | 0.0            | \-            | \-            | 1,950       | -1,513         | 12,480    | 8,915     | 0           |
| **Kick-off**              | 2,000      | 0.0            | \-            | \-            | 2,000       | -1,563         | 12,480    | 8,915     | 0           |
| **Nacatoch top**          | 2,649      | 16.2           | 25.0          | 24.1          | 2,640       | -2,203         | 12,519    | 8,998     | 91          |
| **Nacatoch base**         | 2,710      | 17.8           | 25.0          | 24.1          | 2,699       | -2,262         | 12,526    | 9,014     | 109         |
| **End of build**          | 3,143      | 28.6           | 25.0          | 24.1          | 3,096       | -2,659         | 12,598    | 9,168     | 279         |
| **13-3/8 in. shoe**       | 3,375      | 28.6           | 25.0          | 24.1          | 3,300       | -2,863         | 12,645    | 9,268     | 390         |
| **Pecan Gap top**         | 3,580      | 28.6           | 25.0          | 24.1          | 3,480       | -3,043         | 12,687    | 9,357     | 488         |
| **Austin chalk top**      | 4,149      | 28.6           | 25.0          | 24.1          | 3,980       | -3,543         | 12,802    | 9,604     | 760         |
| **Eagle Ford top**        | 4,650      | 28.6           | 25.0          | 24.1          | 4,420       | -3,983         | 12,903    | 9,821     | 1,000       |
| **EF-2 marker**           | 5,151      | 28.6           | 25.0          | 24.1          | 4,860       | -4,423         | 13,005    | 10,038    | 1,239       |
| **9-5/8 in. shoe**        | 5,180      | 28.6           | 25.0          | 24.1          | 4,885       | -4,448         | 13,010    | 10,050    | 1,253       |
| **Woodbine top / target** | 5,202      | 28.6           | 25.0          | 24.1          | 4,905       | -4,468         | 13,015    | 10,060    | 1,264       |
| **Total depth**           | 5,280      | 28.6           | 25.0          | 24.1          | 4,973       | -4,536         | 13,031    | 10,094    | 1,301       |

Build at 2.5 deg/100 ft from 2,000 ft, then hold 28.6 deg on 25.0 deg grid (24.1 deg magnetic). The target is 55 ft inside the west and north sides of the box, and position uncertainty there is 52 ft. Full listing: Appendix B and the workbook.

##### Keeping clear of other wells

| **Well**                 | **Lowest separation factor (need 1.5)**         | **At MD, ft** | **Distance, ft** |
|--------------------------|-------------------------------------------------|---------------|------------------|
| **CF-09 (plugged 1984)** | 1.77 (1.58 with a quarter-degree reading error) | 4,400         | 278              |
| **CF-30**                | 1.52 (about 3.3 once gyro-surveyed)             | 2,100         | 42               |
| **CF-29**                | 2.8                                             | 2,150         | 78               |
| **CF-27**                | 4.5                                             | 2,300         | 133              |
| **OB-3**                 | 12.5                                            | 3,000         | 476              |
| **All others**           | Over 10                                         |               |                  |

- **CF-09 has no directional survey.** Its 1966 inclination report adds up to 148.8 ft of drift at 4,962 ft with no direction. We treat the whole amount as uncertainty, growing with depth.

- **Drift limit toward CF-09 (right of plan):** 40 ft, all the way to total depth. The least room on the plan is 42 ft. Turn left at 20 ft. Stop drilling at 40 ft and call Storage Wells.

- **CF-30 is 40 ft west and its casing upsets magnetic tools.** Gyro every 250 ft in the vertical hole, gyro multishot in the 20 in. casing, gyro while drilling to 2,700 ft. If the 26 in. hole drifts more than 3 ft toward CF-30, recompute the separation factor before going on.

- **After that,** MWD every 95 ft, and a gyro in the 9-5/8 in. casing before the storage zone is opened. Maximum dogleg 3.0 deg/100 ft.

(picture)

*Figure 4. Plan view. The dark circle is CF-09’s possible position where we pass it; the light one is at its total depth.*

#### 6. Cement

|                                    | **20 in.**                             | **13-3/8 in.**                           | **9-5/8 in.**                          |
|------------------------------------|----------------------------------------|------------------------------------------|----------------------------------------|
| **Lead**                           | 11.0 ppg lightweight to surface        | 12.5 ppg to surface                      | 10.5 ppg lightweight to surface        |
| **Lead volume**                    | 783 bbl                                | 445 bbl                                  | 295 bbl                                |
| **Tail**                           | 14.8 ppg, 1,850 to 1,950 ft            | 15.2 ppg gas-tight, 2,504 ft MD to shoe  | 15.2 ppg, 4,730 ft MD to shoe (450 ft) |
| **Tail volume (80 ft shoe track)** | 71 bbl                                 | 163 bbl                                  | 37 bbl                                 |
| **Displacement**                   | 35 bbl, 5 in. inner string             | 501 bbl                                  | 373 bbl                                |
| **Excess on gauge hole**           | 60%                                    | 40%                                      | 25% (caliper when run)                 |
| **Tightest point**                 | 11.3 ppg at base of Wilcox; limit 11.3 | 13.0 ppg at base of Nacatoch; limit 13.2 | 10.8 ppg in Austin chalk; limit 11.0   |
| **Wait before drill-out**          | 500 psi strength, 12 h minimum         | 500 psi, 12 h minimum                    | 500 psi, then ultrasonic log           |

- **Production string.** No Pad C well has cement to surface on its 9-5/8 in. string: all three jobs lost returns, with leads of 11.6 to 12.4 ppg against the open chalk. With the Nacatoch cased off we can run 10.3 ppg mud and a 10.5 ppg lead. Stay at or below 10.7. One stage, no stage tool, as clause 6.4 requires.

- **Lightweight blend** is glass bubbles, not foam. Lab tests at field temperatures come first: density under pressure, gas tightness, strength. The lower 390 ft of the 20 in. string is the RRC zone of critical cement, and most of it is lead, so the 11.0 ppg blend has to meet the RRC strength rule (Regulatory Affairs to confirm the figure).

- **13-3/8 in. tail covers the Nacatoch** from 140 ft above it. Use a gas-tight slurry with a short gel transition. Keep 100 psi or more on the annulus while it sets, if the shoe test allows.

- **Pump 9-5/8 in. slowly.** Condition mud, 10.4 ppg spacer, 4 to 5 bbl/min once lead is in the chalk, rotate or reciprocate. Watch PWD-calibrated ECD.

- **If cement does not reach surface:** on 20 or 13-3/8 in., stop, tell Regulatory Affairs and top up before drilling ahead (6.1). On 9-5/8 in., log first and do not open the storage zone until Storage Wells has agreed the repair.

#### 7. Well control

|                                        | **26 in.**                                | **17-1/2 in.**                                             | **12-1/4 in.**                 | **8-1/2 in.**                |
|----------------------------------------|-------------------------------------------|------------------------------------------------------------|--------------------------------|------------------------------|
| **Equipment**                          | 29-1/2 in. diverter on conductor (rental) | 21-1/4 in. 2M: annular, blind and 5 in. pipe rams (rental) | Rig 13-5/8 in. 5M              | Rig 13-5/8 in. 5M, sour trim |
| **Max. anticipated surface pressure**  | \-                                        | 1,231 psi                                                  | 1,798 psi                      | 1,845 psi at full storage    |
| **Stack test, low / high**             | Function test                             | 250 / 2,000 psi; annular 1,400                             | 250 / 5,000 psi; annular 3,500 | As 12-1/4 in.                |
| **Casing test before drill-out**       | \-                                        | 20 in.: 1,250 psi                                          | 13-3/8 in.: 2,000 psi          | 9-5/8 in.: 3,000 psi         |
| **Shoe test: target / least to go on** | \-                                        | 13.6 / 13.0 ppg                                            | 13.0 / 11.1 ppg                | 12.5 / 9.4 ppg               |
| **Surface pressure for target**        | \-                                        | 210 psi with 11.5 ppg                                      | 460 psi with 10.3 ppg          | 990 psi with 8.6 ppg         |
| **25 bbl kick, pressure at shoe**      | \-                                        | 12.2 ppg against 13.6                                      | 11.0 ppg against 14.1          | 8.7 ppg against 12.8         |

- **Rig 14 cannot drill the 17-1/2 in. hole with its own stack.** That bit does not pass 13-5/8 in. bore, and the rig carries no diverter. Both are rentals at our cost, booked 8 to 10 weeks ahead.

- **Clear height is 19 ft 6 in.** Sabine Crest to confirm the 21-1/4 in. stack and head fit, with a stack-up drawing, before the cellar is dug. Cellar depth takes up any shortfall.

- **The kick risk is at the Nacatoch, on connections.** CF-30’s kick came with the pumps off. Flow check every connection from 2,550 to 2,800 ft. Trip out slowly, pump out the first five stands, keep the trip tank on.

- **Pad C wells** CF-27, CF-29 and CF-30 are shut in before move-in: safety valve closed, plug in the tubing hanger, tree valves closed and locked. Read their annuli every tour. Do not bleed them unless told to. Gas and H2S monitors in all four cellars.

- **H2S.** Storage gas carries 10 to 60 ppm and is rising. The Nacatoch gas has not been tested for H2S; OB-3 sampling will tell us before spud.

#### 8. Completion

1.  Drill out and test the shoe. Displace to filtered 8.6 ppg fluid before opening the storage sand.

2.  Drill 8-1/2 in. hole to 68 ft TVD below the top of the sand. Expect seepage of 2 to 8 bbl/hr; cure with sized carbonate at 15 lb/bbl. Keep the hole full and log every barrel.

3.  Displace open hole to solids-free pill. Run 5-1/2 in. 12-gauge screens on gravel-pack packer TY-1502, set at about 5,140 ft MD. Pack with 20/40 sand to at least 100% of calculated volume (offsets 96 to 108%).

4.  Run 5-1/2 in. 17# L-80 Type 1 tubing with the retrievable production packer at about 5,090 ft MD (90 ft above the shoe; the standard allows 100) and the safety valve at 300 ft KB, 275 ft below ground. The tree’s H2S trim is DD; get trim papers for TY-1502 as well.

5.  Inhibited 8.6 ppg packer fluid. Space out and set the packer.

6.  Test tubing to 3,000 psi and annulus to 2,300 psi, 1.1 times the most a tubing leak could put there (2,079 psig). The offsets only went to 1,500. Witnessed integrity test under 16 TAC 3.96.

7.  Tree on, tested to 5,000 psi. Baseline gamma, temperature and casing inspection logs on file before first gas.

8.  Clean up to the test separator. Sample H2S, CO2 and water at three rates. Run a four-rate test to check the CF-27 coefficients.

#### 9. Order of work on the rig

**40 days planned, 46 with contingency, against 60 firm.** Move in 12 April, release about 28 May 2027. Rig 14 must be gone by 11 June. If we have not drilled out the 9-5/8 in. shoe by **1 June**, stop there with casing cemented and tested, and finish with a workover rig.

|     | **Operation**                                                                    | **Days** | **Start** | **Instruction and hold points**                                                                                                                                                                                                         |
|-----|----------------------------------------------------------------------------------|----------|-----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1   | Move in, rig up, diverter on conductor, pre-spud meeting                         | 4        | 12 Apr    | Conductor and cellar already in. Pad C wells secured and signed for. Diverter function-tested. Pre-spud meeting covers Nacatoch and CF-09.                                                                                              |
| 2   | Drill 26 in. hole 100 to 1,960 ft                                                | 3        | 16 Apr    | 900 to 970 gpm. Control rate to 60 ft/hr, sweep every stand. Gyro every 250 ft. **Hold:** shallow gas goes to diverter, not shut in.                                                                                                    |
| 3   | Gyro, run 20 in. casing, cement through inner string                             | 1.5      | 19 Apr    | Stab-in shoe, inner string. Centralize. Cement until good slurry returns at surface.                                                                                                                                                    |
| 4   | Wait on cement, cut off, weld 21-1/4 in. head, test weld                         | 1        | 20 Apr    | **Hold:** cement at surface; weld test.                                                                                                                                                                                                 |
| 5   | Nipple up and test 21-1/4 in. 2M stack (third-party crew)                        | 2        | 21 Apr    | Connect to rig choke manifold with adapters. Test 2,000 psi. Casing test 1,250 psi.                                                                                                                                                     |
| 6   | Drill out, shoe test, drill 17-1/2 in. to 13-3/8 in. point; kick off at 2,000 ft | 4        | 23 Apr    | 10 ft new hole, shoe test. **Hold: 13.0 ppg or better.** Kick off at 2,000 ft. 850 to 900 gpm. Mud at 11.5 before 2,450 ft. Flow check on connections 2,550 to 2,800 ft.                                                                |
| 7   | Condition, flow check, caliper, pull out                                         | 1        | 27 Apr    | **Hold:** no flow with pumps off for 30 min; gas falling. Caliper sets cement volume.                                                                                                                                                   |
| 8   | Run and cement 13-3/8 in. casing                                                 | 1.5      | 28 Apr    | 68# on bottom, 54.5# above 1,500 ft. **Hold:** cement at surface.                                                                                                                                                                       |
| 9   | Wait on cement, set slips, install spool, change to 13-5/8 in. 5M stack, test    | 2.5      | 30 Apr    | Return rental stack. Test 5M stack, casing to 2,000 psi.                                                                                                                                                                                |
| 10  | Displace to 10.3 ppg, drill out, shoe test                                       | 0.5      | 2 May     | Displace in casing, then drill out. **Hold: 11.1 ppg or better.**                                                                                                                                                                       |
| 11  | Drill 12-1/4 in. hole to casing point, pick EF-2                                 | 4.5      | 3 May     | 600 to 650 gpm; 550 through the chalk (4,150 to 4,650 ft MD). PWD live. Control rate from EF-2. **Hold:** geologist calls EF-2, about 5,151 ft MD. Casing point is 25 ft TVD deeper. If EF-2 is not seen by 4,872 ft TVD, stop and log. |
| 12  | Wiper trip, caliper and open-hole logs                                           | 1.5      | 7 May     | Caliper sets cement volume.                                                                                                                                                                                                             |
| 13  | Run 9-5/8 in. casing, cement to surface                                          | 2        | 9 May     | 82 stock joints plus new pipe, all L-80 Type 1. Check every joint’s stencil. **Hold:** cement at surface.                                                                                                                               |

… (the rest is in the original file)
