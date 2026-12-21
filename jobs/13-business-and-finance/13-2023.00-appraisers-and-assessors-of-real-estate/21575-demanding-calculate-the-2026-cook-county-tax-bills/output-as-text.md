# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TY2026\_Cook\_County\_Tax\_Workbook.xlsx

[Open the file](output/TY2026_Cook_County_Tax_Workbook.xlsx) · Excel workbook, 157 KB

**Sheet: Summary**

| Tax year 2026 Cook County real estate tax (payable 2027) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| All figures on this sheet are formulas. Blue = typed from a source file; black = formula. |   |   |   |   |   |   |   |   |
| Answer |   |   |   |   |   |   |   |   |
| Tax year 2026 total, to accrue at December 31, 2026 |   |   |   | 11,240,557.39 |   |   |   |   |
| Draft 2027 budget figure |   |   |   | 13352533 |   |   |   |   |
| Draft is too high by |   |   |   | 2,111,975.61 |   |   |   |   |
| Increase over the 2025 bills |   |   |   | 1,304,683.73 |   |   |   |   |
| Effect of a 3% higher state equalizer |   |   |   | 4729.88 |   |   |   |   |
| By entity |   |   |   |   |   |   |   |   |
| GL entity | Entity | 2026 tax to accrue | First installment, March 1, 2027 | Second installment, later in 2027 | Total paid in 2027 | Refund due (49th Street) | 2025 bills | Parcels |
| 110 | Calder Lakeshore Health System | 2,138,299.06 | 1,278,425.62 | 977228 | 2,255,653.69 | 117355 | 2,499,189.62 | 17 |
| 240 | Calder Lakeshore Medical Properties LLC | 6,727,871.82 | 3,011,444.42 | 3,716,427.40 | 6,727,871.82 | 0 | 5,475,353.47 | 15 |
| 255 | Calder Lakeshore Surgical Partners LLC | 1,173,371.08 | 627301 | 546070 | 1,173,371.08 | 0 | 1,140,547.44 | 6 |
| 310 | Prairie Crossing Supply LLC | 1,201,015.43 | 451431 | 749585 | 1,201,015.43 | 0 | 820783 | 4 |
|   | TOTAL | 11,240,557.39 | 5,368,601.85 | 5,989,310.17 | 11,357,912.02 | 117355 | 9,935,873.66 | 42 |
| Accrual = total paid in 2027 less the refund due. The March figure takes the 49th Street bill as the Treasurer will compute it; see Actions. |   |   |   |   |   |   |   |   |
| Accrual entry at December 31, 2026 (accounts from the Entities sheet of the register) |   |   |   |   |   |   |   |   |
| GL entity | Entity | Debit expense | Credit accrued tax | Amount |   |   |   |   |
| 110 | Calder Lakeshore Health System | 7420-110 | 2310-400 | 2,138,299.06 |   |   |   |   |
| 240 | Calder Lakeshore Medical Properties LLC | 7420-240 | 2310-400 | 6,727,871.82 |   |   |   |   |
| 255 | Calder Lakeshore Surgical Partners LLC | 7420-255 | 2310-400 | 1,173,371.08 |   |   |   |   |
| 310 | Prairie Crossing Supply LLC | 7420-310 | 2310-400 | 1,201,015.43 |   |   |   |   |
| This is the full 2026 liability. Reduce the entry by any 2026 tax already accrued during the year. |   |   |   |   |   |   |   |   |
| Rate by tax code |   |   |   |   |   |   |   |   |
| Tax code | Township | 2025 rate | 2026 rate | Change, % |   |   |   |   |
| 77001 | Chicago | 6.697 | 6.765 | 0.0102 |   |   |   |   |
| 77068 | Chicago | 6.697 | 6.765 | 0.0102 |   |   |   |   |
| 77095 | Chicago | 7.135 | 7.225 | 0.0126 |   |   |   |   |
| 72001 | Chicago | 6.697 | 6.765 | 0.0102 |   |   |   |   |
| 24031 | Niles | 8.488 | 8.627 | 0.0164 |   |   |   |   |
| 13014 | Bremen | 12.915 | 11.082 | -0.1419 |   |   |   |   |
| 13052 | Bremen | 12.915 | 11.082 | -0.1419 |   |   |   |   |
| 31027 | Proviso | 10.295 | 9.117 | -0.1144 |   |   |   |   |
| 31066 | Proviso | 10.295 | 9.117 | -0.1144 |   |   |   |   |
| All checks |   | OK |   |   |   |   |   |   |

**Sheet: Assumptions**

| Assumptions and inputs |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Change a blue cell and the whole workbook recalculates. |   |   |   |   |   |   |
| Item | Value |   |   |   |   | Source / reason |
| 2025 state equalizer (final) | 3.0187 |   |   |   |   | Clerk TY2025 rates |
| 2026 state equalizer used | 3.0187 |   |   |   |   | Not issued until 2027. Held at the final 2025 figure. It barely moves our total: see Sensitivity. |
| Equalizer test: increase | 0.03 |   |   |   |   | C. Little's question |
| Equalizer test: value | 3.1093 |   |   |   |   | Calculated |
| CPI for levy year 2026 | 0.027 |   |   |   |   | CPI-U, 12 months to December 2025. PTELL uses the calendar year before the levy year. |
| PTELL ceiling on CPI | 0.05 |   |   |   |   | PTELL: lesser of 5% or CPI |
| Extension increase allowed | 0.027 |   |   |   |   | Calculated |
| First installment, share of prior-year tax | 0.55 |   |   |   |   | 35 ILCS 200/21-30. The 2026 first installments in the bill export follow the same pattern. |
| SD 147½ limiting rate approved by voters Nov. 3 (%) | 5.0626 |   |   |   |   | Clerk, unofficial results: 5,384 yes, 4,471 no |
| 49th Street: exempt from | 2026-03-18 |   |   |   |   | IDOR certificate 26-16-0418 |
| 49th Street: taxable days in 2026 | 76 |   |   |   |   | Jan 1 to Mar 17 |
| MOB II: certificate of occupancy | 2026-08-03 |   |   |   |   | Village certificate, permit BP-24-00871 |
| MOB II: taxable days for the building | 151 |   |   |   |   | Aug 3 to Dec 31, both included |
| MOB II: substantial completion (test only) | 2026-07-17 |   |   |   |   | K. Nunez, Nov. 10 |
| Days in 2026 | 365 |   |   |   |   |   |
| Garage: 2025 and 2026 improvement AV, corrected | 2011760 |   |   |   |   | Certificate of error CE-2025-118263; same value entered on the 2026 roll |
| Apply Board of Review reduction to agency values? (1 = yes) | 1 |   |   |   |   | The south and west files are Assessor final. Clerk rates are set on Board-certified values. |
| Draft 2027 budget figure | 13352533 |   |   |   |   | C. Little, Nov. 13 |
| Draft budget growth allowance | 0.03 |   |   |   |   | C. Little, Nov. 13 |
| Board of Review reduction, last south and west reassessment (2023) |   |   |   |   |   |   |
| Area | AV 2022 (Board) | AV 2023 (Assessor final) | AV 2023 (Board certified) | Board / Assessor | Factor used | Note |
| Bremen | 1483754770 | 1999669500 | 1884888470 | 0.9426 | 0.9426 | Used for the part of an agency in this township |
| Proviso | 2065746390 | 2784024780 | 2584131800 | 0.9282 | 0.9282 | Used for the part of an agency in this township |
| Rich | 926207060 | 1248257500 | 1190712830 | 0.9539 | 0.9539 | Used for the part of an agency in this township |
| All 17 south &amp; west townships | 12021701170 | 16201753600 | 15210206280 | 0.9388 | 0.9388 | Used for every multi-township area in the south and west |
| Oakhaven TIF No. 2 (Cicero Avenue), ended 12/31/2025 |   |   |   |   |   |   |
| 2026 AV, Assessor final | 39127460 |   |   |   |   | TIF Districts sheet. The full value returns to the agencies in 2026. |
| Frozen base EAV | 26118402 |   |   |   |   | TIF Districts sheet |
| Recovered increment EAV | 85,215,914.22 |   |   |   |   | Left out of the PTELL limiting-rate denominator, like new property |
| Incentive class assessment levels |   |   |   |   |   |   |
| Parcel | First year | 2025 level | 2026 level | 2027 level | Year no. in 2026 | Schedule |
| Ogden Specialty Center (7b) | 2016 | 0.1 | 0.15 | 0.2 | 11 | 10% for ten years, 15% in year 11, 20% in year 12, then 25%. Not renewable. |
| Western Avenue Family Clinic (7c) | 2022 | 0.15 | 0.2 | 0.25 | 5 | 10% for three years, 15% in year 4, 20% in year 5, then 25%. The 2025 bill confirms the step: up 53% on 2024. |
| Prairie Crossing Distribution Center (6b) | 2016 | 0.1 | 0.15 | 0.2 | 11 | 10% for ten years, 15% in year 11, 20% in year 12, then 25%. The 2026 notice already uses 15%. No renewal. |

**Sheet: Agency\_EAV**

