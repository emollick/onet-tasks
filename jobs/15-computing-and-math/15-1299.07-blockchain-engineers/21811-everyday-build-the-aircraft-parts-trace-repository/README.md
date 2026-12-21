# Build the aircraft parts trace repository

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Blockchain Engineers](../README.md) › everyday assignment for O\*NET task 21811

> **O\*NET task:** Design and implement data repositories to integrate data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design and load a SQLite database that joins blockchain parts-pedigree events with inventory, scanned-document and wallet records, plus a rerunnable loader, views and a one-page operating guide. |
|:---|:---|
| Employer (invented) | Estrella Aero Material, Inc., Phoenix, AZ |
| To hand over | Zip with SQLite database, SQL schema, Python loader and one-page README |
| Time a person needs from scratch | **26 hours** (three estimates: 22, 26, 26) |
| Left for a person after the AI | **85 minutes**, so 94.6% of a person's time is saved (three judges: nothing, nothing, 50 minutes; three more on the confirmed mistakes: 65 minutes, 85 minutes, 85 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Caleb Welch, Blockchain Engineer  
> **From:** Sergio Ortiz, Director of Operations  
> **Date:** Thursday, December 10, 2026  
> **Re:** Parts trace repository, first build
>
> Caleb,
>
> Quality, Records and Sales have signed off on what they need. Build it.
>
> One SQLite database that pulls together the pedigree contract's event logs, the ERP inventory, the scan index and the wallet list, so anyone here can look up a part and see who holds title, what our stock line says and whether the paper on chain is the paper in our files. Emma's requirements document has the sources, matching rules, views and exception codes. Follow it. Table design is your call.
>
> Last night's drop is attached: both chain pulls to date, the ERP and scan exports, Mason's wallet list, and the contract interface and ABI.
>
> Send me one zip with:
>
> - `schema.sql`: tables, keys, indexes and views
> - `load.py`: builds the database from a drop folder and takes the new files each Wednesday night
> - `trace.db`: loaded with everything attached
> - `README.md`: one page for Jack Cox, who will schedule it. How to run it, what a good run looks like, what to do if one fails. Include a short table-by-table description so Emma's people can find their way around.
>
> Jack's server has Python 3 and openpyxl, nothing else, and no route out. If a file is bad, the load should stop and leave the last good database alone.
>
> Emma starts working the exceptions view next Thursday, the 17th, so it has to be right, not just running. I need the zip by end of day Wednesday.
>
> No front end. No write-back to the chain or the ERP.
>
> Sergio

Files that came with it ([all of them as text](inputs-as-text.md)):

