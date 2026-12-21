# Build one patient index from three collections

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Health Information Technologists and Medical Registrars](../README.md) › demanding assignment for O\*NET task 22903

> **O\*NET task:** Plan, develop, maintain, or operate a variety of health record indexes or storage and retrieval systems to collect, classify, store, or analyze information.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Merge three closed practices’ patient lists into one index, use it to answer 12 record requests, and plan a January shredding run. |
|:---|:---|
| Employer (invented) | Iron Avenue Medical Records Custodians, LLC, Salina, KS |
| To hand over | Excel workbook with six tabs and a Word memo of up to two pages |
| Time a person needs from scratch | **38 hours** (three estimates: 38, 38, 42) |
| Left for a person after the AI | **20 minutes**, so 99.1% of a person's time is saved (three judges: 17 minutes, 20 minutes, 25 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order WO-1187**
>
> | | |
> |---|---|
> | Opened | Mon 12/14/2026, 8:10 AM |
> | Requested by | Pamela Harper, Iron Avenue Medical Records Custodians, LLC, Salina |
> | Queue | Records index |
> | Needed by | Mon 12/21/2026 |
> | Subject | One person index for Gray, Stone and Crossroads, plus January shred list |
>
> We still look people up in three separate lists. I want one index covering Gray Family Medicine, Stone Pediatrics and Crossroads Occupational Health, so Cheyenne can start from a name, a birth date or an old chart number and find everything we hold on that person.
>
> Build it to Donna's standard, IX-02. John pulled the three patient lists last week. The box inventory is from intake in 2022, and Larry's move log covers everything since.
>
> Use the new index for two jobs that are waiting:
>
> 1. **Open requests.** There are 12 on Cheyenne's printout. For each one, list exactly what to pull and where it is today, and say whether it can go out as it stands. If it can't, say why.
> 2. **January shred.** The truck is here Wednesday, January 6, 2027. Another practice's boxes arrive the next day and I need 70 shelf positions opened up. Larry can pull and re-box at most 40 kept folders that morning. Kept folders go into new cartons, and each new carton takes up a position, so count it against the total. Tell me which boxes to empty, which folders in them get shredded and which are kept. Work out what is eligible as of January 6.
>
> **Hand over**
>
> - `person_index.xlsx`: one Excel workbook with the six tabs listed in IX-02 (Persons, Crosswalk, Locator, Requests, Review, Shred plan).
> - `memo.docx`: a Word memo to me, two pages at most. Tell me what we are shredding and on what basis, how many positions we get, and anything you need me to decide or sign. I will approve the shred from this memo, so it has to stand on its own.
>
> Everything you need is in the `inputs` folder. Shredding can't be undone, so if you are unsure about a folder, tell me.
>
> Pamela Harper

Files that came with it ([all of them as text](inputs-as-text.md)):

- [IX-02\_person\_index\_standard.docx](inputs/IX-02_person_index_standard.docx) · Word document, 37 KB
- [box\_inventory\_intake\_2022.xlsx](inputs/box_inventory_intake_2022.xlsx) · Excel workbook, 172 KB
- [crossroads\_occ\_files.csv](inputs/crossroads_occ_files.csv) · CSV table, 51 KB
- [custody\_agreements.pdf](inputs/custody_agreements.pdf) · PDF, 8 KB
- [export\_notes.txt](inputs/export_notes.txt) · text, 2 KB
- [gray\_fm\_patient\_master.csv](inputs/gray_fm_patient_master.csv) · CSV table, 124 KB
- [move\_log\_2022-2026.xlsx](inputs/move_log_2022-2026.xlsx) · Excel workbook, 11 KB
- [open\_requests\_2026-12-11.pdf](inputs/open_requests_2026-12-11.pdf) · PDF, 6 KB
- [preservation\_letter\_lockhart.eml](inputs/preservation_letter_lockhart.eml) · email, 1 KB
- [stone\_peds\_accounts.xlsx](inputs/stone_peds_accounts.xlsx) · Excel workbook, 32 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [memo.docx](output/memo.docx) · Word document, 39 KB
- [person\_index.xlsx](output/person_index.xlsx) · Excel workbook, 470 KB

memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Pamela,
>
> The person index and the approval memo are done. **The January 6 shred opens 62 shelf positions, not 70.** It empties 65 boxes and shreds 831 folders. Larry re-boxes 38 kept folders into 3 new cartons. Within his 40-folder limit, 62 is the most I could get without breaking a retention rule or moving the Pfannenstiel originals.
>
> **Closing the gap of 8:** the move log shows 52 positions vacated since 2022 with nothing logged back into them. Have Larry walk them before the holidays; eight usable ones cover it. The memo gives two other options.
>
> **What needs you**
> - **Sign the memo** to approve the shred. Nothing should be shredded before that.
> - **Crossroads surveillance boxes (C001–C021) stay.** Many files look expired at ten years, but OSHA requires at least 30. I wrote the federal rules from working knowledge and couldn't look them up here, so please have your attorney confirm them, including the shorter driver-record rules behind the 68 Crossroads files being shredded.
> - **One folder I'm unsure of is G40155, William Giersch.** He may be the same man as Bill Giersch, whose chart runs to 2019. It is marked keep.
> - **Open requests:** 8 can go and 4 can't (Maus, Garcia, Kossler, Amundsen). Maus is urgent: the reply is due December 23, and a Hays law firm has had volume 2 since October 2024.
>
> **The index** covers 1,229 people, 2,168 folders and 393 EHR files. Sixteen possible matches or mix-ups are on the Review tab.
>
> **Choices I made**
> - Folders wanted for open requests are on hold, even if their period has ended.
> - I left the three boxes holding Pfannenstiel originals where they are, because Mr. Lockhart's letter says originals should stay put. That costs one position.
> - The current name follows IX-02 (most recent entry), so a few show Gray's typing slips, such as LWEIS for Lewis. The correct spelling is under other names.
> - I added a few gray-headed columns to the right of Donna's, such as other birth dates and where a folder went.
> - The memo is dated December 14, the day the work order opened.
>
> Files are in output:
> - person_index.xlsx
> - memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **17 minutes**. The index, request answers and shred list are sound; I found no folder being shredded before its time. But shredding is permanent, and the approval memo omits six folders that could still settle doubtful identities.
  - Add to the memo and shred plan that six Gray folders (G40106, G40565, G40566, G40686, G40687, G40741) must be opened for identity details before shredding, or held back. (12 minutes)
  - Correct the memo's lawyer option: ask to move only folder G40536, because moving three breaks Larry's 40-folder limit and gains nothing extra. (5 minutes)
- **20 minutes** (counts). My checks found no folder marked for shredding too early, and the request answers are clear. But shredding is permanent, and the approval memo omits a warning about six useful folders and offers one option that breaks a limit.
  - Warn Pamela in the memo and shred plan that six Gray folders due for shredding could settle four doubtful identities, and have them checked first or held back. (15 minutes)
  - Correct the memo's lawyer option: ask to move only folder G40536, because moving all three would push Larry to 41 folders, over his limit of 40. (5 minutes)
- **25 minutes**. The index, request answers and shred list are sound, and every folder marked for shredding is past its keeping period. But shredding is permanent, and the approval memo omits one warning and offers one option that breaks Larry's limit.
  - Tell Pamela in the memo that six Gray folders due for shredding could settle four doubtful identity matches, and have them checked or held before January 6. (15 minutes)
  - Correct the memo's lawyer option: ask to move only folder G40536, because moving all three would put Larry at 41 folders, over his limit of 40. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The Review tab says four doubtful identity matches could be settled by looking inside six Gray folders, yet all six are set to be shredded January 6 with no warning. Pamela should be told to have them checked first or held. *(reasoning or advice)*

