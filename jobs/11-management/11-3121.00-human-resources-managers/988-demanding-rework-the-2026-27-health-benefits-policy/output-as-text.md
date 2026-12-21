# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HB-7\_cost\_workbook\_2026-27.xlsx

[Open the file](output/HB-7_cost_workbook_2026-27.xlsx) · Excel workbook, 1.9 MB

**Sheet: Summary**

| HB-7 for October 1, 2026: net plan cost and tests |   |   |   |   |
|---|---|---|---|---|
| Every figure on this sheet is a formula. Change the yellow cells on Inputs and this page moves. |   |   |   |   |
| Net plan cost, October 2026 to September 2027 | Amount | Over (under) \$36.0M |   |   |
| Today's policy, left to run | 38298804 | 2298804 |   |   |
| Proposed policy | 37,555,384.08 | 1,555,384.08 |   |   |
| Proposed policy with the waiver credit ended | 36,851,478.48 | 851478 |   |   |
| Ceiling proposed in the memo | 37600000 | 1600000 |   |   |
| The six terms, tested on the proposed policy |   |   |   |   |
| Term | Result | Limit | Test | How it is tested |
| 1. Net plan cost | 37,555,384.08 | 36000000 | Move this | Net cost sheet. The one term the memo asks to move. |
| against the proposed ceiling | 37,555,384.08 | 37600000 | Pass |   |
| 2. Full-time staff offered coverage: WSEL | 1 | 0.95 | Pass | Each employer alone, children included. |
| Cobble Row | 1 | 0.95 | Pass |   |
| Basic affordable in every band | 3 | 3 | Pass | Exposure sheet, part 4. |
| No credit for Medicare or TRICARE waivers | 0 | 0 | Pass | Inputs, part 4. |
| 3. Staff under \$22.00 who would pay more | 0 | 0 | Pass | Person by person on Census. |
| 4. Our share, employee only | 0.7041 | 0.69 | Pass | Lathrop cut C-4 (early education, 1,000+ staff), all plans pooled. |
| Our share, family | 0.58 | 0.58 | Pass | Set at the median by design: each 0.1 point is worth about \$16,000. |
| 5. Eligible today who lose eligibility | 0 | 0 | Pass | Flex staff on today's list who would fail the corrected test. Regular staff and executives keep eligibility under 4.1 and 4.4. |
| 6. Waivers still paid the credit | 1207 | 1 | Pass | Of 1,755 paid today. |
| Tolland: largest increase for any one person | 0.1998 | 0.2 | Pass | Past 20% the budget rates no longer stand. Executives pay nothing today and are outside the test. |
| From today's policy to the proposal |   |   |   |   |
| Step | \$ a year |   |   |   |
| Today's policy in 2026-27 | 38298804 |   |   |   |
| Offer to 30+ hour staff with no offer | 248537 |   |   |   |
| Children for Flex staff | 163814 |   |   |   |
| New hires start by day 91 | 408449 |   |   |   |
| Full tobacco refunds | 8550 |   |   |   |
| Basic employee-only at \$174 under \$15.00 | 2736 |   |   |   |
| Waiver credit narrowed to what is lawful | 490570 |   |   |   |
| Executives contribute | -609780 |   |   |   |
| Band 3 contributions | -1456296 |   |   |   |
| Other changes made on Inputs | 0 |   |   |   |
| Proposed policy | 37,555,384.08 |   |   |   |
| Finding your way |   |   |   |   |
| Inputs: contributions, bands, credits, unit prices, targets. Change yellow cells only. |   |   |   |   |
| Net cost: the board's lines, 2025-26, today's policy and the proposal side by side. |   |   |   |   |
| Change by change: each change priced on its own line, with the full bridge. |   |   |   |   |
| Roll-up: census by plan, tier and band; employer share by tier. |   |   |   |   |
| Which term moves: the arithmetic for moving each term. |   |   |   |   |
| Waiver credit: what it saves and loses, by reason, and four options. |   |   |   |   |
| Exposure: what today's policy would cost in penalties. |   |   |   |   |
| Rules and assumptions: each change to HB-7, the rule behind it, and what was assumed. |   |   |   |   |
| Census and Hours test: the source rows, with formulas on the right. |   |   |   |   |
| Quit program: tobacco completions and refunds owed. |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Yellow cells are the ones to change. All contributions, credits and surcharges are dollars a month. |   |   |   |   |   |   |   |   |   |   |   |
| 1. Budget rates and contributions (\$ a month) |   |   |   |   |   |   |   |   |   |   |   |
| Key | Plan | Tier | Budget rate 2025-26 | Budget rate 2026-27 | Today's contribution | Proposed Band 1 | Proposed Band 2 | Proposed Band 3 | 20% limit Band 1 | 20% limit Band 2 | 20% limit Band 3 |
| MEC\|EE | Essential MEC | EE | 118 | 128 | 42 | 42 | 42 | 43 | 43 | 43 | 43 |
| MEC\|EE+SP | Essential MEC | EE+SP | 242 | 262 | 104 | 104 | 104 | 117 | none | 117 | 117 |
| MEC\|EE+CH | Essential MEC | EE+CH | 218 | 236 | 92 | 92 | 92 | 103 | 110 | 103 | 103 |
| MEC\|FAM | Essential MEC | FAM | 343 | 372 | 150 | 150 | 150 | 156 | 173 | 173 | 173 |
| BASIC\|EE | Basic | EE | 657 | 712 | 186 | 174 | 186 | 216 | 216 | 216 | 216 |
| BASIC\|EE+SP | Basic | EE+SP | 1379 | 1495 | 508 | 508 | 508 | 602 | 602 | 602 | 602 |
| BASIC\|EE+CH | Basic | EE+CH | 1216 | 1318 | 424 | 424 | 424 | 501 | 501 | 501 | 501 |
| BASIC\|FAM | Basic | FAM | 1945 | 2108 | 790 | 790 | 790 | 824 | 948 | 941 | 941 |
| CHOICE\|EE | Choice | EE | 801 | 868 | 268 | 268 | 268 | 314 | 314 | 314 | 314 |
| CHOICE\|EE+SP | Choice | EE+SP | 1681 | 1822 | 684 | 684 | 684 | 813 | 843 | 813 | 813 |
| CHOICE\|EE+CH | Choice | EE+CH | 1482 | 1606 | 578 | 578 | 578 | 686 | 686 | 686 | 686 |
| CHOICE\|FAM | Choice | FAM | 2371 | 2570 | 1030 | 1030 | 1030 | 1074 | 1249 | 1229 | 1229 |
| PREMIER\|EE | Premier | EE | 943 | 1022 | 372 | 372 | 372 | 439 | 439 | 439 | 439 |
| PREMIER\|EE+SP | Premier | EE+SP | 1980 | 2146 | 896 | 896 | 896 | 1068 | 1068 | 1068 | 1068 |
| PREMIER\|EE+CH | Premier | EE+CH | 1744 | 1890 | 762 | 762 | 762 | 907 | none | 907 | 907 |
| PREMIER\|FAM | Premier | FAM | 2792 | 3026 | 1340 | 1340 | 1340 | 1397 | 1601 | 1601 | 1601 |
| The 20% limit is the highest contribution that keeps every person enrolled today in that cell within 20% of what they pay now, with credits and surcharges unchanged. Past it, Tolland must re-rate (five weeks). A cell turns red if a proposed figure is over its limit. |   |   |   |   |   |   |   |   |   |   |   |
| 2. Pay bands (hourly rate; salaried = annual salary / 2,080) |   |   |   |   |   |   |   |   |   |   |   |
| Band |   |   | Starts at | Read as |   |   |   |   |   |   |   |
| Band 1 |   |   | 0 | Under Band 2 start |   |   |   |   |   |   |   |
| Band 2 |   |   | 15 | \$15.00 to \$21.99 |   |   |   |   |   |   |   |
| Band 3 |   |   | 22 | \$22.00 and over, executives included |   |   |   |   |   |   |   |
| 3. Credits and surcharges (\$ a month) |   |   |   |   |   |   |   |   |   |   |   |
| Item |   |   |   | Today |   | Proposed Band 1 | Proposed Band 2 | Proposed Band 3 |   |   |   |
| Wellness credit |   |   |   | 35 |   | 35 | 35 | 35 |   |   |   |
| Tobacco surcharge |   |   |   | 50 |   | 50 | 50 | 50 |   |   |   |
| Spouse surcharge |   |   |   | 100 |   | 100 | 100 | 100 |   |   |   |
| Executives contribute (1 = yes, 0 = no) |   |   |   | 0 |   | 1 |   |   |   |   |   |
| 4. Waiver credit |   |   |   |   |   |   |   |   |   |   |   |
| Reason on form |   |   | Waivers in census | Share who enroll if it stops | Paid today | Paid under proposal (Y/N) |   |   |   |   |   |
| OTHER GROUP |   |   | 987 | 0.05 | Y | Y |   |   |   |   |   |
| MEDICAID |   |   | 220 | 0.04 | Y | Y |   |   |   |   |   |
| MEDICARE |   |   | 106 | 0.1 | Y | N |   |   |   |   |   |
| TRICARE |   |   | 20 | 0.05 | Y | N |   |   |   |   |   |
| MARKETPLACE |   |   | 86 | 0.12 | Y | N |   |   |   |   |   |
| NOT STATED |   |   | 336 | 0.38 | Y | N |   |   |   |   |   |
| Credit, \$ a month |   |   | 75 |   |   |   |   |   |   |   |   |
| Tolland price per enrollee, \$ a month |   |   | 548 |   |   |   |   |   |   |   |   |
| Tolland cannot price a smaller credit, so changing \$75 changes the credit paid but not the number who enroll. |   |   |   |   |   |   |   |   |   |   |   |
| 5. Tolland unit prices for changes that move enrollment or start dates |   |   |   |   |   |   |   |   |   |   |   |
| Change |   |   | People | Share | \$ a month | Months | On (1) / off (0) |   |   |   |   |
| Offer to staff at 30+ hours with no offer today |   |   | 97 | 0.34 | 628 | 12 | 1 |   |   |   |   |
| Children for Flex staff now limited to employee-only |   |   | 158 | 0.16 | 540 | 12 | 1 |   |   |   |   |
| Spouses for the same group |   |   | 158 | 0.09 | 690 | 12 | 0 |   |   |   |   |
| Regular new hires start one month sooner |   |   | 1420 | 0.47 | 612 | 1 | 1 |   |   |   |   |
| Adult children 26 to 29 |   |   | 70 | 1 | 415 | 12 | 0 |   |   |   |   |
| Telehealth mental health at no copay |   |   | 3743 | 1 | 3.1 | 12 | 0 |   |   |   |   |
| Tobacco surcharge months to refund |   |   | 171 |   | 50 |   | 1 |   |   |   |   |
| 6. Targets and legal constants |   |   |   |   |   |   |   |   |   |   |   |
| Board ceiling, minute 26-38 |   |   | 36000000 |   |   |   |   |   |   |   |   |
| Ceiling proposed in the memo |   |   | 37600000 |   |   |   |   |   |   |   |   |
| Peer median, employee-only (Lathrop C-4) |   |   | 0.69 |   |   |   |   |   |   |   |   |
| Peer median, family (Lathrop C-4) |   |   | 0.58 |   |   |   |   |   |   |   |   |
| Affordability percentage, plan years beginning in 2026 |   |   | 0.0996 |   |   |   |   |   |   |   |   |
| Hours a month, rate-of-pay safe harbor |   |   | 130 |   |   |   |   |   |   |   |   |
| Offer threshold, each employer |   |   | 0.95 |   |   |   |   |   |   |   |   |

… (6 more rows in the original file)

**Sheet: Net cost**