- [IPartPedigree.sol](inputs/IPartPedigree.sol) · SOL file, 4 KB
- [PartPedigree.abi.json](inputs/PartPedigree.abi.json) · JSON data, 8 KB
- [chain\_logs\_2026-12-02.json](inputs/chain_logs_2026-12-02.json) · JSON data, 1.6 MB
- [chain\_logs\_2026-12-09.json](inputs/chain_logs_2026-12-09.json) · JSON data, 65 KB
- [erp\_inventory\_2026-12-09.csv](inputs/erp_inventory_2026-12-09.csv) · CSV table, 33 KB
- [repository\_requirements.docx](inputs/repository_requirements.docx) · Word document, 39 KB
- [scan\_index\_2026-12-09.csv](inputs/scan_index_2026-12-09.csv) · CSV table, 60 KB
- [wallets.xlsx](inputs/wallets.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [parts\_trace.zip](output/parts_trace.zip) · ZIP archive, 590 KB

Covering note. The graders had it too.

> Sergio,
>
> The build is done: `parts_trace.zip` has `schema.sql`, `load.py`, `trace.db` and Jack's one-page `README.md`. The database is loaded with everything you attached: 254 parts on chain, 172 of them ours.
>
> I recalculated the exceptions list and the other four required views separately from the source files, and they matched. I also tried about 30 bad drops (cut-off files, a missing pull, a mistyped wallet). Each one stopped the load and left the old database unchanged. I tested on Linux with Python 3.11 to 3.13, not on Jack's server.
>
> **Exceptions as of December 9: 44**
>
> | Code | Rows | What stands out |
> |---|---|---|
> | NOT_REGISTERED | 9 | Two look like keying errors; see below. |
> | OWNER_MISMATCH | 5 | Four are parts we bought whose seller never moved title, one (SL103335) received back in April. The fifth, SL103418, is still RESERVED, but title went to High Plains on November 24. |
> | TRANSFER_PENDING | 6 | Four shipped December 8–9. SL103386 (October 30) and SL103419 (November 17) are overdue; title normally moves within four days. |
> | SCRAP_NOT_POSTED | 2 | SL103298 and SL103546. |
> | NO_STOCK_LINE | 3 | Two are the other half of those keying errors. |
> | NO_RELEASE_CERT | 6 | For five, the cert is in our files but was never anchored. For SL103344 I found none anywhere. |
> | HASH_NOT_IN_INDEX | 13 | For eight, the PDF we hold under that number was scanned after anchoring and is not the file on chain. The other five are other members' documents we never filed. |
>
> **For Emma and Mason**
> - **Serials:** SL103162 is keyed 04176, but our token says 04716. SL103176 is keyed 09484, but our token says 09844. I left both unmatched; someone should read the data plates.
> - **Wallets:** three parts we sold are now held by two addresses not on Mason's list. `part_current` shows them.
>
> **Before Thursday the 17th:** Jack needs to run the December 16 drop that night. Emma will then be working that list, not this one.
>
> **My choices**
> - The load stops if the chain, ERP and scan files carry different dates.
> - It stops if more than 10% of the ERP lines or scans disappear, or if one of our wallets drops off the list. Jack can override this.
> - I read scan times as Phoenix time.
> - I added four views to answer Emma's section 6 questions.
>
> **Before auditors get access in the spring:** unit cost is not in the database, but every customer's names and sales order numbers are. Decide then what each auditor may see.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 85 minutes | 2 | 0 |
| Without it | 20 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The database rebuilds identically from the supplied files, the 44 exceptions follow Emma's rules, and damaged files stop the load. A slightly short export still loads, but prints a clear warning and can be rerun.
- **20 minutes** (counts). The database is right: an independent rebuild gave the same 44 exceptions. But a scheduled load can accept an incomplete stock export, replace the good copy and fill Quality's list with false problems, which the request ruled out.
  - Make the weekly load stop when known stock or scan rows are missing, unless someone confirms it, then test that and say so in the README. (20 minutes)
- **20 minutes**. The database and all 44 exceptions check out, and reloading changes nothing. But a slightly incomplete weekly export would replace the good copy and report success, which the request ruled out. The fix is small.
  - Make the weekly load stop when known stock or scan rows vanish from an export, until someone confirms; update the instructions to say so, and retest. (20 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. A stock or scan export missing up to 10% of its known rows still loads as "LOAD OK" with only a warning, replacing the last good database and adding dozens of false exceptions. It should stop until someone confirms, and the README never mentions the 10% allowance. *(does not work)*

The verdict: The database is correct for the files supplied: every count and all 44 exceptions check out, and reruns change nothing. The weak point is the weekly load, which accepts exports missing up to a tenth of their rows and overwrites the good copy.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | The exceptions list follows every matching rule and explains each problem, even pairing likely serial-number typing errors with the orphaned token. | The exceptions list is right: all 44 rows matched an independent recount, and the detail text points staff to likely keying errors and unfiled certificates. | The exceptions list follows every agreed rule, and each row explains itself, even pointing out likely serial-number typing errors. |
| What holds it back | An ERP or scan export missing up to 10% of its rows still loads with only a warning, and the README omits that allowance. | An export missing up to 10% of its rows still loads with only a warning, adding false exceptions, and the README never states that allowance. | An export missing up to 10% of its known rows still replaces the good database with only a warning, and the README never states that allowance. |
| Why this grade | It rebuilds identically from the supplied files, answers every question asked and gives Quality a usable list. Bad files mostly stop the load. The gap on slightly short exports is real, but it prints a warning and is easily fixed. | It builds cleanly, reruns identically and gets every exception count right, with strong checks on damaged files. The short-export allowance is a real gap, but it prints a warning and most professionals would leave larger holes. | It rebuilt cleanly when run, reruns changed nothing, and the views and exceptions match the requirements. Its file checks exceed usual practice. The 10% missing-row allowance is a real gap, but it prints a warning and is easily tightened. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The database is right: my separate rebuild of the problem list from the source files matched all 44 rows. Loading works and repeats cleanly. The two gaps need unusual file mishaps, and lost rows do trigger a warning.
- **Nothing** (the middle answer). The database, views and problem list came out the same when I reran the load. Bad files generally stop it. The two gaps need unusual export mistakes, and missing rows still print a warning and before-and-after counts.
- **50 minutes**. The database and its 44 listed problems are sound today. But the request said a bad file must stop the load, and a slightly shortened or outdated file still replaces the good database, creating or hiding problems.
  - Make the loader stop when an inventory or scan export has lost rows, instead of only warning below 10%, then retest and update the instructions. (30 minutes)
  - Make the loader compare the pull time inside the blockchain file with the date in its name, and stop if an old file arrives under a new name. (20 minutes)

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **65 minutes**
  - Make the loader stop when any previously loaded row is missing, require expected row counts on a first build, then retest with shortened files and update the instructions. (45 minutes)
  - Make the loader compare the pull time inside the newest blockchain file, in Phoenix time, with its file name date, stop on a mismatch, then test and document it. (20 minutes)
- **85 minutes** (counts)
  - Make the loader stop when any previously loaded row is missing, check row totals against the source systems, including on a first build, then retest and update the instructions. (60 minutes)
  - Make the loader compare each blockchain file's internal pull time, in Phoenix time, with its file name date, stop on a mismatch, and add that message to the instructions. (25 minutes)
- **85 minutes**
  - Make the loader stop when previously loaded rows vanish or the export ends too early, add a row-count check for first builds, then test with shortened files and update the instructions. (60 minutes)
  - Make the loader convert the pull time inside each blockchain file to Phoenix date, stop if it differs from the file name's date, then test and add the message to the instructions. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. An inventory or scan export cut short at a line end, missing up to 10% of its rows, still loads as good and replaces the database. Losing 40 scan rows raised the problem list from 44 to 77. A first build has no such check. It should stop. *(does not work)*
2. Only the dates in file names are compared. Last week's blockchain file saved under this week's name loads as good, with no warning, so new sales and registrations would show as false problems. The loader should compare the pull time inside the file and stop. *(does not work)*

The verdict: The supplied database is right: all 44 exceptions and every count checked match the source files, and the notes are clear. The weekly loader, though, can accept a shortened or out-of-date file as good and overwrite the last good database.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | The exceptions list follows every matching rule, and each row explains the likely cause, so Quality can start working it straight away. | The exceptions list follows every matching rule, rebuilds identically from the source files, and explains each problem so Quality can act on it. | The exceptions list is right, rebuilds identically from the source files, and explains each problem in words Quality can act on. |
| What holds it back | An export missing up to 10% of its rows, or an old chain file saved under a new date, still loads as good. | An export missing up to a tenth of its rows, or an old chain file renamed to this week, still loads as good. | A scan or inventory export missing up to a tenth of its rows still replaces the good database, with only a warning. |
| Why this grade | The database rebuilds identically from the source files, every required view is there, and most bad files stop the load. Two kinds of bad file still get through, but most professionals would leave more gaps than that. | All four files work, the database is right today, and the loader stops on most bad files. Two bad-file cases still get through, but most professionals would leave more gaps and explain less. | Everything asked for is there, runs cleanly and gives a correct problem list with useful leads. Two bad-file cases slip through, one with a printed warning, but most professionals' loaders would check less. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote my own decoder for both chain pulls: 2,319 unique logs, 254 tokens and 172 ours. This matches trace.db.
- Built the section 5 exceptions independently from the source files: 44 rows, with the same code, stock line, token and document reference on every row.
- Compared all 254 part\_current rows field by field (holder, company, status, stock line, bin, lot, last event in Phoenix time): no differences.
- Checked document\_check (853 rows: reference, time, live or revoked, in index) and unanchored\_scans (19 rows): both match.
- Read part\_history, title\_history, sales\_title and teardown\_coverage for bought-back parts and unknown-wallet parts, and checked the five re-identified parts' ERP matching: correct.
- Checked the message's figures and named stock lines (dates, overdue transfers, keying errors, 8/5 hash split, 5/1 cert split, three parts at two unknown wallets): they hold.
- Rebuilt from inputs/ with load.py: every table and view equals the shipped trace.db. Running it again leaves the file byte-identical.
- Searched for unit cost: no cost column and no larger cost values found in trace.db.
- Simulated a December 16 drop with only the new chain pull in the folder: it loads correctly.
- Tried bad drops: truncated JSON, CSV cut mid-row, altered overlap log and missing first pull on a fresh build. All stop with the old database unchanged.
- Tried ERP and scan CSVs cut at a row boundary: the load reports LOAD OK and replaces the good database.

Inspector 2:

- Independently decoded both chain pulls and rebuilt the exceptions from the source files: 2,319 logs, 254 tokens, 172 ours, 44 exceptions. Every code, line, token and hash matches the exceptions view.
- Recalculated every row of part\_current (254) and document\_check (853), and the document IDs in unanchored\_scans (19): no differences.
- Rebuilt trace.db from nothing with the supplied load.py and schema.sql: every table and view is identical to the one handed in.
- Ran the same drop twice: contents unchanged.
- Simulated a proper December 16 pull with overlap and one new transfer, both with and without the old files in the folder: loaded correctly.
- Cut JSON, empty ERP file, blank status, missing first pull and an older drop: each stopped and left the database alone.
- ERP and scan exports cut short at a line end: both loaded and replaced the good database (see mistake 1).
- Last week's chain pull saved under this week's file name: loaded with LOAD OK and no warning (see mistake 2).
- Checked the message's claims on overdue transfers, revoked and unfiled certificates, unlisted wallets, keyed serials and the eight re-scanned PDFs: all hold.
- Searched a full dump of the database for unit cost: the column is not there, and no cost of four or more digits before the decimal point appears.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Event log load: 2,255 + 85 = 2,340 raw logs in the two pulls, 21 repeated in the 24-hour overlap, so 2,319 distinct logs keyed on transaction hash + log index (or block + log index). By event: DocumentAnchored 853, Transfer 712, StatusChanged 478, PartRegistered 254, RoleGranted 9, DocumentRevoked 6, PartReidentified 5, ApprovalForAll 2. part\_history therefore has 2,308 rows (the 11 RoleGranted/ApprovalForAll logs are kept but concern no token). A second run on the same files changes nothing.
   - The work **agrees**
2. part\_current has 254 rows, one per token. 172 are held by Estrella wallets (167 Inventory 2, 4 still on the retired Inventory 1, 1 on Receiving). Chain status of those 172: AsRemoved 70, InRepair 27, Serviceable 71, Scrapped 4. Tokens 17, 39 and 60 sit with wallets not on the list and show the address.
   - The work **agrees**
3. ERP load: 300 lines, 39 bulk (serial blank, N/A or LOT) and 261 serialized, making 256 distinct parts; five parts (C20633100-2/9281, 822-1338-003/CLN-45036, 3876210-4/6441, 810306-5/9452-848, 80-178-03/02066) have two lines, the later receipt being current. 14 lines match only after upper-casing and removing spaces; 5 tokens (55, 58, 82, 96, 152) match only on the re-identified part number. UNIT\_COST must not be in the database, including any raw staging table.
   - The work **agrees**
4. exceptions view, 44 rows. NOT\_REGISTERED 9: SL103131, SL103140, SL103162, SL103170, SL103171, SL103176, SL103221, SL103566, SL103569. OWNER\_MISMATCH 5: SL103335 (token 36), SL103418 (179), SL103507 (161), SL103537 (52), SL103572 (160). TRANSFER\_PENDING 6: SL103232, SL103240, SL103386, SL103411, SL103419, SL103493. SCRAP\_NOT\_POSTED 2: SL103298 (token 94), SL103546 (247). NO\_STOCK\_LINE 3: tokens 16, 42, 117. NO\_RELEASE\_CERT 6: SL103134, SL103222, SL103251, SL103344, SL103356, SL103479 (the last two had their certificate revoked and the replacement was scanned but never anchored).
   - The work **agrees**
5. HASH\_NOT\_IN\_INDEX 13 (token / reference): 16 D26-00021, 53 D26-00050, 55 D26-00054, 117 PRA-ARC-30503, 117 PRA-MCF-32497, 118 SVC-MCF-11840, 167 OKL-MCF-12635, 174 D26-00289, 176 D26-00291, 192 D26-00322, 194 D26-00323, 201 CNS-MCF-20656, 224 D26-00388. The eight D26 ones were rescanned after anchoring, so the same document ID is in the index under a different hash.
   - The work **agrees**
6. document\_check has 853 rows, 847 live and 6 revoked. The scan index has 464 rows but 460 distinct hashes (four certificates filed under two stock lines), so a careless join on hash adds rows. Index hashes are upper case without 0x; chain hashes are lower case with 0x.
   - The work **agrees**
7. unanchored\_scans has 19 rows: D26-00021, 00050, 00054, 00065, 00066, 00068, 00072, 00107, 00149, 00169, 00289, 00291, 00322, 00323, 00329, 00388, 00406, 00463, 00464.
   - The work **agrees**
8. Two pairs behind the exceptions are digit transpositions at registration: token 16 is serial 04716 against SL103162 serial 04176 (3214552-7), and token 42 is 09844 against SL103176 serial 09484 (65C31007-12). Each rightly appears once as NOT\_REGISTERED and once as NO\_STOCK\_LINE; pointing out the link is a plus, silently merging them is wrong.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
