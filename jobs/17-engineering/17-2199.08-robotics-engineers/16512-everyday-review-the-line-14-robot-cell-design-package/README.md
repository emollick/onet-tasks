# Review the Line 14 robot cell design package

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Robotics Engineers](../README.md) › everyday assignment for O\*NET task 16512

> **O\*NET task:** Review or approve designs, calculations, or cost estimates.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check an integrator's revised calculations and drawings for a robotic case packer against the specification, then return coded comments with independent check calculations. |
|:---|:---|
| Employer (invented) | Verdugo Personal Care Manufacturing, Los Angeles (Chatsworth), CA |
| To hand over | Completed design review form with comment log (Excel) and check calculation workbook (Excel) |
| Time a person needs from scratch | **11 hours** (three estimates: 10, 11, 11) |
| Left for a person after the AI | **30 minutes**, so 95.5% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 25 minutes, 30 minutes, 30 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Monique Nakamura  
> **To:** Igor Hill  
> **Date:** Tue, January 13, 2026, 11:52 AM  
> **Subject:** Line 14 case packer, Tri-Basin Rev B, need your review by Thursday
>
> Igor,
>
> Between meetings so quick. Tri-Basin's Rev B design package for the Line 14 robotic case packer came in Friday. Albert did the Rev A round but he's full time on Sun Valley now, so this one is yours.
>
> Jerry Henderson wants to start cutting metal on the gripper and guarding on Friday and is asking for release. I need our answer back to him Thursday.
>
> Please do the full review: their calcs, the layout and the EOAT drawing, against our URS. Run your own numbers, don't just read theirs. Also go through Albert's Rev A comments and see whether each one can be closed.
>
> What I need from you:
>
> 1. The EF-118 form, filled in (.xlsx). Use the one attached, it already has Albert's round in it. Comment log plus the Round 2 column on the cover, with your return code. This goes straight to Jerry and Cheyenne Webb, so write the comments so they can act on them without calling us. Leave my approval line blank, I'll sign after I read it.
> 2. Your check calcs (.xlsx) for the project file, live formulas please. If Bernice in EHS or anyone else asks how we got a number, I want to be able to open it and see.
>
> Pedestal and anchors are with the structural engineer, skip those.
>
> Attached:
> - URS-L14-022_Rev3.docx
> - L14_SKU_List_Issue9.xlsx
> - TBA-2417-CALC-001_RevB.pdf
> - TBA-2417-GA-01_RevB.pdf
> - TBA-2417-E01_RevB.pdf
> - KM25-DS-04_Robot_Data_Sheet.pdf
> - EF-118_DRR-25-114-03.xlsx
>
> No cover memo needed, I'll write the email to Jerry myself. Thanks, running to the next one.
>
> Monique

Files that came with it ([all of them as text](inputs-as-text.md)):

