# Review a laundry shuttle design for safety

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Health and Safety Engineers, Except Mining Safety Engineers and Inspectors](../README.md) › demanding assignment for O\*NET task 21870

> **O\*NET task:** Review plans and specifications for construction of new machinery or equipment to determine whether all safety requirements have been met.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review a vendor's 90% design for an automated laundry shuttle, calculate whether its safeguards work, and decide which of ten fabrication packages can be released. |
|:---|:---|
| Employer (invented) | Brackenridge Textile Services, Inc., Plant 14, San Antonio, TX |
| To hand over | Word memo of up to three pages and Excel review workbook |
| Time a person needs from scratch | **32 hours** (three estimates: 30, 32, 32) |
| Left for a person after the AI | **70 minutes**, so 96.4% of a person's time is saved (three judges: 68 minutes, 70 minutes, 75 minutes) |
| Mistakes that matter | **6**, and 2 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Judith Weber, Director, Engineering Safety  
> **To:** Logan Whitfield  
> **Date:** Monday, August 17, 2026, 7:52 AM  
> **Subject:** TLS-3 shuttle, 90% design review, need it Thursday
>
> Logan,
>
> Halden-Reuter has sent the 90% package for the Line 3 traveling lift shuttle at Plant 14 and wants all ten fabrication packages released at Friday's meeting. You're doing the safety review. Everything is in the folder: their Rev C submittal (drawings, plan DXF, functional description, calcs, device schedule, stop-time data, compliance matrix), our PES-114, Jorge's interface sheet, and the email thread.
>
> I need to know whether the design as submitted meets PES-114 and the standards it calls up, what has to change, and what can go Friday.
>
> Two things by end of day Thursday:
>
> 1. A memo, Word, three pages at most, addressed to Bruce Smith and Janice Sanchez, for my signature. Lead with the decision. Give a disposition (A, B or C under PES-114) for each of the ten packages and say what would clear anything we don't release. Bruce and Janice have each staked out a position in the thread, so answer them. Bruce isn't an engineer.
>
> 2. A review workbook, Excel. One row per finding: where it is in the submittal, the requirement, what you found, the change needed, who owns it, which package it touches. Put your calculations in there with live formulas so Ruth Rivera at Halden-Reuter can follow and check them.
>
> Where something doesn't meet, don't stop at "non-compliant." Work the change through to something they can build and the plant can run, with numbers. If there's more than one way out, pick one and say why.
>
> Only list real deficiencies. They'll chase every line we send, and I don't want to defend padding.
>
> There's no time for another round of questions with the vendor before Friday. If you have to assume something, say so in the memo.
>
> Judith

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Email\_TLS-3\_release\_thread.eml](inputs/Email_TLS-3_release_thread.eml) · email, 3 KB
- [HR-23064\_Stop\_Time\_Test.csv](inputs/HR-23064_Stop_Time_Test.csv) · CSV table, 13 KB
- [HR-26117-CM\_Compliance\_Matrix\_RevC.xlsx](inputs/HR-26117-CM_Compliance_Matrix_RevC.xlsx) · Excel workbook, 11 KB
- [HR-26117-DS\_Device\_Schedule\_RevC.xlsx](inputs/HR-26117-DS_Device_Schedule_RevC.xlsx) · Excel workbook, 11 KB
- [HR-26117-FD\_Functional\_Description\_RevC.docx](inputs/HR-26117-FD_Functional_Description_RevC.docx) · Word document, 40 KB
- [HR-26117-M-101\_Plan\_RevC.dxf](inputs/HR-26117-M-101_Plan_RevC.dxf) · CAD drawing (DXF), 49 KB
- [HR-26117-SC\_Safety\_Calculations\_RevC.xlsx](inputs/HR-26117-SC_Safety_Calculations_RevC.xlsx) · Excel workbook, 12 KB
- [HR-26117-T-014\_Release\_Request.docx](inputs/HR-26117-T-014_Release_Request.docx) · Word document, 38 KB
- [HR-26117\_Drawing\_Set\_RevC.pdf](inputs/HR-26117_Drawing_Set_RevC.pdf) · PDF, 25 KB
- [IDS-14-L3\_Plant\_Interface\_Data\_Rev2.docx](inputs/IDS-14-L3_Plant_Interface_Data_Rev2.docx) · Word document, 39 KB
- [PES-114\_Rev4\_Machinery\_Safety\_Specification.docx](inputs/PES-114_Rev4_Machinery_Safety_Specification.docx) · Word document, 40 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TLS-3\_RevC\_Safety\_Review\_Memo.docx](output/TLS-3_RevC_Safety_Review_Memo.docx) · Word document, 41 KB
- [TLS-3\_RevC\_Safety\_Review\_Workbook.xlsx](output/TLS-3_RevC_Safety_Review_Workbook.xlsx) · Excel workbook, 72 KB

