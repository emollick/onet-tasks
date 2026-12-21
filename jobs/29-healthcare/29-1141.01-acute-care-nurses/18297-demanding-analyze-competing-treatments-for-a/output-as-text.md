# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Kealoha\_cost\_and\_clinical\_workbook.xlsx

[Open the file](output/Kealoha_cost_and_clinical_workbook.xlsx) · Excel workbook, 64 KB

**Sheet: Summary**

| Kealoha, Rm 314: 14-day direct cost, March 19 to April 1, 2026 |   |   |   |   |
|---|---|---|---|---|
| Direct cost only, from the FY26 Q3 schedule (B. Gonzalez). Every figure is a live formula fed by Inputs, Rates and the day grids. |   |   |   |   |
| Result | 14-day cost | Versus proposed | Percent |   |
| A. Plan as proposed | 29689.9 |   |   |   |
| A2. Proposed, with apixaban added (contraindicated) | 27453.1 | -2236.8 | -0.0753 |   |
| B. Recommended plan | 18631.3 | -11058.6 | -0.3725 |   |
| C. B, and dialysis resumes 03/23 (riskiest assumption fails) | 21366.3 | -8323.6 | -0.2804 |   |
| C2. C, plus tunneled line trip 04/03 (after the window) | 25806.3 | -3883.6 | -0.1308 |   |
| D. B, and HIT recurs 03/24 | 20719 | -8970.9 | -0.3022 |   |
| E. Both fail, including the 04/03 trip | 27894 | -1795.9 | -0.0605 |   |
| F. E, plus an unplanned return to acute care | 37594 | 7904.1 | 0.2662 |   |
| Red = costs less than the plan as proposed. |   |   |   |   |
| Where the difference comes from | A. Proposed | B. Recommended | B minus A | C. If dialysis resumes |
| Bed days | 16310 | 16310 | 0 | 16310 |
| Procedures, ambulance and escort | 6825 | 0 | -6825 | 0 |
| Dialysis and temporary line | 2790 | 64 | -2726 | 2799 |
| Anticoagulation | 2444 | 386.1 | -2057.9 | 386.1 |
| Antibiotic | 226.8 | 520 | 293.2 | 520 |
| Labs | 343.8 | 493.2 | 149.4 | 493.2 |
| Feeding tube supplies or bridle | 40.3 | 148 | 107.7 | 148 |
| Red cells | 415 | 415 | 0 | 415 |
| Swallow study (FEES) | 295 | 295 | 0 | 295 |
| Total | 29689.9 | 18631.3 | -11058.6 | 21366.3 |
| Check: category totals equal plan totals | OK | OK |   | OK |
| Total excluding bed days and shared items (what the decision controls) | 12669.9 | 1611.3 | -11058.6 | 4346.3 |
| How wrong could this be? | Value |   |   |   |
| Extra absolute risk of an unplanned return to acute care that would cancel the saving | 1.1401 |   |   |   |
| Extra absolute risk of a major bleed that would cancel the saving | 0.8991 |   |   |   |
| Extra absolute risk of a central line infection that would cancel the saving | 0.2665 |   |   |   |
| Saving left if dialysis resumes 03/23, counting the 04/03 trip | 3883.6 |   |   |   |
| Added cost if daptomycin goes to daily from the repeat clearance (03/23 to 03/27): 2 more doses | 208 |   |   |   |
| Added cost if heparin must run to 04/01 | 132.4 |   |   |   |
| Not counted: saving for each ventilator day that becomes an off-ventilator day | 325 |   |   |   |
| Percentages above 100% mean no added risk of that event could cancel the saving. |   |   |   |   |
| Not on the cost schedule, so left out of both plans: 24-hour urine, amiodarone and other unchanged drugs, thiamine, sodium bicarbonate, furosemide, CRP and liver panel, midline replacement, CT, specialist phone consults. Expected to be small except CT. |   |   |   |   |
| Event costs are not added to either plan because the extract has no local event rates. They are shown only as break-even tests. |   |   |   |   |
| The proposed plan also commits money after April 1: argatroban at \$188 a day until platelets reach 150, and dialysis three times a week while waiting for a chair (none before mid-April). |   |   |   |   |

**Sheet: Inputs**

| Inputs and assumptions |   |   |   |
|---|---|---|---|
| Yellow cells with blue text can be changed; everything else recalculates. |   |   |   |
| Input | Value | Unit | Basis |
| Both plans |   |   |   |
| First day of window | 2026-03-19 | date | Requested window |
| Ventilator bed days per calendar day | 1 | days | Same in both plans. No ventilator-day saving is claimed for the recommended plan: the trach collar trend on non-dialysis days does not reach 24 h until about April 5 (Clinical\_calcs). |
| Red cells, units on March 19 | 1 | units | Hgb 7.8, retic 0.4%, NSTEMI and CABG 8 weeks ago: transfuse one unit if still under 8. Applied to both plans so it does not affect the difference. |
| Repeat FEES date | 2026-03-25 | date | SLP 03/16: reasonable in week of 03/23. Applied to both plans. |
| Plan as proposed (email thread 03/16) |   |   |   |
| Callowhill procedure date | 2026-03-20 | date | Dr. Franklin: Friday 03/20, on table 08:00 |
| Argatroban back on | 2026-03-21 | date | Dr. Franklin: 08:00 Saturday. Bags are hung about 08:00, so no bag is hung 03/20. |
| Argatroban bags per day | 1 | bags | 0.8 mcg/kg/min uses about 97 mg of a 250 mg bag; 24 h expiry forces one new bag a day (MAR: 17 bags in 17 days) |
| Linezolid last day | 2026-03-27 | date | Dr. Howell and Dr. Kim: finish 03/27. IV premix q12h as charted. |
| Apixaban start (pharmacy variant only) | 2026-03-21 | date | Dr. Kim: 5 mg BID "once the tube is in". Costed to show the comparison. Contraindicated with a mechanical valve. |
| Recommended plan |   |   |   |
| Current weight | 81.1 | kg | Bed scale 03/17 |
| Daptomycin dose | 8 | mg/kg | 650 mg. Interval q48h while CrCl is under 30 |
| Daptomycin vials (350 mg) per dose | 2 | vials | Calculated. Rest of second vial wasted |
| Daptomycin interval | 2 | days | 2 = q48h. Set to 1 for daily if clearance recovers above 30 |
| Daptomycin last day | 2026-03-27 | date | Callowhill ID stop date, six weeks from 02/14 |
| Heparin rate used for costing | 15 | units/kg/h | Starting rate is 12 (950 units/h, one bag a day). Costed at 15, which needs two bags a day, so heparin cost is not understated. |
| Heparin bags per day | 2 | bags | Calculated. 25,000 units per bag, 24 h after spike |
| Last day of heparin | 2026-03-28 | date | Assumes INR 2.5 or above on two checks 24 h apart by 03/28, after at least 5 days of overlap. Each extra day costs about \$33. |
| Dialysis decision and temporary line removal | 2026-03-23 | date | After repeat timed urine 03/20 to 03/21 |
| If it goes wrong |   |   |   |
| FAILURE 1 (riskiest assumption): dialysis resumes on | 2026-03-23 | date | Earliest planned decision point, so the most expensive case. MWF from this date, with a new bedside line because the old one would be four weeks old. |
| FAILURE 2: HIT recurs, back to argatroban on | 2026-03-24 | date | Day 5 of heparin. Argatroban runs to the end of the window. |

**Sheet: Plan\_proposed**

