# Build the 2025 plant zinc balance

[All jobs](../../../README.md) › [Science](../../README.md) › [Industrial Ecologists](../README.md) › everyday assignment for O\*NET task 19968

> **O\*NET task:** Conduct environmental sustainability assessments, using material flow analysis (MFA) or substance flow analysis (SFA) techniques.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Trace a galvanizing plant's 2025 zinc from purchase to product, by-products, acid, air and water, in a live workbook and a one-page flow diagram. |
|:---|:---|
| Employer (invented) | Plains Meridian Industrial Services, Grand Island, NE |
| To hand over | Excel workbook and one-page PDF flow diagram |
| Time a person needs from scratch | **22 hours** (three estimates: 22, 22, 24) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Tamika Brown, Plant Manager, Loup Fork Galvanizing  
> **To:** Samantha Bryant, Material Accounting, Plains Meridian Industrial Services, Grand Island (sbryant@plainsmeridian.com)  
> **Date:** Tuesday, May 12, 2026  
> **Subject:** Our 2025 zinc balance
>
> Hey Samantha,
>
> Finally got everything together, so here you go. We want a full zinc balance on the plant for calendar 2025. Zinc is our biggest bill after payroll, and the owners want to see where every pound of it went. I'll be showing it to them, and then to the kettle crew.
>
> Two things from you, please:
>
> 1. An Excel workbook with the balance, in pounds of contained zinc. Do the plant as a whole, then the kettle on its own and the acid and flux side, so we can see what passes between them. Leave the formulas live so Jerry can click on a number and see where it came from.
> 2. A one-page flow diagram, PDF, landscape, with the arrows sized to the pounds. It's going up on the break room wall, so make it readable from a few feet back.
>
> A few things on how I'd like it done:
>
> - Count by-products as what we made in 2025, not just what got on a truck. Same for zinc sitting in the acid tanks.
> - Show each place zinc ended up as a percent of the zinc we used in the year. By used I mean what came in, adjusted for what we drew down in the yard, the kettle, the flux and the paint.
> - It won't close perfectly. Show the gap as its own line and tell me whether it's bigger than our measurements can explain.
>
> Everything's attached: receiving and year-end counts, job and strip logs, by-product shipments, the lab report, Janet's air and water numbers, and a write-up from Jerry and Janet on how the plant runs. The acid loads file came from your own hauling folks.
>
> Friday the 22nd is fine. No rush before that.
>
> Thanks!  
> Tamika

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Air\_and\_water\_monitoring\_2025.pdf](inputs/Air_and_water_monitoring_2025.pdf) · PDF, 5 KB
- [Byproduct\_shipments\_2025.xlsx](inputs/Byproduct_shipments_2025.xlsx) · Excel workbook, 10 KB
- [How\_zinc\_moves\_through\_our\_plant.docx](inputs/How_zinc_moves_through_our_plant.docx) · Word document, 38 KB
- [Job\_and\_strip\_log\_2025.xlsx](inputs/Job_and_strip_log_2025.xlsx) · Excel workbook, 72 KB
- [Lab\_report\_BSA-25988\_composites.pdf](inputs/Lab_report_BSA-25988_composites.pdf) · PDF, 6 KB
- [Spent\_acid\_loads\_2025.csv](inputs/Spent_acid_loads_2025.csv) · CSV table, 5 KB
- [Zinc\_receiving\_and\_counts\_2025.xlsx](inputs/Zinc_receiving_and_counts_2025.xlsx) · Excel workbook, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Loup\_Fork\_zinc\_balance\_2025.xlsx](output/Loup_Fork_zinc_balance_2025.xlsx) · Excel workbook, 164 KB
- [Loup\_Fork\_zinc\_flow\_2025.pdf](output/Loup_Fork_zinc_flow_2025.pdf) · PDF, 109 KB

