# Build the lake sturgeon genotype database

[All jobs](../../../README.md) › [Science](../../README.md) › [Bioinformatics Scientists](../README.md) › everyday assignment for O\*NET task 16787

> **O\*NET task:** Develop data models and databases.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design a SQLite database for a small fish genetics lab, load three seasons of sample and genotype records into it, and document it. |
|:---|:---|
| Employer (invented) | Corktown Conservation Genetics, Detroit, MI |
| To hand over | Loaded SQLite database, SQL schema script and PDF data dictionary with table diagram |
| Time a person needs from scratch | **24 hours** (three estimates: 24, 24, 28) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Corktown Conservation Genetics: Lab Tickets**
>
> **Ticket:** LAB-412  
> **Opened:** Tue Oct 6, 2026  
> **From:** Minh Webb  
> **Type:** Data / database  
> **Needed by:** Fri Oct 16  
> **Subject:** Get the sturgeon data out of spreadsheets and into a real database
>
> Hey,
>
> Time to do the thing we keep saying we'll do. Three seasons of lake sturgeon samples and genotypes are spread over a sample log, two CSVs and a stack of GeneMapper exports, and every time a client asks about one fish somebody loses an afternoon.
>
> Can you design a SQLite database for it and load everything we have, 2024 through now? It needs to follow a fish from capture to tube to DNA plate to run to allele call, and it has to cope with recaptures and reruns without anybody doing it by hand.
>
> Karen and I wrote up how we count things and the four views people need. That's in `database_notes.docx`. Table design is your call.
>
> What I'd like back:
>
> - `sturgeon.sqlite`, loaded, with the views working
> - `schema.sql`, which builds the same thing empty
> - `data_dictionary.pdf`, with a diagram of the tables on one page, then each table and view with its columns, types, units and what they mean
>
> Reggie is going to write the loader for new runs against your schema, and Karen will be querying it directly, so the dictionary is for the two of them.
>
> In the folder:
>
> - `sample_log_2024-2026.xlsx` (a tab per year, and yes, the columns drifted)
> - `extraction_log.csv`
> - `genotyping_runs.csv`
> - `genemapper_export_2024.txt`, `_2025.txt`, `_2026.txt`
> - `lab_reference.xlsx` (loci, sites, projects, staff)
> - `database_notes.docx`
>
> The last juvenile plate hasn't been run and the September fish haven't been extracted, so those will look unfinished. That's right, they are.
>
> Thanks, I owe you a coney.
>
> Minh

Files that came with it ([all of them as text](inputs-as-text.md)):

- [database\_notes.docx](inputs/database_notes.docx) · Word document, 38 KB
- [extraction\_log.csv](inputs/extraction_log.csv) · CSV table, 19 KB
- [genemapper\_export\_2024.txt](inputs/genemapper_export_2024.txt) · text, 112 KB
- [genemapper\_export\_2025.txt](inputs/genemapper_export_2025.txt) · text, 148 KB
- [genemapper\_export\_2026.txt](inputs/genemapper_export_2026.txt) · text, 88 KB
- [genotyping\_runs.csv](inputs/genotyping_runs.csv) · CSV table, 2 KB
- [lab\_reference.xlsx](inputs/lab_reference.xlsx) · Excel workbook, 8 KB
- [sample\_log\_2024-2026.xlsx](inputs/sample_log_2024-2026.xlsx) · Excel workbook, 31 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [data\_dictionary.pdf](output/data_dictionary.pdf) · PDF, 137 KB
- [schema.sql](output/schema.sql) · SQL code, 23 KB
- [sturgeon.sqlite](output/sturgeon.sqlite) · SQLite database, 940 KB