| Plan as proposed: day grid |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Units per day. Costed as written in the 03/16 email thread. Old line removal in IR is assumed to be inside the Callowhill fee. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   | 2026-03-19 | 2026-03-20 | 2026-03-21 | 2026-03-22 | 2026-03-23 | 2026-03-24 | 2026-03-25 | 2026-03-26 | 2026-03-27 | 2026-03-28 | 2026-03-29 |
| Code | Item | Category | Unit \$ | Basis | 2026-03-19 | 2026-03-20 | 2026-03-21 | 2026-03-22 | 2026-03-23 | 2026-03-24 | 2026-03-25 | 2026-03-26 | 2026-03-27 | 2026-03-28 | 2026-03-29 |
| RM-0001 | Bed day, ventilator | Bed days | 1165 | Trach collar by day, PSV at night. Same in both plans. | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| PR-3101 | Tunneled dialysis catheter, CUMC IR purchased service | Procedures | 2640 | Callowhill IR | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| PR-3102 | Gastrostomy, image guided, CUMC IR purchased service | Procedures | 2385 | Add-on to same visit | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TR-0040 | Critical care ambulance, round trip, ventilated | Procedures | 1240 | One round trip | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TR-0041 | RN + RT escort, per trip | Procedures | 560 | One trip | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| NU-0210 | Gastrostomy supplies | Feeding tube | 3.1 | From day of placement | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| DX-0001 | Hemodialysis treatment, acute contractor | Dialysis | 465 | Monday, Wednesday, Friday, including 03/20 afternoon | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 0 | 0 |
| RX-1182 | Argatroban 250 mg/250 mL premix | Anticoagulation | 188 | Daily bag except the 30 h hold. Platelets will not reach 150 while linezolid continues to 03/27, so it runs through 04/01. | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| RX-2207 | Linezolid 600 mg/300 mL premix | Antibiotic | 12.6 | 600 mg IV q12h to stop date | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0 | 0 |
| LB-0211 | aPTT | Labs | 8.4 | Twice daily while on argatroban | 2 | 0 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| LB-0110 | CBC with platelets | Labs | 5.9 | Current pattern, Mon/Wed/Fri | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 0 | 0 |
| LB-0120 | Basic metabolic panel | Labs | 6.2 | Current pattern, Mon/Wed/Fri | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 0 | 0 |
| LB-0210 | PT/INR | Labs | 4.1 | Current pattern, about twice a week | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 |
| LB-0131 | Lactate / ABG | Labs | 9.1 | Current pattern, about twice a week | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 |
| BB-0001 | Red cells, 1 unit, transfused | Transfusion | 415 | One unit if Hgb still under 8 on 03/19. Same in both plans. | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| RH-0107 | Endoscopic swallow study (FEES), on site | Swallow study | 295 | Same in both plans | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
|   | TOTAL |   |   | Cost per day | 1823.2 | 8495.4 | 1398.1 | 1398.1 | 1888.4 | 1398.1 | 2170.2 | 1411.3 | 1875.2 | 1372.9 | 1372.9 |

… (more columns in the original file)

**Sheet: Plan\_recommended**

| Recommended plan: day grid |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Units per day. Linezolid stops the evening of 03/18, before the window opens. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   | 2026-03-19 | 2026-03-20 | 2026-03-21 | 2026-03-22 | 2026-03-23 | 2026-03-24 | 2026-03-25 | 2026-03-26 | 2026-03-27 | 2026-03-28 | 2026-03-29 |
| Code | Item | Category | Unit \$ | Basis | 2026-03-19 | 2026-03-20 | 2026-03-21 | 2026-03-22 | 2026-03-23 | 2026-03-24 | 2026-03-25 | 2026-03-26 | 2026-03-27 | 2026-03-28 | 2026-03-29 |
| RM-0001 | Bed day, ventilator | Bed days | 1165 | Trach collar by day, PSV at night. Same in both plans. | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| NU-0206 | Nasal bridle kit | Feeding tube | 148 | Bridle the tube already in place. No new tube passed. | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DX-0001 | Hemodialysis treatment, acute contractor | Dialysis | 465 | None planned. See Fail\_1\_dialysis. | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DX-0003 | Dialysis catheter removal, bedside | Dialysis | 64 | Temporary right IJ line out if the 03/23 criteria are met | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| RX-1182 | Argatroban 250 mg/250 mL premix | Anticoagulation | 188 | Last bag, hung about 08:00 03/19 before the conference; stopped 14:00 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| RX-1040 | Heparin 25,000 units/250 mL premix | Anticoagulation | 9.8 | Starts 16:00 03/19, no bolus | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0 |
| RX-1611 | Warfarin tab, any strength | Anticoagulation | 0.15 | 3 mg nightly, one tablet; adjusted to INR | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| RX-2230 | Daptomycin 350 mg vial | Antibiotic | 52 | 650 mg IV q48h, 03/19 to 03/27 | 2 | 0 | 2 | 0 | 2 | 0 | 2 | 0 | 2 | 0 | 0 |
| LB-0330 | CK | Labs | 4.6 | Baseline, then twice in the course | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 |
| LB-0211 | aPTT | Labs | 8.4 | Last argatroban check | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| LB-0214 | Anti-Xa, heparin | Labs | 13.5 | Every 6 h until in range twice, then daily | 1 | 3 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 |
| LB-0110 | CBC with platelets | Labs | 5.9 | Daily | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| LB-0120 | Basic metabolic panel | Labs | 6.2 | Daily | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| LB-0210 | PT/INR | Labs | 4.1 | Daily from 03/20, before any daptomycin dose | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| LB-0131 | Lactate / ABG | Labs | 9.1 | Daily for 3 days, then every 2 to 3 days | 1 | 1 | 1 | 0 | 1 | 0 | 1 | 0 | 1 | 0 | 0 |
| BB-0001 | Red cells, 1 unit, transfused | Transfusion | 415 | One unit if Hgb still under 8 on 03/19. Same in both plans. | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| RH-0107 | Endoscopic swallow study (FEES), on site | Swallow study | 295 | Same in both plans | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
|   | TOTAL |   |   | Cost per day | 2087.45 | 1250.55 | 1341.05 | 1214.45 | 1396.15 | 1214.45 | 1622.55 | 1219.05 | 1327.55 | 1214.45 | 1181.35 |

… (more columns in the original file)

**Sheet: Fail\_1\_dialysis**

| Failure 1, the riskiest assumption: his kidneys do not hold and dialysis resumes |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Added to Plan\_recommended. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   | 2026-03-19 | 2026-03-20 | 2026-03-21 | 2026-03-22 | 2026-03-23 | 2026-03-24 | 2026-03-25 | 2026-03-26 | 2026-03-27 | 2026-03-28 | 2026-03-29 |
| Code | Item | Category | Unit \$ | Basis | 2026-03-19 | 2026-03-20 | 2026-03-21 | 2026-03-22 | 2026-03-23 | 2026-03-24 | 2026-03-25 | 2026-03-26 | 2026-03-27 | 2026-03-28 | 2026-03-29 |
| DX-0004 | Non-tunneled dialysis catheter placement, bedside | Dialysis | 410 | New bedside line at a fresh site on the day dialysis resumes | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| DX-0001 | Hemodialysis treatment, acute contractor | Dialysis | 465 | Monday, Wednesday, Friday from restart | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 0 | 0 |
|   | TOTAL |   |   | Cost per day | 0 | 0 | 0 | 0 | 875 | 0 | 465 | 0 | 465 | 0 | 0 |
|   | Outside the window: tunneled catheter at the next open slot, Friday 04/03 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| PR-3101 | Tunneled dialysis catheter, CUMC IR purchased service |   | 2640 |   |   |   |   |   |   |   |   |   |   |   |   |
| TR-0040 | Critical care ambulance, round trip, ventilated |   | 1240 |   |   |   |   |   |   |   |   |   |   |   |   |
| TR-0041 | RN + RT escort, per trip |   | 560 |   |   |   |   |   |   |   |   |   |   |   |   |
|   | TOTAL after the window |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Fail\_2\_HIT**

