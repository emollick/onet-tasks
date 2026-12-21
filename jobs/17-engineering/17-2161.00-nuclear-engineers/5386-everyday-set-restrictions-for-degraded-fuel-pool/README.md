# Set restrictions for degraded fuel pool racks

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Nuclear Engineers](../README.md) › everyday assignment for O\*NET task 5386

> **O\*NET task:** Recommend preventive measures to be taken in the handling of nuclear technology, based on data obtained from operations monitoring or from evaluation of test results.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn neutron-absorber test results at a spent fuel pool into storage restrictions, a fuel move list and a letter recommending preventive measures to the plant. |
|:---|:---|
| Employer (invented) | Coenties Nuclear Associates, Inc., New York, NY |
| To hand over | Excel workbook (panel losses, cell dispositions, move list, cell map) and a two-page Word letter of recommended measures |
| Time a person needs from scratch | **24 hours** (three estimates: 20, 24, 26) |
| Left for a person after the AI | **40 minutes**, so 97.2% of a person's time is saved (three judges: 38 minutes, 40 minutes, 40 minutes) |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order WO-26-0183**  
> **Project:** CNA-2-SPS-26, Sable Point Unit 2, Region 2 Boraflex racks  
> **Requested by:** Heather Richards, Project Manager  
> **Opened:** Monday, May 11, 2026  
> **Due:** Monday, May 18, 2026, to Donna Hansen for review  
> **Client due date:** May 22, 2026
>
> **Request**
>
> The April BADGER campaign on modules R5 and R6 is reduced and checked, and Donna's RACKLIFE case is done. Please evaluate the results under EP-12 and prepare the client package for Russell Wong, Reactor Engineering, Sable Point. The interval is to the next campaign in May 2029.
>
> Deliver two files:
>
> 1. **Excel workbook (.xlsx)**
>    - Adjusted loss for all 356 panels, at May 2026 and May 2029
>    - Disposition for all 160 cells: category at both dates, controlling panel, whether the fuel in it passes, and the restriction to apply
>    - Fuel move list: assembly, from, to, when, and the check that the receiving cell is acceptable
>    - A cell map of R5 and R6 showing the May 2029 categories, which Russell can print on one page for the fuel handling crew
>
> 2. **Letter of recommended measures to Russell Wong (.docx), two pages at most**
>    - Number the measures. Give the data behind each one, who at the plant should do it, and by when.
>    - Lead with anything that can't wait for the August window.
>    - Answer the three questions in his May 7 email: the RO run, the backfill rule and the 2029 panel list.
>    - Set it up for my signature. Leave the signature blank.
>
> Russell's plant review committee will work from the letter, so it has to stand on its own without the workbook.
>
> **Attachments**
>
> - BADGER_results_SPS2_2026.xlsx
> - RACKLIFE_R5_R6_panel_loss.csv
> - SFP_inventory_R5_R6_2026-05-04.xlsx
> - SFP_chemistry_2024-2026.xlsx
> - CNA-CALC-2214_R2_extract.pdf
> - Rack_map_R5_R6.pdf
> - EP-12_Rev4_rack_cell_disposition.docx
> - Wong_email_2026-05-07.eml

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BADGER\_results\_SPS2\_2026.xlsx](inputs/BADGER_results_SPS2_2026.xlsx) · Excel workbook, 9 KB
- [CNA-CALC-2214\_R2\_extract.pdf](inputs/CNA-CALC-2214_R2_extract.pdf) · PDF, 87 KB
- [EP-12\_Rev4\_rack\_cell\_disposition.docx](inputs/EP-12_Rev4_rack_cell_disposition.docx) · Word document, 38 KB
- [RACKLIFE\_R5\_R6\_panel\_loss.csv](inputs/RACKLIFE_R5_R6_panel_loss.csv) · CSV table, 15 KB
- [Rack\_map\_R5\_R6.pdf](inputs/Rack_map_R5_R6.pdf) · PDF, 4 KB
- [SFP\_chemistry\_2024-2026.xlsx](inputs/SFP_chemistry_2024-2026.xlsx) · Excel workbook, 7 KB
- [SFP\_inventory\_R5\_R6\_2026-05-04.xlsx](inputs/SFP_inventory_R5_R6_2026-05-04.xlsx) · Excel workbook, 14 KB
- [Wong\_email\_2026-05-07.eml](inputs/Wong_email_2026-05-07.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SPS2\_Region2\_Cell\_Disposition\_2026-2029.xlsx](output/SPS2_Region2_Cell_Disposition_2026-2029.xlsx) · Excel workbook, 139 KB
- [SPS2\_Region2\_Recommended\_Measures\_Letter.docx](output/SPS2_Region2_Recommended_Measures_Letter.docx) · Word document, 41 KB

