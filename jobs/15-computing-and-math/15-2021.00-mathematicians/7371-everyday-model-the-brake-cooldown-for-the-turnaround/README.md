# Model the brake cooldown for the turnaround simulator

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Mathematicians](../README.md) › everyday assignment for O\*NET task 7371

> **O\*NET task:** Develop mathematical or statistical models of phenomena to be used for analysis or for computational simulation.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build and validate a small thermal model of an aircraft brake from dynamometer tests, then use it to produce a cooling chart for airline dispatch. |
|:---|:---|
| Employer (invented) | Stillwater Wheel & Brake, Dayton, OH |
| To hand over | Python module, Excel cooling chart and Word model note |
| Time a person needs from scratch | **24 hours** (three estimates: 23, 24, 26) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 48 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#sw-2270-thermal**, Stillwater Wheel & Brake, Dayton  
> Tuesday, June 9, 2026
>
> **Doris Howard** 8:42 AM  
> @George Tanaka the SW-2270 is yours. We need the brake cooldown model: heat pack and wheel temperature after a stop, fan on or off, fitted to Duane's dyno runs.
>
> **Duane Harper** 8:47 AM  
> Files are in the folder. 12 runs, one log, one run sheet. Remarks column has the thermocouple and logger problems. R04, R09 and R12 are the held-out ones.
>
> **Piotr Anderson** 8:51 AM  
> It goes straight into the turnaround simulator, so please stick to the MS-014 interface. File name `sw2270_thermal.py`. I'll be calling it with back-to-back stops.
>
> **Doris Howard** 8:55 AM  
> Three things, please:
> 1. `sw2270_thermal.py`
> 2. Cooling chart, `.xlsx`
> 3. Model note, `.docx`
>
> Chart grid: 10, 14, 18, 22, 26 and 30 MJ, at 0, 15, 30 and 40 °C outside, fan off and fan on. 48 cases.
>
> Daniel Nakamura in Product Support turns the chart into a page for the airline's dispatchers, so make it something he can read without asking you.
>
> Masses, carbon specific heat and the limits are on the data sheet. MS-014 has the acceptance numbers and what goes in the note.
>
> **George Tanaka** 8:58 AM  
> Got it. When?
>
> **Doris Howard** 8:59 AM  
> Thursday end of day. Piotr loads it Friday morning.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [MS-014\_thermal\_model\_requirements.docx](inputs/MS-014_thermal_model_requirements.docx) · Word document, 38 KB
- [SW-2270\_dyno\_log.csv](inputs/SW-2270_dyno_log.csv) · CSV table, 128 KB
- [SW-2270\_run\_sheet.xlsx](inputs/SW-2270_run_sheet.xlsx) · Excel workbook, 8 KB
- [SW-2270\_thermal\_data\_sheet.pdf](inputs/SW-2270_thermal_data_sheet.pdf) · PDF, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SW-2270\_cooling\_chart.xlsx](output/SW-2270_cooling_chart.xlsx) · Excel workbook, 12 KB
- [SW-2270\_model\_note.docx](output/SW-2270_model_note.docx) · Word document, 681 KB
- [sw2270\_thermal.py](output/sw2270_thermal.py) · Python code, 12 KB

