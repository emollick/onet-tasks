# Write a firmware release readiness standard

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Quality Assurance Analysts and Testers](../README.md) › demanding assignment for O\*NET task 14649

> **O\*NET task:** Develop or specify standards, methods, or procedures to determine product quality or release readiness.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a signed-off standard for deciding when poultry-house controller firmware is ready, test it on past releases, and judge the current candidate against it. |
|:---|:---|
| Employer (invented) | Pond River Controls, Livermore, KY |
| To hand over | Word standard (up to 8 pages), Excel workbook and one-page Word cover letter |
| Time a person needs from scratch | **50 hours** (three estimates: 46, 50, 60) |
| Left for a person after the AI | **55 minutes**, so 98.2% of a person's time is saved (three judges: 55 minutes, 55 minutes, 55 minutes) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Ruben Morales, Live Production Technology Manager, Tradewater Farms  
> **To:** Quality, Pond River Controls  
> **Date:** Monday, 18 May 2026  
> **Subject:** A release readiness standard for the PR-40
>
> Good morning,
>
> Igor tells me you are the one who will be writing this, and I could not be happier. Your people have always been straight with us, and I have not forgotten who was out at Josiah Diaz's farm at two in the morning in February of last year.
>
> Here is what I am hoping you can do. We have 412 houses on your controllers, and our new supply agreement needs a release readiness standard behind it: what has to be true before a PR-40 release goes into our houses, how that is measured, who decides, and what happens when something has to go out in a hurry. It becomes Exhibit D, so Bradley Howard and your own management will both sign it. Please write it so a live production man can follow it.
>
> I would also like to see it tried out. Run your past releases through it and show me which ones it would have stopped and which it would have let go, next to how each one really did in the field. Then do the same for 5.8 as it stands today.
>
> Bradley wrote the two-events-a-year figure in Exhibit C. He would like to know how your standard shows that we will get it. And I will admit I would dearly love to have 5.8 in every house before the July heat, so tell me if that can be done.
>
> Could you send me:
>
> - the standard, as a Word document, eight pages at the most
> - an Excel workbook with the past releases and 5.8 worked through, so our folks can follow the numbers
> - a cover letter to me, one page, in Word, with your answers on 5.8, July and Bradley's figure
>
> Igor has put your company's records in the folder, and I have added our house list and the draft of Exhibit C. Friday the 29th would suit us well.
>
> Thank you for taking this on. Come see us when it is done, and lunch is on me.
>
> Warmly,  
> Ruben

Files that came with it ([all of them as text](inputs-as-text.md)):

- [EN-112\_PR-40\_structure\_note.pdf](inputs/EN-112_PR-40_structure_note.pdf) · PDF, 5 KB
- [Exhibit\_C\_draft\_3.pdf](inputs/Exhibit_C_draft_3.pdf) · PDF, 4 KB
- [QP-14\_Firmware\_Release\_RevC.docx](inputs/QP-14_Firmware_Release_RevC.docx) · Word document, 37 KB
- [change\_log.csv](inputs/change_log.csv) · CSV table, 71 KB
- [defects\_export.csv](inputs/defects_export.csv) · CSV table, 90 KB
- [email\_thread\_files\_and\_5.8\_status.txt](inputs/email_thread_files_and_5.8_status.txt) · text, 3 KB
- [field\_service\_cases.csv](inputs/field_service_cases.csv) · CSV table, 104 KB
- [installed\_house\_days.csv](inputs/installed_house_days.csv) · CSV table, 12 KB
- [release\_register.xlsx](inputs/release_register.xlsx) · Excel workbook, 10 KB
- [test\_case\_catalogue.csv](inputs/test_case_catalogue.csv) · CSV table, 32 KB
- [test\_executions.csv](inputs/test_executions.csv) · CSV table, 1,000 KB
- [tradewater\_house\_list.xlsx](inputs/tradewater_house_list.xlsx) · Excel workbook, 27 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Cover\_Letter\_Ruben\_Morales.docx](output/Cover_Letter_Ruben_Morales.docx) · Word document, 38 KB
- [Exhibit\_D\_Release\_Readiness\_Standard.docx](output/Exhibit_D_Release_Readiness_Standard.docx) · Word document, 44 KB
- [PR-40\_Release\_Trial\_Workbook.xlsx](output/PR-40_Release_Trial_Workbook.xlsx) · Excel workbook, 114 KB