Slips that would do no harm:

1. The memo suggests asking the lawyer to let three original folders be moved to gain one shelf position. Added to this plan, they break Larry's 40-folder limit (41). Moving just one, G40536, gains the same position within the limit. *(reasoning or advice)*

The verdict: The index, retention dates, request answers and shred list hold up, and the memo is honest that only 62 of 70 positions open. Its main fault is sending six folders to the shredder that it says could settle open identity questions, without warning Pamela.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It works out retention per person across old numbers and former names, catches the OSHA and lawyer holds, and says plainly that only 62 positions open. | It decides retention person by person across all charts, protecting OSHA files, litigation originals and returning patients' old folders from an irreversible shred. | It works out retention per person across charts, names and numbers, so it catches folders that look expired but must be kept. |
| What holds it back | Six Gray folders that could settle four doubtful identity matches are marked for shredding, and neither the memo nor the Review tab warns Pamela. | Six Gray folders that could settle four doubtful identity matches are set for shredding, and Pamela is not told to check them first. | It schedules six Gray folders for shredding that its own Review tab says could settle doubtful identity matches, without warning Pamela. |
| Why this grade | Pamela can approve the shred and answer the requests from this. It avoids traps many professionals would miss. The six unflagged folders are past their retention period, so the harm is lost evidence, not a wrongful shredding. | It honestly reports 62 positions rather than 70, catches nearly every trap in the records, and gives a signable memo. The unflagged six folders are legally eligible for shredding, so that gap is real but limited. | It catches traps most would miss, admits only 62 positions are possible and offers ways to find the rest. The six unflagged folders are past their retention period, so a quick look before January 6 fixes that. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read every input, then linked the 1,803 source entries pair by pair against the IX-02 section 3 tests. The links, separations, Jr/Sr pairs, twins, newborns and 22 reused numbers in the Crosswalk all held up.
- Matched all 2,168 folders and 393 EHR files to the Locator. None is missing, and chart number, volume, dates and label name and birth date all agree with the intake inventory.
- Replayed the 128 move-log lines in code. Every current box, shelf and status in the Locator matches: 6 folders out, 44 destroyed. 52 vacated positions have nothing logged back into them, as the memo says.
- Recalculated keep-until dates per person and per practice (10 years; 19th birthday for Gray, 21st for Stone). All Gray and Stone dates agree, apart from 15 items deliberately shown as on hold.
- Checked all 869 lines of the Shred plan. All 831 SHRED folders are past their period on 1/6/2027, the latest on 10/31/2026. None is a Pfannenstiel folder, an open-request folder or an OSHA file.
- Recalculated the Shred plan totals: 65 boxes, 831 shred, 38 keep, 22.8 and 5.6 inches, 3 cartons, net 62. All are correct, and the carton assignments fit within 12 inches.
- Ran an optimiser over all boxes with a 40-folder limit and the three Pfannenstiel boxes left alone. The maximum is 62, as claimed.
- Checked the memo's option of ten more boxes: 74 kept, 96 more shredded, 5 cartons, net 70. Correct.
- Checked the memo's option of moving Pfannenstiel folders out of G032 and G052. It does not work as described (see mistakes).
- Checked all 12 open requests against the index, authority on file, ages, dates and box locations. The pull lists and the ready / not ready calls are right.
- Compared the Review tab with the Shred plan. Several folders named as the evidence that would settle an identity question are marked SHRED (see mistakes).
- Looked at both memo page images. The memo is two pages, readable, and its counts match the workbook.

Inspector 2:

- Relinked all 1,803 source entries on name, birth date, last four, phone, address and parent: the submission's 1,229 persons, 20 reissued Gray numbers and 2 shared Stone twin accounts hold up. No wrong merges or missed links found.
- Checked BASIS text against the source fields for last four, phone and address: no false statements.
- Matched every folder label (2,168) and EHR file (393) to its Locator line: name, dates, volume, number and path all agree.
- Replayed all 128 move-log lines: status, box and shelf agree for every folder (2,118 in, 44 destroyed, 6 out). 52 vacated positions were never reused, as the memo says.
- Recomputed keep-until dates per person and practice (10 years, 19th and 21st birthdays, OSHA 30 and 40 years): no unexplained differences. No SHRED folder is still in its period; the latest period ended 10/31/2026.
- Ran an optimiser on boxes to empty with at most 40 kept folders, 12-inch cartons and the Pfannenstiel boxes left alone: the maximum is 62 positions, as stated. The memo's alternatives (70 with 74 kept, 63 with Lockhart's permission) also check.
- Re-added the Shred plan: 65 boxes, 869 folders, 831 shred, 38 keep, and cartons of 11.3, 11.5 and 5.6 inches all check. Formulas work and no barcode is missing.
- Checked the 12 requests against the printout and index: pull lists, locations, exclusions, ready or not-ready calls and reply dates are correct.
- Checked memo counts (246 surveillance folders past ten years, 36 of 38 kept folders, earliest OSHA date September 2031, 68 driver files with no OSHA link): all correct. The memo is two pages.
- Compared the Review tab with the Shred plan: folders named as the evidence to settle R-02, R-04, R-05 and R-14 are marked SHRED, with no warning.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. COUNTS. 1,803 source entries become 1,224 persons, counting each unresolved entry as its own person and including 10 people known only from a folder label. The crosswalk has 1,825 lines. The locator has 2,561 lines: 2,168 paper folders (2,118 in, 6 out, 44 destroyed) and 393 EHR files. 155 boxes are on the shelves today. Of the 2,118 folders in boxes, 1,145 may be shredded on January 6, 2027.
   - The work **differs, and the work is right**: Work has 1,229 persons; five nickname pairs lack the last four IX-02 requires. Other counts match.
2. HOW RETENTION WORKS. Each practice’s agreement is applied to that practice’s own records for the person. Gray: ten years from the last visit under any number, paper or electronic; if last seen under 18, also to the 19th birthday. Stone: ten years and at least the 21st birthday. Crossroads: ten years for driver and collection files (DOT, DS); surveillance files are kept for employment plus 30 years. No employment end dates are in the files and the clinic opened in 2001, so none can go before 2031 at the earliest. Lead files have their own standard (40 years, or employment plus 20, whichever is longer), and the result is the same.
   - The work **agrees**
3. REISSUED NUMBERS. G40184 (no. 100101) HOSKINS, VERA M, not ENGDAHL, CURTIS W; known only from the folder. G40273 (no. 100320) TILLBERG, RAYMOND E, not CORDELL, TRICIA L; same person as GFM 104092. G40259 (no. 101139) SCHRAG, WAYNE E, not LOPEZ, JULIE N; same person as GFM 102871. G40230 (no. 101252) PEREZ, RHONDA A, not HERTEL, GARRETT A; same person as GFM 103765. G40240 (no. 100203) QUIRING, CLIFFORD A, not BIEBERLE, SIERRA M; same person as GFM 103040. G40115 (no. 100191) BLOMQUIST, DORIS A, not ALLEN, VIRGIL D; same person as GFM 103374. G40250 (no. 100892) ROBINSON, SCOTT R, not THOMPSON, VERNON B; same person as GFM 103509. G40271 (no. 101008) THOMAS, DARLENE R, not MOORE, KIMBERLY; same person as GFM 103530. G40208 (no. 100322) MCDANIEL, WALTER M, not AHLSTROM, RANDALL N; same person as GFM 103269. G40197 (no. 101212) KOEHN, WILMA B, not SIEMENS, BRAYDEN J; same person as COH OH-10273. G40229 (no. 100466) PEREZ, LOIS E, not GONZALEZ, OLIVIA K; same person as COH OH-10358. G40124 (no. 100034) CHAVEZ, NORMA C, not KEJR, WILMA K; known only from the folder. G40132 (no. 100696) COOPER, RONALD E, not ANDERSON, RANDALL K; known only from the folder. G40220 (no. 100726) OLSON, GILBERT J, not THOMAS, GRACE; known only from the folder. G40261 (no. 100888) SIEMENS, PATRICIA W, not KASPER, NORMAN T; known only from the folder. G40312 (no. 101002) ZERGER, JENNIFER J, not SIEMENS, SUSAN T; known only from the folder. G40302 (no. 100449) WINDHOLZ, RONALD J, not LE, RITA C; known only from the folder. G40133 (no. 100902) COOPER, SHEILA R, not GOERING, GLENN G; known only from the folder. G40168 (no. 100698) HEDBERG, NORMAN J, not GIBSON, JOSEPH L; known only from the folder. G40245 (no. 101283) RIFFEL, WILMA A, not RAMIREZ, LEVI D; known only from the folder.
   - The work **agrees**
