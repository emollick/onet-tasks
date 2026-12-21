# Calculate compressor engine NOx and CO emissions

[All jobs](../../../README.md) › [Science](../../README.md) › [Environmental Science and Protection Technicians, Including Health](../README.md) › everyday assignment for O\*NET task 1557

> **O\*NET task:** Calculate amount of pollutant in samples or compute air pollution or gas flow in industrial processes, using chemical and mathematical formulas.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn portable analyzer logs, field sheets and fuel gas analyses for five compressor engines into NOx and CO emission rates and compare them with permit limits. |
|:---|:---|
| Employer (invented) | Stonycreek Gathering Company, Johnstown, PA |
| To hand over | Excel workbook with summary and calculation tabs |
| Time a person needs from scratch | **10 hours** (three estimates: 8, 10, 10) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | GPT-6.1 Terra: nothing; Muse Ember: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Astrid Wagner <awagner@stonycreekgathering.com>  
> **To:** Leticia Perez <lperez@stonycreekgathering.com>  
> **Date:** Wed, Feb 18, 2026, 11:52 AM  
> **Subject:** FW: February portable analyzer tests, Mineral Point and Beaverdale
>
> Leticia,
>
> Between meetings so this is quick. Josh's engine tests are below and the gas analyses finally came back. Can you run the numbers on all five engines? I need NOx and CO for each run and the three-run averages, everything in section 5 of the protocol, against the limits in Table 1.
>
> One Excel workbook please. Summary tab up front that I can print on one page, then a calc tab per engine, plus the fuel gas / Fd work for each station. Leave the formulas live and bring the analyzer readings in so I can trace any number back to the log. It goes in the GP-5 file once I've checked it.
>
> Ronald Johnson has me on a call Friday at 9 about which units can stay on the line, so I need it by end of day tomorrow. If anything is over, I want to see which unit, which pollutant and by how much right on the summary. No write-up needed, just the workbook.
>
> Thanks, running,  
> Astrid
>
> ---------- Forwarded message ----------  
> **From:** Joshua Collins <jcollins@stonycreekgathering.com>  
> **To:** Astrid Wagner  
> **Date:** Wed, Feb 18, 2026, 8:17 AM  
> **Subject:** February portable analyzer tests, Mineral Point and Beaverdale
>
> Astrid,
>
> Everything from last week is attached:
>
> - field sheets, one tab per engine
> - analyzer logs, one per station
> - fuel gas certs from Highlands, came in last night
> - current protocol (Rev. 4)
>
> MP-2 has no panel horsepower, the load calc is down. BD-2 tripped partway through Run 2 so I voided it and ran a 2R. BD-2 also has the old rotary fuel meter. It's all in the notes on the sheets. Cal checks were fine all day both days.
>
> Josh

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ENV-12\_field\_sheets\_Feb2026.xlsx](inputs/ENV-12_field_sheets_Feb2026.xlsx) · Excel workbook, 16 KB
- [ENV-P-07\_portable\_analyzer\_protocol.docx](inputs/ENV-P-07_portable_analyzer_protocol.docx) · Word document, 38 KB
- [HGA-26-0417\_Mineral\_Point\_fuel\_gas.pdf](inputs/HGA-26-0417_Mineral_Point_fuel_gas.pdf) · PDF, 4 KB
- [HGA-26-0418\_Beaverdale\_fuel\_gas.pdf](inputs/HGA-26-0418_Beaverdale_fuel_gas.pdf) · PDF, 4 KB
- [analyzer\_log\_Beaverdale\_021126.csv](inputs/analyzer_log_Beaverdale_021126.csv) · CSV table, 10 KB
- [analyzer\_log\_Mineral\_Point\_021026.csv](inputs/analyzer_log_Mineral_Point_021026.csv) · CSV table, 13 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Feb2026\_Portable\_Analyzer\_Results.xlsx](output/Feb2026_Portable_Analyzer_Results.xlsx) · Excel workbook, 99 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Astrid,
>
> The workbook is ready. One of the ten limits is exceeded: **BD-1 CO averaged 0.37 g/bhp-hr against a limit of 0.30, over by 0.07 (22%).** All three runs were over, at 0.36, 0.37 and 0.37. BD-1 NOx is within its limit.
>
> | Unit | NOx, g/bhp-hr (limit) | CO (limit) |
> |---|---|---|
> | MP-1 | 0.43 (0.50) | 15.0 ppmvd @ 15% O2 (47) |
> | MP-2 | 0.45 (0.50) | 18.1 ppmvd @ 15% O2 (47) |
> | MP-3 | 0.41 (0.50) | 24.1 ppmvd @ 15% O2 (47) |
> | **BD-1** | 0.12 (0.20) | **0.37 g/bhp-hr (0.30), OVER** |
> | BD-2 | 0.57 (1.00) | 1.02 g/bhp-hr (2.00) |
>
> For Friday's call:
>
> - **BD-1:** Josh's field sheet says the air-fuel ratio setpoint was last adjusted in November 2025 and the catalyst element is the original from 2021. The tests don't show which one, if either, is behind the high CO.
> - **MP-2:** This is the closest pass, at 90% of the NOx limit, and its horsepower is calculated, not measured. I used metered fuel on an LHV basis and the Table 1 BSFC, as the protocol directs. Its NOx would reach the limit only if the engine's real BSFC were about 11% above Table 1. MP-1, the same model, came out about 1% above.
> - **BD-2:** I used Run 2R in place of the voided Run 2. The rotary meter reads actual cubic feet, so I corrected its fuel to 14.73 psia and 60 °F, which raises the fuel volume by about 49%.
>
> All 20 calibration checks are within the protocol tolerances, and every run has its full 20 readings.
>
> **Tracing a number:** Formulas are live from the Summary back to the log. Each log tab keeps the same row numbers as Josh's CSV, with an added column showing which run each reading counts toward. Field sheet and gas certificate values are in blue with their source noted. I added one tab for the limits and constants.
>
> **Not in the protocol:** I supplied the gas constant, atomic weights, and pressure and temperature conversions, and they are labeled on that tab. Sulfur is taken as zero because the lab detected no H2S.
>
> The "Checked by" line on the Summary is blank for you.
>
> Files are in output/:
> - Feb2026_Portable_Analyzer_Results.xlsx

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

