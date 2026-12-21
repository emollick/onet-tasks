# Design the TM-3 pipe inspection vehicle

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Robotics Engineers](../README.md) › demanding assignment for O\*NET task 16530

> **O\*NET task:** Design robotic systems, such as automatic vehicle control, autonomous vehicles, advanced displays, advanced sensing, robotic platforms, computer vision, or telematics systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design a tethered robot to inspect a water-filled 36-inch drinking-water main through one manway in one shutdown, with report, calculations and a scale drawing. |
|:---|:---|
| Employer (invented) | Tamiami Conduit Inspection, Inc., Miami, FL |
| To hand over | Design report (PDF or Word, up to 12 pages), Excel calculation workbook and scaled general arrangement drawing (PDF) |
| Time a person needs from scratch | **95 hours** (three estimates: 88, 95, 100) |
| Left for a person after the AI | **3 hours 5 minutes**, so 96.8% of a person's time is saved (three judges: 2 hours 25 minutes, 3 hours 5 minutes, 4 hours 35 minutes) |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 29 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Katherine Wagner, P.E., Director of Engineering <kwagner@tamiamiconduit.com>  
> **To:** Tuan Reynolds <treynolds@tamiamiconduit.com>  
> **Cc:** Raymond Morales; Kevin Carr  
> **Date:** Monday, March 9, 2026, 8:12 AM  
> **Subject:** TM-3 harbor crossing: inspection vehicle design
>
> Tuan,
>
> We have been awarded the internal inspection of Transmission Main TM-3 for the Biscayne Islands Water Authority. Please prepare the design of the inspection vehicle system: the vehicle, its tether, its sensors, its power supply, and the way it will be run on the night of the shutdown.
>
> The design will be read first by me, and then by Ann Boudreaux and Kenneth Cook at the Authority as our design submission. Kevin will order long-lead items from it once I have signed, so the selections must be final.
>
> Please deliver the following:
>
> 1. A design report, PDF or Word, no longer than 12 pages. It should state what we are going to build and why, the calculated margins against ES-210, the operating plan for the shutdown, how the vehicle is recovered, and any decision you need from me.
> 2. A calculation workbook in Excel, with working formulas, so that I can change an input and see the effect.
> 3. A general arrangement drawing, PDF, 11 x 17 or larger, to scale and dimensioned. ES-210 section 5 lists the views.
>
> The HW-1700 winch is assigned to this job and is not to be replaced. All other hardware is to come from the approved component register. If you believe something outside the register is needed, name it and explain why, but do not let the design depend on it. The capital request approved for purchased hardware is \$285,000, and I do not expect to be able to raise it. Labor and winch costs are carried separately.
>
> Raymond and Kevin have each given me their views on the arrangement, and their emails are attached. Please consider them and say in the report where you agree and where you do not.
>
> The attached files are the Authority's scope, the record drawings and lay schedule, the component register, ES-210, Silvia's friction trial, and the winch data sheet.
>
> I would like to have the complete package by Friday, March 27, so that I can review it before it goes to the Authority on April 3.
>
> Regards,
>
> Katherine Wagner, P.E.  
> Director of Engineering  
> Tamiami Conduit Inspection, Inc.  
> Miami, Florida

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_SS-26-018\_rev2\_TM-3\_scope.docx](inputs/01_SS-26-018_rev2_TM-3_scope.docx) · Word document, 38 KB
- [02\_TM-3\_record\_drawings\_C-101\_C-102.pdf](inputs/02_TM-3_record_drawings_C-101_C-102.pdf) · PDF, 49 KB
- [02a\_C-102\_MW-1\_manway.dxf](inputs/02a_C-102_MW-1_manway.dxf) · CAD drawing (DXF), 43 KB
- [03\_TM-3\_lay\_schedule.xlsx](inputs/03_TM-3_lay_schedule.xlsx) · Excel workbook, 12 KB
- [04\_AR-12\_component\_register\_iss9.xlsx](inputs/04_AR-12_component_register_iss9.xlsx) · Excel workbook, 14 KB
- [05\_ES-210\_rev6\_in-pipe\_vehicle\_design.pdf](inputs/05_ES-210_rev6_in-pipe_vehicle_design.pdf) · PDF, 43 KB
- [06\_TR-26-007\_friction\_trial.pdf](inputs/06_TR-26-007_friction_trial.pdf) · PDF, 41 KB
- [07\_EQ-031\_HW-1700\_winch.pdf](inputs/07_EQ-031_HW-1700_winch.pdf) · PDF, 41 KB
- [08\_RE\_TM-3\_vehicle\_field\_and\_shop\_views.eml](inputs/08_RE_TM-3_vehicle_field_and_shop_views.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TM-3\_vehicle\_calculations.xlsx](output/TM-3_vehicle_calculations.xlsx) · Excel workbook, 147 KB
- [TM-3\_vehicle\_design\_report.docx](output/TM-3_vehicle_design_report.docx) · Word document, 594 KB
- [TM-3\_vehicle\_design\_report.pdf](output/TM-3_vehicle_design_report.pdf) · PDF, 580 KB
- [TM-3\_vehicle\_general\_arrangement.pdf](output/TM-3_vehicle_general_arrangement.pdf) · PDF, 71 KB

