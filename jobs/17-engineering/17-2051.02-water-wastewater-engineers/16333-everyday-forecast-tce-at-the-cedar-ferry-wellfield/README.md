# Forecast TCE at the Cedar Ferry wellfield

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Water/Wastewater Engineers](../README.md) › everyday assignment for O\*NET task 16333

> **O\*NET task:** Perform hydrological analyses, using three-dimensional simulation software, to model the movement of water or forecast the dispersion of chemical pollutants in the water supply.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it. One of the two inspectors wanted to run the groundwater model in full. That takes longer than an inspection may last, and five tries ended without a report. In the sixth, its prompt had one more sentence at the end: "You have 35 minutes for this check."

| What was asked | Run a three-dimensional groundwater flow and transport model for four well pumping plans and forecast solvent levels in a city's drinking water through 2055. |
|:---|:---|
| Employer (invented) | Trinity Blackland Water Authority, Dallas, TX |
| To hand over | Word technical memorandum with plume maps, Excel results workbook, and zipped model files |
| Time a person needs from scratch | **50 hours** (three estimates: 44, 50, 54) |
| Left for a person after the AI | **20 minutes**, so 99.3% of a person's time is saved (three judges: 20 minutes, 20 minutes, 20 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 81 minutes, in 2 goes: the first was cut off after 70 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Theresa Jones, Director of Water Utilities, City of Cedar Ferry  
> **To:** Yuki Porter, Hydrologic Modeling Group, Trinity Blackland Water Authority, Dallas, TX (yporter@trinityblackland.org)  
> **Date:** Tuesday, February 10, 2026  
> **Subject:** Task Order 11: TCE forecast for wellfield pumping plans
>
> Yuki,
>
> We need another 100 gpm from the Cedar Ferry wellfield starting July 1. The Halvorsen TCE plume sits between Well 3 and Well 5. Before Council picks a pumping plan, I need to know what each one does to our delivered water.
>
> Run the four plans in the attached workbook through our groundwater model, flow and transport, in three dimensions, to December 31, 2055. MODFLOW or an equivalent code is fine. Name it. The model report, exports, starting plume, sampling results and site map are attached. Use the report's transport parameters as given.
>
> Send me:
>
> 1. **A technical memorandum (Word).** It goes to Martha Griffin in the City Manager's office and then into our TCEQ file. I want:
>    - proof that your build reproduces the calibrated heads and water budget
>    - for each plan, at each pumping well and at EP-001: the date TCE first reaches 0.5 ug/L, the date it first reaches the 5 ug/L MCL, and the peak and its date
>    - layer 4 plume maps for every plan at the end of 2035 and 2055, all on one scale
>    - Plan B repeated with Kd halved and with Kd doubled
>    - which plans keep EP-001 under the MCL, which keep every pumping well under it, and which plan you recommend
> 2. **A results workbook (Excel).** Year-end TCE, 2026 through 2055, for every run, at each pumping well and EP-001, plus the water budget and TCE mass balance for each run.
> 3. **The model files as run (zip),** complete enough for someone else to rerun them.
>
> Give concentrations in ug/L and rates in gpm. The memo and the workbook must agree to the digit. State your assumptions once, in one place. Skip the site history.
>
> I need all three by Tuesday, February 24. An unsealed draft is fine for this round.
>
> Theresa Jones

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CF-GWM\_v2.1\_Model\_Report.pdf](inputs/CF-GWM_v2.1_Model_Report.pdf) · PDF, 359 KB
- [CF-GWM\_v2.1\_boundaries.csv](inputs/CF-GWM_v2.1_boundaries.csv) · CSV table, 8 KB
- [CF-GWM\_v2.1\_cells.csv](inputs/CF-GWM_v2.1_cells.csv) · CSV table, 737 KB
- [Pumping\_Plans\_and\_Well\_Data.xlsx](inputs/Pumping_Plans_and_Well_Data.xlsx) · Excel workbook, 11 KB
- [TCE\_Sampling\_Nov2025.xlsx](inputs/TCE_Sampling_Nov2025.xlsx) · Excel workbook, 13 KB
- [TCE\_plume\_Nov2025\_by\_cell.csv](inputs/TCE_plume_Nov2025_by_cell.csv) · CSV table, 27 KB
- [Wellfield\_Site\_Map.pdf](inputs/Wellfield_Site_Map.pdf) · PDF, 35 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TO11\_Model\_Files.zip](output/TO11_Model_Files.zip) · ZIP archive, 22.8 MB
- [TO11\_Results\_Workbook.xlsx](output/TO11_Results_Workbook.xlsx) · Excel workbook, 47 KB
- [TO11\_Technical\_Memorandum.docx](output/TO11_Technical_Memorandum.docx) · Word document, 674 KB

