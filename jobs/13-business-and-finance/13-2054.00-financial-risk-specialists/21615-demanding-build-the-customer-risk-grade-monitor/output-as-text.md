# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CRC\_Memo\_2026-06-04.docx

[Open the file](output/CRC_Memo_2026-06-04.docx) · Word document, 39 KB

**To** Credit Risk Committee

**From** Stephanie Perkins, Director, Credit Risk

**Date** June 4, 2026

**Subject** Can we still rely on the customer risk grades? First monitoring results (action 26-07)

**Yes for about 70% of graded customers. No for two groups:** Renewables & EV Charging customers, and customers we upgraded by override. Both have defaulted three to four times as often as their grades say. In Renewables the grade does not even sort good customers from bad. We know where the problem is but not yet why: no customer files have been read.

| **Year to March 31, 2026, unless noted**    | **Customers** | **Defaulted** | **Grades predicted** |
|---------------------------------------------|---------------|---------------|----------------------|
| Renewables & EV Charging                    | 309           | 19            | 5.9                  |
| Upgraded by override, three years\*         | 656           | 24            | 6.2                  |
| Everyone else                               | 1,405         | 20            | 30.9                 |
| Whole book on open terms                    | 1,973         | 46            | 39.3                 |
| Grades 7 and 8 on open terms, three years\* | 138           | 16            | 19.8                 |

\*Each customer counts once a year. Rows overlap.

Jeanette asked to hear if any grade had doubled. **Grades 1 and 2 have, with 11 defaults against 2.5 predicted.** Seven of the 11 are Renewables and two more are upgrades. No other grade is over its line.

##### What I ask the Committee to approve

1.  **Renewables.** Every new or higher limit comes to me, including the two national installers, until the class has its own score. I will bring a plan for that on August 20.

2.  **Overrides.** Branches stop approving U2 and U3 upgrades today. The 284 in force go back to the model grade at their next annual review. Upgrades for a guaranty (U1) need the signed guaranty on file before a regional credit manager approves them. Upgraded customers defaulted about as often as the model grade predicted (24 against 20), so the upgrades told us nothing.

3.  **Grades 7 and 8.** Keep the PDs and the cash-in-advance rule. Martha, the 3% and 13% in the tracker include customers on cash in advance, who owe us nothing and so cannot fall behind. Those on terms defaulted at 11.6% a year against 14.3% predicted, and at half the PD we should have seen about 10 defaults, not 16. Putting the 53 on cash in advance onto terms would add about \$2.8 million of receivables and \$0.25 million a year of expected loss. But 21 of today’s 7s and 8s are there only because an analyst marked them down, and such customers have done better than their grade. We will review those 21 first.

4.  **The monitoring process.** It reports by the 15th after each quarter. Red comes to this Committee and should be a false alarm about once in five years. Amber goes to Jeanette, and catches a doubling within a year 75% to 94% of the time in grades 3 to 8. In grades 1 and 2 that is only about half, because defaults are so few, so we will read the file on every default there.

##### What it means in dollars

The two groups hold \$52 million of our \$154 million in receivables. With Renewables at the default rate we have seen, and upgraded customers at their model grade, the allowance before specific reserves would be about **\$2.5 million instead of \$1.6 million: \$0.9 million more**, in a range of \$0.7 to \$1.2 million. Renewables is \$0.7 million of that. I recommend booking it for June 30; the decision is Jeanette’s. I would not net off the better result elsewhere, because it comes from only three years, and the PDs are averages over seven that included 2019.

##### Northgate

Grades 1 and 2, and Renewables, are also over the line in Endorsement 4. We must give written notice, and Layla and I plan to send it by June 5. From then until Northgate accepts our plan, our discretionary limits for both groups are halved on new shipments. If notice is late, Northgate can decline claims on those limits for goods shipped after the deadline.

##### How this lines up with Otis’s tracker

The tracker was green, with 30 bad accounts. Those are 15 customers, and nine of them are in our 46. Four were posting errors and two were new customers. It did not look for customers 90 days past due or on payment plans (22), lost those whose accounts had closed (14), and ran before one late posting. It also used grades lowered after trouble began, so failures showed up as 7s and 8s. It never looked at trade class or overrides, where the problems are.

## CRG\_Monitor\_2026-03-31.xlsx

[Open the file](output/CRG_Monitor_2026-03-31.xlsx) · Excel workbook, 14.0 MB

**Sheet: Start\_Here**

| Customer Risk Grade Monitor |   |
|---|---|
| Checks every quarter that Customer Risk Grades still mean what CRG-MD-2.1 says. Formulas only: no macros, no code. |   |
| Running it each quarter |   |
| 1 | Save last quarter's file under the new quarter's name. Work in the new copy. |
| 2 | Formulas tab &gt; Calculation Options &gt; Manual. The workbook is large and this saves waiting after each paste. |
| 3 | Settings: type the as-of date, the date the event extract was pulled, the run date, your name, and the number of rows in each of the five extracts. |
| 4 | Open each extract in Excel. Select the whole columns (grade log A to J, AR A to I, events A to I, Active A to K, Closed Archive A to H), copy, click cell A1 on the matching yellow In\_ tab, and paste. Whole columns overwrite old rows. Do not cut, and do not delete rows or columns. The gray columns … |
| 5 | Press F9 and wait for "Ready" at the bottom left. Then set calculation back to Automatic. |
| 6 | Checks: every line should say PASS. If any says FAIL, follow the note beside it. LOOK means read it and carry on. |
| 7 | Results: read the overall line, the tests and the insurer check. The process document, section 5, says what each color sets off. An insurer NOTICE goes to Treasury and Insurance the same day. |
| 8 | File\_Reviews: the shaded rows are the first seven files to read. Give each to an analyst who did not release that grade. |
| 9 | History: copy row 6, then Paste Special &gt; Values into the next empty row. |
| 10 | Pass the file to the second person, who repeats steps 3 to 7 in a clean copy of last quarter's file and agrees the counts. Then fill in "Re-performed by" in Settings. |
| 11 | Second pass, 45 days after quarter-end: in a copy, paste a fresh event extract into In\_Events, change the events-posted date and the event row count, and report any color that changed. |
| If a tab runs out of gray formulas |   |
|   | Check 7 will fail. Select the last row of gray formulas on that tab and drag it down. There is room now for 14,000 grade lines, 65,000 AR lines, 4,000 events and 3,600 customers. AR will fill first, after about five more quarters. |
| How it counts |   |
|   | One line per customer (parent ID), however many accounts it has. |
|   | The customers are those on open terms, and not already in default, on the opening date 12 months before the as-of date. They stay in the count if their accounts later close. Closed accounts come from the Archive tab. |
|   | The grade is the final grade, override included, by entered date. That is the grade that was setting limits and the allowance on the opening date. |
|   | A default is CP-07 section 5: \$2,500 or more undisputed at 90 days past due, insolvency, a payment plan because the customer cannot pay, or a credit write-off of \$2,500 or more. The \$2,500 is added across all the customer's accounts on the day. Reversed postings and disputed amounts are taken out. … |
|   | An insured default is insolvency or the 180-day flag only, as in Endorsement 4. |
| Tabs |   |
|   | Results: One page: tests, insurer check, overall status |
|   | Detail: Every grade, rest of the book, overrides, grades 7 and 8, dollars |
|   | Checks: Data checks, and what to do if one fails |
|   | File\_Reviews: Every customer behind the default count, ranked for review |
|   | History: One row a quarter, from March 2024 |
|   | Settings and five In\_ tabs: What is typed or pasted in |
|   | Calc\_ tabs: Working. One row per customer per opening date, so any count can be traced to names |
|   | Tracker\_Bridge: One-off: how the old CRG tracker and this Monitor line up at March 31, 2026 |
|   | Why\_These\_Lines: One-off: the simulation behind the amber and red lines |
|   | Needs Excel 2019 or Microsoft 365 (it uses MINIFS). Keep every quarter's file seven years (CP-07 section 9; Endorsement 4 asks for three). |

**Sheet: Results**

| Customer Risk Grade Monitor: results |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 12 months to March 31, 2026. Events posted through May 8, 2026. Run May 22, 2026. |   |   |   |   |   |   |   |   |   |   |
| Overall | 4 red, 0 amber, 11 green |   |   |   |   |   |   |   |   |   |
| Insurer notice (Endorsement 4) | NOTICE: 2 group(s) over the line. Written notice due by June 21, 2026 |   |   |   |   |   |   |   |   |   |
| Data checks | PASS, with 2 item(s) to look at |   |   |   |   |   |   |   |   |   |
| Who is in the test |   |   |   |   |   |   |   |   |   |   |
|   | Customers | Defaulted |   | Each customer counts once, however many accounts it has. The grade is the one in force at the opening |   |   |   |   |   |   |
| Graded customers on file at the opening date | 2058 | 60 |   | date, override included. Default is CP-07 section 5. See Detail for every figure by grade. |   |   |   |   |   |   |
| Less: already in default | -26 | -10 |   |   |   |   |   |   |   |   |
| Less: cash in advance, so nothing owed | -59 | -4 |   |   |   |   |   |   |   |   |
| In the test: on open terms and not in default | 1973 | 46 |   |   |   |   |   |   |   |   |
| Defaults the grades predicted (sum of PDs) |   | 39.337 |   |   |   |   |   |   |   |   |
| Of these, outside Renewables &amp; EV Charging and not upgraded | 1405 | 20 |   |   |   |   |   |   |   |   |
| Defaults the grades predicted for them |   | 30.901 |   |   |   |   |   |   |   |   |
| Tests |   |   |   |   |   |   |   |   |   |   |
| Red goes to the Committee. Amber goes to the CFO and Director, and the files are read. |   |   |   |   |   |   |   |   |   |   |
| Test | Customers | Defaults | Predicted | Actual rate | PD | Actual / predicted | Chance of this many if the grade is right | Amber at | Red at | Status |
| 1. Default rate by grade, last 12 months |   |   |   |   |   |   |   |   |   |   |
| Grades 1 and 2 | 644 | 11 | 2.5 | 0.0171 | 0.0039 | 4.4 | 0.0001 | 6 | 8 | RED |
| Grade 3 | 498 | 7 | 4.98 | 0.0141 | 0.01 | 1.4056 | 0.2341 | 9 | 13 | GREEN |
| Grade 4 | 403 | 9 | 7.657 | 0.0223 | 0.019 | 1.1754 | 0.3592 | 12 | 17 | GREEN |
| Grade 5 | 245 | 6 | 8.575 | 0.0245 | 0.035 | 0.6997 | 0.8606 | 13 | 18 | GREEN |
| Grade 6 | 137 | 9 | 8.905 | 0.0657 | 0.065 | 1.0107 | 0.5358 | 14 | 18 | GREEN |
| Grades 7 and 8 | 46 | 4 | 6.72 | 0.087 | 0.1461 | 0.5952 | 0.9194 | 11 | 14 | GREEN |
| 2 to 5. Other tests |   |   |   |   |   |   |   |   |   |   |
| 2. Whole book, last 12 months | 1973 | 46 | 39.337 | 0.0233 | 0.0199 | 1.1694 | 0.1601 | 53 | 57 | GREEN |
| 3. Rank order (AUC), last 12 months | 1973 | 46 |   | 0.6251 | 0.77 |   | 0.0002 | 0.6894 | 0.664 | RED |
| 4. Electrical Contractor - Commercial, 12 months | 551 | 13 | 10.801 | 0.0236 | 0.0196 | 1.2036 | 0.2885 | 19 | 21 | GREEN |
| 4. Electrical Contractor - Residential, 12 months | 344 | 4 | 7.259 | 0.0116 | 0.0211 | 0.551 | 0.9328 | 14 | 16 | GREEN |
| 4. Industrial MRO, 12 months | 382 | 4 | 7.546 | 0.0105 | 0.0198 | 0.5301 | 0.9443 | 14 | 16 | GREEN |
| 4. OEM / Panel Builder, 12 months | 216 | 3 | 4.6 | 0.0139 | 0.0213 | 0.6522 | 0.8403 | 10 | 12 | GREEN |
| 4. Institutional &amp; Government, 12 months | 171 | 3 | 3.231 | 0.0175 | 0.0189 | 0.9285 | 0.629 | 8 | 10 | GREEN |
| 4. Renewables &amp; EV Charging, 12 months | 309 | 19 | 5.9 | 0.0615 | 0.0191 | 3.2203 | 0 | 12 | 14 | RED |
| 5. Customers upgraded by override, 36 months | 656 | 24 | 6.223 | 0.0366 | 0.0095 | 3.8567 | 0 | 12 | 14 | RED |
| For test 3 the rate columns show the AUC now and at development. Red means below the line, not above it. |   |   |   |   |   |   |   |   |   |   |
| Insurer check: Endorsement 4, section 3.2 |   |   |   |   |   |   |   |   |   |   |
| Group | Opening buyers | Insured defaults | Declared rate | Actual rate | Actual / declared | Trips at | Defaults left before it trips | Result |   |   |
| Band A (grades 1 and 2) | 644 | 5 | 0.002 | 0.0078 | 3.882 | 2 | 0 | NOTICE |   |   |
| Band B (grades 3 and 4) | 901 | 9 | 0.0075 | 0.01 | 1.3319 | 11 | 1 | CLEAR |   |   |
| Band C (grades 5 and 6) | 382 | 10 | 0.024 | 0.0262 | 1.0908 | 14 | 3 | CLEAR |   |   |
| Electrical Contractor - Commercial | 543 | 6 | 0.0092 | 0.011 | 1.2048 | 8 | 1 | CLEAR |   |   |
| Electrical Contractor - Residential | 331 | 0 | 0.0087 | 0 | 0 | 5 | 4 | CLEAR |   |   |
| Industrial MRO | 374 | 3 | 0.0088 | 0.008 | 0.9121 | 5 | 1 | CLEAR |   |   |
| OEM / Panel Builder | 209 | 2 | 0.0089 | 0.0096 | 1.0758 | 3 | 0 | CLEAR |   |   |
| Institutional &amp; Government | 169 | 2 | 0.0092 | 0.0118 | 1.2874 | 3 | 0 | CLEAR |   |   |
| Renewables &amp; EV Charging | 301 | 11 | 0.0088 | 0.0365 | 4.1455 | 4 | 0 | NOTICE |   |   |
| Insolvency or 180 days past due only. Payment plans do not count. Grades 1 to 6, all customers whether or not flagged as insured. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Detail**

