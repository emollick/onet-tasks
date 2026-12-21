# Prepare the December API service performance report

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Quality Assurance Analysts and Testers](../README.md) › everyday assignment for O\*NET task 14654

> **O\*NET task:** Monitor program performance to ensure efficient and problem-free operations.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Measure a month of API request logs and monitoring data against contracted service levels, explain a slowdown, and send the customer a report with its supporting workbook. |
|:---|:---|
| Employer (invented) | Seven Mountains Motor Freight, Inc., Milroy, PA |
| To hand over | Word service report and Excel workbook |
| Time a person needs from scratch | **11 hours** (three estimates: 11, 11, 12) |
| Left for a person after the AI | **10 minutes**, so 98.5% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 10 minutes, 10 minutes, 10 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Gregory Bailey <gbailey@sevenmtnsfreight.com>  
> **To:** Josiah Papadakis <jpapadakis@sevenmtnsfreight.com>  
> **Date:** Tuesday, January 6, 2026, 11:12 AM  
> **Subject:** FW: December API service report - need by Friday
>
> Josiah, yours please. December exports are in the folder with Noah's notes. Same two files as every month: the Word report, addressed to Adaeze from me, and the Excel workbook behind it. Answer her questions in the report.
>
> Gregory
>
> ---
>
> **From:** Adaeze Friedman, Whitmer & Dale Furniture Co.  
> **To:** Gregory Bailey  
> **Cc:** Glenda Lynch  
> **Date:** Tuesday, January 6, 2026, 10:47 AM  
> **Subject:** December API service report - need by Friday
>
> Gregory,
>
> I need the December service report under Exhibit C by end of day Friday, January 9. I know the contract gives you longer. Our carrier review is Monday and I want it in the packet.
>
> Usual format, with the workbook. It also needs to cover the following:
>
> 1. Rate quotes got slow in the second week of December. When did it start, when was it actually over, how bad was it day by day, and what caused it? What has been done so it doesn't come back?
> 2. Our checkout drops the freight option if your rate call takes more than 3 seconds. How many of our December rate calls ran past 3 seconds or failed outright, and on which days? My finance people will want to size the lost orders, so give me counts, not adjectives.
> 3. Tracking has been creeping up since September. Our Presidents' Day sale runs February 12-16. Will tracking still be inside the service level then, yes or no, and what is that based on?
> 4. The credit we are owed, by service, so I can match it to the January invoice.
>
> Keep it to something my VP can read in five minutes. The detail can live in the workbook.
>
> Thanks,
>
> Adaeze Friedman  
> Director, E-Commerce Operations  
> Whitmer & Dale Furniture Co., Hagerstown, MD

Files that came with it ([all of them as text](inputs-as-text.md)):

- [TSA-2024-0118\_Exhibit\_C.pdf](inputs/TSA-2024-0118_Exhibit_C.pdf) · PDF, 6 KB
- [WDF\_API\_Service\_Report\_2025-11.docx](inputs/WDF_API_Service_Report_2025-11.docx) · Word document, 77 KB
- [change\_incident\_log\_2025-12.xlsx](inputs/change_incident_log_2025-12.xlsx) · Excel workbook, 11 KB
- [export\_notes.txt](inputs/export_notes.txt) · text, 1 KB
- [host\_metrics\_2025-12.csv](inputs/host_metrics_2025-12.csv) · CSV table, 176 KB
- [synthetic\_checks\_2025-12.csv](inputs/synthetic_checks_2025-12.csv) · CSV table, 288 KB
- [wdf\_requests\_2025-12.csv](inputs/wdf_requests_2025-12.csv) · CSV table, 1.9 MB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [WDF\_API\_Service\_Report\_2025-12.docx](output/WDF_API_Service_Report_2025-12.docx) · Word document, 193 KB
- [WDF\_API\_Service\_Workbook\_2025-12.xlsx](output/WDF_API_Service_Workbook_2025-12.xlsx) · Excel workbook, 4.1 MB

