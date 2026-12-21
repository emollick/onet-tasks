# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Area\_B\_Dewatering\_Treatment\_Calculations.xlsx

[Open the file](output/Area_B_Dewatering_Treatment_Calculations.xlsx) · Excel workbook, 86 KB

**Sheet: Summary**

| Treatment technology evaluation: summary of four options |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Every number on this sheet is a formula that reads the calculation sheets. |   |   |   |   |   |   |
| Item | Option A<br>carbon | Option B<br>6-tray stripper | Option C<br>stripper + carbon | Option D<br>UV/peroxide | B variant:<br>one 4-tray | B variant:<br>two 4-tray |
| Meets every design target at 300 gpm | PASS | PASS | PASS | PASS | FAIL | PASS |
| TCE leaving treatment at design, ug/L (target 2.5) | under 2.5 | 0.405 | under 2.5 | 2.5 | 4.995 | 1.08 |
| Off-gas at design, lb/day (10 allowed) | 0 | 7.5471 | 7.4823 | 0 | 7.4823 | 7.5422 |
| Load on site panel, kW (90 available) | 23.5 | 59.7 | 48.7 | 23.5 | 48.7 | 73.7 |
| Contractor generator | 0 | 0 | 0 | 1 | 0 | 0 |
| Share of pad covered | 0.3708 | 0.3425 | 0.3881 | 0.3803 | not drawn | not drawn |
| Carbon change-outs | 5 | 0 | 0 | 0 | 0 | 0 |
| Operator hours per week | 12 | 14 | 16 | 22 | 14 | 18 |
| Equipment rental, \$ | 66870 | 82440 | 85860 | 158490 | 73260 | 98100 |
| Mobilization and demobilization, \$ | 16700 | 16120 | 18320 | 21450 | 15620 | 18720 |
| Consumables, \$ | 272643 | 14583.6 | 51383.6 | 132948 | 14583.6 | 14583.6 |
| Electricity, \$ (Owner pays utility) | 8385.55 | 21302.9 | 17377.7 | 8385.55 | 17377.7 | 26298.5 |
| Operator labor, \$ | 14688 | 17136 | 19584 | 26928 | 17136 | 22032 |
| TOTAL 18-week cost, \$ | 379287 | 151582 | 192525 | 348201 | 137977 | 179734 |
| Difference from Option B, \$ | 227705 | 0 | 40942.8 | 196619 | -13605.2 | 28151.6 |
| Lowest-cost DB-2 option that meets the targets: | Option B |   |   |   |   |   |
| Recommended train: EQ-210, two TP-6 (one spare), GS-460 with BW-180, BF-4, AS-6350, two CF-1, WP-1, HM-6. |   |   |   |   |   |   |
| The two right-hand columns are variants of Option B, shown so that the choice of stripper can be checked. |   |   |   |   |   |   |

**Sheet: Notes**

| How to read this workbook, assumptions and open points |   |
|---|---|
| How to read it |   |
| 1 | Blue numbers are typed inputs copied from the source files. Black numbers are formulas. Yellow cells are results carried forward. Change an input and every sheet follows. |
| 2 | Order of work: Basis, Influent, Pretreat, Stripper / Carbon / UV, Effluent, OffGas, Power, Site, Consumables, Cost, Sensitivity. Fleet, VendorData and LabEDD hold source data. |
| 3 | Constants used often have names (Q\_pk, Q\_avg, Days, Hours and so on), listed on the Basis sheet. |
| 4 | Two variants of Option B are carried beside the four DB-2 options: one 4-tray stripper (cheaper, fails the TCE target) and two 4-tray strippers in parallel (passes, costs more). |
| Assumptions |   |
| 1 | Rental is charged for the 18 weeks from October 26, 2026 to February 28, 2027. The setup week from October 19 is taken as covered by the mob/demob charge. Confirm with Fleet Operations. |
| 2 | The stripper sees 300 gpm at peak. Backwash (about 6.5 gpm averaged over the day) goes round through the tank, pump and filter only. |
| 3 | Stripper feed at exactly 300 gpm uses the 300 gpm table row. The 350 gpm row is checked on the Stripper sheet: the 6-tray unit still passes. |
| 4 | Operating flow of 240 gpm reads the 250 gpm row for the 1,800 cfm units. |
| 5 | Permanganate is bought at 97% purity, so pounds bought = pounds needed / 0.97. This adds about \$250 to every option alike. |
| 6 | In Option C the stripper's own sump pump (included in the unit) feeds the carbon pair, so no second feed pump is rented. |
| 7 | Vinyl chloride and other low concentrations in the Option C bed are below the range where isotherms are normally checked. Bed life there is an estimate; the first fill lasts the job by a margin of about 15%. |
| 8 | Carbon change-outs: five full 20,000 lb vessels in Option A, per PD-830-L item 4. |
| 9 | Energy = operating kW x hours. Spare pump draws nothing. The winter package 12 kW is a season average. |
| Not included, per DB-2 s.7 |   |
| 1 | Wells and well pumps, compliance sampling and laboratory work, engineering, disposal of filter solids and spent bags, pad restoration, sales tax, contingency. |
| Open points |   |
| 1 | NS-210 covers 54 to 60 deg F water only. The lowest field reading was 54.7 deg F. Cold-water data is needed from Northline. |
| 2 | The fleet guide gives no noise levels for the stripper blower or the generator. |
| 3 | DB-2 does not say whether the discharge authorization covers treatment chemicals (permanganate, phosphonate inhibitor). |
| 4 | The fleet guide gives no price for changing vapor carbon after the first fill. |

**Sheet: Basis**

