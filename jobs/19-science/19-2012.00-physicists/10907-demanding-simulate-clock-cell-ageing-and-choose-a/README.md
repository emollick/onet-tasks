# Simulate clock cell ageing and choose a build

[All jobs](../../../README.md) › [Science](../../README.md) › [Physicists](../README.md) › demanding assignment for O\*NET task 10907

> **O\*NET task:** Design computer simulations to model physical data so that it can be better understood.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a physics simulation of gas moving through tiny glass-windowed clock cells, match it to 112 days of test data, and recommend which build to ship. |
|:---|:---|
| Employer (invented) | Locust Point Timing Systems, Inc., Baltimore, MD |
| To hand over | Python simulation with README, PDF report of up to eight pages, and Excel results workbook |
| Time a person needs from scratch | **60 hours** (three estimates: 60, 60, 60) |
| Left for a person after the AI | **15 minutes**, so 99.6% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 15 minutes, 15 minutes, 15 minutes) |
| Mistakes that matter | **1**, and 3 harmless slips |
| The AI worked for | 63 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Diana Johnston, Director of Physics  
> **To:** Isabella Ford, Senior Physicist  
> **Cc:** Nicole Palmer, Silvia Whitfield  
> **Date:** Monday, 11 May 2026  
> **Subject:** OBN-4 cell gas simulation and build decision
>
> Dear Isabella,
>
> On 2 June we must tell Kestrel Basin which vapor cell build goes into the 26 OBN-4 clock modules and what residual timing error we will stand behind for the cell gas. I should like that answer to rest on a simulation of the cell, checked against the AGE-0412 ageing run, which closed on 4 May.
>
> Please build a simulation of the gas in the cell that accounts for what all 18 cells did over the 112 days. Then use it to predict the cell-gas timing error for Builds A, B and C, over the deployment, with the cells and the housing procedure as they stand today. Tell me which build to release and what, if anything, must change for it to meet KBS-7715. Please also answer the points in Gerald's note of 6 May.
>
> Ryan's interim memo of 24 April recommends Build A. Please say where your results agree with it and where they do not.
>
> I need three things:
>
> 1. The simulation, as Python source that runs from the supplied files, with a short README.
> 2. A report in PDF, no longer than eight pages including figures. The first page should carry the decision, since the review board may read no further. The board is Nicole, Silvia, Ryan and myself.
> 3. An Excel workbook with the day-by-day predicted frequency change and residual timing error for each build as planned and for the configuration you recommend, together with the fitted parameters.
>
> The files are the frequency log, the cell travellers, the cell drawing, the test lab e-log, Ryan's memo, SOP-118, the KBS-7715 extract, TN-031, the build options and Gerald's note.
>
> Please let me have everything by the end of Wednesday, 27 May. Ryan's group is at sea until then and the cells are staying in the ovens, so please work from what is in the folder.
>
> With thanks,
>
> Diana Johnston  
> Director of Physics  
> Locust Point Timing Systems, Inc., Baltimore, MD

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AGE-0412\_frequency\_log.csv](inputs/AGE-0412_frequency_log.csv) · CSV table, 94 KB
- [AGE-0412\_interim\_memo\_2026-04-24.docx](inputs/AGE-0412_interim_memo_2026-04-24.docx) · Word document, 112 KB
- [Cell\_travellers\_AGE-0412.xlsx](inputs/Cell_travellers_AGE-0412.xlsx) · Excel workbook, 10 KB
- [Herrera\_customer\_note\_2026-05-06.eml](inputs/Herrera_customer_note_2026-05-06.eml) · email, 2 KB
- [KBS-7715\_timekeeping\_requirement\_extract.pdf](inputs/KBS-7715_timekeeping_requirement_extract.pdf) · PDF, 3 KB
- [LP-2207\_vapor\_cell\_drawing.pdf](inputs/LP-2207_vapor_cell_drawing.pdf) · PDF, 6 KB
- [OBN-4\_build\_options\_and\_schedule.xlsx](inputs/OBN-4_build_options_and_schedule.xlsx) · Excel workbook, 7 KB
- [SOP-118\_RevG\_housing\_fill\_and\_leak\_test.docx](inputs/SOP-118_RevG_housing_fill_and_leak_test.docx) · Word document, 38 KB
- [TN-031\_buffer\_gas\_coefficients.pdf](inputs/TN-031_buffer_gas_coefficients.pdf) · PDF, 3 KB
- [TestLab\_elog\_2026-01\_to\_05.txt](inputs/TestLab_elog_2026-01_to_05.txt) · text, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [OBN-4\_cell\_gas\_predictions.xlsx](output/OBN-4_cell_gas_predictions.xlsx) · Excel workbook, 362 KB
- [OBN-4\_cell\_gas\_report.pdf](output/OBN-4_cell_gas_report.pdf) · PDF, 714 KB
- [simulation/ageing.py](output/simulation/ageing.py) · Python code, 9 KB
- [simulation/cellgas.py](output/simulation/cellgas.py) · Python code, 10 KB
- [simulation/deployment.py](output/simulation/deployment.py) · Python code, 4 KB
- [simulation/outputs.py](output/simulation/outputs.py) · Python code, 23 KB
- [simulation/README.md](output/simulation/README.md) · text, 2 KB
- [simulation/results/fig1\_fit.png](output/simulation/results/fig1_fit.png) · picture, 323 KB
- [simulation/results/fig2\_gases.png](output/simulation/results/fig2_gases.png) · picture, 96 KB
- [simulation/results/fig3\_planned.png](output/simulation/results/fig3_planned.png) · picture, 106 KB
- [simulation/results/fig4\_recommended.png](output/simulation/results/fig4_recommended.png) · picture, 126 KB
- [simulation/results/fit.json](output/simulation/results/fit.json) · JSON data, 196 KB
- [simulation/results/predictions.json](output/simulation/results/predictions.json) · JSON data, 617 KB
- [simulation/run\_all.py](output/simulation/run_all.py) · Python code, 13 KB

