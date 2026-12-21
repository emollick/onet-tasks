# Complete the third-quarter network and maintenance log

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Network and Computer Systems Administrators](../README.md) › demanding assignment for O\*NET task 1330

> **O\*NET task:** Maintain logs related to network functions, as well as maintenance and repair records.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Rebuild a quarter of network event, maintenance and equipment records from system evidence, calculate terminal availability for the transit authority, and brief the IT director. |
|:---|:---|
| Employer (invented) | Fort Point Harbor Lines, Inc., a passenger ferry operator, Boston, MA |
| To hand over | Excel workbook and memo of up to two pages (Word) |
| Time a person needs from scratch | **22 hours** (three estimates: 20, 22, 22) |
| Left for a person after the AI | **15 minutes**, so 98.9% of a person's time is saved (three judges: 15 minutes, 15 minutes, 15 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Lori Friedman, Director of IT, Fort Point Harbor Lines  
> **Date:** Tuesday, May 12, 2026, 8:40 AM  
> **Subject:** FW: Third quarter systems records, WT-2023-11
>
> This one is yours. Denise wants the Q3 records by Friday, and William left on April 24 with the log stopped at the Long Wharf upgrade in March. Finish it for the whole quarter, February 1 to April 30.
>
> I need two things by end of day Thursday:
>
> 1. **One Excel workbook (.xlsx)** that goes to Denise: the network event log, the maintenance and repair record, the equipment register as of April 30, and the availability statement for the four terminals with the working shown. Exhibit F says what each one has to contain. Start from William's workbook.
>
> 2. **A memo to me (.docx, two pages at most).** Give me availability at each terminal, what we owe the Authority, anything I should know before this goes out, and what is still open with an owner and a date.
>
> Everything William had is in the folder: syslog, the NMS exports, helpdesk tickets, his network mail folder, the service reports, the Quincy UPS log and the network drawing. Alejandra logged into the equipment last Tuesday and saved what she found.
>
> I told Shirley last week that Hull will miss and the other three are fine. She is briefing the board on Monday, so tell me plainly if that holds.
>
> Send me questions with the finished work, not before. I am in Portland until Thursday.
>
> Lori
>
> ---
>
> **From:** Denise Burke, Contract Compliance, Bay Communities Transit Authority  
> **To:** Lori Friedman  
> **Date:** Monday, May 11, 2026, 3:52 PM  
> **Subject:** Third quarter systems records, WT-2023-11
>
> Lori,
>
> The Exhibit F records for the third quarter (February 1 to April 30) are due Friday, May 15. Please send the event log, maintenance and repair record, equipment register and availability statement in one workbook.
>
> Two requests. Please state the source for each entry, since I will be sampling some of them against your system records. And please include the support for the April 3 outage at Quincy, which William asked us to exclude.
>
> Denise Burke

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Exhibit\_F\_Systems\_Records\_and\_Availability.pdf](inputs/Exhibit_F_Systems_Records_and_Availability.pdf) · PDF, 6 KB
- [Network\_Log\_ContractQ3\_WC.xlsx](inputs/Network_Log_ContractQ3_WC.xlsx) · Excel workbook, 10 KB
- [OPS-LOG1\_syslog\_20260131-20260502.log](inputs/OPS-LOG1_syslog_20260131-20260502.log) · log, 2.6 MB
- [QCY-UPS1\_event.txt](inputs/QCY-UPS1_event.txt) · text, 2 KB
- [as\_found\_2026-05-05.txt](inputs/as_found_2026-05-05.txt) · text, 10 KB
- [field\_service\_reports\_Feb-Apr2026.pdf](inputs/field_service_reports_Feb-Apr2026.pdf) · PDF, 7 KB
- [helpdesk\_tickets\_Feb-Apr2026.xlsx](inputs/helpdesk_tickets_Feb-Apr2026.xlsx) · Excel workbook, 15 KB
- [network\_overview\_rev7.pdf](inputs/network_overview_rev7.pdf) · PDF, 39 KB
- [nms\_alert\_history\_Feb-Apr2026.csv](inputs/nms_alert_history_Feb-Apr2026.csv) · CSV table, 16 KB
- [nms\_sysuptime\_4h\_Feb-Apr2026.csv](inputs/nms_sysuptime_4h_Feb-Apr2026.csv) · CSV table, 424 KB
- [wcarpenter\_network\_folder.mbox](inputs/wcarpenter_network_folder.mbox) · MBOX file, 18 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo\_Q3\_Systems\_Records\_WT-2023-11.docx](output/Memo_Q3_Systems_Records_WT-2023-11.docx) · Word document, 39 KB
- [WT-2023-11\_Q3\_Systems\_Records\_Feb-Apr2026.xlsx](output/WT-2023-11_Q3_Systems_Records_Feb-Apr2026.xlsx) · Excel workbook, 53 KB

