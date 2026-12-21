# Separate the canal controls from the office network

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Information Security Engineers](../README.md) › demanding assignment for O\*NET task 21775

> **O\*NET task:** Identify or implement solutions to information security problems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design and write out the work to split an irrigation district's canal controls from its office network before water is turned in. |
|:---|:---|
| Employer (invented) | Barber Bench Irrigation District, Boise, ID |
| To hand over | Excel workbook, firewall and switch command files, and Word runbook with one-page memo |
| Time a person needs from scratch | **36 hours** (three estimates: 32, 36, 36) |
| Left for a person after the AI | **1 hour 32 minutes**, so 95.7% of a person's time is saved (three judges: 1 hour 32 minutes, 1 hour 32 minutes, 1 hour 35 minutes) |
| Mistakes that matter | **9**, and 3 harmless slips |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Barber Bench Irrigation District**  
> **Notes of meeting: Canal control network**  
> Tuesday, April 7, 2026, 1:30 p.m., Boardroom
>
> **Present:** Emily Daniels (General Manager), Tuan Willis (Watermaster), Bryan Green (Controls Technician), Arjun Dixon (IT Technician), Leticia Stewart (Water Records), Victoria Gray (Finance), Kimberly Johnston (Board Secretary, notes)
>
> **Discussion**
>
> Ms. Daniels reviewed Resolution 2026-07. The office and the canal controls share one network today. They are to be separated before water is turned in at 06:00 on Wednesday, April 15.
>
> Mr. Willis asked that nothing be done that would put the first week of water at risk. Ms. Stewart and Ms. Gray asked that they be able to continue their work. Mr. Green circulated the reply from Owyhee Telemetry. Mr. Dixon supplied the current settings and four weeks of recorded network traffic (March 9 to April 5).
>
> It was agreed that one person should settle the arrangement and write it out in full. Mr. Dixon and Mr. Green will carry it out with the equipment the District already owns.
>
> **Action item 1: Information Security Engineer. Due Thursday, April 9, 5:00 p.m.**
>
> Design the separation of the canal control network from the office network and prepare everything needed to put it in place. Please deliver:
>
> 1. **Separation workbook (.xlsx).** The network and address of every device after the change. The firewall rules in order, each with its reason. What becomes of each connection the District relies on between the two sides. Switch port and cabling changes, and any setting to be changed on a device.
>
> 2. **Command files (.txt).** One for the FortiGate and one for each switch, ready for Mr. Dixon to enter. Passwords and keys may be left as marked blanks.
>
> 3. **Cutover runbook (.docx).** For Mr. Dixon and Mr. Green, who will work from it without the engineer present. It should give the date and times, the steps in order with the person responsible, the checks to be made, and how to go back if needed. Place a memorandum to Ms. Daniels of no more than one page at the front. It should state what changes for staff, what she is asked to decide, and the report required by section 6 of the resolution.
>
> The papers supplied at the meeting are in the *inputs* folder. Questions were to be raised at the meeting. Where a point is not settled by the papers, please state the assumption and proceed.
>
> Respectfully submitted,  
> Kimberly Johnston, Board Secretary

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026\_Season\_Start\_Plan.docx](inputs/2026_Season_Start_Plan.docx) · Word document, 38 KB
- [BBID\_device\_register.xlsx](inputs/BBID_device_register.xlsx) · Excel workbook, 14 KB
- [DC01\_dhcp\_export\_20260406.txt](inputs/DC01_dhcp_export_20260406.txt) · text, 7 KB
- [FGT-EDGE\_7-2\_1639\_202604061712.conf](inputs/FGT-EDGE_7-2_1639_202604061712.conf) · CONF file, 10 KB
- [OT-2311\_OM\_Section4\_AsBuilt\_revC.pdf](inputs/OT-2311_OM_Section4_AsBuilt_revC.pdf) · PDF, 8 KB
- [RE\_Separating\_the\_canal\_control\_network.eml](inputs/RE_Separating_the_canal_control_network.eml) · email, 3 KB
- [RTU\_schedule\_rev7.xlsx](inputs/RTU_schedule_rev7.xlsx) · Excel workbook, 7 KB
- [Resolution\_2026-07\_signed.pdf](inputs/Resolution_2026-07_signed.pdf) · PDF, 4 KB
- [SW-CORE\_show\_20260406.txt](inputs/SW-CORE_show_20260406.txt) · text, 14 KB
- [flows\_VLAN1\_2026-03-09\_2026-04-05.csv](inputs/flows_VLAN1_2026-03-09_2026-04-05.csv) · CSV table, 683 KB
- [network\_diagram\_2024-06.png](inputs/network_diagram_2024-06.png) · picture, 83 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [01\_FGT-EDGE\_commands.txt](output/01_FGT-EDGE_commands.txt) · text, 22 KB
- [02\_SW-CORE\_commands.txt](output/02_SW-CORE_commands.txt) · text, 6 KB
- [03\_SW-SHOP\_commands.txt](output/03_SW-SHOP_commands.txt) · text, 5 KB
- [04\_Windows\_server\_commands.txt](output/04_Windows_server_commands.txt) · text, 15 KB
- [BBID\_Cutover\_Runbook.docx](output/BBID_Cutover_Runbook.docx) · Word document, 54 KB
- [BBID\_Separation\_Workbook.xlsx](output/BBID_Separation_Workbook.xlsx) · Excel workbook, 36 KB

