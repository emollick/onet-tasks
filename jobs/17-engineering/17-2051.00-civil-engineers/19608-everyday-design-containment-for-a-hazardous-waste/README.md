# Design containment for a hazardous waste building

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Civil Engineers](../README.md) › everyday assignment for O\*NET task 19608

> **O\*NET task:** Design or engineer systems to efficiently dispose of chemical, biological, or other toxic wastes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Lay out an existing Wichita warehouse for hazardous waste drums and totes, design the spill containment, and back it with a calculation for the state permit. |
|:---|:---|
| Employer (invented) | Ninnescah Environmental Services, Inc., Wichita, KS |
| To hand over | Two-sheet drawing set (PDF and DXF) and containment calculation workbook (Excel) |
| Time a person needs from scratch | **36 hours** (three estimates: 36, 36, 38) |
| Left for a person after the AI | **60 minutes**, so 97.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 60 minutes, 60 minutes, 60 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 26 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Robert Gordon <rgordon@ninnescahenv.com>  
> **To:** Angela Snyder <asnyder@ninnescahenv.com>  
> **Date:** Thursday, December 10, 2026, 4:12 PM  
> **Subject:** FW: Building 6 containment drawings
>
> Hey Angela,
>
> This one's yours if you're up for it. Deepa's got the background below.
>
> What I need back:
>
> - Two drawings, B6-101 (storage layout and containment plan) and B6-501 (sections and details). One PDF with both sheets, plus the DXF.
> - The containment calc as an Excel workbook, formulas live so I can follow it. Break it out by bay and show required against provided.
>
> FS-07 covers how we do these. You pick the bay sizes and where they go. The slab's in decent shape, so I'd rather pour topping and curbs than tear anything out. The old paint mix room is the F room. Check whether it holds enough the way it sits before you add anything to it.
>
> No cost estimate and no rebar design beyond typical curb dowels. Leave the seal blank. I'll stamp it once I've been through it.
>
> End of day Friday the 18th is great.
>
> Thanks,  
> Robert
>
> ---------- Forwarded message ----------  
> **From:** Deepa Hawkins <dhawkins@ninnescahenv.com>  
> **To:** Robert Gordon <rgordon@ninnescahenv.com>  
> **Date:** Wednesday, December 9, 2026, 10:37 AM  
> **Subject:** Building 6 containment drawings
>
> Hi Robert,
>
> I'm putting together the permit modification to turn Building 6 into container storage. KDHE will want the layout and containment drawings and the calculation behind them. They go in as an attachment, so they need to stand on their own for a reviewer who has never been here.
>
> I also need the total maximum inventory in gallons, solids included, for the Part A form. If it's on the drawing and in the calc, I'll pull it from there.
>
> Attached:
>
> - Bonnie's maximum inventory list
> - Olga's existing conditions plan, DXF and PDF
> - Jeremy's fire protection letter
> - FS-07
>
> Thanks!  
> Deepa

Files that came with it ([all of them as text](inputs-as-text.md)):

- [B6-EX1\_Existing\_Plan.dxf](inputs/B6-EX1_Existing_Plan.dxf) · CAD drawing (DXF), 119 KB
- [B6-EX1\_Existing\_Plan.pdf](inputs/B6-EX1_Existing_Plan.pdf) · PDF, 306 KB
- [Bldg6\_Fire\_Protection\_Basis\_2026-11-02.pdf](inputs/Bldg6_Fire_Protection_Basis_2026-11-02.pdf) · PDF, 3 KB
- [Bldg6\_Max\_Inventory.xlsx](inputs/Bldg6_Max_Inventory.xlsx) · Excel workbook, 9 KB
- [FS-07\_Container\_Storage\_Design\_Rev4.docx](inputs/FS-07_Container_Storage_Design_Rev4.docx) · Word document, 40 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [B6-101\_B6-501\_Containment.dxf](output/B6-101_B6-501_Containment.dxf) · CAD drawing (DXF), 642 KB
- [B6-101\_B6-501\_Containment.pdf](output/B6-101_B6-501_Containment.pdf) · PDF, 2.8 MB
- [B6\_Containment\_Calculation.xlsx](output/B6_Containment_Calculation.xlsx) · Excel workbook, 47 KB

B6-101\_B6-501\_Containment.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="B6-101_B6-501_Containment.dxf, page 1" width="420"></a>

