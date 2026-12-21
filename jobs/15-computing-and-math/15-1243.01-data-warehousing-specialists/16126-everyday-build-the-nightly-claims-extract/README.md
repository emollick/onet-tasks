# Build the nightly claims extract

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Warehousing Specialists](../README.md) › everyday assignment for O\*NET task 16126

> **O\*NET task:** Develop and implement data extraction procedures from other systems, such as administration, billing, or claims.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the nightly program that pulls claims data from an insurer's claims system into warehouse landing files, then run it for two nights and tie the results out. |
|:---|:---|
| Employer (invented) | Loup & Platte Farmers Mutual Insurance Company, Grand Island, NE |
| To hand over | Zip with Python extract program, updated config file, landing files for two nights and state file |
| Time a person needs from scratch | **9 hours** (three estimates: 8, 9, 9) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Claims into the warehouse: notes from Thursday, June 11, 2026**
>
> Marilyn King, Samir Williamson, Arjun Friedman and me. Typed up by Janet Carter, Loup & Platte Farmers Mutual, jcarter@loupplattemutual.com
>
> - Monday night's hail has Marilyn's team taking 30 to 40 new claims a day. She would love to stop building her reports by hand.
> - The nightly ClaimTrail copies are arriving safely. We kept June 9 and June 10 for you.
> - Samir's load jobs for claims are built and waiting for files. His landing layout is final.
> - Arjun will add the job to the scheduler, right after billing.
>
> **Action item (yours, and thank you for taking it on!): build the nightly claims extract.**
>
> Please write `extract_claims.py`, which reads the ClaimTrail copy and writes the claims landing files in Samir's layout. Make it a sister to `extract_billing.py`: same command line, config, logging and control file habits, so that Arjun can run it the same way. Then run it for real, June 9 as the FULL and June 10 as the first INCR.
>
> Marilyn ran her Claims Position report from each copy. June 9 should agree with your full files, and June 10 should agree once the second night is applied on top of the first. Please check both before you send anything.
>
> What we need back, in one zip:
>
> - `extract_claims.py`
> - `etl_config.ini` with the claims section added
> - the landing files from both runs, control files included
> - the state file as it stands after June 10, so the next night can carry on from there
>
> A line or two in your reply saying how the figures tied out is plenty. Samir would like to load on Monday the 15th, so Friday end of day would be wonderful.
>
> Everything is in the inputs folder. Thanks so much, all. This one will make a real difference to the claims folks.
>
> Janet

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ClaimTrail\_nightly\_copy\_guide.pdf](inputs/ClaimTrail_nightly_copy_guide.pdf) · PDF, 10 KB
- [claims\_20260609.db](inputs/claims_20260609.db) · SQLite database, 912 KB
- [claims\_20260610.db](inputs/claims_20260610.db) · SQLite database, 940 KB
- [claims\_landing\_layout.xlsx](inputs/claims_landing_layout.xlsx) · Excel workbook, 12 KB
- [claims\_position\_20260609.pdf](inputs/claims_position_20260609.pdf) · PDF, 2 KB
- [claims\_position\_20260610.pdf](inputs/claims_position_20260610.pdf) · PDF, 2 KB
- [etl\_config.ini](inputs/etl_config.ini) · INI file, 1 KB
- [extract\_billing.py](inputs/extract_billing.py) · Python code, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [claims\_extract\_20260609\_20260610.zip](output/claims_extract_20260609_20260610.zip) · ZIP archive, 209 KB

Covering note. The graders had it too.

> Janet, the claims extract is built and run for both nights, and both of Marilyn's reports agree to the penny. I checked by loading the landing files the way Samir's layout describes: the full, then the second night's upserts and deletes.
>
> | | June 9 (FULL) | June 10 (INCR applied on top) |
> |---|---|---|
> | Claims / open | 1,346 / 135 | 1,381 / 164 |
> | Net paid | 18,088,986.49 | 18,372,849.71 |
> | Recoveries | (196,431.68) | (198,616.18) |
> | Outstanding | 1,705,332.37 | 2,125,666.05 |
> | **Net incurred** | **19,597,887.18** | **20,299,899.58** |
> | Coverage lines / posted transactions | 1,788 / 5,971 | 1,834 / 6,085 |
>
> Every loss-year line agrees too. After the second night, every landed row and column matches the June 10 ClaimTrail copy.
>
> **Samir**
> - Load June 9 first, then June 10.
> - The June 10 delete file has 14 rows, and your load should skip 7 of them. Those 7 are training claim rows, held payments that were withdrawn, and one row deleted before the June 9 copy was taken. None of them ever reached the warehouse.
> - `created_at` in the control files reads December 11, 2026, because it comes from the clock on the machine I ran it on. Nothing else in the files depends on it.
>
> **Arjun**
> - It runs the same way as billing: `python extract_claims.py --date yyyymmdd`, with INCR as the default. I ran it on Python 3.11 but have not tried it on your Windows server.
> - It looks for the copies in `D:\DW\incoming\claimtrail`. They normally arrive by 12:15 a.m., so schedule it after that. If the copy is missing, incomplete or for the wrong date, the job exits 1 and writes no landing files.
> - Put `claims_state.json` in `D:\DW\state` before the first scheduled run. That run will pick up everything since June 10, including any nights missed in between.
>
> The zip unpacks in the same folder layout as `D:\DW`, with the script and config at the top. In the config I only added the `[claims]` section. Payee TINs and street addresses are never read from the copy, so they can't reach the files or the log.
>
> The zip is `output/claims_extract_20260609_20260610.zip`.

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

