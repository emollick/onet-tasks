# Design the shipment event integration architecture

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Engineers/Architects](../README.md) › everyday assignment for O\*NET task 14682

> **O\*NET task:** Develop system engineering, software engineering, system integration, or distributed system architectures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design how a freight carrier's 26 terminals and its back-office systems will share live shipment status, in an architecture document with diagrams and a sizing workbook. |
|:---|:---|
| Employer (invented) | Harpeth Motor Freight, Inc., Nashville, TN (less-than-truckload carrier, about 3,100 employees) |
| To hand over | Architecture description in Word with diagrams, and Excel workbook |
| Time a person needs from scratch | **50 hours** (three estimates: 50, 50, 52) |
| Left for a person after the AI | **1 hour 30 minutes**, so 97% of a person's time is saved (three judges: 1 hour 30 minutes, 1 hour 30 minutes, 1 hour 55 minutes) |
| Judges from other companies say | Muse Ember: 4 hours 45 minutes; GPT-6.1 Terra: 7 hours 15 minutes |
| Mistakes that matter | **4**, and 1 harmless slip |
| The AI worked for | 33 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Shirley Schultz <sschultz@harpethmotorfreight.com>  
> **To:** Systems Architect, Enterprise Architecture  
> **Cc:** Kai Vargas <kvargas@harpethmotorfreight.com>  
> **Date:** Friday, December 11, 2026, 8:12 AM  
> **Subject:** SVE target architecture for the Board
>
> I need the target architecture for Shipment Visibility Events, finished, for the Architecture Review Board on Thursday the 17th. Gary chairs, and he reads every page. I want it by noon Tuesday the 15th so it can go out with the Board pack.
>
> Two files:
>
> 1. `EA-AD-2026-14_SVE_Architecture.docx`: the architecture description, with all eleven sections in section 2 of EA-STD-07, in that order, and the diagrams in the document.
> 2. `EA-AD-2026-14_SVE_Workbook.xlsx`: interface disposition, stream catalog and sizing. Live formulas in the sizing, not pasted results.
>
> The requirements are signed and the platform is decided. Reopen neither. I expect this:
>
> - Every one of the 38 interfaces gets a disposition. Every requirement traces to a part of the design.
> - It fits on the twelve hosts Lawrence has reserved. He has no more. Show me what runs on each.
> - Sizes come from Kai's October counts and the rules in the standard. If a number turns out small, say so and leave it small. I will not defend an oversized cluster.
> - Show the day-end hold, a terminal going dark, and the loss of a site step by step. "The platform handles it" is not an answer.
> - Where you chose between two ways of doing something, name the one you turned down and why.
>
> Leave out migration and cutover. Kai is writing that separately. No costs either.
>
> Attached: the requirements, Kai's workshop notes, the standard, the interface inventory, sites and hosts, the counts, message samples, and the current-state diagram.
>
> Write it so Raymond can follow sections A and B without help. The rest is for engineers.
>
> Shirley

Files that came with it ([all of them as text](inputs-as-text.md)):

- [EA-STD-07\_Event\_Integration\_Standard\_r4.pdf](inputs/EA-STD-07_Event_Integration_Standard_r4.pdf) · PDF, 10 KB
- [SVE\_Requirements\_v1.2.docx](inputs/SVE_Requirements_v1.2.docx) · Word document, 41 KB
- [SVE\_Workshop\_Notes\_2026-12-03.docx](inputs/SVE_Workshop_Notes_2026-12-03.docx) · Word document, 39 KB
- [current\_state\_status\_interfaces.png](inputs/current_state_status_interfaces.png) · picture, 216 KB
- [event\_counts\_2026-10-19\_to\_2026-10-25.csv](inputs/event_counts_2026-10-19_to_2026-10-25.csv) · CSV table, 656 KB
- [interface\_inventory.xlsx](inputs/interface_inventory.xlsx) · Excel workbook, 11 KB
- [sites\_and\_hosts.xlsx](inputs/sites_and_hosts.xlsx) · Excel workbook, 12 KB
- [source\_and\_target\_samples.txt](inputs/source_and_target_samples.txt) · text, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [EA-AD-2026-14\_SVE\_Architecture.docx](output/EA-AD-2026-14_SVE_Architecture.docx) · Word document, 4.9 MB
- [EA-AD-2026-14\_SVE\_Workbook.xlsx](output/EA-AD-2026-14_SVE_Workbook.xlsx) · Excel workbook, 572 KB