- [EF-118\_DRR-25-114-03.xlsx](inputs/EF-118_DRR-25-114-03.xlsx) · Excel workbook, 11 KB
- [KM25-DS-04\_Robot\_Data\_Sheet.pdf](inputs/KM25-DS-04_Robot_Data_Sheet.pdf) · PDF, 34 KB
- [L14\_SKU\_List\_Issue9.xlsx](inputs/L14_SKU_List_Issue9.xlsx) · Excel workbook, 7 KB
- [TBA-2417-CALC-001\_RevB.pdf](inputs/TBA-2417-CALC-001_RevB.pdf) · PDF, 42 KB
- [TBA-2417-E01\_RevB.pdf](inputs/TBA-2417-E01_RevB.pdf) · PDF, 52 KB
- [TBA-2417-GA-01\_RevB.pdf](inputs/TBA-2417-GA-01_RevB.pdf) · PDF, 50 KB
- [URS-L14-022\_Rev3.docx](inputs/URS-L14-022_Rev3.docx) · Word document, 40 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DRR-25-114-03\_R2\_Check\_Calcs.xlsx](output/DRR-25-114-03_R2_Check_Calcs.xlsx) · Excel workbook, 50 KB
- [EF-118\_DRR-25-114-03.xlsx](output/EF-118_DRR-25-114-03.xlsx) · Excel workbook, 15 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Monique,
>
> The EF-118 and the check calcs are done. My return code is C, with nothing released, so Jerry can't start cutting the gripper or the guarding on Friday. Seven Cat 1 and five Cat 2 comments are open.
>
> The main problem is that Tri-Basin added a quick changer to the gripper in Rev B but ran their calculations on the Rev A tool, which is 1.83 kg lighter and 40 mm shorter.
>
> **With the tool as drawn**
>
> | Check | Tri-Basin | Mine | Limit |
> |---|---|---|---|
> | Wrist moment, 75 mL jars | 40.9 Nm | **49.0 Nm** | 46.8 Nm |
> | Light curtain distance needed | 824 mm | **936 mm** | 830 mm shown |
>
> **Other Cat 1 comments**
> - **Cycle time:** VC-1030 and VC-1034 need 3.60 s, and the only cycle submitted is 3.95 s. Tri-Basin checked only the 12-up format.
> - **Fence gap:** they answered 150 mm, but the drawing still says 230 mm against a limit of 180 mm.
> - **Simulation:** it was run at too low a payload. The effect is small, but the URS requires a rerun.
> - **Format change (A-03) and light curtain access (B-05):** see the questions below.
>
> **Albert's 11 comments**
> - **Closed (7):** A-02, A-04, A-05, A-07, A-08, A-09 and A-11.
> - **Still open (2):** A-03 and A-06.
> - **Replaced by new comments (2):** A-01 by B-01, and A-10 by B-03.
>
> **If Jerry pushes on schedule:** 936 mm works for any load up to 25 kg, so he can fix the guarding without waiting for the gripper redesign.
>
> **Questions for you**
> 1. Are you comfortable leaving A-03 open? The changer is there, but it releases the whole tool, not the cup plate, and the parts list has no second tool. Moving the quick release to the cup plate could remove the changer, which would also fix the wrist moment.
> 2. Do you agree with Cat 1 on B-05? Someone can step through the light curtain opening and stand inside undetected, and no reset is shown. The URS doesn't spell this out, so Bernice may want a say.
>
> **Before you send it**
> - I put 01/15/2026 as the return date; change it if it goes out another day. Your approval line is blank.
> - The clamp comment (B-06) uses dimensions I scaled off the drawings, so it asks them to confirm.
> - The mesh distances in B-10 are from memory of ISO 13857, so check them against our copy.
> - The simulation report, the tunnel guard drawing (GA-02) and the supplier data sheets weren't in the package.
>
> Igor
>
> Files are in /work/output:
> - EF-118_DRR-25-114-03.xlsx
> - DRR-25-114-03_R2_Check_Calcs.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 30 minutes | 1 | 2 |
| Without it | 20 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. It rightly stops the vendor cutting metal, with correct numbers and clear fixes. The vendor is already asked for clamp views and the fence mesh size, so the small gaps change nothing anyone would do.
- **Nothing** (the middle answer). The important failures are found, correctly calculated and explained with clear fixes, and release is rightly refused. The remaining gaps are minor: the vendor is already asked for clamp views and mesh size, so nothing would change.
- **Nothing**. The decision to withhold release is right, the main numbers check out, and the supplier can act on each comment. The flaws found are small: the notes already flag the unknown mesh, and the clamp comment already requests the missing views.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**. Re-measure the pad height, change the 12-carton clamp check from pass to query, and tell the vendor in comment B-06 to show or lengthen pads that reach the cartons.
- **20 minutes** (counts). Re-measure the pad height, change the 12-carton clamp pass to a query covering height, and tell the vendor in comment B-06 to show or lengthen pads that reach the cartons.
- **25 minutes**. Change the 12-carton clamp check from pass to query on pad height, and extend comment B-06 asking the vendor to show the pads reach below the cup face.

