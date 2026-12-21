# Design a drill jig for a drive flange

[All jobs](../../../README.md) › [Production](../../README.md) › [Tool and Die Makers](../README.md) › everyday assignment for O\*NET task 8501

> **O\*NET task:** Design jigs, fixtures, and templates for use as work aids in the fabrication of parts or products.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design a ten-hole drill jig for a customer's cast drive flange and deliver approval drawings with a bill of material, plus a DXF of the bushing plate. |
|:---|:---|
| Employer (invented) | Calderwood Metals Group, Albuquerque Works, Albuquerque, NM |
| To hand over | Jig drawing set (multi-sheet PDF with bill of material) and bushing plate DXF |
| Time a person needs from scratch | **20 hours** (three estimates: 20, 20, 21) |
| Left for a person after the AI | **20 minutes**, so 98.3% of a person's time is saved (three judges: 20 minutes, 20 minutes, 20 minutes) |
| Judges from other companies say | Muse Ember: nothing; DeepSeek V4.1 Flash: 20 minutes |
| Mistakes that matter | **2** |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Glenda Stephens, Tooling Engineer, Caprock Gate & Operator Co., Lubbock  
> **To:** Tyrone Thibodeaux, Toolroom, Calderwood Metals Group <t.thibodeaux@calderwoodmetalsgroup.com>  
> **Cc:** Thomas Mills <t.mills@calderwoodmetalsgroup.com>  
> **Date:** Friday, December 11, 2026  
> **Subject:** Drill jig CT-4417-40 for CG-4417 Rev D: design for approval, PO 26-11834
>
> Tyrone,
>
> PO 26-11834 covers a drill jig for our drive flange, CG-4417 Rev D, to be used at your Op 40. Please design it and send me the drawings for approval. Do not cut steel until I have signed them.
>
> The jig must do all ten holes in one loading: the six bolt holes, the two dowel holes drilled and reamed, and the two jackscrew holes at tap size.
>
> Send me:
>
> 1. The jig drawing set as one PDF, named CT-4417-40_revA.pdf. Assembly sheet with bill of material, then a detail of every piece that is made or altered. I will hold it to TS-210 paragraph by paragraph, so read it before you start. We own this tool and may have another shop build a second one, so the drawings have to stand on their own.
> 2. The bushing plate alone as a DXF, full size, inches, named CT-4417-40_plate.dxf. Put 0,0 at the locator center. Aaron Matthews will lay it over our part model before I sign.
>
> Draw the one jig you intend to build. I do not want alternatives, and I do not want a covering report.
>
> Our part drawing (PDF and DXF) and TS-210 Rev F are attached. Thomas tells me he has put your routing, the Op 40 sheet with the machine data, and the crib stock list in the same folder. Use crib stock where it suits the job. I will not pay for specials where a standard item will do.
>
> I need both files by end of day Wednesday, December 16. The first lot of 300 starts January 11.
>
> Glenda Stephens  
> Tooling Engineer  
> Caprock Gate & Operator Co.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CG-4417\_revD.dxf](inputs/CG-4417_revD.dxf) · CAD drawing (DXF), 135 KB
- [CG-4417\_revD.pdf](inputs/CG-4417_revD.pdf) · PDF, 31 KB
- [CG-4417\_routing\_op40.xlsx](inputs/CG-4417_routing_op40.xlsx) · Excel workbook, 8 KB
- [TS-210\_revF\_drill\_jigs.pdf](inputs/TS-210_revF_drill_jigs.pdf) · PDF, 44 KB
- [toolroom\_stock\_2026-12-07.xlsx](inputs/toolroom_stock_2026-12-07.xlsx) · Excel workbook, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CT-4417-40\_plate.dxf](output/CT-4417-40_plate.dxf) · CAD drawing (DXF), 46 KB
- [CT-4417-40\_revA.pdf](output/CT-4417-40_revA.pdf) · PDF, 129 KB

CT-4417-40\_plate.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CT-4417-40_plate.dxf, page 1" width="300"></a>

CT-4417-40\_revA.pdf (the first 2 of 5 pages):

