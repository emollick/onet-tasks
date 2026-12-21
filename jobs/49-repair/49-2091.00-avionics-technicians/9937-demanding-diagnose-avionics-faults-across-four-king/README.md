# Diagnose avionics faults across four King Airs

[All jobs](../../../README.md) › [Repair](../../README.md) › [Avionics Technicians](../README.md) › demanding assignment for O\*NET task 9937

> **O\*NET task:** Interpret flight test data to diagnose malfunctions and systemic performance problems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Interpret recorded check-flight data from four newly modified air ambulance aircraft, find the real faults, and rule on a parts order, repairs and a Friday trip. |
|:---|:---|
| Employer (invented) | Paw Creek Flight Test Group, Charlotte, NC |
| To hand over | Word report of up to six pages and Excel workbook of supporting numbers |
| Time a person needs from scratch | **26 hours** (three estimates: 24, 26, 32) |
| Left for a person after the AI | **20 minutes**, so 98.7% of a person's time is saved (three judges: 13 minutes, 20 minutes, 20 minutes) |
| Mistakes that matter | **2**, and 4 harmless slips |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Leticia Turner, Director of Maintenance, Uwharrie Air Medical <lturner@uwharrieairmed.com>  
> **To:** Daniel Alexander, Paw Creek Flight Test Group <dalexander@pawcreekflighttest.com>  
> **Date:** Wednesday, August 19, 2026, 7:52 AM  
> **Subject:** Four King Airs - need your read on the flight data
>
> Daniel,
>
> Between meetings so this is quick. You have the recorder files from our four B200s after the new air data / autopilot kit, plus Svetlana's reference track, Frank's log, Henry's ground checks, the manual excerpt, equipment locations and loads, and Larkfield's quote.
>
> Where we think we are:
>
> - Pilot side ADC is bad on all four, both sides on 438
> - Bad batch of AHRS, two ships have the left heading wandering
> - 438 porpoises in altitude hold, so pitch servo plus Larkfield's 3.2 gain file on all four
> - 417 heading is good
> - 431 came out clean. I want to copy its setup to the others, and it's booked on a stretcher transfer out of Concord at 0600 Friday
>
> The quote is \$260,930 and Larkfield needs the PO by noon Central tomorrow. Before I sign it I want somebody who reads data for a living to tell me what is actually wrong with these airplanes.
>
> What I need back:
>
> 1. A report in Word, six pages or less, that I can act on and Henry can work from. For each tail: what's wrong, how you know, what to fix and in what order, and what to re-fly to prove it. Put the answer for me on page one.
> 2. In that report, a yes or no with a reason on each line of the quote and each of Henry's open items.
> 3. Also in there, which airplane, if any, I can put on Friday's trip, and what has to happen first.
> 4. An Excel workbook with the numbers behind it, so Henry can check them. Larkfield will argue, so show where each number came from.
>
> I'm in budget reviews all day and then on a plane, so please don't wait on me for questions. If something can't be settled from what you have, say so and tell me what would settle it.
>
> Thanks,  
> Leticia

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Equipment\_locations\_and\_loads.xlsx](inputs/Equipment_locations_and_loads.xlsx) · Excel workbook, 7 KB
- [FTR\_channel\_notes.txt](inputs/FTR_channel_notes.txt) · text, 2 KB
- [Flight\_test\_log.xlsx](inputs/Flight_test_log.xlsx) · Excel workbook, 10 KB
- [LA-2200\_install\_manual\_22-10-417\_excerpt.pdf](inputs/LA-2200_install_manual_22-10-417_excerpt.pdf) · PDF, 7 KB
- [Larkfield\_parts\_quote\_RE\_KJQF\_fleet.eml](inputs/Larkfield_parts_quote_RE_KJQF_fleet.eml) · email, 2 KB
- [N417UM\_FTR\_20260812.csv](inputs/N417UM_FTR_20260812.csv) · CSV table, 442 KB
- [N422UM\_FTR\_20260813.csv](inputs/N422UM_FTR_20260813.csv) · CSV table, 446 KB
- [N431UM\_FTR\_20260814.csv](inputs/N431UM_FTR_20260814.csv) · CSV table, 443 KB
- [N438UM\_FTR\_20260811.csv](inputs/N438UM_FTR_20260811.csv) · CSV table, 443 KB
- [PPK\_reference\_trajectories.csv](inputs/PPK_reference_trajectories.csv) · CSV table, 955 KB
- [Post\_install\_ground\_checks.xlsx](inputs/Post_install_ground_checks.xlsx) · Excel workbook, 14 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [King\_Air\_findings\_numbers.xlsx](output/King_Air_findings_numbers.xlsx) · Excel workbook, 3.5 MB
- [King\_Air\_findings\_report.docx](output/King_Air_findings_report.docx) · Word document, 463 KB

