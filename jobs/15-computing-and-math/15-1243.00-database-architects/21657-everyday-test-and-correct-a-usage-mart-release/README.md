# Test and correct a usage mart release

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Architects](../README.md) › everyday assignment for O\*NET task 21657

> **O\*NET task:** Test programs or databases, correct errors, and make necessary modifications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Test a utility billing firm's new reporting database build against its specification, correct the SQL scripts, and complete the two-cycle test log. |
|:---|:---|
| Employer (invented) | Salmon Bay Submeter Billing, Inc., Seattle, WA |
| To hand over | Three corrected SQL scripts and a completed Excel test log |
| Time a person needs from scratch | **11 hours** (three estimates: 10, 11, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#usage-mart** | Tuesday, September 15, 2026
>
> **Paul Walker** 8:42 AM  
> @Ruth Rodriguez Release 4.2 of the usage mart is yours to test and correct. Samuel starts on the portal today, so you own these scripts now. It goes live Friday.
>
> **Samuel Tran** 8:47 AM  
> It builds start to finish with no errors. The totals don't match Anna's register and I ran out of time to chase it. The spec is current as of rev C.
>
> **Anna Park** 8:51 AM  
> Test log is in the folder, 25 cases with expected results. I checked those against billing. The register is final through August.
>
> **Paul Walker** 8:58 AM  
> How I want it done:
>
> 1. Run all 25 cases on the scripts exactly as Samuel left them. Record the actual result, not just P or F. That is cycle 1.
> 2. Log every defect on the Defects tab. One cause, one line, with the script and the place in it.
> 3. Correct the scripts. The spec decides what is right. Section 6 applies.
> 4. Run every case again on the corrected scripts, including the ones that passed. That is cycle 2.
> 5. If you fix something no case checks directly, add a case for it at the bottom, with results for both cycles.
>
> Fix the cause. I don't want a number adjusted so that it ties.
>
> **Paul Walker** 9:01 AM  
> Send back by noon Thursday:
> - 01_tables.sql, 02_load.sql and 03_views.sql, same file names, all three even if one didn't change
> - test_log_r42.xlsx, filled in, including the Release tab
>
> Leave build_mart.py alone. I'll run your scripts here against the same staging file and compare with your cycle 2 results, so they have to match. Anna reads the log before she signs off, so write the defects so she can follow them.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_tables.sql](inputs/01_tables.sql) · SQL code, 6 KB
- [02\_load.sql](inputs/02_load.sql) · SQL code, 8 KB
- [03\_views.sql](inputs/03_views.sql) · SQL code, 5 KB
- [billing\_register\_2026YTD.csv](inputs/billing_register_2026YTD.csv) · CSV table, 4 KB
- [build\_mart.py](inputs/build_mart.py) · Python code, 1 KB
- [stg\_2026-08.db](inputs/stg_2026-08.db) · SQLite database, 472 KB
- [test\_log\_r42.xlsx](inputs/test_log_r42.xlsx) · Excel workbook, 10 KB
- [usage\_mart\_spec\_r42.docx](inputs/usage_mart_spec_r42.docx) · Word document, 39 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [01\_tables.sql](output/01_tables.sql) · SQL code, 6 KB
- [02\_load.sql](output/02_load.sql) · SQL code, 10 KB
- [03\_views.sql](output/03_views.sql) · SQL code, 5 KB
- [test\_log\_r42.xlsx](output/test_log_r42.xlsx) · Excel workbook, 14 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Paul, release 4.2 of the usage mart now passes all 25 cases and ties to Anna's register. I marked the Release tab Y for Friday, subject to Anna's review of the log.
>
> | | Cycle 1, as Samuel left them | Cycle 2, corrected |
> |---|---|---|
> | Anna's 25 cases | 10 passed, 15 failed | 25 passed |
> | 3 cases I added | 3 failed | 3 passed |
> | Net billed, year to date | \$156,957.69 | \$163,160.94, equal to the register |
> | Largest gallon difference from the register, any property and period | 7,448,873 | 0.1 |
>
> **Defects:** there were 11, all corrected and closed. Nine are in `02_load.sql` and two are in `03_views.sql`. `01_tables.sql` is unchanged. Nothing was adjusted to make a number tie. I also recalculated usage from the spec separately from the scripts, and it matches the corrected mart.
>
> **For Anna:**
> - T10 failed for two separate reasons: the superseded read was kept (D03), and the rollover amount was wrong for a 5-dial register (D04). Correcting only one of them still fails the case.
> - The amounts in the Effect column are for each defect alone, with the other ten corrected, so they won't add up to the cycle 1 differences.
>
> **Added cases:**
> - **T26:** the latest read is the one kept.
> - **T27:** gallons on the CUFT meters.
> - **T28:** the vacant-unit view, which was empty before.
>
> **One change in how the build behaves:** the old script treated any unit of measure it didn't recognize as gallons, which is how the 14 CUFT meters at P-1063 were understated. A unit that isn't in spec 3.5 now stops the build, and the previous mart stays as it was. If a new unit ever appears in staging, the nightly run will fail until it is added to the spec and the script.
>
> **Your comparison run:** you can use an empty mart file or an existing 4.2 one. I also built over a file that already had doubled invoices, and it came out the same as a fresh build.
>
> The run dates and change log lines are dated September 15, under Ruth's name.
>
> Files are in output/:
> - 01_tables.sql
> - 02_load.sql
> - 03_views.sql
> - test_log_r42.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I ran the corrected scripts: they build cleanly twice, match the billing register on all 48 rows, and agree with the logged results I checked. The one wrong remark describes the old scripts and changes no result or decision.
- **Nothing** (counts). I ran the corrected scripts: all 48 property-months match the billing register, and the results I checked agree with the log. The one mistake is a side remark about the old version's faults, which changes no result or decision.
- **Nothing**. I ran the corrected scripts: twice in a row they give identical row counts, and all 48 monthly totals match billing. The log is complete and clear. One side remark miscounts some meters, which changes no result or decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The remark on case T14 says 12 common-area meters had no daily rows in the first test run. Only 9 were common-area; the other 3 were replacement meters in apartments, missing because their install readings were never loaded. *(fact or figure)*

The verdict: The corrected scripts fix all eleven causes, rebuild cleanly and match the billing register in every property and month. The test log's results hold up when rerun. The only slip is one remark that miscounts common-area meters, which changes no result.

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
| What it does best | It finds and fixes all eleven root causes in the scripts, and the rebuilt figures match the billing register on all 48 rows. | All eleven faults are fixed at their cause, and the rebuilt totals match the billing register on all 48 property-months. | All eleven root causes are found and fixed in the scripts, and the rebuilt mart matches the billing register on all 48 property-months. |
| What holds it back | One remark on case T14 calls 12 meters common-area when three were apartment replacements, and some log cells are dense to read. | One remark on case T14 miscounts which meters lacked daily rows, calling three apartment replacement meters common-area. | One test remark calls 12 meters common-area when three were replacement apartment meters, and the log's dense small-print rows take effort to read. |
| Why this grade | I ran the corrected scripts: they build cleanly, can be rerun safely and match billing. Each defect is explained in plain words with its measured effect, and three useful test cases were added. The only slip is harmless. | I ran the corrected scripts: they build cleanly twice and match billing exactly. The log explains each fault in plain words, measures its effect separately, and adds tests for gaps the original cases missed. Only a trivial remark is wrong. | I ran the corrected scripts twice: they built cleanly and the figures I checked matched the log and the billing register. Defects are separated by cause, measured and plainly explained, and three useful tests were added. The one slip is harmless. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I ran the corrected scripts: they build cleanly, give the same result twice and match the billing register. The log is complete and clear. One side remark miscounts a meter type, which changes no result, correction or decision.
- **Nothing** (counts). I rebuilt the database with the corrected scripts. It matches the billing register, and the logged results I checked match too. The one wrong remark, about 12 meters, changes no result, defect or decision.
- **Nothing**. I ran the corrected scripts: they build cleanly, repeat identically, match the billing register and agree with the log entries I checked. One side remark miscounts common-area meters, but changes no result, defect or correction.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The remark on case T14 says 12 common-area meters had no daily rows in cycle 1. Only 9 were common-area meters; the other 3 were replacement apartment meters, missing because their install readings were never loaded. *(fact or figure)*

The verdict: The corrected scripts fix all 11 faults at their cause, pass every test and match the billing register to the cent. The log is accurate and easy to follow, apart from one remark that miscounts common-area meters and changes no result.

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
| What it does best | All eleven defects are fixed at their cause, and the rebuilt mart matches the billing register on every property and month. | Finds and fixes all eleven root causes, so the rebuilt mart matches the billing register on every property and period. | It finds and fixes all eleven root causes by the spec, and the rebuilt database matches the billing register on every property and month. |
| What holds it back | One remark in the log mislabels three replacement apartment meters as common-area meters, which changes no result. | One remark miscounts which meters lacked daily rows, and some log entries are dense for a billing reader. | One remark in the test log miscounts common-area meters, saying 12 when three of them were replacement apartment meters. |
| Why this grade | I ran the corrected scripts and they matched the billing register and the logged results. Every defect is explained plainly for the billing reviewer, useful extra tests were added, and the only slip is a harmless remark. | I ran the corrected scripts twice: they built cleanly, gave identical row counts and matched billing. The log records actual results, explains each fault plainly and adds three useful tests. The only confirmed slip is a harmless remark. | I ran the corrected scripts twice: they built cleanly and matched billing both times. Every fault is logged in plain language with its measured effect, and useful extra tests were added. The only slip is one harmless remark. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built the original and corrected scripts on the staging file and re-ran all 25 cases plus T26-T28: every Cycle 1 and Cycle 2 result in the log reproduced (10 pass / 15 fail, then 25 pass; added cases 3 fail, then 3 pass).
- Compared the corrected mart with the billing register on all 48 rows: invoice\_count and net\_billed equal, year to date 1,988 and \$163,160.94; largest gallon difference 0.1.
- Put nine of the ten defects other than D02 plus the remaining one back one at a time (D01, D03-D11) with the others corrected: the amounts in the Effect column all reproduced, including D03 21 property-periods, D04 5,400,000 gal, D05 19,217 gal, D06 218,186 gal, D07 1,810 and 2,176 gal, D08 416,784 gal, D09 \$6,203.25.
- D02 checked from the two builds: 0 R01 rejects before, 17 after (B20877142 8, B20877159 8, TEST0001 1).
- Rebuilt on the same file, and over a mart with doubled invoices: results identical to a fresh build.
- Ran through the unchanged build\_mart.py: finishes in 0.2 s. With one uom set to M3 the build stops and the old mart is unchanged, as claimed.
- Counted vacant days separately from leases and bill periods: 103 rows, 2,136 days, matching T28.
- Checked view column names and order, the change log lines against section 6, the cited line numbers, and that Anna's original case cells are unchanged: all fine.
- Checked the T14 remark about common-area meters against dim\_meter and the Cycle 1 daily fact: the count is wrong.

Inspector 2:

- Built the mart with the scripts as received and with the corrected scripts through the unchanged build\_mart.py: both run without error, in under 1 second
- Built twice on one file, on an empty file and over the cycle 1 file with doubled invoices: full database dumps are identical for the corrected scripts
- Re-ran the T01-T25 data checks on both versions: the cycle 1 and cycle 2 actuals checked match the log (10 passed / 15 failed, then 25 passed)
- Compared v\_property\_month with the register on all 48 rows: invoice\_count and net\_billed are equal, and gallons are within 0.1
- Re-ran added cases T26-T28: 46 of 46 latest reads kept, 112 CUFT intervals at 7.48052, and 103 rows / 2,136 vacant days, which I also counted separately from leases and periods
- Put each of the 11 defects back alone with the other ten corrected: the Effect column figures hold
- Checked the Defects line numbers against the scripts as received: all point to the right place
- Set one meter's uom to M3 in a staging copy: the build stops and the previous mart is unchanged, as claimed
- Checked spec section 6: change log lines are present, no renamed or reordered columns, no ids in the scripts, no POWER function, 01\_tables.sql unchanged
- Checked the test log against the original: no given cell was altered, and the Release tab is filled in
- Checked the T14 remark about common-area meters with no daily rows: the count is wrong

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Cycle 1: 10 of 25 cases pass (T01, T03-T07, T11, T12, T19, T20) and 15 fail (T02, T08-T10, T13-T18, T21-T25). Cycle 2: all 25 pass. T09 fails because 17 of 2,934 staging reads are in neither int\_read nor etl\_reject.
   - The work **agrees**
2. Eleven separate causes. 02\_load.sql: (1) fact\_invoice is not cleared, so a second build doubles it from 1,955 to 3,910 rows; (2) the R01 reject query uses NOT IN against a list containing NULL serials (3 meters on order), so 0 of 17 are logged; (3) duplicate reads keep the earliest loaded\_ts, not the latest; (4) install and removal reads for 9 changeouts are never added to int\_read; (5) rollover adds a fixed 1,000,000, not 10^dials.
   - The work **agrees**
3. Remaining 02\_load.sql causes: (6) uom CUFT is treated as gallons (14 meters at P-1063); (7) inner join to occupancy drops all owner days (vacant and common area), so owner\_gal is 0; (8) BETWEEN move\_in AND move\_out charges the move-out day to the outgoing resident, giving 29 duplicated meter-days; (9) status &lt;> 'V' drops invoices with blank status (68 rows, \$6,203.25).
   - The work **agrees**
4. 03\_views.sql causes: (10) occupied\_unit\_days counts meter-days, so P-1027 in 2026-08 shows 2,038 as received and should be 1,018 with 80.8 gal per occupied unit-day; (11) est\_read\_pct uses integer division and shows 0.0, should be 6.0 for P-1018 in 2026-08. 01\_tables.sql needs no correction, though a unique index or constraint may be added.
   - The work **agrees**
5. Corrected build row counts: int\_read 2,889 (2,871 READ + 9 INSTALL + 9 REMOVE), etl\_reject 63 (17 R01 + 46 R02), fact\_consumption 2,561, fact\_usage\_daily 77,517, fact\_invoice 2,023; identical after a second build. As received: 2,871 / 46 / 2,543 / 72,196 / 1,955.
   - The work **agrees**
6. After correction all 48 property-periods tie to the register: usage within 0.1 gal, invoice counts exact (1,988), net billed to the cent (\$163,160.94). Daily and interval gallons both total 4,863,926.6; as received they were 18,488,981.1 and 20,511,568.0.
   - The work **agrees**
7. Named cases after correction: P-1040 unit 402 rollover 2,651 gal (902,951 as received); P-1040 unit 214 changeout 889 + 1,013 = 1,902 gal (no rows as received); P-1018 unit 207 R-205648 15 days 987.10 gal and R-205652 16 days 1,052.90 gal; P-1040 unit 305 resident 4 days 24.93 gal and owner 26 days 162.07 gal.
   - The work **agrees**
8. Added cases are needed at least for the CUFT conversion (for example P-1063 unit 109, 2026-08: 365.00 gal as received, 2,730.39 gal corrected) and for corrected reads, latest loaded\_ts kept (for example meter B20100070 on 2026-08-24: 304286 as received, 302286 corrected; 20 meter-dates have differing values). No listed case checks either directly. Fixes must avoid POWER(), as spec section 6 allows SQLite core functions only.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
