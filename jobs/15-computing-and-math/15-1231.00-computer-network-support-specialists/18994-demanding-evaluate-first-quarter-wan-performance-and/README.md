# Evaluate first-quarter WAN performance and disaster readiness

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Support Specialists](../README.md) › demanding assignment for O\*NET task 18994

> **O\*NET task:** Evaluate local area network (LAN) or wide area network (WAN) performance data to ensure sufficient availability or speed, to identify network problems, or for disaster recovery purposes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Judge a cold-storage company's first-quarter network data, claim carrier credits, explain scanner freezes, test disaster readiness and recommend what to buy. |
|:---|:---|
| Employer (invented) | Corriente Cold Storage Co., Los Angeles, CA |
| To hand over | Excel workbook with the working, and a Word memo of at most two pages |
| Time a person needs from scratch | **22 hours** (three estimates: 22, 22, 24) |
| Left for a person after the AI | **24 minutes**, so 98.2% of a person's time is saved (three judges: 22 minutes, 24 minutes, 24 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#wan-review** | Corriente Cold Storage Co. | Tuesday, April 14, 2026
>
> **Kavita Daniels** (Director of IT), 8:02 AM  
> The Q1 WAN evaluation is yours. Emeka is on leave from this morning and can't be reached. Everything he pulled is in the folder, with the Westline contract, their quote and the DR plan.
>
> **Kavita Daniels**, 8:06 AM  
> Four questions. I want an answer to each, with the number behind it.
>
> 1. **Westline.** Availability for each of the five Westline ports, for January, February and March, calculated the way the contract calculates it. Then the credits we can still claim, outage by outage, in a form I can send as our claim. They will check every minute.
> 2. **Ontario.** Jerry's scanners keep freezing. Westline says buy a bigger port. What is causing it, and would their upgrade fix it?
> 3. **Dallas.** If we lose the Vernon data room at 6 a.m. on a weekday in a peak week, does Dallas carry the company, and do we meet the DR plan? Sharon has to sign or refuse the insurer statement in section 8, so go through its three points.
> 4. **What to buy.** I have up to \$1,900 a month of new recurring spend. One-time charges come out of another budget. The options are on quote Q-88213 and the last tab of the circuit inventory. The Westline quote runs out Friday at 5.
>
> **Kavita Daniels**, 8:11 AM  
> Hand over two files:
> - An Excel workbook with the working. I need to trace any figure in the memo back to the source file and row or time it came from. Live formulas where there is a calculation.
> - A Word memo, two pages at most, to Richard Esposito, from me. He will decide from the memo alone.
>
> Pacific time throughout. Don't round until the end.
>
> **Richard Esposito** (COO), 8:19 AM  
> I run warehouses, not networks. Tell me what to sign, what not to sign, what it costs and what happens if I do nothing. No "it depends."
>
> **Kavita Daniels**, 8:21 AM  
> Also list anything we should fix ourselves that costs nothing. Both files to me by noon Thursday.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DR\_plan\_v3.2\_network\_sections.docx](inputs/DR_plan_v3.2_network_sections.docx) · Word document, 37 KB
- [WAN\_circuit\_inventory.xlsx](inputs/WAN_circuit_inventory.xlsx) · Excel workbook, 9 KB
- [Westline\_MSA\_WCS-2291\_Schedule\_ETH-4.pdf](inputs/Westline_MSA_WCS-2291_Schedule_ETH-4.pdf) · PDF, 8 KB
- [Westline\_Quote\_Q-88213.pdf](inputs/Westline_Quote_Q-88213.pdf) · PDF, 3 KB
- [Westline\_tickets\_and\_notices\_Q1.xlsx](inputs/Westline_tickets_and_notices_Q1.xlsx) · Excel workbook, 8 KB
- [device\_captures\_2026-03-25.txt](inputs/device_captures_2026-03-25.txt) · text, 4 KB
- [mail\_export\_WAN\_review.mbox](inputs/mail_export_WAN_review.mbox) · MBOX file, 7 KB
- [nms\_reachability\_hourly\_Q1.csv](inputs/nms_reachability_hourly_Q1.csv) · CSV table, 610 KB
- [replication\_journal\_Q1.csv](inputs/replication_journal_Q1.csv) · CSV table, 461 KB
- [router\_syslog\_Q1.log](inputs/router_syslog_Q1.log) · log, 307 KB
- [snmp\_counters\_week\_2026-03-23.csv](inputs/snmp_counters_week_2026-03-23.csv) · CSV table, 1.6 MB
- [ver\_wan\_egress\_to\_ONT\_iograph.csv](inputs/ver_wan_egress_to_ONT_iograph.csv) · CSV table, 99 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Corriente\_WAN\_Q1\_2026\_memo.docx](output/Corriente_WAN_Q1_2026_memo.docx) · Word document, 95 KB
- [Corriente\_WAN\_Q1\_2026\_workbook.xlsx](output/Corriente_WAN_Q1_2026_workbook.xlsx) · Excel workbook, 2.7 MB