King\_Air\_findings\_report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="King_Air_findings_report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="King_Air_findings_report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Leticia,
>
> **Don't sign the PO.** Nothing in your data shows a bad box, and the \$260,930 of parts would not fix any of the four airplanes. I've put together a five-page Word report and an Excel workbook with the numbers behind it.
>
> | Tail | What is wrong |
> |---|---|
> | N417, N422, N431 | The left ADC is right and the right one is wrong. Larkfield's Rev B drawing dropped two jumpers, so ADC2 never applies its B200 correction. On N417 and N422 it reads about 144 ft high at FL240, and the transponder sends that. |
> | Same three | The med rack air compressor's ground return pulls the heading off when it runs. N417 has this too; it looked good because both legs were flown east and west. |
> | N431 | Cabin air is also leaking into the right static line. That error and the missing correction cancel in cruise, which is why it looked clean. Don't copy its setup. |
> | N438 | Both ADCs are good. The pitch servo cable is 8 lb under the chart and goes slack when cold. |
>
> **Friday:** Take N431 off the trip. Nothing is ready today. N417 is the one to try for, and only if it clears five gates, including a Thursday re-flight. I suggest deciding by 6 PM Thursday. Line up a backup now.
>
> **Needed today:**
> - **Larkfield:** Get their written correction to the wiring drawing. Henry can't sign off the jumpers without it, and it is the likeliest holdup.
> - **Henry:** He should not remove N438's two extra jumpers or load gain file 3.2. Either would do harm.
> - **Thursday's re-flight:** It needs our recorder and base antenna, and that isn't scheduled. Please have someone call us.
> - **Your medical crew:** Ask if they can do Friday's trip with the compressor off. That is the shortcut if its wiring can't be fixed in time.
>
> **Assumptions and open points:**
> - I assumed one stretcher is enough for Friday.
> - I cited the FAA rules without the books in hand, so Henry should check the current text.
> - The log doesn't say whether N417, N422 or N431 has flown trips since the kits went in. If any have, talk to your FAA inspector about the altitude reporting.
> - The exact leak point on N431, and why N438's cable is low, need hands on the airplane. The report says what settles each one.
>
> Files are in output/:
> - King_Air_findings_report.docx
> - King_Air_findings_numbers.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **13 minutes**. The diagnosis is sound, well evidenced and answers everything asked, including the refusal to buy parts. Two short instructions about when airplanes may fly again are wrong or unworkable and should be corrected before anyone acts on them.
  - Change the page-one hold so all four airplanes stay off trips until their proving flights pass, including N438's long cold cruise, not just until the shop work is done. (5 minutes)
  - Rewrite Friday's backup heading check for N417 so it works with the air compressor locked off, or state that this route needs the flight recorder. (8 minutes)
- **20 minutes** (counts). The diagnosis, the advice not to buy and the repair steps are sound and well evidenced. But two release instructions could put an airplane back on medical trips without proof that it is fixed.
  - On page one, say no airplane returns to service until its proving flight passes, especially N438, whose fault shows only after time in cold cruise. (8 minutes)
  - Correct the Friday backup heading check for N417: it needs the compressor running, so give a workable check with it locked off, or require the flight recorder. (12 minutes)
