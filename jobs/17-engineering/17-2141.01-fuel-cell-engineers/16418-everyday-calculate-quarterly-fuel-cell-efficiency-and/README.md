# Calculate quarterly fuel cell efficiency and output

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Fuel Cell Engineers](../README.md) › everyday assignment for O\*NET task 16418

> **O\*NET task:** Calculate the efficiency or power output of a fuel cell system or process.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Calculate third-quarter efficiency, output, availability and service credits for two fuel cell units at a food plant, and fill in the quarterly performance statement. |
|:---|:---|
| Employer (invented) | Marlow-Teague Foods Company, Spokane, WA |
| To hand over | Excel calculation workbook and completed performance statement (Word form) |
| Time a person needs from scratch | **15 hours** (three estimates: 14, 15, 15) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | GPT-6.1 Terra: nothing; DeepSeek V4.1 Flash: 8 minutes; GPT-6.2 Sol: 9 minutes |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMORANDUM**
>
> **To:** Ruben Mason, Fuel Cell Engineer  
> **From:** Marilyn Gutierrez, Director, Energy & Utilities, Marlow-Teague Foods Company  
> **Date:** October 8, 2026  
> **Re:** West Plains fuel cells, Q3 performance calculation
>
> Ruben,
>
> I need the Q3 2026 (July to September) efficiency and output calculation for FC-1 and FC-2 at West Plains. Two items, by end of day Wednesday, October 14:
>
> 1. **Calculation workbook (.xlsx).** Follow Exhibit D of the Halden service agreement. For each unit, by month and for the quarter: net output, fuel energy, net electrical efficiency and overall efficiency with heat. Then availability and any credits for the quarter. Keep the formulas live. Halden will check it line by line.
>
> 2. **Form D-2 (.docx), filled in for both units.** Statement no. is 2026-Q3. Leave the approval line blank for me. Judy Castillo in Contracts sends it to Aisha Roberts at Halden with your workbook behind it.
>
> Two more things in the workbook, on their own tabs:
>
> - **Where the efficiency goes.** For each unit over the quarter's Qualifying Hours, break net efficiency into cell voltage, overall fuel utilization, inverter and auxiliaries, and set each beside the data sheet design value. FC-1 has been slipping and I want to see which piece is costing us the most. Put a couple of sentences under the table saying so.
> - **Whole-plant figure for the corporate energy report.** Both units together, all hours in the quarter, net of the gas conditioning skid. Give electrical efficiency and overall efficiency with heat, each on LHV and HHV.
>
> Attached:
>
> - Exhibit D and blank Form D-2
> - Hourly historian exports, FC-1 and FC-2
> - Richard Garcia's event log and meter reads
> - Digester gas lab reports and Inland Palouse's natural gas quality sheet
> - Halden HP-440 data sheet
>
> Marilyn  
> mgutierrez@marlowteaguefoods.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Digester\_Gas\_Lab\_Reports\_2026Q3.pdf](inputs/Digester_Gas_Lab_Reports_2026Q3.pdf) · PDF, 8 KB
- [FC-1\_hourly\_2026Q3.csv](inputs/FC-1_hourly_2026Q3.csv) · CSV table, 178 KB
- [FC-2\_hourly\_2026Q3.csv](inputs/FC-2_hourly_2026Q3.csv) · CSV table, 176 KB
- [Form\_D-2\_Performance\_Statement\_blank.docx](inputs/Form_D-2_Performance_Statement_blank.docx) · Word document, 37 KB
- [Fuel\_Cell\_Log\_and\_Meter\_Reads\_2026Q3.xlsx](inputs/Fuel_Cell_Log_and_Meter_Reads_2026Q3.xlsx) · Excel workbook, 8 KB
- [HP-440\_Data\_Sheet\_DS-HP440-07C.pdf](inputs/HP-440_Data_Sheet_DS-HP440-07C.pdf) · PDF, 3 KB
- [LTSA-2022-0417\_Exhibit\_D.pdf](inputs/LTSA-2022-0417_Exhibit_D.pdf) · PDF, 9 KB
- [Natural\_Gas\_Quality\_2026Q3.xlsx](inputs/Natural_Gas_Quality_2026Q3.xlsx) · Excel workbook, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Form\_D-2\_Performance\_Statement\_2026-Q3.docx](output/Form_D-2_Performance_Statement_2026-Q3.docx) · Word document, 38 KB
- [West\_Plains\_Fuel\_Cell\_Calculation\_2026-Q3.xlsx](output/West_Plains_Fuel_Cell_Calculation_2026-Q3.xlsx) · Excel workbook, 1.8 MB

