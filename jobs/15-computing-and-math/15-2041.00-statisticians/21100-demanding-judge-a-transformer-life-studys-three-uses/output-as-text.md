# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Corliss\_Review\_Memo.docx

[Open the file](output/Corliss_Review_Memo.docx) · Word document, 92 KB

**To:** Lori Alvarado, Capital Planning; George Rice, Equipment Standards; Stephanie Carr, Network Reliability

**Copy:** Mark Stewart, Network Engineering; Matthew Myers, VP Electric Operations

**From:** Senior Statistician, Statistical Services

**Date:** 24 July 2026

**Subject:** The Corliss transformer study: what each of you can use

Please do not use any of the three Corliss results as they stand. The arithmetic is sound, and I can reproduce it. But in each case the method does not fit the question you asked. Our own records give Lori and Stephanie a better answer. They cannot yet give George the 15-year answer he needs.

|               | **You planned to use**                              | **Verdict**      | **Use instead**                                                                                                        | **Needed by** |
|---------------|-----------------------------------------------------|------------------|------------------------------------------------------------------------------------------------------------------------|---------------|
| **Lori**      | 533 expected failures; 601 as the one in ten number | Use with changes | **582** expected (\$124.5 million) and **657** as the one in ten number (\$140.6 million)                              | 31 July       |
| **George**    | Halvard fails 27% less often over 15 years          | Leave it alone   | No saving has been shown. **Keep both suppliers** on the order                                                         | 14 August     |
| **Stephanie** | The Corliss list of 1,250 units                     | Leave it alone   | **The new list** in the workbook. It prevents about 97 failures by the end of 2031; the Corliss list prevents about 57 | 1 September   |

Lori’s figures count on Stephanie’s program, so a change to one changes the other. The workbook with this memo, Corliss_Review_Workbook.xlsx, holds the calculations and the list.

#### Lori: carry 582, with 657 as the one in ten number

| **Failures in service, 2027 to 2031**            | **Expected** | **One in ten chance of more** | **Expected cost**   | **One in ten cost** |
|--------------------------------------------------|--------------|-------------------------------|---------------------|---------------------|
| **Use this: replacement program runs as funded** | **582**      | **657**                       | **\$124.5 million** | **\$140.6 million** |
| If the program did not run                       | 679          | 765                           | \$145.3 million     | \$163.7 million     |
| Corliss report                                   | 533          | 601\*                         | \$114.1 million     | \$128.6 million     |
| Your fallback, 2021 to 2025 repeated             | 688          | none                          | \$147.2 million     | none                |

At \$214,000 a unit, 2026 dollars. \* Corliss’s 601 is the top of a range for the average, not a one in ten number.

**One thing to confirm before you lock.** Your form does not mention the Proactive Replacement Program that the board funded on 17 June. Units it takes out cannot fail later, so I have counted about 97 fewer failures. Please check with Stephanie that it will start in January 2027. If it starts a year late, carry about 613 and 691. If it is dropped, use the second row.

**Why 533 is too low.** Our registry opened on 1 January 2008 and lists only units still working that day. A 1970 transformer that is still here brought 38 earlier years of trouble-free running into the study. One like it that failed in 1995 is not in the file at all. Half the running time Corliss counted comes from years when no failure could have been recorded. That makes transformers look longer-lived than they are.

**What replaces it.** The same family of method, with each unit counted only from 2008, at the age it had reached by then (delayed entry). I used separate failure rates by age, load, vault type and field condition score, because reinforcement took only the most heavily loaded units. I then took out the 265 units leaving Herald Square and Jamaica this year, and added failures among new units. The chart shows each step.

(picture: Step chart from the Corliss forecast of 533 failures to 679 without the replacement program and 582 with it)

Five-year failures, from the Corliss figure to the recommended one. Steps are rounded.

**Why 601 is not the one in ten number.** It shows how well the average is known. It leaves out the swing between good and bad years, which is large: from 88 failures in 2014 to 171 in 2025. Against an expected 582, there is more than a one in three chance of going over 601.

**Is 688 better than the report?** As an expected number, yes. It is close to the 679 I expect without the program. But it ignores the program, so it would tie up about \$22.7 million more than the expected cost, and it gives no one in ten number. Use 582 and 657.

**How far to trust this.** Tested on past records, the new method forecast 627 failures for 2021 to 2025 among the units then in service; 654 occurred. Corliss’s method would have said 434. With less history to learn from, the new method ran high for 2013 to 2017 (703 against 550) and 2016 to 2020 (602 against 552). Corliss’s method ran low in all three tests, by 34% to 49%.

#### George: the records do not support the 27%, so keep both suppliers

**What went wrong.** Reinforcement crews pulled 43% of the Halvard units but only 8% of the Marlowe units, because most Halvards went into networks that were later reinforced. Corliss’s method keeps a pulled unit in the count as one that never failed. That flatters the maker with more units pulled. It answers “what share of units will end in failure, with reinforcement going on?” You asked which maker’s unit is less likely to fail in the same vault with the same load.

**What replaces it.** A comparison of failure rates while units are in service, with each unit’s count stopping when it is pulled, and with age, load and vault type allowed for (a cause-specific hazard model in place of Fine-Gray).

| **Halvard against Marlowe, same load and vault type** | **Best estimate**     | **Range the data allow**  |
|-------------------------------------------------------|-----------------------|---------------------------|
| Corliss                                               | 27% fewer failures    | 4% to 45% fewer           |
| **Right method for your question**                    | **7% fewer failures** | **29% fewer to 22% more** |

Put simply, Halvard units had 74 failures. At Marlowe’s rates the same units would have had about 82. To clear your one in four test they would have needed 62 or fewer. A saving that large is not ruled out, but it sits near the edge of the range.

**The 15-year claim has no support either way.** The oldest Halvard is under 14 years old, and only 48 have been followed to age 12. Nor does the early record hold. Halvard did better in its first three years (33 failures against about 52 expected). After that it did worse (41 against about 30). That later gap could be chance, but it argues against assuming the advantage lasts.

**What you can safely tell Purchasing:** “In our vaults, over roughly the first ten years, Halvard and Marlowe transformers have failed at similar rates once load and vault type are allowed for. Our records do not yet reach 15 years for Halvard, and they do not show that the premium pays for itself.”

**For the new order,** have each network take units from both makers, assigned by rotation rather than by area. That will make the next comparison far cleaner. Look again at the end of 2031, when the large 2015 and 2016 Halvard groups will have reached 15 years.

#### Stephanie: use the new list, and send its first 250 units for 2027

**What went wrong.** Three things, the first by far the most serious.

- **The score learned from the wrong inspections.** When a unit fails, the shop scores it on the bench afterward, and the registry keeps that as its last score. Of the 2,226 failed units, 2,209 carry a shop score made after the failure. Corliss compared burnt-out units on the bench with working units in the field. The 0.88 mostly shows that the score can recognize a unit that has already failed.

- **Age was left out of the ranking.** The failure rate at age 50 is about five times the rate at age 10, yet about 200 units on the Corliss list are under 10 years old.

- **Some units will already be gone.** The reinforcement crews take 55 units on the Corliss list out this year.

**What replaces it.** Units ranked by their chance of failing in 2027 to 2031 if left in place, worked out from age, load, vault type and the last score given in the field. A field point raises the failure rate by about a quarter, not the more than threefold in the report.

| **How the 1,250 units are chosen** | **Failures prevented by end of 2031** | **Past test: how many of the 1,250 picked in January 2021 failed by the end of 2025** |
|------------------------------------|---------------------------------------|---------------------------------------------------------------------------------------|
| **New list**                       | **97**                                | **207**                                                                               |
| Oldest first (your fallback)       | 76                                    | 169                                                                                   |
| Corliss list                       | 57                                    | 149                                                                                   |

Only 576 of the 1,250 units are on both lists, and only 33 of the first 250. Your fallback is better than the Corliss list, but not as good as the new one.

**Before 1 September,** strike out any listed unit that has left service since 31 December 2025, where my records stop, and move the next one up. The workbook has 250 reserve units. Expect to need about 155 of them by 2031.

**Each summer from 2027,** have the list re-ranked with the newest field scores before the next year’s units go to the schedulers.

**Four units with a field score of 5 are not on the list:** NT27802, NT29349, NT24391 and NT39133. They are younger or lightly loaded, and the first two are in reserve. I would have crews look at all four.

**What to tell the board.** About one listed unit in six would have failed by the end of 2031 if left alone. Expect about 97 fewer failures, not 1,250 fewer.

#### Mark: your three comments

Thank you for these. The third led to a real correction.

**1. Use only the 2,226 that failed. Not adopted.** A unit that has run 40 years without failing tells us that failure by 40 is not certain. Leave those units out and every transformer appears to fail by its sixties. Corliss’s forecast redone that way gives 2,728 failures in five years. We had 688 in the last five. What the survivors need is the right starting date, which is the correction in Lori’s section.

**2. Replace anything past 31. Not adopted.** Your average is right: 31 years. But it describes only the units that failed, and 45% of those failed before 31. We have 3,747 units in service past that age, three times what the program can take, and about 11% of them should fail in 2027 to 2031. Age does matter, so it is in the new ranking. Picking 1,250 of those units in no particular order would prevent about 53 failures, not 97.

**3. Redo the forecast with cumulative incidence. Adopted in part.** You are right that pulled units are scrap, and right that the forecast and supplier sections should match. Two points settle it:

- **The forecast should not change to cumulative incidence.** That method builds in reinforcement removals continuing as before, and the program ends this year. It would move Corliss’s 533 to 523, further from the truth. Corliss’s method already stops counting a unit the day it is pulled. It is the supplier section that should change to match, and I have changed it.

