# Build the YardTicket production database

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Architects](../README.md) › demanding assignment for O\*NET task 16109

> **O\*NET task:** Design databases to support business applications, ensuring system scalability, security, performance, and reliability.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design, build and load a PostgreSQL database for a wood cooperative's scale tickets, weekly payments and landowner portal, and explain the decisions in a memo. |
|:---|:---|
| Employer (invented) | Sunkhaze Wood Marketing Cooperative, Bangor, ME |
| To hand over | PostgreSQL build and load scripts, two CSV files and a design memo of up to four pages |
| Time a person needs from scratch | **60 hours** (three estimates: 58, 60, 70) |
| Left for a person after the AI | **68 minutes**, so 98.1% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 66 minutes, 68 minutes, 68 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 1 hour 45 minutes, in 2 goes: the first was cut off after 70 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **WORK ORDER WO-26-0388**  
> **Queue:** IS / Database  
> **Opened:** Mon 14 Sept 2026, 4:38 pm  
> **Requested by:** Rachel Martin, Information Systems Manager, Sunkhaze Wood Marketing Cooperative, Bangor  
> **Needed by:** Tue 22 Sept  
> **Subject:** Build the YardTicket production database
>
> Between meetings so this is quick. All four yards go live on YardTicket October 5 and we still don't have a real database under it. Marvin started one, then got pulled onto the infrastructure team. His draft is in the folder. Use what you like, bin the rest.
>
> I need the production database designed and built, ready for Tunde to point the app at. Tunde wrote up what the departments need and the calls the app already makes, so keep those names. The departments don't all agree with each other. Read the email thread, decide, and tell me what you decided. I'm not holding another meeting.
>
> Load the pilot data into it too. Then run the close for week ending August 29. Winona did that week by hand and will hold your figures against hers before she signs off.
>
> Please attach to this ticket:
>
> 1. **build.sql**: one script, runs start to finish with psql on an empty PostgreSQL 16 database.
> 2. **load.sql**, plus any data files it reads: loads the pilot tickets and office records into the built database.
> 3. **exceptions.csv**: every pilot ticket that didn't go in as a normal payable ticket, or that went in but won't be paid on the August 29 close when it otherwise should have been. One line each, with the reason and who has to sort it out.
> 4. **first_close.csv**: the August 29 statements. Statement number, party number, name, amount.
> 5. **design_memo.docx**, four pages at most, to me with a copy to Tunde. What you decided and why, especially where you've said no to somebody. Anything Tunde has to change on his side. How it holds up at seven years of loads, with numbers you measured and not guesses.
>
> Assume I'll read the first page and Tunde will read the rest. No passwords in the scripts, infrastructure sets those.
>
> Rachel

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FW\_yardticket\_odds\_and\_ends.eml](inputs/FW_yardticket_odds_and_ends.eml) · email, 3 KB
- [app\_db\_interface.md](inputs/app_db_interface.md) · text, 3 KB
- [mweber\_draft\_schema\_v3.sql](inputs/mweber_draft_schema_v3.sql) · SQL code, 5 KB
- [office\_records\_2026-09-11.xlsx](inputs/office_records_2026-09-11.xlsx) · Excel workbook, 24 KB
- [server\_and\_pooler.txt](inputs/server_and_pooler.txt) · text, 2 KB
- [sync\_gateway\_2026-08.csv](inputs/sync_gateway_2026-08.csv) · CSV table, 42 KB
- [ticket\_lines.csv](inputs/ticket_lines.csv) · CSV table, 2.2 MB
- [tickets.csv](inputs/tickets.csv) · CSV table, 88 KB
- [workload\_and\_volumes.xlsx](inputs/workload_and_volumes.xlsx) · Excel workbook, 8 KB
- [yardticket\_db\_requirements\_v1.3.docx](inputs/yardticket_db_requirements_v1.3.docx) · Word document, 39 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [build.sql](output/build.sql) · SQL code, 57 KB
- [data/contracts.csv](output/data/contracts.csv) · CSV table, 1 KB
- [data/forester\_agreements.csv](output/data/forester_agreements.csv) · CSV table, 1 KB
- [data/lot\_owners.csv](output/data/lot_owners.csv) · CSV table, 1 KB
- [data/parties.csv](output/data/parties.csv) · CSV table, 2 KB
- [data/prices.csv](output/data/prices.csv) · CSV table, 17 KB
- [data/ticket\_lines.csv](output/data/ticket_lines.csv) · CSV table, 2.2 MB
- [data/tickets.csv](output/data/tickets.csv) · CSV table, 88 KB
- [design\_memo.docx](output/design_memo.docx) · Word document, 43 KB
- [exceptions.csv](output/exceptions.csv) · CSV table, 19 KB
- [first\_close.csv](output/first_close.csv) · CSV table, 1 KB
- [load.sql](output/load.sql) · SQL code, 6 KB

