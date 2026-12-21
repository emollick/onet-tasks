# Write a secure installation guide for a turbine control job

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Engineers/Architects](../README.md) › everyday assignment for O\*NET task 14674

> **O\*NET task:** Provide customers or installation teams guidelines for implementing secure systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the step-by-step security guide a field crew follows to install, lock down and hand over new turbine controls at a customer's power station. |
|:---|:---|
| Employer (invented) | Corwith Controls, Inc., Fort Collins, CO |
| To hand over | Word secure installation guide with firewall, switch port, open port, exception and sign-off appendices |
| Time a person needs from scratch | **36 hours** (three estimates: 30, 36, 36) |
| Left for a person after the AI | **24 minutes**, so 98.9% of a person's time is saved (three judges: 20 minutes, 24 minutes, 25 minutes) |
| Mistakes that matter | **3**, and 3 harmless slips |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Priya Rogers, Manager, Systems Engineering <progers@corwith-controls.com>  
> **Date:** Thursday, March 12, 2026, 11:56 AM  
> **Subject:** Frenchman Creek secure install guide, need it Wed
>
> Between meetings, so this is quick.
>
> I need the secure installation guide for Frenchman Creek (job FS-26-0417, Eastline Generation Cooperative, TC-400s on Units 1 and 2). It's for Otis Berry's crew, who work straight from it, bay 6 through handover. Deepa Hollis at Eastline reads it too, before she lets us connect to anything of theirs.
>
> One Word file on our SIG template. Number it SIG-26-011, Rev A. Otis wrote up what his crew wants and he's right about the Kiowa one, so follow his notes for the shape of it.
>
> In the back please put:
> - the firewall rules, ready for Patrick to key in
> - switch port settings for all four switches
> - what should still be open on each device once we're done
> - the exceptions we have to file with Eastline, worded so Deepa can act on them
> - the sign-off sheet
> - Bruce's page
>
> Security only. Wiring, mounting and loop checks are in the install manual, just say where they fall in the order. Logan's network list is frozen, so work to it as it stands. Mei's port sheet and her February bulletin are current. Where Eastline's requirements and our usual habits differ, go with Eastline's. No passwords in it anywhere.
>
> To me by end of day Wednesday the 18th. I'll read it that night and it goes to Otis and Deepa Thursday. Staging starts Monday the 23rd so there's no slack.
>
> Thanks, running
>
> Priya
>
> Attached:
> - Otis_Berry_Frenchman_Creek_crew_notes.eml
> - NL-26-0417_Network_and_IP_List_Rev2.xlsx
> - NW-26-0417_Network_Drawing_Rev2.pdf
> - PSR-400_RevF_Ports_Services_Accounts.pdf
> - PSB-2026-03_TC-400_TP-15_Bulletin.pdf
> - EGC-OT-SEC-004_Rev3_Contractor_Security_Requirements.pdf
> - SIG_Template_Rev4.docx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [EGC-OT-SEC-004\_Rev3\_Contractor\_Security\_Requirements.pdf](inputs/EGC-OT-SEC-004_Rev3_Contractor_Security_Requirements.pdf) · PDF, 10 KB
- [NL-26-0417\_Network\_and\_IP\_List\_Rev2.xlsx](inputs/NL-26-0417_Network_and_IP_List_Rev2.xlsx) · Excel workbook, 15 KB
- [NW-26-0417\_Network\_Drawing\_Rev2.pdf](inputs/NW-26-0417_Network_Drawing_Rev2.pdf) · PDF, 6 KB
- [Otis\_Berry\_Frenchman\_Creek\_crew\_notes.eml](inputs/Otis_Berry_Frenchman_Creek_crew_notes.eml) · email, 3 KB
- [PSB-2026-03\_TC-400\_TP-15\_Bulletin.pdf](inputs/PSB-2026-03_TC-400_TP-15_Bulletin.pdf) · PDF, 4 KB
- [PSR-400\_RevF\_Ports\_Services\_Accounts.pdf](inputs/PSR-400_RevF_Ports_Services_Accounts.pdf) · PDF, 21 KB
- [SIG\_Template\_Rev4.docx](inputs/SIG_Template_Rev4.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SIG-26-011\_RevA\_Frenchman\_Creek\_Secure\_Installation\_Guide.docx](output/SIG-26-011_RevA_Frenchman_Creek_Secure_Installation_Guide.docx) · Word document, 83 KB

