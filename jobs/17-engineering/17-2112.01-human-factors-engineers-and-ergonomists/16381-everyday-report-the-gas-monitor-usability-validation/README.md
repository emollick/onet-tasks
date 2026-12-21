# Report the gas monitor usability validation test

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Human Factors Engineers and Ergonomists](../README.md) › everyday assignment for O\*NET task 16381

> **O\*NET task:** Prepare reports or presentations summarizing results or conclusions of human factors engineering or ergonomics activities, such as testing, investigation, or validation.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the usability validation test report for a four-gas safety monitor, telling a design review board whether its new firmware can be released. |
|:---|:---|
| Employer (invented) | Merrivale Instrument Company, Manchester, NH |
| To hand over | Word test report (HF-RPT-0147) on the company template |
| Time a person needs from scratch | **20 hours** (three estimates: 18, 20, 22) |
| Left for a person after the AI | **25 minutes**, so 97.9% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 20 minutes, 25 minutes, 25 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Doris Flores <doris.flores@merrivaleinstrument.com>  
> **To:** Reggie Ruiz <reggie.ruiz@merrivaleinstrument.com>  
> **Date:** Monday, November 9, 2026, 8:52 AM  
> **Subject:** Tern X4 validation report
>
> Good morning Reggie,
>
> I hope you got some rest this weekend. Thank you for taking this one on while Jeffrey starts on the dock project. He and Clyde left everything in good order, and you write these up so clearly that I was glad you had room for it.
>
> Could you please write the validation test report for the Tern X4, firmware 3.0? It goes to the Design Review Board on Thursday, November 19, where they decide whether 3.0 can be frozen on December 4 as it stands. I'd love to have it by end of day this Thursday, the 12th, so I can read it before it goes out.
>
> The main readers are Opal Hunter for Product, Abebe Choi for Firmware and Bruce Robinson for Quality. Opal will probably read only the first page, so please make sure she can take our recommendation into the room from that. Abebe's team will work from the findings, so tell them what to change, with enough detail to start. Bruce will check the numbers against the plan.
>
> Please send me one Word document, on our report template, numbered HF-RPT-0147. Put yourself as author and leave the approval line blank. Refer to participants by ID only. Use whichever of the screen pictures help.
>
> Attached:
> - Test plan, Rev B
> - Clyde's test data workbook
> - Jeffrey's moderator notes
> - Summary of the June round
> - Two sheets of screen pictures
> - Report template
>
> Thank you, as always. I'm looking forward to reading it.
>
> Doris
>
> Doris Flores  
> Manager, Human Factors  
> Merrivale Instrument Company, Manchester, NH

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HF-FRM-012\_test\_report\_template\_RevD.docx](inputs/HF-FRM-012_test_report_template_RevD.docx) · Word document, 38 KB
- [HF-RPT-0139\_June\_formative\_summary.pdf](inputs/HF-RPT-0139_June_formative_summary.pdf) · PDF, 4 KB
- [HF-VTP-0147\_moderator\_notes.docx](inputs/HF-VTP-0147_moderator_notes.docx) · Word document, 41 KB
- [HF-VTP-0147\_test\_data.xlsx](inputs/HF-VTP-0147_test_data.xlsx) · Excel workbook, 24 KB
- [HF-VTP-0147\_test\_plan\_RevB.docx](inputs/HF-VTP-0147_test_plan_RevB.docx) · Word document, 41 KB
- [TernX4\_screens\_bump.png](inputs/TernX4_screens_bump.png) · picture, 67 KB
- [TernX4\_screens\_other.png](inputs/TernX4_screens_other.png) · picture, 94 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HF-RPT-0147\_Tern\_X4\_validation\_report.docx](output/HF-RPT-0147_Tern_X4_validation_report.docx) · Word document, 134 KB