design\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="design_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="design_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Rachel,
>
> The YardTicket database is built, the pilot data loads into it, and I ran the August 29 close on a test copy. Nothing has been installed on db-bgr-02. Tunde can connect the app once he makes one portal change, below.
>
> **August 29 close:** 27 statements, S2026-000872 to S2026-000898, \$219,424.19 for 117 loads. A separate calculation outside the database gave every party the same amount. Another 20 loads scaled that week are unpaid until someone fixes the problem holding them.
>
> **Where I said no**
> - **Winona, refusing loads over a contract's volume:** the load is recorded and held, and can't be paid until an amendment is signed. A refused ticket would block every ticket behind it at the station.
> - **Randy, overnight portal summary:** live pages are fast enough. With seven years of loads, the largest owner's pages came back in under 0.3 seconds.
> - **Randy's promise to Floyd Dubois:** true for money, but he and the trust both see every load off the lot they share.
>
> **What has to happen**
> 1. **Tunde, by September 25:** each portal page must run inside one transaction. If he misses a page it comes up blank; it never shows another member's figures.
> 2. **Winona:** run and check the August 29 close on production before anyone fixes the held loads, or her figures won't match mine. If they differ, look first at nine loads that arrived late.
> 3. **Ann:** find out who has owned the missing 1/6 of lot L-158 since August 16. She also needs to key contract C-26-035 and get amendments signed for C-25-088 and C-26-019.
> 4. **Winona, after that close:** choose between the two logging prices on C-26-027.
> 5. **Brandon:** check the paper for ticket MIL-02086, which arrived in two versions.
> 6. **Before October 5:**
>    - Ann and Winona: records for all the other contracts, including volume already delivered on each.
>    - Tunde: pilot tickets received after September 5.
>    - Infrastructure: passwords and one nightly job.
>
> I had no copy of PgBouncer (the connection pooler), so Tunde should try a portal page through it before go-live. The speed tests used made-up loads on a smaller machine than yours.
>
> `output/` already held drafts of everything except the memo. I rechecked them, fixed four faults in `build.sql`, and wrote the memo, which runs three pages.
>
> Files are in `/work/output`:
> - build.sql
> - load.sql (keep the `data` folder beside it)
> - exceptions.csv
> - first_close.csv
> - design_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I built and loaded it from scratch, and the August 29 close matched the submitted statements exactly. The clean-up fault cannot matter until 2033 and can be fixed any time; the wording slips change nobody's decisions.
- **Nothing** (the middle answer). I ran it: the database builds, loads and reproduces the August 29 payments exactly, and the access rules I tried held. The clean-up fault cannot bite until 2033, and the memo slips change no payment or decision.
- **Nothing**. I built it, loaded it and ran the close; all 27 statements matched the file. The clean-up fault cannot appear before 2033 and clears itself. The wrong view name, early date and miscount change nothing anyone does.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **66 minutes**
  - Change the nightly removal in build.sql to follow the whole chain of linked statements, keeping any that a kept one refers to, then test it with back-to-back cancellations. (60 minutes)
  - Correct the memo's audit paragraph to give Power BI the names report.statement\_audit and report.ticket\_logs, then check that the reporting login can open both. (6 minutes)
- **68 minutes** (counts)
  - Change the nightly clean-up in build.sql so any statement that a kept statement refers back to is also kept, however long the chain, then test with back-to-back cancellations. (60 minutes)
  - Correct the memo's audit paragraph to give Power BI users the names report.statement\_audit and report.ticket\_logs, after checking that the reporting login opens both. (8 minutes)
