# Analyze sewer capacity for Ellison Farm

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Environmental Engineers](../README.md) › everyday assignment for O\*NET task 1390

> **O\*NET task:** Provide environmental engineering assistance in network analysis, regulatory analysis, or planning or reviewing database development.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check whether a town's sewer pipes and pump station can carry flow from a three-phase housing development, and identify what must be upsized and when. |
|:---|:---|
| Employer (invented) | Penrose Water Operations, Inc. (national water and sewer contract operator, over 5,000 staff), Raleigh, NC office |
| To hand over | Excel calculation workbook and Word findings memo with marked-up map |
| Time a person needs from scratch | **20 hours** (three estimates: 18, 20, 22) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Olga Rivera <orivera@corbinmillnc.org>  
> **To:** Keisha Bell <keisha.bell@penrosewaterops.com>  
> **Cc:** Bradley Ramirez, PE <bradley.ramirez@penrosewaterops.com>  
> **Date:** Tuesday, February 10, 2026, 4:52 PM  
> **Subject:** Ellison Farm sewer capacity, Buckhorn Branch
>
> Hi Keisha,
>
> Hope the Raleigh office is thawed out! I finally have everything together for Ellison Farm. It's the big one off Weathers Road, three phases, all going to manhole BB-33. Harold Ward's request is attached.
>
> Could you run the downstream capacity analysis for us, BB-33 down to the Buckhorn pump station? Our Section 5 is attached and it's the one to follow. What Council will want to know is which phases we can take as things stand, what has to be fixed and which phase triggers it, and what size the new pipe needs to be. Harold's client also wants to know how much they could build before any off-site work.
>
> Oh, and Reggie's crew found two things wrong in our GIS. His email is in there. Please go with his numbers, I haven't had anyone fix the export or the map. Bonnie brought the allocation ledger up to date for me last week, and Terry's flow meter data is there too.
>
> Two things back, please:
>
> 1. The calculation workbook (Excel, with the formulas live, because Harold will check it)
> 2. The findings memo to me (Word, three pages or less, plus the map with the problem pipes marked). It goes in the Council packet, so plain English up front. Leave a place for Bradley's seal.
>
> You can skip the treatment plant, Brenda Mason is doing that side. No cost estimates yet either. For the pump station I just need to know if it's short and by how much, we'll talk about pumps later.
>
> Council meets March 3 and the packet closes on the 20th, so the 18th would be wonderful.
>
> Thank you!!  
> Olga
>
> Olga Rivera  
> Public Works Director, Town of Corbin Mill
>
> *Attachments:* Ellison_Farm_Allocation_Request.pdf, Utility_Standards_Section_5.pdf, Buckhorn_Sewer_GIS_Export.xlsx, Buckhorn_Basin_Map.pdf, Delgado_GIS_corrections.eml, Flow_Allocation_Ledger.xlsx, Flow_Monitoring_Jan2026.csv, BBPS_Station_Record_and_Drawdown.pdf

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BBPS\_Station\_Record\_and\_Drawdown.pdf](inputs/BBPS_Station_Record_and_Drawdown.pdf) · PDF, 4 KB
- [Buckhorn\_Basin\_Map.pdf](inputs/Buckhorn_Basin_Map.pdf) · PDF, 61 KB
- [Buckhorn\_Sewer\_GIS\_Export.xlsx](inputs/Buckhorn_Sewer_GIS_Export.xlsx) · Excel workbook, 19 KB
- [Delgado\_GIS\_corrections.eml](inputs/Delgado_GIS_corrections.eml) · email, 1 KB
- [Ellison\_Farm\_Allocation\_Request.pdf](inputs/Ellison_Farm_Allocation_Request.pdf) · PDF, 3 KB
- [Flow\_Allocation\_Ledger.xlsx](inputs/Flow_Allocation_Ledger.xlsx) · Excel workbook, 7 KB
- [Flow\_Monitoring\_Jan2026.csv](inputs/Flow_Monitoring_Jan2026.csv) · CSV table, 46 KB
- [Utility\_Standards\_Section\_5.pdf](inputs/Utility_Standards_Section_5.pdf) · PDF, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Ellison\_Farm\_Capacity\_Calculations.xlsx](output/Ellison_Farm_Capacity_Calculations.xlsx) · Excel workbook, 156 KB
- [Ellison\_Farm\_Capacity\_Memo.docx](output/Ellison_Farm_Capacity_Memo.docx) · Word document, 414 KB

