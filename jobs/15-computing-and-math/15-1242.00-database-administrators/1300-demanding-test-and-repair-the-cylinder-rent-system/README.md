# Test and repair the cylinder rent system

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Administrators](../README.md) › demanding assignment for O\*NET task 1300

> **O\*NET task:** Test programs or databases, correct errors, and make necessary modifications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Test a gas supplier's cylinder tracking database and programs, fix the faults, correct the books, and produce March rent, credits and dispute answers. |
|:---|:---|
| Employer (invented) | Blackland Gas & Welding Supply, Dallas, TX |
| To hand over | Zip of corrected programs, repair script, tests and database; Excel workbook; two-page Word memo |
| Time a person needs from scratch | **38 hours** (three estimates: 38, 38, 40) |
| Left for a person after the AI | **25 minutes**, so 98.9% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 25 minutes, 25 minutes, 30 minutes) |
| Mistakes that matter | **1**, and 3 harmless slips |
| The AI worked for | 24 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Scott Richards, IT Director, Blackland Gas & Welding Supply  
> **To:** Samuel Snyder, Database Administrator  
> **Cc:** Nancy Wang, Controller  
> **Date:** Thursday, April 2, 2026, 1:12 PM  
> **Subject:** CylTrack: posting and rent, needed by Monday 8 AM
>
> Samuel,
>
> March cylinder rent is supposed to go to customers at noon Monday and Nancy won't release it. Leilani has six disputes open, Monique's March 31 count doesn't agree with the screen, and nobody has properly tested CylTrack since it went live in January. That's yours now, ahead of everything else.
>
> Test the nightly posting and the rent run against the live data. Fix the programs. Put the books right from go-live. Then give us March rent we can send.
>
> Everything is in the folder: this morning's copy of the database, the programs, the job log, the cylinder rules, the count, the help desk list and the emails from Leilani, Nancy and Monique.
>
> I want three things back.
>
> 1. **cyltrack_fix.zip**
>    - the corrected programs, same file names and same command lines, because cron and AR call them that way
>    - one repair script that I can run on an untouched copy of this morning's database
>    - your tests, runnable with one command, so I can see them fail on the old programs and pass on the new
>    - the repaired cyltrack.db, with the new March draft in it
>    - a short README with the order to run things in on cyl02 and how to back out
>
> 2. **march_rent.xlsx**
>    - March rent by customer and gas group, next to this morning's draft
>    - the credits due for January and February, and the list Nancy asked for
>    - every correction you posted to the ledger and why
>    - the count, reconciled
>
> 3. **memo.docx**, two pages at most, to me and Nancy
>    - what was wrong and what it did to the money
>    - an answer on each of Leilani's six that she can use with the customer
>    - whether we can release March
>    - anything one of us has to decide
>
> cyl02 runs Python 3.11 and SQLite. Nothing else gets installed on it.
>
> I'm on a plane this afternoon and in Houston tomorrow, so don't wait on me. Use your judgment and tell me what you assumed.
>
> Scott

Files that came with it ([all of them as text](inputs-as-text.md)):

- [OPS-114\_cylinder\_balance\_and\_rent\_rules.docx](inputs/OPS-114_cylinder_balance_and_rent_rules.docx) · Word document, 38 KB
- [RE\_rent\_disputes.eml](inputs/RE_rent_disputes.eml) · email, 3 KB
- [branch\_count\_2026-03-31.xlsx](inputs/branch_count_2026-03-31.xlsx) · Excel workbook, 10 KB
- [count\_and\_manual\_entries.eml](inputs/count_and_manual_entries.eml) · email, 2 KB
- [cyljob.log](inputs/cyljob.log) · log, 12 KB
- [cyljob.py](inputs/cyljob.py) · Python code, 4 KB
- [cyltrack.db](inputs/cyltrack.db) · SQLite database, 3.3 MB
- [helpdesk\_jan-apr\_2026.csv](inputs/helpdesk_jan-apr_2026.csv) · CSV table, 5 KB
- [nightly\_post.sql](inputs/nightly_post.sql) · SQL code, 1 KB
- [rent\_run.sql](inputs/rent_run.sql) · SQL code, 2 KB
- [schema.sql](inputs/schema.sql) · SQL code, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [cyltrack\_fix.zip](output/cyltrack_fix.zip) · ZIP archive, 2.2 MB
- [march\_rent.xlsx](output/march_rent.xlsx) · Excel workbook, 176 KB
- [memo.docx](output/memo.docx) · Word document, 39 KB

memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Scott,
>
> Yes, March can go out Monday at noon, but only with the new draft. March rent is **\$45,534.48**, not this morning's \$46,841.87. A further \$784.27 in credits for January and February goes on the same invoices. The fix has to go on cyl02 first. I have changed nothing there.
>
> **How I know it is right**
> - The repaired books match Monique's crews on 84 of the 90 lines counted. Three more only reflect how the crew counted, and three are open.
> - I ran every night since go-live through the corrected programs. They gave the same books and the same March draft as the repair.
> - The old programs pass 9 of the 37 tests, only the ones marked as controls. The new programs pass all 37.
>
> **The big errors in the March draft**
> - Customers with two leases on one gas were billed for their cylinders twice: \$772.95 too much.
> - The March 16 price increases were charged from March 1: \$718.32 too much.
>
> **Leilani's six:** Cedar Crest, Trinity, Oak Cliff and Red Oak are right. Pecan Grove is half right. Harwood is not: there were two deliveries that day, and the count proves it.
>
> **To decide**
> 1. **Scott: who installs it Monday morning?** Run the repair on Monday's database. The `cyltrack.db` in the zip is Thursday's and is only for looking at. The README has the steps and how to back out.
> 2. **Nancy: does Oak Cliff get a refund, or does the credit stay on the account?** Its credits are \$269.35 more than its March rent. I would leave it on the account unless they ask for a check.
> 3. **Garland and Dallas: can someone read signed tickets G-52394 and D-40635?** Both carry account numbers that don't exist, so I did not post them. They would move March by \$15 at most, so they are no reason to hold it.
> 4. **Nancy: should I correct two small hand entries?** I left both as keyed: \$7.02 for Buckner Mechanical in January and \$1.92 for Rio Bravo in March.
>
> **What I assumed**
> - A ticket from a Tyler handheld is always for a Tyler account. I posted 52 that way without the signed copies; the list is in the workbook for Tyler to check.
> - The .25 rate for Pecan Grove from March 16 is backed by a signed contract.
>
> Please tell Monique not to key the count sheet to match, and to stop keying entries for doubled tickets. With the fix in, those would come off twice.
>
> Files are in output/:
> - cyltrack_fix.zip
> - march_rent.xlsx
> - memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The repair runs cleanly, all tests pass, and the March figure reproduces and fits the physical count. The remaining errors are a few dollars, openly flagged to Nancy, and the weak late back-out is an unlikely fallback.
- **Nothing** (the middle answer). The repair runs cleanly, gives the stated March total, and passes all its tests. The leftover errors are \$7.02 and \$1.92, both openly put to the controller. The back-out gap matters only in an unlikely late retreat, and is recoverable.
- **Nothing**. The repair runs, all its tests pass, and the books match the physical count. The two small billing errors, \$7.02 and \$1.92, are shown to the controller with amounts. The undo-step gap matters only in an unlikely later reversal.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **25 minutes**. Add to the README's later back-out a warning and commands that carry over March's invoiced rent lines and closed status, replacing the old draft, then try it on a copy.
- **25 minutes** (counts). In the README's later back-out, warn about use after March closes, add commands carrying over March's invoiced lines and closed status, test on a copy, and re-zip.
- **30 minutes**. Add to the README's later back-out a step copying March's invoiced lines and closed status from the newer database, warn against skipping it, and rehearse it on a copy.

### Confirmed mistakes

Mistakes that matter:

1. The README's later back-out restores the old database and carries over only handheld scans. Used after March is closed, it reopens March with the wrong \$46,841.87 draft and drops the invoiced lines. The README should warn of this or carry them over. *(missing)*

Slips that would do no harm:

1. Buckner Mechanical was billed \$7.02 in January for its own cylinder. The work asks Nancy whether to credit it, but her email already says overbilled customers get everything back. Credits should be \$791.29, not \$784.27. *(reasoning or advice)*
2. Rio Bravo's two-cylinder short delivery of March 9 stays dated March 13, so he is charged \$1.92 too much. The rules date corrections to the original movement, making March \$45,532.56. The work discloses this but leaves it as a question. *(reasoning or advice)*
3. The memo and message blame the whole \$718.32 rate error on the March 16 price increases. About \$48 comes from contract rates that changed for two customers, one on March 9. The total is right. *(fact or figure)*

