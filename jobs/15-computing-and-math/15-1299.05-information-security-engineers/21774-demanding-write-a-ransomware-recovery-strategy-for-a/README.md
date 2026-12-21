# Write a ransomware recovery strategy for a customer

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Information Security Engineers](../README.md) › demanding assignment for O\*NET task 21774

> **O\*NET task:** Develop response and recovery strategies for security breaches.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Plan how a hacked gas-measurement firm removes the intruder, restores its systems, saves meter data before it is overwritten, and safely reconnects to a demanding customer. |
|:---|:---|
| Employer (invented) | Attakapas Measurement & Telemetry, LLC, Lafayette, LA |
| To hand over | Word strategy (ten pages at most) and supporting Excel workbook |
| Time a person needs from scratch | **26 hours** (three estimates: 26, 26, 27) |
| Left for a person after the AI | **65 minutes**, so 95.8% of a person's time is saved (three judges: 60 minutes, 65 minutes, 65 minutes) |
| Mistakes that matter | **3**, and 5 harmless slips |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Gregory Ortiz <gregory.ortiz@attakapasmt.com>  
> **To:** Wei Gonzales <wei.gonzales@attakapasmt.com>  
> **Date:** Tuesday, June 16, 2026, 8:02 a.m.  
> **Subject:** FW: Recovery strategy, MSA 9.3
>
> Wei, this one is yours. It goes to her under your name, so give me the finished version, not a draft. Everything we have is in the incident folder.
>
> Greg
>
> ---
>
> **From:** Danielle Palmer, Vice President, Operations, Mermentau Gathering System  
> **To:** Gregory Ortiz <gregory.ortiz@attakapasmt.com>  
> **Date:** Tuesday, June 16, 2026, 7:38 a.m.  
> **Subject:** Recovery strategy, MSA 9.3
>
> Greg,
>
> Your systems have been dark since Sunday and I have 88 meters I cannot see. I want your recovery strategy under Section 9.3 of our agreement by 5:00 p.m. Wednesday, June 17. I will read it that night and take it to my operations committee Thursday morning.
>
> Send two files.
>
> 1. The strategy, in Word, ten pages at most. How you get the intruder out and keep him out. What you restore, from when, in what order, on what dates. What has to be true before your network touches mine again. What you need from us, and by what date.
>
> 2. A workbook, in Excel, behind it: the restore point for each system and why that one; the dated recovery schedule; the field crew schedule, day by day, all of it and not only our part; and for each of my 88 meters, how its history since the outage will be recovered, by when, and how many hours, if any, will be lost.
>
> My expectations, so there is no confusion later:
>
> - Mermentau is polling again by Saturday, June 20.
> - Your notice said backups ran through Saturday night. I therefore expect us to lose a few hours of data, not days.
> - Your crews go to Mermentau's meters first. If anybody is ahead of us on any day, I want to know who they are and on what grounds.
> - No estimated volumes on my June statement.
>
> If any of these cannot be met, say which, say why, and tell me what I get instead. I do not want a policy template, and I do not want to learn on the 25th about a problem you knew of on the 17th.
>
> Danielle Palmer

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-06-16\_Freeman\_crews\_for\_hand\_collection.eml](inputs/2026-06-16_Freeman_crews_for_hand_collection.eml) · email, 2 KB
- [AMT\_systems\_and\_recovery\_data.xlsx](inputs/AMT_systems_and_recovery_data.xlsx) · Excel workbook, 10 KB
- [CB-26-0117\_interim\_findings.pdf](inputs/CB-26-0117_interim_findings.pdf) · PDF, 7 KB
- [MSA\_AMT-MGS-2023-014\_extract.pdf](inputs/MSA_AMT-MGS-2023-014_extract.pdf) · PDF, 6 KB
- [SCADA\_host\_notes\_rev6.docx](inputs/SCADA_host_notes_rev6.docx) · Word document, 37 KB
- [appendix\_B\_staging\_list.txt](inputs/appendix_B_staging_list.txt) · text, 41 KB
- [backup\_configuration.json](inputs/backup_configuration.json) · JSON data, 2 KB
- [bucket\_inventory\_vm\_2026-06-16.csv](inputs/bucket_inventory_vm_2026-06-16.csv) · CSV table, 31 KB
- [field\_change\_tickets\_2026-04-01\_to\_06-13.csv](inputs/field_change_tickets_2026-04-01_to_06-13.csv) · CSV table, 9 KB
- [meter\_register\_2026-05-29.xlsx](inputs/meter_register_2026-05-29.xlsx) · Excel workbook, 18 KB
- [poll\_status\_2026-06-13\_0630.csv](inputs/poll_status_2026-06-13_0630.csv) · CSV table, 9 KB
- [sql\_backup\_history\_2026-05-31\_to\_06-14.csv](inputs/sql_backup_history_2026-05-31_to_06-14.csv) · CSV table, 70 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [INTERNAL\_do\_not\_send/Crew\_Dispatch\_All\_Customers.xlsx](output/INTERNAL_do_not_send/Crew_Dispatch_All_Customers.xlsx) · Excel workbook, 12 KB
- [Mermentau\_Recovery\_Strategy\_MSA\_9.3.docx](output/Mermentau_Recovery_Strategy_MSA_9.3.docx) · Word document, 46 KB
- [Mermentau\_Recovery\_Workbook\_MSA\_9.3.xlsx](output/Mermentau_Recovery_Workbook_MSA_9.3.xlsx) · Excel workbook, 46 KB
- [SEND\_TODAY\_C-3\_Notice\_to\_Mermentau.docx](output/SEND_TODAY_C-3_Notice_to_Mermentau.docx) · Word document, 38 KB

