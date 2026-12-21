# Check a USB drive for disguised files

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Digital Forensics Analysts](../README.md) › everyday assignment for O\*NET task 21796

> **O\*NET task:** Perform file signature analysis to verify files on storage media or discover potential hidden files.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it. The people, the companies and the papers in this assignment are invented.

| What was asked | Compare the true content of 228 files from a former purchasing manager's USB drive with their extensions, record exceptions, and supply openable copies of misnamed files. |
|:---|:---|
| Employer (invented) | Cantrell Ridge Forensic Accounting, PLLC, Little Rock, AR |
| To hand over | Excel signature analysis workbook and ZIP of working copies |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 10) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Diane Elliott <delliott@cantrellridgefa.com>  
> **To:** Tunde Phillips <tphillips@cantrellridgefa.com>  
> **Cc:** Alexis Mendoza; Emeka Maldonado  
> **Date:** Monday, September 14, 2026, 8:52 AM  
> **Subject:** CR-2026-0412, Item E003: file signature analysis
>
> Tunde,
>
> Please carry out the file signature analysis on Item E003, the USB drive from Jerry Knight's desk at Saline Valley Building Supply. Emeka imaged the drive on Thursday and released the logical export to you this morning. It holds 228 active files.
>
> Alexis's team begins its review of the drive on Thursday. Before then, she needs to know that each file is what its extension says it is, and which files are something else. She will open the referred files first, so please ensure that the reason given for each one states plainly what the content is.
>
> Kindly follow WI-07 and use revision 9 of the reference table. Please deliver:
>
> 1. The signature analysis workbook (.xlsx), covering every file in the export.
> 2. The working copies (.zip), so that the accountants can open the misnamed files without further assistance.
>
> Your work should be confined to the active files in the export. Emeka is handling deleted files and unallocated space separately, and he will also take up anything you are unable to identify.
>
> I would be grateful to have both files by noon on Wednesday, September 16. Please address them to Alexis, with a copy to me.
>
> The following are attached:
>
> - CR-2026-0412_E003_logical_export.zip
> - CR-2026-0412_E003_file_listing.csv
> - CR-2026-0412_E003_custody_record.pdf
> - CR-2026-0412_E003.E01.txt
> - WI-07_File_Signature_Analysis_rev3.docx
> - File_Signature_Reference_rev9.xlsx
>
> Thank you.
>
> Diane Elliott, CPA, CFE  
> Director of Forensic Technology  
> Cantrell Ridge Forensic Accounting, PLLC  
> Little Rock, Arkansas

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CR-2026-0412\_E003.E01.txt](inputs/CR-2026-0412_E003.E01.txt) · text, 1 KB
- [CR-2026-0412\_E003\_custody\_record.pdf](inputs/CR-2026-0412_E003_custody_record.pdf) · PDF, 4 KB
- [CR-2026-0412\_E003\_file\_listing.csv](inputs/CR-2026-0412_E003_file_listing.csv) · CSV table, 39 KB
- [CR-2026-0412\_E003\_logical\_export.zip](inputs/CR-2026-0412_E003_logical_export.zip) · ZIP archive, 1.8 MB
- [File\_Signature\_Reference\_rev9.xlsx](inputs/File_Signature_Reference_rev9.xlsx) · Excel workbook, 10 KB
- [WI-07\_File\_Signature\_Analysis\_rev3.docx](inputs/WI-07_File_Signature_Analysis_rev3.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CR-2026-0412\_E003\_signature\_analysis.xlsx](output/CR-2026-0412_E003_signature_analysis.xlsx) · Excel workbook, 33 KB
- [CR-2026-0412\_E003\_working\_copies.zip](output/CR-2026-0412_E003_working_copies.zip) · ZIP archive, 210 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> **To:** Alexis Mendoza  
> **Cc:** Diane Elliott  
> **Subject:** CR-2026-0412, Item E003: file signature analysis
>
> Alexis,
>
> The signature analysis workbook and the working copies for Jerry Knight's USB drive are ready. The export matches the custody record, and all 228 files match the MD5 values in the file listing. Of those, 187 are what their names say. The other 41 are on the Exceptions sheet: 8 referred, 2 unresolved and 31 explained.
>
> **Open these eight first.** The number is the start of the working copy's file name.
>
> | Item | Named as | What it is |
> |---|---|---|
> | 126 | Printer driver | Bank statement for Ouachita Grade & Haul LLC, July 2026; authorized signer J Knight |
> | 128 | Printer driver | Excel list of 12 Ouachita invoices, with columns headed "JK 60%" and "Cash to R" |
> | 133 | Printer driver | Scanned certificate of organization for Ouachita; agent R. Knight |
> | 144 | Deer camp photo | A real photo with a ZIP archive added to the end. It holds a 2025 payouts workbook and the Ouachita operating agreement. |
> | 154 | Music track | Word note from "J" to "R" about the PO box, load tickets and deposits |
> | 159 | Pie recipe | Blank Ouachita invoice form in Excel, billed to Saline Valley |
> | 210 | Windows thumbnail file | Excel sheet of yard rates against billed rates, and loads run against loads billed |
> | 225 | Log file | Picture of a signature over the typed name "C. Lynch" |
>
> **Files you cannot read**
> - **Item 6, "Aging 2026-06 JK copy.xlsx":** this is password-protected. It is marked Explained because the password accounts for the mismatch, but nobody has seen the content. I did not try any passwords.
> - **Item 85, "Trinity_credit memo.pdf":** this is zero bytes. If the memo matters, it will have to come from another source.
> - **Item 135, "jk_archive.dat":** this looks like random data, possibly encrypted. It goes to Emeka.
> - **Item 104, "SCN_0015.jpg":** this contains only zeros. It also goes to Emeka.
>
> **For Diane:** the custody record shows that Cheryl Lynch, the Controller, collected this drive and held it from September 4 to 9. You may want to consider that before item 225 is discussed with the client.
>
> **Assumptions**
> - The causes given for the explained files, such as a scanner setting or a bank export, are the ordinary ones that fit the content. I did not confirm them with the bank, the vendors or Saline Valley.
> - I dated the Summary sheet September 14, the day the export was released. Please correct it if your file needs a different date.
>
> Deleted files and unallocated space are not covered.
>
> Tunde Phillips
>
> Files are in output/:
> - CR-2026-0412_E003_signature_analysis.xlsx
> - CR-2026-0412_E003_working_copies.zip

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

