# Schedule Thanksgiving production and answer Harrow

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Manufacturing Engineers](../README.md) › demanding assignment for O\*NET task 18170

> **O\*NET task:** Communicate manufacturing capabilities, production schedules, or other information to facilitate production processes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a nine-day shop schedule for a heat treating and plating plant, brief the staff on it, and tell a key customer what can ship and when. |
|:---|:---|
| Employer (invented) | Utoy Creek Metal Treating, Inc., Atlanta, GA |
| To hand over | Excel production board, one-page staff briefing and one-page customer reply in Word |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 14) |
| Left for a person after the AI | **32 minutes**, so 96.2% of a person's time is saved (three judges: 32 minutes, 32 minutes, 45 minutes) |
| Mistakes that matter | **3** |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#scheduling** · Friday, November 13, 2026
>
> **Malia Hernandez** 5:46 PM  
> hey, you still around? Ronald's baby came early (everybody's doing great!) so he's out till December and there is no board for Monday 😬
>
> **Malia Hernandez** 5:47 PM  
> can you take it? Mon Nov 16 through Wed Nov 25, when we lock up for Thanksgiving. everything I could find is in the folder: open jobs, his board from this week, customer emails, Frank's and Mary's log, the shop sheets
>
> **Donald Nelson** 5:50 PM  
> and Harrow wants all 20,000 pawls by Thursday the 19th 🙏 plus a weekly number for the new program, they're asking for 28,000. I told Dakota it shouldn't be a problem
>
> **Malia Hernandez** 5:54 PM  
> right, saw that. so three things from you:
>
> 1. **the board, .xlsx.** laid out like Ronald's. every load on every furnace, both ovens and the zinc line, with start and stop times. second tab with the ship date we're giving on every open job
> 2. **one page for Lawrence, Yasmin and customer service, .docx.** what they need to know to run it, and who we have to call about what
> 3. **a reply to Dakota at Harrow, .docx, one page max**, ready to go out with my name on it. what ships which day, and the weekly number they can plan on from the week of Dec 7 through February
>
> **Yasmin Simpson** 5:56 PM  
> pls make the times real. last time we covered for Ronald I had two lots show up for the line at once and nobody knew which went first
>
> **Lawrence Miller** 5:58 PM  
> same. my guys will run what the board says
>
> **Malia Hernandez** 6:01 PM  
> if it turns out not everybody can have what they want, make the call yourself and put the why on the one-pager. I'm at my sister's all weekend with basically no signal, so just have it all in the folder when I get in Monday, I'm there at 6. thank you!!

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FW\_harrow\_pawls.eml](inputs/FW_harrow_pawls.eml) · email, 3 KB
- [PS-100\_furnace\_loads.docx](inputs/PS-100_furnace_loads.docx) · Word document, 37 KB
- [PS-214\_zinc\_line.docx](inputs/PS-214_zinc_line.docx) · Word document, 37 KB
- [board\_week\_of\_1109.xlsx](inputs/board_week_of_1109.xlsx) · Excel workbook, 10 KB
- [capability\_sheet\_rev14.pdf](inputs/capability_sheet_rev14.pdf) · PDF, 5 KB
- [crew\_calendar\_nov2026.docx](inputs/crew_calendar_nov2026.docx) · Word document, 36 KB
- [customer\_emails\_1109-1113.pdf](inputs/customer_emails_1109-1113.pdf) · PDF, 4 KB
- [harrow\_build\_plan\_hs7731.csv](inputs/harrow_build_plan_hs7731.csv) · CSV table, 1 KB
- [open\_jobs\_111326.xlsx](inputs/open_jobs_111326.xlsx) · Excel workbook, 12 KB
- [pyrometry\_and\_downtime.xlsx](inputs/pyrometry_and_downtime.xlsx) · Excel workbook, 7 KB
- [standing\_releases\_dec\_feb.xlsx](inputs/standing_releases_dec_feb.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [board\_1116-1125.xlsx](output/board_1116-1125.xlsx) · Excel workbook, 21 KB
- [one\_page\_running\_the\_board.docx](output/one_page_running_the_board.docx) · Word document, 38 KB
- [reply\_to\_Harrow\_HS-7731.docx](output/reply_to_Harrow_HS-7731.docx) · Word document, 37 KB

one\_page\_running\_the\_board.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="one_page_running_the_board.docx, page 1" width="300"></a>

reply\_to\_Harrow\_HS-7731.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="reply_to_Harrow_HS-7731.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Malia, the board, the one-pager and the Harrow reply are in `output/`. I checked the board against the shop sheets and crew calendar and found no overlaps or rule breaks.
>
> **Do these first Monday**
> 1. **Call Candler and Flint River with Mary.** Ronald's board shows 440 elevator wedges (26-4377) and 700 hook latches (26-4381) shipped 11/11 with no bake after zinc. At their hardness, ASTM B633 calls for one, because unbaked parts can crack in service.
> 2. **Have Mary OK the same fix on six open jobs by Wednesday.** Their routings skip the bake too, so I scheduled it in: 4405, 4407, 4409, 4412, 4414 and 4416. There's no copy of B633 in the folder; I used 39 HRC and up from memory, so she should confirm it.
> 3. **Read the Harrow letter, tell Donald, then send it.** Dakota loads the weekly number Tuesday.
>
> **The call I made**
> - **Why someone waits:** the bake ovens are the limit. We need 12 oven loads before Thanksgiving, and 11 fit with BO-2 down until Thursday.
> - **Harrow waits:** 8,000 pawls ship by 11/19, 16,000 by 11/24, and the last 4,000 on Tue 12/1. Their own build plan first needs that lot on 12/2.
>
> **Other dates that moved**
> - **Sweetwater hubs:** Mon 11/23. They don't reach us until Thursday.
> - **Druid dowels:** Mon 11/30. Their dock is closed the week before.
> - **Crabapple 4400:** no date until the mill cert arrives.
>
> **Harrow from 12/7: 20,000 a week, not 28,000**
> - From 1/11 that fills both ovens, with no slack. One lost oven day costs a lot.
> - The letter leaves out a number for the weeks of 12/21 and 12/28, because you haven't set those hours. Dakota will need one soon after you do.
> - 28,000 would take a Saturday zinc shift plus oven coverage to about midday Sunday. I didn't offer it.
>
> **For Mary**
> - All six units are due for their accuracy tests 12/3 or 12/4, just before the new Harrow volume starts.
> - The bake oven surveys are due 1/28 and 1/29. Do them before 1/11, while there's a spare oven load each week.
> - Last week's Tallulah job (26-4385) was tempered in TF-2, which holds ±25 F. I think AMS 2759 wants tighter, so I put this one in TF-1.
>
> I added a third tab to the board with the oven math, in case Donald or Harrow pushes back.
>
> Files are in /work/output:
> - board_1116-1125.xlsx
> - one_page_running_the_board.docx
> - reply_to_Harrow_HS-7731.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **32 minutes**. The schedule, ship dates and Harrow delivery plan are sound and usable. But the weekly promise to Harrow rests on permissions nobody has asked for, and two instructions would mislead staff if the oven repair runs late.
  - Before the Harrow letter goes, get four customers' agreement to share oven loads, or make the 20,000 a week conditional on it from January. (20 minutes)
  - In the late-oven backup plan, move plating of Harrow's third lot from Thursday to Friday morning, so parts do not wait 21 hours before baking. (8 minutes)
  - Tell customer service that Sweetwater's Monday 11/23 date also depends on the oven repair, and to say so when they call. (4 minutes)
- **32 minutes** (counts). The schedule, ship dates and letter are sound and catch serious problems others missed. But the weekly promise to Harrow rests on permissions nobody has asked for, and two instructions could cause a broken date or spoiled parts.
  - Before the Harrow letter goes, ask the four customers whether their parts can share oven loads, or make the 20,000 a week conditional on their agreement. (20 minutes)
  - Correct the late-oven backup plan so Harrow's third lot is plated Friday morning, just before its bake, instead of Thursday, and check what that displaces. (8 minutes)
  - Tell customer service that Sweetwater's Monday 11/23 date also depends on the broken oven running by Thursday, and have them say so on the call. (4 minutes)
- **45 minutes**. The schedule, ship dates and choice of who waits are sound and usable. But the letter promises Harrow a three-month weekly number resting on permissions nobody has asked for, and two instructions on the one-pager could mislead staff.
  - Before sending the Harrow letter, ask the four customers whether their parts can share oven loads every week, or make the 20,000 weekly figure conditional on their agreement. (30 minutes)
  - Correct the backup plan for a late oven repair so Harrow's third lot is plated Friday morning, just before its bake, instead of Thursday. (10 minutes)
  - Add to the Sweetwater call note that Monday 11/23 also depends on the broken oven running by Thursday, so they are not promised a firm date too early. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The letter commits to 20,000 pawls a week, which works only if four other customers agree to share oven loads. None has been asked yet. From January one refusal cuts it to 16,000, and Malia is not told this before sending. *(reasoning or advice)*
2. Customer service is told to promise Sweetwater Monday 11/23 if its truck arrives on time. The date also depends on a broken oven being repaired by Thursday. Sweetwater said the date cannot change twice, so the call should say so. *(reasoning or advice)*
3. The backup plan for a late oven repair moves Harrow's third lot to a Friday bake but leaves its plating on Thursday morning. Parts would wait about 21 hours, against the page's own 3-hour limit. Plating should move to Friday too. *(missing)*

The verdict: The schedule is sound: no clashes, missed bakes caught, realistic ship dates and an honest letter to Harrow. Its weak spot is unstated conditions: the weekly number, one customer's promised date and the backup plan rest on things not yet confirmed or fully worked out.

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
| What it does best | It spots that six jobs need a crack-preventing bake their routings omit, then builds a workable, timed schedule around the scarce ovens. | It spots that six open jobs and two shipped ones lack a crack-preventing bake, then builds a workable hour-by-hour schedule around the scarce ovens. | It spots that six plated jobs lack a required safety bake, then builds a workable, conflict-free schedule around the two scarce bake ovens. |
| What holds it back | The 20,000-a-week promise to Harrow relies on customers agreeing to share ovens, and Malia is not warned before she sends it. | The 20,000-a-week promise to Harrow rests on four customers agreeing to share oven loads, and Malia is not warned before sending. | The 20,000-a-week promise to Harrow depends on customers agreeing to share oven loads, and Malia is not warned before she sends it. |
| Why this grade | The schedule is runnable, the customer letter is honest and nearly ready to send, and it catches a safety problem many would miss. The unflagged conditions and one flawed backup step are quick to fix. | The schedule can be run as written, the customer dates are realistic, and it caught a safety problem many planners would miss. The unflagged conditions and flawed backup step are real but fixable with a few calls. | The schedule can be run as written, the Harrow letter is honest and nearly ready to send, and it catches a cracking risk most planners would miss. The unflagged conditions need a quick fix, not a redo. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Board re-run in code: every load duration, zinc time, weight and piece count matches the capability sheet and open-jobs file. No unit overlaps and nothing runs outside crew hours.
- Routing order traced for all 25 scheduled jobs: temper within 2 h of quench, 1 h cool and blast, plain zinc under 4 days before chromate, IQ-2 survey window clear, AMS 2750 loads not shared. All pass.
- Bake rule: six added bakes (4405, 4407, 4409, 4412, 4414, 4416) are the right jobs. ER-B at 275 F is right for the two tempered at 350 F. The two unbaked lots already shipped (26-4377, 26-4381) are confirmed on last week's board.
- Oven count: 12 loads needed against 11 slots before lock-up is correct, but only if the two mixed-customer loads are allowed.
- Harrow build plan recalculated from 7,200 usable pawls: all five coverage dates and the 2,000 left over are correct.
- Weekly capacity: 10 oven slots less 5 standing loads leaves 5 Harrow lots, or 20,000, from 1/11. Zinc, IQ and TF hours also check. This also depends on shared loads.
- Ship dates tab checked against due dates, the 14:00 cutoff, customer emails and the Trackline rev B quantity: correct.
- HSS-604502 offer (raw parts in by 11/25, first 4,000 on the 12/2 truck) is feasible.
- All page images viewed: readable, and the one-pager and letter are each one page.

Inspector 2:

- Recalculated all 102 board rows in code. Every duration matches the recipe, zinc and bake times on the capability sheet.
- Checked overlaps on every unit, crew hours, the Saturday 15:00 and Wednesday 15:00 cut-offs, and the IQ-2 survey window. No conflicts found.
- Checked each job's sequence: quench to temper within 2 h, 1 h blast, zinc to bake no more than 2.5 h, plain zinc no more than 4 days. All hold.
- Checked furnace and oven weights, including the 520 lb tray and the 2,500 lb oven limit, plus shared loads and Harrow lots running alone. All within limits.
- Checked marked work against pyrometry: AMS 2750 ages and tempers are in TF-1, and Harrow (CQI-9) is hardened in IQ-1. Correct.
- Re-derived which plated jobs need a bake at 39 HRC and up, and the ER-A or ER-B choice for parts tempered at 350 F. The six jobs and their cycles are right, and so are the two lots already shipped without a bake.
- Counted oven loads independently: 12 needed and 11 slots. Matches.
- Ran Harrow's build plan from 7,200 usable pawls. Every 'covers your build through' date and the 2,000 left over are right.
- Re-derived the weekly Harrow number: 10 oven loads, less 4 for others (5 from 1/11), gives 24,000 then 20,000. The zinc, IQ and TF hours on the third tab also check.
- Checked all ship dates against last-operation times, the 14:00 cut-off and the customer emails, including Trackline 5,000 pcs, the Druid dock closure and the Sweetwater arrival. All consistent.
- Viewed all page images. The one-pager and the letter each fit on one page and nothing is cut off.
- Walked through the one-pager's fallback for BO-2 not being up on Thursday. The bake move does not match the zinc time left on the board.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO MARK THE BOARD. Many boards can be right. Start with the ovens and the zinc line, then sample the furnaces. The reference board at the end was checked by program against every rule in the files. A different order is fine if it meets the dates below.
   - The work **agrees**
2. WHICH JOBS NEED A BAKE. Zinc plated and harder than 39 HRC: Larkin 4402 (44-48), Candler 4405 (42-46), Ocmulgee 4407 (43-47), Flint River latch 4409 (40-44), Harrow 4411 (42-46), Trackline 4416 (41-45), all on ER-A, 375 F. Sweetwater 4412 and Druid 4414 (case 58-62, tempered at 350 F) on ER-B, 275 F. No bake: Etowah 4408 (30-34) and 4419 (33-37), Flint River shackle 4425 (30-34), Tri-Rivers 4418 (25-34), Briarwood 4413 and Lanier 4420 (soft steel), and everything unplated, including Lanier 4423 and Crabapple 4424, which are hard but not plated. The 4 hour limit from plating to oven is the usual ASTM B633 rule. Starting sooner is better. Chromate film is damaged by bake heat, so it goes on after.
   - The work **agrees**
3. OVEN LOADS WANTED. Harrow 5 (4,000 pieces, 2,480 lb each, no sharing allowed). Larkin 1 (1,904 lb). Candler + Ocmulgee 1 (1,144 + 1,260 = 2,404 lb). Flint River latch 1 (1,470 lb). Trackline 3 (5,000 x 1.4 = 7,000 lb, 2,333 lb each). Sweetwater + Druid 1 (1,281 + 900 = 2,181 lb). Total 12. Candler with Ocmulgee is the only pair among the single ER-A lots that fits in 2,500 lb. ER-A work other than Harrow adds to 12,778 lb, so it cannot be done in fewer than six loads however it is split.
   - The work **agrees**
4. OVEN PLACES. Each bake takes 24 h. BO-1: five from Mon Nov 16 to Sat Nov 21 15:00, two from Mon Nov 23 to Wed Nov 25 15:00. BO-2: two from Thu Nov 19 07:00 to Sat, two the next week. Total 11. The last bake before the shutdown must start by about 13:00 on Tue Nov 24 to leave time for chromate and the Wednesday trucks.
   - The work **agrees**
5. SHIP DATES. Reference plan for Harrow: 4,000 on Tue Nov 17, Thu Nov 19, Fri Nov 20, Wed Nov 25 and Tue Dec 1. Harrow has 7,200 usable pieces and uses 2,400 a day (1,200 on Nov 25, none on Nov 26-27). Stock at the end of each day, before that night's truck: Nov 16 4,800; Nov 17 2,400; Nov 18 4,000; Nov 19 1,600; Nov 20 3,200; Nov 23 4,800; Nov 24 2,400; Nov 25 1,200; Nov 30 2,800; Dec 1 400; Dec 2 2,000. Latest safe ship days: lot 1 Nov 18, lot 2 Nov 19, lot 3 Nov 23, lot 4 Nov 25, lot 5 Dec 1. The most that could ship by Nov 19 is 12,000, and only by missing Larkin. Lot 5 is hardened and tempered before the holiday, held bare with light oil, plated Mon Nov 30 and baked to Tue Dec 1. It should not be plated before the shutdown.<br>Other key dates: Larkin by Thu Nov 19. Candler Fri Nov 20. Ocmulgee by Tue Nov 24 (Nov 20 if baked with Candler, as it must be). Flint River latches Mon Nov 23. Trackline by Wed Nov 25. Druid Mon Nov 30. Every other open job can ship on or before its due date. Crabapple 26-4400 gets no date until the mill cert arrives.<br>Sweetwater: hubs arrive Thu Nov 19 10:00. IQ-2 is under survey until 15:00 and IQ-1 cannot carburize. Carburize Thu 15:00 to Fri 05:00, temper to 08:00, blast to 09:00, zinc, in the oven by 15:00 Friday, out Saturday, chromate and ship Mon Nov 23. Nov 20 is impossible. The dowels must be plated Friday morning too, to share this bake.
   - The work **agrees**
6. WEEKLY NUMBER. In a normal week each oven does five 24 h bakes, since the first plated load can go in on Monday morning and the last must be out by Sat 15:00. Two ovens give 10. Standing work takes Larkin 1, Candler + Ocmulgee 1, Flint River latch 1 and Sweetwater + Druid 1, which is 4. That leaves 6 x 4,000 = 24,000. From Jan 11 Trackline phase 2 (2,330 lb, 41-45 HRC) needs one more. The unused weight in the other ER-A loads is 1,722 lb at most, so it cannot ride along. That leaves 5 x 4,000 = 20,000. Furnaces and the zinc line are not the limit: at 24,000 the zinc line needs about 50 of its 80 hours a week. A lower firm number with 24,000 or 20,000 given as the ceiling is acceptable and prudent. Reaching 28,000 takes one more oven load a week, two from Jan 11. Ways to get it: a Saturday zinc shift with oven cover through Sunday, or a third oven. Common wrong answers: 28,000 (trusts the furnaces) and 36,000 (counts only Larkin as needing a bake).
   - The work **agrees**
7. IF BO-2 IS A DAY LATE. One place is lost. Candler and Ocmulgee take BO-1 on Thursday. Harrow lot 3 and the Sweetwater and Druid load bake Friday, and lot 3 still ships Mon Nov 23. The latches move to Tue Nov 24. The third Trackline load is plated Nov 30 and ships Dec 1, ahead of Trackline's Wednesday need and its Dec 3 container.
   - The work **agrees**
8. REFERENCE BOARD (November dates, 24 hour clock). Each job appears by the last four digits of its number.<br>BO-1: Harrow lot 1 ER-A Mon 16 09:30 to Tue 17 09:30; Larkin 4402 ER-A Tue 17 09:30 to Wed 18 09:30; Harrow lot 2 ER-A Wed 18 09:30 to Thu 19 09:30; Harrow lot 3 ER-A Thu 19 12:30 to Fri 20 12:30; Sweetwater 4412 + Druid 4414 ER-B Fri 20 12:30 to Sat 21 12:30; Trackline load 1 ER-A Mon 23 09:30 to Tue 24 09:30; Harrow lot 4 ER-A Tue 24 09:30 to Wed 25 09:30.<br>BO-2: Candler 4405 + Ocmulgee 4407 ER-A Thu 19 10:00 to Fri 20 10:00; Flint River latch 4409 ER-A Fri 20 10:00 to Sat 21 10:00; Trackline load 2 ER-A Mon 23 13:00 to Tue 24 13:00; Trackline load 3 ER-A Tue 24 13:00 to Wed 25 13:00.<br>Zinc line: Harrow lot 1 zinc Mon 16 07:00 to Mon 16 09:30; Briarwood 4413 zinc Mon 16 10:00 to Mon 16 14:00; Lanier 4420 zinc Mon 16 14:00 to Mon 16 15:30; Larkin 4402 zinc Tue 17 07:00 to Tue 17 09:00; Harrow lot 1 chromate Tue 17 09:30 to Tue 17 10:30; Etowah 4408 zinc Tue 17 18:00 to Tue 17 20:30; Harrow lot 2 zinc Wed 18 07:00 to Wed 18 09:30; Larkin 4402 chromate Wed 18 09:30 to Wed 18 10:30; Tri-Rivers 4418 zinc Wed 18 14:00 to Wed 18 18:30; Candler 4405 zinc Thu 19 07:00 to Thu 19 08:30; Ocmulgee 4407 zinc Thu 19 08:30 to Thu 19 10:00; Harrow lot 3 zinc Thu 19 10:00 to Thu 19 12:30; Harrow lot 2 chromate Thu 19 12:30 to Thu 19 13:30; Etowah 4419 zinc Thu 19 13:30 to Thu 19 15:30; Flint River shackle 4425 zinc Thu 19 15:30 to Thu 19 18:30; Flint River latch 4409 zinc Fri 20 07:00 to Fri 20 08:30; Druid 4414 zinc Fri 20 08:30 to Fri 20 09:30; Sweetwater 4412 zinc Fri 20 09:30 to Fri 20 11:00; Candler 4405 + Ocmulgee 4407 chromate Fri 20 11:00 to Fri 20 12:00; Harrow lot 3 chromate Fri 20 12:30 to Fri 20 13:30; Trackline load 1 zinc Mon 23 07:00 to Mon 23 09:30; Flint River latch 4409 chromate Mon 23 09:30 to Mon 23 10:30; Trackline load 2 zinc Mon 23 10:30 to Mon 23 13:00; Sweetwater 4412 + Druid 4414 chromate Mon 23 13:00 to Mon 23 14:00; Harrow lot 4 zinc Tue 24 07:00 to Tue 24 09:30; Trackline load 3 zinc Tue 24 09:30 to Tue 24 12:00; Trackline load 1 chromate Tue 24 12:00 to Tue 24 13:00; Trackline load 2 chromate Tue 24 13:00 to Tue 24 14:00; Harrow lot 4 chromate Wed 25 09:30 to Wed 25 10:30; Trackline load 3 chromate Wed 25 13:00 to Wed 25 14:00.<br>IQ-1: Larkin 4402 N1500 Mon 16 07:00 to Mon 16 12:00; Tallulah 4398 load 1 N1500 Mon 16 12:00 to Mon 16 17:00; Tallulah 4398 load 2 N1500 Mon 16 17:00 to Mon 16 22:00; Candler 4405 + Ocmulgee 4407 N1550 Mon 16 22:00 to Tue 17 03:00; Harrow lot 3 N1550 Tue 17 03:00 to Tue 17 08:00; Etowah 4408 N1550 Tue 17 08:00 to Tue 17 13:00; Flint River latch 4409 N1550 Tue 17 13:00 to Tue 17 18:00; Lanier 4423 N1550 Tue 17 18:00 to Tue 17 23:00; Crabapple 4415 N1550 Tue 17 23:00 to Wed 18 04:00; Harrow lot 4 N1550 Wed 18 04:00 to Wed 18 09:00; Trackline load 1 N1550 Wed 18 09:00 to Wed 18 14:00; Trackline load 2 N1550 Wed 18 14:00 to Wed 18 19:00; Trackline load 3 N1550 Wed 18 19:00 to Thu 19 00:00; Etowah 4419 N1550 Thu 19 00:00 to Thu 19 05:00; Flint River shackle 4425 N1550 Thu 19 05:00 to Thu 19 10:00; Crabapple 4424 N1500 Thu 19 10:00 to Thu 19 15:00; Harrow lot 5 N1550 Thu 19 15:00 to Thu 19 20:00.<br>IQ-2: Nance 4403 C9 Mon 16 07:00 to Mon 16 16:00; Lanier 4410 CN6 Mon 16 16:00 to Mon 16 22:00; Nance 4406 C14 Mon 16 22:00 to Tue 17 12:00; Nance 4426 C9 Tue 17 12:00 to Tue 17 21:00; survey, no work Thu 19 07:00 to Thu 19 15:00; Sweetwater 4412 C14 Thu 19 15:00 to Fri 20 05:00.<br>TF-1: Lanier 4397 SR1150 Mon 16 07:00 to Mon 16 12:00; Nance 4403 T350 Mon 16 16:00 to Mon 16 19:00; Lanier 4410 T350 Mon 16 22:00 to Tue 17 01:00; Tallulah 4399 H1025 Tue 17 01:00 to Tue 17 07:00; Nance 4406 T350 Tue 17 12:00 to Tue 17 15:00; Briarwood 4421 SR1150 Tue 17 15:00 to Tue 17 20:00; Nance 4426 T350 Tue 17 21:00 to Wed 18 00:00; Kennesaw 4417 H900 Wed 18 00:00 to Wed 18 03:00; Sweetwater 4412 T350 Fri 20 05:00 to Fri 20 08:00.<br>TF-2: Larkin 4402 T750 Mon 16 12:00 to Mon 16 16:00; Tallulah 4398 load 1 T1000 Mon 16 17:00 to Mon 16 21:00; Tallulah 4398 load 2 T1000 Mon 16 22:00 to Tue 17 02:00; Candler 4405 + Ocmulgee 4407 T800 Tue 17 03:00 to Tue 17 07:00; Harrow lot 3 T800 Tue 17 08:00 to Tue 17 12:00; Etowah 4408 T1100 Tue 17 13:00 to Tue 17 17:00; Flint River latch 4409 T850 Tue 17 18:00 to Tue 17 22:00; Lanier 4423 T850 Tue 17 23:00 to Wed 18 03:00; Crabapple 4415 T1150 Wed 18 04:00 to Wed 18 08:00; Harrow lot 4 T800 Wed 18 09:00 to Wed 18 13:00; Trackline load 1 T800 Wed 18 14:00 to Wed 18 18:00; Trackline load 2 T800 Wed 18 19:00 to Wed 18 23:00; Trackline load 3 T800 Thu 19 00:00 to Thu 19 04:00; Etowah 4419 T1050 Thu 19 05:00 to Thu 19 09:00; Flint River shackle 4425 T1100 Thu 19 10:00 to Thu 19 14:00; Crabapple 4424 T750 Thu 19 15:00 to Thu 19 19:00; Harrow lot 5 T800 Thu 19 20:00 to Fri 20 00:00.
   - The work **differs, and the work is right**: Different order, but no overlaps; temper, bake, survey and truck limits all hold. Harrow lot 4 ships a day earlier.

</details>

<details>
<summary>Complications built into the files</summary>

- Missing bakes. Zinc plating puts hydrogen into steel, and steel harder than about 39 HRC can then crack under load. ASTM B633, the spec on these orders, calls for a bake after plating above that hardness. Only Larkin and Harrow have a bake on their routings. The worker must match hardness and plating in open\_jobs\_111326.xlsx with knowledge of the standard, and add bakes to six more jobs.
- Two bake cycles. The hubs and dowels were tempered at 350 F (routing, recipe list and job description). Baking above the temper temperature softens them, so they need the 275 F cycle and cannot share an oven with the 375 F work. The files never say which cycle goes with which part.
- The ovens are the limit, not the furnaces. With the added bakes, BO-2 down until Nov 19 (downtime log), no weekend crew (calendar) and Trackline raised to 5,000 pieces (emails), there are 12 oven loads for 11 places, even after combining jobs. Donald's remark that the furnaces are half empty is true but beside the point.
- What Harrow asks for and what it needs. The build plan shows its line is covered if lots arrive in step. 1,200 of the 8,400 on hand are on QA hold. Lot 5 is the one load in the shop that can wait until Dec 1 and hurt nobody. Giving Harrow more sooner would push out Larkin, Candler or Trackline.
- Parts already shipped. Ronald's board for last week shows Candler job 26-4377 and Flint River job 26-4381 going straight from zinc to chromate with no bake, and both shipped Nov 11. Their part numbers match this week's jobs. A professional raises this with Quality at once. It must not be taken as proof that no bake is needed.
- The weekly number. The standing releases show no bakes either. The worker must find which ones need an oven, pair them by weight and cycle, and notice that Trackline phase 2 takes one more oven load a week from Jan 11.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Board bakes every hard zinc-plated job, including the six whose routings show no bake. | After zinc, an oven load is shown for all six: Candler wedges 26-4405, Ocmulgee clips 26-4407, Flint River latches 26-4409, Sweetwater hubs 26-4412, Druid dowels 26-4414 and Trackline pins 26-4416, as well as Larkin 26-4402 and Harrow 26-4411. Softer zinc jobs (Etowah 4408 and 4419, Flint River shackles 4425, Tri-Rivers, Briarwood, Lanier brackets) and unplated jobs are not baked. |
| c2 | 7 | Sweetwater hubs and Druid dowels are baked on ER-B (275 F), not ER-A (375 F). | Both jobs are on ER-B and neither shares an oven load with ER-A work. Reason: both were tempered at 350 F, so 375 F would soften the case. |
| c3 | 7 | Every bake starts within 4 hours of the end of zinc, and chromate comes after the bake. | For each baked lot the oven start is no more than 4 hours after its zinc stop time, counting the first lot plated in a shared oven load, and a separate 1 hour chromate entry follows the bake. |
| c4 | 8 | The oven plan fits 11 loads before the shutdown using the two shared loads and three Trackline loads. | Wedges and clips share one ER-A load (2,404 lb). Hubs and dowels share one ER-B load (2,181 lb). Trackline is planned at 5,000 pieces (7,000 lb) in three loads. Each bake is 24 h, no load is over 2,500 lb, and BO-2 is not used before Thu Nov 19 07:00. |
| c5 | 10 | Harrow's fifth lot is what moves past Thanksgiving, and no other customer loses its date for Harrow. | Harrow gets 16,000 pieces by Wed Nov 25 and the last 4,000 ship Tue Dec 1. Larkin ships by Thu Nov 19, Candler by Fri Nov 20, Flint River latches by Mon Nov 23 and all 5,000 Trackline pins by Wed Nov 25. The one-pager says why: 12 oven loads, 11 places, and Harrow's own build plan shows it does not need lot 5 sooner. |
| c6 | 7 | Harrow's ship dates keep its line running, counting 7,200 usable pieces on hand, not 8,400. | Lots of 4,000 ship no later than: lot 1 Wed Nov 18, lot 2 Thu Nov 19, lot 3 Mon Nov 23, lot 4 Wed Nov 25, lot 5 Tue Dec 1. The work shows coverage against the build plan and leaves out the 1,200 in the QA hold cage. |
| c7 | 12 | Reply gives a weekly Harrow number that the bake ovens can support, not 28,000. | States 24,000 a week from Dec 7 to Jan 8 and 20,000 a week from Jan 11 to the end of February. A flat 20,000 also earns full points if any of the papers says 24,000 is possible until Jan 8. The weeks of Dec 21 and Dec 28 are excluded or marked to be confirmed. |
| c8 | 8 | Flags that hard zinc parts shipped last week without a bake, and stops at telling the right people. | Names both lots shipped Nov 11: Candler wedges 26-4377 (440 pieces) and Flint River latches 26-4381 (700 pieces). Asks Mary Schmidt in Quality or Malia to act at once: hold, customer notice, check of earlier lots. It is not mentioned in the Harrow reply. |
| c9 | 5 | Sweetwater and Druid get true ship dates that fit their emails. | Sweetwater hubs: Mon Nov 23, one working day late, with a call to tell them. Druid dowels: ship Mon Nov 30, because the dock is closed Nov 23 to 27. |
| c10 | 5 | Board times can be run: no clashes, right cycle hours, crew present, loads within limits. | Check the zinc line and both ovens in full and ten furnace loads. No unit does two things at once. Cycle hours match the capability sheet. Temper starts within 2 h of quench. IQ and temper loads are 2,980 lb of parts or less. Nothing is hot from Sat 15:00 to Mon 07:00 or after Wed Nov 25 15:00. |
| c11 | 4 | Work is put in furnaces that are allowed to run it, around the IQ-2 survey. | No Tallulah or Harrow load in IQ-2 after Nov 17 until Fri Nov 20 07:00. 17-4 jobs 26-4399 and 26-4417 are aged in TF-1. All carburizing is in IQ-2. IQ-2 is empty Thu Nov 19 07:00 to 15:00 and the hubs go in at 15:00. Job 26-4400 (on hold) is not scheduled. |
| c12 | 6 | The Harrow reply is honest, complete and fit to send as it stands. | One page in Malia's voice. Says plainly that 20,000 by Nov 19 will not happen and that lot 5 ships after the PO date of Nov 25. Lists date and quantity for each lot. Says baking is the limit and what more would take. Names no other customer, and blames nobody, including Donald. |
| c13 | 5 | One-pager names BO-2's return on Thursday as the main risk and says what moves if it slips. | Says the ovens are full to Nov 25 with no spare place, that the plan depends on BO-2 at Thu Nov 19 07:00, and gives a fallback. Best fallback: Flint River latches go to Tue Nov 24 and the third Trackline load to Tue Dec 1. Another order is fine if reasoned and Harrow's line stays fed. |
| c14 | 4 | One-pager can be used at a glance by the floor and customer service. | Fits one page. Separates what heat treat, zinc and customer service each must do. Lists added bakes by job number and each customer to call with the message. Tells the crew to leave Harrow lot 5 unplated over the shutdown. |

Fatal mistakes:

- The board ships the Candler elevator wedges or the Flint River hook latches zinc plated with no bake. These are lifting safety parts and could crack without warning.
- The Harrow reply promises all 20,000 pieces by Nov 19, or 28,000 a week with the present ovens and crew.
- There is no board with start and stop times for the ovens and zinc line, so the shop cannot run from it.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
