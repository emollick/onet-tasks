# Plan the lowest-cost winter delivery week

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Logistics Analysts](../README.md) › everyday assignment for O\*NET task 15892

> **O\*NET task:** Review procedures, such as distribution or inventory management, to ensure maximum efficiency or minimum cost.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review a park lodging company's standing delivery schedule and build the cheapest winter week of truck runs that respects every site, vehicle and driver limit. |
|:---|:---|
| Employer (invented) | Highcliff Park Hospitality, Inc., Flagstaff, AZ |
| To hand over | Excel schedule and cost workbook, plus a Word schedule appendix |
| Time a person needs from scratch | **20 hours** (three estimates: 16, 20, 22) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 39 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Amber Wheeler, Director of Distribution  
> **To:** Jin Wang, Logistics Analyst  
> **Date:** Monday, September 14, 2026  
> **Subject:** Winter delivery schedule review, due Monday the 21st
>
> Jin,
>
> The winter review of the standing delivery schedule is yours. Everything you need is attached: DP-07 with last winter's Appendix B, the delivery log, Mary's outlook, Juan's site profiles, the mileage table and Kenneth's FY27 cost standards.
>
> Build the standing week that takes effect Monday, November 2, and get the weekly cost as low as you can. Do not trim last winter's runs and call it done. Start from what each site needs. Every limit in DP-07 and in the site profiles holds, and I will not ask a site for an exception.
>
> Send me two files:
>
> 1. An Excel workbook with the planning volume and drop size for each site, the weekly schedule, a run sheet for every run (stops, arrival and departure times, pallets, miles, driving and on-duty hours, cost), a check of every site and every run against its limits, and the weekly cost beside last winter's schedule costed the same way. Keep the formulas live. Kenneth will trace the numbers.
>
> 2. The new Appendix B for winter 2026-27 as a Word document, same layout as last winter's, ready for me to approve. Juan sends it to the site managers and Mark dispatches from it, so days and times must match the workbook exactly.
>
> On the first sheet of the workbook, tell me in a few lines what the new week costs, what it saves, and whether rental tractor R-31 goes back or stays. Kenneth has to give notice by October 1, so I want a clear answer, not a range. If any run is tight enough that Mark should know about it, say which one and why.
>
> Amber

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DP-07\_Standing\_Delivery\_Schedule\_Rev6.docx](inputs/DP-07_Standing_Delivery_Schedule_Rev6.docx) · Word document, 42 KB
- [Delivery\_Log\_2025-11-03\_to\_2026-03-07.csv](inputs/Delivery_Log_2025-11-03_to_2026-03-07.csv) · CSV table, 39 KB
- [FDC\_Mileage\_and\_Drive\_Time\_Table.xlsx](inputs/FDC_Mileage_and_Drive_Time_Table.xlsx) · Excel workbook, 10 KB
- [FY27\_Private\_Fleet\_Cost\_Standards.pdf](inputs/FY27_Private_Fleet_Cost_Standards.pdf) · PDF, 3 KB
- [Site\_Receiving\_Profiles\_Winter\_2026-27.xlsx](inputs/Site_Receiving_Profiles_Winter_2026-27.xlsx) · Excel workbook, 7 KB
- [Winter\_2026-27\_Volume\_Outlook.eml](inputs/Winter_2026-27_Volume_Outlook.eml) · email, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DP-07\_Appendix\_B\_Winter\_2026-27.docx](output/DP-07_Appendix_B_Winter_2026-27.docx) · Word document, 39 KB
- [Winter\_2026-27\_Delivery\_Schedule\_Workbook.xlsx](output/Winter_2026-27_Delivery_Schedule_Workbook.xlsx) · Excel workbook, 163 KB

DP-07\_Appendix\_B\_Winter\_2026-27.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="DP-07_Appendix_B_Winter_2026-27.docx, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="DP-07_Appendix_B_Winter_2026-27.docx, page 2" width="420"></a>

Covering note. The graders had it too.

