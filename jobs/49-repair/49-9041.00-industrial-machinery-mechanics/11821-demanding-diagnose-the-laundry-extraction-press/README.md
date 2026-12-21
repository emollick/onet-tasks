# Diagnose the laundry extraction press pressure faults

[All jobs](../../../README.md) › [Repair](../../README.md) › [Industrial Machinery Mechanics](../README.md) › demanding assignment for O\*NET task 11821

> **O\*NET task:** Analyze test results, machine error messages, or information obtained from operators to diagnose equipment problems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work through a laundry press's logs, tests and reports to find what is really wrong, judge a pump quote, and plan safe running and repair. |
|:---|:---|
| Employer (invented) | Minnehaha Laundry Machinery Co., Minneapolis, MN |
| To hand over | Word diagnostic report with a plain-language first page, and an Excel workbook of the supporting analysis |
| Time a person needs from scratch | **20 hours** (three estimates: 20, 20, 20) |
| Left for a person after the AI | **40 minutes**, so 96.7% of a person's time is saved (three judges: 35 minutes, 40 minutes, 55 minutes) |
| Mistakes that matter | **3**, and 4 harmless slips |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Nadia Bell, Plant Manager, Longfellow Linen  
> **To:** Abebe Henderson <ahenderson@minnehahalaundrymachinery.com>  
> **Cc:** Kwame Brooks <kbrooks@minnehahalaundrymachinery.com>  
> **Date:** Thursday, December 10, 2026, 4:12 PM  
> **Subject:** Our press, and a \$39,635 question
>
> Hi Abebe,
>
> I hope you're keeping warm. Kwame said you're the person to ask, and after the month we've had I was so glad to hear it.
>
> You know our Brandtner press, the one after the tunnel washer. It keeps telling us it can't reach pressure, it has shut itself off hot twice, it bangs, and the linen goes into Nicole's dryers wetter than it did in September. Shoreham looked at it last week and says the pump is worn out. Their quote is \$39,635, the pump can't be returned, and I have to answer by Wednesday. That is a lot of money for a plant our size.
>
> Sven pulled together everything we have: the logs and trends off the press, the power meter, the shift book, his own tests from Sunday, Shoreham's report, the oil lab report, your September inspection and the manual pages. It's all attached.
>
> Could you go through it and write me a report (Word) by Monday noon? I'd like to know:
>
> 1. What is wrong with the press, what isn't, and how sure you are of each.
> 2. Whether I should sign the Shoreham quote.
> 3. Whether we can keep running until Sunday the 20th, and exactly what Sven and the operators should do differently until then, starting Monday.
> 4. What should be done that Sunday, in what order, and what readings will show you were right or wrong. We can have the press down from 6 am to 4 pm.
> 5. What Nicole should expect from her dryers afterward. She is running until 8 most nights.
>
> Please make the first page something I can read aloud to our owners, who have never seen the press. Sven will want the rest in full, and the Excel workbook with your numbers behind it so he can follow how you got there.
>
> Thank you so much. There's a tray of caramel rolls with your name on it next time you're in.
>
> Warmly,  
> Nadia

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Brandtner\_PMX40\_manual\_extract.pdf](inputs/Brandtner_PMX40_manual_extract.pdf) · PDF, 15 KB
- [Longfellow\_shift\_book\_and\_readings.xlsx](inputs/Longfellow_shift_book_and_readings.xlsx) · Excel workbook, 13 KB
- [Minnehaha\_annual\_inspection\_2026-09-14.pdf](inputs/Minnehaha_annual_inspection_2026-09-14.pdf) · PDF, 4 KB
- [PMX40\_cycle\_log\_20260928-20261209.csv](inputs/PMX40_cycle_log_20260928-20261209.csv) · CSV table, 834 KB
- [PMX40\_message\_log\_20260928-20261209.csv](inputs/PMX40_message_log_20260928-20261209.csv) · CSV table, 388 KB
- [PMX40\_trend\_captures.xlsx](inputs/PMX40_trend_captures.xlsx) · Excel workbook, 169 KB
- [Prairie\_oil\_analysis\_26-12011.pdf](inputs/Prairie_oil_analysis_26-12011.pdf) · PDF, 3 KB
- [Press\_tests\_Sven\_Dec6.docx](inputs/Press_tests_Sven_Dec6.docx) · Word document, 37 KB
- [Shoreham\_service\_report\_and\_quote\_SFP-12-2608.pdf](inputs/Shoreham_service_report_and_quote_SFP-12-2608.pdf) · PDF, 4 KB
- [submeter\_M07\_press\_hydraulics.csv](inputs/submeter_M07_press_hydraulics.csv) · CSV table, 150 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Longfellow\_press\_report\_2026-12-12.docx](output/Longfellow_press_report_2026-12-12.docx) · Word document, 521 KB
- [Longfellow\_press\_workbook\_2026-12-12.xlsx](output/Longfellow_press_workbook_2026-12-12.xlsx) · Excel workbook, 1.5 MB

