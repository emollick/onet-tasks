# Sort machined gearbox parts into buildable drives

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechanical Engineers](../README.md) › demanding assignment for O\*NET task 1411

> **O\*NET task:** Read and interpret blueprints, technical drawings, schematics, or computer-generated reports.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Read gearbox drawings and inspection reports, decide which machined parts are usable or fixable, and match them into as many working drives as possible. |
|:---|:---|
| Employer (invented) | Vine Drive Gear & Bearing, Fort Collins, CO |
| To hand over | Two-page PDF memo, Excel workbook and one-page PDF machining sheet |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Sharon Ferguson, Switchgrass Adaptive Cycles LLC, Loveland  
> **To:** Fatima Allen, Mechanical Engineer, Vine Drive Gear & Bearing, Fort Collins <fatima.allen@vinedrivegear.com>  
> **Date:** Monday, January 12, 2026, 8:20 AM  
> **Subject:** HC-210 housings and covers, how many drives can we build?
>
> Hey Fatima,
>
> Hope the new year's treating you well. The HC-210 housings and covers from Tri-Lakes got to your shop Friday, ten of each, and Teresa says the bearing sets and shims are measured and counted. I'm hoping to get eight drives out of this lot for the spring handcycles. If it's fewer, somebody waits for their trike, so I'd love eight if the parts will honestly give us eight.
>
> Trouble is I can't make heads or tails of the inspection reports, and Bernice is buried in the frame redesign. Could you go through the drawings and reports and tell me where we stand? Everything I have is attached.
>
> What I'm after:
>
> 1. **A memo to me, PDF, two pages tops.** Which parts we can use, which need some work first, which we can't use and why, and how many drives that makes. Include what goes on the anodizer van and what stays off it. If you need a decision from me or Bernice, put it up top. The drawings are hers.
> 2. **An Excel workbook with the numbers behind it.** A line for every housing and cover, then the build list: which housing, cover, bearing set and shim go in each drive. Bernice will want to follow how you got there.
> 3. **A one-page PDF for Dylan** covering any parts that need machining. He has the jig bore open Wednesday and he'll work straight off your sheet, so give him sizes and tolerances he can cut to.
>
> The van leaves for the anodizer first thing Thursday, and nobody's cutting on these once they're coated.
>
> I'm up at Steamboat with no signal until Wednesday night, so make the best calls you can and tell me what you assumed.
>
> Thanks a bunch,  
> Sharon

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HC210-00\_Assembly\_RevB.pdf](inputs/HC210-00_Assembly_RevB.pdf) · PDF, 56 KB
- [HC210-01\_Housing\_RevC.pdf](inputs/HC210-01_Housing_RevC.pdf) · PDF, 57 KB
- [HC210-02\_Cover\_RevC.pdf](inputs/HC210-02_Cover_RevC.pdf) · PDF, 55 KB
- [TriLakes\_CMM\_HC210-01\_housings.pdf](inputs/TriLakes_CMM_HC210-01_housings.pdf) · PDF, 40 KB
- [TriLakes\_CMM\_HC210-02\_covers.pdf](inputs/TriLakes_CMM_HC210-02_covers.pdf) · PDF, 38 KB
- [TriLakes\_packing\_slip\_26-0031.pdf](inputs/TriLakes_packing_slip_26-0031.pdf) · PDF, 3 KB
- [VineDrive\_HC210\_bearing\_sets\_and\_shims.xlsx](inputs/VineDrive_HC210_bearing_sets_and_shims.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HC210\_machining\_sheet\_Dylan.pdf](output/HC210_machining_sheet_Dylan.pdf) · PDF, 39 KB
- [HC210\_memo\_to\_Sharon.pdf](output/HC210_memo_to_Sharon.pdf) · PDF, 39 KB
- [HC210\_numbers.xlsx](output/HC210_numbers.xlsx) · Excel workbook, 74 KB

HC210\_machining\_sheet\_Dylan.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="HC210_machining_sheet_Dylan.pdf, page 1" width="300"></a>

HC210\_memo\_to\_Sharon.pdf (the first 1 of 2 pages):

<a href="preview/2.webp"><img src="preview/2.webp" alt="HC210_memo_to_Sharon.pdf, page 1" width="300"></a>

Covering note. The graders had it too.

