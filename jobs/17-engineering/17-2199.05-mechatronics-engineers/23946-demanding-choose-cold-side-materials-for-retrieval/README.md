# Choose cold-side materials for retrieval arms

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechatronics Engineers](../README.md) › demanding assignment for O\*NET task 23946

> **O\*NET task:** Identify materials appropriate for mechatronic system designs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Choose the material for all seventeen cold parts of a nitrogen-store retrieval arm and explain the choices to the client's steering group. |
|:---|:---|
| Employer (invented) | Minsi Cryogenic Systems, Inc., Allentown, PA |
| To hand over | Excel material schedule with live calculations, and a Word letter of up to three pages |
| Time a person needs from scratch | **30 hours** (three estimates: 30, 30, 30) |
| Left for a person after the AI | **50 minutes**, so 97.2% of a person's time is saved (three judges: 45 minutes, 50 minutes, 50 minutes) |
| Mistakes that matter | **3**, and 5 harmless slips |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Isabella Park, Director of Automation, Blue Mountain Biorepository  
> **To:** Kayla Palmer, Minsi Cryogenic Systems, Allentown <kpalmer@minsicryo.com>  
> **Cc:** Omar Clark <oclark@minsicryo.com>  
> **Date:** Monday, December 7, 2026  
> **Subject:** Materials for the new retrieval arms
>
> Hi Kayla,
>
> I hope you had a good Thanksgiving. Thank you again for taking the pilot arm back so graciously. Patrick says your people made lifting it out almost fun.
>
> Now for the favor. Before we release money for the six new arms, we need to know what each cold-side part should be made of. The shape of the arm stays as Sean has drawn it. All seventeen positions on your parts list are open, and I'd like a firm choice for every one.
>
> I've put everything in one folder: our requirements, Patrick's service report, the neck temperature survey, his rod force runs and our decontamination procedure. Omar kindly added your drawing, parts list, materials data, bushing trial, stock list and the probe maker's note.
>
> Could you send me two things by Tuesday, December 15?
>
> 1. An Excel workbook (.xlsx) with the material schedule: one line per position with the material, grade and condition, the size or stock reference, any fit or finish that goes with it, and why you chose it over the others. Please include your calculations with live formulas, so that Timothy on our side can follow them and change a number.
>
> 2. A letter (.docx, three pages at most) to Betty Grant, who chairs our Storage Steering Group. They meet on Thursday, December 17, and will decide from your letter. Most of them are biologists and finance people. They will want to know what you recommend, why the pilot arm gave trouble, how the new arm measures up to our requirements, and anything you need them to accept.
>
> Patrick has strong views on a few of the parts, and he knows that arm better than anyone here. Where you see it differently, please say so and tell us why. He'll take it well.
>
> If anything needs an assumption, just make a sensible one and note it.
>
> With warm thanks, and happy holidays to everyone on Tilghman Street,
>
> Isabella
>
> Isabella Park  
> Director of Automation  
> Blue Mountain Biorepository

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BMB-ENG-0491\_pilot\_arm\_service\_report.docx](inputs/BMB-ENG-0491_pilot_arm_service_report.docx) · Word document, 38 KB
- [BMB-URS-014\_revC\_retrieval\_arm.pdf](inputs/BMB-URS-014_revC_retrieval_arm.pdf) · PDF, 6 KB
- [HP-40C\_Hall\_probe\_fitting\_note\_FN-12.pdf](inputs/HP-40C_Hall_probe_fitting_note_FN-12.pdf) · PDF, 3 KB
- [MDB-07\_low\_temperature\_materials\_data.xlsx](inputs/MDB-07_low_temperature_materials_data.xlsx) · Excel workbook, 10 KB
- [Rod\_force\_runs\_11\_and\_12.csv](inputs/Rod_force_runs_11_and_12.csv) · CSV table, 5 KB
- [SOP-DEC-031\_v6\_extract.docx](inputs/SOP-DEC-031_v6_extract.docx) · Word document, 37 KB
- [Stock\_and\_lead\_times\_2026-12-04.xlsx](inputs/Stock_and_lead_times_2026-12-04.xlsx) · Excel workbook, 9 KB
- [Store3\_neck\_temperature\_survey.csv](inputs/Store3_neck_temperature_survey.csv) · CSV table, 63 KB
- [TL-0876\_bushing\_material\_trial.pdf](inputs/TL-0876_bushing_material_trial.pdf) · PDF, 4 KB
- [VR60-GA-102\_revD.pdf](inputs/VR60-GA-102_revD.pdf) · PDF, 46 KB
- [VR60\_cold-side\_parts\_list\_rev4.xlsx](inputs/VR60_cold-side_parts_list_rev4.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Letter\_to\_Storage\_Steering\_Group.docx](output/Letter_to_Storage_Steering_Group.docx) · Word document, 122 KB
- [VR60\_material\_schedule.xlsx](output/VR60_material_schedule.xlsx) · Excel workbook, 256 KB