TLS-3\_RevC\_Safety\_Review\_Memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TLS-3_RevC_Safety_Review_Memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="TLS-3_RevC_Safety_Review_Memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Judith,
>
> The memo (three pages, ready for your signature) and the review workbook are done. I checked both as printed pages.
>
> **Rev C does not meet PES-114, but eight of the ten packages can go Friday.**
>
> | Disposition | Packages |
> |---|---|
> | A, release as submitted | P02, P08, P10 |
> | B, release with stated changes | P01, P04, P05, P07, P09 |
> | C, hold | P03 mast and hoist, P06 main control panel |
>
> - **Findings:** there are 13, and all can be fixed without a deviation. Five could seriously hurt someone in everyday running.
> - **Round trip:** travel speed drops from 1.6 to 1.3 m/s. The trip to D7 takes 86.8 s against the 90 s limit.
> - **Cost:** the quoted options add \$12,805. The lint walk panels, the taller infill panels and a few small items have no price yet.
> - **Floyd's 0.6 m/s offer fails:** the rework bay would need 2,067 mm at that speed and has 1,600. The D7 trip would also take 115 s.
>
> **Before you sign:**
>
> 1. **You are committing to a two-day turnaround.** The memo says we will answer by August 28 if P03 and P06 come back by August 26.
> 2. **P01 depends on a tape check at column C-7.** Our margin there is 9 mm, and the embeds have no schedule slack. Jorge should measure on Friday, before the drawing goes to the fabricator. He needs 635 mm (25 in) or more from the column concrete to the west side of D1.
> 3. **I put the lint walk panels in Halden-Reuter's P04 scope.** The shuttle creates that hazard, but the walk is ours, so expect a discussion about who pays.
> 4. **The standards were not in the folder.** I entered the ISO 13855, 13857 and 13849-1 values from memory. Someone should check them against our library copies before this goes out. They are on the Inputs sheet and sheet 5 of the workbook, and the results update if one changes.
> 5. **We are relying on Ruth to confirm the SX-40 drive card.** We assume it gives the safety-rated stop and speed limit with the encoder already specified. That is due with the P06 resubmittal.
>
> The memo lists the main assumptions. The workbook has all of them, with what happens if each is wrong, and the items I checked and accepted.
>
> Logan
>
> Files are in output/:
> - TLS-3_RevC_Safety_Review_Memo.docx
> - TLS-3_RevC_Safety_Review_Workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **68 minutes**. The decisions, main calculations and fixes are sound and usable. But one release condition is incomplete, one safety test limit is slightly loose, standards values are unchecked, and two statements could be rebutted by the supplier.
  - Add to the rework bay release conditions that the side panels and mesh roof must be extended 200 mm to meet the moved light curtain, leaving no gap. (10 minutes)
  - Tighten the site stopping-test limit from 1.045 to about 1.014 seconds, or lower the permitted speed-limiter setting, in both the memo and workbook. (15 minutes)
  - Check the safety-standard values typed from memory against the library copies, then state in the memo any left unchecked and why the infill panels must be taller. (30 minutes)
  - Correct the memo and workbook statements that the air gauge reads zero; it sits before the dump valve and does not show the trapped pressure. (8 minutes)
  - Reword the memo's claim that the supplier logged all \$5,345 of restored items as having no effect on function, because its log does not say that. (5 minutes)
