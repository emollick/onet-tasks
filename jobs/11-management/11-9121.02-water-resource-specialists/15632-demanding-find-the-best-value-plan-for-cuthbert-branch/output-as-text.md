# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Benefit\_Cost\_Study\_Cuthbert\_Branch.xlsx

[Open the file](output/Benefit_Cost_Study_Cuthbert_Branch.xlsx) · Excel workbook, 2.2 MB

**Sheet: Summary**

| Cuthbert Branch benefit-cost study |   |   |   |   |   |
|---|---|---|---|---|---|
| Cuthbert Branch Watershed District. Prepared for the Lowcountry Water Resources Trust, 2027 cycle. December 2026 prices, 3.25 percent real rate, 2030 through 2079. |   |   |   |   |   |
|   | Best plan within the District limits (live) | A+B+D+E2 |   |   |   |
|   | Workbook checks | all OK |   |   |   |
|   | Plan shown below and on Buildings and Cashflow (choose) | A+B+D+E2 |   |   |   |
|   | Result for the plan in C6 | Base | (a) High sea level | (b) 7 percent | (c) Capital +25% |
|   | Flood damage avoided (\$ a year) | 1,048,626.17 | 1,240,811.99 | 957440 | 1,048,626.17 |
|   | Oyster gain (\$ a year) | 166808 | 166808 | 148232 | 166808 |
|   | Total benefit (\$ a year) | 1,215,434.29 | 1,407,620.11 | 1,105,671.44 | 1,215,434.29 |
|   | Total cost (\$ a year) | 567670 | 567670 | 966335 | 689064 |
|   | Net benefit (\$ a year) | 647764 | 839950 | 139336 | 526371 |
|   | Benefit-cost ratio | 2.1411 | 2.4796 | 1.1442 | 1.7639 |
|   | District share of construction (\$) | 2,828,238.79 | 2,828,238.79 | 2,828,238.79 | 4,728,284.95 |
|   | Trust pays (\$) | 6,954,389.17 | 6,954,389.17 | 6,954,389.17 | 7500000 |
|   | House owners pay (\$) | 567315 | 567315 | 567315 | 709144 |
|   | New yearly O&amp;M (\$) | 82095.4 | 82095.4 | 82095.4 | 82095.4 |
|   | Rank among plans within the limits | 1 | 1 | 10 | - |
|   | A dash in the rank row means the plan is over a District limit in that test. |   |   |   |   |
|   | Buildings wet over the floor in a 1% storm, 2030: no action / plan | 107 | 68 |   |   |
|   | Yearly average damage: no action / plan (\$) | 1,827,237.99 | 778612 |   |   |
|   | How to trace a result |   |   |   |   |
|   | 1. Start at Compare, Tests or Financing. Each figure is read from a Plans sheet (one row per plan, every step in its own column). |   |   |   |   |
|   | 2. Flood benefits: Plans &gt; EAD &gt; Dmg\_ sheets (each building, each storm) &gt; Source\_WSE, Inventory, Curves. |   |   |   |   |
|   | 3. Costs: Plans &gt; Costs and Signup &gt; line items at June 2024 prices. Discounting holds every factor. |   |   |   |   |
|   | 4. Oysters: Plans &gt; Discounting &gt; Oysters, switched on by Bacteria. |   |   |   |   |
|   | 5. To test an assumption, change a cream cell with blue type. Inputs section 4 has a spare What-if column that feeds Plans\_WhatIf and leaves the base case alone. |   |   |   |   |
|   | Sheets |   |   |   |   |
|   | Compare | Plans side by side; what each measure adds |   |   |   |
|   | Tests | The three Trust tests, all plans |   |   |   |
|   | Financing | Who pays, limits, room for cost increases |   |   |   |
|   | Inputs | Rules, rates, limits, datum, storm weights, test settings |   |   |   |
|   | Costs | Cost opinion line by line, what is counted and why |   |   |   |
|   | Signup | 30 houses: answer, cost, owner share |   |   |   |
|   | Bacteria | 36 samples against both shellfish standards |   |   |   |
|   | Oysters | Net income at both leases |   |   |   |
|   | Discounting | Yearly factors |   |   |   |
|   | Source\_WSE | Model runs as received |   |   |   |
|   | Inventory | 223 buildings as received, with corrections |   |   |   |
|   | Curves | Manual Appendix A |   |   |   |
|   | Dmg\_NP to Dmg\_ABC | Damage by building and storm, six runs |   |   |   |
|   | EAD | Yearly damage by reach and run |   |   |   |
|   | Buildings | One line per building, all runs and the chosen plan |   |   |   |
|   | Plans\_Base, \_High, \_7pct, \_Cost25, \_WhatIf | All 48 plans under each setting |   |   |   |
|   | More\_tests | Oysters, cost growth, sign-up, eligibility, Stono Reach |   |   |   |
|   | Cashflow | Year-by-year check |   |   |   |
|   | August, Aug\_Dmg | Bridge from the August draft |   |   |   |
|   | Unvalued | Effects without a dollar value |   |   |   |
|   | Assumptions | Judgments made |   |   |   |
|   | Checks | Automatic checks |   |   |   |

**Sheet: Compare**

| Comparison of plans |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Base case, yearly averages over 2030 to 2079, December 2026 prices. Every figure is read from Plans\_Base. Type any plan name in column A, in the form A+B+D+E2. |   |   |   |   |   |   |   |   |   |   |   |
| Plan | What it is | Flood damage avoided | Oyster gain | Total benefit | Total cost | Net benefit | Benefit-cost ratio | District share of construction | New yearly O&amp;M | Within both limits? | Rank among allowed plans |
| A+B+D+E2 | Recommended | 1,048,626.17 | 166808 | 1,215,434.29 | 567670 | 647764 | 2.1411 | 2,828,238.79 | 82095.4 | yes | 1 |
| A+B+D | Recommended plan without house raising | 919946 | 166808 | 1,086,753.70 | 472531 | 614222 | 2.2999 | 2,828,238.79 | 82095.4 | yes | 2 |
| A+B+E2 | Recommended plan without the sewer | 1,048,626.17 | 0 | 1,048,626.17 | 477102 | 571524 | 2.1979 | 2,293,808.77 | 70213.2 | yes | 3 |
| A+B+D+E1 | Willow Bend raised instead of Dill's Landing | 988716 | 166808 | 1,155,523.83 | 588623 | 566900 | 1.9631 | 2,828,238.79 | 82095.4 | yes | 4 |
| A+B+D+E1+E2 | Both neighborhoods raised | 1,117,396.30 | 166808 | 1,284,204.42 | 683762 | 600443 | 1.8781 | 4,359,413.05 | 82095.4 | NO | - |
| A+B+C+D | Pump station instead of houses: best with no limits | 1,351,340.76 | 166808 | 1,518,148.88 | 817688 | 700461 | 1.8566 | 4,782,466.72 | 223602 | NO | - |
| A+B+C+D+E2 | Recommended plan plus pump station | 1,384,785.91 | 166808 | 1,551,594.03 | 912826 | 638768 | 1.6998 | 6,484,412.42 | 223602 | NO | - |
| A+B | Gates, channel and floodplain only | 919946 | 0 | 919946 | 381964 | 537982 | 2.4085 | 2,293,808.77 | 70213.2 | yes | 5 |
| B+D | Floodplain and sewer only | 469134 | 166808 | 635942 | 276147 | 359795 | 2.3029 | 1,617,237.11 | 39967.5 | yes | 19 |
| E1+E2 | House raising only | 452336 | 0 | 452336 | 211230 | 241105 | 2.1414 | 0 | 0 | yes | 23 |
| A | August Alternative 1 | 622551 | 0 | 622551 | 196385 | 426166 | 3.1701 | 1,211,001.68 | 42127.9 | yes | 14 |
| B | August Alternative 2 | 469134 | 0 | 469134 | 185579 | 283555 | 2.5279 | 1,082,807.08 | 28085.3 | yes | 22 |
| A+B+E1+E2 | August Alternative 3 | 1,117,396.30 | 0 | 1,117,396.30 | 593194 | 524202 | 1.8837 | 2,832,470.11 | 70213.2 | yes | 6 |
| A+B+C+D+E1+E2 | August Alternative 4 | 1,444,214.94 | 166808 | 1,611,023.06 | 1,028,918.33 | 582105 | 1.5657 | 8,561,197.50 | 223602 | NO | - |
| Building up from Alternative 2 (the floodplain alone): is each added measure worth its added cost? |   |   |   |   |   |   |   |   |   |   |   |
| From | To | Added benefit | Added cost | Added net benefit | Added benefit per added \$1 | Worth adding? |   |   |   |   |   |
| No action | B | 469134 | 185579 | 283555 | 2.5279 | yes |   |   |   |   |   |
| B | A+B | 450812 | 196385 | 254427 | 2.2956 | yes |   |   |   |   |   |
| A+B | A+B+D | 166808 | 90567.7 | 76240.4 | 1.8418 | yes |   |   |   |   |   |
| A+B+D | A+B+D+E2 | 128681 | 95138.5 | 33542.1 | 1.3526 | yes |   |   |   |   |   |
| A+B+D+E2 | A+B+D+E1+E2 | 68770.1 | 116092 | -47321.8 | 0.5924 | NO |   |   |   |   |   |
| A+B+D+E2 | A+B+C+D+E2 | 336160 | 345157 | -8996.76 | 0.9739 | NO |   |   |   |   |   |
| Taking one measure out of the recommended plan: what is lost? |   |   |   |   |   |   |   |   |   |   |   |
| Without it | With it | Benefit lost | Cost saved | Net benefit lost | Benefit per \$1 | Keep it? |   |   |   |   |   |
| B+D+E2 | A+B+D+E2 | 349572 | 196385 | 153187 | 1.78 | yes |   |   |   |   |   |
| A+D+E2 | A+B+D+E2 | 450877 | 185579 | 265298 | 2.4296 | yes |   |   |   |   |   |
| A+B+E2 | A+B+D+E2 | 166808 | 90567.7 | 76240.4 | 1.8418 | yes |   |   |   |   |   |
| A+B+D | A+B+D+E2 | 128681 | 95138.5 | 33542.1 | 1.3526 | yes |   |   |   |   |   |
| Why net benefit and not the ratio: the Principles and Guidelines (Manual 5.10) select the plan with the greatest net benefit. A ratio favors small plans. Measure A alone has the best ratio, but it leaves worthwhile projects unbuilt. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Tests**

