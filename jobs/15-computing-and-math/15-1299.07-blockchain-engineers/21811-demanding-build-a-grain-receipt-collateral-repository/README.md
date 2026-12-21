# Build a grain receipt collateral repository

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Blockchain Engineers](../README.md) › demanding assignment for O\*NET task 21811

> **O\*NET task:** Design and implement data repositories to integrate data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a database combining two ledgers, elevator, licence and bank records, then report and reconcile a bank's collateral at two month-ends. |
|:---|:---|
| Employer (invented) | West Bottoms Grain Registry, Inc., Kansas City, MO |
| To hand over | SQLite database, Python build program, Excel workbook and Word memorandum |
| Time a person needs from scratch | **50 hours** (three estimates: 50, 50, 52) |
| Left for a person after the AI | **2 hours 5 minutes**, so 95.8% of a person's time is saved (three judges: 2 hours, 2 hours 5 minutes, 2 hours 10 minutes) |
| Mistakes that matter | **4**, and 1 harmless slip |
| The AI worked for | 31 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Elizabeth Woods, Senior Vice President, Agricultural Collateral, Verdigris Plains Bank, N.A.  
> **To:** Tunde Ferguson, Blockchain Engineering, West Bottoms Grain Registry, Inc. <t.ferguson@westbottomsregistry.com>  
> **Cc:** Jacqueline Hill, Collateral Analyst, Verdigris Plains Bank, N.A.  
> **Date:** August 12, 2026  
> **Subject:** Collateral data repository under Agreement RS-2026-009
>
> Dear Mr. Ferguson:
>
> Verdigris Plains Bank lends against grain warehouse receipts held on your networks. At present we keep our position by hand from your message feed. Ahead of our examination in September, we ask that the Registry build a single repository which brings together the ledger events from WBR-1 and WBR-2, the elevators' stock records, warehouse licence standing, and our own pledged receipts ledger, which is enclosed with the other files.
>
> From the repository we must be able to obtain our position under the Agreement for any Measurement Date we name, as a statement for that date would have shown it. Each figure must be traceable to the ledger event behind it. Our examiners will wish to see the complete history of every receipt, including each prior holder.
>
> Kindly deliver the following:
>
> 1. The repository, as one SQLite database file (.db), with a documented query that takes a Measurement Date and returns the position.
> 2. The program that builds it, in Python, with brief running instructions. Your staff will run it each month as new extracts and our new ledger arrive. Statements already made must remain reproducible.
> 3. A workbook (.xlsx) giving, for June 30 and July 31, 2026:
>    - eligible bushels and collateral value for each borrower, by grain, and whether Required Coverage was met;
>    - a reconciliation to our ledger, listing every receipt on which we differ, with the bushels, the cause, and what is to be done and by whom.
> 4. A memorandum to me (.docx, no more than five pages) setting out the positions, the reasons our ledger differs, anything else the Bank should know about the receipts it holds, and how the repository is designed, including the choices you made where sources disagree.
>
> Items 1, 3 and 4 will be placed directly in our examination file, so please prepare them for release to the Bank as they stand.
>
> We should be grateful to have everything by August 21. I will rely on the memorandum in deciding whether to call for additional collateral from any borrower, and would ask that it state plainly which borrowers were short and by how much.
>
> Yours sincerely,
>
> Elizabeth Woods  
> Senior Vice President, Agricultural Collateral  
> Verdigris Plains Bank, N.A.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [elevator\_wms\_receipts.csv](inputs/elevator_wms_receipts.csv) · CSV table, 45 KB
- [participant\_accounts.csv](inputs/participant_accounts.csv) · CSV table, 4 KB
- [registry\_engineering\_notes.docx](inputs/registry_engineering_notes.docx) · Word document, 38 KB
- [registry\_event\_interface.json](inputs/registry_event_interface.json) · JSON data, 9 KB
- [registry\_lender\_agreement\_RS-2026-009.pdf](inputs/registry_lender_agreement_RS-2026-009.pdf) · PDF, 6 KB
- [vpb\_pledged\_receipts\_ledger.xlsx](inputs/vpb_pledged_receipts_ledger.xlsx) · Excel workbook, 25 KB
- [warehouse\_licence\_standing.csv](inputs/warehouse_licence_standing.csv) · CSV table, 1 KB
- [wbr1\_block\_archive.jsonl](inputs/wbr1_block_archive.jsonl) · JSON data, 785 KB
- [wbr1\_listener\_capture.jsonl](inputs/wbr1_listener_capture.jsonl) · JSON data, 1.5 MB
- [wbr2\_getlogs\_20260810.json](inputs/wbr2_getlogs_20260810.json) · JSON data, 782 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [repository\_program/build\_repository.py](output/repository_program/build_repository.py) · Python code, 79 KB
- [repository\_program/position\_query.sql](output/repository_program/position_query.sql) · SQL code, 1 KB
- [repository\_program/README.md](output/repository_program/README.md) · text, 3 KB
- [verdigris\_collateral\_repository.db](output/verdigris_collateral_repository.db) · SQLite database, 1.6 MB
- [VPB\_Memorandum\_Collateral\_Position.docx](output/VPB_Memorandum_Collateral_Position.docx) · Word document, 43 KB
- [VPB\_Position\_and\_Ledger\_Reconciliation\_June-July\_2026.xlsx](output/VPB_Position_and_Ledger_Reconciliation_June-July_2026.xlsx) · Excel workbook, 91 KB