simulation/results/fig1\_fit.png:

<a href="preview/1.webp"><img src="preview/1.webp" alt="simulation/results/fig1_fit.png, page 1" width="420"></a>

simulation/results/fig2\_gases.png:

<a href="preview/2.webp"><img src="preview/2.webp" alt="simulation/results/fig2_gases.png, page 1" width="420"></a>

simulation/results/fig3\_planned.png:

<a href="preview/3.webp"><img src="preview/3.webp" alt="simulation/results/fig3_planned.png, page 1" width="420"></a>

simulation/results/fig4\_recommended.png:

<a href="preview/4.webp"><img src="preview/4.webp" alt="simulation/results/fig4_recommended.png, page 1" width="420"></a>

OBN-4\_cell\_gas\_report.pdf (the first 2 of 6 pages):

<a href="preview/5.webp"><img src="preview/5.webp" alt="OBN-4_cell_gas_report.pdf, page 1" width="300"></a> <a href="preview/6.webp"><img src="preview/6.webp" alt="OBN-4_cell_gas_report.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Dear Diana,
>
> **Release Build C, on condition that two extra evacuate-and-refill cycles with dry nitrogen are added to SOP-118 after the helium leak test.** With that change we can stand behind **0.45 ms** for the cell-gas line on every unit, at 395 days and at 455, against the 0.50 ms allocation. No build meets KBS-7715 with the housing procedure as it stands. No change to that procedure makes Build A or B meet it.
>
> | Peak residual timing error | 395 days | 455 days |
> |---|---|---|
> | Build A as planned | 81 ms | 84 ms |
> | Build B as planned | 82 ms | 84 ms |
> | Build C as planned | 37 ms | 49 ms |
> | Build C with two added cycles, best estimate | 0.06 ms | 0.07 ms |
> | Build C with two added cycles, upper bound | 0.31 ms | 0.41 ms |
>
> **Why the builds fail.** The leak test leaves about 450 times the helium of room air sealed in with the clock. The borosilicate cells also lose neon into their own glass. That alone takes A and B to three or four times the limit.
>
> **Ryan's memo.** I reproduce his 80 °C slope and his 0.33 ms, and I agree that helium enters from room air. I disagree on these points:
> - **The cells have not settled.** Helium gain and neon loss were cancelling each other.
> - **The February step was helium.** It came from the leak-check cart left in Bay 3, not from the controller restart.
> - **B-07 and B-08 are not leaking.** They lost helium when oven 2 went to nitrogen. Please ask Ryan not to section them.
>
> **Dates that matter**
> - **Before 2 June:** tell Kestrel Basin that the build will not be the borosilicate one they were shown.
> - **2 June:** place the wafer order. Build C adds \$17,212 for the 26 units. I also recommend three extra cells for an early test, which are not in that sum.
> - **24 July:** Silvia releases the SOP-118 change. It makes each housing run about 9.5 hours instead of 7, and she should confirm the line can staff that.
>
> **What could still be wrong**
> - **No Rev D cell has been aged.** The step from the tested cells rests on the drawing and on diffusion theory. The three extra cells would check it before the first housing is sealed on 4 August.
> - **Neon loss in the aluminosilicate glass is only bounded by the data.** It is the largest part of the gap between 0.06 and 0.45 ms.
> - **Helium released by O-rings and other housing parts has not been measured.** I allowed for some, and the report proposes a reading to check it.
> - **The path of gas through the glass matters to the bound.** If gas also spread sideways in the windows, the bound would be 0.49 ms at 455 days. The helium-tracer cells clearly rule against that, so I kept 0.45 ms.
>
> I assumed standard room-air helium and neon levels, and about five hours in helium per leak test. The report is six pages and answers Gerald's points in section 5. I ran the simulation from a clean copy of its folder using the saved fit, which takes about 20 seconds. Repeating every fit takes about 10 minutes.
>
> Files are in output/:
> - OBN-4_cell_gas_report.pdf
> - OBN-4_cell_gas_predictions.xlsx
> - simulation/ (start with README.md)

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The simulation runs and matches the test data. The build choice, procedure change and 0.45 ms figure hold for both intervals the customer asked about. The known slips are side remarks that change no decision.
- **Nothing** (the middle answer). The build choice, the procedure change and the 0.45 ms promise all hold for both planned recovery dates. The program runs and fits all 18 cells. The known slips are side remarks that change no decision.
- **Nothing**. The simulation runs, matches all 18 test cells, and clearly supports the build choice, the procedure change and the 0.45 ms promise at both intervals. The known slips are small wording points that change no decision.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Rerun the worst case to confirm when it passes 0.45 ms, then change the report's answer on late recovery from about 500 days to about 475 and reissue the PDF.
- **15 minutes** (counts). Find when the worst case passes 0.45 ms (about 476 days) and reword the report's section 5 answer to say ask again if recovery could slip past about 475 days.
- **15 minutes**. In section 5 of the report, say to ask again if recovery could slip past about 475 days, when the worst case reaches the promised 0.45 ms, after confirming that day with the simulation.

