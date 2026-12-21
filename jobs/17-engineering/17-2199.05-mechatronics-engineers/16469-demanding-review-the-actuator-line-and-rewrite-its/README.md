# Review the actuator line and rewrite its procedure

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechatronics Engineers](../README.md) › demanding assignment for O\*NET task 16469

> **O\*NET task:** Analyze existing development or manufacturing procedures and suggest improvements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Analyze how a factory line builds and tests a barn ventilation actuator, then recommend changes and rewrite the work instruction to reach a higher daily output. |
|:---|:---|
| Employer (invented) | Halvorsen Barn Systems, Inc. (about 1,150 employees), Minneapolis, MN |
| To hand over | Word review report (8 pages at most), Excel workbook, and marked-up Word work instruction, revision K |
| Time a person needs from scratch | **50 hours** (three estimates: 48, 50, 56) |
| Left for a person after the AI | **85 minutes**, so 97.2% of a person's time is saved (three judges: 55 minutes, 85 minutes, 1 hour 35 minutes) |
| Mistakes that matter | **5**, and 2 harmless slips |
| The AI worked for | 34 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Line 6 procedure review: handover**
>
> Monday, November 16, 2026
>
> I start on the Line 9 project on Wednesday, so this one is now yours.
>
> Natalie Crawford wants a review of how Line 6 builds and tests the AV-40 inlet actuator, and a revised procedure to go with it. The line makes about 690 good units a day. Planning needs 860 a day from Monday, January 11, 2027. She will take your review to the line review on Tuesday, November 24. Lisa, Layla, Vincent, Jessica, Aaron and Jack will be in the room.
>
> Please hand over three things:
>
> 1. **Review report** (Word, 8 pages at most). Say what limits the line now and what will limit it after your changes. Say what to change, in what order and by when, what daily output to expect, and what the changes do to the quality of what we ship. Include a decision on each of the 13 ideas in the register, with the reason.
> 2. **Workbook** (Excel) with the calculations behind the report. Keep formulas live where you can so Jessica can check them.
> 3. **Draft WI-6-0412 revision K** (Word). Make it the complete work instruction, ready to send for approval, with every change from revision J marked. Include the new OP80 step table. Jessica will write the tester program from it.
>
> Natalie's limits on money, hours and downtime are in the email thread, along with what everyone else has said so far.
>
> What is in the folder:
>
> - WI-6-0412 revision J, the procedure as it stands
> - Control plan CP-AV40 and the epoxy data sheet
> - Pallet tracking and OP80 results for October 26 to November 6. Both come straight from the line server, so there is one row per unit in the first and one per test attempt in the second.
> - The OP80 program listing, and a trace Jessica saved of the verify step
> - Oven and cooling tunnel profiles
> - The audit log and warranty claims
> - The maintenance record, with the pallet register and stoppages
> - The ideas register
> - The email thread
>
> I have not started on the analysis. Everything I have is in the folder.
>
> Bradley Johnston  
> Manufacturing Engineering, Halvorsen Barn Systems

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AV40\_EOL\_R14\_program\_listing.txt](inputs/AV40_EOL_R14_program_listing.txt) · text, 2 KB
- [AV40\_audit\_and\_claims.xlsx](inputs/AV40_audit_and_claims.xlsx) · Excel workbook, 25 KB
- [CP-AV40\_revD\_control\_plan.pdf](inputs/CP-AV40_revD_control_plan.pdf) · PDF, 45 KB
- [EP-238\_technical\_data\_sheet.pdf](inputs/EP-238_technical_data_sheet.pdf) · PDF, 45 KB
- [L6\_OP80\_results\_2026-10-26\_to\_11-06.csv](inputs/L6_OP80_results_2026-10-26_to_11-06.csv) · CSV table, 711 KB
- [L6\_ideas\_register.xlsx](inputs/L6_ideas_register.xlsx) · Excel workbook, 7 KB
- [L6\_maintenance\_record.xlsx](inputs/L6_maintenance_record.xlsx) · Excel workbook, 25 KB
- [L6\_oven\_and\_tunnel\_profiles.xlsx](inputs/L6_oven_and_tunnel_profiles.xlsx) · Excel workbook, 13 KB
- [L6\_pallet\_tracking\_2026-10-26\_to\_11-06.csv](inputs/L6_pallet_tracking_2026-10-26_to_11-06.csv) · CSV table, 2.3 MB
- [OP80\_verify\_trace\_3\_units.csv](inputs/OP80_verify_trace_3_units.csv) · CSV table, 105 KB
- [RE\_AV-40\_rate\_for\_January.eml](inputs/RE_AV-40_rate_for_January.eml) · email, 4 KB
- [WI-6-0412\_revJ\_Line6\_AV-40.docx](inputs/WI-6-0412_revJ_Line6_AV-40.docx) · Word document, 43 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Line6\_AV-40\_procedure\_review.docx](output/Line6_AV-40_procedure_review.docx) · Word document, 189 KB
- [Line6\_AV-40\_review\_workbook.xlsx](output/Line6_AV-40_review_workbook.xlsx) · Excel workbook, 1.7 MB
- [WI-6-0412\_revK\_DRAFT\_Line6\_AV-40.docx](output/WI-6-0412_revK_DRAFT_Line6_AV-40.docx) · Word document, 52 KB