Letter\_to\_Storage\_Steering\_Group.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Letter_to_Storage_Steering_Group.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Letter_to_Storage_Steering_Group.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Isabella,
>
> I've prepared the material schedule workbook and the letter to Betty Grant. The letter runs to three pages, is dated December 15 and is ready for Kayla to sign.
>
> **Recommendation:** 15 of the 17 positions change and two stay (gripper body and dry lubricant).
> - **Mast:** 316L steel above Flange B, Grade 23 titanium below.
> - **Pull rod:** G-10 glass-epoxy.
> - **Rod guide bushings:** bearing-grade PEEK.
> - **Closing spring:** Inconel X-750.
> - **Magnet:** samarium cobalt.
>
> **Result:** on paper the arm meets ten of your eleven requirements. It misses R-10: the gripper rises 2.33 mm when cold, against 2.00. No tube and rod on the stock list meets R-10 and your class A limits together. The letter asks the group to accept this, with shelf heights entered 2.3 mm lower for cold running.
>
> The same formulas reproduce the pilot's faults. They give a jaw shortfall of 3.3 mm (3.2 measured) and 8.9 L/day of extra nitrogen (8.9 measured).
>
> **Where I differ from Patrick:**
> - **Sticking rod:** the bushings shrank onto the rod. It was not ice. His damp and dry runs match.
> - **Jaws, neck seal and reader window:** he found no real trouble with these, but I don't think they are sound for five years.
>
> **Please watch:**
> - **Stiffness (R-02)** passes by only 3 percent, so every tube must be measured before it is cut.
> - **Cold spring test:** X-750 may turn slightly magnetic in deep cold. One spring should be tested beside the probe before the rest are made.
> - **Quotes needed before January 4:** the flange blanks and gripper body block are not on the stock list. R-09 is shown as met for listed stock only.
> - **Jaws-shut threshold:** it must be reset once for the new magnet, to about 25 mT. The old 36.0 would not work.
> - **Price:** the stock list has no prices, so neither file gives a cost. The finance members may ask.
>
> Our materials data does not cover cold toughness, magnetism or peroxide resistance. Those choices rest on engineering judgment, marked J where they are argued in the workbook. The assumptions are on its first sheet. Timothy can change the blue figures or stock references on the Inputs sheet and most of the scorecard will follow. The R-04, R-07, R-09 and R-11 lines and the written reasons will not.
>
> Files are in output/:
> - VR60_material_schedule.xlsx
> - Letter_to_Storage_Steering_Group.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **45 minutes**. The material choices, calculations and letter are sound and usable. But the letter tells decision-makers a safety requirement is met before its test, and one maintenance instruction could be dangerous. Both are quick corrections.
  - In the letter, scorecard and signal sheet, show the jaws-shut signal requirement as unproven until the cold spring test, and drop "wide margin" and "all seven met". (20 minutes)
  - Remove the Flange B screws from the instruction to strip and recoat threads at each decontamination, because undoing them could release the hanging lower arm. (10 minutes)
  - Tell the steering group the jaw-opening result depends on testing each rod batch, with no stocked alternative, and correct the workbook line saying only the spring test matters. (15 minutes)
- **50 minutes** (counts). The material choices are sound and the calculations match the pilot's faults. But the letter overstates two safety results the group will decide on, and one maintenance instruction could loosen screws holding up the arm.
  - Show the jaws-shut signal requirement as unproven until the cold spring test, in the letter's summary and table and the workbook's scorecard and signal sheet, dropping "wide margin". (25 minutes)
  - Remove the instruction to strip and recoat the Flange B screws at every decontamination, because those screws hold up the hanging lower arm. (10 minutes)
  - Tell the steering group that the jaw-opening limit depends on each rod batch's shrinkage, with no stocked substitute, and correct the workbook line saying only the spring test matters. (15 minutes)
