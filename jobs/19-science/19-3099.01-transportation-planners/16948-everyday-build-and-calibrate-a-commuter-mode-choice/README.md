# Build and calibrate a commuter mode choice model

[All jobs](../../../README.md) › [Science](../../README.md) › [Transportation Planners](../README.md) › everyday assignment for O\*NET task 16948

> **O\*NET task:** Develop computer models to address transportation planning issues.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a live-formula Excel model predicting how commuters travel to work, calibrate it to a survey, check it against shuttle counts, and run four service scenarios. |
|:---|:---|
| Employer (invented) | Elm Fork Transportation Management Association, Dallas, TX |
| To hand over | Excel workbook with working model, calibration, validation, scenario results and notes |
| Time a person needs from scratch | **26 hours** (three estimates: 26, 26, 28) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Cheryl Fuller <cfuller@elmforktma.org>  
> **To:** Dakota Wong <dwong@elmforktma.org>  
> **Cc:** Albert Le <ale@elmforktma.org>  
> **Date:** Friday, December 11, 2026, 8:12 AM  
> **Subject:** Mode choice model for the shuttle decision
>
> Dakota,
>
> The board votes on 2027 shuttle service on January 14. I need our commuter mode choice model built, calibrated and run before then. The Technical Committee settled the method in November, so build to Gerald's spec.
>
> What I want back is one Excel workbook (.xlsx) with:
>
> - the working model, calibrated to Julie's October survey
> - the check against Albert's October Route 1 counts
> - results for the base and the four scenarios in Albert's service options file, side by side, with the change from base. Cover everything in section 7 of the spec. The main comparison should fit on one printed page, because it goes in the board packet.
> - a short notes sheet: how to run it, what you assumed, and what the numbers can't tell us
>
> Albert takes this over once you're done. He'll be changing headways, parking charges and employee counts himself, so use live formulas all the way through to the results. No macros. Put the inputs and the calibrated constants where he can find them, and tell him when the constants need redoing.
>
> I don't need a recommendation or costs. Albert is handling costs separately.
>
> Attached:
>
> - mode_choice_model_spec_rev2.docx
> - commuter_trip_table_Oct2026.xlsx
> - commute_survey_Oct2026.xlsx
> - highway_skims_AM2026.csv
> - transit_skims_AM2026.csv
> - shuttle_service_options_2027.xlsx
> - shuttle_route1_counts_Oct2026.csv
>
> I need it by end of day Thursday, December 17.
>
> Cheryl
>
> Cheryl Fuller  
> Executive Director  
> Elm Fork Transportation Management Association  
> Dallas, Texas

Files that came with it ([all of them as text](inputs-as-text.md)):

