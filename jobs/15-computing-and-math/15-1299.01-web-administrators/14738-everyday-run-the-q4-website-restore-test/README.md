# Run the Q4 website restore test

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Administrators](../README.md) › everyday assignment for O\*NET task 14738

> **O\*NET task:** Test backup or recovery plans regularly and resolve any problems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Restore an auction house's website from last night's backup, test the copy, fix what stops it working, and complete the test record. |
|:---|:---|
| Employer (invented) | Penhallow & Tasker Auctioneers, Philadelphia, PA |
| To hand over | Completed restore test record (Word) and corrected restore script and backup settings |
| Time a person needs from scratch | **6 hours** (three estimates: 5.5, 6, 6.5) |
| Left for a person after the AI | **3 minutes**, so 99.2% of a person's time is saved (three judges: nothing, 3 minutes, 4 minutes) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> Ama,
>
> Welcome to the website! I start with the saleroom systems team on Monday, so the Q4 restore test is yours. It's due this month and Lorraine would like the record by Tuesday, December 15, before the Holiday sale on Wednesday.
>
> Please restore last night's backup of the site onto your own machine, run the checks in the test plan, and put right anything that gets in the way. It all runs on plain Python, so there is nothing to install and no need to go near web01.
>
> In the folder:
>
> - the test plan (WEB-RP-03), which has the steps, the checks and the targets
> - a blank record form, and my Q3 record so you can see how I filled it in
> - last night's backup set, fetched from offsite storage
> - srv-scripts.zip: our backup and restore scripts and the backup settings, as they are on the server today
> - this morning's checks of the live site, to compare your copy against
> - the listing of what we hold offsite
> - the change log since June
>
> The site has changed a fair bit since the September test, so I won't be surprised if a script needs some attention. If it does, please fix it and run the test again, as the plan describes.
>
> What to hand over:
>
> 1. The completed test record, on our form, as a Word document. It goes to Lorraine Mensah, who signs it and keeps it for the insurer, so please write it so that she can follow it. Leave the signatures blank.
> 2. Corrected copies of any scripts or settings you change, under the same file names. Ryan King will put them on web01.
>
> Use your own clock times for the run. The other allowances are in the plan.
>
> Thank you for taking this on. You've got a good site to look after, and I'm only two floors up.
>
> Clyde

Files that came with it ([all of them as text](inputs-as-text.md)):

- [WEB-RP-03 Restore test plan rev 4.docx](inputs/WEB-RP-03%20Restore%20test%20plan%20rev%204.docx) · Word document, 39 KB
- [WEB-RP-03F Restore test record (blank).docx](inputs/WEB-RP-03F%20Restore%20test%20record%20%28blank%29.docx) · Word document, 38 KB
- [WEB-RP-03F Restore test record 2026-Q3.pdf](inputs/WEB-RP-03F%20Restore%20test%20record%202026-Q3.pdf) · PDF, 78 KB
- [live-checks-2026-12-11.csv](inputs/live-checks-2026-12-11.csv) · CSV table, 1 KB
- [offsite-listing-2026-12-11.csv](inputs/offsite-listing-2026-12-11.csv) · CSV table, 3 KB
- [ptweb change log 2026.xlsx](inputs/ptweb%20change%20log%202026.xlsx) · Excel workbook, 7 KB
- [ptweb-20261211-0200.tar](inputs/ptweb-20261211-0200.tar) · TAR file, 230 KB
- [srv-scripts.zip](inputs/srv-scripts.zip) · ZIP archive, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [backup.ini](output/backup.ini) · INI file, 1 KB
- [restore.py](output/restore.py) · Python code, 3 KB
- [WEB-RP-03F Restore test record 2026-Q4.docx](output/WEB-RP-03F%20Restore%20test%20record%202026-Q4.docx) · Word document, 40 KB

WEB-RP-03F Restore test record 2026-Q4.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="WEB-RP-03F Restore test record 2026-Q4.docx, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="WEB-RP-03F Restore test record 2026-Q4.docx, page 2" width="420"></a>

Covering note. The graders had it too.