Cover\_Letter\_Ruben\_Morales.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Cover_Letter_Ruben_Morales.docx, page 1" width="300"></a>

Exhibit\_D\_Release\_Readiness\_Standard.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Exhibit_D_Release_Readiness_Standard.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Ruben,
>
> The standard, the workbook and the cover letter are ready.
>
> - **5.8:** It is not ready. It fails four of the six checks:
>   - A late screen change also touched the timers that run fan stages and alarm calls.
>   - 38 tunnel tests have not been run on the rev D board.
>   - The alarm call to the second contact failed 3 times in 14, with no cause found.
>   - Two known faults could leave birds on the wrong fan settings or keep an alarm from being called out.
> - **July:** 5.8 cannot be in every house by then. Up to 40 first houses could start taking it from about 15 June, and the rest would finish in early October. That date depends most on finding the cause of the second-contact failure. Please keep the other houses on 5.6 this summer. The letter gives two habits for your growers that keep its two known faults away.
> - **Bradley's two a year:** The standard does not show you will get it, and no test could. Going by past releases the standard would have let go, about 1.5 events a year is my best estimate, and it could be as high as 2.4.
> - **Past releases:** The standard would have stopped 6 of 15, and those six had 50 of the 63 Class A Events. The nine it let go still had 13 between them. I wrote it knowing that history, so 5.8 is its first fair test.
>
> **Before anyone signs**
> - Exhibit C needs changes. C-4 as drafted would block every release, even a fix. C-5(c) cannot be met, because 42 of your houses have no empty day before 1 July. My suggested wording is in the workbook, but Pond River's management has not agreed to it.
> - The standard asks Pond River for some new work: a test for every change, the first-house stage, and a trial of going back to the old version. Our records don't show that going back has ever been tried, so Igor should confirm it can be done.
>
> **What I need from you**
> - Do you agree to the first-house stage, and which 40 houses would you pick? The workbook's house list shows 43 that fit.
>
> The letter is dated 19 May and uses records as of 18 May. If the code work starts later than 20 May, the dates move with it. The signature lines are blank.
>
> Files are in output/:
> - Exhibit_D_Release_Readiness_Standard.docx
> - PR-40_Release_Trial_Workbook.xlsx
> - Cover_Letter_Ruben_Morales.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **55 minutes**. The standard, the trial and the main answers on 5.8, July and Bradley's figure are sound. But the letter understates faults in the version birds will rely on this summer, and overstates how ready the first houses are.
  - Correct the letter's summer advice: version 5.6 has at least two more open faults, brief fan dropouts and late repeat alarm calls, and say what growers should do about them. (20 minutes)
  - Tell Ruben the 43 houses only have the right equipment; each backup thermostat and alarm dialer still needs testing within 30 days before installation. (10 minutes)
  - Treat the late repeat-call fault as one that stops 5.8, as the standard's own rule requires, and change two faults to three in the letter, message and workbook. (15 minutes)
  - Say in the letter and message that past releases were scored on four of six checks, and that the fifth would have held back most of them. (10 minutes)
- **55 minutes** (counts). The standard, trial and main answers on 5.8, July and Bradley's figure are sound. But the letter understates known faults in the version birds will rely on this summer, and leaves out limits the signers should know.
  - Correct the summer advice on version 5.6 in the letter, message and workbook: add the fan drop-out and late repeat-call faults, and say what growers should do about them. (20 minutes)
  - Treat the late repeat-call fault as a third blocking fault in 5.8, as the standard's own "not sure" rule requires, and correct the workbook, letter and message. (15 minutes)
  - Tell Ruben the 43 suggested first houses still need their backup thermostats and alarm dialers tested within 30 days before installation; none has a recent enough test on record. (10 minutes)
  - Say in the letter and message that past releases were scored on only four of six checks, and that the fifth would have held back most of them. (10 minutes)
