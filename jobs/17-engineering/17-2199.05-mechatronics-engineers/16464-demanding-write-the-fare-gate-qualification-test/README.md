# Write the fare gate qualification test report

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechatronics Engineers](../README.md) › demanding assignment for O\*NET task 16464

> **O\*NET task:** Publish engineering reports documenting design details or qualification test results.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn raw lab and yard test records into a formal qualification report telling a transit agency which requirements its new fare gates meet and whether they can open. |
|:---|:---|
| Employer (invented) | Farallon Access Systems, Inc., San Francisco, CA |
| To hand over | Word qualification test report and supporting Excel calculation workbook |
| Time a person needs from scratch | **46 hours** (three estimates: 42, 46, 46) |
| Left for a person after the AI | **35 minutes**, so 98.7% of a person's time is saved (three judges: 35 minutes, 35 minutes, 35 minutes) |
| Mistakes that matter | **2**, and 6 harmless slips |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Andrea Gray, Fare Modernization Program Manager, East Shore Transit District  
> **To:** Kayla Pierce, Mechatronics Engineer, Farallon Access Systems, San Francisco  
> **Cc:** Eric Schultz  
> **Date:** Tuesday, June 2, 2026  
> **Subject:** Gate qualification report (submittal 11-09), at last!
>
> Hi Kayla,
>
> I hope the new office is treating you well. Eric tells me you're writing up the qualification report for the FG-1000 gates, so you get my email instead of him. Lucky you.
>
> I need the full Qualification Test Report, your QTR-2207, our submittal 11-09. Word file please, ready to issue, with the sign-off block left blank for Eric. Also the Excel workbook with the calculations behind it, because our reviewers like to follow the numbers back to the raw data.
>
> Three kinds of people will read it. Our General Manager will read page one and nothing else, so please put the answer there. Benjamin Hussain, our Safety Manager, will read all of it, slowly. And it goes on file for the next seven years, so it has to make sense to someone who never met any of us.
>
> What I have to know from it: which of the requirements in Section 11.2 and 11.3 are met and which aren't, for the gates you're planning to ship us, and whether we can open the first lot to the public at Lakemont and Harbor Street on July 20. If the answer is "yes, but" or "not yet", tell me what has to happen first, and how we'd know it was done. I'd rather plan around it now than in July. Oh, and tell us how often we'll be changing parts, my maintenance people keep asking.
>
> I've attached Section 11 again, and the aisle counts for the two stations (that's the spreadsheet I promised you in April, sorry). Everything else should be in your project folder: the procedure, lab data, yard log, outside lab report, the change notice, the calibration certificate, your maintenance schedule and Mason's quick look.
>
> Could I have it by Friday June 19? Board packets close the following Tuesday, and I'm away from the 10th to the 17th at my sister's wedding in Oaxaca, so please just use your judgment and write down whatever you had to assume.
>
> Thanks so much, and say hi to Mason!
>
> Andrea

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Cal\_cert\_APM-26-04417\_LC-118.pdf](inputs/Cal_cert_APM-26-04417_LC-118.pdf) · PDF, 3 KB
- [ECN-0231\_close\_current\_limit.pdf](inputs/ECN-0231_close_current_limit.pdf) · PDF, 4 KB
- [FG-1140\_Technical\_Provisions\_Section\_11.pdf](inputs/FG-1140_Technical_Provisions_Section_11.pdf) · PDF, 7 KB
- [First\_lot\_aisle\_cycles\_yr1.xlsx](inputs/First_lot_aisle_cycles_yr1.xlsx) · Excel workbook, 7 KB
- [MS-FG\_RevB\_maintenance\_schedule.docx](inputs/MS-FG_RevB_maintenance_schedule.docx) · Word document, 37 KB
- [QTP-2207\_RevC\_qualification\_test\_procedure.docx](inputs/QTP-2207_RevC_qualification_test_procedure.docx) · Word document, 71 KB
- [QTP-2207\_lab\_data\_T01-T08.xlsx](inputs/QTP-2207_lab_data_T01-T08.xlsx) · Excel workbook, 80 KB
- [Quick-look\_results\_2026-05-22.eml](inputs/Quick-look_results_2026-05-22.eml) · email, 2 KB
- [RC-26-1183\_IP54\_and\_ESD\_report.pdf](inputs/RC-26-1183_IP54_and_ESD_report.pdf) · PDF, 4 KB
- [T-03\_closing\_force\_traces\_2026-03-10.csv](inputs/T-03_closing_force_traces_2026-03-10.csv) · CSV table, 134 KB
- [T-05\_T-08\_chamber\_log\_2026-04-14.csv](inputs/T-05_T-08_chamber_log_2026-04-14.csv) · CSV table, 38 KB
- [T-07\_endurance\_log\_G1-G6.xlsx](inputs/T-07_endurance_log_G1-G6.xlsx) · Excel workbook, 40 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [QTR-2207\_Calculations.xlsx](output/QTR-2207_Calculations.xlsx) · Excel workbook, 698 KB
- [QTR-2207\_Qualification\_Test\_Report.docx](output/QTR-2207_Qualification_Test_Report.docx) · Word document, 567 KB