| Design basis and constants |   |   |   |
|---|---|---|---|
| Source: DB-2 Rev 1 unless noted. Blue = typed input. Black = formula. |   |   |   |
| Item | Value | Unit | Source or use |
| Peak flow (design condition) | 300 | gpm | DB-2 s.2. Sizing and compliance  \[name: Q\_pk\] |
| Average flow (operating condition) | 240 | gpm | DB-2 s.2. Consumables and cost  \[name: Q\_avg\] |
| Treatment start | 2026-10-26 | date | DB-2 s.2  \[name: T\_start\] |
| Treatment end | 2027-02-28 | date | DB-2 s.2  \[name: T\_end\] |
| Pad available | 2026-10-19 | date | DB-2 s.2  \[name: T\_pad\] |
| Operating days | 126 | days | Calculated; agrees with DB-2 (126 days)  \[name: Days\] |
| Rental weeks | 18 | weeks | Calculated; agrees with DB-2 (18 weeks)  \[name: Weeks\] |
| Operating hours | 3024 | h | 24 h/day  \[name: Hours\] |
| Electricity price | 0.118 | \$/kWh | DB-2 s.7; paid by the Owner, counted here  \[name: kWh\_price\] |
| Power available to treatment | 90 | kW | DB-2 s.4  \[name: Site\_kW\] |
| Off-gas allowed without vapor treatment | 10 | lb/day VOC | DB-2 s.3, at design condition  \[name: Air\_lim\] |
| Pad, east-west | 80 | ft | Figure 3  \[name: Pad\_L\] |
| Pad, north-south | 45 | ft | Figure 3  \[name: Pad\_W\] |
| Longest time the wells can stop | 8 | h | DB-2 s.4  \[name: Stop\_h\] |
| Weeks for long-term rental rate | 12 | weeks | Fleet Guide note 11  \[name: LT\_weeks\] |
| Gallons per cubic foot | 7.48 | gal/cu ft | Constant  \[name: gal\_cf\] |
| Pounds per million gallons per mg/L | 8.34 | lb/MG per mg/L | Constant (same value as PD-830-L)  \[name: lbf\] |
| Peak flow | 0.432 | MGD | Calculated  \[name: MGD\_pk\] |
| Average flow | 0.3456 | MGD | Calculated  \[name: MGD\_avg\] |
| Discharge limits and design targets (DB-2 s.3) |   |   |   |
| Parameter | Limit | Target | Unit |
| PCE | 5 | 2.5 | ug/L |
| TCE | 5 | 2.5 | ug/L |
| cis-1,2-DCE | 70 | 35 | ug/L |
| trans-1,2-DCE | 100 | 50 | ug/L |
| Vinyl chloride | 2 | 1 | ug/L |
| Iron, total | 1 | 0.5 | mg/L |
| TSS | 30 | 15 | mg/L |
| Oil and grease | 10 | 5 | mg/L |
| pH, low | 6.5 | 6.5 | s.u. |
| pH, high | 9 | 9 | s.u. |

**Sheet: Influent**

| Influent quality from PW-1 pumping test, lab package TA2608-417 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Reads the LabEDD sheet. Only rows flagged reportable = Y are used, so over-range (E) results are replaced by the 25x dilution results (D). |   |   |   |   |   |   |   |   |   |
| Parameter | PW1-01H | PW1-24H | PW1-48H | PW1-72H | DUP-01 | Design (highest) | Operating (mean of 4) | Unit | Comment |
| PCE | 11 | 12 | 13 | 14 | 13 | 14 | 12.5 | ug/L | Highest is the 72 h sample |
| TCE | 940 | 1090 | 1220 | 1310 | 1350 | 1350 | 1140 | ug/L | Highest is the duplicate. Still rising at 72 h |
| cis-1,2-DCE | 510 | 575 | 640 | 670 | 680 | 680 | 598.75 | ug/L | Highest is the duplicate. Still rising at 72 h |
| trans-1,2-DCE | 6.1 | 7.4 | 8.2 | 8.8 | 9 | 9 | 7.625 | ug/L | Highest is the duplicate |
| Vinyl chloride | 29 | 34 | 40 | 43 | 45 | 45 | 36.5 | ug/L | Highest is the duplicate. Still rising at 72 h |
| Total VOC | 1496.1 | 1718.4 | 1921.2 | 2045.8 | 2097 | 2098 | 1795.38 | ug/L | Sum of the five detected compounds |
| Iron, total | 5.3 | 4.7 | 4.6 | 4.5 | 4.6 | 5.3 | 4.775 | mg/L | Above 1 mg/L: must be removed ahead of any option |
| Iron, dissolved | 4.1 | 4.2 | 4.2 | 4.1 | 4.1 | 4.2 | 4.15 | mg/L |   |
| Manganese, total | 0.34 | 0.36 | 0.37 | 0.36 | 0.36 | 0.37 | 0.3575 | mg/L |   |
| Hardness | 376 | 378 | 385 | 378 | 382 | 385 | 379.25 | mg/L | Above 250 mg/L: strippers need scale inhibitor |
| Alkalinity | 308 | 312 | 314 | 311 | 312 | 314 | 311.25 | mg/L |   |
| TSS | 41 | 18 | 12 | 9 | 10 | 41 | 20 | mg/L | Falls through the test as the well clears |
| TOC | 1.8 | 1.7 | 1.7 | 1.6 | 1.7 | 1.8 | 1.7 | mg/L | Under 3 mg/L, so the 60% carbon capacity factor applies |
| Oil and grease (HEM), reporting limit | 5 | 5 | 5 | 5 | 5 | 5 | not detected | mg/L | Not detected in any sample. Meets the 5 mg/L target at the reporting limit |
| 1,4-Dioxane, reporting limit | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | not detected | ug/L | Not detected in any sample. Good: neither stripping nor carbon removes it well |
| Data checks |   |   |   |   |   |   |   |   |   |
| Reportable VOC detections in well samples (5 compounds x 5 samples = 25 expected) |   |   |   |   |   | 25 |   |   |   |
| Over-range (E) results in the file, all excluded |   |   |   |   |   | 10 |   |   |   |
| E results flagged reportable (should be 0) |   |   |   |   |   | 0 |   |   |   |
| Detections in the trip blank (should be 0) |   |   |   |   |   | 0 |   |   |   |
| TCE duplicate difference, percent of mean (DUP-01 vs 72 h) |   |   |   |   |   | 3.0075 |   |   |   |
| TCE rise over the test, 1 h to 72 h, percent |   |   |   |   |   | 39.3617 |   |   |   |
| TCE rise over the last 24 h of the test, percent |   |   |   |   |   | 7.377 |   |   |   |
| Lowest water temperature at the flow cell, deg F |   |   |   |   |   | 54.7 |   |   |   |
| Field pH, low |   |   |   |   |   | 7.14 |   |   |   |
| Field pH, high |   |   |   |   |   | 7.23 |   |   |   |

**Sheet: Pretreat**

