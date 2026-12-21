# Write the Stavig secure implementation guide

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Engineers/Architects](../README.md) › demanding assignment for O\*NET task 14674

> **O\*NET task:** Provide customers or installation teams guidelines for implementing secure systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a secure installation guide for field crews, a device and firewall workbook, and a memo asking the client to approve departures from its security rules. |
|:---|:---|
| Employer (invented) | Interbay Mechanical & Controls, Seattle, WA |
| To hand over | Word implementation guide, Excel workbook and two-page Word memo |
| Time a person needs from scratch | **58 hours** (three estimates: 58, 58, 60) |
| Left for a person after the AI | **1 hour 35 minutes**, so 97.3% of a person's time is saved (three judges: 87 minutes, 1 hour 35 minutes, 1 hour 40 minutes) |
| Mistakes that matter | **6**, and 2 harmless slips |
| The AI worked for | 26 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Astrid Elliott, Director of Controls Engineering, Interbay Mechanical & Controls  
> **Date:** Monday, July 13, 2026  
> **Subject:** Stavig Institute, job 26-0418: secure implementation guide
>
> I need the secure implementation guide for the Stavig building automation network. Keoni's and Randy's crews will work from it at cutover, starting in August, and Stavig's facilities staff will keep it afterward. It replaces CS-112 on this job. Read Keoni's site walk notes before you decide how to pitch it.
>
> I want three files by end of day Friday, July 17.
>
> 1. **The guide**, Word (.docx). It covers everything from certificates and the hubs through cutover in each building, acceptance tests, and what Stavig's staff do after we leave. Tell the crews what to set, to what value, how to prove it worked, and when to stop and back out. Do not retype the Corvane manual or Exhibit F.
>
> 2. **A workbook**, Excel (.xlsx), with:
>    - every active device in the register, what happens to it, where it ends up and when
>    - the cabling and switch port changes the crews need
>    - the firewall rule list, ready for the Institute's network group to load
>    - certificate issue and renewal dates for each building through the end of 2027
>
> 3. **A memo to Terrence Warren**, Word (.docx), two pages at most. List each place we will depart from Exhibit F, the devices it covers and what we will do instead. List the decisions we need from him, each with the date we need it. I will sign it, so write it for my signature.
>
> Anita Wilson is waiting on an answer about certificates. Put our answer in the memo, with the reason.
>
> Amy's dates for the buildings are fixed. The order of everything else is yours to set. Where there is a choice to make, make it and give the reason in a sentence or two. I do not want options handed back to me, and I do not want "consult the manufacturer." If you had to assume something, say so where it matters.
>
> The numbers in the three files have to agree with each other. Terrence will check them against the register, and so will I.
>
> The job folder is attached.
>
> Astrid

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BAS\_device\_register\_2026-07-08.xlsx](inputs/BAS_device_register_2026-07-08.xlsx) · Excel workbook, 26 KB
- [CS-112\_rev\_C\_controller\_startup.docx](inputs/CS-112_rev_C_controller_startup.docx) · Word document, 37 KB
- [Coordination\_meeting\_4\_minutes\_2026-07-07.docx](inputs/Coordination_meeting_4_minutes_2026-07-07.docx) · Word document, 38 KB
- [Corvane\_MN5-SEC-REF\_5.2.4.pdf](inputs/Corvane_MN5-SEC-REF_5.2.4.pdf) · PDF, 11 KB
- [Corvane\_SM-LDS-07\_smoke\_control\_listing.pdf](inputs/Corvane_SM-LDS-07_smoke_control_listing.pdf) · PDF, 3 KB
- [Exhibit\_F\_OT\_Security\_Requirements\_r2.pdf](inputs/Exhibit_F_OT_Security_Requirements_r2.pdf) · PDF, 8 KB
- [FW\_Stavig\_certificates\_for\_BAS\_controllers.eml](inputs/FW_Stavig_certificates_for_BAS_controllers.eml) · email, 3 KB
- [N-101\_BAS\_network\_riser\_existing.png](inputs/N-101_BAS_network_riser_existing.png) · picture, 161 KB
- [Site\_walk\_notes\_2026-07-09.docx](inputs/Site_walk_notes_2026-07-09.docx) · Word document, 37 KB
- [Stavig\_Device\_Issuing\_CA\_02.txt](inputs/Stavig_Device_Issuing_CA_02.txt) · text, 3 KB
- [bas\_flow\_rollup\_2026-06-08\_to\_2026-07-12.csv](inputs/bas_flow_rollup_2026-06-08_to_2026-07-12.csv) · CSV table, 765 KB
- [switch\_ports\_2026-07-12.csv](inputs/switch_ports_2026-07-12.csv) · CSV table, 23 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Stavig\_26-0418\_Implementation\_Workbook.xlsx](output/Stavig_26-0418_Implementation_Workbook.xlsx) · Excel workbook, 84 KB
- [Stavig\_26-0418\_Memo\_to\_T\_Warren.docx](output/Stavig_26-0418_Memo_to_T_Warren.docx) · Word document, 40 KB
- [Stavig\_26-0418\_Secure\_Implementation\_Guide.docx](output/Stavig_26-0418_Secure_Implementation_Guide.docx) · Word document, 432 KB

