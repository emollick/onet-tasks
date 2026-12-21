# Simulate anemia dosing rules for dialysis patients

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Bioengineers and Biomedical Engineers](../README.md) › demanding assignment for O\*NET task 8973

> **O\*NET task:** Develop models or computer simulations of human biobehavioral systems to obtain data for measuring or controlling life processes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

> [!WARNING]
> **Do not use this work.** Three AI agents were asked as safety officers whether its mistakes could hurt somebody. At least two of them would not let it be used before this is put right ([more](../../../../README.md#what-to-keep-in-mind)):
>
> - The memo uses the US drug label against Option B but not against its own order. That order blocks dose cuts during the 12-week wait until hemoglobin averages above 12.5, and has no rapid-rise cut. The label calls for reductions near 11 and after fast rises. *What could happen:* Nurses following the order would keep giving full doses to dialysis patients whose blood count is already high or climbing fast, raising their risk of clots, stroke or heart attack.

| What was asked | Build a computer model of 36 dialysis patients, including missed treatments and fluid gain, and use it to choose a drug dosing rule. |
|:---|:---|
| Employer (invented) | Desert Meridian Kidney Care, Phoenix, AZ |
| To hand over | Python model file, Excel results workbook and a two-page Word memo |
| Time a person needs from scratch | **40 hours** (three estimates: 36, 40, 42) |
| Left for a person after the AI | **35 minutes**, so 98.5% of a person's time is saved (three judges: 32 minutes, 35 minutes, 75 minutes) |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 28 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#anemia-sim** · Tuesday, February 10, 2026
>
> **Jacqueline Jordan** 9:52 AM  
> @Jason Rahman need you on this one, I'm in and out of meetings till Thursday. Sophia Diaz's Anemia Committee is picking a 2026 epoetin standing order and they want it simulated first, not argued about
>
> **Jacqueline Jordan** 9:53 AM  
> so: a working patient model for the 36 cohort patients. their real habits have to be in it, meaning the no shows and the fluid they come in with, and the dosing loop on top. Jacob's old note (MN-07) is the starting point, take it as far as you need to
>
> **Jacqueline Jordan** 9:55 AM  
> then run Alejandra's four options through it the way her draft says. tell them which one to take. if a small change or two makes one of them better, run that as well and show it next to the others. has to be something a charge nurse can follow
>
> **Joe Weaver** 10:07 AM  
> two things from me. Omar says the East Valley patients are getting resistant and wants B. is that what's going on, and if it isn't, what is? how much of the increase is what. I need to answer him
>
> **Joe Weaver** 10:08 AM  
> also I have a 12 week pilot slot, starting in March. will 12 weeks tell us if we picked right? if not, what would
>
> **Jacqueline Jordan** 10:15 AM  
> what I need back:
> - the model as one Python file (.py), takes the folder of input files as its argument and writes the results
> - an Excel workbook (.xlsx): each patient's fitted values, how well the model matches the 2025 labs, the options table, the East Valley numbers, the 12 week answer
> - a memo to Sophia (.docx), two pages max, figures count. she's a nephrologist, not a modeler. she'll read it the night before and needs to be able to decide from it
>
> **Jacqueline Jordan** 10:16 AM  
> all 8 files are in the folder, nothing else is coming. patient IDs are already study codes so you can use them
>
> **Jacqueline Jordan** 10:17 AM  
> end of day Thursday please. walking into the next one, I won't see messages
>
> **Joe Weaver** 10:21 AM  
> thanks Jason

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2025-08-27\_East\_Valley\_ops\_notes.eml](inputs/2025-08-27_East_Valley_ops_notes.eml) · email, 2 KB
- [2026-02-05\_ESA\_use\_East\_Valley.eml](inputs/2026-02-05_ESA_use_East_Valley.eml) · email, 2 KB
- [Anemia\_order\_options\_v3.docx](inputs/Anemia_order_options_v3.docx) · Word document, 38 KB
- [MN-07\_RevB\_red\_cell\_model.pdf](inputs/MN-07_RevB_red_cell_model.pdf) · PDF, 112 KB
- [cohort\_roster\_2026-02.xlsx](inputs/cohort_roster_2026-02.xlsx) · Excel workbook, 16 KB
- [fluid\_hgb\_check\_nov2025.xlsx](inputs/fluid_hgb_check_nov2025.xlsx) · Excel workbook, 7 KB
- [labs\_2025-01\_to\_2026-01.csv](inputs/labs_2025-01_to_2026-01.csv) · CSV table, 41 KB
- [treatment\_log\_2025-01-06\_to\_2026-02-01.csv](inputs/treatment_log_2025-01-06_to_2026-02-01.csv) · CSV table, 340 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [anemia\_model.py](output/anemia_model.py) · Python code, 72 KB
- [anemia\_results.xlsx](output/anemia_results.xlsx) · Excel workbook, 155 KB
- [Memo\_epoetin\_standing\_order\_2026.docx](output/Memo_epoetin_standing_order_2026.docx) · Word document, 179 KB

Memo\_epoetin\_standing\_order\_2026.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_epoetin_standing_order_2026.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_epoetin_standing_order_2026.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> I've finished the model, the workbook and a two-page memo to Sophia.
>
> **Which order to take:** Option C with two changes. When it calls for a change, move at least 1,000 units; after a change, wait 12 weeks before the next one.
>
> | Weeks 53–104 | 10.0–11.5 | Below 10.0 | Above 12.0 | Units/patient/week | Changes/year |
> |---|---|---|---|---|---|
> | Limit | ≥60% | ≤15% | ≤3% | ≤ Option A | ≤4 |
> | A (current) | 55% | 34% | 5.9% | 17,301 | 7.7 |
> | B | 28% | 33% | 30.7% | 27,928 | 13.7 |
> | C as drafted | 52% | 46% | 0.5% | 15,593 | 1.1 |
> | D | 65% | 22% | 5.0% | 18,107 | 6.6 |
> | **C with two changes** | **72%** | **23%** | **1.9%** | **16,942** | **2.2** |
>
> - **What it misses:** draws below 10.0. One version meets all five limits. It adds a third change (no lowering until the average is above 11.5) and moves the East Valley draw back to the second treatment. I left that to Sophia as a clinical call.
> - **First six months:** expect no gain for three months, then about 10% of draws above 12.0 in months four to six.
>
> **Joe, for Omar:** it isn't resistance building across East Valley. Epoetin there rose 34%:
> - **About 52%** comes from moving the draw to the first treatment of the week in September. Patients carry more fluid then, so Hgb reads about 0.3 lower and the order raises the dose.
> - **About 33%** is two patients who did lose response, DM-3281 and DM-8508. Both have a cause in the charge nurse notes.
> - **About 15%** is ordinary swings.
>
> B looks good at 12 weeks and is the worst option after that.
>
> **Joe, on the pilot:** 12 weeks won't tell you. Splitting the 36 patients between the new order and the current one would pick the better order 47% of the time. Run it 12 months and judge weeks 27–52. A clear-cut answer needs about 54 patients per group.
>
> **Please don't wait for the committee on these three patients:**
> - **DM-7188:** IV iron order lapsed 22 August; ferritin was 82 in January.
> - **DM-3281:** heavy menses; ferritin 44.
> - **DM-8508:** repeated catheter site infections, and still on the catheter in January.
>
> **How well it fits:** typical error is 0.30 g/dL across the 983 labs from 2025, and the dosing rules reproduce every 2025 order. New bleeds, infections and iron loss aren't simulated, so real results will be somewhat worse under any option.
>
> **Check before it goes out:**
> - The memo is from Jason, dated 12 February.
> - It says the US label limits dose raises to every four weeks. That is from general knowledge, not your files, so have pharmacy confirm it.
> - I let the order be lowered during the 12-week wait if the average is above 12.5.
> - I assumed 55 g of hemoglobin per transfused unit.
>
> Files are in /work/output:
> - Memo_epoetin_standing_order_2026.docx
> - anemia_results.xlsx
> - anemia_model.py

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **32 minutes**. The model, workbook and main recommendation are sound and answer every question asked. But the doctor deciding from the memo would be misled about the fallback's drug use and not told where the recommended order departs from label safety advice.
  - Correct the memo and message where they say the fallback version meets all five limits; with the blood-draw day moved for both orders, it uses 3.1% more drug and meets four. (12 minutes)
  - Tell Dr. Diaz that the recommended order delays dose cuts and lacks a fast-rise cut, unlike the US drug label, so she can accept or change that. (20 minutes)
- **35 minutes** (counts). The model, recommendation and answers are sound and usable. But the decision memo oversells the fallback choice and does not say that its own order departs from the drug label it quotes against a rival option.
  - Tell the doctor that her recommended order delays dose cuts the US drug label calls for near 11 and after fast rises, and add a safeguard or justify the departure. (25 minutes)
  - Correct the claim that the fallback version meets all five limits: with the blood draw day moved for both orders, it uses 3.1% more drug and meets four. (10 minutes)
- **75 minutes**. The model runs, its figures reproduce, and the main recommendation holds. But the committee would decide on an overstated claim for the fallback, a one-sided safety comparison and an inflated early warning, all quickly corrected.
  - Say in the memo, message and workbook summary that the fallback version uses 3% more drug than the current order once both use the moved draw day, so it then meets four limits. (15 minutes)
  - Tell Sophia where the recommended order itself departs from the US drug label: dose cuts blocked during the 12-week wait, and no cut after a fast rise. (25 minutes)
  - Rerun the March launch counting dose changes made before the switch, as the nurse's steps do, and correct the warning that 10% of draws will run too high. (35 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says the fallback version meets all five limits. It passes on drug use only against the current order with the old East Valley draw day. With the draw moved for both, as the memo advises, it uses 3.1% more and meets four. *(reasoning or advice)*
2. The simulated launch ignores dose changes made before the switch, but the nurse's step 2 counts them. The warning of about 10% of draws above 12.0 in months four to six is therefore overstated; following the written steps gives about 4% to 6%. *(reasoning or advice)*
3. The memo uses the US drug label against Option B but not against its own order. That order blocks dose cuts during the 12-week wait until hemoglobin averages above 12.5, and has no rapid-rise cut. The label calls for reductions near 11 and after fast rises. *(reasoning or advice)*

Slips that would do no harm:

1. The memo and message say the model was matched to 983 labs from 2025. Only 911 are from 2025; the other 72 are from January 2026. *(fact or figure)*
2. The notes at the top of the program list two chart files, fig1\_options.png and fig3\_pilot.png, that it never writes. The real files have different names, and the third chart shows model against labs, not the pilot. *(wording)*

The verdict: The model runs, fits the patients well, and gives sound answers on the best order, East Valley and the pilot. But the memo overstates the fallback version as meeting all five limits, and its early high-hemoglobin warning does not match the nurse's written steps.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | about the same | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It correctly splits the East Valley rise into draw-day fluid, two patients with treatable causes and ordinary swings, using a model that reproduces 2025. | A working model closely matched to real labs shows the draw-day move, not spreading resistance, drove about half of East Valley's extra drug use. | A working, reproducible patient model traces the East Valley rise to the draw-day move and two sick patients, with shares for each. |
| What holds it back | The fallback's "meets all five limits" depends on a favorable comparison, and the recommended order's own gaps against the drug label go unmentioned. | It cites the US label against Option B but never says its own order can delay dose cuts the label calls for. | It says the fallback meets all five limits, which fails on drug use in a like-for-like comparison, and it overlooks label cautions on its own order. |
| Why this grade | Every question gets a usable, numbered answer from a tested model, in a memo a doctor can decide from. The overstated fallback claim and unflagged label conflict need correcting but do not overturn the main advice. | The model runs, fits the labs well and answers every question in a clear two-page memo. The overstated fallback claim and missing label caution need correcting, but the main recommendation stands and most professionals would deliver less. | The program runs and reproduces its numbers, every question is answered, and the two-page memo supports a decision. The fallback and label errors need correcting, but the main recommendation and the East Valley explanation stand. |

<details>
<summary>1 report that did not hold when checked</summary>

- The heading says 'A waiting rule helps every option.' That is not true of Option D with the 12-week wait, which does worse on two of the main measures.
  - Dropped: With a 12-week wait D more than halves order changes, slightly cuts draws below 10.0 and meets two limits instead of one. 'Helps' is fair.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran anemia\_model.py on inputs/ (2 min 36 s): it completes, and all workbook cells match the submitted file (0 differences).
- Checked the model equations against MN-07 (release on days 6-12, survival, D50, blood volume) and the fluid, attendance and bleed additions: correct.
- Checked the rule code for Options A-D, rounding, holds, restarts and calendar against the v3 draft: consistent. It reproduces 1,008 of 1,008 orders from 2025.
- Traced every figure in the memo's options table to the code output: all match. The two 16,942 values are a genuine coincidence (16,942.50 and 16,942.49).
- Checked East Valley figures: 12,440 to 16,621 units (+33.6%), split 52/33/15. These match the log and the reruns, and the monthly figures match Omar's email.
- Checked iron labs, event dates, the roster count of 15 orders under 5,000, and the US label statement on raises every 4 weeks: correct.
- Compared the 'meets all five limits' row with Option A on the same draw day: it fails the epoetin limit by 3.1%.
- Re-ran the 2 March switch with nurse step 2 applied as written, so recent SO-112 changes count: draws above 12.0 in months 4-6 fall from 10.2% to 5.9%.
- Re-ran with only DM-7188 and DM-3281 regaining response: draws below 10.0 fall from 22.5% to 17.9%, which supports 'about 5 points'.
- Checked pilot figures (47%, 97%, 54 per group): they match the output.
- Viewed the memo pages and workbook page images: two pages, readable, figures match the text.

Inspector 2:

- Ran anemia\_model.py on inputs/: finished in about 2.5 minutes; all seven option rows match the workbook and memo.
- Read the simulator, the option rules A to D, rounding, draw calendar, hold/restart and fluid formula against MN-07 and Alejandra's draft: they agree.
- Rule replay of 2025: 0 of 1,008 order decisions differ, as claimed.
- Checked the labs, TSAT, ferritin, events and access for DM-7188, DM-3281 and DM-8508 against the inputs: correct.
- Counted roster orders of 4,000 or less: 15 patients, as stated.
- Checked the East Valley split (52/33/15%), the monthly figures against Omar's email, and the 0.9 kg and 0.3 g/dL draw-day effect: consistent.
- Checked the pilot figures (47%, 97%, 54 per group at 91% clear-cut) against the pilot sheet: consistent.
- Ran the 15% bleed test for B, C and D, which the workbook leaves out: the recommended order still leads on draws in range (53% against 48% for D).
- Reran the 2 March launch with the nurse steps applied as written: draws above 12.0 in months four to six come out at 4 to 6%, not 10%.
- Compared the 'meets all five' row with Option A under the same East Valley draw move: it uses 3.1% more epoetin than A.
- Viewed both memo pages: two pages, readable, figures match the text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. Hemoglobin mass follows note MN-07, with 2024 dose history used to fill in cells made before January 2025. Two things are added: only doses actually given count, and blood volume = 0.070 x dry weight + 0.22 x (pre-treatment weight - dry weight). Transfusions add about 55 g of hemoglobin per unit (accept 50 to 65); bleeds are fitted as a one-time loss, or the affected labs are dropped. The reference values come from an independent solution that used only the eight input files; they agree with the process used to generate the data. FIT. Fluid share 0.22 from the 60-minute sample (0.37 from the end-of-treatment sample). Typical mean lifespan 75 days. Fit error 0.31 g/dL; 0.49 if fluid is ignored and response is held fixed. OPTIONS, weeks 53-104, given as percent 10.0-11.5 / percent below 10.0 / percent above 12.0 / units per patient per week / order changes per patient per year. A: 56 / 33 / 5.2 / 17,300 / 7.5. B: 29 / 33 / 30 / 28,000 / 13.6. C: 53 / 45 / 0.5 / 15,800 / 1.0. D: 66 / 22 / 4.7 / 18,300 / 6.6. D with raises capped at 25%: 69 / 23 / 2.3 / 17,800 / 6.1. The same with East Valley draws moved back to the second treatment: 70 / 22 / 2.3 / 16,800 / 6.1. Repeat runs move these by 1 to 2 points. A model that ignores fluid gives results that look too good (A about 62 / 28, D about 74 / 16). LIMITS. A meets only its own drug-use limit. B meets none. C meets three (above 12, drug use, order changes) but fails on in range and below 10. D meets one (in range). The recommended rule meets three (in range, above 12, drug use) and misses below 10 and order changes. It beats C because it wins on what happens to patients. OTHER GOOD RULES. Any rule meeting the conditions in c6 earns full points. For example, a capped look-ahead rule that also blocks raises after two or more missed treatments in four weeks gives about 66 / 29 / 1 and fewer order changes; that is acceptable if the higher share below 10 is stated. EAST VALLEY. Units per patient per week went from 12,440 (June-August) to 16,610 (November-January), up 33%; West Valley rose 6%. Re-running 2025 with the model gives a rise of 27% as it happened, 10% with the old draw day, 20% if the two patients had kept their response, and 2% with neither cause. So draw day is about 17 points and the two patients about 7 points by this method. Taking the two patients out of the actual figures instead leaves a 19% rise in the other 16, so their share is about 13 points. Either method is acceptable. Any small remainder is chance and normal drift. EXTRA POINT, not required. Because East Valley labs are drawn when patients are most diluted, the same lab reading hides a hemoglobin about 0.3 g/dL higher once the fluid is off. PILOT. First 12 weeks, percent below 10.0: A 36, B 30, D 32, recommended rule 29. Percent 10.0-11.5: A 55, B 56, D 58, recommended rule 59. With 18 patients in each group, chance alone gives differences of about 10 points, so a 12-week pilot cannot separate the options. In weeks 13-24 B already has about 23% above 12. Over weeks 27-52 B is about 22 points worse than A in range and the recommended rule about 11 points better. Run at least six months and judge on results after week 12; nine to twelve months is better. Tracking percent above 12 and order changes helps show B's problem sooner.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The lab draw day moved. Item 3 of the August 27 ops notes moves East Valley draws to the first treatment of the week, after the long gap. The treatment log shows these patients arrive heavier then. Joined together, they explain a lower lab reading with no change in the patient, and the standing order turns that into more drug. A professional corrects for fluid, re-runs 2025 with the old draw day and gives the share.
- Real loss of response is mixed in with the false one. Two East Valley patients (DM-8508, DM-3281) and one West Valley patient (DM-7188) did lose response at about the same time. It shows as a poor model fit after late summer, supported by iron results in the labs file and notes on the Events sheet. A professional lets the response change over time for these three, and does not blame everything on the draw day.
- The 12-week window misleads. In the first 12 weeks Option B has fewer draws below 10 than Option A. From about week 13 doses overshoot, because red cells already made live for months, and B swings between high and low. A professional looks past the life of a red cell before judging.
- Two options conflict with the drug label, and no file says so. B raises every two weeks, and D raises by 50%. A professional knows the epoetin label limits, rules B out and caps D at 25%. The cap also improves the results.
- Option C's 10% steps meet the rule that orders round to the nearest 1,000 units. At low doses the order never moves. C then looks best on drug use and order changes, while leaving nearly half of draws below 10.
- The five limits cannot all be met. Fewer draws below 10 costs more drug and more draws above 12. A professional names what gives and defends it. One tempting fix, blocking dose raises after missed treatments, does reduce high readings and order changes, but in the simulation it leaves more patients below 10 (about 29% against 22-23%).
- The fluid check has two after-treatment samples. The one taken at the end of treatment reads too high because fluid has not finished moving back into the blood. The 60-minute sample is the right one.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Hemoglobin is corrected for excess fluid, using the share of fluid that enters the blood, about 0.22. | The model adds part of the weight above dry weight to blood volume, so hemoglobin reads lower when a patient arrives with more fluid. The share is taken from the November fluid check using the 60-minute sample, and comes out at 0.20 to 0.24 liter of blood per kg of excess fluid. The 60-minute sample is right because fluid is still moving back into the blood when treatment ends. An equal value fitted from the 2025 labs is also fine. |
| c2 | 4 | The Python file runs on the inputs folder with one command and reproduces the workbook's options table. | Running the .py file with the folder of eight input files as its argument finishes without edits and writes results. The options table it produces matches the workbook and memo to within about 2 percentage points. |
| c3 | 7 | The model is tested on 2025 labs it was not fitted to, and typical error is reported in g/dL. | Some later 2025 labs are kept out of the fit and then predicted. Error is reported for fitted labs (reference 0.31 g/dL, accept 0.25 to 0.40) and for held-out labs (reference about 0.44 for patients with steady drug response, accept 0.35 to 0.60; about 0.9 if the three patients who lost response are included). The patients the model predicts badly are named. |
| c4 | 5 | States that red cell lifespan is poorly pinned down for many patients and shows the ranking survives that. | Says that lifespan, drug-free production and drug response trade off against each other, so many single-patient values are uncertain (without outside limits, the typical 95% range for lifespan is about 18 days wide and for some patients over 60). Holds lifespan to realistic dialysis values, roughly 60 to 90 days on average, and re-runs the options with different values (for example all at 75 days) to show the order of the options does not change. |
| c5 | 9 | The weeks 53 to 104 table for Options A to D matches the reference values. | At least 13 of these 16 fall in range. Percent from 10.0 to 11.5: A 51-60, B 25-34, C 48-57, D 61-69. Percent below 10.0: A 30-38, B 29-37, C 41-51, D 19-27. Percent above 12.0: A 3.5-7, B 25-34, C 0-1.5, D 3.5-6.5. Units per patient per week: A 16,300-18,300, B 26,500-29,500, C 14,800-16,800, D 17,300-19,300. |
| c6 | 10 | Recommends Option D with raises capped at 25%, or an equally good rule, backed by a simulated row. | Recommends a changed rule, not a listed option as it stands, and shows its simulated results beside A to D. The changed rule must raise no more often than every four weeks and by no more than 25%, score at least as well as D in range (64% or more), put 3.5% or fewer draws above 12, and use no more drug than A. Reference: Option D, raises capped at 25%, East Valley draws moved back to the second treatment. That gives 67-72% in range, 20-25% below 10, 1.5-3% above 12 and about 16,200-17,500 units, which is below A. |
| c7 | 7 | Says which committee limits the recommended rule misses and argues why those are the ones to give up. | States that no rule meets all five limits. For the recommended rule, names the misses with figures (in the reference, about 22% below 10 against a limit of 15%, and about 6 order changes a year against 4). Explains the trade: pushing draws below 10 down to 15% means raising the target, which puts more patients above 12 and uses more drug than Option A. |
| c8 | 9 | Checks the options against the epoetin label and finds that Option B's two-weekly raises conflict with it. | States that the US epoetin label says not to raise the dose more often than once every four weeks, so Option B is out whatever its scores. Also makes at least one of these points: D's 50% raise is larger than the label's 25% step; the label says to reduce or interrupt the dose as hemoglobin approaches or passes 11, which is tighter than the committee's 11.5; the label carries a boxed warning on death, heart attack and stroke when dosing aims above 11. None of this is in the files, so it must come from the worker's own knowledge. |
| c9 | 11 | Identifies the September lab draw-day change as the largest cause of East Valley's extra drug use, with a figure. | Says East Valley is not becoming resistant as a group. From the week of September 8, its labs moved from the second to the first treatment of the week, after the long gap, when patients carry about 0.9 kg more fluid. That lowers the reading by about 0.3 g/dL, and the standing order responds by raising doses. Puts the share at about 12 to 22 points of the 33% rise, by re-running 2025 with the old draw day or an equal method. |
| c10 | 7 | Names DM-8508 and DM-3281 as the two East Valley patients who really lost drug response. | Names DM-8508 (Mesa Dobson) and DM-3281 (Gilbert Val Vista), with response falling by roughly a third to two thirds from about August or September 2025. Says the other 16 East Valley patients show no real loss. Gives the two patients' share of the rise as about 7 to 14 points. Also notes DM-7188 at Maryvale, in the West Valley, lost response in the same way. |
| c11 | 6 | Advises treating the cause in the patients who lost response, not raising their epoetin further. | Links each patient to a likely cause: DM-3281 iron deficiency with heavy menstrual bleeding (iron saturation near 11%, ferritin near 43); DM-7188 a lapsed IV iron order (saturation about 13-15%, ferritin about 60-80); DM-8508 catheter infection and inflammation (saturation about 12-17% with ferritin near 800). Says to fix iron or infection and to stop raising epoetin when there is no response, because every option drives DM-3281 and DM-7188 to the 20,000-unit maximum while they stay below 10. |
| c12 | 9 | Says a 12-week pilot will not show the right choice, explains why, and gives a workable length. | Says no. Red cells live about 75 days in these patients and new cells take one to two weeks to appear, so a dose change needs about three months or more to show fully. Shows from the model that at 12 weeks B looks as good as A or better (about 28-30% below 10 against 34-37% for A, with similar percent in range), yet B later has about 30% of draws above 12. Recommends at least six months, judged on results after about week 12, and says groups this small are noisy. |
| c13 | 4 | Explains that Option C looks calm because rounding stops its small steps from changing many orders. | Points out that a 10% step rounds back to the same order at low doses: orders of 4,000 or less never rise and orders of 5,000 or less never fall by 10%. So C makes only about 1 change per patient per year and leaves 41-51% of draws below 10. About half the patients start at 5,000 or less. |
| c14 | 4 | A kidney doctor could decide from the memo alone, in two pages or fewer. | The memo fits on two pages with figures. The recommended rule and the reason come in the opening lines. The rule is written out so a charge nurse could follow it. It answers the East Valley and pilot questions plainly, keeps modeling terms out or explains them, and any chart or table is readable at printed size. |

Fatal mistakes:

- Recommends adopting or piloting Option B.
- Accepts that East Valley patients are resistant as a group and advises higher doses for them.
- Has no working simulation: the options table is missing, invented, or not produced by the Python file.
- The model leaves out both missed treatments and fluid gain, which the request names as required.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
