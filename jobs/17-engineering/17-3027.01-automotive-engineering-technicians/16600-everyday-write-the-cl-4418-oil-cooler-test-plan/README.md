# Write the CL-4418 oil cooler test plan

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Automotive Engineering Technicians](../README.md) › everyday assignment for O\*NET task 16600

> **O\*NET task:** Recommend tests or testing conditions in accordance with designs, customer requirements, or industry standards to ensure test validity.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a signable validation test plan for a truck transmission oil cooler, choosing tests, conditions, sample sizes, durations, unit routing and dates from the customer's specification and truck data. |
|:---|:---|
| Employer (invented) | Cross Lake Cooler Works LLC, Shreveport, LA |
| To hand over | Test plan (Word document) |
| Time a person needs from scratch | **26 hours** (three estimates: 26, 26, 26) |
| Left for a person after the AI | **1 hour 30 minutes**, so 94.2% of a person's time is saved (three judges: 75 minutes, 1 hour 30 minutes, 1 hour 30 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **CL-4418 meeting, Tuesday, March 10, 2026**
>
> Notes by Alan Hunt. Present: Lawrence West, Alan, Kevin Mendez, Joe Flores, Raul Tidwell.
>
> - Kevin has released outline rev 2. Stephen Maldonado will have 14 pilot coolers finished Wednesday, March 25, serials P01 to P14. That is all we get before production, so every test has to come out of those 14.
> - Ruth Garcia at Pine Island wants the test plan by Wednesday, March 18. The report is due to her May 8. Her email is in the folder.
> - We went over the CL-4410 returns. Lawrence wants to know that every failure in that list that was our fault would show up in testing this time. If the spec has no test for one, add it.
> - Vibration, salt fog and water spray go to Sabine in Marshall. Everything else stays here. Martha Abernathy sent their limits and open dates.
> - Raul's rig and instrument list is current. No money for new equipment on this job.
>
> **Action: Joe**
>
> Write the test plan for the CL-4418 to Pine Island ES-117 Rev B. Recommend the tests, the conditions for each, how many coolers go to each one, and how long each runs. Show how you got the cycle counts and hours from the truck data. Say which serial number goes where and in what order, and put dates on it.
>
> Raul and Martha will set up from this plan and Ruth will sign it, so it has to stand by itself. Put the signature lines for Alan and Ruth at the end.
>
> Hand over one Word file, CL-4418_test_plan.docx. Get it to me by the end of Monday, March 16, so I can read it before it goes to Ruth.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-03-09\_Garcia\_CL-4418\_test\_plan.eml](inputs/2026-03-09_Garcia_CL-4418_test_plan.eml) · email, 1 KB
- [CL-4410\_field\_returns\_2024-2025.csv](inputs/CL-4410_field_returns_2024-2025.csv) · CSV table, 2 KB
- [CL-4418\_duty\_and\_road\_data.xlsx](inputs/CL-4418_duty_and_road_data.xlsx) · Excel workbook, 10 KB
- [CL-4418\_outline\_rev2.pdf](inputs/CL-4418_outline_rev2.pdf) · PDF, 6 KB
- [PITE\_ES-117\_RevB\_aux\_trans\_cooler.pdf](inputs/PITE_ES-117_RevB_aux_trans_cooler.pdf) · PDF, 8 KB
- [Sabine\_lab\_capability\_and\_openings.pdf](inputs/Sabine_lab_capability_and_openings.pdf) · PDF, 4 KB
- [Test\_room\_equipment.xlsx](inputs/Test_room_equipment.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CL-4418\_test\_plan.docx](output/CL-4418_test_plan.docx) · Word document, 215 KB

