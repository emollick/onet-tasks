# Lay out the TK-3 tank shell plates

[All jobs](../../../README.md) › [Construction](../../README.md) › [Boilermakers](../README.md) › everyday assignment for O\*NET task 11446

> **O\*NET task:** Study blueprints to determine locations, relationships, or dimensions of parts.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a tank's engineering drawings into a flat shell layout showing plate sizes, seam positions, and the location of every opening and welded attachment. |
|:---|:---|
| Employer (invented) | Tatnuck Industrial Contractors, Worcester, MA |
| To hand over | Shell layout drawing (PDF) and full-size DXF |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; GPT-6.1 Terra: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Leticia Maldonado, Plant Engineer, Bell Hill Linen Service  
> **To:** Jesse Pierce, Fabrication Shop <jpierce@tatnuckindustrial.com>  
> **Cc:** Homer Sullivan <hsullivan@tatnuckindustrial.com>  
> **Date:** Tuesday, June 9, 2026, 11:52 AM  
> **Subject:** TK-3 hot water tank, need the shell layout by Friday
>
> Jesse,
>
> Quick one, I have about five minutes before my next meeting.
>
> Homer says you are doing the shell layout for our new reclaimed hot water tank, TK-3 (your job 26-118). Nobody cuts plate until we have looked at it. Andrew Jenkins, who inspects for us, is in Monday morning the 15th and I want it in front of him then. So please get it to me by end of day Friday.
>
> What I need:
>
> - The shell layout drawing as a PDF, all three courses, with every opening and everything that welds to the shell located on it. Put the schedule on the drawing so Andrew can check it line by line.
> - The same layout as a DXF, full size in inches. Layla Brown, who does our piping, is going to lay her supports over it.
>
> Build from Rev 2 of Lake Avenue's drawings plus their RFI answer, which adds a second temperature tap (T2). Nothing else has changed since.
>
> You pick where the long seams go, within the drawing notes. Andrew will ask about those first, so show him the clearances.
>
> Homer added your plate list and your shop's layout practice to the folder so it is all in one place. He says to do it the way the practice sheet says.
>
> Attached:
>
> - LAE-2608-M-501_R2.pdf (3 sheets)
> - RFI-003_Response.pdf
> - SP-07_Shell_Layout_Rev4.docx
> - Reserved_Plate_2026-06-08.xlsx
>
> Have to run. Thanks.
>
> Leticia

Files that came with it ([all of them as text](inputs-as-text.md)):

- [LAE-2608-M-501\_R2.pdf](inputs/LAE-2608-M-501_R2.pdf) · PDF, 35 KB
- [RFI-003\_Response.pdf](inputs/RFI-003_Response.pdf) · PDF, 3 KB
- [Reserved\_Plate\_2026-06-08.xlsx](inputs/Reserved_Plate_2026-06-08.xlsx) · Excel workbook, 7 KB
- [SP-07\_Shell\_Layout\_Rev4.docx](inputs/SP-07_Shell_Layout_Rev4.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-118-L1\_TK-3\_Shell\_Layout.dxf](output/26-118-L1_TK-3_Shell_Layout.dxf) · CAD drawing (DXF), 121 KB
- [26-118-L1\_TK-3\_Shell\_Layout.pdf](output/26-118-L1_TK-3_Shell_Layout.pdf) · PDF, 68 KB

26-118-L1\_TK-3\_Shell\_Layout.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="26-118-L1_TK-3_Shell_Layout.dxf, page 1" width="300"></a>

26-118-L1\_TK-3\_Shell\_Layout.pdf (the first 2 of 5 pages):

