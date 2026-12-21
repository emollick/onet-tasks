# Update the pipe storage billing program

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Warehousing Specialists](../README.md) › everyday assignment for O\*NET task 16120

> **O\*NET task:** Write new programs or modify existing programs to meet customer requirements, using current programming languages and technologies.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Modify a Python billing program so signed customers are charged storage by the age of their pipe, then run April 2026 for review and posting. |
|:---|:---|
| Employer (invented) | Carpenters Bayou Tubular Services, Houston, TX |
| To hand over | Updated Python program, April billing register workbook and invoice upload CSV |
| Time a person needs from scratch | **11 hours** (three estimates: 10, 11, 12) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#data-requests** | Monday, May 4, 2026
>
> **Kavita Marshall** 8:52 AM  
> morning. need you on the storage register ahead of everything else pls. Aged storage terms went live 4/1 and storage_register.py still bills everybody flat on month-end tons. April billing is sitting until it's changed
>
> **Barbara Shaw** 8:58 AM  
> Rules are in the Schedule B PDF. Who's on it and what they signed for is in storage_terms.csv. Not everybody starts 4/1, go by the dates. I'll keep adding customers to that file so the program needs to read it, please don't type them in. Anybody not on there stays flat exactly like today
>
> **Jacqueline Green** 9:03 AM  
> in close mtgs all day so quick list:
> - Register tab stays one row per customer/yard/item. Add ton-days and \$ for free / tier 1 / 2 / 3 on the right
> - if an aged customer had pipe here in April and it shipped before the 30th it still has to show
> - Summary: add flat or aged, and the minimum top-up in its own column, then the total
> - new tab listing every receipt behind the aged charges: receipt date, tons left at month end, ton-days by tier. Customers WILL argue
> - upload csv same columns same order or Sage chokes. New charge codes are in dim_charge_code
>
> **Kavita Marshall** 9:10 AM  
> also has to still run for old months. March needs to come back to the same dollars we billed, the March files are in there to check against. Db is last night's mart copy, Thuy's table notes are with it and have the upload layout. Keep the command line as is, plus whatever you need for the terms file
>
> send back:
> 1. updated storage_register.py
> 2. storage_register_2026-04.xlsx
> 3. storage_upload_2026-04.csv
>
> Jacqueline wants to look tomorrow and posts to Sage Weds am. thx, late for my 9:15

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Schedule\_B\_Aged\_Storage\_Terms.pdf](inputs/Schedule_B_Aged_Storage_Terms.pdf) · PDF, 6 KB
- [cbts\_mart.db](inputs/cbts_mart.db) · SQLite database, 716 KB
- [mart\_table\_notes.md](inputs/mart_table_notes.md) · text, 4 KB
- [storage\_register.py](inputs/storage_register.py) · Python code, 9 KB
- [storage\_register\_2026-03.xlsx](inputs/storage_register_2026-03.xlsx) · Excel workbook, 15 KB
- [storage\_terms.csv](inputs/storage_terms.csv) · CSV table, 1 KB
- [storage\_upload\_2026-03.csv](inputs/storage_upload_2026-03.csv) · CSV table, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [storage\_register.py](output/storage_register.py) · Python code, 26 KB
- [storage\_register\_2026-04.xlsx](output/storage_register_2026-04.xlsx) · Excel workbook, 29 KB
- [storage\_upload\_2026-04.csv](output/storage_upload_2026-04.csv) · CSV table, 5 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Kavita, the program now bills aged storage, and the April register and Sage upload are ready for Jacqueline. **April comes to \$28,268.04**: \$27,805.56 in storage plus \$462.48 in minimum top-ups. The old flat method would have given \$27,641.75.
>
> **Who is aged in April:** seven customers. Everyone else is flat, including Lone Mesa (starts 5/1) and Matagorda (starts 6/1).
>
> | Customer | Flat would have been | April aged | Change |
> |---|---|---|---|
> | 10118 Tres Cruces | 787.94 | 1,068.14 | +280.20 |
> | 10131 Gulf Meridian | 1,072.61 | 913.66 | -158.95 |
> | 10153 Sabine Crest | 2,130.35 | 1,846.37 | -283.98 |
> | 10160 Nueces Ridge | 1,691.04 | 1,859.43 | +168.39 |
> | 10166 Armistead | 1,231.63 | 1,822.54 | +590.91 |
> | 10197 Pinto Creek | 690.72 | 1,239.55 | +548.83 |
> | 10203 San Bernard | 1,000.52 | 481.41 | -519.11 |
>
> **What I checked**
> - **Old months:** the March upload matches the billed file exactly, and the March register and summary dollars match too. Every upload back to January 2023 is the same from the old and new programs.
> - **Schedule B:** the worked example comes out to the penny (\$72.50 + \$69.02 + \$108.48 = \$250.00).
> - **April:** I recalculated the aged lines a second way and they agree. The register, summary, receipts and upload all tie.
>
> **Jacqueline, when you review**
> - **Top-ups:** they are on Summary and in the upload, not on Register, so Register totals \$27,805.56. Three yards got one: 10118 yard 02, 10131 yard 02 and 10197 yard 03.
> - **Gulf Meridian yard 03:** it shows \$0.00 and has no upload line, because all of that pipe was still in its free days.
> - **Shipped before month end:** seven aged items show with zero tons. The rate column is blank on all aged rows because no single rate applies.
> - **Aged upload lines:** quantity is ton-days and rate is the monthly rate, per Thuy's layout. Quantity x rate won't equal the amount until you divide by 30.
> - **Receipts tab:** I added ticket, PO/AFE reference, age and the yard where the pipe was first received, to help with disputes. Pipe from before the mart started shows 12/31/2022 as its receipt date.
>
> **Running it:** the command line is the same, plus `--terms storage_terms.csv`. You can leave that off if the file is in the folder you run from.
>
> **Barbara, on the terms file:** the program reads it fresh each run. It stops with a message if the file is missing, dates overlap, a number is missing or unreadable, or an aged customer number isn't in the mart. If a name doesn't match its customer number, it prints a warning but still bills, so watch for lines starting with CHECK.
>
> Files are in output/:
> - storage_register.py
> - storage_register_2026-04.xlsx
> - storage_upload_2026-04.csv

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

