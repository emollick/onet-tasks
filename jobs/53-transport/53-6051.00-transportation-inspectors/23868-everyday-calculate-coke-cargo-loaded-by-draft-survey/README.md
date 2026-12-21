# Calculate coke cargo loaded by draft survey

[All jobs](../../../README.md) › [Transport](../../README.md) › [Transportation Inspectors](../README.md) › everyday assignment for O\*NET task 23868

> **O\*NET task:** Calculate gross and net tonnage, hold capacities, volumes of stored fuel and water, cargo weights, and vessel stability factors, using mathematical formulas.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work up a bulk carrier's cargo weight from its draft readings and tank soundings before and after loading, with a one-page statement for the ship's agent. |
|:---|:---|
| Employer (invented) | Crescent Reach Bulk Terminals, Inc., New Orleans, LA |
| To hand over | Excel workbook with cargo statement |
| Time a person needs from scratch | **5.5 hours** (three estimates: 5.5, 5.5, 6) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; Muse Ember: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Marine Inspection weekly meeting: notes**  
> Thursday, 17 September 2026, 10:00, river office, New Orleans  
> Present: Cynthia Thibodeaux, Scott Stephens, Samuel Wong, Gerald Gutierrez, Diana Harvey, Olga Spencer  
> Typed up by Cynthia
>
> **M/V Ionian Heron, job MI-26-0917**
>
> She finished loading coke at 0450 this morning. Samuel had the final drafts and soundings done by 0830, and Gerald took the initial set on Monday. Thank you both, those are lovely clear field sheets. Pelican Passe's bills of lading go by our draft survey weight, so we need the figures worked up.
>
> **Action item: Scott, by 0900 Friday**
>
> Please work up the full draft survey from the two field sheets and give us the cargo loaded, in metric, long and short tons. It should be one Excel workbook, laid out and calculated the way MI-12 describes.
>
> - The front sheet is the one-page statement of cargo. Olga will send it to Dufossat Ship Agencies at 1000 so they can cut the bills, so please have it ready to print and sign. Dufossat also asked for the fuel oil, gas oil and fresh water on board at each survey, so please include those tons on it.
> - Show our constant next to the one the vessel declared, and our cargo figure next to the Chief Officer's. Those can sit with the final survey sheet. They don't need to go to the agent.
> - Diana would love to see how we compare with her barge log. Please keep that on its own sheet, since it stays in house.
>
> In the job folder: both field sheets, the vessel's particulars and hydrostatic table, the tank sounding tables (Jeanette keyed them and Bernice checked them, bless them), Diana's barge log, and MI-12.
>
> Scott, I know this fills up your afternoon. Thank you for taking it on. She sits at the buoys until Friday afternoon, so there is time to get the statement signed on board.
>
> Cynthia

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Ionian\_Heron\_particulars\_and\_hydrostatics.pdf](inputs/Ionian_Heron_particulars_and_hydrostatics.pdf) · PDF, 21 KB
- [Ionian\_Heron\_tank\_sounding\_tables.xlsx](inputs/Ionian_Heron_tank_sounding_tables.xlsx) · Excel workbook, 47 KB
- [MI-12\_draft\_survey\_conventions.docx](inputs/MI-12_draft_survey_conventions.docx) · Word document, 38 KB
- [MI-26-0917\_barge\_discharge\_log.xlsx](inputs/MI-26-0917_barge_discharge_log.xlsx) · Excel workbook, 10 KB
- [MI-26-0917\_field\_sheet\_final.pdf](inputs/MI-26-0917_field_sheet_final.pdf) · PDF, 6 KB
- [MI-26-0917\_field\_sheet\_initial.pdf](inputs/MI-26-0917_field_sheet_initial.pdf) · PDF, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MI-26-0917\_draft\_survey.xlsx](output/MI-26-0917_draft_survey.xlsx) · Excel workbook, 66 KB
- [MI-26-0917\_statement\_of\_cargo.pdf](output/MI-26-0917_statement_of_cargo.pdf) · PDF, 45 KB

