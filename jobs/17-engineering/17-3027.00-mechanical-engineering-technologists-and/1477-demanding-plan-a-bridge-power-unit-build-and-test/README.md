# Plan a bridge power unit build and test

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechanical Engineering Technologists and Technicians](../README.md) › demanding assignment for O\*NET task 1477

> **O\*NET task:** Review project instructions and specifications to identify, modify and plan requirements fabrication, assembly and testing.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a purchase order, specification and shop records into a dated build and test plan, a test procedure and a letter requesting customer approvals. |
|:---|:---|
| Employer (invented) | Curtis Creek Hydraulics, Inc., Baltimore, MD |
| To hand over | Excel build plan, Word factory test procedure and Word letter to the customer's engineer |
| Time a person needs from scratch | **34 hours** (three estimates: 32, 34, 36) |
| Left for a person after the AI | **60 minutes**, so 97.1% of a person's time is saved (three judges: 59 minutes, 60 minutes, 75 minutes) |
| Mistakes that matter | **4**, and 3 harmless slips |
| The AI worked for | 22 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Marilyn Diaz, Engineering Manager, Curtis Creek Hydraulics  
> **To:** Logan Lee  
> **Date:** Tuesday, February 10, 2026  
> **Subject:** 26-0118, Corsey Creek Bridge HPU: build and test plan
>
> Logan,
>
> Please take the Corsey Creek power unit from here. I need the plan for building it and testing it, worked out from the PO, the spec with its two addenda, and what our shop can do. Omar, Jonathan, Kayla and Selam will all work from it, so it has to tell each of them what to do and when.
>
> I need three things by end of day Friday, February 13:
>
> 1. **Build plan, Excel (.xlsx).** Put a one-page summary for me on the first sheet: ship date, what you are spending, what you decided and why, and what could still hurt us. Behind it I want:
>    - the requirements we have to meet, where each comes from, and how we will meet and prove it
>    - the dated sequence from February 16 to the truck, with who does each step, hold and witness points, and the dates we have to order, book or give notice
>    - who welds which joints
>    - the hydrostatic test settings and what is in or out of each test
>    - the flushing settings, line by line
>    - changes to the parts list
>
>    Show the arithmetic behind the numbers.
>
> 2. **Factory performance test procedure, Word (.docx).** This goes to Josiah Cook at Tilghman Bridge for approval, and Kayla will run the test from it. Write it in running order with settings, limits, instruments, and places to write results and sign.
>
> 3. **Letter to Josiah, Word (.docx).** One letter with every change we need him to approve, done the way the PO asks. I will sign it on Friday. If we don't need to ask for something, leave it out.
>
> The unit has to be on Tilghman's truck by April 30. You can commit up to \$8,000 on this job without coming back to me. If you think we should go over that, give me the case, but plan inside it.
>
> Everything I have is in the folder. Jonathan and Kayla's sheets are current.
>
> Marilyn

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BOM\_26-0118\_RevB.xlsx](inputs/BOM_26-0118_RevB.xlsx) · Excel workbook, 10 KB
- [Line\_and\_weld\_list\_26-0118.xlsx](inputs/Line_and_weld_list_26-0118.xlsx) · Excel workbook, 11 KB
- [PO\_TBM-2291.pdf](inputs/PO_TBM-2291.pdf) · PDF, 6 KB
- [RE\_26-0118\_dates\_prices\_people.eml](inputs/RE_26-0118_dates_prices_people.eml) · email, 3 KB
- [Remsen\_APV-65\_motor\_test.csv](inputs/Remsen_APV-65_motor_test.csv) · CSV table, 1 KB
- [Schematic\_26-0118-H1.pdf](inputs/Schematic_26-0118-H1.pdf) · PDF, 33 KB
- [Shop\_operations\_and\_bookings.xlsx](inputs/Shop_operations_and_bookings.xlsx) · Excel workbook, 8 KB
- [Spec\_14\_91\_20\_HPU\_Rev0.pdf](inputs/Spec_14_91_20_HPU_Rev0.pdf) · PDF, 9 KB
- [Spec\_Addenda\_1\_and\_2.pdf](inputs/Spec_Addenda_1_and_2.pdf) · PDF, 4 KB
- [Test\_Bay\_2\_capability.pdf](inputs/Test_Bay_2_capability.pdf) · PDF, 5 KB
- [Verdemar\_HE46\_data\_sheet.pdf](inputs/Verdemar_HE46_data_sheet.pdf) · PDF, 4 KB
- [Weld\_procedures\_and\_welder\_log.xlsx](inputs/Weld_procedures_and_welder_log.xlsx) · Excel workbook, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-0118-TP-01\_Factory\_Performance\_Test\_Procedure.docx](output/26-0118-TP-01_Factory_Performance_Test_Procedure.docx) · Word document, 115 KB
- [26-0118\_Build\_and\_Test\_Plan.xlsx](output/26-0118_Build_and_Test_Plan.xlsx) · Excel workbook, 81 KB
- [Letter\_to\_J\_Cook\_Change\_Requests\_26-0118.docx](output/Letter_to_J_Cook_Change_Requests_26-0118.docx) · Word document, 40 KB

