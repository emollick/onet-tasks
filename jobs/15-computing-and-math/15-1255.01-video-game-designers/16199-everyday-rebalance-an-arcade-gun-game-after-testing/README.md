# Rebalance an arcade gun game after testing

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Video Game Designers](../README.md) › everyday assignment for O\*NET task 16199

> **O\*NET task:** Balance and adjust gameplay experiences to ensure the critical and commercial success of the product.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Adjust the difficulty, boss and weapon settings of an arcade shooting game after a four-week location test, and show that the new build meets the studio's play targets. |
|:---|:---|
| Employer (invented) | Fall Line Amusement Manufacturing, Inc., Macon, GA |
| To hand over | Excel tuning workbook with projection and change log tabs |
| Time a person needs from scratch | **16 hours** (three estimates: 14, 16, 16) |
| Left for a person after the AI | **30 minutes**, so 96.9% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 25 minutes, 30 minutes, 35 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **FALL LINE AMUSEMENT MANUFACTURING, INC.**  
> Macon, Georgia
>
> **MEMORANDUM**
>
> **To:** Joseph Payne, Senior Game Designer  
> **From:** Deborah Knight, Director of Game Development  
> **Cc:** Carolyn Ruiz, Engineering; Homer White, Sales  
> **Date:** Monday, 13 April 2026  
> **Subject:** Altamaha After Dark: tuning pass for build 0.9.3
>
> The four-week location test of build 0.9.2 has closed. First credits are ending too early, most of them in Stage 2, and too few players are paying to continue. Please carry out the tuning pass for build 0.9.3, which returns to the same three sites on 27 April.
>
> Kindly bring the game within every projected target in Design Standard FL-DS-014, observing the standard's rules for a tuning pass and the limits in Ms. Ruiz's email of 10 April.
>
> Please deliver one Excel workbook, `altamaha_tuning_v093.xlsx`, consisting of:
>
> 1. The existing tuning tabs, with the new values entered and the History tab brought up to date, ready for import.
> 2. A **Projection** tab showing, for one and two players, the measured 0.9.2 results, the estimate for 0.9.2 and the estimate for 0.9.3 against each target. Please build it with live formulas linked to the tuning tabs, so that we may try other values during the review. Supporting tabs may be added as you need them.
> 3. A **Change Log** tab with one row for each value changed: old value, new value, the evidence for the change, the effect you expect, and the reading in the next test that would lead us to reconsider it. Mr. White will read this tab, so please write it for someone who does not work in the tuning file.
>
> I should be obliged to have the workbook by noon on Friday, 17 April. We will review it on Monday, 20 April, and Ms. Ruiz will import it the following day.
>
> The tuning file, test data, location test report, design standard and Ms. Ruiz's email are attached.
>
> Deborah Knight

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FL-DS-014\_RevF\_Play\_Tuning\_Standard.docx](inputs/FL-DS-014_RevF_Play_Tuning_Standard.docx) · Word document, 40 KB
- [LT-26-07\_Location\_Test\_Report.docx](inputs/LT-26-07_Location_Test_Report.docx) · Word document, 39 KB
- [RE\_0.9.3\_tuning\_import\_limits.eml](inputs/RE_0.9.3_tuning_import_limits.eml) · email, 2 KB
- [altamaha\_tuning\_v092.xlsx](inputs/altamaha_tuning_v092.xlsx) · Excel workbook, 14 KB
- [loctest\_credits\_2026-03-09\_04-05.csv](inputs/loctest_credits_2026-03-09_04-05.csv) · CSV table, 272 KB
- [loctest\_summary\_v092.xlsx](inputs/loctest_summary_v092.xlsx) · Excel workbook, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [altamaha\_tuning\_v093.xlsx](output/altamaha_tuning_v093.xlsx) · Excel workbook, 332 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="396"></a>

Covering note. The graders had it too.

