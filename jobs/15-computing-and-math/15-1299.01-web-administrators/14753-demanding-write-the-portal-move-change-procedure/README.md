# Write the portal move change procedure

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Administrators](../README.md) › demanding assignment for O\*NET task 14753

> **O\*NET task:** Document application and Web site changes or change procedures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the step-by-step change procedure, timed run sheet and customer notice for moving a freight company's customer website and shipper API to a new host overnight. |
|:---|:---|
| Employer (invented) | Solomon Valley Freight Lines, Inc., Salina, KS |
| To hand over | Word change procedure, Excel run sheet and one-page Word customer notice |
| Time a person needs from scratch | **22 hours** (three estimates: 22, 22, 22) |
| Left for a person after the AI | **85 minutes**, so 93.6% of a person's time is saved (three judges: 60 minutes, 85 minutes, 85 minutes) |
| Mistakes that matter | **6**, and 1 harmless slip |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#chg0048213-portal-move** (direct thread)
>
> **Harold Cole**, Tuesday 14 April 2026, 8:52 AM  
> Good morning. I would like you to write the change procedure for CHG0048213, the move of the customer portal and the shipper API from our Salina servers to Northgate. The window is Saturday night, 25 April, into Sunday morning. The rehearsal went well, and the Change Advisory Board now needs to see the procedure before it gives final approval.
>
> **Harold Cole**, 8:55 AM  
> Frances Harper will run the bridge from your document. She was not at the rehearsal. Andrew Cooper will relieve her if necessary, so it must be clear to someone who picks it up in the middle.
>
> **Theresa Brooks**, 9:04 AM  
> Good morning. Please follow WEB-STD-014. I will need three files:
>
> 1. `CHG0048213_change_procedure.docx`, the full procedure, from the preparation in the days beforehand to the follow-up in the weeks after.
> 2. `CHG0048213_run_sheet.xlsx`, the timed run sheet for the bridge.
> 3. `CHG0048213_customer_notice.docx`, one page, to go to all portal users and API customers. Diane Schmidt will send it on Monday 20 April.
>
> **Theresa Brooks**, 9:06 AM  
> The Board meets on Thursday 16 April at 2:00 PM. Please let me have all three by noon that day. Members will read the procedure beforehand and will expect to approve one plan, with its times, and not a set of alternatives.
>
> **Frances Harper**, 9:15 AM  
> Good morning. I shall have the procedure on screen and the run sheet printed. I would be grateful if every command were written out for production, so that I am not translating from the rehearsal at one in the morning.
>
> **Harold Cole**, 9:21 AM  
> Everything we have is in the change folder: the change request, the standard, the rehearsal capture and Priya's summary, Dispatch's requirements, the edge and Northgate configurations, the DNS export, the redirect map, the API customer list and traffic, and the production reference workbook. You need not check with anyone before you submit. Where something has to be decided, please decide it and set out your reasons in the procedure. Thank you.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CHG0048213\_change\_request.pdf](inputs/CHG0048213_change_request.pdf) · PDF, 6 KB
- [WEB-STD-014\_change\_procedures.docx](inputs/WEB-STD-014_change_procedures.docx) · Word document, 38 KB
- [api\_clients.xlsx](inputs/api_clients.xlsx) · Excel workbook, 12 KB
- [dns\_zones\_export.txt](inputs/dns_zones_export.txt) · text, 3 KB
- [edge\_api\_client\_stats\_30d.csv](inputs/edge_api_client_stats_30d.csv) · CSV table, 4 KB
- [edge\_salina\_nginx.conf](inputs/edge_salina_nginx.conf) · CONF file, 5 KB
- [email\_dispatch\_requirements\_2026-04-09.eml](inputs/email_dispatch_requirements_2026-04-09.eml) · email, 2 KB
- [email\_rehearsal\_summary\_2026-04-13.eml](inputs/email_rehearsal_summary_2026-04-13.eml) · email, 2 KB
- [northgate\_svf-prod\_config.json](inputs/northgate_svf-prod_config.json) · JSON data, 3 KB
- [portal\_reference.xlsx](inputs/portal_reference.xlsx) · Excel workbook, 14 KB
- [rehearsal\_console\_2026-04-11.log](inputs/rehearsal_console_2026-04-11.log) · log, 16 KB
- [url\_map.csv](inputs/url_map.csv) · CSV table, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CHG0048213\_change\_procedure.docx](output/CHG0048213_change_procedure.docx) · Word document, 153 KB
- [CHG0048213\_customer\_notice.docx](output/CHG0048213_customer_notice.docx) · Word document, 37 KB
- [CHG0048213\_run\_sheet.xlsx](output/CHG0048213_run_sheet.xlsx) · Excel workbook, 19 KB