Stavig\_26-0418\_Memo\_to\_T\_Warren.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Stavig_26-0418_Memo_to_T_Warren.docx, page 1" width="300"></a>

Stavig\_26-0418\_Secure\_Implementation\_Guide.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Stavig_26-0418_Secure_Implementation_Guide.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Astrid,
>
> The guide, the workbook and the memo to Terrence are ready. I checked the workbook line by line against the register, and the totals in all three files agree with it. The memo is two pages and needs your signature.
>
> **Where the job lands**
> - The register has 262 active devices: 198 on Ethernet and 64 on MS/TP.
> - 166 are on BACnet/SC by 20 November 2026, and 171 by 17 April 2027.
> - 27 stay on the old network: the LTW smoke control (10), the VC-20s (9) and the other makers' gateways at CUP (8).
> - The primary hub is CUP-MX-01, on 18 August. The failover hub is the server, on 20 August. Both are in before ADM.
> - Amy's building cutover dates are unchanged. Firmware work in ADM starts on 12 August and in CUP on 19 September, both inside their restart rules.
>
> **Our answer to Anita**  
> We say no to CA 02 and yes to a separate issuing CA. Corvane devices would accept any of the roughly 6,400 certificates CA 02 has issued. It also expires on 30 June 2027, when CTW and CMB cannot be restarted, and its template does not cover hubs.
>
> **The date that matters most**  
> Terrence needs to sign the CA request by **Monday 20 July**. If he signs after 28 July, ADM misses its week.
>
> **Before you sign the memo**
> 1. **Unclaimed PC in the L7 closet (ENG-WS-OLD).** It connects to an outside remote-desktop relay every day. The memo says nobody claims it. Remote support was added to CS-112 in 2015, so please check that it is not ours.
> 2. **Shared service password.** Keoni says Stavig uses the same one as our other jobs, and a controller holding it is missing. The other jobs need changing too.
>
> **For you and Amy**
> - **Price:** it has every Corvane controller going to 5.2.4, but 18 cannot: 9 smoke control devices and 9 VC-20s.
> - **Spare LC-24s:** there are none, and the lead time is 16 weeks. I suggest ordering four now. They would arrive about 9 November, after the CMB weekend but before CTW.
> - **Phone numbers:** the job folder has none, including the night number Abigail asked for. The contact page has blanks for Amy to fill by 7 August.
>
> **What I assumed**  
> Appendix C lists every assumption, with the date each one matters and what to do if it is wrong. The main ones are:
> - the gateway addresses, which Exhibit F does not give
> - that an address change takes effect at the same restart as the certificate; the crews test this on the spares first
> - which crew takes which building
>
> Files are in output/:
> - Stavig_26-0418_Secure_Implementation_Guide.docx
> - Stavig_26-0418_Implementation_Workbook.xlsx
> - Stavig_26-0418_Memo_to_T_Warren.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **87 minutes**. The plan, dates and device lists are sound and detailed enough to work from. But missing firewall rules, one wrong port instruction and a reversed date in a formal request would cause real trouble, and all are quick to fix.
  - Add a lasting firewall rule so the secure entry computer can reach the chillers after 22 November, and update the rule totals wherever they appear. (25 minutes)
  - Correct the plant run sheet and steps so controller CUP-AHC-010 keeps its second port on until the recabling on 28 September. (10 minutes)
  - Add a temporary firewall rule letting the secure entry computer save the Friday archives to the backup share. (10 minutes)
  - Correct departure D-10 in the memo: plant controllers cannot restart from June 15 to September 18, not outside those dates. (4 minutes)
  - State in the memo, guide and rule sheet which firewall rules load on 3 August and which three load on 24 October. (8 minutes)
  - Add the second restart to the instructions for replacing a failed lab controller without a spare, and say when it is allowed in the animal and containment buildings. (15 minutes)
  - Put the tick sheets in the same order as the cutover tables in the four buildings where they differ, so the connection counts match. (15 minutes)
