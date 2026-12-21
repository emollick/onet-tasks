# Run the Q4 digital archive fixity audit

[All jobs](../../../README.md) › [Education](../../README.md) › [Archivists](../README.md) › everyday assignment for O\*NET task 7630

> **O\*NET task:** Create and maintain accessible, retrievable computer archives and databases, incorporating current advances in electronic information storage technology.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Compare two storage scans with a utility's digital archive register, bring the register up to date for the quarter, and write the storage repair request. |
|:---|:---|
| Employer (invented) | Garnet Range Power Company, Corporate Archives, Missoula, MT |
| To hand over | Updated archive register and storage request, both Excel workbooks |
| Time a person needs from scratch | **14 hours** (three estimates: 12, 14, 14) |
| Left for a person after the AI | **5 minutes**, so 99.4% of a person's time is saved (three judges: 5 minutes, 5 minutes, 5 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Joyce Simpson <jsimpson@garnetrangepower.com>  
> **To:** Emily Rahman <erahman@garnetrangepower.com>  
> **Date:** Thursday, November 5, 2026, 8:12 AM  
> **Subject:** FW: Digital Archive scans, Q4
>
> Emily,
>
> Matthew's Q4 scans are in. Please run the fixity audit to DA-04 and close the quarter. I need two files by noon on Thursday, November 12:
>
> 1. **DA_Register_2026Q4.xlsx.** The Q3 register brought fully up to date, with the same sheets and columns. Post every change since the August audit and give every active object a result for both copies. Carry it through AIPs, Events, Open Items and Audits. The totals must agree from sheet to sheet.
> 2. **RR-2026-04.xlsx.** The storage request, on IT's form. Matthew runs it line by line, so one line per file per copy, with full paths. Check every restore source against the registered checksum before you list it.
>
> Where no good copy is left, say so in Open Items and name who has to resupply the file. Silvia Fuller in Hydro Compliance reads that sheet, so each item has to make sense without the rest of the register.
>
> The scans, tape manifest, change log, your DROID export, DA-04 and the blank form are attached with the Q3 register.
>
> Joyce
>
> ---------- Forwarded message ----------  
> **From:** Matthew Carr <mcarr@garnetrangepower.com>  
> **To:** Joyce Simpson <jsimpson@garnetrangepower.com>  
> **Date:** Wednesday, November 4, 2026, 4:47 PM  
> **Subject:** Digital Archive scans, Q4
>
> Joyce,
>
> Both scans finished clean, with no read errors. Copy A was scanned November 3 and has 1,274 files. Copy B was scanned overnight into November 4 and has 1,273.
>
> The last replication to Butte completed Sunday, November 1. The job copies whatever is new or modified on A since the previous run. It does not carry deletes across, and it does not compare contents. I have put this Sunday's run on hold until your request is done.
>
> Matthew Carr  
> IT Storage

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DA-04\_Quarterly\_Fixity\_Audit.docx](inputs/DA-04_Quarterly_Fixity_Audit.docx) · Word document, 39 KB
- [DA\_Register\_2026Q3.xlsx](inputs/DA_Register_2026Q3.xlsx) · Excel workbook, 171 KB
- [ITS-27\_storage\_request\_form.xlsx](inputs/ITS-27_storage_request_form.xlsx) · Excel workbook, 6 KB
- [LTO-2026-06\_manifest.sha256](inputs/LTO-2026-06_manifest.sha256) · SHA256 file, 133 KB
- [change\_log\_2026-08-06\_to\_11-02.xlsx](inputs/change_log_2026-08-06_to_11-02.xlsx) · Excel workbook, 9 KB
- [copyA\_scan\_20261103.csv](inputs/copyA_scan_20261103.csv) · CSV table, 211 KB
- [copyB\_scan\_20261104.tsv](inputs/copyB_scan_20261104.tsv) · table, 200 KB
- [droid\_new\_files\_2026Q4.csv](inputs/droid_new_files_2026Q4.csv) · CSV table, 57 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DA\_Register\_2026Q4.xlsx](output/DA_Register_2026Q4.xlsx) · Excel workbook, 197 KB
- [RR-2026-04.xlsx](output/RR-2026-04.xlsx) · Excel workbook, 13 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> The Q4 register and the storage request are done, and the totals agree from sheet to sheet. One file has no good copy left on either disk or on tape.
>
> | | Active | Pass | Fail | Missing | Misplaced | Pending |
> |---|---|---|---|---|---|---|
> | Copy A | 1,271 | 1,256 | 5 | 4 | 6 | – |
> | Copy B | 1,271 | 1,223 | 5 | 2 | 0 | 41 |
>
> RR-2026-04 has 72 lines: 14 RESTORE, 6 MOVE, 48 DELETE and 4 QUARANTINE. I checked every restore source against the registered checksum. There are 15 open items, 13 of them new. OI-2026-009 (WR-47) and OI-2026-011 (Live Wire, fall 1958) are closed.
>
> **Needs action**
> - **No good copy (OI-2026-020):** `Drummond_notes.docx`, from the relicensing community meetings, was saved over on August 27 and then replicated to Butte. It was accessioned after the June tape was written. C. Cruz in External Affairs has to resupply it, so it has no request line.
> - **Ask before lines 8 and 11 run (OI-2026-018):** The 2017 Cinnabar Dam readings workbook was saved over on September 22 on both copies. Those lines restore it from tape and overwrite the changed version. Please ask R. Castillo first whether anyone needs it.
> - **August restore did not work (OI-2026-012):** `OH1_09_b.wav` was reported complete on August 19 but is still cut short at Butte. It is on the request again as line 10.
> - **Windstorm files (DA-2026-010):** All 41 exist only on Copy A, with no tape copy. Replication should restart as soon as the request is done.
>
> For Silvia, the six Exhibit F drawings are in the wrong folder on Copy A. They are intact, and she has nothing to resupply.
>
> **Where DA-04 left room, I decided**
> - I logged no Copy B fixity event for DA-2026-010, because nothing there was tested.
> - I recorded the August recovery event for `OH1_09_b.wav` as "fail", since this audit shows it did not work.
> - J. Simpson is named as owner of the HEIC format decision and of the unidentified "Cinnabar scans 2.zip". Change either if someone else should have it.
> - The request is dated November 5 under Emily Rahman's name. Change the date if it goes out later.
>
> Files are in output/:
> - DA_Register_2026Q4.xlsx
> - RR-2026-04.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 5 minutes | 1 | 0 |
| Without it | 5 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **5 minutes**. Every result, total and restore source I checked against the scans is right. But IT runs the request line by line, and nothing on it stops two lines erasing an edited dam file before its owners are asked.
  - On lines 8 and 11 of the storage request, tell IT to wait until Dam Safety says whether the edited 2017 dam readings workbook must be kept. (5 minutes)
