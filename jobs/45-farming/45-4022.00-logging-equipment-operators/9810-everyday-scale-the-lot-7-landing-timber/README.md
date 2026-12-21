# Scale the Lot 7 landing timber

[All jobs](../../../README.md) › [Farming](../../README.md) › [Logging Equipment Operators](../README.md) › everyday assignment for O\*NET task 9810

> **O\*NET task:** Calculate total board feet, cordage, or other wood measurement units, using conversion tables.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a field tally of logs, stacked wood and scale tickets into board feet, cords and tons for a landowner's timber credit. |
|:---|:---|
| Employer (invented) | Millfair Site Contractors, Inc., Erie, PA |
| To hand over | Excel workbook with one-page statement of quantities, log list, stack and ticket detail, and deck totals |
| Time a person needs from scratch | **8 hours** (three estimates: 8, 8, 9) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MILLFAIR SITE CONTRACTORS, INC.**  
> Clearing Division, Erie, PA
>
> **MEMORANDUM**
>
> **To:** Juan Fuller, loader operator  
> **From:** Denise Hart, clearing superintendent  
> **cc:** Teresa Washington, project manager; Benjamin Abernathy, hauling  
> **Date:** Friday, May 15, 2026  
> **Re:** Job 26-031, Gospel Hill Lot 7: wood volumes for the timber credit
>
> Darnell and Sanjay finished measuring the landing yesterday. Work up their tally into final quantities and send me one Excel workbook by noon Tuesday, May 19. No sawlog leaves the landing until the owner has it.
>
> The workbook is to contain:
>
> 1. **Statement of quantities.** One printed page, first sheet. It goes to Malia Hughes at Gospel Hill Commerce Park as you send it. Follow Exhibit C for what is stated and in what units. Show what was delivered and what is still on the landing separately, then the total.
> 2. **Log list.** Every log on the five decks: tag, deck, species, grade, scaling diameter, scaling length, gross scale, percent off, net scale. Where there is a deduction, show how you got it. Malia will pull logs and check them.
> 3. **Stacks and tickets.** Cords for each stack and each pulpwood load, tons for each chip load, with the figures behind them.
> 4. **Deck totals.** Log count and net feet by deck. Benjamin is ordering trucks from this.
>
> Use our tables, Revision 6, and nothing else. Grades stand as Darnell called them. Do not re-grade.
>
> Quantities only. No prices; Teresa applies those from Exhibit D.
>
> The sheets must agree with each other to the foot and to the hundredth of a cord.
>
> Attached:
>
> - Lot7_landing_tally.xlsx
> - Lot7_scale_tickets.csv
> - Millfair_scaling_tables_rev6.pdf
> - Exhibit_C_timber_credit.docx
>
> D. Hart  
> dhart@millfairsite.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Exhibit\_C\_timber\_credit.docx](inputs/Exhibit_C_timber_credit.docx) · Word document, 37 KB
- [Lot7\_landing\_tally.xlsx](inputs/Lot7_landing_tally.xlsx) · Excel workbook, 18 KB
- [Lot7\_scale\_tickets.csv](inputs/Lot7_scale_tickets.csv) · CSV table, 1 KB
- [Millfair\_scaling\_tables\_rev6.pdf](inputs/Millfair_scaling_tables_rev6.pdf) · PDF, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Lot7\_timber\_quantities\_26-031.xlsx](output/Lot7_timber_quantities_26-031.xlsx) · Excel workbook, 42 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Denise,
>
> The Lot 7 workbook is ready. The statement is the first sheet and prints on one page for Malia. The log list, stacks and tickets, and deck totals follow it.
>
> | | Delivered | On landing | Total |
> |---|---|---|---|
> | Sawlogs, net MBF | 0.000 | 12.854 | 12.854 |
> | Veneer, 7 logs, net MBF | 0.000 | 1.018 | 1.018 |
> | **All logs, net MBF** | **0.000** | **13.872** | **13.872** |
> | Mixed hardwood pulpwood, cords | 31.89 | 35.03 | 66.92 |
> | Aspen pulpwood, cords | 8.63 | 9.68 | 18.31 |
> | Hemlock pulpwood, cords | 8.61 | 10.51 | 19.12 |
> | **All pulpwood, cords** | **49.13** | **55.22** | **104.35** |
> | Chips, green tons | 127.35 | 0.00 | 127.35 |
> | Firewood, cords, no credit | 0.00 | 1.91 | 1.91 |
>
> Gross scale on all 191 logs is 14.706 MBF. The log list, deck totals and statement all come to 13,872 net feet, and the cords and tons match between sheets.
>
> | Deck | Logs | Net feet |
> |---|---|---|
> | A | 41 | 3,570 |
> | B | 40 | 3,378 |
> | C | 43 | 2,731 |
> | D | 43 | 2,573 |
> | E | 24 | 1,620 |
>
> **Before Malia walks the decks**
> - **Two culls, both on Deck D:** 3231 (white ash, 58% lost) and 3246 (beech, 56% lost). They are counted and listed at zero net. Benjamin has 189 logs without them.
> - **One log has no tag:** it is soft maple on Deck C, with blue paint on the end. I kept it as NT-1, the way it was tallied. It sits between 3210 and 3212, and 3211 is not on the tally. It should get a tag before she checks.
> - **3151 was recut:** I counted the two pieces, 3151A and 3151B, and not the original log.
> - **Ten logs are under 4 in. of trim:** each scales a foot shorter than its taped feet. They are marked in the remarks column in case she tapes one.
>
> **How I handled two things**
> - **Cull gross:** it stays in the gross column for its species and grade, as Revision 6 says. White ash and beech pallet therefore show a wide gap between gross and net.
> - **Extra sheet:** I added a fifth sheet with the Revision 6 table values, because the formulas look them up there.
>
> Grades are as Darnell called them, and there are no prices anywhere. I worked from the tally and tickets and did not remeasure anything.
>
> The file is output/Lot7_timber_quantities_26-031.xlsx.
>
> Juan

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