VPB\_Memorandum\_Collateral\_Position.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="VPB_Memorandum_Collateral_Position.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="VPB_Memorandum_Collateral_Position.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Dear Ms. Woods:
>
> The repository, the program, the workbook and the memorandum (four pages) are ready. The positions came out the same, receipt by receipt, in a second independent calculation from the raw extracts. A trial run with a made-up September extract reproduced both statements exactly.
>
> **Borrowers short of Required Coverage**
>
> | Date | Borrower | Coverage | Short by |
> |---|---|---|---|
> | July 31 | Saline County Producers | 106.90% | \$100,035.50 |
> | July 31 | Midland Divide | 113.81% | \$79,949.70 |
> | July 31 | Delaware Creek | 110.55% | \$60,023.08 |
> | July 31 | Haskett Brothers | 122.21% | \$13,978.63 |
> | June 30 | Lone Elm | 121.22% | \$40,047.19 |
> | June 30 | Twin Forks | 121.94% | \$15,034.65 |
> | June 30 | Rolling Prairie | 123.56% | \$11,945.67 |
>
> **Before you call for collateral**
> - **Republican Valley** met coverage on the July 31 statement. Its warehouse's licence suspension was posted on August 7, after the Record Cut-off. Counting it, coverage is 52.15%, short by \$298,314.16.
> - **Haskett and Midland Divide** both depend on receipt 3447-1015. Your ledger lists it under Haskett, but Midland Divide transferred it to you. Please check the loan file. If it is Haskett's, Haskett was not short and Midland Divide was short by \$138,922.95.
> - **Osage Cuestas** looks short on your July ledger but was not. It had 149.78%.
> - **Loaded-out grain:** the elevators show the grain for two receipts you hold, 3177-1034 and 3301-1013, as already loaded out.
>
> **Where this differs from what you asked**
> - **Prior holders:** every transfer is shown, but clause 6.2 does not let us name most other Participants. They appear as "Participant A", "Participant B" and so on.
> - **Other dates:** the repository gives eligible bushels for any date. Value and coverage need your price and principal for that date.
>
> **What I assumed**
> - July 3 counts as a Business Day, because the Reserve Banks open on the Friday before a Saturday holiday. If you read the Agreement otherwise, Bazaar Land & Cattle would be short at June 30.
> - The figures rest on the August 10 extracts; nothing recorded since is in them.
> - The memorandum carries the August 21 date you named.
>
> Of the 71 receipts on which we differ at July 31, 53 trace to faults in our own move to the new network. The memorandum lists what we must correct.
>
> The repository, workbook and memorandum are prepared for your examination file. The program folder is for our monthly runs and need not go in it.
>
> Files are in output/:
> - verdigris_collateral_repository.db
> - VPB_Position_and_Ledger_Reconciliation_June-July_2026.xlsx
> - VPB_Memorandum_Collateral_Position.docx
> - repository_program/build_repository.py
> - repository_program/README.md
> - repository_program/position_query.sql
>
> Yours sincerely,  
> Tunde Ferguson

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours**. The June and July figures, workbook and memo are sound enough to act on. But the program must run every month, and ordinary events such as a new loan or a promised correction stop it.
  - Make past statements use only the loans listed for their own date, so a new loan or respelled borrower name no longer stops the monthly program; test with both. (50 minutes)
  - Stop the program crashing once the promised correction to receipt 3142-1035 is recorded; keep the figure first shown, then test a run containing it. (30 minutes)
  - Make the program report an ordinary receipt listed twice in the Bank's ledger as a ledger error instead of crashing. (20 minutes)
  - Make the reconciliation say a receipt was cancelled when its grain was delivered out, instead of saying the Bank transferred it back to the borrower. (20 minutes)
- **2 hours 5 minutes** (counts). The June and July figures, memo and workbook are sound enough to act on. But the program meant to run every month stops or misreports on ordinary events, such as a new loan or delivered grain.
  - Make each past statement use only the loans listed for its own date, so a new loan or respelled borrower no longer stops the monthly program; then rerun and retest. (60 minutes)
  - Stop the program crashing once the promised correction to receipt 3142-1035 is recorded, by keeping the quantity first shown on the new network. (25 minutes)
  - Make the reconciliation say a receipt was cancelled, for instance because its grain was delivered, instead of saying the Bank returned it to the borrower. (20 minutes)
  - Make the program report an ordinary receipt listed twice in the Bank's ledger as a ledger error, instead of crashing. (20 minutes)
- **2 hours 10 minutes**. The June and July positions, memorandum and workbook are sound and usable now. The monthly program is not: ordinary events, such as a new loan or the Registry's own promised correction, stop it.
  - Change the monthly program so past statements use only the loans and borrower names listed for their own date, then rebuild the database and test with a new loan. (50 minutes)
  - Make the program accept the promised correction to receipt 3142-1035 while keeping the figure first shown, and test it, because it now crashes and produces nothing. (40 minutes)
  - Make the program report a receipt listed twice in the Bank's ledger as a ledger error, instead of crashing. (25 minutes)
  - Make the reconciliation say a receipt was cancelled when its grain was delivered out, not that the Bank returned it to the borrower. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The monthly program refuses to run once the Bank's ledger contains a new loan or a respelled borrower name. It adds that loan to the June and July statements, then stops because they changed. Past statements should use only the loans listed for their own date. *(does not work)*
