# Build a pine marker search page

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Bioinformatics Technicians](../README.md) › everyday assignment for O\*NET task 17712

> **O\*NET task:** Design or implement web-based tools for querying large-scale biological databases.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a single-file web page that lets seed orchard staff search 10,581 slash pine DNA markers by name, map position, gene, trait and planned cross. |
|:---|:---|
| Employer (invented) | Alapaha Forest Products Company, Genomics Laboratory, Valdosta, GA |
| To hand over | Self-contained HTML search page |
| Time a person needs from scratch | **26 hours** (three estimates: 26, 26, 32) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; GPT-6.1 Terra: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Patricia Wright, Executive Secretary, Gulf Coastal Slash Pine Seed Orchard Cooperative  
> **To:** Jin Dean, Genomics Laboratory, Alapaha Forest Products Company, Valdosta, GA <jin.dean@alapahaforestproducts.com>  
> **Cc:** Harold Anderson <harold.anderson@alapahaforestproducts.com>  
> **Date:** Monday, January 12, 2026  
> **Subject:** Marker search page for Release 4 (Service Agreement SA-2025-118)
>
> Dear Jin Dean,
>
> Mr. Anderson has kindly confirmed that you will prepare the marker search page provided for in our service agreement. Our members received the Release 4 marker data in October, but very few of them can use the files as they stand. We would like them to be able to search the data themselves in a web browser.
>
> Please build the page as a single HTML file, named SlashPine_R4_MarkerSearch.html, with the data included in it. Our members' website can host ordinary files but cannot run programs or a database on the server. Several orchard offices also have poor internet service and will keep a copy on a laptop, so the page must work when it is opened by double-clicking, with no connection. The website accepts files of up to 20 MB.
>
> Our Breeding Committee has set out what members need in the attached document, which includes some of the questions they sent us in the fall. I have also attached the Release 4 files and data notes from your laboratory, our current parent registry and our logo.
>
> The HTML file is all we require. Please send it by Friday, January 23. Pollination bags go up in the last week of January, and members will be using the page to settle their crosses. Alexis Walsh will post it to the members' website as soon as it arrives.
>
> Thank you for your assistance.
>
> Sincerely,
>
> Patricia Wright  
> Executive Secretary  
> Gulf Coastal Slash Pine Seed Orchard Cooperative
>
> **Attachments:** marker_search_page_needs.docx, slashpine_R4_genotypes.vcf.gz, slashpine_R4_marker_annotation.csv, slashpine_R4_trait_associations.csv, slashpine_R4_data_notes.pdf, coop_parent_registry_2026.xlsx, coop_logo.png

Files that came with it ([all of them as text](inputs-as-text.md)):

- [coop\_logo.png](inputs/coop_logo.png) · picture, 92 KB
- [coop\_parent\_registry\_2026.xlsx](inputs/coop_parent_registry_2026.xlsx) · Excel workbook, 10 KB
- [marker\_search\_page\_needs.docx](inputs/marker_search_page_needs.docx) · Word document, 129 KB
- [slashpine\_R4\_data\_notes.pdf](inputs/slashpine_R4_data_notes.pdf) · PDF, 44 KB
- [slashpine\_R4\_genotypes.vcf.gz](inputs/slashpine_R4_genotypes.vcf.gz) · GZ file, 397 KB
- [slashpine\_R4\_marker\_annotation.csv](inputs/slashpine_R4_marker_annotation.csv) · CSV table, 1.7 MB
- [slashpine\_R4\_trait\_associations.csv](inputs/slashpine_R4_trait_associations.csv) · CSV table, 28 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SlashPine\_R4\_MarkerSearch.html](output/SlashPine_R4_MarkerSearch.html) · web page, 2.6 MB

SlashPine\_R4\_MarkerSearch.html:

<a href="preview/1.webp"><img src="preview/1.webp" alt="SlashPine_R4_MarkerSearch.html, page 1" width="420"></a>

Covering note. The graders had it too.