| Tests required by the Trust (Manual 5.8) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (a) High sea level, (b) 7 percent discount rate, (c) capital costs 25 percent higher with yearly O&amp;M unchanged. The fifth column is the What-if sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Base | (a) High sea level | (b) 7 percent | (c) Capital +25% | What-if: no oysters |   |   |   |   |   |   |   |   |   |
| Best plan within District limits | A+B+D+E2 | A+B+D+E2 | A | A+B+D | A+B+E2 |   |   |   |   |   |   |   |   |   |
| Best plan with no limits | A+B+C+D | A+B+C+D | A | A+B+C+D | A+C+E1 |   |   |   |   |   |   |   |   |   |
| Net benefit (\$ a year) |   |   |   |   |   | All 48 plans: net benefit (\$ a year) and whether allowed (1/0) |   |   |   |   |   |   |   |   |
| Plan | Base | (a) High sea level | (b) 7 percent | (c) Capital +25% | What-if: no oysters | Plan | Base | allowed | High sea | allowed | 7% | allowed | +25% | allowed |
| A+B+D+E2 | 647764 | 839950 | 139336 | 526371 | 480956 | No action | 0 | 1 | 0 | 1 | 0 | 1 | 0 | 1 |
| A+B+D | 614222 | 697801 | 205179 | 516613 | 447414 | E2 | 174209 | 1 | 270110 | 1 | 66720.4 | 1 | 150424 | 1 |
| A+B+E2 | 571524 | 763710 | 147599 | 469802 | 571524 | E1 | 66896.4 | 1 | 93341.8 | 1 | -38239.4 | 1 | 37873.4 | 1 |
| A+B | 537982 | 621560 | 213442 | 460044 | 537982 | E1+E2 | 241105 | 1 | 363452 | 1 | 28481 | 1 | 188298 | 1 |
| A | 426166 | 415914 | 256290 | 387602 | 426166 | D | -90567.7 | 1 | -90567.7 | 1 | -156495 | 1 | -110239 | 1 |
| B | 283555 | 369515 | 120362 | 244182 | 283555 | D+E2 | 83641.3 | 1 | 179543 | 1 | -89774.1 | 1 | 40185.3 | 1 |
| A+B+D+E1 | 566900 | 666292 | 56876.4 | 440268 | 400092 | D+E1 | -23671.3 | 1 | 2774.14 | 1 | -194734 | 1 | -72365.6 | 1 |
| A+B+D+E1+E2 | 600443 | 808442 | -8966.66 | 450026 | 433634 | D+E1+E2 | 150538 | 1 | 272885 | 1 | -128014 | 1 | 78058.7 | 1 |
| A+B+C+D | 700461 | 1,398,057.02 | 71282.3 | 551939 | 533653 | B | 283555 | 1 | 369515 | 1 | 120362 | 1 | 244182 | 1 |
| A+B+E1+E2 | 524202 | 732202 | -703.741 | 393457 | 524202 | B+E2 | 418337 | 1 | 598891 | 1 | 150074 | 1 | 355179 | 1 |
| A+B+C+D+E1+E2 | 582105 | 1,318,426.02 | -230783 | 380776 | 415297 | B+E1 | 236631 | 1 | 336685 | 1 | -27263.5 | 1 | 168235 | 1 |
|   |   |   |   |   |   | B+E1+E2 | 371413 | 1 | 566060 | 1 | 2448.89 | 1 | 279232 | 1 |
| Benefit-cost ratio |   |   |   |   |   | B+D | 359795 | 1 | 445755 | 1 | 112099 | 1 | 300751 | 1 |
| Plan | Base | (a) High sea level | (b) 7 percent | (c) Capital +25% | What-if: no oysters | B+D+E2 | 494577 | 1 | 675131 | 1 | 141811 | 1 | 411748 | 1 |
| A+B+D+E2 | 2.1411 | 2.4796 | 1.1442 | 1.7639 | 1.8472 | B+D+E1 | 312871 | 1 | 412925 | 1 | -35526.4 | 1 | 224804 | 1 |
| A+B+D | 2.2999 | 2.4767 | 1.2592 | 1.9061 | 1.9468 | B+D+E1+E2 | 447653 | 1 | 642301 | 1 | -5814.02 | 1 | 335801 | 1 |
| A+B+E2 | 2.1979 | 2.6007 | 1.1823 | 1.8116 | 2.1979 | A | 426166 | 1 | 415914 | 1 | 256290 | 1 | 387602 | 1 |
| A+B | 2.4085 | 2.6273 | 1.3361 | 2.0003 | 2.4085 | A+E2 | 473034 | 1 | 576793 | 1 | 201833 | 1 | 410685 | 1 |
| A | 3.1701 | 3.1179 | 1.8125 | 2.6497 | 3.1701 | A+E1 | 473828 | 1 | 491882 | 1 | 198624 | 1 | 406241 | 1 |
| B | 2.5279 | 2.9911 | 1.3767 | 2.0855 | 2.5279 | A+E1+E2 | 520696 | 1 | 652761 | 1 | 144167 | 1 | 429324 | 1 |
| A+B+D+E1 | 1.9631 | 2.132 | 1.0566 | 1.6155 | 1.6797 | A+D | 335598 | 1 | 325346 | 1 | 99795.5 | 1 | 277363 | 1 |
| A+B+D+E1+E2 | 1.8781 | 2.1823 | 0.9924 | 1.5395 | 1.6342 | A+D+E2 | 382466 | 1 | 486225 | 1 | 45338.1 | 1 | 300446 | 1 |
| A+B+C+D | 1.8566 | 2.7098 | 1.0558 | 1.5712 | 1.6526 | A+D+E1 | 383261 | 1 | 401315 | 1 | 42129.9 | 1 | 296002 | 1 |
| A+B+E1+E2 | 1.8837 | 2.2343 | 0.9993 | 1.5435 | 1.8837 | A+D+E1+E2 | 430128 | 1 | 562194 | 1 | -12327.4 | 1 | 319085 | 1 |
| A+B+C+D+E1+E2 | 1.5657 | 2.2814 | 0.8614 | 1.3095 | 1.4036 | A+B | 537982 | 1 | 621560 | 1 | 213442 | 1 | 460044 | 1 |
|   |   |   |   |   |   | A+B+E2 | 571524 | 1 | 763710 | 1 | 147599 | 1 | 469802 | 1 |
| District share (\$) |   |   |   |   |   | A+B+E1 | 490660 | 1 | 590052 | 1 | 65139.3 | 1 | 383699 | 1 |
| Plan | Base | (a) High sea level | (b) 7 percent | (c) Capital +25% | What-if: no oysters | A+B+E1+E2 | 524202 | 1 | 732202 | 1 | -703.741 | 1 | 393457 | 0 |
| A+B+D+E2 | 2,828,238.79 | 2,828,238.79 | 2,828,238.79 | 4,728,284.95 | 2,828,238.79 | A+B+D | 614222 | 1 | 697801 | 1 | 205179 | 1 | 516613 | 1 |
| A+B+D | 2,828,238.79 | 2,828,238.79 | 2,828,238.79 | 3,535,298.49 | 2,828,238.79 | A+B+D+E2 | 647764 | 1 | 839950 | 1 | 139336 | 1 | 526371 | 0 |
| A+B+E2 | 2,293,808.77 | 2,293,808.77 | 2,293,808.77 | 2,867,260.96 | 2,293,808.77 | A+B+D+E1 | 566900 | 1 | 666292 | 1 | 56876.4 | 1 | 440268 | 0 |
| A+B | 2,293,808.77 | 2,293,808.77 | 2,293,808.77 | 2,867,260.96 | 2,293,808.77 | A+B+D+E1+E2 | 600443 | 0 | 808442 | 0 | -8966.66 | 0 | 450026 | 0 |
| A | 1,211,001.68 | 1,211,001.68 | 1,211,001.68 | 1,513,752.10 | 1,211,001.68 | A+C | 600564 | 0 | 1,274,451.50 | 0 | 198763 | 0 | 511088 | 0 |
| B | 1,082,807.08 | 1,082,807.08 | 1,082,807.08 | 1,353,508.86 | 1,082,807.08 | A+C+E2 | 538018 | 0 | 1,236,625.79 | 0 | 52901.4 | 0 | 424757 | 0 |
| A+B+D+E1 | 2,828,238.79 | 2,828,238.79 | 2,828,238.79 | 5,196,834.18 | 2,828,238.79 | A+C+E1 | 625039 | 0 | 1,322,585.31 | 0 | 119699 | 0 | 506539 | 0 |
| A+B+D+E1+E2 | 4,359,413.05 | 4,359,413.05 | 4,359,413.05 | 7,324,266.31 | 4,359,413.05 | A+C+E1+E2 | 562493 | 0 | 1,284,759.60 | 0 | -26162.7 | 0 | 420208 | 0 |
| A+B+C+D | 4,782,466.72 | 4,782,466.72 | 4,782,466.72 | 7,853,083.40 | 4,782,466.72 | A+C+D | 509997 | 0 | 1,183,883.80 | 0 | 42268.7 | 0 | 400849 | 0 |
| A+B+E1+E2 | 2,832,470.11 | 2,832,470.11 | 2,832,470.11 | 5,415,587.64 | 2,832,470.11 | A+C+D+E2 | 447451 | 0 | 1,146,058.10 | 0 | -103593 | 0 | 314518 | 0 |
| A+B+C+D+E1+E2 | 8,561,197.50 | 8,561,197.50 | 8,561,197.50 | 12,576,496.88 | 8,561,197.50 | A+C+D+E1 | 534471 | 0 | 1,232,017.61 | 0 | -36795.4 | 0 | 396300 | 0 |
|   |   |   |   |   |   | A+C+D+E1+E2 | 471925 | 0 | 1,194,191.91 | 0 | -182657 | 0 | 309969 | 0 |
| Within both District limits? (1 yes, 0 no) |   |   |   |   |   | A+B+C | 624221 | 0 | 1,321,816.60 | 0 | 79545.2 | 0 | 495370 | 0 |
| Plan | Base | (a) High sea level | (b) 7 percent | (c) Capital +25% | What-if: no oysters | A+B+C+E2 | 562527 | 0 | 1,286,897.46 | 0 | -65690 | 0 | 409892 | 0 |
| A+B+D+E2 | 1 | 1 | 1 | 0 | 1 | A+B+C+E1 | 567558 | 0 | 1,277,104.74 | 0 | -77285 | 0 | 409685 | 0 |
| A+B+D | 1 | 1 | 1 | 1 | 1 | A+B+C+E1+E2 | 505864 | 0 | 1,242,185.60 | 0 | -222520 | 0 | 324207 | 0 |
| A+B+E2 | 1 | 1 | 1 | 1 | 1 | A+B+C+D | 700461 | 0 | 1,398,057.02 | 0 | 71282.3 | 0 | 551939 | 0 |
| A+B | 1 | 1 | 1 | 1 | 1 | A+B+C+D+E2 | 638768 | 0 | 1,363,137.88 | 0 | -73952.9 | 0 | 466462 | 0 |
| A | 1 | 1 | 1 | 1 | 1 | A+B+C+D+E1 | 643798 | 0 | 1,353,345.16 | 0 | -85547.9 | 0 | 466254 | 0 |
| B | 1 | 1 | 1 | 1 | 1 | A+B+C+D+E1+E2 | 582105 | 0 | 1,318,426.02 | 0 | -230783 | 0 | 380776 | 0 |
| A+B+D+E1 | 1 | 1 | 1 | 0 | 1 |   |   |   |   |   |   |   |   |   |
| A+B+D+E1+E2 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |
| A+B+C+D | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |
| A+B+E1+E2 | 1 | 1 | 1 | 0 | 1 |   |   |   |   |   |   |   |   |   |
| A+B+C+D+E1+E2 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |

**Sheet: Financing**

| How each plan would be paid for |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Construction at December 2026 prices, before interest (Manual 3.7). The Trust pays up to \$7,500,000. The sponsor pays every eligible cost the Trust and the house owners do not (Manual 3.6). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Construction to be paid for |   |   | Who pays |   |   |   | Outside the application |   | District limits |   |   | Room for cost increases |   |   |
| Plan | Public works | House raising | Total | Trust at its percentages | Trust after limit | House owners | DISTRICT | Laterals, paid by 41 owners | Geddes tract (already owned) | New yearly O&amp;M | Both limits met? | Yearly set-aside for year-25 replacements | Rise at which Trust limit is reached | Rise at which District limit is reached | District share, costs +25% |
| A+B+D+E2 | 8,080,682.26 | 2,269,260.93 | 10,349,943.20 | 6,954,389.17 | 6,954,389.17 | 567315 | 2,828,238.79 | 349878 | 640000 | 82095.4 | yes | 13330.5 | 0.0785 | 0.1347 | 4,728,284.95 |
| A+B+D | 8,080,682.26 | 0 | 8,080,682.26 | 5,252,443.47 | 5,252,443.47 | 0 | 2,828,238.79 | 349878 | 640000 | 82095.4 | yes | 13330.5 | 0.4279 | 0.2729 | 3,535,298.49 |
| A+B+E2 | 6,553,739.33 | 2,269,260.93 | 8,823,000.26 | 5,961,876.26 | 5,961,876.26 | 567315 | 2,293,808.77 | 0 | 640000 | 70213.2 | yes | 13330.5 | 0.258 | 0.3445 | 2,867,260.96 |
| A+B+D+E1 | 8,080,682.26 | 2,769,046.78 | 10,849,729.04 | 7,329,228.55 | 7,329,228.55 | 692262 | 2,828,238.79 | 349878 | 640000 | 82095.4 | yes | 13330.5 | 0.0233 | 0.0928 | 5,196,834.18 |
| A+B+D+E1+E2 | 8,080,682.26 | 5,038,307.71 | 13,118,989.97 | 9,031,174.25 | 7500000 | 1,259,576.93 | 4,359,413.05 | 349878 | 640000 | 82095.4 | NO | 13330.5 | -0.1695 | -0.064 | 7,324,266.31 |
| A+B+C+D | 12,282,466.72 | 0 | 12,282,466.72 | 7,983,603.37 | 7500000 | 0 | 4,782,466.72 | 349878 | 640000 | 223602 | NO | 53178.8 | -0.0606 | -0.1626 | 7,853,083.40 |
| A+B+C+D+E2 | 12,282,466.72 | 2,269,260.93 | 14,551,727.65 | 9,685,549.07 | 7500000 | 567315 | 6,484,412.42 | 349878 | 640000 | 223602 | NO | 53178.8 | -0.2257 | -0.2063 | 9,980,515.52 |
| A+B | 6,553,739.33 | 0 | 6,553,739.33 | 4,259,930.57 | 4,259,930.57 | 0 | 2,293,808.77 | 0 | 640000 | 70213.2 | yes | 13330.5 | 0.7606 | 0.5694 | 2,867,260.96 |
| B+D | 4,620,677.46 | 0 | 4,620,677.46 | 3,003,440.35 | 3,003,440.35 | 0 | 1,617,237.11 | 349878 | 640000 | 39967.5 | yes | 0 | 1.4971 | 1.226 | 2,021,546.39 |
| E1+E2 | 0 | 5,038,307.71 | 5,038,307.71 | 3,778,730.78 | 3,778,730.78 | 1,259,576.93 | 0 | 0 | 0 | 0 | yes | 0 | 0.9848 | 1.9375 | 0 |
| A | 3,460,004.80 | 0 | 3,460,004.80 | 2,249,003.12 | 2,249,003.12 | 0 | 1,211,001.68 | 0 | 0 | 42127.9 | yes | 13330.5 | 2.3348 | 1.9727 | 1,513,752.10 |
| B | 3,093,734.53 | 0 | 3,093,734.53 | 2,010,927.44 | 2,010,927.44 | 0 | 1,082,807.08 | 0 | 640000 | 28085.3 | yes | 0 | 2.7296 | 2.3247 | 1,353,508.86 |
| A+B+E1+E2 | 6,553,739.33 | 5,038,307.71 | 11,592,047.04 | 8,038,661.35 | 7500000 | 1,259,576.93 | 2,832,470.11 | 0 | 640000 | 70213.2 | yes | 13330.5 | -0.067 | 0.0743 | 5,415,587.64 |
| A+B+C+D+E1+E2 | 12,282,466.72 | 5,038,307.71 | 17,320,774.43 | 11,762,334.15 | 7500000 | 1,259,576.93 | 8,561,197.50 | 349878 | 640000 | 223602 | NO | 53178.8 | -0.3624 | -0.3089 | 12,576,496.88 |
| E2 | 0 | 2,269,260.93 | 2,269,260.93 | 1,701,945.70 | 1,701,945.70 | 567315 | 0 | 0 | 0 | 0 | yes | 0 | 3.4067 | 5.5219 | 0 |
| E1 | 0 | 2,769,046.78 | 2,769,046.78 | 2,076,785.08 | 2,076,785.08 | 692262 | 0 | 0 | 0 | 0 | yes | 0 | 2.6114 | 4.3448 | 0 |
| D | 1,526,942.93 | 0 | 1,526,942.93 | 992513 | 992513 | 0 | 534430 | 349878 | 0 | 11882.2 | yes | 0 | 6.5566 | 5.7361 | 668038 |
| D+E2 | 1,526,942.93 | 2,269,260.93 | 3,796,203.86 | 2,694,458.61 | 2,694,458.61 | 567315 | 534430 | 349878 | 0 | 11882.2 | yes | 0 | 1.7835 | 2.4377 | 668038 |
| D+E1 | 1,526,942.93 | 2,769,046.78 | 4,295,989.71 | 3,069,297.99 | 3,069,297.99 | 692262 | 534430 | 349878 | 0 | 11882.2 | yes | 0 | 1.4436 | 2.0801 | 668038 |
| D+E1+E2 | 1,526,942.93 | 5,038,307.71 | 6,565,250.64 | 4,771,243.69 | 4,771,243.69 | 1,259,576.93 | 534430 | 349878 | 0 | 11882.2 | yes | 0 | 0.5719 | 1.0921 | 668038 |
| B+E2 | 3,093,734.53 | 2,269,260.93 | 5,362,995.46 | 3,712,873.14 | 3,712,873.14 | 567315 | 1,082,807.08 | 0 | 640000 | 28085.3 | yes | 0 | 1.02 | 1.3146 | 1,353,508.86 |
| B+E1 | 3,093,734.53 | 2,769,046.78 | 5,862,781.31 | 4,087,712.53 | 4,087,712.53 | 692262 | 1,082,807.08 | 0 | 640000 | 28085.3 | yes | 0 | 0.8348 | 1.1468 | 1,353,508.86 |
| B+E1+E2 | 3,093,734.53 | 5,038,307.71 | 8,132,042.24 | 5,789,658.23 | 5,789,658.23 | 1,259,576.93 | 1,082,807.08 | 0 | 640000 | 28085.3 | yes | 0 | 0.2954 | 0.6151 | 1,353,508.86 |
| B+D+E2 | 4,620,677.46 | 2,269,260.93 | 6,889,938.39 | 4,705,386.05 | 4,705,386.05 | 567315 | 1,617,237.11 | 349878 | 640000 | 39967.5 | yes | 0 | 0.5939 | 0.7556 | 2,021,546.39 |
| B+D+E1 | 4,620,677.46 | 2,769,046.78 | 7,389,724.24 | 5,080,225.43 | 5,080,225.43 | 692262 | 1,617,237.11 | 349878 | 640000 | 39967.5 | yes | 0 | 0.4763 | 0.6573 | 2,021,546.39 |
| B+D+E1+E2 | 4,620,677.46 | 5,038,307.71 | 9,658,985.17 | 6,782,171.13 | 6,782,171.13 | 1,259,576.93 | 1,617,237.11 | 349878 | 640000 | 39967.5 | yes | 0 | 0.1058 | 0.3215 | 2,999,260.30 |
| A+E2 | 3,460,004.80 | 2,269,260.93 | 5,729,265.73 | 3,950,948.82 | 3,950,948.82 | 567315 | 1,211,001.68 | 0 | 0 | 42127.9 | yes | 13330.5 | 0.8983 | 1.1503 | 1,513,752.10 |
| A+E1 | 3,460,004.80 | 2,769,046.78 | 6,229,051.58 | 4,325,788.20 | 4,325,788.20 | 692262 | 1,211,001.68 | 0 | 0 | 42127.9 | yes | 13330.5 | 0.7338 | 1.0048 | 1,513,752.10 |
| A+E1+E2 | 3,460,004.80 | 5,038,307.71 | 8,498,312.51 | 6,027,733.90 | 6,027,733.90 | 1,259,576.93 | 1,211,001.68 | 0 | 0 | 42127.9 | yes | 13330.5 | 0.2442 | 0.5334 | 1,548,419.48 |
| A+D | 4,986,947.74 | 0 | 4,986,947.74 | 3,241,516.03 | 3,241,516.03 | 0 | 1,745,431.71 | 349878 | 0 | 54010.1 | yes | 13330.5 | 1.3137 | 1.0625 | 2,181,789.63 |
| A+D+E2 | 4,986,947.74 | 2,269,260.93 | 7,256,208.67 | 4,943,461.73 | 4,943,461.73 | 567315 | 1,745,431.71 | 349878 | 0 | 54010.1 | yes | 13330.5 | 0.5172 | 0.6595 | 2,181,789.63 |
| A+D+E1 | 4,986,947.74 | 2,769,046.78 | 7,755,994.51 | 5,318,301.11 | 5,318,301.11 | 692262 | 1,745,431.71 | 349878 | 0 | 54010.1 | yes | 13330.5 | 0.4102 | 0.5714 | 2,181,789.63 |
| A+D+E1+E2 | 4,986,947.74 | 5,038,307.71 | 10,025,255.44 | 7,020,246.81 | 7,020,246.81 | 1,259,576.93 | 1,745,431.71 | 349878 | 0 | 54010.1 | yes | 13330.5 | 0.0683 | 0.2663 | 3,457,098.15 |
| A+B+E1 | 6,553,739.33 | 2,769,046.78 | 9,322,786.11 | 6,336,715.65 | 6,336,715.65 | 692262 | 2,293,808.77 | 0 | 640000 | 70213.2 | yes | 13330.5 | 0.1836 | 0.2861 | 3,288,155.52 |
| A+C | 7,661,789.26 | 0 | 7,661,789.26 | 4,980,163.02 | 4,980,163.02 | 0 | 2,681,626.24 | 0 | 0 | 183634 | NO | 53178.8 | 0.506 | 0.3425 | 3,352,032.80 |
| A+C+E2 | 7,661,789.26 | 2,269,260.93 | 9,931,050.19 | 6,682,108.72 | 6,682,108.72 | 567315 | 2,681,626.24 | 0 | 0 | 183634 | NO | 53178.8 | 0.1224 | 0.1854 | 4,204,668.70 |
| A+C+E1 | 7,661,789.26 | 2,769,046.78 | 10,430,836.04 | 7,056,948.10 | 7,056,948.10 | 692262 | 2,681,626.24 | 0 | 0 | 183634 | NO | 53178.8 | 0.0628 | 0.1398 | 4,673,217.93 |
| A+C+E1+E2 | 7,661,789.26 | 5,038,307.71 | 12,700,096.97 | 8,758,893.80 | 7500000 | 1,259,576.93 | 3,940,520.04 | 0 | 0 | 183634 | NO | 53178.8 | -0.1437 | -0.0298 | 6,800,650.05 |
| A+C+D | 9,188,732.19 | 0 | 9,188,732.19 | 5,972,675.92 | 5,972,675.92 | 0 | 3,216,056.27 | 349878 | 0 | 195517 | NO | 53178.8 | 0.2557 | 0.1194 | 4,020,070.33 |
| A+C+D+E2 | 9,188,732.19 | 2,269,260.93 | 11,457,993.12 | 7,674,621.62 | 7500000 | 567315 | 3,390,677.89 | 349878 | 0 | 195517 | NO | 53178.8 | -0.0228 | 0.0192 | 6,113,347.36 |
| A+C+D+E1 | 9,188,732.19 | 2,769,046.78 | 11,957,778.97 | 8,049,461.01 | 7500000 | 692262 | 3,765,517.27 | 349878 | 0 | 195517 | NO | 53178.8 | -0.0683 | -0.0147 | 6,581,896.59 |
| A+C+D+E1+E2 | 9,188,732.19 | 5,038,307.71 | 14,227,039.90 | 9,751,406.71 | 7500000 | 1,259,576.93 | 5,467,462.97 | 349878 | 0 | 195517 | NO | 53178.8 | -0.2309 | -0.144 | 8,709,328.72 |
| A+B+C | 10,755,523.79 | 0 | 10,755,523.79 | 6,991,090.46 | 6,991,090.46 | 0 | 3,764,433.33 | 0 | 640000 | 211720 | NO | 53178.8 | 0.0728 | -0.0437 | 5,944,404.73 |
| A+B+C+E2 | 10,755,523.79 | 2,269,260.93 | 13,024,784.72 | 8,693,036.16 | 7500000 | 567315 | 4,957,469.49 | 0 | 640000 | 211720 | NO | 53178.8 | -0.1372 | -0.109 | 8,071,836.86 |
| A+B+C+E1 | 10,755,523.79 | 2,769,046.78 | 13,524,570.56 | 9,067,875.54 | 7500000 | 692262 | 5,332,308.87 | 0 | 640000 | 211720 | NO | 53178.8 | -0.1729 | -0.135 | 8,540,386.09 |
| A+B+C+E1+E2 | 10,755,523.79 | 5,038,307.71 | 15,793,831.50 | 10,769,821.24 | 7500000 | 1,259,576.93 | 7,034,254.57 | 0 | 640000 | 211720 | NO | 53178.8 | -0.3036 | -0.2363 | 10,667,818.21 |
| A+B+C+D+E1 | 12,282,466.72 | 2,769,046.78 | 15,051,513.50 | 10,060,388.45 | 7500000 | 692262 | 6,859,251.80 | 349878 | 640000 | 223602 | NO | 53178.8 | -0.2545 | -0.227 | 10,449,064.75 |
| Laterals are not eligible for Trust money and are not in the District share. The Board would need each Geddes Landing owner to agree to pay and connect. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The Geddes tract counts as an economic cost but no money changes hands. It does not count toward the local share (Manual 3.4). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The set-aside is what the District would put by each year, earning 3.25 percent above inflation, to replace the gates (and pumps) at the end of year 25. Resolution 2026-19 limits yearly O&amp;M only; the set-aside is shown so the Board can see both. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Negative figures in the last columns mean the plan is already past the limit. Yearly payments on borrowed money are not shown: no loan terms were provided. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Inputs**