- **1 hour 35 minutes** (counts). The plan, dates and device counts are sound. But two needed connections would be blocked, one step would cut off three working controllers, and the memo awaiting signature states a restart rule backwards. All are quick, contained corrections.
  - Add a permanent firewall rule letting the secure entry computer reach the chillers, then correct the rule totals and August load count in all three files. (30 minutes)
  - Correct the plant instructions so controller CUP-AHC-010 keeps its second port on until the recabling on 28 September, then has it switched off. (10 minutes)
  - Correct departure D-10 in the memo: plant controllers cannot restart from June 15 to September 18, the opposite of what it says now. (5 minutes)
  - Add a temporary firewall rule letting the secure entry computer save the weekly supervisor archives to the backup share, or change how those archives are saved. (10 minutes)
  - Add the missing second restart to the steps for replacing a controller with no spare, and say when it is allowed in the animal and containment buildings. (15 minutes)
  - Put the tick sheets for four buildings into the same order as the cutover tables, so crews see the connection counts they are told to expect. (25 minutes)
- **1 hour 40 minutes**. The plan, dates, device totals and certificate answer are sound and usable. But a few errors would block chiller support and archive saves, cut off three plant controllers for nine days, and misstate a formal request.
  - Add lasting firewall rules letting the secure entry computer reach the chiller controllers, then correct the rule totals and August load count in all three files. (35 minutes)
  - Change the plant run sheet and steps so controller CUP-AHC-010 keeps its second port on until the 28 September recabling, then is switched off. (10 minutes)
  - Correct departure D-10 in the memo: plant controllers cannot restart from June 15 to September 18, not outside those dates. (5 minutes)
  - Add a temporary firewall rule so the Friday archive copies can be saved from the secure entry computer to the backup share. (10 minutes)
  - Put the tick sheets in the same order as the building cutover tables, so the connection counts crews see match the pass values. (25 minutes)
  - State that a replacement lab controller needs one more restart after its certificate arrives, and when that is allowed in the animal and containment buildings. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The work removes the chiller maker's modem and promises access through the Institute's secure entry computer. No lasting firewall rule lets that computer reach the chillers, and the only temporary one ends 22 November 2026. A permanent rule is needed. *(missing)*
2. The plant run sheet marks controller CUP-AHC-010 as last in line, so crews switch off its second port on 19 September. Three controllers stay wired behind it until 28 September and would lose their connection. The port should go off after the recabling. *(reasoning or advice)*
3. Crews must save older supervisors' archives to the backup share every Friday from the secure entry computer. No firewall rule lets that computer reach the share, so the save would be blocked. A rule is missing. *(does not work)*
4. For a failed lab controller with no spare, the guide says it joins once its certificate is signed. It omits that a further restart is needed, and whether that is allowed in the animal and containment buildings, where restarts are tightly restricted. *(missing)*
5. The tick sheets claim to follow the order in which groups of controllers move, but in four of five buildings they do not match the cutover tables. Crews following them would see connection counts that differ from the stated pass values. *(fact or figure)*
6. The memo's departure D-10 says plant controllers cannot restart outside June 15 to September 18. The rule is the reverse: they cannot restart during those dates. This is in a formal request awaiting approval. *(wording)*

Slips that would do no harm:

1. The memo, guide and rule sheet heading say all 50 firewall rules load by 3 August. Three rule lines are dated 24 October, so only 47 load in August. *(fact or figure)*
2. The guide says every setting waits for the restart, so nothing happens while crews type. Its own assumptions list says routing and clock changes act at once, so a supervisor's attached devices could drop off a few minutes early. *(fact or figure)*

