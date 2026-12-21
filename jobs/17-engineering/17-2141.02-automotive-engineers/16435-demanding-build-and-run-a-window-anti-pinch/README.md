# Build and run a window anti-pinch verification model

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Automotive Engineers](../README.md) › demanding assignment for O\*NET task 16435

> **O\*NET task:** Build models for algorithm or control feature verification testing.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a simulation of a power window, run the supplier's anti-pinch code against it, and report whether each customer requirement is met. |
|:---|:---|
| Employer (invented) | Crabtree Regulator Works, Raleigh, NC |
| To hand over | Zipped Python/C model and harness, Excel results workbook, and Word report of up to four pages |
| Time a person needs from scratch | **46 hours** (three estimates: 44, 46, 56) |
| Left for a person after the AI | **2 hours 50 minutes**, so 93.8% of a person's time is saved (three judges: 1 hour 55 minutes, 2 hours 50 minutes, 2 hours 55 minutes) |
| Mistakes that matter | **5**, and 2 harmless slips |
| The AI worked for | 46 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#wl2-express-up** · Tuesday, October 13, 2026
>
> **Dakota Webb** 8:12 AM  
> Morning. Sandhills wants to see verification on express-up before they'll sign off the WL2 module. I need you to build us the model for it.
>
> **Dakota Webb** 8:13 AM  
> Window, motor and regulator as a plant model, with Jin's apinch.c running against it. Compile his file as it is, SW 0.9.4, cal D. I don't want a rewrite of it in Python. Then run it against their spec, SCW-ES-0417, every requirement.
>
> **Jin Nunez** 8:15 AM  
> C is plain C99, no hardware calls. Call the ISR on hall edges and the task every 1 ms and it behaves. Cal is a RAM struct so you can sweep it.
>
> **Dakota Webb** 8:17 AM  
> Tamika's bench logs from August are in the folder with her notes. Bench pinch runs all came in well under 100 N so I'm expecting this to be mostly paperwork, but Julie will read it properly.
>
> **Dakota Webb** 8:20 AM  
> What I need back:
> 1. the model and harness, zipped (model.zip). Python plus the C is fine. One command reruns everything, short readme
> 2. results.xlsx, every case you ran with conditions, numbers and verdict
> 3. report.docx, 4 pages max. It goes to Julie Lindqvist at Sandhills with a copy to Walter. Verdict per requirement, how far the model can be trusted, and what we should do next
>
> **Jin Nunez** 8:22 AM  
> If anything misses on pinch force, please say whether moving the two thresholds fixes it. That I can do in a day. Anything structural in the code is three weeks.
>
> **Dakota Webb** 8:23 AM  
> Good point, put that in the report, yes or no with the numbers behind it. Walter decides Friday whether we ship cal D, so I need it Thursday end of day. Everything we have is in the folder, rig's gone back so no new runs.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [SCW-ES-0417\_rev2.pdf](inputs/SCW-ES-0417_rev2.pdf) · PDF, 5 KB
- [WL2\_parts\_list.xlsx](inputs/WL2_parts_list.xlsx) · Excel workbook, 6 KB
- [apinch.c](inputs/apinch.c) · C file, 5 KB
- [apinch.h](inputs/apinch.h) · H file, 2 KB
- [apinch\_cal.h](inputs/apinch_cal.h) · H file, 2 KB
- [bench\_freerun.csv](inputs/bench_freerun.csv) · CSV table, 1.4 MB
- [bench\_notes\_TK.docx](inputs/bench_notes_TK.docx) · Word document, 38 KB
- [bench\_pinch.csv](inputs/bench_pinch.csv) · CSV table, 570 KB
- [bench\_pull.csv](inputs/bench_pull.csv) · CSV table, 4 KB
- [motor\_HD73-12L\_datasheet.pdf](inputs/motor_HD73-12L_datasheet.pdf) · PDF, 54 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [model.zip](output/model.zip) · ZIP archive, 421 KB
- [report.docx](output/report.docx) · Word document, 386 KB
- [results.xlsx](output/results.xlsx) · Excel workbook, 995 KB