- **50 minutes**. The material choices, calculations and explanation of the pilot's faults are sound. But the letter overstates certainty on two safety requirements the group will vote on, and one maintenance instruction could be dangerous. All are quick wording corrections.
  - Show the jaws-shut signal requirement as not yet proven, in letter, scorecard and signal sheet, because the new spring may turn magnetic in deep cold beside the sensor. (20 minutes)
  - Remove the instruction to strip and recoat the Flange B screws at every decontamination; undoing them could release the lower arm hanging in the store. (10 minutes)
  - Tell the group the jaw-opening result depends on each rod batch, with about 4 percent to spare and no other stocked rod, and correct the workbook's open-items note. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The jaws-shut signal is scored as met with "wide margin" and the sensor maker's rules as passed. The chosen spring, 15 mm from the sensor, is expected to turn magnetic in deep cold. This safety requirement should be shown as unproven until the cold test. *(reasoning or advice)*
2. The schedule says to strip and recoat the Flange B screw threads at every decontamination. Those screws hold up the lower arm, which stays hanging in the store. The parts list does not ask for this, and no support or re-tightening step is given. *(reasoning or advice)*
3. The letter shows the jaw-opening limit as simply met. A rod batch shrinking about 5 percent more than the typical figure would fail it, and no other stocked rod works. The workbook wrongly says only the spring test could change a material. *(missing)*

Slips that would do no harm:

1. The letter and schedule say the neck seal drops to about -95 °C three times a day. The survey shows that once in nine fills; the usual low is about -91 °C. The old seal is still far past its -50 °C limit. *(fact or figure)*
2. The schedule says the new spring wire is as stiff as the old, with a 1.16 strength margin. It is about 3 percent stiffer, so in the same coil the margin is about 1.12. It still passes. *(fact or figure)*
3. The schedule says the glass-epoxy reader window matches the aluminium body closely. The materials data shows it shrinks only about half as much. The oversize screw holes take up the difference, so the choice still works. *(fact or figure)*
4. The workbook says trouble-free parts were changed because they would not last five years. For the rod sleeves, its own main reason is that the old steel is not stocked in the right size. *(reasoning or advice)*
5. The workbook says that with the old 36.0 mT threshold the arm would never report its jaws shut. Its own figure is 36.2 mT when fully cold, so it would fail warm and be marginal cold. Resetting is still right. *(wording)*

The verdict: The material choices are sound, the calculations reproduce the pilot arm's faults, and the one missed limit is stated openly. But two safety requirements look more settled than they are, and one maintenance instruction would undo the joint holding up the lower arm.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It gives a firm, reasoned material for all seventeen parts, backed by live calculations that reproduce the pilot arm's measured faults. | Firm, reasoned choices for all seventeen parts, backed by live calculations that reproduce the pilot arm's measured faults and openly name the one missed requirement. | It picks a sound, stock-available material for all seventeen parts, with live calculations that reproduce the pilot arm's measured faults. |
| What holds it back | It scores the jaws-shut signal as met with wide margin, although the chosen spring beside the sensor may turn magnetic in deep cold. | It scores the jaws-shut signal as met with wide margin although the chosen spring may turn magnetic in deep cold beside the sensor. | It scores the jaws-shut signal as met with wide margin although the chosen spring may turn magnetic beside the sensor in deep cold. |
| Why this grade | It finds the true causes of the pilot's faults, picks a workable set of materials and openly names the missed limit. The spring risk is scored too kindly, but a cold test and back-up are planned. | It finds the true causes of the pilot's faults, picks workable materials and gives the committee a clear decision. The spring and jaw risks are oversold in the scores, but tests and a back-up spring are planned. | Every part gets a firm, reasoned choice, the one missed requirement is stated honestly, and the letter suits non-engineers. Some safety claims are too confident and one maintenance instruction needs correcting, but the cold tests are already planned. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt R-01, R-02, R-03, R-08 and R-10 independently from MDB-07 and the settled survey temperatures: 3.98 kg, 2.81 mm, 0.335 mm, 0.568 L/day and 2.33 mm. All match the work.
- Ran all 700 tube and rod combinations myself. The same four meet R-01, R-02, R-03 and R-08, and none also meets R-10. The R-10 miss is real and reported correctly.
- Applied the same method to the pilot arm: jaw shortfall 3.27 mm (3.2 measured), 8.94 L/day (8.9 measured), bushing closes at about -72 °C. This agrees with the letter and with both rod force runs.
- Recalculated PEEK bushing clearances with tolerances: 0.096 mm warm and loosest, 0.024 mm cold and tightest. Both are inside R-05.
- Checked P12 preload for every screw and collar pair. A286 with the titanium collar keeps about 100 percent. The M6 x 50 length and the head room fit detail D.
- Checked stock references, sizes, lead times and dock dates against the purchasing list. All are correct, and the latest is 22 February 2027.
- Recalculated the workbook with the pilot materials, an all-titanium mast and 90 or 180 minute settling. The Scorecard followed with no errors, and the drop-downs leave out the two options that would break it.
- Checked the neck seal against the survey, filling included. There are nine fills in three days, and EPDM, silicone and FKM all go below their limits. The lowest single reading is -94.9 °C.
- Checked the magnet and spring choice against FN-12. The field figures pass, but the permeability of the X-750 spring at -185 °C is not shown.
- Read the letter page by page. It is three pages, the chart is legible and matches the data, and its tables agree with the workbook.

