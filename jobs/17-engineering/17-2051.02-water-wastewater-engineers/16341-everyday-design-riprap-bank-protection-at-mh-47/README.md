# Design riprap bank protection at MH-47

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Water/Wastewater Engineers](../README.md) › everyday assignment for O\*NET task 16341

> **O\*NET task:** Analyze storm water or floodplain drainage systems to control erosion, stabilize river banks, repair channel streams, or design bridges.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design a riprap repair for an eroding creek bank near a sewer manhole, and hand over the calculations and a one-sheet permit drawing. |
|:---|:---|
| Employer (invented) | Shade Mountain Regional Authority, Middleburg, PA |
| To hand over | Excel calculation workbook and one 22 x 34 in. drawing (PDF) |
| Time a person needs from scratch | **26 hours** (three estimates: 24, 26, 26) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Frances Mendoza, P.E., Engineering Manager <fmendoza@shademtnauthority.org>  
> **Date:** Monday, October 19, 2026, 7:52 AM  
> **Subject:** 26-114 Weiser Creek at MH-47: bank design, need by Thursday
>
> Morning,
>
> The September 17 storm took the bank on Weiser Creek back to about 37 feet from MH-47. We're fixing it with riprap before winter. I need you to do the design.
>
> Two things from you:
>
> 1. **Calculation workbook (.xlsx)**, formulas live. Rock size and thickness, scour and bottom of rock, top of rock, limits, clearance to the manhole, geotextile, and quantities.
> 2. **One-sheet drawing (.pdf), 22 x 34**, number C-1, title "Weiser Creek Bank Protection at MH-47". Plan, typical section through MH-47, elevations by station, quantities and notes.
>
> Follow our Section 9 standard. It covers the method, how we measure quantities, and what goes on the sheet. Ingrid's email lists the extra items she needs on the drawing for the GP-3. Omar will order stone off your quantity table, so give him tons as well as cubic yards.
>
> Everything is in the folder:
>
> - Section 9 standard
> - Bailey's survey sections, base plan (DXF and a PDF print)
> - James Franklin's HEC-RAS report, existing conditions. He has checked it against the survey. Use it as is.
> - Marcus's field report, with the soil lab sheet behind it
> - Penns Ridge stone quote
> - Ingrid's email
>
> No cost estimate, and no proposed-conditions model run. We're only opening the section up.
>
> I need both by end of day Thursday, October 22. I'll review Friday and seal it, and Ingrid submits Monday.
>
> Frances

Files that came with it ([all of them as text](inputs-as-text.md)):

- [26-0917-BASE.dxf](inputs/26-0917-BASE.dxf) · CAD drawing (DXF), 108 KB
- [26-0917-BASE\_plan.pdf](inputs/26-0917-BASE_plan.pdf) · PDF, 44 KB
- [Field\_Report\_2026-10-02\_MH47.pdf](inputs/Field_Report_2026-10-02_MH47.pdf) · PDF, 50 KB
- [HEC-RAS\_WeiserCk\_MH47\_report.txt](inputs/HEC-RAS_WeiserCk_MH47_report.txt) · text, 18 KB
- [PennsRidge\_Quote\_Q-26-1047.pdf](inputs/PennsRidge_Quote_Q-26-1047.pdf) · PDF, 4 KB
- [Robinson\_GP-3\_sheet\_items.eml](inputs/Robinson_GP-3_sheet_items.eml) · email, 1 KB
- [SMRA\_Standards\_Sec9\_Streambank.pdf](inputs/SMRA_Standards_Sec9_Streambank.pdf) · PDF, 103 KB
- [Survey\_26-0917\_WeiserCreek\_XS.xlsx](inputs/Survey_26-0917_WeiserCreek_XS.xlsx) · Excel workbook, 14 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-114\_C-1\_Weiser\_Creek\_Bank\_Protection\_at\_MH-47.pdf](output/26-114_C-1_Weiser_Creek_Bank_Protection_at_MH-47.pdf) · PDF, 226 KB
- [26-114\_MH-47\_Bank\_Protection\_Calcs.xlsx](output/26-114_MH-47_Bank_Protection_Calcs.xlsx) · Excel workbook, 103 KB