| Pretreatment sizing (common to every option) |   |   |   |   |
|---|---|---|---|---|
| Equalization, feed pumps, greensand filter for iron, bag filter, permanganate feed |   |   |   |   |
| Item | Value |   |   | Basis |
| Equalization |   |   |   |   |
| EQ-210 tanks needed | 1 | tank |   | 600 gpm rating at 35 min settling |
| Time in tank at peak flow | 70 | min |   | Also the longest time the tank can cover if treatment stops at peak |
| Time in tank at average flow | 87.5 | min |   |   |
| Greensand filter |   |   |   |   |
| Check | GS-448 | GS-460 | Unit | Basis |
| Vessels | 4 | 4 |   | Fleet Guide |
| Area, each vessel | 12.5664 | 19.635 | sq ft |   |
| Backwash water returned to EQ tank | 6031.86 | 9424.78 | gal/day | Each vessel once a day, 12 gpm/sq ft for 10 min (note 4) |
| Filter flow at peak, with returned backwash | 304.189 | 306.545 | gpm | Adds the decant return to the well flow. Forward flow after the filter stays at 300 gpm |
| Rate at peak, all vessels on line | 6.0516 | 3.9031 | gpm/sq ft |   |
| Rate at peak, one vessel out for backwash | 8.0689 | 5.2041 | gpm/sq ft | Must be 6 or less (note 1) |
| Rate at average flow, all vessels on line | 4.858 | 3.1391 | gpm/sq ft | Should be 3 or more (note 1) |
| Service rate check | FAIL | PASS |   | GS-460 is selected |
| Backwash tank: one day of backwash within BW-180 volume | PASS | PASS |   | 18,000 gal tank holds nearly two days |
| Selected filter | GS-460 |   |   |   |
| Influent iron within filter range | PASS |   |   | Design iron against 10 mg/L (note 2). Effluent then under 0.3 mg/L Fe and 5 mg/L TSS |
| Feed pumps |   |   |   |   |
| TP-6 pumps on duty | 1 | pump |   | 350 gpm at 115 ft carries GS + BF + one downstream unit. In Option C the stripper sump pump feeds the carbon pair |
| Installed spare | 1 | pump |   | DB-2 s.4 |
| Weekly rent: one TP-6 plus spare | 510 | \$/wk |   |   |
| Weekly rent: two TP-4 plus spare | 555 | \$/wk |   | Costs more, so TP-6 is used |
| Bag filter and chemical feed |   |   |   |   |
| BF-4 duplex bag filters | 1 | unit |   | 450 gpm rating; duplex, so bags change without stopping |
| Permanganate dose, operating | 5.49 | mg/L |   | 1.0 x Fe + 2.0 x Mn (note 3) |
| Permanganate dose, design | 6.04 | mg/L |   | For setting the metering pump range |
| Scale inhibitor needed ahead of strippers (1 = yes) | 1 |   |   | Hardness against 250 mg/L (note 6) |

**Sheet: Stripper**

| Air stripper sizing (Options B and C) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Removal from Northline NS-210, next higher flow row, no interpolation (Fleet Guide note 7) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Design condition: 300 gpm, highest results (this is the DB-2 test) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Configuration | No. | Units | gpm each | Table row, gpm | PCE removal, % | TCE removal, % | cis-1,2-DCE removal, % | trans-1,2-DCE removal, % | Vinyl chloride removal, % | PCE out, ug/L | TCE out, ug/L | cis-1,2-DCE out, ug/L | trans-1,2-DCE out, ug/L | Vinyl chloride out, ug/L | Total VOC out |
| AS-4150 | 1 | 2 | 150 | 150 | 99.73 | 99.07 | 94.56 | 98.97 | 99.94 | 0.0378 | 12.555 | 36.992 | 0.0927 | 0.027 | 49.7045 |
| AS-4150 | 2 | 3 | 100 | 100 | 99.89 | 99.63 | 97.62 | 99.58 | 99.97 | 0.0154 | 4.995 | 16.184 | 0.0378 | 0.0135 | 21.2457 |
| AS-4350 | 3 | 1 | 300 | 300 | 99.89 | 99.63 | 97.62 | 99.58 | 99.97 | 0.0154 | 4.995 | 16.184 | 0.0378 | 0.0135 | 21.2457 |
| AS-4350 | 4 | 2 | 150 | 150 | 99.97 | 99.92 | 99.48 | 99.91 | 99.99 | 0.0042 | 1.08 | 3.536 | 0.0081 | 0.0045 | 4.6328 |
| AS-6350 | 5 | 1 | 300 | 300 | 99.99 | 99.97 | 99.58 | 99.97 | 99.99 | 0.0014 | 0.405 | 2.856 | 0.0027 | 0.0045 | 3.2696 |
| One AS-4350 leaves TCE at twice the target and level with the 5 ug/L limit. One AS-6350 is the smallest single unit that meets the target. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Operating condition: 240 gpm, mean results (information only; also the feed to the Option C polishing bed) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Configuration | No. | Units | gpm each | Table row, gpm | PCE removal, % | TCE removal, % | cis-1,2-DCE removal, % | trans-1,2-DCE removal, % | Vinyl chloride removal, % | PCE out, ug/L | TCE out, ug/L | cis-1,2-DCE out, ug/L | trans-1,2-DCE out, ug/L | Vinyl chloride out, ug/L | Total VOC out |
| AS-4150 | 1 | 2 | 120 | 125 | 99.82 | 99.38 | 96.22 | 99.31 | 99.96 | 0.0225 | 7.068 | 22.6328 | 0.0526 | 0.0146 | 29.7905 |
| AS-4150 | 2 | 3 | 80 | 100 | 99.89 | 99.63 | 97.62 | 99.58 | 99.97 | 0.0137 | 4.218 | 14.2502 | 0.032 | 0.0109 | 18.525 |
| AS-4350 | 3 | 1 | 240 | 250 | 99.93 | 99.75 | 98.39 | 99.72 | 99.98 | 0.0087 | 2.85 | 9.6399 | 0.0214 | 0.0073 | 12.5273 |
| AS-4350 | 4 | 2 | 120 | 150 | 99.97 | 99.92 | 99.48 | 99.91 | 99.99 | 0.0037 | 0.912 | 3.1135 | 0.0069 | 0.0037 | 4.0398 |
| AS-6350 | 5 | 1 | 240 | 250 | 99.99 | 99.98 | 99.77 | 99.98 | 99.99 | 0.0013 | 0.228 | 1.3771 | 0.0015 | 0.0037 | 1.6116 |
| Check at the next table row up (350 gpm), in case flow runs over 300 gpm |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| AS-4350, TCE out |   |   | 7.155 | ug/L | Over the 5 ug/L limit |   |   |   |   |   |   |   |   |   |   |
| AS-6350, TCE out |   |   | 0.675 | ug/L | Still under the 2.5 ug/L target |   |   |   |   |   |   |   |   |   |   |
| Configuration used in each option |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Option | Config. no. | Units | Model | Design | TCE out, ug/L |   |   |   |   |   |   |   |   |   |   |
| B (recommended) | 5 | 1 | AS-6350 | PASS | 0.405 |   |   |   |   |   |   |   |   |   |   |
| C (ahead of carbon) | 3 | 1 | AS-4350 | FAIL | 4.995 |   |   |   |   |   |   |   |   |   |   |
| B, one 4-tray unit | 3 | 1 | AS-4350 | FAIL | 4.995 |   |   |   |   |   |   |   |   |   |   |
| B, two 4-tray units | 4 | 2 | AS-4350 | PASS | 1.08 |   |   |   |   |   |   |   |   |   |   |
| In Option C the stripper alone does not meet the target; the carbon pair after it does. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Carbon**

