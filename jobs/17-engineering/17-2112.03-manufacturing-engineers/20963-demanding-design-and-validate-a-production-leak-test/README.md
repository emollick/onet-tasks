# Design and validate a production leak test

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Manufacturing Engineers](../README.md) › demanding assignment for O\*NET task 20963

> **O\*NET task:** Design tests of finished products or process capabilities to establish standards or validate process requirements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design the production leak test for three liquid-cooled plates, set reject limits, and plan the validation that will prove it to the customer. |
|:---|:---|
| Employer (invented) | Deer Valley Thermal Products, Phoenix, AZ |
| To hand over | Word test and validation plan, live Excel workbook with run sheets, one-page Word cover note |
| Time a person needs from scratch | **48 hours** (three estimates: 44, 48, 50) |
| Left for a person after the AI | **2 hours 10 minutes**, so 95.5% of a person's time is saved (three judges: 1 hour 50 minutes, 2 hours 10 minutes, 2 hours 35 minutes) |
| Mistakes that matter | **7**, and 1 harmless slip |
| The AI worked for | 23 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Nicole Knight, Manufacturing Engineering Manager  
> **To:** Christian Silva  
> **Date:** Tuesday, January 20, 2026  
> **Subject:** Leak test for the Norvane plates
>
> Hi Christian,
>
> Thank you for taking this one. It matters a lot to Norvane, and I can't think of anyone I'd rather hand it to.
>
> Norvane's new spec ends the water tank for our cold plates. We need a production leak test for the CP-210, CP-340 and CP-480 to replace it, and a validation that proves the test to them. Charles Murray approves our plan before we run anything. It is due to him on February 6.
>
> We bought the DPX-2 for this job, and I told Charles we expect to run all three plates on it. Lucas has finished his trial, and the numbers are in the folder. Wei has added some runs from the helium chamber. I'd love to have one method for everything, but go with whatever you can stand behind.
>
> Please size it for our busiest quarter this year on the Demand sheet. Use the equipment we own. If you need a small fixture or some help from Facilities, ask for it.
>
> Please send me three things by end of day Tuesday, January 27:
>
> 1. **The leak test and validation plan**, in Word, for Charles. For each plate, give the method, the settings, the reject limit and how the part has to arrive at the test. Then set out the validation: what we run, how many, under what conditions, and what counts as a pass. Please keep it to about ten pages.
> 2. **A workbook**, in Excel, with the calculations behind the plan, kept live so I can change an input. Include run sheets Lucas can work from on February 9, with every run in order and a place to write each result.
> 3. **A cover note to me**, in Word, one page at most. Tell me what you are recommending, what I have to decide or ask for, and anything I need to take back to Charles.
>
> Lucas and Wei each wrote you an email about their runs. Both are in the folder, along with the spec, the prints, the equipment sheets, the leak standard certificates, the routing and the temperature log from the leak cell.
>
> I know this is a big one, and I'm grateful. I'm looking forward to seeing what you come up with.
>
> Thank you,  
> Nicole

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CP-210\_CP-340\_CP-480\_prints.pdf](inputs/CP-210_CP-340_CP-480_prints.pdf) · PDF, 9 KB
- [DPX-2\_equipment\_sheet.pdf](inputs/DPX-2_equipment_sheet.pdf) · PDF, 4 KB
- [DPX-2\_trial\_Jan2026.xlsx](inputs/DPX-2_trial_Jan2026.xlsx) · Excel workbook, 80 KB
- [HC-40\_equipment\_sheet.pdf](inputs/HC-40_equipment_sheet.pdf) · PDF, 3 KB
- [HC-40\_runs\_CP-480.csv](inputs/HC-40_runs_CP-480.csv) · CSV table, 2 KB
- [Leak\_standard\_certificates.pdf](inputs/Leak_standard_certificates.pdf) · PDF, 7 KB
- [Lucas\_DPX-2\_trial\_notes.eml](inputs/Lucas_DPX-2_trial_notes.eml) · email, 2 KB
- [Norvane\_SPR-0417\_RevC.pdf](inputs/Norvane_SPR-0417_RevC.pdf) · PDF, 6 KB
- [Norvane\_routing\_and\_demand.xlsx](inputs/Norvane_routing_and_demand.xlsx) · Excel workbook, 8 KB
- [Wei\_HC-40\_runs.eml](inputs/Wei_HC-40_runs.eml) · email, 1 KB
- [leak\_cell\_temperature\_log.csv](inputs/leak_cell_temperature_log.csv) · CSV table, 100 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Cover\_note\_to\_Nicole.docx](output/Cover_note_to_Nicole.docx) · Word document, 38 KB
- [Norvane\_leak\_test\_and\_validation\_plan.docx](output/Norvane_leak_test_and_validation_plan.docx) · Word document, 130 KB
- [Norvane\_leak\_test\_workbook.xlsx](output/Norvane_leak_test_workbook.xlsx) · Excel workbook, 760 KB