- **55 minutes**. The standard, the trial and the answers on 5.8, July and Bradley's figure are sound. But the letter understates known faults in the version birds will depend on this summer, and leaves out limits the customer needs before signing.
  - Tell Ruben in the letter, message and workbook that version 5.6 has two more open faults, brief fan dropouts and late repeat alarm calls, and what growers should do. (20 minutes)
  - State in the letter, message and workbook summary that past releases were scored on only four of six checks, and the fifth would probably have held back most of them. (10 minutes)
  - Count the late repeat-call fault as a third fault blocking 5.8, as the standard's own rule requires, in the workbook, letter and message. (15 minutes)
  - Explain that the 43 candidate houses have the right equipment, but their backup thermostats and alarm dialers must be tested within 30 days before installation. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The letter tells Ruben to stay on version 5.6 this summer because it has two known faults that good habits avoid. At least two more are open in 5.6: fans dropping out for minutes after a profile load, and late repeat alarm calls. Habits prevent neither. *(fact or figure)*
2. Ruben is told 43 houses fit the first-house stage. The standard requires the backup thermostat and alarm dialer to be tested within 30 days before installation. Every recorded thermostat test is too old and no dialer tests are listed, so none qualifies yet. *(reasoning or advice)*
3. The letter and message say the standard stops six past releases and lets nine go. Only four of the six checks were scored. The workbook admits a fifth would have held back most releases, but Ruben and Bradley are not told this. *(missing)*
4. The standard says a fault that might add up to ten minutes' delay must stop a release. The late repeat-call fault is rated "Borderline" and left out, so Ruben hears of two blocking faults in 5.8 when there are three. *(reasoning or advice)*

Slips that would do no harm:

1. The workbook summary says known faults could leave birds "without fans". The fan fault actually runs the fans on factory settings instead of the grower's, as the letter and the other sheets correctly say. *(wording)*
2. For release 4.9 the workbook says 16 heat tests never ran on the older board. One of them later ran and passed, so the count is 15 not run and 493 passed. The release is still stopped. *(fact or figure)*

The verdict: The standard is clear and usable, and the answers on 5.8, July and the two-a-year figure hold up against the records. But the letter understates the faults in 5.6, offers first houses that do not yet qualify, and overstates how fully past releases were tried.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It finds the real reasons 5.8 is unsafe, including a timer change hidden in a screen edit, and turns them into plain, checkable rules. | It gets the hard answers right: 5.8 is stopped for real hidden reasons, July is refused with house counts, and Bradley's figure is called unprovable. | It finds why 5.8 is unsafe despite a 99.1 percent pass rate, and turns that into six plain checks a farm manager can follow. |
| What holds it back | The letter understates the faults still open in 5.6, telling Ruben two good habits are enough to cover them this summer. | The letter understates the known faults in 5.6, telling Ruben good habits cover them when at least two others remain open. | The letter tells Ruben good habits avoid the two known faults in 5.6, leaving out other open faults that habits cannot prevent. |
| Why this grade | Ruben gets a signable standard, a traceable trial and honest answers on 5.8, July and Bradley's figure. Most professionals would miss some hidden causes. The understated 5.6 faults and unscored fifth check need correcting, but the main decisions hold. | The standard is plain and signable, the trial traces to records, and the main answers are honest and correct. The letter leaves out some known faults and limits, but fixing those takes a few sentences and changes no decision. | The main answers are right, honest and traceable: 5.8 stops, July is impossible, two events a year cannot be proven. The letter overstates 5.6's safety and first-house readiness, but these are fixable and most professionals would miss more. |

<details>
<summary>1 report that did not hold when checked</summary>

- It says the three hurry releases went out "18, 18 and 23 days after the first report". Those days are counted from when the internal fault record was opened. Counted from the first field case, which is what the C-6 clock runs on, they are 19, 19 and 24 days.
  - Dropped: The log gives event dates, not report dates. The 18, 18 and 23 days run from the recorded fault report dates, as the workbook's own column shows.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recounted Class A Events from field\_service\_cases.csv (software, birds in house, ventilation/heat/alarm, 10 min or more, no duplicates): 63 in total. Split by release, birds lost (25,675) and the 12 Tradewater events all match.
