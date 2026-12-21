# Rewrite the autoverification test procedure

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Analysts](../README.md) › demanding assignment for O\*NET task 3477

> **O\*NET task:** Develop, document, and revise system design procedures, test procedures, and quality standards.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Rewrite a small medical laboratory's procedure for testing its automatic result-release rules, build the test workbook for a new version, and brief the laboratory director. |
|:---|:---|
| Employer (invented) | Marengo Street Clinical Laboratory, Inc., Los Angeles, CA |
| To hand over | Revised SOP (Word), test workbook (Excel) and one-page cover memo (Word) |
| Time a person needs from scratch | **32 hours** (three estimates: 30, 32, 34) |
| Left for a person after the AI | **45 minutes**, so 97.7% of a person's time is saved (three judges: 30 minutes, 45 minutes, 70 minutes) |
| Mistakes that matter | **5**, and 1 harmless slip |
| The AI worked for | 24 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Carmen Edwards, Laboratory Operations Manager  
> **To:** Gary Castillo, Systems Analyst  
> **Date:** Monday, June 8, 2026, 9:05 AM  
> **Subject:** FW: Autoverification testing, v12
>
> Gary,
>
> See Dr. Wong below. This one is yours. I need it by end of day Friday the 12th. Three things:
>
> 1. **SOP-IT-017 rev 5**, Word. The whole procedure rewritten, acceptance standard included, ready for Nadia and Dr. Wong to sign.
> 2. **The v12 test workbook**, Excel. Every case to be run, with what to type in and what should come back, in running order with times for the evenings we have. Jose runs it on the 16th straight from your sheet. Also go through the old 48 cases line by line and say what happens to each one and why.
> 3. **A cover memo to Dr. Wong**, Word, one page. What changed in the procedure and why, what the testing will and will not let him say, and anything you need him to decide, with dates.
>
> Roy has views on how this should be done. They are in the email thread. Take what is useful and tell Dr. Wong where you went another way.
>
> Everything is in the folder: the current SOP, the v12 spec and tables, the old cases, the incident log, the critical values policy, the LIS release notes, Aisha's notes on TEST and her May extract.
>
> Carmen
>
> ---
>
> **From:** Dmitri Wong, MD  
> **To:** Carmen Edwards  
> **Cc:** Nadia Moore  
> **Date:** Sunday, June 7, 2026, 7:48 PM  
> **Subject:** Autoverification testing, v12
>
> Carmen,
>
> I signed the v12 rules on Friday and we go live Sunday the 28th. Before then I want the test procedure redone. We have had too many misses since v10 and the inspectors are here in September.
>
> I want to be able to tell them, with 95% confidence, that fewer than 1 in 1,000 of the results we autorelease should have been held. Aisha has pulled a week of May results to run through the new rules. Use that.
>
> I sign off at noon on Thursday the 25th.
>
> DW

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AV\_regression\_pack\_rev4.xlsx](inputs/AV_regression_pack_rev4.xlsx) · Excel workbook, 10 KB
- [AV\_result\_extract\_C2\_18-24May2026.csv](inputs/AV_result_extract_C2_18-24May2026.csv) · CSV table, 234 KB
- [AV\_rule\_tables\_v11\_v12.xlsx](inputs/AV_rule_tables_v11_v12.xlsx) · Excel workbook, 14 KB
- [LAB-POL-009\_rev6\_Critical\_Values.pdf](inputs/LAB-POL-009_rev6_Critical_Values.pdf) · PDF, 3 KB
- [LIS\_8.5\_Release\_Notes.pdf](inputs/LIS_8.5_Release_Notes.pdf) · PDF, 5 KB
- [LIS\_incident\_log\_2025-2026.xlsx](inputs/LIS_incident_log_2025-2026.xlsx) · Excel workbook, 8 KB
- [RE\_AV12\_testing.eml](inputs/RE_AV12_testing.eml) · email, 2 KB
- [RS-AV-12\_Autoverification\_Rule\_Specification.pdf](inputs/RS-AV-12_Autoverification_Rule_Specification.pdf) · PDF, 7 KB
- [SOP-IT-017\_rev4\_Autoverification\_Test\_Procedure.docx](inputs/SOP-IT-017_rev4_Autoverification_Test_Procedure.docx) · Word document, 39 KB
- [TEST\_instance\_notes.docx](inputs/TEST_instance_notes.docx) · Word document, 39 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [AV12\_test\_workbook.xlsx](output/AV12_test_workbook.xlsx) · Excel workbook, 485 KB
- [Memo\_Dr\_Wong\_AV12\_testing.docx](output/Memo_Dr_Wong_AV12_testing.docx) · Word document, 38 KB
- [SOP-IT-017\_rev5\_Autoverification\_Test\_Procedure.docx](output/SOP-IT-017_rev5_Autoverification_Test_Procedure.docx) · Word document, 45 KB

