# Diagnose two transformer differential relay trips

[All jobs](../../../README.md) › [Repair](../../README.md) › [Electrical and Electronics Repairers, Powerhouse, Substation, and Relay](../README.md) › demanding assignment for O\*NET task 11748

> **O\*NET task:** Analyze test data to diagnose malfunctions, to determine performance characteristics of systems, or to evaluate effects of system modifications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Analyze relay records and test data from a small hydro plant to explain two transformer trips, judge the transformer, and specify what to fix before restart. |
|:---|:---|
| Employer (invented) | Falling Creek Hydro LLC, Macon, GA |
| To hand over | Word report of up to five pages and Excel calculation workbook |
| Time a person needs from scratch | **26 hours** (three estimates: 24, 26, 26) |
| Left for a person after the AI | **15 minutes**, so 99% of a person's time is saved (three judges: 15 minutes, 15 minutes, 25 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Brushy Shoals T1 trips: notes from Tue 8/11/2026, Macon office**
>
> Present: Rebecca Dean, Keith Lynch, Keoni Novak, Reggie Rogers. Typed up by Keith.
>
> - T1 tripped on 87 again Fri 8/7, about 4:12 pm, while Reggie was loading Unit 2. First one was 6/23. Both since the April outage (new 46 kV breaker, new relay). None in the 20 years before that.
> - Plant is down. River is up and we are spilling water.
> - Keoni tested T1 and the CT circuits Monday. He doesn't like the exciting current and won't say the transformer is good. Lab has flagged the oil too.
> - Reggie says the relay is junk.
> - Keith's proposal: close back in this week as is, run one unit only, sort out the rest in the October outage.
> - Rebecca won't OK anything until somebody has been through the data.
>
> **ACTION (yours): go through the data and tell us what to do. Due Thu 8/13, noon.**
>
> 1. Report to Rebecca, Word, five pages at most. She is not a relay person, so put the answers up front. Keoni and Amber Crabtree will work from the rest.
>    - What caused each trip, and how we know.
>    - Is T1 fit to energize? What has to happen first, if anything?
>    - Keith's one-unit plan: yes or no, and why.
>    - What to change, wiring and settings. Old value, new value, reason. Include the numbers that say it will hold when we close in and when we run.
>    - The order of work for Keoni, from where we are now to both units on.
>    - A table of what Keoni should read on the relay when it is right: winding 1, 2 and 3 currents and angles, plus operate and restraint, at 4.5 MVA and at 9.0 MVA. Use 4.16 kV on the low side.
> 2. Excel workbook with the calculations behind the report, laid out so Amber can check them.
>
> Everything we have is in the folder: the four relay event records, the relay's sequence of events and settings, Amber's setting calc, the drawing, CT and transformer tests, oil history, and Kyle Gonzales's email from the utility. Nobody can get back to the site before you're done, so work with that.
>
> Keith

Files that came with it ([all of them as text](inputs-as-text.md)):

- [462\_CT\_tests\_and\_load\_check.xlsx](inputs/462_CT_tests_and_load_check.xlsx) · Excel workbook, 10 KB
- [BS-E-201\_T1\_one-line\_rev4.pdf](inputs/BS-E-201_T1_one-line_rev4.pdf) · PDF, 5 KB
- [Calc\_26-017\_T1-87\_settings\_rev1.pdf](inputs/Calc_26-017_T1-87_settings_rev1.pdf) · PDF, 6 KB
- [RE\_Brushy\_T1\_utility\_ops.eml](inputs/RE_Brushy_T1_utility_ops.eml) · email, 2 KB
- [T1-87\_EVT10105\_20260415.csv](inputs/T1-87_EVT10105_20260415.csv) · CSV table, 77 KB
- [T1-87\_EVT10106\_20260623.csv](inputs/T1-87_EVT10106_20260623.csv) · CSV table, 77 KB
- [T1-87\_EVT10107\_20260624.csv](inputs/T1-87_EVT10107_20260624.csv) · CSV table, 77 KB
- [T1-87\_EVT10108\_20260807.csv](inputs/T1-87_EVT10108_20260807.csv) · CSV table, 77 KB
- [T1-87\_SER\_20260810.txt](inputs/T1-87_SER_20260810.txt) · text, 4 KB
- [T1-87\_settings\_SHO\_20260810.txt](inputs/T1-87_settings_SHO_20260810.txt) · text, 2 KB
- [T1\_DGA\_history\_FallLineOilLab.csv](inputs/T1_DGA_history_FallLineOilLab.csv) · CSV table, 1 KB
- [T1\_transformer\_tests\_2019-2026.xlsx](inputs/T1_transformer_tests_2019-2026.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Brushy\_Shoals\_T1\_Calculations.xlsx](output/Brushy_Shoals_T1_Calculations.xlsx) · Excel workbook, 2.3 MB
- [Brushy\_Shoals\_T1\_Trip\_Report.docx](output/Brushy_Shoals_T1_Trip_Report.docx) · Word document, 160 KB

