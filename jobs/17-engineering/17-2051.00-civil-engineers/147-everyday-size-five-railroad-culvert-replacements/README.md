# Size five railroad culvert replacements

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Civil Engineers](../README.md) › everyday assignment for O\*NET task 147

> **O\*NET task:** Compute load and grade requirements, water flow rates, or material stress factors to determine design specifications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | A railroad civil engineer works out design flows, pipe sizes, grades, headwater and wall thickness for five culvert replacements, then completes the schedule used to order and build them. |
|:---|:---|
| Employer (invented) | Missouri Valley & Northern Railway (freight railroad, over 5,000 employees), Cedar Rapids, IA |
| To hand over | Excel design calculation workbook and completed culvert schedule (form CS-12) as an 11 x 17 PDF |
| Time a person needs from scratch | **22 hours** (three estimates: 20, 22, 22) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; Gemini 4 Hydrogen: nothing; Muse Ember: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Deborah Yazzie, Manager, Bridge and Culvert Design <dyazzie@mvn-railway.com>  
> **To:** Adaeze Dubois <adubois@mvn-railway.com>  
> **Cc:** Hector Boudreaux; Samantha Espinoza  
> **Date:** Monday, July 20, 2026, 8:12 AM  
> **Subject:** Vinton Sub culvert replacements, AFE 26-C-0417
>
> Adaeze,
>
> Please size the five culvert replacements on the Vinton Sub: MP 8.37, 11.92, 15.06, 19.41 and 23.78. They go in during the October work windows, so Samantha needs to order pipe on Monday the 27th.
>
> For each site I need design flows, pipe size and number of barrels, length and grade, headwater at both storms, wall thickness for E-80, and outlet protection. Design to HD-04, Rev. 6. I have not approved headwalls at any of these, so use the standard mitered end everywhere.
>
> Attached:
>
> - HD-04, Rev. 6
> - Jason Henderson's field sheets from April, with the survey and the downstream channel at each site
> - Emily Marquez's drainage basin export, with cover, soils and flow paths
> - A blank CS-12
>
> Send me two things by end of day Thursday the 23rd:
>
> 1. The design calculations as an Excel workbook, with working formulas. I will be checking it myself, so set it up so I can follow each site from drainage area to wall thickness and see the next smaller size failing.
> 2. The completed CS-12 for all five sites, as a PDF on 11 x 17. Samantha will order from it and Hector's B&B crews will build from it, so put anything they need to know about a site in the remarks. Leave the checked and approved lines blank.
>
> Thanks,  
> Deborah

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CS-12\_Culvert\_Schedule\_Form.xlsx](inputs/CS-12_Culvert_Schedule_Form.xlsx) · Excel workbook, 7 KB
- [HD-04\_Culvert\_Design\_Criteria\_Rev6.pdf](inputs/HD-04_Culvert_Design_Criteria_Rev6.pdf) · PDF, 32 KB
- [Vinton\_Sub\_Culvert\_Field\_Sheets.pdf](inputs/Vinton_Sub_Culvert_Field_Sheets.pdf) · PDF, 649 KB
- [Vinton\_Sub\_Drainage\_Basins.xlsx](inputs/Vinton_Sub_Drainage_Basins.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CS-12\_Vinton\_Sub\_AFE\_26-C-0417.pdf](output/CS-12_Vinton_Sub_AFE_26-C-0417.pdf) · PDF, 43 KB
- [Vinton\_Sub\_Culvert\_Design\_Calcs\_AFE\_26-C-0417.xlsx](output/Vinton_Sub_Culvert_Design_Calcs_AFE_26-C-0417.xlsx) · Excel workbook, 381 KB

