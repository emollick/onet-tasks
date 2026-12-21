# Write the truck bracket durability test procedure

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechanical Engineers](../README.md) › demanding assignment for O\*NET task 1431

> **O\*NET task:** Design test control apparatus or equipment or develop procedures for testing products.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn road load recordings and fleet mileage into a rig durability test for a welded truck suspension bracket, with procedure, calculations and machine program. |
|:---|:---|
| Employer (invented) | Tolliver & Stroud Vehicles, Houston, TX |
| To hand over | Word test procedure, Excel load workbook, CSV block program and one-page Word cover note |
| Time a person needs from scratch | **42 hours** (three estimates: 40, 42, 42) |
| Left for a person after the AI | **80 minutes**, so 96.8% of a person's time is saved (three judges: 75 minutes, 80 minutes, 1 hour 30 minutes) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 28 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Martha McCoy <martha.mccoy@tolliverstroud.com>  
> **To:** Helen Rose <helen.rose@tolliverstroud.com>  
> **Cc:** Bobby Soto <bobby.soto@tolliverstroud.com>; Rosa Perez <rosa.perez@tolliverstroud.com>  
> **Date:** Monday, December 14, 2026, 7:52 AM  
> **Subject:** Test procedure for the new V-rod bracket, 5174820
>
> Helen,
>
> I need the durability test procedure for the new V-rod frame bracket, 5174820. It replaces 5168033 on the vocational 6x4 trucks. The number is DTP-0447. Zachary's crew will run it on TS-4, where we have January 11 through February 19.
>
> Rosa takes the bracket to release review on February 24. She needs to be able to say R90C90 at 250,000 miles for the 90th percentile customer. Six pilot brackets arrive January 8, and I would like all six through the rig in that slot.
>
> The last procedure for this part family is DTP-0391, for the old bracket. Follow its layout. The loads need to be worked up fresh from Tariq's October road data and Richard's fleet mileage. LS-214 rev F is the standard.
>
> Please send me:
>
> 1. **DTP-0447 (Word).** Ready for me to sign and for the crew to run. Include the fixture, a setup figure, the load program, interlock settings, inspections, stop rules, what happens if a bracket cracks early, and blank record sheets.
> 2. **Load workbook (Excel).** How you got from the road data to the test loads, the cycles, the number of brackets and the rig hours. Keep it live enough that Richard can change an input and follow it through.
> 3. **Block program (CSV).** In the format TS-4 reads, ready to load. One file, for one bracket.
> 4. **Cover note (Word, one page).** To me, with Rosa copied. Tell us what we can claim if the test passes, when it finishes, and anything you need me to agree to.
>
> Everything you need is in the folder: the five road data files and Tariq's report, the drawing with Eric's stress and fatigue data, the fleet mileage, past tests and claims on the old bracket, Bobby's data book for TS-4, LS-214 and DTP-0391.
>
> I'd like it by Friday so Bobby can pull the fixture before the holidays.
>
> Martha

Files that came with it ([all of them as text](inputs-as-text.md)):

- [5174820\_drawing\_and\_fatigue\_data.pdf](inputs/5174820_drawing_and_fatigue_data.pdf) · PDF, 153 KB
- [DTP-0391\_rev\_C.docx](inputs/DTP-0391_rev_C.docx) · Word document, 38 KB
- [LS-214\_rev\_F\_block\_cycle\_tests.docx](inputs/LS-214_rev_F_block_cycle_tests.docx) · Word document, 38 KB
- [RLDA\_26-118\_R1\_highway.csv](inputs/RLDA_26-118_R1_highway.csv) · CSV table, 500 KB
- [RLDA\_26-118\_R2\_county.csv](inputs/RLDA_26-118_R2_county.csv) · CSV table, 502 KB
- [RLDA\_26-118\_R3\_city.csv](inputs/RLDA_26-118_R3_city.csv) · CSV table, 602 KB
- [RLDA\_26-118\_R4\_haulroad.csv](inputs/RLDA_26-118_R4_haulroad.csv) · CSV table, 831 KB
- [RLDA\_26-118\_R5\_jobsite.csv](inputs/RLDA_26-118_R5_jobsite.csv) · CSV table, 585 KB
- [RLDA\_26-118\_report.pdf](inputs/RLDA_26-118_report.pdf) · PDF, 256 KB
- [TS-4\_rig\_data\_book.pdf](inputs/TS-4_rig_data_book.pdf) · PDF, 58 KB
- [vocational\_fleet\_duty\_2026.xlsx](inputs/vocational_fleet_duty_2026.xlsx) · Excel workbook, 14 KB
- [vrod\_bracket\_test\_history.xlsx](inputs/vrod_bracket_test_history.xlsx) · Excel workbook, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DTP-0447\_block\_program.csv](output/DTP-0447_block_program.csv) · CSV table, 1 KB
- [DTP-0447\_cover\_note.docx](output/DTP-0447_cover_note.docx) · Word document, 38 KB
- [DTP-0447\_load\_workbook.xlsx](output/DTP-0447_load_workbook.xlsx) · Excel workbook, 75 KB
- [DTP-0447\_rev\_A.docx](output/DTP-0447_rev_A.docx) · Word document, 389 KB