| Detail behind the results |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Same customers and same default rule as the Results tab. |   |   |   |   |   |   |   |   |
| A. Every grade, last 12 months |   |   |   |   |   |   |   |   |
|   | Customers | Defaults | Predicted | Actual rate | PD | Actual / predicted | Chance of this many or more | Chance of this few or fewer |
| Grade 1 | 240 | 4 | 0.48 | 0.0167 | 0.002 | 8.3333 | 0.0015 | 0.9999 |
| Grade 2 | 404 | 7 | 2.02 | 0.0173 | 0.005 | 3.4653 | 0.0047 | 0.9989 |
| Grade 3 | 498 | 7 | 4.98 | 0.0141 | 0.01 | 1.4056 | 0.2341 | 0.8698 |
| Grade 4 | 403 | 9 | 7.657 | 0.0223 | 0.019 | 1.1754 | 0.3592 | 0.7597 |
| Grade 5 | 245 | 6 | 8.575 | 0.0245 | 0.035 | 0.6997 | 0.8606 | 0.2435 |
| Grade 6 | 137 | 9 | 8.905 | 0.0657 | 0.065 | 1.0107 | 0.5358 | 0.6004 |
| Grade 7 | 34 | 2 | 4.08 | 0.0588 | 0.12 | 0.4902 | 0.927 | 0.2082 |
| Grade 8 | 12 | 2 | 2.64 | 0.1667 | 0.22 | 0.7576 | 0.7776 | 0.4886 |
| All grades | 1973 | 46 | 39.337 | 0.0233 | 0.0199 | 1.1694 | 0.1601 | 0.8743 |
| B. Every grade, last 36 months (three yearly windows added together) |   |   |   |   |   |   |   |   |
|   | Customers | Defaults | Predicted | Actual rate | PD | Actual / predicted | Chance of this many or more | Chance of this few or fewer |
| Grade 1 | 637 | 7 | 1.274 | 0.011 | 0.002 | 5.4945 | 0.0004 | 0.9999 |
| Grade 2 | 1061 | 11 | 5.305 | 0.0104 | 0.005 | 2.0735 | 0.0198 | 0.9917 |
| Grade 3 | 1463 | 23 | 14.63 | 0.0157 | 0.01 | 1.5721 | 0.0252 | 0.9854 |
| Grade 4 | 1136 | 22 | 21.584 | 0.0194 | 0.019 | 1.0193 | 0.4933 | 0.5919 |
| Grade 5 | 723 | 26 | 25.305 | 0.036 | 0.035 | 1.0275 | 0.4717 | 0.6069 |
| Grade 6 | 377 | 19 | 24.505 | 0.0504 | 0.065 | 0.7754 | 0.899 | 0.1468 |
| Grade 7 | 106 | 10 | 12.72 | 0.0943 | 0.12 | 0.7862 | 0.8318 | 0.2605 |
| Grade 8 | 32 | 6 | 7.04 | 0.1875 | 0.22 | 0.8523 | 0.7365 | 0.4243 |
| All grades | 5535 | 124 | 112.363 | 0.0224 | 0.0203 | 1.1036 | 0.1446 | 0.8754 |
| C. Rest of the book, last 12 months: without Renewables &amp; EV Charging and without upgraded customers |   |   |   |   |   |   |   |   |
|   | Customers | Defaults | Predicted | Actual rate | PD | Actual / predicted | Chance of this many or more | Chance of this few or fewer |
| Grade 1 | 132 | 1 | 0.264 | 0.0076 | 0.002 | 3.7879 | 0.2322 | 0.9709 |
| Grade 2 | 267 | 1 | 1.335 | 0.0037 | 0.005 | 0.7491 | 0.7377 | 0.6142 |
| Grade 3 | 348 | 1 | 3.48 | 0.0029 | 0.01 | 0.2874 | 0.9697 | 0.1367 |
| Grade 4 | 308 | 3 | 5.852 | 0.0097 | 0.019 | 0.5126 | 0.9329 | 0.1623 |
| Grade 5 | 199 | 3 | 6.965 | 0.0151 | 0.035 | 0.4307 | 0.9715 | 0.0799 |
| Grade 6 | 113 | 8 | 7.345 | 0.0708 | 0.065 | 1.0892 | 0.4542 | 0.6862 |
| Grade 7 | 27 | 1 | 3.24 | 0.037 | 0.12 | 0.3086 | 0.9683 | 0.1484 |
| Grade 8 | 11 | 2 | 2.42 | 0.1818 | 0.22 | 0.8264 | 0.7333 | 0.5512 |
| All grades | 1405 | 20 | 30.901 | 0.0142 | 0.022 | 0.6472 | 0.9858 | 0.0237 |
| D. Rest of the book, last 36 months |   |   |   |   |   |   |   |   |
|   | Customers | Defaults | Predicted | Actual rate | PD | Actual / predicted | Chance of this many or more | Chance of this few or fewer |
| Grade 1 | 398 | 1 | 0.796 | 0.0025 | 0.002 | 1.2563 | 0.5492 | 0.8103 |
| Grade 2 | 779 | 1 | 3.895 | 0.0013 | 0.005 | 0.2567 | 0.9799 | 0.099 |
| Grade 3 | 1138 | 5 | 11.38 | 0.0044 | 0.01 | 0.4394 | 0.9886 | 0.0293 |
| Grade 4 | 927 | 12 | 17.613 | 0.0129 | 0.019 | 0.6813 | 0.9367 | 0.1046 |
| Grade 5 | 613 | 16 | 21.455 | 0.0261 | 0.035 | 0.7457 | 0.9097 | 0.1361 |
| Grade 6 | 326 | 15 | 21.19 | 0.046 | 0.065 | 0.7079 | 0.9398 | 0.0961 |
| Grade 7 | 88 | 8 | 10.56 | 0.0909 | 0.12 | 0.7576 | 0.8429 | 0.2571 |
| Grade 8 | 30 | 6 | 6.6 | 0.2 | 0.22 | 0.9091 | 0.6739 | 0.4992 |
| All grades | 4299 | 64 | 93.489 | 0.0149 | 0.0217 | 0.6846 | 0.9995 | 0.0007 |
| E. Renewables &amp; EV Charging only, last 36 months |   |   |   |   |   |   |   |   |
|   | Customers | Defaults | Predicted | Actual rate | PD | Actual / predicted | Chance of this many or more | Chance of this few or fewer |
| Grade 1 | 68 | 3 | 0.136 | 0.0441 | 0.002 | 22.0588 | 0.0004 | 1 |
| Grade 2 | 115 | 6 | 0.575 | 0.0522 | 0.005 | 10.4348 | 0 | 1 |
| Grade 3 | 191 | 13 | 1.91 | 0.0681 | 0.01 | 6.8063 | 0 | 1 |
| Grade 4 | 147 | 6 | 2.793 | 0.0408 | 0.019 | 2.1482 | 0.0627 | 0.9771 |
| Grade 5 | 86 | 7 | 3.01 | 0.0814 | 0.035 | 2.3256 | 0.0313 | 0.9894 |
| Grade 6 | 38 | 2 | 2.47 | 0.0526 | 0.065 | 0.8097 | 0.7168 | 0.5475 |
| Grade 7 | 17 | 2 | 2.04 | 0.1176 | 0.12 | 0.9804 | 0.6223 | 0.6655 |
| Grade 8 | 2 | 0 | 0.44 | 0 | 0.22 | 0 | 1 | 0.6084 |
| All grades | 664 | 39 | 13.374 | 0.0587 | 0.0201 | 2.9161 | 0 | 1 |
| F. Overrides, last 36 months: final grade against model grade |   |   |   |   |   |   |   |   |
| Override | Customers | Defaults | Predicted by final grade | Predicted by model grade | Actual / final | Actual / model |   |   |
| U1 Guaranty or parent support | 128 | 8 | 1.283 | 4.212 | 6.2354 | 1.8993 |   |   |

… (53 more rows in the original file)

**Sheet: Checks**

| Data checks |   |   |   |   |   |
|---|---|---|---|---|---|
| Any FAIL: stop, fix, and do not circulate results. LOOK: read the note, then carry on. |   |   |   |   |   |
|   | Check | Found | Should be | Result | If it is not PASS |
| 1 | Rows in In\_Grades | 8761 | 8761 | PASS | Paste again. Copy whole columns so old rows are overwritten, and check the row count in Settings. |
| 2 | Rows in In\_AR | 43273 | 43273 | PASS | As above. |
| 3 | Rows in In\_Events | 1758 | 1758 | PASS | As above. |
| 4 | Rows in In\_Active | 4258 | 4258 | PASS | As above. |
| 5 | Rows in In\_Closed | 1136 | 1136 | PASS | As above. |
| 6 | Column headings match, all five tabs | 47 | 47 | PASS | A report layout has changed, or a paste did not start in cell A1. |
| 7 | Rows past the end of the gray formulas | 0 | 0 | PASS | Drag the last row of gray formulas down on the input tab, Calc\_Customers or Calc\_Tests until this is zero. |
| 8 | Dates that Excel has read as text | 0 | 0 | PASS | Open the CSV in Excel first, then copy from there. |
| 9 | Grade log out of order (entered date going backwards) | 0 | 0 | PASS | Sort the grade log by log\_id, oldest first, and paste again. |
| 10 | As-of date is a calendar quarter-end | 1 | 1 | PASS | Correct the as-of date in Settings. |
| 11 | AR lines at the as-of date and at the opening date | 1 | 1 | PASS | The AR extract does not cover this quarter. Ask for the full history. |
| 12 | Earlier opening dates covered by the AR extract | 2 | 2 | PASS | The 36-month figures use fewer years. Fine for back-runs. Not fine for a live quarter. |
| 13 | AR accounts not in the customer master | 0 | 0 | PASS | The Closed Archive tab is missing or old. |
| 14 | Event accounts not in the customer master | 0 | 0 | PASS | As above. |
| 15 | Customers whose trade class is not in Settings | 0 | 0 | PASS | Add the new class or code to Settings. |
| 16 | Customers with a balance line but no grade | 0 | 0 | PASS | A customer is trading without a released grade. List them and tell the Director. |
| 17 | Grades outside 1 to 9, or model grade blank | 0 | 0 | PASS | Correct in the credit system and pull the log again. |
| 18 | Event codes the Monitor does not know | 0 | 0 | PASS | A new code. Decide whether CP-07 section 5 makes it a default before using the results. |
| 19 | Days from as-of date to the event cut-off | 38 | 10 | PASS | Too early. Aging flags and filings are still waiting to be posted. |
| 20 | Events posted after the cut-off and left out | 0 | 0 | PASS | Expected in a back-run. In a live run, set the cut-off to the date the extract was pulled. |
| 21 | Customers in test + cash in advance + in default = on file | 2058 | 2058 | PASS | A formula has been overwritten. Go back to last quarter's file. |
| 22 | Receivables by customer = AR extract at the as-of date | 153551585 | 153551585 | PASS | As above. |
| 23 | Grade tests add up to the whole book (defaults) | 46 | 46 | PASS | As above. |
| 24 | Class tests add up to the whole book (defaults) | 46 | 46 | PASS | As above. |
| 25 | Customers in default at the as-of date and not yet at grade 9 | 4 | 0 | LOOK | They are being reserved as if healthy. Ask the analyst to release the grade 9. |
| 26 | Results have been re-performed by someone other than the runner | 0 | 1 | LOOK | Fill in Settings once the second person has agreed the counts. |

**Sheet: File\_Reviews**