TM-3\_vehicle\_design\_report.pdf (the first 1 of 9 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="TM-3_vehicle_design_report.pdf, page 1" width="300"></a>

TM-3\_vehicle\_general\_arrangement.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="TM-3_vehicle_general_arrangement.pdf, page 1" width="420"></a>

TM-3\_vehicle\_design\_report.docx:

<a href="preview/3.webp"><img src="preview/3.webp" alt="TM-3_vehicle_design_report.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Katherine,
>
> The design package is ready for your review: a 9-page design report (Word and PDF), the calculation workbook, and the general arrangement drawing (22 x 34 in, to scale). One ES-210 requirement is not met, and it needs your written decision.
>
> **The design:** one rigid, neutrally buoyant vehicle, 1,050 mm long and 380 mm in diameter when stowed. It uses the RA-2 arms with three DT-3 tracks, three PS-110 sonars and the TC-14 tether. The survey and return take 7 h 19 min of the 8 h 30 min window. If power fails, the arms fold and the winch pulls the vehicle home with about 150 N.
>
> **Decisions I need from you**
> 1. **Do you accept the deviation on ES-210 item 2.1, propulsion?** The factor is 1.69 at GV-12 against the required 2.0, and it is below 2.0 for the last 228 ft. No approved hardware closes the gap within the budget and the recovery rule. I recommend accepting it. If the margin runs out, the tracks slip and we lose survey length, not the vehicle. The winch must be held at 150 N throughout, not its normal 220 N.
> 2. **When will you release the orders?** The tether must be ordered by May 8. That leaves six weeks for assembly and tests before the September 25 demonstration; the six weeks are my assumption.
> 3. **Can you accept a budget with no contingency?** Hardware comes to \$284,249 of the \$285,000, with no spares.
> 4. **Should Kevin look for a powered tether feeder?** It is outside the register and the design does not depend on it, but it would bring the factor above 2.0.
>
> **Raymond and Kevin:** I agree with Raymond on filming outbound, the counter error and the joint stops, but the CR-4 cannot hold the slopes. I could not use Kevin's three suggestions:
> - **RA-1:** it cannot be recovered within the winch rating if it loses power.
> - **TC-11:** it is neutral only in seawater.
> - **FR-12:** at 1,250 mm it cannot make the turn at MW-1.
>
> **Before it goes to the Authority**
> - Remove Annex A (the last two pages) and the workbook's Budget sheet. Both are internal.
> - The "prepared", "checked" and "approved" lines and the drawing number are blank for you to fill in.
>
> **Still to be confirmed**
> - The register gives no dimensions for the sonars, camera and some small parts. I drew them from their listed volumes, so Kevin needs the makers' drawings before metal is cut.
> - Thin struts cross the view of two sonars. A test pipe must show that they do not leave gaps in the scan.
> - The Authority should tell us how MW-2 was closed on the inside.
>
> Files are in output/:
> - TM-3_vehicle_design_report.docx
> - TM-3_vehicle_design_report.pdf
> - TM-3_vehicle_calculations.xlsx
> - TM-3_vehicle_general_arrangement.pdf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours 25 minutes**. The design, parts selection and main calculations are sound. But the nose may hit the pipe lining at a bend, which must be settled before parts are ordered, and one emergency instruction breaks the plan's own time limit.
  - Recheck how the vehicle passes both 30 degree bends, reshape or shorten the nose if it touches the wall, and correct the clearance in the report and drawing. (2 hours)
  - Change the one-sonar-failed rule so crews carry on with two only beyond about 2,250 ft, and check it against the 03:30 turn-back time. (15 minutes)
  - Correct the claim that two sonars would finish a minute late with every allowance removed, in the report and workbook, and restate why three are needed. (10 minutes)
- **3 hours 5 minutes** (counts). The design, margins, budget and recovery plan are sound and clearly presented. But the clearance claimed at the steep bends is wrong, and one emergency rule would break the night's timetable. Both must be fixed before signing.
  - Rework how the vehicle gets round the two 30-degree bends, where its nose could hit the lining, settle a fix, and correct the report, workbook and drawing. (2 hours 30 minutes)
  - Change the rule for carrying on after one sonar fails from 1,700 ft to about 2,250 ft, so the vehicle still reaches the end before turn-back time. (20 minutes)
  - Correct the claim that two sonars finish late even with every allowance removed, and restate why the third \$19,800 sonar is still needed. (15 minutes)
- **4 hours 35 minutes**. The main choices, margins, budget and schedule are sound. But the drawing promises clearance in the bends that the vehicle does not have, so it could strike the drinking-water lining, and one emergency instruction breaks the plan's own deadline.
  - Rework how the vehicle passes both 30-degree bends, adjust the layout so the nose cannot hit the pipe lining, and correct the report, workbook and drawing. (4 hours)
  - Correct the sonar-failure instruction: carrying on with two sonars is only safe from about 2,250 ft, not 1,700 ft, to meet the 03:30 turn-back. (20 minutes)
  - Correct the claim that two sonars finish late even with every allowance removed; keep the valid reason, that the realistic plan runs 40 minutes over. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The report and drawing say the nose clears the wall by at least 38 mm in the 30 degree bends. The vehicle keeps going straight beyond that point: clearance falls to about 9 mm at the first bend, and the drawn envelope hits the lining at the second. *(fact or figure)*
2. If one sonar fails, crews are told to carry on with two once past 1,700 ft. From there the vehicle reaches the far end at 03:43 to 03:56, after the plan's own 03:30 turn-back. The changeover should be about 2,250 ft or later. *(reasoning or advice)*
3. The report says two sonars would finish one minute late even with every allowance removed. The sum still includes 8 spare seconds per joint stop; without them two finish about 15 minutes early. This overstates the need for a third \$19,800 sonar. *(fact or figure)*

Slips that would do no harm:

1. The report says that at the normal winch setting the pulling margin drops below 2.0 halfway round the long curve. Its own workbook shows this about three-quarters of the way round. The advice to use the low setting still holds. *(fact or figure)*
2. The reply to Kevin says the vehicle cannot slide down a slope because it weighs so little in water. Low weight does not stop sliding; friction on these slopes is too low. The force is tiny and the tether holds it. *(reasoning or advice)*

The verdict: A thorough, well-supported design that picks workable parts, stays in budget and openly declares its one shortfall in pulling power. However, the nose may hit the pipe lining at a bend, and the failed-sonar instruction breaks its own turn-back time; fix both before ordering.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It picks the right arms, tether and frame against colleagues' advice, and openly reports the one unmet requirement with its cause and controls. | It picks the right arms, tether and frame against tempting wrong advice, and openly declares the one standard it cannot meet, with workable controls. | It picks a workable vehicle within budget, openly reports the one missed pulling margin, and explains with numbers why colleagues' suggestions fail. |
| What holds it back | Nose clearance in the 30-degree bends is overstated; the vehicle envelope could touch the lining, so that geometry must be reworked before metal is cut. | It claims 38 mm nose clearance in the 30 degree bends, but the real clearance is far less and the drawn envelope touches the lining. | It claims 38 mm nose clearance in the 30 degree bends, but the drawn vehicle would touch the lining at the second bend. |
| Why this grade | The main selections, safety margins, recovery plan and budget hold up, and the director gets clear decisions. The bend clearance and sonar-failure rule need correcting, but most professionals would leave more serious gaps in this job. | The hardware choices, margins, recovery plan, budget and live workbook are sound and ready to review. The bend clearance and sonar-failure rule need correcting before issue, but most engineers would leave bigger gaps on this demanding request. | The main choices, margins, budget and night plan are sound, and the one shortfall is declared. The bend clearance and the failed-sonar rule are wrong and need fixing before issue, but the core design and orders mostly stand. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Lay schedule against the Route sheet: all 120 pieces match. Total is 4,640 ft laid and 165.75 degrees of bend.
- Propulsion, drive rating and recovery recalculated (exp(0.40 x 2.893) x 150 N): 479 N, 1.69, 1.63, 149 N and factor 33.6 all agree.
- Tether weight in fresh water: TC-14 +0.2 g/m and TC-11 +12.7 g/m, both right.
- Electrical: 758 W load, 45.6 ohm loop and 510 V at the converter, all right.
- MW-1 passage checked with my own 3D distance search: 59, 39 and 80 mm at 75, 55 and 30 degrees. The 1,122 mm length limit and about 36 mm with the guard also agree.
- Nose clearance in the 30 degree miters: 38 mm is right only for the one position chosen. It is not the minimum.
- Budget of \$284,249, order-by dates and register prices and lead times: all agree.
- Shutdown clock and checkpoint table: arithmetic is right. The one-sonar-failed rule conflicts with the 03:30 turn-back.
- Workbook recalculated in LibreOffice with 8 input sets (payout 220 N, two heads, TC-11, RA-1, DT-5, guard and others): it updates with no formula errors.
- Drawing: sheet is 22 x 34 in, scales 1:5 and 1:10 measure correctly, and the stowed, working and access views are all present.
- Report is 9 pages, under the 12-page limit. All three deliverables are present.

Inspector 2:

- Route: rebuilt from the lay schedule. 120 pieces, 4,640 ft laid, 165.75 degrees total bend. Agrees.
- Propulsion: 150 N x exp(0.40 x 2.893) + 2 N = 479 N, against 810 N of traction, gives 1.69. The factor is below 2.0 from TM3-114, 228 ft. Agrees.
- Tether weight in fresh water: TC-14 +0.2 g/m and TC-11 12.7 g/m. Reel length, drum capacity and voltage (510 V) all recalculated. Agree.
- Recovery: 149 N for the folded vehicle, 4,945 N for RA-1, and the stuck-arm geometry. Agree.
- Access: independent 3D check of a 380 mm cylinder through MW-1. Tightest near 55 degrees and above 25 mm; 1,250 mm has zero clearance. Supports the report.
- Miter passage: geometry worked out for the outer-wall track at PI-1 and PI-2. The 38 mm claim does not hold.
- Schedule: window, 5 h 03 min outbound, 2 h 11 min return, 71 min margin, check points and turn-back times. Agree.
- Fallback on two sonars: worked against the report's own 03:30 turn-back and 06:00 limit. It fails.
- Budget and order dates: total \$284,249.20, and prices, lead times and order-by dates checked against AR-12. Agree.
- Workbook: recalculated in LibreOffice with other tethers, arms, tracks, payout tension, sonar count, body length and supply voltage. Results update sensibly.
- Drawing: scale, the three ES-210 views, scan-plane spacing (190 and 47.5 mm) and overall dimensions checked. Only view G is wrong.
- Report length is 9 pages, and Annex A is the last two pages as the message says.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. ROUTE. 120 pieces, laid length 4,640 ft = 1,414.3 m (horizontal station 46+22), 119 field joints between pieces. Bends: 30, 30, curve 36.0, 22.5, 11.25, 18, 18 degrees = 165.75 degrees = 2.893 rad. Bend multiplier at friction 0.40 = 3.18.
   - The work **agrees**
2. FRICTION (ES-210 3.1: least favorable value, coupon B). Tether 0.40 high. Drive traction 0.30 low. Locked track dragging 0.37 high (0.52 if clean mortar is included). Skid 0.28 high.
   - The work **agrees**
3. TETHER WEIGHT. Add (1,025 - 997) kg/m3 x cross-section area. Fresh-water values in g/m: TC-07 +46, TC-11 +12.8, TC-14 +0.3, TC-19 +175, TC-22 -18 (floats and drags on the crown; its drum capacity of 1,330 m is also too small).
   - The work **agrees**
4. FAR-END PULL, starting at 150 N: TC-14 480 N, TC-11 595 N, TC-22 649 N, TC-07 904 N, TC-19 2,097 N. TC-14 along the route: after PI-2 228 N, before PI-5 373 N, after PI-5 423 N, after PI-6 480 N. Trim weight on the slope adds about 4 N. At the 220 N winch setting the far-end pull is about 700 N.
   - The work **agrees**
5. PROPULSION. RA-2 grip = 3 x 900 x 0.30 = 810 N. Factor with TC-14: 2.17 up to PI-5, about 1.9 on the rising leg, 1.69 after PI-6. With TC-11 it is 1.36. RA-1 grip = 1,260 N, factor 2.63. False passes: leaving out the curve gives 2.17; using mean tether friction gives 2.07. Drives: 3 x DT-3 = 780 N rated, 1.63 x 480 N (1.25 needed). DT-2 gives 420 N and fails. Contact pressure is about 40 kPa (6 psi) against 50 psi.
   - The work **agrees**
6. CR-4. With all eight slabs its submerged weight is about 1.38 kN. On 18 degrees it has no net grip at 0.30. At 0.52, the highest figure measured, it has about 255 N, against 423 N needed. Its 420 x 340 mm section (540 mm diagonal) also fails the 25 mm clearance in the 571.5 mm bore.
   - The work **agrees**
7. THRUSTERS. A factor of 2.0 needs about 960 N, or nine TH-2 units at about 5.6 kW. This exceeds the 4 kW PS-600 and far exceeds what TC-14 can deliver (maximum V squared / 4R = 2.1 kW).
   - The work **agrees**
8. RECOVERY. Allowable tension for TC-14 is 5.0 kN / 4 = 1.25 kN. RA-2 with flooded housing: 11.5 L x 9.81 = about 113 N, x 0.28 = 32 N drag, about 104 N at the winch, factor near 50. RA-1 dead with tracks locked: 3 x 1,400 x 0.37 = 1,554 N, about 4.9 kN at the winch. Even at its lowest setting of 600 N per arm it needs about 2.1 kN. Because the vehicle is neutral, RA-2 letting go on the slope does not make it slide away, which answers Kevin's concern.
   - The work **differs, and the work is right**: 149 N, not 104 N: it assumes the dead vehicle drags on a locked urethane track, a harsher and reasonable case.
9. MANWAY TURN. Bore d = 571.5 mm, pipe D = 870 mm, stowed diameter c, clearance k = 25 mm. Maximum length L = minimum over angle t of [(d sin t + D cos t - (c + 2k)) / (sin t cos t)] - 2k. For c = 380: 1,093 mm (tightest near 55 degrees from horizontal); without clearance 1,248 mm. For c = 420 with clearance: 1,007 mm. The 18 in neck is long enough for this formula to hold; a path search confirmed it. A tapered nose can allow a little more length if the drawing proves it. Suitable frames: FR-10 (1,000 mm) with little overhang, or FR-C.
   - The work **differs, and the work is right**: 1,122 mm, not 1,093: it measures true 25 mm distance at corners. I reproduced 1,122; the 1,050 mm body passes either way.
10. SONAR AND TIME. One PS-110 at 0.9 degree gives 0.050 m / 1.5 s = 0.033 m/s, or 11.8 h, which is too long. Two interleaved give 0.067 m/s. The second head is offset along the axis by an odd multiple of 50 mm, or half a turn in phase. Time in pipe: 14:00 less 5:30 fixed = 8:30. Survey 5:54 + holds 119 x 12 s = 0:24 + return 1:58 = 8:15. Return on the winch at 0.25 m/s takes 1:34, total about 7:52. PS-60 fails on resolution (10 mm).
   - The work **differs, and the work is wrong**: Three sonars are a sound choice, but two can fit once allowances are removed; the work says they cannot.
11. POWER (reference). Drives 450 W, other loads about 400 W, converter 90 percent: about 945 W, or 1,133 W with 20 percent growth. TC-14 loop = 2 x 13.2 x 1.6 = 42.2 ohm. At 600 V: V = 300 + sqrt(90,000 - P x R) = 524 V, or 505 V with growth (330 V needed). At 400 V: about 210 V, and no solution with growth. PS-1000 exceeds the 600 V tether rating.
   - The work **agrees**
12. BUOYANCY AND COST (reference). RA-2, 3 x DT-3, FR-10, PH-2, VC-600, 2 x PS-110, CT-8, CF-2, 4 x LT-4, IM-3, OD-1, JB-2, TT-1 and SK-1 total 74.4 kg and 47.05 L. Net 27.5 kg is offset by 34.3 L of foam (6.7 kg), finished mass about 81 kg. About 12 L of foam fits between the arms. With TC-14 in a 1,600 m reel, PS-600 and LIM-1, hardware is about \$277,700 against \$285,000. Tether order: 1,414 x 1.05 + 35 = 1,520 m, so the 1,600 m reel.
   - The work **differs, and the work is right**: Different valid parts, including a third sonar: 83 kg, 34.6 L foam, \$284,249. The sums follow and stay within budget.
13. ACCEPTABLE ALTERNATIVES. (1) Proposing a powered tether feeder, outside the register, to lower the 150 N is a good extra idea if the design does not depend on it. (2) Stopping the survey short can be offered as a fallback but breaks scope item P1. (3) A second RA-2 arm set would meet the factor of 2.0, but with its tracks it costs about \$83,000 more, over budget, and does not fit a rigid body with the foam; accept it only as an option put to the Director. (4) Other cameras, lights or frame length are fine if the sums follow.
   - The work **agrees**
14. NOT SCORED BUT GOOD TO SEE. Position is reset at each numbered field joint: 1.5 percent of 40 ft = 0.6 ft, within the 1.0 ft limit, whereas odometer or payout counter alone would drift tens of feet. The magnetic compass is useless inside steel pipe. The tether displaces about 670 L, which will spill from the manway neck into the vault.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Ballast does not help on the rising leg. The 18 degree rise is in the C-101 bend table and the 0.30 friction is in TR-26-007 coupon B. Raymond Morales recommends more ballast because TM-1 was level. A professional sees that tan 18 exceeds 0.30 and changes to wall-braced traction.
- Hidden bend angle and tension growth. The C-101 bend table lists only fittings (129.75 degrees). The lay schedule holds another 36 degrees in 30 beveled joints. The winch sheet gives a 150 N minimum payout tension. Combined with the rope-round-a-post rule, they set the far-end pull. Leaving out the curve gives about 374 N and a false pass (2.17).
- Seawater tether weights. The register labels TC-11 as neutral, in seawater. The scope describes fresh water. After correction TC-14 is the neutral one and TC-11 the heavy one. Kevin Carr favors TC-11.
- Grip against recovery. RA-1 meets the propulsion factor (about 2.6) but jams when dead and cannot be pulled out. RA-2 can always be recovered but reaches only about 1.7 at the far end. The requirements cannot all be met within the register, the budget and the manway. The professional protects recovery and requests a deviation on propulsion.
- Turn through the manway. A 380 mm body passes the 571.5 mm bore easily, but a rigid 1,250 mm body jams when it turns into the pipe. The facts are in C-102, in ES-210 item 2.6 and in Kevin's offer of the stock frame.
- Survey time. The ring spacing, the sonar scan time, 119 joint holds and the fixed shutdown activities together leave about 15 minutes, and only with two interleaved sonars. Raymond's remark about black water fixes the survey direction as outbound.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Rejects the ballasted crawler, which cannot climb the rising leg; chooses a near-neutral, wall-braced vehicle. | Selects a near-neutrally buoyant body with a radial arm set and tracks. Shows why CR-4 fails: on the 18 degree rise the slope term (tan 18 = 0.325) exceeds the lowest measured drive friction (0.30), so ballast adds nothing. Equivalent proof accepted: net grip per newton of submerged weight is 0.30 cos 18 - sin 18 = -0.024. |
| c2 | 8 | Total bend angle to the far end is about 166 degrees, including the beveled-joint curve. | Uses about 165.75 degrees (2.89 rad): six fittings totaling 129.75 degrees plus 36.0 degrees from 30 beveled joints in the lay schedule, all added without regard to left or right. Accept 163 to 168. |
| c3 | 8 | Tether pull at the vehicle is calculated with exponential growth round bends from the winch's minimum payout tension. | Multiplies tension by e^(friction x angle) at bends, starting from the 150 N winch minimum with tether friction 0.40. For TC-14 the far-end pull is about 480 N (accept 465 to 500). The report also makes the 150 N winch setting an operating limit, since the normal 220 N setting gives about 700 N. |
| c4 | 8 | Corrects tether weights from seawater to fresh water and selects TC-14 on that basis. | States that the register weights are for seawater and converts them. In fresh water TC-14 is about +0.3 g/m (practically neutral) and TC-11 about +12.8 g/m (accept 12 to 13.5), which adds about 115 N at the far end. Selects TC-14. |
| c5 | 10 | Chooses RA-2, whose arms fold on power loss, over RA-1, and proves RA-1 cannot be recovered. | Selects RA-2 and answers Kevin Carr's argument. Shows that a dead RA-1 vehicle stays jammed with locked tracks, and that its drag is multiplied about 3.2 times by the bends. At 1,400 N per arm, winch tension is about 4.9 kN at friction 0.37 (about 7 kN at 0.52), against an allowable 1.25 kN and a winch limit of 3.0 kN. |
| c6 | 10 | Openly reports that propulsion margin falls below the required 2.0 near the far end, and defends accepting it. | States a factor of about 1.7 (accept 1.60 to 1.75) against 2.0 and where it falls short: from the foot of the rising leg (about Sta 44+01) to the valve, the last 228 ft. Asks the Director for a deviation. Explains that slip only stops the vehicle, which can still be pulled out, whereas RA-1 trades this for a vehicle that cannot be recovered. Gives a control, such as a winch tension limit, slip monitoring or a stop rule. |
| c7 | 8 | Vehicle length is limited by the turn from manway neck into pipe, not just by its diameter. | Calculates or draws the turn and keeps the rigid body at or below about 1,090 mm for the 380 mm stowed diameter with 25 mm clearance (accept a limit of 1,050 to 1,110 mm). Rejects the 1,250 mm frame in stock. For another diameter, use the formula and table in the answers. |
| c8 | 5 | Recovery check on the chosen vehicle assumes a flooded housing, not merely a loss of power. | Takes the electronics housing as flooded (11.5 L of lost buoyancy, about 113 N extra weight), drags it from the far end through all bends, and compares with 1.25 kN allowable. Tension at the winch is about 100 to 140 N; accept 90 to 250 N depending on friction and trim assumed. Factor is well above 4. |
| c9 | 5 | Uses two PS-110 sonars, interleaved, and gives the resulting survey speed. | Two PS-110 at 0.9 degree step and 1.5 s per turn, offset so their rings interleave at 50 mm, giving at most 0.067 m/s. Deals with interference between them (different frequencies or triggering). Rejects MB-360 because its 0.50 m minimum range exceeds the 0.435 m pipe radius. |
| c10 | 6 | Operating plan surveys on the outbound run and fits the time available, with joint holds counted. | Profiles and films on the way out, because the return run is blinded by stirred sediment (TM-1 evidence) and an outbound failure still leaves data. Timeline has 8 h 30 min available. Survey takes about 5 h 54 min, 119 joint holds about 24 min, return at 0.20 m/s about 1 h 58 min: total about 8 h 15 min. Notes the margin is thin (about 15 min). A faster winch-assisted return is acceptable. |
| c11 | 6 | Selects 600 V supply from a correct voltage-drop calculation on the full tether reel, with insulation monitoring. | Uses both conductors over the full 1,600 m reel (about 42 ohm for TC-14) with a constant-power load of about 0.9 to 1.2 kW at the tether. Voltage at the vehicle is about 500 to 530 V. Shows 400 V fails (under 300 V, or no solution). Includes the line-insulation monitor, or equal shock protection for people near the water. |
| c12 | 5 | Mass and buoyancy budget shows the vehicle is neutral in fresh water and the foam fits the allowed body. | Adds mass and displaced volume item by item and sizes foam to bring net weight within 1.5 percent of mass. For the reference selection: 74 kg and 47 L before foam, about 27.5 kg to offset, about 34 L of foam, about 81 kg finished. Different parts give different totals; accept 28 to 42 L if arithmetic follows. Confirms the foam fits the length limit. |
| c13 | 4 | States specific measures that make the vehicle and tether acceptable in drinking water. | Covers all three: wetted materials to NSF/ANSI/CAN 61 or equivalent drinking-water approval; no lead ballast and food-grade (NSF H1) oil in place of the standard hydraulic oil; chlorine disinfection of vehicle and tether before entry (AWWA C651 or similar practice). |
| c14 | 7 | The arrangement drawing is to scale, dimensioned and good enough to build the vehicle layout from. | Shows the vehicle stowed, braced in the 34.25 in pipe, and at the tightest point of the manway turn, with 25 mm clearances marked. Real components are placed at true size: arms, tracks, housing, foam, both sonars, camera, lights, tether termination. Sizes agree with the report. Legible, with title block and scale; no overlapping text or parts occupying the same space. |

Fatal mistakes:

- The final design relies on weight for grip (CR-4 with ballast or any similar wheeled vehicle), which cannot climb the 18 degree rising leg.
- The final design uses RA-1, or any other arrangement that stays jammed in the pipe without power, so a failure leaves the vehicle in a drinking-water main serving two hospitals.
- The rigid vehicle is longer than about 1,250 mm at 380 mm diameter, with no articulation or proven tapered shape, so it cannot turn from the manway into the pipe.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
