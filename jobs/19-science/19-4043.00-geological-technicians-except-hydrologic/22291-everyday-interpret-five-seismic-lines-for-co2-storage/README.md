# Interpret five seismic lines for CO2 storage

[All jobs](../../../README.md) › [Science](../../README.md) › [Geological Technicians, Except Hydrologic Technicians](../README.md) › everyday assignment for O\*NET task 22291

> **O\*NET task:** Evaluate and interpret seismic data with the aid of computers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Pick two horizons and the faults on five 2D seismic lines, tie old lines to new, convert to depth, and report values at a proposed injection well. |
|:---|:---|
| Employer (invented) | Castellane Industrial Gases, Inc., Subsurface Group, New Orleans, LA |
| To hand over | Excel workbook of picks and PDF of five interpreted seismic sections |
| Time a person needs from scratch | **20 hours** (three estimates: 20, 20, 20) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Clyde Allen <clyde.allen@castellanegases.com>  
> **To:** Isabella Murray <isabella.murray@castellanegases.com>  
> **Cc:** Yuki Lane <yuki.lane@castellanegases.com>  
> **Date:** Monday, January 12, 2026, 8:47 AM  
> **Subject:** Bayou Tranchant 2D lines, picks for Yuki
>
> Morning Isabella,
>
> Hope you got some king cake before the fourth floor found it. The Bayou Tranchant lines are finally all in one folder: the three 2022 dip lines and the two old '94 strike lines. Yuki is starting the storage model on Friday and needs them interpreted, so this one is yours if you're willing (you are, right?).
>
> What I need:
>
> - Top Confining Zone and Top Injection Zone picked on every CDP, all five lines, tied to the CT-1 well
> - The faults that cut either one, with throws at both horizons on each dip line. Yuki especially wants to know which faults get through the confining zone and which don't.
> - The '94 lines tied to the 2022 lines. Nobody ever did this. Hold the 2022 lines where they are and give each old line one bulk shift, no phase games. Show me the mis-ties before and after.
> - Everything in depth as well as time. Use the CT-1 checkshot everywhere, it's the only velocity we have.
>
> Oh, and Janet Andrews in drilling is after numbers for CI-1, the proposed injector on line 105. Depth to both tops, thickness of the confining zone, and how far the well sits from the nearest fault at Top Injection. Put that in the workbook too and I'll pass it along.
>
> Please send back one Excel workbook with the picks, faults, mis-ties and CI-1, and one PDF with the five interpreted sections, a page per line. Brenda's standards sheet has the column layout and colors, and Henry's base map is stapled on the back of it. The CT-1 logs are in there too if you want to run a synthetic. Byte locations are in the SEG-Y headers, and the old lines are different from the new ones, naturally.
>
> Thursday afternoon would be great. I'm at the dentist Wednesday, so don't expect sense from me that day.
>
> Thanks a million,  
> Clyde

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BT22-101.sgy](inputs/BT22-101.sgy) · SGY file, 329 KB
- [BT22-103.sgy](inputs/BT22-103.sgy) · SGY file, 329 KB
- [BT22-105.sgy](inputs/BT22-105.sgy) · SGY file, 329 KB
- [CT-1\_checkshot\_tops.xlsx](inputs/CT-1_checkshot_tops.xlsx) · Excel workbook, 8 KB
- [CT-1\_composite.las](inputs/CT-1_composite.las) · LAS file, 600 KB
- [Interp\_standards\_and\_basemap.pdf](inputs/Interp_standards_and_basemap.pdf) · PDF, 192 KB
- [TR94-07.sgy](inputs/TR94-07.sgy) · SGY file, 200 KB
- [TR94-12.sgy](inputs/TR94-12.sgy) · SGY file, 200 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Bayou\_Tranchant\_interpretation.xlsx](output/Bayou_Tranchant_interpretation.xlsx) · Excel workbook, 85 KB
- [Bayou\_Tranchant\_interpreted\_sections.pdf](output/Bayou_Tranchant_interpreted_sections.pdf) · PDF, 8.1 MB