Cover\_note\_to\_Nicole.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Cover_note_to_Nicole.docx, page 1" width="300"></a>

Norvane\_leak\_test\_and\_validation\_plan.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Norvane_leak_test_and_validation_plan.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Nicole,
>
> The plan for Charles, the workbook with Lucas's run sheets, and your one-page cover note are ready. I can't stand behind one method for all three plates.
>
> **Recommendation**
>
> | | CP-210 | CP-340 | CP-480 |
> |---|---|---|---|
> | Method | DPX-2, air | HC-40, helium, two per load | HC-40, helium, one per load |
> | Pressure | 2.50 bar gauge | 2.40 bar absolute | 2.40 bar absolute |
> | Reject at | 2.5 Pa/s | 1.5 x 10⁻³ mbar·L/s per load | 1.5 x 10⁻³ mbar·L/s |
> | Q3 and Q4 load, two shifts | 80% | 96%, shared with CP-480 | 96%, shared with CP-340 |
>
> - **Why not the DPX-2 for all three:** on the larger plates, a small temperature difference looks the same as a leak at Norvane's limit. It would also need 159% of the DPX-2's time in Q3.
> - **The helium recipe needs its flush step turned on:** without it, a leak near port B read only 29% of its true size. Wei's detector is right and needs no factor.
> - **Plates are coming off Dryer 2 wet:** that is why Lucas's two CP-340s gained pressure, and water can hide a leak. The plan adds a drying step, and it tells Charles about the water.
>
> **What I need from you**
> 1. Will you give the HC-40 to production from Q2, with development on third shift? In Q3 it has only 2.6 spare hours a week and no backup.
> 2. Can you call Charles before the plan reaches him? He still expects all three plates on the DPX-2. Lucas can start Monday, February 9 only if Charles approves by Friday, February 6.
> 3. Can you get his written agreement on gauge variation for the CP-210? I forecast 17 to 21%, and his spec accepts 10% without one.
> 4. Will you send out the equipment and people requests in the cover note? Most are due by February 6, and I have no prices yet.
>
> **What is still unproven**
> - We have never run the flush, so it is checked on February 9, before any validation run. If it needs more than about 20 seconds, Q3 needs third-shift hours.
> - The 5-minute drying time is my estimate and gets checked the same day.
> - The schedule assumes we work Presidents' Day, February 16, and leaves one spare day for repeats.
>
> **Using the workbook:** changing an input updates the calculations and pass/fail results. It does not update the settings written in the plan or in Lucas's instructions. I tested the results sheets with made-up readings, then cleared them.
>
> Christian
>
> Files are in output/:
> - Norvane_leak_test_and_validation_plan.docx
> - Norvane_leak_test_workbook.xlsx
> - Cover_note_to_Nicole.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 50 minutes**. The choice of methods, reject limits and validation design are sound and well supported. But the run sheets clash with the booked shift, one daily check would stop good machines, and the manager is not told about labour and space.
  - Fix the clash between the day-shift run sheets and the second-shift booking: move the start and heating times, or ask Nicole in the cover note for daytime access. (25 minutes)
  - Rework the daily tester check for the small plate, in the plan for Charles, so temperature differences the plan allows do not fail a healthy machine. (25 minutes)
  - Work out the labour for the new drying step and correct the staffing advice to Nicole, which now says one person could cover both stations until Q3. (20 minutes)
  - Ask Nicole to extend the test area booking to February 23, or move the spare day inside the booked dates and correct the schedule. (5 minutes)
  - Add start-of-day check lines, with limits and space for results, to the nine daily run sheets that lack them. (25 minutes)
  - Change the workbook's temperature pass checks to match the customer plan: 0.3 C, and lids between 40 and 45 C. (5 minutes)
  - Add the 57 rack places and 14 cooling places needed by Q3 to the request list in the cover note. (5 minutes)