Ellison\_Farm\_Capacity\_Memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Ellison_Farm_Capacity_Memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Ellison_Farm_Capacity_Memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Olga,
>
> I've attached the calculation workbook, with live formulas for Harold to check, and the findings memo. The memo is three pages plus the map, with a place for Bradley's seal. It isn't final until he has reviewed and sealed it, and his firm license number still needs filling in.
>
> **Which phases can you take?** Phase 1 (68 houses) works as things stand. Phases 2 and 3 need off-site work first. With today's flow plus everything Council has already approved, every pipe and the pump station pass, so under Section 5 this work is charged to the project.
>
> | What has to be fixed | Size | Triggered by |
> |---|---|---|
> | BB-16 to BB-14, 459 ft | 8-inch to 10-inch | Phase 2 |
> | BB-27 to BB-22, 1,441 ft | 8-inch to 10-inch | Phase 2 |
> | Buckhorn pump station | Short by 14 gpm (729 needed, 715 available) | Phase 3 |
>
> **How much can Harold's client build before any off-site work?** About 24,900 gpd. That is all of Phase 1 plus about 35 houses or 43 townhouses from Phase 2. I recommend writing the agreement around Phase 1 alone, because the extra room is about the size of the meters' 5 percent accuracy.
>
> **Before the packet closes, please note:**
> - **Close calls:** The pump station and the BB-27 to BB-22 run are both near their limits. If existing flow is 5 percent higher, the station comes up short during Phase 2. If it is 5 percent lower, the station passes with all three phases, and that run isn't needed until Phase 3.
> - **Reggie's corrections changed the answer:** With the old GIS numbers, three of the five pipes that go over the limit would have passed. Please get GIS fixed before anyone designs from it.
> - **Ledger:** I counted the nine active Buckhorn projects, 35,520 gpd not yet connected. I left out Old Gin Lot (expired) and Creekside Car Wash (withdrawn). If either comes back, the numbers need to be rerun.
> - **Memo date:** I dated it February 18. Change it if Bradley seals it on another day.
>
> The treatment plant and cost estimates are left out, as you asked.
>
> Keisha
>
> Files are in output/:
> - Ellison_Farm_Capacity_Calculations.xlsx
> - Ellison_Farm_Capacity_Memo.docx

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