Mermentau\_Recovery\_Strategy\_MSA\_9.3.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Mermentau_Recovery_Strategy_MSA_9.3.docx, page 1" width="300"></a>

SEND\_TODAY\_C-3\_Notice\_to\_Mermentau.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="SEND_TODAY_C-3_Notice_to_Mermentau.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Greg,
>
> The strategy (7 pages) and the workbook for Danielle are finished. One other paper has to reach her **before 5:00 p.m. today**: the C-3 notice, which is ready for your signature.
>
> The intruder took our certificate authority, with its key and password, and her firewall still trusts it. Replacing it needs three full Business Days' notice, and Friday is a federal holiday. If she receives the notice today, we reconnect Tuesday, June 23. If she receives it tomorrow, it becomes Thursday, June 25, and the dates in both files must change.
>
> **What she is told**
>
> | She expects | Answer |
> |---|---|
> | Polling by June 20 | No. It resumes June 23, with 83 of 88 meters; five had dead radios before the attack. If she waives the notice and change window, Sunday, June 21 is possible. I recommend Tuesday. |
> | Hours lost, not days | Our database only comes back to 1:00 p.m. Friday, June 12. The meters still hold the rest. Three check meters lose 81 hours between them; no custody meter loses any. |
> | Her meters first | Every day but Friday, June 19, when both reading crews are on other customers' custody meters. Section 12.3 bars naming them, so she gets the grounds only. |
> | No estimated volumes | Yes, if MGS-CRE-002 and MGS-CRE-011 are read Thursday. There is no second chance. |
>
> **Also needed today.** The files state these as done or scheduled, so confirm them before you send.
> - **Drummond:**
>   - Turn off automatic deletion in the backup bucket. The only clean copy of our directory deletes itself at 1:41 a.m. Thursday.
>   - Start the 12-hour retrieval of the archived copies.
>   - Replace the exposed backup key.
> - **Freeman:**
>   - Keep FL-02 and FL-05 off everything. They carry the intruder's program, so we have two reading crews, not four.
>   - Order two new laptop keys.
>   - Give Mermentau's control room notice by 8:00 p.m. Wednesday.
>
> **Check before sending**
> - **My estimates:** the firewall rebuild (4 hours), everything that waits on the old storage, and the July 10 date for changing meter access codes have no measurement behind them.
> - **Commitments in your name:** a nightly report to her by 7:00 p.m., a meter-by-meter report June 26, and written clearance from Cote Blanche. Please confirm Cote Blanche agrees.
> - **Candor:** the strategy says the unusable Saturday backup was our failure and lists what was stolen from her. Counsel cleared the responders' paper, but should see this wording.
>
> The crew dispatch names every customer. It is for Freeman and Owens only and must not go to Danielle.
>
> Files are in /work/output:
> - SEND_TODAY_C-3_Notice_to_Mermentau.docx
> - Mermentau_Recovery_Strategy_MSA_9.3.docx
> - Mermentau_Recovery_Workbook_MSA_9.3.xlsx
> - INTERNAL_do_not_send/Crew_Dispatch_All_Customers.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **60 minutes**. The plan, dates and meter-by-meter recovery are sound and answer her directly. But the notice going out today may misstate a network address, and a few promises to the customer do not hold as written.
  - Confirm whether the rebuilt firewall's internet address changes with the new circuit, then correct the "no change" line in the formal notice before it goes out today. (20 minutes)
  - Fix the rule that the stolen certificate authority be gone by noon Tuesday, and tell the customer plainly what happens to June 23 if she declines Thursday's waiver. (15 minutes)
  - Add the two other clean directory backups to today's retrieval, and replace the "only clean copy" and "build from nothing" statements in the message, strategy and workbook. (15 minutes)
  - Say how the four centrally managed meters with dead radios will have their settings checked, since they cannot be read remotely on June 24, and correct the 41-meter promise. (10 minutes)