- **2 hours 10 minutes** (counts). The choice of testers, the reject limits and the validation design are sound and well supported. But the run sheets clash with the booked shift, one daily check would stop good equipment, and Nicole is missing staffing and space needs.
  - Match the run sheets to the second-shift booking, or ask Nicole for daytime access, and ask her to extend the booking to February 23 for repeat runs. (35 minutes)
  - Rewrite the daily leak-standard check in the customer plan so temperature differences the plan allows cannot make a healthy air tester fail. (30 minutes)
  - Tell Nicole in the cover note about the extra drying-step labour, the rack and cooling spaces needed, and the roughly 4% of good CP-340s re-tested. (30 minutes)
  - Add start-of-day check lines, with limits and space for results, to the nine daily run sheets that lack them. (25 minutes)
  - Correct the workbook's temperature pass checks to match the customer plan: 0.3 C, and lids between 40 and 45 C. (10 minutes)
- **2 hours 35 minutes**. The choice of testers, reject limits and validation method are sound and well supported. But the schedule clashes with the booked shift, one daily check would stop healthy equipment, and the manager is not told about needed people and space.
  - Fit the schedule to the test area's booking, which is second shift only and ends February 20: retime the run sheets or request daytime access, and secure February 23 for repeats. (40 minutes)
  - Reset the start-of-shift leak standard check in the customer plan, because allowed temperature differences can make a healthy tester fail the 10% band and stop production. (40 minutes)
  - Work out the labour for hand-connecting every plate to the new drying rack, and add the extra people needed from Q2 and Q3 to the cover note. (25 minutes)
  - Add start-of-day check lines, with limits and space for results, to the nine daily run sheets after February 9. (25 minutes)
  - Change the workbook's temperature checks to match the customer plan: 0.3 C difference, and lids at 40 to 45 C, so a block breaking the rules cannot show PASS. (15 minutes)
  - Add the 57 rack places in the test area and 14 cooling places needed by Q3 to the cover note's request list. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The run sheets are timed for the day shift, with plates racked before 7:30 and heating from 8:00. The test area is booked for this work on second shift only, and nobody is told of the clash or asked for daytime access. *(fact or figure)*
2. The only spare day for repeat runs is February 23, but the test area is booked only from February 9 to 20. The manager is not asked to extend the booking, so there is no usable spare day. *(reasoning or advice)*
3. The plan adds a hand-connected drying step for every plate, but the staffing advice leaves out the labour. By the workbook's own figures it needs about one extra person per shift in Q2 and two from Q3. *(missing)*
4. The daily check requires the leak standard to read within 10% of its average. Temperature differences the plan allows can move the reading about 20%, so a healthy tester would often fail, stopping work and holding good plates. *(reasoning or advice)*
5. The workbook's pass checks are looser than the rules in the customer's plan: 0.25 C instead of 0.3 C, and lids at 39.5 to 45.5 C instead of 40 to 45 C. A test block that breaks the rules can still show PASS. *(does not work)*
6. The method needs 57 rack places in the test area and 14 cooling places by Q3. The workbook calculates these, but the cover note's request list leaves them out, so nobody will provide the space. *(missing)*
7. Lucas is told to stop if a start-of-day check fails, but only the February 9 sheet has lines for it. The other nine daily sheets give no prompt and no place to record the result. *(missing)*

Slips that would do no harm:

1. Testing CP-340 plates in pairs sends about 4% of good ones for re-test, because a good plate fails along with a leaking partner. Planning allows 1%. The time is counted, but the manager is not told. *(missing)*

