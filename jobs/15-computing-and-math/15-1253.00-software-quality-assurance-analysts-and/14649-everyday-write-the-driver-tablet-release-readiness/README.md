# Write the driver-tablet release readiness standard

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Quality Assurance Analysts and Testers](../README.md) › everyday assignment for O\*NET task 14649

> **O\*NET task:** Develop or specify standards, methods, or procedures to determine product quality or release readiness.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a release readiness standard and go/no-go scorecard for a propane company's driver-tablet software, with limits set from its last 14 releases. |
|:---|:---|
| Employer (invented) | Laramie Range Propane Co., Cheyenne, WY |
| To hand over | Word standard (4 to 6 pages) and Excel go/no-go scorecard with a 14-release back-test tab |
| Time a person needs from scratch | **20 hours** (three estimates: 20, 20, 21) |
| Left for a person after the AI | **47 minutes**, so 96.1% of a person's time is saved (three judges: 47 minutes, 47 minutes, 68 minutes) |
| Mistakes that matter | **4**, and 5 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Kathryn Ruiz, QA Manager  
> **To:** Tyler Duncan  
> **Sent:** Thursday, November 12, 2026 4:47 PM  
> **Subject:** FW: before anybody touches my tablets again  
> **Attached:** 6 files
>
> Hi Tyler! Meant to send this before lunch and then the day got away from me. Lawrence's note is below and honestly he's right. "Testing complete: Y" isn't a standard.
>
> Could you write us a real one? Two things, by end of day Wednesday the 18th please:
>
> 1. **The RouteHand Release Readiness Standard** (Word, four to six pages). What has to be true before a release goes on the trucks, how we measure it, who signs, and what happens when something misses. It replaces the old checklist. Number it FS-QA-012, effective December 1.
> 2. **The go/no-go scorecard** (Excel, prints on one page) that we fill in at the meeting. First real use is 7.10 on December 3. Add a tab with the last 14 releases run through your criteria, so Lawrence can see which ones we'd have stopped, including any we'd have held for nothing.
>
> Set the numbers from our own history please, not a textbook. Everybody's comments are in the email thread and they mostly agree (miracle!). Oh, and Paul's short lane for hotfixes goes in the standard too.
>
> Olga and Lawrence both have to approve it, so write it for people who don't test software for a living.
>
> Thank you thank you!  
> Kathryn
>
> ---
>
> **From:** Lawrence Sandoval, VP Operations  
> **To:** Kathryn Ruiz  
> **Cc:** Olga Dean  
> **Sent:** Tuesday, November 10, 2026 7:12 AM  
> **Subject:** before anybody touches my tablets again
>
> Kathryn,
>
> Four times in two years we put a RouteHand update on the trucks and had to chase it with a fix. In September we billed people twice for propane. Every one of those had a signed checklist.
>
> It's November. I want to know what has to be true before an update goes out, as a yes/no or a number, and who says so. And tell me if it would have caught the last four.
>
> Lawrence

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Branches\_and\_release\_plan.xlsx](inputs/Branches_and_release_plan.xlsx) · Excel workbook, 9 KB
- [PIR-2026-014\_RouteHand\_7.9.pdf](inputs/PIR-2026-014_RouteHand_7.9.pdf) · PDF, 6 KB
- [RE\_What\_do\_you\_need\_before\_a\_RouteHand\_release.eml](inputs/RE_What_do_you_need_before_a_RouteHand_release.eml) · email, 5 KB
- [RouteHand\_GoNoGo\_Checklist\_7.9\_signed.docx](inputs/RouteHand_GoNoGo_Checklist_7.9_signed.docx) · Word document, 38 KB
- [RouteHand\_defects\_export\_2026-11-11.csv](inputs/RouteHand_defects_export_2026-11-11.csv) · CSV table, 23 KB
- [RouteHand\_release\_history\_6.6-7.9.xlsx](inputs/RouteHand_release_history_6.6-7.9.xlsx) · Excel workbook, 24 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [FS-QA-012\_RouteHand\_Release\_Readiness\_Standard.docx](output/FS-QA-012_RouteHand_Release_Readiness_Standard.docx) · Word document, 46 KB
- [RouteHand\_GoNoGo\_Scorecard.xlsx](output/RouteHand_GoNoGo_Scorecard.xlsx) · Excel workbook, 35 KB