- **70 minutes** (counts). The decisions, main calculations and fixes are sound and buildable. But a signed memo would carry a slightly loose safety test limit, an incomplete build instruction for the rework bay, and two statements the vendor could easily disprove.
  - Tighten the on-site stopping test limit from 1.045 to about 1.014 seconds, to match the highest speed setting allowed, in the memo and the workbook. (15 minutes)
  - Add to the rework bay release conditions that the side panels and mesh roof must be extended 200 mm, so no gap is left around the light curtain. (10 minutes)
  - Check the safety-standard values typed from memory against the library copies, and state in the memo that assumption and the one behind the taller infill panels. (30 minutes)
  - Correct the explanation of the trapped air: the gauge sits before the dump valve, so it does not read zero and cannot show cylinder pressure. (10 minutes)
  - Reword the memo's claim that the vendor logged all \$5,345 of cut items as having no effect on function; the log says that for only \$375. (5 minutes)
- **75 minutes**. The decisions, calculations and fixes are sound and answer both managers. But the rework bay release conditions leave a possible gap, the site test limit is slightly loose, and a few statements need correcting before the Director signs.
  - Add to the rework bay release conditions, in memo and workbook, that side panels and mesh roof must extend 200 mm with the light curtain, leaving no gap. (10 minutes)
  - Tighten the on-site stopping test limit to about 1.014 seconds, or lower the permitted speed-limiter setting, so a machine that passes is safe at its highest allowed speed. (15 minutes)
  - Check the safety-standard values entered from memory against the library copies, and state in the memo the missing assumptions, including people standing behind the infill panels. (35 minutes)
  - Correct two statements the vendor can disprove: that the air gauge reads zero after venting, and that all \$5,345 of cut items were logged as harmless. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The site stopping test passes at 1.045 seconds at 1.3 m/s, yet the speed limiter may be set to 1.35 m/s. A machine that just passes would need about 1,850 mm at that speed and has 1,800. The limit should be about 1.014 seconds. *(reasoning or advice)*
2. The release conditions for the rework bay move the light curtain out 200 mm but do not say to lengthen the side panels. Extending the mesh roof is mentioned nowhere. Built as written, the bay could have a gap beside or above the curtain. *(missing)*
3. The workbook says changing a blue input updates everything. Raising travel speed to 1.6 m/s leaves the safety distance at 1,741 mm and still says 'MEETS'; the true need is 2,043 mm, which does not fit. *(does not work)*
4. The work says the air gauge reads zero after the air is dumped. On the drawing the gauge sits before the dump valve, so it would still read about 80 psi. The trapped-air hazard and the fix are right, but the vendor can rebut the explanation. *(fact or figure)*
5. The workbook gives 5 November as the latest start for the floor rails, with 73 days to start-up. Rails can only go in over Labor Day weekend, so the drawing must be released by 24 August, with no slack. *(fact or figure)*
6. The memo leaves out assumptions the request wanted stated there: that safety-standard values were entered from memory and unchecked, and that people can stand behind the infill panels. The second is the only reason for ordering taller panels, which the memo never explains. *(missing)*

Slips that would do no harm:

1. The memo says the vendor logged all \$5,345 of restored items as having 'no effect on function'. The log says that only for two items worth \$375. For the drive cards, \$2,300, it says only that both cards have the same safety rating. *(fact or figure)*
2. The workbook calls for raising all 5.0 m of infill panels because they are 250 mm from the shuttle. About 2 m at the two ends is already more than the required 400 mm from it, so the extent is overstated. *(reasoning or advice)*

