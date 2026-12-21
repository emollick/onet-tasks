# Write the Tolliver Creek seepage report

[All jobs](../../../README.md) › [Science](../../README.md) › [Hydrologists](../README.md) › everyday assignment for O\*NET task 24022

> **O\*NET task:** Prepare reports or presentations describing research results, using illustrations, maps, appendices, and other information.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write an illustrated report, with maps and appendices, showing landowners and a reviewing engineer where an Ozark creek gains and loses water in two seasons. |
|:---|:---|
| Employer (invented) | Red Fork Hydrometrics LLC, Tulsa, OK |
| To hand over | Illustrated technical report with maps and appendices (Word and PDF) |
| Time a person needs from scratch | **40 hours** (three estimates: 36, 40, 40) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Virginia Wagner  
> **From:** Abigail Thibodeaux  
> **Date:** Monday, January 12, 2026  
> **Re:** Tolliver Creek seepage report (25-014)
>
> Virginia,
>
> I'm between two calls, so this is quick. Tolliver Creek is yours to write. Both runs are done, Randy has approved the gage record, and nobody has started the report.
>
> I need the full report, RFH 2026-01, for the Tolliver Creek Watershed Alliance. Word file, plus a PDF of the same thing that I can send. On my desk by Wednesday the 21st. It goes to Jonathan Cox on the 23rd, for their February 5 meeting.
>
> Everything is in the folder:
>
> - Work plan. Section 5 is how we agreed to do the math and section 6 is what goes in the report. Stick to both.
> - Measurement workbook, both runs, with the site list and pump readings
> - TC-8 gage record for both run periods
> - Map layers (GeoJSON, NAD83). Site points are in the workbook, not in the layers.
> - Yuki's field notes
> - Jonathan's email. Read it before you write the summary.
>
> Two kinds of reader here. The landowners will read the summary and look at the maps, so those have to work for someone who has never heard of a seepage run. The conservation district's engineer will go straight to the tables and appendices and redo our numbers.
>
> Keep landowner names out of it, including the pump owner. No recommendations, they didn't ask for any. And be careful about Blue Hole: say what the numbers support and stop there.
>
> Put your name on it as author. I'll review it before it goes out.
>
> Thanks. Back Thursday if anything looks off.
>
> Abigail

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Cox\_email\_2026-01-08.eml](inputs/Cox_email_2026-01-08.eml) · email, 2 KB
- [TC-8\_gage\_15min\_2025.csv](inputs/TC-8_gage_15min_2025.csv) · CSV table, 92 KB
- [TC\_field\_notes\_2025.pdf](inputs/TC_field_notes_2025.pdf) · PDF, 72 KB
- [TC\_map\_layers.geojson](inputs/TC_map_layers.geojson) · map data, 25 KB
- [TC\_seepage\_measurements\_2025.xlsx](inputs/TC_seepage_measurements_2025.xlsx) · Excel workbook, 12 KB
- [TC\_work\_plan\_25-014.docx](inputs/TC_work_plan_25-014.docx) · Word document, 40 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [RFH\_2026-01\_Tolliver\_Creek\_Seepage\_Report.docx](output/RFH_2026-01_Tolliver_Creek_Seepage_Report.docx) · Word document, 1.7 MB
- [RFH\_2026-01\_Tolliver\_Creek\_Seepage\_Report.pdf](output/RFH_2026-01_Tolliver_Creek_Seepage_Report.pdf) · PDF, 1.8 MB

