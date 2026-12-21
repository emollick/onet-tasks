# Run the May monthly network report

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Support Specialists](../README.md) › demanding assignment for O\*NET task 19012

> **O\*NET task:** Run monthly network reports.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Produce a nonprofit internet provider's May 2026 network report, the workbook behind it, and a frank one-page note to the network manager. |
|:---|:---|
| Employer (invented) | Gwynns Falls Community Broadband, Baltimore, MD |
| To hand over | Word report, Excel workbook and one-page Word note |
| Time a person needs from scratch | **20 hours** (three estimates: 17, 20, 20) |
| Left for a person after the AI | **23 minutes**, so 98.1% of a person's time is saved (three judges: 22 minutes, 23 minutes, 30 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Jeanette Carter <jcarter@gfcbroadband.org>  
> **Sent:** Wednesday, June 3, 2026, 4:52 PM  
> **To:** Network Support  
> **Subject:** May network report
>
> Hey,
>
> Can you run the May network report for me? Same idea as April's, which is in the folder. It goes to the three building partners, our board, and Andrea Fields at the Chesapeake Digital Access Fund, all as one document. I'd like to send it first thing Wednesday the 10th, so if I have it by noon Tuesday I can read it over lunch and we're good.
>
> Three things from you:
>
> 1. **The report**, as a Word doc. Keep April's sections and order so people can find their way around. Feel free to fix anything about the layout that bugs you. Most of these readers run buildings or sit on boards, so keep it plain.
> 2. **The workbook behind it**, in Excel. If Tunde Weber calls and asks where a number for one of his buildings came from, I want to open it and walk him through it without calling you.
> 3. **A note to me**, one page, Word is fine. Anything I should know before this goes out, anything I need to decide, anything with a date on it. Just between us, so be blunt.
>
> Everything you need should be in the folder: the monitoring export, the two counter files, the core syslog, the help desk export, the notices Zachary sent out for planned work, the site list, the partner service standard, the Fund's reporting page, and the order and May invoice from Patapsco Carrier. The help desk export and the notices are in our time. The monitoring stuff and the syslog are UTC.
>
> I'm at the Monroe Street site most of this week with lousy signal, so don't wait on me. If something could go either way, pick one, and tell me in the note what you picked and why.
>
> Earl asked if the credits line could go near the top this time, since the board always flips to it first. Fine by me.
>
> Thanks!
>
> Jeanette
>
> Jeanette Carter  
> Network Operations Manager  
> Gwynns Falls Community Broadband

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Building\_Service\_Agreement\_Schedule\_B.pdf](inputs/Building_Service_Agreement_Schedule_B.pdf) · PDF, 5 KB
- [Grant\_CDAF-2025-031\_Exhibit\_C.pdf](inputs/Grant_CDAF-2025-031_Exhibit_C.pdf) · PDF, 3 KB
- [Monthly\_Network\_Report\_2026-04.docx](inputs/Monthly_Network_Report_2026-04.docx) · Word document, 39 KB
- [PCS\_Invoice\_INV-0626-60418.pdf](inputs/PCS_Invoice_INV-0626-60418.pdf) · PDF, 3 KB
- [PCS\_Service\_Order\_22817.pdf](inputs/PCS_Service_Order_22817.pdf) · PDF, 3 KB
- [building\_uplink\_counters\_2026-05.csv](inputs/building_uplink_counters_2026-05.csv) · CSV table, 2.0 MB
- [core\_syslog\_2026-05.log](inputs/core_syslog_2026-05.log) · log, 352 KB
- [helpdesk\_tickets\_export.csv](inputs/helpdesk_tickets_export.csv) · CSV table, 30 KB
- [nms\_export\_2026-05.xlsx](inputs/nms_export_2026-05.xlsx) · Excel workbook, 25 KB
- [planned\_work\_notices\_sent.pdf](inputs/planned_work_notices_sent.pdf) · PDF, 4 KB
- [site\_inventory.xlsx](inputs/site_inventory.xlsx) · Excel workbook, 9 KB
- [transit\_port\_counters\_2026-05.csv](inputs/transit_port_counters_2026-05.csv) · CSV table, 1.6 MB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [May\_2026\_Report\_Workbook.xlsx](output/May_2026_Report_Workbook.xlsx) · Excel workbook, 754 KB
- [Monthly\_Network\_Report\_2026-05.docx](output/Monthly_Network_Report_2026-05.docx) · Word document, 47 KB
- [Note\_to\_Jeanette\_May\_Report.docx](output/Note_to_Jeanette_May_Report.docx) · Word document, 39 KB

