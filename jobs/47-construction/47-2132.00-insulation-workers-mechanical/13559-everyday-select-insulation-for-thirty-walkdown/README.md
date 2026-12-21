# Select insulation for thirty walkdown repairs

[All jobs](../../../README.md) › [Construction](../../README.md) › [Insulation Workers, Mechanical](../README.md) › everyday assignment for O\*NET task 13559

> **O\*NET task:** Select appropriate insulation, such as fiberglass, Styrofoam, or cork, based on the heat retaining or excluding characteristics of the material.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Choose the insulation material, thickness, vapor retarder and jacket for 30 damaged or bare pipes and vessels at a frozen food and juice plant. |
|:---|:---|
| Employer (invented) | Rio Brasada Foods, Inc., McAllen, TX |
| To hand over | Excel insulation selection schedule |
| Time a person needs from scratch | **7 hours** (three estimates: 7, 7, 9) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Keith Berry <kberry@riobrasadafoods.com>  
> **To:** Carlos Moretti <cmoretti@riobrasadafoods.com>  
> **Date:** Monday, January 12, 2026, 7:10 AM  
> **Subject:** Insulation picks for the January walkdown
>
> Carlos,
>
> Logan and Malia finished the insulation walkdown. There are 30 items, and I need you to pick the insulation for every one of them.
>
> Put it in one Excel workbook, one row per item, in walkdown order. For each item give me:
>
> - item number, line number, size, and normal and max temperature
> - material
> - thickness
> - stock number
> - vapor retarder film, yes or no, with stock number
> - jacket or finish, with stock number
> - shelf or order, with lead time
> - one line on why that material goes there
>
> Don't just match what came off. Some of it failed because it was the wrong material.
>
> Where more than one material will do the job, take shelf stock over an order. After that take the thinner one, and after that the cheaper one.
>
> You don't need footages. Austin is measuring this week. Skip the fitting and installation details too, those go in the job packets.
>
> Latoya will pull and order from your sheet, and the crew will carry a printed copy, so set it up to print readable on 11x17 landscape. I need it by noon Wednesday, January 14.
>
> Attached:
>
> - Insulation_Walkdown_Jan2026.xlsx
> - MS-14_Insulation_Materials_rev5.docx (our standard)
> - UT-26-01_Thickness_Tables.pdf (Nicholas reran these last week)
> - GulfReach_Insulation_Data_Book.pdf
> - Storeroom_Insulation_Catalog.xlsx
>
> Thanks,  
> Keith
>
> Keith Berry  
> Insulation Supervisor, Plant Maintenance  
> Rio Brasada Foods, Inc., McAllen, TX

Files that came with it ([all of them as text](inputs-as-text.md)):

- [GulfReach\_Insulation\_Data\_Book.pdf](inputs/GulfReach_Insulation_Data_Book.pdf) · PDF, 84 KB
- [Insulation\_Walkdown\_Jan2026.xlsx](inputs/Insulation_Walkdown_Jan2026.xlsx) · Excel workbook, 11 KB
- [MS-14\_Insulation\_Materials\_rev5.docx](inputs/MS-14_Insulation_Materials_rev5.docx) · Word document, 39 KB
- [Storeroom\_Insulation\_Catalog.xlsx](inputs/Storeroom_Insulation_Catalog.xlsx) · Excel workbook, 36 KB
- [UT-26-01\_Thickness\_Tables.pdf](inputs/UT-26-01_Thickness_Tables.pdf) · PDF, 18 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Insulation\_Picks\_Jan2026.xlsx](output/Insulation_Picks_Jan2026.xlsx) · Excel workbook, 11 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Keith,
>
> The insulation picks for all 30 items are in the attached workbook, in walkdown order. It prints on two 11x17 landscape pages. I added location and bin columns for the crew and Latoya.
>
> **Orders.** 27 items are on the shelf. Three have to be ordered and are shaded on the sheet:
>
> | Item | Insulation | Stock no. | Lead |
> |---|---|---|---|
> | W-05, roof hangers | Cellular glass, 4-1/2 in. | CG-080-45 | 10 working days |
> | W-20, hot oil valve station | Cellular glass, 5 in. | CG-030-50 | 10 working days |
> | W-21, hot oil straight run | Fiberglass, 4 in. | FG-030-40 | 5 working days |
>
> **Wrong material before.** I changed the material on W-03, W-05, W-11, W-15, W-16, W-17, W-18, W-20, W-23, W-27 and W-28 because what came off was wrong for the spot.
>
> **Please look at these:**
> - **W-17 (juice line, steamed to 265 F):** The data book calls for two layers of cellular glass above 250 F. I picked the 1-1/2 in. shelf piece, which is one layer, because the line only sees 265 F for 30 minutes a shift. The thinnest two-layer set is 3-1/2 in., a 10-day order, and there is only 4 in. of clearance. If you want two layers at less than that, the vendor would have to quote it.
> - **W-20:** Don't put mineral wool back on while we wait for the cellular glass. It soaked up oil and smoked in December.
> - **W-21:** Fiberglass is good to 850 F, but the binder will smell and haze on first heat-up, so bring it up when no product is running. I treated the ladder damage as a one-time thing. If ladders lean there regularly, use calcium silicate instead: CS-030-45, 4-1/2 in., 7 working days.
> - **W-27 (generator exhaust):** The standard allows a 160 F jacket there only with guards. The walkdown doesn't say whether guards are in place.
>
> **For Latoya:** The catalog shows what is stocked, not how many are on hand. She should check counts against Austin's footages before she pulls. W-11 is copper pipe, but it takes the iron-pipe size tube (EL-020-10) because it has to fit over the heat tracer.
>
> The file is `output/Insulation_Picks_Jan2026.xlsx`.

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