MI-26-0917\_statement\_of\_cargo.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="MI-26-0917_statement_of_cargo.pdf, page 1" width="300"></a>

Covering note. The graders had it too.

> Cynthia,
>
> The draft survey for M/V Ionian Heron, job MI-26-0917, is worked up to MI-12. The statement of cargo is the front sheet of the workbook and prints on one page, ready to sign.
>
> **Cargo loaded: 52,083 metric tons, 51,260 long tons or 57,412 short tons**
>
> | On board (MT) | Initial, 14 Sept | Final, 17 Sept |
> |---|---|---|
> | Fuel oil | 974.4 | 974.4 |
> | Gas oil | 180.2 | 171.6 |
> | Fresh water, including distilled | 283.5 | 250.6 |
>
> **Comparisons (none of these are on the statement)**
> - **Constant:** we found 290 MT against the 280 MT the vessel declared, a difference of 10 MT.
> - **Chief Officer:** his figure is 52,035 MT, so ours is 48 MT higher, or 0.09%. His working stayed on board, so I could not trace the difference.
> - **Diana's barge log:** the barges put 57,528 ST (52,188.5 MT) on the ship. We are 0.20% below that, inside the 0.5% that is normal for coke. Two barges went back with coke:
>   - TWD 1416 was never worked, so its 1,490 ST is left out.
>   - TWD 1484 had 612 ST left in it, which was read from barge drafts.
>
> I also ran the whole calculation separately outside the workbook, and it gave the same tons.
>
> **Before 1000 Friday**
> - **Olga should send only the statement.** The workbook also holds the barge comparison and the vessel's figures, so I added a PDF of the front sheet alone for her to print or send.
> - **The statement still needs both signatures.** I left the names, signatures and times blank for our inspector and for the Master or Chief Officer.
>
> The hydrostatic and sounding tables are at the back of the workbook because the formulas read from them.
>
> Files are in output/:
> - MI-26-0917_draft_survey.xlsx
> - MI-26-0917_statement_of_cargo.pdf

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