### Confirmed mistakes

Mistakes that matter:

1. The report offers the customer 0.45 ms but says to ask again only if recovery slips past about 500 days. Its own worst case passes 0.45 ms at about 476 days, so the warning should come roughly 25 days earlier. *(reasoning or advice)*

Slips that would do no harm:

1. The report says the new thinner cell speeds gas gain and loss alike by 2.4 times. That holds only for helium passing through the windows. Neon loss rises about 1.4 to 1.5 times. The predictions themselves use the correct physics. *(fact or figure)*
2. The report says the data set only an upper limit on how fast neon spreads in the aluminosilicate glass. Its own fit also rules out low values, giving a range of roughly 4 to 41 × 10⁻⁵ mm² per day. *(fact or figure)*
3. The report calls ignoring the 6 % pressure drop on the cold seabed slightly cautious. For the recommended build it is slightly optimistic, because less helium offsets less neon loss. The effect is under 0.01 ms. *(reasoning or advice)*

The verdict: The simulation explains all 18 test cells, and its advice is sound: choose Build C with two extra nitrogen flushes and promise 0.45 ms. The main fault is telling the customer to check back at 500 days, when that promise runs out near 476.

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
| What it does best | One physical model explains all 18 cells, finds the helium sealed in by the leak test, and turns that into a workable build decision. | One model explains all 18 cells, shows why every planned build fails, and gives a workable housing-procedure change that makes Build C pass. | One simulation explains all 18 cells, exposes the sealed-in leak-test helium, and turns that into a workable build and procedure change. |
| What holds it back | It tells the customer to ask again at about 500 days, though its own worst case passes the quoted 0.45 ms near 476 days. | It tells the customer to ask again at about 500 days, though its own worst case passes the promised 0.45 ms near 476 days. | It tells the customer to ask again only past 500 days, though its own worst case exceeds the offered 0.45 ms at about 476. |
| Why this grade | It picks the right build, finds the hidden flaw in the housing procedure and gives a defensible customer figure. The code runs as described. The wrong warning date lies beyond both recovery dates the customer asked about. | It gives a clear, usable decision backed by a simulation that runs and was tested on held-back data. It corrects the earlier memo with evidence. Its errors do not affect the 395 or 455 day answers. | It finds the hidden causes, picks the right build, specifies the needed procedure change, and backs its figure with running code and a forecast test. The late warning date lies beyond both intervals the customer asked about. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran run\_all.py from a clean copy with the saved fit: 26 s, and the bound steps and uncertainty bands match the submitted ones.
- Ran a full refit: 8 min 44 s, chi-square 2328 for 1884 degrees of freedom, with the same neon profiles and alternative fits as submitted.
- Wrote a separate finite-difference diffusion model of the Rev D cell. It gives C as planned 37.16 / 49.12 ms and C with two cycles 0.057 / 0.071 ms. A and B come out within 1 ms of the submitted 81 to 84 ms. Agrees.
- Checked geometry against LP-2207: open area 5.70 mm² per window, volumes 7.51 and 5.23 mm³ with both cavities less the pill. Correct.
- Checked the SOP-118 helium dilution: 39.4 Torr, 1.79 Torr, 85 mTorr, 4.1 mTorr, 0.19 mTorr, and 5 and 108 ppm. Correct.
- Recalculated the frequency-log slopes: -0.199e-12/day over days 40-102, -0.538e-12/day over days 90-112, and 177.5e-12/day for the tracer pair. All match the report.
- Checked the February step: the borosilicate mean jumps from day 33 to day 34 (14 Feb), before the restart, and the tracer cells show no step. Correct.
- Checked contrast for all 18 cells: no trend, as claimed.
- Tested 'no change to the housing procedure makes A or B meet it' by sweeping the housing helium level. The lowest peak is 0.79 ms (B, 395 d), so the claim holds.
- Checked schedule and cost: \$17,212, seven runs, 11 working days, and eleven weeks from 2 June = 18 August. All correct.
- Compared Rev B with Rev D for each gas using the submitted fit: the steady helium rate rises about 2.4 times, but neon loss rises only 1.44 times. The report says 2.4 for both.
- Checked the workbook: peak and residual formulas are right, the daily series are complete to 455 days, and the summary matches the report.
- Looked at all six report pages and the figures: readable and consistent with the text. All of Gerald's points and the memo comparison are covered.