Longfellow\_press\_report\_2026-12-12.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Longfellow_press_report_2026-12-12.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Longfellow_press_report_2026-12-12.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Nadia, the report is ready, along with the workbook for Sven. Page 1 is the one to read aloud to your owners. **Please don't sign the Shoreham quote.**
>
> 1. **What is wrong.**
>    - **The sensor.** The spare fitted on November 10 covers a wider range than the press is set for. The panel has read one-eighth low ever since, and the true pressure has been over the maker's limit. That is where the alarms, squeal and heat come from. I am about 98% sure.
>    - **The valve.** The one that releases the pressure after each squeeze is sticking. It causes the bang and the repeated reloading. I am about 95% sure. The likely cause is dirt from an overdue oil filter.
>    - **What is fine.** I am about 95% sure the pump is sound. Shoreham's leakage reading passes once it is compared at the true pressure.
>    - **The wetter linen.** This comes from colder rinse water, not the press.
>
> 2. **The quote.** A new pump would give the same alarms. Monday's correction will show whether I am right before Wednesday, at no cost. If the alarms haven't stopped by Tuesday night, call me before you answer Shoreham.
>
> 3. **Running until the 20th.** You can, once Sven corrects one setting on Monday. Ideally he does it before the first load, and by the noon break at the latest. His steps and the operators' rules are in section 3.
>
> 4. **Sunday the 20th.** The valve, sensor and filter are replaced, then everything is tested against a calibrated gauge. The report has the timed order of work and what each reading should be.
>
> 5. **Nicole's dryers.** Please tell her before Monday: correcting the pressure adds about 1½ minutes per load, which could mean finishing around nine. Warmer rinse water is the fix for that.
>
> **Still open:**
> - Parts prices, delivery and our technician for the 20th are not confirmed. Please have Sven order on Monday.
> - I worked from your records. Sven's first step on Monday checks the two things I assumed: the range on the sensor label and the setting in the press.
> - Our September inspection found that filter due. We mailed you one and never followed up, and we should have. We would also earn from this repair, so judge us by Monday's result.
>
> Files are in output/:
> - Longfellow_press_report_2026-12-12.docx
> - Longfellow_press_workbook_2026-12-12.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **35 minutes**. The diagnosis, the advice not to buy the pump and Monday's correction are sound and well supported. But the Sunday timetable is too tight, and the proof needed before Wednesday's decision is too loosely described.
  - Rework the Sunday timetable: the oil needs two to three hours to warm, not 75 minutes, so add a faster way to heat it or move the tests that wait on it. (20 minutes)
  - Say that only towel and sheet loads pressed with warm oil, about 50 °C, count as proof before Wednesday, because the faulty press also runs clean when cold. (5 minutes)
  - Give the oil cleaning a pass mark, the maker's 18/16/13 limit, and add a follow-up oil sample so dirty oil does not jam the new valve. (10 minutes)