| Inputs and study rules |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Cells with blue type on a cream ground are inputs. Change one and every sheet recalculates. Unit costs, floors, sign-ups and samples are inputs on their own sheets. |   |   |   |   |   |   |
| 1. Study rules |   |   |   |   |   |   |
| Item | Value | Unit |   |   |   | Source |
| Discount rate, base | 0.0325 | real, a year |   |   |   | Manual 5.3 |
| Discount rate, test (b) | 0.07 | real, a year |   |   |   | Manual 5.8(b) |
| Capital cost factor, test (c) | 1.25 | x |   |   |   | Manual 5.8(c) |
| Period of operation | 50 | years |   |   |   | Manual 5.4: 2030 through 2079. Fixed: the sheets hold 50 yearly rows |
| Base date (January 1) | 2030 | year |   |   |   | Manual 5.4 |
| Share of capital spent in 2028 | 0.4 |   |   |   |   | August draft, section 3 |
| Share of capital spent in 2029 | 0.6 |   |   |   |   | August draft, section 3 |
| 2028 spending to base date | 1.5 | years |   |   |   | Assumed: spending centered mid-year |
| 2029 spending to base date | 0.5 | years |   |   |   | Assumed: spending centered mid-year |
| Geddes tract committed to base date | 2 | years |   |   |   | Assumed: tract committed at the start of construction, January 1, 2028 |
| Price index, June 2024 | 138.4 | index |   |   |   | Cost opinion Rev. 2, Price index tab |
| Price index, December 2026 | 149.5 | index |   |   |   | Cost opinion Rev. 2, Price index tab |
| Factor, June 2024 to December 2026 | 1.0802 | x |   |   |   | Computed. Manual 5.2 |
| Geddes tract, market value with covenant | 640000 | \$ |   |   |   | November 18 minutes, item 5 (September 2026 appraisal). Value given up by using the land. The \$1,150,000 paid in 2021 is past spending |
| Laterals and tank abandonment, June 2024 | 7900 | \$ per home |   |   |   | Cost opinion, line below Measure D total. Paid by owners, not eligible (Manual 3.5), but a real cost of Measure D |
| Homes on septic | 41 | homes |   |   |   | Cost opinion, Measure D |
| Trust share, public works | 0.65 |   |   |   |   | Manual 3.1 |
| Trust share, raising houses | 0.75 |   |   |   |   | Manual 3.2 |
| Owner share, raising houses | 0.25 |   |   |   |   | Manual 3.2; Resolution 2026-20 |
| Trust limit, one application | 7500000 | \$ |   |   |   | Manual 3.3 |
| District limit, share of construction | 3600000 | \$ |   |   |   | Resolution 2026-19 |
| District limit, new yearly O&amp;M | 105000 | \$ a year |   |   |   | Resolution 2026-19, December 2026 prices |
| Raised floor, Willow Bend | 13.5 | ft NAVD88 |   |   |   | August draft section 2; cost opinion, Home elevation tab |
| Raised floor, Dill's Landing | 12.5 | ft NAVD88 |   |   |   | August draft section 2; cost opinion, Home elevation tab |
| 2. Vertical datum: control marks |   |   |   |   |   |   |
| Mark | NGVD29 (ft) | NAVD88 (ft) | Difference |   |   | Source |
| CBWD 2 | 8.21 | 7.23 | 0.98 |   |   | Structure inventory, Survey control tab |
| T 118 | 9.74 | 8.76 | 0.98 |   |   | Structure inventory, Survey control tab |
| GEDDES 1 | 14.63 | 13.65 | 0.98 |   |   | Structure inventory, Survey control tab |
| NGVD29 less NAVD88, used in the study | 0.98 |   |   |   |   | Subtracted from every floor read from an NGVD29 certificate. Water levels are NAVD88. |
| 3. Storm chances and weights for expected yearly damage |   |   |   |   |   |   |
| Storm (chance in any year) | Chance | Weight |   |   |   | Method |
| 99 percent | 0.99 | 0.245 |   |   |   | Trapezoid rule: damage is joined by straight lines between storms. Expected yearly damage = sum of weight x damage. |
| 50 percent | 0.5 | 0.395 |   |   |   |   |
| 20 percent | 0.2 | 0.2 |   |   |   |   |
| 10 percent | 0.1 | 0.08 |   |   |   |   |
| 4 percent | 0.04 | 0.04 |   |   |   |   |
| 2 percent | 0.02 | 0.015 |   |   |   |   |
| 1 percent | 0.01 | 0.009 |   |   |   |   |
| 0.2 percent | 0.002 | 0.006 |   |   |   | Storms rarer than 0.2 percent are given the 0.2 percent damage. Storms more frequent than 99 percent are given none. |
| 4. Test settings (one Plans sheet reads each column) |   |   |   |   |   |   |
| Setting | Base | (a) High sea level | (b) 7 percent | (c) Capital +25% | What-if (yours) | Notes |
| Discount rate | 0.0325 | 0.0325 | 0.07 | 0.0325 | 0.0325 | Manual 5.3, 5.8 |
| 2080 sea level (2080I or 2080H) | 2080I | 2080H | 2080I | 2080I | 2080I | 2080I = Intermediate, 2080H = High. Manual 5.6, 5.8(a) |
| Capital cost factor | 1 | 1 | 1 | 1.25 | 1 | Applied to all capital: public works, houses, laterals, land and year-25 replacements. Yearly O&amp;M is not changed. |
| Oyster benefit counted (1 yes, 0 no, or a fraction) | 1 | 1 | 1 | 1 | 0 | The What-if sheet is set here to show the plans if the lease never reopens |
| First harvest year | 2033 | 2033 | 2033 | 2033 | 2033 | Bacteria sheet: three full years of samples after January 1, 2030 are needed |
| Reach 5 counted (1 yes, 0 no) | 1 | 1 | 1 | 1 | 1 | National accounting counts damage on both sides of the District line (Manual 5.10) |
| First cost of grinder pumps eligible for Trust (1/0) | 1 | 1 | 1 | 1 | 1 | See More\_tests, item 4 |

**Sheet: Costs**

