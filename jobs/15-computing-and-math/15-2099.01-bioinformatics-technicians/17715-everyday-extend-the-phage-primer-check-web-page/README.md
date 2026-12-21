# Extend the phage Primer Check web page

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Bioinformatics Technicians](../README.md) › everyday assignment for O\*NET task 17715

> **O\*NET task:** Extend existing software programs, web-based interactive tools, or database queries as sequence management and analysis needs evolve.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Extend a one-sequence primer-checking web page to test a customer's whole phage sequence set against its full primer list, and supply the exported results. |
|:---|:---|
| Employer (invented) | La Baye Foods, Cultures & Enzymes Division, Green Bay, WI |
| To hand over | Extended single-file web page (HTML) and exported results file (CSV) |
| Time a person needs from scratch | **18 hours** (three estimates: 18, 18, 20) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Zachary Payne, Customer Technical Services <zpayne@labayefoods.com>  
> **To:** Svetlana Riley, Bioinformatics <sriley@labayefoods.com>  
> **Date:** Tuesday, May 12, 2026  
> **Subject:** FW: Request to extend the Primer Check page
>
> Svetlana, we have agreed to this. Judith's three files are in the inputs folder with version 1.4, Walter's maintenance notes and the control set. Please send me the new page and the CSV, and I will forward them.
>
> Zachary
>
> ---
>
> Dear Mr. Payne,
>
> Our laboratory uses your Primer Check page to confirm that our PCR primers will detect the phages found in our whey. We now sequence every isolate, and checking one pair against one sequence at a time is no longer practical. We respectfully request that the page be extended to:
>
> 1. Load our contig file (FASTA) and primer list (CSV) and check every pair against every contig in one run.
> 2. Accept degenerate primers (IUPAC codes, and I for inosine, treated as N).
> 3. Find products in either orientation, and across the ends of contigs marked circular=true.
> 4. Allow mismatches. The user should set the maximum per primer (normally 2) and the number of bases at the 3' end where none is allowed (normally 3). Any contig letter other than A, C, G or T counts as a mismatch.
> 5. Report every product within your size limit, not only the first.
> 6. Show a grid of contigs against primer pairs with the product sizes. Clicking a result should show the positions, mismatches and product sequence, with the primer sites marked.
> 7. Export the results as CSV in the enclosed layout for our LIMS.
>
> Ms. Fontenot's bench staff use the single-pair entry daily, so please keep it on the page, working as it does now.
>
> Please return the extended page as a single HTML file, together with the CSV it exports for the enclosed April contigs and primer list at the normal settings.
>
> Sincerely,
>
> Judith Chapman  
> Director of Technical Services  
> Kettle Ridge Cheese Company, Plymouth, Wisconsin

Files that came with it ([all of them as text](inputs-as-text.md)):

- [KR\_LIMS\_layout\_PCR-07.xlsx](inputs/KR_LIMS_layout_PCR-07.xlsx) · Excel workbook, 8 KB
- [KR\_contigs\_2026-04.fasta](inputs/KR_contigs_2026-04.fasta) · FASTA file, 743 KB
- [KR\_primer\_list.csv](inputs/KR_primer_list.csv) · CSV table, 1 KB
- [control\_set.fasta](inputs/control_set.fasta) · FASTA file, 13 KB
- [primer\_check\_maintenance\_notes.txt](inputs/primer_check_maintenance_notes.txt) · text, 2 KB
- [primer\_check\_v1.4.html](inputs/primer_check_v1.4.html) · web page, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PCR07\_KR\_contigs\_2026-04.csv](output/PCR07_KR_contigs_2026-04.csv) · CSV table, 19 KB
- [primer\_check\_v1.5.html](output/primer_check_v1.5.html) · web page, 40 KB

primer\_check\_v1.5.html:

<a href="preview/1.webp"><img src="preview/1.webp" alt="primer_check_v1.5.html, page 1" width="420"></a>