SIG-26-011\_RevA\_Frenchman\_Creek\_Secure\_Installation\_Guide.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="SIG-26-011_RevA_Frenchman_Creek_Secure_Installation_Guide.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="SIG-26-011_RevA_Frenchman_Creek_Secure_Installation_Guide.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Priya,
>
> The Frenchman Creek secure installation guide, SIG-26-011 Rev A, is ready for you to read tonight. It's on the SIG template. The part Otis's crew works from is 14 pages, and the six appendices you asked for bring it to 31. Firmware comes first, so nothing gets set twice. There are no passwords, factory PINs or SNMP community names in it.
>
> I checked the addresses and switch settings against Logan's Rev 2 list. None of the steps have been tried on real equipment.
>
> **Needed before Monday the 23rd**
> 1. **Doc control:** "By" and "Checked" on page 1 are blank for you to fill in.
> 2. **Deepa, by Friday:** the sealed password list has to fit the devices.
>    - The vibration monitors take 8 characters at most, the clock 12, the UPS cards 16 and the server management ports 20.
>    - The list also needs panel PINs, UEFI passwords and an SNMPv3 user, which her Table 1 doesn't show.
>    - We also need Eastline's CA certificate by March 27.
> 3. **Mei, by Friday:** the port sheet doesn't give first-logon addresses for the switches, clock, UPS cards or server management ports.
> 4. **Otis:** ToolLink and VM-Config have to be on the laptops. He also fills in the phone numbers, and the phone or radio line on Bruce's page.
>
> **Dates to watch**
> - **Exceptions:** there are ten. The guide has Otis file them April 3; April 13 is the last day Eastline's rule allows.
> - **Weekend of April 25–26:** loop checks end Friday the 24th and Unit 1 fires Monday the 27th. Program blocking, the last port checks, about 3 hours of Windows backups and Deepa's Hold B signature all fall in between. Plan on weekend work, and book Deepa for early Monday.
> - **April 30:** our accounts come off with both units running, then the backups are redone because the old ones still contain those accounts. It's a full day.
>
> **My choices, please check**
> - The day-by-day targets in bay 6 are mine.
> - The temporary laptop addresses for setup and port checks (.250, and 10.62.99.5) are not on Logan's list, though nothing in Rev 2 uses them.
> - A few switch commands (`vlan`, `no shutdown`) and the exact form of some Windows baseline commands go beyond what Mei's sheet shows. Patrick should try each on one device first.
> - Traffic inspection is on for the two remote access rules only. A note in Appendix A offers Deepa two more.
>
> If you edit the body, recheck the page numbers on pages 1 and 14.
>
> The guide is in `output/`:
> - SIG-26-011_RevA_Frenchman_Creek_Secure_Installation_Guide.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 24 minutes | 3 | 3 |
| Without it | 50 minutes | 6 | 4 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The guide is complete, follows the crew's requested order and has usable settings throughout. A few instructions could restart a running turbine controller, stall the crew or leave contractor access behind, so those need short corrections first.
  - In the troubleshooting table, warn that certificate fixes on a controller's Security pages restart it, so the turbine must be shut down first; say what to do if it is running. (8 minutes)
  - Correct the firmware caution about addresses being kept, and add a step to check or re-enter each touch panel's network address after its update. (8 minutes)
  - At handover, add an instruction to save the settings on all four switches after the contractor accounts are deleted, so the accounts cannot come back after a restart. (4 minutes)
  - Add a step to set each switch's clock by hand before its security certificate is loaded, because the station clock cannot be reached at that stage. (5 minutes)