Form\_D-2\_Performance\_Statement\_2026-Q3.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Form_D-2_Performance_Statement_2026-Q3.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Form_D-2_Performance_Statement_2026-Q3.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Marilyn,
>
> The calculation workbook and the completed Form D-2 for 2026-Q3 are ready. **Halden owes us \$3,936.79**: \$1,456.79 for FC-1 efficiency and \$2,480.00 for FC-2 availability.
>
> | Quarter | FC-1 | FC-2 |
> |---|---|---|
> | Net output, from meters | 920.3 MWh | 878.2 MWh |
> | Net electrical efficiency, LHV | 40.01% (guarantee 41.00%) | 42.55% (guarantee 41.50%) |
> | Overall efficiency with heat, LHV | 71.62% | 78.57% |
> | Availability (guarantee 95.00%) | 99.09% | 94.19% |
> | Credit | \$1,456.79 | \$2,480.00 |
>
> **Where FC-1's efficiency goes**
> - **Against design:** Cell voltage costs the most, at 1.56 of the 3.25 points FC-1 is below design. Fuel utilization is next at 1.17 points. Auxiliaries and the inverter cost about 0.25 each.
> - **Since July:** FC-1 slipped another 0.23 points, split about evenly between voltage and utilization.
> - **What to look at first:** I would start with utilization. FC-2 is at its design value on the same gas, so FC-1's loss may be recoverable, while voltage loss is normally stack aging. FC-1 ran at about the same efficiency in the 54 hours on natural gas alone, so digester gas metering doesn't explain the gap.
>
> **Whole plant, all hours, net of the gas skid**
>
> | | LHV | HHV |
> |---|---|---|
> | Electrical efficiency | 39.91% | 35.97% |
> | Overall efficiency with heat | 73.37% | 66.13% |
>
> **Points Halden may question**
> - **FC-1 guarantee year:** Exhibit D uses the Contract Year in effect on July 1, which is Year 4 (41.0%). FC-1 passed into Year 5 on August 14. At the Year 5 figure of 40.5%, the shortfall would be inside the 0.50-point tolerance and there would be no credit.
> - **FC-2 restart on July 9:** It ran 25 minutes past the 4-hour restart allowance, so I counted those minutes as unexcused. If Halden got them excused, the credit would drop by \$310.
> - **Maintenance notices:** The excused hours rely on Aisha Roberts' emails of July 8 and August 31. I only have Richard's log entries for these, so please have the emails on file.
> - **H2S on September 3:** The log shows 14 ppmv at the skid outlet, and the data sheet limit at the unit is 6. I saw no step change in FC-1's efficiency afterward, but Halden may raise it.
>
> **Before it goes out**
> - **Tabs Halden will see:** The "Where Efficiency Goes" and "Whole Plant" tabs go with the workbook. If you want them kept internal, delete both; no other calculation uses them.
> - **Dates:** I dated the form October 14, so change that if it goes out later. The deadline to issue is October 30. Your approval line is blank.
>
> **Next quarter:** FC-1's guarantee drops to 40.5%. September ran at 39.91%, so another credit is likely if it doesn't recover.
>
> Files are in output/:
> - West_Plains_Fuel_Cell_Calculation_2026-Q3.xlsx
> - Form_D-2_Performance_Statement_2026-Q3.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Recalculating from the raw hourly data gave the same efficiencies, and the credits follow the contract. The form matches the workbook. One loosely worded note and one weak self-check change no figure or decision.
- **Nothing** (counts). I recalculated efficiencies, hours and whole-plant figures from the raw data and they match; credits follow the contract and the form agrees. One loosely worded note and one weak self-check change no figure or decision.
- **Nothing**. Recalculating from the raw hourly data gave the same efficiencies, hours and plant figures, and the credits follow the contract. The form matches the workbook. One loosely worded note and one weak check change no result.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The Whole Plant note says the plant result is lower than the contract efficiencies. That is true for electricity alone, but with heat included the plant's 73.37% is higher than FC-1's 71.62%. The note should be limited to electrical efficiency. *(wording)*
2. The Summary check that each gas analysis adds up to 100% only catches totals above 100%. One that falls short still shows OK. It should test differences both ways. All analyses total 100% this quarter, so no result changes. *(does not work)*