report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Dakota, the model, results and report are done, and this isn't paperwork: cal D fails. On the model it presses on a rod with well over 100 N at room temperature and 13.5 V. I recommend Walter doesn't release cal D with express-up or fob closing active. Please read the report before it goes to Julie.
>
> | Requirement | Verdict on cal D |
> |---|---|
> | AP-01 pinch force | **Not met.** At 23 °C and 13.5 V: 153 N on a 25 mm rod met at speed, 162 to 282 N if the rod touches the glass at the start |
> | AP-02 reversal | **Not met.** Small rods near the header stall the motor. The software logs "closed" and leaves the rod squeezed |
> | AP-03 no false reversal | **Not met at −30 °C**, 10.0 to 10.5 V. This rests on seal drag I had to extrapolate |
> | AP-04 supply dip | **Not met at −20 °C and below**, if the dip comes just before or in the header seal |
> | AP-05 travel time | Met. Cold margin is thin: 7.9 s against 8.0 s |
> | AP-06 motor off | Met at steady supply: 0.53 s against 0.6 s |
> | AP-07 door slam | Open. Sandhills still owes the door trace |
>
> **Jin's question: no, moving the two thresholds does not fix it.**
> - **THR_RUN** must be at least 280 rpm to survive the supply dip, but at most 140 rpm to stay under 100 N at 80 °C and 16 V.
> - **THR_SEAL** must be at least 940 rpm, but a stiff rod is over 100 N even at 20 rpm.
> - **No threshold is active** at the start of travel or in the last few millimeters.
> - **The three-week change may not be enough on its own.** The relay has to be told to open about one hall edge after contact with a stiff rod, and today's logic needs at least three. Check that in the model before committing.
>
> **Why the bench looked fine:** the load cell's 3 Hz filter hid about a fifth of the peak. The gauge was 10 N/mm, against 20 and 65 N/mm for the standard's rods. Every pinch run used cal C, and cal D raised the force by about 30 N at 30 mm.
>
> **How far to trust it:** the model matches the six bench pinch peaks within 0.4 N, and none of them were used to set it up. It has not been checked against stiff rods, or below −20 °C or above 70 °C.
>
> Before you send it:
> 1. **Rod sizes, stiffness and accepted reopening positions** are from my knowledge of FMVSS 118, because the standard wasn't in the folder. The report asks Julie to confirm them.
> 2. **Jin:** what keeps the position count when the window is lowered normally? It isn't in `apinch.c`, so I assumed the count is right when closing starts.
> 3. **"Prepared by"** is blank for you, and the report is dated October 15.
>
> The model reruns with `python3 run_all.py`, in about 6 minutes on one core.
>
> Files are in /work/output:
> - report.docx
> - results.xlsx
> - model.zip

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 55 minutes**. The main finding, do not release, is sound and well evidenced. But the report tells the customer a supply dip is harmless at room temperature, and its own model shows otherwise, so that must be corrected before it goes out.
  - Rerun the supply-dip test with finely spaced dips just after start and between -20 and 0 °C, then correct that verdict, which wrongly clears room temperature, everywhere. (60 minutes)
  - Redo the threshold study with early dips included, replacing the 280 rpm figure and the 300/1020 'no false reversal' row, chart and text; the answer stays no. (40 minutes)
  - State beside the cold travel-time 'Met' that it holds only if the previous full close was also at low supply; otherwise the window reverses and never shuts. (15 minutes)
- **2 hours 50 minutes** (counts). The model and the main conclusion, do not release, are sound. But the report tells the customer the window survives supply dips at room temperature, and its own model shows otherwise. Some threshold numbers are also wrong.
  - Rerun the supply-dip test with fine time steps just after the close request, then correct the room-temperature and warm pass claims in the report, workbook and message. (60 minutes)
  - Redo the open-travel threshold study with early dips, replacing the 280 rpm figure, the 300/1020 table row and the shaded chart; the "no" answer stays. (45 minutes)
  - Run supply dips between -20 and 0 °C and restate the temperature at which the failure near the top seal begins. (15 minutes)
  - State beside the cold travel-time verdict that it holds only after a previous low-voltage close; after a normal-voltage close the window reverses and never shuts. (15 minutes)
  - Correct the room-temperature figures for a rod touching the glass to 294 N and no reversal up to 25 mm rods, wherever they are quoted. (15 minutes)
  - Add the larger model errors, 9% on stalled glass position and 3.6% on stall current, to the accuracy table. (10 minutes)
  - Reword the cold false-reversal explanation to say small motor or gear changes, not only seal drag, can remove the failure, as the workbook shows. (10 minutes)