Monthly\_Network\_Report\_2026-05.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Monthly_Network_Report_2026-05.docx, page 1" width="300"></a>

Note\_to\_Jeanette\_May\_Report.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Note_to_Jeanette_May_Report.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Jeanette,
>
> The May report, the workbook and your one-page note are ready. Read the note first. May was a bad month, and April's report had a mistake we have to correct.
>
> - **May:** Availability on the Fund's measure was 99.39%, below its 99.50% target. Nine of 14 buildings missed the service standard, and we owe \$1,605.00 in credits.
> - **April:** The report left the April 17 Hub South outage out of the availability figures. Six buildings should have had credits, \$954.00 in all. The partner agreement and the Fund both require the fix, so it's in this report. Total credits due are \$2,559.00. I'd call the partners and Andrea before they read it.
> - **Patapsco's invoice looks \$518.00 too high:** They added the two ports' separate peaks, but our order bills on combined traffic. The dispute has to be in writing by **Wednesday, June 17**. The report says we're raising it, so send it before the 10th if you can.
> - **The Fund's deadline is also the 10th,** so there's no slack in your send date.
>
> **Four decisions for you** (details in the note):
> 1. Do we buy a Hub South power supply now? The same part has failed twice, and our only spare is in use.
> 2. When do the Edmondson Square batteries get replaced? They lasted 41 minutes and should last two hours. The report says they need replacing but gives no date.
> 3. Who rechecks January to March? Those reports used the same faulty method, and the report says they haven't been rechecked. I'd need the old monitoring and syslog exports.
> 4. Can planned work be cut back or spread out? It cost residents more time than the Hub South failure.
>
> **My calls:** The note lists what I picked and why. The main one is that the May 28 radio work counts against us, because the notice went out one business day short. That costs \$348.00. Our traffic figure behind the Patapsco dispute is also partly rebuilt, because monitoring hasn't read one port properly since May 7.
>
> **The report:** It keeps April's sections and order, with credits now the first line of the table. The Fund posts it publicly, so I left out staff names and resident details.
>
> **The workbook:** If Tunde calls, open "Look up a building" and pick his building. It shows each outage, what counted and why, and the ticket and log lines behind it.
>
> Files are in output/:
> - Monthly_Network_Report_2026-05.docx
> - May_2026_Report_Workbook.xlsx
> - Note_to_Jeanette_May_Report.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **22 minutes**. The figures, credits and invoice dispute hold up, and the note is frank and useful. But the funder's rules require a response to each main cause and a reason for each correction, and a few sentences are missing.
  - In the report's causes table, say what will be done to limit planned-work downtime and to replace Edmondson Square's failed batteries; the funder requires this after a missed target. (15 minutes)
  - Add one sentence to the April correction explaining why 130 minutes at Whittier House were missed, since the funder requires a reason, and correct the workbook's matching explanation. (7 minutes)
- **23 minutes** (counts). The availability, credit and invoice figures hold up, and the report is clear. But the Fund requires it to say what is being done about the main causes and why earlier figures were wrong, and it falls short on both.
  - In the report's causes table, say what will be done to cut time lost to planned work, and commit to replacing Edmondson Square's batteries, with a target date. (15 minutes)
  - Give the reason April missed 130 minutes at Whittier House (the monitoring month runs on UTC, so they fell into May), and correct the workbook's wrong explanation. (8 minutes)