- **Nothing**. I recalculated April's aged charges separately and they matched to the cent. March reproduces the billed file exactly. The tabs, minimum top-ups and accounting upload all follow the request.
- **Nothing** (counts). I recalculated every aged April charge separately and all matched to the cent. March reproduces exactly what was billed. The requested columns, the receipts tab and the accounting upload layout are all there, so billing can go ahead.
- **Nothing**. An independent recalculation matched every April aged storage charge, and the March upload file came back identical to what was billed. The register, summary, receipts list and upload file all follow the request.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The program bills April correctly at \$28,268.04, applying each customer's signed aged-storage terms, and still reproduces the March bill exactly. The workbook and Sage upload contain everything asked for, and a separate recalculation of the aged charges found no errors.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | April charges follow every contract rule, reconcile to month-end stock, and March's upload file comes back identical to what was billed. | Ages every receipt correctly through releases, transfers and recounts, and reproduces the billed March upload file exactly. | April aged charges match an independent recalculation at every yard, and March reruns to exactly the upload file already billed. |
| What holds it back | It comes with no short note on results, checks done or customers worth a look before posting to Sage. | No short note tells Billing how April compares with March, what was checked, or which rows and assumptions to look at first. | Nothing tells the reviewer in plain words what changed, which checks were run, or how to read rows with zero month-end tons. |
| Why this grade | I reran the program: April matches what was handed in and March matches the old bills exactly. Every requested column and tab is there, and it stops on bad terms data instead of misbilling. Only a cover note is missing. | The April bills follow the signed terms, March matches what was billed, and every requested column and tab is there. The program also stops on bad terms data. Many professionals would slip on at least one of these rules. | The bills are right to the cent, old months still reproduce, every requested column and tab is there, and the program stops on bad terms data. Many professionals would slip on at least one aging rule. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I reran the program: March matches what was billed to the cent, and April reproduces the files handed in. The charging rules follow the signed terms, every requested column and tab is there, and the upload keeps its layout.
- **Nothing** (counts). I reran the program and recalculated April's aged charges separately; every yard matched to the cent. March reproduces the billed upload exactly. All requested columns, tabs and upload codes are there, so Jacqueline can review and post.
- **Nothing**. An independent recalculation gave the same April charge for every aged customer and yard. March reproduces the billed files exactly, the upload follows Sage's layout, and every requested tab and column is there.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The updated program bills aged storage correctly: an independent recalculation of April matches at \$28,268.04, and March comes back to the dollars already billed. The register, receipts list and upload file agree with each other, and no mistakes were found.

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
| What it does best | Aged billing follows every contract rule, carries pipe history across renames and transfers, and still reproduces the March billing file exactly. | Every aged charge and top-up matches an independent recalculation, and old months still reproduce the billed uploads exactly. | It applies every aging, transfer, recount and minimum rule correctly, and March still reproduces the billed upload exactly. |
| What holds it back | The Receipts tab shows ton-days but no dollars or rates, so arguing customers must be walked back to the Register. | The register's 18 columns print very small, and top-ups appear only on the Summary, so the two tabs' totals differ. | The Receipts tab shows ton-days but no rates or dollars, so a customer dispute still means cross-checking the Register tab. |
| Why this grade | The program runs, March matches what was billed, and the April files can go to review as they are. It stops on bad terms data, and the message explains what changed for each customer. | The April bills are right to the cent and March matches what was billed. Everything requested is there, bad terms data stops the run, and the message shows each customer's change. Most professionals would miss a rule somewhere. | The program runs, matches March billing exactly and reproduces the April files. It handles the tricky contract rules, stops on bad terms data, and the message tells billing what to look at before posting. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt April aging from the movements with separate code (oldest first, transfers keep receipt date, voids out, renamed customers carried across): all 47 aged Register rows match on ton-days and dollars in every tier
- Aged total with top-ups comes to \$9,231.10 and the overall April total to \$28,268.04 (\$27,805.56 storage + \$462.48 top-ups), as stated
- Yard minimums: top-ups only at 10118/02 (219.04), 10131/02 (50.56) and 10197/03 (192.88); none at 10131/03 (all free) or 10203 (waived). Correct
- Receipts tab: every receipt's ton-days by tier and tons left match the rebuild, and it ties to Register
- Seven aged items that shipped before month end are shown with zero tons, as the message says
- Re-ran the program for April: the upload is byte-identical to the one handed in
- March: upload is byte-identical to the billed file; Register's original columns and Summary dollars match the March workbook
- January 2023 to March 2026: uploads from the old and new programs are identical
- Upload layout: column order, codes, units, GL accounts, descriptions, sort order, line numbers and no zero lines all agree with the table notes and dim\_charge\_code
- Schedule B worked example run through the program: \$72.50 + \$69.02 + \$108.48 = \$250.00
- Test May snapshot: Lone Mesa turns aged, Gulf Meridian drops to 30 free days, Matagorda stays flat, and the program divides by 31
- Terms file faults: missing file, overlapping dates, blank or bad number and unknown customer all stop the run; a name mismatch prints CHECK and still bills
- Message's customer table and the \$27,641.75 flat comparison recalculated: correct
- Viewed page images 1, 4 and 5 of the workbook: no overlapping or cut-off content that matters