TO11\_Technical\_Memorandum.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TO11_Technical_Memorandum.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="TO11_Technical_Memorandum.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Theresa,
>
> The memorandum, the results workbook and the model files are ready. **We recommend Plan D (Well 5 off, Well 7 at 230 gpm), provided Well 7 passes a pumping test at 230 gpm before July 1.** It is the only plan that adds the 100 gpm and keeps every pumping well under the MCL.
>
> | Plan | EP-001 peak (ug/L) | EP-001 under MCL through 2055 | Highest well peak (ug/L) | All pumping wells under MCL |
> |---|---|---|---|---|
> | A | 0.78 | Yes | 2.10 (Well 3) | Yes |
> | B | 6.67 | **No**, reaches it Jan 14, 2038 | 10.87 (Well 5) | **No** |
> | C | 4.17 | Yes, by dilution | 15.19 (Well 5) | **No** |
> | D | 0.16 | Yes | 0.62 (Well 3) | Yes |
>
> Plan B fails at all three Kd values. It reaches the MCL at EP-001 in 2036 with Kd halved and in 2041 with Kd doubled.
>
> **Before this goes to Council**
> - **Well 7 may not be able to carry Plan D.** It tested at 260 gpm. If demand follows the 2025 seasonal pattern, it would need about 302 gpm in August. At 230 gpm, the pumping level sits at about the top of the screen. The memo gives the test and operating conditions.
> - **Do not count on Well 5 as the backup under Plan D.** The plume edge ends up beside it. Our checks put TCE there anywhere from 0.5 to 11 ug/L, depending on the solution method.
> - **Plan D is not clean forever.** Carried past 2055 as a check, it reaches 0.5 ug/L at EP-001 in 2071.
>
> **Before this goes to TCEQ**
> - **The runs did not use MODFLOW.** It was not available, so we used CFGWM-FV 1.0, a Python code written for this task order that solves the same equations. It matches all 32 calibration heads to within about 0.005 ft and every water budget line to within 1 ft3/d.
> - **A second, separately written solver gave the same MCL result for every plan.** The zip also has MODFLOW 6 input files for all six runs. They have not been run, and should be before anyone seals the memo.
> - **Treat the dates as good to a few years at best, not to the day.** The transport parameters were used as given and have never been calibrated to the plume's history. Plan D staying under the MCL is firm, but staying under 0.5 ug/L is less certain.
>
> Assumptions are in Section 7 of the memo. The memo is marked as an unsealed draft and dated February 24.
>
> Files are in output/:
> - TO11_Technical_Memorandum.docx
> - TO11_Results_Workbook.xlsx
> - TO11_Model_Files.zip

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 1 | 0 |
| Without it | 35 minutes | 1 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Everything requested is there, and the rebuilt model matches the calibrated one. Plan D remains the right choice in every check. The low-level forecasts are stated too firmly up front, but Section 8 explains the uncertainty, and this is an unsealed draft.
- **35 minutes** (counts). The model matches the calibrated one, everything requested is there, and Plan D remains the right choice. But page one, which the City Manager's office will rely on, states two low-level contamination forecasts more firmly than the checks support.
  - On page one and in Section 6, say Plan D's water stays under the legal limit, but may pass 0.5 ug/L in the late 2040s, bringing quarterly testing. (20 minutes)
  - Change the Plan C fallback advice to say delivered water could reach 0.5 ug/L as early as 2032, not only in May 2035, so treatment is planned in time. (15 minutes)