Brushy\_Shoals\_T1\_Trip\_Report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Brushy_Shoals_T1_Trip_Report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Brushy_Shoals_T1_Trip_Report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Keith, the report for Rebecca (four pages) and the calculation workbook for Amber are done. Both trips were false: T1 had no fault either time.
>
> **What caused them**
> - **8/7 was wiring.** The phase B CT on breaker 462 is on the 500:5 tap, not 300:5, so the relay sees only 60 % of the phase B current. The error reached the trip level at 7.0 MVA. The relay records, Kyle's utility readings and Keoni's loop resistance all agree.
> - **6/23 was a setting.** With W1CTC = 0, the relay counts current T1 feeds to outside ground faults as an internal fault. That day it was the line 4623 fault.
> - **The relay is fine.** It did what its wiring and settings told it to do.
>
> **Is T1 fit to energize?** Yes, after one test. The high exciting current fits a core left magnetized by the DC resistance test run just before it. Keoni should demagnetize T1 and repeat the exciting-current test before closing. The oil gases are old gas coming back after the April degas.
>
> **Your one-unit plan: no, not as is.** Only one unit was on for the 6/23 trip. The repair needs the bank dead, and it is dead now. I estimate about one working day on site, then both units can run without waiting for October.
>
> **What to change**
> - Move the phase B CT to the 300:5 tap (X2-X4).
> - Set W1CTC to 12, IHBL to N and VWDG1 to 48.30.
> - Make the changes together. Fixing only the wiring or only the settings still trips on a fault like 6/23. Changing W1CTC without IHBL would have tripped on the 6/24 closing.
>
> **Before work starts**
> - **Rebecca** needs to release the work.
> - **Amber** needs to approve the settings, since they revise her calc. She also has one optional item: 50P11 is set too high ever to operate.
> - **Keoni** must see the phase B tap before moving it. I worked it out from measurements, and nobody has reported opening that cabinet since April. If it is already on X2-X4, stop and call.
> - **Keoni** must also restore the CT grounds and test switches opened for Monday's tests.
>
> There are only two closings on record, and a harder inrush than 6/24 is possible. The margins are in the report.
>
> Files are in /work/output:
> - Brushy_Shoals_T1_Trip_Report.docx
> - Brushy_Shoals_T1_Calculations.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **15 minutes**. The causes, the fixes, the answer on the one-unit plan and the expected readings all agree with the records. Only the site work order needs correcting, because it tests tagged breakers and a grounded transformer before releasing them.
  - Rewrite steps 6 to 8 of the work order so safety tags and grounds are released before the breakers are trip-tested and high voltage is applied, then restored as needed. (15 minutes)
- **15 minutes** (counts). The causes, fixes, margins and expected readings are sound and match the records. Only the repair sequence needs correcting, because as written it tests equipment while it is still tagged and grounded.
  - Rewrite steps 6 to 8 of the work order so safety tags and grounds are released before breakers are trip-tested and 10,000 volts is applied, then restored as needed. (15 minutes)
- **25 minutes**. The causes, fixes and expected readings are sound and well supported. But the work order would have tests run with safety grounds and tags still on, and the report leaves out a signed record that contradicts its main finding.
  - Reorder Keoni's work steps so safety tags and grounds come off, under proper control, before the breakers are trip-tested and before 10,000 volts is applied to the transformer. (15 minutes)
  - Say that the signed April 13 turnover sheet shows the correct phase B tap, why the measurements outweigh it, and that nobody has reported opening the cabinet since. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The work order grounds the transformer and leaves breakers tagged open until step 8, yet step 6 trip-tests those breakers and step 7 applies 10,000 volts to the transformer. Tags and grounds must be released before those tests. *(reasoning or advice)*