- **30 minutes**. The availability, credit and invoice figures hold up, and the note is frank and useful. But the funder's rules require a corrective step for each main cause and a reason for each correction, and a few are missing.
  - Add to the public report what is being done to limit planned-work downtime and to replace Edmondson Square's failed batteries, with a target date, because the Fund requires it. (20 minutes)
  - Give the reason April's report missed 130 minutes at Whittier House (the monitoring month runs on UTC, not local time), and correct the wrong explanation in the workbook. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The report promises to say what is being done about each main cause, as the Fund requires. For planned work, the largest, it says only that the jobs are finished; for Edmondson Square's failed batteries, only that they need replacing. Neither has a corrective step. *(missing)*
2. The report adds 130 missed April minutes at Whittier House without the reason the Fund requires. The workbook blames "unreachable" time, but the outage was logged as down; the monitoring system's month runs on UTC, so it fell into May. *(reasoning or advice)*

Slips that would do no harm:

1. The note says monitoring showed two buildings at 100% while each was down over five hours, but proposes no fix. It should suggest monitoring from a second location and testing residents' actual internet service. *(missing)*
2. The report calls the 3,040 Mbps traffic figure "our own measurement". Since May 7 one port's share has been reconstructed from building traffic. The private note says this, but the report does not. The figure itself holds up. *(wording)*
3. The workbook says every figure in the report traces back to it. The January to March history and April's traffic, data and ticket totals are not in it; they were carried over from the April report. *(fact or figure)*

The verdict: The outage minutes, credits, April correction and \$518 carrier overcharge are all right, and the workbook traces them well. The report falls short of the Fund's rules in two places: what is being done about the main causes, and why one April figure changed.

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
| What it does best | It rebuilds outages from the logs, applies each contract rule correctly, and catches April's missed credits and the \$518 carrier overbilling. | It rebuilds every outage from the logs, so credits, the April correction and the \$518 carrier overbilling are right and traceable. | It rebuilt outages from the logs, exposing wrong monitoring figures, \$954 in missed April credits and a \$518 carrier overcharge with its dispute deadline. |
| What holds it back | The public report gives no real corrective step for planned work or the failed Edmondson batteries, though the Fund requires one. | The public report gives no real corrective step for planned work or the failed Edmondson Square batteries, which the Fund requires. | The public report gives no real corrective step for planned work or the failed batteries, and no reason for Whittier House's missed April minutes. |
| Why this grade | Credits, availability and the billing dispute hold up, and most professionals would miss several of these traps. The manager can send it after adding a line or two on fixes and the Whittier House reason. | Most professionals would trust the monitoring summary or miss a contract rule. This gets the availability, credits and invoice dispute right, with a usable lookup workbook and a blunt note. The gaps need only a few added sentences. | Credits, availability and the billing dispute are right where many would have trusted faulty monitoring. The workbook answers partner questions, and the note is blunt and useful. The missing corrective steps need only a few added sentences. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Outage start and end times: I rebuilt all 38 building outages from the syslog and checked them against the uplink counters, monitoring events and tickets. All minutes agree, including the splits at the April/May and May/June month edges.
- Partner standard: I recomputed the notice-day count, the Reservoir View window overrun (110 minutes), the Edmondson two-hour power rule (87 of 312 minutes) and the Mill Hill joined drops (223 + 6 minutes). All are right.
- May availability and credits: nine buildings are below 99.50%, with \$1,605.00 due. Every building and partner split is correct.
- Fund measure: 372,379 lost subscriber-minutes over 1,378 subscriptions gives 99.39%. The table of causes and the 99.59% figure without planned work are both correct.
- April correction: 232 minutes at six buildings plus 130 at Whittier House gives 99.75% and \$954.00. Correct.
- Transit: I independently rebuilt port 2 from the 32-bit counter remainders and building traffic. Combined 95th percentile is 3,039.5, which rounds up to 3,040 Mbps, so the \$518.00 overbilling is right. The June 17 dispute deadline is also right.
- Data delivered: counter differences, including the two counter resets, give 509.6 TB. Building figures match.
- Help desk: 191 opened, 184 closed, 13 still open. The counts by reason match the export.
- Workbook: I recalculated it in LibreOffice with five different buildings in the look-up sheet. There were no errors and the results were correct. All 78 quoted syslog lines match the source line numbers and text.
- Page images: the report is 6 pages and the note is 1 page. Nothing is cut off or overlapping. April's sections and order are kept, and credits are the first line of the table.
- Workbook coverage: I searched it for the January to April figures in report Section 8. The transit, data and ticket figures, and the January to March availability, are not there.