The verdict: The corrected programs, repaired books, March rent and customer answers hold up when rerun, and March can be released. The undo instructions would erase March's invoices if used after closing, and two small known overcharges were left as questions.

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
| What it does best | It finds and fixes the hidden billing faults, and proves the March figure by replaying every night and matching the physical count. | It finds and fixes every major billing fault, then proves the March figure with a full replay, the physical count and 37 working tests. | It finds every major posting and rent fault, repairs the ledger by reversal, and proves it with a full replay, the site count and 37 working tests. |
| What holds it back | The later back-out steps would reopen a closed March with the wrong draft and lose invoiced lines, and the README gives no warning. | The README's later back-out steps, if used after March closes, would quietly bring back the wrong March draft and lose the invoiced lines. | The later back-out steps, used after March is closed, would bring back the wrong draft and lose the invoiced lines, with no warning. |
| Why this grade | The repair and tests ran as promised and gave the stated March total. All six disputes get usable answers. Remaining money errors are under \$10 and disclosed; the back-out gap matters only in an unlikely late reversal. | The repair and tests ran as promised, and March rent is right to within two dollars. All six disputes get usable answers. The errors are small and disclosed, except a back-out gap that matters only in a rare case. | The repair and tests ran as promised, and March rent is within \$2 of exact. All six customer disputes get usable answers. The flaws are a risky late back-out step and a few dollars, mostly disclosed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt January, February and March rent in separate code from scan\_raw, opening balances and hand entries: 42,188.57 / 38,554.35 / 45,534.48. All 558 March lines match the submitted draft.
- Credits and underbilled list rebuilt per customer per month: 222.99 and 622.68 over, 86.77 and 199.70 under, 784.27 after CM-0219. All match, apart from the Buckner point reported.
- Ran run\_tests.py on Python 3.11 with the server in Central and on the default Python in UTC: old programs pass 9 of 37, new pass 37 of 37, as claimed.
- Ran repair.py on an untouched copy of the database: 1,190 rows, 558 lines, 45,534.48. A second run posts 0 rows. The dry run leaves the file unchanged.
- Followed the README cyl02 steps, the held-ticket entry, close, April draft and back-out commands: all worked. March gave 45,519.60 with G-52394 and 45,525.84 with both tickets, as stated.
- Compared the zipped cyltrack.db with the original: all 11,003 old ledger rows are unchanged. The 1,190 new rows match the workbook sheet one for one.
- Checked Leilani's six against tickets, leases, rates and the count: amounts, times and answers are right.
- Read the count reconciliation: 58 agree, 26 agree now, 3 explained, 3 open. The explanations add up.
- Checked the 25 hand entries against their tickets: the 15 reversals are right. Two entries left as keyed are reported.
- Looked at both memo pages and the workbook page images: readable, and the memo is within two pages.

Inspector 2:

- Rebuilt the ledger independently in Python from scan\_raw (last copy per device, counter and scan time; voids; branch clock; Tyler zeros; hand entries): March \$45,534.48 on 558 lines, the same as submitted.
- Recomputed January and February from scratch: \$42,188.57 and \$38,554.35. Over \$222.99 (6 customers) and \$622.68 (19); under \$86.77 (9) and \$199.70 (27). All match.
- March draft by customer: \$2,512.50 too much for 135 customers and \$1,205.11 too little for 68. Matches the memo.
- Re-ran the 3/31 count at each crew's start time against my own books: 84 of 90 lines agree, and the same 6 are left over.
- Ran tests/run\_tests.py, also under Python 3.11: old programs pass 9 of 37, new programs pass 37 of 37.
- Ran repair.py on an untouched copy: 1,190 rows posted. Every table checked equals the zipped cyltrack.db, and all 1,190 rows match the workbook's corrections sheet.
- Followed the README install steps with G-52394, D-40635 and both confirmed: \$45,519.60, \$45,540.72 and \$45,525.84, as stated.
- Checked Leilani's six against raw tickets, leases and rates: Cedar Crest, Trinity, Harwood, Oak Cliff, Red Oak and Pecan Grove answers and amounts are right.
- Checked the 15 reversed hand entries against their tickets: all reversals are justified.
- Workbook: totals, formulas, credit lines, not-billed-back list, 52 Tyler tickets and ticket counts agree. No error cells.
- Ran the README's later back-out after a March close: March came back OPEN with the old \$46,841.87 draft.
- Memo fits two pages and is readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE FIGURES WERE REACHED<br>The data set was produced by running the supplied programs night by night from January 3 to April 2, 2026 over a known set of true movements. The correct figures come from those true movements under the rules document. A separate corrected job and repair script, starting only from the supplied files, gave the same March rent on every line and the same balance for every customer and item.
   - The work **agrees**