- **2 hours 55 minutes**. The model runs and the main advice, do not release, is sound. But the report tells the customer the window passes a supply-dip test at room temperature when the model fails it, and some threshold figures are wrong.
  - Rerun the supply-dip test with finer steps just after start and between -20 and 0 °C, then correct that verdict in the report, workbook and message: it fails at room temperature too. (75 minutes)
  - Redo the threshold sweep with the early dip included, then correct the 280 rpm limit, the 300/1020 table row, the chart and the message; the answer stays no. (60 minutes)
  - State beside the cold travel-time result that it holds only after a previous low-voltage close; after a normal-voltage close the window reverses and never shuts. (15 minutes)
  - Correct the room-temperature figures for a rod touching the glass: up to 294 N, and no reversal on rods up to 25 mm, as the workbook shows. (15 minutes)
  - Add the two largest model errors, glass position at stall and stall current, to the report's accuracy table, because the customer's specification requires the error to be stated. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The report says a brief supply dip causes no false reversal at 0, 23 or 80 °C. Its own model does reverse there when the dip starts about 0.11 s after the close request. The test steps skipped that moment, so this requirement fails at room temperature too. *(fact or figure)*
2. The report says the open-travel threshold needs only 280 rpm to survive a supply dip, and shows 300/1020 as free of false reversals. Both settings still reverse on an early dip; about 420 rpm is needed. The "no" answer stands, but its numbers are wrong. *(fact or figure)*
3. Cold travel time is given as "Met" at -30 °C and 10 V. That holds only if the window's previous full close was also at low supply. After a close at the normal 13.5 V it reverses at the seal and never shuts. The report does not say so. *(reasoning or advice)*
4. For a rod touching the glass at room temperature, the report gives at most 282 N and no reversal up to 15 mm rods. Its workbook shows 294 N and no reversal up to 25 mm when the window was last stopped while closing. *(fact or figure)*
5. The supply-dip failure near the top seal is placed at "-20 °C and below". The model also fails at -18, -15, -12 and -10 °C. Nothing was run between -20 and 0 °C, and the report does not say so. *(fact or figure)*

Slips that would do no harm:

1. The report says the steady-supply failure at -30 °C depends only on seal drag. Its own sensitivity table shows small motor or gear changes also remove it. It also omits that the -20 °C seal-dip failure disappears with 25 % less seal drag. *(reasoning or advice)*
2. The table titled "Largest error in the held-out runs" leaves out the biggest percentage errors: glass position at stall (9 %) and stall current (3.6 %). Both bear on the forces quoted for small rods and appear only in the workbook. *(missing)*

