# Recover deleted records from a USB stick

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Digital Forensics Analysts](../README.md) › everyday assignment for O\*NET task 21801

> **O\*NET task:** Recover data or decrypt seized data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Recover the deleted business files from an image of a seized company's USB stick, and log what came back whole, in part or not at all. |
|:---|:---|
| Employer (invented) | Brush Park Fiduciary Services, LLC, Detroit, MI |
| To hand over | Zip of recovered files and completed Excel recovery log |
| Time a person needs from scratch | **9 hours** (three estimates: 7, 9, 9) |
| Left for a person after the AI | **5 minutes**, so 99.1% of a person's time is saved (three judges: nothing, nothing, 18 minutes; three more on the confirmed mistake: 5 minutes, 5 minutes, 8 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket 2231 - Riopelle Cold Storage (matter 2026-014)**  
> **Opened by:** Kayla Gordon, Thu 06/11/2026 12:52 PM  
> **Queue:** Digital evidence  
> **Priority:** High  
> **Needed by:** Mon 06/15/2026, noon  
> **Subject:** Get the deleted files back off the USB stick
>
> Between calls so this is quick.
>
> Soo-ah imaged the stick we found in the office manager's desk (RCS-USB-01). It's down to phone lists and freezer logs, but Steven Mason says the receivables, customer agreements and deposit exports were kept on it. Looks like those folders got deleted. Linda has been through the office PC and the file room and they're nowhere else.
>
> Please recover whatever deleted files you can from the image. I need two things back:
>
> 1. **RCS-USB-01_recovered.zip** - the recovered files, in their original folders with their original names, so Linda can open them and get to work.
> 2. **RCS-USB-01_recovery_log.xlsx** - our log, filled in. It's attached with the header started. One line per deleted file, including the ones you can't get back. Fill in the "Linda's list" tab too, so she knows what she has and what she has to chase from customers or the bank. Codes and house rules are on the last tab.
>
> If only part of a file comes back, send the part. Linda will take half a month of receipts over nothing. Just make it obvious it's not the whole thing. She's tying these to bank statements and Teresa may have to stand behind them in court, so no guessing at missing figures.
>
> We don't need the live files, and no separate report. The log is enough.
>
> Attached: image (gzipped), imaging log, custody form, recovery log.
>
> Thanks, running to the 1:00  
> Kayla

Files that came with it ([all of them as text](inputs-as-text.md)):

- [RCS-USB-01.dd.gz](inputs/RCS-USB-01.dd.gz) · GZ file, 912 KB
- [RCS-USB-01\_chain\_of\_custody.pdf](inputs/RCS-USB-01_chain_of_custody.pdf) · PDF, 3 KB
- [RCS-USB-01\_imaging\_log.txt](inputs/RCS-USB-01_imaging_log.txt) · text, 2 KB
- [RCS-USB-01\_recovery\_log.xlsx](inputs/RCS-USB-01_recovery_log.xlsx) · Excel workbook, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [RCS-USB-01\_recovered.zip](output/RCS-USB-01_recovered.zip) · ZIP archive, 499 KB
- [RCS-USB-01\_recovery\_log.xlsx](output/RCS-USB-01_recovery_log.xlsx) · Excel workbook, 18 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Kayla, most of it came back. The stick has 35 deleted files. I recovered 24 whole and 2 in part, and those 26 are in the zip in their original folders. The image hash matched Soo-ah's log before I started.
>
> **What Linda has**
>
> | Item | Result | What's missing |
> |---|---|---|
> | A/R agings | Part | April 2026; there is no trace of one on the stick |
> | Cash receipts | Part | Most of April (see below); October to March are whole and add to their own totals |
> | Security deposit ledger | Found | Nothing, but it stops at 02/27/2026 |
> | 2025 write-off list | Not found | All of it; a later file was saved over it |
> | Storage agreements | Part | 3 are signed and 2 unsigned (Kercheval Creamery, St. Aubin Packing); none for the other 33 customers |
> | 2026 rate sheet | Found | Nothing |
> | Occupancy | Part | All of 2025, which was saved over; 2026 stops at 03/31 |
> | Deposit slips | Part | February; 03/20 is only the top of the slip, with no total |
>
> **Before she ties April to the bank:** `APR26DEP_PARTIAL.CSV` has only the end of the month.
> - **What is there:** it has 48 of 93 lines, adding to \$21,374.01. The other 45 lines, \$18,964.00, are gone.
> - **The total line:** the \$40,338.01 on the last line is for the whole month, so the lines above it won't add to it.
> - **What to ask for:** she needs bank deposit detail for 04/01 through 04/21. The 04/21 deposit may be short too.
>
> **For you or Teresa**
> - **When files were deleted:** the April receipts file was saved 05/04, and another file was written over part of it on 05/14 at 4:08 PM. By the stick's dates, it was deleted between those two times. The image doesn't show who did it.
> - **Deposits that don't agree:** Vernor's signed agreement says \$2,000, but the ledger shows \$1,500. Gratiot's says \$2,500, but the ledger shows \$2,750. I changed nothing.
> - **Not exported:** one personal item was held back and 4 temp files were only logged. The other 4 files can't be recovered.
>
> Please have the examiner fill in "Examiner / date" in the log header; I left it open.
>
> Files are in output/:
> - RCS-USB-01_recovered.zip
> - RCS-USB-01_recovery_log.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 5 minutes | 1 | 1 |
| Without it | 4 minutes | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **3 minutes**. All 35 deleted files are logged, the recovered files match their recorded fingerprints, and partial ones are clearly marked. Only the examiner's name and date are missing, which a log that may go to court needs.
  - Replace the placeholder at the top of the log with the name of the examiner and the date the recovery was done. (3 minutes)