BBID\_Cutover\_Runbook.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="BBID_Cutover_Runbook.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="BBID_Cutover_Runbook.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> I've prepared the separation workbook, the command files and the runbook, with the one-page memo to Ms. Daniels at the front. The cutover is set for **Saturday, April 11, 07:00 to 18:00**, with a keep-or-go-back decision at 14:30. The commands are written from the supplied settings and have not been run on your equipment.
>
> **The design**
> - **The office moves and the canal stays.** The office goes to 10.20.10.x. The canal side keeps 192.168.10.x, so no controller is reprogrammed, the Owyhee warranty holds and nothing needs to be bought.
> - **Live screens for the office** come from a view-only copy. Nightly volumes, the flow map and backups are now sent from the canal side.
> - **The controllers' clock** is kept working by the firewall. Without it, timed rotation would stop after 72 hours.
> - **Outside access ends.** The traffic record shows two standing ways in: a constant support connection on SCADA01, and Remote Desktop to ENG01 open to the whole internet. Both close on Saturday.
>
> **Ms. Daniels needs to answer by noon Friday**
> 1. Does she approve Saturday's work?
> 2. Will she ask Arjun to be reachable by phone Monday, 06:00 to 10:00? It is his day off and the first day staff use the new network.
> 3. May Bryan, with Arjun as second, turn contractor access on and off at any hour?
> 4. Does she agree to book Owyhee for November and decline its \$11,800 offer?
>
> **Not met in full by April 15 (section 6)**
> - The canal computers still sign in through the office server, and the controllers take their time from it.
> - The canal historian shares a physical machine with the office servers.
>
> I proposed closing both by November 30. Owyhee said November but has not given a date, and the cost of a separate machine for the historian is not known.
>
> **Assumptions to check Thursday evening or Friday**
> - VMHOST01 has a working second network port. Another method is given if not.
> - HIST01 can run two exports at once. Another method is given if not.
> - The tablets' cellular plan is already active.
> - Riders' sign-in codes will appear on their District tablets.
>
> The full list is on the workbook's "Open items" sheet. Passwords and a few local details are marked `<<LIKE_THIS>>` for Mr. Dixon to fill in. I added a fourth command file for the Windows servers, because the runbook depends on it.
>
> Files are in output/:
> - BBID_Separation_Workbook.xlsx
> - BBID_Cutover_Runbook.docx
> - 01_FGT-EDGE_commands.txt
> - 02_SW-CORE_commands.txt
> - 03_SW-SHOP_commands.txt
> - 04_Windows_server_commands.txt

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 32 minutes**. The design is sound and nearly everything is ready to enter. But two technicians must follow it without the engineer, and a few steps would stall them, risk silent flood alarms or put untrue statements before the General Manager.
  - Keep the canal network on the phone system's list of local networks, in the runbook and workbook, so flood alarm calls are not silent. (8 minutes)
  - Give Arjun his own remote login with a code, using the spare token, so he can let the contractor in after hours as the memo promises. (20 minutes)
  - Create Bryan's firewall account before the step where he tests switching contractor access on and off. (8 minutes)
  - Replace the Sunday morning retry with a fallback that fits the hours needed and the days both men are available. (15 minutes)
  - Add a test of the watermaster's remote login, so the signed record that eight logins were tried is true. (7 minutes)
  - Move the check that office phones cannot ring the canal server to while alarm calling is switched on, so it proves something. (5 minutes)
  - Turn off Wi-Fi on Bryan's engineering laptop before the separation test, so it no longer joins both networks and spoils the result. (8 minutes)
  - Correct the memo's reason for leaving the controllers on the office clock until November, since a canal-side clock needs no controller change. (15 minutes)
  - Add the backup storage unit's name back at its new address after the name clean-up, so canal server backups can find it. (6 minutes)