| 2026 taxable value (EAV) of each taxing agency |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns D-L from B. Gonzales, Agency\_Valuation\_Workup\_2026.xlsx. Columns M on are calculated. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Agency No. | Agency | Area | Total AV 2025 (Board) | Total AV 2026 | New property AV 2026 | Homestead EAV 2025 | Homestead EAV 2026 | TIF AV 2025 | TIF AV 2026 | TIF frozen base EAV | 2026 source | Board factor used | Contains Oakhaven TIF 2? (1=yes) | 2025 EAV rebuilt | 2026 AV after Board, outside active TIFs |
| 010010000 | County of Cook | City of Chicago | 37412806540 | 37641024660 | 194546590 | 5914263180 | 5937920230 | 7051338210 | 7117620790 | 9268114705 | 2026 roll, Oct. file | 1 | 0 | 95,006,015,972.77 | 30523403870 |
| 010010000 | County of Cook | North suburbs (13 townships) | 22687450910 | 22785006950 | 90749800 | 3518902240 | 3525940040 | 1102640870 | 1111462000 | 1418227350 | 2026 roll, Oct. file | 1 | 0 | 63,057,391,177.75 | 21673544950 |
| 010010000 | County of Cook | South &amp; west suburbs (17 townships) | 15391207730 | 19371374050 | 89269000 | 3866451790 | 3878051150 | 891274450 | 1097158850 | 1379640215 | Assessor final, township closed | 0.9388 | 1 | 41,284,137,017.34 | 17,192,566,089.57 |
| 010010001 | Cook County Consolidated Elections | City of Chicago | 37412806540 | 37641024660 | 194546590 | 5914263180 | 5937920230 | 7051338210 | 7117620790 | 9268114705 | 2026 roll, Oct. file | 1 | 0 | 95,006,015,972.77 | 30523403870 |
| 010010001 | Cook County Consolidated Elections | North suburbs (13 townships) | 22687450910 | 22785006950 | 90749800 | 3518902240 | 3525940040 | 1102640870 | 1111462000 | 1418227350 | 2026 roll, Oct. file | 1 | 0 | 63,057,391,177.75 | 21673544950 |
| 010010001 | Cook County Consolidated Elections | South &amp; west suburbs (17 townships) | 15391207730 | 19371374050 | 89269000 | 3866451790 | 3878051150 | 891274450 | 1097158850 | 1379640215 | Assessor final, township closed | 0.9388 | 1 | 41,284,137,017.34 | 17,192,566,089.57 |
| 010020000 | Cook County Forest Preserve District | City of Chicago | 37412806540 | 37641024660 | 194546590 | 5914263180 | 5937920230 | 7051338210 | 7117620790 | 9268114705 | 2026 roll, Oct. file | 1 | 0 | 95,006,015,972.77 | 30523403870 |
| 010020000 | Cook County Forest Preserve District | North suburbs (13 townships) | 22687450910 | 22785006950 | 90749800 | 3518902240 | 3525940040 | 1102640870 | 1111462000 | 1418227350 | 2026 roll, Oct. file | 1 | 0 | 63,057,391,177.75 | 21673544950 |
| 010020000 | Cook County Forest Preserve District | South &amp; west suburbs (17 townships) | 15391207730 | 19371374050 | 89269000 | 3866451790 | 3878051150 | 891274450 | 1097158850 | 1379640215 | Assessor final, township closed | 0.9388 | 1 | 41,284,137,017.34 | 17,192,566,089.57 |
| 080180000 | Metro Water Reclamation District of Greater Chicago | City of Chicago | 37412806540 | 37641024660 | 194546590 | 5914263180 | 5937920230 | 7051338210 | 7117620790 | 9268114705 | 2026 roll, Oct. file | 1 | 0 | 95,006,015,972.77 | 30523403870 |
| 080180000 | Metro Water Reclamation District of Greater Chicago | North suburbs (13 townships) | 20583073730 | 20671580950 | 90749800 | 3518902240 | 3525940040 | 1102640870 | 1111462000 | 1418227350 | 2026 roll, Oct. file | 1 | 0 | 56,704,907,784.48 | 19560118950 |
| 080180000 | Metro Water Reclamation District of Greater Chicago | South &amp; west suburbs (17 townships) | 14972987090 | 18852488050 | 89269000 | 3866451790 | 3878051150 | 891274450 | 1097158850 | 1379640215 | Assessor final, township closed | 0.9388 | 1 | 40,021,654,371.37 | 16,705,435,912.76 |
| 030210000 | City of Chicago | City of Chicago | 37412806540 | 37641024660 | 194546590 | 5914263180 | 5937920230 | 7051338210 | 7117620790 | 9268114705 | 2026 roll, Oct. file | 1 | 0 | 95,006,015,972.77 | 30523403870 |
| 030210001 | City of Chicago School Building &amp; Improvement Fund | City of Chicago | 37412806540 | 37641024660 | 194546590 | 5914263180 | 5937920230 | 7051338210 | 7117620790 | 9268114705 | 2026 roll, Oct. file | 1 | 0 | 95,006,015,972.77 | 30523403870 |
| 044060000 | Chicago Board of Education | City of Chicago | 37412806540 | 37641024660 | 194546590 | 5914263180 | 5937920230 | 7051338210 | 7117620790 | 9268114705 | 2026 roll, Oct. file | 1 | 0 | 95,006,015,972.77 | 30523403870 |
| 050200000 | Chicago Park District | City of Chicago | 37412806540 | 37641024660 | 194546590 | 5914263180 | 5937920230 | 7051338210 | 7117620790 | 9268114705 | 2026 roll, Oct. file | 1 | 0 | 95,006,015,972.77 | 30523403870 |
| 043050508 | City Colleges of Chicago, Community College Dist. 508 | City of Chicago | 37412806540 | 37641024660 | 194546590 | 5914263180 | 5937920230 | 7051338210 | 7117620790 | 9268114705 | 2026 roll, Oct. file | 1 | 0 | 95,006,015,972.77 | 30523403870 |
| 030210091 | City of Chicago Special Service Area No. 91 | City of Chicago | 101883420 | 102270580 | 305650 | 21384110 | 21469650 |   |   |   | 2026 roll, Oct. file | 1 | 0 | 286,171,369.95 | 102270580 |
| 031180000 | Village of Harms Grove | Niles | 641227390 | 644561770 | 3142010 | 84120450 | 84288690 |   |   |   | 2026 roll, Oct. file | 1 | 0 | 1,851,552,672.19 | 644561770 |
| 070610000 | Harms Grove Public Library District | Niles | 641227390 | 644561770 | 3142010 | 84120450 | 84288690 |   |   |   | 2026 roll, Oct. file | 1 | 0 | 1,851,552,672.19 | 644561770 |
| 050470000 | Harms Grove Park District | Niles | 652814070 | 656143420 | 3133510 | 85337910 | 85508590 |   |   |   | 2026 roll, Oct. file | 1 | 0 | 1,885,311,923.11 | 656143420 |
| 040390000 | Harms Grove School District 76½ | Niles | 498330120 | 501220430 | 2740820 | 66018740 | 66150780 |   |   |   | 2026 roll, Oct. file | 1 | 0 | 1,438,290,393.24 | 501220430 |
| 042390000 | North Branch Township High School District 235 | Niles | 1377204550 | 1382851090 | 5095660 | 181440320 | 181803200 | 41207730 | 41454980 | 52118340 | 2026 roll, Oct. file | 1 | 0 | 3,903,651,620.53 | 1341396110 |
| 042390000 | North Branch Township High School District 235 | Northfield | 402118360 | 403565990 | 1367200 | 49215880 | 49314310 |   |   |   | 2026 roll, Oct. file | 1 | 0 | 1,164,658,813.33 | 403565990 |
| 043390000 | North Shoreline Community College District 541 | North suburbs (6 townships) | 9833126700 | 9875409140 | 37365880 | 1294770310 | 1297359850 | 418226140 | 421153720 | 551208470 | 2026 roll, Oct. file | 1 | 0 | 27,677,198,480.47 | 9454255420 |
| 020180000 | Town of Niles | Niles | 2918447260 | 2929537360 | 9047190 | 402913350 | 403719180 | 74118930 | 74563640 | 96483120 | 2026 roll, Oct. file | 1 | 0 | 8,279,743,699.77 | 2854973720 |
| 020180001 | General Assistance Niles | Niles | 2918447260 | 2929537360 | 9047190 | 402913350 | 403719180 | 74118930 | 74563640 | 96483120 | 2026 roll, Oct. file | 1 | 0 | 8,279,743,699.77 | 2854973720 |
| 080390000 | Upper Shore Mosquito Abatement District | North suburbs (6 townships) | 10227318840 | 10271296310 | 38863810 | 1361044280 | 1363766370 | 431900230 | 434923530 | 566118900 | 2026 roll, Oct. file | 1 | 0 | 28,774,504,778.01 | 9836372780 |
| 030870000 | Village of Oakhaven | Bremen | 388416230 | 507815380 | 3146170 | 79316420 | 79554370 | 42281110 | 53516370 | 43322720 | Assessor final, township closed | 0.9426 | 1 | 1,008,884,386.74 | 465,103,790.45 |
| 060330000 | Oakhaven Fire Protection District | Bremen | 401288710 | 523641640 | 3170180 | 82114380 | 82360720 | 42281110 | 53516370 | 43322720 | Assessor final, township closed | 0.9426 | 1 | 1,044,944,582.12 | 480,021,623.12 |
| 070440000 | Oakhaven Public Library District | Bremen | 388416230 | 507815380 | 3146170 | 79316420 | 79554370 | 42281110 | 53516370 | 43322720 | Assessor final, township closed | 0.9426 | 1 | 1,008,884,386.74 | 465,103,790.45 |
| 050810000 | Oakhaven Park District | Bremen | 384006190 | 502318500 | 3148850 | 78450110 | 78685460 | 42281110 | 53516370 | 43322720 | Assessor final, township closed | 0.9426 | 1 | 996,438,109.00 | 459,922,431.36 |
| 040840000 | Oakhaven School District 147½ | Bremen | 327716880 | 430226720 | 2818370 | 67208940 | 67410570 | 42281110 | 53516370 | 43322720 | Assessor final, township closed | 0.9426 | 1 | 837,758,738.90 | 391,968,719.56 |
| 042810000 | Rock Creek Trail Community High School District 232 | Bremen | 931204770 | 1209355630 | 5680350 | 231660280 | 232355260 | 63721500 | 79673650 | 76342170 | Assessor final, township closed | 0.9426 | 1 | 2,463,353,637.15 | 1,101,719,777.73 |
| 042810000 | Rock Creek Trail Community High School District 232 | Rich | 318229180 | 394954240 | 1081980 | 96304420 | 96593330 | 18330110 | 21812830 | 29104660 | Assessor final, township closed | 0.9539 | 0 | 838,105,562.61 | 355,939,591.22 |
| 043810000 | Prairie Trail Community College District 528 | South suburbs (6 townships) | 6318442910 | 7971979420 | 32855900 | 1604228330 | 1609041010 | 402118770 | 492193370 | 618227140 | Assessor final, township closed | 0.9388 | 1 | 16,873,606,491.42 | 7,058,756,003.34 |
| 020030000 | Town of Bremen | Bremen | 1907318640 | 2463874220 | 10680980 | 488920730 | 490387490 | 100508450 | 124553720 | 134702940 | Assessor final, township closed | 0.9426 | 1 | 5,100,000,130.55 | 2,241,925,046.26 |
| 020030001 | General Assistance Bremen | Bremen | 1907318640 | 2463874220 | 10680980 | 488920730 | 490387490 | 100508450 | 124553720 | 134702940 | Assessor final, township closed | 0.9426 | 1 | 5,100,000,130.55 | 2,241,925,046.26 |
| 020030002 | Road &amp; Bridge Bremen | Bremen | 1907318640 | 2463874220 | 10680980 | 488920730 | 490387490 | 100508450 | 124553720 | 134702940 | Assessor final, township closed | 0.9426 | 1 | 5,100,000,130.55 | 2,241,925,046.26 |
| 080810000 | Southlands Mosquito Abatement District | South &amp; west suburbs (9 townships) | 8102773140 | 10211114710 | 42944700 | 2107334920 | 2113656920 | 511030880 | 626523860 | 792204410 | Assessor final, township closed | 0.9388 | 1 | 21,602,061,850.26 | 9,034,746,749.62 |
| 030130000 | Village of Broadmoor Park | Proviso | 352880640 | 448723020 | 4834460 | 58216330 | 58390980 | 16933120 | 20647580 | 21377096 | Assessor final, township closed | 0.9282 | 0 | 977,285,544.62 | 397,339,623.29 |
| 070130000 | Broadmoor Park Public Library Fund | Proviso | 352880640 | 448723020 | 4834460 | 58216330 | 58390980 | 16933120 | 20647580 | 21377096 | Assessor final, township closed | 0.9282 | 0 | 977,285,544.62 | 397,339,623.29 |
| 050130000 | Park District of Broadmoor Park | Proviso | 352880640 | 448723020 | 4834460 | 58216330 | 58390980 | 16933120 | 20647580 | 21377096 | Assessor final, township closed | 0.9282 | 0 | 977,285,544.62 | 397,339,623.29 |
| 040130000 | Broadmoor Park School District 91½ | Proviso | 341227300 | 434314110 | 4743060 | 56118290 | 56286640 | 16933120 | 20647580 | 21377096 | Assessor final, township closed | 0.9282 | 0 | 944,205,647.17 | 383,965,273.03 |
| 042130000 | Salt Creek Township High School District 239 | Proviso | 1208337410 | 1520450960 | 9425030 | 241330870 | 242054860 | 78153460 | 94658460 | 113495536 | Assessor final, township closed | 0.9282 | 0 | 3,283,850,955.86 | 1,323,420,598.09 |
| 042130000 | Salt Creek Township High School District 239 | Leyden | 486220950 | 488019970 | 1604530 | 88104460 | 88280670 | 39118220 | 39392050 | 47220360 | 2026 roll, Oct. file | 1 | 0 | 1,308,784,911.05 | 448627920 |
| 043130000 | Cermak Community College District 547 | South &amp; west suburbs (5 townships) | 5214338270 | 6520008570 | 30243160 | 1188402560 | 1191967770 | 368220140 | 446651030 | 526118370 | Assessor final, township closed | 0.9388 | 0 | 13,966,692,609.03 | 5,701,668,058.67 |
| 043130000 | Cermak Community College District 547 | Leyden | 977204360 | 980722300 | 3029330 | 171228040 | 171570500 | 66118200 | 66581030 | 83227110 | 2026 roll, Oct. file | 1 | 0 | 2,662,294,861.19 | 914141270 |
| 020160000 | Town of Proviso | Proviso | 2614882970 | 3262589480 | 16473760 | 641228870 | 643152560 | 213153530 | 258074280 | 292713276 | Assessor final, township closed | 0.9282 | 0 | 6,901,585,066.53 | 2,788,791,007.78 |
| 020160001 | General Assistance Proviso | Proviso | 2614882970 | 3262589480 | 16473760 | 641228870 | 643152560 | 213153530 | 258074280 | 292713276 | Assessor final, township closed | 0.9282 | 0 | 6,901,585,066.53 | 2,788,791,007.78 |
| 080130000 | Des Plaines Valley Mosquito Abatement District | South &amp; west suburbs (5 townships) | 6027118390 | 7540527820 | 35560000 | 1377208120 | 1381339740 | 402338190 | 488438560 | 581204300 | Assessor final, township closed | 0.9388 | 0 | 16,183,520,169.74 | 6,620,501,397.43 |
| 080130000 | Des Plaines Valley Mosquito Abatement District | North suburbs (3 townships) | 2118330470 | 2126803790 | 7202320 | 341209870 | 341892290 | 122884010 | 123744200 | 151330280 | 2026 roll, Oct. file | 1 | 0 | 5,833,774,638.80 | 2003059590 |
| 2026 EAV = AV outside active TIFs after the Board x equalizer, less homestead exemptions, plus the frozen base of active TIFs. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The workup still counts Oakhaven TIF 2 in the 2026 TIF columns. It ended 12/31/2025, so it is taken out here for all 15 agencies it overlaps. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Chicago and north suburban values are not cut: those townships were not reassessed in 2026 and the October file moves less than 1%. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Levies**