Loup\_Fork\_zinc\_flow\_2025.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Loup_Fork_zinc_flow_2025.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Tamika,
>
> The 2025 zinc balance workbook and the break room diagram are done. You used 1,785,478 lb of zinc in 2025:
>
> | Where it ended up | Pounds | % of zinc used |
> |---|---|---|
> | Good work (coating and touch-up paint) | 1,149,466 | 64.4% |
> | By-products (skimmings 14.1%, dross 13.8%, the rest 1.2%) | 519,555 | 29.1% |
> | Spent acid, hauled or still in the tanks | 98,775 | 5.5% |
> | Landfill, air and sewer | 2,734 | 0.2% |
> | **Gap** | **14,948** | **0.8%** |
>
> **Is the gap too big?** No. Your measurements could be off by about 77,000 lb either way, so a 14,948 lb gap is well inside that. Nearly all of that doubt comes from surface area and coating thickness on the job log. It also means a real loss smaller than about 77,000 lb wouldn't show up here.
>
> **Between the kettle and the tanks**
> - About 53,500 lb went onto your own rejects and was then stripped off into the acid. That is over half the zinc in your acid.
> - Racks and chains carried about 31,300 lb more into the acid. Nobody weighs that, so it is worked out by difference.
> - Flux carried about 20,500 lb back to the kettle, also by difference.
> - Because of those two, the kettle gap always equals the plant gap. That doesn't prove the zinc was lost at the kettle.
>
> **Choices to know about**
> - **Customer regalv:** I counted the old coating (14,082 lb) as zinc that came in. Without it, good work would read 64.9%.
> - **Acid loads file:** Results switch from g/L to percent by weight in July. I converted each load by its own unit. Reading them all as g/L would have lost about 41,400 lb.
> - **Storm water:** The 34 lb is shown but not added, because it washes off work you already gauged.
>
> **One question for Janet:** Does the rinse-water pH adjustment leave any sludge? There is no record of it. If it does, its zinc would shrink the gap.
>
> The diagram is sized for 11 x 17 paper, so print it at that size for the wall. The workbook's Notes tab lists the other assumptions.
>
> Files are in output/:
> - Loup_Fork_zinc_balance_2025.xlsx
> - Loup_Fork_zinc_flow_2025.pdf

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

- **Nothing**. The main figures match the plant's records, the gap is shown and judged, and the wall diagram is clear. One load repeating on a printed backup page changes no total and no decision.
- **Nothing** (counts). The main totals match my recalculation from the plant's own logs, the formulas are live, the gap question is answered clearly, and the wall diagram is readable. The repeated row when printing one backup tab changes no figure.
- **Nothing**. I recalculated the main figures from the plant's own records and they match. The gap is shown and explained, and the wall diagram is clear. One load repeating on a printed back-up page changes no total or decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. When the Shipments tab is printed, the first load of the year (BP-2501) appears again at the top of the second page, as if it were another load. Only the title and header rows should repeat. The totals count it once. *(layout or craft)*

The verdict: The balance is sound: its figures trace back to the plant's records, the small gap is shown and correctly judged to be within measurement error, and the diagram is clear and to scale. The only flaw is one shipment repeating on a printed page.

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
| What it does best | It converts every record correctly, including the mid-year change in acid units, and traces each pound through live formulas to a clear gap answer. | It catches the traps in the records, such as the mid-year change in acid units, and closes the balance with a well-tested gap. | It avoids every trap in the records, such as mixed acid units and double-dipped rejects, and keeps every number traceable by live formula. |
| What holds it back | The smaller labels and thin arrows on the wall diagram are harder to read from a few feet back. | Smaller labels on the wall diagram are hard to read from a distance, and one shipment row repeats when printed. | Some small labels on the wall diagram are hard to read from a distance, and one shipment row repeats when printed. |
| Why this grade | It delivers the plant, kettle, acid and flux balances with working formulas. It avoids the traps in the records, shows the gap is well within measurement error, and adds a clean wall diagram. Only a trivial print slip was found. | Every request is met: plant, kettle, acid and flux balances with live formulas, and a clear answer on the gap. The diagram is clean and properly scaled. The only confirmed slip is a harmless printing repeat. | The balance is correct, follows every instruction, and answers plainly whether the gap matters, with the reasoning shown. The diagram is clear and drawn to scale. Most professionals would miss at least one trap in the data. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The main totals match the plant's own records when recalculated, and the question about the gap is answered clearly. One thin arrow on the poster is slightly too wide, but its printed pounds are right and nobody would be misled.
- **Nothing** (counts). The main totals I rechecked hold, formulas are live, and the gap question is clearly answered. One thin arrow on the poster is slightly too wide, but its printed pounds are right and nobody would act differently.
- **Nothing**. The main totals match the plant's own records when recalculated, every request is covered, and the gap question gets a clear answer. One slightly thick arrow on the poster misleads nobody, because the correct pounds are printed beside it.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. On the wall diagram, the arrow for the unaccounted 14,900 lb is drawn about 75% too wide, so it looks thicker than the 22,200 lb flux arrow. The footnote says only arrows under 8,000 lb are off scale. The printed pounds are correct. *(layout or craft)*