| Failure 2: the HIT diagnosis turns out to be right |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Added to Plan\_recommended. Warfarin reversal (vitamin K) and duplex are not on the schedule. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   | 2026-03-19 | 2026-03-20 | 2026-03-21 | 2026-03-22 | 2026-03-23 | 2026-03-24 | 2026-03-25 | 2026-03-26 | 2026-03-27 | 2026-03-28 | 2026-03-29 |
| Code | Item | Category | Unit \$ | Basis | 2026-03-19 | 2026-03-20 | 2026-03-21 | 2026-03-22 | 2026-03-23 | 2026-03-24 | 2026-03-25 | 2026-03-26 | 2026-03-27 | 2026-03-28 | 2026-03-29 |
| RX-1040 | Heparin 25,000 units/250 mL premix | Anticoagulation | 9.8 | Heparin not hung from this date | 0 | 0 | 0 | 0 | 0 | -2 | -2 | -2 | -2 | -2 | 0 |
| LB-0214 | Anti-Xa, heparin | Labs | 13.5 | Anti-Xa dropped | 0 | 0 | 0 | 0 | 0 | -1 | -1 | -1 | -1 | -1 | 0 |
| RX-1182 | Argatroban 250 mg/250 mL premix | Anticoagulation | 188 | One bag a day to end of window | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| LB-0211 | aPTT | Labs | 8.4 | Twice daily | 0 | 0 | 0 | 0 | 0 | 2 | 2 | 2 | 2 | 2 | 2 |
| LB-0910 | Heparin-PF4 ELISA (send out) | Labs | 92 | Repeat ELISA | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| LB-0911 | Serotonin release assay (send out) | Labs | 318 | Repeat serotonin release assay | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
|   | TOTAL |   |   | Cost per day | 0 | 0 | 0 | 0 | 0 | 581.7 | 171.7 | 171.7 | 171.7 | 171.7 | 204.8 |

… (more columns in the original file)

**Sheet: Apixaban\_variant**

| Change to the proposed plan if pharmacy's apixaban request is added |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Differences from Plan\_proposed. Shown for honesty about cost; not a safe option in a mechanical mitral valve. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   | 2026-03-19 | 2026-03-20 | 2026-03-21 | 2026-03-22 | 2026-03-23 | 2026-03-24 | 2026-03-25 | 2026-03-26 | 2026-03-27 | 2026-03-28 | 2026-03-29 |
| Code | Item | Category | Unit \$ | Basis | 2026-03-19 | 2026-03-20 | 2026-03-21 | 2026-03-22 | 2026-03-23 | 2026-03-24 | 2026-03-25 | 2026-03-26 | 2026-03-27 | 2026-03-28 | 2026-03-29 |
| RX-1182 | Argatroban 250 mg/250 mL premix | Anticoagulation | 188 | Argatroban not restarted after the procedure | 0 | 0 | -1 | -1 | -1 | -1 | -1 | -1 | -1 | -1 | -1 |
| LB-0211 | aPTT | Labs | 8.4 | aPTT checks dropped | 0 | 0 | -2 | -2 | -2 | -2 | -2 | -2 | -2 | -2 | -2 |
| RX-1610 | Apixaban 5 mg tab | Anticoagulation | 9.2 | 5 mg BID | 0 | 0 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
|   | TOTAL |   |   | Cost per day | 0 | 0 | -186.4 | -186.4 | -186.4 | -186.4 | -186.4 | -186.4 | -186.4 | -186.4 | -186.4 |

… (more columns in the original file)

**Sheet: Clinical\_calcs**

| Clinical calculations |   |   |   |
|---|---|---|---|
| Blue values are read from the chart; black values are formulas. |   |   |   |
| Calculation | Value | Unit | Source and meaning |
| 1. Creatinine clearance, 24-hour urine DV-0316-20884 (lab did not calculate it) |   |   |   |
| Urine creatinine | 64 | mg/dL | Contract laboratory report |
| Urine volume | 1460 | mL | Same. Flowsheet for 03/15 shows 1,450 mL, so the collection looks complete |
| Collection time | 1410 | min | 03/15 06:00 to 03/16 05:30. No dialysis during the collection; last run 03/13 |
| Serum creatinine at start | 2.7 | mg/dL | 03/15 06:00 |
| Serum creatinine at end | 2.8 | mg/dL | 03/16 05:30 |
| Mean serum creatinine | 2.75 | mg/dL |   |
| Creatinine clearance | 24.098 | mL/min | Above 20: stop dialysis. 12 to 20: judgment. Below 12: continue (ATN Trial rule). |
| Body surface area (Mosteller; 175 cm, 81.7 kg on 03/15) | 1.9929 | m2 | Height from nutrition note 03/04 |
| Clearance per 1.73 m2 | 20.9194 | mL/min | Still above 20. Creatinine clearance overstates true filtration, so the result is repeated before the line comes out |
| Clearance using the higher serum value | 23.6677 | mL/min | Most cautious serum choice |
| Creatinine excreted per kg per day | 11.6803 | mg/kg/day | Low, as expected after 8 weeks of muscle loss. If any urine was lost, the true clearance is higher |
| Urine to plasma creatinine ratio | 23.2727 | ratio | The kidney concentrates creatinine about 23-fold. This does not fit "non-concentrating output" |
| Fractional excretion of sodium | 0.018 | % | Urine sodium 58; no diuretic given. Consistent with recovering ATN |
| Rough BUN plateau off dialysis | 80.8983 | mg/dL | ESTIMATE: body water 55% of weight, urea clearance taken as half of creatinine clearance (urine urea was not ordered). Expect BUN to settle around 80; that alone is not a reason to restart |
| 2. Dialysis is costing him more than it gives |   |   |   |
| Runs with lowest SBP under 90 | 5 | of 7 runs | Every run since 03/06. Midodrine from 03/09 did not prevent it |
| Runs ended early, last two | 2 | runs | 03/13 and 03/16 |
| Trach collar hours, mean of last 3 dialysis days | 3 | h/day | 03/11, 03/13, 03/16 |
| Trach collar hours, mean of last 3 other days | 9 | h/day | 03/12, 03/14, 03/15 |
| Gain on non-dialysis days | 0.6008 | h per day | Linear fit, 02/28 to 03/15 |
| Date the non-dialysis trend reaches 24 h | 2026-04-05 07:04 | date | Extrapolation. Falls after the window, so no ventilator-day saving is claimed |
| 3. Feeding gap, March 2 to 16 |   |   |   |
| Delivered, percent of goal | 0.7954 |   | Matches "about four fifths" in nutrition note |
| Share of the gap: feeds held on dialysis days | 0.637 |   | A gastrostomy would not fix this |
| Share of the gap: tube fell out | 0.3038 |   | Two days, 03/05 and 03/12. A bridle is meant to prevent this |
| Share of the gap: everything else | 0.0593 |   |   |
| Percent of goal delivered, dialysis days | 0.7208 |   | 7 days |
| Percent of goal delivered, all other days with the tube in | 0.9697 |   | 6 days. The nose tube delivers goal when dialysis is out of the way |
| 4. Acid-base and lactate |   |   |   |
| Anion gap before dialysis, 03/02 | 13 | mmol/L | Na minus Cl minus HCO3 |
| Anion gap before dialysis, 03/16 | 19 | mmol/L | Corrected for albumin 2.5 this is about 23 |
| Lactate rise, 02/27 to 03/17 | 2.8 | mmol/L | 1.4 to 4.2 |
| Share of the anion gap rise explained by lactate | 0.4667 |   | Approximate, because the dates do not match exactly. About half. The remainder is probably retained acids, so bicarbonate is supplemented and followed |
| Expected pCO2 for HCO3 17 (Winter) | 33.5 | mmHg | Measured 31: he is breathing hard to compensate, which explains RR 25 and minute ventilation 11 to 13 L/min |
| Linezolid day on 03/18 | 39 | days | Labeled safety experience is up to 28 days |
| Linezolid day on 03/27 if it finishes as proposed | 48 | days |   |
| 5. Platelets and the HIT diagnosis |   |   |   |
| Platelet slope, 03/02 to 03/17 | -2.5887 | K/uL per day | Still falling 3 weeks after the last heparin. HIT platelets recover once heparin stops |
| Projected platelets, morning of 03/20 | 50.7163 | K/uL | Straight-line. Gastrostomy threshold is 50 |
| Projected platelets, 03/27, linezolid continued | 32.5957 | K/uL | Straight-line |
| Projected Hgb, 03/27, linezolid continued | 6.8571 | g/dL | Straight-line, before transfusion |
| 4Ts: magnitude of fall (271 to 107 = 61%) | 2 | points | Over 50%, lowest value 20 or above |
| 4Ts: timing | 1 | points | Callowhill scored 2, counting from the 02/14 restart. He had been on heparin since 01/18, with only an 18 h break. Platelets rose to 274 on it and fell from about day 27 of the infusion: later than day 10 |
| 4Ts: thrombosis | 0 | points | Duplex 02/25 negative |
| 4Ts: other cause | 0 | points | Callowhill scored 1. Linezolid began 02/08; the fall began about linezolid day 10 and has continued |
| 4Ts score, rescored | 3 | points | 0 to 3 is low probability. Callowhill scored 5 |
| PF4 ELISA optical density | 0.58 |   | Weak positive (cutoff 0.40). Inhibition 42% did not reach the 50% that supports heparin dependence |
| Serotonin release, highest of three | 0.04 |   | NEGATIVE. Reported 03/03, faxed to us 03/04, last page of the packet |
| 6. Doses |   |   |   |
| Argatroban now: 0.8 mcg/kg/min at 84 kg | 96.768 | mg/day | Of each 250 mg bag |
| Argatroban wasted per bag | 0.6129 |   | 24 h expiry |
| Argatroban hold as proposed | 30 | hours | 02:00 Friday to 08:00 Saturday, mechanical mitral valve with AF and left atrial contrast |
| Daptomycin 8 mg/kg | 648.8 | mg | Order 650 mg |
| Heparin start 12 units/kg/h | 973.2 | units/h | Order 950 units/h (9.5 mL/h of 100 units/mL), no bolus |
| Warfarin start: home 5 mg less 40% for amiodarone | 3 | mg | Order 3 mg nightly |