CS-12\_Vinton\_Sub\_AFE\_26-C-0417.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CS-12_Vinton_Sub_AFE_26-C-0417.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Deborah,
>
> The design workbook and the CS-12 for all five Vinton Sub sites are done. Every site meets HD-04, Rev. 6 with standard mitered ends. One item at MP 23.78 needs an answer before Samantha has the pipe ends cut.
>
> | MP | Q25 / Q100, cfs | Pipe | Wall, in | Length, ft | Grade | HW/D, 25-yr / 100-yr | Riprap | What set the size |
> |---|---|---|---|---|---|---|---|---|
> | 8.37 | 39 / 57 | One 42 in | 0.079 | 52 | 1.31% | 0.84 / 1.09 | R-1, 14 ft | 25-yr headwater |
> | 11.92 | 105 / 155 | One 60 in | 0.079 | 84 | 1.38% | 0.90 / 1.21 | R-1, 20 ft | 25-yr headwater |
> | 15.06 | 279 / 449 | Two 72 in | 0.109 | 58 each | 0.76% | 0.85 / 1.16 | R-1, 24 ft | 100-yr headwater |
> | 19.41 | 64 / 96 | One 66 in | 0.079 | 112 | 3.91% | 0.60 / 0.75 | R-2, 33 ft | Opening rule (4.3) |
> | 23.78 | 122 / 184 | One 66 in | 0.079 | 66 | 0.32% | 0.94 / 1.25 | R-1, 22 ft | 25-yr headwater |
>
> The 42 in pipe is 2-2/3 x 1/2 corrugation; the rest are 3 x 1.
>
> **Worth checking first**
> - **MP 15.06:** The basin is 216.4 acres, so the flows are by TR-55. No single pipe works: 78 in and smaller fail headwater, and 84 in and larger fail cover.
> - **MP 19.41:** A 48 in pipe would carry the water, but the new opening cannot be less than the 22.0 sq ft stone box. The cut is over 20 ft deep, so the shoring or slopes need a PE's design.
> - **MP 23.78:** A same-size 60 in replacement fails the 25-year limit. The surveyed fall is 0.21 ft against a minimum of 0.20 ft, so the crew has almost no room on grade.
>
> **Questions**
> 1. Which way does the 20 degree skew run at MP 23.78? The field sheet doesn't say. Jason should confirm before the ends are cut and before layout. Size and length don't change.
> 2. How high does the ditch at MP 23.78 back up? I used normal depth for tailwater, as HD-04 requires. The pipe still passes unless water at the outlet stands above about 850.5 in the 25-year storm or 851.9 in the 100-year. The June 2024 high water mark is 853.9, but the sheet doesn't say which side of the track it was on.
> 3. How wide should the riprap aprons be? HD-04 gives only length, rock size and thickness, so the CS-12 shows no width. Hector's crews will need one.
>
> **The workbook**
> - Each site has its own sheet, from drainage area to wall thickness and then outlet protection. The next smaller size is worked beside the selected one.
> - Sizes update if you change an input. The CS-12 remarks are typed, so reread them after any change.
> - I checked all 110 trial sizes against a separate calculation, and they agree.
>
> On the CS-12, I added two general notes (riprap sizes and pipe placement). The prepared line has Adaeze's name and July 23, so please correct it if that's wrong. The checked and approved lines are blank.
>
> Files are in output/:
> - Vinton_Sub_Culvert_Design_Calcs_AFE_26-C-0417.xlsx
> - CS-12_Vinton_Sub_AFE_26-C-0417.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. An independent recalculation gave the same flows, pipe sizes, lengths, wall thicknesses and outlet protection at all five sites. The schedule is complete, and its remarks give purchasing and crews the site warnings they need.
- **Nothing** (counts). An independent recalculation gave the same pipe sizes, lengths, wall thicknesses and outlet protection at all five sites. The workbook shows each smaller size failing, and the schedule gives buyers and crews what they need.
- **Nothing**. Pipe sizes, lengths, wall thicknesses and outlet protection follow the railway's standard and the survey. The workbook shows each next smaller size failing, and the one-page schedule gives buyers and crews what they need.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All five culverts are sized correctly to the railway's standard, with working formulas that show the next smaller pipe failing. The one-page schedule matches the calculations and gives the purchasing and field crews the site warnings they need. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | All five pipe sizes, flows, headwaters and wall gages are right, and live formulas show exactly why the next smaller size fails. | All five pipes are correctly sized by live formulas, with each next smaller size shown failing and the governing rule named. | All five pipe designs are right, and live formulas trace each from drainage area to wall thickness, with the next smaller size shown failing. |
| What holds it back | The schedule's remarks are dense blocks of small text, so crews must dig for the most urgent instruction at each site. | The schedule's remarks are dense small-type paragraphs, so crews must dig for the key site warnings. | The schedule's remarks are dense small-type paragraphs, so crews must dig for the key instruction at each site. |
| Why this grade | My independent recalculation matched its flows, sizes, lengths and headwaters at all five sites. The manager can trace every step, the buyer can order from the schedule, and crews get practical site warnings most engineers would partly miss. | Sizes, lengths, wall thicknesses and outlet protection follow the railway's standard with no significant error found. The manager can trace every step, and the one-page schedule is ready to order from, with useful site warnings. | My independent recalculation of headwater, length, grade and outlet velocity matched at all five sites. It handles the special cases correctly, and the order sheet warns crews about fiber, siding notice, deep excavation and unknown skew direction. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All five pipes are correctly sized to the railway's standard, the calculations can be followed and checked, and the schedule is ready to order from. The open site questions are clearly flagged and do not change pipe size or length.
- **Nothing** (counts). Pipe sizes, lengths, wall thicknesses and water levels agree with an independent recalculation and the railway's standard. The order form is complete, and the few facts missing from the field sheets are clearly flagged.
- **Nothing**. My separate recalculation matched the pipe sizes, lengths and water levels. The schedule is complete enough to order from, and its remarks tell crews what to watch for, including the one survey detail still to confirm.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All five culverts are sized correctly to the railway's standard, the workbook recalculates properly, and the schedule gives buyers and crews what they need. It also flags the unknown skew direction and missing riprap width. No mistakes were found.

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
| What it does best | All five pipe sizes are right under the railway's standard, with live formulas showing each site's next smaller size failing and why. | Every site is traceable by live formulas from drainage area to wall thickness, with the next smaller size shown failing beside the chosen one. | Every site traces from drainage area to wall thickness in live formulas, with the next smaller pipe shown failing beside the chosen one. |
| What holds it back | Riprap apron width and the skew direction at MP 23.78 stay open, and the width gap is not flagged on the schedule itself. | The schedule's remarks are dense small print, and crews still lack an apron width and the skew direction at MP 23.78. | Schedule remarks are dense small type, and riprap apron width and the skew direction at MP 23.78 are left for others to settle. |
| Why this grade | My independent recalculation matched the headwaters, cover and pipe sizes. The site traps were caught, the order sheet gives crews practical warnings, and the open questions are honest. Few engineers would deliver this complete and checkable in four days. | All five pipes are sized correctly to the railway's standard, including the tricky two-barrel and stone-box sites. The manager can check it easily, the buyer can order from it, and the real open questions are flagged. | Pipe sizes, lengths and walls follow the railway's standard with no important error found. The harder sites are handled correctly, crews get useful site warnings, and the manager is told plainly what still needs an answer before ordering. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read the brief, HD-04 Rev. 6, the five field sheets (including sketches), the basin export and the blank CS-12, then sized all five sites with my own code before comparing.
- Hydrology: areas, weighted C/CN, Tc, Rational flows and TR-55 at MP 15.06 all agree. My Q100 at MP 15.06 is 448.2 cfs against 448.5; the gap is only the Manning constant, 1.486 against 1.49.
- Hydraulics: inlet and outlet control, tailwater, HW/D, headwater elevations and governing control agree to rounding for the selected and next smaller sizes at every site.
- Size selection: 42 in, 60 in, two 72 in, 66 in and 66 in all confirmed as the smallest that pass 4.1 to 4.4. MP 15.06 singles all fail as stated.
- Length, grade, cover, opening and barrel spacing recomputed, including the 20 degree skew at MP 23.78. All agree.
- Wall thickness: E-80 load, ring compression, corrosion loss and flexibility recomputed. The specified gages are the thinnest that pass.
- Outlet velocity, riprap class and apron length recomputed against Table 8. All agree.
- Tailwater limits in the message for MP 23.78 (850.5 and 851.9) reproduced independently.
- Workbook inputs compared with the source files: basin cover and flow path sheets match cell for cell, and the HD-04 tables and field data match the PDFs.
- Formula patterns compared across the five site sheets: consistent, with no hardcoded results. The depth solver proofs are within 0.0002 of 1.
- Recalculated in LibreOffice with changed areas, skew, limits and inlet constants. Sizes, walls and lengths updated as claimed.
- CS-12 PDF is 11 x 17 and legible, with all five sites filled in and checked and approved lines blank. Its figures match the workbook and its remarks match the field sheets.
- Upstream on the north side is supported by the sketches, which look east with the upstream toe on the left. The OSHA over-20-ft PE rule is stated correctly.