| Liquid-phase carbon sizing and bed life (Options A and C) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Calder PD-830-L. Bed life uses the compound that breaks through first. |   |   |   |   |   |   |
| 1. Contact time at peak flow (300 gpm) |   |   |   |   |   |   |
| Vessel pair | Vessel volume, cu ft | Pairs in parallel | Contact time, each vessel, min | Primary: 15 min | Polishing: 7 min | Comment |
| LG-5 | 172 | 1 | 4.2885 | FAIL | FAIL | Also over its 175 gpm rating |
| LG-5 | 172 | 2 | 8.5771 | FAIL | PASS | Meets polishing time; rent of 2 pairs exceeds one LG-10 |
| LG-10 | 345 | 1 | 8.602 | FAIL | PASS | Selected for Option C polishing |
| LG-10 | 345 | 2 | 17.204 | PASS | PASS | Meets primary time; rent of 2 pairs exceeds one LG-20 |
| LG-20 | 690 | 1 | 17.204 | PASS | PASS | Selected for Option A |
| Carbon per vessel, Option A (LG-20), lb | 20000 |   |   |   |   |   |
| Carbon per vessel, Option C (LG-10), lb | 10000 |   |   |   |   |   |
| 2. Option A, operating condition: used for cost |   |   |   |   |   |   |
| Compound | C, mg/L | q, mg/g | Carbon use, lb per 1,000 gal | Carbon use, lb/day | Life of one vessel, days |   |
| PCE | 0.0125 | 4.3837 | 0.0396 | 13.6981 | 1460.06 |   |
| TCE | 1.14 | 30.3696 | 0.5218 | 180.324 | 110.911 |   |
| cis-1,2-DCE | 0.5988 | 8.8666 | 0.9387 | 324.398 | 61.6527 |   |
| trans-1,2-DCE | 0.0076 | 1.1643 | 0.091 | 31.4599 | 635.729 |   |
| Vinyl chloride | 0.0365 | 0.1971 | 2.5744 | 889.706 | 22.4793 |   |
| Governing compound (breaks through first) | Vinyl chloride |   |   | Bed life, days | 22.4793 |   |
|   |   |   |   | Change-outs in job | 5 | Only change-outs that fall inside the 126 days (PD-830-L item 4) |
| 3. Option C polishing bed, operating condition: feed is AS-4350 effluent; used for cost |   |   |   |   |   |   |
| Compound | C, mg/L | q, mg/g | Carbon use, lb per 1,000 gal | Carbon use, lb/day | Life of one vessel, days |   |
| PCE | 0 | 0.075 | 0.0016 | 0.5604 | 17844.2 |   |
| TCE | 0.0028 | 0.7399 | 0.0535 | 18.5043 | 540.416 |   |
| cis-1,2-DCE | 0.0096 | 0.7759 | 0.1727 | 59.6866 | 167.542 |   |
| trans-1,2-DCE | 0 | 0.0581 | 0.0051 | 1.7655 | 5664.15 |   |
| Vinyl chloride | 0 | 0.0005 | 0.2 | 69.1123 | 144.692 |   |
| Governing compound (breaks through first) | Vinyl chloride |   |   | Bed life, days | 144.692 |   |
|   |   |   |   | Change-outs in job | 0 | Only change-outs that fall inside the 126 days (PD-830-L item 4) |
| 4. Option A, design condition: stress check only |   |   |   |   |   |   |
| Compound | C, mg/L | q, mg/g | Carbon use, lb per 1,000 gal | Carbon use, lb/day | Life of one vessel, days |   |
| PCE | 0.014 | 4.6709 | 0.0417 | 17.998 | 1111.23 |   |
| TCE | 1.35 | 33.726 | 0.5564 | 240.363 | 83.2075 |   |
| cis-1,2-DCE | 0.68 | 9.5579 | 0.9889 | 427.214 | 46.8149 |   |
| trans-1,2-DCE | 0.009 | 1.267 | 0.0987 | 42.653 | 468.901 |   |
| Vinyl chloride | 0.045 | 0.2282 | 2.7412 | 1184.22 | 16.8888 |   |
| Governing compound (breaks through first) | Vinyl chloride |   |   | Bed life, days | 16.8888 |   |
|   |   |   |   | Change-outs in job | 7 | Only change-outs that fall inside the 126 days (PD-830-L item 4) |
| 5. Option C polishing bed, design condition: stress check only |   |   |   |   |   |   |
| Compound | C, mg/L | q, mg/g | Carbon use, lb per 1,000 gal | Carbon use, lb/day | Life of one vessel, days |   |
| PCE | 0 | 0.1029 | 0.0021 | 0.8983 | 11131.7 |   |
| TCE | 0.005 | 1.0477 | 0.0663 | 28.6275 | 349.314 |   |
| cis-1,2-DCE | 0.0162 | 1.0533 | 0.2136 | 92.2662 | 108.382 |   |
| trans-1,2-DCE | 0 | 0.0777 | 0.0068 | 2.9197 | 3424.98 |   |
| Vinyl chloride | 0 | 0.0008 | 0.2405 | 103.889 | 96.2568 |   |
| Governing compound (breaks through first) | Vinyl chloride |   |   | Bed life, days | 96.2568 |   |
|   |   |   |   | Change-outs in job | 1 | Only change-outs that fall inside the 126 days (PD-830-L item 4) |
| Total VOC to polishing bed at design, ug/L | 21.2457 | PASS | Must be under 50 ug/L for the 7 min polishing rule |   |   |   |

**Sheet: UV**

| UV/peroxide sizing (Option D) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Fleet Guide Application Note 8 |   |   |   |   |   |   |   |
| Compound | EE/O, kWh/1,000 gal/order | Target, ug/L | Design in, ug/L | Design energy, kWh/1,000 gal | Operating in, ug/L | Operating energy, kWh/1,000 gal | Comment |
| PCE | 4.6 | 2.5 | 14 | 3.4417 | 12.5 | 3.2153 |   |
| TCE | 3.2 | 2.5 | 1350 | 8.7437 | 1140 | 8.5087 |   |
| cis-1,2-DCE | 3 | 35 | 680 | 3.8653 | 598.75 | 3.6995 |   |
| trans-1,2-DCE | 2.9 | 50 | 9 | 0 | 7.625 | 0 | Already under target |
| Vinyl chloride | 2.4 | 1 | 45 | 3.9677 | 36.5 | 3.7495 |   |
| Governing energy |   |   |   | 8.7437 |   | 8.5087 | kWh/1,000 gal |
| Governing compound |   |   |   | TCE |   | TCE |   |
| Lamp power |   |   |   | 157.386 |   | 122.525 | kW |
| Lamp capacity check |   |   |   | PASS |   | PASS | Against 200 kW |
| UV skid total, with pumps and controls |   |   |   | 159.386 |   | 124.525 | kW |
| Generator capacity check |   |   |   | PASS |   | PASS | Against 250 kW prime |
| Effluent at the design condition, lamps set for the governing compound |   |   |   |   |   |   |   |
| Compound | Out, ug/L |   |   |   |   |   |   |
| PCE | 0.1759 |   |   |   |   |   |   |
| TCE | 2.5 |   |   |   |   |   |   |
| cis-1,2-DCE | 0.8279 |   |   |   |   |   |   |
| trans-1,2-DCE | 0.0087 |   |   |   |   |   |   |
| Vinyl chloride | 0.0102 |   |   |   |   |   |   |