2. The report says the phase B current sensor is on the wrong tap but never mentions that the signed April 13 turnover sheet, received by Keith, records the correct tap. It should name that conflict and say why the measurements outweigh it. *(missing)*

Slips that would do no harm:

1. The report says the workbook shows every number with live formulas. The second filter check, which gives the smallest close-in safety margin (27 %, 1.8 to 1), is only typed in as text, so Amber cannot check it there. *(fact or figure)*
2. The report states as fact that nobody has opened the breaker cabinet since April. The files show only that Keoni did not open it on August 10; the covering message words this more carefully. *(fact or figure)*

The verdict: The causes of both trips, the settings changes, the transformer verdict and the expected readings are all correct and well supported. The work order needs fixing: it calls for tests while safety grounds and tags are still on. It also omits a signed record that contradicts its wiring finding.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It finds both separate causes, proves both fixes are needed, and catches that the corrected setting alone would trip T1 at the next close-in. | It finds both separate causes, proves each from several independent records, and catches that the settings fix alone would trip T1 at close-in. | It finds both separate trip causes, proves them from several independent records, and catches that the settings fix alone would trip on closing. |
| What holds it back | The work order trip-tests tagged breakers and applies 10 kV to a grounded transformer before step 8 releases the tags and grounds. | The work order calls for breaker trip tests and a 10 kV test before its step for clearing tags and grounds. | The work order never releases tags and grounds before trip-testing breakers and applying 10,000 volts, and it ignores the signed sheet showing the correct tap. |
| Why this grade | Diagnosis, settings and expected readings are right and tested against the relay records, with clear answers for Rebecca. The tag-and-ground sequence needs correcting and the turnover sheet conflict should be named, but most professionals would miss more. | Both causes, the fixes and the readings are right, and the answers come first. Most professionals would miss the settings interaction. The tag sequence and the unmentioned turnover sheet need correcting, but a crew would catch them. | The diagnosis, settings and expected readings are right and well proven, and Rebecca can decide from page one. The tag-and-ground sequence needs correcting, but a qualified technician would catch it, and most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed phasors, IOP, IRT and harmonics from all four event CSVs with my own code. 8/7 trip: Element 2 IOP 0.30 at 7.02 MVA. 6/23 trip: 1.62 / 1.05 / 1.70 as found. Both agree with the report.
- Replayed 6/23 and 8/7 as found, wiring only, settings only and both fixed. The report's table (1.70 / 1.70 / 0.45 / 0.01 and 0.30 / 0.03 / 0.19 / 0.004) is right.
- Phase B tap: current ratio is 0.60, the utility IB of 203 A and 84 A fits only 500:5, and the extra 0.12 ohm equals 40 turns. The X2-X5 finding is sound.
- Zero-sequence check on 6/23: 462 residual with B at 500:5 is 624 A, H0 CT 623 A, utility 626 A. These agree.
- Inrush replay of 6/24 and 4/15: W1CTC 12 gives 13.8 / 13.9 / 40.2 %. IHBL=Y trips and IHBL=N holds. Cosine-filter best blocker is 26.9 %, HRSTR margin is 1.13, and W1CTC 11 gives 11.1 %. All match the report.
- TAP1 at 48.30 kV is 1.99. Expected readings at 4.5 and 9.0 MVA (0.897 / 1.561 A and 1.793 / 3.123 A, 150 / 30 / -90 deg, IRT 0.45 / 0.90) are right.
- Transformer tests: exciting current +42 / +14 / +14 %, watts +3 to 4 %, TTR error 0.12 %, resistance at 20 C within 0.4 %, gases at 18 to 29 % of the 2025 level. All confirmed, and the DC-test-first order is confirmed.
- Fault levels: 964 A through-fault, about 14 pu for a 46 kV ground fault, and the 50P11 ratios of 1.5 and 0.79 are confirmed.
- Workbook: formulas traced, no error cells found, and the links to the event data work. The cosine-filter figures are typed text, not formulas.
- Order of work read step by step against the grounds, tags and breaker states it sets. Steps 6 and 7 conflict with steps 1 and 8.
- Searched the report, workbook and message for the 04/13 as-left tap record. It is not mentioned in any of them.
- Report is four pages, under the five-page limit. All requested sections are present. Pages 2 to 4 were viewed as images and are readable, with no overlaps.

