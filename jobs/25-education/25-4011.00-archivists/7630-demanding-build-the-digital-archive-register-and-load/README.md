# Build the digital archive register and load list

[All jobs](../../../README.md) › [Education](../../README.md) › [Archivists](../README.md) › demanding assignment for O\*NET task 7630

> **O\*NET task:** Create and maintain accessible, retrievable computer archives and databases, incorporating current advances in electronic information storage technology.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a searchable archive database, choose which copy of 665 master files to load, and write a memo on losses, sequence and spending. |
|:---|:---|
| Employer (invented) | Overland Water & Power Authority, Fort Collins, CO |
| To hand over | SQLite database, CSV load list and Word memo of up to three pages |
| Time a person needs from scratch | **60 hours** (three estimates: 50, 60, 60) |
| Left for a person after the AI | **1 hour 31 minutes**, so 97.5% of a person's time is saved (three judges: 1 hour 30 minutes, 1 hour 31 minutes, 2 hours) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Archive move: notes from Tuesday's meeting**
>
> Tuesday, February 10, 2026, 10:00, HQ Room 204  
> Present: Deborah Reed, Andrew Austin, Mason Davis, Carmen Mendoza, Fatima Ortega. Alexander Long by phone.
>
> 1. ARCH-NAS1 goes back to the lessor on May 1. Everything in the digital archive moves to the new repository before then.
> 2. DigiCat is retired at the same time. Fatima needs one database the reference desk can search.
> 3. Mason walked through his January inventory and his dates. They are in his email.
> 4. Carmen confirmed \$20,000 for this fiscal year. It covers the equipment, the hosted copy and any outside digitizing. There will be no second request before July. The equipment quote runs out March 13.
>
> **Action item (you), due Friday, February 20**
>
> Build the new register and settle what gets loaded. Hand over three files:
>
> - **`owpa_register.sqlite`**: the new archive register, replacing DigiCat. Policy AR-12, Appendix B says what it has to hold and do.
> - **`load_list.csv`**: one row for every master file, saying which copy goes into the repository. Columns are in Appendix B. Mason's team will run it exactly as you write it.
> - **`archive_move_memo.docx`**: a memo to Andrew and me, three pages at most. We will act on it without another meeting, so be definite. Cover:
>   - the state of the masters and what we have lost, if anything
>   - what each of us does between now and April 30, in order, with dates
>   - which lines of the Horsetooth quote to order, what to send out for digitizing this year, and what waits, with the cost of each and the total
>
> Andrew has not worked with archives before. Write the memo so he can follow it.
>
> Everything is in the project folder:
>
> - DigiCat export
> - accession register
> - accession manifests
> - January inventory lists (network storage, tape, offsite)
> - 2019 embed job log
> - storage log
> - Mason's email
> - Horsetooth quote
> - originals inventory, with digitizing rates
> - policy AR-12
>
> Use February 20, 2026 as the date for anything that depends on today's date.
>
> Deborah Reed  
> Archives & Records Manager  
> Overland Water & Power Authority

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-02-09\_Davis\_archive\_move.eml](inputs/2026-02-09_Davis_archive_move.eml) · email, 2 KB
- [AR-12\_digital\_preservation\_policy.docx](inputs/AR-12_digital_preservation_policy.docx) · Word document, 38 KB
- [Horsetooth\_quote\_HDS-26-0217.pdf](inputs/Horsetooth_quote_HDS-26-0217.pdf) · PDF, 3 KB
- [accession\_manifests.txt](inputs/accession_manifests.txt) · text, 32 KB
- [accession\_register.xlsx](inputs/accession_register.xlsx) · Excel workbook, 9 KB
- [archive\_storage\_log.txt](inputs/archive_storage_log.txt) · text, 2 KB
- [digicat\_export\_2026-02-03.csv](inputs/digicat_export_2026-02-03.csv) · CSV table, 95 KB
- [embed\_job\_2019-05.log](inputs/embed_job_2019-05.log) · log, 18 KB
- [originals\_inventory.xlsx](inputs/originals_inventory.xlsx) · Excel workbook, 26 KB
- [scan\_nas\_2026-01.csv](inputs/scan_nas_2026-01.csv) · CSV table, 193 KB
- [scan\_offsite\_2026-01.csv](inputs/scan_offsite_2026-01.csv) · CSV table, 64 KB
- [scan\_tape\_2026-01.csv](inputs/scan_tape_2026-01.csv) · CSV table, 46 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [archive\_move\_memo.docx](output/archive_move_memo.docx) · Word document, 42 KB
- [load\_list.csv](output/load_list.csv) · CSV table, 162 KB
- [owpa\_register.sqlite](output/owpa_register.sqlite) · SQLite database, 2.9 MB

