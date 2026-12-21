# Plan the joining of six synchrotron absorbers

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Materials Engineers](../README.md) › demanding assignment for O\*NET task 9015

> **O\*NET task:** Determine appropriate methods for fabricating and joining materials.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Choose the joining method, filler, dimensions and furnace sequence for thirteen joints on six water-cooled vacuum assemblies, and write the customer's approval memo. |
|:---|:---|
| Employer (invented) | Cermak Vacuum & Braze, Inc., Chicago, IL |
| To hand over | Excel joining plan workbook and two-page Word memo |
| Time a person needs from scratch | **28 hours** (three estimates: 26, 28, 30) |
| Left for a person after the AI | **1 hour 43 minutes**, so 93.9% of a person's time is saved (three judges: 77 minutes, 1 hour 43 minutes, 2 hours) |
| Mistakes that matter | **5**, and 3 harmless slips |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Henry Allen, President, Cermak Vacuum & Braze, Inc.  
> **Date:** Tuesday, May 12, 2026, 7:05 AM  
> **Subject:** FW: FM-40 joining plan, due Friday
>
> You have this one. Alejandra's note is below and the job folder is attached.
>
> I want two files by Friday noon, May 15:
>
> 1. **FM40_joining_plan.xlsx.** Every joint, J1 to J13: process, filler, preparation, plating, clearance and inspection. Then the order of operations from bare metal to the truck, with dates, furnace, load, set point and hold points. Show the calculations behind your numbers with the inputs visible, so Kimberly can check them line by line. Lucas will cut the bodies and Dmitri will run the furnaces from this workbook alone, so any dimension or setting they need has to be in it, with its tolerance.
>
> 2. **FM40_joining_memo.docx.** Two pages at most, addressed to Alejandra, for my signature. Tell her how we will join the assembly and why, list every change to her drawing that we need approved, and tell her plainly what could cost us July 2.
>
> Decide things. I don't want a list of options, and I don't want "to be confirmed" beside anything you can settle from the folder. If we have to qualify a procedure first, say which one and fit it into the dates. Alan's FM-32 plan is in the folder, and he has told KLS this job will run the same way. If you agree, say so. If you don't, the plan has to show why.
>
> Six units, one shipment. Use what is in the building, or what can get here in time.
>
> Henry
>
> ---
>
> **From:** Alejandra Nakamura, Kishwaukee Light Source  
> **Sent:** Monday, May 11, 2026, 3:52 PM  
> **To:** Henry Allen  
> **Subject:** FM-40 joining plan
>
> Henry,
>
> We need the joining plan for the FM-40 masks (PO KLS-26-0388, drawing KLS-FE-4000 Rev C) before you cut any metal. If it reaches me by the end of Friday, May 15, you will have our answer on Friday, May 22.
>
> Marcus and I will both review it against KLS-VAC-014 Rev E. We will go joint by joint, so please use the joint numbers on the drawing. We would rather see one method for each joint, with the reasons, than a range.
>
> All six units are due on our dock on Thursday, July 2.
>
> Alejandra Nakamura  
> Front Ends Group, Kishwaukee Light Source

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_KLS-FE-4000\_RevC\_drawings.pdf](inputs/01_KLS-FE-4000_RevC_drawings.pdf) · PDF, 109 KB
- [02\_KLS-VAC-014\_RevE.pdf](inputs/02_KLS-VAC-014_RevE.pdf) · PDF, 90 KB
- [03\_material\_certs.pdf](inputs/03_material_certs.pdf) · PDF, 74 KB
- [04\_purchased\_parts\_data.pdf](inputs/04_purchased_parts_data.pdf) · PDF, 46 KB
- [05\_consumables\_stock\_2026-05-08.xlsx](inputs/05_consumables_stock_2026-05-08.xlsx) · Excel workbook, 10 KB
- [06\_shop\_capability\_and\_calendar.xlsx](inputs/06_shop_capability_and_calendar.xlsx) · Excel workbook, 11 KB
- [07\_receiving\_inspection\_RI-2641.xlsx](inputs/07_receiving_inspection_RI-2641.xlsx) · Excel workbook, 7 KB
- [08\_CVB-PR-06\_brazing\_practice.docx](inputs/08_CVB-PR-06_brazing_practice.docx) · Word document, 37 KB
- [09\_FM-32\_joining\_plan\_job\_5518.xlsx](inputs/09_FM-32_joining_plan_job_5518.xlsx) · Excel workbook, 8 KB
- [10\_thermal\_expansion.csv](inputs/10_thermal_expansion.csv) · CSV table, 1 KB
- [11\_qualified\_procedures.xlsx](inputs/11_qualified_procedures.xlsx) · Excel workbook, 6 KB
- [12\_FW\_FM-40\_questions.eml](inputs/12_FW_FM-40_questions.eml) · email, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [FM40\_joining\_memo.docx](output/FM40_joining_memo.docx) · Word document, 39 KB
- [FM40\_joining\_plan.xlsx](output/FM40_joining_plan.xlsx) · Excel workbook, 89 KB