Inspector 2:

- Mass, side movement, jaw change, rise and boil-off recalculated from MDB-07 and the survey: 3.98 kg, 2.81 mm, 0.335 mm, 2.34 mm, 0.567 L/day. All agree with the workbook and letter.
- All 700 stock mast and rod combinations run independently: the same four pass R-01, R-02, R-03 and R-08, and none also meets R-10. The claim holds.
- Pilot arm recalculated: 3.27 mm jaw shortfall, 8.94 L/day, 4.96 mm side movement, 3.88 kg, bushing closing at about -72 °C. Agrees with the work.
- Bushing fit with tolerances at all three stations: 0.096 mm warm, 0.0244 mm cold. R-05 is met.
- P12 preload: sheet formulas traced and the stack shrinkage checked by hand. 100% kept with the titanium collar and 49% in the pilot. Screw length and headroom fit the drawing.
- Survey, rod force and MDB-07 copies compared with the source files: no differences. The settled averages hold for 90, 120 and 180 minute cut-offs.
- Workbook recalculated in LibreOffice as issued, and with mast, rod, cable, bushing, screw and spring changed: the Scorecard follows as described, with no error cells.
- Stock references, lead times and dock dates checked against the purchasing list: correct, with the latest on 22 February 2027.
- Signal sheet checked against FN-12: 33.8 mT shut, open/shut ratio 0.43, threshold about 25 mT. The rules are met.
- Spring sheet recalculated at equal compression: the X-750 stress is slightly higher than the sheet assumes.
- Letter pages viewed: three pages, chart and tables readable, figures match the workbook. All 17 positions are covered and the differences with Patrick are explained.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. SCHEDULE. P01 316L tube 60 x 2.0, T-03 (304L T-01 is acceptable here, far from the probe), Ra 0.4 or better under the seal. P02 Ti-6Al-4V ELI Grade 23 tube 60 x 2.0, T-08, 7 weeks, so it arrives about 22 February. P03 G-10CR rod 12 mm, B-05, with bonded and pinned non-magnetic end fittings. P04 316L sleeve, smooth (Ra about 0.2). Keeping the existing chromed 304 sleeve is acceptable, as it is 60 mm from the probe, but bare G-10CR must not run in the bushing because glass fibre is abrasive. P05 bearing-grade PEEK, U-03, bore about 14.08 +/-0.02. P06 keep 6061-T6 hard anodised. P07 316L, Nitronic 60 or A286. P08 Nitronic 60 (316L pin only if the jaw is Nitronic 60). P09 Inconel X-750. P10 SmCo 2:17. P11 mineral-filled cryogenic epoxy, A-03. P12 A4-80 or A286 M6, longer, with Ti collar B-14 about 17 mm. P13 A286 or A4-80. P14 G-10CR sheet (not carbon fibre or metal, which block the 13.56 MHz reader; not polycarbonate or acrylic, which craze). P15 spring-energised filled PTFE, R-04. P16 FEP jacket with phosphor bronze cores, C-03 (manganin is about 52 ohm per core against 12 allowed). P17 PTFE dry film (MoS2 is attacked by peroxide and moisture; PFPE grease is solid at -185 °C).
   - The work **differs, and the work is right**: Only P17 differs: keeping MoS2 is defensible, since the site procedure renews it at every decontamination and it gave no trouble.