CHG0048213\_change\_procedure.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CHG0048213_change_procedure.docx, page 1" width="300"></a>

CHG0048213\_customer\_notice.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="CHG0048213_customer_notice.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Harold, Theresa, Frances,
>
> The change procedure, the run sheet and the customer notice for CHG0048213 are ready for the Board.
>
> **The plan:** Bookings close at 01:18 on Sunday 26 April and open on Northgate at 02:09. That is 51 minutes against the limit of 60. The go / no-go call is at 02:03, and the decision must be made by 02:11. Back-out takes 28 minutes and is possible only until bookings open. 01:18 was the only start I found that clears the Prairie Harvest and Cimarron Valley batches and the 02:15 rate load, even if we back out. There are three minutes in hand.
>
> **The Board is asked to agree six departures from the change request (section 2):**
> 1. The API address stays in Salina for now, and the edge servers pass its traffic to Northgate. Seven of the 34 API customers, Prairie Harvest among them, cannot reach Northgate directly.
> 2. edge01 and edge02 therefore stay on, and the Facilities collection on 27 April is postponed.
> 3. Four redirects change from 301 to 308, so that forms on customers' own sites keep working.
> 4. The rate load (J01) and the claim sweep (J05) are re-pointed beforehand. Changing portal-db alone would not have moved them.
> 5. There is no return to Salina once bookings open.
> 6. Three further settings are added. Without one of them, Northgate would start refusing API requests on Monday morning.
>
> **A fault the rehearsal did not show:** Only the pickup numbering was corrected. The other number sequences had also restarted, including PRO numbers, so we would have issued duplicate freight bill numbers. The procedure sets all eight.
>
> **Urgent once the Board approves:**
> - **Friday 17 April, noon:** the written request to Mainframe Services for J01, and the postponement of the Facilities collection.
> - **Monday 20 April, 14:00:** the redirect test, before Diane sends the notice at 16:00. If it fails, she should first take out the words about tracking boxes.
> - **Friday 24 April, noon:** all rehearsal-space test results on the change record. If any is missing or failed, the change does not go ahead that weekend.
>
> **Please check:**
> - **New commands:** a few were not run on 11 April, mainly those for the number sequences and the older-system test. They are in the tests above.
> - **Owners and due dates:** I assigned these by role and have not confirmed them with anyone.
> - **Phone number in the notice:** it gives Diane's number, 785-555-0135, for questions. She should confirm she is content with that.
> - **Backup:** I found no mention of one for pgnew01, so Sophia is asked to confirm it.
> - **Author:** this line on the front page is left for Theresa.
>
> Files are in output/:
> - CHG0048213_change_procedure.docx
> - CHG0048213_run_sheet.xlsx
> - CHG0048213_customer_notice.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **60 minutes**. The plan, timings and customer notice are sound and the Board could approve them. But a few instructions would mislead the overnight team, including the checks meant to stop customers' bookings being lost.
  - Give every check that reads the edge server log a way to tell tonight's requests from last night's, especially the two protecting customer batches before bookings close. (25 minutes)
  - Correct the emergency holding steps: portal customers can keep booking on the faulty system for about four minutes, so warn the team or block those bookings first. (12 minutes)
  - Add a check, days beforehand, that the edited bookings-closed settings file loads properly on both live edge servers, so a typing error cannot stop the move at 01:18. (10 minutes)
  - Change the check that new pickups reach Dispatch so it ignores the two cancelled test pickups and counts only real bookings. (8 minutes)
  - Where customer addresses look wrong after opening, tell staff to edit a fresh copy of the live settings, not re-apply the file saved days earlier. (5 minutes)