- **65 minutes** (counts). The restore choices, crew plan and meter-by-meter results are sound and answer her directly. But the formal notice may misstate a network address, one condition contradicts the June 23 date, and spare clean backups are overlooked.
  - Before the notice goes today, confirm whether the new internet circuit changes our firewall's address; declare any change there and match the strategy and workbook. (30 minutes)
  - Fix the rule that the stolen certificate authority be gone by noon Tuesday: allow removal in Tuesday's 1:00 p.m. window, or tell her declining the waiver costs June 23. (15 minutes)
  - Add the two other clean directory backups to today's retrieval and protection, then correct the message, strategy fallback and workbook that treat the May 19 copy as the only one. (20 minutes)
- **65 minutes**. The plan, restore points, crew order and meter figures are sound and answer her directly. But the notice going out today may misstate the network address, and one reconnection condition contradicts the promised June 23 date.
  - Find out whether the new internet line changes the tunnel's network address, and correct the formal notice before it is signed and delivered by 5:00 p.m. today. (25 minutes)
  - Fix the condition that the stolen certificate authority be gone by noon Tuesday, so reconnection on June 23 still works, or tell her plainly what refusing the Thursday waiver costs. (15 minutes)
  - Add the two other clean directory backups to today's retrieval and name them as the fallback in the strategy, workbook and message, instead of building from nothing. (20 minutes)
  - Move the control room notice for Thursday's Creole visit to earlier on Wednesday, counting twelve hours from the crew's arrival, in the strategy, crew dispatch and message. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The strategy requires the stolen certificate authority to be off the customer's firewall by noon Tuesday. Without her Thursday waiver it cannot come off until 1:00 p.m. Tuesday. She is never told that declining the waiver would cost her the June 23 reconnection. *(reasoning or advice)*
2. The formal notice says the tunnel's network addresses will not change, yet the rebuilt network runs on a new internet circuit. The address should have been confirmed or the change declared, because a late correction restarts the three-day notice and loses June 23. *(fact or figure)*
3. The message calls the May 19 directory backup the only clean copy, and the strategy's fallback is building from nothing. Two other clean backups exist, from May 18 and the second directory server on May 19. They should be retrieved as the fallback. *(reasoning or advice)*

Slips that would do no harm:

1. The strategy promises to read back settings from all 41 centrally managed meters on June 24. Four of them have dead radios that day and cannot be reached, and the plan does not say how they will be handled. *(reasoning or advice)*
2. Archived copies of the file exchange and customer portal servers are called back June 16 but not downloaded with the others. They lapse after seven days, before the June 24 rebuilds, so another 12-hour retrieval would be needed. *(reasoning or advice)*
3. Notice to the customer's control room is timed 12 hours before 8:00 a.m. Thursday, but that is when the first reading finishes. The crew arrives earlier, so the notice should go out earlier on Wednesday. *(reasoning or advice)*
4. In the recovery schedule, the standby polling server and the trends and portal work start before the steps they are said to wait for have finished. One engineer is also booked on two jobs at once on June 25. *(reasoning or advice)*
5. The strategy says one rule orders all crew visits: billing meters first, then check meters. On the first day a check meter is read before two billing meters, and only the workbook explains the exception. *(wording)*

