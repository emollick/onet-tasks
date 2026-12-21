# Specify inputs and distribution for service-level reports

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Analysts](../README.md) › everyday assignment for O\*NET task 3484

> **O\*NET task:** Specify inputs accessed by the system and plan the distribution and use of the results.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Complete a grocery wholesaler's system form specifying every data input for four daily shortage reports, plus who receives each report, how, when and why. |
|:---|:---|
| Employer (invented) | Old Trace Wholesale Grocery Co., Jackson, MS |
| To hand over | Excel workbook (completed input and output distribution specification form) |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 18) |
| Left for a person after the AI | **20 minutes**, so 97.9% of a person's time is saved (three judges: 19 minutes, 20 minutes, 20 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Opal Butler <obutler@oldtracegrocery.com>  
> **To:** Timothy Rivera <trivera@oldtracegrocery.com>  
> **Date:** Monday, January 12, 2026, 8:47 AM  
> **Subject:** Daily Service Level: what goes in, who gets what
>
> Hi Timothy,
>
> Hope Hattiesburg went well Thursday! You missed a lively meeting. We finally got everyone in one room about the Daily Service Level reports, and nobody threw anything.
>
> So, the thing I need from you: the IS-214 for DSL. Every input the system reads, down to the field, for all four reports, and then who gets each report, how, when, and what they do with it. Graciela will build straight from it and Carol will set up the jobs and the distribution from it, so please fill it in all the way and don't leave them guessing.
>
> What's attached:
>
> - my notes from Thursday (I cleaned them up, mostly)
> - Nicole's mockups of the four reports
> - Carol's listing of the PRODDTA files and fields
> - Pamela's layout for the ship confirm file, plus the first 400 lines of Friday's DC01 file with the trailer stuck on the end
> - the night job log since December 8, so you can see when things really finish
> - the report directory, mailboxes and printers
> - a blank IS-214
>
> Oh, and Kimberly has already asked me twice whether 5:30 is realistic. Please work the run schedule out from the log and not from what people said in the meeting.
>
> Send me back the one Excel workbook, the IS-214 filled in (.xlsx). No cover memo needed. If you had to assume something or somebody has to decide something, that's what Section 6 is for. I'd like it by end of day Wednesday, because you, me, Graciela and Carol are walking through it Thursday at 10. I'll bring the good coffee.
>
> Thanks so much!  
> Opal

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DSL\_meeting\_notes\_2026-01-08.docx](inputs/DSL_meeting_notes_2026-01-08.docx) · Word document, 38 KB
- [DSL\_report\_mockups.xlsx](inputs/DSL_report_mockups.xlsx) · Excel workbook, 14 KB
- [IS-214\_input\_output\_spec\_form.xlsx](inputs/IS-214_input_output_spec_form.xlsx) · Excel workbook, 15 KB
- [PRODDTA\_file\_and\_field\_listing.xlsx](inputs/PRODDTA_file_and_field_listing.xlsx) · Excel workbook, 13 KB
- [SHPCNF\_DC01\_20260109\_first400.csv](inputs/SHPCNF_DC01_20260109_first400.csv) · CSV table, 39 KB
- [WMS\_ship\_confirm\_layout.pdf](inputs/WMS_ship_confirm_layout.pdf) · PDF, 6 KB
- [night\_job\_log\_2025-12-08\_to\_2026-01-10.csv](inputs/night_job_log_2025-12-08_to_2026-01-10.csv) · CSV table, 31 KB
- [report\_directory.xlsx](inputs/report_directory.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [IS-214\_DSL\_Daily\_Service\_Level.xlsx](output/IS-214_DSL_Daily_Service_Level.xlsx) · Excel workbook, 39 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Opal,
>
> The IS-214 for DSL is filled in and ready for Thursday at 10. All six sections are complete, covering 16 inputs, every report column, every recipient and the run schedule.
>
> **Is 5:30 realistic? Yes, as long as SL-1 and SL-4 start as soon as the DC01 ship confirm job finishes.** I ran Graciela's run times against all 28 ship days in the log:
>
> | Report | Needed by | Normal night | Latest night | Nights on time |
> |---|---|---|---|---|
> | SL-1 | 5:30 | 4:48 | 5:41 (12/23) | 27 of 28 |
> | SL-4 | 5:30 | 4:50 | 5:43 (12/23) | 27 of 28 |
> | SL-3 | 6:15 | 5:34 | 5:56 (12/16) | 28 of 28 |
> | SL-2 | 6:30 | 5:41 | 6:03 (12/16) | 28 of 28 |
>
> - **Shipped quantities:** these have to come from the ship confirm files. Invoicing normally finishes at 6:47, so using Nicole's current sources would miss every deadline.
> - **Run times:** Graciela timed them on one day only. They should be timed again at night, because SL-2 and SL-3 will run alongside invoicing.
>
> **Please settle these on Thursday or soon after** (the full list is in Section 6):
> 1. Is Kimberly all right with missing 5:30 on a night like 12/23, if she gets the 5:15 "running late" message?
> 2. Who do the operators call at 4:45 AM if a file is bad or a program fails? Nobody who could fix it is listed as working then.
> 3. Do overnight receipts reach on hand before SL-3 runs? If not, reps could tell stores "No date - call buyer" about product already in the building.
> 4. What should SL-3 say when the next PO date has already passed? I kept the rule from the meeting, so it would print the old date.
> 5. Carol needs to give Graciela the layout of the report distribution table, which isn't in her listing.
>
> **What I added:**
> - The "running late" message is listed as its own output, SL-5.
> - There are three small files for the system to keep. Graciela and Carol should check the names.
> - The operators' calls to the shipping offices are marked "Phone", which isn't a method code on the form.
>
> The approval signatures are blank for you, Nicole and Carol.
>
> The file is `output/IS-214_DSL_Daily_Service_Level.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 2 | 1 |
| Without it | 15 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Every report, field, recipient and job time is filled in, and the times I checked match the job log. The remaining slips are small, sit in rare cases, and can be settled at Thursday's walkthrough.
- **Nothing** (the middle answer). Every section is filled in, and the job finish times I checked match the log. The confirmed slips are small, affect rare cases or are already covered by remarks, and can be settled at Thursday's walkthrough.
- **Nothing**. Every section is filled in, the run times match the job log, and open questions are named with who decides. The remaining slips affect rare cases, would not mislead the builders, and can be settled in Thursday's walkthrough.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. In the run schedule's failure instructions for SL-1, SL-4 and SL-2, tell operators to write and send the late message themselves, naming the late report and its recipients.
- **15 minutes** (counts). In the run schedule's failure steps for SL-1, SL-4 and SL-2, have operators send the late notice themselves, or define a forced send, with wording naming the late report.
- **15 minutes**. In the run schedule's failure instructions for SL-1, SL-4 and SL-2, tell operators to write and send the late message themselves, or specify a forced send that skips the test.

**Confirmed mistakes**

Mistakes that matter:

1. If a report job fails and SL-1, SL-4 or SL-2 will be late, operators are told to run the late-notice job by hand. Its built-in test would be false then, so nothing is sent. It needs a forced send, or operators must write the message themselves. *(does not work)*

Slips that would do no harm:

1. Two rules are given for an unknown shortage reason code on the warehouse report SL-4. The input list says treat it as code 90; the field map says print the code as received with 'NOT IN TABLE'. One rule should be stated. *(reasoning or advice)*
2. The spec says to load 68 address rows, but two are repeats: buyer 120 and territory 07 each appear twice for the second late notice. Loaded as written, they could get it twice, against the spec's own one-message rule. Only 66 are distinct. *(fact or figure)*

The verdict: A thorough, accurate specification: data sources, calculations, recipients and run times hold up against the files and job log, and it answers the 5:30 question. Its one serious fault is that the by-hand late notice would send nothing when a report job fails.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It avoids fields that are not posted in time and builds a run schedule from the log that answers the 5:30 question with evidence. | It maps every report column to the right source field and proves from the job log that 5:30 works on 27 of 28 nights. | It traces every report column to a source available in time, and builds the schedule from the actual log, answering whether 5:30 is realistic. |
| What holds it back | When a report job fails, operators are told to run a late-notice job whose own test would stop it sending anything. | The fallback for a failed report job tells operators to run a late-notice job whose own test would stop it sending anything. | The hand-run late notice after a report job fails would send nothing, because its built-in test looks only for other problems. |
| Why this grade | The programmer and operations lead could build from this almost unaided. It catches timing, unit and item-number traps most analysts would miss. The faulty late-notice fallback matters only on rare failures and is easily fixed at Thursday's walkthrough. | The programmer and operations lead could build from this. It avoids the traps in the source files, its run times match the log, and it raises real open questions. The late-notice flaw is rare and easily fixed at Thursday's walkthrough. | The form is filled in completely, avoids the traps in the source files, and gives the programmer and operations enough to build from. The late-notice flaw affects only rare failures and is easily fixed at Thursday's walkthrough. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **19 minutes**. The form is complete, the timings come from the log, and open questions are flagged. But the programmer and operators build straight from it, and two instructions would give wrong buyer figures or leave people untold about a failure.
  - Give the hand-run "running late" jobs a forced send with suitable wording, and update the failure instructions, so people are told when a report program fails. (15 minutes)
  - Correct the input section so the buyer report reads every order line for a short item, not just the short lines, matching the field map. (4 minutes)
- **20 minutes** (counts). The form is complete, the schedule comes from the log, and open questions are flagged. But the programmer builds straight from it, and two instructions could produce wrong buyer figures or a warning that never goes out.
  - Correct the input section so the buyer report reads every order line for a short item, not just the short lines, matching the field map. (5 minutes)
  - Give the "running late" jobs a forced send with suitable wording, so operators running them after a report program fails actually alert people. (15 minutes)
- **20 minutes**. The form is complete, its schedule comes from the job log, and it is ready for the walkthrough. But it will be built from directly, and two instructions would cause wrong buyer figures or an unsent failure warning.
  - Give the hand-run "running late" jobs a forced send, with wording that fits a failed report, and update the schedule and message rows to match. (15 minutes)
  - Correct the input section so the buyer report reads every order line for a short item, not only the short lines, matching the field map. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The input section says the buyer report (SL-2) reads only order lines that were short. The field map says its ordered and shipped cases must cover every line for the item. Built from the first instruction, both figures would come out too low. *(reasoning or advice)*
2. If a report program fails, operators are told to run the "running late" job by hand. As specified, that job sends only when warehouse files are late or a step has not started, so nobody would be told. It needs a forced send and suitable wording. *(does not work)*

Slips that would do no harm:

1. For an unknown shortage reason code on the warehouse report (SL-4), one section says treat it as code 90. Another says print the code with "NOT IN TABLE", or "??" if blank. The form should give one rule; the case should be rare. *(reasoning or advice)*

The verdict: A thorough, nearly build-ready specification: sources, recipients and run times match the files, and the 5:30 answer is sound. Two instructions need fixing first: which order lines the buyer report reads, and how late notices go out when a report program fails.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It works out from the job log that 5:30 is achievable, and sources shipped quantities from the warehouse files because invoicing finishes too late. | It catches that invoicing finishes too late, sources shipped quantities from warehouse files, and proves the 5:30 deadline night by night from the log. | It works out from the job log that shipped quantities must come from the ship confirm files, and proves 5:30 is achievable on 27 of 28 nights. |
| What holds it back | The input section contradicts the field map on which lines the buyer report reads, and the failed-program fallback would not actually send a late notice. | Two instructions contradict or fail: which lines the buyer report reads, and a manual late message that would not send after a program failure. | Two instructions conflict with the rest of the form: which lines the buyer report reads, and how operators send a late notice after a program failure. |
| Why this grade | Every input, report column, recipient and job step is filled in, and the timings checked against the log hold. The two real mistakes are quick fixes at Thursday's walkthrough. Most professionals would miss more than this. | Every section is filled in to buildable detail, the hidden traps in the files are caught, and open decisions have owners. The two real errors are small fixes likely to surface at Thursday's walkthrough. | Every input, column, recipient and job step is filled in, and the main traps in the source files are avoided. The two contradictions are real but quick to fix at Thursday's walkthrough, and most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed the median and latest finish of every job in the night log (28 ship days). The WMSSHP01, WMSSHP02, INVRELF, POAPPT, INVOICE, ORDCLOSE, ITMSYNC and CUSSYNC times and dates all match Sections 1 and 5.
- Recomputed the SL-1 to SL-4 finishes night by night using Graciela's run times. The 27 of 28 and 28 of 28 results, the latest times (5:41, 5:43, 5:56, 6:03) and the last-start times are all right.
- Checked the source fields, types and lengths in the field map against the PRODDTA listing and WMS-IF-07. No wrong field or length found.
- Compared the output columns with Nicole's mockups. Every column is mapped, in print order.
- Checked the business rules: scratches and partial allocations, eaches to cases, main reason, SL-3 wording, on hand less hold, next PO, lost sales and month to date. All agree with the notes.
- Checked recipients, mailboxes, printers, vacant desks (130 to buyer120, 08 to terr07), methods and class. All match the directory. The 68-row count is right (70 rows less 2 phone calls).
- Parsed the sample ship confirm: 400 D records, 16 short tasks and 39 units short. The SL-4 length estimate in Section 6 is reasonable.
- Walked the run schedule through failure cases. The by-hand late message does not work as specified.
- Compared the missing-value rules between sections. The unknown reason code rule conflicts for SL-4.
- Rendered all 14 pages and viewed Sections 1, 2, 5 and 6. No cut-off or overlapping text seen.

Inspector 2:

- Recalculated the run schedule from the night job log: medians, latest nights, 27 of 28 for SL-1 and SL-4, 28 of 28 for SL-3 and SL-2, and the last-start times. All agree with the workbook and the message.
- Checked every PRODDTA field name, type and length in Sections 1 and 2 against Carol's listing. No mismatches.
- Compared the ship confirm fields, reason codes, SL-3 wording and check-digit rule with the WMS layout and the sample file. All correct; the sample has 400 D records and 16 shorts, as stated.
- Compared all mockup columns with the field map, in print order. All are present.
- Checked Section 4 positions, mailboxes, printers and vacancy cover against the report directory. All match, and the 68 RPTDSTP rows agree once the two phone rows are taken out.
- Checked classes, retention, file names and house rules against the Codes sheet. Nothing wrong; the judgement calls are disclosed in Section 6.
- Compared the input selections in Section 1 with the calculation rules in Section 2. Found one contradiction, on IN-16 for SL-2.
- Walked the failure instructions in Section 5 through the stated conditions of DSL910 and DSL920. The manual late-message fallback does not work.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Shipped quantity must come from the WMS ship confirm files: the sum of QTY\_PICKED by order and line, because a line can have several D records. ORDDTLP.ODQSHP cannot be used: it is posted by INVOICE, which finished no earlier than 6:40 AM in the log. ODCOST and ODEXTP have the same problem, so SL-2 cost uses ITMMSTP.IMCOST and SL-1 lost sales uses ODPRIC.
   - The work **agrees**
2. The base population is ORDDTLP joined to ORDHDRP with OHSHDT = ship date, OHTYPE R or A and ODSTAT not X, left-joined to the ship confirm. Short at order close = ODQORD - ODQALC (reason 00); these quantities never appear in the WMS file. Short in warehouse = sum of QTY\_SHORT. SL-4 uses WMS shorts only.
   - The work **agrees**
3. Inputs: two ship confirm files a night (DC01, DC02) and nine required PRODDTA files: ORDHDRP, ORDDTLP, ITMMSTP, VENMSTP, DPTTBLP, CUSMSTP, INVBALP, POHDRP, PODTLP. TERTBLP is optional, for the territory name in the SL-3 heading. Also the distribution table ISCTL/RPTDSTP and a new daily totals history file. ROUMSTP, INVHSTP and ITMDLSP are not needed. The field map covers 58 columns: SL-1 12, SL-2 16, SL-3 15, SL-4 15.
   - The work **agrees**
4. Conversions: WMS ITEM\_NO is 7 digits with a check digit, so drop the last digit to match IMITEM (6,0). Zero-filled ORDER\_NO and LINE\_NO convert to packed 9,0 and 5,0. YYYYMMDD converts to CYYMMDD (20260109 = 1260109). EA quantities divide by IMPACK for cases on SL-1 and SL-2; SL-3 and SL-4 stay in the order unit.
   - The work **agrees**
5. On hand = IBOH - IBHOLD after INVRELF. Next PO = earliest PO for the item and DC with PHSTAT O or P and PDQORD - PDQRCV > 0, dated PHAPDT if not 0, otherwise PHDUDT, read after POAPPT.
   - The work **agrees**
6. The run needs two steps. Step A (match, SL-1, SL-4; 5+1+2 = 8 min) starts when WMSSHP01 and WMSSHP02 are both complete: normal (median) start 4:42, finish about 4:50; latest start 5:34, finish 5:42 (12/23). It meets 5:30 on 27 of 28 ship days. A single run after all inputs (20 min) would finish between 5:42 and 6:11 and miss 5:30 every day.
   - The work **agrees**
7. Step B (SL-2, SL-3; 7+5 = 12 min) starts when INVRELF and POAPPT are both complete and step A is done: normal (median) start 5:28, finish about 5:40; latest start 5:51 after the 12/16 POAPPT rerun, finish 6:03. It meets 6:15 for SL-3 and 6:30 for SL-2 on all 28 ship days. Late notices go at 5:15 for step A and 6:00 for step B.
   - The work **agrees**
8. Distribution is 34 output/position rows: SL-1 6; SL-2 9 (8 buyer codes plus the Director of Procurement; code 130 goes to buyer120, so 7 buyer mailboxes); SL-3 14 (12 territories plus the Director of Sales and the service desk; 08 goes to terr07, so 11 rep mailboxes); SL-4 5 (printers DC01SHIP1 and DC02SHIP1, two inventory control leads, WMS Administrator). SL-2 shows cost, so it is class 3, kept 13 months, restricted folder, no shared printer. The others are class 2, stored copies kept 35 days. Month to date needs DSL's own daily totals, kept 25 months, because ship confirm files are deleted after 14 days.
   - The work **differs, and the work is right**: All 34 rows match; SL-1 kept 25 months, a defensible reading of the code, disclosed for decision in Section 6.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
