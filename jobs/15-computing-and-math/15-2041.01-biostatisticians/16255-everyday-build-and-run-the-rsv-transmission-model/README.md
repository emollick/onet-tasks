# Build and run the RSV transmission model

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Biostatisticians](../README.md) › everyday assignment for O\*NET task 16255

> **O\*NET task:** Develop or use mathematical models to track changes in biological phenomena, such as the spread of infectious diseases.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build an age-structured RSV spread model, fit it to this season's hospital admissions, and project admissions and bed census at three children's hospitals for six weeks. |
|:---|:---|
| Employer (invented) | Chattahoochee Children's Health, Atlanta, GA |
| To hand over | Excel run workbook and the R or Python script that produces it |
| Time a person needs from scratch | **18 hours** (three estimates: 18, 18, 18) |
| Left for a person after the AI | **20 minutes**, so 98.1% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 20 minutes, 20 minutes, 20 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **WORK ORDER WO-2026-118842**  
> **Chattahoochee Children's Health, Enterprise Service Portal**
>
> | | |
> |---|---|
> | Opened | Thursday, 10 December 2026, 08:42 |
> | Requested by | Graciela Sanders, Director, Capacity Command Center (graciela.sanders@chattahoocheechildrens.org) |
> | Assigned to | Biostatistics & Epidemiologic Modeling |
> | Category | Model build and production run |
> | Required by | Monday, 14 December 2026, 10:00 |
>
> **Short description:** RSV model v3.0, build and first production run (data through MMWR week 2026-48)
>
> **Description**
>
> The Respiratory Modeling Steering Group approved version 3.0 of the RSV transmission model on 24 November. It replaces v2.2, which has been retired. Please build the model as specified in BEM-SPEC-014, fit it to this season's admissions through Saturday, 5 December, and issue the first production run.
>
> The run should project RSV admissions and midnight census at Kirkwood, Perimeter North and South Fulton from 6 December through 16 January. Please provide both scenarios in the specification. Campus leaders have asked what happens if the winter school break does not slow transmission.
>
> Ruben Wood and I will use the Summary and Census_Daily sheets on Tuesday, 15 December, to decide whether to staff the surge units ahead of time and to fix the holiday schedules.
>
> **Deliverables**
>
> 1. The completed run workbook, `RSV_model_run_2026-48.xlsx`, in the attached layout.
> 2. The script that produces it (R or Python). It will be rerun each week with a new extract.
>
> **Attachments**
>
> - BEM-SPEC-014_RSV_model_v3.0.docx
> - RSV_model_fixed_inputs_2026-27.xlsx
> - rsv_episodes_extract_20261209.csv
> - extract_notes_20261209.txt
> - CCC-PLN-007_Respiratory_Surge_Plan_FY27_Sec4.pdf
> - RSV_run_workbook_v3_layout.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BEM-SPEC-014\_RSV\_model\_v3.0.docx](inputs/BEM-SPEC-014_RSV_model_v3.0.docx) · Word document, 62 KB
- [CCC-PLN-007\_Respiratory\_Surge\_Plan\_FY27\_Sec4.pdf](inputs/CCC-PLN-007_Respiratory_Surge_Plan_FY27_Sec4.pdf) · PDF, 4 KB
- [RSV\_model\_fixed\_inputs\_2026-27.xlsx](inputs/RSV_model_fixed_inputs_2026-27.xlsx) · Excel workbook, 17 KB
- [RSV\_run\_workbook\_v3\_layout.xlsx](inputs/RSV_run_workbook_v3_layout.xlsx) · Excel workbook, 18 KB
- [extract\_notes\_20261209.txt](inputs/extract_notes_20261209.txt) · text, 2 KB
- [rsv\_episodes\_extract\_20261209.csv](inputs/rsv_episodes_extract_20261209.csv) · CSV table, 152 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [RSV\_model\_run\_2026-48.xlsx](output/RSV_model_run_2026-48.xlsx) · Excel workbook, 35 KB
- [rsv\_model\_v3\_run.py](output/rsv_model_v3_run.py) · Python code, 28 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> The run workbook and its script are complete, and all section 8 checks passed. The model puts all three campuses at or near their peak now and declining through the holidays. A separate re-implementation of the model gave matching estimates and closely matching census projections.
>
> | Campus | Census 5 Dec | Peak median (BASE) | Median reaches Level 2 | Chance of Level 2 on at least one night (BASE / NOBREAK) | Median falls below Level 1 (BASE / NOBREAK) |
> |---|---|---|---|---|---|
> | Kirkwood | 51 | 60 | 7 Dec | 0.94 / 0.95 | 4 Jan / 10 Jan |
> | Perimeter North | 36 | 42 | Not reached | 0.79 / 0.81 | 4 Jan / 10 Jan |
> | South Fulton | 7 | 13 | Not reached | 0.85 / 0.87 | 3 Jan / 6 Jan |
>
> No campus median reaches Level 3. Kirkwood has about an even chance of reaching it on at least one night (0.53 / 0.55).
>
> **For Tuesday's decisions**
> - **Kirkwood:** Agency staff approved on 15 December would arrive about 22 December, after the projected plateau of 9 to 20 December. The chance of being at or above Level 2 on a given night is 0.53 on 22 December and 0.23 by 2 January. Without a school-break effect it is 0.56 and 0.39.
> - **South Fulton:** The extract shows 18 RSV patients on both 7 and 8 December, already above Level 2 (16). The model's medians for those nights are 11 and 12. The specification excludes these partial days from the projection, so use the live census here.
> - **Kirkwood's current census:** It had at least 55 on 8 December, plus one patient outside the model's case definition. That puts it at about Level 2 (56) now.
> - **If the winter break does not slow spread:** The peaks stay the same, but the decline is slower. On 2 January the Kirkwood median is 51 instead of 45.
> - **"At least one night" figures:** These cover the whole six weeks. For holiday schedules, use the nightly probabilities in Census_Daily.
>
> **How far to trust it**
> - **Thanksgiving week:** Infant admissions were well above the fit (143 against 104). Leaving that count out lowers the Kirkwood peak by 4 to 5 patients, close to the Level 2 line.
> - **Last week's test:** The same model fitted to data through 1 December projected a system census of 121 for 5 December, and 94 was observed. That is near the bottom of its 80% range (92 to 147).
> - **True uncertainty is wider than the intervals show:** They leave out error in the fixed inputs, campus shares and length-of-stay estimates.
>
> **Before you issue it and for next week**
> - Please fill in "Prepared by" on Run_Info; I left it marked for completion.
> - I chose the run ID, 20,000 draws and the seed; all three are recorded on Run_Info.
> - Next week's run needs week 2027-03 added to the Calendar and Immunization sheets of the fixed-inputs file. The script stops with a message until it is there.
> - Run note 10, which covers the Thanksgiving and last-week tests, was typed in for this run. The script won't repeat it unless you supply it again with `--add-note`.
>
> Files are in /work/output:
> - RSV_model_run_2026-48.xlsx
> - rsv_model_v3_run.py

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 1 | 0 |
| Without it | 12 minutes | 2 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **12 minutes**. The model follows the approved method, and rerunning the script gave the same Summary figures. But managers deciding on surge staffing could miss that South Fulton has already passed a level the Summary says it won't reach.
  - Add a prominent note that South Fulton already had 18 patients on 7 and 8 December, above its surge Level 2 of 16, although the Summary says "None". (10 minutes)
  - Replace the placeholder in the "Prepared by" field with the name of the analyst responsible for the run. (2 minutes)