- **The forecast did need to let units leave.** Corliss kept the 265 units due out this year in its forecast. They are now out, which lowers the figure by about 20. Relocation removals will go on, so I have allowed for those too.

#### What happens next

| **By**              | **Who**                                   | **What**                                                                                                    |
|---------------------|-------------------------------------------|-------------------------------------------------------------------------------------------------------------|
| 31 July             | Lori, Stephanie                           | Confirm the program starts in January 2027; enter 582 and 657                                               |
| 14 August           | George                                    | Recommend both suppliers; do not quote the 27%                                                              |
| 1 September         | Stephanie                                 | Check the first 250 units against the current registry and send them to the schedulers                      |
| Before January 2027 | Stephanie, with Alejandra Boyd (registry) | Create a new removal code for this program. Logged as R1 or R2, these removals would mislead the next study |

**Limits.** The records stop at 31 December 2025, and few units have been followed past age 60. The forecast assumes failure rates by age stay as they have been since 2008; I found no trend. New vaults are not counted; at the recent pace they would add about 4 failures.

## Corliss\_Review\_Workbook.xlsx

[Open the file](output/Corliss_Review_Workbook.xlsx) · Excel workbook, 4.0 MB

**Sheet: Guide**

| Review of the Corliss transformer life study: calculations behind the memo |   |   |
|---|---|---|
| Start here. Blue figures are inputs or results brought in from a statistical fit; black figures are live formulas; yellow cells are the figures quoted in the memo. |   |   |
| Sheets |   |   |
| Sheet | What it holds | For |
| Answers | The figures in the memo, linked to their working | Everyone |
| Replacement list | 1,250 units in order, 250 a year | Stephanie |
| Reserve list | The next 250, for when a listed unit fails first | Stephanie |
| Forecast | Expected failures, cost, bridge from 533, cross-check, test on past years | Lori |
| One in ten | The contingency number | Lori |
| Suppliers | Halvard against Marlowe | George |
| List comparison | New list against Corliss, oldest first and over 31 | Stephanie |
| Stewart comments | Figures behind the replies | Mark |
| Corliss check | Their figures reproduced | Reviewer |
| Life rates | Failure rate by age, counted both ways | Reviewer |
| Model | Rates and multipliers that drive everything | Reviewer |
| List calc | Failures prevented, unit by unit | Reviewer |
| Fleet | All 12,083 in-service units | Reviewer |
| Tally | Failures and unit-years from the registry | Reviewer |
| To follow the working |   |   |
| 1. Life rates shows the main fault in the forecast with simple division. Forecast part F repeats the forecast by hand, without the model. |   |   |
| 2. Model holds the fitted rates. Fleet applies them to every unit. Forecast adds up Fleet. |   |   |
| 3. List calc takes the top 1,500 units from Fleet and works out what replacing them prevents. That feeds back into Forecast part C. |   |   |
| 4. One in ten puts the spread around the forecast. |   |   |
| Assumptions |   |   |
| The Proactive Replacement Program runs as funded: 250 units a year, 2027 to 2031, spread evenly, taken from the new list. |   |   |
| The 265 band H units at Herald Square (M10) and Jamaica (Q06) all leave during 2026 and their vaults get larger units in band L or M, in the proportions seen in past reinforcement. No reinforcement after 2026. |   |   |
| Relocation and customer removals continue at the 2008 to 2025 rate, about 3 per 1,000 units a year. |   |   |
| A failed or relocated unit is replaced at once by a new unit in the same vault with the same load band, as the registry shows has always happened. |   |   |
| Failure rates by age stay as they were from 2008 to 2025. No trend was found. |   |   |
| Records stop at 31 December 2025. Failures since then are estimated, not counted. |   |   |
| Load band is treated as fixed for each unit (AD-207 says it seldom changes). |   |   |
| Figures marked blue and described as fitted, simulated or tested were worked out in Python from the registry and inspection files. The Model sheet gives the specification needed to repeat the fit. |   |   |

**Sheet: Answers**

| Answers by person |   |   |   |   |
|---|---|---|---|---|
| Every figure links to the sheet where it is worked out. |   |   |   |   |
| Person and question | Figure | Use | Report said | Where worked out |
| Lori Alvarado, capital plan |   |   |   |   |
|   | Expected failures 2027 to 2031, program running | 582 | 533 | Forecast, part D |
|   | One in ten number, program running | 657 | 601 | One in ten, part B |
|   | Expected cost | 124548000 | 114062000 | Forecast, part D |
|   | One in ten cost | 140598000 | 128614000 | Forecast, part D |
|   | Expected failures if the program did not run | 679 |   | Forecast, part D |
|   | One in ten number if the program did not run | 765 |   | One in ten, part B |
| George Rice, supplier |   |   |   |   |
|   | Halvard failure rate / Marlowe rate, same load and vault | 0.93 | 0.73 | Suppliers, part B (95% range 0.71 to 1.22) |
|   | Halvard failures recorded | 74 | 74 | Suppliers, part A |
|   | the same units at Marlowe rates | 82.1855 |   | Suppliers, part A |
|   | needed to clear one in four | 61.6391 |   | Suppliers, part A |
| Stephanie Carr, replacement list |   |   |   |   |
|   | List to use | 1,250 units | 1,250 units | Replacement list, with Reserve list |
|   | Failures prevented by the end of 2031 | 96.644 | 57 | List comparison, part A; List calc |
|   | Units on both lists | 576 |   | List comparison, part A |

**Sheet: Replacement list**