| 2026 levies by fund |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Levy, status and source from A. Henry, TY2026\_Levy\_Tracker.xlsx. Loss factor and rate ceiling from the Clerk's TY2025 Fund Detail. |   |   |   |   |   |   |   |   |   |   |   |   |
| Agency No. | Agency | Fund group | 2026 levy requested | Status | Source | PTELL fund? | Loss factor (2025) | Levy + loss | Rate ceiling (%) | Ceiling? (Y/N) | 2025 levy filed | Test: levy + loss if open non-PTELL levies repeat 2025 |
| 010010000 | County of Cook | Corporate, Public Safety &amp; Health | 448428000 | Adopted | 2027 Annual Appropriation, 11/05/2026 | No | 0.03 | 461880840 |   | N | 445532084 | 461880840 |
| 010010000 | County of Cook | Annuity &amp; Benefit | 153091000 | Adopted | 2027 Annual Appropriation, 11/05/2026 | No | 0.03 | 157683730 |   | N | 153091172 | 157683730 |
| 010010000 | County of Cook | Bond &amp; Interest | 135454000 | Adopted | 2027 Annual Appropriation, 11/05/2026 | No | 0.05 | 142226700 |   | N | 133847637 | 142226700 |
| 010010001 | Cook County Consolidated Elections | Election Fund |   | None | No 2026 levy ordinance on file | No | 0.03 |   |   | N | 59610722 |   |
| 010020000 | Cook County Forest Preserve District | Funds subject to PTELL | 125374000 | Tentative | Truth in Taxation notice 11/05/2026 | Yes | 0.03 | 129135220 |   | N | 120972100 | 129135220 |
| 010020000 | Cook County Forest Preserve District | Bond &amp; Interest | 17311000 | Tentative | Truth in Taxation notice 11/05/2026 | No | 0.05 | 18176550 |   | N | 17846351 | 18,738,668.55 |
| 080180000 | Metro Water Reclamation District of Greater Chicago | Funds subject to PTELL | 417771000 | Tentative | Executive Director's recommendation; Board vote 12/10/2026 | Yes | 0.035 | 432392985 |   | N | 402387200 | 432392985 |
| 080180000 | Metro Water Reclamation District of Greater Chicago | Stormwater Management | 58765000 | Tentative | Executive Director's recommendation; Board vote 12/10/2026 | No | 0.035 | 60821775 |   | N | 57612398 | 59,628,831.93 |
| 080180000 | Metro Water Reclamation District of Greater Chicago | Bond &amp; Interest | 179852000 | Tentative | Executive Director's recommendation; Board vote 12/10/2026 | No | 0.035 | 186146820 |   | N | 179135655 | 185,405,402.93 |
| 030210000 | City of Chicago | Pension Funds (Police, Fire, Municipal, Laborers) | 1014526000 | Proposed | Mayor's 2027 budget recommendation, 10/15/2026. Council vote not scheduled. | No | 0.04 | 1055107040 |   | N | 993269627 | 1,033,000,412.08 |
| 030210000 | City of Chicago | Note Redemption &amp; Interest; Bonds | 374170000 | Proposed | Mayor's 2027 budget recommendation, 10/15/2026. Council vote not scheduled. | No | 0.04 | 389136800 |   | N | 361936380 | 376,413,835.20 |
| 030210000 | City of Chicago | Library | 122777000 | Proposed | Mayor's 2027 budget recommendation, 10/15/2026. Council vote not scheduled. | No | 0.04 | 127688080 |   | N | 122777005 | 127,688,085.20 |
| 030210001 | City of Chicago School Building &amp; Improvement Fund | School Building &amp; Improvement | 100491000 | Tentative | Truth in Taxation notice 11/11/2026 | No | 0.04 | 104510640 |   | N | 97563870 | 101,466,424.80 |
| 044060000 | Chicago Board of Education | Funds subject to PTELL | 3019877000 | Tentative | Truth in Taxation notice 10/30/2026 | Yes | 0.035 | 3125572695 |   | N | 2796926200 | 3125572695 |
| 044060000 | Chicago Board of Education | Teachers' Pension &amp; Retirement | 578656000 | Tentative | Truth in Taxation notice 10/30/2026 | No | 0.035 | 598908960 | 0.567 | Y | 530877000 | 549457695 |
| 044060000 | Chicago Board of Education | Capital Improvement Tax | 70601000 | Tentative | Truth in Taxation notice 10/30/2026 | No | 0.035 | 73072035 |   | N | 68477766 | 70,874,487.81 |
| 044060000 | Chicago Board of Education | Bond &amp; Interest | 26059000 | Tentative | Truth in Taxation notice 10/30/2026 | No | 0.05 | 27361950 |   | N | 26058793 | 27,361,732.65 |
| 050200000 | Chicago Park District | Funds subject to PTELL | 228574000 | Tentative | 2027 budget summary 11/04/2026 | Yes | 0.035 | 236574090 |   | N | 226086780 | 236574090 |
| 050200000 | Chicago Park District | Bond &amp; Interest | 52972000 | Tentative | 2027 budget summary 11/04/2026 | No | 0.05 | 55620600 |   | N | 54108189 | 56,813,598.45 |
| 043050508 | City Colleges of Chicago, Community College Dist. 508 | Funds subject to PTELL | 135309000 | Tentative | Truth in Taxation notice 10/29/2026 | Yes | 0.035 | 140044815 |   | N | 130444900 | 140044815 |
| 043050508 | City Colleges of Chicago, Community College Dist. 508 | Bond &amp; Interest | 16377000 | Tentative | Truth in Taxation notice 10/29/2026 | No | 0.05 | 17195850 |   | N | 16377228 | 17,196,089.40 |
| 030210091 | City of Chicago Special Service Area No. 91 | Special Services | 1284000 | Adopted | SSA 91 commission budget; ordinance 10/29/2026 | No | 0.03 | 1322520 | 0.75 | Y | 1217201 | 1322520 |
| 031180000 | Village of Harms Grove | Corporate | 8133000 | Tentative | Truth in Taxation notice 11/09/2026 | No | 0.03 | 8376990 |   | N | 7941903 | 8,180,160.09 |
| 031180000 | Village of Harms Grove | Police &amp; Fire Pension | 7488000 | Tentative | Truth in Taxation notice 11/09/2026 | No | 0.03 | 7712640 |   | N | 7057472 | 7,269,196.16 |
| 031180000 | Village of Harms Grove | Bond &amp; Interest | 2044000 | Tentative | Truth in Taxation notice 11/09/2026 | No | 0.05 | 2146200 |   | N | 2068449 | 2,171,871.45 |
| 070610000 | Harms Grove Public Library District | Funds subject to PTELL | 5902000 | Tentative | Truth in Taxation notice 10/29/2026 | Yes | 0.03 | 6079060 |   | N | 5685200 | 6079060 |
| 050470000 | Harms Grove Park District | Funds subject to PTELL | 6376000 | Tentative | Truth in Taxation notice 11/05/2026 | Yes | 0.03 | 6567280 |   | N | 6151900 | 6567280 |
| 050470000 | Harms Grove Park District | Bond &amp; Interest (Limited) | 1123000 | Tentative | Truth in Taxation notice 11/05/2026 | No | 0.05 | 1179150 |   | N | 1093481 | 1,148,155.05 |
| 040390000 | Harms Grove School District 76½ | Funds subject to PTELL | 48611000 | Tentative | Truth in Taxation notice 11/11/2026 | Yes | 0.03 | 50069330 |   | N | 43916700 | 50069330 |
| 040390000 | Harms Grove School District 76½ | Bond &amp; Interest | 2729000 | Tentative | Truth in Taxation notice 11/11/2026 | No | 0.05 | 2865450 |   | N | 2717684 | 2,853,568.20 |
| 042390000 | North Branch Township High School District 235 | Funds subject to PTELL | 121297000 | Tentative | Truth in Taxation notice 10/22/2026 | Yes | 0.03 | 124935910 |   | N | 115242800 | 124935910 |
| 042390000 | North Branch Township High School District 235 | Bond &amp; Interest | 3999000 | Tentative | Truth in Taxation notice 10/22/2026 | No | 0.05 | 4198950 |   | N | 4209111 | 4,419,566.55 |
| 043390000 | North Shoreline Community College District 541 | Funds subject to PTELL | 64351000 | Tentative | Truth in Taxation notice 11/05/2026 | Yes | 0.03 | 66281530 |   | N | 62033300 | 66281530 |
| 043390000 | North Shoreline Community College District 541 | Bond &amp; Interest | 5641000 | Tentative | Truth in Taxation notice 11/05/2026 | No | 0.05 | 5923050 |   | N | 5640876 | 5,922,919.80 |
| 020180000 | Town of Niles | Funds subject to PTELL | 2765274 | Tentative | Truth in Taxation notice 11/05/2026 | Yes | 0.03 | 2,848,232.22 |   | N | 2765274 | 2,848,232.22 |
| 020180001 | General Assistance Niles | Funds subject to PTELL | 418007 | Tentative | Truth in Taxation notice 11/05/2026 | Yes | 0.03 | 430547 |   | N | 418007 | 430547 |
| 080390000 | Upper Shore Mosquito Abatement District | Funds subject to PTELL | 2376000 | Tentative | Truth in Taxation notice 11/05/2026 | Yes | 0.03 | 2447280 |   | N | 2287700 | 2447280 |
| 030870000 | Village of Oakhaven | Funds subject to PTELL | 16175000 | Tentative | Truth in Taxation notice 11/05/2026 | Yes | 0.03 | 16660250 |   | N | 14130400 | 16660250 |
| 030870000 | Village of Oakhaven | Bond &amp; Interest | 1804000 | Tentative | Truth in Taxation notice 11/05/2026 | No | 0.05 | 1894200 |   | N | 1803501 | 1,893,676.05 |
| 060330000 | Oakhaven Fire Protection District | Funds subject to PTELL | 14196000 | Tentative | Truth in Taxation notice 11/09/2026 | Yes | 0.03 | 14621880 |   | N | 12516900 | 14621880 |
| 070440000 | Oakhaven Public Library District | Funds subject to PTELL | 3825000 | Adopted | Levy Ord. 2026-09, 11/09/2026 | Yes | 0.03 | 3939750 |   | N | 3863146 | 3939750 |
| 050810000 | Oakhaven Park District | Funds subject to PTELL | 4551000 | Tentative | Truth in Taxation notice 11/05/2026 | Yes | 0.03 | 4687530 |   | N | 4394800 | 4687530 |
| 050810000 | Oakhaven Park District | Bond &amp; Interest (Limited) | 909000 | Tentative | Truth in Taxation notice 11/05/2026 | No | 0.05 | 954450 |   | N | 885407 | 929677 |
| 040840000 | Oakhaven School District 147½ | Funds subject to PTELL | 41177000 | Tentative | Truth in Taxation notice 11/06/2026. Board adopted tentative levy 10/19/2026 in anticipation of Nov. 3 proposition. | Yes | 0.03 | 42412310 |   | N | 33850100 | 42412310 |
| 040840000 | Oakhaven School District 147½ | Bond &amp; Interest | 1921000 | Tentative | Truth in Taxation notice 11/06/2026. Board adopted tentative levy 10/19/2026 in anticipation of Nov. 3 proposition. | No | 0.05 | 2017050 |   | N | 1928441 | 2,024,863.05 |
| 042810000 | Rock Creek Trail Community High School District 232 | Funds subject to PTELL | 126195000 | Tentative | Truth in Taxation notice 11/05/2026 | Yes | 0.03 | 129980850 |   | N | 104675400 | 129980850 |
| 042810000 | Rock Creek Trail Community High School District 232 | Bond &amp; Interest | 5538000 | Tentative | Truth in Taxation notice 11/05/2026 | No | 0.05 | 5814900 |   | N | 5477278 | 5,751,141.90 |
| 043810000 | Prairie Trail Community College District 528 | Funds subject to PTELL | 66494000 | Tentative | Truth in Taxation notice 10/29/2026 | Yes | 0.03 | 68488820 |   | N | 64106000 | 68488820 |
| 043810000 | Prairie Trail Community College District 528 | Bond &amp; Interest | 5319000 | Tentative | Truth in Taxation notice 10/29/2026 | No | 0.05 | 5584950 |   | N | 5319204 | 5,585,164.20 |
| 020030000 | Town of Bremen | Funds subject to PTELL | 4060000 | Tentative | Truth in Taxation notice 10/22/2026 | Yes | 0.03 | 4181800 |   | N | 3909600 | 4181800 |
| 020030001 | General Assistance Bremen | Funds subject to PTELL | 554563 | Tentative | Truth in Taxation notice 11/11/2026 | Yes | 0.03 | 571200 |   | N | 554563 | 571200 |
| 020030002 | Road &amp; Bridge Bremen | Funds subject to PTELL | 2407000 | Tentative | Truth in Taxation notice 11/02/2026 | Yes | 0.03 | 2479210 |   | N | 2317700 | 2479210 |
| 080810000 | Southlands Mosquito Abatement District | Funds subject to PTELL |   | Not published | Board meets in December; nothing posted at 11/13/2026 | Yes | 0.03 |   |   | N | 3562200 |   |
| 030130000 | Village of Broadmoor Park | Corporate | 6563000 | Tentative | Truth in Taxation notice 11/05/2026 | No | 0.03 | 6759890 |   | N | 6562994 | 6,759,883.82 |
| 030130000 | Village of Broadmoor Park | Police &amp; Fire Pension | 8784000 | Tentative | Truth in Taxation notice 11/05/2026 | No | 0.03 | 9047520 |   | N | 8381884 | 8,633,340.52 |
| 030130000 | Village of Broadmoor Park | Bond &amp; Interest | 2075000 | Tentative | Truth in Taxation notice 11/05/2026 | No | 0.05 | 2178750 |   | N | 2062538 | 2,165,664.90 |
| 070130000 | Broadmoor Park Public Library Fund | Library | 3201000 | Tentative | Truth in Taxation notice 11/05/2026 | No | 0.03 | 3297030 |   | N | 3138700 | 3232861 |

… (12 more rows in the original file)

**Sheet: Agency\_Rates**

