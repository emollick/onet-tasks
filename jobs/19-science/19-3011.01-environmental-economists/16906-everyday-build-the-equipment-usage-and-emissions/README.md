# Build the equipment usage and emissions tracker

[All jobs](../../../README.md) › [Science](../../README.md) › [Environmental Economists](../README.md) › everyday assignment for O\*NET task 16906

> **O\*NET task:** Develop systems for collecting, analyzing, and interpreting environmental and economic data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a formula-driven Excel tracker that turns three kinds of equipment usage reports into emission reductions and cost per ton, plus a one-page grantee reporting form. |
|:---|:---|
| Employer (invented) | Inland Valleys Clean Air Trust, Riverside, CA |
| To hand over | Excel tracking workbook and one-page Word reporting form |
| Time a person needs from scratch | **28 hours** (three estimates: 28, 28, 32) |
| Left for a person after the AI | **8 minutes**, so 99.5% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 5 minutes, 8 minutes, 10 minutes) |
| Mistakes that matter | **1**, and 3 harmless slips |
| The AI worked for | 34 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Samir Ray, Environmental Economist  
> **From:** Donna Collins, Director of Incentive Programs  
> **Date:** May 12, 2026  
> **Re:** A real tracker for the equipment usage data
>
> Hi Samir,
>
> You know how our usage reports come in three different ways and Wanda has been stitching them together by hand every quarter? She's moving to the planting program in June (hooray for her, yikes for us), so it's time to build this properly.
>
> What I'd love is one Excel workbook that holds everything from Q1 2025 through Q1 2026 and has room to keep going through the end of 2027. Nathan will load it each quarter, so he needs to be able to paste in the new files and have the rest work itself out. No macros please, IT blocks them. And a short how-to tab for him.
>
> I want to pick a quarter at the top and have two things fill in: Margaret's committee table, same layout as Wanda's Q4 one, and a project list with use, utilization, tons, cost-effectiveness and flags. Shirley's method note has all the rules. Wanda's Q4 numbers are good, so yours should match when you pick that quarter. Please leave it set to Q1 2026, since that's what Margaret takes to committee on the 28th.
>
> Oh, and where a number has been corrected, I'd like to see what changed and why, not just the fixed number. Nathan's email has most of those.
>
> Second thing! The grantees who email or phone us send all sorts. Could you make a one-page reporting form (Word) that Nathan can send them, so what comes back goes straight into the tracker? Keep it simple, half of them fill it out in the cab of a tractor.
>
> So: the tracker (.xlsx) and the form (.docx), by Friday the 22nd. Everything's in the folder: the register, the three usage files, emission factors, the method note, Wanda's table and Nathan's email.
>
> Thank you!!  
> Donna

Files that came with it ([all of them as text](inputs-as-text.md)):

- [MN-07\_method\_note\_rev3.docx](inputs/MN-07_method_note_rev3.docx) · Word document, 39 KB
- [committee\_table\_Q4-2025.pdf](inputs/committee_table_Q4-2025.pdf) · PDF, 3 KB
- [emailed\_returns\_2025-2026.xlsx](inputs/emailed_returns_2025-2026.xlsx) · Excel workbook, 13 KB
- [emission\_factors\_2025.xlsx](inputs/emission_factors_2025.xlsx) · Excel workbook, 8 KB
- [notes\_from\_Nathan.eml](inputs/notes_from_Nathan.eml) · email, 2 KB
- [portal\_export\_odometer.csv](inputs/portal_export_odometer.csv) · CSV table, 4 KB
- [project\_register.xlsx](inputs/project_register.xlsx) · Excel workbook, 13 KB
- [telematics\_monthly.csv](inputs/telematics_monthly.csv) · CSV table, 16 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Equipment\_Usage\_Tracker.xlsx](output/Equipment_Usage_Tracker.xlsx) · Excel workbook, 1.8 MB
- [Hour\_Meter\_Report\_Form.docx](output/Hour_Meter_Report_Form.docx) · Word document, 38 KB