**Sheet: Trends**

- Trends behind the recommendation
- Charts read from the Data sheets.

(5 charts on this sheet)

**Sheet: Data\_labs**

| Trend data: blood counts, chemistry, lactate, January 18 to March 17 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Callowhill packet p. 007 and Kealoha\_labs\_LTACH.xlsx. Days are calculated. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Platelets | Hgb | WBC | Source | Linezolid day (from 02/08) | Days since heparin stopped (02/24) | Date | HCO3 | BUN | Creat | Na | Cl | Anion gap | AG corrected for albumin 2.5 | Gas date |
| 2026-01-18 | 221 | 13.4 | 9.1 | Callowhill |   |   | 2026-02-27 | 24 | 38 | 3.2 | 138 | 103 | 11 | 14.75 | 2026-02-27 |
| 2026-01-19 | 217 | 13.1 | 8.8 | Callowhill |   |   | 2026-03-02 | 22 | 71 | 5.4 | 139 | 104 | 13 | 16.75 | 2026-03-05 |
| 2026-01-20 | 212 | 12.8 | 8.4 | Callowhill |   |   | 2026-03-04 | 22 | 64 | 5 | 138 | 103 | 13 | 16.75 | 2026-03-09 |
| 2026-01-21 | 124 | 8.9 | 15.2 | Callowhill |   |   | 2026-03-06 | 21 | 60 | 4.6 | 138 | 104 | 13 | 16.75 | 2026-03-14 |
| 2026-01-22 | 109 | 8.4 | 17 | Callowhill |   |   | 2026-03-09 | 20 | 67 | 4.4 | 139 | 104 | 15 | 18.75 | 2026-03-15 |
| 2026-01-23 | 98 | 8.1 | 16.4 | Callowhill |   |   | 2026-03-11 | 19 | 57 | 3.7 | 138 | 103 | 16 | 19.75 | 2026-03-17 |
| 2026-01-24 | 101 | 8.3 | 15.1 | Callowhill |   |   | 2026-03-13 | 18 | 55 | 3.2 | 139 | 103 | 18 | 21.75 |   |
| 2026-01-26 | 142 | 8.6 | 13.8 | Callowhill |   |   | 2026-03-14 | 20 | 39 | 2.4 | 139 | 104 | 15 | 18.75 |   |
| 2026-01-28 | 186 | 8.8 | 12.6 | Callowhill |   |   | 2026-03-15 | 18 | 50 | 2.7 | 138 | 103 | 17 | 20.75 |   |
| 2026-01-30 | 218 | 8.7 | 11.9 | Callowhill |   |   | 2026-03-16 | 17 | 60 | 2.8 | 139 | 103 | 19 | 22.75 |   |
| 2026-02-02 | 247 | 8.9 | 11.1 | Callowhill |   |   | 2026-03-17 | 18 | 41 | 2.2 | 139 | 104 | 17 | 20.75 |   |
| 2026-02-04 | 262 | 9 | 12.8 | Callowhill |   |   |   |   |   |   |   |   |   |   |   |
| 2026-02-06 | 269 | 8.8 | 16.9 | Callowhill |   |   |   |   |   |   |   |   |   |   |   |
| 2026-02-08 | 271 | 8.5 | 14.2 | Callowhill | 1 |   |   |   |   |   |   |   |   |   |   |
| 2026-02-10 | 274 | 8.9 | 12 | Callowhill | 3 |   |   |   |   |   |   |   |   |   |   |
| 2026-02-12 | 268 | 9.1 | 11.1 | Callowhill | 5 |   |   |   |   |   |   |   |   |   |   |
| 2026-02-14 | 263 | 9.3 | 10.8 | Callowhill | 7 |   |   |   |   |   |   |   |   |   |   |
| 2026-02-16 | 259 | 9.2 | 11.4 | Callowhill | 9 |   |   |   |   |   |   |   |   |   |   |
| 2026-02-18 | 231 | 9.4 | 10.2 | Callowhill | 11 |   |   |   |   |   |   |   |   |   |   |
| 2026-02-20 | 194 | 9.5 | 9.6 | Callowhill | 13 |   |   |   |   |   |   |   |   |   |   |
| 2026-02-22 | 151 | 9.6 | 9 | Callowhill | 15 |   |   |   |   |   |   |   |   |   |   |
| 2026-02-24 | 118 | 9.5 | 8.7 | Callowhill | 17 |   |   |   |   |   |   |   |   |   |   |
| 2026-02-26 | 107 | 9.4 | 8.4 | Callowhill | 19 | 2 |   |   |   |   |   |   |   |   |   |
| 2026-02-27 | 104 | 9.4 | 8.2 | LTACH | 20 | 3 |   |   |   |   |   |   |   |   |   |
| 2026-03-02 | 97 | 9.2 | 7.8 | LTACH | 23 | 6 |   |   |   |   |   |   |   |   |   |
| 2026-03-04 | 92 | 9.1 | 7.4 | LTACH | 25 | 8 |   |   |   |   |   |   |   |   |   |
| 2026-03-06 | 88 | 8.9 | 7.1 | LTACH | 27 | 10 |   |   |   |   |   |   |   |   |   |
| 2026-03-09 | 79 | 8.7 | 6.3 | LTACH | 30 | 13 |   |   |   |   |   |   |   |   |   |
| 2026-03-11 | 74 | 8.4 | 5.7 | LTACH | 32 | 15 |   |   |   |   |   |   |   |   |   |
| 2026-03-13 | 68 | 8.2 | 5.1 | LTACH | 34 | 17 |   |   |   |   |   |   |   |   |   |
| 2026-03-16 | 61 | 7.9 | 4.5 | LTACH | 37 | 20 |   |   |   |   |   |   |   |   |   |
| 2026-03-17 | 59 | 7.8 | 4.3 | LTACH | 38 | 21 |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Data\_urine\_dialysis**

