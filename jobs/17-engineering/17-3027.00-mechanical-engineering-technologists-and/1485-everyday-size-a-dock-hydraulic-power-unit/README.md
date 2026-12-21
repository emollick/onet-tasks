# Size a dock hydraulic power unit

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechanical Engineering Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 1485

> **O\*NET task:** Calculate required capacities for equipment of proposed system to obtain specified performance and submit data to engineering personnel for approval.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Calculate the pump, motor, cylinder, cooler, accumulator and line capacities for a river terminal's new hydraulic power unit and submit them for engineering approval. |
|:---|:---|
| Employer (invented) | Brunot Fluid Power LLC, Pittsburgh, PA |
| To hand over | Excel calculation workbook and completed Word capacity data sheet |
| Time a person needs from scratch | **12 hours** (three estimates: 12, 12, 13) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **WORK ORDER 26-014-03**  
> **Brunot Fluid Power LLC, Pittsburgh, PA**
>
> | | |
> |---|---|
> | Opened | Tue 2/10/2026, 7:48 AM |
> | Opened by | Patricia Rojas, PE (projas@brunotfluidpower.com) |
> | Assigned to | Kyle Drummond |
> | Customer | Glenwood Bend Terminal Co. |
> | Job | Dock hydraulic system replacement |
> | Due | Thu 2/12/2026, noon |
> | Priority | High |
>
> **Work required**
>
> Kyle, size the new dock HPU for Glenwood Bend and send me the capacities for approval.
>
> Size these:
>
> - boom luff cylinders, bore and rod
> - pump
> - electric motor
> - reservoir
> - oil cooler
> - return filter
> - gate accumulator
> - suction, mains and working lines
>
> Also check the existing winch motors against what we'll ask of them, and give me the compensator, relief, volume stop and precharge settings.
>
> The customer's requirement and Frank Kelly's answers to my questions are attached. Marvin was on site 1/29 and his survey is attached too. I've already run the boom cylinder loads, so use mine. Size to ES-04 and pick from ES-04A.
>
> Leave the valve stand and controls off. Stephen has those.
>
> **Hand over**
>
> 1. Calculation workbook, .xlsx, with live formulas. I check these line by line, so show inputs, units and where each number came from.
> 2. F-07, filled in, .docx. Leave section 7 blank for me.
>
> If a pick is close to a limit, say so in the F-07 notes. Bernice orders the pump and motor off the signed F-07 Friday morning, so it has to stand on its own.
>
> PR
>
> **Attachments**
>
> - GBT_performance_requirement_dock_hydraulics.pdf
> - 2026-02-04_FKelly_RE_five_questions.eml
> - 26-014_field_survey_MRice.xlsx
> - 26-014_boom_cylinder_loads.pdf
> - ES-04_HPU_sizing_rules.pdf
> - ES-04A_standard_components.xlsx
> - F-07_equipment_capacity_data_sheet.docx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-02-04\_FKelly\_RE\_five\_questions.eml](inputs/2026-02-04_FKelly_RE_five_questions.eml) · email, 2 KB
- [26-014\_boom\_cylinder\_loads.pdf](inputs/26-014_boom_cylinder_loads.pdf) · PDF, 4 KB
- [26-014\_field\_survey\_MRice.xlsx](inputs/26-014_field_survey_MRice.xlsx) · Excel workbook, 9 KB
- [ES-04A\_standard\_components.xlsx](inputs/ES-04A_standard_components.xlsx) · Excel workbook, 12 KB
- [ES-04\_HPU\_sizing\_rules.pdf](inputs/ES-04_HPU_sizing_rules.pdf) · PDF, 7 KB
- [F-07\_equipment\_capacity\_data\_sheet.docx](inputs/F-07_equipment_capacity_data_sheet.docx) · Word document, 38 KB
- [GBT\_performance\_requirement\_dock\_hydraulics.pdf](inputs/GBT_performance_requirement_dock_hydraulics.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-014\_F-07\_equipment\_capacity\_data\_sheet.docx](output/26-014_F-07_equipment_capacity_data_sheet.docx) · Word document, 41 KB
- [26-014\_HPU\_sizing\_calculations.xlsx](output/26-014_HPU_sizing_calculations.xlsx) · Excel workbook, 64 KB

26-014\_F-07\_equipment\_capacity\_data\_sheet.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="26-014_F-07_equipment_capacity_data_sheet.docx, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="26-014_F-07_equipment_capacity_data_sheet.docx, page 2" width="420"></a>

Covering note. The graders had it too.

