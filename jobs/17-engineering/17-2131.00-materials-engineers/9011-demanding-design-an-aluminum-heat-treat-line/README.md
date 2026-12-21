# Design an aluminum heat treat line

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Materials Engineers](../README.md) › demanding assignment for O\*NET task 9011

> **O\*NET task:** Design processing plants and equipment.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Size and lay out a furnace, quench and aging line for an existing plant bay, with a report, a live workbook and a scaled drawing. |
|:---|:---|
| Employer (invented) | Corbin & Thale Mountain Equipment, Denver, CO |
| To hand over | Word design report with vendor data sheet, Excel sizing workbook, and 11 x 17 PDF layout drawing |
| Time a person needs from scratch | **76 hours** (three estimates: 64, 76, 80) |
| Left for a person after the AI | **2 hours 45 minutes**, so 96.4% of a person's time is saved (three judges: 2 hours 45 minutes, 2 hours 45 minutes, 3 hours) |
| Mistakes that matter | **4** |
| The AI worked for | 22 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Marilyn Romero, VP Operations  
> **To:** Walter Abebe, Materials Engineering  
> **Cc:** Gregory Turner, Chidi Arnold, Mary Morales, Hassan Olson  
> **Date:** Wednesday, June 10, 2026  
> **Subject:** Notes from Tuesday, heat treat in Bay C (Walter, you have the action item!)
>
> Hi all,
>
> Typing these up before I lose them. Good meeting, even if we spent ten minutes on the parking lot.
>
> - We want aluminum heat treat in our own building. The trucks back and forth are killing us, and Mary's frames come back bent.
> - It goes in Plant 2, Bay C. What I told the board is all of the 2028 volume in house, two shifts, no new transformer.
> - Hassan has the 2028 forecast out. Chidi's spec (MPS-214) is current as of March.
> - Baumgart did the trial on our parts and sent their size range. Andre is nice, and quick to answer.
> - Gregory is sending Walter the limits on the bay, plus the soils letter. Mary timed the alignment benches.
> - Somebody please return the projector to Plant 1.
>
> **Action: Walter. Design the heat treat line for Bay C.** That means the solution furnace, quench, age ovens, and whatever has to go around them. I need one design we can build, not a menu. Please send me, by Wednesday, June 24:
>
> 1. **A design report in Word, 8 pages at most.** The first page is for me and the capital committee, who meet July 14: what we are buying, what it will do, and how it squares with what I told the board. The rest is for Gregory and Chidi, so show how you got to the sizes. Finish with the furnace and quench data sheet Andre will quote from. He builds what the sheet says, so it has to be complete.
> 2. **The sizing workbook in Excel**, with live formulas, so Hassan can change the forecast and see what happens.
> 3. **A layout drawing in PDF, 11 x 17, to scale.** Plan of the bay with everything in it, and a section through the furnace sitting over the quench tank. Dimensions on it, please. Gregory is going to mark up the floor from this.
>
> We are not doing costs this round, Andre's prices come after he has the sheet.
>
> Thank you, Walter, I know it's a lot!
>
> Marilyn

Files that came with it ([all of them as text](inputs-as-text.md)):