- **Nothing**. All 30 picks agree with the plant standard, thickness tables and storeroom catalog. Stock numbers, lead times and jackets are right, the wrong old materials were replaced, and the sheet prints clearly on two 11x17 pages.
- **Nothing** (counts). All 30 items have a suitable material, the right thickness and a stock number that matches the storeroom list. The picks follow the plant standard, reasons are clear, and it prints readably on the paper size asked for.
- **Nothing**. All 30 picks agree with the plant standard, the thickness tables and the storeroom catalog. Stock numbers, lead times and jackets are right, the reasons are clear, and it prints readably on 11x17.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All 30 picks hold up against the plant standard, thickness tables and storeroom catalog, with correct stock numbers, films, jackets and lead times. The reasons given are sound, and the sheet prints clearly on 11x17. Nothing found needs correcting.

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
| What it does best | All 30 picks match the plant standard, thickness tables and storeroom catalog, including the trap items such as hangers, oil-weeping flanges and the plenum. | All 30 picks match the plant standard, thickness tables and storeroom catalog, including the tricky hanger, plenum, steamed-line and oil-leak items. | All 30 picks match the standard, the thickness tables and the storeroom catalog, including the trap items such as hangers, steamed juice and the traced drain. |
| What holds it back | Reason lines are packed tight, and the printed text is fairly small for a crew reading it in the field. | Printed text is fairly small for a crew copy, and a few reasons skip the rule they rest on. | Printed text is fairly small, and a few reasons are clipped, leaving out why some alternatives were ruled out. |
| Why this grade | I checked every row against the source tables and catalog and found no wrong material, thickness or stock number. Most experienced people would slip on one or two of 30. It also prints cleanly and flags the three orders. | Every material, thickness and stock number checks out against the source files, shelf stock comes first as asked, and it prints on two clean pages. Most tradespeople would miss at least one or two of the 30. | Every material, thickness and stock number I checked was right, where most people would miss one or two of 30. It prints cleanly on two pages, flags the three orders, and can be pulled from directly. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 30 picks match the plant standard, thickness tables and storeroom catalog. Stock numbers, jackets and lead times are right, the sheet prints cleanly on two pages, and the judgment calls are clearly flagged.
- **Nothing** (counts). All 30 picks follow the plant standard, thickness tables and storeroom catalog, with correct stock numbers and lead times. The sheet prints cleanly on two pages, and the few judgment calls are clearly flagged for the supervisor.
- **Nothing**. All 30 picks agree with the plant standard, thickness tables and storeroom catalog. Every requested column is filled, it prints clearly on two 11x17 pages, and the few judgment calls are openly flagged.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All 30 picks hold up against the plant standard, thickness tables and storeroom catalog, with correct stock numbers, jackets and lead times. The sheet prints cleanly on two 11x17 pages, the message flags the real judgement calls, and nothing was found wrong.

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
| What it does best | All 30 picks match the plant standard, thickness tables and storeroom stock numbers, with a specific reason given for each. | All 30 picks hold up against the plant standard, thickness tables and storeroom catalog, including the trap items such as hangers, steamed juice line and oily valves. | All 30 material, thickness and stock picks follow the plant standard, thickness tables and storeroom catalog, including the trap items. |
| What holds it back | The single-layer choice on the steamed juice line departs from vendor advice, and that caution appears only in the message, not on the printed sheet. | The single-layer choice on the steamed juice line is flagged only in the message, not on the sheet the crew will carry. | The single-layer cellular glass concern on W-17 and the guard question on W-27 appear only in the message, not on the printed sheet. |
| Why this grade | I checked the picks against the standard, tables and catalog and found no wrong material, thickness or stock number. It avoids the traps, prints cleanly on two pages, and flags the few real decisions for the supervisor. | Every material, thickness and stock number I checked was right, the reasons are short and specific, it prints cleanly on two pages, and the message flags the few real decisions. Most tradespeople would miss one or two. | Every pick checks out against the standard, tables and stock list, with clear reasons. It prints cleanly on two pages and flags the real decisions. Most tradespeople would slip on at least one or two of the thirty. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out all 30 picks from the walkdown, MS-14 rev 5, the UT-26-01 tables, the data book and the catalog before comparing. Material, thickness and stock number matched on every row.
- Checked the table column used for each item (colder column on cold lines, hotter on hot lines, outdoor table against cooled-space table). All thicknesses are right, including W-08, W-13, W-16 and W-19.
- Compared every insulation stock number with the catalog by script for size, IPS or CTS fit, wall, bin, shelf or order status and lead time. No mismatches.
- Compared line numbers and normal and max temperatures with the walkdown by script. No mismatches on 30 rows.
- Checked maximum temperature limits, C795 on stainless, plenum flame and smoke, the 80 psi hanger rule, the 100 psi standing rule, washdown water uptake and aerogel use. All are met.
- Checked vapor film and jacket or finish on each row against MS-14 sections 2.2 and 6. All are correct, and the stock numbers and bins are valid.
- Applied the shelf, then thinner, then cheaper order. W-05, W-20 and W-21 are the only items with no acceptable shelf choice, and their 10, 10 and 5 day leads are right.
- Checked the message: 27 shelf and 3 order items, the list of wrong materials, the W-17 two-layer exception, the W-21 calcium silicate alternative and the W-27 guards note. All agree with the files.
- Checked the print setup and page images: 11x17 landscape, two pages, repeated headings, about 10 point text, nothing cut off or overlapping.