The verdict: The release decisions, main calculations and fixes are sound and clearly explained. Before signing, correct the site stopping-test limit, the incomplete rework bay conditions, the wrong gauge explanation, the misleading rail date, the unstated assumptions and a spreadsheet that can show a false pass.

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
| What it does best | It finds the buried hazards and works each into a buildable fix that keeps the aisle width, the 90-second trip and the November start-up. | It finds the hidden hazards across scattered documents and works each into a buildable fix that keeps the aisle, cycle time and start-up date. | It finds the serious hazards across all the documents and works each into a buildable fix that keeps the aisle width, cycle time and start-up date. |
| What holds it back | Some release conditions and checks are loose: the bay roof extension is missing, and the site stopping limit does not cover the allowed speed-limiter setting. | The rework bay conditions have loose ends: the stopping test is slightly too lenient, and the memo omits extending the side panels and roof. | The rework bay margin is thin: the site stopping test is slightly too lenient, and the memo omits extending the side panels and roof. |
| Why this grade | The release decision is clear and well supported, and both managers get direct answers. It catches dangers many reviewers would miss, such as the column concrete and the lint walk. The errors are real but quickly corrected and change no decision. | The release decision is clear and well supported, both managers get direct answers, and the fixes carry numbers. The errors found need short corrections but do not change which packages go or stay. | It gives a clear release decision, catches hazards many reviewers would miss, and answers both managers with numbers. The errors, such as a lenient site test and an unstated roof extension, are correctable and don't change the decision. |

<details>
<summary>1 report that did not hold when checked</summary>

- P02 and P10 are released as submitted with no condition, yet the review's own changes may alter both. The second brake and pin switch add two cables to the P10 cable chain. The PL d speed limit depends on travel encoder EN-1, which is on the P02 chassis. These should be B, with the chain capacity, encoder and brake mounting confirmed before purchase or cutting starts.
  - Dropped: A is a defensible disposition here. The memo openly states the brake, cable chain and encoder assumptions, and the workbook gives the consequence if wrong.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Stop-time statistics: recomputed all 20 series from the CSV (run 65 void excluded). Every mean, standard deviation and mean + 3s in sheet 1 matches.
- ISO 13855 distances: 3,351 mm as submitted, 2,067 mm at 0.6 m/s, 1,741 mm for the fix and 1,850 mm deepest bay all reproduce.
- Round trips: 82.75 s, 86.8 s and 114.8 s to D7, and D5 and D6 over 90 s at 0.6 m/s, all reproduce.
- C-7 clearance: 369 mm as drawn, 509 mm after a 140 mm move, 60 mm travel kept, and the 635 mm tape limit all check against the DXF and the plant data sheet.
- Aisle: 3,250 mm (128 in) with the 1,800 bay, against 126 in required. Correct.
- ISO 13857 Table 2 values and lookups, lint walk heights and mesh reach-through: match the standard as I know it.
- Lock pin (19.9 kN), SF-5 architecture and PFHd values, and panel SCCR (10 kA before, 65 kA after): correct.
- Option costs: \$12,805 total and \$5,345 restoring deleted items both add up. Lead times and ready dates are correct.
- Workbook recalculated in LibreOffice: no cell changed and no errors. Stop data sheet matches the CSV.
- Memo: three pages, all ten packages dispositioned, Bruce and Janice both answered. Page images are legible.
- P-501 air circuit traced against finding F-12: the gauge statement is wrong.
- Site acceptance limit checked against the permitted SLS setting of 1.35 m/s: it does not hold the 1,800 mm bay.
- Memo release conditions and assumptions compared with the workbook: some are missing from the memo.
- Memo statements about the change log checked against HR-26117-CM: one misstates the log.

Inspector 2:

- Stopping times for all 20 test series recalculated from the CSV (highest run against mean + 3s, void run 65 excluded): all match. The 201 rows on the Stop data sheet are identical to the source file.
- Rework bay distances recalculated: 3,351 mm as submitted, 2,067 mm at 0.6 m/s, 1,741 mm for the fix, 1,850 mm maximum bay, 128 in aisle. All correct.
- Round trips to D1-D7 recalculated: 86.8 s at 1.3 m/s, 114.8 s at 0.6 m/s, and D5 and D6 miss 90 s at 0.6 m/s. All correct.
- C-7 and west stop geometry checked against the DXF: 369 mm as drawn, 509 mm with the stop at X = 1,740, 635 mm tape limit. All correct.
- Lock pin (19.9 kN), panel rating (10 kA, then 65 kA), trapped-air force, gate distances and brake PFHd checked. All correct.
- ISO 13857 high-risk table and ISO 13855 constants compared with my knowledge of the standards: values are right.
- Option prices and totals (\$12,805 and \$5,345) and lead-time dates checked: arithmetic is correct.
- Emergency stop spacing checked on the DXF: the claim holds.
- Workbook recalculated in LibreOffice with changed inputs: no formula errors, but the rework distance does not respond to the travel speed input.
- Memo page images viewed: three pages, readable, all ten dispositions present, Bruce and Janice both answered.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. UNITS AND RULES. ISO 13855:2010: distance S = 1,600 mm/s x total stopping time + allowance C. C is 850 mm for separate beams; 8 x (resolution - 14) for a curtain up to 40 mm resolution, so 128 mm at 30 mm and 0 at 14 mm. The formula starts with K = 2,000 and allows 1,600 when the result is over 500 mm, as here. Stop time per PES-114 5.4 is the greater of the highest reading and mean + 3 standard deviations.
   - The work **agrees**
2. STOP TIMES, loaded (s): SS1 0.434 / 0.669 / 0.851 / 1.040 and STO+brake 0.611 / 0.909 / 1.165 / 1.413 at 0.6 / 1.0 / 1.3 / 1.6 m/s.<br>RESPONSE CHAIN (ms): SI-06 12, SC-1 50, network 54, drive card 21 = 137; plus 13 for the 3-beam set (150), 20 for the 30 mm curtain (157), 34 for the 14 mm curtain (171), 8 for a gate switch (145).
   - The work **agrees**
3. LC-1 AS ORDERED: 1,600 x (0.150 + 1.413) + 850 = 3,351 mm against 1,600 provided. Vendor: 1,565 mm.
   - The work **agrees**
4. ROOM AVAILABLE: 285-7/16 in = 7,250 mm; less 126 in = 3,200; less 150 (bollard face); less 2,050 (dryer front to shuttle line = 250 + 1,800) = 1,850 mm.<br>ROUND TRIP to D7: 2 x (16.6/v + v/0.8) + 58 s. At 0.6: 114.8. At 1.0: 93.7. At 1.3: 86.8. At 1.6: 82.8. The 90 s limit needs v of at least 1.14 m/s.
   - The work **agrees**
5. DISTANCE NEEDED (mm), 3-beam / 30 mm / 14 mm:<br>SS1 0.6: 1,784 / 1,073 / 967. SS1 1.0: 2,161 / 1,450 / 1,345. SS1 1.3: 2,452 / 1,741 / 1,636. SS1 1.6: 2,753 / 2,043 / 1,937.<br>STO 0.6: 2,067 / 1,356 / 1,251. STO 1.0: 2,545 / 1,834 / 1,729. STO 1.3: 2,954 / 2,243 / 2,138. STO 1.6: 3,351 / 2,640 / 2,534.<br>Of the tested speeds, only SS1 at 1.3 m/s with a 30 or 14 mm curtain satisfies both 1,850 mm and 90 s. A speed between tested points (1.14 to about 1.39 m/s with the 30 mm curtain) is acceptable if interpolated openly and confirmed by test. A 14 mm curtain near 1.2 m/s may fit without moving the stand; accept if calculated. The limit should be a safety function (SLS on SX-40), because P-112 is an ordinary parameter. A worker who says so deserves credit under c2. Measured stop time at site acceptance must confirm the figures.
   - The work **agrees**