26-0118-TP-01\_Factory\_Performance\_Test\_Procedure.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="26-0118-TP-01_Factory_Performance_Test_Procedure.docx, page 1" width="300"></a>

Letter\_to\_J\_Cook\_Change\_Requests\_26-0118.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Letter_to_J_Cook_Change_Requests_26-0118.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Marilyn,
>
> The build plan, the test procedure and the letter to Josiah are ready. The unit goes on Tilghman's truck Wednesday, April 29, one working day early. That commits \$7,905 of your \$8,000.
>
> **Please sign the letter today.** It asks for three changes, at no change in price or delivery:
> 1. **Heavier wall on two small pilot tubes.** Our weld procedure doesn't cover the thin wall on 14 butt joints. The heavier tube is in stock.
> 2. **Endurance test one pump at a time.** Both pumps at full power draw 122 A, and Test Bay 2 allows 80.
> 3. **Noise worked out from each pump alone**, for the same reason.
>
> The letter also commits us to a five-minute full-power run at the bridge, inside the three man-days already sold. That needs a load valve we have not priced.
>
> **What drives the plan**
> - **Flushing:** our rig can't move enough oil through the return line and still has mineral oil in it. Locust Point does the flush for \$6,400.
> - **Dmitri:** his TIG qualification lapses February 28, although the log makes him look current. He needs one logged TIG weld before then.
> - **Hydrostatic test:** it has to finish before Josiah leaves April 13. The \$900 Saturday on March 28 buys the only spare day. Missing it means shipping about May 7, \$10,500 late.
>
> **What could bring me back to you**
> - **By March 2:** \$1,650 for a new weld procedure, if Josiah refuses the tube change or hasn't answered.
> - **By March 6:** \$1,850 air freight, if Aldmoor won't confirm the directional valve for April 21. We can absorb one day's slip.
> - **By April 7:** \$11,400 for a rented generator and cooler, only if he refuses the endurance change. I don't recommend it otherwise.
> - **Unpriced items:** the lab samples, and the motor space heaters Addendum 1 requires but our parts list doesn't show. Only \$95 is left to cover them.
>
> **Please check**
> - The weld limits and gauge rule are from my knowledge of the ASME code, which isn't in the folder. Jonathan should confirm them against his copy.
> - A few test limits are my own figures and are marked "our figure" or "our limit" in the procedure.
> - Some instrument IDs and calibration dates are blank for Kayla to fill in.
>
> Logan
>
> Files are in output/:
> - 26-0118_Build_and_Test_Plan.xlsx
> - 26-0118-TP-01_Factory_Performance_Test_Procedure.docx
> - Letter_to_J_Cook_Change_Requests_26-0118.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **59 minutes**. The plan, test procedure and letter are thorough and their main decisions and figures hold up. But one fallback date going to the customer is wrong, a test understates pressure, and two schedule or task gaps could mislead people.
  - Correct the March 2 fallback date for a new weld procedure to about February 23, in the letter, plan and message, and ask Josiah to answer earlier. (25 minutes)
  - Warn in Test 2 that pressure jumps to about 2,700 psi whenever the valve passes through center, and confirm the hose and limits suit that. (12 minutes)
  - Say plainly that using April 10 as the spare water-test day loses the drying day, and show what that does to flushing and shipping. (15 minutes)
  - Add the two missing checks to Jonathan's task list: stocked valves for zinc plating by February 20, and the tank plate thickness on arrival. (7 minutes)