Inspector 2:

- Worked all 30 picks independently from MS-14, UT-26-01, the data book and the catalog: material, thickness, stock number and jacket match on every item
- Thickness lookups redone with the right table (A, B, C or D), the colder/hotter column rule and normal temperature: all 30 correct
- Max temperature, C795, 8 ft washdown, plenum 25/50, 80 psi hanger and 100 psi foot-traffic rules: every pick passes
- Shelf, then thinner, then cheaper rule checked against catalog status and unit cost: no better allowed choice found on any item
- Script check of line numbers, temperatures, stock numbers, IPS/CTS fit, bins, shelf/order status and lead times against the walkdown and catalog: no mismatches
- Vapor film and jacket choices checked against MS-14 sections 2.2 and 6: all correct, and all film, jacket and finish stock numbers exist
- W-11 uses 2 in. IPS tube over the 2-3/8 in. tracer OD: correct fit
- Message claims checked (27 shelf and 3 order, lead times, W-17 thinnest two-layer set 3-1/2 in., CS-030-45 at 7 days): all true
- W-17 single layer above 250 F departs from a data book recommendation, but the message says so openly and gives the reason and the alternative
- Print setup is 11x17 landscape, one page wide, repeated header rows, two pages; both page images are readable with nothing cut off
- All fields Keith asked for are present, one row per item, in walkdown order

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Cold ammonia and glycol in uncooled spaces (Table A). PIR has the lowest k of the closed-cell foams and is on the shelf: W-01 PIR 3-1/2 in PIR-080-35, film VR-FM-06, JK-AL-16, shelf; W-02 PIR 2-1/2 in PIR-020-25, film VR-FM-06, JK-AL-16, shelf; W-03 PIR 2 in PIR-060-20, film VR-FM-06, JK-AL-16, shelf; W-08 PIR 1-1/2 in PIR-030-15, film VR-FM-06, JK-AL-16, shelf; W-10 PIR 2-1/2 in PIR-040-25, film VR-FM-06, JK-AL-16, shelf.
   - The work **agrees**