EA-AD-2026-14\_SVE\_Architecture.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="EA-AD-2026-14_SVE_Architecture.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="EA-AD-2026-14_SVE_Architecture.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Shirley,
>
> The SVE architecture description (28 pages, sections A to K in the standard's order) and the workbook are finished and ready for the Board pack. The design fits on Lawrence's twelve hosts.
>
> | What you asked for | Result | Limit |
> |---|---|---|
> | Interfaces, all 38 | 17 replaced, 18 kept, 3 dropped (already retired) | – |
> | FreightDesk caught up after day-end | 03:33 at 2029 design volume | 04:00 |
> | Nashville's 12-hour backlog cleared | 29 minutes at 0.11 Mbps | 30 minutes, 1 Mbps |
> | Customer outputs back after losing a site | About 8 minutes | 15 minutes |
> | Storage on each broker | 32 GB | 300 GB |
>
> **Sizing:** The load is a few events a second, and the document says so. The hosts are there to survive failures, not to carry volume. Ten would do if services shared the voting hosts. Decision D18 says why I turned that down, because Gary may ask.
>
> **The Board needs to decide one thing.** SV-06 says a customer is never sent the same event twice. If a webhook customer takes an event and its reply is lost, we can't tell. The design sends it again with the same ID. Read strictly, that breaks SV-06, so I put it on page 1 as the one exception.
>
> **Four questions could come up on Thursday:**
> 1. **Lawrence:** Where do we test? The twelve hosts leave none for a test system.
> 2. **Isabella:** Is there room in FreightDesk? Posting every scan means about 143,000 postings a day on October volume, against about 38,000 interface status rows now.
> 3. **Isabella:** Are appointment times stored in Central, or in the consignee's local time? If local, Eastern customers would be told an hour late.
> 4. **Kai:** How often does a pickup reach us before its PRO exists? Those pickups would miss their time targets, and the counts don't show how many there are.
>
> **Assumptions:** Step times and processing rates inside SVE are my estimates until a load test. The portal traffic figure of 500 open pages is a placeholder for Delia to replace. All of them are marked in the workbook, and section J lists every open question with an owner.
>
> I checked the page layout in LibreOffice, not Word. Please page through it once in Word before it goes out.
>
> Files are in /work/output:
> - EA-AD-2026-14_SVE_Architecture.docx
> - EA-AD-2026-14_SVE_Workbook.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 1 hour 30 minutes | 4 | 1 |
| Without it | 2 hours 20 minutes | 5 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 55 minutes**. The design is complete, fits the twelve hosts and follows the standard. But the outage and site-loss walkthroughs she specifically asked for contain errors, and one software setting would not run. All are contained corrections.
  - Correct how a terminal tracks unsent scans after an outage, in the text and Figure 6, so a second drop or restart cannot skip the backlog. (25 minutes)
  - Rework the Nashville-loss figures to include the nightly FreightDesk shutdown: about 93,700 postings waiting and roughly six hours, in the workbook, text, tables and Figure 7. (40 minutes)
  - Change the vehicle-position stream's write setting, which the chosen software refuses alongside the normalizer's exactly-once mode, in the settings table, decision D17 and workbook. (15 minutes)
  - Add the missing links to the network connection table: status database, Notify, operations console and monitoring, so firewall rules are not set from an incomplete list. (15 minutes)
  - Extend the procedure for re-running from original messages, and Figure 11, to cover the trailer matcher, so trailer arrivals and departures can also be rebuilt. (20 minutes)
- **2 hours 20 minutes** (counts). The design is complete, fits the twelve hosts and its sizing holds up. But a few specified details would lose scans, stop a service running or understate an outage, and the Board would be approving them.
  - Correct how a terminal catches up after an outage, so a restart or second drop cannot skip unsent scans; change the text and Figure 6. (30 minutes)
  - Resolve the clash between the normalizer's exactly-once setting and single-copy confirmation for vehicle positions, in the settings table, decision D17 and the workbook. (20 minutes)
  - Rework the Nashville-loss figures for a late-evening failure that runs into the nightly shutdown: about 93,700 postings waiting and six hours, in workbook, tables and Figure 7. (45 minutes)
  - Add the trailer matcher to the procedure for re-running from original messages, in Figure 11 and its text, so trailer arrivals and departures can be rebuilt. (25 minutes)
  - Add the missing links to the network connection table: status database, Notify, operations console and Prometheus, with ports and sign-in method. (20 minutes)
- **2 hours 45 minutes**. The design is complete, fits the twelve machines and answers the request. But one outage step could lose scans, one setting would not run, and the Nashville recovery figure is too hopeful for a Board that reads every page.
  - Correct how a terminal remembers what it has sent after an outage, so a second drop cannot skip unsent scans. Change the text and Figure 6. (25 minutes)
  - Rework the loss-of-Nashville case for a failure that runs into the nightly shutdown, and correct the backlog and recovery time in the text, tables, Figure 7 and workbook. (45 minutes)
  - Resolve the clashing settings for the vehicle position stream, which would stop a central service from running, and update the settings, stream list and related decision. (20 minutes)
  - Add the trailer matching service to the procedure for re-running from original messages, in the text and Figure 11, so arrivals and departures can be rebuilt. (20 minutes)
  - Add the missing links to the network connection table: status database, Notify, operations console and monitoring, with ports and sign-in methods. (20 minutes)
  - Redraw the deployment diagram so FreightDesk postings leave from the right machine and the missing connections are shown. (35 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. After an outage, a terminal sends new scans before the backlog but keeps only one bookmark, the last scan acknowledged. Once that moves to a new scan, a restart or second drop would skip the unsent backlog. It needs a second marker, or sending in order. *(reasoning or advice)*
2. The document says that after losing Nashville at most 70,942 postings wait and FreightDesk is right within 4 hours. A loss at 22:00 runs into the nightly shutdown: about 93,700 wait, and it takes about six hours, until roughly 04:07. *(fact or figure)*
3. The normalizer service is set to Kafka's exactly-once mode, yet it must write the position stream with only one copy confirming. Kafka refuses that combination, so the service would not run as specified. Positions need full acknowledgment or a separate writer. *(does not work)*
4. The procedure for re-running a system from original source messages restarts only the normalizer. Trailer arrivals and departures are made by a different service, the trailer matcher, so they could not be rebuilt. The requirement covers every consumer and event. *(missing)*
5. The network connection table omits links the design needs: services to the status database, the notice sender to Notify, staff to the operations console, and metrics to Prometheus. Anyone setting firewall rules from it would leave these blocked. *(missing)*

Slips that would do no harm:

1. The deployment diagram draws FreightDesk postings from host s2, but the posting service runs on s3. It also omits lines from the load balancer to the status service, from services to the brokers and database, and for the RoadSense catch-up call. *(layout or craft)*
2. The opening sentence says all 17 replaced jobs pass shipment status through FreightDesk. Only 12 do. Five go around it, and two of those carry vehicle positions, not shipment status. *(fact or figure)*

The verdict: A thorough, well-reasoned design that fits the twelve hosts, with sizing that checks out against the October counts. Before engineers build from it, fix the terminal catch-up, the FreightDesk recovery time, one conflicting Kafka setting, the replay steps and the connection list.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It delivers all eleven sections, with step-by-step failure walkthroughs, honest small sizing on live formulas, and eighteen decisions each naming the rejected option. | It covers all 38 interfaces, 16 requirements and twelve hosts, with honest live sizing and timed, step-by-step accounts of each failure. | It works through day-end, a dark terminal and site loss step by step, with sizes traced by live formulas to the October counts. |
| What holds it back | A few engineering details would fail as written, notably the single terminal bookmark that could skip unsent scans after a second outage. | Some failure mechanics are wrong: a single terminal bookmark could skip unsent scans, and the Nashville-loss recovery time ignores the nightly shutdown. | A few mechanisms fail as written, chiefly the single terminal bookmark that could skip backlog scans and an invalid Kafka setting for positions. |
| Why this grade | The Board gets a complete, readable design that fits the twelve hosts and raises the right open questions. The confirmed mistakes are real but can be corrected without changing the design, and most professionals would leave more gaps. | It delivers everything asked, in order, in plain language, with reasoned choices and open questions named. The confirmed errors are real but fixable in a few paragraphs or settings, and most professionals' versions would contain more gaps. | It delivers everything asked, fits the twelve hosts, keeps sizes honest and names rejected options. The confirmed faults are real but can be corrected without changing the design, and most professionals' versions would have more gaps. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 30 minutes**. The design is complete, fits the twelve hosts and answers the request. But the Board would approve a "never sent twice" promise with an undeclared gap, and two failure-recovery statements are incomplete or wrong. All are short corrections.
  - Add a check against customers being sent an already-transmitted EDI status again after Nashville is lost, or declare it to the Board as a second exception, everywhere the promise appears. (35 minutes)
  - Say where postings FreightDesk refuses for an unknown shipment are safely kept while they wait up to 24 hours, so a restart cannot lose them. (20 minutes)
  - Correct the longest FreightDesk catch-up after a move to Smyrna, allowing for the nightly shutdown, in the workbook, the site-loss figure and table, and the failure table. (35 minutes)
- **1 hour 30 minutes** (counts). The design is complete, fits the twelve hosts and answers the request. But the Board would be approving on two untrue assurances, about duplicate customer messages and recovery time, and one gap could lose updates. All are short corrections.
  - Tell the Board that electronic status files could also reach a customer twice after Nashville is lost, or add a check preventing it, everywhere webhooks are called the only exception. (30 minutes)
  - Recalculate the worst-case FreightDesk catch-up when an outage runs into the nightly shutdown, then correct the 51 minutes, 70,942 postings and 4 hours in text, diagram and workbook. (40 minutes)
  - State where postings FreightDesk rejects for an unknown shipment are safely stored while they wait up to 24 hours, so a restart cannot lose them. (20 minutes)
- **1 hour 55 minutes**. The design is complete, fits the twelve hosts and answers the request well. But it assures the Board of a no-duplicates promise that can fail after losing Nashville, and a few recovery details are wrong or missing.
  - Add a check against resending EDI files after Nashville is lost, or declare this as a second exception on page 1, in the send table, risks and cover message. (40 minutes)
  - Say where postings FreightDesk rejects for an unknown shipment are safely kept for up to 24 hours, and how they survive a restart. (25 minutes)
  - Recalculate the FreightDesk catch-up for an outage overlapping the nightly shutdown, then correct the 51-minute, 70,942 and four-hour figures in the workbook, tables and Figure 7. (35 minutes)
  - Correct the truck-position confirmation setting so it works with the exactly-once mode, in the settings table, stream catalog and decision D17. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The Board is told an EDI customer can never get an event twice and webhooks are the only exception. After losing Nashville, a status file already sent may still sit in Smyrna's folder and be sent again. It needs a check or a declared exception. *(reasoning or advice)*
2. Catch-up after FreightDesk moves to Smyrna is given as at most 51 minutes and 70,942 postings. Outages overlapping the nightly shutdown leave about 92,000 to 112,000 postings and take 67 to 80 minutes, so 'up to 4 hours' is also too low. *(fact or figure)*
3. When FreightDesk rejects a posting for an unknown shipment, the design sets it aside for up to 24 hours but names nowhere safe to keep it. A restart could lose it, though the document says nothing is lost. *(missing)*
4. Truck position messages are set to need confirmation from one server only, but the program writing them uses Kafka's exactly-once mode, which requires confirmation from all in-sync copies. The settings cannot work together as written. *(does not work)*

Slips that would do no harm:

1. The deployment diagram draws the FreightDesk postings line from host s2 at both sites. The program that makes those postings runs on host s3, which has no line to FreightDesk. *(layout or craft)*

The verdict: A thorough, well-sized design that covers all 38 interfaces, fits the twelve hosts and meets the day-end limit. Before the Board sees it, fix the promise of no duplicate EDI messages, the understated FreightDesk recovery time and two engineering gaps.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It walks through day-end, a dark terminal and a lost site minute by minute, with numbers traced to live formulas on the October counts. | Walks through day-end, a dark terminal and a lost site minute by minute, backed by live sizing formulas that fit the twelve hosts. | It walks through day-end, a dark terminal and site loss step by step, with timings that run from live formulas on the October counts. |
| What holds it back | It tells the Board EDI customers can never get a duplicate, and understates FreightDesk catch-up when a site loss overlaps the nightly shutdown. | It promises EDI customers never get duplicates and FreightDesk catches up within 51 minutes after a site loss; neither holds in every case. | It promises EDI customers never get duplicates and FreightDesk catches up within 51 minutes, and neither holds in the worst site-loss cases. |
| Why this grade | Everything asked for is there, fits the twelve hosts, and is sized honestly with rejected options named. A few overconfident claims and one settings conflict need correcting, but most professionals would leave more and larger gaps. | Everything requested is there, readable and honest about small numbers and open questions. A few failure-case claims and one settings conflict need correcting, but these are short fixes that leave the design standing. | It delivers everything requested: all 38 interfaces, twelve hosts, honest small sizes, rejected alternatives and clear diagrams. The confirmed mistakes sit in rare failure cases and settings, and can be corrected without changing the design. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Interface disposition: applied SV-02 to all 38 rows myself and got 17 replaced, 18 kept, 3 dropped, with the same IDs as the submission.
- Counts tab: 14,134 rows, 3,902,790 messages and total bytes all match the supplied CSV. No formula errors in the workbook.
- Rates, partitions and storage: recalculated peak hours, x1.295 growth and the 1.5 factor. The figures match, including 6.8 postings/s peak, 8.56 GB shipment events, 17.7 GB positions and 32 GB per broker.
- Day-end: recalculated 45,257 held, 19.4/s needed, caught up at 03:33, latest reopening 03:21, and 03:57 with eight sessions. All correct.
- Terminal dark: Nashville's worst 12 hours is 17,694 messages, 34,371 at design, cleared in 28.6 minutes at 0.11 Mbps. Correct. Nashville and Atlanta together take 46 minutes. Correct.
- Role-swap backlog: the 70,942 and 51-minute figures reproduce arithmetically, but they leave out postings already held by day-end. See the mistakes list.
- Event model: recomputed the version 5 UUID for the sample delivery, the PRO check digit, the geofence time (22:45 Central), and the Table 2 consumer and AT7 code mapping. All correct.
- Latency: the sums for each consumer match the workshop figures and are inside the Table 1 targets.
- Hosts: all twelve match the reserved list. Brokers and database nodes have large hosts to themselves, and controllers are separate from brokers. Memory sums are right.
- Document: converted it to PDF and got 28 pages. Sections A to K are in order, the contents page numbers are right, and all 13 figures were viewed and are legible.
- SV-06 failover paths: walked the EDI, webhook and Notify in-doubt cases against the workshop facts on TransLink. The EDI case has a gap.
- Traceability: all 16 requirements have a row pointing to a real section or figure.

Inspector 2:

- Dispositions worked out independently from SV-02: 17 replaced, 18 kept, 3 dropped. All 38 rows agree.
- Event routing in section C and the workbook compared with Table 2 for all eight consumers, plus EDI codes: agree.
- Counts tab compared with the CSV, all 14,134 rows: identical.
- Workbook recalculated in LibreOffice: no differences and no formula errors.
- Design rates, day-end (45,257 held, 19.4/s needed, caught up 03:33), terminal backlog (34,371 events, 28.6 min) and storage (31.7 GB) recomputed or traced: correct.
- Role-swap catch-up recomputed with the day-end shutdown inside the outage: the stated 51-minute maximum is exceeded.
- Sample event UUIDv5, PRO check digits, and RoadSense epoch time conversion: correct.
- Sections A to K present in the standard's order, 28 pages when rendered, contents page numbers match.
- All 13 figures viewed: legible. Figure 12 has one connection drawn from the wrong host.
- Customer-send, rejection, replay and settings text checked against the access grid, the figures and Kafka's rules: problems found, listed below.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **Muse Ember (Meta): 4 hours 45 minutes**. Work is sound overall but seven confirmed errors would mislead implementers and Board on data loss, runtime config, firewall and worst-case recovery, so must be corrected before use.
  - Fix terminal catch-up so one bookmark cannot skip unsent scans after a restart or second outage, updating text, table and Figure 6. (45 minutes)
  - Recalculate Nashville loss at 22:00 with day-end overlap—about 93,700 postings and FreightDesk right about 04:07—and correct every summary, table and figure. (60 minutes)
  - Resolve normalizer exactly-once versus single-copy position writes by requiring full acknowledgment or a separate writer, in document and workbook settings. (60 minutes)
  - Extend replay procedure to restart trailer matcher as well as normalizer so trailer arrivals and departures can be rebuilt from source. (30 minutes)
  - Add omitted network links to status database, Notify, operations console and Prometheus to connection table so firewall rules can be written. (20 minutes)
  - Redraw deployment diagram with postings from s3 and missing load-balancer, broker/database and RoadSense catch-up lines. (60 minutes)
  - Correct opening claim: only 12 of 17 replaced jobs pass shipment status through FreightDesk, five bypass it including two position jobs. (10 minutes)
- **GPT-6.1 Terra (OpenAI): 7 hours 15 minutes**. The Board pack contains misleading recovery claims, and several design details could cause lost events, blocked connections or incomplete replay. Most of the architecture and sizing can be retained.
  - Fix the terminal’s recovery bookmarks so new scans cannot cause an unsent backlog to be skipped after another interruption; update the procedure and diagram. (55 minutes)
  - Recalculate the Nashville-loss scenario across day-end and correct the recovery time and backlog in the workbook, sequence diagram and failure summary. (1 hour 30 minutes)
  - Make position writes compatible with exactly-once processing and prevent acknowledged positions being lost in a site failure; update replication, sizing and durability claims. (1 hour 30 minutes)
  - Extend raw-message replay to rebuild trailer events and their matching state for the selected consumer, without disturbing others. (75 minutes)
  - Complete the firewall connection table and correct the deployment diagram, including the posting host and missing service, database, monitoring and catch-up links. (85 minutes)
  - Fix the source-mapping table pagination: only its first data row appears in the rendered document; check page references after reflow. (35 minutes)
  - Correct the opening description of which replaced interfaces pass through FreightDesk and which carry positions. (5 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Interface disposition: 38 in the inventory. 17 active interfaces are replaced (IF-003, 004, 007, 008, 011, 012, 013, 015, 018, 019, 021, 022, 023, 024, 026, 027, 029), 18 active ones are kept unchanged, and 3 retired ones (IF-005, 014, 025) are not carried. Follows from the SV-02 payload rule and the Status column.
   - The work **agrees**
2. FreightDesk posting after day-end governs the concurrency. Worst night is Thu 22 Oct: postable source events (everything from DockTrak, CubeStation, StopMate and PaperTrail, plus geofence events once per trailer) are 11,220 + 12,078 held from 01:00 to 03:00, and 12,599 arriving from 03:00 to 04:00, total 35,897. /3600 x 1.09^3 (1.295) x 1.5 = 19.4 calls/s. At 2.5 calls/s per session that is 7.75, so at least 8 sessions, within the 12 available (16 less 4 reserved).
   - The work **agrees**
3. Canonical shipment event topic: 12 partitions (6 is too few, 24 would allow more workers than the 12 sessions). Run 12 posting workers, not 8: with 8 workers on 12 partitions some hold two partitions and need about 3.2 calls/s against 2.5. Topics joined on the same key need the same partition count.
   - The work **agrees**
4. Peak ingest: the busiest hour is 00:00 CT on Thu 22 Oct with 34,694 messages of all types, or 9.6/s; design rate 18.7 messages/s. Bytes are about 0.007 MB/s at design rate against 10 MB/s per broker. Throughput does not size the cluster; site survival and posting concurrency do.
   - The work **differs, and the work is right**: It sizes each topic's own peak and counts raw plus canonical writes, 0.03 MB/s. Same conclusion: throughput is no constraint.
5. Canonical volume: geofence events fan out by 59,539 / 3,125 = 19.05 shipments per manifest, giving about 171,700 canonical events a day measured and 222,300 projected. Excludes positions, interface-posted status (echoes) and manifest records. Storage per replica is about 10.5 GB: (1.78 GB raw for 7 days + 7.78 GB canonical for 35 days) x 1.1, against a 60% limit of 300 GB on the smallest broker (Chattanooga). A separate driver-free position topic, signer topic and state topics add a little and change nothing.
   - The work **differs, and the work is right**: Event volumes match. Its 32 GB rightly includes 35 days of canonical positions, about 17.7 GB, which the 10.5 GB omits.
6. Durability and placement: one broker at each of NDC, SMY and CHA on a large host, replication factor 3 with one replica per site, min.insync.replicas 2, acks=all, unclean leader election off, and one KRaft controller per site on small hosts. This is the natural fit, since CHA has one large host and the other large hosts at NDC and SMY are needed for PostgreSQL primary and synchronous standby, with the third etcd vote at CHA. Anything taking terminal, vendor or customer traffic runs only at NDC and SMY.
   - The work **agrees**
7. Latency budget: RoadSense at 20 s is the slowest source. What is left for the backbone and processing is portal 60-20-15 = 25 s (governs), webhook 120-20-5 = 95 s, FreightDesk 120-20-0.4 = about 99.6 s, EDI 214 300-20-120-40 = 120 s.
   - The work **agrees**
8. Terminal offline: the worst 12 hours are at Nashville, from 18:00 on Wed 21 Oct to 06:00 on Thu 22 Oct, 17,694 scans and dimension records (3.82 MB). Projected with the 1.5 factor: about 34,400 messages and 7.4 MB, needing about 0.033 Mbps to clear in 30 minutes against the 1 Mbps limit (more with envelope and TLS, still far below). DockTrak already keeps 30 days of scans, so the forwarder only needs a ScanID watermark. The longest real outage was 545 minutes at Tupelo.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