The verdict: The technical core is sound: the right tester for each plate, correct leak limits, and a validation that can prove them. The practical side needs fixing first: wrong-shift run sheets, no usable spare day, uncounted drying labour, and an over-tight daily check.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | better | better | better |
| What it does best | It picks the right tester for each plate and proves it, catching the missed-flush, wet-plate, lid-pressure and leak-standard problems hidden in the files. | It picks the right tester for each plate, proves it from the trial data, and catches hidden traps like wet plates and the skipped helium flush. | It picks the right tester for each plate and proves it with sound conversions, catching the skipped helium flush, wet plates and lid pressure limit. |
| What holds it back | Run sheets assume daytime access and a February 23 spare day, though the leak cell is booked second shift only, February 9 to 20. | The run schedule ignores that the test area is booked on second shift only until February 20, and the new drying step's labour and rack space go unmentioned. | The run sheets assume day-shift work and a spare day outside the booked second-shift window, and the drying step's labour and rack space go unrequested. |
| Why this grade | The hard engineering is right, and most professionals would miss some of these traps. The customer plan is close to ready to send. The shift clash, staffing gap and tight daily check need fixing but don't undermine the method. | The central engineering is right and well evidenced, and most professionals would miss several problems it catches. The scheduling, staffing and daily-check mistakes are real, but can be fixed with a few calls and small edits before February 9. | The hard engineering is right and well proven, including traps many engineers would miss. The shift clash, missing labour and loose workbook checks are real, but can be fixed before February 9 without changing the method. |

<details>
<summary>1 report that did not hold when checked</summary>

- The 'worst summer case' for the CP-210 stops at 36 C, below the hottest cell temperature the plan itself quotes. It does not reach the top of the conditions it is meant to prove under SPR-0417 5.2.
  - Dropped: The warming rate drives the error and is reproduced. Going from 36 to 38 C shifts readings about 0.5%, the limit allows for 38 C, and July runs follow.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Limit conversions recalculated (5.84 Pa/s for CP-210, 3.2E-03 for helium at 2.40 bar abs; LS-07 = 92% and LH-02 = 98% of limit): all match
- January traces re-run at several settle and test times: means, scatter, repeatability shares (17/32/291%) and the LS-07 readings match. Longer tests do not cut the scatter
- HC-40 data: port A at 95% of expected, port B at 29%, lowest run 16%, good plates at most 6.5E-05: all match
- July log: 27.6 to 37.7 C, about 3 C an hour after Door 4 opens. CP-210 within 0.5 C of the cell 99.65% of the time after 45 min: matches
- Capacity: DPX-2 80%, HC-40 96%, all three on DPX-2 159%, CP-340 singly 129%. Formulas trace and match. Purge-rack labour is not counted
- Lid pressures against the prints: 2.45 bar maximum on the CP-480 against 2.5 allowed: correct
- Statistics: k = 3.064 at n = 30, 299 runs with no misses, Anderson-Darling 1% value 1.035, scale factors 0.942 and 0.980: correct
- Filled every run sheet with made-up readings and recalculated: Results, Gauge study, Leakers and Normality all work with no errors
- Run count R052 to R741 is 690, matching Table 3. The same plate is never repeated within 6 runs in the gauge studies
- Compared run sheet times and dates with the leak cell booking in the routing workbook: conflicts found
- Looked for start-of-day check lines on each day sheet: only February 9 has them
- Viewed the cover note, plan pages 1, 2, 3 and 5, and two workbook pages: readable. The cover note is one page and the plan is seven

Inspector 2:

- Recomputed the equivalent limits (5.84 Pa/s = 0.393 sccm; 3.20e-3 mbar·L/s) and the LS-07, LS-11 and LH-02 conversions from the spec, prints and certificates: all correct
- Recomputed the DPX-2 trial means, scatter, LS-07 increments and temperature slopes from Lucas's raw traces: they match the workbook and Table 2
- Recomputed the HC-40 port A (95%) and port B (29%, lowest 16%) ratios and the 2.518 bar lid figure: correct
- Recomputed the capacity figures (80%, 96%, 159%, 129%, 2.6 spare hours, 20 s flush ceiling): correct
- Checked the k factors against the noncentral t distribution, the 299-run figure and the 690-run total: correct
- Filled every run sheet with made-up readings and recalculated: no errors, and the GRR ANOVA and Anderson-Darling values match my own calculation
- In that fill, block D and E plates were only 0.27 C from the cell: Results still said 'Conditions met: YES' and PASS, although the plan requires 0.3 C
- Checked the run-sheet times and dates against the validation booking in the routing workbook: they conflict on shift and on February 23
- Checked the shift-check tolerance against the plan's own temperature window and scatter: the 10% band is too narrow
- Rebuilt plate lag from the July log: about 99% of the time within 0.5 C after 45 min, log range 27.6 to 37.7 C: agrees
- Looked at the page images of the plan, the cover note and the first 14 workbook pages: readable; the plan is 7 pages and the cover note 1 page

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CONVERSION. Barometer 0.968 bar. Leaks this size flow as smooth viscous flow, so rate is proportional to (P\_in² − P\_out²)/viscosity, in absolute pressure. Spec basis: 3.0² − 0 = 9. Air at 2.5 bar gauge: 3.468² − 0.968² = 11.09. Viscosity ratio helium/air is 19.6/18.2 = 1.077. Limit = 5.0e-3 × 11.09/9 × 1.077 = 6.64e-3 mbar·L/s = 0.393 sccm (20 °C, 1013 mbar). At 2.0 bar gauge: 4.71e-3 mbar·L/s = 0.279 sccm.
   - The work **agrees**
2. LEAK STANDARDS. LS-07 is marked 0.262 sccm at 2.0 bar gauge to 1.013 bar. It flows 0.361 sccm at 2.5 bar gauge in Phoenix (92% of the limit) and 0.256 at 2.0 bar gauge (92%). LS-11 is 138% of the limit. LH-02 is 1.22e-3 at 1.5 bar absolute, so at 2.468 bar absolute it gives 3.30e-3, against a limit of 3.38e-3 there (98%).
   - The work **agrees**
3. PRESSURE-LOSS SIGNAL AT THE LIMIT. Volumes: plate 62/240/1150 mL + hose 37.7 + tester 9 + fixture 5 = 114/292/1202 mL. The trial implies about 115/300/1150 to 1260 mL. Signal: CP-210 about 5.7 to 5.8 Pa/s, CP-340 about 2.2 to 2.3, CP-480 about 0.37 to 0.42 (2.0 bar gauge).
   - The work **agrees**
4. TRIAL SPREAD. Standard deviation of good-part rate is about 0.2 Pa/s for all three once settled. Settling needed: about 15 to 20 s for CP-210, 30 s for CP-340, 60 s for CP-480. Good-part background is about 0.1 to 0.5 Pa/s, depending on the window. Signal/spread: CP-210 about 28, CP-340 about 11 to 13, CP-480 about 2. With 30 parts, at least about 6.1 (2 × 3.06) is needed before any temperature allowance. CP-480 fails at every time up to 120 s.
   - The work **agrees**
5. TEMPERATURE. 1 °C of gas temperature is about 1,176 Pa at 2.5 bar gauge, so 1 °C per hour is 0.33 Pa/s, whatever the plate volume. July weekday mornings 06:00 to 08:00 warm at 2.9 to 3.5 °C/h (door open, cooler off), giving 0.9 to 1.15 Pa/s of false gain. Evenings cool at about 1.3 to 2.2 °C/h (0.4 to 0.7 Pa/s of false loss). January is below 0.8 °C/h. CP-340 at 2.5 bar gauge: to catch leakers the reject limit must be below 0.1 + 2.2 − 1.1 − 0.6 = about 0.6 Pa/s. To avoid false rejects it must be above about 0.1 + 0.6 + 0.5 = 1.2. No value works. Raising the pressure to the print limit does not open the window. CP-210: the same sums give about 1.5 to 4.0 Pa/s, so about 3 Pa/s is a good choice (30 Pa over a 10 s test). Warm-part runs give 2.2, 1.4 and 0.85 Pa/s per °C above the cell for CP-210, CP-340 and CP-480. Rack cooling: CP-210 is within 0.5 °C at about 38 minutes. At Q3 rate (one a minute) that is a rack of about 40 parts.
   - The work **agrees**