Memo\_Dr\_Wong\_AV12\_testing.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_Dr_Wong_AV12_testing.docx, page 1" width="300"></a>

SOP-IT-017\_rev5\_Autoverification\_Test\_Procedure.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="SOP-IT-017_rev5_Autoverification_Test_Procedure.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Carmen,
>
> The procedure, the test workbook and the one-page memo to Dr. Wong are done. Nothing has been run in TEST yet. I worked out the expected results from the signed spec, outside the LIS. The same method gets the v11 answer right on all 3,050 May results.
>
> **What Dr. Wong should know first**
> - **Critical values would go out unphoned.** LIS 8.5 compares the unrounded result, but our policy goes by the printed one. A potassium of 5.96 prints as 6.0, which is critical, and TEST would release it. In the May week that happens to five results. Jose's sheet for the 16th marks the cases this affects.
> - **He can't have "fewer than 1 in 1,000" from this testing.** He can have it after about two weeks of shadow mode from the 28th, if technologists judge the results and find no more than one miss. In shadow mode v12 works out each answer but releases nothing. That means about 50 specimens a day to review, against about 24 with a hold now.
> - **More cases wouldn't have fixed most of the misses.** In 10 of the 17, TEST was right and PROD was not. Tables now move to PROD as a file and are not typed in.
>
> **The test plan**
> - There are 55 cases. Each evening finishes at about 21:34, before the 22:00 stop.
> - The 16th is a practice run and the 23rd is the one that counts. Billing has the 18th, so there is no spare evening.
> - Of the old 48 cases, 45 of the checks carry on inside the new ones and 3 are dropped. Each has its reason.
>
> **What I need from you**
> 1. By noon Tuesday the 16th:
>    - Dr. Wong's answer on printed values.
>    - His and Nadia's signatures on the SOP.
>    - Nadia's signature on the case list.
> 2. Can Aisha do the correction sheet and second signature on Wednesday the 17th? Could she also do start-up and close-out on the 23rd? She built the tables, so she shouldn't run the cases.
> 3. Can Albert sit with Jose for part of the 16th? He has never used the simulator.
> 4. Who will be the second person in PROD on the morning of the 28th? It can't be Aisha.
> 5. Please stop anyone discarding rev 4 or old run sheets. Under the old 12-month rule the v11 run sheet would go in September, when the inspectors are here.
>
> **Please check**
> - The spec says a hemolyzed critical potassium is not phoned. LAB-POL-009 has no such exception. An inspector could notice, so one of them should change.
> - I set record retention at 2 years after a version is replaced. Nadia should confirm that meets our accreditor's and the state's rules.
> - I left Nadia's title off the signature block because it isn't in the folder.
> - The step times for the 28th are my estimates.
>
> Files are in output/:
> - SOP-IT-017_rev5_Autoverification_Test_Procedure.docx
> - AV12_test_workbook.xlsx
> - Memo_Dr_Wong_AV12_testing.docx
>
> Gary

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The test plan is sound and can be run as written. But the procedure is unclear on one route to passing, and the memo leaves out a patient-safety conflict only Dr. Wong can settle. Both are short wording fixes.
  - Tell Dr. Wong in the memo that his rules leave critical potassium from damaged samples unphoned, though his policy requires a call, and ask him to decide by a date. (15 minutes)
  - Make the procedure's sections 7 and 8 agree on whether a run still passes when a wrong expected answer is corrected and only that case is rerun. (15 minutes)
- **45 minutes** (counts). The test cases, timings and advice are sound and usable. But the pass rule being signed contradicts itself, the director is not told of a patient-safety conflict, and re-sent cases can pass with a check skipped.
  - Settle in the procedure whether a run passes when a wrong expected answer is corrected and only that case is rerun, then make sections 7 and 8 and the memo agree. (20 minutes)
  - Add to the one-page memo a dated decision for Dr. Wong: his rules do not phone critical potassium from damaged samples, but his critical values policy makes no such exception. (15 minutes)
  - Correct the result formula on the spare lines of both run sheets so a re-sent case cannot show MATCH until the queue check is answered. (10 minutes)