Corriente\_WAN\_Q1\_2026\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Corriente_WAN_Q1_2026_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Corriente_WAN_Q1_2026_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Kavita,
>
> The Excel workbook and the two-page memo to Richard are ready. The memo tells him to buy two things, \$1,840 a month and \$3,150 one time, and not to sign Westline's order form as printed.
>
> 1. **Westline: claim \$1,892.50 for six outages.** Seven of the 15 port-months missed 99.95%. February's \$981.50 must reach Westline by April 29 and March's \$911.00 by May 30. January's \$126 for Ontario expired April 1.
> 2. **Ontario: our own label-image copy is the cause.** It bursts at 472 Mbps into a 100 Mbps port every 30 seconds. At 300 Mbps, all 20 recorded bursts would still lose data; that part is modeled from the contract's burst limit. Slowing the copy is free.
> 3. **Dallas: it can't carry a peak week, and we don't meet the DR plan.** It needs 287 Mbps at 6:30 a.m. and has 200. Emeka's 115 came from an old counter that rolls over. All three insurer points are untrue as worded, so Sharon should refuse. Replacement wording is on the Insurer tab.
> 4. **Buy: Dallas to 500 Mbps (item B2) and the Highpoint microwave link.** This leaves \$60 a month under your limit, before taxes.
>
> **Before Friday at 5**
> - **Clause 4.3 of the quote cancels every unposted credit and our free exit from the Ontario contract.** The exit right runs to Sunday, April 26. Sending the claim first does not protect either one. Get the clause struck and initialed by both sides, or let the quote lapse.
> - **Check three things the folder doesn't answer:**
>   - whether your \$1,900 includes taxes
>   - whether the Vernon roof needs a landlord's consent
>   - whether the Dallas colocation contract runs to mid-2029, as the new Dallas term would
>
> **Sending the claim**
> - Date and sign the Claim tab, then send it with the Claim logs tab and the full router log. Without the logs, Ontario in March falls from \$630 to \$126.
> - Westline may ask about an optic inserted in our Ontario router at 10:01 a.m. on March 12. I left that line in. Their own ticket says their port stayed shut until that afternoon.
>
> **Free fixes**
> - The full list, with suggested owners, is on the Free fixes tab. Nathan can do the first two this week without Emeka: slow the label copy, and change the replication setting.
> - The router policy there is a draft and needs review before anyone uses it.
>
> To trace a memo figure, start at the Memo trace tab.
>
> Files are in output/:
> - Corriente_WAN_Q1_2026_workbook.xlsx
> - Corriente_WAN_Q1_2026_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **22 minutes**. The credit claim, scanner diagnosis, Dallas sizing and purchase advice are sound and usable. But the replacement insurer wording is untrue, and two memo statements would mislead the executive deciding from it. All are short text corrections.
  - Correct the draft insurer wording and its evidence note: the February 19 daytime cable cut left the Dallas copy about 213 minutes behind, not only weeknight evenings up to 96. (10 minutes)
  - In the memo and the workbook's insurer tab, say the 15-minute data-loss promise also needs the separate Highpoint link, due about May 15, not just the free setting change. (7 minutes)
  - Change the memo's claim that the February 19 cut stopped every site: it cut off the three remote sites, while Vernon kept working. Match the workbook notes. (5 minutes)