**Sheet: Effluent**

| Effluent quality at the design condition against DB-2 limits and targets |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| 300 gpm, highest reportable result for each parameter |   |   |   |   |   |   |   |   |   |
| Parameter | Design influent | DB-2 limit | Design target | Option A<br>carbon | Option B<br>6-tray stripper | Option C<br>stripper + carbon | Option D<br>UV/peroxide | B variant:<br>one 4-tray | B variant:<br>two 4-tray |
| PCE, ug/L | 14 | 5 | 2.5 | under 2.5 | 0.0014 | under 2.5 | 0.1759 | 0.0154 | 0.0042 |
| TCE, ug/L | 1350 | 5 | 2.5 | under 2.5 | 0.405 | under 2.5 | 2.5 | 4.995 | 1.08 |
| cis-1,2-DCE, ug/L | 680 | 70 | 35 | under 35 | 2.856 | under 35 | 0.8279 | 16.184 | 3.536 |
| trans-1,2-DCE, ug/L | 9 | 100 | 50 | under 50 | 0.0027 | under 50 | 0.0087 | 0.0378 | 0.0081 |
| Vinyl chloride, ug/L | 45 | 2 | 1 | under 1 | 0.0045 | under 1 | 0.0102 | 0.0135 | 0.0045 |
| Iron, total, mg/L | 5.3 | 1 | 0.5 | 0.3 | 0.3 | 0.3 | 0.3 | 0.3 | 0.3 |
| TSS, mg/L | 41 | 30 | 15 | 5 | 5 | 5 | 5 | 5 | 5 |
| Oil and grease, mg/L | 5 | 10 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |
| pH | 7.1 to 7.2 | 6.5 to 9.0 | 6.5 to 9.0 | 7.1 to 7.2 | 7.9 to 8.4 | 7.9 to 8.4 | 7.1 to 7.2 | 7.9 to 8.4 | 7.9 to 8.4 |
| Meets every design target |   |   |   | PASS | PASS | PASS | PASS | FAIL | PASS |
| Options A and C: the carbon bulletin gives no outlet concentration. "Under target" rests on meeting its contact time and changing the lead vessel at breakthrough while the lag vessel is fresh. |   |   |   |   |   |   |   |   |   |
| Option D: lamp power is set so that the governing compound (TCE) just reaches its target; the others follow from the same energy. |   |   |   |   |   |   |   |   |   |
| Iron and TSS: Fleet Guide note 2 values for the greensand filter. pH after stripping: NS-210 condition 4. pH for A and D is taken as unchanged from the field readings. |   |   |   |   |   |   |   |   |   |
| No credit is taken for permanganate reacting with VOC. |   |   |   |   |   |   |   |   |   |

**Sheet: OffGas**

| Stripper off-gas |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| DB-2 rule: all VOC removed from the water goes to the air; vapor carbon needed above 10 lb/day at the design condition |   |   |   |   |   |   |
| Item | B | C | B, one 4-tray | B, two 4-tray | Unit | Comment |
| PCE to air, design | 0.0504 | 0.0504 | 0.0504 | 0.0504 | lb/day |   |
| TCE to air, design | 4.8624 | 4.8459 | 4.8459 | 4.86 | lb/day |   |
| cis-1,2-DCE to air, design | 2.4397 | 2.3916 | 2.3916 | 2.4372 | lb/day |   |
| trans-1,2-DCE to air, design | 0.0324 | 0.0323 | 0.0323 | 0.0324 | lb/day |   |
| Vinyl chloride to air, design | 0.1621 | 0.1621 | 0.1621 | 0.1621 | lb/day |   |
| Total VOC to air, design | 7.5471 | 7.4823 | 7.4823 | 7.5422 | lb/day |   |
| Vapor carbon (VG-2) needed | 0 | 0 | 0 | 0 |   | If this turns to yes, VG-2 enters power, consumables and cost |
| Share of the 10 lb/day allowance used | 0.7547 | 0.7482 | 0.7482 | 0.7542 |   |   |
| Total VOC to air, operating condition | 5.1702 | 5.1387 | 5.1387 | 5.1632 | lb/day |   |
| Total VOC to air over the job | 651.442 | 647.477 | 647.477 | 650.56 | lb |   |
| Influent total VOC that gives 10 lb/day at 300 gpm | 2775.56 |   |   |   | ug/L | Taking all VOC as stripped |
| Influent total VOC that gives 10 lb/day at 240 gpm | 3469.45 |   |   |   | ug/L |   |
| Rise above design influent before the trigger at 300 gpm | 0.323 |   |   |   |   |   |
| Options A and D: no stripper, so no off-gas under the DB-2 rule. |   |   |   |   |   |   |

**Sheet: Power**

| Electrical load and energy |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Operating kW from Fleet Guide; UV from UV sheet. Wells and well pumps excluded. |   |   |   |   |   |   |   |   |
| Running units | kW each | Option A<br>carbon | Option B<br>6-tray stripper | Option C<br>stripper + carbon | Option D<br>UV/peroxide | B variant:<br>one 4-tray | B variant:<br>two 4-tray | Comment |
| TP-6 | 10 | 1 | 1 | 1 | 1 | 1 | 1 | Duty pump only; spare is off |
| GS-460 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |   |
| BW-180 | 0.3 | 1 | 1 | 1 | 1 | 1 | 1 |   |
| CF-1 | 0.2 | 1 | 2 | 2 | 1 | 2 | 2 | Permanganate; plus scale inhibitor with a stripper |
| AS-4350 | 25 | 0 | 0 | 1 | 0 | 1 | 2 |   |
| AS-6350 | 36 | 0 | 1 | 0 | 0 | 0 | 0 |   |
| AS-4150 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| VG-2 | 15 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| WP-1 | 12 | 1 | 1 | 1 | 1 | 1 | 1 | Season average |
| Site-power load without UV, kW |   | 23.5 | 59.7 | 48.7 | 23.5 | 48.7 | 73.7 |   |
| UV skid at design, kW |   | 0 | 0 | 0 | 159.386 | 0 | 0 |   |
| Generator needed |   | 0 | 0 | 0 | 1 | 0 | 0 | Generator carries the UV skid only (guide note 9) |
| Load on site panel, kW |   | 23.5 | 59.7 | 48.7 | 23.5 | 48.7 | 73.7 |   |
| Within 90 kW |   | PASS | PASS | PASS | PASS | PASS | PASS |   |
| Site energy over the job, kWh |   | 71064 | 180533 | 147269 | 71064 | 147269 | 222869 |   |
| Generator energy over the job, kWh |   | 0 | 0 | 0 | 376564 | 0 | 0 |   |

**Sheet: Site**

