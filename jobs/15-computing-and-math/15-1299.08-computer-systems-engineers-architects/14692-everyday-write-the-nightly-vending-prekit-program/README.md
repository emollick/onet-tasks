# Write the nightly vending prekit program

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Engineers/Architects](../README.md) › everyday assignment for O\*NET task 14692

> **O\*NET task:** Develop application-specific software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a program that reads vending machines' nightly counter reports, decides which machines need a stop, and prints warehouse pick sheets for the next day's routes. |
|:---|:---|
| Employer (invented) | Islais Refreshment Services, San Francisco, CA |
| To hand over | Zip of Python program, settings file, unit tests and three output files |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 17) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Systems Engineering  
> **From:** Silvia Abernathy, Systems Manager, Islais Refreshment Services  
> **Date:** Thursday, January 15, 2026  
> **Re:** Prekit program for the city routes (SYS-0412)
>
> Please write the prekit program. Dakota Valdez and Daniel Long have signed off on the rules, so this is ready to build.
>
> Every night our vending machines report their counters. The program reads that file, works out what each machine on the next day's routes needs, decides which ones are worth a stop, and prints pick sheets so Daniel's night crew can fill a set of totes per machine. Drivers currently guess from the truck.
>
> Attached:
>
> - `prekit_requirements.docx`: the rules, output layouts and how it has to run. Daniel worked one machine by hand in section 9; your numbers should match his.
> - `dex_field_guide.pdf`: Corvane's description of the poll file
> - `poll_20260114.dex`: last night's poll
> - `machines.csv`, `planogram.csv`, `last_service.csv`, `products.csv`: exports pulled to go with that poll
>
> Send back one file, `prekit.zip`, containing:
>
> - the Python source, with everything section 8 of the requirements asks for alongside it
> - `prekit.ini`
> - an `output` folder with the three files the program writes from last night's poll, for service today, January 15: `stops_20260115.csv`, `picks_20260115.csv` and `pick_sheets_20260115.xlsx`
>
> Daniel will print the pick sheets and walk the aisles with them, so they need to work on paper. Dakota will go through the stops file machine by machine.
>
> I need it by end of day Friday. First live run is Monday night, January 19, for Tuesday's routes.
>
> Silvia  
> silvia.abernathy@islaisrefreshment.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [dex\_field\_guide.pdf](inputs/dex_field_guide.pdf) · PDF, 6 KB
- [last\_service.csv](inputs/last_service.csv) · CSV table, 52 KB
- [machines.csv](inputs/machines.csv) · CSV table, 4 KB
- [planogram.csv](inputs/planogram.csv) · CSV table, 40 KB
- [poll\_20260114.dex](inputs/poll_20260114.dex) · DEX file, 107 KB
- [prekit\_requirements.docx](inputs/prekit_requirements.docx) · Word document, 41 KB
- [products.csv](inputs/products.csv) · CSV table, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [prekit.zip](output/prekit.zip) · ZIP archive, 70 KB

Covering note. The graders had it too.

> Silvia,
>
> `prekit.zip` is ready, with the program, `prekit.ini`, the unit tests and the three files for January 15. Asset 2176 matches Daniel's worked example column by column, and so does tote R3-10. I also recalculated every stop, pick and tote with a separate script, and everything agreed.
>
> **Last night's poll**
>
> 41 machines were due today: 23 SERVICE, 13 SKIP and 5 EXCEPTION. The drivers count the exceptions by hand:
>
> | Tote | Asset | Reason | What happened |
> |---|---|---|---|
> | R2-12 | 2153 | BAD_READ | The call dropped partway and there was no retry |
> | R3-04 | 2162 | NO_READ | The modem sent a stored read from January 11 |
> | R4-04 | 2188 | NO_BASELINE | Refurbished January 14; the handheld has not synced yet |
> | R4-07 | 2199 | NO_READ | Nothing came in |
> | R4-13 | 2214 | COUNTER_BACK | Nearly every counter is below last service, so the board was probably swapped or cleared |
>
> For Dakota:
> - **Near misses:** 2194 (34.9%) and 2123 (34.5%) are skips just under the 35% line.
> - **Unmapped selection:** 2124 has sold 9 from selection 160, which is not in the planogram.
> - **Strawberry Pop-Tarts:** they are out with no substitute, so they print as SHORT on 2116, 2181, 2189 and 2205.
>
> **Before Monday night**
> 1. Set the folders in `prekit.ini`. I didn't know your paths, so it looks for the poll and the four exports in a folder called `input` beside the program.
> 2. Run it once on the warehouse PC and print one route from Excel. I ran it on Python 3.12, but on Linux, and checked the pages in LibreOffice, not in Windows or Excel. The sheets come to 28 letter pages.
>
> Task Scheduler settings are in `--help`.
>
> **One question for Dakota and Daniel**
>
> Should a product change still count as a changeover if a par change follows it before the next service? As written, the rule compares only the last two planogram rows, so the driver would not be told to pull the old product. I kept the rule as signed, and the log warns when this happens. It does not affect these files.
>
> **Where the rules left room**
> - A need of 0 is flagged HOLD.
> - If a substitute is also out, the column is SHORT.
> - A SKU missing from `products.csv` is treated as OUT and logged.
>
> If you open the picks file by double-clicking, Excel shows selection 01 as 1. The file itself is correct.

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

