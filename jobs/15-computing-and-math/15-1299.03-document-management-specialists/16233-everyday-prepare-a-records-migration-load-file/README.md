# Prepare a records migration load file

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Document Management Specialists](../README.md) › everyday assignment for O\*NET task 16233

> **O\*NET task:** Assist in the assessment, acquisition, or deployment of new electronic document management systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn an old document system's export for six waste sites into a validated import file for the new system, with a log of everything held back. |
|:---|:---|
| Employer (invented) | Gulf Prairie Environmental Services, Inc., Houston, TX |
| To hand over | CSV load file and Excel log workbook |
| Time a person needs from scratch | **18 hours** (three estimates: 16, 18, 18) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#edms-migration** | Thursday, July 16, 2026
>
> **Jeanette Wood** 8:06 AM  
> Batch 07 is yours. Six Houston-area sites, DocKeeper into Corvane. I need two files:
>
> 1. GPES_B07_LOAD.csv, the Corvane load file
> 2. GPES_B07_LOG.xlsx, the log workbook, same three tabs and same columns as batch 06
>
> Both in the batch folder by end of day Tuesday, July 21. Sven imports on Thursday the 23rd, so use that as the load date.
>
> **Jeanette Wood** 8:09 AM  
> In the folder: the DocKeeper index export, the staging manifest, crosswalk v1.6, the migration rules (RIM-MIG-003 rev 2), Corvane's import spec, Legal's hold register as of July 10, and the closed batch 06 log.
>
> **Jeanette Wood** 8:14 AM  
> Things I will check:
> - Every index row lands in exactly one place and the difference is zero at every site. Not close. Zero.
> - Every Oyster Creek and Almeda Road item in scope of a hold carries its matter number, including anything you don't load.
> - Nothing is guessed. If the crosswalk or the rules don't give you a value, hold the object and say who has to act.
> - Shortened titles still make sense to someone at the site. Do not just cut them off at 100 characters.
>
> **Sven Hanson** 8:21 AM  
> From my side: the import is all or nothing. One bad row and the whole file bounces, and my next window is August 6. Please check the file against the spec before you post it. Watch the leading zeros on the legacy IDs if you open the CSV in Excel.
>
> **Martha Price** 8:30 AM  
> I'll go through the MISC items and the dates you filled in, so please make sure each one is on the Values changed tab with what you based it on.
>
> **Jeanette Wood** 8:33 AM  
> Agreed. No cover memo needed. The log is the record.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Corvane\_Bulk\_Import\_Spec\_GPES\_v4.2.pdf](inputs/Corvane_Bulk_Import_Spec_GPES_v4.2.pdf) · PDF, 8 KB
- [DocKeeper\_Corvane\_crosswalk\_v1.6.xlsx](inputs/DocKeeper_Corvane_crosswalk_v1.6.xlsx) · Excel workbook, 14 KB
- [DocKeeper\_index\_export\_B07.csv](inputs/DocKeeper_index_export_B07.csv) · CSV table, 217 KB
- [GPES\_B06\_LOG.xlsx](inputs/GPES_B06_LOG.xlsx) · Excel workbook, 12 KB
- [Legal\_Hold\_Register\_2026-07-10.pdf](inputs/Legal_Hold_Register_2026-07-10.pdf) · PDF, 3 KB
- [RIM-MIG-003\_Migration\_Rules\_rev2.docx](inputs/RIM-MIG-003_Migration_Rules_rev2.docx) · Word document, 39 KB
- [staging\_manifest\_B07.csv](inputs/staging_manifest_B07.csv) · CSV table, 80 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [GPES\_B07\_LOAD.csv](output/GPES_B07_LOAD.csv) · CSV table, 141 KB
- [GPES\_B07\_LOG.xlsx](output/GPES_B07_LOG.xlsx) · Excel workbook, 31 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> The Batch 07 load file and log workbook are finished. All 993 index rows land in exactly one place, and the difference is zero at all six sites. I checked the load file against every rule in Sven's import spec and found no errors, but I could not run it in Corvane itself.
>
> | | Index rows |
> |---|---|
> | Load file rows | 628 |
> | Natives attached to those rows | 92 |
> | Retention review | 193 |
> | Held | 49 |
> | Excluded (7 drafts, 24 duplicates) | 31 |
> | **Total** | **993** |
>
> **Jeanette**
> - **SPW department code:** five objects are held because SPW is not on crosswalk v1.6. They need your ruling.
> - **Legal holds:** every in-scope Oyster Creek and Almeda Road item carries its matter number. Three of them are not loading:
>   - 0303942: damaged file
>   - 0303005: .wpd file with no PDF
>   - 0303460: duplicate
> - **My call on two drawings:** 0305298 and 0302123 are .dwg files with no PDF. They fit both H3 and H8. Read strictly, the rules give H3, but I coded them H8 because that is the drawing-specific reason and it goes to Sandra Walsh. The log says so on both rows.
> - **Staged files with no index row:** there are three. I can't tell which site they belong to, so the log asks Sanjay to check open holds before removing any.
> - **Reconciliation tab:** the staging check and code counts are now broken out by site, because section 9 of the rules asks for it. Batch 06 showed totals only.
>
> **Martha**
> - **MISC items:** I typed 26 of the 29. You need to open the other three: 0304128, 0304469 and 0303639.
> - **Dates:** I filled in 11 document dates and 4 effective dates. Each one is on the Values changed tab with its basis. Five letters have no usable date and are held for you.
> - **Possible repeat:** CYPR-MISC-0001 calls itself a resubmitted copy of a groundwater report. It is not the same file as CYPR-GWM-0016, so both load.
>
> **Sven**
> - Import the CSV as posted. If you want to look at it in Excel, use a copy, because saving from Excel will strip the leading zeros on LegacyID.
>
> **Held items by owner**
>
> | Owner | Held |
> |---|---|
> | Sanjay McDonald | 19, plus the 3 files with no index row |
> | Martha Price | 8 |
> | Sandra Walsh | 7 |
> | Jeanette Wood | 5 |
> | Tyler Ford | 5 |
> | Gregory Guerrero | 5 |
>
> If any held item is cleared before Thursday, the load file has to be rebuilt and rechecked, not edited by hand.
>
> Files are in output/:
> - GPES_B07_LOAD.csv
> - GPES_B07_LOG.xlsx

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