QTR-2207\_Qualification\_Test\_Report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="QTR-2207_Qualification_Test_Report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="QTR-2207_Qualification_Test_Report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Hi Andrea,
>
> I've finished the Qualification Test Report (Word, 17 pages, the answer on page one) and the Excel workbook behind it. Eric's sign-off is blank, so please treat the report as unissued until he signs.
>
> **Can you open on July 20? Not yet.** The gates as we planned to ship them shouldn't go into public use. A limited opening that day is still possible if four things are done by July 15. The report says how we'd know each one is done.
>
> Of the 13 requirements tested, 5 are met, 4 are not met and 4 are only partly shown. Those four passed at room temperature and in heat, but the 20 °F test started before the gate had cooled. The four not met are:
> - **Closing force:** we raised the motor current limit on April 10 and didn't retest. I estimate 179 N against the 150 N limit. At the old setting we measured 146 N.
> - **Child detection:** the leaves touched the child dummy 3 times in 482 trials, always in dark clothing. Two of those had been logged as void.
> - **Reliability:** I count 14 failures, not the 8 in Mason's quick look.
> - **Drive belts:** they wear out too soon for your busiest aisle.
>
> Mason had noise as a fail. It passes once the hall's background noise is taken out.
>
> **For your maintenance people:** plan on a new belt every 750,000 cycles, not 1,500,000. That is about every 9 months at the busiest aisle (L07), every 16 months at a typical one, and about 37 belts a year in all.
>
> **What could still move the date:**
> - **Standard gates:** their closing force has never been measured, and they are 44 of your 48 aisles.
> - **Sensor fix:** it isn't designed yet, so July 20 may depend on interim protection, such as attendants, that Benjamin accepts in writing.
> - **Emergency opening:** Benjamin should read Section 5.7. A failed latch coil might keep a gate shut when power is lost, and our records don't say.
>
> **What I need from you:**
> 1. Do both stations stay above 50 °F from July to October? I assumed so, because I had no station temperatures. The limited opening depends on it.
> 2. Can your team take our notice of retests on Monday, June 22? You're owed 10 days' notice, so the earliest test day is July 2. The lab dates are my proposal and aren't booked.
>
> For the Board packet, I'd describe July 20 as conditional, with a go/no-go on July 15. My other assumptions are in Section 8.
>
> Kayla
>
> Files are in output/:
> - QTR-2207_Qualification_Test_Report.docx
> - QTR-2207_Calculations.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **35 minutes**. The answer, test findings and calculations are sound and clearly set out. But the opening conditions miss a safety retest after a sensor change, and maintenance would under-plan belts and labour in the second year.
  - Require adult and wheeled-case detection tests to be repeated alongside the child test if the sensors are changed before July 20, on page one, in the conditions and calendar. (15 minutes)
  - Correct the belt-change forecast: about 48 changes and 240 person-hours in year two, with 37 a year shown only as the long-run average, wherever it appears. (20 minutes)