| Costs |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Line items from Marsh Hen Engineering, Opinion of Probable Cost, Rev. 2 (June 2024 prices). Column F decides what the study counts. |   |   |   |   |   |   |   |   |
|   | Contingency / design and permitting / construction management (cost opinion): |   |   | 0.25 | 0.12 | 0.07 |   |   |
| Item | Description | Qty | Unit | Unit price (\$) | Counted (1/0) | As issued (\$) | Counted in study (\$) | Why changed |
| Measure A: outfall tide gates and lower channel |   |   |   |   |   |   |   |   |
| A1 | Mobilization, erosion control, dewatering | 1 | LS | 186000 | 1 | 186000 | 186000 |   |
| A2 | Cuthbert Ferry Road crossing: remove twin 60 in. pipe, install twin 10 x 7 ft box culvert, rebuild road | 1 | LS | 918000 | 0 | 918000 | 0 | County pays for and is building the crossing (November 9 letter). Work under contract is not eligible (Manual 1.2). |
| A3 | Outfall structure with four self-regulating tide gates, 72 in. | 1 | LS | 836000 | 1 | 836000 | 836000 |   |
| A4 | Lower channel enlargement and bench | 3400 | LF | 168 | 1 | 571200 | 571200 |   |
| A5 | Bank stabilization, rock toe | 1150 | LF | 205 | 1 | 235750 | 235750 |   |
| A6 | Utility relocation, water and fiber | 1 | LS | 94000 | 1 | 94000 | 94000 |   |
| A7 | Marsh mitigation credits | 3.2 | AC | 72000 | 1 | 230400 | 230400 |   |
|   | Construction subtotal |   |   |   |   | 3071350 | 2153350 |   |
|   | Contingency |   |   |   |   | 767838 | 538338 |   |
|   | Design and permitting |   |   |   |   | 460702 | 323002 |   |
|   | Construction management |   |   |   |   | 268743 | 188418 |   |
|   | Watershed study and modeling, billed FY2023 to FY2026, Measure A portion |   |   | 121400 | 0 | 121400 | 0 | Past spending, the same whatever the Board decides. The Trust does not pay for studies (Manual 1.2). |
|   | Total, Measure A |   |   |   |   | 4,690,033.12 | 3,203,108.12 |   |
| Measure B: Geddes floodplain reconnection |   |   |   |   |   |   |   |   |
| B1 | Mobilization, erosion control, access road | 1 | LS | 158000 | 1 | 158000 | 158000 |   |
| B2 | Clearing and stump removal | 27 | AC | 7400 | 1 | 199800 | 199800 |   |
| B3 | Excavation, haul and place on site | 86500 | CY | 12.6 | 1 | 1089900 | 1089900 |   |
| B4 | Berm breaches and low-water weirs | 5 | EA | 38500 | 1 | 192500 | 192500 |   |
| B5 | Native planting, bottomland hardwood and marsh edge | 31 | AC | 9200 | 1 | 285200 | 285200 |   |
|   | Construction subtotal |   |   |   |   | 1925400 | 1925400 |   |
|   | Contingency |   |   |   |   | 481350 | 481350 |   |
|   | Design and permitting |   |   |   |   | 288810 | 288810 |   |
|   | Construction management |   |   |   |   | 168472 | 168472 |   |
|   | Geddes tract, 46.3 acres (deed recorded May 2021) |   |   | 1150000 | 0 | 1150000 | 0 | Past spending. Replaced by the \$640,000 market value below. Not eligible (Manual 3.4). |
|   | Watershed study and modeling, billed FY2023 to FY2026, Measure B portion |   |   | 97800 | 0 | 97800 | 0 | Past spending, the same whatever the Board decides. The Trust does not pay for studies (Manual 1.2). |
|   | Total, Measure B |   |   |   |   | 4,111,832.50 | 2,864,032.50 |   |
| Measure C: outfall pump station, 120 cfs (needs Measure A) |   |   |   |   |   |   |   |   |
| C1 | Mobilization, dewatering, sheet pile cofferdam | 1 | LS | 342000 | 1 | 342000 | 342000 |   |
| C2 | Pump station structure, wet well, trash rack | 1 | LS | 912000 | 1 | 912000 | 912000 |   |
| C3 | Three 40 cfs axial-flow pumps with motors | 3 | EA | 268000 | 1 | 804000 | 804000 |   |
| C4 | Standby generator, switchgear, controls | 1 | LS | 386000 | 1 | 386000 | 386000 |   |
| C5 | Discharge piping and outlet apron | 1 | LS | 171000 | 1 | 171000 | 171000 |   |
|   | Construction subtotal |   |   |   |   | 2615000 | 2615000 |   |
|   | Contingency |   |   |   |   | 653750 | 653750 |   |
|   | Design and permitting |   |   |   |   | 392250 | 392250 |   |
|   | Construction management |   |   |   |   | 228812 | 228812 |   |
|   | Watershed study and modeling, billed FY2023 to FY2026, Measure C portion |   |   | 66300 | 0 | 66300 | 0 | Past spending, the same whatever the Board decides. The Trust does not pay for studies (Manual 1.2). |
|   | Total, Measure C |   |   |   |   | 3,956,112.50 | 3,889,812.50 |   |
| Measure D: Geddes Landing septic to sewer, 41 homes |   |   |   |   |   |   |   |   |
| D1 | Low-pressure sewer main, 3 in. | 6900 | LF | 61 | 1 | 420900 | 420900 |   |
| D2 | Grinder pump stations | 41 | EA | 8900 | 1 | 364900 | 364900 | Taken as public works: the District would own and service the units. See More\_tests, item 4. |
| D3 | Road and driveway repair | 1 | LS | 88000 | 1 | 88000 | 88000 |   |
| D4 | Tie-in at lift station 9 | 1 | LS | 76500 | 1 | 76500 | 76500 |   |
|   | Construction subtotal |   |   |   |   | 950300 | 950300 |   |
|   | Contingency |   |   |   |   | 237575 | 237575 |   |
|   | Design and permitting |   |   |   |   | 142545 | 142545 |   |
|   | Construction management |   |   |   |   | 83151.2 | 83151.2 |   |
|   | Total, Measure D |   |   |   |   | 1,413,571.25 | 1,413,571.25 |   |
| Costs carried into the study |   |   |   |   |   |   |   |   |
| Measure |   | August draft (\$) |   | Check to draft |   | Counted, June 2024 (\$) | Dec. 2026 prices (\$) | Notes |
| A | Public works first cost, Measure A | 4690033 |   | 0 |   | 3,203,108.12 | 3,460,004.80 |   |
| B | Public works first cost, Measure B | 4111832 |   | 1 |   | 2,864,032.50 | 3,093,734.53 |   |
| C | Public works first cost, Measure C | 3956112 |   | 1 |   | 3,889,812.50 | 4,201,784.46 |   |
| D | Public works first cost, Measure D | 1413571 |   | 0 |   | 1,413,571.25 | 1,526,942.93 |   |
| E1 | House raising, owners who said Yes (Signup sheet) | 3560562 |   | 0 |   | 2563452 | 2,769,046.78 |   |

… (13 more rows in the original file)

**Sheet: Signup**

| House raising: sign-up, cost and economics by house |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Answers from Ms. Hussain's letter of November 30, 2026. Only a plain Yes is counted. Change column E to test other sign-ups. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Unit prices, June 2024 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Crawl space house, \$ per sf |   |   | 84 |   |   | Slab house, \$ per sf |   |   |   |   | 138 |   |   |   |   |
| Utilities, stairs, HVAC, permit, survey, \$ per house |   |   | 28500 |   |   | Move-out and storage, 12 weeks, \$ per house |   |   |   |   | 12600 |   |   |   |   |
| Source: cost opinion Rev. 2, Home elevation tab. Contingency is inside these prices. Prices hold for six or more houses per neighborhood. Columns M to P are for the reviewer. Resolution 2026-20 bars choosing single houses. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Address | Neighborhood | Answer | Counted (1/0) | Foundation | Footprint (sf) | Floor now (NAVD88) | Cost, June 2024 (\$) | Cost, Dec. 2026 (\$) | Owner share (\$) | Owner share if counted (\$) | Yearly cost (\$) | Yearly benefit, nothing else built (\$) | Yearly benefit, with A and B built (\$) | Net with A and B built (\$) |
| CB-062 | 2509 Sweetgum Cir | Willow Bend | Yes | 1 | Crawl | 1575 | 9.85 | 173400 | 187307 | 46826.8 | 46826.8 | 7852.83 | 15159.1 | 5667.79 | -2185.04 |
| CB-063 | 2511 Sweetgum Cir | Willow Bend | No reply | 0 | Crawl | 1212 | 10.09 | 142908 | 154370 | 38592.4 | 0 | 6471.92 | 8734.54 | 3240.74 | -3231.18 |
| CB-064 | 2516 Sweetgum Cir | Willow Bend | Yes, if there is no cost to me | 0 | Crawl | 2028 | 9.64 | 211452 | 228411 | 57102.7 | 0 | 9576.1 | 32264.5 | 12997.7 | 3421.57 |
| CB-065 | 2520 Sweetgum Cir | Willow Bend | Yes | 1 | Crawl | 2013 | 10.19 | 210192 | 227050 | 56762.5 | 56762.5 | 9519.04 | 14592.5 | 5318.28 | -4200.76 |
| CB-066 | 2522 Sweetgum Cir | Willow Bend | No reply | 0 | Crawl | 1744 | 9.64 | 187596 | 202642 | 50660.4 | 0 | 8495.73 | 26129.9 | 10794.4 | 2298.67 |
| CB-067 | 2524 Sweetgum Cir | Willow Bend | Yes | 1 | Slab | 1490 | 9.34 | 246720 | 266508 | 66626.9 | 66626.9 | 11173.3 | 17235.3 | 6770.34 | -4402.95 |
| CB-068 | 2528 Sweetgum Cir | Willow Bend | Yes | 1 | Crawl | 1916 | 9.23 | 202044 | 218248 | 54562.1 | 54562.1 | 9150.04 | 29346.2 | 12113.9 | 2963.88 |
| CB-080 | 2107 Willow Bend Ct | Willow Bend | Yes | 1 | Slab | 1966 | 9.85 | 312408 | 337464 | 84366 | 84366 | 14148.1 | 16027.8 | 5696.19 | -8451.95 |
| CB-081 | 2112 Willow Bend Ct | Willow Bend | Yes | 1 | Slab | 1466 | 9.86 | 243408 | 262930 | 65732.5 | 65732.5 | 11023.3 | 12260.9 | 4365.27 | -6658.04 |
| CB-082 | 2116 Willow Bend Ct | Willow Bend | Yes | 1 | Slab | 1394 | 9.73 | 233472 | 252197 | 63049.2 | 63049.2 | 10573.3 | 11169.2 | 4088.16 | -6485.17 |
| CB-083 | 2118 Willow Bend Ct | Willow Bend | No | 0 | Slab | 1403 | 10.06 | 234714 | 253539 | 63384.7 | 0 | 10629.6 | 9927.43 | 3560.72 | -7068.85 |
| CB-084 | 2123 Willow Bend Ct | Willow Bend | Yes | 1 | Crawl | 1659 | 9.76 | 180456 | 194929 | 48732.2 | 48732.2 | 8172.37 | 13598.3 | 4932.67 | -3239.7 |
| CB-085 | 2125 Willow Bend Ct | Willow Bend | No | 0 | Crawl | 2135 | 9.2 | 220440 | 238120 | 59529.9 | 0 | 9983.14 | 41057.7 | 17052.9 | 7069.8 |
| CB-086 | 2128 Willow Bend Ct | Willow Bend | Yes | 1 | Slab | 1648 | 9.64 | 268524 | 290060 | 72515.1 | 72515.1 | 12160.7 | 18453 | 6882.27 | -5278.47 |
| CB-087 | 2130 Willow Bend Ct | Willow Bend | Yes | 1 | Slab | 1718 | 9.49 | 278184 | 300495 | 75123.8 | 75123.8 | 12598.2 | 22015.2 | 8200.64 | -4397.58 |
| CB-088 | 2132 Willow Bend Ct | Willow Bend | Yes | 1 | Crawl | 2066 | 10.03 | 214644 | 231859 | 57964.7 | 57964.7 | 9720.66 | 13130.9 | 4734.59 | -4986.07 |
| CB-106 | 2107 Dill's Landing Rd | Dill's Landing | Yes | 1 | Crawl | 1715 | 7.42 | 185160 | 200010 | 50002.6 | 50002.6 | 8385.41 | 36538.5 | 17790.8 | 9405.36 |
| CB-107 | 2110 Dill's Landing Rd | Dill's Landing | No | 0 | Crawl | 1513 | 6.96 | 168192 | 181681 | 45420.3 | 0 | 7616.97 | 36739.8 | 20412.7 | 12795.7 |
| CB-108 | 2115 Dill's Landing Rd | Dill's Landing | Yes | 1 | Slab | 1514 | 7.55 | 250032 | 270085 | 67521.3 | 67521.3 | 11323.3 | 28348.1 | 13403.8 | 2080.48 |
| CB-109 | 2120 Dill's Landing Rd | Dill's Landing | No | 0 | Crawl | 1503 | 7.49 | 167352 | 180774 | 45193.5 | 0 | 7578.93 | 33030 | 15736.6 | 8157.64 |
| CB-110 | 2125 Dill's Landing Rd | Dill's Landing | Yes | 1 | Slab | 2497 | 7.51 | 385686 | 416619 | 104155 | 104155 | 17466.7 | 43157 | 20506.1 | 3039.39 |
| CB-111 | 2129 Dill's Landing Rd | Dill's Landing | Yes | 1 | Slab | 1918 | 7.66 | 305784 | 330309 | 82577.1 | 82577.1 | 13848.1 | 26313.5 | 12338.3 | -1509.88 |
| CB-112 | 2136 Dill's Landing Rd | Dill's Landing | No reply | 0 | Crawl | 2069 | 7.54 | 214896 | 232131 | 58032.8 | 0 | 9732.07 | 39652.8 | 18762 | 9029.89 |
| CB-113 | 2141 Dill's Landing Rd | Dill's Landing | No | 0 | Slab | 1296 | 7.75 | 219948 | 237588 | 59397.1 | 0 | 9960.86 | 23821.9 | 11419.4 | 1458.51 |
| CB-114 | 1606 Heron Slip | Dill's Landing | Yes | 1 | Crawl | 1950 | 8.22 | 204900 | 221333 | 55333.4 | 55333.4 | 9279.38 | 24973.7 | 11830.6 | 2551.19 |
| CB-115 | 1610 Heron Slip | Dill's Landing | Yes | 1 | Crawl | 1640 | 7.9 | 178860 | 193205 | 48301.2 | 48301.2 | 8100.1 | 23971.5 | 11221.2 | 3121.06 |
| CB-116 | 1615 Heron Slip | Dill's Landing | Yes | 1 | Crawl | 1632 | 7.58 | 178188 | 192479 | 48119.8 | 48119.8 | 8069.66 | 34956.1 | 17141.4 | 9071.71 |
| CB-117 | 1618 Heron Slip | Dill's Landing | No reply | 0 | Crawl | 1704 | 7.67 | 184236 | 199012 | 49753 | 0 | 8343.56 | 32102.5 | 15213.1 | 6869.53 |
| CB-118 | 1625 Heron Slip | Dill's Landing | Yes | 1 | Slab | 1226 | 8.32 | 210288 | 227154 | 56788.4 | 56788.4 | 9523.39 | 10516.7 | 4931.06 | -4592.32 |
| CB-119 | 1627 Heron Slip | Dill's Landing | Yes | 1 | Crawl | 1914 | 7.78 | 201876 | 218067 | 54516.7 | 54516.7 | 9142.43 | 40572.3 | 19517.5 | 10375.1 |
| Measure | Neighborhood | Houses | Counted | Cost, June 2024, all (\$) |   | Cost, June 2024, counted (\$) |   | Cost, Dec. 2026, counted (\$) | Owner share (\$) | Average owner share (\$) | Cost, Dec. 2026, all (\$) | Least owner share (\$) | Most owner share (\$) | Six or more? |   |
| E1 | Willow Bend | 16 | 11 | 3560562 |   | 2563452 |   | 2,769,046.78 | 692262 | 62932.9 | 3,846,127.30 | 46826.8 | 84366 | yes |   |
| E2 | Dill's Landing | 14 | 9 | 3055398 |   | 2100774 |   | 2,269,260.93 | 567315 | 63035 | 3,300,447.98 | 48119.8 | 104155 | yes |   |

**Sheet: Bacteria**

