# Inspect the Long Hammock aerial imagery delivery

[All jobs](../../../README.md) › [Science](../../README.md) › [Remote Sensing Technicians](../README.md) › everyday assignment for O\*NET task 16986

> **O\*NET task:** Verify integrity and accuracy of data contained in remote sensing image analysis systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check a 52-tile aerial imagery delivery against its contract specification, record a status for every tile, and list the corrections the vendor must make. |
|:---|:---|
| Employer (invented) | Cypress Fork Mitigation Group, Orlando, FL |
| To hand over | Completed Excel inspection form and Word correction list for the vendor |
| Time a person needs from scratch | **6.5 hours** (three estimates: 6.5, 6.5, 7) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Jean Drummond <jdrummond@cypressforkmitigation.com>  
> **To:** Sanjay Martinez <smartinez@cypressforkmitigation.com>  
> **Date:** Monday, July 13, 2026, 8:42 AM  
> **Subject:** Long Hammock 2026 imagery: delivery inspection
>
> Sanjay,
>
> The Long Hammock imagery from Peninsula Aerial came in on Wednesday, July 8, and it's loaded on the image server. Please check it against Exhibit B before anyone works from it. I need two things by end of day Wednesday:
>
> 1. The inspection form, IR-1, filled in (Excel). Use the blank one attached. Every scheduled tile gets a row and a status. Ebony starts the vegetation classification next Monday and will only use tiles you mark ACCEPT.
> 2. A correction list for Jerry Price at Peninsula (Word, two pages at most). Give the tile names, what's wrong with each and what he needs to send us. I'll send it to him Thursday, July 16, as our written notice, so put the redelivery date on it.
>
> Attached:
>
> - Exhibit B and the tile index
> - Jerry's transmittal and his MD5 manifest
> - our load log, with checksums taken on his drive and again on the server after the copy
> - the image server's inventory, which shows what it read from each file's header, band statistics and sidecar
> - Austin's checkpoint survey, with Fatima's image picks on the second tab
> - the blank IR-1
>
> I approved the June 3 reflight of Block 4 by email on May 29, so the date on those tiles is fine.
>
> Fatima is doing the visual review (Section 5) on her own form. Leave that part to her.
>
> If something is wrong only with our copy, keep it off Jerry's list and note on the form that we need to reload it. I still have his drive in my office.
>
> Thanks,  
> Jean
>
> Jean Drummond  
> Monitoring Program Manager  
> Cypress Fork Mitigation Group, Orlando, FL

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Form\_IR-1\_imagery\_inspection.xlsx](inputs/Form_IR-1_imagery_inspection.xlsx) · Excel workbook, 12 KB
- [LH26\_Exhibit\_B\_imagery\_spec.pdf](inputs/LH26_Exhibit_B_imagery_spec.pdf) · PDF, 255 KB
- [LH26\_checkpoints.xlsx](inputs/LH26_checkpoints.xlsx) · Excel workbook, 10 KB
- [LH26\_image\_inventory.csv](inputs/LH26_image_inventory.csv) · CSV table, 17 KB
- [LH26\_load\_log.csv](inputs/LH26_load_log.csv) · CSV table, 13 KB
- [LH26\_manifest.md5](inputs/LH26_manifest.md5) · MD5 file, 6 KB
- [LH26\_tile\_index.csv](inputs/LH26_tile_index.csv) · CSV table, 3 KB
- [PAS\_transmittal\_2026-07-07.pdf](inputs/PAS_transmittal_2026-07-07.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LH26\_correction\_list\_Peninsula.docx](output/LH26_correction_list_Peninsula.docx) · Word document, 39 KB
- [LH26\_IR-1\_imagery\_inspection.xlsx](output/LH26_IR-1_imagery_inspection.xlsx) · Excel workbook, 19 KB