Inspector 2:

- Ran run\_all.py on the supplied inputs with the saved fit: finished in about 20 s and gave the reported figures.
- Full refit from the raw inputs: finished in about 9 minutes and gave the same build peaks, bound steps and 3-D bound as the submitted files.
- Hand calculation of housing helium (5 % mix from 50 to 1100 mbar, then 50/1100, then 50/1050 per added cycle): 1.79 Torr, 85 mTorr, 4.1 mTorr, 0.19 mTorr. Matches.
- Independent estimate of Build C as planned (2.27e-11 per day times T squared over 8): about 38 ms against 37 ms reported. Matches.
- LP-2207 geometry: open area 5.70 mm2, volumes 7.51 and 5.23 mm3, helium exchange ratio Rev D to Rev B 2.39. Matches.
- Recalculated the memo figures from the log: slope -0.199e-12 per day over days 40-102, -0.538 over days 90-112, tracer pair 177.5 overall and about 203 after the delay. Matches.
- Checked the e-log attributions (cart cylinder 148 to 21 bar, oven 2 to nitrogen on 24 March, contrast of B-07 and B-08 unchanged). Supported.
- Fit quality and forecast test: chi2 2328 for 1884 degrees of freedom; B-07 predicted to within 0.5e-12 of a 216e-12 fall. Matches the report.
- Tried tuning the residual housing helium for Build A: best peak found about 0.9 ms, so the statement that no housing change rescues A held in the cases I tried.
- Extended the neon-led bound past 455 days: passes 0.45 ms at about 476 days and 0.50 ms at about 502 days.
- Compared neon loss in Rev D and Rev B cells with the submitted model: ratio 1.44 for borosilicate and about 1.5 for aluminosilicate at best fit, not 2.4.
- Workbook recalculated in LibreOffice: no errors, Summary peaks agree with the simulation and the report.
- Cost (\$17,212), 11 working days, seven runs, 9.5 h per run and 18 August as eleven weeks from 2 June all check.
- Viewed all six report pages: readable, within the page limit, figures match the text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. BACKGROUND FOR A MARKER. The clock frequency depends on how much gas is in the cell. Helium coming in raises it, neon going out lowers it. Timing error is frequency error added up over time. The customer sets the clock right at launch and recovery and draws a straight line between, so a constant frequency error does no harm. What counts is the peak departure from that line. A steady drift of 1e-12 per day leaves 1.68 ms over 395 days (drift x time squared / 8).
   - The work **agrees**