Inspector 2:

- Wrote a separate April aging calculation from the raw movements (oldest first by receipt date, transfers keep their date, recounts, voids left out, customer versions joined on customer\_no). All aged upload lines matched on quantity and amount, totalling \$9,231.10.
- Reversed the same-day posting order (releases before receipts) as a sensitivity check. April aged charges did not change.
- Recalculated the April flat lines. All matched. The all-flat total is \$27,641.75 and the seven 'flat would have been' figures in the message are right.
- Upload total is \$28,268.04, which equals \$27,805.56 storage plus \$462.48 top-ups. Register, Summary and upload agree.
- Reran the submitted program for April. The upload is byte-identical and the workbook has the same values on all three tabs.
- Ran March 2026. The upload is byte-identical to the billed file and the first ten Register columns match the March workbook.
- Compared old and new programs for every month from January 2023 to March 2026. All uploads are identical.
- Loaded the Schedule B worked example into a test database. The program returned \$72.50, \$69.02 and \$108.48, total \$250.00.
- Built simulated May and June month-end data. Gulf Meridian moved to 30 free days in May, Lone Mesa became aged in May and Matagorda in June, as the terms file says.
- Checked terms dates. Seven customers are aged in April, and Lone Mesa and Matagorda stay flat.
- Checked aged items that shipped before month end. Seven show on Register with zero tons, as the message says.
- Checked the Receipts tab against the movements. Receipt dates, tons left and ton-days by tier agree with the Register totals, and transferred pipe keeps its original date and yard.
- Checked the upload layout against the table notes. Column order, sort order, units, GL accounts, descriptions, decimals and no zero lines are all correct.
- Ran without a terms file. The program stops with a clear message, as stated.
- Looked at page images of the Register, Summary and Receipts tabs. No overlaps or cut-off figures.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. April 2026 total to bill is \$28,268.04: flat storage \$19,036.94 + aged storage \$8,768.62 + yard minimum top-ups \$462.48. (Unmodified program gives \$27,641.75.)
   - The work **agrees**