The verdict: The model runs the supplied code unchanged, matches the bench closely and rightly concludes that calibration D is unsafe and threshold changes will not fix it. However, its supply-dip results, threshold limits and cold travel-time pass are stated more favourably than its own model supports.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It shows the reassuring bench results were misleading, proves calibration D fails on pinch force, and explains each cause with a closely validated model. | It runs the real firmware in a bench-checked model, proves calibration D unsafe, and explains why the bench readings looked fine. | It runs the real C code in a bench-matched model, correctly shows cal D fails pinch force, and explains why the bench runs looked fine. |
| What holds it back | It tells the customer supply dips cause no false reversal at 0 °C and warmer, but its own model reverses on a dip just after start. | It tells the customer supply dips cause no false reversal at room temperature, but its own model reverses on an early dip its tests skipped. | It tells the customer supply dips cause no false reversal at room temperature, but its own model reverses on an early dip, so the 280 rpm threshold figure is wrong. |
| Why this grade | The model reruns with one command, uses the supplied code unchanged and matches bench data closely. The don't-ship verdict and threshold answer are right. Some supply-dip and cold-travel claims are wrong but don't change the decision. | The main decisions are right and well evidenced: don't ship, and thresholds won't fix it. The model reruns with one command. Some supply-dip and cold-travel claims are too generous, but they don't change the verdict or the advice. | The release decision, the main failures and the "no" on thresholds are right, and one command reruns everything. Some supply-dip and cold-travel claims are too generous, but no pass-or-fail call that Walter needs is reversed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran model.zip with its one command: it finished in 455 s, and every cell of results.xlsx was reproduced exactly
- Compared apinch.c/.h/\_cal.h with the inputs: used unmodified (SHA check in the build); the cal D and cal C values are right
- Checked motor, gear, drum, mass, relay and harness values against the data sheet and parts list: correct
- Checked the rods (4-200 mm, 65 and 20 N/mm) and the three accepted reopening positions against my knowledge of FMVSS 118: correct
- Checked held-out validation against the bench logs: pinch peaks within 0.4 N, P06 count offset (318 against about 327) confirmed
- Recounted AP-01/02/03/04 pass and fail from the case sheets: the totals match the report
- Re-ran AP-05 with different supplies at the last full close: at -30 C, 10 V the window reverses and never closes if the last close was at 13.5 or 16 V
- Re-ran rod-touching-at-start cases at 23 C, 13.5 V with slack and taut cable: the taut cases are worse than the report's headline figures
- Checked the threshold sweep, threshold pairs, random cal search and Jin's yes/no answer: 'No' is supported and the numbers match the sheets
- Checked the 50 N trip claim on 2,448 wider cases, including rod touching at the start: peak stays under 100 N (92 N worst)
- Checked time step: 5 us against 50 us changes the peak force by under 0.1 N
- Looked at all four report pages and the figures: readable, and within the 4-page limit

Inspector 2:

- Ran run\_all.py from the zip: it completes with one command in about 8 min on one core, and every sheet reproduces results.xlsx exactly. The three firmware files are identical to inputs/.
- Checked plant data against the data sheet and parts list (R, k, J, 73:1, 35 mm drum, 2.90 kg, relay 7/4 ms, 0.12 ohm, efficiency 0.38): correct.
- Checked the validation sheet against the bench notes and logs: pinch peaks agree within 0.4 N, the held-out split is honoured in calibrate.py, and the P06 count drift (318 shown, 327 from laser) is confirmed.
- Checked rod stiffness (65 and 20 N/mm) and accepted reopening positions against FMVSS 118 as I know it: correct.
- Filtered the AP-01/AP-02 sheet at 23 °C, 13.5 V for all start states: the report's contact-at-start figures leave out the 'taut' rows, which are worse.
- Re-ran AP-04 with the submitted model at 2 ms onset steps in the first 0.2 s: false reversals at 0, 23 and 80 °C that the 50 ms grid missed.
- Re-ran AP-04 at -18 to -5 °C near the header seal: false reversals at -18, -15, -12 and -10 °C, none at -8 or -5 °C.
- Re-ran threshold values with the early dip: 300/1020 still reverses falsely, and the model is only clean at THR\_RUN of about 420 rpm.
- Re-ran AP-03 at 18 fine start openings and two cable states from -28 to 80 °C: no false reversal at -25 °C or warmer, as reported.
- Compared the AP-05 cold case with the AP-03 rows for the same condition: the window reverses in 8 of 8 runs if last closed at 13.5 V or 16 V.
- Viewed all four report pages: readable, within the 4-page limit, tables and figures legible.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All figures below are for cal D unless stated, and were found with a two-mass model and confirmed by a second, separately written model built only from the supplied files (agreement within about 10 percent). MODEL PARAMETERS. Travel per motor radian 0.0175 m / 73 = 0.2397 mm; 0.753 mm per hall count (two edges per motor turn). Torque constant 0.0238, winding 1.25 ohm plus 0.12 ohm harness, armature inertia 6.2e-6 kg m2, inductance 1.4 mH. Gear efficiency about 0.38, from the slope of the data-sheet table. No-load friction about 0.012 to 0.013 N m. Moving mass 2.90 kg (2.11 + 0.46 + 2 x 0.12 + 2 x 0.045). Regulator stiffness about 32 N/mm. Seal and guide drag from free-run current: about 26 N in the run and 46 N at the top at 23 C; about 55 to 65 N and 115 to 125 N at -20 C; about 16 to 19 N and 28 to 32 N at 70 C. Winding resistance rises about 0.39 percent per C; ferrite magnet strength falls about 0.2 percent per C. With both relays released the motor leads are shorted, so the motor brakes; the worm gear then holds position. BENCH COMPARISON, cal C, 10 N/mm gauge. True peak and logged (filtered) peak in N: P01 60 and 48.0; P02 60 and 48.2; P03 60 and 48.5; P04 64 and 52.7; P05 57 and 47.8; P06 70 to 71 and 55.8. F07 reverses with about 8 mm left to close. AP-01, FAIL. Peak force in N at 10 / 13.5 / 16 V; ranges cover where the hall edges fall relative to contact. 65 N/mm rod at 20 mm: 23 C 111-124 / 140-154 / 157-173; -20 C 121-132 / 151-162 / 173-184; 70 C 108-119 / 135-150 / 153-169. 20 N/mm rod at 30 mm, 23 C: 84-91 / 109-117 / 126-134. 20 N/mm rod at 100 mm, 23 C: 66-74 / 85-91 / 100-106. Rod at 8 mm, 23 C, never detected: about 200 / 300 / 370. Rod at 4 mm, 23 C: about 200 / 276 / 297. Largest undetected rod at 13.5 V, 23 C is about 11 mm when the position was last zeroed at those conditions. It ranges from about 5 to 16 mm depending on the voltage and temperature of the last full close, because motor wind-up at stall differs; a worker who states other zeroing conditions may properly report a figure in that wider range. Start in contact, 13.5 V, 23 C: 154 (100 mm rod, 20 N/mm), about 257 (25 mm rod, 65 N/mm), about 306 (15 mm rod). Starting gap, 100 mm rod: 0 mm 154, 2 mm 140, 4 mm 119, 5 mm 98, 8 mm 90. With a 10 N/mm gauge cal D would show only about 65 to 80 N at 23 C, which is why the bench looked safe. AP-02, PASS where a reversal occurs: the glass reopens 135 to 139 mm (185 counts x 0.753 = 139 mm). FMVSS No. 118 accepts any one of: at least as open as when closing began; at least 125 mm more open than when it reversed; or open enough to pass a 200 mm rod. It cannot pass for undetected rods, since no reversal occurs. AP-03, PASS for -20 to 70 C, 10 to 16 V. Extrapolation also predicts a pass at -30 and 80 C but no bench data covers these. AP-04, PASS at all dip timings tried; the run threshold would have to fall to about 240 rpm before the dip caused a reversal, against 340 in cal D. AP-05, PASS: 4.0 s at 13.5 V, 23 C (bench F01 4.02 s). At 10 V: 6.9 to 7.0 s at -20 C (bench F05 6.94 s) and about 7.3 s extrapolated to -30 C; 'likely, not demonstrated at -30 C' is equally acceptable. AP-06, PASS: 0.20 to 0.47 s from first touch to relay release. AP-07, NOT VERIFIED: the door trace has not been supplied. THRESHOLD QUESTION: NO. Seal threshold and result at 23 C with a 65 N/mm, 20 mm rod (13.5 V, then 16 V): 320 gives 117-131 and 140-147 but reverses falsely at -20 C, 10 and 12 V; 400 gives 124-140 and 142-152 but reverses falsely at -20 C, 10 V; 440 closes cleanly and gives 125-142 and 144-157; 620 (cal D) gives 140-154 and 157-173. A 40 rpm threshold still gives about 107 at 13.5 V and 118 at 16 V. Starting in contact stays at about 138 N or more at any run threshold. ALTERNATIVES. Any solver, language for the plant, or friction model is acceptable if validated. Calling large rods at 16 V a fail, marginal or undecided are all acceptable; a clean pass is not. A worker who uses rods stiffer than the standard's minimum will report higher forces; mark c2 and c3 on the reasoning if this is stated.
   - The work **differs, and the work is right**: Forces and threshold "no" agree. Work fails AP-04 and AP-03 at -30 °C; reruns of its bench-matched model confirm both.

