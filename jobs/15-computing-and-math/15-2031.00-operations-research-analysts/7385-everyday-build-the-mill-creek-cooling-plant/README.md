# Build the Mill Creek cooling plant availability model

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Operations Research Analysts](../README.md) › everyday assignment for O\*NET task 7385

> **O\*NET task:** Break systems into their components, assign numerical values to each component, and examine the mathematical relationships between them.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Break a district cooling plant into 29 units, value each from its outage records, and calculate how their failures combine into hours the plant cannot carry its load. |
|:---|:---|
| Employer (invented) | Harpeth Bend Reliability, Nashville, TN |
| To hand over | Excel availability workbook and one-page reliability block diagram (PDF) |
| Time a person needs from scratch | **22 hours** (three estimates: 20, 22, 22) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, 3 minutes) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Harpeth Bend Reliability. Job 26-017, Mill Creek Central Plant: handover**  
> Thursday, May 14, 2026
>
> Kyle,
>
> I go to the Paducah job on Monday, so Mill Creek is yours. The site walk, the record pull and the plant basis are done and agreed with the client. What is left is the availability model.
>
> Break the plant down to its tagged units, put a value on each one, and work out how they combine into hours when the plant can't carry its load. This is for Deepa Lopez, chief engineer at Mill Creek Campus Energy. She wants to see what each unit is worth, how the plant does at each level of load and over the year, and which units cost her the most hours.
>
> Hand over two files:
>
> 1. The availability workbook, .xlsx, built to MS-04. Keep it live. Deepa will change a repair time and expect the year and the ranking to move.
> 2. The reliability block diagram, one page, PDF. The tags and values on it must match the workbook.
>
> What you have:
>
> - `26-017_plant_basis_rev1.docx`: boundary, arrangement, what it takes to carry the load, which units are pooled
> - `26-017_equipment_register.xlsx`
> - `mccp_wo_export_20240501-20260430.csv`: two years of work orders
> - `mccp_load_hours_2025-26.xlsx`
> - `M-001_flow_schematic_rev4.pdf`
> - `HBR_MS-04_availability_workbooks.pdf`: our standard
> - `HBR_component_library_2026-1.xlsx`
>
> Two things I will not have go out wrong. Every unit value traces to its work order numbers or to its library line. And the two rules in MS-04 on small counts and shared events are followed as written, not improved on.
>
> No cover memo and no recommendations. Deepa asked for the numbers, and Scott Hollis will walk her through them. He checks both files on Wednesday, May 20, and they go to her on Friday the 22nd.
>
> Joyce West

Files that came with it ([all of them as text](inputs-as-text.md)):

- [26-017\_equipment\_register.xlsx](inputs/26-017_equipment_register.xlsx) · Excel workbook, 8 KB
- [26-017\_plant\_basis\_rev1.docx](inputs/26-017_plant_basis_rev1.docx) · Word document, 39 KB
- [HBR\_MS-04\_availability\_workbooks.pdf](inputs/HBR_MS-04_availability_workbooks.pdf) · PDF, 5 KB
- [HBR\_component\_library\_2026-1.xlsx](inputs/HBR_component_library_2026-1.xlsx) · Excel workbook, 7 KB
- [M-001\_flow\_schematic\_rev4.pdf](inputs/M-001_flow_schematic_rev4.pdf) · PDF, 33 KB
- [mccp\_load\_hours\_2025-26.xlsx](inputs/mccp_load_hours_2025-26.xlsx) · Excel workbook, 7 KB
- [mccp\_wo\_export\_20240501-20260430.csv](inputs/mccp_wo_export_20240501-20260430.csv) · CSV table, 29 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-017\_availability\_workbook\_rev0.xlsx](output/26-017_availability_workbook_rev0.xlsx) · Excel workbook, 171 KB
- [26-017\_reliability\_block\_diagram\_rev0.pdf](output/26-017_reliability_block_diagram_rev0.pdf) · PDF, 6 KB