SW-2270\_model\_note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="SW-2270_model_note.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="SW-2270_model_note.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> The SW-2270 cooldown model, the cooling chart and the model note are finished. All three held-out runs pass all four MS-014 limits. I fitted only the nine calibration runs and settled the model form before scoring the held-out ones.
>
> | Held-out run | Pack RMS error (limit 8 °C) | Wheel RMS error (limit 3 °C) | Peak wheel error (limit ±4 °C) | Time to 250 °C error (limit ±4 min) |
> |---|---|---|---|---|
> | R04, fan on | 5.3 | 1.9 | +0.8 | +1.1 |
> | R09, fan off | 1.1 | 0.6 | 0.0 | +0.1 |
> | R12, two stops | 3.1 | 1.8 | +1.9 | +1.4 |
>
> **Chart (Doris, Daniel)**
> - **Wheel caution:** two cases reach 150 °C, both 30 MJ with the fan off. They peak at 153 °C at 30 °C outside and 162 °C at 40 °C.
> - **Outside the tested range:** 28 of the 48 cases, shaded gray or marked ▲. This includes every case at 0 and 15 °C, because no run was colder than 20 °C.
> - **Cold, new brakes only:** in R12, a 14 MJ stop on a warm brake took 67 minutes to reach 250 °C, against about 46 from cold. A worn pack also heats the wheel more. Both warnings are in the workbook and should carry over to the dispatchers' page.
>
> **Simulator (Piotr)**
> - **Back-to-back stops:** put them all in one call. The model tracks a third temperature, the torque tube and piston housing, which the interface doesn't return. Restarting from the returned temperatures shifted the next cooldown by up to 2.2 minutes in my trials.
> - **Fuse plugs:** the module doesn't model plug release at 177 °C, so the simulator should check for it. Two 22 MJ stops 45 minutes apart at 30 °C with the fan off go past it.
> - **Python version:** I ran the module on Python 3.13 and only checked its syntax for 3.11. Run it once on the simulator host before loading.
>
> **Assumptions to check**
> - **Wheel surface:** I used textbook values for emissivity (0.80) and natural convection.
> - **Carbon specific heat:** I extended the data sheet table above 1000 °C. No chart case gets that hot.
> - **Fan cooling of the torque tube and housing:** this is the weakest fitted value, because nothing measured their temperature. One thermocouple on the torque tube in the next test series would fix that.
>
> The model note has no author name; please add one.
>
> Files are in output/:
> - sw2270_thermal.py
> - SW-2270_cooling_chart.xlsx
> - SW-2270_model_note.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | 30 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I re-ran the model: all 48 chart cases match and the three check tests pass comfortably. The confirmed slips are side remarks in the explanation; none changes the chart, the program or how anyone would use them.
- **Nothing** (the middle answer). I reran the model: all 48 chart cases match, the three check tests pass comfortably, and it follows the required interface. The faults are side remarks in the note that change no chart number or decision.
- **Nothing**. The program runs as specified, passes every accuracy limit on the three check tests, and reproduces all 48 chart cases. The known slips are side remarks in the explanation; none changes the chart, program or cautions.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **30 minutes**. Recheck R12's error phase by phase, then rewrite the section 5 explanation: fan variation may fit R04, but R12 points to slightly overstated heat from each stop.
- **30 minutes** (counts). Check R12's error before, during and after the fan period, then rewrite the Section 5 explanation so fan variation no longer covers R12 and its likelier or unresolved cause is stated.
- **40 minutes**. Check R12's error phase by phase, test other causes such as about 1% less brake heat, then rewrite section 5 so fan variation is not blamed for R12.

**Confirmed mistakes**

Mistakes that matter:

1. The note blames the model's warm bias in the two-stop test R12 on varying fan cooling. The error is there before the fan starts, shrinks while it runs and returns once it is off, so something else causes it. *(reasoning or advice)*

Slips that would do no harm:

1. The note says the 26 and 30 MJ cases at 30 and 40 °C sit inside every tested range. With the fan off, 30 MJ does not, as its own list says. It also omits 22 MJ with the fan on, never tested hot. *(fact or figure)*
2. The note and workbook say a 14.11 MJ stop from cold takes about 46 minutes to cool. The model gives 45.3, so 45; the 67 minutes beside it was rounded to nearest. The point about warm brakes still holds. *(fact or figure)*

