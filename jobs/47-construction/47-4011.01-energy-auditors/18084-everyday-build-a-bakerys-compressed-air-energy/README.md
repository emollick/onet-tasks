# Build a bakery's compressed air energy baseline

[All jobs](../../../README.md) › [Construction](../../README.md) › [Energy Auditors](../README.md) › everyday assignment for O\*NET task 18084

> **O\*NET task:** Quantify energy consumption to establish baselines for energy use or need.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn two weeks of compressor logger data into an annual energy, demand and airflow baseline for a Brooklyn bakery's existing compressed air system. |
|:---|:---|
| Employer (invented) | Laurel Hill Compressed Air, Inc., Maspeth, Queens, New York, NY |
| To hand over | Excel workbook with a one-page baseline statement |
| Time a person needs from scratch | **16 hours** (three estimates: 14, 16, 18) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Russell Garza <rgarza@laurelhillair.com>  
> **To:** Malia King <mking@laurelhillair.com>  
> **Date:** Tuesday, April 14, 2026, 8:12 AM  
> **Subject:** FW: Baseline for the compressor project
>
> Malia,
>
> This one is yours. Build the compressed air baseline for Vandervoort from Timothy's March logging. One Excel workbook, set up to the program's CA-2 requirements, with the one-page statement as the first sheet so Samantha can sign it and send it in.
>
> - Existing system only. No savings, nothing about the new machine. That goes in separately.
> - Baseline year is April 2025 through March 2026. Use Dwight's calendar for the day counts.
> - Timothy's field sheet has the spot readings, the clock note for logger 2 and the hour meters.
> - The flow bands matter to us too. I'll size off them.
>
> Once C-2 is pulled we can't get this data again, so make sure it holds up.
>
> I need it by noon Friday.
>
> Russell
>
> Attached: field sheet 26-0147, LGR1 and LGR2 files, CAGI sheets for C-1/C-2/C-3, operating calendar, Form CA-2
>
> ---------- Forwarded message ----------  
> **From:** Samantha Crabtree, Plant Engineer, Vandervoort Baking Company  
> **To:** Russell Garza  
> **Date:** Monday, April 13, 2026, 4:47 PM  
> **Subject:** Baseline for the compressor project
>
> Russell,
>
> The program won't release our application until they have accepted a baseline for the air system as it runs today. Their form is attached. The riggers are booked for May 18 to take out C-2, so I'd like this filed next week.
>
> Dwight's calendar is attached too. It shows what we actually ran each day for the past twelve months, with March case counts on the second tab. Apart from the Line 3 breakdown on the 19th, the logging period was normal for us.
>
> I'll sign for Vandervoort.
>
> Samantha

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CAGI\_sheets\_C1\_C2\_C3.pdf](inputs/CAGI_sheets_C1_C2_C3.pdf) · PDF, 6 KB
- [Field\_sheet\_26-0147\_Vandervoort.pdf](inputs/Field_sheet_26-0147_Vandervoort.pdf) · PDF, 5 KB
- [MIEP\_Form\_CA-2\_baseline\_requirements.pdf](inputs/MIEP_Form_CA-2_baseline_requirements.pdf) · PDF, 4 KB
- [VB\_LGR1\_C1-C2-psi.csv](inputs/VB_LGR1_C1-C2-psi.csv) · CSV table, 950 KB
- [VB\_LGR2\_C3-kW.csv](inputs/VB_LGR2_C3-kW.csv) · CSV table, 538 KB
- [VB\_operating\_calendar\_Apr25-Mar26.xlsx](inputs/VB_operating_calendar_Apr25-Mar26.xlsx) · Excel workbook, 16 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Vandervoort\_CA-2\_Baseline\_26-0147.xlsx](output/Vandervoort_CA-2_Baseline_26-0147.xlsx) · Excel workbook, 5.8 MB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> The Vandervoort baseline workbook is done. The one-page statement is the first sheet, with Samantha's name and title filled in. The preparer's name, title and signature are blank for whoever signs for us. Before Samantha signs, she needs to confirm the shutdown week (first item under "To settle before May 18").
>
> **Baseline year, April 2025 to March 2026: 694,643 kWh, averaging 364 acfm and 20.4 kW per 100 acfm (compressors only)**
>
> | Day type | Days used | Days in year | Avg kW | Avg acfm | kWh/day |
> |---|---|---|---|---|---|
> | Two shifts | 10 | 258 | 86.4 | 417 | 2,074 |
> | One shift | 2 | 50 | 67.9 | 292 | 1,630 |
> | No production | 2 | 57 | 57.1 | 186 | 1,371 |
>
> - **Peak demand:** 148.9 kW, Tuesday 3/24, 9:30 to 9:45 AM.
> - **Afternoon demand (2 to 6 PM, two-shift days):** 86.7 kW.
>
> **Data decisions**
> - **Days metered:** I used whole days from 3/11 to 3/25 and left out only 3/19, when Line 3 was down. I kept 3/17 because the form does not allow dropping a day for routine service.
> - **Logger 2 clock:** I moved it one hour later. The 3/10 spot reading and the C-1 service stop on 3/17 both confirm the shift.
> - **Hour meters:** logged run and loaded hours all agree within 3.4%.
>
> **For sizing**
> - **Flow range:** 15-minute flow runs from 165 to 739 acfm, and the highest single minute is about 867. About a third of the year is at 150 to 200 acfm, and 181 hours are at 650 or above.
> - **Pressure adjustment:** a loaded machine draws less current when header pressure drops, so I corrected for that in the flow figures. It raises average flow 0.7% and doubles the hours at 700 acfm and above, from 19 to 39. The kWh does not change, and C-1 loaded hours then match its meter within 0.2%. One cell on the Inputs sheet (H46) turns it off.
>
> **To settle before May 18**
> 1. **Was the air system left on during the oven shutdown, June 30 to July 6?** I assumed it was, as on a Sunday, and the statement says so. That week is about 9,600 kWh, or 1.4% of the year.
> 2. **Do you want more weekend logging?** One-shift and no-production days rest on two metered days each but make up 23% of annual kWh. The form's 14-day minimum is met. If you want more, the loggers have to go back in before C-2 comes out.
> 3. **Does Samantha have case counts for bun season and the holiday rolls?** March stands in for the whole year because we only have March counts. The peak is the highest in the metered days, not necessarily the year's.
>
> Print only the Statement sheet; the full workbook runs past 1,000 pages. I checked it in LibreOffice, not Excel, so open it once in Excel before it goes out.
>
> Files are in /work/output:
> - Vandervoort_CA-2_Baseline_26-0147.xlsx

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