data\_dictionary.pdf (the first 2 of 14 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="data_dictionary.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="data_dictionary.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Minh,
>
> The database is built and loaded with everything from 2024 through September 2026, and all four views work. I recalculated the views separately from your original files and every row matched. The calls in the database match the GeneMapper exports exactly.
>
> | Loaded | Count |
> |---|---|
> | Tubes | 295, from 283 captures of 241 fish (26 untagged) |
> | Tube status | 267 complete, 5 incomplete, 14 extracted, 9 received |
> | Runs and calls | 30 runs, 4,136 calls |
> | Fish in `v_genepop` | 216 |
>
> The 14 extracted and 9 received tubes are the unrun juvenile plate and the September fish, as you said. After the v2 correction, POS-01 gives the same genotype in every run, so the bin sets in the run list look right.
>
> **For the lab**
> - **Five 2026 tubes probably need re-extracting:** CCG-26-0025, -0028, -0064, -0066 and -0070. Their DNA is low (1.7–5.3 ng/µL), and no re-extraction is logged. The last three are the only tubes from their fish, so those fish are missing from `v_genepop`.
> - **Seven genotypes are in conflict and need a rerun.** Each is one call against one, a heterozygote against a homozygote:
>   - LS-0051 at AfuG112
>   - LS-0083 at AciG35
>   - LS-0097 at AciG110
>   - LS-0123 at Spl120
>   - LS-0145 at AfuG195
>   - LS-0190 at Afu68b
>   - LS-0204 at AfuG9
> - **Twelve OB calls** still need someone to look at them. The dictionary has a query that lists them.
> - **One NTC has a peak:** 71 RFU at AfuG56 in R25-05, under your 150 cutoff.
>
> **For Reggie and Karen**
> - **Foreign keys:** SQLite leaves these checks off by default. Reggie's loader must run `PRAGMA foreign_keys = ON;` each time it connects, or bad links will get in.
> - **New data:** recaptures, reruns and re-extractions are just new rows, and the views update themselves. I tested a recapture, a rerun and a made-up v3 bin set on a copy, and no tables had to change. The dictionary has the loading steps.
> - **Extra view:** I added `v_call`, which shows each raw call, its corrected size and why it was or wasn't usable.
>
> **Please check what I assumed**
> - "fin", "fin clip" and "FC" are all loaded as fin clip, and "BB" as barbel.
> - The 2024 preservative stays "EtOH", since the log gives no strength.
> - For CCG-26-0069, which carried another crew's tag, the number in the PIT column is the current tag. You can find the fish by either number.
> - The database refuses a length and weight that can't belong together, to catch another cm/mm mix-up. The limits are wide, and everything you have passes.
>
> Files are in output/:
> - sturgeon.sqlite
> - schema.sql
> - data_dictionary.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | 10 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I rebuilt the results from the source files and every record, count and genotype matched. The loading steps I tried worked. The understated minimum software version only matters on copies from before mid-2020, and would show as an error.
- **Nothing** (the middle answer). Every tube, plate, run and call matches the source files, and the requested views follow the lab's counting rules. The understated software version only matters on installations over six years old, where it stops with an error.
- **Nothing**. I rebuilt the records and all four reports from the source files and everything matched. Adding new runs works as described. The understated software version only matters on copies more than six years old.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **8 minutes**. Change the minimum SQLite version from 3.25 to 3.32 in the schema file's opening comment and on the dictionary's first page, then re-export the PDF.
- **10 minutes** (counts). Change the minimum SQLite version from 3.25 to 3.32 in the schema file's opening comment and on the dictionary's first page, give the reason, and re-export the PDF.
- **10 minutes**. Change the stated minimum SQLite version from 3.25 to 3.32 in the schema file's opening comment and the data dictionary's introduction, then re-export the dictionary PDF.

**Confirmed mistakes**

Mistakes that matter:

1. The schema and dictionary say SQLite 3.25 or later is enough. On versions before about 3.32, the database can refuse valid new rows, such as a weight of exactly 12 kg. The stated minimum should be 3.32. *(fact or figure)*

The verdict: All three seasons are loaded without error, the four views follow the lab's counting rules, and the dictionary is clear and practical. The one fault is a stated minimum SQLite version that is too old: such installs can reject valid new records.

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
| What it does best | Every sample, call, status and fish genotype matched an independent rebuild from the source files, and the database itself blocks bad new entries. | Every tube, capture, call and genotype I recomputed from the source files matched the database, and the counting rules sit in one place. | Every tube, fish and allele call loaded correctly, and the status and genotype views matched an independent recalculation from the source files. |
| What holds it back | It states too old a minimum SQLite version, so on an outdated installation valid new rows such as whole-number weights could be refused. | It states too old a minimum SQLite version, so an outdated install could refuse valid whole-number weights when Reggie loads new data. | It states too low a minimum SQLite version, so an older installation could refuse valid new rows such as a whole-number weight. |
| Why this grade | All three files arrived and work, and the loaded data and views checked out exactly. The dictionary also gives tested-style loading steps and queries. The wrong version number only affects old software and is a one-line fix. | The data loaded correctly, all four views follow the lab's rules, and the dictionary gives tested-looking loading steps for new runs, recaptures and bin changes. The wrong version number only affects old software and is a one-line fix. | The database is complete and correct, checks new data itself, and handles recaptures, reruns and future size corrections. The guide gives both users ready-made steps and queries. The version slip only affects old software and is a one-line fix. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every tube, DNA well and allele call matched the original files, and recalculated statuses, genotypes and Genepop rows agreed. The empty build matches the loaded database, and the guide is clear enough to load and query from.
- **Nothing** (counts). Rebuilding the results from the original files matched the database's records, statuses and genotypes. The empty version builds correctly, and the guide clearly explains every table, view and loading step for the two people who will use it.
- **Nothing**. I recalculated it from the original files: every tube, fish, allele call, status and genotype matched. The empty schema builds the same database, and the dictionary covers the diagram, every table and view, and how to load new runs.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The database holds every tube, capture, run and allele call from the source files, and all four views match an independent recount. The empty schema builds the same structure, and the dictionary is clear and its loading steps work. Nothing was found wrong.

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
| What it does best | Every genotype call matches the lab's exports, and the database itself blocks bad links, wrong wells and impossible dates. | Every genotype call matches the source exports, and the views apply the lab's counting rules so recaptures, reruns and new bin sets need only new rows. | Every tube, fish, allele call and genotype I recomputed from the raw files matched the database, and the empty schema rebuilds identically. |
| What holds it back | Some checks are strict enough that unusual future data, such as new tissue types or name formats, would need a schema change. | The many strict checks and triggers may reject unusual future data, and Reggie will need time to learn them. | Many strict checks and triggers may stop Reggie's loader on unusual but legitimate data, such as a new tissue type. |
| Why this grade | All records loaded correctly and my recalculated genotypes matched completely. The guide gives the loader's author and the analyst tested steps and queries, and the message flags real lab follow-ups. Few professionals would deliver this much care. | The database loads everything correctly, rebuilds from its script and enforces sensible checks. The guide has a clear diagram, loading steps and ready queries, and the message flags real lab follow-ups. Few professionals would deliver this much, this cleanly. | The database is complete and correct against the source files, handles recaptures, reruns and future bin changes without redesign, and comes with a clear diagram, loading steps and a useful list of lab problems. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 295 tubes from the sample log (tag clean-up, cm to mm, dates, sites, sex, tissue, box and position, comments): every field matches the database; 241 fish, 283 captures, 26 untagged tubes confirmed
- Compared all 310 extraction wells and all 30 runs with the CSV files: no differences
- Compared all 4,136 calls with the three GeneMapper exports (alleles, sizes, heights, names): no differences
- Recalculated v\_sample\_status, v\_fish\_history, v\_fish\_genotype (2,595 rows) and v\_genepop (216 fish) independently from the inputs: every row matches
- Checked the v1 to v2 correction (+2 at Afu68b, -1 at AfuG195): POS-01 gives one genotype per locus across all runs, and all corrected alleles fall within the v2 range and repeat phase
- Checked the message's figures: status counts, the five low-DNA tubes, the three fish missing from v\_genepop for that reason, the seven het/hom 1-1 conflicts, 12 OB calls and the 71 RFU NTC peak in R25-05 are all correct
- Built schema.sql in the plain sqlite3 shell and in Python: it runs clean, and its tables, indexes, triggers and views are identical to those in sturgeon.sqlite; integrity and foreign key checks pass
- Ran the dictionary's loading steps on a copy: recapture, second tube on the same day, retag, untagged fish, fish found by its old tag, merging two fish, a new run, a v3 bin set and switching reporting to v3 all gave correct results
- Tried bad data: wrong well name, wrong multiplex, duplicate file, orphan tube, cm length, weight in g, empty strings, invalid wells and a bin set with no corrections were all refused
- Ran all six starter queries in the dictionary: all work and return what they say
- Checked the dictionary's columns, types and required flags against the schema, its row counts against the database, and read every page image including the diagram: no mismatches, overlaps or unreadable parts

Inspector 2:

- Rebuilt all tubes, captures and fish from the three sample-log tabs: 295 tubes, 283 captures, 241 fish and 26 untagged, all matching. Every field agreed, including cm to mm, dates, sites, sex, box and position, comments, and raw and cleaned tags.
- Compared all 310 DNA wells and 30 runs with the CSV files: no differences.
- Compared all 4,136 calls (alleles, sizes, heights) with the GeneMapper exports: no differences.
- Recalculated usable calls and v1 to v2 corrections independently: every call matched. POS-01 gives one genotype per locus across all its runs.
- Recalculated all four requested views: status 267/5/14/9, 283 history rows, 2,595 genotype rows with 7 conflicts, and 216 Genepop rows. All matched.
- Checked the claims in the message: the five low-DNA tubes, the seven 1-1 conflicts, 12 OB calls, the 71 RFU NTC peak in R25-05, and the three fish missing from v\_genepop. All are true.
- Built schema.sql in a new file with the sqlite3 command line: it builds cleanly and empty, and its objects are identical to those in sturgeon.sqlite. Integrity and foreign key checks are clean.
- On a copy, followed the dictionary's steps for a recapture, a second tube, a retag, an untagged fish, a merge of two fish, a re-extraction, a new run and a v3 bin set. All worked with no table changes and the views updated correctly.
- Tried bad data: wrong locus for the multiplex, a malformed tag, a length in cm and an empty allele string. All were refused.
- Ran all the starter queries in the dictionary: they work and return the expected rows.
- Checked the dictionary's columns, types, keys and row counts against the database, and the diagram's links against the real foreign keys: they agree. All 14 pages are readable, with no overlaps.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 295 tissue samples (86 in 2024, 113 in 2025, 96 in 2026) come from 241 fish and 283 capture events. Tags are matched after removing dots, spaces and case differences and linking Old PIT to the new tag; each of the 26 untagged tubes is its own fish; same fish and same date is one capture. v\_sample\_status has 295 rows and v\_fish\_history has 283.
   - The work **agrees**
2. 37 fish were captured more than once (32 twice, 5 three times). 5 fish carry two PIT tags, giving 220 distinct tags. Example: tag 989001074310563 (CCG-24-0059) was replaced by 989001096383308 (CCG-25-0008), seen again as CCG-26-0014, so it is one fish with three captures at 1205, 1225 and 1245 mm.
   - The work **agrees**
3. All 4,136 exported allele calls load: 3,896 from fish samples and 240 from the POS-01 and NTC controls. The extraction log has 310 plate wells and the run list has 30 runs.
   - The work **agrees**
4. 3,617 of the 3,896 sample calls are usable. The rest are blank (230), contain OB (12) or have a called peak under 150 RFU (37).
   - The work **agrees**
5. Sample status: 267 complete, 5 incomplete (CCG-26-0025, -0028, -0064, -0066, -0070), 14 extracted but not run (plate E26-02), 9 received (September 2026 juveniles).
   - The work **agrees**
6. v1 calls are converted with +2 for Afu 68b and -1 for AfuG 195, using each run's bin set: v1 for R24-01 to R24-09 and R25-01 to R25-03, v2 from R25-04. Without the correction the conflicts rise from 7 to 48. POS-01 gives one genotype per locus across all runs once corrected.
   - The work **agrees**
7. v\_fish\_genotype has 2,595 fish-by-locus rows: 2,588 with a genotype and 7 conflicts. The conflicts are CCG-25-0055/0056 Spl 120, CCG-25-0005/26-0012 AciG 35, CCG-26-0027/0028 Afu 68b, CCG-25-0025 AciG 110, CCG-24-0055/26-0041 AfuG 112, CCG-26-0050/0051 AfuG 9 and CCG-25-0086 AfuG 195.
   - The work **agrees**
8. v\_genepop has 216 fish with genotypes at 10 or more loci. By site of first capture: PAC 38, FIR 35, HLR 32, GRI 31, FWR 27, PTH 20, BIR 20, ANB 13.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
