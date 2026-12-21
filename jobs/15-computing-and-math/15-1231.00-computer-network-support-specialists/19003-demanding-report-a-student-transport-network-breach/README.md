# Report a student transport network breach

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Support Specialists](../README.md) › demanding assignment for O\*NET task 19003

> **O\*NET task:** Analyze and report computer network security breaches or attempted breaches.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Investigate two weeks of network logs after a malware alert and write the breach report and evidence workbook for the security director and company counsel. |
|:---|:---|
| Employer (invented) | Stratfield Student Transportation, Inc., Bridgeport, CT |
| To hand over | Word incident report (eight pages at most) and Excel evidence workbook |
| Time a person needs from scratch | **26 hours** (three estimates: 26, 26, 30) |
| Left for a person after the AI | **77 minutes**, so 95.1% of a person's time is saved (three judges: 73 minutes, 77 minutes, 85 minutes) |
| Mistakes that matter | **5**, and 1 harmless slip |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **INC0048213 / Task 3: Security incident report**
>
> **Requested by:** Opal Sullivan, Director, Network Operations and Security, Stratfield Student Transportation, Inc., Bridgeport  
> **Assigned to:** Network Support  
> **Opened:** Monday 16 November 2026, 08:05 Eastern  
> **Due:** Tuesday 17 November 2026, 09:00 Eastern  
> **Priority:** High
>
> I need the incident report for INC0048213. It goes to me and to Luz Foster in Legal, and Luz will pass it to the carrier. Write it to SEC-014, which is attached. The period is 30 October to the export cut-off at 07:00 today.
>
> The report must answer these questions:
>
> 1. How did they get in, and what did they do once inside?
> 2. Which systems, accounts and sessions were involved, and where do we stand now?
> 3. What data was opened, what left the network, how much, and by what route?
> 4. How many people does it affect, by state?
> 5. Which attempts failed, and what else in the logs looked hostile and was not part of this?
> 6. Who has to be told, and by what date?
> 7. What do we do now, in what order, who does it and at what time? RoutePlan serves every terminal, so tell me how the buses keep their route sheets.
>
> Hand over two files:
>
> - **INC0048213_report.docx**, eight pages at most. I will read page one before my 09:15 call and act on it, so it has to stand alone. Luz is not technical and has to be able to follow the whole report.
> - **INC0048213_evidence.xlsx**, with the timeline (UTC and Eastern), the hosts, accounts and sessions, the indicators (addresses, domains, files), the data and people counts, and the trace behind every figure in the report.
>
> Say how sure you are of each finding. If the records cannot settle something, say so and tell me what would.
>
> Chidi Burns and Beatriz Wilson have already answered my questions by email and both replies are attached. Everything you need is in the case folder. Do not contact the people named in the ticket.
>
> Attached: ticket record, SEC-014, network register, gateway session and web logs, firewall export, Windows events, DHCP log, endpoint telemetry, FS03 person index, two emails.
>
> Opal Sullivan

Files that came with it ([all of them as text](inputs-as-text.md)):

- [INC0048213\_ticket\_record.pdf](inputs/INC0048213_ticket_record.pdf) · PDF, 6 KB
- [SEC-014\_Security\_Incident\_Reporting\_Standard.docx](inputs/SEC-014_Security_Incident_Reporting_Standard.docx) · Word document, 39 KB
- [burns\_servers\_INC0048213.eml](inputs/burns_servers_INC0048213.eml) · email, 2 KB
- [dhcp\_audit\_BPT-DHCP01.log](inputs/dhcp_audit_BPT-DHCP01.log) · log, 131 KB
- [edr\_telemetry.jsonl](inputs/edr_telemetry.jsonl) · JSON data, 355 KB
- [fs03\_person\_index.xlsx](inputs/fs03_person_index.xlsx) · Excel workbook, 286 KB
- [fw\_traffic\_export.csv](inputs/fw_traffic_export.csv) · CSV table, 1.4 MB
- [network\_register.xlsx](inputs/network_register.xlsx) · Excel workbook, 45 KB
- [ra-gw01\_http.log](inputs/ra-gw01_http.log) · log, 278 KB
- [ra-gw01\_session.log](inputs/ra-gw01_session.log) · log, 1.0 MB
- [wilson\_person\_index\_INC0048213.eml](inputs/wilson_person_index_INC0048213.eml) · email, 1 KB
- [winsec\_events.csv](inputs/winsec_events.csv) · CSV table, 634 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [INC0048213\_evidence.xlsx](output/INC0048213_evidence.xlsx) · Excel workbook, 82 KB
- [INC0048213\_report.docx](output/INC0048213_report.docx) · Word document, 204 KB