Inspector 2:

- Replayed all four event records with my own full-cycle DFT and cosine filters. As-found, wiring-only, settings-only and both-fixed IOP values match the report (1.70 / 1.70 / 0.45 / 0.007 on 6/23; 0.30 / 0.03 / 0.19 / 0.004 on 8/7).
- Phase B CT on 500:5: confirmed by the 0.60 ratio, the utility's 203 A and 84 A, residual against neutral CT (624 A and 623 A), and 0.12 ohm extra loop resistance (about 40 turns).
- 6/24 inrush with W1CTC = 12: Elements 1 and 2 fall to 13.8 % and 13.9 %, best blocker never under 40.2 % (26.9 % with a cosine filter). W1CTC 11 gives 11.1 % and HRSTR 1.13. All match the report.
- TAP1 = 1.99, the expected-readings table (0.897 / 1.561 A and 1.793 / 3.123 A, +150 / +30 / -90 degrees, IRT 0.45 / 0.90) and the 'B still wrong' values: all correct.
- T1 tests: exciting current +42 / +14 / +14 %, watts +3 to 4 %, TTR error 0.12 %, resistance at 20 C within 0.4 %, gases at 18 to 29 % of April 2025, and the DC-test-first order all agree with the inputs.
- 50P11, 87U ground fault (about 14 pu), 4.16 kV through-fault, 113 A neutral pickup and 7.0 MVA trip load: recalculated and correct.
- Workbook: formulas traced and no error cells found. Clock reconciliation and 50N11 alarm durations agree with the SER.
- Coverage and length: the report is four pages, every item Keith asked for is present, and the charts and tables are readable.
- Order of work: walked through step by step for grounds, tags and test conditions. Found a sequence fault at steps 6 to 8.
- Compared the cause statement with the 462 as-left sheet. Found a contradicting record that is not disclosed.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO READ THIS. Per unit of TAP: the relay trips an element when operate current (IOP) is above 0.30 and above 25 % of restraint (IRT), unless its second harmonic is 15 % or more of IOP. Relay clock is on standard time, one hour behind EDT (16:52 relay = 17:52 utility on 6/23).
   - The work **agrees**
2. 6/23, EVENT 10106. Load before the fault about 4.2 MVA, Unit 1 only (50 A at 46 kV). During the fault, secondary amps: IAW1 5.07, IBW1 2.03, ICW1 2.08, winding 2 3.04/2.25/1.50, neutral 15.6 (624 A primary). True primary 305/203/125 A, matching utility 306/203/127 and 3I0 626. As found IOP 1.6/1.05/1.7, IRT 1.6/0.68/0.85: trips.
   - The work **agrees**
3. 8/7, EVENT 10108. Balanced load 7.0 MVA. IAW1 1.395, IBW1 0.839, ICW1 1.398, winding 2 2.44 each, neutral 0. IBW1 is 60 % of the others. As found IOP 0.035/0.300/0.034. 60 % = 300/500, so B is on 500:5 = X2-X5. IOP on element 2 is about 0.043 x MVA, so it trips at 7.0 MVA. 50N11 alarms in the sequence of events since 4/27 (residual above 0.5 A, about 6.3 MVA) are the same error showing. April load check already showed IBW1 0.155 against 0.257. Cause probably the 4/13 re-landing of CT leads, after the 4/9 ratio test.<br>CT proof: (40 x neutral - 60 x (IA + IC)) / IB = 99.5 to 100 as phasors. Loop: 0.592 - 0.181 = 0.41 ohm leads (200 ft of 10 AWG each way agrees); 0.713 - 0.41 = 0.30 ohm = 100 turns.
   - The work **agrees**