| Site fit: availability, pad space, layout |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Coordinates in ft: x east from the west edge of the pad, y north from the south edge. Pad is 80 ft east-west by 45 ft north-south. |   |   |   |   |   |   |   |   |
| 1. Availability before the pad opens (October 19, 2026) |   |   |   |   |   |   |   |   |
| Unit | Available from | Qty in fleet | Used by | On time? |   |   |   |   |
| GS-460  greensand filter, 60 in. | 2026-10-05 | 2 | all | PASS |   |   |   |   |
| EQ-210  equalization tank | 2026-09-14 | 14 | all | PASS |   |   |   |   |
| BW-180  backwash tank | 2026-09-21 | 5 | all | PASS |   |   |   |   |
| TP-6  feed pump, 350 gpm | 2026-09-14 | 6 | all | PASS |   |   |   |   |
| CF-1  chemical feed skid | 2026-09-14 | 11 | all | PASS |   |   |   |   |
| BF-4  bag filter | 2026-09-14 | 8 | all | PASS |   |   |   |   |
| WP-1  winter package | 2026-10-05 | 3 | all | PASS |   |   |   |   |
| HM-6  interconnect package | 2026-09-14 | 6 | all | PASS |   |   |   |   |
| LG-20  carbon pair, 20,000 lb | 2026-10-05 | 2 | A | PASS |   |   |   |   |
| AS-6350  stripper, 6 trays, 350 gpm | 2026-10-12 | 1 | B | PASS |   |   |   |   |
| AS-4350  stripper, 4 trays, 350 gpm | 2026-09-28 | 2 | C | PASS |   |   |   |   |
| LG-10  carbon pair, 10,000 lb | 2026-09-28 | 3 | C | PASS |   |   |   |   |
| UV-300  UV/peroxide skid | 2026-10-12 | 1 | D | PASS |   |   |   |   |
| GEN-350  generator, 250 kW | 2026-09-28 | 2 | D | PASS |   |   |   |   |
| 2. Trial layout: every unit inside the pad, no two overlapping |   |   |   |   |   |   |   |   |
| Item | Option | x, ft | y, ft | Length E-W | Width N-S | Inside pad? | Overlap? | Area, sq ft |
| EQ-210 | A | 2 | 34.5 | 42 | 8.5 | PASS | PASS | 357 |
| BW-180 | A | 2 | 23 | 40 | 8.5 | PASS | PASS | 340 |
| TP-6 duty | A | 47 | 39 | 8 | 4 | PASS | PASS | 32 |
| TP-6 spare | A | 47 | 33.5 | 8 | 4 | PASS | PASS | 32 |
| CF-1 permanganate | A | 47 | 28 | 6 | 4 | PASS | PASS | 24 |
| GS-460 | A | 47 | 18.5 | 30 | 8 | PASS | PASS | 240 |
| BF-4 | A | 60 | 28 | 6 | 4 | PASS | PASS | 24 |
| LG-20 | A | 50 | 3 | 26 | 11 | PASS | PASS | 286 |
| EQ-210 | B | 2 | 34.5 | 42 | 8.5 | PASS | PASS | 357 |
| BW-180 | B | 2 | 23 | 40 | 8.5 | PASS | PASS | 340 |
| TP-6 duty | B | 47 | 39 | 8 | 4 | PASS | PASS | 32 |
| TP-6 spare | B | 47 | 33.5 | 8 | 4 | PASS | PASS | 32 |
| CF-1 permanganate | B | 47 | 28 | 6 | 4 | PASS | PASS | 24 |
| GS-460 | B | 46 | 13 | 30 | 8 | PASS | PASS | 240 |
| BF-4 | B | 60 | 23 | 6 | 4 | PASS | PASS | 24 |
| CF-1 inhibitor | B | 68 | 23 | 6 | 4 | PASS | PASS | 24 |
| AS-6350 | B | 58 | 35 | 20 | 8 | PASS | PASS | 160 |
| Tray clearance | B | 58 | 30 | 20 | 5 | PASS | PASS | 0 |
| EQ-210 | C | 2 | 34.5 | 42 | 8.5 | PASS | PASS | 357 |
| BW-180 | C | 2 | 23 | 40 | 8.5 | PASS | PASS | 340 |
| TP-6 duty | C | 47 | 39 | 8 | 4 | PASS | PASS | 32 |
| TP-6 spare | C | 47 | 33.5 | 8 | 4 | PASS | PASS | 32 |
| CF-1 permanganate | C | 47 | 28 | 6 | 4 | PASS | PASS | 24 |
| GS-460 | C | 46 | 13 | 30 | 8 | PASS | PASS | 240 |
| BF-4 | C | 60 | 23 | 6 | 4 | PASS | PASS | 24 |
| CF-1 inhibitor | C | 68 | 23 | 6 | 4 | PASS | PASS | 24 |
| AS-4350 | C | 58 | 35 | 18 | 8 | PASS | PASS | 144 |
| Tray clearance | C | 58 | 30 | 18 | 5 | PASS | PASS | 0 |
| LG-10 | C | 22 | 8 | 20 | 9 | PASS | PASS | 180 |
| EQ-210 | D | 2 | 34.5 | 42 | 8.5 | PASS | PASS | 357 |
| BW-180 | D | 2 | 23 | 40 | 8.5 | PASS | PASS | 340 |
| TP-6 duty | D | 47 | 39 | 8 | 4 | PASS | PASS | 32 |
| TP-6 spare | D | 47 | 33.5 | 8 | 4 | PASS | PASS | 32 |
| CF-1 permanganate | D | 47 | 28 | 6 | 4 | PASS | PASS | 24 |
| GS-460 | D | 46 | 17 | 30 | 8 | PASS | PASS | 240 |
| BF-4 | D | 56 | 28 | 6 | 4 | PASS | PASS | 24 |
| UV-300 | D | 46 | 5 | 24 | 8 | PASS | PASS | 192 |
| GEN-350 | D | 62 | 35 | 16 | 8 | PASS | PASS | 128 |
| Pad use | A | B | C | D |   |   |   |   |
| Equipment area, sq ft | 1335 | 1233 | 1397 | 1369 |   |   |   |   |

… (3 more rows in the original file)

… (6 more sheets in the original file: Consumables, Cost, Sensitivity, Fleet, VendorData, LabEDD)

## Area\_B\_Treatment\_Technology\_Memo.docx

[Open the file](output/Area_B_Treatment_Technology_Memo.docx) · Word document, 359 KB

**Harshman Environmental Services, Inc.**

**MEMORANDUM**

**To:** Anita Martin, P.E., Corrigan Hale Engineers, Inc.

**From:** Darnell Papadakis, Harshman Environmental Services, Inc. (HES)

**Cc:** Donald Baker, Miami Crossing Redevelopment LLC; Kavita Pena, P.E., HES

**Date:** September 25, 2026

**Subject:** Former Kittredge Motor Parts, Area B (CHE Project 26-0318): dewatering treatment technology