2. Seven customers are on aged terms for April (10118, 10131, 10153, 10160, 10166, 10197, 10203), from the effective dates in storage\_terms.csv. 10140 (starts 5/1) and 10178 (starts 6/1) stay flat, and 10131 uses its April-only row with 60 free days.
   - The work **agrees**
3. Aged charges by tier: tier 1 \$3,450.48, tier 2 \$2,327.05, tier 3 \$2,991.09. Method: oldest-first by customer\_no / yard / item from non-void movements up to 4/30, receipt day = day 1, close-of-day tons, rate / 30, rounded once per item, yard and tier.
   - The work **agrees**
4. Customer totals with top-ups: 10118 \$1,068.14; 10131 \$913.66; 10153 \$1,846.37; 10160 \$1,859.43; 10166 \$1,822.54; 10197 \$1,239.55; 10203 \$481.41.
   - The work **agrees**
5. Yard minimum top-ups: 10118 yard 02 \$219.04 (charge \$30.96), 10131 yard 02 \$50.56 (charge \$199.44), 10197 yard 03 \$192.88 (charge \$57.12). None for 10131 yard 03, where all pipe is still in free days.
   - The work **agrees**
6. April 9 yard transfer for 10153 keeps its receipt dates: item C0958-4000-L80-BTC at yard 02 has ton-days of 3,363.990 tier 1, 1,620.816 tier 2 and 992.082 tier 3, and at yard 01 1,240.713 free, 2,894.997 tier 1, 2,920.692 tier 2 and 566.904 tier 3.
   - The work **agrees**
7. April Register has 116 rows: the 109 month-end balances plus 7 aged items that shipped out in April (for example 10118 yard 01 C0512-2000-P110-BTC). Upload has 48 lines: 15 STG100, 30 tier lines and 3 STG290. Layers at month end tie to fact\_month\_end\_inventory.
   - The work **agrees**
8. March 2026 rerun returns \$28,390.79 with 29 upload lines, matching the billed March files, because no aged terms were in effect.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