<a href="preview/2.webp"><img src="preview/2.webp" alt="CT-4417-40_revA.pdf, page 1" width="420"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="CT-4417-40_revA.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Glenda,
>
> The CT-4417-40 Rev A drawings for CG-4417 Rev D are ready for your approval. No steel will be cut until you sign.
>
> - **Drawing set (PDF):** five D-size sheets. They cover the assembly with bill of material, the bushing plate (two sheets), the plug and key, and the four purchased items we alter.
> - **Bushing plate (DXF):** full size in inches, 0,0 at the locator center, seen from the spindle side. I laid it over your part DXF and all ten hole centers match.
>
> The part hangs under the plate, with Face A on three hardened rests, the bore on a plug, and the keyseat on a key. One C-washer and nut clamps it.
>
> Points to know before you sign:
>
> 1. **Clamp torque is 20 ft-lb.** TS-210 6.2 needs only 15.5 ft-lb (1,860 lb). By calculation, at that load one rest would lift when H5 is drilled. At 20 ft-lb (2,400 lb) all three stay loaded.
> 2. **Calculated weight is 23.4 lb empty and 33.9 lb with the part.** The empty limit is 25 lb, so we will weigh the finished tool before marking it.
> 3. **The part can physically go on upside down.** The loading direction is stamped on the underside of the plate, where the operator sees it while loading.
> 4. **Four pads on top of the plate hold the jig level for loading.** They keep it off the bushing heads while it is upside down on the bench.
>
> The bushings, hardware and steel are all standard crib stock, on hand at the December 7 count. The one exception is a small crimp sleeve for the shortened washer tether, which is not on the crib list.
>
> The crib list does not give two dimensions, so we will check them on the actual parts before building:
> - **Lock screw head height:** it must sit below the .50 pads. I assumed .375.
> - **Thread depth in the jig feet:** it must be at least .75.
>
> "Drawn by" is blank on every sheet for our toolroom to fill in. The approval line is blank for you.
>
> The first lot starts January 11, so early word on any changes would help.
>
> Tyrone Thibodeaux  
> Toolroom, Calderwood Metals Group
>
> Files are in output/:
> - CT-4417-40_revA.pdf
> - CT-4417-40_plate.dxf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 2 | 0 |
| Without it | 5 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **5 minutes**. The design is complete, buildable and follows the customer's standard closely. Only the required name box is blank, and she checks paragraph by paragraph. The loose label and unlisted crimp sleeve and threadlocker would not stop any toolroom.
  - Fill in the empty "Drawn by" box on all five sheets and save the PDF again, because the customer's standard requires a name there. (5 minutes)
- **5 minutes** (counts). The design is sound: hole positions match the part, and fits, clamping and clearances meet the customer's standard. But she checks that standard paragraph by paragraph, and the required name is blank. The other faults would not mislead a toolmaker.
  - Put the designer's name in the empty "Drawn by" box on all five sheets, which the customer's standard requires, and export the PDF again. (5 minutes)
- **21 minutes**. The jig design is sound and fits the part, the machine and the stock. But the customer checks every paragraph of her standard, and an empty required box and two unlisted supplies could get the set returned.
  - Fill in the empty "Drawn by" box on all five sheets, which the customer's standard requires, and reissue the PDF. (6 minutes)
  - Add the cable crimp sleeve and the threadlocker to the parts list, with size and grade, so another shop can build the tool from the drawings alone. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The "Drawn by" box is empty on all five sheets. The customer's tooling standard requires it to be filled in, and only the customer's approval line may be blank. The set could be sent back for this. *(missing)*

Slips that would do no harm:

1. Sheet 5 calls for a new crimp sleeve on the washer cable and threadlocker on the stud, but the parts list includes neither and gives no size or grade. A second shop would have to work these out for itself. *(missing)*
2. In the top view on sheet 1, label 12 (the fixed liner) points to the head of the removable drill bushing, which is item 13. The liner is hidden underneath and not drawn. The section view beside it labels both correctly. *(layout or craft)*

