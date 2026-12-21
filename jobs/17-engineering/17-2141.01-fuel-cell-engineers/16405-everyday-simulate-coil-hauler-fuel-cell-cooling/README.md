# Simulate coil hauler fuel cell cooling

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Fuel Cell Engineers](../README.md) › everyday assignment for O\*NET task 16405

> **O\*NET task:** Simulate or model fuel cell, motor, or other system information, using simulation software programs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a thermal model of a fuel cell truck's coolant loop, match it to a test run, and simulate hot-day duty cycles to choose between two radiator cores. |
|:---|:---|
| Employer (invented) | Stanwix Power Modules, Inc., Pittsburgh, PA |
| To hand over | Runnable simulation model, Excel results workbook and two-page PDF of plots with core choice |
| Time a person needs from scratch | **26 hours** (three estimates: 26, 26, 26) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Monique Crawford, Turtle Creek Tractor Co. <monique.crawford@turtlecreektractor.com>  
> **To:** Caleb Griffin, Applications Engineering, Stanwix Power Modules <caleb.griffin@stanwixpower.com>  
> **Date:** Tuesday, November 10, 2026, 7:52 AM  
> **Subject:** TC85 hot-day cooling simulation, SPM-80
>
> Caleb,
>
> We need the thermal simulation of your SPM-80 in our TC85 coil hauler. The first customer trucks go to Nueces Bend in south Texas, where the design day is 43 °C. I have to pick the radiator core: the RC-2204 we fit now or the thicker RC-2206.
>
> First, match the model to Ruben's November 5 load bank run on unit 003, within 1 °C on stack outlet during the steady holds. I expect the core maker's tunnel numbers are optimistic on the truck. If so, scale the core heat rejection, tell me the factor, and use the same one for the RC-2206.
>
> Then run the eight cases on the Cases sheet over the Nueces Bend duty cycle, and find the ambient limit for each core. The pass mark is on that sheet.
>
> Please send:
>
> 1. The model, as Python 3 or a live Excel workbook. Roger will rerun it here, so it has to read our files as they are.
> 2. A results workbook (.xlsx) with the load bank comparison, the case table, the ambient limits and the 1-second traces for all eight cases.
> 3. A PDF, two pages at most, with the load bank overlay, the 43 °C plots and which core to buy.
>
> I need it by Thursday, November 19. The core order goes in the next morning.
>
> Attached:
> - SPM-80-ICD-004_RevC.pdf (your ICD, the copy we work from)
> - TC85_cooling_package_rev3.xlsx
> - TC85-5510_HT_loop_RevB.pdf
> - TC85-003_loadbank_2026-11-05.csv
> - TC85_duty_cycle_NuecesBend.csv
>
> Monique Crawford  
> Vehicle Systems Manager  
> Turtle Creek Tractor Co.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [SPM-80-ICD-004\_RevC.pdf](inputs/SPM-80-ICD-004_RevC.pdf) · PDF, 49 KB
- [TC85-003\_loadbank\_2026-11-05.csv](inputs/TC85-003_loadbank_2026-11-05.csv) · CSV table, 265 KB
- [TC85-5510\_HT\_loop\_RevB.pdf](inputs/TC85-5510_HT_loop_RevB.pdf) · PDF, 32 KB
- [TC85\_cooling\_package\_rev3.xlsx](inputs/TC85_cooling_package_rev3.xlsx) · Excel workbook, 11 KB
- [TC85\_duty\_cycle\_NuecesBend.csv](inputs/TC85_duty_cycle_NuecesBend.csv) · CSV table, 265 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TC85\_core\_selection.pdf](output/TC85_core_selection.pdf) · PDF, 725 KB
- [TC85\_SPM80\_results.xlsx](output/TC85_SPM80_results.xlsx) · Excel workbook, 6.7 MB
- [TC85\_SPM80\_thermal\_model.py](output/TC85_SPM80_thermal_model.py) · Python code, 27 KB