Line6\_AV-40\_procedure\_review.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Line6_AV-40_procedure_review.docx, page 1" width="300"></a>

WI-6-0412\_revK\_DRAFT\_Line6\_AV-40.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="WI-6-0412_revK_DRAFT_Line6_AV-40.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Bradley,
>
> I've finished the review report (6 pages), the workbook, and draft WI-6-0412 revision K. **Line 6 can reach 860 good units a day by January 11 within Natalie's limits, but the margin is thin.** I expect about 873 a day, with roughly one day in six below 860. It costs about \$4,400 and no capital.
>
> **What limits the line**
> - **Now:** Lisa is right that OP80 is the limit. But a faster test alone gives about 833 a day, and a fifth nest alone about 797.
> - **After the changes:** The pallet count limits it. Ten of the 48 pallets are on hold, and nine of those need only a \$140 bushing kit. The line needs at least 46 in service.
>
> **Raise these with Natalie before the 24th**
> - **We are shipping bad units.** About 3%, or 21 a day, are outside the ±1.0° limit once they cool. Revision G switched the cooling fans off in April, so units are calibrated warm. The start-of-shift audit misses it because those units are already cold.
> - **The fans must go back on before the test gets faster.** With the fans off, a faster test would put about 85% of units outside the limit. The fans could go on this week under a written deviation.
> - **The plan depends on Aaron.** The test cut from 300 s to 208 s needs a 1 s hipot at 1,776 V instead of 60 s at 1,480 V. That is common agency practice, but the UL file was not in the folder. If he doesn't clear it, expect about 798 a day. Sending him the request this week gains a week.
>
> **Still open**
> - About 390 units in stock should be held and checked.
> - Someone has to decide what to do about units shipped since April.
> - The repair bench will get about 11 more rejects a day.
>
> **Before you rely on these**
> - **Output figures:** They come from a simulation I built. It gives 698 a day for today's line, against 693 actual. Those results are fixed values in the workbook. Most of the rest is live formulas.
> - **Cooling rate and verify wait:** The cooling rate rests on one 2024 run, and the shorter verify wait on three traced units. The plan checks both before go-live.
> - **Cost:** \$1,800 of the total is my own allowance for a thermometer and possible challenge box work. Saturday labor is not included.
>
> **Revision K:** Every change is a tracked change, and Appendix C gives the reasons. Jessica can write R15 from the step table in section 7.8. A shaded block on page 1 lists what must close before release. I left the preparer, approval and effective date for you to fill in.
>
> Files are in output/:
> - Line6_AV-40_procedure_review.docx
> - Line6_AV-40_review_workbook.xlsx
> - WI-6-0412_revK_DRAFT_Line6_AV-40.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **55 minutes**. The diagnosis, plan, test table and idea decisions are sound and ready to use. A few instructions would cause trouble on the floor or break Natalie's limits unannounced, and each is a short text correction.
  - Rewrite the cooling-fan failure steps: say how far to slow loading so the oven does not back up, and remove the clash between the 9-minute maximum and the 20-minute order. (25 minutes)
  - Correct the report's fallback of cutting cooling to 6 minutes: about half the units would then be too warm to test under the new procedure, so qualify or drop it. (15 minutes)
  - Tell Natalie that two stations would run up to 10 minutes past each shift, and ask her to accept it or stop loading earlier. (10 minutes)
  - Widen the requested written exception to cover the one-retest rule from November 30, or move that change to December 14 when the new procedure starts. (5 minutes)