SPS2\_Region2\_Recommended\_Measures\_Letter.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="SPS2_Region2_Recommended_Measures_Letter.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="SPS2_Region2_Recommended_Measures_Letter.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Heather,
>
> The WO-26-0183 workbook and the two-page letter to Russell are ready for Donna's review. The letter is set up for you, with the signature blank.
>
> **Call Russell now; don't wait for May 22.** Three assemblies in R5 fail the burnup curve for their cells today: 2X69 (R5-G04), 2R50 (R5-F04) and 2A70 (R5-G02). EP-12 says to tell the client right away, and these moves don't wait for the August window.
>
> **Results**
>
> | | May 2026 | May 2029 |
> |---|---|---|
> | Category 1 / 2 / 3 cells | 85 / 65 / 10 | 57 / 88 / 15 |
> | Assemblies that fail if nothing moves | 3 | 9 |
>
> - **Moves:** Nine assemblies move once each, three of them to Region 1. After that, all 144 assemblies left in R5 and R6 pass through May 2029 on the current RACKLIFE case.
> - **RO run:** The letter says no, because the RACKLIFE case assumes no silica removal.
> - **Backfill:** Fuel goes only into listed open cells. It must meet the cell's burnup curve and be at least 60 months past discharge.
> - **2029 scan list:** 40 panels, including the five not reached this year.
>
> **For Donna to check**
> 1. **2N56 (R6-D05):** EP-12 puts this move in the August window. I recommend making it with the first three. Its wall is at 44.8% now and, on a straight line, passes 45% in about mid-July.
> 2. **RACKLIFE rerun:** The nine moves break the case's assumption that fuel stays put. Outage 2R27 will probably break the 95 F limit too, since the pool averaged 101 F in April 2025. The letter promises a rerun by July 17, so please confirm that date and the scope.
> 3. **Thin margin:** 2U17 and 2U46 would fail if their walls lose Boraflex about 23% faster than projected. The letter keeps two cells empty as a fallback.
> 4. **Gaps:** One of the 40 scanned panels is over the 4.0 in limit. The other 316 have no gap data, and EP-12 has no allowance for that. The letter says so.
>
> **My assumptions**
> - The letter is dated May 22; change it if it goes out earlier.
> - The May 29, June 12 and July 17 dates are mine.
> - The restriction text, the move reasons and the action marks on the cell map are typed. Review them if an input changes.
>
> Files are in output/:
> - SPS2_Region2_Cell_Disposition_2026-2029.xlsx
> - SPS2_Region2_Recommended_Measures_Letter.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 40 minutes | 3 | 2 |
| Without it | 20 minutes | 2 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **18 minutes**. The loss figures, cell categories, fuel moves and answers to the client are sound and complete. Two dates in the letter could leave fuel outside the safety limits this summer, so they need correcting before it goes out.
  - Make the new cell limits apply immediately in the letter, or keep the loading ban until they do, so no fuel goes into weakened cells before August 3. (10 minutes)
  - Change the latest date for moving assembly 2N56 from August 3 to early July, in the letter and the move list, before its cell passes the limit. (8 minutes)
- **20 minutes** (counts). The calculations, fuel moves and answers to the plant's questions are sound. But two dates in the letter could leave fuel outside the safety limits this summer, and the plant's committee will act on those dates.
  - Make the new cell limits apply at once, or keep the loading ban until they are in the plant's procedure, so no fuel goes in under the old, looser rule. (8 minutes)
  - Change the latest date for moving assembly 2N56 from August 3 to early July, before its cell passes the limit, in the letter and the workbook. (12 minutes)
