# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## T-88231\_RevB\_check\_report.docx

[Open the file](output/T-88231_RevB_check_report.docx) · Word document, 140 KB

| **Tool**        | Drill and ream jig, seal ring pin holes                | **To**         | Hannah Morgan, Field Tooling |
|-----------------|--------------------------------------------------------|----------------|------------------------------|
| **Checked to**  | TDR-26-1187 Rev C, 7126D40 Sh 3 Rev H, TDS-014 Issue 9 | **For**        | Thursday, November 19, 2026  |
| **Set checked** | T-88231-1 to -4 Rev B, prints and DXF                  | **Checked by** |                              |

#### 1 Disposition: RC, return for correction and recheck

**Do not release Rev B.** There are 15 findings: 6 Critical, 7 Major, 2 Minor. Cut from the issued CAD, the jig would put six of the twelve holes .55 to .73 in. out of place, break three of them into the cooling air holes, and drill every hole past the depth limit. The mirrored pattern still lines up with the tapped holes, so bolting up would not show the error. A wrong hole in this flange cannot be repaired in the field.

- **For Roger:** give up the November 23 slot and book December 7. The jig can still be in Orlando by January 4. There is no second slot behind it.

- **For Albert:** his eight-screw concession is accepted. The aluminum plate is not. His email leaves that to you and is not a concession to TDR 3.3. Aluminum takes the tool error to .0159 in. on Unit 1 and .0248 in. on Unit 2 at 105°F, against a limit of .0070. A thinner steel plate meets the weight limit at 31.5 lb.

- **Print against CAD:** 4 dimensions disagree (findings 2, 7, 9, 14). The print is right in three and the CAD in one.

#### 2 Findings and corrections

| **No.** | **Grade** | **Sheet** | **What is wrong**                                                                                                                                                                                                                        | **What to change**                                                                                                                                                                                             |
|---------|-----------|-----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1       | Critical  | 2         | **Hole pattern is mirrored.** The view moved to the contact face but the holes still run clockwise. Seen from that side they must run counterclockwise. Holes 2, 3, 5, 8, 10, 11 miss; 2, 5 and 10 cut into cooling air holes.           | Mirror the 12 liner bores and 8 screw holes about the Y axis, in CAD and print. Change the sign of every X in the table; leave Y. Note to read COUNTERCLOCKWISE. Keep the contact face view. Sheet 1 is right. |
| 2       | Critical  | 2         | **Bore 9 is .050 out in the CAD** (Y -2.7676). The table and sheet 1 have -2.7176.                                                                                                                                                       | Move bore 9 in the CAD. After mirroring it is X +10.1422, Y -2.7176.                                                                                                                                           |
| 3       | Critical  | 3         | **Drill stop is too deep.** 2.918 is set to the drill corner, but 1.500 max is to the point. The 118° point adds .146, so depth is 1.626 and the wall at the cooling annulus is .124, against .25 min.                                   | Dimension to the drill point: **2.323 ±.005** with the .420 plate. Gives 1.465 ±.020 to the point, .255 wall at worst, 1.299 full diameter at least.                                                           |
| 4       | Critical  | 1, 2      | **Aluminum plate.** Same temperature is not same size: parts are sized at 68°F and aluminum grows twice as fast as the rotor. That adds .0095 at 105°F. Below about 62°F the jig will not go on Unit 1.                                  | Plate in 4140 prehard, .420 ±.005 thick, through bore. Details in section 3. Delete hard anodize.                                                                                                              |
| 5       | Critical  | 2         | **Spigot bore does not fit Unit 2.** Its spigot was skimmed in 2021 and measures 17.9905 to 17.9912. Clearance is .0105, not .0020. Tool error is .0153 at 68°F.                                                                         | Two exchangeable locating rings, one bored for each unit (section 3). Tighten liner bore position to Ø.0015.                                                                                                   |
| 6       | Critical  | 3         | **Clocking pin is relieved the wrong way.** The flat puts the full diameter in line with the spigot center. It locates radially a second time, will not enter on Unit 1 (Datum C is .0032 off radius), and leaves .007 of clocking play. | Turn the flat 90°, square to the .500 relief width, so the full diameter points around the circle.                                                                                                             |
| 7       | Major     | 3         | **Pin is .800 long in the CAD**, .600 on the print. It bottoms in the .750 deep Datum C hole and holds the jig off by about .05.                                                                                                         | Correct the CAD to .600.                                                                                                                                                                                       |
| 8       | Major     | 2         | **Chamfer .030 does not clear the spigot fillet** (R.090 max, .080 to .085 as found). Jig stands off Datum A by .02 or more.                                                                                                             | .110 ±.010 x 45° on the bore of both rings. Leaves .245 of straight bore on the spigot.                                                                                                                        |
| 9       | Major     | 2         | **Screw circle is 23.875 in the CAD**, 24.000 on the print. Holes are .063 off with .031 to give. Screws will not enter.                                                                                                                 | Draw the circle at 24.000.                                                                                                                                                                                     |
| 10      | Major     | 1         | **Screws too long.** 2.50 needs 1.366 of thread; 1.250 is full. They jam before clamping.                                                                                                                                                | .750-10 x 1.50, no washers. Engagement 1.080, against .750 min.                                                                                                                                                |
| 11      | Major     | 1, 4      | **Lanyard attachment only on the stop collar.** TDR 3.10 wants it on every loose item.                                                                                                                                                   | .125 hole through heads of items 6 and 10. Groove .125 wide x .06 deep on heads of items 4 and 5. Item 7 goes.                                                                                                 |
| 12      | Major     | 1, 2      | **No lock for the slip bushings.** Note 5 refers to one that is not in the BOM or on the plate.                                                                                                                                          | Add 12 lock screws for style SF, with tapped holes beside the liner bores.                                                                                                                                     |
| 13      | Major     | 2, 3      | **Pin cannot take Datum C radius variation**, even turned. A .125 land floats .0020; Unit 1 needs .0032. Pin bore radius is also open at ±.010.                                                                                          | Land .020 ±.005. Pin bore radius 10.500 ±.001. Floats .0060, enough for the drawing limit of ±.005.                                                                                                            |
| 14      | Minor     | 1         | Plate OD printed 25.750. CAD and sheet 2 are 25.500.                                                                                                                                                                                     | Print 25.500.                                                                                                                                                                                                  |
| 15      | Minor     | 1, 3      | Stop collar set screw not in BOM. Items 8, 11, 12 have no balloon. Handle height and jack screw projection not stated (TDR 3.8).                                                                                                         | Add 10-32 x .25 set screw and balloons. Jack screws 1.25 long. Handle height 1.75 max.                                                                                                                         |

#### 3 Recommended cure for findings 4 and 5

**One-piece steel plate, .420 thick, with two exchangeable steel locating rings.** Rotor and jig then grow together, and each unit gets a bore that fits it.

- **Plate:** 4140 prehard, 28 to 32 HRC, stress relieved, 25.500 OD. Bore 18.750 through, counterbored 19.400 x .210 deep from the operator face to take the ring.

- **Rings:** 4140, flush both faces, 8 flat head screws and 2 dowels. Finish each bore in the plate, to repeat within .0002 radial. Ring 1 (Unit 1 and fleet) Ø18.0002 +.0005/-.0000. Ring 2 (Unit 2) Ø17.9916 +.0005/-.0000. Etch the bore size and unit on each.

- **Check before drilling:** mic the spigot, match it to the ring, then confirm a .002 feeler will not enter at four places.

- **Parts that follow the thickness:** liners and slip bushing bodies .405 +.000/-.010, liner ID to apply after pressing. Pin shank .375, flat centered .210 from the shoulder and .250 long, plate set screw .210 from the contact face.

- **Handles:** move to the plate, 11.600 radius, at 78.75° and 258.75° clockwise from the pin, operator view.

(picture)