26-017\_reliability\_block\_diagram\_rev0.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="26-017_reliability_block_diagram_rev0.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> The availability workbook and the one-page block diagram for Mill Creek are done and ready for Scott's check on Wednesday. Every tag and availability on the diagram matches the workbook. The plant as built should expect **14.46 short hours a year**, an availability of 0.998349.
>
> | Load | Hours per year | Availability | Short hours |
> |---|---|---|---|
> | Up to 1,200 tons | 5,087 | 0.999207 | 4.04 |
> | Over 1,200 to 1,800 tons | 1,634 | 0.999073 | 1.52 |
> | Over 1,800 to 2,400 tons | 1,030 | 0.998690 | 1.35 |
> | Over 2,400 to 3,600 tons | 1,009 | 0.992507 | 7.56 |
>
> **Most hours owned per year:**
> - NET-1: 4.12
> - CH-1: 3.59
> - CH-2: 2.95
> - CH-4: 2.33
> - loss of both utility services together: 2.12
> - CH-3: 1.42
>
> **The two MS-04 rules**
> - **Small counts:** the transformers, SWGR-1 and HDR-1 have no failures on record. The PLC pair has one (25-1020). All of these take both MTBF and MTTR from the library; everything else is valued from the record.
> - **Shared events:** the losses of both services on 05/20/2025 and 12/28/2025 are counted once each, as their own block in series. They are out of the UTIL-A and UTIL-B counts. I tagged the block SE-UTIL, which is not on the plant register.
>
> **Record items Scott may ask about**
> - 25-1040 and 25-1042 (CH-1) are one outage, and so are 25-1044 and 25-1045 (CT-4).
> - DP-2 was still out on 26-1060 when the record ended. It is cut off at 65.5 hours, so the real repair was longer than the model shows.
>
> **Changing a repair time:** Deepa types it in a yellow what-if cell, on Unit values for one unit or Group values for a whole pool. The year and the ranking then move, and the Results sheet says a what-if is in use. The diagram is fixed at the issued values and will not follow.
>
> I rebuilt the model separately and it gave the same figures, both as issued and after seven test changes. I recalculated the workbook in LibreOffice, not Excel, so open it once in Excel before it goes out.
>
> **To finish before issue**
> - "Drawn by" on the diagram is blank for you to fill in.
> - I dated both files 05/14/2026, Rev 0. Change that if you issue under another date.
>
> Files are in /work/output:
> - 26-017_availability_workbook_rev0.xlsx
> - 26-017_reliability_block_diagram_rev0.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | 3 minutes | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the unit values, yearly short hours and ranking from the source records, and they match. The workbook updates when a repair time changes, and the diagram agrees with it. The empty "Drawn by" box affects no result.
- **3 minutes** (counts). The numbers are right: I recalculated the yearly result from the raw records and it matched, and changing a repair time moves the results and ranking. Only a required name on the diagram is missing.
  - Put the name or initials of whoever drew the diagram in the empty 'Drawn by' box, which the office standard requires, and save the page again. (3 minutes)
- **4 minutes**. The numbers agree with an independent recalculation, trace to their sources, and update when a repair time changes. The only gap is an empty name box on the client drawing, which the office standard requires.
  - Put the name or initials of the person responsible in the empty "Drawn by" box on the block diagram and save the PDF again. (4 minutes)

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The 'Drawn by' box in the block diagram's title block is empty. The office standard requires the title block to say who drew the sheet, so a name or initials should be added before it goes out. *(missing)*

The verdict: The availability figures, unit values and ranking are correct and traceable to the plant's records, and the workbook updates properly when a repair time is changed. The diagram matches it; the only fault is an empty 'Drawn by' box.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every unit value traces to work orders or a library line, and changing one repair time moves the year and the ranking correctly. | Every unit value traces to its work orders or library line, and changing one repair time moves the year and the ranking correctly. | Every unit value traces to work orders or a library line, and changing a repair time moves the year and ranking correctly. |
| What holds it back | The diagram's "Drawn by" box is blank, though the office standard requires it, and some back sheets are very dense. | The "Drawn by" box on the block diagram is blank, though the office standard requires it. | The diagram's "Drawn by" box is blank, which the office standard requires to be filled before issue. |
| Why this grade | The numbers are right, the small-count and shared-event rules are followed as written, and the workbook updates when a repair time changes. Most professionals would slip somewhere in this record. Only a blank name box needs filling. | It avoids the traps in the records, such as linked repairs, shared power losses and an outage still open. The workbook stays live and the diagram matches it. Only a name is missing from the drawing. | The numbers are right, both strict counting rules are followed, and the workbook updates live when a repair time changes. Diagram and workbook agree. Only a missing name on the drawing needs fixing, which takes seconds. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. An independent recalculation from the raw records matched the availability figures, and changing repair times correctly moves the year and ranking. The diagram matches the workbook. Only the drafter's name is blank, openly left for the issuer to fill in.
- **Nothing** (counts). I recalculated the yearly figure and the top-ranked units from the raw records and they match. Changing a repair time updates the results as asked. The empty "Drawn by" box is openly flagged and affects no number or decision.
- **3 minutes**. The unit values match the plant's records, both house rules were followed, and changing a repair time moves the year and the ranking. Only the required name on the diagram is missing, and the message says so.
  - Type the name of the person responsible into the empty "Drawn by" box on the diagram, which the office standard requires before it goes to the client. (3 minutes)

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The 'Drawn by' box in the block diagram's title block is empty, though the office standard requires a name there. The cover message says so and asks for it to be filled in before issue. *(missing)*