LH26\_correction\_list\_Peninsula.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="LH26_correction_list_Peninsula.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="LH26_correction_list_Peninsula.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> I've filled in the IR-1 and written the two-page correction list for Jerry. Of the 52 scheduled tiles, 26 are ACCEPT, 25 are RETURN and 1 is RELOAD. That is 48% returned, over the 10% limit, so the form marks Milestone 3 payment as hold.
>
> | | Block 1 | Block 2 | Block 3 | Block 4 | Total |
> |---|---|---|---|---|---|
> | ACCEPT | 12 | 8 | 6 | 0 | 26 |
> | RETURN | 4 | 4 | 4 | 13 | 25 |
> | RELOAD | 0 | 1 | 0 | 0 | 1 |
>
> **What's wrong**
> - **Block 4:** The whole block sits 0.97 ft too far east on average, against a limit of 0.50 ft, so all 13 tiles go back. The project as a whole still passes the accuracy test.
> - **Blocks 1 to 3:** 12 tiles have their own faults, listed tile by tile in both files. One of them, LH26_E6225_N13850, was never delivered. The drive still held 52 TIFs because it included LH26_E6400_N13875, which isn't on the index.
>
> **Before Monday**
> - **Reload one tile:** Our server copy of LH26_E6325_N13925 is cut off, although the log says COPIED. Please recopy it from Jerry's drive. Three checks on it are still open, so Ebony shouldn't use it until those pass.
> - **Remove the extra tile:** Take LH26_E6400_N13875 off the server so nobody uses it.
> - **Tell Ebony:** She will have nothing to work from in Block 4. ACCEPT also doesn't cover Fatima's visual review, which could still return some of those tiles.
>
> **Before you send the notice Thursday**
> - **Dates:** Redelivery is due Thursday, July 30, which is 10 business days from July 16. If you send the notice on another day, change that date. Any tiles Fatima returns need written notice to Jerry by July 22.
> - **Payment hold:** I included one sentence saying Milestone 3 is held under 7.5. Delete it if you'd rather tell him separately.
> - **Checkpoints:** I gave Jerry the size of the Block 4 error but no checkpoint coordinates, so the points stay independent for the retest.
>
> **Judgment calls**
> - **Checkpoint CP-11 is left out.** Austin found its panel dragged off the nail the day after Block 2 was flown, and the image is 6.8 ft off there. If it were counted, Block 2 and the project would both fail. CP-21 couldn't be picked, which leaves 28 points.
> - **I worked from the logs and the server inventory.** I didn't open the images themselves.
> - **Inspector and date:** The form shows Sanjay Martinez and July 13. Correct either one if it's wrong.
>
> Files are in output/:
> - LH26_IR-1_imagery_inspection.xlsx
> - LH26_correction_list_Peninsula.docx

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

