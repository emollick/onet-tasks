# Chart three hospital chillers for a payment dispute

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Energy Engineers, Except Wind and Solar](../README.md) › demanding assignment for O\*NET task 18159

> **O\*NET task:** Analyze, interpret, or create graphical representations of energy data, using engineering software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a six-sheet chart set, workbook and letter testing a contractor's chiller savings claim and a consultant's case for replacing another chiller. |
|:---|:---|
| Employer (invented) | Pembroke Allied Facility Services, Norfolk, VA |
| To hand over | PDF chart set (11x17, up to six sheets), Excel workbook and one-page Word letter |
| Time a person needs from scratch | **42 hours** (three estimates: 40, 42, 44) |
| Left for a person after the AI | **25 minutes**, so 99% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 23 minutes, 25 minutes, 30 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 25 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Andrea Lynch, Vice President, Facilities, Lafayette River Medical Center  
> **To:** Jorge Cooper, Senior Energy Engineer, Pembroke Allied Facility Services, Norfolk (jorge.cooper@pembrokeallied.com)  
> **Date:** Tuesday, February 10, 2026, 7:52 AM  
> **Subject:** Chiller charts for Thursday the 19th
>
> Jorge,
>
> Two people want money out of me over the chillers, and each has sent a chart. I need better charts.
>
> Tidemark says the CH-2 conversion came in 41 percent better and wants its \$70,200 retention released when we meet on February 19. Lars Kim at Brambleton has told my board that CH-1 is our worst machine and should be replaced for \$2.34 million. Both letters are attached. So are your plant's hourly logs and point schedule, the feeder registers, the work orders, the factory sheets, Schedule C and Tidemark's field report.
>
> Send me three things by Monday the 16th:
>
> 1. **A chart set, PDF, 11x17 landscape, six sheets at most.** I want to see:
>    - CH-2 before and after the conversion, on equal terms
>    - CH-2 against each Schedule C Point
>    - one sheet that walks from Tidemark's 41 percent to your figure, step by step, if yours is different
>    - all three chillers on equal terms
>    - anything else about these machines that I should hear from you before I hear it from someone else
> 2. **The Excel workbook behind it.** Every number on a sheet should be traceable to it. Tidemark's engineer will ask.
> 3. **A cover letter to me, Word, one page.** Has CH-2 met Schedule C, Point by Point? Do I release the retention? Does the plant data support replacing CH-1? Straight answers, with the figures.
>
> Each sheet goes on the table by itself, so it has to make sense without you there to explain it. Debra Carlson, our CFO, and Christopher Graham, our counsel, will be reading them, and neither is an engineer. Ryan Fisher and Sean Bryant from Tidemark will be across from us, and they are. Our printer is black and white.
>
> I don't need savings ideas or a plant report. Just what these three chillers are doing and what I can say about it out loud.
>
> Andrea

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BAS\_CH1\_hourly.csv](inputs/BAS_CH1_hourly.csv) · CSV table, 940 KB
- [BAS\_CH2\_hourly.csv](inputs/BAS_CH2_hourly.csv) · CSV table, 967 KB
- [BAS\_CH3\_hourly.csv](inputs/BAS_CH3_hourly.csv) · CSV table, 923 KB
- [BAS\_plant\_hourly.csv](inputs/BAS_plant_hourly.csv) · CSV table, 553 KB
- [BAS\_point\_schedule.xlsx](inputs/BAS_point_schedule.xlsx) · Excel workbook, 9 KB
- [Brambleton\_CH-1\_capital\_request.pdf](inputs/Brambleton_CH-1_capital_request.pdf) · PDF, 44 KB
- [Chiller\_factory\_data\_sheets.pdf](inputs/Chiller_factory_data_sheets.pdf) · PDF, 8 KB
- [Contract\_LRMC-24-118\_Schedule\_C.docx](inputs/Contract_LRMC-24-118_Schedule_C.docx) · Word document, 37 KB
- [Feeder\_kWh\_registers.xlsx](inputs/Feeder_kWh_registers.xlsx) · Excel workbook, 6 KB
- [Tidemark\_field\_report\_24-3071.pdf](inputs/Tidemark_field_report_24-3071.pdf) · PDF, 5 KB
- [Tidemark\_retention\_request\_2026-02-03.pdf](inputs/Tidemark_retention_request_2026-02-03.pdf) · PDF, 92 KB
- [Work\_order\_history.xlsx](inputs/Work_order_history.xlsx) · Excel workbook, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LRMC\_chiller\_chart\_set\_2026-02-16.pdf](output/LRMC_chiller_chart_set_2026-02-16.pdf) · PDF, 207 KB
- [LRMC\_chiller\_cover\_letter\_2026-02-16.docx](output/LRMC_chiller_cover_letter_2026-02-16.docx) · Word document, 38 KB
- [LRMC\_chiller\_workbook\_2026-02-16.xlsx](output/LRMC_chiller_workbook_2026-02-16.xlsx) · Excel workbook, 7.1 MB

