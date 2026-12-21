# Refresh the fish 12S reference library

[All jobs](../../../README.md) › [Science](../../README.md) › [Bioinformatics Scientists](../README.md) › everyday assignment for O\*NET task 16793

> **O\*NET task:** Manipulate publicly accessible, commercial, or proprietary genomic, proteomic, or post-genomic databases.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it. The GenBank records in this assignment are invented. A real record with the same number is a different one.

| What was asked | Update a small eDNA lab's fish DNA barcode database with a quarter's new sequences, name changes and withdrawn records, then export it and log every change. |
|:---|:---|
| Employer (invented) | Thread Creek Environmental Genetics, Flint, MI |
| To hand over | Updated SQLite database, FASTA export and Excel change log |
| Time a person needs from scratch | **14 hours** (three estimates: 12, 14, 15) |
| Left for a person after the AI | **2 minutes**, so 99.8% of a person's time is saved (three judges: 2 minutes, 2 minutes, 3 minutes) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Lib/pipeline catch-up, Tue 14 July 2026**  
> Me, Julie, Gary, Yasmin. Typed between calls, sorry.
>
> **ACTION: you. 12S library refresh, 2026Q3. Due Friday noon (7/17).**
>
> Benjamin's on leave so this one's yours. SOP-07 is how he does it, please stick to it. Start from the 2026Q2 database and take it to 2026Q3.
>
> Going in:
> - Gary's GenBank pull from Monday, plus his status check on the accessions we already hold
> - Sergio's May/June vouchers (fasta + log)
> - Julie's new checklist. Six names changed, four species added. Reports have to use the new names from now on.
>
> Julie's calls on the two April holds:
> - TC12S-0244, deepwater sculpin: fine, photo turned up and the site is right. Make it active.
> - TC12S-0243, the "green sunfish": tissue mix-up in the field. Retire it.
>
> Any new holds, leave them on hold with what they matched. She's on the Cass the rest of the week and will look next week.
>
> Need back, in one folder:
> 1. tceg_12S_2026Q3.sqlite
> 2. tceg_12S_2026Q3.fasta
> 3. tceg_12S_2026Q3_changelog.xlsx, with the tabs in the SOP
>
> Gary loads the fasta first thing Monday and reruns the Shiawassee samples on it, so it has to go in without him touching it. Yasmin is lifting the Gaps and Shared tabs straight into the Shiawassee report (what we can't detect, what we can't tell apart), so give her common names as well as scientific on those two.
>
> Release date is Friday. Your initials in prepared_by.
>
> Glenda Santiago  
> glenda@threadcreekgenetics.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [SOP-07\_12S\_library\_refresh\_rev4.docx](inputs/SOP-07_12S_library_refresh_rev4.docx) · Word document, 39 KB
- [accession\_status\_2026-07-13.tsv](inputs/accession_status_2026-07-13.tsv) · table, 17 KB
- [genbank\_12S\_pull\_2026-07-13.gb](inputs/genbank_12S_pull_2026-07-13.gb) · GB file, 302 KB
- [michigan\_fish\_checklist\_2026-06-22.xlsx](inputs/michigan_fish_checklist_2026-06-22.xlsx) · Excel workbook, 14 KB
- [tceg\_12S\_2026Q2.fasta](inputs/tceg_12S_2026Q2.fasta) · FASTA file, 67 KB
- [tceg\_12S\_2026Q2.sqlite](inputs/tceg_12S_2026Q2.sqlite) · SQLite database, 236 KB
- [tceg\_voucher\_log\_2026-06.xlsx](inputs/tceg_voucher_log_2026-06.xlsx) · Excel workbook, 7 KB
- [tceg\_vouchers\_2026-06.fasta](inputs/tceg_vouchers_2026-06.fasta) · FASTA file, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [tceg\_12S\_2026Q3.fasta](output/tceg_12S_2026Q3.fasta) · FASTA file, 77 KB
- [tceg\_12S\_2026Q3.sqlite](output/tceg_12S_2026Q3.sqlite) · SQLite database, 292 KB
- [tceg\_12S\_2026Q3\_changelog.xlsx](output/tceg_12S_2026Q3_changelog.xlsx) · Excel workbook, 29 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Glenda,
>
> The 2026Q3 library is ready: database, fasta and changelog workbook, built from 2026Q2 under SOP-07. The fasta headers follow last release's format exactly, so Gary should be able to load it as is. I checked the format but couldn't run it through the pipeline here.
>
> | | 2026Q2 | 2026Q3 |
> |---|---|---|
> | Active rows | 237 | 274 |
> | Species covered | 137 of 148 | 145 of 152 |
> | On hold | 2 | 4 |
>
> **One thing for you:** I left `prepared_by` blank because I didn't have initials to put there. To fill it in, run this with the right initials: `UPDATE release SET prepared_by='XX' WHERE release='2026Q3';`
>
> **For Yasmin**
> - **Channel darter is now a gap.** GenBank suppressed our only reference in June, and nothing in this pull replaces it.
> - **The other gaps** are redside dace, bigeye chub, pugnose shiner, pugnose minnow, northern madtom and wels catfish.
> - **Two shared groups are new:** common shiner with striped shiner, and silver lamprey with chestnut lamprey. Some reads that were named to species last quarter may not be in Gary's rerun.
> - **Seven species can't be named by this marker at all:** chestnut, silver and northern brook lamprey, plus cisco, bloater, kiyi and shortjaw cisco.
>
> **For Julie, next week**
> - **Both April holds are done.** Deepwater sculpin is active and the "green sunfish" is retired.
> - **There are four new holds.** Each is a 100% match to a fish in another genus:
>
> | Row | Accession | Labelled | Matches |
> |---|---|---|---|
> | TC12S-0253 | PZ948382.1 | Slimy sculpin | Round goby |
> | TC12S-0257 | PZ330093.1 | Iowa darter | Logperch |
> | TC12S-0274 | TCEG-F-0519 (ours, no photo) | Golden redhorse | White sucker |
> | TC12S-0285 | PZ293773.1 | Bluntnose minnow | Emerald shiner |
>
> - **One active row is worth a look.** TC12S-0269 is labelled striped shiner but is identical to a common shiner row, and only 95.4% to our other striped shiner. It passes the SOP because the genus matches, so I loaded it. It is also what creates the new shiner group above.
>
> **For Sergio**
> - **Photo numbers:** the voucher log has IMG_2216 against both TCEG-F-0515 and 0516, and IMG_2240 against both 0523 and 0524. The sequences themselves look right.
> - **Not loaded:** TCEG-F-0520 (blackside darter) has two unresolved bases. TCEG-F-0525 (black buffalo) had no sequence.
>
> Files are in output/:
> - tceg_12S_2026Q3.sqlite
> - tceg_12S_2026Q3.fasta
> - tceg_12S_2026Q3_changelog.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 2 minutes | 0 | 1 |
| Without it | 2 minutes | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 minutes**. The sequence file matches the database and can be loaded untouched, and the gaps and shared-species lists hold up. Only the preparer's initials, which were specifically requested, are missing from the release record.
  - Type the preparer's initials into the empty "prepared by" field of the database's 2026Q3 release record, and delete the summary-page note saying it is blank. (2 minutes)