- [commute\_survey\_Oct2026.xlsx](inputs/commute_survey_Oct2026.xlsx) · Excel workbook, 85 KB
- [commuter\_trip\_table\_Oct2026.xlsx](inputs/commuter_trip_table_Oct2026.xlsx) · Excel workbook, 12 KB
- [highway\_skims\_AM2026.csv](inputs/highway_skims_AM2026.csv) · CSV table, 1 KB
- [mode\_choice\_model\_spec\_rev2.docx](inputs/mode_choice_model_spec_rev2.docx) · Word document, 38 KB
- [shuttle\_route1\_counts\_Oct2026.csv](inputs/shuttle_route1_counts_Oct2026.csv) · CSV table, 7 KB
- [shuttle\_service\_options\_2027.xlsx](inputs/shuttle_service_options_2027.xlsx) · Excel workbook, 11 KB
- [transit\_skims\_AM2026.csv](inputs/transit_skims_AM2026.csv) · CSV table, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [EFTMA\_mode\_choice\_model\_2027.xlsx](output/EFTMA_mode_choice_model_2027.xlsx) · Excel workbook, 694 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Cheryl,
>
> The mode choice model workbook is done, built to Gerald's spec with no departures. It is calibrated to Julie's survey and passes the check against Albert's counts. For the board packet, print the **Comparison** sheet, which fits one landscape page. **By cluster** has the full split for each site.
>
> | AM inbound, average weekday | Base | S1 Double Route 1 | S2 Add Route 2 | S3 Both | S4 Both plus \$3 parking |
> |---|---|---|---|---|---|
> | Transit trips | 439 | 512 | 568 | 638 | 744 |
> | Transit share | 4.1% | 4.8% | 5.3% | 6.0% | 7.0% |
> | Drive-alone trips | 8,195 | 8,136 | 8,094 | 8,038 | 7,753 |
> | Route 1 / Route 2 boardings | 174 / – | 247 / – | 138 / 165 | 247 / 126 | 301 / 156 |
> | Vehicle trips, change from base | – | −0.7% | −1.2% | −1.9% | −4.2% |
> | Shuttle buses, no spares | 1 | 2 | 3 | 4 | 4 |
>
> - **Calibration:** modeled shares match the survey to within 0.001 percentage point; the spec allows 0.1.
> - **Count check:** the model puts 174 riders on Route 1 against 159 counted, 9.5% high and inside the 15% limit. Mañana is 7.9% high and Elm Fork 10.9% high. I left out October 12 (holiday) and October 22 (missed run).
>
> **Before the board sees it**
> - **Luna Road is the least certain figure.** No survey respondent there used transit, so nothing local backs the 126 riders in S2 and S3.
> - **In S2, trust the total more than the split between routes.** The two routes nearly tie for Elm Fork riders. Running Route 2 every 18 minutes instead of 20 drops Route 1 from 138 to 82 riders, but total transit only moves from 568 to 578.
> - **Route 1 is already crowded.** On normal October days, 41 of 160 runs carried more than 24 riders. The model has no seat limit, so actual boardings could fall short.
> - **S4 combines service and price.** Compared with S3, the \$3 charge alone removes 285 drive-alone trips. That response comes from regional coefficients and has not been tested at our sites.
> - **No 2027 growth is included.** Every scenario uses the October 2026 commuters.
>
> **For Albert**
> - **Inputs:** everything you change is on the **Inputs** sheet: headways, parking charges, employee counts and the constants. Enter employee changes as average-day AM commuters, not headcount. They apply to the base and all four scenarios.
> - **Constants:** those three kinds of change never require redoing the constants. A new survey, or a correction to the October data or coefficients, does. A status line on Inputs turns to REDO when the constants no longer match the survey, and the steps are on **Calibration**.
>
> I added one sheet the spec didn't ask for, **Route checks**, covering crowding and the near-tie. It doesn't feed any result.
>
> I tested the workbook in LibreOffice, not Excel, and its results matched a separate calculation I ran outside the workbook. When you first open it in Excel, check that the four status lines at the top of Inputs say OK.
>
> Files are in output:
> - EFTMA_mode_choice_model_2027.xlsx
>
> Dakota

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. An independent rebuild gave the same results for all five cases. The model matches the survey, passes the rider count check, updates correctly when inputs change, and has a clear one-page board table and honest notes.
- **Nothing** (counts). An independent rebuild from the original files gave the same constants and scenario results. Changed inputs flow through to the results, the board page fits one sheet, and the notes state the limits plainly.
- **Nothing**. I rebuilt the model separately from the source files and got the same results for every scenario. It follows the agreed method, matches the survey and rider counts, updates by formula, fits one page and states its limits.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook follows the agreed method, and an independent rebuild reproduced its results. Changing bus frequency, parking charges and employee counts updates everything correctly, the board comparison fits one page, and the notes are candid about limits. No mistakes were found.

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
| What it does best | A fully live, correctly calibrated model whose results match an independent rebuild, with status checks that tell Albert when the constants need redoing. | The model follows the spec exactly, recalculates live, and its scenario, calibration and count-check figures match an independent rebuild. | The model follows the spec exactly, stays live when inputs change, and flags the fragile Route 1 and Route 2 split. |
| What holds it back | The board page carries dense technical footnotes, and recalibrating takes several manual copy-and-paste rounds. | The board page is dense with small type, and employee-count changes move the base too, so before-and-after comparisons need a second saved copy. | The notes and footnotes are dense, and the crowding findings sit on a back sheet the board may never see. |
| Why this grade | I rebuilt the model separately and got the same constants and scenario results. It covers everything requested, fits the board comparison on one page, and candidly flags crowding, the near-tied routes and the small transit sample. | I rebuilt the model separately and got the same results. Everything requested is there, the board table fits one page, and the notes warn clearly where the ridership figures are shaky. Few professionals would deliver this much care. | I rebuilt the model separately and every headline figure matched. Changing headways, parking and employee counts flowed through correctly. The board page fits one sheet, and the limits are stated honestly and usefully. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rebuilt the model separately and got the same results for every scenario. Changing headways, parking charges and employee counts updates the results correctly. The board page fits one sheet, and the notes state the limits plainly.
- **Nothing** (counts). I rebuilt the model separately and got the same results for every scenario. Changing headways, parking and employee counts updates the results correctly. The board page fits one sheet, and the notes state the limits plainly.
- **Nothing**. I rebuilt the model separately and got the same results for every scenario. Changing headways, parking and employee counts updates the results correctly. The board page fits one sheet, and the notes state the limits plainly.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook follows the agreed method, and its results match an independent rebuild. It updates correctly when headways, parking charges or employee counts change, prints the board comparison on one page, and states its limits plainly. No mistakes were found.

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
| What it does best | The live model follows the spec exactly; an independent rebuild reproduced its constants and results for every scenario, and changed inputs flow straight through. | The live model follows the spec exactly: my separate rebuild gave the same results for the base and all four scenarios. | A fully live model that follows the spec exactly; my independent rebuild reproduced its scenario results and its calibrated constants. |
| What holds it back | It was tested only in LibreOffice, and the notes and caveats are dense for a reader who wanted a short sheet. | The board page footnotes are small and dense, and the workbook was tested only in LibreOffice, not in Excel. | The calculation sheets are dense, and some footnotes on the board page are technical for lay board members. |
| Why this grade | Every figure I recalculated matched. The board page fits one sheet, Albert can change inputs safely with status warnings, and the notes honestly flag crowding, thin survey data and the near-tie between routes. | The numbers are right, everything updates when inputs change, and the board table fits one page. It also warns clearly about thin evidence, crowded buses and near-tied routes, which most professionals would miss or leave unsaid. | The numbers are right, the board page fits one sheet, and inputs can be changed safely without breaking the calibration. It also warns plainly about crowding, untested Luna Road ridership and near-tied routes, which most professionals would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the logit model from the spec and raw inputs and calibrated it independently: K\_SR -1.2476/-1.9540 and K\_TR -0.3166/-0.7001, the same as the workbook
- Base and S1-S4 person trips, cluster splits, boardings, vehicle trips and vehicle miles all match my rebuild; differences are under 0.1 trip and about 0.2 vehicle mile
- Shuttle buses by route recomputed from round trip and headway: 1, 2, 3, 4, 4 in total, which matches
- Survey shares by pay band, 1,433 responses used, 64 transit riders and no transit users at Luna Road: all confirmed
- Route 1 counts with October 12 and 22 left out: 75.55 + 83.05 = 158.6 over 20 days; +9.5%, +7.9% and +10.9% confirmed; 41 of 160 runs over 24 riders and highest of 40 confirmed
- Compared the Skims, Survey and Counts sheets row by row with the input files: no differences
- All six Calc sheets: formulas are consistent down all 140 rows and point to the correct scenario columns
- Recalculated in LibreOffice with changed headways (including none), a \$5 parking charge and changed employee counts: results match my rebuild and the status lines stay correct
- Followed the recalibration steps starting from zero constants: converged in three rounds, as stated, and the REDO flag works
- Claim that Route 2 every 18 minutes moves Route 1 from 138 to 82 riders and total transit from 568 to 578: confirmed
- Claim that the \$3 charge alone removes 285 drive-alone trips, and the sampling error range of 330 to 550 trips: confirmed
- Every figure in the message table matches the Comparison sheet
- Rendered pages: Comparison fits one landscape page and By cluster fits one portrait page; no clipped or overlapping text on the pages viewed
- Everything requested is present: live formulas, no macros, inputs and constants in one place, notes sheet, count check, section 7 outputs and change from base

