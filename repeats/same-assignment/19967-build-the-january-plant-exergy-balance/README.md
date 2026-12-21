# Build the January plant exergy balance

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 19967 of [Industrial Ecologists](../../../jobs/19-science/19-2041.03-industrial-ecologists/README.md)

> **O\*NET task:** Conduct analyses to determine the maximum amount of work that can be accomplished for a given amount of energy in a system, such as industrial production systems and waste treatment systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second attempt at the same assignment.** The agent did not know of [the first one](../../../jobs/19-science/19-2041.03-industrial-ecologists/19967-everyday-build-the-january-plant-exergy-balance/README.md). Both were graded in the same way at first, by different graders. The first one was graded again later, with the covering note.

| What was asked | Calculate the most work a food-waste digestion and power plant could have obtained from January's feed, and show where the unused potential went. |
|:---|:---|
| Employer (invented) | Howland Hook Organics Recovery, Inc., New York, NY |
| To hand over | Excel workbook and one-page exergy flow diagram (PDF) |
| Time a person needs from scratch | **18 hours** (three estimates: 17, 18, 20) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

## The request

> Matthew,
>
> The January exergy balance for the digestion and CHP plant is yours from today. I move to the transfer station project tomorrow and will not be picking this one up again. January was the first full month with Engine 2 and the new dump radiator meters, so there is no earlier workbook to roll forward. Build it clean.
>
> It goes to Rebecca Dominguez for capital planning on Thursday 12 February. She wants to know how much work the plant could have got from January's feed at most, how much it did get, and where the rest went.
>
> Hand over two files:
>
> 1. **An Excel workbook** (.xlsx), live formulas throughout, containing:
>    - the daily stream exergy calculation
>    - the monthly balance for each control volume and for the whole plant, with efficiencies, plus electrical exergy efficiency for each engine
>    - a table of the rejected streams, largest first: energy, maximum work, mean kW
>    - the outdoor-temperature sensitivity
>    - the four closure checks
> 2. **The exergy flow diagram** (PDF, one page).
>
> One addition for Rebecca. Denise has a quote for an ORC module on the dump radiator line. Next to the rejected streams, show the maximum work available at the quote's rated point and the quoted net output as a percentage of it. Nothing on price or payback. Denise is handling that.
>
> Put a summary on the first sheet that Rebecca can read without opening the others.
>
> Work to EM-07 Rev. 2 to the letter. If a number departs from it, say so beside the number. Tags are on PFD-100. Operator remarks are in the log, and the two handheld readings in there are good, so use them.
>
> Luis Hayes  
> Monday 9 February 2026
>
> Files:
> - EM-07_exergy_method_rev2.docx
> - PFD-100_revC.pdf
> - plant_log_2026-01.xlsx
> - lab_results_2026-01.csv
> - Quote_CF-26-0117_ORC.pdf

Files that came with it ([all of them as text](inputs-as-text.md)):

- [EM-07\_exergy\_method\_rev2.docx](inputs/EM-07_exergy_method_rev2.docx) · Word document, 40 KB
- [PFD-100\_revC.pdf](inputs/PFD-100_revC.pdf) · PDF, 42 KB
- [Quote\_CF-26-0117\_ORC.pdf](inputs/Quote_CF-26-0117_ORC.pdf) · PDF, 3 KB
- [lab\_results\_2026-01.csv](inputs/lab_results_2026-01.csv) · CSV table, 7 KB
- [plant\_log\_2026-01.xlsx](inputs/plant_log_2026-01.xlsx) · Excel workbook, 16 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [January\_2026\_exergy\_balance.xlsx](output/January_2026_exergy_balance.xlsx) · Excel workbook, 82 KB
- [January\_2026\_exergy\_flow\_diagram.pdf](output/January_2026_exergy_flow_diagram.pdf) · PDF, 66 KB

January\_2026\_exergy\_flow\_diagram.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="January_2026_exergy_flow_diagram.pdf, page 1" width="420"></a>

Covering note. The graders did not see it.

