# Build the January plant exergy balance

[All jobs](../../../README.md) › [Science](../../README.md) › [Industrial Ecologists](../README.md) › everyday assignment for O\*NET task 19967

> **O\*NET task:** Conduct analyses to determine the maximum amount of work that can be accomplished for a given amount of energy in a system, such as industrial production systems and waste treatment systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Calculate the most work a food-waste digestion and power plant could have obtained from January's feed, and show where the unused potential went. |
|:---|:---|
| Employer (invented) | Howland Hook Organics Recovery, Inc., New York, NY |
| To hand over | Excel workbook and one-page exergy flow diagram (PDF) |
| Time a person needs from scratch | **18 hours** (three estimates: 17, 18, 20) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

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

- [Exergy\_balance\_2026-01.xlsx](output/Exergy_balance_2026-01.xlsx) · Excel workbook, 99 KB
- [Exergy\_flow\_diagram\_2026-01.pdf](output/Exergy_flow_diagram_2026-01.pdf) · PDF, 47 KB

Exergy\_flow\_diagram\_2026-01.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Exergy_flow_diagram_2026-01.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> The January workbook and the one-page flow diagram are ready for Rebecca. All four closure checks pass, and a separate recalculation outside the workbook gave the same monthly figures.
>
> | January 2026 | MWh | Mean kW | % of feed |
> |---|---|---|---|
> | Maximum work in the feed | 5,318.6 | 7,149 | 100% |
> | Got: net power 1,251.2, building heat 87.3 | 1,338.5 | 1,799 | 25.2% |
> | Left the plant unused | 1,649.6 | 2,217 | 31.0% |
> | Destroyed inside the plant | 2,330.5 | 3,132 | 43.8% |
>
> - **Rejected streams, largest first:** digestate is 1,222.4 MWh, flare gas 229.1, dump radiator 114.7 and stack gas 83.4.
> - **Flare:** 72% of the flare gas burned on the five days an engine was down for part or all of the day. January therefore overstates a normal month's surplus.
> - **Engines:** 1,976.6 MWh is destroyed in the engines, more than all the rejected streams together. Electrical exergy efficiency is 38.6% for Engine 1 and 38.0% for Engine 2.
> - **ORC quote:** maximum work at the rated point is 195.1 kW, and the quoted 74 kW net is 37.9% of it. The rated point needs 1,026 kW of heat. The radiator averaged 808 kW in January and was below the module's 450 kW minimum on four days. I put that beside the quote so nobody reads 74 kW as a monthly average.
> - **Outdoor temperature:** at January's mean of 28.9 °F, the radiator rises to 139.4 MWh and the stacks to 100.0 MWh.
>
> **EM-07 points, marked beside the numbers**
> 1. **Departure:** the dump radiator figures for 19 and 20 January use the two handheld readings, as you asked, not daily means. A 2 °F error in both would move the month by 0.4 MWh.
> 2. **Conflict in the method:** §2 gives the flare no outlet, which would make its gas destroyed, but §7 lists it as rejected. I counted it once, as rejected. The other reading moves 229.1 MWh from rejected to destroyed and leaves plant efficiency unchanged. Agnieszka may want to fix this in the next revision.
> 3. **Not defined in EM-07:** I took engine electrical efficiency as gross generation over biogas exergy, because the CHP auxiliaries are not metered by engine.
> 4. **Constants missing from §5:** I added the gas constant, molar masses and unit conversions, listed separately on the Constants sheet.
>
> The diagram is drawn from this version of the workbook and will not update if an input changes. Boiler hot water (1.8 MWh) is too thin to see at scale, so it is drawn at a minimum width and marked.
>
> Files are in output/:
> - Exergy_balance_2026-01.xlsx
> - Exergy_flow_diagram_2026-01.pdf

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

- **Nothing**. The figures follow the company method, the checks pass and the summary answers Rebecca's questions. One diagram label shows the plant's true total power use on a band carrying most of it, which misleads nobody on any decision.
- **Nothing** (counts). I recalculated the monthly stream totals from the plant log and lab results, and they match. Everything requested is there. The 177.1 label is the correct total for plant power use, with each branch labelled, so it misleads nobody.
- **Nothing**. I recalculated the main figures from the raw plant data and they match. Everything requested is there, with a clear summary. One diagram label gives the correct plant power total on a slightly narrower band, which misleads nobody.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. On the flow diagram, the green band across the top is labelled 177.1 MWh of plant power use but is drawn at, and carries, only 153.6. The other 23.5, for pumps and fans, branches off elsewhere. The label should read 153.6. *(layout or craft)*

