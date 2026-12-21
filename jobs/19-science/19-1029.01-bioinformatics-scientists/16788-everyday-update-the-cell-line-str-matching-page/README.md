# Update the cell line STR matching page

[All jobs](../../../README.md) › [Science](../../README.md) › [Bioinformatics Scientists](../README.md) › everyday assignment for O\*NET task 16788

> **O\*NET task:** Create or modify web-based bioinformatics tools.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Upgrade a repository's single-file web page for matching cell line DNA profiles to handle whole runs under a new procedure, and export one run's calls. |
|:---|:---|
| Employer (invented) | Pearl Street Informatics, New York, NY |
| To hand over | Single-file HTML web tool and the calls CSV it exports |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Astrid Patterson, Cell Authentication Manager, Inwood Cell Repository  
> **To:** Matthew Kealoha, Pearl Street Informatics <mkealoha@pearlstreetinformatics.com>  
> **Date:** Thursday, June 11, 2026  
> **Subject:** STR Match 2.0, and calls for run 0417
>
> Matthew,
>
> Your STR Match page (v1.4, attached) no longer does what we need. It takes one sample at a time on eight loci, counts a homozygote as two alleles, and carries the 2024 panel. Please update it to version 2.0, as follows.
>
> 1. Open a GeneMapper genotypes export and our submissions file, and process the whole run.
> 2. Score, rank, call and check controls exactly as in SOP-CA-012 rev. 4. Where v1.4 differs, the SOP wins.
> 3. Build in panel 2026-1. We issue a panel twice a year, so also let us load a newer panel CSV in the same layout without coming back to you.
> 4. Show one line per sample with its call. Opening a sample must show its ranked panel matches, all three scores, and sample and reference alleles side by side at every locus, amelogenin included, with the differences marked.
> 5. Export the calls as CSV in Walter Welch's LIMS layout. The import rejects anything that deviates from it.
> 6. Keep the hand-entry form, extended to all 16 markers and the new scoring.
> 7. If a sample is in one file and not the other, say so on the page. Do not drop it silently.
>
> It must remain a single HTML file that opens from our shared drive by double-click in Chrome or Edge. The lab PCs have no internet access and depositor data may not leave the building, so nothing may be loaded from or sent to anywhere else.
>
> Please send back two files by Wednesday, June 17:
>
> - str_match_v2.0.html
> - run0417_calls.csv, as exported by the new page from the attached run
>
> Wanda Edwards will check the calls against her own before we release the page to the bench.
>
> Astrid Patterson

Files that came with it ([all of them as text](inputs-as-text.md)):

- [260609\_PP16HS\_run0417\_genotypes.txt](inputs/260609_PP16HS_run0417_genotypes.txt) · text, 39 KB
- [ICR\_reference\_panel\_2026-1.csv](inputs/ICR_reference_panel_2026-1.csv) · CSV table, 7 KB
- [LIMS\_calls\_import\_layout\_v3.xlsx](inputs/LIMS_calls_import_layout_v3.xlsx) · Excel workbook, 6 KB
- [SOP-CA-012\_rev4.docx](inputs/SOP-CA-012_rev4.docx) · Word document, 39 KB
- [run0417\_submissions.csv](inputs/run0417_submissions.csv) · CSV table, 2 KB
- [str\_match\_v1.4.html](inputs/str_match_v1.4.html) · web page, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [run0417\_calls.csv](output/run0417_calls.csv) · CSV table, 2 KB
- [str\_match\_v2.0.html](output/str_match_v2.0.html) · web page, 53 KB

str\_match\_v2.0.html:

<a href="preview/1.webp"><img src="preview/1.webp" alt="str_match_v2.0.html, page 1" width="420"></a>

Covering note. The graders had it too.

