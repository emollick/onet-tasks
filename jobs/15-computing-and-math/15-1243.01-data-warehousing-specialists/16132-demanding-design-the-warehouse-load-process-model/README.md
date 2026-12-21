# Design the warehouse load process model

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Warehousing Specialists](../README.md) › demanding assignment for O\*NET task 16132

> **O\*NET task:** Develop data warehouse process models, including sourcing, loading, transformation, and extraction.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design a replacement process for nightly, daytime and month-end warehouse loads at a compressor rental company, and say which requests cannot be met. |
|:---|:---|
| Employer (invented) | Red Fork Compression Rentals, LLC, Tulsa, OK |
| To hand over | Excel process model workbook, one PDF flow drawing and a two-page Word memo |
| Time a person needs from scratch | **42 hours** (three estimates: 42, 42, 45) |
| Left for a person after the AI | **40 minutes**, so 98.4% of a person's time is saved (three judges: 35 minutes, 40 minutes, 45 minutes) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 27 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Rosa Butler, Controller, Red Fork Compression Rentals, LLC (Tulsa)  
> **To:** Data Warehouse  
> **Date:** Tuesday, May 12, 2026, 11:04 AM  
> **Subject:** New process model for the warehouse loads, need it Friday
>
> Between meetings so this is quick.
>
> Sean left us one long chain that starts after midnight and runs until it runs out. I want it replaced. Before anybody builds anything I need the process model: what we pull from where and how, what starts each step, what waits on what, how each piece loads, what goes out to whom and when, and what happens when something is late or dies halfway. Cover the ordinary night, Sundays, the close night, the daytime pieces and the monthly credit, invoice and bank certificate cycle. Same server, same sources, no new money this year.
>
> Everybody's asks are in the forwarded email. They won't all fit. You decide what gives. Tell me who isn't getting what they asked for, what they get instead and why, so I can have that talk with them.
>
> Evelyn has had to fix 64 credits after billing this year. The telemetry people tell me to reload 7 days instead of 3 and that goes away. I'm inclined to just do it. Tell me how many of the 64 that would have stopped, and how many your process would have stopped.
>
> I also want to see it on real nights. Use the logs and walk it through the night into Wednesday, April 15 and the close night into Friday, May 1, with start and finish times. Then tell me how many mornings since January 2 Eric's board and Peggy's cube would have been on time, against how many were.
>
> Send me:
>
> 1. An Excel workbook with the process model, step by step, the two nights, and the counts behind your numbers. Oscar will build from it, so he shouldn't have to come ask you things.
> 2. A PDF drawing of the whole flow that I can put on the wall and walk people through.
> 3. A Word memo to me, two pages at most, with what you recommend and the decisions I need to make.
>
> No code and no table layouts, that comes after. I'm taking the memo to Peggy on Friday afternoon.
>
> Rosa

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Exhibit\_C\_availability\_and\_run\_data.pdf](inputs/Exhibit_C_availability_and_run_data.pdf) · PDF, 6 KB
- [FW\_what\_everybody\_needs.eml](inputs/FW_what_everybody_needs.eml) · email, 4 KB
- [ServiceTrail\_API\_reference\_extract.pdf](inputs/ServiceTrail_API_reference_extract.pdf) · PDF, 4 KB
- [credit\_corrections\_2026.xlsx](inputs/credit_corrections_2026.xlsx) · Excel workbook, 11 KB
- [erp\_nightly\_ops\_log.csv](inputs/erp_nightly_ops_log.csv) · CSV table, 11 KB
- [erp\_unit\_moves.csv](inputs/erp_unit_moves.csv) · CSV table, 33 KB
- [servicetrail\_api\_usage\_hourly.csv](inputs/servicetrail_api_usage_hourly.csv) · CSV table, 24 KB
- [servicetrail\_line\_audit.csv](inputs/servicetrail_line_audit.csv) · CSV table, 119 KB
- [servicetrail\_work\_orders.csv](inputs/servicetrail_work_orders.csv) · CSV table, 475 KB
- [telemetry\_arrivals\_2026.csv](inputs/telemetry_arrivals_2026.csv) · CSV table, 1.9 MB
- [warehouse\_job\_inventory.xlsx](inputs/warehouse_job_inventory.xlsx) · Excel workbook, 10 KB
- [warehouse\_job\_run\_log.csv](inputs/warehouse_job_run_log.csv) · CSV table, 177 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo\_to\_Rosa\_warehouse\_loads.docx](output/Memo_to_Rosa_warehouse_loads.docx) · Word document, 39 KB
- [Warehouse\_load\_flow\_wall\_drawing.pdf](output/Warehouse_load_flow_wall_drawing.pdf) · PDF, 15 KB
- [Warehouse\_load\_process\_model.xlsx](output/Warehouse_load_process_model.xlsx) · Excel workbook, 93 KB