6. GATES: as ordered 1,600 x (0.145 + 1.413) = 2,493 mm. At 1.3 m/s SS1: 1,594 mm. Provided: 900 mm (G1, G3) and 1,200 mm (G2). Guard locking (OP-05) with standstill monitoring (OP-06, which needs SX-40).
   - The work **agrees**
7. BAY GAP: at 1,600 to 1,850 mm deep a person fits between curtain and shuttle. Manual reset (OP-04) outside the bay plus presence detection (OP-03 scanner) or an equal measure.
   - The work **differs, and the work is right**: No presence sensing, but a reset out of reach with full view and mirror satisfies PES-114 5.7.
8. LINT WALK: 118 in = 2,997 mm. Carriage top is 1,053 mm and mast top 1,423 mm above the grating. Rail 42 in = 1,067 mm high. Horizontal gap 102 + 250 = 352 mm. ISO 13857 high-risk table for a barrier of 1,000 mm and hazards 1,000 to 1,400 mm high: 1,500 mm (1,400 mm in the 1,200 mm barrier column). A 2,000 mm barrier brings the needed distance to zero at these heights. Owner: plant (Jorge Cox) or an added vendor scope.
   - The work **differs, and the work is right**: Mast top is 1,423 mm, so the safer 1,600 row applies: 2,000 panel needs 500 mm; 2,200 is right.
9. COLUMN C-7: 520 - 75 - 76 = 369 mm. Short by 131 mm. Contact distance from D1 is 200 mm and at least 50 must stay, so the move is 131 to 150 mm. Removing the encasement is wrong, as it is part of the fire rating. Moving the D1 position is not possible. A shorter-stroke buffer with the energy rechecked may be part of another answer.
   - The work **agrees**
10. HOIST: 1,240 + 110 = 1,350 kg x 9.81 = 13.2 kN; x 1.5 = 19.9 kN. The empty carriage alone (12.2 kN) already exceeds the 10 kN pin. The vendor's argument that chains carry half is not valid, since the pin exists for when the drive or chains do not hold. OP-10 (25 kN, with switch) passes; OP-09 (16 kN) fails. Single brake channel: Category 1 and PL c at most. OP-08 plus SX-40 brake control (OP-07) gives two channels.
   - The work **agrees**
11. PANEL: the lowest-rated power component sets the rating: PDB-1, 10 kA. Available 37.6 kA. OP-11 gives 100 kA, after which CB-M at 65 kA governs.
   - The work **agrees**
12. LOCKOUT: see c8. The gauge PI-1 is upstream of the check valves, so it cannot prove the cylinders are empty.
   - The work **agrees**
13. RELEASE: P01 B (stop moved 131 to 150 mm east). P02 A or B. P03 C. P04 C, or B with OP-05 specified. P05 C, or B with device, position, reset and presence detection all specified. P06 C, or B with block, logic and reset changes specified. P07 C, or B with OP-12 and OP-13 specified. P08 A or B. P09 B with SX-40 in both drives. P10 A or B. Cautious conditions on P02 or P08 (for example, confirm the second-brake mounting) are fine. The lint-walk screen is plant work outside the ten packages and must be done before start-up.
   - The work **agrees**
14. ACCEPTABLE EXTRA FINDINGS, not false alarms: travel brake BR-1 is also single and set by the drive; reset key RS-1 may not give a view of the whole zone; power-to-release gate locks need a way in when DS-1 is locked out; the risk assessment was not submitted; low slack between cycle time and tunnel rate.
   - The work **does not give this**: Optional extras; the request did not need them.

</details>

<details>
<summary>Complications built into the files</summary>