> Patricia,
>
> The F-07 is filled in with section 7 left blank, and the calculation workbook is live. Everything passes ES-04 with parts from ES-04A, and the existing winch motors can stay.
>
> | Item | Pick | Margin |
> |---|---|---|
> | Boom cylinders (2) | MC-5-3-48: 5 in bore, 3 in rod | bore 35%, rod buckling 3.4% |
> | Winch motors (existing) | 1,993 of 2,250 psi, 247 of 390 rpm | 12.9% on pressure |
> | Pump | VP-85LS | 4.2% |
> | Electric motor | EM-50 | 5.6% on short-time limit |
> | Reservoir | RT-120 | 11.5% |
> | Oil cooler | AC-40 | 26% |
> | Return filter | RF-90 | 25% |
> | Gate accumulator | BA-10 | 65% |
>
> | Setting | Value |
> |---|---|
> | Compensator | 2,600 psi |
> | Main relief | 2,850 psi |
> | Volume stop | 35.9 gpm |
> | Precharge | 1,080 psig |
>
> **Lines**
> - **Mains:** 2 in suction hose, 1-1/2 in pressure main, 2 in return main.
> - **Working lines:** 1-1/4 in to both winches, 1 in to the boom and gate.
>
> **Your call**
> - **Is EM-50 enough motor?** Hauling with the boom moving takes 52.1 hp. That is over nameplate but inside the 55 hp short-time limit. EM-60 also fits the spare MCC bucket and would carry it under nameplate. I followed ES-04 and picked EM-50.
>
> **Before Bernice orders Friday**
> - **Winch motor displacement:** The 17.9 cu in/rev is from the 2023 rebuild invoice, because the WH-1 plate is painted over. The pump and motor picks hold from 16.5 to 19.1. Someone should confirm the number, and if it differs the settings need rerunning.
> - **Pump details:** ES-04A doesn't give rotation, shaft or porting, and the PO needs them.
> - **Customer copy:** Glenwood Bend asked for the capacities for its file before we order.
>
> **For Stephen**
> - **Winch pressure:** If a tow hangs up, the winch motors see 2,600 psi against a 2,250 psi rating. The winch sections need their own pressure limit.
> - **Gate cylinder:** Its pressure rating isn't in the survey, and the new relief is 850 psi above the old one.
> - **Also in the F-07 notes:** section flow settings and accumulator charging.
>
> I used your boom loads as given, and a rework from your geometry agrees. I assumed creep haul is at full 14,000 lb pull and the accumulator sits at the HPU. The F-07 shows Kyle as preparer and is dated 2/12, the due date. Change either if needed.
>
> Files are in output/:
> - 26-014_HPU_sizing_calculations.xlsx
> - 26-014_F-07_equipment_capacity_data_sheet.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The sizes, picks and settings follow the company's rules, and the form states the close calls plainly. The label and unused inputs in the workbook change no figure, so the engineer can review and sign it.
- **Nothing** (counts). The sizes, settings and equipment picks follow the company's rules and the customer's figures, and the form clearly flags the close calls. Two unused inputs and one typed label in the workbook change no result or order.
- **Nothing**. Every item asked for is sized to the company's rules, and the main figures I recalculated agree. Close picks and open questions are stated on the form. Two unused inputs and one typed label change no result.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The workbook says changing any blue input updates everything. The rope-layer and travel inputs drive no formula, and the summary's winch motor label is typed, so it would still read 17.9 if displacement changed. Today's figures are right. *(does not work)*

The verdict: Every size, setting and line pick follows the company's sizing rules, and the data sheet clearly flags the close limits and what to confirm before ordering. The only fault is small: two workbook inputs and one summary label do not update as the workbook claims.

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
| What it does best | Every size and setting follows the company rules through live, sourced formulas, and the notes flag the close picks and what to settle before ordering. | Every pick, setting and line size follows the company rules correctly, and the notes tell the engineer which are tight and what to confirm before ordering. | Every size and setting follows the company rules correctly, and the notes flag close picks and open questions before anything is ordered. |
| What holds it back | The notes run to fourteen items, and the cooler pick rests on an interpretation that would otherwise call for the next size up. | The workbook claims every input drives the results, but the rope-layer and travel inputs do nothing and one summary label is typed. | The notes are dense, and the workbook's claim that every blue input updates everything is slightly overstated. |
| Why this grade | All equipment, lines and settings are sized correctly and can be traced line by line. It also warns about the unverified winch motor size and possible winch overpressure, which many experienced people would miss. The only slips are harmless. | All equipment is sized correctly under the company's rules, with traceable live calculations. The notes flag tight margins, an unverified winch figure and valve pressure risks that many experienced technicians would miss. The only slips are harmless. | All equipment picks and settings check out, the calculations are live and sourced, and the form warns about tight motor, pump, rod and cooler choices. Most experienced people would miss some of those warnings or make a slip. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every size and setting I reworked from the customer's numbers and company rules came out right. Close calls and unconfirmed site facts are clearly flagged for the engineer. The one typed label in the workbook changes no result.
- **Nothing** (counts). Every size and setting follows the company's rules and holds up when recalculated. Close calls and open questions are stated on the form. The one typed label that does not update changes no result or order.
- **Nothing**. The sizes and settings I checked by hand follow the company's rules and parts list. Close picks and open questions are stated on the form. Two spreadsheet inputs that feed nothing don't affect any present result.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The workbook says changing any blue input updates everything. Rope layers and working travel feed no formula, and the summary's winch motor size (17.9) is typed text, so it stays put if that input is corrected. Present results are unaffected. *(does not work)*