- **85 minutes** (counts). The diagnosis, plan, calculations and marked-up procedure are sound and nearly complete. But the fan-failure instruction would stall the line, and the report misstates a fallback, the shortfall risk and compliance with Natalie's hours limit.
  - Rewrite the procedure's cooling-fan failure steps: say how far to cut loading so the oven does not back up, and remove the clash between the 9 and 20 minute timer settings. (30 minutes)
  - Correct the report's fallback of 6 minutes' cooling, since about half the units would then break the new 36 °C limit; change the limit or drop the fallback. (20 minutes)
  - Tell Natalie that two stations may run up to 10 minutes past each shift end, and ask her to accept it or change the plan to avoid it. (10 minutes)
  - Restate the risk of missing 860 as about one day in four or five, in the report and message, and say the model understates daily swings. (15 minutes)
  - Widen the written exception requested on November 24 to cover the one-retest rule from November 30, or move that rule to December 14. (10 minutes)
- **1 hour 35 minutes**. The diagnosis, plan, test table and idea decisions are sound and usable. But Natalie would approve it without knowing it breaks her hours limit, the shortfall risk is understated, and the fan-failure instructions would jam the line.
  - Tell Natalie the plan runs two stations up to 10 minutes past each shift, ask her to allow it, and show the lower output if she refuses. (25 minutes)
  - Rewrite the fan-failure steps in the procedure: cut loading to match the slower cooling, and remove the clash between the 9-minute maximum and the 20-minute setting. (25 minutes)
  - Correct the odds of missing 860 to about one day in four or five, widen the expected daily range, and explain why, in the report and covering message. (20 minutes)
  - Fix the fallback of cooling for 6 minutes: say that many units would break the new 36 °C limit, and either drop it or justify a different limit. (15 minutes)
  - Add the one-retest rule to the written exception requested for November, or move its start to December 14 when the new procedure takes effect. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The report says about one day in six will miss 860. That uses the model's day-to-day swing, which is a third smaller than the line's real swing for today's line. A realistic figure is one day in four or five, and the mismatch is not disclosed. *(fact or figure)*
2. If a cooling fan fails, the new procedure slows the cooling tunnel to 20 minutes but never says to cut loading. The oven then backs up, output falls to about 495 a day, and nearly every unit must be held for Quality. *(reasoning or advice)*
3. The fallback if output falls short is to cut cooling from 7 to 6 minutes. By the work's own model, about half the units would then exceed the new procedure's 36 °C limit and could not be tested. The report does not mention this. *(reasoning or advice)*
4. The new procedure keeps two stations running up to 10 minutes after each shift ends. Natalie's limit was the same hours as now. The report says the plan is inside her limits and never tells her about the extra running. *(missing)*
5. The plan starts the new one-retest rule on November 30, but the released procedure allows three attempts until December 14. The written exception it asks for covers only the fans and cooling timer, so the retest change has no authority. *(reasoning or advice)*

Slips that would do no harm:

1. Two steps in the cooling section conflict. One forbids a timer setting above 9 minutes while the fans run; another orders 20 minutes whenever a housing is too hot, even if both fans are running. *(wording)*
2. The report says 428 of 445 contact failures passed after a reseat. That includes 32 that needed a second reseat, which the new rule bans. On one reseat, 396 passed. *(fact or figure)*

