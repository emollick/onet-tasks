# Model the grain-probe slew axis and choose concept

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechatronics Engineers](../README.md) › demanding assignment for O\*NET task 23947

> **O\*NET task:** Create mechanical models to simulate mechatronic design concepts.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build and correlate a runnable model of a truck-probe boom slewing, simulate four design concepts against a specification, and recommend one set of hardware and settings. |
|:---|:---|
| Employer (invented) | Bever-Ellis Manufacturing Co., Cedar Rapids, IA |
| To hand over | Runnable Python model with parameter file, Excel results workbook and PDF memo of up to three pages |
| Time a person needs from scratch | **32 hours** (three estimates: 30, 32, 38) |
| Left for a person after the AI | **50 minutes**, so 97.4% of a person's time is saved (three judges: 43 minutes, 50 minutes, 55 minutes) |
| Judges from other companies say | DeepSeek V4.1 Flash: 75 minutes; Muse Ember: 1 hour 50 minutes |
| Mistakes that matter | **3**, and 3 harmless slips |
| The AI worked for | 43 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Mary Andrews, Engineering Manager  
> **To:** Alan Pruitt  
> **Date:** Monday, May 18, 2026, 7:12 AM  
> **Subject:** EP-40 slew axis: model and recommendation, Wednesday noon
>
> Alan,
>
> The EP-40 slew concepts go to design review Thursday. I will not sit through another argument about boom sway settled by whoever talks loudest. I want a model of the slew axis that we can run, that stands up against what Ngozi measured on the mule in April, and that shows what each concept will do on the production machine.
>
> Everything we have is in the inputs folder. Hand over three things:
>
> 1. **The model.** Python, using only numpy, scipy, matplotlib and openpyxl, because that is what is on the Cell 2 PC. One command regenerates every number and plot you quote. Parameters go in one file, not buried in the code. Liam will run it after you, and he should be able to change a mass or a motion setting without calling you.
>
> 2. **A results workbook (.xlsx).** Model against all four test runs. First slew mode against extension, for each boom and drive. Then pattern P7 move by move for the four concepts exactly as written in Liam's sheet, checked against PS-118 section 4, and the same table for whatever you recommend.
>
> 3. **A memo (PDF), three pages at most including plots,** to me, copy Earl Weaver. Tell me which concepts meet PS-118 and why the others do not. Then give me one recommendation I can freeze: gearbox, boom and motion settings, with the actual numbers Liam will type into the drive. State what you assumed and what you left out, and how far off the model can be before your recommendation changes.
>
> Joyce has a gearbox order waiting on this. She needs a yes or a no in the first paragraph.
>
> The extension axis is frozen, and so is the hole order. Do not bring me an answer that needs either one changed. Where the model and the tests disagree, I want to see by how much. Work in kg, mm, N·m and seconds.
>
> On my desk by noon Wednesday.
>
> Mary

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AN-31\_velocity\_command\_filters.pdf](inputs/AN-31_velocity_command_filters.pdf) · PDF, 3 KB
- [EP40-CN-014\_slew\_concepts.docx](inputs/EP40-CN-014_slew_concepts.docx) · Word document, 37 KB
- [EP40-GA-01\_revB\_general\_arrangement.pdf](inputs/EP40-GA-01_revB_general_arrangement.pdf) · PDF, 43 KB
- [EP40-PB-01\_slew\_parameter\_book\_revC.xlsx](inputs/EP40-PB-01_slew_parameter_book_revC.xlsx) · Excel workbook, 35 KB
- [Marlow\_PG-115\_CX-40\_data.pdf](inputs/Marlow_PG-115_CX-40_data.pdf) · PDF, 3 KB
- [PS-118\_iss3\_sections\_4-5.docx](inputs/PS-118_iss3_sections_4-5.docx) · Word document, 37 KB
- [RE\_CX-40\_gearboxes\_for\_EP-40.eml](inputs/RE_CX-40_gearboxes_for_EP-40.eml) · email, 2 KB
- [T1\_ringdown\_4900\_lockpin.csv](inputs/T1_ringdown_4900_lockpin.csv) · CSV table, 132 KB
- [T2\_ringdown\_4900\_brake.csv](inputs/T2_ringdown_4900_brake.csv) · CSV table, 132 KB
- [T3\_ringdown\_3600\_lockpin.csv](inputs/T3_ringdown_3600_lockpin.csv) · CSV table, 87 KB
- [T4\_slew40deg\_4300.csv](inputs/T4_slew40deg_4300.csv) · CSV table, 145 KB
- [TR-0426\_mule\_slew\_tests.pdf](inputs/TR-0426_mule_slew_tests.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [EP40\_slew\_memo.pdf](output/EP40_slew_memo.pdf) · PDF, 554 KB
- [EP40\_slew\_model/analysis.py](output/EP40_slew_model/analysis.py) · Python code, 20 KB
- [EP40\_slew\_model/params.py](output/EP40_slew_model/params.py) · Python code, 8 KB
- [EP40\_slew\_model/README.txt](output/EP40_slew_model/README.txt) · text, 1 KB
- [EP40\_slew\_model/report.py](output/EP40_slew_model/report.py) · Python code, 29 KB
- [EP40\_slew\_model/run\_all.py](output/EP40_slew_model/run_all.py) · Python code, 5 KB
- [EP40\_slew\_model/slew\_model.py](output/EP40_slew_model/slew_model.py) · Python code, 14 KB
- [EP40\_slew\_model/test\_data/T1\_ringdown\_4900\_lockpin.csv](output/EP40_slew_model/test_data/T1_ringdown_4900_lockpin.csv) · CSV table, 132 KB
- [EP40\_slew\_model/test\_data/T2\_ringdown\_4900\_brake.csv](output/EP40_slew_model/test_data/T2_ringdown_4900_brake.csv) · CSV table, 132 KB
- [EP40\_slew\_model/test\_data/T3\_ringdown\_3600\_lockpin.csv](output/EP40_slew_model/test_data/T3_ringdown_3600_lockpin.csv) · CSV table, 87 KB
- [EP40\_slew\_model/test\_data/T4\_slew40deg\_4300.csv](output/EP40_slew_model/test_data/T4_slew40deg_4300.csv) · CSV table, 145 KB
- [EP40\_slew\_model/tune.py](output/EP40_slew_model/tune.py) · Python code, 5 KB
- [EP40\_slew\_results.xlsx](output/EP40_slew_results.xlsx) · Excel workbook, 377 KB

EP40\_slew\_memo.pdf (the first 2 of 3 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="EP40_slew_memo.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="EP40_slew_memo.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Mary,
>
> **Joyce's answer is no: don't release the CX-40-100 order.** The memo, results workbook and model are ready.
>
> None of the four concepts meets PS-118 section 4 as written:
>
> | | Pattern P7, s (max 75.0) | Gearbox peak, N·m | Also fails on |
> |---|---|---|---|
> | 1. Mule as built | 105.2 | 1,761 of 640 | motor peak torque |
> | 2. CX-40 gearbox | 105.1 | 1,666 of 980 | motor speed, temperature range |
> | 3. 5/16 boom | 103.8 | 1,863 of 640 | motor peak torque |
> | 4. One filter, 347 ms | 83.3 | 1,144 of 640 | none |
> | **Recommended** | **72.9** | **487 of 640** | **none** |
>
> **Recommendation to freeze:** PG-115-70 gearbox, 3/16 boom, and an eight-row motion table with filters set per move. The extension axis and hole order are untouched, and there is no added hardware cost. The numbers Liam types in are on page 2 of the memo.
>
> **Why not the CX-40:** it raises the first slew mode about 7% at hole 2; it does not double it. Marlow rates it from −10 to +40 °C, and PS-118 asks for −23 to +43 °C.
>
> **Model against the tests:** the two first-mode frequencies I did not fit, T3 and T4, came out within 0.4%. Sway after the T4 stop reads about 10% high, which is on the safe side.
>
> **How far off it can be:** the settings hold if the real frequency is up to 22% lower or 40% higher than the model. At 30% lower the motion table changes, but the gearbox and boom do not.
>
> **Main risk:** no test carried more than 48 kg, and the production head is 142 kg. Do one pull-and-release on the first pilot with the real head before it ships. The memo gives the frequencies to expect and accept.
>
> **For Liam:** `python run_all.py` regenerates every number and plot in about three minutes, and all inputs are in `params.py`. If a change makes the settings fail, `python tune.py` searches for new ones.
>
> Questions for you:
> - Do the pilots already have PG-115-70s? If not, Joyce can order three from stock for \$5,190 on a three-week lead.
> - Are you happy with the memo header? I put it as from Alan Pruitt, dated Wednesday, May 20.
>
> Files are in output/:
> - EP40_slew_memo.pdf
> - EP40_slew_results.xlsx
> - EP40_slew_model/

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 50 minutes | 3 | 3 |
| Without it | 30 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. One command reproduced the whole workbook, the model matches the April tests, and the gearbox answer and drive settings are clear. The slightly generous 22% margin is covered by the memo's own check before shipping, set near 20%.
- **Nothing** (the middle answer). It gives a clear no on the gearbox order and settings ready to type in. Rerunning the model reproduced the workbook exactly. The 22 % slip is harmless because the memo's pre-shipping check already stops at about 20 %.
- **Nothing**. The model reruns to identical numbers, matches the April tests and gives a clear gearbox answer with usable settings. The overstated 22 % margin changes little, because the memo's own pilot check already sets its limit near 20 %.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **25 minutes**. Change the memo's no-pause limit to 20 %, state the pauses needed from there to 22 %, and match the pilot acceptance frequencies, the model's pass test and the workbook.
- **30 minutes** (counts). Change the memo's no-pause limit from 22 % to 20 %, saying a pause is needed below that, and match the model's limit check, workbook and pilot acceptance frequency.
- **40 minutes**. Change the memo's no-pause limit from 22 % to 20 % below the model, say a pause is needed beyond that, and correct the model's pass test, workbook and pilot acceptance frequencies to match.

**Confirmed mistakes**

Mistakes that matter:

1. The memo says the motion settings hold until the real machine rings 22 % below the model, with no pause before probing. Beyond about 20 % the boom still sways more than the allowed 6 mm at the stop, so a pause is needed. *(reasoning or advice)*

Slips that would do no harm:

1. A comment in the parameter file says the wear-pad stiffness is found from tests T1 and T3. The code uses T1 only and keeps T3 as a check, as the memo correctly says. *(wording)*

The verdict: The model runs with one command, matches the April tests closely, and supports a clear no on the costly gearbox with settings that meet the specification. Its stated safety margin is slightly too generous: without a pause, the settings hold to about 20 % low, not 22 %.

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
| What it does best | A test-checked model that runs with one command backs a clear "no" on the gearbox order and an exact drive table ready to type in. | It gives a clear no on the gearbox order, backed by a model that runs, matches the tests and yields exact drive settings. | A model that runs from one command and closely predicts tests it was not fitted to, leading to a clear no and drive settings ready to type in. |
| What holds it back | It says no pause is needed down to 22 % low frequency, but beyond about 20 % the boom still sways past 6 mm at the stop. | The memo overstates the no-pause margin: past about 20 % low frequency, sway exceeds 6 mm and a short wait is needed. | The memo overstates the frequency margin: past about 20 % low, sway exceeds 6 mm at the stop and the stated "no dwell" no longer holds. |
| Why this grade | It answers the purchasing question at once, predicts tests it was not fitted to, and gives settings that can be frozen. The one real error slightly overstates a safety margin and leaves the recommendation unchanged. | All three items are delivered, and one command reproduced the headline figures when I ran it. The purchasing answer is clear and the settings can be typed in. The overstated margin matters only at the edge, and a pre-shipment check covers it. | It answers purchasing at once, shows why all four concepts fail, and gives usable settings backed by test data. The overstated margin matters only if the machine rings about 20 % low, which its pre-shipment check should catch. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **43 minutes**. The gearbox answer, recommended settings and test comparison are sound, and the model reruns correctly. But changing a boom mass, which Liam was promised he could do, gives wrong results, and the stated safety margin is slightly too generous.
  - Give the April test machine its own fixed boom masses in the model, so changing a production boom mass no longer gives a wrong frequency; then rerun. (25 minutes)
  - Correct the stated safety margin from 22 % to about 20 % below predicted frequency in the memo, workbook and cover message, and check the pilot acceptance frequencies against it. (15 minutes)
  - Fix the heading the retuning tool prints, so its settings can be pasted into the parameter file without stopping the model. (3 minutes)
- **50 minutes** (counts). The gearbox answer, boom choice and motion settings are sound, and the model reproduces its results. But Liam was promised he could change masses and settings alone, and both routes misbehave; one quoted margin is slightly too generous.
  - Keep the April test machine's boom masses separate from the production ones, so changing a tube or flange mass moves the predicted sway frequency the right way; then rerun. (30 minutes)
  - Correct the stated safety margin from 22 % to about 20 % below predicted frequency in the memo, cover message and workbook, and check the pilot test's acceptance figures against it. (15 minutes)
  - Fix the heading the retuning tool prints, so its settings can be pasted into the parameter file as instructed without stopping the model from running. (5 minutes)
- **55 minutes**. The gearbox answer, recommendation and motion settings are sound and can go to review. But Liam must be able to change masses and retune unaided, and both can mislead or stop him; one safety margin is overstated.
  - Keep the April test machine's boom masses separate from the production ones, so changing a tube or flange mass moves the predicted frequency the right way; then rerun and check. (35 minutes)
  - Correct the memo and covering message: without a pause before probing, the settings tolerate a frequency about 20% low, not 22%; beyond that a wait is needed. (15 minutes)
  - Fix the heading the retuning tool prints, so its new motion settings can be pasted into the parameter file without stopping the model, and test it once. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says the motion settings hold down to 22 % below the predicted boom frequency, with no pause before probing. Without a pause they hold only to about 20 %. At 22 % below, sway exceeds the 6 mm limit at three holes. *(reasoning or advice)*
2. The retuning tool prints a settings block that the instructions say to paste into the parameter file. Pasted as told, it causes a syntax error and the model will not run. The heading should read table=[ instead. *(does not work)*
3. Changing a boom tube or flange mass also changes the April test machine, so the program refits stiffness to hide it. Adding 20 kg to the inner tube raises the predicted frequency to 1.80 Hz; it should fall to about 1.73 Hz. *(does not work)*

Slips that would do no harm:

1. The memo says everything in test T4 was predicted. The rule for gear losses in braking was justified by T4's own braking torque, so that row's 3 % match is not an independent check. *(reasoning or advice)*
2. The memo says the slew finishes before the extension on four moves. The workbook shows three; on move 1 to 2 the slew ends about 2 milliseconds later. *(fact or figure)*
3. A comment in the parameter file says pad stiffness is found from tests T1 and T3. The program uses T1 only, as the memo correctly says. *(wording)*

The verdict: The gearbox answer and recommended settings are sound, and the model reruns to the same numbers and matches the tests closely. But the safety margin is overstated, and two steps Liam would use, retuning and changing a tube mass, fail or mislead.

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
| What it does best | It gives a clear no on the gearbox order, backed by a test-checked model and eight exact drive settings that pass the specification. | A model matching the untuned test frequencies within 0.4% backs a clear no on the gearbox order and ready-to-type drive settings that pass. | It gives a clear no on the gearbox order and a checked, ready-to-type motion table that meets the specification with existing hardware. |
| What holds it back | Changing a boom tube or flange mass silently refits the stiffness and gives wrong frequencies, and the retuning tool's pasted output breaks the parameter file. | Liam will hit trouble reusing the model: pasted retuning output breaks the parameter file, and changing a boom tube mass gives a wrong frequency. | The model misleads if a boom tube mass is changed, and the retuning tool's pasted output breaks it, so Liam would need help. |
| Why this grade | The main answer is right, usable and well proven, and one command reproduced the headline results. The slightly overstated margin and two model-editing faults need fixing but do not change the gearbox, boom or motion settings. | It answers the purchasing question at once, explains each concept's failure and gives settings that meet the specification. I ran the model and it reproduced the headline results. The faults affect later changes and a slightly overstated margin, not the decision. | The decision, settings and test comparison are sound, and one command reran the model with the same results. The retuning and tube-mass faults need fixing and the margin is slightly overstated, but the recommendation stands. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran run\_all.py on a clean copy: finished in 2.5 min; all five pattern times and lists of failed clauses match the memo and workbook
- Checked hole geometry, extension readings, extension move times, target angles and encoder counts, gear ratio and the CX-40 speed of 3,398 rpm: correct
- Checked tube sections, column twist stiffness, gearhead stiffness at the slew axis, added tube mass for the 5/16 boom and the prices against inputs: correct
- Compared the limits used with PS-118, AN-31 and the Marlow sheet, including the CX-40 temperature and speed failures: correct
- Swept the frequency error from -24 % to +40 % in 2 % steps with the recommended table: the pattern total stays under 75 s down to -22 %, but sway at commanded stop exceeds 6 mm from about -20.4 %
- Ran tune.py with no options, with the README example and with the fallback options: all find rows, and the default run reproduces the recommended table
- Pasted the tune.py output into params.py as the README says: run\_all.py stops with a SyntaxError
- Made the head 80 kg heavier in params.py: runs through and reports the gearbox failure correctly
- Changed the tube and flange masses in params.py: the model refits the pads to the mule tests and the predicted frequency moves the wrong way
- Looked at the three memo pages and most of the workbook page images: readable, and they match the numbers

Inspector 2:

- Ran run\_all.py from a clean copy (2.5 min, no errors): every workbook cell reproduced, 0 differences
- Read the beam, pad, root-spring, filter, Coriolis and torque code against GA-01, PB-01, Marlow and PS-118: inputs and equations correct
- Checked pattern geometry, extension times, 452.94 motor ratio, target counts, rpm/acceleration conversions and the 72.9 s total: correct
- Checked concept definitions, wind, slope and friction loads, T2B, motor limits, temperature range, 81 kg tube mass and costs (\$5,190 and \$9,420): correct
- Compared memo table and text with the workbook: figures agree apart from the items listed
- Ran tune.py at default, -25 % and -30 %: default returns the recommended table; both low-frequency searches find passing tables
- Changed a head mass, a motion row and the gearbox in params.py: the model ran and flagged failures properly
- Re-ran the recommended table at frequency errors from -19 % to -25 %, looking at sway at commanded stop: goes outside 6 mm just below -20 %
- Ran slew friction at 1,000 N·m: gearbox 635 N·m, still passes as the memo says
- Looked at all memo pages and workbook page images: readable, plots match the data

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): 75 minutes**. Nominal results and the recommendation are sound and reproducible, but the mass-change calibration and documented tuner are broken, and the memo overstates the frequency and T4 validation margins; the move-count and pad-comment slips are harmless.
  - Fix the mass calibration bug: changing a production tube or flange mass currently refits the April test stiffness; it should not. Check +20 kg inner tube gives about 1.73 Hz. (30 minutes)
  - Fix the tuner's printed settings block: it uses "table": [ which gives a syntax error when pasted into the parameter file; print table=[ instead. (10 minutes)
  - Correct memo and message: settings hold without a pause only to 20% below predicted frequency, with short pauses to 22%; at 22% three holes exceed 6 mm. (20 minutes)
  - Relabel the T4 braking-torque comparison as used to set the loss rule, not an independent prediction; correct the 'all T4 predicted' wording in memo, plot and workbook. (15 minutes)
- **Muse Ember (Meta): 1 hour 50 minutes**. The gearbox, boom and motion recommendation is sound and the four concepts fail by large margins, but Liam's documented retuning and mass-change use is broken and two memo claims overstate the evidence before it can be relied on.
  - Fix tune.py so the printed block uses table=[ and a pasted block runs in params.py without a syntax error, then test it end to end. (15 minutes)
  - Stop tube and flange mass changes refitting the April test calibration, so adding mass lowers the predicted frequency to about 1.73 Hz instead of raising it to 1.80 Hz. (60 minutes)
  - Correct the memo and message to say the settings hold with no pause only to about 20 percent below the predicted frequency, not 22 percent, where sway exceeds 6 mm at three holes. (20 minutes)
  - Relabel the T4 braking-torque row in the memo and workbook as the fitted gear-loss rule, not an independent prediction, leaving the other T4 checks as predictions. (15 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. REFERENCE MODEL. First bending and twisting mode of the stepped boom (outer tube fixed at the slew axis, inner tube on two sideways-flexible pad sets), in series with column twist and drive flexibility. The motor follows the command exactly. Head, flange, tube masses and platform inertia are included, and so is the sideways (Coriolis) force from extending while slewing. It was checked against a separate finite-element beam model: frequencies agree within about 1 %. Steel E 200 GPa, G 77 to 79 GPa.
   - The work **agrees**
2. TEST DATA. T1 2.88 Hz, T2 2.58 Hz, T3 5.28 Hz, T4 3.40 Hz after the stop. Damping ratio about 2.9 % at 55 mm, 1.8 to 1.9 % from 40 to 20 mm, 1.4 % from 20 to 10 mm, 1.15 % from 10 to 5 mm, 1.0 % below 5 mm. Fitted values: pad stiffness about 5e6 N/m per pad set sideways; column twist stiffness about 3.0e6 N·m/rad (calculated from the pipe); total drive flexibility 3.5e-7 rad/(N·m), of which the PG-115 gearbox is 2.9e-7 and the rest about 0.6e-7. The fitted pad value depends on modelling choices and is not marked; the frequencies are.
   - The work **agrees**
3. FREQUENCY WITH PRODUCTION HEAD, motor holding, at readings 2700 / 3700 / 4200 / 4900 mm (Hz):<br>PG-115, 3/16 boom: 3.99 / 2.74 / 2.29 / 1.67<br>CX-40, 3/16 boom: 4.50 / 3.02 / 2.49 / 1.77<br>PG-115, 5/16 boom: 4.05 / 2.86 / 2.41 / 1.75<br>Lock pin in (wrong for a running machine): 4.93 / 3.24 / 2.64 / 1.85<br>At the far holes 2 and 6 the probe radius is 5.02 m and the reading 4825 mm: 1.76 Hz, period 0.569 s.
   - The work **agrees**
4. CONCEPTS AS WRITTEN (pattern time includes 7 x 7.0 = 49 s of probing, so moves and waiting must fit in 26.0 s):<br>Concept 1: 104.4 s (moves 21.3, waiting 34.2); largest swing at a stop 45 mm; gearbox peak 2120 N·m; motor peak 32 N·m.<br>Concept 2: 103.9 s (21.8, 33.1); 43 mm; 1920 N·m against 980; motor 23 N·m; speed capped at 0.486 rad/s because 0.55 needs 3400 rpm.<br>Concept 3: 103.0 s (21.3, 32.7); 52 mm; 2220 N·m; motor 34 N·m.<br>Concept 4: 83.1 s (21.8, 12.3); 15 mm; 1330 N·m against 640; motor 20 N·m.<br>Totals for moves and waiting may differ from the sum by 0.1 s through rounding. RMS motor torque is below 6.8 N·m in every case (3 to 5 N·m).<br>Waiting time in Concept 1 for moves 1 to 7: 4.8, 2.5, 7.7, 0.6, 1.2, 12.2, 5.1 s. In Concept 4: 0, 0, 3.6, 0, 0, 6.4, 2.3 s. Single-move waits are sensitive to small frequency differences, so mark the totals and not each wait.<br>With constant damping: at 1 % Concepts 1 to 3 take about 122 s and Concept 4 88 s; at 1.5 % about 102 and 81 s; at 2 % about 92 and 78 s; at 3 % about 82 and 74 s (a false pass for Concept 4).<br>Lower acceleration does not rescue the unfiltered trapezoid: from 0.2 to 0.9 rad/s² Concept 1 never gets below about 87 s. Nor does it rescue the fixed 347 ms filter, whose best is about 75.4 s near 0.28 rad/s², with swing right at 6 mm, and which gets much worse if the frequency is 5 % low.<br>Loads at the ring at full reach: wind about 620, slope about 140, friction 90 N·m. Gearbox torque = ring torque / (6.47 x 0.95). Leaving out the 0.95 is acceptable.
   - The work **differs, and the work is right**: Times agree within 1.2 s. Torques follow 4.4's literal wording; hand check gives 909 N·m wind, not 620.
5. RECOMMENDATION. PG-115-70, 3/16 boom, 0.55 rad/s, acceleration and deceleration 0.50 rad/s², filters per move (F1 for destination, F2 for start; order does not matter), ms:<br>Move 1 (park to 1): 369, 250. Move 2: 569, 369. Move 3: 436, 569. Move 4: 255, 436. Move 5: 436, 255. Move 6: 569, 436. Move 7: 369, 569. Move 8 (to park): 250, 369.<br>In the drive's units that is about 2380 rpm and 36 rev/s² at the motor. Result: 74.3 s, no waiting, largest swing 1.7 mm, gearbox peak about 600 N·m, motor peak 9 N·m, RMS 2.7 N·m. With the real frequency 10 % lower: 74.3 s, 3.3 mm, 620 N·m. With it 10 % higher: 74.3 s, 0.8 mm, 580 N·m.<br>Same filters at other accelerations: 0.9 gives 72.5 s and 840 N·m (fails T2B); 0.7, 73.2 s and 740; 0.6, 73.7 s and 675 (fails); 0.55, 74.0 s and 638 (just passes); 0.45, 74.7 s and 556; 0.40, 75.2 s (fails time).
   - The work **differs, and the work is right**: Same hardware, different valid motion table: 72.9 s, 2.9 mm sway, 487 N·m, all limits met on rerun.
6. PASSING ALTERNATIVES. (a) One fixed filter of about 550 to 570 ms with acceleration 0.35 to 0.40 rad/s²: 74.2 to 74.9 s, gearbox 490 to 555 N·m, but largest swing 4 to 5.7 mm against 6 mm, and it can run over 75 s if the frequency is 10 % low. Full marks on c10 only if this thin margin is stated. (b) Acceleration ramps matched to the period at the start and deceleration ramps matched to the period at the destination, or slower slews on moves where extension takes longer, if the worker's own table shows all limits met and the frequencies satisfy c3. (c) CX-40 or 5/16 boom with the corrected filters can also meet the limits (the 5/16 boom needs slightly under 0.5 rad/s²), but gains under 2 s. The CX-40 costs \$3,140 more per machine, takes 14 weeks and is rated only to -10 °C, against the specified -10 °F (-23 °C). It is not the right recommendation.
   - The work **agrees**
7. OTHER POINTS A STRONG MEMO MAY MAKE. Gear and mesh lash is under about ±1 mm at the probe, so low lash is not a reason to buy the CX-40. Steady wind and slope offset is about 7 mm, inside the ±25 mm of PS-118 4.6. Cold-weather friction and pad stiffness are untested. The head itself is treated as rigid. A ring-down with the real head and the brake on should confirm the filter times before release.
   - The work **differs, and the work is right**: Same points made, but steady offset is 9 mm before lash, using the correct wind load, not 7 mm.

</details>

<details>
<summary>Complications built into the files</summary>

- T1 and T3 were run with the lock pin in, which bypasses the gearbox (test report, parameter book Drive sheet). The running machine behaves like T2, brake on, because the servo holds only the motor shaft. T4 confirms this at 3.40 Hz. A professional uses T1 and T3 for the boom, T2 for the drive, and T4 as a check.
- All tests used 48 kg plates at 50 mm from the flange. The production head is 142 kg at 200 mm (parameter book, drawing). Frequency must be predicted again with the head and the mass of the boom itself. Concept 4's 347 ms carries over both errors.
- Plain beam theory misses T1 by about 17 %. The flexibility is in the wear pads, for which the parameter book holds no data. T3 at short reach is the evidence: it is hardly affected by the pads, so softening the tubes to match T1 gives the wrong answer at other reaches.
- The vendor's statement that frequency doubles is true only if the gearbox were the only spring (email, data sheet). The gearbox is less than one fifth of the total flexibility at full reach, so the gain is about 6 %.
- Damping falls from about 3 % at large swing to about 1 % near the 6 mm limit. A value taken from the first few cycles makes settling look about twice as fast, and can make Concept 4 appear to pass at 74 s.
- Time, sway and gearbox torque pull against each other. Correct filters at the requested 0.90 rad/s² meet time and sway but reach about 840 N·m against T2B of 640 N·m once wind, slope and friction are added. Cutting acceleration to about 0.5 costs under 2 s, because extension governs many moves and the settling wait has gone. Below about 0.42 the pattern runs over 75 s.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Does one boom model, with added pad flexibility, match both lock-pin tests T1 and T3? | Reports measured T1 about 2.88 Hz and T3 about 5.28 Hz. Shows that plain beam theory is too stiff at full reach (about 3.4 Hz with no pad flexibility), adds flexibility at the wear pads or telescope joint, and the same parameters then give both T1 and T3 within 3 %. |
| c2 | 7 | Is drive flexibility worked out from T2 against T1, and split into gearbox and everything else? | From T2 (2.58 Hz) against T1 (2.88 Hz) gets total drive flexibility near 3.5e-7 rad per N·m at the slew axis (stiffness about 2.9e6 N·m/rad; accept 2.4e6 to 3.4e6). Refers the gearbox figure through the ring ratio squared ((110/17)² = 41.9, giving 3.45e6 N·m/rad) and keeps a separate remainder of roughly 10 to 25 % for pinion, shaft and bracket that a new gearbox does not remove. |
| c3 | 9 | Is the first slew frequency right for the production head with the motor holding? | Concept 1 with the 142 kg head at 200 mm beyond the flange: 1.60 to 1.75 Hz at 4900 mm reading (reference 1.67), and 3.7 to 4.3 Hz at 2700 mm (reference 4.0). A curve or table covers the reaches between (about 2.7 Hz at 3700, 2.3 Hz at 4200). |
| c4 | 7 | Does the work reject the claims that a stiffer gearbox or thicker boom cures the sway? | States with numbers that the CX-40 raises the full-reach frequency only about 4 to 9 % (reference 1.67 to 1.78 Hz), not double as the vendor says, because boom, pads and column supply most of the flexibility. Also shows the 5/16 boom gains only about 3 to 7 % (reference 1.75 Hz) since it adds mass as well. |
| c5 | 7 | Does the model use damping that falls as the swing gets smaller? | Finds from the ring-downs that damping is about 3 % of critical at 50 to 60 mm swing and about 1 to 1.4 % at 5 to 20 mm. Uses an amplitude-dependent law, or a low-swing value of about 1.1 to 1.9 % justified by the 6 mm limit. |
| c6 | 6 | Is powered run T4 used as an independent check, with the error shown? | Predicts T4 without refitting. Ringing after the stop is about 3.40 Hz and 4 to 5.5 mm at the flange. Compares both figures with the model, and notes that a holding servo acts like the locked brake and not like the lock pin (which would give about 4.0 Hz). |
| c7 | 10 | Does it find that none of the four concepts passes, with credible pattern times? | All four fail the 75.0 s limit. Reference times are Concept 1 104 s, Concept 2 104 s, Concept 3 103 s, Concept 4 83 s. Accept 88 to 125 s for Concepts 1 to 3, with no more than about 8 s between them, and 77 to 90 s for Concept 4. A move-by-move table shows the excess is waiting for sway to die down, worst at holes 3 and 6. |
| c8 | 7 | Is the fault in Concept 4's 347 ms filter correctly explained? | Says 347 ms came from a test with the platform pinned and 48 kg of plates. On the production machine one period is about 570 ms at the far holes (accept 530 to 620), and it varies with reach down to about 250 ms, so one fixed 347 ms value misses. Names at least two of the three causes: pinned drive, lighter mass, change with reach. |
| c9 | 8 | Are peak gearbox torques taken from the flexible model, with wind, slope and friction added? | Peak gearbox output torque is far over T2B for all four as written. Reference: Concept 1 about 2100, Concept 2 about 1900 (limit 980), Concept 3 about 2200, Concept 4 about 1330 N·m (limit 640 for the PG-115). Accept ±25 %. Wind is about 620, slope about 140 and friction 90 N·m at the ring at full reach. Notes that Concepts 1 and 3 also exceed the 22 N·m motor peak. |
| c10 | 12 | Would the recommended motion settings really meet time, sway and gearbox limits together? | Gives a setting for every move. Best answer: PG-115, 3/16 boom, F1 and F2 set per move to the periods at the destination and start reach (table in answers, ±10 %), with acceleration cut to 0.42 to 0.55 rad/s². Result about 74 to 75 s, sway under about 3 mm at every stop, gearbox peak 530 to 640 N·m. Other settings score full if they match the passing alternatives in answers and all three limits are shown met. |
| c11 | 6 | Does it show by simulation how wrong the model can be before the recommendation fails? | Reruns the recommended settings, unchanged, with frequency or stiffness and mass shifted both ways by a stated amount (at least ±5 % in frequency) and reports time, sway and torque. Names the first limit to be reached. Reference: at ±10 % frequency sway stays under 4 mm and time is unchanged, so gearbox torque (about 620 N·m at −10 %) or the 75 s limit governs. |
| c12 | 4 | Is Concept 2's slew speed limited by the motor's 3000 rpm? | Notes that the 100:1 gearbox makes 0.55 rad/s need about 3400 rpm, over the 3000 rpm limit. Caps Concept 2 at about 0.486 rad/s or declares it unable to run as written. |
| c13 | 3 | Does the first paragraph of the memo give Joyce a clear, reasoned no? | First paragraph says not to place the CX-40 order and names what to buy or build instead (PG-115-70, 3/16 boom). |
| c14 | 6 | Does a fresh run of the model reproduce the quoted numbers and respond to changed parameters? | One command runs without error from the supplied files and its output matches the memo and workbook. Changing the head mass in the parameter file changes the results without code edits. A numerical check is included, such as time-step halving or comparison with a hand formula. |

Fatal mistakes:

- Tells Purchasing to place the CX-40 order as the cure for the sway.
- Recommends any of the four concepts exactly as written as meeting PS-118.
- Supplies no working simulation, so the numbers cannot be reproduced.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