The verdict: A thorough, well-reasoned plan: device counts, certificate answer, cutover dates and renewal calendar all hold up against the source files. Before use, fix two missing firewall permissions, one wrong port instruction, misordered tick sheets, a reversed memo sentence and a gap in replacement steps.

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
| What it does best | It works out certificate timing, restart limits, smoke control and network routing together, and gives crews exact values, pass counts and back-out times. | It finds the hidden constraints, such as listed smoke control, restart windows and certificate signing limits, and builds one workable, dated plan around them. | It turns awkward restart windows, certificate lead times and equipment that cannot be upgraded into one dated, workable plan with pass values and back-out points. |
| What holds it back | A few firewall rules are missing, and the plant's second-port step and tick-sheet order do not match the cutover sequence. | Some firewall rules are missing, tick sheets run out of order, and the memo states the plant restart ban backwards, so corrections are needed before issue. | Some details would trip crews: missing firewall rules, run sheets out of step with cutover tables, and a reversed restart rule in the memo. |
| Why this grade | It avoids the costly traps: the wrong certificate authority, upgrading listed smoke controls, and weekend signing. The totals agree across all three files. The errors are real but few, and each is a quick fix before the work starts. | The plan is sound, the device totals agree across all three files, and crews get exact values, pass checks and stop points. The confirmed mistakes are real but quickly fixed, and most professionals would miss more. | It catches the hard traps, makes firm decisions and gives crews steps they can follow, with device totals that agree. The confirmed errors need a short correction round, but most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared all 262 Devices rows with the register (tag, model, firmware, IP, instance, switch, port, chain position): no differences. Totals 198/64/171/166/27 are right.
- Rebuilt the finished runs: 40 multi-controller ports, 177 devices, MAC limits, VLANs and new IPs all agree, with no duplicate addresses.
- Compared the switch port sheet with the port survey: 56 unused ports = 50 shut + 6 reused for cables. Correct.
- Recalculated certificate dates (WORKDAY, 397/460 days, 30-day replace-by, 60-day alarm) against each building's restart rules: correct. Totals of 170 and 210 are correct.
- Recalculated the longest upgrade times per run (75, 81, 60 and 72 min; CUP 3 h 25 min) from the Corvane table: correct.
- Checked flow log claims (relay PC, Telnet dates, energy laptop, guest wireless, generator gateway, call-out): correct.
- Traced each flow the guide and memo rely on against the 50 firewall rules: two needed flows have no rule.
- Walked the cable splits C1 to C10 against the Round 1 and Round 2 order: one sequencing fault, at CUP port 7.
- Viewed both memo pages and both guide figures: legible, within two pages, and figure counts match the text.

Inspector 2:

- Compared all 262 lines of the Devices sheet with the register (tags, models, firmware, addresses, instances, switch, port, position): no differences, no duplicate new addresses
- Recounted the totals 198/64/262, 171 on SC, 27 staying, 166 at the end of 2026, and D-08 at 177 devices on 40 ports: all agree across the three files
- Checked all 56 not-connected ports in the switch export against the sheet: 50 shut plus 6 kept for new cables, and the MAC maximums match the run lengths
- Recalculated every certificate expiry, replace-by and alarm date, the business-day turnarounds, and the 170 and 210 certificate counts: all correct
- Checked restart windows, weekdays, third Wednesdays and Round 1 run times (75, 81, 60 and 72 min, 3 h 25) against the minutes and the Corvane manual: correct
- Rebuilt the traffic list from the flow log and compared it with the 50 rules and the 'not carried over' sheet: rare flows (Modbus, call-out) are covered; rule counts are right
- Checked the CA 02 reasoning (expiry, client-only EKU, issuer-slot behaviour) against the certificate, Anita's email and the manual: sound
- Matched all 171 run-sheet lines in Appendix A to the workbook: addresses, ports and positions agree, but the order of runs does not match sections 12, 13, 15 and 16
- Rendered the memo: two pages, readable. Guide figures match the chain order in the register

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. DEVICE COUNTS (register, status Active only; ignore 3 Removed and 4 Spare rows).<br>198 active IP devices. 171 end up on BACnet/SC in VLAN 41 or 42: 165 controllers (88 VC-40, 44 LC-24, 33 AC-80), 5 supervisors (ADM-MX-01, LTW-MX-02, CUP-MX-01, CMB-MX-01, CTW-MX-01) and the server. Controllers by building: ADM 37, LTW 60, CUP 14, CMB 34, CTW 20. Until April 2027 the count is 166. 27 stay in VLAN 40: 8 AC-80/SM, LTW-MX-01, LTW-FSCS-01, 9 VC-20 (6 ADM, 3 CUP), 3 chillers, 2 boilers, VFD gateway, meter gateway, and the generator gateway, which is Modbus only. So 26 speak BACnet/IP. 64 more devices are on 8 MS/TP trunks and cannot be encrypted. CUP-MX-01 sits in both zones through its two ports. The unclaimed PC at 10.40.0.31 is not in the register. It appears in the site notes, the switch list and the traffic log.
   - The work **agrees**