- **Nothing**. I refigured every log, stack and truck ticket from the field records and all match. The sheets agree with each other, and the owner's statement fits one page. The log list prints small but reads fine on screen.
- **Nothing** (counts). I recalculated all 191 logs and they matched; stacks, loads and totals agree across sheets. The owner's page fits one sheet and follows the contract. The log list prints small but reads fine on screen.
- **Nothing**. All 191 logs, the stacks and the truck tickets recalculate correctly from the field tally, and the sheets agree with each other. The log list prints small, but it reads fine on screen and changes no figure.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The log list is squeezed to one page wide, so it prints in type of about 5 points. That is hard to read for an owner checking logs in the yard. Larger paper or narrower columns would fix it; on screen it reads fine. *(layout or craft)*

The verdict: The quantities are right: all 191 logs, every stack and every ticket recompute from the field tally and company tables, and the sheets agree with each other. The one-page statement follows the contract. The only flaw is very small print on the log list.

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
| What it does best | Every log, stack and load is scaled correctly, each deduction is written out step by step, and all sheets agree to the foot. | Every log, stack and ticket is figured correctly from the Revision 6 tables, and all sheets agree to the foot and the hundredth. | All 191 logs, every stack and every ticket come out right, with each deduction written out so the owner can check it. |
| What holds it back | The log list prints in tiny type, which makes it hard to use on paper when checking logs in the yard. | The log list prints in type of about 5 points, too small for the owner to read comfortably while checking logs. | The log list prints in tiny type, so it is hard to read on paper while checking logs in the yard. |
| Why this grade | The figures hold up across 191 logs, including the recut log, the missing tag, short trim and culls. The one-page statement follows the contract and can go to the owner as is. Only the log list's small print detracts. | The figures are right and traceable, and it handles the traps: the recut log, missing tag, short trim and culls. The one-page statement can go to the owner as is. Only the small print on the log list falls short. | I re-scaled every log from the tally and all matched, totalling 13,872 net feet. The sheets agree, the one-page statement follows the contract, and the traps were handled. Most people would slip somewhere; only the small print detracts. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated all 191 logs from the field tally and every figure matched. Stacks, tickets and totals agree across sheets, and the owner's statement fits one page. The log list prints small but is complete and readable on screen.
- **Nothing** (counts). I recalculated all 191 logs and they match to the foot. The sheets agree and the one-page statement follows the contract. The log list prints small, but it can be read and enlarged on screen.
- **Nothing**. Every log, stack and truckload was recalculated from the field records and matches, and the sheets agree. The owner's statement fits one page. The log list prints small, but its figures are right and it enlarges on screen.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The log list is squeezed to fit the page width, so it prints in type of roughly 5 points. That is hard to read for an owner checking logs on the landing; larger type over more pages would fix it. *(layout or craft)*

