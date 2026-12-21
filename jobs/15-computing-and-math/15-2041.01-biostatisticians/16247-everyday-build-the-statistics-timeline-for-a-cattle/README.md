# Build the statistics timeline for a cattle trial

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Biostatisticians](../README.md) › everyday assignment for O\*NET task 16247

> **O\*NET task:** Determine project plans, timelines, or technical objectives for statistical aspects of biological research studies.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a formula-driven Excel timeline for the statistical work on a feedlot cattle drug trial, and say whether the April 2027 submission date holds. |
|:---|:---|
| Employer (invented) | Llano Crest Animal Health, Lubbock, TX |
| To hand over | Excel workbook |
| Time a person needs from scratch | **12 hours** (three estimates: 11, 12, 13) |
| Left for a person after the AI | **50 minutes**, so 93.1% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 45 minutes, 50 minutes, 52 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#lcr418-biometrics**, Tue 18 Aug 2026
>
> **Lori Banks** 8:14 AM  
> Aisha, I need the Biometrics timeline for F-26-02, from now through submission of the Effectiveness technical section. Curtis takes it to the study team Friday.
>
> **Lori Banks** 8:15 AM  
> One Excel workbook. Same tabs as Tunde's for the dose confirmation study: Milestones, Schedule, Gantt, Assumptions and risks. He typed his dates in by hand. Please drive yours with formulas, so when enrollment slips we change the last-animal date and the rest moves.
>
> **Curtis Reynolds** 8:21 AM  
> Product committee has seen Fri 16 Apr 2027 for the submission. Does it hold?
>
> **Lori Banks** 8:24 AM  
> Do it at the standard durations in WI-BIO-014 first and tell him straight. If it misses, add a second plan that makes the date using the shortening options in the WI, and say which ones you'd use and why. Use the durations people gave at kickoff where they gave one. Count from tomorrow, Wed 19 Aug.
>
> **Curtis Reynolds** 8:26 AM  
> Also want to see where the masked pooled check lands against the end of enrollment. And what one lost week of enrollment does to the submission date. Clovis worries me.
>
> **Lori Banks** 8:29 AM  
> Put those answers on the Milestones tab, one printed page. Curtis will be reading it out, so keep it plain. Critical path marked on the Schedule please.
>
> **Lori Banks** 8:30 AM  
> Files are in the channel: protocol synopsis, kickoff minutes, the WI, Curtis's enrollment projection, your output list, the resource calendar and Tunde's old timeline. Call it LCR418-F-26-02_Biometrics_Timeline.xlsx.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Biometrics\_Resource\_Calendar\_FY27.xlsx](inputs/Biometrics_Resource_Calendar_FY27.xlsx) · Excel workbook, 8 KB
- [F-26-02\_Enrollment\_Projection.xlsx](inputs/F-26-02_Enrollment_Projection.xlsx) · Excel workbook, 9 KB
- [F-26-02\_Kickoff\_Minutes\_2026-08-13.docx](inputs/F-26-02_Kickoff_Minutes_2026-08-13.docx) · Word document, 39 KB
- [F-26-02\_Output\_List.xlsx](inputs/F-26-02_Output_List.xlsx) · Excel workbook, 7 KB
- [LCR418-D-25-01\_Biometrics\_Timeline.xlsx](inputs/LCR418-D-25-01_Biometrics_Timeline.xlsx) · Excel workbook, 12 KB
- [LCR418-F-26-02\_Protocol\_Synopsis\_v2.0.docx](inputs/LCR418-F-26-02_Protocol_Synopsis_v2.0.docx) · Word document, 39 KB
- [WI-BIO-014\_Planning\_Durations\_revD.pdf](inputs/WI-BIO-014_Planning_Durations_revD.pdf) · PDF, 42 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LCR418-F-26-02\_Biometrics\_Timeline.xlsx](output/LCR418-F-26-02_Biometrics_Timeline.xlsx) · Excel workbook, 103 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Lori, Curtis, the F-26-02 Biometrics timeline is ready for Friday. I checked its dates against a separate calculation, including several changes to the last-animal date, and they matched.
>
> **Does Fri 16 Apr hold?** Not at standard durations. The standard plan submits on **Tue 11 May 2027**, 17 working days late. The shortened plan submits on **Fri 9 Apr**, 5 working days early.
>
> **Which options?** I used all three:
> - **A:** clean the data site by site.
> - **B:** pre-write the Statistical Report from the dry run.
> - **C:** draft the study report while the Statistical Report is in review.
>
> C with only A or only B also makes the date (15 or 16 Apr), but not if enrollment loses a week.
>
> **Masked pooled check:** The decision meeting is Mon 9 Nov, 4 working days before the last animal enrolls on Fri 13 Nov. By then 384 of 400 animals are in and only Clovis is still enrolling. Adding animals would mean restarting the other four sites. I estimate that takes about two more weeks, which puts the shortened plan at 28 Apr.
>
> **One lost week of enrollment:**
>
> | | No loss | One week lost | Two weeks lost |
> |---|---|---|---|
> | Standard plan | 11 May | 12 May | 17 May |
> | Shortened plan | 9 Apr | 16 Apr, nothing to spare | 28 Apr |
>
> The standard plan moves only one day for the first week because Maria's March leave absorbs the rest.
>
> **Biggest risk besides Clovis:** The shortened plan has no slack in the SAP or programming. Tunde's dry run finished 6 working days late; the same again puts us at 26 Apr.
>
> **Needed on Friday**
> - **Clyde:** confirm site-by-site cleaning.
> - **Maria and Lori:** agree that the study report draft starts 18 Feb, before the Statistical Report is signed.
> - **Curtis:** decide whether the first four sites stay on call until 9 Nov.
> - **Lori:** can Kenneth go to 60% in November and December, and Oscar to 50% in December? That gives the dry run 5 days of slack.
>
> **Using the workbook**
> - When enrollment slips, change the yellow last-animal date at the top of the Schedule. If the slip comes before 200 animals are in, change the 200th-animal date too.
> - I added a fifth tab, Workings, for the calendars, programming effort and what-if runs behind the formulas.
> - The 5 days for the critical-variable list (needed for option A) is my estimate; the WI gives none.
> - Dates quoted in the assumptions and risks text do not update.
>
> The file is `output/LCR418-F-26-02_Biometrics_Timeline.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 50 minutes | 2 | 2 |
| Without it | 25 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The dates follow the company's rules and move correctly when enrollment slips. The front page answers Curtis's questions truthfully for Friday. The one fixed answer says it is as of 19 August, and the other faults change no decision.
- **Nothing** (the middle answer). Every question is answered correctly for Friday's meeting, and dates move when enrollment slips. The one typed answer is marked as of 19 August, and the spare-days slip appears only after later delays without affecting submission dates.
- **Nothing**. It answers every question plainly on one page, and the submission dates move correctly when enrollment slips. The one fixed sentence is labelled as of 19 August, and the spare-days slip changes no date or decision.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **25 minutes**. Replace the typed verdicts in the options answer with a formula reading the submission dates already calculated for each option combination, then test it with enrollment one and two weeks later.
- **25 minutes** (counts). Replace the typed answer on the Milestones tab with a formula that words it from the what-if dates already calculated, then test it with enrollment slipped one and two weeks.
- **30 minutes**. Replace the typed answer, and the "recommended" label below it, with formulas using the submission dates already calculated for each option combination, then test with enrollment slipped one and two weeks.

**Confirmed mistakes**

Mistakes that matter:

1. The answer on which shortening options to use is typed text. If enrollment slips a week, it still says option C with only A or only B makes the date, while the table below it says both miss. It should update with the dates. *(does not work)*

Slips that would do no harm:

1. The front page says nothing makes 16 April without option C and that the table below shows this. The table leaves out A alone, B alone and A with B. The claim is true, but its proof is only on the Workings tab. *(missing)*
2. If enrollment slips two or three weeks, the spare days shown for the last-animal row are wrong: 0 and -5 instead of 5 and 0. The formula mishandles a last observation that falls in the winter shutdown. Submission dates stay correct. *(does not work)*

The verdict: The dates are right, and the plan says plainly that 16 April fails at standard durations but holds with all three shortening options. The main weakness is a typed front-page answer that contradicts its own table once enrollment slips.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | better | about the same | better |
| What it does best | Both plans run on formulas with correct holidays, leave and effort-based programming, and the front page tells Curtis plainly that April fails without shortening. | Changing the last-animal date correctly moves both plans, and the front page answers every question with the right dates, holidays, leave and programming effort included. | Dates are correct, formula-driven and respect leave, holidays and programming effort, with every question answered plainly on one printed page. |
| What holds it back | The answer on which shortening options to use is typed text, so it goes stale and contradicts the table once enrollment slips. | The answer on which shortening options to use is typed text, so it goes stale and contradicts the table once enrollment slips. | The answer on which shortening options to use is typed text, so it goes stale and contradicts the table once enrollment slips. |
| Why this grade | I recounted the main dates by hand and they hold. It answers every question on one page, moves when enrollment slips, and flags the dry-run risk. One typed answer needs fixing, but most professionals would deliver less. | The submission dates checked out, including when I slipped enrollment by one to three weeks. It says plainly that April fails at standard durations and shows what rescues it. One typed answer, labelled as of 19 August, does not update. | It says plainly that the date fails on normal timings, shows a workable faster plan, and recalculates when enrollment slips. One typed answer will go stale, but Friday's figures are right and most professionals would miss more. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Friday's answers and dates agree with the source files, and submission dates move correctly when enrollment slips. The faults are in wording and one spare-time figure, appear only after later changes, and would not alter any decision.
- **Nothing** (the middle answer). Friday's answers and dates are right, follow the company's rules, and move when enrollment slips. The faults are a few sentences that go stale in later what-if cases; the key one is dated 19 August, and submission dates stay correct.
- **Nothing**. Every date and answer Curtis needs on Friday is right, and the dates move correctly when enrollment slips. The faults are odd wording and one spare-time figure after later changes; they mislead nobody about the submission date.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **45 minutes**
  - Replace the typed answers on the Milestones page with formulas reading the existing what-if results, test them with slipped dates, and correct the message's warning about text that doesn't update. (35 minutes)
  - Correct the day-count formula, which miscounts because 27 November is a company holiday, so a decision after enrollment ends reads "after", then retest with one- and two-week slips. (10 minutes)
- **50 minutes** (counts)
  - Make the typed answers about options, animals enrolled and programming slack update from the dates, or label them as fixed, then test with slips and correct the message's warning. (40 minutes)
  - Correct the day-count formula to compare the two dates directly, so a decision after enrollment ends reads "after" even across a holiday, then test with a two-week slip. (10 minutes)
- **52 minutes**
  - Turn the typed claims about options, animals enrolled and programming slack on the Milestones page into formulas or clearly dated statements, test with slipped dates, and correct the message's warning. (40 minutes)
  - Make the wording compare the two actual dates, so a decision falling after the last enrollment says "after" even across a holiday or weekend, then test it with slipped dates. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Some answers on the page Curtis reads out are typed text. After a one-week slip it still says two options can make 16 April, while the table below shows they miss. The message warns only about text on another tab. *(does not work)*
2. If enrollment slips two weeks, the page says the pooled check decision on 30 November is "0 working days before" the last animal enrolls on 27 November. The decision is actually after enrollment ends. *(does not work)*

Slips that would do no harm:

1. Switching off a shortening option leaves the team requests wrong. Clyde's reads "list by not used", and the study report draft is said to start before a report that is already signed. These requests should change or disappear. *(does not work)*
2. If the last animal enrolls on 4 December, the schedule shows minus five days of spare time on that row, as if it were late. It should show zero. The submission dates stay correct. *(does not work)*

The verdict: The dates, options and critical path are right, and the answers are plain and fit one page. The weak spot is updating: when enrollment slips, the dates move but some sentences Curtis would read out do not, and become wrong.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | about the same | about the same |
| What it does best | It answers the 16 April question plainly, with correct formula-driven dates that respect leave, holidays, part-time effort and the kickoff durations. | Every key date is right, allows for leave, holidays and programming effort, and moves correctly when the last-animal date changes. | It gives correct, formula-driven dates for both plans and tells Curtis plainly that 16 April holds only with the shortening options. |
| What holds it back | Some answers on the Milestones page are typed text, so they contradict the recalculated table once enrollment slips. | Some sentences on the read-aloud page are fixed text, so after an enrollment slip they can contradict the updated table beneath them. | Some answers on the page Curtis reads aloud are typed text, so they go wrong once enrollment slips and the dates move. |
| Why this grade | Friday's dates and answers are right, both plans recalculate, and the risks are well chosen. Some typed sentences go stale after a slip and need fixing, but most professionals would leave bigger gaps in this schedule. | Friday's answers are correct and plainly stated: the date misses at standard durations and holds with three shortcuts. The schedule recalculates properly. Some page wording goes stale after a slip, but the dates stay right. | Friday's dates are right, and leave, holidays and programming effort are handled properly. Every question is answered on one page, with slip scenarios. A few sentences go stale after a slip, but the submission dates still update correctly. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 39 tasks in independent Python code from the WI, kickoff minutes, projection, output list and resource calendar. Every standard and shortened finish date matched, including 11 May and 9 Apr 2027.
- Recounted programming effort: 7 datasets and 32 outputs give 11.5, 9.0, 15.5 and 11.5 person-days. With monthly allocations and PTO, the dry run is accepted 20 Jan 2027. Matches.
- Recalculated the option table (A+C, B+C, A+B+C) for 0, 1 and 2 lost weeks. All dates match. A+B without C gives 29 Apr, so the claim that C is needed is right.
- Checked the pooled check: 200th animal 16 Oct, Day 14 on 30 Oct, decision 9 Nov. 384 of 400 are enrolled by then and only Clovis is still open. Correct.
- Checked the dry run 6 days late (26 Apr), extra programmer time (dry run accepted 13 Jan, 5 days of slack), and one more day lost after the first week costing 6 days. All correct.
- Changed the last-animal date (7 values), the 200th-animal date, the option switches and some actual finishes in LibreOffice. Schedule dates matched my model in every last-animal, 200th-animal and option-switch case, with no formula errors after the actual-finish entries.
- Pushed 9 tasks to their stated slack and one day beyond. Submission moved exactly when the Slack column said it would.
- Checked the critical path flags, rule checks, owners, predecessors, PTO backups and holidays against the inputs. No errors at the base dates.
- Looked at the page images: Milestones fits one page, and both Gantt charts agree with the Schedule.
- Read the Milestones answers again after simulated slips. Some wording did not update or was wrong (reported).

Inspector 2:

- Built an independent schedule model in Python (holidays, leave, programming effort spread by month). Every task finish in both plans matched, with submission on 11 May and 9 Apr 2027.
- Recalculated programming effort from the output list: 27.0 production and 20.5 QC person-days, with the dry run accepted 20 Jan 2027. Matches.
- Recalculated the options table for no loss, one week lost and two weeks lost. All 12 dates match, and no option set without C makes 16 Apr.
- Checked the pooled check against the enrollment projection: 220 animals by 16 Oct, decision 9 Nov, 384 of 400 in, 4 working days before the last animal. Correct.
- Recalculated the late dry run (26 Apr) and the extra-allocation case (acceptance 13 Jan, 5 days of slack). Both correct.
- Recalculated the workbook with 12 changed inputs (last-animal date, 200th animal, start date, options off, an actual finish). Task finishes matched the independent model each time and no formula errors appeared.
- Pushed each task from the SAP draft onward late by its slack, then by one day more. Submission moved only when expected; task B is measured to its own deadline.
- Compared every Gantt cell with the Schedule dates. No differences.
- Checked owners, durations, kickoff overrides (12 and 8 days), leave and fixed rules against the inputs. Correct.
- Rendered the print pages. Milestones fits one page, and the critical path is marked on the Schedule and Gantt.
- Read the Milestones text after changing dates and options. Some sentences are typed in and go stale.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. At standard durations the submission lands on Tue 11 May 2027, so Fri 16 Apr 2027 is missed by 17 working days. Path: last animal enrolled Fri 13 Nov (Clovis) + 28 days = last observation Fri 11 Dec 2026; data entry to 18 Dec; cleaning to 19 Jan (seven-day winter shutdown); population memo 27 Jan; lock 29 Jan; full TLF 16 Feb; Statistical Report signed 15 Mar; study report draft (12 days, Maria out 15-19 Mar) 22 Mar to 7 Apr; review 14 Apr; QA 26 Apr; signed 29 Apr; 8 days publishing to 11 May.
   - The work **agrees**
2. Options in WI section 5: B + C gives exactly Fri 16 Apr with no spare days, and the report draft ends 12 Mar, the last day before Maria's PTO. A + C gives 15 Apr. A + B + C gives Fri 9 Apr, 5 working days early. No single option works (A 5 May, B 6 May, C 29 Apr), nor does A + B (29 Apr). C is needed in every plan that makes the date. A + B + C, or B + C or A + C with the thin margin stated, are defensible.
   - The work **agrees**
3. Programming effort before lock: datasets 3 complex + 4 standard = 11.5 person-days production and 9 QC; 32 outputs (12 unique tables, 10 repeat tables, 2 figures, 8 listings) = 15.5 production and 11.5 QC. Spread at the monthly allocations, datasets finish production about 27 Oct and QC 23 Nov; TLF production about 21 Dec and QC about 6 Jan 2027 (a day or two either way for rounding).
   - The work **agrees**
4. Dry run accepted about Wed 20 Jan 2027, 5 working days before lock sign-off must begin (28 Jan) in the standard plan. With option A, the population memo is also signed on 20 Jan, so the programming chain and the cleaning chain are both critical, and lock is Fri 22 Jan instead of Fri 29 Jan.
   - The work **agrees**
5. Masked pooled check: cumulative enrollment passes 200 in the week of 12 Oct (220), so Day 14 is complete Fri 30 Oct; data cut 2-4 Nov, summary 5-6 Nov, decision Mon 9 Nov. That is 4 working days before enrollment ends on Fri 13 Nov, with four of the five sites already finished, so an increase would mean reopening sites.
   - The work **agrees**
6. One lost week of enrollment (last observation 18 Dec): the standard plan moves only one working day, to Wed 12 May, because the wait for Maria's return absorbs the rest. A + B + C moves from 9 Apr to exactly 16 Apr. B + C moves from 16 Apr to 30 Apr because the report draft then runs into Maria's PTO.
   - The work **agrees**
7. Randomization lists must reach dispensers by Fri 4 Sep (fifth working day before 14 Sep, with Labor Day). Specification 19-21 Aug; Tunde is out 24-26 Aug; lists 27 Aug to 1 Sep; released Wed 2 Sep, 2 working days spare. SAP approved Wed 16 Sep, well before the 2 Nov data cut.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