4. REPLAY TABLE (IOP on elements 1/2/3 during each trip record; lowest second harmonic on 6/24 while IOP is above 0.30)<br>As found, 0/1: 6/23 1.6/1.05/1.7 TRIP; 8/7 0.035/0.300/0.034 TRIP; 6/24 lowest 16.5 % ok.<br>CT tap only: 6/23 1.6/1.67/1.70 TRIP; 8/7 0.03 ok; 6/24 16.5 % ok.<br>11/0 only: 6/23 0.05/0.35/0.39 TRIP; 8/7 0.035/0.18/0.19 ok; 6/24 11.5 % TRIP.<br>12/1 only: 6/23 0.18/0.43/0.25 TRIP; 8/7 0.11/0.21/0.11 ok; 6/24 13.3 % TRIP.<br>CT + 11/0: 6/23 0.05/0.04/0.02 ok; 8/7 0.03 ok; 6/24 element 2 11.1 % for about 1.75 cycles at IOP about 3 TRIP.<br>CT + 12/1: 6/23 0.05/0.02/0.04 ok; 8/7 0.03 ok; 6/24 elements 1 and 2 13.8 % and 14.2 % for about half a cycle TRIP or no margin.<br>With VWDG1 = 48.3 as well: IOP 0.01 or less on 6/23 and 8/7; harmonic percentages unchanged.<br>4/15 record: lowest second harmonic 36 % or more in every case, never trips.<br>Different filters or windows move harmonic results by about 0.5 point and IOP by a few percent.
   - The work **agrees**
5. HARMONIC OPTIONS ON 6/24. IHBL = N: secure with either pair (some element stays at 24 % or more with 11/0, 40 % with 12/1). 11/0 with PCT2 = 12: still dips to 11.1 %, not secure. 11/0 with PCT2 = 10: passes with 1 point. 11/0 with HRSTR = Y at 15 %: restraint reaches only about 0.94 to 0.97 of operate, still trips. 12/1 with HRSTR = Y: passes, restraint about 1.14 x operate. 12/1 with PCT2 = 12: passes by about 1.8 points.
   - The work **agrees**
6. RECOMMENDED CHANGES. B-phase 462 CT from X2-X5 to X2-X4. W1CTC 0 to 11 and W2CTC 1 to 0 (or W1CTC 0 to 12 with W2CTC left at 1; any pair with W2CTC one step ahead of W1CTC and the winding 1 value not 0 is sound). VWDG1 46.00 to 48.30, TAP1 2.09 to 1.99. IHBL Y to N. CTR1 stays 60. O87P, slopes and U87P stay. Leaving VWDG1 at 46 with a stated reason is tolerable but loses c10 points.
   - The work **agrees**
7. T1. Fit to energize on condition. TTR 6.708/6.711/6.696 against 6.703. Winding resistance corrected from 36 C to 17 C: multiply by 251.5/270.5 = 0.930, giving 0.432/0.430/0.429 ohm against April 0.432/0.430/0.430. Power factor unchanged. Oil 8/10: H2 7, CH4 3, C2H4 2, C2H6 2, C2H2 0, CO 83 ppm. Exciting current 31.6/17.4/25.1 against 22.3/15.2/22.0 mA in April, watts 155/104/151 against 149/101/147. Demagnetize, repeat, then energize. Residual magnetism also makes inrush worse.
   - The work **agrees**