> Luis,
>
> The January workbook and the one-page exergy flow diagram are ready for Rebecca. All four closure checks pass, and no figure departs from EM-07 Rev. 2.
>
> | January 2026 | MWh | Mean kW | % of feed |
> |---|---|---|---|
> | Most work the feed could have done | 5,318.6 | 7,149 | 100% |
> | Obtained (net power 1,251.2, building heat 87.3) | 1,338.5 | 1,799 | 25.2% |
> | Rejected | 1,649.6 | 2,217 | 31.0% |
> | Destroyed inside the plant | 2,330.5 | 3,132 | 43.8% |
>
> - **Rejected, largest first:** digestate is 1,222.4 MWh, flare gas 229.1, dump radiator 114.7 and stack gas 83.4. The radiator carried 600.8 MWh of heat, but that heat could do only 114.7 MWh of work.
> - **Destroyed:** the engines and their heat exchangers account for 1,976.6 MWh, or 85% of it.
> - **Engines:** electrical exergy efficiency is 38.6% for Engine 1 and 38.0% for Engine 2.
> - **ORC quote:** the maximum work available at the rated point is 195 kW. The quoted 74 kW net is 37.9% of that.
> - **ORC, one addition:** January's radiator averaged 154 kW of maximum work. Its heat was below the module's 450 kW minimum on four days, judged on daily means. I put this beside the rated point, with nothing on price.
> - **Outdoor temperature (28.9 °F mean):** maximum work would be 19.9% higher for stack gas and 21.5% higher for the radiator.
>
> Four points where I had to make a call, each noted beside its number:
>
> 1. **Flare:** EM-07 gives CV-4 no outlet, which would make the flare gas destroyed, but it also lists flare gas as rejected. I counted it once, as rejected, so CV-4 destruction is zero. If it were counted as destroyed, 229.1 MWh would move from rejected to destroyed and nothing else would change. The next revision of EM-07 should settle this.
> 2. **Handheld readings:** I used the 157 °F and 158 °F readings for the whole of 19 and 20 January. They are spot readings, not daily means.
> 3. **Engine efficiency:** EM-07 does not define it per engine. I used gross power divided by the exergy of that engine's biogas.
> 4. **Digestate:** it has no energy figure, because EM-07 §9 does not ask for one.
>
> On the diagram, the three boiler flows are too thin to draw to scale. They are shown at a minimum line width, and the page says so.
>
> Files are in /work/output:
> - January_2026_exergy_balance.xlsx
> - January_2026_exergy_flow_diagram.pdf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the main monthly figures from the plant log and lab results, and they match. Everything requested is there. The two known slips, misplaced sub-rows and a wrong attribution in a note, change no figure or decision.
- **Nothing** (counts). Formulas follow the required method, source data match the log, all four checks pass, and the diagram agrees with the workbook. The two known slips, misplaced sub-rows and a loose note, change no figure and mislead nobody.
- **Nothing**. Recalculating the month from the plant log and lab results gave the same figures. Everything requested is there and the summary reads clearly. Two misplaced sub-rows in a supporting table and one loosely worded note mislead nobody.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. In the lower table on the Rejected sheet, the two 'of which Engine stack' rows sit under the dump radiator, as if they were parts of it. They belong under stack gas, one row higher. The figures are right. *(layout or craft)*
2. The Notes sheet says the EM-07 method expects a flow-weighted daily average for the radiator return temperature. EM-07 says no such thing; only the plant log does. The handheld readings were used as instructed and no figure changes. *(fact or figure)*

The verdict: The balance is sound: every main figure recalculates from the plant data, all four checks pass, and the summary and diagram are clear. The only faults are two misplaced rows in a supporting table and one note that credits a rule to the wrong document.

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
| What it does best | A correct, fully live balance that closes every check, with a first sheet that answers Rebecca's three questions in plain words. | Every requested figure is calculated live to the method, ties between workbook and diagram, and opens with a plain answer Rebecca can use. | Every stream figure I recalculated from the raw log and lab data matched, and the balance closes with live formulas throughout. |
| What holds it back | Two engine stack rows sit under the wrong stream in a backing table, and one note credits the method with something it never says. | The summary sheet is dense with small-print remarks, and two engine stack rows sit under the wrong heading on the Rejected sheet. | Small labelling slips: engine stack rows sit under the radiator, and one note credits the method with something only the log says. |
| Why this grade | Everything requested is there and the testing found no error that matters. The method is followed closely, interpretations are flagged beside the numbers, and the to-scale diagram is clear. The two slips change no figure. | It answers all three of Rebecca's questions in its first lines, follows the company method closely, passes all four checks and includes a clear to-scale diagram. The only slips are a misplaced pair of rows and one misattributed note. | Everything asked for is there and the numbers are right. The first page answers Rebecca's three questions in plain words, and the flow diagram is clear and to scale. The two slips change no figure. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Independent Python rebuild of every stream from the log, lab file and EM-07: feed 5,318.6, biogas 3,972.1, digestate 1,222.4, stack 42.2 + 41.2, radiator 114.7, net power 1,251.2 MWh. All match the workbook.
- CV balances and efficiencies (92.7 / 45.3 / 14.5 / 52.5%, plant 25.2%) and engine electrical efficiencies (38.6%, 38.0%) reproduced and match.
- Closure checks reproduced: +0.9%, +0.1%, -1.4%, and destruction of 2,330.5 MWh both ways. All pass.
- Sensitivity with T0 at 28.9 °F reproduced: stack 83.4 to 100.0 MWh, radiator 114.7 to 139.4 MWh. Match.
- ORC rated point reproduced: 1,026 kW heat, 195.1 kW maximum work, 74 kW net = 37.9%. Match. No price or payback content is shown.
- Log sheet compared cell by cell and lab results compared value by value with the inputs: no differences. The two handheld readings are used and flagged.
- Daily and Sensitivity formulas checked for consistency down all 31 rows, and the workbook recalculated in LibreOffice: no changed values, no errors.
- Summary text claims checked: 67% of flare loss on four days, 4 days below 450 kW, 85% of destruction in the engines. All correct.
- Diagram band widths measured from the PDF vectors: all to one scale (about 0.0379 pt/MWh) except the three boiler bands, which are disclosed as minimum-width lines. Labels are legible and match the workbook.
- Everything the brief asked for is present: daily calculation, balances, rejected table, ORC comparison, sensitivity, checks, first-sheet summary, one-page landscape diagram.