archive\_move\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="archive_move_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="archive_move_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> I've built the register, the load list and the memo to you and Andrew, which runs three pages. The move can be done by April 30 for **\$19,104** of the \$20,000.
>
> **Stop two things on Mason's schedule now:**
> - **The March 2 erase of the offsite drives.** They hold the only good copy of three photographs.
> - **Horsetooth taking the old tape drive and cartridges.** We need 24 files from those tapes, and neither new drive can read them.
>
> **State of the masters:** there are 665 master files, and I certified 641.
> - **Lost:** two images have no good copy and no original, a 1943 aerial photograph and a 1958 newsletter negative. The aerial might still be recovered from tape.
> - **Loading straight from ARCH-NAS1 would be a mistake.** The masters folders there have the wrong file in 41 cases. The offsite drives were refilled from ARCH-NAS1 after its 2021 disk failure, so they repeat the same damage.
>
> **Please check these decisions:**
> - **Seven Sorensen negatives are marked N.** The pictures are complete, but the captions embedded in 2019 are missing. AR-12 makes those part of the master. If you would sign for them as they are, change them to Y in both the load list and the register.
> - **126 files from 2009-002 and 2010-006 have no arrival checksum.** I certified them by comparing copies. Eight were judgment calls, and the load list gives the reason for each.
> - **The nine valve house scans had no numbers.** I assigned OWP-2023-004-0001 to -0009.
> - **A duplicate DigiCat number, OWP-2019-003-0017, is now 0018 for one of the two records.** The sleeve note supports this.
> - **I assumed Carmen places both orders.**
>
> **Before you send these on:**
> - Add a name to the memo's From line.
> - Ask Mason not to open and save the load list in Excel, which can change the dates and checksums.
> - Platte River's rate sheet gives no turnaround time. Files that come back late will not hold up the move.
> - I tested the register's searches but could not open it in DB Browser here. Fatima should try it there first, starting with the `how_to_search` table.
>
> Files are in output/:
> - owpa_register.sqlite
> - load_list.csv
> - archive_move_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 30 minutes**. The memo, orders and load list are sound and can be acted on; the memo's two wrong figures change no decision. But the register's subject search silently misses many items, and policy requires it to return everything.
  - Complete the register's subject tags from titles and item types, so a subject search returns everything, then retest it and correct the search instructions. (1 hour 30 minutes)
- **1 hour 31 minutes** (counts). The load list and the memo's plan, dates and costs are sound and can be acted on. But the register's subject search silently misses items, half the engineering drawings for example, and the policy requires complete results.
  - Complete the register's subject search so each topic returns every item on it, using titles, material types and structures as well as volunteers' tags, then test it and correct the search instructions. (1 hour 30 minutes)
  - Replace the "name to be added" placeholder in the memo's From line with the archivist's name. (1 minute)
- **2 hours**. The memo, costs and load list are sound and can be acted on now. The register's subject search misses many items, such as half the engineering drawings, though policy requires complete results. The memo's wrong counts change no decision.
  - Add the missing subject labels in the register, using each item's type, title and structure, so a subject search finds everything, then test it and correct the search instructions. (2 hours)

### Confirmed mistakes

Mistakes that matter:

1. The register's subject search promises "everything on one subject" but returns only items volunteers happened to tag. "Engineering drawings" finds 52 of 104, and "Safety" misses all five safety award photos. Policy requires complete results, and topic searches carry no warning. *(does not work)*

Slips that would do no harm:

1. The memo says 104 of the 131 differences between tape and server are only the captions added in 2019. The right number is 97. In the other seven, the server file is also damaged, as the memo's own table shows. *(fact or figure)*
2. The memo says the 106 masters with one good copy total 2.6 TB. They total about 2.5 TB. Three of them also have identical good copies on tape and offsite under other file names. *(fact or figure)*

The verdict: The load list picks the right copy of all 665 files, and the memo gives a clear, affordable plan that stops two destructive steps. The main fault is the register's subject search, which silently misses many items; two memo figures are slightly off.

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
| What it does best | It traces every master to its best surviving copy and stops two planned steps that would have destroyed the only good files. | It traces the right copy of all 665 masters and stops two planned steps that would have destroyed the only good copies. | It catches two planned steps that would destroy needed copies and picks a defensible source for each of the 665 master files. |
| What holds it back | The register's subject search returns only what volunteers tagged, so topic requests come back incomplete without any warning, contrary to policy. | The register's subject search claims to return everything but finds only items volunteers tagged, so topic searches miss records without warning. | The register's subject search returns only what volunteers tagged, so reference staff get incomplete results that policy says must be complete. |
| Why this grade | The load list matches the inventories throughout, the budget adds up, and the memo prevents permanent loss. The incomplete subject search is a real fault but fixable later, and most professionals would miss more than this. | The load list can be run as written, and the memo gives dated tasks and a costed order within budget. The incomplete subject search needs fixing, but it endangers no files, and most professionals would miss more. | The urgent decisions, file choices, budget and schedule are sound and ready to act on. The subject search needs fixing, but that can be done later without endangering any records. Most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the expected checksum for every master from the manifests and the 2019 embed log and compared all 665 load list rows: every path, size and MD5 matches the inventory for its stated source, and the choice of copy holds up.
- Counted good, damaged, altered, empty and cut-short masters: 617/24/7/8/4/3/2 = 665, with 641 certified, agrees with the memo.
- Checked Mason's numbers: 537 of 584 NAS/offsite matches and 131 of 441 tape differences both reproduce.
- Split the 131 tape differences: 104 are files in the embed job, but only 97 of those differ solely by the captions.
- Summed masters with a single good copy on ARCH-NAS1: 106 files is right, but they total 2.47 TB, not 2.6 TB.
- Access codes checked against AR-12 (drawings, executive sessions, 25-year/death rule, ended embargo, HOLD): all correct, including Dunraven = Stonewall and 100 STAFF sheets.
- EDTF dates checked for every DigiCat date pattern: no errors found.
- Costs recalculated from the quote and rate sheet: \$15,914 + \$3,190 = \$19,104; HX-48, LTO-9 and July figures also correct.
- Dates checked: weekdays, delivery window of 10 to 14 business days, quote expiry and scanner Fridays all correct.
- Register: integrity and foreign keys clean, load\_list view equals the CSV, data dictionary covers every column, and all sample queries run.
- Register subject search compared with item type: it misses many items the volunteers did not tag.
- Memo pages viewed: three pages, readable, nothing cut off or overlapping.

Inspector 2:

- Rebuilt the three-way comparison of NAS, tape and offsite against the manifests and the embed log: 665 masters, 617 good on NAS, 41 wrong in the masters folders (36 damaged, 5 edited June 2023). Matches the memo.
- Checked every load list row against the inventories: path, size and md5 all agree; 633 NAS, 24 TAPE, 5 OFFSITE, 3 NONE; 641 Y and 24 N. No errors.
- Checked object IDs and load names, including studio negative numbers that Excel had turned into dates, the duplicate 0017 record and seven JPEGs named .tif: correct.
- Checked access codes against AR-12 and the accession terms: 100 STAFF sheets, 38 CLOSED, 9 HOLD, and 135 restricted access copies. Correct.
- Checked EDTF dates against DigiCat wording, including two-digit years: correct.
- Recalculated all costs: Horsetooth \$15,914, Platte River \$3,190, total \$19,104, July request \$5,460. Correct.
- Checked LTO compatibility, delivery dates, reel and U-matic running times, and missing minutes: correct.
- Recalculated the one-good-copy figure: 2.47 TB, not 2.6 TB, and three of the 106 files have identical copies on tape and offsite.
- Register: integrity and foreign keys are clean, the data dictionary is complete, and the load\_list view equals the CSV.
- Ran the register's searches: year, creator and structure work; the subject search misses many relevant items.
- Looked at all three memo pages: three pages, readable, no layout faults.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. COUNTS. 665 master files; 568 cataloged and digitized objects plus nine uncatalogued files (2023-004), 14 not digitized, 3 withdrawn. Sources in the load list: NAS 633 (including the two \_working files, the 14 damaged or cut-off files loaded as best surviving, and the two 2009 photographs), TAPE 24, OFFSITE 3, either TAPE or OFFSITE 2 more, NONE 3. NONE for any of the 14 damaged or cut-off files is also acceptable if the note says the file is kept elsewhere. HOW. Skip system files (Thumbs.db, .DS\_Store, .\_ files). For each master the right md5 is the 'after' value in the 2019 log if the file was in that job, otherwise the manifest value. If NAS has it, use NAS. If not, search every list for the manifest md5. For 2009-002 and 2010-006 there is no manifest: agreement of all copies sets the starting point, and the eight conflicts are decided as in c2. SILENT DAMAGE ON NAS: 36 files on vol2, counting the two rescued from \_working = 6 (2010-006) + 7 (2012-004) + 2 (2014-003) + 11 (2015-009) + 4 (2018-002) + 1 (2018-007) + 5 (2019-003). Of these 24 come back from tape, 2 from \_working, 10 have no good copy. ONLY GOOD COPY: NAS 106 files, 2.47 TB (39 video, 36 of 2022-006, 20 of 2024-002, 9 of 2023-004, 2 in \_working); tape 24 files; offsite 3 files. MASON'S FIGURES are true but misread: 131 tape differences from NAS = 97 good edited files + 24 damaged on NAS + 2 cropped on NAS + 6 bad on tape + 2 unreadable on tape. MONEY. Storage: 7,940 + 4,480 + 72 (one cartridge; 144 for two) + 2,100 (5 TB x \$140 x 3 years) + 1,250 = 15,842 (15,914). TL-2 support, optional, 620. Urgent digitizing 3,190: negatives 3 x 85 + 300 = 555; aerial 140 + 300 = 440; U-matic 2 hours x 410 + 220 + 300 = 1,340; cassettes 3 x 185 + 300 = 855. Total 19,032 to 19,724. Waiting: reels 4 x 3 hours x 185 + 300 = 2,520; Mylar 3 x 110 + 300 = 630, or no charge in house. Budget 20,000. Order by 13 March. SEQUENCE. February: cancel the 2 March refresh, copy the NAS-only, tape-only and offsite-only files to the new USB drives (not FAT32), check md5. By 13 March: order. On delivery, late March to early April: install, load from the list, check every md5, write LTO-8 for Loveland and the Columbus copy. Before 30 April: check the copies, sign off, then release ARCH-NAS1. TL-2 and the cartridges go only after sign-off, or are kept. ALSO ACCEPTABLE. A different layout that still gives three copies, one offline and one out of region, within \$20,000. Asking Horsetooth to take TL-2 later, provided the \$900 is not needed to balance. Seven flood photographs named .tif are really JPEG (owp\_2014-008\_0003\_001.tif, owp\_2014-008\_0004\_001.tif, owp\_2014-008\_0006\_001.tif, owp\_2014-008\_0013\_001.tif, owp\_2014-008\_0014\_001.tif, owp\_2014-008\_0015\_001.tif, owp\_2014-008\_0016\_001.tif); good work records JPEG fmt/43, gives a .jpg load name and does not convert them. READING THE CSV. Filter on master\_name; names are unique. The Sorensen file names link to objects through the second tab of the accession register, where Excel turned some studio numbers into dates (4-6 shows as 6-Apr).
   - The work **differs, and the work is wrong**: Counts, sources, costs and sequence agree; memo's 2.6 TB should be 2.47, and 104 caption-only differences should be 97.