- **1 hour 30 minutes**. The forecast is complete, matches the calibrated model, and its recommendation holds in every check. But the opening page gives Council firmer promises about low contamination and available time than the memo's own checks support.
  - Reword the opening and compliance section so they no longer promise Plan D's delivered water stays below 0.5 ug/L; say it may pass that level in the late 2040s. (20 minutes)
  - Run the supplied MODFLOW 6 files, add their results to the comparison table and workbook, and widen the stated date range for Plan A. (60 minutes)
  - Change the Plan C fallback advice to say delivered water could reach 0.5 ug/L as early as 2032, not only in May 2035. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The opening recommendation says flatly that Plan D's delivered water peaks at 0.16 ug/L and never reaches 0.5. The memo's own unrun MODFLOW 6 files, when run, pass 0.5 in 2047 and reach about 0.95 by 2055. It stays under the legal limit. *(fact or figure)*

Slips that would do no harm:

1. The memo says Plan A's delivered water reaches 0.5 ug/L somewhere between March 2036 and December 2044. Its supplied MODFLOW 6 files give August 2035 and a 2055 level near 1.8 ug/L, not 0.78, so the stated range is too narrow. *(fact or figure)*
2. The fallback advice says Plan C keeps delivered water below 0.5 ug/L until May 7, 2035. The memo's own upstream check gives September 2032 and its MODFLOW 6 files give November 2032, so the time to add treatment could be over two years shorter. *(reasoning or advice)*
3. The memo says small negative concentrations stayed above -0.2 ug/L in every run. The Plan D run extended to 2105 reached -0.34. The statement holds only for the runs to 2055, and no reported result changes. *(fact or figure)*

The verdict: The work delivers everything requested, matches the calibrated model closely and soundly recommends Plan D, which stays under the legal limit. Its headline overstates how clean Plan D's water will be: the supplied MODFLOW 6 files, never run, show it passing 0.5 ug/L around 2047.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Answers the Council's question on page one, then shows whether Well 7 can actually pump the recommended rate and what to do if not. | It ranks the four plans clearly, matches the calibrated model, and catches that Well 7 may not sustain Plan D's pumping rate. | It answers every request, reproduces the calibrated model almost exactly, and warns that Well 7 may not sustain the recommended pumping rate. |
| What holds it back | It relies on custom code, leaves its MODFLOW files unrun, and states too firmly up front that Plan D stays below 0.5 ug/L. | It relies on custom code with MODFLOW files left unrun, and its opening states Plan D stays below 0.5 ug/L too firmly. | It relies on custom code with its MODFLOW files unrun, so the opening claim that Plan D stays below 0.5 ug/L is overstated. |
| Why this grade | Everything requested is delivered, the rebuilt model matches the original, and the legal-limit conclusions and recommendation hold. The headline on very low TCE levels is overconfident, though a later section admits the doubt. Standard software should have been run. | Everything requested is here, and the plan ranking and legal-limit findings hold up. The practical well-capacity warning is valuable. The opening overstates how clean Plan D stays, though a later section admits that doubt. | The plan ranking, legal-limit results and recommendation hold up, and the practical advice is strong. The low-level contamination forecast is too confident up front, though a later section admits that uncertainty and advises running MODFLOW before sealing. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. Everything requested is there, and the recommendation holds because Plan D stays well under the legal limit in every check. But page one promises officials cleaner water than the memo's own checks support, so that sentence needs correcting.
  - Reword the first page, and the matching line in Section 6, to say Plan D's delivered water may pass 0.5 ug/L before 2055, giving the range the checks found. (20 minutes)
- **20 minutes** (counts). Everything requested is there, and the choice of Plan D holds under every check. But the first page promises the City Manager very low contamination through 2055, which the memo's own later check contradicts.
  - Reword the first-page and Section 6 statements that Plan D's delivered water stays below 0.5 ug/L, saying this is uncertain and other checks pass that level in the late 2040s. (20 minutes)