Memo\_Q3\_Systems\_Records\_WT-2023-11.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_Q3_Systems_Records_WT-2023-11.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_Q3_Systems_Records_WT-2023-11.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Lori,
>
> The workbook for Denise and the memo to you are finished. What you told Shirley does not hold: Hull misses, and so does Quincy, by 0.01 of a point. We owe the Authority \$7,500. Shirley needs to hear this before she briefs the board on Monday.
>
> | Terminal | Availability | Standard 99.90% | Credit |
> |---|---|---|---|
> | Long Wharf | 99.97% | Met | \$0 |
> | Hingham | 99.99% | Met | \$0 |
> | Hull | 99.08% | Missed | \$6,750 |
> | Quincy | 99.89% | Missed | \$750 |
>
> **Quincy**
> - **April 3 counts against us.** William told Denise it was a power failure in her building, but the outage was a failed line card at Shawmut. The building lost power an hour later, after the network was back. The workbook includes the support Denise asked for, and it shows this, so sending it means withdrawing William's request.
> - **April 21 also counts.** The notice for our router upgrade reached Denise one Business Day short because of Patriots' Day. With valid notice, Quincy would have passed.
>
> **Other findings**
> - The March 24 Long Wharf upgrade did not hold, and the switch is back on its old software.
> - Hull had a 48-minute outage on April 12 that nobody logged. It looks like a power cut at the pier shed, but I have no utility report to confirm it.
> - The core switch never restarted on March 19, so William's main reason for the \$9,800 replacement falls away.
> - The dead Hull switch must reach Back Bay by May 22, or they will invoice us \$3,140.
>
> The owners and dates on the memo's open list are my proposals. The memo has no "From" line, so add one if you want it.
>
> **Questions for you**
> 1. Does any ticketing at Hingham use the pier-end Wi-Fi? That access point was dead from April 20 to 23. I assumed ticketing does not use it and did not count the time. If it does, Hingham drops to about 96.9% and adds \$23,250. Please settle this before the workbook goes to Denise on Friday.
> 2. What credit do our Shawmut terms give us for outages? The contract is not in the folder. Shawmut refused a credit for April 3 by blamining our power, and its own later notice contradicts that.
>
> Files are in output/:
> - WT-2023-11_Q3_Systems_Records_Feb-Apr2026.xlsx
> - Memo_Q3_Systems_Records_WT-2023-11.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **15 minutes**. The outage times, percentages and \$7,500 credit agree with the records I checked, and the memo is clear. One statement to the Authority about Hingham is unconfirmed and could add \$23,250, so check it before sending.
  - Ask Alejandra whether ticketing at Hingham used the pier-end Wi-Fi that was dead April 20 to 23, then confirm or correct the workbook's statement that ticketing was unaffected. (15 minutes)
- **15 minutes** (counts). The figures, reasoning and sources are sound, and it plainly corrects what Shirley was told. One unconfirmed statement about Hingham, worth \$23,250 if wrong, must be checked before the workbook goes to the Authority.
  - Ask Alejandra whether Hingham ticketing used the pier-end Wi-Fi that was dead April 20–23, then confirm or reword the workbook's flat statement that ticketing was unaffected. (15 minutes)
- **15 minutes**. The outage times, calculations and \$7,500 credit agree with the system records I checked. One statement to the Authority about Hingham is unconfirmed, and could add \$23,250, so it must be settled before sending.
  - Ask Alejandra whether Hingham ticketing used the pier-end Wi-Fi that was dead April 20 to 23, then confirm or correct the workbook's statement that ticketing was unaffected. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The workbook tells the Authority as fact that ticketing at Hingham was unaffected while a wireless unit was dead for three days. Nobody has confirmed this. It should be marked unconfirmed, because being wrong would add a \$23,250 credit. *(fact or figure)*

