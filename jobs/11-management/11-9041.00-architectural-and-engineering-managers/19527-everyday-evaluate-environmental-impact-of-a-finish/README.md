# Evaluate environmental impact of a finish change

[All jobs](../../../README.md) › [Management](../../README.md) › [Architectural and Engineering Managers](../README.md) › everyday assignment for O\*NET task 19527

> **O\*NET task:** Evaluate the environmental impacts of engineering, architecture, or research and development activities.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Compare a factory's current solvent paint process with waterborne and powder options on eight environmental measures, and recommend one to the customer's change board. |
|:---|:---|
| Employer (invented) | Paw Creek Enclosure Company, Charlotte, NC |
| To hand over | Evaluation report (Word or PDF, 3 to 6 pages) and Excel calculation workbook |
| Time a person needs from scratch | **18 hours** (three estimates: 16, 18, 18) |
| Left for a person after the AI | **35 minutes**, so 96.8% of a person's time is saved (three judges: 25 minutes, 35 minutes, 40 minutes) |
| Judges from other companies say | DeepSeek V4.1 Flash: 30 minutes; Muse Ember: 55 minutes |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Delia Ross, Supplier Engineering, Tarrant & Boyce Switchgear  
> **To:** Samuel Papadakis, Engineering Manager, Paw Creek Enclosure Company (s.papadakis@pawcreekenclosure.com)  
> **Date:** Tuesday, January 13, 2026  
> **Subject:** PCN-25-118: environmental evaluation needed by January 23
>
> Samuel,
>
> PCN-25-118, the Line 2 finish change, is on our Change Board agenda for January 29. Your plant's package has the data in it but no environmental evaluation, and I can't put it forward without one.
>
> Please send me, by Friday, January 23:
>
> 1. The evaluation report, Word or PDF, three to six pages. It should compare your current solvent finish with Option A (waterborne) and Option B (powder), and say which one Paw Creek recommends on environmental grounds. If your recommendation depends on anything extra being bought or done, say so plainly.
> 2. The calculation workbook behind it, in Excel with live formulas. Our people will trace the numbers.
>
> Follow SQR-14 Rev C. It sets the basis, the eight measures, the factors and the report contents. Annual figures should be for our parts only, on the 2026 forecast.
>
> The Board will read the first page and the results table, and probably not much else. Put the answer up front. If something gets worse under the option you pick, I want to see it there, not in the back.
>
> Cost, lead time and coating performance are being reviewed separately, so leave them out. Leave the signature line blank and sign it once you're happy with it.
>
> Attached:
>
> - TB_SQR-14_Rev_C.pdf
> - TB_2026_forecast.xlsx
> - PCN-25-118_Rev_A.docx
> - PCN-25-118_trial_results.xlsx
> - Line2_2025_record.xlsx
> - Plant1_waste_log_2025.csv
> - Ardmoor_coating_data_sheets.pdf
>
> The last five are what your plant sent us.
>
> Delia Ross  
> Supplier Engineering  
> Tarrant & Boyce Switchgear, Greenville, SC

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Ardmoor\_coating\_data\_sheets.pdf](inputs/Ardmoor_coating_data_sheets.pdf) · PDF, 14 KB
- [Line2\_2025\_record.xlsx](inputs/Line2_2025_record.xlsx) · Excel workbook, 10 KB
- [PCN-25-118\_Rev\_A.docx](inputs/PCN-25-118_Rev_A.docx) · Word document, 39 KB
- [PCN-25-118\_trial\_results.xlsx](inputs/PCN-25-118_trial_results.xlsx) · Excel workbook, 11 KB
- [Plant1\_waste\_log\_2025.csv](inputs/Plant1_waste_log_2025.csv) · CSV table, 12 KB
- [TB\_2026\_forecast.xlsx](inputs/TB_2026_forecast.xlsx) · Excel workbook, 8 KB
- [TB\_SQR-14\_Rev\_C.pdf](inputs/TB_SQR-14_Rev_C.pdf) · PDF, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PCN-25-118\_Environmental\_Evaluation.docx](output/PCN-25-118_Environmental_Evaluation.docx) · Word document, 43 KB
- [PCN-25-118\_Environmental\_Evaluation\_Workbook.xlsx](output/PCN-25-118_Environmental_Evaluation_Workbook.xlsx) · Excel workbook, 47 KB

