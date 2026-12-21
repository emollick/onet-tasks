# Model a replacement pump impeller for casting

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechanical Drafters](../README.md) › demanding assignment for O\*NET task 20964

> **O\*NET task:** Produce three-dimensional models, using computer-aided design (CAD) software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build finished and casting solid models of an obsolete pump impeller from an old print, a scan of a worn part and plant records, with a short model record. |
|:---|:---|
| Employer (invented) | Five Boroughs Water and Sewer Authority, New York, NY |
| To hand over | Two STEP solid models (finished and casting) and one PDF of up to four pages |
| Time a person needs from scratch | **26 hours** (three estimates: 24, 26, 26) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 31 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Rosemary Coleman <rcoleman@fbwsa.org>  
> **To:** Minh Espinoza <mespinoza@fbwsa.org>  
> **Date:** Monday, December 14, 2026, 8:12 AM  
> **Subject:** EW-3 impeller, solid models for the foundry
>
> Minh,
>
> EW-3 at Tallman Basin is down with a broken impeller. No maker, no pattern, no spare. We are having one poured from a printed mold at Passaic Valley and finishing it in the Shops. I need the solid models from you.
>
> Two models, both STEP:
>
> 1. **Finished impeller**, ready to install in EW-3 and run as it ran before.
> 2. **Casting model**, ready for Passaic Valley to print from. Build it on the full 17 in. diameter with finish stock on top of that, not on EW-3's turned diameter. If Operations ever wants more head I want the metal there.
>
> With them, one PDF of no more than four pages:
>
> - Shaded views of both models. Include one looking straight into the suction with the front shroud cut away so I can see the vanes, and one section through the shaft.
> - The model record per MD-14, with the finished weight. The riggers need the weight too. Tell me what I have to know before I sign the release.
>
> What you have:
>
> - L-2217 sheet 1, the maker's print. Sheet 2 had the vane development and it is gone.
> - Graciela's CMM report and vane points, taken off the old impeller in the scrap cage.
> - The EW pump records, cards and work log.
> - Dwight's field sizes from EW-3, and Darnell's note on the alloy.
> - The foundry's data sheet.
> - MD-14, our modeling standard.
>
> File names per MD-14, asset EW3, part IMP. No detail drawing and no bill of material. The Shops will work from the finished model.
>
> Files go to Frank Spencer by noon Friday to make next week's printer slot. I will read the PDF first and open the models after, so the PDF has to stand on its own.
>
> Rosemary Coleman  
> Supervising Mechanical Engineer, Mechanical Design  
> Bureau of Plant Equipment  
> Five Boroughs Water and Sewer Authority

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-12-03\_EW-3\_field\_sizes.eml](inputs/2026-12-03_EW-3_field_sizes.eml) · email, 1 KB
- [2026-12-08\_impeller\_material.eml](inputs/2026-12-08_impeller_material.eml) · email, 1 KB
- [CMM-26-1187\_report.pdf](inputs/CMM-26-1187_report.pdf) · PDF, 141 KB
- [CMM-26-1187\_vane\_points.csv](inputs/CMM-26-1187_vane_points.csv) · CSV table, 30 KB
- [L-2217\_sht1\_impeller.pdf](inputs/L-2217_sht1_impeller.pdf) · PDF, 729 KB
- [MD-14\_solid\_models\_rev5.docx](inputs/MD-14_solid_models_rev5.docx) · Word document, 37 KB
- [PVAC\_DS-12\_printed\_mold\_data.pdf](inputs/PVAC_DS-12_printed_mold_data.pdf) · PDF, 4 KB
- [TB\_EW\_pump\_records.xlsx](inputs/TB_EW_pump_records.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [EW3-IMP-CAST\_A.step](output/EW3-IMP-CAST_A.step) · STEP file, 11.3 MB
- [EW3-IMP-FIN\_A.step](output/EW3-IMP-FIN_A.step) · STEP file, 11.7 MB
- [EW3-IMP-RECORD\_A.pdf](output/EW3-IMP-RECORD_A.pdf) · PDF, 1.5 MB

EW3-IMP-RECORD\_A.pdf (the first 2 of 4 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="EW3-IMP-RECORD_A.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="EW3-IMP-RECORD_A.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Rosemary,
>
> The EW-3 solid models and the four-page PDF are ready for your review. I read both STEP files back in, and each is one valid closed solid. Nothing has gone to Frank Spencer. That waits on your release, and his cutoff is noon Friday.
>
> **Weights:** 73 lb finished and 96 lb as cast, before gates and risers. I used the handbook density for C95800, .276 lb/cu in.
>
> **Before you sign:**
>
> 1. **Hand.** The scanned impeller came out of EW-2, which turns the opposite way from EW-3. I mirrored the vanes. A straight copy would have run backward.
> 2. **Front ring land.** It is 9.292 in., not the print's 9.250, to hold .020 clearance in the 9.312 ring Dwight is keeping. The rear land is 9.250 and is right only with the new TB-0417 ring fitted.
> 3. **Outside diameter.** The finished part is 16 1/4 in., as EW-3 has run since 2008. The casting is full 17 in. plus stock, but that extra metal is gone once the Shops turn this one. If you want metal for more head, buy a second casting and leave it unturned. At 17 in. the motor went over nameplate in 2008.
> 4. **Keyway depth.** No source gives it, so I used the standard depth for a 5/8 in. square key. Dwight has to check it before the Shops cut it. It does not hold up the foundry.
> 5. **Vanes.** EW-2 had been cut to 15 1/2 in., so the last 3/8 in. of the finished vane follows the print's outlet angle, not a measurement. I left the welded vane and the worn faces out of the fit.
>
> The casting file is already at pattern size, with 1/4 in. per ft shrink in it. Frank must not scale it again.
>
> **Your decision: do the Shops dress the vane inlets to 3/16 in., or do they stay at 1/4 in.?**
> - The print calls for 3/16 in. at the inlet nose, and Passaic Valley's minimum in this alloy is 1/4 in. I made the casting 1/4 in. there and the finished model 3/16 in.
> - I recommend dressing them by hand through the eye. Leaving them closes the inlet about 4%.
> - The casting file is the same either way, so this need not hold Friday.
> - Pouring at 3/16 in. would need Frank's written agreement before the order and a new casting file.
>
> Files are in output/:
> - EW3-IMP-FIN_A.step
> - EW3-IMP-CAST_A.step
> - EW3-IMP-RECORD_A.pdf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Both models are sound single solids with the right rotation, sizes, shrink and stock, and the PDF flags the real decisions. The overstated scan match is still within the foundry's own casting tolerance, so it changes nothing.
- **Nothing** (counts). Both models are sound, turn the right way, and follow the print, field sizes and foundry rules. The overstated scan match is still within normal casting tolerance and changes nothing. Open decisions are clearly flagged.
- **Nothing**. Both models are sound single solids with the right rotation, sizes, stock and shrink, and the PDF flags the real decisions. The overstated scan match is smaller than casting tolerance and changes nothing anyone would do.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The record says the modeled vanes match the scanned old impeller within 0.16 mm on average and 0.5 mm at worst. Measured on the issued model, unworn points are about 0.3 mm off on average and 0.72 mm at worst. The vane shape is still sound. *(fact or figure)*

The verdict: Both models are sound: correct rotation, diameters, ring fits, finish stock, shrink and weight, and the PDF puts the decisions to be made up front. The only fault is a slightly flattering figure for how closely the vanes match the old impeller.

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
| What it does best | It catches that the scanned impeller is the wrong hand, mirrors it, and sizes the front ring land to the oversize casing ring. | It catches that the scanned impeller is the wrong hand, mirrors it, and sizes the diameter and front ring to suit EW-3 as it stands. | It catches that the scanned impeller is the wrong hand, mirrors the vanes, and sizes diameter, ring land, stock and shrink correctly from scattered records. |
| What holds it back | The record overstates how closely the modeled vanes match the scan, claiming 0.5 mm at worst when the measured figure is about 0.72 mm. | The record overstates how closely the modeled vanes match the scan: about 0.3 mm average error, not the 0.16 mm claimed. | The record overstates how closely the modeled vanes match the scan, and the finished model relies on hand dressing six vane inlets. |
| Why this grade | Both models open as sound solids with the right rotation, sizes, shrink and finish stock. The PDF states plainly what must be decided before signing. Only a small overstatement of vane fit was found. | Both models are usable as sent, with correct rotation, fits, shrink and machining stock. The PDF tells the engineer plainly what to decide before signing. Many professionals would miss at least one of these traps; the only slip is harmless. | Both models open as valid solids at the right sizes, and the traps that would ruin the casting were all caught. The PDF tells the engineer plainly what to decide. The one slip is harmless. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read both STEP files back: AP214, mm. Each is one valid closed solid, and the self-intersection check found no fault.
- Measured FIN: O.D. 16.250, bore 2.500, front land 9.292, rear land 9.250, Z faces 0 / .625 / 4.875 / 6.000, keyway .625 wide with floor at 2.778 on +Y, six 5/8 holes on 5 1/2 B.C. All match the PDF and the sources.
- Measured CAST after taking out 1.02083: O.D. 17.500, lands 9.792 and 9.750, bore 1.875, Z faces -.250 / .375 / 5.125 / 6.250. Stock and shrink agree with DS-12.
- Hand: the scan sweeps clockwise outward seen from the suction (EW-2). The model sweeps counter-clockwise, so EW-3 turns clockwise facing the suction. Correct.
- Vane thickness normal to the vane: FIN tapers from 3/16 at the nose to .3125 at 10 in. dia.; CAST tapers from 1/4 to .3125. Outlet angle is about 22.5 degrees. Inlet edge position matches the print.
- The six vanes are identical and exactly 60 degrees apart.
- Fillets: no sharp internal corners in CAST. The only ones in FIN are the keyway corners.
- Weights: 265.7 cu in. gives 73.3 lb finished, and 346.4 cu in. gives 95.6 lb cast. These agree with the stated 73 and 96 lb.
- Worked-out sizes: front land 9.312 - .020 = 9.292, keyway formula = 2.778, passage at 16 1/4 = 1.789. All correct.
- Measured all 806 scan points, mirrored, against the FIN surfaces. The shape is good and the V4 weld and worn faces are rightly left out, but the stated fit figures were not reproduced.
- Looked at all four PDF pages: the required views are present and readable, and labels and dimensions match the models.

Inspector 2:

- Hand: EW-2 is CW from the coupling and EW-3 is CW facing the suction (card and Dwight's arrow), so they are opposite. The model is mirrored, and its vanes sweep back correctly for CW rotation facing the suction. Right.
- STEP files read back: both AP214, mm, one valid closed solid each. Origin is at the finished hub face, +Z to the suction, keyway on +Y. Self-intersection check on CAST is clean. Right.
- FIN sizes measured in the file: O.D. 16.250, front land 9.292, rear land 9.250, bore 2.500, keyway floor 2.778, hub nose 4.875, eye face 6.000, 6 x 5/8 holes on 5 1/2 B.C., 6 degree shroud and 3, 1 1/4, 3/4 and 1/4 radii. All match L-2217, the work log and Dwight's sizes.
- Front land: 9.312 ring less .020 gives 9.292. Keyway formula gives 2.778. Right.
- CAST sizes measured in the file after dividing by 1.02083: O.D. 17.500, lands 9.792 and 9.750, bore 1.875, faces +1/4 in. No keyway or balance holes. Matches DS-12 stock, shrink and core limits, and every mm figure in the page 3 table.
- Vane thickness by sections: FIN about 3/16 at the nose to 5/16 at 10 in. dia. CAST about 1/4 to 5/16, never under the foundry minimum. Right.
- CAST internal corners: the edge-angle scan found no sharp internal corners, and vane root fillets are present. Right.
- Scan points, mirrored, laid on FIN: unworn faces sit about 0.2 to 0.35 mm off and no rotation improves the fit. Wear on the convex face near the rim is about 2 mm, and V4 is up to about 5 mm proud, as the record says.
- Vane angles: outlet about 22.5 to 23 degrees. Inlet about 29 to 30 degrees at the hub and about 23 to 24 degrees near the shroud. Consistent with the print.
- Weights: the files give 265.7 cu in. and 73.3 lb finished, and 346.4 cu in. and 95.6 lb cast at .276 lb/cu in. The stated 73 and 96 lb are right.
- PDF: four pages, with shaded views of both models, suction view with the shroud cut away, shaft section, and an MD-14 record with sources, worked sizes, assumptions and open items with names. All readable and all present.
- File names follow MD-14 clause 6.1. Message and PDF agree with each other and with the inputs.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO CHECK. Any free STEP viewer with section and measure tools will do. Origin is on the shaft axis at the hub face on the coupling side, +Z toward the suction, keyway on +Y. If the worker used another origin, shift first and do not penalize it here. FINISHED MODEL, inches: OD 16.250; bore 2.500; keyway .625 wide, 2.778 from far side of bore; front land 9.292; rear land 9.250; hub faces at Z 0 and 4.875; rear ring face Z .625; back shroud Z 1.500 to 1.875; passage width 1.750 at 17 in. diameter (about 1.79 at 16.25); front shroud faces sloped 6 degrees; eye 8.000; eye face Z 6.000. Keyway depth by B17.1: drop from bore top to key corner = (2.5 - sqrt(2.5^2 - .625^2))/2 = .0397; depth = 2.5 - .0397 + .3125 + .005 = 2.778. VANES: 6. Mid-vane polar angle at Z = 63.5 mm (2.5 in.), relative to radius 7 in., hand for EW-3: radius 4 in. -65.2, 5 in. -39.7, 6 in. -18.7, 7.75 in. +13.3, 8.125 in. +19.7, 8.5 in. +26.0, 8.75 in. +30.0 degrees. At Z = 82.5 mm (3.25 in.): 4 in. -68.4, 5 in. -40.8, 6 in. -18.9, 8.125 in. +19.8. Using the plain average of the two worn faces shifts these by under 1.5 degrees, so judge wear by thickness (c2), not by this table. The outlet thickness measured on the worn scan is about 5.1 to 6.5 mm against 7.9 mm on the print. Volume of the finished part is about 263 cu in. without vane root fillets and 265 with them, giving about 73 lb at 0.276 lb/cu in. Some free CAD software misreports the volume of models with complex curved faces; if a figure looks odd, check it in a second program or from a fine mesh. CASTING MODEL, inches before shrink: OD 17.500; front land 9.792; rear land 9.750; bore 1.875; hub faces Z -.250 and 5.125; rear ring face Z .375; eye face Z 6.250. Multiply by 1 + .25/12 = 1.02083 for the exported size: OD 17.865 (453.8 mm), front land 9.996 (253.9), rear land 9.953 (252.8), bore 1.914 (48.6), overall length 6.635 (168.5). ACCEPTABLE ALTERNATIVES: shrink taken as 1/(1 - .25/12) = 1.0213; a casting nose thickened to 1/4 in. or left at 3/16 with the foundry's agreement asked for; front land 9.290 to 9.293; any angle between the vanes and the keyway, since the sources do not fix it (the print's end view shows one balance hole in line with the keyway, so the simplest answer is to turn the vane set until all six holes sit between vanes); a bore modeled anywhere from 2.500 to 2.501.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Hand. The CMM report says the scanned impeller is from EW-2. The EW-1/EW-2 card gives rotation CW viewed from the coupling end. The EW-3/EW-4 card gives CW facing the suction nozzle. Both say CW but from opposite ends, so the pumps turn opposite ways. Dwight's email about the casting arrow confirms EW-3. Print note 7 says both hands were made. A professional knows vanes on this kind of pump lean back from the direction of rotation, checks that the scan fits EW-2, and mirrors it.
- Wear. Neither face of the scanned vanes can be trusted along its whole length. The convex (pressure) face is worn from about 6 in. radius outward, up to about 2 mm at the rim. The concave (suction) face is pitted near the inlet toward the front shroud, up to about 1.8 mm. The inlet edge has eroded back 2 to 7 mm. Where both faces are sound (radius 5 to 5.9 in.) thickness measures about 7.9 mm, which proves the print figure. The right method offsets the print thickness from whichever face is sound.
- Repaired vane. V4 is 1.5 to 4 mm too thick over its outer half and slightly out of position. The work log records a weld repair on an EW-2 vane in 2003. It must be left out, not averaged in.
- Missing outer vane. EW-2 was turned to 15 1/2 in., EW-3 runs at 16 1/4 and the casting goes to 17 1/2 before shrink. The vane must be carried on past the data using the 22 1/2 degree outlet angle on the print.
- EW-3 sizes. The print's 9.250 front land is wrong for EW-3 because its casing ring was made oversize at 9.312 in 2019. The worn rear ring is being replaced, so its measured size is not used. The current turned diameter is 16 1/4, not the earlier 15 3/4.
- Casting. The foundry prints exactly what it is sent, so stock and shrink must be in the model. Shrink follows the new alloy, not the old. Stock goes only on surfaces marked f. The keyway and small holes are left out. The 3/16 in. nose is under the foundry's 1/4 in. minimum for this alloy, so the print and the foundry sheet cannot both be followed without a decision.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 14 | Both models are the hand EW-3 needs, which is opposite to the scanned impeller. | Open each STEP file and look into the suction (the 8 in. eye faces you, +Z toward you). Follow any vane from the center outward. It must sweep COUNTER-CLOCKWISE (polar angle increases with radius). The raw scan sweeps clockwise, so the vanes had to be mirrored. The PDF should say the scanned impeller came from EW-2 and is the other hand. |
| c2 | 9 | Vane thickness is the design thickness, not the worn thickness of the scanned vanes. | Cut the finished model at Z = 63.5 mm (2.5 in.). Measured square to the vane, thickness is 7.9 mm (5/16 in.) within 0.3 mm at every radius from 5 in. (127 mm) to the outside, and tapers evenly to about 4.8 mm (3/16 in.) at the nose. All six vanes are the same. |
| c3 | 9 | Vane curve matches the original, taken from unworn faces and leaving out repaired vane V4. | On the Z = 63.5 mm cut of the finished model, take the polar angle of the middle of one vane at each radius and subtract the angle at 7 in. (177.8 mm). Expect, within 1.5 degrees: 4 in. (101.6 mm) -65.2; 5 in. (127 mm) -39.7; 6 in. (152.4 mm) -18.7; 7.75 in. (196.9 mm) +13.3. Reverse all signs if the hand is wrong; hand is marked in c1 only. The record says which face was trusted where, and that V4 was left out. |
| c4 | 10 | Vanes run full design length, from print inlet edge to the outside diameter in both models. | Inlet: nose starts at 6 in. diameter on the hub and 8 3/8 in. diameter on the front shroud, straight between (on the Z = 82.5 mm cut the nose is at radius 86.8 mm, within 1.5 mm). Outlet: vanes reach the rim in both models. In the finished model the angle from 7 in. radius to the rim at 8.125 in. is 19.7 degrees, within 1.5. In the casting model it is about 30 degrees from scaled radius 7 in. (181.5 mm) to the rim at 8.75 in. (226.9 mm), within 3. |
| c5 | 10 | Finished outside diameter and both ring lands are right for EW-3. | Outside diameter 16.250 in. (412.75 mm), from the 2008 turning record. Front ring land 9.292 in. (236.02 mm), which is the 9.312 oversize casing ring less .020 clearance. Rear ring land 9.250 in. (234.95 mm), which is a new 9.270 ring less .020. Each within .003 in. for lands and .02 in. for outside diameter. |
| c6 | 5 | Keyway is 5/8 in. wide and cut to the standard depth. | Width .625 in. (15.9 mm), full length of the hub, centered on +Y. Distance from the far side of the 2.500 bore to the keyway floor is 2.778 in. (70.56 mm) by ANSI B17.1. Accept 2.773 to 2.785 in. |
| c7 | 5 | Six balance holes are in the finished model and all fall clear of the vanes. | Six 5/8 in. (15.9 mm) holes, equally spaced on a 5 1/2 in. (139.7 mm) circle, through the back shroud. Every hole opens into the passage between two vanes and does not cut into a vane or its root fillet. The print does not give their angle to the vanes, so the worker had to choose it. |
| c8 | 10 | Casting model is at pattern size: correct stock, then 1/4 in. per foot shrink. | Expected sizes as exported, within 0.5 mm: outside diameter 453.8 mm (17.5 x 1.02083 = 17.865 in.); overall length along the shaft 168.5 mm; front ring land 253.9 mm; rear ring land 252.8 mm; cored bore 48.6 mm. These are 1/4 in. stock per surface on diameters and faces, 5/16 in. per surface in the bore, and shrink for C95800. A scale of 1.0213 is also acceptable. |
| c9 | 7 | Casting model adds stock only to machined surfaces and leaves out machined-only details. | Stock is on the surfaces marked f: outside diameter, both ring lands, rear ring face, both hub faces, eye face and bore. None on vanes, passage walls, outer shroud faces, hub outside or 8 in. eye. Check: passage width at the 17 in. diameter (scaled) is still 1.75 in. x 1.02083 = 45.4 mm. No keyway and no 5/8 in. balance holes. The bore is cored. |
| c10 | 5 | Worker sees that the vane nose is thinner than the foundry will pour. | The print nose is 3/16 in.; the foundry's smallest section for aluminum bronze is 1/4 in. The PDF says so and gives a decision: either the casting nose is thickened to at least 1/4 in. for hand dressing to 3/16, or it is kept at 3/16 and must be agreed with Frank Spencer before the order. Either choice is acceptable. |
| c11 | 4 | Root fillets are modeled where the vanes meet the hub and front shroud. | Both models show 3/16 in. (4.8 mm; slightly larger in the casting) rounded fillets along both sides of each vane at both walls. |
| c12 | 4 | Finished weight in the PDF is right for the model and the new alloy. | Between 71 and 75 lb, with the C95800 density stated (about 0.276 lb/cu in., 7.64 g/cc). Expected about 73 lb from about 265 cu in. |
| c13 | 4 | Each file is one closed solid with smooth vane surfaces, shown in clear views. | Each STEP file opens as exactly one closed solid. Vanes are smooth curved surfaces with no flats, ripples, steps or gaps at the walls. The PDF has clear shaded views of both models, including one into the suction with the front shroud cut away and one section through the shaft. |
| c14 | 4 | PDF tells Rosemary which vane geometry was never measured and needs settling before release. | It says the scan stops at 15.5 in. diameter (EW-2 was turned down), so the vanes beyond that, up to the 17 in. casting, were extended using the print's 22 1/2 degree outlet angle. It names a sensible check or a person to accept it, for example measuring the EW-4 impeller, which is the same hand and 16 3/4 in. |

Fatal mistakes:

- Both models are the scanned (EW-2) hand and nothing in the PDF warns of it. The impeller would be cast backwards for EW-3 and be scrap.
- The STEP files do not open, or contain only surfaces or a mesh, so the foundry cannot print from them.
- The vanes are missing, or are invented and bear no relation to the scan points.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
