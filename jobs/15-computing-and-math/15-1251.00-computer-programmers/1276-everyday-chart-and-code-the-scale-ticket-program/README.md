# Chart and code the scale ticket program

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Programmers](../README.md) › everyday assignment for O\*NET task 1276

> **O\*NET task:** Prepare detailed workflow charts and diagrams that describe input, output, and logical operation, and convert them into a series of instructions coded in a computer language.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Draw the full flowchart set for a nightly carrot receiving program, write the program in Python to match, and run it on one day's scale tickets. |
|:---|:---|
| Employer (invented) | Poso Ridge Farms, Bakersfield, CA (carrot grower, packer and shipper, over 5,000 employees) |
| To hand over | Flowchart set (PDF), Python program, and the settlement file and two reports from the 06/09 run |
| Time a person needs from scratch | **24 hours** (three estimates: 22, 24, 24) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **WORK ORDER IS-26-11873**  
> **Opened:** Wed 06/10/2026 11:42  
> **Requested by:** Jeanette Williamson, Applications Supervisor (jwilliamson@posoridgefarms.com)  
> **Assigned to:** Carlos Green, Applications Development  
> **System:** Raw Product Receiving  
> **Priority:** High  
> **Due:** Fri 06/12/2026, end of day  
> **Subject:** RCV210, flowcharts and program
>
> Carlos,
>
> Between meetings so this is quick. The scale houses are on the new weighing software and the old AGRCV21 can't read its file. Samantha's spec for the replacement, RCV210, is signed off and attached. I need it charted and coded.
>
> Charts first. Alejandra Hanson is walking through them with her receiving people Monday at 9, with Edward Wallace from Grower Accounting. They know carrots, not code, so they have to be able to follow a ticket through on paper. Full set, per IS-STD-07. Then write the program from the charts, same numbers on both. Winona will check that they match.
>
> Run it on yesterday's file (receiving day 06/09, attached with this morning's contract extract) and send me what comes out. Edward is going to tie it to his hand figures before we let AP near it.
>
> Hand over:
>
> - RCV210_flowcharts.pdf
> - RCV210.py
> - the three output files from the 06/09 run: GRSETTLE_20260609.DAT, RCV210-1_20260609.txt, RCV210-2_20260609.txt
>
> Olivia in Operations has the job scheduled already, so keep the command line and file names the way the spec has them.
>
> Thanks, running to the next one.  
> Jeanette
>
> **Attachments:** RCV210_program_spec.docx, RCV210_record_layouts.xlsx, RCV210_print_layouts.txt, IS-STD-07_charting_and_coding.pdf, RCV210.ini, SCALETKT_20260609.DAT, GRCONTR_20260610.csv

Files that came with it ([all of them as text](inputs-as-text.md)):

- [GRCONTR\_20260610.csv](inputs/GRCONTR_20260610.csv) · CSV table, 3 KB
- [IS-STD-07\_charting\_and\_coding.pdf](inputs/IS-STD-07_charting_and_coding.pdf) · PDF, 8 KB
- [RCV210.ini](inputs/RCV210.ini) · INI file, 1 KB
- [RCV210\_print\_layouts.txt](inputs/RCV210_print_layouts.txt) · text, 4 KB
- [RCV210\_program\_spec.docx](inputs/RCV210_program_spec.docx) · Word document, 41 KB
- [RCV210\_record\_layouts.xlsx](inputs/RCV210_record_layouts.xlsx) · Excel workbook, 13 KB
- [SCALETKT\_20260609.DAT](inputs/SCALETKT_20260609.DAT) · DAT file, 18 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [GRSETTLE\_20260609.DAT](output/GRSETTLE_20260609.DAT) · DAT file, 18 KB
- [RCV210-1\_20260609.txt](output/RCV210-1_20260609.txt) · text, 34 KB
- [RCV210-2\_20260609.txt](output/RCV210-2_20260609.txt) · text, 3 KB
- [RCV210.py](output/RCV210.py) · Python code, 46 KB
- [RCV210\_flowcharts.pdf](output/RCV210_flowcharts.pdf) · PDF, 46 KB