- **5 minutes** (counts). The audit results, totals and file checks all agree with the scans. But IT runs the request line by line, and two lines would permanently erase an edited dam readings file before its owners are asked.
  - Mark lines 8 and 11 of the storage request "hold" until Dam Safety says whether the September 22 version of the 2017 dam readings workbook is needed. (5 minutes)
- **8 minutes**. Results, totals, checksums and file paths all match the scans and tape list. But IT works from the request alone, and two lines would permanently erase an edited dam readings file before anyone asks its owners.
  - Mark lines 8 and 11 of the storage request as on hold until Dam Safety says whether the September 22 version of the 2017 dam readings must be kept. (8 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The register says Dam Safety must be asked before the edited 2017 dam readings workbook is overwritten. The storage request lists both overwrites (lines 8 and 11) with no hold, so IT could erase the only two archive copies of that edit first. *(reasoning or advice)*

The verdict: The register is accurate and its totals agree throughout, and every restore source on the storage request checks out. One flaw: the request omits the register's own warning to ask Dam Safety before two lines overwrite an edited dam readings workbook.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | All 1,271 active files get a result for both copies, totals agree across sheets, and open items read clearly on their own. | All 1,271 active files carry the right result for both copies, every request line matches its checksum, and totals agree across sheets. | Every file result, total and storage line I recomputed from the scans matches, and the one file with no good copy is clearly flagged. |
| What holds it back | Request lines 8 and 11 overwrite the edited 2017 dam readings with no hold, though the register says to ask Dam Safety first. | Storage request lines 8 and 11 overwrite the edited 2017 dam readings with no hold, though the register says ask Dam Safety first. | The storage request overwrites the edited 2017 dam readings workbook without telling IT to wait for Dam Safety's answer. |
| Why this grade | It handles the procedure's traps correctly, including the failed earlier restore, the tape-only source and the one file with no good copy. The missing hold is real, but one note or a call to IT fixes it. | Rechecking against the scans and tape list found no wrong results, sources or totals. The one unrecoverable file is clearly flagged with who must resupply it. The missing hold note matters, but one line to IT fixes it. | The register is right across 1,271 files, its sheets agree, and the open items read clearly on their own. One missing hold note on two restore lines is a real risk, but quickly fixed before sending. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **5 minutes**. The register, totals and all 72 request lines match the scans and tape list. But IT works from the form alone, and two lines would permanently overwrite a changed dam workbook before Dam Safety has been asked.
  - On the storage form, mark lines 8 and 11 "hold" until Dam Safety says whether the changed 2017 dam readings workbook is needed. (5 minutes)
- **5 minutes** (counts). The audit results, totals and file paths match the scans, tape list and procedure. But IT runs the form as written, and two lines would permanently erase a version Dam Safety has not yet been asked about.
  - Mark lines 8 and 11 of the IT request "hold until Dam Safety answers", or ask Dam Safety first, so the changed 2017 dam readings are not wiped. (5 minutes)
- **5 minutes**. The register, totals and 72 request lines match the scans. But IT runs the form line by line, and two lines would permanently erase a changed dam-safety file without telling IT to wait.
  - On the storage form, mark lines 8 and 11 as on hold until Dam Safety says whether the changed 2017 dam readings workbook must be kept. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The storage form tells IT to overwrite the changed 2017 dam readings workbook on both copies (lines 8 and 11) without saying to wait. The register says Dam Safety must be asked first. Run as written, the only copies of that version are lost. *(missing)*

The verdict: The register and storage request are accurate: every file result, total, checksum and restore source matches the scans. One gap needs fixing before IT starts: two restore lines lack the warning to check with Dam Safety before overwriting a changed workbook.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | All 1,271 active files carry the right result for both copies, and every restore source and sheet total checks out against the scans. | All 1,271 active files have the correct result on both copies, and every restore source matches its registered checksum. | All 1,271 active files have the correct result on both copies, and every total and restore source holds up when rechecked against the scans. |
| What holds it back | Lines 8 and 11 of the IT form overwrite the changed dam readings workbook with no hold note; only the message and register warn. | Request lines 8 and 11 overwrite the changed 2017 dam readings without telling IT to wait for Dam Safety's answer. | The storage form lets IT overwrite the changed 2017 dam readings workbook on both copies without a hold note on lines 8 and 11. |
| Why this grade | I rechecked the results, totals and request lines against the scans and found no errors. Open items read clearly on their own. The missing hold note on two lines matters, but the covering message warns Joyce plainly. | My recheck against both scans and the tape list found no wrong results, and totals agree. The missing hold on two lines is a real risk, but the cover message and register both warn about it clearly. | A long, error-prone audit was done without a wrong count or checksum, and its open items read clearly. The missing hold on two form lines is a real risk, but the message and register both warn of it. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the Q4 Objects sheet from the Q3 register, change log, DROID export and both scans: all 1,292 rows match in every column except notes, which differ only in wording.
- Recounted results: Copy A 1,256 PASS, 5 FAIL, 4 MISSING, 6 MISPLACED; Copy B 1,223 PASS, 5 FAIL, 2 MISSING, 41 PENDING. They agree with Audits and the message.
- Recalculated objects\_active, bytes\_active and audit\_result for all 27 AIPs: no differences.
- Reclassed the extra files on both copies: 32 residual, 6 stray, 4 unregistered, 10 system. They agree with Audits.
- Regenerated the storage request from DA-04 section 5: all 72 lines match in order, action, full paths, source, SHA-256 and bytes.
- Checked every restore source against the registered checksum, including the tape manifest for CD\_instr\_2017.xlsx: all are good. Drummond\_notes.docx has no good copy anywhere and correctly has no request line.
- Checked the objects behind each DELETE line for residual and stray files: each one passes at its registered path on that copy.
- Read the Q4 Events: one per log entry per AIP, one fixity check per AIP per copy, and one per exception. IDs run on, and DA-2026-010 Copy B is left out with the reason given.
- Checked Open Items: 15 open, 13 new, 2 closed on audit evidence. Object IDs, sizes, dates, line references and owners agree with the sources.
- Checked that the sheets, columns, earlier rows and the ITS-27 layout were kept, and that fmt/1101 was added to Formats at level R.

Inspector 2:

- Rebuilt the audit from both scans: all 1,271 active objects match the submitted status on both copies (A 1,256/5/4/6; B 1,223/5/2/0/41 pending)
- Checked the 134 new object rows against the DROID export and change log: IDs, order, size, checksum, PUID, format level, ingest date and notes are all correct
- Checked the replaced, migrated, relocated and withdrawn rows: statuses, two-way links, paths and change numbers are correct, and registered checksums and sizes are unedited
- Checked dates: checked dates and last\_clean\_date follow DA-04, and superseded and withdrawn rows keep their old dates
- Recalculated AIP object counts, byte totals and audit results: all 27 rows match and the counts add to 1,271
- Checked the 85 new events: numbering runs on, there is one per AIP per copy and one per exception, and the counts in the details are right. No Copy B event for DA-2026-010 is disclosed and reasonable
- Classified the extra files: 32 residual, 6 stray, 4 unregistered, 10 system, matching the Audits row
- Checked all 72 request lines: target and source paths, source checksums against scan or tape manifest, bytes, order, quarantine paths and the delete safety test all pass
- Confirmed Drummond\_notes.docx is the only object with no good copy on either disk or tape. The resupply owner, size and checksum in OI-2026-020 are correct
- Checked the open items: 15 open, 13 new, 2 closed on audit evidence. Line references, sizes, dates and owners agree with the files
- Compared the message with the files: its counts and claims hold. The need to ask Dam Safety before lines 8 and 11 run is stated in the message and in OI-2026-018
- Compared layout with the Q3 register and the ITS-27 form: same sheets and columns. Rendered Open Items and the request, and the text is readable and not cut off

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Register after posting the change log: 1,292 object rows, of which 1,271 Active, 7 Superseded (3 earlier plus 4 this quarter) and 14 Withdrawn. 134 new rows, DA-001159 to DA-001292 (40 ingest, 3 replacements, 22 PDF/A migrations, 1 replacement, 27 ingest, 41 ingest). 27 AIPs, 91,912,607,176 active bytes.
   - The work **agrees**
2. Copy A results: 1,256 PASS, 5 FAIL, 4 MISSING, 6 MISPLACED (total 1,271). FAIL: ROW\_v04\_p009, p010, p011, CD\_instr\_2017.xlsx, Drummond\_notes.docx. MISSING: IMG\_0610 to IMG\_0613. MISPLACED: six Exhibit F PDFs moved to 'New folder' in DA-2020-001.
   - The work **agrees**
3. Copy B results: 1,223 PASS, 5 FAIL, 2 MISSING, 41 PENDING (total 1,271). FAIL: T-140-19.tif, OH1\_09\_b.wav, CD\_instr\_2017.xlsx, Drummond\_notes.docx, App\_C\_stability.pdf. MISSING: Philipsburg\_1939.pdf and Philipsburg\_1979.pdf. PENDING: all of DA-2026-010, ingested November 2 after the November 1 replication.
   - The work **agrees**
4. CD\_instr\_2017.xlsx (DA-000784) has the same wrong checksum on A and B, so both are restored from LTO-2026-06, whose manifest shows the registered checksum. Drummond\_notes.docx (DA-001148) is wrong on both and was ingested July 14, after the June tape, so there is no good copy: no request line, and an open item for External Affairs (C. Cruz) to resupply.
   - The work **agrees**
5. Storage request has 72 lines: RESTORE 14 (8 on A, 6 on B), MOVE 6 (A), DELETE 48 (5 on A, 43 on B), QUARANTINE 4 (2 on each copy). The B deletes are 18 old paths of relocated files, 14 withdrawn duplicates, 6 stray Exhibit F copies and 5 system files.
   - The work **agrees**
6. Open Items: OI-2026-009 and OI-2026-011 close, because the replacement WR-47.pdf passes on both copies and LiveWire\_1958\_fall.pdf now passes on A. OI-2026-007 and OI-2026-012 stay open; OH1\_09\_b.wav still fails on B although the restore was reported complete. With one item per AIP per problem there are 13 new items, so 15 are open at close.
   - The work **agrees**
7. Format level R for 12 new objects: PR26\_crack\_map.jpg (a PNG with a .jpg extension), nine HEIC photos (fmt/1101, not in Formats, to be added there at level R) and two .evx files with no PUID.
   - The work **agrees**
8. AIP results: Exceptions for nine (DA-2011-001, 2012-004, 2018-002, 2019-002, 2020-001, 2021-003, 2023-002, 2026-007, 2026-008), Pending for DA-2026-010, Clean for the other 17. Events gains 85 rows: 10 for changes, 53 AIP-level fixity checks and 22 object-level failures.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
