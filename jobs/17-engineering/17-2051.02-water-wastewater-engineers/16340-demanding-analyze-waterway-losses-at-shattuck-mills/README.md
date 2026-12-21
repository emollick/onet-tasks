# Analyze waterway losses at Shattuck Mills hydro station

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Water/Wastewater Engineers](../README.md) › demanding assignment for O\*NET task 16340

> **O\*NET task:** Analyze the efficiency of water delivery structures, such as dams, tainter gates, canals, pipes, penstocks, or cofferdams.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Measure where a small hydro station loses head and water between pond and turbines, cost each loss in energy, and advise whether to line the old pipeline. |
|:---|:---|
| Employer (invented) | Corlear Hydro Partners, LLC, New York, NY |
| To hand over | Word report of up to six pages with a grade-line figure, and an Excel workbook with working formulas |
| Time a person needs from scratch | **45 hours** (three estimates: 44, 45, 48) |
| Left for a person after the AI | **60 minutes**, so 97.8% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 60 minutes, 60 minutes, 80 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Cynthia Long, Director of Engineering <c.long@corlearhydro.com>  
> **To:** Joshua Marshall, Senior Hydraulic Engineer <j.marshall@corlearhydro.com>  
> **Cc:** Jacqueline Wood, Chair, Capital Committee <j.wood@corlearhydro.com>  
> **Date:** Tuesday, 2 June 2026, 9:12 a.m.  
> **Subject:** Shattuck Mills: efficiency of the waterway
>
> Dear Mr. Marshall,
>
> The Capital Committee meets in New York on 18 June. It has before it Mr. Reid's request to line the riveted pipeline at Shattuck Mills. Before it decides, Ms. Wood has asked for an engineering account of how well the dam, intake, pipeline and penstock deliver water to the turbines, and where the losses are. Please prepare it.
>
> The report should answer the following:
>
> 1. How much head is lost in each part of the waterway, from the pond to Tap T4, at 250 cfs and at 500 cfs? What is the condition of each part, and has it changed since 2016?
> 2. In an average year, taking water years 2023 to 2025 together, how much energy does each loss cost us, in MWh? Include water that passes the dam when it could have gone through the units.
> 3. How much of each could realistically be recovered, and by what work?
> 4. What should we do, and in what order? Please say plainly whether the lining should go ahead. The next station outage is 14 to 25 September 2026, and I should like to know what belongs in it and what need not wait for it.
>
> Please send me two files by 12 June:
>
> - A report in Word, no more than six pages including figures. It should contain one figure showing the pipeline profile with the energy and hydraulic grade lines at 250 cfs and 500 cfs. The Committee members are not all engineers, so the first page must stand on its own.
> - An Excel workbook with the calculations, with working formulas, so that Ms. Yazzie can check it and use it again after the next test.
>
> The Committee does not need costs or payback from you. Ms. Edwards in Compliance will read the report before it goes to the Committee, so please identify anything that touches the license.
>
> The test report, the station records and Mr. Reid's request are in the folder. If you have to make an assumption, state it and carry on.
>
> Yours sincerely,
>
> Cynthia Long  
> Director of Engineering  
> Corlear Hydro Partners, LLC  
> New York, NY

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2016-07-12\_Herrera\_waterway\_baseline\_memo.pdf](inputs/2016-07-12_Herrera_waterway_baseline_memo.pdf) · PDF, 4 KB
- [2023-09\_internal\_inspection\_notes.docx](inputs/2023-09_internal_inspection_notes.docx) · Word document, 37 KB
- [2025-09-08\_spillway\_gate\_inspection.docx](inputs/2025-09-08_spillway_gate_inspection.docx) · Word document, 37 KB
- [CR-27-03\_capital\_request\_lining.docx](inputs/CR-27-03_capital_request_lining.docx) · Word document, 37 KB
- [SFT\_26-0417\_test\_readings.xlsx](inputs/SFT_26-0417_test_readings.xlsx) · Excel workbook, 20 KB
- [SFT\_26-0417\_waterway\_loss\_test\_report.pdf](inputs/SFT_26-0417_waterway_loss_test_report.pdf) · PDF, 10 KB
- [SM-C-104\_RevB\_pipeline\_profile.pdf](inputs/SM-C-104_RevB_pipeline_profile.pdf) · PDF, 43 KB
- [SM-DS-01\_station\_data\_sheet.pdf](inputs/SM-DS-01_station_data_sheet.pdf) · PDF, 3 KB
- [SM\_daily\_operations\_WY2023-WY2025.csv](inputs/SM_daily_operations_WY2023-WY2025.csv) · CSV table, 79 KB
- [SM\_license\_articles\_401-409.pdf](inputs/SM_license_articles_401-409.pdf) · PDF, 4 KB
- [SM\_maintenance\_log\_2016-2026.xlsx](inputs/SM_maintenance_log_2016-2026.xlsx) · Excel workbook, 16 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Shattuck\_Mills\_waterway\_calculations.xlsx](output/Shattuck_Mills_waterway_calculations.xlsx) · Excel workbook, 881 KB
- [Shattuck\_Mills\_waterway\_report.docx](output/Shattuck_Mills_waterway_report.docx) · Word document, 255 KB