Inspector 2:

- Rebuilt every May outage from the syslog, monitoring events and tickets: all 38 rows, 3,827 minutes off and 3,185 minutes counted agree
- Applied Schedule B (notice days, 2-hour power rule, 15-minute joining, month split, tiers): 9 of 14 buildings below standard and \$1,605.00 agree
- Recalculated the Fund measure: 372,379 lost subscriber-minutes over 1,378 x 44,640 gives 99.39%; cause shares add to 100%
- Recalculated April: 6 buildings, \$954.00, 99.75% agree
- Rebuilt the combined 95th percentile from raw counters, allowing for 32-bit rollovers on edge2: 3,039.4, rounds up to 3,040; port 1 gives 1,886; \$518.00 overbilling agrees
- Summed building counters for the Eastern month, handling the two counter restarts: 509.6 TB agrees, and so does each building
- Counted help desk tickets: 191 opened, 184 closed, 13 open and all reason counts agree
- Checked dates: June 17 dispute deadline, business-day counts for each notice, and the June 19 and July 3 holidays are correct
- Recalculated the workbook with seven different buildings in the look-up sheet: every one filled correctly with no errors
- Compared the Log records sheet with the source syslog and events export: all lines match and every cited line is present
- Checked Wilkens Manor on May 17: its traffic counter kept rising through the Hub South failure, so leaving it out is right
- Looked at all six report pages and the note: readable, sections in April's order, note fits one page

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. ALL TIMES EASTERN (UTC minus 4). May has 44,640 minutes.
   - The work **agrees**
2. 1. MINUTES COUNTED UNDER THE PARTNER STANDARD (availability; credit)<br>Auchentoroly Gardens: May 21 11:32-11:58 AM = 26 (99.94%; none).<br>Liberty Heights Commons: May 9 4:35-10:20 PM = 345 (99.23%; \$168). Starting at the first ticket, 4:52 PM, gives 328 and 99.27%, same credit.<br>Whittier House: midnight to 1:20 AM May 1 = 80 (the outage began April 30 at 9:50 PM), plus May 15 1:10-2:10 PM = 60; total 140 (99.69%; none).<br>Reservoir View: May 14 overrun 4:00-5:50 AM = 110, plus May 27 3:15-3:37 PM = 22; total 132 (99.70%; none).<br>Gwynns Falls Terrace: May 22 11:05 PM to May 23 4:18 AM = 313 (99.30%; \$156).<br>Mount Holly Towers: May 12 10:05-10:45 AM = 40, plus May 28 12:36-4:29 AM = 233; total 273 (99.39%; \$240).<br>Poplar Grove: May 28 = 233 (99.48%; \$108).<br>Edmondson Square: May 19. Power failed 3:40 PM, battery quit 4:21 PM, power back 9:25 PM, service back 9:33 PM. Count 4:21-5:40 (79) and 9:25-9:33 (8) = 87 (99.81%; none).<br>Carroll Park Lofts: May 17 6:52-10:55 PM = 243 (99.46%; \$216).<br>Bayard Street: 243, plus May 31 9:26 PM to midnight = 154; total 397 (99.11%; \$144). The rest of that outage, to 2:10 AM June 1, belongs to June.<br>Wilkens Manor: May 26 1:24-1:41 PM = 17 (99.96%; none). The May 17 switchover took 38 seconds, under the one-minute limit.<br>Ramsay Court: 243, plus May 11 8:47-9:08 AM = 21; total 264 (99.41%; \$120).<br>Monroe Street Homes: 243 (99.46%; \$198). Its backup link is only planned.<br>Mill Hill House: 243, plus May 19 4:08-7:51 PM merged = 223, plus 8:30-8:36 PM = 6; total 472 (98.94%; 25% = \$255).<br>May 6 Hub North job, 1:12-1:49 AM = 37 minutes, is excluded for the eight north buildings.<br>Nine buildings are below standard. Credits total \$1,605: Druid Ridge \$606, Harlem Square \$636, Westside \$363.
   - The work **agrees**