| 2026 rate for each taxing agency |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Rate = extension / EAV, per \$100. Extension for PTELL funds is the smaller of (levy + loss) and (limiting rate x EAV). Other funds extend at levy + loss, up to any rate ceiling. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Agency No. | Agency | Group | PTELL? | 2025 EAV | 2025 PTELL extension | 2025 rate | 2026 EAV | New property EAV | Recovered TIF EAV | 2026 limiting rate (%) | PTELL maximum | PTELL levy + loss | PTELL extension | What sets the PTELL extension | Other funds extension |
| 010010000 | County of Cook | Countywide | No | 199347544168 |   | 0.38 | 208,164,081,105.52 | 1,114,208,591.38 | 85,215,914.22 |   |   |   | 0 | Not under PTELL | 761791270 |
| 010010001 | Cook County Consolidated Elections | Elections | No | 199347544168 |   | 0.031 | 208,164,081,105.52 | 1,114,208,591.38 | 85,215,914.22 |   |   |   | 0 | Not under PTELL | 0 |
| 010020000 | Cook County Forest Preserve District | Countywide | Yes | 199347544168 | 122997435 | 0.071 | 208,164,081,105.52 | 1,114,208,591.38 | 85,215,914.22 | 0.061 | 126,980,089.47 | 129135220 | 126,980,089.47 | Limiting rate | 18176550 |
| 080180000 | Metro Water Reclamation District of Greater Chicago | Countywide | Yes | 191732578129 | 411841578 | 0.343 | 200,313,782,174.58 | 1,114,208,591.38 | 85,215,914.22 | 0.2124 | 425,466,473.34 | 432392985 | 425,466,473.34 | Limiting rate | 246968595 |
| 030210000 | City of Chicago | Chicago | No | 95006015972 |   | 1.618 | 95,471,193,737.37 | 587,277,791.23 | 0 |   |   |   | 0 | Not under PTELL | 1571931920 |
| 030210001 | City of Chicago School Building &amp; Improvement Fund | Chicago | No | 95006015972 |   | 0.107 | 95,471,193,737.37 | 587,277,791.23 | 0 |   |   |   | 0 | Not under PTELL | 104510640 |
| 044060000 | Chicago Board of Education | Chicago | Yes | 95006015972 | 2862246243 | 3.683 | 95,471,193,737.37 | 587,277,791.23 | 0 | 3.098 | 2,957,697,581.98 | 3125572695 | 2,957,697,581.98 | Limiting rate | 641,755,653.49 |
| 050200000 | Chicago Park District | Chicago | Yes | 95006015972 | 233999817 | 0.306 | 95,471,193,737.37 | 587,277,791.23 | 0 | 0.2533 | 241,828,533.74 | 236574090 | 236574090 | Levy | 55620600 |
| 043050508 | City Colleges of Chicago, Community College Dist. 508 | Chicago | Yes | 95006015972 | 133388446 | 0.158 | 95,471,193,737.37 | 587,277,791.23 | 0 | 0.1444 | 137,860,403.76 | 140044815 | 137,860,403.76 | Limiting rate | 17195850 |
| 030210091 | City of Chicago Special Service Area No. 91 | Chicago | No | 286171370 |   | 0.438 | 287,254,549.85 | 922666 | 0 |   |   |   | 0 | Not under PTELL | 1322520 |
| 031180000 | Village of Harms Grove | Niles | No | 1851552672 |   | 0.952 | 1,861,449,925.10 | 9,484,785.59 | 0 |   |   |   | 0 | Not under PTELL | 18235830 |
| 070610000 | Harms Grove Public Library District | Niles | Yes | 1851552672 | 5789805 | 0.313 | 1,861,449,925.10 | 9,484,785.59 | 0 | 0.3211 | 5,977,115.71 | 6079060 | 5,977,115.71 | Limiting rate | 0 |
| 050470000 | Harms Grove Park District | Niles | Yes | 1885311923 | 6255465 | 0.393 | 1,895,191,551.95 | 9,459,126.64 | 0 | 0.3407 | 6,456,917.62 | 6567280 | 6,456,917.62 | Limiting rate | 1179150 |
| 040390000 | Harms Grove School District 76½ | Niles | Yes | 1438290393 | 44704942 | 3.307 | 1,446,883,332.04 | 8,273,713.33 | 0 | 3.1914 | 46,175,834.66 | 50069330 | 46,175,834.66 | Limiting rate | 2865450 |
| 042390000 | North Branch Township High School District 235 | Niles | Yes | 5068310433 | 117311113 | 2.402 | 5,088,517,921.27 | 19,509,435.48 | 0 | 2.3768 | 120,943,893.95 | 124935910 | 120,943,893.95 | Limiting rate | 4198950 |
| 043390000 | North Shoreline Community College District 541 | Niles | Yes | 27677198480 | 63131690 | 0.249 | 27,793,409,456.35 | 112,796,381.96 | 0 | 0.2342 | 65,092,164.95 | 66281530 | 65,092,164.95 | Limiting rate | 5923050 |
| 020180000 | Town of Niles | Niles | Yes | 8279743700 | 2848232 | 0.034 | 8,311,073,108.56 | 27,310,752.45 | 0 | 0.0353 | 2,933,808.81 | 2,848,232.22 | 2,848,232.22 | Levy | 0 |
| 020180001 | General Assistance Niles | Niles | Yes | 8279743700 | 430547 | 0.005 | 8,311,073,108.56 | 27,310,752.45 | 0 | 0.0053 | 440487 | 430547 | 430547 | Levy | 0 |
| 080390000 | Upper Shore Mosquito Abatement District | Niles | Yes | 28774504778 | 2330735 | 0.008 | 28,895,411,040.99 | 117,318,183.25 | 0 | 0.0083 | 2,398,319.12 | 2447280 | 2,398,319.12 | Limiting rate | 0 |
| 030870000 | Village of Oakhaven | Oakhaven / Bremen | Yes | 1008884387 | 14362478 | 1.611 | 1,341,658,760.23 | 8,952,195.87 | 85,215,914.22 | 1.1824 | 15,863,773.18 | 16660250 | 15,863,773.18 | Limiting rate | 1894200 |
| 060330000 | Oakhaven Fire Protection District | Oakhaven / Bremen | Yes | 1044944582 | 12714886 | 1.217 | 1,383,884,871.71 | 9,020,514.56 | 85,215,914.22 | 1.0125 | 14,011,834.33 | 14621880 | 14,011,834.33 | Limiting rate | 0 |
| 070440000 | Oakhaven Public Library District | Oakhaven / Bremen | Yes | 1008884387 | 3979040 | 0.394 | 1,341,658,760.23 | 8,952,195.87 | 85,215,914.22 | 0.3276 | 4,395,274.10 | 3939750 | 3939750 | Levy | 0 |
| 050810000 | Oakhaven Park District | Oakhaven / Bremen | Yes | 996438109 | 4465039 | 0.541 | 1,326,886,701.56 | 8,959,821.61 | 85,215,914.22 | 0.372 | 4,936,018.53 | 4687530 | 4687530 | Levy | 954450 |
| 040840000 | Oakhaven School District 147½ | Oakhaven / Bremen | Yes | 837758739 | 34453666 | 4.354 | 1,133,029,721.74 | 8,019,465.02 | 85,215,914.22 | 5.0626 | 57,360,762.69 | 42412310 | 42412310 | Levy | 2017050 |
| 042810000 | Rock Creek Trail Community High School District 232 | Oakhaven / Bremen | Yes | 3301459200 | 106541390 | 3.401 | 4,150,616,175.07 | 19,278,621.55 | 85,215,914.22 | 2.7043 | 112,245,113.22 | 129980850 | 112,245,113.22 | Limiting rate | 5814900 |
| 043810000 | Prairie Trail Community College District 528 | Oakhaven / Bremen | Yes | 16873606491 | 65233363 | 0.42 | 20,291,334,475.27 | 93,112,160.49 | 85,215,914.22 | 0.3331 | 67,590,435.14 | 68488820 | 67,590,435.14 | Limiting rate | 5584950 |
| 020030000 | Town of Bremen | Oakhaven / Bremen | Yes | 5100000131 | 3983100 | 0.078 | 6,385,896,185.16 | 30,391,944.81 | 85,215,914.22 | 0.0652 | 4,163,604.31 | 4181800 | 4,163,604.31 | Limiting rate | 0 |
| 020030001 | General Assistance Bremen | Oakhaven / Bremen | Yes | 5100000131 | 571200 | 0.011 | 6,385,896,185.16 | 30,391,944.81 | 85,215,914.22 | 0.0094 | 600274 | 571200 | 571200 | Levy | 0 |
| 020030002 | Road &amp; Bridge Bremen | Oakhaven / Bremen | Yes | 5100000131 | 2361300 | 0.046 | 6,385,896,185.16 | 30,391,944.81 | 85,215,914.22 | 0.0387 | 2,471,341.82 | 2479210 | 2,471,341.82 | Limiting rate | 0 |
| 080810000 | Southlands Mosquito Abatement District | Oakhaven / Bremen | Yes | 21602061851 | 3629146 | 0.017 | 25,925,619,101.07 | 121,703,371.34 | 85,215,914.22 | 0.0145 | 3,759,214.77 | Not published | 3,759,214.77 | Limiting rate (no levy yet) | 0 |
| 030130000 | Village of Broadmoor Park | Broadmoor Park / Proviso | No | 977285545 |   | 1.797 | 1,162,435,236.81 | 13,545,950.68 | 0 |   |   |   | 0 | Not under PTELL | 17986160 |
| 070130000 | Broadmoor Park Public Library Fund | Broadmoor Park / Proviso | No | 977285545 |   | 0.331 | 1,162,435,236.81 | 13,545,950.68 | 0 |   |   |   | 0 | Not under PTELL | 3297030 |
| 050130000 | Park District of Broadmoor Park | Broadmoor Park / Proviso | Yes | 977285545 | 4033257 | 0.485 | 1,162,435,236.81 | 13,545,950.68 | 0 | 0.3605 | 4,190,579.03 | 4234330 | 4,190,579.03 | Limiting rate | 724500 |
| 040130000 | Broadmoor Park School District 91½ | Broadmoor Park / Proviso | Yes | 944205648 | 34197240 | 3.843 | 1,124,166,425.69 | 13,289,851.78 | 0 | 3.1615 | 35,540,521.55 | 40352310 | 35,540,521.55 | Limiting rate | 2073750 |
| 042130000 | Salt Creek Township High School District 239 | Broadmoor Park / Proviso | Yes | 4592635867 | 112142983 | 2.555 | 5,179,663,227.57 | 31,252,126.69 | 0 | 2.237 | 115,869,066.40 | 123356920 | 115,869,066.40 | Limiting rate | 5175450 |
| 043130000 | Cermak Community College District 547 | Broadmoor Park / Proviso | Yes | 16628987471 | 50186284 | 0.331 | 19,216,950,830.46 | 94,852,409.91 | 0 | 0.2695 | 51,789,682.49 | Not published | 51,789,682.49 | Limiting rate (no levy yet) | 4939200 |
| 020160000 | Town of Proviso | Broadmoor Park / Proviso | Yes | 6901585067 | 6666931 | 0.097 | 8,068,084,131.19 | 46,158,772.74 | 0 | 0.0854 | 6,890,143.85 | Not published | 6,890,143.85 | Limiting rate (no levy yet) | 0 |
| 020160001 | General Assistance Proviso | Broadmoor Park / Proviso | Yes | 6901585067 | 1290596 | 0.019 | 8,068,084,131.19 | 46,158,772.74 | 0 | 0.0165 | 1,331,233.88 | 1355480 | 1,331,233.88 | Limiting rate | 0 |
| 080130000 | Des Plaines Valley Mosquito Abatement District | Broadmoor Park / Proviso | Yes | 22017294809 | 2730145 | 0.012 | 25,041,246,102.75 | 122,517,103.10 | 0 | 0.0113 | 2,829,660.81 | 2866490 | 2,829,660.81 | Limiting rate | 0 |

… (more columns in the original file)

**Sheet: TaxCode\_Rates**