**Tool error, inches diameter** (TDS-014 section 5, straight addition; all columns but the first at 105°F, the worst case)

| **Contributor**                     | **Sanlando** | **Rev B, Unit 1** | **Rev B, Unit 2** | **Cure, Unit 1** | **Cure, Unit 2** | **Cure, fleet limits** |
|-------------------------------------|--------------|-------------------|-------------------|------------------|------------------|------------------------|
| Liner bore position                 | .0020        | .0020             | .0020             | .0015            | .0015            | .0015                  |
| Spigot clearance at 68°F            | .0020        | .0016             | .0105             | .0013            | .0016            | .0017                  |
| Temperature, spigot and hole circle | 0            | .0095             | .0095             | .0004            | .0004            | .0004                  |
| Ring repeat in plate                | \-           | \-                | \-                | .0004            | .0004            | .0004                  |
| Bushings, reamer and clocking pin   | .0028        | .0028             | .0028             | .0028            | .0028            | .0028                  |
| **Total, limit .0070**              | **.0068**    | **.0159**         | **.0248**         | **.0064**        | **.0067**        | **.0068**              |

**The cure against the rest of the TDR.** Every requirement is on the TDR check tab; these are the ones the change touches.

| **TDR**       | **Requirement**                     | **With the cure**                                                                                                |
|---------------|-------------------------------------|------------------------------------------------------------------------------------------------------------------|
| 3.4           | Units 1, 2 and fleet, no rework     | Ring change only, verified before drilling. Zero clearance or better at 35°F on both units and at drawing limits |
| 3.6, 3.7      | 35 lb max, one piece preferred      | 31.5 lb at maximum thickness, plate and ring lifted as one                                                       |
| 3.8           | 25.625 dia., 2.25 projection        | 25.500. Screw heads 1.170, bushing heads .858, handles 2.17 at the 1.75 height limit                             |
| 3.9           | Engagement .750 min                 | 1.080, inside 1.250 of full thread                                                                               |
| 3.10, TDS 6.1 | Gap .030 max, guide length .750 min | Gap .030 at worst. Guide length .823 at worst                                                                    |
| 3.11          | Jack off the spigot                 | .83 of travel against a .385 high spigot                                                                         |

**Turned down:** 1.00 thick steel in halves is 37.5 lb a piece before bushings, over the limit, and adds a joint error. Titanium at 1.00 is 42 lb. Invar has nearly the same temperature error as aluminum. Centering screws set by feeler would also fit any spigot, but they put the hole position in the hands of one person working alone on a vertical face.

#### 4 Where Darnell's twelve comments stand

Sanlando shows all twelve closed. **Seven are closed. Five are open: 2, 4, 5, 8 and 12.**

| **No.** | **Comment**             | **Status** | **What the Rev B drawings show**                                                            |
|---------|-------------------------|------------|---------------------------------------------------------------------------------------------|
| 1       | Part drawing Rev H      | Closed     | Rev H on all four sheets                                                                    |
| 2       | Plate over 35 lb        | **Open**   | 28.6 lb confirmed, but the aluminum that achieves it fails TDR 3.3. Findings 4, 5           |
| 3       | 12 liners               | Closed     | BOM quantity 12                                                                             |
| 4       | Show contact face       | **Open**   | View turned, holes not mirrored. The answer to this comment created finding 1               |
| 5       | Lanyards                | **Open**   | Stop collar has a hole. Slip bushings, screws, washers and jack screws do not. Finding 11   |
| 6       | Jacking screws          | Closed     | Two 1/2-13 at 90° and 270°. Length changes under finding 15                                 |
| 7       | Separate reamer bushing | Closed     | Item 5, .5004 to .5007, correct to Appendix A                                               |
| 8       | Stop setting and depth  | **Open**   | Setting and calculation added, but both ignore the drill point. Finding 3                   |
| 9       | Bore position .005      | Closed     | Now .002, inside the .0028 allowed. Goes to .0015 for finding 5. Bore 9 is a separate error |
| 10      | Bushing hardness        | Closed     | RC 62 to 64 on sheet 4                                                                      |
| 11      | Handles                 | Closed     | Two, operator side. They move under finding 4                                               |
| 12      | Relieved, keyed pin     | **Open**   | Relieved and keyed, but keyed 90° out. Finding 6                                            |

#### 5 What this does to the dates

| **Date**         | **Step**                                        | **Effect**                                                                                                                                                                 |
|------------------|-------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Fri Nov 20       | This report to Sanlando; December 7 slot booked | Answer is inside their deadline. November 23 slot is lost                                                                                                                  |
| Wed Dec 2        | Rev C prints, CAD and notes due back (proposed) | Seven working days, with Thanksgiving out. Get Sophia to commit to this date on Friday                                                                                     |
| Fri Dec 4        | Recheck done and release signed (proposed)      | **No slack.** Two days for a full recheck, and no known slot after December 7                                                                                              |
| Mon Dec 7 to 28  | Three-week build                                | Sanlando to confirm three weeks covers two ground rings. Order the 4140 now; cut nothing                                                                                   |
| Mon Jan 4        | Orlando trial fit                               | Holds, with one week spare over the holidays. Have Sanlando ship a measured report of all 12 bores and the pin against each ring bore; a trial fit will not prove position |
| Jan 11 and Feb 8 | Unit 2, then Unit 1                             | Both hold. Ring 2 first, then ring 1                                                                                                                                       |

#### 6 Assumptions and points to confirm

- **Rotor expansion** is not in the folder. I used 6.5 millionths per °F (4140 at 6.8, 6061 at 13.1). Ask Rotor Engineering for the DR-SPEC 2204 figure. No likely value rescues the aluminum plate. The steel cure stays inside .0070 down to 6.1 on Unit 1, 6.3 on Unit 2 and 6.4 for a fleet spigot at the drawing limits. Get this figure before Rev C is signed.

- **7126D40 for Albert:** 1.500 max depth with the annulus at its 1.740 minimum leaves .240, less than the .25 in note 2. I worked to 1.490, which meets both.

- **Weights** of handles, pin and jack screws are Sanlando's; lock screws are an estimate. Rev C must restate the weight from the final CAD.

## T-88231\_RevB\_dimension\_check.xlsx

[Open the file](output/T-88231_RevB_dimension_check.xlsx) · Excel workbook, 50 KB

**Sheet: Read me**

| T-88231 Rev B, dimension check sheet |   |
|---|---|
| Drill and ream jig, seal ring pin holes. TDR-26-1187 Rev C. Part 7126D40 Sheet 3 Rev H. TDS-014 Issue 9. |   |
| Disposition | RC: return for correction and recheck. Not released for manufacture. |
| Dim check | Every dimension, note value and BOM size on sheets 1 to 4. Measured values come from the DXF entities, divided by the view scale. Finding numbers match the report and the marked prints. |
| Hole table | Sheet 2 liner bore table line by line: against its own angles, against the sheet 2 CAD, and against the part. Sheet 1 CAD and the eight screw holes are below it. |
| Tool error | TDS-014 section 5 sum for Rev B as used, and for the recommended cure. Change the blue inputs and everything follows. |
| Weight | Rev B as drawn, the recommended steel plate, and the options turned down. |
| Depth and fits | Drill stop, screw engagement, spigot fillet, clocking pin, bushing gap and guide length. Rev B beside the recommended cure. |
| TDR check | Each TDR-26-1187 requirement against Rev B and against the recommended cure. |
| Colours | Blue = input read from a source document or an assumption. Black = formula or text. Red result = not acceptable. |
| Print vs CAD | TDS-014 8.3: any difference over .001 in. is flagged. |
| Assumed | Expansion per deg F: 6061 13.1e-6, 4140 6.8e-6, rotor NiCrMoV forging 6.5e-6. The rotor value is not in the folder; confirm it with Rotor Engineering. Steel density .283 lb/cu in is the figure behind Sanlando's 75.1 lb. Handle, pin and jack screw weights are Sanlando's. |
| Accepted | Eight hold-down screws instead of 16: Albert Singh's written concession to TDR 3.9, 13 Nov 2026. It covers the number of screws only. |
| Checked by |   |
| Date |   |