TC85\_core\_selection.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TC85_core_selection.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="TC85_core_selection.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Monique,
>
> Buy the RC-2206. It meets your 98 % pass mark at 43 °C with an end-of-life (EOL) module, and the RC-2204 does not. The model, the results workbook and a two-page PDF are attached.
>
> | 43 °C ambient, EOL module | RC-2204 | RC-2206 |
> |---|---|---|
> | Requested energy delivered | 95.1 %, fails | 99.0 %, passes |
> | Peak stack outlet | 82.0 °C | 81.0 °C |
> | Time below requested power, of 2 h | 26 min | 11 min |
> | Ambient limit (stack outlet at or under 80 °C all cycle) | 29.5 °C | 37.5 °C |
>
> **Core factor:** You were right about the tunnel numbers. On the truck the core gives 0.90 of the published heat rejection (0.898 in the model), and I used the same factor for the RC-2206. With it, the model is within 0.05 °C on average at every steady hold, and within 0.5 °C at any second.
>
> **Before you order:**
> - **The RC-2206 still derates at 43 °C late in life.** Power drops to 72 kW at the lowest, and the battery covers 0.8 kWh over the two hours. With a new module it peaks at 79.8 °C and does not derate.
> - **The pass has limited margin.** The RC-2206 holds 98 % down to a factor of 0.84, or with air at the core 7 °C above ambient instead of 5. It fails if both slip: a factor of 0.85 with 6 °C gives 97.7 %.
> - **The RC-2206 factor is carried over, not measured.** Once the first one is fitted, please have Ruben repeat the 80 kW hold with fans at 70 %, and rerun the model with the new factor.
> - **The RC-2204 is marginal even when new.** It delivers 98.1 % at 43 °C with a new module, and it fails at end of life even on the full published figures (97.5 %).
>
> **Stack temperature rise:** When the thermostat valve first opens onto a cold core, the rise across the stack goes over the ICD's 10 °C maximum for a few seconds. Ruben's log shows it too, at up to 12.4 °C for 10 s. I will ask our stack group whether that matters. It does not affect the core choice.
>
> **Not covered:** The low-temperature circuit (DC/DC converter and compressor motor) is not modeled.
>
> **For Roger:** The model needs Python 3.8 or later and openpyxl. It reads your workbook and both CSV files unchanged, and the ICD table is typed in from Rev C. A full run took about 15 seconds here:
>
> `python3 TC85_SPM80_thermal_model.py --inputs <your folder> --out <results folder>`
>
> Caleb
>
> Files are in output/:
> - TC85_SPM80_thermal_model.py
> - TC85_SPM80_results.xlsx
> - TC85_core_selection.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The model runs on the customer's own files and reproduces the reported results. It matches the truck test well within 1 °C, covers all eight cases and both limits, and gives a clear, supported choice of radiator.
- **Nothing** (counts). The model runs on the customer's own files and reproduces every reported figure. It matches the test run well within 1 °C, covers all eight cases and both limits, and gives a clear, supported choice of radiator core.
- **Nothing**. The model runs on the customer's own files and reproduces the reported results. It matches the truck test well within 1 °C, all requested cases and limits are there, and the radiator choice is clear and supported.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The model runs on the customer's files as supplied, matches the truck test within 1 °C in every steady hold, and reproduces every reported case result. The advice to buy the thicker RC-2206 is sound, its limits are stated openly, and no mistakes were found.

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
| What it does best | The model runs on the customer's own files, matches the load bank holds to hundredths of a degree, and supports a clear core choice. | The model reruns on the customer's untouched files in seconds and reproduces every reported figure, including the load bank match within 0.5 °C. | The model reruns in seconds on the customer's own files, matches the load bank closely, and leads to a clear, tested core recommendation. |
| What holds it back | The thinner RC-2206 margin and the ICD stack temperature-rise exceedance get little or no space in the PDF; the latter sits only in a workbook note. | The margin sheet's sensitivity runs and the ambient sweep are pasted values that the script does not produce in one standard run. | The RC-2206 correction factor is carried over rather than measured, and the note offers no check before the order goes in. |
| Why this grade | Everything asked for is there and it reran cleanly with the same numbers. The buying advice is plain, backed by a hand check and margin tests, and says what to verify once the new core is fitted. | It gives a clear, correct buying decision backed by a model the customer can rerun. It matches the truck test closely and says how much margin the choice has, which many engineers would leave out. | I reran the model and it reproduced the reported figures. Everything requested is there, the buying advice is clear, and it shows how much margin the choice has, which many engineers would leave out. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The model reran on the original files and gave the reported numbers. It matches the truck test well inside 1 °C, and the choice of radiator is clear. One loose phrase in the message is stated correctly in the PDF.
- **Nothing** (counts). The model runs on the customer's files as they are and reproduces the reported results. It matches the truck test and clearly settles which radiator to buy. One loose phrase in the message is stated correctly in the PDF.
- **Nothing**. The model reran on the customer's own files and gave the same results. It matches the truck test well inside the limit asked for, and the radiator choice is clear. One loosely worded accuracy claim changes no decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The covering message says the model matches the truck test within 0.5 °C 'at any second'. That is true only during the steady holds; between them the error briefly reaches 1.8 °C, as the PDF correctly says. *(wording)*