Covering note. The graders had it too.

> Zachary,
>
> The extended page, version 1.5, and the CSV for Kettle Ridge's April contigs are ready to forward. The page covers all seven of Judith's points.
>
> **April results (2 mismatches, 3 bases at the 3' end)**
> - 26 contigs against 9 pairs gave 46 products. Of these, 44 are within the size windows.
> - The two outside their windows are STR-VR2 on KR-2604-021_c01 (803 bp) and a second C2-A product on KR-2604-025_c01 (728 bp).
> - The CSV has 236 rows: the 46 products, plus 190 rows for combinations with no product.
>
> **Points Judith may ask about**
> - **Pair 936-A:** it finds only 4 of the 8 contigs where 936-D finds a product. It misses KR-2604-009_c01, 011_c01, 015_c01 and 020_c01.
> - **Pair P335-A:** it misses 2 of the 4 contigs that P335-D finds (018_c01 and 030_c01).
> - **Pair PAC-A:** it misses 031_c01.
> - **Why these are missed:** in all seven, the primer sites are there but have a mismatch in the last three bases or more than two mismatches. These results come from sequence only, not from the bench.
> - **KR-2604-014_c02** (6,513 bp, circular) gives no product with any pair.
>
> **Checks**
> - The three control fragments give the sizes and positions in Walter's notes.
> - The single-pair entry gave the same results as version 1.4 in 224 side-by-side checks.
> - The CSV matches a separate calculation I wrote to check it.
> - I tested in Chrome only, so please open the page once in Edge before it goes to the portal.
>
> **What to know before you forward it**
> - **Single-pair entry:** it still takes only A, C, G and T and needs an exact match, as Judith asked. It can therefore show no product where the contig file check finds one; Help explains this. The only change is that pasting several sequences now gives a message pointing to the new section.
> - **Size limit:** I took "your size limit" as the page's 2,000 bp. Products outside a pair's own window are still listed and marked N.
> - **Not reported:** products made by one primer acting at both ends, and products where the two primer sites overlap.
> - **Mismatch settings:** Kettle Ridge's layout has no column for them, so their lab should note any change from 2 and 3.
> - **Other customers:** the export uses Kettle Ridge's PCR-07 layout and file name. Their company name does not appear on the page.
> - **Change log:** the entry is dated 12 May 2026 with Svetlana's initials (SR). Please correct it if the release date differs.
>
> Files are in output/:
> - primer_check_v1.5.html
> - PCR07_KR_contigs_2026-04.csv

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

- **Nothing**. The page does all seven things asked, and the old single-check still gives the known control results. A separate recalculation matched every row of the exported results file, which follows the laboratory's layout.
- **Nothing** (counts). The page does everything the customer asked. A separate calculation reproduced its results file exactly, the in-house control checks gave the expected answers, and the daily single-pair check still works as before.
- **Nothing**. The page does everything the customer asked, and the old single check still gives its known results. A separate recalculation matched every row of the results file, and the page exports that same file.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The page does everything the customer asked and keeps the single-pair check working as before. Its exported results match a separate search of the same files row for row and follow the required layout. No mistakes were found.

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
| What it does best | Every row of the exported results matched an independent recalculation, including products spanning circular ends, reverse orientation, duplicates and mismatch counts. | The exported results matched an independent recalculation on all 236 rows, including reversed products, products across circular ends and multiple products. | The exported CSV matches an independent recalculation byte for byte, including circular contigs, reverse orientation, multiple products and the laboratory's exact file layout. |
| What holds it back | No short covering note tells Zachary what was tested or flags findings, such as products outside the expected size window. | No short cover note tells Zachary what was tested or points out the two products outside their expected size window. | It comes without a short note reporting the control-set check or pointing out notable April results, such as products outside the expected size. |
| Why this grade | All seven requests work in the browser, the CSV matches my independent check exactly, and the old single-pair tool still gives its control results. Help, error messages and mismatch details go beyond usual professional work. | Everything requested works when run, the results file is correct and in the customer's layout, and the daily single-check tool still gives its known control results. Help text and error messages are unusually thorough. | All seven requested functions are built, the daily single-pair check is kept, and the results file is exactly right. Help text, plain error messages and house rules are handled more carefully than most professionals would manage. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The page does all seven things the customer asked for and keeps the old single check. I recalculated the results file independently and every row matched, and the page exports that same file.
- **Nothing** (counts). The page does all seven things the customer asked for and keeps the old single check. I recalculated all 236 result rows independently and they matched exactly; the page exports the same file in the required layout.
- **Nothing**. The page does all seven things asked and keeps the old single check unchanged. A separate recalculation matched all 236 result rows, and the page exports exactly the file supplied. It can be forwarded now.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The page does everything the customer asked for, and the daily single-pair check still gives the control results. A fresh, separate search matched all 236 rows of the results file, and no mistakes were found.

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
| What it does best | Every product, position and mismatch count in the April CSV matches an independent recalculation, and the page regenerates that file exactly. | Every product across all 26 contigs is correct, including reverse-strand and end-crossing ones, and the page exports exactly the CSV that was delivered. | All 46 products match an independent recalculation, including those crossing circular ends, and the page re-exports the delivered CSV exactly. |
| What holds it back | It was tested only in Chrome although Edge is also required, and the covering message is rather dense for a customer-service reader. | It was tested only in Chrome, so someone must still open it in Edge before release. | It was tested in Chrome only, so someone must still open it in Edge before release. |
| Why this grade | All seven requests work, the old single-pair check still gives its control results, and the export matches the lab's layout exactly. Help and error messages are thorough, and the note flags useful findings and limits honestly. | I recalculated all 236 result rows independently and they matched exactly. All seven requests work, the daily-use entry is preserved, Help is thorough, and the covering note flags the primer pairs that miss phages. | The page does all seven things asked, keeps the daily single-check tool unchanged, and follows the house rules. Its results proved correct when recalculated, and the message flags which primers miss phages. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote an independent in-silico PCR search for the April contigs and primer list at 2 mismatches and 3 bases at the 3' end: its CSV is byte-identical to the submitted CSV (236 rows, 46 products, 44 in window).
- Checked the CSV against layout PCR-07: column names and order, row order, empty fields, quoting, CRLF line ends, no byte order mark and file name are all correct.
- Ran the page in Chromium with the two customer files: no script errors or web requests, and the exported CSV is byte-identical to the one submitted.
- Compared the page's search functions with a brute-force search on 3,000 random cases (linear and circular, both strands, degenerate primers, ambiguous contig letters, varied settings): 0 differences.
- Clicked all 46 grid results: every product sequence matches the contig, including reverse-strand products and those crossing the contig ends. In the three detail views I viewed as images (two reverse-strand products crossing the contig ends, one with mismatches), primer sites and mismatches are marked correctly.
- Ran the control set through the single-pair entry: 183, 482 and 675 bp at the positions in the notes, and no product for the other six combinations.
- Compared the page with version 1.4: the single-pair search code is unchanged apart from the disclosed message for several pasted records.
- Checked the GC and Tm ranges: KR-P31 gives 39-52 and 51.7-57.1, as in the example in the maintenance notes.
- Tried bad input (duplicate contig names, missing header, semicolon CSV, invalid primer code, empty file, odd characters): each gave a plain message with the place of the error.
- Checked the message's statements: the counts, the two products outside their windows, and the seven missed contigs with their reasons (3'-end mismatch or more than two mismatches) are all true.
- Checked the maintenance rules: single file, version, title and change log updated together, and Help covers the new functions.

