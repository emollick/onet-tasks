# Simulate infusion flow set and select length

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Bioengineers and Biomedical Engineers](../README.md) › everyday assignment for O\*NET task 21851

> **O\*NET task:** Develop statistical models or simulations, using statistical or modeling software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a Monte Carlo flow model for a spring-driven infusion set, check it against bench runs, and choose the tube length that meets two flow requirements. |
|:---|:---|
| Employer (invented) | Ahtanum Infusion Systems, Yakima, WA |
| To hand over | Simulation script (Python or R) and Excel results workbook |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 15) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Heather Jenkins <h.jenkins@ahtanuminfusion.com>  
> **To:** Aisha Rose <a.rose@ahtanuminfusion.com>  
> **Cc:** Patrick Webb; Lori Perkins  
> **Date:** Tuesday, January 13, 2026, 8:12 AM  
> **Subject:** FS-26D flow model, need it for Thursday
>
> Aisha,
>
> We need to lock the tube cut length on the FS-26D so Patrick can place the tubing order Friday. Please build the Monte Carlo flow model and tell us which length to release.
>
> Design inputs are in DIS-114 Rev B: requirements, the five candidate lengths, and where each input comes from. The data is all in. Force tests, needle set flow tests and bench runs are Peter's, the tubing log is Leticia's, and the IgG viscosity runs are Roger's.
>
> Do the bench check in section 5 first. Then run all five lengths. For each one I want the peak flow and the 50 mL infusion time (median and the tails that matter), and the percent of infusions that meet DI-07 and DI-08.
>
> For the length you pick, also rank what drives the spread. Lori keeps asking whether we should be spending money on the springs or on tighter tubing, and I'd like to answer her with numbers.
>
> Send me two files:
>
> 1. The model as a script, Python or R, reading the data files as they are. Fix the seed so Roger can rerun it and get your numbers. Comment it enough that he can follow it.
> 2. An Excel workbook with the results: the fitted inputs, the bench check, the five-length comparison, the drivers, and charts of the flow and time distributions. Put the answer on the first sheet, one screen, because I'm putting it up at the design review Thursday at 10.
>
> No separate report. I'll write up the DHF entry from your workbook.
>
> Thanks,  
> Heather
>
> Heather Jenkins  
> Director of Engineering, Ahtanum Infusion Systems, Yakima, WA

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DIS-114\_RevB\_FS-26D\_design\_inputs.pdf](inputs/DIS-114_RevB_FS-26D_design_inputs.pdf) · PDF, 45 KB
- [IgG20\_viscosity\_runs.csv](inputs/IgG20_viscosity_runs.csv) · CSV table, 2 KB
- [ND26\_needle\_set\_flow\_test.csv](inputs/ND26_needle_set_flow_test.csv) · CSV table, 2 KB
- [SI-50\_force\_tests.xlsx](inputs/SI-50_force_tests.xlsx) · Excel workbook, 9 KB
- [TR-0219\_bench\_runs.xlsx](inputs/TR-0219_bench_runs.xlsx) · Excel workbook, 7 KB
- [Tubing\_incoming\_log\_2025.xlsx](inputs/Tubing_incoming_log_2025.xlsx) · Excel workbook, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [FS-26D\_flow\_model.py](output/FS-26D_flow_model.py) · Python code, 51 KB
- [FS-26D\_flow\_model\_results.xlsx](output/FS-26D_flow_model_results.xlsx) · Excel workbook, 43 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Heather,
>
> **Release 24 in.** It is the only one of the five lengths that meets both DI-07 and DI-08. The flow model script and the results workbook are done, with the answer on the first sheet for Thursday.
>
> The bench check passes. Mean error in 50 mL time is -0.6% (limit ±5%), and the worst of the 12 runs is 3.2% off (limit ±10%).
>
> | Cut length | Peak flow, median / 99th percentile (mL/h) | 50 mL time, median / 95th percentile (min) | Meets DI-07 (need 99%) | Meets DI-08 (need 95%) |
> |---|---|---|---|---|
> | 16 in | 62.2 / 80.1 | 51.2 / 61.8 | 60.1% | 100.0% |
> | 20 in | 53.0 / 68.5 | 60.1 / 72.7 | 95.5% | 100.0% |
> | **24 in** | **46.2 / 59.9** | **69.0 / 83.6** | **99.8%** | **98.9%** |
> | 28 in | 40.9 / 53.2 | 77.9 / 94.5 | 100.0% | 89.0% |
> | 32 in | 36.7 / 47.9 | 86.7 / 105.5 | 100.0% | 62.2% |
>
> **For Lori:** 24 in passes without spending on either springs or tubing. If money is spent, put it on tubing.
> - **Tubing:** tube ID causes about 34% of the spread in peak flow, mostly lot to lot. Perfect tubing would cut the 99th percentile peak from 59.9 to 57.0 mL/h.
> - **Springs:** they cause about 4%. Perfect springs would only get that peak to 59.5 mL/h.
> - **Largest single driver:** drug temperature, at about 38%. Neither purchase changes it.
>
> **Before Patrick orders on Friday:** incoming inspection accepts tubing lots with a mean ID from 0.0190 to 0.0210 in. The population passes, but a single lot at either end would not:
> - A lot at 0.0210 in would meet DI-07 in only 96.8% of infusions.
> - A lot at 0.0190 in would meet DI-08 in only 85%.
> - Lots from 0.0194 to 0.0206 in meet both. All 12 accepted 2025 lots fall in that range, though the lowest and highest only just.
>
> **Question for you:** should the order carry a lot-mean limit of ±0.0006 in? I'd ask the extruder. The fitted lot spread suggests it would turn away about 13% of future lots.
>
> **Limits on the result**
> - **Small samples:** we have only 12 tubing lots and 6 drug lots. Allowing for that, 24 in still met both requirements in 93% of reruns; no other length did better than 3%.
> - **Single lots:** the pumps, syringes and needle sets each came from one lot or build, so lot-to-lot variation in those parts isn't in the data. 24 in still passes with spring force shifted ±2 N or needle resistance shifted ±10%.
> - **Back pressure:** this is the advisor's estimate, not a measurement. If every site were at 110 mmHg, DI-08 would drop to 93%.
> - **Bench coverage:** 24 in was not run on the bench. The runs were at 20 and 28 in, and the error was about the same at both.
>
> I left out the two voided test runs, the 40-0240 tubing and rejected lot T25-0497. These and my assumptions are on the Fitted inputs sheet. I also added a Robustness sheet you didn't ask for, which backs up the lot and limits figures above.
>
> Roger can rerun the script with the data files in the same folder; the seed is fixed, and my reruns gave identical numbers.
>
> Files are in output/:
> - FS-26D_flow_model.py
> - FS-26D_flow_model_results.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The script reran and printed the workbook's main results. Bad test rows are correctly excluded, the bench check passes, and 24 inches is clearly supported. The clipped note on a back sheet changes nothing anyone would decide.
- **Nothing** (counts). The script reran on the original data and gave the same numbers. The bench check passes, and 24 inches is clearly the only length meeting both limits. One note's clipped last words change nothing.
- **Nothing**. Rerunning the script reproduced every number in the workbook. The bench check passes, bad test rows are correctly excluded, and 24 inches clearly meets both limits. The one clipped note changes no decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. On the Fitted inputs sheet, the note about single-lot syringes, needle sets and pumps needs two lines but its row is one line high. The closing words, "in spring force", are cut off on screen and in print. *(layout or craft)*