> Astrid,
>
> STR Match 2.0 is ready, along with the run 0417 calls exported from it. Both controls pass, and all 19 samples (2800M included) are in both files.
>
> **Run 0417:** 11 samples are CONFIRMED. The other eight are:
>
> | Sample | Declared line | Call | Why |
> |---|---|---|---|
> | S26-0616 | ICR-0034 ICR-LU17 | OTHER_LINE | 98.2 against HeLa, 34.0 against its declared line |
> | S26-0624 | new deposit | OTHER_LINE | 100.0 against HEK293 |
> | S26-0617 | ICR-0044 ICR-PR07 | REVIEW, mixture flag Y | 82.5 against K-562, 74.6 against its declared line |
> | S26-0618 | ICR-0043 ICR-LU18 | REVIEW | 85.7 against its declared line |
> | S26-0619 | new deposit | NO_MATCH | Highest score is 50.0 |
> | S26-0620 | ICR-0012 ICR-CO10 | NO_MATCH | 44.0 against its declared line |
> | S26-0621 | ICR-0025 ICR-BL17 | INSUFFICIENT | Only 5 loci called; the re-extraction, S26-0621-RR, is CONFIRMED |
> | S26-0625 | ICR-0006 ICR-KI11 | INSUFFICIENT | Only 7 loci can be compared with its declared line |
>
> Three points for Wanda's check:
> - **S26-0617:** every allele is explained by ICR-PR07 plus K-562, and both profiles are fully present. That suggests K-562 contamination.
> - **S26-0625:** it matches its declared line at all 7 comparable loci. A CSF1PO call would bring it to the 8 the SOP needs. LIMS will show ICR-0012 at 40.0 as its best match, because the layout allows only entries with 8 or more loci there.
> - **S26-0615:** it is CONFIRMED as ICR-0019, but its subline ICR-0022 scores higher (100.0 against 97.8). The SOP says this does not change the call.
>
> **New panels:** the page reads the release from the file name, so keep the form `ICR_reference_panel_2026-2.csv`. A loaded panel lasts until the page is closed. I added a "Save page with this panel" button, which makes a copy for the shared drive with that panel built in.
>
> **Where the SOP is silent, I chose the following. Please confirm or correct:**
> 1. A sample missing from the submissions file is scored and shown, but held back from the CSV. With an empty declared accession, LIMS would read it as a new deposit. The same applies to a sample that appears twice in the export, or that has conflicting declared lines.
> 2. A missing control rejects the run, the same as a failed one.
> 3. An off-ladder peak alone in the NTC passes, with a warning on the page.
>
> **Testing:** a separately written script gave exactly the same CSV for this run, and for 1,800 made-up samples. I tested in Chrome on Linux only, where the page made no network requests. Before release, please open it once from the shared drive in Chrome and in Edge on a lab PC, and have Walter try the CSV in the LIMS import.
>
> Files are in output/:
> - str_match_v2.0.html
> - run0417_calls.csv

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