26-114\_C-1\_Weiser\_Creek\_Bank\_Protection\_at\_MH-47.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="26-114_C-1_Weiser_Creek_Bank_Protection_at_MH-47.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Frances,
>
> The calculation workbook and drawing C-1 are done and ready for your Friday review. The design is a 30 in. blanket of R-7 at 2H:1V, and it meets Section 9 without steepening the slope.
>
> | Item | Result |
> |---|---|
> | Limits | Sta 14+45 (siltstone ledge) to 10+67, 418 ft along the toe |
> | Rock size | 15.9 in. D50 required, set by the 100-year flood at XS 1440. R-7 has an 18 in. D50. |
> | Rock at MH-47 | Bottom El 495.22 (100-year scour), top El 507.48 |
> | Clearance to MH-47 | 10.9 ft from top of slope to the outside face (10 ft required) |
> | Rock to order | **1,698 tons** (1,132 CY, including the 10 percent) |
> | Rock below ordinary high water (OHW) | 616 CY neat, **1.48 CY per foot** of bank |
> | Geotextile | Penns Ridge PRS 1000 is the only product they quoted that meets 9.8 |
>
> **Please settle before Monday**
> 1. **Permit threshold (Ingrid).** From memory, the Corps bank stabilization permit uses an average of 1 CY per foot below OHW as a limit. I had no permit text to check. We are over that figure, so she should confirm whether the GP-3 alone covers us.
> 2. **Ledge at 14+45 (Marcus).** His report says the ledge is lower at its ends, and its top there was not surveyed. I assumed it covers the full rock height, to El 507.95, and runs back behind the blanket. If it doesn't, the rock could extend to about 14+74, adding up to roughly 90 tons. Note 11 on the sheet covers this.
> 3. **18-inch sycamore at 11+20.** It stands about half a foot outside the top of slope, so I show it removed. The Coleman agreement covers clearing. Ingrid should check that the PNDI (state species review) does too.
>
> **Stone order (Omar)**
> - Penns Ridge has about 600 tons of R-7 in stock and needs two weeks for the rest.
> - To have it all by November 30, he should order by Friday, November 13.
>
> **For your review**
> - There is only 0.9 ft to spare at MH-47, so Note 12 tells the crew to hold the cut there.
> - Bottom of rock from 14+45 to 13+45 rests on rod refusals, not borings. I held the 14+40 rock elevation level to 14+45.
> - At the downstream end, I carried the cut behind the doubled rock up to existing ground.
> - I added notes 10 to 12, a free-end section and a seal space. Drawn, checked and approved are blank for you to fill in.
>
> Files are in output/:
> - 26-114_MH-47_Bank_Protection_Calcs.xlsx
> - 26-114_C-1_Weiser_Creek_Bank_Protection_at_MH-47.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Rock size, depths, manhole clearance, quantities and permit items follow the standard and agree across both files. The two small drafting slips don't mislead, because the plan and end section show the thicker end correctly.
- **Nothing** (counts). The rock size, depths, clearance and order quantities follow the standard, and the permit items are all there. The two drafting slips change no quantities, and the plan and section notes already show the thicker end correctly.
- **Nothing**. Rock size, depths, clearance, quantities and permit items follow the standard and the supplied data. The two small drafting gaps mislead nobody, because the plan, section and notes already show the thicker end correctly.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The station table says to run straight lines between stations, but the top of slope steps back about 5.6 ft where the thicker end begins, near 10+77. Staked from the table alone, that corner falls about 4 ft short. The plan shows the step correctly. *(fact or figure)*
2. In Section B-B, the dashed line for existing ground stops at the top of the bank, about 36 ft out. It should continue to the top of the new slope at 54.8 ft, as Section A-A does. Elevations and quantities are unaffected. *(layout or craft)*

The verdict: The rock size, scour depth, limits, manhole clearance and quantities all check out against the standard and survey, and the drawing carries the requested permit items. Only two small drawing slips need fixing, both at the downstream end: a table note and an unfinished ground line.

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
| What it does best | The design follows the Authority's standard correctly throughout, and live formulas carry each result through to a complete, readable drawing. | Every design choice follows the Authority's standard correctly, from rock size to scour depth, and the drawing carries everything the permit and stone order need. | The rock size, scour depth, manhole clearance and quantities all follow the Authority's standard, trace through live formulas, and match the drawing. |
| What holds it back | The station table misses the step in the top of slope near 10+77, so staking from it alone would cut that corner short. | The station table misses the step in the top of slope near the downstream end, so staking from it alone falls about 4 ft short. | The station table misses the step in the top of slope near 10+77, so staking from it alone leaves that corner about 4 ft short. |
| Why this grade | Rock size, scour depth, limits, manhole clearance and stone tonnage are all right, and every permit item is on the sheet. The two slips are small drafting points the manager could fix during Friday's review. | The rock size, depth, limits and manhole clearance are right, the workbook is live and checks itself, and the sheet is nearly ready to seal. Only two small drafting slips remain, fewer than most engineers would leave. | The design is correct, complete and ready for Friday's review, with every permit item on the sheet and useful warnings about the ledge and the manhole clearance. The two slips are small and change no quantities. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The design follows the Authority's standard, and the drawing carries everything the permit and stone order need. The unfinished ground line on one small section changes no elevation or quantity, and the typical section shows the digging clearly.
- **Nothing** (counts). The design follows the Authority's standard, and the rock size, depths and manhole clearance I checked hold up. The short dashed ground line on the small end section changes no elevation, quantity or digging limit.
- **Nothing**. The design follows the Authority's standard, and the rock size, depths and clearance I checked hold up. The short dashed line on the small end section changes no elevation, quantity or instruction. Open site questions are clearly flagged.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. On the drawing's section at the downstream end (Section B-B), the dashed existing ground line stops at the old top of bank. It should run about 19 ft further, to the new top of slope, to show the ground being dug out. Elevations and quantities are unaffected. *(layout or craft)*