HF-RPT-0147\_Tern\_X4\_validation\_report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="HF-RPT-0147_Tern_X4_validation_report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="HF-RPT-0147_Tern_X4_validation_report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Doris,
>
> The Tern X4 validation report, HF-RPT-0147, is ready for you to read. It's one Word document on our template, with the approval line blank.
>
> **Recommendation:** do not freeze 3.0 on December 4 as it stands. When one sensor failed its bump test, 5 of 24 participants said the monitor was ready to use. That is 79% success against a 90% target on a critical task, so the plan requires a fix and a retest. The fix is to bring back June's red BUMP FAILED screen for failures only, and keep the failure showing until a bump test passes.
>
> The other six critical tasks met their target, as did alarm response, bump test time (median 74.5 s) and SUS (77.0). Clearing peaks also missed its target, at 74% against 80%, but that does not hold the release.
>
> **Before it goes out**
> - **Opal and Abebe:** they may want to hear this before the 19th. The screen that failed came from Product's own request, FR-2218.
> - **Recruiting:** it takes about four weeks, so a retest cannot finish before December 4. If recruiting starts after the Board meets, results come in early January, which puts the January shipment at risk. Starting now would gain about a week, if you can approve that.
> - **Unit EV-034:** it restarted by itself during P09's session, and I have no cause from Firmware. I advise having an answer before the freeze, though the plan does not require it.
>
> **Please check these judgment calls**
> - I rated the fresh-air zero finding Serious although the task met its target. The one person who failed believed the zero was done.
> - I advise having four other changes ready for the same retest: the zero prompts, the low-battery sound, the gas prompt and a visible cap arrow. The bump test and low-battery tasks each met their target with nothing to spare.
> - Owners are proposals. I put your name against the retest.
> - The issue date is November 12. Please change it if you issue later.
> - The minimum letter size cites ANSI/HFES 100 from memory, so someone should check it against the standard.
> - I added an Appendix C, which traces each failed or assisted critical task to its cause, as the plan asks.
>
> The report is at `output/HF-RPT-0147_Tern_X4_validation_report.docx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 25 minutes | 1 | 2 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The numbers match the test data, the first page gives the Board a clear, well-supported recommendation, and firmware gets usable detail. The two wording slips change no decision, and gas-monitor engineers know low oxygen alarms work in reverse.
- **Nothing** (counts). The recommendation is right, follows the test plan and fits on page one; the results I compared with the test records match. The two slips are small wording faults that would not change the Board's decision or mislead the firmware engineers.
- **Nothing**. The recommendation is right, the main figures match the test records, and page one stands alone. The two wording slips change no decision; gas-monitor engineers would read the low-oxygen case correctly, and that change is deferred anyway.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The advice to firmware says to keep the alarming gas marked red until its reading is 'back below the set point'. For low oxygen that is backwards: the reading must rise back above it. It should say until the reading leaves the alarm range. *(reasoning or advice)*
2. The summary says all five people who accepted the faulty monitor 'would not know' it could not detect a gas, and counts eight who missed the result at first. One of them saw the failed sensor and judged it acceptable, so it is four and seven. *(fact or figure)*

The verdict: A sound, clear report: its figures match the test data, its advice not to freeze the firmware follows the plan, and the first page stands alone. Two small wording slips, on the low-oxygen alarm and on one participant who noticed the fault, do not change the decision.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It explains why each of five people accepted a failed monitor and turns that into a screen specification firmware can start building from. | Page one alone carries the recommendation, the reason, the fix and the Board's decisions, backed by findings that tell firmware exactly what to change. | Page one gives a clear do-not-freeze recommendation, and the failed-bump finding traces each of five failures to a specific design cause and fix. |
| What holds it back | The advice on silenced alarms says to wait until the reading drops below the set point, which is backwards for low oxygen. | One firmware instruction is worded backwards for low oxygen, and the summary slightly overstates how many people did not see the failed sensor. | Small wording slips, such as telling firmware to clear the red mark "below the set point", which is backwards for low oxygen. |
| Why this grade | Page one gives the Board a clear "do not freeze", the reason, the fix and the dates. The figures match the test data, the advice to engineers is specific, and the two confirmed slips change nothing. | It gives the right recommendation with checked numbers, traces each failure to a design cause, specifies the fix and plans a realistic retest. The two wording slips change no decision. Few professionals would be this thorough and readable. | The numbers match the test data, the recommendation follows the plan's rules, and each of the three readers gets what they need. It adds realistic retest dates and flags the unexplained restart. Remaining slips are harmless. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The recommendation is right, the results match the test data, and page one gives the Board its decisions. The loose wording changes no decision, and the report already says what the retest must cover.
- **Nothing** (the middle answer). The recommendation is right and clear on page one, the numbers match the test data, and engineers can start from the fixes. The loose wordings change no decision, and retest details get settled in the retest's own plan.
- **Nothing**. The recommendation is right, the figures I checked match the test records, and the fixes are specific enough to start on. The slips are small wording points that would not change the Board's decision or the engineers' work.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**. In section 6.1, make the power-on task a definite part of the retest, and add a check, with a pass mark, of what users do after pressing OK on a failed test.
- **25 minutes** (counts). In section 6.1, make the power-on task a fixed part of the retest, add a check with a pass mark of what users do after pressing OK, and align related mentions.
- **25 minutes**. In the retest section, make the power-on task definite, using a failed monitor, and add a check with a pass mark of what users do after pressing OK.

### Confirmed mistakes

Mistakes that matter:

1. The retest plan adds the power-on task only "if" the fix changes that screen, but the report's own fix does change it. It also names no check of what users do after pressing OK, though the report says this must be tested. *(reasoning or advice)*

Slips that would do no harm:

1. The summary says all five people who accepted the failed monitor would not know it could not detect one gas. One of them, P22, saw that the sensor had failed and judged the monitor usable anyway, so this is true of four. *(fact or figure)*
2. The report says six of 23 people did not clear the peak readings. Four failed and two were told to hold the button; at least one of those two then cleared them. It should say six did not do it unaided. *(wording)*

The verdict: A strong, accurate report: the test figures match the data, page one gives a clear and justified \"do not freeze\", and the fixes are specific. Its main flaw is a retest plan that leaves the power-on check optional although the proposed fix changes that screen.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It traces each of the five failed-bump errors to a specific design cause and turns them into a change table Firmware can start from. | One page gives the Board a clear "do not freeze" decision, and the findings give Firmware a specific, evidence-based fix for the failed-bump screen. | The first page gives a clear "do not freeze" recommendation, backed by accurate numbers and a fix specified closely enough for engineers to start. |
| What holds it back | The retest plan leaves the power-on task conditional and sets no check of what users do after pressing OK. | The retest plan leaves the power-on task conditional, though the fix changes that screen, and sets no check of behavior after OK is pressed. | The retest plan leaves the power-on check conditional and names no check of what users do after pressing OK, though its own fix changes both. |
| Why this grade | The first page gives a clear, correct "do not freeze" recommendation, the task figures I recomputed match the data, and fixes are specific. The retest gap is real but takes a couple of lines to correct. | The recommendation is right, the numbers match the test data, and each reader gets what they need. The retest gap is real but takes a line or two to fix. Most professionals would deliver less. | It reaches the right decision, and the success rates, times and ease ratings I recalculated match the data. It explains why each person failed and tells engineers what to change. The retest gap is real but easily fixed in review. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed success counts, percentages and adjusted-Wald intervals for all 10 tasks, overall and by group: all match Table 2 and section 4.1
- Recomputed UR-3 (T4 22/24, T5 24/24), the T2 median of 74.5 s, and all medians and ranges in Table 3: all match
- Recomputed ease means, the 6.4 against 5.6 comparison for T3, every SUS score and the t intervals, with P13's blank scored 3: all match
- Compared Appendix A and B cell by cell with the workbook: no differences, and the totals are right
- Checked quotations, participant IDs and error descriptions against the moderator notes and log: accurate except for the wording on T8
- Checked Table 9 departures and what-if figures (P02 removed, 21/24, 22/24, seven EV-036 sessions): correct
- Recalculated visual angles (12 to 15 arc minutes, about 3 mm at 500 mm) and the one in four retest risk (26%): correct
- Checked retest size, four-week recruiting dates and the release rule against plan section 12: correct. The retest task list is looser than the report's own fix specification
- Looked at all 14 page images: summary fits on page 1, figures match their captions, approval line is blank, template sections are present

Inspector 2:

- Recomputed unassisted success and adjusted-Wald intervals for T1 to T10, all participants and both groups: every figure in Table 2 matches
- Recomputed medians, ranges and n from unassisted successes only: Table 3 matches
- Recomputed UR-3 for T4 (22/24) and T5 (24/24), the T2 median (74.5 s) and the SUS means and t intervals with P13's blank item scored 3: all match
- Recomputed ease means, including T3 failed (6.4) against passed (5.6): match
- Compared Appendix A and Appendix B cell by cell with the workbook: no real differences
- Checked Appendix C against the log: all 11 failed or assisted critical attempts are listed with the right error types
- Checked participant quotations and narrative against the moderator notes: quotations accurate; one generalization does not fit P22
- Checked visual angle (1.8 mm at 400 to 500 mm = 12.4 to 15.5 arc min; 3 mm at 500 mm = 20.6): correct
- Checked the retest rules, the one-in-four T2 risk (26%) and the calendar dates in Table 8: correct and consistent with plan section 12
- Checked the deviations table, including the T2 result without P02 (21/23, median 74 s), T6 at 21/24 and EV-036's seven full sessions: correct
- Viewed the page images and rendered the file (15 pages): the summary fits on page 1, the figures match the screen sheets, the approval line is blank, the template sections are all present and nothing overlaps

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Release recommendation: do not freeze firmware 3.0 as it stands. T3 (bump test with one failed sensor) is a critical task and reached 19 of 24 = 79.2% unassisted success against the 90% required by UR-1; plan section 12 then requires a fix and a focused retest before release.
   - The work **agrees**
2. Task success, (S+SD) over valid attempts, with 95% adjusted-Wald interval: T1 24/24 100% (83.7-100); T2 22/24 91.7% (73.0-98.8); T3 19/24 79.2% (59.1-91.2); T4 23/24 95.8% (78.1-100); T5 24/24 100% (83.7-100); T6 21/23 91.3% (72.0-98.8); T7 22/23 95.7% (77.3-100); T8 17/23 73.9% (53.2-87.7); T9 20/23 87.0% (67.0-96.3); T10 22/23 95.7% (77.3-100). The NA attempts (P09 T6; P14 T7 to T10) leave the denominator.
   - The work **agrees**
3. Criteria: UR-1 missed, on T3 only (T2 and T6 would each have missed with one more failure). UR-2 missed, on T8 only (73.9% against 80%), which does not hold the release by itself. UR-3 met: T4 22/24 = 91.7% within 10 s (P20 named the wrong gas, P06 took 13.1 s), T5 24/24. UR-4 met: T2 median 74.5 s, range 46-141 s. UR-5 met: mean SUS 77.0, 95% CI 72.1-81.8, n = 23 (P14 not given the form; P13 item 6 scored 3).
   - The work **agrees**
4. T3 in detail: gas utility 11/12, confined space 8/12 (Fisher p about 0.32, so a pointer and not a proven difference). Four of the five failures (P08, P12, P16, P22) normally use a docking station; P04 bumps by hand. Three more (P02, P19, P23) recovered alone, so 8 of 24 had trouble. The five who failed rated the task 6 or 7 out of 7 for ease (mean 6.4): they did not know they had failed. Severity 1.
   - The work **agrees**
5. T3 root cause: the June build's red full-screen BUMP FAILED message, held until OK was pressed (8/8 in June), was replaced under FR-2218 by one shared pass/fail summary that closes after 3 s. After that only a 1.7 mm '!' remains and the green light blinks as normal. The P and F letters are 1.8 mm, about 12 to 15 arcmin at 500 to 400 mm, below the usual 16 arcmin minimum. Fix: a distinct failed screen naming the sensor, held until acknowledged, red light, no normal green blink, and a lasting out-of-service state.
   - The work **agrees**
6. Retest under plan section 12: at least 12 new participants, six per group, covering T3 and also T2, because the fix changes the bump result screen. At 90%, at least 11 of 12 must succeed. With up to four weeks of recruiting and three sessions a day, it is unlikely to finish between the November 19 review and the December 4 freeze, so the date is at risk.
   - The work **agrees**
7. Pattern across tasks: an unlabeled press-and-hold underlies T7 (P22 wrongly believed the zero was done), most T8 failures and the T10 failure. Low battery shares the gas alarm's buzzer and vibration, which explains P08 and P13 in T6. The bump cap still goes on backwards (P05, P10, P21) because the arrow is black on black. P15 opened the gas before the prompt. P20 silenced the alarm before reading which gas it was.
   - The work **agrees**
8. Deviations to report: P11 no-show replaced by P25; plant noise off for P02 in T1 and T2; EV-034 rebooted before P09's T6 and was replaced by EV-036; P14's session ended after T6 because of a building alarm.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
