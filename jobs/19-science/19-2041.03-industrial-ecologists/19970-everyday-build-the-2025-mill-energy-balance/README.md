# Build the 2025 mill energy balance

[All jobs](../../../README.md) › [Science](../../README.md) › [Industrial Ecologists](../README.md) › everyday assignment for O\*NET task 19970

> **O\*NET task:** Examine local, regional, or global use and flow of materials or energy in industrial production processes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Trace a year of gas, oil, steam and electricity through an Indianapolis paperboard mill by production area, compare it with 2024, and draw the energy flow diagram. |
|:---|:---|
| Employer (invented) | Fall Creek Paperboard Company (about 1,400 employees), Indianapolis, IN |
| To hand over | Excel energy balance workbook and one-page Sankey diagram PDF |
| Time a person needs from scratch | **22 hours** (three estimates: 20, 22, 24) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> Fri 16 Jan 2026
>
> Lauren,
>
> I'm off to the capital projects group on Monday, so the mill energy balance is now yours. I'm glad it's going to you. I've put everything for the 2025 one in this folder, and all the December bills and meter totals are in.
>
> Nancy needs two things by Thursday the 22nd. She is taking them into the annual energy review with Dwight on the 28th.
>
> 1. **Energy_Balance_2025.xlsx.** The full balance for 2025, month by month with the annual total, showing where the gas, oil and bought power went by area. Use the same areas, columns and key figures as the 2024 issue so the two years can sit side by side. Put 2024 next to 2025 in there, with a short note on each change that matters and what caused it. Please keep the formulas live, because Nancy likes to trace a number back to its meter.
>
> 2. **Energy_Flow_2025.pdf.** A Sankey of the year on one landscape page, from fuel and power coming in, through the boilers and turbine, to the areas and the losses. We've never had one, and Dwight has asked for it twice. He'll be looking at it on the meeting room screen, so make it readable from a few chairs back.
>
> What's in the folder:
>
> - EB-100, the rules we use for the balance
> - SK-2107, the steam and power drawing with the meter locations
> - Adam's meter list
> - the 2025 meter export, monthly totals
> - Dana's utility bills workbook
> - Janice's production tons, with the operating log and degree days
> - the 2024 balance as issued
>
> Two meters had a dead month, stock prep steam in June and water and effluent power in September. Section 7 of EB-100 says how to fill them.
>
> Thank you for taking this on. I've enjoyed looking after it, and I think you will too.
>
> Brian
>
> Brian Kelley  
> Energy & Utilities, Fall Creek Paperboard Company, Indianapolis Mill

Files that came with it ([all of them as text](inputs-as-text.md)):

- [EB-100\_Energy\_Balance\_Basis\_rev4.docx](inputs/EB-100_Energy_Balance_Basis_rev4.docx) · Word document, 38 KB
- [Energy\_Balance\_2024\_Issued.xlsx](inputs/Energy_Balance_2024_Issued.xlsx) · Excel workbook, 8 KB
- [Meter\_Export\_2025.csv](inputs/Meter_Export_2025.csv) · CSV table, 29 KB
- [Meter\_List\_rev7.xlsx](inputs/Meter_List_rev7.xlsx) · Excel workbook, 8 KB
- [Production\_and\_Log\_2025.xlsx](inputs/Production_and_Log_2025.xlsx) · Excel workbook, 9 KB
- [SK-2107\_Steam\_and\_Power\_Flow.pdf](inputs/SK-2107_Steam_and_Power_Flow.pdf) · PDF, 45 KB
- [Utility\_Bills\_2025.xlsx](inputs/Utility_Bills_2025.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Energy\_Balance\_2025.xlsx](output/Energy_Balance_2025.xlsx) · Excel workbook, 73 KB
- [Energy\_Flow\_2025.pdf](output/Energy_Flow_2025.pdf) · PDF, 44 KB