Inspector 2:

- Recomputed areas, weighted C/CN, Tc, Q25 and Q100 for all five basins from the GIS export: all match, including TR-55 at MP 15.06 (216.4 ac, over 200). My TR-55 flows were within about 1 cfs, the gap coming from how Table 4 is interpolated.
- Recomputed inlet and outlet control headwater (HDS-5, HD-04 Table 5 constants) for each size up to the selected one at every site: same selected sizes, same HW/D, same control.
- Confirmed the next smaller size fails at each site for the reason given. At MP 15.06 no single barrel works.
- Recomputed length (including the 20 degree skew), rounded grade, cover, freeboard and opening against 4.1 to 4.6: all match and pass.
- Recomputed E-80 ring compression, corrosion loss, buckling and flexibility: 0.079 in walls (0.109 in at MP 15.06) are the thinnest that pass.
- Recomputed outlet velocity, riprap class and apron length: all match. The 8.2 against 8.1 ft/s at MP 11.92 comes only from using 1.49 or 1.486 as the Manning constant.
- Checked the typed HD-04 tables, field data and basin/flow-path copies in the workbook against inputs/: no differences found.
- Changed inputs in copies of the workbook and recalculated: method, size and wall follow as claimed. The only errors were in the 'next smaller' comparison when 36 in, the smallest size, is selected, which happens at none of these sites.
- Checked the CS-12 PDF: 11 x 17, all five sites, readable, checked and approved lines blank, values agree with the workbook. Remarks agree with the field sheets, including north as the upstream side on the section drawings.
- Checked the message's MP 23.78 tailwater limits (850.5 and 851.9), high water mark (853.9) and least fall (0.20 ft): all correct.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