| Station 12B-41: will the Cuthbert lease reopen? |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| State monthly samples as received. The State tests two numbers: the geometric mean and the estimated 90th percentile (the level only one sample in ten should exceed). |   |   |   |   |   |   |   |   |   |   |   |   |
| Standards for an approved harvest area |   |   |   |   |   |   |   |   |   |   |   |   |
| Geometric mean, no more than |   |   |   |   | 14 | MPN per 100 mL. August draft, section 4 |   |   |   |   |   |   |
| Estimated 90th percentile, no more than |   |   |   |   | 43 | MPN per 100 mL, five-tube test. National Shellfish Sanitation Program Model Ordinance and S.C. Regulation 61-47. Not in the enclosures: confirm with the State. |   |   |   |   |   |   |
| Estimated 90th percentile = 10 ^ (mean of logs + 1.28 x standard deviation of logs) |   |   |   |   |   |   |   |   |   |   |   |   |
| Measures |   | Drop |   | Geometric mean | 90th percentile | Mean met? | 90th met? | Both met (1/0) |   |   |   |   |
| None |   | 0 |   | 23.2461 | 104.741 | NO | NO | 0 | Drops are from the August draft, section 4, and apply to every sample. |   |   |   |
| D |   | 0.29 |   | 16.5047 | 74.3663 | NO | NO | 0 | The floodplain alone (B) meets the mean but not the 90th percentile. |   |   |   |
| B |   | 0.44 |   | 13.0178 | 58.6551 | yes | NO | 0 | A, C, E1 and E2 do not change bacteria. |   |   |   |
| B+D |   | 0.66 |   | 7.9037 | 35.612 | yes | yes | 1 |   |   |   |   |
| When? The State looks at the latest three years. Samples taken before the works count until they age out. |   |   |   |   |   |   |   |   |   |   |   |   |
| Cleaner samples |   |   |   | Geometric mean | 90th percentile |   |   | Both met? |   |   |   |   |
| 12 | months after both B and D start working |   |   | 16.2247 | 100.734 |   |   | NO | Works start January 1, 2030. Three full years end December 2032. |   |   |   |
| 24 | months after both B and D start working |   |   | 11.3241 | 61.6554 |   |   | NO | First harvest year used: 2033. |   |   |   |
| 30 | months after both B and D start working |   |   | 9.4605 | 44.8033 |   |   | NO |   |   |   |   |
| 36 | months after both B and D start working |   |   | 7.9037 | 35.612 |   |   | yes |   |   |   |   |
| DATE | TIME | TIDE | WATER\_TEMP\_C | SALINITY\_PPT | RAIN\_PRIOR\_48H\_IN | FC\_MPN\_PER\_100ML |   | log10 | log10, last 12 cleaner | log10, last 24 cleaner | log10, last 30 cleaner | log10, last 36 cleaner |
| 2023-11-30 | 11:31 | Low | 11.4 | 24.7 | 0.22 | 22 |   | 1.3424 | 1.3424 | 1.3424 | 1.3424 | 0.8739 |
| 2024-01-03 | 12:27 | Ebb | 10.3 | 26.1 | 0 | 11 |   | 1.0414 | 1.0414 | 1.0414 | 1.0414 | 0.5729 |
| 2024-02-02 | 13:46 | High | 10.5 | 27.5 | 0.5 | 4 |   | 0.6021 | 0.6021 | 0.6021 | 0.6021 | 0.1335 |
| 2024-03-03 | 12:46 | Ebb | 13.4 | 23.4 | 0.32 | 7.8 |   | 0.8921 | 0.8921 | 0.8921 | 0.8921 | 0.4236 |
| 2024-03-30 | 08:28 | High | 14.9 | 17.3 | 2.28 | 130 |   | 2.1139 | 2.1139 | 2.1139 | 2.1139 | 1.6454 |
| 2024-05-04 | 10:48 | High | 24.6 | 24.7 | 1.31 | 49 |   | 1.6902 | 1.6902 | 1.6902 | 1.6902 | 1.2217 |
| 2024-06-08 | 14:24 | Low | 27.5 | 25.1 | 0 | 14 |   | 1.1461 | 1.1461 | 1.1461 | 0.6776 | 0.6776 |
| 2024-07-11 | 13:46 | High | 28.5 | 28.5 | 0.34 | 49 |   | 1.6902 | 1.6902 | 1.6902 | 1.2217 | 1.2217 |
| 2024-08-07 | 08:53 | Flood | 27.7 | 27 | 0.01 | 9.3 |   | 0.9685 | 0.9685 | 0.9685 | 0.5 | 0.5 |
| 2024-09-12 | 13:27 | Ebb | 23 | 26.3 | 0.08 | 27 |   | 1.4314 | 1.4314 | 1.4314 | 0.9628 | 0.9628 |
| 2024-10-05 | 14:31 | Flood | 19.7 | 21.9 | 0.66 | 170 |   | 2.2304 | 2.2304 | 2.2304 | 1.7619 | 1.7619 |
| 2024-11-10 | 14:10 | High | 14.7 | 17.9 | 0.71 | 95 |   | 1.9777 | 1.9777 | 1.9777 | 1.5092 | 1.5092 |
| 2024-12-14 | 10:16 | Flood | 10.1 | 26.1 | 0.05 | 13 |   | 1.1139 | 1.1139 | 0.6454 | 0.6454 | 0.6454 |
| 2025-01-05 | 13:07 | High | 8.2 | 24.2 | 0.28 | 34 |   | 1.5315 | 1.5315 | 1.063 | 1.063 | 1.063 |
| 2025-02-09 | 14:05 | Low | 9.7 | 19.6 | 1.06 | 79 |   | 1.8976 | 1.8976 | 1.4291 | 1.4291 | 1.4291 |
| 2025-03-13 | 14:01 | Low | 15.3 | 21.1 | 0.7 | 350 |   | 2.5441 | 2.5441 | 2.0755 | 2.0755 | 2.0755 |
| 2025-04-19 | 13:02 | Ebb | 17.9 | 25.3 | 0.02 | 34 |   | 1.5315 | 1.5315 | 1.063 | 1.063 | 1.063 |
| 2025-05-17 | 08:43 | High | 23.2 | 28.6 | 0.1 | 46 |   | 1.6628 | 1.6628 | 1.1942 | 1.1942 | 1.1942 |
| 2025-06-15 | 12:14 | High | 26.2 | 22.5 | 0.01 | 4.5 |   | 0.6532 | 0.6532 | 0.1847 | 0.1847 | 0.1847 |
| 2025-07-14 | 09:54 | High | 29 | 27.6 | 0.26 | 46 |   | 1.6628 | 1.6628 | 1.1942 | 1.1942 | 1.1942 |
| 2025-08-20 | 09:25 | High | 27 | 23.7 | 0.4 | 9.3 |   | 0.9685 | 0.9685 | 0.5 | 0.5 | 0.5 |
| 2025-09-14 | 09:36 | Flood | 25 | 15.8 | 0.52 | 79 |   | 1.8976 | 1.8976 | 1.4291 | 1.4291 | 1.4291 |
| 2025-10-17 | 12:15 | Ebb | 19.4 | 25.4 | 0.41 | 17 |   | 1.2304 | 1.2304 | 0.7619 | 0.7619 | 0.7619 |
| 2025-11-16 | 10:17 | Ebb | 16.6 | 25.3 | 0.14 | 49 |   | 1.6902 | 1.6902 | 1.2217 | 1.2217 | 1.2217 |
| 2025-12-19 | 09:10 | High | 11.5 | 25.3 | 0.04 | 4 |   | 0.6021 | 0.1335 | 0.1335 | 0.1335 | 0.1335 |
| 2026-01-26 | 10:05 | Ebb | 8.8 | 24.4 | 0.06 | 21 |   | 1.3222 | 0.8537 | 0.8537 | 0.8537 | 0.8537 |
| 2026-02-25 | 12:25 | Flood | 11 | 16.1 | 0.58 | 110 |   | 2.0414 | 1.5729 | 1.5729 | 1.5729 | 1.5729 |
| 2026-03-27 | 11:48 | Flood | 14.7 | 23.7 | 0 | 27 |   | 1.4314 | 0.9628 | 0.9628 | 0.9628 | 0.9628 |
| 2026-04-21 | 14:04 | Low | 19.1 | 27.7 | 0.56 | 33 |   | 1.5185 | 1.05 | 1.05 | 1.05 | 1.05 |
| 2026-05-22 | 09:22 | Ebb | 23.6 | 26.4 | 0.48 | 17 |   | 1.2304 | 0.7619 | 0.7619 | 0.7619 | 0.7619 |
| 2026-06-24 | 09:00 | Low | 28 | 25.3 | 0.01 | 23 |   | 1.3617 | 0.8932 | 0.8932 | 0.8932 | 0.8932 |
| 2026-07-23 | 11:57 | Ebb | 26.8 | 27.5 | 0.05 | 6.1 |   | 0.7853 | 0.3168 | 0.3168 | 0.3168 | 0.3168 |
| 2026-08-30 | 14:31 | High | 28.6 | 26.1 | 0.01 | 6.1 |   | 0.7853 | 0.3168 | 0.3168 | 0.3168 | 0.3168 |
| 2026-09-24 | 12:48 | High | 23.4 | 25.2 | 0.01 | 17 |   | 1.2304 | 0.7619 | 0.7619 | 0.7619 | 0.7619 |
| 2026-10-24 | 11:23 | High | 17.4 | 23.4 | 1.78 | 13 |   | 1.1139 | 0.6454 | 0.6454 | 0.6454 | 0.6454 |
| 2026-12-04 | 11:01 | Ebb | 13.1 | 27 | 0.16 | 1.8 |   | 0.2553 | -0.2132 | -0.2132 | -0.2132 | -0.2132 |

**Sheet: Oysters**

| Oyster benefit: what the country gains if the lease reopens |   |   |   |   |
|---|---|---|---|---|
| From Mr. Carpenter's spreadsheet, 2026 prices. The benefit is the gain in net income, not sales. |   |   |   |   |
|   | Toler Creek (now) | Cuthbert (if open) | Change | Treatment |
| Oysters sold | 291000 | 874000 | 583000 |   |
| Price, \$ each | 0.7 | 0.7 |   |   |
| Sales | 203700 | 611800 | 408100 | Sales of \$611,800 are not the benefit: most of it pays for seed, gear and labor that could be used elsewhere. |
| Seed | 17400 | 50600 | 33200 |   |
| Bags, cages, line (wear) | 13900 | 34200 | 20300 |   |
| Boats and truck (wear) | 21500 | 36800 | 15300 |   |
| Hired hands | 61200 | 156900 | 95700 |   |
| Fuel, ice, tags, packing | 22800 | 49700 | 26900 |   |
| Insurance, permits, dock | 11600 | 15900 | 4300 |   |
| Costs paid | 148400 | 344100 | 195700 |   |
| Family hours, not paid | 1650 | 2350 | 700 |   |
| Value of an hour, \$ | 24 | 24 |   |   |
| Family labor at market wage | 39600 | 56400 | 16800 | Family time has a value even though no one is paid for it. |
| Net income after all labor | 15700 | 211300 | 195600 | Mr. Carpenter would close Toler Creek, so its net income is lost and must be subtracted. |
| Yearly gain at full production |   |   | 195600 |   |
| Move, new cages and floating dock, one time |   |   | 172000 | Spent at the start of the first harvest year |
| Average yearly value over 2030 to 2079, base case |   |   | 166808 | Counted only for plans that meet both bacteria standards (Bacteria sheet), from the first harvest year |
| Taken from Mr. Carpenter: full production in the first open year, the same price at either lease, and his own cost figures. The study has not audited them. |   |   |   |   |

**Sheet: Discounting**

| Discounting factors |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One column per test setting on Inputs. Yearly amounts fall at the end of each year, counted from January 1, 2030. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Factor | Base | (a) High sea level | (b) 7 percent | (c) Capital +25% | What-if |   |   |   |   |   |   |   |   |   |
|   | Discount rate | 0.0325 | 0.0325 | 0.07 | 0.0325 | 0.0325 |   |   |   |   |   |   |   |   |   |
|   | Spreads a sum over 50 years (capital recovery) | 0.0407 | 0.0407 | 0.0725 | 0.0407 | 0.0407 |   |   |   |   |   |   |   |   |   |
|   | Interest during construction, first cost | 1.0293 | 1.0293 | 1.0634 | 1.0293 | 1.0293 |   |   |   |   |   |   |   |   |   |
|   | Interest during construction, land | 1.0661 | 1.0661 | 1.1449 | 1.0661 | 1.0661 |   |   |   |   |   |   |   |   |   |
|   | Weight on 2080 damage in the yearly average | 0.3621 | 0.3621 | 0.2506 | 0.3621 | 0.3621 |   |   |   |   |   |   |   |   |   |
|   | Present value factor, end of year 25 | 0.4495 | 0.4495 | 0.1842 | 0.4495 | 0.4495 |   |   |   |   |   |   |   |   |   |
|   | Oyster benefit, yearly average (\$) | 166808 | 166808 | 148232 | 166808 | 166808 |   |   |   |   |   |   |   |   |   |
|   | Yearly average damage = damage in 2030 + (damage in 2080 - damage in 2030) x weight. Damage moves in a straight line from 2030 to 2080 (Manual 5.5). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Land interest runs from January 1, 2028. Design, houses and public works all follow the 40/60 split (August draft, section 3). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Calendar year | Year of operation | Damage ramp (0 in 2030, 1 in 2080) |   |   |   |   | Present value factor: base | Present value factor: high | Present value factor: 7% | Present value factor: +25% | Present value factor: what-if | Oyster gain x factor: base | Oyster gain x factor: high | Oyster gain x factor: 7% | Oyster gain x factor: +25% |
| 2030 | 1 | 0 |   |   |   |   | 0.9685 | 0.9685 | 0.9346 | 0.9685 | 0.9685 | 0 | 0 | 0 | 0 |
| 2031 | 2 | 0.02 |   |   |   |   | 0.938 | 0.938 | 0.8734 | 0.938 | 0.938 | 0 | 0 | 0 | 0 |
| 2032 | 3 | 0.04 |   |   |   |   | 0.9085 | 0.9085 | 0.8163 | 0.9085 | 0.9085 | 0 | 0 | 0 | 0 |
| 2033 | 4 | 0.06 |   |   |   |   | 0.8799 | 0.8799 | 0.7629 | 0.8799 | 0.8799 | 172111 | 172111 | 149222 | 172111 |
| 2034 | 5 | 0.08 |   |   |   |   | 0.8522 | 0.8522 | 0.713 | 0.8522 | 0.8522 | 166693 | 166693 | 139460 | 166693 |
| 2035 | 6 | 0.1 |   |   |   |   | 0.8254 | 0.8254 | 0.6663 | 0.8254 | 0.8254 | 161446 | 161446 | 130337 | 161446 |
| 2036 | 7 | 0.12 |   |   |   |   | 0.7994 | 0.7994 | 0.6227 | 0.7994 | 0.7994 | 156365 | 156365 | 121810 | 156365 |
| 2037 | 8 | 0.14 |   |   |   |   | 0.7742 | 0.7742 | 0.582 | 0.7742 | 0.7742 | 151443 | 151443 | 113841 | 151443 |
| 2038 | 9 | 0.16 |   |   |   |   | 0.7499 | 0.7499 | 0.5439 | 0.7499 | 0.7499 | 146676 | 146676 | 106393 | 146676 |
| 2039 | 10 | 0.18 |   |   |   |   | 0.7263 | 0.7263 | 0.5083 | 0.7263 | 0.7263 | 142059 | 142059 | 99433.1 | 142059 |
| 2040 | 11 | 0.2 |   |   |   |   | 0.7034 | 0.7034 | 0.4751 | 0.7034 | 0.7034 | 137587 | 137587 | 92928.2 | 137587 |
| 2041 | 12 | 0.22 |   |   |   |   | 0.6813 | 0.6813 | 0.444 | 0.6813 | 0.6813 | 133256 | 133256 | 86848.7 | 133256 |
| 2042 | 13 | 0.24 |   |   |   |   | 0.6598 | 0.6598 | 0.415 | 0.6598 | 0.6598 | 129062 | 129062 | 81167 | 129062 |
| 2043 | 14 | 0.26 |   |   |   |   | 0.6391 | 0.6391 | 0.3878 | 0.6391 | 0.6391 | 124999 | 124999 | 75857.1 | 124999 |
| 2044 | 15 | 0.28 |   |   |   |   | 0.6189 | 0.6189 | 0.3624 | 0.6189 | 0.6189 | 121065 | 121065 | 70894.4 | 121065 |
| 2045 | 16 | 0.3 |   |   |   |   | 0.5995 | 0.5995 | 0.3387 | 0.5995 | 0.5995 | 117254 | 117254 | 66256.5 | 117254 |
| 2046 | 17 | 0.32 |   |   |   |   | 0.5806 | 0.5806 | 0.3166 | 0.5806 | 0.5806 | 113563 | 113563 | 61922 | 113563 |
| 2047 | 18 | 0.34 |   |   |   |   | 0.5623 | 0.5623 | 0.2959 | 0.5623 | 0.5623 | 109989 | 109989 | 57871 | 109989 |
| 2048 | 19 | 0.36 |   |   |   |   | 0.5446 | 0.5446 | 0.2765 | 0.5446 | 0.5446 | 106527 | 106527 | 54085 | 106527 |
| 2049 | 20 | 0.38 |   |   |   |   | 0.5275 | 0.5275 | 0.2584 | 0.5275 | 0.5275 | 103173 | 103173 | 50546.8 | 103173 |
| 2050 | 21 | 0.4 |   |   |   |   | 0.5109 | 0.5109 | 0.2415 | 0.5109 | 0.5109 | 99925.8 | 99925.8 | 47240 | 99925.8 |
| 2051 | 22 | 0.42 |   |   |   |   | 0.4948 | 0.4948 | 0.2257 | 0.4948 | 0.4948 | 96780.4 | 96780.4 | 44149.5 | 96780.4 |
| 2052 | 23 | 0.44 |   |   |   |   | 0.4792 | 0.4792 | 0.2109 | 0.4792 | 0.4792 | 93734.1 | 93734.1 | 41261.2 | 93734.1 |
| 2053 | 24 | 0.46 |   |   |   |   | 0.4641 | 0.4641 | 0.1971 | 0.4641 | 0.4641 | 90783.6 | 90783.6 | 38561.9 | 90783.6 |
| 2054 | 25 | 0.48 |   |   |   |   | 0.4495 | 0.4495 | 0.1842 | 0.4495 | 0.4495 | 87926 | 87926 | 36039.1 | 87926 |
| 2055 | 26 | 0.5 |   |   |   |   | 0.4354 | 0.4354 | 0.1722 | 0.4354 | 0.4354 | 85158.4 | 85158.4 | 33681.4 | 85158.4 |
| 2056 | 27 | 0.52 |   |   |   |   | 0.4217 | 0.4217 | 0.1609 | 0.4217 | 0.4217 | 82477.8 | 82477.8 | 31478 | 82477.8 |
| 2057 | 28 | 0.54 |   |   |   |   | 0.4084 | 0.4084 | 0.1504 | 0.4084 | 0.4084 | 79881.7 | 79881.7 | 29418.7 | 79881.7 |
| 2058 | 29 | 0.56 |   |   |   |   | 0.3955 | 0.3955 | 0.1406 | 0.3955 | 0.3955 | 77367.2 | 77367.2 | 27494.1 | 77367.2 |
| 2059 | 30 | 0.58 |   |   |   |   | 0.3831 | 0.3831 | 0.1314 | 0.3831 | 0.3831 | 74932 | 74932 | 25695.4 | 74932 |
| 2060 | 31 | 0.6 |   |   |   |   | 0.371 | 0.371 | 0.1228 | 0.371 | 0.371 | 72573.3 | 72573.3 | 24014.4 | 72573.3 |
| 2061 | 32 | 0.62 |   |   |   |   | 0.3594 | 0.3594 | 0.1147 | 0.3594 | 0.3594 | 70288.9 | 70288.9 | 22443.4 | 70288.9 |
| 2062 | 33 | 0.64 |   |   |   |   | 0.348 | 0.348 | 0.1072 | 0.348 | 0.348 | 68076.4 | 68076.4 | 20975.1 | 68076.4 |
| 2063 | 34 | 0.66 |   |   |   |   | 0.3371 | 0.3371 | 0.1002 | 0.3371 | 0.3371 | 65933.6 | 65933.6 | 19602.9 | 65933.6 |
| 2064 | 35 | 0.68 |   |   |   |   | 0.3265 | 0.3265 | 0.0937 | 0.3265 | 0.3265 | 63858.2 | 63858.2 | 18320.5 | 63858.2 |
| 2065 | 36 | 0.7 |   |   |   |   | 0.3162 | 0.3162 | 0.0875 | 0.3162 | 0.3162 | 61848.1 | 61848.1 | 17121.9 | 61848.1 |
| 2066 | 37 | 0.72 |   |   |   |   | 0.3062 | 0.3062 | 0.0818 | 0.3062 | 0.3062 | 59901.4 | 59901.4 | 16001.8 | 59901.4 |
| 2067 | 38 | 0.74 |   |   |   |   | 0.2966 | 0.2966 | 0.0765 | 0.2966 | 0.2966 | 58015.8 | 58015.8 | 14955 | 58015.8 |
| 2068 | 39 | 0.76 |   |   |   |   | 0.2873 | 0.2873 | 0.0715 | 0.2873 | 0.2873 | 56189.7 | 56189.7 | 13976.6 | 56189.7 |
| 2069 | 40 | 0.78 |   |   |   |   | 0.2782 | 0.2782 | 0.0668 | 0.2782 | 0.2782 | 54421 | 54421 | 13062.2 | 54421 |
| 2070 | 41 | 0.8 |   |   |   |   | 0.2695 | 0.2695 | 0.0624 | 0.2695 | 0.2695 | 52708 | 52708 | 12207.7 | 52708 |
| 2071 | 42 | 0.82 |   |   |   |   | 0.261 | 0.261 | 0.0583 | 0.261 | 0.261 | 51048.9 | 51048.9 | 11409.1 | 51048.9 |
| 2072 | 43 | 0.84 |   |   |   |   | 0.2528 | 0.2528 | 0.0545 | 0.2528 | 0.2528 | 49442 | 49442 | 10662.7 | 49442 |
| 2073 | 44 | 0.86 |   |   |   |   | 0.2448 | 0.2448 | 0.0509 | 0.2448 | 0.2448 | 47885.7 | 47885.7 | 9965.12 | 47885.7 |
| 2074 | 45 | 0.88 |   |   |   |   | 0.2371 | 0.2371 | 0.0476 | 0.2371 | 0.2371 | 46378.4 | 46378.4 | 9313.2 | 46378.4 |
| 2075 | 46 | 0.9 |   |   |   |   | 0.2296 | 0.2296 | 0.0445 | 0.2296 | 0.2296 | 44918.6 | 44918.6 | 8703.92 | 44918.6 |
| 2076 | 47 | 0.92 |   |   |   |   | 0.2224 | 0.2224 | 0.0416 | 0.2224 | 0.2224 | 43504.7 | 43504.7 | 8134.51 | 43504.7 |

