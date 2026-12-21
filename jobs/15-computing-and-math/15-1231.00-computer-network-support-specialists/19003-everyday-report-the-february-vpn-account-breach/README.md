# Report the February VPN account breach

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Support Specialists](../README.md) › everyday assignment for O\*NET task 19003

> **O\*NET task:** Analyze and report computer network security breaches or attempted breaches.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work through firewall, server and web logs from a library cooperative and write the incident report and evidence workbook for a VPN account breach. |
|:---|:---|
| Employer (invented) | Thornapple Library Cooperative, Grand Rapids, MI |
| To hand over | Incident report in Word and evidence workbook in Excel |
| Time a person needs from scratch | **14 hours** (three estimates: 13, 14, 14) |
| Left for a person after the AI | **8 minutes**, so 99% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 6 minutes, 8 minutes, 10 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket 26-0093**  
> **Queue:** Network Support  **Priority:** High  **Type:** Security incident  
> **Opened:** Tue 2026-02-10 13:20, Selam Washington, Systems Manager  
> **Assigned to:** Kyle Hernandez  
> **Due:** Thu 2026-02-12, 12:00  
> **Subject:** Incident report, unauthorized VPN use, account mcarlson
>
> At 07:40 today I found VPN logins on Mei Carlson's account (Alder Creek) at hours she was not working. I disabled the account in AD at 07:52. Nothing else has been changed or blocked. Ronald and Amy Whitfield were told by phone this morning.
>
> Mei last used the VPN late Friday afternoon, 2/6, from home. On Monday she worked at her desk in Alder Creek. Ronald has been in Phoenix since Saturday; his logins from there are his own.
>
> Log exports for 2/5 through noon today are attached, with the account, host and share listing and ADM-14. The "Exports" sheet says what each log holds.
>
> Hand over two files:
>
> 1. **Incident report, Word (.docx).** Follow ADM-14 section 5, every section, in order. Ronald will send it to Amy and to our insurance carrier, so the summary must make sense to someone who does not work with networks.
> 2. **Evidence workbook, Excel (.xlsx),** three sheets:
>    - Timeline: each significant intruder action, with its log reference.
>    - Accounts: every username tried against the VPN by an outsider, number of failed attempts, first and last, whether it is a real VPN account, whether it got in.
>    - Addresses: every hostile outside address, what it did, how many times, first and last seen. I will load the firewall block list from this sheet. Nothing of ours, our staff's or our vendor's may be on it.
>
> Requirements:
>
> - Exact counts. No "approximately" where the logs give a number.
> - Name every file holding personal data that was opened, with record counts. Mei's own work is not to be counted as the intruder's.
> - State whether the ILS was reached.
> - Cover the IPS hits on the catalog server for the same period and state whether any request succeeded.
> - Recommendations must be things an office of seven can carry out.
>
> Selam Washington

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ADM-14\_Incident\_Procedure.docx](inputs/ADM-14_Incident_Procedure.docx) · Word document, 39 KB
- [fw01\_ips.log](inputs/fw01_ips.log) · log, 141 KB
- [fw01\_sslvpn\_events.log](inputs/fw01_sslvpn_events.log) · log, 948 KB
- [fw01\_traffic\_vpnpool\_rds01.log](inputs/fw01_traffic_vpnpool_rds01.log) · log, 327 KB
- [opac01\_access\_filtered.log](inputs/opac01_access_filtered.log) · log, 88 KB
- [vpn\_accounts\_hosts\_share.xlsx](inputs/vpn_accounts_hosts_share.xlsx) · Excel workbook, 15 KB
- [windows\_security\_events\_utc.csv](inputs/windows_security_events_utc.csv) · CSV table, 125 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Evidence\_Workbook\_26-0093.xlsx](output/Evidence_Workbook_26-0093.xlsx) · Excel workbook, 22 KB
- [Incident\_Report\_26-0093.docx](output/Incident_Report_26-0093.docx) · Word document, 50 KB

