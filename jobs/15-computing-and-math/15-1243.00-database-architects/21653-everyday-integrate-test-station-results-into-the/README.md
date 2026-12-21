# Integrate test-station results into the Corvane ERP

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Architects](../README.md) › everyday assignment for O\*NET task 21653

> **O\*NET task:** Develop methods for integrating different products so they work properly together, such as customizing commercial databases to fit specific needs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the SQL script and mapping workbook that carry fiber-optic cord test results from a commercial test system into a commercial ERP database, judged against customer specs. |
|:---|:---|
| Employer (invented) | Henry Fork Interconnect, Inc., Hickory, NC |
| To hand over | T-SQL deployment script and Excel mapping workbook with expected load results |
| Time a person needs from scratch | **22 hours** (three estimates: 22, 22, 22) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Terrence Brown, IT Director <tbrown@henryforkinterconnect.com>  
> **To:** Minh Olson, Database Architect  
> **Cc:** Earl Ryan  
> **Date:** Tuesday, July 14, 2026, 8:12 a.m.  
> **Subject:** FW: LumaTest results into Corvane
>
> Minh,
>
> Jacqueline's request is below. I want two files by noon Friday, July 17.
>
> 1. **LumaTest_to_Corvane.sql** One T-SQL script with everything that goes on the Corvane side: new fields, tables, crosswalks, the view for Quality, and the procedure the job calls. Earl runs it in CORVANE_TEST on Monday and in CORVANE after that, without editing it.
> 2. **LumaTest_to_Corvane_mapping.xlsx** The field mapping, covering every column we fill in Corvane and every LumaTest column we leave behind, and the code crosswalks. Then the result we should get from the July 6 to 10 extract, run as one load: one line per inspection sent (reference, serial, work order, local time, employee, disposition, worst losses, number of readings), every exception with its reason, and counts that account for all the unit results in the extract.
>
> Earl will compare the procedure's output with your workbook line by line, so the two must agree exactly.
>
> Stay inside chapter 7 of the Corvane guide. I will not lose vendor support over this. The July 9 decisions are settled; build to them as written. If you had to make a call they don't cover, say so in the script header, briefly.
>
> The linked server, the Agent job and the certificate form are Earl's.
>
> Terrence
>
> ---
>
> **From:** Jacqueline George, Quality Manager  
> **Sent:** Monday, July 6, 2026, 4:40 p.m.  
> **To:** Terrence Brown  
> **Cc:** Jeanette Graham  
> **Subject:** LumaTest results into Corvane
>
> Terrence,
>
> We still retype final test results from LumaTest into Corvane before Jeanette can print certificates. In June two low-loss cords went out that had passed at the station's 0.30 dB limit. That customer's spec is 0.20. Corvane had the right spec and never saw the readings.
>
> I need every final test in Corvane without retyping, judged against the customer's spec, with anything out of spec stopped before it ships.
>
> Jacqueline George  
> Henry Fork Interconnect, Inc., Hickory, NC

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Corvane\_9.4\_Admin\_Guide\_Ch7.pdf](inputs/Corvane_9.4_Admin_Guide_Ch7.pdf) · PDF, 8 KB
- [LumaTest-Corvane\_decisions\_2026-07-09.docx](inputs/LumaTest-Corvane_decisions_2026-07-09.docx) · Word document, 38 KB
- [corvane\_extract\_2026-07-10.xlsx](inputs/corvane_extract_2026-07-10.xlsx) · Excel workbook, 24 KB
- [corvane\_tables.sql](inputs/corvane_tables.sql) · SQL code, 7 KB
- [lumatest\_extract\_2026-07-06\_to\_07-10.xlsx](inputs/lumatest_extract_2026-07-06_to_07-10.xlsx) · Excel workbook, 187 KB
- [lumatest\_tables.sql](inputs/lumatest_tables.sql) · SQL code, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LumaTest\_to\_Corvane.sql](output/LumaTest_to_Corvane.sql) · SQL code, 30 KB
- [LumaTest\_to\_Corvane\_mapping.xlsx](output/LumaTest_to_Corvane_mapping.xlsx) · Excel workbook, 55 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Terrence,
>
> The script and the mapping workbook are ready, but **the script has not yet run on SQL Server**. I had no working instance, so Earl's run in CORVANE_TEST will be the first. If it raises an error there, send it back to me before CORVANE.
>
> I ran the script's statements on PostgreSQL through a translator, with stand-ins for the Corvane procedures and the linked server. The output matches the workbook line by line. Repeat runs, forced failures, late syncs and voided tests also behaved as decided. That checks the logic, but not SQL Server syntax, permissions or the LTSRV connection.
>
> **Expected result, July 6 to 10**
>
> | Outcome | Unit results |
> |---|---|
> | Accepted | 221 |
> | On hold | 5 |
> | Rejected | 5 |
> | Exceptions | 16 |
> | Skipped under the decisions | 53 |
> | **Total** | **300** |
>
> **For Earl**
> - **First load:** run `EXEC usr.luma_load @start_dt = '2026-07-06', @end_dt = '2026-07-10 18:10';` before turning on the job. Without the 18:10, nine units from a session still open at the extract will probably load too.
> - **Test data:** CORVANE_TEST needs the July 10 data for these serials. Any shipped since then will show as SERIAL_CLOSED. The comparison queries are on the Summary sheet.
>
> **For Jacqueline and Jeanette, before anything more ships**
> - **Five cords to pull now:** these are on WO00048231 (70-4412-03), due July 14. They passed LumaTest but miss the customer's spec: HF262700214, 219, 232, 237 and 246.
> - **Retyped results can override a hold:** Corvane goes by the latest inspection time. If someone typed in an "accepted" timed after the test, it outranks our hold. Check those five by hand after the first load.
> - **Exceptions do not block shipping:** nothing is sent for them, so Corvane will not stop those serials. Shipping should check the exception list before picking.
> - **70-4518-01 has no active spec:** all six units on WO00048244, also due July 14, stay exceptions until Quality enters one. They then send on the next run.
> - **Three cords need a retest:** HF262700164, 166 and 167 on WO00048219 were tested at 1550 nm only.
>
> The script stays inside chapter 7. The calls I made beyond the July 9 decisions are in its header. The main one is that an exception closes if its test is voided in LumaTest.
>
> Files are in output/:
> - LumaTest_to_Corvane.sql
> - LumaTest_to_Corvane_mapping.xlsx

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