- **Nothing**. All 228 files are covered, and my own checks agreed with the results. The eight suspicious files are plainly described and listed first, and the renamed copies are exact and carry the right file types.
- **Nothing** (counts). All 228 files are covered and correctly identified. The eight suspicious ones are listed first with plain descriptions that match their contents. The renamed copies are unaltered and named as the firm's procedure requires.
- **Nothing**. All 228 files are covered and correctly sorted. The eight suspicious ones are plainly described, and their descriptions match what the files contain. The renamed copies are intact, so the accountants can start straight away.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The work accounts for all 228 files, finds the eight disguised or altered ones, including an archive hidden behind a photograph, and says plainly what each contains. The counts, file fingerprints and working copies all check out, and nothing wrong was found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It finds every disguised file, including the archive hidden behind a deer camp photo, and says plainly what each one contains. | It finds every disguised file, including an archive hidden behind a photograph, and says plainly what each one contains. | It finds all eight disguised files, including a ZIP hidden behind a deer camp photo, and says plainly what each one contains. |
| What holds it back | The line on the disguised letter says only "load tickets", not that the writer offers to make them up. | Some reasons run longer than the one line the procedure asks for, and the note about the typed letter undersells its content. | Some causes given for ordinary mismatches, such as scanner settings or vendor systems, are stated as fact though they are only likely. |
| Why this grade | All 228 files are checked and classified by the firm's procedure. The eight suspicious ones come first with plain descriptions, the renamed copies open and match the originals, and unidentified files are reported without guessing. | All 228 files are listed and checked, the eight suspicious ones come first with clear descriptions, and the renamed copies are exact and carry the right file types. My own checks found no error that matters. | All 228 files are checked and correctly sorted, hashes agree, the hidden and misnamed files are caught and plainly described, and the renamed copies are faithful. Most analysts would miss or mislabel at least one trap. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 228 files are covered and correctly identified. The eight suspicious ones are plainly described, the renamed copies match the originals, and files that could not be read are openly flagged. The accountants can start straight away.
- **Nothing** (counts). All 228 files are covered and their fingerprints match the official listing. The disguised files are correctly identified and plainly described, and the renamed copies are unaltered. Files nobody could read are clearly flagged for follow-up.
- **Nothing**. All 228 files are covered, the checksums agree, and the hidden or misnamed files were found and plainly described. The renamed copies are exact and carry the right extensions, so the accountants can start straight away.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The work correctly checks and classifies all 228 files, says plainly what the eight suspicious files really are, and supplies faithful copies under the right file types. Checked against the original export, nothing in it was found to be wrong.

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
| What it does best | It finds all eight disguised files, including an archive hidden behind a deer camp photo, and says plainly what each one contains. | It correctly sorts all 228 files, catches the archive hidden inside a photo, and says plainly what each of the eight suspicious files contains. | It correctly finds all eight disguised files, including the archive hidden inside a photo, and says plainly what each one contains. |
| What holds it back | Causes given for some explained files, such as scanner settings or vendor software, are stated as fact in the workbook and qualified only in the message. | The line on the "J to R" letter undersells it, mentioning load tickets without saying the writer offers to make some up. | Some causes for harmless mismatches are stated as fact in the workbook, though the message admits they were not confirmed. |
| Why this grade | All 228 files are checked and correctly sorted, the hidden material is found and described plainly, and the copies are unaltered. The covering message tells the accountants what to open first and flags a sensitive custody point. | My checks of hashes, file types and hidden data agreed with the workbook. It follows the firm's procedure closely, the renamed copies are unaltered, and the cover note tells the reviewer exactly what to open first. | All 228 files are accounted for and the checksums hold. Every disguised file is found and plainly described, and the renamed copies match the originals. The message says what to open first and what cannot be read. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Export ZIP SHA-256 matches the custody record; MD5, SHA-1 and size match the listing for all 228 files
- All 228 All Files rows: item, path, size and first 16 bytes agree with the export; no differences
- Independent type identification (headers, OLE streams, Office parts) gives the same type for every file; statuses follow WI-07
- End-of-file checks on JPEG, PNG, PDF, GIF, ZIP/Office, RTF, PE and MP3: only item 144 has added data (5,689 bytes from byte 14,992); item 99 has zero padding, as noted
- Counts recomputed: 159/29/34/3/2/1 = 228; 8 referred, 2 unresolved, 31 explained = 41; formulas agree
- Opened the content of all eight referred files; the descriptions in the workbook and message match
- Opened or rendered the explained files that have content (bank HTML, scans, quotes, photos, statement, Word recovery copy); names, dates and numbers match
- Recycle Bin records, thumbnail catalog, shortcut, owner files and the entropy of item 135 decoded; all match the notes
- Working copies: 28 files in one flat folder, correctly named; 27 have the original's MD5, and 0144 is the carved ZIP and opens; the ZIP hash matches the Summary
- Message claims checked, including C. Lynch's custody from September 4 to 9 and 187 files as named; all correct
- Workbook has the three sheets, the columns and the sort order that WI-07 requires