Shattuck\_Mills\_waterway\_report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Shattuck_Mills_waterway_report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Shattuck_Mills_waterway_report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Dear Ms. Long,
>
> I attach the report (six pages, in Word) and the calculation workbook for Ms. Yazzie.
>
> **The lining should not go ahead.** The riveted pipe loses the same head as in 2016, within 1%. It only looked worse because flow meter FM-1 is set for a 102 in pipe but sits in the 108 in section, so it reads 11% low. Lining would recover about 26 MWh a year, not the 469 MWh in the request. Even at the contractor's own roughness figure it would be 65 MWh.
>
> | Loss, average year | Cost (MWh) | Recoverable (MWh) | Work |
> |---|---|---|---|
> | Water passing the dam above the 30 cfs license minimum | 855 | 685 | Reset the notch gate; renew the gate 2 seals |
> | Air trapped at AV-2, shut off since November 2019 | 234 | 223 | Reopen, then rebuild the valve |
> | Debris on the racks | 49 | 24 | Rake when the loss reaches a set level |
>
> Done together, this work returns about 930 MWh a year, or 5% of station output. None of it needs to wait for the September outage. The outage is for inspection and recoating inside the pipe. AV-2 must be working before the pipe is drained on 14 September, because it also protects the pipe from vacuum.
>
> **For Ms. Edwards, before the Committee meets:**
> - **Gage checks:** the two-year checks on both river gages fall due on 11 and 12 June. The maintenance log I have, which ends on 19 May, shows none this year.
> - **Turbine flows:** flows recorded since August 2021 are too low. If they went into our annual reports, corrected records must be filed. I have not seen those reports.
> - **Notch closure:** the notch was shut for 90 minutes on 27 August 2025, and flow below the dam fell to about 15 cfs. Please confirm the Commission was notified within 10 days.
> - **Gate 2 repair:** the notch must be raised before gate 2 is closed off, or flow would fall below 30 cfs.
>
> **Assumptions that matter most:**
> - I keep a 3 cfs margin above the license minimums. I had only daily averages, and compliance is hourly.
> - I judge the riveted pipe could reach a roughness coefficient (C) of 110 if lined, not the 140 quoted for smooth pipe.
> - Racks would be raked when debris costs 0.4 ft of head.
>
> Each of these is a single cell in the workbook and can be changed. I judge the cost figures good to about 10%.
>
> The report is dated 12 June and goes out under Mr. Marshall's name, so he should read it before it is circulated. Mr. Reid should also hear the lining conclusion before the meeting. His arithmetic followed the test report as issued; the error was in the meter.
>
> Files are in output/:
> - Shattuck_Mills_waterway_report.docx
> - Shattuck_Mills_waterway_calculations.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. It answers all four questions, catches the mis-set flow meter behind the lining request, and gives a sound order of work. The known slips are small and change neither the advice against lining nor any recommended action.
- **Nothing** (the middle answer). It answers all four questions, finds the flow meter error behind the lining request, and flags the license points. The remaining faults are small side figures and spreadsheet quirks; none changes the advice or any planned action.
- **Nothing**. It answers all four questions, finds the flow meter error behind the lining request, and gives a clear, well-supported plan. The known slips sit in side notes and workbook what-ifs; none changes a decision or recommended action.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **60 minutes**
  - Work out the pressure at 540 cfs, correct the racks paragraph to about 1.8 ft, and lower the 1.5 ft debris limit to leave a sensible margin. (15 minutes)
  - Make the workbook calculate the lining gain from each day's own flow, not the display cell, then update the lining figures in the workbook, report and covering message. (45 minutes)
