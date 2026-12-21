# Prepare the August warehouse database change packet

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Administrators](../README.md) › everyday assignment for O\*NET task 1309

> **O\*NET task:** Review procedures in database management system manuals to make changes to database.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Read the PostgreSQL manual pages and write the change script, backout script and run sheet for seven approved changes to a cold-storage warehouse database. |
|:---|:---|
| Employer (invented) | Shingle Creek Cold Storage, Minneapolis, MN |
| To hand over | SQL change script, SQL backout script and Word run sheet |
| Time a person needs from scratch | **14 hours** (three estimates: 12, 14, 15) |
| Left for a person after the AI | **43 minutes**, so 94.9% of a person's time is saved (three judges: nothing, nothing, 25 minutes; three more on the confirmed mistakes: 36 minutes, 43 minutes, 50 minutes) |
| Mistakes that matter | **4** |
| The AI worked for | 28 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **Shingle Creek Cold Storage**, Minneapolis
>
> **To:** Database administrator  
> **From:** Selam Welch, operations systems  
> **Date:** Tuesday, August 18, 2026  
> **Re:** August change packet for the WMS database
>
> Hi,
>
> It's that time of the month again. I signed off on seven change requests for this Sunday, August 23. They're the ones marked "Approved - Aug 23" on the Open tab of the request log, 26-028 through 26-034. Leave the parked one and the two new ones alone.
>
> Could you go through the manual pages for each of them and put together the packet? Same three files as always:
>
> - `2026-08_wms_change.sql`
> - `2026-08_wms_backout.sql`
> - `2026-08_wms_runsheet.docx`
>
> Tyler is running it again, and he'll be on his own with it at 1:30 in the morning. Plain steps, please, and tell him what he should see and what to do if he doesn't. The blast freezer crew will be scanning and the temperature gateway will be writing the whole time, so keep those moving like we always do.
>
> What's in the folder:
>
> - `change_request_log.xlsx`: what everybody asked for
> - `wms_schema_2026-08-17.sql`: schema dump from yesterday
> - `prod_checks_2026-08-17.txt`: row counts, sizes and timings Tyler pulled yesterday
> - `pg16_manual_pages.pdf`: the manual sections we use for this
> - `db_change_procedure.docx`: our house rules
> - July's change script, backout script and run sheet, so this one looks like the last one
>
> Don't run anything on production. If you want to load the schema into a scratch database and try things out there, go for it.
>
> If I could have it by end of day Thursday, Tyler gets Friday to read it through and ask questions.
>
> Thanks!
>
> Selam

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-07\_wms\_backout.sql](inputs/2026-07_wms_backout.sql) · SQL code, 1 KB
- [2026-07\_wms\_change.sql](inputs/2026-07_wms_change.sql) · SQL code, 3 KB
- [2026-07\_wms\_runsheet.docx](inputs/2026-07_wms_runsheet.docx) · Word document, 37 KB
- [change\_request\_log.xlsx](inputs/change_request_log.xlsx) · Excel workbook, 10 KB
- [db\_change\_procedure.docx](inputs/db_change_procedure.docx) · Word document, 38 KB
- [pg16\_manual\_pages.pdf](inputs/pg16_manual_pages.pdf) · PDF, 24 KB
- [prod\_checks\_2026-08-17.txt](inputs/prod_checks_2026-08-17.txt) · text, 12 KB
- [wms\_schema\_2026-08-17.sql](inputs/wms_schema_2026-08-17.sql) · SQL code, 86 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [2026-08\_wms\_backout.sql](output/2026-08_wms_backout.sql) · SQL code, 14 KB
- [2026-08\_wms\_change.sql](output/2026-08_wms_change.sql) · SQL code, 24 KB
- [2026-08\_wms\_runsheet.docx](output/2026-08_wms_runsheet.docx) · Word document, 40 KB

2026-08\_wms\_runsheet.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="2026-08_wms_runsheet.docx, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="2026-08_wms_runsheet.docx, page 2" width="420"></a>

Covering note. The graders had it too.