FS-QA-012\_RouteHand\_Release\_Readiness\_Standard.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="FS-QA-012_RouteHand_Release_Readiness_Standard.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="FS-QA-012_RouteHand_Release_Readiness_Standard.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Kathryn, the standard (Word, six pages with the approval page) and the go/no-go scorecard (Excel, prints on one page) are ready for Olga and Lawrence. The scorecard has the 7.10 dates and pilot branches filled in. The results are blank.
>
> **For Lawrence:** there are fifteen checks, each a yes/no or a number with a name against it. They would have stopped all four releases we had to chase.
> - **7.3:** it would have passed the meeting. It is stopped only because the build number is checked again on the morning of wave 1.
> - **Held for nothing:** 6.6, 6.8 and 6.9, out of the ten that went fine.
> - **The limits:** I set them from these same releases, so catching all four is partly by design. The sync and crash limits rest on 7.0 alone.
>
> **7.10 can't wait for December 1.** Testing finishes November 19 and the pilot starts November 20.
> - **Must-have test cases:** five are now required. I can only confirm that the nine-hour offline one exists. Please check for cold product, tax-exempt split-tank, backing out of the leak check, and every printer model.
> - **Pilot trucks:** Cheyenne, Walden and Sidney need to start comparing tickets with the meter register on day one.
> - **Rollback:** Paul needs to try going back to the old version from the 7.10 build before December 3.
> - **Open defects:** RH-2993 (Nebraska deposit tax) would stop 7.10, and it can't be waived. RH-3009 (login timeout closes an unsaved ticket) looks like an S1 under the new definitions.
>
> **My calls, please confirm:**
> - Each pilot truck compares at least one ticket a day with its meter.
> - Any build change means rerunning the critical path and the cases for what changed, retrying the rollback, and half a day on trucks. Wording-only changes skip the truck time.
> - Hotfixes get that same retest, but skip the Friday, holiday and month-end limits.
> - An unexplained pilot ticket holds the next wave during rollout too.
> - Signers can name a stand-in, except on waivers.
>
> **Questions**
> 1. For Paul: do build numbers always change when the code does? In seven releases the defect log shows a fix made during the pilot, but the build number stayed the same. If those were new builds, we would have held six good releases for nothing, not three.
> 2. For Olga and Lisa: should a doubled or missing pilot ticket be waivable? Lisa listed only gallons, price and tax, and the leak check, so as written it is, with both signatures. After September you may want it on the "never" list.
>
> The sheets are locked without a password so nobody overwrites a formula by accident.
>
> Files are in output/:
> - FS-QA-012_RouteHand_Release_Readiness_Standard.docx
> - RouteHand_GoNoGo_Scorecard.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 47 minutes | 4 | 5 |
| Without it | 59 minutes | 4 | 4 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **50 minutes**. The standard is clear, complete and built on the company's own history. But the scorecard can give a green light without the required signatures, the very failure it should prevent, and two statements to approvers need correcting.
  - Change the scorecard so it cannot say "clear to start" while required signatures are missing, or while a waiver is unsigned by either approver or out of date. (25 minutes)
  - Make check 10 say, in both the standard and the scorecard, that a pilot ticket wrong in gallons, price or tax can never be waived, and block it. (12 minutes)
  - Correct the claim that past hotfixes 7.3.1 and 7.6.1 would have met the new short lane; neither has a recorded nine-hour offline test. (7 minutes)
  - Tell approvers in the standard that gallons, price and leak checks could not be scored for past releases, and that failure reasons were mostly never recorded. (6 minutes)
- **59 minutes** (counts). The rules, limits and history are sound and clearly written. But the form can announce a release is clear with nobody's signature, or with a waiver that has expired, which is the failure this standard was meant to end.
  - Change the scorecard so it never says "clear to start" while a required signature is missing, or when a waiver is unsigned or out of date, then test it. (30 minutes)
  - Make the form and the standard's main table say check 10 cannot be waived when a ticket is wrong in gallons, price or tax, and make the scorecard block it. (15 minutes)
  - Tell the approvers in the standard itself that gallons, price and leak checks could not be scored for any past release, and that failure reasons were mostly not kept. (8 minutes)
  - Correct the claim that hotfixes 7.3.1 and 7.6.1 would have met the new short lane, since neither has a recorded nine-hour offline test. (6 minutes)