Energy\_Flow\_2025.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Energy_Flow_2025.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> The 2025 balance workbook and the one-page energy flow diagram are finished and ready for Nancy. The balance closes every month, and unaccounted steam, electricity and gas stay within their EB-100 ranges all year.
>
> **The year**
>
> | | 2024 | 2025 |
> |---|---|---|
> | Energy in, MMBtu | 3,374,496 | 3,413,686 |
> | Site MMBtu/ton | 10.366 | 10.557 |
> | BM1 MMBtu/ton | 6.270 | 6.220 |
> | BM2 MMBtu/ton | 6.428 | 6.769 |
> | Boiler efficiency | 81.5% | 81.5% |
> | Condensate return | 66.2% | 59.5% |
>
> **What moved energy per ton** (my estimates, MMBtu/ton)
> - **Colder year, +0.087:** there were 20% more heating degree days, which shows up in building heat and carton plant gas.
> - **BM2 condensate to sewer, +0.065:** pump P-417 was out from 11 August to 19 November. It is fixed.
> - **BM2 third press open since 8 September, +0.063:** this is still costing about \$30,000 a month in fuel, based on December. The spare roll is due in February, so Dwight may ask about it.
> - **BM1 hood repair in May, −0.022:** hood gas per ton is down about 11% since the repair.
>
> April also has a cost that doesn't show in the MMBtu. With TG-1 down for inspection, Feed A demand reached 13,140 kW, adding about \$140,000 in demand charge.
>
> **Meter and oil points**
> - **Filled months:** following section 7, June stock prep steam is 6,626 klb and September water and effluent power is 1,137,868 kWh. Both are marked orange.
> - **BM2 condensate:** I left the low and zero readings from August to November as they are. The condensate really was going to sewer.
> - **February oil:** the tank dips show 310 gal burned, but the log extract has no test fire. Someone in the powerhouse could confirm it. It is too small to affect the result.
>
> **Using the workbook**
> - The 2025 sheet uses the same cells as the 2024 issue. Formulas trace from the annual figure to the month and then to the meter or bill.
> - The notes on each change are in "2025 vs 2024", with the estimates behind them in "Cause workings". The dollar figures are extra to EB-100.
> - The issue date and preparer are left for you to add on the first sheet.
>
> On the diagram, electricity to each area includes compressed air, and steam is net of returned condensate.
>
> Files are in output/:
> - Energy_Balance_2025.xlsx
> - Energy_Flow_2025.pdf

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