**Sheet: Dim check**

| Dimension check, all four sheets |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Measured = CAD length in the DXF / view scale in model space (model space of sheets 1 and 2 is full size; section B-B is drawn 2x, detail C 8x; sheets 3 and 4 details 2x, drill stop 1x). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Sheet | View | Feature | Printed | Printed nominal | CAD length as drawn | View scale in model | Measured | Printed less measured | Print vs CAD | Required min | Required max | Requirement | Source | Finding |
| 1 | 1 | Plan | Plate OD | Ø25.750 | 25.75 | 25.5 | 1 | 25.5 | 0.25 | DIFFERS | 25.49 | 25.51 | Agree with sheet 2 (25.500). 25.625 max envelope | TDR 3.8; TDS 3.5 | 14 |
| 2 | 1 | Plan | Plate ID (no callout) | none |   | 16.5 | 1 | 16.5 | - | - | 16.49 | 16.51 | Agree with sheet 2, 16.500 | TDS 3.5 |   |
| 3 | 1 | Plan | Hold-down screw circle | Ø24.000 B.C. | 24 | 24 | 1 | 24 | 0 | agrees | 23.99 | 24.01 | 24.000 B.C. of tapped holes | 7126D40 |   |
| 4 | 1 | Plan | Liner circle | Ø21.000 B.C. | 21 | 21 | 1 | 21 | 0 | agrees | 20.999 | 21.001 | 21.000 B.C. basic | 7126D40 |   |
| 5 | 1 | Plan | Handle spacing | 18.000 | 18 | 18 | 1 | 18 | 0 | agrees | 17.99 | 18.01 | Agree with sheet 2 | TDS 3.5 |   |
| 6 | 1 | Plan | Handle centers | 4.000 | 4 | 4 | 1 | 4 | 0 | agrees | 3.99 | 4.01 | Agree with BOM item 9, 4.00 centers | TDS 3.5 |   |
| 7 | 1 | Plan | Liner positions, 12 (CAD) | none |   |   |   | - | - | - |   |   | Clockwise from pin in operator view. All 12 correct, hole 9 included. See Hole table | 7126D40 |   |
| 8 | 1 | Plan | Flange OD, phantom | none |   | 26 | 1 | 26 | - | - | 25.99 | 26.01 | 26.000 | 7126D40 |   |
| 9 | 1 | Plan | Screw head dia., item 6 | none |   | 1.125 | 1 | 1.125 | - | - | 1.11 | 1.13 | Standard .750 cap screw head 1.125 | Reference |   |
| 10 | 1 | Plan | Jack screw position, radius | on 21.000 B.C. | 10.5 | 10.5 | 1 | 10.5 | 0 | agrees | 10.49 | 10.51 | Two jacking screws, at 90° and 270° | TDR 3.11 |   |
| 11 | 1 | Plan | Clocking pin dia. (hidden) | none |   | 0.7495 | 1 | 0.7495 | - | - | 0.7493 | 0.7495 | Agree with sheet 3 | TDS 3.5 |   |
| 12 | 1 | Section B-B | Plate thickness | 1.000 | 1 | 2 | 2 | 1 | 0 | agrees | 0.995 | 1.005 | Agree with sheet 2. Changes to .420 under finding 4 | TDS 3.5 |   |
| 13 | 1 | Section B-B | Projection over screw heads | 1.884 REF | 1.884 | 3.768 | 2 | 1.884 | 0 | agrees |   | 2.25 | 2.25 max from Datum A | TDR 3.8 |   |
| 14 | 1 | Section B-B | Bushing head top to contact face | 1.438 REF | 1.438 | 2.876 | 2 | 1.438 | 0 | agrees | 1.428 | 1.448 | 1.000 + .438 | Arithmetic |   |
| 15 | 1 | Section B-B | Spigot recess depth | .437 | 0.437 | 0.874 | 2 | 0.437 | 0 | agrees | 0.385 |   | Clear spigot height .385 max | 7126D40; MET-26-0932 |   |
| 16 | 1 | Section B-B | Screw length, item 6 | 2.50 LG | 2.5 | 5 | 2 | 2.5 | 0 | agrees | 1.884 | 2.384 | Grip 1.134 plus .750 to 1.250 engagement. Full thread ends at 1.25 | TDR 3.9; TDS 4.4 | 10 |
| 17 | 1 | Section B-B | Washer thickness, item 7 | .134 THK | 0.134 | 0.268 | 2 | 0.134 | 0 | agrees | 0.13 | 0.138 | Grip in design note 5 | TDS 3.5 |   |
| 18 | 1 | Section B-B | Washer OD, item 7 | 1.469 OD | 1.469 | 2.938 | 2 | 1.469 | 0 | agrees |   | 1.5 | Inside plate edge: 24.000 + 1.469 = 25.469 | Arithmetic |   |
| 19 | 1 | Section B-B | Screw clearance hole | none |   | 1.625 | 2 | 0.8125 | - | - | 0.782 | 0.8225 | Clear .750 screw | Sheet 2 |   |
| 20 | 1 | BOM | Liner ID, item 3 | .7500 ID | 0.75 | 0.75 | 1 | 0.75 | 0 | agrees | 0.749 | 0.751 | Nominal of .7504/.7501 | TDS App. A |   |
| 21 | 1 | BOM | Liner OD, item 3 | 1.0000 OD | 1 | 1 | 1 | 1 | 0 | agrees | 0.999 | 1.002 | Nominal of 1.0018/1.0015 | TDS App. A |   |
| 22 | 1 | BOM | Liner length, item 3 | .985 | 0.985 | 1.97 | 2 | 0.985 | 0 | agrees | 0.975 | 0.985 | Agree with sheet 4 | TDS 3.5 |   |
| 23 | 1 | BOM | Reamer bushing, item 5 | .5000 REAM | 0.5 | 0.5 | 1 | 0.5 | 0 | agrees | 0.499 | 0.501 | Nominal; true size on sheet 4 | TDS 6.4 |   |
| 24 | 1 | BOM | Quantities, items 1 to 5 | 1, 1, 12, 2, 2 |   |   |   | - | - | - |   |   | 12 liners, separate drill and ream bushings | TDR 3.12; TDS 6.3 |   |
| 25 | 1 | BOM | Quantities, items 6 and 7 | 8, 8 |   |   |   | - | - | - |   |   | 8 accepted by written concession to TDR 3.9, 13 Nov 2026 | TDS 1.2 |   |
| 26 | 1 | BOM | Jack screw, item 10 | 1/2-13 X 2.00 |   |   |   | - | - | - |   |   | Within 2.25 projection. Head not described; a headed 2.00 screw set flush stands over 2.25 | TDR 3.8 | 15 |
| 27 | 1 | BOM | Set screw, item 11 | 10-32 X .50, qty 1 |   |   |   | - | - | - |   |   | One needed for the pin and one for the stop collar. Collar wall is .257, so its screw is .25 long | Sheets 2 and 3 | 15 |
| 28 | 1 | BOM | Handle, item 9 | 4.00 CTRS, 1/4-20 |   |   |   | - | - | - |   |   | Two handles, operator side (met). Height not given, so 2.25 projection cannot be checked | TDR 3.8, 3.14 | 15 |
| 29 | 1 | BOM | Bushing lock screws | not listed |   |   |   | - | - | - |   |   | One lock per liner. Note 5 says to turn the bushing under a lock that is not in the design | TDR 3.12; TDS App. A | 12 |
| 30 | 1 | BOM | Lanyard, item 12 | 1/16 cable, A/R |   |   |   | - | - | - |   |   | Attachment on every loose item. Items 4, 5, 6, 7, 10 have none | TDR 3.10; TDS 7.2 | 11 |
| 31 | 1 | Notes | 1. Deburr | all over |   |   |   | - | - | - |   |   | No loose chips or burrs | Good practice |   |
| 32 | 1 | Notes | 2. Stamp | TOOL, REV, TDR, WT 28.6 LB |   |   |   | - | - | - |   |   | All four items are there. Update revision and weight | TDR 3.16 |   |
| 33 | 1 | Notes | 3. Liner set | flush to .005 below |   |   |   | - | - | - |   |   | Gap to work .030 max: worst case .030. See Depth and fits | TDR 3.10 |   |
| 34 | 1 | Notes | 4. Torque | 60 FT-LB |   |   |   | - | - | - |   |   | About 4,800 lb per screw at K = .2, low for a .750 alloy screw | Arithmetic |   |
| 35 | 1 | Notes | 5. Turn slip bushing under lock | text |   |   |   | - | - | - |   |   | No lock exists on the drawings | TDS App. A | 12 |
| 36 | 1 | Notes | 6. Machined from DXF | text |   |   |   | - | - | - |   |   | CAD geometry is part of the release, so CAD errors get cut | TDS 3.5 |   |
| 37 | 1 | Notes | 7. Lanyards at site | text |   |   |   | - | - | - |   |   | A note is not an attachment | TDR 3.10 | 11 |
| 38 | 1 | Notes | 8. Weight as lifted | 28.6 LB | 28.6 |   |   | not drawn | - | - |   | 35 | 35 lb max. Arithmetic confirmed on Weight tab | TDR 3.6; TDS 3.6 |   |
| 39 | 1 | Balloons | Items 8, 11, 12 | not shown |   |   |   | - | - | - |   |   | Every BOM item identified on the assembly | TDS 3.1 | 15 |
| 40 | 1 | Title block | Part, TDR, revision, scale | 7126D40 REV H, REV B |   |   |   | - | - | - |   |   | Rev H cited, one set at one revision, scales labelled | TDS 3.1, 3.4 |   |
| 41 | 2 | Contact face | Plate OD | Ø25.500 | 25.5 | 25.5 | 1 | 25.5 | 0 | agrees |   | 25.625 | 25.625 max | TDR 3.8 |   |
| 42 | 2 | Contact face | Plate ID | Ø16.500 | 16.5 | 16.5 | 1 | 16.5 | 0 | agrees |   |   | No requirement | - |   |
| 43 | 2 | Contact face | Hold-down screw circle | Ø24.000 B.C. | 24 | 23.875 | 1 | 23.875 | 0.125 | DIFFERS | 23.99 | 24.01 | 24.000 B.C. CAD is wrong | 7126D40 | 9 |
| 44 | 2 | Contact face | Liner bore circle | Ø21.000 B.C. | 21 | 21 | 1 | 21 | 0 | agrees | 20.999 | 21.001 | 21.000 B.C. basic. Bore 9 is off it, see Hole table | 7126D40 |   |
| 45 | 2 | Contact face | Liner bore positions and table, 12 | table |   |   |   | - | - | - |   |   | Counterclockwise from pin in this view. Drawn clockwise, so the pattern is mirrored | 7126D40 | 1 |
| 46 | 2 | Contact face | Liner bore 9, Y | -2.7176 | -2.7176 | -2.7676 | 1 | -2.7676 | 0.05 | DIFFERS | -2.7186 | -2.7166 | -2.7176. Table right, CAD wrong | 7126D40; TDS 8.3 | 2 |
| 47 | 2 | Contact face | Handle hole spacing | 18.000 | 18 | 18 | 1 | 18 | 0 | agrees | 17.99 | 18.01 | Agree with sheet 1 | TDS 3.5 |   |
| 48 | 2 | Contact face | Handle hole centers | 4.000 | 4 | 4 | 1 | 4 | 0 | agrees | 3.99 | 4.01 | Agree with item 9 | TDS 3.5 |   |
| 49 | 2 | Contact face | Pin bore radius | 10.500 | 10.5 | 10.5 | 1 | 10.5 | 0 | agrees | 10.499 | 10.501 | Nominal agrees with Datum C. Printed tolerance defaults to ±.010; ±.001 needed | 7126D40; TDS 5.2 | 13 |
| 50 | 2 | Contact face | Pin bore dia. | Ø.6245 +.0003/-.0000 | 0.6245 | 0.6245 | 1 | 0.6245 | 0 | agrees | 0.6245 | 0.6248 | 0 to .0005 press on .6250/.6248 shank | TDS 4.5 |   |
| 51 | 2 | Contact face | Pin set screw, distance from contact face | .500 | 0.5 | 0.5 | 1 | 0.5 | 0 | agrees | 0.49 | 0.51 | Match flat on sheet 3 | Sheet 3 |   |
| 52 | 2 | Contact face | Pin set screw thread | 10-32 UNF | 0.19 | 0.19 | 1 | 0.19 | 0 | agrees | 0.185 | 0.195 | Match item 11 | BOM |   |
| 53 | 2 | Contact face | Liner bore dia. | 12X Ø1.0000 +.0005/-.0000 | 1 | 1 | 1 | 1 | 0 | agrees | 1 | 1.0005 | Nominal +.0005/-.0000 | TDS 6.2 |   |
| 54 | 2 | Contact face | Liner bore position tolerance | Ø.002 A B C | 0.002 |   |   | not drawn | - | - |   | 0.0028 | 20% of .014 = .0028 max | TDS 5.1 |   |
| 55 | 2 | Contact face | Screw clearance holes | 8X Ø.812 | 0.812 | 0.8125 | 1 | 0.8125 | -0.0005 | agrees | 0.782 | 0.8225 | Clear .750 screw on correct circle | TDR 3.9 |   |
| 56 | 2 | Contact face | Screw hole angles | 45° PITCH, FIRST AT 11.25° | 11.25 | 11.25 | 1 | 11.25 | 0 | agrees | 11.2 | 11.3 | Match 8 of the 16 tapped holes. See Hole table | 7126D40 |   |
| 57 | 2 | Contact face | Jacking holes, radius | ON 21.000 B.C. | 10.5 | 10.5 | 1 | 10.5 | 0 | agrees | 10.49 | 10.51 | 2X 1/2-13, clear of flange holes | TDR 3.11; TDS 7.3 |   |