The verdict: The quantities are right: every log, stack, load and deck total matches the field tally and scaling rules, and the sheets agree with each other. The one-page statement is ready to send. The only flaw is very small print on the log list.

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
| What it does best | Every log's deduction is worked out in plain arithmetic, and all sheets agree to the foot and the hundredth of a cord. | Every log's deduction is written out step by step, and all sheets agree to the foot and to the hundredth of a cord. | All 191 logs scale correctly under Revision 6, each deduction's arithmetic is written out, and every sheet agrees to the foot. |
| What holds it back | The log list prints in very small type, hard to read for an owner checking logs on the landing. | The log list prints in type of about 5 points, hard for the owner to read while checking logs on the landing. | The log list prints in tiny type, which is hard to read for an owner checking logs on the landing. |
| Why this grade | All 191 logs, stacks and tickets are handled correctly, including culls, short trim, the recut log and the missing tag. Totals match throughout and the owner's page is ready to send. Only the small print on one sheet detracts. | Testing found no error that matters across 191 logs, the stacks and the tickets. It handles the recut log, missing tag, culls and short trim correctly, and the owner's one-page statement is ready to send. Only the small log-list print detracts. | I recalculated every log and found no errors, where most people would slip on a few. The owner's page is ready to send, and the message flags the culls, the untagged log and the short-trim logs. Only the small print detracts. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rescaled all 191 logs from the tally with exact fractions (diameter, trim, Doyle Table 2, defects, cull rule): every diameter, length, gross, percent off and net matches the log list
- Checked tag, deck, species, grade, defect shorthand and remarks on every log against the tally: no differences; 3151 left out with 3151A and 3151B counted; NT-1 kept; deck counts match the tally's 41/40/43/43/24
- Checked the trim flags: exactly 10 logs have under 4 in. of trim, and the same 10 are marked
- Checked the culls: only 3231 (58%) and 3246 (56%) lose more than half; both are listed, counted and netted to zero
- Regrouped by species and grade: all 25 sawlog lines and 7 veneer lines match; 13.688/12.854 sawlogs, 1.018 veneer, 14.706/13.872 total MBF
- Recalculated deck totals: 3,570 / 3,378 / 2,731 / 2,573 / 1,620 = 13,872 net feet, matching the sheet and the message
- Recalculated stacks P1-P5 and F1-F2 from the tally and Table 4: 14.97, 12.05, 8.01, 9.68, 10.51 (55.22 cords) and 0.98, 0.93 (1.91 cords); all match
- Recalculated all 12 scale tickets: gross less tare equals net on each; pulpwood 49.13 cords and chips 127.35 tons match
- Compared the Doyle table against the Rev 6 rule and the log list lookups, and the Table 4 and 5 values against the PDF: no errors found
- Traced the formulas on the Statement, Stacks and tickets and Deck totals sheets: ranges cover all rows and the sheets agree with each other
- Printed the workbook to PDF: the statement is one page, first sheet; the pages viewed were legible with no clipped text
- Checked Exhibit C items C-2 to C-7 and the memo's four parts: all present, units and decimals right, no prices
- Checked the message's figures and statements against the files: all hold