Bayou\_Tranchant\_interpreted\_sections.pdf (the first 4 of 5 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="Bayou_Tranchant_interpreted_sections.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Bayou_Tranchant_interpreted_sections.pdf, page 2" width="420"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="Bayou_Tranchant_interpreted_sections.pdf, page 3" width="420"></a> <a href="preview/4.webp"><img src="preview/4.webp" alt="Bayou_Tranchant_interpreted_sections.pdf, page 4" width="420"></a>

Covering note. The graders had it too.

> Clyde,
>
> The Bayou Tranchant interpretation is done: one workbook with the picks, faults, mis-ties and CI-1, and one PDF with the five sections. Two faults cut the Top Injection Zone. F1 goes right through the confining zone; F2 does not.
>
> **Faults, for Yuki**
>
> | Fault | Line | Throw at Top Confining | Throw at Top Injection |
> |---|---|---|---|
> | F1, dips south | 101 | 36.4 ms / 147 ft | 37.4 ms / 172 ft |
> | F1 | 103 | 42.6 ms / 173 ft | 46.3 ms / 207 ft |
> | F1 | 105 | 46.5 ms / 189 ft | 50.7 ms / 226 ft |
> | F2, dips north | 101 | not seen | not seen |
> | F2 | 103 | 0 | 11.3 ms / 47 ft |
> | F2 | 105 | 0 | 16.6 ms / 76 ft |
>
> - **F1:** I could follow it up to 500–600 ms, roughly 1,600–1,900 ft.
> - **F2:** It dies out somewhere inside the confining zone. The shale has no reflector to show where, so Yuki shouldn't assume a thickness of unfaulted shale above it.
> - **'94 lines:** Neither fault cuts either horizon on these lines.
>
> **Ties**
> - **CT-1:** Both tops tie within 1 ft, and the synthetic matches line 103 well (0.91 correlation).
> - **'94 lines:** TR94-07 moves −14.3 ms and TR94-12 moves −21.2 ms. Mis-ties were 13–22 ms before and are 1.2 ms or less after, against Brenda's 4 ms limit.
>
> **CI-1, for Janet**
> - **Top Confining Zone:** 5,273 ft TVDSS
> - **Top Injection Zone:** 5,643 ft TVDSS
> - **Confining zone thickness:** 370 ft
> - **Nearest fault at Top Injection:** F2, about 1,130 ft south of the well
> - **F2 gets closer with depth:** It is about 420 ft away at the estimated base of the injection zone. The well would meet it near 7,640 ft TVDSS, so planned TD matters.
> - **Measured depths:** She will need to add the rig KB; none was given.
>
> **Before you pass it on**
> - Picks and throws are good to about 2 ms, or 10 ft. Depths away from CT-1 also carry whatever velocity change there is, which we can't measure; CI-1 is 4,400 ft from CT-1.
> - Some picks are blank where the event is lost at a fault. Weak ones are flagged in the Comment column, mostly on TR94-12. The noisy strip there at CDP 301–310 is not a fault.
> - I added a Notes sheet to Brenda's layout for methods and limits.
> - The title blocks show Isabella as interpreter and Thursday, 15 January 2026 as the date. Change either if that's wrong.
>
> Files are in output/:
> - Bayou_Tranchant_interpretation.xlsx
> - Bayou_Tranchant_interpreted_sections.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every requested item is there and follows the company standard. Checked against the raw seismic files, the picks sit on the right events, depths match the well survey, and the old lines tie within about 1 millisecond.
- **Nothing** (counts). Everything requested is there. The picks match the seismic files on all five lines, depths follow the well survey, the old lines tie within about 1 ms, and the fault and injector numbers hold together.
- **Nothing**. Everything requested is there. Checked against the raw survey files, the picks, depths, old-line ties and proposed well figures hold up. Faults are clearly separated by whether they break the confining layer, and uncertain spots are flagged.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The picks, depths, fault throws, line ties and proposed-well numbers all hold up against the seismic and well files. It shows clearly which fault cuts through the confining zone, flags weak picks honestly, and has no mistakes that could be shown.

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
| What it does best | It clearly settles which fault breaks the confining zone and which does not, with throws, cutoffs and honest limits on each. | It clearly separates the fault that breaks the confining zone from the one that does not, backed by tight well and line ties. | All five lines are picked, tied and depth-converted, with a clear, honest answer on which fault breaches the confining zone. |
| What holds it back | Key findings sit in dense Notes and Comment cells, with no short summary up front for Clyde or Yuki. | Key findings sit in dense comment and note cells, with no short summary up front for Yuki or the drilling team. | Key findings sit in dense Notes and Comment cells, with no short summary up front for Clyde or Yuki. |
| Why this grade | Everything requested is there and follows the company standard. Old lines tie within about 1.5 ms against a 4 ms limit, the well tie is checked, and the injector numbers carry useful warnings most people would omit. | Everything asked for is there, follows the company standard and checks out. It also warns that the nearer fault closes in on the proposed well with depth, which many experienced people would not have added. | Everything requested is there in the company's required layout, and the picks match the well within a foot or so. It also warns that the second fault steepens toward the proposed injector, which many would miss. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Everything requested is there, follows the company standards and matches the test well. The few blank picks beside faults are labelled, and filling them would not change the fault sizes, depths or well figures.
- **Nothing** (counts). Everything requested is there and consistent: picks, faults, line ties, depths and proposed-well numbers. The few blank positions beside faults are labelled, and filling them would not change the fault sizes, the model or the well figures.
- **Nothing**. Everything requested is there, and the picks match the seismic data on all five lines. The few blank points beside faults are labelled and change no throw, depth or well number, so the storage model can start.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. At a few trace positions beside the faults, such as 1190 on line 101 and 1173 on line 105, Top Injection is left blank as "lost". A readable peak is there, outside the fault gap, and should have been picked and flagged low confidence. *(missing)*

The verdict: The work is sound and ready to use: the well tie, fault throws, old-line shifts, depths and CI-1 figures all check out against the seismic and well data. Its only fault is a handful of openly noted blank picks beside the faults that could have been filled.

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
| What it does best | It correctly separates the fault that breaches the confining zone from the one that doesn't, with throws, ties and injector depths ready to use. | It shows clearly which fault breaks the confining zone, with throws at both horizons, and warns that the well would meet F2 if drilled deeper. | It shows clearly which fault breaks the confining zone, and backs this with throws, well ties, small residual mis-ties and honest limits. |
| What holds it back | A few readable Top Injection picks beside the faults are left blank as lost instead of being picked and flagged low confidence. | A few Top Injection picks right beside the faults are left blank although a readable event is there. | A few readable Top Injection picks beside the faults were left blank instead of being picked and flagged low confidence. |
| Why this grade | Everything asked for is there, follows the company standard and checks out. It also warns drilling that the second fault nears the well with depth. The only flaw is a few blank picks that change nothing. | Everything asked for is there, follows the company standards sheet and ties to the well within a foot. It adds useful warnings for the modeller and the driller. The only fault found is a few blank picks beside faults. | Everything asked for is there, follows the company standard and can be used at once. It also warns that the second fault nears the proposed well with depth. Only a handful of picks beside faults are missing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read all five SEG-Y files using the byte locations in their headers: every CDP is present (248 x 3 and 150 x 2), and workbook X/Y match the trace headers.
- Re-picked TCZ (trough) and TIZ (peak) by spline at every CDP: picks agree to about 0.04 ms, polarity is right throughout, and there are no cycle skips across the faults.
- Recalculated every horizon and fault depth from the CT-1 checkshot, with 9,225 ft/s below the last level: all agree within rounding.
- Recalculated all six line intersections and mis-ties: CDPs, X/Y and times match. Shifts of -14.3 and -21.2 ms are the means, and the largest residual is 1.2 ms.
- Cross-correlated the old lines with the new at the intersections: 14.5-15.0 ms and 20.5-21.5 ms, as stated in the workbook.
- Built a synthetic from the CT-1 logs: 0.91 correlation with BT22-103 and about 1 ms lag, which supports the stated tie.
- Re-fitted the horizon cutoffs at F1 and F2: throws agree within the stated 2 ms or so, and the ft conversions are right.
- Independent correlation across the faults: F1 offsets TCZ and TIZ on all three dip lines. F2 offsets TIZ but not TCZ on 103 and 105, and there is no F2 step on 101.
- Located the trace breaks every 100 ms from 800 to 2,100 ms: F1 and F2 fault picks fall within about 1-2 CDPs of them.
- Checked CI-1: CDP 1116.6, 5,273 ft and 5,643 ft, 370 ft thick, about 1,130 ft to F2 at TIZ, about 420 ft at the base, and meets F2 near 7,640 ft. All confirmed.
- Checked the PDF: five 11 x 17 landscape pages, 800-2,200 ms, with correct orientation, colors, intersections, CT-1 tops in time and title blocks. Labels are readable.
- Compared the message with the workbook and the standards sheet: figures, sheet names and columns agree, and everything requested is there.

Inspector 2:

- SEG-Y read: CDP, X, Y and scalars on all 1,044 traces match the Horizons sheet exactly (2022 and 1994 byte locations both right)
- Horizon picks: every filled pick sits within 0.1 ms of an interpolated trough (TCZ) or peak (TIZ) on the trace
- Depths: all horizon and fault depths recalculated from the CT-1 checkshot, with the last interval velocity below 7,250 ft; all agree to rounding
- CT-1 tie: TCZ 1450.1 ms / 5,237 ft and TIZ 1536.8 ms / 5,587 ft, within 1 ft of the tops; my synthetic gives 0.90 correlation at 0.5 ms lag against 0.91 claimed
- Mis-ties: all six intersections, CDPs, coordinates and before/after values reproduced; bulk shifts -14.3 and -21.2 ms confirmed by my trace cross-correlation; worst residual 1.2 ms
- F1 throws: cutoffs refitted on lines 101, 103 and 105; ms and ft throws agree within about 2 ms
- F2 throws: steps at TIZ of about 11 and 17 ms on 103 and 105, none at TCZ; no F2 found on line 101
- Scanned all five lines for other offsets; found no missed fault cutting either horizon
- CI-1: CDP 1116.6, 5,273 ft, 5,643 ft, 370 ft thickness, F2 at about 1,130 ft, 420 ft at base injection and 7,640 ft intersection all reproduced
- PDF: five 11 x 17 landscape pages, 800-2200 ms, correct orientation, colours, intersections, well tops and title blocks; labels legible
- Blank picks: checked the traces at each blank CDP beside the faults; some have a usable event (see mistake)

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Well tie: Top Confining Zone (TCZ) is the trough at about 1450 ms and Top Injection Zone (TIZ) the peak at about 1537 ms at CT-1, CDP 1115 on BT22-103. Checkshot gives 1449.8 and 1537.0 ms for 5,236 and 5,588 ft TVDSS (MD 5,260 and 5,612 less KB 24).
   - The work **agrees**
2. Bulk shifts: TR94-07 about -15 ms, TR94-12 about -21 ms (each within about 2 ms). Raw mis-ties (strike minus dip) are +14 to +16 ms on TR94-07 and +20 to +22 ms on TR94-12 at all three intersections; after the shift all are within about 2 ms, inside the 4 ms limit.
   - The work **agrees**
3. F1, the large fault in the north, dips south (down to the south) and cuts both horizons on all three dip lines. TCZ throw about 36, 42 and 46 ms (roughly 150, 170, 190 ft) on lines 101, 103, 105; TIZ throw about 38, 46 and 52 ms (roughly 175, 205, 230 ft). Allow about 4 ms or 20 ft. TIZ is cut near CDP 1187-1191, 1182-1186 and 1173-1177. It offsets the whole confining zone.
   - The work **agrees**
4. F2, the small fault south of CT-1, dips north (down to the north). It offsets TIZ on line 103 near CDP 1090 by about 11 ms (45-50 ft) and on line 105 near CDP 1095 by about 16 ms (70-80 ft). It is absent on line 101. TCZ is continuous above it (throw 0), so it dies out within the confining zone.
   - The work **agrees**
5. CI-1 (CDP 1117 on BT22-105): TCZ about 1459 ms, 5,274 ft TVDSS; TIZ about 1548.5 ms, 5,640 ft TVDSS; confining zone about 365-370 ft thick. Allow about 15 ft on each depth.
   - The work **agrees**
6. CI-1 is about 1,150-1,250 ft north of F2 at Top Injection, measured along line 105 (CDP 1117 to CDP 1094-1096 at 55 ft per CDP). F1 at that level is about 3,100 ft farther north of the well.
   - The work **agrees**
7. The strike lines TR94-07 and TR94-12 show both horizons unbroken from end to end, with a noisy patch on TR94-12 near CDP 300-310. TIZ there is at about 1552-1595 ms raw on both lines before the shift.
   - The work **agrees**
8. Depth range from the CT-1 checkshot, allowing about 20 ft: TCZ about 5,130 to 5,505 ft TVDSS and TIZ about 5,425 to 5,860 ft over the five lines. Shallowest values are in the F1 footwall at the north end of line 105, deepest at the south end of line 101.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