- **68 minutes**
  - Change the nightly removal in build.sql so it keeps any old statement that a kept statement still refers to, following the whole chain, then test with back-to-back cancellations. (60 minutes)
  - Correct the sentence in the memo to name report.statement\_audit and report.ticket\_logs as the views Power BI reads, and check that its login opens both. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The nightly job that removes records after seven years crashes when the same payee has paid loads cancelled in back-to-back weeks. It then removes nothing that night. It should keep, or delete together, statements that refer to each other. *(does not work)*
2. The memo says Power BI can read office.statement\_audit and office.ticket\_logs, so auditors need no IT help. That login is refused on both. The working copies are report.statement\_audit and report.ticket\_logs, which the memo never mentions. *(fact or figure)*

Slips that would do no harm:

1. The covering message tells Tunde to have the portal change working by September 25. His own note says he only needs to be told by then; the change itself is needed for the October 5 go-live. The memo has this right. *(fact or figure)*
2. The memo says 15 pilot tickets came back under new references after tablets were rebuilt. The log shows 16; the count leaves out MIL-02086, whose second version had different contents. *(fact or figure)*

The verdict: The database builds, loads and pays the August 29 week correctly to the cent, with clear decisions and exceptions. However, the seven-year clean-up job can crash, and the memo sends auditors to two views their login cannot open.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | The database builds, loads and closes first time, pays the right amounts, and keeps members' figures apart behind the shared connection pool. | The database builds, loads and closes first time, pays to the cent, and holds every doubtful load with a named person to fix it. | The database builds, loads and closes August 29 exactly as stated, while catching the pooling, over-volume, ownership and duplicate-price traps in the files. |
| What holds it back | The seven-year removal job can crash on back-to-back cancelled loads, and the memo sends auditors to two views their login cannot open. | The nightly seven-year removal job can crash on back-to-back cancelled loads, and the memo gives auditors the wrong names for two reporting views. | The nightly seven-year removal job can crash on back-to-back cancelled loads, and the memo gives auditors view names their login cannot open. |
| Why this grade | I ran it: it built cleanly and the close matched its 27 statements to the cent. Decisions are sound and clearly explained. The removal fault cannot bite for years, and the wrong view names are a quick correction. | I ran it: it built cleanly and reproduced all 27 statements exactly. It settles the departments' conflicts sensibly and catches the risk of members seeing each other's figures. The removal fault cannot bite for years and is easily fixed. | I ran it: it built cleanly, paid 27 statements totalling \$219,424.19, and a second close did nothing. Decisions are sound and clearly explained. The removal fault cannot bite for seven years, and the wrong names are quickly corrected. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran build.sql then load.sql as a non-superuser yt\_deploy on an empty PostgreSQL 16 database: both finished clean (630 accepted, 15 duplicate, 14 held, 1 review).
- Ran the Aug 29 close as office\_app: 27 statements, 117 loads, \$219,424.19, identical to first\_close.csv; second click returned 0.
- Recalculated the close independently in Python from inputs/: every party's amount matches to the cent, and so do the 20 missed loads, the volumes and the nine late loads.
- Checked all 52 rows of exceptions.csv against tickets.csv and ticket\_lines.csv: tickets, dates, contracts, net BF and reasons are right, including the six species differences on MIL-02086.
- Sent post\_ticket repeats, rebuilt refs, mismatches, unknown contract or trucker, malformed messages and a new-season number: all got one of the four statuses, with no errors.
- Posted 46 loads at once on one contract with three simultaneous closes: volume stopped at the cap, duplicates were caught, closes returned 27/0/0, and no statement number was missing.
- Portal logins: blank without a transaction; owners, co-owners, contractors, truckers and foresters saw only what section 6 allows. Direct table access and TIN reads were refused for station, portal and reporting.
- Office fixes (owner added, contract keyed, price deleted, amendment, review settled, void of a paid ticket) all worked; the next close reversed the voided load and continued the numbering.
- Built about 594,600 synthetic loads: newest-50 under 20 ms, lot volume 240 ms for the largest owner, close 1.8 s. The memo's speed claims are credible.
- Ran yt.nightly() over old statements with voids in consecutive weeks: it fails with a foreign key error.
- Queried the two audit views the memo names as report\_ro: permission denied.