| Customers who defaulted in the last 12 months |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Read the top seven by rank. The reviewer must not be the analyst who released the grade or approved the override (process, section 7). D90 = 90 days past due, PLN = payment plan, BKR = insolvency, WOF = credit write-off. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Customer | Name | Trade class | Grade at opening | Model grade | Override | First default | How | Insured default | Balance at opening | New this quarter | In a red test | Rank | Grade released by | Reviewer |
| 1 | P-23886 | Kirchner Solar LLC | Renewables &amp; EV Charging | 2 | 2 |   | 2026-01-15 | D90 |   | 148148 | Yes | Yes | 1 | JBARNES |   |
| 2 | P-45657 | Prairie State Electrical Services | Electrical Contractor - Residential | 3 | 3 |   | 2026-03-23 | D90 |   | 135331 | Yes |   | 11 | MALVAREZ |   |
| 3 | P-13525 | Grand River Electric LLC | Electrical Contractor - Commercial | 1 | 1 |   | 2026-01-26 | D90 |   | 33545.1 | Yes | Yes | 5 | TPRICE |   |
| 4 | P-16944 | Quigley Electric Inc. (closed) | Electrical Contractor - Commercial | 6 | 6 |   | 2025-06-20 | D90 WOF | Yes | 64312 |   |   | 37 | RROJAS |   |
| 5 | P-21346 | Grand River Power &amp; Light Contracting (closed) | Electrical Contractor - Commercial | 5 | 4 | D1 | 2025-07-21 | WOF |   | 763891 |   |   | 33 | RROJAS |   |
| 6 | P-12961 | Mazur Machine Co. | OEM / Panel Builder | 8 | 8 |   | 2025-07-14 | D90 WOF | Yes | 11718.1 |   |   | 45 | MALVAREZ |   |
| 7 | P-40573 | Okafor Energy Systems LLC | Renewables &amp; EV Charging | 5 | 5 |   | 2025-11-25 | D90 | Yes | 277925 |   | Yes | 22 | MALVAREZ |   |
| 8 | P-21480 | Quill Automation LLC (closed) | OEM / Panel Builder | 4 | 7 | U3 | 2025-04-17 | BKR WOF | Yes | 88368.8 |   | Yes | 27 | TPRICE |   |
| 9 | P-38478 | Elkhart of Elk Grove Power &amp; Light Contracting | Electrical Contractor - Commercial | 5 | 5 |   | 2026-03-16 | D90 |   | 16642.4 | Yes |   | 14 | RROJAS |   |
| 10 | P-28101 | Jablonski &amp; Cordova Conveyor Systems | OEM / Panel Builder | 6 | 6 |   | 2025-10-20 | D90 WOF | Yes | 34826 |   |   | 41 | RROJAS |   |
| 11 | P-18495 | Tri-County of Merrillville Electrical Services | Electrical Contractor - Residential | 7 | 7 |   | 2026-02-02 | D90 |   | 44037.6 | Yes |   | 13 | MALVAREZ |   |
| 12 | P-10475 | Vasquez Electrical Contractors Inc. (closed) | Electrical Contractor - Commercial | 3 | 4 | U3 | 2025-05-26 | D90 WOF | Yes | 127908 |   | Yes | 23 | TPRICE |   |
| 13 | P-36797 | Summit Stamping Inc. | Industrial MRO | 4 | 4 |   | 2025-07-18 | D90 |   | 0 |   |   | 46 | RROJAS |   |
| 14 | P-26049 | Lukens Township | Institutional &amp; Government | 6 | 6 |   | 2026-03-20 | BKR | Yes | 125202 | Yes |   | 12 | OTHOMPSON |   |
| 15 | P-30739 | Cedar Creek of Bridgeview Power &amp; Light Contracting | Electrical Contractor - Commercial | 2 | 2 |   | 2025-11-21 | D90 | Yes | 37375.4 |   | Yes | 18 | TPRICE |   |
| 16 | P-10112 | Heritage Power &amp; Light Contracting | Electrical Contractor - Commercial | 8 | 8 |   | 2025-09-04 | PLN |   | 47036.2 |   |   | 38 | OTHOMPSON |   |
| 17 | P-16037 | Kirchner &amp; Fogarty Electric Inc. | Electrical Contractor - Commercial | 4 | 4 |   | 2025-12-08 | D90 | Yes | 31083.7 |   |   | 42 | MALVAREZ |   |
| 18 | P-19035 | Beckwith &amp; Mulvaney Electric | Electrical Contractor - Residential | 4 | 6 | U3 | 2025-09-01 | D90 |   | 125045 |   | Yes | 25 | OTHOMPSON |   |
| 19 | P-28693 | Tully Electric LLC | Electrical Contractor - Commercial | 5 | 5 |   | 2025-11-17 | BKR | Yes | 42545.4 |   |   | 39 | RROJAS |   |
| 20 | P-39428 | Tierney Township (closed) | Institutional &amp; Government | 1 | 3 | U2 | 2025-05-09 | WOF |   | 37354.3 |   | Yes | 19 | RROJAS |   |
| 21 | P-42536 | Pullman Charge Networks Inc. | Renewables &amp; EV Charging | 4 | 3 | D2 | 2026-03-26 | D90 |   | 0 | Yes | Yes | 10 | JBARNES |   |
| 22 | P-48391 | Corrigan &amp; Orland Electrical Contractors Inc. (closed) | Electrical Contractor - Commercial | 6 | 6 |   | 2025-10-27 | BKR | Yes | 18444.7 |   |   | 44 | RROJAS |   |
| 23 | P-27791 | Tolliver &amp; Keough Charge Networks Inc. | Renewables &amp; EV Charging | 1 | 3 | U1 | 2025-11-27 | D90 | Yes | 75881.4 |   | Yes | 17 | TPRICE |   |
| 24 | P-16236 | Keystone Electrical Constructors | Electrical Contractor - Commercial | 6 | 6 |   | 2025-08-28 | D90 |   | 510786 |   |   | 34 | OTHOMPSON |   |
| 25 | P-39937 | Kowal &amp; Hostetler Residential Electric Inc. | Electrical Contractor - Residential | 4 | 7 | U1 | 2025-12-04 | PLN |   | 32914.1 |   | Yes | 30 | RROJAS |   |
| 26 | P-26786 | Okafor of Indianapolis West Electrical Constructors | Electrical Contractor - Commercial | 1 | 4 | U2 | 2026-02-10 | D90 |   | 104511 | Yes | Yes | 4 | KDUNNE |   |
| 27 | P-31356 | Cedar Creek Renewables Inc. (closed) | Renewables &amp; EV Charging | 4 | 4 |   | 2025-07-01 | BKR WOF | Yes | 22508.2 |   | Yes | 31 | MALVAREZ |   |
| 28 | P-16361 | Hostetler &amp; Kirchner Energy Systems LLC | Renewables &amp; EV Charging | 3 | 3 |   | 2026-01-09 | PLN |   | 48923.1 | Yes | Yes | 8 | MALVAREZ |   |
| 29 | P-47535 | Trask &amp; Orland Energy Systems LLC (closed) | Renewables &amp; EV Charging | 3 | 3 |   | 2025-07-14 | D90 WOF | Yes | 53071.8 |   | Yes | 28 | TPRICE |   |
| 30 | P-19557 | Iverson &amp; Okafor Charge Networks Inc. | Renewables &amp; EV Charging | 5 | 5 |   | 2026-02-23 | PLN |   | 113462 | Yes | Yes | 6 | KDUNNE |   |
| 31 | P-42921 | Pruitt of West Allis Plastics Inc. | Industrial MRO | 6 | 6 |   | 2025-12-09 | D90 BKR | Yes | 27550.4 |   |   | 43 | TPRICE |   |
| 32 | P-28949 | Brandt Charge Networks Inc. (closed) | Renewables &amp; EV Charging | 2 | 2 |   | 2025-09-08 | WOF |   | 102352 |   | Yes | 15 | JBARNES |   |
| 33 | P-12899 | Lomax &amp; Kirchner Energy Systems LLC (closed) | Renewables &amp; EV Charging | 4 | 5 | U3 | 2025-06-09 | D90 WOF | Yes | 45869.5 |   | Yes | 29 | RROJAS |   |
| 34 | P-23983 | Reinhardt Packaging Co. | Industrial MRO | 6 | 6 |   | 2025-11-24 | D90 | Yes | 42416 |   |   | 40 | JBARNES |   |
| 35 | P-25168 | Nunley &amp; Ferrante Packaging Co. | Industrial MRO | 4 | 4 |   | 2025-12-09 | D90 | Yes | 92122.1 |   |   | 36 | MALVAREZ |   |
| 36 | P-11506 | Yoder &amp; Kirchner Solar &amp; Storage | Renewables &amp; EV Charging | 5 | 5 |   | 2026-01-14 | BKR | Yes | 109509 | Yes | Yes | 7 | JBARNES |   |
| 37 | P-46956 | Gantz Energy Systems LLC | Renewables &amp; EV Charging | 7 | 7 |   | 2026-01-20 | BKR | Yes | 13661.1 | Yes | Yes | 9 | RROJAS |   |
| 38 | P-23549 | Orland of Cicero Ave Township (closed) | Institutional &amp; Government | 6 | 6 |   | 2025-06-18 | D90 WOF | Yes | 299307 |   |   | 35 | KDUNNE |   |
| 39 | P-28048 | Des Plaines Renewables Inc. (closed) | Renewables &amp; EV Charging | 2 | 2 |   | 2025-06-27 | D90 WOF | Yes | 77914.7 |   | Yes | 16 | KDUNNE |   |
| 40 | P-41805 | Blue Island EV Charging LLC | Renewables &amp; EV Charging | 2 | 2 |   | 2026-01-26 | BKR | Yes | 105199 | Yes | Yes | 3 | RROJAS |   |
| 41 | P-45374 | Dressel Energy Systems LLC (closed) | Renewables &amp; EV Charging | 3 | 3 |   | 2025-07-09 | D90 WOF | Yes | 127587 |   | Yes | 24 | RROJAS |   |
| 42 | P-44118 | Orland of Waukegan Electric LLC | Electrical Contractor - Commercial | 6 | 7 | U2 | 2025-12-08 | D90 |   | 92062.5 |   | Yes | 26 | JBARNES |   |
| 43 | P-46421 | Great Western Solar LLC | Renewables &amp; EV Charging | 3 | 3 |   | 2025-12-09 | BKR | Yes | 15851.4 |   | Yes | 32 | JBARNES |   |
| 44 | P-36239 | Abbott Charge Networks Inc. | Renewables &amp; EV Charging | 2 | 2 |   | 2025-08-04 | BKR WOF | Yes | 0 |   | Yes | 20 | MALVAREZ |   |
| 45 | P-41609 | Whitcomb of Kalamazoo Renewables Inc. | Renewables &amp; EV Charging | 2 | 2 |   | 2026-01-26 | D90 |   | 134335 | Yes | Yes | 2 | KDUNNE |   |
| 46 | P-11480 | Blue Island of Naperville Solar &amp; Storage (closed) | Renewables &amp; EV Charging | 3 | 3 |   | 2025-12-03 | WOF |   | 496567 |   | Yes | 21 | TPRICE |   |

… (93 more rows and more columns in the original file)

**Sheet: History**

| Quarter by quarter |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Row 6 is live. After each run copy row 6 and use Paste Special, Values into the next empty row. Never overwrite a past quarter. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| As of | Events through | Run date | In test | Defaults | Predicted | Grades 1 and 2: defaults | Grades 1 and 2: status | Grade 3: defaults | Grade 3: status | Grade 4: defaults | Grade 4: status | Grade 5: defaults | Grade 5: status | Grade 6: defaults | Grade 6: status |
| 2026-03-31 | 2026-05-08 | 2026-05-22 | 1973 | 46 | 39.337 | 11 | RED | 7 | GREEN | 9 | GREEN | 6 | GREEN | 9 | GREEN |
| Stored results (values). All nine were back-run on May 22, 2026 with events posted through May 8, 2026, so they show what is known now, not what was known then. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2024-03-31 | 2026-05-08 | 2026-05-22 | 1725 | 31 | 37.088 | 3 | GREEN | 7 | GREEN | 4 | GREEN | 10 | GREEN | 2 | GREEN |
| 2024-06-30 | 2026-05-08 | 2026-05-22 | 1745 | 41 | 36.402 | 8 | RED | 7 | GREEN | 4 | GREEN | 9 | GREEN | 7 | GREEN |
| 2024-09-30 | 2026-05-08 | 2026-05-22 | 1789 | 45 | 35.934 | 8 | RED | 5 | GREEN | 7 | GREEN | 10 | GREEN | 6 | GREEN |
| 2024-12-31 | 2026-05-08 | 2026-05-22 | 1812 | 40 | 36.477 | 4 | GREEN | 6 | GREEN | 7 | GREEN | 11 | GREEN | 5 | GREEN |
| 2025-03-31 | 2026-05-08 | 2026-05-22 | 1837 | 47 | 35.938 | 4 | GREEN | 9 | AMBER | 9 | GREEN | 10 | GREEN | 8 | GREEN |
| 2025-06-30 | 2026-05-08 | 2026-05-22 | 1872 | 44 | 37.503 | 5 | AMBER | 9 | AMBER | 9 | GREEN | 6 | GREEN | 8 | GREEN |
| 2025-09-30 | 2026-05-08 | 2026-05-22 | 1897 | 36 | 37.674 | 6 | AMBER | 7 | GREEN | 7 | GREEN | 5 | GREEN | 9 | GREEN |
| 2025-12-31 | 2026-05-08 | 2026-05-22 | 1946 | 49 | 38.924 | 9 | RED | 6 | GREEN | 11 | GREEN | 5 | GREEN | 15 | AMBER |
| 2026-03-31 | 2026-05-08 | 2026-05-22 | 1973 | 46 | 39.337 | 11 | RED | 7 | GREEN | 9 | GREEN | 6 | GREEN | 9 | GREEN |

… (more columns in the original file)

(1 chart on this sheet)

**Sheet: Settings**

| Settings |   |   |   |   |
|---|---|---|---|---|
| Yellow cells are typed in. Everything else in the workbook is a formula. |   |   |   |   |
| Change these every quarter | Value |   |   |   |
| As-of date (calendar quarter-end) | 2026-03-31 |   |   |   |
| Events posted through (date the event extract was pulled) | 2026-05-08 | At least 10 days after the as-of date |   |   |
| Run date (the day results were first seen) | 2026-05-22 | Starts the 30-day insurer notice clock |   |   |
| Run by |   |   |   |   |
| Re-performed by (not the person above) |   |   |   |   |
| Rows in each extract file, not counting headings | Rows |   |   |   |
| crg\_grade\_log.csv | 8761 |   |   |   |
| ar\_quarter\_end.csv | 43273 |   |   |   |
| credit\_event\_log.csv | 1758 |   |   |   |
| customer\_master.xlsx, Active tab | 4258 |   |   |   |
| customer\_master.xlsx, Closed Archive tab | 1136 |   |   |   |
| Dates worked out from the as-of date | Opening date | Window ends |   |   |
| Today (the as-of date) | 2026-03-31 |   |   |   |
| Latest 12 months | 2025-03-31 | 2026-03-31 |   |   |
| 12 months before that | 2024-03-31 | 2025-03-31 |   |   |
| 12 months before that | 2023-03-31 | 2024-03-31 |   |   |
| Change the items below only when the Committee approves it |   |   |   |   |
| Lines | Value | Where it comes from |   |   |
| Amber line, default rate by grade (chance level) | 0.1 | Set so a doubling is usually caught within a year. See Why\_These\_Lines |   |   |
| Amber line, all other tests | 0.025 | Keeps desk work inside the 35 hours |   |   |
| Red line, every test | 0.005 | Set so false reds come about once in five years or less |   |   |
| AUC the model had at development | 0.77 | CRG-MD-2.1 section 6 |   |   |
| Smallest past-due or write-off total that is a default | 2500 | CP-07 section 5.1(a) and (d) |   |   |
| Loss severity used in the allowance | 0.55 | CP-07 section 8 |   |   |
| Insurer variance line (times declared rate) | 1.5 | Endorsement 4, section 3.2 |   |   |
| Insurer minimum opening buyers | 100 | Endorsement 4, section 3.2 |   |   |
| Trade class shown separately in Detail | Renewables &amp; EV Charging | Change if another class turns red |   |   |
| Grade | PD (12 months) | Insurer band | Declared rate | Max discretionary limit |
| 1 | 0.002 | A | 0.002 | 500000 |
| 2 | 0.005 | A | 0.002 | 500000 |
| 3 | 0.01 | B | 0.0075 | 250000 |
| 4 | 0.019 | B | 0.0075 | 250000 |
| 5 | 0.035 | C | 0.024 | 100000 |
| 6 | 0.065 | C | 0.024 | 100000 |
| 7 | 0.12 | None | 0 | 0 |
| 8 | 0.22 | None | 0 | 0 |
| Trade class (as on the Active tab) | Archive code |   |   |   |
| Electrical Contractor - Commercial | EC |   |   |   |
| Electrical Contractor - Residential | ER |   |   |   |
| Industrial MRO | IM |   |   |   |
| OEM / Panel Builder | OP |   |   |   |
| Institutional &amp; Government | IG |   |   |   |
| Renewables &amp; EV Charging | RE |   |   |   |

**Sheet: In\_Grades**