2. SETTLED TEMPERATURES from the survey, TC1 to TC8: 15, -19, -64, -108, -150, -169, -179, -185 °C. The seal station (TC2) dips to about -95 °C in each of nine fills.
   - The work **agrees**
3. CONTRACTION in mm from 20 °C to settled, upper 750 mm + lower 900 mm = total: stainless 0.98 + 2.33 = 3.31; aluminium 1.41 + 3.26 = 4.67; titanium 0.55 + 1.36 = 1.91; G-10CR lengthwise 0.73 + 1.74 = 2.47; Invar 0.13 + 0.33 = 0.46. Recommended mast 0.98 + 1.36 = 2.33. Jaw change = 2 x 18/15 = 2.4 times the difference between mast and rod.
   - The work **agrees**
4. HEAT. Conductivity summed over -150 to +15 °C, W/m: stainless 2,100; aluminium 22,300; titanium 948; G-10CR 112; Invar 1,946. Limit: 0.65 litre x 0.807 kg/litre x 199 kJ/kg / 86,400 s = 1.21 W. Recommended: mast 1.02 + rod 0.02 + phosphor bronze cable 0.02 = 1.06 W = 0.57 litre/day. With copper cable 1.33 W = 0.72 litre/day. Cross-check on the pilot arm: 16.0 + 0.3 + 0.3 = 16.6 W = 8.9 litres/day, exactly what the service report measured; jaw change 2.4 x (4.67 - 3.31) = 3.3 mm against 3.2 measured.
   - The work **agrees**
5. DEFLECTION. 50 N on a cantilever of two sections: 50 x [(1650^3 - 900^3)/(3 x EI upper) + 900^3/(3 x EI lower)], with room-temperature stiffness.
   - The work **agrees**
6. COMBINATIONS (weight kg / deflection mm / jaw mm / litres per day with phosphor bronze / mast contraction mm). Limits 4.30 / 2.90 / 0.60 / 0.65 / 2.00.<br>Recommended, 316L 2.0 + Ti 2.0 + G-10CR rod: 3.98 / 2.81 / 0.34 / 0.57 / 2.33. Fails R-10 only.<br>All titanium 2.0 with titanium rod: 3.49 / 4.28 / 0.00 / 0.33 / 1.91. Fails R-02 (class A) only.<br>316L 2.0 + 316L 2.0 + 316L tube rod: 5.26 / 2.53 / 0.00 / 0.61 / 3.31. Fails R-01 and R-10.<br>316L 2.0 + 316L 1.5 + 316L tube rod: 4.62 / 2.65 / 0.00 / 0.61 / 3.31. Fails R-01 and R-10.<br>316L 1.5 + 316L 1.5 + 316L tube rod: 4.09 / 3.29 / 0.00 / 0.48 / 3.31. Fails R-02 and R-10.<br>316L 1.5 + Ti 2.0 + G-10CR rod: 3.45 / 3.45 / 0.34 / 0.43 / 2.33. Fails R-02 and R-10.<br>316L 2.0 + G-10CR 5.0 + G-10CR rod: 3.97 / 3.48 / 0.59 / 0.57 / 2.72. Fails R-02 and R-10.<br>Every combination of the stocked tubes, rods and the two main cables was calculated. Only the first two above miss a single requirement, and the first misses the lower-ranked one. A tube size that is not on the stock list is not acceptable as the main recommendation (requirements, section 6).
   - The work **agrees**
7. BUSHING. Clearance lost on a 14 mm sleeve at -184 °C: UHMWPE 0.24, glass PTFE 0.15, acetal and nylon 0.14, polyimide 0.044, PEEK 0.040 mm. The wrapped bush gains 0.01. UHMWPE with 0.15 mm clearance closes at about -73 °C. Wear depth over five years is about rate x 0.25 MPa x 2,160 m, so 0.0005 mm for PEEK.
   - The work **agrees**