> Deborah,
>
> The tuning workbook for build 0.9.3 is ready for Monday's review. By the estimate, the build meets every projected target in FL-DS-014, using 14 of the 16 changes allowed. No wave goes over 12 enemies on screen, pairs included.
>
> | First credits | 0.9.2 measured | 0.9.2 estimate | 0.9.3 estimate | Target |
> |---|---|---|---|---|
> | Solo play time | 132 s | 137 s | 171 s | 160–190 s |
> | Solo players alive after Stage 2 | 14% | 17% | 45% | 40–55% |
> | Pairs' play time per seat, against solo | +16% | +14% | +7% | within 10% |
>
> The main causes were warnings that were too short on the Marsh Hag and the Stage 1 boss, and a Stage 2 boss fight that ran 43 seconds. I corrected those and did not thin any waves. Stage 3 was too easy, so it gets a tougher Raft King and two more gators.
>
> **Points for the review**
> - **Earlier values are not enough.** Simply undoing the February and March changes would leave several targets unmet, so some values go further than before. The Change Log gives the reason for each.
> - **The tightest result is Stage 2 to Stage 3.** Stage 3 is only 5% harder than Stage 2, and the standard allows no drop. In the last test, gator bites landed far less often than the standard's table assumes, so watch this first.
> - **Continues are not projected.** The standard reads them from the test. They were 29.7% against a target of 35%.
> - **Pairs will still play longer in seconds,** from about 153 to 183 per seat. This build will not shorten the Saturday line at Tall Pines.
> - **The Raft King needs a check before release.** His fight grows from 15 to about 27 seconds. Someone should confirm that the log-throw picture fault, fixed in 0.9.0, does not return in a longer fight.
>
> **Assumptions**
> - Measured figures leave out service credits and the 6-life games at Ocmulgee, as the test summary does.
> - I dated the History entries 17 April under J. Payne. Please change them if you record the review date instead.
>
> The tuning tabs hold plain numbers, with headings and row order unchanged, for Ms. Ruiz's import. If you try other values, Projection recalculates and the Rule_Checks tab flags any broken limit. The Change Log wording does not update itself.
>
> The workbook is `output/altamaha_tuning_v093.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 30 minutes | 1 | 2 |
| Without it | nothing | 0 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The new settings meet every projected target and engineering limit, are ready to import, and the live projection works. The three confirmed slips are small wording errors that change no setting, target result or decision.
- **Nothing** (counts). The new game settings meet every projected target and stay within engineering's limits; I recalculated the main figures and they match. The three known slips are wording in notes and would not change any setting or decision.
- **Nothing**. The new settings meet all 32 projected targets, stay inside every engineering limit and are ready to import. The three known slips are small wording errors in notes; none changes a setting, a result or a decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. A note on the Projection tab says measured life-lost figures run low from Stage 3. They already run about a third low in Stage 2 (3.66 against 5.47 estimated), so the measured Stage 1 to 2 step wrongly looks within target. *(reasoning or advice)*
2. The Change Log says every enemy except the Marsh Hag gives 0.80 to 1.10 seconds of warning. Old Snapper, a boss, gave 0.70, as the row above shows. It should say every other regular enemy. *(fact or figure)*
3. The Change Log says players told the company they relax in Stage 3. The test report gives this as the coordinator's own observation, not something players said. *(fact or figure)*

The verdict: The workbook is ready to import: its 14 changes obey every limit, its live projection recalculates correctly, and all projected targets are met. Its only faults are three small wording slips in the notes and evidence, none of which affects a tuning value.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Brings the game within every projected target using 14 of 16 allowed changes, with live formulas and rule checks that prove it. | Meets all 32 projected checks with 14 permitted changes, each traced to its cause and explained plainly for the sales reader. | Meets all 32 projected targets with 14 changes inside every limit, in a live model that shows the 0.9.2 baseline beside the test results. |
| What holds it back | Stage 3 sits only about 5% above Stage 2, and a few explanatory notes slightly misstate the test evidence. | A few Change Log and Projection notes are loosely worded, and Stage 3 sits only just above its difficulty floor. | A few Change Log and note statements slightly overstate the evidence, and the step from Stage 2 to Stage 3 barely clears its floor. |
| Why this grade | Every projected target is met within the rules, the file is ready to import, and the change log is readable by a salesperson. The remaining slips are small wording errors that change no decision. | The workbook can be imported as it stands, recalculates live, and meets every projected target within the rules. It adds margin and rule checks most designers would skip. The only errors are small wording slips that change no decision. | The file is ready to import, every target is met within the rules, and each change is explained plainly with evidence and a clear warning sign. The slips are small wording errors that change no decision. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The new settings meet every projected target, obey all tuning limits and are ready to import. The calculations update correctly. A few loose warning levels and one imprecise note would not change the review or the import.
- **Nothing** (the middle answer). I recalculated the main projections separately and they matched. Every projected target is met, locked values are untouched, and the file suits the import. A few loose warning readings would not change the review or the import.
- **Nothing**. The new values meet every projected target, stay within all limits and are ready to import, with live estimates and plain explanations. A few warning readings are loose, but other readings and the targets would still expose a failed change.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **25 minutes**. Compare each Change Log warning reading with the last test's result, then reset those for Mother Mudcat, the final boss and the Stage 3 wave 3 gators so no improvement triggers them.
- **30 minutes** (counts). Reset the Change Log warning levels for Mudcat, the final boss and the Stage 3 wave 3 gators so last test's results would trigger them, then check the other rows.
- **35 minutes**. Compare all 14 warning readings with the last test's results, then reset those an unchanged result would pass, including Mudcat, the final boss and Stage 3 wave 3.

### Confirmed mistakes

Mistakes that matter:

1. Several Change Log warning signs would not notice a change that failed. Mother Mudcat's attacks already landed 13.4% of the time, yet the team is told to reconsider only above 14%. The final boss and the Stage 3 wave 3 gators have the same flaw. *(reasoning or advice)*

Slips that would do no harm:

1. The Read\_Me says all the added tabs recalculate when a tuning value is changed. The Change Log is typed text and stays as it was, though the covering message says so and a check tab flags the mismatch. *(wording)*
2. On the Projection tab, the Stage 5 note names the Timber Captain as the largest regular enemy in 0.9.2. That fits the estimate only; the measured one-player 12.9% on the same row belongs to the Drowned Raft Hand. *(fact or figure)*

The verdict: A strong, import-ready workbook: its 14 changes meet every projected target and engineering limit, and the live projection works. The main weakness is that a few next-test warning signs in the Change Log are too loose to show that a change did nothing.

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
| What it does best | It meets every projected target with 14 of 16 allowed changes, in a live model that recalculates and flags broken limits. | It meets every projected target with 14 of 16 allowed changes, inside every engineering limit, and proves it in a live, checkable model. | It meets every projected target with 14 permitted changes, in a live workbook that rechecks every rule when values are altered. |
| What holds it back | Several "reconsider" readings, such as Mother Mudcat's 14% hit rate, are set so loosely that a failed change could pass unnoticed. | Several "reconsider if" readings in the Change Log sit at or beyond last test's results, so a failed change could go unnoticed. | Several "reconsider" readings, such as Mother Mudcat's 14% hit rate, are set where a failed change would go unnoticed. |
| Why this grade | The new settings hit all targets, respect every engineering limit and are ready to import. Reasons are clear to a salesperson. A few warning thresholds need tightening, but that is a quick fix at the review. | The new settings are sound, ready to import and traceable to test evidence, with risks stated openly. A few warning readings need resetting before the next test, but that is a quick fix at the review. | The new settings meet every target and limit, the file is ready to import, and the reasons are in plain language. A few next-test warning levels need resetting, which is a quick fix at Monday's review. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the FL-DS-014 section 3 method in separate code: the 0.9.2 and 0.9.3 estimates match the Projection tab for play time (137.1 and 171.2 s solo, 156.0 and 182.6 s per seat), alive shares, stage steps, shares of life lost, fight lengths and T6. Every projected target is met.
- Recomputed the measured figures from the credits log (CARD, 5 life): 132.5 s and 153.2 s, alive shares, 29.7% continued, 19% continued after hag waves. All match.
- Compared the tuning tabs cell by cell with 0.9.2: 14 tunable values changed, all open for tuning, within min and max and on the allowed steps. Locked values, headings and row order are untouched, values are plain numbers, and the build is set to 0.9.3.
- Checked two-player wave counts at 1.8, rounded up: the most on screen is 12.
- Checked History: 14 new rows, each matching the old and new values.
- Changed inputs in three trial versions (HP, counts, multipliers, rail seconds, out-of-range and off-step values) and recalculated: Projection matched my own model each time, and Rule\_Checks flagged the breaches.
- Re-ran the Change Log what-if claims (hag at 0.75 s, Mudcat at 84 HP or 0.80 s, Raft King at 56 HP, one gator only, final boss at 132 HP or 0.90 s, Flare at 3 damage): all hold.
- Checked the Change Log quotations and counts against the location test report: they match.
- Compared Credits\_Log and Test\_Data with the source files: no differences.
- Rendered Projection and Change Log: readable, with no clipped text.

Inspector 2:

- Rebuilt the FL-DS-014 section 3 estimate in separate code for 0.9.2 and 0.9.3, one and two players. All targets, steps, shares, fight lengths and play times match Projection (137.1 and 171.2 s solo, 156.0 and 182.6 s paired, T6 +6.7%).
- Confirmed all projected targets (T1 to T7) are met by the 0.9.3 values.
- Compared the tuning tabs cell by cell with the 0.9.2 file: exactly 14 tunable values changed. All are within min and max, on the allowed step and plain numbers. Locked cells, headings and row order are unchanged, and the build cell reads 0.9.3.
- Checked two-player enemies on screen at x1.8 with rounding up: the highest wave is 12, so the limit holds.
- Checked that all 14 changes appear in History and the Change Log with correct old and new values.
- Recomputed the measured figures from the credits CSV (paid credits, 5 life): play time, survival by stage, wave-by-wave endings, 29.7% continued and 19% continued at hag waves all match.
- Compared Credits\_Log with the CSV: all 3,989 credits match.
- Changed tuning cells and recalculated in LibreOffice: Projection stayed live and agreed with my model, and Rule\_Checks flagged the broken limits.
- Re-ran the Change Log what-if claims (hag at 0.75 s, boss HP at 84, 56 and 132, one gator only, no wind-up change on the Stage 2 or Stage 5 boss, Flare damage 3): all correct.
- Checked quotations and counts against the location test report: correct.
- Compared each 'Reconsider' trigger with the 0.9.2 readings: rows 4, 5 and 11 would not fire if nothing improved.
- Rendered Projection and Change Log: readable, with no clipped text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Measured 0.9.2 baseline from the credits CSV (CARD, life\_set 5, credit\_no 1): one-player first credit averages 132.5 s (n = 1,024) and two-player 153.2 s per seat (n = 1,680), 15.6% longer. One-player share alive after Stages 1 to 5: 79.6, 13.9, 8.6, 2.4, 0.8%. Two-player: 89.2, 26.1, 16.2, 5.1, 1.4%. 29.7% of credits ending in death are continued.
   - The work **agrees**
2. Estimated 0.9.2 baseline by the FL-DS-014 method: one player about 137 s, two-player about 156 s (13.8% longer). One-player life lost by stage about 2.98, 5.47, 1.88, 3.76, 5.99; share alive about 80, 17, 9, 2.6, 0.4%. This is within about 4% of the measured time, so the method holds.
   - The work **agrees**
3. Diagnosis: Marsh Hag wind-up of 0.55 s (cut from 0.75 in 0.9.1) causes about 40% of Stage 2 life lost, over the 35% limit. Old Snapper at 0.70 s wind-up causes about 46 to 47% of Stage 1, over the 45% limit. Boss fights measured about 43 s in Stage 2 and 55 s in Stage 5 are too long, and about 15 s in Stage 3 is too short. Stage 3 is easier than Stage 2. The earlier 0.9.1 and 0.9.2 changes in the History tab, made on in-house testers, are the source of most of this.
   - The work **agrees**
4. Pick-up strength against the Deck Gun (damage x rate x hit rate x targets per hit): Flare Launcher about 2.6 times (too strong, chosen 71%), Punt Gun about 1.65 (in range, chosen 53%, leave alone), Gig Thrower about 1.2 (too weak, chosen 26%). One fix: Flare damage 3 and 1.2 shots/s gives about 1.6 with a hold of 11.7 s; Gig damage 4 gives about 1.6 with a hold of 12 s.
   - The work **agrees**
5. All projected targets can be met together. One verified set with 14 changes: HAG windup 0.95; CRL windup 0.90; B1 windup 0.95; B2 hp 62, windup 0.90; B3 hp 76, windup 0.70; B5 hp 112, windup 1.05; spawn\_mult\_2p 2.0; boss\_hp\_mult\_2p 1.9; Flare damage 3, rate 1.2; Gig damage 4. Other sets are equally valid.
   - The work **differs, and the work is right**: A different 14-change set; my independent rebuild of the method confirms every projected target and limit is met.
6. Projection for that set: one player 170 s, two-player 180 s (6% longer); share alive 88.6, 44.8, 16.8, 5.6, 1.4%; life lost by stage 2.36, 2.96, 3.12, 3.30, 4.33 (no step over 40%); boss fights 21, 23, 28, 28, 41 s.
   - The work **differs, and the work is right**: Its own set gives 171 s solo, 183 s pairs (+6.7%), all within target; I reproduced these figures.
7. Limits any solution must respect: no more than 16 changed values; steps and min/max from the standard and tuning file; enemy and boss damage, rail\_secs, slot enemies, start\_life and prices unchanged. With six enemies in a one-player wave, spawn\_mult\_2p cannot exceed 2.0 under the 12-on-screen limit unless counts are cut.
   - The work **agrees**
8. Import rules: same tab names, headings and row order, plain numbers in value cells, Global build set to 0.9.3, and every change entered in History.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