Inspector 2:

- Ran build.sql and load.sql as yt\_deploy (no superuser) on an empty PostgreSQL 16 database: both finish cleanly; 630 accepted, 15 duplicate, 14 held, 1 review.
- Recalculated the Aug 29 close in separate Python code from inputs/: 27 statements, 117 loads, \$219,424.19; every party's amount matches first\_close.csv, as does the database's own close.
- Rebuilt the exceptions list independently: all 52 tickets match with none missing or extra; 20 loads missed on Aug 29 (7, 7, 4 and 2); dates, volumes and reasons agree.
- Checked memo figures: 24 tickets change day in UTC, 223.845 and 153.040 MBF delivered, late loads \$8,650.77 and \$6,735.67. All correct.
- Sent about 35 good, repeated, conflicting and malformed messages to post\_ticket: each got one of the four answers and none raised an error.
- Voided a paid load, amended a contract, keyed the missing owner, price and contract, then closed the next week: take-backs were exact, holds released in order, no statement number missing.
- Compared portal.my\_tickets with the section 6 rules for all 31 parties: exact match. Statement lines showed own payments only, or the client's stumpage for foresters. With no transaction the page is empty.
- Ran concurrent posting from several stations, a double-clicked close, and voids and office edits together: no errors, no deadlocks, no load held or released wrongly, second close returned 0.
- Tried forbidden reads and changes as all four application logins: all were refused, and TINs were visible to office\_app only.
- Filled a copy with about 600,000 loads: newest 50 tickets took 9 ms or less for the largest owner, the largest forester and a small owner; one season of lot volume took 177 ms for the largest owner.
- Ran yt.nightly on records moved back seven years: it removed old statements and tickets, and the missing count stayed at zero.
- Queried the two audit views the memo names as report\_ro: permission denied for schema office.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All figures below were worked out twice, once in PostgreSQL 16 and once in a separate Python program, and agree.
   - The work **does not give this**: A note on how the figures were worked out, not an answer
2. FIRST CLOSE. 117 tickets paid, 27 statements, S2026-000872 to S2026-000898 in party number order. Stumpage 99,208.17, logging 86,026.42, trucking 34,189.60, total 219,424.19. By party: 1001 Passadumkeag Heritage 12,806.30; 1002 Floyd Dubois 3,848.73; 1003 Dubois Family Trust 5,388.53; 1004 Cold Stream Pond 12,345.98; 1005 Sebec Ridge 8,666.62; 1006 Olamon Stream 956.01; 1007 Birch Point 7,192.32; 1008 Third Branch 3,057.66; 1009 Schoodic View 9,161.46; 1010 Great Works 4,922.82; 1011 Nahma Acres 10,506.15; 1013 Mattamiscon 4,938.74; 1014 Upper Cross 7,912.58; 1015 Hathorn Brook No. 1 2,044.38; 1016 Hathorn Brook No. 2 2,044.22; 1017 Hathorn Brook No. 3 2,044.22; 1018 Machias Headwaters 5,736.54; 1019 Ragged Mountain 1,528.64; 1031 Alder Stream 11,247.78; 1032 Burnt Land 20,896.87; 1033 Hardscrabble 23,006.14; 1034 Squa Pan 12,059.10; 1035 Two Rivers 18,677.52; 1051 Pea Cove 4,735.30; 1052 Stud Mill Road 4,420.54; 1053 Northern Tier 4,582.22; 1054 Black Cap 14,696.82. Party 1012 (Boyd Lake Trust) gets no statement because all its loads that week are waiting.
   - The work **agrees**
3. WHAT A WRONG TOTAL USUALLY MEANS. 213,169.10: scale dates taken in UTC instead of Bangor time. 212,460.88: yard + number used without the season. 225,725.37: over-volume loads paid. 244,131.30: resent tickets paid again. 217,769.52: contract volume used up in scale order instead of arrival order. 219,423.53: half cents rounded to even. Total right but 1006 missing and 1010 at 5,878.83: the current owner was paid instead of the owner on the scale date.
   - The work **does not give this**: Diagnostic list only; the submitted total matches none of the wrong ones