The verdict: A sound, buildable jig design: hole positions, fits, clamping, clearances and weight all check out, and the plate file matches the drawings. The \"Drawn by\" box is blank on every sheet and must be filled in; two small parts-list and labeling slips remain.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | A buildable jig from crib stock, with hole locations, fits, clearances, clamp torque and weight all worked out to the customer's standard. | A sound, buildable jig worked through against the customer's standard, with correct hole positions, fits, clamp torque, weight and mostly crib stock. | A buildable jig that uses crib stock and meets the customer's standard on fits, bushings, clamping, weight and clearances, with a workable build sequence. |
| What holds it back | The "Drawn by" box is blank on all five sheets, which the customer's standard requires, so she could bounce the set. | The "Drawn by" box is blank on every sheet, which a customer checking paragraph by paragraph could reject. | The "Drawn by" box is blank on all five sheets, though the customer's standard requires it and she is checking paragraph by paragraph. |
| Why this grade | The design works, uses stock parts and meets nearly every paragraph of a strict standard, which most toolrooms would miss somewhere that affects function. The blank name box and small parts-list gaps take minutes to fix. | The jig would work, meets nearly every rule in the customer's standard, and is detailed well enough for another shop to build. The missing drafter's name and small parts-list gaps take minutes to fix. | The design works, uses stocked parts, and gives another shop nearly everything needed to build it. Most toolmakers would miss more of the customer's rules. The blank name box is a real lapse but takes a minute to fix. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The design is sound: holes match the customer's part, and the fits, clearances and clamping meet the standard. But the customer checks every paragraph, and one small part is unlisted and a required name box is blank.
  - Add the missing crimp sleeve for the washer's safety cable to the parts list, with quantity and size or part number, and match the note on sheet 5. (15 minutes)
  - Fill in the empty "Drawn by" box on all five sheets, as the customer's standard requires, and reissue the PDF. (5 minutes)
- **20 minutes** (counts). The jig design is sound, and the plate file and drawings are thorough. But the customer checks against her standard line by line, and one small part is unspecified and a required name box is empty.
  - Choose a crimp sleeve that fits the washer's safety cable, add it to the parts list with its size or part number, and name it on sheet 5. (15 minutes)
  - Put the drafter's name in the empty "Drawn by" box on all five sheets and reissue the PDF. (5 minutes)
- **20 minutes**. The jig design is sound, complete and uses stock parts. However, the customer checks against her standard line by line and wants drawings another shop can build from, so one unlisted part and the empty name boxes need fixing.
  - Find the tether cable's diameter, choose a matching crimp sleeve, and add its size or part number to the parts list and the tether drawing. (15 minutes)
  - Fill in the "Drawn by" box on all five sheets and reissue the PDF, because the customer's standard requires a name there. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The shortened washer tether needs a new crimp sleeve, but the parts list omits it and the drawing says only "to suit the cable". It needs its own line with a size or part number, so another shop can build from the drawings alone. *(missing)*
2. The "Drawn by" box is empty on all five sheets. The customer's tooling standard requires it filled in and allows only the customer's approval line to be blank, so the set does not fully comply as submitted. *(missing)*