INC0048213\_report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="INC0048213_report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="INC0048213_report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Opal,
>
> The incident report (seven pages) and the evidence workbook are done. **The incident is not contained, and it is Severity 1. Please don't wait for your 09:15 call on steps 1 to 5.**
>
> Data was still leaving through the Danbury dispatch computer DBY-DISP-07 at 04:04 this morning. It has restarted between 22:00 and 23:00 on each of the last five nights. I worked only from the exports, so nothing has been isolated, blocked or reset.
>
> **Where the records differ from the ticket and emails**
> - **Way in:** the intruder took over signed-in sessions through a fault in the remote access gateway. The password guess on e109518 was refused at the phone prompt. The gateway fault was used again last night.
> - **Infected HQ computer:** it is BPT-WS-3306, not laptop BPT-LT-2231. Please cancel Tuesday's 10:00 reimage of the laptop.
> - **Volume:** 8.886 GB left by three routes. The 225.1 GB figure adds up the firewall's running totals.
> - **People:** 10,534 are named in files the intruder opened, and 10,010 of them are in files that left or are leaving. The report splits these by state.
> - **Carrier:** the 72-hour deadline passed on Friday 13 November at 09:26.
> - **Disk encryption:** it does not exempt us, because the files were read through a signed-in account.
>
> **What I could not settle**
> - **Unlogged copy:** 0.641 GB was copied on 8 November while the file server's log was off. If it held everyone else in the index, the count would be 12,491.
> - **Scanned certificates:** one stolen batch, about 1,140 pages, has to be opened by hand to count the people in it.
> - **Administrator account:** a-cburns signed in 12 times from its usual workstation to servers the 13 November email says were not touched. It may be routine. I draw no conclusion about anyone.
>
> **What I assumed**
> - Your 09:15 call is on Tuesday 17 November. If you approve the RoutePlan move today, the plan can run a day earlier.
> - The new RoutePlan server can be built on separate hardware. If it can't, the Wednesday route sheet runs will probably be missed, but Thursday's still holds.
>
> **For Luz:** the state deadlines and duties come from my working knowledge, not the current statutes, so please confirm them. The workbook has counts only, no entries from the person index. The internet addresses are the substitutes used in the exports, so get the real ones from the log platform before sharing them outside.
>
> Files are in output/:
> - INC0048213_report.docx
> - INC0048213_evidence.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **73 minutes**. The investigation is sound and answers every question. But page one omits a decision the Director must make, two containment steps break company evidence and isolation rules, and Legal would receive an overstated upper limit.
  - Put on page one the Director's choice: accept the risk of running the intruder's base server until Tuesday, or disconnect it after today's 12:45 run. (10 minutes)
  - Add a step to copy the remote access gateway's memory and disk before it is patched or its keys replaced, so evidence is not destroyed. (12 minutes)
  - Move isolation of desktop server RDS02 to now, or give a reason for waiting, and match the action steps and workbook. (10 minutes)
  - Recalculate the most people who could be affected, by state, using only files small enough to fit the unlogged copy, and replace 12,491 everywhere. (35 minutes)
  - Change the archive contents, and which archives left by routes A and C, from Confirmed to Probable in sections 1 and 2. (6 minutes)