- **Nothing**. The cargo weight follows the house method and matches the field sheets, ship's tables and barge log when recalculated. The one-page statement is ready to print and sign, and in-house comparisons are kept off it.
- **Nothing** (counts). The readings, ship tables and barge log were copied correctly, and the calculation follows the house rules. The one-page statement is ready to print and sign, and the in-house comparisons are kept off it.
- **Nothing**. I recalculated the cargo from the field sheets and got the same 52,083 metric tons. The one-page statement is ready to sign, follows the house rules, and keeps the barge and constant comparisons off the agent's page.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The cargo figure of 52,083 metric tons is right and follows the house method at every step. The one-page statement is ready to print and sign, the in-house comparisons are kept off it, and nothing was found wrong.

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
| What it does best | The cargo figure is right and fully traceable, with every draft, trim and tank step shown in live formulas following the house rules. | The whole survey follows the house rules in live formulas, and the cargo figure of 52,083 metric tons can be traced back to every sounding. | The cargo figure is right and fully traceable, with live formulas running from field-sheet readings through every tank to a sign-ready statement. |
| What holds it back | The statement omits river density and drafts, and the fuel oil matching at both surveys goes without comment. | It adds little comment on the results, such as saying whether the constant and Chief Officer differences are acceptable. | It comes without a short note telling Cynthia the headline results, such as the near-unchanged fuel oil or the close match with the barges. |
| Why this grade | The tonnage is correct to the house method, the one-page statement is ready to sign, and in-house comparisons stay off it. A separate PDF lets Olga send only that page. Most inspectors' workbooks would be less transparent. | The cargo weight is right and every step can be checked. The one-page statement is ready to sign, and in-house comparisons stay off it. Most inspectors would leave a small slip or rougher sheets. | Every tank volume and correction I checked was right and follows the house rules. The one-page statement can be signed as it stands, and in-house comparisons stay off it. Most inspectors' workbooks would contain a slip or be rougher. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The cargo figure follows the house method, and the readings and ship's tables were carried over correctly. The one-page statement is ready to print and sign, and the in-house comparisons are kept off it.
- **Nothing** (counts). The cargo weight follows the house method and matches the field sheets and tank tables when recalculated. The one-page statement is ready to print and sign, and the in-house comparisons are kept off it.
- **Nothing**. The readings match the field sheets, the calculation follows the house rules, and the cargo tonnage holds up. The one-page statement is ready to sign, and the in-house comparisons are kept off it.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The survey is correct: a separate recalculation from the field sheets gives the same 52,083 metric tons. The one-page statement is ready to sign, the in-house comparisons are kept off it, and nothing was found wrong.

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
| What it does best | The cargo tonnage is right and fully traceable, with live formulas following the house method from the field readings to the signed statement. | The cargo figure is correct and fully traceable through live formulas, from drafts and soundings to a one-page statement ready to sign. | The whole survey is calculated correctly to the house method with live formulas, giving a cargo figure that can safely go on the bills. |
| What holds it back | The fuel oil total is identical at both surveys, and neither the statement nor the message explains that the ship was burning gas oil. | The statement leaves the inspector's name blank, and the full workbook prints to 18 pages because of the reference tables. | The long reference tables bring the workbook to 18 printed pages, and the statement's fuel and water table is unevenly spaced. |
| Why this grade | Every reading and correction I checked was right, and the one-page statement is ready to sign. Barge and vessel comparisons stay off it, and a separate PDF stops in-house figures reaching the agent. Few working inspectors deliver this cleanly. | The tonnage follows every house rule and no error that matters was found. In-house comparisons stay off the agent's page, and a separate PDF of the statement prevents an accidental disclosure. Most inspectors' workbooks would be rougher. | The tonnage is right and every step can be traced. The one-page statement is ready to sign, and in-house comparisons stay off it. It also warns against sending the agent the whole workbook and supplies a separate PDF. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked up both surveys independently in Python from the field sheets, hydrostatic table and sounding tables. Cargo came to 52,083.04 MT, 51,260.47 LT and 57,411.73 ST, which matches the statement.
- Checked the mark corrections for sign and distance: forward 2.10 m aft of FP, midship 0.80 m aft, aft 7.90 m forward of AP, 175.00 m between marks. Corrected trims of 2.3997 m and 0.1163 m match.
- Recalculated hydrostatic interpolation, first and second trim corrections (LCF sign forward and aft) and river density for both surveys. River displacements of 23,832.94 and 64,903.51 MT match.
- Recalculated every tank at corrected trim, with pressed-up tanks at 100% capacity. Ballast of 11,158.53 and 187.65 MT matches.
- Recalculated fuel oil (974.39 and 974.35), gas oil (180.22 and 171.55) and fresh water (283.53 and 250.65). All match, and the two equal fuel oil figures on the statement are genuine.
- Constant found is 290.26 MT against 280 declared. Cargo is 48 MT (0.09%) above the Chief Officer's 52,035. Both are shown on the final survey sheet as asked.
- Barge comparison: 57,528 ST discharged, 52,188.5 MT, difference -0.20%. The unworked barge and the 612 ST balance are treated correctly, and all 38 rows match the log.
- Compared all 201 hydrostatic rows, all 20 sounding tables with their capacities, and the Table 54B factors in the workbook with the inputs. No differences.
- Compared soundings, temperatures, densities and field notes on both tank schedules with the field sheets. No discrepancies.
- Traced the workbook formulas: they are live, unrounded until reporting, and contain no error values. Long and short tons are converted from the unrounded figure.
- Checked the statement's names, dates, port, shipper, agent and IMO number against the inputs. All are correct, both signature lines are present, and no in-house comparisons appear on it.
- Checked layout and printing: sheet order follows MI-12, all sheets are on letter paper, and the statement prints on one page in both the workbook and the PDF.
- Checked the figures in the message against the workbook and inputs. All agree.