| log\_id | parent\_id | effective\_dt | entered\_dt | crg\_score | model\_grade | final\_grade | override\_cd | reason | analyst | Grade replaced on | In force today | In force at opening 1 | In force at opening 2 | In force at opening 3 | Customer number (running) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 30118 | P-19476 | 2020-12-31 | 2022-01-03 | 64 | 4 | 4 |   | NEW | RROJAS | 2023-06-29 |   |   |   | P-19476 | 1 |
| 30119 | P-19773 | 2021-09-30 | 2022-01-04 | 73 | 3 | 3 |   | NEW | RROJAS | 2023-03-31 |   |   |   |   | 2 |
| 30120 | P-28623 | 2020-12-31 | 2022-01-04 | 82 | 2 | 2 |   | NEW | RROJAS | 2023-05-08 |   |   |   | P-28623 | 3 |
| 30121 | P-17784 | 2020-12-31 | 2022-01-05 | 72 | 3 | 3 |   | NEW | OTHOMPSON | 2023-06-05 |   |   |   | P-17784 | 4 |
| 30122 | P-36935 | 2020-12-31 | 2022-01-05 | 71 | 3 | 3 |   | NEW | MALVAREZ | 2023-05-22 |   |   |   | P-36935 | 5 |
| 30123 | P-13437 | 2020-12-31 | 2022-01-06 | 62 | 4 | 4 |   | NEW | JBARNES | 2023-07-04 |   |   |   | P-13437 | 6 |
| 30124 | P-27321 | 2021-09-30 | 2022-01-07 | 90 | 1 | 1 |   | NEW | RROJAS | 2023-02-07 |   |   |   |   | 7 |
| 30125 | P-10824 | 2020-12-31 | 2022-01-10 | 62 | 4 | 4 |   | CONV | JBARNES | 2023-06-09 |   |   |   | P-10824 | 8 |
| 30126 | P-12051 | 2020-12-31 | 2022-01-10 | 71 | 3 | 3 |   | CONV | JBARNES | 2023-04-03 |   |   |   | P-12051 | 9 |
| 30127 | P-13412 | 2020-12-31 | 2022-01-10 | 49 | 5 | 5 |   | CONV | MALVAREZ | 2023-07-31 |   |   |   | P-13412 | 10 |
| 30128 | P-13522 | 2020-12-31 | 2022-01-10 | 51 | 5 | 5 |   | CONV | MALVAREZ | 2022-06-13 |   |   |   |   | 11 |
| 30129 | P-15008 | 2020-12-31 | 2022-01-10 | 93 | 1 | 1 |   | CONV | TPRICE | 9999-12-31 | P-15008 | P-15008 | P-15008 | P-15008 | 12 |
| 30130 | P-15322 | 2020-12-31 | 2022-01-10 | 85 | 2 | 2 |   | CONV | MALVAREZ | 2023-05-08 |   |   |   | P-15322 | 13 |
| 30131 | P-17832 | 2020-12-31 | 2022-01-10 | 68 | 3 | 3 |   | CONV | MALVAREZ | 2023-05-08 |   |   |   | P-17832 | 14 |
| 30132 | P-18648 | 2020-12-31 | 2022-01-10 | 84 | 2 | 2 |   | CONV | JBARNES | 2023-06-12 |   |   |   | P-18648 | 15 |
| 30133 | P-18865 | 2020-12-31 | 2022-01-10 | 84 | 2 | 2 |   | CONV | RROJAS | 2023-05-24 |   |   |   | P-18865 | 16 |
| 30134 | P-18962 | 2020-12-31 | 2022-01-10 | 83 | 2 | 2 |   | CONV | JBARNES | 2023-05-05 |   |   |   | P-18962 | 17 |
| 30135 | P-22524 | 2020-12-31 | 2022-01-10 | 78 | 2 | 2 |   | CONV | RROJAS | 2023-07-07 |   |   |   | P-22524 | 18 |
| 30136 | P-22783 | 2020-12-31 | 2022-01-10 | 80 | 2 | 2 |   | CONV | RROJAS | 9999-12-31 | P-22783 | P-22783 | P-22783 | P-22783 | 19 |
| 30137 | P-23886 | 2020-12-31 | 2022-01-10 | 81 | 2 | 2 |   | NEW | MALVAREZ | 2023-04-19 |   |   |   | P-23886 | 20 |
| 30138 | P-25063 | 2021-06-30 | 2022-01-10 | 68 | 3 | 3 |   | CONV | RROJAS | 2024-01-02 |   |   |   | P-25063 | 21 |
| 30139 | P-25272 | 2020-12-31 | 2022-01-10 | 62 | 4 | 4 |   | CONV | RROJAS | 2023-05-10 |   |   |   | P-25272 | 22 |
| 30140 | P-26632 | 2020-12-31 | 2022-01-10 | 83 | 2 | 2 |   | CONV | KDUNNE | 2023-10-30 |   |   |   | P-26632 | 23 |
| 30141 | P-26937 | 2020-12-31 | 2022-01-10 | 78 | 2 | 2 |   | CONV | MALVAREZ | 2023-04-18 |   |   |   | P-26937 | 24 |
| 30142 | P-27050 | 2021-09-30 | 2022-01-10 | 65 | 4 | 5 | D2 | CONV | MALVAREZ | 2023-03-13 |   |   |   |   | 25 |
| 30143 | P-27370 | 2020-12-31 | 2022-01-10 | 71 | 3 | 3 |   | CONV | KDUNNE | 2023-06-26 |   |   |   | P-27370 | 26 |
| 30144 | P-31121 | 2021-03-31 | 2022-01-10 | 52 | 5 | 5 |   | CONV | MALVAREZ | 2023-08-02 |   |   |   | P-31121 | 27 |
| 30145 | P-31749 | 2020-12-31 | 2022-01-10 | 53 | 5 | 5 |   | CONV | RROJAS | 2023-06-26 |   |   |   | P-31749 | 28 |
| 30146 | P-32724 | 2021-06-30 | 2022-01-10 | 75 | 3 | 3 |   | CONV | TPRICE | 2023-11-07 |   |   |   | P-32724 | 29 |
| 30147 | P-34257 | 2021-06-30 | 2022-01-10 | 68 | 3 | 3 |   | CONV | RROJAS | 2023-10-05 |   |   |   | P-34257 | 30 |
| 30148 | P-34441 | 2021-06-30 | 2022-01-10 | 79 | 2 | 2 |   | CONV | RROJAS | 2023-11-15 |   |   |   | P-34441 | 31 |
| 30149 | P-38795 | 2020-12-31 | 2022-01-10 | 69 | 3 | 3 |   | CONV | KDUNNE | 2023-08-21 |   |   |   | P-38795 | 32 |
| 30150 | P-39698 | 2020-12-31 | 2022-01-10 | 73 | 3 | 3 |   | CONV | KDUNNE | 2023-05-29 |   |   |   | P-39698 | 33 |
| 30151 | P-40418 | 2020-12-31 | 2022-01-10 | 62 | 4 | 4 |   | CONV | KDUNNE | 2023-01-02 |   |   |   |   | 34 |
| 30152 | P-40854 | 2021-03-31 | 2022-01-10 | 44 | 6 | 6 |   | CONV | MALVAREZ | 2024-01-30 |   |   |   | P-40854 | 35 |
| 30153 | P-41190 | 2020-12-31 | 2022-01-10 | 82 | 2 | 2 |   | CONV | OTHOMPSON | 2023-03-21 |   |   |   |   | 36 |
| 30154 | P-41743 | 2020-12-31 | 2022-01-10 | 58 | 4 | 4 |   | CONV | KDUNNE | 2023-04-26 |   |   |   | P-41743 | 37 |
| 30155 | P-42986 | 2021-06-30 | 2022-01-10 | 82 | 2 | 2 |   | CONV | RROJAS | 2023-11-13 |   |   |   | P-42986 | 38 |
| 30156 | P-44402 | 2020-12-31 | 2022-01-10 | 71 | 3 | 5 | D1 | CONV | JBARNES | 2023-06-28 |   |   |   | P-44402 | 39 |
| 30157 | P-46554 | 2020-12-31 | 2022-01-10 | 82 | 2 | 2 |   | CONV | RROJAS | 2023-04-21 |   |   |   | P-46554 | 40 |
| 30158 | P-47892 | 2020-12-31 | 2022-01-10 | 69 | 3 | 3 |   | CONV | KDUNNE | 2023-04-07 |   |   |   | P-47892 | 41 |
| 30159 | P-10115 | 2020-12-31 | 2022-01-11 | 75 | 3 | 3 |   | CONV | MALVAREZ | 2023-09-20 |   |   |   | P-10115 | 42 |
| 30160 | P-10662 | 2020-12-31 | 2022-01-11 | 91 | 1 | 1 |   | CONV | KDUNNE | 2023-04-19 |   |   |   | P-10662 | 43 |
| 30161 | P-10771 | 2020-12-31 | 2022-01-11 | 65 | 4 | 4 |   | CONV | OTHOMPSON | 2023-06-19 |   |   |   | P-10771 | 44 |
| 30162 | P-11494 | 2020-12-31 | 2022-01-11 | 54 | 5 | 5 |   | CONV | OTHOMPSON | 9999-12-31 | P-11494 | P-11494 | P-11494 | P-11494 | 45 |
| 30163 | P-13262 | 2021-03-31 | 2022-01-11 | 65 | 4 | 4 |   | CONV | RROJAS | 2023-09-25 |   |   |   | P-13262 | 46 |
| 30164 | P-13570 | 2020-12-31 | 2022-01-11 | 83 | 2 | 3 | D2 | CONV | TPRICE | 2023-05-11 |   |   |   | P-13570 | 47 |
| 30165 | P-14709 | 2020-12-31 | 2022-01-11 | 52 | 5 | 5 |   | CONV | JBARNES | 2023-03-29 |   |   |   |   | 48 |
| 30166 | P-14781 | 2021-06-30 | 2022-01-11 | 82 | 2 | 2 |   | CONV | TPRICE | 2023-10-09 |   |   |   | P-14781 | 49 |
| 30167 | P-15864 | 2020-12-31 | 2022-01-11 | 28 | 7 | 7 |   | CONV | JBARNES | 2023-05-30 |   |   |   | P-15864 | 50 |
| 30168 | P-16531 | 2021-09-30 | 2022-01-11 | 50 | 5 | 5 |   | NEW | OTHOMPSON | 2023-01-23 |   |   |   |   | 51 |
| 30169 | P-18884 | 2020-12-31 | 2022-01-11 | 67 | 3 | 4 | D2 | CONV | OTHOMPSON | 2023-04-10 |   |   |   | P-18884 | 52 |
| 30170 | P-19797 | 2021-06-30 | 2022-01-11 | 53 | 5 | 5 |   | CONV | MALVAREZ | 2023-12-08 |   |   |   | P-19797 | 53 |
| 30171 | P-21861 | 2021-03-31 | 2022-01-11 | 52 | 5 | 5 |   | CONV | KDUNNE | 2023-07-18 |   |   |   | P-21861 | 54 |
| 30172 | P-23000 | 2021-09-30 | 2022-01-11 | 43 | 6 | 6 |   | CONV | OTHOMPSON | 2022-10-26 |   |   |   |   | 55 |
| 30173 | P-24950 | 2020-12-31 | 2022-01-11 | 84 | 2 | 3 | D2 | CONV | TPRICE | 2023-03-28 |   |   |   |   | 56 |
| 30174 | P-26178 | 2020-12-31 | 2022-01-11 | 64 | 4 | 4 |   | CONV | JBARNES | 2023-04-19 |   |   |   | P-26178 | 57 |
| 30175 | P-26287 | 2020-12-31 | 2022-01-11 | 73 | 3 | 3 |   | CONV | JBARNES | 2023-04-12 |   |   |   | P-26287 | 58 |
| 30176 | P-27660 | 2020-12-31 | 2022-01-11 | 68 | 3 | 1 | U2 | CONV | JBARNES | 2023-06-09 |   |   |   | P-27660 | 59 |

… (13,941 more rows in the original file)

**Sheet: In\_AR**