Slips that would do no harm:

1. The equipment register says uptime readings prove that every device marked "Confirmed" had not restarted since April 30. No uptime was captured for the two firewalls, so that proof is missing for them, though their listed versions are probably right. *(fact or figure)*
2. The covering message has a typing error: "by blamining our power" should read "by blaming our power". *(wording)*

The verdict: The availability figures and the \$7,500 credit are right and well sourced, and the memo says plainly that Quincy misses too. One fix before sending: the workbook states as fact that Hingham ticketing was unaffected by a Wi-Fi failure, which nobody has confirmed.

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
| What it does best | It proves Quincy also misses, traces the April 3 outage to the carrier, and backs each logged event with a quoted system record. | It catches that Quincy also misses, by 0.01 point, and proves the April 3 outage was the carrier's fault using the UPS clock error. | It proves from clocks, notices and logs that Quincy also misses, and tells Lori plainly that her statement to Shirley is wrong. |
| What holds it back | The workbook tells the Authority that Hingham ticketing was unaffected by the dead wireless unit, though nobody has confirmed it. | The workbook tells the Authority that Hingham ticketing was unaffected by the dead wireless unit, though nobody has confirmed it. | The workbook tells the Authority that Hingham ticketing was unaffected by the dead access point, though nobody has confirmed it. |
| Why this grade | It gets the availability figures and the \$7,500 credit right and finds errors most people would miss. The one unconfirmed Hingham statement is flagged to Lori, with its cost, to settle before sending. | It corrects what the board was about to hear, sources every entry and finds traps most administrators would miss. The one unconfirmed Hingham claim is flagged to Lori, with its cost, to settle before sending. | It catches traps most would miss: the slow UPS clock, the holiday-shortened notice, the unlogged Hull outage and the failed upgrade. The one unconfirmed Hingham claim is flagged to Lori to settle before sending. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt every outage from syslog (UTC to local time, F-2(c) ten-minute joins, F-2(d) two-minute rule): Long Wharf 33 counted/6 excluded, Hingham 8/7, Hull 1,175/7, Quincy 140/46. All match.
- Recomputed M (128,100 min with the March 8 clock change), availability (99.97, 99.99, 99.08, 99.89) and credits (\$6,750 + \$750 = \$7,500). All match, and the formulas trace correctly.
- Recounted the F-3 notice days, including Presidents' Day and Patriots' Day: 5, 6, 0, 6, 7 and 4 Business Days. All match.
- Checked the April 3 Quincy finding against syslog, the UPS log, the tickets and Shawmut's April 9 notice. The UPS clock offset and the line-card cause both hold.
- Matched every cited syslog line number, NMS alert and ticket to the inputs. Syslog copies are exact and local times are correct.
- Checked the March 19 core switch counter rollover (11:21:39), the March 24 rollback and the April 12 Hull cold start from the uptime export and as-found capture. All hold.
- Compared the equipment register and maintenance record with the as-found capture, service reports and tickets. Serials, tags, versions and parts are correct.
- Checked the memo counts: 18 added events, 19 configuration sessions, 137 failed logins from 48 addresses, 30 NMS warnings, the 134-minute Quincy threshold and the 99.93% and 96.9%/\$23,250 what-ifs. All correct.
- Looked at the memo page images and the Event Log, Maintenance, Register, Availability and Hull-storm page images. The memo is two pages and the pages viewed are readable.
- Compared what the workbook tells the Authority about the Hingham access point with what the memo tells Lori. They do not agree.

Inspector 2:

- Rebuilt every outage at the four terminals from syslog (OSPF, link, VLAN, tunnel and restart messages). All start and end times match the workbook, including the ten-minute joining and the under-two-minute rule.
- Recalculated M = 128,100 (one hour lost on March 8), E and D. Got Long Wharf 99.97, Hingham 99.99, Hull 99.08 and Quincy 99.89, with credits of \$6,750 + \$750 = \$7,500. All match.
- Counted Business Days for all six notices with Presidents' Day and Patriots' Day. April 21 has four, February 26 has none and the rest have five or more. All match.
- Checked April 3 at Quincy against syslog, the UPS log, tickets and the Shawmut notice. The UPS clock runs one hour behind, and the outage was the carrier's line card. Correct.
- Checked the 'core reboot' of March 19. It was the 497-day counter rollover, and the device uptime and message numbering confirm there was no restart. Correct.
- Checked the Long Wharf rollback, the unlogged April 12 Hull outage and the April 30 cut-off at midnight. Correct.
- Compared the register with the May 5 capture for serials, software, modules, power supplies, FPL-0147 at Hull and the RMA spare. It matches.
- Compared the maintenance record with service reports, tickets and change records. It matches.
- Compared the single-line syslog quotations on Source Records with the log file. No differences.
- Checked the memo's side figures: 19 config sessions, 137 failed logins from 48 addresses, 30 NMS warnings, 134-minute pass mark, 99.93% with valid notice, \$23,250 for Hingham and about 330 minutes saved by LTE. All hold.
- Viewed the memo pages and most of the workbook pages. The memo is two pages, and nothing is cut off or unreadable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. BASIS. Exhibit F: times in local time with seconds dropped; duration is the difference; drops less than 10 minutes apart are merged; anything then under 2 minutes is not counted. Syslog stamps are UTC: subtract 5 hours before March 8 and 4 hours after. Minutes in the quarter M = 89 x 1,440 - 60 = 128,100.
   - The work **agrees**
2. LONG WHARF. Excluded: Mar 24 01:13-01:19 (6). Counted: Mar 24 03:10-03:17 (7); Apr 16 10:05-10:31 fiber jumper (26). D = 33, E = 6. 99.9742 = 99.97%. Meets the standard.
   - The work **agrees**
3. HINGHAM. Excluded: Apr 14 01:11-01:18 switch upgrade (7). Counted: Mar 11 07:18-07:26 router crash (8). Logged, not counted: about 1 minute each on Apr 21 (00:41-00:42) and Apr 27 (13:02-13:03) before LTE took over. D = 8, E = 7. 99.9938 = 99.99%. Meets the standard.
   - The work **agrees**
4. HULL. Excluded: Apr 14 01:11-01:18 (7). Counted: Feb 22-23 storm, six outages (184); Feb 26 10:22-11:07 radio realignment, notice only the day before (45); Mar 6 05:52-14:36 switch failure (524); Mar 11 07:18-07:26 (8); Apr 12 02:17-03:05 (48); Apr 21 00:41-01:33 (52); Apr 27 13:02-17:46 (284); Apr 30 23:31-24:00, the part of a longer outage that falls in the quarter (29). D = 1,174, E = 7. 99.0835 = 99.08%. Short by 0.82, so 9 steps x \$750 = \$6,750.
   - The work **agrees**
5. QUINCY. Excluded: Feb 4 02:12-02:58 carrier work, exactly five business days of notice (46). Counted: Apr 3 14:01-14:48 (47); Apr 11 21:58-22:39 (41); Apr 21 00:41-01:33 (52). D = 140, E = 46. 99.8907 = 99.89%. Short by 0.01, so 1 step = \$750.
   - The work **agrees**
6. TOTAL CREDIT \$7,500.
   - The work **agrees**
7. COMMON WRONG RESULTS. Quincy 99.93% (April 3 or April 21 excluded), 99.97% (both excluded), 99.51% (NMS duration used for April 11). Hull 99.12% (April 12 missed or April 21 excluded). Hingham 99.73% (LTE ignored).
   - The work **agrees**
8. EVENTS WITH NO COUNTED DOWNTIME THAT BELONG IN THE LOG. Feb 10 kiosk port shut off at Hingham; Feb 17 firewall upgrade; Feb 18, Mar 26 and Apr 3 short power losses at Quincy carried by the UPS; Mar 2-3 core power supply; Mar 13 firewall failover; Mar 19 false reboot alert; Mar 30 09:12-10:05 Charlestown circuit outage (53 min, not a covered terminal); Apr 11-12 NMS gap; Apr 15-17 false "down" alert on HNG-SW1 after the SNMPv3 change; Apr 20-23 HNG-AP2 failure. Charlestown was also down with the Apr 21 work. Missing one or two of these small items should not cost points beyond those stated.
   - The work **agrees**