- **4 minutes** (counts). The recovered files are sound, partial ones are clearly marked, and Linda's list tells her what to chase. Only the examiner's name and date are missing. The miscounted catalog scraps affect no business record.
  - Put the responsible examiner's name and the examination date in the log's header, where a placeholder still stands, because the log may be used in court. (4 minutes)
- **4 minutes**. The recovered files match the log's fingerprints, partial files are clearly marked, and Linda's list shows what to chase. Only the examiner's name and date are missing. The miscounted catalog scraps affect no business record.
  - Put the responsible examiner's name and the examination date in the log's header, where a placeholder still stands, since the log may be relied on in court. (4 minutes)

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The "Examiner / date" line in the log's header still holds a placeholder, and no examination date appears anywhere. The request was for a filled-in log, so a name and date must be added before it is used in court. *(missing)*
2. The log says five small scraps possibly left from the old 2019 promotional catalog remain on the stick. There are seven: clusters 3 and 4 each hold another 1,536 bytes. No business record is affected. *(fact or figure)*

The verdict: The recovery is accurate and complete: all 26 files match the image, split files are correctly rejoined, and partial files are clearly labelled with what is missing. Only small gaps remain: a blank examiner and date line, and an undercount of worthless catalog scraps.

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
| What it does best | It correctly rebuilds files split across the stick and states exactly what survives and what is lost in the two partial ones. | It correctly rebuilds files split across the stick and states exactly what survives, and what is lost, in the partial April receipts and March slip. | It correctly rebuilds files stored in scattered pieces and states exactly which lines and dollars of the partial April receipts survive. |
| What holds it back | The examiner name and date line is left as a placeholder, so the log must be completed before court use. | The examiner name and date in the log header are left as a placeholder, so someone must complete them before court use. | The examiner name and date are left as a placeholder, so the log needs completing before anyone relies on it in court. |
| Why this grade | Every recoverable file came back intact, including split ones that standard tools often garble. Partial and overwritten files are honestly labelled, and Linda knows exactly what to chase. Only the examiner's name and date need adding. | All 35 deleted files are logged, and the 24 exports match their logged fingerprints. Split files that standard tools often scramble came back whole, and partial ones are plainly marked. Only the examiner's name and date are missing. | Every recoverable business file came back intact, including split ones that standard tools often scramble. Partial and lost files are honestly labelled, and Linda knows what to chase. Only the examiner's name and date need adding. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The files are back under their original names, partial ones are clearly marked, and the log says what to chase. The missed deposit mismatch was an unrequested extra, and the miscounted scraps affect no business record.
- **Nothing** (the middle answer). The recovered files match the log, partial files are clearly marked, and Linda's gaps are spelled out. The missed deposit mismatch was an unrequested extra, and the catalog scrap miscount affects no business record.
- **18 minutes**. The recovered files are sound, match their recorded fingerprints, and partial ones are clearly marked. Linda can start now. The log may go to court, so its small error, blank examiner line and the missed deposit conflict need fixing.
  - Add St. Aubin Packing to the deposit mismatches in the message: its unsigned agreement says \$3,000 paid, the ledger shows \$750. (5 minutes)
  - Correct the log's note on the deleted catalog: seven leftover scraps remain, not five, including the two in clusters 3 and 4. (10 minutes)
  - Have the responsible examiner put their name and the date in the blank line at the top of the log. (3 minutes)

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **5 minutes**. Check the five agreements against the deposit ledger, then add St. Aubin Packing to the message's mismatch list: \$3,000 in its unsigned agreement, \$750 in the ledger.
- **5 minutes** (counts). Check the five agreements against the deposit ledger, then add St. Aubin Packing to the message's mismatch list: \$3,000 in the unsigned agreement, \$750 in the ledger.
- **8 minutes**. Check the five agreements against the deposit ledger, then add St. Aubin Packing to the message: its unsigned agreement says \$3,000 was paid, the ledger shows \$750.