| Replacement list, 2027 to 2031: 1,250 units |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Replaces the Corliss list. Work down in rank order, 250 units a program year. Based on records to 31 December 2025: before release, take out any unit that has since left service and move the next one up. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rank | Program year | Unit ID | Vault ID | Network | Network name | Vault type | Load band | kVA | Maker | Installed | Age at 31 Dec 2025 | Last field score | Score date | Chance of failing 2027-31 if left | Corliss rank |
| 1 | 2027 | NT10995 | V-X03-08839 | X03 | Fordham | RD | H | 1000 | Ostrander | 1964-11-15 | 61.1253 | 3 | 2023-05-01 | 0.4003 | 351 |
| 2 | 2027 | NT12586 | V-M06-08297 | M06 | Cooper Square | RD | H | 500 | Ostrander | 1969-07-15 | 56.4627 | 4 | 2021-05-10 | 0.3649 | 15 |
| 3 | 2027 | NT14004 | V-M03-11404 | M03 | City Hall | RD | H | 2000 | Keystone Apparatus | 1972-11-15 | 53.1253 | 3 | 2022-01-10 | 0.3373 | 354 |
| 4 | 2027 | NT17436 | V-B07-05503 | B07 | Bay Ridge | BL | H | 1000 | Ostrander | 1983-04-01 | 42.7515 | 5 | 2025-10-10 | 0.3341 | 3 |
| 5 | 2027 | NT10364 | V-M01-03187 | M01 | Battery Park | SW | H | 2000 | Ostrander | 1962-02-15 | 63.8741 | 3 | 2023-12-15 | 0.3322 | 431 |
| 6 | 2027 | NT10410 | V-M11-05212 | M11 | Kips Bay | SW | H | 500 | Ostrander | 1962-11-15 | 63.1266 | 4 | 2025-11-12 | 0.3281 | 24 |
| 7 | 2027 | NT14741 | V-M18-06235 | M18 | Yorkville | RD | H | 500 | Keystone Apparatus | 1974-08-15 | 51.3785 | 3 | 2022-09-09 | 0.3255 | 355 |
| 8 | 2027 | NT14129 | V-M19-08001 | M19 | Lincoln Square | SW | M | 500 | Keystone Apparatus | 1972-12-15 | 53.0431 | 5 | 2021-11-25 | 0.325 | 4 |
| 9 | 2027 | NT10221 | V-M01-12400 | M01 | Battery Park | RD | H | 500 | Ostrander | 1961-09-15 | 64.293 | 2 | 2024-10-05 | 0.3211 | 2767 |
| 10 | 2027 | NT11000 | V-B07-13062 | B07 | Bay Ridge | SW | H | 1000 | Ostrander | 1964-10-15 | 61.2101 | 4 | 2023-08-02 | 0.3144 | 25 |
| 11 | 2027 | NT11088 | V-M06-01272 | M06 | Cooper Square | SW | H | 2000 | Keystone Apparatus | 1964-10-15 | 61.2101 | 3 | 2025-11-11 | 0.3127 | 432 |
| 12 | 2027 | NT11014 | V-B08-09067 | B08 | Crown Heights | SW | H | 1000 | Ostrander | 1965-02-15 | 60.8734 | 4 | 2025-05-15 | 0.3123 | 26 |
| 13 | 2027 | NT21772 | V-M22-08765 | M22 | Washington Heights | SW | H | 1000 | Keystone Apparatus | 1993-08-16 | 32.3751 | 5 | 2022-09-11 | 0.3108 | 1 |
| 14 | 2027 | NT11181 | V-B05-12285 | B05 | Gowanus | SW | H | 500 | Ostrander | 1965-05-15 | 60.6297 | 3 | 2025-02-21 | 0.3085 | 433 |
| 15 | 2027 | NT10689 | V-X05-10228 | X05 | Riverdale | RD | H | 500 | Ostrander | 1963-06-15 | 62.5462 | 2 | 2021-10-01 | 0.3084 | 2768 |
| 16 | 2027 | NT11299 | V-M18-05063 | M18 | Yorkville | SW | H | 500 | Ostrander | 1965-08-15 | 60.3778 | 3 | 2025-03-01 | 0.3071 | 435 |
| 17 | 2027 | NT15622 | V-Q07-09677 | Q07 | Rego Park | RD | H | 1000 | Keystone Apparatus | 1977-09-15 | 48.293 | 3 | 2024-12-22 | 0.3063 | 356 |
| 18 | 2027 | NT10691 | V-M07-10774 | M07 | Madison Square | RD | H | 500 | Ostrander | 1963-10-15 | 62.2122 | 2 | 2021-02-18 | 0.3063 | 2769 |
| 19 | 2027 | NT11269 | V-M07-03283 | M07 | Madison Square | SW | H | 1000 | Ostrander | 1966-01-15 | 59.9589 | 3 | 2023-12-16 | 0.3043 | 434 |
| 20 | 2027 | NT11436 | V-Q04-02989 | Q04 | Jackson Heights | SW | H | 1000 | Keystone Apparatus | 1966-04-15 | 59.7125 | 3 | 2023-08-09 | 0.3022 | 436 |
| 21 | 2027 | NT20196 | V-B06-08503 | B06 | Flatbush | RD | M | 500 | Ostrander | 1990-02-02 | 35.9097 | 5 | 2024-09-30 | 0.2983 | 2 |
| 22 | 2027 | NT11605 | V-M07-12326 | M07 | Madison Square | SW | H | 500 | Ostrander | 1966-12-15 | 59.0445 | 3 | 2021-05-11 | 0.2975 | 437 |
| 23 | 2027 | NT16355 | V-M13-05028 | M13 | Grand Central | RD | H | 1000 | Marlowe | 1980-04-19 | 45.7002 | 3 | 2021-11-23 | 0.2929 | 357 |
| 24 | 2027 | NT12015 | V-B09-05842 | B09 | Sheepshead Bay | SW | H | 1000 | Ostrander | 1967-11-15 | 58.1273 | 3 | 2024-08-15 | 0.2914 | 440 |
| 25 | 2027 | NT10067 | V-M02-07638 | M02 | Fulton | RD | M | 1000 | Keystone Apparatus | 1960-05-15 | 65.629 | 3 | 2024-04-13 | 0.2896 | 634 |
| 26 | 2027 | NT12290 | V-M02-02548 | M02 | Fulton | SW | H | 500 | Ostrander | 1968-08-15 | 57.3771 | 3 | 2022-11-23 | 0.2868 | 441 |
| 27 | 2027 | NT10168 | V-M03-02424 | M03 | City Hall | RD | M | 2000 | Keystone Apparatus | 1961-02-15 | 64.8734 | 4 | 2024-02-06 | 0.2866 | 55 |
| 28 | 2027 | NT11581 | V-M18-08743 | M18 | Yorkville | RD | H | 2000 | Ostrander | 1966-10-15 | 59.2115 | 2 | 2022-11-01 | 0.286 | 2770 |
| 29 | 2027 | NT16870 | V-Q03-07422 | Q03 | Sunnyside | RD | H | 2000 | Ostrander | 1981-10-02 | 44.2464 | 3 | 2024-05-01 | 0.286 | 358 |
| 30 | 2027 | NT17041 | V-X02-05334 | X02 | Concourse | RD | H | 1000 | Keystone Apparatus | 1982-01-19 | 43.948 | 3 | 2023-02-26 | 0.2851 | 360 |
| 31 | 2027 | NT10112 | V-B09-01105 | B09 | Sheepshead Bay | RD | M | 500 | Ostrander | 1961-02-15 | 64.8734 | 3 | 2021-01-01 | 0.285 | 635 |
| 32 | 2027 | NT12331 | V-M08-09178 | M08 | Chelsea | SW | H | 1000 | Ostrander | 1968-11-15 | 57.1253 | 3 | 2021-03-31 | 0.2848 | 442 |
| 33 | 2027 | NT11612 | V-B08-01233 | B08 | Crown Heights | RD | H | 2000 | Keystone Apparatus | 1967-02-15 | 58.8747 | 2 | 2021-05-31 | 0.284 | 2771 |
| 34 | 2027 | NT17162 | V-M20-10785 | M20 | Morningside | RD | H | 500 | Keystone Apparatus | 1982-06-11 | 43.5565 | 3 | 2022-02-28 | 0.2833 | 361 |
| 35 | 2027 | NT12491 | V-M16-07613 | M16 | Columbus Circle | SW | H | 2000 | Keystone Apparatus | 1969-03-15 | 56.7967 | 3 | 2025-02-08 | 0.2828 | 444 |
| 36 | 2027 | NT10192 | V-M17-06214 | M17 | Lenox Hill | RD | M | 1000 | Keystone Apparatus | 1961-09-15 | 64.293 | 3 | 2023-12-29 | 0.2811 | 636 |
| 37 | 2027 | NT11966 | V-B10-08200 | B10 | Bushwick | RD | H | 500 | Keystone Apparatus | 1967-10-15 | 58.2122 | 2 | 2024-08-19 | 0.2795 | 2772 |
| 38 | 2027 | NT17508 | V-X02-06249 | X02 | Concourse | RD | H | 1000 | Marlowe | 1983-04-06 | 42.7379 | 3 | 2023-02-01 | 0.2792 | 362 |
| 39 | 2027 | NT10358 | V-M01-11743 | M01 | Battery Park | RD | M | 1000 | Ostrander | 1962-03-15 | 63.7974 | 3 | 2024-11-03 | 0.2779 | 637 |
| 40 | 2027 | NT17527 | V-Q07-11488 | Q07 | Rego Park | RD | H | 2000 | Keystone Apparatus | 1983-08-11 | 42.3901 | 3 | 2022-04-23 | 0.2778 | 363 |
| 41 | 2027 | NT13156 | V-X02-10474 | X02 | Concourse | SW | H | 500 | Ostrander | 1970-08-15 | 55.3785 | 4 | 2024-08-21 | 0.2755 | 28 |
| 42 | 2027 | NT17875 | V-Q07-02572 | Q07 | Rego Park | RD | H | 500 | Keystone Apparatus | 1984-03-24 | 41.7714 | 3 | 2025-11-05 | 0.2749 | 364 |
| 43 | 2027 | NT12979 | V-Q04-03500 | Q04 | Jackson Heights | SW | H | 1000 | Keystone Apparatus | 1970-06-15 | 55.5455 | 3 | 2023-07-04 | 0.2745 | 446 |
| 44 | 2027 | NT13001 | V-M21-03627 | M21 | Harlem | SW | H | 500 | Keystone Apparatus | 1970-06-15 | 55.5455 | 3 | 2025-05-28 | 0.2745 | 447 |
| 45 | 2027 | NT13026 | V-M02-06899 | M02 | Fulton | SW | H | 2500 | Ostrander | 1970-07-15 | 55.4634 | 3 | 2020-12-05 | 0.2745 | 448 |
| 46 | 2027 | NT13027 | V-M05-03557 | M05 | Greenwich | SW | H | 500 | Keystone Apparatus | 1970-06-15 | 55.5455 | 3 | 2025-07-23 | 0.2745 | 449 |
| 47 | 2027 | NT10574 | V-M20-12693 | M20 | Morningside | RD | M | 2000 | Keystone Apparatus | 1962-12-15 | 63.0445 | 3 | 2024-06-26 | 0.2728 | 638 |
| 48 | 2027 | NT12364 | V-M13-01254 | M13 | Grand Central | RD | H | 500 | Ostrander | 1968-11-15 | 57.1253 | 2 | 2024-04-01 | 0.2724 | 2773 |
| 49 | 2027 | NT18041 | V-M03-05162 | M03 | City Hall | RD | H | 500 | Marlowe | 1984-10-30 | 41.1691 | 3 | 2022-09-23 | 0.272 | 365 |
| 50 | 2027 | NT10592 | V-Q06-02366 | Q06 | Jamaica | RD | M | 500 | Keystone Apparatus | 1963-03-15 | 62.7981 | 3 | 2022-08-04 | 0.2715 | 639 |
| 51 | 2027 | NT18142 | V-X02-01549 | X02 | Concourse | RD | H | 2000 | Marlowe | 1984-12-09 | 41.0595 | 3 | 2023-03-11 | 0.2714 | 366 |
| 52 | 2027 | NT13254 | V-X04-02066 | X04 | Hunts Point | SW | H | 2000 | Ostrander | 1971-02-15 | 54.8747 | 3 | 2020-12-06 | 0.2707 | 450 |
| 53 | 2027 | NT13425 | V-Q03-10916 | Q03 | Sunnyside | SW | H | 500 | Keystone Apparatus | 1971-03-15 | 54.7981 | 3 | 2021-10-09 | 0.2701 | 451 |
| 54 | 2027 | NT10679 | V-B10-07840 | B10 | Bushwick | RD | M | 500 | Ostrander | 1963-08-15 | 62.3792 | 3 | 2022-05-04 | 0.269 | 640 |
| 55 | 2027 | NT12549 | V-B10-05759 | B10 | Bushwick | RD | H | 1000 | Ostrander | 1969-06-15 | 56.5448 | 2 | 2021-12-08 | 0.2687 | 2774 |
| 56 | 2027 | NT10803 | V-M01-10622 | M01 | Battery Park | RD | M | 2500 | Keystone Apparatus | 1963-12-15 | 62.0452 | 3 | 2024-02-21 | 0.2665 | 643 |
| 57 | 2027 | NT17760 | V-M17-12573 | M17 | Lenox Hill | SW | M | 2000 | Ostrander | 1983-12-03 | 42.078 | 5 | 2024-08-01 | 0.2664 | 5 |

… (1,193 more rows in the original file)

**Sheet: Reserve list**

