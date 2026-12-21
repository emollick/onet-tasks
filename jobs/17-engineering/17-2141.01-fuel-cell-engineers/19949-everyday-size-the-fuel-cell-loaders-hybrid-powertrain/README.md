# Size the fuel cell loader's hybrid powertrain

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Fuel Cell Engineers](../README.md) › everyday assignment for O\*NET task 19949

> **O\*NET task:** Manage fuel cell battery hybrid system architecture, including sizing of components, such as fuel cells, energy storage units, or electric drives.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Choose the fuel cell, converter, battery and hydrogen cylinders for a hybrid wheel loader from measured duty cycles, and draw the architecture with ratings. |
|:---|:---|
| Employer (invented) | Brandvold Equipment Corporation, Wichita Compact Equipment Center, Wichita, KS |
| To hand over | Excel sizing workbook and one-page architecture diagram (PDF) |
| Time a person needs from scratch | **18 hours** (three estimates: 18, 18, 20) |
| Left for a person after the AI | **65 minutes**, so 94% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 65 minutes, 65 minutes, 70 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 22 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#cwl75h-hybrid** · Monday, November 16, 2026
>
> **Walter Day** 8:12 AM  
> @Logan Okafor architecture freeze for the fuel cell loader is Thursday. I need the energy side sized: fuel cell module, DC/DC, battery pack, hydrogen cylinders. Topology and both drives are locked.
>
> **Emeka Tran** 8:15 AM  
> EM-2 duty cycles are in the folder. Four tabs, 1 Hz, power at the inverter DC terminals. Shift schedule is in SYS-003.
>
> **Tunde Mensah** 8:19 AM  
> Candidate list issue 6 is there too. Use only what's marked Approved. Pack power numbers are already end of life and cold, don't derate them again.
>
> **Walter Day** 8:24 AM  
> SYS-003 rev C is the rule book. Smallest fuel cell that closes both shift blocks, then the lightest battery and cylinders that meet everything with it. I'm not paying for stack we don't need.
>
> Two things back from you:
>
> 1. Sizing workbook, .xlsx, live formulas. Loads by cycle and by block, the picks, why each other candidate is out, SOC through both blocks, hydrogen per block, mass rollup, and the margin against every requirement R1 to R12.
> 2. One-page architecture diagram, .pdf, with part numbers and ratings on it.
>
> **Lisa Armstrong** 8:31 AM  
> Please put peak and RMS amps on every HV branch of the diagram. I'm starting fuses and cable from it. Aux load list is rev 5, in the folder.
>
> **Walter Day** 8:33 AM  
> Noon Wednesday. It goes on the screen Thursday as is, so make it readable.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CWL75H-ELE-014\_aux\_load\_list\_r5.xlsx](inputs/CWL75H-ELE-014_aux_load_list_r5.xlsx) · Excel workbook, 7 KB
- [CWL75H-SYS-003\_system\_requirements\_revC.docx](inputs/CWL75H-SYS-003_system_requirements_revC.docx) · Word document, 40 KB
- [EM2\_duty\_cycles\_2026-11-04.xlsx](inputs/EM2_duty_cycles_2026-11-04.xlsx) · Excel workbook, 57 KB
- [FC\_hybrid\_component\_candidates\_iss6.xlsx](inputs/FC_hybrid_component_candidates_iss6.xlsx) · Excel workbook, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CWL75H\_architecture\_diagram.pdf](output/CWL75H_architecture_diagram.pdf) · PDF, 45 KB
- [CWL75H\_energy\_side\_sizing.xlsx](output/CWL75H_energy_side_sizing.xlsx) · Excel workbook, 4.6 MB