- **24 minutes** (counts). The credit claim, scanner diagnosis, Dallas sizing and purchase advice are sound and traceable. But the replacement insurer wording is untrue on one point, and the memo misstates two facts the COO will rely on. All are quick text corrections.
  - Correct the draft insurer wording so it also says a cable cut can stop copying to Dallas at any hour, as on February 19, when it fell 213 minutes behind. (10 minutes)
  - Change the memo and Insurer tab to say the 15-minute data-loss promise also needs the separate Highpoint link working, not only the free setting change. (8 minutes)
  - Correct the claim that the February 19 cut stopped every site: it cut off the three remote sites, while Vernon kept reaching its servers. (6 minutes)
- **24 minutes**. The credit claim, Ontario diagnosis, Dallas sizing and purchases are sound and usable. But the insurer wording is untrue as drafted, and the memo misstates what fixes data loss and who the February cut stopped.
  - Correct the replacement insurer wording and its evidence note: the February 19 daytime cable cut also left the Dallas copy about 213 minutes behind, not just weeknight evenings. (10 minutes)
  - Change the memo and insurer tab to say the 15-minute data-loss promise also needs the separate Highpoint link working, not only the free setting change. (8 minutes)
  - Correct the memo's claim that the February 19 cut stopped every site: it cut off the three remote sites, while Vernon kept reaching its servers. Fix matching workbook lines. (6 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The replacement wording for the insurer says data loss exceeds 15 minutes only on weeknight evenings, 96 minutes at worst. On February 19 a daytime cable cut left the Dallas copy about 213 minutes behind, so the insurer would receive a false statement. *(fact or figure)*
2. The memo says the 15-minute data-loss promise becomes true after a free setting change and two clean weeks. A cut to the shared cable stops copying whatever the setting, so it also needs the separate Highpoint link, due about May 15. *(reasoning or advice)*
3. The memo says the February 19 cable cut stopped every site. It cut off the three remote sites; Vernon, the largest with 142 people, reaches its servers over its own building network. This overstates the case for the \$690-a-month link. *(fact or figure)*

Slips that would do no harm:

1. The memo says copying data back to Vernon would take 6.0 days. That assumes the replication setting is raised first; at today's setting the workbook itself shows about 11 days. Either way the 5-day target is missed. *(fact or figure)*

The verdict: The credit claim, Ontario diagnosis, Dallas sizing and purchase advice are correct and easy to trace. The insurer section is unsafe: its draft wording hides a 213-minute data lag on February 19, and it says a free setting alone cures the problem.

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
| What it does best | It finds the real causes behind misleading records, catches the contract clause that would wipe out the credits, and gives clear sign-or-don't-sign decisions. | It gets all four answers right, including a send-ready claim, the hidden Dallas shortfall and the quote clause that would cancel the credits. | It finds the traps that decide the money: the rolled-over traffic counter, the label-copy bursts, the shared cable and the quote clause that cancels credits. |
| What holds it back | The replacement insurer wording leaves out the February 19 daytime cable cut, when Dallas fell 213 minutes behind, so it must be corrected before sending. | The draft wording for the insurer leaves out the 213-minute data lag on February 19, so it would be untrue if sent unchanged. | The draft insurer wording limits data loss to weeknight evenings, though its own workbook records 213 minutes during the February 19 daytime cable cut. |
| Why this grade | All four questions get correct, traceable answers and sound buying advice, including traps most professionals would miss. The draft insurer wording needs one correction before use, but the main advice to refuse the statement is right. | The claim, the cause of the freezes, the Dallas sizing and the purchases are right and traceable, where most professionals would miss a trap or two. The insurer draft needs one correction, but the advice to refuse stands. | All four questions get correct, traceable answers, a claim ready to send and a clear decision table. Most professionals would miss at least one hidden trap. The insurer draft needs one correction before Sharon uses it. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 15 port-month availabilities from router\_syslog\_Q1.log, tickets, notices and contract rules (time zones, DST, 10-day notice, overrun): all match
- Recalculated credits by tier: \$1,892.50 claimable, January \$126 expired April 1, deadlines April 29 and May 30: all match
- Section 7 exit right: 3 Ontario outages over 60 minutes in 57 days, notice by April 26, exit fee \$9,828: correct
- Westline's 99.90% and \$1,046.50 rebuilt from its chargeable minutes: correct
- Ontario: 472 Mbps bursts, 20 bursts, 42 Mbps busiest five minutes, loss from near 0 to 0.96%, 14/3/1 split of Jerry's list: consistent with the files
- Dallas: unwrapped the 32-bit counter and subtracted replication: 286.8 Mbps peak on Mar 24 at 6:30 a.m., over 200 from 5:10 to 7:25, 176 after 10 a.m.: match
- Replication: rebuilt data age from the journal: 4.1 min average, 61 of 61 working weeknights over 15 min, 96 min worst weeknight: match. February 19 daytime reached 213 min
- Failback: 6.0 days matches the Monday-Friday spare capacity on 200 Mbps; at today's 57 Mbps replication ceiling it is 11.1 days
- Purchase arithmetic and dates: \$1,840, \$3,150, \$69,390, \$60 left, May 15 and June 1: correct
- Checked the Insurer tab replacement wording against the replication journal: point 2 is false
- Looked at the memo pages and workbook page images: memo is two pages and readable, no formula errors found