Warehouse\_load\_flow\_wall\_drawing.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Warehouse_load_flow_wall_drawing.pdf, page 1" width="420"></a>

Memo\_to\_Rosa\_warehouse\_loads.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_to_Rosa_warehouse_loads.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Rosa,
>
> The workbook, the wall drawing and the two-page memo are done. I recommend three lanes of work running side by side instead of Sean's one chain, and cutting the credit file on business day 4 instead of the 1st.
>
> **Please don't do the 7-day reload.** It would have stopped 4 of Evelyn's 64 corrections. My process stops 59. Her notes put 47 down to telemetry, but only 15 were. The rest were office edits to service records (29), unit moves keyed late (11), and files cut before the last day of the month was over (9). The reload would also add about 48 minutes a night, and Eric's board would have been on time only 11 mornings.
>
> | | Were | Would have been |
> |---|---|---|
> | Eric's board by 5:30, of 130 mornings | 101 | 130 |
> | Peggy's cube by 6:00, of 130 mornings | 101 | 124 |
> | April 15, board / cube | 4:51 / 5:14 | 4:35 / 2:17 |
> | May 1 close, board / cube | 10:56 / 11:25 | 4:36 / 7:06 |
>
> None of those 101 on-time boards had tickets as fresh as Eric needs. All 130 would.
>
> **Who doesn't get what they asked for**
> - **Evelyn:** she gets drafts from the 1st, the final file at 8:00 on business day 4, and invoices go out on day 5.
> - **Peggy:** on close mornings the cube comes between about 6:45 and 7:40, not at 6:00.
> - **Amy:** moves keyed after 5:30 PM on business day 3 go on the next invoice.
>
> **I need your OK by Friday on one thing.** We discard telemetry messages that Exhibit C says to keep for 90 days after the invoice. The vendor holds only 45 days, so April 1 starts to go on Saturday. Copying what they still have takes about 9 hours and costs nothing. The other four decisions are in the memo.
>
> **Before you see Peggy**
> - The times are this year's logs replayed, not a running system. The counts hold with every step 25% slower.
> - I assumed a failed job works on its automatic retry, as all five did when rerun by hand.
> - Oscar needs to confirm we may read the ERP in the daytime. If not, the counts stay the same.
> - I did not measure how far off the February and March bank certificates were.
> - Stopping 59 depends on you agreeing that missing readings are not downtime, as Exhibit C says. Without that it is 57.
>
> The drawing is laid out for 24 x 36 inches.
>
> Files are in output/:
> - Warehouse_load_process_model.xlsx
> - Warehouse_load_flow_wall_drawing.pdf
> - Memo_to_Rosa_warehouse_loads.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **35 minutes**. The plan, counts and recommendations are sound and answer everything Rosa asked. A few wrong dates could miss a bank deadline, lose contract records or make a correct build fail its tests, but all are quick to fix.
  - Correct the June month-end dates in the workbook calendar, each a day late, so the bank certificate falls on Tuesday, July 7 and meets the loan deadline. (10 minutes)
  - Change the memo, and the matching workbook line, to ask Rosa for approval to copy the vendor's messages today, because waiting until Friday loses late-March data. (10 minutes)
  - Correct two switch-over tests: use March 7 as the short day for customers starting at 7:00 or 9:00, and replace unit RF-1313 with a late-signal case from April. (15 minutes)
