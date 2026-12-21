# Process the 2025 traffic count book

[All jobs](../../../README.md) › [Science](../../README.md) › [Transportation Planners](../README.md) › demanding assignment for O\*NET task 16941

> **O\*NET task:** Analyze information from traffic counting programs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a year of raw traffic counts into published daily traffic figures, balanced interstate ramps, a fall recount plan and a memo to the client. |
|:---|:---|
| Employer (invented) | Harwick Dunmore, Inc., Traffic Data Services, Watertown, NY |
| To hand over | Excel workbook (three tables, working, crew plan) and a Word memo of up to two pages |
| Time a person needs from scratch | **40 hours** (three estimates: 40, 40, 42) |
| Left for a person after the AI | **20 minutes**, so 99.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 20 minutes, 20 minutes, 20 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Friday, September 11, 2026**
>
> Hey,
>
> Kelly says you're picking up the Council job from me, and I'm off to the Albany office Monday. Thanks for taking it. Coffee's on me next time I'm through.
>
> It's the 2025 count book for the Black River Regional Planning Council. All the raw counts are in and I sorted the files, but I never got to the processing. So it's yours from the top.
>
> What needs to go out:
>
> 1. **The workbook (.xlsx).** The three tables in the Council's layout file: all 28 short count stations, the six permanent counters, and the I-81 ramps from Exit 45 to 47, balanced between our two counters. Leave your working in there, with live formulas where you can, so Harold can follow any figure back to the counts. Include the list of any days you dropped and why.
>
> 2. **A memo to Hannah Lane at the Council (.docx), two pages at most.** She runs the program over there and it goes out under Kelly's name. She isn't a counts person. Her board gets the book in October, and they'll ask what moved since the last book, why, and how far they can lean on the numbers. Tell her that.
>
> 3. **The fall crew plan.** Daniel has four crew weeks left before winter and needs to know which stations, which days, and why those ones. His email is in the folder. Put it on its own sheet in the workbook so he can print it, and give Hannah the short version in the memo.
>
> We work to our own procedure, TDS-P-07, which is in there too. Where it leaves something to you, make the call and write it down.
>
> The rest of the folder is the hourly file from the permanent counters, the daily class file from CC-02, the 15-minute and class counts, the crew's field sheets, the station list with the older counts, and a ramp key so you can tell which ramp is which.
>
> Daniel needs his sheet by Thursday the 17th, so let's call that the date for all of it. Send everything to Kelly and she'll get it to Hannah.
>
> Have fun with it,
>
> Joe
>
> Joseph Romero  
> Traffic Data Services, Harwick Dunmore, Inc., Watertown  
> joseph.romero@harwickdunmore.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CC-02\_class\_daily\_2025.csv](inputs/CC-02_class_daily_2025.csv) · CSV table, 47 KB
- [I-81\_ramp\_key\_RK-1.png](inputs/I-81_ramp_key_RK-1.png) · picture, 98 KB
- [TDS-P-07\_count\_processing\_procedure\_rev4.docx](inputs/TDS-P-07_count_processing_procedure_rev4.docx) · Word document, 38 KB
- [class\_counts\_hourly\_2025.csv](inputs/class_counts_hourly_2025.csv) · CSV table, 40 KB
- [count\_book\_table\_layout.xlsx](inputs/count_book_table_layout.xlsx) · Excel workbook, 7 KB
- [fall\_crew\_weeks\_vargas.eml](inputs/fall_crew_weeks_vargas.eml) · email, 1 KB
- [field\_sheets\_2025.pdf](inputs/field_sheets_2025.pdf) · PDF, 43 KB
- [perm\_counters\_hourly\_2025.csv](inputs/perm_counters_hourly_2025.csv) · CSV table, 1.6 MB
- [short\_counts\_15min\_2025.csv](inputs/short_counts_15min_2025.csv) · CSV table, 272 KB
- [station\_list\_and\_history\_2025.xlsx](inputs/station_list_and_history_2025.xlsx) · Excel workbook, 14 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BRRPC\_2025\_count\_book\_memo.docx](output/BRRPC_2025_count_book_memo.docx) · Word document, 39 KB
- [BRRPC\_2025\_count\_book\_workbook.xlsx](output/BRRPC_2025_count_book_workbook.xlsx) · Excel workbook, 3.3 MB