Inspector 2:

- Rebuilt all 15 port-month availabilities from the router log, tickets, notice windows and the March 8 clock change: all match. Seven misses, \$1,892.50 claimable, \$126 lapsed.
- Compared every line on the Claim logs tab with router\_syslog\_Q1.log: identical text and line numbers. Ticket times convert correctly from Central to Pacific.
- Checked claim deadlines (April 29, May 30), the Ontario exit right (57 days, April 26, \$9,828), the \$177 missed credit and Westline's \$1,046.50: all correct.
- Re-ran the Ontario capture: 472 Mbps bursts, 20 in ten minutes, all 20 still lose data at 300 Mbps and none at 500. Busiest five minutes is 41.5 Mbps. Correct.
- Rebuilt the core switch 32-bit counter rollovers from packet counts: peak 316 Mbps from the servers on March 24 at 6:30 a.m. The 287 Mbps Dallas need and the first-day 176 follow. Correct.
- Recomputed replication age for every 15-minute interval: average 4.1 minutes, all 61 working weeknights over 15, weeknight worst 96 minutes. The quarter's worst is 213 minutes, on February 19 in the daytime.
- Simulated replication at the proposed 150 Mbps limit: no backlog builds when a path to Dallas exists.
- Checked purchase sums, the \$1,900 limit, the three-year cost and the delivery dates: \$1,840, \$3,150, \$69,390, May 15 and June 1 are correct.
- Viewed the memo pages and the printed Claim and Claim logs pages: two-page memo, readable, nothing overlapping. No error values in the workbook.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CREDITS. Log times are UTC; Pacific is UTC-8 before 8 March and UTC-7 after. Minutes in month: Jan and Mar 44,640, Feb 40,320. (1) ONT 14 Jan 9:12:09 to 11:47:31 a.m., TT-604771, 155.37 min, 99.652%, 10% = \$126, lapsed because requests were due 1 April. (2) WIL 5 Feb 1:04:02 to 4:14:18 a.m., TT-606233, 190.27 min, 99.528%, 10% of \$1,180 = \$118. Adding the unticketed 23 minutes of 11 Feb would wrongly tip it to 25%. (3) VER 19 Feb 10:26:14 a.m. to 2:02:20 p.m., TT-607254, 216.10 min, 99.464%, 25% of \$2,950 = \$737.50. (4) ONT 24 Feb 2:40:33 to 4:05:49 a.m., TT-607588, 85.27 min, 99.789%, 10% = \$126. (5) DAL 8 Mar, TT-608349, down 06:30:07 to 11:05:22 UTC; the window ended at 4:00 a.m. Central daylight time = 09:00 UTC (1:00 a.m. Pacific standard time, since Pacific clocks had not yet changed) to 4:05:22 a.m. Pacific daylight time, leaving 125.37 min, 99.719%, 10% of \$2,240 = \$224. (6) ONT 12 Mar 7:52:17 a.m. to 5:06:41 p.m., TT-608640 and TT-608702, 554.40 min, 98.758%, 50% of \$1,260 = \$630. (7) COM 26 Mar 3:05:20 to 3:40:31 p.m., TT-609467, 35.18 min, 99.921%, 5% of \$1,140 = \$57. Feb \$981.50 + Mar \$911.00 = \$1,892.50. No credit is due for Ontario packet loss: contract 5.2 excludes traffic discarded under 1.3.
   - The work **agrees**