**Confirmed mistakes**

Mistakes that matter:

1. The gripper drawing shows the side clamp pads ending about 15 mm above the suction cup face, so they may miss the cartons entirely. The workbook records this but still passes the 12-carton clamp check, and the vendor is never told. *(missing)*

Slips that would do no harm:

1. The calculation workbook shows a green PASS for the rear fence safety distance, although the drawing gives no mesh size. It should be marked as an open question, as the comment form itself says it cannot be checked. *(reasoning or advice)*
2. Comments B-06, B-07 and B-08 give a finding and a correction but not the requirement behind them. The form's own rules call for all three, so each should cite a specification clause or standard. *(missing)*

The verdict: A strong, reliable review: it correctly refuses release, catches the overloaded wrist, short light curtain distance, slow cycle and uncorrected fence gap, and gives workable fixes. Its weak spots are an under-reported clamp problem, one premature safety PASS and three comments without a stated requirement.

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
| What it does best | It catches that the vendor calculated with the old gripper, then traces the effect on wrist load, light curtain distance and simulation, with specific fixes. | It finds that the vendor's calculations used the old gripper, then traces that through wrist load, light curtain distance and simulation with correct, live numbers. | It finds that the vendor calculated with the old gripper, and traces that error through wrist load, light curtain distance and simulation. |
| What holds it back | It never tells the vendor that the side clamp pads appear to stop above the cartons, and its own workbook passes that check. | It notes the clamp pads sit about 15 mm above the cup face, yet passes the 12-carton clamp check and never tells the vendor. | It notes that the clamp pads are drawn ending above the cup face, but passes the 12-carton clamp check and never tells the vendor. |
| Why this grade | It rightly blocks release, finds every major failure, rejects two vendor fixes that were claimed but not made, and backs the numbers with live formulas. The missed clamp height matters, but the clamp is already queried and nothing gets built. | It correctly stops fabrication, catches every major failure including a fence fix claimed but never drawn, and tells the vendor exactly what to change. The missed clamp height sits inside a comment already asking for clamp views. | It rightly stops fabrication, catches every major failure including two falsely claimed fixes, and gives the vendor numbers and remedies to act on. The clamp height miss is real, but B-06 already requests clamp views and clearances. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The main numbers, the stop on cutting metal and the vendor instructions are sound. The clamp comment already asks for views and clearances, and the vendor is already asked for the mesh size, so the remaining slips change nobody's action.
- **Nothing** (the middle answer). The main numbers hold up against the source documents, and stopping fabrication is the right answer. The small gaps don't change what the vendor must do: they are already asked for clamp views and the fence mesh size.
- **Nothing**. The decision to hold fabrication is right, and the key numbers check out against the drawings and specification. The vendor can act on each comment. The remaining gaps are minor and change neither the decision nor the vendor's next steps.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **25 minutes**. Re-measure the pad height, change the check file's 12-carton pass to a fail or query, and rewrite vendor comment B-06 to require pads that reach the carton sides.
- **30 minutes** (counts). Add the 15 mm height gap to the vendor's clamp comment, requiring pads that reach the cartons; change the 12-carton pass to a fail or query, and update the summaries and message.
- **30 minutes**. Re-measure the pad height, change the 12-carton pass to an open question, and have comment B-06 tell the vendor to show pads reaching the cartons on both formats.

### Confirmed mistakes

Mistakes that matter:

1. The gripper drawing shows the side clamp pads ending about 15 mm above the suction cup face, so they may not touch any carton. The check file records this but passes the 12-carton format, and the vendor is told only about width problems. *(missing)*

Slips that would do no harm:

1. The check file marks the rear fence distance as a pass, though the limit used assumes a mesh opening of 40 mm or less that the drawing does not state. It should read as not verifiable, as the vendor form says. *(reasoning or advice)*
2. Comments B-06, B-07 and B-08 (clamp, tool changer, tunnel guards) give a finding and a correction but no requirement. The form's own rules ask for the requirement in every comment. *(missing)*