2. FACTS THE WORKER MUST BRING. Air contains 5.24 parts per million helium, 0.53 Pa at sea level. Boil-off nitrogen contains almost none. Gas dissolves in glass in proportion to its pressure and diffuses through it (Fick and Henry laws). Delay for a window of thickness L is L squared / 6D. Uptake into thick glass goes as the square root of time.
   - The work **agrees**
3. GEOMETRY (LP-2207). Window area both faces 11.40 mm2. Gas volume is cavity area x depth less the 0.471 mm3 pill. Area over volume: Rev B 1.518 per mm, Rev D 2.180 per mm. Ignoring the pill changes results by only a few percent and is acceptable.
   - The work **agrees**
4. VALUES USED TO MAKE THE DATA, AT 80 C. Solubility in cm3(STP)/cm3/atm, activation energy for diffusion.<br>- Borosilicate, helium: permeability (D x S) 5.46e-14 m2/s, 0.27 eV. Time constant 54 days in Rev B, 22.6 days in Rev D. At 110 C, 25 days in Rev B. Filled level in air +3.95e-10.<br>- Borosilicate, neon: S x root D = 6.9e-12, 0.50 eV for D. Shift about -2.5e-11 per root day in Rev B. D and S cannot be separated from these data, and need not be.<br>- Aluminosilicate, helium: D 4.0e-14 m2/s, permeability 1.6e-16 m2/s (341 times below borosilicate), 0.36 eV. Delay 12 days at 0.50 mm, 4.3 days at 0.30 mm.<br>- Aluminosilicate, neon: S x root D = 4.7e-13, about 15 times below borosilicate. 0.60 eV for D, poorly fixed by the data (0.4 to 0.8 eV is a fair fit).<br>- Cylinder release: 9 ppm extra for 3.6 days, 32 ppm-days. Any level and duration with about that product is right.<br>- Scatter 1.4e-12 per day plus a slow wander. A good fit leaves 2 to 4e-12 rms on cells in air.<br>- Without the February release, a test cell at 80 C has helium +3.31e-10 and neon -2.40e-10 at day 90, measured from the make-seal.
   - The work **agrees**