2. ONTARIO. Capture: average 34.2 Mbps, about 20 bursts 30 s apart, peak 472 Mbps. Token-bucket calculation on the 100 ms bins using the contract burst size: 7.2% of bytes discarded at 100 Mbps, 2.0% at 300 Mbps, 0% at 500 Mbps. Loss on NMS in job hours: 0.005% before 9 February, 0.97% after; the router's own probe shows 291 of 30,000 lost Vernon-to-Ontario and 0 the other way. Shaping at 95 Mbps removes the discards but a burst of about 11 MB takes up to 0.94 s to drain, so scanners need priority. Of Jerry's 18 entries, 14 fall in copy-job hours, 3 (freezer 3, after 7 p.m.) are not a WAN matter, and 12 March is the day on the cable backup. The 12 March entry was slowness, not freezing.
   - The work **agrees**
3. DALLAS. Corrected server output peaks at 316 Mbps (naive figure 115). Less replication (about 26 to 33 Mbps in the early morning), demand peaks at 287 Mbps at about 6:25 a.m. on Tuesday 24 March; weekday 6 to 7 a.m. average 257; above 200 Mbps for more than two hours every weekday morning. About 203 of the peak is Vernon's own floors. The three branches together peak at only about 87. That is 143% of 200 Mbps, 96% of 300, 57% of 500. The five-day reseed of 6.8 TB needs 126 Mbps on top: 413 Mbps, which only 500 can hold. Usual practice plans for peaks of no more than 70 to 80% of a circuit.
   - The work **agrees**
4. REPLICATION. 262,144 bytes x 8 / 0.036 s = 58.3 Mbps ceiling; observed 56.7. Evening journal writing reaches about 107 Mbps. Re-running the journal at higher rates, about 95 Mbps holds every ordinary night under 15 minutes (worst 11.5; 90 gives 17.9). 126 Mbps needs a window of about 554 KB, so 1,024 KB in one session (233 Mbps ceiling) or 4 sessions of 256 KB; cap the rate below 200 Mbps until Dallas is upgraded. At today's rate the reseed would take about 10.8 days. Lag means the age of the oldest unsent write; backlog divided by send rate gives a similar size and is acceptable. Ordinary nights peak at 49 to 96 minutes; 19 February about 213 to 216. Lag is over 15 minutes about 8% of the quarter (about 178 hours).
   - The work **agrees**
5. INSURER. (1) No: servers start in 2 h 50 min, but the port cannot carry peak load. (2) No: weeknight evenings fail. (3) No: one shared cable. All three could become yes after the purchases, the free settings and a retest under load.
   - The work **agrees**
