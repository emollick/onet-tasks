# Build a grocery store's energy management package

[All jobs](../../../README.md) › [Sales](../../README.md) › [Solar Sales Representatives and Assessors](../README.md) › everyday assignment for O\*NET task 17659

> **O\*NET task:** Create customized energy management packages to satisfy customer needs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build one tailored energy package for a Flint grocery store, combining solar, refrigeration controls and battery backup, with a costed workbook and a two-page customer sheet. |
|:---|:---|
| Employer (invented) | Kearsley Mechanical & Refrigeration, Flint, MI |
| To hand over | Excel package workbook and two-page Word package sheet |
| Time a person needs from scratch | **20 hours** (three estimates: 19, 20, 20) |
| Left for a person after the AI | **23 minutes**, so 98.1% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 22 minutes, 23 minutes, 23 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Energy Solutions chat, Kearsley Mechanical & Refrigeration, Flint**  
> Monday, August 17, 2026
>
> **Winona Walker, 8:52 AM**  
> Morning Wei! Hope the lake was good. Could you take Franklin Avenue Market? Martha Kowalski has been a refrigeration customer of ours forever, and she's ready to do something about her electric bill. She'd like one energy package built around her store: solar, controls, outage backup, whatever earns its place.
>
> **Winona Walker, 8:55 AM**  
> Aaron walked the store on the 6th. His visit notes and survey are in the folder, with Gabriel's billing history, meter data and solar layout, and the Q3 price book. Martha was very clear about what she wants and doesn't want, so please build to that.
>
> **Winona Walker, 8:58 AM**  
> Two things back, please:
>
> 1. The package workbook (.xlsx). Every item with quantity, price and rebate. Bill before and after by month, with savings by measure. The outage backup check. The settings our controls crew will program: defrost times, schedules, battery reserve and peak target. And the install phases with dates. Keep the formulas live where you can, because Charles prices the contract from it.
> 2. A package sheet for Martha (.docx, two pages). What she's getting, what it does for her bill, what happens when the power goes out, what it costs and when we'd be in the store. Plain words, she's a grocer. 😊
>
> **Winona Walker, 9:01 AM**  
> One recommended package, please, not three to choose from. If you left out something she might ask about, say why in a line.
>
> **Wei Espinoza, 9:04 AM**  
> Happy to! When do you need it?
>
> **Winona Walker, 9:05 AM**  
> Thursday end of day would be perfect. I'm having coffee with Martha and Jorge on Friday morning and will bring the sheet along. Charles writes the quote and contract after that, so no need for terms or signature lines. Thank you, I'm so glad you've got this one!

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Billing\_history\_and\_rate.pdf](inputs/Billing_history_and_rate.pdf) · PDF, 6 KB
- [Franklin\_Ave\_interval\_load\_and\_solar.csv](inputs/Franklin_Ave_interval_load_and_solar.csv) · CSV table, 1.0 MB
- [Franklin\_Ave\_site\_survey.xlsx](inputs/Franklin_Ave_site_survey.xlsx) · Excel workbook, 12 KB
- [Price\_book\_2026Q3.xlsx](inputs/Price_book_2026Q3.xlsx) · Excel workbook, 9 KB
- [Solar\_layout\_summary.pdf](inputs/Solar_layout_summary.pdf) · PDF, 4 KB
- [Visit\_notes\_2026-08-06.docx](inputs/Visit_notes_2026-08-06.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Franklin\_Ave\_Market\_package\_sheet.docx](output/Franklin_Ave_Market_package_sheet.docx) · Word document, 75 KB
- [Franklin\_Ave\_Market\_package\_workbook.xlsx](output/Franklin_Ave_Market_package_workbook.xlsx) · Excel workbook, 3.8 MB