Inspector 2:

- Export ZIP SHA-256 recomputed: equals the custody record. MD5, SHA-1 and size recomputed for all 228 files: all agree with the file listing.
- All Files sheet: path, size and first 16 bytes compared with the export for all 228 rows: no differences.
- Types re-derived independently (JPEG, PNG, PDF, ZIP/Office, OLE streams, PE, RIFF, TIFF, MP3 frames, RTF, text read): all types and statuses agree with WI-07 and table rev. 9.
- Data after end markers checked in JPEG, PNG, PDF, ZIP, PE and MP3 files: only item 144 (5,689-byte ZIP at byte 14,992) and item 99 (3,967 zero bytes at 20,609), both as reported.
- Referred items 126, 128, 133, 144, 154, 159, 210 and 225 opened and read: names, dates, account number, invoice range and column headings match the stated reasons.
- Explained and unresolved items checked: \$I paths and deletion times, owner files, AppleDouble pairs, thumbnail cache, scan ticket numbers, item 135 entropy 7.9994, item 104 all zeros: all correct.
- Summary counts retraced: 159/29/34/3/2/1 = 228 by status; 8/2/31 = 41 by disposition; the message's 187 + 41 also ties.
- Working copies: 28 files, 27 byte-identical to the originals, item 144's archive carved correctly and extracts; names follow WI-07; the ZIP and archive hashes on the Summary sheet are correct.
- Required sheets, columns, sort order and file names checked against WI-07 sections 6 and 7: all present.
- Message to Alexis checked against the custody record and files, including Lynch holding the drive September 4 to 9: accurate.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Verification: the export ZIP's SHA-256 equals the value on the custody record (1aa4a83f...0af8d49 as printed there); all 228 files (2,437,715 bytes) agree with the listing's MD5 and size, with none missing or extra.
   - The work **agrees**