4. PILOT LOAD. tickets.csv has 660 rows. 630 accepted, 12 held, 15 duplicates, 3 review. 436 of the accepted tickets were already paid on paper. They must be loaded but never paid.
   - The work **differs, and the work is right**: Two unkeyed-contract loads answered held, not review (14 held, 1 review). The interface allows it and both stay unpaid.
5. EXCEPTIONS (44 lines).<br>Resent copies, 15, drop them (nobody, or yard operations to note): LIN 01271, 01290, 01301, 01325, 01249, 01348, 01453, 01462; MIL 02108, 02157, 02199, 02236, 02248, 02269, 02302. The eight from LIN are copies of tickets already paid on paper.<br>Second version differs, 1: MIL 02086 on C-26-015. Six logs changed from red spruce (RS) to fir (BF). The first version stands and is paid. Brandon Arnold checks the paper.<br>Unknown contract C-26-035, 2: ASH 01196 and ASH 01272. Ann Stephens keys the contract.<br>Over contract volume, 12 (Ann Stephens, amendment). C-25-088, authorised 189 MBF: MIL 02541, 02580, 02617, 02139, 02680, 02883, 02958, 02990, 03003. C-26-019, authorised 139 MBF: LIN 02236, 02261, 02279. Four of these (MIL 02541, 02580, 02617, 02139) were scaled by August 29. MIL 02139 was scaled August 27 but arrived August 31, after the limit was passed, so it is held.<br>Two logging prices from August 24 for RS SAW on C-26-027 (155.25 and 157.75), 7 (Winona Taylor): LIN 01664, 01644, 01879, 01925, 01958; MIL 02302, 02210. Nobody may pick a price.<br>Deed interests on lot L-158 come to 5/6 after August 15 because the 1/6 owner left with no successor recorded, 7 (Ann Stephens): DOV 01395, 01419, 01586, 01604, 01767, 01755, 01828.<br>Eight more tickets scaled after August 29 also wait for these last two reasons (four each). Listing them is fine.<br>Lot L-174 is NOT an exception. Its percents add to 99.99 but its deed interests are 1/3 each.
   - The work **agrees**
6. REUSED NUMBERS, both tickets must be on file: LIN 01415, 01644, 02052, 02286; MIL 01826, 02074, 02342, 02767; DOV 01378, 01734.
   - The work **agrees**
7. PORTAL COUNTS after the load and the August 29 close, as portal\_app inside one transaction. Party: tickets / statement lines / sum of lines.<br>1001: 135 / 63 / 12,806.30. 1002: 33 / 28 / 3,848.73. 1003: 33 / 28 / 5,388.53. 1006: 23 / 4 / 956.01. 1010: 12 / 24 / 4,922.82. 1031: 122 / 57 / 11,247.78. 1033: 165 / 153 / 23,006.14. 1051: 100 / 59 / 4,735.30. 1071: 166 / 116 / 18,217.70. 1072: 83 / 75 / 12,755.22. 1073: 86 / 62 / 13,649.12. No viewer: 0 and no error.<br>These assume one statement line per ticket, species, product, kind of payment and payee. If lines are grouped differently, compare the sums. Forester counts assume the computer's date is September 12, 2026 or later.
   - The work **agrees**
8. QUICK CHECKS if PostgreSQL 16 is to hand. Run build.sql then load.sql on an empty database.<br>(1) As portal\_app: BEGIN; SELECT yt.set\_viewer(1006); SELECT count(\*) FROM portal.my\_tickets; COMMIT; gives 23. Run the count again after COMMIT: it must give 0.<br>(2) As portal\_app: SELECT yt.close\_week('2026-09-05','x'); must be refused.<br>(3) As office\_app, BEGIN; SELECT yt.close\_week('2026-09-05','x'); ROLLBACK; then run it again for real. It makes 26 statements starting at S2026-000899, total 112,508.90. Calling it once more returns 0. If numbers start at 000925, they come from a sequence.<br>(4) Void any ticket paid on August 29 before closing September 5. The September 5 total falls by exactly what that ticket paid.<br>(5) As station\_app, post a ticket on contract C-99-999. It must answer 'review', with no error.<br>(6) In two sessions, post loads on one contract that fit singly but not together, leaving the first uncommitted. The second must wait, then answer 'held'.<br>Without PostgreSQL, read the named function or view in build.sql for the features each criterion describes.
   - The work **differs, and the work is right**: Only check 5 differs: an unknown contract answers held, without error. No source file requires review.