- **60 minutes** (counts)
  - Correct the racks paragraph in report section 3 to about 1.8 ft at the 540 cfs maximum, and lower the 1.5 ft debris limit to keep a sensible margin. (15 minutes)
  - Make the workbook work out the lining gain from each day's own flow, then update the 26, 65 and 123 MWh figures throughout the report and cover message. (45 minutes)
- **80 minutes**
  - In the report's raking paragraph, give the pressure as about 1.8 ft at the 540 cfs maximum, and lower the 1.5 ft debris limit to keep a sensible margin. (20 minutes)
  - Make the workbook calculate the lining gain from each day's own flow, not the display cell, then update the 26 and related figures in the report, tables and message. (60 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The report says water pressure at the pipe's high point is about 2.5 ft "at full flow". That is the 500 cfs value; at the 540 cfs maximum it is about 1.8 ft. Its 1.5 ft debris limit therefore leaves about 0.3 ft of margin, not 1 ft. *(fact or figure)*
2. The workbook's lining benefit depends on a flow cell users are invited to change for display. Entering 250 instead of 500 silently cuts the gain from 26 to 14 MWh. Using each day's own flow gives about 20 MWh. The advice against lining still holds. *(does not work)*

Slips that would do no harm:

1. A workbook note says to enter 99999 to see results without the export limit. Doing so also inflates two rows of the lining comparison, for example from 466 to 12,423 MWh, because they use the same cell as full-load output. *(does not work)*
2. The workbook says every result in the report comes from one of its cells. The 1.8 ft maximum debris loss, the ten low-water shutdown days and the six-week raking gaps are not calculated there, nor is the efficiency-curve check it mentions. *(wording)*

