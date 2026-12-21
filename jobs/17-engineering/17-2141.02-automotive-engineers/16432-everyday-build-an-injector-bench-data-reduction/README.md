# Build an injector bench data reduction workbook

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Automotive Engineers](../README.md) › everyday assignment for O\*NET task 16432

> **O\*NET task:** Develop calibration methodologies, test methodologies, or tools.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a reusable Excel tool that turns fuel injector flow bench exports into engine computer tables, check it against an earlier job, and issue one customer's data sheet. |
|:---|:---|
| Employer (invented) | Encanto Fuel Injection Service, LLC, Phoenix, AZ |
| To hand over | Excel workbook (live formulas, no macros) loaded with job 26-0914, plus one-page PDF customer data sheet |
| Time a person needs from scratch | **15 hours** (three estimates: 14, 15, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 22 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Larry Goldberg <larry@encantoinjection.com>  
> **To:** Samantha Burton <samantha@encantoinjection.com>  
> **Date:** Monday, September 21, 2026, 7:48 AM  
> **Subject:** Bench reduction tool, and Carlos's EF50s
>
> Morning Samantha,
>
> Every time somebody wants injector data I end up building the spreadsheet from scratch, and I'm tired of it. Can you make us a real one? I want to paste in a bench export, fill in the job info, mark any runs Jose tossed, and have the tables come out.
>
> First job through it is Carlos Salazar's set, 26-0914. Export, Jose's log and Carlos's email are attached. My notes on how I work up a run are in there too, along with the PCM table layout.
>
> A few things I'd like:
>
> - One Excel workbook, live formulas, no macros. The bench laptop has Excel 2019.
> - It has to work on the next job without you rebuilding it. We do sets of 4, 6 and 8, and Jose doesn't always run the same pressures, voltages or pulse widths.
> - If a run is missing or a line isn't straight, I want it to say so before I send numbers out.
> - Tables laid out like the PCM layout so people can copy and paste them into the editor.
> - A customer sheet tab that prints on one page, with the same stuff on it as the one I did for Frank Martin in March.
>
> I worked Frank's job (26-0318) by hand, and that run was clean, nothing tossed. Put his export through yours too and leave a tab showing your numbers next to mine. They should agree to within 0.001 or so.
>
> Send me the workbook with Carlos's job loaded, plus a PDF of his customer sheet that I can forward. Wednesday end of day is fine, he needs it Thursday.
>
> Thanks,  
> Larry

Files that came with it ([all of them as text](inputs-as-text.md)):

- [26-0318\_bench\_export.csv](inputs/26-0318_bench_export.csv) · CSV table, 13 KB
- [26-0318\_injector\_data\_sheet.pdf](inputs/26-0318_injector_data_sheet.pdf) · PDF, 5 KB
- [26-0914\_bench\_export.csv](inputs/26-0914_bench_export.csv) · CSV table, 23 KB
- [26-0914\_bench\_log.xlsx](inputs/26-0914_bench_log.xlsx) · Excel workbook, 6 KB
- [PCM\_table\_layout.xlsx](inputs/PCM_table_layout.xlsx) · Excel workbook, 8 KB
- [Salazar\_EF50\_request.eml](inputs/Salazar_EF50_request.eml) · email, 1 KB
- [bench\_reduction\_notes.docx](inputs/bench_reduction_notes.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-0914\_injector\_data\_sheet.pdf](output/26-0914_injector_data_sheet.pdf) · PDF, 49 KB
- [Bench\_reduction\_26-0914.xlsx](output/Bench_reduction_26-0914.xlsx) · Excel workbook, 1.1 MB

26-0914\_injector\_data\_sheet.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="26-0914_injector_data_sheet.pdf, page 1" width="300"></a>

Covering note. The graders had it too.

> Larry,
>
> The workbook is done with Carlos's job loaded, and his one-page customer sheet is ready to forward. I haven't opened the workbook in Excel itself, only in LibreOffice. Open it on the bench laptop and check that the Job tab says READY before you rely on it.
>
> **Carlos, 26-0914**
>
> | Item | Result |
> |---|---|
> | Rated flow, 43.5 psi | 6.337 g/s, 50.3 lb/hr |
> | Flow at 58 psi | 7.312 g/s, 58.0 lb/hr |
> | Pressure exponent | 0.497 |
> | Short pulse limit | 0.875 ms |
>
> - **Match:** All eight pass. Flow runs -0.8% to +0.8%. Short pulse runs -1.3% (position 5, the leanest) to +1.6% (position 7). That answers his question about one hole running lean.
> - **Runs left out:** I left out 58 (breaker trip) and 167 (position 4 drain valve). Both were rerun. Nothing is missing, and the worst point is 0.13% off its line.
> - **Short sweep:** Jose ran it at 440 kPa, so I worked the adder against the 440 line.
>
> **Frank, 26-0318:** Every number matches yours to the last digit you printed. The "Frank check" tab shows them side by side, with live formulas.
>
> **Next job:** The steps are on the Job tab.
> - **What I tried:** I ran Frank's six through as a new job, plus made-up sets of four at different pressures, voltages and pulse widths. All of them matched a separate calculation.
> - **Bad data:** I also fed it missing runs, a bent line and leftover rows from an old job. It flagged each one and told me where to look.
> - **HOLD:** If a check fails, the customer sheet prints HOLD. You can override it for that one job on the Job tab.
>
> **My calls, where your notes didn't say:**
> - If Jose doesn't test high enough to cover the offset table, the workbook holds the nearest tested offset and flags it.
> - I added two checks of my own: one for a single bad cell hiding in the average, and one for a pressure that sits off the flow curve.
>
> **Before you forward it:** The sheet has no "worked by" initials or date, because I didn't want to guess whose to use. Frank's had them. If you want them on Carlos's, fill in both on the Job tab and print the customer sheet again.
>
> Files are in output/:
> - Bench_reduction_26-0914.xlsx
> - 26-0914_injector_data_sheet.pdf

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

- **Nothing**. I recalculated the main figures from the raw test data and they match; Frank's job agrees with Larry's hand numbers. The customer sheet lacks the preparer's initials and date, but that changes nothing Carlos will do with it.
- **Nothing** (counts). My recalculation of the main tables matches, the bad runs are excluded, and Frank's job agrees with Larry's hand figures. The missing initials and work date change nothing for Carlos, and the workbook flags them.
- **Nothing**. I recalculated the tables and match results for Carlos's job and they agree. Frank's March figures are matched exactly. The missing initials and work date are flagged in the workbook and change nothing Carlos does with the numbers.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. Carlos's customer sheet leaves off who worked up the job and the date. Larry asked for the same content as Frank Martin's March sheet, which shows both. He must fill in two cells and export the PDF again to match it. *(missing)*

The verdict: The flow, offset, short pulse and matching figures are all correct, the March job is reproduced exactly, and the workbook flags missing or bad runs when tested. The only gap is that the customer sheet omits who worked up the job and when.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | better | better |
| What it does best | Every number is right, it matches Larry's hand-worked job exactly, and it names the specific run or line when data is missing or bad. | The workbook reproduces Larry's March hand numbers exactly and puts a clear hold on the sheet when a run is missing or bad. | A reusable workbook that gets Carlos's numbers right, matches Frank's hand-worked job exactly, and names the specific bad or missing run before anything is sent. |
| What holds it back | Carlos's PDF leaves off who worked the job and when, so Larry must fill two cells and export again to match Frank's sheet. | Carlos's customer sheet omits who worked the job and the date, so Larry must fill two cells and export the PDF again. | The customer sheet omits who worked the job and when, which Frank's March sheet showed, so Larry must fill two cells and re-export. |
| Why this grade | I recalculated both jobs independently and the figures matched. Loading a different job worked without rebuilding, and deliberately broken data triggered a clear hold. Most professionals would deliver weaker checks; the missing initials and date are a minor fix. | Carlos's numbers are right, and the March job matches to the third decimal. When I loaded other jobs and removed runs, it recalculated and warned correctly. Only the worked-by initials and date are missing. | I recalculated the flow, offset and adder tables and they matched. Loading other jobs, missing runs and a bad point gave correct tables or clear warnings. Only the preparer's initials and date are missing. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated Carlos's main numbers from the raw bench data and they match. Frank's job agrees with Larry's hand figures. The missing initials and date are openly mentioned and change nothing Carlos will do with the sheet.
- **Nothing** (counts). Every number on Carlos's sheet matched my separate calculation, and Frank's job agrees with Larry's hand figures. The workbook handled another job and flagged a missing run. The missing initials and date are openly mentioned and change nothing for Carlos.
- **Nothing**. I recalculated both jobs from the raw bench data and the numbers match. Bad runs are left out and the checks work. The missing initials and date are openly mentioned and change nothing the customer does.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. Carlos's customer sheet leaves out who worked the job and the date it was worked. Larry asked for the same content as Frank's sheet, which shows both. The message says so, and adding them means filling two cells and reprinting. *(missing)*

The verdict: The workbook gives correct injector tables for Carlos, matches Larry's hand-worked March job exactly, handles other set sizes and flags bad data. The only gap is that the customer sheet lacks the worked-by initials and date, which the message openly says.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | The numbers are right, and the workbook handles a fresh job and refuses to clear bad or missing data, saying exactly where the problem is. | Every table comes out right, Frank's hand-worked job matches to the last printed digit, and 31 plain-language checks guard future jobs. | Every flow, offset, adder and match figure is right, and 31 live checks warn Larry before bad numbers go out. |
| What holds it back | Carlos's sheet lacks the worked-by initials and date that Frank's had, and the workbook was never opened in Excel itself. | The customer sheet lacks the worked-by initials and date Frank's had, and the workbook was never opened in Excel itself. | Carlos's sheet lacks the worked-by initials and date that Frank's had, so Larry must fill two cells and reprint. |
| Why this grade | Every figure checked out against the raw data, and Frank's job matched the owner's hand numbers. The tool caught a missing run and a bad reading in testing. Only the initials and date need filling in. | My own recalculation of Carlos's main figures matched. The tool is reusable, catches bad or missing data and holds the customer sheet when something fails. Only two blank sign-off cells and an Excel check remain. | My own recalculation of Carlos's numbers matched, and Frank's agree with Larry's hand work exactly. The tool handles other set sizes and flags missing or bad runs. Most professionals would check less; only initials and a date are missing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated job 26-0914 from the raw export in my own code, leaving out runs 58 and 167: flow table, exponent 0.497, rated flow 6.337 g/s and 50.3 lb/hr, 58 psi flow 7.312 g/s and 58.0 lb/hr all match the workbook and the PDF.
- Recalculated Carlos's offset table, including the 6 and 7 V extension and the 17 and 18 V hold: the 99 cells I set against the workbook and PDF match to three places.
- Recalculated the short pulse adder against the 440 kPa, 14 V line, plus the 0.875 ms limit: all match.
- Recalculated the set match for all eight injectors (flow, offset, short pulse): all match, and the serials agree with Jose's log.
- Recalculated Frank's job 26-0318: my numbers match Larry's sheet and the workbook, and the hand numbers on the Frank check tab that I compared were typed in correctly.
- Read the formulas on Job, Checks, Runs, Lines, Calc, the output tabs and Frank check: live, no macros, and TEXTJOIN is the only newer function, which Excel 2019 has.
- Recalculated the workbook in LibreOffice with the export pasted as split columns and as raw text: both gave READY and the same numbers.
- Loaded Frank's six as a new job: READY, and the numbers match his sheet.
- Loaded a made-up set of four with different pressures, voltages and pulse widths, five points per line: the tables match my separate calculation.
- Fed it a missing LIN run, a missing SHORT run, a skipped pulse width, a cut-off export, a missing line, a bent point, leftover rows and an untossed run 167: each one raised HOLD and was named on the Checks tab.
- Checked the PDF and the Customer sheet tab: one page, readable, nothing overlapping, and laid out like Frank's sheet except for the worked-by initials and sheet date.

Inspector 2:

- Reworked job 26-0914 from the raw export in Python per Larry's notes, with 58 aborted and 167 tossed. Every flow, offset, adder, limit and match figure on the PDF and workbook matches to the printed places.
- Reworked job 26-0318 separately. It matches Larry's March sheet, and the numbers typed in as "Yours" on the Frank check tab match his PDF.
- Checked the message figures: n 0.497, 6.337 and 7.312 g/s, 50.3 and 58.0 lb/hr, limit 0.875 ms, match ranges, worst point 0.13%. All correct.
- Ran Frank's six through the main tabs, once as CSV cells and once as raw pasted text. Both came out READY with the right tables.
- Ran made-up sets of four with different pressures, voltages, pulse widths and pulse counts. The tables match my separate calculation.
- Tested bad data: untossed run 167, missing rerun, missing LIN point, missing whole line, bent line, one bad cell, and pressures too low for the table. Each one raised HOLD and a CHECK that pointed to the problem.
- Switched the regulator to vacuum referenced. Flow and offset tables go flat across vacuum, as they should.
- Read the formulas for Excel 2019. No macros or 365-only functions, and TEXTJOIN is stored correctly. I could not open it in Excel itself.
- Compared the Flow, Offset and Short pulse tabs with the PCM layout. Axes and cell positions match.
- Looked at the customer sheet page, clean and on HOLD. It fits one page and is readable.
- Compared the content of Carlos's sheet with Frank's. Everything is there except the worked-by initials and the date.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Excluded runs on 26-0914: run 58 (status ABORT, 412 pulses, rerun as 59) and run 167 (status OK in the export, but the log says position 4 is junk; rerun as 197). That leaves 195 runs: 144 LIN and 51 SHORT. 26-0318 uses all 123 runs. If 167 is left in, the adder at 0.375 ms base comes out +0.005 instead of -0.003.
   - The work **agrees**
2. 26-0914 gasoline flow (14 V slopes x sqrt(0.740/0.680) = 1.0432, fit K x dp^n): n = 0.497, K = 0.3713; 6.337 g/s (50.3 lb/hr) at 300 kPa. Flow table, with dp = 400 + vacuum: 7.312 g/s (58.0 lb/hr) at 0 kPa vacuum, 7.667 at 40, 8.006 at 80. Uncorrected heptane flow would read about 4% low.
   - The work **agrees**
3. 26-0914 offset (x-intercept of each line, no fluid correction), at vacuum 0 / 40 / 80 kPa: 8 V 2.395 / 2.486 / 2.571 ms; 12 V 1.263 / 1.310 / 1.354; 14 V 0.999 / 1.038 / 1.072; 16 V 0.819 / 0.853 / 0.881. 6 V is extended from the 8 and 9 V values (3.217 / 3.364 / 3.466); 17 and 18 V hold the 16 V values.
   - The work **differs, and the work is right**: Only 16 V at 80 kPa differs: recalculated 0.88048 ms, so 0.880 is right, not 0.881.
4. 26-0914 short pulse adder (14 V, 440 kPa line: raw slope 7.352 mg/ms, offset 1.038 ms), by base pulse: 0.000 -0.075, 0.125 -0.046, 0.250 -0.025, 0.375 -0.003, 0.500 +0.030, 0.625 +0.034, 0.750 +0.015, then zero from 0.875 ms. Short pulse limit 0.875 ms.
   - The work **agrees**
5. 26-0914 set match, positions 1 to 8, flow vs set: +0.4, -0.6, 0.0, +0.8, -0.4, -0.8, +0.5, 0.0%. Short pulse at 1.500 ms vs set: 0.0, +0.1, -0.4, +1.1, -1.3, -1.0, +1.6, -0.1%. All eight pass the 1.5% and 3.0% limits.
   - The work **agrees**
6. Line check: the worst set-average point on 26-0914 is about 0.13% off its own line, inside the 0.5% limit, and n is inside 0.48 to 0.52, so nothing needs rerunning.
   - The work **agrees**
7. 26-0318 through the same tool reproduces the March sheet within about 0.001: n 0.501, 6.142 g/s at 0 vacuum, 6.730 at 80, offset 0.898 ms at 14 V and 0 vacuum, short pulse limit 0.750 ms.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