The verdict: The efficiency, availability, credit and whole-plant figures all hold up when recalculated from the source data, and the form matches the workbook. The only faults are one loosely worded note and one self-check that misses short gas totals; neither changes a result.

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
| What it does best | Every contract figure and credit follows Exhibit D correctly, with live formulas, clause references and cross-checks that Halden can trace line by line. | Every contract rule is applied correctly with live, clause-referenced formulas, so the \$3,936.79 in credits can be checked line by line. | Every contract rule is applied correctly with live, traceable formulas, so the efficiencies, hours and \$3,936.79 credit stand up to line-by-line checking. |
| What holds it back | A note on the whole-plant tab wrongly implies that plant overall efficiency with heat is below both units' contract figures. | The Whole Plant note says the plant figure is below the contract efficiencies, which is untrue once heat is included for FC-1. | A note on the whole-plant tab wrongly implies the with-heat figure is also below both contract efficiencies, and one gas-total check only works one way. |
| Why this grade | I recalculated the main results from the raw hourly data and they matched. The tricky contract rules are applied correctly, the form is ready to sign, and the FC-1 loss explanation is clear. The two slips change no result. | The efficiencies, availability and credits follow the contract, including its easily missed rules, and the form matches the workbook. It also shows clearly what is costing FC-1 efficiency. The two slips change no result. | My own recalculation from the raw hourly data matched its efficiencies and fuel totals. It avoids the contract's traps, explains FC-1's losses clearly, and can be sent as is. Its two slips change no result. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the efficiencies, hours and whole-plant figures from the raw data and they match. The credits follow the contract, and the form agrees with the workbook. The two loosely worded notes change no figure or decision.
- **Nothing** (counts). I recalculated efficiencies, availability, both credits and the whole-plant figures from the raw data, and they all match. The form is complete, with the approval line blank. The two loosely worded notes change no number or decision.
- **Nothing**. I recalculated the efficiencies, plant figures and efficiency credit from the raw data and they match; hours and availability credit follow the contract. The form agrees with the workbook. Two loosely worded notes change no number or decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The note under the whole-plant table says the plant figure is lower than the contract efficiencies. That is true for electricity only. With heat counted, the plant's 73.37% is higher than FC-1's 71.62%. *(wording)*
2. The note at the top of the Events tab says columns A to I come from the site event log. Column I, days of notice, is calculated in the workbook and is not in the log. The values, 13 and 9 days, are right. *(wording)*