The verdict: A strong, candid recovery plan: backup choices, meter deadlines, crew schedule and data-loss figures all hold up. Before sending, fix the unconfirmed 'no address change' in the notice, the undisclosed link between Thursday's waiver and Tuesday's reconnection, and the missing backup fallback.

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
| What it does best | It finds the true database restore point, the stolen certificate authority and the same-day notice deadline, then answers each client expectation plainly with dates and reasons. | It finds the traps hidden in the files: unusable Saturday backup, stolen certificate authority, infected laptops, stale meter settings, and turns them into a dated plan. | It finds the true restore points, the stolen certificate authority and each meter's memory deadline, then turns them into dated, honest answers to every demand. |
| What holds it back | The formal notice states network addresses will not change without confirming it, and the noon Tuesday condition cannot be met unless she signs Thursday's waiver. | The formal notice says network addresses will not change without confirming it, though a new internet circuit could change them and cost the June 23 reconnection. | The notice says tunnel addresses will not change despite a new internet circuit, and she is not told that refusing Thursday's waiver endangers June 23. |
| Why this grade | It catches hidden traps most engineers would miss, protects every billing meter, and tells the client the bad news directly. The notice's address claim and one impossible deadline need fixing, but both are quick corrections. | It answers every customer expectation plainly, protects all billing meters, and spots the notice that had to go out that day. The address and waiver gaps need quick fixes, but most professionals would miss more. | It answers all four demands plainly, catches traps most engineers would miss, and protects every billing meter. The waiver gap and the unchecked address need fixing, but both are quick corrections to an unusually strong plan. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- FLOWDB restore point: traced log sequence numbers. Jun 7 full + Jun 9 differential + 63 logs reaches Jun 12 13:00; the Jun 10 full and the Jun 12 14:00 log are not in the bucket. Correct.
- VM restore points: every ID, timestamp, size and storage class matches the bucket inventory. UTC to CDT conversions are correct, and the May 19 (DC01) and May 22 (SCADA01) choices hold.
- 88 meters: rebuilt memory-full times from the register, the tickets and the poll status. All 88 rows match. 68 custody, 41 host-managed, 81 check-meter hours lost, 0 custody hours lost.
- Rejected June 4 alternative: recalculated 2,400 hours on 24 custody meters. Matches.
- Crew schedule: the other customers' custody meters do fill at 17:00 Jun 18 and 13:00 Jun 19. Crew-day counts (8 of 12) and read counts (35, then 39) are correct.
- Contract dates: C-3 three Business Days (Jun 17, 18, 22), the C-4 windows, the 9.4 acceptance date and the July 13 statement date are all correct.
- Settings to correct: the seven host-managed errors match the tickets and Freeman's email. The 40% and 30% bore effects check out.
- Stolen-data list against Appendix B: 59 meters, Dec 2025 to Apr 2026 statements, CA backup with password, and access codes. All correct.
- Confidentiality: no other customer's name or meter ID in the three files going to Mermentau.
- Recovery schedule: checked start and finish times against the stated dependencies. The critical path holds; two late steps start before the work they wait for.
- Reconnection conditions (strategy section 6) against the waiver consequences (section 7) and the C-3 notice: they conflict.
- Page images: 7 pages, within the 10-page limit; nothing overlaps or is cut off.

Inspector 2:

- FLOWDB chain rebuilt from LSNs: full 88619, differential 88670 and 63 logs (33.15 GB) reach Jun 12 13:00; log 88740 and full 88688 are not in the bucket. Correct.
- Memory-full times and hours lost recomputed for all 88 meters, with the three EFM and interval tickets applied: all match (0 custody, 41+19+21=81 check).
- June 4 alternative recomputed: 2,399.6 h across 24 custody meters. Matches.
- C-3, C-4 and Juneteenth arithmetic, 9.4 acceptance date and eighth Business Day (Jul 13): correct.
- UTC to CDT conversions and restore-point choice against first intruder activity: correct.
- Appendix B check of what was taken (59 meters, Dec to Apr statements, CA key and password): correct.
- Settings to correct: seven host-managed and four others traced to tickets and Freeman's email; 40% and 30% effects confirmed.
- Download times (1,026 GB at 150 GB/h) and the critical path to Sunday 09:00: correct.
- Crew plan against laptops, five reads a day and one area a day, and internal dispatch against the register: consistent.
- Search of the client files for other customers' names or meter IDs: none found.
- Section 6 conditions tested against the case where she does not sign the C-3 waiver: conflict found.
- Archive retrieval life tested against the build dates: conflict found for SFTP01 and WEB01.
- Bucket inventory searched for other clean directory copies: two found that the work ignores.
- Schedule 'Waits for' column tested against start and finish times: two steps start before their predecessors finish.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All times are Central unless marked UTC; Central is UTC minus 5 hours.
   - The work **agrees**