CL-4418\_test\_plan.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CL-4418_test_plan.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="CL-4418_test_plan.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Alan,
>
> The CL-4418 test plan is ready for you to read before it goes to Ruth on Wednesday. It is 12 pages, with signature lines for you and Ruth at the end.
>
> **What it recommends**
>
> | Test | Serials | Run | Dates |
> |---|---|---|---|
> | Pressure cycling, then burst | P01, P06, P11 | 43,000 cycles, 24 h | Mar 31 to Apr 2 |
> | Thermal cycling | P02, P07, P12 | 5,300 cycles, about 17 days | Apr 7 to 24 |
> | Vibration at Sabine | P03, P08, P13 | 37 h per axis | Apr 6 to 11 |
> | Burst, new (the three cycled units burst the same day) | P04, P09 | to failure | Tue, Apr 7 |
> | Salt fog at Sabine | P05, P10 | 500 h | Apr 6 to 27 |
> | Cold start (added) | P14 | 3,800 pulses, 6 soaks | Apr 8 to 13 |
>
> - **Life shown:** each durability unit runs 2.70 design lives. That is what three units need for 90% reliability at 90% confidence.
> - **Returns:** 16 of the 18 CL-4410 returns were our fault, and each one is matched to a test. Three tests had to be added: water spray on the fan connector, a salted mud patch in the salt fog, and the cold start test.
>
> **What you should know**
> - **Rev 2 design:** it changes the tank corners, brackets and connector. I see no change listed for the mud pinhole or the cold-morning plate split. Ask Kevin before we build, because the plan doesn't raise this with Ruth.
> - **No spares:** all 14 coolers are used. A durability failure means new units and a new date.
> - **Salt fog has no slack:** if it misses the April 6 start, the May 8 report is late.
> - **Calibration:** PT-07 expires March 31 and FM-02 April 10. The plan sends both out in time.
>
> **Needed by Friday, March 20**
> 1. Will you approve a foam box, dry ice and clay for the added tests? I have no price. Without the dry ice there are no cold soaks.
> 2. Will Martha confirm the Sabine bookings and night axis changes? Her free holds end that day. With day-shift changes only, the third axis runs past her window.
> 3. Does Ruth accept 2.0 times road level as the vibration set point, with the shaker's ±10% around it? If not, the plan has a fallback at 1.9 times that still makes May 8.
>
> Raul also has to confirm two things by March 27: whether the pressure rig can take return flow for the cold start test, and whether he has a pressure switch for the shaker. Neither is on his equipment list.
>
> I left the other customers' names out of the returns table, since this goes to Pine Island.
>
> The file is `output/CL-4418_test_plan.docx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 1 hour 30 minutes | 2 | 1 |
| Without it | 60 minutes | 3 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **55 minutes**. The main tests, counts, dates and cooler assignments are sound and well explained. The added cold start test, the only check for two past failures, is not yet shown to be workable and conflicts with the plan's own stop rule.
  - Ask the rig technician now whether the pressure rig can run the added cold start test, then write in the oil flow, outlet pressure and a fallback. (45 minutes)
  - Give the stop-and-call pressure limit separately for each test, because the 240 psig limit would halt the cold start test, which runs at 280. (5 minutes)
  - Tell the customer, in the points she signs, that the cold start test runs at 280 psig, above the 240 psig cap in her specification. (5 minutes)
- **60 minutes** (counts). The main tests, cycle counts, cooler assignments and dates are sound and clearly shown. The added cold start test, the only check for two past failures, needs its rig setup confirmed and its pressure squared with the rules before signing.
  - Ask Raul now whether the pressure rig can run the added cold start test, then write in the oil flow, outlet pressure and a fallback if it cannot. (45 minutes)
  - Tell the customer, in the list she signs, that the cold start test runs at 280 psig, above the 240 psig cap in her specification, and why. (10 minutes)
  - Give the stop-and-call pressure limit separately for each test, because the single 240 psig limit would halt the cold start test at every pulse. (5 minutes)
- **63 minutes**. The main tests, counts, cooler assignments and dates are sound. But the only test for two past cold-morning failures may not be possible on the rig, and it conflicts with the plan's own stop rule.
  - Ask the rig technician now whether the pressure rig can run the added cold start test, then write in the oil flow, outlet pressure and a fallback. (45 minutes)
  - Correct the stop-and-call pressure limit so each test has its own, because the cold start test deliberately runs above the single limit given. (8 minutes)
  - Tell the customer, in the points she signs, that the cold start test runs above her specification's pressure cap and borrows its damage rule. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The added cold start test is not shown to be possible on the pressure rig. No oil flow or outlet pressure is set, the rig question is due a week after the customer signs, and there is no fallback. It is the only test for two past failures. *(reasoning or advice)*
2. Section 8 tells the crew to stop and call if pressure goes over 240 psig, with no exception. The cold start test is set at 280 psig, so every pulse would break the stop rule. The limit should be given test by test. *(reasoning or advice)*
3. The cold start test uses the customer specification's damage rule at 280 psig, but that rule is capped at 240 psig. The plan does not say so, and the customer is asked to agree only the pass mark, not the higher pressure. *(missing)*

Slips that would do no harm:

1. The cold start count of 3,800 pulses ignores the up to 5 psig left between pulses. Worked the way the plan does its main pressure test, three lifetimes need about 4,140; 3,800 gives about 2.75. *(fact or figure)*

The verdict: A thorough, well-dated plan whose main durability counts, unit allocation and lab bookings all check out against the truck data and specification. The weak spot is the added cold start test: unproven on the rig, above the plan's own stop limit, and not fully disclosed to the customer.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | Cycle counts and hours are correctly worked from truck data, with tolerances built in, and fitted to 14 coolers, rig limits, lab openings and calibration dates. | Cycle counts and hours are worked openly from the truck data, with tolerances allowed for, and fitted to 14 coolers, real rigs and real dates. | It turns the truck data into cycle counts and hours with clear arithmetic, then fits all 14 coolers into a dated schedule that respects the rigs' limits. |
| What holds it back | The added cold start test is not proven possible on the rig, has no fallback, and conflicts with the plan's own 240 psig stop rule. | The added cold start test is not proven possible on the rig, and its 280 psig level conflicts with the plan's own 240 psig stop rule. | The added cold start test is not shown to work on the rig, and its 280 psig setting breaks the plan's own 240 psig stop rule. |
| Why this grade | The required tests, arithmetic, serial assignments and calendar hold together, and it catches expiring instruments and lab limits many would miss. The faults sit in one added test and can be fixed in review before signing. | The required tests are correctly sized, scheduled and explained so the customer can sign. Calibration gaps and lab windows are caught. The faults sit in one added test and can be fixed with a short markup. | The main tests, sums, cooler assignments, calibration clashes and dates hold up, and few technicians would be this thorough. The faults sit in one added test and can be fixed in review before the customer signs. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **75 minutes**. The main tests, counts, unit assignments and dates are sound and follow the customer's specification. But the added cold-morning test may miss the failure it was added to catch, which the boss specifically asked to be covered.
  - Rewrite the added cold start test so cold, thick oil is supplied, with a stated pressure difference between the ports, and update its counts, setup and rig questions to match. (60 minutes)
  - Tell the customer, among the points she signs, that the cold start test runs at 280 psig, above her 240 limit, and exempt it from the stop instruction. (10 minutes)
  - Add to the fan check instruction that connector pins 3 and 4 must be jumpered, so the fan runs on a cold cooler. (5 minutes)
- **1 hour 30 minutes** (counts). The main tests, cycle counts, unit allocation and dates are sound and follow the specification. But the added cold start test may miss the failure it was added to catch, and two instructions would trip up the technicians or customer.
  - Rework the added cold start test so cold, thick oil is supplied and a stated pressure difference between the two ports is held, then update its counts, setup and open questions. (75 minutes)
  - Tell the customer, in the points she signs, that the cold start test runs at 280 psig, above her 240 limit, and exempt it from the stop instruction. (10 minutes)
  - Add to the general fan check that connector pins 3 and 4 must be jumpered, because the fan will not start on a cold cooler. (5 minutes)
- **1 hour 30 minutes**. The main tests, cycle counts, unit allocation and dates are sound and follow the customer's specification. But the added cold-morning test may miss the failure it was added to catch, and two instructions would mislead the technicians or customer.
  - Rework the added cold start test so chilled oil is fed in and a stated pressure difference between the ports is held and recorded, then update the tables that mention it. (75 minutes)
  - Tell the customer that the cold start test runs at 280 psig, above her 240 limit, for her agreement, and exempt that test from the stop instruction. (10 minutes)
  - Add to the general fan check that connector pins 3 and 4 must be jumpered, because the fan stays off on a cold cooler. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The added cold start test mostly pushes warm, thin oil through the cooler and sets no flow or pressure difference between ports. It may not recreate the cold-morning plate split, so a pass would prove little. It needs cold supply oil and a stated pressure difference. *(reasoning or advice)*
2. The fan check says to apply 13.5 V and read the current, but on a cold cooler the thermoswitch keeps the fan off. It should say to jumper connector pins 3 and 4; otherwise a good cooler looks failed. *(missing)*

Slips that would do no harm:

1. The cold start test borrows the customer's pressure-damage rule at 280 psig, above that rule's 240 psig limit, without telling the customer. The stop instruction also lists 240 psig with no exception. Both should be stated for agreement. *(missing)*

The verdict: A thorough, well-dated plan whose cycle counts, hours, cooler assignments and calibration handling follow correctly from the truck data. Its weak spot is the added cold start test, which would not reliably recreate the cold-morning failure; the fan check also omits a needed jumper.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Turns the truck data into traceable cycle counts and hours, then fits all 14 coolers, rigs, calibrations and lab openings into a workable dated schedule. | Turns truck data into cycle counts and hours with checkable arithmetic, then fits all 14 coolers into a dated, workable schedule. | Derives every cycle count and shaker hour from the truck data with clear arithmetic, then fits all 14 coolers into a workable dated schedule. |
| What holds it back | The added cold start test mostly uses warm oil and sets no port-to-port pressure difference, so it may not reproduce the cold-morning plate split. | The added cold start test mostly uses warm oil and sets no port-to-port pressure difference, so it may miss the cold-morning plate split. | The added cold start test uses mostly warm oil and sets no pressure difference between ports, so it may miss the cold-morning plate split. |
| Why this grade | The required tests, arithmetic, serial assignments and dates hold up, and it catches calibration and booking traps many would miss. The cold start test and fan check need fixing, but Alan can correct both during his review. | The required tests, counts, serial order, dates and calibration clashes are handled more carefully than most technicians would manage. The weak cold start test and missing fan jumper note need correcting, but both are short edits before signing. | The required tests, arithmetic, serial assignments, calibration dates and calendar hold up, and it catches conflicts many would miss. The cold start test needs rework and the fan check needs one added line, but both are fixable before signing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Units and lives: ln(0.1)/ln(0.9) = 21.85, and sqrt(21.85/3) = 2.699 lives. Matches the plan.
- Pressure count: 7.594 cycles/day at a 220 psi swing, 15,796 per life, 42,633 per unit. 43,000 cycles in 24 h is right, and so is 27,600 at 240 psi.
- Thermal count: 0.944 cycles/day at a 191 °F swing, 1,963.5 per life, 5,300 per unit, 16.4 days at 90% running. Right.
- Vibration: recomputed 36.3 / 36.4 / 36.5 h per axis at 2.0 times, and 53.3 to 53.6 h at 1.9 times. Table 7 and the fallback are right.
- Integrated the PSDs: 1.29 / 0.95 / 0.86 g rms. Table 8 at 4 times PSD is right. Shaker force, 3-sigma stroke (about 1.0 in.) and velocity (24 in/s) are right.
- Heat rejection correction: the direction, the 45,900 BTU/h example and the 20 kW heater check are right.
- Returns list: 18 rows, 16 the cooler's fault. All RMA numbers are grouped correctly in Table 9.
- Dates checked against rig free dates, Sabine openings, pickup days, Ruth's absence, Good Friday, 500 h of fog and the 5-day report lag. The base schedule works.
- Calibration due dates checked against use dates. PT-07 and FM-02 are handled correctly, and no other instrument expires during use.
- Serial allocation: 14 units, one durability test each, 2 new plus 3 cycled to burst, 2 to salt fog. Meets ES-117.
- Test 10: 3,770 pulses and 10.6 h are right. Oil at 0 °F is about 3.1 times thicker than at 31 °F, also right. The test conditions were then checked against its stated purpose and para 5.4.
- All 12 page images and both figures viewed. Nothing overlaps or is unreadable, and the signature lines are present.

Inspector 2:

- Units and lives: ln(0.1)/ln(0.9) = 21.85, and √(21.85/3) = 2.699 lives. Matches, and is within the ES-117 para 5.3 limits.
- Pressure cycling: re-ran Miner's rule from the duty file. 7.594 cycles/day, 15,796 per life, 42,633 per unit; 43,000 is right. Peak stays under 240 psig.
- Thermal cycling: 0.944 cycles/day, 1,963.5 per life, 5,300 per unit, 16.4 days at 90% running time. Correct.
- Vibration: integrated the PSDs (1.29 / 0.95 / 0.86 g rms). Hours at 2.0x are 36.3 / 36.4 / 36.5, and 54 h for the 1.9x fallback. Correct.
- Shaker limits: 587 and 501 lbf rms, 3-sigma stroke 0.95 in., velocity 24 in/s. All correct and within the V-2 limits.
- Calendar: checked weekdays, Sabine openings and pickup days, Ruth's absence, report turnaround and the 500 h salt fog end time. Consistent.
- Calibration and logger conflicts (PT-07, FM-02, DL-01, DL-02, DL-03): handled correctly.
- CL-4410 returns: 18 in the list, 16 the cooler's fault, grouped 6/4/3/1/2. RMA numbers match the CSV.
- Heat rejection correction, worked example and heater check: correct to rounding.
- Serial allocation: all 14 used once, with no unit in two durability tests. Table 3 matches Table 1 and the calendar.
- Page images and both figures: readable, no overlaps, and they match the text.
- Test 10 cold start: checked whether 280 psig can be reached at port A with port B open, using the drawing's pressure drop and the ATF viscosity. It does not hold up; see the mistake listed.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Sample size and life multiple (ES-117 para 5.1 to 5.3): lives = sqrt(ln(0.10)/(n x ln(0.90))) with slope 2.0. n=3: 2.70 lives; n=4: 2.34; n=5: 2.09; n=6: 1.91. Minimum 3 per durability test. The 14 units cover it, for example, as pressure cycling 4, thermal 3, vibration 3, new burst 2, salt fog 2. A 3/3/3/2/2 split with 1 spare also works, as does 3/4/3/2/2.
   - The work **agrees**
2. Pressure cycling: design duty uses the highest truck per class (4, 16, 410, 1,040, 11,200 per day). Equivalent cycles per day = sum n x (swing/test swing)^5. At 10 to 200 psig (190 psi swing), 15.8/day x 2,080 = about 32,900 per life, so about 76,800 cycles on 4 units (43 h at 0.5 Hz) or 88,700 on 3. At 10 to 240 psig, 12,650 per life, 29,600 on 4 units. Peak limit 240 psig (80% of 300). Oil 250 F +/-10, rate 0.5 Hz, since 1 Hz misses peak. Other levels are fine if the arithmetic follows.
   - The work **agrees**
3. Thermal cycling: design duty 2.0, 9 and 71 per day at 150, 70 and 25 F swings, 4th power. At 60 to 250 F (190 F swing), 0.964/day x 2,080 = about 2,005 per life, so about 5,410 cycles on 3 units: 361 h at 4 min, about 16.7 days at 90% running. At 60 to 265 F, 1,480 per life, about 3,990 cycles on 3 units: 266 h, about 12.3 days. TR-1 is free from Mar 30 and has 3 stations.
   - The work **agrees**
4. Vibration: lease road is roughest in each axis. At the full 2.0x g rms (PSD x4): vertical 2.57 g rms, lateral 1.91, longitudinal 1.72. One life = 1.1 x 2,080 = 2,288 h / 181 = 12.65 h plus about 0.8 h for gravel (2,912 h) and almost nothing for highway, about 13.5 h per axis. With 3 units about 36.4 h per axis, about 109 h for three axes. This fits the Apr 6 to 11 slot (132 h) with axis changes and surveys, not the Apr 20 to 24 slot (105 h).
   - The work **agrees**
5. Shaker check: vertical moving weight 102+52+3x24.5 = 227.5 lb x 2.57 g = about 586 lbf rms; horizontal 263.5 lb x 1.91 = about 503 lbf rms, against 1,500. Vertical 3-sigma stroke about 0.95 in. p-p against 2.0. Three fans x 19 A = 57 A against 80 A.
   - The work **agrees**
6. Heat rejection: bench air is 70 to 80 F, not 115 F. Keep oil in at 250 F, 8.0 gpm, 13.5 V with the thermoswitch jumpered. At 75 F air the inlet difference is 175 F, so the equivalent of 42,000 is 42,000 x 175/135 = 54,400 BTU/h before density. Cooler air is about 7.5% denser, so a fully proportional, conservative correction gives about 58,500. Heater is 24 kW (81,900 BTU/h), enough. Thermal and vibration units need a baseline before and a repeat after (para 4.8), which also covers the three-unit minimum in 4.1.
   - The work **agrees**
7. Returns: 17 of 18 are failures or complaints in service and one is forklift damage. Corner cracks (6) map to thermal and pressure cycling, bracket cracks (4) to vibration, split plates on cold mornings (2) to proof, burst and pressure cycling, pinhole (1) to salt fog, water in the fan connector (3) to no spec test. Add a water spray test at Sabine (IPX9K and/or IPX6K, fan powered, best on units that have done vibration), marked as added for Ruth to agree. Mud-packed fins (1) was cleaned and tested good, so not a product fault.
   - The work **agrees**
8. Calendar: no rig before Ruth signs (Mar 20) or units arrive (Mar 25); Sabine holds confirmed by Mar 20; salt fog 500 h is 20.8 days from a Monday start; burst on a Tuesday or Thursday outside Apr 13 to 17; report by May 8. Calibration expiring inside the window must be handled: PT-07 (due Mar 31) and FM-02 on TR-1 (due Apr 10), by one-week recalibration beforehand or by swapping in PT-08 or FM-01.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