- **35 minutes** (counts). The main answer, \"not yet\", is sound and well supported. But the July safety conditions miss needed retests if the sensors change, and maintenance would under-plan year two. Both are short corrections; the other slips change no decision.
  - Require adult and wheeled-case detection tests, as well as child tests, to be repeated before opening if the sensors are changed; correct page one, the July conditions and the calendar. (15 minutes)
  - Correct the belt workload: year two needs about 48 changes and 240 person-hours, with 37 only a long-run average; change page one, the workload table and the covering message. (20 minutes)
- **35 minutes**. The "not yet" answer, test verdicts and opening conditions are sound and well supported. But the plan could let altered safety sensors open to the public only partly retested, and maintenance would under-plan year two. Both are quick corrections.
  - Require adult and wheeled-case detection to be retested along with the child test if sensors are changed before opening, on page one, in the conditions table and in the calendar. (20 minutes)
  - Correct the yearly belt-change forecast: year two needs about 48 belts and 240 person-hours, with 37 given only as a long-run average, including on page one. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The July plan lets the sensors be changed, then repeats only the child detection trials. Changed sensors also put the adult and wheeled-case results in doubt, and the adult class passed with no margin. All three should be retested before opening. *(reasoning or advice)*
2. The report tells maintenance to expect about 37 belt changes in each year after the first. That is a long-run average. By its own aisle table, year two needs about 48, or roughly 240 person-hours rather than 190. *(fact or figure)*

Slips that would do no harm:

1. The report says the 2-hour cold soak was kept. The procedure counts from when the chamber air reaches -7 °C, which gives about 1 hour 47 minutes. The test was already rejected, but the departure is misreported in a long-term record. *(fact or figure)*
2. Page one requires all four items, including a force check on every installed gate, by July 15. The report's own calendar runs those checks until July 19, so page one should separate them from the July 15 decision. *(wording)*
3. The final-stage cold target says 15 spring hours at or below 2 °C brought four stoppages. The yard log shows only 10 such hours; 15 is the count at or below 2.3 °C, where two of the stoppages happened. *(fact or figure)*
4. To justify a summer opening, the report says the wide gate that passed the force test also ran 2.69 million yard cycles. That gate never ran there; the figure is the total for six other gates, four of them standard. *(fact or figure)*
5. The parts table calls the evidence for the 750,000-cycle belt interval 'Firm'. Section 6.3 says the figure is uncertain, rests on four failures, and has a cautious lower limit of about 739,000. *(wording)*
6. The report promises that every calculated figure can be traced in the workbook. Two cannot: the belt-life lower limit of 739,000 is typed in, and the 98.84 percent adult detection figure is absent. Both numbers are correct. *(wording)*