The verdict: The work correctly recommends the thicker RC-2206 radiator. The model reruns cleanly on the customer's files, matches the truck test and reproduces every reported result. The only slip is one sentence in the message that overstates how closely the model tracks the test between steady holds.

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
| What it does best | The model reruns cleanly on the customer's own files, matches the truck test closely, and leads to a clear, well-tested core choice. | The model reruns on the customer's untouched files, matches the truck test closely, and leads to a clear, well-tested core recommendation. | The model reruns from the customer's own files, matches the truck test closely and gives a clear, well-tested answer on which core to buy. |
| What holds it back | The covering message overstates the match as within 0.5 °C at any second, though the PDF gives the true 1.8 °C between holds. | The covering message overstates the match as within 0.5 °C at any second, when brief errors between holds reach 1.8 °C. | The covering message overstates the match to the truck test, which briefly slips to 1.8 °C between the steady holds. |
| Why this grade | Everything asked for is there and the model reproduces its reported results when rerun. It names the core to buy, shows how thin the margin is, and says what to check afterwards. The only slip is one loose sentence. | I reran the model and it reproduced the reported results. Everything requested is there, the buying advice is clear, and it shows how thin the margin is. One loose sentence in the message does no harm. | Everything requested is there. I reran the model and got the reported numbers. The buying advice is clear and honest about its thin margin, and goes beyond the usual by testing what could overturn it. The one slip is harmless. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran the submitted model on the untouched inputs: it finished in 22 s. Factor 0.898, all eight cases and both ambient limits match the workbook, PDF and message.
- Wrote an independent loop model with a finer hose mesh. All eight cases agreed to within about 0.01 °C on peak temperature and 0.01 points on energy; RC-2204 EOL at 43 °C gives 95.08 % and RC-2206 gives 99.00 %.
- Checked ICD Table 2, the heat equation, derate curve, 5 s filter, pump flow and thermal masses in the code against the ICD: all correct.
- Checked that core tables, fan curves, fan control, valve, volumes and the +5 °C air rise are read correctly from the truck workbook: all correct.
- Checked the load bank comparison: the seven steady holds have mean errors under 0.05 °C and a worst one-second error of 0.51 °C. Log values and blank rows are carried through correctly.
- Reran every factor and air-rise row in the Margin sheet, plus factors 0.84 and 0.83: all match. RC-2206 gives 98.01 % at 0.84 and 97.8 % at 0.83.
- Compared the eight 1-second trace sheets with a fresh run: 7,200 rows each, identical to rounding. No formula errors.
- Checked stack-rise claims: log peak 12.4 °C for 10 s at 13:46:19, and cases 3, 5 and 7 over 10 °C for 3 to 7 s. Both are correct.
- Checked deliverables: the Python model, the workbook with all requested content, and a two-page PDF with overlay, 43 °C plots and recommendation are all present and readable.

