# Build the ice arena's utility history workbook

[All jobs](../../../README.md) › [Construction](../../README.md) › [Energy Auditors](../README.md) › everyday assignment for O\*NET task 18075

> **O\*NET task:** Analyze energy bills, including utility rates or tariffs, to gather historical energy usage data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn two years of electric and gas bills for a Providence ice arena into a workbook of monthly usage, costs, repriced bills and current marginal rates. |
|:---|:---|
| Employer (invented) | Fox Point Mechanical & Controls, Providence, RI (mechanical contractor with an energy services group) |
| To hand over | Excel workbook with live formulas and two charts |
| Time a person needs from scratch | **15 hours** (three estimates: 14, 15, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Latoya Pena, Energy Services Manager <lpena@foxpointmechanical.com>  
> **To:** Zachary Stewart <zstewart@foxpointmechanical.com>  
> **Cc:** Hassan McCoy <hmccoy@foxpointmechanical.com>  
> **Date:** Monday, May 11, 2026, 8:47 AM  
> **Subject:** Mashapaug Ice Arena utility history
>
> Hi Zach,
>
> Happy Monday! Mashapaug signed, so we're officially doing the audit at the ice arena. Betty Stevens sent over two years of bills (her email is in the folder, read that first, she explains which account is which). I also pulled the current electric and gas tariff sheets for you.
>
> Can you put together the utility history workbook? One Excel file, with:
>
> - every bill logged by account: dates, usage, demand, and the cost split out between delivery and supply
> - usage and cost by calendar month, April 2024 through March 2026, prorated by days. Each account plus the whole site, with totals for each of the two years (April to March), including MMBtu and average cost per kWh and per therm. Leave peak kW in the month of the meter read.
> - the last 12 bills on each account repriced at the rates in effect now, next to what they actually paid. Use today's rates straight across, including today's supply prices, even for the winter months.
> - the rates Hassan should use for savings: what one more or one less kWh, kW and therm is worth on each account today, all in, with tax and supply. Not the averages! He also needs to know which months a kW saved wouldn't show up on the bill.
>
> Oh, and a chart of monthly kWh and one of monthly therms. Those go straight into the report.
>
> Please check your rate math against the April bills before you hand it over. Hassan starts his calcs Friday morning, so Thursday end of day works. Just the history and the rates for now. Weather and benchmarking come later and Diana has those.
>
> Live formulas please, so we can drop in new bills when they come. If you had to make a call on anything, put a line in a notes tab.
>
> Thanks! I owe you a coffee. Or a skate rental.
>
> Latoya

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-05-06\_BStevens\_utility\_bills.eml](inputs/2026-05-06_BStevens_utility_bills.eml) · email, 2 KB
- [Harborline\_invoice\_history\_HGM-3382.xlsx](inputs/Harborline_invoice_history_HGM-3382.xlsx) · Excel workbook, 7 KB
- [SRGE\_Electric\_41870-22031\_Main\_bills.pdf](inputs/SRGE_Electric_41870-22031_Main_bills.pdf) · PDF, 69 KB
- [SRGE\_Electric\_Tariff\_excerpt\_eff\_2026-04-01.pdf](inputs/SRGE_Electric_Tariff_excerpt_eff_2026-04-01.pdf) · PDF, 8 KB
- [SRGE\_Gas\_41870-60517\_bills.pdf](inputs/SRGE_Gas_41870-60517_bills.pdf) · PDF, 53 KB
- [SRGE\_Gas\_Tariff\_excerpt\_eff\_2026-04-01.pdf](inputs/SRGE_Gas_Tariff_excerpt_eff_2026-04-01.pdf) · PDF, 5 KB
- [SRGE\_portal\_export\_41870-22049\_annex.csv](inputs/SRGE_portal_export_41870-22049_annex.csv) · CSV table, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Mashapaug\_Utility\_History.xlsx](output/Mashapaug_Utility_History.xlsx) · Excel workbook, 105 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Hi Latoya,
>
> The Mashapaug utility history workbook is done. The rate math matches all four April bills (main, annex, gas delivery and Harborline) to the cent.
>
> **Savings rates for Hassan** (today, all in, with tax and supply)
>
> | Account | Worth of one unit |
> |---|---|
> | Main electric | \$0.1590 per kWh |
> | Main electric demand | \$15.21 per kW of billing demand, per month |
> | Annex electric | \$0.2324 per kWh, nothing per kW |
> | Gas | \$1.2541 per therm |
> | Gas, July and August bills | \$1.3554 per therm, because usage stays under 1,000 therms |
>
> **Months a kW saved won't show:** the June, July and August bills, which cover about May 22 to August 22. In those months SRG&E bills 75% of the highest demand in the prior 11 months, not the actual peak. This summer that floor is 338.6 kW, set by last September's bill.
>
> In the other nine months, 90% of kVA set the billing demand, not metered kW. Lighting-type measures are therefore worth closer to \$12.18 per metered kW. The Savings Rates tab covers both cases.
>
> **Whole site, April to March**
>
> | | 2024–25 | 2025–26 |
> |---|---|---|
> | kWh | 1,666,600 | 1,689,255 |
> | Therms | 41,755 | 43,200 |
> | MMBtu | 9,862 | 10,084 |
> | Total cost | \$353,844 | \$376,570 |
> | Average per kWh | \$0.1819 | \$0.1901 |
> | Average per therm | \$1.2153 | \$1.2828 |
>
> **Last 12 bills:** they paid \$377,667. At today's rates the same usage costs \$390,858, up 3.5%.
>
> **Calls I made** (the rest are in the Notes tab)
> - **December 2024 main bill:** I counted the corrected bill only. The cancelled estimate is logged but left out of the totals.
> - **January 2025 gas bill:** This one was estimated, and the next bill corrected it. I spread the two together by days, which changes December to February but not the year total. One cell switches it back to as billed, and the therms chart follows.
> - **Late fees:** \$234.04 is left out of costs.
> - **Annex demand:** Betty's download has no kW for the annex, so the site peak is the main meter only.
>
> **Annex winter savings will look low.** Today's annex supply price runs only through September 30. At last winter's price, an annex kWh would be worth about \$0.28.
>
> To add bills, type them in the first row under each log. Test bills for May 2026 carried through the monthly and repriced tabs correctly. I checked the file in LibreOffice, not Excel, so please look over the two charts in Excel before they go in the report.
>
> The file is `output/Mashapaug_Utility_History.xlsx`.
>
> Zach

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