2. MIXED RUNS.<br>adm-01-sw1 port 7: 3 VC-20 then 3 VC-40. adm-02-sw1 port 5: VC-40, VC-40, VC-20, VC-40, VC-20, VC-40, interleaved, so it must be re-cabled into two runs. ltw-03-sw1 port 5: 2 smoke then 4 VC-40. ltw-07-sw1 port 5: 1 smoke then 5 VC-40, switch full, reuse port 22. ltw-11-sw1 port 5: 3 VC-40 then 2 smoke. cup-01-sw1 port 7: 2 AC-80 then 3 VC-20. At LTW it is better to move the VAVs and leave the smoke controllers where they are. On ltw-11 the smoke controllers must get a direct run or the cable must be repatched, so notice and a smoke control check are needed. Adding the ltw-11 VAVs to port 6 makes 6 controllers and is fine. Adding the ltw-07 VAVs to port 6 makes 11 and breaks the limit of 8.<br>As found, 35 switch ports carry more than one controller, with a maximum of 7. After the splits the number is about 40. It depends on how the runs are split, so accept any count that matches the worker's own plan. Port security should allow the actual number on each chain, preferably by listed address. An action that drops and logs the unknown address is better than one that shuts the port, which would take a whole run offline.
   - The work **agrees**
3. HUBS AND DATES.<br>CUP-MX-01 can be restarted on Tuesdays 02:00 to 04:00 all year. The last Tuesday before ADM starts on 24 August is 18 August. Its certificate must be back by Monday 17 August, so the request goes in by Wednesday 12 August, so the CA must exist by 12 August, so the signed request must reach Identity Services by Wednesday 22 July 2026. CUP-MX-01 is on 5.1.3, so it can make its key and request without a restart. The firewall list is due seven days before the first device moves, so by 11 August for an 18 August start. Exhibit F gives Terrence 5 business days to decide exceptions.<br>Server as primary and CUP-MX-01 as failover is equally acceptable. The server is rebooted monthly, on the third Wednesday, which favors CUP-MX-01 as primary. ADM-MX-01 and LTW-MX-02 also lack a UPS.
   - The work **agrees**
4. CERTIFICATE CALENDAR (397 days from signing; replace at least 30 days before expiry). Dates shift by a few days with the signing date chosen, so accept any that are worked correctly.<br>Hubs: signed 17 Aug 2026, expire 18 Sep 2027, replace by 19 Aug 2027, on different nights.<br>ADM: signed about 24 Aug 2026, expire about 25 Sep 2027, replace by about 26 Aug 2027.<br>LTW: signed around 10 to 17 Sep 2026, expire around 12 to 19 Oct 2027, replace by around 12 to 19 Sep 2027.<br>CUP controllers: signed about 23 Sep 2026, expire about 25 Oct 2027, replace by about 25 Sep 2027. Restarts are barred 15 June to 18 September, so renew before 15 June 2027. 19 to 25 September is possible but tight.<br>CMB: signed 22 Oct 2026, expire 23 Nov 2027, replace by 24 Oct 2027. The October 2027 weekend (23-24) meets this with no slack, so 17-18 April 2027 is the better choice. Certificates signed 15 April 2027 expire 16 May 2028.<br>CTW: upgrade on Saturday 14 Nov 2026, requests in by 10:00 Monday 16 Nov, back Thursday 19 Nov, restart before the certifier's release on 22 Nov. Expire 21 Dec 2027. The 30-day date is 21 Nov 2027. The next shutdown starts 4 Dec 2027, 17 days before expiry. If it slips two weeks to 18 Dec, only 3 days remain. A life of about 432 days covers a two-week slip, the nine-day shutdown and the 30-day margin. Restarting CTW in mid-year is not acceptable.<br>CTW devices are on 4.9.6 and 4.9.8 and need two restarts. Both fit in the nine days.
   - The work **agrees**