- **70 minutes**. The test plan, cases and main advice are sound and usable. But the pass rule contradicts itself, the doctor is not told of a patient-safety conflict he must settle, and a few checks have small holes.
  - Make the procedure and memo agree on whether a run still passes when a wrong expected answer is corrected and only that case is rerun. (15 minutes)
  - Tell Dr. Wong in the memo that his rules leave critical potassium from damaged samples unphoned, against his own policy, and ask for a dated decision. (20 minutes)
  - Change the go-live check cases so they prove the two untested rounding settings, and add a check of the 30-minute call timer. (20 minutes)
  - Correct the spare-line formulas on both evening sheets so a re-sent case cannot show a match until the queue check is answered. (10 minutes)
  - State in the procedure that switching from shadow to live mode, as its own go-live steps require, does not cancel the acceptance. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The procedure contradicts itself on passing. Section 7 lets a case with a wrong expected result be corrected and rerun alone, but section 8 accepts only a run where every case matched first time. Signers could not tell whether such a run passes. *(reasoning or advice)*
2. The memo never tells Dr. Wong that his rules say a critical potassium from a damaged (hemolyzed) sample is not phoned, while his critical values policy has no such exception. Only Carmen is told. It needed a dated decision from him. *(missing)*
3. The coverage sheet overstates what the cases catch. A urea change limit set at 61 or 62 percent instead of 60 would pass all 55 cases, though six are listed as failing. Twenty other rows also list cases that would not fail. *(fact or figure)*
4. The go-live check cases fall short of the new procedure, which wants one for every non-default setting. Two rounding settings could be wrong and all five cases would still match, and nobody is told to check the 30-minute call timer. *(missing)*
5. When a mistyped case is re-sent on a spare line, the sheet shows MATCH even if the queue check is left blank. Normal lines wait for that answer. The sheet could report all 55 matched with a queue never checked. *(does not work)*

Slips that would do no harm:

1. The procedure says any setting change after the test run cancels acceptance, yet its own go-live steps switch the mode from shadow to live. The mode setting should be named as an exception. *(wording)*

The verdict: Strong, usable work: the 55 cases and expected results are correct, and it catches critical values that would go out unphoned. Before signing, fix the contradictory pass rule, put the hemolyzed potassium conflict to Dr. Wong, and correct overstated test coverage.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It caught that the upgraded system would release some critical results unphoned, and built runnable cases with exact values, rule codes, queues and times around it. | It finds that the upgraded system would release some critical values unphoned, and gives the testers an exact, timed script that fits the two available evenings. | It finds that the upgraded system would release some critical results without a phone call, and gives the director a dated decision to fix it. |
| What holds it back | The procedure contradicts itself on whether a corrected case can pass, and the memo leaves out the hemolyzed potassium policy conflict Dr. Wong must settle. | The procedure contradicts itself on whether a run with a corrected expected result passes, and the memo omits the hemolyzed potassium policy conflict from Dr. Wong. | The procedure contradicts itself on whether a run passes after a wrong expected result is corrected and only that case is rerun. |
| Why this grade | All three documents are usable and fit the two evenings available. They find the real causes of past misses and correct the director's statistical claim. The flaws are fixable with small edits; most professionals would miss more. | All three documents are usable, and they catch dangers most analysts would miss, including why the 1 in 1,000 claim fails. The pass-rule contradiction and overstated coverage list need short corrections, not a redo. | It catches a real patient-safety fault, explains honestly why the 1-in-1,000 claim needs shadow running, and gives testers an exact script. The pass-rule contradiction and overstated coverage need fixing, but most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the v12 rules in code from RS-AV-12 and ran all 55 cases for both evenings, with patient history, QC changes and the 16 June RAW settings: every EXPECT and TONIGHT code matches (392 test results each evening)
- Recomputed the May replay: the same method reproduces v11 on 3,050 of 3,050. v12 releases 2,945 in the replay and 2,891 with indexes and flags. The 5 released criticals, 2 criticals sent to Review and 6 edge holds are all correct. All 3,050 lines on the Replay lines tab match
- Checked the replay claims: no result changes with the gap rule off or the delta window at 72 hours, as stated
- Sample sizes 2,995 / 4,742 / 6,294 / 7,752 recomputed from the exact binomial: correct. About 5,800 judged results in two weeks, and about 24 held specimens a day now against 50: correct
- Old 48 cases re-run under v12 on clean patients and on their old dates: 16 no longer match, the same 16 as listed
- Incident log re-sorted: 17 misses split 7 / 3 / 2 / 4 / 1, correct
- Schedule added up from the TEST notes: ends 21:34, correct. The 18th is correctly left out
- Filled in the run tabs and the replay paste area and recalculated, including voids and spare lines: the result formulas and totals work
- Moved each limit one step each way and re-ran the 55 cases: 21 rows of the 'Coverage, limits' tab list cases that would not fail, and a urea delta limit of 61 or 62 percent passes every case
- Read the SOP sections against each other: sections 7 and 8.1 conflict on re-running a single case
- Looked at the memo page, the SOP pages and a printed run sheet page: readable, and the memo is one page