- **Nothing**. Every bill matches the originals, the April bills rebuild to the cent, and the savings rates include tax and supply. Months when cutting peak demand saves nothing are marked, charts are ready, and judgment calls are explained.
- **Nothing** (counts). Everything requested is there. The bills I compared match the log, the April bills rebuild to the cent, the savings rates follow the tariffs, and the judgment calls are explained. Hassan can start from it.
- **Nothing**. Everything requested is there. Main-meter bills and monthly totals matched my own recalculation, April bills rebuild to the cent, the savings rates follow the tariff, and judgement calls are explained in the notes.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook does everything asked: its usage, costs and savings rates match the bills and tariffs, and the April bills rebuild to the cent. Judgement calls are explained, and new bills flow through correctly. No mistakes were found.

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
| What it does best | Gives correct all-in savings rates and shows month by month when a saved kW changes nothing, with April bills rebuilt to the cent. | The savings rates are correct to the tariff, with tax, gas loss and rate blocks built in, and a month-by-month table showing when kW savings count. | Gives correct all-in savings rates per account, shows which months a saved kW is worth nothing, and rebuilds the April bills to the cent. |
| What holds it back | The workbook is dense, with long proration formulas and some month names typed as text that will not update with new bills. | It is dense, with wide log and repricing tabs and many notes, and some month names in the text will not update with new bills. | It is dense: the kW guidance has many caveats, and some month names in the text will not update when new bills are added. |
| Why this grade | Everything requested is there, live and correct. It handles the cancelled bill, demand floor, gas price blocks, tax and pipeline loss properly, and explains its choices. Most professionals would miss some of these finer points. | Everything asked for is there and live. The April bills rebuild to the cent, the cancelled and estimated bills are handled sensibly, and the savings rates come with practical warnings most professionals would miss. | Everything requested is there, live and correct. It handles the duplicate bill, the estimated gas read, tax, pipeline loss and the summer demand floor, and adds practical warnings most professionals would miss. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rebuilt the yearly totals, the repriced bills and the savings rates from the original bills and tariffs, and they match. Everything requested is there, formulas are live, and judgement calls are clearly noted.
- **Nothing** (counts). I recalculated the yearly totals and the repriced bills from the original bills, and they match. The savings rates follow the official price sheets, the April bills check to the cent, and the judgement calls are explained.
- **Nothing**. Logged bills match the originals, the April bills rebuild to the cent, and the savings rates follow the tariffs. Everything requested is there, with judgment calls explained. Only a quick look at the charts in Excel is suggested.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook logs every bill correctly, matches the April bills to the cent, and gives sound monthly totals, repriced bills and savings rates. It clearly explains the estimated bills and the months when cutting peak demand saves nothing. No mistakes were found.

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
| What it does best | It gives correct all-in savings rates and shows month by month when a saved kW changes the bill, including the demand floor and kVA effects. | Gets the true value of each saved kWh, kW and therm right, including tax, pipeline loss, the summer demand floor and the kVA effect. | The savings rates are correct and month-specific, showing when a saved kW earns nothing and why kVA, not kW, sets the bill. |
| What holds it back | The proration formulas are long and hard to audit, and the charts were never checked in Excel itself. | The charts and formulas were checked only in LibreOffice, so someone must look them over in Excel before they go in the report. | Pooling the estimated January 2025 gas bill departs from plain proration by default, and the charts were never checked in Excel. |
| Why this grade | Everything requested is there, and the rates reproduce all four April bills to the cent. It handles the cancelled bill, estimated gas read and summer demand floor correctly, and explains each choice. Most professionals would miss some of this. | Everything requested is there. The rates match the April bills to the cent, the duplicate and estimated bills are handled sensibly, and it warns when demand savings won't pay. Most professionals would miss some of these points. | Everything requested is there, the rates rebuild all four April bills to the cent, and the billing traps were caught and explained. Most experienced auditors would miss at least one of these, such as the demand floor or kVA effect. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared all 26 main electric bills in the PDF with the log, 702 fields covering dates, reads, kWh, kW, kVA and every charge line: no differences
- Compared all 25 gas delivery bills, 25 Harborline invoices and 25 annex rows with the logs: no differences
- Checked the December 2024 cancelled estimate and the \$234.04 of late fees: both are logged and left out of the totals, as stated
- Prorated all three meters by day independently for 24 months: usage, delivery and supply match every month to rounding, with and without pooling the estimated gas read
- Recalculated yearly totals, MMBtu and average costs: they match the Summary and the message
- Repriced the last 12 bills from the tariff sheets independently: main \$320,210.26, annex \$13,766.41, gas \$56,881.36, all matching; the paid totals match too
- Derived the marginal rates from the tariffs, tax gross-up and 2% loss factor: \$0.1590/kWh, \$15.21/kW, \$0.2324/kWh, \$1.2541/therm and \$1.3554/therm are all right
- Checked the demand floor: June, July and August bills sit on the 75% floor in both years, and the 338.6 kW floor for this summer is right
- Checked the \$12.18 and \$15.38 per metered kW figures and the \$34.22 September knock-on: correct
- Checked the April 2026 rate check against the four printed bills: matches to the cent
- Added test May 2026 bills to all four logs, rolled the first month forward and recalculated in LibreOffice: monthly, repriced and savings tabs updated, checks stayed OK, no formula errors
- Switched Spread estimates to N: the as-billed therms match Notes item 2
- Looked at the rendered Summary, Notes, Savings Rates, Monthly, Charts, Repriced and Rate Check pages: both charts are readable and match their data tables