- **50 minutes** (counts). The guide is complete, in the right order, and its firewall, switch and exception tables match the source documents. A few instructions could restart a running turbine's controller, stall the crew or leave old accounts behind, so those need short corrections first.
  - In the troubleshooting table, warn that the turbine must be shut down before anyone saves a controller Security page, because saving restarts that controller channel. (10 minutes)
  - Correct the firmware caution about touch panel addresses, and add a step to check or re-enter each panel's network address after its update. (10 minutes)
  - In the handover steps, tell the crew to save each network switch after deleting the two contractor accounts, so the accounts cannot return after a restart. (5 minutes)
  - In the switch stage, add setting each clock by hand before loading certificates, and loading the job's authority certificate on the technician's laptop so no browser warning appears. (15 minutes)
  - Mark which sign-off items, such as port locks and recovery key handover, are done at site, so the workshop column can honestly be signed before the truck leaves. (10 minutes)
- **55 minutes**. The guide is complete, well ordered and gives real values throughout. But the crew follows it literally, and a few steps could restart a running turbine's controller, stall the work or leave contractor accounts behind. All are short corrections.
  - In the troubleshooting table, warn that the turbine must be shut down before anyone saves changes on the controller's Security pages, because saving restarts that controller. (10 minutes)
  - Correct the claim that the update keeps all addresses, and add a step to check and re-enter each touch panel's network address afterwards. (10 minutes)
  - Add steps to set each switch's clock by hand before loading its security certificate, and check whether the firewalls need the same. (10 minutes)
  - Tell the crew to save the settings on all four switches after the contractor accounts are deleted at handover, so the accounts cannot come back. (5 minutes)
  - Have the technician load the job's certificate authority file on his laptop before step 3.7, or say the browser warning is expected there. (5 minutes)
  - On the sign-off sheet, mark port locks and recovery-key handover as site items, so the bay 6 column can be honestly signed before the truck leaves. (10 minutes)
  - Add a place on the sign-off sheet to record each temporary use of firewall rules 3 and 21, including when they were switched off again. (5 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The troubleshooting table sends the crew to the controller's Security pages to fix certificates without saying the turbine must be shut down first. Saving there restarts that controller channel, which is dangerous on a running unit. *(missing)*
2. The firmware caution says addresses are kept, but the touch panels' Network page goes back to factory settings. No step checks or re-enters the panel addresses, so the crew may be unable to reach the panels in step 7.2. *(fact or figure)*
3. At handover the two contractor accounts are deleted from the four switches, but the crew is never told to save the change. If it is not saved, the accounts could return when a switch restarts. *(missing)*
4. Security certificates are loaded on the switches before their clocks are right, because the time source is unreachable until the firewall is set up. The guide itself warns such certificates can be refused. Each clock should be set by hand first. *(reasoning or advice)*
5. Step 3.7 promises no browser warning, but the technician's laptop was never given the job's certificate authority file. A warning will appear even when the work is right, and the guide tells him to stop when results differ. *(does not work)*
6. Every bay 6 row must be signed before the truck leaves, but some rows include port locks and recovery-key handover that happen later at site. The electricians are also told to report missing locks before any are fitted. *(reasoning or advice)*

Slips that would do no harm:

1. Step 9.5 treats a refused download as proof the controller key is in RUN. The firewall rule for that connection was switched off one step earlier, so it would be refused anyway. The test belongs before step 9.4. *(reasoning or advice)*
2. Temporary use of firewall rules 3 or 21 during loop checks is to be noted on the sign-off sheet, but the sheet has no line for it. *(missing)*
3. Step 4.7 says the crew should see 22 firewall rules. The two factory rules are not deleted until step 4.8, so the table will show 24. *(fact or figure)*
4. Step 11.2 says to check four connections to Eastline but lists only three. The fourth, remote access, is off at that point and is tested in step 11.4. *(wording)*

The verdict: A thorough, well-ordered guide whose firewall rules, switch settings, open-port list and exceptions match the source documents. It needs fixes before use: troubleshooting omits a vital shutdown warning, and several steps would stall the crew or leave contractor accounts unsaved.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | about the same | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Turns scattered source files into ordered steps with exact values, expected results and stop points, plus complete firewall, switch port and exception tables. | Gives the crew exact settings, expected results and stop points in working order, backed by complete firewall, switch, exception and sign-off tables. | Gives the crew exact values, expected results and stop points in working order, with firewall rules and switch commands that match the frozen network list. |
| What holds it back | A few sequence gaps, chiefly a troubleshooting fix that omits the shut-down warning and switch changes at handover that are never saved. | A few sequence and warning gaps, notably a troubleshooting fix that restarts a controller channel without saying to shut the turbine down first. | Several sequence and safety gaps remain, notably certificate fixes on controllers without a shutdown warning and panel addresses not re-entered after the firmware update. |
| Why this grade | The crew could work from it directly. The 22 firewall rules, port tables and ten exceptions match the sources, and the working part stays under 15 pages. The mistakes need short corrections, fewer than most professionals would leave. | Every requested piece is there, matches the source lists and can be worked from directly, in about 14 pages plus tables. The missed warnings and ordering slips need fixing, but are short edits most peers would also need. | Everything requested is there, the working part stays at 14 pages, and the rules, ports and exceptions match the source files. A handful of step-order and warning gaps need quick fixes, but most professionals would leave more. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The addresses, firewall rules, switch settings and exceptions are sound and follow the source files. But the crew works line by line and must stop at any mismatch, and a few steps would stop them in the first week.
  - In the switch stage, add a step to set each switch's clock by hand before its security certificate is loaded, because the station clock cannot be reached yet. (8 minutes)
  - Add a step loading the job's root certificate on the technician's laptop, or say a browser warning is expected, so he does not stop work at step 3.7. (6 minutes)
  - Move fitting the six service port locks into the shop stage, and change step 10.7 to a check, so the sign-off sheet and electricians' page agree. (6 minutes)
- **24 minutes** (counts). The guide is complete, matches the source documents and suits the crew. A few steps would stop a technician who follows it literally, or contradict the sign-off sheet. Short wording fixes cure them before it goes out.
  - In step 3.6, tell the technician to set each network switch's clock by hand, because the switches cannot reach the station clock when certificates are loaded. (8 minutes)
  - In step 3.7, have the job's root certificate installed on the technician's laptop, or say a browser warning is expected, so he does not stop work. (5 minutes)
  - Move fitting the six service port locks into the shop stage, leaving a check at site, so the sign-off sheet and electricians' page are right. (8 minutes)
  - In step 14.4, name Deepa for the final backups of the two UPS cards and two server management ports, since the others have no logon there. (3 minutes)
- **25 minutes**. The order, settings, firewall rules, exceptions and sign-off sheet are sound and match the source files. But two instructions contradict the guide itself and would stop a crew told to halt whenever a result differs.
  - Correct the switch certificate step: set each switch's clock by hand first, and load the job's root certificate on the technician's laptop so the promised result appears. (15 minutes)
  - Make the port lock instructions agree: fit the six locks in the workshop before the truck leaves, or change the sign-off sheet and electricians' page to match. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Step 3.7 loads security certificates on the four network switches before they can reach the station clock, and nobody is told to set their time by hand. By the guide's own rule, a device with a slow clock refuses its certificate. *(reasoning or advice)*
2. Step 3.7 promises a browser padlock with no warning, but the technician's laptop is never given the job's root certificate, so it will warn. The guide tells him to stop whenever a result does not match. *(does not work)*
3. Service port locks are first fitted at site in step 10.7, but the sign-off sheet wants them ticked before the truck leaves. The electricians' page also treats a missing lock as an alarm days earlier. Fit them in the shop or correct both pages. *(reasoning or advice)*

Slips that would do no harm:

1. Step 14.4 gives the final backups to Alejandra and Oscar only. Neither has an account on the two UPS cards or two server management ports, so Deepa should be named for those four. *(fact or figure)*
2. Step 12.5 says temporary firewall rule changes during loop checks are noted on the sign-off sheet, but the sheet has no space for them. It needs a short log of rule, time on, time off and initials. *(missing)*
3. Step 11.2 says to check four connections to Eastline but lists only three. The fourth, remote access, is off at that point and is tested in step 11.4. *(wording)*

The verdict: A thorough, usable guide: the order of work, firewall rules, switch settings, open ports and exceptions all match the source files. The switch certificate step will probably stall the crew as written, and the port lock timing contradicts the sign-off sheet.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | Gives the crew a 14-page, in-order procedure with exact values, plus firewall, switch, exception and sign-off tables that match the source lists. | Turns the source documents into a dated, ordered work plan with exact settings, expected results, hold points and key-in-ready firewall and switch tables. | Turns scattered source files into an ordered, 14-page working guide with exact values, expected results, stop points, and complete firewall, switch and exception tables. |
| What holds it back | Switch certificates are loaded before the switches have correct time, and the promised clean padlock will not appear, so the crew would stop there. | Step 3.7 loads switch certificates before the switch clocks are right and promises a warning-free padlock the laptop cannot show, so the technician may stop. | The switch certificate step comes before the switches have correct time, and its promised clean padlock will not appear, so the technician could stall there. |
| Why this grade | Everything asked for is there, in working order, with real values checked against the frozen network list. A few sequence slips in the switch and port-lock steps need quick fixes, but most professionals would leave more gaps. | Everything requested is there, with exact values matching the source files, in working order and within the crew's page limit. The certificate and port-lock sequencing errors are real but quick to fix; most professionals would leave more gaps. | Everything requested is there, in the crew's working order, with real values that match the source lists. The certificate and port-lock sequencing slips need quick corrections, but most professionals would leave more gaps in a job this detailed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared all 22 firewall rules (Appendix A) with data flows DF-01 to DF-25 for source, destination, port, normal state, comment and logging. All match. Same-VLAN flows are correctly left out, and rules 9 and 10 follow DI1 with Detect.
- Compared all four switch tables and command blocks (Appendix B) with the Switch ports sheet. Ports, VLANs, trunks, native 998, parked 999, sticky/restrict and the clause 4.2 exemptions all match.
- Checked Appendix C open ports against PSR-400 Tables 1 to 7 and the data flows. Matches for all 26 devices.
- Worked out the exceptions independently from PSR-400 Table 9 and clauses 3.3 and 6.2: 3 password-length plus 7 plain-syslog gives ten. Matches Appendix D.
- Checked Table 1 accounts against Eastline Table 1 and PSR-400 Table 8. Matches. The count of 23 places for account deletion is right.
- Compared both firmware SHA-256 hashes, file names, versions and the B-then-A-then-panel order with the bulletin. Matches.
- Checked dates: 5 working days before Hold A is Apr 13, weekdays are right, and the laptop patch and definition windows hold. Correct.
- Checked device count (26), certificate count (18), the nine Hold B records and the port check time (about 3 hours). Correct.
- Rendered the Word file: 31 pages, with a 14-page body. Contents page numbers match, nothing overlaps, and no passwords were found.
- Walked the steps in order for dependencies. The switch certificate step (3.7) comes before the switch can get time.

Inspector 2:

- Device count, hosts, addresses, VLANs, switch and port numbers against NL-26-0417 Rev 2: all 26 Corwith devices present and correct
- Firewall rules 1 to 22 against DF-01 to DF-25: source, destination, port, Normal state, inspection and the no-rule list all match; deny-all is last and logged
- Switch tables and command blocks for FC-SW-1 to -4 against the Switch ports sheet and PSR-400: access VLANs, trunks, native 998, unused 999 and shut, lock exemptions all correct
- Appendix C open ports against PSR-400 Tables 1 to 7 and the job's flows: correct for every device
- Exceptions worked out independently: 3 password (2 VIB, clock) and 7 plain syslog (2 panels, 2 VIB, clock, 2 UPS) = 10; matches Appendix D
- SHA-256 values, firmware versions and B-then-A update order against PSB-2026-03: match
- Dates and working days (Apr 13 filing limit, Hold A/B/C, patch and definition ages): correct
- Accounts and handover deletions against EGC Table 1 and PSR-400 Table 8: correct; 18 certificates counted and correct
- Rendered the Word file: 31 pages, body 14 pages, page references right, no unreadable or overlapping parts
- Searched for passwords, factory PINs and SNMP community names: none found
- Walked the steps in order looking for things a step needs that have not been done yet: found the problems listed below

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Firmware comes before any security setup. All four TC-400 channels (received at 5.3.1) go to 5.4.2, channel B then A, then both TP-15 panels (3.0.4) go to 3.1.1. The bulletin says the update wipes the Security, Comms and System pages. NS-24 and EG-2 need no update. After firmware: time, certificates, ToolLink Secure on and tested, legacy off, accounts and services, OPC UA policies last.
   - The work **agrees**
2. Firewall: 20 of the 25 data flows cross VLANs and need a rule (DF-01, 02, 03, 07 to 23). DF-04, 05, 06, 24 and 25 stay in one VLAN or are direct fiber and need none. Delete factory rules 1 (LAN-to-any) and 2 (EG Cloud), switch EG Cloud off, and end with a logged deny-all. Every rule is logged and carries its DF number. More than 20 rules is fine if a flow is split by zone or port.
   - The work **agrees**
3. Four rules are left off at handover: DF-03, DF-12, DF-13 and DF-23. DF-12 and DF-13 are the remote access path: they follow the REMOTE ACCESS key switch (DI1 on both firewalls) and have inspection set to Detect, not Prevent.
   - The work **agrees**
4. Switches: 34 of 112 ports are used and 78 are unused, to be shut in VLAN 999: SW-1 5-24 and 26-28 (23), SW-2 the same (23), SW-3 8-23 and 28 (17), SW-4 6-8, 12-20 and 26-28 (15). Trunks use native VLAN 998 and only the listed VLANs. The 23 device access ports get one sticky MAC with violation 'restrict', not 'shutdown'. SW-4 ports 21 to 23 and the trunks are exempt from the lock.
   - The work **agrees**
5. Open at the end: TC-400 tcp 4840, 20000, 44310 (Modbus server 502 off, because the controller is only a Modbus master); TP-15 tcp 443; VM-16 tcp 502; clock tcp 443 and udp 123; switches tcp 22, 443 and udp 161 (v3); firewalls tcp 22, 443 on MGMT addresses; UPS tcp 443 and udp 161 (v3); BMC tcp 443; HIS-1 tcp 445; HISR-1 tcp 443, 5461; RLY-1 tcp 6514, 8531, 8443 and udp 514; JMP-1 and EWS-1 tcp 3389; OPS-1 and OPS-2 none. Remote Desktop must be turned off by hand on OPS-1, OPS-2, HIS-1, HISR-1 and RLY-1.
   - The work **agrees**
6. Exceptions: 10 lines on form EGC-SEC-12, covering 7 devices. Clause 3.3 password length (3): FC1-VIB and FC2-VIB (8 characters), FC-CLK-1 (12). Clause 6.2 plain syslog (7): both PNLs, both VIBs, FC-CLK-1, both UPSs. None for panel PINs, Modbus TCP, DNP3 or Eastline-owned devices. Due to Eastline by Monday April 13, five working days before Hold A on April 20.
   - The work **agrees**
7. Hold points: Hold A on April 20 before SW-4 port 21 (Eastline drop) or ports 9 to 11 (compressor PLC, CEMS, RTU) are connected, with the compressor cell modem confirmed removed before port 9 is plugged in. Hold B before first sync on April 27, with clause 8.1 records delivered, allow listing in blocking mode and backups done. Hold C on April 30: cw-oberry and cw-pfuller deleted, password list returned, controller keys in RUN and handed over.
   - The work **agrees**
8. Open port scans are done only with both units shut down, one controller channel at a time, from a temporary port in the same VLAN that is shut again afterwards. At site that means before first fire on April 27. Operator stations are exempt from screen lock and the fcoper account from lockout, so the OPS baseline is run with -NoScreenLock and fcoper goes in CwNoLockout.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