<a href="preview/2.webp"><img src="preview/2.webp" alt="26-118-L1_TK-3_Shell_Layout.pdf, page 1" width="420"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="26-118-L1_TK-3_Shell_Layout.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Leticia,
>
> The TK-3 shell layout, drawing 26-118-L1, is done: a five-sheet 11 x 17 PDF and a full-size DXF in inches. It's built from Lake Avenue's Rev 2 plus the RFI-003 answer, so T2 is on it. No plate gets cut until you and Andrew have looked at it.
>
> **Long seams, for Andrew (sheet 1)**
>
> | Course | Seam at | Nearest item on each side (4" min.) | Stagger to next course (24" min.) |
> |---|---|---|---|
> | 1 | 20° | LEG-1 pad 9 3/4", N7 hole 10 13/16" | 107 3/16" to Course 2 |
> | 2 | 190° | LG-2B and LG-3A holes 30 13/16", LC-2B and LC-3B pads 33 1/16" | 69 3/8" to Course 3 |
> | 3 | 80° | LC-4A pad 14 1/8", N1 pad 15 1/8" | – |
>
> Sheets 2 to 4 are the three plates. Sheet 5 has the schedule: 18 openings and 17 attachments, with a blank check column for Andrew. It also has the N1 hillside outline and its offset table. V1 and D1 are in the heads, so they aren't on this layout.
>
> **For Layla**
> - The view is the outside of the shell, so angles increase from right to left.
> - Each course starts at its own long seam, so 0° does not line up from course to course.
> - The courses are spread apart in the file. The conversion back to tank elevation is in the notes there.
> - Distances around the shell are at mid-wall. Multiply by 1.0035 for a tape on the outside, about 3/8" more at 180°.
>
> **For Homer**
> - **Manway M1:** our practice sheet says to draw it round at 24 1/8", and I did. If it's burned to that mark after rolling, it comes out about 23 3/4" across and the 24" neck won't go in. The true shape is 24 1/2" around by 24 1/8" high. A drawing note says to trace the neck on the rolled shell before burning. Please confirm you're good with that.
> - **Checked-by box:** it's blank for you to sign. Please do that before Andrew sees the drawing Monday.
>
> I set the ladder clip pads where the clips meet the outside of the shell, 9" square off the ladder centerline. That puts them at 105.62° and 134.38°.
>
> Jesse
>
> Files are in output/:
> - 26-118-L1_TK-3_Shell_Layout.pdf
> - 26-118-L1_TK-3_Shell_Layout.dxf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every opening and attachment is there and sits where the engineer's drawings put it, in both files. Seam clearances are well above the minimums. The one slip, 1/16 inch on a squaring check, changes nothing.
- **Nothing** (counts). Every opening and attachment matches the engineer's drawings and the added temperature tap. Seam clearances are shown and meet the rules, and the full-size file agrees. The 1/16" slip in one diagonal changes nothing.
- **Nothing**. Every opening and attachment is in the right place on the drawing and the full-size file, and seam clearances are met and shown. The one slip, 1/16 inch on a corner check, changes nothing anyone does.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The plate table on sheet 1 gives the corner-to-corner check for the 60" x 227" top plate as 234 3/4". For that cut size it is 234 13/16". The 1/16" gap does no harm, because the plate is squared by matching its two diagonals. *(fact or figure)*