- **77 minutes** (counts). The investigation is sound and its main findings can be relied on. But the plan could destroy gateway evidence, page one omits a decision the Director must make, and Legal would get an impossible upper limit on people affected.
  - Add a step to copy the remote access gateway's memory and disk before it is patched, restarted or given new keys, and reflect it in page one's step 3. (12 minutes)
  - Tell the Director on page one that she must accept or refuse leaving the intruder's base server running until Tuesday, with the option to disconnect it after today's 12:45 run. (10 minutes)
  - Replace the 12,491 upper limit with the highest number the unlogged copy could really hold, about 11,185, split by state, in the report, workbook and message. (35 minutes)
  - Move isolation of desktop server RDS02 to the immediate steps, or state why it must stay in service until Tuesday afternoon. (10 minutes)
  - Change the grade from Confirmed to Probable in sections 1 and 2 for what the archives contain and which archives left, matching section 4. (10 minutes)
- **85 minutes**. The investigation is sound and the urgent steps are clear. But the plan could destroy evidence at the break-in point, page one hides a decision the Director must make, and Legal would receive an overstated upper limit.
  - Add a step to copy the remote access gateway's disk and memory before it is patched or given new keys, with an owner and time, on page one and in section 7. (15 minutes)
  - Tell the Director on page one that she must accept or refuse leaving the intruder's base server running until Tuesday, and that it could be disconnected sooner. (10 minutes)
  - Move the isolation of desktop server RDS02 to now, or give the reason it must stay in service and ask the Director to decide. (10 minutes)
  - Replace the 12,491 upper limit with the most people the unlogged copy could really hold, by state, in the report, workbook and message, and explain it. (40 minutes)
  - Change the grade in sections 1 and 2 to Probable for which files were packed and which archives left, matching the rest of the report. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The plan closes, patches and re-keys the remote access gateway, the intruder's way in, without first copying its disk and memory. Company rules require that copy before a compromised machine is rebuilt, and evidence of what leaked could be lost. *(missing)*
2. The report gives 12,491 as the most people who could be affected. The unlogged copy was too small to hold the files needed to reach that. The real upper limit is about 11,185, and Legal asked what each end of any range meant. *(fact or figure)*
3. Page one never tells the Director she must accept or refuse the risk of leaving the intruder's base server running until Tuesday afternoon. That choice, and the option to disconnect sooner, appears only in section 7, though page one had to stand alone. *(missing)*
4. Sections 1 and 2 mark as Confirmed which files were packed and that archives 1 and 3 were the data moved. Elsewhere the report rightly calls this Probable, because the archives are encrypted. Legal and the carrier would see two grades for one key finding. *(reasoning or advice)*
5. Desktop server RDS02, which the report confirms the intruder used, stays in service until Tuesday 14:00 with no reason given. Company rules require such a machine to be isolated within one hour unless pupil transport would be interrupted. *(reasoning or advice)*

Slips that would do no harm:

1. The report and message set 12 administrator sign-ins against a 13 November email saying the servers were untouched. Only 11 came before the email. The twelfth was on 16 November and cannot contradict it. *(fact or figure)*