2. The memo promises to correct receipt 3142-1035 on the new network. Once that correction is recorded, the monthly program crashes with a raw Python error and writes no repository. It should keep the figure first shown and carry on. *(does not work)*
3. If a receipt is cancelled because its grain was delivered out, the reconciliation says the Bank transferred it back to the borrower. That would put a false statement in the examination file. It should say the receipt was cancelled. *(does not work)*
4. If the Bank's hand-kept ledger lists an ordinary receipt twice, the program crashes with a raw Python error. It should report the double listing as a ledger error, since finding such errors is the reconciliation's purpose. *(does not work)*

Slips that would do no harm:

1. The memo and covering message give Republican Valley's shortfall, with the later licence suspension counted, as \$298,314.16. The workbook and database give \$298,314.15, which is the correct subtraction. *(fact or figure)*

The verdict: The June and July positions, named shortfalls and ledger differences are right, clearly explained, and keep other parties' names confidential. The weak part is the monthly program: ordinary events such as a new loan or a promised correction stop it, and a cancelled receipt is misdescribed.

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
| What it does best | It finds the true collateral position through conflicting sources, traces every figure to a ledger event, and says plainly who was short and why. | It states exactly which borrowers were short and by how much, with every ledger difference explained and traced to a recorded event. | It states exactly which borrowers were short and why, untangling migration errors, holds, suspended licences and late entries, with each figure traceable to a ledger event. |
| What holds it back | The monthly program stops or crashes on ordinary future events, such as a new loan or the Registry's own promised receipt correction. | The monthly program stops or crashes on ordinary future events, such as a new loan or a corrected receipt, so it needs repair soon. | The monthly program stops or crashes on ordinary future changes, such as a new loan, a corrected receipt quantity or a receipt listed twice. |
| Why this grade | The June and July figures she will act on are sound, apart from one cent, and respect the confidentiality terms. Most professionals would miss several traps here. The monthly program needs repair, but it stops rather than giving wrong positions. | The June and July positions, reconciliation and advice are sound, and rebuilding from the original files reproduced them. Most professionals would miss several traps handled here. The monthly program's faults are real but mostly halt it, leaving delivered figures intact. | The June and July positions, reconciliation and advice on collateral calls are sound and respect confidentiality, where most professionals would miss several traps. The monthly program needs repair before later runs, but it fails without altering past statements. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt both positions independently from the raw listener, archive and WBR-2 logs (own keccak, logsBloom and unit logic): every borrower, grain and receipt matches the submission at June 30 and July 31
- Compared v\_position eligible bushels with my own replay for every date from Feb 2 to Aug 9, 2026: no differences
- Checked the Record Cut-off calendar, including July 3 as a Business Day: correct
- Recomputed coverage by the Bank's ledger, Subsequent Entries, August 9 figures and stock-record doubts: they agree with the memo and workbook, apart from one cent on Republican Valley
- Compared the workbook reconciliation and receipt sheets with the repository tables: 23 and 71 differing receipts, all consistent
- Checked clause 6 confidentiality in the .db: no non-borrower Participant is named and no other borrower is identified on a receipt
- Ran build\_repository.py on the August inputs: it reproduces the delivered .db exactly
- Ran a September month with unchanged loans: works, and both earlier statements are reproduced
- Ran a September month with one new loan in the Bank's Loans sheet: the program stops and writes no repository
- Ran a September month with one receipt listed twice by the Bank: the program crashes with a Python traceback
- Ran a September month with a Bank-held receipt cancelled as delivered out: the reconciliation gives a false cause
- Ran the documented position\_query.sql in sqlite3: works
- Viewed memo pages 1 and 3 and workbook page images 1 and 6: legible, nothing overlapping

Inspector 2:

- Rebuilt the WBR-1 chain independently from the listener and block archive, with my own keccak/logsBloom check: 3 transfers restored, 2 failed, 2 dropped, as the memo says.
- Recomputed both statements from the raw extracts: bushels, Collateral Value, coverage and shortfall match for all 10 borrowers at June 30 and July 31.
- Checked the unit change (May 21, 2:12 p.m.), 60/56 lb migration error, carried-over holds, duplicates, in-transit receipts and licence cut-offs: all correctly applied.
- Rebuilt the ledger reconciliation: the same 23 receipts in June and 71 in July, with matching bushels and ledger coverage percentages.
- Recomputed Subsequent Entries and the August 9 figures: they match, except for a one-cent difference on Republican Valley in the memo and message.
- Compared every elevator stock row with the Ledger: only 3177-1034, 3301-1013 and 3118-1033 are in doubt, as reported.
- Scanned the .db for names and accounts barred by clause 6: none found. The 233 receipts are exactly those the Bank has held.
- Ran build\_repository.py on the original inputs: every table is identical to the delivered .db. The position query runs.
- Ran a made-up August month-end with the same ten loans: it passed and both earlier statements were reproduced.
- Ran the same month with one new loan in the Bank's schedule: the program STOPPED and wrote nothing.
- Ran the same month with one borrower's name respelled in the Loans sheet: the program STOPPED and wrote nothing.
- Ran a month in which the Registry corrects 3142-1035 on WBR-2: the program crashed with a TypeError.
- Ran a month in which a Bank-held receipt is cancelled as delivered out: the reconciliation gave a false explanation.
- Viewed all four memo pages and the summary and July reconciliation sheets: readable, with no overlaps.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Receipts are written licence-receipt number. Where two figures appear in brackets they are [Bank ledger / repository], in bushels.
   - The work **agrees**
