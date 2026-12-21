# Set technical goals for a replacement fryer

[All jobs](../../../README.md) › [Management](../../README.md) › [Architectural and Engineering Managers](../README.md) › everyday assignment for O\*NET task 20178

> **O\*NET task:** Establish scientific or technical goals within broad outlines provided by top management.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a division president's broad direction for a new commercial gas fryer into measurable engineering goals, with owners, gate values and supporting calculations, on the company's form. |
|:---|:---|
| Employer (invented) | Pruitt-Langford Foodservice Equipment, Cooking Products Division, Indianola, MS |
| To hand over | Completed technical goals form (Excel workbook, four sheets) |
| Time a person needs from scratch | **15 hours** (three estimates: 15, 15, 16) |
| Left for a person after the AI | **20 minutes**, so 97.8% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 20 minutes, 20 minutes, 20 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** Engineering Manager, Fryers (incoming)  
> **From:** Raul Dominguez  
> **Date:** Thursday, October 15, 2026  
> **Re:** P-2714 technical goals, yours from tomorrow
>
> Tomorrow is my last day on fryers. The one thing I am leaving unfinished is the technical goals for the GF50 replacement. Doug Powell has given us his direction in six paragraphs. You need to turn it into numbers the team can design to and be measured on.
>
> Hand over one file: form EF-112 for P-2714, complete on all four sheets, as an Excel workbook. I have filled in the program block, the gate dates and the team. Nothing else on it is done. It goes to Laura Williamson by Friday, October 23. She reviews it and Doug signs it at Gate 1 on October 30.
>
> What is in the folder:
>
> - Doug's direction, October 5
> - EP-204 Rev F, the procedure. Follow it to the letter. Laura does.
> - EF-112, the form
> - LR-26-118, Hassan's benchmark of our GF50 and four competitors, with the FY26 line audit on sheet 3
> - Pamela's email with the account specs
> - The GF50 service claims export, service dates October 2024 through September 2026
> - Curtis's service data: installs by month, component codes, teardown findings, and first-year calls on the GX35
>
> Some particulars:
>
> - Count the service baseline yourself from the claims. Do not use the "about 20 per 100" people quote around here. Nobody can tell me where it came from.
> - Every number needs a basis Laura can trace to a page or a sheet. "Engineering judgment" on its own will come back to you.
> - One owner per goal, by name, from the team block.
> - Doug reads the form on paper, tabloid, landscape. Keep the wording short and make sure nothing is cut off when it prints.
> - No cost figures anywhere on it.
>
> The team has seen Doug's direction but no numbers. What you put down is what they will start from on November 2.
>
> Raul

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-10-05\_Powell\_direction\_P-2714.pdf](inputs/2026-10-05_Powell_direction_P-2714.pdf) · PDF, 3 KB
- [EF-112\_P-2714.xlsx](inputs/EF-112_P-2714.xlsx) · Excel workbook, 12 KB
- [EP-204\_RevF\_Setting\_Technical\_Goals.pdf](inputs/EP-204_RevF_Setting_Technical_Goals.pdf) · PDF, 6 KB
- [GF50\_service\_claims\_FY25-FY26.csv](inputs/GF50_service_claims_FY25-FY26.csv) · CSV table, 176 KB
- [GF50\_service\_data.xlsx](inputs/GF50_service_data.xlsx) · Excel workbook, 14 KB
- [LR-26-118\_fryer\_benchmark.xlsx](inputs/LR-26-118_fryer_benchmark.xlsx) · Excel workbook, 12 KB
- [Woods\_account\_specs\_2026-10-08.eml](inputs/Woods_account_specs_2026-10-08.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [EF-112\_P-2714.xlsx](output/EF-112_P-2714.xlsx) · Excel workbook, 23 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Raul, EF-112 for P-2714 is complete on all four sheets and ready to go to Laura. It prints on six tabloid landscape pages with nothing cut off. Signatures and dates are blank, and there are no cost figures.
>
> | Goal | GF50 | Must | Goal | Owner |
> |---|---|---|---|---|
> | Capacity, lb/h | 63 | 74 | 78 | Samuel Edwards |
> | Recovery, s | 26 | 15 | 12 | Samuel Edwards |
> | Efficiency, % | 41.5 | 55.0 | 58.0 | Samuel Edwards |
> | Idle rate, Btu/h | 12,600 | 7,700 | 5,900 | Samuel Edwards |
> | First-year calls per 100 units | 18.66 | 9.3 | 8.0 | Curtis Kelley |
> | Filter cycle, min | 9.4 | 5.0 | 5.0 | Gloria Brown |
> | Temperature band, +/- F | 9 | 4.5 | 3.0 | Tamika Reed |
>
> The service baseline is 562 calls on 3,012 units installed October 2024 to September 2025.
>
> **What Doug should see before he signs (sheet 4, part D)**
> - **Cooking against gas.** Red Levee's new stores allow 80,000 Btu/h per fryer. The fastest fryer Hassan tested makes 78 lb/h on 90,000. To match it, I raised the efficiency Must from 53.5 to 55.0 and the Goal from 57.0 to 58.0. No machine tested does both, and the margin is under 1%.
> - **Cooking against the space.** The best cooker and the most efficient machine are both too wide and too deep for the GF50's space. I held the space and the Goals.
> - **Service.** Copying the GX35 gives 9.72 calls per 100, which misses half. The 8.0 needs three fixes beyond it: igniter harness, probe guard and drain valve.
> - **Field trial.** It passes at 3 calls or fewer. Sixty units is a small sample: a fryer that truly meets the Goal would still fail about 4 times in 10. A pass will not prove half.
>
> **My assumptions, for Laura to check**
> - A burner can hold at most 96.3% of full fire through a heavy load, the highest share Hassan measured. The efficiency moves rest on this.
> - I took half the possible gain on each of the three fixes past the GX35, because none is proven in the field.
> - Most of the design changes on sheet 2 are my proposals. The owners have not seen them.
> - The Gate 2 values are mostly what competitors' machines do today. Capacity, recovery, filter cycle and service are shown short of their Musts at that gate.
> - I added a "Ship, January 2029" line to your gate dates so that Doug's item 6 is answered.
> - Preheat is not a goal, because neither Doug nor any account asks for it.
>
> **One question for Pamela before Gate 1**
> - Do the stores have an electrical outlet at each fryer? Spark ignition, and a blower if we use one, need power. Neither Doug's direction nor the account specs mention it. If some stores have none, it becomes a fixed condition.
>
> The file is `/work/output/EF-112_P-2714.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 1 | 1 |
| Without it | 15 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The form is complete, its service count matches the claims, and it prints cleanly. One ignition target rests on weak reasoning, but it is shown as an unproven fix and the promised minimum holds without it.
- **15 minutes** (counts). The form is complete, follows the procedure, and its service count matches the claims. One target rests on a figure that does not show what it claims, and the reviewer returns numbers without a sound basis.
  - Reword the ignition line on sheet 2, its footnote and choice D4: records support about 1.4 calls per 100, and the 1.0 target is an assumption still to be proven. (15 minutes)
- **20 minutes**. The service count, the checks between goals and the print layout hold up. One service target rests on a misread parts record, and the reviewer traces every number to its source, so that entry needs correcting before review.
  - Correct the reasoning behind the ignition target of 1.0: remove the unsupported 0.69 figure, and either label 1.0 an assumption or use about 1.4 and update the totals. (20 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The ignition goal of 1.0 calls per 100 assumes a wiring fix could reach 0.69. That figure comes from old pilot-light parts found with no defect, not wiring failures. The records support only about 1.4, so anything lower should be labelled an assumption. *(reasoning or advice)*

The verdict: A complete, traceable form: the service count, safety margins and gas-input checks all hold, and the hard trade-offs are put plainly to the President. Its one real flaw is an ignition service goal resting on a figure that does not measure the proposed fix.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It counts the service baseline correctly from raw claims and proves the goals can all be met on one machine, moving efficiency where they could not. | It counts the service baseline correctly and proves the cooking, efficiency and gas targets can all be met on one machine. | It counts the service baseline correctly and moves the efficiency numbers so that cooking speed and gas supply work together on one machine. |
| What holds it back | The ignition goal of 1.0 rests on a harness-fix figure drawn from pilot-light parts with no defect, so that reduction is an unsupported assumption. | The ignition service goal of 1.0 rests on a misread teardown figure and should have been labelled an assumption. | The ignition goal of 1.0 rests on a misused teardown figure, so part of the gain beyond the GX35's record is really an assumption. |
| Why this grade | The form is complete, follows the procedure closely, and its key counts and limits check out against the source files. One component goal has a weak basis, but correcting it still leaves the service target better than half. | All four sheets are complete, follow the procedure closely and trace to sources. My recount matched its 562 calls. The one poorly supported ignition figure affects a component target, and the overall service promise survives without it. | All four sheets are complete, traceable and follow the procedure. My recount of the claims matched its 562 calls. Conflicts are shown plainly to the President. One component goal is weakly supported, but the main service promise still holds. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The service count, margins and cross-checks are right, and all four sheets are complete. The ignition reasoning is loose and one reassurance is thin, but the form says those fixes are unproven, and no target would change.
- **Nothing** (the middle answer). The service count checks out exactly, targets follow the procedure, conflicts are shown and the form prints cleanly. The ignition estimate is loosely reasoned and the service margin thin, but neither changes a target or the decision.
- **Nothing**. The service count, safety margins and cross-checks hold up, and the form is complete and prints cleanly. The weak reasoning behind one service sub-goal is visible, changes no target, and is normal for an early goal.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**. Delete the 0.69 reasoning on sheet 2, label the wiring gain behind 1.0 as an assumption to be confirmed, and match the source note, sheet 4 and cover message.
- **20 minutes** (counts). Remove the 0.69 calculation from the ignition row, label the 1.0 goal an assumption to be proven by harness testing, and match the source note and cover message.
- **20 minutes**. Remove the 0.69 and its sum from the ignition line, label the 1.0 an untested assumption about the wiring fix, and match the sheet footnote and covering message.

### Confirmed mistakes

Mistakes that matter:

1. The ignition goal of 1.0 calls per 100 assumes a wiring fix could reach 0.69. That figure comes from old-fryer pilot parts found with no defect, not from wiring failures. No file gives a wiring share, so it should be labelled an assumption. *(reasoning or advice)*

Slips that would do no harm:

1. The President is told three fixes deliver 8.0 calls per 100 and any one alone still makes half. The three fixes reach only 8.3; rounding down other groups supplies the rest. With the wiring fix alone, the result sits right at the 9.3 ceiling. *(reasoning or advice)*

The verdict: A complete, traceable form: the service count, required minimums, targets and gas-supply check are all correct, and the conflicts are put plainly to the President. The weak spot is the ignition service goal, which rests on a figure the test data does not support.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It counts the service baseline correctly and catches that the cooking and efficiency targets cannot both fit the gas limit, then moves them with working shown. | It checks the goals against each other, finds the cooking and gas limits clash, and moves the efficiency numbers with the working shown. | It counts the service baseline correctly and catches that cooking and efficiency targets clash under the gas limit, then moves them with visible working. |
| What holds it back | The ignition service goal rests on a misapplied teardown figure presented as evidence, so the 8.0 service goal looks firmer than it is. | The ignition service goal rests on a figure from undamaged old pilot parts, presented as evidence when it is really an assumption. | The ignition service goal rests on a figure from defect-free old parts, presented as evidence of what a wiring fix could achieve. |
| Why this grade | All four sheets are complete, traceable and follow the procedure. The baseline recounts exactly and conflicts are shown to the President. One service sub-goal has a weak basis, but the promised minimum still stands. | All four sheets are complete, traceable and follow the procedure. It counts service calls carefully and shows the President the real conflicts. One weakly supported component figure and a slightly overstated reassurance are easily corrected in review. | The form is complete, follows the procedure closely, and its service count checks out against the raw claims. It shows the President the real conflicts. One component target has a weak basis, which is easily relabelled. |

<details>
<summary>1 report that did not hold when checked</summary>

- The burner group goal of 0.5 is based on fixes for loose orifices and dropped baffles plus the GX35 rate, with no allowance for a blower. The form's own efficiency Must of 55.0% is above anything an atmospheric burner reached, so the design is pushed to a powered burner. Code 70 includes the blower. The 0.5, and so the 8.0 total, is set for a burner the other goals effectively rule out. The group needed an allowance for a powered burner, or the 8.0 needed to be shown as excluding one.
  - Dropped: Sheet 2 says no blower allowance; sheet 4 D2 tells the President there is no service record and requires a life test. A disclosed choice.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recounted the service baseline from the claims export: 1,573 lines, 1,335 claims, 702 on installs Oct 2024 to Sep 2025, less 68 past 365 days, less 72 in codes 91/92/93, gives 562. Matches.
- Split the 562 calls by component group (148/117/62/58/51/22/31/27/46). All nine match sheet 2.
- Summed installs for the twelve months: 2,652 natural gas + 360 propane = 3,012, rate 18.66, half 9.33, Must 9.3. Matches.
- Checked all 48 line-audit values, means, n-1 standard deviations, stand-offs and rounding against LR-26-118 sheet 3 and EP-204 3.3 to 3.5. Correct.
- Reworked the capacity, efficiency and gas check. The first-pass sets fail on 80,000 Btu/h, the moved sets close at 99.7% and 99.6%, and the formula reproduces all five measured energy rates within 0.1%.
- Reworked the capacity and recovery check. The Musts leave 5.1 s and the Goals leave 0.7 s. Correct.
- Checked the field trial: 375 of 562 calls by day 183, 3.2 and 3.7 calls expected, pass at 3, Poisson chances 60%, 49% and 6%, and 03/30/2028 to 09/29/2028 is 183 days. Correct.
- Checked sheet 2: groups add to 8.0, the GX35 rates are right (total 9.72), and the claim that any two of the three extra fixes can fail and half is still made holds (worst case 9.0).
- Checked benchmarks, Limits, account specs, fixed conditions, gate dates and owners against the inputs. No wrong figures found.
- Checked for missing items: every direction item is answered, there are seven goals with one named owner each, signatures are blank, there are no cost figures, and form columns are unchanged.
- Rendered the workbook: six tabloid landscape pages, with nothing cut off or overlapping.

Inspector 2:

- Service count redone from the claims export: 1,335 claims, 702 on units installed Oct 2024-Sep 2025, less 68 late, less 72 for codes 91/92/93 = 562 calls. 562 / 3,012 = 18.66. Split by component group also matches.
- Stand-offs recalculated from the line audit (n-1): 73.86, 15.20, 53.30 and 7,740, rounding to 74, 15, 53.5 and 7,700. The 10% stand-offs give 5.0 and 4.5. All match.
- Heat balance (capacity x energy to food / efficiency) redone: 74 lb/h needs 55.0% and 78 lb/h needs 58.0% on 80,000 Btu/h at a 96.3% firing share. The formula reproduces all five tested machines. Correct.
- Capacity and recovery check redone: 5.1 s of room at the Musts and 0.7 s at the Goals. Correct.
- GX35 total checked: 185 / 1,904 = 9.72. Group goals add to 8.0.
- Field trial: 375 of 562 calls fall by day 183. Poisson chances of passing at 3 calls are 60%, 49% and 6%. Correct.
- Limits, benchmarks, baselines, dates, owners and row references checked against the email, LR-26-118 and the form. All match.
- Each direction item has a goal, fixed condition or date. Form columns are unchanged, signatures are blank, and there are no cost figures.
- Printed to PDF: six tabloid landscape pages, nothing cut off.
- Evidence behind each group goal on sheet 2 traced to the teardown and GX35 sheets. Problems found in groups 10 and 70, and in the fallback claim in D4.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Service baseline: 562 first-year calls on 3,012 units installed Oct 2024 to Sep 2025 = 18.66 (18.7) per 100. Unique claim numbers, line 1 component, service within 365 days, codes 91/92/93 excluded (EP-204 section 4).
   - The work **agrees**
2. Baseline calls by group: pilot/ignition 148, temperature control 117, high limit 62, gas valve 58, drain/filter 51, frypot 22, burner 31, cabinet 27, no fault found 46; total 562 (4.91, 3.88, 2.06, 1.93, 1.69, 0.73, 1.03, 0.90, 1.53 per 100).
   - The work **agrees**
3. Service Must: no more than 9.3 per 100 (half of 18.66, rounded down), tighter than Magnolia's limit of 10. Goal is 9.3 or lower and the nine group goals add up to it. GX35 already runs 185/1,904 = 9.72, so matching it in every group is not enough; further gains need evidence, e.g. the new drain valve, a relocated igniter harness and fewer no-relight tickets. About 8.5 is reasonable.
   - The work **agrees**
4. Musts from limits less 3 sample SDs of the 12-unit audit: capacity 70 + 3(1.29) = 73.9, so 74 lb/h; recovery 20 - 3(1.60) = 15.2, so 15 s; idle 9,000 - 3(420) = 7,740, so 7,700 Btu/h; efficiency 50 + 3(1.10) = 53.3, so 53.5% before the cross-check.
   - The work **agrees**
5. Musts with the 10% stand-off (not in the audit): filter cycle 6.0 - 0.6 = 5.4, so 5.0 min; temperature band 5.0 - 0.5 = +/-4.5 F.
   - The work **agrees**
6. Goals from benchmarks: capacity 78 lb/h (unit D); recovery 12 s (D, 12.6 s, rounded down; method floor 10 s); idle 5,900 Btu/h or lower (second best, E); efficiency at least 57% (second best, E); filter cycle 5.0 min (C, 5.2); temperature band +/-3.0 F (C).
   - The work **agrees**
7. Nameplate input is a fixed condition of no more than 80,000 Btu/h (Red Levee: 240,000 for three fryers). Other fixed conditions: width 15.5 in., working height 36 in., depth no more than 30.25 in., 3/4 NPT, oil no more than 50 lb, natural gas and propane, CSA Z83.11/CSA 1.8 and NSF/ANSI 4 certification, built-in filter.
   - The work **agrees**
8. Energy cross-check, capacity x about 571 Btu/lb / efficiency against 80,000 Btu/h: unit D reached 78 lb/h on a 90,000 nameplate at 51%, which would need about 87,300 Btu/h. At 80,000 the Goal of 78 lb/h needs at least 55.7% at full fire; 57% means 97.7% firing and 58% means 96%, so an efficiency Goal of about 58% or more is sound. The Must pair 74 lb/h and 53.5% needs about 79,000 Btu/h (98.7% firing), above the 97% D showed, so the efficiency Must should rise to about 54.5 to 55%, or the thin margin be stated. Cycle check: 78 lb/h is 138.5 s per 3-lb load, so 12 s recovery leaves about 126 s of cooking, as D measured.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