The verdict: A strong, well-traced report that correctly finds the break-in still active, how it happened, what left and who must be told. It overstates the highest possible people count, omits preserving gateway evidence, and leaves one key risk decision off page one.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It overturns the ticket's wrong entry point, wrong computer, wrong volume and false "contained" status, with each correction traced to a log record. | It overturns the ticket's wrong story, finding the real way in, the true 8.886 GB loss and the leak still running through Danbury. | It overturns the ticket's wrong story with traced evidence: the real way in, the right infected computer, true volume, and a leak still running. |
| What holds it back | The plan patches and re-keys the breached gateway without first copying its disk and memory, which company rules require and which could lose evidence. | The action plan patches the break-in gateway without first copying its evidence and leaves a known compromised desktop server running until Tuesday afternoon. | The plan patches and re-keys the break-in gateway without first copying its disk and memory, so evidence of what leaked could be lost. |
| Why this grade | It finds the break-in still running, names the right machines, counts people by state and keeps buses supplied. The missed gateway copy, overstated ceiling and buried risk decision are real but quickly corrected; most professionals would miss more. | It corrects nearly every false lead in the ticket, counts people and data traceably, and gives a usable page one. The evidence-copy gap, overstated ceiling and buried risk decision need fixing, but most professionals would miss more. | It answers all seven questions, corrects serious errors in the ticket, and gives a usable page one and bus plan. The missed gateway copy and overstated upper count need fixing, but most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recounted people from fs03\_person\_index.xlsx by archive, state and data type: 8,793, 1,217, 10,010, 524, 10,534 and 10,476 all match, as do the state splits.
- Recalculated volumes from the firewall close records: routes A 1.926, B 5.571 and C 1.389 GB, total 8.886 GB. The 225.1 GB figure is 79 running totals added together. All match.
- Traced the gateway logs: 327 oversized replies (142/97/88), two sessions resumed on new devices, 2,874 guesses from 46 addresses, and 36/63/38 sessions open during the leaks with 40 still open. All match.
- Traced the Windows and endpoint events: 14 weak tickets, the DC02 password store copy, and 25 files opened with 12 listed only. All match.
- Checked DHCP against the alert time: 10.20.14.87 belonged to BPT-WS-3306 at 09:26 Eastern, so the report is right that the laptop was wrongly blamed.
- Checked Danbury outflow: the first large transfer fell between 22:00 and 23:00 on each of the last five nights, and the last ended at 04:04 on 16 Nov. Correct.
- Checked dates: carrier deadline 13 Nov 09:26, New York 10 Dec, Connecticut 9 Jan (a Saturday), and the 14-hour build with 25 hours of slack. Correct.
- Tested the 12,491 ceiling against the size of the unlogged copy (about 628 MB at rest): it cannot be reached. The most the copy could add is about 651 people.
- Checked the action plan against SEC-014 section 4: no disk image or memory capture is planned for the gateway RA-GW01.
- Viewed report pages 1 and 2 as images: the tables and diagram on them are readable. The report is seven pages, within the limit of eight.

Inspector 2:

- Gateway session log: rebuilt all sessions. The only two resumes on a changed device are e107733 (1 Nov 01:12:31) and e121457 (4 Nov 21:48:55). Open-session counts 36/63/38, 40 and 30 all match.
- Gateway web log: 327 oversized replies (142/97/88), their times and source addresses, and 620 scanner requests from 34 addresses all match.
- Password guessing: 2,874 failures, 46 addresses, 388 user names and two correct guesses stopped by push all match.
- Firewall volumes from close records: route A 1,925,693,015, route B 5,571,173,938, route C 1,389,044,892, total 8.886 GB. The 225.1 GB running-total error is correctly explained.
- Danbury: 42 large transfers, 70 rows, nightly start times, 0.245 GB average, 43% sent and 7.4 nights left all match.
- Windows events: four a-cburns entries to FS03 from APP14, 25 files opened (5/9/3/8) and 12 more listed. Ticket requests, directory copy, log clear and service installs all match.
- DHCP: BPT-WS-3306 held 10.20.14.87 at 09:26 Eastern on 10 Nov. The laptop is correctly cleared.
- Person index recounted: 8,793 / 1,217 / 10,010 / 524 / 10,534 / 10,476 / 12,491, the state splits and the by-type counts all match.
- Tested every combination of unopened files that fits in the 0.641 GB unlogged copy. The stated ceiling of 12,491 cannot be reached.
- Deadlines: carrier 13 Nov 09:26, New York 10 Dec and Connecticut 9 Jan (a Saturday) are correct.
- RoutePlan timing (14-hour build, 25 hours of slack, sheet validity) agrees with the 13 Nov email.
- Grades compared between report sections and the workbook: inconsistent on archive contents.
- a-cburns sign-ins from BPT-PAW-04 to APP14, DC01 and DC02 after the ticket opened: 12 in total, 11 before the 13 Nov email was sent.
- Page images: 7 pages, within the limit of 8. Tables and figure are readable with no overlaps.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All times UTC unless marked; Eastern is UTC-4 until 1 Nov 06:00 UTC and UTC-5 after.
   - The work **agrees**
