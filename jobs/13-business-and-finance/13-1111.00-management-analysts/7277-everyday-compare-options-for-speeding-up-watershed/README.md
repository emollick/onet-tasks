# Compare options for speeding up watershed permits

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Management Analysts](../README.md) › everyday assignment for O\*NET task 7277

> **O\*NET task:** Analyze data gathered and develop solutions or alternative methods of proceeding.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Test three ways of speeding up permit decisions, alone and combined, against a year of actual permits, and recommend one in an Excel workbook. |
|:---|:---|
| Employer (invented) | Webber Creek Watershed District, Minneapolis, MN |
| To hand over | Excel workbook with a one-page options comparison and live permit-by-permit working |
| Time a person needs from scratch | **20 hours** (three estimates: 20, 20, 22) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **WEBBER CREEK WATERSHED DISTRICT: WORK ORDER 26-0412**
>
> **Opened:** Fri 12/11/2026, 11:52 a.m.  
> **From:** Lori Lane, Administrator  
> **Assigned to:** Sanjay Hunt, Program Analyst  
> **Due:** Thu 12/17, noon  
> **Subject:** Permit turnaround options for the Permit Committee
>
> Sanjay, typing this between meetings.
>
> The Permit Committee meets Mon 12/21 and wants numbers on the three ideas in the 11/17 notes: I sign the small permits, a second meeting each month, Jacob does the single-family erosion reviews in house. Run each one, and the combinations worth looking at, against the permits we actually decided at the December 2025 through November 2026 meetings. How long would each permit have taken, how many extension letters, what would it cost a year at 2027 rates compared with now.
>
> I need one Excel workbook.
>
> - Front tab is what Doris puts in front of the committee. One printed page. Today and the options side by side against the committee's goals, outside spending and staff time on separate lines, and which one you'd go with and why in a few sentences. Also show how much of today's time is just waiting for a meeting. Sandra asked.
> - Behind it, the permit-by-permit working. Keep the formulas live and the assumptions in one place. Alan will ask "what if Lori takes a week to sign" and I want to change a number and see it move.
>
> If last year's log doesn't settle something, make the call and write it on the assumptions tab.
>
> Attached:
> - permit_log_2026-12-08.xlsx (second tab explains the columns)
> - permit_committee_notes_2026-11-17.docx
> - bishop_email_2026-12-02.eml (what I can and can't sign)
> - inhouse_shadow_reviews.xlsx (Jacob's log)
> - rates_and_times_2027.xlsx
> - board_calendar_2026.pdf
>
> Thanks. Lori

Files that came with it ([all of them as text](inputs-as-text.md)):

- [bishop\_email\_2026-12-02.eml](inputs/bishop_email_2026-12-02.eml) · email, 2 KB
- [board\_calendar\_2026.pdf](inputs/board_calendar_2026.pdf) · PDF, 3 KB
- [inhouse\_shadow\_reviews.xlsx](inputs/inhouse_shadow_reviews.xlsx) · Excel workbook, 6 KB
- [permit\_committee\_notes\_2026-11-17.docx](inputs/permit_committee_notes_2026-11-17.docx) · Word document, 37 KB
- [permit\_log\_2026-12-08.xlsx](inputs/permit_log_2026-12-08.xlsx) · Excel workbook, 28 KB
- [rates\_and\_times\_2027.xlsx](inputs/rates_and_times_2027.xlsx) · Excel workbook, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Permit\_turnaround\_options.xlsx](output/Permit_turnaround_options.xlsx) · Excel workbook, 137 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Lori, the workbook is ready. The front tab prints on one page for Doris. The permit-by-permit working, costs and assumptions are behind it.
>
> **I'd go with all three ideas together (A + B + C).** It's the only option that meets all of the committee's goals.
>
> | | Under an acre, decided in 30 days (goal 75%) | Extension letters (goal 13 or fewer) | Outside spending, first year vs. today (limit +\$12,000) | Staff hours vs. today |
> |---|---|---|---|---|
> | Today | 22.8% | 26 | – | – |
> | A: you sign | 66.7% | 20 | -\$6,614 | -25 |
> | B: second meeting | 36.8% | 10 | +\$20,103 | +154 |
> | C: Jacob reviews | 39.5% | 23 | -\$26,672 | +119 |
> | A + C | 78.9% | 20 | -\$33,286 | +94 |
> | **A + B + C** | **79.8%** | **10** | **-\$13,184** | **+248** |
>
> A + B and B + C are on the front tab too. Each misses at least one goal.
>
> - **Sandra's question:** waiting for a meeting takes 20 of today's 47 days, or 43%. For permits under an acre it's 48%.
> - **What the second meeting buys:** on top of A + C it cuts letters from 20 to 10 and gets one more small permit in on time. It costs \$20,103 in outside spending and 11 more meeting nights a year. If the managers won't do that, A + C is the fallback, but it misses the letters goal.
> - **Alan's question:** change cell B14 on the Assumptions tab from 3 to 5. A + B + C still passes, at 77.2%. At six business days it drops to 74.6% and misses.
> - **Jacob's hours:** his busiest month would be 19.5 hours, against his limit of 24.
>
> The calls that matter most (the rest are on the Assumptions tab):
> - Manager per diems count as outside spending, because they are paid by check.
> - Harmon Lake still writes the board packet report on permits Jacob reviews.
> - Jacob takes three business days for a first review and one for a recheck, based on his log. At the slowest times in his log, A + B + C still passes.
>
> **Please check before the 21st:** how long is the written-objection notice period? Your files don't say. Under A + C some permits would be ready to sign about eight days after they're complete. If you have to wait for the period to close, enter its length in B16. I tried 14 and 21 days, and neither changed which goals are met.
>
> The calendar rule matches every decision date in the log except the 3/31 special meeting (26-007) and the tabled permit (26-047), which I set by hand. The 60-day rule gives the same 26 letters.
>
> The workbook is `output/Permit_turnaround_options.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated every option from the original log and the figures match. The one-page summary answers the committee's questions, and changing the signing time works. The two known flaws are small wording points that would not change the decision.
- **Nothing** (counts). I rebuilt the timing, letters and later-year costs from the source files and they matched. The front page fits one sheet and answers the committee. The two known flaws are small and don't affect the recommendation or the one-week signing test.
- **Nothing**. The one-page comparison is clear, matches last year's log and answers every question asked. Changing the signing time to a week works correctly. The two known faults are small and would not change the committee's decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. If the administrator's signing time is set to six or more business days, the front-page text still says the fallback (A + C) misses only the extension-letter goal. It then also misses the 30-day goal, at 73.7% against 75%. *(does not work)*
2. The front page labels 6.0 days as "Applicant answering comments". For eight large permits with two comment rounds, that stretch also includes the engineer's second review. Only the Assumptions tab says so; the printed page should carry a short note. *(wording)*

The verdict: A dependable workbook: the permit counts, timings, costs and recommendation hold up when recalculated, and changing an assumption moves the results. Its only faults are small: one front-page sentence goes incomplete at slow signing times, and one time label is slightly too broad.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | better | better | better |
| What it does best | A live permit-by-permit model reproduces last year's decisions and letters exactly, then feeds a one-page comparison with a clear recommendation and fallback. | It rebuilds last year's 149 decisions and 26 letters exactly, then tests every option with live formulas and a clear recommendation. | The live permit-by-permit model reproduces all 149 actual decision dates and all 26 letters, then tests every combination of the three ideas. |
| What holds it back | The front page is dense, and its fallback wording does not update fully if signing time is stretched to six days or more. | The front page is dense, and its fallback wording does not update if signing takes six or more business days. | The front page is dense, and its fallback wording goes wrong if signing time is set to six or more business days. |
| Why this grade | It tests every option and combination on all 149 permits, keeps outside spending and staff time apart, answers Sandra's and Alan's questions, and records its judgment calls. The two known slips would not change the committee's decision. | The one-page front sheet answers everything the committee asked, the numbers reproduce last year's record, and changing the signing time moves the results. Judgment calls are written down. The known slips are minor and rarely seen. | It answers everything Lori asked on one printable page, with a clear recommendation. The working matches last year's log exactly, the what-if numbers move, and judgment calls are written down. Remaining slips are minor. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the permit results from the original log and they matched. The one-page summary answers every question, and changing the signing time updates it. The slightly overstated applicant time affects neither the meeting-wait figure nor the recommendation.
- **Nothing** (counts). I reworked all eight options from the original log and the results matched. The committee page fits one sheet and answers every question. The slightly overstated applicant time changes no goal, cost, waiting figure or recommendation.
- **Nothing**. Recalculating from the original log gave the same timings and letter counts for every option. The one-page summary answers every question asked. The slightly overstated applicant time affects eight permits and changes neither the meeting wait nor the recommendation.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The committee page gives 6.0 days (13%) as "Applicant answering comments". On eight permits with two comment rounds, that stretch also includes the engineer's second review. Applicant time is therefore somewhat overstated, and only the Assumptions tab says so. *(wording)*

The verdict: The workbook is accurate and ready to use: its results, costs and recommendation match the permit records, and changing an assumption updates everything. The only flaw is a front-page label that counts some engineer review time as applicant time.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | about the same |
| Finish | better | about the same | better |
| What it does best | Its live model reproduces every actual decision date and all 26 extension letters, so the comparison of options can be trusted. | A live permit-by-permit model reproduces last year's 26 extension letters exactly and drives a clear one-page comparison with a supported recommendation. | A live permit-by-permit model reproduces last year's decision dates and all 26 extension letters, then tests every option and combination against the committee's goals. |
| What holds it back | The one-page front tab is dense with small figures, and it labels some engineer review time as applicant time without saying so there. | The committee page is dense, and it labels some engineer second-review time as applicant time without saying so there. | The one-page front tab is dense and in small type, and it slightly overstates applicant time without saying so there. |
| Why this grade | It answers every question on one printable page, recommends clearly with a fallback, and updates when the signing time changes. The results match last year's records, and the only slip found is a minor labelling one. | It answers every question on one printable page, the numbers hold up, and changing the signing time updates everything. It also tests how fragile the recommendation is, which most analysts would skip. Only a harmless labelling slip was found. | It answers everything asked, with correct figures and a clear recommendation plus a fallback. Changing the signing time updates the whole workbook. It flags the one fact missing from the files. Most professionals would check less thoroughly. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 8 scenarios in Python from inputs/ before comparing. Permits in time (26/76/42/45/90/77/70/91 of 114), letters (26/20/10/23/20/10/10/10), average days and longest times all match.
- Calendar rule plus the two exceptions (26-007, 26-047) reproduces all 149 decision dates. The day-60 rule gives exactly the 26 logged letters, permit for permit.
- Who handles what: 114 permits under an acre, 99 Lori can sign, 60 for Jacob, 22 with a recheck. All match the rules in the notes and the Bishop email.
- Costs traced to the 2027 rates sheet: engineer hours (1,081.75 total, 176.5 on Jacob's permits), meetings, per diems, packet reports, one-time costs and staff hours. No errors found.
- Log tab compared cell by cell with the input log: no differences.
- Live test in LibreOffice: changed signing days, Jacob's times, notice period, 1-in-10 wait, packet-report switch and meeting switches. Every recorded What-ifs row reproduced, and the front-page wording updated.
- Sandra's question: waiting for a meeting is 20.4 of 47.3 days (43%), and 19.9 of 41.6 days (48%) under an acre. Both confirmed.
- Jacob's busiest month (April, 19.5 hours) comes from 10 first reviews and 3 rechecks, under his 24-hour limit.
- What-ifs notes confirmed: 12 permits fall on days 55 to 60, and the three second meetings named save no letters.
- Page images: front tab fits one page and is readable, with nothing overlapping. All Checks read OK.

Inspector 2:

- Rebuilt all 149 decisions independently in Python from the log, calendar, notes and Bishop email. Shares within 30 days, letters and average days for today and all seven options matched the workbook exactly.
- Today's baseline: the calendar rule reproduces every logged decision date except 26-007 and 26-047. The past-day-60 rule gives the same 26 permits that got letters.
- Reworked outside spending by hand from the rates sheet: one meeting \$1,827.50, reviews 1,081.75 h at \$172, packet reports, one-time costs and 1-in-10 reviews. Options A, B and C matched to the dollar, and the combination formulas follow the same logic.
- Reworked staff hours from the rates sheet: today 331, A -24.75, B +154, C +118.8. All matched; the combination and dollar-value formulas are consistent.
- Compared the Log tab cell by cell with the source log: 178 rows, no differences. Formulas on the Permits tab are consistent down every column.
- Checked Jacob's shadow log averages (3.125 days, 1.80 h, recheck 0.5 h), the 15-of-16 agreement and the 19.5-hour peak month. All correct.
- Changed inputs and recalculated in LibreOffice: signing days 5, 6 and 10, notice floor 21 and 30, engineer wait, packet report, slow Jacob, three meetings off. The results moved correctly and matched the recorded What-ifs rows tested.
- Checked the What-ifs notes: room for five permits to slip, 12 permits decided on days 55 to 60, three second meetings that saved no letter, 14 of 60 over 30 days on the engineer's timing. All confirmed.
- Waiting share: 20.4 of 47.3 days (43%) overall, and 19.9 of 41.6 days (48%) under an acre. Confirmed from the log.
- Signing rule checked against Doris's and Bishop's lists (variance, floodplain, objection, denial, an acre or more): 99 permits can be signed. Confirmed.
- Rendered the workbook: the committee page prints on one landscape page with goals, outside spending and staff time on separate lines, plus the recommendation and the waiting breakdown. Nothing cut off.
- Compared the figures and claims in message.md with the workbook and my own run. They agree.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Study set is 149 permits decided at the Dec 2025 to Nov 2026 meetings (including one denial and one special meeting); 23 pending, 2 incomplete and 4 withdrawn are left out. 114 are under an acre and 35 are an acre or more. 99 could be signed by the administrator (under 1 ac, no variance, no FP rule, no written objection, not denied). 60 are SFR with EC as the only rule.
   - The work **agrees**
2. Today: median 45 calendar days from complete to decision; 26 of 114 small permits (23%) within 30 days; 26 extension letters (8 small, 18 large), matching the 26 decisions that ran past 60 days.
   - The work **agrees**
3. Waiting for a meeting (engineer's recommendation to decision) has a median of 20 days and takes about 43% of all days from complete to decision.
   - The work **agrees**
4. Small permits decided within 30 days, using 3 business days for sign-off, 3 for Jacob's first review and 1 for his recheck (medians from his log), applicant response time unchanged: A 76/114 (67%), B 42 (37%), C 45 (39%), A+B 77 (68%), A+C 90 (79%), B+C 70 (61%), A+B+C 91 (80%). Only A+C and A+B+C meet the 3 in 4 goal. Treatment of the tabled permit 26-047 can move the options with B by one permit.
   - The work **agrees**
5. Decisions past 60 days (extension letters): A 20, B 10, C 23, A+B 10, A+C 20, B+C 10, A+B+C 10. The goal is 13 or fewer, so only options with the second meeting meet it. The 10 left are all an acre or more.
   - The work **agrees**
6. Yearly change in outside spending at 2027 rates: A about -\$8,500 (99 x 0.5 h x \$172); B +\$21,930 (12 x \$1,827.50); C about -\$27,300 (176.5 engineer hours x \$172, less 10% kept for spot checks); A+B about +\$13,400, over the \$12,000 room; A+C about -\$35,800; B+C about -\$5,400; A+B+C about -\$13,900. One-time: \$1,900 for A and \$650 for C.
   - The work **differs, and the work is right**: It credits the avoided 3/31 special meeting under B, giving +\$20,103, and states this; other lines reconcile.
7. Yearly change in staff time cost, shown separately: A about +\$370, B +\$10,308 (12 x \$859), C about +\$6,400 (about 119 hours for Jacob at \$54), A+B+C about +\$17,100. Jacob's busiest month is April at about 18 hours on the decided permits, inside his 24-hour limit.
   - The work **differs, and the work is right**: Same special-meeting credit gives B +\$9,449; Jacob's 19.5-hour peak also counts open and withdrawn permits.
8. A+B+C is the only option that meets both service goals and stays within the spending limit. A+C is the cheaper fallback but misses the extension letter goal (20 against 13). If sign-off takes 5 business days, A+C falls to about 76% and A+B+C to about 77%, both still over the goal.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