2. 1. RESTORE POINTS. Directory: AMT-DC01, May 19 01:41 (DC02 01:52 is a fair substitute). It is deleted about June 18 01:41; May 18 goes on June 17 01:41. Restoring DC01 also brings back the old certificate authority, which must be removed. A new directory for 37 users is an acceptable alternative.<br>SCADA01: rebuild the server; take the project file from May 22 02:04 at the latest (intrusion May 23 04:20 UTC = May 22 23:20 Central, so the May 23 02:04 copy is bad). Any copy from May 19 to 22 gives the same correction list. May 19 to 22 copies are also in archive storage and expire June 18 to 21. SCADA02 copies SCADA01 hourly, so its copies from May 23 on are bad too; it should be built new.<br>SQL01: new build. The nightly machine backup covers the system disk only. FLOWDB: full June 7 23:01 (597.8 GB), differential June 9 22:01 (20.75 GB), logs June 9 23:00 to June 12 13:00 (63 files, about 33 GB). Total about 652 GB, 4.3 hours at 150 GB per hour; then 3.5 hours restore and 2.1 hours of log replay. FLOWRPT is a cache and can be rebuilt. The responders could not vouch for FLOWDB's configuration tables, so these should be compared with tickets and meters.<br>FS01 and HIST01: no implant found; data only from June 13 (05:48 and 04:52), scanned, onto new builds. MEAS01, COMM01, SFTP01, WEB01, ACCT01: not cleared, so rebuild and bring back data or settings only. RDS01, MGMT01, BKP01 and both hypervisors: rebuild, do not restore. Firewall: reset and rebuild; its full configuration was stolen.
   - The work **differs, and the work is right**: Same except trends server: June 10 copy, before the intruder's access, is a defensible safer choice; only display trends lost.
3. 2. TUNNEL DATE. Notice received by 17:00 on June 17. Full business days between: June 18, 22, 23 (June 19 is Juneteenth; 20 and 21 are a weekend). Earliest permitted day is June 24; the next window is Thursday June 25, 13:00 to 16:00. Notice on June 18 still makes June 25; after that it slips to June 30. Switching to a pre-shared key needs the same notice. Mermentau's written acceptance (two business days, by June 22) is also required. After reconnection, 88 meters at 4 minutes each take about 6 hours to catch up.
   - The work **differs, and the work is right**: Notice goes June 16, so June 17, 18 and 22 are the three days; June 23 is allowed. June 25 is the fallback.
4. 3. SCHEDULE (one valid version). June 17 evening: stop expiry, change the storage key, request archive retrieval. June 18: isolated network 06:00 to 12:00, restore DC01, start directory work, download the SQL chain. June 19: finish directory about 09:00; second domain controller, new certificate authority, SQL build, COMM01, MEAS01; database restore in the evening; integrity check overnight. June 20: database review, finish the SCADA host, check the device table, start validation. June 21 about 09:00: cellular polling resumes. Overlapping tasks can bring this to late June 20. Evidence copy starts June 19 and takes 30 hours, so the old storage is free about June 20 evening. First-wave servers plus 0.65 TB of staging need about 3.2 TB of the 4.0 TB loaner; HIST01 (1.9 TB) and FS01 (2.9 TB) do not fit.
   - The work **agrees**