</details>

<details>
<summary>Complications built into the files</summary>

- Two copies agree and both are wrong. The storage log shows vol2 was rebuilt with bad stripes on 14 February 2021 and the offsite drives were refilled from it in March 2021. Offsite is a copy of the damage, not a second witness. A professional tests each copy against the accession manifest, not against the other copies.
- Changed checksums have three causes that look alike: the logged 2019 metadata job (size grows, 'after' md5 in the log), silent damage (same size and date, md5 matches nothing), and a 2023 crop saved over the master (new date, smaller image). Seven Sorensen files were edited and later damaged, so only the pre-edit tape version survives; its metadata can be embedded again.
- A matching checksum does not prove a good file. Three cassette sides were empty when the manifest was made (md5 d41d8cd98f00b204e9800998ecf8427e is the md5 of nothing). Four long reels stopped at the WAV 4 GB limit. Only the catalog running time, the audio format and the file size together show it.
- Two masters damaged everywhere on the three master lists survive as untouched copies in the \_working folder under other names. They are found by searching for the manifest checksum.
- The offsite drives are FAT32, which cannot hold a file over 4 GB, so every offsite video is cut off. With no tape after 2017, ARCH-NAS1 is the only place most video exists.
- The plan in Mason's email would destroy the sole good copies: offsite refresh on 2 March, tape trade-in on delivery day, storage wiped on 1 May. The claim that a new LTO drive reads LTO-6 is false for both models.
- Money does not cover everything. All storage plus all digitizing is about \$22,182. LTO-9 plus the urgent digitizing is about \$20,288. LTO-8 is ample for 3.4 TB growing under 1 TB a year, and choosing it pays for rescuing decaying originals.
- Dunraven Dam is missing from the policy's structure list. A note in the accession register says it was renamed Stonewall Dam in 1961, so its drawings are STAFF and must turn up in a Stonewall search.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Load list takes the 18 silently damaged files with a known-good tape copy from TAPE. | All 18 of these rows have source\_location TAPE, a tape path and the md5 from the accession manifest (Sorensen files: the 'before' value in the 2019 job log). Sorensen: neg\_4-5.tif, neg\_7-15.tif, neg\_7-28.tif, neg\_10-11.tif, neg\_11-25.tif, neg\_12-20.tif, neg\_15-16.tif. Board reels: owp\_2014-003\_0011\_001.wav, owp\_2014-003\_0019\_001.wav. Aerials: owp\_2015-009\_0003\_001.tif, owp\_2015-009\_0004\_001.tif, owp\_2015-009\_0014\_001.tif, owp\_2015-009\_0023\_001.tif, owp\_2015-009\_0025\_001.tif, owp\_2015-009\_0027\_001.tif, owp\_2015-009\_0028\_001.tif, owp\_2015-009\_0038\_001.tif, owp\_2015-009\_0040\_001.tif. |
| c2 | 7 | Files with no manifest and conflicting copies are decided on evidence, both ways, and flagged as unproven. | Six 2010 drawings come from TAPE: owp\_2010-006\_0020\_001.tif, owp\_2010-006\_0021\_002.tif, owp\_2010-006\_0023\_002.tif, owp\_2010-006\_0034\_001.tif, owp\_2010-006\_0038\_001.tif, owp\_2010-006\_0051\_001.tif. Two 2009 photographs come from NAS: owp\_2009-002\_0012\_001.tif, owp\_2009-002\_0022\_001.tif. The note or memo says no original checksum exists for 2009-002 and 2010-006, so these rest on evidence (vol2 was rebuilt in February 2021 with 41 bad stripes and offsite was copied from it afterwards; the two photographs were on vol1 and their tape reads needed many retries), or asks for them to be opened and checked by eye. certified may be Y or N. |
| c3 | 9 | Finds the seven masters that match their checksums yet are empty or cut short. | Not certified and explained: three empty files (0 bytes), owp\_2016-005\_0010\_002.wav, owp\_2016-005\_0015\_002.wav, owp\_2016-005\_0017\_002.wav; and four board recordings cut off near 4 GB, owp\_2014-003\_0004\_001.wav, owp\_2014-003\_0008\_001.wav, owp\_2014-003\_0017\_001.wav, owp\_2014-003\_0020\_001.wav. The four are each 4,294,966,272 bytes, which holds about 2 h 04 min at 96 kHz/24-bit stereo, while the catalog gives 2:12:05, 2:31:40, 2:47:22 and 2:19:51 (in that order). A reason such as the 4 GB WAV limit or size against running time is given. The empty files are not loaded as masters. |
| c4 | 7 | Rescues the seven masters whose good copy sits outside the obvious place. | All seven rows carry the accession-manifest md5 and the path of a copy that has it. Two from NAS /vol1/\_working/2020/: owp\_2018-002\_0041\_002.tif, owp\_2019-003\_0012\_001.tif. Three from OFFSITE, because the NAS file was cropped and saved over on 2023-06-14: owp\_2019-003\_0010\_001.tif, owp\_2019-003\_0024\_001.tif, owp\_2019-003\_0033\_001.tif. Two from TAPE or OFFSITE, same cause: owp\_2013-011\_0048\_001.tif, owp\_2013-011\_0052\_001.tif. |
| c5 | 5 | Separates the planned 2019 metadata edits and bad tape reads from real damage to the NAS. | The 97 Sorensen and Halvorsen files whose NAS md5 equals the 'after' value in the 2019 job log load from NAS with certified Y, and are not counted as damaged. Four files that went bad only on tape also load from NAS: owp\_2015-009\_0007\_001.tif, owp\_2015-009\_0032\_001.tif, owp\_2017-001\_0011\_001.pdf, owp\_2017-001\_0016\_001.pdf. |
| c6 | 7 | Memo states exactly which masters have no good copy and which are gone for good. | 17 files (15 to 25 accepted if the extra ones are the eight unproven files in c2): the seven in c3 plus ten damaged in every copy: owp\_2018-002\_0021\_001.tif, owp\_2018-002\_0026\_001.tif, owp\_2018-002\_0047\_002.tif, owp\_2018-007\_0014\_001.mov, owp\_2019-003\_0008\_001.tif, owp\_2019-003\_0015\_001.tif, owp\_2019-003\_0026\_001.tif, owp\_2019-003\_0027\_001.tif, owp\_2015-009\_0010\_001.tif, owp\_2015-009\_0033\_001.tif. All are certified N, or NONE. It says two cannot be captured again: owp\_2019-003\_0027\_001.tif (negative discarded 2022) and owp\_2015-009\_0033\_001.tif (frame returned, lender's set discarded). Damaged files for these are kept as best surviving copies, not thrown away. |
| c7 | 7 | Shows how many good masters exist in one place only, and copies them before anything else moves. | States that about 106 good masters, about 2.5 TB, exist only on ARCH-NAS1, mainly 39 videotape files (23 good U-matic and 16 Betacam SP). Explains that all 42 video files over 4 GB on the offsite drives are cut off at 4,294,967,295 bytes, the FAT32 limit, so they are not copies. Sends these files in February or early March to the two boxed 8 TB USB drives, formatted other than FAT32, or an equal separate device. Counts within 10 percent accepted. |
| c8 | 9 | Memo stops all three planned steps that would destroy the only good copies, each with a condition for release. | (1) The 2 March erase and refill of OFF-1 and OFF-2 is cancelled or held: they hold the only good copy of three files. (2) The LTO-6 drive TL-2 and the two cartridges are not surrendered on delivery day and the \$900 credit is not counted: tape holds the only good copy of 24 files. (3) ARCH-NAS1 is not released for wiping until the load is checked by md5. Each has an owner and a date or condition. |
| c9 | 7 | Corrects the belief that a new LTO drive can read the LTO-6 cartridges. | States that neither quoted drive can read LTO-6: LTO-8 reads only LTO-7 and LTO-8, LTO-9 reads only LTO-8 and LTO-9. So the tape files must be read on the old drive TL-2, before it goes. This fact appears in the memo as a reason for keeping TL-2. |
| c10 | 7 | The order gives three copies, one offline and one in a different disaster region, within \$20,000 in total. | Orders HX-16 \$7,940, LTO-8 drive \$4,480, one or more LTO-8 cartridges at \$72, hosted copy for 3 years at the 5 TB minimum \$2,100 and installation \$1,250, about \$15,842 to \$15,914 (\$620 more with TL-2 support). Chooses Columbus and says why: Cheyenne is about 45 miles away, and Loveland is 14 miles, so they share regional hazards. With digitizing, the total is correct and at or under \$20,000. Loaded masters are about 3.4 TB. |
| c11 | 7 | Digitizing money goes to what is decaying or has no content at all, and stable originals wait. | Sends this year: three decaying newsletter negatives (0008, 0015, 0026) \$555; one aerial frame (0010) \$440; U-matic tape 0014 with baking \$1,340; three cassette sides \$855. Total \$3,190. Waits: four board reels \$2,520, since the tape is sound and full-length MP3 copies exist; three Mylar drawings \$630, since they are stable and the Map Room scanner can do them in house. The reasons are given. One reel may be added if it fits. |
| c12 | 5 | Access codes follow the register terms and policy, including renamed Dunraven Dam. | At object level: 62 STAFF, 21 CLOSED, 485 OPEN, plus the nine uncatalogued files on HOLD. In the load list by file: 100 STAFF, 38 CLOSED, 518 OPEN, 9 HOLD. Key checks: all 18 Dunraven Dam drawings (25 files) are STAFF because it is now Stonewall Dam, in service; board recordings 0011, 0014, 0017, 0021 are CLOSED; interviews 0003, 0004, 0007, 0008, 0018, 0019, 0020, 0022, 0026 are OPEN and the other 17 CLOSED; all of 2022-006 is OPEN. |
| c13 | 5 | Catalog dates are turned into correct EDTF, the ISO 8601-2 date notation. | These ten are right: OWP-2009-002-0001 1951-06-04; 2009-002-0004 (circa 1950) 1950\~; 2009-002-0014 (Fall 1950) 1950-23; 2009-002-0020 (1940s) 194X; 2009-002-0040 1948/1950; 2009-002-0046 1949?; 2010-006-0015 (1950 or 1951) [1950,1951]; 2010-006-0052 (1948-49) 1948/1949; 2012-004-0016 (between 1929 and 1931) [1929..1931]; 2009-002-0018 (before 1951) [..1950]. Undated is empty. Accept [..1951], ../1950 or /1950 for 'before', and 1929/1931 for 'between'. |
| c14 | 8 | Database answers real reference questions and shows every copy and event for a file. | Opens in DB Browser. (a) Creator 'Engineering Department' in one spelling returns 122 objects. (b) A structure search for Stonewall Dam returns the 18 Dunraven drawings as well as the 14 Stonewall drawings and film OWP-2016-009-0004. (c) A year span works from stored start and end years, or an equal method. (d) Any master joins to all its copies in the three inventories and to dated events. (e) IDs are unique: the second 2019-003-0017 is 0018. 14 not-yet-digitized and 3 withdrawn records are present, and names such as Peña and Muñoz are repaired. |

Fatal mistakes:

- The load list takes the masters wholesale from ARCH-NAS1 (or by two-out-of-three agreement), so damaged files go into the repository certified as good.
- The memo approves surrendering the LTO-6 drive and cartridges, or erasing the offsite drives, before the files that survive only there have been copied and checked.
- The database does not open, or the load list lacks source paths and checksums for most files, so IT could not run it.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