CWL75H\_architecture\_diagram.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CWL75H_architecture_diagram.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Walter, the sizing workbook and the one-page architecture diagram are ready for Thursday. The picks below meet R1 to R12 at 571 kg dry, against the 600 kg limit.
>
> | Item | Pick | Mass, kg |
> |---|---|---|
> | Fuel cell module | FC-32A | 118 |
> | DC/DC | DC-40B | 21 |
> | Battery pack | ES-25P | 236 |
> | Cylinders | 2 x HT-155 | 122 |
> | Fixed items | SYS-003 section 4 | 74 |
>
> - **Fuel cell:** the blocks need 23.8 kW average at the bus. An aged FC-32A gives 26.3 kW at 1,500 m; the FC-25A gives only 20.5 kW.
> - **Battery:** the two lighter approved packs fail. ES-17P misses R5, R6 and R7, and ES-31E misses R7.
> - **SOC:** it starts at 76% in both blocks and ends at 78% in the morning and 80% in the afternoon. The lowest point is 33%, against a 25% floor.
> - **Hydrogen:** the morning uses 5.96 kg and the afternoon 5.99 kg, from 7.06 kg usable. That leaves 15%, against the 10% required.
>
> **Raise these on Thursday**
> 1. **Dispenser:** R11 is met only if the dispenser corrects for temperature. If it stops at 350 bar with the gas at 40 °C, about 9% is left and R11 is missed. No larger listed cylinder fits the bay.
> 2. **Load growth:** about 3% more drive load than EM-2 logged brings the afternoon SOC close to the 25% floor, and 4% goes below it. The next module up, FC-45A, would make the powertrain 619.5 kg.
> 3. **Freeze start:** the candidate list has no -20 °C start data for the fuel cells. I checked cold days for energy and auxiliaries only.
>
> **My assumption on fuel cell control:** SYS-003 gives no control rule, so I assumed full output at 74% SOC and below, falling to minimum at 78%. Both blocks meet R4 from the 76% start. When SOC carries over day to day, the morning ends 2 points below its start and the afternoon recovers it. Please confirm you accept that reading of R4.
>
> **Lisa:** peak and RMS amps are on every HV branch of the diagram.
> - **HV auxiliaries:** the 10 A shown is an average. With the loads on, it is 15 A on a hot day and 22 A on a cold day, so fuse on those.
> - **Fuel cell branches:** these can run at full current continuously, so their peak and RMS are the same.
>
> The what-if table in "Checks and notes" holds stored results and won't update if you change the inputs.
>
> Files are in output/:
> - CWL75H_energy_side_sizing.xlsx
> - CWL75H_architecture_diagram.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 65 minutes | 2 | 2 |
| Without it | 2 hours | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The parts chosen are right and fit the limits, and the diagram gives the currents asked for. The battery-charge shortfall is disclosed, depends on an assumed control setting, and changes no part, weight or cable figure.
- **Nothing** (the middle answer). The chosen parts are right, fit, and stay under the weight limit. Branch currents are usable. The morning battery shortfall is disclosed and disappears with a control setting, so no part or decision at Thursday's freeze changes.
- **Nothing**. The chosen parts, weights, hydrogen and cable currents hold up against the rules. The morning battery shortfall is disclosed in the notes and is cured by a control setting, so Thursday's parts decision stays the same.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **1 hour 40 minutes**. Carry battery charge from block to block, retune the assumed fuel cell control until neither block ends lower, then rerun the checks and correct the headline, R4 rows and notes.
- **2 hours** (counts). Start each block at the charge the previous one left, adjust the assumed fuel cell control rule until neither block loses charge, then rerun and update results, headline and notes.
- **2 hours 30 minutes**. Carry the battery charge from block to block, retune the fuel cell control so neither block ends lower, then rerun and update the results, headline, notes and diagram.

**Confirmed mistakes**

Mistakes that matter:

1. The headline says every requirement is met, but only because both blocks restart at an assumed 76% battery charge. Carried over without plug-in, every morning after the first ends about 2 points lower than it started, failing R4. Only a back-tab note admits this. *(reasoning or advice)*

Slips that would do no harm:

1. A note says the morning battery shortfall is partly unavoidable because the fuel cell's minimum output exceeds the idle load. Raising the morning control thresholds by about 2 points keeps both blocks level with the same parts. *(reasoning or advice)*
2. The workbook says the next larger fuel cell would bring the powertrain to 619.5 kg. That keeps a battery too weak to absorb braking power with it; the heavier battery needed makes about 672.5 kg. The option is over the limit either way. *(fact or figure)*

The verdict: The component choices, hydrogen, mass and branch currents are sound, and the diagram is clear and usable. But the headline that every requirement is met is wrong: in daily use the battery ends each morning lower than it started, which only a back-tab note admits.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It picks the right parts from a live second-by-second model, with a calculated reason for every rejected candidate and clear currents on the diagram. | It picks the right parts, backed by a live second-by-second simulation, clear reasons for every rejected candidate and a fuse-ready diagram. | It picks parts that hold up, using a live second-by-second model, with a clear reason for rejecting every other candidate and usable currents on each branch. |
| What holds it back | The headline says every requirement is met, while a back-tab note admits the morning battery charge falls about two points in repeated daily running. | The headline says every requirement is met, while a back-tab note admits the morning battery charge ends about 2 points low on repeat days. | The headline says all requirements are met, but with charge carried over each morning ends about 2 points down, which only a back tab admits. |
| Why this grade | The parts chosen are sound and can be frozen Thursday. The overconfident headline on battery charge needs correcting, but a small control change fixes it without new hardware. Most engineers would deliver less checking and fewer warnings. | The part choices are right, everything requested is there, and it flags real risks such as warm hydrogen fills. The overstated battery-charge claim needs a small control setting change, not different parts, and is disclosed in the notes. | The chosen parts are right and everything requested is there, clear enough to show on Thursday. The battery-charge claim is overstated up front, but a small control setting change fixes it without changing any parts. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The chosen parts are right, fit and come in under the weight limit. The message openly flags the battery-charge caveat and asks for a decision. The larger fuel cell is too heavy either way, and the diagram gives correct fuse currents.
- **Nothing** (the middle answer). The part choices are right and every requested item is there. The daily battery-charge dip is openly flagged for a decision, the fallback is overweight either way, and correct fuse currents sit beside the averages.
- **Nothing**. The parts chosen are right and fit the weight limit, and the calculations are live. The battery-charge caveat is stated openly for Walter to accept, and the true auxiliary currents sit beside the averages. The remaining slips change no decision.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **65 minutes**
  - Run the requirements check on the charge carried over each day, show the morning's R4 miss in the table, banner and message opening, and update the figures that shift. (45 minutes)
  - Make the comparison table pick the lightest battery that passes braking with each fuel cell, then correct 619.5 kg to 672.5 kg in the summary, notes and message. (20 minutes)
- **65 minutes** (counts)
  - Run the two blocks with battery charge carried over, show the morning shortfall as failing R4 in the requirements table, banner, summary and message, and ask Walter to rule. (45 minutes)
  - Re-pick the battery for the larger fuel cell, making it ES-31P, and correct 619.5 to 672.5 kg, about 72 kg over, in the screening sheet, summary, notes and message. (20 minutes)
- **70 minutes**
  - Add the day-after-day run, where charge carries over, to the battery-charge (R4) checks, showing the morning's 2-point shortfall, and correct the summary banner and message to say so. (45 minutes)
  - Recalculate the larger fuel cell option with the heavier ES-31P battery its braking test requires, then replace 619.5 kg with 672.5 kg, over the limit, in workbook and message. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The summary banner says every requirement is met, but that relies on restarting each block at 76% battery charge. In daily running the morning ends about 2 points lower than it started, failing R4. Only the notes and message say so. *(reasoning or advice)*
2. The fallback to the larger FC-45A fuel cell is quoted at 619.5 kg. That keeps a battery which fails the work's own regenerative braking test with that module. The compliant battery makes it 672.5 kg, about 72 kg over the limit. *(fact or figure)*