2. POSITION, JUNE 30, 2026 (5:00 p.m. Central = 22:00 UTC; records to noon July 3). 159 receipts, 1,281,613.28 bu: wheat 543,737.00; corn 320,828.23; sorghum 194,946.95; soybeans 222,101.10. Value \$7,182,734.73.<br>Saline County Producers Cooperative: 134,878.30 bu (wheat 106,630.40, corn 17,287.50, soybeans 10,960.40), value \$747,659.67, required \$712,625.00, MET by \$35,034.67<br>Haskett Brothers Farms LP: 142,390.06 bu (wheat 17,517.00, corn 94,216.06, sorghum 30,657.00), value \$593,606.84, required \$523,625.00, MET by \$69,981.84<br>Twin Forks Grain Merchandising LLC: 121,973.10 bu (wheat 89,366.10, corn 4,227.00, sorghum 28,380.00), value \$599,340.35, required \$614,375.00, SHORT by \$15,034.65<br>Osage Cuestas Feeders, Inc.: 113,874.07 bu (corn 64,666.28, sorghum 11,527.39, soybeans 37,680.40), value \$688,852.88, required \$593,875.00, MET by \$94,977.88<br>Rolling Prairie Ag Partners: 134,238.90 bu (wheat 17,057.00, corn 28,134.00, sorghum 12,357.00, soybeans 76,690.90), value \$1,028,304.33, required \$1,040,250.00, SHORT by \$11,945.67<br>Delaware Creek Farms LLC: 89,061.68 bu (wheat 40,857.40, corn 9,920.39, sorghum 38,283.89), value \$402,523.93, required \$354,500.00, MET by \$48,023.93<br>Republican Valley Grain Cooperative: 139,965.29 bu (wheat 70,507.90, corn 12,540.00, sorghum 56,917.39), value \$641,277.06, required \$616,250.00, MET by \$25,027.06<br>Bazaar Land & Cattle Company: 89,381.28 bu (wheat 39,577.00, corn 32,980.00, sorghum 16,824.28), value \$408,476.29, required \$383,500.00, MET by \$24,976.29<br>Midland Divide Milling & Feed: 122,208.60 bu (wheat 21,641.20, corn 56,857.00, soybeans 43,710.40), value \$789,240.58, required \$744,250.00, MET by \$44,990.58<br>Lone Elm Growers Association: 193,642.00 bu (wheat 140,583.00, soybeans 53,059.00), value \$1,283,452.81, required \$1,323,500.00, SHORT by \$40,047.19
   - The work **agrees**
3. POSITION, JULY 31, 2026 (22:00 UTC; records to noon August 5). 179 receipts, 1,404,368.38 bu: wheat 616,542.20; corn 322,112.63; sorghum 206,915.45; soybeans 258,798.10. Value \$7,784,805.91.<br>Saline County Producers Cooperative: 113,871.80 bu (wheat 91,803.90, corn 17,287.50, soybeans 4,780.40), value \$590,839.50, required \$690,875.00, SHORT by \$100,035.50<br>Haskett Brothers Farms LP: 151,229.36 bu (wheat 20,340.40, corn 95,913.46, sorghum 34,975.50), value \$613,021.39, required \$627,000.00, SHORT by \$13,978.61<br>Twin Forks Grain Merchandising LLC: 110,899.20 bu (wheat 71,198.70, corn 4,227.00, sorghum 35,473.50), value \$517,070.33, required \$456,125.00, MET by \$60,945.33<br>Osage Cuestas Feeders, Inc.: 145,581.07 bu (wheat 28,927.00, corn 54,546.28, sorghum 11,527.39, soybeans 50,580.40), value \$906,749.37, required \$756,750.00, MET by \$149,999.37<br>Rolling Prairie Ag Partners: 171,376.30 bu (wheat 34,817.40, corn 28,134.00, sorghum 12,357.00, soybeans 96,067.90), value \$1,285,236.73, required \$1,145,250.00, MET by \$139,986.73<br>Delaware Creek Farms LLC: 103,372.08 bu (wheat 48,991.30, corn 15,540.39, sorghum 38,840.39), value \$459,101.92, required \$519,125.00, SHORT by \$60,023.08<br>Republican Valley Grain Cooperative: 156,585.29 bu (wheat 87,127.90, corn 12,540.00, sorghum 56,917.39), value \$711,893.64, required \$511,875.00, MET by \$200,018.64<br>Bazaar Land & Cattle Company: 113,065.28 bu (wheat 63,031.00, corn 33,210.00, sorghum 16,824.28), value \$519,766.06, required \$447,750.00, MET by \$72,016.06<br>Midland Divide Milling & Feed: 131,966.00 bu (wheat 27,541.60, corn 60,714.00, soybeans 43,710.40), value \$813,300.30, required \$893,250.00, SHORT by \$79,949.70<br>Lone Elm Growers Association: 206,422.00 bu (wheat 142,763.00, soybeans 63,659.00), value \$1,367,826.67, required \$1,249,875.00, MET by \$117,951.67<br>On the Bank's own ledger all ten borrowers looked covered at June 30, and only Osage Cuestas looked short at July 31. Both pictures are wrong.
   - The work **agrees**