- **Nothing**. I recalculated all 19 results independently from the lab's written rules and they matched the file exactly. The page opens the run, shows matches and differences clearly, checks controls, and works offline.
- **Nothing** (counts). An independent recalculation gave the same 19 results, and the page exports exactly the file supplied. Control checks, mismatched samples, new panel loading and hand entry all worked, with nothing sent outside the building.
- **Nothing**. I recalculated all 19 sample calls separately and every field matched. The page opens offline, processes the run, exports the identical file, accepts a newer panel and follows the lab's written rules.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The page works offline and follows the lab's written procedure. All 19 exported calls match an independent recalculation, and control failures, mismatched files, newer panels and hand entry are handled correctly. No mistakes were found.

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
| What it does best | Every call and score for the run matches an independent recalculation from the SOP, and the page's own export reproduces the delivered CSV exactly. | It applies the lab's written scoring and calling rules exactly, and its export reproduces the delivered calls file byte for byte. | It applies the lab's written procedure exactly, including unrounded thresholds and tricky cases, and its export reproduces the delivered calls file byte for byte. |
| What holds it back | Samples missing from the submissions file are held out of the LIMS export, a choice the page states but the client did not ask for. | Samples missing from the submissions file are held out of the export, a choice the page states but the client never asked for. | Samples missing from the submissions file are held out of the export, a choice the client did not ask for, though the page says so clearly. |
| Why this grade | All 19 sample results are right, every requested feature works offline in one file, and mismatches or failed controls are clearly reported. It also lets staff save a copy with a newer panel built in. | Everything requested works when run: whole-run calls, control checks, side-by-side alleles, panel loading, hand entry and a strict export. It also handles awkward cases, such as missing controls or mismatched files, that most professionals would leave rough. | I ran the page on the real files and on altered ones. Calls, control checks, mismatch warnings, panel loading and export all worked as the procedure requires, with useful extras most professionals would not include. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The page runs the whole batch offline, and its export is identical to the file supplied. An independent recalculation gave the same 19 calls and scores, the import layout is followed, and the open choices are clearly stated.
- **Nothing** (counts). An independent recalculation gave exactly the same 19 calls and scores. The page opened the run, exported an identical file, loaded a new panel and reported a missing sample. The open choices are clearly explained.
- **Nothing**. I recalculated all 19 results from the written procedure and they match exactly. The page opens, exports the same file, accepts a newer panel, reports missing samples and works offline. Open choices are clearly stated.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The page does everything asked, offline and in one file. Its exported calls for all 19 samples match an independent recalculation from the lab's written procedure. Control failures, mismatched files and newer panels are handled properly, and no mistakes were found.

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
| What it does best | It applies the lab's written procedure exactly, including exact threshold arithmetic, and its export reproduces the delivered calls file byte for byte. | Every call and score in the exported file matches an independent recalculation from the lab's procedure, and the page reproduces that file exactly. | It applies the lab's written scoring and calling rules exactly, and the page reproduces the delivered results file byte for byte. |
| What holds it back | It was tested only in Chrome on Linux, so the lab must still check Edge, the shared drive and the LIMS import. | Samples missing from the submissions file are held out of the export by the author's own choice, and Edge on Windows was not tested. | It was not tested in Edge or on a lab Windows PC, and samples missing from the submissions file are held back from export pending confirmation. |
| Why this grade | All seven requests work when run, the calls follow the procedure, and mismatched samples are clearly reported. It also explains odd samples, lists its assumptions for confirmation and lets staff save future panels. Few professionals would deliver this much. | All seven requests are met in one offline page, and all 19 calls are correct. It handles bad files and failed controls safely, and the message flags problem samples and open questions clearly. Few professionals would deliver this much. | Every requested feature is there and the calls follow the lab's procedure. The page is clear and works offline. The message flags likely contamination, explains the odd results and lists the assumptions to confirm. Few professionals would deliver this much this cleanly. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Independent Python scoring of run 0417 from the raw export, submissions file and panel under SOP rev. 4: all 19 rows match the submitted CSV field for field.
- CSV format against LIMS layout v3: header, column order, CRLF, no BOM, one-decimal scores and empty fields are all correct.
- Opened the page in Chromium from file:// and loaded the two input files: the exported run0417\_calls.csv is byte-identical to the one submitted.
- Network: no request other than the page itself, and the content security policy blocks connections.
- Built-in panel: 49 entries, and scoring with it agrees with scoring from the issued 2026-1 CSV.
- Loaded a made-up 2026-2 panel with special characters: it was accepted and the release was updated. The 'Save page with this panel' copy opened with it built in and exported 2026-2.
- Mismatched files: the sample missing from submissions and the one missing from the export were both named on the page, and the unlisted one was held back from the CSV.
- Controls: an NTC allele at amelogenin, or a missing 2800M locus, rejects the run and disables export. An NTC with only an OL peak passes with a warning.
- Declared accession not on the panel: treated as a new deposit, as the SOP requires, and noted on the page.
- Sample detail view (S26-0611, S26-0617, S26-0625): ranked list, three scores, all 16 markers side by side and differences marked correctly, including amelogenin.
- Hand entry: 16 markers, homozygote entered as 7,7 counted once, unreadable entry refused, lower-case accession accepted, call correct.
- Figures and statements about the run in the message (11 confirmed, the table of eight, the S26-0617, S26-0625 and S26-0615 notes): all agree with my own calculation.
- Page screenshots of the run table, detail view and hand entry: readable, with no overlaps.