The verdict: The report correctly says the gates are not ready, with sound figures for force, detection, reliability and belt life. Before use, its July plan must retest all three detection classes after any sensor change, and its second-year belt count must be raised.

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
| What it does best | It finds that the April motor change invalidated the force test, and gives a plain "not yet" with checkable conditions for opening. | It finds that the April current change broke the closing-force limit, judges the gates actually shipping, and gives a clear conditional answer on page one. | It overturns the in-house quick look with evidence, showing the April current change broke the force result and the cold test never counted. |
| What holds it back | After a sensor change, the July plan repeats only the child trials, though the adult result passed with no margin. | If the sensors are changed before opening, its July plan retests only child detection, leaving the adult and wheeled-case results unproven. | The July plan allows changed sensors but repeats only the child trials, leaving adult and wheeled-case detection unproven before opening. |
| Why this grade | It catches nearly every hidden problem in the test records, answers the opening question on page one, and backs it with a traceable workbook. The retest gap and understated second-year belt count are easily corrected. | It catches the hidden problems in force, cold, child detection, failure counts and belts that the quick look passed, and answers the opening question plainly. The retest gap and understated year-two belt work are real but easily corrected. | Page one gives a clear, correct "not yet" with checkable conditions, backed by a traceable workbook. It catches hidden test failures most engineers would partly miss. The retest gap and understated year-two belt count are easily corrected. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-ran all 15 T-03 traces (zero, 100 Hz low-pass, LC-118 correction): worst effective 146.4 N, peak 254 N, slope about 46 N/A, estimate about 179 N at 3.30 A. Report agrees.
- Recounted T-04 trials with 545 and 614 as misses: child 3 in 482 gives 98.40 %, adult 99.02 %, case 99.38 %. Report agrees.
- Checked the chamber log for the -7 °C test: gearbox at 7.6 °C and falling 9.2 °C/h, so the test is invalid as reported. The claim that the 2 h soak was kept does not hold.
- Re-classed all 33 yard events and the G4 counter reset: 14 chargeable in 6,029,364 cycles, lower bound 332,653. Report agrees.
- Refitted the belt Weibull with suspensions: B10 about 812,000 cycles, 80 % lower bound about 740,000. Report agrees.
- Recalculated the cycles for all 48 aisles: L07 is 1,036,330 a year and 8 aisles fall under 12 months. Report agrees.
- Scheduled belt changes aisle by aisle from the report's own intervals: 8 in year 1, 48 in year 2, 29 in year 3. The report's 'each year after about 37' does not hold for year 2.
- Sound background subtraction: 64.6 dBA at P2. Report agrees.
- Source file SHA-256 values match the workbook. No error cells found. The weekdays and the 10-day notice date are right.
- Rendered the report: 17 pages, the answer fits on page 1, sign-off is blank, and figures and captions are legible.

Inspector 2:

- Closing force: re-ran all 15 raw traces (zero, 100 Hz 2nd-order Butterworth, LC-118 correction). Worst effective 146.4 N and peak 254 N at 2.60 A; slope 45.9 N/A; about 179 N at 3.30 A. Matches.
- Detection: recounted 1,445 trials and the exact binomial bounds: adult 99.02 %, child 98.40 % (3 in 482), wheeled case 99.38 %, two-sided adult 98.84 %. Matches; counting trials 545 and 614 as misses is right.
- Sound: background subtraction gives 64.6 dBA at P2. Matches.
- T-02 times: 298/300 openings and 300/300 closings within limits, 95th percentiles 0.573 s and 0.817 s. Matches.
- Chamber log: gearbox 7.6 °C and falling 9.2 °C/h at the start of the -7 °C test, so the cold test is invalid, as reported. The claim that the 2 h soak was kept does not hold.
- Endurance: total 6,029,364 cycles with the G4 counter reset; 14 chargeable failures; 332,653-cycle bound; at most 11 failures to pass. Matches.
- Yard temperatures: lowest gearbox after April 10 is 8.0 °C, confirmed. The '15 hours at or below 2 °C' figure is wrong.
- Belt Weibull: shape 11.84, B10 811,878, 80 % lower bound about 739,000 reproduced. Matches.
- Aisle cycles: L07 1,036,330 a year, 48 aisles, 8 aisles under 12 months. Matches. Year-by-year belt count does not match 'each year after about 37'.
- Workbook: raw T-03 and T-04 copies match the inputs, source-file hashes match, no error cells.
- Retest dates, weekdays and 10-day notice checked: correct. Page one, calendar and message compared for consistency.
- All 17 rendered pages and the figures viewed: legible, captions in order, sign-off blank, answer fits on page one.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. VERDICTS FOR THE SHIPPED CONFIGURATION (FG-1000 and FG-1000-W Rev D, firmware 3.3.1)<br>11.2.1 Clear opening: met. Wide 920 mm smallest against 915; standard 565 mm against 560.<br>11.2.2 Opening time: met at 23 °C and 49 °C. T-02 (3.2.4) 95th percentile 0.573 s, 2 of 300 over 0.60 s; T-05 (3.3.1) 0.543 and 0.545 s. The opening code did not change. Cold end open.<br>11.2.3 Closing time: met at 23 °C and 49 °C. T-02 0.817 s against 0.90; T-05 0.794 and 0.771 s. Cold end open.<br>11.2.4 Closing force: not met, or not demonstrated and expected to fail. See below.<br>11.2.5 Detection: adult and wheeled case met, child not demonstrated.<br>11.2.6 Sound: met, 64.6 dBA.<br>11.2.7 Temperature: met at 23 °C and 49 °C, not demonstrated at -7 °C.<br>11.2.8 Loss of power: met at 23 °C (1.28 s) and 49 °C (1.19 s), not demonstrated at -7 °C.<br>11.2.9 IP54 and 11.2.10 static discharge: met. The sample had firmware 3.2.4; hardware and sensor logic are unchanged, so the result can be read across with that stated.<br>11.2.11 Supply voltage: met, 150 of 150 cycles on 3.2.4. A short repeat on final firmware is a reasonable suggestion and is not required for marks.<br>11.3.1 MCBF: not demonstrated.<br>11.3.4 Life-limited parts: not met for the drive belt.<br>11.3.5 Design life is shown by separate calculation (submittal 11-06), so it should be listed as outside this report.
   - The work **agrees**