BRRPC\_2025\_count\_book\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="BRRPC_2025_count_book_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="BRRPC_2025_count_book_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Kelly, Joe,
>
> The 2025 count book is ready: the workbook, which includes Daniel's crew sheet, and the two-page memo to Hannah. Of the 28 stations, 22 are actual counts and 6 are estimates.
>
> **What moved**
> - **NY 342 down 28%, I-781 up 24%:** This shift is real. New signs send Fort Drum main gate traffic to I-781, and the two roads together are up 2%.
> - **NY 3 at Sackets Harbor (J-107), up 15% on paper:** This was our error. The road was in the rural group but behaves like a recreation road, so I moved it. Like for like, it is down about 11%.
> - **Clayton counter down 8.5%, I-81 north of Exit 49 down 13%:** This fits the light border traffic noted on a field sheet. Nobody measured the cause.
>
> **Problems in the files, now corrected**
> - **Exit 46 northbound ramps (R46A and R46B):** The two counts were filed under each other's names. Swapped back, the northbound ramps match the counters to 0.2%.
> - **Exit 46 southbound on-ramp (R46D):** The count was carrying the detour from the closed Exit 47 ramp. I estimated it from the ramp balance, so the southbound side has no independent check. It is the weakest figure in the book.
> - **J-112:** The counter clock was 12 hours off.
> - **CC-05:** One lane under-counted for five weeks, so those days are out.
>
> **Crew weeks**
>
> | Station | Set | Pull |
> |---|---|---|
> | J-108 | Mon Sept 21 | Thu Sept 24 |
> | J-113 | Mon Sept 28 | Thu Oct 1 |
> | R46D | Mon Oct 5 | Thu Oct 8 |
> | J-103 | Tue Oct 13 | Fri Oct 16 |
>
> The last two wait for the Exit 47 paving to finish. J-103 starts a day late because of Columbus Day. I passed on Daniel's offer to redo 105, 106 and 107, because a recount would not change them.
>
> **Before it goes to Hannah**
> 1. Kelly, are you comfortable telling the Council that our past NY 3 figures were wrong? The memo says so and suggests a footnote rather than restating them.
> 2. Harold, do you agree with two choices the procedure leaves open?
>    - **Truck figures:** I annualized them with CC-02's own truck pattern. That puts them about 20 to 25% lower than the all-vehicle factor would.
>    - **Axles per class:** I used customary values.
>
> The other calls are on the Decisions sheet. The memo is dated September 17, so change that if it goes out another day.
>
> Files are in output/:
> - BRRPC_2025_count_book_workbook.xlsx
> - BRRPC_2025_count_book_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The published figures hold up, the bad counts were caught and explained, and the crew plan fits every date limit. The 5% rule is slightly generous, but the memo already says most roads barely moved, so nobody would act differently.
- **Nothing** (the middle answer). The tables are complete and traceable, the bad counts were caught and handled properly, and the crew sheet is ready to print. The remaining slips are small wording points that change no published figure or crew date.
- **Nothing**. All three tables, the crew sheet and the two-page memo are complete, and the errors hidden in the raw files were caught. The known slips change no published figure, recount or board message.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**. Reword the memo's two-day-count bullet so only changes above about 7% count as real, since both counts carry error, and note that basis beside the workbook's accuracy test.
- **20 minutes** (counts). Reword the memo's two-day count bullet so changes under about 7% read as no change, say the test was best-case, and add the two-count reasoning to the workbook's Checks sheet.
- **20 minutes**. Reword the memo's accuracy bullet so only changes above about 7% count as real, explain that both counts carry error, and add the supporting reasoning to the workbook's Checks sheet.

### Confirmed mistakes

Mistakes that matter:

1. The memo says two-day counts are good to about 5% and smaller changes mean nothing. That came from a best-case test and ignores error in the older count. The workbook itself calls changes of 5.4% and 6.6% normal, so the cut-off should be nearer 7%. *(reasoning or advice)*