6. PURCHASE. B2 \$1,150 + HP-2608 \$690 = \$1,840 a month, one-time \$750 + \$2,400 = \$3,150. Acceptable alternatives: if Westline will not strike clause 4.3 by Friday, either letting the quote lapse and renegotiating, or signing B2 knowingly at a cost of \$1,892.50 and the Ontario right, is sound if argued and one is chosen. Ontario termination need not be recommended; using the right as leverage before 26 April is enough. Dropping Palo Verde is not possible without its term running to November 2027. FREE FIXES: shaping and scanner priority at Vernon and Dallas; replication window or sessions; move the core switch to 64-bit counters; monitor circuit state, not only site reachability; correct the 'diverse' entry; open a ticket for every drop; check freezer 3 wireless.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The core-switch counters in the SNMP file are 32-bit (column octet\_oids; Emeka's mail mentions the old v1 template). At five-minute polling they roll over above 114.5 Mbps, so the graph can never show more than about 115. Clues: the server uplink appears lower than the WAN port it feeds in 685 of about 2,000 polls, bytes per packet falls impossibly low, and the device capture shows 306.9 Mbps at 6:14 a.m. on 25 March. A professional adds back one or two rollovers per poll.
- Failover demand is not the sum of the branches, as DR plan section 5 assumes. Vernon's floors reach the servers over the building LAN today and would use the WAN to Dallas after a data-room loss. The passed DR test (Sunday, 22 testers, 14 Mbps) proves nothing about peak load.
- Ontario lost its Westline port for over nine hours on 12 March, but monitoring shows the site up because it failed over to cable. Westline's ticket was closed after 130 minutes. Only the router log, with contract section 4.2, gives the claimable time.
- Ontario packet loss occurs at one-third average load. Sub-second bursts from a 500 Mbps hub into a 100 Mbps port are discarded by the carrier. Westline's 'no fault, buy more' reply is partly true and leads to the wrong purchase. Seeing it needs the 100 ms capture, contract section 1.3, the router configuration (no per-site shaping) and Nathan's 9 February date.
- Replication runs at a flat 57 Mbps on a 200 Mbps port. This is the window-over-round-trip limit, found by joining the appliance settings to the 36 ms ping. The 4.1-minute average hides nightly breaches.
- The 'diverse' Vernon backup shares Westline's cable at MH-4417, shown only by reading the two outage reports together. The purchases interact with this: taking one of everything (Ontario 300, Dallas 300, Highpoint) also fits the budget at \$1,770, but solves only one of the three problems. Clause 4.3 of the quote cancels the credits and the Ontario exit right.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 6 | Contract availability is right for the 14 port-months other than Ontario in March. | Outage minutes (tolerance 1 minute) and availability: Jan ONT 155.4 min, 99.65%; Feb VER 216.1 min, 99.46%; Feb WIL 190.3 min, 99.53%; Feb ONT 85.3 min, 99.79%; Mar DAL 125.4 min, 99.72%; Mar COM 35.2 min, 99.92%. Every other port-month is 100% (or shows only flaps under one minute, noted as having no ticket). These must NOT count: 28 Jan (monitoring lost power, all ports up), the branches on 19 Feb, WIL 11 Feb (23 min, no ticket), WIL 19 Mar (customer power). |
| c2 | 8 | Ontario's 12 March outage is measured at about 554 minutes, though monitoring shows the site reachable. | Ontario port down 7:52 a.m. to 5:06 p.m. Pacific on 12 March, 554.4 min, from the router log. March availability 98.76%, 50% credit, \$630.00. Explains that monitoring missed it because the site had moved to its cable backup (round trip rose from about 3 to 27 ms), or that Westline closed the ticket early with its interface still shut. |
| c3 | 7 | Credits still claimable total \$1,892.50, with January excluded as out of time. | February: VER \$737.50, WIL \$118.00, ONT \$126.00 = \$981.50, to reach Westline by 29 April. March: ONT \$630.00, DAL \$224.00, COM \$57.00 = \$911.00, by 30 May. Total \$1,892.50. January ONT \$126.00 shown as lapsed on 1 April. Schedule lists port, date, start, end and ticket number for each. |
| c4 | 5 | Three planned-work events are each treated correctly under the maintenance clause. | COM 22 Jan fully excluded (14 days' notice, inside window). WIL 5 Feb counts in full, 190 min, because notice was 6 days, not 10. DAL 8 Mar: excluded only until 4:00 a.m. Central daylight time; the 125 minutes after that count. Reasons stated. |
| c5 | 9 | Ontario freezes are traced to short bursts discarded at the 100 Mbps port, not to a full line. | Says bursts leave Vernon at about 470 Mbps for around 0.2 s every 30 s and Westline discards what exceeds 100 Mbps, while the average is only about 34 Mbps (5-minute peak about 41). Source: the label-image copy started 9 February, when loss went from near zero to about 1% in shift hours. At least one supporting fact: loss is Vernon-to-Ontario only, router interfaces show no errors or drops. |
| c6 | 7 | Shows with numbers that the 300 Mbps Ontario upgrade would reduce but not cure the loss. | Says no to the upgrade, with a calculation from the 100 ms capture. Bursts near 470 Mbps still exceed 300 Mbps. With the contract burst allowance, about 7% of bytes are discarded at 100 Mbps and about 2% at 300 Mbps (accept 1.3% to 2.7%). An equivalent count, such as about 35 intervals still over the limit against 59 today, is fine. |
| c7 | 6 | Ontario remedy is per-site rate shaping at Vernon with scanner traffic given priority, at no cost. | Recommends shaping traffic to Ontario at the Vernon router just under 100 Mbps (about 90 to 98), AND putting scanner/WMS traffic in a priority or protected queue, since shaping alone makes it wait behind a burst (up to about 0.9 s). Throttling the image copy may be added. Also says either that the Dallas router needs the same for failover, or that the freezer 3 evening freezes (3 entries, no WAN loss) are a local wireless matter. |
| c8 | 14 | Peak failover demand on Dallas is put at about 287 Mbps, above its 200 Mbps port. | Peak 280 to 295 Mbps (6 to 7 a.m. weekday average about 257), taken as all server output less replication, and includes the Vernon floor users. States that the core-switch graph (top 115 Mbps) is wrong because its 32-bit counters roll over more than once in five minutes, and corrects it, for example from packet counts or the 306.9 Mbps reading on 25 March. Concludes 200 fails and 300 leaves almost no headroom. |
| c9 | 7 | Finds the 15-minute data-loss limit is broken every working weeknight, despite the 4.1-minute average. | From the journal: the oldest unsent data exceeds 15 minutes on all 61 working weeknights, from about 8:45 p.m. until between 11 p.m. and midnight, typically peaking near 70 minutes (accept 45 to 100) and reaching about 3.5 hours on 19 February. Rejects the quarterly average as proof of compliance. Noting that replication is up to date at 6 a.m. is correct and should not be penalised. |
| c10 | 8 | Replication is found to be capped near 57 Mbps by its own settings, so a free change fixes it. | Explains that one session with a 256 KB window over a 36 ms round trip cannot exceed about 58 Mbps, matching the observed 56.7 Mbps on a 200 Mbps port. Recommends a larger window and/or more sessions, with a target rate: about 95 Mbps or more for weeknights, or about 126 Mbps for the five-day reseed. Rejects the \$780 optimizers, and says a bigger port alone would not help replication. |
| c11 | 7 | Finds that Vernon's two circuits share one cable, so the backup is not a separate path. | Puts the two outage reports together: both circuits failed at 10:26 a.m. on 19 February from the same cut 144-count cable at manhole MH-4417, because Palo Verde leases fiber in Westline's cable. Says the inventory and DR plan are wrong to call it diverse, and that insurer point 3 is false today. |
| c12 | 6 | Recommends Dallas 500 Mbps plus Highpoint microwave, \$1,840 a month, and nothing else. | Buy item B2 (\$1,150) and Highpoint HP-2608 (\$690) = \$1,840 a month, \$3,150 one-time, within \$1,900. Declines Ontario 300, the bundle, Dallas 300, the Palo Verde increase (same cable) and the optimizers, each with a reason. |
| c13 | 6 | Warns against signing Q-88213 with clause 4.3 in it, and puts a value on what would be lost. | Says clause 4.3 must be struck and initialed by both sides before signing, since it would cancel the \$1,892.50 in credits even if already requested. Also notes it wipes out Ontario's chronic-outage right to leave without penalty (three outages over 60 minutes: 14 January, 24 February, 12 March), which must be used by 26 April. |
| c14 | 4 | The memo lets a non-technical executive decide without opening the workbook. | At most two pages. Opens with what to sign, what not to sign, cost and Friday's deadline. Says what happens if nothing is done. Gives a plain answer on each of the three insurer points: none can be signed today. Technical terms are avoided or explained in a few words, and memo figures match the workbook. |

Fatal mistakes:

- Advises Sharon to sign the insurer statement as it is worded today.
- Tells the COO that the present 200 Mbps Dallas port can carry the company after loss of the Vernon data room.
- Recommends signing the Westline bundle as the cure for the Ontario freezes.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