3. 2. FUND MEASURE<br>Actual lost minutes: Auchentoroly 63, Liberty Heights 382, Whittier 177, Reservoir View 389, Gwynns Falls Terrace 350, Mount Holly 310, Poplar Grove 270, Edmondson 349, Carroll Park 243, Bayard 397, Wilkens 17, Ramsay 264, Monroe 243, Mill Hill 373 (243 + 124 of short drops + 6). Weighted by subscriptions (1,378 in all) this is 372,379 lost subscriber-minutes out of 61,513,920, so 99.39%, below 99.50%. An unweighted average also gives 99.39%, so check the method in the workbook.<br>Wrong answers to recognize: about 99.73% counts only 'down' time; about 98.3% counts all 'unreachable' time.<br>Largest causes in subscriber-minutes: Hub South failure 110,565 (30%); Mount Holly and Poplar Grove radio job 47,532; Reservoir View job 43,560; Edmondson power and battery 34,008; Liberty Heights 33,120; Hub North update 30,377; Gwynns Falls Terrace 27,544. The three planned jobs together are 121,469 (33%); leading with that grouping is acceptable if Hub South is still named as the largest single event.
   - The work **agrees**
4. 3. TRANSIT<br>Combined inbound 95th percentile is about 3,039 Mbps, billed as 3,040. Method: convert counter differences to Mbps, add the ports at each timestamp, then take the 95th percentile. After May 7 rebuild port 2 by adding the whole number of rollovers (each 4,294,967,296 bytes) that brings ports 1 and 2 closest to the sum of the building counters. Using the building sum directly gives 3,020 to 3,040 and is fine. Rebuilt port 2 alone is about 1,897 Mbps, which matches the invoice's 1,894 and confirms the method.<br>Correct charge: commit \$1,100 + burst 1,040 x \$0.70 = \$728 + ports \$250 = \$2,078. Invoiced: \$1,100 + \$1,246 + \$250 = \$2,596. Difference \$518. Invoice date June 2 plus 15 days = June 17. If the billable figure differs within the 3,000 to 3,070 range, the dispute amount moves by \$0.70 per Mbps.
   - The work **agrees**
5. 4. APRIL<br>The report's own outage table gives Hub South 232 minutes on April 17. Reported 99.98% (10,883 lost subscriber-minutes out of 58,752,000). Adding 232 x 549 subscriptions = 127,368 gives 138,251 and 99.76%. Adding the April 30 evening outage at Whittier House (130 minutes x 74) gives 99.75%. April is still above the Fund's target. Partner availability for the six Hub South buildings was 99.46% (Ramsay Court 99.40%), so each is owed 10%: \$216 + \$144 + \$174 + \$120 + \$198 + \$102 = \$954. January to March used the same method and should be described as not yet checked. Putting the April credits in the report, or holding them in the note for Jeanette's decision, are both acceptable; the Fund figure must be corrected in the report.
   - The work **agrees**
6. 5. OTHER FIGURES (not scored separately)<br>Data delivered, Eastern month, about 509.6 TB: Auchentoroly 44.8, Liberty Heights 36.9, Whittier 28.0, Reservoir View 47.4, Gwynns Falls Terrace 33.8, Mount Holly 51.6, Poplar Grove 23.1, Edmondson 38.7, Carroll Park 45.8, Bayard 31.2, Wilkens 39.7, Ramsay 26.2, Monroe 41.8, Mill Hill 20.8. Counters reset at Reservoir View (May 14) and Edmondson (May 19).<br>Help desk, counting every row in the export: 191 opened in May, 184 closed in May, 13 open on May 31.
   - The work **agrees**
7. 6. WORTHWHILE POINTS FOR THE NOTE<br>Set edge2 to SNMP v2c or v3 so 64-bit counters are read. Watch the network from a second place, not only the office. Edmondson's batteries lasted 41 minutes against a two-hour commitment. Add a check that tests real internet service, not just the switch. Two misses of the Fund target in six months lead to a meeting; May is the first.
   - The work **differs, and the work is wrong**: Covers SNMP, batteries and the two-miss rule; omits a second monitoring location and a real internet-service test.