| Reserve list: the next 250 units, ranks 1,251 to 1,500 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Use in order when a listed unit fails or is removed before its turn. About 155 are expected to be needed by the end of 2031. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rank | Program year | Unit ID | Vault ID | Network | Network name | Vault type | Load band | kVA | Maker | Installed | Age at 31 Dec 2025 | Last field score | Score date | Chance of failing 2027-31 if left | Corliss rank |
| 1251 | Reserve | NT14907 | V-X04-11377 | X04 | Hunts Point | BL | M | 2000 | Ostrander | 1975-07-15 | 50.4641 | 4 | 2021-08-11 | 0.1205 | 222 |
| 1252 | Reserve | NT12628 | V-X05-01999 | X05 | Riverdale | SW | L | 2000 | Ostrander | 1969-07-15 | 56.4627 | 3 | 2025-05-05 | 0.1204 | 2211 |
| 1253 | Reserve | NT18244 | V-X04-04181 | X04 | Hunts Point | RD | M | 500 | Keystone Apparatus | 1985-07-12 | 40.4709 | 2 | 2021-12-31 | 0.1203 | 3449 |
| 1254 | Reserve | NT13521 | V-M14-10410 | M14 | Times Square | SW | M | 500 | Ostrander | 1971-06-15 | 54.5462 | 2 | 2024-02-25 | 0.1203 | 4259 |
| 1255 | Reserve | NT19018 | V-M19-07112 | M19 | Lincoln Square | SW | M | 1000 | Keystone Apparatus | 1987-07-20 | 38.4504 | 3 | 2025-07-22 | 0.1203 | 1216 |
| 1256 | Reserve | NT19056 | V-Q07-12055 | Q07 | Rego Park | SW | M | 2500 | Ostrander | 1987-06-16 | 38.5435 | 3 | 2021-02-13 | 0.1203 | 1217 |
| 1257 | Reserve | NT19148 | V-M02-07617 | M02 | Fulton | SW | M | 2500 | Ostrander | 1987-06-24 | 38.5216 | 3 | 2025-03-09 | 0.1203 | 1220 |
| 1258 | Reserve | NT17331 | V-M18-05717 | M18 | Yorkville | RD | L | 1000 | Keystone Apparatus | 1982-12-18 | 43.0363 | 3 | 2021-12-23 | 0.1203 | 1759 |
| 1259 | Reserve | NT22362 | V-M03-09186 | M03 | City Hall | RD | M | 2000 | Keystone Apparatus | 1994-12-09 | 31.0609 | 4 | 2022-11-15 | 0.1201 | 72 |
| 1260 | Reserve | NT22406 | V-M16-02012 | M16 | Columbus Circle | RD | M | 2000 | Marlowe | 1994-12-13 | 31.05 | 4 | 2025-10-06 | 0.1201 | 73 |
| 1261 | Reserve | NT17443 | V-Q04-08380 | Q04 | Jackson Heights | BL | H | 500 | Marlowe | 1982-12-30 | 43.0034 | 2 | 2020-12-06 | 0.1201 | 4055 |
| 1262 | Reserve | NT18275 | V-M01-08454 | M01 | Battery Park | RD | M | 500 | Keystone Apparatus | 1985-08-25 | 40.3504 | 2 | 2023-01-20 | 0.1201 | 3450 |
| 1263 | Reserve | NT18307 | V-M07-02070 | M07 | Madison Square | RD | M | 500 | Keystone Apparatus | 1985-08-16 | 40.3751 | 2 | 2024-06-24 | 0.1201 | 3452 |
| 1264 | Reserve | NT11939 | V-M11-01036 | M11 | Kips Bay | RD | L | 1000 | Ostrander | 1967-09-15 | 58.2943 | 2 | 2022-04-30 | 0.1201 | 5624 |
| 1265 | Reserve | NT10140 | V-M18-01943 | M18 | Yorkville | BL | L | 1000 | Keystone Apparatus | 1960-02-15 | 65.8754 | 4 | 2023-05-18 | 0.1201 | 320 |
| 1266 | Reserve | NT10279 | V-X02-10172 | X02 | Concourse | BL | M | 500 | Ostrander | 1961-10-15 | 64.2108 | 2 | 2025-03-12 | 0.1201 | 6053 |
| 1267 | Reserve | NT17370 | V-X05-08433 | X05 | Riverdale | RD | L | 1000 | Keystone Apparatus | 1983-02-19 | 42.8638 | 3 | 2021-11-15 | 0.1201 | 1760 |
| 1268 | Reserve | NT19058 | V-M03-09390 | M03 | City Hall | SW | M | 2000 | Keystone Apparatus | 1987-07-25 | 38.4367 | 3 | 2023-04-02 | 0.12 | 1218 |
| 1269 | Reserve | NT10059 | V-M17-03102 | M17 | Lenox Hill | BL | L | 1000 | Ostrander | 1959-11-15 | 66.1273 | 3 | 2025-04-16 | 0.1199 | 2619 |
| 1270 | Reserve | NT24529 | V-M16-06470 | M16 | Columbus Circle | SW | H | 1000 | Keystone Apparatus | 1999-02-05 | 26.9021 | 3 | 2024-01-15 | 0.1199 | 539 |
| 1271 | Reserve | NT15913 | V-X05-09373 | X05 | Riverdale | RD | M | 500 | Marlowe | 1978-11-15 | 47.1266 | 1 | 2021-10-05 | 0.1198 | 8197 |
| 1272 | Reserve | NT14838 | V-M03-06819 | M03 | City Hall | BL | M | 2000 | Ostrander | 1975-07-15 | 50.4641 | 3 | 2022-06-15 | 0.1197 | 1962 |
| 1273 | Reserve | NT12761 | V-B06-08560 | B06 | Flatbush | SW | L | 1000 | Ostrander | 1969-12-15 | 56.0438 | 4 | 2023-02-25 | 0.1197 | 257 |
| 1274 | Reserve | NT11577 | V-M05-08717 | M05 | Greenwich | SW | M | 1000 | Ostrander | 1966-09-15 | 59.2936 | 1 | 2022-10-23 | 0.1197 | 8768 |
| 1275 | Reserve | NT18289 | V-B04-06958 | B04 | Prospect Park | RD | M | 1000 | Ostrander | 1985-10-06 | 40.2355 | 2 | 2025-06-17 | 0.1195 | 3451 |
| 1276 | Reserve | NT12783 | V-B07-06124 | B07 | Bay Ridge | SW | L | 2000 | Keystone Apparatus | 1969-10-15 | 56.2108 | 3 | 2023-05-02 | 0.1195 | 2212 |
| 1277 | Reserve | NT13568 | V-M07-04079 | M07 | Madison Square | SW | M | 2000 | Keystone Apparatus | 1971-10-15 | 54.2122 | 2 | 2025-04-04 | 0.1194 | 4260 |
| 1278 | Reserve | NT13709 | V-Q06-06257 | Q06 | Jamaica | SW | M | 500 | Ostrander | 1971-10-15 | 54.2122 | 2 | 2022-03-15 | 0.1194 | 4263 |
| 1279 | Reserve | NT11597 | V-Q06-11114 | Q06 | Jamaica | SW | M | 2000 | Keystone Apparatus | 1966-10-15 | 59.2115 | 1 | 2024-02-18 | 0.1194 | 8770 |
| 1280 | Reserve | NT19439 | V-X03-10821 | X03 | Fordham | SW | H | 2000 | Keystone Apparatus | 1988-06-24 | 37.5195 | 1 | 2023-04-29 | 0.1193 | 7934 |
| 1281 | Reserve | NT19180 | V-M17-04546 | M17 | Lenox Hill | SW | M | 500 | Ostrander | 1988-01-08 | 37.9795 | 4 | 2021-11-30 | 0.1193 | 128 |
| 1282 | Reserve | NT19182 | V-M18-01564 | M18 | Yorkville | SW | M | 1000 | Ostrander | 1987-10-28 | 38.1766 | 3 | 2025-03-11 | 0.1193 | 1221 |
| 1283 | Reserve | NT18514 | V-X05-08186 | X05 | Riverdale | RD | M | 500 | Keystone Apparatus | 1985-12-08 | 40.063 | 2 | 2022-01-14 | 0.1193 | 3454 |
| 1284 | Reserve | NT23983 | V-B06-11613 | B06 | Flatbush | RD | H | 2000 | Marlowe | 1998-02-05 | 27.9014 | 2 | 2021-07-01 | 0.1192 | 2841 |
| 1285 | Reserve | NT12062 | V-M21-09999 | M21 | Harlem | RD | L | 2000 | Keystone Apparatus | 1967-12-15 | 58.0452 | 2 | 2022-01-21 | 0.1191 | 5625 |
| 1286 | Reserve | NT10398 | V-M22-10953 | M22 | Washington Heights | BL | M | 2500 | Ostrander | 1962-02-15 | 63.8741 | 2 | 2025-02-13 | 0.1191 | 6054 |
| 1287 | Reserve | NT20970 | V-M04-10653 | M04 | Canal | SW | H | 2000 | Ostrander | 1991-12-13 | 34.0507 | 2 | 2025-01-20 | 0.1191 | 3064 |
| 1288 | Reserve | NT21014 | V-B09-09630 | B09 | Sheepshead Bay | SW | H | 1000 | Keystone Apparatus | 1991-12-04 | 34.0753 | 2 | 2021-02-09 | 0.1191 | 3065 |
| 1289 | Reserve | NT15975 | V-M10-04874 | M10 | Herald Square | RD | M | 1000 | Ostrander | 1979-03-15 | 46.7981 | 1 | 2023-05-11 | 0.1191 | 8198 |
| 1290 | Reserve | NT11593 | V-M18-03049 | M18 | Yorkville | SW | M | 500 | Ostrander | 1966-11-15 | 59.1266 | 1 | 2024-09-13 | 0.119 | 8769 |
| 1291 | Reserve | NT18465 | V-B07-03869 | B07 | Bay Ridge | RD | M | 500 | Keystone Apparatus | 1985-12-25 | 40.0164 | 2 | 2024-07-09 | 0.119 | 3453 |
| 1292 | Reserve | NT19203 | V-M18-12825 | M18 | Yorkville | SW | M | 500 | Ostrander | 1987-11-10 | 38.141 | 3 | 2021-10-29 | 0.1189 | 1222 |
| 1293 | Reserve | NT12105 | V-B08-12396 | B08 | Crown Heights | RD | L | 1000 | Ostrander | 1968-02-15 | 57.8754 | 2 | 2024-01-06 | 0.1188 | 5626 |
| 1294 | Reserve | NT10430 | V-M02-08848 | M02 | Fulton | BL | M | 2000 | Keystone Apparatus | 1962-03-15 | 63.7974 | 2 | 2021-10-13 | 0.1188 | 6055 |
| 1295 | Reserve | NT17605 | V-M22-05946 | M22 | Washington Heights | RD | L | 1000 | Marlowe | 1983-09-06 | 42.319 | 3 | 2023-05-13 | 0.1187 | 1761 |
| 1296 | Reserve | NT24819 | V-Q04-01078 | Q04 | Jackson Heights | SW | H | 1000 | Marlowe | 1999-07-09 | 26.4805 | 4 | 2025-07-25 | 0.1187 | 43 |
| 1297 | Reserve | NT16180 | V-M21-11184 | M21 | Harlem | RD | M | 2000 | Ostrander | 1979-05-15 | 46.6311 | 1 | 2024-03-06 | 0.1187 | 8200 |
| 1298 | Reserve | NT23980 | V-M12-05747 | M12 | Turtle Bay | RD | H | 500 | Keystone Apparatus | 1998-02-27 | 27.8412 | 2 | 2023-05-31 | 0.1187 | 2840 |
| 1299 | Reserve | NT12876 | V-M01-10819 | M01 | Battery Park | SW | L | 1000 | Keystone Apparatus | 1970-02-15 | 55.8741 | 3 | 2023-12-09 | 0.1186 | 2213 |
| 1300 | Reserve | NT21023 | V-M08-03550 | M08 | Chelsea | SW | H | 1000 | Ostrander | 1992-01-12 | 33.9685 | 2 | 2021-05-15 | 0.1186 | 3066 |
| 1301 | Reserve | NT13694 | V-M01-02915 | M01 | Battery Park | SW | M | 500 | Ostrander | 1972-02-15 | 53.8754 | 2 | 2024-02-27 | 0.1185 | 4261 |
| 1302 | Reserve | NT17714 | V-M18-03937 | M18 | Yorkville | RD | L | 500 | Ostrander | 1983-10-13 | 42.2177 | 3 | 2024-08-30 | 0.1185 | 1762 |
| 1303 | Reserve | NT13018 | V-B04-05952 | B04 | Prospect Park | SW | L | 1000 | Ostrander | 1970-05-15 | 55.6304 | 4 | 2024-03-20 | 0.1185 | 258 |
| 1304 | Reserve | NT16116 | V-X04-07500 | X04 | Hunts Point | RD | M | 1000 | Marlowe | 1979-06-15 | 46.5462 | 1 | 2025-06-14 | 0.1184 | 8199 |
| 1305 | Reserve | NT12926 | V-M03-07443 | M03 | City Hall | SW | L | 500 | Keystone Apparatus | 1970-03-15 | 55.7974 | 3 | 2022-01-10 | 0.1183 | 2215 |
| 1306 | Reserve | NT12126 | V-B06-03863 | B06 | Flatbush | RD | L | 1000 | Ostrander | 1968-04-15 | 57.7112 | 2 | 2024-02-12 | 0.1182 | 5627 |
| 1307 | Reserve | NT13706 | V-B04-11637 | B04 | Prospect Park | SW | M | 500 | Ostrander | 1972-03-15 | 53.796 | 2 | 2022-08-20 | 0.1182 | 4262 |