Inspector 2:

- Parsed all 26 main electric bills, 25 annex rows, 25 gas bills and 25 Harborline invoices and read them against the logs: dates, usage, demand, costs, late fees and read types agree.
- Rebuilt the calendar-month proration for all three meters independently: every month and both year totals match (1,666,600 and 1,689,255 kWh; 41,755 and 43,200 therms), as do the cost splits.
- Checked the pooling of the January 2025 estimated gas read, switched it off and recalculated: the as-billed figures in Note 2 (6,172 / 4,818 / 4,969 therms) and the unchanged year total are right.
- Repriced the last 12 bills from the tariff sheets in separate code: main \$320,210.26, annex \$13,766.41, gas \$56,881.36, all matching to the cent.
- Rebuilt the April 2026 bills: main \$31,502.30, annex \$1,044.89, gas delivery \$2,751.31, Harborline \$3,919.89, all matching.
- Worked out the marginal rates with tax, the 2% gas loss and supply: \$0.1590/kWh, \$15.21/kW, \$0.2324/kWh, \$1.2541 and \$1.3554/therm, all correct.
- Checked billing demand against the tariff: the 75% floor sets the June, July and August bills in both years, the coming floor is 338.6 kW, and the kVA and power-factor figures are right.
- Compared every tariff rate, contract price and contract end date on the Tariff Rates tab with the source sheets: all agree.
- Recalculated the whole workbook in LibreOffice: no differences from the stored values and no errors.
- Added made-up May 2026 bills to all four logs and rolled the first month forward: the monthly, repriced, savings and chart tabs all updated correctly and the checks stayed OK.
- Looked at the rendered pages for the summary, first notes page, savings, site monthly, gas rate check and chart tabs: readable, and both charts match their data.
- Checked the figures and claims in the message against the workbook and the inputs: all hold.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Bill log: 25 valid billing periods per account. Main electric has 26 PDF pages; the Dec 2024 estimated bill (181,440 kWh, \$31,420.95) is dropped for the corrected one (167,760 kWh, \$29,160.66). Gas cost each month is the SRG&E delivery bill plus the Harborline invoice. The June 2025 late fees are not energy cost.
   - The work **agrees**