- **75 minutes**. The standard is clear, complete and built on the company's own history. But the scorecard can say trucks are clear to load with nobody signed, the very failure it was meant to end. The repairs are small.
  - Change the scorecard so it never shows "clear to start" while a required signature is missing, or a waiver is unsigned or out of date, then test it. (35 minutes)
  - Make the form and the standard's main table say that a pilot ticket wrong in gallons, price or tax can never be waived, and make the scorecard block it. (20 minutes)
  - Correct the claim that two past quick fixes, 7.3.1 and 7.6.1, would have met the new short lane; neither has a recorded nine-hour offline test. (10 minutes)
  - Tell the approvers in the standard itself that past records could not show whether the gallons, price and leak checks were met, and that failure reasons were mostly not kept. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The scorecard shows "Clear to start wave 1, under waiver" when neither Olga nor Lawrence has signed, and even when the waiver date has passed. The standard requires both signatures and a date that is still good. *(does not work)*
2. The scorecard shows "Clear to start wave 1" with every sign-off box empty, including Compliance's when the sheet says it is needed. The standard says the decision comes only after the signatures are in, so missing ones should block it. *(does not work)*
3. Check 10 (pilot tickets match billing) is marked as waivable on the form and in the standard's main table. Section 6 says nobody can waive a ticket wrong in gallons, price or tax, yet the form would clear one. *(reasoning or advice)*
4. The standard says past hotfixes 7.3.1 and 7.6.1 would have met the new short lane on testing. They would not: the lane requires a nine-hour offline test, and only 7.9.1 is recorded as having one. *(fact or figure)*

Slips that would do no harm:

1. The standard tells approvers the last 14 releases were run against these checks. It omits that gallons, price and leak checks could not be scored for any, and that check 3 shows "yes" where failure reasons were never kept. Only workbook notes admit this. *(missing)*
2. The workbook says rerunning 58 critical test cases would have cleared release 6.9. The standard's own retest rule also requires the ticket-printing cases, the must-have cases and another try at going back to the old version. *(reasoning or advice)*
3. The note listing releases with a fix made during the pilot but no new build number leaves out 7.3. A gallons-display fix was made in its pilot too, so "would have passed the meeting" needs the same caution. *(fact or figure)*
4. The standard says nobody piloted 7.9 without signal. In fact a Cheyenne pilot truck had no signal for about four hours and produced a doubled ticket. What was missing was a dead-zone branch. *(fact or figure)*

The verdict: The standard is clear, draws its limits from the company's own history, and correctly shows all four bad releases being stopped. But the scorecard can show a release as cleared with no signatures or an expired waiver, which must be fixed before December 3.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It turns everyone's comments into fifteen plain, measurable checks with named signers, and honestly tests them against all 14 past releases. | Turns the company's own release history and everyone's email comments into fifteen plain, measurable checks, and answers Lawrence's question honestly, release by release. | It turns the company's own release history and everyone's emailed demands into fifteen plain, measurable checks, and honestly shows which past releases they would have stopped. |
| What holds it back | The scorecard can show "Clear to start wave 1" with signatures missing or a waiver expired, which contradicts the standard it supports. | The scorecard can show "Clear to start" with sign-offs or waiver signatures missing, and it lets wrong-gallons tickets under check 10 be waived. | The scorecard can show "Clear to start wave 1" with sign-offs or waiver signatures missing, which contradicts the standard it is meant to enforce. |
| Why this grade | Both pieces do what was asked, in language executives can approve, with limits drawn from company history. The scorecard's clearance message needs fixing before first use, but most professionals would deliver less rigorous analysis. | Both pieces are complete, readable by non-testers and grounded in real history, including releases held for nothing. The form's missing signature checks need fixing before December 3, but most professionals would deliver something less thorough. | It answers the VP's questions in plain words, with limits drawn from real history and false alarms admitted. The form's missing signature checks need a quick fix, but most professionals would deliver something less thorough. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **47 minutes**. The standard is clear, complete and built on the company's own records. But the meeting form can show a release as clear without the required waiver signatures, and is too loose on gallons and wrong tickets, which nobody may waive.
  - Change the scorecard so a release going out under a waiver stays blocked until Olga and Lawrence have both signed and the waiver date has not passed. (15 minutes)
  - Mark the ticket-matching check, in the standard's main table and on the scorecard, as never waivable when a ticket is wrong in gallons, price or tax. (12 minutes)
  - Make the scorecard's gallons check ask whether every pilot truck compared at least one ticket a day with its meter, and fail if not. (20 minutes)