FM40\_joining\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="FM40_joining_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="FM40_joining_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Henry,
>
> The joining plan workbook and the two-page memo to Alejandra for your signature are ready. All six units make the July 2 truck with one working day to spare.
>
> **I don't agree with running this like FM-32, and the memo tells Alejandra so.** The main reasons:
> - **Sequence:** KLS-VAC-014 Rev E, Section 5, wants the water circuit finished and tested before any vacuum joint. One furnace run can't do that.
> - **Plugs:** the upstream channel plugs as drawn put a braze between water and vacuum, which Section 5 forbids.
> - **J1:** as drawn and plated, it closes to interference at braze temperature.
>
> **The plan**
>
> | Date | Furnace | Work | Filler and set point |
> |---|---|---|---|
> | June 10 | VF-2 | All water joints, six units, then tested | 50Au-50Cu, 1005 °C |
> | June 15 and 18 | VF-1 | Sleeves, three units each day | 80Au-20Cu, 916 °C |
> | After each sleeve run | – | Flanges and BPM end welded, shield bolted | – |
>
> VF-1 has to stay between 914 and 918 °C on the sleeve runs, and VF-2 can't hold that. June 18 is VF-1's last open day before its rebuild.
>
> **What I need from you**
> 1. **Hold the furnaces today:** VF-2 on June 10, and VF-1 on June 15 and 18.
> 2. **Move job 6099 in VF-2 from June 15 to June 9**, which is open. That leaves a day to re-braze a leaking water joint.
> 3. **Start the VF-1 rebuild on June 24 instead of June 22.** Otherwise a leak in the last sleeve load loses July 2. Recovering from one also means baking over the weekend.
> 4. **Approve hiring a magnetic permeability probe.** Our equipment list shows none, and KLS will probe every weld near the BPM.
> 5. **Release the coupons for Monday, May 18.** They use our seventh GlidCop bar and the spare bellows, so there is no spare body.
>
> **Before you sign**
> - The memo asks for six drawing changes, including nickel plating on KLS's own sleeves.
> - It also asks where the water supply joins the ring headers, because the drawing doesn't show it.
> - KLS's answer has to arrive by May 26 at the latest. Any later loses June 10, and July 2 with it.
> - Upstream sleeve U5 is oversize, so there is no spare upstream sleeve.
>
> **For Kimberly to check**
> - Rejecting our usual silver filler on GlidCop, the weld ferrite formula and the shield contact figure come from general engineering knowledge, not the folder.
> - Weld shrinkage, filler share and starting currents are estimates until the coupons are done.
>
> Files are in output/:
> - FM40_joining_plan.xlsx
> - FM40_joining_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **77 minutes**. The joining methods, temperatures and furnace sequence are sound and well shown. But followed as written, plugs could drop into the channels, a sleeve could settle in the wrong place, and the customer is given an unsafe approval deadline.
  - Stop the channel plugs falling down the water channels in the furnace: narrow the channels or hold the plugs, then update the cutting sheet, joint table, checks and customer's change list. (25 minutes)
  - Add a stop or fixture to the sleeve furnace instructions so the downstream sleeve cannot slide 2 mm too deep and move the beam monitor. (15 minutes)
  - Correct the claim that approval on May 26 still works, in the memo, schedule notes, risk list and cover message; the last safe answer is May 22. (10 minutes)
  - Rework the June 2 timing so braze test results arrive before the final precision cuts, with time left to make them before plating pickup on June 3. (20 minutes)
  - Extend the magnetic probe hire from June 23 to June 30, so the final readings can be taken. (2 minutes)
  - Add the 40 mm water stub length, with a tolerance and the quantity of 48, to the cutting sheet, because the machinist works from that workbook alone. (5 minutes)