Inspector 2:

- Wrote my own all-pairs search and compared it with the handed-in CSV: all 236 rows match (46 products, 44 in window, 190 empty rows).
- Ran the page's own search and export code in Node on the April files: the CSV text is identical to the one handed in, including Windows line ends, quoting and column order.
- Compared the page's code with my search at four other settings (0/0, 3/0, 4/5 and 1/30): all rows match.
- Checked the detail-view logic for all 46 products: sequence length and mismatch counts agree with the CSV, including minus-strand and end-crossing products.
- Ran the control set: 183 bp at 1345-1527, 482 bp at 926-1407 and 675 bp at 1275-1949, as in the maintenance notes. Other bench-pair combinations give none.
- Compared the single-pair search in v1.4 and v1.5 on 26 contigs with the 5 non-degenerate pairs: 130 of 130 identical.
- Checked GC % and Tm ranges for degenerate primers: they follow the lowest-highest rule, and the 39-52 / 51.7-57.1 example is reproduced.
- Checked the message's claims on missed contigs (936-A 4 of 8, P335-A 2 of 4, PAC-A on 031\_c01) at the primer sites: all seven have a 3'-end mismatch or more than two mismatches. 014\_c02 gives no product.
- Checked the house rules by reading the code: version, title and change log agree, there are no web links, Help covers the new functions, and the customer's name is absent.
- Not tested: clicking through the page in a live browser, because launching Chrome was not permitted here. The grid, detail view and export button were checked by reading the code and running its calculation and CSV functions, plus the one supplied page image.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. At normal settings (2 mismatches per primer, none in the last 3 bases at the 3' end, 2,000 bp limit) the 26 contigs x 9 pairs give 236 data rows: 46 products in 44 contig/pair combinations, plus 190 no-product rows (product\_no 0). Confirmed by two independent searches of the supplied files.
   - The work **agrees**
2. Contigs with at least one product, by pair: 936-A 4, 936-D 8, 936-RBP 7, C2-A 4, P335-A 2, P335-D 4, COS-A 5, PAC-A 2, STR-VR2 8. Contig KR-2604-014\_c02 gives no product with any pair.
   - The work **agrees**
3. Three products cross the ends of circular contigs (crosses\_end Y, start higher than end): KR-2604-011\_c01 936-D 310 bp 27951 to 183 (+); KR-2604-020\_c01 936-RBP 589 bp 27704 to 9 (-), where the end falls inside the forward primer site; KR-2604-028\_c01 STR-VR2 704 bp 31035 to 401 (-).
   - The work **agrees**
4. Two combinations give two products: KR-2604-018\_c01 P335-D, 263 bp at 12210-12472 and 263 bp at 18380-18642; KR-2604-025\_c01 C2-A, 482 bp at 14674-15155 and 728 bp at 14674-15401.
   - The work **agrees**
5. 44 of the 46 products are in\_window Y. The two N are KR-2604-021\_c01 STR-VR2 803 bp (window 550-750) and KR-2604-025\_c01 C2-A 728 bp (window 460-490).
   - The work **agrees**
6. 26 products have strand + and 20 have strand -. With maximum mismatches set to 0 the same files give 26 products; set to 3 they give 47.
   - The work **agrees**
7. KR-2604-024\_c01: 936-A 183 bp at 9951-10133 (2 and 2 mismatches); 936-D 310 bp at 10221-10530 with 2 forward mismatches, one of them an N in the contig; no 936-RBP product because a run of N covers the reverse primer's 3' end.
   - The work **agrees**
8. Controls are unchanged from 1.4: LBF-CTL-936 183 bp at 1345-1527, LBF-CTL-C2 482 bp at 926-1407, LBF-CTL-P335 675 bp at 1275-1949. New page is version 1.5 (primer\_check\_v1.5.html) and the export is PCR07\_KR\_contigs\_2026-04.csv. Degenerate primers show GC and Tm ranges, for example KR-P31 39-52 % and 51.7-57.1 C.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