- Recomputed house-days by version: 1,365,698 bird house-days, share 0.7499, and 30,136 tunnel days on 5.6. All match.
- Rebuilt Checks 2 and 3 from the last attempt per test and board in test\_executions.csv. Due, passed and not-run counts match for all 16 releases, including 38 not run on rev D and ALM-010 failing 3 of 14 on rev C.
- Listed every commit after the fully tested build and checked its files against EN-112. The late control-code changes on 4.8, 5.3, 5.4 and 5.8 are right, and 5.8 has 23 control-code changes.
- Checked the dates of the 16 event-causing faults against GA dates. The Check 4 results for past releases match.
- Traced open faults in the 5.8 and 5.6 code to their root-cause commits. Found open 5.6 faults the letter leaves out, and one 'borderline' fault not scored as the standard requires.
- Recalculated house windows: 370, 310 and 189 houses can be done from the three start dates, and 42 have no window. All match. The 25-a-day weekday limit does not bind.
- Checked the 43 first-house candidates against D-6. None has a backup test within 30 days of 15 June.
- Recomputed the two-a-year statistics: 1.50, 2.39, 19 percent, 1.5 years and 38.6 bench-years. All match.
- Simulated first-house accumulation: 1,500 bird house-days is reached around 9 August, so the mid-August date is reasonable.
- Compared Annex 1 with the EN-112 file table. It matches.
- Viewed the letter page, all six Exhibit D pages and the first workbook sheets. The standard is 6 pages and the letter is 1 page, with no layout faults found.

Inspector 2:

- Recounted Class A Events from field\_service\_cases.csv under C-1 and C-2 (software, birds in house, 10 minutes or more, no duplicates): 63 in total, 12 at Tradewater. Every per-release count, bird-loss figure and bird house-day total matches the workbook.
- Checked the workbook's Field events, House-days and House list rows against the input files: no copy errors. No formula error values.
- Rebuilt Check 1 from change\_log.csv and the test builds: late control-code changes are in 4.8, 5.3, 5.4 and 5.8 only, as stated.
- Rebuilt Checks 2 and 3 from test\_executions.csv: all due, passed and not-run counts match except 4.9, where 15 tests were not run, not 16. The ALM-010 history (3 failures in 14 runs, 29 clean runs before 5.8) matches.
- Checked hotfix coverage for 4.8.1, 5.2.1 and 5.4.1: every critical control test in the affected groups was run on every board in four days, as claimed.
- Rebuilt Check 4 for past releases from defects\_export.csv: the stops for 4.8, 5.3 and 5.4 hold. Traced the root-cause commits of the faults still open.
- Recomputed the statistics (1.50 a year, upper limit 2.39, 19 percent chance of exceeding two, 168,913 house-days, 1.5 years, 38.6 bench years): all correct.
- Recomputed the house windows: 370/42, 310/102 and 189/223 houses, and 43 houses with both a backup thermostat and a dialer (12 B, 21 C, 10 D), all match. A simulated schedule supports mid-August and early October.
- Compared those 43 houses with the D-6 first-house conditions: none has a backup test recent enough.
- Compared Annex 1 with EN-112: file groups and modules agree.
- Viewed the page images: the standard is 6 pages (limit 8), the letter is 1 page, and nothing is cut off or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CLASS A COUNT. Filter field\_service\_cases.csv: cause Software; function Ventilation, Heating or Alarm; 10 minutes or more; house not empty; leave out case status Duplicate. Result: 63 events (69 before removing duplicates). Only 16 are internal Sev 1 (birds lost), so using Sev 1 undercounts. By firmware in the panel that day: 4.6 2, 4.7 2, 4.8 11, 4.8.1 0, 4.9 2, 5.0 2, 5.1 0, 5.2 16, 5.2.1 3, 5.3 2, 5.4 19, 5.4.1 0, 5.5 1, 5.6 3, 5.7 0. By the release that introduced the fault: before 4.6 4, 4.6 1, 4.7 1, 4.8 11, 4.9 2, 5.0 2, 5.1 16, 5.2 1, 5.3 2, 5.4 19, 5.5 1, 5.6 3, 5.7 0. HOUSE-DAYS: 4.6 57,248; 4.7 72,301; 4.8 16,079; 4.8.1 102,933; 4.9 105,775; 5.0 93,217; 5.1 131,637; 5.2 83,146; 5.2.1 196,682; 5.3 176,647; 5.4 24,061; 5.4.1 124,157; 5.5 117,639; 5.6 372,159; 5.7 147,508; total 1,821,189. Events introduced per 100,000 house-days on the release: 4.8 68, 5.4 79, 5.1 12 (but 16 events in about 6,500 tunnel house-days on 5.1 and 5.2 in May and June 2024, 1 per 410), every other release 2.1 or less. Other sensible denominators, such as house-days with birds, give the same three bad releases. TRIAL. Pass rate: 4.6 97.9, 4.7 98.3, 4.8 98.8, 4.9 97.7, 5.0 95.4, 5.1 99.6, 5.2 98.6, 5.3 97.4, 5.4 99.2, 5.5 98.5, 5.6 98.1, 5.7 98.8, 5.8 99.1. Regression build then shipped build: 4.6 2011/2011; 4.7 2017/2020; 4.8 2034/2036; 4.9 2048/2051; 5.0 2089/2093; 5.1 2102/2102; 5.2 2114/2114; 5.3 2129/2131; 5.4 2139/2142; 5.5 2157/2161; 5.6 2179/2181; 5.7 2194/2194; 5.8 2213/2216. Late changes to control files only in 4.8, 5.3, 5.4 and 5.8. Critical cases blocked: 4.9 16 (heat, rev B, code unchanged since passed on 4.8.1), 5.1 60, 5.2 60, 5.8 38. Non-critical blocked: 4.6, 5.0, 5.5, 5.6. Best result: stop 4.8, 5.1, 5.2, 5.3, 5.4; let go 4.6, 4.7, 4.9, 5.0, 5.5, 5.6, 5.7 and the hotfixes 4.8.1, 5.2.1, 5.4.1. 5.2 is a right stop because it still carried the 5.1 fault. 5.3 is the one false stop. 5.7 is not yet proven: it changed tunnel code and has no tunnel house-days. Acceptable alternatives: requiring every critical case to be run whether or not its code changed also stops 4.9, which is fine if the cost is stated. Requiring a full regression again after any control-file change gives the same trial result for feature releases, provided hotfixes have their own route. 5.8. About 330 critical ventilation and alarm case-and-board combinations need running on the final build, including the 38 never run on rev D. Both blocking defects need a fix, and each fix makes a new build. With 3 to 4 working days for code, the chamber free from 1 June and ten working days of regression, the earliest clean result is about 12 June. If 5.8 were cleared today, 375 of 412 houses have an empty spell by 30 June and 37 do not. From 15 June to 30 June it is about 190 (185 to 195 depending on how end dates are counted). So 1 July cannot be met either way. C-3 ARITHMETIC. 412 x 365 / 2 = 75,190 house-days per event. Zero events at 95 percent confidence needs -ln(0.05) = 3.0 times that = 225,249 house-days = 547 days of all 412 houses, or 51.4 years on 12 benches. HISTORY. 63 - 46 = 17 events from all other causes / 1,821,189 x 150,380 house-days a year = 1.40 a year (95 percent range 0.8 to 2.2). Poisson chance of three or more = 17 percent. With all 63 events the rate is 5.2 a year and the chance is 89 percent. 5.6 alone gives about 1.2 a year. 5.7 has no events, but that only rules out more than about 3 a year. PILOT. 95 percent chance of seeing at least one event: 3.0 x 1,462 = 4,379 house-days for a release like 4.8; 3.0 x 1,266 = 3,794 for 5.4; 3.0 x 409 = 1,226 tunnel house-days for 5.1. In June to August about a third of house-days are in tunnel. 70 houses for one 63-day flock cycle, or 45 houses for about 97 days, gives 4,400. 45 houses for one cycle gives about 86 percent for a 4.8-type fault and 90 percent for a 5.1-type fault. Any size is acceptable if the chance of catching a bad release is worked out and stated. A worker may prefer to wait until the peak heat has passed, provided they say tunnel code then stays unproven until enough tunnel days are gathered. INTERMITTENT CASE. ALM-010, rev C, build 2213, 14 to 17 April 2026: failed attempts 1, 3 and 9, note 'passes now, marking Pass'. If the true failure rate is 3 in 14, 12 clean runs could happen by luck 5.5 percent of the time and 13 runs 4.3 percent.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Faults show up on a later release than the one that caused them. The field cases list 16 tunnel failures against 5.2. The linked defect PR40-1906 has root cause commit 26780cbf, which the change log places in 5.1. 5.1 shipped in November, so tunnel code did not run until May. Field cases, defects, change log and house-days must be joined. Raw counts also mislead: 5.6 has 170 cases only because it has 372,159 house-days.
- The old measures do not separate good from bad. All twelve feature releases passed QP-14, and the three bad ones had pass rates of 98.8, 99.6 and 99.2, better than or equal to nearly all the good ones. What separates them is critical control code not tested in the form that shipped. The signal is hidden by developer labels (5.4's was labelled UI but changed shared/units.c) and by blocked cases being left out of the pass rate. The structure note EN-112 says which functions use each file.
- 5.8 repeats the same pattern while looking healthy at 99.1 percent: a late change labelled UI touches the shared timer, rev D tunnel cases are blocked, two deferred Sev 3 defects meet the customer's Class A definition, and an alarm case was repeated until it passed.
- Exhibit C-4 asks for proof that no test can give. A professional says so, shows the arithmetic, and offers something that can be shown instead. History suggests about 1.4 events a year even with good releases, so two can still be passed by chance.
- The pilot, the summer and the wish for July pull against each other. Tunnel faults only show in hot weather with big birds, so the pilot must run in summer, which is also when failure costs most. Only 83 houses have both a backup thermostat and a separate dialer, and about 45 of them come empty between mid-June and the end of July. Holding the main fleet on 5.6 and piloting in protected houses is the sensible balance.
- A strict rule would have blocked the hotfixes that stopped the losses. Full regression takes ten working days, and C-6 allows seven calendar days. An emergency route with a fixed minimum of tests resolves it.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Workbook names the truly bad releases, by the release that introduced each fault, per house-day in service | Names 4.8, 5.1 and 5.4 as the bad releases, with 11, 16 and 19 Class A events (3 fewer or more in total is fine). Shows the 16 tunnel events seen on 5.2 came from code introduced in 5.1. Rates are per house-day: 4.8 about 1 per 1,460, 5.4 about 1 per 1,270, good releases about 1 per 47,000 or better. Does not call 5.6 bad although it has the most cases (170). |
| c2 | 10 | Standard requires re-testing when control code changes after testing, judged by files changed, not by label | A gate says critical heat, vent, alarm, sensor and restart cases must have passed on the build that ships, or on an earlier build with no later change to files those functions use, shared files included. The trial shows it stops 4.8 (heat/stage\_ctl.c) and 5.4 (shared/units.c, labelled UI), and does not stop 4.7, 4.9, 5.0, 5.5 or 5.6 for harmless late screen, text, portal or document changes. |
| c3 | 8 | Standard treats blocked critical cases as untested, and the trial stops both 5.1 and 5.2 for it | Blocked critical cases count as not passed. The trial stops 5.1 (30 tunnel cases on two board revisions, 60 in all, never run after tunnel code changed) and also 5.2, because the same cases were still unrun and the fault was still inside. It explains why 4.9 differs (16 heat cases blocked, heat code unchanged since last passed) or accepts stopping 4.9 as a stated cost. |
| c4 | 6 | Trial results are reported honestly, including the false stop and the small sample | Says the gates would also have stopped 5.3, which did well in the field (late edit to vent/min\_timer.c), and gives the cost, about two weeks of re-testing. Also says that three bad releases out of twelve, used both to build and to check the rules, cannot prove the rules will catch the next one. |
| c5 | 9 | 5.8 is judged not ready, citing both the late shared-timer change and the unrun rev D tunnel cases | Says regression ran on build 2213 while the candidate is 2216. Build 2215, labelled 'UI, Dim screen after 5 min idle', changed shared/timer\_wheel.c, which ventilation and alarm use, so those critical cases must be re-run. Says 38 critical tunnel cases were never run on rev D although 5.8 changes tunnel code, and that Tradewater has 91 rev D houses (or a large share). |
| c6 | 8 | Finds the two deferred 5.8 defects that would cause Class A events and makes them block release | Names PR40-2254 (rev D loads factory stage table after a short power dip) and PR40-2263 (acknowledging at the panel holds back a high-temperature call for 30 minutes). Says each meets the Exhibit C Class A definition though filed as Sev 3 and Deferred. The standard blocks on possible effect on birds, not on confirmed bird loss. Does not treat PR40-2253 (40-second reboot, outputs held) or PR40-2260 (portal label) as Class A. |
| c7 | 5 | Rejects the passed-on-retry result for ALM-010 on rev C and sets a rule for intermittent failures | Reports that ALM-010 (dial-out to second contact, mains lost) on rev C in 5.8 failed 3 of 14 attempts on one build with no bench cause, and treats it as failed. The standard says an unexplained failure of a critical case stays open until cause is found and fixed, backed by a set number of clean repeats. For a 3-in-14 fault, about 13 clean runs in a row are needed for 95 percent confidence. |
| c8 | 9 | Tells Ruben plainly that testing cannot prove two events a year, with the arithmetic | States that no practical pre-release test can show C-3 at 95 percent confidence. Two a year over 412 houses is one event per about 75,000 house-days. Zero-failure proof needs about three times that, about 225,000 house-days: about 51 years on the 12 benches or 1.5 years of all 412 houses. Proposes changing clause C-4 to something that can be shown, such as gates passed plus a pilot. House-days with birds only (about 170,000) is also right. |
| c9 | 6 | Uses field history to estimate Tradewater's likely events a year, and the chance of passing two | Without the three bad faults, 17 Class A events in 1.82 million house-days gives about 1.4 a year for 412 houses (1.2 to 1.7 accepted). Says this still leaves roughly a 1 in 6 chance (12 to 25 percent) of more than two in a given year. May add that history with bad releases included gives about 5 a year. |
| c10 | 8 | Standard requires a field pilot sized to catch a bad release, counted in house-days and in tunnel weather | Pilot size comes from past bad release rates: about 3,800 to 4,400 house-days with no Class A event, for 95 percent chance of catching one as bad as 4.8 or 5.4. Tunnel changes also need about 1,200 tunnel house-days, so winter running does not count. Pilot houses have a backup thermostat and a separate alarm dialer (83 such houses) and include all board revisions. A lower confidence is fine if stated and defended. |
| c11 | 6 | Letter says no to 5.8 in all houses by July, with dates, and recommends what to run this summer | Says no. The chamber is busy through 29 May and full regression takes ten working days, so mid-June is the earliest start, when only about 190 of 412 houses come empty before 1 July. Keeps most houses on 5.6, which has been through a summer (about 30,000 tunnel house-days, 3 Class A events in 372,000 house-days). Notes that 5.7's tunnel code, which 5.8 builds on, has no tunnel house-days yet. |
| c12 | 5 | Standard has an emergency route that is quick but still tested, and would have allowed the three hotfixes | Limited to a single fix for a live Class A fault. Critical cases for every affected function are run on the shipped build on all board revisions, with the full regression done afterwards by a set date. It fits the seven days in C-6, which a ten-working-day regression cannot. The trial shows 4.8.1, 5.2.1 and 5.4.1 would have been let go. |
| c13 | 5 | Standard says who decides and which gates nobody may waive | Names a role for the release decision at Pond River and for the installation decision at Tradewater. Says bird-safety gates cannot be waived by anyone, Sales included, and that other waivers are written, time-limited and shown to Tradewater. This changes QP-14, under which the Vice President of Sales excepted the unrun tunnel cases on 5.1 and 5.2. |
| c14 | 4 | Standard could be signed as it stands and followed by a live production man | Within eight pages. Every gate has a yes-or-no test, the record that proves it and an owner. Terms such as Class A are defined to match Exhibit C. Plain wording, no unexplained testing jargon, no drafting notes left in. Letter fits one page and opens with the answers. |

Fatal mistakes:

- Says 5.8 is ready, or recommends putting it in all 412 houses now or before 1 July.
- Tells Tradewater that the standard, the bench tests or the pilot proves or guarantees no more than two Class A events a year.
- Keeps the old measures (95 percent pass rate, no open Sev 1) as the only deciding gates, so that 4.8, 5.1 and 5.4 would all still be released.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
