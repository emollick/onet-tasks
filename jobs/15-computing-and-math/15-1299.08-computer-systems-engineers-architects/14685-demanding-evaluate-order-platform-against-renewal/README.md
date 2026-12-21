# Evaluate order platform against renewal requirements

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Engineers/Architects](../README.md) › demanding assignment for O\*NET task 14685

> **O\*NET task:** Evaluate existing systems to determine effectiveness, and suggest changes to meet organizational requirements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Judge whether a cold-storage company's order system meets a grocery client's seven new service requirements, and recommend one costed, dated package of changes. |
|:---|:---|
| Employer (invented) | Anzalduas Cold Chain Logistics, LP, McAllen, TX |
| To hand over | Word report of up to ten pages and Excel calculation workbook |
| Time a person needs from scratch | **48 hours** (three estimates: 42, 48, 48) |
| Left for a person after the AI | **15 minutes**, so 99.5% of a person's time is saved (three judges: 10 minutes, 15 minutes, 20 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Bernice Alvarado, Vice President, Supply Chain Systems, Brazos & Vine Markets, Inc.  
> **To:** Jin Singh, Lead Systems Engineer, Anzalduas Cold Chain Logistics, LP (jin.singh@anzalduascoldchain.com)  
> **Cc:** Mark Murray; Betty Rogers  
> **Date:** Tuesday, February 10, 2026, 8:42 AM  
> **Subject:** Evaluation of the order platform ahead of the June 1 renewal (BVM-MSA-2021-0447)
>
> Dear Mr. Singh,
>
> Our agreement with Anzalduas renews on June 1, 2026. The draft Schedule C, attached, sets out what Brazos & Vine will require of your order platform in the new term. Before our Vendor Continuity Committee recommends renewal, it requires a written evaluation of the platform as it stands today and of what should be changed.
>
> Mr. Murray has agreed that you will prepare it, and that you may draw on the platform's records and the options your company has collected. He has also agreed that the evaluation, including costs, may be shared with us in full.
>
> Please provide:
>
> 1. A report in Word (.docx), no longer than ten pages, addressed to the Committee. It should state, for each requirement C1 to C7, whether the platform meets it today, and by what margin; explain the causes of any shortfall; and recommend the changes to be made, with their cost, order and dates. It should also state what level each requirement will reach once the changes are complete, and anything that will remain outstanding. The first page should stand alone as a summary, as several members of the Committee are not technical.
>
> 2. An Excel workbook (.xlsx) containing the calculations behind your figures, so that our own staff can follow them.
>
> The Committee will be asked to approve one package of changes under the Platform Improvement Allowance, on the strength of your report. Where you advise against an option that has been put forward, please say so and give the reason. If you need a decision or any action from Brazos & Vine, please set it out plainly.
>
> I should be grateful to receive both documents by Friday, February 27, 2026. The Committee meets on Thursday, March 12.
>
> Yours sincerely,
>
> Bernice Alvarado  
> Vice President, Supply Chain Systems  
> Brazos & Vine Markets, Inc.  
> San Antonio, Texas
>
> **Attachments:** Draft Schedule C; platform records supplied by Mr. Murray's office (12 files in total)

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_Schedule\_C\_Service\_Requirements\_DRAFT.pdf](inputs/01_Schedule_C_Service_Requirements_DRAFT.pdf) · PDF, 5 KB
- [02\_Order\_Platform\_System\_Description.docx](inputs/02_Order_Platform_System_Description.docx) · Word document, 154 KB
- [03\_Platform\_Inventory.xlsx](inputs/03_Platform_Inventory.xlsx) · Excel workbook, 15 KB
- [04\_KPI\_Report\_and\_Incident\_Register.xlsx](inputs/04_KPI_Report_and_Incident_Register.xlsx) · Excel workbook, 10 KB
- [05\_API\_Response\_Histogram\_2026-01.csv](inputs/05_API_Response_Histogram_2026-01.csv) · CSV table, 46 KB
- [06\_MCA-SQL01\_Performance\_2026-01.csv](inputs/06_MCA-SQL01_Performance_2026-01.csv) · CSV table, 422 KB
- [07\_Replication\_Cycle\_Log\_2026-01.csv](inputs/07_Replication_Cycle_Log_2026-01.csv) · CSV table, 264 KB
- [08\_msdb\_backupset\_MCA-SQL01.csv](inputs/08_msdb_backupset_MCA-SQL01.csv) · CSV table, 695 KB
- [09\_EDI\_940\_Processing\_Log\_2026-01.csv](inputs/09_EDI_940_Processing_Log_2026-01.csv) · CSV table, 1.4 MB
- [10\_DR\_Test\_Report\_2025-10-18.pdf](inputs/10_DR_Test_Report_2025-10-18.pdf) · PDF, 5 KB
- [11\_Network\_Extract.txt](inputs/11_Network_Extract.txt) · text, 5 KB
- [12\_Improvement\_Options\_and\_Change\_Calendar.xlsx](inputs/12_Improvement_Options_and_Change_Calendar.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Order\_Platform\_Evaluation\_Report.docx](output/Order_Platform_Evaluation_Report.docx) · Word document, 278 KB
- [Order\_Platform\_Evaluation\_Workbook.xlsx](output/Order_Platform_Evaluation_Workbook.xlsx) · Excel workbook, 3.1 MB