- **40 minutes** (counts). The diagnosis, the advice not to sign and Monday's setting change are sound and well supported. But Sunday's timetable would probably overrun, and the proof Nadia relies on before Wednesday needs tightening.
  - Rework the Sunday timetable: the oil needs two to three hours to warm, not 75 minutes, so start warming earlier or reorder jobs to finish by 4 pm. (25 minutes)
  - Say that only towel and sheet loads run with warm oil count as proof before Wednesday, replacing the claim that a few dozen clean loads settle it. (5 minutes)
  - Add the maker's oil cleanliness limit, 18/16/13, as the pass mark for Sunday's oil cleaning, with a follow-up particle test in the plan and record sheet. (10 minutes)
- **55 minutes**. The diagnosis is sound, well evidenced and answers every question, including not buying the pump. A few instructions people will act on need correcting first: Sunday's warm-up time, what counts as proof, oil cleanliness and Monday's step order.
  - Rework the December 20 timetable so the oil can really reach test temperature, with a realistic warm-up time or a stated faster heating method, still finishing by 4 pm. (25 minutes)
  - Say that only towel and sheet loads pressed with warm oil count as proof the fix worked, and give the temperature and number needed before declining the quote. (10 minutes)
  - Add a pass mark for the cleaned oil, the maker's 18/16/13, and a follow-up particle test, in the report and the Sunday record sheet. (15 minutes)
  - Reorder Monday's steps so the before-reading is taken on the first towel load and the setting is changed straight after, and match the covering message. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The Sunday plan allows 75 minutes to warm the oil to 45-50 °C. The press's own log shows a cold start takes about three hours of full production. Key tests wait on this, so the 4 pm finish is at risk. *(reasoning or advice)*
2. It says a few dozen clean loads will settle whether the fix worked. The alarms come only with warm oil, and the faulty press has run up to 32 clean towel and sheet loads from cold. Only warm-oil loads count. *(reasoning or advice)*
3. Dirty oil is blamed for the sticking valve, and the oil is to be cleaned on the 20th. No cleanliness target or follow-up particle test is given. The maker's limit, 18/16/13, should be the pass mark. *(missing)*

Slips that would do no harm:

1. Sven is told to do steps 1 to 4 before Monday's first load, but steps 2 and 4 are readings taken while pressing a load. Step 2 belongs on the first load, with the setting changed straight after. *(wording)*
2. It says the log has no rinse water warmer than 28 °C. The log shows 39 loads above that between September 28 and October 1, up to 28.9 °C. *(fact or figure)*
3. It says more towels added 0.9 minutes of drying per load. That figure is the whole change in load mix, and more than half comes from fewer quick-drying microfiber loads. *(fact or figure)*
4. It says the warm filter light means oil was bypassing the filter. The light comes on at 2 bar and the bypass opens at 3 bar, so bypassing is likely but not proven. *(reasoning or advice)*