2. FAULTS IN THE PROGRAMS<br>Nightly posting:<br>1. Duplicates are recognised by scan\_uuid. App 4.2 (February 23) gives each send a new ID, so resends post twice (113 extra rows). Where a driver corrected a quantity, the first copy wins under 4.1 and both copies post under 4.2.<br>2. date(...,'localtime') uses the server's zone. cyl01 was Central, cyl02 (from March 14) is UTC, so evening scans move to the next day. El Paso is on Mountain time and was an hour out all along.<br>3. executescript commits, so a failed run is not rolled back. Batch 74 left 132 rows.<br>4. A void counts only if it arrives in the same batch. 14 voided tickets have rows in the ledger, including resends that came after the void.<br>5. The closed-month trigger uses RAISE(IGNORE), so late lines for a closed month disappear.<br>6. App 4.2 strips leading zeros from typed accounts. 103 Tyler lines match no account and are dropped. 49 more lines (accounts 417, 238, 905, 1120) go to a different Blackland customer, before counting resends as one.<br>Rent run:<br>7. The rate in force on the last day is used for the whole month (acetylene and helium list on March 16, Pecan Grove contract on March 16, and two other contracts).<br>8. Two leases for one customer and gas group make two rows, each taking off one lease. Affects 1042 (from January), 1225 (from February 1), 876 (from March 1).<br>9. Closed accounts are left out even while they hold cylinders (529, 846, 1015 in March; 297 in January; 846 in February).<br>Data: the balance table does not equal the ledger.
   - The work **agrees**
3. SIZE OF EACH FAULT ON MARCH (each alone, everything else right; they overlap and do not add up exactly)<br>Leases +735.58 (1225 +351.03, 1042 +226.17, 876 +158.38). Month-end rate +721.92. March 17 double posting +99.62. Resends +28.81. Closed accounts -130.50 (529 49.02, 846 31.95, 1015 49.53). Tyler lines lost -205.37. The draft is 1,307.39 too high overall. Any sensible split is acceptable if it is explained.
   - The work **agrees**
4. TELLTALE MARCH TOTALS (all else right)<br>45,534.48 correct. 45,492.64 El Paso treated as Central. 45,479.31 UTC dates kept. 45,523.99 fixed six-hour offset. 45,527.52 hand entries not undone. 45,513.36 Harwood -6 left in. 45,516.24 Trinity -4 left in. 45,538.32 Big Sandy reversed in full. 45,543.60 short-truck entry reversed. 45,506.76 Harwood's second ticket dropped. 45,581.27 late lines for closed months left out. 45,476.77 first copy kept. 45,537.96 late voids ignored. 45,329.11 Tyler lines dropped. 45,525.84 held lines posted to 1373 and 1288. 46,256.40 month-end rate kept.
   - The work **agrees**
5. CREDITS (overbilled closed months)<br>January, 222.99: 1042 213.78; 971 2.85; 928 1.92; 609 1.74; 1175 1.44; 1041 1.26.<br>February, 622.68: 1225 309.70; 1042 199.92 (138.52 after CM-0219); 928 26.88; 609 16.24; 661 13.00; 1041 11.76; 216 7.29; 1175 6.72; 1153 5.94; 971 5.32; 1389 5.22; 417 5.20; 1143 4.18; 00991 2.88; 238 1.05; 00734 0.54; 00342 0.48; 990 0.24; 00905 0.12.<br>Corrected rent would have been 42,188.57 for January (billed 42,324.79) and 38,554.35 for February (billed 38,977.33).<br>UNDERBILLED (listed for Nancy, not billed)<br>January, 86.77: 297 33.39; 105 14.82; 802 10.68; 1461 8.32; 1404 5.51; 00599 4.32; 712 3.86; 409 3.77; 1046 2.10.<br>February, 199.70: 846 49.88; 1461 24.64; 105 21.84; 00599 13.44; 01190 10.40; 1046 9.66; 00910 9.20; 409 8.12; 1404 8.12; 802 6.54; 00959 6.36; 1272 5.76; 00417 5.20; 162 3.91; 432 3.63; 712 3.57; 1089 2.10; 00826 1.20; 1076 1.16; 00238 1.05; 1268 1.04; 494 1.02; 00366 0.87; 762 0.54; 1405 0.24; 905 0.12; 01391 0.09.
   - The work **agrees**
