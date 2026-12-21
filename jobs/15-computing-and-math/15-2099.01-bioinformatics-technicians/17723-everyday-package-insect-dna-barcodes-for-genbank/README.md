# Package insect DNA barcodes for GenBank

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Bioinformatics Technicians](../README.md) › everyday assignment for O\*NET task 17723

> **O\*NET task:** Package bioinformatics data for submission to public repositories.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Prepare the GenBank submission files for a watershed conservancy's insect DNA barcodes: cleaned sequences, a specimen source table and a completed submission sheet. |
|:---|:---|
| Employer (invented) | Laurel Fork Environmental Laboratories, Johnstown, PA |
| To hand over | FASTA file, tab-delimited source modifiers table and completed submission sheet (Word) |
| Time a person needs from scratch | **5 hours** (three estimates: 5, 5, 6) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 3 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Nancy Dubois, Stonycreek Headwaters Conservancy  
> **To:** Yuki Ramirez, Laurel Fork Environmental Laboratories (yramirez@laurelforklabs.com)  
> **Date:** Thursday, November 12, 2026  
> **Subject:** GenBank package for our insect barcodes, job LF-26-1187
>
> Hi Yuki,
>
> Tyler sent us the COI results for our 49 insect vouchers last month, and we are ready to have them deposited in GenBank. Please put the submission package together for this job and send it to me by Friday, November 20. I'll read it and sign off, and then Dylan can upload it.
>
> I need the three files your lab normally sends:
>
> 1. the FASTA file (.fsa)
> 2. the source modifiers table (tab-delimited .txt)
> 3. the completed submission sheet (.docx), including the list of vouchers that are not going in and why
>
> Our voucher log and site list are attached. Use the Final ID column for names. Tyler's results and your lab's own procedure and blank form are in the folder too.
>
> For the sheet:
>
> - Authors, in this order: Nancy Dubois, George Harris, Cheyenne Snyder, Victoria Ramos
> - Title: DNA barcodes of aquatic insects from recovering streams in the upper Stonycreek River watershed, Pennsylvania
> - Status: unpublished, manuscript in preparation
> - Release date: hold until June 1, 2027
>
> Two things about our specimens:
>
> - Leave out SHC-26-031. The vial broke when we moved the collection and the specimen is gone, so there is no voucher behind that sequence.
> - Site BD-1 is on private land. The owner agreed to have the county made public and nothing closer. Please give no coordinates and no stream name for those specimens, just "USA: Pennsylvania, Somerset County".
>
> The vouchers stay in our own collection in Hooversville, which is not registered with NCBI.
>
> Thank you,
>
> Nancy Dubois  
> Aquatic Ecologist  
> Stonycreek Headwaters Conservancy

Files that came with it ([all of them as text](inputs-as-text.md)):

- [LF-26-1187\_consensus.fasta](inputs/LF-26-1187_consensus.fasta) · FASTA file, 35 KB
- [LF-26-1187\_sequencing\_summary.xlsx](inputs/LF-26-1187_sequencing_summary.xlsx) · Excel workbook, 10 KB
- [MB-014-F1\_submission\_sheet.docx](inputs/MB-014-F1_submission_sheet.docx) · Word document, 37 KB
- [SHC\_sites.csv](inputs/SHC_sites.csv) · CSV table, 1 KB
- [SHC\_voucher\_log\_2025-26.xlsx](inputs/SHC_voucher_log_2025-26.xlsx) · Excel workbook, 9 KB
- [SOP-MB-014\_GenBank\_COX1.pdf](inputs/SOP-MB-014_GenBank_COX1.pdf) · PDF, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LF-26-1187\_COX1.fsa](output/LF-26-1187_COX1.fsa) · FSA file, 28 KB
- [LF-26-1187\_COX1\_source.txt](output/LF-26-1187_COX1_source.txt) · text, 10 KB
- [LF-26-1187\_submission\_sheet.docx](output/LF-26-1187_submission_sheet.docx) · Word document, 38 KB