| qtr\_end | account\_no | terms\_cd | total\_ar | current | d1\_30 | d31\_60 | d61\_90 | d91\_up | Which opening (0 = today) | Customer | Customer \| opening | Same, open terms only |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2023-03-31 | 200119 | N30 | 19649.7 | 15869.8 | 3395.3 | 384.61 | 0 | 0 | 3 | P-23157 | P-23157\|3 | P-23157\|3 |
| 2023-03-31 | 200293 | CIA | 0 | 0 | 0 | 0 | 0 | 0 | 3 | P-48391 | P-48391\|3 |   |
| 2023-03-31 | 200343 | N30 | 21798.3 | 18744.1 | 2298.08 | 756.11 | 0 | 0 | 3 | P-34773 | P-34773\|3 | P-34773\|3 |
| 2023-03-31 | 200460 | N30 | 40201.6 | 37926 | 1926.16 | 349.43 | 0 | 0 | 3 | P-27130 | P-27130\|3 | P-27130\|3 |
| 2023-03-31 | 200773 | N30 | 10478.2 | 9962.2 | 515.98 | 0 | 0 | 0 | 3 | P-44036 | P-44036\|3 | P-44036\|3 |
| 2023-03-31 | 201001 | N60 | 2504.14 | 2183.91 | 320.23 | 0 | 0 | 0 | 3 | P-40530 | P-40530\|3 | P-40530\|3 |
| 2023-03-31 | 201033 | N30 | 28881.9 | 26403.8 | 2478.11 | 0 | 0 | 0 | 3 | P-24489 | P-24489\|3 | P-24489\|3 |
| 2023-03-31 | 201252 | 2/10N30 | 122559 | 105975 | 16198.1 | 0 | 385.19 | 0 | 3 | P-17593 | P-17593\|3 | P-17593\|3 |
| 2023-03-31 | 201360 | CIA | 0 | 0 | 0 | 0 | 0 | 0 | 3 | P-29269 | P-29269\|3 |   |
| 2023-03-31 | 201560 | N45 | 34371.1 | 27771.2 | 6434.62 | 165.18 | 0 | 0 | 3 | P-13807 | P-13807\|3 | P-13807\|3 |
| 2023-03-31 | 201797 | N45 | 47361.3 | 39412 | 7949.29 | 0 | 0 | 0 | 3 | P-36079 | P-36079\|3 | P-36079\|3 |
| 2023-03-31 | 201890 | N45 | 85920.3 | 78539.8 | 7028.14 | 0 | 352.4 | 0 | 3 | P-10563 | P-10563\|3 | P-10563\|3 |
| 2023-03-31 | 202013 | N60 | 42733.9 | 34080.9 | 4496.48 | 4117.74 | 38.81 | 0 | 3 | P-28947 | P-28947\|3 | P-28947\|3 |
| 2023-03-31 | 202044 | N45 | 75601.5 | 71270.1 | 4331.42 | 0 | 0 | 0 | 3 | P-42305 | P-42305\|3 | P-42305\|3 |
| 2023-03-31 | 202447 | N30 | 5459.45 | 4036.22 | 706.78 | 0 | 0 | 716.45 | 3 | P-23009 | P-23009\|3 | P-23009\|3 |
| 2023-03-31 | 202535 | N30 | 13067 | 10874.4 | 2143.32 | 49.27 | 0 | 0 | 3 | P-22675 | P-22675\|3 | P-22675\|3 |
| 2023-03-31 | 202593 | N30 | 215732 | 200818 | 9880.7 | 1891.7 | 3141.41 | 0 | 3 | P-14282 | P-14282\|3 | P-14282\|3 |
| 2023-03-31 | 202639 | N30 | 142524 | 100106 | 40459.9 | 0 | 1958.21 | 0 | 3 | P-30049 | P-30049\|3 | P-30049\|3 |
| 2023-03-31 | 202897 | 2/10N30 | 29231.9 | 27300.9 | 1931.02 | 0 | 0 | 0 | 3 | P-35087 | P-35087\|3 | P-35087\|3 |
| 2023-03-31 | 203332 | N30 | 21393.4 | 14885.4 | 4245.52 | 2262.54 | 0 | 0 | 3 | P-37594 | P-37594\|3 | P-37594\|3 |
| 2023-03-31 | 203493 | N30 | 154389 | 132174 | 21012.7 | 0 | 1202.38 | 0 | 3 | P-25490 | P-25490\|3 | P-25490\|3 |
| 2023-03-31 | 203572 | N45 | 29561.3 | 23833.5 | 5727.81 | 0 | 0 | 0 | 3 | P-44422 | P-44422\|3 | P-44422\|3 |
| 2023-03-31 | 203606 | N30 | 48434.5 | 43900.2 | 4517.49 | 0 | 16.83 | 0 | 3 | P-29812 | P-29812\|3 | P-29812\|3 |
| 2023-03-31 | 203775 | N60 | 36780.8 | 28110.3 | 8670.5 | 0 | 0 | 0 | 3 | P-21346 | P-21346\|3 | P-21346\|3 |
| 2023-03-31 | 203818 | N30 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | P-28607 | P-28607\|3 | P-28607\|3 |
| 2023-03-31 | 204222 | 2/10N30 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | P-19928 | P-19928\|3 | P-19928\|3 |
| 2023-03-31 | 204238 | N30 | 50212.4 | 33401.6 | 16810.8 | 0 | 0 | 0 | 3 | P-47144 | P-47144\|3 | P-47144\|3 |
| 2023-03-31 | 204383 | N60 | 9592.59 | 7152.96 | 2189.94 | 249.69 | 0 | 0 | 3 | P-32214 | P-32214\|3 | P-32214\|3 |
| 2023-03-31 | 204469 | 2/10N30 | 58728.2 | 54388.9 | 4339.23 | 0 | 0 | 0 | 3 | P-35416 | P-35416\|3 | P-35416\|3 |
| 2023-03-31 | 204541 | N60 | 4527.43 | 4273.3 | 254.13 | 0 | 0 | 0 | 3 | P-38900 | P-38900\|3 | P-38900\|3 |
| 2023-03-31 | 204761 | N60 | 20776.4 | 20183.5 | 592.91 | 0 | 0 | 0 | 3 | P-28543 | P-28543\|3 | P-28543\|3 |
| 2023-03-31 | 205094 | N30 | 19691.4 | 15869.1 | 3584.43 | 0 | 237.84 | 0 | 3 | P-37751 | P-37751\|3 | P-37751\|3 |
| 2023-03-31 | 205561 | 2/10N30 | 19766.1 | 17516.8 | 1841.26 | 408.01 | 0 | 0 | 3 | P-19316 | P-19316\|3 | P-19316\|3 |
| 2023-03-31 | 205899 | N45 | 54417.7 | 47250.7 | 7166.99 | 0 | 0 | 0 | 3 | P-11604 | P-11604\|3 | P-11604\|3 |
| 2023-03-31 | 206474 | N30 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | P-17691 | P-17691\|3 | P-17691\|3 |
| 2023-03-31 | 206616 | N30 | 18041.7 | 15110.3 | 2931.39 | 0 | 0 | 0 | 3 | P-15706 | P-15706\|3 | P-15706\|3 |
| 2023-03-31 | 206709 | 2/10N30 | 8811.5 | 7077.7 | 1259.69 | 474.11 | 0 | 0 | 3 | P-19741 | P-19741\|3 | P-19741\|3 |
| 2023-03-31 | 206763 | N30 | 15506.9 | 14583.6 | 923.34 | 0 | 0 | 0 | 3 | P-22740 | P-22740\|3 | P-22740\|3 |
| 2023-03-31 | 206902 | N30 | 18633.6 | 18261 | 372.61 | 0 | 0 | 0 | 3 | P-13520 | P-13520\|3 | P-13520\|3 |
| 2023-03-31 | 207172 | N30 | 13666.2 | 10218.9 | 3447.23 | 0 | 0 | 0 | 3 | P-14215 | P-14215\|3 | P-14215\|3 |
| 2023-03-31 | 207214 | N60 | 80249.2 | 67249.7 | 9389.3 | 3610.18 | 0 | 0 | 3 | P-30476 | P-30476\|3 | P-30476\|3 |
| 2023-03-31 | 207248 | N30 | 14056.9 | 12417 | 1240.64 | 398.67 | 0.58 | 0 | 3 | P-14361 | P-14361\|3 | P-14361\|3 |
| 2023-03-31 | 207434 | N30 | 151499 | 116775 | 33448 | 0 | 1275.9 | 0 | 3 | P-36988 | P-36988\|3 | P-36988\|3 |
| 2023-03-31 | 207627 | 2/10N30 | 49785.3 | 43950.6 | 5212.76 | 394.85 | 227.16 | 0 | 3 | P-20906 | P-20906\|3 | P-20906\|3 |
| 2023-03-31 | 207992 | N60 | 19654.6 | 14648.1 | 5006.46 | 0 | 0 | 0 | 3 | P-38442 | P-38442\|3 | P-38442\|3 |
| 2023-03-31 | 208121 | N30 | 31760.1 | 25388.9 | 5222.32 | 915.66 | 233.21 | 0 | 3 | P-13326 | P-13326\|3 | P-13326\|3 |
| 2023-03-31 | 208421 | N30 | 106838 | 95867.7 | 10523.1 | 0 | 447.28 | 0 | 3 | P-45699 | P-45699\|3 | P-45699\|3 |
| 2023-03-31 | 208579 | N45 | 8514.55 | 7615.96 | 558.52 | 340.07 | 0 | 0 | 3 | P-12651 | P-12651\|3 | P-12651\|3 |
| 2023-03-31 | 208810 | N30 | 28832 | 25410.7 | 2075.49 | 1345.77 | 0 | 0 | 3 | P-37594 | P-37594\|3 | P-37594\|3 |
| 2023-03-31 | 208874 | N30 | 53241.5 | 43511.5 | 7997.19 | 1732.84 | 0 | 0 | 3 | P-34789 | P-34789\|3 | P-34789\|3 |
| 2023-03-31 | 209426 | 2/10N30 | 30348.4 | 26838.1 | 2877.74 | 317.36 | 315.15 | 0 | 3 | P-13948 | P-13948\|3 | P-13948\|3 |
| 2023-03-31 | 209495 | 2/10N30 | 56480.7 | 46302.9 | 10177.8 | 0 | 0 | 0 | 3 | P-20112 | P-20112\|3 | P-20112\|3 |
| 2023-03-31 | 209611 | N30 | 3201.31 | 2942.22 | 223.33 | 35.76 | 0 | 0 | 3 | P-10165 | P-10165\|3 | P-10165\|3 |
| 2023-03-31 | 209645 | 2/10N30 | 93464.4 | 12191 | 0 | 0 | 81273.4 | 0 | 3 | P-22501 | P-22501\|3 | P-22501\|3 |
| 2023-03-31 | 209709 | N30 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | P-34944 | P-34944\|3 | P-34944\|3 |
| 2023-03-31 | 209785 | N30 | 12594.3 | 11093.9 | 1493.37 | 0 | 7.11 | 0 | 3 | P-29381 | P-29381\|3 | P-29381\|3 |
| 2023-03-31 | 209796 | N30 | 14157.3 | 13069.7 | 863.5 | 224.07 | 0 | 0 | 3 | P-38383 | P-38383\|3 | P-38383\|3 |
| 2023-03-31 | 209866 | N30 | 10176 | 7712.62 | 2463.43 | 0 | 0 | 0 | 3 | P-12659 | P-12659\|3 | P-12659\|3 |
| 2023-03-31 | 210022 | N30 | 82269.7 | 77010.7 | 4625.28 | 0 | 633.68 | 0 | 3 | P-28653 | P-28653\|3 | P-28653\|3 |

… (64,941 more rows in the original file)

**Sheet: In\_Events**

