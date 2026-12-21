# Schedule testing for a store systems release

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Quality Assurance Analysts and Testers](../README.md) › everyday assignment for O\*NET task 14645

> **O\*NET task:** Plan test schedules or strategies in accordance with project scope or delivery dates.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build the half-day test schedule for a convenience store chain's next register, fuel and app release, and decide which optional features fit before the fixed dates. |
|:---|:---|
| Employer (invented) | Medina Crossing Stores, Inc., San Antonio, TX |
| To hand over | Excel workbook (Overview, Schedule, Grid and Load tabs) |
| Time a person needs from scratch | **8 hours** (three estimates: 6.5, 8, 9) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Sandra Moore <sandra.moore@medinacrossing.com>  
> **To:** Jessica Payne <jessica.payne@medinacrossing.com>  
> **Date:** Wednesday, August 12, 2026, 10:52 AM  
> **Subject:** 26.4 test schedule, need it by Friday noon
>
> Jessica,
>
> Between meetings, so quick. I need the 26.4 test schedule from you by noon Friday. It goes to Yolanda for release planning Monday morning, and she'll publish dates from it.
>
> Same workbook as 26.3 (Excel, same four tabs), from Build A on 8/24 through our sign-off on 9/30. Who is on what, every half day, including the processor certification, UAT floor support, regression and RC2.
>
> Please don't use the 26.3 planning numbers. We got burned on those. Use the actuals and the rules in your closeout. The regression suites are the same as last time. Cases for every story are written and approved, so you don't need to leave time for that.
>
> Yolanda's dates don't move. The committed stories all have to be in. Julie has three more she wants "if room", and her order is in the email thread. On the Overview tab, tell me which of the three are in and which are out, with the reason in a line each. If one is out, say what it would have needed, because Julie will ask me in the hallway.
>
> PTO is current as of yesterday. The lab reservations are from this morning. Please work around the other groups' bookings. I'm not going to win a fight with Forecourt Engineering this month.
>
> Files attached:
> - 26.4 scope export
> - 26.4 release calendar, rev 3
> - Team and labs
> - Lab reservations export
> - Tiffany and Julie's thread on build contents
> - 26.3 schedule and 26.3 closeout
>
> Just send me the workbook. No write-up needed.
>
> Thanks,  
> Sandra
>
> Sandra Moore  
> QA Manager, Store Systems  
> Medina Crossing Stores, Inc.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [QA\_team\_and\_labs\_Aug-Oct\_2026.xlsx](inputs/QA_team_and_labs_Aug-Oct_2026.xlsx) · Excel workbook, 9 KB
- [RE\_26.4\_build\_contents.eml](inputs/RE_26.4_build_contents.eml) · email, 2 KB
- [STR\_26.3\_test\_closeout.docx](inputs/STR_26.3_test_closeout.docx) · Word document, 38 KB
- [STR\_26.3\_test\_schedule.xlsx](inputs/STR_26.3_test_schedule.xlsx) · Excel workbook, 19 KB
- [STR\_26.4\_release\_calendar\_rev3.pdf](inputs/STR_26.4_release_calendar_rev3.pdf) · PDF, 4 KB
- [STR\_26.4\_scope\_export.xlsx](inputs/STR_26.4_scope_export.xlsx) · Excel workbook, 7 KB
- [lab\_reservations\_export.csv](inputs/lab_reservations_export.csv) · CSV table, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [STR\_26.4\_test\_schedule.xlsx](output/STR_26.4_test_schedule.xlsx) · Excel workbook, 21 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Sandra,
>
> The 26.4 test schedule is attached, in the same four tabs as 26.3. Every date on Yolanda's calendar holds. All the committed stories are in, and the last feature test is Wed 9/16, two working days before the 9/18 cutoff.
>
> **Julie's three, in her order**
> - **STR-4490, prepay refund: out.** There is no fuel bench for the retest. Fixes are back Mon 9/14 at the earliest, and Forecourt Engineering has the bench 9/14 through 9/18. It needed one full bench day from them, Wed 9/16 or Thu 9/17. More testers would not have helped. With that day, all three would have fit.
> - **STR-4502, suspend and resume: in.** Retest is Wed 9/16.
> - **STR-4495, notification preferences: in.** Retest is Mon 9/14.
>
> **Where the plan has no slack**
> - **Payments:** Only Christopher can do certification or any Payments testing. Payments regression ends Fri 9/25 PM, and Payments RC2 ends Tue 9/29 PM because he is out Monday. If he loses a day in the RC week, or Tue 9/29, a date moves.
> - **Fuel:** STR-4466 is committed and retests Tue 9/8. If that retest fails, only 9/9 and 9/10 are left on the bench before the RC. That is less than Tiffany's two-day fix turnaround.
>
> **To confirm with Facilities:** Does the Wed 9/2 lab closure also take down the PIN pad lanes or the fuel bench? The booking lists only the store lab, so I planned the other two as open. If they close too, the committed stories still finish by Thu 9/17, but I would have to rework the schedule.
>
> **My assumption:** The closeout has no actual hours for the sign-off packet, so I kept two half days, the same as 26.3.
>
> The file is `output/STR_26.4_test_schedule.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every committed story is fully scheduled on last release's actual figures. I found no clashes with leave or lab bookings, the fixed dates hold, and the three optional items are each explained. It can go to release planning as is.
- **Nothing** (counts). Every committed story is scheduled using last release's actual rates, around holidays, leave and other groups' lab bookings. All fixed dates hold, and the three optional stories each have a clear, correct in-or-out reason.
- **Nothing**. All committed work is scheduled around absences, lab bookings and repair time, using last release's actual figures. Yolanda's dates hold, and the three optional items are each explained. The one uncertain lab closure is clearly flagged.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The schedule can be used as is. Every committed story fits, with correct effort figures, fix waiting times, time off and lab bookings. It clearly explains why one optional story is out and two are in. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every half day fits the actual test rates, two-day fix wait, time off and lab bookings, and the one dropped story is correctly explained. | Every half-day booking respects time off, lab bookings, tester qualifications and the two-day fix wait, and the right optional story is left out. | Every half-day booking respects fix turnaround, time off, tester qualifications and other groups' lab bookings, while meeting all of the fixed release dates. |
| What holds it back | The Overview's risk notes and the reason for the dropped story are dense, and the lab closure question is left for someone to confirm. | Two committed stories are booked on the 9/2 lab closure day, relying on an unconfirmed reading that only the store lab shuts. | The reason for the dropped refund story runs to several lines, and the risk notes are dense for someone wanting a quick hallway answer. |
| Why this grade | The dates hold up against every constraint in the files, so they can be published. It drops the right optional story, says exactly what would have saved it, and flags where the plan has no slack. | I checked the schedule against the calendars, bookings and planning rules and found no conflicts. It explains exactly why one optional story is out and what it needed, and warns where there is no slack. Most professionals would slip somewhere. | The dates can be published as they stand. It uses last release's real effort figures, avoids every booking clash, correctly drops only the story that cannot be retested, says what it needed, and flags the real risks. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every required story is scheduled around time off, lab bookings and repair time, using last release's actual figures. All the fixed dates hold. The three optional stories are decided with clear reasons, and the risks are stated plainly.
- **Nothing** (counts). Every required item is scheduled by the agreed rules. I found no clash with leave, lab bookings or fix times, and all fixed dates hold. The three optional items are each decided with clear reasons, so it can go to Yolanda.
- **Nothing**. The schedule meets every fixed date, uses last release's actual figures, and respects time off and other groups' lab bookings. It includes all committed work and clearly explains which optional items are in or out.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The schedule fits all committed work and two of the three optional items before the cutoff, and respects time off, lab bookings and repair time. It explains clearly why the third is out and what it needed. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every half day obeys the closeout rules, time off and lab bookings, and the one dropped story is explained with exactly what it needed. | Every half-day booking respects the closeout rates, fix turnaround, leave, tester qualifications and other groups' lab bookings, with all fixed dates held. | Every half day respects testers' leave, lab bookings, two-day fix turnaround and the closeout's actual rates, while every fixed date holds. |
| What holds it back | The dropped-story reason runs well past one line, and the cover message repeats much of the Overview although no write-up was wanted. | The Overview packs reasons and risks into dense small text, and the claim that all three optional stories could fit is not shown. | The reason for the dropped story runs to several lines, and the covering message repeats the workbook though no write-up was wanted. |
| Why this grade | I checked hours, fix waits, time off and lab bookings, and all of them hold. It drops the right optional story, keeps every fixed date and warns where one lost day would hurt. Most professionals would slip somewhere here. | I rechecked every booking against the rules, leave and lab reservations and found no conflict. It correctly drops the top optional story, says what it needed, and flags real risks. Most professionals would miss at least one constraint. | I traced the schedule against leave, lab bookings and planning rules and found no clashes. It correctly drops the first optional story, says what it needed, and flags where one lost day would move a date. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated first-pass and retest hours and blocks for every story from the 26.3 actual rates and retest percentages: all match the Schedule tab.
- Checked regression and RC2 hours and block rounding against closeout section 3: all match; the POS suite split 7+3+2 equals the required 12 blocks.
- Matched every Schedule row to the Grid (tester, block count, start, end): no mismatches, orphan entries or double bookings.
- Compared the Grid with the team calendar for PTO, holiday and other-work half days: no conflicts.
- Compared every booked block with the lab reservation export: no conflicts; only QA's own certification slot and the shared UAT mornings overlap, and lanes 1-4 stay open.
- Checked that each retest follows two full working days after first pass, with the same tester: all 15 stories pass, with Labor Day excluded.
- Checked tester qualifications, build arrival dates, single-user benches, and no feature work on 9/18: all pass.
- Checked scope: all committed stories are scheduled, STR-4478 is correctly explained as no QA work, and story names, areas, case counts and builds match the export.
- Tested the STR-4490 'out' reason: 4 blocks plus 2 retest blocks, fixes back 9/14 at the earliest, bench booked 9/14 to 9/18. It holds.
- Tested the claim that one bench day on 9/16 or 9/17 would let all three if-room stories fit: I built a feasible arrangement, so it holds.
- Tested the claim that committed stories still finish by 9/17 if the PIN pads and fuel bench also close on 9/2: a feasible arrangement exists, so it holds.
- Checked milestone dates against calendar rev 3: all match.
- Checked Load tab formulas, ranges and values, and viewed all four page images: correct and readable.

Inspector 2:

- Recalculated first-pass and retest hours and blocks for all 15 scheduled stories from the approved case counts and 26.3 actual rates: all match.
- Regression, RC2 and automated triage hours match closeout section 3. The POS split of 20+9+6 equals 35 hours, and 7+3+2 equals 12 blocks.
- Matched every Schedule row to the Grid by tester, block count, start and end: no mismatches and no stray Grid entries.
- Checked the Grid against the team calendar for PTO, other work and the holiday: no conflicts.
- Checked every block against the lab reservations: the only overlaps are QA's own certification slot and the UAT mornings, which leave lanes 1-4 open to QA. PINPAD and FUEL-BENCH are never double booked.
- Checked two full working days for fixes, the same tester for first pass and retest, and build availability on every story: all hold. No feature work falls on 9/18.
- Checked tester qualifications, including Omar only on Fuel and Christopher only on Payments and certification: correct.
- Ran a constraint solver on STR-4490: it cannot fit with current bookings. It fits, along with the other two if-room stories, if the bench is freed on 9/16 or 9/17, but not on 9/14 or 9/15. This agrees with the Overview and the message.
- Ran the solver with PINPAD and FUEL-BENCH also closed on 9/2: the committed stories still finish by 9/17, as claimed.
- Compared Overview milestones with release calendar rev 3: all dates match. STR-4478 is correctly left off the Schedule tab as having no QA work.
- Load tab formulas cover the right Grid ranges and the totals agree with the Grid.
- Viewed all four page images: readable, with no overlaps. The four tabs match the 26.3 workbook.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All 13 committed stories that need QA fit by Thu 9/17, leaving Fri 9/18 clear for overflow. STR-4478 has 0 cases and needs no QA time. Feasibility was confirmed with a solver; many different valid assignments exist.
   - The work **agrees**
2. STR-4490 is out and moves to 26.5. It needs 4 first-pass and 2 retest blocks on the fuel bench with Omar. Build C lands Tue 9/8, so first pass ends Wed 9/9 at the earliest and, after two full working days for fixes, retest can start Mon 9/14 at the earliest. The bench is booked all day 9/11 and 9/14 through 9/18. It would have needed 2 bench blocks (one day) in the week of 9/14 when Omar is in, so 9/16 or 9/17, plus enough earlier bench time around STR-4466.
   - The work **agrees**
3. STR-4502 is in (4 first-pass + 1 retest blocks) and STR-4495 is in (3 + 1). Both are Build C stories, use labs with no tester limit, and fit by 9/17 alongside all the committed work.
   - The work **agrees**
4. Blocks per story (first pass + retest, each rounded up from cases / actual rate / 3 hours): 4398 10+3, 4412 7+2, 4420 7+3, 4429 6+2, 4433 4+1, 4437 5+2, 4455 6+2, 4460 6+2, 4466 6+2, 4471 7+2, 4474 5+1, 4481 3+1, 4499 3+1. Committed total is 99 blocks; with 4502 and 4495 it is 108.
   - The work **agrees**
5. Team capacity for feature work, 8/24 through 9/17, is 142 blocks: Jessica 18, Christopher 36, Janice 26, Omar 32, Crystal 30. Load is 108 of 142, about 76%. Including 9/18 the capacity is 151.
   - The work **agrees**
6. Work on the RC, 9/21 to 9/25, is 41 of 45 available blocks: regression POS 12, Payments 4, Fuel 6, Loyalty/Mobile 4, Back Office 4, automated triage 2 (Janice, Tue 9/22), processor certification 6 (Christopher, all day 9/22 to 9/24), UAT floor support 3 (Jessica, mornings 9/23 to 9/25).
   - The work **agrees**
7. Forced placements on the RC: Payments regression can only be Christopher on Mon 9/21 and Fri 9/25. Fuel regression is Omar from Tue 9/22, in 6 of 7 free bench blocks (bench booked 9/21 all day and 9/24 PM).
   - The work **agrees**
8. RC2, 9/28 and 9/29, is 8 blocks: POS 2, Payments 2, Fuel 2, Loyalty/Mobile 1, Back Office 1. Payments has to be Tue 9/29 because Christopher is out Mon 9/28. Fuel must avoid 9/29 PM. Sign-off packet is due Wed 9/30 at 5 PM.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