RCV210\_flowcharts.pdf (the first 4 of 14 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="RCV210_flowcharts.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="RCV210_flowcharts.pdf, page 2" width="420"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="RCV210_flowcharts.pdf, page 3" width="420"></a> <a href="preview/4.webp"><img src="preview/4.webp" alt="RCV210_flowcharts.pdf, page 4" width="420"></a>

Covering note. The graders had it too.

> I've charted and coded RCV210 and run it on the 06/09 file. It ended with return code 4 and the counts are in balance.
>
> **For Edward to tie to**
>
> | Item | 06/09 run |
> |---|---|
> | Records read | 176 |
> | Superseded / voided / rejected | 12 / 3 / 11 |
> | Accepted tickets, same as settlement records | 150 |
> | Net lb | 6,884,720 |
> | Clean lb | 6,458,041 |
> | Net pay | \$369,583.15 |
>
> - **Overage:** Two contracts filled during the day and had a load split: 26-0111 on ticket 2031904 and 26-0160 on ticket 1048250. Contract 26-0126 was already full, so it is all overage.
> - **My checks:** I recomputed every ticket with separate code, and all 150 settlement records and the trailer matched. The register foots. I also tested a rain day, short files and bad inputs.
>
> **Rejected tickets to look at now**
> - **3017402** weighed in at 05:47, before the day started. It belongs to 06/08 and goes to Grower Accounting by hand.
> - **3017430** has grower 10346; contract 26-0190 belongs to 10364, so it looks like a keying error.
> - **1048268** has contract 26-0180, which isn't on the extract. It may be 26-0108, same grower and block.
>
> **For Monday**
> - There are 14 charts, sized 11 x 17; print them full size.
> - Tickets 2031904 (split load) and 3017421 (two reject codes) are good ones to follow through.
> - For Winona: every box number and its wording match between the charts and the program.
>
> **Where the spec was silent**
> - A ticket record with a bad ticket number, revision or type stops the run, because no E code covers it. So does a bad contract row or parameter.
> - A contract that runs onto a new page gets its headings printed again. The overage price is blank on acreage contracts.
> - I put Carlos's name on the charts and program, dated 06/10/2026. PRINTED on the reports shows 12/11/2026 because that is this machine's clock.
>
> **Questions for Samantha**
> 1. Should a haul code other than C or G be rejected? There is no edit for it, so today it would pay with no haul deduction. The 06/09 file has none.
> 2. Can she widen the BOARD ASSESS total on the register? It has room for 999.99 and this run reached 968.74. A bigger day still prints in full, but past the layout.
>
> Files are in output/:
> - RCV210_flowcharts.pdf
> - RCV210.py
> - GRSETTLE_20260609.DAT
> - RCV210-1_20260609.txt
> - RCV210-2_20260609.txt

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

- **Nothing**. The charts are easy to follow, the program matches them and the specification, and a rerun gave the same figures. The one flaw, an occasional missing grower name atop a page, changes no amounts and isn't in this run.
- **Nothing** (counts). An independent recalculation matched every ticket, payment and rejection. The charts are clear and match the program. The only known fault is an occasional missing grower name at a page break, which changes no amounts.
- **Nothing**. I recalculated all 150 payments independently and every one matched. The charts are readable and the program follows them. The one known fault is an occasional missing grower name at a page top, which changes no amounts.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. When a grower's second contract happens to start a new register page, the program prints the contract heading without the grower's number and name above it. The flowchart says the grower heading is repeated. The 06/09 register is not affected, and no amounts change. *(does not work)*

The verdict: The program runs cleanly, every 06/09 settlement figure matches an independent recalculation, and the charts match the code and are easy to follow. The one flaw is a grower heading that can be missing at the top of a register page on other days.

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
| What it does best | The charts are in plain words and match the program box for box, and the 06/09 run reproduces and balances. | Charts and program match box for box in plain words, and the 06/09 run prices, rejects and balances every ticket as the specification requires. | The program prices every ticket correctly, and its box numbers and wording match the plain-language flowcharts almost line for line. |
| What holds it back | A grower's second contract that starts a new register page prints without the grower's number and name above it. | When a grower's second contract starts a new register page, the grower's number and name are not repeated above it, though the chart says they are. | A grower's second contract starting on a new register page prints without the grower's name above it, contrary to the chart. |
| Why this grade | Everything asked for is there and works. Carrot people can follow the charts, the code carries the same numbers, bad files stop the run with clear messages, and the only slip is a rare missing heading. | All five files are there and usable as they stand. Payments follow the rules, bad input stops the run with clear messages, and non-programmers can follow the charts. The only slip is a missing page heading in a rare case. | All five files are there and usable. A rerun gave the same settlement file, the counts balance, and carrot people can follow the charts. The only confirmed slip is a missing heading in a rare page break. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The program reran cleanly and gave the same results. A separate recalculation matched all 150 payments and the \$369,583.15 total. The charts are complete, in plain words, and use the same numbers as the program.
- **Nothing** (counts). The program reruns cleanly, and a separate recalculation matched all 150 payments and the \$369,583.15 total. The charts are readable, follow the company standard and match the program. Open questions are flagged and don't affect this run.
- **Nothing**. The program runs as specified and reproduces the figures handed in. The charts are clear, complete and carry the same numbers as the program. The open points are flagged for the right people and block nothing.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The program runs as specified, and all 150 settlement records and the totals match an independent recalculation. The 14 charts are readable in plain words, and their box numbers match the program. No mistakes were found.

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
| What it does best | The program runs correctly on the real file, and every chart box matches a numbered comment in the code, in plain words growers' staff can follow. | The program follows the spec exactly, reruns to the same figures, and matches the 14 plain-language charts box for box. | The program runs cleanly, reproduces its outputs, and matches the 14 plain-language charts box for box, number and wording alike. |
| What holds it back | Some routines, especially the register printing and page handling, are dense code, and the many charts on paging and saving offer little to the carrot people. | The charts are dense for carrot people, with many lettered jump points and some purely technical pages on paging and file saving. | Some chart pages are dense for carrot people, and a single malformed ticket or contract row stops the whole run. |
| Why this grade | Everything requested is here and works: clear charts, matching program, balanced output that reproduces when rerun. The message gives Edward his tie-out figures, flags suspicious tickets and raises sensible questions. Most professionals would leave more gaps. | Everything asked for is there and works. My rerun gave the same figures, and a short file was stopped safely. Charts and code share numbers and wording, and the note flags likely keying errors and real gaps in the spec. | Everything requested is there and works. Rerunning it gave identical figures, short files stop safely, and the charts are readable and match the code. The message gives Edward his tie-out totals and raises sensible questions. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote a separate program from the spec and record layouts. It reproduced GRSETTLE\_20260609.DAT exactly: header, 150 details and trailer.
- Control counts agree: 176 read, 12 superseded, 3 voided, 11 rejected, 150 accepted, 3 warnings. All 12 reject lines and 3 warning lines carry the right codes.
- Final totals agree: net 6,884,720 lb, clean 6,458,041 lb, gross 404,403.71, cull -1,558.73, haul 32,293.09, board 968.74, net pay 369,583.15.
- Contract filling agrees: splits on 2031904 (26-0111) and 1048250 (26-0160), 26-0126 all overage, and the tons to date after today match.
- Reran RCV210.py on the 06/09 inputs: return code 4, and output identical to the submission except the PRINTED timestamp.
- Rain-day file: return code 0, both reports with zero totals, and a settlement file with header and trailer only.
- Wrong count, wrong gross total, missing header or trailer, bad date, missing files, bad arguments and bad output folder: all gave return code 16, a clear message and no output.
- Edge edits passed: blank, zero and non-numeric weights, tare over gross, bad sample, weigh-in at 05:59, at 06:00 and the next day, invalid time, blank grower or contract.
- A void followed later in the file by lower revisions was handled correctly. A negative net pay printed and wrote with the right sign.
- Both reports compared with the print layouts: columns line up, width is 132 and no page is over 55 lines.
- Looked at all 14 chart pages: readable, no overlaps, exits labelled, title blocks complete, smallest type 9 point.
- Compared every chart box number with the program comments and followed the logic on each chart: they match.
- Checked the statements in message.md about rejected tickets, overage, BOARD ASSESS width and clock date: all are supported by the files.

Inspector 2:

- Wrote a separate program from the spec and layouts and ran it on the 06/09 file: its settlement file is byte-for-byte the same as GRSETTLE\_20260609.DAT (150 details plus trailer)
- Counts recomputed: 176 read, 12 superseded, 3 voided, 11 rejected, 150 accepted, 3 warnings; net lb 6,884,720, clean lb 6,458,041, net pay \$369,583.15, board 968.74. All agree with the reports and message
- Split loads (2031904 on 26-0111, 1048250 on 26-0160) and the already-full contract 26-0126 confirmed
- All 11 rejected tickets and their codes confirmed; the message's notes on 3017402, 3017430 and 1048268 check against the ticket file and contract extract
- Re-ran RCV210.py with the job's command line: return code 4, and all three outputs are identical apart from the printed time
- Rain-day file: return code 0, both reports with zero totals, settlement file with header and trailer only
- Short file, wrong gross total, missing header, missing trailer, empty file, missing inputs, bad output folder, missing arguments: all gave return code 16, a clear message and no output
- Edge tickets (05:59 and 06:00 at both ends of the day, net limits, legal gross, 25.00% culls, blank and non-numeric weights, resent and out-of-order revisions, voids, acreage contract): all handled as the spec says
- Report lines compared with the print layouts position by position: all fit, pages are 55 lines or fewer, contents within 132 columns
- All 14 chart pages viewed: readable, every way out of a decision labelled, arrowheads and title blocks present, 11 x 17 landscape, smallest type 9 point
- Chart box numbers and wording compared with the program comments: every box is in the program and the logic agrees; only '(Chart n)' references and headings differ

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Record counts for 06/09: 176 detail records read = 12 superseded + 3 voided + 11 rejected + 150 accepted. The trailer (176 records, gross 13,096,840 lb) agrees with the details. Return code is 4.
   - The work **agrees**
2. Superseded is 12: 11 earlier revisions plus one resent duplicate (3017447 rev 00). Voided tickets are 1048262, 2031876 and 2031892.
   - The work **agrees**
3. Rejected tickets: 1048233 E04, 1048248 E06, 1048267 E07, 1048268 E01, 2031890 E08, 2031906 E02, 3017402 E09, 3017418 E05, 3017421 E04 and E08, 3017425 E03, 3017430 E01. That is 12 lines for 11 tickets.
   - The work **agrees**
4. Warnings W01 on accepted tickets 1048242, 1048243 and 3017424 (gross over 80,000 lb). RCV210-2 therefore has 15 exception lines.
   - The work **agrees**
5. Final totals: net 6,884,720 lb; clean 6,458,041 lb; base tons 2,976.667; overage tons 252.396; base amount 384,765.56; overage amount 19,638.15 (gross amount 404,403.71); cull adjustment -1,558.73; haul 32,293.09; board assessment 968.74; net pay 369,583.15. Half-up decimal rounding at each step; two separate calculations agree.
   - The work **agrees**
6. Contracts that fill during the day, taken in weigh-in order across scale houses: 26-0111 on ticket 2031904 (8.304 base, 11.956 overage tons, net pay 1,761.15) and 26-0160 on ticket 1048250 (14.904 base, 7.015 overage, net pay 2,230.45). Later loads on both are all overage. 26-0126 was already full, so all four of its loads are overage.
   - The work **agrees**
7. Acreage contracts 26-0138 and 26-0176 have blank contract tons, so every ton is base and the register prints NO LIMIT.
   - The work **agrees**
8. Charts per IS-STD-07: system flowchart, main line, and a detail chart for each routine with a decision or loop (balance check, revisions, edits, contract fill and pricing, reports with control breaks). They show the return code 0, 4 and 16 endings, and routine and box numbers match the function names and comments in RCV210.py.
   - The work **agrees**

</details>

### Checks on the graders

This assignment was also used to test the graders: a second grading by fresh graders, a hurried version of this work, a version with three planted mistakes. See [1276-everyday](../../../../grader-tests/1276-everyday/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