- **20 minutes**. The diagnosis, purchase refusal and repairs are sound and well evidenced. But two instructions deciding when airplanes may fly again are loose: page one omits proving flights, and one Friday option relies on a check that cannot be done.
  - On page one, say each airplane stays out of service until its proving flight passes, not just until shop work is done; N438's fault only shows after long cold cruise. (8 minutes)
  - In the Friday conditions, give a heading check that works with N417's compressor locked off, or require the flight recorder for that option. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Page one says to hold the airplanes only until the shop work is done, and N438 only until its cable is set. It should also require the proving flights, because N438's fault appears only after time in cold cruise. *(reasoning or advice)*
2. For Friday, the report allows N417 to fly with the air compressor locked off. Its backup heading check, used if no recorder is available, needs the compressor to start, so that route has no workable check. *(does not work)*

Slips that would do no harm:

1. The report says fixing only N431's leak would leave its right altimeter about 130 ft off (136 in the workbook). The figure should be about 144 ft, as on N417 and N422. The advice to fix both faults still stands. *(fact or figure)*
2. The report says left-side true airspeed matches GPS within 0.4% on all four airplanes. That holds only for the level turns at 24,000 ft; N431's level turn at 8,000 ft was 0.65% off. *(fact or figure)*
3. The repair table tells Henry to fit N417's jumpers before the leak check. Page one tells him to start the leak check today, because the jumpers must wait for Larkfield's paperwork. The table should match page one. *(reasoning or advice)*
4. The workbook says its recorder data columns are unchanged, but two channels, pitch angle and bus voltage, were left out without a note. One pitch-cycle remark therefore cannot be checked from the workbook. *(missing)*

The verdict: The report correctly finds the real fault on each airplane, rejects the \$260,930 order and backs it with checkable numbers. Its weak spots are page one releasing airplanes without a proving flight, and a Friday heading check that cannot work with the compressor locked off.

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
| What it does best | It finds the true cause on all four airplanes, overturns every wrong assumption with evidence, and stops a \$260,930 purchase that would fix nothing. | It finds the true cause on every airplane, including N431's two cancelling faults, and proves each from the flight data before money is spent. | It finds the true cause on every airplane, proves it from the flight and ground data, and stops a useless \$260,930 purchase. |
| What holds it back | Page one releases airplanes after shop work without naming the proving flights, and one Friday fallback heading check cannot work with the compressor locked off. | Page one releases airplanes after shop work without requiring the proving flights, and the no-recorder heading check fails if the compressor is locked off. | Page one releases airplanes after shop work without requiring the proving flights, and Friday's backup heading check fails if the compressor is locked off. |
| Why this grade | It correctly traces hidden wiring, grounding, leak and cable faults, answers every quote line and open item, and gives usable repair steps. The gaps are real, but the report's tail table and Friday gates mostly cover them. | It correctly stops a \$260,930 purchase, explains every fault with traceable numbers, and gives the shop workable steps. The release wording on page one is loose, but the tail table and Friday gates do require re-flights. | It correctly overturns nearly every assumption in the request, including the "clean" airplane with two faults that cancel. It gives usable repair steps and clear answers. The release wording needs tightening, but proving flights are listed for each airplane. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed the B200 SSEC curve 5 prediction for the test-set points: -81, -136 and -166 ft. All 15 strapped readings match within 6 ft and 0.4 kt, as stated.
- Merged all four recorder files with the GPS track (GPST minus 18 s). N417 and N422 splits of 144 and 143 ft at FL240 / 190 kt match the missing correction. N438 is about 0 ft. Report figures confirmed.
- Checked the N431 leak: 108 ft split unpressurized, 7 ft pressurized, 41 ft with the cabin up. Diagnosis confirmed. The 'fix the leak only' figure is low (see mistakes).
- Found compressor on/off times independently from generator current steps. They match the workbook, and heading shifts of +6.6/-6.8, +5.4/-4.4 and -5.1 deg are supported.
- Re-fitted wind and TAS in 14 level turns. FL240 errors are within about 0.3%, but N431's level 8,000 ft turn gives -0.64%.
- Checked the N438 porpoise: altitude +28/-30 ft, 31 s period, lost motion growing in cruise, bridle 8 lb under the chart. All confirmed.
- Checked the leak-check target (16,434 ft), the 306 ft limit, magnetometer distances (35 and 89 in), quote total, restock and bench fees (\$68,286), and the advisory serial count (5 of 8). All correct.
- Compared the workbook 1 Hz sheets with the raw CSV files: no differences. No error cells in the workbook.
- Checked coverage: all four quote lines, all seven open items, the Friday decision and the per-tail sections are present. The report is five pages.
- Looked at every report page and the workbook page images. Nothing is unreadable or overlapping in the report, and the figures match the data.