> Sharon,
>
> You have parts for seven drives. It's eight if Bernice accepts one housing, H07. The memo, the workbook and Dylan's sheet are ready.
>
> **Decision for Bernice: housing H07.** Its output bore is 0.030 mm out of place, and her drawing allows 0.025. It can't be recut. Paired with cover C02, the drive still meets every limit on her assembly drawing, so I recommend accepting it for that pair only. Nothing else in the lot gets us an eighth drive.
>
> | | Housings | Covers |
> |---|---|---|
> | Good as they are | H01, H02, H03, H06, H09, H10 | C01, C03, C04, C06, C08, C10 |
> | Dylan machines Wednesday | H04 | C07, C02 |
> | Needs Bernice's OK | H07 | none |
> | Can't use | H05, H08 | C05, C09 |
>
> - **Seven depends on Dylan's cuts:** H04 and C07 both have to come out right. If either goes wrong, we lose a drive.
> - **The van:** sixteen parts go Thursday, with H07 tagged HOLD. H05, H08, C05 and C09 stay here.
> - **Why the reports looked so bad:** Tri-Lakes flagged all 20 parts. They measured the housings warm, lined them up on the wrong edge, and compared bare bores with after-coating sizes. Correcting for that cleared most flags, but it also turned up problems on H04, H05 and H07 that the reports missed.
>
> **What I assumed**
> - **Temperature:** I trusted the part temperatures on the reports. Dylan's first measurement on H04 checks this before he cuts.
> - **Coating:** I assumed half its thickness builds outward. The anodizer should confirm that before coating.
> - **Shims:** they are predicted, so measure the bore depths again after coating. The workbook then gives the shim to fit.
>
> **Before the van leaves**
> - **Serial numbers:** they're only in ink, which may not survive the anodizing. I added engraving to Dylan's sheet so the matched pairs don't get mixed up.
> - **Checks for Teresa:** the reports say nothing about the seal bores, whether the output bearing seats are parallel to the mating face, or tool marks in the bores. She should check all sixteen parts, because a problem there could lower the count.
>
> Fatima
>
> Files are in output/:
> - HC210_memo_to_Sharon.pdf
> - HC210_numbers.xlsx
> - HC210_machining_sheet_Dylan.pdf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The count, part decisions and pairings held up when recalculated from the inspection reports. The memo puts the one decision first, the machinist's sheet gives safe sizes to cut to, and the assumptions are stated openly.
- **Nothing** (counts). The part verdicts, pairings and cutting sizes follow from the drawings and inspection reports. The one real decision is at the top, the assumptions are stated, and the machinist's sheet can be cut from as it stands.
- **Nothing**. The count, part verdicts, pairings, shims and cutting sizes agree with the drawings and reports. The decision for Bernice is up front, the assumptions are stated, and Dylan can cut straight from his sheet.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The work correctly finds seven buildable drives, or eight if the designer accepts one slightly off housing. Recalculating from the inspection reports confirmed its part calls, pairings, shims and cutting sizes, and no real mistakes were found.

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
| What it does best | It corrects the reports for heat, alignment and coating, then finds the housing and cover pairing that honestly yields seven drives, or eight with one concession. | It corrects the misleading inspection reports for temperature, alignment and coating, then matches housings to covers to reach a sound count of seven, possibly eight. | It corrects the reports for temperature, alignment and coating, then finds matched pairs giving seven drives, with an honest, well-argued route to eight. |
| What holds it back | The warning that Teresa must check unreported features on all 16 parts before loading sits at the bottom of page two. | Four drives sit very near the skew limit, and this warning appears only late on the memo's second page. | Some pairs sit only a few thousandths of a millimeter inside the skew limit, and the caution about this comes late on page two. |
| Why this grade | It catches hidden problems most engineers would miss, gives a clear count and one decision, and hands the machinist safe sizes to cut. Close testing found no mistake that matters, and all three files are ready to use. | It finds hidden faults the reports missed, clears parts wrongly flagged, gives the machinist sizes he can cut to, and puts the one real decision first. Most experienced engineers would miss at least one of these corrections. | Most engineers would miss at least one hidden trap in these reports. This catches them, gives a clear count and decision, safe pre-coating cut sizes, and a traceable workbook. No mistake that matters was found. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 20 parts from the raw Tri-Lakes reports (temperature to 20 °C, axes turned to dowels B and C, coating taken off). Every bore, depth and position I compared matches the workbook.
- Tapped holes projected to 10 mm above face A: only H05 hole 2 fails, at 0.336 against 0.25, as stated.
- Cover screw holes with the bonus tolerance at after-coat size: only C07 hole 3 (0.386 against 0.359) and C02 hole 4 (0.524 against 0.351) fail, and C06 hole 1 passes. This matches.
- All 100 housing and cover pairs checked for center distance, in-plane drift and skew. The yes/no grid matches: H05 fits none and H06 fits only C07.
- Searched every possible assignment. Eight drives need H07 accepted, and seven is the most without it. The build list is one of the valid solutions.
- Shims and preload recalculated for all eight drives: 0.033 to 0.035, inside 0.02 to 0.05. Shim stock and the rest of the kit are sufficient.
- Dylan's cut sizes checked at coating extremes. H04 finishes at 52.000 to 52.030 and the screw holes at 6.845 to 6.895, with enough position bonus. The inch values and hole coordinates agree.
- H07 and C05 cannot be recut, because there is too little stock to move either bore far enough. H08 and C09 stay oversize even with the thickest coat.
- Expansion coefficient run from 22.5 to 24.3: part sizes, positions and the tightest pairs stay on the same side of their limits, as claimed.
- Workbook formulas traced and recalculated in LibreOffice with no errors. The after-coat shim columns work when depths are typed in.
- Memo, message, workbook and machining sheet agree on serials, pairs, van list and masking, and match the drawing notes.
- Memo and machining sheet page images, plus the workbook's Parts and Build list pages, are readable. The sketches mark the correct bore and holes. Page limits are met.

