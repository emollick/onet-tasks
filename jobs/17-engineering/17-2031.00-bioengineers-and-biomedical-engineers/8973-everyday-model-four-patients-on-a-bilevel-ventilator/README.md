# Model four patients on a bilevel ventilator

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Bioengineers and Biomedical Engineers](../README.md) › everyday assignment for O\*NET task 8973

> **O\*NET task:** Develop models or computer simulations of human biobehavioral systems to obtain data for measuring or controlling life processes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Fit a breathing model to recordings of four patients, simulate them on a home ventilator across 52 runs, and pick each patient's bench test setting. |
|:---|:---|
| Employer (invented) | Ansley Respiratory Test Lab, LLC, Atlanta, GA |
| To hand over | Python simulation script and Excel results workbook |
| Time a person needs from scratch | **22 hours** (three estimates: 20, 22, 22) |
| Left for a person after the AI | **20 minutes**, so 98.5% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 20 minutes, 20 minutes, 25 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 23 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Donna Pena <donna@ansleyresptest.com>  
> **To:** Tamika Cunningham <tamika@ansleyresptest.com>  
> **Date:** Wednesday, September 16, 2026, 8:52 AM  
> **Subject:** Oconee patient models (ART-26-031)
>
> Morning Tamika,
>
> Sean at Oconee finally sent the go-ahead for the OA-210 modeling, and Peggy's recordings came in too, so this one's all yours. Four patients: COPD, obesity hypoventilation, ALS and a kyphoscoliosis. She did a lovely job getting them relaxed, by the way.
>
> What I need is our breathing patient model fitted to each of the four, then run through Sean's whole settings grid, so we can tell him what each patient does on his machine and which setting goes to the bench. His request has the device behavior, the grid and how he wants the bench setting picked. Our model note (M-07, use rev D, it's attached) has the equations and the checks.
>
> Two things to hand over:
>
> 1. The model as a Python script that reads Peggy's files and writes the results. Please make it so it runs from one folder without any fiddling, since Sean is already talking about a second mask and Logan will be the one rerunning it.
>
> 2. An Excel workbook, which goes to Sean and also to Logan for setting up the breathing simulator. I'm picturing the fitted numbers for each patient with the M-07 checks, plots of measured against model so people can see the fit, all 52 runs in one table, and the picked setting for each patient with its settling time. If a patient's pick isn't the factory cycling, put a line saying why, because Sean will ask.
>
> No separate report, he didn't ask for one and neither did I!
>
> Friday end of day would be great. Logan wants to block out October on the simulator Monday morning. Oh, and the compressor guy is coming Thursday so it'll be loud in the back, work from home if you like.
>
> Thanks so much,  
> Donna

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ART-26-031\_S01.csv](inputs/ART-26-031_S01.csv) · CSV table, 174 KB
- [ART-26-031\_S02.csv](inputs/ART-26-031_S02.csv) · CSV table, 173 KB
- [ART-26-031\_S03.csv](inputs/ART-26-031_S03.csv) · CSV table, 172 KB
- [ART-26-031\_S04.csv](inputs/ART-26-031_S04.csv) · CSV table, 171 KB
- [ART-26-031\_subjects.xlsx](inputs/ART-26-031_subjects.xlsx) · Excel workbook, 8 KB
- [ARTL-M-07\_patient\_model\_revD.docx](inputs/ARTL-M-07_patient_model_revD.docx) · Word document, 38 KB
- [OA-210-TR-014\_test\_request.docx](inputs/OA-210-TR-014_test_request.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [ART-26-031\_model/ART-26-031\_S01.csv](output/ART-26-031_model/ART-26-031_S01.csv) · CSV table, 174 KB
- [ART-26-031\_model/ART-26-031\_S02.csv](output/ART-26-031_model/ART-26-031_S02.csv) · CSV table, 173 KB
- [ART-26-031\_model/ART-26-031\_S03.csv](output/ART-26-031_model/ART-26-031_S03.csv) · CSV table, 172 KB
- [ART-26-031\_model/ART-26-031\_S04.csv](output/ART-26-031_model/ART-26-031_S04.csv) · CSV table, 171 KB
- [ART-26-031\_model/ART-26-031\_subjects.xlsx](output/ART-26-031_model/ART-26-031_subjects.xlsx) · Excel workbook, 8 KB
- [ART-26-031\_model/run\_patient\_model.py](output/ART-26-031_model/run_patient_model.py) · Python code, 41 KB
- [ART-26-031\_patient\_model.xlsx](output/ART-26-031_patient_model.xlsx) · Excel workbook, 1,010 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Hi Donna,
>
> The workbook for Sean and Logan is ready, and so is the script. All four patients pass all three M-07 checks, and each has a setting for the bench:
>
> | Patient | IPAP / EPAP (cmH2O) | Cycling | Steady PaCO2 (mmHg) | Tidal volume (mL/kg) | Settling time (min) |
> |---|---|---|---|---|---|
> | S01 COPD | 18 / 4 | **40 %** | 43.2 | 7.7 | 1.8 |
> | S02 Obesity hypoventilation | 18 / 4 | 25 % | 43.6 | 9.0 | 1.4 |
> | S03 ALS | 10 / 4 | 25 % | 42.3 | 5.0 | 1.6 |
> | S04 Kyphoscoliosis | 14 / 4 | 25 % | 42.5 | 6.5 | 2.2 |
>
> **Why S01 isn't on factory cycling:** At 25 % his breaths run longer and trap more air while his effort fades. After about 2 minutes he can no longer trigger, and the backup rate takes over. Tidal volume also goes over the limit, at 10.2 mL/kg. The line for Sean is on the first sheet.
>
> **For Logan**
> - **S01 at 25 %:** if anyone tries it on the bench, it looks fine for the first two minutes and takes 5.4 minutes to settle. A short run would miss the problem.
> - **Effort settings:** effort drops a lot once PaCO2 comes down; S01 ends at 21 % of rest. The first sheet gives Pmax and rate both at rest and once settled, because resting effort alone won't reproduce the predictions.
>
> **How firm the picks are:** They hold if any one fitted number is off by 5 %. They are more sensitive to the resting blood gas:
> - If it were 2 mmHg lower, S01, S02 and S04 would each move to a lower IPAP.
> - If it were 2 mmHg higher, S02 would move to 15 % cycling.
> - If it were 3 mmHg higher, S01 would have no acceptable setting.
>
> **Breaths left out:** I left out S02's cough breath and the next one, and S03's sigh, as Peggy's log asks. My readings of the few points Sean's request and M-07 leave open are on the Notes sheet. The main one is that the 5 s backup timer counts from the trigger.
>
> **Running the script:** The folder already holds Peggy's files, so Logan just runs `run_patient_model.py`, which takes 2 to 3 minutes and rebuilds the workbook. For the second mask, he makes a new folder with the new subject sheet and recordings. Breaths to leave out are entered at the top of the script, and it stops if the log asks for one that hasn't been entered.
>
> Files are in output/:
> - ART-26-031_patient_model.xlsx
> - ART-26-031_model/

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 1 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The script ran from its folder untouched and reproduced every number in the workbook. All model checks pass, all 52 runs are there, the picks follow Sean's rule, and the one non-factory pick is explained.
- **Nothing** (counts). The script ran untouched from one folder and gave the same picks. All four patients pass the lab's checks, all 52 runs are tabled, and the one non-factory choice is explained for Sean.
- **Nothing**. The script ran from its folder without changes and gave the same picks. The workbook has the fits, passed checks, plots, all 52 runs, picked settings with settling times, and the reason for the one non-factory pick.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The script runs from one folder and reproduces the workbook exactly. The patient fits pass every required check, all 52 runs are tabulated, and the four bench settings follow the client's rule, with the one non-factory choice explained. No mistakes were found.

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
| What it does best | The fit avoids the traps in the recordings, passes every M-07 check, and leads to correct bench picks with a clear physical reason for the COPD patient. | Fits the difficult COPD recording correctly, with no false assumption of zero end-expiratory flow, and explains clearly why that patient needs 40% cycling. | The script reruns cleanly from one folder and gives correct fits, all 52 runs and well-explained bench picks on one front page. |
| What holds it back | It does not warn how close some picks and rejections sit to the limits, such as a run failing at PaCO2 45.1. | Breaths to leave out must be typed into the script by hand, and results are pasted values with little comment on borderline settings. | It does not say how close the COPD pick sits to the failing settings, or how sensitive it is to the fitted numbers. |
| Why this grade | The script ran from one folder first time and reproduced the same picks. All 52 runs, checks, plots, settling times and simulator settings are there, and the one non-factory choice is explained convincingly. Few professionals would deliver this complete a package. | The script ran first time from one folder and gave the same picks. All model checks pass, all 52 runs are tabled, and the workbook gives the simulator operator every number needed, with clear reasons for each choice. | I ran the script and it reproduced the workbook's fits and picks. It handles the traps in the recordings, passes every check, explains the one non-factory pick clearly, and gives the technician ready-to-type simulator numbers. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The script reran cleanly and reproduced the workbook; fits, checks, all 52 runs and the picks follow the request. The weak reminder about excluded breaths doesn't affect these results, and the instructions already tell the user to read the log.
- **Nothing** (the middle answer). The script ran cleanly and gave the same fits and settings again; they follow the request's rules. The incomplete warning about unwanted breaths doesn't affect these results, and the instructions already tell the user to read the log.
- **Nothing**. The script reran cleanly and gave the same picks. All checks pass, and all 52 runs and reasons are there. The weak word check affects no current result, and the instructions already tell users to read the remarks themselves.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**. Make the script stop at any remark until someone records which breaths to drop or "none", add "none" for the two harmless remarks, test it, and reword the instructions and message.
- **20 minutes** (counts). Make the script stop at every log remark until the user enters breaths to drop or confirms none, record that for existing remarks, update the instructions and message, and retest.
- **25 minutes**. Make the script stop on any log remark the user hasn't answered with breaths to omit or "none", record answers for the current remarks, update the instructions and message, and test.

### Confirmed mistakes

Mistakes that matter:

1. The message and script instructions say the script stops if the log asks for a breath to be left out and none is entered. It only looks for four words, so "skip it" or "do not use" passes and the bad breath is silently included. *(does not work)*

The verdict: The patient fits, all 52 runs, the four bench settings and the reasons given hold up when recalculated, and the script reruns cleanly. Its promised stop for unentered bad breaths only works when the log uses certain words, which could catch out the next user.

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
| What it does best | All four patient fits pass the checks, every one of the 52 runs is reported, and the COPD exception is explained by its real physical cause. | It fits all four patients closely, runs all 52 cases, and explains clearly why the COPD patient cannot use factory cycling. | It fits all four patients correctly, applies the sponsor's picking rule exactly, and explains clearly why the COPD patient cannot use factory cycling. |
| What holds it back | The script's promised stop for unentered bad breaths only recognises four words, so a differently worded log remark could slip through on the next job. | The script's promised stop for unentered bad breaths checks only four words, so a differently worded remark on the next job passes silently. | The promised stop for breaths to leave out only recognises four words, so a differently worded remark on a future job would slip through silently. |
| Why this grade | The script ran from its folder and gave the same picks. The workbook holds everything asked for and gives the simulator operator usable settings. The overstated safety check affects only future reruns, not these results. | The script ran from one folder first time and gave the same picks. The workbook has everything requested, plus simulator settings and useful warnings. The weak safety check affects future jobs, not these results. | The script ran first time and reproduced the same fits and picks. The workbook has everything requested, plus useful bench warnings. The overstated safety stop affects future reruns, not these results, and is easily fixed. |

<details>
<summary>1 report that did not hold when checked</summary>

- The table gives intrinsic PEEP of 5.9, 4.8, 7.6, 6.5 and 4.4 cmH2O for the S01 runs that have gone over to the backup rate. These are not end-expiratory values. The script averages V/C - EPAP at each tick of the effort clock. In these runs that clock is out of step with the timed breaths, so many samples fall in the middle of a machine inflation. In two-thirds or more of the cases there is no effort at all (Pmax = 0), yet a PEEP 'at the start of each effort' is still reported. This follows the letter of the M-07 definition, but the result is not trapped pressure, and neither the table nor the Notes sheet warns the reader. The true end-expiratory values are about 1.3, 1.0, 1.7, 1.2 and 0.8 cmH2O.
  - Dropped: M-07 section 7 defines intrinsic PEEP as V/C minus EPAP at each effort's start, exactly what is tabulated. End-expiratory values differ, but no definition was broken.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran the delivered script from a clean copy of its folder: it finished in 1 min 44 s, and the fits, checks and four picks it printed match the workbook.
- Compared the recordings and subject sheet in the model folder with inputs/: byte-identical.
- Refitted C, Rinsp, Rexp and zero offset with a separate forward simulation fitted to flow: C, Rinsp and Rexp agree within 1 % for all four patients, and offsets agree within about 0.01 L/min.
- Wrote a separate C simulator from M-07 and TR-014 and ran all 52 cases: Vt, rate, PaCO2, intrinsic PEEP, effort, missed efforts, timed breaths and settling times agree with the All runs sheet. The only small differences are in non-picked runs close to the point where triggering fails.
- Re-applied Sean's selection rule: S01 18/4 at 40 %, S02 18/4 at 25 %, S03 10/4 at 25 %, S04 14/4 at 25 %, the same as handed in.
- Changed the time step (0.5, 1 and 5 ms) and read the trigger as a level instead of a crossing: no pick changes.
- Tested the message's sensitivity claims (each fitted number off by 5 %, resting PaCO2 off by up to 4 mmHg): all hold as stated.
- Checked the S01 factory-cycling explanation: first missed effort at about 1.9 min, Vt 10.2 mL/kg, 60 timed breaths, 5.4 min to settle; all confirmed.
- Checked Devine body weights, M-07 check limits, and the left-out breaths (S02 cough breath and the next one, S03 sigh) against the inputs: correct.
- Renamed the files as a new job: the script found them, then stopped and asked for the left-out breaths as the message says.
- Looked at all workbook page images and three of the five embedded plots at full size: readable and matching the tables. All requested items are present.

Inspector 2:

- Read the brief, M-07 rev D, OA-210-TR-014, the subject sheet and the recording log before the submission; the five input files in the model folder are the same size as the originals (S01 recording confirmed byte-identical).
- Ran the script from a clean folder: finished in 1 min 44 s, all four patients passed the checks, and the fitted values and picks match the submitted workbook.
- Checked the fits: RMS 0.23/0.13/0.09/0.14 cmH2O, zero offsets within 0.5 L/min, S02 cough breath plus the next one left out, S03 sigh left out. All correct.
- Wrote an independent simulator and reran all 48 supported settings: Vt within about 1 mL, PaCO2 within about 0.05 mmHg, same missed efforts and timed breaths.
- Applied Sean's section 5 rule: S01 18/40 %, S02 18/25 %, S03 10/25 %, S04 14/25 % are all correct.
- Tested the robustness statements: picks hold for +/-5 % on each fitted number, and the resting PaCO2 shifts of -2, +2 and +3 mmHg behave as the message says.
- Checked Devine body weights for S01 and the M-07 check arithmetic: correct.
- Viewed the workbook page images: plots and text are readable, nothing cut off.
- Compared the intrinsic PEEP column with lung volume just before each breath: they agree in triggered runs but are far apart in S01's backup-rate runs.
- Ran the script on a mock new job with no acceptable setting for one patient: it completes and says so.
- Ran the script with log remarks worded 'do not use that breath' and 'skip it': it did not stop.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Mechanics from least squares on the PASSIVE blocks (offset removed, S02 cough breaths left out, about 5-8% tolerance): S01 Rinsp 11.5, Rexp 22.0 cmH2O/(L/s), C 66 mL/cmH2O; S02 Rinsp 7.1, Rexp 9.0 cmH2O/(L/s), C 29 mL/cmH2O; S03 Rinsp 4.5, Rexp 5.4 cmH2O/(L/s), C 36 mL/cmH2O; S04 Rinsp 6.0, Rexp 7.2 cmH2O/(L/s), C 21 mL/cmH2O.
   - The work **agrees**
2. Resting effort from the rearranged equation on the CPAP4 blocks (S03 sigh left out, about 5% tolerance): S01 Pmax 11.8 cmH2O, Tr 0.80 s, Tf 0.30 s, 19.6/min; S02 Pmax 14.2 cmH2O, Tr 0.80 s, Tf 0.30 s, 23.0/min; S03 Pmax 8.3 cmH2O, Tr 0.70 s, Tf 0.25 s, 24.9/min; S04 Pmax 12.4 cmH2O, Tr 0.65 s, Tf 0.25 s, 29.0/min.
   - The work **agrees**
3. Checks all pass: CPAP 4 runs give PaCO2 S01 62.5 (blood gas 63), S02 58.9 (blood gas 59), S03 52.9 (blood gas 53), S04 56.0 (blood gas 56.5); Vt S01 346 mL (measured 342), S02 371 mL (measured 364), S03 275 mL (measured 272), S04 242 mL (measured 244); passive RMS 0.08-0.23 cmH2O against a 0.5 limit.
   - The work **agrees**
4. Picked bench settings, by the rule in section 5 of the request (PaCO2 within about 1 mmHg): S01 IPAP 18/EPAP 4, 40% cycling: PaCO2 43.1 mmHg, Vt 511 mL (7.7 mL/kg), rate 15.7/min, effort 20% of rest, settles in about 1.8 min; S02 IPAP 18/EPAP 4, 25% cycling: PaCO2 43.6 mmHg, Vt 509 mL (8.9 mL/kg), rate 18.8/min, effort 46% of rest, settles in about 1.4 min; S03 IPAP 10/EPAP 4, 25% cycling: PaCO2 42.2 mmHg, Vt 341 mL (5.0 mL/kg), rate 20.9/min, effort 57% of rest, settles in about 1.6 min; S04 IPAP 14/EPAP 4, 25% cycling: PaCO2 42.5 mmHg, Vt 300 mL (6.5 mL/kg), rate 24.1/min, effort 51% of rest, settles in about 2.2 min.
   - The work **agrees**
5. S01 needs 40% cycling because at IPAP 18 with 15% or 25% cycling the long time constant runs inspiration on, intrinsic PEEP climbs to 5.9 and 4.7 cmH2O, his efforts fade or fail to trigger, the 12/min backup takes over and Vt exceeds 10 mL/kg. At 40% intrinsic PEEP is 1.4 cmH2O with no missed efforts or timed breaths.
   - The work **agrees**
6. At one IPAP step lower no cycling setting passes, because PaCO2 stays above 45: S01 IPAP 14 gives 46.3/46.3/46.6, S02 IPAP 14 gives 46.0/47.2/49.7, S04 IPAP 10 gives 46.2/47.2/49.6 mmHg at 15/25/40%. S03 already passes at IPAP 10, the lowest step.
   - The work **agrees**
7. Full grid, acceptable settings (IPAP/cycling %): S01 18/40; S02 18/15, 18/25, 22/25, 22/40; S03 10/15, 10/25, 10/40, 14/15, 14/25, 14/40; S04 14/15, 14/25, 14/40, 18/15, 18/25, 18/40. S03 is overventilated below 35 mmHg at IPAP 18 and 22, with timed breaths at 22.
   - The work **differs, and the work is right**: S04 14/40 gives PaCO2 45.1, over the limit; an independent refit gave 45.08. All other settings match.
8. Predicted body weight (Devine): S01 66.0, S02 57.0, S03 67.8, S04 46.0 kg.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