- **Nothing**. I re-ran the program and got the same files. Both nights match Marilyn's reports to the cent, every requested piece is there, and Samir's layout rules are followed, so it can be loaded and scheduled.
- **Nothing** (counts). I re-ran the program and got the same files. Both nights match Marilyn's reports to the cent, with every requested piece included, confidential data left out, and the next night ready to carry on.
- **Nothing**. I ran the program again and got the same files. Both nights match Marilyn's reports to the cent, every requested piece is in the zip, and confidential payee details stay out. It can be loaded on Monday.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The nightly claims extract is ready to load. Both nights match the Claims Position reports to the cent, re-runs give the same files, and confidential payee details stay out. Testing the program and its files turned up nothing wrong.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | about the same |
| Judgment | better | better | better |
| Clarity | about the same | about the same | better |
| Finish | better | better | better |
| What it does best | Both nights' files match Marilyn's reports to the cent, and the second night applied over the first exactly equals a fresh full extract. | Both nights' files, rebuilt and applied in order, match every line of Marilyn's two reports to the cent, including late check runs and deletions. | Both nights match Marilyn's reports to the cent, and applying the second night to the first reproduces the June 10 copy exactly. |
| What holds it back | No note saying how the figures tied out came with the zip, so the reader must check that for themselves. | The folder holds no note saying how the figures tied out, so the reader must take that from elsewhere or check it. | The folder holds no note saying how the figures tied out, which Janet asked for in the reply. |
| Why this grade | I re-ran the program and got the same files. Totals, counts and deletions all agree with the claims reports, confidential data stays out, and re-runs and failures are handled safely. Many professionals would miss one of these traps. | I ran the script again and got the same files, and both nights match the claims reports exactly. It follows the layout rules, stops on incomplete copies and repeats safely. Many professionals would miss at least one of these. | I reran the program and got the same files. Every total matched both reports. It handles late check runs, deletions, confidential fields and failed runs correctly, where many professionals would slip on at least one. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I ran the program again and got the same files. Both nights match the claims system and Marilyn's two reports to the penny. Everything asked for is in the zip, so it can be loaded and scheduled as is.
- **Nothing** (counts). I re-ran the program and got the same files. Both nights match Marilyn's report totals to the penny, the files follow Samir's layout, and everything requested is in the zip, ready to load.
- **Nothing**. I reran the program and got the same files. Loading both nights as the layout describes matches Marilyn's June 10 totals and the claims copy. Everything requested is in the zip and ready to load.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The claims extract runs, follows the agreed layout, and its files match both nightly copies and both Claims Position reports to the penny. Re-runs, bad-copy checks and the next night's run also worked when tested, and nothing was found wrong.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | better | better | better |
| What it does best | Both nights' files load to exactly Marilyn's report totals, and the second night applied on the first matches the June 10 copy row for row. | Both nights load cleanly and match Marilyn's reports to the penny on every loss-year line, including the late-stamped rows and deletes. | Both nights load to exactly match Marilyn's two reports on every loss-year line, and rerunning the script reproduces the same files. |
| What holds it back | The reply runs longer than the line or two requested, and control files carry a December creation time, which it openly explains. | The reply runs well past the line or two requested, and the control files carry a December creation date, which it does explain. | The reply runs longer than the line or two requested, and the script was not tried on the Windows server. |
| Why this grade | I reran the program and got identical files. Totals match both reports to the penny, the tricky late, deleted, training and held records are handled correctly, and reruns and failures are safe. Most professionals would miss something here. | I re-ran the script and got the same files. Both reports tie exactly, the traps in the source data are handled, failures leave nothing half-written, and Samir and Arjun get usable instructions. Most professionals would miss something here. | I reran it and loaded the files: every total matched both reports. It handles late-arriving changes, deletions, confidential fields and failed runs correctly, and warns the loader about skipped deletes. Many professionals would miss one of these. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Zip contents: the script, the config, all 8 landing files for each date (control files included) and the state file are there. The config differs from the input only by the added [claims] section.
- Ran extract\_claims.py on Python 3.11 and 3.13, June 9 FULL then June 10 INCR: the landing files match the submission byte for byte apart from created\_at in the control files. The state file was compared on the 3.13 run and is identical.
- Wrote my own rebuild of the expected tables from both copies. June 9 full, and June 10 after upserts and deletes, have no missing or extra rows. The only value differences are a trailing space left by the 250-character cut on loss\_desc, which the script trims (harmless).
- Loss-year lines and totals for claims, open, net paid, recoveries, outstanding and net incurred, plus coverage and transaction counts, match both Claims Position PDFs to the penny.
- Control file row counts and transaction totals (19,597,887.18 and 733,012.40) match the landed files. Windows are UTC with the 2-hour look-back, and are blank for adjuster and code.
- Delete file: 14 rows, 7 of them skipped by the load. These are 5 rows of a training claim, 1 withdrawn held payment and 1 row deleted before the June 9 copy, as the message says.
- Format: UTF-8 without BOM, LF line ends, unique keys in order, leading zeros kept, Central time with daylight saving, codes as stored, text cleaned.
- Re-run of June 10 gives the same files. A missed night is picked up from the last good window. A FULL on a later date works, and an INCR after it gives the original window again.
- Failure cases (missing copy, wrong date, INCOMPLETE status, no earlier run): each stops with an error and writes no new landing files. When saving the state fails, the script exits 1 and removes the control file.
- No payee TIN or street address appears in the landing files or the logs.