> Dear Ms. Wright,
>
> The marker search page is ready for Alexis Walsh to post. It is one file, SlashPine_R4_MarkerSearch.html, at 2.7 MB. It opens with a double-click and needs no connection. All the searches, the sortable table, the Excel download and the marker detail in the Breeding Committee's document are included. Short help is on the page itself.
>
> I ran 100 searches and opened 124 marker detail views, and all of them matched the source files. That included the members' questions from the fall, which are on the page as one-click examples. The page gives these answers:
>
> 1. **Jack Griffin, old names:**
>
> | Old name | Current name | Map position |
> |---|---|---|
> | SP2-02503 | PES4-03878 | LG10, 23.78 cM |
> | SP2-00808 | PES4-01598 | LG02, 58.54 cM |
> | SP1-0105 | PES4-12054 | LG02, 7.00 cM |
> | SP2-00025 | PES4-06315 | Not yet placed on the map |
> | SP2-01122 | PES4-11227 | LG04, 99.64 cM |
> | SP2-00114 | Not in Release 4 | None |
>
> 2. **Judith Knight, rust on LG02 from 55 to 67 cM:** Eight markers have p of 0.00001 or better in at least one rust study.
> 3. **Ingrid Johnson, GC-332 by GC-344:** On that stretch, 25 markers will segregate. Eleven of them are associated with rust, four at p of 0.00001 or better.
> 4. **Jeffrey Esposito, GC-181 by GC-091:** 293 markers meet his limits.
> 5. **Ingrid Johnson, chitinase genes on LG02:** There are 15 markers. Two are missense: PES4-07810 and PES4-03048.
> 6. **Jack Griffin, PES4-08062:** GC-027, GC-051, GC-310, GC-334 and GC-341 carry two copies of the favorable rust allele. All are active except GC-027, which is in the clone bank.
>
> Some points to know before it is posted:
>
> - **Testing:** I tested it in Chrome at the laptop screen size you gave, with no connection, but not on a Windows machine, in Edge or in Excel. Please ask Alexis to open the posted page once in Edge, run an example and open the download in Excel.
> - **Access:** The file has no password, and anyone who has it can read all the data, including the registry's R50, volume gain, parentage and status. Please post it only in the members' area.
> - **Registry:** Parent details are fixed as of the January 5, 2026 revision. A later change to the registry will need a new copy of the page.
> - **Lost parents:** GC-048, GC-117 and GC-125 are in your registry but have no Release 4 genotypes. They appear in the parent lists but cannot be chosen.
> - **Weak associations:** The laboratory's p-values are not adjusted for the number of markers tested, so those near 0.001 may be chance. The help says so, and members should keep it in mind when settling crosses.
>
> Sincerely,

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

- **Nothing**. The page works offline, its data match the supplied files exactly, and all the searches, downloads and parent details requested are there. The members' six sample questions run and return sound answers, so it can be posted now.
- **Nothing** (counts). The page opens offline, and its data matches the supplied files exactly. The members' sample questions return correct answers, and the download, marker details, logo, help and footer are all there. It can be posted as it stands.
- **Nothing**. The page works offline as one small file. Its data match the supplied files exactly, all the required searches and the download are there, and it answers the members' six sample questions correctly.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The page works offline from one small file, carries the laboratory and registry data accurately, and answers every question members sent in correctly. Searches, sorting, the Excel download and marker details all worked when tried, and no mistakes were found.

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
| What it does best | Every search the committee asked for works offline and in combination, and all marker, genotype and association data match the source files exactly. | Every member question can be answered offline in a click or two, and the results match the source data exactly. | Every member question I ran gave the right answer offline, in plain words, with parent copies and registry details laid out for choosing crosses. |
| What holds it back | On a 1366 by 768 laptop the search panel is tight, so the marker quality boxes slip partly behind the Search button once parents are chosen. | The marker detail view is long, repeating full parent lists for each trait, so members must scroll to reach the genotype grid. | On a small laptop screen the search panel needs scrolling to reach the marker quality boxes, and marker detail pages run long. |
| Why this grade | I ran all six member questions without a connection and each got a clear answer. The embedded data matched the source files. Plain help, helpful error messages and parent lists by favorable allele go beyond usual work. | I ran the page offline. The four search questions I recomputed from the raw files matched exactly, and downloads, retired names and parent lists worked. The plain-word help and layout suit orchard staff better than most professionals would manage. | The page works with no connection and its answers to the members' six sample questions matched my own check of the data. It flags retired names, explains terms plainly and catches entry mistakes. Few professionals would deliver this much polish. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The page opens offline, every requested search works, and its answers to the members' six questions matched the laboratory's source files when recalculated. Downloads, parent details, help text, logo and footer are all there. It can be posted.
- **Nothing** (counts). The page opens offline and all its data matches the laboratory's files and parent registry. The members' six questions give correct answers, and the searches, download, marker details, help and branding are all there. It can be posted now.
- **Nothing**. The page opens offline, every search the committee asked for is there, its data match the source files, and the members' sample questions come back with the right answers. It can be posted as it is.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The page works offline as a single small file. Its data match the laboratory files and the parent registry exactly, and it answers all six member questions correctly. Searches combine properly, the spreadsheet download works, and no mistakes were found.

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
| What it does best | Every search, download and marker detail works offline and matches the source data, with the members' own questions built in as one-click examples. | Every requested search works alone or combined, offline in one small file, and gives correct answers to the members' real questions. | Every search the committee asked for works offline in one small file, and the answers to the members' own questions match the source data. |
| What holds it back | It was not tried in Edge, on Windows or in Excel, so the Cooperative must do that last check itself. | It was not tested in Edge, on Windows or in Excel, so the cooperative must do that last check itself. | It was not tried on Windows, in Edge or in Excel, so the cooperative must do that last check itself. |
| Why this grade | The page does everything the committee asked, and its data and answers matched the laboratory files when rechecked. Field staff could use it without training, and the cover message is candid about limits. Few professionals would deliver this much polish. | The page does everything the committee listed, and the answers I rechecked against the source files were right. Plain help, one-click examples and clear warnings make it easier for field staff than most professionals' versions would be. | I ran the members' example questions and checked the results against the source files; they agreed. The page is plain, quick and complete, with useful extras such as one-click examples, and the message is honest about limits. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out all six member questions from the source files before comparing: current names and positions, 8 rust markers, 25 segregating / 11 rust / 4 strong, 293 opposite homozygotes, 15 chitinase with 2 missense, and the 5 parents at PES4-08062. The message and the page both agree.
- Compared the embedded data with inputs/: all 10,581 markers (names, positions, alleles, genes, sequences, 72 genotypes each), 406 associations and 75 registry parents. No differences.
- Ran 150 random combined searches in offline Chrome (map, trait and p-value, cross, MAF, call rate, gene) against an independent Python calculation. All 150 marker sets matched.
- Opened the detail view for all 384 associated markers. The two, one and no-copy parent groups matched the genotypes and favorable alleles every time.
- Checked the CSV downloads for five of the examples: byte-order mark present, 71-base sequence, MAF, positions and parent genotypes as bases all correct.
- Tried name lists in lower case and mixed separators, retired names, names excluded by other filters, inclusive cM end points, several p-value formats, percentages and incomplete input. Results or error messages were correct.
- Tested sorting in both directions on six columns. Correct, with unplaced markers handled.
- Looked at the page with a 1366-pixel-wide window, the detail view and the printed detail. All readable, with logo, help, colors, footer wording and data credit present.
- Opened the file directly with the network off. No script errors; the file is 2.7 MB.