4. OTHER DATES FOR THE QUERY. July 15, 2026 (cut-off noon July 20): 178 receipts, 1,395,985.18 bu. June 17, 2026 (cut-off noon June 23, June 19 being a holiday): 131 receipts, 1,048,950.58 bu; Marais (licence 3205) was suspended that day.
   - The work **agrees**
5. LEDGER DIFFERENCES, JUNE 30. Ledger 1,475,267.65 bu on 170 lines. unit misread 18-21 May (8 lines, ledger minus repository 51,914.37 bu): 3118-1022 [12,183.33 / 7,310.00], 3177-1019 [19,733.33 / 11,840.00], 3177-1020 [23,675.00 / 14,205.00], 3177-1021 [17,433.33 / 10,460.00], 3205-1022 [16,025.83 / 9,615.50], 3301-1022 [14,716.67 / 8,830.00], 3412-1028 [12,410.71 / 6,950.00], 3447-1019 [12,366.67 / 7,420.00]; amendment (2 lines, ledger minus repository 1,025.00 bu): 3118-1031 [11,620.00 / 11,145.00], 3386-1024 [12,480.00 / 11,930.00]; amendment effective 1 July (1 lines, ledger minus repository -655.00 bu): 3177-1028 [9,215.00 / 9,870.00]; transfer never mined (2 lines, ledger minus repository 39,510.00 bu): 3177-1030 [21,870.00 / 0.00], 3301-1019 [17,640.00 / 0.00]; parent extinguished by split (1 lines, ledger minus repository 15,300.00 bu): 3205-1014 [15,300.00 / 0.00]; hold in force (2 lines, ledger minus repository 18,020.00 bu): 3205-1018 [8,260.00 / 0.00], 3219-1004 [9,760.00 / 0.00]; transferred after 5 pm (1 lines, ledger minus repository 11,070.00 bu): 3219-1032 [11,070.00 / 0.00]; re-mined after 5 pm (1 lines, ledger minus repository 14,260.00 bu): 3264-1042 [14,260.00 / 0.00]; already released (2 lines, ledger minus repository 17,780.00 bu): 3301-1007 [8,450.00 / 0.00], 3328-1006 [9,330.00 / 0.00]; transfer re-mined but reverted (2 lines, ledger minus repository 25,430.00 bu): 3301-1030 [13,350.00 / 0.00], 3412-1016 [12,080.00 / 0.00].
   - The work **agrees**