> Amber,
>
> The winter workbook and the new Appendix B are ready. The new week costs **\$9,187.71**. Last winter's schedule, costed the same way, is \$13,205.55, so it saves **\$4,017.84 a week (30.4%)**.
>
> **R-31 goes back.** No day needs more than two tractors. Even with no rental charge, a third tractor would not make the week any cheaper. Holiday weeks are planned separately, but the rental covers them too, so I tested all four, and each fits on two tractors. Kenneth can give notice by October 1.
>
> **What changes:** 14 runs replace 21, and miles drop from 4,446 to 3,356. Every site and run passes every limit, with no exceptions. I searched every allowed set of delivery days and every feasible run, and no cheaper week meets the limits.
>
> **For Mark:**
> - **Tightest runs:** 102 (Monday) and 401 (Thursday) go to Winslow, Holbrook, Chinle and Kayenta.
>   - Each is 31 minutes under the 13-hour duty limit and finishes at Kayenta 39 minutes before the dock closes.
>   - The truck must leave Chinle by 11:31; the plan is 11:00.
> - **Full runs:** 201, 502 and 602 are planned at their pallet limits. In 6 of last winter's 14 ordinary weeks, at least one run would have gone over its planning limit, though every load still fit on the floor. Sedona's cold storage would have been over its limit in 3 of those weeks.
> - **No spare tractor on Monday or Friday:** both leased tractors are out on those days.
>
> **Decision for you:** Do you want to keep runs 102 and 401 this tight? I kept them because you asked for the lowest cost. A looser week, with at least an hour left at every dock, costs \$94.41 more a week.
>
> **Before you issue Appendix B:**
> - Your approval line is blank for you to complete.
> - Nine of the 13 open sites get different delivery days from last winter, so Juan may want to give those managers early notice.
> - Kayenta now gets deliveries on both Thursday and Friday.
>
> In the workbook, the totals for the alternative schedules and holiday weeks are typed in from my search and labelled that way. The rest of the costing is live formulas.
>
> Files are in /work/output:
> - Winter_2026-27_Delivery_Schedule_Workbook.xlsx
> - DP-07_Appendix_B_Winter_2026-27.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The schedule meets every limit, and an independent recalculation found the same lowest cost. The appendix matches the workbook and the rental answer is clear. The miscount sits in an extra side table and changes no decision.
- **Nothing** (counts). I rebuilt volumes, times and costs and reran the search: the week is the cheapest possible and meets every limit. Both files match and the rental answer is clear. The miscounted column is background and changes no decision.
- **Nothing**. An independent recalculation reached the same lowest weekly cost, \$9,187.71. Every limit holds, the Word schedule matches the workbook, and the rental answer is clear. The miscount sits in a side table and changes no decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. On the Busy weeks sheet, the "Runs over limit" column counts the Winslow–Kayenta run once although it goes out twice a week. The week of November 10 should show 5 runs, not 4, and February 23 should show 4, not 3. *(fact or figure)*

The verdict: The schedule meets every site and driver limit at the lowest possible cost, \$9,187.71 a week, and clearly says to return the rental tractor. The Word schedule matches the workbook. The only fault is a small undercount in a side table on busy weeks.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It finds the cheapest week that meets every site and driver limit, with live formulas and a firm answer to return R-31. | It rebuilds the week from site needs, reaching 14 runs and \$9,187.71 with every limit met and every number traceable through live formulas. | It rebuilds the week from site needs and reaches the lowest cost I could find, \$9,187.71, with every limit met. |
| What holds it back | The cheapest week leaves two long runs only 31 minutes spare, and a side table miscounts over-limit runs in two weeks. | The lowest-cost claim and the alternative schedules rest on typed-in solver results that Kenneth cannot trace in the workbook. | The Busy weeks sheet undercounts over-limit runs in two weeks, and the run sheets are dense to read when printed. |
| Why this grade | My own recalculation found no cheaper legal week. The schedule, costs and Appendix B agree, the rental answer is clear, and tight runs are flagged with fallback plans. Most analysts would miss the lowest cost. | It cuts weekly cost 30% without breaking any limit, clearly says to return the rental tractor, names the tight runs, and the Word schedule matches the workbook. The one counting slip affects nothing Amber will decide. | My own search for a cheaper legal week found none. The rental answer is clear, the tight runs are named with a latest leaving time, formulas are live, and the Word schedule matches the workbook. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Recalculating from the source files gave the same volumes, times, limits and costs, and found no cheaper week. Appendix B matches the workbook. The loose wording about the third tractor in holiday weeks does not change the decision.
- **Nothing** (counts). I rebuilt the volumes, costs and cheapest week independently and matched them to the cent. Every limit holds and both files agree. The loose holiday-week wording is a side note and leaves the tractor decision unchanged.
- **Nothing**. I rebuilt the volumes and re-ran the cost search: same lowest cost, \$9,187.71. Days and times match across both files and every limit holds. The unclear holiday-week note doesn't change the decision to return the rental tractor.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The holiday-week table says a third tractor would not make any week cheaper. Before its \$1,285 rental, it would save about \$36 to \$796 a week. The sheet should say rental is included; returning the tractor is still right. *(reasoning or advice)*