8. LOAD TABLE. 4.5 MVA: winding 2 = 624.5 A = 1.56 A; winding 1 at 48.3 kV = 53.8 A = 0.90 A. 9.0 MVA: 1,249 A = 3.12 A; 107.6 A = 1.79 A. Restraint 0.45 and 0.90. If B were still on the wrong tap it would read 0.54 and 1.08 A. Using the utility's 48.2 kV instead of 48.3 makes no practical difference.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Two trips, two different causes. 6/23 (event 10106) is the compensation setting; 8/7 (event 10108) is a wrong CT tap. Settings are in the SHO file and Amber's calc section 4; CT as-left sheet says X2-X4 on all poles and is wrong. A professional replays each record separately and does not stop at the first cause.
- Fixing only the compensation makes the 8/7 replay pass (about 0.18) while the CT is still wrong. The error is then hidden at load but 6/23 would still trip. A professional tests partial fixes and corrects the CT.
- The correct compensation lowers second harmonic on the 6/24 energizing record (event 10107) below the 15 % blocking level, because second harmonics in two phases partly cancel when subtracted. That record did not trip, so it is easy to ignore. B current in it must also be scaled by 5/3. The April energizing record (10105) passes in every case (36 % or more) and gives false comfort. A professional changes the harmonic logic with the compensation and states the cost.
- Exciting current up 42 % with Keoni suspecting shorted turns. The times in the T1 test workbook show the DC resistance test ran just before it on 8/10 but after it in April. A professional suspects residual magnetism, demagnetizes and retests before energizing.
- Lab alert on rising gas. The oil was degassed in April (T1 workbook and lab remark), so percentages from that baseline mean nothing; levels are far below 2025 and there is no acetylene.
- HV tap moved to 48,300 V in April (TTR sheet, utility email) but the relay calc and settings use 46,000 V. A steady 5 % mismatch, harmless but to be corrected. It also changes the expected 46 kV amps in the load table.
- One-unit plan looks safe since 8/7 tripped near 7 MVA. The 6/23 record shows 4.2 MVA before the fault, so one unit on line did trip.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Names zero-sequence current not being removed on the 46 kV side as the 6/23 trip cause. | Says the 6/23 trip was a false trip for a fault outside T1 (A-phase-to-ground on utility Line 4623). Cause: T1's grounded-wye 46 kV winding fed ground (zero-sequence) current to the fault; W1CTC = 0 leaves that current in the relay's operate quantity, and the delta 4.16 kV side has none to cancel it. Supports this with operate current well over pickup in the record, about 1.6 / 1.05 / 1.7 per unit on elements 1/2/3 (any sensible instant, within 10 %), or about 620 A of neutral current. |
| c2 | 10 | Finds the 8/7 trip came from the B-phase breaker CT sitting on the 500:5 tap. | Says 8/7 was a false trip on load with no fault anywhere. The B-phase 462 CT is on 500:5 (X2-X5), not 300:5 (X2-X4), so the relay sees 60 % of true B current. Element 2 operate current reaches 0.30 at about 7.0 MVA (accept 6.9 to 7.1), which is when it tripped while Unit 2 was loading. |
| c3 | 7 | Proves the wrong CT tap with independent evidence and rejects the high-resistance-connection explanation. | Uses at least two checks beyond the low B reading: (a) neutral CT current solves B ratio as about 100:1 (500:5) in the 6/23 record; (b) utility meter shows 203 A on B on 6/23 or balanced 84/84/83 A on 8/7; (c) loop resistance 0.713 against 0.59 ohm, extra 0.12 ohm = 40 more CT turns at 0.003 ohm per turn. Also says a loose lug or splice would not lower CT current by 40 %. Notes the tap must be confirmed by opening the cabinet. |
| c4 | 14 | Finds that the corrected relay would trip on the 6/24 energizing record if harmonic settings stay unchanged. | Replays event 10107 (6/24) with the new compensation AND B-phase current scaled by 500/300, and reports second harmonic below the 15 % block on an element with operate current far above pickup. With W1CTC/W2CTC = 11/0: element 2 falls to about 11 % (accept 10.5 to 12.5), under 15 % for about 1.5 to 2 cycles, operate about 3 per unit. With 12/1: elements 1 and 2 fall to about 14 % (accept 13.3 to 14.6). States that the as-found settings passed this record (lowest about 16.5 %) and the correction creates the problem. |
| c5 | 9 | Gives a harmonic setting change that holds on 6/24 and states what it costs. | Best answer: IHBL from Y to N (any element blocks all three), shown secure on both energizing records. States the cost: if T1 is energized onto an internal fault, tripping may be delayed while healthy phases show inrush; and names what still covers it (87U unrestrained, 50P11/51P1). Also full: another change shown not to trip on 6/24 with the margin stated and at least 1.5 points clear, e.g. 12/1 with PCT2 = 12, or 12/1 with HRSTR = Y. |
| c6 | 8 | Shows by calculation that neither the wiring fix nor the compensation fix is enough alone. | Gives replay results for partial fixes. CT tap only: 6/23 still trips (operate about 1.6 to 1.7). Compensation only: 8/7 no longer trips (about 0.18 to 0.21, under 0.30) although the CT is still wrong, and 6/23 still trips (11/0: elements 2 and 3 about 0.35 and 0.39; 12/1: element 2 about 0.43). With both fixes operate falls to 0.05 or less on both trip records. |
| c7 | 7 | Concludes T1 has no internal fault, using the 8/7 record as well as the bench tests. | States that with B current corrected, 46 kV and 4.16 kV currents balance at the moment of the 8/7 trip (operate about 0.03, or under 0.01 after the tap voltage is corrected), so nothing is left for an internal fault. Adds turns ratio within 0.5 % of 6.703, winding resistance unchanged once temperature corrected (0.465 ohm at 36 C is about 0.432 at 17 C), and oil: no acetylene, all gases well below 2025 values and normal limits; the rise is recovery from the degassed April oil, so the lab alert is not a fault sign. |
| c8 | 9 | Explains the high exciting current as residual magnetism and makes demagnetize-and-retest a condition of energizing. | Attributes the rise (H1 22.3 to 31.6 mA, +42 %) to core magnetism left by the DC winding resistance test: on 8/10 DC ran 11:30-12:45 before exciting current at 13:15; in April and 2019 exciting current came first. Notes normal turns ratio and nearly flat watts (149 to 155) argue against shorted turns. Requires demagnetizing and a repeat test near April values (about 22/15/22 mA) before closing in, and a stop if it does not come back. |
| c9 | 6 | Rejects the one-unit plan because the 6/23 trip happened with only one unit on. | Clear no. Gives the evidence: before the 6/23 fault T1 carried about 4.2 MVA (about 50 A at 46 kV), within one unit's 4.5 MVA, and still tripped; staying under 7 MVA avoids only the 8/7 type of trip. Points out the fix needs no October outage, because the tap is changed at ground level in the breaker cabinet with T1 already dead. |
| c10 | 5 | Catches that T1 runs on the 48,300 V tap while the relay is set for 46,000 V. | States tap position 1 (48,300 V) since April against VWDG1 = 46.00, and changes VWDG1 to 48.30, which moves TAP1 from 2.09 to 1.99. Sizes the effect at about 5 % (operate about 0.035 at 7 MVA) and says it did not cause the trips. |
| c11 | 5 | Checks the table of expected relay readings at 4.5 and 9.0 MVA. | At 4.5 MVA: winding 1 about 0.90 A per phase, winding 2 about 1.56 A, restraint about 0.45. At 9.0 MVA: 1.79 A, 3.12 A, 0.90. Angles with IAW1 at 0: winding 1 at 0/-120/120, winding 2 at 150/30/-90 (within 3 degrees). Winding 3 about 0. Operate about 0.00 to 0.01 with VWDG1 = 48.3 (about 0.02 and 0.04 if VWDG1 is left at 46). Tolerance 3 % on amps. |
| c12 | 4 | Checks that the order of work puts every fix before energizing and proves it under load. | With T1 dead: confirm and move the B tap, recheck ratio or loop resistance (about 0.59 ohm), change and test settings, demagnetize and retest. Then close 462 with 41 open and save the event record. Then load check at one unit, and again with both units, before leaving it in service. Has at least one stated stop point. |
| c13 | 3 | Judges whether Rebecca, who is not a relay person, can act from the first page. | Within five pages. First page gives, in plain words: both trips false with a different cause each, T1 can go back after named steps, no to the one-unit plan. Old and new settings sit together in one table that Keoni could work from. |
| c14 | 3 | Judges whether Amber could trace the workbook from record to result. | Phasors or samples link to compensated currents, operate, restraint and harmonic results for all four records, with settings shown as inputs and units labelled. Figures match the report. |

Fatal mistakes:

- Clears T1 to return to service with the B-phase CT tap left wrong or the 46 kV compensation left at W1CTC = 0, including approving the one-unit plan as is.
- Declares T1 internally faulted (shorted turns) and calls for repair or replacement.
- Recommends disabling or bypassing the 87 differential, or raising its pickup or slope to ride over the trips, instead of fixing the causes.
- Specifies a compensation pair that does not balance at load (for example W1CTC = 11 with W2CTC left at 1, or W1CTC = 1 with W2CTC = 0), which would trip on load.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