One of them had the list of confirmed mistakes from the first grading and did not see the covering note:

- **Gemini 4 Hydrogen (Google): nothing**. All five culvert designs follow every rule in the company standard without calculation error, the spreadsheet formulas work cleanly, and the 11-by-17 schedule accurately covers all pipe ordering and field construction details.

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. The workbook and CS-12 are complete and internally consistent: all five sites meet HD-04 Rev. 6, the schedule matches the calculations, and the remaining field questions are clearly flagged without changing the design.
- **Muse Ember (Meta): nothing**. Pipe sizes, flows, lengths, headwaters, wall thicknesses and riprap all meet HD-04, with the next smaller size shown failing, and the 11x17 CS-12 is complete for ordering. The flagged skew, backwater and apron-width questions are field/manager decisions already raised in the covering note and do not change the design or pipe order.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Design flows Q25/Q100, cfs: MP 8.37 = 39/57 (23.0 ac, C 0.343, Tc 19.6 min); MP 11.92 = 105/155 (63.2 ac, C 0.370, Tc 24.1); MP 15.06 = 279/448 (216.4 ac, over 200 ac so TR-55, CN 73, Tc 70 min = 1.17 h, runoff 2.64/4.11 in); MP 19.41 = 64/96 (42.8 ac, C 0.286, Tc 16.9); MP 23.78 = 122/184 (112.4 ac, C 0.388, Tc 53.7). Rational sites include Cf 1.10 and 1.25.
   - The work **agrees**