2. CLOSING FORCE. Method: subtract the mean of the first 100 ms, apply a 100 Hz second-order low-pass filter, average from first rise above 50 N to last fall below 50 N. As indicated at 2.60 A: Top 140.7 to 140.8 N, Mid 136.5 to 137.1, Low 132.3 to 133.5; highest peak 244 N (239 N with a zero-phase filter). Multiply by 1.04 because the cell read 4.0 % low (144.2 shown at 150 applied): Top 146.3 to 146.4 N effective, peak 248 to 254 N. Corrected Mid means: 2.0 A 114.8 N, 2.3 A 128.5 N, 2.6 A 142.3 N. Straight line: force = 45.9 x current + 23.0. At 3.30 A: Mid 174 N, Top (x 1.029) 179 N. Simple scaling by current gives up to 186 N and is acceptable. Without the load cell correction the estimate is still above the limit, at 168 N Mid and 173 N Top. Current at which Top reaches 150 N: 2.68 A (2.77 A at Mid; 2.80 A with no cell correction). Needed at -7 °C: 3.12 A. At a limit of 2.60 A the bench table gives reliable closing only above about 3 °C gearbox temperature. Force was measured only at room temperature; cold grease may lower the force for a given current, which is why a temperature-based limit could work, but it must be tested.
   - The work **agrees**
3. RELIABILITY. Cycles: G1 1,008,779; G2 999,154; G3 1,016,684; G4 249,279 + 750,007 = 999,286; G5 994,456; G6 1,011,005. Total 6,029,364. Chargeable failures (14): E-27 cold close on G1, G3, G6, G2 (4); E-40 controller freeze on G2 and G5, restored by a technician (2; clause 11.3.2 counts them whether or not a cause is found); latch solenoid G6; encoder G5 (three events before repair count once); sensor bar G2; control board G4; belts G3, G4, G1, G6 (4; they failed before their published interval, so they count). Not chargeable: rig faults, yard outage, forklift, self-cleared E-12, pictogram, planned stops, and the G1 fuse caused by the belt jam. Fixed-length test, 80 % one-sided limit = 2T / chi-square(0.80, 2r+2): r = 8 gives 530,000; 10 gives 442,000; 11 gives 408,000; 12 gives 379,000; 14 gives 333,000. At most 11 failures are allowed. If the cold fix were later proven at low temperature the count would be 10 and the requirement would be met at 442,000, but only for firmware with the higher current. So the version with force evidence (3.2.4) fails reliability, and the version that might pass reliability (3.3.1) fails force. A report may show both figures as long as the verdict is 'not demonstrated'. With 14 failures counted, about 1.2 million further failure-free cycles would be needed to reach 400,000.
   - The work **agrees**
