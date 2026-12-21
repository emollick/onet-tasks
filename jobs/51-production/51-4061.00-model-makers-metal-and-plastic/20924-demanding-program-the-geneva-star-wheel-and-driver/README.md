# Program the Geneva star wheel and driver

[All jobs](../../../README.md) › [Production](../../README.md) › [Model Makers, Metal and Plastic](../README.md) › demanding assignment for O\*NET task 20924

> **O\*NET task:** Program computer numerical control (CNC) machines to fabricate model parts.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write two ready-to-run CNC milling programs, plus setup sheets and a short explanation, for the moving parts of a large museum model of a film projector. |
|:---|:---|
| Employer (invented) | Upper Falls Model & Exhibit, Rochester, NY |
| To hand over | Two G-code programs (O26201.nc, O26202.nc) and one PDF of setup sheets and notes |
| Time a person needs from scratch | **12 hours** (three estimates: 11, 12, 15) |
| Left for a person after the AI | **10 minutes**, so 98.6% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 8 minutes, 10 minutes, 10 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 24 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket 26-0817-30**  
> **Job:** Erie pulldown model (Lakeshore Museum of Film), star and driver, op 30  
> **Opened by:** Piotr Dominguez  
> **Opened:** Mon 08/17/26, 1:20 PM  
> **Needed:** Wed 08/19/26, end of day  
> **Machine:** VF-2
>
> Hey,
>
> Can you take the programming on the big projector pulldown? Two parts, the star wheel (SW-201) and the driver (DR-202), one op each on the VF-2. Homer has the blanks turned, Kevin has the fixtures done, and Brenda has signed off the housing they go into. Everything's attached.
>
> Marcus runs both Thursday from 3:30 and he's alone after 5, so it has to be load, touch off, go. I'd like the whole thing finished off the machine, not a starting point that he has to fix up at the control. He doesn't have CAM or the prints out there, just your programs and your sheet.
>
> What I need back:
>
> - **O26201.nc**, the star, complete: slots, lock arcs and lands
> - **O26202.nc**, the driver, complete: lock disc, crescent, roller hole, and the crank scale engraved with all the lines and numbers
> - **One PDF** with a setup sheet for each program. Tools and offsets, how the part goes in, any stops, run time, and the sizes Brenda should be checking to. At the end, put a half page or so to me on the calls you made and why, so I can answer for it if Kathryn or Andrew asks.
>
> Post them by hand, script them, whatever you like. I only care about what comes out. Plain text code, ready to load.
>
> The blanks are the only ones we've got plus one spare each, and the truck leaves the 27th, so there isn't room for a do-over. Homer's got enough on his plate.
>
> There's an old program in there (O04417) so you can see how we lay them out. Go by SP-04 for the rest.
>
> Thanks, I owe you a coffee.
>
> Piotr

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DR-202\_driver.dxf](inputs/DR-202_driver.dxf) · CAD drawing (DXF), 15 KB
- [FX-118\_FX-121\_fixtures.pdf](inputs/FX-118_FX-121_fixtures.pdf) · PDF, 39 KB
- [GM-200\_prints.pdf](inputs/GM-200_prints.pdf) · PDF, 75 KB
- [IR-26-0331\_HP-03\_SN2.xlsx](inputs/IR-26-0331_HP-03_SN2.xlsx) · Excel workbook, 9 KB
- [O04417.nc](inputs/O04417.nc) · machine code (G-code), 3 KB
- [RE\_Erie\_pulldown\_model.eml](inputs/RE_Erie_pulldown_model.eml) · email, 2 KB
- [SP-04\_NC\_programming\_standard.docx](inputs/SP-04_NC_programming_standard.docx) · Word document, 37 KB
- [SW-201\_star\_wheel.dxf](inputs/SW-201_star_wheel.dxf) · CAD drawing (DXF), 23 KB
- [VF2\_machine\_sheet.docx](inputs/VF2_machine_sheet.docx) · Word document, 37 KB
- [VF2\_tool\_crib.xlsx](inputs/VF2_tool_crib.xlsx) · Excel workbook, 8 KB
- [WO\_26-0817\_travelers.pdf](inputs/WO_26-0817_travelers.pdf) · PDF, 33 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [O26201.nc](output/O26201.nc) · machine code (G-code), 26 KB
- [O26202.nc](output/O26202.nc) · machine code (G-code), 22 KB
- [WO\_26-0817\_setup\_sheets.pdf](output/WO_26-0817_setup_sheets.pdf) · PDF, 424 KB