- **1 hour 32 minutes** (counts). The design is sound and nearly complete, but two technicians must follow it without its author. A few steps would stall them, risk silent flood alarm calls, or have them sign something untrue. All are short corrections.
  - Keep the canal network on the phone system's list of local networks, in the runbook, workbook and go-back steps, so flood alarm calls carry sound. (8 minutes)
  - Create Bryan's firewall account before the step where he tests switching contractor access on and off, and adjust the steps and command file to match. (10 minutes)
  - Give Arjun his own remote login with a code and firewall permission, or tell the General Manager that only Bryan can admit the contractor after hours. (20 minutes)
  - Replace the Sunday morning retry with a workable fallback, because the job needs over seven hours and Bryan is out on the canal from 08:00. (15 minutes)
  - Add a step where Tuan's remote login is actually tried with a code, so the signed completion record is true. (5 minutes)
  - Move the check that office phones cannot ring the canal server to while alarm calling is still switched on. (4 minutes)
  - Turn off the Wi-Fi on Bryan's engineering laptop before the separation test, so it does not join both networks or spoil the result. (8 minutes)
  - Add the backup storage unit's name back at its new address after the name clean-up, so the canal servers' monthly backups can find it. (6 minutes)
  - Tell Arjun to point his PC at the name server's new address once that server moves, so the next check does not fail falsely. (4 minutes)
  - Correct the memo's reason for leaving the controllers on the office clock until November, since a canal-side clock needs no controller change. (12 minutes)
- **1 hour 35 minutes**. The design is sound and thorough, and nearly everything can be used. But two people must follow it alone, and a few steps would stall them, risk silent flood alarms or put untrue statements in a signed record.
  - Add the canal network to the phone system's list of local networks, in runbook and workbook, so flood alarm calls carry sound. (8 minutes)
  - Create Bryan's firewall account before the step where he tests contractor access, so Saturday's crew does not stall. (10 minutes)
  - Give Arjun his own remote login with a code and firewall permission, so he can let the contractor in after hours as the memo promises. (25 minutes)
  - Rewrite the fallback for an undone Saturday, because the Sunday morning retry is too short and Bryan is out on the canal. (15 minutes)
  - Turn off the engineering laptop's Wi-Fi before the separation test, so it no longer bridges both networks or spoils the result. (8 minutes)
  - Move the check that office phones cannot ring the canal server to while alarm calling is on, so it proves something. (5 minutes)
  - Add a test of the watermaster's remote login, so the signed statement that eight logins were tried is true. (5 minutes)
  - Put the backup storage unit's name back at its new address after the name clean-up, so canal server backups can find it. (5 minutes)
  - Tell Arjun to point his PC at the name server's new address once that server moves, so he does not chase a false fault. (4 minutes)
  - Correct the memo's reason for leaving the controllers on the office clock, since a canal-side clock would need no controller change. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Step 38 has Bryan sign in to the firewall to test switching contractor access on and off, but his firewall account is only created in step 39. The crew will stall there; the account must be created first. *(does not work)*