Inspector 2:

- Built the spec's logit model separately in Python from inputs/: constants (-1.2476, -0.3166, -1.9540, -0.7001) and person trips by mode and cluster, boardings, vehicle trips and vehicle miles match the workbook for Base and S1 to S4
- Recomputed survey shares by pay band and checked expansion weights against the trip table: all match
- Recomputed Route 1 counts without Oct 12 and Oct 22: 75.55 + 83.05 = 158.6 over 20 days; +9.5% total, +7.9% and +10.9% by stop, as stated
- Compared the copied survey, skims and counts with the input files line by line, and the trip table, station walks, parking and route times with the inputs: no differences
- Checked the formulas in all six Calc sheets: consistent down every column, same across sheets, settings point to the right scenario columns, no error values
- Recalculated in LibreOffice: results unchanged, all four status lines OK
- Changed headways, parking charges, paid shares and employee counts: results matched the separate model, constants stayed OK
- Ran the recalibration steps from zero: constants settle in three to four rounds, as the sheet says
- Checked claims in the message and Notes: Route 2 at 18 minutes (138 to 82, 568 to 578), 41 of 160 runs over 24 riders, highest 40, S4 minus S3 = 285 drive-alone trips, no Luna Road transit respondents, sampling range: all hold
- Checked shuttle bus counts (round trip / headway, rounded up): 1, 2, 3, 4, 4 is right
- Rendered to PDF: Comparison fits one landscape letter page; By cluster, Inputs, Calibration, Validation and Route checks are readable with nothing cut off
- Checked the request and spec section 7 item by item: every output asked for is present, with change from base, a notes sheet, live formulas and no macros

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Calibration targets (sum of exp\_weight by pay band and mode, walk/bike/telework at zero): Band A DA 71.9%, SR 24.0%, TR 4.0% (258.5 transit trips); Band B DA 83.8%, SR 12.0%, TR 4.2% (180.1 transit trips). Trip table total is 10,689.
   - The work **agrees**