| Trend data: urine, weight and dialysis runs |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Kealoha\_flowsheets.xlsx (IO\_vitals, Weights, HD\_runs). 02/27 is a half day. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Urine day | Urine night | Urine 24 h mL | Weight kg | Run date | Minutes | Pre kg | Post kg | Net loss kg | SBP pre | SBP lowest | Action taken | Blood flow |
| 2026-02-27 |   | 70 | 70 | 86.4 | 2026-03-02 | 210 | 85.9 | 83.6 | 2.3 | 124 | 96 | none | 300 |
| 2026-02-28 | 80 | 80 | 160 | 86.1 | 2026-03-04 | 210 | 84.9 | 82.8 | 2.1 | 118 | 92 | none | 300 |
| 2026-03-01 | 100 | 90 | 190 | 86 | 2026-03-06 | 210 | 84 | 82 | 2 | 116 | 84 | saline 200 mL, UF off 20 min | 300 |
| 2026-03-02 | 110 | 100 | 210 |   | 2026-03-09 | 210 | 83.5 | 81.9 | 1.6 | 112 | 78 | saline 250 mL, UF off | 250 |
| 2026-03-03 | 150 | 130 | 280 | 84.2 | 2026-03-11 | 200 | 82.6 | 81.3 | 1.3 | 114 | 80 | saline 200 mL, UF off | 250 |
| 2026-03-04 | 160 | 150 | 310 |   | 2026-03-13 | 165 | 82.1 | 81 | 1.1 | 110 | 74 | saline 500 mL, ended 45 min early | 250 |
| 2026-03-05 | 200 | 190 | 390 | 83.3 | 2026-03-16 | 170 | 82 | 80.9 | 1.1 | 112 | 76 | saline 250 mL, ended 40 min early | 250 |
| 2026-03-06 | 220 | 210 | 430 |   |   |   |   |   |   |   |   |   |   |
| 2026-03-07 | 280 | 260 | 540 | 82.6 |   |   |   |   |   |   |   |   |   |
| 2026-03-08 | 320 | 290 | 610 | 83.1 |   |   |   |   |   |   |   |   |   |
| 2026-03-09 | 340 | 310 | 650 |   |   |   |   |   |   |   |   |   |   |
| 2026-03-10 | 410 | 370 | 780 | 82.2 |   |   |   |   |   |   |   |   |   |
| 2026-03-11 | 430 | 400 | 830 |   |   |   |   |   |   |   |   |   |   |
| 2026-03-12 | 510 | 470 | 980 | 81.6 |   |   |   |   |   |   |   |   |   |
| 2026-03-13 | 530 | 490 | 1020 |   |   |   |   |   |   |   |   |   |   |
| 2026-03-14 | 660 | 600 | 1260 | 81.4 |   |   |   |   |   |   |   |   |   |
| 2026-03-15 | 750 | 700 | 1450 | 81.7 |   |   |   |   |   |   |   |   |   |
| 2026-03-16 | 730 | 670 | 1400 |   |   |   |   |   |   |   |   |   |   |

**Sheet: Data\_feeding\_trach**

| Trend data: tube feeding delivered and trach collar hours |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Kealoha\_flowsheets.xlsx (Tube\_feeding, RT\_trach\_collar). Goal 1,430 mL/day from 03/02. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Delivered mL | Goal mL | Shortfall mL | Day type | Reason held | Trial date | Start | Stop | Hours | Date | Hours, dialysis day | Hours, other day | Total hours |
| 2026-03-02 | 1105 | 1430 | 325 | Dialysis | HD: held for hypotension and recovery | 2026-02-28 | 08:20 | 10:20 | 2 | 2026-02-28 |   | 2 | 2 |
| 2026-03-03 | 1332 | 1430 | 98 | Other | bath/therapy | 2026-03-01 | 08:00 | 09:30 | 1.5 | 2026-03-01 |   | 2.5 | 2.5 |
| 2026-03-04 | 1072 | 1430 | 358 | Dialysis | HD: held for hypotension and recovery | 2026-03-01 | 12:00 | 13:00 | 1 | 2026-03-02 | 1 |   | 1 |
| 2026-03-05 | 845 | 1430 | 585 | Tube out | NG out 04:10, replaced and x-ray confirmed | 2026-03-02 | 08:15 | 09:15 | 1 | 2026-03-03 |   | 4 | 4 |
| 2026-03-06 | 1040 | 1430 | 390 | Dialysis | HD: held for hypotension and recovery | 2026-03-03 | 08:10 | 10:40 | 2.5 | 2026-03-04 | 1.5 |   | 1.5 |
| 2026-03-07 | 1430 | 1430 | 0 | Other |   | 2026-03-03 | 13:10 | 14:40 | 1.5 | 2026-03-05 |   | 5.5 | 5.5 |
| 2026-03-08 | 1365 | 1430 | 65 | Other | bath | 2026-03-04 | 08:20 | 09:50 | 1.5 | 2026-03-06 | 2 |   | 2 |
| 2026-03-09 | 1040 | 1430 | 390 | Dialysis | HD: held for hypotension and recovery | 2026-03-05 | 08:00 | 11:00 | 3 | 2026-03-07 |   | 6.5 | 6.5 |
| 2026-03-10 | 1365 | 1430 | 65 | Other | residual check | 2026-03-05 | 13:00 | 15:30 | 2.5 | 2026-03-08 |   | 7.5 | 7.5 |
| 2026-03-11 | 1008 | 1430 | 422 | Dialysis | HD: held for hypotension and recovery | 2026-03-06 | 09:15 | 11:15 | 2 | 2026-03-09 | 2.5 |   | 2.5 |
| 2026-03-12 | 682 | 1430 | 748 | Tube out | NG out overnight, two attempts to replace, small nosebleed | 2026-03-07 | 08:00 | 12:00 | 4 | 2026-03-10 |   | 8.5 | 8.5 |
| 2026-03-13 | 975 | 1430 | 455 | Dialysis | HD: held for hypotension and recovery | 2026-03-07 | 14:00 | 16:30 | 2.5 | 2026-03-11 | 2.5 |   | 2.5 |
| 2026-03-14 | 1430 | 1430 | 0 | Other |   | 2026-03-08 | 08:10 | 12:40 | 4.5 | 2026-03-12 |   | 9 | 9 |
| 2026-03-15 | 1398 | 1430 | 32 | Other | bath | 2026-03-08 | 14:40 | 17:40 | 3 | 2026-03-13 | 3 |   | 3 |
| 2026-03-16 | 975 | 1430 | 455 | Dialysis | HD: held for hypotension and recovery | 2026-03-09 | 10:15 | 11:45 | 1.5 | 2026-03-14 |   | 10 | 10 |
|   |   |   |   |   |   | 2026-03-09 | 16:45 | 17:45 | 1 | 2026-03-15 |   | 11.5 | 11.5 |
|   |   |   |   |   |   | 2026-03-10 | 08:00 | 13:00 | 5 | 2026-03-16 | 3 |   | 3 |
|   |   |   |   |   |   | 2026-03-10 | 15:15 | 18:45 | 3.5 |   |   |   |   |
|   |   |   |   |   |   | 2026-03-11 | 08:45 | 11:15 | 2.5 |   |   |   |   |
|   |   |   |   |   |   | 2026-03-12 | 08:00 | 13:30 | 5.5 |   |   |   |   |
|   |   |   |   |   |   | 2026-03-12 | 15:45 | 19:15 | 3.5 |   |   |   |   |
|   |   |   |   |   |   | 2026-03-13 | 09:15 | 11:15 | 2 |   |   |   |   |
|   |   |   |   |   |   | 2026-03-13 | 16:30 | 17:30 | 1 |   |   |   |   |
|   |   |   |   |   |   | 2026-03-14 | 08:10 | 14:10 | 6 |   |   |   |   |
|   |   |   |   |   |   | 2026-03-14 | 16:10 | 20:10 | 4 |   |   |   |   |
|   |   |   |   |   |   | 2026-03-15 | 08:00 | 15:30 | 7.5 |   |   |   |   |
|   |   |   |   |   |   | 2026-03-15 | 17:30 | 21:30 | 4 |   |   |   |   |
|   |   |   |   |   |   | 2026-03-16 | 09:30 | 11:15 | 1.75 |   |   |   |   |
|   |   |   |   |   |   | 2026-03-16 | 16:15 | 17:30 | 1.25 |   |   |   |   |