- **2 minutes** (counts). The sequence file matches the database and loads untouched, and the gaps and shared-species tabs check out against the source files. Only the preparer's initials, which were expressly requested, are missing from the release record.
  - Enter the initials of whoever ran the refresh in the empty "prepared by" field of the database's 2026Q3 release record, and drop the note saying it is blank. (2 minutes)
- **3 minutes**. The sequence file, database and report tabs agree with each other and follow the lab's procedure, so they can be loaded and quoted. Only the initials the request asked for are missing from the release record.
  - Type the preparer's initials into the empty "prepared by" field of the new release record in the database, and delete the summary note saying it is blank. (3 minutes)

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The database's release record leaves the "prepared by" field empty, although the request asked for the preparer's initials there. The summary page says so openly, but someone still has to fill it in by hand. *(missing)*

The verdict: The library update is accurate and ready to load: every incoming sequence is correctly handled, and the gap and shared-sequence tables are right and clearly laid out. The only lapse is the preparer's initials, left blank in the release record and openly flagged.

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
| What it does best | Every incoming record is correctly sorted and accounted for, and the sequence file matches the database exactly, so it loads without edits. | The sequence file matches the database exactly and loads untouched, and every incoming record is accounted for under the lab's own procedure. | The library file loads as it stands, matches the database exactly, and every incoming record is accounted for under the lab's written procedure. |
| What holds it back | The preparer's initials were requested in the release record but left blank, so someone must add them by hand. | The preparer's initials are blank in the release record, so someone must fill in a field the request named. | The preparer's initials are left blank in the release record, so someone must add them by hand, though the summary says so. |
| Why this grade | My checks found the database, sequence file and change log agree and follow the lab's procedure. It also flags a suspicious striped shiner label and duplicated photo numbers. Only the preparer's initials are missing, and it says so. | All three files are correct and ready to use. The tricky records were handled properly, and the report tabs state plainly what cannot be detected or told apart. Only the initials are missing, and that is openly flagged. | All three files are right and usable as delivered. Mislabelled records were caught and held, lost and indistinguishable species are clearly listed, and odd labels are flagged. Most professionals would slip somewhere; here only the initials are missing. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 minutes**. The sequences, names, counts and tabs checked out against the source files, and the file Gary loads is ready. Only the preparer's initials, which were asked for and appear on every earlier release, are missing.
  - Put the preparer's initials in the database's record for this release, using the one-line command supplied, and delete the workbook note saying they are missing. (2 minutes)