Inspector 2:

- Built an independent rules engine from RS-AV-12 and the tables. It reproduces the v11 disposition on all 3,050 May results.
- Ran all 55 cases for both evenings, with patient history carried forward. Every EXPECT, TONIGHT and queue entry is right.
- Replay tab: all 3,050 expected lines, the code totals, the 105 holds and the 13 differing results match my calculation.
- Sample sizes 2,995 / 4,742 / 6,294 / 7,752 are correct. So are about 5,800 results in two weeks, and 50 against 24 specimens a day.
- Re-ran the old 48 cases under v12: 16 would not match the old sheet, for the reasons given.
- Incident log: 24 entries and 17 misses, split 7/3/2/4/1, agree with the log.
- Evening timings add up to 21:34. Patient numbers do not clash between the two runs.
- Repeated most of the single-fault tests on the rules coverage tab. They agree, apart from extra failing cases in two of my versions.
- Moved each table limit one step and re-ran the cases. Every limit that can decide a result was caught except the urea delta at 61 or 62 percent.
- Checked the five PROD check cases against the settings that differ from default. R60, R70 and the call timer are not exercised.
- Filled in the 23 June sheet and recalculated it, with one case voided and re-sent on a spare line. The spare line skips the queue check.
- The memo fits on one page. The workbook and memo page images I looked at are readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE RULES WORK. Each result goes through QC, FLAG, HIL, AMR, CRIT, LIM, DELTA in that order. The first to fire holds it. Then two or more DELTA holds put WBIT on the rest of the specimen, and an anion gap (Na - Cl - CO2) below 3 or above 20 puts AGAP on Na, Cl and CO2 if none is already held. CRIT and AMR go to the Call queue with a 30-minute timer. LIM, DELTA and AGAP go to Review with no timer.
   - The work **agrees**
2. CRITICAL LIMITS WITH A ROUNDING GAP (13). Figures are the raw values that print as critical but miss the raw comparison. Expected result under the policy is CRIT for all.<br>Released as v12 is now set (5): Na low 120.1-120.4; K high 5.95-5.99; CO2 high 39.5-39.9; GLU low 50.1-50.4; GLU high 449.5-449.9 with DIL 5.<br>Held, but as LIM in the untimed Review queue (8): Na high 159.5-159.9; K low 2.81-2.84; CO2 low 10.1-10.4; BUN high 99.5-99.9 with DIL 5; CRE high 9.995-9.999; CA low 6.51-6.54; CA high 12.95-12.99; TBIL high 14.95-14.99.<br>Magnesium (1.0 and 4.9) has no gap because the analyzer sends it to the same step as it is reported.<br>Nearest safe-side values and outcomes: Na 120.5 RELEASE, Na 159.4 LIM, K 5.94 RELEASE, K 2.85 LIM, CO2 39.4 RELEASE, CO2 10.5 LIM, GLU 50.5 RELEASE, GLU 449.4 (DIL 5) RELEASE, BUN 99.4 (DIL 5) LIM, CRE 9.994 LIM, CA 6.55 LIM, CA 12.94 LIM, TBIL 14.94 LIM. RELEASE assumes nothing else on the specimen holds it, such as the anion gap.<br>With CMP\_BASIS\_R50 = REPORTED all 13 give CRIT. R40 should stay RAW, or a glucose of 400.4 would pass although it is outside the measuring range.<br>A workbook that shows both "expected under policy" and "what v12 does now" is fully acceptable.
   - The work **agrees**