- **Nothing**. I recalculated all five engines from the original readings and the results matched. The one-page summary clearly shows the single failure, BD-1 carbon monoxide, and by how much. Formulas are live and trace back to the log.
- **Nothing** (counts). I recalculated all five engines from the raw readings and every result matched. The one exceedance, BD-1 carbon monoxide, is at the top of a one-page summary, and the formulas trace back to the logs.
- **Nothing**. I recalculated every run from the raw logs, field sheets and gas certificates, and the results match. The one-page summary clearly shows the single exceedance, BD-1 carbon monoxide, and every figure traces back to its source.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook can be relied on. Every engine's results match a fresh calculation from the field sheets, logs and gas certificates, and the one-page summary correctly flags the only exceedance: carbon monoxide on BD-1, 22% over its limit. No mistakes were found.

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
| What it does best | Every result recomputes correctly from the raw logs, and the one exceedance, BD-1 carbon monoxide, heads the one-page summary with its size. | Every number is correct and traces by live formula from the summary back to the individual logger reading and field sheet row. | Every result traces by live formula back to the analyzer log, and the one exceedance, BD-1 CO, is stated with its margin at the top. |
| What holds it back | The summary's run table is dense and prints small, and BD-1's catalyst age and old controller setting stay on its own tab. | The one-page summary packs a 16-column run table into small print, and the BD-1 catalyst and tuning clues stay on its calc tab. | The one-page summary prints in small type and leaves the BD-1 catalyst and air-fuel ratio field notes on the engine tab. |
| Why this grade | I recalculated all five engines from the raw readings and matched the results. It handles the traps correctly: the voided run, uncorrected fuel meter and missing horsepower. The manager can see instantly which engine fails and by how much. | It flags the one failure (BD-1 carbon monoxide, 22% over) at the top, handles the missing horsepower, voided run and uncorrected fuel meter properly, and adds useful cross-checks most technicians would skip. | It handles all the traps correctly: the voided run, the uncorrected fuel meter, the missing horsepower and the fuel-specific factor. It names the one failing engine up front, and adds useful cross-checks most technicians would skip. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated all five engines from the raw logs, field sheets and gas certificates and every result matched. The one exceedance is clear on a one-page summary, formulas are live, and the odd cases are handled correctly.
- **Nothing** (counts). I recalculated all five engines from the raw logs, field sheets and gas certificates, and the results matched. The one exceedance, BD-1 carbon monoxide, is stated clearly up front, formulas are live, and the summary prints on one page.
- **Nothing**. Recalculating every engine from the raw readings gave the same results. The one-page summary shows the single exceedance clearly, formulas trace back to the logs, and the awkward cases were handled as the protocol directs.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook correctly calculates emissions for all five engines and shows up front the one limit exceeded: carbon monoxide on BD-1, 22% over. Figures trace back to the raw readings through live formulas, the summary prints on one page, and no mistakes were found.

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
| What it does best | Every result for all five engines recomputes correctly from the raw log, and the one exceedance is stated first with unit, pollutant and amount. | Every result is correct and traces by live formula from the one-page summary back to individual analyzer log readings. | Every trap in the field data is handled correctly, and each summary number traces through live formulas back to the analyzer log. |
| What holds it back | The one-page summary packs a 16-column run table into small print, so it is dense to read on paper. | The one-page summary is dense with small type, and the air-fuel ratio and catalyst clues for BD-1 appear only in the message and engine tab. | The one-page summary is dense with small print, and the BD-1 catalyst and air-fuel history appears only in the message and unit tab. |
| Why this grade | I recalculated all fifteen runs from the source files and they matched. It handled the missing horsepower, voided run and uncorrected fuel meter properly, stays traceable to the log, and shows the one failure immediately. | It handles every trap correctly: the voided run, uncorrected fuel meter, missing horsepower and calibration drift. It puts the one exceedance at the top, and my recalculation of both Beaverdale engines matched. Most professionals would slip somewhere. | It correctly finds the one engine over its limit, shows by how much at the top, handles the missing horsepower, voided run and old fuel meter properly, and can be checked line by line. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all five engines independently from the CSV logs, field sheets, gas certificates and protocol: all 15 runs and 5 averages match the Summary after rounding (concentrations, 15% O2 values, dscfm, load, lb/hr, g/bhp-hr).
- BD-1 CO: I got 0.360, 0.374 and 0.366, average 0.367 against a limit of 0.30, over by 0.067 (22%). This matches. The other nine limits are met, as stated.
- Run windows: readings after run start through run stop give exactly 20 per run. Conditioning minutes and the BD-2 void run are excluded.
- Calibration bias correction uses the right bracketing checks for every run, including Post-R1 and Post-R2R for BD-2 Run 2R. All 20 checks are within 3% zero and 5% upscale.
- Fd from gas composition: 8,640 Mineral Point and 8,663 Beaverdale, matching my values. HHV is used for heat input and LHV for MP-2 horsepower.
- BD-2 rotary meter correction: factor about 1.49 from psig, station barometer and gas temperature, matching. BD-1 totalizer difference x 3 is correct.
- MP-2 sensitivity note: NOx reaches 0.50 at a BSFC of 8,300, 11% above Table 1. Confirmed.
- Field sheet, certificate, Table 1 and log values compared with the inputs: no transcription errors. Log row numbers match the CSVs.
- Full recalculation in LibreOffice: no errors and no differences from stored values. Formulas are live from Summary to log.
- Layout: Summary is set to one landscape page and is readable. The calc tab for each engine, both fuel/Fd tabs, constants and logs are all present.
- Claims in the message (90% of limit, 49% fuel volume increase, MP-1 about 1% above BSFC, catalyst and air-fuel ratio notes) all check against the files.