> Selam,
>
> The August packet is ready for Tyler to read Friday. The seven requests became 11 steps, and Tyler should expect 40 to 75 minutes in all. Nothing was run on production.
>
> I loaded your schema into a scratch PostgreSQL 16 database with made-up data, including a full-size scan table and two full-size months of readings. I ran the change and the backout there while simulated scans and gateway writes kept going. The longest any scan waited was about half a second. The full backout put everything back except the new status, which can't be removed. I also made several steps fail on purpose and restarted from them.
>
> **Please settle these before Sunday**
> 1. **Does the app know about `recall_hold`?** Lisa should check. The on-hand screen and portal will handle it, but any QA screen that asks only for `qa_hold` will stop showing the 43 recalled pallets. If that's a problem, pull steps 4 and 5, because the new status can't be removed once it's in.
> 2. **Are those the right 43 pallets?** Judith should look over the list. I took every QA-hold pallet whose note starts with "recall", in any capitalization, the same way Tyler counted. Their last-updated time will change to Sunday morning; the old times are saved.
> 3. **Do new agency workers get set up before their first shift?** Jeanette should confirm. After step 8 the database refuses scans from anyone not in the employee table.
> 4. **Do the app or the ASN import have their own 15-character limit on lot numbers?** That's also for Lisa. I could only fix the database side.
>
> **Good to know**
> - **New months go in first.** Without September, the gateway's readings start failing at midnight on August 31. If Sunday is called off, step 1 still has to go in before then.
> - **The sensor index is the long step, 30 to 65 minutes.** That's my estimate from Tyler's past timings. Scans and readings continue while it builds. It shouldn't start after 3:45, and if it's cut off, the finished months are kept.
> - **Some steps can only be undone for a while.** The longer lot numbers can be undone only until the first one over 15 characters is saved. The archived months can be undone only until Tyler drops those tables.
> - **One difference from July:** Tyler can restart at any step, or undo a single step, by adding a step number to the command. The run sheet shows how. Without a number, the backout script undoes the whole night.
>
> Files are in /work/output:
> - 2026-08_wms_change.sql
> - 2026-08_wms_backout.sql
> - 2026-08_wms_runsheet.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 43 minutes | 4 | 0 |
| Without it | 54 minutes | 4 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All seven approved changes are covered, and both scripts ran cleanly start to finish on a scratch copy. The remaining gaps concern unlikely trouble on the night, harm no data, and Tyler has Friday for questions.
- **Nothing** (the middle answer). All seven changes are covered, and both scripts ran cleanly on an empty copy of the database. The gaps concern rare mishaps, the run sheet is clearer than July's, and Tyler has Friday to ask questions.
- **23 minutes**. The scripts cover all seven requests and keep scanning and temperature readings moving. But Tyler works alone at night, and the run sheet leaves him without an answer, or with a wrong one, in a few failure cases.
  - Tell Tyler what to do when a step is still stuck after ten minutes: whether to cancel it, end the blocking session or skip ahead, and to which step. (10 minutes)
  - Correct the step 2 advice: if removing old months was cut off, it must be finished before step 11, otherwise step 11 should be left for another night. (8 minutes)
  - Name the step to skip to after three failed tries on steps 3, 5, 8 and 9, including any undo needed first. (5 minutes)

So the judges left nothing to do. But 4 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **49 minutes**
  - Rewrite the run sheet's advice for steps 2 and 11, and the "never go back" line, so Tyler finishes an interrupted step 2 before starting step 11. (12 minutes)
  - Say what to do after ten minutes: how to find and end the blocking session, when to cancel instead, and where to restart for each step that can stick. (15 minutes)
  - In the "If not" boxes for steps 3, 5, 8 and 9, name the step to go to after three lock timeouts, including any undoing needed first. (7 minutes)
  - State in the run sheet and backout script that undoing steps 5 and 8 needs their saved tables kept, and correct the false "never went in" messages. (15 minutes)
- **54 minutes** (counts)
  - In the run sheet, replace step 2's "start at step 3" advice and correct step 11's: a half-removed month must be finished by rerunning step 2 before step 11 starts. (12 minutes)
  - Extend the "just sits there" note: after ten minutes, say who may be disconnected and how, when to cancel instead, and which step to go to next. (15 minutes)
  - In the "If not" column for steps 3, 5, 8 and 9, add where to go after three lock timeouts: steps 4, 6, 10, and backout 8 then 10. (7 minutes)
  - State in the run sheet and backout script that undoing steps 5 and 8 needs their saved tables kept, and make the script report a missing table truthfully; test it. (20 minutes)