… (3 more rows and more columns in the original file)

**Sheet: Source\_WSE**

| Source: peak water levels, December 1, 2026 runs |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| As received from Marsh Hen Engineering (WSE\_runs\_2026-12-01.csv), feet NAVD88. Only the key in column A was added. Sea level rise is already in the 2080 levels. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Key (run\|year\|station) | RUN | YEAR | SLR | REACH | STATION | WSE\_99PCT | WSE\_50PCT | WSE\_20PCT | WSE\_10PCT | WSE\_4PCT | WSE\_2PCT | WSE\_1PCT | WSE\_0.2PCT |
| EX\|2030\|214+00 | EX | 2030 | - | 1 | 214+00 | 10.08 | 11.12 | 11.92 | 12.53 | 13.19 | 13.74 | 14.22 | 15.29 |
| NP\|2030\|214+00 | NP | 2030 | - | 1 | 214+00 | 10.08 | 11.11 | 11.9 | 12.51 | 13.17 | 13.72 | 14.2 | 15.28 |
| A\|2030\|214+00 | A | 2030 | - | 1 | 214+00 | 10.08 | 11.11 | 11.9 | 12.51 | 13.17 | 13.72 | 14.2 | 15.28 |
| B\|2030\|214+00 | B | 2030 | - | 1 | 214+00 | 10 | 11 | 11.78 | 12.39 | 13.05 | 13.61 | 14.1 | 15.2 |
| AB\|2030\|214+00 | AB | 2030 | - | 1 | 214+00 | 10.01 | 11.01 | 11.79 | 12.4 | 13.07 | 13.62 | 14.11 | 15.21 |
| AC\|2030\|214+00 | AC | 2030 | - | 1 | 214+00 | 10.08 | 11.11 | 11.9 | 12.51 | 13.17 | 13.72 | 14.2 | 15.28 |
| ABC\|2030\|214+00 | ABC | 2030 | - | 1 | 214+00 | 10.01 | 11.01 | 11.79 | 12.4 | 13.07 | 13.62 | 14.11 | 15.21 |
| EX\|2080I\|214+00 | EX | 2080 | Intermediate | 1 | 214+00 | 10.16 | 11.2 | 12 | 12.61 | 13.27 | 13.82 | 14.29 | 15.36 |
| NP\|2080I\|214+00 | NP | 2080 | Intermediate | 1 | 214+00 | 10.16 | 11.19 | 11.98 | 12.59 | 13.25 | 13.8 | 14.28 | 15.34 |
| A\|2080I\|214+00 | A | 2080 | Intermediate | 1 | 214+00 | 10.16 | 11.19 | 11.98 | 12.59 | 13.25 | 13.8 | 14.28 | 15.34 |
| B\|2080I\|214+00 | B | 2080 | Intermediate | 1 | 214+00 | 10.08 | 11.08 | 11.86 | 12.47 | 13.13 | 13.68 | 14.17 | 15.27 |
| AB\|2080I\|214+00 | AB | 2080 | Intermediate | 1 | 214+00 | 10.09 | 11.09 | 11.87 | 12.48 | 13.14 | 13.69 | 14.18 | 15.28 |
| AC\|2080I\|214+00 | AC | 2080 | Intermediate | 1 | 214+00 | 10.16 | 11.19 | 11.98 | 12.59 | 13.25 | 13.8 | 14.28 | 15.34 |
| ABC\|2080I\|214+00 | ABC | 2080 | Intermediate | 1 | 214+00 | 10.09 | 11.09 | 11.87 | 12.48 | 13.14 | 13.69 | 14.18 | 15.28 |
| EX\|2080H\|214+00 | EX | 2080 | High | 1 | 214+00 | 10.23 | 11.27 | 12.07 | 12.68 | 13.34 | 13.88 | 14.36 | 15.42 |
| NP\|2080H\|214+00 | NP | 2080 | High | 1 | 214+00 | 10.23 | 11.26 | 12.05 | 12.66 | 13.32 | 13.86 | 14.34 | 15.4 |
| A\|2080H\|214+00 | A | 2080 | High | 1 | 214+00 | 10.23 | 11.26 | 12.05 | 12.66 | 13.32 | 13.86 | 14.34 | 15.4 |
| B\|2080H\|214+00 | B | 2080 | High | 1 | 214+00 | 10.15 | 11.15 | 11.93 | 12.54 | 13.2 | 13.75 | 14.24 | 15.33 |
| AB\|2080H\|214+00 | AB | 2080 | High | 1 | 214+00 | 10.16 | 11.16 | 11.94 | 12.55 | 13.21 | 13.76 | 14.25 | 15.34 |
| AC\|2080H\|214+00 | AC | 2080 | High | 1 | 214+00 | 10.23 | 11.26 | 12.05 | 12.66 | 13.32 | 13.86 | 14.34 | 15.4 |
| ABC\|2080H\|214+00 | ABC | 2080 | High | 1 | 214+00 | 10.16 | 11.16 | 11.94 | 12.55 | 13.21 | 13.76 | 14.25 | 15.34 |
| EX\|2030\|198+50 | EX | 2030 | - | 1 | 198+50 | 9.58 | 10.58 | 11.4 | 12.04 | 12.74 | 13.21 | 13.71 | 14.85 |
| NP\|2030\|198+50 | NP | 2030 | - | 1 | 198+50 | 9.57 | 10.57 | 11.39 | 12.02 | 12.72 | 13.19 | 13.69 | 14.84 |
| A\|2030\|198+50 | A | 2030 | - | 1 | 198+50 | 9.57 | 10.57 | 11.39 | 12.02 | 12.72 | 13.19 | 13.69 | 14.84 |
| B\|2030\|198+50 | B | 2030 | - | 1 | 198+50 | 9.5 | 10.47 | 11.27 | 11.9 | 12.6 | 13.08 | 13.59 | 14.77 |
| AB\|2030\|198+50 | AB | 2030 | - | 1 | 198+50 | 9.51 | 10.48 | 11.28 | 11.92 | 12.61 | 13.09 | 13.6 | 14.77 |
| AC\|2030\|198+50 | AC | 2030 | - | 1 | 198+50 | 9.57 | 10.57 | 11.39 | 12.02 | 12.72 | 13.19 | 13.69 | 14.84 |
| ABC\|2030\|198+50 | ABC | 2030 | - | 1 | 198+50 | 9.51 | 10.48 | 11.28 | 11.92 | 12.61 | 13.09 | 13.6 | 14.77 |
| EX\|2080I\|198+50 | EX | 2080 | Intermediate | 1 | 198+50 | 9.66 | 10.66 | 11.48 | 12.12 | 12.81 | 13.28 | 13.78 | 14.92 |
| NP\|2080I\|198+50 | NP | 2080 | Intermediate | 1 | 198+50 | 9.65 | 10.65 | 11.47 | 12.1 | 12.79 | 13.26 | 13.76 | 14.91 |
| A\|2080I\|198+50 | A | 2080 | Intermediate | 1 | 198+50 | 9.65 | 10.65 | 11.47 | 12.1 | 12.79 | 13.26 | 13.76 | 14.91 |
| B\|2080I\|198+50 | B | 2080 | Intermediate | 1 | 198+50 | 9.58 | 10.55 | 11.35 | 11.98 | 12.67 | 13.15 | 13.66 | 14.83 |
| AB\|2080I\|198+50 | AB | 2080 | Intermediate | 1 | 198+50 | 9.59 | 10.56 | 11.36 | 11.99 | 12.69 | 13.16 | 13.67 | 14.84 |
| AC\|2080I\|198+50 | AC | 2080 | Intermediate | 1 | 198+50 | 9.65 | 10.65 | 11.47 | 12.1 | 12.79 | 13.26 | 13.76 | 14.91 |
| ABC\|2080I\|198+50 | ABC | 2080 | Intermediate | 1 | 198+50 | 9.59 | 10.56 | 11.36 | 11.99 | 12.69 | 13.16 | 13.67 | 14.84 |
| EX\|2080H\|198+50 | EX | 2080 | High | 1 | 198+50 | 9.73 | 10.73 | 11.55 | 12.19 | 12.88 | 13.35 | 13.85 | 14.98 |
| NP\|2080H\|198+50 | NP | 2080 | High | 1 | 198+50 | 9.72 | 10.72 | 11.54 | 12.17 | 12.86 | 13.33 | 13.83 | 14.97 |
| A\|2080H\|198+50 | A | 2080 | High | 1 | 198+50 | 9.72 | 10.72 | 11.54 | 12.17 | 12.86 | 13.33 | 13.83 | 14.97 |
| B\|2080H\|198+50 | B | 2080 | High | 1 | 198+50 | 9.65 | 10.62 | 11.42 | 12.05 | 12.74 | 13.22 | 13.73 | 14.89 |
| AB\|2080H\|198+50 | AB | 2080 | High | 1 | 198+50 | 9.66 | 10.63 | 11.43 | 12.06 | 12.75 | 13.23 | 13.74 | 14.9 |
| AC\|2080H\|198+50 | AC | 2080 | High | 1 | 198+50 | 9.72 | 10.72 | 11.54 | 12.17 | 12.86 | 13.33 | 13.83 | 14.97 |
| ABC\|2080H\|198+50 | ABC | 2080 | High | 1 | 198+50 | 9.66 | 10.63 | 11.43 | 12.06 | 12.75 | 13.23 | 13.74 | 14.9 |
| EX\|2030\|181+00 | EX | 2030 | - | 1 | 181+00 | 9.12 | 10.09 | 10.91 | 11.51 | 12.22 | 12.74 | 13.21 | 14.32 |
| NP\|2030\|181+00 | NP | 2030 | - | 1 | 181+00 | 9.12 | 10.08 | 10.9 | 11.49 | 12.2 | 12.72 | 13.19 | 14.31 |
| A\|2030\|181+00 | A | 2030 | - | 1 | 181+00 | 9.12 | 10.08 | 10.9 | 11.49 | 12.2 | 12.72 | 13.19 | 14.31 |
| B\|2030\|181+00 | B | 2030 | - | 1 | 181+00 | 9.05 | 9.98 | 10.78 | 11.37 | 12.08 | 12.6 | 13.09 | 14.24 |
| AB\|2030\|181+00 | AB | 2030 | - | 1 | 181+00 | 9.05 | 9.99 | 10.79 | 11.38 | 12.1 | 12.61 | 13.1 | 14.24 |
| AC\|2030\|181+00 | AC | 2030 | - | 1 | 181+00 | 9.12 | 10.08 | 10.9 | 11.49 | 12.2 | 12.72 | 13.19 | 14.31 |
| ABC\|2030\|181+00 | ABC | 2030 | - | 1 | 181+00 | 9.05 | 9.99 | 10.79 | 11.38 | 12.1 | 12.61 | 13.1 | 14.24 |
| EX\|2080I\|181+00 | EX | 2080 | Intermediate | 1 | 181+00 | 9.2 | 10.17 | 10.99 | 11.59 | 12.3 | 12.81 | 13.29 | 14.39 |
| NP\|2080I\|181+00 | NP | 2080 | Intermediate | 1 | 181+00 | 9.2 | 10.16 | 10.98 | 11.57 | 12.28 | 12.79 | 13.27 | 14.38 |
| A\|2080I\|181+00 | A | 2080 | Intermediate | 1 | 181+00 | 9.2 | 10.16 | 10.98 | 11.57 | 12.28 | 12.79 | 13.27 | 14.38 |
| B\|2080I\|181+00 | B | 2080 | Intermediate | 1 | 181+00 | 9.13 | 10.06 | 10.86 | 11.45 | 12.16 | 12.68 | 13.17 | 14.3 |
| AB\|2080I\|181+00 | AB | 2080 | Intermediate | 1 | 181+00 | 9.13 | 10.07 | 10.87 | 11.46 | 12.17 | 12.69 | 13.18 | 14.31 |
| AC\|2080I\|181+00 | AC | 2080 | Intermediate | 1 | 181+00 | 9.2 | 10.16 | 10.98 | 11.57 | 12.28 | 12.79 | 13.27 | 14.38 |
| ABC\|2080I\|181+00 | ABC | 2080 | Intermediate | 1 | 181+00 | 9.13 | 10.07 | 10.87 | 11.46 | 12.17 | 12.69 | 13.18 | 14.31 |
| EX\|2080H\|181+00 | EX | 2080 | High | 1 | 181+00 | 9.27 | 10.24 | 11.06 | 11.66 | 12.37 | 12.88 | 13.35 | 14.45 |