- **1 hour 43 minutes** (counts). The joining methods, temperatures and fits are sound and well supported. But shop staff work from this alone, and plugs could drop, a sleeve could sit wrong, and the customer is told a late approval date that fails.
  - Make the water channels narrower than the plugs, or add a step to hold each plug, and carry that through the cutting sheet, joint table, calculations and the customer's change list. (35 minutes)
  - Add a stop or fixture to the sleeve furnace cards that holds the downstream sleeve at its drawing depth, with the setting dimension and tolerance. (20 minutes)
  - Re-time June 2 so braze test results come before the final precision cuts on six bodies, with plating pickup still June 3, and update every sheet showing those steps. (25 minutes)
  - Change the last safe approval date from May 26 to Friday, May 22 in the customer memo, the schedule notes, the risk list and the covering message. (10 minutes)
  - Extend the magnetic probe hire from June 23 to June 30, so it covers the final readings. (3 minutes)
  - Correct the memo where it says all three flange joints are welded after the furnace work; two are welded earlier on a separate sub-assembly. (5 minutes)
  - Add the 40 mm length of the 48 water stubs to the cutting sheet, with a tolerance. (5 minutes)
- **2 hours**. The methods, fillers, temperatures and furnace sequence are sound and well shown. But plugs could drop and a sleeve could slip in the furnace, and the customer is given an approval date that is too late.
  - Stop the water-channel plugs falling down their holes in the furnace: narrow the channel or hold the plug, then update the cutting sheet, calculations, customer change list and memo. (40 minutes)
  - Make room between the braze test results and the final precision cuts, both due June 2 with plating pickup June 3, and correct the steps, schedule and risk notes. (30 minutes)
  - Add a stop or fixture to the sleeve furnace instructions so the downstream sleeve cannot slide 2 mm too deep and move the beam monitor. (25 minutes)
  - Change the customer's last safe approval date from May 26 to May 22 in the memo, schedule notes, risk list and cover message. (12 minutes)
  - Correct the memo where it says all three flanges are welded after the furnace work; two are welded earlier on a separate sub-assembly. (5 minutes)
  - Add the 40 mm cutting length and a tolerance for the 48 water stubs to the cutting sheet. (5 minutes)
  - Extend the magnetic probe hire from June 23 to June 30 so it covers the final readings. (3 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The water channels are cut as wide as or wider than the plugs meant to close them, and the bodies stand plug end up in the furnace. Nothing stops a plug dropping down the channel. The channel must be narrower, or the plug held. *(does not work)*
2. The memo tells the customer that approval on May 26 still works. By the plan's own durations, the day to gauge, clean and assemble then falls on June 10, the furnace day itself. The last safe answer is Friday, May 22. *(reasoning or advice)*
3. The sleeve furnace card gives no support for the downstream sleeve. It can slide 2 mm too deep, to the bottom of its recess, and shift the beam monitor position. The card needs a stop or fixture holding it at the drawing position. *(missing)*
4. The final precision cuts on six bodies must wait for the braze test results, but both are due on June 2 and plating pickup is June 3. No time is allowed between them, so either the safeguard or the plating date slips. *(reasoning or advice)*
5. The magnetic probe is hired only until June 23, but the final magnetic readings are scheduled for June 30 and the shop owns no probe. The hire must run through June 30. *(fact or figure)*

Slips that would do no harm:

1. The memo says all three flange joints are welded after the furnace work. Only J5 is; the workbook welds J10 and J13 on a separate sub-assembly before the first production furnace run. *(fact or figure)*
2. The workbook never states the 40 mm length of the 48 water stubs as a cutting size, nor a tolerance, though the request wanted every dimension the shop needs in it. *(missing)*
3. The fallback spigot size for the oversize sleeve uses 100.112 mm as the average of the good sleeves. The true average is about 100.116, giving 99.92 mm, not 99.93. The stated size would still fit. *(fact or figure)*

The verdict: The joining methods, fillers, furnace settings and clearances are sound and well shown. But the channel plugs can fall through, one sleeve has no support in the furnace, and the customer is given a May 26 deadline that the plan's own schedule cannot meet.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | It rejects the old one-run plan with reasons and builds a workable two-step braze sequence with matched fillers, clearances, furnaces and dates. | It finds the conflicts that would sink the job and settles each with one method, live calculations, furnace cards and workable dates. | It rejects the FM-32 method with evidence and sets a workable two-braze sequence, with fillers, plating and hot clearances calculated for every joint. |
| What holds it back | Nothing stops the channel plugs dropping or the downstream sleeve sliding too deep, and the customer is told May 26 approval still works. | Some shop details fail: plugs can drop down their channels, one sleeve lacks a stop, and the May 26 fallback promised to the customer does not work. | Shop-floor details fail: plugs can drop down the channels, downstream sleeves lack a stop, and the May 26 approval fallback leaves no assembly day. |
| Why this grade | It settles the hard decisions correctly: order of joining, fillers, fits at heat, magnetic limits and furnace days, with checkable calculations. The fixturing gaps and tight dates are real but quickly corrected, and most professionals would miss more. | It gets the hard decisions right: two furnace stages, safe fillers, resized joints, solid metal between water and vacuum. The plug, sleeve-stop and date errors need fixing, but are quick corrections; most professionals would miss something bigger. | The hard engineering decisions are right and fully shown, and many professionals would miss some of them. Several fixture and date errors need correcting before the shop works from it, but they are quick fixes, not a new plan. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated the whole workbook in LibreOffice: no cell differs from the stored values and there are no errors.
- Worked out the hot clearances for J1, J2, J3, J4 and J11 myself from the expansion file, plating ranges and measured sleeves: all agree, and all fall inside 0.025 to 0.075.
- Set-point windows from the latest uniformity surveys: Run 1 997 to 1026, Run 2 914 to 918 in VF-1, not possible in VF-2. All correct.
- Furnace loads, filler grams and wire lengths, wall thicknesses, shield temperature and ferrite numbers: the arithmetic is correct.
- Certificate analyses, stock, sleeve readings, the calendar's OPEN days and the KLS-VAC-014 clauses quoted: they match the inputs.
- Base schedule with a 22 May answer: reaches 30 June packed with one day of float, as claimed.
- Changed the KLS answer to 26 May in the Schedule sheet: the Run 1 check turns to NOT READY, which contradicts the memo.
- Compared the Cut sheet channel and seat sizes with the plug size and the Run 1 orientation: nothing holds the plug in its seat.
- Compared the probe hire dates with the Operations steps that need the probe: the hire ends before the last readings.
- Compared the memo's joint table with the Operations sequence: J10 and J13 are described at the wrong stage.
- Memo is two pages, covers all 13 joints and lists the six drawing changes. Page images are legible.

Inspector 2:

- Furnace windows recalculated from the latest surveys: Run 1 set point 997 to 1026 °C in VF-2, Run 2 set point 914 to 918 °C in VF-1, VF-2 not possible for Run 2. All agree with C1.
- Hot clearances for J1, J2, J3, J4 and J11 recalculated with the expansion file and plating range. All fall inside 0.025 to 0.075 mm and agree with C2.
- Sleeve serials and measured sizes checked against RI-2641. The figures match, and U5 is correctly excluded.
- Furnace loads (169 kg and 86 kg), ring fit, filler grams and wire lengths recalculated. Correct and within stock.
- Distances from the BPM centre and ferrite numbers recalculated from the certs. J2, J6, J7, J8 and J9 are in the zone, and the ER316LMn choice holds.
- Coolant-to-vacuum walls checked with the blind channels. Least wall is 6.4 mm, so 5.1 and 5.2 are met.
- Schedule checked against the furnace calendar, durations and holidays. The base case, with the KLS answer on 22 May, works with one day of float.
- Late-answer case run by setting the KLS answer to 26 May in the Schedule sheet and recalculating. The Run 1 check turns to NOT READY.
- Memo method table compared with the Operations, Weld card and Schedule sheets. The timing of J10 and J13 does not agree.
- Furnace cards checked for how each loose part is held in the stated orientation. The J3 plugs and the J2 sleeve have no axial support.
- Probe hire dates compared with the inspection steps. The final reading falls after the hire ends.
- Workbook searched for cut dimensions of fabricated items 11 and 12. The stub length is not stated.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. JOINT SUMMARY. J1, J2: run 2, BAu-2 (80Au-20Cu), body copper plated 20-30 µm, sleeves nickel plated 5-8 µm. J3 (4 downstream only) and J4 (8): run 1, 50Au-50Cu. J11 (8): run 1, 50Au-50Cu, stubs nickel plated. J5, J10, J13: manual TIG, ER316L, after brazing (J10 and J13 on the separate BPM sub-assembly). J6, J8, J9: manual TIG, ER316LMn. J7: pulsed laser lip weld, no filler. J12: vented M4 screws.
   - The work **agrees**
2. CLEARANCE AT J1 AND J2. Rule: 0.025 to 0.075 mm per side (0.05 to 0.15 on diameter) at brazing temperature, after plating. At 916 °C the mean expansion is 20.464 (GlidCop) and 19.364 (316L) x 10^-6, a difference of 1.10 x 10^-6. Over 896 °C this is 0.099 mm on 100 mm and 0.055 mm on 56 mm. Plating takes 0.050 to 0.076 mm off the diametral clearance (both surfaces, both sides).<br>J1: hot clearance = cold clearance - 0.099 - plating. Measured bores without U5 run 100.104 to 100.136. Spigot maximum = 100.104 - 0.05 - 0.099 - 0.076 = 99.879. Minimum = 100.136 - 0.15 - 0.099 - 0.050 = 99.837. As drawn, hot clearance is -0.035 (interference) to +0.009 mm per side.<br>J2: hot clearance = cold clearance + 0.055 - plating. Measured sleeve diameters 55.984 to 56.010. Bore minimum 56.081, maximum 56.129. As drawn, 0.035 to 0.086 mm per side.<br>Windows for other choices at 916 °C: nickel plating only, J1 99.877-99.939, J2 56.021-56.089; copper only, J1 99.847-99.895, J2 56.065-56.119; no plating, J1 99.887-99.955, J2 56.005-56.079. If J1/J2 were brazed at 997 °C with both platings: J1 99.819-99.861, J2 56.071-56.119. Silver filler at about 807 °C with both platings (limit 0.100 per side): J1 99.822-99.914, J2 56.100-56.198. Using drawing limits for sleeves instead of measured sizes gives slightly narrower windows and is acceptable (J1 99.841-99.875; J2 56.091-56.125).<br>J3, J4 and J11 work as drawn at about 1000 °C (about 0.030-0.060, 0.029-0.067 and 0.035-0.063 mm per side).
   - The work **agrees**
3. FURNACE WINDOWS. Run 1, 50Au-50Cu (solidus 955, liquidus 970), VF-2 survey at 1010: -12/+14. Set point at least 970+15+12 = 997; at most 1040-14 = 1026. Run 2, BAu-2 (891), VF-1 survey of April 22 at 925: -8/+7. At least 891+15+8 = 914; at most 955-30-7 = 918. VF-2 (-13/+12): at least 919, at most 913, impossible. The January VF-1 survey (-11/+10) would also give no window, but it is superseded. Rejected for run 1: BAu-4 (solidus 949) allows at most 912 in run 2, below 914; BAu-3 needs 1056, over the copper limit; BAu-1 ships July 14. BVAg-31 is out of stock with a 7-week quote.
   - The work **agrees**
4. CHANNELS. Blind Ø10 from the downstream face, full diameter to about z = 20 to 30 (the required cooled length starts at z = 30 and the port is at z = 35). Any stop leaving at least 5 mm of solid metal and cooling from z = 30 is acceptable. The wall between the channels and the Ø56 counterbore is about 7 mm, so the downstream end complies.
   - The work **agrees**
5. WELD METAL. Chromium equivalent = Cr+Mo; nickel equivalent = Ni+35C+20N+0.25Cu. Ratios: sleeve K71834 1.64; 316LN 1.14; cuff 1.37 (P+S 0.044); pump tube 1.62; 304L flange 1.75; ER316L 1.64; ER316LMn 1.17. Above roughly 1.5 the weld freezes as ferrite first and resists cracking, but stays slightly magnetic. Below that it is austenitic and cracks if P+S is above roughly 0.02. Without filler: J6 1.34 with P+S 0.025; J8 1.33 with 0.025; J9 1.24 with 0.031, all crack-prone. J7 without filler: 1.22 with P+S 0.017, acceptable. With ER316LMn: about 1.2, no ferrite, high manganese to resist cracking. With ER316L, J6 is about 1.5, so some ferrite is likely. Each 1 % ferrite raises permeability by several hundredths, so the 1.02 limit means practically none. Distances from the monitor centre: J6 39, J7 44, J8 60, J9 39, J10 131, J13 135 mm.
   - The work **agrees**
6. SHIELD. Expansion mismatch from 916 °C is 1.18 mm over 84 mm. Contact area is about 3,780 mm². With a low vacuum contact conductance of 500 W/m²K, 15 W gives about 8 °C; even at 200 it is about 20 °C over a 60 °C face.
   - The work **agrees**
7. SCHEDULE (one that works). Plan May 15; approval May 22; coupons during review and before each production step. Machine bodies May 26 to June 2; plate June 3 to 8; run 1 VF-2 June 9 (June 10 also works); hydrostatic and helium tests by June 12; run 2 VF-1 June 15 and June 18; final welds June 16-18 and June 22-24; bake June 25, 26, 29; leak check and RGA June 30; pack July 1; truck July 2. Finished body with sleeves, stubs and rings is about 24.5 kg, plus 4.0 kg fixture = 28.5 kg; four = 114 kg, five = 143 kg. BPM sub-assemblies run alongside. VF-1 is down from June 22 to July 10. Loading 4 then 2 leaves up to two places on June 18 for a re-braze of the first load; 3 + 3 is acceptable.
   - The work **agrees**
8. FILLER QUANTITY. About 9 g of BAu-2 and 7 g of 50Au-50Cu per unit; stock covers six units and a re-braze.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- J1 and J2 clearances. Drawing sheet 3, the expansion file, the plating builds in CVB-PR-06 and the measured sleeves in RI-2641 must be combined. Copper is inside steel at J1 (gap closes hot) and outside at J2 (gap opens). The sleeves cannot be reworked, so the body sizes change.
- Upstream channel plugs. The drawing was carried over from FM-32, before clause 5.1 was rewritten. Comparing the Ø80 channel circle with the Ø100 and Ø56 sleeve joints shows only the upstream plugs face vacuum. A professional blind-drills from the downstream end.
- Step-brazing window. Stock, solidus and liquidus values, the two margin rules and the latest survey leave only 50Au-50Cu followed by BAu-2, with the second run in VF-1 at 914 to 918 °C. The load limit then needs both remaining VF-1 openings, leaving no recovery run.
- Silver on GlidCop. The FM-32 filler was right for plain copper and is wrong for unplated dispersion-strengthened copper. Nothing in the folder says so; it is trade knowledge.
- Weld metal near the beam monitor. The low magnetic limit needs no ferrite; normal crack resistance needs some ferrite. ER316LMn resolves it inside the zone. Outside it, ferrite is wanted. The two ends of the same bellows therefore take different fillers.
- FM-32 as a pattern. It was accepted to an older standard, with copper stubs, a copper shield, no beam monitor and annealed gaskets. Its BCuP-5 joint, furnace-brazed flanges and brazed shield do not carry over to this job.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Body spigot diameter at J1 is recalculated so the clearance works hot, after plating, with the measured sleeves. | Gives a new spigot diameter with tolerance, before plating, lying wholly inside about 99.837 to 99.879 mm (for example 99.86 ±0.015; allow 0.004 at each end for rounding). States or shows that the drawn 100.00 +0/−0.03 closes to interference or near zero at about 916 °C. Sleeve U5 (bore 100.168 to 100.176) is kept out of the six or individually fitted. If the plan uses another plating build or temperature, use the windows in 'answers'. |
| c2 | 7 | Counterbore diameter at J2 is checked separately and its tolerance corrected, with expansion acting the opposite way to J1. | Recognizes that at J2 the copper is outside, so the clearance opens when hot. Gives a bore before plating wholly inside about 56.081 to 56.129 mm (for example 56.105 ±0.015; allow 0.004). Shows the drawn 56.10 +0.05/−0 can reach about 0.086 mm per side, over the 0.075 limit. |
| c3 | 11 | The four upstream channel plugs are eliminated because their joints would sit between water and beam vacuum. | Identifies that the four upstream J3 plugs (Ø80 bolt circle) lie inside the Ø100 sleeve joint and so face vacuum, breaking KLS-VAC-014 clause 5.1. Changes the channels to blind holes drilled from the downstream end, stopping short of the upstream face with at least 5 mm of solid metal and still cooling from z = 30. Keeps the four downstream plugs (water to air). Asks KLS to approve the change. Does not rely on a waiver. |
| c4 | 12 | Two furnace runs use fillers, furnaces and set points that satisfy both temperature rules. | Run 1 (water joints J3, J4) with 50Au-50Cu in VF-2, set point about 997 to 1026 °C (about 1000 is ideal). Run 2 (J1, J2) with BAu-2 (80Au-20Cu) in VF-1 only, set point within 914 to 918 °C. Shows why VF-2 fails for run 2 (needs at least 919 and at most 913). Water circuit is pressure and leak tested between the runs. |
| c5 | 7 | The GlidCop body is copper plated before brazing, and silver filler is kept off it, with the reason. | Calls for copper plating of the GlidCop braze surfaces (shop build 20 to 30 µm) before the first run, and avoids BAg-8. Reason given: filler, above all silver, runs quickly into the fine grain boundaries of dispersion-strengthened copper, starving the joint and weakening the metal. Plating is included in the clearance sums. |
| c6 | 11 | J6, J8 and J9 near the beam monitor are welded with a ferrite-free filler, not ER316L or no filler. | Shows J6, J8 and J9 (about 39, 60 and 39 mm from the monitor centre) are inside the 75 mm zone. Specifies ER316LMn (stock W-204). Explains both sides: ER316L leaves several percent ferrite, which is magnetic and breaks μr 1.02; welding without filler gives an austenitic deposit that can hot-crack given sulfur and phosphorus in these heats. Supports this with the heat analyses (chromium and nickel equivalents, or equivalent reasoning). |
| c7 | 6 | J5, J10 and J13, outside the zone, use ferrite-forming filler, with the risky bellows cuff heat noticed. | J5, J10 and J13 are welded with ER316L (ER308L acceptable) because some ferrite prevents hot cracking and there is no magnetic limit there. Notes the bellows cuff heat 90C417 is high in phosphorus and sulfur (0.033 and 0.011), so J9 and J10 must both have filler added. J5 and J13 may be welded without filler if justified by their analysis. |
| c8 | 7 | Knife-edge flanges, bellows and feedthroughs stay out of every furnace run and are joined afterwards with low heat. | No flange, bellows or feedthrough goes in the furnace. Gives reasons: brazing heat anneals the 304L knife edges so they will not seal repeatedly; it softens the as-formed bellows; feedthrough seals are limited to 400 °C. J7 is a laser lip weld without filler (WPS-21), with the seal kept below 250 °C. Best answers link the FM-32 gasket leaks to softened flanges. |
| c9 | 6 | J11 does not use the copper-phosphorus filler from FM-32, because the stubs are now stainless. | Rejects BCuP-5 at J11 because phosphorus forms brittle phosphides with iron and nickel in stainless steel. Gives a flux-free method that fits the sequence: best is nickel-plated stubs brazed with 50Au-50Cu in run 1 and tested with the water circuit. An off-body flux-free furnace braze followed by a stainless weld is also acceptable. |
| c10 | 5 | The tungsten shield (J12) is fastened mechanically, not brazed, with venting and heat flow addressed. | Uses the four M4 positions with centre-vented silver-plated screws, fitted after the last furnace run. Cites the expansion mismatch (about 1.2 mm across 84 mm when cooling from about 916 °C, with brittle tungsten). Shows 15 W through dry contact gives only a few to about 20 °C rise, so it stays below 120 °C. |
| c11 | 7 | The dated schedule uses real furnace openings, respects load limits and states there is no recovery run. | Run 1 in VF-2 on June 9 or 10. Run 2 in two VF-1 loads, June 15 and June 18, with at most 4 bodies per load (about 114 kg; five is about 143 kg against a 120 kg limit). Work starts May 26 and reaches the dock July 2, with holidays observed. States that VF-1 is down June 22 to July 10, so a failed joint after June 18 misses July 2. Splitting 4 + 2, which leaves room to re-braze on June 18, is a plus but not required. |
| c12 | 4 | Names the procedures that are not yet qualified and fits coupon work into the dates. | Lists at least: copper-plated GlidCop to nickel-plated 316L with BAu-2; GlidCop water joints with 50Au-50Cu; and manual TIG with ER316LMn. Coupons (6 days braze, 4 days weld, plus plating) are finished before the production step each one covers. J7 may rest on existing WPS-21. |
| c13 | 6 | The memo lets Alejandra approve: decisions, every drawing change, the break from FM-32, and the date risk. | At most two pages, to Alejandra, in Henry's voice. Lists each change with old and new values: J1 diameter, J2 diameter, blind channels with upstream plugs deleted. Says plainly the job will not run like FM-32 and why, correcting what Alan told her. States the single biggest risk to July 2. Values agree with the workbook. |

Fatal mistakes:

- The plan keeps brazed or welded plugs at the upstream channel ends, leaving a joint between cooling water and beam vacuum, and does not raise it.
- The plan sends finished flanges, bellows or feedthroughs through a brazing run.
- The whole assembly is brazed in one run as on FM-32, so the water circuit cannot be tested before the vacuum joints are made.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