WO\_26-0817\_setup\_sheets.pdf (the first 2 of 5 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="WO_26-0817_setup_sheets.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="WO_26-0817_setup_sheets.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Piotr,
>
> Both programs are ready to load, along with a five-page PDF: two pages of setup sheet per part, then your page on the calls. I checked the code on the computer against the prints, fixtures and tool list, but it hasn't been on the machine. The setup sheets have Marcus run it in graphics before he cuts.
>
> **The parts don't match the 5.0000 on the print, on purpose.** Brenda's report puts the serial 2 shafts at 4.9895 apart. That passes the housing, but parts cut to the DXFs would jam by about .007. I moved the boxed sizes with it, as Kathryn's note 2 says to. These parts fit serial 2 only, and Brenda should check to my tables, not the print.
>
> **Before Thursday**
> - **Kevin:** please have him measure the inside edge of the HDPE ring on FX-118, because his print doesn't give it. I scaled it at R1.200, and the cutter goes below the plate as far in as R1.209. If the edge is over R1.205, don't run the star.
> - **Kathryn:** please get her OK on my ±.001 limits for the star's lock arc and slot end centers and the roller hole center. The print gives no tolerance there.
>
> **What Marcus will see**
> - **Order:** the star runs first, on dry air only. The mist is alcohol now, and it cracks acrylic.
> - **Stops:** there is one on each part. He measures, keys in one wear number from a table, and presses start.
> - **Run time:** about 17 minutes for the star and 11 for the driver, calculated, plus setup and the stops.
>
> **What people may ask about**
> - **Andrew:** T8 does more than the slots. Kathryn wants one cutter all the way around, and T8 is the only one that reaches the slot ends past the knob. The other tools do the roughing. T8 takes .007 then .005 a side, except low in the slot ends, where its first pass takes up to about .11, and .17 right at the bottom.
> - **Bench:** the eight horn tips will have a skin of .005 or less on the underside to scrape off. Cutting through there would hit the aluminum fixture plate.
>
> Files are in output/:
> - O26201.nc
> - O26202.nc
> - WO_26-0817_setup_sheets.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 10 minutes | 1 | 2 |
| Without it | 35 minutes | 2 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Both programs cut to the real housing, avoid the fixture and stop for measuring. The wrong chip hint still makes the operator stop and check. The last long cutter's extra cutting is modest, slowed and openly explained.
- **35 minutes** (counts). Both programs are complete and fit the housing as measured. But the star program does heavy clearing with the one cutter Andrew asked to spare, and one check would send Marcus, working alone, after the wrong fault.
  - Add drill holes at the four slot ends so the last long cutter only finishes there, recheck the program, and correct the note to Piotr, or get Andrew's agreement. (30 minutes)
  - Correct the star sheet's height check: a chip under the part makes the plate read deeper, such as -.760, while a high reading means the zero is wrong. (5 minutes)
- **40 minutes**. Both programs are complete, fit the measured housing and give Marcus clear steps. Before Thursday, one fixture size needs measuring, one misleading line needs correcting, and Andrew's request to spare his last long cutter needs settling.
  - Add extra drill holes at the four slot ends so the shop's last long cutter removes less material, or get Andrew's agreement to the heavier cut. (25 minutes)
  - Measure where the plastic ring on the star fixture begins, because the drawing gives no size and the cutter goes below the plate there. (10 minutes)
  - Correct the star setup sheet's height check: a chip under the part makes the plate read deeper, not higher. (5 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The star setup sheet says a plate reading that is too high, such as -.747, means a chip under the part. A chip makes it read deeper, such as -.760. Marcus, working alone, would look for the wrong fault. *(reasoning or advice)*
2. Andrew asked for no roughing with T8, his last long cutter. The program has it clear the lower 40% of all four slot ends in one heavy pass. The note says nothing else reaches, but the T4 drill already works there and could remove more. *(reasoning or advice)*

Slips that would do no harm:

1. The sheet says the skin left under the star's horn tips is .005 or less. By its own height check the gap under the cutter is .005 to .011, film included, so the skin can be thicker. It still scrapes off at the bench. *(fact or figure)*

The verdict: Both programs are complete, correctly resized to the real housing, and clear the clamp and fixture. The setup sheets are clear, but one height check blames a chip for the wrong reading, and the shop's last long cutter does roughing its owner asked to avoid.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It cuts both parts to the housing's measured 4.9895 shaft distance instead of the print's 5.0000, so the star and driver will actually turn together. | It cuts both parts to the housing's measured 4.9895 shaft distance, not the print's 5.0000, so the pair will turn instead of jamming. | It works out the true 4.9895 shaft distance from the inspection report and cuts both parts to it, so the mechanism will not jam. |
| What holds it back | The last long cutter takes a heavy first pass low in the slot ends, and the height check blames a chip for the wrong reading. | The irreplaceable long cutter takes a heavy first pass at the slot ends, against Andrew's request, when the drill could have removed more. | It makes the last long cutter clear leftover stock at the slot ends, against Andrew's request, and the height check names the wrong fault. |
| Why this grade | Both programs are complete and avoid the costly traps: shaft distance, alcohol mist on acrylic, knob collision and wrong reamer. The operator sheet is easy to follow. The cutter risk is mostly disclosed, and the chip advice is a quick correction. | Both programs are complete and avoid traps that would scrap parts: wrong shaft distance, alcohol mist on acrylic, clamp collision. The backwards chip hint and heavy cutter pass are real faults, but neither should spoil the parts. | Both programs are complete and avoid the traps that would scrap parts: wrong shaft distance, alcohol mist on acrylic, knob collision, wrong reamer. Marcus's sheets are clear. The cutter risk is disclosed, and the misworded check still stops him. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Both programs are complete and sized to the actual housing, and the sheets guide a lone operator clearly. The wrong chip hint is harmless: the stated acceptable range still stops him, and he would clean and re-zero anyway.
- **Nothing** (the middle answer). Both programs cut the right shapes, resized correctly to the measured housing, and the sheets let the operator load, measure once and finish. The wrong chip hint sits beside correct pass limits, so a bad setup still gets caught.
- **Nothing**. Both programs cut the right shapes, sized for the actual housing, without hitting the fixtures. The setup sheets are clear enough to run alone. The chip remark names the wrong cause, but the stated limits still catch a bad setup.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **8 minutes**. Reword the plate check on page 1: deeper than -.756 means a chip under the part; higher than -.750 means the zero or blank thickness is wrong. Reissue the PDF.
- **10 minutes** (counts). Reword the check on the star setup sheet: deeper than -.756 means a chip under the part, shallower than -.750 means the zero is off; then reissue the PDF.
- **10 minutes**. Rewrite the plate check on page 1: deeper than -.756 means a chip under the part; higher than -.750 means the zero is wrong or the blank is thin. Reissue the PDF.

### Confirmed mistakes

Mistakes that matter:

1. The star setup sheet says a plate reading that is too high, like -.747, means a chip under the part. It is the reverse: a chip makes the plate read deeper than -.756. The operator, working alone, would look for the wrong fault. *(reasoning or advice)*

Slips that would do no harm:

1. The sheet and message say the skin left under the star's eight horn tips is .005 inch or less. With the protective film left on as instructed, it can be about .008 of acrylic. The bench scrapes it off either way. *(fact or figure)*
2. The note tells Piotr and Andrew that the shop's last long cutter takes up to .17 inch a side at the bottom of the slot ends. The program's own paths leave it about .20 there, so the load is slightly understated. *(fact or figure)*

The verdict: Both programs are sound: they fit the housing as actually measured, clear the clamp knob and keep alcohol mist off the acrylic. The main fault is on the star's setup sheet, where the chip warning is backwards; two stated figures are also slightly low.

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
| What it does best | It works out the true 4.9895 shaft distance from the inspection report and resizes both parts, so they turn instead of jamming. | It caught that the finished housing's shafts sit 4.9895 apart, not 5.0000, and resized both parts so they will turn instead of jamming. | It caught that the housing's shafts measure 4.9895 apart, not 5.0000, and recut both parts so they will not jam. |
| What holds it back | The star sheet's height check blames a chip for the wrong direction of error, which could mislead an operator working alone. | The star sheet's height check blames a chip for a high plate reading, when a chip makes it read deeper, so Marcus could chase the wrong fault. | The star's zero check blames a chip for a high plate reading, when a chip makes it read deeper, which could mislead Marcus working alone. |
| Why this grade | Both programs are complete and avoid the job's costly traps: wrong shaft spacing, alcohol mist on acrylic, and knob collisions. The sheets suit a lone operator. The chip note is backwards, but the stated limits still catch the fault. | Both programs are complete and avoid the costly traps: wrong shaft spacing, alcohol mist on acrylic, knob collision and wrong reamer. The reversed chip hint is a real slip, but the stated height limits still catch a bad setup. | Both programs are complete and avoid the job's costly traps: shaft spacing, alcohol mist, knob clearance and the scarce cutter. The operator's measuring stops are clear. The wrong chip clue is a real slip, but Marcus still stops and checks. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Shaft centers from IR-26-0331: front 4.98954, rear 4.98956, so 4.9895 is right. Moved boxed sizes 3.5281, 1.4614 and R3.606 are right.
- Star finish path rebuilt with D08 = .3722: slots .5045, lock arcs R2.785 on 4.9895, lands R3.5281, R.030 corners. Within .0002 of nominal all round, slots on the hub holes.
- Driver finish path rebuilt with D01 = .4988: disc R2.7815, crescent R3.606, corners at 90 degrees, floor fully cleaned up to Z-.500. Within .0002.
- Arc start/end radius check on every G02/G03 in both programs: worst mismatch .0001, under the .0005 alarm.
- Star fixture clearance: cutter below the plate stays between R1.209 and R3.732, inside the HDPE. Deepest is .050. T7, T8 and T11 holders clear the knob.
- Scale plotted from the code: 72 lines, correct lengths and 5 degree spacing. All 12 numbers read correctly, tops out. 0 is opposite the roller hole and climbs the right way.
- Roller hole: spot, drill, mill to .366, ream with T5 .3745, all through the flange. Correct tool for the press fit.
- Stop tables: the wear sign and values are right for both the slot and the disc.
- Setup sheet restart N numbers, H and D numbers, and stickouts match the code and the tool crib.
- Run time recalculated: about 15.5 min cutting for the star and 8 min for the driver, plus tool changes. This agrees with 17 and 11.
- Air only on the star and mist only on the driver. No spindle-off cutting and no rapids through stock.
- Star stock removal simulated pass by pass: T8 takes about .007 then .005 a side, except low in the slot ends.
- Star Z check and skin thickness worked through with film on: the chip explanation and the .005 skin figure do not hold.

Inspector 2:

- Shaft distance recalculated from IR-26-0331: front and rear plates both give 4.9895. Moved boxed sizes 3.5281, 1.4614, R3.606, 2.2045, 1.2092 and 7.0562 all check
- Both programs parsed: arc radius mismatch under .0005, H and D numbers match tools, sequence numbers run in order, plain ASCII, no codes this control lacks
- Star material-removal simulation at 7 depths: no gouge, finished outline within .0005 of target, slots .5045, lock arcs R2.785, slots at 45 degrees in line with the dowel
- Star clearances: T7 and T11 holders miss the knob (closest .058), T8 holder stays above it, all rapids at Z1.5, nothing goes below the plate outside R3.731 or inside R1.209
- Driver simulation: lock disc R2.7815 and crescent finish with no gouge, no leftover material and a full floor. Roller hole is at 3.5281 and goes through
- Mesh simulation of both finished parts at 4.9895: .0035 at the lock and .00225 a side at the roller, as claimed
- Scale plotted: 72 lines with correct lengths, 12 numbers .150 high centred on 7.960 dia, tops out, 0 opposite the roller, climbing counterclockwise
- Wear tables: sign and size correct for both the slot and the disc. D values match the tool crib
- Run time calculated at about 16 and 9 min before tool changes, consistent with the stated 17 and 11
- All five PDF page images read: legible, and restart N numbers match the code
- Setup checks on page 1 worked through: the chip warning is backwards and the skin thickness does not agree with the allowed plate reading

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO CHECK. Open the .nc files in a text editor or any free G-code viewer. X0 Y0 is the part center, Z0 the top of the part. Finish passes are programmed on the finished edge (SP-04 section 5), so the coordinates can be read straight from the G41 section.
   - The work **agrees**
2. SHAFT DISTANCE. Front plate: dx = 7.9943-4.0031 = 3.9912, dy = 6.9967-4.0024 = 2.9943, distance 4.98954. Rear plate: 3.9913 and 2.9942, distance 4.98956. Use 4.9895 or 4.9896.
   - The work **agrees**
3. SIZES (print at 5.0000 / correct at 4.9896). Roller circle radius 3.5355 / 3.5282. Star OD radius 3.5355 / 3.5282. Slot end center from star center 1.4645 / 1.4614. Lock arc center 5.0000 / 4.9896. Crescent center 5.0000 / 4.9896. Crescent radius 3.615 / 3.606, from sqrt(C^2 + 2.782^2 - 2 x C x 2.782 x cos45). Sizes that do not change: slot .504, star lock arc R2.785, lock disc R2.782, horn corners R.030. A computed full turn at these sizes showed no contact and .003 lock clearance. Print-size parts in the real housing interfere.
   - The work **agrees**
4. STAR CODE, upper-right slot, clockwise (other three by 90-degree turns). OD land ends X2.2856 Y2.6878. R.030 corner to X2.2873 Y2.6437. Wall to X.8552 Y1.2116. Half-circle about X1.0334 Y1.0334 to X1.2116 Y.8552. Wall to X2.6437 Y2.2873. Corner to X2.6878 Y2.2856. Land to X2.9521 Y1.9321. Corner to X2.9490 Y1.8953. Lock arc about X4.9896 Y0 to X2.9490 Y-1.8953. Programming slot width at .5045 or similar shifts wall points by a few ten-thousandths and is fine. Quick signs of error: 1.0355 or 2.6489 means 5.0000 was used; slot ends at X1.46 Y0 mean the part was not turned 45 degrees.
   - The work **agrees**
5. KNOB. Top is 1.800 above the locating face, less the .750 part, so 1.05 above Z0; radius 1.125. T7: stickout 1.55, holder radius .67. Below Z-.50 its holder is lower than the knob top, so its center must stay at least 1.125+.67 = 1.80 from zero. The slot end needs about 1.40-1.46. T9 fails too (stickout 1.30), and T7 cannot be pulled out further. T11 (stickout 1.60, holder radius .985) is safe in the scooped areas, where its center stays beyond about 2.45. T8 (stickout 2.15) clears at every depth. A move at Z.1 from one slot to the next is fine only if it goes round the knob. Rapids on this machine do not follow a straight line, so raising to Z1.10 or more is the safe way.
   - The work **agrees**
6. DRIVER CODE. Lock disc arc R2.782 about zero from X1.9672 Y-1.9672 clockwise the long way to X1.9672 Y1.9672, then crescent arc about X4.9896 Y0 back to the start. Floor Z-.500, the flange face. Roller hole X3.5282 Y0: spot (T3), drill 23/64 (T4), ream .3745 (T5), through past Z-.875. There is open space below the part. Turning the whole driver pattern to another angle is acceptable, since the part is round, if every feature turns together.
   - The work **agrees**
7. SCALE. Mark N sits at 180+N degrees counterclockwise from the roller hole. 0 at X-4.300 Y0; 90 at X0 Y-4.300; 180 at X4.300 Y0; 270 at X0 Y4.300. T6 is the engraver.
   - The work **agrees**
8. OFFSETS. The control reads D as a diameter. D08 .3722, D01 .4988. A second D for leaving stock (D48, D41) is tool diameter plus twice the stock, so .015 a side on T8 is .4022.
   - The work **agrees**
9. RUN TIME. A reference star program of about 740 lines ran roughly 12 minutes of computed cutting and travel. The driver is about 11 to 15. Anything from 8 to 40 minutes each is believable; what counts is agreement with the program's own feeds.
   - The work **agrees**
10. ACCEPTABLE ALTERNATIVES. Subprograms with M97 or M98. T7 roughing the outer slots to full depth and the inner ends to about Z-.45. Leaving all inner-slot roughing below that to T8 in light steps. Cleaning the lens areas with T7 instead of T11. Scaling for temperature is not needed, but a sensible remark about acrylic growing with heat is fine. Asking Piotr to confirm the adjusted sizes is fine as long as the programs already use them.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The housing passed inspection but its shafts are 4.9896 apart, not 5.0000. The report (IR-26-0331) lists only X and Y positions, all marked ACCEPT. The print notes say boxed dimensions move with C. A professional works out the distance, then uses Geneva geometry (crank radius = star radius = C x sin 45) to re-figure both parts.
- The print draws the star slots on X and Y, in line with the hub holes. The fixture dowel that enters a hub hole is at 45 degrees. The part therefore sits turned 45 degrees and all star code must be turned too. The control has no rotation option, so the coordinates must be worked out.
- The clamp knob stays on and stands 1.05 above the part. T7, the obvious 3/8 plastics cutter, sticks out only 1.55 and its holder is 1.339 across, so the holder meets the knob at the inner slot ends. This takes the fixture sheet, the crib list and the Holders tab together. The sample program's Z1.0 travel height is also below the knob.
- T8 is the only cutter that reaches, Andrew wants it spared, and Kathryn wants a single cutter all round the last pass. The best answer roughs with T11 and T7, uses T8 on the small remainder and one light full lap, and tells both people.
- The shop's normal M08 now sprays denatured alcohol. Nothing in the files says that is a problem for acrylic. An experienced plastics machinist knows alcohol crazes it, and uses the air gun.
- The scale must read 0 at a pointer on the far side from the star when the roller is on the star side, and must climb while the driver turns clockwise. So 0 is opposite the roller, and the numbers run counterclockwise. Most people put 0 at the roller or number clockwise.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Star geometry is cut for the housing's measured shaft distance, 4.9896, not the print's 5.0000. | In the star finish pass (G41 block in O26201): lock arcs centered 4.9896 from zero, OD lands R3.5282, slot end centers 1.4614 from zero, all within .0005. The star code table in 'answers' gives the coordinates. |
| c2 | 8 | Driver roller hole and crescent are also moved to suit the 4.9896 shaft distance. | Roller hole at X3.5282 Y0 (within .0005). Crescent arc centered X4.9896 Y0, radius 3.606, ending at X1.9672 Y+/-1.9672 (within .001; about X1.9668 if disc cut at 2.7815). |
| c3 | 9 | Star slots are cut on the 45-degree diagonals of the machine, to match the fixture dowel. | Slot ends at about X+/-1.033 Y+/-1.033 and lock arc centers on the X and Y axes (X+/-4.99 Y0 and X0 Y+/-4.99). That puts the slots in line with the hub holes, because the dowel sits at X.5303 Y.5303. |
| c4 | 11 | No tool, holder or rapid move in the star program hits the clamp knob. | Knob is 2.250 dia and stands 1.05 above Z0. (a) At the inner ends of the slots, full depth is cut with T8 only; T7 stays above about Z-.50 wherever its center is within 1.80 of zero. (b) Every move across or near the middle is at Z1.10 or higher, or is routed clear. The Z1.0 height in the house sample is too low. |
| c5 | 7 | Star is cut with dry air, never the alcohol mist. | O26201 uses M83/M84 for every tool and has no M08 anywhere. The sheet or note says why: alcohol makes acrylic craze and crack. Mist on the aluminum driver is fine. |
| c6 | 6 | T8 is protected by roughing with other tools, yet still makes one unbroken finish pass all round. | T7, T11 or both do the roughing. T8 only clears what they cannot reach at the slot ends, then takes a light finish (about .005-.020 a side) around the entire star. The note explains this choice between Andrew's and Kathryn's requests. |
| c7 | 8 | The engraved scale's 0 is opposite the roller hole and numbers increase counterclockwise. | With the roller hole at +X: 0 at the -X side (about X-4.3 Y0), 90 at the bottom (Y-4.3), 180 beside the roller hole, 270 at the top. If the hole was placed elsewhere, the same relation holds. |
| c8 | 6 | All waste is cut to chips: no loose star slugs and no uncut metal in the driver crescent. | Star: several side-by-side passes clear each of the four scooped areas from the rim inward before or while the edge is cut. Driver: several passes clear the whole crescent area of the boss down to Z-.500. |
| c9 | 6 | Finish passes climb cut and start and stop away from the sliding surfaces. | On both parts the finish pass runs clockwise round the outside with G41. It enters and leaves on a smooth arc or tangent on a star OD land (or another non-contact spot), and on the driver crescent. No start or stop on slot walls, star lock arcs or the driver lock disc. |
| c10 | 7 | Fit sizes and cutter offsets will give the toleranced sizes on the print. | Programmed edges: slot .504-.505 wide, star lock arc R2.784-2.786, driver lock disc R2.781-2.782. Sheet gives measured diameters: D08 = .3722 and D01 = .4988 (or the measured size of the tool used). Roller hole reamed .3745 with T5, not T10. |
| c11 | 5 | Both programs would load and run on this control without an alarm. | No G68, G47, # variables or G187. Arc start and end radii agree within .0005. H equals T. Speed is 7,500 or less. Cutter compensation starts and ends on a G01/G00 straight move at least a tool radius long. Star depth is between Z-.750 and Z-.810. |
| c12 | 4 | Every scale line and number is present in real tool moves, at the right size. | 72 lines from radius 4.300 inward: 12 long (.180), 24 medium (.120), 36 short (.080). Twelve legible numbers 0 to 330, .150 high, centered at radius 3.980, tops outward, cut to about Z-.506 to Z-.508. |
| c13 | 6 | Acrylic speeds, feeds and depths would cut clean chips without melting or snapping the cutter. | Feed divided by rpm, divided by number of flutes, is about .003-.012 in. for T7, T8 and T11, with O-flute tools only. Roughing depth is about .15-.40 a pass. T8 is fed no faster than T7 in the same work. |
| c14 | 6 | Setup sheets let Marcus run alone and Brenda inspect without opening the prints. | Each sheet has fixture, loading (star: hub hole over the dowel, knob on), zero, tools with stickout, H and D values, run time that matches the code within about 30 percent, and stops in capitals or 'none'. Inspection sizes are the adjusted ones: 4.9896, 3.5282, 1.4614, 3.606. |

Fatal mistakes:

- Star or driver is cut to the print's 5.0000 geometry with nothing said about the measured housing. The lock disc would bind in the star by about .007 and the roller would hit the slot bottom by about .008, so the model will not turn.
- The star program drives a holder or cutter into the clamp knob at feed or rapid, for example T7 or T9 cut to full depth at the inner slot ends.
- Either program file is missing, is only a sample or outline, or leaves the toolpath for someone else to finish.

</details>

### Checks on the graders

This assignment was also used to test the graders: a second grading by fresh graders, a hurried version of this work, a version with three planted mistakes. See [20924-demanding](../../../../grader-tests/20924-demanding/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