Inspector 2:

- Recalculated all five engines independently from the raw field sheets, logs and gas certificates (run windows, 7E-5b correction, 15% O2, Fd, flow, lb/hr, g/bhp-hr). Every run value and three-run average matches the workbook to within rounding; the only difference is about 0.002% in Fd, from using the certificate molecular weight.
- BD-1 CO: I get 0.360, 0.374 and 0.366 g/bhp-hr, average 0.367 against 0.30. That is over by 0.07 (22%), as stated. The other nine limits are met.
- Fd: I get 8,640 dscf/MMBtu for Mineral Point and 8,663 for Beaverdale, using real-gas molar volume at 14.73 psia and 60 °F. Both match.
- Traps in the inputs were handled correctly: MP-2 power uses LHV and the Table 1 BSFC, BD-2 rotary meter volumes are corrected for pressure and temperature with the station barometer (about 1.49x), BD-1 uses totalizer differences, and BD-2 Run 2R replaces the voided run with the Post-R1 check as its bracket.
- Compared both log tabs with the CSVs cell by cell. All readings and row numbers match; only the 'Folder' header text was moved, which does no harm. Each of the 15 runs picks up exactly 20 readings.
- Checked typed-in field sheet values, calibration values, gas composition, Table 1 limits, BSFC and constants against the sources. No transcription errors found.
- Recalculated the whole workbook in LibreOffice. No cell changed from its stored value and there were no error cells.
- Traced the Summary formulas to the engine tabs, log, fuel and limits tabs. They are live and point to the right cells, and rounding follows protocol section 5.
- Checked the message's claims: 20 of 20 calibration checks pass, MP-2 is at 90% of its NOx limit with about 11% BSFC margin, MP-1 heat rate is about 1% above Table 1, and the BD-1 AFR and catalyst notes match the field sheet. All are true.
- Viewed the Summary, MP-2, BD-2, Mineral Point fuel, limits and Beaverdale log page images. The Summary fits on one page with the exceedance highlighted, and the pages are readable.
- Checked that everything requested is there: summary, five engine tabs, two fuel gas / Fd tabs, analyzer readings and live formulas. All present.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **GPT-6.1 Terra (OpenAI): nothing**. The workbook supplies the requested run results, averages, limit comparisons, fuel calculations and traceable analyzer readings, with the exceedance clearly identified.
- **Muse Ember (Meta): nothing**. Calculations, run windows, fuel bases, Fd and MP-2/BD-2 treatments verified against protocol and sources; BD-1 CO exceedance is clearly flagged on the one-page live-formula Summary ready for the Friday call and GP-5 file.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Fd from each fuel gas analysis (mol % converted to weight %, HHV converted to Btu/lb, Eq. 19-13): Mineral Point about 8,640 dscf/MMBtu (GCV about 23,400 Btu/lb), Beaverdale about 8,660 dscf/MMBtu (GCV about 23,030 Btu/lb).
   - The work **agrees**