The verdict: The rock size, scour depth, limits, manhole clearance and order quantities all follow the standard and check out against the source files, and open risks are clearly flagged. The only fault is an unfinished ground line on one small section of the drawing.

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
| What it does best | Every design step follows the Authority's standard correctly with live formulas, and the cover message flags the permit, ledge and stone-delivery risks before they cause trouble. | Applies the Authority's standard correctly throughout, with live traceable calculations that match the drawing, and flags the permit, ledge and stone-delivery risks early. | Rock size, scour depth, limits and quantities follow the Authority's standard correctly, with live formulas that agree with a complete, readable drawing. |
| What holds it back | The small downstream-end section stops the existing ground line short, so it does not show the full cut into the bank. | The small downstream end section stops the existing ground line short, so it does not show the full cut being dug there. | The downstream end section stops the existing ground line at the old bank top, so it does not show the full cut. |
| Why this grade | Rock size, depth, clearance and tonnage follow the required method, and the drawing carries everything the permit and stone order need. It also warns about a likely permit limit. The only confirmed slip is a harmless drafting omission. | Rock size, depth, clearance and tonnage are right, and every item requested is on one readable sheet. It also warns of a possible permit problem and an order deadline. The only slip is a short line on a minor detail. | The design is correct and complete, and ready for the manager's review. It also flags a possible permit limit, an unsurveyed ledge, a tree conflict and the stone order date. The only confirmed slip is a harmless drafting gap. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Limits: PC 14+12.03 + 62 ft = 14+74, which falls in the ledge, so rock stops at 14+45. PT 11+60 - 93 ft = 10+67. Both match.
- Rock size: recomputed the governing case, XS 1440 at the 100-year flood. Got D50 of 15.9 in., so R-7 and T = 30 in. Matches. The workbook covers all 7 sections x 5 floods inside the limits.
- HEC-RAS values typed in the workbook were compared with the report by eye. No differences seen. All survey ground shots match the model sections by code.
- Scour and bottom of rock: Dmxb 13.75 ft, bottom El 495.22 at MH-47, siltstone controls from 14+45 to 13+45. All nine stations match my own calculation.
- Top of rock, top of slope and clearance: El 507.48, El 510.09 and 10.93 ft to the outside face of MH-47. Match.
- Toe line in the workbook matches the DXF toe vertices. Length is 417.6 ft.
- Independent end-area run using straight chords between sections (416.4 ft): about 1,026 CY neat rock, 1,693 tons, 614.5 CY below OHW, 2,451 CY excavation, 218 CY backfill, 1,381 SY geotextile. Agrees with the submission within chord-versus-curve length.
- Geotextile: 36.4% passing No. 200 gives AOS 0.25 mm max and permittivity 0.2/s min. PRS 1000 is the only quoted product that is nonwoven, Class 1 and within limits.
- Drawing scales measured: plan 1 in. = 30 ft, Section A-A 1 in. = 4 ft, Section B-B 1 in. = 10 ft. Sheet is 22 x 34 in. All correct.
- Drawing tables, coordinates, seven standard notes, Ingrid's five GP-3 items and title block checked against the inputs. All present and consistent with the workbook.
- Message claims checked: sycamore about 0.5 ft outside top of slope, about 90 extra tons if the ledge is low, order by Friday, November 13, 1 CY/ft Corps threshold. All hold.
- Workbook formulas are live, with no error values, and it opens and converts cleanly.

Inspector 2:

- Limits: PC 14+12.03 + 1.0W (62 ft) = 14+74, which falls inside the ledge, so the stop at 14+45 is correct. PT 11+60 - 1.5W = 10+67. Matches.
- Rock size: checked the Section 9.4 formulas and coefficients. 15.9 in. at XS 1440, 100-yr, governs. R-7 and T = 30 in. are correct. XS 1475 (16.6 in.) would not change the class.
- All 50 HEC-RAS rows typed into the workbook (Q, water surface, velocity, hydraulic depth) compared by script with the report: no differences.
- Survey ground shots compared with the HEC-RAS geometry: all match except the OHW flags, as the workbook states.
- Scour: Dmxb = 1.8117 x 7.59 = 13.75 ft. Bottom of rock rebuilt at all seven sections, including the rod-refusal stops at PR-1 to PR-3: matches.
- Top of rock, top of slope offsets and elevations rebuilt from the survey with polygon geometry: match the station table.
- Clearance at MH-47: 71.5 - 58.15 - 2.42 = 10.9 ft, the closest point. Slope stays at 2H:1V.
- Quantities rebuilt independently by average end areas: rock about 1,026-1,029 CY neat, OHW rock about 615-616 CY, excavation about 2,451-2,458 CY, backfill 218 CY. Small differences come only from chord versus DXF toe length. Tons, geotextile, coir mat and stakes check.
- Geotextile: 36.4 % passing No. 200 needs AOS 0.25 max and permittivity 0.2 min. PRS 1000 is the only quoted product that qualifies.
- Workbook recalculated in LibreOffice: no cell values changed and no error cells. Formulas are live.
- Drawing: 22 x 34 sheet. Plan and section scales measured correct. Standard notes 1-7, all five of Ingrid's items and all Section 9.11 items are present. No unreadable or overlapping text that matters.
- Message: figures agree with the files. The 90-ton extension estimate, November 13 order date and sycamore offset (0.5 ft outside the slope) all check.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Limits: Sta 14+45 (tied to the siltstone ledge, which falls short of the 1.0 W point at 14+74) down to Sta 10+67 (PT 11+60 less 1.5 x 62.0 ft). 378 ft on the creek centerline, about 418 ft along the existing toe of bank, which is the length to use for quantities.
   - The work **agrees**
2. Rock size: W = 62.0 ft, Rc/W = 3.06. XS 1440 at the 100-year governs (V = 8.62 ft/s, y = 7.87 ft, Vdes = 12.8 ft/s, Cv = 1.186, K1 = 0.871, Sg = 2.69). D30 about 1.11 ft, required D50 about 15.9 in. Class R-7 (D50 18 in.); R-6 at 12 in. is too small. T = 2.5 ft (D100 30 in. exceeds 1.5 D50 = 27 in.).
   - The work **agrees**
3. Scour: Dmnc = 7.59 ft at XS 1475, 100-year; W/Dmnc = 8.2 so 20 is used; ratio 1.812; Dmxb = 13.7 ft. The 100-year gives the lowest scour elevation at every section, and it is lower than 3 ft below thalweg everywhere.
   - The work **agrees**
4. Bottom of rock: siltstone controls at XS 1440 (498.7), 1400 (497.6) and 1345 (496.2). Scour controls at XS 1286 (495.2), 1225 (495.1), 1160 (495.0) and 1080 (494.9).
   - The work **agrees**
5. Top of rock = 10-year water surface + 1.0 ft, below top of bank at every section: 507.9, 507.8, 507.6, 507.5, 507.3, 507.1 and 507.0 from XS 1440 down to XS 1080.
   - The work **agrees**
6. Setback at MH-47: the 2H:1V graded slope meets existing ground about 58.1 ft right of centerline. Outside face of the manhole is at 69.1 ft. Clearance is about 10.9 ft, over the 10 ft minimum, so 2H:1V holds. The pipe is farther away everywhere else.
   - The work **agrees**
7. Rock: about 1,003 CY neat plus about 25 CY end thickening at the free downstream end = 1,028 CY; with 10 percent, about 1,130 CY or 1,700 tons at 1.50 tons/CY. Below OHW about 600 CY neat (616 with end thickening), about 1.45 CY per ft of bank.
   - The work **agrees**
8. Geotextile: bank soil is 36.4 percent passing No. 200, so AOS max 0.25 mm and permittivity min 0.2; PRS 1000 is the only stocked nonwoven in Class 1 that qualifies. About 1,385 SY with 15 percent. Other quantities: excavation about 2,450 CY, native backfill about 220 CY (about 250 if the bed is taken as flat at toe elevation), coir mat about 260 SY, about 260 live stakes.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