… (258 more rows in the original file)

**Sheet: Inventory**

| Structure inventory and the floor used for each building |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to Q as received (Structure\_Inventory\_2026.xlsx). Columns R to Y were added. Damage uses building value only (column O). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| As received |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | TMS no. | Address | Neighborhood | Reach | Nearest model station | Inside District? | Type | Year built | Foundation | Footprint (sf) | Finished floor elev. as recorded | Elevation source | Land value (\$) | Building value (\$) | Total value (\$) |
| CB-001 | 311-01-00-101 | 1307 Geddes Landing Rd | Geddes Landing | 1 | 214+00 | Yes | 1-story res | 1964 | Slab | 1567 | 14.8 | Level loop 3/10/26 NAVD88 | 90500 | 207400 | 297900 |
| CB-002 | 311-01-00-102 | 1312 Geddes Landing Rd | Geddes Landing | 1 | 214+00 | Yes | 1-story res | 1975 | Crawl | 1463 | 16.01 | Level loop 3/12/26 NAVD88 | 118000 | 199900 | 317900 |
| CB-003 | 311-01-00-103 | 1316 Geddes Landing Rd | Geddes Landing | 1 | 214+00 | Yes | 1-story res | 1997 | Slab | 1858 | 14.94 | EC 12/2000 NGVD29 | 199000 | 324700 | 523700 |
| CB-004 | 311-01-00-104 | 1323 Geddes Landing Rd | Geddes Landing | 1 | 214+00 | Yes | 2-story res | 1996 | Crawl | 1269 | 13.45 | EC 08/2021 NAVD88 | 146500 | 279600 | 426100 |
| CB-005 | 311-01-00-105 | 1327 Geddes Landing Rd | Geddes Landing | 1 | 214+00 | Yes | 1-story res | 1973 | Crawl | 1635 | 13.45 | Level loop 2/25/26 NAVD88 | 91500 | 242400 | 333900 |
| CB-006 | 311-01-00-106 | 1334 Geddes Landing Rd | Geddes Landing | 1 | 214+00 | Yes | Mobile home | 1983 | Piers | 1180 | 13.92 | Level loop 2/25/26 NAVD88 | 112000 | 61000 | 173000 |
| CB-007 | 311-01-00-107 | 1341 Geddes Landing Rd | Geddes Landing | 1 | 214+00 | Yes | 2-story res | 1985 | Slab | 1915 | 14.07 | Level loop 3/12/26 NAVD88 | 146000 | 442900 | 588900 |
| CB-008 | 311-01-00-108 | 1345 Geddes Landing Rd | Geddes Landing | 1 | 214+00 | Yes | 1-story res | 1973 | Crawl | 2057 | 13.7 | Level loop 3/11/26 NAVD88 | 146000 | 257200 | 403200 |
| CB-009 | 311-01-00-109 | 1352 Geddes Landing Rd | Geddes Landing | 1 | 214+00 | Yes | 1-story res | 1991 | Crawl | 1878 | 15.2 | EC 02/2005 NGVD29 | 106500 | 231500 | 338000 |
| CB-010 | 311-01-00-110 | 1354 Geddes Landing Rd | Geddes Landing | 1 | 214+00 | Yes | 1-story res | 1979 | Slab | 1850 | 16.39 | EC 03/2002 NGVD29 | 160000 | 282000 | 442000 |
| CB-011 | 311-01-00-111 | 1357 Geddes Landing Rd | Geddes Landing | 1 | 214+00 | Yes | 2-story res | 1964 | Crawl | 1293 | 15.36 | EC 09/1998 NGVD29 | 196500 | 310000 | 506500 |
| CB-012 | 311-01-00-112 | 1361 Geddes Landing Rd | Geddes Landing | 1 | 214+00 | Yes | 1-story res | 1979 | Slab | 1844 | 13.61 | Level loop 3/10/26 NAVD88 | 104500 | 309900 | 414400 |
| CB-013 | 311-01-00-113 | 2714 Hollis Oak Ln | Geddes Landing | 1 | 198+50 | Yes | 1-story res | 1974 | Crawl | 1551 | 16.41 | EC 03/1998 NGVD29 | 192000 | 234700 | 426700 |
| CB-014 | 311-01-00-114 | 2721 Hollis Oak Ln | Geddes Landing | 1 | 198+50 | Yes | 2-story res | 1968 | Crawl | 1613 | 15.01 | EC 05/1989 NGVD29 | 131500 | 450900 | 582400 |
| CB-015 | 311-01-00-115 | 2724 Hollis Oak Ln | Geddes Landing | 1 | 198+50 | Yes | 2-story res | 1986 | Crawl | 1845 | 13.9 | Level loop 2/25/26 NAVD88 | 125500 | 558600 | 684100 |
| CB-016 | 311-01-00-116 | 2728 Hollis Oak Ln | Geddes Landing | 1 | 198+50 | Yes | 2-story res | 1982 | Crawl | 1262 | 15.28 | EC 09/1986 NGVD29 | 196500 | 276400 | 472900 |
| CB-017 | 311-01-00-117 | 2735 Hollis Oak Ln | Geddes Landing | 1 | 198+50 | Yes | 1-story res | 1992 | Crawl | 1699 | 14.03 | Level loop 2/25/26 NAVD88 | 165000 | 285400 | 450400 |
| CB-018 | 311-01-00-118 | 2738 Hollis Oak Ln | Geddes Landing | 1 | 198+50 | Yes | Mobile home | 1977 | Piers | 1180 | 15.72 | EC 09/1984 NGVD29 | 174000 | 55000 | 229000 |
| CB-019 | 311-01-00-119 | 2745 Hollis Oak Ln | Geddes Landing | 1 | 198+50 | Yes | 2-story res | 1987 | Slab | 1339 | 15.91 | EC 06/1984 NGVD29 | 105000 | 289900 | 394900 |
| CB-020 | 311-01-00-120 | 2747 Hollis Oak Ln | Geddes Landing | 1 | 198+50 | Yes | 1-story res | 1995 | Slab | 1707 | 13.53 | Level loop 3/12/26 NAVD88 | 146500 | 263800 | 410300 |
| CB-021 | 311-01-00-121 | 2752 Hollis Oak Ln | Geddes Landing | 1 | 198+50 | Yes | 2-story res | 1966 | Crawl | 1758 | 12.95 | Level loop 2/24/26 NAVD88 | 194500 | 442900 | 637400 |
| CB-022 | 311-01-00-122 | 2754 Hollis Oak Ln | Geddes Landing | 1 | 198+50 | Yes | 1-story res | 1969 | Crawl | 1689 | 14.52 | EC 08/1990 NGVD29 | 198000 | 291100 | 489100 |
| CB-023 | 311-01-00-123 | 2757 Hollis Oak Ln | Geddes Landing | 1 | 198+50 | Yes | 1-story res | 1987 | Crawl | 1602 | 14.24 | EC 02/2022 NAVD88 | 186500 | 257700 | 444200 |
| CB-024 | 311-01-00-124 | 1805 Pettigrew Dr | Geddes Landing | 1 | 198+50 | Yes | Non-res | 1998 | Slab | 3900 | 14.58 | EC 08/1986 NGVD29 | 104500 | 480000 | 584500 |
| CB-025 | 311-01-00-125 | 1807 Pettigrew Dr | Geddes Landing | 1 | 181+00 | Yes | 1-story res | 1987 | Crawl | 1266 | 14.07 | EC 08/1984 NGVD29 | 194500 | 181900 | 376400 |
| CB-026 | 311-01-00-126 | 1814 Pettigrew Dr | Geddes Landing | 1 | 181+00 | Yes | 1-story res | 1967 | Slab | 1551 | 14.79 | EC 02/2004 NGVD29 | 126500 | 247300 | 373800 |
| CB-027 | 311-01-00-127 | 1819 Pettigrew Dr | Geddes Landing | 1 | 181+00 | Yes | 2-story res | 1989 | Slab | 1407 | 14.51 | EC 03/1989 NGVD29 | 182500 | 333600 | 516100 |
| CB-028 | 311-01-00-128 | 1822 Pettigrew Dr | Geddes Landing | 1 | 181+00 | Yes | 1-story res | 1978 | Slab | 1213 | 14.1 | Level loop 3/10/26 NAVD88 | 141000 | 189500 | 330500 |
| CB-029 | 311-01-00-129 | 1827 Pettigrew Dr | Geddes Landing | 1 | 181+00 | Yes | 1-story res | 1975 | Crawl | 1424 | 14.76 | EC 11/1991 NGVD29 | 174000 | 175700 | 349700 |
| CB-030 | 311-01-00-130 | 1834 Pettigrew Dr | Geddes Landing | 1 | 181+00 | Yes | 1-story res | 1992 | Slab | 2050 | 12.8 | Level loop 2/25/26 NAVD88 | 147500 | 349000 | 496500 |
| CB-031 | 311-01-00-131 | 1839 Pettigrew Dr | Geddes Landing | 1 | 181+00 | Yes | Mobile home | 1997 | Piers | 1180 | 13.34 | Level loop 3/11/26 NAVD88 | 93500 | 39000 | 132500 |
| CB-032 | 311-01-00-132 | 1841 Pettigrew Dr | Geddes Landing | 1 | 181+00 | Yes | 2-story res | 2004 | Crawl | 2002 | 14.64 | EC 08/1998 NGVD29 | 155000 | 469600 | 624600 |
| CB-033 | 311-01-00-133 | 1843 Pettigrew Dr | Geddes Landing | 1 | 181+00 | Yes | 1-story res | 1986 | Slab | 1607 | 14.65 | Level loop 2/24/26 NAVD88 | 149000 | 220300 | 369300 |
| CB-034 | 311-01-00-134 | 1847 Pettigrew Dr | Geddes Landing | 1 | 181+00 | Yes | 1-story res | 1995 | Crawl | 2104 | 14.63 | Level loop 2/25/26 NAVD88 | 178000 | 274600 | 452600 |
| CB-035 | 311-01-00-135 | 1854 Pettigrew Dr | Geddes Landing | 1 | 181+00 | Yes | 1-story res | 1987 | Crawl | 1306 | 15.49 | Level loop 3/12/26 NAVD88 | 102500 | 181000 | 283500 |
| CB-036 | 312-02-00-136 | 1107 Cantey St | Cantey | 2 | 147+00 | Yes | 1-story res | 1979 | Slab | 1533 | 14.41 | EC 12/1986 NGVD29 | 182500 | 244700 | 427200 |
| CB-037 | 312-02-00-137 | 1109 Cantey St | Cantey | 2 | 147+00 | Yes | 1-story res | 2005 | Slab | 1714 | 12.57 | Level loop 2/25/26 NAVD88 | 173500 | 223100 | 396600 |
| CB-038 | 312-02-00-138 | 1112 Cantey St | Cantey | 2 | 147+00 | Yes | 1-story res | 1982 | Slab | 1632 | 13.41 | EC 09/2021 NAVD88 | 149500 | 233500 | 383000 |
| CB-039 | 312-02-00-139 | 1115 Cantey St | Cantey | 2 | 147+00 | Yes | 1-story res | 1963 | Slab | 1317 | 12.95 | EC 09/1989 NGVD29 | 191000 | 185700 | 376700 |
| CB-040 | 312-02-00-140 | 1117 Cantey St | Cantey | 2 | 147+00 | Yes | 2-story res | 1967 | Slab | 1682 | 11.67 | EC 05/2022 NAVD88 | 181000 | 528700 | 709700 |
| CB-041 | 312-02-00-141 | 1119 Cantey St | Cantey | 2 | 147+00 | Yes | 2-story res | 1968 | Crawl | 1237 | 11.13 | Level loop 3/10/26 NAVD88 | 109500 | 388200 | 497700 |
| CB-042 | 312-02-00-142 | 1123 Cantey St | Cantey | 2 | 147+00 | Yes | 1-story res | 1981 | Crawl | 1649 | 11.3 | Level loop 3/12/26 NAVD88 | 174500 | 215200 | 389700 |
| CB-043 | 312-02-00-143 | 1128 Cantey St | Cantey | 2 | 147+00 | Yes | 1-story res | 2002 | Crawl | 1745 | 12.68 | EC 11/1992 NGVD29 | 169000 | 239500 | 408500 |
| CB-044 | 312-02-00-144 | 1130 Cantey St | Cantey | 2 | 147+00 | Yes | 2-story res | 1973 | Crawl | 2107 | 10.99 | Level loop 2/25/26 NAVD88 | 133500 | 640500 | 774000 |
| CB-045 | 312-02-00-145 | 1132 Cantey St | Cantey | 2 | 147+00 | Yes | 2-story res | 2002 | Crawl | 1453 | 12.29 | EC 10/2001 NGVD29 | 109500 | 386300 | 495800 |
| CB-046 | 312-02-00-146 | 1139 Cantey St | Cantey | 2 | 147+00 | Yes | 1-story res | 1999 | Crawl | 1498 | 11.94 | EC 06/1993 NGVD29 | 121000 | 235000 | 356000 |
| CB-047 | 312-02-00-147 | 1143 Cantey St | Cantey | 2 | 147+00 | Yes | Non-res | 2004 | Slab | 5200 | 10.3 | EC 08/2025 NAVD88 | 168500 | 780000 | 948500 |
| CB-048 | 312-02-00-148 | 1145 Cantey St | Cantey | 2 | 131+50 | Yes | Non-res | 1974 | Slab | 2600 | 9.6 | Level loop 3/10/26 NAVD88 | 198500 | 310000 | 508500 |
| CB-049 | 312-02-00-149 | 2207 Marl Pit Rd | Cantey | 2 | 162+50 | Yes | 1-story res | 1981 | Crawl | 1156 | 12.29 | EC 02/2023 NAVD88 | 174500 | 193600 | 368100 |
| CB-050 | 312-02-00-150 | 2210 Marl Pit Rd | Cantey | 2 | 162+50 | Yes | 2-story res | 1997 | Slab | 1195 | 13.32 | EC 08/1991 NGVD29 | 100500 | 333700 | 434200 |
| CB-051 | 312-02-00-151 | 2215 Marl Pit Rd | Cantey | 2 | 162+50 | Yes | 1-story res | 1977 | Slab | 1771 | 12.81 | EC 11/2022 NAVD88 | 185500 | 290800 | 476300 |
| CB-052 | 312-02-00-152 | 2222 Marl Pit Rd | Cantey | 2 | 162+50 | Yes | 2-story res | 1976 | Crawl | 1756 | 13.48 | EC 12/1999 NGVD29 | 152000 | 492400 | 644400 |
| CB-053 | 312-02-00-153 | 2225 Marl Pit Rd | Cantey | 2 | 162+50 | Yes | 1-story res | 2005 | Crawl | 1645 | 14.17 | EC 07/1994 NGVD29 | 132000 | 238700 | 370700 |
| CB-054 | 312-02-00-154 | 2228 Marl Pit Rd | Cantey | 2 | 162+50 | Yes | 1-story res | 1990 | Crawl | 1996 | 12.38 | EC 08/2022 NAVD88 | 149500 | 280900 | 430400 |
| CB-055 | 312-02-00-155 | 2231 Marl Pit Rd | Cantey | 2 | 162+50 | Yes | 2-story res | 1988 | Slab | 1444 | 11.78 | EC 07/1989 NGVD29 | 153500 | 377300 | 530800 |
| CB-056 | 312-02-00-156 | 2234 Marl Pit Rd | Cantey | 2 | 162+50 | Yes | 2-story res | 1965 | Crawl | 1697 | 12.34 | EC 07/2005 NGVD29 | 104500 | 388600 | 493100 |