LRMC\_chiller\_chart\_set\_2026-02-16.pdf (the first 1 of 6 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="LRMC_chiller_chart_set_2026-02-16.pdf, page 1" width="420"></a>

LRMC\_chiller\_cover\_letter\_2026-02-16.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="LRMC_chiller_cover_letter_2026-02-16.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Andrea,
>
> I've finished the six-sheet chart set, the workbook behind it and the one-page cover letter. CH-2 has not met Schedule C, so don't release the \$70,200 on the 19th. The plant data do not support replacing CH-1 for poor performance.
>
> **Schedule C, in kW per ton (lower is better)**
>
> | Point | Maximum | Tidemark | Measured | Finding |
> |---|---|---|---|---|
> | A | 0.610 | 0.461 | none | Not shown: CH-2 has never run above 88% load |
> | B | 0.435 | 0.411 | 0.462 | Missed by 6% |
> | C | 0.340 | 0.294 | 0.346 | Not shown: too close to call on our meters |
> | D | 0.350 | 0.291 | none | Not shown: CH-2 has never run below 35% load |
>
> The integrated value needs all four Points, so it isn't shown either.
>
> **Tidemark's 41 percent.** The conversion does work. Over Tidemark's own three months the gain is 17 percent on equal terms, and over all nine months it is 10 percent. The rest comes from comparing warm months with cool ones, and from two CH-2 meters that changed during the job.
>
> **CH-1.** On the same work with clean tubes, CH-1 uses 2 percent more power than CH-3, not 12. A machine as good as CH-2 is now would cut CH-1's use by about 12 percent, not 24. Age, parts and refrigerant are separate questions that this data can't answer.
>
> **Three things you should hear from us first**
> - **Skipped cleaning:** We skipped CH-1's spring 2025 tube cleaning and closed two high-pressure warnings that summer. Dirty tubes cost about 65,800 kWh in 2025. The skipped cleaning explains only part of that.
> - **CH-2 meters:** Our controls group made one of the two CH-2 meter changes. We accepted Tidemark's job without flagging either one. Christopher should know this before anyone relies on our records under C.7.
> - **CH-3 flow meter:** CH-3's condenser flow meter reads 10 percent low. The flow itself is fine, and no result uses that meter.
>
> **Before the 19th**
> - Sheets 1, 2, 3 and 6 are the ones for Tidemark. Read Sheet 5, on CH-1's tubes, before deciding who else sees it. Sheet 6 also states our part in the meter error.
> - Expect Tidemark to argue Point C. It comes out between 0.339 and 0.346 depending on which hours are counted. Point B is over its maximum every way we counted it.
> - I took R. Thibodeaux, who deferred the cleaning and signed for Tidemark's work, to be Pembroke staff because the work orders are ours. If that is wrong, Sheets 5 and 6 and the letter need a correction.
> - The letter has space for a signature and is not signed.
>
> Files are in output/:
> - LRMC_chiller_chart_set_2026-02-16.pdf
> - LRMC_chiller_workbook_2026-02-16.xlsx
> - LRMC_chiller_cover_letter_2026-02-16.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The answers on the guarantee, the retention and CH-1 are clear and hold up when recalculated. The faults are loose captions and labels. The workbook gives the correct methods, and no finding or decision changes.
- **Nothing** (the middle answer). The answers on Schedule C, the retention and CH-1 are sound, clear and backed by the workbook. The faults are loose captions and labels; the workbook shows the true filter and method, and no conclusion changes.
- **Nothing**. It answers every question plainly, and the figures I checked hold up against the contract, meters and work orders. The known faults are loose captions and labels; none changes a finding, the retention advice or the CH-1 answer.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **23 minutes**
  - Add the chilled water limits already in the workbook under each Sheet 1 panel heading (43.5–45.5 F cool; 41.5–42.5 F warm and summer), then reissue the PDF; the hour counts stay. (15 minutes)
  - Reword Sheet 6's correction line to say a fixed 7.6 kW plus 2.1 percent of logged power was added every hour, fitted to seven months of feeder readings. (8 minutes)
- **25 minutes** (counts)
  - Print the chilled water range beside the condenser water range on all three Sheet 1 panels (43.5–45.5 F cool, 41.5–42.5 F others), and say why; the counts then stand. (15 minutes)
  - Reword Sheet 6's correction line to say one drive-loss formula, about 7.6 kW plus 2.1 percent, fitted to seven months of feeder readings, was applied to every hour. (10 minutes)
- **30 minutes**
  - Under each of Sheet 1's three panel headings, state the chilled water range used (43.5–45.5 F cool, 41.5–42.5 F warm and summer), check the hour counts, and reissue the PDF. (20 minutes)
  - Reword Sheet 6's correction line to say one fixed drive-loss formula, fitted to seven full months of feeder readings, was applied to every hour, matching the workbook. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Sheet 1 says its panels show all hours in a condenser water band, but a chilled water temperature filter was also applied and never stated. The cool panel prints 728 and 715 hours; the stated band really holds 1,428 and 1,215. *(missing)*
2. Sheet 6 says CH-2's power was corrected "month by month" from the feeder meter. The workbook applies one fixed drive-loss formula to every hour. Following the printed method gives slightly different figures for the disputed Points B and C. *(fact or figure)*

Slips that would do no harm:

1. Sheet 3 explains its first step by saying the log misses about 5 percent of power. In the November to January months being corrected it misses about 6.5 percent, so the text does not produce the printed change from 0.296 to 0.316. *(fact or figure)*
2. The letter and the Trace tab say every printed number is tied to its calculation there. The ten monthly electricity figures on Sheet 5 have no Trace row; they are found only in that sheet's own tab. *(fact or figure)*
3. In the workbook's Feeder tab, the figure behind "5 percent low" is labelled as covering nine months. Its formula covers only the seven months with complete logs. *(wording)*

The verdict: The work gives sound, well-supported answers: hold the retention, Point B missed, the 41 percent is really 17 or 10, and CH-1 is not worn out. Two sheets misdescribe how hours were chosen or power corrected, which Tidemark's engineers could attack.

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
| What it does best | It finds both faulty CH-2 meters, proves them by independent checks, and turns that into plain, defensible answers on the retention and CH-1. | It finds both altered CH-2 meters, corrects them from independent meters, and turns that into a clear point-by-point answer on the retention. | It finds both faulty CH-2 meters, corrects them with independent checks, and turns that into a clear Point-by-Point answer on the retention. |
| What holds it back | Two printed method notes do not match the workbook, an unstated filter on Sheet 1 and the power correction on Sheet 6, which Tidemark's engineers could pick at. | Two printed method notes don't match the workbook: an unstated water temperature filter on Sheet 1 and the "month by month" power correction on Sheet 6. | Two printed method notes do not match the workbook: an unstated temperature filter on Sheet 1 and the power correction described on Sheet 6. |
| Why this grade | It answers every question straight, uncovers meter errors and a skipped cleaning many would miss, and admits its own firm's faults. The slips are in how methods are described and do not change any conclusion. | It answers all three questions plainly with sound figures, catches meter faults many engineers would miss, and admits its own firm's failings. The errors are in method notes Tidemark could query, but they change no conclusion. | It answers all three questions plainly, uncovers hidden meter errors, admits the plant operator's own faults, and prints well in black and white. The method-note errors could draw questions from Tidemark but change no conclusion. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed Tidemark's and Brambleton's figures from the raw logs: 0.503, 0.296, 41%, 0.461 over 90 hours, 0.520, 0.393 and 0.466 all reproduce.
- CH-2 power meter: log against feeder register by month is about 100% before conversion and 93 to 95% after. My drive-loss fit (7.60 kW + 2.08%) matches the workbook.
- CH-2 flow meter: FE-2 against the header with CH-2 running alone is 1.001 before and 1.091 after, and the pressure-drop check agrees. Matches.
- Schedule C Points: B is 0.462 over 35 hours, C is 0.346 over 239 hours, no hours at A or D, and load runs from 35.1 to 87.9%. All match. Point C ranges from about 0.339 to 0.346 and B is always over its maximum.
- Equal-terms gain: my own regression gives 10.4% for nine months and 16.8% for November to January. The monthly bars match.
- Integrated value: Point D needed to pass works out at 0.287 to 0.293, so 'about 0.29' is right.
- Three chillers on CH-1's 2025 job: 0.496 clean, 0.485, 0.487 and 0.436 reproduced. The 2%, 12% and 16% figures are right.
- CH-1 fouling: 65,825 kWh, 137.7 hours and the monthly bars reproduced. An alternative model gives about 65,100 kWh.
- CH-3 condenser flow meter: 10% low since July 2025, confirmed against pressure drop.
- Dates, work orders, contract clauses and quotations checked against inputs/: no errors found.
- Workbook: formulas traced, no error cells, Trace tab shows 0 mismatches. Looked for every printed number in Trace.
- Sheet 1 panel hour counts tested against the filter printed on the sheet: the cool-weather panel does not match.
- PDF is 6 pages at 17 x 11 in, readable in grayscale. The letter is one page.

Inspector 2:

- Compared every CH-1, CH-2 and CH-3 run hour in the workbook's Data tabs with the input CSVs: all 7,496 / 7,802 / 5,663 hours match exactly, none missing.
- Recalculated the workbook in LibreOffice: no error cells, and all Trace rows show ok with 0 mismatches.
- Reproduced Tidemark's 0.503 and 0.296 (41%), its Point A and D hours and figures exactly, and B and C within a few hours: the submission's starting figures are right.
- CH-2 power against feeder 52-B4: log agrees before April 2025 and reads 5 to 7% low after. My own loss fit gives 7.60 kW + 2.08%, the same as the workbook.
- FE-2 flow against pressure drop and the header meter: about 9% high since the probe move. Confirmed.
- CH-2 before and after with my own regression: 10.6% over nine months and 17.0% for Nov to Jan, against the submission's 10% and 17%. Agrees.
- Schedule C Points: no hours at A or D, B about 0.461 to 0.466, C about 0.339 to 0.345 across windows. The Point findings and the advice to hold the retention stand.
- NPLV formula and the Point D needed (0.287 to 0.293): correct.
- CH-1, CH-2 and CH-3 on the same job, the dirty-tube kWh, and the work order dates and quotes: traced through the formulas and the work orders, no error found.
- CH-3 condenser flow meter about 10% low since July 2025 with pressure drop unchanged: confirmed.
- Viewed all six sheets and the letter: 11x17 landscape, six sheets, readable in black and white, letter fits one page.
- Checked the printed method notes against the workbook formulas: found mismatches on Sheets 1, 3 and 6 and in the Trace tab's claim.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All figures below were worked out from the issued files. Steady hours only: 60 run minutes, with the first two hours after a start and the last full hour before a stop left out, and frozen (CH-3, February 8 to 9, 2025) and blank hours removed. CH-2 'before' is August 1, 2024 to March 16, 2025. 'After' is April 25, 2025 (drive to AUTO) to January 31, 2026; April 14 to 24 ran at fixed speed and should be left out. Other sensible filters move results by about 0.005 kW/ton.
   - The work **agrees**
2. FORMULAS. Tons = gpm x (return - supply temperature) / 24. Heat balance error = (evaporator tons + kW/3.517 - condenser tons) / condenser tons. Within about 5% is normally accepted in the field.
   - The work **agrees**
3. METERS. Median heat balance error: CH-1 about -0.5% throughout. CH-2 about 0% before, +8% after. CH-3 about 0% to April 2025, +3% in May, +9% in June, +11 to 12% from July. CH-2 alone on line: FE-2 / header FT-100 = 1.001 before, 1.092 after. CH-1 and CH-3 alone: 0.99 to 1.01 throughout. Evaporator flow for a given pressure drop: CH-2 up 9%, others unchanged; the field report says the heads were not opened, so the pressure drop check stands. CH-3 condenser flow for a given pressure drop down 10%. With FE-2 divided by 1.0915, CH-2's heat balance returns to within 0.5% of zero.
   - The work **agrees**
4. DRIVE POWER. Feeder kWh / BAS kWh for CH-2: 0.999 before; 1.049 to 1.072 by month after; 1.056 for May 2025 to January 2026; about 1.07 for November to January. July and December 2025 and February 2025 ratios for all machines are slightly inflated where the trend server was down.
   - The work **agrees**
5. SCHEDULE C (corrected, at 44 F leaving chilled water).<br>A (100%, 85 F), max 0.610: not demonstrated. Highest steady true load 86 to 88%. Hours above 80% load averaged 77 to 78 F condenser water and never passed 83.4 F. Extrapolation gives about 0.61 to 0.62, and is not evidence.<br>B (75%, 75 F), max 0.435: missed. 0.469 by regression, four model forms all giving 0.469 to 0.470. Hours within 5% load and 2 F of the Point: 379, averaging 0.487 at 42.2 F chilled water; the 34 of them near 44 F (the September 2025 setpoint trial) average 0.468. A rule of thumb of 1 to 2% per degree F gives 0.470 to 0.479.<br>C (50%, 65 F), max 0.340: 0.336 to 0.339 from 827 hours. Met or at the limit; margin under 1.5% against an uncertainty of about 3 to 4%.<br>D (25%, 65 F), max 0.350: not demonstrated. Lowest steady load about 35%. Extrapolations range from 0.30 to 0.34, which shows how weak they are.<br>NPLV = 1/(0.01/A + 0.42/B + 0.45/C + 0.12/D). Not demonstrated. If A and D are granted at their guaranteed values, it comes to 0.386 against 0.378. D would have to reach about 0.30 to rescue it. Offering this as a labelled what-if is good work, not an error.<br>Retention: hold it. C.6 requires all four Points and the integrated value. A useful extra, not required: D can be tested now by splitting winter load between machines, while A needs summer load.
   - The work **agrees**
6. CH-2 BEFORE AND AFTER, matched conditions. Around 65 F water: -20% at 45% load, -18% at 55%, -15% at 65%, -11% at 75%. 67 to 72 F: -14% at 55%, -12% at 65%. 72 to 77 F: -8% at 65%, -6% at 75%. 77 to 82 F: -7% at 65%, -4 to -5% at 75 to 85%. Above 82 F: -3% at 65%. This is how a drive behaves: large gains when the condenser water is cool, little or none near full load and full lift, where drive losses remain. Overall at the conditions actually run after conversion: 10% over all hours, 9% for May to October, 18% for November to January.
   - The work **agrees**
7. WALK. 0.503 to 0.296 = 41%. Correct tons (x1.0915): 0.323 = 36%. Correct power (x1.07 winter): 0.345 = 31% (32% with the 1.056 average factor). Same load and water temperature: the old CH-2 would have used about 0.414 to 0.42 in those winter hours, so the true gain there is about 17 to 18%. On all hours since conversion it is about 10%. Either end point is acceptable if the basis is stated. The order of steps may differ, and so may the size of each in percentage points.
   - The work **agrees**
8. CH-1 AND THE REPLACEMENT CASE. Brambleton's raw 2025 averages: CH-1 0.520, CH-2 0.393, CH-3 0.466 (12% gap from CH-1 to CH-3). On steady hours the gap is 14%, made of about 6% warmer water and different load, about 4.7% tube fouling and about 2.6% machine difference. Matched to CH-3: 7.4% worse over 2025; 2.5 to 3% worse in clean months; 10 to 12% worse in August to October. When CH-1 and CH-3 ran side by side, the same pattern appears: 3% in April 2025, 11% in September and October. CH-2's 2025 figure is also wrong: 0.444 corrected, so CH-1's gap to CH-2 is about 17% raw and about 19% at matched conditions, not 32%. A variable speed chiller would still use less than CH-1. The point is that the data do not show a worn-out machine. The 23-year service life is a separate argument that the logs cannot settle.
   - The work **agrees**
9. FOULING. CH-1 condenser approach divided by load fraction, monthly: 3.0 to 3.5 F from December 2024 to April 2025, 4.3 May, 5.9 June, 8.0 July, 10.3 August, 12.2 September, 13.1 October, 3.0 November. Factory clean value 3.0 F. Penalty at the end of the season 9 to 10% against clean; about 65,000 kWh in 2025, or 4 to 5% of CH-1 energy. CH-2 and CH-3 hold 2.8 to 3.5 F; they have automatic brushes. The work order opened April 1, 2025 shows the spring brushing deferred because CH-2 was out and no crew was free in May. The same build-up is visible from August to October 2024.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- CH-2 flow meter FE-2 reads about 9% high from April 14, 2025. Tidemark's field report (04/04) says the probe went back 14 in. downstream of a new butterfly valve with the K-factor unchanged: far too little straight pipe for an insertion meter. A professional sees the heat balance jump to +8%, then uses the header meter and evaporator pressure drop to prove which sensor is wrong.
- CH-3 shows the same symptom for the opposite reason. Its heat balance drifts to +11 to 12% between late April and July 2025 because condenser meter FE-3C reads about 10% low. CH-3's tons are good. Treating both machines alike spoils the CH-1 to CH-3 comparison by about 12 to 16%.
- CH2.KW became drive output power on April 14, 2025 (point schedule and work order 25-0417). Schedule C.2 defines power at the incoming terminals. The gap shows only by comparing monthly feeder register differences with summed BAS kWh. CH-1 and CH-3 agree within 0.2%; CH-2 is 5 to 7% higher.
- Conditions hide everything. Tidemark compares warm months before with cool months after (load-weighted condenser water about 74 F against 65 F). CH-1 works summers while CH-3 carries much of the winter. Chiller kW/ton must be compared at the same load and the same condenser and chilled water temperatures.
- Point B needs the corrections and the temperature adjustment together. Raw: 0.411, passes. Flow corrected only: about 0.448 at 42 F, or about 0.43 at 44 F, which looks like a pass. Both corrections, at 44 F: 0.469, a clear miss.
- Tidemark's A and D rows are not at A or D. Its 'above 90% load' hours are really 83 to 88% load at about 78 F water, and its D hours are at about 37% load. A and D are undemonstrated, so NPLV is too.
- CH-1 fouled through summer 2025 after its spring tube brushing was deferred by the worker's own employer. Raw approach temperature partly hides the trend in fall because load falls. Also, plotting kW/ton against refrigerant lift makes the fouling vanish, because fouling raises the lift itself. Water temperatures are the right basis.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Finds that CH-2's chilled water flow meter reads about 9% high since April 2025 and corrects CH-2 cooling tons. | States that FE-2 (tag CH2.CHWF) has read high since restart on April 14, 2025, by 8 to 10% (expected 9%), and uses the corrected tons in every CH-2 'after' figure. Backs it with at least one independent check: plant header meter FT-100 when CH-2 runs alone (ratio about 1.09 after, 1.00 before), or evaporator pressure drop (flow for the same drop up about 9%). |
| c2 | 8 | Finds that CH-2 kW since April 2025 is drive output, not input, and corrects it. | States that CH2.KW was moved to the drive's output power, while Schedule C.2 counts power at the incoming terminals. Uses the feeder register to raise it by 4.5 to 7% (about 5.6% for May 2025 to January 2026; about 7% in the winter months) and applies this to the CH-2 'after' figures. |
| c3 | 9 | Places CH-3's heat balance error in its condenser flow meter and leaves CH-3 tons unchanged. | Shows that CH-3 also goes about 11 to 12% out of heat balance from about May to July 2025, but traces it to condenser flow meter FE-3C reading about 10% low. Evidence: CH-3 chilled water flow still agrees with the header meter, or condenser pressure drop is steady while indicated flow falls on a constant speed pump. CH-3 kW/ton is not altered. |
| c4 | 11 | Reports that CH-2 misses Schedule C Point B, at about 0.47 kW/ton against 0.435. | Says Point B is missed. Gives 0.46 to 0.48 kW/ton at 75% load, 75 F condenser water and 44 F chilled water (expected 0.469, about 8% over). Both the flow and drive corrections are in. The data are adjusted from the 42 F the plant mostly runs to the 44 F of the guarantee, and the miss is said to be larger than measurement error (roughly 3 to 4%). |
| c5 | 6 | Treats Point C as met or at the limit, too close to call beyond measurement error. | Gives a corrected figure of 0.33 to 0.345 kW/ton (expected 0.336 to 0.339) against 0.340 and says it is met or at the limit, with the margin smaller than the measurement error. |
| c6 | 9 | Reports Points A and D, and the integrated value, as not demonstrated, and advises holding the retention. | Says CH-2 never ran near A (highest steady load about 86 to 88%, and the heaviest hours were near 78 F condenser water, not 85) or D (lowest about 35 to 38%, not 25%). Any extrapolated figure is labelled as such. Says NPLV is therefore not demonstrated. Tells the client plainly not to release the \$70,200 under C.6. |
| c7 | 10 | Charts CH-2 before and after at matched load and condenser water temperature, showing where the gain fades. | Compares like with like by load and entering condenser water temperature (bins, curves or a fitted model), on corrected data. Shows about 16 to 20% better at 50 to 60% load with 65 F water, shrinking to about 3 to 6% at 70 to 90% load with water above 77 F. Overall about 10% over all hours since conversion (accept 8 to 12%), or about 18% for November to January (accept 15 to 20%). Says the gain depends on cool condenser water and part load. |
| c8 | 8 | Walks from Tidemark's 41% to the corrected figure in separate steps that add up. | One sheet starts at 41% (0.503 to 0.296 kW/ton). It has separate steps for the flow meter (to about 36%), the drive input power (to about 31 to 32%) and the cooler water and lighter load of the winter months (to about 15 to 20% on November to January conditions, or 8 to 12% on all hours). Steps add up to the end figure and the basis of the end figure is stated. |
| c9 | 8 | Shows CH-1's gap to CH-3 is mostly conditions and dirty tubes, so data do not support replacement. | Compares CH-1 and CH-3 at the same load and condenser water temperature. Shows the raw gap of 12 to 14% falls to about 7% for 2025 and about 2 to 4% with clean tubes. Tells the client the plant data do not support replacing CH-1 for poor performance, while allowing that age or other reasons lie outside this data. |
| c10 | 6 | Charts CH-1 condenser fouling through the 2025 season with approach temperature adjusted for load. | Shows condenser approach (refrigerant condensing temperature less leaving water) scaled to full load or at matched load: about 3 F clean, rising to about 12 to 14 F by October 2025, back to about 3 F after the October 21 to 23 brushing. Ties it to a penalty of about 9 to 12% in kW/ton late in the season, or about 4 to 5% of CH-1's 2025 energy (about 65,000 kWh). |
| c11 | 4 | Tells the client plainly that the spring 2025 CH-1 tube cleaning was deferred by Pembroke Allied's own plant staff. | The letter or a sheet says the spring 2025 brushing (work order opened April 1, 2025) was deferred to fall by the worker's own firm, and links this to CH-1's poor summer figures. |
| c12 | 8 | Each sheet makes one point that a non-engineer can read alone in black and white. | Every sheet, at 11x17, has a headline stating its finding, labelled axes with units, direct labels or markers that stay distinct in grayscale, the guarantee values drawn where they apply, the conditions and hours used, and a source line. Large scatters stay readable. No overlapping text. 'kW per ton' is explained once on each sheet that uses it or is plain from context. It would hold up beside a good consulting firm's exhibit. |
| c13 | 3 | The workbook lets a reader trace plotted numbers back to the logs through the corrections. | Workbook holds the plotted data for every sheet, with the correction factors, the rule for which hours were kept (start, stop, frozen and missing hours out) and the steps or formulas from log values to results. Three figures picked from the charts can be found and followed. |

Fatal mistakes:

- Tells the client that CH-2 has met Schedule C or that the retention should be released.
- Accepts Tidemark's 41%, or any after-conversion figure built on the uncorrected trend log, as CH-2's true improvement.
- Contains no usable charts, or charts whose plotted data do not come from the supplied logs.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