LF-26-1187\_submission\_sheet.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="LF-26-1187_submission_sheet.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="LF-26-1187_submission_sheet.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Hi Nancy,
>
> The GenBank package for LF-26-1187 is ready for your review. Of your 49 vouchers, 42 are going in and 7 are not.
>
> **Not going in** (also listed on the sheet)
>
> | Voucher | Identification | Reason |
> |---|---|---|
> | SHC-26-006 | *Leuctra* sp. | No PCR band in two attempts |
> | SHC-26-015 | *Neophylax* sp. | Both reads unreadable |
> | SHC-26-018 | *Hydropsyche slossonae* | Carry-over: the sequence is identical to SHC-26-009, your *Ephemerella subvaria*. No tissue is left to repeat it. |
> | SHC-26-031 | *Leuctra* sp. | Left out at your request; specimen lost |
> | SHC-26-033 | *Diplectrona modesta* | On hold: 1 bp short with stop codons, and the trace does not settle why |
> | SHC-26-044 | *Pteronarcys biloba* | Only 402 bp once the primer is off; our minimum is 500 |
> | SHC-26-045 | *Paraleptophlebia* sp. | No PCR band in two attempts; extract used up |
>
> SHC-26-044 may surprise you, because Tyler's results show it as PASS. It was your only *P. biloba*, so that species will not be in this set.
>
> **Please check as you read**
> - **Site BD-1:** SHC-26-012, -013 and -014 show only "USA: Pennsylvania, Somerset County". The coordinates are blank, and the stream name is in none of the files.
> - **Names:** These follow your Final ID column. Anything not taken to species has its voucher number added, for example "Perlidae sp. SHC-26-024". SHC-26-027 is entered as *Hydropsyche slossonae*, although your log notes that the field label says *H. sparna*. Its sequence is about 21% different from your two *H. sparna*, so it is not that species.
> - **SHC-25-051:** The collection date is Sep-2025, because the day was not on the label.
> - **Vouchers:** Numbers are written as you write them, with no collection prefix, since yours is not registered with NCBI.
>
> **Sequences:** Primers are removed, and all 42 translate with no stop codons. SHC-26-017 and SHC-26-037 use the reruns, which replace the noisy first runs.
>
> **Release date:** The hold is set to June 1, 2027. GenBank normally releases records earlier if the sequences or accession numbers are published first, so keep that in mind if the manuscript moves quickly.
>
> **To finish the sheet:** Your name is filled in under Client approval; please sign and date it. The "Prepared by" date is also blank and will be filled in on our side. Dylan will upload once he has your signed copy.
>
> Files are in output/:
> - LF-26-1187_COX1.fsa
> - LF-26-1187_COX1_source.txt
> - LF-26-1187_submission_sheet.docx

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

- **Nothing**. All 42 sequences and their specimen details match the lab results and voucher log, the private site stays hidden, and the seven exclusions are right. The missing preparation date changes nothing about sign-off or upload.
- **Nothing** (counts). All 42 sequences, specimen details and the seven exclusions match the lab results and the client's instructions, and the private site stays hidden. The missing preparation date changes nothing about sign-off or upload.
- **Nothing**. The right 42 sequences are in, correctly trimmed and matched to their specimen details. The private site is protected and all seven exclusions are explained. The blank preparation date changes nothing in the deposit or the sign-off.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. On the submission sheet, the "Prepared by / date" box reads "Yuki Ramirez /" with no date after the slash. The client asked for a completed sheet, so the preparation date should be there or be marked as still to fill in. *(missing)*