- **12 minutes** (counts). The model follows the specification, and a rerun with fewer simulations gave nearly the same results. But the summary suggests South Fulton stays below a staffing trigger it has already passed, and nobody is named as responsible.
  - State plainly in the run notes that South Fulton already reached surge Level 2 on 7 and 8 December, so the projection is running low there. (10 minutes)
  - Enter the name of the responsible analyst in the 'Prepared by' field, which still holds placeholder text. (2 minutes)
- **14 minutes**. The model follows the specification and rerunning the script gives the same headline results. But the Summary suggests South Fulton's typical projection never needs its surge unit, when patient counts already passed that level. Staffing decisions depend on this.
  - Say plainly in the run notes that South Fulton already reached surge Level 2 on 7 and 8 December, so the Summary's "None" there runs low. (12 minutes)
  - Replace the placeholder in the "Prepared by" box with the name of the analyst responsible for the run. (2 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The Summary says South Fulton's median never reaches surge Level 2 (16 patients). The hospital data already show 18 there on 7 and 8 December. A note lists the counts but never says the level was crossed or that the projection runs low. *(missing)*
2. The weekly script has no safeguard when case counts vary little. In a test with 40 fewer infant cases, many simulated admissions fell to zero and the projected census collapsed, yet the workbook still said 'Pass' with no warning. *(does not work)*

Slips that would do no harm:

1. Run note 10 quotes a refit without one infant count and a back-test from 1 December. The submitted script contains neither analysis, and the note does not say they were done separately, so a rerun cannot reproduce them. *(missing)*
2. The 'Prepared by' field in the finished workbook still reads '[to be completed by the responsible analyst]'. It should name the person responsible before issue. *(missing)*
3. The script prints 'The peak is a plateau' every week whatever the results show. It is true for this run but could be wrong in later weeks, so it should depend on how flat the peak is. *(wording)*

The verdict: The model follows the specification and this week's figures are sound and reproducible. But it never plainly warns that South Fulton has already reached surge Level 2, and the weekly script can silently produce collapsed projections when case counts vary little.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | better | better |
| Coverage | about the same | better | about the same |
| Judgment | about the same | about the same | about the same |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | about the same |
| What it does best | It builds the full specified model correctly, fills every sheet in the fixed layout, and one command reproduces the same Summary and estimates. | It builds the full specified model correctly, fills every sheet in the fixed layout, and one command reproduces the submitted figures exactly. | It builds the specified model correctly, fills every sheet in the fixed layout, and one command reproduces every projected figure exactly. |
| What holds it back | It never says plainly that South Fulton already passed surge Level 2 on 7 and 8 December while the Summary shows "None". | It never says plainly that South Fulton has already passed Level 2 while the Summary shows "None", which bears directly on Tuesday's staffing decision. | It never plainly says South Fulton has already passed Level 2, and the weekly script can fail silently when case counts vary little. |
| Why this grade | The demanding model follows the specification, reran cleanly and gives usable staffing numbers with honest notes. The South Fulton warning is buried and the script lacks one safeguard, but most professionals would leave more to fix. | The model follows the specification closely, reruns to the same numbers and validates its inputs. The South Fulton warning is buried as bare counts and one weekly safeguard is missing, but most professionals would deliver less. | The model follows the specification and its numbers reproduce, so the director can use it. But South Fulton's crossing of the surge level is buried in a note, and the weekly script needs a safeguard before reruns. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I reran the script and every projection matched. It follows the approved specification and fits the required layout. The "no break effect" flaw follows the specification's own wording and cannot affect this week's run or Tuesday's decisions.
- **Nothing** (the middle answer). I reran the script and got the same projections; patient counts match the data. Tuesday's staffing decisions can rest on it. The script's flaw follows the specification's wording and affects only one what-if scenario from late December.
- **Nothing**. Rerunning the script reproduced the workbook, and the method follows the specification. Tuesday's staffing decisions can rest on it. The "no break" weakness follows the specification's own wording and only matters in runs after Christmas.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**. Change the script line that sets up the no-break scenario so it alters only break weeks after the latest data, then test it with a later data date.
- **20 minutes** (counts). Change the script line that builds the no-break scenario so it alters only winter-break weeks after the last fitted week, then test with a later data cut-off and confirm this week's results don't change.
- **20 minutes**. Change the script line that removes the break effect so it applies only to weeks after the latest data, then test with a later cut-off and confirm this week's results don't change.

### Confirmed mistakes

Mistakes that matter:

1. The weekly script's "no break effect" scenario also rewrites winter-break weeks that have already happened. From the run with data through 26 December it will overstate admissions and census, with no warning. It should change only break weeks still ahead. This week's run is unaffected. *(does not work)*

The verdict: This week's forecast is sound: the fit, projections and surge-level dates held up when recalculated independently, and the message gives useful cautions. The weekly script needs a fix before late December, when its \"no break effect\" scenario will start giving misleading results.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | about the same |
| Finish | better | about the same | about the same |
| What it does best | The model follows the specification exactly, reruns to identical figures, and comes with frank warnings tied to Tuesday's staffing decision. | Builds the specified model correctly, reproduces exactly when rerun, and turns the results into campus-by-campus guidance for Tuesday's staffing and holiday decisions. | It builds the full specified model correctly, reruns to identical summary figures, and tells the director what those figures mean for Tuesday's staffing decisions. |
| What holds it back | From the 26 December run onward, the script's no-break scenario rewrites break weeks already past, overstating admissions and census without warning. | From the run with data through 26 December, the script's no-break scenario will silently alter past break weeks and overstate admissions and census. | From late December, the script's no-break scenario will alter break weeks already past and overstate admissions and census without warning. |
| Why this grade | This week's numbers are sound and reproducible, every requested sheet is filled, and the message flags where live counts already exceed the model. The one real fault affects only later weekly runs and is easily fixed. | This week's numbers are sound, complete and reproducible, with candid warnings about where the model disagrees with live patient counts. The one real fault affects only later weekly runs and is easily fixed. | This week's numbers follow the specification and reproduce when rerun. The message flags South Fulton's live surge, agency lead time and last week's overprediction. The script flaw is real but affects only later runs and is easily fixed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-implemented the case definition from the CSV: 1,545 rows, 1,459 episodes, 25 outside the definition, 1,434 cases and 1,333 in the fit. All match Run\_Info.
- Wrote my own ODE solver and maximum-likelihood fit. All six estimates, the SEs, NLL 111.667, the fitted means and the Reff series match the workbook.
- Recomputed the Kaplan-Meier stay (mean 3.60/3.44/2.86 days), campus shares (412/304/114) and observed census for 5 to 8 December. All match.
- Ran an independent expected-census calculation for both scenarios. It agrees closely with the Census\_Daily medians, peaks and decline.
- Re-ran the submitted script with default settings. Every sheet reproduced exactly except the run date and the manually added note 10.
- Compared the workbook with the layout. All sheet names, headings, row order and pre-filled cells are unchanged.
- Checked the message figures (nightly probabilities on 22 Dec and 2 Jan, medians 45/51, plateau dates, Level dates) against Census\_Daily and Summary. All correct.
- Reproduced the leave-one-out claim (admissions 7 to 8% lower, Kirkwood peak 4 to 5 lower) and the 1 December back-test (121, 80% interval 92 to 147, observed 94). Both confirmed.
- Ran the script on a synthetic extract for next week. It stops with the stated message until 2027-03 is added, then runs correctly.
- Ran the script on synthetic extracts with data through 26 December and 2 January. It completes, but the NOBREAK scenario is wrong once winter-break weeks are in the fit window.

Inspector 2:

- Re-ran the submitted script on the supplied inputs: it reproduced every table in the workbook. Only the run date and the typed run note 10 differed, as the message says.
- Wrote a separate model (own equation solver and negative binomial fit): same minimum negative log-likelihood (111.6674) and the same six estimates; the weekly projected totals agree within 1 to 2 admissions.
- Recounted the extract: 1,545 rows, 1,459 episodes, 25 outside the case definition, 1,434 cases, 1,333 in the fit. Weekly counts by age group and campus all match.
- Recounted observed census: 51/36/7 on 5 Dec, 43/36/8, 53/36/18 and 55/38/18 on 6 to 8 Dec, and the out-of-definition add-ons (3/5/2 and 1/2/0). All match.
- Checked the Kaplan-Meier stay, conditional stay for patients already in house, campus shares (412/304/114), R-effective matrix, break multipliers and immunization timing against the specification. All correct.
- Checked surge levels, first dates, 'In force' and 'None' entries, peak dates and nightly probabilities against CCC-PLN-007 and Census\_Daily. All consistent, including the figures quoted in the message.
- Repeated the back-test on data through 1 December: system median 121 for 5 December, 80% range about 93 to 147, 94 observed. Matches the claim.
- Refitted without the Thanksgiving-week infant count: Kirkwood peak about 4 lower and admissions about 7 to 10% lower. In line with the claim.
- Ran the script on a mock extract for the following week with week 2027-03 added to the fixed inputs: it ran cleanly and moved all dates, headings and notes forward.
- Compared sheet names, headings and row order with the layout file: no differences. Page images viewed are legible.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Extract counts: 1,545 rows, 1,459 distinct episodes, 25 episodes outside the case definition (earliest specimen more than 7 days before or 3 days after admission), 1,434 cases. 1,333 are in the fit window: 605 under 12 months, 623 aged 1-4 y, 105 aged 5 y and over. 101 more were admitted 6-8 December.
   - The work **agrees**
2. Maximum likelihood fit (95% CI): beta 0.0929 (0.088-0.098); I0 about 1,610 (1,200-2,170); h1 0.060 (0.039-0.094); h2 0.0087 (0.0059-0.0129); h3 0.00034 (0.00020-0.00055); k about 76 (22-255). Minimum negative log-likelihood 111.67 with all constants included. Two Pearson residuals fall outside +/-2: week 2026-37, 1-4 y (3.4) and week 2026-47, under 12 months (2.5).
   - The work **agrees**
3. Reff is 1.61 (about 1.52-1.71) on 6 September, 1.06 in Thanksgiving week, 1.17 at the start of week 2026-48, 1.09 in week 2026-49 and 1.00 in week 2026-50. In BASE it is 0.79 and 0.74 in the two winter-break weeks.
   - The work **agrees**
4. Weekly system admissions, BASE medians for weeks 2026-49 to 2027-02: about 241, 240, 216, 174, 140, 120. Week 2026-49 80% interval is about 193-288 and 95% interval about 166-314. The season peaks in weeks 2026-49 and 2026-50.
   - The work **agrees**
5. NOBREAK medians for the same weeks: about 241, 240, 223, 198, 170, 140. Six-week total is about 1,220 against about 1,140 in BASE. The break changes how fast admissions fall and hardly changes the peak.
   - The work **agrees**
6. Campus shares from the last four fit weeks (830 cases): Kirkwood 412 (0.496), Perimeter North 304 (0.366), South Fulton 114 (0.137). Observed midnight census on 5 December: 51, 36 and 7.
   - The work **agrees**
7. BASE peak of median census: Kirkwood about 61, Perimeter North about 43, South Fulton about 13, all near 10-16 December. Kirkwood is already at Level 1 and its median reaches Level 2 (56) on about 7 December, not Level 3 (72). Perimeter North is already at Level 1 and its median does not reach Level 2 (46). South Fulton's median reaches Level 1 (10) on about 7 December and does not reach Level 2 (16).
   - The work **agrees**
8. BASE probability that the maximum census reaches Level 2 / Level 3: Kirkwood about 0.94 / 0.54, Perimeter North about 0.80 / 0.29, South Fulton about 0.86 / 0.28. NOBREAK values are 0.01 to 0.05 higher. The median falls back below Level 1 at Kirkwood about 4 January (BASE) or 10-11 January (NOBREAK), at Perimeter North about 4 or 10 January, and at South Fulton about 2-3 or 6 January. Simulation noise can move dates by a day or two and probabilities by about 0.02.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