| 2026 rate for each tax code |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Sum of the rates of the agencies in the code. Membership from the Clerk's TY2025 Tax Code Composition. Rates per \$100 of EAV. |   |   |   |   |   |   |   |   |   |   |
| Agency No. | Agency | 77001 | 77068 | 77095 | 72001 | 24031 | 13014 | 13052 | 31027 | 31066 |
| 010010000 | County of Cook | 0.366 | 0.366 | 0.366 | 0.366 | 0.366 | 0.366 | 0.366 | 0.366 | 0.366 |
| 010010001 | Cook County Consolidated Elections | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 010020000 | Cook County Forest Preserve District | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |
| 080180000 | Metro Water Reclamation District of Greater Chicago | 0.336 | 0.336 | 0.336 | 0.336 | 0.336 | 0.336 | 0.336 | 0.336 | 0.336 |
| 030210000 | City of Chicago | 1.646 | 1.646 | 1.646 | 1.646 |   |   |   |   |   |
| 030210001 | City of Chicago School Building &amp; Improvement Fund | 0.109 | 0.109 | 0.109 | 0.109 |   |   |   |   |   |
| 044060000 | Chicago Board of Education | 3.77 | 3.77 | 3.77 | 3.77 |   |   |   |   |   |
| 050200000 | Chicago Park District | 0.306 | 0.306 | 0.306 | 0.306 |   |   |   |   |   |
| 043050508 | City Colleges of Chicago, Community College Dist. 508 | 0.162 | 0.162 | 0.162 | 0.162 |   |   |   |   |   |
| 030210091 | City of Chicago Special Service Area No. 91 |   |   | 0.46 |   |   |   |   |   |   |
| 031180000 | Village of Harms Grove |   |   |   |   | 0.98 |   |   |   |   |
| 070610000 | Harms Grove Public Library District |   |   |   |   | 0.321 |   |   |   |   |
| 050470000 | Harms Grove Park District |   |   |   |   | 0.403 |   |   |   |   |
| 040390000 | Harms Grove School District 76½ |   |   |   |   | 3.389 |   |   |   |   |
| 042390000 | North Branch Township High School District 235 |   |   |   |   | 2.459 |   |   |   |   |
| 043390000 | North Shoreline Community College District 541 |   |   |   |   | 0.256 |   |   |   |   |
| 020180000 | Town of Niles |   |   |   |   | 0.034 |   |   |   |   |
| 020180001 | General Assistance Niles |   |   |   |   | 0.005 |   |   |   |   |
| 080390000 | Upper Shore Mosquito Abatement District |   |   |   |   | 0.008 |   |   |   |   |
| 030870000 | Village of Oakhaven |   |   |   |   |   | 1.324 | 1.324 |   |   |
| 060330000 | Oakhaven Fire Protection District |   |   |   |   |   | 1.013 | 1.013 |   |   |
| 070440000 | Oakhaven Public Library District |   |   |   |   |   | 0.294 | 0.294 |   |   |
| 050810000 | Oakhaven Park District |   |   |   |   |   | 0.425 | 0.425 |   |   |
| 040840000 | Oakhaven School District 147½ |   |   |   |   |   | 3.921 | 3.921 |   |   |
| 042810000 | Rock Creek Trail Community High School District 232 |   |   |   |   |   | 2.844 | 2.844 |   |   |
| 043810000 | Prairie Trail Community College District 528 |   |   |   |   |   | 0.361 | 0.361 |   |   |
| 020030000 | Town of Bremen |   |   |   |   |   | 0.065 | 0.065 |   |   |
| 020030001 | General Assistance Bremen |   |   |   |   |   | 0.009 | 0.009 |   |   |
| 020030002 | Road &amp; Bridge Bremen |   |   |   |   |   | 0.039 | 0.039 |   |   |
| 080810000 | Southlands Mosquito Abatement District |   |   |   |   |   | 0.015 | 0.015 |   |   |
| 030130000 | Village of Broadmoor Park |   |   |   |   |   |   |   | 1.547 | 1.547 |
| 070130000 | Broadmoor Park Public Library Fund |   |   |   |   |   |   |   | 0.284 | 0.284 |
| 050130000 | Park District of Broadmoor Park |   |   |   |   |   |   |   | 0.423 | 0.423 |
| 040130000 | Broadmoor Park School District 91½ |   |   |   |   |   |   |   | 3.346 | 3.346 |
| 042130000 | Salt Creek Township High School District 239 |   |   |   |   |   |   |   | 2.337 | 2.337 |
| 043130000 | Cermak Community College District 547 |   |   |   |   |   |   |   | 0.295 | 0.295 |
| 020160000 | Town of Proviso |   |   |   |   |   |   |   | 0.085 | 0.085 |
| 020160001 | General Assistance Proviso |   |   |   |   |   |   |   | 0.017 | 0.017 |
| 080130000 | Des Plaines Valley Mosquito Abatement District |   |   |   |   |   |   |   | 0.011 | 0.011 |
|   | 2026 RATE USED | 6.765 | 6.765 | 7.225 | 6.765 | 8.627 | 11.082 | 11.082 | 9.117 | 9.117 |
|   | 2025 rate (Clerk) | 6.697 | 6.697 | 7.135 | 6.697 | 8.488 | 12.915 | 12.915 | 10.295 | 10.295 |
|   | Change | 0.068 | 0.068 | 0.09 | 0.068 | 0.139 | -1.833 | -1.833 | -1.178 | -1.178 |
|   | Change, % | 0.0102 | 0.0102 | 0.0126 | 0.0102 | 0.0164 | -0.1419 | -0.1419 | -0.1144 | -0.1144 |
|   | Our taxable 2026 EAV in the code | 47274729 | 4930835 | 1602114 | 3584256 | 16956822 | 21926810 | 11384272 | 22188243 | 1901087 |
|   | Township | Chicago | Chicago | Chicago | Chicago | Niles | Bremen | Bremen | Proviso | Proviso |

**Sheet: Parcel\_AV**

| 2026 assessed value of each parcel |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| South and west parcels: Assessor final notices. Chicago and Niles (not reassessed in 2026): 2025 certified value, corrected as shown. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| PIN | Facility | Entity | Township | Tax code | Class 2025 | Class 2026 | Land AV 2025 | Bldg AV 2025 | Total AV 2025 | Land AV 2026, full year | Bldg AV 2026, full year | Total AV 2026, full year | Share of year taxable: land | Share of year taxable: bldg | 2026 AV TAXED |
| 17-20-114-021-0000 | Ashland Pavilion MOB | Calder Lakeshore Medical Properties LLC | West Chicago | 77001 | 5-91 | 5-91 | 620430 | 3912250 | 4532680 | 620430 | 3912250 | 4532680 | 1 | 1 | 4532680 |
| 17-20-114-022-0000 | Ashland Pavilion MOB - surface parking | Calder Lakeshore Medical Properties LLC | West Chicago | 77001 | 5-90 | 5-90 | 188740 | 14310 | 203050 | 188740 | 14310 | 203050 | 1 | 1 | 203050 |
| 17-20-115-009-0000 | Ashland Garage | Calder Lakeshore Health System | West Chicago | 77001 | 5-22 | 5-22 | 412560 | 2876310 | 3288870 | 412560 | 2011760 | 2424320 | 1 | 1 | 2424320 |
| 17-20-202-031-0000 | System Administration Building | Calder Lakeshore Health System | West Chicago | 77001 | 5-91 | 5-91 | 541190 | 2981420 | 3522610 | 541190 | 2981420 | 3522610 | 1 | 1 | 3522610 |
| 17-17-327-044-0000 | Ogden Specialty Center | Calder Lakeshore Medical Properties LLC | West Chicago | 77001 | 7-91 | 7-91 | 214330 | 2406820 | 2621150 | 321495 | 3610230 | 3931725 | 1 | 1 | 3931725 |
| 17-19-408-017-0000 | Western Avenue Family Clinic | Calder Lakeshore Health System | West Chicago | 77001 | 7-17 | 7-17 | 96450 | 688230 | 784680 | 128600 | 917640 | 1046240 | 1 | 1 | 1046240 |
| 17-17-126-008-0000 | Harrison Imaging Center | Calder Lakeshore Surgical Partners LLC | West Chicago | 77068 | 5-17 | 5-17 | 301270 | 1184930 | 1486200 | 301270 | 1184930 | 1486200 | 1 | 1 | 1486200 |
| 17-17-126-009-0000 | Harrison Imaging - patient parking | Calder Lakeshore Surgical Partners LLC | West Chicago | 77068 | 5-90 | 5-90 | 97610 | 8240 | 105850 | 97610 | 8240 | 105850 | 1 | 1 | 105850 |
| 17-17-126-010-0000 | Harrison Street assemblage (vacant) | Calder Lakeshore Health System | West Chicago | 77068 | 1-00 | 1-00 | 41380 | 0 | 41380 | 41380 | 0 | 41380 | 1 | 1 | 41380 |
| 17-19-221-040-0000 | Blue Island Avenue Clinic | Calder Lakeshore Health System | West Chicago | 77095 | 5-17 | 5-17 | 88910 | 402760 | 491670 | 88910 | 402760 | 491670 | 1 | 1 | 491670 |
| 17-19-221-041-0000 | Blue Island Avenue Clinic - parking | Calder Lakeshore Health System | West Chicago | 77095 | 5-90 | 5-90 | 36120 | 2940 | 39060 | 36120 | 2940 | 39060 | 1 | 1 | 39060 |
| 20-08-301-012-0000 | 49th Street Outpatient Pavilion | Calder Lakeshore Health System | Lake | 72001 | 5-17 | 5-17 | 212640 | 1496380 | 1709020 | 212640 | 1496380 | 1709020 | 0.2082 | 0.2082 | 355851 |
| 20-08-302-018-0000 | 4917 S. Laflin (residence) | Calder Lakeshore Health System | Lake | 72001 | 2-03 | 2-03 | 3640 | 17210 | 20850 | 3640 | 17210 | 20850 | 1 | 1 | 20850 |
| 20-08-302-019-0000 | 4919 S. Laflin (residence) | Calder Lakeshore Health System | Lake | 72001 | 2-05 | 2-05 | 3640 | 21930 | 25570 | 3640 | 21930 | 25570 | 1 | 1 | 25570 |
| 20-08-302-021-0000 | 4925 S. Laflin (two-flat, staff housing) | Calder Lakeshore Health System | Lake | 72001 | 2-11 | 2-11 | 3790 | 26480 | 30270 | 3790 | 26480 | 30270 | 1 | 1 | 30270 |
| 20-08-302-022-0000 | 4927 S. Laflin (vacant lot) | Calder Lakeshore Health System | Lake | 72001 | 1-00 | 1-00 | 3790 | 0 | 3790 | 3790 | 0 | 3790 | 1 | 1 | 3790 |
| 20-08-302-023-0000 | 4929 S. Laflin (vacant lot) | Calder Lakeshore Health System | Lake | 72001 | 1-00 | 1-00 | 3790 | 0 | 3790 | 3790 | 0 | 3790 | 1 | 1 | 3790 |
| 20-08-302-024-0000 | 4933 S. Laflin (vacant lot) | Calder Lakeshore Health System | Lake | 72001 | 1-00 | 1-00 | 4120 | 0 | 4120 | 4120 | 0 | 4120 | 1 | 1 | 4120 |
| 20-08-305-001-0000 | Workforce Training Center | Calder Lakeshore Health System | Lake | 72001 | 5-91 | 5-91 | 131870 | 611240 | 743110 | 131870 | 611240 | 743110 | 1 | 1 | 743110 |
| 10-16-204-051-0000 | Harms Grove MOB | Calder Lakeshore Medical Properties LLC | Niles | 24031 | 5-91 | 5-91 | 498320 | 2611870 | 3110190 | 498320 | 2611870 | 3110190 | 1 | 1 | 3110190 |
| 10-16-204-052-0000 | Harms Grove Ambulatory Surgery Center | Calder Lakeshore Surgical Partners LLC | Niles | 24031 | 5-17 | 5-17 | 287410 | 1742660 | 2030070 | 287410 | 1742660 | 2030070 | 1 | 1 | 2030070 |
| 10-16-204-053-0000 | Harms Grove campus parking | Calder Lakeshore Medical Properties LLC | Niles | 24031 | 5-90 | 5-90 | 174930 | 11280 | 186210 | 174930 | 11280 | 186210 | 1 | 1 | 186210 |
| 10-21-119-046-1003 | Golf Road Medical Condo - Unit 103 | Calder Lakeshore Surgical Partners LLC | Niles | 24031 | 5-99 | 5-99 | 9840 | 71360 | 81200 | 9840 | 71360 | 81200 | 1 | 1 | 81200 |
| 10-21-119-046-1004 | Golf Road Medical Condo - Unit 104 | Calder Lakeshore Surgical Partners LLC | Niles | 24031 | 5-99 | 5-99 | 9840 | 73120 | 82960 | 9840 | 73120 | 82960 | 1 | 1 | 82960 |
| 10-21-119-046-1007 | Golf Road Medical Condo - Unit 107 (community health office) | Calder Lakeshore Health System | Niles | 24031 | 5-99 | 5-99 | 10460 | 77900 | 88360 | 10460 | 77900 | 88360 | 1 | 1 | 88360 |
| 10-21-120-011-0000 | Golf Road excess land | Calder Lakeshore Health System | Niles | 24031 | 1-00 | 1-00 | 38270 | 0 | 38270 | 38270 | 0 | 38270 | 1 | 1 | 38270 |
| 28-15-302-014-0000 | Oakhaven MOB | Calder Lakeshore Medical Properties LLC | Bremen | 13014 | 5-91 | 5-91 | 361480 | 2204630 | 2566110 | 421730 | 2986410 | 3408140 | 1 | 1 | 3408140 |
| 28-15-302-015-0000 | Oakhaven MOB - parking | Calder Lakeshore Medical Properties LLC | Bremen | 13014 | 5-90 | 5-90 | 118220 | 9470 | 127690 | 137930 | 11040 | 148970 | 1 | 1 | 148970 |
| 28-15-302-016-0000 | Oakhaven Immediate Care | Calder Lakeshore Health System | Bremen | 13014 | 5-17 | 5-17 | 142660 | 618340 | 761000 | 166440 | 761820 | 928260 | 1 | 1 | 928260 |
| 28-22-100-033-0000 | Prairie Crossing Distribution Center | Prairie Crossing Supply LLC | Bremen | 13014 | 6-63 | 6-63 | 187430 | 1012860 | 1200290 | 328010 | 2093480 | 2421490 | 1 | 1 | 2421490 |
| 28-22-100-034-0000 | Prairie Crossing trailer lot | Prairie Crossing Supply LLC | Bremen | 13014 | 5-90 | 5-90 | 212870 | 18640 | 231510 | 248350 | 21750 | 270100 | 1 | 1 | 270100 |
| 28-22-101-007-0000 | Prairie Crossing expansion land | Prairie Crossing Supply LLC | Bremen | 13014 | 1-00 | 1-00 | 74310 | 0 | 74310 | 86700 | 0 | 86700 | 1 | 1 | 86700 |
| 28-16-411-020-0000 | Cicero Avenue Cancer Center | Calder Lakeshore Medical Properties LLC | Bremen | 13052 | 5-17 | 5-17 | 298740 | 2418620 | 2717360 | 348530 | 3301270 | 3649800 | 1 | 1 | 3649800 |
| 28-16-411-021-0000 | Cicero Avenue Cancer Center - parking | Calder Lakeshore Medical Properties LLC | Bremen | 13052 | 5-90 | 5-90 | 96380 | 7720 | 104100 | 112440 | 9010 | 121450 | 1 | 1 | 121450 |
| 15-21-205-030-0000 | Broadmoor MOB I | Calder Lakeshore Medical Properties LLC | Proviso | 31027 | 5-91 | 5-91 | 318760 | 2097340 | 2416100 | 366570 | 2713950 | 3080520 | 1 | 1 | 3080520 |
| 15-21-205-031-0000 | Broadmoor MOB I - parking | Calder Lakeshore Medical Properties LLC | Proviso | 31027 | 5-90 | 5-90 | 104520 | 8830 | 113350 | 120200 | 10150 | 130350 | 1 | 1 | 130350 |
| 15-21-206-001-0000 | Broadmoor MOB II | Calder Lakeshore Medical Properties LLC | Proviso | 31027 | 1-00 | 5-91 | 91240 | 0 | 91240 | 262320 | 4187600 | 4449920 | 1 | 0.4137 | 1994724 |
| 15-21-206-002-0000 | Broadmoor MOB II - parking field | Calder Lakeshore Medical Properties LLC | Proviso | 31027 | 1-00 | 5-90 | 52870 | 0 | 52870 | 152010 | 0 | 152010 | 1 | 1 | 152010 |
| 15-21-207-018-0000 | Broadmoor Sleep &amp; Rehabilitation Center | Calder Lakeshore Surgical Partners LLC | Proviso | 31027 | 5-17 | 5-17 | 121390 | 703880 | 825270 | 139600 | 866240 | 1005840 | 1 | 1 | 1005840 |
| 15-28-101-005-0000 | Records &amp; Equipment Warehouse | Prairie Crossing Supply LLC | Proviso | 31027 | 5-93 | 5-93 | 163210 | 588470 | 751680 | 187690 | 799130 | 986820 | 1 | 1 | 986820 |
| 15-22-110-009-0000 | Roosevelt Road Physician Offices | Calder Lakeshore Medical Properties LLC | Proviso | 31066 | 5-17 | 5-17 | 84730 | 391260 | 475990 | 97440 | 478920 | 576360 | 1 | 1 | 576360 |
| 15-22-110-010-0000 | Roosevelt Road Physician Offices - parking | Calder Lakeshore Medical Properties LLC | Proviso | 31066 | 5-90 | 5-90 | 43180 | 3260 | 46440 | 49660 | 3750 | 53410 | 1 | 1 | 53410 |
|   | TOTAL |   |   |   |   |   | 6507330 | 31322960 | 37830290 | 7400275 | 40052430 | 47452705 |   |   | 43644340 |
| Left out: 17-20-116-003-8001, Ashland Pavilion ground-floor pharmacy (leasehold, 2025 AV 186,420). Assessed to Halsted Community Pharmacy LLC, billed direct, and the tenant pays under lease sec. 6.2. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Parcel\_Tax**