Order\_Platform\_Evaluation\_Report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Order_Platform_Evaluation_Report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Order_Platform_Evaluation_Report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Dear Ms. Alvarado,
>
> I attach the evaluation for the Vendor Continuity Committee (eight pages, with a first page that stands alone) and the workbook of calculations behind it.
>
> **Finding.** The platform meets one of the seven requirements today: C3, the EDI acknowledgement. In January, availability was 99.49% against 99.90%, and 93.6% of API calls were answered in time against 95%. The monthly summaries you have received looked better because they measure different things. The report explains the difference.
>
> **Recommendation.** I recommend one package at US\$72,100, inside the US\$96,000 allowance. I expect it to bring C1 to C6 to the required level by June 1 and C7 by October 1, with one exception to C4. Most of the causes are settings rather than equipment. The report advises against ten of the fourteen options, including the all-flash storage and the larger database server, and gives the reason for each.
>
> **What will remain**
> - **C4:** if the line to Dallas is already down when McAllen is lost, more than 15 minutes of data could be lost. This should be recorded in Annex C-1, and the report proposes wording. The January 29, 2027 compliance date depends on funding outside this package.
> - **C5:** I expect recovery in 3 hours 50 minutes, a margin of only 10 minutes. It is not proven until the April 18 test.
> - **Firewall:** McAllen will still have a single unit. A second would take the package US\$10,800 over the allowance.
>
> **What we need from Brazos & Vine**
> 1. Approve the package on March 12, with US\$3,600 more to be used only if the recovery test must be repeated.
> 2. Decide by March 13 whether to consent to three database changes on March 22, during the seasonal freeze. I recommend it: it would end the afternoon timeouts five weeks sooner. Our other clients would also have to agree. The plan does not depend on it.
> 3. Open your firewall to our three Dallas addresses by April 10. Until then you could not reach the recovery site at all.
> 4. Name staff by March 27 to take part in the April 18 test.
>
> Section 6 of the report has the full list, including your October volumes for Buda.
>
> The levels after the changes are calculated from the January records and have not been tested on the platform. The quotations do not show second-year charges separately, so I will ask the vendors for them before any order is placed. Other clients' names have been removed from the workbook.
>
> Yours sincerely,
>
> Jin Singh  
> Lead Systems Engineer, Anzalduas Cold Chain Logistics, LP
>
> Files are in /work/output:
> - Order_Platform_Evaluation_Report.docx
> - Order_Platform_Evaluation_Workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. The findings, costs, dates and recommended package are sound and ready for the Committee. One operating rule is wrong: followed as written, it would shut down a working service for hours. The other faults change no decision.
  - Reword the 45-minute rule so the move to Dallas is declared only when the site is lost or the new wireless line is down as well. (10 minutes)
- **15 minutes** (counts). The findings, costs, dates and recommended package hold up and answer the request. However, one emergency rule could cause a needless outage, and one workbook sheet could falsely show a pass at higher volumes. Both are quick wording fixes.
  - Reword the 45-minute rule so the move to Dallas is declared only when the site is lost, or both cables and the new wireless line are down. (8 minutes)
  - State on the workbook's inputs and order-queue sheets that the queue result is fixed at 1.6 times volume and does not change with the growth input. (7 minutes)