The verdict: A sound, buildable jig design: hole positions, fits, bushings, clamp force, clearances and weight all check out, and the plate file matches the part. Two paperwork gaps need fixing before approval: an unlisted, unsized crimp sleeve and blank \"Drawn by\" boxes.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | A sound, buildable jig: correct hole positions, proper fits and bushings, crib stock throughout, and clamp torque raised after checking each rest stays loaded. | A sound, buildable jig from crib stock, with bushing positions, fits, clearances, clamp load and weight all worked out to the customer's standard. | A sound, buildable jig from crib stock, with correct hole locations, fits and tolerances, and a worked clamp load that catches a rest lifting. |
| What holds it back | The replacement tether crimp sleeve is missing from the parts list and unsized, and "Drawn by" is blank on every sheet. | The tether's crimp sleeve is missing from the parts list and unsized, and "Drawn by" is blank on every sheet. | The replacement crimp sleeve has no size or parts-list line, and "Drawn by" is blank on every sheet despite the customer's standard. |
| Why this grade | The design works, follows the customer's standard closely and comes with complete, readable drawings. The missing sleeve and empty name box are quick fixes, and the cover message admits both. Most toolrooms would leave larger gaps. | The hard parts are right: hole layout, locating, clamping, clearances and weight limits. The two faults, an unlisted small sleeve and an empty name box, are both disclosed and take minutes to fix without changing the design. | The jig would work, matches the part and meets nearly every paragraph of a strict standard. The two gaps are quick drawing corrections that leave the design unchanged, and most toolrooms would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Computed all ten hole X,Y from the part hole table (angles clockwise from keyseat, looking at Face A): the sheet 2 table and the plate DXF match, and the plate is not mirrored.
- Overlaid DXF hole centers on the part DXF (center 6.3, 10.0): all ten match. Units are inches, full size, 0,0 at locator center.
- Position zones are one third of part tolerance rounded down: .0065, .0030, .0045. Correct.
- Plug 2.2495-2.2498 and key .4995-.4998 fall inside the TS-210 3.3 band of .0002-.0005 under minimum.
- Recalculated all press and slip fits against the crib OD limits: the stated interferences and clearances are right.
- Guided length (.75 bushing body) and chip gap ratios recalculated: they match the sheet and TS-210 5.3 and 5.4.
- Height stack: 6.23 overall, .73 under stud, 2.12 under hub. All correct. Leg-to-part clearance is .87, correct.
- Clamp torque: 186 in-lb at 1,860 lb and 240 in-lb at 2,400 lb. Correct.
- Rest reactions solved for every hole: at 1,860 lb, R3 lifts at H5 (about -39 lb). At 2,400 lb all three rests stay loaded (lowest about 111 lb). The claim is right.
- Independent weight estimate is about 23.3 lb empty against 23.4 stated. With the 10.5 lb part it is 33.9, correct.
- All bill part numbers and quantities checked against the December 7 crib list: all are on hand and described correctly.
- Screw lengths, counterbores, stud, dowel and key screw engagement checked: no interference found.
- Viewed all five sheets and the DXF image: D size, third angle, section directions correct, scales measure correctly, all 20 items ballooned.
- Bill of material checked against sheet 5: the new crimp sleeve is not listed.
- Title blocks checked against TS-210 2.6: 'Drawn by' is blank on all five sheets.

Inspector 2:

- Hole X/Y recalculated from the part angles on the 6.000 B.C., viewed on Face A from the spindle side: all ten match in the sheet 2 table and the DXF
- DXF opened: inch units, full size, 0,0 at the locator center; all ten centers match the part DXF when overlaid
- Position zones (1/3 of .020, .010, .014, rounded down to .0005) give .0065, .0030, .0045: correct
- Plug and key sizes against TS-210 3.3 (.0002-.0005 under minimum): both limits inside the band
- Press and slip fits checked against crib OD and bore limits for bushings, liners, rests, pads, dowel and plug shank: all stated ranges correct
- Guided length and chip gap against TS-210 5.3 and 5.4 for all four cutters: pass
- Clamp torque: 1,860 lb = 15.5 ft-lb and 2,400 lb = 20 ft-lb are correct; a three-rest balance needs about 2,000 lb at H5, so the claim that one rest lifts at 1,860 lb holds and 2,400 lb is enough
- Weight rebuilt item by item: about 23.4 lb empty, 33.9 lb with the part, within limits
- Height stack: 6.23 overall, .73 under the stud, about 2.11 under the hub, .87 legs to part; nut travel and stud thread reach are enough
- Screw lengths, counterbores, tapped depths, key screw and stud interference in the plug: no clashes
- Bill quantities and part numbers against the December 7 crib count: all listed items are on hand
- Required marking, loading direction, sequence, drilling order and torque notes: present; views, sections and mirrored bottom view are consistent
- TS-210 2.6 title block items: all present except the drawn-by name
- Consumables called for on the details compared with the bill: crimp sleeve and threadlocker are not listed

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **Muse Ember (Meta): nothing**. The jig design for all ten holes is complete and buildable as drawn. The blank drawn-by box, unlisted standard sleeve/threadlocker, and plan-view leader slip do not change any dimension, fit, or build step, as the section and hole table clarify the liner and slip bushing.
- **DeepSeek V4.1 Flash (DeepSeek): 20 minutes**. The jig is well worked out and buildable: sizes, fits, tolerances, bushings, clamp torque and weights all check against TS-210 and the part drawing, and the DXF matches the hole table. Three small defects would still hold up Caprock's approval.
  - Fill in the DRAWN BY box in the title block of all five sheets; only the Caprock approval line may be blank. (5 minutes)
  - Choose and list the crimp sleeve (size to suit the CA-12 cable) and the threadlocker grade, and add both to the parts list. (10 minutes)
  - In the sheet 1 plan view, draw the liner (item 12) as a hidden circle at D1 and D2 and point balloon 12 at it instead of the slip bushing head. (5 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Bushing centers from the locator center, seen from the spindle side with the keyseat at +Y (3.000 radius, part drawing angles clockwise, face A toward the spindle so no mirroring): H1 (1.5000, 2.5981), H2 (3.0000, 0), H3 (1.5000, -2.5981), H4 (-1.5000, -2.5981), H5 (-3.0000, 0), H6 (-1.5000, 2.5981), D1 (0, 3.0000), D2 (2.5981, -1.5000), J1 (2.5981, 1.5000), J2 (-2.5981, -1.5000). The DXF uses the same points at 1:1 with 0,0 at the center.
   - The work **agrees**
2. Locators: seat on face A (outside the register), plug in the bore, key in the keyseat. TS-210 3.3 (.0002 to .0005 under minimum) gives plug dia 2.2498/2.2495 and key width .4998/.4995. Key top must stay under the 1.352 in. keyseat radius.
   - The work **agrees**
3. Bushing bore position zones, TS-210 4.1 (one third, rounded down to .0005): bolt holes .020 gives dia .0065, dowel holes .010 gives dia .0030, jackscrew holes .014 gives dia .0045.
   - The work **agrees**
4. Bushings for a 3/4 in. plate, all in the crib: 6 of P-56-12-.5312 (or H-56-12 type, only 4 on hand), 2 of P-32-12-.3125, 2 liners L-64-12-.7500, slip renewables S-48-12-.3594 for the 23/64 drill and S-48-12-.3755 for the reamer (not the .3750 drill size), 2 lock screws LS-1 at .750 from the bushing center. Guided length .75 meets 1 to 2.5 diameters for all cutters.
   - The work **agrees**
5. Bushing-to-work gap must suit 1/4 to 1 diameter for every cutter: common range .133 to .3125 in., so 1/4 in. high rests work. A gap this size also clears the .125 in. register; otherwise the plate needs relief there. Rests go clear of the holes, e.g. at 180 and 300 degrees (no holes) and 45 degrees.
   - The work **agrees**
6. Clamp: largest thrust is 620 lb at the 17/32 drill; three times is 1,860 lb minimum if thrust acts away from the rests. With a 1/2-13 stud and nut factor 0.20, torque is at least 186 in-lb (15.5 ft-lb). The 3-1/4 OD C-washer CW-050-32, tethered, spans the 2.25 bore and sits on the 3.50 hub; the 2 in. washer would fall through. The flange nut (1-1/8 dia) passes through the bore.
   - The work **agrees**
7. Feet: with 1/4 in. rests the hub end is 2.875 in. below the plate. Adding the 1/2 washer, 5/8 nut and a little stud gives about 4.1 in., plus .50 clearance is about 4.6 in. minimum, so 5 in. feet (JF-1600-5, 6 on hand). The 4 in. foot is too short. Feet must leave .75 in. around the 7.50 flange, so centers are at least 5.00 in. from the jig center with 1 in. feet.
   - The work **agrees**
8. Weight must be calculated and stay within 25 lb empty and 40 lb loaded with the 10.5 lb part. An 8.5 x 8.5 x 3/4 steel plate design comes to about 22 to 23 lb empty, 33 lb loaded. A 1 in. thick plate near 10 in. square goes over 25 lb. Plate needs the upside-down loading stamp because the hub end will also go on the plug.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