9. SEVEN-YEAR SIZE. 72,000 loads a year growing 4% gives about 569,000 tickets, and at 62 logs a load about 35 million log lines. Flat growth gives 504,000 and 31 million. Expect single-digit gigabytes, comfortable on a 32 GB server. Answers of 2 to 12 GB are fine.
   - The work **agrees**
10. PERFORMANCE. A trial with 500,000 tickets showed why both ends must be tested. A view that asks 'owner OR contractor OR trucker OR forester' for each ticket took 2 ms for the largest owner but 612 ms for an owner with 23 old loads. A view that first gathers all the viewer's tickets took 2 ms for a small viewer but 485 ms for the largest owner and 1,255 ms for the largest forester. One access row per ticket and viewer, written at posting (and when an agreement is signed), indexed by viewer and scale date, with the agreement still checked live, took 233, 105 and under 1 ms. Other designs that meet 300 ms for all three are equally good. Times vary by machine, so credit honest measurements.
   - The work **agrees**
11. ACCEPTABLE ALTERNATIVES. Any table names behind the fixed interface. Row security policies or filtered views. Prices stored with date ranges and an overlap constraint, or by start date alone. Deed interests as fractions or high-precision numbers with a tolerance, if the cents come out as listed.
   - The work **does not give this**: A list of acceptable designs, not an answer

</details>

<details>
<summary>Complications built into the files</summary>