… (60 more rows and more columns in the original file)

**Sheet: Hole table**

| Sheet 2 liner bore table, line by line |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Origin is the center of Datum B, Y through the pin bore. Contact face view, as printed on sheet 2. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Bolt circle radius |   | 10.5 | in., 7126D40. Cooling air holes: Ø.625 at 72°, 227°, 318°. Pin holes: Ø.5000 |   |   |   |   |   |   |   |   |   |   |   |   |
| Hole | Angle, print | Angle, part | X print | Y print | X from angle | Y from angle | Print less angle, max | X CAD | Y CAD | CAD less print, max | Print vs CAD | REQUIRED X, contact face | REQUIRED Y, contact face | Lands at angle on part (CW from Datum C) | Nearest angle the part wants |
| 1 | 15 | 15 | 2.7176 | 10.1422 | 2.7176 | 10.1422 | 0 | 2.7176 | 10.1422 | 0 | agrees | -2.7176 | 10.1422 | 345 | 345 |
| 2 | 45 | 45 | 7.4246 | 7.4246 | 7.4246 | 7.4246 | 0 | 7.4246 | 7.4246 | 0 | agrees | -7.4246 | 7.4246 | 315 | 312 |
| 3 | 78 | 78 | 10.2705 | 2.1831 | 10.2705 | 2.1831 | 0 | 10.2706 | 2.1831 | 0 | agrees | -10.2705 | 2.1831 | 282 | 285 |
| 4 | 105 | 105 | 10.1422 | -2.7176 | 10.1422 | -2.7176 | 0 | 10.1422 | -2.7176 | 0 | agrees | -10.1422 | -2.7176 | 255 | 255 |
| 5 | 135 | 135 | 7.4246 | -7.4246 | 7.4246 | -7.4246 | 0 | 7.4246 | -7.4246 | 0 | agrees | -7.4246 | -7.4246 | 225 | 221 |
| 6 | 165 | 165 | 2.7176 | -10.1422 | 2.7176 | -10.1422 | 0 | 2.7176 | -10.1422 | 0 | agrees | -2.7176 | -10.1422 | 195 | 195 |
| 7 | 195 | 195 | -2.7176 | -10.1422 | -2.7176 | -10.1422 | 0 | -2.7176 | -10.1422 | 0 | agrees | 2.7176 | -10.1422 | 165 | 165 |
| 8 | 221 | 221 | -6.8886 | -7.9245 | -6.8886 | -7.9245 | 0 | -6.8886 | -7.9245 | 0 | agrees | 6.8886 | -7.9245 | 139 | 135 |
| 9 | 255 | 255 | -10.1422 | -2.7176 | -10.1422 | -2.7176 | 0 | -10.1422 | -2.7676 | 0.05 | DIFFERS | 10.1422 | -2.7176 | 105.263 | 105 |
| 10 | 285 | 285 | -10.1422 | 2.7176 | -10.1422 | 2.7176 | 0 | -10.1422 | 2.7176 | 0 | agrees | 10.1422 | 2.7176 | 75 | 78 |
| 11 | 312 | 312 | -7.803 | 7.0259 | -7.803 | 7.0259 | 0 | -7.803 | 7.0259 | 0 | agrees | 7.803 | 7.0259 | 48 | 45 |
| 12 | 345 | 345 | -2.7176 | 10.1422 | -2.7176 | 10.1422 | 0 | -2.7176 | 10.1422 | 0 | agrees | 2.7176 | 10.1422 | 15 | 15 |
| Angles, X and Y in the table agree with each other and with the angles on 7126D40. The error is the view: angles on the part run clockwise looking on the flange face. The contact face is seen from the other side, so they run counterclockwise there. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Columns M and N are the corrected table. Change every X sign, leave every Y alone. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Columns O to R use the CAD, since the plate is cut from it. Pin engaged, jig seated. Holes 2, 3, 5, 8, 10 and 11 miss by .55 to .73 in. Holes 2, 5 and 10 break into a cooling air hole. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The tapped hole pattern is symmetric about the pin, so with finding 9 corrected a mirrored jig would bolt on and give no warning. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hole 9: the sheet 2 CAD is .050 low. Table, sheet 1 CAD and part agree. The table value is right, subject to the X sign. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sheet 1 CAD, liner centers (operator view, clockwise from pin) |   |   |   |   |   |   |   |   | Sheet 2 CAD, screw clearance holes (finding 9) |   |   |   |   |   |   |
| Hole | Angle, part | X CAD | Y CAD | Required X | Required Y | Error, max | Result |   | No. | X CAD | Y CAD | Angle | Radius | Required radius | Radius error |
| 1 | 15 | 2.7176 | 10.1422 | 2.7176 | 10.1422 | 0 | OK |   | 1 | 2.3289 | 11.7081 | 11.25 | 11.9375 | 12 | -0.0625 |
| 2 | 45 | 7.4246 | 7.4246 | 7.4246 | 7.4246 | 0 | OK |   | 2 | 9.9257 | 6.6321 | 56.25 | 11.9375 | 12 | -0.0625 |
| 3 | 78 | 10.2706 | 2.1831 | 10.2705 | 2.1831 | 0 | OK |   | 3 | 11.7081 | -2.3289 | 101.25 | 11.9375 | 12 | -0.0625 |
| 4 | 105 | 10.1422 | -2.7176 | 10.1422 | -2.7176 | 0 | OK |   | 4 | 6.6321 | -9.9257 | 146.25 | 11.9375 | 12 | -0.0625 |
| 5 | 135 | 7.4246 | -7.4246 | 7.4246 | -7.4246 | 0 | OK |   | 5 | -2.3289 | -11.7081 | 191.25 | 11.9375 | 12 | -0.0625 |
| 6 | 165 | 2.7176 | -10.1422 | 2.7176 | -10.1422 | 0 | OK |   | 6 | -9.9257 | -6.6321 | 236.25 | 11.9375 | 12 | -0.0625 |
| 7 | 195 | -2.7176 | -10.1422 | -2.7176 | -10.1422 | 0 | OK |   | 7 | -11.7081 | 2.3289 | 281.25 | 11.9375 | 12 | -0.0625 |
| 8 | 221 | -6.8886 | -7.9245 | -6.8886 | -7.9245 | 0 | OK |   | 8 | -6.6321 | 9.9257 | 326.25 | 11.9375 | 12 | -0.0625 |
| 9 | 255 | -10.1422 | -2.7176 | -10.1422 | -2.7176 | 0 | OK |   |   |   |   |   |   |   |   |
| 10 | 285 | -10.1422 | 2.7176 | -10.1422 | 2.7176 | 0 | OK |   | Screw cannot enter: the hole is .0625 off and has .0313 to give. Sheet 1 CAD has these at 24.000, correct. |   |   |   |   |   |   |
| 11 | 312 | -7.803 | 7.0259 | -7.803 | 7.0259 | 0 | OK |   |   |   |   |   |   |   |   |
| 12 | 345 | -2.7176 | 10.1422 | -2.7176 | 10.1422 | 0 | OK |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Tool error**