- **Nothing**. Every faulty tile is caught and correctly explained, the accuracy figures and dates match the source files, our own bad copy is kept off the contractor's list, and the two-page notice is ready to send.
- **Nothing** (counts). I rechecked every tile against the raw files and all 52 statuses hold. The accuracy figures, file counts and dates are right, our own bad copy is kept off the contractor's list, and the notice fits two pages.
- **Nothing**. Rechecking every tile against the source files gave the same 26 accepted, 25 returned and 1 to reload. The accuracy figures, deadlines and file counts hold up, and the two-page notice is ready to send.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The form gives every scheduled tile the right status, and its accuracy figures hold up when recalculated. The two-page letter tells the contractor what to fix and by when, and leaves out the office's own bad copy. Nothing was found wrong.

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
| What it does best | It catches every faulty tile, separates the contractor's faults from the bad server copy, and tells Jerry exactly which files to send. | It catches every faulty tile, keeps the office's own bad copy off the contractor's list, and tells him exactly what to resend for each. | It finds every planted and real fault across all 52 tiles and tells the contractor exactly which files to resend and how. |
| What holds it back | The form's notes are dense, and the warning that accepted tiles still depend on the visual review sits in small text. | The correction list is dense, with long checksums and some diagnostic detail the contractor must read through to find the action. | The form's notes are dense, and the contractor notice carries a little more explanation than a correction list strictly needs. |
| Why this grade | All 52 tiles have a sound status, including subtle faults many inspectors would miss. The moved survey marker is rightly excluded, the dates are correct, and the two-page notice can be sent as it stands. | My own check of the files found the same faulty tiles and no others. The block shift, excluded checkpoint, payment hold and July 30 date are right, and both documents can be used as they stand. | My own recheck of the files against the specification gave the same faulty tiles. The block shift, excluded checkpoint, bad server copy and redelivery date are all handled correctly, and the notice is ready to send. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rechecked every tile against the logs, index and specification, and all 52 statuses hold up. The accuracy figures, file counts and dates are right, our own bad copy is kept off Jerry's list, and the notice fits two pages.
- **Nothing** (counts). Every scheduled tile has a status, and the faults match the source records when rechecked. The supplier notice fits two pages, carries the right redelivery date and leaves out the office's own copying error.
- **Nothing**. Re-running the checks against the supplied logs and inventory gave the same faulty tiles and the same accepted ones. The dates and file counts are right, and the two-page letter can be sent as written.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The inspection form and correction list correctly sort all 52 tiles, catch every file fault and the Block 4 shift, and give the right dates and payment hold. Rechecking against the source files turned up nothing wrong; both are ready to use.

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
| What it does best | It catches every faulty tile in the records, including the Block 4 shift, and separates Jerry's faults from the in-house bad copy. | It catches every planted and hidden fault, sorts contractor faults from the bad server copy, and tells Jerry exactly what to resend. | It catches every planted and subtle fault, separates contractor faults from the office's own bad copy, and tells Jerry exactly what to resend. |
| What holds it back | The notice is dense in places, with raw checksums and long table cells that Jerry must read carefully. | The notice is dense in places, and the tile log's small wrapped text and repeated Block 4 wording make it slower to scan. | The contractor notice is dense, and a few tile notes lean on inference from statistics because no image was opened. |
| Why this grade | My own check of all 52 tiles found the same faults and no wrongly accepted tile. The bad checkpoint is excluded with a reason, dates are right, and the contractor's notice is ready to send. | Every tile status matched my recheck of the source files. The moved survey marker was rightly excluded, the shifted block was caught, the dates are right, and the two-page notice can be sent as it stands. | Every tile has a sound status, the accuracy test rightly drops the disturbed checkpoint and fails Block 4, and the notice is short, dated and ready to send. Most professionals would miss or muddle something here. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared the index, manifest, load log and inventory: the missing tile (E6225\_N13850), the extra tile (E6400\_N13875), the drive/manifest mismatch (E6225\_N13925) and the truncated server copy (E6325\_N13925) all match the submission.
- Ran every Section 3 check from the inventory (format, CRS, corners, bands, coverage, clipping, sidecar): my list of faulty tiles is the same as the one on the form, and no ACCEPT tile has a fault.
- Compared dates, start times and sun elevation with the limits and the transmittal: only E6300\_N13975 (2025 date) and E6300\_N13800 (no sidecar) stand out, and both are recorded.
- Recomputed checkpoint errors for all points by block and for the project: counts, means, RMSE and NSSDA agree. With CP-11 included, Block 2 fails and project NSSDA is 2.47 ft, as stated.
- Checked the reason for leaving out CP-11 and CP-21 against the field and pick notes: supported under 4.4.
- Recounted statuses: 26 ACCEPT, 25 RETURN, 1 RELOAD, 48.1% returned, with correct block splits. The summary formulas cover the right ranges.
- Recounted the files asked of Peninsula: 24 TIFs and 3 XMLs is correct.
- Checked the dates: 10 business days from July 8 is July 22, and from July 16 is July 30. Both are correct.
- Compared quoted MD5s, byte counts, corner coordinates, percentages and Exhibit B section numbers with the inputs: all match.
- Checked the correction list: it is two pages, the reload tile is kept off it, and all returned tiles are named with a fault and a fix.
- Compared the form with the blank IR-1: template labels and sheets are unchanged, and Section 5 is left to Fatima.
- Looked at all page images: nothing is cut off, overlapping or unreadable.

Inspector 2:

- Rebuilt all tile checks from the index, manifest, load log and inventory: the same 26 ACCEPT, 25 RETURN and 1 RELOAD, with the same faults on the same tiles and no tile missed or wrongly flagged
- Compared MD5s: only E6225\_N13925.tif differs between drive and manifest, and only E6325\_N13925.tif differs between server and drive. Hashes and byte counts are quoted correctly, and the reload tile is kept off Jerry's list
- Compared files with the index: E6225\_N13850 is missing, E6400\_N13875 is extra and the E6300\_N13800 sidecar is missing. All three are reported correctly
- Checked header and statistics faults (EPSG:2236 on 3 tiles, PixelIsPoint on 2, exchanged positions on 2, BGR order, NIR equal to red, coverage 47.36 against 58.5, 2025 sidecar date): all match the inventory. Maximum clipping of 0.17% is confirmed
- Recalculated checkpoint errors with survey northing and easting in the right order: block means, RMSE and NSSDA all match (Block 4 mean x +0.971 ft, project NSSDA 1.19 ft)
- Tested leaving out CP-11: the field note supports it, and the figures quoted with it included (+0.63, -0.54, NSSDA 2.47) are right
- Calculated sun elevation from each sidecar's date and time: all agree with the stated values and all are above 35 degrees. Sidecar times for the exchanged pair fit the file names, as stated
- Counted business days: notice deadline July 22 and redelivery July 30 are both right
- Counted files requested from Jerry: 24 TIFs and 3 XMLs is right
- Traced the workbook formulas: ranges and criteria are correct, blank form labels are unchanged, and all 52 tile rows are in index order
- Rendered both files: the Word list is two pages, and no text is cut off or overlapping
- Checked the message against the files: its counts, dates and claims agree

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Tile status: 52 scheduled; 26 ACCEPT (Block 1: 12, Block 2: 8, Block 3: 6, Block 4: 0), 25 RETURN (4, 4, 4, 13) and 1 RELOAD (Block 2). Twelve returns are in Blocks 1-3 for file faults; all 13 Block 4 tiles return under 4.3.
   - The work **agrees**
2. Horizontal accuracy, 28 checkpoints used: project mean x +0.257, mean y -0.057, RMSEx 0.589, RMSEy 0.356, RMSEr 0.689, NSSDA 95% 1.192 ft, so the project test (4.2) passes. CP-11 is left out (panel dragged off its nail; error +5.37, -4.12 ft) and CP-21 could not be picked. With CP-11 kept, RMSEx would be 1.153 ft and fail.
   - The work **agrees**
3. Block 4 fails 4.3: mean x error is +0.971 ft (7 points) against a limit of 0.50 ft, an eastward shift of about 2 pixels. Mean y is -0.139 ft. Blocks 1-3 pass with mean x of +0.069, -0.051 and +0.032 ft. Block 4 was flown with a second camera and adjusted separately. All 13 tiles go back for re-rectification.
   - The work **agrees**
4. Checksums and completeness: LH26\_E6225\_N13925.tif on the drive does not match the manifest (vendor to resend). LH26\_E6325\_N13925.tif matches on the drive but the server copy is cut short (100,663,296 of 164,015,243 bytes), so it is our RELOAD and stays off the vendor list. LH26\_E6225\_N13850 was never delivered. The file count still reads 52 because LH26\_E6400\_N13875, which is not on the index, was included; it is not payable and not to be used.
   - The work **agrees**
5. Georeferencing faults: E6300\_N13900, E6325\_N13900 and E6350\_N13900 carry EPSG:2236 instead of 6438. E6250\_N13975 and E6250\_N13950 are PixelIsPoint with corners off by half a pixel (0.25 ft west and north). E6250\_N13875 and E6275\_N13875 have each other's coordinates (2,500 ft apart), so the names or the georeferencing are swapped.
   - The work **agrees**
6. Band faults: E6275\_N13825 is in B,G,R,NIR order (band description, and band 1 mean below band 3). E6275\_N13950 has band 4 statistics identical to band 1, so the near infrared band is a copy of red.
   - The work **agrees**
7. Coverage and sidecar faults: E6375\_N13875 (Block 4) has 47.36% valid pixels against 58.5% in the buffer. E6300\_N13800 (Block 4) has no XML sidecar. E6300\_N13975 has a sidecar dated 2025-05-07 where Block 2 was flown 2026-05-07; only the sidecar has to be resent. The two Block 4 faults must also be on the vendor list so the redelivery fixes them.
   - The work **agrees**
8. Result: 25 of 52 returned is 48.1%, over the 10% limit, so Milestone 3 payment is held (7.5). Notice is due by July 22, 2026 (10 business days from July 8). With notice on July 16, redelivery is due July 30, 2026.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