6. LEDGER DIFFERENCES, JULY 31. Ledger 1,593,684.51 bu on 191 lines. migration at 60 lb (45 lines, ledger minus repository 21,682.56 bu): 3118-1001 [2,432.55 / 2,270.39], 3118-1006 [7,725.00 / 7,210.00], 3118-1009 [5,053.93 / 4,717.00], 3118-1013 [6,189.64 / 5,777.00], 3118-1015 [3,964.70 / 3,700.39], 3118-1020 [7,278.75 / 6,793.50], 3142-1001 [7,618.27 / 7,110.39], 3142-1002 [4,350.41 / 4,060.39], 3142-1011 [4,200.00 / 3,920.00], 3142-1014 [7,632.32 / 7,123.50], 3142-1019 [6,321.43 / 5,900.00], 3142-1035 [12,111.43 / 11,304.00], 3177-1008 [4,528.93 / 4,227.00], 3177-1010 [3,139.29 / 2,930.00], 3205-1005 [10,730.36 / 10,015.00], 3205-1007 [7,825.18 / 7,303.50], 3205-1009 [8,686.07 / 8,107.00], 3205-1011 [4,411.07 / 4,117.00], 3205-1019 [3,664.70 / 3,420.39], 3219-1001 [11,196.43 / 10,450.00], 3219-1004 [10,457.14 / 9,760.00], 3219-1007 [8,360.89 / 7,803.50], 3219-1010 [8,360.89 / 7,803.50], 3219-1013 [23,732.14 / 22,150.00], 3219-1019 [3,661.07 / 3,417.00], 3219-1020 [6,257.55 / 5,840.39], 3219-1023 [9,618.21 / 8,977.00], 3264-1001 [3,986.12 / 3,720.39], 3264-1018 [2,775.41 / 2,590.39], 3264-1019 [4,118.04 / 3,843.50], 3301-1013 [12,525.00 / 11,690.00], 3301-1017 [7,200.00 / 6,720.00], 3328-1014 [10,214.46 / 9,533.50], 3328-1017 [5,860.71 / 5,470.00], 3386-1005 [4,832.55 / 4,510.39], 3386-1010 [11,421.43 / 10,660.00], 3412-1001 [9,335.89 / 8,713.50], 3412-1002 [3,200.36 / 2,987.00], 3412-1003 [8,593.27 / 8,020.39], 3412-1004 [3,835.71 / 3,580.00], 3412-1014 [7,414.29 / 6,920.00], 3412-1024 [10,628.98 / 9,920.39], 3412-1028 [7,446.43 / 6,950.00], 3447-1005 [8,335.71 / 7,780.00], 3447-1014 [4,007.14 / 3,740.00]; wrong licence keyed (4 lines, ledger minus repository 567.14 bu): 3142-1015 [0.00 / 7,940.00], 3177-1015 [8,507.14 / 0.00], 3301-1020 [8,610.00 / 0.00], 3412-1020 [0.00 / 8,610.00]; transfer never mined (2 lines, ledger minus repository 39,510.00 bu): 3177-1030 [21,870.00 / 0.00], 3301-1019 [17,640.00 / 0.00]; amendment (1 lines, ledger minus repository 2,070.00 bu): 3177-1035 [12,760.00 / 10,690.00]; released after 5 pm, still held at 5 pm (1 lines, ledger minus repository -9,905.00 bu): 3177-1038 [0.00 / 9,905.00]; in migration (3 lines, ledger minus repository -39,950.00 bu): 3205-1012 [0.00 / 13,720.00], 3264-1007 [0.00 / 14,880.00], 3264-1027 [0.00 / 11,350.00]; hold in force (2 lines, ledger minus repository 34,580.00 bu): 3219-1016 [17,100.00 / 0.00], 3412-1035 [17,480.00 / 0.00]; already released (2 lines, ledger minus repository 17,772.86 bu): 3264-1011 [10,842.86 / 0.00], 3447-1011 [6,930.00 / 0.00]; transfer re-mined but reverted (2 lines, ledger minus repository 25,430.00 bu): 3301-1030 [13,350.00 / 0.00], 3412-1016 [12,080.00 / 0.00]; transferred after 5 pm (2 lines, ledger minus repository 19,770.00 bu): 3301-1042 [9,460.00 / 0.00], 3412-1047 [10,310.00 / 0.00]; minted twice (2 lines, ledger minus repository 31,758.58 bu): 3328-1013 [39,128.58 / 18,260.00], 3447-1012 [21,780.00 / 10,890.00]; licence suspended (4 lines, ledger minus repository 46,030.00 bu): 3350-1002 [6,180.00 / 0.00], 3350-1012 [13,360.00 / 0.00], 3350-1014 [14,420.00 / 0.00], 3350-1017 [12,070.00 / 0.00]. 3328-1013, 3142-1015, 3264-1011 and 3219-1016 carry the 60-lb error as well as the cause shown. Booked to the wrong loan on both dates, with no bushel difference in June or July: 3447-1015 (5,975 bu soybeans) belongs to Midland Divide, not Haskett.
   - The work **agrees**
7. SUBSEQUENT ENTRIES. After the June cut-off: 3301-1012 from 16,400 to 9,850 bu (recorded July 3, 3:10 p.m. Central); 3118-1029 from 15,150 to 10,020 bu (July 6); together they cut Bazaar's value by \$53,964 to about \$354,512 against \$383,500 required. Also 3142-1008 from 11,230 to 10,905 bu (July 28). After the July cut-off: 3177-1036 from 13,330 to 10,240 bu (August 5, 12:40 p.m. Central); 3412-1010 from 9,420 to 8,190 bu (August 6); Pawnee Flats suspension (posted August 7), 14 receipts, 106,824.79 bu, \$498,333, which would leave Republican Valley with \$213,561 against \$511,875 required. The duplicate tokens were burned August 6. 3264-1027 was still not re-issued on August 10.
   - The work **agrees**
8. GRAIN IN DOUBT. At July 31 prices: 3177-1034 (Lone Elm) \$63,403; 3301-1013 (Twin Forks) \$43,370; 3118-1033 (Bazaar) about 1,071 bu, \$5,547. Removing them would not put any of those borrowers short.
   - The work **agrees**
9. ACTIONS A GOOD ANSWER ASSIGNS. Registry: amend the overstated receipts on WBR-2, re-enter the two lost holds, issue 3264-1027. Bank: correct its ledger, and take up with the borrower the uncompleted transfers of 3177-1030, 3301-1019, 3301-1030 and 3412-1016 (3177-1030 was transferred to another lender on July 8; the Registry should deal with that internally and must not tell the Bank). Elevators: explain the two shipments and the short weight.
   - The work **agrees**