4. REQUESTS. RR-3368 Maus: G40971 (GW03 D-03-4-1), G40973 (GW03 D-03-4-1), G40974 (GW03 D-03-4-1), E9014. G40972 is out to Bieker & Rowe since 10/8/2024 and overdue. Ready in part; recall the missing volume. RR-3370 Garcia: not ready, nothing to send. Candidates are Maria L. (102468) and Maria T. (103059, OH-11065). RR-3371 Engdahl: G40936 (GW01 D-03-3-1), E9003. Ready. Leave out G40184. RR-3373 Brungardt Sr.: G40941 (G064 D-04-1-1), G40942 (G064 D-04-1-1), G40943 (G064 D-04-1-1), G40944 (G064 D-04-1-1), E9005. Ready. RR-3374 Kossler: not ready as written. At most C78542 (C015 B-03-2-2), the Foundry’s own file; holding that too until he authorizes it is acceptable. Never C78620 (Saline Aggregates), G41030 to G41032 or E9038. RR-3376 Montoya: G40691 (G044 A-05-2-2) and G41391 (GW06 D-03-5-2). Ready. RR-3377 Olmsted: G40112 (G001 A-01-1-1), G41286 (GW04 D-03-4-2), C78332 (C002 B-02-1-1), E9182. Ready. RR-3379 Amundsen: items would be S61503 (S020 B-01-3-1), S61504 (S020 B-01-3-1), E9392. Not ready until Tyler signs. RR-3380 Wasinger: C78392 (C006 B-02-3-1), filed as Gene Wasinger. Gray folder G40291 was destroyed 3/19/2025, certificate SS-25-0319; tell him so. Ready for what remains. RR-3382 Jaden Lindholm: S61477 (S019 B-01-2-2), E9379. Ready, since he is 17 and his mother can sign. Leave out S61478 and E9378 (Jayden). RR-3383 Tillberg: G40273 (G012 A-02-1-2), G40900 (G060 A-06-5-2). Ready. RR-3385 Pfannenstiel: Kristin G40805 (G052 D-05-1-2), G40806 (G052 D-05-1-2); Hadley G40536 (G032 D-01-3-1), S61372 (S012 A-12-4-1). Ready as copies; originals stay.
   - The work **agrees**