- **47 minutes** (counts). The standard is clear, complete and built on the company's own history. But the meeting form can show a release as clear without the required signatures or enough meter checks, the very weakness it was meant to end.
  - Change the scorecard so a waived release stays blocked until Olga and Lawrence have both signed and the waiver's end date has not passed, then test it. (15 minutes)
  - Make the gallons check ask how many meter comparisons were due, and stay unmet until every pilot truck has done at least one a day. (20 minutes)
  - Mark the ticket-matching check, in the standard's main table and on the scorecard, as not waivable when a ticket is wrong in gallons, price or tax. (12 minutes)
- **68 minutes**. The standard is clear, complete and built on the company's own records. But the meeting form can clear a release on an unsigned waiver or a single gallons comparison, the very weakness it was meant to end.
  - Change the scorecard so a waived release stays blocked until Olga and Lawrence have both signed and the waiver date is still good, then test it. (20 minutes)
  - Make the gallons check ask how many truck-meter comparisons were due and done, so one matching ticket can no longer pass it. (20 minutes)
  - Mark the ticket-matching check, in the standard's main table and on the scorecard, as never waivable when gallons, price or tax are wrong. (10 minutes)
  - Correct the standard's history: two past hotfixes lacked the required nine-hour offline test, and one 7.9 pilot truck did lose signal. (8 minutes)
  - Add release 7.3 to the list of pilot fixes with no new build number, and soften the claim that it would have passed the meeting. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The scorecard says a release is clear to start under a waiver even when neither Olga nor Lawrence has signed it, or when the waiver has already expired. It should stay blocked until both have signed and the date is still good. *(does not work)*
2. The scorecard and the main table mark the ticket-matching check as simply waivable. The standard itself says a pilot ticket wrong in gallons, price or tax can never be waived, and the meeting form gives no warning of this. *(reasoning or advice)*
3. The gallons check, which nobody may waive, turns to YES after a single ticket is compared with a truck meter. The standard asks every pilot truck to compare at least one a day, and the form neither asks for nor tests that number. *(does not work)*
4. The work lists seven releases where a fix was made during the pilot but the build number stayed the same. There are eight: 7.3 is missing. So the flat claim that 7.3 would have passed the meeting is also uncertain. *(fact or figure)*

Slips that would do no harm:

1. The standard says past hotfixes 7.3.1 and 7.6.1 had enough testing for the new short lane. The lane requires a nine-hour offline test, and the records show only 7.9.1 had one. *(fact or figure)*
2. The standard says nobody piloted 7.9 without signal. No dead-zone branch took part, but a Cheyenne pilot truck was without signal for about four hours and produced a doubled ticket. *(fact or figure)*
3. The history tab says rerunning 58 key test cases would have cleared release 6.9. The standard's own retest rule also requires the cases for the changed part and another try at going back to the old version. *(reasoning or advice)*
4. The history notes say only one old defect needed a higher severity rating. The 7.0 fault that blocked tickets from reaching billing (RH-2411) also fits the new top level. Release 7.0 is held either way. *(reasoning or advice)*
5. The history tab shows a plain "yes" for safe dates and for rollback. Only the first wave's date was checked, and the records do not show remote sending or that unsent tickets were kept. The notes do not say so. *(missing)*