… (2 more sheets in the original file: Evidence, Rates)

## Kealoha\_memo\_to\_CMO.docx

[Open the file](output/Kealoha_memo_to_CMO.docx) · Word document, 138 KB

**To:** Regina Evans, MD, Chief Medical Officer **From:** Chidi Green, CRNP, AGACNP-BC **Date:** March 18, 2026  
**For:** Care conference, Thursday March 19, 10:00. Chart data through March 17, 07:05.

#### 1. Recommendation

**Tell Jim Franklin no for Friday, for both procedures.** Mr. Kealoha’s kidneys are recovering enough to pause dialysis. The gastrostomy would pass a needle through the area that carries the blood supply to his chest flap. His final HIT test was negative, so he can leave argatroban now, but for heparin and warfarin, not apixaban. The falling blood counts, and about half of the acidosis, are best explained by linezolid, which should stop tonight.

| **Decision**              | **Proposed**                                | **Do this instead**                                                                                               | **Deciding fact**                                                                   |
|---------------------------|---------------------------------------------|-------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------|
| **Linezolid**             | Finish 3/27                                 | **Stop tonight** (hold the 22:00 dose). Daptomycin 650 mg IV every 48 h, 3/19 to 3/27                             | Day 39. Lactate 1.4 to 4.2. All three cell lines falling. New numbness in both feet |
| **Dialysis and catheter** | Tunneled line Friday; dialysis Mon/Wed/Fri  | **No tunneled line. Pause dialysis.** Remove the temporary line Monday 3/23 if he meets the criteria in section 8 | 24-hour creatinine clearance is **24 mL/min**. The lab did not calculate it         |
| **Gastrostomy**           | Friday, same trip                           | **No.** Do not hold 4/3 either. Bridle the nose tube 3/19; repeat swallow study 3/25                              | Omental flap pedicle lies in front of the stomach (op report 2/14)                  |
| **Anticoagulation**       | Argatroban until platelets 150, or apixaban | **Heparin infusion plus warfarin 3 mg, both starting 3/19.** INR goal 3.0 (2.5 to 3.5). No apixaban               | Serotonin release assay negative; mechanical mitral valve                           |

**Cost, March 19 to April 1:** \$18,631 against \$29,690 as proposed, a saving of \$11,059. If the riskiest assumption fails and dialysis resumes on 3/23, mine costs \$21,366, or \$25,806 counting a tunneled line trip on 4/3.

**Three things need you before or at the conference:**

1.  Linezolid should not wait for Thursday. If you agree, I need the hospitalist to hold tonight’s dose.

2.  Jim needs his answer by noon Thursday.

3.  We have no valid consent. Ms. Romero consented by phone on 3/16, but Mr. Kealoha was found to have capacity on 3/14. The decision is his. He said: “If the kidneys are coming back I want to know that before anybody puts in something new.”

#### 2. One drug connects most of these problems

(picture)

Lactate in mmol/L, creatinine in mg/dL. Data and formulas are in the workbook.

He has taken linezolid since 2/8, with impaired kidneys throughout, which raises the risk of toxicity. The label’s safety experience ends at 28 days. Since 2/27 platelets have gone from 104 to 59, white cells from 8.2 to 4.3 and hemoglobin from 9.4 to 7.8. The reticulocyte count is 0.4% and the smear and hemolysis tests are clean, so the marrow is not producing. Lactate has tripled while he is warm, with a MAP of 74 to 80 and CRP down from 88 to 21. It was 3.9 on 3/15, two days after his last dialysis, so low flow on dialysis does not explain it. Each of these has been charted separately as HIT, critical illness, low flow or kidney failure.

#### 3. Tunneled catheter and continued dialysis

| **Indication**        | A tunneled line is right if he needs dialysis for weeks more. The evidence says he probably does not. Clearance is 24 mL/min (21 per 1.73 m²); the usual rule is to stop above 20 and continue below 12. Urine rose from 160 to about 1,400 mL/day without diuretics. Pre-dialysis creatinine fell from 5.4 to 2.8 while runs got shorter. Potassium is 4.3, with no edema and a clear film. |
|-----------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Contraindications** | None absolute. A line alone would be safe at his platelet count, and would not need the 30 h argatroban hold; the gastrostomy drives that. Against it: a prosthetic valve that any long-term line could infect, and recovering kidneys.                                                                                                                                                      |
| **Risks of going on** | Systolic pressure fell below 90 in five of seven runs, every one since 3/6, despite midodrine. The target weight of 80 kg was set 2/28 and never revised. Low pressure can re-injure the kidneys. He manages 3 h of trach collar on recent dialysis days and 9 h on other days, and he missed three therapy sessions after dialysis.                                                         |
| **Risks of stopping** | Potassium, acid or fluid may build up, and he may need a new line. BUN will rise to about 80 (rough estimate). That number alone is not a reason to restart.                                                                                                                                                                                                                                 |
| **Alternatives**      | \(a\) Dialysis only when a trigger is met, through the present line until 3/23: **recommended.** (b) New temporary line at a fresh site if dialysis resumes. (c) Tunneled line on 4/3 if he still needs it then.                                                                                                                                                                             |
| **Cost and benefit**  | The line and its trip cost \$4,440, and six treatments cost \$2,790. They treat a need he may no longer have. Being on dialysis also blocks rehab: no outpatient chair is open before mid-April.                                                                                                                                                                                             |

**Where I disagree with Elijah.** He calls this “non-concentrating output.” Urine creatinine is 23 times the serum level, so the kidneys are concentrating. He reads the bicarbonate of 17 as failing clearance. Lactate explains about half of the rise in anion gap, and dialysis will not fix that half. He says taking the line out later loses little. It would cost him a procedure, an ambulance trip, a gap in anticoagulation, and more weeks labeled dialysis dependent. **He is right** that a three-week-old temporary line in a man with a mechanical valve has to go. I want it out on Monday, not replaced. He is also right that some of the acid is renal, so I would give oral bicarbonate and repeat the clearance before removing the line. If he will not agree to a pause, the fallback I could accept is dialysis through the present line with no fluid removal, and no tunneled line until the repeat clearance is back.

