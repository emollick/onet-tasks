# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ampsort\_3.0\_test\_plan\_filled.xlsx

[Open the file](output/ampsort_3.0_test_plan_filled.xlsx) · Excel workbook, 93 KB

**Sheet: Run info**

| ampsort 3.0 acceptance test |   |
|---|---|
| Release under test | ampsort\_3.0rc1.py (6 Feb 2026) |
| Compared with | ampsort\_2.3.py (production) |
| Plan written by | Christopher Delgado, 9 Feb 2026 |
| Tester | Selam Dubois |
| Date(s) tested | 10 Feb 2026 |
| Computer / OS | Linux virtual machine, Ubuntu 24.04 LTS, 64-bit |
| Python version | 3.13.18. Default MiFish run repeated on 3.12.3 with identical output. 3.8 itself not available to test. |
| Recommendation | HOLD. Open issues: 2 Blocker, 4 Major, 5 Minor. Plan cases: 15 Pass, 8 Fail. Own tests: 9 Pass, 9 Fail. Issue numbers are the ones in the feedback document for Dmitri. |
| MiFish test set | mifish\_testset.fastq.gz with samplesheet\_mifish.csv. 2.3 can't read .gz, so unzip a copy for it. |
| 16S test set | 16s\_testset.fastq with samplesheet\_16s.csv. Forward reads only, the 16S prep is two-step PCR. |
| 16S settings | --fwd-primer GTGYCAGCMGCCGCGGTAA --rev-primer GGACTACNVGGGTWTCTAAT --min-len 240 --max-len 260 |
| Truth table | The Truth table tab has one row per read: where it came from, which direction it was sequenced in, how many errors I put in each tag and primer, insert length, expected errors of the insert, and where it should end up at default settings (16S settings for the 16S set). Inserts are random sequence, … |
| Blocker | Wrong sequence, quality or sample goes into the results and nothing tells you. |
| Major | A documented function doesn't work as described, and it costs reads, misleads a client report or breaks the nightly run. |
| Minor | Cosmetic, or there is an easy way round it. |
| Release rule | Goes to production with no open Blocker or Major. Open Minors are fine if they're listed in the release notes. |

**Sheet: Test cases**