- **Nothing**. I recalculated the week's load from the source files: all 231 inspections, 16 exceptions and 300 results match the workbook. The script follows the vendor's rules and agreed decisions. The one clipped note affects no decision.
- **Nothing** (counts). I recalculated the July load separately: all 231 inspections, 16 exceptions and 3,799 readings match the workbook. Reading the script, I found it follows the agreed decisions and vendor rules. The one shortened note is cosmetic and affects no July test.
- **Nothing**. Recalculating all 300 test results from the source data matched the workbook exactly, and the script follows the decisions and vendor rules on reading. The one known flaw shortens a rare note; the rejection still works.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. If a failed test arrives with no fail code, the script's note should read "LumaTest fail: no code" but is cut to "LumaTest fail: no co". The rejection itself is still correct, and no test in the July extract is affected. *(does not work)*

The verdict: The workbook accounts for all 300 test results, and its 231 inspections and 16 exceptions match an independent recalculation. The script follows the settled decisions and the vendor's rules; its only fault is a clipped note when a failed test has no fail code.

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
| What it does best | Its expected results match an independent recalculation on all 231 inspections, 3,799 readings and 16 exceptions, and the script follows the vendor's rules closely. | The workbook's 231 inspections, 16 exceptions and all counts match an independent recalculation exactly, and the script follows the vendor's rules throughout. | The script follows the vendor guide and all the settled decisions, and the workbook accounts for all 300 test results and shows how to reproduce them. |
| What holds it back | A failed test with no fail code would get a note cut off mid-word, though nothing in the July data triggers it. | A failed test with no fail code would get a note cut to "no co"; the rejection is still right. | A failed test with no fail code would get a note cut to "no co"; harmless, and absent from the July data. |
| Why this grade | The numbers are right line by line, the script can be rerun safely and stays within vendor support rules, and it tells Earl how to reproduce the result, including the 18:10 cutoff most would miss. | I recalculated every expected result from the raw extracts and found no differences. The script is safe to rerun, stays within vendor rules and handles awkward cases most people miss. Its one slip is cosmetic. | Both files can be used as delivered. The script is safe to rerun and stays within vendor rules, and the expected results reconcile fully. It also warns about the session still open when the data was pulled, which many would miss. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the week from the raw data: all 231 inspections and 16 exceptions match the workbook exactly. The script follows the decisions and vendor rules. The one known fault clips a rare note and changes nothing.
- **Nothing** (counts). I recalculated the week independently: all 231 inspections, 16 exceptions and the 300 total match the workbook. The script follows the decisions and vendor rules. The one known slip only shortens a note in a rare case.
- **Nothing**. Recalculating all 300 test results from the source files matched the workbook exactly, and the script follows the agreed decisions and vendor rules. The one flaw shortens a note in a case that never occurs here. Monday's planned trial follows.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. If LumaTest ever records a failure with no fail code, the note should end "no code", but the script cuts it to "no co" because the field holds five characters. No test in this extract is affected. *(does not work)*