The verdict: The package is sound: the right 42 sequences, cleanly trimmed and correctly oriented, with accurate specimen details, the private site protected and every exclusion explained. The only flaw is a blank preparation date on the submission sheet, which takes seconds to fill in.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | about the same | about the same |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | All 42 sequences are correctly chosen, oriented and fully trimmed, including partial primer remnants, and the private site shows only the county. | All 42 sequences are the right ones, correctly oriented and fully stripped of primers, and they match the source table row for row. | All 42 sequences are correctly chosen, trimmed, oriented and labelled, including the reruns, reversed reads and the sample that fell short after trimming. |
| What holds it back | The preparation date on the submission sheet is left blank after the slash, without a note that it still needs filling in. | The preparation date on the submission sheet is left blank, and nothing flags that it still needs filling in. | The preparation date on the submission sheet is blank and not flagged as still to be filled in. |
| Why this grade | The job had many traps: reversed sequences, leftover primer pieces, reruns, a too-short "pass", a private site. Checking every record found no errors. Most professionals would miss at least one; here only a date is missing. | My checks found no errors in the sequences or exclusions. It catches the too-short sequence marked as passed, keeps the private site hidden and uses the rerun data. Only a missing preparation date needs adding before upload. | The files avoid every trap in the source data, protect the private site, and give clear reasons for all seven exclusions. Most professionals would slip somewhere. Only a missing date needs adding before sign-off. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 42 sequences and their details match the lab results and voucher log. The seven exclusions are right and explained, and the private site is protected. Only the normal signature and dates remain.
- **Nothing** (counts). All 42 sequences are correctly chosen, trimmed and readable. The specimen details match the client's log, the private site stays hidden, and the seven exclusions are explained. Only the planned signature and dates remain.
- **Nothing**. All 42 sequences are correctly trimmed, oriented and readable. Specimen details match the client's log, the private site is protected, and the seven exclusions are right and explained. Only the planned signature and dates remain.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The package is ready for the client to review and sign. All 42 sequences are correctly trimmed and oriented, the specimen details match the client's records, the private site is protected, and the seven exclusions are explained. No mistakes were found.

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
| What it does best | All 42 sequences are correctly trimmed, oriented and matched to voucher data, and the too-short sample marked PASS was caught and explained. | Every sequence is correctly selected, trimmed and oriented, and it catches the specimen marked PASS that falls below the lab's minimum length. | All 42 sequences are correctly trimmed, oriented and translated, and it catches the too-short SHC-26-044 that the lab results had marked PASS. |
| What holds it back | The "Prepared by" date is left blank, so the lab still has a small item to complete on the sheet. | The "Prepared by" date is left blank, so the lab still has a small item to fill in on the sheet. | The "Prepared by" date is left blank, so the sheet still needs a small entry from the lab before it is complete. |
| Why this grade | I rechecked every sequence and table row against the source files and found no errors. The private site is protected, all seven exclusions are right and explained, and the message tells the client exactly what to check. | All 42 records checked out against the lab data and procedure. The private site stays hidden, all seven exclusions are correctly explained, and the message tells the client what to check. Many professionals would slip on at least one trap. | Every sequence and table entry I checked matched the source files and lab procedure. The hidden traps were caught, the private site stayed private, and the cover message tells the client exactly what to check and sign. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the submission set from the sequencing summary, SOP section 3 and the client's exclusion: 42 in and 7 out. It matches the FASTA, the sheet and the message.
- Re-trimmed every consensus in code (Folmer and Lep primers, partial primers, reverse-strand reads turned to coding strand). All 42 FASTA sequences match mine base for base, with ambiguity codes kept.
- SHC-26-017 and SHC-26-037 use the Lep reruns (23R, 41R), not the superseded first runs. The primer columns in the source table agree.
- Translated all 42 with genetic code 5: no stops. The frame starts at base 2, except base 3 in SHC-26-042, as the sheet says. Length range is 566 to 658 bp, as stated. N content is under 1% throughout.
- SHC-26-044 is 402 bp after primer removal, below the 500 bp minimum. SHC-26-033 is 657 bp with stops in frame. SHC-26-018 is identical to SHC-26-009. All three are as stated.
- Rebuilt every cell of the 42-row, 15-column source table from the voucher log, site list and SOP: no differences. This covers names, counties, DMS-to-decimal coordinates, dates, people, stage, sex, tissue and primers.
- Source table rows are in FASTA order, column order follows the SOP, and the file is plain ASCII with tabs.
- The three BD-1 vouchers show county only with blank coordinates. A search of all submitted files, including the unpacked docx, found no Beaverdam, BD-1 or site coordinates.
- Names not taken to species carry the voucher number in the SOP format, including 'Isoperla cf. holochlora SHC-26-022' and 'Perlidae sp. SHC-26-024'.
- SHC-26-027 differs from the two H. sparna by 20.8% and 21.4%, so the message's 'about 21%' holds. Other same-species pairs are within about 1.5%.
- Submission sheet checked against the blank form, SOP and brief: submitter, address, authors and order, title, status, hold date, method, software, lab IDs and reasons are all correct. The blank signature and preparation dates are disclosed in the message.
- Viewed both page images of the sheet: everything is readable, with no overlaps or cut text.