5. HOUSING HELIUM (SOP-118). Tracer fill: 5 % x (1100 - 50) = 52.5 mbar helium, 5 250 Pa, for 4 h. After one purge 52.5 x 50/1100 = 2.39 mbar = 239 Pa. Each further purge divides by 21: 11.4 Pa, then 0.54 Pa, then 0.03 Pa.
   - The work **agrees**
6. PEAK RESIDUAL TIMING ERROR FOR CELL GAS, 395 DAYS, LIMIT 0.50 ms. Sizes given, sign does not matter. Purges counts all nitrogen purges, SOP-118 today being 1. The history is 10 days in air at 21 C, burn-in, 4 h hold, 21 days in the housing, then 395 days.<br>Build A: 1 purge 88.6 ms. 2 purges 13.6. 3 purges 18.5. 4 purges 18.7. No tracer at all 1.9 (housing helium equal to air) to 2.05 (none).<br>Build B: 88.8, 13.5, 18.3, 18.5. No tracer 1.66 to 1.82.<br>Build C: 37.6, 1.64, 0.08, 0.16. No tracer 0.06 to 0.15.<br>Neon alone: A 1.89, B 1.68, C 0.15.<br>If the hold is left out, A gives 106, 3.9 and 1.9 ms for 1, 2 and 3 purges, and C gives 37.6, 1.65 and 0.06. This earns c7 but not c8.<br>A separate fit to the supplied data, with B-07 and B-08 held out, gave A 83.7, C 37.3, C with 3 purges 0.07, and A with no tracer 2.0. The held-out cells were predicted to 2.7e-12 rms. The answers can therefore be recovered from the files.
   - The work **agrees**
7. 455 DAYS. C with 3 purges 0.10 ms, with 4 purges 0.20, with 2 purges 2.2. A with no tracer 2.5, B 2.3.
   - The work **agrees**
8. MARGIN FOR C. Highest housing helium that keeps C within 0.50 ms: about 4.2 Pa for 395 days, 3.4 Pa for 455 days. Two seal reworks (three holds) with 3 purges: 0.11 ms at 395 days, 0.14 at 455. Doubling aluminosilicate neon loss: 0.23 ms. A promise of 0.50 ms, or a lower figure with stated margin such as 0.3 ms, is sound. Promising about 0.1 ms is not, as only a few cells of one wafer lot were tested and a later increase is what the customer least wants.
   - The work **agrees**
9. RECOMMENDATION. Build C, SOP-118 changed to at least three purges, or no helium used on a housing holding a running cell. Two extra purges add 2.5 h to a 7 h run. The 26 units need 7 runs, and 4 to 18 August has 11 working days. C costs \$17,212 more than A. Wafers must be ordered by 2 June and the SOP change released by 24 July.
   - The work **agrees**
10. ACCEPTABLE ALTERNATIVES. Three or more purges, another tracer such as hydrogen in nitrogen if its effect on the cell is checked first, or leak testing without helium. Not acceptable: pumping below 50 mbar, or asking the customer for a better drift correction as the main plan (ruled out by KBS-7715 3.4.2 and by the customer note). Tuning the housing helium so that it cancels the neon loss does not save A. Even with no tracer hold the best case is close to 1 ms. Very long burn-in does not save it either: a year in air at 110 C with no tracer still gives 0.64 ms.
   - The work **agrees**