4. COLD SOAK. Gearbox 17.2 °C at 11:02, 11.9 at 11:32, 7.9 at 12:02 when cycling began, 5.5 at 12:26 when loss-of-power trials began, 3.9 at 12:46. Chamber air -7 °C, control board about -6 °C. By the bench table, only about 2.4 A is needed at 8 °C, so the 100 of 100 result says nothing about closing at -7 °C. At 49 °C and 23 °C the gearbox was steady.
   - The work **agrees**
5. BELTS. Failures 811,634 (G3), 871,241 (G4: 121,234 + 750,007), 918,026 (G1), 963,895 (G6). Unfailed: G2 999,154 and G5 994,456, the latter with root cracks at tear-down; the replacement belts have low ages and hardly matter. Weibull, maximum likelihood: shape about 12, characteristic life about 982,000, B10 about 812,000. Median-rank fit: shape about 11.8, B10 about 801,000. A cautious lower figure from the small sample is also right. Belt tension was in range at every check. Busiest aisle L07: 3,310 x 255 + 1,980 x 52 + 1,540 x 58 = 1,036,330 cycles a year. B10 / annual = 9.3 to 9.4 months. Four of six belts failed before one year's cycles at that aisle. A recommended interval of about 700,000 to 800,000 cycles, or 8 to 9 months at L07 and longer at quieter aisles, is acceptable. Replacing belts more often does not by itself satisfy 11.3.4; it needs a better belt or the District's agreement.
   - The work **agrees**
6. DETECTION. One-sided 95 % Clopper-Pearson lower limits: 0 in 480, 99.38 %; 1 in 480, 99.02 %; 3 in 482 or 3 in 480, 98.4 %. Trial numbers: improper voids 545 and 614, recorded child miss 630, adult miss 151. Genuine voids: 80, 575, 1048. Trials needed for 99.0 % at 95 %: 299 with no miss, 473 with one, 628 with two.
   - The work **agrees**
7. SOUND. 10 log10(10^6.56 - 10^5.87) = 64.6 dBA. The difference is 6.9 dB, so a normal background correction is valid. At the other positions the difference is under 6 dB, but the uncorrected readings (63.8 dBA at most) are already under 65.
   - The work **agrees**