2. Cold items where PIR does not win: W-05 cellular glass 4-1/2 in CG-080-45, no film, JK-AL-16, order 10 days; W-06 Styrofoam (XPS) 4-1/2 in XPS-SH-45, film VR-FM-06, JK-AL-16, shelf; W-09 elastomeric 2-1/2 in EL-SH-25, no film, finish FN-EL-01, shelf; W-11 elastomeric 1 in EL-020-10, no film, JK-AL-16, shelf. W-05 needs 80 psi at the saddles; W-06 PIR lagging is a 15 day order and XPS is shelf; W-09 is an irregular shape; W-11 needs flexible foam good for 185 F tracer, IPS size to fit 2-3/8 in over the tracer (the CTS number EL-C020-10 is the near miss).
   - The work **agrees**
3. Juice and ice water lines: W-13 PIR 1 in PIR-040-10, film VR-FM-06, JK-PV-30, shelf; W-16 elastomeric 1-1/2 in EL-020-15, no film, JK-PV-30, shelf; W-17 cellular glass 1-1/2 in CG-015-15, no film, JK-PV-30, shelf; W-18 cellular glass 1-1/2 in CG-020-15, no film, JK-SS-10, shelf. W-16 CIP at 185 F rules out XPS (165 F) and stainless needs C795, so not PIR; W-17 steaming at 265 F rules out elastomeric (220 F); W-18 is within 8 ft of the floor, so no fiberglass.
   - The work **agrees**
4. Washdown hot lines: W-12 fiberglass 2-1/2 in FG-030-25, no film, JK-SS-10, shelf; W-14 fiberglass 1 in FG-C020-10, no film, JK-SS-10, shelf; W-15 elastomeric 1 in EL-C010-10, no film, JK-SS-10, shelf. W-15 drops are within 8 ft of the floor, so non-absorbing; copper takes CTS stock numbers.
   - The work **agrees**
5. Special hot service: W-19 aerogel (3 wraps) 1.2 in AG-RL-04, no film, JK-AL-16, shelf; W-20 cellular glass 5 in CG-030-50, no film, JK-SS-10, order 10 days; W-21 fiberglass 4 in FG-030-40, no film, JK-SS-10, order 5 days; W-23 calcium silicate 4 in CS-060-40, no film, JK-AL-16, shelf; W-25 removable cover 2 in RC-04-20, no film, no jacket, shelf; W-27 mineral wool 4 in MW-060-40, no film, JK-AL-16, shelf. W-19 fiberglass at 2 in does not fit the 1-3/4 in gap; W-20 weeping hot oil rules out fibrous and absorbent materials; W-23 needs 100 psi for foot traffic (cellular glass is 90 psi); W-27 at 925 F is over fiberglass's 850 F limit, and mineral wool ties calcium silicate at 4 in but is cheaper.
   - The work **agrees**
6. Ordinary dry hot lines go to fiberglass: W-04 fiberglass 1 in FG-025-10, no film, JK-AL-16, shelf; W-07 fiberglass 1-1/2 in FG-040-15, no film, JK-AL-16, shelf; W-22 fiberglass 3 in FG-080-30, no film, JK-AL-16, shelf; W-24 fiberglass 1-1/2 in FG-030-15, no film, JK-AL-16, shelf; W-26 fiberglass 1 in FG-020-10, no film, JK-AL-16, shelf; W-30 fiberglass 1 in FG-C015-10, no film, no jacket, shelf.
   - The work **agrees**
7. Admin return air plenum needs 25/50 flame and smoke, so no PIR or XPS: W-28 elastomeric 1 in EL-020-10, no film, no jacket, shelf; W-29 elastomeric 3/4 in EL-040-07, no film, no jacket, shelf.
   - The work **agrees**
8. Only three items are order-in: W-05 and W-20 cellular glass (10 working days each) and W-21 fiberglass (5 working days). The other 27 are shelf stock.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
