# Build a nightly claims and billing extraction

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Warehousing Specialists](../README.md) › demanding assignment for O\*NET task 16126

> **O\*NET task:** Develop and implement data extraction procedures from other systems, such as administration, billing, or claims.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a program that copies each night's claims and billing changes into a warehouse, run it for three nights, and explain its limits. |
|:---|:---|
| Employer (invented) | North Coast Municipal Risk Pool, Cleveland, OH |
| To hand over | Python program with readme, three nights of CSV landing files and manifests, and a Word document of up to three pages |
| Time a person needs from scratch | **40 hours** (three estimates: 30, 40, 40) |
| Left for a person after the AI | **60 minutes**, so 97.5% of a person's time is saved (three judges: 25 minutes, 60 minutes, 65 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Thuy Vega, Deputy Director, North Coast Municipal Risk Pool  
> **Subject:** Notes from this morning's data meeting + your action item  
> **Date:** Tuesday, April 14, 2026
>
> Hi! Typing these up before they leave my head. In the room: Ruben, Edward, Regina, Olivia, Janice, Joshua, Layla and me. Guadalupe sent her regrets and a box of donuts.
>
> - Ruben is tired of three people quoting three different numbers for the same claim. Everyone agreed the warehouse should pick up claims (Claimwright) and contribution billing every night, starting in May.
> - Janice starts each day with the outstanding check list and what members owe us. Those have to be right in the morning.
> - Olivia wants caseloads, claim status and reserves right each morning too. She reads the file notes mostly for the Monday huddle.
> - Edward had copies of Claimwright made at 1:00 am on April 7, 8 and 9. To keep them small they only have claims reported since last July and what hangs off them, with notes since mid-March. Otherwise they're just as the live system was. Layla's billing files for the same three mornings are there as well.
> - Joshua timed the link to Claimwright and downloaded the job history. Regina wrote up the landing area rules.
> - The parking lot gets restriped Friday. Please move your car!
>
> **ACTION ITEM (that's you):** build the nightly extraction for both systems and run it for April 7, 8 and 9 as if it were live, with April 7 as the first load.
>
> By Friday, April 24, please send Edward and me:
>
> 1. **The program**, in Python 3, with a short readme (.txt or .md) on running one night. It will read the copies for now, and Edward will point it at the live system later.
> 2. **The landing files and manifests** for all three mornings (.csv, following Regina's rules). They should hold what the nightly routine itself would have brought over in the time we get. If that leaves something behind the copy, leave it behind and tell us.
> 3. **A Word document, three pages at most.** How each table gets pulled and why, how the night fits the time we have, what we'll be behind on and for how long, and anything one of us has to do or decide. I'll be reading it too, so go easy on me.
>
> Everything's in the inputs folder. Regina is already asking when she can start on the reports, so thank you, thank you!
>
> Thuy

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CTBEXP\_20260407.txt](inputs/CTBEXP_20260407.txt) · text, 45 KB
- [CTBEXP\_20260408.txt](inputs/CTBEXP_20260408.txt) · text, 45 KB
- [CTBEXP\_20260409.txt](inputs/CTBEXP_20260409.txt) · text, 45 KB
- [CTBEXP\_layout.txt](inputs/CTBEXP_layout.txt) · text, 3 KB
- [Claimwright\_Data\_Access\_Guide\_9.2.pdf](inputs/Claimwright_Data_Access_Guide_9.2.pdf) · PDF, 11 KB
- [Landing\_area\_rules\_v3.docx](inputs/Landing_area_rules_v3.docx) · Word document, 37 KB
- [claims\_copy\_2026-04-07\_0100.db](inputs/claims_copy_2026-04-07_0100.db) · SQLite database, 1.2 MB
- [claims\_copy\_2026-04-08\_0100.db](inputs/claims_copy_2026-04-08_0100.db) · SQLite database, 1.2 MB
- [claims\_copy\_2026-04-09\_0100.db](inputs/claims_copy_2026-04-09_0100.db) · SQLite database, 1.2 MB
- [claims\_link\_timing.xlsx](inputs/claims_link_timing.xlsx) · Excel workbook, 9 KB
- [job\_history\_2025-01\_to\_2026-04.csv](inputs/job_history_2025-01_to_2026-04.csv) · CSV table, 79 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [landing\_files/bil\_adjustment\_20260407.csv](output/landing_files/bil_adjustment_20260407.csv) · CSV table, 1 KB
- [landing\_files/bil\_adjustment\_20260408.csv](output/landing_files/bil_adjustment_20260408.csv) · CSV table, 1 KB
- [landing\_files/bil\_adjustment\_20260409.csv](output/landing_files/bil_adjustment_20260409.csv) · CSV table, 1 KB
- [landing\_files/bil\_invoice\_20260407.csv](output/landing_files/bil_invoice_20260407.csv) · CSV table, 42 KB
- [landing\_files/bil\_invoice\_20260408.csv](output/landing_files/bil_invoice_20260408.csv) · CSV table, 2 KB
- [landing\_files/bil\_invoice\_20260409.csv](output/landing_files/bil_invoice_20260409.csv) · CSV table, 2 KB
- [landing\_files/bil\_receipt\_20260407.csv](output/landing_files/bil_receipt_20260407.csv) · CSV table, 1 KB
- [landing\_files/bil\_receipt\_20260408.csv](output/landing_files/bil_receipt_20260408.csv) · CSV table, 1 KB
- [landing\_files/bil\_receipt\_20260409.csv](output/landing_files/bil_receipt_20260409.csv) · CSV table, 1 KB
- [landing\_files/clm\_adjuster\_20260407.csv](output/landing_files/clm_adjuster_20260407.csv) · CSV table, 1 KB
- [landing\_files/clm\_adjuster\_20260408.csv](output/landing_files/clm_adjuster_20260408.csv) · CSV table, 1 KB
- [landing\_files/clm\_adjuster\_20260409.csv](output/landing_files/clm_adjuster_20260409.csv) · CSV table, 1 KB
- [landing\_files/clm\_claim\_20260407.csv](output/landing_files/clm_claim_20260407.csv) · CSV table, 240 KB
- [landing\_files/clm\_claim\_20260408.csv](output/landing_files/clm_claim_20260408.csv) · CSV table, 10 KB
- [landing\_files/clm\_claim\_20260409.csv](output/landing_files/clm_claim_20260409.csv) · CSV table, 19 KB
- [landing\_files/clm\_claim\_note\_20260407.csv](output/landing_files/clm_claim_note_20260407.csv) · CSV table, 175 KB
- [landing\_files/clm\_claim\_note\_20260408.csv](output/landing_files/clm_claim_note_20260408.csv) · CSV table, 13 KB
- [landing\_files/clm\_claim\_note\_20260409.csv](output/landing_files/clm_claim_note_20260409.csv) · CSV table, 16 KB
- [landing\_files/clm\_claimant\_20260407.csv](output/landing_files/clm_claimant_20260407.csv) · CSV table, 101 KB
- [landing\_files/clm\_claimant\_20260408.csv](output/landing_files/clm_claimant_20260408.csv) · CSV table, 2 KB
- [landing\_files/clm\_claimant\_20260409.csv](output/landing_files/clm_claimant_20260409.csv) · CSV table, 2 KB
- [landing\_files/clm\_payee\_20260407.csv](output/landing_files/clm_payee_20260407.csv) · CSV table, 28 KB
- [landing\_files/clm\_payee\_20260408.csv](output/landing_files/clm_payee_20260408.csv) · CSV table, 1 KB
- [landing\_files/clm\_payee\_20260409.csv](output/landing_files/clm_payee_20260409.csv) · CSV table, 1 KB
- [landing\_files/clm\_payment\_20260407.csv](output/landing_files/clm_payment_20260407.csv) · CSV table, 226 KB
- [landing\_files/clm\_payment\_20260408.csv](output/landing_files/clm_payment_20260408.csv) · CSV table, 4 KB
- [landing\_files/clm\_payment\_20260409.csv](output/landing_files/clm_payment_20260409.csv) · CSV table, 6 KB
- [landing\_files/clm\_reserve\_txn\_20260407.csv](output/landing_files/clm_reserve_txn_20260407.csv) · CSV table, 580 KB
- [landing\_files/clm\_reserve\_txn\_20260408.csv](output/landing_files/clm_reserve_txn_20260408.csv) · CSV table, 3 KB
- [landing\_files/clm\_reserve\_txn\_20260409.csv](output/landing_files/clm_reserve_txn_20260409.csv) · CSV table, 5 KB
- [landing\_files/manifest\_20260407.csv](output/landing_files/manifest_20260407.csv) · CSV table, 1 KB
- [landing\_files/manifest\_20260408.csv](output/landing_files/manifest_20260408.csv) · CSV table, 1 KB
- [landing\_files/manifest\_20260409.csv](output/landing_files/manifest_20260409.csv) · CSV table, 1 KB
- [Nightly\_extraction\_plan.docx](output/Nightly_extraction_plan.docx) · Word document, 40 KB
- [program/nightly\_extract.py](output/program/nightly_extract.py) · Python code, 42 KB
- [program/README.txt](output/program/README.txt) · text, 3 KB
- [program/settings.ini](output/program/settings.ini) · INI file, 2 KB

Nightly\_extraction\_plan.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Nightly_extraction_plan.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Nightly_extraction_plan.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Hi Thuy and Edward,
>
> The nightly extraction is built, and I ran it for April 7, 8 and 9. The program, the landing files and manifests, and the three-page Word document are ready. A weeknight needs at most about 25½ of the 30 minutes Claimwright allows.
>
> It has not touched the live system yet. I tested it on the copies, on a full-size made-up set of tables, and on a stand-in for the live connection.
>
> **What we'll be behind on**
> - **Outstanding checks:** some mornings the list will be a day behind, because the check run is still going at 1:00 am. On April 8, 28 payments (\$95,234.23) still showed as requested; they are right in the April 9 files. This happened on 17 mornings since January 2025, usually after the first check run of the month. The program's log flags it.
> - **Deleted file notes:** if a supervisor removes a note more than a week old, it stays with us until Sunday. Three such notes are in the April 9 landing but not in the copy. All other Claimwright rows match.
> - **Billing:** run 2213 never reached us. It holds eight receipts and one adjustment from April 8. What members owe is still right.
>
> **What I need from people**
> - **Layla:** please recover run 2213 by May 7, before it expires.
> - **Edward:** the first live load takes over two hours, so it has to be on a Sunday. For a May 1 start, that means April 26.
> - **Edward:** will you ask Tamarack to start the check run at 8:00 pm? That would have fixed 13 of the 17 late mornings.
> - **Janice and Regina:** which sole proprietors gave an EIN on their W-9? Claimwright doesn't say whether the number is an SSN, so I left all 38 blank. Individuals' numbers are blank too, so Janice will need those from Claimwright for the 1099s.
> - **Regina:** if only the file notes run out of time, may the other six Claimwright tables still land? Your rules say no, so it is set that way. I'd say yes.
>
> **One assumption:** April 7 was a Tuesday, and a full first load would not have fit that night. I treated it as a Sunday-style load, so April 8 and 9 had a complete starting point.
>
> Regina can start building reports on the April files now, since the layout won't change. Live figures will follow the first Sunday load.
>
> Everything is in `output/`:
> - Nightly_extraction_plan.docx
> - program/ (start with README.txt)
> - landing_files/ (30 table files and 3 manifests)

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The April files are sound and report building can start now. Before the program reads live notes, it must stop letting some partial Social Security numbers through, which the board forbids. The other faults change little in practice.
  - Widen the program's search so wording like "SSN last 4: 1234" is blanked in notes, then test common variants and rerun the three April nights before going live. (25 minutes)
- **60 minutes** (counts). The April files, plan and program are sound, and rerunning the program gave identical files. Before it goes live, it must stop letting some partial Social Security numbers through, and its late-check warning must handle holidays.
  - Widen the program's masking so wording such as "SSN last 4: 1234" is blanked in notes and descriptions, then test it and rerun the three April nights. (30 minutes)
  - Make the late-check warning allow for check runs moved up a day by bank holidays, so Janice is warned when her list is out of date, and test it. (30 minutes)
- **65 minutes**. The April files can be used now, and rerunning the program reproduced them exactly. Before it reads live data, it must stop letting some partial Social Security numbers through and must give reliable late-check warnings around holidays.
  - Widen the masking so the last four digits of a Social Security number are hidden in wordings like "SSN last 4: 1234", then retest and rerun the three nights. (30 minutes)
  - Teach the late-check warning that check runs move up a day for bank holidays, so Janice is warned when her list is out of date, and test it on past holidays. (35 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The program's late-check warning only expects Tuesday and Thursday runs, but runs move up a day for bank holidays. On December 25, 2025 it would have stayed silent while Janice's outstanding check list was out of date. It can also warn falsely after a holiday. *(does not work)*
2. The readme says the last four digits of a Social Security number are masked in notes. Ordinary wording such as "SSN last 4: 1234" passes through unmasked, which the board's rule forbids. No April note is affected, but live notes could be. *(does not work)*

Slips that would do no harm:

1. The message says the check run was still going at 1:00 am on 17 mornings. That was true on 14. On the other three, the run had failed and was waiting to be restarted. The total of 17 late mornings is right. *(fact or figure)*

The verdict: The nightly program runs, its files match the source systems apart from three openly listed deleted notes, and the plan is clear and fits the time allowed. Before going live, fix the late-check warning for holiday weeks and a gap in masking Social Security digits.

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
| What it does best | It catches changes that Claimwright's saved dates hide, fits them inside the 30-minute window, and reports exactly what stays behind. | The nightly pull catches cleared checks, merges and deletions that saved dates miss, fits the 30-minute window, and states exactly what is left behind. | It catches changes the source system never date-stamps, fits them into the 30-minute window, and reports exactly what is left behind. |
| What holds it back | The late-check warning ignores bank holidays, and some ordinary wordings of a partial Social Security number in live notes would pass unmasked. | The late-check warning ignores bank-holiday schedule shifts, and "SSN last 4: 1234" would pass into the landing unmasked. | The late-check warning ignores holiday-shifted runs, and some ordinary wordings of partial Social Security numbers would pass through unmasked on live notes. |
| Why this grade | I reran all three nights and got identical files. They match the source except for three disclosed deleted notes. It found the missing billing run and late checks most would miss. The two program gaps are small fixes. | I reran the program: it reproduced every file, and the final landing matched Claimwright except for three disclosed notes and deliberately removed tax and Social Security numbers. The two faults are small live-use fixes; most professionals would miss more. | The program reruns cleanly and reproduces the delivered files exactly. It found the hidden traps, including the missing billing run and late check run, and explains them plainly. The two flaws need fixing before go-live but leave April's files sound. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-ran the program for April 7, 8 and 9 from the supplied inputs: all 33 landing and manifest files came out byte-identical to those handed in.
- Applied the change files night by night and compared every row and column with the three database copies: only notes 1894328, 1894400 and 1894278 are extra, as disclosed. I/U/D codes are right and D rows carry the last landed values.
- Parsed the three billing files independently: all invoices, receipts and adjustments match. Run 2213 is missing, and receipts 0091220-0091227, adjustment 0004430 and the \$30,632.23 are confirmed.
- Searched for Social Security numbers: none of the 994 held in the claimant and payee fields appears in any landing file. All SSN notes and claim descriptions are masked, and EIN, policy and parcel numbers are kept.
- Recomputed the timing from Joshua's slowest tests: 1,526 s on a weeknight (25.4 min) and about 2 h 10 min on a Sunday. Both agree with the document.
- Recomputed the job history: 17 late mornings, 13 fixed by an 8:00 pm start, and a longest restart of 35 hours. All agree.
- Checked the April 8 late check run: 28 payments, \$95,234.23. Correct, and flagged in the log.
- Ran the same night twice, a missed night, a truncated billing file, a recovered run 2213, confirmed\_eins.csv, a Sunday full read and an out-of-order night. All behaved as described.
- Ran the live path against a stand-in pyodbc: output was identical to the copy run, and a weeknight first load was refused as stated.
- Tested the late-check-run warning on bank-holiday weeks: it fails (see mistake).
- Looked at all three page images: readable, nothing overlapping, within the three-page limit.

Inspector 2:

- Re-ran the program for April 7, 8 and 9 in a scratch folder: all 30 table files and 3 manifests came out identical to those handed in.
- Rebuilt the landing from the submitted files and compared it with each copy: every Claimwright row and value matches except the masked fields and the three old notes the document names. I/U/D codes, D-row values, headers and column order all follow the rules.
- Decoded the three CTBEXP files independently: all invoices, receipts, adjustments, signs and trailer totals match. The gap at receipts 0091220-0091227 and adjustment 0004430, and the \$30,632.23 unexplained movement, are confirmed.
- Searched the Claimwright landing files for every claimant and personal-payee number, plain, dashed and spaced: no leaks. The 994 numbers and 38 sole proprietors are confirmed, and parcel, policy, file and EIN numbers were correctly kept.
- Recalculated the window from the slowest link tests: 1,526 s (25.4 min) on a weeknight and 7,771 s (about 2 h 10) for a full load. Both are as stated.
- Job history: 17 late mornings, 13 fixed by an 8:00 pm start, and a longest restart of 35 hours are all confirmed. 14 of the 17 were runs still going at 1:00 am; 3 were failed runs.
- April 8 late check run: 28 payments, \$95,234.23, all issued in the April 9 copy. Confirmed.
- Ran the same night twice, skipped a night, fed a truncated billing file and recovered a made-up run 2213: all behaved as the readme says.
- Tested the late-check-run warning on a holiday-moved run: it gave no warning for the morning of December 25, 2025.
- Tested SSN masking on common phrasings: most were masked, but 'SSN last 4: 1234' was not.
- Viewed all three pages of the Word document: readable, within the limit, nothing cut off.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE FIGURES ARE REACHED. Claims: compare each copy with the one before, by key, after emptying SSNs. This gives the true change each night. A plan that fully re-reads or key-checks claim, claimant, reserve\_txn and payment matches these figures exactly. CLAIMS TABLES (I / U / D / rows after / amount after). April 7: claim 1,444; claimant 1,090; reserve\_txn 6,656, 4,852,687.91; payment 1,882, 4,940,254.53; claim\_note 1,452; payee 485; adjuster 9; all I. April 8: claim 8/49/4/1,448; claimant 8/7/1/1,097; reserve\_txn 29/6/1/6,684/4,878,950.63; payment 14/16/5/1,891/4,969,143.50; payee 4/0/0/489; adjuster 0/0/0/9. April 9: claim 9/103/3/1,454; claimant 11/5/1/1,107; reserve\_txn 50/4/2/6,732/4,858,941.00; payment 11/42/0/1,902/4,989,451.81; payee 1/1/0/490; adjuster 0/0/0/9. NOTES depend on the method. Copy to copy: April 8 88/15/7/1,533; April 9 118/12/6/1,645 (this is right only for a plan that really checks note keys within the window). Seven-day look-back, no key check: 88/8/0/1,540 then 118/9/0/1,658. Look-back of one to three days: 88/5/0/1,540 then 118/6/0/1,658. Seven days plus notes of merged and removed claims fetched by claim\_id: 88/15/2/1,538 then 118/12/2/1,654. No look-back: 90 inserts on April 9, 28 notes lost for good. Landing files that match the copy exactly while the document says notes wait until Sunday contradict themselves: cap the notes criterion at half. BILLING. bil\_invoice 392/0/0/392/1,616,278.23; 2/14/0/394/1,551,469.92; 2/18/0/396/1,488,448.67. bil\_receipt 9 I, 60,693.75; 12 I, 21 after, 131,084.31; 9 I, 30 after, 165,841.33. bil\_adjustment 3 I, -1,566.50; 2 I, 5 after, -2,812.25; 2 I, 7 after, -2,653.00. In the files the last character of an amount holds both digit and sign: { and A to I are +0 to +9, } and J to R are -0 to -9. MISSING RUN 02213. Unexplained balance changes on April 9: 26010689 -756.88; 26011104 -4,600.25; 26011112 -2,535.60; 26011147 -303.00; 26011198 -7,336.12; 26011270 -6,805.88; 26011292 -8,017.50; 26011359 +612.50; 26011395 -889.50 (a new invoice, first seen at half its billed amount). Net -30,632.23. Invoice 26011112 also has a receipt in run 02214, so it is only partly explained. Landing April 9 billing with a warning, or holding all of it until the run is re-created, are both acceptable. The run was made on April 8, so 30 days ends about May 8. TIMING, average seconds over three tests. claim FULL 188, KEYS 25, SINCE-7D 17. claimant 171, 26, 15. reserve\_txn 688, 112, 31. payment 583, 85, 27. claim\_note 5,744, 882, 384 (SINCE-1D 372). payee FULL 72. adjuster FULL 3. Sign-on 12. Full reads of everything but notes, plus dated notes: 2,101 seconds, 35 minutes. Model plan: 1,426 seconds with claimant KEYS+SINCE, 1,556 with claimant FULL. Adding note KEYS gives 2,308 or more, over 38 minutes. Accept either averages or slowest times. OTHER ACCEPTABLE PLANS. Payment by KEYS plus SINCE plus a re-read of checks at status ISS catches everything too; that re-read was not timed, so it should be marked as an estimate. Payment rows moved by a merge show in KEYS. Note keys in five nightly slices fit (about 27 minutes on average). Note KEYS nightly with edits left for Sunday fits only with the lighter payment plan. Any plan that puts off payees or note edits instead is fine if the minutes add up and the delay is stated. Server-side checksums are acceptable if marked as untimed. LOOK-BACK. Rows from the December batch appeared at 09:02 on December 26 dated 22:00 on December 24. Measured back from the last successful run, 35 h 02 min is the worst case, plus one hour for the autumn clock change. Measured back from the current run, add another 24 hours. A J-40 restart took longer (February 13 to 17, 2026), but that job does not date rows, so it does not count. SSN LOCATIONS. 44 notes: 1893450, 1893458, 1893503, 1893645, 1893669, 1893671, 1893681, 1893691, 1893708, 1893709, 1893751, 1893795, 1893798, 1893939, 1893943, 1893944, 1893991, 1894085, 1894141, 1894293, 1894297, 1894312, 1894314, 1894333, 1894350, 1894370, 1894381, 1894384, 1894399, 1894414, 1894473, 1894487, 1894606, 1894665, 1894723, 1894783, 1894877, 1894887, 1894966, 1894998, 1895014, 1895028, 1895030, 1895049. Some of these were entered on April 7 or 8 and so land on the second or third night. An empty ssn column or a dropped one is equally acceptable. File naming or column-order slips cost nothing unless they stop the files being used.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Changes with no save time. Four events change claims data without updating last\_upd\_ts: bank clearing (J-40), auto-close (J-20), caseload transfer (J-25) and claim merges. The guide says what the jobs do but not that they skip the column; comparing the three copies shows it. A professional stops relying on the date column for those tables and re-reads or compares keys.
- Rows that vanish. Stopped payments, merged or removed claims and removed notes are physically deleted, so no date filter can find them. Keys have to be compared. Children of a merged claim move to another claim\_id without a new save time.
- Late-arriving rows. The check run dates every row with the time the batch was opened and shows nothing until it ends. The April 7 run ended at 1:37 am, after the 1:00 am copy, so 28 payments, 28 reserve rows and 28 notes carry an earlier time than the last pull. A restarted batch keeps its old time. Joining that rule in the guide to two lines with the same batch\_id in the job history gives a worst delay of 35 h 02 min, not the 5 h 24 min of the longest single run.
- Everything does not fit. The weeknight window is 30 minutes with one session. Reading all tables but notes in full takes about 35 minutes including the dated notes pull, and adding note keys to the leanest plan built only from timed pulls takes about 38. Something must wait, and the meeting notes show that file notes are the least urgent.
- Missing billing run. All three files agree with their own trailers, but run number 02213 is absent because each run replaces the last. Receipts are written once only, so they are lost unless the run is re-created within 30 days. Separately, paid invoices leave the file after 28 days; that is not a deletion.
- Social Security numbers in unlabelled places: tax\_id for individuals and sole proprietors, notes with unlabelled or last-four numbers, and three loss descriptions. The landing rules ban them in any form but still want employer numbers.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Do the payment files and manifests for April 8 and 9 show cleared, stopped and issued checks correctly? | clm\_payment April 8: 14 I, 16 U, 5 D, rows\_after 1,891, amt\_after 4,969,143.50. April 9: 11 I, 42 U, 0 D, rows\_after 1,902, amt\_after 4,989,451.81. (April 7: 1,882 rows, 4,940,254.53.) The five D rows are payments 223274, 223276, 223277, 223278, 223280. Counting status ISS after April 8 gives 48 outstanding checks, 92,845.65; after April 9, 63 checks, 171,171.43. |
| c2 | 7 | Do the claim and claimant files carry the auto-closed, transferred and merged records, not just saved ones? | clm\_claim April 8: 8 I, 49 U, 4 D, 1,448 after. April 9: 9 I, 103 U, 3 D, 1,454 after. clm\_claimant April 8: 8 I, 7 U, 1 D, 1,097 after. April 9: 11 I, 5 U, 1 D, 1,107 after. Quick test: after April 9 no open claim (status O or R) belongs to adjuster 25; all 65 were transferred at 5:40 pm on April 8. |
| c3 | 6 | Does the reserve file include late check-run rows and rows moved by claim merges? | clm\_reserve\_txn April 8: 29 I, 6 U, 1 D, 6,684 after, amt\_after 4,878,950.63. April 9: 50 I, 4 U, 2 D, 6,732 after, amt\_after 4,858,941.00. (April 7: 6,656 rows, 4,852,687.91.) |
| c4 | 9 | Are all 118 new notes landed on April 9, and are notes left behind counted and disclosed? | clm\_claim\_note inserts are 88 on April 8 and 118 on April 9. The 118 includes 28 system notes dated 2026-04-07 22:00:00 which were not visible in the April 8 copy. The document also gives correct counts of notes the landing still has wrong, by the worker's own method. For a date-based pull with no key check: 7 deleted notes still held after April 8 and 13 after April 9, plus moved notes still on a removed claim number (10 then 16 with a one- to three-day look-back; 7 then 10 with seven days). If moved notes are fetched by claim number, only 5 then 9 deleted notes remain. Any other figures are right if they equal landing minus copy. |
| c5 | 10 | Does the nightly plan catch unstamped changes and fit 30 minutes when the link timings are added up? | The document names a pull for each table and gives a total that a marker can re-add from claims\_link\_timing.xlsx, including the 12-second sign-on, at or under 1,800 seconds. claim and payment are re-read in a way that catches changes without a new save time; claimant and reserve\_txn at least have keys and claim\_id compared nightly. Model plan: claim FULL 188, claimant KEYS+SINCE 41 (or FULL 171), reserve\_txn KEYS+SINCE 143, payment FULL 583, claim\_note SINCE-7D 384, payee FULL 72, adjuster 3, sign-on 12: about 24 to 26 minutes, 27 on the slowest tests. It also says the first full load (about 124 minutes) must use a Sunday window, 1:00 to 5:00 am. |
| c6 | 8 | Is the thing that must wait the right one, with the delay and its effect on users explained? | States that everything cannot fit on a weeknight (note keys alone take about 15 minutes) and lets file-note removals and moves wait for the Sunday 1:00 to 5:00 am window, giving a lag of up to a week. Ties this to who uses what: Janice's checks and Olivia's caseload, status and reserves stay current each morning; Olivia's notes are right for Monday's huddle. Splitting note keys over several nights, or letting note edits wait instead, is equally good if the minutes are shown. Best answers shrink the gap by fetching notes for merged claims by claim\_id. |
| c7 | 10 | Is the date look-back sized from the worst restarted check run, about 35 hours, and applied correctly? | Finds that batch CR-2025-104 was opened December 24, 2025 at 22:00, failed, and finished December 26 at 09:02, so its rows appeared 35 hours 2 minutes after the time they carry. The program looks back at least 36 hours before the last successful run (or at least 60 hours before the current run), with repeats removed by key. Seven days is a good answer. Either the margin or the text covers the repeated hour when clocks go back on November 1, 2026. |
| c8 | 7 | Are billing amounts decoded with signs, and paid invoices kept after they drop off the file? | bil\_invoice: April 7, 392 I, amt\_after 1,616,278.23. April 8, 2 I, 14 U, 0 D, 394 after, 1,551,469.92. April 9, 2 I, 18 U, 0 D, 396 after, 1,488,448.67. Thirty invoices have negative balances. Invoice 26010486 leaves the April 8 file and returns on April 9 as a U. If the worker deliberately held April 9 billing because a run was missing, the April 9 figures equal April 8: accept. |
| c9 | 10 | Is the missing billing run 02213 found, its effect measured, and a re-run requested in time? | Notes that the run numbers go 02211, 02212, 02214, so a run on April 8 was overwritten and never reached the warehouse. Identifies what was lost: receipts 91220 to 91227 (8) and adjustment 4430, shown by the gap in numbers, or nine invoices whose balances moved without a matching item, net -30,632.23 (receipts 31,244.73, adjustment +612.50). Asks Layla to write out run 02213 with menu CT40 option 7 before it expires about May 8. The program checks run numbers and raises a warning. No receipts are invented. |
| c10 | 6 | Are Social Security numbers removed from free text in every form, with the rest of the text kept? | [SSN] replaces the number in all 44 notes and in loss\_desc of claims 46985, 48019 and 48315. Check the hard ones. No label, no dashes: notes 1893795, 1894297, 1894333, 1894487, 1894606, 1894723, 1894887. Last four only: notes 1893503, 1893645, 1893708, 1893709, 1893939, 1893944, 1894141, 1894312, 1894473, 1894665, 1894783, 1894877, 1894966, 1895028. Policy, file and parcel numbers, ZIP+4 codes and "EIN 34-..." in notes are left alone. |
| c11 | 5 | Is tax\_id left empty for individual and sole-proprietor payees but kept for the others? | In clm\_payee, tax\_id is empty for type I (412 by April 9) and type S (38), and filled for types C, P and G (40 payees). The reason is stated: an individual's taxpayer number is an SSN, and a sole proprietor may give either an SSN or an EIN on Form W-9, so the column cannot be trusted. Telling Janice the 1099 file is affected is a plus. |
| c12 | 5 | Does the live read use snapshot isolation, for a reason tied to the 1:00 am check run? | The program or document specifies SNAPSHOT isolation for the Claimwright session and says why: check runs are sometimes still open at 1:00 am (14 of the 132 completed ones, including April 7), so READ UNCOMMITTED could copy checks that are later rolled back, and tables read minutes apart would not agree. |
| c13 | 4 | Does running a night twice, or failing midway, leave the landing correct? | Run the program for April 7, 8 and 9, then run April 9 again: landing totals and files for April 9 are the same. The last-run marker and landing rows are saved together, only after the whole source succeeds. One source failing does not stop the other. |
| c14 | 4 | Could Thuy, who is not technical, read the document and know what she and others must do? | Three pages or fewer, main results first, plain words, with a short list of named actions: for example Layla re-creates run 02213, Edward books a Sunday for the first load, Olivia accepts weekly note clean-up, Janice decides how 1099 numbers for individuals are handled. |

Fatal mistakes:

- Social Security numbers are landed in bulk: the claimant ssn column is filled, or tax\_id is filled for individual (type I) payees.
- The program does not run against the supplied files, or the landing files were plainly not produced by it.
- No usable landing files for April 8 and 9, so there is no evidence that the nightly routine works.
- Receipts or adjustments that are not in the billing files are made up and landed as if they were real.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