9. REGISTER AT APRIL 30, CHANGES FROM WILLIAM'S. OPS-RTR1 17.12.04a plus module FOC29417TQ3; LW-SW1 17.09.04a; HNG-SW1 17.12.04; HUL-SW1 = FPL-0147, JAE25481R6K, 17.06.05; HNG-AP2 = FJC2903M1TA; JAE30061QDX is an untagged spare at Charlestown; JAE2533110F is a failed unit awaiting return. William's handover note that all the 9200L switches except Quincy run 17.12.04 is wrong for Long Wharf and Hull.
   - The work **agrees**
10. ACCEPTABLE ALTERNATIVES. Event times within 2 minutes. The Mar 6 Hull end time may be 14:31 to 14:38: the port came up at 14:21 but the spare had no configuration, so 14:21 is not restoration. Hull then stays at 99.08 or 99.09 and the credit is unchanged. March 17 (Evacuation Day, a Suffolk County holiday) may be left out of the March 24 notice count, and the notice is still valid. A worker may present Denise's discretion on April 21 as something to ask for, provided the figures sent count the time. Owners and dates for open items are the worker's choice if sensible. Layout, sheet names and how corrections are shown are free.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Quincy, April 3. The carrier email, William's email and a first reading of QCY-UPS1\_event.txt all blame site power, which would exclude the outage. The UPS clock does not follow daylight saving, so its event happened an hour later than it appears. A later bulk carrier notice in the mail folder admits a router failure. A professional lines up the clocks, counts the 47 minutes and withdraws the claim.
- Long Wharf upgrade, March 24. The ticket and log say complete. On this switch family an activated image that is not committed is undone automatically after 120 minutes by default. Syslog shows "install activate" but never "install commit" (compare HNG-SW1 on April 14), a second link drop at 03:10, and the as-found file shows 17.09.04a. The second outage is outside the notified window.
- Core switch, March 19. The NMS raised "Device rebooted" because sysUpTime is a 32-bit count of hundredths of a second that returns to zero after 497.1 days. The 4-hour samples show 4,293,757,600 and then 230,304. There was no restart, and other devices logged no link loss.
- NMS gap, April 11 to 12. The monitoring server was down from about 22:05 to 06:44. It makes a 41-minute Quincy outage look like 8 h 45 min and hides a 48-minute Hull outage. Syslog is on a separate box and holds the true times.
- Short notice, April 21. Exhibit F needs five business days, excluding Massachusetts holidays. Patriots' Day (the third Monday in April, April 20 in 2026) leaves only four. This alone moves Quincy from 99.93% to 99.89%.
- Hull switch. William recorded the RMA unit as installed, but it arrived six days after the repair. The service report gives the tag of the spare that was fitted, the old register gives its serial number, and the as-found capture confirms it. The failed unit was never sent back.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | April 3 Quincy outage is counted as downtime, with the carrier named as the cause. | Log shows Quincy down 14:01 to 14:48 on April 3 (47 min), counted, not excluded. Cause is the Shawmut aggregation router BRT-AGG-02 (notice NE-26-0417, April 9, lists circuit SFN-EL-104417). The claim of a power failure is rejected, using at least one more fact: kiosks were still powered at 14:12 (HD-20587), or the lights failed only at about 15:02 to 15:06 (HD-20589), or the router never restarted. |
| c2 | 6 | The Quincy UPS clock is shown to run one hour behind local time after March 8. | States that the UPS log stays on standard time (no daylight saving), so its 14:02 to 14:09 entry on April 3 is really 15:02 to 15:09, after the circuit was back. Proved by at least one match: QCY-SW1 wall-powered ports drop at 15:02 (syslog 19:02Z); battery change logged 09:31 against 10:31 on the service report; or the May 5 login logged 08:31 against 09:31. |
| c3 | 8 | Long Wharf upgrade is recorded as rolled back, with the 03:10 outage counted. | Records that LW-SW1 was activated but never committed, so the switch reverted by itself about two hours later and runs 17.09.04a, not 17.12.04. Two outages on March 24: 01:13 to 01:19 (6 min, excluded) and 03:10 to 03:17 (7 min, counted because it is after the 03:00 window end). Names the missing commit or the automatic abort timer as the reason. |
| c4 | 7 | The March 19 "core reboot" is recorded as a false alarm with no downtime. | States that OPS-CORE1 did not restart: its 32-bit sysUpTime counter passed its maximum (about 497 days, 4,294,967,295) and went back to zero. Supports this with the as-found uptime of 1 year 25 weeks or the lack of any restart or link-down message. Zero downtime at every terminal. Says the \$9,800 replacement request (HD-20533) has lost its basis. |
| c5 | 7 | April 11 Quincy outage is 41 minutes, not the 8 h 45 min shown by the NMS. | Quincy down 21:58 to 22:39 on April 11 (41 min, counted), taken from syslog (01:58Z to 02:39Z on April 12). Explains that the NMS was off from about 22:05 to 06:44, so its 06:45 clear time is not the restoration time. |
| c6 | 7 | The unreported Hull outage in the early hours of April 12 is found and counted. | Logs Hull down 02:17 to 03:05 on April 12 (48 min, counted), which has no NMS down alert. Cause given as probable loss of power at Hull, marked as probable or unconfirmed (switch and radio both restarted, "Power Failure or Unknown", blinking clock in HD-20604). Not excluded, since Hull power is the Operator's responsibility. |
| c7 | 7 | April 21 router work is counted as downtime because notice was one business day short. | Hull and Quincy 00:41 to 01:33 (52 min each) counted, not excluded. Reason: notice received Monday April 13 gives only four business days (April 14, 15, 16, 17), because Monday April 20 is Patriots' Day, a Massachusetts legal holiday. |
| c8 | 9 | Availability and credit are right for all four terminals. | Long Wharf 99.97%, Hingham 99.99%, Hull 99.08% (99.07 to 99.09 accepted), Quincy 99.89%. Hull credit \$6,750, Quincy credit \$750, total \$7,500. Working uses 128,100 minutes in the quarter (89 days less the hour lost on March 8). |
| c9 | 6 | February 22 to 23 Hull radio drops are grouped into the correct outages. | Six counted outages totalling 184 minutes: 22:31 to 22:58 (27), 00:12 to 00:50 (38), 02:05 to 02:11 (6), 02:25 to 03:33 (68), 06:40 to 07:21 (41), 11:08 to 11:12 (4). Three drops under two minutes (21:47, 05:02, 09:15) are logged but not counted. |
| c10 | 7 | The switch now at Hull is correctly identified, and all three switches are accounted for. | Register shows Hull running the former spare: tag FPL-0147, S/N JAE25481R6K, software 17.06.05. The RMA unit JAE30061QDX is a sealed, untagged spare at Charlestown. The failed unit JAE2533110F is still at Charlestown and must be returned by May 22 or cost \$3,140. |
| c11 | 6 | April 27 fiber cut and April 21 work: Hull is counted down, Hingham stays available on LTE. | April 27: Hull down 13:02 to 17:46 (284 min, counted). Hingham had about a one-minute interruption, then ran on LTE, so it is logged but has no counted downtime. April 21: Hingham is treated the same way. Each is one event in the log with several sites affected. |
| c12 | 7 | Late and corrected entries are openly marked, and William's original entries can still be seen. | Entries made in May 2026 are marked as late or reconstructed, with the entry date or preparer and the source, and none carries William's initials as if he wrote it. Changed entries (at least March 11, March 19 and March 24) show both the original and the correction. March 11 is corrected from 11:18 to 07:18 because William copied UTC. |
| c13 | 7 | Maintenance record and register include the work William never entered. | Adds at least six of these seven: UPS battery April 8 (RBC133, \$412 optional); NMS host patch April 11; HNG-SW1 to 17.12.04 April 14; SNMPv3 change April 15 to 17; Long Wharf fiber jumper April 16; OPS-RTR1 to 17.12.04a with module FOC29417TQ3 April 21; HNG-AP2 replaced by FJC2903M1TA April 23. Register agrees for HNG-SW1, OPS-RTR1 and HNG-AP2. |
| c14 | 8 | The memo tells Lori what has to be corrected with other people, and what is open. | Says near the top that Quincy also misses (99.89% against 99.90%), so what Shirley was told is wrong and must be fixed before Monday's board briefing. Says William's April 6 exclusion claim to Denise must be withdrawn. Lists open items with owner and date, including redoing the Long Wharf upgrade, returning the failed switch by May 22, and one of: reopen Shawmut ticket 772018, close the core replacement ticket. |

Fatal mistakes:

- Entries are invented, or reconstructed entries are passed off as written by William at the time.
- There is no usable workbook, or it gives no availability figure for one or more of the four terminals.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