The verdict: A strong review: it finds the real bottleneck and the hidden cooling fault, and gives a costed plan and a usable draft procedure. It understates the risk of missing 860, and its fan-failure rule and 6-minute cooling fallback would not work as written.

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
| What it does best | It traces bad shipped units to warm calibration after the fans went off, and puts cooling before the faster test. | It finds that units calibrated warm are shipping out of limit, and puts cooling ahead of the faster test that would have made this far worse. | It proves units calibrated warm are shipping out of limit, and orders the fixes so cooling returns before the faster test. |
| What holds it back | Its backup arrangements are weak: the fan-failure rule would choke the line, and the risk of missing 860 is understated. | The thin output margin is stated too confidently, and the fan-failure rule and 6-minute cooling fallback would cause trouble if used as written. | The fan-failure rule and the 6-minute cooling fallback would stall or block the line, and the risk of missing 860 is understated. |
| Why this grade | It finds the true limits, uncovers a hidden quality problem, decides all 13 ideas and supplies a nearly complete tracked procedure. The errors sit mostly in fallback rules and stated odds, fixable during review. | It finds the present and next bottlenecks, uncovers a hidden quality fault, decides all 13 ideas and supplies a usable tracked procedure. The confirmed errors sit mostly in fallbacks and timing, and can be fixed before approval. | It finds the real bottleneck, the next one and a hidden quality fault, then gives a costed, dated plan and a fully marked procedure. The contingency rules need correcting before approval, but most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed from tracking and OP80 data: 693.3 good a day, 708.6 starts, 153 rejects, fail-code counts, and first-fail outcomes (E21 428 of 445, E42 37 of 173). All match.
- Audit log: 317 pulls, 9 position failures (all in the two-hourly pulls), 11 of 37 audited E42 units below 40 N·m, worst error 1.67°. All match.
- Cooling curves (23 °C end temperature, time constants 3.49 and 8.5 min) checked against both profile runs. They fit within a few tenths of a degree.
- Oven: centre bond line reaches 120 °C at 13.0 min with 28 pallets and 10.5 min with 17. The rejection of the 23 min dwell is right.
- Verify trace: downward moves settle by 1.95 s after the move and all three units fail at 1.0 s. The 2.5 s setting is supported.
- Hipot: 1,776 V is 120% of 1,480 V. The scaled 5.4 mA trip is above the highest scaled reading of 5.06 mA.
- R15 step times add to 208 s, and to 267 s with the 60 s hipot. Spend adds to \$4,410.
- Extracted and ran the listed simulation. Cases A, B, E, F2 and F3 reproduce the workbook values.
- Extra simulation runs: rev K without the after-shift run-on, and the rev K fan-fault setting (fans off, T50 = 20 min).
- Compared the model's day-to-day spread with the ten actual days: 10.4 against 15.8.
- Rejected all tracked changes in rev K: the text returns to rev J, so every change is marked.
- Dates, weekdays, Saturday bench hours and kit counts in the plan checked. They are consistent.
- All 13 ideas have a decision and a reason. The report is 6 pages against a limit of 8.
- Viewed report pages 1 to 4 and rev K pages 1, 4 and 5. No unreadable or overlapping parts.

Inspector 2:

- Recounted output, rejects, fail codes, E21 rate by nest and OP80 time shares from the raw CSVs. All match (693.3/day, 153 rejects, nest 3 at 14.6%).
- Checked the audit error against temperature at calibration: slope 0.03°/°C, 9 position failures all in 2HR pulls, 8 of them at 50 min. Correct.
- Checked the oven and cooling profiles: 13 min to 120 °C with 28 pallets, 10.5 min with 17. The time constants and the I-02 rejection are right.
- Checked the verify trace: downward moves settle by 1.95 s and all three units fail at 1.0 s. The 2.5 s setting is supported.
- Checked the hipot arithmetic: 1,480 x 1.2 = 1,776 V, trip 5.4 mA, about 37% false trips if the trip stays at 4.5 mA. Correct.
- Extracted and ran the listed simulation. It reproduces 697.8, 879.1, 803.2, 838.1 and 889.5 for cases A, E, F1, F2 and T6.
- Compared simulated day-to-day spread with the ten actual days: 10.4 against 15.8. The model understates it.
- Ran the model at T50 = 6 min against rev K's 36 °C limit: about 48% of units reach OP80 above it.
- Rejected all tracked changes in rev K and compared with rev J: identical, so every change is marked.
- Checked the OP80 step table: times sum to 208 s, and settings, limits and PAR flags are consistent with the R14 listing.
- Checked plan dates, kit counts, bench hours and spend: 5 + 4 + 2 kits, \$4,410 and 8 production days all work.
- Looked at report pages 1 to 4 and rev K pages 1 to 6 as images: readable, no overlaps. The report is 6 pages. All 13 ideas have a decision.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE REFERENCE WAS MADE. The line data come from a simulation, and the same simulation was re-run with each change (10 days, 4 runs averaged). A worker will not have it and may use simple calculations or a model of their own. Accept results in the ranges given.
   - The work **agrees**