2. Calendarized usage, Apr 2024-Mar 2025 / Apr 2025-Mar 2026 (day-prorated; about 0.1% swing for read-day convention): main 1,609,400 / 1,630,800 kWh; annex 57,200 / 58,430 kWh; gas 41,755 / 43,200 therms; site about 9,862 / 10,084 MMBtu at 3,412 Btu/kWh.
   - The work **agrees**
3. Calendarized cost, same years: main about \$288,950 / \$306,180; annex \$14,150 / \$14,975; gas delivery plus supply \$50,740 / \$55,420; site about \$353,840 / \$376,570. Average electric about \$0.182 / \$0.190 per kWh; average gas about \$1.215 / \$1.283 per therm.
   - The work **agrees**
4. Gas read of Jan 8, 2025 is estimated (6,430 therms) and trued up by the Feb 10 actual read (4,453). Pooling both bills over 63 days gives about 5,258 (Dec), 5,355 (Jan) and 5,347 (Feb) therms, against 6,172 / 4,818 / 4,969 if prorated as billed. Either way the year total is unchanged; a note is expected.
   - The work **agrees**
5. Last 12 bills at current rates versus paid: main \$320,210 vs \$307,213.33; annex \$13,766 vs \$15,000.35 (falls because the April-September Last Resort price of \$0.09871 replaces the winter \$0.14388); gas \$56,881 vs \$55,452.92 (delivery \$23,800, supply \$33,082). Total about \$390,858 vs \$377,666.60.
   - The work **agrees**
6. The rate model reproduces the April 2026 bills to the cent: main \$31,502.30, annex \$1,044.89, gas delivery \$2,751.31 and Harborline \$3,919.89.
   - The work **agrees**
7. Marginal rates with tax and supply: main \$0.1590/kWh (0.03994/0.96 + 0.1174) and \$15.21/kW-month ((8.77 + 5.83)/0.96); annex \$0.2324/kWh and no demand charge; gas \$1.254/therm in bills over 1,000 therms and \$1.355/therm in the July and August bills, under 1,000 therms (delivery/0.97 + 7.42/10/0.98).
   - The work **agrees**
8. Months when a saved kW does not reduce the main bill: the June, July and August reads, where billing demand is the 75% ratchet (331.2 kW in 2025) set by the prior September peak (441.6 kW), well above metered demand. In most other months 90% of kVA sets billing demand, so kW savings count through kVA.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