… (193 more rows in the original file)

**Sheet: Forecast**

| Failure forecast, 2027 to 2031 (Lori Alvarado) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Existing units, plus the units that replace them, less the failures the Proactive Replacement Program prevents. |   |   |   |   |   |   |   |
| A. Units in service today |   |   |   |   |   |   |   |
|   | 2026 | 2027 | 2028 | 2029 | 2030 | 2031 | 2027 to 2031 |
| Expected in service, 1 January | 12083 | 11651.7 | 11485.4 | 11319.1 | 11152.6 | 10985.6 |   |
| 1 January of the next year | 11651.7 | 11485.4 | 11319.1 | 11152.6 | 10985.6 | 10818.1 |   |
| Due out under the last reinforcement tranche | 265 | 0 | 0 | 0 | 0 | 0 |   |
| Leave for relocation or customer work (R2) | 37.4624 | 36.9315 | 36.4007 | 35.8694 | 35.3371 | 34.8033 | 179.342 |
| Fail in service (F): everything else that leaves | 128.867 | 129.307 | 129.914 | 130.684 | 131.608 | 132.671 | 654.183 |
| B. Failures among the units that replace them |   |   |   |   |   |   |   |
|   | 2026 | 2027 | 2028 | 2029 | 2030 | 2031 | 2027 to 2031 |
| New units put in that year, weighted by risk multiplier | 534.51 | 222.294 | 221.971 | 221.87 | 221.981 | 222.28 |   |
| Failures of units put in during 2026 | 1.3316 | 2.5652 | 2.4399 | 2.3216 | 2.2133 | 2.1181 | 11.658 |
| Failures of units put in during 2027 |   | 0.5538 | 1.0668 | 1.0147 | 0.9655 | 0.9205 | 4.5213 |
| Failures of units put in during 2028 |   |   | 0.553 | 1.0653 | 1.0132 | 0.9641 | 3.5956 |
| Failures of units put in during 2029 |   |   |   | 0.5527 | 1.0648 | 1.0128 | 2.6303 |
| Failures of units put in during 2030 |   |   |   |   | 0.553 | 1.0653 | 1.6183 |
| Failures of units put in during 2031 |   |   |   |   |   | 0.5538 | 0.5538 |
| Failures of replacement units | 1.3316 | 3.119 | 4.0597 | 4.9543 | 5.8098 | 6.6345 | 24.5774 |
| C. The expected number |   |   |   |   |   |   |   |
|   | 2026 | 2027 | 2028 | 2029 | 2030 | 2031 | 2027 to 2031 |
| Failures if the Proactive Replacement Program did not run | 130.198 | 132.426 | 133.973 | 135.638 | 137.418 | 139.306 | 678.76 |
| Prevented by the program, using the new list (List calc) |   | 5.6464 | 13.7394 | 20.2259 | 25.9645 | 31.0677 | 96.644 |
| Expected failures with the program running |   | 126.779 | 120.234 | 115.412 | 111.453 | 108.238 | 582.116 |
| D. What goes in the plan |   |   |   |   |   |   |   |
|   | Expected failures | One in ten number | Expected cost | One in ten cost |   |   |   |
| Use this: with the program, as funded on 17 June 2026 | 582 | 657 | 124548000 | 140598000 |   |   |   |
| If the program did not run | 679 | 765 | 145306000 | 163710000 |   |   |   |
| Corliss report (533, and 601 read as the one in ten number) | 533 | 601 | 114062000 | 128614000 |   |   |   |
| Fallback: 2021 to 2025 carried forward | 688 | none | 147232000 |   |   |   |   |
| Fallback less recommended | 106 |   | 22684000 |   |   |   |   |
| Recommended less Corliss | 49 | 56 | 10486000 | 11984000 |   |   |   |
| E. From 533 to the new number, one correction at a time |   |   |   |   |   |   |   |
| Step | Five-year failures | Change |   |   |   |   |   |
| Corliss, as published (reproduced here as 532.9) | 532.9 |   |   |   |   |   |   |
| Count each unit only from 1 January 2008, when failures began to be recorded (same curve method) | 737.4 | 204.5 |   |   |   |   |   |
| Use separate rates for load band, vault type and field score, because reinforcement took band H units only | 700.918 | -36.4824 |   |   |   |   |   |
| Take out the 265 units leaving in 2026, other losses in 2026, and relocation removals | 654.183 | -46.7346 |   |   |   |   |   |
| Add failures among the replacement units | 678.76 | 24.5774 |   |   |   |   |   |
| Take off what the Proactive Replacement Program prevents | 582.116 | -96.644 |   |   |   |   |   |
| F. Rough check from raw rates, no model: units due to stay x five years x observed rate at their age in mid-2029 |   |   |   |   |   |   |   |
| Age band in mid-2029 | Units L | Units M | Units H | Rate L, per 100 a year | Rate M | Rate H | Failures in 5 years |
| 0 to 5 | 126 | 195 | 87 | 0.3163 | 0.5426 | 0.8658 | 11.0497 |
| 5 to 10 | 401 | 863 | 199 | 0.2719 | 0.5344 | 0.7894 | 36.3665 |
| 10 to 15 | 589 | 1779 | 235 | 0.2329 | 0.5331 | 0.9361 | 65.2763 |
| 15 to 20 | 279 | 430 | 140 | 0.3819 | 0.734 | 1.1641 | 29.2558 |
| 20 to 25 | 392 | 448 | 156 | 0.492 | 0.7803 | 1.5621 | 39.3064 |
| 25 to 30 | 399 | 478 | 150 | 0.6547 | 1.021 | 2.2645 | 54.4471 |
| 30 to 35 | 321 | 434 | 118 | 0.8524 | 1.1323 | 1.9547 | 49.7836 |
| 35 to 40 | 311 | 334 | 108 | 1.2821 | 1.65 | 3.3579 | 65.624 |
| 40 to 45 | 255 | 279 | 77 | 1.2108 | 2.2545 | 2.927 | 58.1571 |
| 45 to 50 | 224 | 249 | 67 | 1.7327 | 2.219 | 3.321 | 58.1577 |
| 50 to 55 | 178 | 200 | 39 | 1.9876 | 2.9769 | 4.194 | 55.6372 |
| 55 to 60 | 259 | 252 | 55 | 2.4577 | 2.2324 | 5.5556 | 75.2338 |
| 60 and over (pooled) | 331 | 312 | 69 | 2.674 | 3.9147 | 2.684 | 114.584 |
| Units due to stay, and failures | 4065 | 6253 | 1500 |   |   |   | 712.879 |
| Plus the 265 vaults refitted in 2026, at the youngest rate for band M | 7.1898 |   |   |   |   |   |   |
| Rough total. Compare with the model figure without the program (H25) | 720.069 | 678.76 |   |   |   |   |   |
| The rough figure runs a little high because it treats each vault as holding its present, aging unit for the full five years, when some will have been renewed. |   |   |   |   |   |   |   |
| G. Does the method work on years we have already seen? |   |   |   |   |   |   |   |

