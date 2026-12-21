# Add apartment turnovers to work order system

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Analysts](../README.md) › everyday assignment for O\*NET task 3470

> **O\*NET task:** Expand or modify system to serve new purposes or improve work flow.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Extend a housing nonprofit's in-house work order system so apartment turnovers release their own step-by-step work orders, absorb the tracking spreadsheet, and appear on the Monday report. |
|:---|:---|
| Employer (invented) | Convent Hill Housing Services, New York, NY |
| To hand over | Database upgrade script, two updated Python scripts, updated README and the 1/12/2026 Monday report workbook |
| Time a person needs from scratch | **20 hours** (three estimates: 20, 20, 22) |
| Left for a person after the AI | **45 minutes**, so 96.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 40 minutes, 45 minutes, 45 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Wei Ross <wross@conventhillhousing.org>  
> **To:** Sara Reid <sreid@conventhillhousing.org>  
> **Cc:** Kai Jacobs  
> **Date:** Tue, Jan 13, 2026, 9:34 AM  
> **Subject:** Turnovers in WOTS
>
> Hey Sara,
>
> Doris and Jack want WOTS to handle apartment turnovers, not just repairs and PMs. Right now Doris runs them off a spreadsheet and emails each crew when it's their turn. She also keys the punch list and paint jobs in as repairs, so Jack's repair aging looks worse than it really is.
>
> What we're after: somebody opens a turnover on an apartment, and the work orders go out by themselves, one step after another, as each gets closed. Nightly can do that, same as it does the PMs. Doris wrote up the steps and Jack's email says what he wants on Mondays. Her tracker comes in too, finished ones included.
>
> Can you send me back:
>
> - an upgrade script (SQL or Python, your call) that takes the current database to the new version and loads the tracker
> - nightly.py and monday_report.py, updated
> - README.txt, updated. Kai's building the turnover screen from it, so he needs to see the new tables and what the screen has to write
> - the Monday report for 1/12 as .xlsx, run off an upgraded copy, so I can hold it up next to the one that went out yesterday
>
> workorders.db is a copy from Monday morning, right after nightly ran. Doris isn't touching the tracker again until we've switched over, and she'll keep going by email till then. I'll back up the live one and run your upgrade Thursday night, so it should go through clean in one shot or not at all.
>
> Other than Doris's turnover jobs coming out of the repairs, none of Jack's existing numbers should move.
>
> Keep it to plain Python and openpyxl like the rest of it. Nothing fancy.
>
> Thanks!  
> Wei

Files that came with it ([all of them as text](inputs-as-text.md)):

