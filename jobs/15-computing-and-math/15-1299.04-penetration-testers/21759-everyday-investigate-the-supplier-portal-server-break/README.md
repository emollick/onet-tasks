# Investigate the supplier portal server break-in

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Penetration Testers](../README.md) › everyday assignment for O\*NET task 21759

> **O\*NET task:** Investigate security incidents, using computer forensics, network forensics, root cause analysis, or malware analysis.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work through server, firewall and database logs from a hacked supplier portal, then report how the intruder got in, what was taken and whose documents were affected. |
|:---|:---|
| Employer (invented) | Alapaha Timber Products (lumber and wood products maker, about 1,900 employees), Valdosta, GA |
| To hand over | Word incident investigation report and Excel workbook (timeline, affected suppliers, indicators) |
| Time a person needs from scratch | **16 hours** (three estimates: 15, 16, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Supplier portal incident: notes from Tuesday 14 April 2026, 9:00, Valdosta office**
>
> Typed up by Lorraine Santiago, Information Security
>
> In the room: Kenneth Daniels (CIO), Joyce Fields (General Counsel), Dylan Carter (Systems), Peter Riley (Network), Nicholas Valdez (Applications), Kai Nguyen (Security Testing), me.
>
> - Dylan took web01, the supplier portal server, off the network Monday at 07:36 after Peter spotted it calling an outside address every hour. Somebody had been on it.
> - Portal stays down until we know how they got in. Loggers and haulers are phoning AP for their settlements, so Kenneth wants that soon.
> - Joyce has outside counsel Thursday at 2:00 and needs to know whose paperwork was taken. She will handle the question of who has to be notified.
>
> **Action item: Kai. Investigate and write it up. Due to me Thursday 16 April, noon.**
>
> 1. Incident investigation report, Word (.docx). Cover how they got in and why it worked, what they did and when, what they took, whether they got past web01 to anything else, and what has to be fixed, changed or reset before the portal comes back. Kenneth and Joyce will read the first page. Dylan and Nicholas will work from the rest. Where the logs can't settle something, say so.
>
> 2. Excel workbook (.xlsx) to go with it, three sheets:
>    - Timeline, in Eastern time, with the log or file each entry comes from.
>    - Suppliers whose documents were taken: supplier number, name, state, W-9 or ACH form or both, and SSN or EIN. Joyce needs totals by state. If any suppliers' documents were handled by the intruder but we can't show they left, list those separately.
>    - Indicators (addresses, files, hashes and so on) for Peter to block and search on.
>
> Everything collected is in the folder. Start with Dylan's notes, web01_collection_notes.txt, which explain the servers and the files.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [fw\_web01\_sessions.csv](inputs/fw_web01_sessions.csv) · CSV table, 139 KB
- [jquery.compat.phtml.txt](inputs/jquery.compat.phtml.txt) · text, 1 KB
- [portal\_supplier\_register.xlsx](inputs/portal_supplier_register.xlsx) · Excel workbook, 147 KB
- [suppliers\_access.log](inputs/suppliers_access.log) · log, 1.5 MB
- [upload\_document.php](inputs/upload_document.php) · PHP file, 3 KB
- [web01\_audit.log](inputs/web01_audit.log) · log, 372 KB
- [web01\_collection\_notes.txt](inputs/web01_collection_notes.txt) · text, 5 KB
- [web01\_filelist.csv](inputs/web01_filelist.csv) · CSV table, 357 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [supplier\_portal\_incident\_report.docx](output/supplier_portal_incident_report.docx) · Word document, 47 KB
- [supplier\_portal\_incident\_workbook.xlsx](output/supplier_portal_incident_workbook.xlsx) · Excel workbook, 51 KB

supplier\_portal\_incident\_report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="supplier_portal_incident_report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="supplier_portal_incident_report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> I've finished the incident report (Word, 7 pages) and the workbook (Excel, with Timeline, Suppliers and Indicators sheets).
>
> **What happened**
> - **How they got in:** on Wednesday 8 April the intruder registered as a fake supplier and uploaded a program as a W-9. A November 2025 change to the upload page let that file type through, and the server ran it.
> - **What was taken:** early Friday 10 April they downloaded 627 W-9 and ACH forms belonging to 355 suppliers: 227 in Georgia, 108 in Florida, 13 in Alabama and 7 in South Carolina. They also took the portal login table, with emails and hashed passwords for 628 suppliers and 14 staff.
> - **Handled, not shown to have left:** on Sunday they packed up 640 more forms from 333 suppliers. 273 of those suppliers aren't among the 355, so they are listed separately.
> - **Past web01:** they reached only the portal database, using the portal's own password. The firewall refused everything else they tried.
>
> **Needs doing now**
> - **Database password:** Dylan should change the `portal_app` password.
> - **Bank details:** AP should call suppliers back on a number already on file before changing any. The intruder has enough to pose as a supplier.
> - **Second copy of the program:** Dylan's notes list one copy, but another working copy is in the uploads folder. Rebuild web01 rather than cleaning it.
>
> **Check before Thursday's 2:00 call**
> - **The list of 355 is rebuilt:** the intruder deleted the stolen package, so I worked the list out from their command and the supplier register. The download size matches it closely.
> - **Blank ACH form:** does it ask for a tax ID? If so, the exposed SSNs rise from 143 to 161 and the EINs from 165 to 194.
> - **17 February changes:** eleven site files, including the login page, changed together that day. It looks like a normal release, but Nicholas should confirm.
> - **Inbound firewall sessions:** Peter's export leaves out internet traffic coming into web01. Pulling it would help confirm both what left on Friday and that Sunday's package didn't.
>
> The logs start on 1 April, so they can't rule out an earlier break-in.
>
> The report is addressed from Kai because the action item is Kai's, and the owners for each fix are my suggestions. I tested the upload fix on an isolated copy, but the Apache settings are untested. The audit log shows the database password in plain text, so limit who can open the evidence folder.
>
> Files are in /work/output:
> - supplier_portal_incident_report.docx
> - supplier_portal_incident_workbook.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The break-in account, supplier lists and state totals match the records. The omitted code line sits beside one the developer is told to change, and a retest is required before uploads return. The scanner slip changes nothing.
- **Nothing** (counts). I rebuilt both supplier lists from the records and they match exactly. The break-in account fits the logs. The missed code line is obvious to the developer and a retest follows; the scanner wording changes no decision.
- **Nothing**. The supplier lists, state totals and key events match the original records. The two known slips change no decision: the developer would spot the missed line while editing beside it, and a retest comes before uploads return.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The upload fix tells the developer which lines to point at the new storage folder but omits the line checking whether the month's folder exists. Followed literally, it causes warnings, or failed saves if the old folder remains. That line needs changing too. *(does not work)*
2. The Indicators sheet says the company's own vulnerability scanner got "not found" for all its probes. The web log shows some were refused, redirected or answered normally. The conclusion that the scanner is harmless still stands. *(fact or figure)*

The verdict: A dependable investigation: the break-in, the 355 affected suppliers, the state totals and the separate unproven list all match the logs and register, and limits are stated plainly. Only two small slips: one line missed in the code-fix instructions and one overstated note about a harmless scanner.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It rebuilds exactly whose forms were stolen at the time of theft and checks that list against the size of the actual download. | It correctly rebuilds which 355 suppliers' forms were stolen, backs the list with a file-size check, and separates forms only packed up. | It correctly rebuilds exactly which 355 suppliers' forms were stolen, backs it with a size check, and puts the answer on page one. |
| What holds it back | The upload-fix instructions miss one line that must also point to the new folder, so the developer has to catch it. | The upload-fix instructions miss one line that also needs the new folder path, so the developer must catch it. | The upload code fix leaves out one line that also needs changing, so the developer could hit warnings or failed saves. |
| Why this grade | It answers every question asked, gives counsel a reliable supplier list by state, separates proven from unproven theft, and sets out a safe staged restart. The two slips are small and would not mislead anyone. | The supplier lists and state totals match the source records, the first page answers the executives' questions, and the fixes are ordered, assigned and testable. Uncertainty is stated honestly, and the two slips are minor. | The stolen-supplier count matches the records, the second hidden copy is found, and unproven points are stated openly. Executives get a usable first page and technicians a workable, ordered fix list. The two slips are minor. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rebuilt both supplier lists and the totals from the source records and they matched exactly. The break-in account fits the logs, and unknowns are stated. The one wrong remark, about the company's own scanner, changes nothing anyone would do.
- **Nothing** (counts). Rebuilding the supplier lists from the original records gave the same names, states and totals, and the break-in account matches the logs. The one confirmed slip, a scanner description, changes nobody's action.
- **Nothing**. Checked against the raw records, the supplier lists, state totals and break-in story hold up, and uncertainties are stated. The one known slip misdescribes the company's own scanner results and changes nobody's actions.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The Indicators sheet says the company's own vulnerability scanner got "not found" for all its probes. Of its 210 requests, 158 did; 28 were refused, 9 redirected and 15 answered normally. The advice not to block it is still right. *(fact or figure)*

The verdict: The report and workbook correctly explain the break-in, name the 355 suppliers whose forms were taken, list the uncertain ones separately and give a sound repair plan. The only error found is a harmless misstatement about the company's own scanner.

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
| What it does best | It rebuilds the deleted stolen package into an exact list of 355 suppliers and proves it against the download size. | It rebuilds the deleted theft package from the supplier register, proves it by file size, and separates forms taken from forms only packed up. | It rebuilds the exact list of stolen forms as of the theft, checks it against the download size, and separates what cannot be proven to have left. |
| What holds it back | The Indicators sheet wrongly says every probe by the company's own scanner got "not found", a harmless slip. | The Indicators sheet wrongly says every company scanner probe got "not found", though the advice not to block the scanner is still right. | The Indicators sheet misstates how the server answered the company's own scanner, a small slip that changes no advice. |
| Why this grade | The supplier lists match the records when rebuilt independently. It finds the second hidden copy of the intruder's program, separates proven theft from unproven, admits what logs cannot show, and gives a workable, staged plan for reopening. | It answers every question asked, with supplier counts counsel can rely on, a first page executives can use, and a staged plan to restore payments. It finds a second hidden intruder program and states its limits honestly. | The break-in, theft and limits are correctly worked out and traceable to the logs. Leaders get a usable first page, the lawyer gets reliable counts, and technicians get a staged, tested fix list. Few professionals would be this careful. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- SHA-256 of all seven evidence files: all match Dylan's notes.
- Rebuilt the Friday download from the register as of 01:43:26 on 10 April: 629 files, 627 of them genuine (308 W-9, 319 ACH), 355 suppliers. GA 227, FL 108, AL 13, SC 7. The SSN/EIN splits and the 47 ACH-only suppliers match too.
- Size check: 105,517,861 bytes is 91.37% of the 629 files, and d2.tgz is 91.37% of its 640 files. Both as stated.
- Rebuilt List B: 640 forms, 333 suppliers, 273 not on List A, 60 on both. All match.
- Compared every row of List A (355) and List B (333) with the register for name, state, form type, SSN/EIN and document IDs: no differences. The COUNTIFS ranges cover the full lists.
- Decoded the audit log and lined it up with the web and firewall logs: the timeline times and the event, line and session references I checked are correct.
- Cron and firewall counts: 105 job runs, 106 refusals to 192.0.2.214 and 48 refused probes. All match.
- Claims on database sessions, lack of lateral movement, root activity and the three AP mails: supported by the firewall export and audit log.
- Second working web shell in uploads/2026/04, and the inert .jpg copy: both confirmed by hash in the file listing.
- Upload flaw logic: .php is refused, .phtml and .phar are accepted, and the Apache pattern runs both. Confirmed.
- Appendix A type check run on PHP 8.3 with sample files: PHP code is refused; PDF, JPEG and HEIC/HEIF headers are accepted.
- Indicators sheet: addresses, hashes, paths, cron line and browser-string counts (29 and 23) match the evidence.
- Viewed all seven report pages and a sample of the workbook pages: readable, with no overlaps that lose content.
- Checked the brief's requests (first-page summary, entry, actions, theft, spread, fixes, limits, three sheets, state totals, separate list): all present.

Inspector 2:

- Rebuilt the Friday package by applying the intruder's find/tar rule to the register at 10 Apr 01:43:26: 629 files, 627 of them supplier forms (308 W-9, 319 ACH), 355 suppliers. Matches.
- Rebuilt the Sunday package from uploads/2024: 640 files, 333 suppliers, 273 not on List A, 60 on both, 628 combined. Matches.
- Size check: both archives come to 91.37% of the size of their source files, as the report says.
- Compared every row of List A (355) and List B (333) with the register for name, state, forms, SSN/EIN and document IDs: no errors.
- Recalculated state totals for SSN, EIN, W-9 and ACH in the report and workbook: all agree.
- Checked the intruder's timeline entries against access log lines, audit events and firewall sessions, including UTC and epoch conversion: correct.
- Counted hourly job runs (105), refused calls to 192.0.2.214 (106), LAN probes (48), web shell commands (27) and password guesses (236): all correct.
- Checked lateral movement: the only allowed web01 traffic to the server VLAN is to db02 port 3306. The report's conclusion holds.
- Recomputed SHA-256 for the seven evidence files: all match Dylan's notes. Hashes in the Indicators sheet match the file listing.
- Tested the file type detection behind the proposed upload fix on PHP 8.3: the web shell reads as text/x-php and would be refused; PDF and HEIC headers map to accepted types.
- Checked the Indicators sheet's 'checked and ruled out' rows against the access log: one wording error, on the scanner row.
- Looked at page images of the report and workbook: readable, and the first page stands alone for Kenneth and Joyce.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Entry and root cause: on Wed 8 Apr 2026 at 22:43:52 EDT 203.0.113.77 self-registered as supplier 10629 'Pine Level Hauling LLC' (Pending), and at 22:53:21 uploaded w9\_signed.phtml, stored as /uploads/2026/04/10629\_w9\_1775703201.phtml. A .php attempt at 22:49:12 was refused and a .php.jpg at 22:50:58 was accepted but did not execute. It worked because upload\_document.php uses a blocked-extension list that omits .phtml (swapped in for an allow list on 6 Nov 2025, SP-212), trusts the browser-supplied MIME type, keeps the extension, and stores files under the web root where stock Apache/PHP config executes .phtml. First command ran 22:54:31 as www-data. Pending accounts can upload before AP approval. No other .phtml uploads in register, listing or logs, so no sign of earlier use.
   - The work **agrees**
2. Activity on 8 Apr: read includes/config.php (portal\_app password) at 22:56:28, tested outbound to 192.0.2.214 (443, 8080, both denied), copied the web shell to /assets/js/vendor/jquery.compat.phtml at 23:07:12 and backdated it with touch -r (mtime 2023-08-28, ctime 2026-04-08 23:07:49), installed a www-data crontab at 23:11:05 fetching https://192.0.2.214/s/w1 at minute 41 each hour. All 104 hourly connections seen by the firewall (23:41 8 Apr to 06:41 13 Apr) were denied, so no second-stage payload arrived; a 105th run at 07:41 followed isolation. Same SHA-256 e42a6be7...b7cdb on all three shell copies.
   - The work **agrees**
3. Taken 10 Apr from 198.51.100.23: portal\_users table dumped 01:37:58 and downloaded as hero\_old.map at 01:39:41 (53,980 bytes). That is 643 logins: 629 registrations at that time including the intruder's own, plus 14 staff. W-9 and ACH files from uploads/2025 and 2026 archived 01:43:26 and downloaded as hero\_old.dat at 01:45:38 (105,517,861 bytes, HTTP 200). Both deleted 01:52:10.
   - The work **agrees**
4. Suppliers whose documents were taken: 355, with 627 documents (308 W-9, 319 ACH), from register rows of type W9/ACH under 2025/ and 2026/, uploaded before 01:43:26 on 10 Apr and not already removed. The archive held 629 files; two were the intruder's own. 272 suppliers had both, 36 W-9 only, 47 ACH only. By state: GA 227, FL 108, AL 13, SC 7. TIN type: 161 SSN, 194 EIN; 143 suppliers had an SSN-type W-9 taken. Includes supplier 10343's ACH form, removed from disk after the theft (10 Apr 14:24:17).
   - The work **agrees**
5. Staged but not shown to have left: on Sun 12 Apr 02:48:33 the intruder archived 640 W-9/ACH files from uploads/2024 into d2.tgz (115,975,813 bytes), still on disk. No request fetched it and later shell responses were tiny. 333 suppliers, of whom 60 are also in the taken list and 273 are only here (counts by state for the 333: GA 216, FL 91, AL 16, SC 10). Insurance certificates were not archived.
   - The work **agrees**
6. Beyond web01: only db02, through the portal\_app login on 3306 (01:35:44 query and 01:37:58 dump, 140,513 bytes received). The sweep of 10.40.5.20-35 on 22, 445 and 3389 at 01:55:30 gave 48 denied connections. No root execution by the intruder in the audit log. No evidence of access to the ERP or other servers.
   - The work **agrees**
7. Last intruder command 12 Apr 02:49:25; contained 13 Apr 07:36. Unrelated noise: 236 failed logins from 192.0.2.88 on 5 Apr, and the scheduled scan from 10.40.9.50 on 2 Apr.
   - The work **agrees**
8. Before restore: rebuild web01 (removes both shells, crontab, staged archive), fix upload to an allow list with server-side content checks, store uploads outside the web root or disable PHP there and require login to fetch them, change portal\_app password, reset all portal logins, disable supplier 10629, block the three outside addresses. Limits to state: logs start 1 Apr, POST bodies are not logged, download completion is inferred from bytes sent (size ratio matches d2.tgz).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