- **2 minutes** (counts). I rebuilt the sequences, placements, holds, gaps and shared groups from the source files and they all matched. The file Gary loads is ready as it stands. Only the requested preparer's initials are missing, and the message says so.
  - Fill in the blank "prepared by" initials on the database's record for this release, using the one-line command supplied in the message. (2 minutes)
- **3 minutes**. I rechecked the sequences, names, holds, gaps and shared groups against the source files and they hold up. The sequence file loads in last release's format. Only the preparer's initials, specifically requested, are missing.
  - Fill in the blank "prepared by" initials in the database's release record, using the one-line command supplied, and delete the workbook note saying they are missing. (3 minutes)

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The database's record for this release leaves the "prepared by" field empty, though the request asked for the preparer's initials and every earlier release has them. The message says so and gives a one-line command to fill it in. *(missing)*

The verdict: The updated fish DNA library is accurate and ready to load: every incoming sequence is correctly sorted, and the gaps, look-alike species and doubtful records are clearly explained. The only shortfall is that the preparer's initials were left blank, which the message openly says.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | All 165 incoming records are sorted correctly under the lab's procedure, and the fasta matches the database and last release's format exactly. | Every one of 165 incoming records is correctly trimmed, placed and accounted for, and database, sequence file and changelog agree exactly. | Every incoming record is traced to the right place under the SOP, and the database, fasta and workbook all agree with each other. |
| What holds it back | The "prepared by" field in the release record is blank, so someone must run a one-line command before the database is complete. | The "prepared by" initials are left blank in the release record, so someone must run a one-line fix. | The "prepared by" initials are left blank in the release record, so someone must run a one-line fix. |
| Why this grade | All three files are correct and ready to use. The message flags the lost channel darter, a suspect shiner label and duplicated photo numbers, which many professionals would miss. Only the preparer's initials are missing, and that is openly stated. | My checks found no errors in the sequences or counts, and the file should load untouched. It catches mislabelled fish, a suspicious shiner and duplicate photo numbers many would miss. Only the initials are missing, and that is openly flagged. | The library follows the lab's procedure with no mistake that matters, and the fasta matches the last release's format. It also flags a suspicious striped shiner record and duplicate photo numbers. Only the initials are missing, and the message says so. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-ran the whole refresh from inputs (152 GenBank records + 13 vouchers: primer trim with up to 3 mismatches, reverse-strand records, name matching, SOP codes). All 165 records landed where the SOP puts them: 40 add, 4 hold, 69 support, 2 version, 50 not loaded.
- Not loaded tab: accession, deposited name, code and voucher agree with the source for all 50 rows. The AMBIG base positions and DUP\_ACC row references are correct.
- Status file: 3 suppressed and 4 new versions found. The 2 version, 2 replace, 1 promote and 2 retire actions are correct, including choosing the vouchered PV854653.1 over OQ410104.1 for walleye.
- April holds: TC12S-0244 is active and TC12S-0243 is retired, as Julie decided.
- Names: all 152 taxon rows match the checklist. The 6 renames were made in place with synonyms, and the 4 new species have taxon\_ids 149-152 in checklist order.
- Haplotypes: no duplicate species+insert among active rows. Row/support preference order and ref\_id numbering follow SOP sections 5 and 7.
- Placement: aligned every new insert against the best-matching active rows. The four holds match another genus at 100%, no other new row fails section 6, and the stated identities agree apart from a trivial alignment-scoring difference for snakehead (about 81-82%).
- Fasta: rebuilt from the database and byte-identical. It has 274 active rows in ref\_id order, and the header format reproduces the Q2 file exactly.
- Gaps (7 species) and Shared (5 groups, ref\_ids, species with their own insert) recomputed and match. Common names are present on both tabs.
- Summary counts, release n\_active 274 / n\_taxa 145 and the 132 changelog lines recomputed and match. SQLite integrity and foreign keys are clean, and the schema is unchanged.
- Message claims (gaps, shared groups, holds, duplicate photo numbers, TCEG-F-0520 and 0525) checked against inputs and all are true.
- Checked page images of the Summary, Added, Names, Holds, Not loaded, Gaps and Shared tabs: readable, nothing cut off.

Inspector 2:

- I rebuilt the refresh independently from the GenBank pull (152 records), voucher fasta (13), status file and checklist. Primer trimming, strand, coverage and ambiguity codes all agree with the submission.
- Database: the schema is unchanged, and the integrity and foreign-key checks are clean. All 152 taxon rows match the checklist, the 6 renames and 4 new taxa are right, and every old name is in synonym.
- Status file: 2 version updates, 2 replacements, 1 promotion (the vouchered PV854653.1 correctly chosen over OQ410104.1) and 2 suppressed retirements are all handled per SOP section 2. Both April holds were handled as Julie asked.
- New rows: 40 active, 4 hold and 69 support all have the right insert, species, voucher and locality. The SOP preference order is followed, and ref\_ids run by species name then accession.
- Placement: I recomputed global identities of every new insert against the active rows. Exactly four fail (0253, 0257, 0274, 0285), and the listed matches and percentages reproduce.
- Not loaded: all 50 records, codes and ambiguous-base positions check out.
- Counts: 274 active rows, 145 species, 278 support accessions and 132 changelog lines all reproduce from the database.
- Fasta: byte-for-byte what the 2026Q2 header rule gives for the active rows in ref\_id order. The same rule reproduces the Q2 fasta exactly.
- Gaps (7 species) and Shared (5 groups) both reproduce from the database, with correct common and scientific names. The claim that seven species have no insert of their own is true.
- Workbook: all nine SOP tabs are present. The Added, Support, Names and Holds tabs agree with the database. The Summary, Gaps and Shared page images I viewed are readable.
- Message: the figures, hold table and duplicate photo numbers (IMG\_2216, IMG\_2240) match the files.
- Release row: date 2026-07-17, n\_active and n\_taxa are correct, but prepared\_by is NULL.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The 2026Q3 release has 274 active rows covering 145 species, up from 237 rows and 137 species in 2026Q2 (237 + 40 new + 1 hold cleared - 2 suppressed with no support - 2 replaced by a changed version). The FASTA has 274 records.
   - The work **agrees**
2. All 165 incoming sequences (152 GenBank, 13 vouchers) are accounted for: 40 new active rows, 69 support accessions, 4 holds, 2 in-place version updates, 50 not loaded. Not loaded by code: OUT\_OF\_SCOPE 19, NO\_COVERAGE 8, NOT\_SPECIES 7, AMBIG 6 (including voucher TCEG-F-0520), DUP\_ACC 5, ENV 3, UNVERIFIED 2. New ref\_ids run TC12S-0245 to TC12S-0288, holds included.
   - The work **agrees**
3. Existing rows, from the status file: KY660949.2 (TC12S-0033, Esox lucius) and PV501687.2 (TC12S-0204, Salvelinus fontinalis) are version updates with an unchanged insert. PV173472.2 (TC12S-0231, Pimephales promelas) has a changed insert, so the row is retired and TC12S-0286 added. PX406174.2 (TC12S-0237, Etheostoma caeruleum) has a changed insert that matches another row for the species, so the row is retired and the accession becomes support.
   - The work **agrees**
4. Suppressed accessions: TC12S-0120 (Sander vitreus) stays active with PV854653.1 promoted, because it has a specimen voucher and the other support accession does not. TC12S-0123 (Semotilus atromaculatus) and TC12S-0102 (Percina copelandi) have no support and are retired. From the brief, TC12S-0244 becomes active and TC12S-0243 is retired.
   - The work **agrees**
5. Four new holds, each 100% identical to another genus: TC12S-0253 PZ948382.1 Cottus cognatus = Neogobius melanostomus; TC12S-0257 PZ330093.1 Etheostoma exile = Percina caprodes; TC12S-0274 TCEG-F-0519 Moxostoma erythrurum = Catostomus commersonii; TC12S-0285 PZ293773.1 Pimephales notatus = Notropis atherinoides.
   - The work **agrees**
6. Gaps, 7 checklist species with no active row: Clinostomus elongatus, Hybopsis amblops, Notropis anogenus (two pull records, both miss the insert), Opsopoeodus emiliae, Noturus stigmosus, Silurus glanis (one record, ambiguous bases) and Percina copelandi (only row suppressed).
   - The work **agrees**
7. Shared inserts, 5 groups: Coregonus artedi/hoyi/zenithicus (0016, 0020, 0022); C. artedi/hoyi/kiyi (0017, 0209, 0021); Ichthyomyzon fossor/unicuspis (0047, 0048); I. castaneus/unicuspis (0266, 0199); Luxilus chrysocephalus/cornutus (0269, 0064). The last two are new this quarter.
   - The work **agrees**
8. Names: six taxon rows renamed in place with the old name added to synonym (Micropterus nigricans, Amia ocellicauda, Hudsonius hudsonius, Paranotropis volucellus, Miniellus stramineus, Margariscus nachtriebi), and four taxa added in checklist order as taxon\_id 149 to 152 (Mylopharyngodon piceus, Silurus glanis, Channa argus, Perca fluviatilis). The FASTA headers carry the new names.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