6. HAND ENTRIES<br>Reversed in full (14): customers 1389, 178 (two entries), 1450, 417, 893, 710, 1186, 596, 562, 969, 1002, 689, 512. In part: 318, where +2 is put back and 1 stays off as lost. Reversing all 3 and posting a new -1 is equally good. Kept (10): 1000, 1442, 610, 1137, 1031, 00991, 961, 1305, 785, 01132.
   - The work **agrees**
7. ACCEPTABLE ALTERNATIVES<br>Date-only errors inside January or February need no ledger row, because they cancel by March 1. Either choice is right. Rows posted March 1 for El Paso scans of February 28 may stay. The number of correcting rows can differ; balances and rent cannot. Any code design is fine if cron's command lines still work. Holding back only customers 1373 and 1288 while releasing the rest is also acceptable. Credits may be in the workbook only.
   - The work **agrees**
8. CHECKS ON THE REPAIRED DATABASE (sqlite3 cyltrack.db, with the original copy saved as original.db)<br>ATTACH 'original.db' AS o;<br>Original rows changed or missing, expect 0: SELECT COUNT(\*) FROM o.ledger a LEFT JOIN main.ledger b USING (ledger\_id) WHERE b.ledger\_id IS NULL OR a.qty&lt;>b.qty OR a.move\_date&lt;>b.move\_date OR a.cust\_no&lt;>b.cust\_no;<br>New rows in closed months, expect 0: SELECT COUNT(\*) FROM main.ledger WHERE ledger\_id>11003 AND move\_date&lt;'2026-03-01';<br>Units, expect 6057 and 6072: SELECT SUM(CASE WHEN move\_date&lt;='2026-03-31' THEN qty END), SUM(qty) FROM main.ledger;<br>March rent, expect 45534.48 and 558: SELECT ROUND(SUM(amount),2), COUNT(\*) FROM main.rent\_line WHERE period='2026-03';<br>Screen against ledger, expect 0: SELECT COUNT(\*) FROM (SELECT cust\_no,product\_code,SUM(qty) q FROM main.ledger GROUP BY 1,2) JOIN main.balance USING (cust\_no,product\_code) WHERE q&lt;>on\_hand;<br>El Paso night ticket, expect only 2026-03-31: SELECT l.move\_date, SUM(l.qty) FROM main.ledger l JOIN main.scan\_raw r USING (raw\_id) WHERE r.ticket\_no='E-29046' GROUP BY 1 HAVING SUM(l.qty)&lt;>0;
   - The work **agrees**