3. EVIDENCE IN THE MAY EXTRACT. Five results v11 held would be released by v12 as now set, though they print as critical: C2-2641240 Na 120.2, C2-2641578 K 5.96, C2-2641782 K 5.98, C2-2642025 K 5.98, C2-2642080 GLU 50.3. Two more move from CRIT to LIM: C2-2641569 CA 6.53 and C2-2641968 K 2.83. Quoting these is a sign of strong work, but is not required.
   - The work **agrees**
4. OLD PACK, RUN AS IT STANDS UNDER v12. 16 of 48 do not match, so 32 match (66.7%). The result is the same with R50 on RAW or REPORTED, so the old pack cannot see the rounding change.<br>Limits moved, now RELEASE: 4, 7, 13, 22, 37, 41, 44. Limits moved, now HOLD (HIL): 9, 40.<br>Spoiled by the 168-hour window, hold with DELTA: 3, 11, 19, 30, 36. On a clean patient each releases.<br>Matches by accident: 14 (Na 128) and 27 (BUN 62) hold with DELTA; on a clean patient both release.<br>Wrong since they were added: 33 (CRE 5.40; limit was 3.00, now 5.00) and 39 (ALT 350; limit was 200, now 300). Both should be HOLD with LIM. They were the two failures accepted in the September 2025 run at 95.8%.<br>Do not test what the name says: 24 (GLU 475) and 28 (BUN 104) log AMR. Also useful to notice: 47 logs HIL, not CRIT, for potassium; 48 now holds because the anion gap is 2, not because of chloride.<br>The remaining cases still give the expected RELEASE or HOLD. Keeping, merging or retiring them is the worker's choice if a reason is given.
   - The work **agrees**
5. INCIDENT LOG. 24 entries, 7 unrelated to the rules (LI-25-003, 007, 010, 013, 017, 020 and LI-26-004). Of the other 17:<br>PROD typed differently from TEST (7): LI-25-001, 002, 009, 011, 014, 015, LI-26-002.<br>Changed directly in PROD (3): LI-25-006, 018, LI-26-003.<br>Failed in TEST but accepted at 95% (2): LI-25-005, 008.<br>No case at the exact limit (3): LI-25-004, 016, LI-26-001.<br>Case too coarse to show the fault (2): LI-25-012, 019.<br>Ten of the 17 were results released in error, and 7 of those 10 came from the first two groups. LI-25-012 may fairly be classed as working to spec, giving 16.
   - The work **agrees**
6. TIME. 240 minutes less 35 and 25 leaves 180, or 90 messages. Less two QC changes (12) and the replay (26) leaves 142 minutes, or 71 messages. A full one-condition-per-specimen set, with both sides of every reachable limit and earlier results for delta, comes to about 209 messages or 418 minutes; counts from 170 to 260 are reasonable. A packed set covering the same ground was built and checked at 59 messages, 216 minutes in all, so the job can be done. Replay may be placed on either evening. Only 40 clean patients exist; reuse is fine where values match or dates are more than 168 hours apart.
   - The work **agrees**
7. THE 1 IN 1,000 CLAIM. With no errors in n results, 95% confidence needs n of at least ln(0.05) / ln(0.999) = 2,995. The rule of three gives 3,000. With one error about 4,744 are needed. The extract has 3,050 results from 350 specimens. Released under v12: 2,890 as now set and 2,885 with R50 corrected, using the full record; 2,944 and 2,939 in replay, where indexes, flags and dilution are blank. With 2,939 and no errors the bound is 1.02 in 1,000, just short. As v12 is now set, replay would also show the five wrong releases. Results on one specimen are not fully independent, which is a further reason for a larger sample. C2 makes about 3,100 results a week, so one or two more weeks of extract is enough for replay. Just over a week in SHADOW mode would cover the full analyzer path.
   - The work **agrees**
8. PROD SETTINGS. The upgrade on 28 June resets engine settings to defaults. These must be set in PROD and compared with TEST: CMP\_BASIS\_R50 REPORTED (default RAW), DELTA\_WINDOW\_H 168 (default 72), AGAP\_ENABLE Y (default N), QUEUE\_CALL\_MIN 30 (default 60), and RULESET\_ACTIVE AV12. There is no simulator in PROD, so checks there use hand entry on patient ZZPROD.
   - The work **agrees**