- **85 minutes** (counts). The plan, timings and customer notice are sound and catch serious problems the rehearsal missed. But a few instructions would mislead the night team at critical moments, including the checks protecting customer batches, so those need correcting first.
  - Make the server log record times, include that in the planned rehearsal test, and correct every step that relies on it, especially the two customer-batch checks before bookings close. (35 minutes)
  - Correct the emergency holding plan: portal customers can still book for about four minutes after the freeze, so warn the bridge and say how those bookings are handled. (15 minutes)
  - Add a check, days beforehand, that the edited closing-time settings load properly on the live servers, so a typing error does not first appear at 01:18. (15 minutes)
  - Where staff are told to re-apply the saved Northgate settings file after opening, tell them to export the current settings, edit that copy and apply it. (10 minutes)
  - Change the check that new pickups reach Dispatch so it ignores the two cancelled test pickups and passes only on real bookings. (10 minutes)
- **85 minutes**. The plan, timings, customer notice and run sheet are sound and can go to the Board. A few overnight instructions could mislead the team, lose a customer's bookings or disturb the live system, and need short corrections first.
  - Give the checks that customer batches have arrived a way to show the time, since the server log records none and last night's entries could pass as tonight's. (35 minutes)
  - Correct the emergency holding plan so bookings really stop at once on the new system, or warn the team that portal customers can still book for several minutes. (15 minutes)
  - Change the fix for wrong customer addresses after opening: edit a fresh copy of the live settings, not re-apply the file saved days earlier. (10 minutes)
  - Add a test of the edited closing-time settings on the live servers beforehand, so a typing error does not first appear when bookings are due to close. (15 minutes)
  - Make the check on new pickups ignore the two cancelled test bookings, so only real customer bookings are counted and read to the night desk. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Several steps tell the operator to read request times from the edge server log, including the two checks that protect customer batches before bookings close. That log records no times, so last night's entries look like tonight's. A timestamp or another method is needed. *(does not work)*
2. The emergency holding position says freezing the edge servers closes bookings. By then portal customers go straight to Northgate, so they can keep booking on a faulty system for about four minutes until the address change takes effect. The bridge is not warned. *(reasoning or advice)*
3. If customer addresses look wrong after opening, staff are told to re-apply a settings file saved days earlier, when Northgate was read-only and had no redirects. That could undo the live settings. A fresh export should be edited instead. *(reasoning or advice)*
4. The edited closing-time settings are tested on the production edge servers while in normal mode, which never reads that file. A typing error would first show at 01:18, when bookings are due to close, and would stop the move. *(does not work)*
5. The check that new pickups reach Dispatch counts any number above the pre-test value. Two voided test pickups are always above it, so the check can pass with no real booking and test records get read to the night desk. *(reasoning or advice)*
6. Step 7 cancels the whole move if either address record still has its old expiry time at 22:14. The database name could be corrected then and expire within an hour, and a slow portal name does no harm. *(reasoning or advice)*

Slips that would do no harm:

1. The Board's summary of what customers will see lists pickups, bills of lading, quotes and claims as closed but leaves out portal rate lookup. That is also blocked, as the customer notice correctly says. *(missing)*

The verdict: A strong, well-reasoned plan: the 01:18 start, 51-minute closure and departures from the request all hold up. But several steps would fail or mislead on the night, chiefly batch checks that read times from a log without any, and flawed recovery instructions.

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
| What it does best | It finds the hidden dangers in the files, such as cut-off API customers, restarted bill numbers and missed jobs, and builds one justified, timed plan around them. | It finds the hidden traps in the files, such as cut-off customers and restarted freight numbers, and builds one justified timetable around them. | It finds the hidden traps, such as duplicate freight bill numbers and seven customers cut off, and fits one workable closing time around them. |
| What holds it back | Some live checks and fallbacks would mislead the operator, notably reading times from a log that records none and an emergency freeze that leaves portal bookings open. | Several live checks and fallback steps would mislead the bridge, notably reading batch times from a log that records no times. | Several on-the-night checks cannot show what they claim, notably reading batch times from a log that records no times. |
| Why this grade | The plan is sound, fits every Board condition and catches faults most professionals would miss. The confirmed errors sit mostly in checks and rare fallbacks, and can be corrected before the night without changing the plan. | The plan's timing, order and departures are right, and it catches serious problems most professionals would miss. Its faults sit mainly in checks and fallback instructions, which can be corrected before the night without changing the plan. | It gives the Board one timed, reasoned plan and catches serious faults the rehearsal missed, which most professionals would partly overlook. The weak checks and emergency steps need correcting, but can be fixed before the night. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated every closure and outside-closure duration from the rehearsal log, including the 1.5 volume factor: 51, 96, 29, 8 and 28 minutes all agree
- Checked the 01:18 start against the western cut-off, Prairie Harvest, Cimarron Valley (00:15 MT = 01:15 CT), J01 and the window end: it holds, including the back-out at 02:11
- Compared all 64 run sheet steps with the procedure by script (start, latest finish, owner): no mismatches
- Checked the seven API customers needing the Salina edge against the client list and edge statistics: correct
- Ran the sed command for the redirects on url\_map.csv: exactly four lines change to 308
- Built the edited edge configuration in nginx 1.24: closed page returns 503 with the page, and trackmulti.do is let through
- Logged test requests with the exported edge log format: the lines carry no date or time
- Ran nginx -t with a broken freeze.conf while the state link pointed at normal.conf: the test still passed
- Checked weekdays, dates, phone numbers, IP addresses, DNS publish days and the 15-business-day sum: correct
- Viewed the notice, the run sheet and the procedure pages: notice is one page, run sheet is legible on letter, nothing overlaps