### Confirmed mistakes

Mistakes that matter:

1. The message names two customers whose agreement and ledger deposits disagree, but omits the largest gap. St. Aubin Packing's unsigned agreement says \$3,000 was paid; the ledger shows \$750. It should be listed, noting the agreement is unsigned. *(missing)*

Slips that would do no harm:

1. The log says five leftover scraps remain in the space once used by the deleted promotional catalog. There are seven; the two largest, in clusters 3 and 4, were missed. The catalog is still unrecoverable and no business record is affected. *(fact or figure)*

The verdict: All 26 recoverable files came back exact, including the split ones, and the two partial files are clearly marked with honest figures. The one gap that matters is a \$2,250 deposit mismatch for St. Aubin Packing that the message fails to flag.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It correctly rebuilt files stored in scattered pieces and stated exactly what survives and what is lost in the partial April receipts. | It correctly rebuilds files split across the stick and states exactly what survives and what is missing from the two partial files. | It correctly rebuilds files stored in separate pieces and states exactly what survives of the April receipts, without guessing at missing figures. |
| What holds it back | The message flags two deposit mismatches but misses the largest, St. Aubin Packing, where the unsigned agreement says \$3,000 and the ledger \$750. | The message flags two customer deposit mismatches but misses the largest, St. Aubin Packing: \$3,000 in its unsigned agreement against \$750 in the ledger. | The message flags two deposit mismatches but misses the largest, St. Aubin Packing, where the unsigned agreement says \$3,000 and the ledger \$750. |
| Why this grade | Every recoverable file came back, including scattered ones many examiners would corrupt. Partial files are clearly marked, house rules followed and gaps explained for Linda. The missed deposit mismatch was an unrequested extra and damages no recovered record. | Every recoverable business file is back, partial files are clearly marked, and overwritten files are not passed off as recovered. The missed deposit mismatch was in an extra nobody requested; the recovered files and log remain sound. | All 35 deleted files are logged, 26 are properly recovered, and partial files are clearly marked. Linda knows what to chase. The missed deposit mismatch was in an extra check nobody requested, so the recovery itself stands. |

<details>
<summary>1 report that did not hold when checked</summary>

- The table says 'Most of April' is missing. By lines and by dollars, slightly less than half is missing. It should say the part before 04/21, or about half.
  - Dropped: The lost part covers 04/01 to about 04/21, most of the month by date and five of eight deposits. Exact figures follow directly below.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Image hashes: the unzipped .dd matches the imaging log on SHA-256, MD5 and SHA-1.
- Deleted entries: my own FAT16 parse found 35 deleted files. All 35 names, sizes, dates and first clusters match the log.
- Exports: I rebuilt all 26 files from the logged clusters. Every one is byte-identical to the zip, and every logged SHA-256 and byte count is right.
- Cash receipts: October to March line counts and totals match their closing lines. April has 48 lines adding to 21,374.01, leaving 45 lines and 18,964.00 missing, as stated.
- A/R agings: for all six months the open invoices add to the summary by customer and by age bucket. There are 38 customers in March.
- Deposit slips: 12/19 and 01/23 match the CSVs. 03/20 shows 9 whole lines that match. The 04/17 slip adds to 2,016.50.
- Overwritten files: Write-offs 2025, Occupancy 2025 and Copy of Freezer temps 2026-01 have no remnants left in their clusters.
- CATALOG.PDF remnants: I checked the slack space in clusters 2-61 and found more leftover data than the log reports.
- Agreements against the deposit ledger: I compared all five. Three disagree; the message names two.
- Layout: the log and Linda's list render with no cut-off notes.