| Tool error, TDS-014 section 5 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Straight addition. Every contributor as a diameter at the work. Clearances at full maximum value. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Input | Value | Source |   |   |   |   |   |   |   |   |   |   |   |   |
| Part position tolerance, dia. | 0.014 | 7126D40 |   |   |   |   |   |   |   |   |   |   |   |   |
| Share allowed to the tool | 0.5 | TDS-014 5.4 |   |   |   |   |   |   |   |   |   |   |   |   |
| Limit | 0.007 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sizes apply at, °F | 68 | 7126D40 note 1; MET-26-0932 |   |   |   |   |   |   |   |   |   |   |   |   |
| Deck low, °F | 35 | TDR 3.5 |   |   |   |   |   |   |   |   |   |   |   |   |
| Deck high, °F | 105 | TDR 3.5 |   |   |   |   |   |   |   |   |   |   |   |   |
| Expansion, rotor forging, per °F | 0 | ASSUMED, low alloy steel |   |   |   |   |   |   |   |   |   |   |   |   |
| Expansion, 6061, per °F | 0 | Handbook |   |   |   |   |   |   |   |   |   |   |   |   |
| Expansion, 4140, per °F | 0 | Handbook |   |   |   |   |   |   |   |   |   |   |   |   |
| Pin hole circle, in. | 21 | 7126D40 |   |   |   |   |   |   |   |   |   |   |   |   |
| Spigot, nominal, in. | 18 | 7126D40 |   |   |   |   |   |   |   |   |   |   |   |   |
| Unit 1 spigot, min | 17.9994 | MET-26-0932 |   |   |   |   |   |   |   |   |   |   |   |   |
| Unit 1 spigot, max | 17.9998 | MET-26-0932 |   |   |   |   |   |   |   |   |   |   |   |   |
| Unit 2 spigot, min | 17.9905 | MET-26-0932 |   |   |   |   |   |   |   |   |   |   |   |   |
| Unit 2 spigot, max | 17.9912 | MET-26-0932 |   |   |   |   |   |   |   |   |   |   |   |   |
| Drawing spigot, min | 17.999 | 7126D40 |   |   |   |   |   |   |   |   |   |   |   |   |
| Drawing spigot, max | 18 | 7126D40 |   |   |   |   |   |   |   |   |   |   |   |   |
| Rev B spigot bore, min | 18.0005 | Sheet 2 |   |   |   |   |   |   |   |   |   |   |   |   |
| Rev B spigot bore, max | 18.001 | Sheet 2 |   |   |   |   |   |   |   |   |   |   |   |   |
| Cure ring 1 bore (Unit 1, fleet), min | 18.0002 | Recommended |   |   |   |   |   |   |   |   |   |   |   |   |
| Cure ring 1 bore, max | 18.0007 | Recommended |   |   |   |   |   |   |   |   |   |   |   |   |
| Cure ring 2 bore (Unit 2), min | 17.9916 | Recommended |   |   |   |   |   |   |   |   |   |   |   |   |
| Cure ring 2 bore, max | 17.9921 | Recommended |   |   |   |   |   |   |   |   |   |   |   |   |
| Sum, inches diameter |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Contributor | Sanlando's sum | Rev B, Unit 1, 68°F | Rev B, Unit 2, 68°F | Rev B, Unit 1, 105°F | Rev B, Unit 2, 105°F | Rev B, Unit 1, 35°F | Rev B, Unit 2, 35°F | Cure, Unit 1, 105°F | Cure, Unit 2, 105°F | Cure, fleet limits, 105°F | Cure, Unit 1, 35°F | Cure, Unit 2, 35°F | Cure, fleet limits, 35°F | Basis |
| Liner bore position | 0.002 | 0.002 | 0.002 | 0.002 | 0.002 | 0.002 | 0.002 | 0.0015 | 0.0015 | 0.0015 | 0.0015 | 0.0015 | 0.0015 | Sheet 2 .002. Cure: tighten to .0015 |
| Spigot clearance at 68°F, max | 0.002 | 0.0016 | 0.0105 | 0.0016 | 0.0105 | 0.0016 | 0.0105 | 0.0013 | 0.0016 | 0.0017 | 0.0013 | 0.0016 | 0.0017 | Max bore less min spigot |
| Spigot clearance change with temperature | 0 | 0 | 0 | 0.0044 | 0.0044 | -0.0039 | -0.0039 | 0.0002 | 0.0002 | 0.0002 | -0.0002 | -0.0002 | -0.0002 | (tool less rotor expansion) x (T - 68) x 18.000 |
| Pin hole circle growth against rotor | 0 | 0 | 0 | 0.0051 | 0.0051 | 0.0046 | 0.0046 | 0.0002 | 0.0002 | 0.0002 | 0.0002 | 0.0002 | 0.0002 | Same, x 21.000. Radial shift counted twice, so sign does not matter |
| Locating ring repeat in plate | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0004 | 0.0004 | 0.0004 | 0.0004 | 0.0004 | 0.0004 | Cure only. Ring to repeat within .0002 radial |
| Liner and slip bushing concentricity | 0.0003 | 0.0003 | 0.0003 | 0.0003 | 0.0003 | 0.0003 | 0.0003 | 0.0003 | 0.0003 | 0.0003 | 0.0003 | 0.0003 | 0.0003 | Sheet 4 note 2 |
| Slip bushing in liner | 0.0007 | 0.0007 | 0.0007 | 0.0007 | 0.0007 | 0.0007 | 0.0007 | 0.0007 | 0.0007 | 0.0007 | 0.0007 | 0.0007 | 0.0007 | .7504 less .7497 |
| Reamer in bushing | 0.0006 | 0.0006 | 0.0006 | 0.0006 | 0.0006 | 0.0006 | 0.0006 | 0.0006 | 0.0006 | 0.0006 | 0.0006 | 0.0006 | 0.0006 | .5007 less .5001 |
| Clocking pin in Datum C | 0.0012 | 0.0012 | 0.0012 | 0.0012 | 0.0012 | 0.0012 | 0.0012 | 0.0012 | 0.0012 | 0.0012 | 0.0012 | 0.0012 | 0.0012 | .7505 less .7493. True only when the pin is turned 90°, finding 6 |
| TOTAL | 0.0068 | 0.0064 | 0.0153 | 0.0159 | 0.0248 | 0.0071 | 0.016 | 0.0064 | 0.0067 | 0.0068 | 0.006 | 0.0063 | 0.0064 | TDS-014 5.3 |
| Limit | 0.007 | 0.007 | 0.007 | 0.007 | 0.007 | 0.007 | 0.007 | 0.007 | 0.007 | 0.007 | 0.007 | 0.007 | 0.007 | TDS-014 5.4 |
| Smallest spigot clearance at this temperature | - | 0.0007 | 0.0093 | 0.0051 | 0.0137 | -0.0032 | 0.0054 | 0.0006 | 0.0006 | 0.0004 | 0.0002 | 0.0002 | 0 | Min bore less max spigot, plus temperature change. Zero or more, TDS-014 4.3 |
| Result | Drawing limits only. No temperature, Unit 2 left out | OK | NOT OK, over limit | NOT OK, over limit | NOT OK, over limit | NOT OK, will not go on | NOT OK, over limit | OK | OK | OK | OK | OK | OK |   |
| Further points |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Deck temperature below which the aluminum jig will not go on Unit 1, °F | 62.1077 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Clocking play with the pin as drawn (lands radial, .120 land), dia. | 0.0073 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| What the fixed contributors leave for the spigot at 68°F, Rev B | 0.0022 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lowest rotor expansion that holds the cure at .0070, Unit 1, 105°F | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lowest rotor expansion that holds the cure at .0070, Unit 2, 105°F | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lowest rotor expansion that holds the cure at .0070, fleet limits, 105°F | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rev B columns leave out the mirrored pattern, bore 9 and the pin direction. Those are separate errors on top. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Jig and rotor at the same temperature still differ in size when they are different metals. That is why design note 3 is wrong. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Weight**