2. MP-1 three-run average: NOx 0.43 g/bhp-hr (limit 0.50), CO 15.0 ppmvd @ 15% O2 (limit 47); NOx 1.21 lb/hr, CO 0.36 lb/hr, CO 0.13 g/bhp-hr, exhaust about 2,640 dscfm, 93% load. Passes.
   - The work **agrees**
3. MP-2 three-run average: NOx 0.45 g/bhp-hr, CO 18.1 ppmvd @ 15% O2; NOx 1.31 lb/hr, CO 0.44 lb/hr, about 2,630 dscfm. Power of about 1,316 bhp (95% load) is metered fuel x LHV / 7,480 Btu/bhp-hr because there is no panel reading. Passes.
   - The work **agrees**
4. MP-3 three-run average: NOx 0.41 g/bhp-hr, CO 24.1 ppmvd @ 15% O2; NOx 1.97 lb/hr, CO 0.89 lb/hr, about 4,980 dscfm, 92% load. Passes.
   - The work **agrees**
5. BD-1 three-run average: CO 0.37 g/bhp-hr against a limit of 0.30, over by about 0.07 g/bhp-hr (22%), with all three runs over (0.36, 0.37, 0.37); CO 1.02 lb/hr. NOx 0.12 g/bhp-hr (limit 0.20) passes, 0.33 to 0.34 lb/hr; about 1,590 dscfm. This is the only exceedance.
   - The work **agrees**
6. BD-2 three-run average (Runs 1, 2R and 3; Run 2 void): NOx 0.57 g/bhp-hr (limit 1.00), CO 1.02 g/bhp-hr (limit 2.00, 1.01 to 1.02 with rounding of constants); NOx 0.22 lb/hr, CO 0.38 lb/hr, about 227 dscfm, 84% load. Passes.
   - The work **agrees**
7. BD-2 fuel: rotary meter acf corrected to 14.73 psia and 60 F using gauge pressure plus 27.68 in. Hg barometer (13.60 psia) and meter temperature, giving about 1,415, 1,397 and 1,424 scfh for Runs 1, 2R and 3.
   - The work **agrees**
8. All pre- and post-run calibration checks meet the 3% zero and 5% upscale criteria, so all 15 valid runs count.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