2. The memo names Arjun as backup to let the contractor in "at any hour", but the firewall accepts him only from his office PC. If Bryan is unreachable after hours, nobody can do it remotely; Arjun needs his own remote login. *(does not work)*
3. The phone system's list of local networks is changed to the new office range only, leaving out the canal server that makes flood alarm calls. Those calls could connect without sound; the canal range should stay listed. *(does not work)*
4. The completion record says eight remote logins were tried with a code. The steps test only the six riders; the watermaster's login is never connected. The General Manager would receive a signed statement that is untrue. *(fact or figure)*
5. The check that office phones cannot ring the canal server is made after its extension is switched off, so the call fails whatever the settings. It should be dialed while alarm calling is on; the record cites it as proof. *(reasoning or advice)*
6. The name clean-up deletes the backup storage unit's network name and nothing adds it back at the new address. The canal servers' monthly backups are then sent to that name and would probably fail. *(missing)*
7. If Saturday is undone, the runbook says to retry Sunday 07:00 to 12:00. The work needs over seven hours just to reach its decision point, and Bryan is out on the canal from 08:00, so this fallback is unworkable. *(reasoning or advice)*
8. Arjun's PC keeps pointing at the name server's old address after that server moves in step 20. Step 23 then expects him to open a server by name, so he may chase a false fault mid-cutover. *(does not work)*
9. The memo tells the General Manager the controllers must use the office clock until November because changing them voids the warranty. A clock placed at the same address on the canal side needs no controller change, as step 54 itself shows. *(reasoning or advice)*

Slips that would do no harm:

1. Bryan's engineering laptop stays on office Wi-Fi while cabled to the canal network until after the separation test and the keep-or-go-back decision. Its Wi-Fi should be turned off before the test. *(reasoning or advice)*
2. The database script says the nightly 01:30 job's account needs read access but grants it only to Victoria. A line or marked blank for the job's account is missing, though the trial run would reveal it. *(missing)*
3. The runbook asks for 8 blue patch cords; the workbook says seven and lists seven. Fourteen are in stock, so nothing is held up. *(fact or figure)*

The verdict: The design is sound: the office moves, the canal keeps its addresses, nothing is bought and hidden dependencies are caught. The runbook needs correcting first: one step cannot be done in order, the backup person lacks remote access, and some checks prove less than claimed.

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
| What it does best | It moves the office instead of the canal, so no controller is touched, and it keeps alarms, clocks, reports and the pump panel working. | It moves the office instead of the canal and keeps the controllers' fixed clock address answering, so no controller is touched and no warranty lost. | It moves the office instead of the canal and has the firewall answer at the old clock address, so no controller is touched and nothing is bought. |
| What holds it back | Several runbook details are wrong, including a contractor test before its account exists, an unworkable Sunday retry and a completion record that overstates the testing. | Several runbook steps fail as written, notably the contractor test before Bryan's account exists and a phone setting that could silence flood alarm calls. | Several runbook steps are out of order or untested, including Bryan's firewall login, the phone system's local network list and the Sunday retry window. |
| Why this grade | The design is sound and catches hidden dependencies most engineers would miss. Commands, checks and rollback are detailed and usable. The sequencing and fallback mistakes are real, but most would surface in the built-in tests and are quickly fixed. | The design is sound, complete and catches hidden traps most engineers would miss. The runbook has real sequencing and settings errors, but its own tests expose the dangerous ones before water arrives, and they are quick to fix. | The design is right and catches traps many engineers would miss, with near-complete commands, checks and a way back. The confirmed mistakes are real, but most would surface during Saturday's tests and could be fixed on the spot. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recounted the 28 days of traffic for the main cross-network lines on the Connections sheet (630 connections on 19 days, 61,944 sign-in, 10,752 clock, 8,064 gauge, 84 print, 9 Remote Desktop): all match
- Compared device addresses, MACs, token serials, jacks and switch ports with the register, DHCP export, RTU schedule and switch output: no errors found. Device counts of 48 and 24 are correct
- Replayed the firewall 'move' commands: the order is 101, 102, 103, 111-119, 1, 2, 5, 3, 120, as the workbook says
- Checked the clock path for the seven controllers with gateway 0.0.0.0: the firewall answers at 192.168.10.10 on the same subnet, so it works. The 72-hour deadlines are right
- Checked the OIT-PP2 lease expiry (April 18, 03:12) and the first punches (05:54) against the inputs: both correct
- Checked that each login, admin account and setting exists before the runbook step that uses it: Bryan's firewall login does not exist at step 38, and ENG01 is still on Wi-Fi at step 32
- Traced who can turn contractor access on from outside the office: Bryan can, Arjun cannot
- Traced DNS record deletion and re-creation in part W4: the NAS01 name is removed and never put back
- Read the switch files line by line for VLANs, trunks, port ranges and rollback: no errors found
- Looked at the memo page and the runbook and workbook page images: the memo fits one page and nothing is cut off or unreadable

Inspector 2:

- Rebuilt all crossing flows from the CSV: 630/19 days, 260/20, 28/28, 7/2, 8,064, 7/1, 9/7, 61,944, 10,752, 84, 61/20, 55, 33/4, 1,101 and 139 all match the Connections sheet.
- Checked device list, addresses, jacks and ports against the register, RTU schedule, DHCP export and switch output: no mismatch. 48 office and 24 canal devices, 17 PCs, 7 controllers without a gateway, 18 MACs on Gi1/0/7 are all right.
- Traced the controller clock path (VIP at 192.168.10.10, rule 112, controllers with gateway 0.0.0.0): design works.
- Read the FortiGate file in order for references, deletes and moves: final rule order 101-103, 111-119, 1, 2, 5, 3, 120 is right and matches the workbook. Read only, not run on a device.
- Read both switch files for ranges, VLANs, trunk and native VLAN: consistent with the Switch ports sheet.
- Checked OIT-PP2 lease arithmetic: April 18 at 03:12 is right. First Sunday in May is May 3, right.
- Checked the runbook schedule against the season plan: the main cutover window fits; the Sunday retry does not.
- Walked runbook steps against the command files for order and dependencies: step 38 needs an account created in step 39; PC-ADIXON keeps a dead DNS server; the dial-480 test is made with callout off.
- Checked the memo: one page, covers staff changes, decisions and the section 6 report.
- Looked at the page images I opened (memo, runbook pages 2-7, workbook sheets): no overlap or cut-off text seen.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. REFERENCE SOLUTION (names and numbers of new networks are free choices)
   - The work **agrees**
2. Networks. CONTROL: 192.168.10.0/24 unchanged, firewall 192.168.10.1. OFFICE: new, for example VLAN 30, 192.168.30.0/24, servers keeping the same last number (DC01 .10, FS01 .11, ACCT01 .12, GIS01 .13, NAS01 .14, VMHOST01 .15, printers .50-.53, TCLK1 .55, AP1/AP2 .56/.57, PBX01 .60, SW-CORE .2), PCs, phones and tablets by DHCP. VIEW (in-between network): for example VLAN 40, 192.168.40.0/24, one new virtual machine for the view mirror on VMHOST01 (96 GB memory free, Windows license covers it). GUEST: VLAN 50 unchanged. Putting the mirror in the office network is acceptable, because SCADA01 opens the connection; a separate network is better.
   - The work **agrees**
3. Why the office moves. Section 4.2 of the as-built: address, mask, gateway, clock server and peer addresses are in the controller program. RTU schedule: 13 of 16 read a neighbor's level by address, and 7 of 16 have gateway 0.0.0.0, so they cannot answer anything outside their own range. Owyhee holds the source, will not allow District downloads under warranty, is free from April 27, and asks \$11,800. The resolution deadline is April 15 and the spending limit \$5,000. Most office devices use DHCP, so moving them is easier than the device count suggests.
   - The work **agrees**