- [README.txt](inputs/README.txt) · text, 3 KB
- [Re\_ turnovers on the Monday report.eml](inputs/Re_%20turnovers%20on%20the%20Monday%20report.eml) · email, 2 KB
- [Turnover Tracker.xlsx](inputs/Turnover%20Tracker.xlsx) · Excel workbook, 9 KB
- [Turnover steps - Doris.docx](inputs/Turnover%20steps%20-%20Doris.docx) · Word document, 37 KB
- [WOTS\_Monday\_2026-01-12.xlsx](inputs/WOTS_Monday_2026-01-12.xlsx) · Excel workbook, 14 KB
- [monday\_report.py](inputs/monday_report.py) · Python code, 6 KB
- [nightly.py](inputs/nightly.py) · Python code, 3 KB
- [workorders.db](inputs/workorders.db) · SQLite database, 332 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [monday\_report.py](output/monday_report.py) · Python code, 11 KB
- [nightly.py](output/nightly.py) · Python code, 6 KB
- [README.txt](output/README.txt) · text, 9 KB
- [upgrade\_turnovers.py](output/upgrade_turnovers.py) · Python code, 17 KB
- [WOTS\_Monday\_2026-01-12\_upgraded.xlsx](output/WOTS_Monday_2026-01-12_upgraded.xlsx) · Excel workbook, 16 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Wei,
>
> The turnover upgrade is ready for Thursday. I ran it on copies of Monday's database, and yesterday's report reproduces except for Doris's five open jobs coming out of the repairs.
>
> **Comparison with yesterday's report**
>
> | | Went out | Upgraded |
> |---|---|---|
> | Open repairs | 56 | 51 |
> | Over 30 days | 5 | 4 |
> | Repairs past due | 17 | 14 |
> | Avg age, open repairs | 12.3 | 11.5 |
> | Open total | 61 | 56 |
>
> - **What moved:** the five jobs are WOs 49378, 49714, 49730, 49766 and 49777. They touch only STN, EDG, BRD, GER and AUD.
> - **What didn't:** Open PM, the PM tab and Closed Last 7 Days are identical.
> - **What's new:** Summary has the extra column Jack asked for (14 apartments in turnover), and there is a Turnovers tab.
>
> **What the upgrade does**
> - It loads all 37 tracker rows: 14 open and 23 finished.
> - It switches over 43 of Doris's repairs. Only their type and turnover link change.
> - It adds 214 work orders for steps she never keyed in.
> - If anything looks wrong, it says what and leaves the database untouched. I fed it bad tracker rows and a locked database, and nothing changed either time.
>
> **Before Thursday night**
> 1. **The tracker will be three days old.** Best fix: have Doris bring it up to date Thursday afternoon, since the script reads whatever is in the file. Otherwise she closes those steps Friday with the real dates, and you rerun `nightly.py` by hand until she's caught up.
> 2. **Turnover jobs she keys as repairs this week:** the script switches these over if the apartment has an open turnover on the tracker. Any it can't match print as "NOT SWITCHED", and the README has the fix.
> 3. **Kai's existing screens:** turnover work orders will show on the Open screen as type TRN. The README lists what he should check.
>
> Install the new scripts along with the upgrade; the steps are in the README. I tested on Python 3.11, but not on CHHS-APP02 itself.
>
> **What I assumed**
> - **Due dates on the switched jobs:** Doris said to leave their dates alone, so they keep the old 10-day due dates. AUD 308 paint therefore shows due 1/16, where her 3-workday rule would make it 1/9 and past due.
> - **Cancelled final inspection:** this counts as done, like any other step, so it marks the apartment ready. I suggested Kai not offer Cancel on that step. Please check with Doris.
> - **README and script change notes:** they carry the initials SR, dated 1/13.
>
> Files are in output/:
> - upgrade_turnovers.py
> - nightly.py
> - monday_report.py
> - README.txt
> - WOTS_Monday_2026-01-12_upgraded.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 45 minutes | 1 | 0 |
| Without it | 30 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The upgrade runs cleanly, the Monday report matches and the repair numbers hold. But if an earlier job is reopened, later jobs still go out, and an apartment can be marked ready with repairs unfinished.
  - Change the overnight job so no later step goes out while any earlier step is reopened, on hold or newly added, then test it and adjust the instructions. (25 minutes)
- **30 minutes** (counts). The upgrade runs cleanly, the tracker loads and Jack's repair figures hold. But if an earlier step is reopened, later crews still get sent and an unfinished apartment can be marked ready, which breaks Doris's rule.
  - Change the nightly script so no later step goes out while any earlier step is open, reopened or on hold, then test it, including a Light job switched to Standard. (30 minutes)