Inspector 2:

- Rescaled all 191 logs independently from the tally with the Rev 6 rules. Every tag, deck, species, grade, diameter, length, gross, percent off and net matches the log list.
- Checked every written deduction working against Table 3. Formulas, percents and rounding all agree, including logs with two defects and the 12 ft sweep allowance.
- Culls: only 3231 (58%) and 3246 (56%) lose more than half. Both are kept at gross scale with zero net and are listed on the statement.
- Short trim: exactly ten logs are under 4 in. All ten are scaled a foot short and marked.
- 3151 is left out and 3151A and 3151B are counted. NT-1 is kept, and deck counts of 41/40/43/43/24 match the tally.
- Statement by species and grade, plus the seven veneer lines: all match my totals (14.706 MBF gross, 13.872 net, 12.854 sawlog, 1.018 veneer).
- Stacks P1 to P5, F1 and F2 recalculated: 14.97, 12.05, 8.01, 9.68, 10.51, 0.98 and 0.93 cords, all matching.
- All 12 scale tickets checked for net weight and conversion: 49.13 cords of pulpwood and 127.35 tons of chips, matching by load and by product.
- Copied Table 2 values match the Rev 6 PDF cell for cell. Table 4 and Table 5 values also match.
- Traced formulas on all sheets. Ranges cover every row, and the statement, log list, stacks and deck totals agree.
- Page images: the statement prints on one page, nothing is cut off or overlapping, and there are no prices anywhere.
- Every figure and claim in the message agrees with the workbook and the inputs.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Sawlog total: 191 logs (tag 3151 was recut and counts only as 3151A and 3151B), gross 14,706 BF Doyle including culls, net 13,872 BF = 13.872 MBF. Average the two diameters and drop the half inch, take full feet after 4 in. of trim, read Table 2, apply Table 3 percents, round each log.
   - The work **agrees**
2. Net BF by species: black cherry 2,239; beech 326; hemlock 1,620; hard maple 1,331; red oak 3,378; soft maple 2,731; white ash 610; yellow poplar 1,637.
   - The work **agrees**
3. Net BF by grade: VEN 1,018; SEL 2,099; No. 1 4,109; No. 2 3,653; PAL 1,373; WR 1,620.
   - The work **agrees**
4. Deck totals (logs / net BF): A 41 / 3,570; B 40 / 3,378; C 43 / 2,731; D 43 / 2,573; E 24 / 1,620. Counts match the foot of each deck sheet and include the two culls in Deck D.
   - The work **agrees**
5. Two culls at zero net, both in Deck D: 3231 white ash (IR 6x7x6' = 28% plus ER 3' = 30%, total 58%) and 3246 beech (IR 9x10 full length = 56%). Gross 40 and 91 BF. Ten logs short of 4 in. trim drop one foot (for example 3104, 12'3" scales 11).
   - The work **agrees**
6. Seven veneer logs listed singly (tag, dia x length, net): 3101 BC 17x11 116; 3115 BC 19x12 169; 3120 BC 19x12 169; 3134 HM 17x10 106; 3135 HM 20x11 176; 3157 RO 19x10 141; 3179 RO 19x10 141.
   - The work **agrees**
7. Pulpwood 104.35 cords: mixed hardwood 66.92 (31.89 delivered + 35.03 stacked), aspen 18.31 (8.63 + 9.68), hemlock 19.12 (8.61 + 10.51). Stacks P1 14.97, P2 12.05, P3 8.01, P4 9.68, P5 10.51; loads at 5,200 / 4,300 / 4,500 lb per cord. Delivered 49.13, on landing 55.22.
   - The work **agrees**
8. Chips 127.35 green tons from six tickets (net lb / 2,000). Owner's split firewood 1.91 cords (F1 0.98, F2 0.93), stated for the record with no credit and kept out of the pulpwood total.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