| ID | Area | What to do | Expected | Actual | Result | Issue no. | Notes |
|---|---|---|---|---|---|---|---|
| TC-01 | Start-up | Run with --version, then with --help. | Version says 3.0rc1. Help lists every option in the release notes, with the same defaults. | Version says ampsort 3.0rc1. Help lists every option in the release notes, and every default agrees. | Pass |   |   |
| TC-02 | Against 2.3 | MiFish set through 2.3 with --min-meanq 0, and through 3.0 with --orient fwd --max-ee off. | Every sample FASTQ that 3.0 writes is identical to the 2.3 file. Samples with no reads have no file in 3.0. | 7 sample files identical. 6 differ: CAB-01, CAB-02, CAB-03, KHB-01, KHB-02 and WPT-02 are each one read short in 3.0 (478 passed, 2.3 has 484). No file for EB-19, FB-1105, NTC-19, as expected. | Fail | 4 | Major. All 6 missing reads have an insert of exactly 200, e.g. MF00204 (KHB-02), MF00327 (CAB-02). |
| TC-03 | Counts | MiFish set at default settings. | run\_totals.csv matches scenario A on the Expected counts tab. | no\_tag 43, tag\_jump 14, no\_primer 22, too\_short 21 all match.<br>too\_long 28, expected 17.<br>high\_ee 12, expected 17.<br>passed 1001, expected 1007. | Fail | 1, 4 | 11 reads of exactly 200 rejected (issue 4). 5 reversed reads over the error limit let through (issue 1). -11 + 5 = -6 passed. I sorted the set with a separate script of my own and it agrees with your expected counts in all 8 scenarios and with every row of the Truth table. |
| TC-04 | Counts | Same run, summary.csv. | Every sample on the sheet has a row and the numbers match the MiFish per-sample table. | 14 rows, expected 16. FB-1105 and NTC-19 are missing. 4 rows match (PTF-01, ABC-01, ABC-02, EB-19). The other 10 are off in too\_long, high\_ee or passed. | Fail | 1, 4, 5 | Major. The two missing rows are the field blank and the PCR no-template, both 0 reads (issue 5). The number differences are issues 1 and 4. Rows are in A-Z order; 2.3 kept sheet order. |
| TC-05 | Counts | Same run, add up the categories. | Categories add up to the total. In each summary row, assigned = too\_short + too\_long + high\_ee + passed. Reads in each FASTQ = passed. | Categories add up to 1141. assigned adds up in all 14 rows. Reads in each FASTQ = passed in all 14. | Pass |   | Same check on the 16S run also adds up (576). True only when the output folder is new, see own-1. |
| TC-06 | Orientation | Same run. Take the reads that were sequenced in reverse and passed. | Header ends in orient=rc. Sequence is forward, with tags and primers gone, and every base still has the quality score it was sequenced with. | 527 reads. Header and sequence right in all 527. Quality wrong in all 527: scores are still in the original sequencing order, so on average 88% of bases carry another base's score. | Fail | 1 | Blocker. Example MF00004 (KHB-01). Also lets 5 reads over the limit through: MF00102, MF00218, MF00682, MF00757, MF00966. |
| TC-07 | Orientation | Same run, reads that were already forward. | No orient=rc. Sequence and quality are an exact slice of the input read. | 474 reads. No orient=rc on any. Sequence and quality are an exact slice of the input in all 474. | Pass |   |   |
| TC-08 | Tags | Same run, reads marked tag\_jump in the truth table. | All 14 are in rejects.tsv as tag\_jump. None are in a sample file. | All 14 are in rejects.tsv as tag\_jump, and no other read is. None in a sample file. | Pass |   | 6 forward, 8 reverse. |
| TC-09 | Tags | MiFish set with --tag-mm 0. | no\_tag matches scenario F. | no\_tag 201, as scenario F. | Pass |   | tag\_jump, no\_primer and too\_short also match. too\_long, high\_ee and passed are off by the same reads as TC-03. |
| TC-10 | Tags | MiFish set with --tag-mm 2. | Warns about tags that are 4 or fewer bases apart, names them, and finishes. | Finishes, exit 0, with 3 warnings: GACATTGG/TGCTCTGG, TAGTCCGA/TGCTCTGG, GCCAATAA/GTGACGAA. | Pass |   | Checked separately: those are the only pairs 4 or fewer apart. 1023 passed, none in the wrong sample. |
| TC-11 | Primers | MiFish set with --primer-mm 1, then 0. | no\_primer matches scenarios E and D. | --primer-mm 1: no\_primer 118, as scenario E.<br>--primer-mm 0: no\_primer 327, as scenario D. | Pass |   | The MiFish primers have no degenerate bases, so this doesn't exercise issue 3. |
| TC-12 | Length | Default run, reads with inserts of 139 and 140. | 139 is too\_short, 140 is kept. | 139: all 6 reads too\_short. 140: all 12 kept. | Pass |   |   |
| TC-13 | Length | Default run, reads with inserts of 200 and 201. | 200 is kept, 201 is too\_long. | 200: all 11 reads rejected as too\_long.<br>201: all 7 too\_long. | Fail | 4 | Major. 6 forward, 5 reverse, e.g. MF00204, MF00059. With --max-len 201 all 11 are kept and 201 is still rejected. |
| TC-14 | Expected errors | MiFish set with --orient fwd. | high\_ee matches scenario C. Work out the expected errors for a few reads near 1.0 separately and check they fall the right side of the limit. | high\_ee 4, as scenario C. Worked out separately: MF00281 0.914, MF01058 0.928, MF00060 0.979 kept; MF00895 1.115, MF00026 1.177, MF00998 1.222 rejected. All on the right side. | Pass |   | Forward reads only. With --orient both the filter goes wrong on reversed reads (issue 1). too\_long and passed are off by the 6 reads in TC-02. |
| TC-15 | Degenerate primers | 16S set with the 16S settings. | run\_totals.csv matches scenario G and summary.csv matches the 16S per-sample table. | no\_primer 29, expected 17. passed 516, expected 528. Other categories match. summary.csv: 7 of 8 rows low by 1 to 3 reads; only EB-22 matches. | Fail | 3 | Major. 12 good reads lost, all with A at the V in the reverse primer, e.g. BA00119 (ZYMO-2), BA00183 (HS-01). |
| TC-16 | Degenerate primers | 16S set with the 16S settings and --primer-mm 0. | no\_primer matches scenario H. Every read with no primer errors in the truth table gets past the primer step. | no\_primer 323, expected 194. passed 227, expected 351. 129 reads with no primer errors are rejected. | Fail | 3 | Major. All 129 have A at the V in the reverse primer, e.g. BA00001, BA00002, BA00003. |
| TC-17 | .gz | MiFish set as .fastq.gz and unzipped, default settings. | Same output either way. | Every output file identical. | Pass |   |   |
| TC-18 | .gz | MiFish set with --gzip. | Files are .fastq.gz, open normally, and contain the same reads as the plain run. | 14 .fastq.gz files. All open and test clean with gzip, and unzip to exactly the plain-run files. summary.csv identical. | Pass |   |   |
| TC-19 | Dry run | MiFish set with --dry-run and an --out name that doesn't exist yet. | Totals on screen match the real run. No folder is made. | Screen output identical to the real run. No folder made. | Pass |   |   |
| TC-20 | Sample sheet | Copy the MiFish sheet. Put the tags in lower case, add a few trailing spaces, save as Excel CSV UTF-8 (BOM, CRLF). | Same output as the original sheet. | Every output file identical. | Pass |   | Spaces were added to tags and sample IDs. A space in a column heading is different, see own-9. |
| TC-21 | Sample sheet | Copy the MiFish sheet and delete the tag\_f column. | Stops, names the column, exit code 2, no output folder. | "sample sheet has no column: tag\_f". Exit code 2. No folder. | Pass |   |   |
| TC-22 | Sample sheet | Copy the MiFish sheet and give CAB-03 the same two tags as CAB-02. | Stops, names both samples, exit code 2, no output folder. | Stops and names CAB-02 and CAB-03. No folder. Exit code 0, expected 2. | Fail | 6 | Major. The nightly script would read 0 as finished. |
| TC-23 | Bad FASTQ | Cut the MiFish FASTQ off in the middle of a record. | Stops, gives the record number, exit code 3. | Cut inside record 501 in four places (after the header, in the sequence, after the plus line, in the quality). Each time: names record 501, exit code 3. | Pass |   | Done on the unzipped file. A cut .gz gives code 3 but no record number, see own-13. |
| own-1 | Output folder | Default MiFish run twice with the same --out. | Second run replaces the first (release notes, Output). | Every sample file doubles: 2002 reads where summary.csv says 1001. MF00001 is in CAB-01.fastq twice. No warning, exit 0. | Fail | 2 | Blocker. Same test on 2.3 replaces the files correctly. |
| own-2 | Output folder | Same --out for (a) two different read files, (b) a run that stopped on a cut .gz and then the good file, (c) a plain run and then --gzip. | Only the last run's reads are in the folder. | (a) CAB-01.fastq has 91 reads, summary.csv says 60.<br>(b) 1501 reads, should be 1001.<br>(c) Both .fastq and .fastq.gz for every sample, from different runs. | Fail | 2 | Blocker. For (a) I split the MiFish set after read 500. |
| own-3 | Degenerate primers | One made-up primer pair, each of the 15 IUPAC codes in turn in the forward and then the reverse primer, read base A, C, G, T or N, both directions, --primer-mm 0. 300 checks. | Base accepted only if the code stands for it. N in a read always a mismatch. | Forward primer: all 15 codes right. Reverse primer: 13 right, B and V wrong (V takes T and refuses A, B takes A and refuses T). N in a read is always a mismatch. 292 of 300 right. | Fail | 3 | Major. Same cause as TC-15 and TC-16, and shows B is affected too. |
| own-4 | Degenerate primers | 16S set with the 16S settings, but N typed in place of the V: --rev-primer GGACTACNNGGGTWTCTAAT. | If issue 3 is only about V, this should give scenarios G and H. | Matches G (no\_primer 17, passed 528, same reads in the same samples) and, with --primer-mm 0, H (no\_primer 194, passed 351). | Pass |   | Pins issue 3 on the V. Slightly looser than the real primer, because T is allowed there too. |
| own-5 | Tags | Two tags 2 apart at default --tag-mm. Reads halfway between them, 1 off, 2 off, and with N in the tag. | Warning. Halfway and 2 off go to no\_tag, 1 off is kept, N counts as a mismatch. | As expected. | Pass |   |   |
| own-6 | Orientation | (a) Reversed read with a comment in its header. (b) Sheet where the same two tags are used both ways round for two samples. | (a) orient=rc added after the comment. (b) Each read goes to its own sample. | As expected. | Pass |   |   |
| own-7 | Rejects | rejects.tsv from the default MiFish and 16S runs. | One row for every read that didn't pass, none for reads that did. Sample is - if never assigned. | 140 rows MiFish, 60 rows 16S. Each read is in exactly one place, and the sample is filled in only for assigned reads. | Pass |   | Reasons are wrong only for the reads in issues 1, 3 and 4. |
| own-8 | Sample sheet | N in a tag, empty tag, sample ID used twice, tags of different lengths, empty sheet, sheet not there. | Stops with a message, exit code 2, no folder. | As expected for all six. | Pass |   |   |
| own-9 | Sample sheet | A stray space in a column heading (" tag\_f"). | Fine (release notes, Sample sheet). | Stops: "no column: tag\_f". Exit code 2. | Fail | 9 | Minor. Stops safely; delete the space. |
| own-10 | Sample sheet | Accented letter in a site name, saved as ordinary Excel CSV instead of CSV UTF-8. | Runs, or stops with a message and exit code 2. | Python traceback (UnicodeDecodeError), exit code 1. No folder. | Fail | 7 | Minor. Save as CSV UTF-8 instead. |
| own-11 | Sample sheet | Sample ID of CAB-03 left blank, tags still there. | Stops, or at least warns. (Release notes don't say.) | No message, exit 0. Row ignored. CAB-03's reads become tag\_jump: 78 instead of 14. | Fail | 10 | Minor, not in the release notes. |
| own-12 | Bad FASTQ | MiFish .gz with 40 bytes overwritten in the middle. | Stops, exit code 3. | Python traceback (zlib.error), exit code 1. | Fail | 7 | Minor. Same cause as own-10. |
| own-13 | Bad FASTQ | MiFish .gz cut off at 100,000 bytes. | Stops, gives the record number, exit code 3. | Exit code 3. Message says the compressed file ended early, but gives no record number. 500 reads stay behind in the sample files. | Fail | 8 | Minor. The reads left behind matter because of issue 2, see own-2. |
| own-14 | FASTQ format | Windows line endings; lower-case bases; quality one character short; extra blank line at the end; empty file; file not there. | First two same as the normal run. Others follow the four-line rule and exit codes. | First two identical. Short quality: names record 1, code 3. Blank line at the end: stops at record 1142, code 3. Empty file: all zeros, code 0. Not there: code 3. | Pass |   | 2.3 accepts a blank line at the end. 3.0 stops on it. |
| own-15 | Options | (a) Values that aren't valid: --max-ee abc, --max-len abc, --orient rev, X in a primer. (b) Values that can't work: --min-len 240 with --max-len left at 200, --tag-mm -1, --max-ee nan. | Stops, exit code 2. | (a) All four: message, exit code 2.<br>(b) All three run and exit 0. The first two pass no reads; nan turns the error filter off. | Fail | 11 | Minor. (b) is not in the release notes. First one is easy to do on a 16S run. |
| own-16 | Length | Insert of 0 bases, and a read one base too short to hold both tags and primers. | too\_short, then no\_tag. | As expected. | Pass |   |   |
| own-17 | Size | 384 samples, 20,000 made-up reads in both directions, no more than 64 files open at once. | Finishes. Every read in its own sample. | Under 2 seconds. All 20,000 in the right sample. | Pass |   |   |
| own-18 | Going live | 3.0 started the way 2.3 is: reads, sheet, outdir, --min-meanq 25. | Refuses with exit code 2, since the options changed. | Refuses, exit code 2, nothing written. | Pass |   | The command in nightly\_sort.sh has to change when 3.0 goes in. I haven't seen that script. |

**Sheet: Expected counts**

| Run totals by scenario |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Scenario | Test set | Options | total | no\_tag | tag\_jump | no\_primer | too\_short | too\_long | high\_ee | passed |
| A | MiFish | defaults | 1141 | 43 | 14 | 22 | 21 | 17 | 17 | 1007 |
| B | MiFish | --orient fwd --max-ee off | 1141 | 616 | 6 | 16 | 10 | 9 | 0 | 484 |
| C | MiFish | --orient fwd | 1141 | 616 | 6 | 16 | 10 | 9 | 4 | 480 |
| D | MiFish | --primer-mm 0 | 1141 | 43 | 14 | 327 | 21 | 17 | 17 | 702 |
| E | MiFish | --primer-mm 1 | 1141 | 43 | 14 | 118 | 21 | 17 | 17 | 911 |
| F | MiFish | --tag-mm 0 | 1141 | 201 | 14 | 18 | 21 | 17 | 17 | 853 |
| G | 16S | 16S settings | 576 | 18 | 0 | 17 | 0 | 0 | 13 | 528 |
| H | 16S | 16S settings, --primer-mm 0 | 576 | 18 | 0 | 194 | 0 | 0 | 13 | 351 |
| MiFish per sample, scenario A |   |   |   |   |   |   |   |   |   |   |
| sample\_id | assigned | too\_short | too\_long | high\_ee | passed |   |   |   |   |   |
| CAB-01 | 94 | 1 | 1 | 1 | 91 |   |   |   |   |   |
| CAB-02 | 74 | 2 | 0 | 1 | 71 |   |   |   |   |   |
| CAB-03 | 63 | 0 | 3 | 2 | 58 |   |   |   |   |   |
| PTF-01 | 95 | 2 | 2 | 1 | 90 |   |   |   |   |   |
| PTF-02 | 110 | 1 | 1 | 1 | 107 |   |   |   |   |   |
| WPT-01 | 86 | 0 | 2 | 0 | 84 |   |   |   |   |   |
| WPT-02 | 55 | 2 | 1 | 4 | 48 |   |   |   |   |   |
| ABC-01 | 101 | 3 | 3 | 1 | 94 |   |   |   |   |   |
| ABC-02 | 69 | 0 | 0 | 2 | 67 |   |   |   |   |   |
| KHB-01 | 94 | 4 | 1 | 2 | 87 |   |   |   |   |   |
| KHB-02 | 66 | 2 | 2 | 0 | 62 |   |   |   |   |   |
| KHB-03 | 44 | 3 | 1 | 2 | 38 |   |   |   |   |   |
| FB-1105 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |
| EB-19 | 3 | 0 | 0 | 0 | 3 |   |   |   |   |   |
| NTC-19 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |
| MOCK-F3 | 108 | 1 | 0 | 0 | 107 |   |   |   |   |   |
| 16S per sample, scenario G |   |   |   |   |   |   |   |   |   |   |
| sample\_id | assigned | too\_short | too\_long | high\_ee | passed |   |   |   |   |   |
| HS-01 | 89 | 0 | 0 | 6 | 83 |   |   |   |   |   |
| HS-02 | 77 | 0 | 0 | 1 | 76 |   |   |   |   |   |
| HS-03 | 57 | 0 | 0 | 0 | 57 |   |   |   |   |   |
| HS-04 | 95 | 0 | 0 | 3 | 92 |   |   |   |   |   |
| HS-05 | 58 | 0 | 0 | 3 | 55 |   |   |   |   |   |
| HS-06 | 69 | 0 | 0 | 0 | 69 |   |   |   |   |   |
| EB-22 | 4 | 0 | 0 | 0 | 4 |   |   |   |   |   |
| ZYMO-2 | 92 | 0 | 0 | 0 | 92 |   |   |   |   |   |

**Sheet: Truth table**

| read\_id | set | sample\_id | orientation | kind | tag\_f\_errors | tag\_r\_errors | fwd\_primer\_errors | rev\_primer\_errors | insert\_len | insert\_ee | expected\_at\_defaults |
|---|---|---|---|---|---|---|---|---|---|---|---|
| MF00001 | mifish | CAB-01 | fwd | standard | 0 | 0 | 0 | 0 | 170 | 0.059 | passed |
| MF00002 | mifish | KHB-01 | fwd | low\_quality | 0 | 0 | 0 | 0 | 169 | 0.86 | passed |
| MF00003 | mifish | CAB-01 | fwd | standard | 0 | 0 | 0 | 3 | 171 | 0.061 | no\_primer |
| MF00004 | mifish | KHB-01 | rev | standard | 0 | 0 | 0 | 0 | 166 | 0.057 | passed |
| MF00005 | mifish | ABC-01 | rev | standard | 0 | 0 | 1 | 0 | 171 | 0.061 | passed |
| MF00006 | mifish | WPT-01 | rev | standard | 0 | 0 | 2 | 0 | 175 | 0.063 | passed |
| MF00007 | mifish | PTF-02 | rev | standard | 0 | 0 | 2 | 0 | 167 | 0.06 | passed |
| MF00008 | mifish | ABC-01 | rev | dimer | 0 | 0 | 0 | 0 | 9 | 0.003 | too\_short |
| MF00009 | mifish | KHB-03 | fwd | standard | 0 | 0 | 0 | 3 | 166 | 0.056 | no\_primer |
| MF00010 | mifish | KHB-03 | fwd | standard | 0 | 1 | 0 | 0 | 170 | 0.057 | passed |
| MF00011 | mifish | WPT-01 | fwd | standard | 1 | 0 | 0 | 0 | 169 | 0.056 | passed |
| MF00012 | mifish | ABC-02 | fwd | standard | 0 | 0 | 0 | 0 | 169 | 0.056 | passed |
| MF00013 | mifish | ABC-01 | fwd | standard | 0 | 0 | 1 | 0 | 171 | 0.058 | passed |
| MF00014 | mifish | WPT-02 | fwd | standard | 0 | 0 | 0 | 0 | 168 | 0.056 | passed |
| MF00015 | mifish | WPT-01 | fwd | standard | 0 | 0 | 0 | 0 | 182 | 0.06 | passed |
| MF00016 | mifish | MOCK-F3 | rev | standard | 0 | 1 | 0 | 1 | 169 | 0.061 | passed |
| MF00017 | mifish | PTF-01 | fwd | standard | 0 | 0 | 0 | 0 | 168 | 0.062 | passed |
| MF00018 | mifish | PTF-02 | fwd | standard | 0 | 0 | 0 | 0 | 173 | 0.06 | passed |
| MF00019 | mifish | CAB-02 | fwd | standard | 0 | 0 | 0 | 0 | 182 | 0.062 | passed |
| MF00020 | mifish | PTF-01 | rev | standard | 0 | 0 | 0 | 2 | 170 | 0.061 | passed |
| MF00021 | mifish | MOCK-F3 | fwd | standard | 0 | 0 | 0 | 0 | 179 | 0.062 | passed |
| MF00022 | mifish | PTF-02 | fwd | length\_edge | 0 | 0 | 0 | 0 | 201 | 0.066 | too\_long |
| MF00023 | mifish | WPT-02 | rev | low\_quality | 0 | 0 | 0 | 0 | 182 | 1.653 | high\_ee |
| MF00024 | mifish | PTF-01 | rev | length\_edge | 0 | 0 | 0 | 0 | 201 | 0.072 | too\_long |
| MF00025 | mifish | CAB-01 | rev | standard | 0 | 0 | 0 | 0 | 174 | 0.061 | passed |
| MF00026 | mifish | ABC-02 | fwd | low\_quality | 0 | 0 | 0 | 0 | 168 | 1.177 | high\_ee |
| MF00027 | mifish | CAB-02 | rev | standard | 0 | 0 | 0 | 2 | 169 | 0.058 | passed |
| MF00028 | mifish | PTF-02 | fwd | standard | 0 | 0 | 0 | 0 | 164 | 0.057 | passed |
| MF00029 | mifish | KHB-01 | rev | standard | 0 | 0 | 0 | 0 | 167 | 0.058 | passed |
| MF00030 | mifish | CAB-03 | rev | low\_quality | 0 | 0 | 0 | 0 | 179 | 1.54 | high\_ee |
| MF00031 | mifish | ABC-01 | fwd | standard | 0 | 0 | 2 | 0 | 171 | 0.056 | passed |
| MF00032 | mifish | KHB-01 | rev | standard | 0 | 0 | 0 | 1 | 170 | 0.063 | passed |
| MF00033 | mifish | CAB-01 | rev | standard | 0 | 0 | 0 | 0 | 164 | 0.059 | passed |
| MF00034 | mifish | PTF-01 | rev | low\_quality | 0 | 0 | 0 | 0 | 172 | 0.446 | passed |
| MF00035 | mifish | KHB-03 | rev | standard | 0 | 2 | 0 | 0 | 170 | 0.054 | no\_tag |
| MF00036 | mifish | WPT-02 | fwd | standard | 0 | 0 | 0 | 0 | 170 | 0.062 | passed |
| MF00037 | mifish | CAB-02 | rev | standard | 0 | 0 | 0 | 0 | 175 | 0.062 | passed |
| MF00038 | mifish | KHB-03 | fwd | low\_quality | 0 | 0 | 0 | 0 | 175 | 0.495 | passed |
| MF00039 | mifish | PTF-02 | rev | standard | 0 | 0 | 0 | 0 | 169 | 0.06 | passed |
| MF00040 | mifish | WPT-01 | fwd | standard | 0 | 0 | 0 | 1 | 172 | 0.058 | passed |
| MF00041 | mifish | MOCK-F3 | fwd | standard | 0 | 0 | 0 | 0 | 172 | 0.058 | passed |
| MF00042 | mifish | WPT-01 | rev | standard | 0 | 0 | 1 | 0 | 179 | 0.064 | passed |
| MF00043 | mifish | CAB-02 | rev | standard | 0 | 0 | 0 | 0 | 172 | 0.06 | passed |
| MF00044 | mifish | PTF-01 | rev | standard | 0 | 0 | 0 | 0 | 169 | 0.061 | passed |
| MF00045 | mifish | ABC-01 | rev | standard | 0 | 0 | 0 | 0 | 169 | 0.057 | passed |
| MF00046 | mifish | KHB-03 | fwd | standard | 0 | 0 | 0 | 0 | 172 | 0.057 | passed |
| MF00047 | mifish | KHB-03 | rev | standard | 0 | 0 | 0 | 0 | 170 | 0.06 | passed |
| MF00048 | mifish | MOCK-F3 | fwd | standard | 0 | 0 | 2 | 0 | 171 | 0.056 | passed |
| MF00049 | mifish | PTF-01 | rev | standard | 0 | 1 | 1 | 0 | 170 | 0.06 | passed |
| MF00050 | mifish | ABC-02 | fwd | standard | 0 | 0 | 0 | 0 | 164 | 0.056 | passed |
| MF00051 | mifish | PTF-01 | fwd | standard | 0 | 0 | 0 | 1 | 170 | 0.058 | passed |
| MF00052 | mifish | ABC-02 | fwd | standard | 1 | 0 | 0 | 3 | 170 | 0.059 | no\_primer |
| MF00053 | mifish | KHB-03 | fwd | length\_edge | 0 | 0 | 0 | 0 | 139 | 0.049 | too\_short |
| MF00054 | mifish | CAB-02 | fwd | dimer | 0 | 0 | 0 | 0 | 3 | 0.001 | too\_short |
| MF00055 | mifish | PTF-02 | rev | standard | 1 | 0 | 0 | 0 | 169 | 0.064 | passed |
| MF00056 | mifish | PTF-01 | rev | standard | 0 | 0 | 0 | 2 | 167 | 0.059 | passed |
| MF00057 | mifish | KHB-02 | fwd | standard | 0 | 0 | 0 | 0 | 168 | 0.059 | passed |
| MF00058 | mifish | KHB-01 | rev | standard | 0 | 0 | 0 | 0 | 170 | 0.061 | passed |
| MF00059 | mifish | KHB-02 | rev | length\_edge | 0 | 0 | 0 | 0 | 200 | 0.074 | passed |

… (1,658 more rows in the original file)

## ampsort\_3.0rc1\_feedback\_for\_Dmitri.docx

[Open the file](output/ampsort_3.0rc1_feedback_for_Dmitri.docx) · Word document, 46 KB

For Dmitri Gordon. Tested by Selam Dubois, 10 February 2026, against ampsort 2.3 and the release notes of 6 February.

#### Recommendation: hold

**3.0rc1 should not go live yet.** It has two blockers and four majors open, and our release rule is none of either. Production stays on 2.3.

The sorting itself is sound. Every read that 3.0rc1 wrote from the test sets went to the right sample with the right bases, in both directions. The problems are in what happens around that: quality scores on reversed reads, reused output folders, one complement table, one length limit, the summary and one exit code. Most look like small changes.

**What we need in rc2:** issues 1 to 6 fixed. Issues 7 to 11 are minor. They can stay open if the release notes list them.

**Timing:** the harbor sediment 16S job starts Monday 2 March, and 2.3 can’t do it. An rc2 by Friday 20 February would leave us a week to retest. If you have to choose an order, issues 2, 3, 4 and 5 are the ones that affect that job. Its reads are all forward, so issue 1 doesn’t, but it blocks everything from the ligation preps.

| **No.** | **Problem**                                                | **Severity** | **Looks like line** |
|---------|------------------------------------------------------------|--------------|---------------------|
| 1       | Quality scores aren’t reversed on reads flipped to forward | Blocker      | 199, 207            |
| 2       | Running into an existing folder adds to the old results    | Blocker      | 239, 242            |
| 3       | V and B in the reverse primer are matched wrongly          | Major        | 34                  |
| 4       | Inserts of exactly --max-len are rejected                  | Major        | 211                 |
| 5       | Samples with no reads are missing from summary.csv         | Major        | 253                 |
| 6       | Two samples with the same tag pair: stops, but exit code 0 | Major        | 323                 |
| 7       | Some unreadable files end in a traceback and exit code 1   | Minor        | 315, 351            |
| 8       | A cut-off .gz gives no record number                       | Minor        | 351                 |
| 9       | A space in a sample sheet heading isn’t accepted           | Minor        | 107                 |
| 10      | A sheet row with tags but no sample ID is dropped silently | Minor        | 113                 |
| 11      | Options that can’t work are accepted                       | Minor        | 311                 |

**Blocker:** wrong sequence, quality or sample goes into the results and nothing tells you. **Major:** a documented function doesn’t work as described, and it costs reads, misleads a client report or breaks the nightly run. **Minor:** cosmetic, or there is an easy way round it.

#### Blockers

Commands run from a folder holding the scripts, both read files and both sample sheets. Line numbers are in ampsort_3.0rc1.py as you sent it. I haven’t changed the script, so the causes are from reading it and from the pattern in the output.

##### 1. Quality scores aren’t reversed on reads flipped to forward

[TABLE]

##### 2. Running into an existing folder adds to the old results

[TABLE]

#### Majors

##### 3. V and B in the reverse primer are matched wrongly

[TABLE]

##### 4. Inserts of exactly --max-len are rejected

[TABLE]

##### 5. Samples with no reads are missing from summary.csv

| **Command**       | python3 ampsort_3.0rc1.py mifish_testset.fastq.gz samplesheet_mifish.csv --out i1                                                                                                                                                                           |
|-------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Expected**      | One row for every sample on the sheet, including samples that got no reads. 16 rows.                                                                                                                                                                        |
| **Got**           | 14 rows. FB-1105 (field blank) and NTC-19 (PCR no-template) aren’t there. Both got 0 reads.                                                                                                                                                                 |
| **Reads to grep** | No reads involved. grep -E "FB-1105\|NTC-19" i1/summary.csv finds nothing.                                                                                                                                                                                  |
| **How bad**       | **Major.** Blanks are on the sheet to show that a run was clean. With the row missing, you can’t tell a clean blank from one that was never on the sheet. And since empty FASTQs are gone in 3.0, nothing else in the folder shows it either.               |
| **Where**         | write_summary, line 253. It loops over per_sample, which only has samples that got a read. It needs the list from the sheet. Rows also come out in alphabetical order now. 2.3 kept sheet order, which we’d prefer, but the release notes don’t promise it. |

##### 6. Two samples with the same tag pair: stops, but exit code 0

[TABLE]

#### Minors

##### 7. Some unreadable files end in a traceback and exit code 1

[TABLE]

##### 8. A cut-off .gz gives no record number

[TABLE]

##### 9. A space in a sample sheet heading isn’t accepted

[TABLE]

The last two aren’t covered by the release notes, so they are requests more than bugs.

##### 10. A sheet row with tags but no sample ID is dropped silently

[TABLE]

##### 11. Options that can’t work are accepted

| **Command**       | python3 ampsort_3.0rc1.py 16s_testset.fastq samplesheet_16s.csv --fwd-primer GTGYCAGCMGCCGCGGTAA --rev-primer GGACTACNVGGGTWTCTAAT --min-len 240 --out i11; echo \$?                    |
|-------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Expected**      | Exit code 2, because the shortest length (240) is above the longest (200, the default).                                                                                                 |
| **Got**           | Runs, rejects everything, exit code 0. All 529 reads that reach the length step are too_long. --tag-mm -1 also runs and rejects everything. --max-ee nan runs and turns the filter off. |
| **Reads to grep** | Any 16S read.                                                                                                                                                                           |
| **How bad**       | **Minor.** The totals on screen give it away, but forgetting --max-len on a 16S run is an easy slip.                                                                                    |
| **Where**         | After get_args, line 311. There are no checks on the values after parsing.                                                                                                              |

#### What rc2 should give

Expected totals are from Christopher’s test plan. I sorted both sets separately and got the same numbers. Bold is where rc1 is off.

| **Run**                           |          | **no_tag** | **tag_jump** | **no_primer** | **too_short** | **too_long** | **high_ee** | **passed** |
|-----------------------------------|----------|------------|--------------|---------------|---------------|--------------|-------------|------------|
| MiFish, defaults                  | expected | 43         | 14           | 22            | 21            | 17           | 17          | 1007       |
|                                   | rc1      | 43         | 14           | 22            | 21            | **28**       | **12**      | **1001**   |
| MiFish, --orient fwd --max-ee off | expected | 616        | 6            | 16            | 10            | 9            | 0           | 484        |
|                                   | rc1      | 616        | 6            | 16            | 10            | **15**       | 0           | **478**    |
| MiFish, --orient fwd              | expected | 616        | 6            | 16            | 10            | 9            | 4           | 480        |
|                                   | rc1      | 616        | 6            | 16            | 10            | **15**       | 4           | **474**    |
| 16S settings                      | expected | 18         | 0            | 17            | 0             | 0            | 13          | 528        |
|                                   | rc1      | 18         | 0            | **29**        | 0             | 0            | 13          | **516**    |
| 16S settings, --primer-mm 0       | expected | 18         | 0            | 194           | 0             | 0            | 13          | 351        |
|                                   | rc1      | 18         | 0            | **323**       | 0             | 0            | **8**       | **227**    |

MiFish totals are out of 1141 reads and 16S out of 576. In the last row high_ee is low only because five of those reads are lost earlier, at the primer step (issue 3).

#### What works

- **Sorting and trimming:** forward reads are an exact slice of the input, bases and quality. Reversed reads have the right bases, sample and header.

- **Tags and tag jumps:** all 14 tag jumps are reported as tag_jump. --tag-mm 0, 1 and 2, ties between two tags and the close-tag warning all do what the notes say.

- **Primers:** --primer-mm is right at 0, 1 and 2 with the MiFish primers. N in a read always counts as a mismatch.

- **Expected errors:** correct on forward reads, including those near 1.0.

- **Files and options:** .gz in and out, --dry-run, lower-case tags, byte order mark and Windows line endings. rejects.tsv has one row for every read that didn’t pass.

- **Size:** 384 samples and 20,000 made-up reads, with at most 64 files open, finished in 2 seconds with every read in its own sample.

#### Before go-live, and what I couldn’t test

- **The nightly script will need a new command line.** 3.0 refuses the 2.3 form (reads sheet outdir --min-meanq 25) with exit code 2. A line in the release notes showing old and new would help.

- **A blank line at the end of a FASTQ** now stops the run with exit code 3. 2.3 accepted it. That fits your four-line rule, but it deserves a line in the release notes.

- **Not tested:** Python 3.8 (I used 3.13, and 3.12 for one run), real sequencing data, and nightly_sort.sh.