Inspector 2:

- Recomputed all 10 housings from the Tri-Lakes pages (temperature, rotation to dowels B-C, coating). Bore size, position and depth results match the workbook. Only H04 (J bore 51.991), H05 (hole 2), H07 (K position 0.0595) and H08 (K bore 72.013) fail, as stated.
- Recomputed all 10 covers after coating with the MMC bonus on the screw holes. Only C02 (hole 4), C05 (K position 0.087), C07 (hole 3) and C09 (K bore 72.013) fail. C06 hole 1 passes, as stated.
- Projected all 60 tapped-hole axes to 10 mm above face A. Only H05 hole 2 is out, at 0.336 against 0.25.
- Compared the raw bore, dowel C, tapped-hole and clearance-hole readings in the calculation sheets with the Tri-Lakes PDFs. No transcription errors.
- Recomputed all 100 housing and cover pairings for skew, in-plane drift and center distance. They match the Pairing sheet: H06 fits only C07 and H05 fits none.
- Ran every possible assignment of the 8 housings to the 8 usable covers. Eight drives are possible only with H07, seven without it. The submitted pairing is valid and keeps the first seven independent of C02.
- Checked shims against bearing set heights and coated floor depths. All eight preloads are 0.033 to 0.035, stay in 0.02 to 0.05 across the coating range, and stock is sufficient.
- Varied the expansion coefficient from 22.5 to 24.3. The housing calls and the build list do not change, as claimed.
- Checked Dylan's sheet: cut sizes, inch conversions, hole centers, coated sizes, the 0.0012 per degree correction and hole locations in the sketches. All correct.
- Confirmed H07 and C05 output bores cannot be recut to position within the size limit.
- Compared the van list, masking instructions, kit counts, part lists and build list across memo, message, sheet and workbook against the drawings. They agree.
- Viewed the memo, Dylan's sheet and the main workbook pages. Memo is two pages, Dylan's sheet is one page, nothing overlaps, and no formula errors in the workbook.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. ALL VALUES mm. METHOD. Housings: divide every reading by 1 + 23.6e-6 x (part temp - 20). Rotate about B so C lies along (172, -138). Covers: use as reported. Then subtract 0.050 from bore and clearance-hole diameters and 0.025 from J and K depths. Dowel holes, tapped holes and face A are masked. Position = 2 x distance from the basic location. FINISHED RESULTS. H01: J 52.014, K 71.982, J pos 0.036, K pos 0.004, K depth 57.463; H02: J 52.011, K 71.979, J pos 0.037, K pos 0.044, K depth 57.517; H03: J 52.017, K 71.986, J pos 0.023, K pos 0.040, K depth 57.522; H04: J 51.991, K 71.983, J pos 0.007, K pos 0.019, K depth 57.492; H05: J 52.012, K 71.981, J pos 0.044, K pos 0.045, K depth 57.490; H06: J 52.019, K 71.977, J pos 0.032, K pos 0.037, K depth 57.471; H07: J 52.015, K 71.994, J pos 0.025, K pos 0.060, K depth 57.467; H08: J 52.013, K 72.013, J pos 0.035, K pos 0.023, K depth 57.490; H09: J 52.010, K 71.985, J pos 0.024, K pos 0.036, K depth 57.469; H10: J 52.016, K 71.993, J pos 0.031, K pos 0.020, K depth 57.518; C01: J 52.012, K 71.984, J pos 0.010, K pos 0.022, K depth 23.978; C02: J 52.018, K 71.980, J pos 0.041, K pos 0.011, K depth 23.973; C03: J 52.009, K 71.987, J pos 0.033, K pos 0.032, K depth 24.025; C04: J 52.015, K 71.982, J pos 0.036, K pos 0.038, K depth 23.976; C05: J 52.011, K 71.979, J pos 0.014, K pos 0.087, K depth 23.983; C06: J 52.016, K 71.985, J pos 0.024, K pos 0.035, K depth 23.998; C07: J 52.013, K 71.988, J pos 0.032, K pos 0.024, K depth 23.966; C08: J 52.010, K 71.981, J pos 0.030, K pos 0.020, K depth 23.969; C09: J 52.014, K 72.013, J pos 0.020, K pos 0.020, K depth 23.993; C10: J 52.017, K 71.978, J pos 0.025, K pos 0.020, K depth 23.976. LIMITS: J 52.000 to 52.030, K 71.970 to 72.000, J and K position 0.05, housing K depth 57.45 to 57.55, cover K depth 23.95 to 24.05. VERDICTS. Housings good as they are: H01, H02, H03, H06, H09, H10. Rebore J: H04. Approval needed: H07. Hold: H05. Reject: H08. Covers good as they are: C01, C03, C04, C06, C08, C10. Open one hole: C02 hole 4, C07 hole 3. Reject: C05, C09. The report also flags hole C position on every housing and H02 hole 3. Both disappear after correction (H02 hole 3 is 0.107). VAN: H01, H02, H03, H04, H06, H07, H09, H10 and C01, C02, C03, C04, C06, C07, C08, C10, with H04, C02 and C07 machined first. Sending H07 while approval is pending, or holding it until Bernice answers on Wednesday night, are both acceptable if stated. PAIRING. For each part take K deviation minus J deviation, with cover X flipped into the housing view. Subtract cover from housing. In-plane drift is the component along (0.8, -0.6), limit 0.040. Normal drift is the component along (0.6, 0.8), limit 0.020. Overall sign does not matter. GOOD PAIRS (in-plane/normal drift in thousandths of a mm, and the only stock shim that works with any of the eight bearing sets): H01-C01 (+14/+16, shim 0.975); H01-C02 (-20/+17, shim 0.975); H01-C07 (+13/+4, shim 0.975); H02-C03 (-17/-3, shim 1.075); H02-C04 (-1/-3, shim 1.025); H02-C08 (-22/-11, shim 1.025); H03-C01 (+7/-11, shim 1.025); H03-C02 (-27/-10, shim 1.025); H03-C06 (-30/+5, shim 1.050); H03-C08 (-8/+15, shim 1.025); H03-C10 (+15/+2, shim 1.025); H04-C01 (+17/-3, shim 1.000); H04-C02 (-17/-2, shim 1.000); H04-C06 (-19/+13, shim 1.025); H04-C07 (+16/-15, shim 1.000); H04-C10 (+25/+9, shim 1.000); H06-C07 (+15/+15, shim 0.975); H07-C01 (+2/+16, shim 0.975); H07-C02 (-31/+17, shim 0.975); H07-C07 (+1/+4, shim 0.975); H09-C03 (-17/+9, shim 1.025); H09-C04 (-1/+9, shim 0.975); H09-C08 (-22/+1, shim 0.975); H09-C10 (+1/-13, shim 0.975); H10-C01 (+1/-0, shim 1.025); H10-C02 (-33/+1, shim 1.025); H10-C06 (-35/+16, shim 1.050); H10-C07 (-0/-12, shim 1.025); H10-C10 (+9/+12, shim 1.025). Every other pair of usable parts fails. Every good pair meets center distance 90.00 ±0.03. BUILD LISTS. Exactly eight complete lists exist: H06-C07 and H03-C08 always; H01 and H07 take C01 and C02 in either order; H02 and H09 take C03 and C04 in either order; H04 and H10 take C06 and C10 in either order. Any of them is right. Example: H01+C02+S1, shim 0.975, preload 0.037; H02+C03+S2, shim 1.075, preload 0.034; H03+C08+S3, shim 1.025, preload 0.037; H04+C06+S4, shim 1.025, preload 0.034; H06+C07+S5, shim 0.975, preload 0.040; H07+C01+S6, shim 0.975, preload 0.030; H09+C04+S7, shim 0.975, preload 0.027; H10+C10+S8, shim 1.025, preload 0.032. Seven is the most without H07, and other sets of seven good pairs are then possible. Bearing sets may go in any order. To check a preload: shim - (housing K depth + cover K depth) + set height must be 0.020 to 0.050. H05: hole 2 is 0.336 at 10 mm above the face. It could be repaired with a straight threaded insert if Bernice agrees, but it fails parallelism with every cover (normal drift 0.025 or more), so repair does not add a drive. H07 cannot be fixed by reboring on a corrected center. Moving the center 0.005 needs a bore about 0.010 larger, or 72.004, over the 72.000 limit. H08 and C09 would need a sleeve or a replacement part. REWORK. H04 J is about 52.041 bare at 20 °C and needs 52.050 to 52.080 bare. Limits of 52.055 to 52.075 also cover the ±0.005 coating tolerance. Recentering while boring is acceptable if position stays within 0.05 and the pairing is recalculated. C02 hole 4 is 6.651 bare and needs at least 6.824. C07 hole 3 is 6.659 bare and needs at least 6.686. Maximum for both is 6.950. TOLERANCE FOR THE MARKER. Expansion values from 23 to 24 ppm/°C change no verdict and no good pair.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Coating growth. The drawings (sheet 2 notes) say sizes apply after a 0.050 total coating, and the reports are for bare parts. The professional knows about half of a hard anodize coating is growth. Bores therefore shrink 0.050 on diameter. K floors rise 0.025, and because face A is masked, depth drops 0.025 per part.
- Warm parts. Housing reports show 27 to 29 °C with part compensation off; cover reports show it on. Drawing sizes apply at 20 °C by standard practice. This reverses the verdict on H04 bore J (undersize) and H10 bore K (good).
- Wrong reference. Housing reports were rotated to the milled edge, but the drawing calls dowel holes B and C. Positions must be recalculated. Most flagged housings then pass, and H07, which looks best in the report (K position 0.016), turns out to be at 0.060.
- Projected tolerance zone. Tapped holes are controlled in the 10 mm above the face, not inside the metal. H05 hole 2 passes the report and fails the drawing. H03 hole 5 is the reverse.
- Mirror image. Housing and cover are each drawn and measured from the mating face, so cover X values must change sign before the two are compared. Without this no complete build list is valid.
- Scarce covers. H06 fits only C07, which needs a hole opened first. H07 and H01 otherwise fit only C01 and C02. Scrapping C07, or giving C01 and C02 to easier housings, costs a drive.
- Not enough good housings. Six pass as they are and one after reboring. Eight drives needs a concession, and H07 is the right one to ask for. H08 is only 0.013 over on size but that loosens the bearing. H05 does not fit any usable cover.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Bore sizes are judged as they will be after anodize, using the correct growth. | States or uses half of the 0.050 coating as growth per surface, so every coated bore and clearance hole shrinks 0.050 on diameter. Finished K (72 mm) bores then land about 71.977 to 71.994 on good parts and J (52 mm) bores about 52.009 to 52.019. Does not condemn the lot because bare bores read large. Check three serials against the table in answers, within 0.003. |
| c2 | 9 | Warm housing measurements are corrected to 20 °C before being judged. | Each housing is corrected from its own report temperature (27.2 to 29.1 °C, part compensation OFF) with aluminum expansion of about 23 to 24 ppm/°C. Covers are left alone (compensation ON). Two results prove it: H10 K bore is accepted at about 71.993, and H04 J bore is found undersize at about 51.991. |
| c3 | 10 | Housing hole positions are recalculated from dowel holes B and C, not the milled edge. | Recognizes the supplier set rotation from the milled top edge although the drawing calls A, B, C, and rotates each housing so hole C lies in its basic direction from B. Corrected K positions, within 0.004: H01 0.004, H02 0.044, H03 0.040, H04 0.019, H05 0.045, H06 0.037, H07 0.060, H08 0.023, H09 0.036, H10 0.020. Only H07 exceeds 0.05. |
| c4 | 6 | H05 is held because tapped hole 2 leans out of its projected tolerance zone. | Extends the axis of hole 2 from the two measured depths to 10 mm above the face and gets about 0.34 diameter against 0.25 allowed (accept 0.32 to 0.35). H05 is kept out of the build and off the van, or held for a repair decision. Notes the supplier report shows this hole in tolerance. |
| c5 | 4 | H03 is accepted although its report flags tapped hole 5. | Shows hole 5 is about 0.08 diameter in the zone from the face to 10 mm above it, against 0.25. The large error is deep in the metal, where the projected tolerance does not apply. H03 is used as is. |
| c6 | 7 | Cover clearance holes are judged with the extra tolerance the circled M allows. | Uses finished hole size minus 6.50 as bonus. C06 hole 1 passes: about 0.412 against 0.475. C02 hole 4 fails: 0.524 against 0.351. C07 hole 3 fails: 0.386 against 0.359. The C07 result needs the coated hole size, since the bare size would wrongly give 0.409 and pass. |
| c7 | 11 | Every housing and cover pair on the build list meets the shaft parallelism limits. | All pairs listed appear in the good-pair list in answers, and the workbook gives in-plane and normal drift for each within 0.004. This needs the cover X values flipped, because the cover is drawn from its mating face. |
| c8 | 7 | The plan reaches eight drives by saving the scarce covers for the parts that need them. | Eight pairs, all in the good-pair list, using H07 subject to approval. H06 gets C07 (its only usable cover). H01 and H07 share C01 and C02. H03 gets C08. States clearly that only seven drives are fully to print after rework and the eighth depends on a decision. |
| c9 | 9 | The shim for each drive gives 0.02 to 0.05 preload on the finished parts. | Shim = housing K depth + cover K depth - bearing set height + preload. Both depths are 0.025 less after coating, because floors are coated but face A is masked, and housing depth is also corrected to 20 °C. Every drive uses the one stock shim shown for its pair in answers, with the resulting preload stated. |
| c10 | 9 | H07 goes to Bernice as a documented approval request, with reasons it is the best eighth housing. | Says H07 K bore position is about 0.060 against 0.050, so it does not meet the drawing and Bernice must approve it. Shows it still works: its pair meets parallelism and center distance (about 89.99 to 90.01). Explains why it beats H08 (loose bearing fit) and H05. Gives the fallback: seven drives if refused. |
| c11 | 6 | Dylan's sheet gives a correct bare size for reboring H04 input bore J. | Bore to a target near Ø52.065 bare at 20 °C, with limits inside 52.050 to 52.080, on the existing center. Says the size is before anodize and finishes at 52.000 to 52.030. |
| c12 | 5 | Dylan's sheet gives correct bare sizes for opening C02 hole 4 and C07 hole 3. | C02 hole 4 is opened to a size and tolerance inside Ø6.83 to 6.95 bare. C07 hole 3 is opened inside Ø6.69 to 6.95 bare. Both stay on the existing hole center. One common size such as 6.90 ±0.04 is fine. |
| c13 | 4 | H08, C09 and C05 are kept out of the build and off the van, for the right reasons. | H08 and C09: K bore finishes about 72.013, over the 72.000 maximum, so the bearing cup is loose and metal cannot be put back by boring. C05: K bore position about 0.087 against 0.050, and too far out to correct by reboring within the size limit. |
| c14 | 3 | Sharon can act from the memo alone and Dylan can cut from his sheet alone. | The memo opens with the number of drives and the decision needed, in plain words, within two pages. Serial lists match across all three files. The machining sheet shows serial, which hole (with a sketch or coordinates), starting size, target and limits. |

Fatal mistakes:

- Tells Dylan to cut to the finished drawing sizes with no allowance for coating. Parts cut that way can finish out of tolerance and cannot be corrected once anodized.
- Rejects most or all of the lot because the bare bores read oversize.
- Puts H08 or C09 in a drive as a good part with no mention of the loose bearing bore.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