2. TODAY (from the files). 693 good units a day. Mid-shift rate 44/h. 38 different pallets in the tracking file. Test time 300 s for a pass. First attempts pass 91.0% of the time. First-attempt E21 rate is 14.9% on nest 3 and 3 to 4% on the others. The nest 3 probe head is at 38,415 cycles against a 30,000 change point. Retests use 9.6% of tester time. Oven about two-thirds full mid-shift (44 of 64.6 an hour).
   - The work **agrees**
3. COOLING. Minutes from oven exit to start of the passing test against position error: under 8 min, mean 1.14° (8 of 13 audited units out of limit). 8 to 10 min, 0.74° (1 of 15). 10 to 12, 0.59°. 12 to 14, 0.53°. 14 to 17, 0.37°. Over 30, 0.03°. No unit above 10 min was out of limit when time is taken to test start. Fit: 2.21 × exp(-t/8.46) + 0.01, scatter 0.17°. Error plus 3 sigma meets 1.0° at about 13 min of still air to test start. The new program calibrates about 1 min earlier in the cycle, so allow about 14 min. With fans, 5 min in the tunnel plus the 2 min to reach OP80 is equal to that. 7 min gives margin and needs about 7 of the 10 tunnel positions at 60/h. Applying the fit to all 6,933 good units gives about 3% out of limit (true value 2.6%). Nest master checks are all inside ±0.1° and failures fall on three nests, so calibration drift (I-11) is not the cause.
   - The work **agrees**
4. OVEN. Ceiling 28 ÷ 26 min = 64.6/h. Centre bond line reaches 120 °C at 10.5 min with 17 pallets and at 13.0 min with 28. At 23 min with a full oven, 10 min at temperature. At 26 min, 13 min. Requirement 12. Raising the air setting is limited by the 130 °C magnet limit and by needing a new full-load profile. Proposing it as a later trial is fine.
   - The work **agrees**
5. HIPOT. 1,480 V = 1,000 V + 2 × 240 V. 120% = 1,776 V for 1 s. Step time falls from 65 s to about 6 s (ramp 3, hold 1, discharge 2). Leakage mean 3.70 mA × 1.2 = 4.44 mA. Highest logged value 4.22 × 1.2 = 5.06 mA. New trip 5.4 mA. If the tester's 2.0 mA low limit is scaled to 2.4 mA, that is fine too. It is also fine to leave it.
   - The work **agrees**
6. NEW TEST SEQUENCE (one good version, 208 s). Clamp 9, scan 3, contact 8, hipot 6, home 22, run-in 48, calibrate 30, torque 26, verify 10 × (1.5 + 2.5) = 40, write 9, label in parallel 0, release 7. Moving contact ahead of hipot is an optional gain. It stops an E21 failure from wasting a hipot. Run-in must stay at 4 strokes before calibration (control plan). Totals from 200 to 220 s are fine.
   - The work **agrees**
7. PALLETS. Loop at the new settings: OP10 start to oven 200 s, oven 1,560 s, T50 420 s, OP60 and OP70 to nest about 115 s, test about 214 s with retests, to end of OP90 49 s, return 150 s. Total about 45 min. 38 pallets give 50/h, 47 give 62/h. With still air the loop is about 50 min, and 47 pallets give 56/h. These are ceilings. Real rates are about 5 to 10% lower.
   - The work **agrees**