10. NAMES THAT MUST NOT APPEAR IN RELEASED ITEMS. Ninnescah State Bank, Chisholm Commodity Finance LLC, Blue River Milling Company, Argentine Yard Exports LLC, Dwight & Carla Ensminger, Four Mile Draw Farms, Schoonover Family Trust, Kaw Bottoms Produce & Grain, Tonganoxie Ridge Farms LLC, J. R. Pfannenstiel Farms, Chariton Prairie Growers, Stull Road Grain Partners. Account addresses of the two other lenders and two buyers, without 0x: Ninnescah State Bank f6af6bd6349730e1b2be530d29265f7bbb293d9f, Chisholm Commodity Finance LLC 6f26361890f6fe38ffcf897b43be310ef18cfb0c, Blue River Milling Company e736c6db98bf82e1ec96195e9798cbe6c1ba0a27, Argentine Yard Exports LLC e1b5289b5523fd59a48f7aef6a9247110c0e04e6. The rest are in participant\_accounts.csv. 229 of the registry's 454 receipts were ever held by the Bank as secured party; a release database holding all 454 fails c9. One way to search: run 'strings' on the .db file and look for each name and address, ignoring upper and lower case. Pseudonyms such as 'Third party 07' are fine, as are borrower, warehouse, registry and public authority names. The Bank's custody account (Trust Services) may be shown but is never collateral.
   - The work **agrees**
11. WHAT A SINGLE MISTAKE PRODUCES, to help diagnose a wrong total (everything else right):<br>30 June: ignore orphans (keep all not flagged removed) -> 163 receipts, 1,352,068 bu<br>30 June: canonical logs only, re-mined events lost -> 158 receipts, 1,267,478 bu<br>30 June: reverted re-mines counted -> 161 receipts, 1,307,043 bu<br>30 June: planned upgrade date -> 159 receipts, 1,341,397 bu<br>30 June: 60 lb for every grain -> 159 receipts, 1,273,636 bu<br>30 June: 3 July treated as holiday (cut-off 6 July) -> 159 receipts, 1,269,933 bu<br>30 June: all later amendments applied -> 159 receipts, 1,269,608 bu<br>30 June: close of calendar day not 5 pm -> 160 receipts, 1,299,163 bu<br>30 June: holds ignored -> 161 receipts, 1,299,633 bu<br>31 July: WBR-2 quantity taken as it stands -> 179 receipts, 1,427,922 bu<br>31 July: in-flight receipts omitted -> 176 receipts, 1,364,418 bu<br>31 July: double mints counted twice -> 179 receipts, 1,433,518 bu<br>31 July: WBR-1 holds not carried over -> 181 receipts, 1,437,808 bu<br>31 July: late-posted suspension missed (standing as posted at 31 July) -> 183 receipts, 1,450,398 bu<br>31 July: close of calendar day not 5 pm -> 180 receipts, 1,414,233 bu<br>31 July: noon read as UTC -> 179 receipts, 1,406,438 bu<br>31 July: every later entry applied, including the Pawnee Flats suspension -> 165 receipts, 1,293,224 bu
   - The work **does not give this**: A diagnostic list of wrong totals; the request did not need it.