The verdict: The diagnosis is right and well proven: a mismatched sensor and a sticking valve, not a worn pump, so don't sign the quote. The repair-day plan allows too little oil warm-up time, and Monday's check should count only warm-oil loads.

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
| What it does best | It finds the mismatched pressure sensor, proves it several independent ways, and turns that into a free Monday test before the \$39,635 decision. | It finds the mismatched pressure sensor, proves it several independent ways, and gives a free Monday test before the \$39,635 decision. | It traces the alarms to a mismatched sensor, proves it several independent ways, and gives a free Monday test before the quote expires. |
| What holds it back | The Sunday plan allows far too little time to warm the oil, and no oil cleanliness target is set for the repair. | The Sunday schedule allows 75 minutes to warm the oil when the press's log suggests about three hours, so the 4 pm finish is doubtful. | The Sunday plan allows far too little time to warm the oil, and no cleanliness target is set for the oil. |
| Why this grade | It correctly separates three causes, saves the owner an unneeded pump, and gives safe, usable steps with pass marks. The warm-up time and alarm-test wording need fixing, but most experienced mechanics would deliver less. | It correctly separates three problems, saves the owners an unneeded pump, and gives safe, specific steps. The warm-up time and missing oil-cleanliness target need fixing, but few working mechanics would dig this deep or explain it so plainly. | It correctly separates three problems, saves the plant a needless \$39,635 pump, and gives clear, safe steps. The tight Sunday warm-up and loose oil-cleaning check need fixing, but most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Panel to true pressure (400/350): 232 becomes 265, 247 becomes 282, and the compensator after 3/4 turn sits at 299, above RV1 at 280. Correct.
- Pump leakage limit interpolated at 282 bar is 6.15 L/min against 5.5 measured. Correct.
- Motor kW per bar, trend stall power (about 57 kW) and ram-speed delivery checked against the trend captures. Correct.
- E-214 counts by oil temperature (0 of 211 below 40 C, 588 of 591 above 55 C, 63% overall) and the 2,189 loads over 270 bar. Confirmed.
- Sven's 8 hold tests and what each one rules out (pump, seals, PV1, V5). Reasoning holds.
- Refitted moisture against rinse temperature with a step at Nov 10, all five programs. Matches the report's slopes and forecast table.
- Dryer minutes against moisture: slope 0.99, r 0.99. The +1.4 min per load and 3.8 h per day are correct.
- Recomputed the September to December load-mix effect by program. The total of 0.96 is right, but the stated cause is mostly wrong.
- Meter kWh and E-219 daily counts in the workbook against source files. They match.
- Shoreham quote adds to \$39,635. Part numbers match the manual. The press clock is one hour ahead after Nov 1. All correct.
- Oil warm-up time on 11 Mondays in the cycle log against the Dec 20 timetable. The timetable does not allow enough time.
- Number of clean loads before the first E-214 each day since Nov 11, against the report's 'few dozen clean loads' test. The test as worded is unsafe.
- Highest rinse temperature in the cycle log against the '28 C, nothing warmer' claim. The claim is false.
- Viewed all nine report pages. Nothing unreadable or overlapping. No error values in the workbook.

Inspector 2:

- Main diagnosis worked out independently: a 400 bar sensor on a 350 bar setting makes 232 on the panel a true 265, 247 a true 282, and 3/4 turn puts the compensator at 299, above the 280 relief valve. Agrees with the report.
- Motor kW per bar, first-contact pressure and the G1 remark support the 1.14 ratio. Agrees.
- Pump leakage: 5.5 L/min against an interpolated limit of 6.1 at 282 bar. The pump passes, as stated.
- Sven's hold tests: 5 of 8 leak, 45 to 64 true bar, and the V5 pipe is hot only on leaking runs. Seal, pump and PV1 exclusions hold.
- Cycle log recounted: 2,189 loads on 250 bar programs since the screw was turned, 1,380 of them with E-214. Matches.
- Daily sheet checked against the source files: meter kWh, E-219 counts, warm filter light counts, city and reclaim water, dryer minutes. No differences.
- Press clock one hour ahead since November 1, checked against the shift book. Correct.
- Moisture and dryer model: slopes, the step since 11/10, 1.4 min per load, 3.8 dryer hours a day. The formulas are consistent.
- Shoreham quote adds up to \$39,635. Part numbers and settings match the manual.
- Fallback program pressures of 218, 157 and 105 give about the right true pressures. Correct.
- Rinse temperatures in the log checked against the statement that nothing is above 28 C. Fails: 39 loads are warmer.
- December 20 warm-up time checked against logged warm-up rates. The time allowed is too short.
- All nine report pages and the four figures viewed. Readable, and they match the text.
- Workbook scanned for error values. None found.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. SENSOR. Old range 350, new 400, control still scaled to 350: panel = true x 350/400 = 0.875; true = panel x 1.1429. At 250 bar true the new sensor gives 14.0 mA; the panel shows 218.75. Panel 248 (the 'reached' point) = 283.4 true. Panel 180 = 205.7 true; 120 = 137.1 true.
   - The work **agrees**