Inspector 2:

- Compared all embedded data with inputs: 10,581 markers (names, positions, genes, flanks, 72 genotypes each), 406 associations and 75 registry parents. No differences.
- Recomputed the six member questions independently: old names and positions, 8 rust markers, 25 segregating / 11 rust / 4 at 1e-5, 293 opposite homozygotes, 15 chitinase with 2 missense, 5 two-copy parents with GC-027 archived. All match the page and message.
- Ran the page offline in Chrome at 1366 px wide: all six examples, with no script errors and no network requests.
- Ran about 19 further searches: combined filters, inclusive limits, lower-case and former names, missing names, percent entry, bad input, one parent only. The combined, MAF, cross, gene and p-value counts I recomputed matched; the rest behaved sensibly.
- Checked favorable alleles against effect sign and desired direction for all 406 associations, and that they agree across studies. No mismatches.
- Opened marker detail for PES4-08062 and PES4-03878: genotype counts, no-call parents and favorable-allele groups agree with the VCF; R50, gain and status come from embedded registry data that matches.
- Downloaded CSVs for five searches: full row counts where checked, UTF-8 BOM present, genotypes as bases, 71-base sequences intact.
- Tested sorting, paging, next/previous, Escape, browser Back, marker links and print output. All work.
- Viewed logo, colors, footer text and data credit, on-page help and layout at laptop size. All present and readable.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. The single 2.7 MB HTML file works offline, implements every requested search and view, and its counts, six example answers, CSV export and marker details all match the supplied VCF, annotation, associations and registry.
- **GPT-6.1 Terra (OpenAI): nothing**. The self-contained page covers the requested searches, results, download and marker details, with suitable help and data cautions. It can be used as handed in.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Data loaded: 10,581 markers (9,604 mapped, 977 unmapped), 72 genotyped parents, 406 associations on 384 markers. The registry lists 75 parents; GC-048, GC-117 and GC-125 have no Release 4 genotypes.
   - The work **agrees**
2. Former names: SP2-02503 = PES4-03878 (LG10, 23.78 cM); SP2-00808 = PES4-01598 (LG02, 58.54); SP1-0105 = PES4-12054 (LG02, 7.00); SP2-00025 = PES4-06315 (not on the map); SP2-01122 = PES4-11227 (LG04, 99.64); SP2-00114 is not in Release 4. From former\_names in the annotation file.
   - The work **agrees**
3. RUST, LG02 55-67 cM inclusive, p &lt;= 1e-5 in either study: 8 markers (PES4-00616, 03537, 07122, 07795, 07964, 08062, 10536, 11674). With no p limit the interval has 17 RUST markers; it has 43 markers in all.
   - The work **agrees**
4. GC-332 x GC-344, LG02 55-67 cM: 25 markers segregate (both called, at least one 0/1). 11 of them have a RUST association: PES4-01598, 04300, 06163, 07795, 08062, 10167, 10536, 10614, 11450, 11667, 11674. Genome-wide 5,438 markers segregate.
   - The work **agrees**
5. GC-181 x GC-091: 606 opposite-homozygote markers (0/0 against 1/1); 293 remain with call rate >= 0.98 (NS/72) and MAF >= 0.30 (from AC/AN), 262 of them on the map.
   - The work **agrees**
6. Gene description containing 'chitinase' in any case, including endochitinase: 116 markers, 15 on LG02, of which 2 are missense (PES4-03048 and PES4-07810).
   - The work **agrees**
7. PES4-08062 (REF C, ALT G, favorable rust allele C): two copies in GC-027, GC-051, GC-310, GC-334 and GC-341; 24 parents have one copy and 43 none. The registry shows all five as Active except GC-027, which is Archive.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