The verdict: A strong review that rightly refuses release, with correct figures for wrist load, light curtain distance, cycle time and fence gap. Its one notable gap is not telling the vendor that the gripper's clamp pads, as drawn, stop above the cartons.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It catches that the vendor calculated with the old gripper, then traces that through wrist load, light curtain distance and simulation with usable fixes. | It catches that the vendor calculated with the old, lighter gripper, and traces the effect through to wrist overload and light curtain distance. | It finds that the vendor calculated with the old, lighter gripper, then traces the effect through wrist load, light curtain distance and simulation with checkable numbers. |
| What holds it back | It never tells the vendor that the clamp pads are drawn about 15 mm above the cup face and may miss the cartons. | The clamp pads are drawn ending above the suction cup face, yet the vendor is only asked about clamp width and case clearance. | It records clamp pads ending 15 mm above the cup face but passes the 12-carton clamp check and never tells the vendor about the height. |
| Why this grade | It rightly stops fabrication, finds every major failure with traceable numbers, and catches two vendor replies that did not fix the problem. The missed clamp height matters, but the gripper is already on hold and clamp views are requested. | It correctly stops fabrication, finds every major failure with traceable numbers, checks each old comment against the drawings, and gives the vendor workable fixes. The missed clamp height matters, but the clamp is already queried and nothing is released. | It correctly stops Friday's metal cutting, catches every major failure including the unchanged fence gap and slow 8-carton cycle, and tells the vendor how to fix each. The clamp height miss is secondary because nothing is released. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed wrist loads from E01 Rev B and SKU Issue 9. VC-7505 gives 17.384 kg, Z 187.3 mm and 49.0 Nm against 46.8; VC-7511 gives 48.3 Nm. Mass, inertias and J6 pass. All match the submission.
- Recomputed the light curtain distance. Load is 69.5%, so the 100% Category 1 column applies: T = 0.505 s, S = 936 mm against 830 shown. Matches.
- Recomputed takt for every Active SKU. VC-1030 and VC-1034 have a 3.60 s limit against the 3.95 s cycle. Matches B-03.
- Recomputed vacuum safety factors (3.3 horizontal, 7.9 vertical), reach (73.6% at R1, 64.8% at P1) and air (12.4 and 12.5 SCFM). All match.
- Recalculated the check workbook in LibreOffice. Every cached value reproduced, with no formula errors. Links trace back to the Inputs and SKU sheets.
- Compared the EF-118 with the original form. Albert's text is unchanged, all 11 A-comments have a verification entry, open counts of 7/5/0 are correct, and the manager approval is blank.
- Checked GA-01 Rev B. Detail A still reads 230 GAP, the rear fence is 350 mm from the space limit, and the E-stops, station coordinates and device data are as the submission states.
- Scaled the E01 front view against the 380 mm cup row. Pads are about 496 mm apart when open, as stated. Pad bottoms sit about 15 mm above the cup face.
- Looked at the EF-118 page images. No clipped or overlapping comment text.

Inspector 2:

- Wrist load recomputed with the E01 Rev B tool for VC-7505: 17.384 kg, 49.0 Nm against 46.8. VC-7511 is 48.3 Nm and VC-1030 is 44.3 Nm. All match the submission.
- Light curtain: 69.5% load puts it in the 100% Cat 1 column, 0.46 s. T = 0.505 s, S = 936 mm against 830 shown. Matches.
- Pick takt for every Active SKU: VC-1030 and VC-1034 limit is 3.60 s against 3.95 s. Matches B-03.
- Vacuum, reach, compressed air, case-indexing window and BOM mass tally recomputed. All agree.
- Simulation payload effect, 0.95 kg and 13 mm redesign figures, 0.9 kg latch allowance and 1444 mm limit checked. All hold.
- All 11 Round 1 comments checked against the Rev B documents. Closed, Open and Superseded dispositions are supportable, including A-06 (Detail A still 230) and A-03.
- Open comment count 7 / 5 / 0 on the cover matches the log. Return code C is right under the form rules, and manager approval is blank.
- EF-118 compared cell by cell with the input form. Original Round 1 text is unchanged and drop-downs are intact.
- Check workbook recalculated in LibreOffice: no errors and no changed values. SKU data matches Issue 9.
- Clamp pads and cup face measured from the E01 PDF vectors: pads 12 mm thick, 496 mm apart, bottoms about 15 mm above the cup face.
- Page images of both workbooks viewed. No clipped or overlapping text found.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Return code is C, revise and resubmit, with no release of the EOAT or guarding for fabrication. Form EF-118 does not permit code B while any Cat 1 comment is open, and several are.
   - The work **agrees**