| event\_no | event\_dt | logged\_dt | account\_no | event\_cd | amount\_usd | ref\_event | posted\_by | memo | Customer | Stands (1) or reversed / not yet posted (0) | Amount not in dispute | Customer total that day | CP-07 default | Insured default | Cured on |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 700415 | 2022-04-07 | 2022-04-08 | 437752 | NSF | 3969.66 |   | BANK | Returned item | P-46524 | 1 | 3969.66 | 0 | 0 | 0 |   |
| 700417 | 2022-04-04 | 2022-04-08 | 556778 | PLN | 15015.8 |   | BRANCH | Forbearance + note | P-44843 | 1 | 15015.8 | 0 | 1 | 0 | 2023-06-08 |
| 700419 | 2022-04-07 | 2022-04-11 | 269265 | NSF | 4079.13 |   | BANK | Returned item | P-38035 | 1 | 4079.13 | 0 | 0 | 0 |   |
| 700422 | 2022-04-08 | 2022-04-11 | 527350 | NSF | 2590.91 |   | BANK | Returned item | P-39919 | 1 | 2590.91 | 0 | 0 | 0 |   |
| 700423 | 2022-04-07 | 2022-04-12 | 453850 | NSF | 1349.94 |   | BANK | Returned item | P-25831 | 1 | 1349.94 | 0 | 0 | 0 |   |
| 700424 | 2022-04-14 | 2022-04-18 | 329175 | D90 | 275.73 |   | ERP-Q |   | P-48778 | 1 | 275.73 | 275.73 | 0 | 0 |   |
| 700427 | 2022-04-15 | 2022-04-18 | 484898 | SBW | 65.38 |   | AR-CORP | Small bal adj | P-33206 | 1 | 65.38 | 0 | 0 | 0 |   |
| 700430 | 2022-04-15 | 2022-04-18 | 560751 | NSF | 3706.72 |   | BANK | Returned item | P-34102 | 1 | 3706.72 | 0 | 0 | 0 |   |
| 700431 | 2022-04-13 | 2022-04-18 | 615023 | NSF | 1587.45 |   | BANK | Returned item | P-43076 | 1 | 1587.45 | 0 | 0 | 0 |   |
| 700433 | 2022-04-18 | 2022-04-19 | 445885 | D90 | 244.05 |   | ERP-Q |   | P-38900 | 1 | 244.05 | 244.05 | 0 | 0 |   |
| 700436 | 2022-04-14 | 2022-04-20 | 233169 | D90 | 1313.89 |   | ERP-Q |   | P-19480 | 1 | 1313.89 | 1313.89 | 0 | 0 |   |
| 700437 | 2022-04-04 | 2022-04-20 | 459859 | D90 | 16972.9 |   | ERP-Q |   | P-32308 | 1 | 16972.9 | 16972.9 | 1 | 0 | 2022-08-19 |
| 700440 | 2022-04-18 | 2022-04-21 | 468271 | D90 | 369.39 |   | ERP-Q |   | P-45774 | 1 | 369.39 | 369.39 | 0 | 0 |   |
| 700443 | 2022-04-25 | 2022-04-28 | 480956 | BKR | 60457.5 |   | BRANCH | Ch 7 - no asset | P-25750 | 1 | 60457.5 | 0 | 1 | 1 | 9999-12-31 |
| 700446 | 2022-04-14 | 2022-04-28 | 538128 | D90 | 287.93 |   | ERP-Q |   | P-20253 | 1 | 287.93 | 287.93 | 0 | 0 |   |
| 700448 | 2022-04-13 | 2022-05-02 | 228660 | D90 | 504.76 |   | ERP-Q |   | P-37659 | 1 | 504.76 | 504.76 | 0 | 0 |   |
| 700450 | 2022-04-25 | 2022-05-02 | 570882 | D90 | 635.87 |   | ERP-Q |   | P-22489 | 1 | 635.87 | 635.87 | 0 | 0 |   |
| 700451 | 2022-04-27 | 2022-05-03 | 242818 | D90 | 588.12 |   | ERP-Q |   | P-31701 | 1 | 588.12 | 588.12 | 0 | 0 |   |
| 700453 | 2022-05-04 | 2022-05-04 | 550049 | NSF | 4438.26 |   | BANK | Returned item | P-30210 | 1 | 4438.26 | 0 | 0 | 0 |   |
| 700455 | 2022-05-03 | 2022-05-09 | 241595 | SBW | 458.45 |   | AR-CORP | Small bal adj | P-18012 | 1 | 458.45 | 0 | 0 | 0 |   |
| 700458 | 2022-05-04 | 2022-05-09 | 427962 | SBW | 148.06 |   | AR-CORP | Small bal adj | P-26952 | 1 | 148.06 | 0 | 0 | 0 |   |
| 700459 | 2022-05-06 | 2022-05-09 | 646663 | SBW | 858.17 |   | AR-CORP | Small bal adj | P-12809 | 1 | 858.17 | 0 | 0 | 0 |   |
| 700460 | 2022-04-18 | 2022-05-12 | 619142 | D90 | 868.41 |   | ERP-Q |   | P-13412 | 1 | 868.41 | 868.41 | 0 | 0 |   |
| 700463 | 2022-05-10 | 2022-05-13 | 459859 | CUR | 0 |   | BRANCH | Past due cleared | P-32308 | 1 | 0 | 0 | 0 | 0 |   |
| 700465 | 2022-05-13 | 2022-05-16 | 662347 | SBW | 769.23 |   | AR-CORP | Small bal adj | P-17468 | 1 | 769.23 | 0 | 0 | 0 |   |
| 700467 | 2022-05-03 | 2022-05-17 | 294235 | D90 | 60446.6 |   | ERP-Q |   | P-31998 | 1 | 60446.6 | 225200 | 1 | 0 | 9999-12-31 |
| 700469 | 2022-05-03 | 2022-05-17 | 302536 | D90 | 42133.8 |   | ERP-Q |   | P-31998 | 1 | 42133.8 | 225200 | 1 | 0 | 9999-12-31 |
| 700470 | 2022-05-03 | 2022-05-17 | 466059 | D90 | 81915.9 |   | ERP-Q |   | P-31998 | 1 | 81915.9 | 225200 | 1 | 0 | 9999-12-31 |
| 700473 | 2022-05-03 | 2022-05-17 | 678552 | D90 | 40703.3 |   | ERP-Q |   | P-31998 | 1 | 40703.3 | 225200 | 1 | 0 | 9999-12-31 |
| 700476 | 2022-05-16 | 2022-05-19 | 265487 | SBW | 134.6 |   | AR-CORP | Small bal adj | P-24737 | 1 | 134.6 | 0 | 0 | 0 |   |
| 700478 | 2022-05-09 | 2022-05-20 | 205899 | D90 | 1227.43 |   | ERP-Q |   | P-11604 | 1 | 1227.43 | 1227.43 | 0 | 0 |   |
| 700481 | 2022-04-29 | 2022-05-20 | 297653 | D90 | 149.74 |   | ERP-Q |   | P-45657 | 1 | 149.74 | 149.74 | 0 | 0 |   |
| 700483 | 2022-04-18 | 2022-05-20 | 376940 | D90 | 3805.47 |   | ERP-Q |   | P-11577 | 1 | 3805.47 | 3805.47 | 1 | 0 | 2022-10-04 |
| 700485 | 2022-05-18 | 2022-05-23 | 325891 | D90 | 419.21 |   | ERP-Q |   | P-13327 | 1 | 419.21 | 419.21 | 0 | 0 |   |
| 700488 | 2022-05-17 | 2022-05-23 | 401333 | D90 | 1731.94 |   | ERP-Q |   | P-20790 | 1 | 1731.94 | 1731.94 | 0 | 0 |   |
| 700490 | 2022-05-11 | 2022-05-23 | 483823 | D90 | 849.12 |   | ERP-Q |   | P-19851 | 1 | 849.12 | 849.12 | 0 | 0 |   |
| 700492 | 2022-05-23 | 2022-05-25 | 328872 | SBW | 526.75 |   | AR-CORP | Small bal adj | P-14406 | 1 | 526.75 | 0 | 0 | 0 |   |
| 700493 | 2022-05-17 | 2022-05-26 | 342462 | D90 | 385.83 |   | ERP-Q |   | P-37439 | 1 | 385.83 | 385.83 | 0 | 0 |   |
| 700495 | 2022-05-10 | 2022-05-27 | 526828 | D90 | 363.98 |   | ERP-Q |   | P-20269 | 1 | 363.98 | 363.98 | 0 | 0 |   |
| 700498 | 2022-05-05 | 2022-05-30 | 359788 | D90 | 1233.94 |   | ERP-Q |   | P-19490 | 1 | 1233.94 | 1233.94 | 0 | 0 |   |
| 700501 | 2022-05-16 | 2022-05-31 | 577458 | D90 | 398.39 |   | ERP-Q |   | P-45628 | 1 | 398.39 | 398.39 | 0 | 0 |   |
| 700502 | 2022-06-01 | 2022-06-02 | 527512 | NSF | 1966.19 |   | BANK | Returned item | P-11688 | 1 | 1966.19 | 0 | 0 | 0 |   |
| 700504 | 2022-05-30 | 2022-06-03 | 354488 | WOF | 48348 |   | AR-CORP | To collections, w/o | P-18145 | 1 | 48348 | 48348 | 1 | 0 | 9999-12-31 |
| 700505 | 2022-05-05 | 2022-06-03 | 551204 | D90 | 24626.8 |   | ERP-Q |   | P-13866 | 1 | 0 | 0 | 0 | 0 |   |
| 700506 | 2022-06-03 | 2022-06-06 | 345221 | D90 | 688.53 |   | ERP-Q |   | P-46081 | 1 | 688.53 | 688.53 | 0 | 0 |   |
| 700507 | 2022-06-03 | 2022-06-06 | 376940 | CUR | 0 |   | BRANCH | Paid in full | P-11577 | 1 | 0 | 0 | 0 | 0 |   |
| 700509 | 2022-04-26 | 2022-06-10 | 218551 | D90 | 87194.6 |   | ERP-Q |   | P-39565 | 1 | 87194.6 | 87194.6 | 1 | 0 | 2022-11-09 |
| 700512 | 2022-06-09 | 2022-06-13 | 241237 | D90 | 2978.37 |   | ERP-Q |   | P-13522 | 1 | 2978.37 | 16549.9 | 1 | 0 | 9999-12-31 |
| 700514 | 2022-06-10 | 2022-06-13 | 451435 | SBW | 804.19 |   | AR-CORP | Small bal adj | P-19918 | 1 | 804.19 | 0 | 0 | 0 |   |
| 700517 | 2022-06-09 | 2022-06-13 | 503512 | D90 | 3218.87 |   | ERP-Q |   | P-13522 | 1 | 3218.87 | 16549.9 | 1 | 0 | 9999-12-31 |
| 700518 | 2022-05-06 | 2022-06-13 | 551204 | DSP | 24626.8 | 700505 | BRANCH | Retainage, owner final not issued | P-13866 | 1 | 24626.8 | 0 | 0 | 0 |   |
| 700520 | 2022-06-09 | 2022-06-13 | 563147 | NSF | 7155.18 |   | BANK | Returned item | P-43293 | 1 | 7155.18 | 0 | 0 | 0 |   |
| 700523 | 2022-06-09 | 2022-06-13 | 621768 | D90 | 10352.7 |   | ERP-Q |   | P-13522 | 1 | 10352.7 | 16549.9 | 1 | 0 | 9999-12-31 |
| 700524 | 2022-05-23 | 2022-06-14 | 576244 | D90 | 297.85 |   | ERP-Q |   | P-20495 | 1 | 297.85 | 297.85 | 0 | 0 |   |
| 700527 | 2022-06-09 | 2022-06-14 | 678536 | WOF | 11437.9 |   | BRANCH | Uncollectible per counsel | P-33011 | 0 | 0 | 0 | 0 | 0 |   |
| 700528 | 2022-05-31 | 2022-06-15 | 217321 | D90 | 4882.54 |   | ERP-Q |   | P-23278 | 1 | 0 | 0 | 0 | 0 |   |
| 700531 | 2022-06-13 | 2022-06-15 | 494286 | SBW | 449.8 |   | AR-CORP | Small bal adj | P-36260 | 1 | 449.8 | 0 | 0 | 0 |   |
| 700533 | 2022-06-06 | 2022-06-16 | 233725 | PLN | 60493.4 |   | BRANCH | Signed workout, 12 mo | P-17440 | 1 | 60493.4 | 0 | 1 | 0 | 2023-08-03 |
| 700534 | 2022-05-27 | 2022-06-16 | 523791 | BKR | 142011 |   | BRANCH | Ch 7 petition rec'd | P-40834 | 1 | 142011 | 0 | 1 | 1 | 9999-12-31 |

… (3,941 more rows in the original file)

**Sheet: In\_Active**

| Garfield Ridge Electric Supply - Customer Master, graded book |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| As of 03/31/2026   Run 05/08/2026 07:42   Report CM-118A |   |   |   |   |   |   |   |   |   |   |
| Account No | Account Name | Parent ID | Parent Name | Trade Class | Region | Branch | Opened | Credit Limit | Insured | Rep |
| 611798 | Abbott &amp; Eckert Residential Electric Inc. | P-29303 | Abbott &amp; Eckert Residential Electric Inc. | Electrical Contractor - Residential | Rockford / Quad Cities | Moline | 2022-08-02 | 30000 | N | G52 |
| 454323 | Abbott &amp; Novak Energy Systems LLC | P-16137 | Abbott &amp; Novak Energy Systems LLC | Renewables &amp; EV Charging | NW Indiana | Hammond | 2024-12-03 | 220000 | Y | N58 |
| 593094 | Abbott &amp; Novak Energy Systems LLC - Apts Ph 1 #4547 | P-16137 | Abbott &amp; Novak Energy Systems LLC | Renewables &amp; EV Charging | NW Indiana | Hammond | 2025-03-31 |   | Y | N58 |
| 594556 | Abbott &amp; Novak Energy Systems LLC - Ballfield Ltg #5398 | P-16137 | Abbott &amp; Novak Energy Systems LLC | Renewables &amp; EV Charging | NW Indiana | Hammond | 2025-04-28 |   | Y | N58 |
| 243997 | Abbott &amp; Novak Energy Systems LLC - Cold Storage #5861 | P-16137 | Abbott &amp; Novak Energy Systems LLC | Renewables &amp; EV Charging | NW Indiana | Hammond | 2025-06-26 |   | Y | N58 |
| 213176 | Abbott &amp; Novak Energy Systems LLC - Data Hall 2 #3082 | P-16137 | Abbott &amp; Novak Energy Systems LLC | Renewables &amp; EV Charging | NW Indiana | Hammond | 2026-02-09 |   | Y | N58 |
| 568578 | Abbott &amp; Novak Energy Systems LLC - Hotel Conv #7730 | P-16137 | Abbott &amp; Novak Energy Systems LLC | Renewables &amp; EV Charging | NW Indiana | Hammond | 2025-01-06 |   | Y | N58 |
| 360922 | Abbott &amp; Novak Energy Systems LLC - Library Addn #1731 | P-16137 | Abbott &amp; Novak Energy Systems LLC | Renewables &amp; EV Charging | NW Indiana | Hammond | 2025-02-13 |   | Y | N58 |
| 274089 | Abbott &amp; Novak Energy Systems LLC - Library Addn #4495 | P-16137 | Abbott &amp; Novak Energy Systems LLC | Renewables &amp; EV Charging | NW Indiana | Hammond | 2025-06-04 |   | Y | N58 |
| 600779 | Abbott &amp; Novak Energy Systems LLC - Medical Office #9454 | P-16137 | Abbott &amp; Novak Energy Systems LLC | Renewables &amp; EV Charging | NW Indiana | Hammond | 2025-06-05 |   | Y | N58 |
| 449954 | Abbott &amp; Novak Energy Systems LLC - Middle School Reno #4766 | P-16137 | Abbott &amp; Novak Energy Systems LLC | Renewables &amp; EV Charging | NW Indiana | Hammond | 2025-05-20 |   | Y | N58 |
| 407579 | Abbott &amp; Novak Energy Systems LLC - Parking Deck #5711 | P-16137 | Abbott &amp; Novak Energy Systems LLC | Renewables &amp; EV Charging | NW Indiana | Hammond | 2025-11-13 |   | Y | N58 |
| 478960 | Abbott &amp; Novak Energy Systems LLC - Parking Deck #9583 | P-16137 | Abbott &amp; Novak Energy Systems LLC | Renewables &amp; EV Charging | NW Indiana | Hammond | 2025-06-09 |   | Y | N58 |
| 492603 | Abbott &amp; Novak Energy Systems LLC - Retail Pad #5450 | P-16137 | Abbott &amp; Novak Energy Systems LLC | Renewables &amp; EV Charging | NW Indiana | Hammond | 2025-08-18 |   | Y | N58 |
| 316691 | Abbott &amp; Novak Energy Systems LLC - Transit Depot #4245 | P-16137 | Abbott &amp; Novak Energy Systems LLC | Renewables &amp; EV Charging | NW Indiana | Hammond | 2025-11-10 |   | Y | N58 |
| 559681 | Abbott &amp; Novak Plastics Inc. | P-24107 | Abbott &amp; Novak Plastics Inc. | Industrial MRO | Chicago Metro | Bridgeview | 2020-03-18 | 70000 | Y | L31 |
| 494763 | Abbott &amp; Quill Electrical Constructors | P-28974 | Abbott &amp; Quill Electrical Constructors | Electrical Contractor - Commercial | Chicago Metro | Cicero Ave | 2009-06-22 | 255000 | N | J28 |
| 584683 | Abbott &amp; Radke Home Electric LLC | P-33499 | Abbott &amp; Radke Home Electric LLC | Electrical Contractor - Residential | Milwaukee | Menomonee Falls | 2018-02-02 | 125000 | Y | R22 |
| 631603 | Abbott &amp; Stroud Charge Networks Inc. | P-47329 | Abbott &amp; Stroud Charge Networks Inc. | Renewables &amp; EV Charging | Indianapolis | Fishers | 2022-03-14 | 130000 | Y | K14 |
| 556385 | Abbott &amp; Stroud Charge Networks Inc. - Apts Ph 1 #2146 | P-47329 | Abbott &amp; Stroud Charge Networks Inc. | Renewables &amp; EV Charging | Indianapolis | Fishers | 2022-07-19 |   | Y | K14 |
| 447203 | Abbott &amp; Stroud Charge Networks Inc. - Apts Ph 1 #4053 | P-47329 | Abbott &amp; Stroud Charge Networks Inc. | Renewables &amp; EV Charging | Indianapolis | Fishers | 2024-02-16 |   | Y | K14 |
| 430236 | Abbott &amp; Stroud Charge Networks Inc. - Apts Ph 2 #9378 | P-47329 | Abbott &amp; Stroud Charge Networks Inc. | Renewables &amp; EV Charging | Indianapolis | Fishers | 2023-07-24 |   | Y | K14 |
| 359302 | Abbott &amp; Stroud Charge Networks Inc. - Apts Ph 2 #9622 | P-47329 | Abbott &amp; Stroud Charge Networks Inc. | Renewables &amp; EV Charging | Indianapolis | Fishers | 2025-06-17 |   | Y | K14 |
| 268916 | Abbott &amp; Stroud Charge Networks Inc. - Car Dealership #7103 | P-47329 | Abbott &amp; Stroud Charge Networks Inc. | Renewables &amp; EV Charging | Indianapolis | Fishers | 2023-10-13 |   | Y | K14 |
| 257073 | Abbott &amp; Stroud Charge Networks Inc. - Distribution Ctr #2692 | P-47329 | Abbott &amp; Stroud Charge Networks Inc. | Renewables &amp; EV Charging | Indianapolis | Fishers | 2024-04-04 |   | Y | K14 |
| 670139 | Abbott &amp; Stroud Charge Networks Inc. - Library Addn #1231 | P-47329 | Abbott &amp; Stroud Charge Networks Inc. | Renewables &amp; EV Charging | Indianapolis | Fishers | 2022-09-14 |   | Y | K14 |
| 510896 | Abbott &amp; Stroud Charge Networks Inc. - Lift Station #6739 | P-47329 | Abbott &amp; Stroud Charge Networks Inc. | Renewables &amp; EV Charging | Indianapolis | Fishers | 2023-10-25 |   | Y | K14 |
| 450755 | Abbott &amp; Trask Energy Systems LLC | P-36774 | Abbott &amp; Trask Energy Systems LLC | Renewables &amp; EV Charging | Grand Rapids | Wyoming MI | 2013-05-02 | 290000 | Y | R22 |
| 233725 | Abbott Automation LLC | P-17440 | Abbott Automation LLC | OEM / Panel Builder | Milwaukee | West Allis | 2006-03-05 | 110000 | Y | K14 |
| 348131 | Abbott Charge Networks Inc. | P-36239 | Abbott Charge Networks Inc. | Renewables &amp; EV Charging | Indianapolis | Indianapolis West | 2024-11-13 | 215000 | Y | L31 |
| 604033 | Abbott College | P-46765 | Abbott College | Institutional &amp; Government | Chicago Metro | Elk Grove | 2024-08-03 | 90000 | Y | L31 |
| 478679 | Abbott Community School District | P-18715 | Abbott Community School District | Institutional &amp; Government | Chicago Metro | Cicero Ave | 2005-07-14 | 70000 | Y | H47 |
| 468271 | Abbott Electric | P-45774 | Abbott Electric | Electrical Contractor - Residential | Chicago Metro | Bridgeview | 2007-01-04 | 25000 | N | N58 |
| 283355 | Abbott Electrical Constructors | P-24621 | Abbott Electrical Constructors | Electrical Contractor - Commercial | Chicago Metro | Bridgeview | 2008-02-08 | 25000 | Y | N58 |
| 224404 | Abbott Electrical Constructors - Data Hall 2 #1727 | P-24621 | Abbott Electrical Constructors | Electrical Contractor - Commercial | Chicago Metro | Bridgeview | 2023-09-07 |   | Y | N58 |
| 583669 | Abbott Electrical Constructors - Fleet Depot L3 #7002 | P-24621 | Abbott Electrical Constructors | Electrical Contractor - Commercial | Chicago Metro | Bridgeview | 2021-12-21 |   | Y | N58 |
| 373292 | Abbott Electrical Contractors Inc. | P-22357 | Abbott Electrical Contractors Inc. | Electrical Contractor - Commercial | Indianapolis | Anderson | 2009-01-05 | 25000 | N | S25 |
| 382777 | Abbott Electrical Contractors Inc. - Apts Ph 1 #2497 | P-22357 | Abbott Electrical Contractors Inc. | Electrical Contractor - Commercial | Indianapolis | Anderson | 2022-03-08 |   | N | S25 |
| 551111 | Abbott Electrical Contractors Inc. - Car Dealership #6224 | P-22357 | Abbott Electrical Contractors Inc. | Electrical Contractor - Commercial | Indianapolis | Anderson | 2021-01-25 |   | N | S25 |
| 284072 | Abbott Electrical Contractors Inc. - Car Dealership #7359 | P-22357 | Abbott Electrical Contractors Inc. | Electrical Contractor - Commercial | Indianapolis | Anderson | 2023-02-14 |   | N | S25 |
| 524320 | Abbott Electrical Contractors Inc. - Library Addn #2108 | P-22357 | Abbott Electrical Contractors Inc. | Electrical Contractor - Commercial | Indianapolis | Anderson | 2022-10-14 |   | N | S25 |
| 531562 | Abbott Electrical Contractors Inc. - Library Addn #2900 | P-22357 | Abbott Electrical Contractors Inc. | Electrical Contractor - Commercial | Indianapolis | Anderson | 2021-05-25 |   | N | S25 |
| 464853 | Abbott Electrical Contractors Inc. - Medical Office #9545 | P-22357 | Abbott Electrical Contractors Inc. | Electrical Contractor - Commercial | Indianapolis | Anderson | 2021-02-01 |   | N | S25 |
| 242964 | Abbott Electrical Contractors Inc. - Warehouse TI #3606 | P-22357 | Abbott Electrical Contractors Inc. | Electrical Contractor - Commercial | Indianapolis | Anderson | 2024-07-18 |   | N | S25 |
| 424965 | Abbott Electrical Services | P-18420 | Abbott Electrical Services | Electrical Contractor - Residential | Chicago Metro | Cicero Ave | 2022-09-19 | 190000 | Y | L31 |
| 440973 | Abbott Electrical Services - Ballfield Ltg #1486 | P-18420 | Abbott Electrical Services | Electrical Contractor - Residential | Chicago Metro | Cicero Ave | 2025-07-18 |   | Y | L31 |
| 400633 | Abbott Electrical Services - Transit Depot #3350 | P-18420 | Abbott Electrical Services | Electrical Contractor - Residential | Chicago Metro | Cicero Ave | 2024-07-08 |   | Y | L31 |
| 522522 | Abbott Power &amp; Light Contracting | P-23915 | Abbott Power &amp; Light Contracting | Electrical Contractor - Commercial | Chicago Metro | Bridgeview | 2010-06-14 | 190000 | Y | H47 |
| 524500 | Abbott Power &amp; Light Contracting - Apts Ph 1 #8545 | P-23915 | Abbott Power &amp; Light Contracting | Electrical Contractor - Commercial | Chicago Metro | Bridgeview | 2025-01-06 |   | Y | H47 |
| 453339 | Abbott Power &amp; Light Contracting - Ballfield Ltg #8472 | P-23915 | Abbott Power &amp; Light Contracting | Electrical Contractor - Commercial | Chicago Metro | Bridgeview | 2024-05-15 |   | Y | H47 |
| 274736 | Abbott Power &amp; Light Contracting - Lift Station #3223 | P-23915 | Abbott Power &amp; Light Contracting | Electrical Contractor - Commercial | Chicago Metro | Bridgeview | 2023-05-05 |   | Y | H47 |
| 627676 | Abbott Renewables Inc. | P-39304 | Abbott Renewables Inc. | Renewables &amp; EV Charging | NW Indiana | Hammond | 2025-04-06 | 110000 | Y | S25 |
| 205766 | Abbott Solar &amp; Storage | P-47847 | Abbott Solar &amp; Storage | Renewables &amp; EV Charging | Milwaukee | West Allis | 2023-12-27 | 40000 | N | C42 |
| 426381 | Abbott Water Reclamation District | P-40120 | Abbott Water Reclamation District | Institutional &amp; Government | Milwaukee | Menomonee Falls | 2021-01-24 | 25000 | N | J28 |
| 491182 | Abbott of Anderson Packaging Co. | P-40808 | Abbott of Anderson Packaging Co. | Industrial MRO | Indianapolis | Fishers | 2024-11-27 | 75000 | Y | B44 |
| 324680 | Abbott of Anderson Packaging Co. - Data Hall 2 #2507 | P-40808 | Abbott of Anderson Packaging Co. | Industrial MRO | Indianapolis | Fishers | 2025-10-06 |   | Y | B44 |
| 460157 | Abbott of Anderson Packaging Co. - Hotel Conv #7302 | P-40808 | Abbott of Anderson Packaging Co. | Industrial MRO | Indianapolis | Fishers | 2025-01-22 |   | Y | B44 |