Hour\_Meter\_Report\_Form.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Hour_Meter_Report_Form.docx, page 1" width="420"></a>

Covering note. The graders had it too.

> Hi Donna,
>
> I've built the tracker and the one-page reporting form. The tracker is set to Q1 2026, and when you pick Q4 2025 every number matches Wanda's table. That comparison stays on the Checks tab.
>
> **Q1 2026, for Margaret**
>
> | | Q4 2025 | Q1 2026 |
> |---|---|---|
> | Reports in / due | 42 / 43 | 40 / 44 |
> | Weighted tons in the quarter | 6.10 | 5.00 |
> | Weighted tons since 1/1/2025 | 27.39 | 32.38 |
> | Contracted \$ per weighted ton | 20,500 | 21,200 |
> | Realized \$ per weighted ton | 21,800 | 22,200 |
> | Low use projects | 4 | 4 |
>
> - **Missing reports:** Four are still out: both Ortega trucks, Hidden Valley's forklift, and Hemet Valley's tractor. At their recent pace they would add about 0.4 tons. Hemet's tractor is now DELINQUENT, which means payments are held.
> - **Low use:** The four projects are IV23-002, IV23-009B, IV23-011B and IV23-012B. IV23-009B, a Perris Valley truck, is also over its limit, at about \$222,200 per ton against \$200,000.
>
> **Corrections**
> - Nathan's fixes are on the Corrections tab, with what was sent, what we use now, and why.
> - The two portal resubmissions and the one skipped reading are on Auto changes.
> - The project list points to both tabs.
>
> **For Nathan**
> - He pastes each file into its own tab, and the Checks tab tells him if something didn't load properly.
> - The form's columns match the tracker's, so he can copy the filled-in rows straight across. He fills in the gray boxes before sending it.
> - I tested made-up data through Q4 2027 and it calculated correctly. I did that in LibreOffice, not Excel, so please have Nathan do one practice paste from each file and from the form.
>
> **Questions for you**
> 1. Is the contracted use for IV24-010A right? The register says 1,400 hours, but its twin (IV24-010B) says 2,400 and both run about 2,300. It's flagged HIGH USE at 167%. I left it at 1,400, as Wanda did. At 2,400 the flag goes away, and the Q1 contracted figure drops from \$33,800 to \$32,000 for yard tractors and from \$21,200 to \$21,000 for the program.
> 2. What is the agenda item number for the 28th? I left it and "prepared by" blank on the Quarters tab.
> 3. Did Hidden Valley or Hemet read their meters by April 15? The method note only counts readings within 15 days of quarter end, so one taken now won't count for Q1.
>
> One caution: a late report can change a past quarter, so keep a copy of whatever goes to committee.
>
> Samir
>
> Files are in /work/output:
> - Equipment_Usage_Tracker.xlsx
> - Hour_Meter_Report_Form.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 8 minutes | 1 | 3 |
| Without it | 10 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The committee table is right, matches Wanda's Q4 figures and updates when the quarter changes. The two faults change no numbers, and the how-to already says elsewhere how to retire a machine that is gone.
- **Nothing** (the middle answer). The tracker matches Wanda's fourth-quarter table in every cell, is set to Q1 2026 and explains the corrections. The how-to already says how to retire lost machines, and one stray note changes no figures. The form is usable.
- **Nothing**. The committee table is ready for Q1 2026 and matches Wanda's Q4 figures. Corrections are explained and the form fits the tracker. The instructions elsewhere cover machines that are gone, and one stray note changes no number.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **8 minutes**. Reword the how-to's form instructions: meter replacements and swaps go on Corrections; sold, wrecked or stolen machines get an end date and status T on the Register.
- **10 minutes** (counts). Reword the how-to so sold, wrecked or stolen machines go on the Register with an end date and status T, and say where to enter the final meter reading.
- **10 minutes**. Reword the how-to's returned-form step: replaced meters and swapped machines go on Corrections; sold, wrecked or stolen machines get an end date and status T on the Register.