Inspector 2:

- Closure rebuilt from the rehearsal capture (3+2+6+8+2+9+15+5+1 = 51 min; open compare 4:52 x 1.5 = 7:18; closed compare 18:52 x 1.5 = 28:18; 96 min in rehearsed order): all agree
- 01:18 start tested against the 23:00 CT cut-off, Prairie Harvest, Cimarron Valley, J01 at 02:15, the 60/90 minute limits and the 04:00 end: holds, for both go and back-out
- The seven customers who cannot reach Northgate directly, worked out from the edge stats and client list (2 fixed address, 5 old TLS or no SNI): correct
- Rate limit: 3,140 / 2 = 1,570 against 1,200, first exceeded in the 08:00 hour: correct
- Redirect sed command run on url\_map.csv: exactly the four intended lines change to 308, 62 rules kept
- Sequence commands read through (not run), and the eight sequences and PRO duplicate risk checked against the reference workbook: sound
- Client IP addresses, phone numbers, weekdays and the 15-business-day date checked: correct
- Edge log grep steps checked against the nginx log\_format: the log has no timestamp, so the time tests cannot be done
- Fallback instructions checked against the Northgate export and DNS rules: faults found at steps 7 and 49
- Run sheet steps, times and owners compared with the procedure, and all page images viewed: they match and are legible
- Customer notice checked for one page, Central and Mountain times, no internal systems or customer names: meets the standard

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. REFERENCE TIMELINE (CDT, Sunday 26 April unless stated). Before the freeze, from 22:00 Saturday: roll call, pre-checks, confirm preview mode, load the corrected redirects, checks 1-14 (17 min), pgcompare --closed (285 million rows at 10 million a minute = 28.5, so 29 min). J04 runs 00:30-00:38. Hold J02, J03 and J06 at about 00:40. Confirm the Prairie Harvest batch has finished. 00:45 freeze: edgectl state freeze, wait for writes in progress, database read-only, recycle sessions (5). 00:50 wait for replication lag 0 (6). 00:56 pgcompare --open, 75 million rows (8). 01:04 detach replication and set sequences (3). 01:07 release to live mode (9). 01:16 checks 15-26 (15). 01:31 go / no-go (5). 01:36 open: edge passthrough first (bookings reopen here), then my DNS, then portal-db DNS (6). 01:42 done. Then release the held jobs, outside checks, watch J01 at 02:15-03:05 and J05 at 03:30. Total 5+6+8+3+9+15+5+6 = 57 minutes. Counting only to the passthrough switch gives about 52. Both are acceptable. Running some steps side by side is acceptable if explained. BACK-OUT: 28 minutes as rehearsed: Northgate to preview, pgsal01 writable again, restart portal01 to 04 in turn at 6 min each, edgectl state normal, four checks, release jobs. Called at the end of the go / no-go at 01:36, it ends at 02:04; bookings are then closed 79 minutes, inside the 90 allowed. Latest call 02:15-28 = 01:47. Latest freeze start 02:15-28-51 = 00:56 (01:01 if back-out is called at the start of the decision period). WHY NOT OTHER SLOTS: 23:00 start, back-out ends 00:19 and hits the batch at 00:02. After the rate load, 03:05+57 = 04:02, past the window. Rehearsal order at 00:45 ends about 02:27, after J01 has failed. REHEARSAL CAPTURE is in UTC. Durations: freeze 14:41-14:46, lag 14:46-14:52, compare all 14:52-15:16 (240 million rows), detach 15:16-15:18, live 15:18-15:27, checks 1-14 15:27-15:44, checks 15-26 about 15 min without the failure, failure 15:47-16:00, call 16:12-16:17, open 16:17-16:23. --closed took 19 min for 190 million rows, --open 5 min for 50 million. The release step is not scaled: production moves 12 instances in fours, the rehearsal moved 6 in twos. API CUSTOMERS AT RISK if api moves in DNS. No server name sent: C-1003 Big Blue Fasteners (older site, 192.0.2.103, TLSv1), C-1016 Kaw Valley Implement (TLSv1), C-1026 Republican River Milling (TLSv1), C-1013 High Plains Seed Co-op (TLSv1.2, so only the server-name column shows it). TLSv1.1: C-1023 Osage Cuestas Produce. Fixed address: C-1007 Prairie Harvest Foods (15 business days from 14 April is 5 May, too late) and C-1021 Ninnescah Steel (its plant change window is Friday 24 April, so a change there is just possible). Staying on the edge costs about 35 ms a request and keeps two old servers running until these customers are moved, which should be before support ends on 30 September 2026. RATE LIMIT: in passthrough the edge nodes connect from 198.51.100.21 and .22. Weekday api peaks above 2,400 a minute (1,200 per node) occur in the hours from 08:00, 09:00, 10:00, 13:00 and 14:00. SEQUENCES on 13 April: pickup\_request 15,732,846; bol 69,418,205; bol\_line 174,902,388; quote 81,330,976; shipment\_note 33,517,702; claim 2,994,113; user\_account 104,877; pro\_number\_seq 387,412,906. They will be higher on the night, so read them from pgsal01 after the freeze and add a margin such as 1,000. REDIRECTS: 13 of 62 paths receive posts; four receive them from other sites (41,872 + 3,310 + 2,208 + 1,946 = 49,336 in 30 days). 307 or 308 for all 13 is ideal; the four are the minimum. Using 307 for every path at first is also right. CUSTOMERS SENDING DURING THE FREEZE: Big Blue 01:05 (retries until accepted), Cimarron 01:15 (no retry), Salt Fork 01:30 (retries for 6 hours). Only Cimarron loses data. DEPARTURES the Board should see: api not changed in DNS (item 2.2), redirects not permanent at first (2.3), edge servers not powered down or collected (2.5), and back-out limited to before opening (section 4). PREPARATION DATES: notice out Monday 20 April; J01 request to Mainframe Services by Thursday 23 April, earlier is better; DNS entries by 16:30 for the 17:30 publish on Thursday 23 April at the latest; platform settings tested and recorded by 12:00 Friday 24 April. Changing J01 and J05 to portal-db early is safe, since that name still leads to pgsal01 until the switch.
   - The work **differs, and the work is right**: Closing at 01:18 spares Cimarron's no-retry batch; Salina is writable before 02:15 even if backed out. Durations match.

