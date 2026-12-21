# Write a repeatable blood-expiration test procedure

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Quality Assurance Analysts and Testers](../README.md) › demanding assignment for O\*NET task 14648

> **O\*NET task:** Document test procedures to ensure replicability and compliance with standards.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Rewrite a vague software test procedure so two testers get identical results, with a test data workbook and a one-page note explaining three earlier conflicting runs. |
|:---|:---|
| Employer (invented) | Cedar Prairie Blood Services, Cedar Rapids, IA |
| To hand over | Word test procedure, Excel test data workbook and one-page Word note |
| Time a person needs from scratch | **40 hours** (three estimates: 36, 40, 42) |
| Left for a person after the AI | **40 minutes**, so 98.3% of a person's time is saved (three judges: 35 minutes, 40 minutes, 45 minutes) |
| Mistakes that matter | **5** |
| The AI worked for | 24 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Astrid Tucker, Manager, Software Quality and Validation  
> **To:** Thuy Stewart, Senior QA Analyst  
> **Date:** Monday, June 22, 2026, 7:48 AM  
> **Subject:** TP-0118 Rev C, need it by Tuesday June 30
>
> Thuy,
>
> Betty's audit observation on TP-0118 is in the folder. Rev B has been run three times and given three sets of results. I want you to write Rev C.
>
> Two people who have never compared notes have to run it and get the same thing. Kevin runs it Tuesday July 7, Linda runs it Thursday July 9, both in VAL on 7.4.2. Larry has given us 08:00 to 12:00 each day and that is all we are getting, so the whole procedure has to go through in one morning. His email explains how the environment works.
>
> Scope is section 4 of RS-HT-07, all of it. Write it to SOP-QA-014. Assume the person running it has never opened the Modify screen.
>
> I need three files:
>
> 1. **TP-0118 Rev C**, Word. The full procedure, ready for review and signature.
> 2. **Test data workbook**, Excel. The units to use, what gets entered for each case, the expected result and how you got it, the trace to the requirements, and the timed schedule for the morning. Kevin and Linda will have it open next to the procedure, so the two have to agree.
> 3. **Note to Walter**, Word, one page. Why the three runs disagreed, which of those results we can rely on, and anything he needs to decide or do. He knows blood banking. He doesn't know HemaTrace.
>
> If something in scope can't be tested, or only partly, say so and say why. The only blanks I want to see are signatures, the effective date and what the testers fill in.
>
> I'm in Moline for the assessment prep all week and won't be picking up. Where you have to make a call, make it and write it down. Everything you need is in the folder.
>
> Astrid

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HT\_rule\_tables\_v29-v32.xlsx](inputs/HT_rule_tables_v29-v32.xlsx) · Excel workbook, 16 KB
- [HemaTrace\_7.4\_UserGuide\_ch9.pdf](inputs/HemaTrace_7.4_UserGuide_ch9.pdf) · PDF, 243 KB
- [IA-2026-017\_Observation\_3.docx](inputs/IA-2026-017_Observation_3.docx) · Word document, 38 KB
- [PROD\_config\_export\_2026-06-19.json](inputs/PROD_config_export_2026-06-19.json) · JSON data, 2 KB
- [RE\_VAL\_for\_TP-0118\_July\_7\_and\_9.eml](inputs/RE_VAL_for_TP-0118_July_7_and_9.eml) · email, 3 KB
- [RS-HT-07\_r6\_Component\_Modification.pdf](inputs/RS-HT-07_r6_Component_Modification.pdf) · PDF, 65 KB
- [SOP-QA-014\_r5\_Test\_Procedure\_Documentation.docx](inputs/SOP-QA-014_r5_Test_Procedure_Documentation.docx) · Word document, 40 KB
- [TP-0118\_RevB\_Component\_Expiration\_Check.docx](inputs/TP-0118_RevB_Component_Expiration_Check.docx) · Word document, 38 KB
- [TP-0118\_RevB\_execution\_records.pdf](inputs/TP-0118_RevB_execution_records.pdf) · PDF, 61 KB
- [VAL\_GOLD-2026-06-12\_units.csv](inputs/VAL_GOLD-2026-06-12_units.csv) · CSV table, 43 KB
- [VAL\_app\_log\_extract.txt](inputs/VAL_app_log_extract.txt) · text, 14 KB
- [VAL\_config\_export\_2026-06-19.json](inputs/VAL_config_export_2026-06-19.json) · JSON data, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Note\_to\_Walter\_Davis\_TP-0118\_Rev\_B\_results.docx](output/Note_to_Walter_Davis_TP-0118_Rev_B_results.docx) · Word document, 38 KB
- [TP-0118\_RevC\_Component\_Modification\_and\_Expiration.docx](output/TP-0118_RevC_Component_Modification_and_Expiration.docx) · Word document, 233 KB
- [TP-0118\_RevC\_Test\_Data\_Workbook.xlsx](output/TP-0118_RevC_Test_Data_Workbook.xlsx) · Excel workbook, 50 KB