| Weight as lifted, TDR 3.6 |   |   |   |
|---|---|---|---|
| Volumes from CAD geometry, inches. Plate thickness in the cure is taken at its maximum. |   |   |   |
| Geometry | Rev B | Cure: steel plate with locating ring | Source |
| Plate OD | 25.5 | 25.5 | Sheet 2 CAD |
| Inner dia. | 16.5 | 18 | Sheet 2 CAD; cure opens it to the spigot dia., ring included |
| Thickness | 1 | 0.425 | Sheet 2; cure .420 +.005 |
| Recess dia. | 18.0005 | 0 | Sheet 2 CAD |
| Recess depth | 0.437 | 0 | Sheet 2 CAD |
| Liner bores, 12, dia. | 1 | 1 | Sheet 2 CAD |
| Screw holes, 8, dia. | 0.8125 | 0.8125 | Sheet 2 CAD |
| Pin bore, dia. | 0.6245 | 0.6245 | Sheet 2 CAD |
| Jacking holes, 2, dia. | 0.415 | 0.415 | Sheet 2 CAD |
| Plate volume, cu in | 264.963 | 102.887 | Sanlando has 265.5. Agrees within .6; the difference is the small holes |
| Density, lb/cu in | 0.098 | 0.283 | Design note 1; 4140 |
| Item | Rev B, lb | Cure, lb | Basis |
| 1 Plate (with locating ring, item 13) | 25.9664 | 29.117 | Volume x density |
| 3 Liners, 12 | 1.1571 | 0.4758 | Sheet 4 sizes |
| 2, 11 Pin and set screw | 0.2 | 0.2 | Sanlando |
| 9 Handles, 2 | 0.9 | 0.9 | Sanlando |
| 10 Jack screws, 2 | 0.3 | 0.3 | Sanlando; shorter in the cure |
| 14 Bushing lock screws, 12 | 0 | 0.5 | Estimate, .04 lb each |
| As lifted | 28.5235 | 31.4927 | Slip bushings, screws and drill go on after the jig is bolted up |
| Limit, TDR 3.6 | 35 | 35 |   |
| Margin | 6.4765 | 3.5073 |   |
| Result | OK | OK | Rev B weight is fine. The material that gives it is not: see Tool error |
| Options turned down |   |   |   |
| Option | Heaviest piece, bare, lb | Growth mismatch at 105°F, dia. (circle plus spigot) | Why not |
| 4140, one piece, 1.00 thick (Rev A) | 74.9846 | 0.0004 | Over 35 lb |
| 4140, two halves, 1.00 thick | 37.4923 | 0.0004 | Each half is over 35 lb before pin, liners and handles. Also adds a joint error and set-up time |
| 6061, one piece (Rev B) | 25.9664 | 0.0095 | Temperature error alone is over the whole .0070; binds on Unit 1 when cool |
| Titanium 6Al-4V, 1.00 thick | 42.3941 | 0.0023 | Over 35 lb, and shrinks onto the spigot when hot |
| Invar 36, .420 thick | 29.9401 | 0.0084 | Temperature error as bad as aluminum, opposite sign |