- **60 minutes** (counts). The main decisions, costs, dates and test settings are sound and well supported. A few local corrections are needed before the letter is signed and the crew works from the plan, chiefly a wrong fallback date and a missing pressure warning.
  - Correct the March 2 fallback date for a new weld procedure in the letter, plan and message, or schedule those two tubes to be tacked after March 30. (20 minutes)
  - Warn in Test 2 that pressure jumps to about 2,700 psi whenever the valve returns to center, and correct the "under 500 psi" statements. (15 minutes)
  - State in the plan that using April 10 for a repeat water test delays drying and flushing and uses up the one spare day before shipping. (15 minutes)
  - Add the two missing checks to Jonathan's task list: stocked valves for zinc plating by February 20, and the thickness of the tank plate. (10 minutes)
- **75 minutes**. The main decisions, costs, schedule and test settings are sound and well supported. But the customer letter gives a fallback date that is too late, and the procedure misstates a pressure the tester will see. Both are quick to correct.
  - Correct the fallback if the tube change is refused: a new weld procedure must start about February 23, or those tubes be fitted later. Fix the plan and letter before signing. (25 minutes)
  - In Test 2, warn the tester that pressure climbs to about 2,700 psi whenever the valve returns to center, and correct the 'under 500 psi' setting. (15 minutes)
  - State in the plan that using April 10 as the spare water-test day delays drying and flushing, and uses up the one spare day before shipping. (15 minutes)
  - Add to Jonathan's own task list the zinc-plating check on stocked valves by February 20 and the tank plate measurement. (10 minutes)
  - Rewrite the Test 11 steps so the load valve is slightly open while the pump pressure is turned down, so the gauge follows the true setting. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The plan, letter and message say a new weld procedure started by March 2 holds the schedule if the tube change is refused. It would be ready March 30, but those tubes are tacked March 23 to 27. It must start about February 23. *(reasoning or advice)*
2. April 10 is sold as the spare day for the witnessed water-pressure test, but it is also the only day to dry the pipes before flushing starts April 13. Using it would push back the flush and use up the shipping float, which the plan never says. *(reasoning or advice)*
3. Test 2 says pressure stays under 500 psi with both pumps running. Each time the directional valve returns to center, flow is blocked and pressure climbs to about 2,700 psi. The procedure should warn the tester and give that figure. *(fact or figure)*
4. Jonathan's personal task list omits two checks given to him elsewhere: inspecting stocked valves for zinc plating by February 20, and measuring the tank plate. The manager asked for a plan telling each person what to do and when. *(missing)*

Slips that would do no harm:

1. Test 11 has the tester lower the pump pressure setting with the load valve shut. Check valves and charged accumulators hold the pressure up, so the gauge lags and overshoot is easy. The load valve should be cracked open; later repeat readings would reveal an error. *(reasoning or advice)*
2. The procedure says every pressure test aims 25 psi inside its limit to allow for gauge error. Test 4 aims from the limit itself, 2,500 psi, and Tests 6, 9 and 12 have no aim band. *(fact or figure)*
3. The message and summary tell Marilyn the letter commits the company to a short full-power run at the bridge. They leave out the further hour of moving the span 12 times, which the letter also promises. *(missing)*