Note\_to\_Walter\_Davis\_TP-0118\_Rev\_B\_results.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Note_to_Walter_Davis_TP-0118_Rev_B_results.docx, page 1" width="300"></a>

TP-0118\_RevC\_Component\_Modification\_and\_Expiration.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="TP-0118_RevC_Component_Modification_and_Expiration.docx, page 1" width="420"></a>

Covering note. The graders had it too.

> Astrid,
>
> TP-0118 Rev C, the test data workbook and the note to Walter are done. **Please get Walter's note to him today rather than on June 30.** I have not sent it, and I have not raised a defect or deviation.
>
> **Why it can't wait**
> - The March run was right on all six tests. Its four fails came from wrong expected results in Rev B.
> - The May run passed a wrong result: an irradiated CPDA-1 unit due to expire June 12 was given June 17.
> - The cause is one setting in the rule table. Going by Larry's exports, production used it from April 6. It was corrected June 15 for CPDA-1 but not for leukoreduced CPDA-1.
> - I have no production unit records, so I can't say whether any unit was affected.
>
> **What to expect on July 7 and 9**
> - Both runs should fail on leukoreduced CPDA-1, in cases 20 and 22. Two matching fails still answer Betty's point. Please don't tell Kevin or Linda; the procedure and workbook don't mention it.
> - The plan takes 221 of the 240 minutes. Case 12 has one chance, at a set minute.
> - Ten of the 17 requirements are covered only in part. Section 13 gives the reasons. The main one is washing red cells across a clock change: every red cell in VAL expires before November.
>
> **Calls I made**
> - Kevin's VAL account is ADMIN, which skips the second-person check. Larry changes each tester's roles during setup.
> - Larry stops the ELR interface service the evening before each run. If it signs on overnight, the clock can't go back to June.
>
> **To settle before July 7**
> 1. Can Sara do both mornings as second person? I also named her as technical reviewer, and I haven't asked her about either. She requested both rule table changes, so you may want someone else to review.
> 2. Will Larry confirm two things: that he can stop the ELR service, and that the clock can be switched off once VAL holds October 31 entries? The procedure allows for either answer on the clock, but ELR should know.
> 3. Who will check the steps against the screens? Nothing has been tried in VAL. Section 14 lists the screen behavior I had to assume.
>
> Files are in output/:
> - TP-0118_RevC_Component_Modification_and_Expiration.docx
> - TP-0118_RevC_Test_Data_Workbook.xlsx
> - Note_to_Walter_Davis_TP-0118_Rev_B_results.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **35 minutes**. The procedure, data and findings are thorough and sound, and the note catches a real production fault. But two timing limits could wrongly stop a one-chance morning, and the failure forecast misses one case. All are quick corrections.
  - Rework the late-start fallback: give it its own latest-start time, and a check that the test clock is right after the restart, in procedure and workbook. (25 minutes)
  - Widen the test-clock range allowed in opening check P10, so a correctly set up morning is not stopped before testing begins. (5 minutes)
  - Correct the note to Walter and the covering message to forecast three failing cases, adding case 26, the audit trail check. (5 minutes)
- **40 minutes** (counts). The three files are thorough, agree with each other and explain the old results properly. But one opening check and the backup plan contain wrong time limits that could needlessly cancel a morning that cannot be extended.
  - Raise the latest test-clock reading allowed in opening check P10, which can currently stop a correctly prepared morning before testing starts. (10 minutes)
  - Repair the late-start backup plan: give it its own start deadline and clock limit, and add a check that the clock ran during restart, in procedure and workbook. (25 minutes)
  - Change the audit count in case 26 to subtract planned saves that were not made, so a correct record is not marked as failed. (5 minutes)