**Sheet: Depth and fits**

| Depth, engagement, fillet, pin and bushing checks |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Inches. Blue cells are inputs. |   |   |   |   |   |   |   |
| Check | Rev B | Cure | Limit | Basis | Finding | Rev B result | Cure result |
| A. Drill stop |   |   |   |   |   |   |   |
| Drill dia. | 0.4844 | 0.4844 |   | TDR 4 |   |   |   |
| Drill point length, 118° | 0.1455 | 0.1455 |   | Half dia. / tan 59° |   |   |   |
| Plate thickness | 1 | 0.42 |   | ±.005 |   |   |   |
| Slip bushing head | 0.438 | 0.438 |   | ±.010 default |   |   |   |
| Setting, stop face to drill CORNER | 2.918 | 2.1775 |   | Sheet 3 measures to the corner |   |   |   |
| Setting, stop face to drill POINT | 3.0635 | 2.323 |   | Cure dimensions to the point |   |   |   |
| Depth to point, nominal | 1.6255 | 1.465 | 1.49 | 1.500 max, and .25 wall under the point with the annulus at 1.740 gives 1.490 | 3 | NOT OK | OK |
| Depth to point, worst case | 1.6455 | 1.485 | 1.49 | Plate .005, head .010, setting .005 | 3 | NOT OK | OK |
| Wall to cooling annulus, worst case | 0.0945 | 0.255 | 0.25 | 7126D40 note 2, min | 3 | NOT OK | OK |
| Full diameter depth, least | 1.46 | 1.2995 | 1.25 | 1.250 min, and room for the reamer lead |   | OK | OK |
| B. Hold-down screw |   |   |   |   |   |   |   |
| Screw length | 2.5 | 1.5 |   | Sheet 1; cure deletes the washer |   |   |   |
| Washer | 0.134 | 0 |   |   |   |   |   |
| Engagement | 1.366 | 1.08 | 1.25 | .750 min (1.0 x dia.), 1.250 max (full thread) | 10 | NOT OK | OK |
| Head bearing stress at 60 ft-lb, psi | 4080.34 | 10093.9 | 30000 | 4,800 lb at K = .2. Low for 4140 without a washer |   | OK | OK |
| C. Contact face seat |   |   |   |   |   |   |   |
| Chamfer, least | 0.02 | 0.1 | 0.09 | Spigot root fillet R.090 max. Print .030 ±.010; cure .110 ±.010 | 8 | NOT OK | OK |
| Stand-off on R.085, face corner, nominal chamfer | 0.0202 | 0 | 0 | Least lift, R - SQRT(R² - (R-c)²). The bore corner lifts it further, to about .04 on Unit 1 | 8 | NOT OK | OK |
| Straight bore left to locate on | 0.335 | 0.245 |   | Spigot .365 min high. Spigot was measured at .15 and .30 |   |   |   |
| D. Clocking pin |   |   |   |   |   |   |   |
| Land width, max | 0.13 | 0.025 |   | Sheet 3; cure .020 ±.005 |   |   |   |
| Pin bore radial tolerance | 0.01 | 0.001 |   | Default on print; cure 10.500 ±.001 |   |   |   |
| Radial float, Unit 1 (.7502 hole, .7495 pin) | 0.002 | 0.008 |   | Land corner against hole wall |   |   |   |
| Radial float needed, Unit 1 | 0.0132 | 0.0042 |   | Datum C at 10.4968, MET-26-0932 | 13 | NOT OK | OK |
| Radial float, smallest hole (.7500) | 0.0014 | 0.006 |   |   |   |   |   |
| Radial float needed, drawing limit | 0.015 | 0.006 |   | Datum C position Ø.010 | 13 | NOT OK | OK |
| Radial give with lands radial, Unit 1 | 0.0012 | n/a |   | Pin clearance plus spigot clearance, as drawn. Unit 1 needs .0032, so it will not go on | 6 | NOT OK |   |
| E. Bushings |   |   |   |   |   |   |   |
| Liner and bushing length, max | 0.985 | 0.405 |   | Cure: grind liner and body to .405 +.000/-.010 |   |   |   |
| Gap to work, max | 0.03 | 0.03 | 0.03 | TDR 3.10, max. Jig seated |   | OK | OK |
| Guide length, least | 1.403 | 0.823 | 0.7504 | TDS-014 6.1, 1.5 x reamer dia., min |   | OK | OK |
| Liner length (max) inside plate (min) | 0.01 | 0.01 | 0 | Zero or more |   | OK | OK |
| F. Clocking pin length |   |   |   |   |   |   |   |
| Pin length beyond contact face, CAD | 0.8 | 0.6 | 0.74 | Sheet 3 CAD .800, print .600. Datum C hole .750 ±.010 deep | 7 | NOT OK | OK |
| Stand-off from pin bottoming, Unit 1 | 0.048 | 0 | 0 | Datum C hole .752 deep as found (Unit 2 .755) | 7 | NOT OK | OK |

**Sheet: TDR check**

| TDR-26-1187 Rev C, requirement by requirement |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Cure = the changes in the report, all 15 findings corrected. |   |   |   |   |   |   |
| TDR | Requirement | Rev B | Result | Finding | With the recommended cure | Result |
| 3.1 | 12 holes to 7126D40 Rev H, with depth and wall | Pattern mirrored, bore 9 off .050, drill point 1.626 deep | NOT OK | 1, 2, 3 | Pattern and bore 9 corrected. Point 1.465 ±.020, wall .255 min, full diameter 1.299 min | OK |
| 3.2 | Seat on A, center on B, clock from C | Fillet and over-long pin hold it off A. Pin locates radially and clocks loosely | NOT OK | 6, 7, 8, 13 | Chamfer .110 ±.010. Pin .600 long. Flat turned 90°, land .020, pin bore ±.001 | OK |
| 3.3 | Tool error to TDS-014 section 5, .0070 | Unit 2 .0153 at 68°F, .0248 at 105°F | NOT OK | 4, 5 | Unit 1 .0064, Unit 2 .0067, fleet limits .0068, worst over 35 to 105°F | OK |
| 3.4 | Same jig fits Units 1 and 2 and fleet, no rework | .0105 clearance on Unit 2. Binds on Unit 1 below about 62°F | NOT OK | 4, 5 | One plate, two locating rings. Mic the spigot, match to the size etched on the ring, then a .002 feeler must not enter | OK |
| 3.5 | 35°F to 105°F | Aluminum against steel | NOT OK | 4 | Steel on steel. .0002 on spigot and .0002 on circle | OK |
| 3.6 | 35 lb max | 28.6 lb | OK |   | 31.5 lb at maximum plate thickness | OK |
| 3.7 | One piece preferred | One piece | OK |   | Plate and ring bolted together, lifted and set as one | OK |
| 3.8 | 25.625 dia., 2.25 projection | 25.500. Screws 1.884. Handle and jack screw not stated | NOT OK | 14, 15 | 25.500. Screw heads 1.17. Jack screws 1.75 or less. Handle held to 1.75 high gives 2.17 | OK |
| 3.9 | .750-10 cap screws, engagement 1.0 x dia. | Eight, by concession. 1.366 engagement in 1.25 of thread. CAD circle 23.875 | NOT OK | 9, 10 | Eight 1.50 screws on 24.000. Engagement 1.080 | OK |
| 3.10 | Lanyard attachment on each loose item. Bushing gap .030 max | Stop collar only. Gap .030 max when seated | NOT OK | 11 | Attachments on items 4, 5, 6, 8, 10. Item 7 deleted. Gap .030 max | OK |
| 3.11 | Two jacking screws | Two 1/2-13 | OK |   | Two 1/2-13 x 1.25. Travel .83 against .385 spigot | OK |
| 3.12 | Slip renewable, one liner for drill and ream | Sizes right. No bushing lock | NOT OK | 12 | Twelve lock screws added | OK |
| 3.13 | Positive drill stop | Collar shown, setting wrong, set screw not in BOM | NOT OK | 3, 15 | 2.323 to the point. Set screw added | OK |
| 3.14 | Two handles, operator side | Two | OK |   | Two, on the plate at 78.75° and 258.75°, 11.6 radius | OK |
| 3.15 | Plate material and thickness free | 6061, 1.000 | OK |   | 4140, .420 | OK |
| 3.16 | Mark tool, revision, TDR, weight, hole numbers | All called out | OK |   | Update revision and weight. Etch ring unit and bore | OK |