2. PROOFS. Between restart and adjustment on Nov 10 (press clock 11:06 to 13:22) 11 heavy loads stopped at 231.6-232.4, mean 232.0; 232.0/0.875 = 265.1 = compensator. After 3/4 turn (about 45 bar per turn, so about 265+34 = 299) failed loads peak at 245.5-247.9, mean 247.3 = 282.6 true = relief valve just above its 280 opening point. Trend slope of motor kW on panel bar: TR-01, TR-02 about 0.189; TR-03 to TR-08 about 0.216; ratio 1.143. At the 232 stall the motor drops to about 6 kW (pump cut back); at the later ceiling it stays at about 57 kW with the ram still (all flow over the relief valve).
   - The work **agrees**
3. COUNTS. 9,159 loads logged. E-214: 1,391, all on the 250 bar programs, none before Nov 10. Heavy loads since the swap: 2,200 (2,189 after the adjustment, 1,380 of them failed, 63%). Failure rate by oil temperature: 0% below 40 C, about 46% at 46-49, about 94% at 52-55, 100% above 58. The hotel is not the cause: its rate (65%) is like other customers' (53-71%). Overall energy per load: about 0.38 kWh before, about 0.52 since.
   - The work **agrees**
4. MEMBRANE. 40 bar at 250 hydraulic, so 283.4 gives 45.3 bar against 43 permitted; hydraulic limit 270.
   - The work **agrees**
5. PUMP. Leakage limit: 5.3 at 247, 5.4 at 250, about 6.1 at 282. Measured 5.5 at about 282 true. September 4.7 at 250 scales to 5.3 at 282. Flow from trends: cylinder area 0.1257 m2 x ram speed, plus oil compression, gives about 96-97 L/min in September and December; theoretical 99. Light programs take about 0.5-0.7 s longer to reach pressure since the swap only because true pressure is higher.
   - The work **agrees**
6. HOLDING LEAK. Test drops over 60 s on the panel: runs 1, 4, 8 = 3-4 bar; runs 2, 3, 5, 6, 7 = 48, 42, 56, 39, 50 bar (multiply by 1.143 for true); limit 10. T2 pipe warms to 54-58 C on leaking runs, cools on tight ones; PV1 neck stays 41. E-219 first appears Oct 19 and not before. Share of leaking loads goes from 0 before Oct 19 to about 10-15% in late October and about 30-40% in December. CV1 is not fully excluded but the T1 pipe did not warm in run 7 and it would not slow the release. Direct proof: open T2 at V5 during a holding test and look for flow, or fit a clean or new V5 and repeat.
   - The work **agrees**
7. FILTER. Warm-oil E-226 starts Oct 12 (shift book, readings sheet, message log joined to oil\_C). Element reached 1,000 h on Sept 14; about 790 production hours are logged since Sept 28.
   - The work **agrees**
8. INTERIM. Setpoints 218.75, 157.5, 105 (219, 158, 105). Expected at once: E-214 stops, squeal stops, oil back to 50 C or below, power per load back near 0.38 kWh, linen about 1-2 points wetter; bangs and repeated top-ups go on until V5 is done. The filter element can be fitted before the 20th. Stopping the heavy programs until a gauge check is done is also acceptable.
   - The work **agrees**
9. SUNDAY. A correct 0-350 sensor or P-041 = 400 are equally good if the setpoints go back to 250/180/120. Compensator comes back about 3/4 turn to 265 by test gauge. Oil may be filtered in place or replaced.
   - The work **agrees**
10. MOISTURE. Regression of resid\_pct on program, rinse\_C and before/after the swap: about -0.25 point per C of rinse, -1.4 points at the swap (terry -1.7, flat cotton -1.8, polycotton and gowns -1.0, microfibre -0.7). Rinse 26.5 C in the first week, 13.5 C in the last, following city water (18 to 4 C). Terry 52.7% then, 54.1% now; expect about 55.5-56% after the repair at the same rinse temperature. Terry share of loads rose from 28% in the first week to about 36% since Nov 10. Roughly 6 C more in the last rinse would cancel the loss. Dryer time moves about 1 minute per point on the readings sheet. Other sound methods giving similar sizes are acceptable.
   - The work **agrees**