The verdict: The balance is sound: recalculating from the plant log and lab data gives the same results, and the first-sheet summary is clear and flags its one departure from the method. The only fault is one diagram label that does not match its band.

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
| What it does best | The first sheet tells Rebecca in plain words what work was possible, what was got and where the rest went, all backed by live formulas. | The first sheet answers Rebecca's three questions in plain words, backed by a fully live, correctly closed balance that follows the method. | The first sheet answers Rebecca's three questions in plain words, backed by a live, fully traceable balance that passes all four checks. |
| What holds it back | One band on the flow diagram is labelled 177.1 MWh but carries only 153.6, so a careful reader may pause there. | One green band on the flow diagram is labelled 177.1 MWh but drawn at, and carries, only 153.6. | One band on the flow diagram is labelled 177.1 MWh but carries only 153.6, because pumps and fans branch off elsewhere. |
| Why this grade | Everything asked for is there and no mistake that matters was found. It flags the method's conflict over flare gas, marks the handheld readings beside the numbers, and warns against misreading the quote. One diagram label is slightly off. | Everything requested is there and the numbers hold. It catches the conflict in the method over flare gas, marks the handheld readings beside the figures, and warns against misreading the quote. One mislabelled band does no harm. | Everything asked for is there and the numbers hold up. It flags departures and a conflict in the method beside the figures, and warns against misreading the vendor's rated output. The only slip is one diagram label. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the main monthly figures from the plant log and they match. Everything requested is there, with departures marked. One diagram label gives the plant's total power use beside a slightly narrower band, but no result changes.
- **Nothing** (counts). I recalculated the monthly figures from the plant log and they match. Everything requested is there, with departures marked. The diagram's one loose label gives the correct plant-wide total and changes no result or decision.
- **Nothing**. I recalculated the monthly energy figures from the raw logs and they matched. Everything requested is there, with departures marked. One diagram label gives the plant's correct total power use beside a slightly narrower band, which changes no result or decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. On the flow diagram, the green loop is labelled "Power used by the plant 177.1" but is drawn at, and splits into, only 153.6 MWh. The other 23.5, for pumps and fans, leaves separately, so it looks counted twice. The loop should read 153.6. *(layout or craft)*

The verdict: The workbook is sound: recalculating from the plant log and lab results gives the same balance, efficiencies, sensitivity and checks, and departures from the method are flagged. The only fault is one diagram label, 177.1 on a band that carries 153.6 MWh.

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
| What it does best | Follows the method day by day with live formulas, and flags each departure and the method's own flare contradiction beside the numbers. | The first sheet answers the capital planner's three questions at once, with correct live figures and each departure from the method flagged beside its number. | Follows the method closely with live formulas, flags each departure beside its number, and gives Rebecca a one-page answer she can read alone. |
| What holds it back | On the flow diagram, the plant power loop is labelled 177.1 but drawn at 153.6, so pump and fan power looks counted twice. | On the diagram, the plant power loop is labelled 177.1 but drawn at 153.6, so pump and fan power looks counted twice. | On the diagram, the plant-power loop is labelled 177.1 but drawn at 153.6, so pump and fan power looks counted twice. |
| Why this grade | Everything requested is there and the figures hold up. The first page tells a capital planner what she needs, including a useful caution on the heat recovery quote. The only confirmed slip is one diagram label. | Everything requested is there and the sums hold. It handles failed sensors and a contradiction in the method openly, and warns against misreading the equipment quote. The one slip is a diagram label that changes no result. | Everything requested is there, the balance closes, and the method's contradiction over flare gas is caught and explained. It also warns against misreading the quoted output. The only flaw is one misleading label on the diagram. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated all daily stream exergies independently in Python from the log, lab file and EM-07 constants: feed 5,318.6, digestate 1,222.4, flare 229.1, radiator 114.7, stacks 83.4, net power 1,251.2, building heat 87.3 MWh. All match.
- Control volume destruction (315.1 / 1,976.6 / 10.4 / 0 / 28.4, total 2,330.5 MWh) and every efficiency, including Engine 1 at 38.6% and Engine 2 at 38.0%: match.
- Four closure checks recalculated: +0.9%, +0.1%, -1.4%, and exact. All are within tolerance.
- Sensitivity at the 28.9 °F mean outdoor temperature: radiator 139.4 and stacks 100.0 MWh. Match.
- ORC rated point: 1,026 kW heat, 195.1 kW maximum work, 74 kW net = 37.9%. Match. Four days below 450 kW confirmed (13, 26, 27 and 28 January).
- Flare share on engine-down days (72% on 5 days) and the 0.4 MWh effect of a 2 °F handheld error: confirmed.
- Log and lab sheets compared with the inputs: log values identical; lab results, streams and analytes identical. Daily formulas are consistent down all 31 rows.
- Workbook rendered and the summary, balance, rejected streams, sensitivity, checks and notes pages viewed: readable, with departures marked beside the numbers.
- Diagram band widths measured from the PDF vectors (0.05 pt per MWh): the bands checked are to scale, except that the plant-power band does not match its label.

Inspector 2:

- Independent Python rebuild of the whole month from the log, lab file and EM-07: feed 5,318.6, net power 1,251.2, building heat 87.3, rejected 1,649.6 and destroyed 2,330.5 MWh all match the workbook
- CV destruction (315.1 / 1,976.6 / 10.4 / 0 / 28.4 MWh), all CV and plant efficiencies, and engine efficiencies of 38.6% and 38.0%: match
- Rejected streams, both energy and maximum work, including the stack combustion balance: match
- Sensitivity at 28.9 °F: radiator 139.4 MWh, stacks 100.0 MWh: match
- Four closure checks (+0.9%, +0.1%, -1.4%, exact): reproduced, all pass
- ORC rated point: 1,026 kW heat, 195.1 kW maximum work, 74 kW is 37.9%; radiator averaged 808 kW and was below 450 kW on 4 days: match
- Log, Lab and Remarks sheets compared cell by cell with inputs: no data differences; handheld 157 and 158 °F readings used
- Workbook formulas: live, consistent down the daily columns, no typed-over daily results, no error values
- Flare share on the five engine-down days: 71.7%, stated as 72%: correct
- Diagram band widths measured at 288 dpi against the 500 MWh scale block: the main bands measured are to scale, except the band labelled 'Power used by the plant 177.1'
- Page images viewed: nothing unreadable that affects the results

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

### Done a second time

Another agent did this assignment again, without knowing of the first attempt: [second attempt](../../../../repeats/same-assignment/19967-build-the-january-plant-exergy-balance/README.md). Another author wrote a different assignment for the same O\*NET task, and it was done too: [second assignment](../../../../repeats/new-assignment/19967-build-the-october-mill-available-work/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