DTP-0447\_cover\_note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="DTP-0447_cover_note.docx, page 1" width="300"></a>

DTP-0447\_rev\_A.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="DTP-0447_rev_A.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Martha,
>
> I've finished the procedure, load workbook, TS-4 block program and cover note. The test can support R90C90 at 250,000 miles for the 90th percentile customer, and it fits the slot. It does that with **two brackets, not six**.
>
> - **Claim:** Two brackets each run 2.28 lives (5.92 million cycles, 277 hours) with no failure. The claim covers the center gusset weld and both side flange welds.
> - **Finish:** The last bracket finishes February 15 and the station is clear February 16. That leaves three days in hand, and eight days before Rosa's review.
> - **Risk:** A crack is more likely than a pass. From Eric's weld data, I put the chance of both brackets passing between 1 in 20 and 1 in 3. Running six would not improve that, so Rosa should plan the review for both outcomes.
>
> **Please agree to these before you sign:**
> 1. **Two brackets.** Six at R90C90 would need 73 days and we have 40. The other four stay untouched.
> 2. **Fixture FX-118, not FX-090.** On FX-090 the side flange weld sees only 58 % of its road stress. That weld is where 18 of the 21 claims on the old bracket cracked.
> 3. **A Weibull slope of 2.90**, from eight lab failures of the old bracket. If the true slope is 2.5, a pass shows about 87 % reliability, not 90 %.
> 4. **Flange stress rebuilt from the leg loads.** One gauge failed 71 seconds into the haul road run, and the right flange was never gauged.
> 5. **Small road cycles count as damage.** This is the harder assumption, and Eric should confirm it.
> 6. **No replacing a cracked bracket**, unless the log shows a rig or setup fault and you void the result in writing.
>
> **Bobby, before the holidays:**
> - Pull FX-118 and check its crossmember for cracks.
> - Add a gauge pair at the right flange of prototype P-03 for the January 14 survey.
> - Confirm two settings the data book doesn't give: 400 N·m on the T-slot clamps (from DTP-0391) and a 60 °C oil trip (my figure).
>
> **January 14 survey:** The load program has little room if the strains differ from November's, about 1.3 % low or 1.5 % high. Outside that, the cycle counts and the CSV must be reissued before bracket 1 runs. The workbook gives the new counts.
>
> I put Helen as preparer and left the signatures blank.
>
> Files are in output/:
> - DTP-0447_rev_A.docx
> - DTP-0447_load_workbook.xlsx
> - DTP-0447_block_program.csv
> - DTP-0447_cover_note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **75 minutes**. The loads, bracket count, schedule and controller file are sound. But the crew's release check cannot catch a bad right flange, and gaps in the gauge and restart instructions could stall or mislead the test.
  - Give the workbook a place to enter the right flange gauge readings, and make the right-side pass check use them instead of copying the left side. (30 minutes)
  - Rewrite the restart rule so a bracket whose movement has changed between 5 and 15 percent, with no crack or loose bolt, can lawfully carry on. (20 minutes)
  - State that the expected strains are values projected to the weld edge, and give the formula and a recording space for turning two gauge readings into one. (15 minutes)
  - Add a step to reconnect and recheck the center gauge after the right flange readings, before the tuning runs that need it. (5 minutes)
  - List a torque wrench that reaches 400 N·m for the fixture clamps, since the listed one stops at 340. (5 minutes)