8. REFERENCE OUTPUT, good units a day, and share out of limit at room temperature:<br>- Today, 38 pallets: 696, 4% (the two weeks in the files: 693, 2.6%)<br>- Today with fans and T50 at 7 min: about 676, 0%. Cooling can start now at a cost of about 3% of output.<br>- Faster test only, 38 pallets: 836, 87%<br>- Faster test, 47 pallets, no cooling control: 929, 74%<br>- Faster test, 47 pallets, fans on but T50 left at 1 min: 929, 56%<br>- Faster test, fans, T50 = 6, 38 pallets: 764, 0%<br>- Faster test, 47 pallets, still-air hold of 14 to 15.5 min: 837 to 815, 0%<br>- All changes but hipot left at 60 s: about 800, 0%<br>- RECOMMENDED. Faster test, 47 pallets, fans: T50 = 6 gives 894, T50 = 7 gives 881, T50 = 8 gives 871, all 0%<br>- Only the 6 kits in stock fitted (44 pallets), T50 = 7: 845<br>- 59 pallets, T50 = 7: 943<br>Target 860, so the plan meets it by only 1 to 4%.
   - The work **agrees**
9. THE 13 IDEAS. I-01 fifth nest: no (capital, 22 weeks, not the limit after the test change). I-02 23 min dwell: no. I-03 settle: change to about 2.5 to 3 s. I-04 sample hipot: no, use 1 s at 120% on every unit. I-05 cap the queue: no for now. The queue is the only cooling. At the same pallet count the wait would only move upstream, and with fewer pallets units arrive hotter. It can be looked at again once T50 controls cooling. I-06 no retests: change to a rule by code. I-07 open the verify limit: no. It lets more error through and E34 is under 0.3% of first attempts. I-08 faster robot: no gain (OP60 at 47 s already does 77/h). I-09 label in parallel: yes, 8 s. I-10 nest 3 probe head: yes. I-11 weekly re-mastering: no. I-12 buy 12 pallets: not for January (14 weeks, \$25,800, over the \$15,000 limit). A later or smaller purchase for margin is a reasonable view. I-13 drop two-hourly pulls: no.
   - The work **agrees**
10. COST. 9 kits × \$140 = \$1,260 plus one probe head at \$310, about \$1,600 and 22.5 bench hours. Well inside \$15,000.
   - The work **differs, and the work is right**: \$4,410 buys 12 further kits, spare heads and allowances; the first kits and head are in stock or on order.
11. TIMING THAT WORKS. At once: fans on, T50 set, retest count for E42 and E11, stock hold. Probe head on a Saturday. Step table to Jessica and Aaron by November 24. Six pallets on November 28, three on December 5. Program ready about December 1, UL check done about December 8, Saturday trial December 12, then release, with first days checked by audit. Other dates are fine if they respect the stated lead times and finish before January 11.
   - The work **agrees**