- **Nothing**. I rebuilt the batch from the source files and every load row matched the rules and import format. Every record is accounted for, legal holds are marked, unclear items are held with a named owner, and shortened titles still read sensibly.
- **Nothing** (counts). I rebuilt the result from the source files. Every record lands in one place, every site balances to zero, legal hold numbers are right, and the import file meets the specification. Unclear items are held with a named owner.
- **Nothing**. I rebuilt the batch from the source files. All 993 records land in one place, every site balances to zero, legal holds are marked, and the load file meets the import rules. It can be imported as it stands.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The load file meets the import specification, and all 993 index rows are accounted for with zero difference at every site. Legal holds, retention dates, held items and changed values all match the source files and rules. No mistakes were found.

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
| What it does best | All 993 index rows land in exactly one place, and the 628-row load file passed every import-spec check I ran. | All 993 index rows land in exactly one place, every site reconciles to zero, and the load file passes the import spec checks. | All 993 index rows land in exactly one place, with zero difference at every site and a load file that fits the import spec. |
| What holds it back | A few shortened titles drop secondary detail or lean on abbreviations, and load row counts are typed in rather than calculated. | A few shortened titles drop useful detail, such as the proposed remediation schedule, and load row counts are typed rather than calculated. | A few shortened titles lean on "Mod w/" style abbreviations and drop some detail, such as the proposed remediation schedule. |
| Why this grade | One bad row would reject the whole import. I rechecked versions, dates, retention, legal holds and file matches and found no errors. Most experienced people would slip somewhere across nearly a thousand records. | One bad row would reject the whole import, and rechecking found none. Legal hold numbers, retention dates and held items follow the rules, and each changed value shows its basis. Most professionals would slip somewhere across 993 records. | One bad row would reject the whole import, and none was found. Legal hold numbers appear even on unloaded items, unknowns are held with a named owner, and every filled-in value shows its basis. Most professionals would slip somewhere. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rebuilt the load from the source files and rules, and every row matched. Counts balance to zero at each site, legal holds are right, and unclear items are held with a named owner. The one judgement call is disclosed.
- **Nothing** (counts). I rebuilt the load file from the source lists and rules, and it matched on every row. All 993 records are accounted for at each site, legal holds are marked, and unclear items are held with a named owner.
- **Nothing**. I rebuilt the batch from the source files and got the same result for every record, date, legal hold and count. The import file meets the specification, and held items name who must act.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: Every one of the 993 records is accounted for at each site, legal holds are marked, and the load file meets the import rules. Unclear items are held with a named owner, and no errors were found.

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
| What it does best | All 993 index rows land exactly once, and the load file passed my checks against the import spec, crosswalk and hold register. | Every one of 993 index rows lands once, all six sites reconcile to zero, and the load file passes the import spec when rechecked. | All 993 index rows are accounted for with zero difference at every site, and the load file passed the import-spec checks I ran. |
| What holds it back | Two drawings are coded H8 although the written rule says to use the first matching code, H3; the choice is openly disclosed. | Two drawings were coded H8 although the rules say to use the first matching code, H3; the log discloses this. | Two drawings are coded H8 although the rules, read strictly, give H3; the log and message both disclose this. |
| Why this grade | One bad row would reject the whole import, and I found none. Legal holds, filled-in dates and held items are all correct and traceable. Most professionals would slip somewhere across nearly a thousand records. | I rebuilt versions, dates, retention, security and legal holds from the source files and found no errors. Nothing was guessed, held items name an owner, and shortened titles still make sense. Most professionals would slip somewhere. | One bad row would reject the whole import, and I found none. Legal holds, retention, dates and shortened titles are handled correctly, and unclear items are held with a named owner. Most professionals would slip somewhere. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the outcome of all 993 index rows from the rules: 628 loaded, 92 natives, 193 retention review, 49 held, 31 excluded. Every row lands in the same single place in the submission.
- The only coding difference is 0305298 and 0302123, coded H8 where a strict reading gives H3. This is a disclosed judgement call, noted on both log rows and in the message, so I do not count it as a mistake.
- Compared 15 of the 17 load-file fields with values I derived for all 628 rows (site, number, class, series, version, state, dates, retention start, department, security, hold, paths and others). There were no differences.
- Load file format: no byte order mark, CRLF line endings, exact header, minimal quoting, correct sort and version order, sequential ImportKeys. All titles are 100 characters or fewer with no stray spaces.
- Legal holds: recomputed scope for Oyster Creek and Almeda Road by document type and date, including MISC items. Every matter number in the load file and log matches.
- Held, excluded and retention rows: codes, details, trigger dates and waiting-on references agree with the index and staging manifest. Zero-byte and MD5-mismatch files were confirmed.
- Values changed tab: every typed, dated, retitled, renumbered or stepped-down primary row is listed. The one stepped-down native not listed (0303606) takes its metadata from its PDF, which is listed. Character counts and later-revision references are correct.
- Shortened titles: read all against the originals. Document kind, subject, period and permit number are kept.
- Reconciliation tab: recalculated. The difference is zero at all six sites and in the staging check, and the code counts match the log.
- Message: held counts by owner, 11 document dates, 4 effective dates, 26 of 29 MISC items typed, three in-scope items not loading, and the CYPR-MISC-0001 versus CYPR-GWM-0016 statement all check out.
- Page images: viewed three of the seven (one from each tab). They are readable, with no missing content.