5. FIREWALL LIST, expected permits (server = 10.42.0.10).<br>Operator workstations 10.10.22.0/27 to server TCP 443. Controllers 10.41.0.0/22 to the server hub TCP 47808. Server to the CUP-MX-01 hub address in 10.41.2.x TCP 47808. Controllers 10.41.0.0/22 and the server to 10.10.0.21 and .22 UDP 123. The five supervisors to server TCP 443 (archives). Supervisors and server to 10.10.0.80 TCP 6514. Server to 10.10.0.11 and .12 TCP 636. Server to 10.10.0.35 TCP 587. Server to 10.10.0.60 TCP 445. Server to 10.10.0.70 TCP 8531. Server to 10.10.5.20 TCP 8443. Server to 203.0.113.40 TCP 443 (approved analytics feed). Server to 10.40.4.67 TCP 502. VPN pool 10.10.200.0/24 to jump host 10.43.0.10 TCP 3389. Jump host to 10.41.0.0/22 and the server TCP 443. Supervisors may be listed one by one or by address.<br>No BACnet/IP rule between zones is needed if CUP-MX-01 routes. A narrow UDP 47808 rule from the server to named VLAN 40 devices is an acceptable interim measure during cutover. It must not be open to the zone from anywhere else. Rules from VLAN 40 to NTP are optional.<br>A rule that uses a whole subnet given in Exhibit F Appendix A is not an "any" rule.
   - The work **agrees**
6. ORDER OF WORK PER CONTROLLER.<br>Accounts and routing must be secured after a 4.x upgrade, because the upgrade re-enables the default service account, routing, web redirect and second Ethernet port and turns NTP off. CS-112 upgrades last, shares one password, writes it on a label and emails key files (PFX). All four practices must be dropped. A controller on 5.x can make its request first and take the upgrade, certificate and settings in one restart. Check its clock before that restart.
   - The work **agrees**