| Net plan cost, board definition (minute 24-61) |   |   |   |   |
|---|---|---|---|---|
| July 2026 census annualized, WSEL and Cobble Row together. No growth, turnover or hiring adjustment. |   |   |   |   |
| Line | 2025-26, as reported | Today's policy, 2026-27 | Proposed policy, 2026-27 | Basis |
| Enrolled staff | 3743 | 3743 | 3743 | July 13, 2026 census. |
| 1. Plan cost | 50402796 | 54626532 | 54626532 | Enrolled in each plan and tier x budget rate x 12 (Tolland, July 9, 2026). |
| 2. Less employee deductions | -17907228 | -17907228 | -19970568 | Contribution, less wellness credit, plus surcharges, person by person on Census. |
| 3. Plus waiver credits | 1579500 | 1579500 | 1086300 | Proposed: other group coverage and Medicaid only. |
| 4. Net plan cost | 34075068 | 38298804 | 35742264 | Line 1 - line 2 + line 3. |
| 5a. Offer to staff averaging 30+ hours | 0 | 0 | 248537 | Tolland unit price. |
| 5b. Children for Flex staff | 0 | 0 | 163814 | Tolland unit price. |
| 5c. New hires start one month sooner | 0 | 0 | 408449 | Tolland unit price. |
| 5d. Tobacco surcharge refunds | 0 | 0 | 8550 | Tolland unit price. |
| 5e. Waivers who enroll when their credit stops | 0 | 0 | 983770 | Tolland unit price. |
| 5f. Other changes switched on at Inputs | 0 | 0 | 0 | Tolland unit price. |
| 5. Policy changes | 0 | 0 | 1,813,120.08 | Added to line 4, as the board definition requires. |
| Net plan cost, board definition | 34075068 | 38298804 | 37,555,384.08 |   |
| Board ceiling, minute 26-38 |   | 36000000 | 36000000 | October 2026 to September 2027. |
| Over (under) the ceiling |   | 2298804 | 1,555,384.08 |   |
| Ties to the board file |   |   |   |   |
| 2025-26 net plan cost in the board file | 34075068 | Agrees |   |   |
| Deductions on file that differ from HB-7 6.0 | 0 | None |   |   |
| Known costs left out of the figure |   |   |   |   |
| Item | Amount (\$/yr) | Why it is out |   |   |
| First-year Flex and part-time staff now trending at 30+ hours | 90960 | 61 people (Hours test, column O). Their 12-month measurement ends during the year; if all 61 stay over 30 hours, 34% enroll at \$628 for a combined 426 months of coverage. Not yet full-time, so not in the July headcount. |   |   |
| Waiver credit to newly offered staff who decline with evidence | 39626.7 | Tolland's \$628 covers enrollees only. Assumes the same mix of waiver reasons as today. |   |   |
| Waiver credit paid one month sooner to new hires who decline | 38820 | Same reason. |   |   |
| Children of the newly offered, if \$628 is employee-only | 100570 | Read as already inside \$628: an employee-only enrollee is \$548 in Tolland section 4, and 16% x \$540 adds about \$86. |   |   |
| Total if every one of them happens | 269976 |   |   |   |
| Waiver documents at \$4.10 each (HR operations budget) | 7195.5 | Darnell Greene, July 16. Billed to HR operations, not to the plan. |   |   |

**Sheet: Change by change**

| From today's policy to the proposed policy, one line per change |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Both ends are 2026-27 at 2026-27 budget rates. A positive figure adds cost. |   |   |   |   |   |   |   |   |   |
| Line | Change | People | Share | \$ a month | Months | Enrollment or start-date cost (\$) | Credits or deductions (\$) | Net effect on cost (\$) | HB-7 section and basis |
|   | Today's policy carried into 2026-27 |   |   |   |   |   |   | 38298804 |   |
|   | A. Changes the law requires |   |   |   |   |   |   |   |   |
| 1 | Offer coverage to Flex and part-time staff who average 30+ hours | 97 | 0.34 | 628 | 12 | 248537 |   | 248537 | 4.2, 4.3, 6.2. Count from Hours test. |
| 2 | Let Flex staff with employee-only coverage add children | 158 | 0.16 | 540 | 12 | 163814 |   | 163814 | 4.2. 16% of all in the group, today's list. |
| 3 | Start new hires by the 91st day: first of the month after 60 days | 1420 | 0.47 | 612 | 1 | 408449 |   | 408449 | 5.1. One calendar month sooner. |
| 4 | Refund the tobacco surcharge for the full plan year on completing the program | 171 |   | 50 |   | 8550 |   | 8550 | 9.2. "People" is surcharge-months: 38 completers, same volume as 2025-26. |
| 5 | Band 1 contributions (Basic employee-only \$186 to \$174) | 60 |   |   | 12 |   | 2736 | 2736 | 8.1. Keeps Basic affordable at \$13.50 an hour. |
| 6 | Stop the waiver credit: Medicare | 106 | 0.1 | 548 | 12 | 69705.6 | -95400 | -25694.4 | 9.4. Incentive to decline barred by the Medicare Secondary Payer law. |
| 7 | Stop the waiver credit: TRICARE | 20 | 0.05 | 548 | 12 | 6576 | -18000 | -11424 | 9.4. Same bar for TRICARE. |
| 8 | Stop the waiver credit: Marketplace or individual policy | 86 | 0.12 | 548 | 12 | 67864.3 | -77400 | -9535.68 | 9.4. Individual cover does not qualify for a conditional credit. |
| 9 | Stop the waiver credit: reason not stated | 336 | 0.38 | 548 | 12 | 839624 | -302400 | 537224 | 9.4. No evidence of other coverage, so no credit. |
|   | B. Changes to who pays what |   |   |   |   |   |   |   |   |
| 10 | Executives pay Band 3 contributions | 46 |   |   | 12 |   | -609780 | -609780 | 4.4. Free cover for executives only is discriminatory under Code 105(h). |
| 11 | Band 3 (\$22.00 and over) contributions: employee only | 982 |   |   | 12 |   | -520524 | -520524 | 8.1. Raised to Tolland's 20% limit. |
| 12 | Band 3 (\$22.00 and over) contributions: employee + spouse | 278 |   |   | 12 |   | -416508 | -416508 | 8.1. Raised to Tolland's 20% limit. |
| 13 | Band 3 (\$22.00 and over) contributions: employee + child(ren) | 247 |   |   | 12 |   | -305292 | -305292 | 8.1. Raised to Tolland's 20% limit. |
| 14 | Band 3 (\$22.00 and over) contributions: family | 412 |   |   | 12 |   | -213972 | -213972 | 8.1. Held to the 58% peer median. |
| 15 | Band 2 contributions (\$15.00 to \$21.99) | 1718 |   |   | 12 |   | 0 | 0 | 8.1. No change. |
| 16 | Waiver credit kept: other group coverage and Medicaid, with evidence | 1207 |   |   | 12 | 0 | 0 | 0 | 9.4. Set these to N on Inputs to see the credit end. |
|   | C. Priced but not proposed (off on Inputs) |   |   |   |   |   |   |   |   |
| 17 | Spouses for Flex staff | 158 | 0.09 | 690 | 12 | 0 |   | 0 | Not required by the employer mandate. Would cost \$117,742. |
| 18 | Adult children 26 to 29 | 70 | 1 | 415 | 12 | 0 |   | 0 | State age-29 to 31 rules bind insurers, not a self-funded plan. Would cost \$348,600. |
| 19 | Telehealth mental health at no copay | 3743 | 1 | 3.1 | 12 | 0 |   | 0 | Not required, and the plans stay as filed. Would cost \$139,240. |
|   | Proposed policy, net plan cost 2026-27 |   |   |   |   | 1,813,120.08 | -2556540 | 37,555,384.08 |   |
|   | Check: agrees with the Net cost sheet |   |   |   |   |   |   | Agrees |   |

**Sheet: Roll-up**

| Census roll-up by plan and tier |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Counts and dollars are taken from the Census sheet by formula. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Plan | Tier | Enrolled | Band 1 | Band 2 | Band 3 | Executives | Plan cost 2025-26 (\$/yr) | Plan cost 2026-27 (\$/yr) | Deductions today (\$/yr) | Deductions, proposed (\$/yr) | Our share, today's policy | Our share, proposed | Average deduction today (\$/mo) | Average deduction, proposed (\$/mo) | Lowest deduction today, Band 1 |
| Essential MEC | EE | 138 | 4 | 113 | 21 | 0 | 195408 | 211968 | 34572 | 34824 | 0.8369 | 0.8357 | 20.8768 | 21.029 | 7 |
| Essential MEC | EE+SP | 20 | 0 | 14 | 6 | 0 | 58080 | 62880 | 20880 | 21816 | 0.6679 | 0.6531 | 87 | 90.9 | 0 |
| Essential MEC | EE+CH | 33 | 1 | 25 | 7 | 0 | 86328 | 93456 | 27192 | 28116 | 0.709 | 0.6992 | 68.6667 | 71 | 92 |
| Essential MEC | FAM | 21 | 2 | 9 | 10 | 0 | 86436 | 93744 | 35160 | 35880 | 0.6249 | 0.6173 | 139.524 | 142.381 | 115 |
| Basic | EE | 1052 | 19 | 699 | 334 | 0 | 8293968 | 8988288 | 2087424 | 2204928 | 0.7678 | 0.7547 | 165.354 | 174.662 | 151 |
| Basic | EE+SP | 169 | 2 | 79 | 88 | 0 | 2796612 | 3031860 | 1023504 | 1122768 | 0.6624 | 0.6297 | 504.686 | 553.633 | 473 |
| Basic | EE+CH | 240 | 5 | 155 | 80 | 0 | 3502080 | 3795840 | 1168500 | 1242420 | 0.6922 | 0.6727 | 405.729 | 431.396 | 389 |
| Basic | FAM | 185 | 1 | 61 | 123 | 0 | 4317900 | 4679760 | 1769340 | 1819524 | 0.6219 | 0.6112 | 797 | 819.605 | 790 |
| Choice | EE | 739 | 15 | 309 | 413 | 2 | 7103268 | 7697424 | 2184132 | 2419224 | 0.7163 | 0.6857 | 246.294 | 272.804 | 233 |
| Choice | EE+SP | 168 | 1 | 41 | 123 | 3 | 3388896 | 3673152 | 1354440 | 1573272 | 0.6313 | 0.5717 | 671.845 | 780.393 | 799 |
| Choice | EE+CH | 195 | 3 | 84 | 108 | 0 | 3467880 | 3758040 | 1304400 | 1444368 | 0.6529 | 0.6157 | 557.436 | 617.251 | 543 |
| Choice | FAM | 210 | 2 | 24 | 178 | 6 | 5974920 | 6476400 | 2520120 | 2689752 | 0.6109 | 0.5847 | 1000.05 | 1067.36 | 1095 |
| Premier | EE | 287 | 3 | 66 | 214 | 4 | 3247692 | 3519768 | 1190712 | 1382160 | 0.6617 | 0.6073 | 345.735 | 401.324 | 337 |
| Premier | EE+SP | 84 | 1 | 16 | 61 | 6 | 1995840 | 2163168 | 844476 | 1044756 | 0.6096 | 0.517 | 837.774 | 1036.46 | 861 |
| Premier | EE+CH | 70 | 0 | 17 | 52 | 1 | 1464960 | 1587600 | 612576 | 713940 | 0.6141 | 0.5503 | 729.257 | 849.929 | 0 |
| Premier | FAM | 132 | 1 | 6 | 101 | 24 | 4422528 | 4793184 | 1729800 | 2192820 | 0.6391 | 0.5425 | 1092.05 | 1384.36 | 1305 |
| Total |   | 3743 | 60 | 1718 | 1919 | 46 | 50402796 | 54626532 | 17907228 | 19970568 | 0.6722 | 0.6344 | 398.683 | 444.62 |   |
| Employer share by tier, all plans pooled (Lathrop method) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tier |   | Enrolled | Plan cost 2026-27 | Deductions today | Deductions, proposed | Share, today's policy | Share, proposed | Peer median C-4 | Test |   |   |   |   |   |   |
| EE |   | 2216 | 20417448 | 5496840 | 6041136 | 0.7308 | 0.7041 | 0.69 | Pass |   |   |   |   |   |   |
| EE+SP |   | 441 | 8931060 | 3243300 | 3762612 | 0.6369 | 0.5787 | 0.57 | Above |   |   |   |   |   |   |
| EE+CH |   | 538 | 9234936 | 3112668 | 3428844 | 0.6629 | 0.6287 | 0.6 | Above |   |   |   |   |   |   |
| FAM |   | 548 | 16043088 | 6054420 | 6737976 | 0.6226 | 0.58 | 0.58 | Pass |   |   |   |   |   |   |
| The terms cover EE and FAM only. The other two tiers are shown for information. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Deductions by group (\$ a year) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Group |   | Enrolled | Today | Proposed | Change |   |   |   |   |   |   |   |   |   |   |
| Band 1 |   | 60 | 226800 | 224064 | -2736 |   |   |   |   |   |   |   |   |   |   |
| Band 2 |   | 1718 | 6084396 | 6084396 | 0 |   |   |   |   |   |   |   |   |   |   |
| Band 3, EE |   | 982 | 2802456 | 3322980 | 520524 |   |   |   |   |   |   |   |   |   |   |
| Band 3, EE+SP |   | 278 | 2207412 | 2623920 | 416508 |   |   |   |   |   |   |   |   |   |   |
| Band 3, EE+CH |   | 247 | 1582284 | 1887576 | 305292 |   |   |   |   |   |   |   |   |   |   |
| Band 3, FAM |   | 412 | 5003880 | 5217852 | 213972 |   |   |   |   |   |   |   |   |   |   |
| Executives |   | 46 | 0 | 609780 | 609780 |   |   |   |   |   |   |   |   |   |   |
| Total |   | 3743 | 17907228 | 19970568 | 2063340 |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Which term moves**