Inspector 2:

- Rebuilt the whole balance in Python from the log, lab file and EM-07. Every stream (feed, digestate, biogas by user, stacks, hot water services, power) matches the workbook to 0.1 MWh or better.
- Compared all 31 days x 38 log columns and all 85 lab rows with inputs/: no differences. The lab-period lookup picks the right composite.
- Recalculated the workbook in LibreOffice: no errors and no changed values. Formulas are live throughout.
- Stack gas combustion balance (dry O2, 20.95% O2 air, fuel mass plus air mass): derived independently, 42.2 and 41.2 MWh, agrees.
- Efficiencies for the plant, CV-1, CV-2, CV-3, CV-5 and each engine: definitions match EM-07 section 7 and the values are correct.
- Closure checks: gas +0.9%, COD +0.1%, loop heat -1.4%, destruction exact. All reproduced and all within tolerance.
- ORC rated point: 1,026 kW heat, 195.1 kW maximum work, 74 kW net = 37.9%. Correct, and no price or payback is shown.
- Sensitivity: mean TT-001 is 28.9 °F; stack 100.0 MWh, radiator 139.4 MWh. Correct.
- Summary text claims (67% of flare loss on four outage days, 4 days below 450 kW, 85% of destruction in CV-2): all reproduced.
- Handheld readings of 157 and 158 °F are used on 19 and 20 January and flagged beside the radiator figures.
- Diagram: measured band widths from the PDF vectors. They are to scale at 0.0379 pt/MWh, apart from the boiler bands, which are declared as drawn at 0.5 pt. One landscape page, labels match the workbook, nothing overlaps.
- Viewed the Summary, Balance, Rejected and Sensitivity page images, and searched a fresh PDF of the whole workbook for ### cells: none found, and nothing cut off on the pages viewed.
- Checked the Notes sheet statements against the EM-07 text: one wrong attribution found.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Maximum work in January's feed: about 5,319 MWh (mean 7,149 kW), from 1,408 t COD x 13.6 MJ/kg plus a very small physical term, summed daily. Conditioned biogas: 3,972 MWh (engine 1 1,918.4; engine 2 1,812.4; boiler 12.2; flare 229.1).
   - The work **agrees**
2. Work obtained: gross generation 1,428.3 MWh less auxiliaries EQ-110 120.1, EQ-250 33.5, EQ-450 23.6 = net power 1,251.2 MWh. Building heat exergy 87.3 MWh. Plant efficiency (1,251.2 + 87.3) / 5,318.6 = 25.2%. EQ-900 is excluded.
   - The work **agrees**
3. Rejected exergy, about 1,649.6 MWh: digestate 1,222.4 (mean 1,643 kW); flare gas 229.1 (308 kW; LHV energy 218.5); dump radiator 114.7 (154 kW; heat 600.8); engine stacks 83.4 (112 kW; sensible heat above T0 392.7). Stack mass from O2 balance is about 3,945 t for engine 1 and 3,821 t for engine 2.
   - The work **agrees**
4. Exergy destroyed, 2,330.5 MWh: CV-1 315.1, CV-2 1,976.6, CV-3 10.4, CV-4 0 (flare gas is counted as rejected), CV-5 28.4. The sum equals the plant-envelope figure: 5,318.6 - 1,251.2 - 87.3 - 1,649.6.
   - The work **agrees**
5. Efficiencies: CV-1 92.7%, CV-2 45.3%, CV-3 14.5%, CV-5 52.5%. Electrical exergy efficiency: engine 1 38.6%, engine 2 38.0% (gross kWh over biogas exergy to that engine).
   - The work **agrees**
6. Sensitivity with T0 at the January mean outdoor temperature of 28.9 F: dump radiator maximum work rises from 114.7 to 139.4 MWh (187 kW); stack gas from 83.4 to 100.0 MWh (134 kW).
   - The work **agrees**
7. ORC quote rated point (210 gpm, 194 to 158 F, 55 F ambient): heat 1,026 kW, maximum work 195 kW. Quoted net 74 kW is 37.9% of the maximum (7.2% of the heat), so it is within the limit.
   - The work **agrees**
8. Checks all pass: raw gas header 0.9% above the four user meters; COD out / in 100.1%; loop heat to users / heat supplied 98.6%; destruction closes exactly.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