The verdict: The layout places every opening and attachment correctly, shows that the long seams meet the required clearances, and has a full-size CAD file that matches the drawing. The only error is a harmless 1/16\" slip in one plate's diagonal.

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
| What it does best | Every opening and attachment is correctly located, including the tricky angled N1 inlet, and the long seam clearances are shown plainly on the first sheet. | Every opening and attachment is correctly placed, and the first sheet shows the inspector each long seam with its measured clearances. | Every opening and attachment is located correctly, including the awkward off-center inlet, with seam clearances shown up front for the inspector. |
| What holds it back | One plate diagonal is printed 1/16 inch short, and the five sheets make the inspector flip between the plate views and the schedule. | One plate diagonal is listed 1/16" short, a small slip in a table the inspector will check line by line. | One diagonal squaring check is off by 1/16 inch, and the information is spread over five sheets, so readers must flip between plates and schedule. |
| Why this grade | The inspector can check all 35 items line by line and see generous seam clearances at once. The positions I checked are right, the full-size file matches, and it warns of a manway fit problem many would miss. | All 35 items are located correctly, seams clear everything by a wide margin, and the full-size file matches the drawing. It also warns that the manway hole would burn too small. The only slip is a harmless 1/16". | All 35 items are placed correctly, the seams clear everything comfortably, and the shop's practice sheet is followed closely. It also warns that the manway hole marked round will come out too small. The only slip is harmless. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every opening and attachment is on the drawing and the positions I checked match the engineer's drawings. Seam clearances are shown, the piping file is full size, and the manway fit problem is flagged. It can go to the inspector.
- **Nothing** (counts). Every opening and attachment is on the drawing in the right place, the seams clear everything comfortably, and the full-size file matches. The inspector and the piping designer can work from it as it stands.
- **Nothing**. Every opening and attachment matches the engineer's drawings and the added temperature tap. Seam clearances are shown and pass, spot-checked figures are right, and the full-size file agrees. The blank checker's box is normal shop sign-off.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The layout places all 35 shell items correctly, keeps the long seams well inside the required clearances, and has a full-size CAD file that matches the drawing. It also warns that the manway hole needs tracing before burning. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | Every opening and attachment is correctly located, with the long seam clearances shown up front so the inspector can check them line by line. | Every opening and attachment is correctly located on three plates, with seam clearances laid out first for the inspector. | Every opening and attachment is correctly located, including the offset hillside nozzle, and seam clearances are laid out plainly for the inspector. |
| What holds it back | The manway is still drawn round at a size that will not fit if burned as marked, so the shop must rely on a note. | The manway is still drawn round, so the shop must rely on a note to avoid burning a hole too narrow. | The manway is still drawn as a round mark that would burn too small, relying on a note, and shop-internal matters are raised in the customer's message. |
| Why this grade | Positions I checked agree with the engineer's drawings, the added temperature tap is included, and the difficult angled inlet is worked out correctly. It also warns of a manway fit problem that many shops would find only after cutting. | The positions, seam clearances and angled-inlet shape I checked against the source drawings agree. It follows the shop's practice sheet, includes the added tap, and warns about a manway fit problem many would miss. | The positions I recalculated were right, all 35 items are listed for checking, and the seams clear the limits comfortably. It also warns that the manway mark would burn too small, which many experienced layout hands would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated angle, arc from 0°, station and height for all 35 items from LAE Rev 2 and RFI-003: every schedule value matches to 1/16".
- Checked stretchout (226.98"), degree-line stations, plate diagonals, plate tags, heat numbers, stock sizes and head tape readings against the stock list and SP-07: all agree.
- Checked all hole sizes (neck O.D. + 1/8", coupling O.D. + 1/16") and all pad and plate sizes against the LAE schedules: correct.
- Recalculated the long seam clearances and staggers for 20°, 190° and 80°: the nearest items and figures are right, and all meet the 4" and 24" minimums.
- Worked out the N1 hillside position (acos 26/36.25 = 44.17°), developed outline, 30° offset table, pad edges and the long side toward 0°: correct. The around-the-shell offsets are intersected at the O.D. and laid out at the mean circumference.
- Worked out the ladder clip angles from 9" square offsets on the shell O.D.: 105.62° and 134.38°, with the A and B sides correct.
- Checked the M1 warning: a round 24 1/8" flat mark gives about a 23 3/4" chord after rolling, and the true development is about 24 1/2" at the mean. Both statements are right.
- Checked view direction: in the outside view, angles increase from right to left on all courses and on the seam map.
- Read every DXF entity: full size, units in inches, separate layers, positions and sizes match the PDF, elevation conversions are correct, and the audit is clean.
- Looked at all five PDF pages and the DXF image: 11 x 17 sheets, stated scales measure correctly, text is readable, title blocks are complete, and checked-by is left blank as SP-07 requires.
- Checked the message's figures and claims against the files: 18 openings plus 17 attachments, the 1.0035 factor, the seam table and the T2 inclusion are all true.

Inspector 2:

- Stretchout: pi x 72.25 = 226.98 in, 0.6305 in per degree, O.D. factor 1.0035. All match the drawing and the message.
- Recalculated arc, station and height for all 35 schedule items from Rev 2 and RFI-003. All match to the nearest 1/16 in.
- Compared marks, sizes, orientations, elevations and pads with the LAE nozzle and attachment schedules. All 18 openings and 17 attachments are present, including T2, and V1 and D1 are correctly left out.
- Hole sizes (neck O.D. + 1/8 in, coupling O.D. + 1/16 in) are all correct.
- View direction: outside face with angles increasing right to left is correct for clockwise looking down.
- Long seams at 20, 190 and 80 degrees: all six clearances and all three stagger figures recalculated and correct. The 4 in and 24 in minimums are met.
- N1 hillside: 44.17 degrees, the 12-point offset table, hole extents 5 1/4 / 4 9/16 in and pad extents 8 1/8 / 7 7/16 in all recalculated and correct. The neck angle direction is right.
- Ladder clips: 9 in square off 120 degrees at the shell O.D. gives 105.62 and 134.38 degrees. Correct.
- M1 warning: 24 1/8 in hole develops to 24.51 in around, and a round mark burned as drawn comes out about 23.76 in across. The note and message are right.
- Plate tags, heats, stock sizes and head tape readings match the reserved plate list, and the plates are big enough for the cut sizes.
- Plate diagonals: 243 7/16 in is correct. 234 3/4 in is correct for the 226.98 in true length (a full 227 in would give 234 13/16 in).
- DXF read entity by entity: inch units, full size, separate layers, every centre, diameter and pad outline correct, and the elevation conversions correct.
- PDF: five 11 x 17 sheets. Plotted scales and item positions measured on the page images agree with the stated figures, and no unreadable or overlapping text was found.
- SP-07 checklist: seam angles at both plate ends, quadrant lines, title block, blank checked-by box, burn-after-rolling note and schedule columns are all present.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. Both files carry all 18 openings and 17 attachments with stations, angles, sizes and seam clearances that reproduce exactly from Rev 2, RFI-003 and the shop practice; the manway cut and check signature are already flagged in the note.
- **GPT-6.1 Terra (OpenAI): nothing**. The PDF and full-size DXF provide the requested layout for customer review, including the schedule, seam clearances and T2. The manway concern is clearly flagged before cutting.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Plate length for every course is 227" (226.98"): pi x mean diameter 72.25" (72" ID + 1/4" wall), no root gap deduction. One degree = 0.6305" of arc.
   - The work **agrees**
