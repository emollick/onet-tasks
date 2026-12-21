# Design the Dunmore Street storm drain network

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Water/Wastewater Engineers](../README.md) › demanding assignment for O\*NET task 16345

> **O\*NET task:** Design water runoff collection networks, water supply channels, or water supply system networks.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | The worker designs a complete street storm drain system, decides whether an old outfall pipe can stay, and hands over calculations, construction sheets and a memo. |
|:---|:---|
| Employer (invented) | Tuckaseegee Site & Utility Co., Charlotte, NC |
| To hand over | Excel calculation workbook, 22x34 plan and profile PDF set, and two-page Word memo |
| Time a person needs from scratch | **62 hours** (three estimates: 60, 62, 64) |
| Left for a person after the AI | **2 hours**, so 96.8% of a person's time is saved (three judges: 1 hour 30 minutes, 2 hours, 2 hours) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 28 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Eric Jacobs  
> **To:** Design group  
> **Date:** Monday, June 8, 2026  
> **Subject:** Dunmore Street storm drain, need the real design
>
> Morning,
>
> We got Dunmore Street. The Town of Kellam Mills picked us to design and build the new storm drain, and Adam's crew starts July 20. All we have so far is Andre's concept layout, which was only good enough to price from. I need the actual design, and I'd like you to take it start to finish.
>
> It's the whole system: the trunk along Dunmore, the Pruitt and Ellery branches, the church and mill stubs, and everything down to Coble Branch. Andre's layout is your starting point. The trunk line and low point stay put, but add, move or stretch inlets if you need to.
>
> The thing everyone keeps asking me is whether the old 36-inch from the low point to the creek can stay as it is. I'd love it if it could. Nobody wants to trench through Ms. Cruz's side yard, and Adam has priced the job without it. Give me a straight answer either way, and if it's no, design what goes in.
>
> Send me three things by Thursday morning:
>
> 1. An Excel calc workbook with working formulas: runoff, inlets and spread, pipe sizing, hydraulic grade line and the big storm check at the low point. Lisa Morrison at the Town will go through it line by line.
> 2. A plan and profile set as one PDF, 22x34, good enough for Adam to order pipe and boxes from. Include the pipe and structure schedules.
> 3. A Word memo to me, two pages at most. Start with the answer on the 36-inch, then what changed from Andre's concept and why, and anything still open that could hold up July 20. I'll be forwarding it to Lisa.
>
> Everything I have is in the folder: Town standards, survey, base drawing, Andre's areas and layout, the 1987 record sheets, the creek study, the camera report and a couple of emails. Lisa already said no variances, so it has to work within the standards.
>
> I'll review and seal it, so show me your reasoning where you had to make a call.
>
> Thanks,  
> Eric
>
> Eric Jacobs, PE  
> Design-Build Manager  
> Tuckaseegee Site & Utility Co., Charlotte, NC

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CCTV\_report\_36in\_outfall.pdf](inputs/CCTV_report_36in_outfall.pdf) · PDF, 4 KB
- [Coble\_Branch\_flood\_study\_extract.pdf](inputs/Coble_Branch_flood_study_extract.pdf) · PDF, 100 KB
- [Dunmore\_base.dxf](inputs/Dunmore_base.dxf) · CAD drawing (DXF), 195 KB
- [Dunmore\_concept\_layout.xlsx](inputs/Dunmore_concept_layout.xlsx) · Excel workbook, 9 KB
- [Dunmore\_drainage\_areas.xlsx](inputs/Dunmore_drainage_areas.xlsx) · Excel workbook, 10 KB
- [Dunmore\_survey\_points.csv](inputs/Dunmore_survey_points.csv) · CSV table, 22 KB
- [Dunmore\_survey\_report.docx](inputs/Dunmore_survey_report.docx) · Word document, 38 KB
- [Kellam\_Mills\_Storm\_Standards\_2024.pdf](inputs/Kellam_Mills_Storm_Standards_2024.pdf) · PDF, 8 KB
- [Record\_drawings\_1987\_sheets\_4\_and\_7.pdf](inputs/Record_drawings_1987_sheets_4_and_7.pdf) · PDF, 631 KB
- [email\_Cruz\_214\_Dunmore\_2026-05-30.eml](inputs/email_Cruz_214_Dunmore_2026-05-30.eml) · email, 1 KB
- [email\_Morrison\_Town\_2026-06-04.eml](inputs/email_Morrison_Town_2026-06-04.eml) · email, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Dunmore\_storm\_drain\_calcs.xlsx](output/Dunmore_storm_drain_calcs.xlsx) · Excel workbook, 255 KB
- [Dunmore\_storm\_drain\_memo.docx](output/Dunmore_storm_drain_memo.docx) · Word document, 39 KB
- [Dunmore\_storm\_drain\_plans.pdf](output/Dunmore_storm_drain_plans.pdf) · PDF, 92 KB