RFH\_2026-01\_Tolliver\_Creek\_Seepage\_Report.pdf (the first 1 of 20 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="RFH_2026-01_Tolliver_Creek_Seepage_Report.pdf, page 1" width="300"></a>

RFH\_2026-01\_Tolliver\_Creek\_Seepage\_Report.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="RFH_2026-01_Tolliver_Creek_Seepage_Report.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Abigail,
>
> RFH 2026-01 is ready for your review: 20 pages, as a Word file and a matching PDF. The computations follow section 5 of the work plan and the contents follow section 6. The one-page summary answers Jonathan's four questions using road names.
>
> **What it says**
>
> | | March | September |
> |---|---|---|
> | Loss, S 560 Rd to S 540 Rd (cfs) | 4.13 ± 0.97 | 2.34 ± 0.24 |
> | Loss, S 540 Rd to the S 520 Rd ford (cfs) | 0.50 ± 0.84, within error | 0.55 ± 0.12 |
> | Total inflow, S 520 Rd ford to S 500 Rd, including Blue Hole (cfs) | 12.5 ± 1.34 | 6.42 ± 0.36 |
>
> - **The pump:** It took 0.67 cfs, or 22 percent of the September drop between S 560 Rd and S 540 Rd. Seepage was the other 78 percent. The same reach lost water in March with no pump in the creek.
> - **Blue Hole:** The inflow there is about three times the upstream loss in March and 2.2 times in September. The report says the lost water can't account for all of it, and that we can't tell whether any of it is the same water.
> - **Summer:** The loss from S 560 Rd to S 540 Rd is smaller in cfs but a larger share of the creek, 54 percent against 25 percent.
>
> **Please check these**
> 1. **S 540 Rd to S 520 Rd:** This reach shows a loss only in September, but the March number is nearly the same. The report says March couldn't resolve a loss that small, not that the loss starts in summer.
> 2. **Shale edge:** The work plan puts the upstream edge of the exposed shale near river mile 6.5, but the map layer draws it near 6.8. I left both and said so in the text.
> 3. **Gage times:** The TC-8 record is in standard time and the field sheets are in daylight time, so I shifted the field times an hour. Flow at TC-8 varied 2.6 and 3.7 percent during the runs, so both pass the 5 percent test.
> 4. **Beyond section 5:** I added the share percentages and the combined totals for Blue Hole. Table D3 shows the formulas.
> 5. **Not checked against sources:** I took the geology and the references from the work plan. The flume equation under table B2 is the standard one, from memory. It gives 0.279 cfs against the 0.28 recorded.
>
> No landowner is named, including the pump owner. Sven and Yuki are listed as crew in Appendix B. Yuki's field notes do name two people, so please don't send those along with the report.
>
> If you edit the Word file, update the contents page before making a new PDF.
>
> Virginia
>
> Files are in output/:
> - RFH_2026-01_Tolliver_Creek_Seepage_Report.docx
> - RFH_2026-01_Tolliver_Creek_Seepage_Report.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The figures I checked match the field data, and the landowners' questions are answered plainly. Saying every visible spring was measured is slightly loose, but the tiny seeps are disclosed later and change no result.
- **Nothing** (counts). The sums match the field data, all agreed sections are there, and Jonathan's four questions get plain, careful answers. Saying every visible spring was measured slightly overstates it, but the report mentions the tiny seeps later and no result changes.
- **Nothing**. The seepage figures recompute correctly, the maps and summary answer the landowners' questions in plain words, and no landowner is named. The overstatement about measuring every spring is minor, explained later, and changes no result.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The summary and study area section say every visible side stream and spring was measured. Small seeps in the creek bank above the E 445 Rd crossing were seen on both runs but were too small to measure, as the report itself says later. *(fact or figure)*

The verdict: The report answers all four questions clearly, its figures match the field data and the agreed method, and it is careful about what Blue Hole proves. Its one slip is saying every visible inflow was measured when small bank seeps were not; no result changes.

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
| What it does best | It answers the landowners' four questions plainly on one page, using road names, while every figure can be traced and rechecked in the appendices. | It answers the landowners' four questions on one page using road names, and backs every figure with computations an engineer can redo. | A one-page summary answers the landowners' four questions by road name, with clear maps, while the appendices let an engineer recompute every figure. |
| What holds it back | The summary says every visible side stream and spring was measured, though small bank seeps were seen and left unmeasured. | The summary says every visible side stream and spring was measured, though small bank seeps were seen and not measured. | The summary says every visible spring and side stream was measured, though small bank seeps were seen and left unmeasured. |
| Why this grade | The sums follow the agreed method and hold up. The pump and Blue Hole answers stay within the evidence, the maps read easily, and everything requested is there. The only known slip is harmless wording. | The figures hold up, every section of the work plan is there, and the maps are easy to read. It is honest about what Blue Hole can and cannot prove. The only slip is one overstated phrase. | The arithmetic follows the agreed method, the pump and Blue Hole answers stop where the evidence stops, no landowner is named, and the maps work for lay readers. The only slip found is harmless. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The figures I checked match the field data and agreed method, and the summary answers the landowners' questions plainly. It overstates slightly that every spring was measured, but the report itself discloses the tiny unmeasured seeps and no result changes.
- **Nothing** (counts). The figures match the field records, the maps are clear, and all four questions get careful answers. The "every visible inflow" wording is slightly too strong, but the report itself discloses the unmeasured seeps and no result changes.
- **Nothing**. The numbers match the field data and follow the agreed method, and the summary answers the landowners' questions plainly. The overstatement about measuring every inflow changes no result, and the report itself discloses the small unmeasured seeps.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The summary and study area section say every visible side stream and spring was measured. The crew saw small bank seeps above the E 445 Rd crossing on both runs and did not measure them. It should say all inflows large enough to measure. *(fact or figure)*

The verdict: The report answers all four landowner questions clearly, its figures match the field data, and it is careful about what Blue Hole can prove. Its one slip is claiming every visible inflow was measured when small bank seeps were not; no result changes.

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
| What it does best | It answers the landowners' four questions in plain words with road names, while the appendices let an engineer redo every number. | It answers the landowners' four questions plainly on one page, while the appendices let an engineer rework every seepage and error figure. | A one-page summary answers the landowners' four questions with road names and firm numbers, while the appendices let an engineer recheck every figure. |
| What holds it back | The summary says every visible side stream and spring was measured, though small bank seeps were seen and left unmeasured. | It says every visible inflow was measured, though small bank seeps were seen and left unmeasured, as the report itself notes later. | It says every visible inflow was measured, although the crew saw small bank seeps they could not measure. |
| Why this grade | The sums are right and follow the agreed method, the maps are clear, and the Blue Hole answer stops where the evidence does. Only one harmless wording slip was found, so it could go out after light review. | The sums follow the agreed method, the maps are easy to read, and the Blue Hole answer stops where the evidence does. The cover note flags data conflicts honestly. The one overstatement is harmless and quickly fixed. | The sums follow the agreed method, the maps read easily, and the Blue Hole answer stops where the evidence stops. It names no landowners and gives no recommendations. The one overstatement takes a minute to fix. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed Qnet, uncertainty, per-mile rate and gain/lose/no-change call for all 14 reach-runs from the workbook: all match tables 1, D1 and D2
- Pump rate: 744,140 gal / 2,470 min / 448.8 = 0.6713 cfs, 22.3 ± 2.1 percent of the 3.01 cfs drop: matches
- Blue Hole totals, ratios, shares, differences and their uncertainties (tables 2, 4, D3): all reproduce
- TC-8 record with CDT to CST shift: ranges 2.6 and 3.7 percent, first-to-last change -2.2 and -3.0 percent, rain 0.65 in on Mar 4 and 0.05 in on Sep 8: match table C1
- Table C2 daily mean, low and high recomputed for all 27 days: match
- Appendix A and B tables compared with the workbook (sites, readings, ratings, remarks, totalizer): no differences found
- Map layers measured by river mile: fault 11.3, swallet 11.2, shale edge 6.8, roads at the stated sites, scale bars correct
- Figures 1 to 3, C1 and C2 viewed at high resolution: values, colours and labels agree with the tables and are readable
- Parshall flume equation at Ha 0.44 ft gives 0.279 cfs: matches
- Searched report text and Word XML for the two people named in the field notes: not present; no recommendations made
- Contents against work plan section 6 and the four questions in the client's email: all present, summary fits one page, road names used
- Word file re-rendered to 20 pages with text identical to the PDF; contents page numbers correct

Inspector 2:

- Net seepage, uncertainty, per-mile value and gain/lose call recomputed for all 14 reach-runs from the workbook using section 5 rules: all match tables 1, D1 and D2
- Pump rate from totalizer (744,140 gal / 2,470 min / 448.8 = 0.671 cfs) and 22/78 percent split: match
- Combined totals, ratios, shares and uncertainties in tables 2, 3, 4 and D3 and in the summary, including the TC-1 to TC-8 closure check: all match
- Tables A1, B1 and B2 compared with the workbook by script, with B3 checked by hand: no transcription errors
- TC-8 steady-flow check redone from the 15-minute CSV with the CDT-to-CST shift: 2.6 and 3.7 percent, matches; daily means, lows, highs and rain in table C2 match
- Wading measurement against gage (+3.9 and -0.4 percent) and the 3-inch flume equation (0.279 cfs): match
- Map layers measured: fault crosses at RM 11.27, swallet at RM 11.17, shale edge at RM 6.78, scale bars correct; text and figure 1 agree
- All 20 PDF pages viewed: figures 1, 2, 3, C1 and C2 are readable and their labels match the tables
- Word file converts to 20 pages, its text matches the PDF, and contents page numbers are right
- Landowner and pump-owner names searched for in the Word document text: none found; no recommendations in the report; summary fits one page and uses road names
- Section 6 contents list checked: every required item is present
- References checked against the work plan: match

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Reach seepage, March 2025 run (cfs, net ± uncertainty; Qdown − Qup − inflows + withdrawals, RSS of rating percentages): TC-1–2 +0.38 ±0.55; TC-2–3 +1.65 ±0.84 (gaining); TC-3–4 +0.50 ±1.00; TC-4–5 −4.13 ±0.97 (losing); TC-5–6 −0.50 ±0.84; TC-6–7 +2.88 ±1.54 (gaining); TC-7–8 +0.49 ±1.83. Others are within measurement error. TC-5 is the mean of 12.3 and 11.9 = 12.1.
   - The work **agrees**
2. Reach seepage, September 2025 run (cfs): TC-1–2 +0.06 ±0.18; TC-2–3 +0.63 ±0.27 (gaining); TC-3–4 +0.08 ±0.30; TC-4–5 −2.34 ±0.24 (losing); TC-5–6 −0.55 ±0.12 (losing); TC-6–7 +1.24 ±0.45 (gaining); TC-7–8 +0.16 ±0.53. TC-5 is the mean of 1.27 and 1.31 = 1.29; TC-T2 is dry = 0.
   - The work **agrees**
3. Per river mile: TC-4–5 (2.8 mi) −1.48 cfs/mi in March and −0.84 in September; TC-5–6 (2.5 mi) −0.20 and −0.22; TC-6–7 (2.6 mi) +1.11 and +0.48; TC-2–3 (2.4 mi) +0.69 and +0.26.
   - The work **agrees**
4. Pump: 744,140 gal over 2,470 min = 301 gal/min = 0.67 cfs. In September flow fell 3.01 cfs between S 560 Rd and S 540 Rd (4.30 to 1.29); the pump is about 22 percent and seepage (2.34 cfs) about 78 percent. The pump was not installed in March, when the same reach lost 4.13 cfs.
   - The work **agrees**
5. Seasonal comparison: the loss in TC-4–5 is larger in cfs in March (4.13 against 2.34) but takes a larger share of the creek in September (about 54 percent of TC-4 flow against 29 percent; about 25 percent of TC-4 plus Hulsey Branch in March). TC-5–6 is a loss beyond error only in September, so total significant loss in September is 2.89 cfs.
   - The work **agrees**
6. Between TC-6 and TC-7, Blue Hole Spring plus diffuse gain is 12.5 cfs in March (9.62 + 2.88) and 6.42 cfs in September (5.18 + 1.24), more than the upstream loss in both runs (4.13, or 4.63 with TC-5–6, and 2.89). The numbers are consistent with lost water returning, but do not prove it without tracing, and the excess means other groundwater must also contribute.
   - The work **agrees**
7. Steady flow at TC-8 (gage in CST, field times in CDT): about 26.8 to 26.2 cfs over the March run (about 2 to 3 percent) and 7.93 to 7.7 cfs in September (about 3 percent, 3.7 percent full range), within the 5 percent limit. Measured 27.3 against 26.2–26.3 gaged in March (about +4 percent) and 7.68 against about 7.7 in September (within 1 percent).
   - The work **agrees**
8. Whole-creek balance TC-1 to TC-8 closes: March 21.12 cfs = 19.85 measured inflow + 1.27 net seepage; September 6.29 = 7.68 inflow − 0.67 pump − 0.72 net seepage.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