**Confirmed mistakes**

Mistakes that matter:

1. The how-to says to log anything in the form's bottom table on Corrections, but that tab has no entry for "Sold, wrecked or stolen." Those machines need an end date and ended status on the Register, or they stay counted as active. *(reasoning or advice)*

Slips that would do no harm:

1. For yard tractor IV22-014B, the project list says the Q2 2025 figure was changed. It was used exactly as sent; only Q3 2025, when the unit was swapped, was corrected. The hours, tons and costs are right. *(fact or figure)*

The verdict: The tracker is accurate: it matches the Q4 2025 committee table exactly, and its Q1 2026 totals, flags and corrections are right. The form is clear and fits one page. The main flaw is a how-to step that misdirects Nathan when a machine is sold or wrecked.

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
| What it does best | Picking Q4 2025 reproduces every figure in Wanda's committee table, using live formulas, with original readings kept beside each logged correction. | Picking a quarter refills everything, Q4 2025 matches Wanda's table in every cell, and original figures sit beside each correction with the reason. | Picking Q4 2025 reproduces every figure in Wanda's table, and corrections are logged with before, after, reason and source. |
| What holds it back | The how-to sends every change on the form to Corrections, which has no entry for sold or wrecked machines; those belong on the Register. | The how-to sends every bottom-table entry on the form to Corrections, which has no option for sold, wrecked or stolen machines. | The how-to sends sold or wrecked machines from the form to Corrections, which has no such entry; they belong on the Register. |
| Why this grade | The tracker works without macros, matches the trusted quarter exactly, shows what was corrected and why, and checks itself for loading errors. The form is simple. The one misleading instruction is largely covered by another how-to step. | The tracker works without macros, reproduces the trusted Q4 table exactly, is set to Q1 2026 and catches loading errors. The one misleading instruction is partly covered by the how-to's own Register step. | The workbook recalculates properly, matches the trusted quarter exactly, catches loading problems and explains changes. The form is simple and pastes straight in. The one misleading instruction is softened by a correct Register step elsewhere in the how-to. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The Q1 committee table is ready, and picking Q4 reproduces Wanda's table exactly. The corrections are explained and the form works. The remaining faults are small wording slips or rare cases that change no reported number.
- **Nothing** (the middle answer). The committee figures match the trusted previous quarter, the rules are followed, and loading works by simple pasting. Remaining slips are in explanatory notes or rare cases, and the how-to's Register step already covers machines that are gone.
- **Nothing**. The committee figures are right and match Wanda's earlier table, the tracker runs through 2027, and the form fits it. The faults are small wording and record-keeping slips that change no result, and the instructions cover ended machines elsewhere.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **5 minutes**. Reword the how-to note so meter replacements and machine swaps go on Corrections, while sold, wrecked or stolen machines get an end date and status T on the Register.
- **8 minutes** (counts). Reword the how-to step so sold, wrecked or stolen machines get an end date and status T on the Register, while meter replacements and machine swaps still go on Corrections.
- **10 minutes**. Reword the how-to tab's form instructions: sold, wrecked or stolen machines get an end date and "ended" status on the Register; only meter replacements and swaps go on Corrections.

### Confirmed mistakes

Mistakes that matter:

1. The how-to tab says to log anything in the form's bottom table on Corrections. That tab has no option for "Sold, wrecked or stolen". Those machines need an end date on the Register, or they stay counted as active. *(reasoning or advice)*

Slips that would do no harm:

1. Project IV23-006's Q4 2025 use was halved from 399 to 199.5 hours to cover a skipped quarter. The project list points to two change tabs for this, but neither has a Q4 entry or shows the 399. *(missing)*
2. The project list says IV22-014B's annual use includes changed figures from Q2 2025 and Q3 2025. Only Q3 was affected by the July 2025 machine swap; Q2 was never changed. The hours themselves are right. *(fact or figure)*
3. If a machine is swapped a second time, the earlier swap's line on Corrections rewrites itself: it shows the newest serial number and zero hours originally received. The record should stay fixed. Use and tons remain correct. *(does not work)*