… (18 more rows in the original file)

**Sheet: One in ten**

| The number with a one in ten chance of being exceeded (Lori Alvarado) |   |   |   |   |   |
|---|---|---|---|---|---|
| Good and bad years matter more than anything else here. |   |   |   |   |   |
| A. Good and bad years |   |   |   |   |   |
| Year | Failures recorded | Failures the model expected | Recorded / expected | (Recorded - expected) squared | Expected squared |
| 2008 | 90 | 103.882 | 0.8664 | 192.703 | 10791.4 |
| 2009 | 90 | 106.762 | 0.843 | 280.961 | 11398.1 |
| 2010 | 140 | 110.01 | 1.2726 | 899.409 | 12102.2 |
| 2011 | 140 | 112.929 | 1.2397 | 732.842 | 12752.9 |
| 2012 | 130 | 117.076 | 1.1104 | 167.024 | 13706.8 |
| 2013 | 140 | 121.891 | 1.1486 | 327.921 | 14857.5 |
| 2014 | 88 | 126.179 | 0.6974 | 1457.63 | 15921.1 |
| 2015 | 128 | 130.129 | 0.9836 | 4.5309 | 16933.4 |
| 2016 | 143 | 130.77 | 1.0935 | 149.56 | 17100.9 |
| 2017 | 92 | 129.15 | 0.7124 | 1380.11 | 16679.7 |
| 2018 | 142 | 128.325 | 1.1066 | 187.003 | 16467.3 |
| 2019 | 114 | 127.807 | 0.892 | 190.644 | 16334.7 |
| 2020 | 101 | 128.488 | 0.7861 | 755.6 | 16509.2 |
| 2021 | 127 | 128.584 | 0.9877 | 2.5106 | 16534 |
| 2022 | 150 | 129.21 | 1.1609 | 432.221 | 16695.2 |
| 2023 | 102 | 130.168 | 0.7836 | 793.434 | 16943.7 |
| 2024 | 138 | 132.058 | 1.045 | 35.3108 | 17439.2 |
| 2025 | 171 | 132.749 | 1.2881 | 1463.1 | 17622.4 |
| Total | 2226 | 2226.17 | 0.9999 | 9452.53 | 276790 |
| Spread compared with pure chance (1.0 = chance alone) | 4.4861 |   |   |   |   |
| Year-to-year swing beyond chance, as a share of the average | 0.1677 |   |   |   |   |
| B. The number for five years together |   |   |   |   |   |
|   | With the program | Without the program |   |   |   |
| Expected failures | 582.116 | 678.76 |   |   |   |
| Luck of the draw: square root of the expected number | 24.1271 | 26.053 |   |   |   |
| Good and bad years: swing averaged over five years | 43.6522 | 50.8994 |   |   |   |
| Average level rests on only 18 years | 23.0679 | 26.8977 |   |   |   |
| Uncertainty in the fitted rates (simulated: 3.3% of the total) | 19.2564 | 22.4534 |   |   |   |
| All four together (root of the sum of squares) | 58.2286 | 67.0608 |   |   |   |
| Multiplier for a one in ten chance of going over | 1.2816 | 1.2816 |   |   |   |
| Expected + multiplier x spread | 656.739 | 764.702 |   |   |   |
| One in ten number | 657 | 765 |   |   |   |
| Check: 400,000 simulated five-year periods | 658 | 766 |   |   |   |
| Chance of going over 601 | 0.3696 | 0.8754 |   |   |   |
| Why 601 does not do this job: Corliss's 476 to 601 says how well the average is known. It leaves out the luck of the draw and the good and bad years, and it sits around a starting figure that is too low. Failures cluster in June to September (1,301 of 2,226), so one hot summer can move every … |   |   |   |   |   |

**Sheet: Suppliers**

| Halvard against Marlowe (George Rice) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Units installed since 1 January 2008, the same 7,364 units Corliss used. |   |   |   |   |   |   |
| A. The answer: same age, load band and vault type |   |   |   |   |   |   |
| Age, load band, vault type | Marlowe unit-years | Marlowe failures | Marlowe rate per 100 | Halvard unit-years | Halvard failures | Halvard failures at Marlowe rate |
| 0 to 3 years, L, sidewalk | 1824.67 | 9 | 0.4932 | 425.276 | 0 | 2.0976 |
| 0 to 3 years, L, roadway | 1115.47 | 8 | 0.7172 | 186.101 | 0 | 1.3347 |
| 0 to 3 years, L, building | 526.401 | 0 | 0 | 107.736 | 0 | 0 |
| 0 to 3 years, M, sidewalk | 4307.76 | 29 | 0.6732 | 1250.54 | 10 | 8.4187 |
| 0 to 3 years, M, roadway | 2148.12 | 21 | 0.9776 | 659.732 | 2 | 6.4495 |
| 0 to 3 years, M, building | 1271.2 | 6 | 0.472 | 364.476 | 0 | 1.7203 |
| 0 to 3 years, H, sidewalk | 1714.53 | 18 | 1.0498 | 1567.88 | 13 | 16.4603 |
| 0 to 3 years, H, roadway | 954.156 | 9 | 0.9432 | 747.062 | 6 | 7.0466 |
| 0 to 3 years, H, building | 439.338 | 9 | 2.0485 | 437.627 | 2 | 8.9649 |
| 3 to 5 years, L, sidewalk | 1021.35 | 1 | 0.0979 | 246.96 | 1 | 0.2418 |
| 3 to 5 years, L, roadway | 635.596 | 4 | 0.6293 | 108.905 | 0 | 0.6854 |
| 3 to 5 years, L, building | 309.786 | 0 | 0 | 68 | 0 | 0 |
| 3 to 5 years, M, sidewalk | 2457.07 | 11 | 0.4477 | 759.949 | 4 | 3.4022 |
| 3 to 5 years, M, roadway | 1224.69 | 3 | 0.245 | 411.12 | 1 | 1.0071 |
| 3 to 5 years, M, building | 729.47 | 1 | 0.1371 | 229.688 | 0 | 0.3149 |
| 3 to 5 years, H, sidewalk | 896.322 | 5 | 0.5578 | 511.322 | 5 | 2.8523 |
| 3 to 5 years, H, roadway | 477.689 | 6 | 1.256 | 236.25 | 1 | 2.9674 |
| 3 to 5 years, H, building | 228.802 | 0 | 0 | 139.988 | 2 | 0 |
| 5 to 8 years, L, sidewalk | 1191.34 | 0 | 0 | 317.859 | 2 | 0 |
| 5 to 8 years, L, roadway | 733.673 | 2 | 0.2726 | 143.19 | 1 | 0.3903 |
| 5 to 8 years, L, building | 373.488 | 0 | 0 | 89.8987 | 0 | 0 |
| 5 to 8 years, M, sidewalk | 2828.41 | 8 | 0.2828 | 992.817 | 5 | 2.8081 |
| 5 to 8 years, M, roadway | 1391.46 | 10 | 0.7187 | 527.943 | 4 | 3.7942 |
| 5 to 8 years, M, building | 853.938 | 2 | 0.2342 | 318.619 | 0 | 0.7462 |
| 5 to 8 years, H, sidewalk | 937.914 | 7 | 0.7463 | 220.932 | 2 | 1.6489 |
| 5 to 8 years, H, roadway | 505.414 | 3 | 0.5936 | 98.4949 | 2 | 0.5846 |
| 5 to 8 years, H, building | 255.903 | 1 | 0.3908 | 65.3313 | 0 | 0.2553 |
| 8 and over years, L, sidewalk | 1314.73 | 4 | 0.3042 | 198.85 | 0 | 0.605 |
| 8 and over years, L, roadway | 782.779 | 3 | 0.3832 | 79.8138 | 3 | 0.3059 |
| 8 and over years, L, building | 428.389 | 0 | 0 | 65.6454 | 0 | 0 |
| 8 and over years, M, sidewalk | 2242.61 | 14 | 0.6243 | 510.79 | 4 | 3.1887 |
| 8 and over years, M, roadway | 1151.1 | 9 | 0.7819 | 272.353 | 2 | 2.1294 |
| 8 and over years, M, building | 691.389 | 4 | 0.5785 | 175.693 | 0 | 1.0165 |
| 8 and over years, H, sidewalk | 956.827 | 4 | 0.418 | 68.2327 | 1 | 0.2852 |
| 8 and over years, H, roadway | 527.584 | 6 | 1.1373 | 40.7365 | 1 | 0.4633 |
| 8 and over years, H, building | 306.144 | 0 | 0 | 39.6934 | 0 | 0 |
| Total | 39755.5 | 217 |   | 12685.5 | 74 | 82.1855 |
| Failures needed for "at least one in four avoided" (75% of the Marlowe figure) |   |   |   |   |   | 61.6391 |
| Halvard failures / Marlowe-rate figure (simple version of the 0.93 in part B, which uses finer ages) |   |   |   |   |   | 0.9004 |
| B. Two hazard ratios from the same records, Halvard against Marlowe |   |   |   |   |   |   |
| Method | Hazard ratio | 95% low | 95% high | p | What it answers |   |
| Fine-Gray, as Corliss ran it (reproduced) | 0.73 | 0.555 | 0.96 | 0.024 | Share of units that fail before being removed for anything else |   |
| Cause-specific Cox: the one George needs | 0.93 | 0.71 | 1.219 | 0.6 | How often a unit fails while it is in the vault |   |
| same, only units in bands L and M (none were ever reinforced) | 0.95 | 0.664 | 1.358 | 0.78 | Check: no reinforcement in this group |   |
| same, only units installed since May 2012 | 0.998 | 0.749 | 1.329 | 0.99 | Check: both makers bought over the same years |   |
| same, comparing within each network | 1.133 | 0.801 | 1.602 | 0.48 | Check: most Halvards are in five networks |   |
| All models adjust for load band and vault type. Maker and time under watch differ for one main reason: 901 of 2,112 Halvard units (43%) were pulled for reinforcement, against 401 of 5,252 Marlowe units (8%). The Fine-Gray method keeps a pulled unit in the count as one that did not fail. That is … |   |   |   |   |   |   |
| C. The gap does not hold steady with age |   |   |   |   |   |   |
| Period in service | Halvard failures | Halvard at Marlowe rate | Hazard ratio | 95% low | 95% high | p |
| First 3 years | 33 | 52.4927 | 0.633 | 0.426 | 0.941 | 0.024 |
| After 3 years | 41 | 29.6928 | 1.386 | 0.958 | 2.006 | 0.083 |
| A test for a steady change with age gives p = 0.009 (p = 0.02 on a log scale). The three-year cut was chosen after looking at the data; cuts at 2, 4 and 5 years show the same pattern. Read it as a warning that the early advantage does not last, not as proof that Halvard is worse later. |   |   |   |   |   |   |
| D. How far the records reach |   |   |   |   |   |   |
| Age reached | Halvard units followed to this age | Marlowe units followed to this age | Halvard failed by this age | Marlowe failed by this age |   |   |
| 5 | 1133 | 3676 | 0.0272 | 0.0299 |   |   |
| 10 | 284 | 1451 | 0.0545 | 0.053 |   |   |