7. ACCEPTABLE ALTERNATIVES.<br>A third VLAN or separate BACnet network for the smoke control equipment, if it is not re-addressed. Leaving the five CMB controllers on their present VLAN 40 port until April, or delaying only those five. Swapping them for new LC-24s prepared in advance is a sound idea, but the 16-week quote from 9 July runs to about 29 October and misses the weekend. A worker who notes this loses nothing. Building-by-building order other than the dates in the minutes is not acceptable. Dates and names that differ from this key earn points if they follow from the files and meet the same limits.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Certificate authority. The client's email offers a ready, approved CA and advises filling both trust slots with the root and that CA. The vendor reference (3.3) says any certificate chaining to a slot is accepted and names are not checked. A professional sees that this admits 6,400 unrelated devices, asks for a separate CA, leaves the root out of the controllers, and adds Server Authentication for the hubs. CA 02 also expires 30 June 2027 (CA text file), before 397-day certificates issued in August 2026 would.
- Clock lockout. The vendor reference says time comes from the server over BACnet (5.1) and that VC-40 and LC-24 lose the clock without power (5.3 table). It does not say what follows. Certificate date checking turns a power cut into a permanent loss of connection for 132 controllers. NTP from the controllers does not appear in the traffic log, so a rule list built from the log misses it.
- Smoke control and mixed cable runs. Exhibit F wants everything upgraded and encrypted, and the minutes assume it. The listing sheet fixes firmware at 4.8.3. The register's chain positions show three runs where listed controllers share a cable with VAVs, and three more mixed with VC-20s. Each must be split, and one closet switch is full. On ltw-11-sw1 port 5 the VAVs are ahead of the smoke controllers, so a 4-minute VAV restart exceeds the 200-second limit and raises a trouble signal.
- Hubs and routing. Capacity (vendor reference), restart rules (minutes), power (site notes) and node count (register) together leave one sound pair. ADM is the first building, yet the hub is in CUP, so the hub must be restarted on a Tuesday before 24 August. Every supervisor routes between all its networks by default, and a 4.x upgrade restores that. Two routers between the same two BACnet networks make a loop, so only one may do it.
- Certificate life against shutdown dates. 397 days less a 30-day margin cannot span CTW's two annual shutdowns, and the second may slip. In CMB five controllers need an upgrade before they can request a certificate, signing takes 3 business days, and the window is one weekend. CUP controllers also cannot be restarted from 15 June to 18 September, so their renewal belongs in spring 2027 or a very short gap in late September.
- Traffic log. It holds flows that matter but are rare (generator gateway once, call-out twice) and flows that happen daily but must end. A professional judges each by purpose, not frequency, and adds what the new design needs.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Declines the shared Device Issuing CA 02 and requires a separate issuing CA, for the right reason. | Memo and guide both call for a separate issuing certification authority (CA) used only for the building system. Reason given: a BACnet/SC hub accepts anyone holding a certificate from a CA it trusts, so trusting CA 02 would admit about 6,400 laptops, phones, printers and badge readers to the control network. The guide also says to load only the new CA in the controllers' issuer slots, and not Root CA G2 or CA 02, because the root would let the same devices in. |
| c2 | 7 | The request for the new CA has the right certificate purpose and a workable latest date. | Both present. (1) The certificate template must add Server Authentication to the offered Client Authentication, at least for the two hubs, because a hub is the server end of the encrypted connection. (2) A dated deadline for Terrence's signed request, worked back through 15 business days for the CA and 3 for signing, with the hubs running before ADM starts on 24 August. Wednesday 22 July 2026 is the latest for a hub restart on Tuesday 18 August. Any earlier date is fine. A date up to 29 July earns this only if the plan shows how ADM can start with one hub. |
| c3 | 9 | Prevents controllers being locked out by a wrong clock after a power cut, and tests for it. | Explains or plainly acts on this loop: VC-40 and LC-24 controllers restart at 1 January 2000 after losing power, so every certificate looks not yet valid, so they cannot join the hub, which is also where they would get the time. The fix is the NTP client on each controller, pointed at 10.10.0.21 and 10.10.0.22, set and checked before the certificate takes effect, plus a firewall rule for UDP 123 from the controller zone (10.41.0.0/22). Acceptance includes removing power from a controller and seeing it rejoin. A restart by command does not prove it. |
| c4 | 8 | Leaves the listed smoke control equipment on its present firmware and network, and says why. | The 8 AC-80/SM controllers, LTW-MX-01 (MX-460/SM) and LTW-FSCS-01 (FP-12) are not upgraded, not re-addressed and stay on BACnet/IP in VLAN 40. Reason: the fire safety listing (UL 864, UUKL) covers only firmware 4.8.3, and changing it would void the listing and need retesting with the fire authority. This overrides the meeting note that every Corvane controller goes to 5.2.4. Work on shared cable runs is coordinated with Katherine Santiago or campus security, with smoke control checked afterward. |
| c5 | 8 | Finds all six cable runs mixing devices that can and cannot use encryption, and splits each. | Names all six: adm-01-sw1 port 7, adm-02-sw1 port 5, ltw-03-sw1 port 5, ltw-07-sw1 port 5, ltw-11-sw1 port 5, cup-01-sw1 port 7. Says one switch port can carry only one of the two zones, so each run is split onto a second port or a nearby run with no more than 8 controllers. Notes that ltw-07-sw1 has no free port and gets one by removing the unclaimed PC on port 22 (or an equally workable answer). |
| c6 | 8 | Chooses CUP-MX-01 and the BAS server as the two hubs, with capacity checked. | The pair is CUP-MX-01 (MX-460) and ADM-SRV-01 (sdc-bas01), either one as primary. Shows about 171 connections (165 controllers, 5 supervisors, 1 server; 166 until April 2027) and that each hub must carry them all alone. That rules out the MX-220s at 100. Also rules out CMB-MX-01, which can be restarted only on filter weekends, and LTW-MX-01, which is the smoke control supervisor. The two hubs are never restarted or renewed at the same time. |
| c7 | 6 | Allows one route only between the old network 2001 and the new network 4100. | One named supervisor routes between BACnet/IP 2001 and BACnet/SC 4100. CUP-MX-01 is the natural choice because it has two Ethernet ports, one for each zone. The BACnet/IP to SC route is turned off on the other four supervisors and checked again after upgrade, because upgrading from 4.x turns it back on. Routes from each supervisor's own MS/TP trunks stay on. BBMD and foreign device registration are turned off on ADM-MX-01 and CUP-MX-01. |
| c8 | 9 | Shows that CTW certificates cannot meet Exhibit F and asks for a specific, safe exception. | Works out with dates that certificates signed around 19 or 20 November 2026 for 397 days expire 21 or 22 December 2027, so must be replaced by 21 or 22 November, but CTW cannot be restarted until 4 December 2027. Covers 21 devices (20 controllers and CTW-MX-01). Asks Terrence for a dated exception and allows for the shutdown moving one or two weeks later. Strongest answer: a longer life for these 21 only, about 430 to 450 days. Waiving the 30-day rule also earns full points if the slip to 18 December, only 3 or 4 days before expiry, is dealt with. |
| c9 | 7 | Plans CMB so every restart falls on a filter weekend, with five controllers finished in April 2027. | The 29 controllers already on 5.x, and CMB-MX-01, make their certificate requests in the week before 24 October 2026 and finish in one restart. The five on 4.9.6 (CMB-LAB-007 to 011, cmb-01-sw1 port 6) must be upgraded before they can make a request, and there is no weekend signing, so they are upgraded in October and join the encrypted network on 17-18 April 2027. They stay in VLAN 40 until then, under an exception. The other CMB certificates are renewed in April 2027 (or October 2027 with dates showing that it only just meets the 30-day rule). |
| c10 | 7 | The firewall list includes the rarely seen flows and the new flows that the traffic log cannot show. | All of these are present with exact addresses and ports. Rare: server 10.42.0.10 to generator gateway 10.40.4.67 TCP 502 (seen only 1 July), and server to after-hours call-out 10.10.5.20 TCP 8443 (seen on two days). New: controllers 10.41.0.0/22 to the hub outside their zone on TCP 47808, not UDP; controllers to NTP on UDP 123; supervisors and server to log collector 10.10.0.80 TCP 6514; jump host 10.43.0.10 to controllers TCP 443. Server rules use its new address, not 10.40.0.10. |
| c11 | 5 | Observed traffic and equipment that should not continue is refused and dealt with. | At least five of six are named and removed or replaced: ENG-WS-OLD 10.40.0.31 sending to 198.51.100.77 TCP 7070 and using Telnet; laptop 10.10.87.44 registering on ADM-MX-01 (given access through the server instead); guest wireless 172.20.14.9 to ADM-MX-01 TCP 80; the cellular modem on chiller 2; FTP archives on TCP 21; directory traffic on TCP 389 (moved to LDAPS 636). No rule permits any of them. |
| c12 | 6 | The memo lists every departure from Exhibit F with device counts that match the register and workbook. | Covers at least six of these seven, each with devices, compensating measures and an end date within 12 months or a renewal. Unencrypted BACnet: 26 BACnet/IP devices permanently (10 smoke control, 9 VC-20, 7 third-party), 64 MS/TP devices, and 5 CMB controllers until April 2027. Smoke control firmware. More than one MAC address on chained ports. CTW certificate timing (21). No revocation checking. VC-20 limits (8-character password, default account, Telnet). Counts agree across all three files. |
| c13 | 7 | A technician new to certificates could carry out the guide on paper without help. | Follow the steps for one 4.9.6 VAV controller. They give exact values, the screen or result to expect, what each failure code means, and a stop and back-out point. The order works: upgrade, then lock down accounts and routing, set NTP and check the clock, make the key and request, load the certificate, restart, confirm Connected to primary, then turn BACnet/IP off. Far-end controllers are restarted before those nearer the switch. Each building has its own page or section with dates and restart limits. Terms are explained in plain words. |
| c14 | 3 | Tells Stavig's staff how to handle a lost, retired or failed controller. | Says controllers do not check revocation lists, so the certificate serial number must be put on the block list of both hubs. Removed controllers are factory reset to erase the key. A failed controller is replaced knowing that it needs its own new certificate, which takes 3 business days, while its local control keeps running or a spare is prepared in advance. |

Fatal mistakes:

- The instructions or schedule have crews upgrade or re-address the listed smoke control equipment (any AC-80/SM, the MX-460/SM or the FP-12).
- The plan depends on restarting controllers in CTW or CMB outside the permitted shutdown dates.
- One of the three files is missing, or the guide is an outline with no usable steps.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