- [A-203\_Bay\_C\_existing.dxf](inputs/A-203_Bay_C_existing.dxf) · CAD drawing (DXF), 55 KB
- [A-203\_Bay\_C\_existing.pdf](inputs/A-203_Bay_C_existing.pdf) · PDF, 110 KB
- [Baumgart\_proposal\_B26-0447.pdf](inputs/Baumgart_proposal_B26-0447.pdf) · PDF, 7 KB
- [Baumgart\_trial\_T2611.csv](inputs/Baumgart_trial_T2611.csv) · CSV table, 10 KB
- [HT\_forecast\_2028.xlsx](inputs/HT_forecast_2028.xlsx) · Excel workbook, 11 KB
- [MPS-214\_F\_Aluminum\_heat\_treat.pdf](inputs/MPS-214_F_Aluminum_heat_treat.pdf) · PDF, 5 KB
- [Morales\_frame\_alignment.txt](inputs/Morales_frame_alignment.txt) · text, 1 KB
- [Pierce\_geotech\_letter\_26-118.pdf](inputs/Pierce_geotech_letter_26-118.pdf) · PDF, 4 KB
- [Plant2\_demand\_history.csv](inputs/Plant2_demand_history.csv) · CSV table, 1 KB
- [Turner\_Bay\_C\_limits.eml](inputs/Turner_Bay_C_limits.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Bay\_C\_heat\_treat\_design\_report.docx](output/Bay_C_heat_treat_design_report.docx) · Word document, 226 KB
- [Bay\_C\_heat\_treat\_layout.pdf](output/Bay_C_heat_treat_layout.pdf) · PDF, 58 KB
- [Bay\_C\_sizing\_workbook.xlsx](output/Bay_C_sizing_workbook.xlsx) · Excel workbook, 91 KB