The verdict: The model runs as specified, passes every acceptance limit on the three check runs, and all 48 chart cases reproduce. The faults are in the note: it wrongly blames the fan for one test's warm bias, and has two small slips in wording and rounding.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | The module runs to the required interface, passes every held-out limit comfortably, and reproduces all 48 chart values exactly. | The module runs to specification, passes every held-out limit comfortably, and reproduces all 48 chart values exactly. | The model passes every acceptance limit on the held-out tests, and all 48 chart values reproduce exactly from the delivered code. |
| What holds it back | The note blames the two-stop test's warm error on fan variation, though the error appears before the fan starts and after it stops. | The note blames fan variation for the model's warm bias in the two-stop test, which its own residual plot contradicts. | The note blames fan variation for the warm bias in the two-stop test, though the error appears before the fan starts and after it stops. |
| Why this grade | I re-ran the model: it passes the acceptance tests and every chart figure checks out. The chart is easy to read and its limits are stated. The one wrong explanation changes no number anyone will use. | The model works, meets every accuracy limit and can be loaded as is. The chart is correct and readable, with honest warnings. One wrong explanation of a small error changes no result anyone will use. | The code, chart and note can all be used as delivered. I re-ran the model: its test errors and all 48 chart values match. One wrong explanation of a small bias changes no result. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I reran the model: all three check tests pass every limit, and all 48 chart values match what it calculates. The chart is readable without help, and the note covers everything required, including where results are less certain.
- **Nothing** (counts). Rerunning the model reproduced all 48 chart values and the three check-run results, all inside the required limits. The chart is readable, the note covers what was asked, and the limits of use are stated plainly.
- **Nothing**. I re-ran the model: it meets every accuracy limit on the three check tests, and all 48 chart values match it. The chart is readable, the note is complete, and the limits of use are stated openly.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The model passes every acceptance limit on the three test runs kept back for checking, and all 48 chart cases match what the module calculates. The note is honest about uncertainty and untested conditions. No real mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | A carefully justified three-body model passes every acceptance limit on the held-out tests, with honest uncertainty intervals and clear limits of use. | The model passes every acceptance limit on the held-out tests, and all 48 chart values reproduce exactly from the delivered code. | The model passes every acceptance limit on the three held-out runs, and all 48 chart values reproduce exactly from the delivered module. |
| What holds it back | The module was run only on Python 3.13, not the required 3.11, and the calibration plots are small and cramped. | The module was only syntax-checked for Python 3.11, and the dense note leaves a small systematic warm bias in fan runs. | The simulator must put all stops in one call, because the hidden third temperature is lost on restart; the note is also dense. |
| Why this grade | The code, chart and note all follow the company standard and the model passes every check. The dispatcher chart reads easily, and the warnings about warm brakes, worn carbon and untested conditions go beyond usual practice. | I reran the code: the held-out results and the whole chart check out. It also justifies the model form, gives honest uncertainty ranges and warns dispatch and simulator users about real traps, which most professionals would cover less fully. | I reran the code: test errors match the claims and every chart number checks. The uncertainty work is honest, untested cases are marked, and the warnings to dispatchers and the simulator team go beyond what most professionals would supply. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Acceptance table: re-scored R04, R09 and R12 from the raw log. Pack and wheel RMS, peak error and time to 250 °C all match Table 1 and the message, and all pass.
- Fit: independent least-squares refit on the nine calibration runs gave the same 10 parameters and the same 5,639 readings.
- 95 % intervals: my delete-one-run jackknife reproduced every interval in Table 3, the 3.82 W/K total, the 6 to 18 times ratio and the chart uncertainty of 1.6 min and 2.6 °C.
- Table 2: refitted all seven model forms with leave-one-run-out. RMS and worst-case figures agree, apart from differences of 0.1 to 0.3 min from how the crossing time is read.
- Cooling chart: recomputed all 48 cases at 1 s spacing. Every minute value, wheel peak and time of peak matches, and rounding up is correct.
- Chart marking: the 150 °C caution marks, the gray shading and the count of 28 cases outside the tested range are consistent across the sheets, the note and the message.
- Module interface: numpy only, no file reads, parameters in one dictionary. A three-hour case takes about 4 ms.
- Output spacing: 1, 10, 30 and 120 s spacings agree to 0.0 °C. A 0.5 s internal step moves results by less than 0.01 °C.
- Edge cases: empty stops, stop after the end time, fan off at infinity, overlapping fan intervals, sub-zero temperatures, a single output time and a 24 h day with 16 stops all gave sensible results.
- Back-to-back claims: restart shift of 4.4 °C and 2.2 min at 20 min, under 1 °C and 0.4 min at 45 min, and 4.5 °C after six hourly 16 MJ stops are all reproduced.
- Other note claims: two 18 MJ stops give 170 °C, two 22 MJ stops pass 177 °C, worn pack gives 161 and 169 °C, and recovered energy is 98 to 101 %. All confirmed.
- Inputs: masses, specific heat table, limits, run sheet values, fan times, blank R03 readings and the R07 thermocouple failure are handled as the files say.
- Page images of the note and workbook: all legible, figures match the data, and the note is 5 pages with every MS-014 section 6 item present.

Inspector 2:

- Held-out scores for R04, R09 and R12, recomputed from the log with the module: every figure in Table 1 and in the message reproduced, and all pass the MS-014 limits.
- Chart: all 48 cases recomputed at 1 s spacing. Minutes (rounded up), peak wheel temperature and time of wheel peak all match. The two cases at or above 150 °C are the ones marked.
- Both chart grids agree with the 'All 48 cases' sheet. The gray shading and the count of 28 cases outside the tested range are right.
- Refit on the nine calibration runs from the raw log: all ten parameters and the 5,639 readings reproduced. The optimum is the same.
- Delete-one-run jackknife: all ten 95 % intervals, the 3.76 to 3.88 W/K combined interval, and the ±1.6 min / ±2.6 °C chart uncertainty reproduced.
- Table 2: the leave-one-run-out errors reproduced for all seven model forms.
- Data sheet masses, specific heat table and limits, and the run sheet energies, durations, starting temperatures and fan times, are carried over correctly. The R03 blanks, R06 short log and R07 failed thermocouple are handled as the note says.
- R07 thermocouple offset claim (0.3 min): a correction that decays with temperature, as the offset does in other runs, moves the chart by about 0.36 min. This is consistent with the note.
- Module interface: results do not change at 1 s, 120 s or random spacing. A three-hour case takes about 5 ms. It uses numpy only, and all parameters are in one dictionary.
- Module edge cases: a single time point, a stop starting at the last time, overlapping stops and an endless fan interval all run. Could not run it on Python 3.11 because numpy is not installed for it here; the message already says this was not tested.
- Side claims reproduced: worn-pack wheel peaks of 153, 161 and 169 °C; two 18 MJ stops giving 170 °C; two 22 MJ stops passing 177 °C; 4.5 °C drift after six stops; R12's second stop at 67 min against about 46 from cold. Restart shifts match for equal-energy stops.
- All page images of the chart and the note viewed: legible, nothing overlapping, and the figures match the text. The note is five pages and covers every item in MS-014 section 6.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Model form: at least two lumped states (heat pack and wheel, about 42.8 kJ/K for the 47.6 kg wheel), temperature-dependent carbon specific heat from the data sheet table, fan-dependent air cooling, and radiation as well as linear exchange from pack to wheel. A linear-only pack-to-wheel exchange, with radiation from pack to air only, misses the wheel limits on held-out runs: RMS about 3.1, 3.9 and 7.0 C on R04, R09, R12 against a 3 C limit.
   - The work **agrees**
2. A reference two-state fit to the nine calibration runs gives roughly: pack-wheel 2.1 W/K plus radiative area 0.050 m2; pack-air 3.2 W/K fan off, 13.0 W/K fan on, plus radiative area 0.081 m2; wheel-air 5.4 W/K fan off, 9.6 W/K fan on. Parameters trade off and differ by model form (natural-convection exponent, torque tube and housing node), so judge by predictions.
   - The work **differs, and the work is right**: Adds a third body, so pack-air radiation area is smaller; my refit reproduced every fitted value and interval.
3. Held-out check with that reference fit passes all MS-014 limits: R04 pack RMS 6.1 C, wheel RMS 1.9 C, peak wheel +1.0 C, time to 250 C +1.0 min; R09 4.4, 0.8, +0.2, +2.0; R12 5.9, 2.4, +3.0, +2.5. Measured peak wheel: R04 82.0, R09 111.8, R12 118.2 C. Measured time to 250 C: R04 about 37 min, R09 about 75.5 min, R12 about 67.5 min after the second stop.
   - The work **agrees**
4. Chart, fan off, minutes to 250 C for 10/14/18/22/26/30 MJ (good models agree within about 4 min): 0 C: 20/40/56/69/80/89; 15 C: 23/43/60/73/84/93; 30 C: 26/47/64/77/88/98; 40 C: 28/50/67/80/92/101.
   - The work **agrees**
5. Chart, fan on from 300 s, minutes to 250 C for 10/14/18/22/26/30 MJ (within about 2 min): 0 C: 12/22/29/35/40/45; 15 C: 13/23/31/37/42/46; 30 C: 15/25/33/39/44/48; 40 C: 16/26/34/40/45/50.
   - The work **agrees**
6. Chart, peak wheel temperature in C for 10/14/18/22/26/30 MJ (within about 3 C). Fan off: 0 C: 41/56/72/88/106/124; 15 C: 56/71/87/104/121/139; 30 C: 71/86/102/119/136/155; 40 C: 81/96/112/129/146/165. Fan on: 0 C: 22/31/42/54/66/81; 15 C: 37/46/57/69/82/96; 30 C: 52/62/72/84/97/112; 40 C: 62/72/83/95/108/122.
   - The work **agrees**
7. Exactly two of the 48 chart cases reach the 150 C wheel caution: 30 MJ fan off at 30 C (about 155 C) and at 40 C (about 165 C). 26 MJ fan off at 40 C is close below, about 146-147 C. None reaches the 177 C fuse plug release.
   - The work **agrees**
8. Tests cover cell temperatures of about 21-23 C and 39 C and energies of about 10 to 30 MJ, so the 0 C and 15 C columns (and marginally 40 C) lie outside the tested temperatures and the note should say so. Data handling: R07 pack uses thermocouple 1 alone after 1860 s, R06 ends at 3990 s, R03 wheel is blank 5400-5640 s, and the first 120 s after each stop is left out.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