… (4,201 more rows in the original file)

**Sheet: In\_Closed**

| CM-118B  Closed / purged accounts, graded book |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| ACCT | NAME | PARENT | CLASS | REG | OPENED | CLOSED | CLOSE RSN |
| 521881 | Draper Electrical Constructors - Apts Ph 2 #2213 | P-21969 | EC | CHI | 2021-01-18 | 2021-10-23 | Job complete |
| 266270 | Orland Residential Electric Inc. - Library Addn #1379 | P-26783 | ER | NWI | 2021-02-03 | 2021-11-08 | Job complete |
| 239087 | Delacroix Electric Inc. - Apts Ph 1 #4521 | P-40530 | EC | GRR | 2021-02-25 | 2021-12-15 | Job complete |
| 215046 | Ingram Electrical Contractors Inc. - Carport Array #3548 | P-41527 | EC | CHI | 2021-04-02 | 2022-01-22 | Job complete |
| 213670 | Cedar Creek Electrical Contractors Inc. - Library Addn #9453 | P-45963 | EC | GRR | 2021-01-04 | 2022-02-17 | Job complete |
| 569670 | Pullman Electrical Contractors Inc. - Lab Fitout #8636 | P-30865 | EC | MKE | 2021-01-28 | 2022-03-08 | Job complete |
| 671522 | Delacroix Electric LLC - Carport Array #5676 | P-10547 | EC | IND | 2021-02-15 | 2022-03-12 | Job complete |
| 427501 | Midland Electric Inc. - Carport Array #1912 | P-13134 | EC | NWI | 2021-06-14 | 2022-03-31 | Job complete |
| 252695 | Novak Renewables Inc. - Apts Ph 1 #7343 | P-19490 | RE | NWI | 2021-05-24 | 2022-04-09 | Job complete |
| 321300 | Kirchner &amp; Radke Solar &amp; Storage - Car Dealership #2323 | P-13823 | RE | NWI | 2021-02-22 | 2022-04-19 | Job complete |
| 564877 | Kirchner Electrical Contractors Inc. - Middle School Reno #8275 | P-32214 | EC | NWI | 2021-03-22 | 2022-04-26 | Job complete |
| 344928 | Fogarty &amp; Ulrich Electric | P-27216 | ER | CHI | 2004-02-01 | 2022-04-30 | Closed - inactive |
| 235924 | Keough College | P-10463 | IG | CHI | 2005-03-26 | 2022-04-30 | Closed - inactive |
| 377786 | Illiana Plastics Inc. | P-34562 | IM | CHI | 2016-12-07 | 2022-04-30 | Closed - inactive |
| 529504 | Kinnickinnic Residential Electric Inc. | P-15875 | ER | CHI | 2006-05-09 | 2022-04-30 | Closed - inactive |
| 683214 | Dunes Castings LLC | P-47189 | IM | GRR | 2009-06-11 | 2022-04-30 | Closed - inactive |
| 587728 | Ingram Power &amp; Light Contracting | P-40825 | EC | MKE | 2019-09-03 | 2022-04-30 | Closed - inactive |
| 436653 | Ingram Power &amp; Light Contracting - Apts Ph 2 #2494 | P-40825 | EC | MKE | 2022-02-28 | 2022-04-30 | Closed - inactive |
| 568480 | Ingram Power &amp; Light Contracting - Fleet Depot L3 #5491 | P-40825 | EC | MKE | 2021-07-14 | 2022-04-30 | Closed - inactive |
| 533280 | Delacroix Renewables Inc. - Transit Depot #7646 | P-15008 | RE | RQC | 2021-07-26 | 2022-05-06 | Job complete |
| 441535 | Mazur Electrical Constructors - Warehouse TI #8949 | P-18597 | EC | CHI | 2021-10-04 | 2022-05-22 | Job complete |
| 619961 | Elkhart Power &amp; Light Contracting - Carport Array #5101 | P-26197 | EC | MKE | 2021-10-04 | 2022-05-28 | Job complete |
| 204019 | Des Plaines Home Electric LLC | P-17708 | ER | MKE | 2014-11-18 | 2022-05-31 | Closed - inactive |
| 552366 | Enright Solar LLC | P-36021 | RE | GRR | 2009-01-24 | 2022-05-31 | Closed - inactive |
| 464651 | Enright Solar LLC - Distribution Ctr #7419 | P-36021 | RE | GRR | 2023-05-30 | 2022-05-31 | Closed - inactive |
| 437386 | Enright Solar LLC - Fleet Depot L3 #1783 | P-36021 | RE | GRR | 2021-08-30 | 2022-05-31 | Closed - inactive |
| 607942 | Enright Solar LLC - Lift Station #2440 | P-36021 | RE | GRR | 2024-08-21 | 2022-05-31 | Closed - inactive |
| 280993 | Two Rivers Electrical Constructors - Retail Pad #5407 | P-11265 | EC | NWI | 2021-01-01 | 2022-06-25 | Job complete |
| 652401 | Pacholski Residential Electric Inc. | P-21888 | ER | IND | 2020-10-25 | 2022-06-30 | Closed - inactive |
| 282376 | Kinnickinnic Power &amp; Light Contracting | P-31484 | EC | CHI | 2011-02-19 | 2022-06-30 | Closed - inactive |
| 456770 | Midland Wiring &amp; Lighting | P-47690 | ER | IND | 2022-02-07 | 2022-06-30 | Closed - inactive |
| 409854 | Cedar Creek Electrical Contractors Inc. - Data Hall 2 #8620 | P-45963 | EC | GRR | 2021-02-12 | 2022-07-10 | Job complete |
| 376120 | Rock River Electrical Constructors - Transit Depot #5500 | P-10395 | EC | GRR | 2021-03-31 | 2022-07-30 | Job complete |
| 229624 | Illiana Electrical Services | P-16813 | ER | GRR | 2008-08-03 | 2022-07-31 | Closed - inactive |
| 246529 | Mazur EV Charging LLC | P-31189 | RE | IND | 2016-05-22 | 2022-07-31 | Closed - inactive |
| 255333 | Midland Electrical Services | P-40161 | ER | RQC | 2011-07-19 | 2022-07-31 | Closed - inactive |
| 676586 | Tri-County Milling Co. | P-20272 | IM | CHI | 2021-11-25 | 2022-07-31 | Closed - inactive |
| 250243 | Bukowski Foundry | P-40470 | IM | MKE | 2007-07-24 | 2022-07-31 | Closed - inactive |
| 594601 | Keystone of Merrillville Foundry | P-45624 | IM | NWI | 2007-12-11 | 2022-07-31 | Closed - inactive |
| 375492 | Fogarty of Wyoming MI Residential Electric Inc. | P-20157 | ER | GRR | 2020-05-11 | 2022-07-31 | Closed - inactive |
| 546666 | Two Rivers Plastics Inc. | P-30206 | IM | CHI | 2009-12-23 | 2022-07-31 | Closed - inactive |
| 612081 | Halloran &amp; Abbott Residential Electric Inc. | P-20306 | ER | CHI | 2020-06-23 | 2022-07-31 | Closed - inactive |
| 223093 | Halloran &amp; Abbott Residential Electric Inc. - Ballfield Ltg #1714 | P-20306 | ER | CHI | 2024-08-23 | 2022-07-31 | Closed - inactive |
| 220507 | Blue Island Panel &amp; Switchgear | P-39936 | OP | CHI | 2007-03-24 | 2022-07-31 | Closed - inactive |
| 689520 | Amundsen Solar &amp; Storage | P-41745 | RE | NWI | 2022-01-23 | 2022-07-31 | Closed - inactive |
| 354488 | Dressel Township | P-18145 | IG | CHI | 2012-01-24 | 2022-08-16 | Write-off |
| 570195 | Dombrowski Packaging Co. | P-14707 | IM | RQC | 2008-02-25 | 2022-08-31 | Closed - inactive |
| 295067 | Dunes Power &amp; Light Contracting | P-48264 | EC | MKE | 2006-08-09 | 2022-08-31 | Closed - inactive |
| 523746 | Bauman Power &amp; Light Contracting | P-44600 | EC | IND | 2014-08-17 | 2022-08-31 | Closed - inactive |
| 280764 | Bauman Power &amp; Light Contracting - Ballfield Ltg #4155 | P-44600 | EC | IND | 2024-03-13 | 2022-08-31 | Closed - inactive |
| 381164 | Bauman Power &amp; Light Contracting - Lift Station #4834 | P-44600 | EC | IND | 2024-12-19 | 2022-08-31 | Closed - inactive |
| 202379 | Great Western Paperboard | P-11860 | IM | NWI | 2015-05-15 | 2022-08-31 | Closed - inactive |
| 366545 | Draper Electric Inc. | P-42956 | EC | CHI | 2012-05-20 | 2022-08-31 | Closed - inactive |
| 219832 | Enright Energy Systems LLC - Tower B #3899 | P-25063 | RE | NWI | 2021-08-16 | 2022-09-11 | Job complete |
| 376553 | Bramwell Electrical Constructors - Library Addn #9390 | P-24489 | EC | RQC | 2022-02-21 | 2022-09-12 | Job complete |
| 523791 | Verhoeven Energy Systems LLC | P-40834 | RE | CHI | 2020-08-01 | 2022-09-19 | Write-off |
| 558226 | Lattimer Residential Electric Inc. - Lab Fitout #6794 | P-35917 | ER | CHI | 2021-11-29 | 2022-09-29 | Job complete |
| 403827 | Bukowski Electric LLC - Transit Depot #4834 | P-18096 | EC | IND | 2021-08-26 | 2022-09-29 | Job complete |