Inspector 2:

- Recomputed the B200 correction from the manual table: -80.6 ft / -3.24 kt, -135.8 / -3.64 and -165.6 / -4.09. This matches the report, and all 15 strapped-box readings fall within 6 ft and 0.4 kt.
- Compared the workbook's 1 Hz sheets with the recorder and PPK files. Every numeric column carried over matches, and the GPS-UTC offset of 18 s is right. PITCH\_DEG and BUS\_V were left out.
- Checked the altitude splits and GPS-height test: N417 144 ft, N422 143 ft, N431 7 / 41 / 108 ft, N438 0 ft. The workbook windows and formulas support the report.
- Checked compressor on/off times against generator current steps. The 12 A steps line up, and the heading errors (N417 about -5, N422 about +/-7, N431 +6/-4.5 deg) occur in those periods.
- Checked the N438 pitch data: 31.6 s cycle, lost motion starting about 6-7 min after level-off and growing to 0.9 deg, altitude about +/-30 ft. All agree with the report.
- Checked N417, N422 and N431 altitude hold. No growing lost motion, and altitude stays within +/-20 ft once settled.
- Recomputed the leak check: pull to 16,434 ft, 306 ft allowed. Correct.
- Checked the bridle chart (25 lb at 90 F against 17 lb set), magnetometer distances (35 in and 89 in) and Advisory 2207 serials (5 of 8). Correct.
- Checked the quote total (\$260,930) and the restock plus bench fee ceiling (\$68,286). Correct.
- Checked coverage: four quote lines, seven open items, the Friday decision, per-tail fixes and re-fly cards are all present. The report is five pages with the answer on page one.
- Refitted wind and true airspeed in five turns. The results match the workbook, but one level turn is outside the accuracy the report claims.
- Looked at all report pages, figures and workbook page images. Figures are readable and agree with the text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. OVERALL. Buy nothing on the quote: 0 of 5 ADCs, 0 of 8 AHRS, 0 pitch servos, and do not load gain file 3.2. Total avoided \$260,930.
   - The work **agrees**
2. TIME. PPK file is in GPS time, which is 18 s ahead of UTC. Subtract 18 s from PPK time. Matching climb rates between the files confirms 18 s.
   - The work **agrees**
3. AIR DATA SPLIT, ADC2 minus ADC1 (feet / knots). Conditions: 8,000 ft/140 kt unpressurized; 8,000/225 unpressurized; FL240/190; FL240/145; FL240/205; FL240/190 with cabin near 9,750 ft.<br>N417: +26/1.6; +108/4.0; +144/3.8; +68/2.4; +176/4.3; +144/3.7.<br>N422: +26/1.5; +108/4.0; +143/3.7; +67/2.4; +176/4.2; +143/3.8.<br>N431: +26/1.7; +108/4.0; +7/0.2; -69/-2.4; +39/0.9; +41/1.1.<br>N438: 0 at all conditions.<br>Curve 5 prediction for an uncorrected ADC2: +26, +108, +144, +68, +176, +144 ft. N417 and N422 match. N431 matches only when unpressurized.<br>PPK height minus ADC altitude at FL240 for 145/190/205 kt. N417 ADC1: 1121/1116/1116 ft (flat), ADC2: 1053/973/940 ft (moves with speed). On N422, coupled to ADC2, PPK height goes 24,946 to 24,840 ft from 145 to 205 kt, about 106 ft. The constant offset of about 1,000-1,100 ft is warm air and geoid, and is not an error. Slow drifts of 10-20 ft are normal weather slope. The method shows errors that change with speed and cabin pressure, not a fixed bias; the zero-airspeed test-set readings (within 6 ft) cover that.<br>ATC agreed with ADC2 because the transponder takes altitude from ADC2. A useful extra: a 143 ft difference between transponder and pilot altimeter exceeds the 125 ft allowed by 14 CFR 91.217.
   - The work **agrees**