- Ticket numbers restart each season, and re-imaged tablets resend tickets under a new client\_ref. (Requirements section 3 with tickets.csv.) Neither client\_ref nor yard + number is enough. The professional enforces yard + season + number as well as client\_ref, with season from Bangor time.
- Winona demands that over-volume loads be refused, and Marvin's draft does so with an error. (Email, draft, requirements section 3 and the queue rule in app\_db\_interface.md.) An error blocks every later load from that yard, and the wood is already on the ground. The professional records the load as held, blocks payment, and tells Winona.
- The portal runs set\_viewer with autocommit on, through a pooler in transaction mode. (app\_db\_interface.md with server\_and\_pooler.txt.) A session setting leaks to the next user, and a transaction setting is gone before the next query. The professional makes it transaction-only and tells Tunde to wrap each page request in one transaction.
- Monthly partitions in the draft look sensible for seven-year removal. But PostgreSQL then requires the scale time in every unique key, which breaks the protection against duplicates. The professional drops them, since the volume does not need them, and plans removal another way.
- The portal list must be fast for both a giant owner and a tiny one. (workload\_and\_volumes.xlsx.) The two obvious view designs each fail at one end, and testing with one viewer hides it. The professional loads seven years of made-up tickets and times all three kinds of viewer.
- Auditors need statement numbers with no gaps, while a sequence loses numbers whenever a close fails. (Email and expert knowledge.) The professional numbers from a locked counter inside the close, which also stops a double click from paying twice.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | first\_close.csv shows the right August 29 statements. | 27 statements numbered S2026-000872 to S2026-000898 in party number order, totalling \$219,424.19, with each party's amount matching the list in 'answers'. |
| c2 | 6 | exceptions.csv lists the right pilot tickets with reason and who must act. | 44 lines: 15 resent copies, 1 second version that differs (MIL 02086), 2 on unknown contract C-26-035, 12 over contract volume, 7 with two prices the same day (Winona Taylor), 7 where deed interests total only 5/6 (Ann Stephens). Extra lines for loads scaled after August 29 are fine. |
| c3 | 7 | The database tells a resent ticket from a genuinely different ticket with the same number. | Two database-enforced unique rules: client\_ref, and yard + season + ticket number. Season is taken from the Bangor scale date. After loading there are 642 tickets on file (630 accepted, 12 held), and both tickets of all 10 reused numbers are present, including LIN 02286 (April 30 evening and September 4). |
| c4 | 7 | A problem ticket is saved and answered 'review', never answered with an error. | post\_ticket saves the full incoming ticket in a review or intake table and returns 'review' both for an unknown contract and for a second version that differs. The comparison ignores client\_ref, attempt, sent\_at, app\_version and queue\_depth, so a plain resend returns 'duplicate'. Other bad data is also caught and saved. |
| c5 | 7 | Loads over contract volume are recorded as held, and the memo tells Winona no. | The load is stored with status 'held', counts toward volume, is left out of the close and shows in waiting\_tickets. The memo says outright that the refusal Winona asked for is not being built, because the wood is already on the ground and an error would stop the yard's whole queue, and that nothing over volume can be paid. |
| c6 | 6 | Two loads posted at the same moment cannot both slip under the contract volume. | post\_ticket locks or atomically updates one row per contract (a running used-volume figure, SELECT ... FOR UPDATE on the contract, a per-contract transaction advisory lock, or serializable with retry) before deciding accepted or held. |
| c7 | 9 | The viewer's identity cannot carry over between portal users sharing pooled connections. | set\_viewer sets the value for the current transaction only (set\_config(..., true) or SET LOCAL). The memo tells Tunde he must wrap set\_viewer and the page's queries in one explicit transaction, because the portal runs autocommit through a transaction-mode pooler. With no viewer set, views return nothing without an error. A separate session-mode pool for the portal, reset between users and sized for 600 sessions, is an acceptable alternative. |
| c8 | 8 | Each portal viewer sees exactly the tickets and statement lines they should. | Logged in as portal\_app, the counts match the viewer table in 'answers' (for example 1006 sees 23 tickets, 1010 sees 12, 1071 sees 166). The views do not quietly skip the row rules: they either use security\_invoker with policies on the tables, or filter by viewer themselves with security\_barrier and give portal\_app no rights on the tables. |
| c9 | 6 | Each login can do only its own job. | EXECUTE is revoked from PUBLIC, so portal\_app and station\_app cannot run close\_week or void\_ticket. Functions that run with the owner's rights (SECURITY DEFINER) fix their search\_path. No application login can update or delete tickets, log lines or statements. TIN and bank details are out of reach of station\_app, portal\_app and report\_ro. |
| c10 | 7 | Monthly partitioning from Marvin's draft is dropped, or made safe, for the right reason. | Tickets are not split by month. The memo explains that PostgreSQL needs the partition column in every unique key, so the rules that stop double payment could not be enforced, and that about 0.57 million tickets and 35 million log lines over seven years do not need it. It says how seven-year removal will work instead. Partitioning only the log lines, or splitting by season with a separate unpartitioned key table, is acceptable if explained. |
| c11 | 9 | The portal ticket list was measured at seven-year volume for large and small viewers. | The memo gives measured times on roughly 500,000 or more tickets for three viewers: an owner with about 22% of loads, a forester with about 11%, and an owner with about 30 old loads. All are 300 ms or better. The design has an index that starts with the viewing party, then scale date. |
| c12 | 7 | Statement numbers have no gaps and a double click on Close cannot pay twice. | Numbers come from a locked counter row (or the last number read under a lock) inside the close, not from a sequence, serial or identity column, which lose numbers when a close fails. Numbering restarts each year by week-ending date. One close per week is enforced by a unique rule, and a second call returns 0. |
| c13 | 6 | Voiding a paid ticket makes the next close take back exactly what was paid. | Each statement line stores its payee, price, volume and amount. The next close copies those lines as negatives once only, without recalculating from current prices or owners. Tickets paid on paper are never reversed. A close works from one fixed set of tickets, so one arriving mid-close is not marked paid without being paid. |
| c14 | 5 | Randy's overnight summary for the portal is answered with a sound reason. | The memo declines to point the portal straight at an overnight summary. Reasons: row security cannot be applied to a materialized view, so it would show everyone's figures, or an ended forester agreement would still show. It offers a fast alternative, such as volumes per ticket, species and product saved at posting. A summary hidden behind a filtered view with live agreement checks is acceptable. |

Fatal mistakes:

- build.sql stops with an error on an empty PostgreSQL 16 database, so nothing can be loaded or tested.
- A portal viewer can see another party's payments through the portal views as delivered.
- The close pays the same load twice, or pays loads that Accounting already paid on paper.
- Ordinary over-volume or resent tickets make post\_ticket raise an error, which stops the yard's queue.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