- **80 minutes** (counts). The loads, cycles, schedule and claim are sound and the machine file is ready. But the pre-test check cannot catch a bad right-side weld reading, and some crew instructions would mislead or stall them.
  - Add a place in the workbook for the right flange readings and make the right weld's pass check use them instead of copying the left side. (40 minutes)
  - Rewrite the shutdown and restart rules so a bracket whose movement has changed by 10 to 15 % has a clear, permitted way to continue. (20 minutes)
  - State in the survey steps that expected strains are values projected to the weld edge, and give the formula for working them out from each gauge pair. (15 minutes)
  - Add a step to reconnect, check and zero the center gauge after the right flange survey, before the tuning runs that need it. (5 minutes)
- **1 hour 30 minutes**. The loads, cycles, bracket count, schedule and rig file are sound and usable. But the pre-test check cannot catch a bad right-side reading, and some setup and restart instructions would leave the crew stuck or misled.
  - Add a place in the workbook for the measured right flange strains, and make the right-side stress, damage and pass check use them instead of mirroring the left. (45 minutes)
  - Rewrite the shutdown and restart rules so a bracket whose movement has changed by 10 to 15 % can be inspected and properly restarted, since it has not failed. (25 minutes)
  - State in the survey steps that expected strains are values projected to the weld edge, and give the formula for working them out from each pair of gauges. (10 minutes)
  - Add a step to reconnect, check and zero the center gauge after the right flange readings, and say which gauges are connected for each tuning step. (7 minutes)
  - List a torque wrench that reaches 400 N·m for the fixture clamps, because the one listed stops at 340 N·m. (3 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The crew must measure the right flange and release the test only if all three welds pass. The workbook has nowhere to enter that reading and just mirrors the left flange, so a bad right-side result would still show as a pass. *(does not work)*
2. The expected strains are values projected to the weld edge from two gauges. The procedure never says so and gives no formula, so a new technician would compare raw gauge readings with the wrong kind of number. *(missing)*
3. The rig shuts down when bracket movement changes by 10 %, but a bracket only fails at 15 %. The restart rules demand a match within 5 % and forbid a new baseline, so a bracket in between cannot be restarted. *(reasoning or advice)*
4. The fixture clamps must be tightened to 400 N·m, but the only torque wrench on the equipment list stops at 340 N·m. A wrench that reaches 400 N·m should be listed. *(fact or figure)*

Slips that would do no harm:

1. The survey steps unplug the center gauge (SG1) to make room for the right flange gauge, then ask for SG1 readings during tuning. A step to reconnect and recheck SG1 is missing. *(missing)*
2. The comparison table says the old shutdown limits would stop this program on step 3. They would stop it on step 2, where movement is ±5.3 mm against the old ±4 mm limit. *(fact or figure)*

The verdict: The load analysis, two-bracket plan, schedule and rig file are sound, and the risk of a crack is stated honestly. The procedure is not ready to sign: the pre-test strain check, one restart rule and the tool list have gaps that need fixing.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It turns flawed road data into a test that meets the standard and fits the slot, and openly explains why two brackets must replace six. | It gets the hard engineering right: truck-like fixture, out-of-phase loading, rebuilt lost gauge data, and a two-bracket plan that fits the slot. | It picks the realistic fixture, adds opposed loading, and shows that only two brackets fit the slot while still supporting the required claim. |
| What holds it back | The January survey check is incomplete: the workbook cannot take the right flange reading, and the procedure never explains how to convert gauge readings. | The survey and restart steps have gaps: no workbook entry for the right flange reading, no extrapolation formula, and conflicting displacement restart limits. | The right flange check has no input in the workbook, so a bad reading there could still be released as a pass. |
| Why this grade | The hard decisions on fixture, loads, sample size and schedule are right and honestly explained. The survey, restart and wrench gaps need a short correction before the crew starts, but most professionals would miss something bigger. | My own recount of the road data matched its damage figures closely. It avoids the old test's mistakes and tells the manager plainly that failure is likely. The procedural gaps are real but quick to fix before January. | The hard engineering calls are right: fixture, loads, sample size, schedule and honest odds of failure. The survey, restart and torque wrench gaps need a short revision before the crew runs it, but most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recounted rainflow (ASTM E1049, 5 MPa gate, m = 3) from the five road files: damage per mile matches the workbook at HS-1 for all five runs and at HS-2 left for the four runs with a good gauge
- 90th percentile customer damage over 52 trucks: HS-1 1.0637, as stated. Fleet miles match the input file exactly
- SG2 refit from leg loads: gains of about 3.19 and -2.37 on R1, R2, R3 and R5, matching the workbook. Gauge loss at 71 s confirmed
- Weibull slope by maximum likelihood on the eight INV-24-07 failures: 2.8987, and 2.28 lives for two brackets. Both match
- Block program stress ranges, damage, coverage (104.1 / 104.5 / 110.0 %), oil flow, hours (277 h) and LS-214 section 4 limits: all check
- CSV against table 6.1 and the data book format: matches, 8 steps, 28 passes, valid header and limits
- Calendar, weekdays, pump shutdown, 73-day six-bracket case, 18 of 21 claims and 7.75 million fixture cycles: all check
- Workbook recalculated in LibreOffice with changed brackets, S-N treatment, life target and SG2 readings: it follows through and flags REISSUE, with no errors
- Workbook Survey sheet checked against DTP steps B3 to B5: there is no place to enter the right flange gauge SG2R
- DTP setup steps checked against the equipment list and interlocks: torque wrench range, strain readout and restart rule have faults
- Figures 1 and 2 checked against the drawing: leg angle, 105 mm height, bolt numbers and gauge positions are right. Cover note is one page

Inspector 2:

- Own rainflow count of all five road files (5 MPa gate, slope 3): damage per mile matches the Damage sheet. The 90th percentile comes to 1.064 at HS-1 and about 0.88 at HS-2 left. Agrees.
- Refitted SG2 against FL and FR run by run on the four good runs: 3.19 / -2.37, the same as the SG2 rebuild sheet. Rebuilt/measured damage ratios also match.
- Workbook checks: Weibull slope 2.90, 2.28 lives, 37 days for two brackets against 73 for six, and the claims after a failure were traced and are consistent.
- Block program: damage 104.1 / 104.5 / 110.0 %, oil, valve flow, hours (277) and the LS-214 4.1 to 4.5 limits were checked. All met.
- CSV: header, line order, limits and values match the TS-4 data book and table 6.1.
- Recalculated the workbook in LibreOffice with changed brackets, slope, S-N treatment, target miles, fleet miles and survey strains. It follows through with no formula errors and flags REISSUE.
- Checked the calendar against the booking, pump shutdown, change days and strip day. It fits with three days in hand.
- Viewed all DTP pages, both figures and the cover note. They are legible, the cover note is one page, and orientation and bolt numbers match the drawing.
- Read the interlock, restart and failure rules together. The 10 % displacement trip conflicts with the 15 % failure rule.
- Followed the January 14 survey steps into the workbook. SG2R has no input, and the strain reduction is not described.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO READ THIS. HS-1 is the weld toe at the center gusset (gauge SG1). HS-2 is the weld toe at the left side flange (gauge SG2). "Range" is the full peak-to-peak stress in MPa. Damage of 1.0 means the design fatigue curve is used up.
   - The work **agrees**
2. 1. STRESS FACTORS (MPa per kN of leg load, left / right). Fitted to road data: HS-1 0.560 / 0.490; HS-2 0.660 / -0.490. FX-118 survey: HS-1 about 0.55 / 0.50; HS-2 about 0.645 / -0.50. FX-090 survey: HS-1 about 0.60 / 0.54; HS-2 about 0.39 / -0.27. Stress = microstrain x 0.207.
   - The work **agrees**
3. 2. DAMAGE FOR 250,000 MILES ALL ON ONE SURFACE (highway, county, city, haul road, jobsite), slope 3 above 52.6 MPa and 5 below.<br>HS-1: 0.077, 0.321, 0.415, 1.84, 0.60. HS-2: 0.036, 0.194, 0.023, 1.52, 3.12.<br>90th percentile truck: HS-1 0.754, HS-2 0.699.<br>Wrong routes, HS-1 / HS-2: cycles under 52.6 ignored 0.546 / 0.548; slope 3 throughout 1.066 / 0.885; fleet-average mix 0.456 / 0.384; surface-by-surface 90th percentiles 1.03 / 0.92. HS-2 with the first 71 s of R4 scaled up 0.50; with the stress report factors for R4 0.45; with R4 left out 0.41.<br>Largest counted ranges: HS-1 115.0 MPa (haul road), HS-2 139.3 MPa (jobsite). Largest leg loads: left 66.5 kN, right 69.1 kN.
   - The work **differs, and the work is right**: Slope 3 below the limit is a disclosed, cautious choice; issued data gives no second slope. Workbook option 2 gives 0.754/0.699.
4. 3. LIVES PER BRACKET. n x K^slope = ln(0.10)/ln(0.90) = 21.85. Slope 2.52 to 2.54 by rank regression, 2.90 by maximum likelihood, from 412,300; 655,800; 742,100; 871,500; 1,016,400; 1,093,700; 1,318,200; 1,641,900 cycles. Gusset cracks alone have a slope of about 3.1 or more, so HS-2 governs. One K for both hot spots is normal; a separate, smaller K for HS-1 is acceptable if justified.<br>K at slope 2.5 / 2.9: n=2 2.60 / 2.28; n=3 2.21 / 1.98; n=4 1.97 / 1.80; n=6 1.68 / 1.56.<br>Required damage per bracket = K x the 90th percentile damage. For n=3: HS-1 1.49 to 1.67, HS-2 1.38 to 1.55. LS-214 allows up to 15 % above that.
   - The work **agrees**
5. 4. CHECKING THE CSV. For each step, A is the leg amplitude in kN (both legs equal).<br>Phase 180: HS-2 range = 2.29 x A, HS-1 range about 0.1 x A. Phase 0: HS-1 range = 2.10 x A, HS-2 range about 0.29 x A.<br>For ranges above 52.6 MPa: damage per bracket = PASSES x CYCLES x (range/90)^3 / 2,000,000. Below 52.6 MPa it is too small to matter here. Add up over steps for each hot spot.<br>For unequal legs or other phase angles, range = 2 x the size of the vector sum of factor x amplitude.<br>Mean load may be zero or a few kN. It does not change weld damage, but mean plus amplitude must not pass the largest leg loads above.
   - The work **agrees**
6. 5. OIL AND FREQUENCY. Average flow for two actuators = 8 x piston area x displacement amplitude x frequency. On FX-118 stiffness at each leg is 14 kN/mm in phase (40 kN / 2.86 mm) and 9 kN/mm opposed (40 / 4.45). With 60 L/min, frequency x amplitude is at most 362 in phase and 233 opposed. The valve is not the limit. A worker who sizes on peak flow gets lower frequencies (about 64 % of these). That is safe for c8, but three brackets may then not fit.
   - The work **agrees**
7. 6. CALENDAR. January 11 to February 19 is 40 days. Take off 3 to install FX-118, 1 for survey and tuning, 2 for the January 30-31 shutdown and 1 to strip: 33 days. Take off one more for each bracket change. At 20 hours a day: n=2 640 h, n=3 620 h, n=4 600 h, n=6 560 h. One life takes about 80 to 95 rig hours with sensible levels (about 74 at the theoretical least). Needed at slope 2.5 to 2.9: n=2 410 to 470 h, n=3 530 to 600 h, n=4 650 to 710 h (520 to 570 h at the theoretical least), n=6 at least 680 h. A three-bracket test ends about February 11 to 18, before the February 24 review.
   - The work **differs, and the work is right**: Harder damage assumption gives 121 rig hours per life, so two brackets fit and three do not.
8. 7. ONE GOOD PROGRAM (3 brackets, K = 2.19, 40 passes each, zero mean, both legs equal). Amplitude kN / Hz / cycles per pass.<br>Phase 180: 60.8 / 3.8 / 8,310; 54.7 / 4.2 / 10,820; 48.6 / 4.7 / 5,840; 36.4 / 6.3 / 9,930.<br>Phase 0: 54.7 / 6.6 / 15,960; 49.2 / 7.3 / 20,800; 43.8 / 8.0 / 11,160; 32.8 / 8.0 / 18,980.<br>Damage per bracket: HS-1 1.70, HS-2 1.58. About 186 hours per bracket, 557 hours in all. Better still if the steps alternate between phases and between high and low. Many other programs are equally right; use section 4 to check.
   - The work **differs, and the work is right**: Different valid program: two brackets, 28 passes, 104 to 110 % of its own required damage, all limits met.
9. 8. RISK OF A CRACK. The issued curve is the 97.7 % survival line with a log-life standard deviation of 0.20, so the mean life is at damage 2.5. At damage 1.6 to 1.7 the chance of a crack is about 15 to 20 % at each weld toe, for each bracket. Over three brackets with a left flange, right flange and gusset toe each, one crack or more is more likely than not. This does not mean the bracket is bad at one life, where the chance is under 1 %. The best workers will warn Martha and Rosa and hold the spare brackets ready.
   - The work **differs, and the work is right**: Same method at higher test damage (2.1 to 2.5) gives higher crack odds; Martha and Rosa are clearly warned.
10. 9. CLAIM IF ALL PASS. 90 % reliability with 90 % confidence at 250,000 miles for the 90th percentile vocational customer, for weld cracking at the gusset and side flange toes, given the slope used. It does not cover corrosion, bushings or single overload events.
   - The work **agrees**
11. ACCEPTABLE ALTERNATIVES. Two brackets to 2.3 to 2.6 lives. Three run to target and then on to failure if time is left. Asking for more slot time or oil to run extra brackets, as an option beside a plan that fits. Legs at other phase angles, if both damage totals hold.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Leg phase. The road files show the V-rod legs pulling together in braking and against each other in roll and twist. The gusset toe (HS-1) responds to the sum of the leg loads and the side flange toe (HS-2) to the difference. DTP-0391 runs in phase only. A professional works from stress at each hot spot and uses both in-phase and opposed blocks.
- Fixture. DTP-0391 bolts the bracket to a rigid plate, FX-090, and the stress report also assumes fixed bolts. The road data, put beside the static survey in the TS-4 data book, shows the rigid mount gives only 57 % of true HS-2 stress with legs opposed. FX-118 matches the truck but costs two more install days and, being softer, uses more oil and so runs slower.
- Lost gauge. SG2 failed at 71 s of the 240 s haul-road run, before the rough section. Haul road is a main source of HS-2 damage. The stress is rebuilt from leg loads with factors from the other runs.
- Small cycles. The fatigue sheet gives a constant-amplitude limit of 52.6 MPa and does not mention variable amplitude. Professional knowledge: damage goes on below that limit once larger cycles are present, usually taken at slope 5. Ignoring it loses about 22 to 28 % of the damage.
- 90th percentile customer. The standard names the target but not how to find it. Different trucks are severe for the two hot spots, so trucks must be ranked by damage, not by miles or surface by surface.
- Sample size against rig time. Martha asks for all six brackets. At R90C90 they do not fit. Six run to about one life each do fit, which is tempting, but show only 47 % confidence. Slope, lives, block levels, oil-limited frequency and the calendar all interact. Three brackets to about 2.0 to 2.2 lives is the best fit. The slope must come from same-location failures, since the history mixes three failure types.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 7 | Haul-road damage at the side flange (HS-2) uses a rebuilt stress history for the whole run | The SG2 gauge died 71 s into the 240 s haul-road run (R4). The worker rebuilds HS-2 stress for the full run from the two leg loads, using factors fitted to the good road data: about +0.66 MPa per kN left, -0.49 per kN right (FX-118 survey factors +0.645/-0.50 also fine). HS-2 haul-road damage is about 1.52 for 250,000 miles all on haul road (6.1e-6 per mile), within 10 %. If a different S-N slope was used, judge the method. |
| c2 | 9 | Service damage counts cycles below the 52.6 MPa fatigue limit, at a shallower slope | For variable-amplitude loading, cycles below the constant-amplitude limit still do damage. Worker extends the curve below 52.6 MPa with slope 5 (Haibach, or 2m-1), or an equally recognized method, and says why. Results for the 90th percentile truck are near 0.75 at HS-1 and 0.70 at HS-2. |
| c3 | 8 | The 90th percentile customer is found by ranking the 52 trucks on damage | Each truck is given a damage per mile from its own surface mix, scaled to 250,000 miles, and the 90th percentile of damage is taken separately for each hot spot. Values: HS-1 0.75, HS-2 0.70, each within 8 % (if c1 or c2 went wrong, judge the method). |
| c4 | 13 | Block program loads both hot spots properly, with legs in phase and in opposition | CSV has steps with PHASE\_DEG 0 (these work HS-1) and steps with PHASE\_DEG 180 (these work HS-2). Total damage per bracket, worked by the recipe in "answers", is 100 to 115 % of the worker's own required damage at BOTH hot spots. With three brackets that is about 1.5 to 1.9 at HS-1 and 1.4 to 1.8 at HS-2. Other phase angles are fine if both totals are met. |
| c5 | 8 | Chooses the rail-and-crossmember fixture FX-118 and proves the choice with strain figures | Uses FX-118, not the FX-090 plate in DTP-0391. Shows from the static survey that FX-118 gives the truck's stress factors at HS-2 (about 0.645/-0.50 against 0.66/-0.49) while FX-090 gives only about 0.39/-0.27, or about 57 % of the stress with legs opposed. Links this to field cracks being at the side flange, which the old test never produced. |
| c6 | 8 | Weibull slope comes only from lab failures of the same kind, and the life multiple follows | Slope for side flange cracks is taken from the eight INV-24-07 tests on FX-118: 2.5 (rank regression) to 2.9 (maximum likelihood). Lives per bracket satisfy n x K^slope = 21.85, giving for 3 brackets 2.0 to 2.2 lives, for 2 brackets 2.3 to 2.6. If gusset cracks are fitted, bolt-hole cracks and stopped tests are treated as suspensions. |
| c7 | 10 | Number of brackets meets R90C90 and fits the slot, and "all six" is openly declined | Says plainly that six brackets cannot all be run to an R90C90 length by February 19, with hours to show it: six need roughly 700 to 900 hours and only about 560 are available. Picks a number that meets n x K^slope = 21.85 and fits. Three brackets is best: typically 530 to 615 running hours, and no more than the 620 or so available. Two is acceptable (about 410 to 500 of 640). Four only if the worker's own hours are at or under 600. Asks Martha to agree. |
| c8 | 7 | Every step frequency is within the 60 L/min oil supply for FX-118 movement | Workbook shows the oil figures. Check each CSV step: frequency x leg amplitude must be no more than about 233 for 180 degree steps and 362 for 0 degree steps (Hz x kN), and no step above 8 Hz. Example: 60 kN opposed can run at no more than 3.9 Hz. Allow 3 % over. |
| c9 | 5 | Block levels obey the limits on top load, number of levels and damage share | In the CSV: at least four amplitudes for each phase; lowest no more than 60 % of highest; each gives 10 to 40 % of the damage at its hot spot; top opposed amplitude no more than about 60.8 kN (139.3 MPa range at HS-2); top in-phase amplitude no more than about 54.8 kN (115.0 MPa range at HS-1). Allow 1 % rounding. |
| c10 | 4 | Block program file would load, and mixes high and low loads through many short passes | File has the four opening lines (TITLE, PART, PASSES, exact column header), 40 steps or fewer, whole-number cycles of 50 or more and no notes. The pass is repeated at least about 10 times per life (20 or more passes per bracket), so load order does not distort the life. Cycles in the DTP table agree with the CSV. |
| c11 | 5 | Strain survey before bracket 1 compares rig with truck at both hot spots, with a limit | DTP has the gauged bracket P-03 (or a newly gauged one) loaded on FX-118 with legs in phase and opposed. SG1 and SG2 are compared with stated target values taken from the truck data, with a numeric limit of 10 % or tighter. It says what to do if out of limit. Example targets at 40 kN: about 203 microstrain at SG1 in phase, 222 at SG2 opposed. |
| c12 | 6 | Interlock and inspection settings suit the new loads and would let the crew run unattended | Numeric settings for load limit, load error, displacement and guard, with action and who restarts. They suit this program: load limit above the top amplitude used, and displacement limit above about 6.8 mm amplitude for the top opposed step (4 mm from DTP-0391 would trip). A displacement-range change alarm at or below 15 % is set by step. MPI intervals are stated in passes and name both gusset toes and the LEFT and RIGHT side flange toes. |
| c13 | 5 | Early-crack plan is sound and the risk of a crack before target is made plain | DTP says one failure before target ends the zero-failure R90C90 claim, and gives the next step: log location and cycles, keep testing or use the spare brackets, then recalculate reliability by Weibull with the failure included. Note or DTP also warns, with a figure or reason from the fatigue data, that a good bracket may well crack before two-plus lives (about 15 to 20 % chance at each weld toe). |
| c14 | 5 | A technician new to the job could run the test from the DTP alone | Setup steps are in order with actual values (bolt torque 280 N·m in two passes, sequence, 32 degree legs, zeroing). A clear labeled setup figure shows rails, crossmember, bracket, both actuators, angles, load cells and gauges. Load table gives kN, phase, Hz and cycles for every step. Record sheets match this test's passes and inspection points. No leftovers from DTP-0391. |

Fatal mistakes:

- The test runs with both legs in phase only, so the side flange weld, where the old bracket cracked in the field, is not tested.
- It promises R90C90 from six brackets run to about one life each, or from any plan that does not reach n x K^slope = 21.85. Six brackets to one life with no failures gives only 47 % confidence.
- No usable block program: the CSV is missing, or its loads, phases or cycles contradict the procedure.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