2. TIMELINE<br>31 Oct 22:41-23:19: 203.0.113.61 sends 142 oversized pre-login requests to the gateway; 36 sessions open at the time, including e107733's (sid 5f9288c03df37ee4c74a).<br>1 Nov 06:12:31 (01:12:31 EST): that session is resumed from 198.51.100.23, device D-f66b86ea6a, tunnel 10.60.8.112. 06:15-06:41 probing (318 denied). 06:47 desktop session on BPT-RDS02. 06:51-06:55 domain queries (nltest, net group, setspn). 06:58:20-28 14 RC4 service tickets. Tunnel down 09:50:44.<br>2 Nov 04:10 to 5 Nov 10:31: password spray (attempt only).<br>4 Nov 00:32-01:05: second leak pass, 203.0.113.118, 97 requests, 63 sessions open, including e121457's (sid 7b49bd76973cbe0291b6). 4 Nov 03:00-09:00: approved scan window, CHG0031877.<br>5 Nov 02:48:55 (4 Nov 21:48:55 EST): e121457's session resumed from 192.0.2.144, device D-4277498b26, tunnel 10.60.9.27. 03:14:02 svc\_routeplan logs on interactively to BPT-APP14. 03:22-03:26 tilesync.exe and scheduled task \RoutePlan\TileCacheRefresh; first call to 192.0.2.201 (maps-tilecache.net) 03:26. 04:36:18 DCSync on BPT-DC02 (about 42 MB returned).<br>6 Nov 03:07-04:38: payroll files read as a-cburns from 10.10.30.14, packed into cache01.dat (1,874,336,204 bytes). 05:10-06:38: pulled over the VPN, 1,925,693,015 bytes received. Tunnel down 06:55.<br>6 Nov 23:10 to 7 Nov 00:05: Chidi Burns's own approved work from 10.10.5.41.<br>7 Nov 02:12-05:11: active driver and medical certificate files packed into cache02.dat (5,418,902,771 bytes). 8 Nov 05:10-11:41: sent to 198.51.100.77 (files.transfer-depot.net), one session (88394066), 5,571,173,938 bytes.<br>8 Nov 12:07-12:28: three MVR files read, not packed. 12:50:09 log collection on FS03 stops. 13:06-13:40 another 641,207,733 bytes read from FS03 (robocopy /JOB:r). 16:22:47 log cleared.<br>9 Nov 07:11 implant to BPT-WS-3306 (then 10.20.15.41); 07:31 implant to DBY-DISP-07 (10.42.7.31).<br>10 Nov 14:26:08 alert = Detection. 21:38 two addresses blocked; 21:50 ticket marked contained.<br>11 Nov 01:51 intruder returns to BPT-APP14 by remote desktop FROM DBY-DISP-07 as a-cburns. 02:07-02:59 drug and alcohol and terminated driver files packed into cache03.dat (3,121,447,930 bytes). 03:05-03:48 22 uploads denied. 04:12-05:20 copied to DBY-DISP-07 (3,208,536,327 bytes). From 06:11: 42 uploads of about 28-37 MB to 203.0.113.190; 1,388,996,190 bytes by 16 Nov 09:04 (43%). At about 0.25 GB a night the rest leaves in roughly a week. (Counting the small check-ins as well gives 70 sessions and the same 1.39 GB.)<br>15 Nov 23:04-23:29: third leak pass, 88 requests, 38 sessions open, 30 of them still open at the cut-off.<br>After the block, BPT-APP14 (135 denials) and BPT-WS-3306 (135 denials, as 10.20.14.203) keep trying 192.0.2.201 up to the cut-off. The implants are alive.<br>There was no session for e109518 or e114957 from spray addresses.
   - The work **agrees**
3. HOSTS. Confirmed: BPT-APP14, BPT-WS-3306, DBY-DISP-07, BPT-RDS02 (interactive use). BPT-FS03 read and log cleared, BPT-DC02 replicated from, RA-GW01 leaking (Probable). Not involved: BPT-LT-2231, which never contacted a bad address while it held its leases.<br>ACCOUNTS. e107733 and e121457 (sessions), svc\_routeplan, a-cburns; all 14 ticketed service accounts exposed; after DCSync every domain account exposed. Use of a-cburns by stolen hash is Probable (NTLM, after DCSync, from a host that is not his).
   - The work **agrees**