Dunmore\_storm\_drain\_plans.pdf (the first 1 of 8 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="Dunmore_storm_drain_plans.pdf, page 1" width="420"></a>

Dunmore\_storm\_drain\_memo.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Dunmore_storm_drain_memo.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Eric,
>
> The calcs, the plan set and the memo are done. I marked the plans as a review set, with the designed, checked and sealed lines blank for you.
>
> **The 36-inch can't do the job alone.** It can stay in service, but a new 30-inch has to go in beside it, down the easement through the side yard at 214 Dunmore.
>
> | Check at the low point | 36-inch alone | With the new 30-inch | Limit |
> |---|---|---|---|
> | Capacity, 10-year storm | 40.6 cfs (fails) | 65.6 cfs | 51.4 cfs needed |
> | 10-year water level in the system (HGL) | 642.48 (fails) | 640.66 | 642.00 |
> | 100-year water level | over 645 (fails) | 643.50 | 643.70 |
>
> If someone runs only the longest time of concentration, they get 39.7 cfs and the old pipe seems to pass. The shorter storm governs, and the calcs show both. With the 30-inch in, every Town standard I checked is met with no variance.
>
> **Before Adam orders**
> - **Hold items:** Sheet 2 marks every pipe and box OK or HOLD. The elliptical trunk pipe, boxes CB-5S, CB-6AS and CB-6S, and the headwall are on HOLD.
> - **What releases them:** We need a test hole on the 8-inch clay sewer and the old box E-1 opened up. Both elevations come from 1987 records. CB-6S and the headwall extension also need structural design.
> - **Price:** Adam's number needs redoing. It has to pick up about 307 ft of 30-inch in the easement, the headwall extension, elliptical pipe, three more inlets, two junction boxes and a 12-ft low point box. I kept this out of the memo because it goes to Lisa.
>
> **What I need from you**
> - **Creek permits:** Please settle with Lisa what the headwall work needs. Nothing in the file shows a permit, and this is the likeliest threat to July 20.
> - **Church and mill:** Get written permission to dig on both properties.
> - **Ms. Cruz:** Call her before the plans circulate. She asked for early notice.
>
> **What to check before you seal**
> - **Reference values:** I used the HEC-22 table for pairing storm and creek levels, and the elliptical pipe properties, from memory. Neither source was in the folder. If the Town doesn't accept the pairing, the 10-year still passes. The 100-year level rises to 644.06, which is below the 644.20 floor at 214 but short of the required half foot.
> - **The two added inlets at 17+95:** These are my softest call. The memo gives the reasoning.
> - **Open-item dates and names:** The ones in the memo are my suggestions, so change them as you like.
>
> Files are in /work/output:
> - Dunmore_storm_drain_calcs.xlsx
> - Dunmore_storm_drain_plans.pdf
> - Dunmore_storm_drain_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 30 minutes**. The main answer, pipe sizes and drawings are sound and thorough. But the order list clears a pipe whose levels are unconfirmed, one flood note contradicts the calculations, and the creek wall drawing omits an obstruction.
  - Mark the new 30-inch outfall pipe and the two stub junction boxes HOLD until site checks are done, and correct the ordering notes and the memo sentence to match. (20 minutes)
  - Show on the headwall drawing that the existing angled wing wall in front of the new pipe's outlet comes out, and what replaces it. (45 minutes)
  - Correct the park inlet note and the workbook's 'OK': in a 100-year storm, water there can rise above the Pruitt Lane gutter and spill onto the street. (25 minutes)
- **2 hours** (counts). The main answer and design are sound: the old pipe needs a second one beside it. But the plans clear that pipe for ordering too early, omit a wall blocking its outlet, and wrongly say park water stays off the street.
  - Change the new 30-inch outfall pipe from OK to HOLD until its levels and sewer crossing are checked, likewise the two stub junction boxes, and correct the plan notes and memo. (30 minutes)
  - Show the existing angled creek wall on the headwall drawing, and say how much to remove and what replaces it in front of the new pipe. (60 minutes)
  - Correct the plan note and workbook check claiming 100-year park water stays off Pruitt Lane, and point to the existing calculation showing the low point copes with the overflow. (30 minutes)
- **2 hours**. The main answer, pipe sizes and layout are sound and well explained. But the crew orders and builds from these plans, and three places would mislead them or the Town's reviewer. Each can be fixed without redesigning the system.
  - Show on the creek headwall detail that the old angled side wall in front of the new pipe is removed, and what replaces it. (60 minutes)
  - Change the new 30-inch outfall pipe and the two stub junction boxes from OK to HOLD, and correct the matching order notes on the plans and in the memo. (25 minutes)
  - Correct the plan note and workbook check claiming 100-year park water stays off Pruitt Lane; show the higher level and where the overflow goes. (35 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The new 307 ft, 30-inch outfall pipe is marked OK to order. Its upstream level comes from unverified 1987 records, and its sewer crossing still needs a test hole. It should be on HOLD. Two junction boxes marked OK also await depth checks. *(reasoning or advice)*
2. The plans say 100-year ponding at the park inlet stays below the Pruitt Lane gutter (654.16). The workbook's own water level there, with the pipe backed up, is 654.36. Park water could spill onto the street, so the note and the 'OK' are wrong. *(fact or figure)*
3. The creek headwall detail ignores the existing angled wing wall, which stands right in front of the new pipe's outlet. The plans never say to remove it or what replaces it, so the crew and the structural designer lack a needed instruction. *(missing)*

Slips that would do no harm:

1. The memo gives 43.2 cfs as the 10-year flow with no park runoff. That uses the same longest-time shortcut the memo warns against; the true peak is about 45 cfs. The old pipe is still too small either way. *(fact or figure)*

The verdict: The design correctly shows the old 36-inch pipe is too small and adds a workable 30-inch beside it, with sound calculations. Before use, fix the early go-ahead to order that pipe, a wrong ponding claim at the park inlet, and an incomplete headwall detail.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It catches that the shorter, heavier storm overloads the old 36-inch pipe, then designs a compliant second pipe with fully traceable calculations. | It catches that a shorter, heavier storm overloads the old 36-inch, then designs a parallel 30-inch that fits cover, clearance, easement and flood limits. | It catches that the shorter, heavier storm overloads the old 36-inch pipe, then designs a parallel pipe that fits the easement, cover and sewer clearances. |
| What holds it back | The new outfall pipe is cleared for ordering before its record-based levels are field checked, and the headwall detail ignores the existing wing wall. | The new 30-inch outfall is marked OK to order before its record-based level and sewer crossing are checked, and the headwall detail ignores the existing wing wall. | The order list clears the new 30-inch outfall pipe before its record elevations and sewer crossing are checked, and the headwall detail ignores the existing wing wall. |
| Why this grade | It answers the main question correctly where a quick check would mislead, and delivers a complete, checkable design within the Town's rules. The ordering flag, park ponding note and wing wall need correcting before sealing, but not redesign. | It answers the main question correctly where a routine check would mislead, and backs it with live calculations and buildable plans. The ordering flag, park ponding note and wing wall need fixing, but Eric's review can correct them quickly. | It answers the main question correctly, with a complete design, traceable calculations and candid open items. The order flags, park ponding note and headwall detail need fixing before sealing, but most engineers would leave more to correct. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Converted the 1987 sheets using the six common points: the shift is 0.82 ft. E-1 invert 635.00 and the sewer inverts are correct.
- Interpolated the creek level at RS 41+65: 639.00, 639.57, 640.10 and 641.20 all match.
- Reworked Tc, CA and the partial-area 10-year peak: 51.4 cfs at the outfall and 39.7 cfs at the longest Tc, both confirmed.
- Reworked the 36-inch alone: capacity 40.6 cfs and 10-year HGL 642.48, so it fails as stated. The pair carries 65.6 cfs.
- Checked spread, bypass and interception at the inlets against HEC-22: worst spread is 7.8 ft, confirmed.
- Checked the sewer, water, gas and interceptor clearances, pipe cover and easement fit: all agree with the survey and records.
- Recalculated the workbook in LibreOffice: no errors, and no stored value differs from its formula.
- Compared the plan schedules, quantities, coordinates and profiles with the workbook: they agree apart from rounding.
- Viewed all eight plan sheets: 22x34, plan over profile, scales correct, readable.
- Compared the 100-year HGL at each structure with the text on the plans: DI-8 does not agree.
- Compared the ORDER column with the hold points: pipe 23B, JB-C and JB-M do not agree.

Inspector 2:

- Recomputed areas, CA (11.79 ac), Tc, rainfall interpolation and the partial-area peak at the outfall: 51.4 cfs (10-yr), 56.4 (25-yr), 62.9 (100-yr), all match. Longest-Tc-only flow of 39.7 cfs also matches.
- Recalculated the whole workbook in LibreOffice: no cell values changed and there were no errors.
- Checked pipe capacities, slopes, velocities, 10-yr and 100-yr HGL, K values and tailwater interpolation (639.00 / 639.57 / 641.20): correct.
- Checked the HEC-22 spread and interception formulas, the bypass routing and the low point spread: correct, worst spread 7.8 ft.
- Checked the 0.82 ft datum shift, the 8-in sewer bottom at 17+61 (639.50), all utility clearances, cover, and easement and house distances from survey coordinates: correct.
- Compared plan schedules with the calcs, summed quantities and inlet counts, and checked net pipe lengths against box sizes: they agree.
- Viewed all 8 plan sheets: scales, stationing and profiles are right. The headwall detail conflicts with the base drawing.
- Tested the order/HOLD column against the hold points: pipe 23B is released although its upper invert is unverified.
- Compared the DI-8 100-year ponding note with the workbook's own 100-year HGL: they conflict.
- Recomputed the 10-yr peak without the park: about 45.0 cfs, not 43.2.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. ELEVATIONS are NAVD 88. 'Top' means outside top of pipe. AREAS: total 26.23 ac, sum of C x A = 11.79. Park 14.33 ac, CA 3.42, time 31.9 min. Mill 2.80 ac, CA 2.50, time 5 min. Church 1.07 ac, CA 0.83, time 12.4 min. CA by street inlet: 1N .40, 1S .39, 2N .36, 2S .42, 4N .26, 4S .30, 5N .27, 5S .42, 6N .31, 6S .35, 10N .25, 10S .28, 7E .30, 7W .29, 9E .24, 9W .21. 10-YEAR FLOWS (cfs, correct / longest-time method): 1S-2S 4.5/4.5; 2S-JB3 8.8/8.7; DI8-7E 11.6/11.6; 7E-JB3 13.2/13.2; JB3-4S 18.3/18.3; 4S-5S 25.1/22.7; mill stub 18.0/18.0; 9E-5S 19.4/17.1; 5S-6S 44.6/34.3; 10S-6S 2.9/2.9; outfall 50.2/37.8. Built-up area only, without the park: 42.3 at the outfall. 25-year outfall 55.1/42.7; 100-year 61.4/49.4. Partial-area method: at time t, each area contributes CA x min(1, t/its own time); the worst t at the outfall is about 11.9 min. Straight-line intensity interpolation raises flows about 1%. Allow 5% for travel time choices. OLD 36-INCH: 310 ft, 635.00 to 633.85, 0.37%, n 0.013, full capacity 40.6 cfs. Added to it: 18-inch 6.4 (total 47, not enough), 24-inch 13.8 (54), 30-inch 24.9 (65). One 34x53 elliptical carries about 64. LEVEL AT CB-6S, 10-year with 5-year creek 639.0, exit loss 1.0 and structure loss 1.0: old pipe alone 642.35 (limit 642.0, fails); 36 plus 24-inch 640.8; 36 plus 30-inch 640.2; two 36-inch 639.8; 34x53 640.5. 100-year with 25-year creek 640.1: alone 645.1; 36+24 642.7; 36+30 641.9; two 36 641.3; 34x53 642.3. 25-year with 100-year creek 641.2: alone 645.2; 36+24 643.3; 36+30 642.7; two 36 642.2; 34x53 643.0. Limit 643.7. With both at 100-year, 36+24 reaches 643.8 and 36+30 643.0, a good reason to prefer 30-inch or larger. Using the low flows the old pipe alone seems to pass every check, which is why the flow error matters. TRUNK AT 8-INCH SEWER: crossing is at about 17+61, 89 ft west of CB-6S. Sewer invert 640.39 on the old datum, 639.57 on the new; outside bottom 639.50; highest storm pipe top 638.50. At 0.50% from 635.00: 36-inch top 638.78 (fails); 29x45 elliptical, 4.5-inch wall, top 638.24 (passes, 48 cfs); twin 30-inch 638.24 (passes). One 30-inch needs about 1.2% for 45 cfs and reaches about 638.85 (fails). One 24x38 elliptical at about 1.15% reaches 638.35 and is acceptable. OUTFALL AT 12-INCH SEWER: 269 ft from CB-6S. Sewer invert 631.38, top 632.45. Old pipe bottom 633.67, clearance 1.22. Ground 639.50. New 30-inch at the same grade: bottom about 633.71, top 636.79. A new 30-inch centred about 6.4 ft or more east of the old pipe keeps 3 ft clear and stays in the easement with a shored trench. REFERENCE SIZES that work: 15-inch laterals; 1S-2S 15; 2S-JB3 24; DI8-7E and 7E-JB3 24 (7E invert 639.85, JB3 639.05); JB3-4S 24 (638.95 to 637.55); 4S-5S 30 (637.00 to 636.10); 5S-6S 29x45 HE (635.95 to 635.00); mill stub 24 from 640.90; 9E-5S 24 at about 1.25%; 10S-6S 18 or 15; outfall old 36 plus new 30. Larger or smaller sizes are fine if they meet the rules. SPREAD at 4.0 in/hr: flow allowed at 8 ft is 2.27 cfs at 3.0%, 1.90 at 2.1%, 1.38 at 1.1%, 1.50 at 1.3%, 1.86 at 2.0%. With 4-ft openings and the 2-inch depression: 2N 2.36 cfs/8.7 ft, 2S 2.57/9.0, 4N 3.62/11.5, 4S 2.81/10.5, 5N 3.43/11.3, 5S 4.08/12.0. Leaving out the depression makes spreads larger but fails the same inlets. With 8 and 12-ft openings upstream everything passes except 5S, which still gets 1.7 to 1.8 cfs (about 8.7 ft). One extra inlet on the south side between 4S and 5S, or on Ellery or the curb return if it takes enough of area 5S, fixes it. LOW POINT INLETS: water there at the 643.7 limit is 0.7 ft deep. With half the opening blocked an 8-ft inlet takes about 10 cfs and a 12-ft about 13, so two of 8 ft or longer handle the roughly 14 cfs that can arrive on the surface. ACCEPTABLE ALTERNATIVES: full replacement with one 34x53 elliptical or two smaller pipes that meet the clearances and easement; lowering the mound inside the easement as extra protection, but it does not replace the second pipe because the 10-year rule still fails. For the creek permits, a floodplain development permit, no-rise review, Corps nationwide permit for outfall work (NWP 7) or a similar statement all count.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Partial-area peak. Dunmore\_drainage\_areas.xlsx gives the park a travel time of about 32 minutes; everything else is 5 to 13. The normal rule (longest time, all areas) makes flow at the outfall 38 cfs, which the old 36-inch pipe (40.6 cfs) can carry. HEC-22, which the standards adopt where silent, says to check the shorter time. That gives about 50 cfs and reverses the answer to the boss's main question. Nothing in the files points this out.
- Two elevation systems. The 1987 sheets use the 1929 datum and the survey uses NAVD 88. The benchmark is gone, so the 0.82 ft shift must be found by comparing the same points in both. MH-12 was raised later and gives a false 0.60. Mixing the datums (635.82 at the box with 633.85 at the creek) makes the old pipe look steeper and good for about 53 cfs. Leaving the sewer unconverted makes a 36-inch trunk seem to clear.
- Trunk boxed in. The trunk must go under the 8-inch sewer but cannot enter the low point box below the old pipe's invert. The space is too small for 36-inch round pipe once wall thickness (4 inches) is added. An elliptical pipe or twin pipes solve it. It needs the record sheet, survey, standards and knowledge of pipe wall thickness together.
- Outfall boxed in. The 12-inch sewer below and 2 ft of cover above leave about 4.05 ft. The obvious upgrade to 42 or 48-inch round does not fit, and the Town and Sewer District allow no variances, sewer changes or extra easement. A second pipe beside the old one, or a 34x53 elliptical pipe, does fit.
- No way out at the low point. The point file shows a mound top at 644.9 or higher behind the houses; the survey report puts the floor at 214 at 644.2. The 100-year storm therefore must go through the pipes, and the limit is 643.7.
- Spread and bypass. Andre's 4-ft inlets look acceptable one at a time except CB-5S, but bypass builds up along the street. CB-5S exceeds the limit even with no bypass, so longer openings alone cannot fix it.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Peak flow at the low point uses the short-duration storm, not the park's long travel time. | 10-year flow in the outfall (CB-6S to creek) is about 50 cfs (accept 47 to 54) and in the trunk CB-5S to CB-6S about 45 cfs (accept 42 to 48). The work shows or says that the usual longest-time calculation gives a smaller and unsafe answer (about 38 and 34 cfs), because the 14.3-acre park takes about 32 minutes to drain and the built-up areas about 12. HEC-22 partial-area method, checking several durations, or a hydrograph method all count. |
| c2 | 11 | Answers the boss's question correctly: the old 36-inch pipe cannot serve alone. | States plainly that the 36-inch cannot stay as the only outfall, with numbers: full capacity about 40.6 cfs (slope 0.37%, inverts 635.00 to 633.85) against about 50 cfs. Keeps it with a new pipe beside it, or replaces it with one that fits, and compares the two choices for yard impact. Keeping it beside a new pipe uses its sound condition in the camera report. |
| c3 | 8 | The new outfall pipe has enough capacity and fits between ground and the 12-inch sewer. | About 40 ft from the creek the outside of the pipe must lie between about 633.45 (1 ft above the sewer top, 632.45) and 637.5 (2 ft below ground, 639.50), a gap near 4.05 ft. The design fits and shows both clearances using outside dimensions. Works: 24-inch or larger round pipe (up to 36) beside the old one, or one 34x53 elliptical pipe. A single 42-inch (4.25 ft outside), 48-inch or 38x60 elliptical does not fit. The new pipe is at least 3 ft clear of the old and inside the 20-ft easement. |
| c4 | 10 | The trunk pipe passes under the 8-inch clay sewer near station 17+60 with 1.0 ft clear. | Finds that the outside top of the trunk can be no higher than about 638.50 there, while it can enter the low point box no lower than about 635.0. Rejects 36-inch round (top about 638.78) and uses a lower shape with at least 45 cfs capacity, such as 29x45 elliptical at 0.50% (top about 638.24, 48 cfs), twin 24-inch at about 1%, or twin 30-inch. Clearance is shown on the profile. |
| c5 | 7 | 1987 elevations are lowered about 0.82 ft to match the new survey before use. | Works out the shift by comparing points in both sources (E-1 rim 643.89 and 643.07, headwall top 640.02 and 639.20, pipe invert 634.67 and 633.85) and uses about 635.00 for the old pipe at the box, 639.57 for the 8-inch sewer invert at the trunk and 631.38 for the 12-inch at the outfall, each within 0.05. Does not use MH-12's rim, which was raised and gives 0.60. |
| c6 | 10 | The 100-year check protects the house at 214 Dunmore with no overland escape route. | Sets the highest allowed water at 643.7 (floor 644.2 less 0.5). Finds that ground behind the house rises to about 644.9, so no water can leave overland before the house floods and the pipes must carry all of it, about 61 cfs (accept 57 to 66). Shows the water level at CB-6S below 643.7 with the new outfall (about 641.9 with 36 plus 30-inch; 642.7 with 36 plus 24-inch) and that the old pipe alone fails (about 645). |
| c7 | 6 | Creek levels are read at the outfall and sensibly paired with the street storm. | Interpolates to River Station 41+65: 5-year 639.0, 10-year 639.6, 25-year 640.1, 100-year 641.2. Explains that a 3.9 square mile creek and a 26-acre street system (about 95 to 1) rarely peak together. Uses the HEC-22 pairs: 10-year street with 5-year creek and the reverse; 100-year street with 25-year creek and the reverse; uses the worse result. |
| c8 | 9 | Street spread is checked inlet by inlet with bypass flow, and failing inlets are corrected. | At 4.0 in/hr, with bypass, finds that Andre's 4-ft inlets exceed 8 ft at CB-2N, 2S, 4N, 4S, 5N, 5S and the low point (roughly 9, 9, 11.5, 10.5, 11 and 12 ft on grade). Sees that CB-5S fails from its own area alone (1.68 cfs against about 1.38 allowed), so a longer opening there does not help: an inlet must be added upstream of it or its flow split. The final layout shows every spread at or under 8 ft. |
| c9 | 6 | The water level line is carried from the creek up through every structure with losses. | 10-year levels are given at every box on the trunk, branches and laterals, starting from creek level, with exit, friction and structure losses. All are at least 1.0 ft below gutter or lid. With 36 plus 30-inch outfall and 29x45 trunk expect about 640.2 at CB-6S (limit 642.0), 641.6 at CB-5S (limit 643.6) and 642.4 at CB-4S (limit 644.8); other designs may differ by about 0.7 ft. |
| c10 | 6 | Every other pipe is large enough, deep enough and never shrinks going downstream. | All about 20 runs are sized with capacity above 10-year flow, 0.50% or steeper, at least 15 inches and 2.0 ft of cover to outside top. No pipe is smaller than the one feeding it. Pipe tops, not bottoms, are roughly lined up where sizes change. The Pruitt branch passes under the water main (outside top no higher than about 641.80) and the Ellery branch under the gas main (about 640.52). The mill stub pipe carries about 18 cfs. |
| c11 | 6 | The plan and profile sheets could be used to order materials and build. | To-scale 22x34 sheets cover the trunk, Pruitt, Ellery and the outfall. Plan sits over profile at 1 inch = 30 ft or larger. Profiles show ground, pipe outlines, inverts, sizes, slopes, sewer, water and gas crossings with clearances, and the water level line. Text is readable and nothing overlaps. Schedules list class, lengths, station and offset, top and all inverts. |
| c12 | 4 | Workbook, drawings, schedules and memo all give the same design, and formulas are live. | Check six items (size and inverts of CB-5S to CB-6S, the new outfall, the Pruitt pipe at the water main, the added inlet, CB-6S opening, outfall flow). All agree everywhere. Changing a runoff coefficient or a pipe size in the workbook changes later results. |
| c13 | 5 | The memo names the real threats to the July 20 start. | The memo says that work at the creek headwall needs outside approvals: a local floodplain permit with a no-rise finding if in the floodway, and federal and state stream permits (Corps Section 404 and NC 401). It also asks for the old clay sewer to be exposed and its level confirmed before pipe is ordered, because the margin is only about 0.26 ft beyond the required 1 ft with the elliptical pipe. It gives an owner or next step for each. |

Fatal mistakes:

- Tells the boss the old 36-inch pipe can stay as the only outfall.
- Specifies a trunk or outfall pipe that would hit either sanitary sewer.
- Hands over no usable plan and profile sheets, or sheets for only a sample of the system.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