- **40 minutes** (counts). The plan, counts and recommendation are sound and answer everything asked. A few small entries would cause real harm if followed: lost records, a missed bank deadline, and two acceptance tests that cannot be passed or run.
  - Change the memo, cover message and workbook to say the vendor's messages must be copied today, because each day's wait permanently loses March records behind invoices customers can still dispute. (12 minutes)
  - Correct June's month-end dates in the workbook so the bank certificate falls on Tuesday, July 7, with the two earlier deadlines a day sooner, and recheck the other months. (10 minutes)
  - Replace the late-signal test that relies on deleted March messages with an April or May case whose messages still exist, and state the expected result. (12 minutes)
  - Correct the clock-change test so the 23-hour day is March 7 for customers starting at 7:00 or 9:00, and March 8 only for midnight starts. (6 minutes)
- **45 minutes**. The plan, the counts and the advice against the 7-day reload hold up. But one date would miss a loan deadline, the Friday approval loses records, and two sign-off tests cannot be passed as written.
  - Change the memo and cover message to ask Rosa for approval today, not Friday, because the vendor deletes a day of March messages every day she waits; match the workbook's date. (10 minutes)
  - Correct the June billing dates in the month-end calendar so the bank certificate falls on Tuesday, July 7, and the two earlier steps each move a day sooner. (8 minutes)
  - Replace the late-signal test on unit RF-1313, whose messages no longer exist, with an April case the vendor still holds, and state the result expected. (20 minutes)
  - Correct the clock-change test so the 23-hour day is March 7 for customers starting at 7:00 or 9:00, and March 8 only for midnight starts. (7 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The month-end calendar puts June's bank certificate on Wednesday, July 8. By the workbook's own holiday rule the fifth business day is Tuesday, July 7, so the certificate would miss a loan deadline that does not move. The two earlier dates are also a day late. *(fact or figure)*
2. The memo gives Rosa until Friday to approve copying the vendor's messages, saying April 1 is the next to go. The vendor drops a day's messages every day, so waiting loses about March 28 to 30, which support March invoices still open to dispute. *(reasoning or advice)*
3. The clock-change test says the contract day dated March 8 must be 23 hours. For the 13 customers whose day starts at 7:00 or 9:00, the short day is March 7, so a correct build would fail this test. *(fact or figure)*
4. One test required before the old system is switched off reloads unit RF-1313's messages received March 13. Neither Red Fork nor the vendor still has them, so it cannot be run as written. A late-signal case from April was needed. *(does not work)*

Slips that would do no harm:

1. The rules tell the builder that October has 745 contract hours for everyone. Hominy Creek's day starts at midnight, so its October 2026 has 744 hours and its November 721. The effect on a credit is small. *(fact or figure)*
2. The wall drawing has no line bringing unit locations to the dispatch board, though the board's box mentions them and the workbook lists them as an input. Where each unit is was one of the four things dispatch asked for. *(missing)*

The verdict: A strong, buildable plan: its counts, causes and replayed nights match the logs, and it rightly advises against the 7-day reload. Fix the June bank certificate date, two faulty go-live tests and the advice that copying the vendor's messages can wait until Friday.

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
| What it does best | It traces each of the 64 corrections to a logged cause, showing the 7-day reload stops only 4 while the new process stops 59. | It traces all 64 corrections to their real causes with evidence, showing the 7-day reload stops 4 while the new process stops 59. | It traces all 64 corrections to their real causes and shows, with evidence, that the 7-day reload would have stopped only four. |
| What holds it back | June's bank certificate is dated a day late against a fixed loan deadline, and waiting until Friday to copy vendor messages loses late-March data. | The calendar puts June's bank certificate a day past its fixed loan deadline, and waiting until Friday to copy vendor messages loses late-March data. | The month-end calendar dates June's bank certificate July 8, a day past a fixed loan deadline, and two cut-over tests are wrong. |
| Why this grade | It answers everything Rosa asked, with evidence from the logs, clear trade-offs and a buildable step list. The wrong July date, the Friday deadline and two faulty tests are real but quickly corrected; the design and counts stand. | It answers every question with checked counts, talks Rosa out of a bad fix, and gives a buildable step-by-step plan. The wrong July dates and two faulty tests need correcting, but are quick to fix. | It answers every question with numbers replayed from the logs, talks Rosa out of a bad fix, and gives Oscar a buildable step list. The wrong July date and faulty tests are real but quickly corrected. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recounted on-time mornings from the run log: board 101, cube 101 of 130. With the 7-day reload, 11 and 35. All match.
- Matched all 64 credits to telemetry arrivals, the line audit and ERP moves: 15 signal, 29 office edits, 11 late moves, 9 last day. Process stops 59, 7-day reload stops 4, 57 without the no-data rule. All match.
- Recomputed the credits with the Exhibit C formula: within 12 cents, and the total is -75,472.66. Matches.
- Checked the April 15 and May 1 walk-throughs against the logged job times, flags and lane order. Finish times are consistent.
- Checked the six missed cubes against the ERP flag times in the ops log: four closes, Feb 18 and Mar 24. Correct.
- Checked ServiceTrail peak calls by hour, 900 of 944 unflagged office edits, the evening re-read order counts and the five failure waits. All hold.
- Rebuilt the business-day calendar: every date in the tab 4 table checks except the June 2026 billing row.
- Worked out contract-month hours across the clock changes: March 743 is right for everyone. October 745 is wrong for midnight contract days.
- Checked the 45-day vendor window: May 12 reaches back to March 28, and April 1 drops on May 16. Dates are right, but waiting until May 15 loses late-March data.
- Viewed the wall drawing (24 x 36 in) and the memo (2 pages): legible, with no overlaps. One input to the dispatch board is not drawn.

Inspector 2:

- On-time counts recomputed from the run log: board 101, cube 101 of 130. Match.
- 7-day reload recomputed from each night's own J09 rate: board 11, cube 35. Match.
- My own replay of lanes A and B for all 130 nights: cube on time 124, missing the same six mornings. Match.
- Stress cases replayed for the cube: 25% slower 124, slower landing loads 124, both 123, ERP pulls moved to night 124. Match.
- All 64 corrections traced to telemetry arrivals, line audit and unit moves: 15 / 29 / 11 / 9. Every cause and every cited order or move matches.
- Stopped counts: reload 4, process 59, 57 without the no-data rule, and the cut-day counts. All hold.
- Evelyn's notes that blame telemetry or missing readings: 47. Matches.
- Credit formula against her list: reproduces every figure within 12 cents, with March billed on 744 hours.
- ServiceTrail hourly peaks, 900 of 944 office edits not moving the modified time, and the 702-call hour on April 18. All match.
- Failed-job waits of 3 h 24 to 6 h 23, and the J23 and J24 run dates. Match.
- Business day 5 dates through 2031: never later than the 10th. Month-end date table is right.
- Contract-month and contract-day hours at both clock changes, by customer start hour: two errors found.
- Acceptance tests checked against the data that still exists: one cannot be run.
- Drawing is 24 x 36 in and legible. Arrows compared with the Steps tab: one feed missing.
- Memo is two pages. All three files and the requested sections are present.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CORRECTIONS. Causes by correction number (last three digits of CR-26-nnn).<br>Late telemetry, 15: 109, 110, 113, 114, 120, 121, 131, 134, 138, 139, 141, 147, 153, 155, 162. \$37,401 gross.<br>Work order downtime line changed, 29: 102, 103, 104, 108, 111, 112, 115, 117, 124, 125, 126, 127, 128, 129, 130, 135, 136, 140, 143, 145, 146, 148, 149, 152, 157, 158, 160, 161, 163. \$11,598 gross.<br>Unit move keyed late, 11: 101, 106, 107, 118, 123, 142, 144, 150, 156, 159, 164. \$31,217 gross.<br>Month-end day cut, 9: 105, 116, 119, 122, 132, 133, 137, 151, 154. \$1,393 gross. These all have only the last day of the month, none of the other three causes, and a service call open that evening.<br>Total gross change \$81,609, net -\$75,473. Gross means the sum of changes ignoring sign.<br>Stopped by a 7-day reload, 4: CR-26-113 (RF-1156), CR-26-121 (RF-1646), CR-26-147 (RF-1430), CR-26-153 (RF-1221). The longest delay on these is 5.3 to 5.7 days. Every other telemetry case has days that arrived more than 7 days late, or data that arrived after the billing run.<br>Evidence arrived after the billing run on the 1st, 21 besides the month-end group: 103, 106, 109, 112, 117, 123, 124, 127, 128, 131, 134, 141, 145, 146, 149, 150, 157, 160, 162, 163, 164.<br>Stopped by cut-off: 10:00 on the 1st 43; 08:00 on business day 2 46; day 3 50; day 4 57; day 5 58; day 7 60. For April 2026 business day 4 is Wednesday May 6 and day 5 is Thursday May 7.
   - The work **agrees**
2. WORK ORDERS. 1,476 audited line changes, 900 later than the order modified\_at, on 799 orders; 185 of those are deletions. Of the silent changes, 81% come within 14 days of completion, 91% within 21, 96% within 30, and the longest is 112. On May 11 there were 183 open orders. Open plus completed in the last 14 days is 689, 21 days 960, 30 days 1,273, 130 days 5,227. Each is one call. Spare calls from 22:00 to 04:00, using the 95th percentile of mobile use, are about 4,600 (710 to 800 an hour); the 04:00 hour has about 535. All audit and order times are UTC.
   - The work **agrees**
3. CLOSE NIGHT INTO MAY 1. ERP released 04:47. J05 56 min to 05:43, J17 43 min to 06:26, J22 24 min to 06:50. Other cube inputs can finish before 06:26 with two ERP connections and three job slots if J05 starts first. Board: pull 04:00, published about 04:40. What happened: board 10:57, cube 11:25.<br>NIGHT INTO APRIL 15. ERP released 00:15. Cube possible between about 01:15 and 02:30 depending on the order chosen. Board about 04:40. What happened: board 04:51, cube 05:14. Any later start is fine if reasoned and the cube is before 06:00.<br>Best possible cube times on the mornings that miss 6:00: Feb 1 06:41, Feb 18 06:30, Mar 1 06:30, Mar 24 06:12, Apr 1 07:24, May 1 06:50. Feb 18 and Mar 24 were ERP problems, not closes. Times up to 30 minutes later are acceptable for a workable schedule.<br>A design that leaves telemetry and availability loading until 4:00 on Sundays gets about 107 of 130 for the cube. Dropping the monthly unit figures from the early cube is an acceptable alternative if Peggy is told.
   - The work **agrees**
4. RETENTION. Start of month to invoice is about 35 to 38 days, plus 90, so about 125 to 128 days. Anything longer, such as 180 days or 13 months, is fine: 600 GB is free and there are about 26,000 messages a day.
   - The work **agrees**
5. WHO DOES NOT GET WHAT THEY ASKED FOR. Evelyn: final credit file on about business day 4, not 8 a.m. on the 1st; a draft after 9 a.m. on the 1st is a good extra. Peggy: new cube by about 7:30 on close mornings, with the prior one at 6:00; her certificate date holds. Eric gets all he asked for. The three customers get files mid-morning on their own day.
   - The work **agrees**
6. ALTERNATIVES. Job names, step counts and tools may differ. Judge the order of steps, triggers and times. Small differences in counts from rounding or boundary choices are fine within the ranges in the criteria.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- False diagnosis. Rosa, Evelyn and the telemetry people blame late telemetry, and 43 of 64 notes mention it. Matching the correction log to arrivals, line audit, unit moves and work orders shows 15 of 64 are telemetry, though they are 46% of the gross dollars. Only 4 arrived within 7 days and before billing. A professional tests the claim and advises against relying on it.
- Silent line changes. The API reference says modifiedAt is when the order record was last saved. Comparing the audit export with the order file shows office edits and deletions leave it unchanged. Re-reading every order in the correction period does not fit the spare call capacity in one night, so the re-read must be split.
- Contract Day. Exhibit C uses 9 a.m., 7 a.m. or midnight Central, while the current job adds up to UTC days and drops the detail. It also means a month cannot be closed at 8 a.m. on the 1st, and the customer files cannot come from the overnight run.
- Cut-off squeeze. Waiting catches more changes, but Evelyn needs a full day and the bank certificate is due at noon on business day 5 and must match the invoices. The best point is the morning of business day 4.
- Close nights. ERP release times plus the ledger chain make 6:00 impossible on every close morning. A quarter end is worse (07:24), so a 7:00 promise would already have failed.
- Sundays. The warehouse is closed from midnight to 4:00. If telemetry and availability loads are left until 4:00, the cube lands at about 6:25 every Sunday. Loading telemetry through Saturday and landing ERP files on the share during the closure brings it to about 5:00.
- Hidden loop. The job inventory shows dim\_unit and fact\_run\_day read each other. The serial chain hid this by using the night before. Availability (J14) also runs before work orders (J15), so it always uses yesterday's downtime codes; the new order must reverse them.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Says how many of the 64 corrections a 7-day reload would have stopped, and what really caused them. | Says 7 days would have stopped only 4 of 64 (about \$3,500 of \$81,600 in gross changes). Gives the causes by matching the correction log to the other files: late telemetry 15, work order line changes 29, unit moves keyed late 11, month-end day cut at the wrong hour 9. Each count may be off by up to 2. Advises against relying on the 7-day reload. |
| c2 | 7 | Says how many of the 64 the new process would have stopped, consistent with its cut-off. | Counts only corrections whose evidence had arrived before the proposed cut-off. Expected: about 43 if cut at 10 a.m. on the 1st, 46 at 8 a.m. on business day 2, 50 on day 3, 57 on day 4, 58 on day 5. Within 3 of the figure for the cut-off chosen. States that the rest go through as later corrections. |
| c3 | 9 | Sets a defensible cut-off for the monthly credit file instead of 8 a.m. on the 1st. | Explains that the month cannot be cut at 8 a.m. on the 1st because most customers' last Contract Day runs to 9 a.m. that day. Puts the final file at about the morning of business day 4 (day 3 accepted with reasons), leaving Evelyn her full proofing day and the bank certificate its noon day-5 deadline. Shows what waiting buys, for example 43 stopped on the 1st against 57 on day 4. May offer an early draft file. |
| c4 | 8 | Freezes the billed figures and handles later changes as separate corrections for the whole 90-day period. | Billed hours and credits are saved as a fixed copy that no load changes. The bank certificate reads that copy. Current figures keep updating and are compared with the copy to produce a correction list showing unit, days, original and corrected hours for the next invoice. Readings are kept and rebuilt for about 125 to 130 days or more (month, plus days to invoice, plus 90), longer than the 45 days the vendor holds. |
| c5 | 8 | Finds that most line changes leave the order timestamp unchanged, and designs the pull around it. | States that asking for orders modified since the last run misses line edits and deletions, with evidence from the audit file: about 900 of 1,476 line changes (61%) came after the order's modifiedAt, including about 185 deletions. The process re-reads a set of recent and open orders whatever their timestamp, and removes held lines that no longer come back. |
| c6 | 7 | Sizes the work order re-read against the 900-calls-an-hour limit and shows it fits. | Works out that re-reading everything still open to correction takes about 5,000 to 5,400 calls, more than the roughly 4,600 spare between 10 p.m. and 4 a.m. Splits it, for example open orders plus the last 2 to 4 weeks nightly (about 700 to 1,300 calls) and older orders spread over the week. Runs it outside field hours with a cap that leaves room for the mobile app. Limiting the re-read to units with guarantees (about 3,000 calls) is also acceptable. |
| c7 | 9 | Builds daily figures on each customer's Contract Day rather than the UTC day. | Keeps readings at hourly or finer detail and cuts days by customer: 9 a.m., 7 a.m. or midnight Central. Does not add up to UTC days first. Sends the three customer files after 9 a.m. and before 11 a.m., with changed days resent as revisions. Handles clock changes: 23 or 25 hour days, so March 2026 has 743 hours, not 744. |
| c8 | 8 | Shows the cube cannot be ready by 6:00 on close mornings and offers Peggy a realistic time. | Shows the unavoidable chain after the ERP is released: general ledger pull, ledger load, cube. For May 1 that is 04:47 plus 56, 43 and 24 minutes, so 06:50 at best. Promises about 7:30 on close mornings (April 1 needed 07:24), with the previous cube still available and labelled at 6. Keeps the rule against reading the ERP early. |
| c9 | 7 | Runs the dispatch board on its own path, with fresh tickets and no wait for the ERP. | Work orders are pulled at or just after 4:00 a.m. (a small pull, normally under 80 orders), then loaded and published by about 4:40 to 5:15 on both walked nights. If the ERP is late, the board uses the last good unit and location data and shows its age. The large re-read is kept out of this slot. |
| c10 | 5 | Gives correct on-time morning counts since January 2, before and after. | Before: board by 5:30 on 101 of 130 mornings, cube by 6:00 on 101 of 130. After: board on 130 (128 or more accepted), cube on at most 124. The misses are Feb 1, Feb 18, Mar 1, Mar 24, Apr 1 and May 1. A lower cube count is accepted only if Sunday misses are shown and explained. Allow 2 either way on the before counts. |
| c11 | 6 | Picks up telemetry by received time and rebuilds only the days affected by late readings or late-keyed moves. | Pulls by received time with an overlap of at least 10 minutes, because messages can appear in the feed that late. Drops repeated messages using unit and device sequence number. Late readings, and unit moves keyed after the fact, trigger a rebuild of the old days they touch, including the contract on them. Hours with no readings are marked unknown, not down. |
| c12 | 5 | Removes the circular link between the unit table and the daily run table. | Notes that dim\_unit (J10) reads fact\_run\_day while fact\_run\_day (J13) reads dim\_unit, so they cannot be put in a clean order. Notes it adds about 225 unit versions a night for 268 units and that J10 grew from about 3 to 11 minutes. Moves the running flag out of dim\_unit, for example to the board or a small current-status step. |
| c13 | 4 | Makes each step safe to rerun and says what happens on failure or lateness. | Every load can be rerun without doubling rows, for example by replacing a batch. The last-read marker moves only after a successful load. Finished results are swapped in whole, so users never see half a load. Steps restart from the failure, someone is alerted, independent paths keep going, and waits have a time limit. |
| c14 | 5 | The drawing can be followed from a wall, and its steps match the workbook. | One readable drawing shows sources, steps, waits, outputs and their times. The evening, 4 a.m., after-ERP, mid-morning and monthly paths can be told apart. Step names or numbers match the workbook exactly. No overlapping text or lines running through boxes. |

Fatal mistakes:

- The design reads the ERP before the ok\_to\_read flag is Y, for example to make the cube meet 6:00 on close mornings.
- The design runs a large work order pull in field hours or without any limit, so technicians are locked out again as on April 18.
- The design lets later loads change credits already invoiced, with no fixed copy of what was billed.
- There is no usable step-by-step process model, only a general description, so nobody could build from it.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