The verdict: The zinc balance is sound: its main totals match the plant's records, the formulas are live, and the small gap is rightly judged to be within measurement error. The only flaw found is one arrow on the wall diagram drawn too wide, though its label is correct.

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
| What it does best | It catches the traps in the plant's records, such as the mid-year acid unit change, and traces every pound through live formulas to a clear answer. | It caught the hidden traps in the records, such as the mid-year acid unit switch and rejects coated twice, and every number traces back live. | It catches the mid-year unit switch in the acid file, avoids double counting rejects, and traces every figure to the logs with live formulas. |
| What holds it back | On the wall diagram the gap arrow is drawn too wide, and the smaller labels are hard to read from a few feet back. | On the wall diagram the gap arrow is drawn too wide for its pounds, and the smaller labels are hard to read from a distance. | On the wall diagram the gap arrow is drawn too wide for its pounds, and the smaller labels are hard to read from a distance. |
| Why this grade | Everything asked for is there and the figures hold up. It says plainly that the gap is within measurement error and what that could hide. Most professionals would miss at least one of the data traps it handles. | Everything requested is there and the figures hold up. It answers the gap question plainly, with its limits, and explains its choices. The one confirmed slip is an arrow's width, which changes no number. | Everything asked for is there and the numbers hold up. It avoids data traps many professionals would miss, answers the gap question honestly, and explains itself plainly. The only confirmed flaw is one slightly fat arrow. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the whole balance from inputs/ in separate code: zinc used 1,785,477 lb, coating 1,147,034 lb, acid 98,773 lb, gap 14,949 lb. All match the workbook within rounding of constants.
- Compared the copied Receiving, Counts, Shipments, Job log, Strip log and Acid loads tabs with the source files cell by cell: no data differences, only titles and headers.
- Checked the traps: % ZnCl2 flux certs, g/L to wt % acid loads, wet-basis filter cake, returned load, 13 ungauged jobs, 93 % capture, pails, kettle level. All handled correctly.
- Recalculated the workbook in LibreOffice: no changed values and no errors. Row formulas on the log tabs are consistent all the way down.
- Checked the Kettle and Acid and flux tabs: rejects 53,461 lb, racks and chains 31,271 lb and flux carry 20,470 lb agree across tabs, and both gaps match.
- Recomputed the gap check: +/- 77,124 lb, so the 'gap is inside measurement' verdict holds.
- Checked the message's figures (41,400 lb unit error, 64.9 % without regalv, over half the acid zinc from rejects): all correct.
- Checked the diagram's labels and percents against the workbook: all agree, and the percents add to 100 %.
- Measured every flow width in the PDF: all are drawn at 0.0002 pt per lb, or the stated thin minimum, except the gap arrow.

Inspector 2:

- Rebuilt the whole balance from inputs/ in separate code. Good-work coating is 1,147,034 lb, rejects 53,461 lb and customer regalv 14,082 lb, and all three match the workbook.
- Converted the 55 acid loads by their own units: 83,443 lb strip and 10,909 lb pickle, 94,352 lb in total. Matches, as does the claim that reading every result as g/L loses about 41,400 lb.
- Recalculated tank build-up, flux tank drawdown, kettle level drop (9,781 lb), sewer (39 lb), stack (184 lb), roof vents and storm water (34 lb). All match.
- Checked the by-products method: shipped plus closing stock minus opening stock at shipped assays, with filter cake taken wet x solids x dry zinc. It is sound and follows the brief.
- Compared the receiving, counts, shipments, job log and strip log tabs with the input files cell by cell. Only titles and header notes differ.
- Checked formulas on every log row for consistency and looked for error values or missing cached values. None found, and the formulas are live.
- Checked zinc used (1,785,478 lb), the gap (14,948 lb, 0.8%) and the kettle, acid and flux tabs. They tie together and the percentages add up.
- Reviewed the gap check: tolerances match the plant write-up and lab report, and the root-sum-square result of about 77,124 lb supports the 'not bigger' answer.
- Measured the diagram arrows. They are to scale at about 0.2 pt per 1,000 lb, with the thin minimum width disclosed. Page is 11 x 17 landscape and labels are legible with no overlaps.
- Checked the figures and claims in message.md against the workbook and inputs. They agree.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Zinc used in 2025 is about 1,785,500 lb contained Zn: purchases about 1,693,400 (net of the returned June load; PW + SHG about 1,666,300, flux about 20,400 from % ZnCl2 x 0.480, brightener about 4,480, touch-up about 2,200) + old coating on customer regalv about 14,100 + stock drawdown about 78,000 (yard 65,970, brightener 250, flux crystal and tank 1,790, paint 240, kettle bath 9,780 from 1.25 in x 42 ft x 5.5 ft x 411 lb/cu ft x 98.9 %).
   - The work **agrees**
2. Zinc on good product is about 1,147,000 lb as coating (sum of area x DFT x 0.588 oz/sq ft per mil x 95.8 % / 16, class average for the 13 jobs with no reading), plus about 2,400 lb as touch-up paint: 64.2 % and 0.1 % of zinc used.
   - The work **agrees**
3. By-products on a made basis ((shipped + change on the floor) x assay): dross about 245,900 lb Zn (13.8 %), skimmings about 252,300 (14.1 %), baghouse dust about 10,600 (0.6 %), grindings about 6,200, hanging wire about 4,600, filter cake about 1,700 (wet weight x 58.5 % solids x 9.4 % Zn).
   - The work **agrees**
4. Zinc in spent acid made is about 98,800 lb (5.5 %): about 94,350 hauled (STRIP 83,440, PICKLE 10,910, with the wt % results from July on converted by specific gravity) + about 4,420 increase held in the tanks.
   - The work **agrees**
5. Air and water are about 1,070 lb in all (under 0.1 %): stack about 184 (0.0313 lb/hr x 5,872 hr), roof vents about 810 (7/93 of captured fume), city sewer about 39, storm water about 34.
   - The work **agrees**
6. The unaccounted gap is about +14,900 lb, 0.8 % of zinc used. Combined measurement uncertainty is roughly 65,000 to 75,000 lb, driven by area (5 %) and thickness (3 %) on the coating, so the gap is well inside what the measurements can explain.
   - The work **agrees**
7. Internal flows: own rejects carry about 53,500 lb from the kettle to the strip tank; customer regalv brings about 14,100 lb from outside; racks and chains carry about 31,300 lb from the kettle to the acid by difference (acid made + sewer - rejects - regalv).
   - The work **agrees**
8. Kettle balance: in about 1,767,300 lb (metal and brightener 1,737,000, bath drawdown 9,800, flux carried in on work 20,500), out about 1,752,300 lb, gap about 14,900 lb, essentially the same as the plant gap. Remelted drips (about 1,000 lb a week) are an internal loop and net to zero.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