Inspector 2:

- Rebuilt the outcome of all 993 index rows in code from the rules, crosswalk, manifest and hold register: 720 loaded or attached, 193 retention review, 49 held, 31 excluded. Every object matches the submission except the H3/H8 code on two drawings.
- H3/H8 on 0305298 and 0302123: a strict reading of the rules gives H3. The work codes H8, the drawing-specific reason, and says so in the log and the message. Treated as a fair judgement call because both are held either way.
- Compared every load file field on all 628 rows with my own values (site, number, class, series, version, state, dates, department, security, hold matter, paths, legacy ID): no errors. Blank retention start on site operating plans is correct because the trigger is facility closure.
- Checked the CSV against the import spec: header, no BOM, CRLF line endings, minimal quoting, ImportKey sequence, sort order, version order, no duplicate versions, title length and spacing, date format, file types and paths. All pass.
- Worked out legal hold scope by record type and document date, including MISC items: every in-scope Oyster Creek and Almeda Road item carries the right matter number, including the three that do not load (0303942, 0303005, 0303460).
- Checked all 193 retention review trigger dates and series in the log: all match.
- Checked duplicates, zero-byte files, MD5 mismatches, unstaged files, two-PDF conflicts and related-object holds against the index and manifest: all correct, with the right cross-references and owners.
- Checked the Values changed tab for MISC types, 11 document dates, 4 effective dates, repaired and shortened titles, corrected numbers and step-downs. All are present with a correct basis. One paired native (0303606) has no step-down row of its own, but its PDF row covers the single loaded value.
- Read the 11 shortened titles against the originals: each keeps the document kind, subject, period and permit number, and is 100 characters or fewer.
- Recalculated the Reconciliation tab in LibreOffice: the difference is zero at all six sites and in the staging check, and the code counts match the log.
- Checked the figures in the message (628, 92, 193, 49, 31, held items by owner, 26 of 29 MISC, 11 and 4 dates): all agree with the files.
- Viewed page images 1, 5 and 7 of the log workbook: no missing or overlapping content. The Log and Values changed column headings match batch 06.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Reconciliation: 993 index rows = 628 load rows + 92 natives attached + 31 excluded + 193 retention review + 49 held; difference zero. Index rows by site: TX-LF-014 240, TX-LF-017 231, TX-LF-021 244, TX-MR-003 78, TX-TS-006 99, TX-TS-009 101.
   - The work **agrees**