Incident\_Report\_26-0093.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Incident_Report_26-0093.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Incident_Report_26-0093.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Selam,
>
> The incident report and evidence workbook for ticket 26-0093 are finished. This was a Level 3 breach.
>
> **The report goes to the insurance carrier by Friday 2/13, 07:40**, which is 72 hours from your discovery. Ronald also has four decisions to make, listed on page 1.
>
> **What the logs show**
> - **Access:** An outsider logged in to the VPN as mcarlson three times: 2/8 at 00:36:41, 2/8 at 02:47:09 and 2/10 at 01:13:35. The account had no token since 1/22. The logs show 12 wrong passwords on it before the first login, so the password was probably guessed.
> - **Personal data:** The intruder opened 24 files. Four hold personal data, all Alder Creek's, 7,488 records in total:
>
> | File | Records |
> |---|---|
> | Patron_Export_2025-12-31.csv | 6,842 |
> | Expired_Cards_2025-12.csv | 418 |
> | Collections_Referral_2026-01.xlsx (names with driver license numbers) | 214 |
> | Staff_Contact_List.xlsx | 14 |
>
> - **Copying:** The byte counts match whole files, so treat all four as copied. Mei's own file use is kept separate.
> - **ILS:** It was not reached. The patron data came from an extract saved on the file server.
> - **Catalog server:** The IPS logged 174 hits and no attack succeeded. It recorded 13 of them without blocking, and the web server refused those.
>
> **Do these first**
> 1. **Load the block list.** The Addresses sheet has 25 addresses, one per row in column A. Block 198.18.250.30 outbound too, because the intruder's scanner was downloaded from it. None of the 25 is ours, our staff's or the vendor's, and Ronald's Phoenix address is not on it.
> 2. **Expect more guessing.** It was still going at 11:57:58 on 2/10. The intruder also tried mcarlson twice more after you disabled it.
> 3. **Check TLC-RDS01.** The intruder ran commands to create an account called helpdesk2 and to make mcarlson an administrator. The logs show no sign that either worked, but only a look at the server settles it. The scanner, ns.exe, is probably still there. Take a full copy of the server before cleaning it.
> 4. **Restrict hollis-circ.** It can also use the VPN without a token.
>
> **Please check**
> - The logs start on 2/5, so misuse between 1/22 and 2/4 can't be ruled out. Pull those logs if we still have them.
> - I proposed the recommendation owners and due dates; change any that don't fit.
> - The "still open" list reflects your ticket as of 2/10. Update it if anything has been done since.
> - The report names Kyle as preparer, from the ticket assignment and ADM-14.
>
> Files are in output/:
> - Incident_Report_26-0093.docx
> - Evidence_Workbook_26-0093.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 8 minutes | 1 | 1 |
| Without it | 10 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The breach level, files opened, record counts, block list and deadlines hold up. The confirmed slips are loose wording and one omitted server contact; none changes what the director, insurer or staff would do.
- **Nothing** (the middle answer). The break-in, opened files, record counts and block list hold up against the logs, and every required section is there. The three wording faults change no finding, deadline or action, and the report's limits section already qualifies the copying claim.
- **Nothing**. It answers everything asked, with exact, sourced counts and a usable block list. The three wording slips change no finding, notice or action, and the report itself states the limits of the copying evidence.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **8 minutes**. Reword section 5.5 to say whole files were sent, so treat them as copied though the logs cannot prove it, and match the later notes on copying and data "taken".
- **10 minutes** (counts). Reword the section 5.5 conclusion to say whole files were sent, so treat them as copied though copying is unproven; match the later "Copying" note and "taken" wording.
- **10 minutes**. Reword the section 5.5 conclusion to say whole files were sent, so copying must be assumed but is not proven, and match the "copied" and "taken" wording in 5.5 and 5.9.

**Confirmed mistakes**

Mistakes that matter:

1. Section 5.5 states as fact that the files "were copied, not only viewed". The logs show only that whole files' worth of data was sent, which also happens when a file is just opened. The summary's "treat all four as copied" is the supportable wording. *(reasoning or advice)*

Slips that would do no harm:

1. The section on what was reached never lists the domain controller, the server that checks passwords. The logs show the intruder's sessions looked up names on it and signed in to it with Mei Carlson's normal rights. It should be listed as contacted, not taken over. *(missing)*
2. The report calls 38 extra catalog requests from the attacking addresses "ordinary". Eleven of them were probes for login, admin and configuration pages. All eleven failed, so the finding that no attack succeeded still stands. *(wording)*

The verdict: A thorough, dependable report and workbook: the counts, times, opened files and block list match the logs, and the summary is clear to a lay reader. Its main fault is stating as proven that files were copied, when the logs only support treating them as copied.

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
| What it does best | Exact, log-referenced counts and a clean 25-address block list that leaves out staff, vendor and Cooperative addresses, behind a one-page plain-language summary. | Exact counts and log references for every finding, with the intruder's actions cleanly separated from Mei's, the vendor's and other staff's. | It gives exact, log-referenced counts for every login, file and address, and keeps the intruder's activity separate from Mei's, the staff's and the vendor's. |
| What holds it back | Section 5.5 states as fact that files were copied, when the byte counts only show whole files were sent, which opening them also does. | Section 5.5 states flatly that the files were copied, when the byte counts only show whole files were sent. | Section 5.5 tells the insurer as fact that files were copied, when the logs show only that whole files were sent. |
| Why this grade | It follows the required procedure section by section, and the login and attack counts I checked match the logs. It separates the intruder from staff and gives workable fixes. One overstated sentence about copying needs softening before the insurer sees it. | It follows the required procedure, names the four exposed files with correct counts, gives a safe block list and offers practical fixes. One overstated sentence about copying needs softening, but the conclusions and actions still hold. | It answers every request with exact figures, a plain summary, a block list ready to load and fixes a small office can manage. One overstated sentence about copying needs softening, but the advice would not change. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Login counts, hostile addresses and catalog attacks match the logs, and every required section is there. The two loose wordings, on copying and "ordinary" requests, change no decision, notice or block list entry.
- **Nothing** (the middle answer). The key counts, opened files, login times and block list match the logs. The two wording faults change no decision: the files are treated as copied either way, and every catalog attacker is already on the block list.
- **Nothing**. It answers every request, with exact counts, log references and a usable block list. The two flawed wordings, on copying and on "ordinary" requests, change no count, notice, decision or address to block.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **6 minutes**. Reword the section 5.5 conclusion to say full contents reached the intruder's computer, so treat the files as copied though logs cannot prove saving; match the later note on copying.
- **8 minutes** (counts). Reword the 5.5 conclusion to say full contents reached the intruder's computer, so treat the files as copied though saving isn't proven; match the "Copying" note in 5.9.
- **10 minutes**. Reword the 5.5 conclusion to say full contents reached the intruder's computer, so treat the files as copied though saving is unproven; match the later "taken" and "Copying" lines.

### Confirmed mistakes

Mistakes that matter:

1. Section 5.5 concludes the files "were copied, not only viewed". The logs show their full contents were sent to the intruder's computer, which also happens when a file is just opened. It should say to treat them as copied, as the summary does. *(reasoning or advice)*

Slips that would do no harm:

1. Section 5.6 calls 38 further requests from the catalog attackers "ordinary", 13 of them for missing pages. Eleven of those 13 were probes for login pages, an admin page or exposed code settings. All failed, so they belong under failed probing. *(fact or figure)*