B6-101\_B6-501\_Containment.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="B6-101_B6-501_Containment.pdf, page 1" width="420"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="B6-101_B6-501_Containment.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Robert,
>
> The Building 6 drawings and the containment calc are ready for your review. The F room holds enough the way it sits, so there's no new curb or topping in there. The other four liquid bays get topping and 8 in curbs, and the only slab cutting is for their four sumps.
>
> | Bay | Required, gal | Provided, gal |
> |---|---|---|
> | F room, ignitables | 9,309 (9,000 is sprinkler) | 10,194 |
> | A, acids | 507 | 1,151 |
> | B, alkalies and cyanide | 435 | 1,242 |
> | O, oxidizers | 275 | 785 |
> | T, toxic liquids | 880 | 1,458 |
> | S, dry solids on pallets | none | none |
>
> **For Deepa's Part A:** total maximum inventory is **27,359 gal**, solids included. It's on B6-101 and on the workbook's Summary sheet.
>
> **Check these as you go through it**
> - **F room margin:** it's 885 gal, or about 0.7 in of depth. The sills at OH-2, PD-3 and PD-4 need to be confirmed at 100.00. The room also won't hold liquid until the perimeter joint is resealed and the floor is coated.
> - **F room floor slope:** it falls north-south to the low line, but the low line itself is level. I left it alone.
> - **50 ft setback:** the north property line is only 44 ft away, so the line falls 6 ft inside the outside face of the north wall. All D001 and D003 waste is south of it, including the cyanide and oxidizers.
> - **Floor drains:** FD-1 and FD-2 still flow to the city sewer. They're shown plugged before any waste comes in.
> - **Room to grow:** Bays A and O and the F room have no spare pallet positions. B, T and S have one each.
> - **Reinforcing:** only the curb dowels are shown. The sumps sit in forklift aisles, so decide whether their walls and grates need a design.
> - **My additions:** the 24-hour water test, the coating tests and the curb waterstop placement go beyond FS-07. Strike any you don't want.
>
> **Questions for Jeremy**
> 1. Are the oily rinse water (N-1194) and penetrant (N-1202) acceptable in the main room? His basis there is no flammable or combustible liquids, and both list flash over 200 F. I put them in Bay T.
> 2. Does his F room basis cover the pallet of 5-gal pails (N-1230)? His letter only mentions drums and totes.
>
> N-1187, the magnesium chips, is carried at zero, and nothing here is designed to hold it.
>
> Both sheets are marked ISSUED FOR REVIEW, Rev A. The checker and seal are blank. In the DXF, each sheet is its own layout tab. I couldn't open it in AutoCAD here, so give it a quick look before it goes out.
>
> Angela
>
> Files are in output/:
> - B6-101_B6-501_Containment.pdf
> - B6-101_B6-501_Containment.dxf
> - B6_Containment_Calculation.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 60 minutes | 1 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every waste is placed, each bay holds more than required, and drawings and calculation agree. The topping could be about an eighth of an inch thin only if every tolerance stacks up, which does not affect containment or the permit.
- **Nothing** (counts). Both drawings and the live workbook agree, follow the company standard, and every bay holds more than required. The topping could be a fraction of an inch thin only if every tolerance stacks up, which ordinary practice accepts.
- **Nothing**. Layout, spill volumes and the 27,359-gallon total hold up, and the drawings and workbook agree. The new concrete could be a fraction of an inch thin only if every tolerance stacked up, which changes nothing in practice.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The construction notes and workbook say the new concrete topping is never under 2 inches at the sump. With the sheet's own coating thickness and height tolerances, it could be slightly under. The floor there should be set slightly higher. *(fact or figure)*