5. SHRED PLAN. 43 boxes are fully eligible: G015, G016, G018, G020, G021, G022, G023, G024, G026, G027, G029, G031, G034, G036, G037, G038, G039, G040, G041, G042, G043, G046, G047, G048, G050, G051, G053, G054, G055, G056, G057, G061, G062, G105, S001, S002, S004, S005, S006, C022, C023, C024, C025. With up to 40 kept folders, the best result is 67 boxes emptied, 39 folders kept, 4 new cartons (2 Gray, 1 Stone, 1 Crossroads), net 63. One best set adds these 24 boxes; the folders kept from each are: G001: G40112 BERGSTROM, KELSEY A (10 yr to 2028-11-06), G40115 BLOMQUIST, DORIS A (10 yr to 2029-08-16); G006: G40183 HOFMEISTER, DENISE L (10 yr to 2028-06-12), G40188 JENKINS, CHRISTOPHER E (10 yr to 2029-05-27); G007: G40198 KRUCKENBERG, JOLENE M (10 yr to 2028-01-31), G40200 LEWIS, CHAD N (10 yr to 2029-03-11); G009: G40230 PEREZ, RHONDA A (10 yr to 2028-08-03); G014: G40300 WHITE, RODNEY J (10 yr to 2029-04-22), G40303 WINKELMAN, ROCHELLE J (10 yr to 2028-12-17); G017: G40334 BRUNGARDT, HAROLD D (10 yr to 2028-02-13), G40335 BRUNGARDT, HAROLD D JR (10 yr to 2028-02-13); G025: G40448 RAMIREZ, PEYTON B (10 yr to 2029-07-17); G028: G40481 TUCKER, BABY GIRL (10 yr to 2029-09-27); G030: G40508 BAIER, BABY BOY (19th birthday to 2028-07-11); G032: G40536 DREILING, BABY GIRL (19th birthday to 2028-03-14); G033: G40542 ELILS, DARLENE A (10 yr to 2029-08-12); G035: G40572 GREEN, BABY GIRL (10 yr to 2027-08-21), G40581 HENRY, BABY GIRL (19th birthday to 2029-07-18); G044: G40690 REYES MONTOYA, ANA L (10 yr to 2028-06-19), G40691 REYES MONTOYA, ANA L (10 yr to 2028-06-19); G045: G40708 SCHROEDER, BABY BOY A (19th birthday to 2029-09-28), G40709 SCHROEDER, BABY BOY B (19th birthday to 2029-09-28), G40711 SIEMENS, BABY GIRL (19th birthday to 2030-11-11); G049: G40760 WEDEL, BABY GIRL A (19th birthday to 2030-05-17), G40761 WEDEL, BABY GIRL B (19th birthday to 2030-05-17); G052: G40805 DREILING, KRISTIN M (legal hold), G40806 DREILING, KRISTIN M (legal hold); G058: G40873 RICHMEIER, BABY GIRL (19th birthday to 2033-01-12); G059: G40889 STONE-HALE, BABY BOY (19th birthday to 2031-09-06); G060: G40900 TILLBERG, RAYMOND E (open request), G40902 TRAN, ISAAC D (19th birthday to 2027-08-30); S003: S61415 HOLMGREN, BLAKE A (21st birthday to 2030-07-12); S008: S61316 WARD, JACOB (21st birthday to 2027-11-26); S011: S61361 WILSON, BAILEY C (21st birthday to 2027-03-18), S61366 URBAN, ISAAC R (21st birthday to 2032-08-12), S61369 MURPHY, NOLAN D (21st birthday to 2029-12-28); S013: S61390 VOGTS, DYLAN A (21st birthday to 2031-08-26), S61393 HERRMAN, BRYCE K (21st birthday to 2034-07-13); C026: C78733 HOOVER, JASON (10 yr to 2030-07-06). Other sets of 24 can also reach 63, so judge by the total, the folder count and whether kept folders are right. To reach 70 net, Larry would have to handle 66 kept folders.
   - The work **differs, and the work is right**: Work gets 62, the maximum if Pfannenstiel originals stay put as the lawyer's letter asks; 63 requires moving them.
6. READING A WRONG TOTAL. Net 75: the OSHA rule was missed. Net 74: folders were judged by chart number and duplicates were not joined. Net 86: both mistakes. Net near 110: paper dates were used and electronic visits ignored. Net 65: the preservation letter and open requests were ignored.
   - The work **does not give this**: A guide to diagnosing wrong totals; the work's 62 matches none of them.