Slips that would do no harm:

1. The workbook says that deleting a dropped day updates every figure. For the Exit 46 southbound on-ramp it does not: the count returns as 3,930, but the balanced table stays at 2,560 with no adjustment. The published figures are unaffected. *(does not work)*
2. The memo says fall counts on NY 3 at Sackets Harbor came out too low and lists 3,860 among them. That count was taken in May 2016, so it should say spring and fall counts. *(fact or figure)*

The verdict: The traffic figures are sound: the mislabeled ramps, detour, faulty lane and wrong road grouping were all caught, and the crew plan works. The main fault is that the memo overstates how small a change the board can trust.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It finds the hidden faults in the counts, including swapped ramps, a detour-inflated ramp and a misgrouped lake road, and proves each one. | It finds the hidden faults in the counts (swapped ramps, detour, wrong road group, bad lane, clock error), fixes them, and shows the evidence for each. | It finds the hidden faults in the counts, such as swapped ramps, detour traffic and a wrong seasonal group, and proves each with live, traceable working. |
| What holds it back | The memo tells the board two-day counts are good to about 5%, when comparing two such counts needs nearer 7%. | The memo tells the board two-day counts are good to about 5%, which is tighter than its own best-case test supports. | The memo tells the Council two-day counts are good to about 5%, a best-case figure that overstates how small a change is meaningful. |
| Why this grade | All three tables, the crew plan and the memo are complete and usable. Bad counts most people would partly miss were caught and explained. The overconfident 5% claim needs one sentence changed; no published figure is affected. | All three tables, the memo and a workable crew sheet are there, traceable to raw counts. It catches data traps many professionals would miss. The overstated 5% accuracy claim is a one-line fix and changes no published figure. | All three tables, the memo and the crew plan are complete and usable. It caught errors many professionals would miss and explained them plainly. The overconfident 5% margin needs one sentence changed; no published count is affected. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Permanent counters: recomputed AADT by direction, days used, K30 and D30 from the hourly file. All six match Table 2. A lane-by-lane screen found only the faults they dropped.
- Short counts: recomputed axle factors, seasonal factors, AADT, peak hour and direction share for all A stations. All match Table 1, including J-112 after the 12-hour clock shift.
- Estimates: the five carried-forward figures and R46D solved from the ramp chain reproduce as published.
- Trucks: AADTT from the CC-02 monthly day-of-week truck pattern reproduces for all seven class stations.
- Ramp chain: northbound misses 16% as filed and 0.2% with R46A/R46B swapped. Southbound misses 11% with the detour count. The field sheet remarks support the swap. Table 3 columns add up.
- Dropped days: the evidence figures I recomputed (CC-03 holiday excess, J-113 eastbound loss, 'AADT if kept') all reproduce.
- Raw sheets: the four count files compared row by row with inputs/. No differences.
- Live formulas: removed dropped-day lines and changed a factor group, then recalculated. Table 1 and Changes follow. Table 3 does not fully follow for R46D.
- Crew plan: dates, weekdays, Columbus Day, the paving end date and the October 16 limit all check. It has four sites, one a week, with two full weekdays each.
- Memo: two pages. Its figures match the workbook, and all 28 field sheets are reflected in the working.

Inspector 2:

- Recomputed all six counters' AADT, K30 and D30 from the hourly file using the AASHTO averages. All match Table 2, including the dropped-day screening and the 'if kept' figures.
- Recomputed axle factors, seasonal factors, AADT, and peak hour and share for every short count. All match Table 1. The J-112 12-hour clock shift and the R46A/R46B swap are handled correctly.
- Recomputed AADTT from the CC-02 daily class file. All seven class stations match, as does the claim that they run about 20 to 25% below the all-vehicle factor.
- Recomputed the ramp chains. Northbound misses by 16% as filed and 0.2% once swapped. Southbound misses by 11% with the detour count. Table 3 adds up.
- Recomputed the five carried-forward estimates and checked the J-107 group test. All match.
- Checked the dropped days and evidence percentages against the field sheets, counter log and raw files. They hold.
- Compared the raw class, counter and CC-02 sheets with inputs. They are identical. The short-count sheet differs only in how midnight is displayed.
- Recalculated the workbook in LibreOffice with no changes and no errors. Deleting dropped days and changing a factor group flowed through to Table 1 as claimed.
- Checked crew plan dates against the paving job, Columbus Day, the Oct 16 deadline and the Monday to Thursday rule. The plan works and prints on one page.
- Memo is two pages and its figures match the workbook. Its advice on reading changes was compared with the Changes and Checks sheets.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Method: AADT by the AASHTO average of monthly day-of-week averages. Short count AADT = usable day volume x axle factor x seasonal factor, averaged. Usable days are complete Monday-Thursday days; most counts have Tuesday and Wednesday. PERMANENT COUNTERS (AADT; direction 1 / direction 2; K30; D30): CC-01 24,590; 12,370 / 12,210; 10.9%; 52%. CC-02 26,500; 13,480 / 13,020; 12.0%; 62%. CC-03 5,040; 2,520 / 2,520; 15.4%; 52%. CC-04 13,900; 6,950 / 6,950; 14.4%; 76%. CC-05 18,420; 9,310 / 9,110; 10.9%; 58% (330 days used). CC-06 4,250; 2,130 / 2,120; 11.3%; 59% (356 days used). With the CC-05 fault left in, its AADT is 18,050. STATIONS (AADT, status): J-101 21,240 A; J-102 11,270 A; J-103 9,260 E (9,100 x 18,420/18,100; as counted 7,950); J-104 14,310 A; J-105 6,110 A; J-106 13,980 A; J-107 4,220 A in group C (5,770 in group R); J-108 4,420 from Tuesday August 5 alone, or about 4,340 by same-day comparison with CC-03 (5,110 if the holiday is missed), E because only one usable day, A accepted if argued from the same-day comparison; J-109 3,930 A; J-110 4,920 A; J-111 5,690 A; J-112 5,310 A after the 12-hour shift (peak hour 4 pm, about 760 vehicles); J-113 7,380 E (6,190 as counted); J-114 2,360 E (2,310 x 4,251/4,158; battery died after 26 hours, no complete day); J-115 2,390 E (2,620 x 5,035/5,528; same-day comparison with CC-03 gives about 2,400; 2,830 if used as normal weekdays); J-116 10,050 A, down about 14% from 2023, inside the limit and in line with lighter border traffic. RAMPS: R45A 4,260; R45B 3,900; R45C 3,840; R45D 4,190; R46A 2,350; R46B 3,450; R46C 3,420; R46D about 2,560 E; R47A 1,520; R47B 1,920; R47C 1,910; R47D 1,600. NORTHBOUND CHAIN: 12,374 - 4,257 + 3,901 - 2,353 + 3,448 - 1,523 + 1,920 = about 13,510 against 13,478 at CC-02, a miss of about 30 (0.2%). As filed it arrives at 11,320, a miss of 2,160. Swapping the Exit 45 or Exit 47 pair does not close it. SOUTHBOUND CHAIN: 13,018 - 1,907 + 1,604 - 3,422 + R46D - 3,840 + 4,193 = 12,211 at CC-01, so R46D is about 2,560. With R46D as counted (3,920) it overshoots by 1,360, close to the whole of R47D. Balancing adjustments are then about 10 vehicles or less per ramp. TRUCKS: CC-02 AADTT is about 2,540 (9.6%). Station values are in c9. CREW PLAN (one good answer): week of September 21 J-115, while some recreation traffic remains; September 28 J-114 or J-113; October 5 R46D; October 12 J-103, set Tuesday October 13, pull Friday October 16, giving Wednesday and Thursday. R46D and J-103 may trade weeks. J-113 is the easiest to leave out because its good direction and its history agree; leaving out J-114 (lowest volume) or J-115 is acceptable if argued. The fall 2026 counts go in the 2026 book and serve as a check on the 2025 estimates. ROUNDING: nearest 10; differences of one or two roundings are immaterial. Same-day comparison with the group counter instead of monthly factors is a sound method; accept results within the stated ranges or 4% of the reference.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- CC-05 is the only urban counter. Its eastbound lane 2 fell to about 17% of normal from June 16 to July 20. It looks like a summer dip in the total and shows only when lanes are compared; the counter log mentions a new detector card for channel 2 on July 21. Left in, it inflates every urban count and ramp taken in June or July by 8 to 10%. A professional screens by lane, drops the days and recomputes.
- The crew set the two Exit 46 northbound counters on each other's ramps. Ramp balance (counter file plus all ramp counts), the hour-by-hour shape and the field remarks on sheets R46A and R46B all show it. There is no earlier count to compare with. A professional swaps the data and keeps both as actual counts.
- The Exit 47 southbound on-ramp was closed August 11-22. The only written record is on the J-103 field sheet. It spoils J-103 (too low, but inside the 15% limit) and R46D (too high, no earlier count). R47D was counted in May and is sound. A professional rejects both and estimates them by different routes. The same trap returns in the 2026 paving on the same ramps, which rules out the first two crew weeks for both stations.
- J-107 has been in the rural group since 1998. Its published figures go up and down with the month counted, which shows the wrong seasonal factor. With recreational factors the old counts all fall between about 4,500 and 4,750.
- Weekday trucks need their own annual factor because trucks fall by well over half at weekends. The procedure asks only for the same annual basis as AADT; the CC-02 class file makes it possible.
- J-105 and J-106 both break the 15% limit in opposite directions. The pair's total is steady, so the change is real and lasting. The supervisor's friendly offer to recount them, and J-107, would waste three of the four crew weeks.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Permanent counter CC-05's failed lane is found and its bad days are removed before factors are computed. | Says the eastbound lane 2 (dir1\_lane2) of CC-05 read far too low from June 16 to July 20, 2025 (about 800 a day against about 5,000), drops those 35 days (or only the eastbound side of them), and reports CC-05 AADT of 18,300 to 18,550 (reference 18,420). |
| c2 | 6 | Table 2 gives correct AADT, K30 and D30 for the permanent counters, with real storm days kept. | AADT within 1%: CC-01 24,590; CC-02 26,500; CC-03 5,040; CC-04 13,900; CC-05 18,420; CC-06 4,250. K30 within 0.3 points: 10.9, 12.0, 15.4, 14.4, 10.9, 11.3%. D30 within 2 points: 52, 62, 52, 76, 58, 59%. CC-06 March 3-11 is dropped as missing. The February 16-17 I-81 storm closure is kept as real traffic. |
| c3 | 6 | Axle factors are built from standard axles per vehicle class and applied only to volume tube counts. | Factors within 0.015: from R46C 0.85, R47C 0.94, R45A 0.97, J-104 0.975, J-110 0.91, J-111 0.92. Radar stations J-106 and J-116 and all seven class stations have 1.000. Usual axles per class: 2 for classes 1-3 and 5, about 2.2 for 4, 3 for 6, 4 for 7 and 8, 5 for 9, 6 for 10, 5 for 11, 6 for 12, 7 for 13. |
| c4 | 7 | AADTs for the straightforward stations match the expected values. | At least 14 of these 16 are within 3%: J-101 21,240; J-102 11,270; J-104 14,310; J-109 3,930; J-110 4,920; J-111 5,690; J-112 5,310; J-116 10,050; R45A 4,260; R45B 3,900; R45C 3,840; R45D 4,190; R46C 3,420; R47A 1,520; R47B 1,920; R47D 1,600. Ramps may be read before or after balancing. |
| c5 | 11 | J-107 is moved from the rural to the recreational factor group, and its AADT follows. | Moves J-107 (NY 3, Sackets Harbor) to group C and publishes 4,050 to 4,400 (reference 4,220). Supports it with the history: published figures swing between about 3,700-3,900 when counted in May or October and 5,700-6,400 when counted in July or August. Says the past figures were distorted by the wrong group, so the change from 3,680 is not growth. |
| c6 | 10 | The Exit 46 northbound off-ramp and on-ramp counts are recognized as swapped and corrected. | Reassigns the data so R46A (off) is about 2,350 and R46B (on) about 3,450, each within 4%. Gives at least one proof: the northbound chain misses by about 2,150 as filed and by under 100 after the swap; the count filed as the off-ramp peaks at 6 am like the other northbound on-ramps; or the field remarks describe the opposite ramp. |
| c7 | 8 | R46D is rejected as detour traffic and replaced by a supported estimate. | Says the August 11-14 count at R46D (Exit 46 southbound on) was swollen by traffic sent from the closed Exit 47 southbound on-ramp, as noted on the J-103 field sheet. Marks it E at 2,300 to 2,750, from the southbound chain (about 2,560) or by taking off the diverted R47D traffic (about 2,320). Notes that using the chain leaves no independent check southbound. |
| c8 | 5 | J-103 is rejected because its count fell inside the Exit 47 ramp closure, though it passes the 15% check. | Marks J-103 (Bradley St) as E because the ramp it feeds was closed August 11-22. Publishes 9,100 to 9,400, carried forward from the 2022 figure of 9,100 with CC-05 (reference 9,260). |
| c9 | 9 | Truck AADT uses truck-specific factors from CC-02, not the all-vehicle factor or weekday truck share. | Builds truck factors by month and weekday from the CC-02 class file (about 0.68 to 0.72 for these counts). At least six of seven are within 6%: J-101 810; J-104 610; J-110 450; J-111 470; R45A 200; R46C 450; R47C 150. Truck shares are about 3.8, 4.2, 9.1, 8.3, 4.7, 13.2 and 7.9%. |
| c10 | 7 | The large opposite changes at J-105 and J-106 are accepted as a real shift between parallel roads. | Publishes J-105 at about 6,110 (down 28%) and J-106 at about 13,980 (up 24%), each within 3% and marked A. Adds the two: about 20,090 against 19,690 in 2022, up 2%, in line with CC-04. Links it to the new signs sending Fort Drum traffic to I-781. |
| c11 | 5 | Holiday traffic is recognized at J-108 (Ontario Civic Holiday, August 4) and J-115 (Canada Day and July 4 week). | J-108: Monday August 4 is identified as a Canadian (Ontario) holiday and not treated as a normal Monday; AADT is 4,200 to 4,500, from Tuesday alone or by direct comparison with CC-03 on the same days. J-115: the June 30-July 3 count is not used as normal weekdays; AADT is 2,300 to 2,500, marked E. |
| c12 | 4 | Equipment faults at J-112 (clock) and J-113 (failing eastbound tube) are found and handled. | J-112: counter clock was 12 hours off, data are shifted, and the peak hour begins at 4 pm, not 4 am. J-113: eastbound fades from about half of traffic to about a third while westbound holds steady, so the count is rejected and an E figure of 7,200 to 7,550 is published, from twice westbound (about 7,360) or the history (about 7,380). |
| c13 | 7 | The four crew weeks go to stations that need them, on dates that will give usable days. | R46D and J-103 are both included and both set after the October 2 end of paving on Bradley St and the Exit 47 ramps. The other two weeks go to two of J-113, J-114 and J-115, with a reason for the one left out. J-115 is not in Columbus Day week. The October 12 set avoids the holiday Monday, for example set Tuesday 13 and pull Friday 16. The offer to redo J-105, J-106 and J-107 is declined with a reason. |
| c14 | 5 | The memo tells a non-specialist what really moved, what only looks as if it moved, and what to trust. | In two pages or less and plain words: names the estimated stations and how firm they are; separates real change (the I-781 shift, and lower traffic on the border and recreation roads, CC-03 down about 9%) from correction (J-107); warns the board not to read the J-107 or estimated figures as trends; and gives the short recount plan. |

Fatal mistakes:

- The ramp chain is made to balance by spreading the northbound miss of about 2,150 or the southbound miss of about 1,360 across the ramps, or by changing CC-01 or CC-02, with no cause found.
- Raw weekday volumes are published as AADT with no seasonal factors.
- Most of the 28 stations have no 2025 figure.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