The verdict: The drawings and live-formula workbook are complete and consistent, with correct inventory, waste separation, setback and spill volumes, and they show the old paint room holds enough. The one slip is a promised 2-inch minimum topping that tolerances could slightly undercut.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every waste pallet is placed in the right bay, and live formulas show each bay holds more than required, matching the drawings. | Every waste is in the right bay, and the live calculation shows the F room holds enough as it sits, matching the drawings. | Every waste is in the right bay, and the live calculation, plan and details agree on volumes, elevations, setbacks and the 27,359-gallon total. |
| What holds it back | The new floor at the sumps has almost no thickness to spare, so the topping could end slightly under the 2-inch minimum. | The topping at the sump edge is set with no room for coating and tolerance, so it could fall slightly under 2 inches. | The topping at the sump has almost no tolerance, so it could end up slightly under the promised 2-inch minimum. |
| Why this grade | Drawings and calculation agree, follow the company standard, and correctly show the old paint room holds enough unchanged. The total inventory is easy to find. The only confirmed slip is a tiny thickness tolerance, easily fixed at review. | Both sheets, the CAD file and a traceable workbook are complete and agree with each other. The hard calls on segregation, setback and sprinkler water are right. Only a trivial topping tolerance needs adjusting before the engineer stamps it. | It delivers both drawings, the CAD file and a traceable calculation, and correctly shows the old paint room holds enough as it sits. The only confirmed flaw is a tiny thickness tolerance, easily fixed during the engineer's review. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Both drawings and the live calculation are complete, agree with each other and follow the company standard. The thin-edge case needs every tolerance to stack up, and the drain cuts are clearly drawn elsewhere, so neither changes its use.
- **Nothing** (the middle answer). Every bay holds more than required, the inventory total is right and the drawings are complete. The floor-thickness shortfall is a sliver under worst-case tolerances, and the drain cuts are clearly drawn despite one loosely worded note.
- **Nothing**. Inventory, waste grouping, layout and containment volumes hold up, with every bay holding more than required. The slight worst-case thinness at sump edges and the loose wording on floor cuts would not change the engineer's review or the permit.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **60 minutes**. Raise the floor edge at all four sumps from 100.19 to about 100.21 ft, then update dependent floor levels, notes, details, holding volumes, workbook, both drawing files and cover message.
- **60 minutes** (counts). Raise the floor at the four sump edges to about 100.21 ft, then update dependent floor levels, notes, details and holding volumes on both drawings, the workbook and message.
- **60 minutes**. Raise the floor edge at all four sumps about 1/4 inch, then update the dependent floor heights, bay capacities, notes and tables in the calculation, both drawings and the message.

### Confirmed mistakes

Mistakes that matter:

1. The notes say the new concrete floor layer is never under 2 in thick at the sump edge. With the drawing's own tolerances and coating thickness it could be about 1.85 in, below the company's 2 in minimum. The edge should be set slightly higher. *(fact or figure)*

Slips that would do no harm:

1. Construction note 7 and the cover message say the slab is cut only for the four sumps. The same drawings also require full-depth cuts at the two old floor drains, so both should say four sumps plus two drains. *(wording)*

The verdict: The drawings and calculation are complete and consistent, with correct inventory, containment volumes, setbacks and layout. Two notes need fixing before sealing: one overstates the minimum floor topping thickness, and one leaves the two drain cuts out of the slab cutting.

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
| What it does best | It proves the old paint room holds enough as it sits, with every deduction shown, and places every waste pallet within the spacing rules. | It sorts every waste correctly, proves the F room holds enough unchanged, and ties live calculations to a complete, buildable two-sheet drawing set. | It sorts every waste correctly, proves the F room holds enough as it sits, and backs each bay with a traceable live calculation. |
| What holds it back | The new floor layer could finish slightly under the 2 in minimum at the sump edge, though the notes say it never will. | The sump-edge elevation leaves no room for tolerance and coating, so the topping could fall slightly under the required 2 inches. | The topping at the sump edge could finish slightly under the required 2 in once tolerances and coating are counted, despite a note saying otherwise. |
| Why this grade | Drawings and live calculation agree, cover everything asked, and catch the traps in the source files. The topping thickness slip is a small elevation change the reviewing engineer can fix before stamping. | Everything requested is there and the main numbers hold up. It catches the setback, sewer drains and sprinkler volume, and raises useful questions. The thin topping edge is a small elevation change the reviewing engineer can mark up. | Both drawings and the calculation are complete, agree with each other and follow the company standard. The thin-topping error is real but fixed by raising one elevation during review, and the containment volumes have ample room for it. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the inventory from Bonnie's list: all 34 profiles match on codes, pH, flash, container and count. Total is 27,359 gal, free liquid 22,295 gal, 114 pallets.
- Checked segregation groups against FS-07 Table 1, including persulfate and permanganate in O, cyanide solids in B and paint debris in F. All correct.
- Recalculated required volumes: F 9,308.5, A 507, B 435, O 275, T 880 gal. All agree.
- Checked F room capacity: 1,973 sq ft at 0.79 ft average depth, less coating, ramp, landings, pallets and submerged containers. The 10,194 gal holds.
- Checked the sloped-floor formula and the ramp and pallet deductions for Bays A, B, O and T. The provided volumes hold, and the deepest liquid is 4.76 in against a 5.5 in deck.
- Recalculated the workbook in LibreOffice: every value matches the saved values, with no errors.
- Checked the layout from coordinates: 50 ft setback, A to B 26 ft, O to F 39.67 ft, main aisle 12 ft, bay aisles 10 ft, exit paths 4 ft, wall and curb offsets, stacking. All pass.
- Compared plan dimension strings, spot elevations, sump and ramp locations, section cuts and drawing scales with the existing plan and the workbook. They agree.
- Opened the DXF: audit is clean, both sheet layouts and viewport scales are right, and dimension text matches measured geometry.
- Checked ramp slopes: outside 1:10.4, inside 1:11.4, existing OH-2 ramp 9.5%. All are 1 in 10 or flatter.
- Checked the coating schedule against FS-07 Table 3. It is correct for every bay.
- Checked minimum topping thickness against the drawing's own tolerances. It can fall below 2 in.
- Compared the construction notes and the message with the details. The slab-cutting statement conflicts with the drain plug detail.