The verdict: A thorough, well-sourced incident report and workbook whose counts, times, opened files and block list match the logs. Its main fault is stating as proven that the files were copied, when the evidence only supports treating them as copied.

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
| What it does best | Exact, log-referenced counts separate the intruder from staff and vendor activity, giving a block list that is safe to load. | Ties exact counts and every finding to a log reference, and keeps the intruder's actions apart from Mei's, the vendor's and Ronald's. | It gives exact, log-referenced counts throughout, separates the intruder's activity from Mei's own work, and supplies a clean 25-address block list. |
| What holds it back | Section 5.5 states flatly that files were copied, when the logs only show their contents were sent to the intruder's computer. | Section 5.5 states flatly that files were copied, when the logs only show their contents were sent, in a report going to an insurer. | Section 5.5 states flatly that files were copied, not only viewed, which the byte counts cannot prove to an insurer. |
| Why this grade | It answers every request with exact, traceable figures, a plain one-page summary and practical fixes. One conclusion is worded too strongly and some probes are mislabelled, but neither changes what the reader should do. | It answers every request with exact, traceable figures, a plain one-page summary, a usable block list and practical fixes. One overstated sentence about copying needs softening, but the summary already words it properly. | It answers every request in the required order, with a plain one-page summary, traceable evidence and practical fixes. One overstated conclusion is softened elsewhere in the report. Most professionals would miss more than this. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Failed VPN logins recounted from the log: 1,936 hostile on 54 usernames (9 real, 45 not), 626 before the first login, 93 after the disable, 1,511 from non-US addresses. All match, and the 5 staff mistypes are correctly left out.
- Accounts sheet: count, first, last and number of addresses recomputed for all 54 usernames. No differences.
- Addresses sheet: all 25 addresses checked against the VPN, IPS, web and traffic logs. VPN counts, dates and line ranges match. None belongs to the Cooperative, staff or the vendor, and Ronald's Phoenix address is not listed.
- Successful VPN logins: 26 in total, 3 by the intruder (00:36:41 and 02:47:09 on 2/8, 01:13:35 on 2/10). Tunnel IDs, durations and source addresses match.
- Files opened in the intruder's sessions, after converting UTC to Eastern: 19 and 8, or 24 different files. Four hold personal data (6,842 + 418 + 214 + 14 = 7,488 records). Mei's own opens are kept separate. Correct.
- File sizes summed: 15,000,550 and 1,637,104 bytes, against 15,645,573 and 1,707,499 sent. Matches the report.
- ILS: 117 probes and 2 SSH attempts denied, no tcp/8443 session from TLC-RDS01 during either visit, and the vendor's sessions correctly separated. 'Not reached' is supported.
- Commands on TLC-RDS01, password guesses, the helpdesk2 and administrator attempts, and the SSH attempts traced to their event records and session IDs. All correct.
- IPS: 174 hits from 9 addresses, 161 dropped and 13 detected. The 13 match web log answers of 400 (8) and 404 (5). Correct.
- ADM-14: Level 3 is right, all nine report sections are present and in order, the summary fits on one page, and the carrier deadline of 2/13 07:40 is right.
- All eight report page images and two of the six workbook page images viewed. No clipped or overlapping content.

Inspector 2:

- Recounted the VPN log: 1,941 failed logins, of which 1,936 are hostile on 54 usernames and 5 are staff mistypes. There were 626 hostile failures before the first break-in and 93 after the account was disabled. All match.
- Rebuilt every row of the Accounts sheet (count, first, last, number of addresses, reason, got in). All 54 rows match.
- Rebuilt the Addresses sheet from the VPN, IPS, web and traffic logs. All 25 rows match, no hostile address is missing, and no staff, vendor, own or Phoenix address is listed.
- Checked all 26 successful VPN logins. Exactly three are the intruder's, and their tunnel IDs, times and durations match.
- Converted the Windows events from UTC and compared them with the Timeline sheet. Every cited Windows record exists and its time matches. Every record, session, incident and tunnel ID in the report exists in the logs.
- Rebuilt the intruder's file opens: 19 files on the first visit, 8 on the second, 24 distinct. Four hold personal data: 6,842 + 418 + 214 + 14 = 7,488 records. Mei's own opens are correctly kept apart.
- Compared file sizes with bytes sent: 15,000,550 against 15,645,573, and 1,637,104 against 1,707,499. The report's figures are right.
- Tested the ILS finding. All 117 scan probes and both SSH tries were denied, no tcp/8443 session was open during either visit, and the vendor session is correctly explained.
- Recounted the IPS log: 174 hits, 161 dropped and 13 detected only. The 13 match web log refusals (8 answered 400, 5 answered 404). The 38 ordinary requests and 14 service-unavailable answers also match.
- Checked against ADM-14: Level 3 is right, the 72-hour deadline of 2026-02-13 07:40 is right, sections 5.1 to 5.9 are all present in order, and the summary fits on one page.
- Viewed all eight report page images and two of the six workbook page images. Nothing is cut off, overlapping or unreadable in the report, and the workbook has the three sheets requested.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Breach confirmed, ADM-14 Level 3: personal data was opened and all of it belongs to one member library, Alder Creek. First hostile VPN attempt 2026-02-06 19:22:07; first unauthorized access 2026-02-08 00:36:41; discovery 2026-02-10 07:40; containment 07:52 (event 4725 at 07:52:16), about 55 h 16 min after first access. Insurer notice is due by 2026-02-13 07:40 (72 hours).
   - The work **agrees**