> Clyde,
>
> The Q4 restore test is a **Fail**, and one part needs Ryan today. Last night's backup contains none of the 204 condition reports.
>
> **What's wrong:** the reports moved to `documents/condition/` on October 19, but `backup.ini` was never changed to match. The old folder was deleted on November 2, so no set since then holds any reports. If we lost web01 today, the 74 reports added since the move would be gone, including 23 for the Holiday sale. The other 130 should be in the November 1 set, judging by its size and the change log, but I don't have that set to check.
>
> **Needed from Ryan by 4:00 pm today** (I haven't contacted him):
> 1. Copy `documents/condition/` somewhere off web01.
> 2. Install the corrected `backup.ini` and `restore.py`, so that the 2:00 am backup picks up the reports.
>
> **Fixed and retested:**
> - **Registrations:** `restore.py` loaded only the first of our two databases, so bidders and registrations were missing. It now loads both.
> - **Search:** `restore.py` didn't build the new search index, so search was down on the copy. It now builds it.
>
> **After the fixes:** 15 of 17 addresses match the live site; the other two are condition reports. C5, C6 and C8 stay open, because last night's set can't be repaired. I tried the new `backup.ini` with stand-in files and all 204 came back, but the real proof is the next backup.
>
> **Retest:** it's due by December 18. I've put it down for Monday, December 14, so Lorraine can have both results before the sale. Time to restore came to 1 h 51 min, without the reports. My run was scripted and took seconds, so I counted it as one minute.
>
> **Before it goes to Lorraine:** I need to add my surname and the computer's asset number. The names and dates against the open actions are my proposals, so please tell me if any are wrong.
>
> **Questions for you:**
> 1. Is there a copy of `/srv/scripts` anywhere other than web01? It isn't in the backup set, and a rebuild needs `restore.py`. I've logged this as problem 4.
> 2. Is the nginx file in the backup the one in use? It's dated June 8, before your June 11 redirect change, and I can't see an https redirect to www in it. This isn't in the record.
>
> Ama
>
> Files are in output/:
> - WEB-RP-03F Restore test record 2026-Q4.docx
> - restore.py
> - backup.ini

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 3 minutes | 0 | 2 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I reran the corrected restore and got the results recorded for the databases, searches and registration pages. The record plainly reports the missing condition reports as a fail, with owners and dates. It can go for signature.
- **Nothing** (counts). The corrected scripts ran properly when tried, and the record's results held up. It honestly reports a fail, explains the missing condition reports clearly, and says who must do what next. It is ready for Lorraine and Ryan.
- **Nothing**. I reran the corrected scripts and they work. The record's figures match, and it honestly reports a fail because the condition reports are missing from the backup. It says who must do what next, so it can be signed.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The corrected scripts work when run, and the record's figures match the files. It rightly records a Fail because the condition reports are missing from the backup, says which 74 are at risk, and sets out who must do what. Nothing wrong was found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It finds that no condition reports are being backed up, records an honest Fail, and counts exactly which reports would be lost. | It finds that condition reports have been missing from backups since November, quantifies the exposure, and sets same-day action before the next backup. | It finds that 74 condition reports exist in no backup, records an honest Fail, and sets a same-day fix before the next backup. |
| What holds it back | The urgent unprotected-reports problem sits in dense table cells, and scripted two-second runs make the restore time less realistic. | The urgent risk to the condition reports sits in a dense table cell on page two, and the two-second scripted run time says little about a real rebuild. | The most urgent risk sits in a dense table cell on page two, where a non-technical director could miss its weight. |
| Why this grade | I reran the corrected restore script and it worked: both databases loaded, searches matched the live site. The record honestly fails the test, quantifies the missing reports correctly, and sets dated actions before the sale. | I ran the corrected restore script and it worked: both databases loaded, and search and registration pages matched the live site. The record honestly reports a Fail, explains the missing reports and says who must act when. | Rerunning the test gave the same results: 10 then 15 of 17 pages matching. The corrected scripts work, all three faults are traced to their causes, and the Fail is honest, with owners and dates for what remains. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I reran the corrected scripts and they work. The record rightly reports a fail, explains the missing condition reports clearly and says who must act. The loose warning wording and the misattributed change would not alter what anyone does.
- **3 minutes** (counts). The test was done properly, the missing condition reports were found and the corrected files work. The record is clear and rightly says Fail. Only the tester's full name and computer number are missing; the other slips change nothing.
  - Add the tester's surname, in both places, and the test computer's asset number to the record, which is kept for the insurer. (3 minutes)
- **4 minutes**. The corrected restore script ran properly when I tried it, and the record's main findings hold up, including the missing condition reports. Only identifying details are blank on the formal record. The other slips change nobody's actions.
  - Add the tester's surname, in both places it is missing, and the test computer's asset number to the record before Lorraine signs it for the insurer. (4 minutes)

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The record says the restore script now warns if the condition reports are missing. It warns only when the whole folder is absent; with 203 of 204 reports missing it still says "Restore complete." The wording should say so, or the script should count them. *(wording)*
2. The message to Clyde calls the June 11 web server redirect "your" change. The change log shows Ryan King made it, so the question about which settings file is in use is best put to Ryan. *(fact or figure)*

The verdict: A sound restore test: it correctly fails the backup for holding no condition reports, fixes the database and search faults with scripts that work, and sets out the urgent steps clearly. Only two small slips: an overstated warning and a change credited to the wrong person.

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
| What it does best | It finds that backups have held no condition reports since November, says what would be lost, and asks for a same-day fix. | It finds that no condition reports are being backed up, traces why, and tells Ryan exactly what to do before tonight's backup. | It finds that the backups hold no condition reports, calls the test a Fail, and tells Ryan what to do before tonight's backup. |
| What holds it back | The restore script warns only when the whole reports folder is absent, so a partly missing set would still look complete. | The new missing-reports warning fires only when the whole folder is absent, so a partly empty backup would still look complete. | The new restore warning only fires when the whole reports folder is missing, so a partly missing set would still look complete. |
| Why this grade | It honestly records a Fail, fixes both restore faults with scripts that run, and explains the missing reports and urgent next steps plainly. Many professionals would miss the data-loss detail or the shrinking backups. The slips are harmless. | It found all three faults, fixed what could be fixed, and honestly recorded a Fail. The corrected restore script ran cleanly when I tried it. The urgent risk comes first, and the remaining slips are harmless. | All three hidden faults were found, and the two fixable ones were corrected and retested. The result is honestly a Fail, with urgent steps and owners named. The corrected restore script ran cleanly for me; the remaining slips are trivial. |

<details>
<summary>1 report that did not hold when checked</summary>

- The tester found that the nginx file in the backup appears to be older than the live configuration, but left this out of the signed record. The message says 'This isn't in the record.' It affects what a rebuild from the set would produce, so it belongs under Problems found as an open item, as problem 4 does.
  - Dropped: The facts are right, but the live configuration was unconfirmed. The tester openly raised it with Clyde first, and no plan check covers it.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- C1: all 4 checksums in manifest.sha256 match. The set's md5 matches the offsite listing.
- First run with the original restore.py: only catalogue.db loaded (9 of 15 tables), and 10 of 17 addresses matched. The failures were 3 searches, 2 registration pages and 2 report PDFs, as recorded.
- Second run with the submitted restore.py: both databases loaded, integrity ok, row counts match with web\_sessions empty, and the index was built for 2,426 lots. 15 of 17 addresses matched, as recorded.
- C4: 6+13+6+6+3 = 34 files, matching job.log.
- Condition reports: 204 in the table, 130 added before 7:30 am on October 19 and 74 after. 23 are for sale 431 and 9 for sale 432. All figures in the record are right.
- C7: the listing holds 14 daily, 8 weekly and 12 monthly sets with no gaps. Size drops from 10.9 MB on November 1 to 0.2 MB on November 8, as stated.
- C8 and C9: 15 hours, 53 days and 110 + 1 = 111 minutes are all correct. The Fail result and the December 18 retest limit follow the plan.
- Submitted backup.ini with 204 stand-in PDFs, backed up and then restored: all 204 came back and 17 of 17 addresses matched.
- restore.py with relative, nested and --live targets: worked each time.
- restore.py on a set holding only 1 of the 204 reports: no warning, and it ended with 'Restore complete.'
- Page images of the record: the form is complete, readable and not cut off, and the signatures are blank as asked.

Inspector 2:

- Manifest and offsite md5: all 4 files in the set match, and the set's md5 matches the offsite listing.
- Original restore.py: 1 of 2 databases loaded, 9 of 15 tables match, 10 of 17 addresses match. This agrees with the first-run column.
- Submitted restore.py: both databases pass integrity\_check, all tables match (web\_sessions empty as intended), 15 of 17 addresses match. Only the 2 condition reports fail. This agrees with the second-run column.
- Submitted restore.py in test mode: mode=test and mail off. With --live: mode stays live.
- Submitted backup.ini run through backup.py with 204 stand-in reports, then restored: all 204 came back and 17 of 17 addresses matched.
- Condition report counts from the catalogue: 204 in total, 130 before the October 19 move, 74 after it, 23 for sale 431 and 9 for sale 432. All as stated.
- Offsite listing: 14 daily, 8 weekly, 12 monthly, no gaps. Size falls from 10.9 MB on November 1 to 0.2 MB on November 8, as stated.
- Dates and times: October 19 to December 11 is 53 days, 2:00 am to 5:00 pm is 15 hours, 110 + 1 = 111 minutes, and the retest falls within 7 days. All correct.
- Record compared with the blank form and page images: every section is filled in, signatures are left blank, and nothing is clipped or overlapping.
- Change log references and dates quoted in the record match the log. The message credits one change to the wrong person.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Backup set is intact: 4 of 4 files match manifest.sha256, and the five site folders restore with the file counts in job.log (app 6, templates 13, static 6, content 6, conf 3). C1 and C4 pass on both runs.
   - The work **agrees**
2. First run, databases: restore.py loads only the first dump (sorted(...)[0]) so data/registrations.db is missing; C2 and C3 fail and /register/431/ and /register/430/ return 500. Cause: databases split on Nov 9 (CHG-26-076), backup changed but restore.py not. Fix: load every db-\*.sql.gz to data/&lt;name>.db. Second run: 15 of 15 tables as expected (lots 2,426; bidders 1,148; registrations 2,502), with web\_sessions at 0 by design against 187 in counts.csv.
   - The work **agrees**
3. First run, search: all three /search addresses return 503 because data/search.db is not in the backup and restore.py does not rebuild it (added Sept 24, CHG-26-064). Fix: run manage.py reindex at the end of the restore (2,426 lots indexed). Second run returns 70, 23 and 19 lots, matching live.
   - The work **agrees**
4. Condition reports: 204 listed in the catalogue, 0 in the set, both runs; both /reports/ addresses return 404. Cause: reports moved to documents/ on Oct 19 (CHG-26-070) and backup.ini [files] include was never given that folder; the old static copy was deleted Nov 2. Fix: add documents to include. This set cannot pass, so C5 stays open until a new nightly set is taken with the corrected backup.ini and tested.
   - The work **agrees**
5. Exposure: 74 of the 204 reports were added after the 7:30 am move on Oct 19 and are in no backup set, only on web01. The other 130 should survive in sets from before Nov 2 (weekly Oct 18, Oct 25, Nov 1 and monthly sets to Nov 1), seen in the listing as a drop from about 10.9 MB to 0.2 MB.
   - The work **agrees**
6. Live check addresses: 10 of 17 match on the first run, 15 of 17 on the second; the two remaining failures are the condition report PDFs, so C6 also stays open.
   - The work **agrees**
7. C7 passes: 14 daily (Nov 28 to Dec 11), 8 weekly (Oct 18 to Dec 6), 12 monthly (Jan to Dec, the first six named ptsite\_full\_\*), no gaps. C8: databases and site files about 15 hours (2:00 am to 5:00 pm), within 24; condition reports are not in the set, so C8 is not met for them. C9: 110 minutes of allowances plus the worker's own clean run time, against 240.
   - The work **agrees**
8. Overall result under plan section 8 is Fail, because checks are still open, with a retest within 7 days (by Dec 18, 2026). Plan changes to note: several databases, the search index rebuild, and the documents folder.
   - The work **agrees**

</details>

### Checks on the graders

This assignment was also used to test the graders: a second grading by fresh graders, a hurried version of this work, a version with three planted mistakes. See [14738-everyday](../../../../grader-tests/14738-everyday/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