11. WHERE THE MEMO IS RIGHT. Helium uptake from air is real and causes the early rise. The thinner window does fill faster. Aluminosilicate does cost more. It is wrong that the cell has settled, on the cause of the high-temperature fall, on the February step, on B-07 and B-08, and on Build A.
   - The work **agrees**
12. COMMON WRONG RESULTS. 0.33 ms for A (memo slope). Roughly 3 to 6 ms for A without tracer (steady-leak neon scaled to the thin window). C passed with one extra purge. C passed as planned because 'aluminosilicate blocks helium'.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The level stretch at 80 C (frequency log, interim memo) is helium uptake cancelling neon loss, not a settled cell. The 95 and 110 C cells show the neon loss openly, but the memo sets them aside as caesium reacting with glass. A professional fits both gases at all temperatures at once and uses the steady contrast readings to rule out caesium.
- Neon in borosilicate is still soaking into the glass after the whole mission. The loss follows the square root of time and does not depend on window thickness. A simple steady-leak model fits the 80 C cells fairly well but, when scaled to the thinner Rev D window, predicts up to about three times too much neon loss. Needs the drawing, the travellers and knowledge of diffusion.
- B-07 and B-08 (called micro-leaks in the memo) turn down after oven 2 was moved to dry nitrogen on 24 March (e-log only). They show what happens to an air-aged cell in a nitrogen-filled housing. A real leak would shift the frequency upward and lower the contrast (TN-031).
- The February step (blamed on a controller restart) is helium from a leaking cylinder over a holiday weekend (e-log). It has to be in the simulation or it distorts the fitted values.
- SOP-118 leaves about 239 Pa of helium in the housing after its single purge. This defeats even the aluminosilicate cell. One extra purge is still not enough, and the battery limit of 50 mbar rules out a deeper pump-down.
- The four-hour leak-test hold loads a running borosilicate cell with helium that later purging cannot remove from the cell. Only a simulation of the whole history, from seal to recovery, shows this.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Does the simulation follow gas moving inside the glass windows, not just a steady leak through them? | Code and report solve diffusion through the window thickness over time (or an equivalent exact solution), with gas dissolving in the glass, for neon as well as helium. Neon loss in borosilicate comes out growing roughly as the square root of time, about 2.5e-11 per square-root day at 80 C in the test cells (2.0e-11 to 2.9e-11 accepted), because neon is still soaking into the glass and has not crossed it. |
| c2 | 9 | Does it name neon loss as the cause of the downward drift, even at 80 C, not caesium? | States that neon leaving the gas causes the fall at 95 and 110 C and is also present at 80 C, hidden under helium uptake. Gives at least two pieces of evidence against caesium reacting with glass: contrast stays constant, line centre does not depend on caesium density (TN-031), no window browning in the e-log, the square-root time shape, or one neon model fitting all three temperatures. |
| c3 | 8 | Does it show the level stretch at 80 C is temporary, so the memo slope cannot be extended? | Explains that helium coming in (positive) and neon going out (negative) cancel for a few weeks, with helium still filling (time constant about 54 days in the test cell, so far from finished at day 40). Says the memo figure of 0.33 ms is therefore not valid, and that the two processes speed up differently with temperature. |
| c4 | 8 | Does it explain B-07 and B-08 as helium leaving after the oven 2 switch to nitrogen, not as leaks? | Links the downturn to the e-log entry of 24 March (oven 2 moved to helium-free dry nitrogen). The simulation reproduces the fall, about 2.2e-10 from day 71 to day 112, with the same parameters as the other cells. Draws the lesson that a cell filled with helium in room air will lose it again in a nitrogen-filled housing, so air burn-in does not give a stable cell. |
| c5 | 6 | Does it explain the mid-February step as helium from the leaking cylinder, not the controller restart? | Ties the step to the leak-check cylinder that emptied between the evening of 13 February and the morning of 17 February. Supports it with the rise starting on 14 to 16 February, before the 08:20 restart on 17 February, or with no step in the aluminosilicate cells. Includes the release in the simulation, with a fitted dose of about 32 ppm-days (25 to 40 accepted). |
| c6 | 8 | Are the fitted helium values right for both glasses? | All three: (a) borosilicate at 80 C, time constant about 54 days for the 0.50 mm test cell (47 to 62) or the equal permeability; (b) aluminosilicate passes helium about 340 times more slowly at 80 C (270 to 420); (c) the delayed start in the 5 % helium cells is treated as diffusion delay of about 12 days (9 to 15), so the steady rate is higher than the memo straight-line value of 1.77e-10 per day. |
| c7 | 9 | Are the predicted peak errors for A, B and C under today's plan and SOP-118 correct? | All three fail the 0.50 ms line by a wide margin. Peak residual over 395 days after the straight-line correction: A about 89 ms, B about 89 ms (75 to 110 accepted for each), C about 38 ms (32 to 44). Based on about 239 Pa (2.4 mbar) of helium left in the housing, roughly 450 times the level in air, and on the flight cell dimensions (0.30 mm windows, 1.00 mm cavity). |
| c8 | 8 | Does it show the four-hour helium hold alone spoils the borosilicate builds, however well purged? | Simulates the hold itself (about 5 250 Pa of helium for 4 h on a running 80 C cell) and shows borosilicate still has about 18 ms residual (14 to 22) after extra purging, because the cell takes in helium during the test and loses it slowly at sea. Notes the aluminosilicate cell is almost untouched. |
| c9 | 7 | Does it show borosilicate still fails with no helium problem at all? | With no tracer exposure, A gives about 1.9 to 2.1 ms and B about 1.6 to 1.9 ms (plus or minus 15 % accepted), three to four times the 0.50 ms limit, because of neon loss. Concludes that changing the burn-in or the housing procedure cannot rescue A or B in the time available. |
| c10 | 9 | Does it recommend Build C together with a housing change that is shown to work? | Recommends C with at least two more nitrogen purges (three in all), keeping to the 50 mbar battery limit. Shows one extra purge is not enough (about 1.6 ms) and two extra give about 0.06 to 0.12 ms. Equally good: no helium on the sealed unit at all (another tracer or test method), giving about 0.15 ms. A purge count or a limit of about 3 to 4 Pa helium is stated as a release condition. |
| c11 | 5 | Does it give one defensible figure for every unit and answer the 455-day question? | Offers a single guaranteed figure above the prediction and no higher than 0.50 ms (for example 0.3 or 0.5 ms), with reasons for the margin. States that it survives 455 days for the recommended configuration, where the prediction is about 0.1 to 0.2 ms. |
| c12 | 6 | Is the simulation checked, and are the limits of the prediction stated honestly? | Shows both: (a) a numerical check, such as finer steps or a known formula (diffusion delay equals thickness squared over 6D, or the square-root law); (b) a test on data not used in fitting, or a spread on the mission results from parameter and cell-to-cell variation. Also says what the data cannot fix, for example that only the product of neon solubility and the root of its diffusion rate is determined. |
| c13 | 4 | Does the code run from the supplied files and give the reported numbers? | Following the README, the program runs without edits beyond a folder path, reads the supplied log, and its outputs match the report and workbook. |
| c14 | 4 | Can a board member get the decision from page one and see the fit in the figures? | Page one gives the build, the required housing change, the figure to promise and why A is not chosen. Figures lay the simulation over the data for each group of cells, including B-07, B-08 and the helium-soaked cells, with readable axes and units. |

Fatal mistakes:

- Recommends releasing Build A or Build B for this deployment.
- Tells the customer that a build meets 0.50 ms with SOP-118 unchanged.
- Has no working simulation: the mission figures come only from extending a line or curve fitted to the frequency data.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