WDF\_API\_Service\_Report\_2025-12.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="WDF_API_Service_Report_2025-12.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="WDF_API_Service_Report_2025-12.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Josiah, the December report and its workbook are ready for Gregory to review. The report is three pages, in November's format, and Adaeze's four answers are on page 1.
>
> **What it tells her**
> 1. **Slow quotes:** They started about 2 p.m. on December 10 and were over for good at 9:15 p.m. on December 17. December 12 was the worst day. The cause was a memory fault in our December 9 rating release.
> 2. **Calls over 3 seconds or failed:** 432 of 25,854 rate calls, made up of 263 late and 169 failed. Of those, 379 fell on December 11, 12, 14 and 15.
> 3. **Tracking in February:** Yes, if the January 18 archive gets done. I project about 410 ms with it and 625 ms without it, against a level of 600 ms.
> 4. **Credit:** \$290.00, all on Rate Quote, which missed all three levels. The other services met theirs.
>
> **Gregory should settle these before it goes out**
> - **A new promise:** The report says we will send her the measured tracking result by January 23. I added that, so he should confirm it or cut it.
> - **Archive notice:** It must reach her by Friday, January 9 to give five business days. If it is late, the planned three hours would count as Downtime and Tracking would miss its availability level.
> - **First monthly archive:** It is due February 15, in the middle of her sale. I'd move it. The report says only that archiving will run monthly.
> - **Response time alert:** It is due January 16, three days after the next rating release on January 13. I'd finish it first. The report gives the January 16 date but not the release date.
>
> **Where she may push back**
> - **Failed calls:** The 169 includes 30 during announced maintenance, because her checkout would have failed then too. The contract Error Rate leaves them out and uses 139.
> - **Rate Quote trend:** The contract's straight-line trend also puts Rate Quote over its level through March. The report says this comes only from the December fault.
>
> **Left out of the report:** Our 95% memory alert fired at 10:40 a.m. on December 12, about two and a half hours before the outage. The report says only that the alert was set too high to be useful. Gregory should know in case she asks.
>
> The report is dated January 6, so change that if it goes out later. November's workbook wasn't in the folder, so the workbook layout is mine. It lists every request on their key, without server names or ticket numbers.
>
> Files are in output/:
> - WDF_API_Service_Report_2025-12.docx
> - WDF_API_Service_Workbook_2025-12.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 10 minutes | 1 | 2 |
| Without it | 13 minutes | 2 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All four customer questions are answered correctly, and the late and failed call counts match the raw logs. The credit follows the contract. The remaining faults are small wording or chart slips, plus an easily kept follow-up date.
- **Nothing** (the middle answer). All four customer questions are answered correctly, with sound counts, dates and credit. The faults are small wording and labelling slips. The January 23 follow-up is a modest promise the manager accepts by sending the report.
- **5 minutes**. All four customer questions are answered clearly, and the counts, cause and credit are sound and traceable. Only one sentence needs settling first: it promises the customer a dated follow-up that nobody has agreed to.
  - Check with the manager and the tracking team that a measured result can be sent to the customer by January 23, or delete that sentence from the report. (5 minutes)

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **13 minutes**
  - In section 5, delete the sentence promising a measured result by January 23, or keep it only if Gregory and the archive's owner confirm the date first. (3 minutes)
  - In section 4's text and the December 16 and 17 table rows, say quotes passed 800 ms again about 8–10 p.m. and 7–9 p.m., until the December 17 fix. (10 minutes)
- **13 minutes** (counts)
  - Delete the sentence in Section 5 promising a measured result by January 23, or have Gregory confirm the date with the archive's owner before it stays. (3 minutes)
  - Using the workbook's hourly figures, reword the December 16 and 17 table rows and Section 4's "When" paragraph to say evening quotes again passed 800 ms, peaking near 900. (10 minutes)