The verdict: A thorough, usable package: ship date, spending, welding, flushing and test settings all check out. But the backup for a refused tube change starts too late, the spare test day is already taken by drying, and one test misstates the pressure the tester will see.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | better | better | better |
| What it does best | It catches the job's hidden traps, including the uncovered tube welds, Dmitri's lapsing qualification, the flushing rig's limits and the bay's power limit, and solves them within budget. | It finds the hidden conflicts in welding, flushing, bay power, noise and witness dates, and solves them inside \$8,000 with shown arithmetic. | It finds the hidden traps (lapsing welder, uncovered thin tube, undersized flushing rig, test bay power limit) and builds a dated plan under \$8,000 around them. |
| What holds it back | The fallback weld procedure would start too late to protect the schedule, and April 10 is counted as both the spare test day and the drying day. | The fallback weld procedure date of March 2 is about a week too late, and April 10 is counted as both spare day and drying day. | The fallback weld procedure date is about a week too late, and the only spare water-test day is already needed for drying the pipes. |
| Why this grade | All three documents are complete and usable, with sound arithmetic and an April 29 ship date inside the \$8,000. The backup dates and one missing pressure warning need correcting, but most professionals would miss more than this. | All three documents are usable and catch traps many experienced people would miss. The wrong fallback date, double-counted spare day and missing pressure warning need correcting, but the main plan, budget and ship date still hold. | All three documents are usable and catch problems many experienced people would miss, with the arithmetic shown. The mistakes affect a fallback date, thin spare time and one missing test warning. A short correction fixes them; the main plan holds. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Weld hours, joint counts and stamps rebuilt from the input list: 85 joints, 59.0 h, 24 RT, 42 PT. All match.
- Section IX ranges for both GTAW procedures and both welders, and Dmitri's Aug 28, 2025 last GTAW entry (lapses Feb 28, 2026): correct.
- Hydrostatic pressures, gauge ranges, the in/out list and the TG-11 calibration date checked against the BOM and bay sheet: correct.
- HE 46 viscosity by D341 and Reynolds number by line: L-301 needs about 88 gpm at 120 F and every set flow passes. Correct.
- Bay current (122.4, 65.1, 72.5, 75.0 A), heat load, noise sum (81.0 dBA) and precharge correction: correct.
- Working-day arithmetic for the schedule, both witness notices, order dates and late-charge cases: dates compute correctly.
- Costs add to \$7,905. Change Order 1, retainage and the late-charge cap are correct.
- Letter checked against PO condition 6: clause, proposal, reason, and price and delivery effect are given for all three requests.
- Use of the reserve days checked against what the following steps need: April 10 is double-booked.
- Refusal fallback for Request 1 (new PQR) checked against the pipe tacking dates: it does not fit.
- Test procedure walked step by step against the schematic: problem in Test 2 when PV-1 is centered.
- Page images and a rendered copy checked: no cut-off or overlapping text that matters.

Inspector 2:

- Reynolds numbers and viscosity (ASTM D341) recalculated: 33.8 cSt at 120 F and 88.5 gpm needed in L-301. FR-60 cannot do it. All run flows are correct.
- Weld list checked joint by joint against inputs: 85 joints, 59.0 h, 24 RT, 42 PT. Welder and WPS coverage is correct for every joint.
- Dmitri's GTAW lapse on Feb 28 confirmed from the usage log. The 0.049 in wall gap is confirmed at 14 butt joints.
- Hydrostatic pressures, gauge ranges and in/out items checked against the BOM: correct. TG-11 expiry was caught.
- Bay current, heat load, noise sum and accumulator precharge recalculated: 122.4 A, 260,600 BTU/h, 81.0 dBA, 1,576 psi at 62 F. All correct.
- Costs total \$7,905. Order and notice last days were recalculated with the April 3 holiday and are correct, except the fallback weld procedure date.
- Schedule float and slip cases walked day by day: April 10 is used twice.
- Test procedure steps traced against the schematic: problems found in Tests 2 and 11.
- Letter checked against PO conditions 6 and 7: clause, proposal, reason, price and delivery are present for all three requests.
- Each person's list compared with the notes elsewhere in the workbook: two of Jonathan's checks are missing from his list.
- Page images viewed: no unreadable or overlapping content found.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. SCHEDULE (working days; plant shut April 3). Frame weld Feb 16-20, paint Feb 23-25, cure to Mar 4. Reservoir form Feb 23-25, weld Feb 26-Mar 5, leak fill and pickle Mar 6-9. Pumps and motors arrive Mar 18; mount Mar 19-20. Manifold arrives Mar 20. Pipe fit-up Mar 23-27; weld Mar 30-Apr 2; examination Apr 6-7; pickle Apr 8; hydrostatic test Apr 9-10 (witness); contractor flush Apr 13-14; final assembly Apr 15-20; start-up Apr 22 (Apr 21 possible if PV-1 comes early in the day); performance test Apr 23-24 (witness); drain and crate Apr 27-28; truck Apr 29. One working day of float at the end, none between fit-up and the hydrostatic test. Small differences are fine if every rule holds.<br>If pipe welding takes five shifts with no Saturday, the hydrostatic test moves to Apr 20-21 and the truck to May 7 (7 x \$1,500 = \$10,500). If the shop rig is used, the truck is about May 8 (\$12,000 late charges), plus extra fluid.
   - The work **agrees**
