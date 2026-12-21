# Model a film coating dryer's speed limit

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Chemical Engineers](../README.md) › demanding assignment for O\*NET task 24003

> **O\*NET task:** Develop computer models of chemical processes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it. The covering note below is not the whole of it. The AI had sent its note before, and this later message only answers a notice from its own computer.

| What was asked | Build and calibrate a computer model of a five-zone solvent coating dryer, then use it to set a recipe, line speed and capital decision for a new product. |
|:---|:---|
| Employer (invented) | Table Rock Coated Films, Inc., Medford, OR |
| To hand over | Rerunnable dryer model (Python or Excel) and a Word memo of up to five pages |
| Time a person needs from scratch | **70 hours** (three estimates: 64, 70, 70) |
| Left for a person after the AI | **1 hour 40 minutes**, so 97.6% of a person's time is saved (three judges: nothing, nothing, 55 minutes; three more on the confirmed mistakes: 1 hour 40 minutes, 1 hour 40 minutes, 2 hours 10 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 2 hours 14 minutes, in 2 goes: the first was cut off after 70 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Alice Howell, Director of Process Engineering  
> **To:** Marisol King  
> **Date:** Monday, 4 May 2026  
> **Subject:** Line 4 dryer model for PF-2240
>
> Dear Ms. King,
>
> Please build a computer model of the Line 4 coating dryer and use it to advise me on PF-2240, the 25 g/m² product for Halden Medical Imaging. The model should predict web temperature, residual MEK and exhaust solvent concentration through the five zones for a given coating, recipe and line speed. It should be calibrated to the March trials. We have never coated this heavy on Line 4, and I expect the model to remain in use after this product is released.
>
> I require answers to the following:
>
> 1. What does the model predict for PF-2240 at 36 m/min on the draft start-up recipe in PS-2240, and is that acceptable?
> 2. What is the highest speed at which the existing dryer can make PF-2240 within specification during the second half of this year, and with what zone air temperatures and exhaust flows? Which limits set that speed?
> 3. Should I sign CAR-26-014?
> 4. What would the dryer need in order to run PF-2240 at 36 m/min, if it cannot do so now?
> 5. What line speed may Ms. Li commit to Halden, and how confident are you in it?
>
> Please hand over two items:
>
> - The model, as Python source or an Excel workbook, in a form that a colleague can rerun for another coat weight, recipe or speed without your help.
> - A technical memorandum in Word, addressed to me, of no more than five pages. It should give your answers first, then the basis of the model, how well it reproduces the trials, and the figures and tables that support your conclusions. I will forward it to Mr. Jackson and Ms. Li, so it must stand on its own.
>
> The trial log, historian export, tag list, dryer data sheet, materials memorandum, draft specification, exhaust allocation notice and the relevant correspondence are in the attached folder. Those are all the data we have, and there will be no further line time before a decision is made.
>
> I need both items by Wednesday, 20 May.
>
> Yours sincerely,
>
> Alice Howell  
> Director of Process Engineering  
> Table Rock Coated Films, Inc.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-04-27\_Li\_PF-2240\_volume.eml](inputs/2026-04-27_Li_PF-2240_volume.eml) · email, 1 KB
- [2026-04-29\_Jackson\_CAR-26-014.eml](inputs/2026-04-29_Jackson_CAR-26-014.eml) · email, 1 KB
- [EE-26-019\_RTO-2\_exhaust\_allocation.pdf](inputs/EE-26-019_RTO-2_exhaust_allocation.pdf) · PDF, 3 KB
- [L4-DRY-001\_dryer\_data\_sheet.pdf](inputs/L4-DRY-001_dryer_data_sheet.pdf) · PDF, 33 KB
- [L4\_historian\_2026-03-17\_18.csv](inputs/L4_historian_2026-03-17_18.csv) · CSV table, 95 KB
- [L4\_tag\_list.csv](inputs/L4_tag_list.csv) · CSV table, 3 KB
- [PS-2240\_RevB\_draft.docx](inputs/PS-2240_RevB_draft.docx) · Word document, 37 KB
- [RDM-26-011\_MEK\_transport\_data.docx](inputs/RDM-26-011_MEK_transport_data.docx) · Word document, 100 KB
- [TR-26-07\_Line4\_drying\_trials.xlsx](inputs/TR-26-07_Line4_drying_trials.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [model/calibrate.py](output/model/calibrate.py) · Python code, 3 KB
- [model/calibration.json](output/model/calibration.json) · JSON data, 1 KB
- [model/cases.csv](output/model/cases.csv) · CSV table, 1 KB
- [model/data/L4\_historian\_2026-03-17\_18.csv](output/model/data/L4_historian_2026-03-17_18.csv) · CSV table, 95 KB
- [model/data/TR-26-07\_Line4\_drying\_trials.xlsx](output/model/data/TR-26-07_Line4_drying_trials.xlsx) · Excel workbook, 9 KB
- [model/dryer\_model.py](output/model/dryer_model.py) · Python code, 14 KB
- [model/memo\_numbers.json](output/model/memo_numbers.json) · JSON data, 79 KB
- [model/memo\_numbers.py](output/model/memo_numbers.py) · Python code, 10 KB
- [model/optimise.py](output/model/optimise.py) · Python code, 9 KB
- [model/README.md](output/model/README.md) · text, 3 KB
- [model/results.csv](output/model/results.csv) · CSV table, 3 KB
- [model/run\_case.py](output/model/run_case.py) · Python code, 7 KB
- [model/trials.py](output/model/trials.py) · Python code, 3 KB
- [PF-2240\_Line4\_dryer\_memo.docx](output/PF-2240_Line4_dryer_memo.docx) · Word document, 465 KB

PF-2240\_Line4\_dryer\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="PF-2240_Line4_dryer_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="PF-2240_Line4_dryer_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> A leftover background command was stopped when it reached its time limit. It was only waiting for the random-start search to finish. That search had already completed, and I used its results in the memorandum.
>
> Nothing needs to be rerun, and the memorandum, the model and my covering note are unchanged.

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All five questions get clear, sound answers. The model reran and gave the memo's figures. The loose alarm suggestion, missing speed check and recalibration script gap don't alter the decisions on speed or the fan purchase.
- **Nothing** (the middle answer). All five questions get clear, sound answers, and the model reran and gave the memo's figures. The loose alarm suggestion, awkward recalibration script and poor covering message do not change the speed, recipe or spending decisions.
- **55 minutes**. The answers on speed, recipe and the fan purchase are sound, and the model reruns correctly. But one alarm suggestion would let limits be broken unnoticed, and the recalibration the memo relies on crashes.
  - Change the suggested temperature alarms so the high alarm sounds no more than 1 °C above setting; at 2 °C the film and Zone 1 air pass their limits first. (5 minutes)
  - Fix the recalibration script so it accepts new production runs on the thicker film with all fans at full speed, then test it and correct the instructions. (50 minutes)

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **1 hour 40 minutes**
  - Change the calibration scripts to take base thickness, run count and blister flags from the data, keep the March fan-speed constant when fans never vary, then test and update the README. (1 hour 30 minutes)
  - In memo section 5, replace the ±2 °C alarms with high alarms at most 1 °C above setpoint, keeping low alarms at −2 °C, and say which limits this protects. (10 minutes)
- **1 hour 40 minutes** (counts)
  - Change the calibration scripts to read base thickness and any number of runs, hold the fan-speed constant when all fans run at 100%, then test and update the README. (1 hour 30 minutes)
  - In memo section 5, replace the ±2 °C alarms with high alarms of +1 °C or less for Zones 1, 4 and 5, and state suitable low and other-zone alarms. (10 minutes)
- **2 hours 10 minutes**
  - Change the recalibration script to take any number of runs, each with its own film thickness, and keep the March fan-speed effect; test it and update the instructions. (2 hours)
  - In the memo, replace the ±2 °C alarm advice with high alarms no more than 1 °C above setpoint, checked against the 100 °C web and 60 °C Zone 1 limits. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo and README say to recalibrate the model on the first PF-2240 production data, but the supplied script cannot. It assumes the thinner trial base film, reads exactly 12 runs, and crashes when all fans run at 100%, as this product requires. *(does not work)*
2. The memo suggests temperature alarms at ±2 °C. With Zones 4 and 5 set at 99 °C and Zone 1 at 59 °C, the web could pass its 100 °C limit and Zone 1 its 60 °C limit before any alarm. High alarms should be +1 °C at most. *(reasoning or advice)*

Slips that would do no harm:

1. The model's limit check ignores the dryer's 75 m/min mechanical maximum, so a light coating at 90 m/min can be reported as "ALL MET". It should flag any speed above 75. *(missing)*
2. The message sent with the files talks only about a stopped background command and a search. It does not tell the director what is being delivered or what the main answers are. *(wording)*

The verdict: The memo answers all five questions soundly: commit 24 m/min, refuse the fan purchase. Its model matches the trials closely and reruns cleanly. However, the recalibration route fails on the new product's data, and the suggested alarm band would let temperature limits be broken unnoticed.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It corrects misleading supplied diffusion and heat-transfer data, matches the trials closely, and gives a firm, well-reasoned speed, recipe and answer on the fan request. | It catches the misleading diffusion and heat-transfer data, calibrates a working model to the trials, and gives firm, well-supported answers to all five questions. | It corrects the misleading supplied diffusion and heat-transfer data, matches the trials closely, and gives firm, well-supported answers to all five questions. |
| What holds it back | The recalibration script cannot take PF-2240 production data as the memo promises, and ±2 °C alarms would let the web pass its 100 °C limit. | The ±2 °C alarm advice would let the web and Zone 1 exceed their limits unalarmed, and the recalibration script cannot accept PF-2240 production data. | The calibration script cannot take PF-2240 production data as promised, and the suggested ±2 °C alarms would let web temperature pass its 100 °C limit. |
| Why this grade | All five questions get clear, defensible answers from a working model that a colleague can rerun. The alarm setting and recalibration script need fixing, but neither changes the decisions, and most engineers would miss some data traps caught here. | The model reruns and reproduces the memo's figures. The speed, capital request and upgrade advice are sound and clearly put. The alarm setting and recalibration script need fixing, but neither changes a decision the director must make now. | The director gets clear, tested decisions on speed, spending and customer commitment, plus a model that runs. Most engineers would miss some of the data traps caught here. The alarm advice and recalibration script need fixing, but the answers stand. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- The data files in model/data are byte-identical to the originals in inputs/. Material, dryer, limit and allocation constants, the free-volume and Flory-Huggins equations and the Antoine equation all match the source documents.
- run\_case.py runs cleanly and reproduces results.csv exactly. The --plot option works.
- calibrate.py reproduces the saved calibration: f\_h 0.830, n\_fan 0.752, f\_k 1.049, lnD60 -0.212, EcR -2666.
- I reran memo\_numbers.py in full (about 15 minutes). Every stored speed and residual came back within 0.02 m/min and 1 mg/m2, and the memo tables match them.
- Grid check: a finer mesh (60 nodes, 150 steps) changes the 24 and 25 m/min worst-case residual by less than 0.1 mg/m2.
- About 70 random-start optimisations of the five-zone dryer found nothing faster than 25.07 m/min, which supports the 25.1 m/min limit.
- Random starts with a sixth zone gave 27.46 m/min (worst coating) and 30.38 m/min (target coating) at 6,500 scfm, and a minimum of 7,588 scfm for 36 m/min. A 55 ft zone reached 36.6 m/min. All agree with the memo.
- Historian check: all 12 averaging windows are steady except T06 Zone 5, which was at about 89 C when sampled, as the memo says. T09 and T12 both peak in Zone 3.
- Hand checks agree: 169 hp and 36% fan figures, scfm conversion, 14.0 psia site pressure, 10% extra solvent, 1.38 and 0.85 sorption ratios, 2.6 times at 95 C, six shifts a week, March 2027.
- The web comes within 1 C of air temperature about 10 ft into Zone 4, so the 'last 60% of Zone 4' statement is right.
- The optimise.py command line works for the five-zone and six-zone cases and for a 12 g/m2 coating. Each took about 1 to 1.3 minutes, as the README says.
- All five questions are answered, answers come first, the memo is 4 pages against a limit of 5, and all page images and figures are legible and match the text.

Inspector 2:

- Reran run\_case.py on the shipped cases.csv: results.csv reproduced exactly.
- Reran calibrate.py on the March data: same five constants and SSQ as calibration.json.
- Checked material, dryer, VLE and diffusion equations in dryer\_model.py against RDM-26-011, L4-DRY-001 and EE-26-019: all match.
- Refined the grid (80 nodes, 200 steps): residual 190.1 against 190.0 and the same blister index, so the results are converged.
- Compared memo Tables 1 to 5 and the section 5 probabilities with memo\_numbers.json and the trial log: all agree.
- Reran the speed search from my own random starts for most Table 4 cases: 25.06, 27.46, 28.81, 30.38, 31.86, 31.16 and 33.38 m/min. These confirm the memo.
- Checked 36 m/min at 25.4 g/m2 and 31.6% solids with 8,000 scfm: 36.06 m/min, so the claim holds.
- Hand checks of fan power (169 hp), shifts per week (6), solvent load ratios, site pressure and T06 Zone 5 air at 89 C: all correct.
- Ran optimise.py for 12, 20, 25, 26.2 and 40 g/m2, with and without a sixth zone: it works.
- Ran the recommended recipe at +2 C, the edge of the suggested alarm band: web reaches 101 C, over the limit.
- Tried the README recalibration route with production-like data (all fans 100%, 7 mil base, not 12 runs): it crashes, drops runs or uses the wrong base.
- Viewed all memo pages and figures: legible, four pages, consistent with the text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. REFERENCE MODEL. Coating and base share one temperature, heated from both sides and cooled by MEK evaporation. MEK diffuses through a shrinking coating (dry-solids coordinate, so the diffusion coefficient is multiplied by the square of the solids volume fraction). Surface equilibrium by Flory-Huggins and Antoine. Gas-side mass transfer from the heat transfer coefficient by the Chilton-Colburn analogy (Lewis number about 2.2). Each zone is a well-mixed gas volume with its own exhaust. Site pressure 96.5 kPa. Two independent solvers agree within 2%. Results barely change with the Lewis number or the high-flux correction, because drying is controlled inside the coating.
   - The work **agrees**
2. CALIBRATION. Use measured air temperatures averaged over the few minutes before each sample, not setpoints: in T06 Zone 5 was at about 88 C when the sample was cut, not 95. Heat transfer coefficients per side: 62, 74, 84, 80, 82 W/m2K. Diffusion multiplier on the correlation: 0.52 at 80 C with an apparent activation energy of -22 kJ/mol, so about 1.04 at 50 C and 0.35 at 100 C. A blind refit of the supplied data gave 61, 74, 85, 82, 84; 0.52; -21 kJ/mol; all 12 residuals within 8%; best speed 29.9 m/min. Refitting other parameters (E\*, D0, K22) is acceptable if the 12 runs are matched.<br>Highest MEK pressure at the base of the coating, kPa: T01 30, T02 37, T03 50, T04 44, T05 64, T06 81, T07 41, T08 60, T09 110 (blistered), T10 89, T11 59, T12 102 (blistered).
   - The work **agrees**
3. QUESTION 1. Draft recipe (45/60/80/95/95 C; 1,900/1,600/1,500/1,450/1,400 acfm) at 36 m/min, 25 g/m2, 32% solids: residual 793 mg/m2; highest web temperature 94.8 C; exhaust 57, 46, 43, 23, 7% LFL; base pressure 108 kPa in Zone 4; total 6,380 scfm. Fails on residual, LFL in three zones, and blisters. With the draft exhaust split, Zone 1 passes 40% LFL above 16 m/min. If exhaust is rebalanced but the draft air temperatures are kept, residual limits speed to 26.0 m/min.
   - The work **agrees**
4. QUESTION 2. Best nominal speed 29.9 m/min. Air 60/81/85/100/100 C; exhaust 2,840/2,010/1,020/950/950 acfm, total about 6,200 scfm; residual 250; LFL 40/40/40/13/4%; highest base pressure 96.5 kPa, at the start of Zone 3; web 100 C. Binding: residual, blister limit in Zones 2 and 3, 100 C web limit in Zones 4 and 5, 60 C air limit in Zone 1. LFL is met by moving exhaust. Exhaust allocation has about 5% to spare. Practical recipe 60/80/84/99/99 C with 2,850/2,000/1,050/950/950 acfm: 29.3 m/min nominal. Using 92 kPa as the blister limit gives 29.7; ignoring blisters gives 32.2, which is wrong but still short of 36. A 10% error in diffusion coefficient moves speed by about 2.5 m/min. A constant multiplier gives about 31.3 by compensating errors, and is marked down under c1.
   - The work **agrees**
5. QUESTION 3. 50% more nozzle velocity raises the coefficient by about 1.36 times. Best speed goes from 29.9 to 30.0 m/min; on the draft recipe from 26.0 to 26.1. At 36 m/min on the draft recipe residual goes from 793 to 779 mg/m2 and base pressure rises from 108 to 113 kPa. Do not sign.
   - The work **agrees**
6. QUESTION 4. Best result on the present dryer at 36 m/min: about 595 mg/m2, and it needs 6,900 scfm. With 8 m more heated length at 100 C residual is about 240 and exhaust still 6,900 scfm. With a 30 ft sixth zone held to the same 950 acfm minimum, residual is about 210 and exhaust about 7,600 scfm. A sixth zone inside 6,500 scfm reaches only about 30 m/min. Coat weight that would run at 36 m/min today: about 22 g/m2 nominal, outside the customer's range. A higher solids content (33%) adds only about 0.5 m/min.
   - The work **agrees**
7. QUESTION 5. Practical recipe, residual in mg/m2 at 25.0 g/m2 and 32% / 26.2 and 32% / 26.2 and 31%: 26 m/min 153 / 234 / 249; 27 m/min 179 / 273 / 291; 28 m/min 209 / 315 / 337; 30 m/min 277 / 412 / 442. So 26 m/min holds across the whole specification, and re-tuned settings reach about 27 at 26.2 g/m2. Commit about 26 m/min (24 to 27.5 is defensible), and confirm on first production rolls.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The diffusion correlation is wrong where it matters. RDM-26-011 regressed it on 40 to 60 C data with the activation energy fixed at zero; its own table shows measured/correlated falling from about 1.4 at 40 C to 0.85 at 60 C. The trials (TR-26-07) show the same trend continuing. A single multiplier leaves errors of up to about a factor of two, high in cool runs and low in hot ones. A professional adds a temperature term and checks the trend. Used as published, the correlation makes 36 m/min look easy.
- Blisters start at the bottom of the coating. The surface is nearly dry while the base is still rich, so boiling-point or surface checks fail. The evidence is split between appearance notes in the trial log, equilibrium data in RDM-26-011 and site elevation in the data sheet. The right criterion explains all 12 runs. It also caps Zone 2 and 3 temperatures, so raising every zone is not the answer.
- The exhaust in the trials is not available in production. The 11,500 scfm was there because Line 2 was down; Ms. Li's email says Line 2 runs all through July to December, and EE-26-019 then gives Line 4 only 6,500. Flow stations read acfm and the allocation is in scfm. The draft split leaves Zone 1 over 40% LFL at any speed above about 16 m/min, so exhaust must be moved to Zones 1 and 2.
- The fan request sounds right and is wrong. More air helps while a coating is wet, as in the 2014 PF-1800 case. In Zones 4 and 5 MEK is held by diffusion within the coating, so 50% more nozzle velocity yields about 0.1 m/min. On the draft recipe at 36 m/min it slightly worsens the blister risk.
- The calculated maximum is not a safe commitment. PS-2240 allows 26.2 g/m2 and 31% solids, and Ms. Li's email says those ranges stay and shortfalls are charged. Drying time rises steeply with coat weight, and 25 g/m2 is beyond anything tried. The commitment belongs near 26 m/min, not 30.
- The fix for 36 m/min has two parts that interact. The data sheet offers space for a sixth zone, but that zone needs its own minimum exhaust. Within 6,500 scfm six zones still reach only about 30 m/min. Extra length and extra exhaust are both needed.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | The calibrated model reproduces the residual MEK of all 12 trial runs without a temperature trend. | Shows predicted against measured for all 12 runs; nearly all within 15% (worst within 25%) with no drift between cool and hot runs. This needs a temperature-dependent correction to the R&D diffusion correlation, or an equivalent refit: roughly 1.0 times the correlation at 50 C, 0.5 at 80 C, 0.35 at 100 C. Measured run means: T01 65, T02 54, T03 30, T04 127, T05 94, T06 124, T07 257, T08 159, T09 158, T10 297, T11 113, T12 328 mg/m2. |
| c2 | 6 | Heat transfer coefficients are fitted to measured web temperatures zone by zone, not taken from the manufacturer. | Fitted values at 100% fan, per side, within about 10% of 62, 74, 84, 80, 82 W/m2K for Zones 1 to 5 (10.9, 13.0, 14.8, 14.1, 14.4 BTU/h ft2 F), which is 83 to 89% of the data sheet. Double these is fine if defined as the two sides together. Run T11 (Zone 1 and 2 fans at 65%) is scaled with roughly the 0.6 to 0.8 power of fan speed, or left out with a reason. |
| c3 | 9 | Question 1: the draft recipe at 36 m/min is rejected with correct residual, exhaust and blister results. | Residual about 790 mg/m2 (accept 600 to 1,000) against 250; Zone 1 exhaust about 57% LFL (accept 51 to 63), with Zones 2 and 3 about 46% and 43%, all above 40%; and blistering predicted in Zone 4, with MEK pressure at the base about 108 kPa (accept 99 to 118) against about 96.5 kPa. All three failures stated. |
| c4 | 11 | Blistering is judged by MEK vapour pressure at the bottom of the coating, and checked against the trials. | Criterion: equilibrium MEK pressure at the coating/base interface (local composition and web temperature) must stay below site air pressure, about 96 to 97 kPa at 1,310 ft. Shown to separate the trials: only T09 (about 110 kPa) and T12 (about 102) exceed it and only those blistered; T10 (about 89) and T06 (about 81) were clear although their webs reached 95 C. A small margin below site pressure is fine. |
| c5 | 12 | Question 2: the highest in-specification speed at nominal coat weight, with re-set temperatures and exhaust, is about 30 m/min. | Reports 28.5 to 31.0 m/min at 25.0 g/m2 and 32% solids, from a search over zone settings, with residual MEK at about 250 mg/m2. The reference answer is 29.9. If only a toleranced speed is given, accept 26 to 27.5 when the memo clearly says it is for 26.2 g/m2. |
| c6 | 7 | The recommended recipe lists all five air temperatures and exhaust flows, and meets every limit at once. | Close to: air 60, 80 to 83, 83 to 87, 99 to 100, 99 to 100 C; exhaust about 2,850, 2,000, 1,000, 950, 950 acfm. Web no hotter than 100 C, Zone 1 air no hotter than 60 C, flows inside damper ranges. Most exhaust must move to Zones 1 and 2, and Zone 2 and 3 temperatures must be held back by the blister limit. A cooler recipe with a matching lower speed is acceptable. The memo names residual, blister and web temperature as the binding limits. |
| c7 | 6 | Exhaust limits are correct: 6,500 scfm total; 40% LFL in Zones 1-3; 25% in Zones 4-5. | Uses 6,500 scfm because Line 2 will be running all through the second half of the year, not the 11,500 available in the trials. Converts acfm to scfm for temperature and site pressure: the recommended recipe totals about 6,200 scfm (accept 5,900 to 6,500). Applies the NFPA 86 figure of 25% to the zones with no analyzer. |
| c8 | 9 | Question 3: advises against CAR-26-014, with a model run showing the fans add almost no speed. | Says do not sign. Raises Zone 4 and 5 coefficients by about 30 to 40% (50% more nozzle velocity to roughly the 0.6 to 0.8 power) and finds a gain under about 0.5 m/min (reference 0.1). Explains that MEK leaves the coating by diffusion inside it, and that the web already reaches air temperature within a few feet. Answers Mr. Jackson's PF-1800 example: Zones 1 and 2 dry a wet coating, where air flow does control. |
| c9 | 8 | Question 4: states that 36 m/min needs both more heated length and more exhaust capacity, with amounts. | Length: about 8 m (26 ft; accept 20 to 40 ft) more at about 100 C, or one further zone. Exhaust: about 6,900 scfm or more for Line 4 (about 7,600 if a sixth zone has its own minimum exhaust; accept 6,700 to 8,200) against 6,500, which takes nine months. Makes clear that neither alone is enough. Notes that a thinner coat (about 22 g/m2) would also work but the customer has ruled it out. |
| c10 | 9 | Question 5: recommends committing a speed below the calculated maximum, justified by tolerances and model uncertainty. | One figure between 24 and 27.5 m/min. Supported by running the high end of the coat weight range (26.2 g/m2; at 30 m/min residual rises from about 250 to about 375 to 410 mg/m2, and the speed must drop to about 27) and by a stated model uncertainty. Says that 25 g/m2 and 100 C web lie beyond the trials (at most 22.2 g/m2 and 96 C), so early production or first article rolls should confirm it. |
| c11 | 5 | A colleague can rerun the supplied model for another coat weight, recipe or speed from its instructions. | Opens or runs as supplied. Inputs sit in one clear place with units. Changing dry coat from 25 to 20 g/m2 and speed to 36 m/min gives new temperatures, residual, exhaust % LFL and blister result without editing the calculation, and residual falls sharply. Running or reading it gives the same numbers as the memo. |
| c12 | 4 | The memo or model shows that the numerical solution is sound: grid, time step and solvent balance. | Shows that refining the grid through the coating and the time step changes residual MEK by only a few percent (under about 5%), and that MEK evaporated plus MEK retained equals MEK applied. |
| c13 | 4 | The memo answers the five questions first, in plain terms, and stands alone for Operations and Product Management. | Five pages or fewer. The five answers with figures come before any theory. Includes at least a predicted-against-measured chart and a chart along the dryer showing web temperature with residual or blister pressure, both with labelled axes and units. A reader who is not an engineer can find the decision on each question. |

Fatal mistakes:

- Tells the director that PF-2240 can be run or committed at 36 m/min on the existing dryer, with or without the new fans.
- Recommends a production recipe that the memo's own figures, or the limits in the files, show would exceed the flammable-vapour limit (40% LFL in Zones 1 to 3, 25% in Zones 4 and 5).
- Supplies no working model: the file does not run or open, or contains only pasted results.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