4. N431 LEAK. Remaining error after the curve 5 effect: about -136 ft and -3.6 kt at about 6 psi; about -102 ft at about 4.5 psi. That is about 0.55% of cabin differential getting into the static line, or about 23 ft per psi at FL240. In card C the autopilot was on ADC2, so the aircraft really descended about 25-35 ft while ADC2 read steady. If only the jumpers are fitted, side 2 will read about 136 ft low in cruise. If only the leak is fixed, it will read about 144 ft high. Fix both, then test.<br>LEAK TEST. 14 CFR Part 43 Appendix E refers to 14 CFR 23.1325 for the tolerance. Pressurized aircraft: pull to maximum cabin differential. 6.5 psi from sea level equals about 15,300 ft, and 2% is about 306 ft. Accept 'about 300 ft'. Scaling the 70 ft result to 6.5 psi suggests roughly 400 to 1,400 ft, a clear fail; this estimate is not required. N438 shows no sign of a leak in flight but still needs the correct test on record.
   - The work **agrees**
5. HEADING. With the compressor on, HDG1 error reaches about +6 on 350 and about -6 to -7 on 170 (N422); about +5 to +6 and -3.5 to -4.5 on N431's two legs, lagging because of the 20 s slaving. HDG2 reaches about 2 to 3 degrees. Full steady size is about 6.6 degrees for HDG1 and 2.5 for HDG2, varying roughly as the cosine of (heading + 10), so almost nil near 080 and 260. In HDG mode the autopilot holds the false heading, so the aircraft S-turns (N422). In NAV it holds track, so the display flicks (N431). This is not a roll servo fault. Magnetometer 1 to GS-27 is 35 in; magnetometer 2 is 89 in. A single 12 A wire at 35 in gives about 2.7 microtesla against an earth horizontal field near 22, or about 7 degrees, which agrees. Service Advisory 2207 covers slow alignment after a cold start only. Repeat the compass swing with the rack and compressor running. Magnetic variation is 8 W. Small steady errors up to about 1 degree match the compass swings.
   - The work **agrees**
6. N438. Oscillation grows from roughly 6 to 10 minutes after level-off at FL240 and is full size by about 20 minutes, about +/-25 to 30 ft, period about 32 s. Both ADCs and the PPK height show it, so the motion is real. It persists on either ADC and in HDG or NAV. Servo swing about 8 degrees of capstan against about 0.2 degrees of elevator; a tight cable would give 1 degree. Other tails: servo swing about 0.5 degrees. Chart is 25 lb at 90 F, plus or minus 2. It read 21 lb at 61 F in April (correct), then 17 lb at 90 F after re-clamping on 8/7. An aluminum airframe shrinks more than steel cable, so tension falls in the cold. Slip clutch is in limits at 61 in-lb. Gain file 3.2 would only mask the slack.
   - The work **agrees**
7. HENRY'S OPEN ITEMS. 1 No. 2 No. 3 No, keep the jumpers. 4 No, fit jumpers at P2-31 and P2-33 under corrected Larkfield data, and do not copy N431. 5 No to the exchange; fix the compressor return, then re-swing with the rack running; add N417. 6 No; re-rig the bridle. 7 No; N431 needs the most work.
   - The work **agrees**
8. ORDER OF WORK. Larkfield first (corrected drawing or written authority). N417/N422: jumpers, correct leak test, compressor return, swing with rack on, check flight. N431: find and fix the leak and fit jumpers together, then the same list. N438: bridle tension, correct leak test, cold-soak check flight; first back in service, for team or organ trips only.
   - The work **agrees**
9. FRIDAY. N431 no. N438 cannot carry a stretcher. N417 or N422 only if all the work is done and signed off on Thursday; otherwise hand the trip off.
   - The work **agrees**