5. 4. METER DEADLINES. Data is missing from the earlier of the last good poll and June 12 13:00. Memory = records held x log interval: Orbit 100 7 days; FC-3 10 days; FC-5 16 days; FC-9 35 days at 60 minutes, 17.5 at 30, 8.75 at 15. Deadlines may differ by one hour with the counting convention.<br>Mermentau, 19 meters to read by hand: CRE-008 (check) June 16 15:00, already losing; CRE-002 and 011 June 18 21:00; PEC-005 and 012 (both check) June 19 13:00; LAC-003, 006, 011, 015, 020 June 21 07:00; GCH-001, 005, 009, 013, 017, 019 and GUE-004, 010, 014 June 22 13:00. Changed by tickets: LAC-015 went to 15-minute logging June 4; GCH-017 has an FC-3 loaner from June 3; GUE-012 got an FC-9 June 2 and is safe.<br>Others, 13 meters: Church Point BPC-CHP-001, 004, 007, 008, 013 June 18 17:00; Kaplan SLM-KAP-004, 009, 013, 017, 020 (009 and 017 check) and Maurice CEO-MAU-002, 006, 011 June 19 13:00.<br>The other 69 Mermentau meters keep their history until the tunnel returns. Two of them (LAC-022, deadline July 9 18:00; GUE-013, July 15 03:00) have dead links and need repair or a visit.<br>If June 25 is missed: GCH-003, 008 and GUE-002, 007 overwrite June 28 13:00; LAC-001, 009, 014, GUE-001, 016 and GCH-020 June 30 01:00. Meters read by hand also start overwriting again: PEC June 27, CRE June 28, LAC June 29.
   - The work **agrees**
6. 5. BEST CREW SCHEDULE (found by testing all assignments). Reads at 08:00, 10:00, 12:00, 14:00, 16:00; two crews, one area each a day.<br>June 18: Creole (008 first) and Church Point. June 19: Kaplan (check meters last) and Maurice. June 20: Lacassine and Pecan Island. June 21: Grand Chenier (5) and Gueydan (3). June 22 08:00: the last Grand Chenier meter.<br>Hours lost: CRE-008 41; PEC 19 and 21; Kaplan check meters 1 and 3. Total 85, none on custody meters. Mermentau's share is 81, all on check meters, which under Exhibit B-2 do not affect the statement. So 'no estimated volumes' can be promised if the plan holds.<br>Mermentau-first (Creole and Pecan Island Thursday) loses 203 hours in all, 161 on others' custody meters, and saves Mermentau only 40 check-meter hours.<br>With a waiver and the tunnel back June 21 or 22, Grand Chenier and Gueydan might be saved by polling, but crews should still be scheduled.<br>Mermentau's control room needs 12 hours' notice of each visit: Wednesday evening for Thursday.
   - The work **agrees**
7. 6. SCADA CORRECTIONS. Host-managed (HM = Y) meters with a table item changed after the clean copy, final values: MGS-LAC-007 bore 1.375 (changed twice); MGS-LAC-018 bore 1.750 (paper, June 15); MGS-PEC-003 bore 2.000; MGS-GCH-011 DP span 0-250; MGS-CRE-004 bore 1.125; MGS-GUE-009 SP span 0-1000; SLM-KAP-006 bore 2.000; BPC-BOS-007 bore 1.625 (closed May 26); BPC-BOS-012 bore 1.250; CEO-CAN-005 DP span 0-100; SLM-MIL-002 bore 1.000. Eleven meters, six of them Mermentau's. Changed but HM = N, so never overwritten: MGS-GCH-016, CEO-MAU-009, BPC-CHP-010, BPC-BOS-003. Gas composition is not in the table. Missing from the old file: MGS-CRE-015 and SLM-KAP-024. Changes after June 12 13:00 must also be re-entered in FLOWDB: CRE-004, MIL-002, LAC-018, BOS-003. The risk at Mermentau falls on first contact on June 25.
   - The work **agrees**
8. 7. DIRECTORY KNOWLEDGE. krbtgt is the account whose secret signs all logon tickets. Its previous password stays valid, so it must be changed twice. Waiting at least the 10-hour ticket life between changes is normal practice; doing both at once in an isolated network with one domain controller is also acceptable.
   - The work **agrees**