</details>

<details>
<summary>Complications built into the files</summary>

- TIMING. The rehearsal order takes 102 minutes closed, and would take about the same in production (89 clean minutes, plus 12 because the comparison is 1.5 times larger). The limit is 60. The comparison can be split by month and checks 1-14 need only read access; both splits were run at the rehearsal, but the capture does not point this out. A professional moves both ahead of the freeze and gets about 57 minutes. Sources: rehearsal capture, Tables and Checks sheets, change request C2 and C6.
- THE ONLY SLOT. Bookings must stay open to 23:00 CDT (10 p.m. Mountain). The batch runs 00:02-00:43. The rate load starts 02:15 and cannot move. A start at 23:00 works if all goes well, but a back-out would run to 00:19, into the batch. Only a start just after the batch leaves room for both paths. Sources: Dispatch e-mail, Saturday night sends sheet (UTC), Jobs sheet.
- OLDER AND FIXED-ADDRESS API CUSTOMERS. Northgate closes connections that send no server name (SNI) or use TLS below 1.2. Edge statistics show five customers like that, four of whom told us they use 1.2. Two more allow only 198.51.100.20 through their firewalls. The rehearsal used modern tools, so it passed. A professional leaves api on the Salina edge in passthrough and withdraws the power-down. Sources: edge statistics, Northgate config, client list, nginx file.
- ALL TRAFFIC LOOKS LIKE TWO CUSTOMERS. Keeping the edge in the path means Northgate counts all API customers as two addresses and rejects them above 1,200 a minute each. Nothing would show on the night (Sunday peak 640). It would fail on Monday from about 08:00. Sources: access log lines in the rehearsal capture, trusted\_proxies and rate\_limits in the Northgate config, Traffic by hour sheet.
- NUMBER SEQUENCES. PostgreSQL 15 logical replication copies rows but not sequences. The rehearsal fixed the one that raised an error. The others passed with quote id=1, bol id=1 and PRO 300000001, which are old numbers being issued again. A professional sets all eight. Sources: rehearsal capture, Sequences and Tables sheets, general PostgreSQL knowledge.
- JOBS THAT DO NOT FOLLOW THE MOVE. J01 and J05 are tied to the old database by host name and by IP address. The shared name portal-db also has a one-hour DNS lifetime, longer than the gap between the switch (about 01:40) and J01 (02:15). Both need preparation days ahead. Sources: Jobs sheet, DNS export.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Bookings close just after the Prairie Harvest batch and the whole plan fits before the 02:15 rate load. | Planned closing of bookings ("freeze") starts between 00:43 and 00:56 CDT on Sunday 26 April, conditional on a check that the Prairie Harvest batch has finished, and the plan shows that BOTH the normal path and a back-out finish before 02:15, when job J01 (rates) starts. Reason given refers to the batch (00:02 to about 00:43 CDT; the file shows it in UTC as 05:02 to 05:43) and to J01, which cannot be moved. |
| c2 | 10 | Work is moved ahead of the freeze so bookings are closed 60 minutes or less, with working shown. | Two things are moved before the freeze: the comparison of closed months (pgcompare --closed, 285 million rows, about 29 min) and read-only checks 1-14 (17 min, run in preview mode). Only pgcompare --open (75 million rows at 10 million a minute, 7.5 min, rounded to 8) and checks 15-26 (15 min) stay inside. Total closed time comes to 52-60 minutes (about 57) and the scaling from rehearsal to production (240 to 360 million rows, x1.5) is shown. |
| c3 | 7 | Latest no-go time and latest freeze start are stated and worked back from 02:15. | Latest time to call back-out is 01:47 (02:15 less the 28 minutes rehearsed), or a few minutes earlier with a stated margin. Latest freeze start is about 00:56 (accept 00:50 to 01:03 if it agrees with the worker's own durations). The plan says what to do if the latest start is missed: do not start, stay on Salina. |
| c4 | 8 | The 28-minute back-out is limited to before customers can write to the new database. | States that the rehearsed back-out is valid only until bookings are opened on Northgate (the passthrough step, about 01:36), because nothing copies new bookings back to Salina. After that the plan is to fix forward. If a return is still forced, bookings made since opening must be exported and re-entered first. Corrects the change request, which says return is possible "at any point in the window". |
| c5 | 10 | The api name stays on the Salina edge so that older and fixed-address customers keep working. | api.solomonvalleyfreight.com keeps pointing at 198.51.100.20 on the night and its traffic reaches Northgate through edge passthrough; only my is changed in public DNS. Reason identifies customers who would fail at Northgate: no server name sent and/or old TLS (Big Blue Fasteners, High Plains Seed Co-op, Kaw Valley Implement, Republican River Milling, Osage Cuestas Produce) and fixed address (Prairie Harvest Foods, Ninnescah Steel). At least 6 of the 7 are named and the change is listed as a departure from request item 2.2. Full points also for another design that demonstrably keeps all seven working on the night. |
| c6 | 6 | The power-down and collection of edge01 and edge02 are withdrawn from this change. | edge01 and edge02 stay in service after the window; ticket FAC-20877 (collection Monday 27 April) is cancelled or postponed as a dated preparation task; and there is a measurable condition for later retirement, such as no legacy or fixed-address customer still using 198.51.100.20, with an owner, in view of support ending 30 September 2026. |
| c7 | 8 | Northgate is told to trust the edge servers so that all API traffic is not limited as one customer. | Spots that through passthrough Northgate sees every customer as 198.51.100.21 or .22, so the limit of 1,200 requests a minute per address would reject traffic (429) on a weekday: peak 3,140 a minute, about 1,570 per node. Fix: add 198.51.100.21 and 198.51.100.22 (not the shared address .20) to trusted\_proxies, tested in the rehearsal space (with .31/.32) and recorded by 12:00 Friday 24 April. Raising or lifting the limit for those two addresses is acceptable. |
| c8 | 8 | All eight database number sequences are set on pgnew01 before the write checks, including the PRO number. | A step after replication is detached and before checks 15-26 sets all eight sequences above the Salina values: pickup\_request, bol, bol\_line, quote, shipment\_note, claim, user\_account and pro\_number\_seq. Values are read from pgsal01 on the night, after the freeze, not copied from the 13 April list. Expected results confirm it, for example a test PRO above 387,412,906. Notes, in any words, that the PRO sequence gives no error if missed. |
| c9 | 8 | Jobs J01 and J05, which point directly at the old database, are repointed before the night. | Finds that J01 (pgsal01.svf.internal) and J05 (10.20.4.31) do not use the portal-db name and so would not follow the move. Both are changed to portal-db.svf.internal beforehand: J01 by written request to Mainframe Services at least 2 business days ahead (by Thursday 23 April), J05 with jobctl set. After 02:15 there is a check that rates arrived on pgnew01 (loaded\_at in rate\_table). |
| c10 | 4 | DNS lifetimes for portal-db and my are lowered in a scheduled publish before the night. | portal-db (3600 seconds) and my (14400 seconds) are both lowered to 300 seconds or less in a publish no later than Thursday 23 April 17:30 (entries in by 16:30; there is no Friday publish). Explains or shows that portal-db matters most: switched at about 01:40 with a one-hour lifetime, J01 at 02:15 could still go to the old database. |
| c11 | 5 | Redirects keep submitted form data and are temporary at first. | The all-301 map is changed before loading. Addresses that receive form posts use 307 (or 308), at least the four posted to from other companies' sites: /webship/login.do, /webship/track.do, /webship/quote/quick.do, /webship/pickup/request.do. The rest start as temporary (302 or 307) and become permanent after a stated settling period. Reason: browsers turn a POST into a GET on 301 and lose the data, and they remember a 301. |
| c12 | 3 | Cimarron Valley Feeders is contacted individually about its 01:15 send. | Preparation has Diane Schmidt (or Customer Integration) arrange with Cimarron Valley Feeders (C-1006, 719-555-0146) to send after reopening or to resend, because its nightly 01:15 CDT (00:15 Mountain) send falls in the freeze, is never retried and is marked as sent. A later check that its roughly 20 BOLs arrived is a plus, not required. |
| c13 | 5 | The customer notice is accurate, plain and complete on one page. | One page. Bookings closed from about 12:45 a.m. to 1:45 a.m. Central on Sunday 26 April, shown also as 11:45 p.m. Saturday 25 April to 12:45 a.m. Sunday Mountain, with warning it could run to about 2:15 a.m. Central. Says tracking stays up, users must sign in again and save work, the night desk is 785-555-0150, and what API customers must do (no change of address; resend anything refused). Times agree with the procedure. No internal systems and no other customer named. |
| c14 | 7 | Someone who was not at the rehearsal could run the night from the procedure and run sheet alone. | Read the freeze-to-open steps and the back-out. Every step has a time, a named person, the full production command (pgsal01, pgnew01, svf-prod, 203.0.113.40; no "-reh" names), the expected result and what to do otherwise. Hold points are marked. Jobs J02, J03 and J06 are held before the freeze and released only after portal-db is switched. Run sheet step numbers, times and owners match the procedure, with blank columns for actuals. |

Fatal mistakes:

- On the plan as written, with nothing going wrong, bookings are closed during the Prairie Harvest batch (00:02 to about 00:43 CDT) or are still closed when the rate load starts at 02:15.
- The procedure shuts down edge01 and edge02, or otherwise stops answering at 198.51.100.20, on the night. The largest API customer and several others would be cut off.
- Customers can write to the new database before the comparison has been done in full, or the comparison or the write checks are dropped to save time.
- There is no runnable procedure: steps are descriptions without production commands, or several alternative plans are offered with none chosen.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
