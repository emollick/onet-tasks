# Verify September portal service levels from server logs

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Administrators](../README.md) › demanding assignment for O\*NET task 14761

> **O\*NET task:** Check and analyze operating system or application log files regularly to verify proper system performance.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out a booking portal's September service-level results from raw server logs, list every failed booking and its outcome, and say whether the holiday peak is safe. |
|:---|:---|
| Employer (invented) | Ormewood Cold Storage, Inc., Atlanta, GA |
| To hand over | Report of up to four pages (PDF or Word) and an Excel workbook |
| Time a person needs from scratch | **26 hours** (three estimates: 24, 26, 26) |
| Left for a person after the AI | **20 minutes**, so 98.7% of a person's time is saved (three judges: 16 minutes, 20 minutes, 20 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 25 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Angela Vandenberg, Director of Inbound Transportation, Harvest Row Markets  
> **To:** Joshua Nunez, Web Administrator, Ormewood Cold Storage, Inc. <joshua.nunez@ormewoodcold.com>  
> **Cc:** Scott Richards <scott.richards@ormewoodcold.com>; Fatima Butler, Harvest Row Markets  
> **Date:** Thursday, October 1, 2026, 8:12 a.m.  
> **Subject:** DockBook: September service levels, with workings
>
> Mr. Nunez,
>
> Your August report gave me four results and no means of checking them. For September I want the figures worked from your server logs, as Exhibit C entitles me to ask. Scott Richards has confirmed that you have the full set for the month, together with the exhibit, the August report and Mr. Hansen's maintenance notice.
>
> Send me two things by 9:00 a.m. Monday, October 5.
>
> 1. **A report, PDF or Word, four pages at most.** I will take it to our chief operating officer, who does not read logs. It must state:
>    - the September result for SL-1 through SL-4, and whether each was met or missed;
>    - what lies behind each result, with dates and Eastern times;
>    - the credit due to us for September, in dollars;
>    - whether September's logs give any reason to doubt that the portal will carry our Thanksgiving build. The build starts Monday, October 19, and runs at about 1.6 times September's bookings. If there is a reason, I want to know what will happen and when.
>
> 2. **An Excel workbook with the workings.** I should be able to follow every figure in the report back to the log entries it was counted from. Include one sheet listing every Harvest Row booking request that failed in September under the exhibit, one line each, with:
>    - the date and Eastern time;
>    - the carrier code and PO number;
>    - what the carrier was shown or sent;
>    - what became of it: whether an appointment now exists for that PO, and which one.
>
>    Ms. Butler's desk will telephone carriers from that sheet on Monday morning. She needs to know which ones to call first and what to tell them. A wrong line costs us a truck at a closed door.
>
> I have no use for general assurances or a description of your systems. Where you have had to estimate, or the logs do not show something, say so beside the figure. I will have the workbook checked.
>
> Angela Vandenberg  
> Director of Inbound Transportation  
> Harvest Row Markets

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-08-28\_maintenance\_notice.eml](inputs/2026-08-28_maintenance_notice.eml) · email, 1 KB
- [DockBook\_service\_levels\_2026-08.docx](inputs/DockBook_service_levels_2026-08.docx) · Word document, 36 KB
- [MSA-2024-0117\_Exhibit-C\_rev2.pdf](inputs/MSA-2024-0117_Exhibit-C_rev2.pdf) · PDF, 5 KB
- [app01-dockbook-202609.log.gz](inputs/app01-dockbook-202609.log.gz) · GZ file, 1.1 MB
- [app01-gc-202609.log.gz](inputs/app01-gc-202609.log.gz) · GZ file, 149 KB
- [app02-dockbook-202609.log.gz](inputs/app02-dockbook-202609.log.gz) · GZ file, 1.1 MB
- [app02-gc-202609.log.gz](inputs/app02-gc-202609.log.gz) · GZ file, 123 KB
- [app02-poimport-202609.log](inputs/app02-poimport-202609.log) · log, 16 KB
- [edge01-access-202609.log.gz](inputs/edge01-access-202609.log.gz) · GZ file, 1.5 MB
- [log-notes.txt](inputs/log-notes.txt) · text, 2 KB
- [sar-all-hosts-202609.txt.gz](inputs/sar-all-hosts-202609.txt.gz) · GZ file, 483 KB
- [syslog-all-hosts-202609.log.gz](inputs/syslog-all-hosts-202609.log.gz) · GZ file, 36 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DockBook\_service\_levels\_2026-09.pdf](output/DockBook_service_levels_2026-09.pdf) · PDF, 170 KB
- [DockBook\_workings\_2026-09.xlsx](output/DockBook_workings_2026-09.xlsx) · Excel workbook, 1.7 MB