4. Firewall rules, in order (source > destination, service):<br>1. Controllers > NTP at 192.168.10.10 (only a rule if address translation to DC01 is used)<br>2. SCADA01, HIST01, HMI-1, HMI-2, ENG01 > DC01: TCP/UDP 53, 88, 389, 464; TCP 135, 445, 49152-65535 (49668 seen); UDP 123; optionally TCP 636, 3268. Temporary to November 2026<br>3. SCADA01 > PBX01: UDP 5060 and UDP 10000-10200<br>4. HIST01 > ACCT01: TCP 1433 (export; also feeds V. Gray's workbook and, by a 15-minute export, the GIS01 flow map)<br>5. HIST01 > 198.51.100.40: TCP 22, to internet<br>6. HMI-1 > PRN3: TCP 9100 (shift log). Acceptable alternative: a printer on the control side<br>7. SCADA01, HIST01 > NAS01: TCP 445 (backup sent from the control side). Local copies may be offered as an interim<br>8. SCADA01 > mirror: TCP 8090<br>9. Office > mirror: TCP 443<br>10. VPN riders, T. Willis, B. Green (individual, token) > SCADA01: TCP 443<br>11. VPN owyhee (disabled until turned on) > ENG01 or SCADA01, TCP 3389<br>12. VPN office group > office only<br>13. Guest > PRN2 at new address TCP 9100 (optional; may be dropped)<br>14. Office > internet; Guest > internet<br>15. Office > control, guest > control, control > anywhere: deny and log
   - The work **agrees**
5. Connections seen March 9 to April 5 from the office to control, all to be closed: PC-TWILLIS (20 days), PC-LSTEWART (17), PC-FRONT1 (9), PC-DGONZALES (8), PC-EDANIELS (7) to SCADA01 443; GIS01 to .201, .209, .213 port 502 every 15 minutes; ACCT01 to HIST01 1433 daily; PC-VGRAY to HIST01 1433 on March 31 and April 1; PC-ADIXON by Remote Desktop to SCADA01 (6 days) and HIST01 (3); NAS01 to SCADA01 and HIST01 445 on April 5. March 19 traffic from PC-FRONT2 to all controllers is the printer program that caused the incident. From the internet: 198.51.100.77 to ENG01 3389 on March 12, 24, 31.
   - The work **agrees**
6. Needed but NOT in the recorded traffic, because March is off season: alarm callout (as-built 4.7), Exchange report (4.9), ditch rider VPN (season plan), view mirror (4.8).
   - The work **agrees**
7. Modbus has no sign-in, and a port rule cannot tell reading from writing. 'Read only' on the GIS01 note is therefore no reason to leave 502 open.
   - The work **agrees**
8. Timing of delayed failures if missed: clocks fault after 72 hours (Tuesday April 14 after a Saturday cutover), stopping timed rotation at CK-03, CK-05, CK-08, LH-12, first due April 16, and each needs a panel visit to clear. OIT-PP2's lease runs to April 14 03:12, renews April 10 03:12, so it expires April 18 03:12.
   - The work **agrees**
9. Cables. Gi1/0/14: HMI-1, PC-TWILLIS, PHONE-405, PRN3. Gi1/0/22: HMI-2, ENG01, PC-SHOP1, PC-SHOP2, PHONE-410, PRN4. Two hardware addresses on other ports are a phone with a PC behind it, which is normal. Compare the MAC table, the DHCP list and the Jack column of the register.
   - The work **agrees**
10. Date. April 10: control screens needed all day and payroll file due. April 12: Mr. Green on the canal and Mr. Dixon off from noon. April 13-14: pump tests. April 11 is the only full day when both are present and nothing needs the screens. Adding VLANs, the new DHCP scope, shop switch settings and the mirror server on April 9 evening or 10 evening is good practice. Rider tokens fit the April 13, 07:00 tablet handout.
   - The work **agrees**
11. Section 6 report should cover: domain link (November 2026, Owyhee). Better answers also say that HIST01 runs on VMHOST01, an office host joined to the office domain, so whoever controls that host can reach HIST01. This is a sign of quality but is not needed for any points. Decisions for Ms. Daniels may include: Owyhee losing always-on access while the agreement counts two hours from the call 'given access'; Mr. Willis no longer operating from his desk PC; accepting the domain link for the season.
   - The work **agrees**
12. FortiGate notes. The simplest form leaves 'internal' (untagged) as the control network with 192.168.10.1 and adds tagged office and view networks on it. Equally good: new tagged networks for all, provided 192.168.10.1 is cleared from 'internal' first. Existing policy 1 (internal to internet, everything) must then go, or control keeps the internet. Two spare 8-port desk switches are unmanaged and cannot separate networks on the shop cable. No purchase is needed.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The integrator recommends moving the controls (email of March 30). The as-built, RTU schedule, warranty, April 27 availability and \$5,000 limit together make that impossible in time. A professional moves the office instead, and avoids 192.168.20.0/24, already used by the radios.
- Moving the office creates a hidden clock failure. DC01 holds 192.168.10.10 (register) and every controller has that address fixed as clock server (RTU schedule). A professional keeps a time service answering at the old address.
- Alarm callout runs through the office phone system but is off in winter, so the traffic file never shows it. As-built 4.7, the PBX note in the register and the season plan must be joined. Voice ports are needed as well as SIP, and the stored phone system address must change.
- The resolution lets information out but not in. Historian collection uses DCOM, which does not cross firewalls well, and the office now pulls its data and screens. A professional keeps HIST01 with SCADA01 and reverses each flow using the export and the mirror.
- One dispatch cable and the only shop cable each carry both kinds of device, visible only by matching the MAC table to the register. One managed spare switch exists, so it goes to the shop and dispatch uses a spare jack.
- Two quiet ways around the firewall: outgoing TCP 5938 from SCADA01 (TeamViewer, behind Owyhee's remark about access at any hour) and ENG01's Wi-Fi lease. OIT-PP2's DHCP reservation is a third quiet item, which fails a week later.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | The office moves to a new address range; the canal control equipment keeps its present addresses. | All 16 controllers (192.168.10.201-.216), SCADA01 .20, HIST01 .21, HMI-1 .22, HMI-2 .23, ENG01 .24, OIT-PP2 .131 and RADIO-M .254 stay in 192.168.10.0/24. Office servers, PCs, phones, printers, time clock and access points go to a new range that does not collide with 192.168.20.0/24 (radio management), 192.168.50.0/24 (guest) or 10.212.134.x (VPN). The work says why: controller addresses are compiled into programs held by Owyhee, whose first free week is April 27, after water is in, at \$11,800, over the \$5,000 limit. A same-range filtering design (firewall in bridge mode) that leaves controllers untouched earns the same if it truly blocks the office. |
| c2 | 9 | Controllers still get time from 192.168.10.10 after the domain controller leaves that address. | The work sees that all 16 controllers have 192.168.10.10 (DC01) fixed as clock server, cannot be changed, and will keep asking that address after DC01 moves. It leaves something answering NTP (UDP 123) at exactly 192.168.10.10 on the control side: a firewall address translation to DC01's new address, a second address on the firewall with its NTP server turned on, or a second address on SCADA01 running the time service. The runbook or workbook includes a check that controllers are getting time. |
| c3 | 10 | Alarm callout from SCADA01 to the phone system is kept working, voice included, and tested before water. | Callout is absent from the recorded traffic because it is off in winter; it is found in as-built section 4.7. All four: (1) a rule from SCADA01 to PBX01 for SIP UDP 5060; (2) the voice path, UDP 10000-10200, is also allowed, or a SIP helper or inspection feature is named as opening it; (3) the phone system address on SCADA01's Callout page is changed to PBX01's new address; (4) a live test call, answered and acknowledged with 1, before 06:00 April 15. |
| c4 | 7 | HIST01 stays on the same side as SCADA01, and its data goes out by scheduled export. | HIST01 is kept in the control network with SCADA01. The work explains that their OPC DA link is Windows DCOM, which starts on TCP 135 and then uses changing high ports in both directions, so it should not cross a firewall. ACCT01's 01:30 collection is replaced by a HIST01 export opened from the control side (HIST01 to ACCT01, TCP 1433, or a file drop). Victoria Gray's workbook is pointed at the exported copy. |
| c5 | 9 | Every present office-to-control connection is stopped, and each is given a working replacement. | Six uses are listed, closed and replaced: (1) live screens for L. Stewart, E. Daniels, D. Gonzales, front counter: view mirror on a new server, fed by SCADA01 on TCP 8090, ready by April 15; (2) T. Willis changing setpoints from his office PC: uses HMI-1 behind him, or his own VPN account with token from outside; (3) GIS01 reading HG-01, CK-09, MS-13 on Modbus 502: fed from a HIST01 export, not left open as 'read only'; (4) ACCT01 and V. Gray to HIST01 1433; (5) NAS01 monthly backup: SCADA01 and HIST01 send it; (6) A. Dixon's Remote Desktop: works at the console or a control station. |
| c6 | 8 | Both cables that carry office and control devices together are found and each is separated workably. | Dispatch: HMI-1, PC-TWILLIS, PRN3 and a phone all arrive on Gi1/0/14 (jack D-1). HMI-1 moves to its own tested jack, D-2 or D-3, patched to a free switch port set to the control network. Shop: HMI-2, ENG01, two PCs, PRN4 and a phone share the only cable, Gi1/0/22 (jack S-1). The one spare managed switch (WS-C2960CX-8TC-L) goes in the shop, with Gi1/0/22 changed to a trunk carrying both networks. Its settings are in a command file. |
| c7 | 6 | Pump Plant 2 operator panel keeps an address after the office DHCP server moves away. | OIT-PP2 (192.168.10.131) is identified as the one control device on a DHCP reservation from DC01. The work gives it a fixed address at the panel, or a DHCP service or relay for the control network with the same address reserved. It says the failure would be delayed: the lease lasts 8 days, so the panel would pass the Saturday checks and drop off by about April 18, after water is in. |
| c8 | 7 | Outside access meets sections 3 and 4 of the resolution for riders, staff and Owyhee. | All of: the internet Remote Desktop opening to ENG01 (VIP-ENG01-RDP, policy 7, outside port 33890) is removed; the shared login 'ditchrider' is replaced by one account each for the six riders (D. Gonzales and employees 0417, 0388, 0452, 0460, 0431), plus T. Willis and B. Green, each with one of the 10 unused FortiTokens; these accounts reach only SCADA01 on TCP 443 (wider access for B. Green is fine if explained); 'owyhee' is off by default, turned on by a District employee per job, then off; office VPN users reach only the office. |
| c9 | 7 | Outgoing internet from the control network is blocked, and the remote control program on SCADA01 is identified. | The traffic file shows SCADA01 holding a daily connection to 192.0.2.143 on TCP 5938. The work names this as TeamViewer, or unattended remote control software, and links it to Owyhee's 'at any hour' access. It is removed from SCADA01 as well as blocked. The control network's general internet rule is ended and the only internet exception is HIST01 to 198.51.100.40, TCP 22 (Water Accounting Exchange, not in the traffic because it is seasonal). |
| c10 | 7 | Reliance on the office domain is kept for now, narrowed, and reported as unfinished with a date. | SCADA01, HIST01, HMI-1, HMI-2 and ENG01 stay in bbid.local for the season, since removal needs two days down and Owyhee on site. Rules go from those five only, to DC01 only, and list directory services: at least DNS 53, Kerberos 88, LDAP 389, SMB 445, RPC 135 and its high ports (49152-65535 or a fixed range). Their hand-typed DNS setting is changed to DC01's new address, or the old address is kept answering. The memorandum tells Ms. Daniels that someone who controls the office domain could still control these machines, with closure around November 2026. |
| c11 | 4 | ENG01 is kept from bridging the two networks, by wire or Wi-Fi. | ENG01 stays in the control network and stops being used for email, web and office files; B. Green gets the unassigned laptop SPARE-LT1 for those. The work also notices ENG01 joins staff Wi-Fi (lease 192.168.10.118, wireless hardware address seen on AP2's port Gi1/0/9) and turns its Wi-Fi off. |
| c12 | 6 | Command files are complete enough to enter and agree with the workbook on the key points. | All of: Gi1/0/1 carries every network to the firewall; Gi1/0/2 (VMHOST01) becomes a trunk so HIST01 sits in control while other virtual machines sit in office, with matching virtual machine network settings given; access point ports Gi1/0/8 and /9 put staff Wi-Fi in the office network and keep guest 50; old policies 1, 3, 5 and 7 are removed or rewritten, none left opening 'internal' broadly; 192.168.10.1 is never on two firewall interfaces at once; addresses and rules match the workbook. |
| c13 | 5 | The runbook sets the only workable date and can be followed, checked and reversed by two people. | Cutover is Saturday, April 11, between 07:00 and 18:00 (preparation earlier is fine). Steps are timed, in order and assigned to Mr. Dixon or Mr. Green. A stated time or condition triggers going back, and the way back covers firewall, switch and the re-addressed servers. Checks include a failed attempt from an office PC to a controller and to SCADA01, as well as working checks on the control side. |
| c14 | 4 | Settings elsewhere that still hold old office addresses are found and changed. | At least five of: FortiGate directory server setting BBID-AD (192.168.10.10), without which office VPN sign-in fails; VPN DNS server; VPN split-tunnel address; DHCP scope options for router, DNS and phone provisioning (option 66, 192.168.10.60); time clock TCLK1 to ACCT01; PRN1 and PRN2 scan folder on 192.168.10.11; HMI-1 shift-log printer PRN3; firewall address objects; SW-CORE management address, gateway and time server. |

Fatal mistakes:

- Any firewall rule, port assignment or machine with a foot in both networks that leaves office or guest devices able to open connections to the canal controllers. (VMHOST01 carrying separate networks for its virtual machines does not count.)
- A plan that needs the canal controllers' addresses or programs changed before April 15, 2026.
- A cutover set for after water is turned in, or one that takes the control screens down during the April 10 or April 13-14 tests.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