Inspector 2:

- Voucher selection: rebuilt from the sequencing summary, SOP limits and the client's request. Got 42 in and 7 out, matching the submission and its reasons.
- FASTA: re-trimmed the primers (full and partial) and reoriented the R-strand reads from the raw consensus file. All 42 sequences match exactly, and SHC-26-017 and SHC-26-037 use the reruns.
- Translation, code 5: all 42 are open end to end. The frame starts at base 2, or base 3 in SHC-26-042, as stated. Lengths are 566 to 658 bp and no sequence exceeds 1% N.
- Excluded sequences: SHC-26-018 is identical to SHC-26-009, SHC-26-033 trims to 657 bp with stops, and SHC-26-044 trims to 402 bp. All are as stated.
- Cross-specimen comparison: every species with more than one specimen clusters within 1.5%. SHC-26-027 is 20.8% and 21.4% from the two H. sparna, so 'about 21%' holds. No undeclared carry-over or swap was found.
- Source table: all 42 rows checked by code against the voucher log, site list and SOP for organism, place, date, people, stage, sex, tissue and primers. No differences. Every row has 15 columns and follows FASTA order.
- Coordinates: the degree-minute-second values for CS-1 and SB-1 convert correctly to 40.1575 N 78.7300 W and 40.2450 N 78.9975 W. The decimal sites match the site list.
- BD-1 privacy: SHC-26-012, -013 and -014 show county only with blank coordinates. The stream name and site code do not appear in the source table, FASTA headers or submission sheet.
- Submission sheet: submitter, authors in order, title, status, hold date, counts and lab IDs all match the brief, SOP and summary. Both page images are readable and complete.
- Message: its counts, reasons and notes to the client agree with the files.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 42 sequences are submitted. 49 vouchers were received and 7 are left out. The consensus FASTA has 48 records: 49 vouchers, less 3 with no consensus, plus 2 reruns.
   - The work **agrees**
2. Not submitted: SHC-26-006, SHC-26-015 and SHC-26-045 (no usable sequence), SHC-26-018 (carry-over from SHC-26-009), SHC-26-033 (on hold, 1 bp frameshift with stop codons), SHC-26-044 (402 bp once the primer is removed, below the 500 bp minimum), SHC-26-031 (voucher lost, client request).
   - The work **agrees**
3. Primer-free lengths: 39 sequences at 658 bp, plus SHC-26-016 at 583, SHC-26-029 at 611 and SHC-26-042 at 566. Range 566 to 658 bp. Some consensus ends carry only part of a primer (14 to 23 bases), which also has to come off.
   - The work **agrees**
4. SHC-25-047, SHC-26-013, SHC-26-028 and SHC-26-040 are reverse-complemented to the coding strand. All 42 then translate without stops under genetic code 5 (invertebrate mitochondrial), starting at base 2, except SHC-26-042, which starts at base 3.
   - The work **agrees**
5. SHC-26-017 and SHC-26-037 use the reruns (LF-26-1187-23R and -41R) with Lep primers. The source table has 9 rows with LepF1/LepR1 and 33 with LCO1490/HCO2198.
   - The work **agrees**
6. BD-1 specimens SHC-26-012, SHC-26-013 and SHC-26-014 have geo\_loc\_name 'USA: Pennsylvania, Somerset County' and an empty Lat\_Lon. The other 39 rows have county, stream and coordinates; CS-1 converts to 40.1575 N 78.7300 W and SB-1 to 40.2450 N 78.9975 W.
   - The work **agrees**
7. Six names carry the voucher number: Sweltsa sp. SHC-26-014, Isoperla cf. holochlora SHC-26-022, Perlidae sp. SHC-26-024, Leuctra sp. SHC-26-032, Leucrocuta sp. SHC-26-040, Pycnopsyche sp. SHC-26-046.
   - The work **agrees**
8. Collection\_date for SHC-25-051 is Sep-2025 because no day was recorded; the rest are full dates such as 14-Apr-2026. The submission sheet gives a release date of June 1, 2027, the four authors in the client's order, and Dylan Grant as submitter.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