Slips that would do no harm:

1. The notes call part of the morning charge shortfall unavoidable. It is not: lowering the assumed afternoon fuel cell control band by about 2 points lets both blocks end level on the design day with the same hardware. *(reasoning or advice)*
2. The diagram's "Peak" amps for the auxiliaries (10 A) and 24 V converter (4 A) are averages. With loads on they draw 15 to 22 A and about 10 A. Notes beside them give the right figures, so the harm is limited. *(fact or figure)*

The verdict: The component picks, loads, hydrogen and 571 kg mass are right and well supported by a live workbook and clear diagram. But the \"all requirements met\" banner hides a daily morning battery shortfall, and the larger fuel cell fallback is understated by 53 kg.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Picks the right fuel cell, converter, battery and cylinders, backed by a live second-by-second model and a clear margin for every requirement. | It picks parts that meet the rules and proves them with a live second-by-second run of both shift blocks and clear reasons for every rejected candidate. | It picks the right fuel cell, converter, battery and cylinders, and backs them with a live second-by-second model and clear reasons for each rejection. |
| What holds it back | The green "all met" banner hides that, in daily running, the morning block ends about 2 points of charge below its start. | The green "all requirements met" banner depends on restarting each block at 76% charge; in daily running the morning ends about 2 points down. | The summary says every requirement is met, though in daily running the morning ends about 2 points below its starting charge. |
| Why this grade | The selections are right and traceable, and the diagram can go on screen. The charge caveat is disclosed in the message, and the understated fallback weight does not change the decision. Most engineers would deliver less checking and fewer warnings. | The parts chosen are sound, the calculations are live and traceable, and real risks are flagged. The overconfident banner and an understated fallback weight need correcting, but neither changes the selection, and the message discloses the charge issue. | The parts chosen are right and fully supported, and the diagram is ready to show. The overconfident banner and understated fallback weight need correcting, but the message discloses the charge issue and the design stands. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt cycle means, peaks, regen and RMS from the EM-2 tabs: all match the Loads sheet.
- Rebuilt the auxiliary load from ELE-014 rev 5: 4.08 kW hot, 2.95 kW cold, matches.
- Wrote an independent 1 Hz simulation of both blocks: end SOC 78.1% and 80.2%, low 39.8% and 32.7%, hydrogen 5.96 and 5.99 kg, deepest draw 8.60 kWh, all match.
- Re-ran the carried-over, cold-day, new-stack, +3% and +4% what-ifs: the stored rows match.
- Checked R1 to R12, bay fits and the reason each candidate is out against SYS-003 and candidate list issue 6: the picks FC-32A, DC-40B, ES-25P and 2 x HT-155 hold, at 571 kg.
- Checked the Parts data against the source list: no transcription errors found.
- Recalculated the workbook in LibreOffice: no error cells, values reproduce.
- Entered FC-45A and DC-60B on Inputs: ES-25P then fails R7, 74 kW against 76.6 kW needed.
- Entered the carried-over start SOCs on Inputs: the headline changes to '1 requirement checks are NOT met' (R4, morning).
- Checked diagram ratings and branch amps against the Branch amps sheet: they agree, and the page is legible with no overlaps.

Inspector 2:

- Recomputed cycle means, peaks, regen and RMS from the EM-2 1 Hz tabs, and the hot and cold auxiliary totals (4.08 and 2.95 kW): all match the workbook
- Rebuilt the second-by-second SOC and hydrogen simulation independently: morning 78.1% end, 39.8% low, 5.96 kg; afternoon 80.2% end, 32.7% low, 5.99 kg; all match
- Re-ran the what-if cases (3% and 4% load, cold day, new stack, carried-over SOC): the stored results match
- Recalculated the whole workbook in LibreOffice: no numeric differences and no formula errors
- Checked part data, status, bay fit, converter windows and mass against candidate list issue 6 and SYS-003 rev C: the picks FC-32A, DC-40B, ES-25P and 2 x HT-155 at 571 kg are right
- Set FC-45A with DC-60B on the Inputs sheet: ES-25P then fails R7, and the true mass with a compliant pack is 672.5 kg, not 619.5 kg
- Set the start SOCs to the workbook's own day-to-day values: the R4 morning check turns to NOT MET
- Checked the diagram amps against the Branch amps sheet and SYS-003 section 5, and read the page for overlaps: values match and the page is readable; the branch 6 and 7 'peak' values are averages

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Loads: hot-day auxiliaries govern at 4.08 kW at the bus (cold day 2.95 kW; 24 V items divided by 0.90). Average bus load with auxiliaries is TL 31.3, LC 23.3, RD 18.4, GR 20.6 kW. Morning block 93.5 kWh (23.4 kW average), afternoon block 93.4 kWh (23.35 kW average). Peak 76.5 kW, strongest net regen -24.8 kW.
   - The work **agrees**
2. Fuel cell: FC-32A. Available at the bus = 32 x 0.90 (end of life) x 0.94 (1,500 m) x 0.97 (DC/DC) = 26.3 kW, above the block average. FC-25A gives 20.5 kW and FC-20L 16.4 kW, both under 23.4 kW, so neither is charge sustaining (R4). FC-45A and FC-60V are larger than needed; FC-60V also does not fit the bay.
   - The work **agrees**
3. DC/DC: DC-40B. FC-32A needs 108 to 188 V input, 35.2 kW and 293 A with 10 % margin (32 kW / 120 V = 267 A). DC-30B fails power and current, DC-40H fails input voltage range, DC-60B works but is 10.5 kg heavier.
   - The work **agrees**
4. Battery: ES-25P. The deepest draw with the fuel cell at full available output is 8.4 kWh in the afternoon block (7.1 kWh in the morning), so 9.3 kWh is needed with margin; ES-25P has 24.6 x 0.80 x 0.60 = 11.8 kWh. Fuel cell trip needs 84.1 kW (has 108). Regen needs 1.10 x (26.3 + 24.8) = 56.2 kW (has 74). Retrieval needs 1.8 kWh (has 2.95). Small differences from how losses are treated do not change the pick.
   - The work **agrees**
5. Battery rejects: ES-17P fails energy (8.06 kWh), trip power and regen; ES-31E fails regen (31 kW); ES-30F fails trip power (58 kW) and regen (45 kW); ES-25H fails bus voltage; ES-12T is samples only and fails energy and retrieval; ES-31P meets the electrical needs but is heavier and takes the total to 624 kg, over 600 kg.
   - The work **agrees**
6. Hydrogen: about 6.0 kg per block (5.97 morning, 5.99 afternoon with the fuel cell run hard then throttled; about 5.7 kg is the floor at flat average load). With 10 % left, about 6.3 to 6.7 kg usable is needed. Two HT-155 give 7.06 kg and fit: 2 x 430 + 3 x 25 = 935 mm in 950 mm. Two HT-122 give 5.56 kg, too little. HT-098 is too long with clearance; HT-205 and HT-244 are too tall for the 490 mm bay.
   - The work **agrees**
7. Mass: 118 + 21 + 236 + 122 + 46 + 28 = 571 kg against 600 kg, 29 kg in hand.
   - The work **agrees**
8. Branch currents at 288 V (ES-25P minimum): battery 266 A discharge peak (trip), 177 A charge peak, about 79 A RMS in truck loading; traction 157 A peak drive, 102 A peak regen, 76 A RMS (roading); pump 126 A peak, 62 A RMS (truck loading); auxiliaries about 14 A; DC/DC output about 108 A with a new module at rated power (about 91 A at the aged, 1,500 m output); DC/DC input 267 A at 120 V.
   - The work **differs, and the work is right**: Charge peak is 198 A, not 177 A: it uses a new stack at sea level, safer for fuses. Others match.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