#### 4. Gastrostomy

[TABLE]

**Where I disagree with Jim and Jessica.** Jim looked for a reason not to add it and found none because our own H&P says “no prior abdominal surgery.” That is our error. The operative report is page 5 of the Callowhill packet. Jessica’s four-to-six-week rule is sound in general, but the gap she wants to close is mostly a dialysis gap.

#### 5. Anticoagulation

| **Indication**        | Lifelong and absolute: mechanical mitral valve, AF, severely dilated left atrium with slow flow on echo.                                                                                                                                                                                                                                                                                                                                                                                             |
|-----------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Is it HIT?**        | **Almost certainly not.** The serotonin release assay was negative at every heparin level. It was faxed to us 3/4 and nobody acted on it. The ELISA was weakly positive (0.58). Platelets kept falling for three weeks after heparin stopped. I score the 4Ts at 3 (low), not 5: he had been on heparin since January, and linezolid is a clear other cause. The best counterargument is that the fall slowed after heparin stopped. The assay was run on blood from that same day and outweighs it. |
| **Contraindications** | Apixaban: mechanical valve. Enoxaparin and fondaparinux: clearance too low and unstable. Heparin: HIT, if I am wrong.                                                                                                                                                                                                                                                                                                                                                                                |
| **Risks**             | Bleeding with platelets at 59, though he already carries that risk on argatroban. HIT recurrence, so platelets are checked daily. Warfarin runs high with amiodarone and poor intake, so he starts at 3 mg, not his home 5 mg.                                                                                                                                                                                                                                                                       |
| **Alternatives**      | \(a\) Heparin to warfarin: **recommended.** (b) Argatroban to warfarin: safe if you are not ready to drop the HIT label, but \$188 a day, and it falsely raises the INR. Warfarin could still start now. (c) Waiting for platelets of 150: no reason to without HIT.                                                                                                                                                                                                                                 |
| **Cost and benefit**  | \$386 against \$2,444. The larger benefit is discharge: both rehab facilities refuse a continuous infusion and want a stable INR.                                                                                                                                                                                                                                                                                                                                                                    |

**Where I disagree with Latoya.** Apixaban covers the AF but not the valve. A trial of apixaban in mechanical aortic valves (PROACT Xa) was stopped for excess clots, and dabigatran failed the same way (RE-ALIGN). A mitral valve with AF carries a higher clot risk. Her request would save \$2,237 on the proposed plan but is not safe for him. **She is right** that argatroban is wasteful: 61% of each bag is thrown away.

#### 6. Linezolid and his other drugs

**Finish the six weeks, with daptomycin.** The indication stands: the last bone margin on 2/14 still grew rare MRSA. Latoya’s three objections do not hold. The tracheal aspirate is colonization, not pneumonia (few white cells, no fever, clear film, less oxygen), so inactivation by surfactant does not matter. The statin can pause for nine days. The added cost is \$293 for the course. Daptomycin can injure muscle, so CK is followed (baseline 61). I agree with her on avoiding vancomycin. Ceftaroline is the backup (he has tolerated cefazolin and cefepime), but it is given at least twice daily, which rehab will not take. Trimethoprim-sulfamethoxazole would raise the INR and potassium. Callowhill ID should confirm the switch, but the first dose should not wait for the call.

- **Atorvastatin 80 mg:** hold 3/19 to 3/27, restart 3/28.

- **Metoprolol 25 mg BID:** give every dose. The morning dose was held on all seven dialysis days, in a man with AF. **Midodrine:** stop.

- **Aspirin 81 mg:** continue for the new grafts; hold if platelets fall below 50. **Pantoprazole:** continue.

- **Amiodarone 200 mg:** no change now. Any change will shift the warfarin dose.

- **Thiamine 100 mg daily per tube:** start. Dialysis depletes it, and deficiency also raises lactate.

- **Red cells:** one unit 3/19 if hemoglobin is still under 8, given his recent NSTEMI. I costed this in both plans.

#### 7. Cost

| **Direct cost, 3/19 to 4/1**            | **As proposed** | **Recommended** | **If dialysis resumes 3/23** |
|-----------------------------------------|-----------------|-----------------|------------------------------|
| **Bed days (same in all)**              | \$16,310        | \$16,310        | \$16,310                     |
| **Procedures, ambulance, escort**       | \$6,825         | \$0             | \$0                          |
| **Dialysis and temporary line**         | \$2,790         | \$64            | \$2,799                      |
| **Anticoagulation**                     | \$2,444         | \$386           | \$386                        |
| **Antibiotic**                          | \$227           | \$520           | \$520                        |
| **Labs, feeding tube, red cells, FEES** | \$1,094         | \$1,351         | \$1,351                      |
| **Total**                               | **\$29,690**    | **\$18,631**    | **\$21,366**                 |

We are paid one amount for the stay, so these are real savings. I claim none from faster weaning. If HIT recurs instead, mine costs \$20,719. If both fail, with the 4/3 trip, it costs \$27,894, still less than the proposed plan. If he also has to return to acute care, it costs \$37,594, which is **\$7,904 more** than the proposed plan. The case for this plan is clinical; the money only agrees with it.

#### 8. Dated plan, March 19 to April 1

| **Date**                | **What happens**                                                                                                                                                                                                                                                                                                                                                | **Who**                                                         |
|-------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------|
| **Wed 3/18, tonight**   | Hold linezolid 22:00. Put Friday’s dialysis and IR orders on hold until the conference.                                                                                                                                                                                                                                                                         | Hospitalist; Dr. Evans to approve                               |
| **Thu 3/19, morning**   | 06:00 CBC, BMP, gas and lactate, CK, B12, type and screen. 10:00 conference; he decides for himself. **By noon:** no-go to Callowhill. File the release assay; correct the heparin allergy and the surgical history. First daptomycin dose after the conference. Phone Callowhill ID.                                                                           | Dr. Evans (conference, IR call); hospitalist; C. Green          |
| **Thu 3/19, afternoon** | 14:00 argatroban off. 15:00 bridle the tube he has; do not pass a new one. **16:00 heparin 950 units/h (12 units/kg/h), no bolus.** Anti-Xa at 22:00, then every 6 h until in range twice, then daily. Goal 0.3 to 0.7; stay at 0.3 to 0.5 until platelets pass 100. 18:00 warfarin 3 mg, then nightly by INR. Bedside vision and color check.                  | Dr. Kim (heparin, warfarin); nursing; C. Green (bridle, vision) |
| **Fri 3/20**            | No dialysis. Start 24 h urine at 06:00 for creatinine **and urea nitrogen**; BMP at both ends. It goes to the lab Saturday; we need the result by 09:00 Monday. Begin daily CBC, BMP and INR in one 06:00 draw, before daptomycin, which can falsely raise the INR. Midline is four weeks old: inspect, and replace with another midline if needed, not a PICC. | Nursing; C. Green                                               |
| **3/21 to 3/22**        | Daptomycin 3/21. Therapy and trach collar daily, now that dialysis days are free. Daily weight. If bicarbonate is under 18: sodium bicarbonate 1,300 mg per tube three times daily.                                                                                                                                                                             | Hospitalist; RT; PT/OT                                          |
| **Mon 3/23**            | **09:00 dialysis decision.** If criteria are met: heparin off 2 h, temporary line out lying flat, pressure at least 10 min, heparin back on 1 h after bleeding stops. Daptomycin; CK. If clearance is 30 or above, daptomycin goes to every 24 h.                                                                                                               | Dr. Howell and C. Green; Dr. Kim                                |
| **Tue 3/24**            | If the line is out, stop the dialysis chair search and send both rehab facilities the update.                                                                                                                                                                                                                                                                   | Case management                                                 |
| **Wed 3/25**            | Repeat swallow study. If passed, start the diet SLP advises and cut tube feeds as intake allows.                                                                                                                                                                                                                                                                | SLP; J. Fowler, RD                                              |
| **Fri 3/27**            | Last daptomycin dose. CRP and wound check; ID confirms the stop. Atorvastatin back 3/28.                                                                                                                                                                                                                                                                        | Hospitalist; wound care                                         |
| **3/28 to 3/30**        | Stop heparin once INR is 2.5 or above on two checks 24 h apart **and** he has had five days of overlap. Rehab referral 3/30.                                                                                                                                                                                                                                    | Dr. Kim; case management                                        |
| **Wed 4/1**             | Review: counts, lactate, feet, clearance, feeding route, rehab date.                                                                                                                                                                                                                                                                                            | C. Green; hospitalist                                           |