The verdict: The work correctly picks the 24 in tube, passes the bench check, and shows with numbers that tubing matters far more than springs. Rerunning the script reproduces every workbook figure. The only flaw is one background note whose last words are cut off.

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
| What it does best | Gives a correct, reproducible 24 in answer and settles springs versus tubing with numbers, then warns which accepted tubing lots would still fail. | It gives a correct, reproducible answer of 24 in, backed by a passed bench check and a numerical answer on springs versus tubing. | Gives a correct, reproducible 24 in release decision on one screen, and answers springs versus tubing with clear numbers. |
| What holds it back | One assumption note is cut off, and the script's dense workbook-layout code is harder for a colleague to follow than the model itself. | The supporting sheets are dense, and one assumption note on the Fitted inputs sheet is cut off at the end. | The fitted inputs page prints very small and cuts off the end of one assumption note. |
| Why this grade | The script reran and matched the workbook. Bad test rows were correctly excluded, the bench check passes, and the first sheet gives the decision at a glance. The tubing-lot warning goes beyond what most engineers would supply. | The script reruns and gives the workbook's numbers. Bad data rows were excluded correctly, and the first sheet answers both questions. It also warns which tubing lots could fail, which most engineers would not have checked. The only flaw is cosmetic. | The script reruns to the same numbers, bad data rows were properly excluded, and the bench check passes. It also warns that some acceptable tubing lots would fail, which most engineers would not have tested. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The script reruns from the supplied files and gives the same figures. It passes the bench check and clearly supports 24 inches. The springs-or-tubing question is answered with numbers. The one clipped note changes no decision.
- **Nothing** (counts). The script reran on the original data and gave the same main figures. The bench check passes, and 24 inches is clearly the only length meeting both requirements. The clipped note is cosmetic and changes no decision.
- **Nothing**. The script reruns from the original data and gives the same numbers. The bench check passes and 24 inches is clearly supported. The one clipped note hides only its last few words and changes no decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. On the Fitted inputs sheet, the note about syringes, needle sets and pumps each coming from a single lot is cut off. Its row is one line high but the text needs two, so the closing words 'in spring force' are hidden on screen and in print. *(layout or craft)*