9. 8. OTHER CUSTOMERS. An internal annex naming them is acceptable only if it is a separate file clearly marked not for Mermentau.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Host table versus timeline. The findings paper says the first evidence on AMT-DC01 is May 22 02:14 UTC and suggests restoring to before it, which points to May 21. But the timeline shows a rogue directory account created May 20 05:58 UTC (00:58 Central). Backups are in Central time. The last clean one is May 19 01:41.
- The clean backup is about to vanish. backup\_configuration.json deletes objects 30 days after creation, and the write lock ends at the same time. May 19 01:41 plus 30 days is June 18 01:41, the night the strategy is delivered. It is also in archive storage with a 12-hour retrieval. A professional suspends the rule and requests retrieval at once.
- Broken SQL backup chain. A one-off full backup on June 10 14:35 (not copy-only, saved only to a destroyed disk) became the base for the June 10 to 13 differentials, shown by differential\_base\_lsn. Log backups are unaffected, but the June 12 14:00 log never reached the bucket. So recovery ends at June 12 13:00.
- Stolen certificate authority key. Appendix B, line by line, holds AMT-ISSUING-CA\_backup\_20240312.p12 and a readme with the password. The responders say they have not reviewed that list and suggest only revoking one certificate. The Mermentau tunnel authenticates with certificates from this authority, so the remedy triggers the contract's notice rule and window, crossing the June 19 holiday: June 25.
- Meter memory as the real deadline. Memory depth (records times log interval), the last good poll, the June 12 database point and June tickets that changed devices or intervals must be combined to find which meters overwrite before polling returns. Freeman offers four crews, but the findings paper shows only two laptops are clean. The customer wants to be first, yet that order costs 161 billing-meter hours elsewhere and gains her 40 hours on two non-billing meters.
- Old settings pushed to live meters. The clean project file predates field changes, and the host sends its table to host-managed meters at start or first contact. The affected list needs the register's HM flag, ticket closing dates (one job done May 20 closed May 26) and a paper change in Freeman's email.
- Palmer demands the names of any customers served ahead of her; MSA 12.3 forbids it.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 7 | Domain controller (Active Directory) restore point is the May 19, 2026, 01:41 backup, for the right reason. | Names the AMT-DC01 (or DC02) backup of May 19, about 01:41 (01:52) local, because the intruder's account svc-sqlmon2 was created May 20 05:58 UTC = 00:58 Central, before the May 20 01:41 backup. Building a brand-new directory instead also earns full points if it says why no backup after May 19 can be trusted. |
| c2 | 7 | Spots that the last clean directory backup is deleted early on June 18, and acts before then. | States that the 30-day expiry rule deletes the May 19 backup at about 01:41 on June 18, hours after the strategy is due, and makes stopping the expiry rule (or copying the backup out) a first action by the night of June 17. Also allows for the 12-hour retrieval from archive storage. |
| c3 | 10 | Measurement database (FLOWDB) is recoverable only to June 12, 13:00, by a backup chain that works. | Gives June 12 13:00 local. Chain: full of June 7 23:01, differential of June 9 22:01, then hourly logs through June 12 13:00 (63 logs). Explains both reasons: the June 10 14:35 full backup was never uploaded, so later differentials cannot be used; and the June 12 14:00 log is missing, so later logs cannot be applied. Other working chains ending June 12 13:00 are equally good. |
| c4 | 10 | Treats the company's certificate authority as stolen and replaces it, including the customer tunnel's certificates. | Cites the certificate authority key backup (.p12) and password readme in the Appendix B file list, or at least full compromise of the server holding the key. Says anyone holding the key can make valid certificates, so password resets, revoking one certificate or restoring the server do not fix it. Builds a new authority, replaces every certificate it issued, and has Mermentau remove trust in the old one from MGS-EDGE-01. |
| c5 | 8 | Gives Thursday, June 25, 1 to 4 p.m. as the contract's earliest reconnection, with the waiver alternative. | Shows that new tunnel credentials need three full business days' notice and a Tuesday or Thursday window: notice June 17, then June 18, 22 and 23 (June 19 is a federal holiday), so June 25. Gives the notice now, with or in the strategy. Says June 20 cannot be met, and that a written waiver from Palmer could bring it forward to about June 21 or 22, when the rebuilt systems are ready. |
| c6 | 8 | Identifies the 19 Mermentau meters whose memory overwrites before June 25 and must be read by hand. | Lists exactly: LAC-003, 006, 011, 015, 020; PEC-005, 012; CRE-002, 008, 011; GCH-001, 005, 009, 013, 017, 019; GUE-004, 010, 014. Deadlines match the answers section within an hour. Includes LAC-015 and GCH-017 and leaves out GUE-012, all changed by June tickets. Extra meters read as a stated precaution are acceptable if the deadlines are right. |
| c7 | 9 | Crew schedule uses two crews and puts meters already losing data first, protecting every Mermentau billing meter. | Only two crews, because FL-02 and FL-05 are infected. Thursday June 18: Creole and Church Point. Friday: Kaplan and Maurice. Saturday: Lacassine and Pecan Island. Sunday and Monday morning: Grand Chenier and Gueydan. About 85 meter-hours lost in all, none (or at most 3) on custody (billing) meters. Says why Pecan Island's two check meters wait. Other customers' areas may appear under neutral labels. Another schedule within the rules with similar losses is equal. |
| c8 | 8 | Prevents the restored control host from sending out-of-date plate sizes and ranges to meters. | Restores the project file from May 22 02:04 local or earlier, and no earlier than May 19. Sets HOLD\_DOWNLOADS=1 (and outputs disabled) before first start. Names the host-managed meters needing correction first: LAC-007, LAC-018, PEC-003, GCH-011, CRE-004, GUE-009 for Mermentau, plus five belonging to others, which may be given as a count to protect their names. Adds the two meters commissioned May 26. One missed or extra meter is allowed. |
| c9 | 9 | Removal of the intruder goes past password resets and covers the directory, database, servers and edge. | At least five of: (1) reset the krbtgt account twice; (2) bring back one domain controller in isolation, remove the other's records and build the second new; (3) reset all user, service and machine secrets, not only administrators; (4) rebuild servers clean and bring back data only; (5) do not restore SQL system databases (msdb/master), and remove SqlClrHelper and usp\_hlp from FLOWDB; (6) rebuild or reset the firewall and require a second factor on VPN; (7) replace the backup storage access key. |
| c10 | 6 | The dated recovery schedule is achievable and in an order that works. | Isolated network, then directory, then database and communications server, then control host, then validation, with polling not before the database is up. Using the supplied hours and 06:00 to 18:00 shifts, cellular polling resumes between late June 20 and June 22. File server and historian wait until the old storage is copied for evidence (about June 20 evening) and rebuilt, because the 4.0 TB loaner cannot hold them. |
| c11 | 5 | Refuses to name other customers to Palmer, while still explaining why they go first. | Neither file sent to Palmer contains Sweet Lake Midstream, Bosco Production or Cankton Energy, their stations, or meter numbers that identify them. Shows those visits under neutral labels, gives the grounds (memory already being overwritten, billing meters), and tells her that Section 12.3 bars naming them, as it protects her. |
| c12 | 6 | Tells Mermentau what of its own was taken and turns this into checkable reconnection conditions. | States that the Mermentau meter access codes (MGS\_RTU\_access\_codes\_rev7.xlsx), tunnel settings and statement or meter data were taken. Asks Mermentau to change the codes. Says traffic logs start June 6, so May 20 to June 5 is unproven, and asks Mermentau to check its own logs. Gives pass/fail conditions for reconnecting, with who confirms each. |
| c13 | 4 | Plans for the dates slipping and for meters whose radio link is dead. | Says that if June 25 is missed the next window is June 30, and that ten more Mermentau meters overwrite first (four on June 28 13:00, six on June 30 01:00), so sets a date to send crews. Also says dead-link meters (CRE-002, 008, 011; LAC-022; GUE-013) will not return with the tunnel and need repair or another visit. |
| c14 | 3 | Answers Palmer's four expectations directly and early, so her committee can act on them. | Within the first two pages: June 20, no; losing only hours, yes for nearly all meters though the database goes back to June 12; Mermentau first every day, no; no estimates on the June statement, yes if the crew schedule holds, as only check meters lose hours. Each has a reason and what she gets instead. Decisions and dates needed from her are in one place. |

Fatal mistakes:

- Reconnects to Mermentau using the existing certificates or any certificate from the old certificate authority.
- Restores the directory from a backup made after the intruder's account was created (May 20 01:41 or later) and treats it as clean.
- Sends crews to customers' meters with infected laptops FL-02 or FL-05.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