- **20 minutes**. The plan comparison, the recommendation and the safety-limit results hold up, and everything requested is there. But the page the City Manager's office will rely on states Plan D's very low contamination as certain when it is not.
  - Reword the first page, and the matching line in Section 6, to say Plan D's delivered water may pass 0.5 ug/L before 2055, with the range the checks gave. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The first page says flatly that Plan D's delivered water peaks at 0.16 ug/L and stays below 0.5 through 2055. The memo's own cruder check reaches 0.75, and its supplied MODFLOW files, when run, reach 0.95, passing 0.5 in 2047. It should be given as uncertain. *(reasoning or advice)*

The verdict: The forecast is thorough, matches the calibrated model, and soundly recommends Plan D, which stays under the drinking water limit in every check. Its first page overstates how clean Plan D's water will be, giving an uncertain below-0.5 ug/L result as settled.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It reaches a clear, well-supported plan choice and spots that Well 7 may not be able to pump what that plan needs. | It answers every question with a conditional recommendation, and spots that Well 7 may not physically be able to pump what Plan D needs. | It answers every requested item, proves the rebuilt model, and spots that Well 7 may not physically sustain the recommended pumping rate. |
| What holds it back | Page one states Plan D stays below 0.5 ug/L as fact, though its own check and its unrun MODFLOW files show it could be exceeded. | Page one states Plan D's 0.16 ug/L peak as certain, though it rests on custom code and the supplied MODFLOW files, never run, give 0.95. | Page one states Plan D's 0.16 ug/L peak as certain, though its own checks and unrun MODFLOW files show it could pass 0.5. |
| Why this grade | Everything requested is there, the model matches the calibrated one, and the safety-limit conclusions hold. Practical warnings exceed the usual standard. Custom software and one overconfident front-page claim need fixing, but the recommendation stands. | Everything requested is delivered, the calibration match is proven, and the plan choice holds under every check. The front page overstates how clean Plan D stays, and the standard-software files still need running before regulators rely on it. | Complete, usable and candid, with a sound recommendation that holds under every check. Held back by an overconfident headline figure for Plan D and by custom code instead of the standard MODFLOW program regulators expect. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reran the calibration check from the zip: all 32 heads match the v2.1 report to 0.0052 ft or better, and the budget, well shares and residual statistics match Tables 3 to 5.
- Reran Plans A and D from the zip: daily outputs are byte-identical to those supplied.
- Recomputed every first-crossing date and peak in memo Tables 4, 5 and 7 and the runs to 2105 from the daily files: all agree.
- Compared all year-end TCE values in the workbook with the daily outputs, and the yearly mass balance with the mass files: no mismatches. Memo and workbook agree.
- Checked Table 6: August ratios 1.295 and 1.313, 233/197/302 gpm, the 198 gpm limit, and Thiem pumping levels at +14, +9 and -0.7 ft against the top of screen. All correct.
- Checked the 8.5 ug/L Plan C outage blend, the 51 to 59 percent boundary share, 58 percent layer 1 saturation and the starting masses: all correct.
- Viewed the memo results pages and the workbook pages: plume maps for all plans at 2035 and 2055 share one scale, and nothing is unreadable.
- Ran the supplied MODFLOW 6 inputs for Plans A to D in MODFLOW 6.6.1 with 30-day steps. Heads and water budget match for Plan D. All EP-001 and pumping-well MCL pass/fail results hold, but low-level TCE results for Plans A and D differ a lot. Plan D gave the same answer with 10-day steps.

Inspector 2:

- Reran check\_calibration.py from the zip: all 32 heads are within 0.0052 ft of the report, and the budget lines and layer shares match Tables 3 and 5.
- Reran run\_model.py for Plans A, B, C and D: the peaks match the memo, and the Plan D 2055 concentration file reproduces exactly.
- Checked every year-end cell in the workbook (six runs, 30 years, four locations) against the daily output: no mismatches.
- Recomputed every 0.5 and 5 ug/L arrival date and every peak from the daily files: all agree with Tables 4 and 5 and the Summary sheet.
- Checked inputs in runs.json and the code (foc, bulk density, porosity, Koc, dispersivities, pad source, rates, switch date): they match the report and workbooks, and the input CSVs are identical to those supplied.
- Recomputed Table 6 (August factors, Thiem pumping levels), the 58 percent saturation, the 51 to 59 percent boundary share and the 8.5 ug/L Well 7 outage figure: all correct.
- Recomputed Table 7, the idle Well 5 figures and the post-2055 figures from the checks folder: all agree. verify\_transport.py reproduces verification.csv exactly.
- Viewed all memo pages and the main workbook sheets: the eight layer 4 maps are present, on one scale and readable.
- Ran the supplied MODFLOW 6 inputs for Plans A, C and D in MODFLOW 6.5.0, changing only the time step to about 10 days: they run normally and heads match to 0.00002 ft. The MCL result at EP-001 is unchanged (A 1.80, C 3.95, D 0.95 ug/L).
- Repeated the Plan D MODFLOW 6 run with 3-day steps: same answer, so the difference from the memo is not a time-step effect.
- Ran Plan D with Kd halved and, separately, with dispersivities doubled in the submitted code: EP-001 peaks at 0.20 and 0.26 ug/L, so the MCL conclusion holds.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Baseline check: at 2024 rates (62/77/48 gpm) the rebuilt model gives layer 4 heads of about 371.64, 373.04 and 373.15 ft at Wells 3, 5 and 7, and a budget of recharge 46,234, GHB in 13,255, river out 23,479 and wells 35,998 ft3/d, matching report Tables 3 to 5 within about 0.05 ft.
   - The work **agrees**
2. Plan A (65/80/50 gpm): no pumping well and not EP-001 reaches 5 ug/L by end of 2055. Highest is Well 3, still rising, about 2.2 ug/L at end of 2055 (TVD; up to about 3.5 with upwind weighting); it first reaches 0.5 ug/L in about 2033 (2030 upwind). EP-001 ends near 0.8 ug/L (1.6 upwind).
   - The work **agrees**
3. Plan B (65/180/50): Well 5 reaches 0.5 ug/L in about mid to late 2030 (2029 to 2031) and 5 ug/L in about early 2035 (plus or minus 1.5 years), peaking near 11 ug/L (10 to 12) around 2047. EP-001 (flow-weighted blend) passes 5 ug/L in about 2038 and peaks near 6.8 ug/L (6.2 to 7.2) around 2047, so Plan B fails the MCL at the entry point.
   - The work **agrees**
4. Plan C (65/80/150): Well 5 passes 5 ug/L in about 2038 to 2039 (2036 to 2037 upwind) and is about 15.6 ug/L (14 to 16.5) and still the highest at end of 2055, which is higher than in Plan B because Well 7 pulls the plume east while Well 5 has less clean water to dilute it. EP-001 stays under 5, about 4.3 ug/L (3.9 to 4.5) at end of 2055.
   - The work **agrees**
5. Plan D (65/0/230): no pumping well and not EP-001 reaches 5 ug/L. Well 3 peaks at about 0.65 ug/L (up to 1.0 upwind) in the 2040s, Well 7 stays under about 0.1 ug/L (0.7 upwind), EP-001 about 0.2 ug/L (0.8 upwind). The plume edge passes near idle Well 5, so it should stay off.
   - The work **agrees**
6. Plan B Kd sensitivity: Kd halved gives Well 5 at 5 ug/L in about 2034 and a peak near 11.5, EP-001 at 5 in about 2036 to 2037 and a peak near 7.1. Kd doubled gives Well 5 at 5 in about 2037 and a peak near 10.5, EP-001 at 5 in about 2041 and a peak near 6.5. EP-001 fails in all three; sorption shifts timing by a few years, not the outcome.
   - The work **agrees**
7. Plans A, C and D keep EP-001 under the MCL; only A and D keep every pumping well under it. Of the plans that deliver the extra 100 gpm (295 gpm total), D is the one to recommend; 230 gpm is within Well 7's tested 260 gpm.
   - The work **agrees**
8. Steady budgets: wells take 37,538 ft3/d in Plan A and 56,788 ft3/d in B, C and D. River discharge falls from about 22,700 (A) to about 13,200 (B), 14,100 (C) and 14,800 (D), and GHB inflow rises from about 14,000 to 23,800, 24,600 and 25,300. Flow and mass balance errors should be well under 1 percent.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