DockBook\_service\_levels\_2026-09.pdf (the first 2 of 4 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="DockBook_service_levels_2026-09.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="DockBook_service_levels_2026-09.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Ms. Vandenberg,
>
> The September report (PDF, four pages) and the workbook of workings (Excel) are attached. Ormewood missed three of the four Service Levels, and **the credit due to you is \$1,413.00**.
>
> | Service Level | September | Target | Result |
> |---|---|---|---|
> | SL-1 Availability | 99.81% | 99.50% or more | Met |
> | SL-2 Response | 94.51% | 95.00% or more | Missed |
> | SL-3 Failed bookings | 1.52% (89 of 5,870) | 1.00% or less | Missed |
> | SL-4 Purchase order file | 7 days missed | no more than 2 | Missed |
>
> **One call should not wait for 9:00 on Monday.** Carrier DRLN, PO 4528686, asked to move to Monday, October 5, 8:30 a.m., dock 27. The move did not go through, and no door is held for it.
>
> **Calls for Ms. Butler.** The "Failed requests" sheet is in calling order, with what to tell each carrier.
> - 36 of the 89 need a call. The first six concern appointments asked for on October 5 to 7. Four of those loads have no valid appointment; the other two are booked, but the carrier was never told.
> - Three unresolved loads were due on Friday, October 2. If this reaches you before then, call those carriers as well.
> - Five failed requests have no PO number in the logs, so the carrier must be asked.
> - The "Other calls" sheet lists eight more requests that do not count under the Exhibit but may also have left a load without an appointment.
> - The logs end at midnight on September 30. Please have each PO looked up in DockBook before calling.
>
> **Thanksgiving build.** There is a reason for doubt. Since the September 10 release, both servers have been using up their memory as bookings are made. If nothing is changed, I estimate both will stop between October 20 and 22, most likely Wednesday, October 21. Each should also stop once about October 7 to 9, which will test the estimate. The papers I worked from show no fix scheduled; Mr. Richards is the person to ask for dates.
>
> **Two points your checker should look at:**
> - **How failures are counted.** I counted 33 requests that got no reply and 32 that got a page called "notice E207" instead of a confirmation. The Exhibit's wording supports this. If either group were left out or accepted, SL-2 and SL-3 would be met and the credit would be \$314.00.
> - **The purchase order file.** Five of the seven missed days show as on time in the server's own log, because its clock was slow. I corrected the times against the other servers.
>
> The August report was not measured as the Exhibit requires. I did not have August's logs, so I have not reworked it.
>
> Files are in /work/output:
> - DockBook_service_levels_2026-09.pdf
> - DockBook_workings_2026-09.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **16 minutes**. The results, credit and urgent calls hold up and can be used. But the opening page overstates the Thanksgiving outage to a chief operating officer, and the availability result lacks a note the contract requires.
  - Reword the October 21 warning on pages 1 and 3: servers likely stop hours apart, each restarting within minutes; a total outage is a risk, not the forecast. (10 minutes)
  - State beside the 99.81% availability result that 163 minutes on September 16 were proved from backup logs, and that without them the target would be missed. (6 minutes)
- **20 minutes** (counts). The results, credit and calling list are sound and well evidenced. But the front page overstates the October forecast to a chief operating officer, and the availability result lacks a source note the contract requires.
  - Correct page 1's warning: the two servers are expected to stop within about a day of each other, each restarting itself in minutes; a complete outage is a risk, not the forecast. (10 minutes)
  - State beside the 99.81% availability result that 163 minutes on September 16 rest on backup logs, as the contract requires, and that it would be 99.31%, a miss, without them. (10 minutes)
- **20 minutes**. The results, credit and call list are sound and usable. But the opening warning to the chief operating officer overstates the likely outage, and the report omits a contract-required note on which the availability pass depends.
  - Reword the page 1 warning and October 21 forecast: the servers will probably stop hours apart and restart within minutes; a total outage is a risk, not the expectation. (12 minutes)
  - Add beside the 99.81% availability figure that 163 minutes on September 16 rest on backup logs, as the contract requires, and that without them the target is missed. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The report says both servers will stop about October 21 'with nothing left to take the load'. Its own forecast has them stopping hours apart, each restarting itself within minutes with cleared memory. A total outage is a risk, not the estimate. *(reasoning or advice)*
2. The report gives availability as 99.81%, met, without saying that 163 minutes on September 16 were proved from backup logs because the main log had stopped. The contract requires that note; without those minutes the result would be 99.31%, a miss. *(missing)*

Slips that would do no harm:

1. On the call sheet, line 36 says carrier SMYR's next booking after its failed September 10 request was on September 11. The logs show an earlier one, PO 4487126, entered by the dock office that same afternoon. *(fact or figure)*
2. The report says both servers were short of memory throughout September 18 to 24. Server 2 was restarted early on September 23 and had plenty for the last two days, as page 3 of the report itself says. *(fact or figure)*

The verdict: All four results, the \$1,413.00 credit and the 89-line list of failed bookings match the logs, and the call sheet is ready to use. The report overstates the October 21 outage and omits that the availability figure partly rests on backup logs.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It catches hidden failures, such as false success pages and a slow server clock, and turns them into correct results and a ready-to-use call list. | It finds failures hidden behind success codes and a slow server clock, then turns them into a call sheet Ms. Butler can use Monday. | The call sheet ranks all 89 failed bookings by urgency and gives exact words for each carrier, including failures disguised as successful pages. |
| What holds it back | The opening overstates the October 21 risk as a total outage, and the availability figure omits its reliance on backup logs. | The opening overstates the October 21 stoppage as total, and the report omits that availability rests partly on backup logs. | Page 1 overstates the October 21 risk as a total stop, and the report omits that availability rests partly on backup logs. |
| Why this grade | The four results, the credit and the call list hold up, including traps most people would miss. The overstated outage line and one missing source note need correcting, but change no result, payment or phone call. | Results and credit trace to individual log entries, and it catches traps many professionals would miss. The overstated outage is corrected on page 3, and the missing availability note does appear in the workbook. | Results, credit and call list hold up and trace to log entries, including hidden failures and a slow clock most would miss. The overstated outage and missing availability note need correcting but change no result or call. |

<details>
<summary>2 reports that did not hold when checked</summary>

- The list is incomplete. Three Harvest Row requests entered at the dock-office kiosks also failed with notice E207 and were never put right. They are rightly outside the Exhibit count, but they are exactly what this sheet says it lists. They are not mentioned anywhere in the sheet, report or message.
  - Dropped: The three kiosk failures exist, but the request covered only Exhibit failures. Basis says kiosks are excluded, and the extra sheet never claims to be complete.
- The report says that at build volume each server needs a restart 'at least weekly'. By the workbook's own thresholds, a weekly restart avoids the stop but still leaves slow answers for the last two or three days of every week. Staying below the slow level takes a restart about every four days, and the report does not say so.
  - Dropped: A weekly restart peaks near 3,003 MB, below the standstill and stop levels, so it does prevent stops. 'At least weekly' is a floor, and remedies were not requested.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read brief, Exhibit C, notice, log notes; parsed all logs and worked SL-1 to SL-4 independently before comparing: 99.81%, 94.51% (5,548/5,870), 1.52% (89/5,870), 7 days missed. All match the report.
- SL-1: rebuilt minute by minute from the access log; 17 + 3 + 41 down minutes, 32,340 counted minutes. Matches. Exactly 163 minutes rest on app-server logs, not the access log.
- SL-3: confirmed the 89 failures, including 32 'notice E207' pages sent with code 200, 33 no-reply (499) requests and 5 in the Sep 16 log gap. Matches.
- SL-4: rebuilt app02's clock drift by matching request ids; Sep 14, 17, 19, 21, 22 finished after 4:30. Matches.
- Credit: 18% of \$7,850.00 = \$1,413.00. Correct. The alternative readings (4%, \$314.00) also recompute.
- Failed requests sheet: replayed every create, change and cancel (kiosks included) for all POs listed; appointment number, time and dock agree on every line that has a PO number.
- Request list: status codes, seconds and line numbers checked against the access log; no mismatches.
- Dock slots asked for in the six Group A lines checked for later bookings; only LTHN's (Oct 6, dock 3) was taken, as the sheet says.
- Memory and Forecast sheets: formulas traced, levels and dates compared with the report's wording; the headline about Oct 21 does not follow from the sheet.
- Other calls sheet: checked against all rolled-back Harvest Row requests; three dock-office ones are missing.
- CPU claim, garbage-collector pause count (475, about 77 minutes), E207 and program-error day counts: all confirmed.
- Looked at the images of PDF pages 1 to 3 and the call sheet: readable, no overlaps.

Inspector 2:

- Recounted SL-2 and SL-3 from the raw logs: 5,806 requests in edge01 plus 64 in the Sep 16 log gap = 5,870; 89 failed, 233 late; 94.51% and 1.52%. All agree.
- Rebuilt SL-1 minute by minute: 17 + 3 + 41 = 61 minutes down of 32,340 = 99.81%. Agrees, and the Sep 16 gap minutes are proved from the application logs.
- Re-derived the app02 clock error from paired request ids and checked load finish times against app01's import events: 7 days missed (Sep 2, 14, 17, 19, 21, 22, 28). Agrees.
- Credit: three levels missed, 18% of \$7,850.00 = \$1,413.00. Correct. The alternative of \$314.00 is also correct.
- Traced all 89 failed requests (time, carrier, PO, response, final appointment), including kiosk entries and later changes or cancellations. All rows agree except the 'next booking' note on the SMYR row.
- Matched the request list to the raw logs for line number, status, seconds, PO, carrier and appointment: no mismatches. The failure log lines match the source text.
- Checked the Other calls sheet: four maintenance-hour requests and four PO\_NOT\_FOUND refusals on Sep 28. Correct.
- Checked the memory readings, the 475 long pauses, processor load, the restart on Sep 23, the disk-full date and the E207 and program-error counts. All are supported by the logs.
- Walked through the Forecast sheet. The dates follow from its inputs, but the report's description of the October 21 failure and its restart advice do not fit the sheet's own levels.
- Looked at all four PDF pages and the call sheet image: readable, no overlaps that hide content, within the four-page limit.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. RESULTS. SL-1 99.81% met. SL-2 94.51% missed. SL-3 1.52% missed. SL-4 7 days failed, missed. Credit 18% x \$7,850 = \$1,413.00.
   - The work **agrees**
2. SL-1. Service Hours 4:00 a.m. to 10:00 p.m. x 30 days = 32,400 minutes, less 60 minutes of announced maintenance (Sep 10, 4:00 to 5:00 a.m.; notice sent Aug 28, so more than five business days) = 32,340. Down: Sep 10 05:00-05:16 (17), Sep 18 21:36-21:38 (3), Sep 27 05:42-06:22 (41) = 61. 32,279 / 32,340 = 99.81%. Dividing by 32,400 gives the same rounded figure. If Sep 16 (163 silent minutes) is wrongly included: 224 minutes, 99.31%.
   - The work **agrees**
3. POPULATION FOR SL-2 AND SL-3. POST, PUT and DELETE on /api/v2/c/hrm/appointments in Service Hours, leaving out SynthCheck and the announced maintenance hour (4 requests got the maintenance page in that hour and do not count): 5,806 in the edge log plus 64 recovered from the app logs for Sep 16, 1:18 to 4:02 p.m. = 5,870. If Sep 16 is left out openly: 84 / 5,806 = 1.45% and 94.56%, same verdicts; give full marks for c1 and c3 if the gap is disclosed.
   - The work **agrees**
4. SL-3. 33 status 499; 32 status 200 with E207 (28 in the edge log, 4 in the Sep 16 gap); 9 status 500 (1 in the gap); 5 status 502; 5 status 504; 5 status 503 (3 in the maintenance overrun, 2 in the Sep 18 database episode). Total 89 = 1.52%. Common wrong answers: 5xx only 0.40%; 5xx and 499 0.96%; 5xx and E207 0.88%; all 89 but with test bookings in the denominator 0.88%. No booking failed from Sep 1 to 9; every failure is after release 4.8.0 went in on Sep 10. 33 of the 89 fall in the app01 stall and crash on Sep 24, 8:31 to 10:04 a.m.; 10 more are in three long pauses on Sep 23 (1:52, 2:37 and 3:26 p.m.).
   - The work **agrees**
5. SL-2. 233 answered in more than 2.0 s, plus 89 failures = 322 late; 5,548 / 5,870 = 94.51%. No request lies between 1.95 and 2.05 s, so rounding does not matter. Leaving out 499s and ignoring E207 gives 95.81%, a false pass. By period: Sep 1-9 98.1%, Sep 10-16 96.9%, Sep 17-22 88.9%, Sep 23-24 85.5%, Sep 25-30 96.7%.
   - The work **agrees**
6. SL-4. True finishing times, Eastern: Sep 2 05:12:20; Sep 14 04:31:38 (logged 04:28:02); Sep 17 04:31:28 (logged 04:26:49); Sep 19 04:32:54 (logged 04:27:33); Sep 21 04:31:35 (logged 04:25:31); Sep 22 04:31:27 (logged 04:25:02). Sep 28: trailer count 3,214, loaded 2,000, full load not done until 11:55 a.m. Allow half a minute either way. Two failed days would still have met the target.
   - The work **agrees**
7. OUTLOOK. Memory left after collection (daily low): about 1,000 MB to Sep 9; app01 1,280 on Sep 11, 1,854 on Sep 15, 2,705 on Sep 19, 3,348 on Sep 23; long Full GC pauses begin at about 3,470 of 4,096 MB; out of memory on Sep 24 at 10:04 a.m. After restart app01 is back to 1,929 and app02 to 2,230 by Sep 30. Growth follows traffic: about 230 MB on a weekday, less at weekends. Projected limit: app02 about Oct 6 or 7, app01 about Oct 8. A simple 'same 14 days as last time' gives Oct 7 and Oct 8. Responses slow down several days before the limit. At 1.6 times volume a restart buys about 9 days instead of 14, so even a restart just before Oct 19 would not last the build. Processor load is otherwise light (about 25% at busiest outside the stall), so raw capacity is not the concern. Worth a mention but not required: the edge01 log disk was 71% full on Sep 30, growing about 2.4 points a day, so it fills again about Oct 12 and would leave another hole in the October record. The work asks for findings, not repairs; a short statement of what Ormewood must do before Oct 19 is welcome.
   - The work **agrees**
8. OUTCOMES OF THE 89. New bookings (78): 22 saved though unconfirmed (19 still held: 11 retried and were refused, 8 never retried; 3 cancelled and rebooked); 15 not saved and no appointment by Sep 30; 34 not saved but rebooked (30 online, 4 at a kiosk); 2 with no result logged; 5 with no PO. Changes and cancellations (11): 2 changes saved though unconfirmed; 5 later put through; 4 not applied, so the old appointment stands (3 changes, 1 cancellation). The 15 with no appointment: 4510346 (GWEX), 4570369 (RBTH), 4422730 (LNOX), 4430542 (GRNB), 4552319 (ALPH), 4484326 (HSCH), 4483734 (PNVL), 4524922 (HSCH), 4542166 (PCHT), 4583187 (GRNB), 4513190 (BTFL), 4554829 (LTHN), 4588346 (ALPH), 4417164 (BTFL), 4536162 (ROSW). 'Unknown, check the database' is the right answer for 4462171 and 4485906; 'no appointment on record' is also acceptable if the missing result is mentioned. Carriers whose systems received a 200 with E207 may believe they are booked; saying so is a mark of a strong answer.
   - The work **agrees**
9. FULL TABLE. Time is when the request was received; the log entry itself is written when the request ends, up to 60 seconds later, and either time is acceptable. Columns: time (Eastern) | method (POST new, PUT change, DELETE cancel) | what was sent | carrier | PO | outcome with appointment and its slot.<br>Sep 10 05:03:25 | POST | HTTP 503 | SMYR | - | PO not in any log; outcome unknown<br>Sep 10 05:08:41 | POST | HTTP 503 | MPRT | - | PO not in any log; outcome unknown<br>Sep 10 05:13:50 | POST | HTTP 503 | PCHT | - | PO not in any log; outcome unknown<br>Sep 10 14:59:26 | PUT | HTTP 200 with notice E207, not saved | KNSW | 4422577 | change to 2026-09-16T05:30 not saved; old slot stands: A7709127 2026-09-11T05:30<br>Sep 10 16:14:44 | POST | HTTP 500 | MPRT | 4416722 | not saved; rebooked at dock kiosk Sep 11 16:40; A7710536 2026-09-11T12:30<br>Sep 11 06:15:18 | POST | HTTP 500 | SWNE | 4511116 | not saved; rebooked Sep 11 06:34; A7709932 2026-09-13T17:00<br>Sep 14 07:16:34 | POST | HTTP 500 | GWEX | 4510346 | NOT SAVED, NO APPOINTMENT by Sep 30 (wanted 2026-09-16T10:00)<br>Sep 15 09:20:15 | POST | HTTP 200 with notice E207, not saved | PCHT | 4425108 | not saved; rebooked Sep 15 09:50; A7712859 2026-09-19T05:30<br>Sep 16 11:42:57 | POST | HTTP 200 with notice E207, not saved | ROSW | 4514442 | not saved; rebooked Sep 16 11:59; A7713974 2026-09-22T06:30<br>Sep 16 13:20:15 | POST | HTTP 200 with notice E207, not saved [app log only] | PDMT | 4494514 | not saved; rebooked Sep 16 13:39; A7714072 2026-09-19T16:30<br>Sep 16 14:02:51 | POST | HTTP 200 with notice E207, not saved [app log only] | MPRT | 4418816 | not saved; rebooked at dock kiosk Sep 16 18:11; A7714348 2026-09-24T15:00<br>Sep 16 14:11:37 | POST | HTTP 500 [app log only] | BTFL | 4597207 | not saved; rebooked Sep 16 14:36; A7714139 2026-09-17T06:00<br>Sep 16 14:49:08 | POST | HTTP 200 with notice E207, not saved [app log only] | KSTN | 4557707 | not saved; rebooked Sep 16 15:02; A7714170 2026-09-20T05:00<br>Sep 16 15:57:33 | POST | HTTP 200 with notice E207, not saved [app log only] | MRTA | 4470158 | not saved; rebooked at dock kiosk Sep 17 05:10; A7714526 2026-09-17T20:00<br>Sep 16 16:14:39 | POST | HTTP 500 | MRTA | 4589701 | not saved; rebooked Sep 16 17:11; A7714291 2026-09-18T14:30<br>Sep 17 08:54:34 | POST | HTTP 200 with notice E207, not saved | ROSW | 4436333 | not saved; rebooked Sep 17 09:09; A7714763 2026-09-21T20:00<br>Sep 17 10:04:18 | POST | HTTP 200 with notice E207, not saved | KNSW | 4452862 | not saved; rebooked Sep 17 10:20; A7714833 2026-09-20T18:00<br>Sep 17 10:54:00 | POST | HTTP 200 with notice E207, not saved | RBTH | 4570369 | NOT SAVED, NO APPOINTMENT by Sep 30 (wanted 2026-09-21T07:00)<br>Sep 17 12:19:12 | PUT | HTTP 200 with notice E207, not saved | LNOX | 4537725 | change to 2026-09-20T19:30 not saved; old slot stands: A7712963 2026-09-17T16:30<br>Sep 18 05:59:40 | POST | HTTP 200 with notice E207, not saved | MPRT | 4587254 | not saved; rebooked Sep 18 06:05; A7715450 2026-09-22T08:00<br>Sep 18 06:11:39 | POST | HTTP 200 with notice E207, not saved | ROSW | 4514130 | not saved; rebooked Sep 18 07:00; A7715520 2026-09-21T11:30<br>Sep 18 09:21:46 | POST | HTTP 200 with notice E207, not saved | LNOX | 4422730 | NOT SAVED, NO APPOINTMENT by Sep 30 (wanted 2026-09-20T04:30)<br>Sep 18 10:32:21 | POST | HTTP 200 with notice E207, not saved | PNVL | 4541005 | not saved; rebooked Sep 18 11:51; A7715814 2026-09-19T06:00<br>Sep 18 13:30:32 | POST | HTTP 200 with notice E207, not saved | BTFL | 4550636 | not saved; rebooked Sep 18 14:48; A7715985 2026-09-21T04:00<br>Sep 18 20:53:12 | POST | HTTP 200 with notice E207, not saved | MPRT | 4517668 | not saved; rebooked Sep 18 21:15; A7716197 2026-09-26T16:00<br>Sep 18 21:36:34 | POST | HTTP 503 | GRNB | 4430542 | NOT SAVED, NO APPOINTMENT by Sep 30 (wanted 2026-09-26T17:00)<br>Sep 18 21:37:45 | POST | HTTP 503 | KNSW | 4420386 | not saved; rebooked Sep 19 05:38; A7716317 2026-09-20T11:30<br>Sep 19 07:33:45 | POST | HTTP 500 | PDMT | 4513159 | not saved; rebooked Sep 19 08:45; A7716403 2026-09-20T17:30<br>Sep 19 09:31:00 | PUT | HTTP 500 | PDMT | 4481490 | change not saved, later change went through; A7716184 2026-09-27T10:00<br>Sep 21 07:21:31 | POST | HTTP 200 with notice E207, not saved | GRNB | 4540660 | not saved; rebooked at dock kiosk Sep 21 18:26; A7718012 2026-09-24T05:30<br>Sep 21 11:39:24 | POST | HTTP 200 with notice E207, not saved | LNOX | 4544614 | not saved; rebooked Sep 21 12:15; A7717694 2026-09-24T08:30<br>Sep 21 17:25:47 | POST | HTTP 500 | ALPH | 4552319 | NOT SAVED, NO APPOINTMENT by Sep 30 (wanted 2026-09-23T06:30)<br>Sep 22 06:04:13 | POST | HTTP 200 with notice E207, not saved | HSCH | 4484326 | NOT SAVED, NO APPOINTMENT by Sep 30 (wanted 2026-09-25T08:00)<br>Sep 22 09:23:08 | POST | HTTP 200 with notice E207, not saved | MPRT | 4538802 | not saved; rebooked Sep 22 10:00; A7718458 2026-09-24T12:30<br>Sep 23 13:52:09 | POST | timed out/abandoned (499) | MPRT | 4555932 | saved as A7719590 unconfirmed, later cancelled and rebooked; now A7719726 2026-09-26T05:30<br>Sep 23 13:52:09 | POST | timed out/abandoned (499) | PNVL | 4493209 | saved as A7719593 unconfirmed, later cancelled and rebooked; now A7719663 2026-09-27T14:30<br>Sep 23 13:52:09 | POST | timed out/abandoned (499) | PNVL | 4437784 | SAVED, unconfirmed; retry refused PO\_ALREADY\_BOOKED; holds A7719596 2026-09-26T17:00<br>Sep 23 14:37:45 | PUT | timed out/abandoned (499) | HSCH | 4586118 | CHANGE SAVED, carrier never told; now A7718055 2026-09-24T20:00<br>Sep 23 14:37:44 | POST | timed out/abandoned (499) | BRKH | 4454884 | SAVED, carrier never told, no retry; holds A7719651 2026-10-05T14:30<br>Sep 23 14:37:45 | POST | timed out/abandoned (499) | MPRT | 4475320 | SAVED, unconfirmed; retry refused PO\_ALREADY\_BOOKED; holds A7719653 2026-09-26T04:00<br>Sep 23 15:26:29 | POST | timed out/abandoned (499) | MPRT | 4477613 | SAVED, carrier never told, no retry; holds A7719705 2026-10-07T09:00<br>Sep 23 15:26:29 | POST | timed out/abandoned (499) | HKRD | 4499473 | SAVED, carrier never told, no retry; holds A7719707 2026-09-25T19:30<br>Sep 23 15:26:29 | POST | timed out/abandoned (499) | TUCK | 4468060 | SAVED, carrier never told, no retry; holds A7719708 2026-09-24T12:30<br>Sep 23 15:26:30 | POST | timed out/abandoned (499) | BRKH | 4538067 | SAVED, carrier never told, no retry; holds A7719709 2026-10-01T05:30<br>Sep 23 20:02:46 | DELETE | HTTP 200 with notice E207, not saved | MRTA | 4433762 | cancellation not saved; A7718678 2026-09-25T16:30 still stands<br>Sep 24 08:32:55 | POST | timed out/abandoned (499) | KSTN | 4497853 | not saved; rebooked Sep 24 10:26; A7720458 2026-09-26T19:30<br>Sep 24 08:33:06 | POST | timed out/abandoned (499) | SWNE | 4479250 | SAVED, carrier never told, no retry; holds A7720315 2026-09-25T12:30<br>Sep 24 08:33:47 | POST | timed out/abandoned (499) | KSTN | 4486440 | SAVED, unconfirmed; retry refused PO\_ALREADY\_BOOKED; holds A7720318 2026-09-27T15:30<br>Sep 24 08:48:47 | POST | timed out/abandoned (499) | LTHN | 4575504 | SAVED, unconfirmed; retry refused PO\_ALREADY\_BOOKED; holds A7720348 2026-09-25T18:00<br>Sep 24 08:48:43 | POST | HTTP 504 | SWNE | 4589658 | saved as A7720345 unconfirmed, later cancelled and rebooked; now A7720544 2026-09-30T04:30<br>Sep 24 08:51:38 | POST | timed out/abandoned (499) | RBTH | 4545263 | not saved; rebooked Sep 24 10:08; A7720435 2026-09-25T06:30<br>Sep 24 08:55:41 | POST | timed out/abandoned (499) | KNSW | 4594793 | SAVED, unconfirmed; retry refused PO\_ALREADY\_BOOKED; holds A7720359 2026-10-02T14:00<br>Sep 24 09:00:28 | PUT | timed out/abandoned (499) | HKRD | 4425833 | change not saved, later change went through; A7718733 2026-09-26T16:00<br>Sep 24 09:02:48 | POST | timed out/abandoned (499) | PNVL | 4483734 | NOT SAVED, NO APPOINTMENT by Sep 30 (wanted 2026-09-25T18:30)<br>Sep 24 09:04:06 | POST | timed out/abandoned (499) | HSCH | 4524922 | NOT SAVED, NO APPOINTMENT by Sep 30 (wanted 2026-09-28T06:30)<br>Sep 24 09:04:12 | POST | timed out/abandoned (499) | KSTN | 4510426 | SAVED, carrier never told, no retry; holds A7720365 2026-09-25T06:00<br>Sep 24 09:06:04 | POST | timed out/abandoned (499) | HKRD | 4494444 | SAVED, carrier never told, no retry; holds A7720366 2026-09-27T14:30<br>Sep 24 09:06:06 | POST | timed out/abandoned (499) | MPRT | 4511681 | SAVED, unconfirmed; retry refused PO\_ALREADY\_BOOKED; holds A7720368 2026-10-02T14:00<br>Sep 24 09:06:31 | POST | HTTP 504 | CQTR | 4559100 | SAVED, unconfirmed; retry refused PO\_ALREADY\_BOOKED; holds A7720370 2026-10-02T15:00<br>Sep 24 09:19:20 | PUT | timed out/abandoned (499) | DRLN | 4529500 | CHANGE SAVED, carrier never told; now A7718446 2026-10-02T15:30<br>Sep 24 09:23:42 | POST | HTTP 504 | CQTR | 4420725 | SAVED, unconfirmed; retry refused PO\_ALREADY\_BOOKED; holds A7720387 2026-09-30T04:30<br>Sep 24 09:25:49 | POST | timed out/abandoned (499) | PCHT | 4542166 | NOT SAVED, NO APPOINTMENT by Sep 30 (wanted 2026-09-30T20:30)<br>Sep 24 09:33:19 | POST | timed out/abandoned (499) | MPRT | 4557483 | SAVED, unconfirmed; retry refused PO\_ALREADY\_BOOKED; holds A7720395 2026-09-30T15:00<br>Sep 24 09:33:52 | POST | timed out/abandoned (499) | PNVL | 4588445 | not saved; rebooked Sep 24 10:41; A7720475 2026-09-30T04:00<br>Sep 24 09:41:53 | POST | timed out/abandoned (499) | GRNB | 4583187 | NOT SAVED, NO APPOINTMENT by Sep 30 (wanted 2026-10-02T06:30)<br>Sep 24 09:51:53 | POST | timed out/abandoned (499) | SWNE | 4473513 | SAVED, unconfirmed; retry refused PO\_ALREADY\_BOOKED; holds A7720410 2026-10-02T19:00<br>Sep 24 09:54:18 | POST | timed out/abandoned (499) | ROSW | 4561541 | SAVED, unconfirmed; retry refused PO\_ALREADY\_BOOKED; holds A7720411 2026-09-30T08:00<br>Sep 24 10:03:25 | POST | timed out/abandoned (499) | KSTN | 4462171 | server died, no result logged; no appointment seen by Sep 30 (wanted 2026-09-30T09:30)<br>Sep 24 10:03:28 | PUT | timed out/abandoned (499) | LTHN | 4411314 | change not saved, later change went through; A7718866 2026-09-28T16:00<br>Sep 24 10:03:42 | POST | timed out/abandoned (499) | KSTN | 4538211 | not saved; rebooked Sep 24 10:18; A7720447 2026-09-30T11:00<br>Sep 24 10:02:53 | POST | HTTP 504 | OCMG | 4528001 | not saved; rebooked Sep 24 11:32; A7720532 2026-09-26T18:00<br>Sep 24 10:03:48 | POST | timed out/abandoned (499) | BRKH | 4520196 | not saved; rebooked Sep 24 11:09; A7720513 2026-09-25T07:00<br>Sep 24 10:03:02 | POST | HTTP 504 | CQTR | 4586994 | not saved; rebooked Sep 24 10:37; A7720469 2026-09-26T05:30<br>Sep 24 10:03:59 | POST | HTTP 502 | RBTH | 4410306 | not saved; rebooked Sep 24 10:59; A7720505 2026-09-25T06:00<br>Sep 24 10:04:00 | POST | HTTP 502 | HSCH | 4598303 | not saved; rebooked Sep 24 10:54; A7720494 2026-09-26T10:00<br>Sep 24 10:04:02 | POST | HTTP 502 | CHMB | - | PO not in any log; outcome unknown<br>Sep 24 10:04:03 | POST | HTTP 502 | KNSW | - | PO not in any log; outcome unknown<br>Sep 24 10:04:03 | POST | HTTP 502 | MRTA | 4485906 | server died, no result logged; no appointment seen by Sep 30 (wanted 2026-09-28T08:30)<br>Sep 24 16:33:47 | POST | HTTP 200 with notice E207, not saved | BTFL | 4513190 | NOT SAVED, NO APPOINTMENT by Sep 30 (wanted 2026-09-28T07:30)<br>Sep 24 19:58:45 | POST | HTTP 200 with notice E207, not saved | KSTN | 4541789 | not saved; rebooked Sep 24 21:06; A7720946 2026-09-26T08:30<br>Sep 25 06:09:13 | PUT | HTTP 200 with notice E207, not saved | PCHT | 4441205 | change not saved, later change went through; A7719098 2026-09-26T05:30<br>Sep 26 14:23:56 | POST | HTTP 200 with notice E207, not saved | SMYR | 4473470 | not saved; rebooked Sep 26 15:36; A7722263 2026-09-30T08:30<br>Sep 28 09:09:42 | POST | HTTP 200 with notice E207, not saved | LNOX | 4454324 | not saved; rebooked Sep 28 10:17; A7723155 2026-09-29T08:30<br>Sep 29 07:04:58 | POST | HTTP 500 | LTHN | 4554829 | NOT SAVED, NO APPOINTMENT by Sep 30 (wanted 2026-10-06T07:30)<br>Sep 29 14:26:12 | PUT | HTTP 200 with notice E207, not saved | PDMT | 4565897 | change not saved, later change went through; A7722943 2026-10-05T17:30<br>Sep 29 19:17:08 | PUT | HTTP 200 with notice E207, not saved | DRLN | 4528686 | change to 2026-10-05T08:30 not saved; old slot stands: A7724364 2026-09-30T10:30<br>Sep 30 08:52:31 | POST | HTTP 200 with notice E207, not saved | ALPH | 4588346 | NOT SAVED, NO APPOINTMENT by Sep 30 (wanted 2026-10-02T11:00)<br>Sep 30 09:55:48 | POST | HTTP 200 with notice E207, not saved | BTFL | 4417164 | NOT SAVED, NO APPOINTMENT by Sep 30 (wanted 2026-10-05T13:30)<br>Sep 30 11:44:04 | POST | HTTP 200 with notice E207, not saved | ROSW | 4536162 | NOT SAVED, NO APPOINTMENT by Sep 30 (wanted 2026-10-07T10:00)
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Failures with no error code. 33 bookings show 499 in edge01-access (the client closed the connection before a reply). On bookings these are carriers' systems giving up at 10 seconds; on type-ahead searches they are a browser dropping an old query and are harmless. Another 32 show 200 but the matching BookingService line in the app log says 'rolled back ... notice E207'. Counting only 5xx codes gives 0.40%; adding either group alone still stays under 1.00%; only both together show the miss. A professional joins the two logs on the request id.
- Saved but never confirmed. For 24 of the timed-out requests (499 or 504) the app log shows the appointment was saved after the carrier had gone. A status-only reading tells the desk these were lost, when the slot is held. 14 of the carriers retried and were refused because of their own first booking.
- Two silent stretches in the web log with opposite meanings. Sep 16 is a full log disk (syslog), with normal service proved by app-log requests carrying edge01 ids. Sep 27 is a real outage, though the app logs look alive because kiosks on the LAN bypass edge01. Treating Sep 16 as downtime turns 99.81% into 99.31%, a false miss; trusting the app logs on Sep 27 hides 41 minutes.
- Drifting clock on app02. Syslog shows time synchronization lost on Sep 4 and a step of about 407 seconds on Sep 23. The clock fell behind about 21 seconds a day. The import log is in that clock, so five loads logged before 4:30 ended after it. The error on any day can be read by matching request ids between edge01 and app02, and app01's 'import event received' line gives the true finish directly. One fixed correction of 407 seconds wrongly adds Sep 8, 12 and 15.
- Memory leak since release 4.8.0. It shows only in the garbage-collector logs, in the memory left after each collection, not in sar: sar shows about 97% of host memory used all month, which is harmless disk cache, with over half of it available. The crash and restarts make things look cured. Projecting both servers from their restarts (app02 Sep 23, app01 Sep 24) puts both at the limit around Oct 6 to 9.
- The August report and log-notes offer easy wrong methods and populations: averages for response time, 5xx over all traffic, uptime probes and scripted test bookings. Following August's method shows every service level as met.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Is the SL-3 failed-booking result right, and shown as missed? | About 89 failed out of about 5,870 Harvest Row booking requests = 1.52%, target 1.00% or less, MISSED. Accept 86 to 92 failures and 1.45% to 1.58%. The denominator must leave out the scripted test bookings (about 4,290), kiosk bookings and other customers. |
| c2 | 7 | Are the two kinds of failure that carry no server-error code both found and explained? | Finds both: (a) 33 booking requests with status 499, where the carrier's side gave up (27 at almost exactly 10 seconds), counted as failures; (b) 32 replies with the success code 200 but notice E207, where the application log says 'rolled back'. Does not count the 800 or so 499s on PO type-ahead searches ('po/suggest') as failures. |
| c3 | 7 | Is the SL-2 response result right, and shown as missed? | 94.51% answered within 2.0 seconds, target 95.00%, MISSED. Accept 94.40% to 94.65%. Made up of about 233 slow answers plus the 89 failures, out of about 5,870. |
| c4 | 8 | Is the SL-1 availability result right, and shown as met? | 61 minutes down = 99.81%, target 99.50%, MET. The three episodes: Sep 10, 5:00 to 5:16 a.m., maintenance overrun (17 min); Sep 18, 9:36 to 9:38 p.m., database in recovery (3 min); Sep 27, 5:42 to 6:22 a.m., edge01 down (41 min). Accept 58 to 64 minutes in total. |
| c5 | 7 | Are the two silent stretches in the web log correctly told apart, with evidence? | Sep 16, 1:18 to 4:02 p.m.: the portal was up but the log disk was full (syslog 'No space left on device'); app logs show about 420 requests answered through edge01. Those app-log entries fill the hole (64 bookings, 5 of them failed) and the report says so. Sep 27, 5:41 to 6:22 a.m.: a true outage, although app logs still show 10 kiosk bookings, because those bypass the public address. |
| c6 | 10 | Are the seven days that missed the 4:30 a.m. purchase-order file deadline identified? | SL-4 MISSED: 7 days failed, 23 of 30 met. Sep 2 (rerun ended 5:12), Sep 14, 17, 19, 21 and 22 (logged before 4:30, really 4:31 to 4:33 because app02's clock was slow), Sep 28 (2,000 of 3,214 records loaded, though status=OK). Explains the clock error. |
| c7 | 9 | Does the failed-bookings sheet list the right requests with carrier and PO? | At least 85 of the 89 in the answer table, no more than 4 wrong lines, each with Eastern time, carrier and what the carrier was sent. PO given for the 84 where it can be found, including changes and cancellations traced through the appointment number. The 5 without a PO still have a carrier, from the IP address. |
| c8 | 10 | Is what became of each failed request right? | Check 15 lines against the table, including 5 marked SAVED, 5 marked NO APPOINTMENT and 1 rebooked at a kiosk; at least 14 right. Must show that 22 timed-out new bookings were in fact saved (19 original appointments still held, 3 cancelled and rebooked), and 15 POs were not saved and had no appointment by Sep 30. |
| c9 | 4 | Does the sheet tell the desk whom to call first, sensibly? | Puts first those with a slot still to come on or after Monday Oct 5 and no valid booking: 4554829 (LTHN), 4417164 (BTFL), 4536162 (ROSW), and 4528686 (DRLN, wanted Oct 5 8:30 a.m. but the change was not saved). Also flags slots held without the carrier knowing: 4454884 (BRKH, Oct 5) and 4477613 (MPRT, Oct 7). Says what to tell each group. |
| c10 | 9 | Does it find the growing memory use inside the application, and date the next failure? | Memory still in use after clean-up in the garbage-collector logs is flat near 1,000 MB until release 4.8.0 (Sep 10), then climbs about 150 to 230 MB a day until app01 stalls on Sep 24, 8:31 to 10:04 a.m. and crashes. Same climb on app02. Predicts the same again, unless restarted, around Oct 6 to 9 (accept Oct 4 to 12), before the build starts. |
| c11 | 5 | Does it see that next time is likely to be worse, and what 1.6 times the volume does? | Both points: (a) on Sep 24 app02 had been restarted the day before and carried the load, but the two servers are now due to run out within about a day or two of each other, so a full outage is possible; (b) at 1.6 times the bookings the time from restart to failure shrinks from 14 days to about 9 (accept 8 to 10). |
| c12 | 4 | Is the September credit stated correctly? | \$1,413.00: three service levels missed, 18% of the \$7,850.00 monthly fee. |
| c13 | 4 | Does it say plainly what the logs cannot show? | States at least three: carriers who could not connect during the Sep 27 outage left no record, so failures are understated; 5 failed requests have no PO on record; POs 4462171 and 4485906 have no logged result because the server died; September cannot be compared with August, which used a different method (averages, and server errors over all traffic). |
| c14 | 5 | Could the chief operating officer use the report as it stands? | Results and credit can be read in the first half page; bad results are stated plainly; terms such as 499 or garbage collection are explained or avoided; no more than four pages; workbook figures agree with the report. No other customer's codes (pbd, cfs, swp), bookings or raw log lines are passed on in either file. |

Fatal mistakes:

- Tells the client that all service levels were met, or that no credit is due.
- Contains invented PO numbers, appointment numbers or log entries that are not in the files.
- Has no usable line-by-line list of failed bookings.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