6. CP-480 AND CP-340 ON HELIUM. The lid sees absolute fill pressure because the chamber is at vacuum. CP-480 limit is 2.5 bar, regulation ±0.05, so fill at 2.4 to 2.45 bar absolute; reject at or below 3.2e-3 to 3.33e-3 mbar·L/s, with some guard band (60% to 90% of the limit is normal). CP-340 print limit is 3.2 bar, so 3.0 bar absolute is allowed, with a limit of 5.0e-3. For two CP-340s together the total must be at or below the single-part limit; if the pair fails, test each alone. Two CP-340s (340 × 210 mm) fit the 800 × 450 mm chamber and need a new nest, about a day in the tool room.
   - The work **agrees**
7. HELIUM READINGS. Port A average is about 3.18e-3 against 3.30e-3 expected, so no correction. Port B is 0.5e-3 to 1.3e-3 at 10 s, rising to 1.2e-3 to 1.4e-3 after five minutes, because air at 0.968 bar was never flushed out. If it mixed fully the helium share would be about 61%.
   - The work **agrees**
8. WATER. 1 mg of water evaporating in the CP-340 test volume raises pressure by about 450 Pa, against a limit signal of about 44 Pa in a 20 s test. The low-loss (pressure gain) reject limit on the DPX-2, off by default, should be switched on so wet or warming parts are flagged. It is a useful extra but does not replace drying.
   - The work **agrees**
9. CAPACITY, Q3 per day: 900 CP-210, 320 CP-340, 160 CP-480. Time available is 2 × 7.5 h × 85% = 45,900 s per station or channel. HC-40 cycle is 100 s, or 115 s with flush, or 130 s for a pair with flush. CP-480: 18,400 s. CP-340 singly: 36,800 s (total 55,200, does not fit). CP-340 in pairs: 20,800 s (total 39,200, 85%; about 90% with re-tests). In Q2 singles still fit. CP-210 on the DPX-2 at 15 s settle and 10 s test is 56 s, or 50,400 channel-seconds, so it needs both channels (91,800 available).
   - The work **differs, and the work is right**: Gets 96% for the HC-40, not about 90%, by counting rejects, both partners' re-tests and shift checks.
10. SAMPLE SIZE. Pass/fail: 0.99^299 is just under 5%, so 299 with no misses. Available: 140, 75, 45. Forty-five with no misses proves only about 93.6%. One-sided normal tolerance factors (95% confidence, 99% of parts): n=30 3.064, 40 2.941, 45 2.898, 50 2.862, 60 2.807, 75 2.748. A check that the data are near normal is good practice.
   - The work **agrees**