2. Calibrated constants from the base scenario: Band A K\_SR = -1.248, K\_TR = -0.317; Band B K\_SR = -1.954, K\_TR = -0.700. Small differences are fine if shares match within 0.1 point.
   - The work **agrees**
3. Validation: modeled Route 1 boardings 173.6 (MAN 81.5, EFB 92.1) against counted average 158.6 (MAN 75.6, EFB 83.1) over 20 weekdays, leaving out Oct 12 (holiday) and Oct 22 (missed run). Model is 9.5% high, inside the 15% limit (stops about +8% and +11%).
   - The work **agrees**
4. Person trips DA / SR / TR: Base 8,195 / 2,055 / 439; S1 8,136 / 2,041 / 512; S2 8,094 / 2,027 / 568; S3 8,038 / 2,012 / 638; S4 7,753 / 2,192 / 744. Transit share 4.1%, 4.8%, 5.3%, 6.0%, 7.0%; drive-alone share 76.7%, 76.1%, 75.7%, 75.2%, 72.5%.
   - The work **agrees**
5. AM shuttle boardings Route 1 / Route 2: Base 174 / 0; S1 247 / 0; S2 138 / 165; S3 247 / 126; S4 301 / 156. In S2, EFB riders from NWD, FBC, LEW and PLR (39) take Route 2 and the rest stay on Route 1; in S3 and S4 all EFB riders use Route 1, so Route 2 carries only Luna Road.
   - The work **agrees**
6. One-way AM vehicle trips (DA + SR/2.3): Base 9,089; S1 9,023; S2 8,975; S3 8,913; S4 8,706. Vehicle miles: 113,026; 112,265; 111,538; 110,809; 108,179.
   - The work **agrees**
7. Shuttle buses needed, round trip / headway rounded up: Route 1 = 30/30 = 1 (Base, S2) or 30/15 = 2 (S1, S3, S4); Route 2 = 36/20 = 2 (S2, S3, S4). Totals 1, 2, 3, 4, 4.
   - The work **agrees**
8. Path availability: Grand Prairie has no transit in any scenario; Luna Road has no transit path in Base and S1 (walks of 2.8 and 3.6 miles exceed 1.0) and gains 126 transit trips once Route 2 runs.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