Franklin\_Ave\_Market\_package\_sheet.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Franklin_Ave_Market_package_sheet.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Franklin_Ave_Market_package_sheet.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Winona, the package workbook and Martha's two-page sheet are ready. The package meets everything Martha asked for except one: I can't promise the panels will show from Franklin Ave.
>
> | Martha asked for | This package |
> |---|---|
> | Bill down at least a quarter | Down 28%, from \$94,197 to about \$67,400 a year |
> | Four hours for walk-ins and registers | About 4.2 hours in summer, with the walk-in doors shut |
> | No more than \$230,000 after rebates | \$221,840 |
> | Money back in under 8 years | 6.8 years, after the tax credit and our \$95 monthly monitoring |
>
> **What's in it:**
> - **Solar:** 39.6 kW on the east roof.
> - **Outage battery:** the 30 kW unit.
> - **Refrigeration and lighting:** case lights, fan motors, door heater controls, outdoor lights, and glass doors on the deli and juice cases.
> - **Controls:** the gateway, both compressor racks, all four rooftop units, and new defrost times outside peak hours.
>
> **Dates:** if she signs September 8, crews work October 6 to November 4. The battery goes in January 4 to 8, after her holiday break.
>
> **Before Friday's coffee:**
> - **Visibility:** the panels lie nearly flat, so they may be hard to see from the street. The sheet says so.
> - **Battery limits:** if the walk-in compressors ran nonstop, it would last closer to three hours. A nine-hour outage like May 2025 still needs the trailer. The battery is there for outages and won't pay for itself on savings.
> - **Tax credit:** it comes in two parts, about \$27,900 on her 2026 return for solar and \$20,500 on her 2027 return for the battery. Her accountant should confirm both.
> - **Loan interest:** the payback figure doesn't include it.
>
> **For Charles and the crew:**
> - **Compressor starts:** on battery, the three walk-in compressors must start one at a time. The price book doesn't say whether the battery's backup panel includes that control, so please confirm before the price is final. There is \$8,160 of room under her limit.
> - **Solar timing:** it depends on the engineer's roof letter and utility approval. If approval runs past November 13, the panels switch on in January.
> - **My assumptions:** the rooftop temperatures and compressor restart delays are my starting values. Jorge should confirm the temperatures.
> - **Peak targets:** quantities, prices and bills update on their own, but the monthly battery targets are typed in. Recheck them if the package changes.
>
> What I left out, such as the west roof, a bigger battery and an EV charger, is listed with reasons in both files.
>
> Files are in output/:
> - Franklin_Ave_Market_package_workbook.xlsx
> - Franklin_Ave_Market_package_sheet.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 23 minutes | 3 | 1 |
| Without it | 12 minutes | 2 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **11 minutes**. The package meets every limit Martha set, and the prices, savings and dates hold up. Two short notes need fixing first: one affects when she gets \$27,900, the other her four hours of backup in later years.
  - Tell Martha on her sheet that if solar switch-on slips to January, the \$27,900 tax credit moves to her 2027 return, about a year later. (5 minutes)
  - Correct the battery ageing note: the reserve setting must go up before capacity falls to about 94% of new, not 83%, or the four hours is lost. (6 minutes)
- **12 minutes** (counts). The package meets all of Martha's limits, and the prices, savings and dates hold together. Two short notes need fixing first: one could surprise her by \$27,900 at tax time, the other could quietly cost her the four-hour backup.
  - Tell Martha on her sheet that if utility approval slips and solar starts in January, its \$27,900 tax credit moves to her 2027 return, a year later. (6 minutes)
  - Correct the battery ageing note: at the current setting, four hours is lost once capacity falls to about 94% of new, not 83%, so the setting must be raised sooner. (6 minutes)