The verdict: The workbook accounts for all 300 test results correctly, and the script follows the agreed decisions and the vendor's rules. The only fault found is a rare cut-off note. The script has not yet run on SQL Server, which the message says plainly.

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
| What it does best | The script follows every July 9 decision and vendor rule, and the workbook accounts for all 300 test results with reasons. | The script follows every settled decision and vendor rule, and the workbook accounts for all 300 test results line by line. | Script follows every settled decision and the vendor's rules, and the workbook accounts for all 300 results with matching expected output. |
| What holds it back | The script has never run on SQL Server, so Earl's test run will be the first real check; the message says so. | The script has never run on real SQL Server, so Earl's test run will be the first proof that it installs cleanly. | The script was never run on real SQL Server, so Monday's test run carries some risk, though the message says so plainly. |
| Why this grade | Both files do what was asked, agree with each other and respect the vendor's limits. The message also flags five out-of-spec cords and other shipping risks. The only slip found is a cut-off note that affects no current test. | Both files do what was asked, agree with each other and stay within vendor rules. The message also flags five cords to pull before shipping. The only slip is a shortened note that affects no current test. | Both files do what was asked, agree with each other and respect vendor limits. It also warns about five cords to pull and exceptions that will not block shipping. The only confirmed slip affects no current test. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 300 unit results in my own code from the two extracts and the July 9 decisions: 53 skipped, 16 exceptions, 221 ACC, 5 HLD, 5 REJ. Every row on All results matches, including the 'Later test that counts' column.
- Compared the Inspections sheet with my own result: 231 of 231 lines agree on reference, serial, work order, local time, employee, disposition, note, worst losses and reading count.
- Checked the Exceptions sheet: all 16 tests and reasons match. The five holds and their out-of-spec readings are right.
- Installed the script unedited on a real SQL Server 2019 instance with the supplied tables and data, stand-in vendor procedures and an LTSRV linked server. It installed cleanly, and a second run was also clean and kept the data in the usr tables.
- Ran the documented first load (July 6 to July 10 18:10): 231 inspections, 3,799 readings and 16 open exceptions. The output matches the workbook line by line, and all 3,799 detail rows match my own calculation.
- Repeated the same load: nothing was sent twice and no batch number was taken.
- Ran the procedure as a login that holds only the cv\_integration role: it worked.
- Entered a spec for 70-4518-01: its six exceptions were sent and closed as SENT, and the one LumaTest fail went as REJ.
- Tried a late-synced older test (not sent), a newer VIS fail with no readings (sent REJ with empty loss fields), a later test of an open exception (SUPERSEDED) and a voided exception (WITHDRAWN). All behaved as decided.
- Forced a failure part way through the write: everything rolled back, the error was logged, and the next run sent the test. A missing linked server was also logged and left no lock behind.
- Ran the script in the wrong database (master): it stopped with a clear message and created nothing.
- Checked the script against chapter 7: UD column names and types, source registration, H then N in one UPDATE, no foreign keys to dbo, grants to roles only, and no transaction open during remote reads. No breach found.
- Checked the mapping sheets: 38 LumaTest columns with 12 left behind is correct, the Corvane columns filled are all covered, and the crosswalks match the script.
- Checked the message's statements on the five cords, the three 1550-only cords, 70-4518-01, due dates and the 18:10 cut-off against the inputs: all correct.

Inspector 2:

- Rebuilt the July 6-10 result from the two extracts in separate code: 221 ACC, 5 HLD, 5 REJ, 16 exceptions, 53 skipped, 300 total, 3,799 readings. All match.
- Compared all 231 inspection lines, field by field (serial, work order, local time, employee, disposition, note, worst losses, reading count): no differences.
- Compared the 16 exceptions (serial and job as typed, station, operator, time, reason) and all 300 rows on the All results sheet: no differences.
- Ran the script on a real SQL Server 2022 instance at compatibility level 150, with both database collations, stand-in vendor procedures and a loopback linked server named LTSRV: it installed cleanly and ran a second and third time with no error or data loss.
- Ran the script in the wrong database: it stopped with its message and changed nothing.
- Ran the first load with the command in the message: 231 inspections and 3,799 readings sent, 16 open exceptions. Procedure output equals the workbook line by line, in the same order.
- Ran the load again by date range and with the default window: nothing was sent twice.
- Ran it as a login holding only the cv\_integration role: it worked.
- Forced an error part way through: no new interface rows were left behind, exceptions were unchanged, and the error was logged and raised.
- Tried later events: a new spec entered, a retest, an open session closed, an exception voided, a sent test voided, and an older test arriving late. Exceptions closed as SENT, SUPERSEDED or WITHDRAWN as decided, and no older test was sent.
- Checked serial, job, badge, negative return loss, rounding, 1625 nm and local time handling against the July 9 decisions: correct.
- Checked the script against chapter 7 (UD columns, source registration, batch order H then N, grants to roles, no keys to dbo, existing UD values kept): compliant.
- Checked the field mapping, the 38 LumaTest columns with 12 left behind, the crosswalks and the summary formulas: complete and correct.
- Checked the message's claims (five holds, three 1550-only cords, six NO\_SPEC units, nine units in the open session): all true in the extracts.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The 300 unit results in the extract account as: 9 in the open session, 3 in the aborted session, 3 voided, 2 abandoned, 16 GOLD/ENG reference or sample, 20 superseded by a later test of the same serial, 231 sent, 16 exceptions (decisions 3 to 6 and 12).
   - The work **agrees**
2. Dispositions of the 231 inspections sent: 221 ACC, 5 HLD, 5 REJ. By work order (ACC/HLD/REJ): 48213 46/0/1, 48219 19/0/0, 48226 36/0/0, 48231 35/5/0, 48238 9/0/0, 48240 35/0/1, 48247 22/0/2, 48252 19/0/1.
   - The work **agrees**
3. The 5 holds are all item 70-4412-03 (active rev 2 spec IL 0.20 max, RL 55 min): HF262700214 (IL 0.23), HF262700219 (IL 0.25), HF262700232 (RL 53.62), HF262700237 (IL 0.27, RL 52.10), HF262700246 (IL 0.21). HF262700226 (raw 0.203) and HF262700243 (raw 0.204) round to 0.20 and are ACC. Using obsolete rev 1 would give no holds.
   - The work **agrees**
4. The 5 rejects are HF262700304 (LT-184522, IL), HF262700277 (LT-184524, IL), HF262700314 (LT-184548, RL), HF262700124 (LT-184556, IL) and HF262800019 (LT-184589, VIS, no readings, loss fields empty). 304 and 314 are economy item cords within the looser Corvane spec but stay REJ because LumaTest failed them.
   - The work **agrees**
5. The 16 exceptions: UNKNOWN\_SERIAL 2 (HF262700987, HF2627-0321), SERIAL\_CLOSED 3 (HF262700149 scrapped, HF262500319, HF262500352 shipped), WO\_MISMATCH 2 (HF262700162, HF262700163), NO\_SPEC 6 (HF262700296 to 301, item 70-4518-01), INCOMPLETE 3 (HF262700164, 166, 167, tested at 1550 nm only).
   - The work **agrees**
6. Detail lines sent: 3,799, of which 9 are out of spec (in\_spec N); 152 readings at 1625 nm on work order 48252 are left out because the item has no 1625 spec.
   - The work **agrees**
7. HF262700223 must use LT-184433 (pass, Wednesday morning) and not LT-184480 (fail, Tuesday evening): the later ID is the earlier test, synced late. Latest is by TestedUtc, not UnitResultID or AttemptNo.
   - The work **agrees**
8. Employee on the sent inspections: 00388 on 81, 09999 on 67 (shared bench login and agency badge T14), 00417 on 49, 01026 on 34. Times are UTC less 4 hours. The script must stay inside chapter 7: objects only in usr, UD columns through cv\_add\_ud\_column after checking cv\_ud\_catalog, batch from cv\_next\_batch, insert as H then one UPDATE to N, vq\_ view granted to cv\_users, EXECUTE to cv\_integration, no foreign keys to dbo, re-runnable, no hard-coded database name.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