- **16 minutes**
  - Delete the sentence in section 5 promising a measured tracking result by January 23, or keep it only if Gregory and the archive's owner confirm the date. (4 minutes)
  - Check the hourly figures, then say in the summary, section 4 and the daily table that quotes passed 800 ms again on both evenings, peaking near 900 ms, until the fix. (12 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The report promises the customer, in the manager's name, a measured tracking result by January 23. Nothing in the request or files sets that date or that follow-up. It should have been confirmed first or left out. *(fact or figure)*
2. The report describes December 16 as "Nightly restart holding" and never says quotes slowed past the 800 ms limit again on the evenings of December 16 and 17. The customer asked when it was really over; only the workbook notes mention this. *(missing)*

Slips that would do no harm:

1. The report calls 18 failed rate calls on other days "scattered". Two of them came during the December 21 maintenance overrun, a known outage listed elsewhere in the same report. *(fact or figure)*
2. In the tracking chart, December's 545 ms has the hollow marker used for forecast months. It is a measured result and should have a solid marker like September to November. *(layout or craft)*
3. The workbook says everything unshaded is calculated from its raw data. The hourly server memory and garbage collection figures are typed in, unshaded, and their source data is not included. The numbers themselves are correct. *(wording)*

The verdict: The service results, call counts, tracking forecast and \$290 credit all match the source logs, and all four customer questions are answered clearly. However, it promises a January 23 follow-up nobody approved and leaves out that quotes slowed again on December 16 and 17.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | about the same | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It answers all four customer questions on page one with correct counts by day, and a live workbook traces the main figures to raw data. | All four customer questions are answered on page one with correct counts and the correct \$290 credit, backed by a live-formula workbook. | Every contract figure, call count and the \$290 credit is right, and all four customer questions are answered plainly on the first page. |
| What holds it back | It commits the manager to a January 23 follow-up nobody approved, and leaves the mild evening slowdowns of December 16 and 17 out of the report. | It promises the customer a measured tracking result by January 23 that nobody approved, and omits the evening slowdowns on December 16 and 17. | It promises the customer a tracking result by January 23 that nobody approved, and omits the mild evening slowdowns on December 16 and 17. |
| Why this grade | My recount matched its main request figures, and the credit follows the contract. The tracking answer is a clear yes with its condition stated. The unapproved date is a one-line fix; most professionals would leave more to correct. | I recalculated the service levels and failed-call counts from the raw logs and they match. The contract's tricky exclusions are handled properly in three readable pages. The unapproved promise is one sentence the manager can strike. | My recount of the raw logs matched its service results and call counts. It applies the contract's tricky rules properly and answers in three pages. The unapproved date is a quick fix, and the end date given is right. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All four questions are answered clearly. The counts, service results and credit match the raw records and contract. The wording gaps are small, change no figure or decision, and the covering message tells Gregory about the early alert.
- **Nothing** (the middle answer). The main service results, call counts, trend and credit match the source records, and all four customer questions get direct answers. The wording gaps change no figure or decision, and the cover message already tells Gregory about the alert.
- **Nothing**. All four customer questions are answered, and the key counts, service results and credit match the logs and contract. The wording gaps change no figure or decision, and the cover message already tells Gregory about the early alert.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Rewrite the memory alert sentence in Section 4 to say it fired at 10:40 a.m. on December 12, 2.5 hours before the outage, which was not prevented; update the cover message.
- **10 minutes** (counts). In the report's cause paragraph, replace the alert claim with the logged facts: it fired at 10:40 a.m. on December 12, 2.5 hours before the outage, which was not prevented.
- **10 minutes**. Rewrite the report's sentence on the memory alert to say it fired at 10:40 a.m. on December 12, two and a half hours before the outage, which was not prevented.

### Confirmed mistakes

Mistakes that matter:

1. The report tells the customer the memory alert was set too high to give useful warning. The log shows it fired at 10:40 a.m. on December 12, two and a half hours before the outage. The report should say so, and that the outage was not prevented. *(reasoning or advice)*

Slips that would do no harm:

1. The report describes December 16 as 'Nightly restart holding' and never says quotes slowed past the 800 ms limit again on the evenings of December 16 and 17. The restarts only limited the fault until the fix; just the workbook says this. *(missing)*
2. The report says 277 refused calls were 'left out' without saying of what. They are left out of the 432 late or failed calls but are still counted in the 25,854 total, which could confuse the customer's finance team. *(wording)*

The verdict: The service figures, call counts, tracking forecast and \$290 credit all check out against the logs and contract, and all four questions are answered clearly. The main fault is telling the customer there was no useful warning, when an alert fired 2.5 hours before the outage.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | better | about the same |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It answers all four customer questions on page one with correct figures, backed by a workbook that calculates each figure from the raw logs. | All four customer questions get direct, correct answers on page one, backed by a live-formula workbook that reproduces from the raw logs. | All four customer questions are answered on page one with correct counts, backed by a live-formula workbook that traces every figure to the raw logs. |
| What holds it back | It tells the customer the memory alert was set too high, without saying it fired two and a half hours before the outage. | It tells the customer the memory alert was set too high, without disclosing it fired two and a half hours before the outage. | It tells the customer the memory alert gave no useful warning, when it fired two and a half hours before the December 12 outage. |
| Why this grade | The service results, call counts and credit are right, and the tracking answer is clear and conditional. The softened line about the alert needs one edit, and the cover message already flags it to the manager. | I recalculated the main figures from the raw logs and they match. The contract rules and credit are right, and the February answer is honest. The softened alert wording is a real flaw, but the cover message flags it. | The service results, late-call counts and credit I rechecked are right, and the tracking answer is an honest conditional yes. The alert wording glosses over a missed warning, but the cover note discloses it, so it is a one-line fix. |

<details>
<summary>1 report that did not hold when checked</summary>

- The report answers 'Yes' for tracking on February 12-16 but does not tell the customer that the first monthly archive is due on February 15, inside her sale. It should give the date as a risk or say the run will be moved.
  - Dropped: February 15 is an action due date, not a scheduled window. The message tells Gregory to move it before sending, and announced maintenance is excluded from service levels.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed Availability, 95th percentile (nearest-rank), Error Rate and Measured Requests for all four services from the raw CSVs: all match the report and workbook
- Rebuilt every downtime run from the five-minute checks, including the December 21 overrun and the single failed checks: RATE 95, TRACK 25, PICKUP 40, DOCS 35 minutes, all match
- Recounted rate calls over 3 seconds or failed, by day: 263 late + 169 failed = 432 of 25,854, 379 of them on Dec 11, 12, 14 and 15, 56 near-misses, 277 refused; all match
- Recomputed hourly RATE response time for Dec 9-18: the 2 p.m. Dec 10 start, sustained from 6 p.m., the return at noon Dec 13 and the 614 ms before and after figures all hold
- Recomputed the four-month straight-line trend for all services and the archive projection (625 ms without, about 409 ms with): match
- Checked the credit bands, cap and fees against Exhibit C-6: 5% + 10% + 5% of \$1,450 = \$290.00, correct
- Checked maintenance notice, Sunday window and monthly limit against C-4, and the January 9 notice deadline in the message: correct
- Compared all 40,437 requests and 8,928 checks in the workbook with the inputs: no differences. Read the main formulas and found no errors
- Checked rating server memory after the fix: peak 49%, so 'memory normal since' holds. Tracking on busy days was no slower than on quiet days, as stated
- Looked at all report and workbook page images: no unreadable, clipped or overlapping content
- Compared the cause and corrective-action text with the change, incident and problem log: one statement, about the memory alert, does not fit the record

Inspector 2:

- Recomputed Availability, Response Time (nearest-rank p95), Error Rate and Measured Requests for all four Services from the raw CSVs: all match the report
- Rebuilt Downtime from the five-minute checks, net of Scheduled Maintenance: 95 / 25 / 40 / 35 minutes, all match
- Recounted Rate calls over 3 s or failed: 263 + 169 = 432 of 25,854; daily split, 379 on four days, 56 near misses, 30 in maintenance all match
- Recomputed the credit under C-6: 5% + 10% + 5% of \$1,450 = \$290.00, correct
- Recomputed the four-month straight-line trends and the tracking forecast (625 ms without the archive, 409 ms with it): correct
- Recomputed Rate Quote p95 by hour, December 9 to 18, and compared it with server memory and garbage collection: start and end times hold, but the evenings of December 16 and 17 went over 800 ms again and the report does not say so
- Compared the workbook Requests sheet with the gateway export: every row matches; no formula errors found
- Checked cause, actions and dates against the change, incident and problem log: correct except for how the memory alert is described
- Checked notice periods for both December windows and the January 18 archive against C-4: correct
- Looked at the report pages and most of the workbook pages: readable, charts match the tables

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Service Minutes are 44,400 (44,640 less two announced maintenance periods of 120 minutes, Dec 7 and Dec 21, 02:00-04:00). Downtime from runs of two or more failed checks: RATE 95 min (Dec 12 13:10-13:50 = 40, Dec 15 10:20-10:50 = 30, Dec 21 overrun 04:00-04:25 = 25), TRACK 25, PICKUP 40 (Dec 3 09:40-09:55 plus the overrun), DOCS 35 (Dec 19 14:35-14:45 plus the overrun). Availability: RATE 99.786% (missed), TRACK 99.944%, PICKUP 99.910%, DOCS 99.921% (all met).
   - The work **agrees**
2. Response Time, nearest-rank p95 of 2xx Measured Requests: RATE 1,477 ms against 800 (missed, 85% over), TRACK 545 ms against 600, PICKUP 767 ms against 1,000, DOCS 1,594 ms against 2,500 (all met).
   - The work **agrees**
3. Error Rate, 5xx over Measured Requests: RATE 139/25,542 = 0.544% (missed), TRACK 10/11,617 = 0.086%, PICKUP 1/1,230 = 0.081%, DOCS 2/1,304 = 0.153% (all met).
   - The work **agrees**
4. Slowdown: rating release 25.12.0 went in Dec 9 20:00-20:38 and held accessorial rules in memory without release. Hourly p95 passed 800 ms from the afternoon or evening of Dec 10. Daily p95: Dec 9 614, Dec 10 873, Dec 11 2,933, Dec 12 3,974, Dec 13 1,150, Dec 14 3,150, Dec 15 3,223, Dec 16 724, Dec 17 723, Dec 18 593. Severe slowness ended with the Dec 15 10:48 restart; nightly restarts held it until the fix, 25.12.1, on Dec 17 at 21:00-21:15. Heap rose from about 45% to about 99% before the Dec 12 failure and about 96% before the Dec 15 failure, and has stayed below 50% since the fix.
   - The work **agrees**
5. Rate calls over 3 seconds or failed: 402 outside maintenance = 263 answered but over 3,000 ms + 39 gateway timeouts (504) + 100 other 5xx. Another 30 failed inside announced maintenance (17 on Dec 7, 13 on Dec 21), for 432 in all out of 25,854. By day, all calls: Dec 11 38, Dec 12 185, Dec 14 57, Dec 15 99, Dec 7 18, Dec 21 15, and 0 to 3 on every other day.
   - The work **agrees**
6. Tracking trend: 421, 458, 499, 545 ms (Sep-Dec). The straight line rises 41.3 ms a month: January 584, February 625, March 667. Without action it passes 600 ms in February, so it must be listed as at risk. The archive on Jan 18 (CHG-4471) cut p95 from 538 to 352 ms in staging. So yes for Feb 12-16 if the archive is completed as planned, and no on the trend if it is not.
   - The work **agrees**
7. Credit: RATE 5% availability + 10% Response Time (more than 50% over the level) + 5% Error Rate = 20% of \$1,450.00 = \$290.00, under the 25% cap. TRACK, PICKUP and DOCS \$0. Total \$290.00 on the January invoice.
   - The work **agrees**
8. Corrective action on record: rule store limited and entries expired (done Dec 17), memory alert at 75% (done Dec 18), 48-hour soak test before each rating release (in place), p95 alert over 800 ms for 15 minutes (in progress, due Jan 16).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