The verdict: The schedule is the cheapest that meets every limit, the costs trace, the two files match, and the advice to return the rental tractor is sound. The only flaw is a holiday-week comparison that does not say it includes the tractor's rental.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It rebuilds the week from site needs at a searched lowest cost of \$9,187.71, within every limit, using live formulas Kenneth can trace. | It builds the week from site needs, reaches the lowest-cost schedule within every limit, and shows the working in live formulas. | It rebuilds the week from site needs to a searched lowest cost of \$9,187.71, within every limit, with traceable live formulas. |
| What holds it back | The holiday-week note wrongly implies a third tractor saves nothing before rental, and the search results are typed in, so they cannot be traced. | The holiday-week table wrongly says a third tractor would save nothing, and those search results are typed in, so Kenneth cannot trace them. | The holiday-week table wrongly says a third tractor saves nothing, without mentioning that this is only true once rental is included. |
| Why this grade | Most analysts would find a legal, cheaper week but miss the cheapest. This one cuts 30%, gives a clear answer on the rental, flags the tight runs, and its two files match. Its one slip changes no decision. | It cuts weekly cost 30% without breaking a limit, says plainly to return the rental tractor, and warns dispatch about the tight runs. The schedule document matches the workbook. The one slip changes no decision. | The schedule meets every limit, cuts weekly cost 30%, and gives a clear answer on the rental tractor. It warns dispatch about tight runs and busy weeks. Most analysts would miss the lowest cost or test less. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Planning volumes rebuilt from the 601-line log (14 counted weeks, redeliveries counted, outlook % applied, one decimal): all 13 sites and every drop size match.
- Own optimisation over all permitted day patterns and 9,433 feasible runs, two tractors and two straight trucks: minimum is \$9,187.71, same as submitted and proven optimal.
- Third tractor at \$0 rental in the standing week: still \$9,187.71, so the R-31 answer holds.
- Looser weeks: 60 minutes at every dock gives \$9,282.12; adding 45 minutes of duty slack gives \$9,455.52. Both match.
- Last winter's 21 runs re-costed independently: \$11,920.55 + \$1,285 = \$13,205.55, 4,446 miles, 138.5 hours. Match.
- Run sheets checked for legs, 15% winter rounding, stop times, duty, driving and cost: all 14 runs correct and within limits.
- Site limits (days, gaps including the week end, dock hours, vehicle size, cold storage, minimum deliveries): all pass.
- Appendix B tables B-1 and B-2 compared with the workbook: days, times, pallets and miles all match; layout follows last winter's.
- Workbook copies of the log, mileage, minutes and site profiles compared with inputs: no differences in the data.
- Message claims checked (nine sites change days, 31-minute and 39-minute margins, leave Chinle by 11:31): correct.
- Holiday weeks re-optimised: the two-tractor costs match all four figures; the third-tractor costs do not match unless the rental is included.

Inspector 2:

- Planning volumes rebuilt from the 601-line log (14 counted weeks, redeliveries included, demand change, one decimal): all 13 sites and 3 classes match; workbook log, miles and minutes tables match inputs
- Drop sizes, cold-storage limits, receiving days, gaps between deliveries (week wrap included), vehicle limits: all 13 sites pass
- All 14 run sheets recomputed (winter leg times, departures, arrivals, returns, miles, duty hours, costs): all match
- Independent optimisation over all delivery-day patterns and feasible runs: minimum is \$9,187.71 with two tractors, and the same with a third tractor at no rental, so the schedule is optimal
- Last winter's 21 runs recosted at new volumes: \$11,920.55 plus \$1,285 rental = \$13,205.55, matches; saving of \$4,017.84 (30.4%) is right
- Alternative schedules: 60-minute dock margin \$9,282.12 and added 45-minute duty margin \$9,455.52 both reproduced
- Tight-run claims (31 minutes of duty, 39 minutes at the Kayenta dock, leave Chinle by 11:31) are right; no equal-cost week gives at least 40 minutes at every dock
- Busy-weeks claims (6 of 14 weeks over a run limit, 3 over Sedona cold storage) agree with the sheet's counts
- Holiday weeks re-optimised: the two-tractor costs match for all four; the third-tractor column does not match on running and driver cost
- Appendix B days, times, pallets and miles agree with the workbook; layout follows last winter's; pages are readable
- Workbook recalculated in LibreOffice: no value changed and no errors; formulas are live

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Planning volume totals 189.1 pallet equivalents a week across 13 open sites, from the 14 ordinary weeks of the log (18 weeks less the Thanksgiving, Christmas, New Year and Presidents Day weeks), with redeliveries counted and the outlook percentages applied. By site: WMS 12.6, TUS 16.6, GCV 52.7, DVW 5.1, SED 13.7, CAM 7.6, TUB 7.9, PGE 22.5, KAY 11.5, MVY 9.8, CHN 12.6, WIN 8.8, HOL 7.7. Marble Canyon (MBC) is closed and gets no deliveries.
   - The work **agrees**
2. Cold storage sets the frequency at two sites. GCV needs at least 4 deliveries a week, because 3 would mean 4 frozen + 7 chilled = 11 cold pallets against a limit of 10. SED needs at least 3, because 2 would mean 2 + 3 = 5 against a limit of 3. TUS needs 3 by its own minimum. The other ten sites can be served twice a week.
   - The work **agrees**
3. Last winter's 21 runs, costed at this winter's volumes, site profiles and FY27 standards: 4,446 miles, 138.45 on-duty hours, \$11,918.36 running and driver cost, plus \$1,285.00 rental because Monday and Friday need three tractors, so \$13,203.36 a week.
   - The work **differs, and the work is right**: \$13,205.55 against \$13,203.36: Tusayan's 103.5-minute return leg rounds to 104, not 103.
4. The lowest-cost week that meets every limit, found by integer optimization over allowed delivery days and all runs of up to five stops, is \$9,185.52: 14 runs (8 tractor, 6 straight truck), 3,356 miles, 108.78 on-duty hours, no rental. Other schedules can be valid. A sound plan built by hand around the natural road corridors comes to about \$9,700 before any rental, so a valid schedule near \$9,200 to \$9,800 is good work.
   - The work **differs, and the work is right**: \$9,187.71 against \$9,185.52: same half-minute rounding; my optimisation also gives \$9,187.71, 14 runs, 3,356 miles.
5. Saving against last winter at the optimum is \$4,017.84 a week, about 30 percent. A valid schedule at \$9,800 would save about \$3,400 a week. \$1,285.00 of the saving is the rental.
   - The work **agrees**
6. Rental tractor R-31 goes back, with written notice by October 1, 2026. The winter volume can be carried with no more than two tractors on any day.
   - The work **agrees**
7. One optimal week: Mon GCV-TUS, WIN-HOL-CHN-KAY, CAM-DVW (straight), SED (straight); Tue PGE-MVY-TUB; Wed GCV-WMS; Thu GCV-TUS, WIN-HOL-CHN-KAY, SED-DVW (straight); Fri KAY-MVY-PGE, CAM-TUB (straight); Sat GCV-TUS, SED (straight), WMS (straight).
   - The work **differs, and the work is right**: A different week that ties at the lowest cost and passes every limit.
8. Tight runs in that week: WIN-HOL-CHN-KAY at 749 of 780 on-duty minutes and 530 of 600 driving minutes, with KAY unloaded by 13:21 against a 14:00 close; PGE-MVY-TUB and KAY-MVY-PGE at 738 and 737 on-duty minutes and full at 24 pallets. In other valid schedules the long northeast and Chinle runs are the ones to flag.
   - The work **agrees**

</details>

### Checks on the graders

This assignment was also used to test the graders: a second grading by fresh graders, a hurried version of this work, a version with three planted mistakes. See [15892-everyday](../../../../grader-tests/15892-everyday/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