| Which term has to move |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Each row holds the other terms and takes the moved term as far as Tolland's 20% limit allows. |   |   |   |   |   |   |   |   |   |   |
| 1. Result |   |   |   |   |   |   |   |   |   |   |
| Term moved | Net plan cost (\$) | Over (under) \$36.0M | Our share, EE | Our share, FAM | Reaches \$36.0M? |   |   |   |   |   |
| 1 only: the cost ceiling. Recommended policy | 37,555,384.08 | 1,555,384.08 | 0.7041 | 0.58 | No |   |   |   |   |   |
| 6 only: end the waiver credit | 36,851,478.48 | 851478 | 0.7041 | 0.58 | No |   |   |   |   |   |
| 4 only: let the family share fall below the median | 36,732,412.08 | 732412 | 0.7041 | 0.5287 | No |   |   |   |   |   |
| 3 only: raise staff under \$22.00 to the 20% limit | 36,779,944.08 | 779944 | 0.69 | 0.58 | No |   |   |   |   |   |
| 4 and 6 together | 36,028,506.48 | 28506.5 | 0.7041 | 0.5287 | No |   |   |   |   |   |
| 3 and 6 together | 36,076,038.48 | 76038.5 | 0.69 | 0.58 | No |   |   |   |   |   |
| 3 and 4 together | 35,742,928.08 | -257072 | 0.6893 | 0.5163 | Yes |   |   |   |   |   |
| 2: compliance | Not available |   |   |   |   |   |   |   |   |   |
| 5: plan designs or eligibility | Every Flex employee eligible today is full-time under federal law, so none can be dropped. |   |   |   |   |   |   |   |   |   |
| No single term other than the ceiling gets the plan to \$36.0 million. 3 and 4 together does, by raising deductions up to 20% for staff under \$22.00. 4 and 6 together miss by \$28,506 at today's credits and surcharges; a Band 3 spouse surcharge of \$120 and wellness credit of \$42, with matching … |   |   |   |   |   |   |   |   |   |   |
| 2. Where the gap comes from |   |   |   |   |   |   |   |   |   |   |
| Today's policy in 2026-27, over the ceiling | 2298804 |   |   |   |   |   |   |   |   |   |
| Changes the law requires (lines 1 to 9) | 1,322,656.08 |   |   |   |   |   |   |   |   |   |
| Executives contribute (line 10) | -609780 |   |   |   |   |   |   |   |   |   |
| Band 3 contributions (lines 11 to 14) | -1456296 |   |   |   |   |   |   |   |   |   |
| Other lines | 0 |   |   |   |   |   |   |   |   |   |
| Recommended policy over the \$36.0M ceiling | 1,555,384.08 |   |   |   |   |   |   |   |   |   |
| Could credits and surcharges do more? Letting the Band 3 wellness credit and spouse surcharge move as well, with every person still inside 20%, lowers the result by only about \$56,000 (wellness \$42, spouse \$120). Both stay at today's amounts, which are also the C-4 peer medians. |   |   |   |   |   |   |   |   |   |   |
| 3. Contribution sets used above (\$ a month; yellow cells can be changed) |   |   |   |   |   |   |   |   |   |   |
| Starting point is Inputs. "Term 4" takes Band 3 family to the 20% limit. "Term 3" takes Bands 1 and 2 toward it, holding Basic employee-only affordable (\$174 and \$194), family at 58% and employee-only at 69%. |   |   |   |   |   |   |   |   |   |   |
|   | Plan and tier | Term 4 moved |   |   | Term 3 moved |   |   | Terms 3 and 4 moved |   |   |
|   |   | Band 1 | Band 2 | Band 3 | Band 1 | Band 2 | Band 3 | Band 1 | Band 2 | Band 3 |
|   | Essential MEC EE | 42 | 42 | 43 | 43 | 43 | 43 | 43 | 43 | 43 |
|   | Essential MEC EE+SP | 104 | 104 | 117 | 117 | 117 | 117 | 117 | 117 | 117 |
|   | Essential MEC EE+CH | 92 | 92 | 103 | 103 | 103 | 103 | 103 | 103 | 103 |
|   | Essential MEC FAM | 150 | 150 | 173 | 150 | 150 | 156 | 173 | 173 | 173 |
|   | Basic EE | 174 | 186 | 216 | 174 | 194 | 216 | 174 | 194 | 216 |
|   | Basic EE+SP | 508 | 508 | 602 | 602 | 602 | 602 | 602 | 602 | 602 |
|   | Basic EE+CH | 424 | 424 | 501 | 501 | 501 | 501 | 501 | 501 | 501 |
|   | Basic FAM | 790 | 790 | 941 | 790 | 790 | 824 | 941 | 941 | 941 |
|   | Choice EE | 268 | 268 | 314 | 313 | 313 | 314 | 314 | 314 | 314 |
|   | Choice EE+SP | 684 | 684 | 813 | 813 | 813 | 813 | 813 | 813 | 813 |
|   | Choice EE+CH | 578 | 578 | 686 | 686 | 686 | 686 | 686 | 686 | 686 |
|   | Choice FAM | 1030 | 1030 | 1229 | 1030 | 1030 | 1074 | 1229 | 1229 | 1229 |
|   | Premier EE | 372 | 372 | 439 | 426 | 426 | 439 | 439 | 439 | 439 |
|   | Premier EE+SP | 896 | 896 | 1068 | 1068 | 1068 | 1068 | 1068 | 1068 | 1068 |
|   | Premier EE+CH | 762 | 762 | 907 | 907 | 907 | 907 | 907 | 907 | 907 |
|   | Premier FAM | 1340 | 1340 | 1601 | 1340 | 1340 | 1397 | 1601 | 1601 | 1601 |

**Sheet: Waiver credit**

| Does the waiver credit save money? |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Shares and the \$548 price are from Tolland section 4. Credit figures are dollars a year. |   |   |   |   |   |   |   |
| Reason on form | Waivers | Credit paid now (\$) | Share who would enroll | Cost if they enrolled (\$) | What the credit saves or (loses) (\$) | Lawful to pay under proposal? | Paid under proposal |
| OTHER GROUP | 987 | 888300 | 0.05 | 324526 | -563774 | Yes, with evidence | Y |
| MEDICAID | 220 | 198000 | 0.04 | 57868.8 | -140131 | Yes, with evidence | Y |
| MEDICARE | 106 | 95400 | 0.1 | 69705.6 | -25694.4 | No: Medicare incentive bar | N |
| TRICARE | 20 | 18000 | 0.05 | 6576 | -11424 | No: TRICARE incentive bar | N |
| MARKETPLACE | 86 | 77400 | 0.12 | 67864.3 | -9535.68 | No: individual coverage | N |
| NOT STATED | 336 | 302400 | 0.38 | 839624 | 537224 | No: no evidence | N |
| All waivers | 1755 | 1579500 |   | 1366164 | -213336 |   |   |
| Share who must enroll for \$75 to pay for itself |   |   | 0.1369 |   |   |   |   |
| Reading: the credit costs more than it saves for every group except those who left the reason blank. Those are the people it cannot lawfully be paid to without evidence, unless Basic contributions also fall (option C below). |   |   |   |   |   |   |   |
| Four ways to run the credit |   |   |   |   |   |   |   |
| Option |   | Credit paid (\$) |   | Enrollment cost (\$) | Change in contributions (\$) | Cost of option (\$) | Net plan cost (\$) |
| A. As today, to everyone. Not lawful with these contributions |   | 1579500 |   | 0 | 0 | 1579500 | 37,064,814.48 |
| B. Recommended: with evidence, other group and Medicaid only |   | 1086300 |   | 983770 | 0 | 2,070,069.60 | 37,555,384.08 |
| C. Keep for Marketplace and blank forms, cut Basic employee-only so it stays affordable with \$75 added |   | 1466100 |   | 76281.6 | 429360 | 1,971,741.60 | 37,457,056.08 |
| D. End it for everyone |   | 0 |   | 1366164 | 0 | 1366164 | 36,851,478.48 |
| Keeping the credit (B) instead of ending it (D) costs |   |   |   |   |   | 703906 |   |
| Option C prices lower than B but sits outside Tolland's figures: it cuts some contributions by up to \$87 a month, which would draw in people the unit prices do not count, and it pays \$75 a month to staff who will not say whether they are covered. Not recommended. |   |   |   |   |   |   |   |
| Option C: highest Basic employee-only contribution that is affordable with \$75 added |   |   |   |   |   |   |   |
| Pay band for this option |   | Under \$17.00 | \$17.00 to \$21.99 | \$22.00 and over |   |   |   |
| Enrolled in Basic, employee only |   | 92 | 626 | 334 |   |   |   |
| Contribution under option B (average in group) |   | 183.522 | 186 | 216 |   |   |   |
| Highest contribution with \$75 counted |   | 99 | 145 | 209 |   |   |   |

**Sheet: Exposure**

| What today's policy exposes the Company to if it runs on, October 2026 to September 2027 |   |   |   |   |   |
|---|---|---|---|---|---|
| Assessments and fines are outside the board's net plan cost. 2026 penalty amounts are used for the whole year; the 2027 amounts are indexed separately. |   |   |   |   |   |
| 1. Full-time staff and offers, each employer tested alone |   |   |   |   |   |
|   | WSEL | Cobble Row | Both (not the test) |   | Note |
| Full-time employees, October 1 | 4835 | 760 | 5595 |   | Regular and executive staff, plus Flex and part-time staff averaging 30+ hours of service. |
| Offered coverage for self and children | 4650 | 690 | 5340 |   |   |
| Offered employee-only coverage (Flex) | 110 | 48 | 158 |   | Not an offer for this test, which must reach children to age 26 (54.4980H-4). Even counting Flex staff with no children, Cobble Row would have to show that 32 of its 48 have none. |
| Full-time with no offer | 75 | 22 | 97 |   | Today's run leaves out paid leave, counts FMLA weeks as zero, and never looks at part-time staff. |
| Share offered under today's policy | 0.9617 | 0.9079 | 0.9544 |   | Each employer files its own 1094-C and is tested alone. Together they pass; Cobble Row alone does not. |
| 95% test today | Pass | FAIL |   |   |   |
| Share offered under the proposal | 1 | 1 |   |   | All full-time staff offered, children included. |
| 2. Exposure if HB-7 6.0 runs from October 1, 2026 to September 30, 2027 |   |   |   |   |   |
| Item | People | Rate (\$) | Days or months | Amount (\$) | Basis |
| Cobble Row: penalty (a), fails the 95% offer test | 755 | 3340 | 12 | 2521700 | Code 4980H(a). All 760 full-time staff less Cobble Row's share of the 30-person exclusion (4.1, rounded up to 5). Triggered by one full-time employee getting a Marketplace tax credit; 9 Cobble Row waivers already name Marketplace coverage. Participation Agreement 3.2 puts it on Cobble Row. |
| WSEL: penalty (b), full-time staff with no offer | 75 | 5010 | 12 | 375750 | Code 4980H(b). Upper figure: assumes all of them get a Marketplace tax credit. |
| WSEL: penalty (b), waived, unaffordable offer, Marketplace on form | 37 | 5010 | 12 | 185370 | The \$75 credit is open to anyone who declines, so it counts as part of the price: \$186 + \$75 = \$261. That is unaffordable below \$20.16 an hour. |
| WSEL: penalty (b), same test, reason left blank | 165 | 5010 | 12 | 826650 | Upper figure: assumes all of them get a tax credit. Those with other group coverage or Medicaid cannot get one and are left out. |
| Late start for regular new hires (90-day limit) | 1420 | 100 | 15.0162 | 2,132,300.44 | PHS Act 2708; excise tax Code 4980D. Average days past the 91st day, from actual hire dates April 2025 to March 2026. The \$500,000 cap applies only where there was reasonable cause. |
| Tobacco surcharge kept after the program is completed | 38 | 100 | 228.079 | 866700 | HIPAA wellness rule, 29 CFR 2590.702(f); excise tax Code 4980D. Uses 2025-26 completers and dates as the pattern for next year. The refunds themselves are \$8,550. |
| Credit paid for declining because of Medicare or TRICARE | 126 | 5000 |   | 630000 | 42 USC 1395y(b)(3)(C) and 10 USC 1097c. Per violation, statutory amount before inflation indexing. One violation per person assumed. |
| Total, statutory amounts |   |   |   | 7,538,470.44 |   |
| Employer mandate only (first four lines) |   |   |   | 3909470 |   |
| Overspend against \$36.0M, separate from the above |   |   |   | 2298804 |   |
| These are statutory amounts, not forecasts. Penalty (a) is a formula and is the firm one. The others depend on who claims a tax credit, and on whether a regulator accepts reasonable cause, which is hard to argue once the board has been told. |   |   |   |   |   |
| 3. Already run up in 2025-26 (a new policy does not cure it) |   |   |   |   |   |
| Item | People | Rate (\$) | Months | Amount (\$) | Basis |
| Cobble Row: penalty (a), January to September 2026 | 755 | 3340 | 9 | 1891275 | Assumes the July 2026 counts for each month: last year's run gave the same Flex list. Reported on Cobble Row's 2026 Form 1094-C, due early 2027. |
| Tobacco refunds owed for 2025-26 | 38 | 50 | 171 | 8550 | 38 people, 171 months. Pay through payroll before September 30. A 2025-26 cost, so not in the 2026-27 figure. |
| 4. Affordability of Basic, employee-only, by band (proposed) |   |   |   |   |   |
|   | Band 1 | Band 2 | Band 3 |   | Note |
| Lowest full-time hourly rate in the band | 13.5 | 15 | 22 |   | 9.96% x 130 hours x hourly rate. The wellness credit is ignored and the non-tobacco price is used, as the regulations require. Essential MEC fails minimum value, so Basic is the plan tested. |
| Highest affordable contribution | 174.798 | 194.22 | 284.856 |   |   |
| Basic, employee-only, proposed | 174 | 186 | 216 |   |   |
| Waiver credit that must be added | 0 | 0 | 0 |   |   |
| Result | Affordable | Affordable | Affordable |   |   |

