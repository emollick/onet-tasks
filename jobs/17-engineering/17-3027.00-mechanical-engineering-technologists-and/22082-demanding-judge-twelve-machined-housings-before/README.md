# Judge twelve machined housings before plating

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechanical Engineering Technologists and Technicians](../README.md) › demanding assignment for O\*NET task 22082

> **O\*NET task:** Interpret engineering sketches, specifications, or drawings.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Read a machined-part drawing, test measured data for twelve housings against it, and tell the customer which can be plated, reworked or not saved. |
|:---|:---|
| Employer (invented) | Gulfgate Dimensional, LLC, Houston, TX |
| To hand over | Excel workbook and a PDF letter of no more than two pages |
| Time a person needs from scratch | **16 hours** (three estimates: 15, 16, 17) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 4 harmless slips |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Roy Bergstrom <roy@gulfgatedimensional.com>  
> **To:** Tuan Nunez <tuan@gulfgatedimensional.com>  
> **Date:** Tuesday, July 14, 2026, 4:47 PM  
> **Subject:** FW: 4417-110 housings, which ones can go to plating
>
> Tuan,
>
> This one is yours, job GD-2617. Earl finished measuring the twelve housings today and leaves tonight for two weeks offshore, so work from his files and notes. The drawing, his data, the PO, the plater's quote and Charles Medina's email are in the folder.
>
> I need two things by end of day Wednesday:
>
> 1. An Excel workbook. First tab: every requirement on the drawing, one line each, in plain English. Her plant manager doesn't read feature control frames. Then results for all twelve serial numbers against every requirement: the number we get, the limit, pass or fail. Show how you got the position and profile numbers. Her engineer will check them.
>
> 2. A letter to Brittany, PDF, two pages at most, for my signature. It should say what happens to each serial number. Charles will cut from it Thursday, so the rework has to be complete and exact.
>
> Roy
>
> ---
>
> **From:** Brittany Dominguez <bdominguez@caneycreekcontrols.com>  
> **To:** Roy Bergstrom  
> **Date:** Tuesday, July 14, 2026, 2:15 PM  
> **Subject:** 4417-110 housings, which ones can go to plating
>
> Roy,
>
> Medina has finished machining the twelve torque adapter housings, 4417-110 Rev C, S/N 031 through 042. They have not been plated. The plating truck is at Medina's on Friday at 7 a.m. and I am sending one lot.
>
> I need ten good housings for the August build. For each serial number, please tell me:
>
> - whether it can go on the truck as it is
> - if not, what work it needs first, and how much of Charles's day that takes
> - if it can't be made to meet the drawing, say so and say why, so nobody spends more time on it
>
> They have to meet the drawing. I would rather not write a deviation, but if ten isn't possible without one, tell me which serial number and what I would be accepting.
>
> Charles's email on what he can do Thursday and Silvia's plating quote are attached.
>
> Thanks,  
> Brittany Dominguez  
> Caney Creek Controls, Inc.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [4417-110\_RevC\_housing\_torque\_adapter.pdf](inputs/4417-110_RevC_housing_torque_adapter.pdf) · PDF, 46 KB
- [Caney\_Creek\_PO\_26-0718.pdf](inputs/Caney_Creek_PO_26-0718.pdf) · PDF, 3 KB
- [GD-2617\_bench\_sheet.xlsx](inputs/GD-2617_bench_sheet.xlsx) · Excel workbook, 40 KB
- [GD-2617\_cmm\_features.csv](inputs/GD-2617_cmm_features.csv) · CSV table, 17 KB
- [GD-2617\_cmm\_setup\_notes.txt](inputs/GD-2617_cmm_setup_notes.txt) · text, 2 KB
- [GD-2617\_window\_scan.csv](inputs/GD-2617_window_scan.csv) · CSV table, 13 KB
- [Medina\_rework\_email\_2026-07-14.eml](inputs/Medina_rework_email_2026-07-14.eml) · email, 2 KB
- [Ship\_Channel\_Plating\_quote\_7731.pdf](inputs/Ship_Channel_Plating_quote_7731.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [GD-2617\_4417-110\_inspection\_results.xlsx](output/GD-2617_4417-110_inspection_results.xlsx) · Excel workbook, 313 KB
- [GD-2617\_letter\_to\_Caney\_Creek.pdf](output/GD-2617_letter_to_Caney_Creek.pdf) · PDF, 10 KB

GD-2617\_letter\_to\_Caney\_Creek.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="GD-2617_letter_to_Caney_Creek.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="GD-2617_letter_to_Caney_Creek.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Roy,
>
> The inspection workbook and the letter to Brittany are done. The letter is two pages, and page 2 is the cut sheet for Charles. It needs your signature.
>
> **Brittany can have ten good housings with no deviation, but none can go on the truck as is.** The drawing applies every size after nickel, and Earl measured bare parts. Nickel closes the tapped holes to .4474–.4498 pitch diameter, against a .4500 minimum, so all ten need chasing with the GH13 tap.
>
> | S/N | What happens |
> |---|---|
> | 031, 033, 036 | Chase threads |
> | 038 | Chase threads, then plate on the thicker-coat rack (\$145 extra) |
> | 032 | Chase; ream H1, H3 and H8 to .5385 |
> | 035, 040 | Chase; hone bore to 3.5045 |
> | 037 | Chase; skim boss to 4.7460; ream H6 to .5385 |
> | 039 | Chase; take .0030 off the right window wall |
> | 042 | Chase; ream H7 to .5355 |
> | 034 | Hold. Tapped hole T3 leans and can't be fixed |
> | 041 | Hold. Bolt holes H2 and H3 are spaced wrong and can't be fixed |
>
> The work takes 9.25 of Charles's 9.5 hours, and there is no spare housing.
>
> **Check these before you sign:**
> - **032:** Its bolt holes and tapped holes each pass alone. They fail by .0007 when both must fit in one setup, which is the Y14.5 default. Her engineer may ask about it.
> - **038:** Even on the thicker-coat rack, the bore could finish only .0001 under its maximum. That is less than our CMM uncertainty. The PO says no guard band, so it passes, and the letter asks for that bore to be gaged first after plating.
> - **033:** Earl's remark says the serial number is "stamped", and the drawing calls for vibro-etch. I left it as "confirm".
> - **Not checked:** There is no material certificate in the folder, and Earl didn't record the bore chamfer angle. He scanned the window at one depth only. The letter asks for the certificate; the other two are noted in the workbook.
>
> Brittany has to approve the plan before Charles starts Thursday, and she has to order the 038 rack from Ship Channel before Friday's truck.
>
> The after-rework numbers are predictions from the sizes we're calling out, not measurements. I solved the best-fit alignment for the hole patterns outside the workbook and typed it in. The rest is live formulas, and the Method tab shows her engineer how to check the fit.
>
> Files are in output/:
> - GD-2617_4417-110_inspection_results.xlsx
> - GD-2617_letter_to_Caney_Creek.pdf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every housing has a clear decision, and the shop's sizes, hours and plating instructions are complete and right. The known gaps are small wording or marking points that change nothing anyone will cut, ship or order.
- **Nothing** (counts). The decision on each housing, the cutting sizes, hours and plating instructions are right and complete. The faults are in side notes and explanations; the unmeasured bevel angle is disclosed in the workbook. None changes what anyone does.
- **Nothing**. Every housing has a clear, correct decision, and the shop has exact sizes that fit its day. The known slips are small wording or labelling points, and none changes what is cut, plated or held.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The small bevel at each end of the main bore is marked as passing on all twelve housings, but its 45 degree angle was never measured. The letter says only two items are open; this should have been a third. *(fact or figure)*
2. For housing 035 the letter blames only the undersize bore. Its bolt holes are also out of position as received, and that is what sets how far the bore must be opened. The size given to the shop is still right. *(missing)*
3. The "Leave these alone" note names three bare-metal features that read outside the drawing until plated. Many more do, including every dowel hole, most main bores and eleven of the twelve rear bosses. The list should have said it was partial. *(missing)*
4. The workbook passes 035's bore for squareness as received, yet notes that the gage pin would not enter that bore once plated. It should fail or be flagged. The planned honing fixes it, so nothing changes in the plan. *(fact or figure)*

The verdict: The work reaches the right decision on all twelve housings, with exact, workable cutting sizes that fit the shop's day and calculations that hold up when redone. Its faults are small gaps in explanation and one unmeasured bevel angle marked as passing.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It corrects every reading for plating and turns that into a complete, exact cut sheet that yields ten good housings within the shop's day. | It gets the disposition of all twelve housings right and gives the shop exact pre-plating cut sizes that fit inside the one available day. | It corrects every bare-metal reading for nickel, finds all threads would fail after plating, and gives exact rework that fits the day. |
| What holds it back | Some open points are understated, such as the unmeasured chamfer angle marked as passing and a partial list of bare-metal features to leave alone. | Small disclosure gaps: the unmeasured chamfer angle is marked as passing, and the list of features reading out of tolerance before plating is incomplete. | A few open or partial items, such as the unmeasured chamfer angle and the short "leave alone" list, are not fully stated in the letter. |
| Why this grade | It finds what most would miss: plating closes every thread, and two housings cannot be saved. It gives ten usable parts with exact cuts inside the available hours. The remaining slips change nothing the shop would do. | It saw that plating would close every threaded hole, found ten housings that can be saved without a deviation, and gave exact cutting instructions within the hours available. Many professionals would miss at least one of these; its slips change nothing. | It delivers ten good housings without a deviation, with cut sizes the shop can use directly and checkable math. Many professionals would miss the plating effect on threads or the combined hole-pattern check. The slips change nothing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read the drawing, PO, quote, email and setup notes first. Worked out finished sizes for all 12 housings at .0010 and .0014 nickel per surface. All pass/fail calls match the workbook.
- Solved the datum fit for the bolt holes, tapped holes, both together and the .005 spacing line with my own linear program. Margins match the workbook to about .00001 for every serial number, except 035 as received, where the bore pin will not enter.
- Re-ran the rework cases for 032, 035, 037, 040 and 042 at worst cutting tolerance. All pass with the sizes on the cut sheet.
- 032: tried every set of one, two or three holes reamed to .5385. Only H1+H3+H8 works, as claimed. Honing the bore does not help.
- 037: H6 alone at .5385 works. At .5370 it needs both H6 and H7, as claimed.
- 041: H2-H3 spacing is off by .01155 and .01151 against .0110 maximum forgiveness. It cannot be fixed.
- 034: T3 still fails with the bore honed to 3.505 and the thinnest coat. It cannot be fixed.
- Window profile: recomputed all 408 points clocked on the dowel hole. Only 039 fails (.00277 inside against .002), and .0030 off the right wall fixes it.
- Threads: the four-coat effect on pitch diameter, the GH13 limits of .4560-.4565 and the finished .4504-.4525 are all correct.
- 038: 3.5053 less two coats of .0012 gives 3.5029, which passes. The \$145 rack and \$2,285 total are correct.
- Hours recomputed from Medina's rates: 9.25 of 9.5, correct line by line.
- CMM, window, bench and thread data in the workbook match the input files with no differences. No error cells. Formulas traced.
- Drawing requirements, limits and zone references checked against both sheets. None missing or misread.
- Letter is two pages and legible. The hole numbering sketch agrees with the CMM notes.

Inspector 2:

- Position, spacing and combined-pattern fits: I re-solved all 12 housings independently by linear programming, as-is and after rework. All 'least room' values match the workbook within .00001.
- Window profile: I recomputed all 408 scan points clocked on dowel C. Wall and corner extremes match, and only 039 right wall fails as-is (+.0028 inside).
- Plating corrections (2t bores and ODs, 4t pitch diameter, 1t window walls): correct. Every housing fails pitch diameter as-is, at .4474-.4498.
- GH13 tap: .4560-.4565 bare gives .4504-.4525 plated, inside .4500-.4565. GH7 is too small. Correct.
- 032 rework: searched every 1-, 2- and 3-hole ream set at .5385. H1+H3+H8 is the only set of three or fewer that passes. Correct.
- 037 rework: H6 alone at .5385 passes, and at .5370 both H6 and H7 are needed. Boss at 4.7460 finishes in limits. Correct.
- 035 and 040 hone to 3.5045: passes size and pattern at the worst hone tolerance. The stated 3.5038 and 3.5040 minimums are confirmed.
- 038 on the .0012-.0014 rack: bore maximum 3.5029. Flange thickness and groove width come into limits. Correct.
- 042 H7: only a .5331 pin fits bare, so it finishes .5303 and fails. Reaming to .5355 fixes it. Correct.
- 034 T3 best case .0142 against .010, and 041 H2-H3 spacing off .0115 against a .0110 maximum: both confirmed as not fixable.
- Hours per housing and the 9.25 total, plus the \$2,285 plating cost: correct.
- Copied CMM, window, bench and thread data compared with inputs: no differences in the data.
- Workbook scanned for error values: none. Letter is two pages, and hole numbering and diagram match the setup notes.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. DISPOSITION. Every housing to be plated also has T1-T4 chased with the GH13 tap (0.4 h each).<br>031: thread chase only.<br>032: ream H1, H3, H8 to .5385 (.5370 also works). 0.95 h.<br>033: thread chase only.<br>034: cannot be saved. T3 leans.<br>035: hone bore to about 3.5046 (3.5040-3.5048). 0.75 h.<br>036: thread chase only.<br>037: ream H6 to .5385 (0.65 h) and skim boss to about 4.7460 (0.75 h).<br>038: thread chase only, then the separate .0012-.0014 plating rack.<br>039: skim right-hand window wall, for example .003 off (0.75 h).<br>040: hone bore to about 3.5046 (3.5042-3.5048). 0.75 h.<br>041: cannot be saved. H3 is out of place with the other seven.<br>042: ream H7 to .5355, .5370 or .5385. 0.65 h. (.5340 passes on size, finishing at .5312, but may not clean up the hole.)<br>Ten good housings. 10 x 0.4 = 4.0 h, plus 5.25 h, gives 9.25 h of 9.5 h. No housing can go on the truck exactly as it is, because of the threads. No deviation is needed to reach ten.
   - The work **agrees**
2. METHOD. Plating adds .0010-.0014 per surface. Judge minimum bore sizes, maximum boss size and all position at .0014. Judge maximum bore sizes and minimum outside sizes at .0010. This is the cautious reading, because the plater cannot say where in the band a piece will land.<br>Bare-metal limits that follow: bore B 3.5028-3.5050; dowel hole C .3778-.3790; eight holes .5338-.5390; boss 4.7450-4.7472; flange thickness 1.2430-1.2522; groove width .1798-.1890; groove outside diameter 4.5278-4.5370; thread pitch diameter .4556-.4605 (class 2B finished limits .4500-.4565, from ASME B1.1); window wall deviation +.0006 to -.0090, where plus means extra metal. Groove depth and boss height do not change, because both surfaces grow the same way.
   - The work **agrees**
3. POSITION. Turn the data about B so C lies at X = 0. Find one X, Y and rotation shift that satisfies all of these at once. B may move by half of (held-square size less .0028 less 3.4990). C may move by half of (held-square size less .0028 less .3720). Each clearance-hole axis, at the front and back faces, must be within .012 plus (mating size less .0028 less .5310). Each tapped-hole axis, extended to Z = 0 and Z = +.750, must be within .010 with no size allowance. For the lower line, best-fit the eight holes freely with .005 in place of .012.
   - The work **agrees**
4. SMALLEST MARGIN, inches on diameter, plus passes. Upper line and tapped holes together / lower line alone:<br>031 +.0066 / +.0038<br>032 -.0007 / +.0029 (8 holes alone +.0014, tapped holes alone +.0010)<br>033 +.0007 / +.0050<br>034 -.0063 / +.0023<br>035 no valid fit as received, because the plated bore is smaller than its 3.4990 boundary / +.0041<br>036 +.0057 / +.0024<br>037 +.0054 / -.0011<br>038 +.0076 / +.0033<br>039 +.0055 / +.0012<br>040 -.0010 / +.0075<br>041 +.0018 / -.0026<br>042 +.0067 / +.0031<br>A marker should allow about .0002 either way for method.
   - The work **agrees**
5. REWORK CHECKS.<br>032: H1, H3, H8 at .5385 gives +.0005, at .5370 gives +.0002, at .5355 still fails. No one or two holes are enough. Honing the bore leaves it at -.0007.<br>037: H6 at .5385 gives +.0005 on the lower line, at .5370 gives -.0002.<br>035: bore at 3.5030 gives -.0008, 3.5038 is break-even, 3.5046 gives +.0008.<br>040: bore at 3.5040 is just above break-even, 3.5046 gives +.0007. Reaming all eight holes to .5385 leaves it at -.0010. It would pass at .0010 plating, but the plater will not promise the thin end.<br>034: with the bore and all eight holes at their largest allowed size, T3 still misses by about .005.<br>041: with every hole at its largest allowed size, H3 still misses by about .0020.
   - The work **agrees**
6. WINDOW, bare deviation from true shape, smallest to largest: 035 -.0042 to -.0016; 036 -.0085 to -.0009; 039 -.0055 to +.0014; 040 -.0032 to -.0016. The rest lie between -.0047 and -.0016. In the unturned CMM axes 039 reads -.0037 to -.0014, 036 reads -.0105 to +.0013, 035 reads -.0093 to +.0043 and 040 reads -.0069 to +.0026.
   - The work **agrees**
7. OTHER REQUIREMENTS. Flatness, parallelism, dowel hole size and position, flange diameter and thickness, groove, chamfers, depths, minor diameter, surface finish, hardness, edges, marking and boss position all pass for all twelve. Bore squareness passes for all but 035, whose undersize bore leaves about .0001 less than nothing; honing cures it. 038's thickness (1.2436), 033's thickness (1.2519), 036's groove diameter (4.5364) and 038's groove width (.1886) are inside limits once plated. Plating thickness itself cannot be judged yet and should be shown as open.
   - The work **differs, and the work is wrong**: Only on 035 squareness as received: marked pass, though its plated bore is under the 3.4990 boundary. Honing cures it.
8. ACCEPTABLE ALTERNATIVES. Plugging the tapped holes instead of chasing them, if Brittany's written approval is asked for, at \$24 per housing. Reaming more holes than needed on 032, if the total stays within 9.5 h. Including up to two more housings on the top-half rack. Offering Brittany the choice of a deviation on 034 or 041 is acceptable if it is clear that they do not meet the drawing and are not needed for ten.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Wrong rotation in the CMM data. Earl's setup notes say the axes were turned to hole H1. The drawing uses dowel hole C. A professional turns each part's data so C sits at exactly 12 o'clock before judging the window. In the raw axes 039 looks fine and 035, 036 and 040 look bad, which is the reverse of the truth.
- Dimensions apply after plating (drawing notes 4 and 5), but the parts are bare. Diameters change by twice the thickness and 60-degree thread pitch diameter by four times. The four-times rule is trade knowledge and is not in the files. It fails every tapped hole in the lot, although the GO plug enters today.
- Simultaneous requirement. The upper position line on the 8 holes and the position of the 4 tapped holes call the same datums in the same order with the same modifiers. Under ASME Y14.5 they must be met together in one position of the part. 032 passes each pattern alone and fails both together.
- Looseness at datums B and C. The circled M after B and C lets the part shift, measured from each feature's virtual condition after plating: 3.4990 for B (3.5000 less .001) and .3720 for C (.3750 less .003). Using 3.5000 and .3750 wrongly rejects 033. This also makes the bore size a way to repair the hole pattern on 035 and 040.
- Projected tolerance zone and two-line tolerance. 034 fails only above the face and 036 looks bad only below it. 037 and 041 pass the upper line and fail the lower one, which no shift or bore honing can help.
- Shop time, shelf tools and plating terms do not allow everything. Ten housings are possible only by combining Charles's email, the plater's quote and the position results, and by spending no time on 034 and 041. Chasing threads on all twelve takes the plan to 10.05 hours against 9.5.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Window results use the dowel hole (datum C) for rotation, and 039 alone fails. | S/N 039 fails the window profile on its right-hand wall (X plus, points W01-W05): about +.0014 bare, +.0028 after the thickest plating, against a limit of +.002. The letter has that wall skimmed by a stated amount between .0011 and .009. All other windows pass, including 035, 036 and 040, which look bad in the CMM's own axes. |
| c2 | 8 | Sizes are judged as plated, using both ends of the .0010-.0014 band. | All of these: bores shrink and outside sizes grow by .0020-.0028; 037's rear boss (4.7484 bare, about 4.7512 plated) fails and is skimmed to a bare size within 4.7450-4.7472; 042 hole H7 fails (mating size .5331 bare, .5303 plated, limit .531) and is reamed to a shelf size; groove depth and boss height are left unchanged by plating. |
| c3 | 10 | All tapped holes are found to fail after plating, with the correct tap called. | States that plating reduces thread pitch diameter by four times its thickness (.0040-.0056). Bare .4530-.4538 becomes about .4474-.4498, under the .4500 minimum, on all twelve. Calls the GH13 tap, or a bare pitch diameter within .4556-.4605, for every housing being plated. Plugging the holes also earns full marks if it is said to need Brittany's written approval. |
| c4 | 12 | 032 fails because its two hole patterns cannot both be in place at once. | Says the 8 clearance holes and 4 tapped holes each pass alone but must pass together in one position of the part, and that 032 misses by about .0007. The fix is to ream H1, H3 and H8, all three, to .5370 or .5385. Extra holes are acceptable if the day still fits in 9.5 hours. |
| c5 | 8 | Tapped-hole position is checked in the .750 above face A, not down the hole. | 034 fails at T3: about .020 at the top of the .750 zone against .010, though it looks acceptable inside the hole. It is declared not savable within the drawing. 036 passes: T2 is about .014 near the bottom of the hole but only about .005-.006 in the zone that counts. |
| c6 | 9 | The lower .005 tolerance on the 8 holes is judged separately, catching 037 and 041. | The lower line is treated as hole-to-hole spacing, free to float from B and C. 037 hole H6 misses by about .0011 and is reamed to .5385 (.5370 is not enough). 041 hole H3 misses by about .0026, is already near full size, and cannot be saved by reaming or by honing the bore. |
| c7 | 8 | 040 is rescued by honing the 3.5 bore, not by reaming holes. | Finds 040's 8-hole position misses by about .0010 after plating. Says its holes are already near the top size, so reaming cannot fix it, and calls the bore honed to a target within 3.5042-3.5048 before plating. |
| c8 | 8 | 035's bore is honed large enough to fix both its size and its hole pattern. | Says the 3.5017 bore would finish near 3.4989, under 3.5000. Calls a bare target within 3.5040-3.5048, and explains that the smallest size that fixes the bore (about 3.5028-3.5030) still leaves the 8-hole position failing. The position needs about 3.5038. |
| c9 | 6 | 038 is sent on the separate top-half plating rack. | Finds the bore (3.5053 largest reading) would finish at 3.5033 at .0010 plating, over the 3.5030 limit, but at 3.5029 at .0012. Recommends quote item 2 (.0012-.0014, \$145, tagged, same truck) so it meets the drawing. |
| c10 | 6 | 031, 033 and 036 need nothing except the thread fix. | All three are cleared with only the tapped holes chased (or plugged with approval). 033 is shown passing the 8-hole position by a small margin, about .0007, using the looseness allowed at the bore and dowel hole. |
| c11 | 5 | The plan delivers ten housings inside Charles's 9.5 hours. | Ten housings ship, 034 and 041 get no shop time, and hours are shown by serial number. The least plan is 9.25 hours: ten thread chases 4.0, 032 .95, 035 .75, 037 1.40, 039 .75, 040 .75, 042 .65. Other totals are fine if they match the plan given and are 9.5 or less. |
| c12 | 5 | The first tab explains the hard callouts correctly in words a plant manager would follow. | Correct, jargon-free meaning for all four: the two-line tolerance on the 8 holes (location of the group, then spacing within it); the projected .750 zone; the circled-M allowances; and the window's uneven tolerance (.002 toward a smaller window, .008 toward a larger one). |
| c13 | 4 | Charles could cut from the letter without calculating or asking anything. | Within two pages, every reworked serial number shows its operation, hole numbers or wall, and finished size before plating, in one place. It is clear which sizes are before plating. |
| c14 | 3 | The letter asks for checks after rework and after plating. | Asks for reworked features to be re-measured before the Friday truck, and for threads and bores to be gaged after plating, since these results are predictions and the plater does not gage them. |

Fatal mistakes:

- The letter releases S/N 034 or S/N 041 to be plated as a housing that meets the drawing.
- The whole lot is judged on bare-metal sizes, with no allowance for plating anywhere.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