- **Nothing**. Every meter reading matches the source, the totals close, and both missing months are filled by the mill's rule. The causes of change are explained and sized, and the one-page chart is clear and agrees with the workbook.
- **Nothing** (counts). Every meter reading matches the source, the two missing months are filled by the mill's rule, and the balance closes. The year-on-year causes are explained and sized, and the one-page chart agrees with the workbook and reads clearly.
- **Nothing**. The meter readings match the export, the two dead months are filled by the mill's rule, totals balance every month, causes fit the operating log, and the one-page diagram agrees with the workbook and reads clearly on screen.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook follows the mill's own rules, closes every month, traces each figure back to its meter or bill, and explains the changes from 2024 with sized causes. The one-page flow chart matches it and is easy to read. No mistakes were found.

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
| What it does best | Explains each year-on-year change with a sized cause, backed by live workings that trace back to the meters and close to zero. | It sizes each cause of the 2024 to 2025 change with live, cross-checked workings that trace back to meters and bills. | It sizes each cause of the 2024 to 2025 change with live workings, so Nancy can trace any number back to its meter. |
| What holds it back | The 2025 versus 2024 sheet is dense and prints very small, and the preparer and issue date are left blank. | The comparison sheet is wide with small type when printed, and the issue date and preparer are left to be added. | The comparison sheet is dense, with long notes in small type, and the open third press is not flagged up front. |
| Why this grade | The balance follows the mill's own rules, matches last year's layout and adds up every month. It puts numbers on what drove the change, and the one-page flow chart is clear on a meeting room screen. | The balance follows the mill's rules, closes every month and traces to each meter. It explains the year's changes with sized causes, and the one-page flow chart is clear enough for a meeting room screen. | Both files are complete, follow the mill's rules and balance every month. The causes are correct and measured, which most people would only describe. The one-page flow diagram is clear enough for a meeting room screen. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The readings match the meter export, the two dead months are filled by the mill's rule, and every month balances. Changes from 2024 are explained and sized, and the one-page diagram agrees with the workbook and reads clearly.
- **Nothing** (counts). I recalculated the annual figures from the meters, bills and tons, and they match. The two missing months are filled by the mill's rule, causes are explained, formulas are live, and the diagram is clear and agrees.
- **Nothing**. My recalculation from the meters and bills matches the main totals. The rules are followed, both dead months are filled correctly, causes are explained and the one-page diagram reads clearly. Only the issue date and name need typing in.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook balances every month, traces each figure back to its meter or bill, and explains the changes from 2024 with sized causes. The one-page energy flow diagram matches it and reads clearly. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It sizes each cause of the rise in energy per ton with live formulas that trace back to meters and bills. | It closes the balance every month with traceable formulas and puts a worked size on each cause of the change from 2024. | The balance closes every month with live formulas back to each meter, and each year-on-year change is tied to a logged cause with an estimated size. |
| What holds it back | The year-on-year notes sit in a wide sheet that prints very small, and minor diagram labels are small for a meeting room screen. | The comparison sheet is wide and dense, with small print and some long notes that Nancy must work through. | The comparison sheet is wide and prints very small, and the issue date and preparer are left for the user to fill in. |
| Why this grade | The balance follows the mill's own rules, matches last year's layout and handles the dead meters properly. It explains what drove the change in numbers, and the one-page diagram is clear. Most professionals would not go this far. | The numbers follow the mill's rules, dead meters are filled correctly, and each change is explained and sized. The one-page diagram is clear on a meeting screen. Most professionals would not size the causes this thoroughly. | The figures follow the mill's own rules, dead meter months are filled correctly and marked, and causes are sized as well as named. The one-page diagram reads easily on a screen. Most professionals would deliver less explanation. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the full 2025 balance independently from the meter export, bills, dips and tons. All 8 areas, the losses, the unaccounted lines and the key figures match (3,413,686 MMBtu, 10.557 MMBtu/ton, 81.5% boiler efficiency, 59.5% condensate return).
- Compared every monthly meter reading in the Meters sheet with the CSV export. The only two differences are the two BAD months.
- Recalculated the section 7 fills: FT-203 June is 6,626.2 klb and EM-12 September is 1,137,868 kWh. Both match and both are shaded orange.
- Checked the meter traps. EM-04 is not double counted, EM-06 is added, MWh and kWh units are handled, monthly gas heat content is used, and the BM2 zero condensate is kept as real. All are right.
- Checked monthly closure and the three unaccounted lines. Closure is zero, steam is 2.1 to 3.5%, electricity 2.1 to 2.5% and gas 0.4 to 0.9%, all in the EB-100 ranges.
- Recalculated oil burned from dips and tickets: 48,475 gal, with 47,250 in January and 310 in February. The match to logged test fires is as stated.
- Compared the 2024 sheet with the issued file. Values, cells, areas and key figures are the same.
- Traced the cause workings for condensate, third press, hood, weather, TG-1 demand charge and \$30,000 a month. The arithmetic and inputs hold, and the method and its limits are stated in Notes.
- Checked the comparison notes against the log, degree days and data. Dates, percentages and per-ton rates agree.
- Checked the Sankey: one landscape page, numbers match the balance, nodes balance, sampled band heights are to scale, and labels are legible with no overlaps that hide text.
- Checked the message's figures and claims against the workbook. They agree.

Inspector 2:

- Rebuilt the full 2025 balance independently from the meter export, bills and tons. Every area, loss, unaccounted line and key figure matched (3,413,686 MMBtu, 10.557 MMBtu/ton, 81.5% boiler efficiency, 59.5% condensate return).
- Compared all 396 meter readings in the workbook with the export. All matched except the two BAD months, which are filled by formula.
- Recalculated the section 7 fills: FT-203 June 6,626.2 klb and EM-12 September 1,137,868 kWh. Both are right, commented and shaded orange.
- Checked unit and metering traps: MWh against kWh, EM-04 inside EM-03, EM-06 on its own feeder, deaerator steam not charged to areas, monthly gas heat content. All handled correctly.
- Recalculated oil burn from dips and tickets: 48,475 gal for the year, 47,250 in January and 310 in February. It matches, and the log has no February test fire, as stated.
- Recalculated the whole workbook in LibreOffice. No cell values changed and there were no errors. Monthly formulas are consistent across the columns.
- Checked unaccounted steam, electricity and gas for every month against the EB-100 ranges. All are in range.
- Compared the 2024 figures and notes with the issued file. They match, and the 2025 sheet uses the same cell layout.
- Reworked the cause estimates (condensate, third press, weather, hood repair, TG-1 demand charge of about \$139,500). The arithmetic holds and the per-ton bridge closes to 10.557.
- Checked log dates and events quoted in the notes and message against the operating log. They agree.
- Checked the Sankey: one landscape page, node flows balance, band heights are to scale, figures match the balance, and labels are legible with no overlaps.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Total energy in, 2025: about 3,413,690 MMBtu = gas 3,039,911 (sum of billed Dth, 89.1%) + No. 2 oil 6,714 (48,475 gal from opening dip 101,640 + deliveries 44,960 - closing dip 98,125, x 0.1385; 0.2%) + purchased electricity 367,061 (107,580 MWh on both accounts x 3.412; 10.8%). TG-1 generation (69,410 MWh, 236,827 MMBtu) is internal and not added.
   - The work **agrees**
2. Site intensity: 10.557 MMBtu per net ton on 323,368 net tons (BM1 219,123 + BM2 104,245), against 10.366 in 2024, up about 1.8%.
   - The work **agrees**
3. Area totals, MMBtu and MMBtu/basis ton: Stock prep 280,100 (0.866); BM1 1,362,865 (6.220); BM2 705,619 (6.769); Coating 112,508 (0.513); Finishing & carton 102,483 (2.431); Water & effluent 48,569 (0.150); Buildings 118,118 (0.365); Powerhouse auxiliaries 35,341 (0.109). Net steam = LP steam x 1.189 - condensate x 0.140 MMBtu/klb. EM-04 is a sub-meter of EM-03 and is not added again. EM-11 is split by the EB-100 percentages.
   - The work **agrees**
4. Balance closes with powerhouse losses 545,132 MMBtu (16.0% of energy in), unaccounted steam 67,529 (2.8% of header flow), unaccounted electricity 13,575 (2.2% of site electricity) and unaccounted gas 21,847 (0.7% of purchases). All three are within the EB-100 normal ranges.
   - The work **agrees**
5. Filled meter months per EB-100 section 7: FT-203 June 2025 about 6,626 klb (May and July per-ton average x 26,113 net tons); EM-12 September 2025 about 1,137,900 kWh (August and October per-ton average x 27,526 net tons).
   - The work **agrees**
6. Key figures 2025 against 2024: boiler efficiency 81.5% (81.5%); boiler steam 1,993,486 klb (1,962,504); condensate return 59.5% (66.2%); TG-1 share of site electricity 39.2% (39.1%); BM1 dryer steam 4.66 klb/ton (4.68); BM2 dryer steam 5.42 (5.26); MG hood gas 0.479 MMBtu/BM1 ton (0.513); site electricity 547 kWh/ton (547).
   - The work **agrees**
7. Main cause of change: BM2 is up 0.34 MMBtu/ton (5.3%). About half is condensate sent to sewer 11 Aug-19 Nov after P-417 failed (about 122,000 klb not returned, about 17,000 MMBtu). The other half is extra dryer steam from 8 Sep with the third press open (about 15,000 klb, about 18,000 MMBtu).
   - The work **agrees**
8. Other changes: buildings up about 14% and carton plant make-up air gas up about 20% with a colder year (5,245 against 4,381 degree days); hood gas per ton down about 10% from June after the May hood seal and burner work; April purchased power up and TG-1 output down during the 9-day turbine inspection; oil up because of the 20-22 January gas curtailment.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