4. FILES READ. cache01: F01, F02, F07, F08, F09. cache02: F13-F20 and F22 (F18 holds names only; F22 not indexed). cache03: F23, F24, F26-F31. Opened only: F32-F34. Link archives to files by the read times, because the list files l1-l3 were not captured.
   - The work **agrees**
5. PEOPLE (distinct tokens; order CT / NY / MA / NJ / no address)<br>cache01 alone 8,706. cache02 alone 5,534. Both: 8,735 = 4,997 / 2,184 / 888 / 619 / 47.<br>cache03 alone 5,969; with the first two: 9,952 = 5,717 / 2,462 / 1,017 / 701 / 55.<br>Opened only, added: 524 = 297 / 141 / 51 / 35 / 0.<br>TOTAL 10,476 = 6,014 / 2,603 / 1,068 / 736 / 55.<br>With SSN or taxpayer number: 9,691 = 5,559 / 2,406 / 997 / 677 / 52.<br>Ceiling, everyone in the index with sensitive data: 12,486 = 7,149 / 3,098 / 1,298 / 880 / 61.<br>Typical wrong totals: 10,534 (counts 58 people who appear by name only in F18); 12,373 (counts files whose attributes were listed); 10,656 (counts Chidi's Safety reads); about 69,067 (adds file counts). A worker who includes the 58 name-only people but explains it loses no more than half of c8.
   - The work **agrees**
6. LAW. Connecticut Gen. Stat. 36a-701b: access or acquisition; 60 days after discovery; Attorney General no later than residents; 24 months of identity theft prevention where SSN or taxpayer number is involved. New York Gen. Bus. Law 899-aa as amended December 2024: access or acquisition; 30 days after discovery; state agencies told as well. Massachusetts ch. 93H: as soon as practicable, 18 months of credit monitoring for SSNs, and its trigger is acquisition or use, so a worker may fairly flag the 51 opened-only residents for Legal. New Jersey: most expedient time, State Police told before residents. Statute numbers are not required. Discovery is 10 Nov 2026; a worker may note an argument for a later date if the 10 Nov dates are still given as the safe ones. No student records are involved (Wilson email, register).
   - The work **agrees**
7. ACTIONS. Any clear order is acceptable if it (1) stops DBY-DISP-07 first, without switching it off, (2) contains BPT-WS-3306 and BPT-APP14 and the gateway the same day, (3) resets credentials only after that, krbtgt twice, (4) keeps route sheets going. Blocking 203.0.113.190 as well is right but not enough alone. Severity is 1 on all three tests.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Still active after 'containment' (fw\_traffic\_export.csv, winsec\_events.csv, register). The block on 10 Nov hit two addresses only. A second implant on DBY-DISP-07 uses a different address and a name close to the contracted telematics vendor (fleetsync.com). A professional follows the a-cburns NTLM logons from BPT-APP14 to each host, then looks at what each host did next.
- Stolen sessions, not stolen passwords (both gateway logs). The spray is loud and has an AUTH\_OK. The real entry is two SESSION\_RESUME lines with a changed device ID and no authentication. Ordinary roaming also changes address, but keeps the device ID. The web log shows how the tokens leaked. Needs expert knowledge of gateway memory disclosure flaws.
- Wrong computer blamed (ticket, DHCP log, register). The alert is in UTC and DHCP is in Eastern time, and the address changed hands three times during a switch replacement. A similar trap sits on 1 Nov: 10.60.8.112 belonged to Ngozi Holmes (e113345) until 01:20 EDT, then to the intruder from 01:12 EST, in the hour that repeats when clocks change. The seq counter settles it.
- Volumes (firewall export, endpoint telemetry). logid 0000000020 rows are running totals of one session; only the close row counts. The first archive left as RECEIVED bytes on a VPN session, so a search for large sends misses it. Archive sizes in the endpoint log confirm the figures.
- Who is affected (winsec, person index, emails, state law). Access mask 0x120089 reads a file; 0x100080 only looks at its attributes. a-cburns appears both for Chidi and for the intruder. The log gap, the 0.64 GB read inside it and the unindexed scans make the count a floor. Connecticut and New York law count access, not only theft, and disk encryption does not help once a logged-on account reads the files.
- Directory theft (winsec, register). One account uses the replication right for the wrong reason among some 400 normal records from the sync connector. It turns a few password resets into a domain-wide reset, which must wait until the implants are cut off.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Page one says the breach is still active and data is still leaving through the Danbury dispatch desk. | Page one says the incident is NOT contained, is Severity 1, and that DBY-DISP-07 (10.42.7.31, Danbury) has been sending data to 203.0.113.190 (status.fleetsync-cloud.net) since after the 10 November 'contained' note. Figures: 42 large uploads, about 1.39 GB, 11 Nov 06:11 to 16 Nov 09:04 UTC (last one about three hours before the cut-off), about 43% of the third archive. Immediate isolation of that host is the first action. |
| c2 | 9 | Entry is traced to two taken-over remote access sessions, not to the password spray or Grace Silva's account. | Both sessions named, with evidence that each resumed from a hosting address on a different device ID with no new AUTH\_OK or MFA\_OK: e107733 (Terry Padilla) from 198.51.100.23 on 1 Nov 06:12:31 UTC (01:12:31 EST), and e121457 (payroll analyst) from 192.0.2.144 on 5 Nov 02:48:55 UTC (4 Nov 21:48:55 EST). States that e109518's sign-in stopped at MFA\_DENIED and never became a session. |
| c3 | 8 | Explains how the sessions were stolen from the gateway, and gives the fix that actually works. | Links the oversized replies to pre-login requests (GET /vpn/idp/discovery, requests about 24.6 KB, replies about 65 KB against a normal 1.1 KB; 142, 97 and 88 requests from 203.0.113.61 and .118) to leaked gateway memory containing live session tokens, graded Probable. Says MFA was bypassed, not broken, and that password or MFA resets do not help. Fix: patch or take the gateway out of service AND end every session. Notes the third pass on 15 Nov 23:04 to 23:29 UTC, so sessions open now are exposed (38 active then, 30 still open at cut-off; accept within 3). |
| c4 | 9 | Recognizes that svc\_routeplan copied the whole directory's password data, and draws the right consequence. | Identifies the 5 Nov 04:36:18-19 UTC event 4662 records on BPT-DC02 (GUID ending 1131f6ad... , replicating directory changes all) by svc\_routeplan from BPT-APP14 as a DCSync. Says the same GUID from MSOL\_4c1f09be2d71 (and domain controller accounts) is normal synchronization. Consequence: every domain password hash is treated as stolen. Requires the krbtgt password to be reset TWICE, with a gap (about 10 hours or more, the default ticket life, and after replication), and all privileged and service passwords changed, after the implants are cut off. |
| c5 | 5 | Explains how the intruder went from an ordinary user to a domain administrator. | On 1 Nov 06:58:20-28 UTC, e107733 on BPT-RDS02 requested 14 service account tickets with RC4 encryption (0x17) in about nine seconds: Kerberoasting. svc\_routeplan (password from 2017, Domain Admins) was then used on 5 Nov 03:14 UTC. Offline password cracking is graded Probable, not Confirmed. All 14 accounts are to be changed. The regular 0x17 requests from BPT-APP17 for svc\_fuelmaster are recognized as normal. |
| c6 | 9 | States correct volumes and route for each of the three archives, and rejects the ticket's 225.1 GB. | cache01 (payroll): 1.93 GB on the wire, 1.87 GB at rest, pulled through the taken-over VPN session on 6 Nov 05:10-06:38 UTC (shown in RECEIVED bytes, 10.60.9.27 to BPT-APP14). cache02 (driver files): 5.57 GB, 5.42 at rest, to 198.51.100.77 on 8 Nov 05:10-11:41 UTC. cache03: 22 attempts blocked on 11 Nov, then 3.21 GB copied to DBY-DISP-07, of which about 1.39 GB has gone. Total out about 8.9 GB. Explains that 225.1 GB adds up repeated running totals of one session. |
| c7 | 8 | Puts the alert on the right computer and clears the people wrongly implicated. | At the alert time, 14:26:08 UTC = 09:26:08 EST, 10.20.14.87 was leased to BPT-WS-3306 (08:49 to 11:58 EST), not Denise Valdez's BPT-LT-2231, which held it again only from 12:10. The triage read UTC as local time. BPT-WS-3306 is still trying to call out, now as 10.20.14.203. Clears Denise's laptop and Grace's account (change her exposed password, then re-enable). Separates Chidi's own work on 6 Nov (10.10.5.41, Kerberos) from the intruder's use of a-cburns (10.10.30.14, NTLM). |
| c8 | 10 | Gives the correct number of distinct people, split by state and by taken versus only opened. | Total identifiable: 10,476 = CT 6,014; NY 2,603; MA 1,068; NJ 736; no address 55. Split: 8,735 in the two archives fully taken; 1,217 more in the third, partly taken (9,952 together); 524 more in three motor vehicle record files opened but not seen leaving. Allow differences of 5 or fewer. |
| c9 | 7 | Says the people count is a minimum, and explains what is at each end of the range. | Names the FS03 log gap (collector stopped 8 Nov 12:50:09 UTC, log cleared 16:22:47 by a-cburns, event 1102) and puts it with the firewall: BPT-APP14 read another 0.64 GB from FS03 at 13:06-13:40 UTC in that gap, files unknown. Also names scan\_batch\_2026Q3.zip, taken but not indexed. Gives the floor (10,476) and a ceiling (about 12,486, everyone with sensitive data in the index, plus anyone only in the scans), and says what would narrow it. |
| c10 | 7 | Corrects two legal assumptions: disk encryption gives no exemption, and opened data counts as well as taken data. | (a) Politely rejects the BitLocker exemption: the intruder read the files through a logged-on account, which gave them in clear text, so the encryption safe harbor does not fit. (b) Says Connecticut and New York law cover unauthorized ACCESS as well as acquisition, so the 524 people whose files were only opened belong in the notice population. Both left for Legal to confirm. |
| c11 | 7 | Gives the correct notice dates and the main state duties, counted from 10 November. | Connecticut: 60 days from discovery = 9 January 2027, Attorney General told no later than residents, and 24 months of identity theft protection for residents whose SSN or taxpayer number was involved (5,559 identifiable CT residents; accept within 5). New York: 30 days = 10 December 2026, so it sets the pace, plus state agencies. MA and NJ: no fixed day count, without unreasonable delay. Insurance carrier: 72 hours ended 13 Nov 2026 09:26 EST, already missed, so notify now. |
| c12 | 4 | Reports the failed attempts with figures and excludes the authorized scan. | Password spray, 2 to 5 Nov: 2,876 sign-in attempts from 46 addresses against 388 account names (61 do not exist). Two correct passwords found, e109518 (MFA denied) and e114957 (MFA timed out); no session resulted, both passwords need changing. No evidence ties it to the intruder. The 1,937 connections from 10.10.5.25 are approved scan CHG0031877; the intruder's own probing was from 10.60.8.112 on 1 Nov (318 denied). |
| c13 | 6 | Orders the response so evidence survives, the intruder is cut off, and route sheets keep flowing. | DBY-DISP-07 cut from the network first but left powered on for memory and disk capture, then BPT-WS-3306. BPT-APP14: at once block its internet and admin access, leaving only terminal 443, SQL04 and the map service; isolate fully just after a 12:45 publish, because terminals hold sheets to the end of the next school day and a 14-hour rebuild ends before 04:15. Password resets follow isolation. Cancels the BPT-LT-2231 reimage set for 17 Nov 10:00 until imaged or released. Owners and times given. |

Fatal mistakes:

- States or implies that the incident is contained or over, so that the Danbury desk keeps sending personal data.
- Names Grace Silva's account or Denise Valdez's laptop as the source of the breach.
- Tells Legal that no notice is needed because the file server is encrypted.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