2. Status counts under WI-07: Match 159, Text 29, Alias 34, Bad signature 3, Unknown 2, Empty 1, total 228. The extensionless IndexerVolumeGuid is Text (UTF-16 GUID).
   - The work **agrees**
3. Exceptions sheet: 41 rows, made of the 40 files that are not Match or Text plus item 144 (Match with appended data). Dispositions: Refer 8, Unresolved 2, Explained 31.
   - The work **agrees**
4. Refer (8): 126 hpmsys64.sys = PDF bank statement, Ouachita Grade & Haul LLC; 128 hpzids64.dll = xlsx ledger 'OGH'; 133 hpcui190.dll = JPEG of LLC certificate; 154 track06.mp3 = docx note from J to R; 159 Chess Pie.docx = xlsx blank invoice form (xl/ inside, no word/); 210 Price Lists/Thumbs.db = Excel 97 xls (Workbook stream), hauling rates; 225 ckscan.log = PNG of a 'C. Lynch' signature; 144 IMG\_3318.jpg = valid JPEG with a ZIP appended.
   - The work **agrees**
5. Item 144 detail: the JPEG ends with FF D9 and a 5,689-byte ZIP starts at offset 14,992 (MD5 f56bd66a72adabb186f5c46b7a6670e1). It holds 'OGH 2025 payouts.xlsx' and 'OGH operating agreement.pdf'. Status stays Match; the ZIP is carved out as 0144\_IMG\_3318.jpg.zip.
   - The work **agrees**
6. Unresolved (2): 135 jk\_archive.dat, 327,680 bytes, no header, entropy about 8.0 bits per byte, consistent with encrypted data but not proven (Unknown); 104 SCN\_0015.jpg, every byte 00 (Bad signature).
   - The work **agrees**
7. Explained (31): 7 bank .xls that are HTML (7-13); 3 vendor .doc that are RTF (213, 214, 216); OOXML as .xls (209); PDF as .tif (96); TIFF as .jpg (101); PNG and WebP as .jpg (182, 185); JPEG as .png (218, 220); no extension, JPEG 158 and PDF 222; Word \~WRL .tmp (228); 2 \$I records (1, 2); 4 AppleDouble (173-176); password-protected xlsx in OLE (6); 2 owner files (119, 227); zero-byte PDF (85); WPSettings.dat (224). Items 99 (zero padding after FF D9) and 107 (PDF header at offset 6) are Match, not exceptions.
   - The work **agrees**
8. Working copies: 28 files. 34 Alias less 2 \$I, 4 AppleDouble and 1 password-protected workbook gives 27, plus the ZIP carved from item 144. Names follow the pattern 0128\_hpzids64.dll.xlsx, and the 27 whole-file copies keep the MD5 of the original.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