2. Load rows by site: TX-LF-014 153, TX-LF-017 154, TX-LF-021 153, TX-MR-003 48, TX-TS-006 74, TX-TS-009 46. By state: 453 Final Record, 95 Superseded, 77 Effective, 3 Cancelled.
   - The work **agrees**
3. Excluded: 7 drafts (STAT D) and 24 duplicates (same MD5, document number and revision after normalizing numbers such as 01, R1 and Rev 1; lowest OBJ\_ID kept).
   - The work **agrees**
4. Retention review: 193 objects, where the trigger year plus retention years is 2025 or earlier and no open hold applies. Superseded versions use the effective date of the next higher non-draft revision. 17 load rows (plus 4 natives) have met retention but load because of a hold.
   - The work **agrees**
5. Holds on load rows: LM-2025-0187 on 36 rows (Oyster Creek), LM-2026-0042 on 43 rows (Almeda Road). LM-2023-0096 is released and unused. Three objects not loaded still carry a matter number in the log: 0303005 and 0303942 (LM-2025-0187), 0303460 (LM-2026-0042).
   - The work **agrees**
6. Held, 49 objects: H1 5, H2 7, H3 5, H4 5, H5 5 (department SPW not on crosswalk), H6 3 (0304128, 0303639, 0304469), H7 6 (three pairs), H8 2, H9 11 (other versions or files of a held document that would otherwise have loaded).
   - The work **agrees**
7. Staging check: 991 files in manifest, less 3 not in the index (0302485, 0303536, 0305337), plus 5 index rows not staged, equals 993.
   - The work **agrees**
8. Values changed: 26 MISC objects typed from title (24 load, 2 go to retention review), 11 document dates supplied from title or file name, 4 effective dates set to document date, 10 titles shortened to 100 characters or fewer, 5 titles with encoding repaired, 6 document numbers corrected, 5 approved revisions stepped down to Superseded.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
