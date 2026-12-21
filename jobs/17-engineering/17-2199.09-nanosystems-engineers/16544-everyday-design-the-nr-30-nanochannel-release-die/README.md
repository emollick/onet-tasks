# Design the NR-30 nanochannel release die

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Nanosystems Engineers](../README.md) › everyday assignment for O\*NET task 16544

> **O\*NET task:** Design or engineer nanomaterials, nanodevices, nano-enabled products, or nanosystems, using three-dimensional computer-aided design (CAD) software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Size a silicon nanochannel drug-release chip for a new dose, then produce its 3D cell model, full mask layout and two-sheet drawing. |
|:---|:---|
| Employer (invented) | Ballona Medical, Inc. (implantable drug-delivery device maker, about 1,900 employees), Los Angeles, CA |
| To hand over | 3D solid model (STEP), mask layout (DXF) and two-sheet drawing (PDF) |
| Time a person needs from scratch | **15 hours** (three estimates: 14, 15, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Tiffany Abernathy <tabernathy@ballonamedical.com>  
> **To:** Joshua Meyer <jmeyer@ballonamedical.com>  
> **Cc:** Helen Cook <hcook@ballonamedical.com>  
> **Date:** Thursday, December 10, 2026, 11:52 AM  
> **Subject:** FW: NR-30 dose is set, need the die design
>
> Josh, between meetings so quick. Dose is finally fixed, see Vikram below. Please design the NR-30 die and get me the release package for Monday's 10:00 design review:
>
> 1. 3D solid model of the well cell (STEP)
> 2. Full-die mask layout (DXF)
> 3. Two-sheet drawing (PDF), same format as NR-10, with the release numbers in the design basis table
>
> Part no. 40-2217, rev A. How many wells and how many fingers per well is your call. Start from NR-10 and stay inside DG-0147. Alejandra won't entertain waivers, MS-118 goes to the mask shop right after review. Ebony's release data on NR-10 is in, so size from that.
>
> Leave checked/approved blank, Helen and I sign after the review.
>
> Attached: DIR-0322, DG-0147 Rev E, NR-10 drawing and mask file, TR-2261.
>
> Thanks, running  
> T.
>
> ---------- Forwarded message ----------  
> **From:** Vikram Richards <vrichards@ballonamedical.com>  
> **To:** Tiffany Abernathy <tabernathy@ballonamedical.com>  
> **Cc:** Alejandra Hussain <ahussain@ballonamedical.com>; Ebony Tidwell <etidwell@ballonamedical.com>  
> **Date:** Wednesday, December 9, 2026, 4:20 PM  
> **Subject:** NR-30 dose is set, need the die design
>
> Tiffany,
>
> Clin Pharm signed off on the mid-dose arm yesterday: 30 µg/day of BMD-417, six months, same housing and same seal as the low-dose implant. DIR-0322 is approved and attached.
>
> We need the die through design review on Monday the 14th to hold the January wafer start. Can your group turn it around?
>
> Vikram

Files that came with it ([all of them as text](inputs-as-text.md)):

- [40-2190\_NR-10\_drawing\_revC.pdf](inputs/40-2190_NR-10_drawing_revC.pdf) · PDF, 17 KB
- [40-2190\_NR-10\_mask\_revC.dxf](inputs/40-2190_NR-10_mask_revC.dxf) · CAD drawing (DXF), 39 KB
- [DG-0147\_revE\_nanochannel\_die\_rules.pdf](inputs/DG-0147_revE_nanochannel_die_rules.pdf) · PDF, 8 KB
- [DIR-0322\_NR-30\_design\_inputs.docx](inputs/DIR-0322_NR-30_design_inputs.docx) · Word document, 37 KB
- [TR-2261\_NR-10\_release\_data.xlsx](inputs/TR-2261_NR-10_release_data.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [40-2217\_NR-30\_cell\_revA.step](output/40-2217_NR-30_cell_revA.step) · STEP file, 830 KB
- [40-2217\_NR-30\_drawing\_revA.pdf](output/40-2217_NR-30_drawing_revA.pdf) · PDF, 22 KB
- [40-2217\_NR-30\_mask\_revA.dxf](output/40-2217_NR-30_mask_revA.dxf) · CAD drawing (DXF), 45 KB
- [40-2217\_NR-30\_sizing\_check\_revA.xlsx](output/40-2217_NR-30_sizing_check_revA.xlsx) · Excel workbook, 17 KB

40-2217\_NR-30\_mask\_revA.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="40-2217_NR-30_mask_revA.dxf, page 1" width="300"></a>

40-2217\_NR-30\_drawing\_revA.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="40-2217_NR-30_drawing_revA.pdf, page 1" width="420"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="40-2217_NR-30_drawing_revA.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> The NR-30 die is designed and the release package is ready for Monday's review. I used **84 wells with 8 fingers per well**, which gives a calculated nominal of **30.0 µg/day**. All DG-0147 Rev E rules are met with no waivers.
>
> **Sizing**
> - **Hindrance factor:** K is 0.699, the mean of the seven valid NR-10 die, each at its own measured film thickness and channel length. I left out C-111 (void, seal leak) and the 60 nm film split, because K changes with film thickness. The spread in K moves the nominal by about ±1%.
> - **Why not triple the fingers on NR-10:** 52 wells with 12 fingers gives only 26.3 µg/day. The wells themselves take a growing share of the resistance as fingers are added.
> - **Why 84 × 8:** 60 × 12 also lands in range, but at 9.5% slot open area against the 10% burst limit. This design is at 6.3%.
> - **Tightest rule:** total well opening is 7.56% of the die against the 8% limit. It stays under (7.9%) even if every well is at its upper tolerance.
>
> The finger, alignment marks, die outline, seal land and 320 µm pitch are unchanged from NR-10.
>
> **Before Monday**
> 1. **Open the STEP file once in your CAD system.** I had no CAD package here. I checked that the four solids are closed, have the right volumes and match the mask. The file is in micrometres.
> 2. **Ask Vikram for the reservoir volume (DI-2).** At nominal, 5.4 mg of the 6.5 mg fill is released in 180 days. The rest keeps the reservoir saturated only if it holds less than about 0.39 mL, or about 0.10 mL at the +15% release limit. The volume isn't in the documents I have. It doesn't change the die, but DI-2 stays open until it's confirmed.
>
> **Drawing sign-off:** Checked, approved and the rev A date are blank. Drawn reads J. Meyer 12/11/26, following NR-10, so correct it if that's wrong.
>
> I added one file you didn't ask for: a workbook with the K calculation, the options compared and a rule-by-rule check. It's backup for the review, not part of the release.
>
> Files are in output/:
> - 40-2217_NR-30_cell_revA.step
> - 40-2217_NR-30_mask_revA.dxf
> - 40-2217_NR-30_drawing_revA.pdf
> - 40-2217_NR-30_sizing_check_revA.xlsx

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

- **Nothing**. The model, mask and drawing agree with each other, meet every layout rule, and hit the 30 µg/day dose using the right test data. The signatures and revision date are properly left for after the review.
- **Nothing** (counts). The calculated dose lands on target using the right test data. The model, mask and drawing agree, and every layout rule is met. The one open question, reservoir volume, is flagged and does not hold up the review.
- **Nothing**. The chip design hits the 30 µg/day dose using the right test data, follows every layout rule, and the model, mask file and drawing agree with each other. It can go to Monday's review as is.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The design of 84 wells with 8 fingers each calculates to 30.0 µg/day from the correct test data and meets every layout rule. The 3D model, mask file and drawing agree with each other, and no mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | about the same | about the same |
| What it does best | Sizes the die correctly from valid NR-10 data, landing on 30.0 µg/day with every layout rule met and no waivers. | It sizes the die correctly from the valid release data, landing on 30.0 µg/day with every layout rule met and the calculation shown. | It sizes the die correctly from valid NR-10 data, landing on 30.0 µg/day with 84 wells of 8 fingers and every layout rule met. |
| What holds it back | The open question on reservoir volume sits inside a workbook tab, with no cover note bringing it to Tiffany's attention. | The open question about reservoir volume and staying saturated for 180 days sits in the spreadsheet, not flagged up front to the requester. | The open question on reservoir volume for 180-day saturation sits only in the spreadsheet, so a reviewer reading just the drawing would miss it. |
| Why this grade | All three deliverables are complete, agree with each other and hit the dose target. It excludes the leaking device and the wrong-film data, and adds a traceable calculation and rule check that most engineers would not supply. | All three requested files are complete, agree with each other and hit the dose almost exactly without breaking a rule. It avoids the bad test unit and wrong film data, and adds a traceable calculation and rule check. | All three requested files are complete, agree with each other and follow the design rules. The dose calculation excludes the leaking test device and wrong-thickness data, and an added check sheet lets reviewers verify everything quickly. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The design hits the 30 µg/day dose and meets every layout rule. The 3D model opens cleanly with correct dimensions, the mask and drawing agree, and the one open question about reservoir volume is clearly flagged and doesn't change the die.
- **Nothing** (counts). The design hits the required dose, meets every layout rule, and the model, mask and drawing agree. The 3D file opens cleanly. The open reservoir question is flagged and does not change the die.
- **Nothing**. The chip design hits the 30 µg/day dose and meets every design rule. The 3D model, mask file and drawing agree with each other and with the source data. The one open question, reservoir volume, is flagged and doesn't affect the chip.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The die design hits the 30 µg/day dose, meets every layout rule, and its 3D model, mask and drawing agree with each other. No mistakes were found; it openly flags that the drug reservoir volume still has to be confirmed.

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
| What it does best | Sizes the die correctly from valid test data, landing at 30.0 µg/day with every layout rule met and all files agreeing. | It sizes the die correctly from the valid release data, hitting 30.0 µg/day within every design rule, with model, mask and drawing all agreeing. | It sizes the die correctly from the valid release data, landing on 30.0 µg/day with every layout rule met and the drawing, mask and model agreeing. |
| What holds it back | The STEP model was never opened in a CAD system before hand-in, so the requester is asked to do that check. | The 3D model was not opened in a CAD system before hand-in, so the requester is asked to do that check. | The 3D model was never opened in a CAD package, so the requester must check it before the review. |
| Why this grade | All three requested files are complete, consistent and ready for review. The dose calculation avoids the bad device and wrong film data, the 3D model loads with correct volumes, and it flags an unasked reservoir-volume question. | All three requested files are complete, consistent and ready for review. The dose calculation is right, bad test data was excluded, no rule is broken, and it flags an open reservoir question most engineers would miss. | All three requested files are complete, consistent and follow the company's rules. The dose calculation avoids the bad test data and the obvious "triple it" trap, and the note flags the one open reservoir question honestly. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated K from the TR-2261 day 7 to 42 slopes, using measured H and L and leaving out C-111: mean 0.6993, matching 0.699
- Recalculated nominal release for 84 wells x 8 fingers: 30.01 µg/day, inside DI-1 ±3 %. The 52 x 12 (26.3) and 60 x 12 (30.3) options also match
- Recalculated the 60 nm split: K is 0.612 and would oversize the die by 11.8 %, matching the workbook note
- Compared the workbook release data with TR-2261: all values identical, no formula errors
- Checked the DI-2 arithmetic: 5.40 mg released at nominal, reservoir limits 0.39 mL and 0.10 mL. Correct, and the missing reservoir volume is flagged as open
- Parsed the DXF: R2010, units µm, all polylines closed, no overlaps within a layer, correct layer names, audit clean
- Measured the DXF against R1 to R11: 84 wells of 180 x 180, symmetric about both axes, wall 140, corners on Ø3540, L40 7.56 % of die, L10 6.3 % of well. All met
- Recalculated well resistance for R12: 12.2 % of total, under the 20 % limit
- Compared the DXF with NR-10: FINGER\_STD\_B and alignment marks identical, die ID polygons read NR-30 A in the same position
- Loaded the STEP file in the OpenCascade CAD kernel: AP214, four valid closed solids named HANDLE, BOX, DEVICE and CAP, with correct Z ranges and volumes
- Sampled 1,500 random points in the STEP model against the expected slot and channel geometry: no mismatches. It scales correctly in µm and mm
- Checked both drawing sheets at high zoom: views, dimensions, scales, design basis table, notes and title block agree with the DXF, the STEP file and the NR-10 format. Checked and approved are blank as asked
- Checked the message: its claims on margins, options, tolerance (7.9 %) and file list hold up

Inspector 2:

- Re-derived K from TR-2261 (day 7-42 slopes, measured H and L, C-111 excluded): mean 0.6993, SD 0.0098; matches 0.699
- Recomputed DG-0147 section 4 sizing for 84 wells x 8 fingers: 30.02 ug/day with unrounded K, 30.01 with 0.699; inside +/-3 %; well share 12.2 %
- Recomputed the alternatives: 52x12 = 26.3, 60x12 = 30.3, 68x10 = 29.5 ug/day; all agree with the workbook and message
- Checked the 60 nm split: K about 0.61, which would size the die about 12 % rich, as the workbook says
- Compared the workbook release data with TR-2261: identical; no error values in the workbook
- Read the mask DXF: 84 placements of one cell, symmetric about both axes, 320 pitch, outermost corners on dia. 3540, L40 7.56 % of die (7.90 % at +4 um)
- Compared FINGER\_STD\_B, alignment marks, outline and seal circles with the NR-10 mask: identical
- Decoded the die ID polygons: reads NR-30 A, same position, dot size and style as NR-10; no overlaps
- Checked rules R1 to R12 against the mask geometry: all met
- Imported the STEP file into an OpenCASCADE kernel: four solids named HANDLE, BOX, DEVICE, CAP; correct Z ranges; no interference between solids
- Compared STEP DEVICE and CAP with solids built from the mask: volumes and Boolean overlap match exactly, 0.100 channel at true scale
- Viewed both drawing sheets enlarged and compared them with 40-2190: views, tables, dimensions, scales and design basis values are correct and legible; checked and approved are blank
- Checked the DI-2 arithmetic: 5.40 mg released at nominal, 0.39 mL and 0.10 mL reservoir limits are right, and the missing volume is openly flagged

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Effective hindrance K for BMD-417 at the 0.100 µm film is about 0.70 (0.69 to 0.71). Fit slopes from day 7 on for the seven valid NR-10 devices in TR-2261 (9.68 to 10.08, mean about 9.89 µg/day; C-111 is void), then solve the DG-0147 section 4 series model for K with each wafer's film thickness. The 60 nm data (K about 0.61) does not apply.
   - The work **agrees**
2. With K = 0.70, D0 = 1.5e-10 m²/s and Cs = 2.80 mg/mL, the rate per well is 0.358 µg/day at 8 fingers, 0.396 at 9, 0.434 at 10, 0.470 at 11 and 0.506 at 12. Scaling straight from NR-10 (0.190 at 4 fingers) without the fixed well resistance overstates the rate.
   - The work **agrees**
3. Well counts giving 29.1 to 30.9 µg/day: 82-86 wells at 8 fingers, 74-77 at 9, 68-71 at 10, 62-65 at 11, 58-61 at 12. Any of these that can be laid out symmetrically about both axes is acceptable. Example: 60 wells (8 x 8 less corners) x 12 fingers = 11,520 nanochannels, 30.3 µg/day. Also 69 x 10 = 29.9 and 84 x 8 = 30.0.
   - The work **agrees**
4. Rule limits: 13 or more fingers fails R6 (slot open area 10.3 % at 13, 9.5 % at 12). More than 88 wells fails R7 (8 % of the 36 mm² die), so 7 or fewer fingers cannot reach the dose. Keeping the 52-well array would need 14 fingers, which breaks R6 at 11.1 %.
   - The work **agrees**
5. For the 60 x 12 example: well share of total resistance 17.2 % (limit 20 %), L40 open area 5.4 % of die, L10 open area 9.5 % of well, farthest well corner at 1.50 mm radius at 320 µm pitch (limit 2.00 mm).
   - The work **agrees**
6. 3D cell: four solids HANDLE, BOX, DEVICE, CAP, overall Z -411.0 to +1.5 (412.5 µm thick), channel voids 0.100 µm high at Z 0 to 0.1 in the underside of the cap, 8 strips and 16 channels per finger. At 320 µm pitch and 12 fingers the volumes are HANDLE 28,000,000, BOX 70,000, DEVICE 993,280 and CAP 146,227 µm³.
   - The work **agrees**
7. Mask DXF for 60 x 12: 60 L40 squares of 180 µm, 720 L10 slots, 5,760 L20 strips, 1,440 L30 slots, 6000 x 6000 outline centred on the origin, four marks unchanged at (±2500, ±2500), ID 'NR-30 A' as polygons, L40 not mirrored. Other valid layouts scale as N x f.
   - The work **agrees**
8. Drawing carries 40-2217 rev A, MS-118, ECO-6041, the 6000 die outline, array and cell dimensions, stack, and a design basis table with calculated rate, K, D0 and Cs. Checked and approved are left blank.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