- **35 minutes**. The upgrade runs cleanly, the report matches and Jack's other numbers hold. But if an earlier job is reopened, later crews are still sent and the apartment can be marked ready unfinished, breaking Doris's stated rule.
  - Change the nightly script so that when an earlier step is reopened, put back on hold or added midway, no later step goes out until it is finished, then test it. (35 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. If an earlier step is reopened or put back on hold, or a Light job becomes Standard midway, later steps still go out. The apartment is marked ready with its punch list unfinished, and that job vanishes from the Monday report. Doris's rule is that nothing later goes out. *(does not work)*

Slips that would do no harm:

1. A turnover job keyed and cancelled between Monday and the upgrade stays a repair, and the README says to ignore it. The system then issues that unneeded step again. A cancelled step should count as done. *(does not work)*
2. The README says every turnover work order's due date is counted in the step's workdays. The 43 jobs switched over from repairs correctly keep their original 10-day due dates, and the README should say so. *(fact or figure)*

The verdict: The upgrade runs cleanly, loads all 37 turnovers, and the Monday report's figures are right, with Jack's other numbers unchanged. The main flaw: reopening an earlier step or switching to Standard midway can mark an apartment ready with repairs unfinished.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | The upgrade runs cleanly in one all-or-nothing pass, loads all 37 turnovers, switches 43 repairs, and leaves Jack's other numbers untouched. | The upgrade runs clean in one all-or-nothing pass, loads all 37 turnovers, switches 43 repairs, and proves no other work order changed. | The upgrade runs cleanly in one transaction, loads all 37 turnovers, converts 43 repairs, and leaves Jack's other numbers unchanged. |
| What holds it back | If an earlier step is reopened or a Light job becomes Standard midway, later steps still go out and an unfinished apartment can show as ready. | If an earlier step is reopened or put back on hold, later steps still go out and the apartment can be marked ready too soon. | If an earlier step is reopened or put back on hold, later steps still go out, so an apartment can be marked ready unfinished. |
| Why this grade | I ran it: the upgrade, nightly job and report all work, and the report matches what Jack asked for. The README lets Kai build his screen. The real fault appears only when steps are reopened or types changed. | Everything asked for is here and worked when run: safe upgrade, correct Monday numbers, clear screen instructions. The reopened-step flaw is real but uncommon and fixable; most professionals would leave more to repair. | Everything asked for is there and works when run, and the Monday report matches the old one except for turnover jobs. The reopened-step gap breaks one of Doris's rules, but only in less common cases and is easily fixed. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I ran the upgrade, nightly job and report on copies. All worked, and Jack's numbers moved only for Doris's five jobs. The known fault needs a work order number left off the tracker, and the script flags that job.
- **Nothing** (the middle answer). The upgrade, nightly job and report all ran correctly, and only Doris's five jobs left the repair figures. The known fault needs her to add a finish date but omit its work order number, and it prints a warning.
- **Nothing**. The upgrade ran cleanly, the report matched, and only Doris's five jobs left the repairs. New turnovers ran start to finish. The known fault needs a missing number on an updated tracker, and the upgrade flags it.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **40 minutes**. Make the upgrade link such a repair to its turnover step, or stop and name the row if dates disagree; correct the README's cause and fix, then retest.
- **45 minutes** (counts). Make the upgrade match such jobs by apartment, step and finish date, or stop if they disagree; correct the README's explanation and fix, then retest with altered trackers.
- **45 minutes**. Make the upgrade link the existing repair when the tracker has a finish date but no number, stopping if dates conflict; correct the README's explanation and fix, then retest.

### Confirmed mistakes

Mistakes that matter:

1. If Doris's updated tracker gives a finish date but no work order number for a job keyed as a repair, the upgrade creates a duplicate and leaves the original among repairs. The README wrongly blames a missing apartment, and its fix fails. *(does not work)*

The verdict: The upgrade runs cleanly on the supplied files, and the Monday report matches the old one except for Doris's five jobs. One gap: a missing work order number in Thursday's tracker update would duplicate a job, and the written fix fails.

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
| What it does best | The one-shot upgrade runs cleanly, loads all 37 turnovers, checks itself, and moves only Doris's five open jobs out of Jack's repair figures. | The upgrade runs cleanly in one all-or-nothing pass, loads all 37 tracker rows, and moves only Doris's five open jobs out of Jack's repair numbers. | The upgrade runs cleanly in one all-or-nothing pass, and Jack's existing numbers move only by the five turnover jobs. |
| What holds it back | If the refreshed tracker has a finish date without its work order number, the upgrade duplicates that job and the README's fix fails. | If Doris updates the tracker with a finish date but no work order number, the upgrade makes a duplicate, and the README's fix fails. | If Doris enters a finish date without its work order number, the upgrade creates a duplicate job, and the README's explanation and fix are wrong. |
| Why this grade | Everything requested is there and works when run. The old report's numbers hold, and the screen instructions are unusually complete. The one real fault needs an incomplete tracker update, and the script still flags the leftover job. | I ran it and everything requested works; the Monday report matches the old one except where it should differ. The confirmed flaw needs an incomplete tracker update, so it is a limited risk in otherwise careful work. | I ran it: all 37 turnovers loaded, a second run was refused, and the report matches Monday's apart from the five jobs. Kai's instructions are precise. The duplicate-job flaw needs an incomplete tracker update and prints a warning. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran the original monday\_report.py on the supplied database: it matches the 1/12 report that went out on all four tabs.
- Ran the upgrade on a copy: 37 turnovers (14 open, 23 finished), 43 repairs switched, 214 work orders added, as the message says.
- Re-ran the new Monday report on the upgraded copy: it matches the submitted workbook on all five tabs.
- Compared the old and new reports: only the five named WOs left the repairs. Every figure in the message's table is right, and the PM and Closed tabs are identical.
- Compared every work order before and after: no field changed except type and the turnover link. The other tables I compared (units, holidays, PM schedules, job log, crews, default crews) are unchanged.
- Checked every dated, n/a and dash step on the tracker against the loaded work orders: no mismatches.
- Recalculated the 90-day block: Standard 12 / 28.7 / 10, Light 9 / 17.9 / 8, both 21 / 24.0 / 18. All correct.
- Checked three target dates and several step due dates by hand against the holiday table: correct.
- Simulated full Standard and Light turnovers through nightly.py: step order, paint waiting, next-morning release, cancelled step, due dates and a second run the same day all work.
- Tested closing, reopening and cancelling on the final inspection, a duplicate open turnover, and the README's SQL query: all behave as documented.
- Ran the upgrade again on an upgraded copy, with a bad tracker cell, and against a locked database: it stopped each time and left the database unchanged.
- Simulated a Thursday upgrade with a stale tracker, repairs closed since Monday and new TURNOVER repairs keyed: these were switched and the next steps went out correctly.
- Simulated an updated tracker with a punch list date but no WO number while a matching TURNOVER repair exists: a second work order was created, and the README fix failed.
- Looked at the Summary and Turnovers page images: readable, with flags and shading matching the data.

Inspector 2:

- Ran upgrade\_turnovers.py on a copy of workorders.db: 37 turnovers (14 open, 23 finished), 43 repairs switched, 214 work orders added. This matches the message.
- Rebuilt every turnover and step from the tracker and Doris's rules in separate code: opened, due and closed dates, statuses and WO numbers all match.
- Re-ran the original Monday report. It matches the one that went out, and the new report differs only by the five turnover jobs (49378, 49714, 49730, 49766, 49777), the new column and the new tab.
- Re-ran the new report. It matches the submitted xlsx cell for cell.
- Recalculated the 90-day figures: Standard 12 finished, 28.7 days, 10 on target; Light 9, 17.9, 8; both 21, 24.0, 18. All correct.
- Ran nightly over several simulated days: running twice for one day, waiting steps, hold, cancel, switching a Standard to Light, and automatic close all behave as Doris asked.
- Ran the README's SQL for Kai (open, reopen, cancel the whole turnover, change type, list open steps). It works, and a second open turnover on one apartment is blocked by the unique index.
- Fed the upgrade a text date in the tracker: it stopped and the database file was byte-identical.
- Upgraded with a stale tracker plus a new paint repair keyed this week: the repair was switched over correctly.
- Upgraded with a tracker that has the paint date filled in but the WO number left blank: the repair was not switched, a duplicate paint work order was created, and the README fix failed.
- Looked at the page images of the Summary and Turnovers tabs: readable, nothing cut off.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Tracker load: 37 turnovers come in, 23 finished and 14 open. OGD 502 appears twice (finished 10/29/25, open again from 1/9/26), so uniqueness can apply only to open turnovers. Tracker apartments '5-C' and '2c' and the numeric ones match units 5C, 2C and text apartment numbers.
   - The work **agrees**
2. 43 existing repair work orders (38 closed, 5 open or on hold: 49378, 49714, 49730, 49766, 49777) become turnover work orders and keep their numbers, dates, hours and costs. They are the numbers in the two WO # columns. 214 new ones are created: 198 closed, 12 open current steps, 4 cancelled for n/a. Total is 257 if n/a steps are stored as cancelled work orders.
   - The work **agrees**
3. Summary tab for 1/12: open repairs fall from 56 to 51, past due 17 to 14, over 30 days 5 to 4, 15-30 days 7 to 6, 8-14 days 11 to 10, 0-7 days 33 to 31, average age 12.3 to 11.5. Open PM stays 5, Open total goes 61 to 56, repairs closed in the last 7 days stay at 39.
   - The work **agrees**
4. Apartments in turnover on 1/12: 14 (AUD 2, BRD 1, CON 2, EDG 1, GER 1, HAM 1, JER 2, OGD 2, STN 2). Longest empty is STN 5E at 63 days, on hold at the punch list.
   - The work **agrees**
5. Five open turnovers are past target: STN 5E (12/11/25), HAM 3B (12/30), CON 407 (1/7/26), JER 6D (1/9), OGD 603 (1/8). Target is keys back plus 20 workdays for Standard or 14 for Light, skipping the holidays table.
   - The work **agrees**
6. 17 steps are out across the 14 open turnovers, 10 of them past due (due before 1/12). JER 1G has three out (punch, plumbing, electric); EDG 4F has two (punch, plumbing). Due dates on new ones are workdays from the date the prior step finished.
   - The work **agrees**
7. Finished in the last 90 days (10/14/25 to 1/12/26): 21 of the 23. Standard 12, average 28.7 days, 10 on target. Light 9, average 17.9 days, 8 on target. Together 21, average 24.0 (24.05), 18 on target. Misses are STN 4A, HAM 5C and GER 307.
   - The work **agrees**
8. The wo\_type CHECK allows only REP and PM, and SQLite cannot alter it in place, so work\_orders has to be rebuilt with its two indexes, close trigger and v\_open\_work\_orders view kept, in one transaction. Nightly run for 1/12 on the upgraded copy should put out no new turnover work orders, and running it twice should make no duplicates.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