11. ACCEPTABLE ALTERNATIVES. Vacuum evacuation in place of the flush. CP-340 on the DPX-2 in a conditioned enclosure, or with a matched reference part, if the drift allowance is calculated and proved under thermal challenge. Other test pressures within the print limits if every figure is rescaled. Other valid variables methods, such as a confidence bound on the miss rate. If no plate other than CP-210 is on the DPX-2, c11 applies to CP-210 only. Any sensible validation schedule inside February 9 to 20 is fine.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- January trial against July conditions (DPX-2 trial workbook, temperature log, gas law). The trial makes CP-340 look safe, with a limit signal about 11 times the spread. On July mornings the cell warms at 3 to 3.5 °C/h, which adds about 1.1 Pa/s of false pressure gain. A professional turns the drift into Pa/s, sees no workable reject limit for CP-340, and moves it or controls its temperature.
- Leak rates depend on pressure and gas (spec 4.1, leak standard certificates, trial, gas-flow knowledge). The customer limit and all three standards are quoted at conditions different from the tests. A professional converts with squared absolute pressures and viscosity, so LS-07 is the near-limit standard and LS-11 is too big, the reverse of what the marked values suggest.
- Vacuum outside the part (CP-480 print note 7, HC-40 sheet, spec 4.1). The spec's 3.0 bar absolute reference, or copying the DPX-2's 2.5 bar gauge, would overload a lid limited to 2.5 bar. A professional fills at or below 2.5 bar absolute and rescales the limit by pressure squared.
- Trapped air in the helium test (Wei's email, run file, HC-40 cycle table, LH-02 certificate). The detector seems to read high at port A and low at port B. It is correct at A, and at B the leak is fed with air because the flush is skipped. A professional refuses the correction factor, turns on the flush and challenges port B.
- Water in the parts (Lucas's email, set-aside traces, routing, spec 4.4). Runs that gained pressure were blamed on a valve. They came wet from proof and wash. Water can hide leaks, but moving the test ahead of proof breaks the spec. A professional adds verified drying, or dry-gas proof, and keeps the order.
- Too few parts for the usual sample size (spec 5.1, Parts for validation sheet, statistics). 299 different assemblies are not available, and repeat runs on one part are not new evidence about other parts. A professional uses measured values with tolerance factors.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Is the customer's helium limit correctly converted to air at the DPX-2 test pressure? | Uses absolute pressures squared (P\_in² − P\_out²) and the helium/air viscosity ratio (about 1.08). At 2.5 bar gauge the air limit is about 6.6e-3 mbar·L/s, which is about 0.39 sccm (accept 6.3e-3 to 7.0e-3, or 0.37 to 0.41 sccm). At another test pressure, accept 5.0e-3 × (P\_in² − P\_out²)/9 × 1.08, with pressures in bar absolute. |
| c2 | 7 | Is the pressure-loss rate at the limit right for each plate? | Gives about 5.7 Pa/s for CP-210 and 2.2 Pa/s for CP-340 at 2.5 bar gauge, and about 0.37 to 0.42 Pa/s for CP-480 at 2.0 bar gauge (each ±10%; scaled if another pressure is used). Reached either from total volume including the 38 mL hose, 9 mL tester and 5 mL fixture, or from the LS-07 runs after correcting LS-07's flow to the trial pressure (0.36 sccm at 2.5 bar gauge, not the marked 0.262). |
| c3 | 7 | Is the CP-480 taken off the DPX-2, with trial numbers showing why? | Puts CP-480 on the HC-40 helium chamber. Shows the limit signal (about 0.4 Pa/s) is only about 2 times the run-to-run spread (about 0.2 Pa/s), when about 6 times is needed to separate good from leaking, and that a longer test time does not fix it. |
| c4 | 11 | Does the plan recognise that CP-340 passes the January trial but fails on the DPX-2 in July? | Uses the July log to find cell warming of about 3 to 3.5 °C per hour on weekday mornings. Converts it to a false pressure gain of about 1.0 to 1.15 Pa/s, roughly half the 2.2 Pa/s limit signal, so a leaker can pass. Then either moves CP-340 to helium, or keeps it on the DPX-2 only inside a controlled enclosure with a stated drift limit (about 1.5 °C/h or tighter) or a comparable compensation, supported by numbers and proved under thermal challenge. |
| c5 | 8 | Are the CP-210 DPX-2 settings and reject limit set where they work all year? | Settle time is 15 s or more and test time about 10 s or more. The reject limit sits well below the limit signal of about 5.7 Pa/s: anywhere from about 1.5 to 4.0 Pa/s at 2.5 bar gauge (25% to 70% of the signal at other pressures), with margin shown for spread, summer drift (about 1.1 Pa/s) or both. Requires parts to cool to within about 0.5 °C of the cell, or about 35 minutes or longer on the rack after the dryer. |
| c6 | 8 | Does the CP-480 helium fill respect the lid limit, with the reject limit rescaled to match? | Recognises that with vacuum outside the lid sees the full absolute fill pressure. Sets the fill at or below 2.5 bar absolute (best 2.45 or less, to allow ±0.05 regulation). Rescales the limit as 5.0e-3 × (P/3)²: 3.47e-3 at 2.5, 3.33e-3 at 2.45, 3.2e-3 at 2.4 mbar·L/s. The machine's reject value is at or below that figure. |
| c7 | 8 | Are Wei's odd helium readings explained correctly and fixed by flushing the part? | Explains both. LH-02 should read about 3.3e-3 at 2.468 bar absolute, so the port A readings (about 3.2e-3) are right and the detector needs no correction factor. The low port B readings (0.5e-3 to 1.5e-3) come from air trapped at the far end, because the stored recipe skips the flush. Turns on the flush step (or evacuates the part first) and proves it with a leak standard at port B. |
| c8 | 9 | Is water left in the plates treated as able to hide a leak, and controlled before the test? | Links the two CP-340 runs that gained pressure (340-264017 and 340-264022) and the drops from the CP-480s to water left after hydrostatic proof, wash and a short dryer. Says water evaporating inside raises pressure, or blocks the leak path, so a leaker can pass. Sets a real dryness step with a check, such as vacuum drying to a pressure-rise limit, weighing or dew point, or changes proof to dry gas and deals with wash water. Keeps the leak test after proof, as spec 4.4 requires. |
| c9 | 6 | Is helium chamber time checked against the busiest quarter for the plates assigned to it? | Uses Q3 demand (160 CP-480 and 320 CP-340 a day) against about 45,900 s a day (two 7.5 h shifts at 85%). If both are on helium: one at a time with flush needs about 55,200 s and does not fit; CP-340 two at a time fits at about 39,200 s (85%), or near 90% with re-tests. Keeps the limit for a pair at the single-part limit, not doubled. If CP-340 stays on the DPX-2 in an enclosure: shows helium (about 18,400 s) and both DPX-2 channels (about 79,000 of 91,800 s) fit. |
| c10 | 9 | Does the sample plan prove 95% confidence and 99% detection with the parts that exist? | Sees that pass/fail counting needs 299 different assemblies with no misses, more than the 140, 75 and 45 on hand. Uses measured values with a one-sided tolerance factor instead: mean minus k × standard deviation stays above the reject limit. Correct k for the chosen n: 3.06 for 30, 2.94 for 40, 2.90 for 45, 2.81 for 60, 2.75 for 75 (±0.03). Counts different assemblies, not repeat runs, and does this for each part number. |
| c11 | 6 | Does February validation create July conditions on purpose for any plate on the DPX-2? | Runs leak detection with the cell or fixture warming at 3 °C per hour or faster (heater, tent or similar), as that is when leaks are hidden, and good parts while cooling or slightly warm, as that is when false rejects occur. The pass criterion must be met within the warming runs on their own, not pooled with normal ones. |
| c12 | 5 | Are the right leak standards used to challenge the test at the limit? | Uses LS-07 on the DPX-2, and shows it is about 92% of the limit at test pressure. Rejects LS-11 as the at-limit challenge because it really flows about 138% of the limit, although its marked 0.395 sccm looks like a match. Uses LH-02 on the HC-40, about 98% of the limit at any fill pressure. |
| c13 | 4 | Is the gauge study (GRR) built so its percentage means something? | States that the percentage is taken against the tolerance (zero or good-part background up to the reject limit or leak limit), not against part variation, because good plates all read near zero. Includes runs with a leak in line or known leakers so the study covers readings near the limit. |
| c14 | 4 | Could Lucas run the validation from the run sheets, and Nicole act on the note? | Run sheets list every run in order with plate, serial or serial slot, method, settings, leak standard and port, temperature condition and a blank for the result, with order mixed rather than grouped. The note says plainly on one page that all three plates cannot run on the DPX-2, that Charles must be told, and what Nicole must decide or request. |

Fatal mistakes:

- The CP-480 is tested with more than 2.5 bar across its lid, for example filled to 3.0 bar absolute in the vacuum chamber. This can permanently deform customer parts.
- The final plan puts all three plates on the open-floor DPX-2, so leaking CP-480 and CP-340 plates would ship as good.
- There is no usable reject limit for one or more of the three plates.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