Inspector 2:

- Wrote my own SOP-CA-012 rev. 4 scorer from the inputs, using exact fractions. All 19 rows of run0417\_calls.csv matched it field for field.
- Checked the CSV against LIMS layout v3: header text and order, CRLF, no BOM, run order, one decimal, and empty fields for new deposits and INSUFFICIENT samples. All correct.
- Loaded the run files into the page in Chrome. The export had the right file name and was identical to the submitted CSV. There were no network requests and no console errors.
- Compared the built-in panel with ICR\_reference\_panel\_2026-1.csv. The two are identical, with 49 entries.
- Read the code for homozygotes, microvariants, OL peaks, rounding, unrounded thresholds, ranking ties, call order and the mixture flag. All follow the SOP.
- Removed one sample from each file in turn. The page named both samples, held back the one with no submission, and said so.
- Put an allele in the NTC, then dropped one from 2800M. The run was rejected and export was disabled both times.
- Loaded a made-up 2026-2 panel with an extra entry. Scores and panel\_release updated. The saved copy of the page opened with that panel built in and gave the same CSV.
- Used hand entry with eight scored loci plus amelogenin, including a homozygote typed twice. The form has all 16 markers, and the call and scores were right.
- Viewed the opened samples S26-0617 and S26-0625. Ranked matches, all three scores, and side-by-side alleles with amelogenin and marked differences were all readable.
- Checked the message's figures and counts, the K-562 plus ICR-PR07 explanation of S26-0617, and the 7 matching loci of S26-0625. All are true.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The exported CSV has 19 data rows (2800M plus 18 samples) in the export's order and 17 columns in the layout's order; ladders and NTC are absent. Every submitted sample is in the export and vice versa.
   - The work **agrees**
2. Call totals including 2800M: 11 CONFIRMED, 2 OTHER\_LINE, 2 REVIEW, 2 NO\_MATCH, 2 INSUFFICIENT. Both run controls pass: 2800M scores 100.0 on 15 loci (27 shared alleles) and NTC has no alleles.
   - The work **agrees**
3. OTHER\_LINE: S26-0616, declared ICR-0034, is HeLa (ICR-0001), Tanabe 98.2 on 15 loci with 27 shared, against 34.0 for the declared line. S26-0624, a new deposit, is HEK293 (ICR-0002) at 100.0 with 28 shared.
   - The work **agrees**
4. REVIEW: S26-0617, declared ICR-0044 (74.6), has best match K-562 (ICR-0003) at Tanabe 82.5, Masters query 70.3, Masters reference 100.0, and is the only sample with mixture\_flag Y. S26-0618 against its declared line ICR-0043 is 85.7, Masters 80.0 query and 92.3 reference.
   - The work **agrees**
5. INSUFFICIENT: S26-0621 has calls at only 5 scored loci, so its best-match fields are empty. S26-0625 has 13 called loci but compares with its PowerPlex 1.2 declared line ICR-0006 on only 7, since CSF1PO dropped out; declared\_tanabe is empty. Its best line on 8 or more loci is ICR-0012 at 40.0.
   - The work **agrees**
6. NO\_MATCH: S26-0619 (new deposit; best ICR-0007 at 50.0 on 8 loci) and S26-0620 (declared ICR-0012 at 44.0; best ICR-0007 at 60.9 on 8 loci).
   - The work **agrees**
7. S26-0615 is CONFIRMED against declared ICR-0019 at 97.8, although its best match is the resistant subline ICR-0022 at 100.0.
   - The work **agrees**
8. S26-0623 is CONFIRMED against ICR-0047 at 98.1 (26 shared) once the OL peaks at Penta E and FGA are left out. S26-0614 is CONFIRMED at 100.0 on 8 loci with 14 shared, counting ICR-0009's doubled homozygotes such as '12,12' once.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