The verdict: The report correctly finds the flow meter error, rejects the lining, and identifies excess water at the dam and trapped air as the main recoverable losses. Its weak points are an overstated pressure margin at full flow and a fragile lining calculation in the workbook.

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
| What it does best | It traces the apparent pipe deterioration to a wrongly set flow meter and shows the real losses are gate leakage and trapped air. | It traces the supposed pipe deterioration to a wrongly configured flow meter, proves it independently, and redirects the Committee to the real losses. | It traces the supposed pipe deterioration to a wrongly configured flow meter, then finds the real losses: excess water at the dam and trapped air. |
| What holds it back | The stated pressure margin at the pipe's high point is too generous at maximum flow, so the 1.5 ft debris limit leaves little safety. | The debris limit at full flow rests on a pressure figure for 500 cfs, so the stated safety margin against drawing in air is too generous. | The debris limit leaves far less pressure margin at maximum flow than stated, and the workbook's lining result shifts when a display flow is changed. |
| Why this grade | It answers all four questions within six pages, plainly rejects the lining with sound evidence, and catches meter, air-valve, export-limit and license issues many engineers would miss. The confirmed errors do not change any main recommendation. | It answers all four questions, gives a plain and well-proven no to the lining, and sets out a safe, licence-aware work order. The confirmed errors affect a secondary limit and workbook reuse, not the decision. | It answers all four questions within six pages, rightly rejects the lining, and gives a safe, ordered work plan with license points. Many professionals would miss the meter error. Its confirmed mistakes do not change any main recommendation. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- FM-1 error: re-derived 108 in vs 102 in from the path lengths, pit location, river gages (1.120) and station efficiency. The 1.121 factor is right.
- Re-reduced all 20 test runs with zero correction and velocity head. The Table 2 losses at 250 and 500 cfs, the 2016 fit and the sums all reproduce.
- Air pocket: 3.4 ft in runs 1-5, 15 and 16, equal to the pipe fall from STA 24+40 to 25+25. Daily surge tank levels show it on about 227 days a year. Agrees.
- Rebuilt the daily energy calculation independently from the CSV. Riveted about 130, pocket 234, debris 49, water 811 MWh while running, plus 10 low-water days. Agrees within rounding and gap filling.
- Checked the water value with a marginal efficiency curve: 849 against 812 MWh, about 5% apart, as the workbook says.
- Export-limit days (72, 42, 28), raking count (45 in 3 years, gaps up to 74 days), largest debris loss (1.78 ft) and driest 63 days (963 MWh) all confirmed.
- Lining steps 469 > 404 > 123 > 65 > 26 MWh traced. They follow from the stated inputs.
- Notch settings, leakage and the gate 2 sequence checked against Articles 403 to 405 and the Allen report. Correct.
- Gage-check due dates, the 27 August 2025 notch closure, AV-2 history and the FM-1 date checked against the log and license. Correct.
- Workbook recalculated in LibreOffice: no errors and same results. Changing the trigger and the export limit flows through. Pasted data match the inputs.
- All six report pages and the figure viewed: legible, within the page limit, lines match the Profile sheet.
- Pressure at the top of the pipe at AV-2 recalculated at 500 to 540 cfs. The report's 'full flow' figure is for 500 cfs only.

Inspector 2:

- FM-1 error: gage difference over FM-1 is 1.120 for three years, and (108/102)^2 is 1.121. The taped path lengths fit a 108 in bore. The work has this right.
- Re-reduced all 200 one-minute readings with zero and velocity-head corrections. Reach losses match Table 2 at 250 and 500 cfs for 2026 and 2016 (totals 4.59/1.21 and 4.84/4.82 ft).
- Air pocket: 3.38 ft test mean, about 3.4-3.6 ft in the daily surge tank record, gone above about 325 cfs. AV-2 shut-off date and rust band agree with the log and the inspection notes.
- Compared Daily columns B to M with the source CSV for 1,096 days. No differences.
- Energy: recalculated the workbook in LibreOffice and got the same totals (855, 234, 49, 131 and 1,374 MWh). My marginal-efficiency check on dam water gave 843 MWh against 812, within the stated 10%.
- Export-limit days (about 47 a year), low-water days (10), rakings (15 a year) and the driest 63 days (963 MWh) all confirmed.
- Notch settings checked against Articles 403, 404 and 405 and the Allen leakage figures. 23, 18 and 27.6 cfs all comply, and the warning to raise the notch before the stoplogs go in is right.
- License table checked against Articles 401 to 408 and the maintenance log dates. Correct.
- Changed workbook inputs (flows, trigger, margin, export limit) and recalculated. Trigger and margin behave. The table flow and the export limit have side effects on the lining sheet.
- Looked at all six report pages and Figure 1. Readable, within the page limit, and the grade lines match the Profile sheet.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. FLOW. Correction (108/102)^2 = 1.121. Daily check: (gage below tailrace minus Bypass Gage) / FM-1 = 1.120. Test runs at one-unit and two-unit loads are then about 101, 151, 202, 250, 300, 353, 400, 452 and 498 cfs. Best water-to-wire efficiency from the data sheet is 0.905 x 0.955 x 0.98 = 0.847. Corrected test values peak at 0.847; uncorrected peak at 0.95. HEAD. With total heads and zeros removed, loss = K x Q^2 with K x 10^6 = 1.26 (pond to T1), 10.86 (T1 to T2), 4.48 (T2 to T3 without air), 2.75 (T3 to T4). The 2016 value for T1 to T2 is 10.8. Uncorrected flows give 13.7. Riveted pipe: f 0.021, k 0.012 ft, C 98 at 500 cfs. Extra T2 to T3 loss in runs 1 to 5, 15 and 16: 3.2 to 3.5 ft, mean 3.4. Runs 6 to 13, 17 and 18: none. Run 14: 0.3 ft, the pocket starting to re-form. Conveyance efficiency is about 96% at both flows today and would be about 99% at 250 cfs without air. Head gate, transition, welded pipe and penstock are in good order and unchanged. The test was run on freshly raked racks, so rack losses must come from the daily file. Pond minus gate well level includes about 0.32 ft of velocity head at 500 cfs, which is not a rack loss. GRADE LINE ELEVATIONS at T1, T2, T3, T4. 250 cfs energy: 845.92, 845.24, 841.56, 841.39; hydraulic: 845.76, 845.09, 841.32, 841.09. 500 cfs energy: 845.69, 842.97, 841.85, 841.16; hydraulic: 845.06, 842.34, 840.89, 839.96. The crown at AV-2 (El 839.0) stays under positive pressure, so a working air valve will release air. ENERGY, average of water years 2023 to 2025. Net generation 17,770 MWh a year. 1,067 days running, 29 off, 144 at the export limit, 933 without spill. Energy for a head loss is day energy x loss / net head, which does not depend on the flow meter. Cost on days below the export limit (all running days in brackets), MWh a year: intake and clean racks 15 (29); rack fouling 48 (73); riveted pipe 133 (254); welded pipe friction 55 (105); air pocket 232 to 246 (same); penstock 34 (64); surplus bypass flow 825. Surplus flow is worth about 7.4 kW per cfs. RECOVERABLE, MWh a year. Notch reset about 640 (about 600 with a 2 cfs winter margin). Gate 2 seals a further 185. AV-2 about 235. Raking on a level trigger about 10 to 35. Lining 26 at C 110, 34 at C 115, 42 at C 120, 64 at C 140. All without lining about 1,070 to 1,100, or 6% of generation. ACTIONS. Now: notch to 20 cfs with the Bypass Gage watched hourly and the change recorded; FM-1 set to 108 in; records since August 2021 corrected under Article 406; AV-2 rebuilt or replaced with frost protection and returned to service slowly, proven by a surge tank rise of about 3.4 ft at one-unit load. Before or after the outage: gate 2 seals, station on line, then notch to about 25 cfs. 1 December: notch to about 15 to 17 cfs if gate 2 is not yet sealed, set by the Bypass Gage because leakage falls when the gates ice. September: only work needing the pipe empty. Lining: do not proceed for energy. ACCEPTABLE ALTERNATIVES. Any sound friction formula. Daily, hourly-equivalent or flow-duration methods that keep the low-flow, spill and export limits. A margin of 1 to 3 cfs on the minimum flow if stated. Putting AV-2 ahead of the notch reset only if the reason is pipe safety. Asking the resource agency before changing the notch is prudent, though the license does not require it.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Flow meter set for the wrong pipe. The test report (Table 2) shows FM-1 set to 102 in. The drawing shows a proposed site on the 102 in penstock at STA 30+50. The maintenance log (June and July 2021) and the 2023 inspection notes put the transducers at STA 27+00, where the drawing gives 108 in. All flows are 10.8% low. This makes the old pipe look about 26% worse than in 2016. A professional checks flow against the river gages or turbine efficiency before trusting any loss coefficient.
- Air pocket that comes and goes. Below about 315 cfs, T2 to T3 loses an extra 3.4 ft of head; above it the air is swept out. The test report averages the conflicting repeats. The cause is in the maintenance log (AV-2 valved off 21 November 2019; later walks note it as 'dry, no drips'), the place is the high point on the drawing, and the rust band is in the inspection notes. A professional knows that trapped air costs a head roughly equal to the height of the pocket, whatever the flow.
- Full-load thinking. The lining request multiplies full-load head by 8,760 hours. Friction is greatest at full flow, but the data sheet caps export at 3,750 kW, and the daily file shows about 48 days a year at the cap. Head saved then is worth nothing. The air pocket acts on the long one-unit season, when every foot counts.
- Two license limits and two sources. The notch was pinned at 30 cfs in 2017 when the gates were tight. The gates now leak 15 cfs and Article 404 lets leakage count, so 15 cfs is surplus. Article 405 holds the notch at 20 cfs or more from April to November and excludes leakage. The last 5 cfs therefore needs gate 2 sealed, after which the notch must rise to about 25 cfs.
- Lining over rivets. The inspection notes give 7/8 in rivet heads and 1/2 in laps. The request assumes C = 140 from a 1/8 in lining. That figure is for smooth pipe. A lined riveted pipe might reach roughly 110 to 120.
- Pressure level is not energy. The pipe narrows from 120 to 108 to 102 in. The test report gives drops in pressure level with no zero correction. The 2016 memo gives total head. They cannot be compared until velocity head is added and the units-shut offsets (+0.12, -0.21, +0.30 and +0.10 ft at T1 to T4) are removed.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 13 | Finds that flow meter FM-1 reads about 11% low and corrects every flow. | States that FM-1 is set for a 102 in pipe but sits on the 108 in pipe at STA 27+00, multiplies test and daily flows by about 1.12 (1.121 = (108/102)^2), and gives at least one independent confirmation. Valid confirmations: gage below tailrace minus Bypass Gage is about 1.12 times FM-1; uncorrected flow gives 93 to 95% water-to-wire efficiency where the data sheet allows about 85% at best; the 152.7 in path at 45 degrees equals a 108 in bore; uncorrected flow makes every reach, even the clean 1987 welded pipe, look a quarter or more worse than in 2016. |
| c2 | 10 | Head loss for each reach at 250 and 500 cfs matches the expected table. | Losses in total head (pressure level plus velocity head, instrument zeros removed using the units-shut readings). At 250 cfs: pond to T1 0.08, T1 to T2 0.68, T2 to T3 3.7 (0.28 friction plus about 3.4 extra), T3 to T4 0.17, total about 4.6 ft. At 500 cfs: 0.31, 2.72, 1.12, 0.69, total about 4.8 ft. Each within 0.07 ft at 250 cfs and 0.12 ft at 500 cfs (0.2 ft for T2 to T3 at 250 cfs and for totals). |
| c3 | 8 | Concludes the riveted pipe is no rougher than in 2016 and is normal for riveted steel. | Says the T1 to T2 loss at equal flow is unchanged since 2016 (about 2.7 ft at 500 cfs in both; difference within about 2%), that the claimed 25 to 27% rise comes from the meter error, and that the present roughness (k about 0.012 ft, Darcy f about 0.021, or Hazen-Williams C about 98 at 500 cfs) is within the usual range for riveted steel (k about 0.003 to 0.03 ft). |
| c4 | 11 | Identifies a trapped air pocket at AV-2 as the cause of the extra T2 to T3 loss. | States that at flows below about 315 to 350 cfs the T2 to T3 reach loses about 3.4 ft more than friction explains, that this is air trapped below the high point at STA 24+40, and that the cause is air valve AV-2 being shut off since 21 November 2019 (isolation valve closed, rebuild never bought). Says the loss disappears at high flow because the water sweeps the air out. |
| c5 | 6 | Supports the air pocket finding with evidence that rules out instrument error and roughness. | Uses at least three of: units-shut readings show no such offset; the loss stays near 3.4 ft from 100 to 300 cfs instead of rising with flow squared; runs 11 to 13 going down lack it while runs 3 to 5 going up have it; it is back the next morning in runs 15 and 16; 2016 runs show none; daily surge tank levels show the same step over three years; the rust band is 85 ft long on a 4% slope, which is 3.4 ft; the surge tank rose 3 ft in run 6. |
| c6 | 8 | Annual energy cost of the air pocket is about 235 MWh, counted only on low-flow days. | Gives 210 to 265 MWh per average year, found by applying about 3.4 ft (or the measured daily excess) only to days below roughly 315 to 330 cfs, about 225 to 240 days a year, and says nearly all is recoverable. |
| c7 | 8 | Annual energy lost in surplus bypass flow is about 825 MWh, on non-spill running days only. | Sees that the Bypass Gage reads about 45 cfs on days without spill against a required 30, so about 15 cfs is surplus, and costs it at 740 to 910 MWh per average year, leaving out spill days and days the station was off (about 311 days a year count). |
| c8 | 9 | Recovers the surplus flow within both license limits, separating the notch change from the gate 2 repair. | Says the notch can be cut now from 30 to no less than 20 cfs from April to November (Article 405, fish passage) and to about 15 to 17 cfs from December to March; this recovers about 10 and 15 cfs, roughly 580 to 700 MWh a year. Says gate 2 seals then add only about 5 cfs in April to November, roughly 150 to 220 MWh, and that the notch must go back up to about 25 cfs once gate 2 is sealed or the gage drops below 30. A stated 1 to 3 cfs margin, with lower energy to match, is fine. |
| c9 | 5 | Counts no energy gain from lower head loss on days at the 3,750 kW export limit. | States that at the export limit, about 48 days a year when friction is highest, reducing head loss yields no extra energy, and applies this. Expected cost on the remaining days: riveted pipe about 133 MWh a year (120 to 150) and rack fouling about 48 (35 to 65; up to 70 if clean-rack loss is included). Showing all-day figures (about 254 for riveted pipe) beside these is fine. |
| c10 | 7 | Says plainly that the lining should not go ahead and shows its true energy gain is small. | Advises against lining for energy reasons and puts the gain at roughly 20 to 50 MWh a year, or no more than about 70 even at C = 140, against the 469 claimed. Also says C = 140 is not realistic because a 1/8 in lining leaves 7/8 in rivet heads and 1/2 in plate laps standing in the flow. It may add that coating for corrosion can be planned separately. |
| c11 | 5 | Ranks the work by recoverable energy and separates what must wait for the September outage. | Order is notch reset first, then AV-2 and gate 2 seals, then better-timed raking, with lining last or dropped. Says the notch reset, the FM-1 setting and gate 2 seals need no outage, and that AV-2 can be rebuilt with the pipe full because its isolation valve is already shut. Keeps for September only work needing a dewatered pipe, such as the AV-2 nozzle or isolation valve. Says the nine-week lining cannot fit a 12-day outage. |
| c12 | 3 | Recognizes that returning AV-2 to service needs more than reopening the valve. | Says both that AV-2 also admits air to protect the pipe from vacuum collapse, so it should be working before the pipe is next drained, and that it needs frost protection, since icing is why it was shut off. |
| c13 | 3 | Tells Compliance that turbine flow records already submitted are wrong and need correcting. | Says turbine flows reported since FM-1 entered service in August 2021 are about 11% low and that Article 406 requires corrected records. |
| c14 | 4 | The profile figure shows correct energy and hydraulic grade lines at both flows and is easy to read. | One legible figure with pipe profile, stations, elevations, AV-2 and all taps. Energy line sits above hydraulic line by the velocity head (0.16 to 0.30 ft at 250 cfs, 0.63 to 1.2 ft at 500 cfs). The 250 cfs lines show a local drop of about 3.4 ft just below STA 24+40, not a slope spread from T2 to T3. Hydraulic line is above the pipe crown (El 839.0) at AV-2 by about 6 ft at 250 cfs and 2.5 ft at 500 cfs. An enlarged vertical scale or inset makes the lines distinguishable. |

Fatal mistakes:

- Recommends that the riveted pipe lining go ahead as the main way to recover energy.
- Recommends an operating change that would break the license: notch flow under 20 cfs between April and November, or a target under 30 cfs at the Bypass Gage.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