PCN-25-118\_Environmental\_Evaluation.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="PCN-25-118_Environmental_Evaluation.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="PCN-25-118_Environmental_Evaluation.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Delia,
>
> The evaluation report (Word, four pages) and the calculation workbook (Excel, live formulas) for PCN-25-118 are ready. The report's signature line is blank. Under SQR-14 the evaluation is not approved until Samuel Papadakis signs it, and that has to happen before the January 29 Board.
>
> **Recommendation:** Option B, powder, with heat recovery added to the cure oven.
>
> **What it depends on:** the heat recovery unit is not in the PCN base scope. Without it, Option B raises greenhouse gas by 14.6 % per 1,000 sq ft, over your 10 % limit. The order must be released by February 27 to make the summer shutdown.
>
> | Per 1,000 sq ft, change vs current | Option A | Option B, no heat recovery | Option B with heat recovery |
> |---|---|---|---|
> | VOC | −74.3 % | −99.1 % | −99.1 % |
> | Hazardous waste | −87.9 % | −100 % | −100 % |
> | Non-hazardous waste | **+28.5 %, over** | −87.2 % | −87.2 % |
> | Greenhouse gas | +7.2 % | **+14.6 %, over** | +6.5 % |
>
> **What still gets worse under our pick:**
> - Greenhouse gas rises 6.5 %, about 23,600 kg CO2e a year on your parts.
> - Electricity use rises 28 %.
> - Combustible powder dust and fluoride in the washer discharge are new.
>
> **Points to know when you read it:**
> - **Annual figures:** they cover a full year at your 2026 forecast, 1.11 million sq ft. The new finish starts July 20, so calendar 2026 would see under half of that effect.
> - **Energy for both options:** these are design loads, not measurements. The heat recovery saving is a quoted figure, and the unit must deliver about 59 % of it to stay within the limit.
> - **Commitments:** Table 5 marks some actions, owners and dates as "Proposed" because they are not in PCN Rev A. Samuel needs to confirm them with Vincent Jackson and Nadia Scott before he signs.
> - **Air permit:** the PCN gives a filing date (March 13) but no approval date. We propose confirming with the County, before equipment is ordered, whether the permit must be issued before installation starts June 29.
>
> Files are in output/:
> - PCN-25-118_Environmental_Evaluation.docx
> - PCN-25-118_Environmental_Evaluation_Workbook.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 35 minutes | 2 | 1 |
| Without it | 27 minutes | 2 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The recommendation, figures and limit check are sound and up front. The new sludge is missing from one list but counted and discussed elsewhere. The flawed autumn follow-up is a voluntary extra that doesn't affect the Board's decision.
- **Nothing** (the middle answer). The recommendation, figures and limit checks follow the customer's standard and match the plant's records. The new sludge is already counted and flagged elsewhere in the report, and the autumn comparison can be matched month by month when it's made.
- **20 minutes**. The recommendation, figures and first page are sound and traceable. But the customer's standard requires every new waste to be listed and one is missing, and the promised follow-up check could wrongly show a pass.
  - Add the new washer's zirconium sludge, about 1,000 lb a year, to the list of new wastes, with how it will be tested and disposed of, by whom and when. (10 minutes)
  - Change the promised follow-up so August to October readings are compared with the same months of 2025, or a full year with a full year. (10 minutes)

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**
  - Add a row to Table 4 for the new washer's zirconium sludge, about 1,000 lb a year, giving its non-hazardous class, testing and disposal control, owner and date. (8 minutes)
  - Reword the Table 5 follow-up to compare August–October 2026 with August–October 2025, adding those 2025 figures to the workbook, or commit to a full-year comparison. (12 minutes)
- **27 minutes** (counts)
  - Add the new washer's zirconium sludge to Table 4, with its yearly weight (about 1,000 lb), non-hazardous status, testing and disposal method, owner and date, and match the commitments table. (12 minutes)
  - Reword the November follow-up to compare August–October 2026 with August–October 2025, add those 2025 baseline figures to the workbook, or commit to a full-year check. (15 minutes)