8. SCREWS. Aluminium 0.378 percent less stainless 0.272 percent over 18 mm = 0.019 mm. Screw stretch at 8 kN is about 0.037 mm, or about 0.05 mm with joint squash, so 37 to 51 percent of preload goes. Titanium collar to cancel it exactly: 16.7 mm. An Invar collar would need 8 mm but is magnetic. Titanium screws lose 52 to 63 percent.
   - The work **agrees**
9. SIGNAL. SmCo gives about 38.4 x 0.88 = 34 mT warm and slightly more cold, without the dip. The 36.0 mT threshold therefore has to be set lower once, on the bench. This is allowed, since R-07 bars resetting during the planning life.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The mast, rod and cable cannot be chosen one at a time. Limits are in the requirements, sections in the stock list, properties in the data book, lengths and linkage on the drawing, temperatures in the survey. A professional tries the combinations together. The obvious answers all fail: all stainless is too heavy, all titanium too flexible, aluminium leaks too much heat, and a rod matched to either tube alone spoils the jaw setting.
- No combination from stock meets everything. The requirements rank themselves, so the right concession is R-10 (2.33 mm against 2.00), cured by teaching positions cold.
- Patrick's report blames ice or brittle plastic. His own bench runs disprove ice: the rod tightens at the same -73 °C whatever the purge dryness. Data book contraction figures explain it. A tougher, tighter bushing would make things worse.
- The bushing trial ranks on wear, and deliberately bored every ring to the same cold clearance. Wear is negligible for all of them. Contraction decides, and the top-ranked wrapped bush is unsuitable for peroxide and water for a reason nobody has written down.
- The jaws-shut fault has two overlapping causes, one in the magnet material and one in the cold-drawn 304 rod. Changing only one leaves little margin.
- The client likes the jaws and the seal because they gave no trouble. Both must go: 17-4PH H900 is brittle at -185 °C, and the survey shows the seal sees -95 °C at every fill.
- Invar is the textbook collar for lost preload, but it is magnetic and the probe is 22 mm away. Titanium does the job within the 20 mm available.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Mast is stainless above Flange B and titanium below it. | P01 is 316L (or 304L) tube 60 x 2.0 and P02 is Ti-6Al-4V tube 60 x 2.0. The reason given is joint: stainless gives stiffness at the root, titanium cuts weight and contraction. Either titanium grade counts here (grade is marked in c13). |
| c2 | 9 | Pull rod is G-10CR, chosen by matching total contraction of the two-part mast. | P03 is G-10CR rod, warp along the axis. The work compares the rod's whole-length contraction (about 2.47 mm) with the sum of the two mast parts (about 2.33 mm), not with one mast part. It shows titanium and stainless rods fail the 0.60 mm jaw limit with this mast (about 1.0 mm and 2.3 mm). |
| c3 | 8 | Heat leak is converted to litres per day and the copper cable is found to break the limit. | Converts 0.65 litre/day to about 1.2 W (1.15 to 1.27). Adds mast, rod and cable: about 1.06 W or 0.57 litre/day with phosphor bronze cable. Shows that 24 AWG copper adds about 0.30 W and takes the same arm to about 0.72 litre/day, over the limit. Chooses C-03. |
| c4 | 6 | Weight, side deflection, mast contraction and jaw change are correct for the chosen mast and rod. | For 316L 60 x 2.0, Ti 60 x 2.0 and G-10CR rod: weight 3.98 kg (3.9 to 4.1), deflection 2.81 mm (2.75 to 2.87), mast contraction 2.33 mm (2.2 to 2.45), jaw change 0.34 mm (0.2 to 0.5). If another combination was chosen, use the table in 'answers'. |
| c5 | 8 | R-10 is named as the requirement to give up, with size, reason and remedy. | States that no available combination meets every requirement. Names R-10: about 2.3 mm against 2.00. Says why it gives way: class C convenience, where the alternative (all titanium) fails class A stiffness by nearly half. Gives a remedy: teach or check shelf positions cold, or add a fixed offset of about 2.3 mm in the controller. Asks the steering group to accept it. |
| c6 | 9 | Rod sticking is put down to the plastic bushing shrinking onto the sleeve, not ice or brittleness. | Says the UHMWPE ring shrinks more than the steel sleeve and uses up its 0.15 mm clearance. Uses the rod force runs as proof: force starts to rise near -73 °C in both runs although frost point was -41 in one and -95 in the other, and it frees at the same point on warming, far below 0 °C. Ideally shows the calculated closing temperature (about -73 °C) agrees. Tells the client plainly that a tougher or tighter bushing would not cure it. |
| c7 | 9 | Bushing is bearing-grade PEEK with a bore that works both warm and cold. | P05 is PEEK with PTFE/graphite/carbon fibre. Clearance lost on cooling is about 0.04 mm on the 14 mm sleeve. Bore is specified between about 14.06 and 14.10 mm at 20 °C, so clearance is at most 0.10 warm and at least 0.02 cold. Shows glass-filled PTFE loses about 0.15 mm and so cannot meet both limits. |
| c8 | 5 | The best-wearing trial bushing is rejected for reasons the trial report does not state. | Rejects the PTFE/lead wrapped bush although it wears least and would keep its clearance. Reason: its bronze layer and plain carbon steel back do not suit hydrogen peroxide vapour and standing water (copper alloys break the peroxide down; the steel rusts), or carbon steel is brittle at -185 °C and magnetic. Saying wear is tiny for every candidate over the planning life also helps. |
| c9 | 7 | The trouble-free 17-4PH jaws are replaced, with a jaw and pin pair that will not seize. | Replaces 17-4PH H900 although the client wants it kept. Says it turns brittle at this temperature and can break without warning under rack knocks, so 1,940 good picks prove little. It is also magnetic, 25 mm from the probe. New jaw is 316L, Nitronic 60 or A286, with Nitronic 60 in the pin or the jaw so that like stainless does not gall. |
| c10 | 8 | The jaws-shut signal fault is traced to two causes and both are cured. | Cause one: the neodymium magnet loses field below about -135 °C (43.6 to 36.9 mT), a known property of NdFeB. Cure: samarium cobalt. Cause two: the cold-drawn 304 rod became magnetic in service and takes off 1.7 mT. Cure: non-magnetic parts within 40 mm. Notes that either alone stays above 36.0 mT and together they give 35.2, or that SmCo's lower field (about 34 mT warm) needs the threshold set once at build. |
| c11 | 6 | Body screws keep their preload through a low-contraction, non-magnetic collar, with numbers. | Shows the aluminium wall shrinks about 0.019 mm more than the screw, costing roughly 35 to 55 percent of preload. Specifies a titanium collar of about 17 mm (10 to 20 accepted if shown to keep 90 percent) under an A4-80 or A286 head. Rejects Invar because it is magnetic and 22 mm from the probe, and does not use titanium screws, which lose more. Non-magnetic spring washers are fine if 90 percent is shown. |
| c12 | 5 | Neck seal is changed after finding the real low temperature in the survey. | Uses the survey to show the seal station falls to about -95 °C at each automatic fill, against about -19 °C settled. That is below the limit of EPDM, FKM and silicone. Links this to the ring of frost after each fill. Chooses R-04, the spring-energised filled PTFE seal. A note on the Ra 0.4 mast finish is a plus. |
| c13 | 5 | Titanium grade, spring wire and Flange B screws all avoid metals that turn brittle in the cold. | All three: P02 in Grade 23 (ELI), preferred over shelf-stock Grade 5 for toughness at low temperature; P09 in Inconel X-750, not 17-7PH (brittle) or 302 (cold-drawn, so magnetic 15 mm from the probe); P13 in A286 or A4-80, not alloy steel 12.9. Reasons given. |
| c14 | 6 | The letter lets non-engineers decide, and handles Patrick's views fairly. | Opens with the recommendation and the one thing to accept. Explains the pilot faults in plain words. Shows each requirement met or missed with a figure. Says clearly and courteously where Patrick's report is overruled (ice, tougher bushing, jaws, seal) and why. Three pages or fewer, terms explained, and all figures agree with the workbook. |

Fatal mistakes:

- Recommends a mast that fails a class A requirement (weight or side deflection) while telling the client it passes.
- Leaves the cold bushing with no running clearance at -185 °C, for example a tighter UHMWPE, nylon or PTFE ring, so the gripper will seize again.
- Leaves carbon steel music wire in the closing spring, which has already broken twice while holding racks.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