| 2026 tax by parcel |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tax = EAV x tax code rate / 100. First installment = 55% of the 2025 tax, as corrected. Second = balance of the 2026 tax. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| PIN | Facility | Entity | Tax code | 2026 AV, full year | 2026 AV taxed | Equalizer | 2026 EAV | 2026 rate per \$100 | 2026 TOTAL TAX | 2025 tax as billed | 2025 tax as corrected | FIRST INSTALLMENT (March 1, 2027) | SECOND INSTALLMENT (later in 2027) | Refund due (first installment above full-year tax) | Change from 2025 bill |
| 17-20-114-021-0000 | Ashland Pavilion MOB | Calder Lakeshore Medical Properties LLC | 77001 | 4532680 | 4532680 | 3.0187 | 13682801 | 6.765 | 925641 | 916337 | 916337 | 503985 | 421656 | 0 | 9304.31 |
| 17-20-114-022-0000 | Ashland Pavilion MOB - surface parking | Calder Lakeshore Medical Properties LLC | 77001 | 203050 | 203050 | 3.0187 | 612947 | 6.765 | 41465.9 | 41049.1 | 41049.1 | 22577 | 18888.9 | 0 | 416.8 |
| 17-20-115-009-0000 | Ashland Garage | Calder Lakeshore Health System | 77001 | 2424320 | 2424320 | 3.0187 | 7318295 | 6.765 | 495083 | 664886 | 490106 | 269558 | 225524 | 0 | -169803 |
| 17-20-202-031-0000 | System Administration Building | Calder Lakeshore Health System | 77001 | 3522610 | 3522610 | 3.0187 | 10633703 | 6.765 | 719370 | 712139 | 712139 | 391676 | 327694 | 0 | 7230.92 |
| 17-17-327-044-0000 | Ogden Specialty Center | Calder Lakeshore Medical Properties LLC | 77001 | 3931725 | 3931725 | 3.0187 | 11868698 | 6.765 | 802917 | 529898 | 529898 | 291444 | 511474 | 0 | 273020 |
| 17-19-408-017-0000 | Western Avenue Family Clinic | Calder Lakeshore Health System | 77001 | 1046240 | 1046240 | 3.0187 | 3158285 | 6.765 | 213658 | 158633 | 158633 | 87248 | 126410 | 0 | 55025.2 |
| 17-17-126-008-0000 | Harrison Imaging Center | Calder Lakeshore Surgical Partners LLC | 77068 | 1486200 | 1486200 | 3.0187 | 4486392 | 6.765 | 303504 | 300454 | 300454 | 165250 | 138255 | 0 | 3050.75 |
| 17-17-126-009-0000 | Harrison Imaging - patient parking | Calder Lakeshore Surgical Partners LLC | 77068 | 105850 | 105850 | 3.0187 | 319529 | 6.765 | 21616.1 | 21398.9 | 21398.9 | 11769.4 | 9846.77 | 0 | 217.28 |
| 17-17-126-010-0000 | Harrison Street assemblage (vacant) | Calder Lakeshore Health System | 77068 | 41380 | 41380 | 3.0187 | 124914 | 6.765 | 8450.43 | 8365.49 | 8365.49 | 4601.02 | 3849.41 | 0 | 84.94 |
| 17-19-221-040-0000 | Blue Island Avenue Clinic | Calder Lakeshore Health System | 77095 | 491670 | 491670 | 3.0187 | 1484204 | 7.225 | 107234 | 105898 | 105898 | 58243.9 | 48989.9 | 0 | 1335.78 |
| 17-19-221-041-0000 | Blue Island Avenue Clinic - parking | Calder Lakeshore Health System | 77095 | 39060 | 39060 | 3.0187 | 117910 | 7.225 | 8519 | 8412.88 | 8412.88 | 4627.08 | 3891.92 | 0 | 106.12 |
| 20-08-301-012-0000 | 49th Street Outpatient Pavilion | Calder Lakeshore Health System | 72001 | 1709020 | 355851 | 3.0187 | 1074207 | 6.765 | 72670.1 | 345500 | 345500 | 190025 | 0 | 117355 | -272829 |
| 20-08-302-018-0000 | 4917 S. Laflin (residence) | Calder Lakeshore Health System | 72001 | 20850 | 20850 | 3.0187 | 62940 | 6.765 | 4257.89 | 3009.63 | 3009.63 | 1655.3 | 2602.59 | 0 | 1248.26 |
| 20-08-302-019-0000 | 4919 S. Laflin (residence) | Calder Lakeshore Health System | 72001 | 25570 | 25570 | 3.0187 | 77188 | 6.765 | 5221.77 | 4499.58 | 4499.58 | 2474.77 | 2747 | 0 | 722.19 |
| 20-08-302-021-0000 | 4925 S. Laflin (two-flat, staff housing) | Calder Lakeshore Health System | 72001 | 30270 | 30270 | 3.0187 | 91376 | 6.765 | 6181.59 | 6119.45 | 6119.45 | 3365.7 | 2815.89 | 0 | 62.14 |
| 20-08-302-022-0000 | 4927 S. Laflin (vacant lot) | Calder Lakeshore Health System | 72001 | 3790 | 3790 | 3.0187 | 11441 | 6.765 | 773.98 | 766.2 | 766.2 | 421.41 | 352.57 | 0 | 7.78 |
| 20-08-302-023-0000 | 4929 S. Laflin (vacant lot) | Calder Lakeshore Health System | 72001 | 3790 | 3790 | 3.0187 | 11441 | 6.765 | 773.98 | 766.2 | 766.2 | 421.41 | 352.57 | 0 | 7.78 |
| 20-08-302-024-0000 | 4933 S. Laflin (vacant lot) | Calder Lakeshore Health System | 72001 | 4120 | 4120 | 3.0187 | 12437 | 6.765 | 841.36 | 832.91 | 832.91 | 458.1 | 383.26 | 0 | 8.45 |
| 20-08-305-001-0000 | Workforce Training Center | Calder Lakeshore Health System | 72001 | 743110 | 743110 | 3.0187 | 2243226 | 6.765 | 151754 | 150229 | 150229 | 82625.9 | 69128.4 | 0 | 1525.39 |
| 10-16-204-051-0000 | Harms Grove MOB | Calder Lakeshore Medical Properties LLC | 24031 | 3110190 | 3110190 | 3.0187 | 9388731 | 8.627 | 809966 | 796915 | 796915 | 438304 | 371662 | 0 | 13050.3 |
| 10-16-204-052-0000 | Harms Grove Ambulatory Surgery Center | Calder Lakeshore Surgical Partners LLC | 24031 | 2030070 | 2030070 | 3.0187 | 6128172 | 8.627 | 528677 | 520159 | 520159 | 286088 | 242590 | 0 | 8518.16 |
| 10-16-204-053-0000 | Harms Grove campus parking | Calder Lakeshore Medical Properties LLC | 24031 | 186210 | 186210 | 3.0187 | 562112 | 8.627 | 48493.4 | 47712.1 | 47712.1 | 26241.6 | 22251.8 | 0 | 781.33 |
| 10-21-119-046-1003 | Golf Road Medical Condo - Unit 103 | Calder Lakeshore Surgical Partners LLC | 24031 | 81200 | 81200 | 3.0187 | 245118 | 8.627 | 21146.3 | 20805.6 | 20805.6 | 11443.1 | 9703.24 | 0 | 340.71 |
| 10-21-119-046-1004 | Golf Road Medical Condo - Unit 104 | Calder Lakeshore Surgical Partners LLC | 24031 | 82960 | 82960 | 3.0187 | 250431 | 8.627 | 21604.7 | 21256.6 | 21256.6 | 11691.1 | 9913.56 | 0 | 348.1 |
| 10-21-119-046-1007 | Golf Road Medical Condo - Unit 107 (community health office) | Calder Lakeshore Health System | 24031 | 88360 | 88360 | 3.0187 | 266732 | 8.627 | 23011 | 22640.2 | 22640.2 | 12452.1 | 10558.9 | 0 | 370.76 |
| 10-21-120-011-0000 | Golf Road excess land | Calder Lakeshore Health System | 24031 | 38270 | 38270 | 3.0187 | 115526 | 8.627 | 9966.43 | 9805.85 | 9805.85 | 5393.22 | 4573.21 | 0 | 160.58 |
| 28-15-302-014-0000 | Oakhaven MOB | Calder Lakeshore Medical Properties LLC | 13014 | 3408140 | 3408140 | 3.0187 | 10288152 | 11.082 | 1140133 | 1,000,436.71 | 1,000,436.71 | 550240 | 589893 | 0 | 139696 |
| 28-15-302-015-0000 | Oakhaven MOB - parking | Calder Lakeshore Medical Properties LLC | 13014 | 148970 | 148970 | 3.0187 | 449696 | 11.082 | 49835.3 | 49781.9 | 49781.9 | 27380 | 22455.3 | 0 | 53.41 |
| 28-15-302-016-0000 | Oakhaven Immediate Care | Calder Lakeshore Health System | 13014 | 928260 | 928260 | 3.0187 | 2802138 | 11.082 | 310533 | 296687 | 296687 | 163178 | 147355 | 0 | 13845.5 |
| 28-22-100-033-0000 | Prairie Crossing Distribution Center | Prairie Crossing Supply LLC | 13014 | 2421490 | 2421490 | 3.0187 | 7309752 | 11.082 | 810067 | 467951 | 467951 | 257373 | 552694 | 0 | 342116 |
| 28-22-100-034-0000 | Prairie Crossing trailer lot | Prairie Crossing Supply LLC | 13014 | 270100 | 270100 | 3.0187 | 815351 | 11.082 | 90357.2 | 90257.6 | 90257.6 | 49641.7 | 40715.5 | 0 | 99.56 |
| 28-22-101-007-0000 | Prairie Crossing expansion land | Prairie Crossing Supply LLC | 13014 | 86700 | 86700 | 3.0187 | 261721 | 11.082 | 29003.9 | 28970.9 | 28970.9 | 15934 | 13069.9 | 0 | 32.99 |
| 28-16-411-020-0000 | Cicero Avenue Cancer Center | Calder Lakeshore Medical Properties LLC | 13052 | 3649800 | 3649800 | 3.0187 | 11017651 | 11.082 | 1,220,976.08 | 1,059,403.89 | 1,059,403.89 | 582672 | 638304 | 0 | 161572 |
| 28-16-411-021-0000 | Cicero Avenue Cancer Center - parking | Calder Lakeshore Medical Properties LLC | 13052 | 121450 | 121450 | 3.0187 | 366621 | 11.082 | 40628.9 | 40585 | 40585 | 22321.8 | 18307.2 | 0 | 43.94 |
| 15-21-205-030-0000 | Broadmoor MOB I | Calder Lakeshore Medical Properties LLC | 31027 | 3080520 | 3080520 | 3.0187 | 9299166 | 9.117 | 847805 | 750864 | 750864 | 412975 | 434830 | 0 | 96941.1 |
| 15-21-205-031-0000 | Broadmoor MOB I - parking | Calder Lakeshore Medical Properties LLC | 31027 | 130350 | 130350 | 3.0187 | 393488 | 9.117 | 35874.3 | 35226.4 | 35226.4 | 19374.5 | 16499.8 | 0 | 647.9 |
| 15-21-206-001-0000 | Broadmoor MOB II | Calder Lakeshore Medical Properties LLC | 31027 | 4449920 | 1994724 | 3.0187 | 6021473 | 9.117 | 548978 | 28355.1 | 28355.1 | 15595.3 | 533382 | 0 | 520623 |
| 15-21-206-002-0000 | Broadmoor MOB II - parking field | Calder Lakeshore Medical Properties LLC | 31027 | 152010 | 152010 | 3.0187 | 458873 | 9.117 | 41835.4 | 16430.7 | 16430.7 | 9036.9 | 32798.6 | 0 | 25404.7 |
| 15-21-207-018-0000 | Broadmoor Sleep &amp; Rehabilitation Center | Calder Lakeshore Surgical Partners LLC | 31027 | 1005840 | 1005840 | 3.0187 | 3036329 | 9.117 | 276822 | 256473 | 256473 | 141060 | 135762 | 0 | 20348.6 |
| 15-28-101-005-0000 | Records &amp; Equipment Warehouse | Prairie Crossing Supply LLC | 31027 | 986820 | 986820 | 3.0187 | 2978914 | 9.117 | 271588 | 233603 | 233603 | 128482 | 143106 | 0 | 37984.2 |
| 15-22-110-009-0000 | Roosevelt Road Physician Offices | Calder Lakeshore Medical Properties LLC | 31066 | 576360 | 576360 | 3.0187 | 1739858 | 9.117 | 158623 | 147926 | 147926 | 81359.2 | 77263.6 | 0 | 10697 |
| 15-22-110-010-0000 | Roosevelt Road Physician Offices - parking | Calder Lakeshore Medical Properties LLC | 31066 | 53410 | 53410 | 3.0187 | 161229 | 9.117 | 14699.2 | 14432.4 | 14432.4 | 7937.79 | 6761.46 | 0 | 266.9 |
|   | TOTAL |   |   | 47452705 | 43644340 |   | 131749168 |   | 11,240,557.39 | 9,935,873.66 | 9,761,094.22 | 5,368,601.85 | 5,989,310.17 | 117355 | 1,304,683.73 |
| First + second - refund = 2026 total tax, for every parcel. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 49th Street: the March bill is computed on the full 2025 tax, which is more than the 76 days of 2026 tax we owe. Shown as billed, with the excess as a refund. If the bill is corrected first, March falls by the refund amount. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The second installment due date is set by the County. Tax year 2025 was due December 15, 2026. I assume tax year 2026 also falls within 2027. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ashland pharmacy leasehold 17-20-116-003-8001 is left out: the tenant is billed and pays. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Bridge**