2. MP 8.37: one 42 in pipe, 2-2/3 x 1/2, 14 ga (0.079 in), 52 ft, 1.31%. HW25 about 2.95 ft (el 787.6, 0.84 D), HW100 about 3.8 ft (el 788.4, 1.09 D), inlet control; cover 4.93 ft. A 36 in fails both events (about 1.08 D and 1.78 D). Outlet about 7.1 ft/s, R-1 riprap, 14 ft apron.
   - The work **differs, and the work is right**: Only velocity differs: 6.8 not 7.1 ft/s; HD-04 3.5 uses normal depth under inlet control. Riprap unchanged.
3. MP 11.92: one 60 in pipe, 3 x 1, 14 ga, 84 ft (40 ft roadbed with siding), 1.38%. HW25 about 4.5 ft (el 805.7, 0.90 D), HW100 about 6.1 ft (el 807.2, 1.21 D); cover 7.86 ft. A 54 in fails (about 1.07 D and 1.74 D). Outlet about 8.8 ft/s, R-1, 20 ft apron.
   - The work **differs, and the work is right**: Only velocity differs: 8.2 not 8.8 ft/s; HD-04 3.5 uses normal depth under inlet control. Riprap unchanged.
4. MP 15.06: two 72 in pipes, 3 x 1, 12 ga (0.109 in), 58 ft each, 0.76%. HW25 about 5.1 ft (el 823.4, 0.85 D), HW100 about 7.0 to 7.1 ft (el 825.3 to 825.5), about 2.6 to 2.7 ft below base of rail; outlet control; cover 3.89 ft. No single works: 78 in and smaller fail headwater, 84 in has 2.89 ft cover and larger have less. Twin 66 in fails the 2.0 ft freeboard at 100-yr (about 8.3 ft against 7.67 ft allowed). 14 ga fails at about 18,500 psi against 16,500. Outlet about 8.0 ft/s, R-1, 24 ft apron, 3 ft clear between barrels.
   - The work **agrees**
5. MP 19.41: one 66 in pipe, 3 x 1, 14 ga, 112 ft, 3.91%. Headwater alone would allow a smaller pipe (48 in on HDS-5 inlet control, about 0.96 D; 54 in if an entrance-critical-depth check is added), but the existing 4.0 x 5.5 ft box gives 22.0 sq ft and a 60 in has only 19.6, so the opening rule sets 66 in (23.8 sq ft). HW25 about 3.3 ft (el 775.7), HW100 about 4.1 ft (el 776.5); cover 17.97 ft. Outlet about 10.5 ft/s, R-2, 33 ft apron.
   - The work **agrees**
6. MP 23.78: one 66 in pipe, 3 x 1, 14 ga, 66 ft (length divided by cos 20 deg), 0.32%. Outlet control: HW25 about 5.15 ft (el 851.2, 0.94 D), HW100 about 6.9 ft (el 852.9, 1.25 D), 4.0 ft below base of rail; tailwater 3.45/4.22 ft; cover 5.48 ft. A 60 in fails (about 1.10 D and 1.59 D). Outlet about 7.8 ft/s, R-1, 22 ft apron.
   - The work **agrees**
7. Wall stress after 0.040 in corrosion, against 16,500 psi allowable: about 11,100 (MP 8.37), 11,700 (11.92), 10,300 (15.06), 12,900 (19.41) and 14,700 (23.78). 16 ga fails at every site (18,200 to 30,400 psi). Flexibility factor is within limits everywhere.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