The verdict: The efficiency, availability and \$3,936.79 credit figures are correct, follow the contract, and match between workbook, form and message. The only faults are two loosely worded notes in the workbook, and neither changes a number.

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
| What it does best | Every contract trap is handled correctly, in live, clause-referenced formulas that Halden can trace from hourly data to the credit. | It applies every Exhibit D rule correctly in live, clause-referenced formulas, with built-in checks, reaching a defensible \$3,936.79 credit. | Every contract rule is applied correctly with live formulas, so both credits hold up when recalculated from the raw hourly data. |
| What holds it back | A couple of explanatory notes in the workbook are loosely worded, such as calling the whole-plant figure lower when that holds only for electricity. | Two explanatory notes in the workbook are loosely worded, including one wrongly implying the plant's heat-inclusive efficiency is below both units' contract figures. | A couple of explanatory notes are loosely worded, such as calling the plant figure lower than contract efficiencies when that holds only for electricity. |
| Why this grade | My own recalculation from the raw data matched both units' efficiencies. The form is complete, the credits follow the contract, and the message warns the director where Halden may push back. Only two harmless wording slips were found. | The credits, form and both extra tabs are right and traceable line by line. It also warns the director what the contractor may dispute. Most experienced engineers would miss a contract detail or explain less. | Efficiencies and qualifying hours match my recalculation from the raw data, and the contract's traps are handled correctly. The form is complete, the loss breakdown adds up, and the message warns where Halden may push back. Only harmless wording slips remain. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed everything independently in Python from the CSVs, gas reports and Exhibit D: FC-1 40.01% net and 71.62% overall, FC-2 42.55% net and 78.57% overall. Monthly and quarter figures all match.
- Hour classes (FC-1 64/7/60/2,077; FC-2 166/5/60/1,977) and Operating Hours (2,147.08 / 2,043.88) match.
- Excused Hours rebuilt from the event log, including the 24 h maintenance cap, the 4 h restart limit and the 7-day notice rule: 41.13 / 38.13 h. Matches.
- Contract Years (4 and 3), guarantees, the \$7.85 fuel price, the \$1,456.79 efficiency credit and the \$2,480 availability credit (8 full steps) are all correct.
- Meter register differences and capacity factors (920,289 / 878,221 kWh; 94.73% / 90.40%) are correct.
- Natural gas and digester gas LHV/HHV from Table D-1, and the 14.73 to 14.696 psia restatement, are correct and agree with the reported heating values.
- Efficiency breakdown (cell voltage, utilization by Faraday's law, inverter, auxiliaries) was recomputed. The factors multiply back to net efficiency and the point split adds up.
- Whole-plant figures with D.6.3 gap filling were recomputed: 39.91 / 35.97% electrical and 73.37 / 66.13% overall. Match.
- All 2,208 rows of historian data on each hourly tab match the CSVs, and the formulas are consistent down every column.
- Full recalculation in LibreOffice gave no changed values and no errors.
- Form D-2 was compared line by line with the workbook and the blank form: all fields are filled, the approval line is blank, and the event hours are correct.
- Message claims were tested and hold: 54 h on natural gas alone at 39.88%, the \$310 sensitivity, the Year 5 no-credit point, and the October 30 deadline.
- Viewed both Form D-2 pages and the main workbook tabs as page images: no cut-off or overlapping text.

Inspector 2:

- Recomputed heating values (LHV, HHV, H2 equivalent) for all six gas analyses from Table D-1: match the Gas tab, and agree with the utility and lab reported HHVs.
- Compared all 2,208 hourly rows per unit in the workbook with the input CSVs: no differences; calculation formulas are consistent down every column.
- Independently classified the clock hours: FC-1 64 RUN / 7 DATA / 60 LOAD / 2,077 qualifying; FC-2 166 / 5 / 60 / 1,977. All match.
- Independently recomputed monthly and quarterly output, fuel, heat and efficiencies (FC-1 40.01% and 71.62%, FC-2 42.55% and 78.57%): match.
- Checked excused hours, notice periods, the 24 h cap, the 4 h restart limit and availability against the event log (99.09% and 94.19%): match, and reconcile with controller run minutes.
- Recalculated credits: 185.58 MMBtu x \$7.85 = \$1,456.79, and 8 full tenths x \$310 = \$2,480. Total \$3,936.79 is right, with the correct Contract Years and 2026 price.
- Recomputed the efficiency breakdown with Faraday's law: cell voltage 0.631 V, utilization 74.4%, inverter 95.0%, auxiliaries 6.6% for FC-1. FC-2 also matches, and the points add to the gap.
- Recomputed the whole-plant figures with D.6.3 gap filling and the skid meter: 39.91% / 35.97% electrical and 73.37% / 66.13% overall. All match.
- Tested the message's side claims (Year 5 case inside tolerance, \$310 sensitivity, natural-gas-only efficiency, no step after the H2S event, October 30 deadline, the two extra tabs can be deleted): all hold.
- Recalculated the workbook in LibreOffice: no errors and no values different from those saved.
- Checked Form D-2 line by line against the blank form and the workbook, and viewed the form and key workbook pages: complete, readable, approval line blank.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

One of them had the list of confirmed mistakes from the first grading and did not see the covering note:

- **GPT-6.2 Sol (OpenAI): 9 minutes**. The Whole Plant note could mislead corporate readers about efficiency with heat, and the live gas check can miss a shortfall. Neither fix changes the Q3 figures, credits, or Form D-2.
  - Revise Whole Plant cell A18 so the comparison with the two units’ qualifying-hour results refers only to net electrical efficiency on an LHV basis. (4 minutes)
  - Correct the gas check in Summary cell I30 to flag totals outside tolerance on either side of 100%, and test it in both directions. (5 minutes)

With the list of confirmed mistakes above, and with the covering note:

- **GPT-6.1 Terra (OpenAI): nothing**. The requested figures, credits and efficiency breakdown are supported. The two wording errors do not change the results or their use.
- **DeepSeek V4.1 Flash (DeepSeek): 8 minutes**. Every contract number, credit and form entry ties to the historians and meters. Only two explanatory notes are wrong, and the whole-plant tab goes to the corporate report, so its false heat comparison needs correcting before issue.
  - In the Whole Plant tab, rewrite the note under the table: electrical efficiency is below the Qualifying-Hours contract figures, but overall efficiency with heat (73.37%) is above FC-1's 71.62%. (6 minutes)
  - In the Events tab, correct the header note: columns A to H come from Richard's event log; column I (days of notice) and columns J to N are calculated. (2 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. FC-1 net electrical efficiency, Q3: 40.01% LHV (Jul 40.14, Aug 39.99, Sep 39.91). 905,256 kWh x 3412.14 / 7,719.4 MMBtu over 2,077 Qualifying Hours (64 hours not full RUN, 7 bad data, 60 low load excluded). Natural gas restated from 14.73 to 14.696 psia; digester gas corrected from acf using 13.48 psia atmospheric plus gauge and temperature. Overall efficiency with heat about 71.6% LHV.
   - The work **agrees**
2. FC-2 net electrical efficiency, Q3: 42.55% LHV (Jul 42.57, Aug 42.53, Sep 42.55). 866,251 kWh / 6,946.4 MMBtu over 1,977 Qualifying Hours (166 not full RUN, 5 bad data, 60 low load excluded). Overall efficiency with heat about 78.6% LHV.
   - The work **agrees**
3. Guarantees: FC-1 is in Contract Year 4 on July 1 (41.0%), so it is 0.99 point short, beyond the 0.50 tolerance. Excess fuel 185.6 MMBtu x \$7.85 = Efficiency Credit about \$1,457. FC-2 is in Contract Year 3 (41.5%) and passes by 1.05 points, no efficiency credit.
   - The work **agrees**
4. Availability: FC-1 99.09% (2,147.08 operating h / (2,208 - 41.13 excused)); passes. FC-2 94.19% (2,043.88 / (2,208 - 38.13)); 0.81 point short = 8 full tenths x \$310 = \$2,480. FC-1 maintenance is excused only to 24.0 h of 34.33 h; FC-2 grid restart only to 4.0 h of 4.42 h. Total credits both units about \$3,937.
   - The work **agrees**
5. Net output from registers: FC-1 920,289 kWh (capacity factor 94.73%), FC-2 878,221 kWh (90.40%).
   - The work **agrees**
6. Loss breakdown in Qualifying Hours (design in brackets): average cell voltage FC-1 0.631 V, FC-2 0.646 V [0.655]; overall fuel utilization 74.4%, 76.6% [76.5%]; inverter 94.97%, 95.34% [95.5%]; auxiliaries 6.55%, 6.12% of gross [6.0%]. H2 consumed = I x 512 / 2F; H2 equivalent fed = 4 per CH4, 7 per C2H6, 10 per C3H8 and so on. Factors with V/1.253 and fuel-to-hydrogen LHV ratio of about 1.204 multiply back to net efficiency.
   - The work **agrees**
7. FC-1 is about 3.25 points below the 43.3% design efficiency: cell voltage costs most, about 1.6 points (roughly half), fuel utilization about 1.2, inverter and auxiliaries about 0.2 to 0.3 each.
   - The work **agrees**
8. Whole plant, all hours: net 1,747,813 kWh after 50,697 kWh for the gas skid; fuel 14,942 MMBtu LHV / 16,581 MMBtu HHV; useful heat about 5,000 MMBtu. Electrical 39.91% LHV, 35.97% HHV; overall 73.4% LHV, 66.1% HHV, with bad-data hours filled by the nearest-good-hour average in D.6.3.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