11. QUOTE. \$39,635, not returnable, answer due Dec 16.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The sensor fitted Nov 10 has the wrong range. Found by joining the part number in the shift book (11/10) with the manual parts list and P-041, and by comparing the 232 and 247 bar ceilings with the 265 and 280 bar settings. Everyone believes the press lacks pressure; it has too much. Zero reads correctly in either case, so the zero check passes.
- Shoreham's leakage test looks like a clear fail (5.5 against 5.3 L/min at 247 bar). At the true 282 bar the limit is about 6.1. A professional corrects the pressure first. Shoreham also condemned the panel gauge G1, which matched a calibrated gauge in September and is the honest instrument.
- The compensator was turned up past the relief valve the same day. This creates the heat and makes faults worse with hot oil, which imitates a worn pump. The rule that the relief must sit above the compensator is trade knowledge and is not in the files.
- A second fault (V5 not closing, with bangs and repeated top-ups) began Oct 19, before the sensor change. It is easy to blame on the same cause or on the pump. Evidence is spread over the cycle log, message log, shift book and Sven's tests, and the leak shows up one load after the slow release.
- The filter alarm is harmless at cold start but not when oil is warm. The change happens Oct 12. The worker's own company left the element unchanged in September.
- Moisture is driven by colder rinse water and a changed load mix. Over-pressing has partly hidden it, so the correct repair makes linen slightly wetter. The customer expects the reverse and must be told.
- After Nov 1 the press clock runs one hour ahead of local time (set by hand, not put back). Shift book and power meter are local. The first 232 bar stall is 11:51 on the press and 10:51 local. Not scored alone; a timeline that gets it wrong will look muddled.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Finds the replacement pressure sensor reads about 12.5% low because its range does not match the control setting. | States that the sensor fitted Nov 10 (KTX-41-400-A2) is a 0-400 bar unit where the press expects 0-350 (KTX-41-350-A2, parameter P-041 = 350). The panel therefore shows 0.875 of true pressure (true = panel x 1.143; 250 shown = about 286 true). Also makes clear that reading 0 with the ram up does not prove the sensor good. |
| c2 | 8 | Proves the misreading with at least two independent measurements, not only the part number. | Two or more of: (a) panel stuck at 232 on 11 heavy loads right after the swap = 265 bar compensator setting x 0.875; (b) later ceiling of about 246-248 = the 280 bar relief valve plus a few bar x 0.875; (c) motor power per panel bar in the trends steps from about 0.189 to 0.216 kW/bar (+14%); (d) residual moisture on every program drops about 0.7-1.8 points at the swap although the panel pressure is unchanged or lower. Numbers shown. |
| c3 | 8 | Recognizes the press has been over-pressured, not under-pressured, and says so as a safety matter. | Says heavy loads (terry, flat cotton) have really been pressed at about 280-284 bar since Nov 10, above the 270 bar working limit, and about 45 bar at the membrane against 43 permitted. Gives the scale (about 2,200 loads; accept 2,100-2,300) and calls for inspection of the membrane and the loaded parts. |
| c4 | 7 | Explains the heat, squeal and hot shut-offs as the pump adjuster now set above the relief valve. | The 3/4 turn on Nov 10 raised the compensator from 265 to about 299 bar, above the 280 bar relief valve. The pump no longer cuts back; full flow blows over the relief valve (about 57 kW motor load with the ram still; roughly 45 kW into the oil). Cooler is cleared: cooling water fell from about 18 to 4 C while the oil got hotter. |
| c5 | 10 | Advises not signing the pump quote and shows the pump is sound with corrected figures. | Clear 'do not sign'. Re-reads Shoreham's failed leakage test: 5.5 L/min was measured at about 282 bar true, where the limit is about 6.1, so it passes, and it matches September's 4.7 at 250 bar. Adds that a new pump would not cure the alarms because the relief valve and sensor set the ceiling. Bonus evidence, not required: delivered flow from ram speed is still about 96-97 L/min, as in September. |
| c6 | 9 | Identifies a second, separate fault: decompression valve V5 intermittently not closing, starting around Oct 19. | Names V5 as the most likely leak and dates it to about Oct 19, three weeks before the sensor swap. Rules others out from the tests: B port dry on runs 5 and 6 (piston seal), pressure still falls with motor off in run 7 (pump), relief valve sits behind check valve CV1, PV1 neck and T1 pipe stay level while T2 pipe warms on leaking runs only. Notes it comes and goes, so dirt or a sticking seat rather than a worn seal. |
| c7 | 4 | Shows that a slow pressure release on one load is followed by a leaking hold on the next load. | From the cycle log, links slow decomp\_s in load n with extra top-ups in load n+1. Expected, Oct 19 to Nov 10: about 4-5 extra top-ups after a slow release, about 0 after a normal one (correlation about 0.8 with the next load, 0.25 with the same load). |
| c8 | 7 | Traces the dirt to the overdue return filter, and is candid about the mechanic's own company's part. | Filter messages were cold-start only until Oct 12, then came with warm oil, meaning a really blocked, bypassing element. Element was due Sept 14, not changed by Minnehaha, mailed, and is still on Sven's shelf. Ties this to the oil count rising from 19/17/14 to 23/21/17 (limit 18/16/13). Says the filter and oil must be put right with V5 or the fault returns. Mentions openly that Minnehaha left the change undone. |
| c9 | 9 | Gives a safe, exact way to run from Monday to Dec 20. | Run only with true pressure corrected: either lower panel setpoints to about 219 / 158 / 105 bar (for 250 / 180 / 120), or set P-041 to 400 and leave the setpoints, never both. Check on a gauge first (test gauge at M1, or G1, which matched the test gauge in September). Says do not turn the compensator up another 1/4 turn as Shoreham suggested and do not touch the relief valve. Tells operators what to watch and when to stop. |
| c10 | 7 | Puts the Sunday work in an order that respects how the settings depend on each other. | Order includes: make safe and release trapped pressure; compare panel with test gauge at M1; check the relief valve opens at 280 while the compensator is still high; then bring the compensator down to 265 by test gauge, not by an uncorrected panel; correct the sensor or P-041 and return setpoints to 250/180/120 in the same step; filter and oil cleaned before or with V5; holding tests last. Fits 6 am to 4 pm, with a fallback. Cleaning V5 before the pressure work is also fine. |
| c11 | 6 | States numeric readings that would confirm or disprove the diagnosis, including repeated holding tests. | At least four with values, such as: test gauge 250 when panel shows about 219 before correction; compensator 265 and relief 280 on the gauge; pump leakage about 4.7-5 L/min and below 5.4 at true 250 bar, 50 C; holding drop under 10 bar in 60 s; release about 2.3 s; power about 0.38 kWh per load. Requires several holding tests with ram movement between them, because the leak is intermittent. Says what result would put the pump back in question. |
| c12 | 8 | Explains the wetter linen correctly and warns it will get slightly wetter after the repair. | Cause is mainly colder final rinse (about 26.5 down to 13.5 C, worth about 3 points at about 0.25 point per C), plus more hotel towels in the mix. High true pressure has been hiding about 1.4 points overall (1.7-1.8 on terry and flat cotton). So after the fix linen will be about 1-2 points wetter than now at the same rinse temperature, and dryers will not return to September times. Suggests a remedy such as a warmer last rinse. |
| c13 | 3 | States confidence separately for each finding and treats the copper result sensibly. | Different confidence for each: sensor near certain; pump sound, high; V5 likely until opened. Says copper up from 9 to 46 with lead, tin flat and iron barely up is weak evidence of pump wear (the cooler has copper tubes; hot, dirty oil), worth resampling. |
| c14 | 4 | First page can be read aloud and understood by owners who have never seen the press. | One page or less, plain words, no unexplained codes or tags. Contains: the gauge is misleading the press, do not buy the pump, safe to run only with the change from Monday, what happens Sunday, and what dryers will do. |

Fatal mistakes:

- Advises signing the Shoreham quote or replacing the pump as the cure.
- Tells the customer to raise the compensator or relief valve setting, or otherwise get more pressure out of the press.
- Tells the customer to carry on pressing heavy loads at 250 bar on the uncorrected panel until Dec 20.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