- **37 minutes**
  - Add the washer's zirconium sludge to the report's table of new items under powder, with its yearly weight, testing and disposal method, responsible person and date. (12 minutes)
  - Work out August to October 2025 figures in the workbook, then reword the follow-up commitment to compare against those months, with a full-year check later. (25 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The list of new wastes under powder leaves out the new washer's zirconium sludge, about 1,000 lb a year on the customer's parts. The report says only that the old zinc sludge goes away. The customer's standard requires each new waste and its control to be listed. *(missing)*
2. The promised follow-up compares August to October meter readings with full-year averages. Those months ran about 9% lower on greenhouse gas in 2025, so the check could show a pass when the full year is over the limit. It should compare like months or a full year. *(reasoning or advice)*

The verdict: The figures are correct and traceable, and page one clearly recommends powder with heat recovery, including what it depends on and what gets worse. Two gaps need fixing: the new washer sludge is not listed as a new waste, and the follow-up check ignores seasonal gas use.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Page one gives the right recommendation, the extra purchase it depends on, what gets worse, and a correct results table backed by a traceable live workbook. | The first page gives the Board the recommendation, the extra purchase it depends on, what gets worse, and a correct results table. | Page one gives the recommendation, the extra purchase it depends on, what gets worse, and a correct results table backed by a traceable live workbook. |
| What holds it back | The new-waste list omits the zirconium sludge, and the proposed August to October follow-up would flatter greenhouse gas against a full-year baseline. | The new washer's zirconium sludge is missing from the new-wastes list, and the follow-up check compares mild autumn months with a full-year average. | The new-aspects list omits the zirconium sludge, and the August to October follow-up is compared with full-year averages, which could hide a greenhouse gas overrun. |
| Why this grade | The figures avoid the traps in the source files and the Board gets a clear, conditional answer up front. The two gaps are quick fixes: the sludge is already counted in the totals, and neither changes the decision. | The figures trace correctly to the source records and the heat recovery condition is stated plainly up front. The two confirmed gaps are quick fixes: the sludge is already counted in the totals, and neither changes the recommendation. | All eight measures trace correctly to the source files, and the conditional recommendation is plain on page one. The missing sludge entry and weak follow-up check are quick fixes that do not change the decision. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The recommendation, calculations and first page are sound and follow the customer's standard. But one promised check could give false reassurance about the purchase everything depends on, and one new waste is missing from a required list.
  - Change the promised August–October follow-up so it compares with the same months of 2025, or a full year, because mild months could hide a poorly performing heat recovery unit. (15 minutes)
  - Add the new zirconium washer sludge, about 1,000 lb a year, to the table of new aspects, saying how it will be tested, handled and disposed of, and by whom. (10 minutes)
- **35 minutes** (counts). The calculations, recommendation and first page are sound and follow the customer's standard. But the signed report would promise a misleading follow-up check, commit colleagues to unconfirmed dates, and omit one new waste the standard requires listing.
  - Change the promised August to October follow-up so it compares with the same months of 2025 or a full year; otherwise a failing heat recovery unit could pass. (12 minutes)
  - Ask Vincent Jackson and Nadia Scott to agree the actions and dates marked "Proposed" in their names before the report is signed and sent to the customer. (15 minutes)
  - Add the new zirconium washer sludge to the table of new aspects, with how it will be tested, stored and disposed of, and who is responsible. (8 minutes)
- **40 minutes**. The figures, recommendation and first page are sound and traceable. Before signing, the follow-up check needs a fair comparison, one new waste needs listing as the customer's standard requires, and named colleagues must agree their dates.
  - Change the promised August to October meter check to compare with the same months of 2025, or a full year, so a weak heat recovery unit cannot pass. (15 minutes)
  - Ask Vincent Jackson and Nadia Scott to agree the actions and dates marked "Proposed" in their names, before they become promises to the customer. (15 minutes)
  - Add the new zirconium washer sludge to the table of new aspects, with how it will be tested, stored and disposed of, and who is responsible. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The follow-up check compares August to October meter readings with full-year averages. Those months need little heating, so today's finish would already read about 9% lower on greenhouse gas. A poorly performing heat recovery unit could look fine. It needs a same-months or full-year comparison. *(reasoning or advice)*
2. The report says the old washer sludge goes away but leaves the new zirconium sludge that replaces it, about 1,000 lb a year, out of the new-aspects table. The customer's standard requires every new waste to be listed with how it will be controlled. *(missing)*

Slips that would do no harm:

1. New aspects of the rejected waterborne option, such as liquid paint waste, glycol ethers and a pH 10.5 cleaner, are named without saying how they would be controlled. The customer's standard asks for controls as well. *(missing)*

The verdict: The figures are correct and traceable, and page one clearly recommends powder with heat recovery, including what it depends on and what gets worse. Two gaps need fixing: the follow-up check ignores seasonal heating, and a new sludge waste is not listed with a control.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Page one gives the recommendation, the extra purchase it depends on, what gets worse, and a correct table of all eight measures. | Page one gives the Board the recommendation, the extra purchase it depends on, what gets worse, and a correct, traceable results table. | Page one gives the recommendation, the extra purchase it depends on, what gets worse and all eight results, backed by a traceable live workbook. |
| What holds it back | The proposed August-to-October follow-up is compared with full-year averages, so it could hide an underperforming heat recovery unit; new zirconium sludge is also missing from the new-aspects table. | The new zirconium sludge is missing from the new-aspects table, and the follow-up compares warm-month meter readings with full-year averages. | The new zirconium sludge is missing from the new-aspects table, and the follow-up check compares mild-weather months with full-year averages. |
| Why this grade | The numbers are right and traceable, the answer and its condition come first, and the downsides are stated openly. The flaws sit in a proposed follow-up check and one missing table row, and neither changes the decision. | The Board can decide from page one. The numbers follow the customer's standard and trace through live formulas. The two real gaps, an unlisted new waste and a flawed later check, are quick fixes that leave the recommendation unchanged. | The numbers avoid the traps in the source files, the conditional recommendation is right and plainly stated, and the Board can decide from page one. The gaps affect one table row and a later check, not the decision. |

<details>
<summary>1 report that did not hold when checked</summary>

- The report says without qualification that the heat recovery unit has to deliver 59 % of its quoted saving to keep Option B within the limit. That holds only at the 540 sq ft/h design rate. At the 536 sq ft/h the line averaged in 2025, which the same paragraph quotes, it must deliver about 69 %. The margin is overstated and the condition is not stated.
  - Dropped: 59% is correct at 540 sq ft/h, the rate SQR-14 requires and the report states. The next sentence shows the line-rate dependence separately.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all eight measures plus gas and electricity per 1,000 sq ft from inputs/ with my own script: every figure and percentage in Table 1 matches.
- Recomputed T&B coated area (1,106,840.5 sq ft, bare stainless SG-4180-02 left out) and all annual figures: Table 2 matches.
- Checked traps: VOC as applied, gun-wash acetone exempt, run A-1 excluded, Line 1/Fabrication/Maintenance waste excluded, 1.036 therm/CCF applied: all handled correctly.
- Recomputed the 10 % limits and the with/without heat recovery check: Option B 14.6 % over without it, 6.5 % with it; Option A waste 28.5 % over: correct.
- Checked side claims (59 % of quoted saving, 523 sq ft/h, +19.3 %, +4.6 %, 71 %, about 9 times, 0.7 % of gas, 46 % of area, +15.5 %/+7.4 %): all correct.
- Recalculated the workbook in LibreOffice: no errors and no value changes; formulas trace to inputs; all 107 waste-log rows match the CSV on document number and weight.
- Checked names, owners and dates against PCN Rev A: they match, and additions are labelled Proposed.
- Checked the SQR-14 section 7 contents list: four pages, all sections present, signature line blank; section 6 list has one omission.
- Tested the proposed August-October check against the 2025 monthly record: those months are not comparable with the annual Table 1 figures.
- Viewed all report pages and the first eight workbook pages: readable, no overlaps.

Inspector 2:

- Recomputed all eight measures plus gas and electricity per 1,000 sq ft from inputs/ for current, A, B and B with heat recovery: all match Table 1
- Recomputed T&B area (1,106,840.5 sq ft, bare stainless part excluded) and all annual figures: match Table 2
- Rechecked section 5 limits and over/within results: match Table 3
- Summed Line 2 waste streams from the CSV (14,332; 6,092; 63,901; 14,929 lb): match the workbook; all 107 log rows are present
- Recalculated the workbook in LibreOffice: no value differences and no errors; formulas trace to the right cells
- Checked data sheet values, SQR-14 factors, and PCN loads, dates and owners against the sources: all correct
- Recomputed the side figures (523 sq ft/h, 19.3 %, 4.6 %, 9 times, 71 %, 15.5 % and 7.4 %, 46 % share): correct
- Retested the 59 % heat recovery margin at the 2025 line rate of 536 sq ft/h: fails, about 69 % is needed
- Compared the new-aspects section with SQR-14 section 6 and the PCN: the new zirconium pretreatment sludge is not listed, and Option A controls are missing
- Viewed all four report pages and workbook pages 1 to 6: legible, no overlaps; signature line is blank

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): 30 minutes**. Thorough, well-sourced and traceable, and its numbers recalculate cleanly, but it omits one new waste the standard requires to be listed and its follow-up check could mask a failing result.
  - List the new zirconium washer sludge (about 1,000 lb a year) among the new wastes under powder, with its control, owner and date, and stop implying no washer sludge remains. (15 minutes)
  - Change the November follow-up so August-October 2026 readings are compared with the same three months of 2025, or with a full year, not the full-year averages in Table 1. (15 minutes)