#### 1. Recommendation

**Rent Option B, an air stripper with six trays, for 18 weeks. The total cost is \$151,600**: \$130,300 in HES charges and \$21,300 of electricity on the Owner’s power bill. This is before sales tax and without contingency.

An air stripper blows air through the water so that the solvents leave it as vapor. Iron is filtered out first. Option B costs the least of the four options that Corrigan Hale asked us to compare. It meets every design target for the storm sewer discharge and fits the pad and its power supply.

Table 1. The four options at a glance

| **Option**                           | **Meets design targets?** | **Works on the site?**                        | **18-week cost** | **Extra over B** |
|--------------------------------------|---------------------------|-----------------------------------------------|------------------|------------------|
| **A Carbon**                         | Yes                       | Yes, with five carbon changes                 | \$379,300        | \$227,700        |
| **B Air stripping (six trays)**      | Yes                       | Yes                                           | \$151,600        | lowest           |
| **C Air stripping, then carbon**     | Yes                       | Yes                                           | \$192,500        | \$40,900         |
| **D Ultraviolet light and peroxide** | Yes                       | Only with a diesel generator running 24 h/day | \$348,200        | \$196,600        |

**No more expensive option is worth its premium.** Option C comes closest. It costs \$40,900 more for a second treatment step that the six-tray stripper does not need.

**A cheaper four-tray stripper is not good enough.** It would save \$13,600, but at peak flow it leaves TCE, the main solvent, at 5.0 µg/L. That is twice the design target and level with the discharge limit, so there would be no margin.

##### What we need from the Owner

1.  **Authorize the rental by Friday, October 2.** HES has one six-tray stripper. It becomes available October 12, and the pad opens October 19. The October 2 date is our suggestion.

2.  **Decide whether to add a standby stripper, \$27,900 (not in the total).** If the stripper breaks down for more than 8 hours, the wells will have been off longer than is allowed with the excavation open. The design basis (DB-2) asks for a spare feed pump only, so we did not include a spare stripper. We suggest adding it if a flooded excavation would cost the Owner more than that amount.

3.  **Confirm two permit points with Corrigan Hale before October 19:** that the discharge authorization allows the two treatment chemicals, and that the local air agency needs no permit or notice for the stripper vapor (Section 6).

#### 2. Basis of the comparison

We followed DB-2 Rev 1. Equipment is sized at 300 gpm and the highest reportable laboratory result, duplicate included. Consumables and cost are at 240 gpm for 126 days and the mean of the four timed samples (TCE 1,350 and 1,140 µg/L respectively; total VOC 2,098 and 1,795 µg/L). The laboratory’s first TCE and cis-1,2-DCE results were over the instrument’s range and flagged not reportable. We used the diluted reruns, which are about 16% higher.

Every option needs the same pretreatment. Iron averages 4.8 mg/L and would foul carbon, stripper trays and lamp sleeves, which tolerate 1 mg/L. Each train therefore starts with an equalization tank, feed pump and spare, permanganate feed, greensand iron filter with backwash tank, and bag filter.

#### 3. Performance

Table 2. Treated water at the design condition (300 gpm, highest results)

| **Parameter**            | **Raw water** | **Limit**  | **Target** | **A**      | **B**      | **C**      | **D**      | **B with four trays** |
|--------------------------|---------------|------------|------------|------------|------------|------------|------------|-----------------------|
| **PCE, µg/L**            | 14            | 5          | 2.5        | under 2.5  | under 0.1  | under 2.5  | 0.2        | under 0.1             |
| **TCE, µg/L**            | 1,350         | 5          | 2.5        | under 2.5  | 0.4        | under 2.5  | 2.5        | **5.0 (fails)**       |
| **cis-1,2-DCE, µg/L**    | 680           | 70         | 35         | under 35   | 2.9        | under 35   | 0.8        | 16.2                  |
| **trans-1,2-DCE, µg/L**  | 9             | 100        | 50         | under 50   | under 0.1  | under 50   | under 0.1  | under 0.1             |
| **Vinyl chloride, µg/L** | 45            | 2          | 1          | under 1    | under 0.1  | under 1    | under 0.1  | under 0.1             |
| **Iron, mg/L**           | 5.3           | 1.0        | 0.5        | under 0.3  | under 0.3  | under 0.3  | under 0.3  | under 0.3             |
| **TSS, mg/L**            | 41            | 30         | 15         | under 5    | under 5    | under 5    | under 5    | under 5               |
| **Oil and grease, mg/L** | under 5       | 10         | 5          | under 5    | under 5    | under 5    | under 5    | under 5               |
| **pH**                   | 7.1 to 7.2    | 6.5 to 9.0 | 6.5 to 9.0 | 7.1 to 7.2 | 7.9 to 8.4 | 7.9 to 8.4 | 7.1 to 7.2 | 7.9 to 8.4            |

- **Option A, carbon.** Two 20,000 lb vessels give 17 minutes of contact against the 15 required. Vinyl chloride breaks through first, after 22 days, which is why the carbon has to be changed five times.

- **Option B, air stripping.** The manufacturer guarantees 99.97% TCE removal with six trays at 300 gpm. The stripper would still meet the target with six times the design TCE. Vapor is 7.5 lb/day of VOC, against the 10 lb/day allowed without vapor treatment.

- **Option C, stripping then carbon.** The four-tray stripper does most of the work and 10,000 lb carbon vessels bring TCE under target. The first carbon fill should last the job. Vapor is also 7.5 lb/day.

- **Option D, ultraviolet light and peroxide.** TCE sets the lamp power: 157 kW at peak. Lamp power is set so that TCE just reaches the target.

For A and C, the carbon bulletin gives no outlet concentration. “Under” means that the contact time is met and the lead vessel is changed at breakthrough.

#### 4. Site fit and cost

Table 3. Site fit

|                           | **A Carbon**                                     | **B Stripping, six trays**                           | **C Stripping, then carbon** | **D UV and peroxide**                                             |
|---------------------------|--------------------------------------------------|------------------------------------------------------|------------------------------|-------------------------------------------------------------------|
| **Site power used**       | 24 of 90 kW                                      | 60 of 90 kW                                          | 49 of 90 kW                  | 24 of 90 kW; UV skid needs 159 kW more                            |
| **Generator**             | No                                               | No                                                   | No                           | Yes, 250 kW diesel                                                |
| **Pad area covered**      | 37%                                              | 34%                                                  | 39%                          | 38%                                                               |
| **Stops and service**     | Vacuum truck about every 3 weeks; flow continues | Wells off 3 to 5 h about every 6 weeks to wash trays | Same tray washing as B       | Lamp sleeve cleaning; generator refueled about every 3 days       |
| **Operator time, h/week** | 12                                               | 14                                                   | 16                           | 22                                                                |
| **Effect on neighbors**   | Carbon trucks                                    | Blower noise, vapor outlet                           | Blower noise, vapor outlet   | Generator noise and exhaust; about 27,100 gal of diesel delivered |