- **Nothing**. It answers every question asked, uses the corrected field measurements and follows the Town's standard. The figures I checked hold up, the workbook formulas are live, and the memo, map and seal space are ready for the engineer.
- **Nothing** (counts). I recalculated the flows, pipe limits, pump station shortfall and buildable amount from the source files, and they match. The memo answers every question, uses the field corrections, fits the page limit and leaves room for the seal.
- **Nothing**. It answers every question asked, follows the Town's rules, uses the corrected field measurements, and its figures agree with the source files. The memo fits the page limit, includes the marked map and leaves room for the engineer's seal.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The memo correctly tells Council that Phase 1 fits, Phase 2 needs 1,900 feet of 10-inch pipe, and Phase 3 leaves the pump station 14 gallons per minute short. An independent recalculation matched, the workbook formulas are live, and no mistakes were found.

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
| What it does best | It gets every phase, pipe and pump station finding right under the Town's standard and states the answer plainly on page one. | It answers each Council question correctly on page one, backed by a fully live workbook the developer's engineer can trace pipe by pipe. | It gets every phase, pipe size and trigger right using the field corrections, and shows how close the close calls are. |
| What holds it back | The method and results page is dense for Council readers, and several close-call caveats compete for attention. | The second and third memo pages are dense with numbers for Council readers, and the seal page is left half empty. | The memo's second page is dense with technical tables for a Council reader, and some workbook formulas are long and hard to trace. |
| Why this grade | It avoids the traps in the files, uses the corrected field measurements, sizes pipe correctly and answers every question. The live workbook can be checked, the map is clear, and it warns how close the results are. | It uses the field corrections, counts only valid allocations, sizes the pipe correctly and carries it downstream as the standard requires. It also warns which results are close calls. Few professionals would deliver all that so clearly. | The answers are correct, follow the Town's rules and open in plain English. The workbook is live and checks itself. The map is clear, and the sensitivity advice goes beyond what most engineers would hand in. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the flows, pipe limits, phase triggers, pipe sizes and pump shortfall from the source files, and they match. The memo is clear and within length, and the engineer's seal space is there as requested.
- **Nothing** (counts). The flows, pipe limits, field corrections and pump figures agree with the source files and the Town's standard. Every question is answered plainly within the page limit, and the engineer's seal space is there, as requested.
- **Nothing**. It follows the Town's rules, uses the corrected pipe measurements and answers every question clearly. The figures agree with the source files. The engineer's signature and seal are the normal next step, and space is left for them.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The work correctly shows Phase 1 fits, Phase 2 triggers 1,900 feet of 10-inch pipe, and Phase 3 leaves the pump station 14 gpm short. The workbook is live and follows the Town's standard, the memo is clear, and no real mistakes were found.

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
| What it does best | It answers every Council question correctly up front, using the field corrections and Town standard, and backs the answers with a fully live, checkable workbook. | Follows the Town's standard correctly to clear phase-by-phase answers, using the field corrections and showing how firm each close call is. | Every question Council and the developer asked gets a correct, traceable answer on page one, backed by a live pipe-by-pipe workbook. |
| What holds it back | The memo's second half is dense with gpm and d/D figures for a Council packet, and small rounding differences from the workbook need explaining. | The workbook's long nested formulas are hard for an outside engineer to trace, and the memo's later pages are dense for Council readers. | The second and third memo pages are dense with technical tables and close-call caveats that a lay Council reader may struggle with. |
| Why this grade | The phases, pipe sizes, triggers and pump shortfall are all right and stated plainly. It also warns where results are too close to call and advises a safer agreement, which many professionals would leave out. | Every question is answered correctly and up front: which phases fit, what to fix, what size and when. The workbook is live and checked, the map is clear, and it adds useful warnings about close margins. | It follows the Town's rules exactly, uses the corrected field measurements, and gets phases, pipe sizes and pump shortfall right. It also warns how close the results are, which many professionals would leave out. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Independent recalculation of all 33 trunk mains (slope, full-flow capacity, flow and d/D in five cases): matches the Capacity sheet and memo tables.
- Metered peaks (202.4, 431.8, 571.3 gpm), 18 dry days, dry-weather averages and the 2.31 in storm recomputed from the CSV: all match.
- Committed flow from the ledger: nine active Buckhorn projects, 35,520 gpd; expired, withdrawn, pending and other-basin entries correctly left out.
- Ellison Farm flow by phase from Table 5-1: 16,320 / 23,040 / 16,080, total 55,440 gpd; matches.
- Reggie's corrections (8-in from BB-16 to BB-14, BB-27 inverts 248.91 and 248.81) are applied correctly; uncorrected GIS does pass three of the five failing pipes, as stated.
- Failing pipes, trigger phases, 10-in sizing at d/D 0.67, minimum slope and carry-down to BB-22: all confirmed; lengths 459 ft and 1,441 ft are right.
- Pump station: drawdown rates recomputed, firm capacity 715 gpm, build-out peak 729 gpm, short 14 gpm at Phase 3; confirmed.
- Flow before first improvement: about 24,950 gpd by direct calculation, 24,978 by Table 5-2; memo's 24,900 and 35 houses or 43 townhouses hold, and the one-lot difference is disclosed.
- The plus and minus 5 percent sensitivity statements in the memo and message: recomputed and confirmed.
- Workbook data copies compared cell by cell with the GIS, accounts, meter and ledger inputs: no differences.
- Workbook recalculated in LibreOffice, then with changed lot count and pipe size: formulas are live, results move correctly, no error values.
- Memo pages viewed: three pages plus map, seal block present, map marks the right pipes and station, nothing unreadable.
- Request and Section 5.6 contents checked: every required column, finding and deliverable is present.

Inspector 2:

- Rebuilt the whole analysis independently in Python from the GIS export, ledger, meter CSV and request. All 33 pipe flows, d/D values and limits agree with the Capacity sheet.
- Project flow by phase (16,320 / 23,040 / 16,080, total 55,440 gpd) matches Table 5-1 rates times the request counts.
- Committed flow of 35,520 gpd from nine active Buckhorn projects is right. Expired, withdrawn, closed and other-basin entries are correctly left out.
- Meter peaks (202.4 / 431.8 / 571.3 gpm), 18 dry days, dry-weather averages and the 2.31 in storm all reproduce from the CSV.
- Existing flow increments are split to the correct manholes: M-1 is BB-23 and above, M-2 is BB-12 to BB-22 with branches B and C, and M-3 is the rest.
- Delgado's corrections (two 8-in runs, BB-27 inverts 248.91 and 248.81) are applied correctly. The uncorrected GIS would have passed three of the five failing pipes, as stated.
- Phase triggers confirmed: BB-27 to BB-25 and BB-16 to BB-14 fail at Phase 2, BB-24 to BB-23 fails at Phase 3, and nothing fails with existing plus committed flow.
- Replacement sizing confirmed: 10-in gives d/D of about 0.46 to 0.55 at build-out, minimum slope is met, and the carry-down to BB-22 and the lengths 459 ft and 1,441 ft are right.
- Pump station confirmed: drawdown rates recomputed, firm capacity 715 gpm, build-out peak 729.2 gpm, short 14 gpm at Phase 3.
- Room before off-site work confirmed at about 24,950 to 24,980 gpd, controlled by BB-15 to BB-14. The 35 houses or 43 townhouses after Phase 1 hold.
- The plus and minus 5 percent statements in the memo and message all reproduce.
- Workbook formulas traced: they are live, with no error values and no hard-coded results. The GIS, meter, ledger and water-use data match the inputs exactly.
- Memo pages checked: three pages plus a map, a seal block is present, and the map marks the right pipes and station with the correct phases and a correct scale.
- Every item in the request and Section 5.6 is present. The treatment plant and costs are left out as asked.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Proposed average flow from Table 5-1: Phase 1 16,320 gpd (68 x 240); Phase 2 23,040 gpd (46 x 240 + 60 x 200); Phase 3 16,080 gpd (54 x 240 + 120 x 10 + 128 x 15). Total 55,440 gpd. Cumulative peak at 2.5: 28.3, 68.3 and 96.3 gpm.
   - The work **agrees**
2. Metered flow: existing peak hour M-1 202.4, M-2 431.8, M-3 571.3 gpm, all January 10, 2026 (2.31 in. storm, meets the 2.0 in. rule). Dry-weather averages over the 18 dry days are about 42, 106 and 155 gpm. Increments to spread by winter water use: 202.4, 229.4 and 139.5 gpm.
   - The work **agrees**
3. Committed unconnected flow in the Buckhorn basin: 35,520 gpd from nine active allocations, 61.7 gpm peak at the station. Of this 7,680 gpd enters above M-1, 12,240 between M-1 and M-2, 15,600 below M-2. Expired, withdrawn, pending, closed and other-basin entries are excluded.
   - The work **agrees**
4. Existing plus committed flow: every main passes (worst d/D about 0.68, BB-15 to BB-14) and the station passes (633 gpm against 715). Phase 1 also passes everywhere (worst d/D about 0.72, BB-15 to BB-14; station 661 gpm). There is no Town deficiency.
   - The work **agrees**
5. Phase 2 is the first phase to fail. Four 8-in mains exceed d/D 0.75: BB-27 to BB-26 (0.76), BB-26 to BB-25 (0.77), BB-16 to BB-15 (0.79), BB-15 to BB-14 (0.80). This uses the field corrections (8-in at BB-16 to BB-14; BB-27 inverts 248.91 in, 248.81 out). Phase 3 adds BB-24 to BB-23 (0.78).
   - The work **agrees**
6. Replacement: 10-in at existing grade. BB-27 to BB-22 (five runs, 1,441 ft, carried down to the existing 10-in because a larger main may not discharge into a smaller one) and BB-16 to BB-14 (two runs, 459 ft). Total 1,900 ft. d/D at full build-out is 0.46 to 0.55, below 0.67. The flattest slope is 0.286 percent, above the 0.28 percent minimum for 10-in.
   - The work **agrees**
7. Pump station firm capacity is 715 gpm (Pump 2 alone, November 2025 drawdown), not the 800 gpm nameplate. Peak flow is 701 gpm through Phase 2 (passes) and 729 gpm with Phase 3 (short by about 14 gpm).
   - The work **agrees**
8. Flow that can be accepted before the first improvement: about 25,000 gpd average (24,950), set by BB-15 to BB-14 (355.0 gpm allowable less 311.7 gpm existing and committed, divided by 2.5). That is all of Phase 1 plus about 8,600 gpd, or roughly 35 more single-family homes. With the pipes fixed, the station limits the project to about 47,250 gpd.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