… (1,078 more rows in the original file)

… (5 more sheets in the original file: Calc\_Customers, Calc\_Tests, Calc\_Rank, Tracker\_Bridge, Why\_These\_Lines)

## CRG\_Monitoring\_Process.docx

[Open the file](output/CRG_Monitoring_Process.docx) · Word document, 44 KB

Garfield Ridge Electric Supply Company. Version 1.0, for approval by the Credit Risk Committee on June 4, 2026. Owner: Director, Credit Risk. Completes section 10 of the model document, CRG-MD-2.1, and replaces the interim CRG tracker.

#### 1. Purpose

Every graded customer carries a Customer Risk Grade, and each grade carries a probability of default (PD). Limits, terms, the allowance and our insured discretionary limits all rest on them. Each quarter this process asks two questions:

- Do customers default about as often as their grade says?

- Do worse grades default more often than better ones?

It also runs the check required by section 3 of Northgate Endorsement 4. It covers every customer under Credit Policy CP-07. The work is done in one Excel workbook, the CRG Monitor, which uses formulas only.

#### 2. What we measure

We take the customers who were trading on open terms on a quarter-end, note the grade each one carried that day, and count how many defaulted in the next 12 months. This is how the PD is defined in the model document. The rules below keep the count true to that definition.

| **Item**            | **Rule**                                                                                                                                                                                                                               | **Why**                                                                                                                                   |
|---------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------|
| **Unit**            | One customer is one parent ID, with all its accounts.                                                                                                                                                                                  | Grades and defaults belong to the customer (CP-07 3.1, 5.3). A contractor with ten job accounts is one customer.                          |
| **Starting group**  | On open terms and not in default on the opening date. A zero balance still counts. Customers stay in the group if their accounts later close.                                                                                          | Leaving out closed accounts would drop many of the customers who failed.                                                                  |
| **Cash in advance** | Left out.                                                                                                                                                                                                                              | They owe nothing, so they cannot go past due. Counting them makes weak grades look safe. The PDs were built on open-terms customers only. |
| **Grade**           | The final grade in force on the opening date, by entered date, with any override.                                                                                                                                                      | Limits and the allowance follow that grade (CP-07 3.2). Using the statement date would let in downgrades made after trouble began.        |
| **Default**         | Any event in CP-07 5.1: \$2,500 or more undisputed at 90 days past due, insolvency, a payment plan because the customer cannot pay, or a credit write-off of \$2,500 or more. The \$2,500 is added across all the customer’s accounts. | Before July 2024 the system flagged any amount at 90 days, so the floor is applied to every year alike.                                   |
| **Not a default**   | Reversed postings, amounts under dispute or retainage, returned checks, small balance write-offs.                                                                                                                                      | CP-07 5.2 and 5.4.                                                                                                                        |
| **Window**          | 12 months. Tests on small groups add three 12-month windows together.                                                                                                                                                                  | Matches the PD. One year is too short to judge a small group.                                                                             |

#### 3. The tests and the lines

Each test compares the defaults we saw with the number the PDs predicted. The line is set by chance. An amber line of 1 in 10 is the number of defaults that would come up by luck no more than one time in ten if the PDs were right.

| **Test**                     | **Looks at**                                                                                                                | **Window** | **Amber** | **Red**  |
|------------------------------|-----------------------------------------------------------------------------------------------------------------------------|------------|-----------|----------|
| **1. Default rate by grade** | Grades 1 and 2 together; 3; 4; 5; 6; 7 and 8 together                                                                       | 12 months  | 1 in 10   | 1 in 200 |
| **2. Whole book**            | All graded customers on open terms                                                                                          | 12 months  | 1 in 40   | 1 in 200 |
| **3. Rank order**            | AUC: the chance that a customer who defaulted had a worse grade than one who did not. The model scored 0.77 at development. | 12 months  | 1 in 40   | 1 in 200 |
| **4. Trade class**           | Each of the six classes                                                                                                     | 12 months  | 1 in 40   | 1 in 200 |
| **5. Upgrades**              | Customers upgraded by override (U1, U2, U3), against the PD of the final grade                                              | 36 months  | 1 in 40   | 1 in 200 |

Trade class and overrides are tested because neither was part of the model when it was built. Overrides were not in the sample, and trade class is recorded but not scored.

#### 4. Why the lines are there

The Committee asked for a red flag no more than about once in five years if the grades are fine. The CFO asked to hear within a year if the default rate in any grade has doubled. One line cannot do both. Most grades see fewer than ten defaults a year, so a line strict enough for the first request is too slow for the second. So there are two lines, with two audiences.

**Red is set at 1 in 200.** We simulated five years of quarterly runs, 8,000 times, with every PD correct. Some test went red 0.65 times in five years when customers default independently, and 1.1 times when we added good and bad years as uneven as those in the development data. A line of 1 in 100 gave 1.0 and 1.3, which is too many.

**Amber is set at 1 in 10 for grades.** The table shows how often it would catch a doubling within four quarterly runs. The price is about one false amber a year, which goes to two people and not to the Committee. Amber is tighter, 1 in 40, for the other tests, to keep the work inside the hours available.

| **Grades**  | **Customers** | **Defaults predicted** | **Amber at** | **Red at** | **Doubling caught within a year: amber** | **Doubling caught within a year: red** |
|-------------|---------------|------------------------|--------------|------------|------------------------------------------|----------------------------------------|
| **1 and 2** | 644           | 2.5                    | 6            | 8          | 46%                                      | 17%                                    |
| **3**       | 498           | 5.0                    | 9            | 13         | 75%                                      | 25%                                    |
| **4**       | 403           | 7.7                    | 12           | 17         | 88%                                      | 42%                                    |
| **5**       | 245           | 8.6                    | 13           | 18         | 92%                                      | 54%                                    |
| **6**       | 137           | 8.9                    | 14           | 18         | 92%                                      | 63%                                    |
| **7 and 8** | 46            | 6.7                    | 11           | 14         | 94%                                      | 72%                                    |

Group at March 31, 2025. The workbook works out the lines afresh each quarter from the customers in each grade.

**Grades 1 and 2 are the weak spot.** They produce so few defaults that no test can promise the CFO’s one-year warning. If only grade 1 doubled, amber would show it within a year about one time in six. We therefore read the file on every default in grades 1 and 2, and name each one to the CFO, whatever the color.

We looked at sending an amber to the Committee if it was still amber a year later. It would catch more slow drifts, but it lifts false alarms to as many as 1.3 in five years, so we left it out.

#### 5. What happens when a line is crossed

| **Result**               | **Who hears, and when**                                                                                                      | **What is done**                                                                                                                                     | **How it ends**                                                                                                                      |
|--------------------------|------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------|
| **Green**                | Committee pack, one line                                                                                                     | Nothing more.                                                                                                                                        | —                                                                                                                                    |
| **Amber**                | CFO and Director by email by the 15th. One line in the pack.                                                                 | Files on the new defaults in that group are read by the end of the following month. The Director writes down whether there is a pattern.             | No pattern: closed. A pattern: treated as red.                                                                                       |
| **Red**                  | Committee chair and CFO by the 15th. On the agenda of the next meeting, or by circulation if that is more than 30 days away. | Within 10 working days the Director states the likely cause, the dollars involved and an interim measure from the list below. The Committee decides. | Stays open, one line in each pack, until the action is done and the test has been green for two runs. It is not raised again as new. |
| **Insurer line crossed** | Treasury and Insurance the same day, whatever the other colors                                                               | See section 6.                                                                                                                                       | When Northgate accepts the proposed steps                                                                                            |
| **Data check fails**     | Director the same day                                                                                                        | Results are not used until it is fixed.                                                                                                              | Check passes                                                                                                                         |

**Choosing the action.** The pattern of results points to the remedy:

- One trade class red, the rest green: give the class its own PD in the allowance, send its limit decisions up to the Director, and plan a separate score.

- Upgrades red: use the model grade for the allowance, and take away or tighten the authority to upgrade.

- One grade red across all classes: raise that PD.

- The whole book red and rank order green: a bad year, or PDs that are too low overall. Add to the allowance, leave the grades alone, and reset the PDs if it lasts four quarters.

- Rank order red: find the group that causes it. If there is none, the model needs rebuilding.

**Lowering a PD needs evidence too.** We will propose a cut only if, over 36 months, the defaults in that grade were so few that the chance is 1 in 40 or less at the current PD. This is looked at once a year, with the March results.

#### 6. The insurer check

Endorsement 4 uses its own measure, so the workbook keeps it apart. It counts insolvency and non-payment of an undisputed amount for 180 days. Payment plans do not count. It covers grades 1 to 6, for each grade band and each trade class with 100 or more opening buyers. A Grading Variance exists when the actual rate is more than 1.5 times the declared rate. In small groups one or two defaults can cross that line. We report it anyway, because it is a term of the policy and not our opinion of the grade.

Treasury and Insurance sends written notice as soon as it is ready and always within 30 days of the run that first shows the variance. The run date is recorded in the workbook. The notice names the group, gives the figures and sets out the steps we propose. It does not wait for a Committee meeting. From the notice until Northgate accepts the steps, discretionary limits for that group are halved on new shipments, so regional credit managers are told the same day. The four quarterly runs meet the requirement to check at least twice in each policy year.

#### 7. Who does what

| **Role**               | **Who**                                                                    | **Does**                                                                                                                                   |
|------------------------|----------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------|
| **Runs the Monitor**   | Jack Barnes                                                                | Pulls the extracts, pastes them in, clears the data checks, prints the results.                                                            |
| **Re-performs**        | Ryan Rojas                                                                 | Repeats the run in a clean copy, agrees every count, drafts the write-up.                                                                  |
| **Reads files**        | Any analyst except the one who released the grade or approved the override | Reads the file, calls the branch, records what went wrong.                                                                                 |
| **Signs off results**  | Stephanie Perkins, Director                                                | Confirms the colors, states causes, proposes action. If she approved the customer’s limit, the Committee chair signs off that file review. |
| **Decides on red**     | Credit Risk Committee                                                      | Approves action, and any change to PDs, lines or this process.                                                                             |
| **Insurer notice**     | Layla Black, Treasury and Insurance                                        | Sends notice, tracks acceptance.                                                                                                           |
| **Checks the process** | Ngozi Rivera, Internal Audit                                               | Repeats one quarter a year from the stored file.                                                                                           |

**Nobody signs off their own grades.** Jack and Ryan both release grades, so neither has any say in a result: the colors come from formulas and the lines can be changed only by the Committee. The Monitor prints the name of the analyst who released each defaulted customer’s grade, so that the file goes to someone else. The Director does not release grades or approve overrides. Branch and regional managers who approve overrides have no part in the results.

#### 8. When, and how long it takes

| **By**                         | **Step**                                                                                                            | **Hours** |
|--------------------------------|---------------------------------------------------------------------------------------------------------------------|-----------|
| **Quarter-end**                | Jack asks branches to release the past-due queue and send in any filings.                                           | —         |
| **10th**                       | Jack pulls the extracts. If the 10th is not a working day, the next one.                                            | 8         |
| **12th**                       | Jack runs the Monitor and clears the checks.                                                                        | 3         |
| **14th**                       | Ryan re-performs it.                                                                                                | 3         |
| **15th**                       | Director signs off. Results go to the VP Finance for the allowance, and any amber, red or insurer line is reported. | 5         |
| **45 days after quarter-end**  | Second pass: Jack pastes in a fresh event extract to pick up late postings, and reports any color that changed.     | 2         |
| **End of the following month** | Files read, seven a quarter at two hours each.                                                                      | 14        |
| **Total**                      |                                                                                                                     | 35        |

**Why the second pass.** Past-due flags and filings wait in the branches, for two weeks in a typical case and almost three months at worst. In the nine quarters to March 2026, the count on the 10th was never more than two defaults away from the final one. That is close enough for the allowance, but one late posting can move a result that is near its line.

**Which files come first.** New defaults in grades 1 and 2, then new defaults in a red test, then the largest balances. The Monitor ranks them. If more than seven are needed, the Director decides what to drop or asks the Committee for more time.

#### 9. Records

For every run we keep the finished workbook with its extracts, the file reviews, the sign-off, and any notice to Northgate. They are kept for seven years under CP-07, which is longer than the three years Northgate asks for. The workbook holds every customer, grade and default behind each figure, so another person can reach the same numbers. Each quarter’s results are added to the History tab and never overwritten.

#### 10. What this process cannot tell us

- It shows where grades have gone wrong, not why. That comes from the files.

- A customer who joins during the year is first counted at the next quarter-end. One who joins and fails within the same quarter is never counted.

- Grade 7 and 8 customers on open terms are those a regional credit manager chose to trust. The rest may be riskier, so a good result does not prove cash in advance is unnecessary.

- It does not test the 55% loss severity in the allowance.

- Receivables history starts in March 2023, so the 36-month tests have no earlier years to compare with.

#### 11. Approval and changes

Only the Credit Risk Committee may change the tests, the lines or this document. The lines are reviewed each June, before the insurance renewal.

| **Approved by**              | **Name** | **Signature** | **Date** |
|------------------------------|----------|---------------|----------|
| Chair, Credit Risk Committee |          |               |          |
| Director, Credit Risk        |          |               |          |