Table 4. Cost, before sales tax and without contingency

| **18-week cost, \$**                 | **A**       | **B**       | **C**       | **D**       |
|--------------------------------------|-------------|-------------|-------------|-------------|
| **Equipment rental**                 | 66,900      | 82,400      | 85,900      | 158,500     |
| **Mobilization and demobilization**  | 16,700      | 16,100      | 18,300      | 21,500      |
| **Liquid carbon and change-outs**    | 262,200     | –           | 36,800      | –           |
| **Diesel fuel**                      | –           | –           | –           | 109,800     |
| **Chemicals, filter bags, lamps**    | 10,400      | 14,600      | 14,600      | 23,100      |
| **Electricity (Owner’s power bill)** | 8,400       | 21,300      | 17,400      | 8,400       |
| **Operator labor**                   | 14,700      | 17,100      | 19,600      | 26,900      |
| **Total**                            | **379,300** | **151,600** | **192,500** | **348,200** |

Rounded to \$100, so columns may not add exactly. Rates are from Fleet Guide Rev 14, 12-week-or-longer column.

**The ranking is firm.** Option A with no carbon changes at all would still cost \$188,300. Option D with free fuel would cost \$238,400. If the peak flow and highest concentrations lasted all 18 weeks, Option B would rise to about \$155,800, and the next lowest, Option C, to \$217,700.

#### 5. Recommended train

Table 5. Unit list for Option B

| **Unit**    | **Qty** | **Duty**                                                                     | **Weekly rent, \$** | **Mob/demob, \$** | **Available** |
|-------------|---------|------------------------------------------------------------------------------|---------------------|-------------------|---------------|
| **EQ-210**  | 1       | Equalization tank, 21,000 gal: 70 minutes of storage at peak                 | 195                 | 1,150             | Sep 14        |
| **TP-6**    | 2       | Feed pump, 350 gpm: one on duty, one installed spare                         | 510                 | 840               | Sep 14        |
| **CF-1**    | 2       | Chemical feed: permanganate for iron; scale inhibitor for the trays          | 210                 | 440               | Sep 14        |
| **GS-460**  | 1       | Greensand iron filter: 5.2 gpm/sq ft with one vessel in backwash (6 allowed) | 780                 | 2,600             | Oct 5         |
| **BW-180**  | 1       | Backwash holding tank, 18,000 gal                                            | 230                 | 1,150             | Sep 21        |
| **BF-4**    | 1       | Duplex bag filter, 10 micron                                                 | 125                 | 240               | Sep 14        |
| **AS-6350** | 1       | Air stripper, six trays, 1,800 cfm, with discharge pump                      | 1,890               | 3,600             | Oct 12        |
| **WP-1**    | 1       | Winter package: heated enclosure, heat trace, insulation                     | 490                 | 3,900             | Oct 5         |
| **HM-6**    | 1       | Hoses, manifold, valves, sample taps, flow totalizer                         | 150                 | 2,200             | Sep 14        |
| **Total**   |         |                                                                              | **4,580**           | **16,120**        |               |

Figure 1. Trial layout on the 45 ft by 80 ft pad

(picture: Plan of the treatment pad showing the recommended units and the clear space in front of the stripper trays)

The stripper sits in the northeast corner, away from the homes and close to the power panel. Unit positions are for checking fit only.

Figure 2. Process flow diagram, Option B, at the design condition

(picture: Process flow diagram: wells, equalization tank, feed pumps, greensand filter, bag filter, six-tray air stripper, storm manhole, with chemical feeds, backwash loop and off-gas)

#### 6. Conditions to know before committing

| **Condition**                        | **Why it matters**                                                                                                                                                                                                            | **What we propose**                                                                                                                                                                                                                             |
|--------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **One six-tray unit**                | HES has only one. If it goes to another job, the fallback is two four-tray units side by side. They meet the targets for \$179,700, which is \$28,200 more.                                                                   | Authorize by October 2.                                                                                                                                                                                                                         |
| **Concentrations were still rising** | TCE rose from 940 to 1,310 µg/L in the 72-hour test, including 7% in the last 24 hours. The discharge has ample margin. The air limit has less: it is reached at 2,780 µg/L total VOC at 300 gpm, 32% above the design value. | Corrigan Hale samples raw water at start-up and weekly for the first month. If vapor carbon is needed, it adds about \$21,300 for the full job, plus any later carbon changes, which the fleet guide does not price. Load would be 75 of 90 kW. |
| **Wells stop for tray washing**      | Each wash takes 3 to 5 h, about every 6 weeks. The tank covers only about 70 to 90 minutes, so the wells must be off. The longest wash leaves 3 h of the 8 h allowance.                                                       | Schedule washes with the excavation contractor.                                                                                                                                                                                                 |
| **No standby stripper**              | A longer breakdown would exceed the 8 h limit. A single four-tray standby holds the TCE limit at average conditions (2.85 µg/L), not the target. At peak it has no margin.                                                    | Owner to decide: \$27,900 for a standby on the pad. Space and power are available.                                                                                                                                                              |
| **Cold water**                       | Stripper guarantees cover water at 54 to 60 °F. The coldest test reading was 54.7 °F, and water can cool in the tank in winter. TCE removal could fall from 99.97% to 99.81% before missing the target.                       | HES gets Northline’s cold-water data before October 19 and records stripper inlet temperature daily.                                                                                                                                            |
| **Permits**                          | DB-2 does not mention treatment chemicals in the discharge (permanganate, phosphonate scale inhibitor). It gives a 10 lb/day air rule, which is the only air test we applied.                                                 | Corrigan Hale confirms both with the agencies before October 19.                                                                                                                                                                                |
| **Noise**                            | The stripper blower runs day and night, 210 ft from homes. The fleet guide gives no sound levels.                                                                                                                             | HES gets sound data before delivery. Any added screening is not priced.                                                                                                                                                                         |
| **Spill containment**                | The 6 in. berm holds about 13,500 gal, less than one full 21,000 gal tank.                                                                                                                                                    | Corrigan Hale confirms whether this is acceptable.                                                                                                                                                                                              |
| **Longer job**                       | Each extra week costs about \$7,500. Rates are held through March 31, 2027.                                                                                                                                                   | Owner allows for this in the schedule.                                                                                                                                                                                                          |

#### 7. Assumptions and exclusions

Rent is charged for the 18 weeks from October 26, 2026 to February 28, 2027, as DB-2 states. We assumed that the mobilization charge covers the setup week from October 19. PW-1 water is taken as representative of all six wells, also per DB-2.

Not included, per DB-2: wells and well pumps, compliance sampling and laboratory work, engineering, disposal of filter solids and spent bags, pad restoration, sales tax and contingency.

Calculations are in the attached workbook, Area_B_Dewatering_Treatment_Calculations.xlsx.