- **38 minutes**. The categories, fuel moves and answers to the client's three questions are sound and well presented. But two dates could leave fuel outside its safety limits this summer, and one loading rule conflicts with the 2029 scans.
  - Change the letter so the new cell limits apply the day it arrives, not by August 3, closing the gap after the temporary loading ban ends. (10 minutes)
  - Bring the latest date for moving assembly 2N56 forward from August 3 to early July, in the letter and the workbook's move list. (8 minutes)
  - Allow the same qualifying fuel back into a Category 3 cell after the 2029 scans, and correct the "never reload" wording in the letter, workbook and crew map. (20 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The letter lets the plant keep its old, least strict loading rule until August 3, though its temporary loading ban can end May 29. In between, under-burned fuel could be put into cells already known to need more burnup. The new limits should apply immediately. *(reasoning or advice)*
2. The letter allows assembly 2N56 to be moved as late as August 3, yet says its cell wall passes the 45% loss limit in about mid-July. Waiting would leave it outside the safety limits for about three weeks; the latest date should be early July. *(reasoning or advice)*

Slips that would do no harm:

1. The letter, workbook and crew map say never to reload a Category 3 cell once emptied, but the 2029 scans require temporarily emptying eight of them. An exception for returning the same qualifying assembly, or a permanent destination, is needed. *(reasoning or advice)*
2. For assembly 2W06's cell, R6-A09, the move table names the north wall (22.1% loss) as worst today. The east wall is worst today at 22.8%; the north wall becomes worst only by 2029. The category and move do not change. *(fact or figure)*

The verdict: The loss figures, cell categories, nine fuel moves and answers to the client's three questions are sound and clearly presented. Two dates in the letter need fixing: the old loading rule stays in force too long, and one move's fallback date falls after its limit is crossed.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | about the same |
| Finish | better | better | better |
| What it does best | Every panel loss, cell category and failing assembly is right, and each of the nine moves goes to a receiving cell that properly qualifies. | Every cell category, failing assembly and receiving cell checks out on recalculation, and the two-page letter puts the three urgent moves first. | It correctly finds the three assemblies outside limits now and six that fail later, and gives each one acceptable move within the plant's constraints. |
| What holds it back | Two deadlines are too loose: the new cell limits and the fallback date for moving 2N56 both run to August 3. | Two outside deadlines are too loose: new loading limits can wait until August 3, and so can 2N56, which crosses its limit in mid-July. | Two deadlines are too loose: the new cell limits and the fallback date for moving 2N56 both run to August 3. |
| Why this grade | My recalculation matched its cell counts and all nine failing assemblies. The letter leads with the urgent moves and answers all three client questions within two pages. Two loose dates need correcting, which is a quick review fix. | My recalculation matched its category counts and all nine failing assemblies. It answers all three client questions and gives a usable crew map. The two loose deadlines matter, but each is a one-line fix in review. | The calculations, fuel moves, crew map and answers to the client's three questions are sound and usable. Two deadlines need tightening before signature, a quick fix at review; most professionals would leave more to correct. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **38 minutes**. The calculations, failing fuel and moves check out. But the plant would copy these loading rules into its procedure, and they leave a temporary safety gap, contradict each other, and omit a key assumption from the letter.
  - Change the letter so the new cell categories and loading limits apply immediately, instead of letting the old, looser rule run until August 3. (8 minutes)
  - Make the cell-by-cell restrictions and the refill rule agree on whether cells emptied later may be reloaded, in both the workbook and the letter. (20 minutes)
  - State plainly in the letter that its assurance about the remaining fuel assumes no oversized gaps in the 316 panels that were not scanned. (10 minutes)
- **40 minutes** (counts). The loss figures, fuel moves and answers to the plant's questions are sound. But the plant will act on the loading rules directly, and these leave a gap in timing, contradict each other and understate one safety assumption.
  - Change the letter so the new cell categories apply immediately, not "before August 3", closing the gap when under-burned fuel could be loaded into weakened cells. (8 minutes)
  - State plainly in the letter's opening assurance that it assumes no oversized gaps in the 316 wall panels that were never scanned. (12 minutes)
  - Reword the workbook's refill restrictions for occupied cells so they agree with the letter's rule that only the five listed open cells may be loaded. (20 minutes)
- **40 minutes**. The loss figures, categories and fuel checks hold up when recalculated, and the urgent moves are clear. But three wording faults in safety instructions could allow wrong loading or overstate certainty, so they need correcting before the plant adopts them.
  - Change the letter so the new, stricter cell categories apply to all fuel loading immediately, not just "before August 3", closing the gap after the first moves. (10 minutes)
  - State plainly in the letter's opening assurance that it assumes no oversized gaps in the 316 wall panels that were never scanned. (10 minutes)
  - Make the cell-by-cell restrictions and the backfill rule agree on whether occupied cells may be refilled once emptied, and word both files the same way. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The letter's loading ban ends after the first three moves (May 29), but the old blanket Category 1 rule may stay until August 3. In between, fuel with too little burnup could be loaded into cells already downgraded. The new categories should apply at once. *(reasoning or advice)*
2. The letter assures the plant that the remaining fuel meets limits without saying this assumes no oversized gaps in the 316 unscanned panels. Only a passing clause in measure 10 hints at it, yet the cover message says the letter states the limitation. *(missing)*
3. The cell-by-cell restrictions let occupied cells be refilled if the replacement fuel meets burnup and age limits. The letter and backfill sheet allow loading only into five named open cells. The plant would be putting two conflicting rules into its procedure. *(reasoning or advice)*

Slips that would do no harm:

1. The workbook's disposition column labels assembly 2N56 "Move in August", while the move list, cell map and letter schedule it by May 29 with the urgent moves. The label should match, although the note beside it does say to move early. *(wording)*
2. Two reasons in the 2029 scan list are partly wrong. Panel R5-B08-E is said to set cell R5-C08's category, but R5-C07-N is worse. R5-A08-N is credited for R5-A09, where R5-A09-N is equally bad. *(fact or figure)*

The verdict: The panel losses, cell categories and nine fuel moves are all correct, and the letter answers the plant's three questions clearly. Before issue, it needs to close a summer gap in loading controls, state the unscanned-panel limitation up front and reconcile two conflicting refill rules.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | about the same | about the same |
| Clarity | about the same | better | better |
| Finish | better | better | about the same |
| What it does best | Its core numbers are right: independent recalculation gives the same cell categories and the same nine failing assemblies, each with a valid single move. | It correctly finds the nine assemblies that must move, gives each an acceptable destination, and puts the three urgent ones first. | It correctly finds the three assemblies outside limits today and fixes all nine failures with one checked move each, put first in the letter. |
| What holds it back | Refill and interim loading rules are inconsistent: the new categories are not required until August 3, and the workbook and letter disagree on refilling cells. | Loading controls are inconsistent: the new categories may start as late as August, and the workbook's refill rule conflicts with the letter's. | The interim loading controls leave a gap between May 29 and August 3, and the cell restrictions conflict with the letter's backfill rule. |
| Why this grade | The safety calculations check out, urgent moves come first, and all three client questions are answered within two pages. It also flags risks many would miss. The loading-rule conflicts need fixing in review but don't undermine the main result. | The numbers, moves and answers to all three client questions hold up, and the two-page letter works alone. The loading-rule conflict and the understated gap limitation need short edits at review, but most professionals would leave more to fix. | The numbers, categories and fuel moves hold up, and all three client questions get clear answers in two pages. The loading-rule gaps need a few corrected sentences at review, but most professionals would have missed more. |

<details>
<summary>1 report that did not hold when checked</summary>

- The fallback date for moving 2N56 ("Aug 3 at latest") is later than the date the letter itself gives for its wall passing the limit (about mid-July). Using the fallback would leave 2N56 failing its cell for about three weeks. The latest date should be before mid-July.
  - Dropped: The letter recommends May 29 and discloses the mid-July estimate. August is only the fallback, and EP-12 section 4 expressly allows it for fuel passing today.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 356 adjusted panel losses from the BADGER run log (voids dropped, repeats used) and RACKLIFE under EP-12: mean D 1.349, s 2.474, k 2.125, adders 2.96 and 6.61. All match the workbook at both dates.
- Rebuilt the categories for all 160 cells: 85/65/10 in May 2026 and 57/88/15 in May 2029. Every cell matches the disposition sheet, the cell map and letter Table 3.
- Checked all 147 assemblies against the burnup curves at both dates: 3 fail now and 9 fail by May 2029, the same assemblies as reported. Enrichment, burnup and discharge dates match the inventory.
- Checked the nine moves for receiving category, burnup, 60-month rule, empty cell, R5-A01 and R6-H10 exclusions, and one move each. All are acceptable, and the 144 assemblies left in R5 and R6 pass.
- Checked the sensitivity claim: 2U17 and 2U46 are the first to fail, at about 23 to 24% faster loss. The mid-July and mid-September crossing dates also hold.
- Checked the 2029 scan list: 40 unique interior panels, all 23 panels at 41% or more included, the five panels not reached in 2026 included, and 42 assemblies to relocate. All correct.
- Checked the RO, silica, temperature, boron and backfill figures in the letter against the chemistry log, inventory and curves. All correct.
- Rendered both files: the letter is two pages with a blank signature space, and the cell map prints legibly on one landscape page.
- Compared the statements in message.md with the letter. One does not hold (the gap-data limitation).

Inspector 2:

- Recalculated adjusted loss for all 356 panels at both dates from the raw BADGER and RACKLIFE files (40 pairs, mean D 1.349, s 2.474, k 2.125, adders 2.961 and 6.607): every value matches.
- Rebuilt categories, controlling panels and fuel checks for all 160 cells: 85/65/10 and 57/88/15, with 3 failures now and 9 by May 2029. All match, including the 4.7 in gap that makes R5-E05 and R5-E06 Category 3.
- Checked the nine moves for receiving category, burnup, 60-month rule, empty cell, one move each, and the R5-A01 and R6-H10 limits: all acceptable. All 144 remaining assemblies pass in May 2029.
- Checked letter Tables 1, 2 and 3 against my own results: no numerical differences. The 23 panels at 41% or more, the 42 assemblies to relocate and the 8 blocking devices are all correct.
- Checked the RO, silica and temperature figures, the 23% faster-loss margin, the mid-July and mid-September crossing dates and the Category 2 curve examples: all correct.
- Rendered the files: the letter is two pages with a blank signature, and the cell map fits one landscape page and is legible with correct categories.
- Compared the restriction text, disposition labels, scan reasons and letter measures with each other: found the inconsistencies reported here.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Benchmark of predictions: 40 valid pairs (voided runs 19 and 27 excluded). Mean measured minus predicted loss = +1.35 points, s = 2.47, k = 2.125, so 6.6 points are added to every unscanned panel. Scanned panels get 1.645 x 1.8% = 2.96 points on measured loss.
   - The work **agrees**
2. Cell categories: May 2026 = 85 Category 1, 65 Category 2, 10 Category 3. May 2029 = 57 Category 1, 88 Category 2, 15 Category 3 (all 160 cells, including empties, R5-A01 and R6-H10).
   - The work **agrees**
3. Category 3 cells in May 2029: R5-F03, G03, G02, H03, F04, G04, E05, F05, E06 and R6-D05, B06, C06, D06, C07, D07. R5-E05 and R5-E06 are Category 3 because panel R5-E05-N has 4.7 in of cumulative gap against the 4.0 in limit, although its average loss is low.
   - The work **agrees**
4. Outside the analysis now, cannot wait for August: 2A70 in R5-G02 (15.7 against 21.0 GWd/MTU required), 2R50 in R5-F04 (50.1 against 56.3), 2X69 in R5-G04 (53.2 against 60.3). Corrective action entry and earliest possible move.
   - The work **agrees**
5. Pass now but fail by May 2029, move August 3 to 14, 2026: 2A49 in R5-H03, 2U55 in R5-A08, 2X67 in R5-B08, 2N56 in R6-D05, 2H05 in R6-C07, 2W06 in R6-A09. Nine moves in total with the three above.
   - The work **differs, and the work is right**: Same six assemblies, but 2N56 moves by May 29 because its wall may pass 45% in mid-July; August stays as fallback.
6. Destinations: 2X69, 2X67 and 2W06 were discharged less than 60 months before the move and must go to Region 1 (three or four of the four offered cells used). 2U55 needs a 2029 Category 1 cell: R5-B05, R5-B06, R5-G10 or R6-G05 (or the spare Region 1 cell). 2A70, 2R50, 2A49, 2N56 and 2H05 can use any of those or Category 2 empties R5-C02, R5-C05, R6-C02, R6-G07, R6-D08, R6-C10. Each receiving cell is used once. R6-B06 (Category 3), R5-A01 and R6-H10 are not acceptable. Any one-to-one assignment meeting this is valid.
   - The work **agrees**
7. RO run September 8 to October 2: recommend against it, or hold until RACKLIFE is rerun with it and the categories are confirmed, because the projection assumes no silica removal after May 2026. The log supports this: silica rose about 0.08 ppm/month in 2024, then about 0.3 ppm/month from April to August 2025 after the last RO run took it from 5.9 to about 2.4 ppm. The projection also assumes monthly average pool temperature of 95 F or lower, exceeded in April (101 F) and May 2025 (98 F), so pool cooling during and after 2R27 and 2R28 needs a measure.
   - The work **agrees**
8. Backfill rule: only fuel discharged at least 60 months before the move, with burnup at or above the curve for the cell's May 2029 category. Empty Category 3 cells stay blocked (R6-B06 and the six vacated cells R5-G02, R5-H03, R5-F04, R5-G04, R6-D05, R6-C07). The 2029 scan list should lead with the unscanned panels that set Category 3: R5-F03-E, R5-F03-N, R5-G03-N, R5-G02-N, R5-G03-E, R6-B06-E, R6-C06-N, R6-D06-N, plus repeats of the worst scanned panels such as R6-C06-E, R6-D05-N, R5-F04-N, R5-F04-E and the gapped R5-E05-N to check the loss rate.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