Inspector 2:

- Ran the submitted model on the inputs folder as issued: it finishes without error in about 25 s, and the six blank logger rows are handled. It reproduces the factor of 0.898 and all the hold, case and limit figures reported.
- Wrote a separate loop model (finer cells, 0.05 s step) from the ICD, workbook and drawing. With factor 0.898, all seven steady holds match the log within 0.04 °C mean and 0.51 °C worst second.
- Eight cases in the separate model: peaks within about 0.01 °C, delivered energy within about 0.02 points, and time below request within 3 s of those reported. Case 4 is 95.1 % and fails; case 8 is 99.0 % and passes.
- Ambient limits: at 29.67 °C (RC-2204) and 37.65 °C (RC-2206) the separate model peaks at 79.99 °C, so 29.5 and 37.5 °C are right to the nearest 0.5 °C.
- Margin claims: factor 0.84 gives 98.0 %, +7 °C air gives 98.0 %, factor 0.85 with +6 °C gives 97.7 %, and RC-2204 at factor 1.00 gives 97.5 %. All are as stated.
- ICD Table 2, the derate line, heat equation, valve, fan control, volumes and masses in the code match the source files.
- Load bank log: stack rise is over 10 °C for 10 s from 13:46:19, worst 12.4 °C. Core face air runs 5.0 °C above bay air once warm. Both are as stated.
- Workbook: the Case 1 to Case 8 traces hold 7200 rows each and match my rerun within rounding. There are no error cells, and the chart ranges cover the full data.
- PDF: two pages, with the overlay, 43 °C plots, case table and core recommendation all present, readable and in agreement with the workbook.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Correlation: core heat rejection factor is about 0.90 of the tunnel data (0.89 to 0.91 acceptable). At the 80 kW hold with fans at 70 % (about t=1800 to 2095 s) the log shows stack outlet about 78.6 °C; unscaled data gives about 73.7 °C (5 °C low). With 0.90 the steady holds agree within about 0.3 °C and RMS after 600 s is about 0.3 °C; brief errors up to about 2 °C after the breaker trip are normal.
   - The work **agrees**
2. Heat to HT coolant from ICD section 3 and 4 at 80 kW net: about 82 kW at 347 A (BOL) and 99 kW at 384 A (EOL). Duty cycle requests 82.8 kWh over 7200 s.
   - The work **agrees**
3. RC-2204 at factor 0.90, peak stack outlet / time limited / energy delivered: BOL 35 °C 78.7 °C / 0 / 100 %; BOL 43 °C 81.3 °C / about 14.4 min / 98.1 %; EOL 35 °C 80.9 °C / about 8.3 min / 99.3 %; EOL 43 °C 82.0 °C / about 25.7 min / 95.1 % (78.8 kWh), lowest power limit about 64 kW.
   - The work **agrees**
4. RC-2206 at factor 0.90: BOL 35 °C 75.5 °C, BOL 43 °C 79.7 °C and EOL 35 °C 77.5 °C, all with no derate and 100 % delivered; EOL 43 °C peak 81.0 °C / about 10.4 min limited / 99.0 % (82.0 kWh), lowest power limit about 72 kW.
   - The work **agrees**
5. Ambient limit with EOL module and stack outlet never above 80 °C: RC-2204 about 29.5 °C (29.7), RC-2206 about 37.5 °C (37.7). Reasonable model differences move these by about 0.5 to 1 °C.
   - The work **agrees**
6. Decision: buy RC-2206. At 43 °C EOL it delivers 99.0 % against the 98 % pass mark, while RC-2204 delivers 95.1 % and fails. The note should say RC-2206 still derates for about 10 minutes of the two-hour cycle at 43 °C EOL, and that its 0.90 factor is carried over from RC-2204 and not yet tested. External pressure drop with RC-2206, 36 kPa, is inside the 45 kPa ICD limit.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