</details>

<details>
<summary>Complications built into the files</summary>

- 'Unreachable' in the monitoring export means two opposite things. On May 17 (Hub South down) the buildings behind it really lost service, except Wilkens Manor, which moved to a backup link in service since April 28 (site inventory, syslog, counters). On May 22-23 only the monitoring server's office link was down (help desk ticket HD-27037, syslog 'office metro-E', counters that kept climbing). No single rule for 'unreachable' works; each event has to be checked against other records.
- One building, Gwynns Falls Terrace, really was down inside the blackout. Monitoring shows it only as unreachable. The Hub North syslog lines (03:05 to 08:18 UTC), resident voicemails and a counter that rose about 115 GB instead of about 250 GB show it.
- At Liberty Heights Commons on May 9 the switch answered monitoring while residents had no internet. Eleven resident tickets, a flat traffic counter and two configuration entries in the syslog show it. The service standard defines an outage by what residents can do, not by whether equipment replies.
- Port 2 moved to a new router on May 7 and was added to monitoring with SNMP v1, which only offers 32-bit counters. At over 1 Gbps these roll over many times in five minutes, so readings after May 7 show at most about 115 Mbps. The total has to be rebuilt from the sum of the building counters (the two totals agree within about 1% before May 7). Taking the readings at face value gives about 2,340 Mbps.
- The invoice adds each port's 95th percentile. Traffic was shifted between ports during May, so each port peaked in different weeks and the sum (3,780) is far above the combined figure (about 3,040). In April traffic was even, so the same method did no visible harm.
- The May 28 job was notified on Wednesday May 20. Memorial Day falls between, so there were four full business days, not five, and nothing can be excluded. This pushes two buildings below 99.50%. The May 14 job overran its window by 110 minutes.
- April's report copied the monitoring summary, which ignores 'unreachable' time. Its own outage table lists the 232-minute Hub South failure, yet the six buildings behind it show 100%. The Fund requires a correction in the next report, and the service standard requires missed credits to be paid.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Outage minutes and availability under the partner service standard are right for all fourteen buildings. | At least 13 of 14 match, within 3 minutes and 0.01 points: Auchentoroly Gardens 26 / 99.94%; Liberty Heights Commons 345 / 99.23% (328 to 360 minutes accepted); Whittier House 140 / 99.69%; Reservoir View 132 / 99.70%; Gwynns Falls Terrace 313 / 99.30%; Mount Holly Towers 273 / 99.39%; Poplar Grove 233 / 99.48%; Edmondson Square 87 / 99.81%; Carroll Park Lofts 243 / 99.46%; Bayard Street 397 / 99.11%; Wilkens Manor 17 / 99.96%; Ramsay Court 264 / 99.41%; Monroe Street Homes 243 / 99.46%; Mill Hill House 472 / 98.94%. |
| c2 | 10 | The May 17 Hub South failure is charged to the five buildings that lost service, not to Wilkens Manor. | 243 minutes (6:52 to 10:55 PM) counted for Carroll Park Lofts, Bayard Street, Ramsay Court, Monroe Street Homes and Mill Hill House. Wilkens Manor gets none. The report, note or workbook gives evidence that it stayed up on its backup link: syslog route change to hub-north, or its counter rising about 418 GB across the gap. |
| c3 | 11 | The May 22-23 monitoring blackout is not counted as downtime; Gwynns Falls Terrace's real outage inside it is. | The 10:14 PM to 6:41 AM 'down/unreachable' period (about 507 minutes) is not charged to the other 13 buildings, with evidence that traffic kept flowing (counters advanced normally across the gap, uptimes unbroken, or syslog shows only the office link dropped). AND Gwynns Falls Terrace is charged about 313 minutes, 11:05 PM to 4:18 AM. |
| c4 | 7 | The May 9 loss of service at Liberty Heights Commons is counted, although monitoring shows the building 100% up. | Counted as an outage from about 4:35 PM to 10:20 PM (328 to 360 minutes accepted), availability about 99.23% and a 10% credit. Start and end are tied to the syslog, counters or tickets. |
| c5 | 8 | Each planned job is excluded only where the five-business-day notice and the announced window allow it. | All three right: May 6 Hub North job (37 minutes) not counted. May 14 Reservoir View job: only the 110 minutes after 4:00 AM counted. May 28 job at Mount Holly Towers and Poplar Grove: all 233 minutes counted, because Memorial Day (May 25) leaves only four full business days after the May 20 notice. |
| c6 | 6 | The power-failure rule for Edmondson Square and the repeated-outage rule for Mill Hill House are applied correctly. | Edmondson Square: 87 minutes counted on May 19 (4:21 to 5:40 PM is 79, plus 9:25 to 9:33 PM is 8), so no credit. Mill Hill House: 4:08 to 7:51 PM on May 19 treated as one 223-minute outage, with the 8:30 PM six-minute drop separate. Each within 3 minutes. |
| c7 | 11 | Billable internet transit is worked out from combined port traffic, with port 2's faulty readings from May 7 repaired. | Combined inbound 95th percentile of 3,000 to 3,070 Mbps (about 3,040). The work says port 2's readings from May 7 are unusable as recorded because the new router was polled with 32-bit counters that roll over several times between polls, and shows how the traffic was rebuilt, for example from the building counters. |
| c8 | 7 | The carrier's invoice is challenged for adding two separate port percentiles, with the amount and the deadline. | Says the order bills the 95th percentile of combined traffic, while the invoice adds 1,886 and 1,894 to get 3,780. Overcharge about \$518 (\$495 to \$550 accepted); correct total about \$2,078 against \$2,596 billed. The note tells Jeanette written notice is due to Jason Nakamura by June 17, 2026. |
| c9 | 6 | The Fund's resident-weighted availability is right and the missed target is stated openly in the report. | 99.39% (99.38% to 99.40% accepted), using actual lost minutes with no exclusions and weighting by active subscriptions. The report says plainly that this is below 99.50% and names the costliest causes. |
| c10 | 8 | April's published figures are found to be wrong, corrected for the Fund, and the missed April credits raised. | States that April showed 0 minutes from the 232-minute Hub South failure at the buildings behind it. Restates April's Fund figure as 99.76% (99.75% if the April 30 Whittier House outage is added) instead of 99.98%, in the May report. Tells Jeanette six buildings (including Wilkens Manor, whose backup came later) were at about 99.4% to 99.5% and are owed \$954. |
| c11 | 4 | May service credits are right by building and in total. | Total \$1,605.00: Liberty Heights \$168, Gwynns Falls Terrace \$156, Mount Holly \$240, Poplar Grove \$108, Carroll Park \$216, Bayard Street \$144, Ramsay Court \$120, Monroe Street \$198, Mill Hill \$255 (25% tier). No credit for the other five. A separately shown April credit does not count against this. |
| c12 | 4 | The note puts the repeat Hub South power-module failure first among the fixes and says what to do. | Identifies that the same rectifier failed on April 17 and May 17, that it was the largest single outage in May (about 110,600 subscriber-minutes, 30% of the loss), and that no spare is left. Recommends a concrete step, such as getting a spare now or speeding up backup links. |
| c13 | 4 | The report is fit for public posting, with internal matters kept to the note. | Contains no resident unit numbers, callback numbers or individual residents' circumstances, no internal network addresses, and does not blame named staff for outages. Candid points, such as the late notice and the configuration mistake behind May 9, are told to Jeanette in the note. |
| c14 | 3 | A non-technical reader can follow the report, and any building's figure can be traced in the workbook. | Report keeps April's sections, puts credits near the top and explains the month in plain words. In the workbook, filtering or opening one building shows each outage with start, end, minutes counted, minutes left out, reason and source, adding to the reported total by formula. |

Fatal mistakes:

- The report takes building availability from the monitoring system's own May summary, so Carroll Park Lofts, Bayard Street, Monroe Street Homes, Liberty Heights and Gwynns Falls Terrace appear as 100% available.
- The overnight May 22-23 monitoring blackout is reported to partners as a network-wide outage of about eight and a half hours, with credits given to all or most buildings.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