… (4 more rows in the original file)

**Sheet: List comparison**

| How much the choice of list matters (Stephanie Carr) |   |   |   |   |
|---|---|---|---|---|
| The same 1,250 replacements, spent four ways. |   |   |   |   |
| A. Looking ahead: what 1,250 replacements would prevent by the end of 2031 |   |   |   |   |
|   | New list | Corliss list | Oldest first | Any unit over 31, in no order |
| Failures prevented (simulated, failed units skipped) | 97 | 57 | 76 | 53 |
| Failures prevented (live, from List calc) | 96.644 |   |   |   |
| Average chance of failing 2027-31, first 1,250 units | 0.1668 | 0.126 | 0.1382 | 0.1102 |
| first 250 units | 0.2389 | 0.1182 |   |   |
| whole fleet, for comparison | 0.058 |   |   |   |
| Units already due out in 2026 (Herald Square and Jamaica, band H) | 0 | 55 |   |   |
| Units under 10 years old at 1 January 2026 | 0 | 205 |   |   |
| Units on both the new list and the Corliss list | 576 |   |   |   |
| in the first 250 of both | 33 |   |   |   |
| Listed units expected to fail if all 1,250 were left alone | 208.523 | 157.463 |   |   |
| B. Looking back: how many of the 1,250 named units really did fail in the next five years |   |   |   |   |
| List drawn up on 1 January, using only records then on file | New method | Corliss score | Oldest first | 1,250 at random |
| 2021 (654 failures in the fleet, 2021 to 2025) | 207 | 149 | 169 | 71 |
| 2016 (552 failures in the fleet, 2016 to 2020) | 180 | 128 | 153 | 70 |
| Units removed for reinforcement inside each five-year window are left out of every list. The Corliss column uses its published weights, which were fitted on later records, so this test flatters it. |   |   |   |   |
| C. Why the 0.88 is not what it seems |   |   |   |   |
|   | Failed (F) | In service |   |   |
| Units with a last score on file in the registry | 2226 | 11332 |   |   |
| of those, scored in the shop after they came out | 2209 | 0 |   |   |
| last score is 4 or 5 | 1955 | 350 |   |   |
| share with last score 4 or 5 | 0.8783 | 0.0309 |   |   |
| Units with a field score before they came out | 1841 | 11332 |   |   |
| last FIELD score is 4 or 5 | 94 | 350 |   |   |
| share with last field score 4 or 5 | 0.0511 | 0.0309 |   |   |
| Average score of the 1,824 failed units that have both: field, then shop | 2.19 | 4.39 |   |   |
| The shop scores a burnt-out unit as it arrives. Corliss set those scores for failed units against field scores for survivors, so its score mostly recognizes units that have already failed. |   |   |   |   |
| Effect on failure rate | Corliss | Field scores only |   |   |
| Each extra condition point multiplies the rate by | 3.37 | 1.26 |   |   |
| How well the score ranked units that failed in 2021-25 above those that did not (1.0 perfect, 0.5 a coin toss) | 0.6185 | 0.7232 |   |   |
| Failure rate at age 50 as a multiple of the rate at age 10 | not in score | 5.114 |   |   |

**Sheet: Stewart comments**

| Figures behind the replies to Mark Stewart |   |   |
|---|---|---|
| Comment and figure | Value | Where from |
| 1. "Use the 2,226 that failed" |   |   |
| Forecast for 2027 to 2031 if the life curve uses failed units only | 2728 | Same steps as Corliss section 3.2, failed units only |
| Failures actually recorded in 2021 to 2025 | 688 | Registry |
| New forecast, without the program | 678.76 | Forecast |
| 2. "Anything past 31 is on borrowed time" |   |   |
| Average age at failure, code F | 31.46 | Registry. Mark is right on the arithmetic |
| Share of recorded failures that came before age 31 | 0.451 | Registry |
| In-service units over 31 at 31 December 2025 | 3747 | Registry |
| Their average chance of failing in 2027 to 2031 | 0.1102 | Fleet |
| Units over 31 on 1 January 2021 | 3385 | Registry (excludes R1 removals in the window) |
| of those, failed by the end of 2025 | 374 | Registry |
| share | 0.1105 |   |
| 3. "Redo the forecast with cumulative incidence" |   |   |
| Corliss forecast, Kaplan-Meier as published | 532.9 | Reproduced |
| same records and dates, cumulative incidence in place of Kaplan-Meier | 522.7 | Aalen-Johansen, R1 and R2 competing |
| Kaplan-Meier with units counted from 2008 | 737.4 | Curve for all units together |
| same, cumulative incidence | 716.8 | Aalen-Johansen, R1 and R2 competing |
| Effect of taking the 265 reinforcement units out of the fleet (net of failures in the units that replace them) | -19.7396 | Forecast, part H |
| Cumulative incidence answers: what share of units will end in failure if every other way out, reinforcement included, goes on as before? Reinforcement stops in 2026 (NRP-118), so building it into 2027 to 2031 lowers the forecast for a program that will not be there. The right treatment is to end a … |   |   |

**Sheet: Corliss check**

| Can Corliss's own figures be reproduced? |   |   |   |
|---|---|---|---|
| Yes. The arithmetic in the report is sound; the problems are in the methods chosen. |   |   |   |
| Figure | Corliss | Reproduced | Comment |
| Units; failures; R1; R2 | 17,501; 2,226; 2,544; 648 | 17,501; 2,226; 2,544; 648 | Agrees |
| Unit-years (Appendix A) | 407358 | 407358 | 204,376 of these fall before 1 January 2008 |
| Failed by age 40, Kaplan-Meier | 0.175 | 0.175 | 31.6% once units are counted from 2008 |
| Failed by age 60, Kaplan-Meier | 0.482 | 0.482 | 57.9% once units are counted from 2008 |
| Forecast 2027 to 2031 | 533 | 532.9 | Method not suitable |
| 95% interval for the forecast | 476 to 601 | 479 to 602 | 600 resamples here, 1,000 there. Covers the average only |
| Halvard hazard ratio, Fine-Gray | 0.73 (0.55 to 0.96) | 0.73 (0.55 to 0.96) | Answers a different question |
| Condition hazard ratio, per point | 3.37 (3.22 to 3.52) | 3.37 (3.22 to 3.52) | Uses shop scores made after failure |
| Average age at failure (Mark Stewart) | 31 | 31.46 | Agrees |
| Band H units left for 2026 (NRP-118) | 265 | 265 | Agrees with the registry |
| Failures 2021 to 2025 (Lori Alvarado) | 688 | 688 | Agrees |

**Sheet: Life rates**