2. Cut sizes: C1 88" x 227", C2 88" x 227", C3 60" x 227". Girth seams are at 2", 90", 178" and 238" above B.T.L.; shell plate totals 236" because each head has a 2" straight flange. Plates P-2331 (heat E23118), P-2332 (E23118), P-2333 (E23096). Heads tape 227 3/4 and 227 13/16 against 227.77 nominal, so lay out to nominal.
   - The work **agrees**
3. Height on plate = elevation minus the course bottom (2, 90, 178). Examples: M1 34", N2 16", N6 and LT-1 13", LG-2A 82" (C1); N4 30", T2 60" (C2, from the RFI); N1 32", N3 14", N5 47", LG-3B 8" (C3). Leg pads run 4" to 24", centre 14". V1 and D1 are in the heads and are not on the layout.
   - The work **agrees**
4. Outside view, top up: degrees increase from right to left. Station from left edge = (seam angle minus item angle, plus 360 if negative) x 0.6305". Arcs from 0 degrees: 45 = 28 3/8, 70 = 44 1/8, 90 = 56 3/4, 135 = 85 1/8, 180 = 113 1/2, 195 = 122 15/16, 225 = 141 7/8, 240 = 151 5/16, 270 = 170 1/4, 300 = 189 1/8, 315 = 198 5/8, 330 = 208 1/16.
   - The work **agrees**
5. N1 hillside: centreline meets the shell OD at 44.17 degrees (90 - asin(26/36.25)), arc 27 7/8" from 0. Developed hole for 6 3/4" diameter is 9.78" wide x 6.75" high, from 35.87 to 51.38 degrees: 5 1/4" from centre on the 0-degree side and 4 9/16" on the 90-degree side.
   - The work **agrees**
6. Ladder clips are 9" either side of 120 degrees, asin(9/36.25) = 14.38 degrees: A at 105.62 degrees (arc 66 5/8"), B at 134.38 degrees (arc 84 3/4"). Heights: 58" in C1, 24" and 78" in C2, 44" in C3.
   - The work **agrees**
7. Hole sizes: M1 24 1/8, N2 8 3/4, N1 and N5 6 3/4, N3/N4/N6 4 5/8, N7 3 5/8, LT-1 2 1/2, 1" couplings 1 13/16, 3/4" couplings 1 7/16.
   - The work **agrees**
8. Long seams must be 4" clear of every edge and at least 24" (38.07 degrees) from the adjacent course's seam. Allowed seam angles, approx.: C1 9.3-29.1, 60.9-61.6, 78.4-79.9, 115.2-119.1, 247.5-252.5, 287.5-292.2, 341.2-350.7. C2 341.2 through 0 to 79.9, 115.2-124.8, 143.9-232.5, 247.5-292.2, 307.8-318.8. C3 12.7-24.7, 62.5-96.1, 115.2-124.8, 143.9-167.3, 192.7-232.5, 247.5-262.2, 277.8-289.9, 310.1-314.9, 345.1-347.3. One good set: C1 20, C2 200, C3 80, with nearest clearances 9.8", 24.5" and 14.2".
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