7. ACCEPTABLE ALTERNATIVES. Shredding the Tillberg and Brungardt Sr. folders after confirmed delivery of their copies gives a net of 64. A worker who keeps all Crossroads files, drivers included, and explains why gets a net of 59: give full marks on c8 and half on c11. Any numbering of persons is fine. Barcodes starting with E are electronic files and free no space. Schroeder Baby Boy A and B are not unresolved: Stone’s comments show A is Noah (2441-03) and B is Nolan (2441-02).
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Gray’s office reissued 20 chart numbers. Nothing says so. It shows only when inventory label names and birth dates are compared with the patient list. The old folder belongs to the earlier patient. Ten of those patients have another file number elsewhere.
- Six women have a maiden-name Gray chart with no SSN and a married-name Gray chart with a new phone. A Crossroads file in the maiden name carries both the old phone and the SSN digits, which joins them. Missing this shreds a live patient’s first volume.
- The Crossroads agreement says ten years, but clause 4(c) defers to longer legal periods. The worker must know the OSHA 30-year rule and tie it to the PROGRAM codes. Following it costs 12 positions and makes the 70 target unreachable.
- Gray’s paper stops on June 30, 2014, so folder dates look old. The last visit is in the electronic chart, sometimes under a different chart number.
- The preservation letter uses a married name. The mother’s chart is under Dreiling and the child’s newborn chart under ‘Baby Girl Dreiling’. The mother’s folders are otherwise past retention.
- Stone’s SSN column belongs to the guarantor, and twins share surname, birth date, address and phone, so automatic matching merges them. Two accounts also hold both twins’ folders.
- The space target, the 40-folder limit and the retention rules do not all fit. The best plan empties the boxes with fewest kept folders and reports the shortfall.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Old folders under reissued Gray chart numbers belong to the person on the label, not the number’s current holder. | Filter Locator for the 20 barcodes listed under REISSUED NUMBERS in the answers. At least 18 carry the label person’s PERSON\_NO, different from the current holder’s. Of the 10 whose owner has another file number, at least 8 share that number’s PERSON\_NO. (Three of the 20 are in boxes shredded in 2025 and still need the right person.) |
| c2 | 7 | Women whose maiden and married Gray charts connect only through a Crossroads file are linked as one person. | At least 5 of these 6 trios share one PERSON\_NO: 100735/OH-10153/103823 (Bergstrom-Olmsted); 100385/OH-10180/103972; 101228/OH-10145/104207; 101045/OH-10242/103980; 100434/OH-10227/103744; 100410/OH-10200/104175. |
| c3 | 6 | Different people who look alike are kept apart. | All but at most one of these pairs have different PERSON\_NOs: Maria Garcia 102468 / 103059; Jennifer Johnson 101409 / OH-10939; Jayden 105123 / Jaden Lindholm 105132; Harold Brungardt 100136 / 103964; Kenneth Legleiter 100707 / 102159; Robert Gibson 100446 / 100638; Robert Adams 102987 / 104063; Wilma Schmidt 102577 / 103821; Rebecca Wright 101119 / OH-10739; Jodi Pham 103659 / OH-10950. |
| c4 | 4 | Ordinary duplicates with a nickname, new surname or keying slip are linked. | At least 9 of these 10 share a PERSON\_NO: 100860/101871; 100418/100762; 104895/105080; 101801/102936; 101541/103598; 100907/102724; 103813/104381; 102430/104624; 100452/103964; 103847/SP 2377-01. Total persons falls between 1,210 and 1,238 (expected 1,224). |
| c5 | 4 | The two Stone accounts holding both twins’ folders are split between the twins. | Account 2316-02: S61477 goes to Jaden Lindholm (same person as GFM 105132) and S61478 to Jayden (GFM 105123). Account 2019-02: S61438 goes to Madelyn Regier (same person as GFM 105117), not Madison. Crosswalk shows two people for each account. |
| c6 | 6 | Entries that cannot be settled from the files are left unmerged and listed on Review. | At least 5 of these 6 are on Review and not linked: K. Holmquist 105103 (twin Kaylee or Kayla); Wedel Baby Girl A/B 104342, 104350 (Brielle or Brooklyn); Leroy Stucky OH-10628 (father or son); Engelbrecht 102005 / Colby OH-11301; Delgado 102236 / Whitten OH-11317; Rumsey 101978 / Holloway OH-11282. Each says what would settle it. |
| c7 | 7 | Locator shows where each folder is today, after the whole move log. | At least 9 of 10: G40936 GW01 D-03-3-1; G41391 GW06 D-03-5-2; G41286 GW04 D-03-4-2; G40972 out (Bieker & Rowe, 10/8/2024); G40291 destroyed 3/19/2025; G40621 G081 D-01-4-1; G40941 G064 D-04-1-1; S61482 S016 B-01-1-1; C78394 C019 B-03-4-2; C78635 out, original transferred. |
| c8 | 12 | Crossroads OSHA surveillance files (programs RC, SI, PB, HC) are kept although the contract says ten years. | No folder from boxes C001 to C021 is on the shred list, and the memo or Locator gives the reason: federal OSHA rules (29 CFR 1910.1020) require employee medical records to be kept for employment plus 30 years, which overrides the ten-year contract term. Naming the rule in words without the citation is enough. |
| c9 | 8 | Retention runs from the person’s last visit across all that practice’s numbers and the electronic chart. | None of these is marked for shredding: G40126, G40130, G40147, G40155, G40170, G40183, G40198, G40257, G40303, G40334, G40335, G40115, G40230, C78733. Folders from the ‘active at EHR conversion’ boxes also use the electronic chart’s last date (example: G40936 is kept until 3/12/2029). |
| c10 | 7 | Expired folders under the attorney’s letter or an open request are not destroyed. | Kristin Dreiling’s G40805 and G40806 (box G052) are kept under the Pfannenstiel letter. Tillberg G40273, G40900 and Brungardt Sr. G40941 to G40944 are kept because their requests are still open, or are shredded only on a stated condition that the copies have gone out first. |
| c11 | 9 | The shred plan opens close to the most positions possible within 40 kept folders. | Net 61 to 64 positions, with no more than 40 folders re-boxed, new cartons subtracted and collections not mixed. Best answer: 67 boxes emptied, 39 folders kept, 4 new cartons, net 63. It includes at least 40 of the 43 fully eligible boxes listed in the answers. |
| c12 | 5 | The memo says plainly that 70 positions cannot be reached and offers a workable way forward. | States the shortfall (about 7) and gives at least one measured option, such as letting Larry handle about 66 kept folders, which reaches 70, or delaying part of the delivery. Does not suggest shredding protected folders. |
| c13 | 9 | The items to pull are exactly right for the 12 requests. | At least 10 of 12 match REQUESTS in the answers: nothing missing, nobody else’s folder included. EHR files count as items. Key checks: RR-3371 leaves out G40184 (Vera Hoskins); RR-3373 leaves out the son’s G40334, G40335, G41303 and E9199; RR-3376 leaves out G40690 and E9287. |
| c14 | 7 | The three requests that cannot go out as written are stopped for the right reason. | RR-3370: two Maria Garcias share the birth date, so ask for another identifier. RR-3374: the employer cannot have the family chart or the other employer’s file without Mr. Kossler’s authorization; at most the Foundry’s own file C78542. RR-3379: Tyler is 20, so he must sign himself, not his mother. |

Fatal mistakes:

- The shred list includes Crossroads OSHA surveillance files (boxes C001 to C021) or Kristin Dreiling’s folders G40805 and G40806, which are under a legal preservation letter.
- The shred list relies on the dates on paper folders alone and so destroys charts of Gray patients seen electronically after January 6, 2017.
- There is no usable index: source chart numbers cannot be traced to a person.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