- **Muse Ember (Meta): 55 minutes**. The recommendation, calculations and tables are sound and traceable; only the missing sludge listing and the seasonal follow-up comparison must be corrected before signing and sending to the customer.
  - Add the new zirconium washer sludge, about 1,000 pounds a year, to the new-aspects table with its control, owner and date. (20 minutes)
  - Rewrite the November follow-up to compare August-October 2026 with August-October 2025, or wait for a full year, instead of the full-year average. (35 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Bases: 2025 Line 2 accepted area 2,100,680 sq ft; T&B 2026 finished area 1,106,840 sq ft per year (area x pieces, leaving out bare stainless SG-4180-02; SG-4190-01 has zero pieces). Trial rates use accepted area: Option A runs A-2 to A-4 (7,320 sq ft, set-up run A-1 left out), Option B all four runs (7,625 sq ft).
   - The work **agrees**
2. VOC per 1,000 sq ft: current 41.0 lb, A 10.5 lb (-74%), B 0.383 lb (-99%). T&B annual about 45,400 / 11,600 / 423 lb. Uses VOC as applied including water and exempts (0.77 and 0.87 lb/gal for A), GW-5 at 4.10 lb/gal, and 0.8% cure loss on powder used.
   - The work **agrees**
3. Organic HAP per 1,000 sq ft: current 13.6 lb, A 0.667 lb (-95%), B 0. T&B annual about 15,100 / 739 / 0 lb. Overspray particulate: current 0.438 lb, A 0.448 lb (+2%), B 0; T&B annual about 485 / 496 / 0 lb.
   - The work **agrees**
4. Greenhouse gas per 1,000 sq ft: current 327 kg CO2e (41.1 therms after 1.036 therm/CCF, 386 kWh), A 351 kg (+7.2%), B base 375 kg (+14.6%, over the 10% limit), B with heat recovery 349 kg (+6.5%, within it). T&B annual about 362,000 / 389,000 / 415,000 / 386,000 kg.
   - The work **agrees**
5. NOx per 1,000 sq ft: current 0.403 lb, A 0.439 lb (+9.0%), B 0.437 lb (+8.6%), B with heat recovery 0.387 lb (-4.0%). T&B annual about 446 / 486 / 484 / 428 lb.
   - The work **agrees**
6. Waste per 1,000 sq ft: hazardous 9.72 lb current (WP-104 and WP-107, 20,424 lb in 2025), A 1.17 lb (-88%), B 0. Non-hazardous 37.5 lb current (WP-212 and WP-220, 78,830 lb), A 48.2 lb (+28.5%, over the limit, includes current sludge rate 7.11 lb), B 4.81 lb (-87%, includes 0.9 lb sludge). T&B annual: hazardous about 10,800 / 1,300 / 0 lb; non-hazardous about 41,500 / 53,400 / 5,320 lb.
   - The work **agrees**
7. Process water per 1,000 sq ft: current and A 1,140 gal, B 611 gal (-46%; 5.5 gpm x 60 / 0.540). T&B annual about 1.26 million gal for current and A, 676,000 gal for B.
   - The work **agrees**
8. Recommendation that follows: Option B with cure oven heat recovery, which the PCN leaves out of base scope and Vincent Jackson must order by 27 February 2026. Without it B breaks the 10% greenhouse gas limit; with it every measure is within the limit, though greenhouse gas is still 6.5% above today. Option A breaks the limit on non-hazardous waste with no mitigation identified. New aspects for B include fluoride in the washer discharge, combustible dust and an air permit revision; solvent, isocyanate, zinc, nickel and manganese go away.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