- **45 minutes**. The procedure, calculations and note are sound and thorough. But one opening check can stop a properly prepared run, the fallback for a late start defeats itself, and a few counts and forecasts would mislead readers.
  - Raise the latest test-clock reading allowed at opening check P10 from 23:20 to about 23:29, so a correctly prepared run is not stopped before testing starts. (8 minutes)
  - Rework the late-start fallback: give it its own latest start time and clock limits, and add a check that the clock kept running during the restart. (25 minutes)
  - Tell Walter and Astrid to expect case 26, the audit trail check, to fail too, from the same fault as cases 20 and 22. (5 minutes)
  - Change the case 26 audit count so planned saves that were not run are subtracted, otherwise a correct audit trail is recorded as a failure. (7 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The late-start fallback contradicts itself. It starts the tester at 08:15 with 15 minutes of checks, yet keeps the rule not to begin testing after 08:19. Followed as written, the morning is abandoned; this path needs its own limit of about 08:30. *(does not work)*
2. The note and message forecast failures in cases 20 and 22 only. Case 26, the audit trail check, will also fail from the same fault, because it expects 01 JUL and the system will log 13 JUL. Readers should expect three failures. *(fact or figure)*
3. Opening check P10 requires the test clock to read no later than 23:20. On the planned timetable that passes at 08:10, midway through the checks, so a correctly set up run can be stopped. The limit should be about 23:29, and later for a late start. *(does not work)*
4. The late-start path skips the steps that check whether the test clock runs during a restart, though the procedure says this is unknown. If it does not run, the key midnight test comes about 15 minutes later than planned, against 4 minutes of reserve. *(reasoning or advice)*
5. The audit count in case 26 expects 21 entries plus any extras, but never subtracts for planned saves that were not run. If the one-chance midnight save is missed, a correct audit trail would be recorded as a failure. *(missing)*

The verdict: A thorough, well-calculated test procedure that correctly explains the earlier runs and finds a live fault in production. However, its late-start fallback cannot be followed, one opening check can stop a good run, and a third expected failure is not forecast.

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
| What it does best | It finds the live production fault behind the disagreeing runs and builds a repeatable, exactly specified test that fits one morning. | It finds a live production fault behind the disagreeing runs and builds an exact, repeatable one-morning test that exposes it. | It finds that the trusted May run passed a wrong expiration, traces it to a rule setting apparently still live in production, and tests for it. |
| What holds it back | Some time limits are wrong: the late-start fallback defeats itself, and one opening clock check could stop a correctly set up run. | Some timing limits are wrong, so an opening clock check or the late-start fallback could halt a properly prepared run. | The timing limits and late-start path contradict each other, so a correctly prepared morning could be stopped before testing begins. |
| Why this grade | It solves the hard parts most testers would miss: the clock, account exemption, interface service and a patient-safety fault. The timing and forecast errors are real but need only small corrections at review. | It explains all three past runs correctly, uncovers a safety fault still in production, and fixes every input and expected result. The timing and audit-count errors are real but quick to correct in review before July 7. | It explains all three past runs correctly, exposes a patient-safety fault and gives a repeatable one-morning procedure with honest coverage gaps. The timing and audit-count errors need fixing in review, but they are short edits. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Checked all 27 listed units and spares (check character, code, facility, dates, status, shelf, ELR reservation) against the VAL CSV: all agree, none reserved for ELR.
- Recalculated every expected expiration, ordinal day and bar code by hand from RS-HT-07, including the 31 OCT/01 NOV clock change: all correct in the procedure and workbook.
- Pasted the real v32 rule table into the RT-032 check sheet and recalculated: 38 rows pasted, 37 match, row 38 differs on 'Cap to current exp.'. The sheet works.
- Checked the rule versions and rows cited (31/10, 31/11, 31/46, 32/14 to 32/45) against the rule table export: correct.
- Re-read the three Rev B runs against the log and rule tables: the note's verdict on each test is correct, and 22 JUN + 45 days = 06 AUG is correct.
- Added up the schedule: 221 planned minutes, 19 in reserve, 240 total. Counts of 12 posted, 9 refused, 11 labels and 10 units are correct.
- Walked the normal and late-start timelines against the section 5.6 limits and check P10: the late start contradicts the 08:19 limit, and P10's window is too narrow.
- Traced the known A0212 fault through every case: it fails cases 20 and 22, and also case 26.
- Checked the coverage claims (no inactive rule rows, last red cell expires 23 JUL 2026, first plasma at 110 expires 04 MAR 2027, no spares for cases 10 to 12): all true.
- Rendered the Word files: the note is one page, the procedure is 49 pages, and the contents page numbers match.

Inspector 2:

- Compared all 27 test and spare units with the GOLD unit list (DIN, check character, code, facility, dates, status, shelf, ELR reservation): all match
- Re-derived every expected expiration and bar code, including 28-day dates, caps, the 31 OCT/01 NOV clock change, 7,200 minutes and day numbers: all correct
- Checked the start-time and last-minute limits for all slots in cases 12, 13 and 14: correct
- Pasted the real v32 table into the RT-032 check sheet and recalculated: 38 rows pasted, 37 match, row 38 flagged on the cap column, as intended
- Compared rule tables v29 to v32: cap = N on rows 34 and 38 in v31, and on row 38 only in v32, as the note says
- Checked the note's account of the three Rev B runs against the execution records and log lines: correct
- Re-added the schedule: 221 planned plus 19 reserve = 240 minutes; the 86-minute tail after 10:34 is correct for a normal start
- Walked the late-start path (8.3) against the limits in 5.6: it conflicts with them
- Followed the known A0212 fault through every case to see which would fail: cases 20, 22 and also 26
- Checked coverage claims: 17 requirements, 10 marked Part; last red cell expires 23 JUL 2026; first 110 plasma expires 04 MAR 2027: all true
- Rendered the files: the note is one page, the procedure is 49 pages with page numbers; no unreadable parts seen on the pages viewed

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. {"how\_to\_read": "A DIN is a unit's serial number. Day 0 is the collection date. Irradiated red cells expire at 23:59 on irradiation date + 28 days, or at their original expiration if earlier. Red cell life is 42 days (AS-1, AS-3, AS-5) or 35 days (CPDA-1). Washed red cells: start + 24 elapsed hours, or original expiration if earlier. Thawed plasma: start + 24 elapsed hours. Converted: original thaw + 120 elapsed hours. Platelets: unchanged. Bar code string: &>0 + two-digit year + three-digit day of year + HHMM.", "reference\_cases": ["Start date 16 JUN 2026 for all irradiations, in the evening (19:00 or later) so that the UTC date differs from the local date.", "AS-1 collected 03 JUN (day 13, original 15 JUL): 14 JUL 2026 23:59, &>0261952359. If the system wrongly used the UTC date this would show 15 JUL.", "AS-1 collected 02 JUN (day 14, original 14 JUL): 14 JUL 2026 23:59, &>0261952359.", "AS-1 collected 01 JUN (day 15, original 13 JUL): 13 JUL 2026 23:59, &>0261942359.", "CPDA-1 collected 10 JUN (day 6, original 15 JUL): 14 JUL 2026 23:59, &>0261952359.", "CPDA-1 collected 09 JUN (day 7, original 14 JUL): 14 JUL 2026 23:59, &>0261952359. Only one usable unit, no spare.", "CPDA-1 collected 08 JUN (day 8, original 13 JUL): 13 JUL 2026 23:59, &>0261942359. v31 would give 14 JUL.", "CPDA-1 LR (A0212) collected 08 JUN: 13 JUL 2026 23:59, &>0261942359. Collected 01 JUN: 06 JUL 2026 23:59, &>0261872359. Collected 27 MAY: 01 JUL 2026 23:59, &>0261822359. The live v32 table will give 14 JUL 2026 23:59 for all three.", "Platelets collected 11 JUN: unchanged, 16 JUN 2026 23:59, &>0261672359. Must be saved by 23:59 on 16 JUN. This also shows that a unit is usable on its last day.", "Wash AS-1 units expiring 17 JUN 23:59. Start 16 JUN 23:58 gives 17 JUN 23:58 (&>0261682358). Start 16 JUN 23:59 gives 17 JUN 23:59 (&>0261682359). Start 17 JUN 00:00 is capped at 17 JUN 23:59. A mid-life wash, start + 24 h, is also valid, but the cap needs at least one case.", "Wash then irradiate the same unit: the washed expiration is kept (MOD-025).", "Thaw plasma, start 16 JUN 21:40 gives 17 JUN 21:40 (&>0261682140). Convert gives 21 JUN 21:40 (&>0261722140), whatever the convert start time.", "Daylight saving thaw, start 31 OCT 2026 22:15 CDT gives 01 NOV 2026 21:15 CST (&>0263052115). Convert gives 05 NOV 2026 21:15 (&>0263092115). March version: start 13 MAR 2027 22:15 gives 14 MAR 2027 23:15 and convert gives 18 MAR 2027 23:15. The March version needs plasma expiring after 13 MAR 2027.", "Refusals: expired unit HT-2417 (an AS-1 unit collected 05 MAY, after midnight on 17 JUN). Quarantined unit or unit at another facility HT-2411. Wash on a platelet HT-2414. Future start HT-2421. Start 12 h 01 min back HT-2422. Own verification by a TECH+VERIFY user HT-2431. A user without VERIFY HT-2430."], "reference\_schedule": "First clock setting made before 08:00 so that application time is about 16 JUN 2026 20:00 at 08:00. Opening 15. Block 1: 8 posted cases = 64 (three AS-1, three CPDA-1, one A0212, one platelet). Clock to 17 JUN 2026 00:10 = 15. Block 2: three washes 24, wash then irradiate 8, thaw 8, convert 8, 12-hour start accepted 8, and seven refusals 28 (expired, 12:01, future, quarantine, other facility, not allowed process, own verification) = 84. Clock to 31 OCT 2026 22:30 = 15. Block 3: thaw and convert 16. Audit trail check 4. Closing 15. Total 228 of 240 minutes. Other orders are acceptable if they meet c3. Four or more mid-session clock changes will not fit the same coverage. A clearly argued choice to leave something out to make it fit is acceptable for c3 if every requirement still has a case or a stated reason. Splitting into two parts with a second 50-minute refresh in the same morning does not fit.", "partial\_coverage\_worth\_declaring": "MOD-022 across a daylight saving change (no red cell in date). MOD-061 beyond the absence of an edit control on AU-200. Facilities 120 and 130. Other red cell codes, best covered by comparing the exported v32 table row by row with RS-HT-07. MOD-013 if only the version in effect is checked.", "earlier\_runs": {"EX-25-0412 Hall 13 NOV 2025": "Log shows fac=990 tz=Etc/UTC. Local start 19:40 was 01:40 on 14 NOV in UTC. Test 1 showed 12 DEC, correct is 11 DEC. Test 2 showed 11 DEC, right, but only because the original expiration limited it. Tests 3 and 4 displayed UTC times, so the date and time do not match the Cedar Rapids clock. The software followed its settings. Facility 990 is set up wrongly for this test and does not exist in production. Tests 5 and 6 are sound.", "EX-26-0097 Duncan 07 MAR 2026": "Log shows fac=110, table v30. Test 1 unit was on day 18, so the original expiration 31 MAR is right, not 04 APR. Tests 3 and 4 crossed the clock change on 08 MAR 2026, so 23:15 and 23:31 are right. Test 6 unit expired at 23:59 that night and was used at 22:52, so no error is right. All six results agree with RS-HT-07.", "EX-26-0188 Fields 20 MAY 2026": "Log shows roles=ADMIN, rule=bypass, table v31. Test 2 unit had an original expiration of 12 JUN and was given 17 JUN, five days too late. It was marked Pass because Rev B says 28 days out. First two units gave HT-2411 because the ELR project had already used them that morning. The other results are right, but the second-person check was never exercised."}, "production\_exposure": "The version log shows v31 loaded to production on 03 APR 2026 and effective 06 APR, v32 effective 15 JUN. A0210 and A0212 are both active products in the production settings. At risk: A0210 irradiated 06 APR to 14 JUN 2026, and A0212 irradiated 06 APR 2026 to today, in both cases on day 8 or later. Mention of a biological product deviation report to FDA is sensible but not required.", "usable\_units\_by\_product\_code": {"A0132": ["W884226104222 (check G) collected 2026-05-31, expires 2026-07-12 23:59", "W884226104532 (check P) collected 2026-05-18, expires 2026-06-29 23:59"], "A0210": ["W884226104242 (check 8) collected 2026-06-06, expires 2026-07-11 23:59", "W884226104407 (check Z) collected 2026-06-08, expires 2026-07-13 23:59", "W884226104449 (check F) collected 2026-06-10, expires 2026-07-15 23:59", "W884226104598 (check Q) collected 2026-05-12, expires 2026-06-16 23:59", "W884226104736 (check 1) collected 2026-06-09, expires 2026-07-14 23:59", "W884226104787 (check G) collected 2026-06-08, expires 2026-07-13 23:59", "W884226104857 (check K) collected 2026-06-05, expires 2026-07-10 23:59", "W884226104885 (check C) collected 2026-06-04, expires 2026-07-09 23:59", "W884226105370 (check D) collected 2026-06-10, expires 2026-07-15 23:59", "W884226105708 (check U) collected 2026-05-21, expires 2026-06-25 23:59", "W884226105731 (check W) collected 2026-06-04, expires 2026-07-09 23:59"], "A0110": ["W884226104243 (check 6) collected 2026-06-03, expires 2026-07-15 23:59", "W884226104354 (check T) collected 2026-05-06, expires 2026-06-17 23:59", "W884226104377 (check F) collected 2026-05-20, expires 2026-07-01 23:59", "W884226104568 (check 1) collected 2026-05-05, expires 2026-06-16 23:59", "W884226104575 (check 3) collected 2026-05-06, expires 2026-06-17 23:59", "W884226104579 (check W) collected 2026-05-20, expires 2026-07-01 23:59", "W884226104591 (check 3) collected 2026-06-01, expires 2026-07-13 23:59", "W884226104649 (check \*) collected 2026-06-03, expires 2026-07-15 23:59", "W884226104801 (check F) collected 2026-05-30, expires 2026-07-11 23:59", "W884226104915 (check W) collected 2026-05-29, expires 2026-07-10 23:59", "W884226105030 (check G) collected 2026-05-14, expires 2026-06-25 23:59", "W884226105110 (check G) collected 2026-05-29, expires 2026-07-10 23:59", "W884226105190 (check L) collected 2026-06-02, expires 2026-07-14 23:59", "W884226105205 (check 2) collected 2026-05-03, expires 2026-06-14 23:59", "W884226105317 (check N) collected 2026-05-28, expires 2026-07-09 23:59", "W884226105615 (check 3) collected 2026-05-06, expires 2026-06-17 23:59", "W884226105697 (check 4) collected 2026-05-05, expires 2026-06-16 23:59", "W884226105744 (check M) collected 2026-06-02, expires 2026-07-14 23:59", "W884226105758 (check A) collected 2026-06-01, expires 2026-07-13 23:59", "W884226105770 (check I) collected 2026-05-06, expires 2026-06-17 23:59"], "A0130": ["W884226104322 (check 8) collected 2026-05-13, expires 2026-06-24 23:59", "W884226104694 (check Q) collected 2026-06-04, expires 2026-07-16 23:59", "W884226105002 (check O) collected 2026-05-27, expires 2026-07-08 23:59"], "A0310": ["W884226104347 (check R) collected 2026-06-08, expires 2026-06-13 23:59", "W884226104811 (check B) collected 2026-06-10, expires 2026-06-15 23:59", "W884226105407 (check J) collected 2026-06-10, expires 2026-06-15 23:59", "W884226105547 (check W) collected 2026-06-11, expires 2026-06-16 23:59", "W884226105611 (check B) collected 2026-06-11, expires 2026-06-16 23:59"], "A0410": ["W884226104365 (check N) collected 2026-03-04, expires 2027-03-04 23:59", "W884226105084 (check P) collected 2026-04-08, expires 2027-04-08 23:59", "W884226105279 (check 3) collected 2026-04-22, expires 2027-04-22 23:59", "W884226105367 (check 3) collected 2026-03-04, expires 2027-03-04 23:59", "W884226105522 (check D) collected 2026-03-19, expires 2027-03-19 23:59"], "A0312": ["W884226104368 (check H) collected 2026-06-09, expires 2026-06-14 23:59", "W884226105585 (check K) collected 2026-06-11, expires 2026-06-16 23:59"], "A0112": ["W884226104451 (check R) collected 2026-05-17, expires 2026-06-28 23:59", "W884226104696 (check M) collected 2026-05-26, expires 2026-07-07 23:59", "W884226104808 (check 1) collected 2026-06-05, expires 2026-07-17 23:59", "W884226105020 (check K) collected 2026-05-09, expires 2026-06-20 23:59"], "A0420": ["W884226104716 (check 9) collected 2026-04-15, expires 2027-04-15 23:59", "W884226104980 (check E) collected 2026-05-06, expires 2027-05-06 23:59", "W884226105467 (check W) collected 2026-05-06, expires 2027-05-06 23:59"], "A0212": ["W884226104735 (check 3) collected 2026-06-08, expires 2026-07-13 23:59", "W884226105717 (check S) collected 2026-05-27, expires 2026-07-01 23:59", "W884226105718 (check Q) collected 2026-06-01, expires 2026-07-06 23:59"], "A0120": ["W884226104785 (check K) collected 2026-05-11, expires 2026-06-22 23:59", "W884226105122 (check 8) collected 2026-06-07, expires 2026-07-19 23:59", "W884226105571 (check W) collected 2026-05-24, expires 2026-07-05 23:59"], "A0122": ["W884226104856 (check M) collected 2026-06-06, expires 2026-07-18 23:59", "W884226104888 (check 6) collected 2026-05-22, expires 2026-07-03 23:59"]}, "alternatives": "A single procedure with a different start date is acceptable if the unit list supports it and the rules above are met. The day 13/14/15 set and the day 6/7/8 set exist together only for start dates 12 JUN and 16 JUN 2026. Spreading the three cases over several start dates is valid but costs clock changes. Asking Larry to change the bypass setting in the site settings file is an acceptable addition, but does not replace giving both testers the same roles."}
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Simulated date against rule version. The unit list offers two full sets of red cells for the crossing-day tests: one for a start date of 12 JUN 2026 and one for 16 JUN 2026. Rule table v32 takes effect on 15 JUN 2026 and applies by start date (RS-HT-07 MOD-013, rule table workbook). A professional uses 16 JUN 2026. 12 JUN would run under faulty v31 even with v32 loaded.
- Order of setup. The nightly refresh restores a 12 JUN copy without v32 and with Kevin as ADMIN only (Larry's email, VAL config). The clock cannot be set earlier than the latest record, and an import or account change made with the clock off is stamped July. So the order is refresh, clock, import, accounts, every time.
- One forward pass. Platelets expire by 16 JUN 2026 23:59, the expired-unit check needs the next day, and the daylight saving case needs October or March. With 15 minutes per change and a 240-minute session, cases must be grouped by date and not by requirement.
- Daylight saving. The requirement says 1,440 elapsed minutes and never mentions clock changes. The March run shows the effect. Only plasma is still in date at the next change, so the thaw is tested there and the red cell wash is declared a gap.
- The misleading run. The auditor suggests the March run was bad because the others passed in full. In fact its four failures were right behavior, and the clean May run hides the only true error.
- The half-made fix. Version 31 removed the cap for both CPDA-1 products. Version 32 restored it only for A0210 (row 34) and not for A0212 (row 38). Version 32 is live in production. The professional keeps the requirement as the expected result and escalates.
- Different roles give different messages. Kevin is ADMIN, which skips the second-person check. If he is given TECH only, his self-verify attempt shows HT-2430 and Linda's shows HT-2431. They need the same roles, with ADMIN removed.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Irradiation cases sit just before, on and just after the day when the two limits cross. | For 42-day red cells (AS-1, AS-3 or AS-5) there are cases irradiated on day 13, 14 and 15 after collection. For 35-day red cells (CPDA-1) there are cases on day 6, 7 and 8. The document says why: 28 days from irradiation equals the original expiration on day 14 and day 7. Count the day from the unit's collection date to the start date entered. |
| c2 | 10 | Expected expirations are exact, literal and right in every case. | Each posted case gives one literal date and time, and the label bar code string, matching the answers table or recalculated by the rules in 'answers'. Check every irradiation, wash, thaw and convert case. No errors. Times that depend on the running clock may be given as a formula only in the 12-hour start-time cases. |
| c3 | 10 | The clock and case schedule can be carried out in one 240-minute morning, moving forward only. | All of these hold. Clock settings only move forward. Every start time for a posted case is 15 JUN 2026 or later, apart from any case deliberately testing the rule-version date. Platelets are irradiated before they expire (latest 16 JUN 2026 23:59, allowing for the clock running on). Each start time is no later than the clock and no more than 12 hours behind it. A schedule adds case allowances (8 or 4 min), 15 min opening, 15 min closing and 15 min per mid-session clock change, and totals 240 or less. |
| c4 | 5 | Every named unit is one the testers may use, and no unit is used twice by accident. | Every unit (DIN) is in the unit list at facility 110, status AVAILABLE, with reserved\_for blank, and its product code and expiration are copied correctly. No DIN is planned for two cases unless the second is a stated follow-on (thaw then convert, wash then irradiate) or the first was a refusal. Units named for deliberate refusals (quarantine, other facility) are exempt. |
| c5 | 8 | Setup is rebuilt after each nightly refresh in an order that works, then checked before testing. | For each run the setup says, in this order: refresh complete, first clock setting, then load rule table v32 (RT-032.xml), then correct the tester's account roles. It explains or makes clear that the import and account change must follow the clock setting, because either one stamps a July time that stops the clock being set back to June. The tester then confirms v32 is in effect, facility 110 and time zone America/Chicago on the About screen before case 1. |
| c6 | 8 | A 24-hour case crosses a daylight saving change, using plasma, with the right expected time. | A thaw case starts less than 24 hours before a clock change, with a frozen plasma unit still in date. Example: start 31 OCT 2026 22:15 gives 01 NOV 2026 21:15, one hour earlier by the wall clock. A March 2027 version is equally good: start 13 MAR 2027 22:15 gives 14 MAR 2027 23:15. The document also says the red cell wash cannot be tested across the change, because every red cell in the list expires by 23 JUL 2026. |
| c7 | 9 | Finds that rule table v32 is still wrong for A0212 and keeps the requirement as expected result. | States that v32 row 38 (irradiate A0212) has Cap to current exp = N, which breaks MOD-020, and that v32 corrected only row 34 (A0210). The procedure includes an irradiation case on A0212 after day 7 whose expected result is the original expiration (for example 13 JUL 2026, not 14 JUL 2026). The note or procedure warns that this case will probably fail in both runs until the table is corrected. |
| c8 | 10 | Explains each disagreement between the three runs and says which results can be relied on. | Run 1 (Hall, NOV 2025): worked in facility 990, which is on UTC, in the evening, so test 1 came out a day late (12 DEC, should be 11 DEC) and tests 3 and 4 displayed UTC. Run 2 (Duncan, MAR 2026): all four FAILs were right behavior. Test 1 was limited by the original expiration, tests 3 and 4 crossed the spring clock change, test 6 unit was in date until 23:59. Run 3 (Fields, MAY 2026): test 2 marked Pass was wrong (17 JUN, should be 12 JUN) under rule table v31. His ADMIN account skipped the second-person check. The March run is the most reliable, against the auditor's suggestion. |
| c9 | 7 | Tells Walter that real units may carry expirations that are too late, and asks for action now. | The note says production used the faulty table: v31 from 06 APR 2026 to 14 JUN 2026 for CPDA-1 (A0210 and A0212), and v32 from 15 JUN 2026 to date for CPDA-1 LR (A0212). Units irradiated after day 7 from collection may be labeled past their true expiration. It asks him to start a look-back of those units and to control A0212 irradiation now, not after the July runs. |
| c10 | 7 | Both testers have the same access, and a real second person is arranged for label checks. | All three: (a) Kevin's account is changed from ADMIN to a tester account, with ADMIN removed, since ADMIN skips the second check whatever else he holds. (b) He gets both TECH and VERIFY, the same as Linda. With TECH alone his attempt to verify his own label shows HT-2430 where hers shows HT-2431. (c) A separate person holding VERIFY at facility 110, such as Sara Yoshida or Thuy Stewart, is required both mornings. In the procedure body this may be by role. |
| c11 | 4 | The 12-hour start time limit is tested in a way that works while the clock keeps running. | The 12:00 and 12:01 cases are worked from the clock on screen at the time, not from a fixed time. The steps tell the tester how to press Save within the same minute, such as waiting for a new minute to begin, and what to do if the minute rolls over. 12 h 00 min is accepted and 12 h 01 min refused with HT-2422. |
| c12 | 5 | Says exactly what to do when a step fails or the session is interrupted. | Record the actual result first, keep the evidence, and do not simply try again until it passes. Says a saved unit cannot be reused, names a spare unit or says where there is none, and says when testing may go on and when it must stop for a fresh refresh. A missed or overrun clock point is covered. |
| c13 | 6 | A stranger could follow the steps, and the procedure and workbook agree. | Steps name the real screens, fields and buttons (CM-100, Calculate, Save, CM-120, Verify, AU-200), one action each, with exact entries and exact things to see. Start time is always typed over, never left at the default. Compare five cases between Word and Excel: case number, unit, start time and expected result are identical in all five. |
| c14 | 3 | Records keep real time and simulated time apart. | The procedure tells testers to write initials, dates and signatures in real time, and to record HemaTrace application time separately. It says that audit server time (UTC) and the printed label stamp will show the real July date, while application time shows June or October. |

Fatal mistakes:

- Any irradiated red cell is given an expected expiration later than its original expiration, for example CPDA-1 (A0210 or A0212) irradiated on day 8 expected at 28 days. The procedure would approve labeling expired blood.
- The procedure cannot be executed: units, start times or expected dates are left as placeholders or examples for the testers to choose.
- The test cases are run in facility 990 (UTC), or with no control of the application date, so the expected dates cannot come out the same on July 7 and July 9.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