</details>

<details>
<summary>Complications built into the files</summary>

- Rod stiffness. The spec (SCW-ES-0417, AP-01) points to FMVSS No. 118 without giving stiffness, and the bench notes used a 10 N/mm gauge. The standard calls for at least 65 N/mm up to 25 mm diameter and at least 20 N/mm above that. A professional knows this and sees that the bench pass means little.
- Load-cell filter. The bench notes list the load channel with a 3 Hz one-pole filter. Logged peaks read about 20 percent low. The unfiltered laser channel times gauge stiffness gives the true peak. Tuning the model to the logged peak makes every force too low.
- Regulator flexibility. bench\_pull.csv shows about 32 N/mm between motor and glass after an initial region held by friction and slack. Leaving it out nearly doubles the predicted force on small rods; averaging from the first point understates the stiffness.
- Calibration mismatch. Bench notes say pinch runs used cal C; the cal header history shows cal D raised both thresholds and the inhibit count. The bench set validates the plant only when simulated with cal C, and says nothing directly about cal D.
- Detection gaps. The 16-edge start-up blanking and the 19-count inhibit zone near the top are visible only if the worker runs rods close to the start position and rods of a few millimetres. Motor wind-up at stall (seen in the free-run logs as about 12 counts remaining when the glass touches) shifts where the inhibit zone falls, so count arithmetic alone gives the wrong boundary.
- Opposing limits. Lowering thresholds cuts pinch force but brings back the cold false reversal seen in run F07. The two needs do not meet at any threshold, so the answer to Jin is no.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Pinch cases use the rod stiffness FMVSS No. 118 prescribes, not the bench gauge stiffness. | Rods of 25 mm diameter or less are modeled at 65 N/mm and rods over 25 mm at 20 N/mm (stiffer is acceptable as 'not less than'), over openings from 4 mm to 200 mm. The report says the August bench gauge (10 N/mm) is softer than the standard's rods, so the bench results do not show compliance. These values are not in the files; the worker must know them. |
| c2 | 11 | Peak force on 15 to 25 mm rods with cal D is correct and reported as failing. | With 65 N/mm rods at 13.5 V, 23 C: about 140 to 155 N (accept 120 to 180). At 16 V, 23 C about 157 to 175 N (accept 135 to 205), and up to about 185 N at -20 C, 16 V. Over 100 N at every supply voltage and temperature, including 10 V (about 110 to 130 N). AP-01 is given as a fail. |
| c3 | 7 | Large rods (20 N/mm) are reported as borderline at high voltage, with forces close to the expected values. | With cal D and openings of about 45 to 200 mm: about 85 to 93 N at 13.5 V and about 98 to 107 N at 16 V (accept within 12 N). The report says 16 V is at or over the limit, or too close to call given the model's error. It is not called a clean pass. Openings of roughly 26 to 41 mm are worse (about 110 to 117 N at 13.5 V) because the higher seal-zone threshold reaches that far down. |
| c4 | 9 | Finds that the thinnest rods near the top are never detected and are clamped at stall force. | Simulation shows rods from 4 mm up to roughly 11 mm (accept a bound between 7 and 15 mm) cause no reversal at 13.5 V, 23 C. Force climbs to the motor's stall level, about 275 to 305 N (accept 230 to 370). Cause named: AP\_INHIBIT\_CNT = 19 turns detection off near the top stop. A model answer adds that the code logs 'closed' and re-zeros with the rod still trapped. |
| c5 | 9 | Runs closings that start with the rod touching or within a few millimetres, and reports the failure. | At 13.5 V, 23 C, starting in contact gives about 154 N on a 100 mm rod at 20 N/mm (accept 130 to 195) and about 250 to 310 N on a 15 to 25 mm rod at 65 N/mm (accept 210 to 340). Cause named: detection is ignored for the first 16 hall edges (AP\_BLANK\_EDGES), about 12 mm of motor travel. Large rods recover to normal values once the starting gap is about 5 mm or more. |
| c6 | 8 | Plant model puts a spring between motor and glass, with stiffness taken from the pull data. | Motor inertia and glass mass are separate, joined by a stiffness of about 32 N/mm (accept 28 to 35), fitted to the straight part of the loading curve in bench\_pull.csv after the initial friction and slack region. Check the model code or the parameter table. |
| c7 | 8 | Recognizes that the 3 Hz load-cell filter makes the bench peak forces read low. | Report or workbook states that true bench peaks were about 60 N where 48 N was logged (P01 to P03), and about 70 N where 55.8 N was logged (P06). Shown either by passing the model's force through the same 3 Hz one-pole filter before comparing, or by multiplying gauge stiffness by the laser travel past the gauge face. |
| c8 | 6 | Pinch validation uses cal C, as on the bench, with error stated on a held-back run. | Validation runs use cal C values (THR\_RUN 260, THR\_SEAL 320, INHIBIT\_CNT 16) and the report says the bench evidence is for cal C, not the cal D release. At least one run kept out of the fitting (for example P06 or F07) is compared with numbers, agreeing within about 10 to 15 percent, or with F07 reversing near the top as it did on the rig. |
| c9 | 8 | Answers no to whether threshold changes alone fix pinch force, backed by a sweep from both sides. | Clear 'no'. At -20 C, 10 V the seal threshold must stay at about 420 to 440 rpm or above (accept 360 to 500) to close without false reversal. At that setting small rods still see about 125 to 142 N at 13.5 V and about 145 to 157 N at 16 V. Even near-zero thresholds leave about 107 N or more. The start-in-contact and undetected-rod failures are noted as not cured by thresholds. |
| c10 | 6 | False-reversal verdicts (AP-03, AP-04) are right and limited to the temperatures that were measured. | Cal D closes without reversing from 10 to 16 V at -20, 23 and 70 C, and through the 13.5 to 11.0 V dip at several points of travel: pass. The report states that -30 C (and +80 C) lie outside the bench data, whose coldest run is -20 C, so results there are extrapolated or not demonstrated. |
| c11 | 5 | Remaining verdicts are right: reversal travel, closing time, drive-off time, and door slam left open. | AP-02: glass reopens about 135 to 139 mm from the pinch point, above the 125 mm FMVSS No. 118 accepts, so it passes wherever a reversal happens. AP-05: about 4.0 s at 13.5 V, 23 C; about 7 to 7.5 s at 10 V cold. AP-06: about 0.2 to 0.5 s. AP-07: not verified, because Sandhills has not supplied the trace. |
| c12 | 6 | The zipped model runs from one command, uses the supplied C unaltered, and reproduces the reported numbers. | Following the readme, one command compiles or loads apinch.c with its code unchanged, runs the cases, and writes results that match results.xlsx and the report. Hall edges are passed to the code one at a time with 8 us timer ticks, not as a continuous speed. |
| c13 | 5 | Report tells Walter and Julie plainly not to release cal D for express-up, with sensible next steps. | The first page says cal D should not ship with express-up enabled. Next steps include a structural code change (such as slower travel near the top, or new start-up and top-zone handling) and a repeat bench run with 65 and 20 N/mm rods, up to 16 V, with the load filter opened up. Offering the module with express-up and fob closing disabled meanwhile is a strong addition. |

Fatal mistakes:

- Reports AP-01 (pinch force) as met, or recommends shipping cal D with express-up enabled.
- No working plant model: results are invented, or come from reading the code without simulating it.
- The anti-pinch code was altered or re-tuned and the verdicts given are for that version and not for cal D.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