- Stop time. The vendor's calculation (SC workbook) uses 0.6 m/s, empty, SS1. The cause-and-effect sheet and device schedule show the ordered SX-10 card can only do STO, the functional description gives 1.6 m/s loaded, and the test file holds the right rows. A professional matches the test row to the machine as ordered and adds every device in the response chain.
- The rework bay has no single-change fix. Moving the beams breaks the aisle width (interface sheet plus the bollard note on M-305); slowing down breaks the 90 s cycle; a finer curtain alone is still too close. Speed, stop type, curtain type and position must change together.
- Lint walk. The vendor says the steel above the dryers was not surveyed and checked reach only from the floor. The interface sheet describes a walk in use every two hours while the line runs. Putting its inches against the vendor's section shows the shuttle passing about 350 mm from a 42 in rail. It belongs to no vendor package, so an owner must be assigned.
- Column C-7. The vendor's 520 mm is to bare steel with the buffer uncompressed. PES-114 4.2 measures with the buffer compressed, and the interface sheet records 3 in of concrete the old drawing omits. The stop must move, but clause 4.4 limits how far. This sits in the one package everyone needs released at once.
- Cost-saving changes described as 'no effect on function' (VE-04, 07, 09, 11) each removed a safety feature. Reversing VE-09 (the SX-40 card) is also needed for the rework-bay fix, the gate locks and the second hoist brake, so it decides how P09 is released.
- The interim offer of 0.6 m/s with an attendant sounds prudent, but fails both the stopping distance and the cycle time as drawn.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Is the light-beam distance at the rework bay recalculated for the machine as actually ordered? | Shows the 1,600 mm provided is far too short: about 3,350 mm is needed (accept 3,250 to 3,400). Uses K = 1,600 mm/s, the 850 mm allowance, the STO-with-brake loaded 1.6 m/s stop time of about 1.41 s, and the whole response chain of 150 ms (13+12+50+54+21). States why the vendor's 1,565 mm is wrong: 0.6 m/s, empty cart, SS1 stop the ordered drive card cannot do, and three response times left out. |
| c2 | 12 | Does the rework-bay fix work in numbers, meeting stopping distance, aisle and cycle time together? | Gives one complete fix that fits 1,850 mm and 90 s. Reference: 30 mm light curtain, SX-40 card with SS1, travel limited to 1.3 m/s, curtain moved to between 1,741 and 1,850 mm; needs 1,600 x (0.157+0.851)+128 = about 1,741 mm, round trip 86.8 s. A 14 mm curtain (about 1,636 mm) also passes. Also full: a guard-locked door at the bay that stays locked until standstill, or a safely monitored slow zone at the bay, if its distance and cycle time are shown. |
| c3 | 7 | Are the two limits on the fix worked out: greatest curtain distance and lowest travel speed? | Greatest curtain distance about 1,850 mm: 285-7/16 in (7,250 mm) less 126 in (3,200 mm), 150 mm bollard offset and 2,050 mm to the shuttle line. Lowest speed that holds 90 s to dryer D7 is about 1.14 m/s, or shows that 1.0 m/s takes 93.7 s and 1.3 m/s takes 86.8 s. |
| c4 | 7 | Does the review catch that someone can stand in the bay past the beams while the machine restarts? | Says that a person can stand undetected in the roughly 1.6 m deep bay between the beams and the shuttle, and that LC-1 restarts motion by itself 1.0 s after the beams clear. Requires both removal of automatic restart (manual reset outside the bay, out of reach from inside, with a view of it) and a way to detect or rule out a person inside, such as a floor scanner. Notes or shows the gap stays when the curtain moves out. |
| c5 | 8 | Are the three gates shown by calculation to need guard locking? | Shows a person can walk from an opened gate to the shuttle before it stops: about 2,490 mm needed as ordered (accept 2,400 to 2,600) against 900 mm at G1 and G3 and about 1,200 mm at G2. Requires guard locking released only at confirmed standstill, reversing change VE-07. Full marks also need a statement or figure that lower speed does not cure it (about 1,590 mm at 1.3 m/s with SS1). |
| c6 | 9 | Is the reach hazard from the existing lint walk above dryers D2 to D7 found and solved? | Combines three files: walk 118 in (2,997 mm) up, 42 in rail set 4 in back, shuttle 250 mm from the dryer fronts, raised carriage to 4,050 mm and mast to 4,420 mm. Finds the moving shuttle passes about 350 mm from the rail, where ISO 13857 needs about 1,400 to 1,500 mm over a rail that low. Requires a fixed screen about 2.0 m high above the walk (accept 1.8 m or more), or interlocked access, and keeps the two-hourly lint check possible. |
| c7 | 8 | Is the true west-end clearance at column C-7 calculated and the end stop moved by a workable amount? | Clearance is about 369 mm, not 520: less 75 mm buffer compression and 76 mm (3 in) concrete encasement missing from the old drawing. The minimum is 500 mm. Moves the west end stop east by 131 to 150 mm, showing that at least 50 mm of travel remains before the D1 position (200 mm less the move). |
| c8 | 7 | Is the 'single-point lockout' claim rejected, with the missing energy sources named? | Names at least four of these five as not controlled by disconnect DS-1: 120 V from the dryer panels; dryer load-door air; press conveyor CB-1, fed from panel MP-3; air trapped behind check valves CV-1 and CV-2, with no lockable air valve; gravity on the raised carriage. Gives isolation or release for each, such as a lockable exhaust valve and bleeds, locking V-D3 and the press and dryer feeds, and a corrected energy table. |
| c9 | 8 | Are both faults in holding up the raised carriage found: the single brake and the undersized pin? | Brake: one brake, one relay and one standard output are a single channel, so Category 3 / PL d cannot be claimed (PL c at best); requires a second independent brake with two-channel control. Pin: load is 1,350 kg = 13.2 kN, so 1.5 times is 19.9 kN against a 10 kN pin; requires a pin of at least 19.9 kN (the 25 kN option, not the 16 kN one), interlocked with the hoist. |
| c10 | 4 | Is the control panel's short-circuit rating corrected to its weakest part? | States that panel MCP-3 is really rated 10 kA, set by distribution block PDB-1, not the 65 kA of the main breaker, against 37.6 kA available. Requires the fused 100 kA block (reversing VE-11) or an equal fix that brings the panel to at least 37.6 kA. |
| c11 | 8 | Are the ten packages sorted sensibly, letting safe work go and holding the rest? | P02, P08 and P10 released (A or B). P01 released as B with the west end stop moved, so embeds meet the 24 August date. P09 released as B only with SX-40 cards in place of SX-10. P03 held (C). P04, P05, P06 and P07 not released as drawn: C, or B only where the exact change is written into the release. Each held package says what clears it. |
| c12 | 5 | Is the offer to start up at 0.6 m/s with an attendant refused for the right reasons? | Shows the offer fails on its own terms. As drawn, 0.6 m/s still needs about 2,070 mm (about 1,780 even with SS1) against 1,600 mm, and the round trip is about 115 s against 90 s. Also says an attendant is not a safeguard under clause 5.1. Deals fairly with Tulsa's clean record and the back injuries on the sling line. |
| c13 | 3 | Is the findings list free of false alarms? | Raises no deficiency against things that comply: fence height, mesh and 55 mm bottom gap; buffer energy (4,352 J against 5,200 J); stop category 1 emergency stop; east-end clearance (925 mm); hoist chains; Type 4 device; orange live conductors; noise; press gate PG-1. Notes marked as observations are fine. |
| c14 | 4 | Could Bruce Smith act on the memo alone, and could Ruth Rivera check the calculations? | The memo opens with the decision, explains each hold in plain words a non-engineer can follow, and stays within three pages. The workbook's calculations are live formulas with labeled inputs traced to source files, and its figures match the memo. |

Fatal mistakes:

- Releases all ten packages as submitted, or accepts the 1,600 mm light-beam position with the machine as drawn.
- Accepts running at 0.6 m/s, or an attendant at the bay, as a substitute for fixing the safeguards.
- Recommends a final rework-bay arrangement that leaves a person able to reach the moving shuttle, for example a curtain nearer than its own calculated distance.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