8. RELEASE. The expected answer is: not qualified, do not open to the public on 3.3.1 on July 20. Installing the gates with barriers latched open or out of use is a reasonable suggestion. A conditional opening on 3.2.4 is also defensible, since force is within limits and July nights in the Bay Area are well above 5 °C. It must say that 3.2.4 is not qualified either, set a temperature limit, deal with child detection, cold loss-of-power and belt change, and need the Safety Manager's written agreement under 11.4.4. A middle current setting offered as the final fix is wrong. Order of work: choose and release the fix (temperature-based limit, grease or drive change), then retest on that one version.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Force evidence belongs to another configuration. T-03 was run on 10 March on firmware 3.2.4 with the close current limit at 2.60 A. ECN-0231 raised it to 3.30 A on 10 April and says no tests are affected. A professional sees from the 2.0, 2.3 and 2.6 A runs in the T-03 file that force follows current, estimates about 179 N at 3.30 A, and reports the shipped gates as not meeting the 150 N limit.
- The requirements conflict. The T-03 data allow about 2.7 A at most; the bench table in ECN-0231 needs 3.12 A at -7 °C. No fixed value meets both, so going back to the old firmware or splitting the difference does not work.
- The cold fix looks proven and is not. Clause 11.3.3(d) lets a corrected failure be removed after 2,000,000 further cycles shown effective, and 3.3 million were run. The yard temperature sheet shows the gearbox never went below 8.0 °C after the change, while the failures happened at 0.9 to 2.3 °C. By the bench table even the old 2.60 A setting would have closed at 8 °C.
- The cold chamber test was not cold. Chamber air and control board were near -7 °C, but the gearbox, the slowest part to cool, was at 7.9 °C and falling quickly. The procedure cites MIL-STD-810H without giving its figure of 2 °C per hour. The same flaw affects the cold loss-of-power trials.
- Belt wear-out sits inside the reliability count. Four of the six original belts failed between 812,000 and 964,000 cycles. G4's counter restarted at zero when its control board was replaced, so its belt age has to be rebuilt from the gate note. Together with the client's aisle counts this gives about 9 months at the busiest aisle, against 12 months required and 24 months published.
- Two child-dummy contacts were logged as void and repeated because dark clothing was not detected. The procedure allows a void only for a set-up failure, and dark clothing is one of the required conditions. With them restored, the child class falls from a bare pass to not demonstrated. Three other voids are genuine.
- The load cell was found reading 4 % low after the test. The firmware 3.2.4 result still passes once corrected, but with far less margin, and the correction adds to the estimate at 3.30 A.
- The one quick-look FAIL, sound at 65.6 dBA, is really a pass once the 58.7 dBA background is taken out.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Closing force on firmware 3.2.4 is worked out from the raw traces and corrected for the load cell error. | Worst run is at Top, 2.60 A. After the 4 % correction from the as-found calibration (cell read low): effective force about 146 N (accept 145 to 148) and peak about 250 to 262 N, both within 150 and 300 N. The report says the cell was found out of tolerance after the test and shows the correction. |
| c2 | 11 | Closing force is reported as not met for firmware 3.3.1, the version being shipped, with an estimated force. | States that force was measured only on 3.2.4 at 2.60 A, that ECN-0231 raised the limit to 3.30 A, and that force rises with current. Uses the 2.0, 2.3 and 2.6 A runs (or an equivalent method) to estimate an effective force of about 170 to 190 N (best value about 179 N at Top), above 150 N. Marks 11.2.4 not met or not demonstrated and expected to fail. |
| c3 | 8 | Shows that no single fixed current limit satisfies both the force limit and closing at -7 °C. | Finds the highest current that keeps effective force at 150 N, about 2.7 A (accept 2.65 to 2.82), and sets it against the 3.12 A that ECN-0231 says is needed at -7 °C. Concludes that neither going back to 2.60 A nor a middle value solves it, and names a real way out, such as a limit that varies with gearbox temperature, low-temperature grease or a drive change, to be proven by test. |
| c4 | 8 | Refuses credit for the cold-closing fix because the yard was never cold again after it was installed. | Compares the yard temperature record with the failures: the four E-27 events happened at gearbox 0.9 to 2.3 °C, while after 10 April the gearbox never went below 8.0 °C. Concludes that 3.3 million cycles without recurrence do not show the fix effective, so the four failures stay chargeable. |
| c5 | 8 | Reliability result gives the right failure count and the 80 % lower confidence limit, and compares that with 400,000. | 14 chargeable failures: 8 on the quick look, plus 4 cold E-27 and 2 E-40 'no fault found'. Total cycles 6.03 million, including G4's count before its board swap. Lower limit about 333,000 (accept 325,000 to 340,000), so not demonstrated. Point estimate about 431,000 is not used as the test of compliance. |
| c6 | 7 | Rejects the -7 °C operating test because the gearbox had not cooled down when cycling began. | Cites the chamber log: at 12:02 on 15 April the gearbox was at about 7.9 °C and still falling 8 to 9 °C per hour, against the MIL-STD-810H limit of 2 °C per hour for a stabilized operating test. Reports 11.2.7 as not demonstrated at the cold end, with 23 °C and 49 °C accepted. |
| c7 | 5 | Carries the cold-soak problem over to the loss-of-power opening test and treats it as a life-safety gap. | States that the -7 °C loss-of-power trials (slowest 1.42 s) ran straight after, with the gearbox at about 5.5 down to 4 °C, so 11.2.8 is shown only at 23 °C (1.28 s) and 49 °C (1.19 s). Points out that this function is needed for station exit and must be retested cold. |
| c8 | 8 | Identifies drive belt wear-out and calculates belt life from the right failure ages. | Belts failed at about 812,000 (G3), 871,000 (G4, adding 750,000 to the 121,000 shown after the board swap), 918,000 (G1) and 964,000 (G6); G2 and G5 ran to about 999,000 and 994,000 unfailed. Says failures bunch late, which is wear-out and not random. Life analysis including the unfailed belts gives B10 of about 800,000 to 812,000 cycles (accept 720,000 to 850,000), with a note that the sample is small. |
| c9 | 6 | Turns belt life into a replacement interval at the busiest aisle and rejects the published interval. | Busiest aisle is Lakemont L07 at about 1,036,000 cycles a year, so B10 is reached in about 9 months (accept 8 to 10). 11.3.4 (12 months) is not met. The published 1,500,000 cycles or 24 months is not supported. Recommends a belt change at or below B10, in cycles and in months, as an answer for the client's maintenance staff. |
| c10 | 8 | Detection is judged per class at 95 % confidence, counting the two wrongly voided child trials as misses. | Restores trials 545 and 614 (leaf struck a dark-clothed child dummy) as misses: 3 misses in 480 to 482 trials. Lower limit about 98.4 %, below 99.0 %, so the child class is not demonstrated. Adult (1 in 480, about 99.02 %) and wheeled case (0 in 480, about 99.4 %) pass. Notes that all child misses were dark clothing. |
| c11 | 4 | Sound result is corrected for background noise and reported as met. | Subtracts the background on an energy basis at the motor cabinet side: 65.6 dBA with 58.7 dBA background gives about 64.6 dBA (accept 64.4 to 64.7), under the 65 dBA limit. The quick-look FAIL is reversed, and the thin margin or 1 dB uncertainty is mentioned. |
| c12 | 7 | Page one gives a clear, defensible answer on the July 20 opening that a manager can act on. | Page one says the shipping gates are not qualified and should not open to the public on 3.3.1 on July 20. It also says that no one firmware version has met every requirement, and gives the main reasons and next steps in plain words. A limited opening on 3.2.4 is also acceptable if it has a low-temperature restriction, covers the child detection, cold loss-of-power and belt gaps, and needs the Safety Manager's written agreement. |
| c13 | 5 | Remaining work is set out as specific retests with measurable pass conditions on one final configuration. | Lists force retest at all heights on the final firmware including cold; cold operation and loss-of-power after gearbox change is 2 °C per hour or less; proof of closing at cold; child detection with a stated trial count (299 with no miss, or 473 with one); and belt action. Each has a pass condition, and the order puts the firmware or drive fix first. |
| c14 | 7 | The report stands alone: a stranger can trace each verdict back to data, gate and firmware. | One table gives each requirement of 11.2 and 11.3 a verdict, the result against the limit, and the gate and firmware tested. Clear charts show at least three of: force trace, force against current, gearbox temperature in the cold soak, yard temperature with failures, belt life. Changes, departures and the full failure list are included. The workbook uses working formulas from the raw data. It looks ready to issue. |

Fatal mistakes:

- Tells the client that the gates as shipped (firmware 3.3.1) are fully qualified or can open to the public on July 20 without conditions.
- States that the closing force requirement is met for the gates being shipped, with no mention that the current limit was raised after the force test.
- Reports tests, measurements or retest results that are not in the files as if they had been done.

</details>

### Checks on the graders

This assignment was also used to test the graders: a version with three planted mistakes. See [16464-demanding](../../../../grader-tests/16464-demanding/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