## T-88231\_RevB\_marked\_prints.pdf

[Open the file](output/T-88231_RevB_marked_prints.pdf) · PDF, 3.5 MB

```
--- page 1 of 4 ---
RC: RETURN FOR CORRECTION AND RECHECK
NOT RELEASED FOR MANUFACTURE. Numbers match the check report.
CHECKED BY ______________________   DATE ______________
14
Ø25.500. CAD and sheet 2 are right, this print
value is wrong.
4
10
15
4
Item 1: 4140 PREHARD STEEL, .420 ±.005 THICK. Item 3: .405 long. Item 13, add: LOCATING RING,
4140, 2 REQD (one per spigot size). Restate weight in notes 2 and 8: about 31.5 LB, from final CAD.
10
Item 6: 3/4-10 X 1.50 LG. Delete item 7, washers (not needed on steel).
12
Note 5 calls for a lock that does not exist. Add item 14: BUSHING LOCK SCREW, STYLE
SF, 12 REQD, one per liner.
11
Note 7 is not an attachment. Put .125 DIA hole through head of items 6 and 10, .125 wide
groove on heads of items 4 and 5 (sheet 4).
15
BOM: item 10 to be 1/2-13 X 1.25. Add item 15: SET SCREW 10-32 X .25, 1 REQD, for
stop collar. State handle height, 1.75 MAX. Balloon items 8, 11, 12 and the new items.
12
11
4
4
10
2.50 screw needs 1.366 of thread. Only 1.250 is full. Screw jams
before the jig is clamped. New grip .420, engagement 1.080.
4
With .420 plate: 1.000
becomes .420, 1.438
becomes .858, 1.884
becomes 1.170, .437
recess goes (through
bore).
9
Screw circle is right here (CAD 24.000). Sheet 2 CAD is 23.875.
4
Move both handles onto the plate: centers on 11.600 radius at 78.75° and 258.75° clockwise from
pin, this view. Clears screw heads, bushing heads and locating ring.
1
This view is right: clockwise from pin, operator side. Sheet 2 must be its
mirror image.

--- page 2 of 4 ---
RC: RETURN FOR CORRECTION AND RECHECK
NOT RELEASED FOR MANUFACTURE. Numbers match the check report.
CHECKED BY ______________________   DATE ______________
1
2
3
4
5
6
7
8
9
10
11
12
1
COUNTERCLOCKWISE. Pattern is drawn mirrored. Red dashed circles with numbers are where the
bores belong in this view. Mirror the bores and the 8 screw holes about the Y axis, in the CAD and
in the table.
X CORRECT
-2.7176
-7.4246
-10.2705
-10.1422
-7.4246
-2.7176
+2.7176
+6.8886
+10.1422
+10.1422
+7.8030
+2.7176
1
Change the sign of every X. Y and angle values stay, angles read
counterclockwise.
2
Bore 9 CAD Y is -2.7676.
Must be -2.7176. Table is
right, CAD is wrong.
After mirroring: X
+10.1422, Y -2.7176.
9
CAD is Ø23.875. Draw at
Ø24.000. Print is right.
13
10.500 ±.001. Default
±.010 will not let the
pin in.
4
4140 PREHARD, 28-32 HRC. Delete HARD ANODIZE. Keep note 2, stress
relieve. Aluminum grows .0095 more than the rotor at 105°F (circle plus
spigot).
.420 ±.005
4
5
Unit 2 spigot is 17.9905 to
17.9912: .0105 loose. Bore
plate for exchangeable
LOCATING RING, item 13:
-1 (Unit 1, fleet) Ø18.0002
+.0005/-.0000
-2 (Unit 2) Ø17.9916
+.0005/-.0000
Plate bore 18.750,
counterbore 19.400 X .210
DP from operator face. Ring
screwed (8) and dowelled (2)
in it, ring bore finished in the
plate, to repeat within .0002
radial. Etch bore and unit.
8
.110 ±.010 X 45°, on the ring. Clears rotor fillet R.090 MAX. At .030
the jig stands off Datum A by .020 or more.
OUT: THROUGH BORE WITH RING
4
Ø.0015
5
12
Add 12 tapped holes for the bushing lock
screws, one beside each liner bore, to suit style
SF.
4
.210 FROM CONTACT FACE in the .420 plate.
4
Handle holes move to 11.600 radius, 78.75° and
258.75° (counterclockwise from pin, this view),
4.000 apart.

--- page 3 of 4 ---
RC: RETURN FOR CORRECTION AND RECHECK
NOT RELEASED FOR MANUFACTURE. Numbers match the check report.
CHECKED BY ______________________   DATE ______________
7
Print .600 is right. CAD is .800: the pin bottoms in the .750 deep Datum C hole and
holds the jig off by about .05. Correct the CAD to .600.
6
Flat is on the same side as the full diameter. Set screw is radial, so the full diameter faces
the spigot center. Turn the flat 90°, so it is square to the .500 relief width. Full diameter
must point around the circle.
13
.020 ±.005. A .125 land has .0020 of radial float on Unit 1, which needs .0032.
4
For .420 plate: shank .875 to .375, flat center .500 to .210, flat
length .300 to .250. Still one pin for both units.
3
2.323 ±.005 SET, TO DRILL POINT, with the .420 plate. Dimension to the
point, not the corner.
3
Wrong: 1.480 is to the corner. The 118° point adds .146, so the hole
is 1.626 to the point.
Correct: 2.323 - .858 = 1.465 ±.020 to point. Limit 1.490 for .25 wall
over a 1.740 annulus. Full diameter 1.299 min.
15
Screw is not in the BOM. Add 10-32 X .25.

--- page 4 of 4 ---
RC: RETURN FOR CORRECTION AND RECHECK
NOT RELEASED FOR MANUFACTURE. Numbers match the check report.
CHECKED BY ______________________   DATE ______________
.405 +.000/-.010
.405 +.000/-.010
4
.405 +.000/-.010 on items 3, 4 and 5, for the .420 plate. Guide length .823 min, gap .030 max. Liner
ID applies AFTER pressing.
11
Items 4 and 5: add groove .125 WIDE X .06 DEEP around head OD for lanyard, clear of the lock recess.
12
Recess is right. Its lock screw is missing: see sheets 1 and 2.
```