… (167 more rows and more columns in the original file)

… (21 more sheets in the original file: Curves, Dmg\_NP, Dmg\_A, Dmg\_B, Dmg\_AB, Dmg\_AC, Dmg\_ABC, EAD, Buildings, Plans\_Base, Plans\_High, Plans\_7pct, Plans\_Cost25, Plans\_WhatIf, More\_tests, Cashflow, August, Aug\_Dmg, Unvalued, Assumptions, Checks)

## Board\_Memorandum\_Cuthbert\_Branch.docx

[Open the file](output/Board_Memorandum_Cuthbert_Branch.docx) · Word document, 43 KB

**CUTHBERT BRANCH WATERSHED DISTRICT**

Charleston, South Carolina

**MEMORANDUM**

**TO:** Board of Commissioners: Peter Hunt, Nancy Fuller, Earl Khoury

**THROUGH:** Judith Smith, Manager

**FROM:** Jason Marquez, Water Resource Specialist

**DATE:** December 23, 2026

**RE:** Which Cuthbert Branch plan to send to the Trust (vote on January 13, 2027)

#### Recommendation

Send the Trust one plan with four measures: the **outfall gates and lower channel (A)**, the **Geddes floodplain (B)**, the **Geddes Landing sewer (D)** and **house raising in Dill's Landing (E2)**. Of the 48 workable combinations, it gives the public the most benefit after costs while staying inside both limits the Board set in Resolution 2026-19.

It would cost \$10.35 million to build. **The District would pay \$2.83 million**, the Trust \$6.95 million and the house owners \$0.57 million. Counting construction, upkeep and later replacements as a yearly cost over 50 years, it costs about \$568,000 a year and returns about \$1,215,000 a year, or **\$2.14 for each dollar**. The gain after costs is about \$648,000 a year.

| **Table 1. Who pays**              | **To build**     | **Trust**       | **House owners** | **District**    | **Yearly upkeep** |
|------------------------------------|------------------|-----------------|------------------|-----------------|-------------------|
| A. Gates and lower channel         | \$3,460,005      | \$2,249,003     | –                | \$1,211,002     | \$42,128          |
| B. Geddes floodplain               | \$3,093,735      | \$2,010,927     | –                | \$1,082,807     | \$28,085          |
| D. Geddes Landing sewer            | \$1,526,943      | \$992,513       | –                | \$534,430       | \$11,882          |
| E2. Raise 9 houses, Dill's Landing | \$2,269,261      | \$1,701,946     | \$567,315        | –               | –                 |
| **Total**                          | **\$10,349,943** | **\$6,954,389** | **\$567,315**    | **\$2,828,239** | **\$82,095**      |
| Limit                              |                  | \$7,500,000     |                  | \$3,600,000     | \$105,000         |

Prices are December 2026. Three costs are outside the table but inside the yearly cost. The 41 Geddes Landing owners would each pay about \$8,500 to connect to the sewer. The gates need replacing after 25 years, at about \$502,000; setting aside about \$13,300 a year would cover it and keep yearly costs under \$105,000. The Geddes tract, which the District already owns, is worth \$640,000 and could no longer be sold.

The plan cuts average flood damage by 57 percent, from \$1.83 million to \$0.78 million a year. It does not end flooding. In a storm with a 1 percent chance in any year, 107 buildings would have water over the floor in 2030 without the plan and 68 with it. By 2080, with higher seas, the numbers are 158 and 128.

#### Why this plan is better than the others

**The outfall pumps (C)** would give the largest gain if money were no object, about \$700,000 a year. But that plan needs \$4.78 million from the District and \$224,000 a year in upkeep. Both are over the Board's limits. Raising the borrowing limit takes a referendum, and any plan with pumps breaks the upkeep limit.

**Every measure in the plan earns more than it adds in cost.** Starting from the floodplain alone, the gates add \$451,000 a year in benefit for \$196,000 in cost. The sewer then adds \$167,000 for \$91,000. Dill's Landing adds \$129,000 for \$95,000. Willow Bend would add only \$69,000 for \$116,000.

Table 2 compares the plans the Board is most likely to ask about. C is the pump station and E1 is house raising in Willow Bend.

| **Table 2. Yearly figures**  | **Benefit**     | **Cost**      | **Gain after cost** | **Benefit per \$1** | **District share** | **Yearly upkeep** | **In limits?** |
|------------------------------|-----------------|---------------|---------------------|---------------------|--------------------|-------------------|----------------|
| **Recommended: A, B, D, E2** | **\$1,215,000** | **\$568,000** | **\$648,000**       | **2.1**             | **\$2.83M**        | **\$82,000**      | **Yes**        |
| No house raising: A, B, D    | \$1,087,000     | \$473,000     | \$614,000           | 2.3                 | \$2.83M            | \$82,000          | Yes            |
| No sewer: A, B, E2           | \$1,049,000     | \$477,000     | \$572,000           | 2.2                 | \$2.29M            | \$70,000          | Yes            |
| Raise both: A, B, D, E1, E2  | \$1,284,000     | \$684,000     | \$600,000           | 1.9                 | \$4.36M            | \$82,000          | No             |
| Pumps, no houses: A, B, C, D | \$1,518,000     | \$818,000     | \$700,000           | 1.9                 | \$4.78M            | \$224,000         | No             |
| August Alt. 1: A             | \$623,000       | \$196,000     | \$426,000           | 3.2                 | \$1.21M            | \$42,000          | Yes            |
| August Alt. 2: B             | \$469,000       | \$186,000     | \$284,000           | 2.5                 | \$1.08M            | \$28,000          | Yes            |
| August Alt. 3: A, B, E1, E2  | \$1,117,000     | \$593,000     | \$524,000           | 1.9                 | \$2.83M            | \$70,000          | Yes            |
| August Alt. 4: all six       | \$1,611,000     | \$1,029,000   | \$582,000           | 1.6                 | \$8.56M            | \$224,000         | No             |

#### Answers to the three requests

**Mr. Khoury asked why the Board should look past Alternative 2 when it has the best ratio.** It no longer does. Its ratio falls from 5.5 to 2.5; the gates alone (Alternative 1) reach 3.2. More to the point, a ratio shows how hard each dollar works, not how much good gets done. The Trust's rules point to the largest gain after costs. The floodplain alone gains \$284,000 a year. The recommended plan keeps the floodplain and gains \$364,000 a year more. The price to the District is a share of \$2.83 million instead of \$1.08 million. This also answers Ms. Fuller: the gates alone return the most per dollar, but stopping there gives up \$222,000 a year.

**Ms. Hussain asked the Board to raise houses in both neighborhoods. Dill's Landing, yes. Willow Bend, not in this plan.** The floodplain and gates alone cut damage to the 16 Willow Bend houses by 61 percent. Raising the 11 that signed would then prevent too little further damage to cover its cost, and that holds even if all 16 signed. Raising both also takes the District share to \$4.36 million, over the limit. The best plan that raises both and stays within the limit has to drop the sewer, and it gains \$124,000 a year less.

Nobody waits for the channel to prove itself: the houses would be raised in 2028 and 2029 with the rest. All 14 Dill's Landing owners would get the same offer, as Resolution 2026-20 requires. We suggest helping Willow Bend owners seek federal flood mitigation grants; a nearby Cantey house was raised with one in 2024.

**Mr. Carpenter asked the Board to build the floodplain first. The floodplain is in the plan, but it would not reopen the lease by itself.** The State tests two numbers: the average, and a high-sample level that only one sample in ten may exceed. The August draft used only the first. The second comes from national and State shellfish rules. The floodplain brings the average from 23 to 13, under the limit of 14. But the high-sample level falls only from 105 to 59, and the limit is 43. With the sewer as well, the two numbers are 8 and 36, and both pass.

So the sewer is what opens the lease. Under the Trust's rules it cannot be added after the award. The State looks at three years of samples, so the first harvest would be in 2033. The benefit is also smaller than his \$611,800 in sales. After his costs, his family's time and the income lost at Toler Creek, the gain is \$195,600 a year, or about \$167,000 averaged over 50 years.

#### Why these numbers differ from the August draft

Please use this study in place of the August table. We were able to reproduce the draft's flood and cost figures, so we know exactly what changed.

| **Table 3. Yearly figures** | **August benefit** | **Now**     | **August cost** | **Now**     | **August ratio** | **Now** |
|-----------------------------|--------------------|-------------|-----------------|-------------|------------------|---------|
| Alt. 1: A                   | \$739,000          | \$623,000   | \$230,000       | \$196,000   | 3.2              | 3.2     |
| Alt. 2: B                   | \$1,060,000        | \$469,000   | \$193,000       | \$186,000   | 5.5              | 2.5     |
| Alt. 3: A, B, E1, E2        | \$1,787,000        | \$1,117,000 | \$693,000       | \$593,000   | 2.6              | 1.9     |
| Alt. 4: all six             | \$1,930,000        | \$1,611,000 | \$1,054,000     | \$1,029,000 | 1.8              | 1.6     |

Alternative 2 shows the largest change. Its yearly benefit moves from the August figure to ours this way:

| **Table 4. Alternative 2, yearly benefit**                              |                 |
|-------------------------------------------------------------------------|-----------------|
| **August draft**                                                        | **\$1,060,000** |
| Oyster sales taken out (the floodplain alone does not reopen the lease) | –\$612,000      |
| Property values and insurance taken out                                 | –\$91,000       |
| Flood relief that comes from the County crossing, not from us           | –\$79,000       |
| Floor heights and building list corrected                               | +\$95,000       |
| Rising seas to 2080, and effects below the District line, counted       | +\$96,000       |
| **This study**                                                          | **\$469,000**   |

The same changes apply to all four alternatives:

- **Removed: road closures, property values and insurance.** The County is replacing the Cuthbert Ferry Road crossing at its own cost, so that benefit, and the cost of the crossing in Measure A, are not ours. Higher property values and lower premiums are the same flood savings counted again.

- **Cut: oysters.** The draft counted all sales and credited the floodplain alone. We count the gain in income, and only when the sewer is built too.

- **Raised: flood damage avoided.** Many floor heights were recorded on an older survey scale, about a foot off from the water levels, so those houses looked safer than they are. The draft also ignored rising seas. Both corrections outweigh the benefit that moved to the County crossing. We took out three demolished houses, used the new floors of two raised ones, and counted only owners who signed up without conditions (11 of 16 in Willow Bend, 9 of 14 in Dill's Landing).

- **Costs: some up, some down.** We removed past study costs, the County crossing and the 2021 land price (now \$640,000, what the tract would sell for). We added price increases since 2024, interest during construction, gate and pump replacement, and the sewer connections owners pay for.

#### What could change the recommendation

- **Construction costs.** This is the main risk. If costs rise more than about 8 percent, the plan reaches the Trust's \$7.5 million limit and the District pays almost all of the rest. At about 13 percent the share passes \$3.6 million. Price growth at the pace since 2024 would add about 7 percent by the time the work is paid for. In the Trust's test of costs 25 percent higher, the District share is \$4.73 million, and the same plan **without** house raising becomes the best one the District can afford, at \$3.54 million. If the Board wants that cushion from the start, A, B and D is the runner-up: same District share today, \$34,000 a year less gain.

- **The oyster lease.** The sewer pays for itself only if the lease reopens and delivers at least 54 percent of the expected gain. If the State tells us it will not reopen, leave the sewer out: A, B and E2 is then the best plan, with a District share of \$2.29 million.

- **Interest rate and sea level.** At the Trust's 7 percent test rate the plan still returns \$1.14 per dollar, but the gates alone gain more. With faster sea level rise the plan remains best and its gain grows to \$840,000 a year.

- **Dill's Landing owners.** The 25 percent share averages about \$63,000 a house, from about \$48,000 to \$104,000. Owners should see their own figure before we apply. If fewer than six stay in, the contract price no longer holds.

- **Stono Reach.** The gates raise the 1 percent flood level just below the District line by about 0.2 foot and add about \$22,000 a year in damage to 23 buildings there. We counted this against the plan. Those owners should hear it from us before the vote, and counsel should advise on the District's duties to them.

**Main assumptions.** Works start on January 1, 2030, and yearly figures are averages over 50 years. Growth in damage from 2030 to 2080 is a straight line. All 41 Geddes Landing homes connect. The oyster figures are Mr. Carpenter's own and have not been audited. Cleanup, vehicles, safety and habitat gains are real but have no dollar value here. The workbook lists the rest.

#### What we ask of the Board on January 13

Approve the plan of A, B, D and E2 for the February 26 application, keep the Geddes tract, and direct staff to do the following before we apply:

- Get the State's written word on the two bacteria tests and the 2033 date.

- Confirm that the 41 Geddes Landing owners will connect and pay.

- Give each Dill's Landing owner a dollar figure and confirm who is still in.

- Ask the Trust whether grinder pumps at homes are eligible. If not, the District share becomes \$3.21 million, still within the limit.

- Ask the Trust whether house raising can be dropped later if costs rise. If we win the award, update the cost estimate before signing the grant agreement.