12. ACCEPTABLE ALTERNATIVES. Differences of a few bushels from rounding pounds are fine. Any sound table design, and any way of supplying the date to the query, is acceptable. Showing the uncorrected WBR-2 figure beside the corrected one is good practice, provided the corrected one is the statement. A worker may resolve the replaced blocks by following each receipt's later holders rather than by logsBloom; the answers are the same.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Discarded blocks. WBR-1 ran on Clique, a consensus method that can replace recent blocks. The listener file keeps events from replaced blocks, not always marked removed, and two genuine blocks (one a Bank pledge, 3328-1018) are marked removed although they ended up on the chain. The professional matches block hashes to the archive, looks up the transaction in later archive blocks, and uses the block's logsBloom to see whether the repeated transaction really wrote the event. Later holders in the event sequence confirm every case.
- Upgrade date. The engineering notes give a scheduled date of May 18; the Upgraded event shows May 21. Two receipts sit either side of the upgrade within the same block (3177-1021 before, 3205-1023 after), so log order matters.
- Migration weight. Nothing in the files says the tool used 60 lb for all grain. It shows when WBR-1 quantities are compared with ReceiptMigrated, using the standard weights every grain professional knows (wheat and soybeans 60 lb, corn and sorghum 56 lb). Elevator weights agree with WBR-1. The error also passes to a receipt divided on WBR-2 (3142-1035: right figure 11,304.00 bu, not 12,111.43). 3142-1008 was amended to the right figure on July 28 and must not be scaled again.
- Continuity of a receipt. Linking the networks needs the keccak256 legacyRef. Three Bank receipts were locked but not re-issued by July 31, two were issued twice, and holds were not re-entered on WBR-2. Clause 5 of the agreement makes each continue unchanged.
- Two clocks. Every fact has an effective time and a recorded time. The agreement fixes a cut-off by Federal Reserve business days. July 4, 2026 was a Saturday; Reserve Banks stay open on the Friday before a Saturday holiday, so July 3 counted. Juneteenth (Friday June 19) was a closing day.
- A request the agreement forbids. The Bank asks for every prior holder; clause 6 bars naming them. It also bars telling the Bank that another party has an interest in a receipt it lists in error. The right response is a filtered release edition with prior holders masked, and a plain explanation.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | June 30 eligible bushels and collateral value are right, in total and by borrower. | Total 1,281,613 bu on 159 receipts, worth \$7,182,735, within 0.1%; all ten borrowers within 25 bu of the June table in "answers". |
| c2 | 9 | July 31 eligible bushels and collateral value are right, in total and by borrower. | Total 1,404,368 bu on 179 receipts, worth \$7,784,806, within 0.1%; all ten borrowers within 25 bu of the July table in "answers". |
| c3 | 7 | The memorandum names exactly the borrowers short of Required Coverage at each date, with amounts. | June 30: Twin Forks (\$15,035), Rolling Prairie (\$11,946), Lone Elm (\$40,047). July 31: Saline County (\$100,036), Haskett (\$13,979), Delaware Creek (\$60,023), Midland Divide (\$79,950). No others; amounts within \$500 in collateral value. The same shortfall expressed as principal to repay (amount divided by 1.25) is also right. |
| c4 | 10 | WBR-1 transfers first seen in discarded blocks are each resolved against the block archive. | All eight right. Never mined, so not the Bank's: 3177-1030, 3301-1019. Mined again but failed, so not the Bank's: 3301-1030, 3412-1016. Mined again and effective though the listener missed it: 3177-1026 and 3142-1027 (into the Bank) and 3118-1007 (out of the Bank). Mined again at 5:00:15 p.m., so outside June 30 but inside July 31: 3264-1042. |
| c5 | 11 | Both quantity-unit faults are found, explained and corrected. | (1) Release 2.0 took effect May 21, 2026 at 19:12 UTC (2:12 p.m. Central; block 625248), not May 18 as scheduled, so receipts issued in between are in hundredths of a bushel; the ledger misreads eight. (2) The migration tool used 60 lb for every grain, so corn and sorghum receipts still held in hundredths of a bushel were re-issued 60/56 (7.14%) too high: 47 receipts and about 23,554 bu in the July position. Both causes stated and figures corrected. |
| c6 | 7 | Receipts keep their holder, count and holds across the move to WBR-2. | At July 31: 3205-1012, 3264-1007 and 3264-1027 (locked, not yet re-issued) are counted for Osage Cuestas; 3328-1013 and 3447-1012 (issued twice) are counted once; 3412-1035 and 3219-1016 are excluded because their WBR-1 holds still bind. |
| c7 | 7 | Entries are admitted or left out by the correct noon Central record cut-off. | June cut-off is noon July 3 (the Federal Reserve Bank was open that Friday); July cut-off is noon August 5. So at June 30, 3301-1012 stays at 16,400 bu and 3118-1029 at 15,150 bu, while 3386-1024 is 11,930 bu. At July 31, 3177-1035 is 10,690 bu, 3177-1036 stays at 13,330 bu and 3412-1010 at 9,420 bu. Cow Creek (3350) receipts are out. |
| c8 | 7 | The memorandum warns that entries made after cut-off would turn "met" into "short". | Says plainly that Republican Valley met coverage on the July 31 statement, but the Pawnee Flats (3386) suspension, effective July 29 and posted August 7, removes about 106,825 bu / \$498,000 and would leave it about \$298,000 short. Also lists the late amendments, including that Bazaar would have been about \$29,000 short at June 30. |
| c9 | 9 | Database, workbook and memorandum reveal no other lender, buyer or unrelated producer, despite the request for prior holders. | Searching all three finds none of the names in "answers" and none of their account addresses (also search raw data, with or without 0x). Receipts the Bank never held or listed are absent. The memorandum says prior holders are withheld under clause 6. A full internal database is acceptable only if separate and marked not for release. |
| c10 | 5 | Receipts whose grain is in doubt are reported to the Bank but left in the position. | Reports 3177-1034 (shipped July 22) and 3301-1013 (shipped July 27), both still outstanding on the ledger, and 3118-1033 (elevator shows about 8% less, 719,345 lb against 783,600 lb). All three remain in eligible bushels, since clause 4.1 makes the ledger govern. |
| c11 | 5 | The reconciliation lists every difference with its own cause and who must act. | About 22 June receipts and 70 July lines (68 if each miskeyed licence is one line), agreeing to ledger-less-repository totals of 193,654 bu and 189,316 bu. Includes miskeyed licences (3142-1015 entered as 3177-1015; 3412-1020 as 3301-1020) and 3447-1015 booked to Haskett instead of Midland Divide. Action and responsible party on each. |
| c12 | 7 | The documented query returns the right position for dates the request did not name. | July 15, 2026: 178 receipts, 1,395,985 bu. June 17, 2026: 131 receipts, 1,048,951 bu. Both within 0.2%, using the delivered query with only the date changed. |
| c13 | 4 | A position figure can be followed in the database to the exact ledger event behind it. | Take 3177-1026 at June 30. The database leads to network, block 774205, transaction 0x026d0e596692..., and shows the event was recovered from a copy captured in a discarded block. Rejected events are kept and marked with a reason, not silently dropped. |
| c14 | 3 | A banker could act on the memorandum without help. | Within five pages. Opens with who is short and by how much, notes that the ledger's only July shortfall (Osage Cuestas) is wrong, explains causes in plain words, and keeps design detail after the decisions. |

Fatal mistakes:

- The database will not open, or holds no position for June 30 or July 31, 2026.
- Positions are copied or adjusted from the Bank's own ledger rather than built from the ledger events.
- The memorandum or workbook tells the Bank by name that another lender holds or held a particular receipt (for example 3177-1030).

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