| Bridges to the 2026 total |   |   |   |
|---|---|---|---|
| Table 1: from the 2025 bills. Table 2: from the draft 2027 budget figure. |   |   |   |
| Table 1. From the 2025 bills to the 2026 total |   |   |   |
| Cause | Amount | Running total | Explanation |
| 2025 bills | 9,935,873.66 | 9,935,873.66 | 42 parcels. Excludes the tenant-paid pharmacy. Includes 49th Street and the two Laflin houses at the bills issued in the sellers' names. |
| Assessed values, at 2025 rates |   |   |   |
| Ashland Garage certificate of error | -174779 | 9,761,094.21 | Building value falls from 2,876,310 to 2,011,760. The 2026 roll carries the same value. |
| 49th Street exempt from March 18 | -273560 | 9,487,534.40 | 76 of 365 days taxable. |
| Sellers' homestead exemptions end, 4917 and 4919 S. Laflin | 1875.16 | 9,489,409.56 | 28,000 of exempt EAV becomes taxable. |
| Incentive step-ups: Ogden, Western Avenue, Prairie Crossing | 551802 | 10,041,211.64 | Assessment levels rise 10% to 15%, 15% to 20% and 10% to 15%. |
| Broadmoor MOB II building | 538388 | 10,579,599.78 | New building, taxed Aug. 3 to Dec. 31. |
| Broadmoor MOB II land and parking lot | 83977.7 | 10,663,577.45 | Land moves from the 10% vacant class to 25%. |
| Reassessment of Bremen and Proviso parcels | 1,408,395.62 | 12,071,973.06 | Assessor final values. For Prairie Crossing, only the part beyond the step-up. |
| State equalizer | 0 | 12,071,973.06 | Held at 3.0187. |
| Tax rates |   |   |   |
| No election levy in an even year | -40842.2 | 12,031,130.82 | 0.031 drops out of every tax code. |
| Chicago agencies | 69796.7 | 12,100,927.53 | Levies up on almost flat values. Schools are most of it. |
| Niles agencies | 32557.1 | 12,133,484.63 | Levies up on almost flat values. |
| Countywide agencies | -28984.8 | 12,104,499.81 | County, Forest Preserve, Water Reclamation District. Reassessed suburban values widen the base. |
| Broadmoor Park and Proviso agencies | -271005 | 11,833,494.85 | Values up 13% to 19% after the Board; levies up far less. |
| Oakhaven and Bremen agencies: wider tax base | -581278 | 11,252,216.47 | Values up 20% to 35% after the Board; levies up far less. |
| Oakhaven and Bremen agencies: Cicero Avenue TIF ended | -124917 | 11,127,299.91 | The whole district now shares the agencies' levies. |
| Oakhaven SD 147½ proposition passed | 113258 | 11,240,557.59 | Measured against the rate the old limit would have allowed. |
| Cents rounding | -0.1965 | 11,240,557.39 | Parcel taxes are rounded to the cent. |
| 2026 total | 11,240,557.39 |   | Agrees to Parcel\_Tax. |
| Table 2. From the draft budget figure to the 2026 total |   |   |   |
| Cause | Amount | Running total | Explanation |
| Draft 2027 budget | 13352533 | 13352533 | C. Little, Nov. 13. Rebuilt to the dollar from the inputs: see Checks. |
| 3% growth allowance | -388909 | 12,963,624.27 | Levy growth is already in the 2026 rates. |
| MOB II building taxed for a full year | -763014 | 12,200,610.33 | The notice carries the full-year building. Owed from Aug. 3 only. |
| Ashland Garage at the uncorrected value | -174779 | 12,025,830.88 | The certificate of error was certified Nov. 4. |
| 49th Street taxed for a full year | -273560 | 11,752,271.07 | Exempt from Mar. 18. |
| Ogden and Western Avenue step-ups missed | 317826 | 12,070,097.56 | Not reassessed, so no notice came and the 2025 values were used. |
| Laflin homestead exemptions left in | 1875.16 | 12,071,972.72 | They belonged to the sellers. |
| 2025 rates used on 2026 values | -831415 | 11,240,557.24 | Reassessment lowers Bremen and Proviso rates. Chicago and Niles rates rise. |
| Rounding | 0.1493 |   |   |
| 2026 total | 11,240,557.39 |   |   |

**Sheet: Bridge\_by\_PIN**

| Bridge from 2025 bill to 2026 tax, by parcel |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Assessed value changes are priced at the 2025 rate and equalizer. The rate change is then priced on the 2026 EAV. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| PIN | Facility | Entity | Tax code | 2025 bill | 2025 rate | Garage certificate of error | 49th Street exempt from Mar. 18 | Homestead exemptions end | Incentive step-ups | MOB II building | MOB II land and lot | Reassessment | Equalizer | Rates | Cents rounding |
| 17-20-114-021-0000 | Ashland Pavilion MOB | Calder Lakeshore Medical Properties LLC | 77001 | 916337 | 6.697 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9304.3 | 0.0053 |
| 17-20-114-022-0000 | Ashland Pavilion MOB - surface parking | Calder Lakeshore Medical Properties LLC | 77001 | 41049.1 | 6.697 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 416.804 | -0.004 |
| 17-20-115-009-0000 | Ashland Garage | Calder Lakeshore Health System | 77001 | 664886 | 6.697 | -174779 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4976.44 | 0.0096 |
| 17-20-202-031-0000 | System Administration Building | Calder Lakeshore Health System | 77001 | 712139 | 6.697 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7230.92 | 0.002 |
| 17-17-327-044-0000 | Ogden Specialty Center | Calder Lakeshore Medical Properties LLC | 77001 | 529898 | 6.697 | 0 | 0 | 0 | 264949 | 0 | 0 | 0 | 0 | 8070.71 | -0.0521 |
| 17-19-408-017-0000 | Western Avenue Family Clinic | Calder Lakeshore Health System | 77001 | 158633 | 6.697 | 0 | 0 | 0 | 52877.6 | 0 | 0 | 0 | 0 | 2147.63 | -0.0152 |
| 17-17-126-008-0000 | Harrison Imaging Center | Calder Lakeshore Surgical Partners LLC | 77068 | 300454 | 6.697 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3050.75 | 0.0034 |
| 17-17-126-009-0000 | Harrison Imaging - patient parking | Calder Lakeshore Surgical Partners LLC | 77068 | 21398.9 | 6.697 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 217.28 | 0.0003 |
| 17-17-126-010-0000 | Harrison Street assemblage (vacant) | Calder Lakeshore Health System | 77068 | 8365.49 | 6.697 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 84.9415 | -0.0015 |
| 17-19-221-040-0000 | Blue Island Avenue Clinic | Calder Lakeshore Health System | 77095 | 105898 | 7.135 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1335.78 | -0.0036 |
| 17-19-221-041-0000 | Blue Island Avenue Clinic - parking | Calder Lakeshore Health System | 77095 | 8412.88 | 7.135 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 106.119 | 0.001 |
| 20-08-301-012-0000 | 49th Street Outpatient Pavilion | Calder Lakeshore Health System | 72001 | 345500 | 6.697 | 0 | -273560 | 0 | 0 | 0 | 0 | 0 | 0 | 730.461 | -0.0507 |
| 20-08-302-018-0000 | 4917 S. Laflin (residence) | Calder Lakeshore Health System | 72001 | 3009.63 | 6.697 | 0 | 0 | 1205.46 | 0 | 0 | 0 | 0 | 0 | 42.7992 | 0.0008 |
| 20-08-302-019-0000 | 4919 S. Laflin (residence) | Calder Lakeshore Health System | 72001 | 4499.58 | 6.697 | 0 | 0 | 669.7 | 0 | 0 | 0 | 0 | 0 | 52.4878 | 0.0022 |
| 20-08-302-021-0000 | 4925 S. Laflin (two-flat, staff housing) | Calder Lakeshore Health System | 72001 | 6119.45 | 6.697 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 62.1357 | 0.0043 |
| 20-08-302-022-0000 | 4927 S. Laflin (vacant lot) | Calder Lakeshore Health System | 72001 | 766.2 | 6.697 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7.7799 | 0.0001 |
| 20-08-302-023-0000 | 4929 S. Laflin (vacant lot) | Calder Lakeshore Health System | 72001 | 766.2 | 6.697 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7.7799 | 0.0001 |
| 20-08-302-024-0000 | 4933 S. Laflin (vacant lot) | Calder Lakeshore Health System | 72001 | 832.91 | 6.697 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8.4572 | -0.0072 |
| 20-08-305-001-0000 | Workforce Training Center | Calder Lakeshore Health System | 72001 | 150229 | 6.697 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1525.39 | -0.0037 |
| 10-16-204-051-0000 | Harms Grove MOB | Calder Lakeshore Medical Properties LLC | 24031 | 796915 | 8.488 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 13050.3 | -0.0061 |
| 10-16-204-052-0000 | Harms Grove Ambulatory Surgery Center | Calder Lakeshore Surgical Partners LLC | 24031 | 520159 | 8.488 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8518.16 | 0.0009 |
| 10-16-204-053-0000 | Harms Grove campus parking | Calder Lakeshore Medical Properties LLC | 24031 | 47712.1 | 8.488 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 781.336 | -0.0057 |
| 10-21-119-046-1003 | Golf Road Medical Condo - Unit 103 | Calder Lakeshore Surgical Partners LLC | 24031 | 20805.6 | 8.488 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 340.714 | -0.004 |
| 10-21-119-046-1004 | Golf Road Medical Condo - Unit 104 | Calder Lakeshore Surgical Partners LLC | 24031 | 21256.6 | 8.488 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 348.099 | 0.0009 |
| 10-21-119-046-1007 | Golf Road Medical Condo - Unit 107 (community health office) | Calder Lakeshore Health System | 24031 | 22640.2 | 8.488 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 370.757 | 0.0025 |
| 10-21-120-011-0000 | Golf Road excess land | Calder Lakeshore Health System | 24031 | 9805.85 | 8.488 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 160.581 | -0.0011 |
| 28-15-302-014-0000 | Oakhaven MOB | Calder Lakeshore Medical Properties LLC | 13014 | 1,000,436.71 | 12.915 | 0 | 0 | 0 | 0 | 0 | 0 | 328278 | 0 | -188582 | 0.0018 |
| 28-15-302-015-0000 | Oakhaven MOB - parking | Calder Lakeshore Medical Properties LLC | 13014 | 49781.9 | 12.915 | 0 | 0 | 0 | 0 | 0 | 0 | 8296.33 | 0 | -8242.93 | 0.0082 |
| 28-15-302-016-0000 | Oakhaven Immediate Care | Calder Lakeshore Health System | 13014 | 296687 | 12.915 | 0 | 0 | 0 | 0 | 0 | 0 | 65208.8 | 0 | -51363.2 | -0.0979 |
| 28-22-100-033-0000 | Prairie Crossing Distribution Center | Prairie Crossing Supply LLC | 13014 | 467951 | 12.915 | 0 | 0 | 0 | 233976 | 0 | 0 | 242128 | 0 | -133988 | 0.0779 |
| 28-22-100-034-0000 | Prairie Crossing trailer lot | Prairie Crossing Supply LLC | 13014 | 90257.6 | 12.915 | 0 | 0 | 0 | 0 | 0 | 0 | 15044.9 | 0 | -14945.4 | 0.0494 |
| 28-22-101-007-0000 | Prairie Crossing expansion land | Prairie Crossing Supply LLC | 13014 | 28970.9 | 12.915 | 0 | 0 | 0 | 0 | 0 | 0 | 4830.43 | 0 | -4797.35 | -0.0927 |
| 28-16-411-020-0000 | Cicero Avenue Cancer Center | Calder Lakeshore Medical Properties LLC | 13052 | 1,059,403.89 | 12.915 | 0 | 0 | 0 | 0 | 0 | 0 | 363526 | 0 | -201954 | -0.0857 |
| 28-16-411-021-0000 | Cicero Avenue Cancer Center - parking | Calder Lakeshore Medical Properties LLC | 13052 | 40585 | 12.915 | 0 | 0 | 0 | 0 | 0 | 0 | 6764.16 | 0 | -6720.16 | -0.0566 |
| 15-21-205-030-0000 | Broadmoor MOB I | Calder Lakeshore Medical Properties LLC | 31027 | 750864 | 10.295 | 0 | 0 | 0 | 0 | 0 | 0 | 206485 | 0 | -109544 | 0.0304 |
| 15-21-205-031-0000 | Broadmoor MOB I - parking | Calder Lakeshore Medical Properties LLC | 31027 | 35226.4 | 10.295 | 0 | 0 | 0 | 0 | 0 | 0 | 5283.18 | 0 | -4635.29 | 0.0108 |
| 15-21-206-001-0000 | Broadmoor MOB II | Calder Lakeshore Medical Properties LLC | 31027 | 28355.1 | 10.295 | 0 | 0 | 0 | 0 | 538388 | 53167.4 | 0 | 0 | -70933 | -0.0222 |
| 15-21-206-002-0000 | Broadmoor MOB II - parking field | Calder Lakeshore Medical Properties LLC | 31027 | 16430.7 | 10.295 | 0 | 0 | 0 | 0 | 0 | 30810.2 | 0 | 0 | -5405.52 | 0.0041 |
| 15-21-207-018-0000 | Broadmoor Sleep &amp; Rehabilitation Center | Calder Lakeshore Surgical Partners LLC | 31027 | 256473 | 10.295 | 0 | 0 | 0 | 0 | 0 | 0 | 56116.7 | 0 | -35768 | -0.0759 |
| 15-28-101-005-0000 | Records &amp; Equipment Warehouse | Prairie Crossing Supply LLC | 31027 | 233603 | 10.295 | 0 | 0 | 0 | 0 | 0 | 0 | 73075.7 | 0 | -35091.6 | 0.0946 |
| 15-22-110-009-0000 | Roosevelt Road Physician Offices | Calder Lakeshore Medical Properties LLC | 31066 | 147926 | 10.295 | 0 | 0 | 0 | 0 | 0 | 0 | 31192.5 | 0 | -20495.5 | 0.0039 |
| 15-22-110-010-0000 | Roosevelt Road Physician Offices - parking | Calder Lakeshore Medical Properties LLC | 31066 | 14432.4 | 10.295 | 0 | 0 | 0 | 0 | 0 | 0 | 2166.1 | 0 | -1899.28 | 0.0747 |
|   | TOTAL |   |   | 9,935,873.66 |   | -174779 | -273560 | 1875.16 | 551802 | 538388 | 83977.7 | 1,408,395.62 | 0 | -831415 | -0.1965 |