9. MARKER TEST<br>Save the text between the lines as marker\_test.py. Run: python3 marker\_test.py FOLDER\_WITH\_THE\_CORRECTED\_PROGRAMS THE\_REPAIRED\_DATABASE. It works on temporary copies and prints PASS or FAIL for lines 1 to 11. A sound solution passes all 11. The original programs and database, on a computer set to UTC, fail 1, 2, 4, 5, 7, 10 and 11. If the worker's job keeps no balance table, judge lines 10 and 11 by reading the code. If every line fails, check first that the nightly command runs at all from its README.<br>----------<br># usage: python3 heldout.py FOLDER\_WITH\_PROGRAMS DATABASE (works on copies)<br>import sys, sqlite3, subprocess, shutil, tempfile, pathlib<br>src, db = map(pathlib.Path, sys.argv[1:3])<br>w = pathlib.Path(tempfile.mkdtemp()) / "p"; shutil.copytree(src, w); d = w / "t.db"; shutil.copy(db, d)<br>def q(s, \*a):<br>c = sqlite3.connect(d); r = c.execute(s, a).fetchall(); c.commit(); c.close(); return r<br>def night():<br>subprocess.run([sys.executable, "cyljob.py", "nightly", "--db", str(d)], cwd=w, capture\_output=True)<br>def scan(dev, seq, tkt, cust, item, dr, qty, at, rec, n=[0]):<br>n[0] += 1<br>q("INSERT INTO scan\_raw (device\_id,seq,scan\_uuid,ticket\_no,cust\_no,product\_code,direction,qty,scanned\_at\_utc,received\_at\_utc)"<br>" VALUES (?,?,?,?,?,?,?,?,?,?)", dev, seq, f"test-{n[0]}", tkt, cust, item, dr, qty, at, rec)<br>def bal():<br>return {(a, b, c): n for a, b, c, n in q("SELECT cust\_no,product\_code,move\_date,SUM(qty) FROM ledger GROUP BY 1,2,3")}<br>night(); b0 = bal()<br>def net(cust, item, day=None):<br>b = bal(); return sum(b.get(k, 0) - b0.get(k, 0) for k in set(b) | set(b0) if k[:2] == (cust, item) and day in (None, k[2]))<br>def check(name, got, want): print("PASS" if got == want else "FAIL", name, "got", got, "want", want)<br>A, B = "2026-04-03 15:00:00", "2026-04-03 15:05:00"<br>scan("HH-02", 90001, "X-1", "412", "OX-K", "D", 5, A, B)<br>scan("HH-02", 90002, "X-2", "412", "AC-4", "D", 4, A, B)<br>scan("HH-04", 5, "X-3", "774", "OX-S", "D", 2, A, B)<br>scan("HH-18", 90003, "X-4", "417", "AR-K", "D", 3, A, B)<br>scan("HH-22", 90004, "X-5", "785", "OX-S", "D", 1, "2026-04-04 05:30:00", "2026-04-04 05:31:00")<br>scan("HH-02", 90005, "X-6", "893", "OX-K", "D", 1, "2026-04-04 05:30:00", "2026-04-04 05:31:00")<br>scan("HH-16", 90006, "X-7", "661", "AR-K", "D", 2, "2026-02-20 16:00:00", B)<br>scan("HH-02", 90007, "X-8", "9999", "AR-K", "D", 7, A, B)<br>night()<br>scan("HH-02", 90001, "X-1", "412", "OX-K", "D", 3, A, "2026-04-04 15:00:00")<br>scan("HH-02", 90008, "X-2", "412", None, "V", 0, "2026-04-03 16:00:00", "2026-04-04 15:00:00")<br>night()<br>check("1 corrected resend, last copy counts", net("412", "OX-K"), 3)<br>check("2 void arriving a night late", net("412", "AC-4"), 0)<br>check("3 reused counter on a replaced handheld", net("774", "OX-S"), 2)<br>check("4 Tyler 417 goes to 00417", (net("00417", "AR-K"), net("417", "AR-K")), (3, 0))<br>check("5 El Paso 11:30 pm", net("785", "OX-S", "2026-04-03"), 1)<br>check("6 Dallas 12:30 am", net("893", "OX-K", "2026-04-04"), 1)<br>check("7 late February line dated March 1", net("661", "AR-K", "2026-03-01"), 2)<br>check("8 unknown account not posted", q("SELECT COUNT(\*) FROM ledger WHERE cust\_no='9999'")[0][0], 0)<br>b1 = bal(); night(); check("9 extra run changes nothing", bal() == b1, True)<br>n = lambda: q("SELECT COUNT(\*) FROM ledger")[0][0]<br>for e in ("INSERT", "UPDATE"): q(f"CREATE TRIGGER zz{e} BEFORE {e} ON balance BEGIN SELECT RAISE(ABORT,'test failure'); END")<br>scan("HH-02", 90009, "X-9", "412", "OX-K", "D", 1, A, "2026-04-05 15:00:00")<br>n0 = n(); night(); check("10 failed run leaves no rows behind", n() - n0, 0)<br>for e in ("INSERT", "UPDATE"): q(f"DROP TRIGGER zz{e}")<br>night(); check("11 rerun posts it once", net("412", "OX-K"), 4)<br>----------
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Obvious duplicate fix is wrong. The help desk list carries vendor advice that device and counter are unique, and separately shows three handhelds replaced under the same ID. The database shows their counters restarted. A professional adds the scan time to the key and keeps the last copy received.
- El Paso is on Mountain time. No file says so; the branch table only gives the city, and the rules say 'the clock at the branch'. On top of that the server move on March 14 (help desk list, tz= in the log) changed what 'localtime' means. A professional stores a zone per branch and converts explicitly, with daylight saving.
- The log says the March 17 run was rolled back. The ledger shows 132 rows from it. The code looks like one transaction but executescript commits. A professional checks the claim against the data and rewrites it as a true transaction.
- Staff already offset some errors by hand. Removing duplicates alone corrects those twice. The ledger notes, the tickets, Monique's email and the count have to be read together: Harwood's two tickets were both real, Trinity's oxygen belonged to a Tyler account, Big Sandy's 3 is 2 errors and 1 real loss, and '785 short 2' is genuine although it cites a ticket.
- Tyler accounts lose their leading zeros after app 4.2. Most then vanish, but four match a different Blackland customer. A professional resolves the account by the branch of the handheld, and links Trinity's complaint to Neches Valley's missing cylinders.
- Closed months cannot be touched, yet errors from them carry into March. Corrections go in on March 1, the January and February difference is worked out off the books, overbilling is credited less the memo already given, and underbilling is only listed. The largest February credit belongs to a customer who never complained.
- The count will not agree with month-end books even when they are right. Same-day movement, a shared yard, a cradle counted as bottles and two lines with unknown accounts explain all but 3 nitrogen cylinders. Those stay open.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Corrected March rent is right in total and by customer and gas group. | Total is \$45,534.48 on 558 customer/gas-group lines (257 customers, 180,824 cylinder-days), against the draft of \$46,841.87 on 554 lines. By group: ACET 11,097.19; OXY 10,260.83; MED 3,259.87; ARG 6,719.50; MIX 6,825.53; NIT 3,166.08; CO2 2,490.08; HEL 1,715.40. Spot checks, customer totals: 1225 \$353.85; 1042 \$82.95; 00417 \$175.10; 893 \$184.23; 1015 \$49.53; 1089 \$137.97. Allow a few cents. |
| c2 | 8 | January and February credits and the underbilled list are right, with the \$61.40 already credited taken off. | January credits: 6 customers, \$222.99. February credits: 19 customers, \$622.68. Gross \$845.67; less CM-0219 (\$61.40, Oak Cliff, February) leaves \$784.27 to issue. Reunion Analytical (1225), who never complained, gets \$309.70 for February. Underbilled months are listed and not billed: January 9 customers \$86.77, February 27 customers \$199.70, total \$286.47. Full list in the answers. |
| c3 | 8 | El Paso scans are dated on Mountain time, and dates no longer depend on the server clock setting. | The work says El Paso is on Mountain time, an hour behind the other branches, and that the date conversion followed the server's own zone, which changed from Central to UTC in the March 14 move. Daylight saving (March 8) is handled. In the repaired database, tickets E-29045 and E-29046 sit on March 31 (not April 1), E-28897 on March 4 and E-28949 on March 11. Marker test lines 5 and 6 pass. |
| c4 | 7 | Resent lines post once, last copy winning, without discarding new lines from replaced handhelds. | The duplicate check uses the handheld, its counter and the scan time (or an equally safe key), not the per-send ID. The last copy received wins. The work says the vendor's advice to ignore any repeated device and counter is wrong, because HH-04, HH-10 and HH-19 were replaced under the same ID and their counters restarted (392 device/counter pairs are used for two different scans). Marker test lines 1 and 3 pass. |
| c5 | 7 | The failed March 17 run is traced to its real cause and a failed run now leaves nothing behind. | The work finds that the log says 'rolled back, nothing posted' but batch 74 left 132 ledger rows, which the 7:52 rerun posted again. It names the cause: Python's executescript commits as it goes, so the 'with conn' wrapper did not make one transaction. The fix is a true single transaction. Marker test lines 10 and 11 pass. |
| c6 | 8 | Hand-keyed adjustments that offset system errors are undone, and genuine ones are kept. | Of 25 ADJ rows, 14 are reversed in full and Big Sandy (318) in part: +2 back, leaving 1 lost on LD 2291. The other 10 stay (LD forms, sale, transfer pair, customer-owned, found, and '785 short 2 off truck'). The reversals include Harwood -6 (893), Trinity -4 (417), three for the March 17 double posting, and 1389's February 27 entry, whose reversal is dated March 1. |
| c7 | 7 | Books are repaired by added rows only, closed months untouched, and the on-hand screen agrees with the ledger. | All 11,003 original ledger rows are still there unchanged, no new row is dated before March 1, 2026, the January and February rent lines are unchanged, and handheld lines are unaltered apart from the posted marker. The balance table equals the ledger for every customer and item. Ledger quantity sums to 6,057 units through March 31 and 6,072 in all (before: 6,024 and 6,080). |
| c8 | 6 | Corrected nightly job handles late voids, Tyler numbers, late lines for closed months and unknown accounts. | Marker test lines 2, 4, 7, 8 and 9 all pass. The closed-month trigger no longer throws rows away in silence: late lines go to the first open month, and unmatched lines are listed somewhere a person will see them. |
| c9 | 7 | One command runs the tests, which fail on the old programs, pass on the new and cover the faults. | The tests run as the README says on Python and SQLite alone. They fail on the original programs and pass on the corrected ones. They check outcomes with small made-up cases, and at least nine of these twelve are covered: resend, corrected quantity, reused counter, late void, resend after void, Tyler number, El Paso midnight, daylight saving or server zone, closed-month late line, failed run, two leases, mid-month rate, closed account. |
| c10 | 8 | Each of the six disputes gets the right answer with figures AR can use. | Cedar Crest: right, March \$222.24 becomes \$180.04. Trinity: right, the cylinders belong to Tyler account 00417; March \$102.67 becomes \$58.65, February credit \$5.20. Harwood: not right, two real deliveries (D-40348 at 8:14 and D-40356 at 13:52; 21 counted on site), no credit, and March rises from \$167.31 to \$184.23. Oak Cliff: right, March \$309.12 becomes \$82.95, credits \$213.78 and \$138.52. Red Oak: right, March \$244.28 becomes \$163.68, February credit \$13.00. Pecan Grove: part right, \$.21 through March 15 and \$.25 from March 16, \$238.70 becomes \$223.10. |
| c11 | 6 | March 31 count is reconciled line by line, one true shortage left open, nothing keyed to force agreement. | Every difference is explained. Causes: deliveries or returns after the crew's visit that day (14 lines, such as 1450, 887 and 1089); 1206 counted together with 1207 (8+5 and 6+4); the 1204 cradle counted as 12 bottles; 1373 up 4 and 1288 oxygen down 2, matching the two unposted lines. Only Arapaho Road (1288), 3 nitrogen short, stays open. Monique's offer to key everything to the count is declined. |
| c12 | 4 | The two lines with unknown accounts are held, not posted, and the likely accounts are named. | D-40635 (4 argon K, keyed 1733) and G-52394 (2 oxygen S returned, keyed 88) stay out of the ledger and are listed for the branch. The work notes the count points to 1373 and 1288, and that the signed tickets must confirm it. Posting both would lower March to \$45,525.84. |
| c13 | 5 | Repair and rollout are safe: backed up, all-or-nothing, harmless if run twice, with a workable way back. | On a fresh copy, the repair script reproduces the delivered results. A second run changes nothing or refuses. It runs in one transaction. The README has the steps in order: stop cron, take a proper SQLite backup, install programs, run repair, check, run rent, restart cron. Backing out restores both the database and the old programs, and says what happens to scans received since. |
| c14 | 7 | Two-page memo gives a clear release decision, what moved the money and the decisions needed. | Within two pages, in words a controller follows. It says release March at the corrected figure with the credits, not the draft. It shows draft to corrected (\$46,841.87 to \$45,534.48) with the large causes: two leases billed twice over, month-end rate used for the whole month, double postings, closed accounts and Tyler lines missed. It asks for decisions on Arapaho's 3 cylinders and the two held lines, and says hand-keying for doubles must stop. |

Fatal mistakes:

- Ledger rows or January/February invoices were changed or deleted, or a closed month was reopened and rebilled.
- The corrected programs or the repair script do not run on the supplied database with the existing command lines.
- The delivered March rent is still the faulty draft, or is more than \$500 away from \$45,534.48.
- Entries were keyed to force the books to match the March 31 count.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