Inspector 2:

- Worked up the full draft survey independently in code from the two field sheets, hydrostatic table, sounding tables and MI-12: 52,083.04 MT, 51,260 LT, 57,412 ST. Matches the workbook, PDF and message.
- Draft corrections to the perpendiculars and midship, 175 m between marks, corrected trims (2.3997 m and 0.1163 m) and mean of means (5.0979 m and 12.4963 m): all match.
- Hydrostatic interpolation, signs and sizes of the first and second trim corrections, and river density correction on both surveys: all match.
- Field sheet drafts, densities, soundings, temperatures and tank densities compared with the workbook entries: no keying errors found.
- Ballast, fuel oil, gas oil and fresh water recalculated tank by tank for both surveys: totals match (974.4/974.4, 180.2/171.6, 283.5/250.6 MT on the statement).
- All 201 hydrostatic rows, 20 sounding tables with capacities, and the Table 54B factors compared by code with the inputs: identical, and the named ranges point to the right blocks.
- Constant 290 MT against 280 declared, and cargo 48 MT (0.09%) above the Chief Officer's 52,035: correct and placed on the final survey sheet, not on the statement.
- Barge comparison: all 38 rows match the log, 57,528 ST discharged after taking off 1,490 and 612 ST, difference -0.20%: correct.
- Statement details (vessel, IMO number, flag, shipper, agent, ports, dates, completion time) checked against the inputs: correct, with signature lines for inspector and vessel.
- Workbook sheet order, live formulas, letter paper, one-page statement and separate one-page PDF checked; rendered pages show no cut-off or overlapping content in the survey sheets.
- Message claims checked against the files: figures and descriptions agree.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. The workbook follows MI-12, the drafts, hydrostatics, tank tables and conversions check independently, and the statement prints on one page with the required cargo, fuel and water figures and signature lines. It can be used as it stands.
- **Muse Ember (Meta): nothing**. Calculations, tank and hydrostatic tables, and barge comparison all verify against the field sheets and MI-12; the one-page statement, with on-board fuel and water, is ready to print and sign.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Cargo loaded: 52,083 MT (52,083.04) = 51,260 LT = 57,412 ST. Final net displacement 63,319.3 t less initial net displacement 11,236.3 t.
   - The work **agrees**
2. Initial survey (14 Sep): drafts corrected to perpendiculars F 3.923, M 5.090, A 6.322 m; trim 2.400 m by stern; mean of means 5.0979 m; table displacement 24,816.2 t; first trim correction -362.3 t (LCF 5.16 m forward of midship), second +48.4 t; displacement at river density 0.9970 = 23,832.9 t.
   - The work **agrees**
3. Final survey (17 Sep): corrected F 12.399, M 12.509, A 12.515 m; trim 0.116 m by stern; mean of means 12.4963 m; table displacement 66,707.3 t; trim corrections +7.8 t and +0.03 t; displacement at mean river density 0.99717 = 64,903.5 t.
   - The work **agrees**
4. Deductibles, initial: ballast 11,158.5 t, VLSFO 974.4 t, MGO 180.2 t, fresh water 283.5 t, total 12,596.7 t. Pressed-up double bottoms at 100% capacity, all others interpolated for sounding and trim.
   - The work **agrees**
5. Deductibles, final: ballast 187.6 t, VLSFO 974.4 t, MGO 171.6 t, fresh water 250.6 t, total 1,584.2 t.
   - The work **agrees**
6. Vessel's constant: 290 t (11,236.3 less light ship 10,946), against 280 MT declared, a difference of about 10 t.
   - The work **agrees**
7. Barge comparison: 57,528 ST discharged (59,630 ST origin less 2,102 ST left in two barges). Draft survey is 116 ST or 0.20% lower, inside the 0.5% usual for coke.
   - The work **agrees**
8. Chief Officer's figure is 52,035 MT; the draft survey is 48 MT (0.09%) higher.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