The verdict: A clear, well-evidenced standard with limits drawn from the company's own history, and it correctly shows all four bad releases being stopped. The scorecard needs fixing before use: it can clear a release on an unsigned or expired waiver.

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
| What it does best | Turns the company's own release history and everyone's emailed demands into fifteen plain, measurable checks with named signers, honestly tested against past releases. | Turns the company's own release history into fifteen plain, named, measurable checks, and shows honestly which past releases they would have stopped. | Turns the company's own release history and everyone's emailed demands into fifteen plain yes/no or numeric checks, each with a named signer. |
| What holds it back | The scorecard can show a release clear to start under a waiver that nobody has signed or that has already expired. | The scorecard can show a waived release as clear to start without both signatures or after the waiver has expired. | The scorecard can show a release clear under a waiver that is unsigned or expired, and passes the gallons check on one compared ticket. |
| Why this grade | It answers Lawrence's questions plainly, sets limits from real history and flags urgent problems for the next release. The scorecard's waiver and gallons gaps need a short fix, but most professionals would deliver less. | It answers the executive's question directly, uses real history for limits, and flags what the next release needs now. The scorecard's waiver and gallons logic needs small fixes, but most professionals would deliver something less complete. | It answers the VP's question directly, tests the rules honestly against 14 past releases and flags urgent risks for the next one. The scorecard's waiver and gallons gaps need fixing, but they are quick repairs. |

<details>
<summary>1 report that did not hold when checked</summary>

- Section 1 says Olga makes the call "once the signatures are in", but the procedure has her decide at the meeting on checks 1 to 13, before Gerald signs service desk readiness. Olga asked to decide after all the signatures, Gerald's included. The change is not listed under "My calls, please confirm" in the message.
  - Dropped: Gerald's sheet is due the day after the meeting, so signing later is a sensible reading. The standard states the sequence openly and blocks wave 1 without him.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-added all 235 pilot daily rows by release and branch: all 41 rows on History data match, as do the sync (0.39-0.82%, 7.0 at 2.31%, Walden 8.68%) and crash (0.16-0.44%, 7.0 at 0.98%) figures.
- Recomputed open S1/S2/S3/S4 counts at each go/no-go from the defect export: they match (7.0 = 3 S2, 7.1 and 7.5 = 1 S2, S3+S4 from 3 to 24).
- Re-ran the 14 releases against the checks: 7.0, 7.3, 7.6 and 7.9 are stopped and 6.6, 6.8 and 6.9 are held for nothing, as stated.
- Checked hotfix hours, month-end position for 7.6, the 7.10 dates (7 pilot delivery days, wave 1 on working day 6, sheet due Dec 4): correct.
- Filled the scorecard with 14 scenarios in LibreOffice: the all-good, Friday wave, day before Christmas, late known-issues sheet, changed build, sync limit and gallons-miss cases gave the right answers.
- Ran a waiver scenario with both signature cells empty and a run-out date before wave 1: the sheet still said CLEAR TO START WAVE 1, UNDER WAIVER.
- Ran the scorecard with only 1 ticket compared with the meter for the whole pilot: check 4 showed YES and the banner showed GO.
- Compared fixes made during each pilot with build numbers: eight releases, not seven, show a fix with no new build at the meeting.
- Compared the standard's statements with the email thread and PIR-2026-014: one factual conflict about the 7.9 pilot.
- Looked at scorecard page images and pages 1, 3, 5 and 6 of the standard: readable, scorecard fits one page, standard is six pages.

Inspector 2:

- Recomputed sync, crash, worst-branch and unexplained-ticket figures for all 14 pilots from the daily telemetry: all match the standard and the workbook.
- Recounted open S1/S2 and S3/S4 defects at each go/no-go date from the defect export: the counts match (S3/S4 ran from 3 to 24).
- Re-ran the 14 releases through the checks: 7.0, 7.3, 7.6 and 7.9 are stopped, and 6.6, 6.8 and 6.9 are held, as stated.
- Listed every defect fixed during a pilot and shipped in the same release: found eight releases, not the seven the work lists. 7.3 is missing.
- Filled the scorecard with about 20 test scenarios in LibreOffice: the check results, date rules, late known-issues sheet and changed build behaved correctly.
- Tested waivers on the scorecard: it clears wave 1 with no waiver signatures and with a waiver that has already expired.
- Checked the 7.10 dates, working-day counts, known-issues due date (Dec 4) and pilot branches: correct.
- Checked the hotfix hours against the log: correct. Checked the claim about which hotfixes would meet the lane: it does not hold.
- Checked each person's email requests, signers and the checklist version against the inputs: covered correctly.
- Viewed the scorecard, 14-release tab and standard pages 1, 5 and 6: readable. The scorecard prints on one page and the standard is six pages.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Back-test, the four releases that needed a follow-up (7.0, 7.3, 7.6, 7.9) are all stopped. 7.0: 3 open S2 on the go/no-go date, critical path 62 of 64, pilot sync failures 2.31%, crash-free sessions 99.02%, 3 unexplained ticket mismatches. 7.3: build regressed and piloted was b388, build released b391 (merged Nov 14, after the Nov 13 meeting), so the build check must be repeated just before rollout. 7.6: 2 pilot days and 2 branches, regression 214 of 246 run, critical path 66 of 72, known-issues sheet sent the same day, rollout Apr 28 inside the last three working days of April. 7.9: no dead-zone pilot branch, rollback not rehearsed, 1 unexplained mismatch (Cheyenne, Sep 14), and the intermittent duplicate defect open as S3.
   - The work **agrees**
2. Back-test, good releases that miss a strict reading: 6.6 (rollback not rehearsed), 6.8 (4 pilot days, rollback not rehearsed), 6.9 (b266 tested, b267 shipped, text only), 7.1 and 7.5 (one open S2 each with a workaround). Whether 6.9, 7.1 and 7.5 count as held depends on the rebuild and S2/waiver rules chosen, and the tab must follow the standard as written. 6.7, 7.2, 7.4, 7.7 and 7.8 pass. The 6.6 known-issues date was not recorded, so that item is not assessable.
   - The work **agrees**
3. Pilot limits from history (pooled per release from the Pilot daily sheet): the ten good releases run 0.44% to 0.82% sync failures and 99.56% to 99.84% crash-free sessions; 7.0 ran 2.31% and 99.02%. A sync limit of about 1.0% (up to 1.5%) and a crash-free limit of about 99.5% (99.1% to 99.5%) separate them. 7.3, 7.6 and 7.9 were inside the good range, so these two measures catch only 7.0.
   - The work **agrees**
4. Overall regression pass rate does not predict trouble: 7.0 98.2%, 7.3 99.6%, 7.6 99.5%, 7.9 99.6%, while good release 7.7 was 96.7% because of 8 out-of-date tests. The gate should be all cases run, 100% of critical path passed, and every failure explained.
   - The work **agrees**
5. Open S1/S2 on each go/no-go date, from created and resolved dates in the defect export: 7.0 has 3, 7.1 has 1, 7.5 has 1, all others 0. Open S3/S4 are not a gate (25 open at Nov 11, 2026).
   - The work **agrees**
6. Fixed requirements from the email thread: pilot of 5 to 7 delivery days at three branches with at least one dead-zone branch; zero unexplained mismatches; net gallons equal to the meter register to the tenth; out-of-gas ticket cannot close without a leak check; known-issues sheet two full working days before wave 1; no wave 1 in the last three or first two working days of a month, on a Friday, or the day before a holiday; next wave held if RouteHand calls exceed 25 in a day; records kept three years.
   - The work **agrees**
7. Sign-off and waivers: Ruiz tests, Sanchez build and rollback, Pierce pilot, Young reconciliation, Phillips service desk, Lindqvist only when metering, price/tax or leak check is touched, Dean makes the call. A waiver needs Dean and Sandoval both in writing, for one release, with an expiry date. No waiver on gallons, price and tax, or leak check. 7.10 touches price and tax (cylinder deposits), so Lindqvist would be expected to sign.
   - The work **agrees**
8. Severity is rewritten by effect, not frequency: an intermittent fault in gallons, money, duplicate or lost tickets, or the leak check is S1 or S2. Hotfix lane: same-build rule, cases for the changed area plus full critical path, short field check, rollback ready and named approval. History: 7.0.1 went out in about 16 hours on a smoke test and broke belt printers; 7.3.1, 7.6.1 and 7.9.1 ran area cases, critical path and a short pilot and were good. A full-shift (about 9-hour) offline case belongs in the critical path.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