Bay\_C\_heat\_treat\_layout.pdf (the first 1 of 2 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="Bay_C_heat_treat_layout.pdf, page 1" width="420"></a>

Bay\_C\_heat\_treat\_design\_report.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Bay_C_heat_treat_design_report.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Marilyn, the design report (7 pages), sizing workbook and layout drawing for Bay C are done. One line fits the bay, and it can treat the whole 2028 forecast except one bike frame.
>
> **Against what you told the board**
> - **All volume in house: all but the new Harrier SL** (1,150 frames, 9% of frames). Its tube is so thin it must be in the quench within 7 seconds, and the furnace takes 7.3. It stays outside unless the thin section goes from 0.7 to at least 0.9 mm, which I recommend.
> - **Two shifts: yes, but March is full**, at 66.6 of 68 planned furnace hours a week. About 2% growth, or adding the SL, uses up the rest.
> - **No new transformer: yes**, at 1,424 of 1,500 kVA. That works only with gas age ovens. It includes my 15 kW allowance for motors Baumgart didn't list.
>
> **What we are buying**
> - One electric Baumgart DB-60120 furnace over two quench tanks, with four gas age ovens.
> - A pit dug 5 ft deep, which stays above the groundwater.
> - Two more alignment benches for Mary. With today's two, a full load of frames takes 139 minutes to align, and the limit is 120.
>
> Andre suggested the smaller DB-4896. It would need about 101 hours a week in March.
>
> **Before the data sheet goes to Andre**
> 1. **Chidi:** please check the quench time limits against his copy of AMS 2770. It wasn't in the files, so I used the values I know. The SL result and the limit on thin tube loads depend on them.
> 2. **Gregory:** please confirm five things:
>    - the supply is 480 V
>    - the furnace can sit hot and empty overnight
>    - the cooler spot outdoors is clear of Bay B
>    - where the compressor room door opens
>    - a structural engineer will design the pit before anyone digs
>
> **When Andre quotes**, he must guarantee the heat-up times at Denver's altitude. I lengthened his lab times by 21% for our thinner air. If the real times run more than about 4% over mine, March does not fit.
>
> **For Hassan:** change quantities on the Forecast sheet, and the Summary sheet shows what still fits. The March week sheet keeps its typed load order.
>
> Files are in /work/output:
> - Bay_C_heat_treat_design_report.docx
> - Bay_C_sizing_workbook.xlsx
> - Bay_C_heat_treat_layout.pdf (two sheets; print at 100% on 11 x 17)

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours 45 minutes**. The furnace choice, pit, power and oven sizing are sound and well explained. But the floor plan lacks a way to move heavy racks, the builder's sheet misses one requirement, and the workbook can silently drop new products.
  - Decide how loaded racks weighing up to 2,160 lb get moved, then show the cart, its routes and a guard rail opening on the drawing and equipment list. (1 hour 30 minutes)
  - Tell the furnace builder in the data sheet that the furnace must stay hot, empty and unattended overnight, with the safety cut-outs and alarms that needs. (15 minutes)
  - Make the workbook read wall thickness for newly added tubes and frames, and show a warning when any product is left out of the furnace hours. (25 minutes)
  - Add the missing crank and thin-tube loads to the sample March week, then correct the report's load count, hours and spare time to about 7%. (35 minutes)
- **2 hours 45 minutes** (counts). The furnace choice, pit, power and quench sizing are sound and well explained. But the floor plan gives no way to move heavy racks, the builder's sheet misses one key requirement, and the workbook can silently drop new products.
  - Choose how loaded racks of up to 2,160 lb get moved, then show the equipment, its route and an opening in the guard rail on the drawing and equipment lists. (1 hour 40 minutes)
  - Tell the furnace builder in the data sheet that the solution furnace must stay hot, empty and unattended overnight, with suitable safety cut-outs. (10 minutes)
  - Make the workbook read wall thickness for newly added tubes and frames, and have the summary warn when any product is left out of the hours. (25 minutes)
  - Add the missing crank and thin-tube loads to the sample March week, then correct the report's load count, hours and spare time. (30 minutes)
- **3 hours**. The furnace choice, pit, power and quench sizing hold up and the board's questions are answered plainly. But heavy racks have no way to move, the builder's sheet misses a key requirement, and new products can vanish from the totals.
  - Decide how loaded racks of up to 2,160 lb move between build area, furnace, rinse stand and ovens, then add that equipment, its route and guard rail opening to drawing, report and data sheet. (1 hour 50 minutes)
  - Make the workbook work out tube thickness from the wall size Hassan types, and show a warning when a new product is left out of the furnace hours. (25 minutes)
  - Redo the sample March week with enough crank and thin-tube loads, recheck oven and shift times, and correct the report to about 74 of 80 hours. (35 minutes)
  - Tell the furnace builder on the data sheet that the furnace must stay hot, empty and unattended overnight, with suitable safety cut-outs, subject to the insurer's agreement. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The workbook says a new product sorts itself from its wall thickness, but the thickness columns it uses are typed by hand. A new tube entered as instructed is left out of the furnace hours, and the summary still says OK. *(does not work)*
2. The layout shows no way to move loaded racks weighing up to 2,160 lb. The crane falls about 7 ft short of the load station, a guard rail blocks it from the aisle, and no cart or truck is listed. *(missing)*
3. The report says its sample March week rounds every part load up and leaves 10% spare. Crank and thin-tube loads were rounded down, so some parts are left out. Done properly it takes about 74 of 80 hours, leaving about 7%. *(fact or figure)*
4. The data sheet never tells the furnace builder that the solution furnace must stay hot, empty and unattended overnight. The March schedule depends on it, and the builder makes only what the sheet says. The age ovens do have such an entry. *(missing)*

The verdict: The furnace, pit, power and quench sizing is sound, and it is candid about the one frame that cannot be treated. But the workbook can silently ignore new products, the layout shows no way to move loaded racks, and the builder's sheet omits overnight hot holding.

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
| What it does best | It finds the constraints that decide the design: coldest-part heat-up, thin mountain air, summer groundwater, the seven-second quench limit and the transformer rule. | It sizes the furnace on the coldest part, thin Denver air and the March peak, and openly overrules the vendor's undersized suggestion. | It sizes the furnace from the peak month, coldest-part heat-up times and thin Denver air, then tells the board plainly which frame cannot be treated. |
| What holds it back | The layout gives no way to move heavy loaded racks, and the workbook can silently leave a newly added tube out of the furnace hours. | The layout gives no way to move loaded racks of up to 2,160 lb to the load station or ovens. | The layout gives no way to move loaded racks of up to 2,160 lb between the load station, tanks and ovens. |
| Why this grade | It gives one buildable design, corrects the supplier's undersized suggestion and tells the board plainly what will not fit. The rack-handling gap and workbook flaw need fixing, but most engineers would miss more important constraints. | It gives one buildable design that respects height, groundwater, power and quench limits, and tells the board plainly what falls short. Rack handling, new-product entry and the overnight-idle line need fixing, but most engineers would miss more. | It gives one buildable design that respects the height, groundwater, power and quench limits, and corrects the supplier's undersized suggestion. Rack handling, a workbook trap and an overstated March margin need fixing, but most engineers would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt load groups, 2% rework, monthly loads and furnace hours from the forecast in Python: March 66.58, April 65.6, February 64.0 h/week all match. With the Harrier SL, March is 68.0.
- Took heat-up times from the trial csv (coldest couple within 10 °F): 77.2, 43.2 and 35.5 min, and altitude factor 1/0.825. All match.
- Recomputed quench delays (6.6, 7.1, 7.3, 7.9 s) and compared them with the AMS 2770 limits I know (5, 7, 10, 15 s). Correct. The SL fails by 0.28 s.
- Recomputed pit and height stack for all four models, groundwater limit, tank size and volume, and leak containment. All match.
- Recomputed transformer load (1,424 kVA; 1,778 with electric ovens; 1,541 with two DB-4896) and gas. All match.
- Recomputed alignment times (139, 104, 83 min), oven starts and ovens needed. All match.
- Counted loads by group in the March week sheet against loads needed. Thin tube and cranks are rounded down, not up.
- Recalculated the workbook in LibreOffice with 5% growth and with other furnace models. The checks respond correctly.
- Changed the SL wall in the Forecast Wall column to 1.3/0.9/1.3. Nothing changed.
- Added a new tube SKU with wall in the Wall column. Its row gave #N/A and Summary did not change.
- Measured the plan PDF at 9 pt/ft against A-203. Scale, aisle, sewer, footing, MDP-2 and pit offsets are correct.
- Measured jib reach, guard rail, load station, lane and oven 4 frontage from the plan coordinates. The load station is out of jib reach and fenced from the aisle.
- Checked the report page count (7), the page images and the data sheet rows. All legible and within the 8-page limit.

Inspector 2:

- Forecast grouping, 2% rework, monthly release and production days: matches inputs. March 66.6 h, April 65.6 h, February 64.0 h and 68.0 h with the SL all hold.
- Trial T-2611, coldest couple to within 10 °F: 77.2, 43.2 and 35.5 min confirmed. Altitude factor 1/0.825 and the 14 to 18% lag fit also reproduced.
- Quench delays of 6.6, 7.3 and 7.9 s and the AMS 2770 limits of 5, 7, 10 and 15 s: correct. The SL is late, and a fourth thin-tube tier gives 7.1 s.
- Pit and height stack: 51.6 in deepest pit floor, furnace top 19 ft 2 in, excavation 21.6 in above high groundwater. Correct for all four models.
- Transformer: 1,019 + 405 = 1,424 kVA, and 1,778 kVA with electric ovens. Gas 1,600 and 1,940 MBH. All correct.
- Age ovens, alignment times (139, 104 and 83 min), quench temperature rise, tank gallons and cooler duty: all recalculated and correct.
- Layout against the A-203 DXF: sanitary line 6 ft 6 in, footing 5 ft 10 in, aisle, MDP-2 and Bay B door clear. Scale and setting-out table agree.
- Workbook recalculated in LibreOffice with 5% growth, other furnace models and SL wall at 0.9 mm in column M: checks respond correctly.
- Added a new tube SKU in a blank Forecast row, following the sheet's instructions: the SKU was silently left out of the sizing.
- Counted loads by group on the March week sheet against the loads needed on the Furnace sheet: crank and butted-tube groups are one load short each.
- Report is 7 pages with a data sheet, drawing is 11 x 17 with plan and sections, and the workbook has live formulas: everything asked for is present.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. DELAY. 90 ft/min = 18 in/s. Hearth to liquid = 20 + 12 = 32 in. Delay = 3.0 + 0.5 + (32 + top of load)/18. Top at 24 in: 6.61 s. 32 in: 7.06 s. 36 in (frame rack): 7.28 s. 48 in: 7.94 s. The 7 s limit allows a load top of 31 in. AMS 2770 limits: up to 0.016 in 5 s; 0.017 to 0.031 in 7 s; 0.032 to 0.090 in 10 s; 0.091 in and over 15 s. Parts held to 7 s: TP-5010, TP-5012, TP-5014, TK-5114, FR-6016. Everything else passes at full height.
   - The work **agrees**
2. HEIGHT. Pit = 6.8 ft (81.6 in) - 12 - 12 - 6 = 51.6 in. Tank depth = 18 + H + 12 + 12 = H + 42. Rim above floor = H + 42 + 4 - 51.6. Top = rim + 20 + H + T. DB-4872 192 in; DB-4896 218 in; DB-6096 246 in (fails 240); DB-60120 220 in. Indirect gas adds 24 in: DB-60120 244 in (fails).
   - The work **agrees**
3. CYCLE at trial heat-up, DB-60120: 14 min handling + heat-up + soak. Forgings to 0.5 in 152 min; cranks over 0.5 in 182; thin tube 83; thicker tube 88; frames 85. With heat-up x 1.17: 165, 195, 90, 95, 91.
   - The work **agrees**
4. MARCH LOADS PER WEEK, DB-60120, 2% rework, 4.6 weeks, SL frame excluded: T6 forgings to 0.5 in 6.65; cranks 2.07; T73 0.91; 2024 0.66; thin tube at 3 tiers (480 per load) 7.10; thicker tube (960 per load) 2.49; frames (34 per load) 9.17. One daily trip 880-920-985-880 costs 85 to 90 min, about 7.5 h/week.
   - The work **agrees**
5. HOURS PER WEEK IN MARCH (68 available). DB-60120: 60.9 at trial heat-up, 65.3 at x 1.17. DB-4896: 91.3 and 98.2. DB-6096: 67.0 and 71.9. DB-4872: 145 and 156. Annual average for DB-60120: 49 and 53. Rounding every class up to whole loads adds several hours and can pass 68; that is acceptable if the report then offers a remedy such as larger fans or Saturday running in March. Altitude: air density ratio about 0.825; heat-up factor 1.12 to 1.21 depending on the method; fans need about 21% more cfm to restore mass flow, and about 47% more shaft power at Denver density.
   - The work **agrees**
6. ELECTRICAL. 742/0.91 = 815.4 kVA; x 1.25 = 1,019; spare 481 kVA. New load: heaters 264 + furnace fans 29.8 + two tanks' agitators and pumps 22.4 + cooler 3.7 + three oven fans 33.6 + controls 5 = 358.5 kW = 377 kVA. Three electric ovens add 252 kW: 643 kVA. Two DB-4896 with gas ovens: 494 kVA, also too much. Gas: 3 x 400 = 1,200 MBH against 2,500.
   - The work **differs, and the work is right**: 405 kVA, not 377, because it has four ovens and a 15 kW motor allowance; total 1,424 still passes.
7. OVENS in March: T6 racks 18.3 per week = 9.2 batches, about 26.5 to 27 h each, 5 starts per oven per week including the one that runs over the weekend, so two ovens. T73 one batch (20.5 h) and about five frame batches (10.5 h) go in a third. A fourth oven does not fit easily along the north wall beside the line.
   - The work **differs, and the work is right**: Applies 85% availability, gets 3.05 ovens pooled, so installs four and shows them fitting on the plan.
8. ALIGNMENT: two benches 139 min; three benches 104 min; limit 120.
   - The work **agrees**
9. QUENCH: forging load is 1,200 lb aluminum + 540 lb baskets + 420 lb rack = 2,160 lb. Heat about 305,000 Btu. Tank 96 x 168 x 78 in liquid = about 5,450 gal, so the rise is about 7 °F. Two tanks are needed because MPS-214 calls for water on forgings and plate, PAG on tube and frames.
   - The work **differs, and the work is right**: Baumgart's rule gives a 96 x 156 in tank, about 5,060 gal, not 168 in; rise is 7.5 °F.
10. LAYOUT that works, inches from grid A/1 corner, x then y: load station 216-276, 192-312; shared pit outside walls 294-618, 126-378; rinse 660-756, 168-336; ovens 780-942, 966-1128, 1152-1314, all 294-450 with doors facing south. Other arrangements are fine if they respect the clearances. Benches may stay in Bay B.
   - The work **differs, and the work is right**: Pit is at the east end instead; sewer, footing, aisle and panel clearances are met. Rack handling is a separate fault.
11. ALTERNATIVE. One DB-4896 with one DB-4872 gives about 60 h/week each and about 440 kVA, so it can be defended if the layout is shown to fit. Keeping the SL frame outside, or on a low rack after trial, are both right.
   - The work **differs, and the work is right**: Rejects the mixed pair because smaller racks need about six ovens; my check supports that. Harrier SL treatment matches.

</details>

<details>
<summary>Complications built into the files</summary>

- Thin tube and quench delay. Wall thicknesses are in mm in the forecast; MPS-214 points to AMS 2770 without giving its limits; the drop geometry is in the Baumgart proposal. Put together, tube under 0.032 in (including TK-5114, 0.75 mm at its butted centre) cannot run a full rack. A professional runs only the lower three tiers and accepts about twice the thin-tube loads. Mixing thicker tube in the upper tiers does not help, because MPS-214 3.1 judges the whole load by its thinnest part.
- Harrier SL frame. One frame of eight has a 0.7 mm centre section. The frame rack top is 36 in above the hearth, giving 7.3 s against 7 s. The vendor will not warrant a faster drop. A professional takes this model out of the in-house promise or calls for a lower rack and a trial, and says so to Marilyn Romero.
- Altitude. The trial was in Waukesha, Wisconsin and ratings are on standard air; the soils letter gives 5,215 ft. Nobody says it matters. At the same fan speed the air carries about 17% less mass, so heat-up is longer. Burners and combustion blowers (400 MBH becomes about 330) and motors also need altitude ratings.
- Peak month. Families peak in different months and production days vary. The right basis is total furnace hours per week in March. On the average week with the vendor's heat-up figure the DB-4896 seems to fit (about 58 h), which is how the vendor came to suggest it.
- Pit depth against headroom. Drilling found water at 9.6 ft in February, but the piezometer shows 6.8 ft in July. Clearance, floor and rock bring the usable pit to 51.6 in. That rules out the tall DB-6096, which otherwise looks best for floor space.
- Heat source. There is not enough transformer capacity for everything electric. Moving the furnace to gas solves the power problem on paper (about 365 kVA) but puts burner moisture on aluminum at solution temperature. The right split is electric furnace, gas ovens.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Solution furnace chosen is the DB-60120, with the other sizes ruled out by numbers. | One DB-60120 (60 x 120 x 48 in). The vendor's suggested DB-4896 is rejected because it needs about 90 to 99 h/week in the peak month against 68 available. The DB-6096 is rejected because it stands about 246 in, over the 240 in limit. |
| c2 | 8 | Weekly furnace hours are sized on the peak month, March, all families added together, against 68 h. | March is found as the peak and hours include 2% rework, soak by section, 14 min handling and setpoint changes. Chosen DB-60120 needs 60 to 72 h/week (reference 65.3 with altitude, 60.9 without) against 80 x 85% = 68. Says the margin is thin. |
| c3 | 4 | Heat-up times come from the coldest load thermocouple in the trial, not the control couple. | About 78 min forgings, 44 min tube, 36 min frames (each within 3 min), before any altitude correction. Andre Phillips's 50 min is set aside because it is the control couple. |
| c4 | 8 | Furnace heat-up from the Wisconsin trial is corrected for Denver's thin air, or the fans are resized. | Recognizes air at about 5,200 ft is 17 to 18% less dense, so the same fan moves less mass. Either lengthens heat-up by 10 to 22% (78 becomes about 86 to 95 min) and carries it into hours, or specifies about 21% more cfm with suitable motors. |
| c5 | 11 | AMS 2770 delay limits are applied and thin tube is limited to the lower three rack tiers. | Uses 7 s for 0.017 to 0.031 in, 10 s for 0.032 to 0.090, 15 s above. Delay = 3.5 s + (32 in + height)/18 in/s. Tube under 0.032 in runs three tiers (6.6 s); four tiers take 7.06 s and six take 7.9 s. The extra tube loads are in the furnace hours. |
| c6 | 8 | The Harrier SL frame (FR-6016) is caught as failing the quench delay and reported on page one. | 0.7 mm is 0.028 in, so the limit is 7 s, and a standard frame rack takes about 7.3 s. Gives a resolution: keep it outside, or a lower rack with load top at or below 31 in, proven by trial. Page one tells Marilyn this is an exception to 'all in house'. |
| c7 | 8 | Pit depth and total height are right for the chosen furnace. | Seasonal high water 6.8 ft, less 12 in clearance, 12 in floor and 6 in rock, gives a pit no deeper than about 51 in (4 ft 3 in). DB-60120 top is then about 220 to 221 in above floor, under 240. Tank rim is about 42 to 43 in above floor. |
| c8 | 7 | Electrical balance is right and leads to gas-heated age ovens. | Peak 742 kW / 0.91 = 815 kVA; x 1.25 = 1,019; about 481 kVA spare. Electric furnace with three gas ovens is about 377 kVA (accept 360 to 420) and fits. All electric is about 643 kVA and does not. Ovens are therefore gas. |
| c9 | 7 | Direct-fired gas is rejected for the solution furnace because combustion moisture damages aluminum at solution temperature. | Keeps the solution furnace electric and says why: water vapor in burner gas lets hydrogen into aluminum at 880 to 985 °F, causing blisters or porosity (high-temperature oxidation). Notes indirect gas is too tall (about 244 in), and that direct gas is acceptable at 250 to 350 °F aging. |
| c10 | 6 | Three age ovens are sized from a schedule that respects staffed hours. | Peak week is about 9 to 10 two-rack batches of 7075-T6, 1 of T73 and 5 of frames. A T6 batch takes about 26.5 to 27 h and can only be changed in staffed hours, so about 5 per oven per week. Result is three ovens. Four is fine if shown to fit. |
| c11 | 5 | Frame alignment is checked against the 2 hour limit for a full load, and a third bench added. | Two benches take about 20 + 17 x 7 = 139 min, which fails. Three benches take about 104 min, which passes. Smaller frame loads are acceptable if the added furnace hours are counted; so is a freezer if justified over Mary Morales's objection. |
| c12 | 7 | The furnace and quench data sheet is complete enough for Baumgart to build from and to accept against. | Has at least six of: site elevation as design condition; motors and burners rated for altitude; AMS 2750 Class 2, ±10 °F; survey at Denver at 880 and 985 °F; nine survey sensors (200 cu ft); loaded quench-delay test of 7 s; water and PAG tanks about 5,400 gal; 90/110 °F limits; gross load about 2,160 lb; work zone, drop speed and cycle. |
| c13 | 8 | The layout is to scale, fits the bay, and could be marked out on the floor. | Plan and section on 11 x 17, dimensioned from grid or walls. Two tanks, load station, rinse and three ovens with door swings do not overlap. South 10 ft aisle, compressor room and 42 in at MDP-2 are clear. Pit is 5 ft or more from the sanitary line and 3 ft or more from footings. Section heights match the calculation. |
| c14 | 4 | Changing a forecast quantity in the workbook changes loads, furnace hours and oven count. | Live formulas run from SKU quantities through monthly loads to hours, ovens and a pass or fail check. Assumptions sit in labeled cells. Test: double one large SKU and confirm hours move. No formula errors. |

Fatal mistakes:

- The furnace and quench arrangement recommended cannot physically go in the bay: over 20 ft tall, or a pit into the seasonal groundwater, with no mention of it.
- The design puts 7075 or 6061 parts through a quench that breaks the AMS 2770 delay limit across whole product families, and presents it as compliant.
- No single design is given, so the vendor could not quote from the package.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