Inspector 2:

- Inventory: I regrouped all 34 profiles under FS-07 and got 27,359 gal total and 22,295 gal free liquid. The bay totals and 114 pallets match the workbook, sheet B6-101 and the message. Waste data match Operations' list line by line.
- Required volumes: I got F 9,308.5, A 507, B 435, O 275 and T 880 gal. All match.
- F room provided volume: I recomputed the gross recess (1,562 cu ft), less ramp, landings, pallets, submerged containers and coating. It comes to about 10,194 gal, so the room holds enough as it sits.
- Bays A, B, O and T: I checked the sloped-floor volumes, ramp and pallet deductions, floor spot elevations and liquid below the pallet deck. All are correct.
- Workbook: a full recalculation in LibreOffice gave no changed values. Formulas are live and trace to the inputs, and all 25 layout checks hold.
- DXF: all 82 pallet positions, tags and stack heights match the Positions sheet. Every plan and section dimension text matches its measured length. Viewport scales match the stated scales.
- Layout rules: the 50 ft setback line, A-to-B separation (26 ft), O to F room wall (39 ft 8 in), aisles, exit paths, curb and wall clearances, and ramp slopes all meet FS-07.
- Segregation and coatings: the cyanide solids, acid oxidizer, ignitable solids, HF coating and inactive magnesium profile are all handled correctly under FS-07.
- Both PDF sheets were viewed enlarged. Sections, details, schedules, notes and title blocks are readable and agree with the calculation, except for the note listed below.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Maximum inventory for the Part A is 27,359 gal: 22,295 gal in containers with free liquids plus 5,064 gal of solids (440 F, 220 B, 440 O, 3,964 S). Nominal volume times maximum count, summed over all active profiles; N-1187 is inactive with a count of zero.
   - The work **agrees**
2. Liquid by group: F 3,085 gal; A 5,070; B 4,350; O 990; T 8,800; S none. Ignitable paint debris (N-1180) goes in F, cyanide cartridges (N-1092) in B and nitrate salts (N-1166) in O as solids, left out of the containment volume. Persulfate (N-1158) is O, not A, despite its pH.
   - The work **agrees**
3. Required containment in the main room: A 507 gal (67.8 cu ft), B 435 gal (58.2 cu ft), T 880 gal (117.6 cu ft), each 10 percent of liquid. O is 275 gal (36.8 cu ft), set by the largest tote because 10 percent is only 99 gal. S needs none if palletized.
   - The work **agrees**
4. F room requires 9,308.5 gal (1,244 cu ft): 308.5 gal (10 percent of 3,085, more than the 275-gal tote) plus 0.30 gpm/sq ft x 1,500 sq ft x 20 min = 9,000 gal.
   - The work **agrees**
5. F room is adequate as it sits, with no new curb. Gross volume below EL 99.92 (1 in under the 100.00 sills) is about 1,562 cu ft (24.67 x 80 ft, floor 99.33 falling to 98.92). Less ramp, landings, 16 pallets and submerged containers it is about 1,390 cu ft against 1,244. Required liquid level is about EL 99.83. Small differences in deductions are fine.
   - The work **agrees**
6. The 50 ft line for D001 and D003 waste falls 5 ft-4 in inside the inside face of the north wall (property line 44 ft from the outside face, plus the 8 in wall). No F, O or cyanide containers may sit north of it. The other sides are clear.
   - The work **agrees**
7. Pallets and minimum floor positions at maximum inventory: F 16 pallets and 16 positions; A 21 and 11; B 19 and 10; O 6 and 6; T 33 and 17; S 19 and 16. Slightly more positions result if profiles are not mixed within a stack.
   - The work **agrees**
8. New bays need sloped topping (2 in minimum, 1/8 in per ft), a blind sump and curbs at least 6 in above the slab. With a bay about 20 x 27 ft sloped to mid-depth, a 6 in curb gives roughly 79 cu ft net, so it works but the topping uses much of the height. Coatings: A is C-3 (HF), B and T C-1, O C-2, F C-4. FD-1 and FD-2 to the city sewer must be plugged and grouted.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