- **Nothing**. I recalculated annual energy, peak and afternoon demand from the raw logger files and they match exactly. The form's items are covered, formulas are live and the first page is ready to sign. The known flaws change no result.
- **Nothing** (counts). Recalculating from the raw logger files gave the same annual energy, air flow and peak. Every item on the program's form is covered, and the statement is ready to sign. The known faults change no reported figure.
- **Nothing**. I recalculated the annual energy and peak demand from the raw logger files and they match exactly. Every item on the program's form is covered and the first page is ready to sign. The two known wording slips change no result.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The Daily sheet says switching a day in or out updates the whole workbook. The numbers update, but the notes naming March 19 as left out and the what-if figures on the Method sheet are typed in and go stale. They are correct as submitted. *(does not work)*
2. The Method sheet says the two part days, March 10 and 26, are used only in the hour-meter check. They also feed the current-against-pressure slope used to work out air flow. The effect on the results is negligible. *(fact or figure)*

The verdict: A sound, complete baseline: energy, peak demand, flow bands and day counts all hold up when recalculated from the logger files, and the one-page statement is ready to sign. Only two small notes about how the workbook behaves are inaccurate, and neither changes a result.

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
| What it does best | Every reported figure traces by live formula to the minute data, and logged run and loaded hours match the compressors' own meters within 3.4%. | Reported figures trace by live formula to the minute data, and logged hours match the machines' own hour meters within 3.4%. | Every reported figure traces by live formula to the minute data, with the logger clock, breakdown day and service day all handled correctly. |
| What holds it back | A few typed-in notes and what-if figures would go stale if someone switched a day in or out. | A few notes and what-if figures are typed in, so they would go stale if someone switched a day in or out. | The one-page statement is dense with small type, and a few typed-in notes would go stale if someone changed which days are used. |
| Why this grade | It meets every item on the program's form, corrects the logger clock, leaves out only the breakdown day with a reason, and proves its numbers. The one-page statement is ready to sign. The only slips are harmless notes. | It covers every item on the program's form, corrects the logger clock, leaves out only the breakdown day, and states its limits. The one-page statement is nearly ready to sign. Only harmless slips were found. | It meets every item on the program's form, avoids the traps in the logged data, checks itself against the machines' hour meters and states its limits. The only slips are harmless notes, so it could be signed and filed. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the energy, flow and peak from the raw logger files and they agree closely. Every item on the program's form is covered, and assumptions are stated. The two confirmed faults are small wording points that change no result.
- **Nothing** (counts). I recalculated annual energy and peak demand from the raw logger files and they match exactly. The statement covers what the program's form asks for. The two confirmed faults are wording points that change no result or decision.
- **Nothing**. My recalculation from the raw logger files gave the same annual energy and peak demand. The program's required items are covered and assumptions are stated openly. The two faults are small wording points that change no result.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The Daily sheet says switching a day in or out updates the whole workbook. The numbers do update, but the Statement's note on the left-out day and two comparison figures on the Method sheet are typed text and would go out of date. *(wording)*
2. The Method sheet says the two partial days, March 10 and 26, are used only for the hour-meter check. They, and the excluded March 19, also feed the pressure adjustment behind the flow figures. The note should say so; results do not change. *(fact or figure)*