The verdict: The equipment sizes, settings and line sizes are all correct under the company's rules, and close limits and open questions are clearly flagged for the engineer. The only fault is minor: a few workbook cells do not update as the sheet claims.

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
| What it does best | Every pick follows the company sizing rules correctly, and the approval sheet warns of each tight margin and each fact to confirm before ordering. | Every pick follows the sizing rules with traceable live formulas, and the notes flag tight margins and real risks before ordering. | Every pick and setting follows the company sizing rules correctly, with sourced live formulas and near-limit choices plainly flagged for the engineer. |
| What holds it back | The workbook claims every blue input drives the results, but rope layers, working travel and one summary label do not update. | The workbook claims every input drives results, but rope layers, travel and one typed displacement label do not update. | A few inputs, such as rope layers and the summary's winch motor size, are not wired through despite the claim that everything updates. |
| Why this grade | All equipment sizes and settings check out, the calculations are traceable line by line, and the notes catch risks many would miss, such as winch overpressure and an unverified motor size. The only slips are harmless. | All equipment is sized correctly to the company's rules and is easy to check. It also warns about the tight motor, unverified winch data, winch over-pressure and the cooler assumption, which most technicians would miss. | All equipment sizes and settings check out, the form is complete enough to order from, and it warns about tight margins, an unverified motor size and winch overpressure that many technicians would miss. |

<details>
<summary>1 report that did not hold when checked</summary>

- The cooler is undersized for the stated duty. The heat load credits 20.0 hp of winch motor output, but mode 1 is defined as 14,000 lb at 35 ft/min, which needs only 16.6 hp at the motor shaft. On the required duty the need is 0.407 hp/°F. AC-40 gives 0.402 at the actual 20.4 gpm return flow, so it fails and the next size up, AC-58 (0.573), is the pick. The F-07 and the message instead show AC-40 passing with about 26% margin. F-07 note 12 mentions the other result under 'Other' but keeps AC-40, and the message does not mention it at all.
  - Dropped: It pairs 32.5 hp at first-layer flow and third-layer pressure with a slower winch's output. Consistent figures by layer need 0.26 to 0.29; AC-40 passes.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Winch by layer: 1,993 psi on layer 3, 247 rpm and 20.38 gpm on layer 1. Matches; existing motors pass.
- Boom cylinders: 14.55 sq in needed, 5 in bore at 1,334 psi, 3 in rod SF 3.62, 2-1/2 in rod SF 1.75. Matches.
- Boom load table reworked from the geometry: agrees at the angles checked.
- Line sizes, velocities and Table 2 losses recalculated: 1-1/4 in winch, 1 in boom and gate, 2 in suction, 1-1/2 in pressure, 2 in return. All match.
- Mode flows, outlet pressures and hp: 32.5, 52.1, 43.3 and 9.1 hp. Match.
- Pump VP-85LS, motor EM-50, reservoir RT-120, filter RF-90: correct under ES-04.
- Settings: 2,600 compensator, 2,850 relief, 35.9 gpm volume stop, 1,080 psig precharge. Correct.
- Accumulator: 5.57 gal of gas needed, BA-10 at 9.2 gal. Correct.
- Cooler: the pick depends on the motor output credited. At the required 14,000 lb and 35 ft/min, AC-40 falls short.
- ES-04, Table 2 and ES-04A values copied into the workbook match the source files.
- Workbook recalculated with winch displacement at 16.5, 16.6 and 19.1: picks hold as claimed and settings update, but one Summary label does not.
- F-07 page images: all sections filled, section 7 blank, nothing cut off or overlapping.

Inspector 2:

- Worked the whole sizing independently from inputs/ before comparing. Winch 1,993 psi, 247 rpm and 20.38 gpm; boom 1,334 psi and 12.24 gpm; gate 1,005 psi and 9.79 gpm (14.69 gpm emergency). All match.
- Modes: 20.4, 32.6, 27.9 and 5.8 gpm at 32.5, 52.1, 43.3 and 9.1 hp. Match. Continuous and short-time calls agree with the Kelly email and ES-04 5.2.
- Picks VP-85LS, EM-50, RT-120, AC-40, RF-90, BA-10 and MC-5-3-48 all come out as the next standard size up under ES-04 and ES-04A.
- Settings: compensator 2,600, relief 2,850, volume stop 35.9 and precharge 1,080 all follow ES-04 3.3, 4.2 and 8.4.
- Lines: checked velocity and Table 2 loss for every line. 1 in fails for WH-1 at 235 psi, 3/4 in fails for the boom at 225 psi, and 1-1/4 in fails the pressure main at 15.2 ft/s. Submitted sizes are right.
- Cooler: need is 0.319 hp/°F with motor output at mode 1 flow and pressure, against 0.402 for AC-40. The other basis (0.407, AC-58) is correctly disclosed in note 12.
- Compared the ES-04 constants, Table 2 and ES-04A values in the workbook with the source files. No transcription errors.
- Recalculated the workbook in LibreOffice. No error cells and no differences from stored values.
- Changed inputs (motor displacement, air temperature, boom load, run length). Picks and settings moved correctly, and the stated 16.5 to 19.1 cu in/rev range holds.
- Checked the numbers in the F-07 notes: 212 psi back pressure, 34.4 gpm, 57.3 hp, 131°F, SF 1.75 and 15.6%. All correct.
- Compared F-07 and message.md with the workbook. Figures agree, section 7 is blank and every requested item is present.
- Looked at all F-07 page images and the workbook page images. Nothing overlapping or cut off in the content.
- Traced which Inputs cells feed formulas. Rope layers (C10) and working travel (C9) feed nothing.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Winch check: third-layer pitch dia 20.375 in, drum torque 142,625 lb-in, motor torque about 5,111 lb-in (31.2:1, 0.97^3 x 0.98), pressure about 1,993 psi at 0.90 mechanical, under the 2,250 psi rating. First-layer pitch dia 16.875 in gives about 247 rpm and 20.4 gpm at 35 ft/min, under 390 rpm.
   - The work **agrees**
2. Boom cylinders: 5 in bore, 3 in rod, 48 in stroke (MC-5-3-48). Highest load 24,880 lb gives 1,334 psi (4 in bore would be 2,084 psi, over 1,800). Euler factor at 112.4 in is 3.62 for 3 in rod, against 3.5 (2-1/2 in rod gives 1.75). Pair needs 12.24 gpm for 40 s.
   - The work **agrees**
3. Pump: governing mode is shift haul plus boom, 20.38 + 12.24 = 32.6 gpm (creep + boom + gate is 27.9 gpm). Design flow with 10% is 35.9 gpm, needing 4.98 cu in/rev; select VP-85LS, 5.19 cu in/rev, about 37.4 gpm available, 4% margin. Volume stop 35.9 gpm.
   - The work **agrees**
4. Electric motor: pump outlet 1,993 + 88 line + 300 = about 2,382 psi. Continuous shift haul 32.5 hp; shift haul plus boom 52.1 hp short-time; creep + boom + gate about 43 hp. EM-50 meets ES-04 (55 hp short-time allowed) and the 60 hp bucket limit; the 52.1 hp peak over nameplate should be noted.
   - The work **agrees**
5. Settings: compensator 2,600 psi (2,382 + 200 rounded up to next 50), relief 2,850 psi, accumulator precharge 1,080 psig.
   - The work **agrees**
6. Reservoir 107.6 gal required, select RT-120. Return filter 71.8 gpm required, select RF-90. Cooler: 32.5 hp in less 20.0 hp motor output = 12.5 hp, 14.4 hp with 15%, over 45 deg F = 0.32 hp/deg F at 20.4 gpm; select AC-40 (0.40).
   - The work **agrees**
7. Gate accumulator: 0.979 gal stroke x 1.25 = 1.224 gal oil; P1 = 1,005 + 77 + 100 = 1,183, rounded to 1,200 psig; P2 1,900 psig; gas volume about 5.6 gal, so BA-5 (4.9 gal) is short; select BA-10 (9.2 gal).
   - The work **agrees**
8. Lines: suction 2 in hose (3.7 ft/s); pressure main 1-1/2 in (10.4 ft/s; 1-1/4 in is 15.2); return main 2 in (5.8 ft/s; 1-1/2 in is 10.4); both winches 1-1/4 in (8.6 ft/s, 88 psi on WH-1; 1 in loses about 235 psi); boom 1 in (8.2 ft/s, 70 psi); gate 1 in (9.8 ft/s, 77 psi at 14.7 gpm emergency flow).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