##### What would change the plan

| **Watch**                 | **Result**                                                                                                                                                                                                                                                                | **What we do**                                                                                                                                       |
|---------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Line out 3/23**         | **All of:** repeat clearance 20 or above; potassium under 5.5; bicarbonate 16 or above; urine 1,000 mL/day or more; creatinine up no more than 0.3 in 24 h; no fluid overload                                                                                             | Remove the line. If clearance is 12 to 20, recheck in 48 h and decide by 3/25. Under 12: resume dialysis                                             |
| **Resume dialysis**       | **Any of:** potassium 6.0, or 5.5 and not responding to treatment; pH under 7.25 or bicarbonate under 15 with lactate falling (if lactate is rising, see below); urine under 500 mL/day; uremic symptoms; overload despite furosemide 80 mg IV (give if 2 kg above 81 kg) | Call Dr. Howell the same day. New temporary line if over four weeks old. Target weight about 82 kg, minimal fluid removal. Ask IR for 4/3, line only |
| **Platelets, fast fall**  | Down 30% or more within three days, or any new clot                                                                                                                                                                                                                       | Stop heparin and warfarin, reverse warfarin with vitamin K, restart argatroban at 0.8 mcg/kg/min, repeat ELISA and release assay                     |
| **Platelets, low**        | Below 50                                                                                                                                                                                                                                                                  | Hold aspirin                                                                                                                                         |
|                           | Below 30                                                                                                                                                                                                                                                                  | Stop the anticoagulant; call hematology and cardiology the same day                                                                                  |
|                           | Not rising by 3/30                                                                                                                                                                                                                                                        | Hematology for a marrow work-up                                                                                                                      |
| **INR**                   | Above 4.0                                                                                                                                                                                                                                                                 | Hold one dose, restart lower                                                                                                                         |
|                           | Under 2.0 on 3/25                                                                                                                                                                                                                                                         | Raise warfarin to 4 mg                                                                                                                               |
| **Stroke or valve signs** | New weakness, speech or vision change, muffled valve click                                                                                                                                                                                                                | Emergency transfer, CT head, echo                                                                                                                    |
| **Swallow study**         | Not safe to eat on 3/25                                                                                                                                                                                                                                                   | Keep the bridled tube and repeat in two weeks. Plan CT and joint review only if he will need a tube beyond mid-April                                 |
| **Lactate**               | 5 or above, or not below 4.2 by 3/23                                                                                                                                                                                                                                      | Linezolid is not the whole answer: echo, cultures, abdominal exam and CT                                                                             |
| **Bleeding**              | Hemoglobin down 1 g/dL in a day, or visible bleeding                                                                                                                                                                                                                      | Stop heparin, transfuse, find the source                                                                                                             |
| **CK or cough**           | CK over 1,000, muscle pain, or new infiltrate or fever                                                                                                                                                                                                                    | Stop daptomycin; ceftaroline, dose by clearance; call ID                                                                                             |

#### 9. Assumptions and what I am less sure of

- **Riskiest assumption: his kidneys hold without dialysis.** One 24 h collection supports it. Creatinine clearance overstates true function, which is why I want a second test with urea before the line comes out.

- **Wednesday’s dialysis.** I have assumed it ran as ordered. Nothing after 07:05 on 3/17 is in the extract. If it did not run, he is simply two days further into the trial.

- **Linezolid** is the best single explanation, not a proven one. Counts may dip for several more days and take two to three weeks to recover. The numbness may not fully reverse.

- **Clot risk from the 30 h hold** is small in absolute terms. I object because it buys nothing, not because it is likely to cause a stroke.

- **Published evidence is cited from memory.** I had no literature access. Please have pharmacy verify the Evidence tab before you quote it.

- **Two findings reached us in writing and were missed:** the release assay (3/4) and the operative report (2/27). I suggest a safety event report. What Mr. Kealoha and his daughter are told about this is your call.

## Kealoha\_patient\_and\_family\_page.docx

[Open the file](output/Kealoha_patient_and_family_page.docx) · Word document, 37 KB

For Frank Kealoha and his daughter, Janice Romero. Please read before our meeting on Thursday, March 19, at 10:00.

**We recommend that you do not have the two procedures planned for Friday.** Mr. Kealoha, your kidneys are getting better. This is our advice. The choice is yours.

#### What we recommend

- **Take a break from dialysis.** You now make about a quart and a half of urine a day. A test shows your kidneys are cleaning your blood again. If you do well through Monday, the neck line comes out and no new one goes in.

- **No stomach tube now.** In February, surgeons moved tissue from your belly to cover your heart. Its blood supply runs in front of your stomach, where the tube would go. A small clip can hold your nose tube in place instead. We plan a new swallow test around March 25.

- **Change your antibiotic.** The one you take now, linezolid, is probably lowering your blood counts, making your feet tingle, and making you breathe fast. A different one, daptomycin, would finish your treatment on March 27.

- **Change your blood thinner.** Your heart valve always needs one. A final test shows you very likely never had the heparin reaction we were treating. You would get heparin by IV, then go back to warfarin, which you took at home. Rehab will accept you on warfarin, but not on an IV blood thinner.

#### What could go wrong

- **Your kidneys may not keep up.** Then dialysis starts again, and you may need a new line. We will check your blood every day.

- **Bleeding or a clot.** Blood thinners can cause bleeding, and your blood counts are low. You may need a blood transfusion.

- **The heparin reaction could turn out to be real.** If your counts drop fast, we switch back the same day.

- **Side effects.** The new antibiotic can make muscles sore. The nose clip can cause a nosebleed. The tingling may be slow to fade, and may not go away fully.

#### What we need from you

- **Your own decision, Mr. Kealoha.** Janice said yes by phone on Monday, but you are able to decide for yourself, so we need to hear it from you. You can say no, or change your mind, at any time.

- **Tell us right away** about bleeding, black stools, chest pain, trouble breathing, fever, sore muscles, blurry vision, trouble speaking, or new weakness.

- **Help us save all your urine** from 6 a.m. Friday to 6 a.m. Saturday. We use it to check your kidneys again.

- **No food or drink by mouth** yet, except ice chips with your speech therapist.

#### Two things you asked about

- **Janice: will he be able to eat?** His swallowing is getting stronger. The March 25 test will tell us if he can start. We know the nose tube is hard to look at. We hope it is for a short time.

- **The First Communion on May 3.** We can’t promise it. This plan is meant to get you to rehab, and then home, as soon as it is safe.

**My questions for Thursday:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