The verdict: A sound, traceable baseline. Energy, flow, peak demand and flow-band hours all hold up when recalculated from the logger files, and the one-page statement is ready to sign. The only faults are two explanatory notes that slightly misdescribe how the workbook behaves.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | Every reported figure traces by live formula to the minute-by-minute logger data, and logged hours match the machines' own hour meters within 3.4%. | Every reported figure traces by live formula to the minute data, and logged run hours match the machines' own hour meters. | Every reported figure traces by live formula to the minute data, and logged hours match the machines' own hour meters within 3.4%. |
| What holds it back | A few notes are typed text that would go stale if days were switched, and the Method sheet understates how the partial days are used. | A few notes are typed text that would go stale if days were switched, and the workbook was never opened in Excel. | A few typed notes would go out of date if someone switched a metered day in or out. |
| Why this grade | It meets every item on the program's form, fixes the wrong logger clock, drops only the breakdown day, and raises the open questions before the old machine goes. Remaining slips change no results. | My own recalculation from the logger files gave the same annual energy. It covers every item on the program's form, handles the clock error and breakdown day correctly, and flags open questions before the old machine goes. | It meets every item on the program's form, handles the clock error and breakdown day correctly, proves its numbers against meters, and flags what to settle before the old machine goes. Only harmless wording slips remain. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the whole baseline independently in Python from the two logger CSVs, spot readings, CAGI tables and calendar: 694,643 kWh, 364.1 acfm, and all three day-type kW, acfm and kWh figures match exactly
- Every row of the Minute sheet (system kW and acfm) matches my own calculation to rounding; both raw logger sheets match the CSVs with zero difference
- Calendar and Production sheets match the customer's file cell for cell; day counts of 258 / 50 / 57 = 365 are right
- LGR2 one-hour clock shift is right: 44.93 kW at 12:15-12:18 PM on 3/10, and C-3 jumps 18.1 kW in the minute C-1 was shut off on 3/17
- 3/19 correctly left out, 3/17 correctly kept, partial days 3/10 and 3/26 left out; 14 of 15 whole days used, which meets CA-2 1.2 and 1.3
- Peak of 148.9 kW on Tue 3/24 at 9:30-9:45 AM and afternoon demand of 86.7 kW both reproduced
- Flow bands reproduced band by band: they add to 8,760 h, and band kWh equals annual kWh
- Hour-meter check reproduced: C-1 loaded 233.2 h against 233.6, C-2 loaded 4.25 against 4.4, C-3 loaded 354.75 against 350.2; worst gap is 3.4%
- Pressure-slope claims reproduced: 361.7 acfm without it, hours at 700 acfm and above go from 19 to 39, kWh unchanged, C-1 loaded hours 1.2% low without it
- Typed sensitivity figure checked: putting 3/19 back gives 686,691 kWh, as stated
- Spot readings, CAGI points, hour meters, settings and equipment details on Inputs and Statement match the field sheet and data sheets
- Formulas are live from Statement through Results, Quarter-hour and Minute to the raw sheets; no typed values in the Minute or Quarter-hour sheets
- Rendered the Statement and the main result sheets: the Statement fits one letter page, with charts and tables readable and signature lines for both parties
- All CA-2 section 3 items are present; no savings or new-machine content

Inspector 2:

- Rebuilt the baseline from the two logger CSVs in separate code, with LGR2 moved +1 h and spot-reading amps-to-kW. Got 694,643 kWh, 364.1 acfm and 20.43 kW/100 acfm. Matches.
- Compared per-minute system kW and acfm for all 22,961 rows. Largest difference was under 1e-12.
- Counted calendar days: 258 two-shift, 50 one-shift, 57 no-production, total 365. Matches.
- Checked the day-type averages, high and low days, peak (148.9 kW, 3/24 at 9:30 AM) and 2-6 PM demand (86.7 kW). All match.
- Checked flow bands: they total 8,760 h and reconcile to annual kWh. Without the pressure-slope adjustment, 700+ acfm is 19.35 h against 38.7 h with it, as the message says.
- Hour-meter check: C-1 total 382.1 h and loaded 233.2 against 233.6 h; C-2 loaded 4.25 against 4.4 h (-3.4%). Claims hold.
- Compared the raw logger sheets, Calendar and Production with the input files. No differences.
- Checked that formulas are the same down every column of Minute and Quarter-hour, and that the quarter-hour system kW and acfm ranges line up. No breaks or pasted values.
- Tested the sensitivity claims: 686,691 kWh with 3/19 put back, 361.7 acfm with no slope, highest minute 867 acfm. All correct.
- Compared spot readings, CAGI values and meter readings on Inputs with the PDFs. All match.
- Checked the Statement: one letter page, legible, with results, conditions, charts and signature lines. All CA-2 items 3.1 to 3.8 are present and there is no savings or new-machine content.
- Traced the Daily 'Use' switch. The numbers follow it, but the typed exclusion text does not.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Days used: 15 whole days were logged (March 11-25, 2026). March 19 is left out (Line 3 down from 10:15), leaving 10 full production days (2S), 2 single-shift days (1S) and 2 down days (DN). March 17 stays in, because C-1 was only off for routine service. Logger 2 is moved forward 1 hour to match logger 1.
   - The work **agrees**
2. Baseline-year day counts from the calendar, April 2025 to March 2026: 258 2S, 50 1S, 57 DN, total 365.
   - The work **agrees**
3. Average per day type, dryer included in kW and kWh: 2S 86.4 kW, 2,074 kWh/day (low 1,963, high 2,197), 414 acfm; 1S 67.9 kW, 1,630 kWh/day, 291 acfm; DN 57.1 kW, 1,371 kWh/day, 186 acfm. Phase B amps are converted to kW by straight line between the unloaded and loaded spot readings (C-1 85 A/17.6 kW to 199 A/62.8 kW; C-2 90 A/20.2 kW to 203 A/65.7 kW), C-3 is logged kW, and the dryer is a constant 4.9 kW. A loaded/unloaded threshold method gives results about 1% higher, which is acceptable.
   - The work **agrees**
4. Annual energy: about 694,600 kWh (average 79.3 kW). By machine: C-1 386,600, C-2 18,900, C-3 246,300, dryer 42,900 kWh. The threshold method gives about 699,200 kWh. Annual average flow is about 362 acfm (366 by threshold).
   - The work **agrees**
5. Specific power, compressors only, kW per 100 acfm: 2S 19.7, 1S 21.6, DN 28.0, annual 20.6. Flow is loaded fraction times 360 acfm for C-1 and 345 acfm for C-2, plus C-3 read from its CAGI kW-to-acfm table.
   - The work **agrees**
6. Peak demand: about 149 kW, the highest clock 15-minute average, on March 24 at 9:30 AM (148.9 kW). By threshold, March 12 at 12:30 PM and March 24 at 9:45 AM and 9:30 AM all come out at 149.0 to 149.1 kW. Average demand 2 to 6 PM on full production days: 86.7 kW (87.4 by threshold).
   - The work **agrees**
7. Annual hours by 50 acfm band (average total kW): 150-199 2,839 h (56.5); 200-249 394 h (61.9); 250-299 141 h (66.0); 300-349 826 h (69.5); 350-399 187 h (76.4); 400-449 1,081 h (83.3); 450-499 1,333 h (89.6); 500-549 987 h (102.4); 550-599 652 h (114.1); 600-649 206 h (134.2); 650-699 97 h (142.0); 700-749 19 h (145.9). Total 8,760 h. Single bands shift with the conversion method because readings sit near band edges; the total and overall shape should hold.
   - The work **agrees**
8. Hour meter check, install to removal: C-1 ran 382.1 h on both meter and log, loaded 233.6 h by meter against about 231 h logged; C-2 ran 30.6 h by meter against about 31 h logged, loaded 4.4 h against about 4.1 h; C-3 ran 382.0 h on both. Average header pressure is about 108 psig, within 5 psi of the 110 psig rating, so no pressure correction is needed.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