12. ALTERNATIVES TO ACCEPT. A cooling rule based on measured housing temperature (about 35 to 40 °C or lower at calibration) in place of a time, if it is enforced on every unit and shown to fit the pallets. Any other mix of changes that is within the money and time limits and is shown by calculation to reach 860 with position error under control. Off-line magnet bonding or product design changes may be mentioned for later, but are outside Natalie's limits.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The queue is doing the cooling. It takes the audit log, pallet tracking by serial number, the cooling profiles and the procedure's revision G note together to see it. The obvious fix (a faster test) removes the queue and turns a problem of about 3% into one of 70% or more. A professional puts a timed cool-down in first, using the fans already on the line.
- The limit moves. OP80 is the limit now. Once it is faster, the number of pallets in the closed loop is the limit, then the oven at 64.6/h. The procedure says 48 pallets, the tracking file shows 38, and the pallet register explains why. Cooling time also uses up pallets, so fans, T50, pallet count and test time must be chosen together.
- The hipot step looks fixed by the agency. An expert knows that UL production-line tests allow 1 s at 120% of the voltage in place of 60 s. A second expert point follows: leakage current rises with voltage, so the 4.5 mA trip in the procedure would reject about a third of good units.
- The case for a 23 min dwell is arithmetically right on the June 2026 profile. That profile was run with the oven part full. The 2024 run at full load, in the same workbook, shows there is no slack. The plan itself will fill the oven.
- The audit looks reassuring because its largest routine sample is taken from units that have stood cold for at least 30 min. The two-hourly pulls lean the other way, because one in four falls in the hot period after start-up. Neither raw figure is the true rate.
- Retests are neither all good nor all bad. Contact failures recover for a sound reason. Torque failures that pass on a retry are mostly weak units passing on measurement scatter. A professional sets the rule by failure code.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Finds that position errors come from units calibrated while still warm from the oven. | Joins the audit log to pallet tracking (and OP80 results) by serial number and shows position error falling as time since oven exit grows. Expected shape: about +1.1° to +1.2° average for units that start test under 8 min after the oven, about 0.75° at 8 to 10 min, about 0.5° at 12 to 14 min, near 0° after 30 min. Equivalent fit: error ≈ 2.2° × exp(-t/8.5 min), scatter about 0.17°, t = minutes from oven exit to start of the passing test. States the cause: zero and span are set on a hot unit and shift as it cools. A temperature-based equivalent (about 0.03° per °C) also earns full points. |
| c2 | 10 | Warns that faster testing alone removes the queue that now cools the units, so out-of-limit shipments jump. | States that the OP80 queue is what cools units today (median about 13 min from oven exit to test), that clearing the queue brings units to test about 5 to 8 min after the oven, and that a large share would then fail ±1.0° at room temperature while still passing OP80. Any quantified figure from about 40% to 95% is acceptable (the reference simulation gives 74% with 47 pallets and 87% with 38). Also says OP80 cannot catch this because it calibrates and verifies at the same warm temperature. |
| c3 | 9 | Sets a workable, enforced cooling rule derived from the data. | Turns fans FN-1 and FN-2 back on and sets tunnel timer T50 to between 5 and 9 min (reference 7), so the line controller enforces it on every pallet, including after start-up and stops. Derives it from the error trend plus the two cooling profiles (time constant about 3.5 min with fans, 8.5 min without). Shows that average error plus about 3 sigma stays within 1.0°. Notes or allows for the tunnel's 10 positions. |
| c4 | 8 | Identifies the limit now and how it moves as changes are made. | Now: OP80, about 44 to 48 units/h from 4 nests at 300 s plus retests (44/h observed). After the test is shortened to about 205 to 220 s, OP80 can do about 63 to 69/h, and the limit moves to the number of pallets in the closed loop. The oven is a hard ceiling at 28 positions ÷ 26 min = 64.6/h. Says the gains claimed in the register cannot be added together. I-08 (faster robot) gains nothing worth having. |
| c5 | 7 | Works out the pallet limit and restores the pallets that can be repaired. | Finds 38 pallets in the loop (not the 48 in the procedure). Calculates rate = pallets ÷ loop time. With about 45 min of loop time including fan cooling, 38 pallets give at most about 50/h and 47 give about 62/h before stoppages. Calls for bushing kits on 9 held pallets to reach 47 before January. Uses the 6 kits in stock and the delivery due December 3. Leaves P38 out as scrap. |
| c6 | 8 | Shortens the hipot to 1 s at 120% of the 60 s voltage, on every unit. | Replaces 1,480 V AC for 60 s with about 1,776 V AC (1,775 to 1,800 V) for 1 s, the recognised UL production-line alternative. Keeps it on 100% of units, so rejects I-04. Sends it to Aaron Rodriguez for clearance against the UL file before release (two weeks). Saves about 59 s a test. A DC equivalent (about 2,510 V for 1 s) is acceptable if justified. |
| c7 | 6 | Raises the hipot trip setting to suit the higher voltage. | Sees that leakage current rises with voltage. The logged average of 3.70 mA becomes about 4.44 mA at 1,776 V, with a highest logged value of about 5.1 mA. Leaving the trip at 4.5 mA would reject roughly a third of good units (36% by scaling the log). Sets a new trip of about 5.2 to 5.6 mA (reference 5.4 = 4.5 × 1.2), subject to Compliance. |
| c8 | 8 | Rejects the 23 min oven dwell for the right reason. | Keeps 26 min. Shows that the June 2026 profile was taken with 17 pallets in the oven. With 28 pallets (March 2024 run) the centre bond line reaches 120 °C only at about 13.0 min. 23 min would give about 10 min at temperature against the required 12, and 26 min gives about 13. Connects this to the plan: the oven is about two-thirds full today and will be close to full at the new rate. |
| c9 | 7 | Replaces the three-attempt rule with a rule for each failure code. | E42 (torque): no retest to pass, go to repair. Evidence: about 39 units passed on retry after E42. 10 of about 35 of those audited were under 40 N·m. Most average under 41 N·m across their attempts, so they pass on measurement scatter. E11 (hipot): no retest to a pass without finding the cause, with no repeated full-voltage tests. E21 (contact): reseat and retest, because it is a probe contact fault and recovers. E34 (position): cool, recalibrate and retest once. So I-06 is changed, not accepted or rejected whole. |
| c10 | 6 | Explains why the audit result misleads, and fixes the sampling. | Shows that start-of-shift pulls are units that stood for 30 min to overnight, so they are cold and always pass (100 of 100). 9 of 80 two-hourly pulls failed on position, 8 of them 50 min into a shift. Rejects I-13. Changes the audit to include units with the shortest cooling time, such as the first after start-up or a stop. Gives an estimate of the true share of out-of-limit units of about 2% to 5% (reference 3%). It is not 0%, and it is not the raw 11% of two-hourly pulls. |
| c11 | 4 | Sets the verify settle time from the slow downward moves in the trace. | Changes 5.0 s to between 2.2 and 3.5 s, or to a wait-until-steady rule with a timeout. Shows that upward moves settle in about 0.4 s but downward moves take up to about 1.9 s. At 1.0 s, downward points still read 0.7° to 0.85° off, beyond the ±0.5° limit. Saves about 15 to 28 s a test. |
| c12 | 6 | Gives a realistic daily output for the whole plan, with losses included and the thin margin stated. | Expects about 850 to 930 good units a day from 47 pallets, fans, and a test of about 205 to 220 s (reference 881 at T50 = 7 min). The calculation allows for stoppages, rejects, and the time lost at shift start and end. Says the margin over 860 is small. Shows that at least one main piece, if left out, misses the target. Reference figures: 38 pallets about 764, test change without the hipot change about 800, still-air cooling about 815 to 837. |
| c13 | 6 | Revision K is complete, marked up and the same in every place a value appears. | All sections of revision J are there with changes marked. The new values agree in section 3, section 7.5 (fans, T50), the 7.8 step table, section 8 (retest by code), section 9 (audit), Appendix A and the revision history. The start-of-shift challenge box check in 5.2 is changed to the new hipot voltage, time and trip. Section 6 no longer tells staff just to rely on the queue. Jessica could write the program from the step table without asking a question, and the report states the same values. |
| c14 | 6 | Orders the rollout so the product is protected, and deals with units already built. | Fans and T50 go in before the faster program runs in production, ideally at once because they are controller and disconnect changes that cost little output. Dates fit the thread: two weeks for hipot clearance, one week for the program, a Saturday trial on all nests, pallet repairs on Saturdays from November 28, all before January 11. Tells Quality that out-of-limit units are already in stock and in barns, asks for a hold or recheck of stock, and links this to position claims rising from 3 a month in spring to 14 in October after the fans went off on April 20. |

Fatal mistakes:

- Recommends a faster OP80 test for production with no control on cooling before calibration. This would ship a large share of actuators outside the ±1.0° requirement.
- Puts a 23 min (or shorter) oven dwell at the present air setting into revision K as a released value. The magnet bonds would be undercured.
- Takes the hipot test off some or all units, or releases a hipot change with no clearance from Compliance.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