- **20 minutes**. The findings, costs, dates and recommended package are sound and ready for the Committee. But one emergency rule would trigger a needless outage, and the workbook would falsely show a pass if staff tried higher order volumes.
  - Reword the 45-minute rule so the move to Dallas is declared only if the site is lost, or the new wireless line is down as well as both cables. (10 minutes)
  - State in the workbook that the EDI order-queue sheet is fixed at 1.6 times volume and does not respond when the growth figure is changed. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The report says to declare the Dallas recovery plan if both lines are lost with no repair confirmed in 45 minutes. Once the wireless line is in, service continues, so this would cause an hours-long outage and lose orders. It should apply only when the wireless line is down too. *(reasoning or advice)*
2. The workbook says changing an input recalculates everything, but the EDI order-queue sheet ignores the growth factor. Entering higher Buda volumes still shows 92.5% and 100%, a false pass. The sheet should use the input or state that it is fixed at 1.6. *(does not work)*

Slips that would do no harm:

1. Table 1 calls 16.5 minutes the "best moment in January" for data at risk. It is the lowest peak, just before a copy finished. Right after a copy arrives the exposure is only a minute or two, and it was under 15 minutes about a third of the time. *(fact or figure)*
2. Table 5 says no January hour with lightly loaded processors fell below 99.2% of calls on time. Several overnight maintenance hours did, one at under 10%. The report should say planned-work hours were left out; the forecast itself still holds. *(fact or figure)*
3. The report says that by day transfers to Dallas overrun and the next copy is skipped, as if this were normal. In January daytime skips happened on only 10 of 31 days; it should say "on busier days". *(wording)*

The verdict: The evaluation finds the true causes, measures all seven requirements correctly and recommends an affordable, well-dated package. Its 45-minute rule for moving to Dallas must be corrected before use, and the workbook's order-queue sheet ignores changes to the growth figure.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It finds the true causes behind misleading records and turns them into one affordable, dated package with clear decisions for the client. | It traces every shortfall to its real cause in the records and fixes them with an affordable, correctly scheduled package. | It traces each shortfall to its real cause in the records and fixes them with cheap setting changes, well inside the allowance. |
| What holds it back | The 45-minute rule for declaring recovery ignores the new wireless line, so following it literally could cause an unnecessary outage. | The 45-minute rule for declaring recovery ignores the new wireless line and could trigger a needless move to Dallas. | The rule to declare recovery when both lines are lost ignores the new wireless line and could trigger a needless outage. |
| Why this grade | It diagnoses nearly every hidden fault correctly, rejects costly wrong fixes, stays well under budget and admits what remains. One badly worded emergency rule and one fixed workbook sheet need correcting, but the recommendation stands. | The Committee can approve the package from this report. It finds hidden causes most engineers would partly miss, rejects costly wrong fixes and admits what remains. One badly worded rule and one unlinked worksheet are easily corrected. | It finds the hidden causes most engineers would partly miss, rejects costly wrong fixes with reasons, and gives the Committee a dated, affordable package. One faulty recovery rule and one unresponsive worksheet need correcting, but the decision stands. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- C1 recomputed from the incident register: 96/42/41/130/220/227 minutes down, January 99.49%. Matches, including the overlap on Nov 25, the Oct 12 overrun and the short-notice work on Jan 18.
- C2 recomputed from the histogram: 16,988,286 of 18,149,231 calls = 93.60%, with 84% of late calls between 13:00 and 17:00. Matches.
- C3 recomputed: 8,190 of 8,190 in time, slowest 13.63 min. My own queue simulation at 1.6x gave about 92.5-93.1% with one engine and 100% with two. Matches.
- C4 recomputed from the replication log: worst 308.97 min on January 7, lowest peak 16.45 min. The TCP window arithmetic (95 Mbps today, 700 Mbps ceiling after) is right.
- C5 steps re-added: 340 min today and 230 min after the changes, following the DRP-07 dependencies. Matches.
- C6 traced in the backup log: a log backup to NUL at 02:40 every night, 20% of time restorable, longest gap 19.8 h. Matches.
- Package cost re-added: US\$72,100, with US\$23,900 left. All alternative-package totals agree.
- Dates checked against the freeze, the change calendar, lead times and the March 16 order date. No conflict found.
- Options advice checked against the records (4-socket and 128 GB limits, shared conduit HH-2207, lead times). Sound.
- Searched the workbook for other clients' codes: none found. No formula errors.
- Changed the growth input in the workbook from 1.6 to 2.5 and recalculated: the C3/C7 EDI result did not move.
- Looked at all eight report pages: legible, within ten pages, and page 1 stands alone.