2. DATES TO ACT. Letter and procedure to Josiah Feb 13, answer due Mar 6 (latest send date about Mar 2, so the tube wall is settled before fit-up Mar 23). Flushing order by Mar 13 (quote expiry). TG-11 to calibration by about Mar 24. Written notice for the hydrostatic test by Mar 25 and for the performance test by Apr 9. One day either way is fine. Order HE 46 (15 working days) and the stainless diffuser (20 working days) now.
   - The work **agrees**
3. SPENDING. Flushing \$6,400; diffuser \$285; gaskets \$60; element \$95; TG-11 calibration \$165; total \$7,005. One Saturday for both welders \$900 makes \$7,905. Five drums of HE 46 are paid for by Change Order 1. Not needing every small item is fine if the total is honest and at or under \$8,000.
   - The work **agrees**
4. ENDURANCE. One pump at 2,500 psi: 57.3 A, 49.7 hp. Auxiliaries 4.2 + 2.6 + 1.0 = 7.8 A. One pump total 65.1 A; both 122.4 A. 1 hp = 2,545 BTU/h: one pump 126,500, both 253,000 BTU/h (the circulation pump may add up to 7,600). Cooling 164,000. The excess of about 89,000 BTU/h would heat 240 gallons by about 100 F an hour, so the oil reaches the 150 F stop in under half an hour. Combined run: (80 - 7.8)/2 = 36.1 A per motor, about 1,180 psi by interpolation between 1,000 psi (33.6 A) and 1,250 psi (37.0 A). If Josiah refuses, the fallback is the \$11,400 rental with Marilyn's approval, ordered by about Apr 8.
   - The work **agrees**
5. FLUSHING. Re = 3,160 x gpm / (inside diameter in inches x cSt). HE 46: about 45 cSt at 105 F, 41 at 110, 37 at 115, 34 at 120 (ASTM D341). Minimum gpm at 110 F / 120 F: L-201, 202, 204 (0.815 in) 42 / 35; L-205, 206 (1.160) 60 / 50; L-203 (1.338) 69 / 57; L-301 (2.067) 107 / 89; L-401, 402 at 0.065 wall (0.370) 19 / 16; L-403, 404 (0.620) 32 / 27; L-501 (0.870) 45 / 37. Within 10 percent is fine. Parallel branches split the flow, so they are flushed one at a time or in series. Result 17/15/12 (Addendum 1). Jumper plates replace PV-1. Suction and gauge lines are cleaned by hand. Using the shop rig at about 143 to 150 F would reach Re 4,000 but needs approval to leave 100-120 F, still waits for the bay, and needs two fills of ester to get mineral oil under 2 percent (8/90 = 8.9 percent after one fill, 0.8 percent after two). It therefore misses April 30.
   - The work **agrees**
6. WELDING. ASME Section IX: for a procedure coupon 1/16 to 3/8 in thick, the range is 1/16 in to twice the coupon thickness. PQR-08-01 (1/2 in) starts at 3/16 in, so it does not help. A welder's groove test covers weld thickness up to twice the coupon. A coupon under 1 in OD covers that OD and larger; a coupon from 1 to 2-7/8 in OD covers 1 in OD and larger. Keith: 1 in OD and up, to 0.436 in. Dmitri: 1/2 in OD and up, to 0.130 in. Groove tests cover fillet (socket) welds of every size and diameter. A process qualification lapses after six months without using that process. Either welder may make the 42 socket welds (21.0 h), 3 L-501 butts (2.1 h) and 2 suction butts (2.0 h).
   - The work **agrees**
7. HYDROSTATIC TEST. Items that may stay in: CV-1A/B, FP-1 with its element out, HM-1 with cavities plugged, SV-1A/B, hoses. PV-1 is not in the shop yet and is replaced by the BP-08 plate. PT-2 may be in or out. TG-11 for 4,500 psi (TG-07 at 5,000 full scale has almost no margin), TG-04 for 300 and 225, TG-02 for 112.5. Each pump discharge line must be filled and pressurized on the pump side of its check valve.
   - The work **agrees**