Inspector 2:

- Image hash: MD5, SHA-1 and SHA-256 of the unzipped image match the imaging log and the log header.
- Parsed the FAT16 directories independently: 35 deleted files. Names, sizes, dates and first clusters all agree with the log.
- Status counts: 24 R, 2 P, 4 N, 4 T, 1 H. These match the message.
- All 26 zip files: SHA-256 and byte counts match the log, and the content maps to the clusters listed, including the four split files.
- Six A/R agings: zip checksums are good, invoices add to every customer balance, and each has 38 customers.
- Cash receipts October to March: line counts and totals match each closing line.
- April partial: 48 lines adding to 21,374.01. The missing 45 lines and 18,964.00 are right, and the cut is at the correct byte.
- Deposit slips: viewed all four. The December and January slips and the 9 whole lines of the March slip match the CSVs. The April slip adds to 2,016.50.
- Overwritten files (Occupancy 2025, Write-offs 2025, Copy of Freezer temps): confirmed nothing is left of them.
- Unused file ends inside the old CATALOG.PDF clusters: found seven leftover pieces, not five.
- Storage agreements against the deposit ledger: three of five disagree, but the message names only two.
- Template text, the codes tab and Linda's list wording are unchanged. All eight items on Linda's list are filled in.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The decompressed image's SHA-256 is ca47248e7eddf55a36536e4161db8bfd2b74b8b7eeaf427ae8480cd5a181f6dc and matches the imaging log. FAT16 partition at sector 32, 2,048-byte clusters.
   - The work **agrees**
2. 35 deleted files have directory entries (deleted folders not counted): 24 R, 2 P, 4 N, 4 T, 1 H. The zip therefore holds 26 files.
   - The work **agrees**
3. R (24): six A/R agings Oct 2025-Mar 2026; OCT25, NOV25, DEC25, JAN26, FEB26 and MAR26DEP.CSV; five storage agreements; security deposit ledger; 2026 rate sheet; Occupancy 2026 Q1; past due power bill letter; deposit slips 12/19/2025, 01/23/2026 and 04/17/2026.
   - The work **agrees**
4. Four whole files are fragmented and fail if read straight through. AR Aging 2025-10-31 = clusters 61, 63-69; AR Aging 2025-12-31 = 157-159, 223-227 (SHA-256 391acee7...); AR Aging 2026-01-31 = 232-235, 353-356 (SHA-256 f6f3537b...); security deposit ledger = 481-482, 486-489 (SHA-256 27d81a98...). The December and January agings also require skipping clusters of other deleted files.
   - The work **agrees**
5. APR26DEP.CSV is P. Its first cluster (769) and first 512 bytes of cluster 770 are overwritten by the live file Keys turned in.txt. Bytes 2,560-5,225 survive (2,666 bytes, the slack of 770 plus 771): the tail of one line, 48 whole lines totalling \$21,374.01 dated 04/21-04/28/2026, and the trailer showing 93 lines, \$40,338.01. Without the slack only the 1,130 bytes in cluster 771 are found.
   - The work **agrees**
6. Deposit slip 2026-03-20.jpg is P. The first 28 of 46 clusters survive (361-388, 57,344 bytes), showing the header and about the first ten check lines, the last one cut. The bottom and the total are gone: clusters 502-519 are now under the live Freezer temps 2026-04.csv.
   - The work **agrees**
7. N (4): CATALOG.PDF (under the live Office and later files), Occupancy 2025.xlsx (520-534, under Freezer temps 2026-04.csv), Write-offs 2025.xlsx (232-235, under the deleted January aging), Copy of Freezer temps 2026-01.csv (361-388, under the deleted 03/20 slip). T (4): two \~WRL temp files and two \~\$ lock files. H (1): Novak resume Apr 2026.docx.
   - The work **agrees**
8. Linda's list: 1 Part (no April 2026 aging on the stick); 2 Part (April incomplete); 3 Found; 4 Not found; 5 Found (three signed: Vernor, Gratiot Seafood, Dequindre; two unsigned: Kercheval, St. Aubin); 6 Found; 7 Part (2025 gone, Q1 2026 whole); 8 Part (three whole slips, one partial, none for February).
   - The work **differs, and the work is right**: Only item 5 differs: "Part" is fair, with agreements for 5 of 38 customers and two unsigned.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