The verdict: The tracker's figures are right: it matches Wanda's Q4 table exactly, and its Q1 2026 results are ready for committee. The form is clear and fits one page. The instructions mishandle sold or wrecked machines, and a few change notes are incomplete or wrong.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | better | better | better |
| What it does best | The macro-free tracker reproduces every figure in Wanda's Q4 table, applies the method note's rules, and checks its own loads for Nathan. | Every figure matches Wanda's Q4 table when that quarter is picked, and built-in checks tell Nathan when a pasted file has a problem. | The macro-free tracker matches every figure in Wanda's Q4 table, recalculates by quarter, and checks pasted data for problems. |
| What holds it back | Instructions send sold or wrecked machines from the form to a Corrections tab that cannot record them, though another step covers the Register. | The how-to sends sold or wrecked machines to Corrections, which has no such option, and the change trail for one halved quarter is incomplete. | The how-to sends sold or wrecked machines to Corrections, which has no such option, though the Register step covers ended equipment correctly. |
| Why this grade | Everything asked for is there and works: Q4 matches exactly, Q1 is ready for committee, and corrections show what changed and why. The faults are small wording and record-keeping gaps that leave the current figures right. | The tracker works from simple pasting, reproduces the trusted Q4 table exactly, and handles every known data problem. The form is simple and fits the tracker. The instruction slip is largely covered by another how-to step. | The committee table is ready to use, past figures match exactly, and corrections are traceable. Nathan gets paste-in tabs with error checks and a simple form. The faults are small instruction and labeling gaps that leave current results right. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the MN-07 calculation from the raw inputs in separate Python code: all five quarters (Q1 2025 to Q1 2026), every category and program total, match the tracker
- Q4 2025 compared with Wanda's printed table: every cell matches
- Q1 2026 flags (LOW USE x4, OVER LIMIT on IV23-009B, HIGH USE on IV24-010A, WATCH on IV25-006, MISSING x3, DELINQUENT on IV24-001): all correct
- Compared pasted data with inputs: register (47 lines), returns (105 rows), portal (42 rows) and telematics (192 rows) carried over correctly
- Nathan's fixes (3,390 typo, pump meter change, yard tractor serial swap, November dash reading, skipped Q3 reading, km conversion, totaled truck): all applied correctly
- Message figures checked: about 0.4 tons missing (I get 0.415), and the IV24-010A effect at 2,400 hours (\$32,000 and \$21,000): correct
- Loaded made-up Q2 2026 data in LibreOffice (skipped quarters, resubmission, late delivery, meter change, serial swap, ended project, text dates, blank form rows): results and checks behaved correctly
- Form: one page, column order matches Load Returns, unfilled rows are ignored when pasted
- Viewed the Committee, Projects, How to, Corrections and form pages: readable, no overlap

Inspector 2:

- Rebuilt all five quarters from the raw inputs in independent code. Every category row and the program total match the tracker, including Q1 2026 (40/44 reports, 4.995 weighted tons, 32.38 since 1/1/2025, \$21,200 contracted, \$22,200 realized, 4 low use).
- Set the picker to Q4 2025 and recalculated: every cell matches Wanda's printed table.
- Compared project-level use, annualized use, utilization, \$/ton and flags for Q1 2026 with my own run: all agree.
- Compared the Register, Load Portal, Load Telematics, Load Returns and emission factor tabs with inputs/: no transcription differences.
- Checked Nathan's items (3,390 fix, pump meter swap, skipped Q3 reading, yard tractor serial swap, 252.2 hours, totaled truck, km conversion, two resubmissions): all applied correctly.
- Set IV24-010A to 2,400 hours: the flag clears and contracted \$/ton falls to \$32,000 for yard tractors and \$21,000 for the program, as the message says.
- Loaded made-up Q2 and Q3 2026 data: late reports after one and two skipped quarters, a meter replaced in a skipped quarter, a second serial swap, a delivered unit, a new contract, a sold unit, text dates, '1,665 hrs' and blank form rows. The calculations were right.
- Checked the message's estimate for the missing reports: about 0.42 weighted tons, consistent with its 'about 0.4'.
- Looked at the Word form: one page, readable, columns in the same order as Load Returns, and a quarter drop-down running through 12/31/2027.
- Rendered the project list for Q3 and Q4 2025: notes and flags are readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. With Q4 2025 selected, the committee table matches Wanda Carroll's PDF: 43 active projects, \$3,947,000 in grants, 42 of 43 reports in, 6.10 weighted tons in the quarter, 27.39 since 1/1/2025, \$20,500 contracted and \$21,800 realized per weighted ton, 4 low-use projects.
   - The work **agrees**
2. Q1 2026 program total: 44 active projects, \$4,107,000 in grants, 40 of 44 reports in; NOx 2.86, ROG 0.183, PM10 0.0978, weighted 5.00 tons; 32.38 weighted tons since 1/1/2025; \$21,200 contracted and \$22,200 realized per weighted ton; 4 low-use projects.
   - The work **agrees**
3. Q1 2026 by category (active; reports in/due; weighted tons; weighted tons since 1/1/2025; contracted; realized \$/ton to nearest \$100): on-road trucks 15; 13/15; 0.63; 3.77; 75,600; 83,700. Yard tractors 9; 9/9; 1.51; 7.77; 33,800; 35,400. Ag tractors 12; 11/12; 1.76; 11.71; 8,100; 8,600. Ag pumps 4; 4/4; 0.96; 7.98; 3,100; 3,400. Cargo handling 4; 3/4; 0.15; 1.15; 28,000; 32,800. Group cost per ton is total annualized dollars over total tons, not an average of projects.
   - The work **agrees**
4. Q1 2026 report flags: MISSING for IV23-004A, IV23-004B and IV24-006; DELINQUENT for IV24-001 (nothing for Q4 2025 or Q1 2026). Missing quarters are blank, not zero.
   - The work **agrees**
5. Q1 2026 use and cost flags: LOW USE for IV23-002 (52%), IV23-009B (45%), IV23-011B (59%), IV23-012B (54%); OVER LIMIT for IV23-009B only (\$222,186 per weighted ton against \$200,000); HIGH USE for IV24-010A (167%); WATCH for IV25-006 (58%, provisional on two full quarters). IV25-011 has no full quarter, so no realized figure.
   - The work **agrees**
6. Corrections carried through with the original kept visible: IV22-009B Q2 2025 reading 3,930 to 3,390 (use 425 hr); IV22-012 Q4 2025 use 302 hr (5,436 - 5,393 + 259) after the meter change; IV23-006 Q3 and Q4 2025 at 199.5 hr each from (1,797 - 1,398) / 2, Q3 marked estimated; IV23-012A November 2025 at 252.2 hr; IV22-014B serials FU704563 and CJ143949 joined to one project.
   - The work **agrees**
7. Other handling: IV23-009A and B converted from km (Q1 2026: 8,229.8 and 4,571.6 miles); later portal resubmissions used for IV22-011 Q2 2025 (12,830 miles) and IV24-002 Q4 2025 (15,611 miles); IV23-017 drops out of active counts after 8/19/2025 but keeps 0.179 weighted tons in the running total; IV25-012 and IV25-014 are excluded as not delivered.
   - The work **agrees**
8. The reporting form fits one page and collects what the tracker needs: project ID, grantee, equipment or serial, quarter, meter reading and unit, date read, meter replacement details (old final, new start, date), out-of-service or sold status, and name, date and contact of the person reporting.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