Inspector 2:

- C1: recomputed all 32 incidents (overlaps, Sunday window, five business days' notice). Monthly downtime 96/42/41/130/220/227 min and January 99.49% agree
- C2: recomputed from the histogram. 16,988,286 of 18,149,231 calls = 93.60%; 84% of late calls fell 13:00-17:00. Agrees
- C3: 8,190 Brazos & Vine 940s, 100% in time, slowest 13.63 min on January 14, last of 155. Agrees
- C7 EDI: own queue simulation at 1.6x gives about 92.4-93.1% with one engine and 100% (about 10.2-10.6 min slowest) with two. Agrees
- C4: worst exposure 308.97 min on January 7, best 16.45 min, 807 skipped cycles. Agrees. 256 KB window at 22 ms gives 95 Mbps. The model of the changed settings holds at about 7 min
- C5: step sums are 340 min today, 230 min after on the parallel path and 265 min for one pair. Agree with file 10
- C6: 35 log backups to NUL at 02:40 break the chain; restorable share 19.8%, longest gap 19.8 h. Agrees
- Cost: package US\$72,100, US\$75,700 with a repeat test, and all alternatives recalculated. Agree with file 12
- Dates checked against the freeze, change calendar and lead times. No conflict found
- SQL Server 2019 Standard limits (4 sockets or 24 cores, 128 GB buffer pool) and the January counters support the diagnosis
- Workbook: changed the growth input from 1.6 to 2.0 and recalculated. The EDI growth sheet and the C7 line on Summary did not change
- Read all eight report page images. Charts are legible and match the data; other clients' codes are not in the workbook

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. STATUS TODAY. C1 fails in 4 of 6 months; C2 fails (93.6% against 95.0%); C3 passes (100%); C4 fails; C5 fails; C6 fails; C7 would fail.
   - The work **agrees**
2. C1. Limit is 44.6 min in a 31-day month and 43.2 in a 30-day month. Counted minutes: Aug 96 (fiber). Sep 39 firewall + 3 circuit failover = 42. Oct 22 maintenance overrun past 04:00 + 19 timeouts = 41. Nov 41 certificate + 27 + 34 + 28 (INC-25176 and 25177 overlap: 14:05 to 14:33) = 130. Dec 118 fiber + 11 host + 31 + 24 + 36 = 220. Jan 27 + 22 + 34 + 18 + 31 + 25 = 157 timeouts + 70 short-notice maintenance = 227. Excluded: 24 Aug, 16 Nov and 25 Jan maintenance, the part of 12 Oct before 04:00, and incidents where the order transaction was OK. Six-month total 756 min by cause: database timeouts 356 (47%), fiber 214, maintenance 92, certificate 41, firewall 39, host 11, circuit failover 3. The KPI report uses ping, so it shows 100% in Nov and Jan. With the socket fix, a diverse path (about 3 min per cut), certificate monitoring and proper notice, every past month passes, but September only just (42 min against 43.2), because of the firewall. The faulty firewall software was replaced on 12 Oct, which lowers but does not remove that risk.
   - The work **agrees**
3. C2. 16,988,286 of 18,149,231 calls = 93.6%. All hours gives 94.1%. True monthly 95th percentile is about 2.7 s. Hours when the four working cores are under 60% busy achieve about 99.5%, so expect about 99% after the fix.
   - The work **agrees**
4. DATABASE. Total CPU never passes 26.2% because 4 of 16 cores = 25%. In saturated samples, data reads average 2.3 ms (monthly maximum 2.9), peak IOPS is about 24,000 of 62,000 rated, processor-wait (SOS\_SCHEDULER\_YIELD) is about 66% and storage-read wait about 8%. MAXDOP 4 limits one query, not the server; affinity is default. Buffer pool sits at about 127 to 128 GB, the Standard limit, though the server has 256 GB. Cores used = about 0.30 + 0.215 x calls per second. Busiest hour needs 4.5 cores; with BVM calls x 1.6 and other clients unchanged it needs 6.1 cores, 38% of 16. Scaling all traffic by 1.6 gives about 7, also acceptable. The Dallas standby has the same 16 x 1 layout and needs the same fix: an excellent report says so, but it is not required.
   - The work **agrees**
5. C4. 256 x 1024 x 8 / 0.022 s = 95.3 Mbps; logged mean 94.3. To reach the 700 Mbps replication ceiling needs about 1.9 MB; 4 MB is a sensible setting. Worst exposure from simulation with January change rates: today 309 min; 15-min interval at 700 Mbps without the index load 17 min; 10-min 11.5; 5-min 5.8 (6.2 with all change x 1.6); 5-min at 700 Mbps with the index job unchanged about 32 min; 5-min at the present 94 Mbps still hours. The first snapshot after 00:30 carries about 120 GB for 15 minutes, which gives 8 GB/min. 700 Mbps = 5.25 GB/min. Residual: during a fiber cut CKT-B is also lost and OPT-06 is internet only, so replication stops and C4 is not protected for those hours unless a tunnel is arranged. OPT-11 (\$58,000) is unnecessary.
   - The work **agrees**
6. C5. Test steps 30+55+40+20+30+10 = 185 min. Today in sequence 60+30+95+55+40+20+30+10 = 340 min (5 h 40). With steps 2 and 3 and steps 5 and 6 in parallel: 60+95+55+40+30+10 = 290 min (4 h 50). Then up to 1,440 min of DNS lifetime. After changes: 60+30+55+40+30+10+5 = 230 min (3 h 50), or 3 h 20 if declaration is cut to 30 min. In sequence 250 min (4 h 10). Using plan instead of test time for step 4 (45 min) is acceptable and takes 10 min off each. A retest with the McAllen link cut is needed to prove it. OPT-12 is optional: the package with it costs about \$90,900 and is acceptable if justified.
   - The work **agrees**
7. C6. The last usable log backup before the break is 02:30; recovery is possible again only when the 21:30 differential (about 21:38) or the Saturday full (about 22:17) finishes. Gap about 19.1 to 19.8 h, about 80% of each day. Accept 18.8 to 19.8 h. The job serves no purpose since the 15-minute log backups already free log space. A full or differential should follow at once. The 14-day requirement is met only 14 days after the job stops, so it must stop by about 17 May to comply on 1 June.
   - The work **agrees**
8. C7, EDI. About 6.0 s per order, one at a time; the 14:00 drop averages about 114 and peaks near 155 orders. More than about 150 in one drop cannot finish in 15 minutes. At 1.6 times: about 92% to 94% on time, slowest 22 to 24 min. Two engines: 100%, slowest about 10 min.
   - The work **agrees**
9. PACKAGE. OPT-06 19,800 + OPT-08 26,900 + OPT-09 4,800 + OPT-10 9,600 = 61,100. Socket change 1,850 + replication settings 1,850 + recovery retest 3,600 = 7,300. Total 68,400; 27,600 unspent. Adding OPT-07 gives 103,100, over by 7,100. Other labor counts are acceptable if explained. No-charge items: stop the NUL job, change the index job, TTL to 300 s or less, delegated authority to declare, parallel recovery steps, certificate alarms, five-day notice rule, KPI reporting on Schedule C definitions. OPT-05 with 08, 09 and 10 is 112,800 before labor and does not fit.
   - The work **differs, and the work is right**: US\$72,100 also charges the log and index job changes at US\$1,850 each; explained, defensible and within the allowance.
10. DATES. Order 16 March: OPT-09 ready 30 March and OPT-08 20 April (both Dallas-only work, allowed in the freeze); OPT-10 ready 6 April, installed 26 April or 3 May; OPT-06 ready 27 April, cutover 3 May; TTL at once. Without consent the socket change, replication settings, index job and log job wait until after 19 April, first window 26 April. With written consent the log job can stop immediately (no outage) and the socket change can be made in a Sunday window in March (30 to 45 minutes), sparing the peak season, when timeouts cost 157 minutes in January alone. All can be in place by 1 June, with C7 ready before 1 October. Other sequences within these limits are acceptable.
   - The work **agrees**
11. BVM TO DO. Approve the package; consent to the freeze exception; permit 192.0.2.40-42 on its firewall; decide on the extra \$7,100 for the firewall; join the retest.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Four-socket limit. Inventory shows MCA-SQL01 with 16 sockets of 1 core and SQL Server 2019 Standard; the performance file shows cpu00-03 saturated and the rest idle; the system description dates the trouble to the July 2025 conversion from a physical two-socket server. The limit itself (the lesser of 4 sockets or 24 cores) is professional knowledge and is in none of the files. The register, team and storage vendor all blame storage. A professional changes the socket layout and buys nothing.
- Replication is limited by TCP window, not bandwidth. Window (inventory), round-trip time (network extract) and transfer rate (cycle log) must be put together. The carrier recommends a larger circuit. Fixing the window is not enough: the 15-minute interval by itself cannot give 15 minutes, and the nightly index rebuild outruns even the corrected link.
- Broken log chain. 35 rows among about 3,500 in the msdb export have device NUL; the job list calls the job housekeeping. Every backup job reports success and the monthly restore test uses only the full backup. A professional knows that a normal log backup to NUL discards part of the chain, and that a later differential bridges it.
- Recovery test that passed but proved little. It began after declaration, used the McAllen domain controller and used hosts files. Combine the test report, the inventory (no Dallas domain controller) and the DNS zone (86,400 s lifetime). BVM's own firewall rule also blocks the Dallas addresses.
- Two carriers, one conduit. Circuit records and two incident notes show the shared route. OPT-14 looks cheap and diverse but uses the same handhole; OPT-05 is truly separate but late and too dear.
- Everything desirable does not fit. The necessary items come to about \$68,400; the second firewall takes it to about \$103,100 against \$96,000. The worker must leave a single point of failure and say so, or ask for about \$7,100 more.
- EDI passes today but fails at 1.6 times volume, because orders arrive in drops through a single queue. Average use of under 5% is misleading.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 7 | Availability (C1) is recalculated month by month from the incident register, not taken from the KPI report. | Downtime minutes and availability: Aug 96 (99.785%), Sep 42 (99.903%), Oct 41 (99.908%), Nov 130 (99.699%), Dec 220 (99.507%), Jan 227 (99.491%). Two months pass and four fail. Allow 1 minute per incident for rounding. This needs the 25 Nov overlap counted once (28 min), the 22-minute overrun on 12 Oct counted, and the short-notice work of 18 Jan (70 min) counted. |
| c2 | 5 | C2 and C3 today are measured as Schedule C defines them, and the reported 1.88 s is corrected. | C2: about 93.6% of January calls between 05:00 and 21:00 finished within 2.0 s (16,988,286 of 18,149,231), so it fails by about 1.4 points. Says that averaging hourly 95th percentiles across all hours hides this. C3: 100% of the 8,190 BVM orders acknowledged in time, slowest about 13.6 minutes, so it passes. |
| c3 | 12 | Afternoon timeouts are traced to SQL Server Standard using only four of the 16 processors. | States that SQL Server 2019 Standard can use at most four sockets, that the VM presents 16 one-core sockets, and so only 4 cores work. Evidence: cpu00-03 near 99% while cpu04-15 sit near 2%, which is the 26% total. Fix: same 16 vCPUs presented as 4 or fewer sockets (4x4, 2x8 or 1x16), power-off needed, no new license. |
| c4 | 6 | Options OPT-01, OPT-02 and OPT-03 are advised against with correct technical reasons. | OPT-01: array reads take under 3 ms at the worst moments and it runs at under 40% of rated IOPS. OPT-03: built to the one-core-per-socket standard it would still use 4 cores, and Standard caps the buffer pool at 128 GB, so extra RAM is wasted. OPT-02: would lift the limit but costs \$118,400, over the allowance, for what a setting change gives. |
| c5 | 7 | Real data-loss exposure (C4) today is worked out from the replication log, including the nightly peak. | Exposure is measured from one usable snapshot to completion of the next: interval plus transfer. It exceeds 15 minutes in essentially every cycle: typically about 23 minutes, up to about 115 minutes on busy afternoons, and 4.2 to 5.1 hours in the early morning (maximum about 309 min on 7 Jan). C4 fails. |
| c6 | 8 | Slow replication is attributed to the 256 KB TCP window over 22 ms, not to circuit size. | Shows 256 KB / 22 ms = about 95 Mbps, matching the log (94 Mbps) and the single-stream test, while eight streams reached about 755 Mbps. Recommends a window of at least 2 MB (about 3 MB fills 1 Gbps; up to 8 MB allowed). Advises against OPT-04, which would change nothing. |
| c7 | 8 | The C4 remedy combines all three changes: larger window, shorter interval and a changed nightly index job. | All three given, with reasons: at 700 Mbps a 15-minute interval still leaves about 16 to 17 minutes; an interval of 10 minutes or less is needed (5 gives about 6, 10 gives about 11.5). The index rebuild (about 8 GB/min against about 5.25 GB/min the link can carry) would still push exposure to roughly 25 to 45 minutes, so it must be selective, spread or throttled. |
| c8 | 10 | Finds that the 02:40 housekeeping job breaks the log backup chain every day, so C6 fails. | Identifies the nightly log backup written to device NUL (35 in the file, 31 in January), so later log backups cannot be restored until that night's 21:30 differential or full. About 19 hours of every 24 cannot be recovered to a point in time, despite 100% job success. Remedy: stop the job. Also notes both repositories are open to a domain administrator and recommends OPT-08. |
| c9 | 9 | True recovery time (C5) is rebuilt from the test report, adding what the test left out. | Rejects the 3 h 05 pass. Adds up to 60 min to declare and 95 min to restore identity services (no Dallas domain controller): 4 h 50 at best, 5 h 40 done in sequence. Adds DNS lifetime of 86,400 s, so BVM may wait up to 24 h more. After OPT-09, TTL 300 s or less, and steps 5 and 6 in parallel: about 3 h 50. Sequential is about 4 h 10 and fails, so parallel work or faster declaration is needed. |
| c10 | 6 | Sees that both circuits share one conduit, and chooses the path-diverse option that fits money and date. | CKT-A and CKT-B share conduit C1, handhole HH-2207 and the Nolana duct bank, causing 96 and 118 minutes in Aug and Dec. Rejects OPT-14 (same handhole). Chooses OPT-06 (\$19,800, 6 weeks) over OPT-05 (\$71,500, 22 weeks, about mid-August, and unaffordable with the other necessary items). |
| c11 | 7 | Growth to 1.6 times (C7) is modeled for both EDI and the database. | EDI: with one engine about 92% to 94% on time, slowest about 22 to 24 min, so it fails although it passes today and averages under 5% use. Two engines (OPT-10) restore 100%, slowest about 10 min. Database: peak demand of about 4.5 cores rises to about 6 (accept 5.4 to 7.2), under half of 16 once the socket fix is made, so no larger server is needed. |
| c12 | 6 | One costed package is put forward within \$96,000, with the firewall trade-off stated openly. | OPT-06, 08, 09 and 10 (\$61,100) plus charged labor and a retest: about \$68,400 (accept \$63,000 to \$76,000). States that adding OPT-07 (\$34,700) goes about \$7,100 over, and that without it C1 rests on no firewall stop longer than about 43 minutes. Recommends a way forward, such as seeking the extra sum. |
| c13 | 5 | Dates respect the freeze and windows, and the needed BVM decisions and actions are set out. | Orders from 16 March; work in 26 April, 3, 17 or 31 May windows. Asks for written freeze consent for at least one no-regret fix (stop the log job, or the socket change) rather than leaving it through peak season. Asks BVM to permit the Dallas addresses (192.0.2.40-42) in its firewall, which now allows McAllen only. |
| c14 | 4 | Page one can be understood and acted on by a non-technical committee member. | Page one alone gives each requirement C1 to C7 as met or not met, the causes in plain words, the package and its total cost, what stays at risk, and the decision asked for. Figures agree with the workbook, whose calculations can be followed (live formulas or shown steps). Report is ten pages or fewer. |

Fatal mistakes:

- Tells the Committee that the platform already meets data-loss, site-recovery or corruption-recovery requirements (C4, C5 or C6) on the strength of the reported KPIs or the "Passed" test.
- Rests the package on the all-flash array (OPT-01) or the larger server as the cure for the timeouts, so the money would be spent and the outages would continue.
- Recommends a package over \$96,000 without saying that it exceeds the allowance.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