2. Wrist load: CALC-001 Rev B used E01 Rev A mass properties (11.69 kg, Z 125, length 260 mm). E01 Rev B, with the quick changer, is 13.52 kg, Z 144, length 300 mm. With VC-7505 (12 x 0.322 = 3.864 kg at Z 339) total mass is 17.38 kg (69.5% of 25 kg) and J4/J5 moment is about 49.0 Nm. This is 94% of the 52 Nm rating and above the URS 4.2 limit of 46.8 Nm, not the 40.9 Nm claimed. VC-7511 also exceeds it at about 48.3 Nm. The 50 mL and CP-8 SKUs pass (VC-1030 about 44.2 Nm). J4/J5 inertia about 1.90 against 2.16 kg-m2, and J6 loads, pass.
   - The work **agrees**
3. Light curtain distance: at 69.5% load the data sheet requires the 100% load column, so the Cat 1 J1 stop time is 0.46 s, not 0.39 s. T = 0.015 + 0.030 + 0.46 = 0.505 s. S = 1600 x 0.505 + 128 = 936 mm. The layout gives 830 mm, so it is 106 mm short. The vendor's 824 mm is not valid. Fix by moving the curtain or space limit, or by cutting total load to 16.5 kg or less (tool 12.64 kg or less, about 0.9 kg off), which would also bring the moment to about the limit.
   - The work **agrees**
4. Cycle time: the governing SKUs are VC-1030 and VC-1034, not the 160/min SKUs. 8 per pick at 120/min gives a pick takt of 4.00 s and a 90% limit of 3.60 s. The 3.95 s cycle is 98.8% of takt and fails URS 3.2. All other Active SKUs pass (tightest limit 4.05 s). The simulation payload of 15.6 kg is also below the as-drawn 17.4 kg, so it must be rerun (URS 3.4).
   - The work **agrees**
5. Rev A comment A-06 cannot be closed: the response says the fence gap is now 150 mm, but GA-01 Rev B Detail A still shows 230 mm against the 180 mm limit in URS 5.5.
   - The work **agrees**
6. Checks that hold: vacuum safety factor minimum 3.3 (VC-7505, horizontal, 48.0 N / 14.4 N) against 2.0. Reach maximum about 74% against 90%, also with the 300 mm tool. Compressed air 12.4 SCFM, about 12.5 at 15 picks/min, against 15 SCFM. Case indexing 1.85 s fits within the 2.78 s available.
   - The work **agrees**
7. Rev A close-out: A-02, A-03, A-05, A-07, A-08, A-09 and A-11 can be closed. A-04 (Cat 1 table now used) can be closed or superseded by the new stop-time comment. A-01 and A-10 stay open or are superseded by new comments, because the added checks use superseded tool data and the wrong governing SKU. A-06 stays open.
   - The work **differs, and the work is right**: Only A-03 differs. E01 shows the changer above the frame, releasing the whole tool, with no tool-less cup plate release.
8. Root cause and document control: CALC-001 section 1.1 cites E01 Rev A while E01 Rev B was submitted, contrary to URS 7.3. The calculations must be reissued on Rev B tool data throughout, including wrist load, simulation payload, reach and separation distance.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