| Failure rate by age: why the start date of the registry matters |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Tallied from the registry. Live formulas add up the Tally sheet. |   |   |   |   |   |   |   |   |
| Age band | Unit-years before 2008 (no failure could be recorded) | Unit-years since 2008 | Failures | Rate as Corliss counted it, per 100 a year | Rate counted from 2008, per 100 a year | Failed by end of band, Corliss method | Failed by end of band, corrected | Corrected / Corliss |
| 0 to 5 | 46444.6 | 34928.7 | 203 | 0.2495 | 0.5812 | 0.0124 | 0.0286 | 2.3297 |
| 5 to 10 | 38714.5 | 28156.7 | 147 | 0.2198 | 0.5221 | 0.0232 | 0.0537 | 2.375 |
| 10 to 15 | 31930.8 | 21562.6 | 118 | 0.2206 | 0.5472 | 0.0339 | 0.0792 | 2.4808 |
| 15 to 20 | 26072.1 | 21066.1 | 153 | 0.3246 | 0.7263 | 0.0495 | 0.112 | 2.2376 |
| 20 to 25 | 20971.4 | 18727.4 | 165 | 0.4156 | 0.8811 | 0.069 | 0.1503 | 2.1198 |
| 25 to 30 | 16401.2 | 16133.3 | 194 | 0.5963 | 1.2025 | 0.0964 | 0.1999 | 2.0166 |
| 30 to 35 | 12458.8 | 13840 | 169 | 0.6426 | 1.2211 | 0.1249 | 0.2473 | 1.9002 |
| 35 to 40 | 7853.35 | 12951.2 | 244 | 1.1728 | 1.884 | 0.1748 | 0.315 | 1.6064 |
| 40 to 45 | 3110.61 | 12840 | 257 | 1.6112 | 2.0016 | 0.2386 | 0.3802 | 1.2423 |
| 45 to 50 | 418.793 | 10867.8 | 243 | 2.153 | 2.236 | 0.3163 | 0.4458 | 1.0385 |
| 50 to 55 | 0 | 7368.35 | 203 | 2.755 | 2.755 | 0.4043 | 0.5171 | 1 |
| 55 to 60 | 0 | 3519.16 | 97 | 2.7563 | 2.7563 | 0.481 | 0.5792 | 1 |
| 60 to 65 | 0 | 982.499 | 31 | 3.1552 | 3.1552 | 0.5568 | 0.6407 | 1 |
| 65 to 70 | 0 | 37.8433 | 2 | 5.285 | 5.285 | 0.6597 | 0.7241 | 1 |
| All ages | 204376 | 202982 | 2226 | 0.5464 | 1.0967 |   |   |   |
| Share of unit-years before 2008 |   |   | 0.5017 |   |   |   |   |   |
| The registry opened on 1 January 2008 with the units then in service. Units that had already failed were never entered. So a 1970 transformer still here brings 38 years of trouble-free running into the Corliss calculation, while one of the same age that failed in 1995 is missing. The running is … |   |   |   |   |   |   |   |   |
| Few units have been followed past age 60, so the last two bands are uncertain in both columns. |   |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Model**

| The failure-rate model |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| One model serves both the forecast and the list. Fitted outside Excel; everything downstream of this sheet is live. |   |   |   |   |   |   |   |   |
| Risk multipliers (times the base rate) |   |   |   |   | Base rate by age (M, SW, score 1) |   |   | How the model was fitted |
| Term | Multiplier | 95% low | 95% high | Fitted coefficient | Age, years | Failures per 100 units a year | Running total of rate (cumulative) |   |
| Load band M | 1 |   |   | 0 | 0 | 0.5033 | 0 | Records: all 17,501 registry units. Each unit is counted from its installation or 1 January 2008, whichever is later, until it fails, is removed or reaches 31 December 2025. |
| Load band L | 0.658 | 0.5901 | 0.7337 | -0.4185 | 0.1 | 0.5007 | 0.0005 |   |
| Load band H | 1.6908 | 1.5373 | 1.8598 | 0.5252 | 0.2 | 0.4982 | 0.001 |   |
| Sidewalk vault SW | 1 |   |   | 0 | 0.3 | 0.4958 | 0.0015 |   |
| Roadway vault RD | 1.3673 | 1.2472 | 1.4989 | 0.3128 | 0.4 | 0.4933 | 0.002 |   |
| Building vault BL | 0.7655 | 0.6739 | 0.8696 | -0.2672 | 0.5 | 0.4908 | 0.0025 | Event: removal code F. Codes R1, R2 and "still in service" end a unit's time under watch without counting as a failure. R1 crews took band H units only, so the fit must allow for load band; with that allowance the removals tell us nothing extra about failure. |
| Field score 1 | 1 |   |   | 0 | 0.6 | 0.4884 | 0.003 |   |
| Field score 2 | 1.1464 | 1.0167 | 1.2928 | 0.1367 | 0.7 | 0.4859 | 0.0035 |   |
| Field score 3 | 1.6519 | 1.4548 | 1.8758 | 0.5019 | 0.8 | 0.4835 | 0.004 |   |
| Field score 4 | 1.6632 | 1.3184 | 2.0981 | 0.5087 | 0.9 | 0.4811 | 0.0044 |   |
| Field score 5 | 3.6583 | 1.7313 | 7.7298 | 1.297 | 1 | 0.4787 | 0.0049 | Condition: the latest FIELD score on file at each moment, from the inspection history. SHOP scores are never used, because they are given after the unit has come out. |
| Never scored | 1.1953 | 1.0305 | 1.3866 | 0.1784 | 1.1 | 0.4763 | 0.0054 |   |
|   |   |   |   |   | 1.2 | 0.4739 | 0.0059 |   |
|   |   |   |   |   | 1.3 | 0.4715 | 0.0063 |   |
| Other inputs |   |   |   |   | 1.4 | 0.4692 | 0.0068 |   |
| R2 removals per unit-year (648 removals / 202,981.5 unit-years) | 0.0032 |   |   |   | 1.5 | 0.4668 | 0.0073 | Form: log-linear (Poisson) rate model on unit-years. Age enters as a restricted cubic spline, knots at 2, 10, 20, 30, 40, 50 and 60 years. Load band, vault type and field score multiply the age rate. |
| Share of reinforcement replacements that go to band L | 0.1966 |   |   |   | 1.6 | 0.4645 | 0.0078 |   |
| ...and to band M (none go to band H) | 0.8034 |   |   |   | 1.7 | 0.4622 | 0.0082 |   |
| Cost of one failed unit, 2026 dollars (SS-14, 2026-031) | 214000 |   |   |   | 1.8 | 0.4599 | 0.0087 |   |
|   |   |   |   |   | 1.9 | 0.4576 | 0.0091 |   |
|   |   |   |   |   | 2 | 0.4553 | 0.0096 | Maker, nameplate rating and calendar year were tested and left out: none made a detectable difference (all p above 0.3). |
|   |   |   |   |   | 2.1 | 0.453 | 0.0101 |   |
|   |   |   |   |   | 2.2 | 0.4507 | 0.0105 |   |
|   |   |   |   |   | 2.3 | 0.4485 | 0.011 |   |
|   |   |   |   |   | 2.4 | 0.4463 | 0.0114 |   |
|   |   |   |   |   | 2.5 | 0.444 | 0.0119 | A Cox model on the same records gives almost the same multipliers (L 0.66, H 1.69, RD 1.37, BL 0.76, scores 2 to 5: 1.14, 1.64, 1.65, 3.72). |
|   |   |   |   |   | 2.6 | 0.4418 | 0.0123 |   |
|   |   |   |   |   | 2.7 | 0.4397 | 0.0127 |   |
|   |   |   |   |   | 2.8 | 0.4375 | 0.0132 |   |
|   |   |   |   |   | 2.9 | 0.4353 | 0.0136 |   |
|   |   |   |   |   | 3 | 0.4332 | 0.0141 | Score 5 is uncertain (interval above) because only 7 failures followed a field score of 5. It affects 14 units. |
|   |   |   |   |   | 3.1 | 0.4311 | 0.0145 |   |
|   |   |   |   |   | 3.2 | 0.429 | 0.0149 |   |
|   |   |   |   |   | 3.3 | 0.4269 | 0.0153 |   |
|   |   |   |   |   | 3.4 | 0.4249 | 0.0158 |   |
|   |   |   |   |   | 3.5 | 0.4228 | 0.0162 |   |
|   |   |   |   |   | 3.6 | 0.4208 | 0.0166 |   |
|   |   |   |   |   | 3.7 | 0.4188 | 0.017 |   |
|   |   |   |   |   | 3.8 | 0.4169 | 0.0175 |   |
|   |   |   |   |   | 3.9 | 0.4149 | 0.0179 |   |
|   |   |   |   |   | 4 | 0.413 | 0.0183 |   |
|   |   |   |   |   | 4.1 | 0.4111 | 0.0187 |   |
|   |   |   |   |   | 4.2 | 0.4093 | 0.0191 |   |
|   |   |   |   |   | 4.3 | 0.4074 | 0.0195 |   |
|   |   |   |   |   | 4.4 | 0.4056 | 0.0199 |   |
|   |   |   |   |   | 4.5 | 0.4038 | 0.0203 |   |
|   |   |   |   |   | 4.6 | 0.4021 | 0.0207 |   |
|   |   |   |   |   | 4.7 | 0.4003 | 0.0211 |   |
|   |   |   |   |   | 4.8 | 0.3986 | 0.0215 |   |
|   |   |   |   |   | 4.9 | 0.397 | 0.0219 |   |
|   |   |   |   |   | 5 | 0.3953 | 0.0223 |   |
|   |   |   |   |   | 5.1 | 0.3937 | 0.0227 |   |
|   |   |   |   |   | 5.2 | 0.3921 | 0.0231 |   |
|   |   |   |   |   | 5.3 | 0.3906 | 0.0235 |   |
|   |   |   |   |   | 5.4 | 0.3891 | 0.0239 |   |
|   |   |   |   |   | 5.5 | 0.3876 | 0.0243 |   |

… (695 more rows in the original file)

… (3 more sheets in the original file: List calc, Fleet, Tally)