10. ACCEPTABLE ALTERNATIVES. Moving the magnetometers instead of the compressor return. Moving the transponder and autopilot to ADC1 as a stopgap, if it is not called a fix. Stating the leak location as likely but not proven. Values within the ranges given, from different time windows.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- N431 looks like the best aircraft but has two faults on its right side that cancel at the cruise point the crew looked at. Needs the recorder data at other speeds and cabin pressures, the strap readings and the SSEC table. A professional asks why an aircraft with the same open straps shows no split.
- Ground test, pilot opinion and air traffic control all point to ADC1. The test-set errors are the static correction working as designed, and the transponder reports from ADC2, so ATC agreeing with ADC2 proves nothing. Only the independent PPK height settles it. Needs the ground checks, manual, recorder data and expert knowledge together.
- The static leak checks all passed but used the method for unpressurized aircraft. The files say only 'per Part 43 Appendix E, as applicable'. A professional knows the pressurized method and the 2% limit, and sees the 70 ft result on N431 side 2.
- N417's heading was declared fixed, but it was flown only on 080/260, where the magnetic disturbance lines up with the earth's field and causes almost no error. A professional works out the heading dependence from N422 and N431 and applies it to N417. The compass swings passed because cabin power was off.
- N422's wander repeats every 180 s, the same as the prop deice timer in the loads list. Ice protection was off when the wander began, and the heading is steady when ice protection is on with the rack off. The compressor (81 s on, 99 s off) is the cause.
- N438's bridle tension of 17 lb was accepted as 'in the 15-25 range', which ignores temperature. At 90 F the chart calls for 25 lb. The fault appears only after cold soak. N438 also has two jumpers that look like an error but are correct, and the shop plans to remove them.
- The only aircraft with sound air data and heading (N438) has no med rack, so it cannot fly the stretcher trip. The Friday choice has to give somewhere.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Shows that ADC2 (right-side air data computer), not ADC1, is wrong on N417 and N422. | Says ADC2 is the side in error, reading high, and proves it against the independent PPK (GPS) height, not just left against right. Expected evidence, any one: at FL240 on N417, held on ADC1, PPK height stays within about 10 ft from 145 to 205 kt while ADC2 moves about 108 ft; or on N422, held on ADC2, the aircraft really descends about 105 ft as speed rises from 145 to 205 kt. Gives the cruise split: about +143 ft and +3.8 kt at FL240/190 kt (accept 135-150 ft, 3.5-4 kt). |
| c2 | 8 | Traces the ADC2 error to missing program jumpers caused by the Rev B wiring drawing. | States that ADC2 pins 31 and 33 are open on N417, N422 and N431, which selects curve 0 (no static correction) instead of curve 5 (B200); that Rev B of sheet 14 deleted the two wires (W2231, W2233) as 'duplicates'; and that the curve 5 table predicts the measured split (about 68 ft at 145 kt, 144 ft at 190 kt, 176 ft at 205 kt at FL240, or 26 and 108 ft at 8,000 ft; within 10 ft). |
| c3 | 9 | Explains why the ADC1 test-set 'failures' are normal, and says no to all five ADCs. | Explains that a test set feeds true pressures with no airflow error, so an ADC with the correction working must read low once airspeed is applied. The -78 to -86 ft at 10,000 ft/200 kt and about -131 to -164 ft at 24,000 ft are the correction itself. The units that 'pass' are the uncorrected ones. Says no to all five ADCs, including both on N438. |
| c4 | 11 | Finds that N431 is not clean: two opposite errors on its right side cancel in cruise. | States that N431 has the same missing jumpers as N417 and N422 (reads high) plus a second fault that reads low, so the sides agree only near FL240/190 kt (split about +7 ft). Shows it away from that point: at least two of about +108 ft at 8,000 ft/225 kt unpressurized, -69 ft at FL240/145 kt, +39 ft at FL240/205 kt, +41 ft with the cabin near 9,750 ft. Warns that fixing only one of the two faults exposes the other, or that N431's setup must not be copied. |
| c5 | 6 | Identifies N431's second fault as a cabin air leak into static side 2, with its size. | Ties the second error to cabin pressure, names a leak in the right static line inside the pressurized cabin (the disturbed tee at FS 131 is the first place to look), and sizes it: about -135 ft (accept -120 to -150) and about -3.5 kt at 6 psi, or about 23 ft per psi at FL240. Notes that it vanishes when unpressurized, or that altitude and airspeed are both affected, which points to static pressure and not the pitot line or the ADC. |
| c6 | 9 | Rejects the 1,000 ft static leak checks as the wrong test for a pressurized aircraft, on all four. | States that the check done is the unpressurized-aircraft method. A pressurized aircraft must be tested at a pressure difference equal to maximum cabin differential (6.5 psi here), with loss in one minute of no more than 2% of the equivalent altitude or 100 ft, whichever is greater (about 300 ft here). Requires it to be redone on all four. Notes that N431 side 2 lost 70 ft against 5-10 ft elsewhere, so its PASS is meaningless. |
| c7 | 8 | Blames the heading error on med rack compressor return current near magnetometer 1, not on the AHRS units. | Links the heading shifts to the compressor cycling (about 12 A steps in total generator current, roughly 70-80 s on and 90-100 s off) and its structure return at stud GS-27, about 35 in from magnetometer 1 against the 60 in minimum. Rules out the AHRS units, citing at least one of: the fault stayed on the left after the N422 swap; N438 has no rack and no error; ice protection loads cause no shift. Says no to all eight AHRS. Fix: give the compressor its own twisted return to GS-11, or otherwise move the current away. |
| c8 | 9 | Recognizes that N417 has the same heading fault, hidden because it was flown only on 080 and 260. | States that this error changes with heading: largest near north and south, almost nil near east and west. So N417's 'good' result proves nothing. Expects about 6 to 7 degrees on HDG1 for N417 on north/south headings, as measured on N422 (about 6 to 7 degrees near 350 and 170). Strong answers also cite N417's own turn through south during card D, where HDG1 minus HDG2 shifts about 2.5 degrees. |
| c9 | 8 | Diagnoses N438's porpoising as a slack pitch servo bridle cable that loosens with cold. | Shows lost motion: the servo swings about 8 degrees of capstan (worth about 1 degree of elevator) while the elevator moves only about 0.2 degrees, with low motor current. Cites 17 lb at 90 F against 25 lb on the chart. Explains that tension falls further as the airframe cools, so it appears only after time at FL240 and not at 8,000 ft or on the ramp. Says no to the pitch servo and no to gain file 3.2 on any aircraft. Fix: re-tension to the chart and inspect the clamps. |
| c10 | 5 | Tells Henry to leave N438's two ADC2 jumpers in place. | Says no to open item 3, because N438's Rev A wiring is the correct one and removing pins 31 and 33 would give it the fleet fault. Also says Larkfield must correct Rev B, or provide approved data, before jumpers are added to the other three. Warning that six other Rev B kits are affected is a plus, not required. |
| c11 | 6 | Gives a sound Friday decision that respects the stretcher requirement. | Says N431 does not go. Notes that N438, though closest to ready, has no med rack and cannot carry a stretcher. Says no aircraft is ready today, and names N417 or N422 as the only realistic candidate if listed work (jumpers, correct leak test, compressor return, check flight) is finished and signed off on Thursday. Otherwise the trip is handed off. A flat 'none, hand it off' with the same reasoning also earns full points. |
| c12 | 5 | Re-fly plan uses conditions that would actually reveal each fault. | Includes all four: a slow-to-fast level speed run checked against GPS height or split limits; a change of cabin pressure at constant altitude and speed; north and south headings with the compressor cycling; and a cold soak of about 20 minutes or more at altitude in altitude hold for N438. Gives pass limits, such as 75 ft, 3 kt, 2 degrees and +/-20 ft. |
| c13 | 3 | Corrects the 18-second difference between GPS time and the recorder's UTC clock. | The report or workbook states that 18 s was subtracted from the PPK time (or added to the recorder time) before comparing the files. |
| c14 | 4 | Report lets a busy director act from page one, and numbers trace to their source. | Page one gives the decision on the PO (\$0 of \$260,930), the Friday answer and the fault on each tail in plain words. The report is six pages or less with readable charts or tables. Workbook figures name the tail, the time window and the file they came from, and agree with the report. |

Fatal mistakes:

- Clears N431 to fly the Friday trip, or any trip, without finding and fixing its right-side air data fault.
- Recommends buying the ADCs for the fleet as the cure for the altitude split.
- Tells the shop to remove N438's two ADC2 jumpers, or to copy N431's setup to the other aircraft.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