- **55 minutes**
  - Rewrite the run sheet's advice for steps 2 and 11, and the "never go back" line, so an interrupted step 2 is always finished before anything later runs. (15 minutes)
  - Add to the run sheet what Tyler does after ten minutes: when to end the blocking session, when to cancel, and where to restart for steps 2, 6, 7 and 11. (15 minutes)
  - In the "If not" column, name where to go after three lock timeouts: step 3 to 4, 5 to 6, 8 to 10, and 9 to 10 after backing out step 8. (5 minutes)
  - Say in the run sheet and backout script that steps 5 and 8 need their saved tables kept, and make the script report missing tables truthfully, then test it. (20 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. If removing the old months (step 2) is interrupted, the run sheet says to move on to step 3. Step 11 then fails on the half-removed month, and its advice to start step 11 again fails every time. Tyler must finish step 2 first. *(does not work)*
2. The run sheet says a stuck step should be given ten minutes, then stops. It never says whether to cancel, end the blocking session or skip ahead, though a busy session could block it indefinitely and Tyler is alone at night. *(missing)*
3. After three lock timeouts Tyler is sent to the "If not" column, but for steps 3, 5, 8 and 9 it only says to start the same step again. It should name the step to skip to. *(reasoning or advice)*
4. The packet says steps 5 and 8 can be undone any time. Both need saved tables in the archive area, which is cleared by hand. Once those are gone, the backout wrongly reports the step "never went in" and undoes nothing. *(fact or figure)*

The verdict: All seven changes are correct, keep scans and temperature readings moving, and ran and backed out cleanly on a test copy. The weak spot is the run sheet's recovery advice: an interrupted step 2 makes step 11 fail repeatedly, and some instructions lead nowhere.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | about the same | about the same |
| What it does best | All seven changes run cleanly start to finish without blocking scans or readings, can be restarted at any step, and back out to the original schema. | All seven changes go in with lock-light methods that keep freezer scans and temperature readings moving, with checks before and after every step. | All seven changes are built so freezer scans and temperature readings keep flowing, with a safe order, built-in stops and a simple restart at any step. |
| What holds it back | The run sheet's advice for rare trouble, such as a stuck step, repeated lock timeouts or an interrupted step 2, leaves Tyler without a clear next move. | The run sheet's failure advice has gaps: a stuck step, repeated lock timeouts or a half-finished step 2 can leave Tyler without a working next move. | The run sheet's rescue advice runs out when a step stays stuck, keeps timing out, or the old-month removal is left half done. |
| Why this grade | I ran both scripts on a scratch copy without data; every step worked and the backout restored the original structure. The lock handling is expert. The flaws affect only unlikely failures, and Friday's read-through could catch them. | The scripts make all seven changes without stopping the warehouse, can be restarted, and follow house rules closely. The flaws sit in unlikely failure paths and take a few edited lines to fix before Sunday. | The scripts handle all seven requests correctly without stopping the warehouse, which many professionals would slip on. The gaps are in instructions for unlikely failures; they could cost Tyler time or a postponed step, not data. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All seven changes are covered, rehearsed, and keep scanning and temperature readings running. The run sheet's gaps concern rare repeated failures, where the worst result is a step postponed. July's sheet had similar gaps, and Tyler can ask Friday.
- **Nothing** (the middle answer). All seven changes are covered, rehearsed on a test copy, and keep scans and temperature readings moving. The gaps affect only unlikely failures, where the worst result is one index postponed, and Tyler has Friday for questions.
- **25 minutes**. The scripts do all seven requests safely and keep scans and readings moving. But Tyler works alone at night from the run sheet, and a few of its \"if it goes wrong\" instructions lead to a dead end.
  - Correct the run sheet so that if removing an old month is cut off, Tyler finishes step 2 before step 11, and drop "you never need to go back". (10 minutes)
  - Say on the run sheet what Tyler does when a waiting step passes ten minutes: when to cancel it, and which step to go to next. (10 minutes)
  - For steps 3, 5, 8 and 9, state which step Tyler goes to after three lock timeouts, instead of sending him back to the same step. (5 minutes)

So the judges left nothing to do. But 4 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **36 minutes**
  - Reword step 2, the step 11 entry and the "never go back" line: a cut-off step 2 must be finished before step 11, otherwise skip step 11 that night. (12 minutes)
  - In the "just sits there" note, say to press Ctrl-C after ten minutes, then give the retry and next step for each of steps 2, 6, 7 and 11. (12 minutes)
  - Correct the message, and add to the run sheet and backout script's limits that the 43 pallets keep a new last-updated time, with the originals saved in the archive table. (6 minutes)
  - In the "If not" column, add where to go after three lock timeouts: step 3 to 4, 5 to 6, 8 to 10, and 9 to backout step 8, then 10. (6 minutes)
- **43 minutes** (counts)
  - Change the run sheet's step 2 instructions and its "never need to go back" line: later steps may run, but step 2 must finish before step 11 starts, otherwise skip step 11. (12 minutes)
  - Add to the run sheet, for steps 2, 6, 7 and 11, that after ten minutes Tyler presses Ctrl-C, and say what to clean up, retry or start next. (15 minutes)
  - State in the message, run sheet and backout script's limits that undoing step 5 leaves the 43 pallets with a new last-updated time, and where the originals are saved. (8 minutes)
  - In the "If not" column, add where to go after three lock timeouts: step 3 to 4, step 5 to 6, steps 8 and 9 to 10, noting anything left unfinished. (8 minutes)
- **50 minutes**
  - Rewrite the step 2 and step 11 instructions and the "never go back" line, so a half-removed month is finished before step 11, with exact restart commands. (20 minutes)
  - Tell Tyler to press Ctrl-C after ten minutes of waiting, how to tell waiting from slow work, and where to go next for steps 2, 6, 7 and 11. (15 minutes)
  - State in the message, run sheet and backout script's limits that the 43 pallets keep a new last-updated time, and where the original times are saved. (7 minutes)
  - In the "If not" boxes for steps 3, 5, 8 and 9, add where to go after three lock timeouts, including any undo needed first. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. If step 2 is cut off while removing an old month, the run sheet says carry on from step 3. Step 11, the long index job, then fails on every retry. Tyler must finish step 2 first, but the sheet says he never needs to go back. *(does not work)*
2. For a step that just sits waiting, the run sheet says to give it ten minutes and then stops. These steps never time out, so Tyler, alone at night, needs to be told when to cancel and where to go next. *(missing)*
3. The message says a full backout restores everything except the new status. The 43 recalled pallets actually keep a new last-updated time, not their original one. The run sheet and the backout script's list of limits leave this out. *(fact or figure)*
4. After three lock timeouts the run sheet sends Tyler to the "If not" column. For steps 3, 5, 8 and 9 that only says to start the same step again. It should say which step to go to next. *(reasoning or advice)*

The verdict: All seven changes are handled correctly, and the scripts ran cleanly on a test copy while following the house rules. The weak spot is the run sheet's trouble instructions, which can leave Tyler stuck, and the message overstates what the backout restores.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | All seven changes run cleanly without blocking scans or temperature readings, and the backout returns the database structure to its starting point except the new status. | All seven changes use methods that keep scans and temperature readings moving, with checks, saved old values and a working restart for each step. | All seven changes run cleanly from one restartable script, using methods that keep freezer scans and temperature readings moving, with a working step-by-step backout. |
| What holds it back | The run sheet's failure advice has gaps: a cut-off step 2, a step that hangs, and repeated lock timeouts leave Tyler without a correct next move. | Some run sheet recovery directions are incomplete: what to do after three lock timeouts, a step that keeps waiting, or a half-finished step 2. | Some run sheet failure instructions loop or mislead: an interrupted step 2 blocks step 11, and stuck steps lack a clear cancel point. |
| Why this grade | The scripts ran start to finish on a test copy, and the method keeps the warehouse working. It raises the right questions beforehand. The flaws sit in rare failure cases and could be fixed on Friday. | The scripts handle every hard part correctly, were rehearsed on a scratch copy, and raise the right questions before Sunday. The gaps affect unlikely failure paths and can be fixed in a few lines on Friday. | I ran both scripts on an empty copy of the database; the changes went in and backed out cleanly. The run sheet's gaps affect unlikely failures, and most professionals would leave more gaps than this. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Loaded the schema dump into scratch PostgreSQL 16 with made-up data and ran the whole change script while simulated scans and gateway writes ran: exit 0, every before/after check matched the script's and run sheet's expected values, no scan or gateway write failed
- Worked out the retention myself: keep Aug 2023-Jul 2026 plus Aug 2026, so May/Jun/Jul 2023 come off and Sep/Oct/Nov 2026 go on with -05/-06 bounds: matches
- Compared schema dumps before and after the full backout: identical except for recall\_hold and the two archive.bk\_ tables
- Compared pallet data after the full backout: status is restored, but updated\_at on all 43 moved pallets is not
- Cancelled step 2 in the middle of a detach and restarted with from=2: it finalized the pending month, detached the others and archived all three
- Cancelled step 11 partway and restarted with from=11: it dropped the invalid index, built only the missing months, and the parent index came out valid with 40 attached
- Ran backout step 2 alone with the sensor index in place, then step 3 alone with step 5 in place: both worked; view definition and grants kept
- Checked lock levels, transaction-block rules and the manual page references against the supplied PostgreSQL 16 pages: correct
- Checked CR coverage, object names, the 1,318 / 43 / 131 / 88 counts and the disk estimate (about 6 GB): correct
- Looked at all three run sheet page images: readable, nothing cut off, three pages as the procedure asks

Inspector 2:

- Loaded the schema into a scratch PostgreSQL 16 with 17.9M scans, 912k pallets and 40 months of readings. The change script ran clean from top to bottom, and every check matched the run sheet.
- Ran simulated scans, lot lookups and gateway inserts during the change. There were no errors and the longest wait was under 0.1 sec.
- Full backout: the schema matched the original except for recall\_hold and the two before-image tables, as disclosed.
- Single-step backouts for steps 1 to 3 and 5 to 11 all worked, including step 2 with the sensor index in place.
- Views, grants and comments after step 3 match the original. The on-hand figures for recalled lots are unchanged by step 5.
- The month roll is right: Aug 2023 to Jul 2026 plus Aug 2026 stay online, and the time-zone offsets on the new months are correct.
- Checked the manual page references, expected counts and the go/no-go and latest-start times against the inputs. They are consistent.
- Held a reader open on temp\_reading so step 2 hung, pressed Ctrl-C, then followed the run sheet's 'Still failing: start at step 3'. Step 11 failed, and failed again the same way on retry.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 26-028: customer\_lot\_no goes from varchar(15) to varchar(40) on wh.lot and wh.asn\_line. No table rewrite. ALTER on lot fails while v\_on\_hand, v\_portal\_inventory (built on v\_on\_hand) and v\_lot\_trace exist, so all three are dropped and recreated in one transaction, with their comments and grants: v\_on\_hand and v\_lot\_trace SELECT to wms\_app and wms\_report, v\_portal\_inventory SELECT to wms\_portal and wms\_report. ANALYZE afterwards.
   - The work **agrees**
2. 26-029: ALTER TYPE wh.pallet\_status ADD VALUE 'recall\_hold' AFTER 'qa\_hold' must be committed before the value is used. v\_on\_hand must include recall\_hold in its WHERE status list (counted on hand) and exclude it from cases\_available. 43 pallets (qa\_hold with note starting RECALL) move, leaving 88 on qa\_hold (131 - 43). Before-image in archive.bk\_26\_029\_pallet. An enum value cannot be removed, so backout moves pallets back and leaves the value.
   - The work **agrees**
3. 26-030: scan\_event has 17.9 million rows and a scan takes about 27 seconds, over the 10-second blocking limit. Add CHECK (pallet\_id IS NOT NULL) NOT VALID, VALIDATE (SHARE UPDATE EXCLUSIVE), SET NOT NULL (scan skipped), then drop the check. Nulls now: 0.
   - The work **agrees**
4. 26-031: save and update 1,318 rows (employee\_id 2031: 611, 2044: 498, 2052: 209) to 900, then add fk\_scan\_event\_employee NOT VALID and VALIDATE it as a separate committed step. Before-image in archive.bk\_26\_031\_scan\_event.
   - The work **agrees**
5. 26-032: CREATE INDEX CONCURRENTLY ix\_scan\_event\_employee\_id\_scanned\_at (or similar name) on (employee\_id, scanned\_at), equality column first; DROP INDEX CONCURRENTLY wh.ix\_scan\_event\_device. Neither can be in a transaction block. Check indisvalid.
   - The work **agrees**
6. 26-033: add y2026m09, y2026m10, y2026m11. Detach y2023m05, y2023m06, y2023m07 (36 full months before August 2026 start August 2023) with DETACH PARTITION ... CONCURRENTLY, outside a transaction block; allowed because there is no default partition. Then SET SCHEMA archive, not dropped. 40 - 3 + 3 = 40 partitions at the end.
   - The work **agrees**
7. 26-034: CONCURRENTLY is not supported on the partitioned parent, and a plain build would block gateway inserts for many minutes. Create the index ON ONLY wh.temp\_reading (sensor\_id, read\_at), build each online month CONCURRENTLY, then ALTER INDEX ... ATTACH PARTITION for each. Parent indisvalid becomes true only when all 40 partitions are attached; later PARTITION OF months get it automatically. At about 35 seconds a month for 37 months with data, roughly 20 to 25 minutes.
   - The work **agrees**
8. Backout limits: going back to varchar(15) works only until a lot number longer than 15 is stored; recall\_hold stays in the type; detached months can be re-attached only until Tyler drops them; dropping the new months loses readings once September data arrives.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