The verdict: The work correctly picks the 24 in tube, passes the bench check and answers the springs-or-tubing question with sound numbers. Rerunning the script gives the same results. The only flaw is one assumption note whose last words are cut off.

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
| What it does best | It gives a correct, reproducible length choice and warns that single tubing lots accepted at incoming inspection could still fail the requirements. | It picks the right length, reruns to identical numbers, and warns that single tubing lots inside the incoming limits could still fail. | Gives a reproducible 24 in answer and warns that tubing lots near the incoming acceptance limits would fail on their own. |
| What holds it back | The Fitted inputs sheet is dense with small print, and one assumption note is cut off at the end. | One assumption note on the Fitted inputs sheet is cut off, and that sheet is dense with small text when printed. | One assumption note on the Fitted inputs sheet is cut off, and that sheet prints very small. |
| Why this grade | The model reran to the same numbers, excluded the bad data correctly and passed the bench check. It answers the length and spending questions plainly, and flags a tubing-order risk most engineers would miss. | The model runs, passes its bench check and clearly supports 24 inches. It answers the springs-or-tubing question with numbers and flags a real purchasing risk before Friday's order. Only a trivial cut-off note was found. | The script reran and matched the workbook. Bad test rows were excluded, the bench check passes, and the first sheet answers both the length and spending questions. The tubing-lot warning goes beyond what most engineers would supply. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reran the script with inputs/: all 4,325 workbook cells matched the issued workbook with no differences. It also runs with the data files beside the script and prints the same numbers.
- Wrote an independent 1,000,000-draw model with its own fits and numerical time integration. Every length agreed within about 0.2 points on DI-07 and DI-08 (24 in: 99.84% and 98.84%). 24 in is the only length that passes.
- Checked data exclusions: void SI50-0226 and ND26-116 runs, the 40-0240 lots and rejected lot T25-0497 are correctly dropped. The retest and rerun are kept.
- Checked the fits: needle set resistance uses density 1.153 and is not halved, the tube ID lot and within-lot split is right, and the viscosity slope and lot spread are right.
- Checked the bench check against TR-0219: mean error -0.63%, worst run 3.18% (BV-09). Both are within limits and the workbook formulas trace.
- Checked drivers with squared correlations from my own model: temperature 38%, tube ID 35%, back pressure 8%, spring 4.5%, glide 1.6%, needle 1.2%. These match the reported shares.
- Checked the figures in the message (single-lot limits, about 13% of lots rejected, 93% of redraws, 110 mmHg case) against the script output: all match.
- Looked at the page images and a fresh render of the Fitted inputs and Charts sheets: the limit lines sit at 64 mL/h and 90 min, and the Answer sheet is readable on one page. One assumption note is cut off.

Inspector 2:

- Built an independent Monte Carlo model from inputs/ (100,000 draws per length). It gave 24 in DI-07 99.83% and DI-08 98.81%, against 99.85% and 98.88% submitted. All five lengths agree within sampling noise, and only 24 in meets both requirements.
- Recomputed the fitted inputs: spring curves, glide force 4.10 N / SD 0.70, tube ID 0.02000 in with lot SD 0.000394 and within-lot SD 0.000220, needle k 1.099e14 1/m3, viscosity 14.0 mPa.s at 22.5 °C with slope 3161 K. All match.
- Checked data exclusions: void pump run, void needle run, 40-0240 lots and rejected lot T25-0497 are correctly left out, and the retest and rerun rows are kept.
- Recomputed the 12 bench runs independently: mean error -0.63%, worst run 3.18% (BV-09). Both match and both pass the DIS-114 section 5 limits.
- Ran the submitted script with the data files in the same folder: it finished in about 34 s. The workbook it regenerated matches the submitted one in every cell value.
- Traced the message figures (drivers, what-if cases, single-lot limits, 2025 lots, ±2 N, ±10%, 110 mmHg, 93% of redraws, 13% of lots turned away) to the script output. All agree.
- Checked the model physics and units: Hagen-Poiseuille tube in series with the whole needle set (not halved), gauge back pressure, exact log time integral, and the kPa per mL/h per mPa·s conversion. All are correct.
- Looked at all seven workbook pages: the answer is on the first sheet and the charts are readable and match the tables. One assumption line on Fitted inputs is cut off.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Release the 24 in length. It is the only candidate that meets both DI-07 (at least 99% of infusions with peak flow at or below 64 mL/h) and DI-08 (at least 95% finished within 90 min).
   - The work **agrees**
2. Five-length results, as percent meeting DI-07 / DI-08: 16 in about 60 / 100; 20 in about 95.3 / 99.9+; 24 in about 99.8 / 98.7; 28 in about 99.9+ / 88.7; 32 in about 99.9+ / 62. Bootstrap resampling instead of fitted normals moves these by under about 1 point and does not change the choice. Pressure is (spring force - glide force)/barrel area minus back pressure; resistance is viscosity x (128L/(pi D^4) + K of the needle set); time is the integral of dV/Q over 50 mL.
   - The work **agrees**
3. At 24 in: peak total flow median about 46 mL/h and 99th percentile about 60 mL/h; 50 mL time median about 69 min and 95th percentile about 84 min. For comparison, 20 in has peak P99 about 69 mL/h, and 28 in has time P95 about 95 min.
   - The work **agrees**
4. Bench check passes. Using each run's own pump, needle set, tube dimensions and viscosity, zero back pressure and mean glide force, model error in 50 mL time averages about -0.6% (limit 5%) and the worst run is about -3.2% (limit 10%). Run BV-09 is the worst.
   - The work **agrees**
5. Fitted tube ID from 12 accepted 40-0200 lots (120 pieces): mean 0.02000 in, lot-to-lot SD about 0.00039 in, within-lot SD about 0.00022 in. Rejected lot T25-0497 and the two 40-0240 lots are excluded.
   - The work **agrees**
6. Other fitted inputs: spring force mean falls from 56.6 N at 50 mL to 50.5 N at 0 mL with pump-to-pump SD about 1.15 N, strongly correlated across positions (30 pumps, void row for SI50-0226 excluded); glide force 4.10 N, SD 0.70 N; needle set K = R/viscosity about 1.10e14 per m^3, SD about 0.06e14 (24 sets, void ND26-116 run excluded); drug viscosity about 12.8 mPa.s at 25 C and 14.0 mPa.s at 22.5 C, Arrhenius slope about 3160 K, lot-to-lot SD about 3.9%.
   - The work **agrees**
7. Drivers of spread at 24 in, as approximate share of variance in peak flow and time: tube ID 36% and drug temperature 37% (effectively tied, order may swap), drug lot viscosity 11%, tissue back pressure 8 to 9%, spring force 4 to 5%, and glide force, needle set, barrel ID and cut length each under 2%. If temperature and lot viscosity are combined as one viscosity input, it ranks first at about 48%.
   - The work **agrees**
8. Answer to Lori: spend on tighter tubing ID, not on springs. Tube ID is the largest contributor the company controls, about eight times the spring force contribution, and most of it (about three quarters) is lot-to-lot rather than within-lot.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