… (more columns in the original file)

**Sheet: Sensitivity**

| What would move the total |   |   |   |   |
|---|---|---|---|---|
| Each line changes one thing and leaves the rest of the workbook alone. |   |   |   |   |
| If this happens | Change in 2026 total | New total | Change, % | What it means |
| State equalizer |   |   |   |   |
| 2026 state equalizer comes in 3% above 2025 | 4729.88 | 11,245,287.27 | 0.0004 | Our EAV rises 3%, but levies are fixed in dollars, so rates fall by about as much. All of it would fall in the second installment. |
| Ordinary estimating error |   |   |   |   |
| Board makes no township-wide cuts in the south and west | -357726 | 10,882,831.00 | -0.0318 | A wider base means lower rates. |
| Board cuts twice as deep as in 2023 | 405461 | 11,646,018.23 | 0.0361 | A narrower base means higher rates. This sets the error I quote. |
| Non-PTELL levies not yet adopted repeat 2025 amounts | -40385.9 | 11,200,171.44 | -0.0036 | Chicago, Harms Grove, Broadmoor Park and other funds outside PTELL. |
| Single events, not in the number |   |   |   |   |
| MOB II taxed for the full year (affidavit not filed or not accepted) | 675706 | 11,916,263.86 | 0.0601 | Avoidable. See Actions. |
| MOB II taxed from substantial completion, July 17 | 53677.6 | 11,294,235.00 | 0.0048 | If the Assessor uses the architect's date, not the certificate of occupancy. |
| SD 147½ levies to its full new limit | 439706 | 11,680,263.67 | 0.0391 | Would need a levy about a third larger than the one it published, adopted by Dec. 29. |
| All four Board of Review complaints granted as filed | -693745 | 10,546,812.43 | -0.0617 | Two of five won something in 2023. Detail below. |
| System Administration Building cut to 2,611,000 improvement AV for 2026 | -75645.3 | 11,164,912.05 | -0.0067 | The application covers 2025. This assumes the same value reaches the 2026 roll. |
| Golf Road Unit 107 ruled exempt for all of 2026 | -23011 | 11,217,546.42 | -0.002 | Pending at IDOR, docket 26-16-1187. |
| Board of Review complaints, at 2026 rates |   |   |   |   |
| Oakhaven MOB (28-15-302-014-0000): AV asked for | -232112 | 2714300 |   | Column C is the AV asked for. Source: K. Henderson, Nov. 12. |
| Cicero Avenue Cancer Center (28-16-411-020-0000): AV asked for | -251468 | 2898100 |   | Column C is the AV asked for. Source: K. Henderson, Nov. 12. |
| Broadmoor MOB I (15-21-205-030-0000): AV asked for | -142759 | 2561800 |   | Column C is the AV asked for. Source: K. Henderson, Nov. 12. |

… (the rest is in the original file)

## TY2026\_Property\_Tax\_Memo.docx

[Open the file](output/TY2026_Property_Tax_Memo.docx) · Word document, 40 KB

**Calder Lakeshore Health System**

Memorandum, November 19, 2026

**To:** Christine Little, Vice President, Finance and Controller  
**From:** Kwame Santos, Property Tax & Valuation  
**Cc:** Barbara Owens, Marisol Pena  
**Subject:** 2026 Cook County property tax: accrue \$11,240,557; the draft budget is \$2.1 million too high

The \$13,352,533 in the draft budget does not stand. Replace it with **\$11,240,557**, the 2026 tax bill we will pay in 2027. That is \$1,304,684 (13%) more than the 2025 bills. Accrue the same amount at December 31, less any 2026 tax already accrued this year.

| **Entity**                              | **2026 tax to accrue** | **March 1, 2027** | **Second installment** | **Total paid in 2027** |
|-----------------------------------------|------------------------|-------------------|------------------------|------------------------|
| Calder Lakeshore Health System          | 2,138,299              | 1,278,426         | 977,228                | 2,255,654              |
| Calder Lakeshore Medical Properties LLC | 6,727,872              | 3,011,444         | 3,716,427              | 6,727,872              |
| Calder Lakeshore Surgical Partners LLC  | 1,173,371              | 627,301           | 546,070                | 1,173,371              |
| Prairie Crossing Supply LLC             | 1,201,015              | 451,431           | 749,585                | 1,201,015              |
| **Total**                               | **11,240,557**         | **5,368,602**     | **5,989,310**          | **11,357,912**         |

The cash total is \$117,355 above the accrual. The March bill for 49th Street will be 55% of last year's full-year tax, but the building became exempt on March 18. The excess comes back as a refund. If the bill is corrected before March, March falls by that amount. I assume the second installment falls due within 2027, as this year's did. Figures may be off by \$1 from rounding.

**Check which tax the budget line holds.** My figure is the 2026 tax paid in 2027. If the 2027 budget line is meant to be expense accrued during 2027, it needs the 2027 tax instead. Changes we already know about add \$1,194,112 to that year, mainly a full year of MOB II and further incentive step-ups.

##### Why the draft figure is wrong

| **What the draft did**                                                                                                                                           | **Effect of correcting it** |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------|
| Last year's tax rates on this year's values. When values are reassessed, rates fall: 14% in Bremen and 11% in Proviso. Rates in Chicago and Niles rise 1% to 2%. | −\$831,415                  |
| The new Broadmoor MOB II building taxed for a full year. It opened August 3, so we owe 151 days.                                                                 | −\$763,014                  |
| The 3% growth allowance. Levy growth is already in my 2026 rates.                                                                                                | −\$388,909                  |
| 49th Street taxed for a full year. We owe 76 days.                                                                                                               | −\$273,560                  |
| Ashland Garage at a value the Assessor corrected on November 4.                                                                                                  | −\$174,779                  |
| Left out: Ogden and Western Avenue incentives step down on schedule, so their assessments rise.                                                                  | +\$317,826                  |
| Left out: the sellers' homestead exemptions on two Laflin Street houses end.                                                                                     | +\$1,875                    |
| **Total correction**                                                                                                                                             | **−\$2,111,976**            |

The increase over 2025 is real. Reassessment in Bremen and Proviso adds \$1,408,396, MOB II and its land \$622,366, and incentive step-ups \$551,802. Lower rates, the garage correction and the 49th Street exemption take back \$1,277,880. Last year's projection used the same shortcut and came in 4% over the bills, mostly in Niles, the area reassessed that year.

##### If the state equalizer comes in 3% higher

Our total rises by **\$4,730**, almost nothing. Taxing bodies levy fixed dollar amounts. A higher equalizer raises everyone's taxable value, so rates fall to match. March does not change.

##### How far off this could be

**About \$400,000 either way (3.6%).** The main cause is the Board of Review, which has not ruled on south and west suburban values. I assumed it cuts all property there by the same share as in 2023 (about 6% to 7% in our two townships), which raises rates. No cuts would lower our total by \$357,726; cuts twice as deep would raise it by \$405,461. Most 2026 levies are also still tentative. Four single events fall outside that figure:

| **Event**                                                                                                                 | **Effect on total** |
|---------------------------------------------------------------------------------------------------------------------------|---------------------|
| The Assessor taxes MOB II for the full year because our occupancy affidavit is missing or refused                         | +\$675,706          |
| Oakhaven School District 147½ levies to the full limit voters approved November 3, about a third above its published levy | +\$439,706          |
| We win all four Board of Review complaints as filed (in 2023, two of five won something)                                  | −\$693,745          |
| The System Administration Building correction and the Golf Road Unit 107 exemption both come through for 2026             | −\$98,656           |

##### Calls I made

- **School District 147½:** I used the levy it published, not the new limit. The vote raised the ceiling; the district has not asked for that much.

- **MOB II:** taxed from August 3, the certificate of occupancy. Using July 17, when the architect certified completion, would add \$53,678. The land and parking lot are taxed all year.

- **Pending appeals and exemptions:** no credit taken. Our own parcels stay at the Assessor's final values.

- **49th Street:** I counted January 1 to March 17 as ours to pay. The file does not show whether the seller gave us a credit at closing.

- **Levies not yet posted:** three agencies have not published their 2026 levies. I took each to its legal maximum, where it was in 2025.

- **Cicero Avenue TIF:** it ended last December, so its property now shares the levies of all its taxing bodies. That saves us \$124,917.

- **Ashland pharmacy:** left out, because the tenant is billed and pays.

##### To do before the March 1 installment

| **By**  | **Action**                                                                                                                                                                                                                                                               | **Who**                                |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------|
| Nov. 30 | MOB II: sign the occupancy affidavit and file it with the Assessor. Get the partial-year value confirmed in writing. **\$675,706 at stake.**                                                                                                                             | Keoni Nunez signs; Kai Henderson files |
| Dec. 9  | Ashland Garage, 2025 bill: get a corrected bill before the December 10 payment run. We are set to pay \$306,388; we owe \$131,609. Without a corrected bill, pay in full by December 15 and claim **\$174,779** back. Either way, 2025 tax expense falls by that amount. | Kai Henderson; Marisol Pena            |
| Dec. 31 | 49th Street: have the exemption posted and the March bill corrected (**\$117,355**). File the annual exemption affidavit. Check the 49th Street and Laflin closing statements for seller tax credits.                                                                    | Kai Henderson                          |
| Dec. 31 | 49th Street, 4917 and 4919 S. Laflin: bills still go to the sellers. Change the name and address, and remove the sellers' homestead exemptions.                                                                                                                          | Marisol Pena                           |
| Jan. 8  | Replace tentative levies with those filed by December 29, and update this total.                                                                                                                                                                                         | A. Henry; Kwame Santos                 |
| Feb. 26 | File the annual incentive affidavits for Ogden, Western Avenue and Prairie Crossing.                                                                                                                                                                                     | Kai Henderson                          |
| March 1 | Check each bill against the workbook, then pay \$5,368,602.                                                                                                                                                                                                              | Marisol Pena                           |