- **Nothing**. The program runs and its own tests pass. An independent recalculation matched every stop decision and all 645 pick lines, including Daniel's hand-worked machine. The pick sheets print cleanly on letter paper.
- **Nothing** (counts). An independent recalculation matched every stop, pick and tote total, including Daniel's hand-worked machine. The program runs, its tests pass, missing files are handled properly, and the pick sheets print cleanly. Setting folder paths is normal installation.
- **Nothing**. The program runs, reproduces the delivered stop and pick files exactly, and matches Daniel's hand-worked machine. Pick sheet totals agree with the picks, the sheets print cleanly on letter paper, and bad input stops it safely.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The program runs, passes its own tests and matches the warehouse's hand-worked machine. An independent recalculation gave the same stops, picks and tote totals, and the pick sheets print cleanly on letter paper. No mistakes were found.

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
| What it does best | The program follows every rule, matches Daniel's hand-worked machine exactly, and prints clean, aisle-ready pick sheets with machine blocks kept whole. | It matches Daniel's hand-worked machine exactly and prints clean pick sheets that keep each machine's tote list whole on a page. | Every decision and pick for all 41 machines matched my independent recalculation, including Daniel's hand-worked machine. |
| What holds it back | Its readings of unclear rules sit at the end of the help text, so Silvia and Dakota could easily miss them. | Its readings of unclear rules, such as hidden changeovers, sit only in the help text and log, where Silvia may not see them. | Interpretations and data oddities sit in the help text and log, so Silvia gets no short summary of what to check before Monday. |
| Why this grade | I ran it and it reproduced the delivered stops and picks files exactly. All 44 tests pass, bad machine reads are caught and logged, failures leave no partial files, and the sheets print properly on letter paper. | I ran it: it reproduced both data files exactly, all 44 tests passed, and a missing poll stopped it cleanly. Bad reads, substitutions and changeovers are handled correctly, and the sheets are ready for the warehouse floor. | The program runs, reproduces its own files, and its numbers are right throughout. The sheets print cleanly on letter paper with machines kept whole, failures leave nothing half-written, and the tests pass. Few professionals would deliver it this clean. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The program runs, its tests pass, and a separate recalculation matched every stop and pick. Daniel's hand-worked machine matches and the sheets print cleanly. Setting folder paths and a trial print are normal installation steps.
- **Nothing** (counts). The program runs, and its results match both the warehouse's hand-worked example and my separate recalculation of every stop and pick. The sheets print cleanly. Setting folder paths and a trial print are normal installation steps, clearly explained.
- **Nothing**. The program runs, its tests pass, and rerunning it reproduces the stops and picks files exactly. It matches Daniel's worked machine, and the pick sheets print cleanly. Only normal setup, such as folder locations, remains.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The program runs and follows the signed rules. An independent recalculation matched every stop, pick and tote, including the hand-worked example. The pick sheets print cleanly on letter paper, and the covering message is accurate. Nothing was found wrong.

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
| What it does best | It applies every rule correctly, matches Daniel's worked example exactly, and prints clean pick sheets that keep each machine's block together. | The program follows every signed rule, matches Daniel's hand-worked machine exactly, and prints clean pick sheets the night crew can use. | The program follows every signed rule, matches Daniel's worked example exactly, and regenerates the delivered stops and picks files on a fresh run. |
| What holds it back | It was not tested on Windows or printed from Excel, so the warehouse must do that check before Monday. | It was not tried on Windows or in Excel, so a test run and print on the warehouse PC are still needed. | It was never run on Windows or printed from Excel, so paths and page breaks still need a check before Monday. |
| Why this grade | The program runs, reproduces its delivered stops and picks files, and handles bad reads, swaps and shortages correctly. The sheets work on paper, and the message flags the few open questions and remaining setup honestly. | I ran it: its 44 tests pass and the two data files came out identical. It handles bad machine reads correctly, the sheets print well, and the message flags exceptions and one real gap in the rules. | The program runs cleanly, its numbers match the hand-worked machine, and the pick sheets print clearly. Its 44 tests pass, and the cover note flags the exceptions and one real gap in the rules. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote a separate implementation of sections 3 to 6: all 41 stops agree on decision, reasons, depletion %, empties and days (23 SERVICE, 13 SKIP, 5 EXCEPTION)
- Compared all 645 rows of the picks file field by field with my own results: no differences
- Asset 2176 and tote R3-10 match Daniel's worked example
- Pick sheets: every tote quantity, selection list, bin, description, SHORT line and route pull total (cases and loose) agrees with my recalculation; bin order and last-stop-first order are correct
- Rendered the workbook in LibreOffice: 28 letter portrait pages, with route, date and page number on each; nothing cut off or overlapping
- Re-ran the program on the supplied files: exit 0, both CSVs byte-identical to those handed in, and the same workbook cell values
- Missing products.csv and missing poll file: the reason is logged, exit 1, no output written
- Repeat run for the same date replaces the files; --service-date works
- All 44 unit tests pass; they cover the reader and the fill rules
- Checked the message's claims (exception causes, near misses, 2124 selection 160 sold 9, SHORT machines, no effect from the changeover question): all hold