**Sheet: Rules and assumptions**

| What changes in HB-7, the rule behind it, and what was assumed |   |   |   |   |
|---|---|---|---|---|
| 1. Changes to HB-7 and the rule behind each |   |   |   |   |
| Section | What HB-7 6.0 says | The problem and the rule | What 7.0 says | Cost |
| 4.2, 4.3, 6.2 | Only Flex staff are measured. Average = hours worked / 52. Part-time staff are never eligible. | Hours of service include paid leave, and weeks of unpaid FMLA, military or jury leave come out of the average (26 CFR 54.4980H-1(a)(24), -3(d)(6)). Status follows hours, not job class. The July 13 run missed 97 people: 37 Flex and 60 part-time. 27 averaged 30+ on worked hours alone, 56 once paid … | Measures Flex and part-time staff on hours of service. Personal unpaid leave still counts as zero, as the rule allows; 12 more people would qualify if it were taken out. | Line 1 |
| 4.2 | Coverage for Flex staff is for the employee only. | An offer counts toward the 95% test only if it reaches children to the end of the month they turn 26 (54.4980H-4(b), -1(a)(12)). Spouses are not required. Cobble Row stands at 90.8%. | Flex and part-time staff who qualify may cover children in the Basic Plan. | Line 2 |
| 4.4 | Executives come under the 2022 Executive Benefits Schedule: free cover, from the first day of work, no surcharges. | A self-funded plan may not favor the highest paid in eligibility or benefits (Code 105(h)); the executives would owe tax on the excess. Northfork cannot start anyone mid-month. Section 5 of the schedule lets the board change this by approving HB-7, and the later document controls. | Executives have the same eligibility, start date, contributions, credits and surcharges as regular full-time staff. Sections 1.1 to 1.3 of the schedule are replaced. Physical, life, disability and vacation are untouched. | Line 10 (saving) |
| 4.5 | Interns, agency workers and contractors are never eligible. | The mandate looks at who is a common-law employee, whatever the title. | Excluded unless they are the Company's own employees, in which case hours decide. | None in census |
| 5.1, 5.3 | First of the month after 90 days. | No waiting period may pass 90 days (PHS Act 2708; 29 CFR 2590.715-2708). Today 97% of hire dates miss it, by 15 days on average. | First of the month after 60 calendar days, day of hire counted as day 1. Tested on every hire date for four years: never later than day 91. Applies to everyone still waiting on October 1. | Line 3 |
| 6.3 | First-year measurement starts on the first of the month after hire. | For anyone hired on the first of a month, coverage starts a month past the limit of 13 months and a fraction (54.4980H-3(d)(3)(vi)). | Measurement starts on the first of the month on or after hire. Covers part-time hires too. | No cost on the board basis |
| 6.5, 12.2 | Only Flex staff keep coverage when hours fall. | Full-time status set by measurement holds for the whole stability period, whatever the job class. | Anyone found full-time keeps the offer for the plan year while employed. | No cost: the census is annualized |
| 8.1 to 8.3, 8.6 | One contribution table for all. | Basic at \$186 is unaffordable below \$14.37 an hour (9.96% x 130 hours x rate; Rev. Proc. 2025-25). The lowest full-time rate is \$13.50. | Three bands by hourly rate. Basic employee-only is \$174 under \$15.00. If a full-time rate is ever set below \$13.50, the Band 1 figure comes down first. | Lines 5, 11 to 15 |
| 8.5 | All contributions taken before tax. | The part for a domestic partner who is not a tax dependent cannot be pre-tax. | That part is taken after tax. | None |
| 9.1 | Wellness credit, participation only. | Lawful, but the questionnaire needs an ADA notice and may not reward family history answers (29 CFR 1630.14(d), 1635.8(b)(2)). | Says so, and gives another way to earn the credit for anyone who cannot be screened. | None |
| 9.2 | Surcharge stops after the quit program. Money already taken is kept. | Finishing the alternative must earn the full reward for the whole year, and every document that mentions the surcharge must say the alternative exists (29 CFR 2590.702(f)(4)). | Full refund of the plan year's surcharge, the notice, and a doctor's alternative. Completion counts; quitting does not. | Line 4 |
| 9.4 | \$75 to everyone who declines, for any reason. | Three problems. (1) A credit open to all is added to the price of coverage: \$186 + \$75 = \$261, unaffordable under \$20.16 an hour (Notice 2015-87; 2016 proposed regulation on eligible opt-out arrangements). (2) It may not be offered for declining because of Medicare (42 USC 1395y(b)(3)(C)). (3) Nor … | \$75 stays, each year, for staff who show other group coverage or Medicaid for themselves and their tax family. | Lines 6 to 9 |
| 10.2, 10.3 | 30 days to request a change; start dates not stated. | Coverage for a new child must reach back to the birth, adoption or placement (29 CFR 2590.701-6). Northfork can only start on the first of a month. | Coverage for a new child starts on the first day of the month of the event. Other special enrollment starts on the first of the next month. | Not priced: a few part-months a year |
| 11.1 | Coverage kept during FMLA leave only. | New York Paid Family Leave (Workers' Compensation Law 203-c) and the New Jersey Family Leave Act (N.J.S.A. 34:11B-8) also require it. | Names both, and covers any leave protected by law in the four states. | No cost: the census is annualized |
| 11.2 | Coverage ends in the month an unpaid leave of any other kind starts. | Staff with full-time status keep it for the stability period. Ending the offer mid-year exposes the Company to a penalty. | Coverage continues during approved leave to the end of the plan year, on normal contributions. | No cost: the census is annualized |
| 12.3 | Silent. | New York Labor Law 195(6): written notice, within five working days of termination, of the date benefits end. | One rule for all four states. | None |
| 13.3 | Contributions may change by management action. | The board is approving this version, and the plan and cafeteria plan documents must match it. | Board approves contributions and eligibility. Plan documents are amended by the effective date. | None |
| 2. Checked and left as it is |   |   |   |   |
| Section | Item | Why it stands |   |   |
| 9.2 | Tobacco surcharge, against state smokers' rights laws | New Jersey (N.J.S.A. 34:6B-1), Connecticut (C.G.S. 31-40s) and New York (Labor Law 201-d) protect off-duty tobacco use. Position taken: ERISA preempts them as applied to contributions in a self-funded plan (Shaw v. Delta Air Lines, 1983), and New York's statute exempts health coverage price … |   |   |
| 9.3 | Spouse surcharge | No federal bar. It applies to spouses and domestic partners alike and turns on access to other coverage, not on marriage. |   |   |
| 3.5 | Child age limit of 26 | New York, New Jersey and Pennsylvania rules on adult children bind insurers. The plan is self-funded, so ERISA preempts them. Adding ages 26 to 29 would cost \$348,600; not proposed. |   |   |
| 5.2 | 13-week rehire rule | The 26-week rule is for educational organizations. The centers are child care, open 52 weeks a year, and are treated here as ordinary employers. |   |   |
| 4.2 | Flex and part-time staff offered Basic only | Basic meets minimum value, and one affordable minimum-value plan satisfies the mandate. Essential MEC does not meet minimum value and is never counted. |   |   |
| 7.1 | Plan designs | As filed. Telehealth at no copay (\$139,240 a year) is not required. |   |   |
| 8.1 | Contributions that vary by pay | Lower contributions for lower-paid staff do not favor the highly paid under Code 105(h) or 125. |   |   |
| 3. Assumptions |   |   |   |   |
| Cost basis: the July 13, 2026 census, one month x 12, as the board definition says. Everyone enrolled stays in the same plan and tier (Tolland section 2), because no one's deduction rises more than 20%. |   |   |   |   |
| The 97 newly offered staff are priced at Tolland's \$628, read as including children. The child price of \$540 is applied to the 158 staff limited to employee-only coverage today. |   |   |   |   |
| All 336 staff who left the waiver reason blank lose the credit and 38% enroll. Each one who brings evidence instead costs \$900 a year and comes off that count. |   |   |   |   |
| Tobacco refunds: 2026-27 is priced at the 2025-26 volume, 171 surcharge-months at \$50. |   |   |   |   |
| Surcharges for executives are priced at zero. None has been asked about tobacco or spouse coverage until now. |   |   |   |   |
| Pay bands here use the census rate. The live bands are read from the rate on file on September 1, so a raise past \$22.00 before then moves a person to Band 3. No one in that position can rise more than 20%. |   |   |   |   |
| The penalty amounts are those for 2026 (Rev. Proc. 2025-26: \$3,340 and \$5,010). The 9.96% affordability figure applies to the whole plan year because the plan year begins in 2026. |   |   |   |   |
| The 2025-26 figures assume last year's measurement produced the same gaps as this year's, as the payroll note says the Flex list was the same. |   |   |   |   |
| No employment agreement promises an executive free medical coverage. None was in the folder. |   |   |   |   |
| Hires of June 4 to July 2, 2026 who are still waiting on October 1 will already be past day 91. That is a 2025-26 breach that version 7.0 ends but does not undo. |   |   |   |   |
| Northfork's quit program is free to staff, and its questionnaire asks nothing about family medical history. Darnell Greene confirms both before the August 21 site test. |   |   |   |   |
| Rule citations are as of July 2026 and were not re-checked against a legal database. |   |   |   |   |

**Sheet: Census**

| employee\_id | entity | site | state | region | job\_title | staff\_class | hire\_date | sched\_hours | pay\_basis | hourly\_rate | annual\_salary | benefit\_status | plan | tier | wellness\_credit |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| W20413 | WSEL | CT-206 | CT | CT | Relief Teacher | FLEX | 2026-04-03 | 0 | H | 23.35 |   | NOT ELIG |   |   |   |
| W20433 | WSEL | CT-206 | CT | CT | Assistant Teacher | REG | 2025-07-28 | 37.5 | H | 18.15 |   | ELIG | WAIVED |   |   |
| W20700 | WSEL | CT-206 | CT | CT | Assistant Teacher | REG | 2009-01-05 | 35 | H | 17.35 |   | ELIG | CHOICE | EE | Y |
| W21760 | WSEL | CT-206 | CT | CT | Floater | FLEX | 2025-03-04 | 0 | H | 17.45 |   | NOT ELIG |   |   |   |
| W21966 | WSEL | CT-206 | CT | CT | Program Coordinator | REG | 2024-05-13 | 40 | H | 29.55 |   | ELIG | WAIVED |   |   |
| W22030 | WSEL | CT-206 | CT | CT | Relief Teacher | FLEX | 2025-01-22 | 0 | H | 22.55 |   | ELIG-EEONLY | WAIVED |   |   |
| W22312 | WSEL | CT-206 | CT | CT | Lead Teacher | REG | 2019-06-21 | 40 | H | 25.25 |   | ELIG | WAIVED |   |   |
| W22929 | WSEL | CT-206 | CT | CT | Assistant Teacher | REG | 2023-12-21 | 37.5 | H | 19.45 |   | ELIG | WAIVED |   |   |
| W23642 | WSEL | CT-206 | CT | CT | Assistant Teacher | PT | 2017-10-09 | 28 | H | 18.95 |   | NOT ELIG |   |   |   |
| W23847 | WSEL | CT-206 | CT | CT | Lead Teacher | REG | 2018-10-08 | 35 | H | 28.55 |   | ELIG | BASIC | EE | Y |
| W24073 | WSEL | CT-206 | CT | CT | Relief Teacher | FLEX | 2024-03-04 | 0 | H | 20.15 |   | NOT ELIG |   |   |   |
| W24316 | WSEL | CT-206 | CT | CT | Assistant Teacher | REG | 2022-06-20 | 40 | H | 17.65 |   | ELIG | BASIC | EE | Y |
| W25766 | WSEL | CT-206 | CT | CT | Lead Teacher | REG | 2023-07-10 | 32 | H | 22.55 |   | ELIG | BASIC | EE | Y |
| W25830 | WSEL | CT-206 | CT | CT | Relief Teacher | FLEX | 2019-03-20 | 0 | H | 19.15 |   | NOT ELIG |   |   |   |
| W26005 | WSEL | CT-206 | CT | CT | Lead Teacher | REG | 2023-07-21 | 32 | H | 25 |   | ELIG | BASIC | EE | N |
| W26452 | WSEL | CT-206 | CT | CT | Lead Teacher | REG | 2025-05-12 | 32 | H | 29.5 |   | ELIG | WAIVED |   |   |
| W27007 | WSEL | CT-206 | CT | CT | Floater | FLEX | 2023-08-17 | 0 | H | 16.95 |   | NOT ELIG |   |   |   |
| W27153 | WSEL | CT-206 | CT | CT | Teacher Aide | PT | 2020-12-01 | 20 | H | 17.2 |   | NOT ELIG |   |   |   |
| W27203 | WSEL | CT-206 | CT | CT | Assistant Teacher | REG | 2024-02-12 | 40 | H | 20.55 |   | ELIG | CHOICE | EE | Y |
| W27832 | WSEL | CT-206 | CT | CT | Assistant Director | REG | 2018-11-26 | 35 | H | 29.2 |   | ELIG | PREMIER | EE | Y |
| W27939 | WSEL | CT-206 | CT | CT | Assistant Teacher | PT | 2025-03-28 | 25 | H | 19.7 |   | NOT ELIG |   |   |   |
| W29340 | WSEL | CT-206 | CT | CT | Teacher Aide | REG | 2024-03-07 | 40 | H | 17.35 |   | ELIG | CHOICE | EE | Y |
| W31510 | WSEL | CT-206 | CT | CT | Teacher Aide | REG | 2021-03-01 | 40 | H | 16.95 |   | ELIG | WAIVED |   |   |
| W31988 | WSEL | CT-206 | CT | CT | Lead Teacher | REG | 2025-10-08 | 40 | H | 22.7 |   | ELIG | WAIVED |   |   |
| W32294 | WSEL | CT-206 | CT | CT | Teacher Aide | REG | 2018-03-15 | 40 | H | 17.05 |   | ELIG | CHOICE | EE | N |
| W32353 | WSEL | CT-206 | CT | CT | Assistant Teacher | REG | 2016-08-02 | 40 | H | 19.65 |   | ELIG | BASIC | EE+CH | N |
| W32454 | WSEL | CT-206 | CT | CT | Lead Teacher | REG | 2018-04-23 | 40 | H | 23.7 |   | ELIG | CHOICE | EE+SP | N |
| W32755 | WSEL | CT-206 | CT | CT | Cook | PT | 2025-05-27 | 25 | H | 17.1 |   | NOT ELIG |   |   |   |
| W33061 | WSEL | CT-206 | CT | CT | Teacher Aide | REG | 2024-05-31 | 40 | H | 17.3 |   | ELIG | WAIVED |   |   |
| W34645 | WSEL | CT-206 | CT | CT | Center Director | REG | 2018-04-10 | 40 | S |   | 96000 | ELIG | BASIC | EE+CH | Y |
| W34733 | WSEL | CT-206 | CT | CT | Assistant Teacher | REG | 2015-11-23 | 40 | H | 20.9 |   | ELIG | CHOICE | EE | Y |
| W35426 | WSEL | CT-206 | CT | CT | Cook | REG | 2021-04-30 | 40 | H | 17.7 |   | ELIG | WAIVED |   |   |
| W36509 | WSEL | CT-206 | CT | CT | Teacher Aide | PT | 2023-01-05 | 28 | H | 17.35 |   | NOT ELIG |   |   |   |
| W36868 | WSEL | CT-206 | CT | CT | Assistant Teacher | REG | 2022-06-29 | 37.5 | H | 18.5 |   | ELIG | WAIVED |   |   |
| W37693 | WSEL | CT-206 | CT | CT | Center Director | REG | 2025-10-07 | 40 | S |   | 77100 | ELIG | PREMIER | EE | N |
| W38034 | WSEL | CT-206 | CT | CT | Lead Teacher | REG | 2016-09-02 | 40 | H | 22.8 |   | ELIG | CHOICE | FAM | Y |
| W38142 | WSEL | CT-206 | CT | CT | Floater | FLEX | 2025-08-11 | 0 | H | 17.7 |   | NOT ELIG |   |   |   |
| W38165 | WSEL | CT-206 | CT | CT | Teacher Aide | PT | 2021-06-21 | 20 | H | 17.2 |   | NOT ELIG |   |   |   |
| W38211 | WSEL | CT-206 | CT | CT | Assistant Director | REG | 2023-07-26 | 40 | H | 28.5 |   | ELIG | BASIC | EE | Y |
| W38267 | WSEL | CT-206 | CT | CT | Teacher Aide | PT | 2023-09-08 | 24 | H | 16.95 |   | NOT ELIG |   |   |   |
| W39709 | WSEL | CT-206 | CT | CT | Teacher Aide | REG | 2023-10-11 | 40 | H | 17.2 |   | ELIG | BASIC | EE | Y |
| W21307 | WSEL | CT-207 | CT | CT | Assistant Director | REG | 2026-03-16 | 40 | H | 33.5 |   | ELIG | CHOICE | EE+CH | Y |
| W21832 | WSEL | CT-207 | CT | CT | Teacher Aide | REG | 2021-07-05 | 40 | H | 16.95 |   | ELIG | CHOICE | EE | Y |
| W21904 | WSEL | CT-207 | CT | CT | Floater | FLEX | 2021-03-31 | 0 | H | 19.55 |   | ELIG-EEONLY | BASIC | EE | Y |
| W22451 | WSEL | CT-207 | CT | CT | Teacher Aide | PT | 2017-12-11 | 24 | H | 17.05 |   | NOT ELIG |   |   |   |
| W22475 | WSEL | CT-207 | CT | CT | Teacher Aide | REG | 2018-09-17 | 32 | H | 18.05 |   | ELIG | BASIC | EE | Y |
| W23544 | WSEL | CT-207 | CT | CT | Assistant Director | REG | 2024-11-21 | 40 | H | 29 |   | ELIG | CHOICE | EE | Y |
| W23569 | WSEL | CT-207 | CT | CT | Assistant Teacher | REG | 2018-07-02 | 40 | H | 19.95 |   | ELIG | BASIC | FAM | N |
| W24373 | WSEL | CT-207 | CT | CT | Lead Teacher | REG | 2017-03-13 | 40 | H | 22.2 |   | ELIG | WAIVED |   |   |
| W24538 | WSEL | CT-207 | CT | CT | Assistant Teacher | REG | 2022-05-17 | 40 | H | 20.2 |   | ELIG | BASIC | EE | N |
| W25198 | WSEL | CT-207 | CT | CT | Assistant Teacher | REG | 2024-12-12 | 32 | H | 20.45 |   | ELIG | BASIC | EE | Y |
| W25602 | WSEL | CT-207 | CT | CT | Lead Teacher | REG | 2023-03-06 | 35 | H | 25.3 |   | ELIG | BASIC | EE | Y |
| W25748 | WSEL | CT-207 | CT | CT | Lead Teacher | REG | 2024-10-14 | 40 | H | 29.2 |   | ELIG | WAIVED |   |   |
| W26616 | WSEL | CT-207 | CT | CT | Floater | FLEX | 2022-03-14 | 0 | H | 17.05 |   | NOT ELIG |   |   |   |
| W26817 | WSEL | CT-207 | CT | CT | Teacher Aide | REG | 2024-04-26 | 40 | H | 17.8 |   | ELIG | BASIC | EE | Y |
| W27174 | WSEL | CT-207 | CT | CT | Floater | FLEX | 2018-10-22 | 0 | H | 17.45 |   | NOT ELIG |   |   |   |
| W27247 | WSEL | CT-207 | CT | CT | Teacher Aide | REG | 2020-01-29 | 40 | H | 17.2 |   | ELIG | WAIVED |   |   |
| W27553 | WSEL | CT-207 | CT | CT | Lead Teacher | REG | 2023-12-05 | 40 | H | 24.25 |   | ELIG | CHOICE | EE | Y |
| W27831 | WSEL | CT-207 | CT | CT | Assistant Teacher | REG | 2022-02-15 | 30 | H | 20.7 |   | ELIG | CHOICE | EE | Y |

… (6,811 more rows and more columns in the original file)

**Sheet: Hours test**

| Flex and part-time hours: July 14, 2025 to July 12, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns F to J are totals from the biweekly hours file. The rest is formula. |   |   |   |   |   |   |   |   |   |   |   | Count by employer: WSEL | 75 | Newly offered | 97 |
|   |   |   |   |   |   |   |   |   |   |   |   | Count by employer: CRS | 22 |   |   |
| Employee | Entity | Class | Status today | Hire date | Pay periods on file | Hours worked | Paid leave hours | FMLA periods | Personal leave periods | Average, today's 6.2 (worked / weeks) | Average, federal rule | Completed full 26 periods (1/0) | Full-time Oct 1 (1/0) | Over 30 to date, still in first year | Full-time and no offer today |
| C20029 | CRS | FLEX | NOT ELIG | 2024-03-18 | 26 | 1190.75 | 22.75 | 0 | 0 | 22.899 | 23.3365 | 1 | 0 | 0 | 0 |
| C20171 | CRS | FLEX | NOT ELIG | 2020-07-15 | 26 | 1012 | 32.75 | 0 | 0 | 19.4615 | 20.0913 | 1 | 0 | 0 | 0 |
| C20369 | CRS | PT | NOT ELIG | 2023-04-10 | 26 | 1568.25 | 43 | 0 | 0 | 30.1587 | 30.9856 | 1 | 1 | 0 | 1 |
| C20450 | CRS | FLEX | NOT ELIG | 2021-06-25 | 26 | 1262.75 | 56 | 0 | 0 | 24.2837 | 25.3606 | 1 | 0 | 0 | 0 |
| C20461 | CRS | FLEX | ELIG-EEONLY | 2022-11-21 | 26 | 1594 | 95.75 | 0 | 0 | 30.6538 | 32.4952 | 1 | 1 | 0 | 0 |
| C20549 | CRS | PT | NOT ELIG | 2013-02-11 | 26 | 1364.75 | 38.5 | 0 | 0 | 26.2452 | 26.9856 | 1 | 0 | 0 | 0 |
| C20556 | CRS | PT | NOT ELIG | 2022-10-04 | 26 | 1503.25 | 97 | 0 | 0 | 28.9087 | 30.774 | 1 | 1 | 0 | 1 |
| C20779 | CRS | PT | NOT ELIG | 2023-01-09 | 26 | 1326 | 47.5 | 0 | 0 | 25.5 | 26.4135 | 1 | 0 | 0 | 0 |
| C20891 | CRS | FLEX | NOT ELIG | 2019-03-05 | 26 | 1322 | 49.5 | 0 | 0 | 25.4231 | 26.375 | 1 | 0 | 0 | 0 |
| C20901 | CRS | FLEX | NOT ELIG | 2023-09-18 | 26 | 794.5 | 55.75 | 0 | 0 | 15.2788 | 16.351 | 1 | 0 | 0 | 0 |
| C20924 | CRS | FLEX | NOT ELIG | 2026-04-20 | 6 | 264.5 | 9 | 0 | 0 | 22.0417 | 22.7917 | 0 | 0 | 0 | 0 |
| C20942 | CRS | FLEX | NOT ELIG | 2021-09-08 | 26 | 1348.25 | 30.25 | 5 | 0 | 25.9279 | 32.8214 | 1 | 1 | 0 | 1 |
| C20999 | CRS | PT | NOT ELIG | 2018-12-28 | 26 | 1333.75 | 33.5 | 0 | 0 | 25.649 | 26.2933 | 1 | 0 | 0 | 0 |
| C21225 | CRS | FLEX | NOT ELIG | 2020-10-15 | 26 | 1197.5 | 39.75 | 0 | 0 | 23.0288 | 23.7933 | 1 | 0 | 0 | 0 |
| C21250 | CRS | PT | NOT ELIG | 2024-12-27 | 26 | 1094 | 25 | 0 | 0 | 21.0385 | 21.5192 | 1 | 0 | 0 | 0 |
| C21266 | CRS | PT | NOT ELIG | 2025-06-30 | 26 | 1316.5 | 24.75 | 0 | 0 | 25.3173 | 25.7933 | 1 | 0 | 0 | 0 |
| C21275 | CRS | FLEX | ELIG-EEONLY | 2021-03-29 | 26 | 1692 | 82.75 | 0 | 0 | 32.5385 | 34.1298 | 1 | 1 | 0 | 0 |
| C21447 | CRS | FLEX | NOT ELIG | 2025-03-06 | 26 | 780 | 19.25 | 0 | 0 | 15 | 15.3702 | 1 | 0 | 0 | 0 |
| C21543 | CRS | FLEX | ELIG-EEONLY | 2024-07-05 | 26 | 1716.5 | 55.75 | 0 | 0 | 33.0096 | 34.0817 | 1 | 1 | 0 | 0 |
| C21564 | CRS | PT | NOT ELIG | 2025-11-24 | 17 | 706.25 | 21.75 | 0 | 0 | 20.7721 | 21.4118 | 0 | 0 | 0 | 0 |
| C21602 | CRS | FLEX | NOT ELIG | 2026-03-09 | 9 | 547.5 | 7.5 | 0 | 0 | 30.4167 | 30.8333 | 0 | 0 | 1 | 0 |
| C21612 | CRS | PT | NOT ELIG | 2015-08-03 | 26 | 1435.5 | 51 | 0 | 0 | 27.6058 | 28.5865 | 1 | 0 | 0 | 0 |
| C21662 | CRS | FLEX | NOT ELIG | 2022-09-19 | 26 | 1538 | 71 | 0 | 0 | 29.5769 | 30.9423 | 1 | 1 | 0 | 1 |
| C21728 | CRS | PT | NOT ELIG | 2024-06-24 | 26 | 1218 | 65 | 0 | 0 | 23.4231 | 24.6731 | 1 | 0 | 0 | 0 |
| C21731 | CRS | FLEX | ELIG-EEONLY | 2024-10-09 | 26 | 1660.25 | 70.5 | 0 | 0 | 31.9279 | 33.2837 | 1 | 1 | 0 | 0 |
| C21871 | CRS | FLEX | NOT ELIG | 2025-02-14 | 26 | 710.25 | 48 | 0 | 0 | 13.6587 | 14.5817 | 1 | 0 | 0 | 0 |
| C21983 | CRS | FLEX | NOT ELIG | 2020-10-16 | 26 | 650.5 | 58.25 | 0 | 0 | 12.5096 | 13.6298 | 1 | 0 | 0 | 0 |
| C21998 | CRS | FLEX | NOT ELIG | 2022-05-12 | 26 | 962.5 | 56.75 | 0 | 0 | 18.5096 | 19.601 | 1 | 0 | 0 | 0 |
| C22123 | CRS | PT | NOT ELIG | 2026-02-23 | 10 | 639.25 | 13.75 | 0 | 0 | 31.9625 | 32.65 | 0 | 0 | 1 | 0 |
| C22138 | CRS | FLEX | NOT ELIG | 2024-04-25 | 26 | 1357 | 54.5 | 0 | 0 | 26.0962 | 27.1442 | 1 | 0 | 0 | 0 |
| C22209 | CRS | PT | NOT ELIG | 2025-05-28 | 26 | 1067.25 | 38 | 0 | 0 | 20.524 | 21.2548 | 1 | 0 | 0 | 0 |
| C22252 | CRS | FLEX | NOT ELIG | 2023-07-21 | 26 | 861.25 | 58.25 | 0 | 0 | 16.5625 | 17.6827 | 1 | 0 | 0 | 0 |
| C22385 | CRS | PT | NOT ELIG | 2026-05-18 | 4 | 199 | 2.25 | 0 | 0 | 24.875 | 25.1562 | 0 | 0 | 0 | 0 |
| C22410 | CRS | FLEX | NOT ELIG | 2024-12-19 | 26 | 946 | 57 | 0 | 0 | 18.1923 | 19.2885 | 1 | 0 | 0 | 0 |
| C22465 | CRS | PT | NOT ELIG | 2023-05-08 | 26 | 1436 | 32 | 0 | 0 | 27.6154 | 28.2308 | 1 | 0 | 0 | 0 |
| C22500 | CRS | PT | NOT ELIG | 2025-06-23 | 26 | 1499.75 | 104.5 | 0 | 0 | 28.8413 | 30.851 | 1 | 1 | 0 | 1 |
| C22533 | CRS | PT | NOT ELIG | 2024-04-22 | 26 | 1434.5 | 29 | 0 | 0 | 27.5865 | 28.1442 | 1 | 0 | 0 | 0 |
| C22547 | CRS | PT | NOT ELIG | 2025-09-22 | 21 | 1391 | 32.25 | 0 | 0 | 33.119 | 33.8869 | 0 | 0 | 1 | 0 |
| C22752 | CRS | PT | NOT ELIG | 2026-02-02 | 12 | 673.25 | 12.5 | 0 | 0 | 28.0521 | 28.5729 | 0 | 0 | 0 | 0 |
| C22780 | CRS | FLEX | NOT ELIG | 2024-01-08 | 26 | 637.25 | 16.5 | 0 | 0 | 12.2548 | 12.5721 | 1 | 0 | 0 | 0 |
| C22824 | CRS | PT | NOT ELIG | 2025-01-20 | 26 | 1200.25 | 56 | 0 | 0 | 23.0817 | 24.1587 | 1 | 0 | 0 | 0 |
| C22944 | CRS | FLEX | ELIG-EEONLY | 2009-09-10 | 26 | 1597.75 | 51 | 0 | 0 | 30.726 | 31.7067 | 1 | 1 | 0 | 0 |
| C22975 | CRS | FLEX | NOT ELIG | 2025-06-25 | 26 | 1099.5 | 56.5 | 0 | 0 | 21.1442 | 22.2308 | 1 | 0 | 0 | 0 |
| C23014 | CRS | FLEX | NOT ELIG | 2022-11-07 | 26 | 958 | 34.5 | 0 | 0 | 18.4231 | 19.0865 | 1 | 0 | 0 | 0 |
| C23085 | CRS | PT | NOT ELIG | 2021-08-19 | 26 | 994.25 | 63 | 0 | 0 | 19.1202 | 20.3317 | 1 | 0 | 0 | 0 |
| C23189 | CRS | FLEX | ELIG-EEONLY | 2025-02-10 | 26 | 1794.25 | 37.25 | 0 | 0 | 34.5048 | 35.2212 | 1 | 1 | 0 | 0 |
| C23194 | CRS | PT | NOT ELIG | 2025-04-14 | 26 | 1435 | 45.5 | 0 | 0 | 27.5962 | 28.4712 | 1 | 0 | 0 | 0 |
| C23215 | CRS | FLEX | NOT ELIG | 2025-10-03 | 21 | 780.25 | 1.5 | 0 | 0 | 18.5774 | 18.6131 | 0 | 0 | 0 | 0 |
| C23277 | CRS | FLEX | ELIG-EEONLY | 2023-07-26 | 26 | 1665.75 | 49 | 0 | 0 | 32.0337 | 32.976 | 1 | 1 | 0 | 0 |
| C23434 | CRS | PT | NOT ELIG | 2022-04-26 | 26 | 1611 | 48.75 | 0 | 0 | 30.9808 | 31.9183 | 1 | 1 | 0 | 1 |
| C23439 | CRS | PT | NOT ELIG | 2024-07-01 | 26 | 1233 | 63.25 | 0 | 0 | 23.7115 | 24.9279 | 1 | 0 | 0 | 0 |
| C23447 | CRS | PT | NOT ELIG | 2017-02-21 | 26 | 1332 | 17.75 | 0 | 5 | 25.6154 | 25.9567 | 1 | 0 | 0 | 0 |
| C23465 | CRS | PT | NOT ELIG | 2025-03-03 | 26 | 1436.25 | 62.25 | 0 | 0 | 27.6202 | 28.8173 | 1 | 0 | 0 | 0 |
| C23474 | CRS | PT | NOT ELIG | 2024-02-21 | 26 | 1298.5 | 55.5 | 0 | 0 | 24.9712 | 26.0385 | 1 | 0 | 0 | 0 |
| C23549 | CRS | FLEX | NOT ELIG | 2018-04-25 | 26 | 1137 | 41.5 | 0 | 0 | 21.8654 | 22.6635 | 1 | 0 | 0 | 0 |
| C23551 | CRS | FLEX | ELIG-EEONLY | 2023-06-20 | 26 | 1812 | 47.25 | 0 | 0 | 34.8462 | 35.7548 | 1 | 1 | 0 | 0 |

… (1,474 more rows in the original file)

**Sheet: Quit program**

| Tobacco quit program completions, 2025-26 |   |   |   |   |   |
|---|---|---|---|---|---|
| Source: Northfork activity report to July 10, 2026. |   |   |   |   |   |
| Employee | Completed | Months of surcharge paid | Surcharge removed from | Returned so far (\$) | Days unrefunded at Sept 30, 2026 |
| W27293 | 2025-12-11 | 3 | 2026-01-01 | 0 | 273 |
| W39902 | 2025-12-11 | 3 | 2026-01-01 | 0 | 273 |
| W25115 | 2025-12-16 | 3 | 2026-01-01 | 0 | 273 |
| W35428 | 2025-12-18 | 3 | 2026-01-01 | 0 | 273 |
| W24814 | 2025-12-19 | 3 | 2026-01-01 | 0 | 273 |
| W23059 | 2025-12-22 | 3 | 2026-01-01 | 0 | 273 |
| W23285 | 2025-12-23 | 3 | 2026-01-01 | 0 | 273 |
| W29629 | 2025-12-24 | 3 | 2026-01-01 | 0 | 273 |
| W30261 | 2025-12-28 | 3 | 2026-01-01 | 0 | 273 |
| W29594 | 2026-01-07 | 4 | 2026-02-01 | 0 | 242 |
| W38756 | 2026-01-08 | 4 | 2026-02-01 | 0 | 242 |
| W28650 | 2026-01-09 | 4 | 2026-02-01 | 0 | 242 |
| W34412 | 2026-01-11 | 4 | 2026-02-01 | 0 | 242 |
| W38034 | 2026-01-14 | 4 | 2026-02-01 | 0 | 242 |
| W34164 | 2026-01-16 | 4 | 2026-02-01 | 0 | 242 |
| W39628 | 2026-01-17 | 4 | 2026-02-01 | 0 | 242 |
| W29137 | 2026-01-27 | 4 | 2026-02-01 | 0 | 242 |
| W24875 | 2026-01-28 | 4 | 2026-02-01 | 0 | 242 |
| W28237 | 2026-02-03 | 5 | 2026-03-01 | 0 | 214 |
| W27010 | 2026-02-04 | 5 | 2026-03-01 | 0 | 214 |
| W31409 | 2026-02-04 | 5 | 2026-03-01 | 0 | 214 |
| W21094 | 2026-02-05 | 5 | 2026-03-01 | 0 | 214 |
| W28916 | 2026-02-06 | 5 | 2026-03-01 | 0 | 214 |
| W29104 | 2026-02-06 | 5 | 2026-03-01 | 0 | 214 |
| W39633 | 2026-02-07 | 5 | 2026-03-01 | 0 | 214 |
| W30795 | 2026-02-10 | 5 | 2026-03-01 | 0 | 214 |
| W39957 | 2026-02-14 | 5 | 2026-03-01 | 0 | 214 |
| W24023 | 2026-02-17 | 5 | 2026-03-01 | 0 | 214 |
| W37706 | 2026-02-20 | 5 | 2026-03-01 | 0 | 214 |
| W36312 | 2026-02-25 | 5 | 2026-03-01 | 0 | 214 |
| W27551 | 2026-03-07 | 6 | 2026-04-01 | 0 | 183 |
| W25429 | 2026-03-16 | 6 | 2026-04-01 | 0 | 183 |
| W37243 | 2026-03-17 | 6 | 2026-04-01 | 0 | 183 |
| W35723 | 2026-03-18 | 6 | 2026-04-01 | 0 | 183 |
| W26522 | 2026-03-21 | 6 | 2026-04-01 | 0 | 183 |
| W30889 | 2026-03-22 | 6 | 2026-04-01 | 0 | 183 |
| W23848 | 2026-03-23 | 6 | 2026-04-01 | 0 | 183 |
| W33183 | 2026-03-24 | 6 | 2026-04-01 | 0 | 183 |
| Total |   | 171 |   | 0 | 8667 |

## HB-7\_health\_benefits\_policy\_v7.0.docx

[Open the file](output/HB-7_health_benefits_policy_v7.0.docx) · Word document, 44 KB

| **Policy number** | **HB-7**                                                                       |
|-------------------|--------------------------------------------------------------------------------|
| Version           | 7.0, effective October 1, 2026. Replaces version 6.0                           |
| Owner             | Total Rewards, Human Resources                                                 |
| Applies to        | Wickham Street Early Learning, Inc. and its participating employers            |
| Plan              | Wickham Street Early Learning Health Benefits Plan, Plan No. 501 (self-funded) |
| Plan year         | October 1 to September 30                                                      |
| Approved by       | Board of Directors                                                             |

#### 1. Purpose

1.1 This policy says who may enroll in the medical plans, when coverage starts and ends, and what staff pay. The plan document controls on any point about covered services or claims.

1.2 The plan is self-funded and governed by the federal Employee Retirement Income Security Act (ERISA). This policy applies in the same way in Connecticut, New Jersey, New York and Pennsylvania.

#### 2. Participating employers

2.1 Wickham Street Early Learning, Inc. is the plan sponsor. Cobble Row Schools LLC has participated since January 1, 2026. In this policy "the Company" means both.

2.2 Each participating employer is the employer of its own staff. Offers of coverage are tested and reported to the Internal Revenue Service separately for each.

#### 3. Definitions

3.1 Regular full-time staff are scheduled for 30 or more hours a week.

3.2 Regular part-time staff are scheduled for fewer than 30 hours a week.

3.3 Flex staff have no set schedule. They are called in to cover absences, ratios and peak enrollment. Floaters and relief teachers are Flex staff.

3.4 Executives are staff at Level E, Vice President and above.

3.5 Dependents are a spouse, a domestic partner registered with a city or state or shown by affidavit, and children. A child is a biological, adopted, step or foster child, or a child placed for adoption, who is under age 26. Coverage for a child runs to the end of the month in which the child turns 26.

3.6 Hours of service are all hours worked and all hours paid but not worked: vacation, holidays, safe and sick time, jury duty, military duty and any other paid leave.

3.7 Protected unpaid leave is unpaid leave under the federal Family and Medical Leave Act (FMLA), unpaid military leave, and unpaid jury duty.

3.8 Full-time status means the status of an employee who averages 30 or more hours of service a week under section 6.

3.9 The hourly rate is the base rate on file. For salaried staff it is annual salary divided by 2,080. Where an employee has more than one rate, the lowest is used.

#### 4. Eligibility

4.1 Regular full-time staff may enroll themselves and their dependents in any of the four plans.

4.2 Flex and regular part-time staff with full-time status may enroll themselves and their children in the Basic Plan. Spouses and domestic partners are not covered under this section.

4.3 Flex and regular part-time staff without full-time status are not eligible. Extra shifts count toward the average in section 6. A center director who wants a part-time employee moved to a regular full-time schedule submits form HR-12.

4.4 Executives are eligible on the same terms as regular full-time staff. They have the same start date, contributions, credits and surcharges. From October 1, 2026 this policy replaces sections 1.1, 1.2 and 1.3 of the Executive Benefits Schedule (minute CC-22-04). The other sections of the schedule are not changed.

4.5 Interns, agency workers and contractors are not eligible, unless the law treats them as the Company's own employees. Anyone who is the Company's employee, whatever the title, is measured under section 6 as Flex staff are.

4.6 No one who is eligible on September 30, 2026 loses eligibility because of this version.

#### 5. When coverage starts

5.1 Coverage for regular full-time staff and executives starts on the first day of the month after the employee completes 60 calendar days of employment. The first day of employment is day 1. Coverage never starts later than the 91st day of employment.

5.2 An employee who returns within 13 weeks of leaving is reinstated in the same plan on the first of the month after return. After 13 weeks or more, the employee is treated as new.

5.3 An employee who moves from Flex or part-time to regular full-time status starts coverage under section 4.1 on the first of the month after the change, or on the date in section 5.1 counted from the first day of employment, if that is later. Coverage already in force under section 4.2 continues until then.

5.4 A new employee who is expected at hire to average 30 or more hours a week is treated as regular full-time from the first day, whatever the job title.

5.5 Regular full-time staff who are in the waiting period on October 1, 2026 start on the date in section 5.1, or on October 1, 2026 if that date has passed.

#### 6. Measuring hours

6.1 HR Operations measures the hours of every Flex and regular part-time employee of each participating employer. The standard measurement period is 26 biweekly pay periods. The current period runs from July 14, 2025 to July 12, 2026. Coverage based on it runs from October 1, 2026 to September 30, 2027. Each later period starts with the next pay period.

6.2 Average weekly hours are hours of service in the measurement period, divided by the weeks in the period. Weeks of protected unpaid leave are taken out of the weeks before dividing. Weeks of any other unpaid leave stay in and count as zero hours.

6.3 A newly hired Flex or regular part-time employee has an initial measurement period of 12 months. It starts on the first of the month after hire, or on the hire date if that is the first of a month. If the average is 30 hours or more, coverage is offered from the first day of the second month after the period ends and lasts 12 months. For example, a period that ends on June 30 gives coverage from August 1.

6.4 An employee who has worked through a full standard measurement period is also measured under section 6.1. Full-time status under either section is enough.

6.5 Full-time status holds for the whole period of coverage it gives, even if hours fall or the job changes, as long as employment continues.

6.6 HR Operations runs the measurement in July and gives Benefits Operations the list by July 31. The list for October 1, 2026 is made under this version. It replaces the list of July 13, 2026.

#### 7. The plans

7.1 The Company offers four plans through Northfork Benefit Administrators. The Summaries of Benefits and Coverage describe them.

| **Plan**      | **In brief**                        | **Who may enroll**        |
|---------------|-------------------------------------|---------------------------|
| Essential MEC | Preventive care only                | Sections 4.1 and 4.4      |
| Basic         | \$3,000 deductible, 30% coinsurance | Sections 4.1, 4.2 and 4.4 |
| Choice        | \$1,250 deductible, 20% coinsurance | Sections 4.1 and 4.4      |
| Premier       | \$400 deductible, 10% coinsurance   | Sections 4.1 and 4.4      |

#### 8. Contributions

8.1 The monthly contribution depends on plan, coverage tier and pay band. It is the same at every location.

8.2 The pay band is set by the hourly rate on file on September 1 and holds for the plan year. For someone who becomes eligible later, it is set by the hourly rate on file when coverage is offered.

| **Pay band** | **Hourly rate**    |
|--------------|--------------------|
| Band 1       | Under \$15.00      |
| Band 2       | \$15.00 to \$21.99 |
| Band 3       | \$22.00 and over   |

8.3 Monthly contributions from October 1, 2026 to September 30, 2027:

**Band 1: under \$15.00 an hour**

| **Plan**      | **Employee only (EE)** | **Employee + spouse (EE+SP)** | **Employee + child(ren) (EE+CH)** | **Family (FAM)** |
|---------------|------------------------|-------------------------------|-----------------------------------|------------------|
| Essential MEC | \$42                   | \$104                         | \$92                              | \$150            |
| Basic         | \$174                  | \$508                         | \$424                             | \$790            |
| Choice        | \$268                  | \$684                         | \$578                             | \$1,030          |
| Premier       | \$372                  | \$896                         | \$762                             | \$1,340          |

**Band 2: \$15.00 to \$21.99 an hour**

| **Plan**      | **Employee only (EE)** | **Employee + spouse (EE+SP)** | **Employee + child(ren) (EE+CH)** | **Family (FAM)** |
|---------------|------------------------|-------------------------------|-----------------------------------|------------------|
| Essential MEC | \$42                   | \$104                         | \$92                              | \$150            |
| Basic         | \$186                  | \$508                         | \$424                             | \$790            |
| Choice        | \$268                  | \$684                         | \$578                             | \$1,030          |
| Premier       | \$372                  | \$896                         | \$762                             | \$1,340          |

**Band 3: \$22.00 an hour and over, including executives**

| **Plan**      | **Employee only (EE)** | **Employee + spouse (EE+SP)** | **Employee + child(ren) (EE+CH)** | **Family (FAM)** |
|---------------|------------------------|-------------------------------|-----------------------------------|------------------|
| Essential MEC | \$43                   | \$117                         | \$103                             | \$156            |
| Basic         | \$216                  | \$602                         | \$501                             | \$824            |
| Choice        | \$314                  | \$813                         | \$686                             | \$1,074          |
| Premier       | \$439                  | \$1,068                       | \$907                             | \$1,397          |

8.4 The tables show the standard contribution. Section 9 adds or takes away from it.

8.5 Contributions are taken before tax under the Company's cafeteria plan, split over the first two pay dates of the month. The enrollment election is the employee's written authorization for the deduction. The part of a contribution that pays for a domestic partner who is not a tax dependent is taken after tax, and the value of that coverage is added to the employee's taxable pay.

8.6 The employee-only contribution for the Basic Plan is set so that no employee with an offer pays more than 9.96% of the hourly rate times 130 hours a month. The Company does not hire or pay anyone who is eligible at less than \$13.50 an hour unless the Band 1 amount has first been lowered to stay within this limit. Before an eligible employee's rate is cut during the plan year, HR Operations confirms that the amount for that employee's band is still within it.

#### 9. Credits and surcharges

The amounts below are the same in every pay band, plan and tier.

| **Item**          | **Monthly amount** | **Effect**                            |
|-------------------|--------------------|---------------------------------------|
| Wellness credit   | \$35               | Lowers the contribution               |
| Tobacco surcharge | \$50               | Raises the contribution               |
| Spouse surcharge  | \$100              | Raises the contribution               |
| Waiver credit     | \$75               | Paid to the employee as taxable wages |

9.1 Wellness credit, \$35 a month. Paid to an enrolled employee who completes a biometric screening and health questionnaire by September 15, or within 60 days of first enrolling. Taking part is voluntary. The credit does not depend on the results. The questionnaire may not ask about family medical history, and the Company receives results only in a form that does not identify anyone. An employee who cannot be screened for a medical reason may earn the credit another way by writing to Benefits Operations.

9.2 Tobacco surcharge, \$50 a month. Charged to an enrolled employee who used tobacco in the 60 days before enrollment.

> \(a\) Any such employee can avoid the surcharge by completing the Northfork quit program. The program is free to the employee and open all year. Completing it is enough. The employee does not have to stop using tobacco.
>
> \(b\) An employee who completes the program at any time in the plan year pays no tobacco surcharge for that plan year. The surcharge stops on the first of the next month. Every amount taken since October 1, or since coverage started if later, is returned through payroll within 30 days.
>
> \(c\) If the employee's doctor says the program is not suitable, the Company will follow the doctor's recommendation for another way to avoid the surcharge. Requests go to benefits@wickhamstreetlearning.com. Every notice that mentions the surcharge repeats (a), (b) and (c).

9.3 Spouse surcharge, \$100 a month. Charged when an enrolled spouse or domestic partner could have group coverage through that person's own employer and has declined it.

9.4 Waiver credit, \$75 a month. Paid through payroll to an eligible employee who declines medical coverage and shows that other qualifying coverage is in force for the plan year. The credit is taxable pay.

> \(a\) Qualifying coverage is group coverage through a spouse, a parent or another job, or Medicaid or CHIP. It must cover the employee and everyone the employee expects to include on the federal tax return for the year.
>
> \(b\) The employee returns the waiver form, signs the statement on it that (a) is met, and gives a copy of a coverage card or letter. This is done each year at open enrollment, or when first declining. The credit starts on the first of the month after the form and evidence are complete.
>
> \(c\) The credit ends when the employee enrolls or the other coverage ends. It is not paid if the Company knows, or has reason to know, that the other coverage is not in force.
>
> \(d\) The credit is not paid for declining because of Medicare, TRICARE, or coverage bought individually, including through a Marketplace. An employee with qualifying coverage under (a) is not refused the credit for also having Medicare or TRICARE. No one acting for the Company may encourage an employee to decline coverage because of Medicare or TRICARE.
>
> \(e\) Waiver credits under version 6.0 end on September 30, 2026. A new form and evidence are needed for October 1, 2026.

#### 10. Enrollment and changes

10.1 Open enrollment is held before each plan year. For the plan year that starts October 1, 2026 it runs from August 31 to September 18, 2026. Elections hold for the plan year.

10.2 An employee may change an election during the year after a qualifying change in status. This includes losing other coverage, marriage, birth, adoption and placement for adoption. The request must be made within 30 days, or within 60 days when the change is gaining or losing Medicaid or CHIP, or becoming eligible for state premium assistance.

10.3 Coverage after a birth, adoption or placement starts on the first day of the month in which it happens, and the contribution for the new tier applies from the same date. Coverage after any other change starts on the first of the month after the request.

10.4 An eligible employee who does not respond is treated as having declined coverage. No waiver credit is paid without the form and evidence in section 9.4.

#### 11. Coverage during leave

11.1 Coverage continues on the same terms, for the full length of the leave, during leave under the federal FMLA, New York Paid Family Leave, the New Jersey Family Leave Act, and any other leave during which federal or state law requires coverage to continue.

11.2 During any other approved leave, paid or unpaid, coverage continues on the same terms to the end of the plan year in which the leave starts, as long as employment continues. If the employee is not eligible for the next plan year, continuation coverage under COBRA is offered from the date coverage ends.

11.3 Coverage during military service follows the Uniformed Services Employment and Reemployment Rights Act.

11.4 An employee on leave pays the normal contribution by payroll deduction while paid, and by check or bank debit while unpaid. If payment is more than 30 days late, coverage ends after 15 days' written notice. An employee who returns from leave protected by law is restored to the same coverage on return.

#### 12. When coverage ends

12.1 Coverage ends on the last day of the month in which employment ends, or in which the employee stops being eligible. COBRA notices are sent by Northfork.

12.2 An enrolled regular full-time employee or executive who moves to a part-time or Flex schedule keeps the same coverage to the end of the plan year, as long as employment continues. Eligibility for the next plan year is decided under section 6. Staff with full-time status keep coverage as section 6.5 says.

12.3 Within five working days after employment ends, the Company tells the employee in writing the date employment ended and the date coverage ends. This applies in every state.

#### 13. Administration

13.1 Benefits Operations (benefits@wickhamstreetlearning.com) runs this policy. Appeals about eligibility go to the Chief Human Resources Officer within 60 days. Appeals about claims follow the plan document.

13.2 No one may cut an employee's hours, change a schedule or treat an employee worse in order to prevent eligibility, or because the employee enrolled, asked about coverage or received a Marketplace tax credit.

13.3 The Board of Directors approves changes to eligibility, contributions, credits and surcharges. Changes to contributions take effect at the start of a plan year. The plan document and the cafeteria plan are amended to match this policy on or before its effective date.

#### 14. Revision history

| **Version** | **Effective**   | **Change**                                                                                                                                                                                                                                                                                                                                              |
|-------------|-----------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1.0         | October 1, 2014 | First issue                                                                                                                                                                                                                                                                                                                                             |
| 2.0         | October 1, 2017 | Choice Plan added. Spouse surcharge added                                                                                                                                                                                                                                                                                                               |
| 3.0         | October 1, 2019 | Waiver credit added. Tobacco surcharge added                                                                                                                                                                                                                                                                                                            |
| 4.0         | October 1, 2021 | Flex staff made eligible for the Basic Plan                                                                                                                                                                                                                                                                                                             |
| 4.1         | March 3, 2022   | Executive Benefits Schedule added by reference                                                                                                                                                                                                                                                                                                          |
| 5.0         | October 1, 2023 | Essential MEC Plan added. Wellness credit raised from \$25 to \$35                                                                                                                                                                                                                                                                                      |
| 5.1         | October 1, 2025 | Contributions updated                                                                                                                                                                                                                                                                                                                                   |
| 6.0         | January 1, 2026 | Cobble Row Schools LLC added as a participating employer                                                                                                                                                                                                                                                                                                |
| 7.0         | October 1, 2026 | Contributions set by pay band. Coverage starts after 60 days. Part-time staff measured with Flex staff on hours of service, with coverage for children. Executives on standard terms. Full refund of the tobacco surcharge on completing the quit program. Waiver credit paid on evidence of other coverage. Leave and special enrollment rules updated |

Approved by the Board of Directors of Wickham Street Early Learning, Inc.

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Board minute number Date of vote

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Selam Wallace, Chief Human Resources Officer Date signed

## Memo\_to\_K\_Morris\_HB-7\_2026-07-27.docx

[Open the file](output/Memo_to_K_Morris_HB-7_2026-07-27.docx) · Word document, 41 KB

**MEMORANDUM**

**To:** Kathleen Morris, Operating Partner, Ravensmere Capital Partners  
**From:** Soo-ah Mills, HR Manager, Total Rewards, Wickham Street Early Learning, Inc.  
**Date:** July 27, 2026  
**Subject:** HB-7 for October 1: recommendation

#### 1. Recommendation

Ask the board to approve HB-7 version 7.0 and to **raise the net plan cost ceiling from \$36.0 million to \$37.6 million**. On the board's definition the new policy costs **\$37,555,384**. It meets your terms 2 to 6. It costs \$743,420 less than today's policy left to run (\$38,298,804), and it ends the employer-mandate exposure from October 1.

| **Board definition, \$ a year**       | **2025-26**    | **Today's policy, 2026-27** | **Version 7.0, 2026-27** |
|---------------------------------------|----------------|-----------------------------|--------------------------|
| Plan cost                             | 50,402,796     | 54,626,532                  | 54,626,532               |
| Less employee deductions              | (17,907,228)   | (17,907,228)                | (19,970,568)             |
| Plus waiver credits                   | 1,579,500      | 1,579,500                   | 1,086,300                |
| Plus policy changes at Tolland prices | 0              | 0                           | 1,813,120                |
| **Net plan cost**                     | **34,075,068** | **38,298,804**              | **37,555,384**           |

Your six terms cannot all be met. The ceiling is the one I would move, because it is the only one that closes the gap by itself.

#### 2. Why the ceiling, and not another term

| **How the gap arises**                                                                              | **\$**        |
|-----------------------------------------------------------------------------------------------------|---------------|
| Today's policy at 2026-27 rates, over \$36.0 million (rates rise 8.4% on average)                   | 2,298,804     |
| Changes the law requires (section 4)                                                                | 1,322,656     |
| Executives start to contribute                                                                      | (609,780)     |
| Staff at \$22.00 and over pay more, as far as Tolland's 20% limit and your family-tier median allow | (1,456,296)   |
| **Over the ceiling with every other term met**                                                      | **1,555,384** |

| **Move only this term, as far as it will go** | **Net cost**     | **Over \$36.0M** | **What it takes**                                        |
|-----------------------------------------------|------------------|------------------|----------------------------------------------------------|
| **1. Cost ceiling (recommended)**             | **\$37,555,384** | **\$1,555,384**  | **Board raises the ceiling**                             |
| 3\. No increase under \$22.00                 | \$36,779,944     | \$779,944        | Up to 20% more from the 1,778 lowest-paid enrolled staff |
| 4\. Peer median, family                       | \$36,732,412     | \$732,412        | Family share falls to 52.9%, against a median of 58%     |
| 6\. Waiver credit, ended                      | \$36,851,478     | \$851,478        | 1,755 staff lose \$75 a month                            |

Term 2 is not ours to move. Term 5 does not help: every Flex employee eligible today is full-time under federal law, so none can be dropped. Contributions cannot go past the 20% limit, because Tolland would need five weeks to re-rate and Northfork needs the table by August 7.

If the board will not go above \$36.0 million, two terms have to move. I would choose 4 and 6 and leave the lowest-paid alone. With a \$120 spouse surcharge and \$42 wellness credit at \$22.00 and over, that pair comes to about \$35.94 million. Families at that pay level would pay up to \$288 a month more, and I would need to recut the table before August 7.

#### 3. The waiver credit loses money

Today we pay \$1,579,500 a year. On Tolland's figures, stopping it would bring \$1,366,164 of new enrollment. **So the credit loses \$213,336 a year.** At \$75 it pays for itself only if 13.7% of a group would otherwise enroll. Only the 336 people who left the reason blank pass that mark (38%).

Those are people we can no longer pay without evidence of other coverage. A credit open to everyone counts as part of the price of coverage, which makes our cheapest qualifying plan unaffordable for anyone under \$20.16 an hour. We also may not pay people to decline because of Medicare or TRICARE. I kept the credit, as you asked, for staff who show other group coverage or Medicaid. Keeping it in that form **costs \$703,906 a year more than ending it**. I would end it. To do so, take out section 9.4 and its mentions in sections 9, 10.4 and 14, and set the ceiling at \$36.9 million. I left it in because you set it as a term, and ending it does not get us to \$36.0 million.

One other version is lawful: keep paying the blank-form group and cut Basic, employee-only, to \$99 or \$145 for staff under \$22.00. It prices \$98,328 lower than version 7.0. I do not recommend it. Cuts that large fall outside Tolland's prices, and we would be paying people who will not say whether they are covered.

#### 4. What changes and why

| **Change in HB-7**                                                                  | **Why**                                                                         | **Cost a year** |
|-------------------------------------------------------------------------------------|---------------------------------------------------------------------------------|-----------------|
| Offer coverage to 97 more people (37 Flex, 60 part-time) averaging 30+ hours        | Our test ignored paid leave and FMLA weeks, and never looked at part-time staff | \$248,537       |
| Flex staff may cover children                                                       | An employee-only offer does not count toward the 95% offer test                 | \$163,814       |
| Coverage starts the first of the month after 60 days, not 90                        | Federal limit is 90 days; we run about 15 days over                             | \$408,449       |
| Quit program completion refunds the full year's tobacco surcharge                   | Federal wellness rule requires the full reward                                  | \$8,550         |
| Basic, employee-only, drops from \$186 to \$174 under \$15.00 an hour               | \$186 is unaffordable at our lowest rate, \$13.50                               | \$2,736         |
| Waiver credit only with evidence; not for Medicare, TRICARE or individual coverage  | Section 3 above. 548 people lose it, 374 of them paid under \$22.00             | \$490,570       |
| All 46 executives pay standard contributions, about \$13,300 a year each on average | Free cover for executives alone is discriminatory in a self-funded plan         | (\$609,780)     |
| Staff at \$22.00 and over pay about \$63 a month more on average; the most is \$172 | Pays for the above. No one rises more than 20%                                  | (\$1,456,296)   |

Our share of cost is 70.4% for employee-only (median 69%) and 58.0% for family (median 58%). Family is set at the median on purpose, so any cut to a family contribution is safe and any increase breaks term 4. The tobacco surcharge stays. Three of our states protect off-duty tobacco use, but federal benefits law overrides those statutes for a self-funded plan.

#### 5. What today's policy exposes us to if it runs on

| **October 2026 to September 2027, at 2026 penalty amounts**                                                                                     | **\$**        |
|-------------------------------------------------------------------------------------------------------------------------------------------------|---------------|
| Cobble Row offers coverage to 90.8% of full-time staff and needs 95%. It is tested alone; combined we would pass at 95.4%. 755 people x \$3,340 | 2,521,700     |
| Wickham Street staff with no offer or an unaffordable one: up to 277 people x \$5,010, if each gets a Marketplace tax credit                    | 1,387,770     |
| Late start: 1,420 new hires x 15 days x \$100 a day                                                                                             | 2,132,300     |
| Tobacco surcharge not refunded: 38 people x 228 days x \$100 a day                                                                              | 866,700       |
| Credit paid for declining because of Medicare or TRICARE: 126 people x \$5,000                                                                  | 630,000       |
| **Total, on top of \$2,298,804 over the ceiling**                                                                                               | **7,538,470** |

The first line is a formula and the firmest figure. The rest are statutory amounts, not forecasts. The daily excise taxes can be capped at \$500,000 where there was reasonable cause, but that is hard to claim once the board has been told. None of this counts in net plan cost. **A new policy does not cure the past.** If last year's list had the same gaps, Cobble Row has already run up \$1,891,275 for January to September 2026. Under the participation agreement that bill is Cobble Row's, which we own. Clyde should reserve for it now.

#### 6. What has to happen before October 1

| **By**     | **What**                                                                                                                                              | **Who**                       |
|------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------|
| Thu Jul 30 | Board approves HB-7 7.0, the new ceiling and standard terms for executives                                                                            | You                           |
| Fri Jul 31 | Measurement rerun under the new rule: 255 people with full-time status, not 158                                                                       | Otis Lane                     |
| Fri Aug 7  | Signed policy, contribution table and eligibility rules to Northfork. Each day late moves open enrollment a day, with no slack                        | Selam Wallace, Darnell Greene |
| Fri Aug 21 | Enrollment site ready to test: pay bands, new waiver form, tobacco notice. Stop-loss carrier accepts the new groups and start date in writing         | Darnell Greene, Clyde Nelson  |
| Mon Aug 31 | Letters out to executives, the 97, the 158 and the 548 who lose the credit. Open enrollment opens; it closes September 18                             | Me                            |
| Fri Sep 25 | Election file to payroll                                                                                                                              | Darnell Greene                |
| Wed Sep 30 | Plan document and cafeteria plan amendments signed. \$8,550 refunded to 38 people. Excise tax return (Form 8928) prepared for late starts and tobacco | Selam Wallace, Clyde Nelson   |

#### 7. Main assumptions

Everyone enrolled stays in the same plan and tier. All 336 blank-form staff lose the credit and 38% enroll; each one who brings evidence instead costs \$900. Tolland's \$628 for a newly offered employee includes children. No employment contract promises an executive free coverage. Costs outside the board's definition could add up to \$269,976, if Tolland's \$628 turns out to leave children out, first-year staff reach 30 hours, and newly eligible staff claim the waiver credit. The workbook lists these and the rule behind each change.