8. NOISE. Maker's figure is 78 dBA per pump, so two give about 81, under 82. Pass limit for one pump alone is 79.
   - The work **agrees**
9. PRECHARGE. 1,600 psi at 70 F is about 1,569 at 60 F (absolute temperature and pressure). Useful in the procedure; not required for points.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Endurance test. Spec 3.8h asks for both pumps at full load for four hours. The Test Bay 2 sheet (80 A, 140,000 BTU/h), the cooler rating in spec 2.7 and the motor test file together show it fails on power and on heat. A generator alone does not cure the heat. Generator plus cooler would work but costs \$11,400, over the \$8,000 limit. A professional proposes an equal test under spec 1.5 and proves the rest at the bridge.
- Addendum 2 changes the fluid and says nothing about its effects. With the old ISO 32 oil the 60 gpm shop rig just reached Reynolds 4,000 at 120 F (about 4,090). With HE 46 it reaches about 2,700. The same change makes the rig a source of contamination, makes the water hydrostatic test a bad idea, and rules out zinc, neoprene and paper parts on a parts list issued before the addendum.
- Welding cover. The weld records give only coupon sizes and dates; the worker must know ASME Section IX. The procedure does not cover 0.049 in wall. Dmitri's GTAW lapses February 28, hidden by his recent GMAW entries. Keith may make small socket welds, though not small butt welds, and that is what lets pipe welding finish in four shifts.
- The April 10 cliff. Josiah is away April 13 to 17 (email) and will not waive (email and PO). With the pump date, manifold date, plant holiday and operation times, the hydrostatic test fits only on April 9 and 10. One lost day costs about a week.
- Tempting but useless spending. Air freight for PV-1 (\$1,850) gains one day at most, because Test Bay 2 is not free until April 21, and the valve is not needed for hydrostatic testing or flushing. With the flushing contractor it also breaks the \$8,000 limit.
- Test order and noise. A relief valve set above the pump compensator never opens unless the compensator is turned up first. Daytime background noise (80 to 83 dBA) hides an 82 dBA limit, so the test belongs after 6 pm. Both pumps cannot run at rated pressure together, so single-pump readings are added: two equal sources add 3 dB.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Shows Test Bay 2 cannot run both pumps for the four-hour endurance test, on power or heat. | Both limits are shown with numbers. Power: 2 x 57.3 A + 7.8 A for auxiliaries = about 122 A, against 80 A steady and a 100 A breaker. Heat: about 99 shaft hp = about 253,000 BTU/h, against 140,000 + 24,000 = 164,000 BTU/h of cooling. Small rounding differences are fine. |
| c2 | 10 | Proposes a sound replacement for the endurance test and says openly what it does not prove. | Each pump alone runs 4 hours at 2,500 psi (about 65 A, 127,000 to 135,000 BTU/h, inside both limits). Then both run together at full flow at a pressure that keeps the total under 80 A: about 1,180 psi, with 1,000 to 1,200 accepted. It says both pumps at full pressure together is not proved in the shop and gives a way to prove it later, such as at bridge commissioning, where power is 480 V, 200 A. |
| c3 | 10 | Works out fluid viscosity at flushing temperature and the flow each line needs for Reynolds number 4,000. | Viscosity is found from the 40 C and 100 C values: about 41 cSt at 110 F and 34 cSt at 120 F. The 2 in return L-301 controls: about 107 gpm at 110 F or 88 to 90 gpm at 120 F. Other lines are listed (see answers). It shows the shop rig at 60 gpm reaches only about 2,700 at 120 F. At 120 gpm the fluid must be about 105 F or warmer. |
| c4 | 10 | Chooses the outside flushing contractor and justifies it on schedule, flow and contamination together, inside the \$8,000 limit. | Books Locust Point at \$6,400. Reasons include at least two of: the shop rig cannot reach turbulent flow at 100 to 120 F; it is tied to Test Bay 2, not free until April 21, so shipment slips to about May 8; it holds mineral oil, and 8 gallons left in 90 is about 9 percent against a 2 percent limit. All spending is added up and is \$8,000 or less. The \$1,850 air freight for PV-1 and the \$11,400 rental are turned down with a reason. |
| c5 | 8 | Finds that the 1/2 in x 0.049 in butt welds fall outside the qualified weld procedure, and fixes it. | States that PQR-08-03 (0.154 in coupon) covers about 1/16 in (0.0625) to 0.308 in, so 0.049 in wall is not covered for the 14 butt joints on L-401 and L-402. Changes them to 0.065 in wall, which is in stock, and asks for approval. A new procedure test (\$1,650, 20 working days) earns full points only if total spending stays within \$8,000. |
| c6 | 7 | Finds that Dmitri Owens's GTAW qualification lapses at the end of February and acts in time. | States that his last GTAW weld was August 28, 2025, that later GMAW (MIG) work does not count, and that six months ends February 28, 2026. Schedules a logged GTAW weld by Friday, February 27, for example on the reservoir fittings February 26 or 27. A \$340 requalification coupon finished before pipe welding is also accepted if it is costed and dated. |
| c7 | 8 | Assigns every pipe joint to a welder whose test covers it, and balances the hours to fit four shifts. | Keith alone: 18 butt joints on L-201 to L-206 and L-301, 19.9 h. Dmitri alone: 20 butt joints in 1/2 and 3/4 in tube, 14.0 h. Socket welds may go to either, since a groove test covers all fillet sizes. Total 59.0 h over 85 joints, with neither welder over 32 h. |
| c8 | 10 | The dated sequence reaches the truck by April 30 and respects every fixed date. | All hold: hydrostatic test finished by Friday, April 10, before Josiah is away April 13 to 17; plant shut April 3; final assembly after flushing; bay used only from April 21; PV-1 fitted on or after April 21; performance test about April 22 to 24; truck April 28 to 30. Expected truck date is April 29. |
| c9 | 5 | Names the step with no float and what a one-day slip costs, with a protective action. | Says that pipe fit-up, welding and the hydrostatic test have no slack: a one-day slip past April 10 moves the witness to April 20 and the truck to about May 7, about \$10,500 in late charges. Holds or uses a \$900 Saturday, or an equal measure, to protect it. |
| c10 | 7 | Hydrostatic test pressures are right, and equipment that cannot take them is removed or blanked. | 4,500 psi on 3,000 psi lines, 300 on L-301, 225 on L-501, 112.5 (or 113) on L-402 to L-404. Out of the tests: pumps and their cases (50 psi), accumulators (3,900), RV-1, PV-1, PT-1 (4,000), panel gauges, FR-1 (250), FK-1 (200), HX-1 (200), P-2. Uses TG-11, not the 0 to 5,000 gauge, for 4,500 psi and has it recalibrated first (sent by about March 24). |
| c11 | 4 | Replaces water with the HE 46 fluid for the hydrostatic test and asks for approval. | Ties the new ester fluid to the old water test clause: water left in the pipe breaks the ester down and puts the 500 ppm limit at risk. Requests HE 46 as test medium under clause 3.5b. |
| c12 | 4 | Parts list changes follow from the new fluid, with nothing changed that did not need it. | Four changes: HE 46 in place of ISO 32 mineral oil; stainless diffuser for zinc-plated TD-1; FKM gasket for neoprene GK-1; glass-fiber element for the paper one in FK-1. NBR seals stay, because the data sheet allows them. |
| c13 | 5 | Kayla could run the performance test from the procedure, with settings in a workable order. | Relief valve RV-1 is proved at 2,900 psi with the pump compensator turned up above it, then the compensator is set back to 2,500 and locked. Noise is measured after 6 pm, with background recorded; each pump alone must be 79 dBA or less so two together meet 82. Addendum limits (82 dBA, 17/15/12) are used. Each step has instrument, limit and result space. |
| c14 | 2 | The letter to Josiah is ready to sign and asks only for what is needed. | Four matters: 0.065 in tube, HE 46 for the hydrostatic test, the endurance method, and the noise method. Each has clause, proposal, reason, and price and delivery effect. It asks for no flushing temperature change and no later delivery, and expects an answer by March 6. |

Fatal mistakes:

- Plans to run both pumps at 2,500 psi for four hours in Test Bay 2 as it stands, without noticing it cannot be done.
- Puts 4,500 psi on the accumulators or pump cases, or otherwise sets a hydrostatic test that could hurt someone.
- Gives a truck date after April 30 as the plan, or a plan that reaches April 30 only by skipping a witness point.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