Inspector 2:

- Ran extract\_claims.py for June 9 FULL and June 10 INCR on fresh folders: exit good, and all landing files are byte-identical to the submission except created\_at in the control files. The state file is identical.
- Re-ran June 10: same window, same row counts and same total (rule 5).
- Rebuilt the expected rows for claim, coverage, transaction and payee independently from both copies. Loaded the full, then the June 10 upserts and deletes: zero differences in any row or column on either night.
- Recomputed Claims Position by loss year for both dates: every line and total matches Marilyn's two PDFs, including 19,597,887.18 and 20,299,899.58, with 1,788 / 5,971 and 1,834 / 6,085 lines and transactions.
- Checked the control files: row counts, TXN totals (19,597,887.18 and 733,012.40), windows and blank windows for ADJUSTER and CODE follow the layout.
- Checked the 14 delete rows: 7 hit and 7 skip, as the message says. The skips are 5 training rows, 1 withdrawn held payment and 1 row deleted before the June 9 copy. Diary deletes are left out.
- Checked file format: no BOM, LF line ends, rows in key order, quotes only where needed, Central time with daylight saving, leading zeros kept, loss\_desc cut at 250.
- Tested an INCOMPLETE copy and a missing copy: both stop with an error, and the INCOMPLETE run wrote no landing files.
- Compared the config: only the [claims] section was added. TIN and addr1 are never selected by the script.
- Checked zip contents: script, config, 8 files per night and the state file are all present.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. June 9 FULL row counts: CLM\_CLAIM 1,346; CLM\_COVERAGE 1,788; CLM\_TXN 5,971; CLM\_PAYEE 841; CLM\_ADJUSTER 8; CLM\_CODE 41; CLM\_DELETE 0 (header only). The 9 training claims, their coverages and transactions, and held payments are excluded; converted rows with empty updated\_ts are included.
   - The work **agrees**
2. June 9 CLM\_TXN control total is 19,597,887.18, the net incurred on the June 9 Claims Position report (net paid 18,088,986.49, recoveries -196,431.68, outstanding 1,705,332.37; 1,346 claims, 135 open).
   - The work **agrees**
3. June 10 INCR window is 2026-06-10 02:30:00 to 2026-06-11 04:30:00 UTC: the June 9 copy start of 04:30:00 less the two-hour look-back, up to the June 10 copy start.
   - The work **agrees**
4. June 10 INCR row counts: CLM\_CLAIM 56; CLM\_COVERAGE 59; CLM\_TXN 125 with control total 733,012.40; CLM\_PAYEE 12; CLM\_ADJUSTER 9; CLM\_CODE 41; CLM\_DELETE 14 (2 claims, 5 coverages, 7 transactions; diary deletes left out).
   - The work **agrees**
5. The look-back brings 14 transactions stamped before the June 9 copy started: 8 are resent unchanged and 6 are new to the warehouse (check-run payments 25942, 25952, 25980 and reserve rows 26019, 26020, 26021).
   - The work **agrees**
6. Upserting June 10 onto June 9 and then applying deletes gives 1,381 claims (164 open), 1,834 coverages, 6,085 transactions and 851 payees, with net incurred 20,299,899.58, matching the June 10 Claims Position report and a FULL run of the June 10 copy.
   - The work **agrees**
7. Values land per the layout: UTC stamps become Central time with daylight saving (2026-06-10 14:31:44 UTC becomes 09:31:44), cents become two-decimal dollars, 0 dates become empty, leading zeros are kept (county 001, zip 07102), and payee TIN and street address are not landed.
   - The work **agrees**
8. State file after June 10 holds both dates' windows, with high mark 2026-06-11 04:30:00 UTC for the next night; re-running either date reproduces the same files apart from created\_at in the control file.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