The verdict: The availability figures, unit values and ranking are right, trace to the work orders or library, and update when a repair time is changed. The diagram matches the workbook. The only gap is a blank 'Drawn by' box, which the cover message points out.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | better | about the same | better |
| What it does best | Every unit value traces to work orders or a library line, and changing a repair time correctly moves the year and the ranking. | Every unit value traces live from work orders or library line to the year and ranking, with both office rules followed exactly. | Every unit value traces to its work orders or library line, and the year and ranking move live when a repair time changes. |
| What holds it back | The diagram's "Drawn by" box is blank, and some wide workbook sheets print very small. | The diagram's required "Drawn by" box is blank, and the wide workbook sheets print very small. | The "Drawn by" box on the diagram is blank, and the dense helper sheets and long formulas take effort to check. |
| Why this grade | The numbers are right, and the office's rules on small counts and shared events are followed exactly. The workbook responds properly to changes and the diagram matches it. Only a name box is left to fill. | The figures are right, the tricky record items are handled by the rules, and changing a repair time moves the year and ranking. The diagram matches the workbook. Only a name box remains to be filled. | The record's traps (linked work orders, shared power losses, renamed tags, an open outage) are handled as the standard requires. The figures hold, the model is live and the diagram matches. Only a name box is left to fill. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the whole model in Python from the CSV, register, library and load table. All 15 MTBF/MTTR values, the 4 level availabilities, the year (0.998349, 14.46 h) and all 30 importance figures match the workbook.
- Compared all 74 forced and 74 planned work orders, the 10 library lines and the 18 load rows with inputs/. No differences.
- Checked the MS-04 rules: parent work orders merged (25-1040/1042, 25-1044/1045), open outage 26-1060 cut off at 65.5 h, train 3 exposure from 09/01/2024, and T1-T5 mapped to CT-1 to CT-5. All correct.
- Small counts rule: TX, SWGR-1, PLC and HDR-1 take both MTBF and MTTR from the library, and everything else uses the record. Correct.
- Shared events rule: two events are carried as SE-UTIL over the full window and kept out of the UTIL counts, with UTIL exposure left alone. Correct.
- Typed 7 what-if sets (single unit, whole pool, shared event, MTBF and MTTR, zero MTTR) and recalculated in LibreOffice. The year and ranking moved and matched my model to about 1e-11, with no error cells and all Checks reading OK.
- Read the formulas: live from the work orders to the Results sheet, inputs coloured, no macros, number formats as MS-04 section 7.
- Compared the block diagram with the workbook: every tag, availability, number needed and level figure agrees. Series and parallel logic is right, it is one landscape page, and nothing overlaps.
- Compared the figures in message.md with the workbook. All agree.
- Checked the diagram title block against MS-04 6.2: 'Drawn by' is empty.

Inspector 2:

- Rebuilt the whole model independently in Python from the work order CSV, register, library, plant basis and MS-04. Failures, forced hours, exposure, MTBF, MTTR and availability match for all 15 value groups.
- Plant availability and short hours match at all four load levels and for the year (0.998349, 14.46 h).
- Structural weight, hours owned and half-repair gain match for all 30 blocks to about 1e-9, and the ranking order is the same.
- Small-count rule: TX, SWGR-1, HDR-1 (no failures) and the PLC pair (one failure) take both MTBF and MTTR from the correct library line. Everything else is valued from the record.
- Shared-event rule: the 05/20/2025 and 12/28/2025 events are counted once each, with full-window exposure, and kept out of the UTIL counts. UTIL exposure is left alone.
- Parent and child work orders, the open DP-2 outage (65.5 h), T1-T5 retagging and the train 3 start on 09/01/2024 are all handled as the basis and MS-04 require.
- Compared all 148 F and P work order rows, the library lines and the load table cell by cell with inputs/. No differences.
- Ran 7 what-if cases through LibreOffice (single unit, pool, MTBF, zero MTTR, and unit overriding pool). The year, importance figures and ranking matched my model each time, with no formula errors and all checks OK.
- Diagram: tags, availabilities, series/parallel logic, k-of-n by load level and the results table agree with the workbook. It is one landscape page and legible.
- Diagram title block checked against MS-04 6.2: client, plant, job number, date and revision are present. 'Drawn by' is blank.
- Checked the figures and work order statements in message.md against the workbook and the record. They are correct.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Year-weighted plant availability 0.998349, or 14.46 short hours a year. This is the hours-weighted sum over the four load levels of power x controls x trains x cells x pumps x headers, confirmed by simulation.
   - The work **agrees**
2. Four load levels follow from 1,200 tons per train and cell and 1,800 tons per pump. Up to 1,200 tons (1 train, 1 cell, 1 pump): 5,087 h, A 0.999207, 4.03 short h. 1,200-1,800 (2,2,1): 1,634 h, A 0.999073, 1.51 to 1.52 short h. 1,800-2,400 (2,2,2): 1,030 h, A 0.998690, 1.35 short h. 2,400-3,600 (3,3,2): 1,009 h, A 0.992507, 7.56 short h.
   - The work **agrees**
3. Chillers on own record (failures, forced h, MTBF, MTTR, A): CH-1 9, 708.50, 1,849, 78.7, 0.959170. CH-2 7, 515.00, 2,407, 73.6, 0.970337. CH-3 4, 174.75, 3,584, 43.7, 0.987958 (exposure starts 09/01/2024). CH-4 6, 376.50, 2,832, 62.8, 0.978323. The CH-1 parent and child orders of March 2025 are one 267 h outage.
   - The work **agrees**
4. Pooled and single units from the record (failures, forced h, MTBF, MTTR, A): STR 5, 146.00, 13,388, 29.2, 0.997824. CWP 7, 380.50, 9,525, 54.4, 0.994326. CT 13, 859.00, 6,654, 66.1, 0.990168 (T1-T5 rows included, CT-4 parent and child merged). DP 7, 597.00, 7,415, 85.3, 0.988629 (open DP-2 outage cut off at 65.5 h). UTIL 5, 25.00, 7,003, 5.0, 0.999287. NET-1 4, 8.25, 4,378, 2.1, 0.999529.
   - The work **agrees**
5. Library values are used where the pooled count is none or one: TX 0.999846 (0 failures), SWGR-1 0.999959 (0), HDR-1 0.999964 (0), PLC 0.999925 (1 failure).
   - The work **agrees**
6. The shared loss of both utility services (05/20/2025, 2.75 h and 12/28/2025, 1.50 h) is its own series block: 2 events, 4.25 h, MTBF 8,758, MTTR 2.1, A 0.999757. These hours are left out of UTIL-A and UTIL-B.
   - The work **agrees**
7. Group availability by level: power with shared block and SWGR-1 0.999716, controls 0.999529, headers 0.999964 at every level. Trains 0.999999 for 1 of 4, 0.999865 for 2 of 4, 0.993684 for 3 of 4. Pumps 0.999999 for 1 of 3, 0.999615 for 2 of 3. Cells 0.999991 for 3 of 5, about 1 otherwise.
   - The work **agrees**
8. Ranking by hours owned per year: NET-1 4.12, CH-1 3.59, CH-2 2.95, CH-4 2.33, shared utility loss 2.12, CH-3 1.42, CWP-3 0.66, CWP-4 0.60, CWP-2 0.55, each DP 0.53, CWP-1 0.48, SWGR-1 0.36, HDR-1 0.31, STR units 0.18 to 0.25, all others under 0.01. Structural weight is near 1 only for the series blocks (NET-1 0.998820) and about 0.010 to 0.013 for chillers. Half-repair gain: NET-1 2.06, CH-1 1.76.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