Inspector 2:

- Wrote my own DEX reader and rules from the requirements and guide: all 41 stops rows match (23 SERVICE, 13 SKIP, 5 EXCEPTION), including reasons, percentages, empties, days and the UNMAPPED note
- Compared all 645 picks rows with my own: no differences; flags are FILL 501, HOLD 103, SUB 27, CHANGE 10, SHORT 4
- Asset 2176 and tote R3-10 match Daniel's worked example in section 9
- Pick sheets: every tote quantity, selection list and note, and every pull-list total, case and loose split and bin order, matches my recalculation; blocks run last stop first and the foot lists are complete
- Rendered the workbook to PDF: 28 letter portrait pages as the message says, with route, date and page number on each, nothing cut off or overlapping
- Read checks: segment count, CRC, stale date, duplicate reads, dropped calls and serial fallback (2125, 2176) are all handled correctly
- Ran the program on the supplied inputs: exit 0, and both CSVs are byte-identical to those handed in; a second run replaces them cleanly
- Missing products file, missing poll, junk poll and corrupt planogram each gave exit 1 with a logged reason and left earlier output untouched
- The --service-date option works for January 16 (2204 comes out BAD\_READ), and changing depletion\_pct in prekit.ini changes the decisions as expected
- All 44 unit tests pass; they cover the reader and the fill rules
- Claims in the message (near misses, 2124 selection 160 sold 9, Pop-Tarts SHORT on four machines, exception causes, no hidden changeovers in this data) all check out

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The poll holds 53 reads. Three fail their checks: 2153 and one of two reads for 2181 are cut off, and 2204 has a wrong G85 value. 2162's read is sound but dated 11 January. 2158 and 2208 each have two good reads, and the later one is used.
   - The work **agrees**
2. 41 active machines are scheduled for Thursday 15 January: 23 SERVICE, 13 SKIP, 5 EXCEPTION (2128 is in the shop and left out).
   - The work **agrees**
3. SERVICE machines: R1 2101, 2104, 2113, 2116, 2119, 2122, 2124; R2 2132, 2135, 2138, 2146; R3 2155, 2161, 2175, 2176, 2179, 2180; R4 2181, 2182, 2187, 2189, 2205, 2208. From 35% depletion, 3 empties or max\_days. 2194 is a SKIP at 34.9% and 2123 at 34.5%.
   - The work **agrees**
4. Exceptions: 2153 BAD\_READ, 2162 NO\_READ (stale date), 2199 NO\_READ (nothing sent), 2188 NO\_BASELINE, 2214 COUNTER\_BACK.
   - The work **agrees**
5. picks file: 645 column rows, flagged 501 FILL, 103 HOLD, 27 SUB, 10 CHANGE, 4 SHORT. pick\_qty totals 5,161 units. The four SHORT rows are all SKU 30156 (2116, 2181, 2189, 2205). Par-only rows on 2132 and 2182 selection 08 are FILL, not CHANGE.
   - The work **agrees**
6. Units on the pick sheets after rounding each machine's SKU total up to pick\_unit: R1 1,910, R2 885, R3 1,439, R4 1,322; total 5,556.
   - The work **agrees**
7. Asset 2176 matches the hand-worked example: need 185 of par 426, 43.4%, with tote R3-10 holding 228 units after rounding.
   - The work **agrees**
8. Asset 2124 is serviced and carries the note UNMAPPED 160 with 9 vends, because selection 160 is not in its planogram.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