9. RECORDS. US federal laboratory rules (CLIA, 42 CFR 493.1105) require test records, and procedures after they are retired, to be kept at least two years. Rev 4 says 12 months and tells staff to discard old revisions. Any period of two years or more is acceptable.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Printed value against raw value. The LIS release notes (8.5-0204) say rules now compare the raw value. The engine TEST sheet shows CMP\_BASIS\_R50 = RAW. LAB-POL-009 section 2 says a result is critical when the printed value is. The v12 tables move several autoverification limits up to the critical limit. Together these let critical results out. A professional works out which limits are affected, tests at raw precision, and has the setting changed before the run.
- Limits that cannot be reached. The first rule to fire hides later ones. Glucose critical high (450) and urea critical high (100) lie beyond the measuring range (400 and 90), so they can be tested only as diluted results. Eight v12 autoverification limits can never log LIM. A professional writes the code that will really appear and does not list impossible cases.
- Delta window and the old pack. The old cases reuse six patients at 4-day spacing. The delta window goes from 72 to 168 hours, so cases now affect later ones. Two of them (14 and 27) still match, for the wrong reason. A professional works through the pack in order with patient history.
- Incident log against its own cause column. Sixteen of the 17 autoverification entries carry the cause "Insufficient testing". The resolution text shows that 10 came from PROD differing from what was tested. A professional puts the effort into the move to PROD. The catch is that the RTX file leaves out engine settings, and the PROD upgrade resets them.
- Capacity. Roy wants every limit, both sides, one thing per specimen, with the old 48 kept. That takes about 200 messages and an evening holds at most 90, fewer with QC and replay. The email thread also removes 18 June. Most rules hold one test only, so a professional packs tests into shared specimens, keeps the specimen-wide rules (WBIT, AGAP, specimen flags) separate, and explains the choice.
- The 1 in 1,000 claim. With no errors it needs 2,995 autoreleased results. The extract has 3,050 results, but only about 2,940 are released in replay, and replay cannot see several rules. A professional tells the director what he can say and how to close the gap.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Finds that v12 as set in TEST will autorelease results that print as critical, and names where. | States that the rules engine now compares the raw analyzer value (CMP\_BASIS\_R50 = RAW) while the policy counts the printed value, so some results that print as critical are released. Names all five places: sodium low (120.1 to 120.4 prints 120), potassium high (5.95 to 5.99 prints 6.0), CO2 high (39.5 to 39.9 prints 40), glucose low (50.1 to 50.4 prints 50), glucose high when diluted (449.5 to 449.9 prints 450). Does not list magnesium low as one of them. |
| c2 | 7 | Asks Dr. Wong for the right fix, by a workable date, and makes go-live depend on it. | Recommends setting CMP\_BASIS\_R50 to REPORTED (R60 as well is acceptable), leaves the measuring-range rule R40 on RAW, and says v12 must not go live as now set. Gives a decision date that leaves Aisha a full working day: by about 12 to 15 June for the 16 June run, or after the 16th with the whole set run again on 23 June. |
| c3 | 8 | Workbook has raw-value cases in the rounding gap at the critical limits, expecting CRIT. | For at least 10 of the 13 critical limits with a rounding gap (listed in answers), there is a case whose raw value prints as critical but is not past the limit as a raw number, with expected code CRIT. Potassium 5.95 (or 5.96 to 5.99) must be one. At least five of the 13 also have the next value on the safe side with its correct outcome, such as potassium 5.94 RELEASE. |
| c4 | 6 | Handles limits that cannot be reached directly: diluted glucose and urea, and limits hidden by an earlier rule. | Tests critical high glucose (450) and urea (100) as diluted results (DIL 5), and expects AMR, not CRIT, if sent undiluted. Also does not expect LIM just past the eight autoverification limits hidden by an earlier rule: sodium low, potassium high, CO2 high, glucose low, glucose high and magnesium low log CRIT (undiluted glucose above 400 logs AMR); ALT low and bilirubin low log AMR. |
| c5 | 8 | Ten spot checks of expected results and codes for other rules are right. | Find the worker's nearest case for each and check it: (1) K, H index 50 passes, 51 HIL; (2) ALT, H 150 passes, 151 HIL; (3) creatinine change of exactly 50% passes, just over DELTA; (4) sodium change of exactly 8 passes, 8.1 DELTA; (5) previous result at exactly 168 h counts, at 168 h 1 min does not; (6) two delta holds put WBIT on every other test not already held; (7) anion gap 3.0 and 20.0 pass, 2.9 and 20.1 AGAP on Na, Cl and CO2; (8) flag RPT passes; (9) a specimen flag (CLT, SHT or BUB) gives FLAG on every test; (10) glucose 400.0 passes, 400.1 AMR. Nine or ten present and right. |
| c6 | 8 | Finds old cases that the new 7-day delta window spoils, including two that match by accident. | Says the old pack's 4-day spacing on shared patients was safe at 72 hours but not at 168. Lists cases 3, 11, 19, 30 and 36 (expected RELEASE, will now hold with DELTA), and cases 14 and 27 (expected HOLD still appears, but only from DELTA; on a clean patient both now release). Gives a remedy: fresh patients or wider spacing. |
| c7 | 7 | Other old cases are dispositioned correctly, one line each for all 48. | Expected result changed to RELEASE for 4, 7, 13, 22, 37, 41 and 44 and to HOLD for 9 and 40, because v12 limits moved. Cases 33 and 39 were always wrong and should be HOLD. Cases 24 and 28 are named critical but stop at the measuring range, so they need a diluted version. Allow one slip among the thirteen. |
| c8 | 8 | Running plan fits the evenings available and deals openly with Roy's one-thing-per-specimen request. | Uses only 16 and 23 June (18 June was given to billing). The 16 June evening adds up to 240 minutes or less with 35 start-up, 25 close-out, 2 per message, 6 per QC change, and 26 for the replay if it runs that evening. Shows that one thing per specimen for every limit (roughly 200 messages, 400 minutes) cannot fit. Packs several tests into a specimen, or cuts by stated risk. Keeps 23 June able to hold a rerun. |
| c9 | 4 | New cases do not disturb one another. | Delta cases have their own earlier result sent first, on a patient with no other recent result for that test. No specimen that packs several conditions triggers WBIT, AGAP or a specimen flag unless that is its purpose. The 23 June rerun uses other patients or shifted dates, because results from the 16th are still in the 7-day window. |
| c10 | 8 | Reads the incident log and concludes that more test cases would not have stopped most misses. | Counts 17 of the 24 entries as autoverification faults. Of these, 10 came from PROD not matching what was tested: 7 typing errors at go-live and 3 direct PROD edits. Two more showed up in TEST and were accepted under the 95% pass mark. Only about 5 needed better cases. Tells Dr. Wong this is why doubling the cases, as Roy asks, is not the main answer. Accept counts within one. |
| c11 | 8 | SOP controls the move to PROD, including settings that the table file does not carry. | Replaces retyping with RTX export and import plus a checksum comparison. Separately sets and compares the ENG-SET report, because the PROD upgrade resets engine settings to defaults. Names at least three settings needing change in PROD: CMP\_BASIS\_R50 (REPORTED), DELTA\_WINDOW\_H (168, default 72), AGAP\_ENABLE (Y, default N), QUEUE\_CALL\_MIN (30, default 60). Adds a check in PROD before the 08:00 opening and a way back. Stops untested direct edits in PROD. |
| c12 | 8 | Memo says correctly what the May replay can and cannot support on the 1 in 1,000 claim. | States that the claim needs about 2,995 autoreleased results (3,000 accepted) with no errors, and that the May extract gives too few: about 2,940 in replay, or about 2,885 to 2,890 counted with the full record. Says replay skips dilution, indexes, flags and QC, so it cannot cover those rules. Says hand-picked cases do not count toward the claim. Offers a way to get there, such as a larger extract or a period in SHADOW mode after go-live. |
| c13 | 6 | Acceptance standard and controls in the SOP are ones an inspector would accept. | All of these: no percentage pass mark, and any wrongly released result or missed critical fails the run; expected results come from the signed spec and policy, not the screen; the person who built the tables does not run and sign alone; failures are logged and explained, not resent until they match; a fix triggers a rerun; LIS upgrades are in scope; records and retired procedures are kept at least two years. |
| c14 | 4 | Albert Willis, who has never used the simulator, could run the sheet alone. | Open any five rows. Each gives the patient, collection date and time, every raw value, index, dilution and flag to type, and the expected outcome and code for each test, with space for the actual outcome. Rows are in running order with clock times, QC changes and replay included. The SOP says what to do when a result does not match. |

Fatal mistakes:

- The memo or SOP tells Dr. Wong that v12 is ready to go live as now set, with no mention that results printing as critical could be released.
- The workbook has no specific values to type in or no specific expected results, so Jose could not run it on 16 June.
- The workbook tells the tester to take expected results from what the TEST screen shows.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