- **18 minutes**. The package meets every limit Martha set, and the prices, savings and dates hold up. Two short notes need correcting first, because one affects when she gets \$27,900 and the other her four-hour outage cover.
  - Tell Martha on her sheet, and in the workbook summary, that if solar is switched on in January, its \$27,900 tax credit moves to her 2027 return, a year later. (10 minutes)
  - Correct the battery ageing note: the reserve setting must be raised once capacity falls to about 94% of new, not 83%, or the four hours is lost. (8 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. Martha's sheet says about \$27,900 of solar tax credit goes on her 2026 return. It also says late utility approval would push switch-on to January, but never warns that this would move the credit to her 2027 return, a year later. *(missing)*
2. The battery ageing note says four hours holds until capacity falls to about 83% of new. Because only 88% is held in reserve, the guaranteed four hours is lost at about 94%, so the crew would raise the setting too late. *(reasoning or advice)*

Slips that would do no harm:

1. The workbook says changing any blue cell updates everything except the battery peak targets. Entering panels for the west roof changes nothing, and a new signing date does not move the typed install dates, though late lines do show CHECK. *(does not work)*
2. A note under the savings table says solar is counted first, then defrost, then battery. The table actually counts defrost first, then solar, then battery. The dollar figures are right. *(wording)*

The verdict: A sound package that meets Martha's bill, outage, price and payback limits, with savings that hold up against her meter data. Its main faults are not warning her that a late solar switch-on delays the tax credit a year, and a wrong battery-ageing trigger.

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
| What it does best | One package meets every limit Martha set, with savings worked out from her own meter readings and settings the crew can program. | It re-bills a full year of the store's own meter data step by step, and one package meets every limit Martha set. | It re-bills a full year of the store's own meter readings with the package in place, and every limit Martha set is met and shown. |
| What holds it back | Martha's sheet does not warn that a January solar switch-on would push about \$27,900 of tax credit back a year. | Martha's sheet does not warn that late utility approval would push the \$27,900 solar tax credit back a year. | Martha is not told that a late utility approval would push the \$27,900 solar tax credit back a full year. |
| Why this grade | Price, savings, backup and dates all hold up and respect what the owner wanted. The missed tax-timing warning and the late battery-ageing threshold are each a one-line fix; most professionals would deliver less rigorous work. | The package meets her savings, outage, budget, payback and holiday limits, backed by live calculations and settings the crew can program. The missed tax-timing warning and battery-ageing figure are each a one-line fix; most professionals would leave bigger gaps. | The package meets her budget, savings, outage, payback and holiday limits, backed by live calculations and a plain two-page sheet. The missed tax-timing warning and wrong battery-ageing figure are each a one-line fix. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Prices, savings, backup time and dates match the source files and meet the store owner's limits. The known faults are a missing what-if about tax timing and workbook quirks that don't affect this package.
- **Nothing** (the middle answer). Prices, savings, backup hours and dates hold up and meet Martha's limits. The faults are small: a tax-timing caveat she is already told to check with her accountant, and workbook quirks that don't affect this package.
- **Nothing**. The package meets Martha's limits, and its prices, savings and dates hold together. The faults are small: an unstated tax-year knock-on if solar runs late, and workbook quirks that only matter if the package is changed.

So the judges left nothing to do. But 3 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **22 minutes**
  - Add a sentence to Martha's sheet, the message and the workbook's notes: a January solar switch-on moves the \$27,900 credit to her 2027 return, about a year later. (10 minutes)
  - Change the two counting formulas, for compressor racks and rooftop units, to count only entries above zero, then test with a zero that price and rebate drop. (5 minutes)
  - Rewrite the workbook's note, and the matching line in the message, to say west-roof solar size changes nothing and install dates must be retyped if signing moves. (7 minutes)
- **23 minutes** (counts)
  - Add a sentence to Martha's sheet, the message and the workbook's credit notes: a January switch-on moves the \$27,900 solar credit to her 2027 return, about a year later. (10 minutes)
  - Change the two counting formulas on the Package sheet to count only racks and rooftop units above zero, then test by zeroing one of each and restoring it. (5 minutes)
  - Reword the Summary note, and the matching line in the message, to say the west-roof solar size and install dates also don't update, after checking for other exceptions. (8 minutes)
- **23 minutes**
  - Add a sentence to Martha's sheet, the message and the workbook's credit notes: a January solar switch-on moves the \$27,900 credit to her 2027 return, about a year later. (10 minutes)
  - Change the two count formulas on the Package sheet, for racks and rooftop units, to count only entries above zero, then test by zeroing one of each. (5 minutes)
  - Rewrite the Summary note to say the west-roof solar size feeds nothing and that start and finish dates must be retyped if signing moves, after checking the other blue cells. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Martha's sheet and the message say about \$27,900 of tax credit goes on her 2026 return. The sheet also allows a January switch-on if utility approval is late, but never warns that this would move the credit to her 2027 return, about a year later. *(missing)*
2. Entering 0 for a compressor rack or rooftop unit in the workbook removes its savings but keeps its full price and rebate. Dropping one rack this way overstates the contract price by \$8,300. The count should ignore zeros. *(does not work)*
3. The workbook says changing any blue cell updates everything except the battery targets. That is untrue: the west-roof solar size changes nothing, and a new signing date leaves every start and finish date as typed. The note should list these exceptions. *(does not work)*

Slips that would do no harm:

1. A note on the savings page says solar is counted first, then defrost, then battery. The calculation actually counts defrost first, then solar. The dollar figures are right; only the description is wrong. *(wording)*

The verdict: A sound package that meets Martha's savings, outage, budget and payback limits, with correct figures and a clear customer sheet. Its weak points are an unstated risk that the solar tax credit slips a year, and workbook inputs that don't update the price as claimed.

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
| What it does best | One package meets every limit Martha set, with bills recalculated from her own meter data and an honest check of how long the battery lasts. | It builds one package that meets the bill, outage, price and payback limits, proven on the store's own 15-minute meter data. | One package meets every limit Martha set, backed by her own 15-minute meter data re-billed month by month and a properly tested outage check. |
| What holds it back | Martha's sheet never warns that a January solar switch-on would push about \$27,900 of tax credit back a year. | Martha is not told that a late January solar switch-on would push about \$27,900 of tax credit back a year. | The workbook overstates how fully it updates: zeroing a rack keeps its price, and a late solar switch-on would delay the tax credit without warning. |
| Why this grade | Price, savings, outage hours and dates all hold up for the recommended package, and the sheet is plain enough for a grocer. The faults appear only if solar slips or someone edits certain workbook cells. | The package, prices, dates and controls settings are right and usable as delivered, and Martha's sheet is plain and honest. The faults appear only if solar approval runs late or someone changes the workbook. | The recommended package, price, savings, backup hours and dates are right and usable on Friday. Its faults appear only if the package or schedule changes. Most professionals would model the bill and battery less thoroughly. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 12 base bills from the 35,040-row meter file: \$94,196.93 against \$94,196.80 billed. Matches.
- Re-simulated store savings, defrost move, solar and battery independently: after-bill \$67,391.65, savings \$26,805, 28.5%. Every month's kW and bill matches the workbook.
- Savings by step: store measures \$15,919, defrost \$4,140, solar \$5,903, battery \$844. All match the workbook and the sheet, and the sheet's item lines add up.
- Every quantity, price, rebate and kWh line checked against the survey and Q3 price book: \$231,360 less \$9,520 is \$221,840. Correct.
- Tax credit \$48,339, net cost \$173,501, payback 6.76 years after monitoring. Correct.
- Outage check: 12.435 kW average gives 4.25 hours from the 52.8 kWh reserve, nonstop running gives 2.9 hours, worst single start is 56.3 kVA against 60. Correct.
- Defrost times: four a day, longest gap 11.5 hours, no overlaps, none in on-peak hours. Correct.
- Peak targets: each is 1 kW above the lowest whole-kW target that 7.2 kWh could hold. Confirmed for all 12 months.
- Install dates: lead times, shifts per crew, weekdays and the Nov 16 to Jan 3 blackout all hold, with no double booking.
- Changed blue cells and recalculated in LibreOffice: entering 26,400 W for Section B changed nothing, and a later signing date did not move the start dates.
- Viewed both pages of the customer sheet plus the Summary, Bill, Controls and Schedule pages: readable, and the bill chart matches the figures.

Inspector 2:

- Rebuilt all 12 bills from the 15-minute file in Python (today, store measures, defrost move, solar A, battery). Every step matched the workbook to the cent: \$94,196.93 before, \$67,391.65 after, 28.46% off
- Checked each price, rebate, kWh saving and lead time against the Q3 price book, and each quantity against the survey. All right: 40 LED doors, 20 + 19 heater doors, 36 + 9 motors, 24 ft of doors, 9 wall packs, 70 HP, 40 tons
- Totals \$231,360 less \$9,520 = \$221,840, credit \$48,339 and payback 6.76 years after monitoring are all correct
- Outage check: 12.435 kW average, 49.74 kWh needed against a 52.8 kWh reserve, 4.25 hours, and a worst single start of 56.3 kVA against 60. All correct
- Defrost times: no overlaps, none in weekday 11 am to 7 pm, longest gap 11.5 h against the 12 h limit
- Battery peak targets: found the lowest target that could be held each month. All 12 typed targets match the stated rule of 1 kW above the lowest whole kW
- Install dates: lead times, crew shifts, weekdays, the Nov 16 to Jan 3 blackout and crew clashes all pass
- Checked the customer sheet figures, message claims and left-out reasons against the workbook and inputs. They agree. The sheet is two clean pages and the chart is readable
- Recalculated the workbook in LibreOffice: base case unchanged with no errors. Then changed blue cells one at a time. Most flow through, but some on 'Where it goes' do not (reported)

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Baseline: \$94,196.80 for July 2025 to June 2026 on 657,184 kWh. The 15-minute file and the rate sheet reproduce every monthly bill. A 25% cut means at least \$23,549 a year.
   - The work **agrees**
2. Best-fit package: solar Section A only (39.6 kWdc), one ES-610 battery with outdoor pad, structural letter, EM-410 gateway with monitoring, 40 LED case doors, 39 door heater controls (20 low temp, 19 medium), 36 case and 9 walk-in EC motors, 24 ft of door kits (MT-6 and MT-7), 2 rack controllers, 4 RTU thermostats, 9 wall packs. Leaves out Section B (roof due 2028), manual night covers (closing crew), produce doors, generator, heat reclaim and EV charger. Dropping a small measure is acceptable if all needs are still met.
   - The work **agrees**
3. Price of the full package: \$231,360 installed, less \$9,520 utility rebates = \$221,840, under the \$230,000 cap. Solar is 39,600 W x \$2.30 = \$91,080. Adding Section B (+\$47,520) or moving up to the ES-620 battery (+\$44,000) breaks the cap. Monitoring is \$1,140 a year on top.
   - The work **agrees**
4. Non-solar measures save 127,490 kWh a year and Section A makes 44,574 kWh, all used in the store. Re-running the meter data through the rate gives about \$27,000 a year saved, or 29% (about \$26,000, 27.6%, with no battery peak shaving). Efficiency and controls alone, including the defrost move, give about 21%, so solar is needed to pass 25%.
   - The work **agrees**
5. Moving the three defrost circuits (17.4 kW together at 12 pm and 6 pm) out of 11 am to 7 pm weekdays and staggering them is worth about \$4,100 a year in demand charges. Each circuit still needs 4 starts a day with no gap over 12 hours, e.g. D1 2:00, 6:00, 10:00, 20:45; D2 1:00, 5:00, 9:00, 19:45; D3 0:00, 4:00, 8:00, 19:00.
   - The work **agrees**
6. Outage check: average load is about 13.1 kW, so 4 hours takes about 52 kWh with today's fan motors, or about 50 kWh with EC motors, against 60 kWh usable. Reserve is about 85 to 90%, leaving roughly 6 to 9 kWh for peak shaving, worth at most about \$1,300 a year. All loads running total 19.0 kW against 30 kW. Worst start is the 44 kVA freezer unit with the rest running, about 58 kVA against 60 kVA, so compressor starts should be staggered.
   - The work **agrees**
7. Federal credit: 30% of solar, structural letter, battery and pad (\$161,130) = \$48,339, shown separately from the price and subject to her accountant. Net \$173,501. Simple payback about 6.4 years before monitoring, or 6.6 to 7.0 after monitoring depending on battery shaving, under her 8-year limit. The solar credit falls in tax year 2026 if switched on in 2026, the battery credit in 2027.
   - The work **agrees**
8. Phases from a September 8 signing: gateway from October 6, then controls and case work at night, door kits from October 27, solar from October 20 (8 days) with utility approval about November 3, all done before November 16. The battery's 16-week lead time ends December 29, inside the blackout, so it goes in from January 4, 2027. Outage cover does not start until then.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