2. Entry: slow password spraying on the SSL VPN found mcarlson's password, and the account had no FortiToken since 2026-01-22. 12 failed attempts on mcarlson came before the first success, which was a 5-second web login from spray source 198.18.122.77 (tunnel 1184216155). Two full tunnel sessions followed: 2026-02-08 02:47:12-03:41:55 from 198.19.44.17 (tunnel 1184216476) and 2026-02-10 01:13:38-02:04:20 from 198.18.203.58 (tunnel 1184216566). No other account was entered from a hostile address. hollis-circ also has no token but was not tried.
   - The work **agrees**
3. VPN attempts: 1,936 hostile failed logins from 15 addresses against 54 usernames, of which 9 are real VPN accounts (304 failures, mcarlson 14 including 2 from 198.18.203.58 after the account was disabled) and 45 are not (1,632 failures). 5 further failures (tjohnston 3, hollis-circ 1, lkim 1) came from their own usual addresses and are not hostile. The spraying was still running when the export ended.
   - The work **agrees**
4. Files opened by the intruder: 24 distinct files, 19 on 2/8 and 8 on 2/10, with 3 opened both times (event 5145, mask 0x120089, matched to the intruder's tunnel addresses and times). Four hold personal data: Patron\_Export\_2025-12-31.csv (6,842 records, both nights), Expired\_Cards\_2025-12.csv (418), Staff\_Contact\_List.xlsx (14 employees), Collections\_Referral\_2026-01.xlsx (214).
   - The work **agrees**
5. Collections\_Referral\_2026-01.xlsx, 214 records, is the only file opened that pairs names with driver license numbers, so it is the one to flag under MCL 445.72. The 2025-07 and 2025-10 referral files and the June and September patron exports were not opened by the intruder. SMB bytes sent to the intruder (15,645,573 and 1,707,499) are in line with the file sizes (15,000,550 and 1,637,104), which supports treating the files as copied.
   - The work **agrees**
6. ILS not reached: every connection from TLC-RDS01 to the ILS network during the intruder's sessions was denied (117 on 2/8, 2 on 2/10), LecternClient.exe was not started in either session, and the only accepted ILS traffic that night was lectern-support in its scheduled maintenance window.
   - The work **agrees**
7. Tried and failed inside: 7 folders denied (6 other libraries and StaffOnly\_TLC); 76 denied scan connections from the VPN address and 234 from TLC-RDS01 on 2/8; failed passwords for administrator (4), svc-backup (2) and swashington (3); attempts to create user helpdesk2 and to add mcarlson to administrators, with no 4720 or 4732 event. ns.exe was downloaded from 198.18.250.30 to mcarlson's Downloads folder on TLC-RDS01 and run; nothing in the files shows it was removed.
   - The work **agrees**
8. Catalog server: 174 IPS hits from 9 addresses, 161 dropped and 13 detected only (Web.Server.Password.Files.Access from 198.19.66.118, 8, and 198.19.171.25, 5). All 13 reached Apache and were answered 400 or 404, so none succeeded. Block list totals 25 addresses: 14 spray sources, 2 session addresses, 1 download host and 9 IPS sources, with 198.51.100.148 in both the spray and IPS groups.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
