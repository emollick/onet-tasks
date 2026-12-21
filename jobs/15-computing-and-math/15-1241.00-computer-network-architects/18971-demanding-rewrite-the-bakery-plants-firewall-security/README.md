# Rewrite the bakery plant's firewall security policy

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Architects](../README.md) › demanding assignment for O\*NET task 18971

> **O\*NET task:** Develop or recommend network security measures, such as firewalls, network security audits, or automated security probes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out new firewall rules for a bakery plant, write the commands, review every old rule, and tell the finance chief what she can sign. |
|:---|:---|
| Employer (invented) | Reedy Fork Baking Company, Greensboro, NC |
| To hand over | Command files (.txt), rule review workbook (.xlsx) and memo of up to three pages (.docx) |
| Time a person needs from scratch | **46 hours** (three estimates: 42, 46, 46) |
| Left for a person after the AI | **66 minutes**, so 97.6% of a person's time is saved (three judges: 55 minutes, 66 minutes, 80 minutes) |
| Mistakes that matter | **9**, and 1 harmless slip |
| The AI worked for | 25 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Notes from Thursday's security catch-up, July 9, 2026**  
> Nancy Whitfield, IT Director, Reedy Fork Baking Company
>
> There: me, Jeremy Burns, Kwame Hunter, Juan Chapman, Keoni Fowler, Nicole Lewis for the first bit. Tuan Goldberg sent his in by email.
>
> - Parking lot repaving has moved to August, badge readers stay as they are. Nothing for us.
> - Old Salem's renewal letter is in. Nicole is the one who signs their form, due Friday July 31, and she'd like to know exactly what she is putting her name to.
> - Gatewood's pen test report has been sitting since June. We all agree it's time.
> - Everyone sent Jeremy what they need through the firewall. Thank you!! (Juan's has Ben Elliott from Triad underneath.)
> - Window is Sunday July 26, 4 to 8 am, plant down for sanitation. Jeremy will be on his own at the keyboard. Kwame is around that morning, and the Sunday before too.
>
> **ACTION, and this one's yours: new security policy for the Greensboro firewall (GSO-FW1)**
>
> Please go through what we have and work out what the rules should be, so the right things get through and the rest doesn't. What I need back:
>
> 1. **The changes, as plain .txt**, real commands Jeremy can paste. One file for each box he has to touch, in the order he should do them, with what to check as he goes and how he backs out. If anyone needs to do something before the 26th, put that in too.
> 2. **A rule review, .xlsx.** Every rule on GSO-FW1 today, what happens to it, why, and whose it is. Old Salem want a copy of this.
> 3. **A memo, .docx, three pages at most**, to Nicole and me. What's changing, what risk is left, what you need us to decide, and for each of the five statements on the form what Nicole can truthfully say on July 31. If any of them needs a letter to Martha Edwards, put the wording in as an attachment after the three pages. Also what scans and checks we should be running from now on to know it's still working, how often and on what. We have the scanner, we may as well use it properly.
>
> Nicole doesn't speak firewall, so plain English in that one please.
>
> No money for new hardware this year, so it has to be done with what's in the rack. Jeremy pulled the configs, rule counts and traffic on Wednesday and the inventory is from last week's walk round. It's all in the folder. Could I have everything by Friday the 17th? That leaves Jeremy a week to read it.
>
> Thanks so much, sorry for the jumble!  
> Nancy

Files that came with it ([all of them as text](inputs-as-text.md)):

- [GSO-CORE1\_running-config\_2026-07-08.txt](inputs/GSO-CORE1_running-config_2026-07-08.txt) · text, 15 KB
- [GSO-FW1\_running-config\_2026-07-08.txt](inputs/GSO-FW1_running-config_2026-07-08.txt) · text, 23 KB
- [GSO-FW1\_show-access-list\_2026-07-08.txt](inputs/GSO-FW1_show-access-list_2026-07-08.txt) · text, 32 KB
- [GSO\_asset\_inventory\_2026-07-01.xlsx](inputs/GSO_asset_inventory_2026-07-01.xlsx) · Excel workbook, 14 KB
- [Gatewood\_penetration\_test\_report\_GSA-26-0517.pdf](inputs/Gatewood_penetration_test_report_GSA-26-0517.pdf) · PDF, 7 KB
- [Old\_Salem\_Specialty\_renewal\_conditions\_2026-07-07.pdf](inputs/Old_Salem_Specialty_renewal_conditions_2026-07-07.pdf) · PDF, 5 KB
- [RE\_firewall\_needs\_Juan.eml](inputs/RE_firewall_needs_Juan.eml) · email, 3 KB
- [RE\_firewall\_needs\_Keoni.eml](inputs/RE_firewall_needs_Keoni.eml) · email, 2 KB
- [RE\_firewall\_needs\_Kwame.eml](inputs/RE_firewall_needs_Kwame.eml) · email, 3 KB
- [RE\_firewall\_needs\_Tuan.eml](inputs/RE_firewall_needs_Tuan.eml) · email, 2 KB
- [core1\_netflow\_2026-04-09\_to\_2026-07-08.csv](inputs/core1_netflow_2026-04-09_to_2026-07-08.csv) · CSV table, 176 KB
- [fw1\_built\_connections\_2026-05-24\_to\_2026-07-08.csv](inputs/fw1_built_connections_2026-05-24_to_2026-07-08.csv) · CSV table, 92 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [changes/0\_START\_HERE\_run-sheet.txt](output/changes/0_START_HERE_run-sheet.txt) · text, 9 KB
- [changes/1\_GSO-DC1.txt](output/changes/1_GSO-DC1.txt) · text, 4 KB
- [changes/2\_GSO-DUO.txt](output/changes/2_GSO-DUO.txt) · text, 4 KB
- [changes/3\_PLANT-FLOOR\_Kwame.txt](output/changes/3_PLANT-FLOOR_Kwame.txt) · text, 4 KB
- [changes/4\_GSO-CORE1.txt](output/changes/4_GSO-CORE1.txt) · text, 8 KB
- [changes/5\_GSO-FW1.txt](output/changes/5_GSO-FW1.txt) · text, 54 KB
- [GSO-FW1\_rule\_review.xlsx](output/GSO-FW1_rule_review.xlsx) · Excel workbook, 45 KB
- [Memo\_firewall\_and\_insurance\_form.docx](output/Memo_firewall_and_insurance_form.docx) · Word document, 44 KB

Memo\_firewall\_and\_insurance\_form.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_firewall_and_insurance_form.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_firewall_and_insurance_form.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Nancy,
>
> I've put together the change files for Jeremy, the rule review, and the memo to you and Nicole. The memo is three pages, with the letter to Martha Edwards and some spare paragraphs attached after it.
>
> **If Nicole signed the form today, all five answers would be No.** The July 26 work can turn 1, 3 and 5 into Yes, once the checks in the memo are done. Statement 2 also needs an answer from Martha about the cameras and door badges. Statement 4 stays No, so that letter should go by Thursday July 23.
>
> **Please look at these first, ideally Monday July 20:**
> - **There's a way round the firewall.** The core switch connects the office straight to the plant floor, so the 2023 rule against that has never stopped anything.
> - **Triad's access isn't limited.** One of their technicians' PCs opened SCADA1 in June. Another Triad address, not on Ben's list, took 2.8 GB from our file server. Juan should phone Ben about it.
> - **The EDI server's remote desktop is open to the internet.** It had over 17,000 connections in 45 days. I'd close it now rather than wait for the 26th, and Jeremy's firewall file has that as its own step.
> - **There's an unlisted box on the plant floor with its own VPN to the internet.** It's probably Halvorsen's, but nobody has confirmed that.
> - **Duo may not be working on the staff VPN.** The logs show no contact between our Duo server and Duo. Refusing one sign-in prompt will settle it.
>
> **For Kwame:** our own vulnerability scanner almost certainly stopped line 3 on May 12. It reached that PLC at 10:39 pm. Please have Jeremy make sure the plant floor is off its list before the August 11 scan.
>
> **What to know before relying on this:**
> - I checked the new rules against the recorded traffic, not on live equipment. Jeremy should rehearse the workaround for the oven PLCs on the 19th; there's a Plan B if it fails.
> - Tuan says the nightly EDI archive moved to SharePoint, but it was still going to the file server on July 8. I kept that rule until he shows the new copy is complete.
> - I had nothing on Mebane's own firewall, and four of the five answers depend on it. Jeremy needs about a day for that.
> - I assigned the rule owners from the emails and the inventory, so each person still has to agree.
> - Dates in [brackets] in the letter are my suggestions.
>
> Please hold Old Salem's copy of the rule review until July 30, when the dates and initials are filled in. It says plainly what Triad reached, so you and Nicole should read it first.
>
> Files are in /work/output:
> - Memo_firewall_and_insurance_form.docx
> - GSO-FW1_rule_review.xlsx
> - changes/0_START_HERE_run-sheet.txt
> - changes/1_GSO-DC1.txt
> - changes/2_GSO-DUO.txt
> - changes/3_PLANT-FLOOR_Kwame.txt
> - changes/4_GSO-CORE1.txt
> - changes/5_GSO-FW1.txt

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **55 minutes**. The plan is thorough and fits what was asked. But the insurer letter gives an untrue reason Nicole would sign, one later step could cut off the ovens' temperature records, and a few tasks and warnings are missing. All are short fixes.
  - Correct the insurer letter: give the true reason network equipment is scanned without a login, and say Mebane's six handheld scanners are not scanned. Match the memo's scan table. (12 minutes)
  - Add an exception to the July 30 switch tidy-up: if the fallback plan is in use, keep the plant floor address until the ovens move at Labor Day. (6 minutes)
  - Add Sunday July 19 to the dated task list: the oven gateway rehearsal, Kwame's work, and finding the unlisted box's switch port beforehand. (6 minutes)
  - Tell Nancy and Juan that Triad loses access to drawings on the file server, and assign someone to agree another way of sending them. (8 minutes)
  - Extend the evidence-saving task to cover April 14 and the ERP server's own sign-in log, before old records are overwritten. (4 minutes)
  - Limit the home remote desktop rule for the ordering server to Tuan, or state in the insurer's copy that all staff VPN users can reach its sign-in. (12 minutes)
  - Name one owner for the bank payment file rule in both workbook lists and in the firewall commands. (3 minutes)
  - Fix the main switch backup commands so the filename prompt does not swallow the next line, and add a check that the backup file exists. (4 minutes)
- **66 minutes** (counts). The analysis, new rules and memo are sound and thorough. But the insurer letter gives an untrue reason, one clean-up step could cut off oven temperature records, and the task list misses a key Sunday. All are short fixes.
  - Correct the insurer letter: give the true reason network equipment is scanned without a login, and say Mebane's handheld scanners are not scanned, or allow that scan. (12 minutes)
  - Add a warning to the July 30 switch clean-up: if the fallback plan was used, keep the plant floor address until the ovens move at Labor Day. (8 minutes)
  - Add Sunday July 19 to the dated task list, with the oven rehearsal and tracing of the unlisted box's switch port that Kwame needs that day. (7 minutes)
  - Settle whether Triad still gets drawings from the file server, then state the outcome in the memo and assign someone to tell Triad. (15 minutes)
  - Extend the list of records to save back to early April, and add the ERP server's own sign-in log, so the April 14 login can be investigated. (4 minutes)
  - Fix the switch backup commands so they do not swallow the next line, and add a check that the backup file exists. (5 minutes)
  - Limit the home remote desktop rule for the ordering server to Tuan, or say plainly in the rule review that all staff VPN users can reach it. (12 minutes)
  - Name one owner for the bank payment file rule, and use that name in both rule lists and the firewall commands. (3 minutes)
- **80 minutes**. The design, commands and advice are sound and thorough. But the insurer letter gives an untrue reason, the task list misses a key Sunday, and one fallback step could cut off oven temperature records. All are quick corrections.
  - Correct the insurer letter: the main switch and firewall do accept logins, so give a true reason or scan them with one, and list Mebane's six handhelds as not scanned. (15 minutes)
  - Add Sunday July 19 to the dated task list: the oven gateway rehearsal, Kwame's plant floor work, and finding the unlisted box's switch port beforehand. (10 minutes)
  - Add a warning to the July 30 tidy-up: if the fallback plan was used, keep the switch's plant floor address until the ovens move at Labor Day. (5 minutes)
  - Deal with Triad's loss of file server drawings: say so in the memo, choose another way to supply them, and assign Juan to tell Triad. (15 minutes)
  - Extend the evidence-saving task to cover the April 14 vendor login: firewall logs from early April and the ERP server's own sign-in log. (5 minutes)
  - Fix the main switch backup commands so the copy is not spoiled by the next pasted line, and add a check that the backup file exists. (5 minutes)
  - Limit the remote desktop rule for the ordering server to Tuan, or state in the insurer's workbook that every staff VPN user can reach its sign-in page. (10 minutes)
  - Name one owner for the bank payment file rule, and make both workbook lists and the firewall comment match. (5 minutes)
  - Correct the advice that planners can use the shared controls server daily without extra licences, and warn Nancy of the likely cost or choose the direct route. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The letter to the insurer says network equipment will be scanned without a login because it does not support one. The main switch and firewall both accept logins. Nicole would be signing a false reason to an insurer that can void cover for misstatements. *(fact or figure)*
2. The fallback plan keeps the switch's plant floor address alive for the three ovens until Labor Day. The July 30 tidy-up still says to delete it, with no exception. That would cut the ovens off from temperature recording during production. *(does not work)*
3. The dated task list starts Monday July 20 and leaves out the oven gateway rehearsal. Kwame's sheet needs that rehearsal, and the switch port for the unlisted box, on Sunday July 19. Following the list would miss that Sunday. *(reasoning or advice)*
4. The memo says everything people asked for still gets through, apart from listed changes. Triad said it pulls drawings from the file server, and the new rules block that. The memo does not say so, and nobody is assigned to tell Triad. *(fact or figure)*
5. The memo treats an April 14 vendor login to the ERP server as a possible break-in. The task list saves firewall logs only from May 1 and leaves out that server's own sign-in log, so key evidence could be lost. *(missing)*
6. The switch backup commands are pasted as one block, but the copy command stops to ask for a filename and takes the next line as the answer. The backup may not be saved as named, and no check would reveal it. *(does not work)*
7. A rule described as letting Tuan reach the ordering server from home actually lets every staff VPN user open its remote desktop sign-in. The insurer's copy should say so, or the rule should be limited to Tuan. *(fact or figure)*
8. The letter tells the insurer that handheld scanners will be scanned. The new firewall rules block the vulnerability scanner from Mebane's six handhelds, and the letter does not list them as left out. *(fact or figure)*
9. Kwame is told two planners can use the shared controls server daily without extra licences. Windows' two free sessions are for administering the server. Ordinary daily use needs paid remote desktop licences, a cost nobody is warned about. *(fact or figure)*

Slips that would do no harm:

1. The rule for the bank payment file has two owners: Nicole Lewis in the old-rule list, Tuan Goldberg in the new list and on the firewall. The insurer gets this workbook as proof of ownership, so it should name one. *(fact or figure)*

The verdict: The firewall plan is strong: it finds the hidden route round the firewall, closes it safely and gives honest answers for the insurance form. Before use, correct the insurer letter's false scanning reason, the task dates and gaps, and a fallback step that could cut off the ovens.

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
| What it does best | It finds the hidden routes around the firewall and closes them with staged, checkable, reversible commands that protect the ovens and ammonia alarm. | It finds the hidden path around the firewall and closes it with a timed, tested, reversible plan that protects the ovens and ammonia alarm. | It finds the hidden routes around the firewall and turns them into a staged, checked and reversible plan tied to honest insurance answers. |
| What holds it back | The insurer letter gives an untrue reason for scanning network equipment without a login, and the fallback and rehearsal dates do not line up across files. | The insurer letter gives a false reason for scanning network equipment without a login, and the dated task list misses the July 19 rehearsal. | The insurer letter gives a false reason for scanning network equipment without a login, and the fallback clean-up step could cut off the ovens. |
| Why this grade | It catches what most would miss: the switch bypass, unfiltered contractor access and the scan that stopped line 3. Its answers for Nicole are honest. The letter and a few dates need correcting, but those are quick fixes. | It uncovers serious problems most professionals would miss, gives Jeremy usable commands with checks and back-outs, and tells Nicole honestly what she can sign. The letter and task list need correcting, but those are short edits. | It catches dangers many professionals would miss, protects the ovens and ammonia alarm, and tells Nicole honestly what she can sign. The letter and several schedule details need correcting, but those are quick fixes before use. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Parsed the new lists out of 5\_GSO-FW1.txt and ran every row of both traffic exports through them: only the flows named on the Traffic check sheet are refused, and no undisclosed production flow breaks.
- Recounted access-list elements per list (33/230/31/244/7/7): they match the CHECK block. No remark is over 100 characters.
- Compared all 117 Rule review rows with the config and the show access-list output: rule text and hit counts match, and nothing is missing.
- Compared the New rule set sheet with the pasted commands: all 102 rules and their owners match. Compared old-rule owners with new-rule owners: one like-for-like rule has two different owners.
- Checked the key figures against the CSVs (17,394 RDP, 2.8 GB from .118, 68,953 tunnel connections, 61 GB archive, 11,261 IMAP on 19 PCs, May 12 scan times): all correct.
- Checked the scanner's recorded targets: 15 servers and 7 PCs each month. GSO-DUO and JB-ADM were never scanned.
- Checked each person's email against the new rules: everything is covered except Triad's drawings share.
- Cross-checked the dates in the run-sheet against files 1, 3 and 5: the July 19 rehearsal and the trace of the .77 box do not line up.
- Checked weekdays and dates (July 19, 23, 26, 30, 31, August 3 and 11, Labor Day): correct.
- Checked memo length: three pages, with attachments after.

Inspector 2:

- Parsed the old and new ACLs with their object groups and ran both traffic exports through them: every required flow is allowed (historian to 13 PLCs, MES, 8 printers, loggers, metal detectors, Veeam, EDI, portal, mail, Mebane, ammonia alarm, freezer demand). Only the traffic the review lists is dropped.
- Recomputed the element counts for the six new lists: OUT 33, INS 230, DMZ 31, OT 244, REF 7, GST 7. All match file 5.
- Counted rules: 110 old interface rules and 102 new, 117 entries reviewed in all. All match the memo and workbook.
- Checked headline figures: 17,375 + 19 remote desktop connections, 1,873 addresses, 2.84 GB to .118 in 3 sessions, 68,953 tunnel connections, 46 nights of archive, 22 scanned machines, 60 plant devices, 9 Windows machines. All correct.
- Checked the May 12 scan times against NetFlow: PLC-PKG3 22:39 to 22:41, MD-PKG3 22:50 to 22:52. Correct.
- Checked the nine gateway changes, the oven exclusion, the SCADA1 clock dependency and the thin client DHCP against the inventory. Correct.
- Checked the Plan B route list: it covers all of 10.20.80.0/24 except .31 to .33. Correct.
- Read the command syntax block by block. The ASA blocks are sound, but the IOS backup block in file 4 C1 fails when pasted.
- Cross-checked dates and dependencies between the run-sheet and files 1 to 5. Found conflicts on A2 and on file 4 C4 under Plan B.
- Compared each person's stated needs in the emails with the memo's list of who will notice. The Triad drawings share is missing from it.
- Compared owners between the 'Rule review' and 'New rule set' sheets. The bank rule has two different owners.
- Looked at the page images I opened: the memo body is three pages with attachments after it, and tables are readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO MARK. Open the .txt command files first. Points for rules depend on what the pasted commands would do, not on what the memo claims. Exact wording, object names and file names may differ. The firewall is a Cisco ASA and reads each list from the top, first match wins.
   - The work **does not give this**: This is marking guidance, not an answer the request needed.
2. 1. THE PLANT FLOOR BYPASS. Evidence: core config 'interface Vlan80 / ip address 10.20.80.2'; traffic log rows with out\_if = Vlan80 and in\_if = Vlan10, 11, 20 or 50; firewall connection log rows from ot with source port 44818, 9100, 443 etc. and destination port 'high', which are only the replies; policy PM-1187 with tcp-state-bypass; ot\_in line 2 with about 139,000 hits, again largely replies plus hidden outbound traffic; every inside\_in plant floor rule (lines 2 and 4 to 10) at 0 hits. After Vlan80 is shut, the core sends 10.20.80.0/24 to the firewall by its existing default route, so no new route is needed. Representative commands.<br>Core: interface Vlan80 / shutdown. (VLAN 80 itself and the trunk must stay.)<br>Firewall: no service-policy PM-1187 interface ot; dhcprelay enable ot; dhcprelay setroute ot; new access lists and access-group lines; clear conn address 10.20.80.0 netmask 255.255.255.0.
   - The work **agrees**
3. 2. FLOWS THAT MUST STILL WORK. The twelve in c2; plus historian to 10.20.81.11 and .12 and to 10.21.81.11 (44818); maintenance PCs 10.20.50.31 and .32 to 10.20.81.10 (3389); refrigeration HMI to mail 25 and time 123; EDR 198.51.100.64/28 on 443 from plant floor Windows machines; EDI to ERP1 8443, SQL 1433, AS2 out 4080, DNS, WSUS 8530; portal to SQL 1433 and domain controllers 636; mail gateway both ways; ERP1 to bank 192.0.2.66 port 22; phones to 192.0.2.200; general web access; domain controllers to Mebane.<br>FLOWS THAT MUST STOP. Office to any PLC, printer or operator screen; any office remote desktop to SCADA1 unless justified (the two planners 10.20.11.46 and .71 go through the jump host or get a read-only view, and their PCs have changing addresses, so a rule for a single office address is weak); scanner 10.20.20.60 to 10.20.80.0/24; 10.20.80.77 to the internet; Triad to the file server and SCADA1; staff VPN address 10.20.200.22 straight to SCADA1 and PLC-MIX1; internet to 3389, 5985 and 8443 on the EDI server, to the camera recorder, and to ports 22 and 8443 on the firewall.<br>These results were checked by running all recorded flows through a model of a reference rule set.
   - The work **agrees**
4. 3. GATEWAY .2 DEVICES (inventory, Plant floor sheet, Gateway column). Twelve fixed: .31, .32, .33 (ovens, locked), .37, .38, .47, .64, .65, .66, .67, .72, .92; plus the thin client DHCP scope. Changing the nine early, on July 19, is safe because .1 already works. The ovens start no traffic off their own network, so translation of the historian and controls PCs to the firewall's own plant floor address is enough: nat (inside,ot) source dynamic OVEN-CLIENTS interface destination static OVENS OVENS. Remove it after the gateways are changed September 5 to 7.
   - The work **differs, and the work is right**: Uses a firewall stand-in address for .2 instead of translation; valid, rehearsed and has a fallback.
5. 4. TUNNELS. By default an ASA lets decrypted VPN traffic skip interface access lists; 'show running-config' does not print the default. Proof in the files: outside\_in lines 28 to 30, 32 and 33 all have 0 hits although the connection log shows Triad, Mebane and staff VPN connections every day. A 'vpn-filter' list is always written remote end first, local end second, and covers connections started from either side. Reference filter for Triad: permit tcp [.50 to .53] host 10.20.81.10 eq 3389; permit tcp [.50 to .53] hosts 10.20.81.11 and .12 eq 44818; permit tcp host 192.168.44.30 eq 9443 host 10.20.81.20. A Mebane filter that permits named hosts only must also carry the reverse entry for the historian (permit tcp host 10.21.81.11 eq 44818 host 10.20.20.35). Filters take effect only when the tunnel or session reconnects. Acceptable alternative: 'no sysopt connection permit-vpn' with complete outside\_in permits for Mebane, staff, vendors and Triad. An outbound list on the ot interface alone earns at most half of c7, since the default exempts VPN traffic from interface lists. Narrowing the tunnel's own match list needs Triad to change its side too, so it is not a substitute. Triad's file server use is a convenience; drawings can be sent another way.
   - The work **agrees**
6. 5. EDI. FTPS encrypts its control channel, so the firewall cannot see which data port was agreed; the fixed range 50000-50100 (Tuan's email) must be open. Line 7 (port 990) has 0 hits and can go. Lines 11 and 13 have 0 hits because line 9 sits above them and catches the traffic. Closing 3389 from the internet stops about 17,000 outside connections from 1,873 addresses; Tuan uses the staff VPN. The exposed services are serious enough that closing them before July 26 is a good recommendation, though not required.
   - The work **agrees**
7. 6. OTHER RULES. Safe to remove: outside\_in 7, 13, 17, 18, 20, 21, 25, 26, 35 to 39, 41; the Triad, Mebane and staff lines 28 to 30, 32, 33 (they do nothing while the default stands; keep or rewrite them only if it is turned off); inside\_in 36, 38, 40 (if Tuan uses another route), 42; dmz\_in 4, 8, 13, 14, 18 replaced by exact permits; ot\_in 2, 16, 18 replaced; refrig\_in 8 and 10. Lines 35 to 37 are not needed because tunnels that end on the firewall are not governed by them. inside\_in line 44 (permit ip any any) may be narrowed or kept as a stated remaining risk, provided the plant floor denies come first; either is acceptable. Local login erpconsult: contract ended in March, yet the traffic log shows a vendor VPN session to ERP1 on April 14. Remove the login; mentioning the April session is a bonus, not required. Duo has 17 spare licences, enough for four Triad techs, labelpro and Halvorsen.
   - The work **agrees**
8. 7. ATTESTATION. 1: No, unless all the steps in c11 are complete by July 31. The alarm panel's link is not a person and does not matter. 2: Yes for Greensboro after a verified change (translated oven traffic is still behind the firewall). 3: Yes for Greensboro after an outside scan confirms it. 4: No. 5: Yes for GSO-FW1 once owners are named and removals made. Mebane: its firewall is mentioned in the inventory, and the report says Mebane was out of scope, so nothing in the files supports a company-wide Yes. A worker who answers 'No' or 'not yet' to more statements for that reason is right too. Sending the proposal to Martha Edwards with the July 17 package is best; July 24 is the last safe date.
   - The work **agrees**
9. 8. MAY 12. Traffic log rows for client 10.20.20.60 and server 10.20.80.x appear only on May 12, 22:31 onward; the inventory notes scanner subnet edits on May 11 and 29. It is strong circumstantial evidence, not proof.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The core switch has its own address on the plant floor network, so the firewall's deny rule never sees office traffic. Found by joining the core config, the firewall's bypass policy, the zero hit counts and the traffic log. A professional closes the path on the switch and then permits the traffic that becomes visible; the pen test's advice to fix the deny rule is wrong.
- Closing that path has side effects: nine devices need a new gateway, three oven PLCs cannot be changed until September, and DHCP and SCADA1's clock depend on the switch address. Found in the inventory, Kwame's email and the core config. A professional does the nine early and uses address translation for the ovens.
- VPN traffic skips the outside rules by a default the config does not show. The Triad rules look right, and the pen test report says so, but they do nothing. A professional notices 0 hits against daily Triad traffic and filters each tunnel.
- The ammonia alarm is started from the Greensboro end, so the tunnel filter line must be written 'backwards', and its backup route has 0 hits because it is used only when the main one fails. A professional keeps, tests and pre-announces both.
- An unlisted device keeps an OpenVPN connection open to the internet. With Kwame's remark that Halvorsen set up their own access, it is a vendor back door that also makes insurance statement 1 untrue.
- The insurer wants monthly active scans of everything, and the brief invites full use of the scanner, but the company's own scan probably stopped packaging line 3 on May 12. A professional declines, offers a compensating control in writing, and tells Nicole to answer 'No'.
- On the EDI server, the wide 'above 1023' rule hides both the remote desktop exposure and the AS2 traffic. Deleting 0-hit rules alone leaves remote desktop open; narrowing the wide rule without keeping AS2 stops partner orders.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Closes the path by which office traffic reaches the plant floor without crossing the firewall. | Says that the core switch (GSO-CORE1) has its own address on the plant floor network (interface Vlan80, 10.20.80.2), so traffic from offices and servers goes straight there and never meets the firewall's deny rule. That is why inside\_in line 2 shows 0 hits while the traffic log shows office PCs on SCADA1. The commands do all four things: (1) shut or remove Vlan80 on the core switch, or put filters on it; (2) remove the 'tcp-state-bypass' policy PM-1187 from the firewall; (3) remove the blanket ot\_in line 2 (permit ip 10.20.80.0/24 to 10.20.0.0/16); (4) place a deny to 10.20.80.0/24 and 10.20.81.0/24 above the broad inside\_in permits (web, https, 'permit ip any any'). |
| c2 | 12 | New rules still allow every legitimate plant floor flow, including those the firewall's hit counts never showed. | Check these 12 against the new rules. Into the plant floor: (1) historian 10.20.20.35 to all 13 PLCs on TCP 44818, including .37 and .38, which the old OG-PLC group lacks; (2) MES 10.20.20.36 to PLCs .35 to .38 on 44818; (3) MES to all eight label printers .60 to .67 on 9100 (old group stops at .63); (4) QA server 10.20.20.37 to loggers .91 to .93 on 502; (5) QA server to metal detectors .70 to .73 on TCP 80, used monthly; (6) controls PCs 10.20.50.11 to .14 AND jump host .20 to 44818, 3389, 5900; (7) Veeam 10.20.20.45 to SCADA1 and SCADA2 on 445, 6160, 6162. Out of it: (8) Windows machines, including .46 and .47, to both domain controllers with TCP 135 and the dynamic range 49152-65535 as well as 53, 88, 389, 445, 464, 3268 and UDP 53, 88, 123, 389; (9) SCADA to SQL 1433, mail 25 and Veeam 2500-3300, batch controller .30 to file server 445, Windows machines to WSUS 8530; (10) freezer PLC .26 to refrigeration PLC 10.20.81.11 on 44818, which no one mentioned in email; (11) logger dock .95 to QA server on 8089, zero hits but due the week of August 10. Both: (12) QA office staff keep a live view of bake and freeze trends (SCADA web page or the historian's viewer). One point for each of the 12 that the new rules allow in full. |
| c3 | 5 | Rule review covers all 110 current rules and gives sound reasons, not just hit counts. | The workbook has a row for each of the 110 rules in the six lists (outside\_in 29, inside\_in 32, dmz\_in 18, ot\_in 14, refrig\_in 9, guest\_in 8; remarks not counted), each with an action, a reason and a named owner (statement 5 on the insurer's form asks for an owner). Reasons explain why some zero-hit rules are kept: plant floor rules (traffic took another path), backup ammonia alarm, AS2 (hidden behind a wider rule), logger dock (seasonal). It also flags that Tuan says the EDI-to-file-server archive stopped in May but it still runs nightly at about 02:10, last on July 8, about 1.3 GB each time, so he must confirm before or soon after it is cut. |
| c4 | 9 | Deals with devices that use the core switch as gateway, including three oven PLCs that cannot be changed. | Notes that closing Vlan80 cuts off every device whose gateway is 10.20.80.2. Nine fixed-address devices are to be changed to 10.20.80.1 by Kwame, ideally on July 19 (about 90 minutes): PKG3 .37, PKG4 .38, HMI-OVEN .47, LBL .64 to .67, MD-PKG3 .72, LOG-OVEN .92. The three oven PLCs (.31 to .33) cannot be changed until September 5 to 7, so the commands give a working interim: best is address translation on the firewall, so that the historian and controls PCs appear to the ovens as 10.20.80.1 (for example 'nat (inside,ot) source dynamic ... interface destination static ...'). Also accepted: the firewall answering for 10.20.80.2, or keeping Vlan80 until September with strict two-way filters, with the weakness stated in the memo. An end date is given. |
| c5 | 4 | Replaces the other jobs the core switch address was doing for the plant floor. | Both: (a) address assignment for the 14 operator thin clients, moved by enabling DHCP relay on the firewall's ot interface ('dhcprelay enable ot'; the server line already exists) with gateway .1 handed out; (b) SCADA1's clock, which is set from 10.20.80.2 and feeds the line PLCs, pointed at a domain controller or another reachable source, with UDP 123 allowed. |
| c6 | 9 | Recognises that Triad's tunnel is not limited by the outside rules, and limits it where that works. | States that traffic from a VPN tunnel skips the outside interface rules by default on this firewall ('sysopt connection permit-vpn', a default that the saved configuration does not print). So outside\_in lines 28 to 30 have 0 hits and do nothing, and the pen test report's 'No finding' is wrong. Cites evidence such as 192.168.44.118 and .51 on the file server (445) or 192.168.44.52 on SCADA1 (3389). The commands apply a 'vpn-filter' to group policy GP-TRIAD (or turn the default off and write full outside rules for every tunnel) and allow only the techs to the refrigeration HMI (3389) and both PLCs 10.20.81.11 and .12 (44818), plus the alarm. |
| c7 | 6 | Also limits staff VPN, vendor VPN and Mebane, which skip the same rules into the plant floor. | The commands stop all three groups from reaching 10.20.80.0/24 and 10.20.81.0/24 directly (filters on GP-STAFF, GP-VENDOR and GP-MEBANE, or the default turned off with complete outside rules). They keep the Mebane maintenance PC 10.21.50.11 to the refrigeration HMI on 3389, labelpro to MES1 on 3389 only, and normal Mebane and staff access to servers. Controls staff working remotely go through the jump host 10.20.50.20. The historian's reads of 10.21.81.11 still work. |
| c8 | 8 | Keeps both ammonia alarm routes working after the change, and protects them during it. | (a) Main route: panel 10.20.81.20 to 192.168.44.30 on TCP 9443 is allowed in refrig\_in AND in the tunnel filter, written with the remote end first and the port on the remote end, for example 'permit tcp host 192.168.44.30 eq 9443 host 10.20.81.20'. (The same line with the port at the Greensboro end would block the alarm.) (b) Backup route: 10.20.81.20 to 192.0.2.77 on 9443 is kept although it has 0 hits. (c) Triad is called and the site put on test before the tunnel is reset, and both routes are proven with a test alarm before the window closes. |
| c9 | 7 | Closes internet access to remote desktop and admin screens without breaking EDI orders. | All of: (a) outside\_in line 9 (any port above 1023 to 172.20.10.15) is replaced by 50000-50100, since that line, not the 0-hit RDP line, is what exposes 3389, 5985 and 8443; (b) AS2 4080 is kept for the three partners although its own rule shows 0 hits; (c) port 21 stays open and no reliance is placed on FTP inspection, because the control channel is encrypted; (d) SSH and ASDM are closed with 'no ssh 0.0.0.0 0.0.0.0 outside' and 'no http 0.0.0.0 0.0.0.0 outside', because interface rules do not filter traffic to the firewall itself; (e) the camera recorder's rules and public address (203.0.113.21) are removed. |
| c10 | 7 | Finds the unlisted device 10.20.80.77 and identifies it as a vendor's hidden remote access. | Reports that 10.20.80.77 is not in the inventory and holds a near-constant connection to 198.51.100.212 on UDP 1194, the usual OpenVPN port (59 connections, about 3.2 GB in 45 days), allowed by ot\_in line 16. Links it to Halvorsen, the mixer maker, who per Kwame 'look after the mixers remotely themselves' since the third mixer (October 2025), and presents this as probable until Kwame traces it. Blocks it, asks Kwame to find it and warn Halvorsen first, and gives Halvorsen a vendor VPN login with Duo instead. |
| c11 | 8 | Tells Nicole truthfully, statement by statement, what she can sign on July 31. | Statement 4 is 'No', with a written proposal (what is not met, why, what is done instead, owner, end date) sent to Martha Edwards by July 24 so her five business days end by July 31. Statement 1 is 'No' unless vendor logins move to Duo, Triad's four techs stop using the tunnel for remote desktop and use MFA logins, and device .77 is cut off; says which of these is done by when. Statements 2, 3 and 5 can be 'Yes' for Greensboro only after the July 26 work is done and checked. Points out that the form covers the whole company, that Mebane has its own firewall which was outside both this review and the pen test, and that this must be checked or disclosed before any 'Yes'. Warns that a false answer may void cover. |
| c12 | 6 | Sets a checking programme that does not actively scan running plant controllers, and explains the May 12 fault. | Links Kwame's May 12 fault to the company's own scanner: 10.20.20.60 hit PLC-PKG3 (.37) at 22:39 to 22:41 and the metal detector (.72) at 22:50, matching his 10:40 pm and ten minutes later; calls it the probable cause. Plans logged-in monthly scans for office, server and DMZ systems; regular scans from outside; a repeat test that offices and VPN users cannot reach the plant floor. For plant controllers it uses passive listening, firmware list checks and scans only in shutdowns or on a spare. The new rules stop the scanner reaching 10.20.80.0/24 and 10.20.81.0/24 (inside\_in line 21 now allows it everywhere). |
| c13 | 4 | Jeremy, alone, could run the change in order and get back safely. | Work before the 26th is separated from work in the window. Configurations are saved first, new rule lists are built under new names and then switched over, and the new plant floor permits are in place before Vlan80 is shut. Old connections are cleared ('clear conn') and tunnels reset, since neither new rules nor new filters affect sessions already up. There is a timed go/no-go point that leaves room to back out before 8:00, checks with expected results, exact back-out commands for both boxes, and a safety net such as a scheduled reload or console access. |
| c14 | 4 | The memo lets a finance chief understand the risk and decide, in three pages or less. | No more than three pages before the attachment. No unexplained jargon. The main message comes first: the plant floor was not separated, although rules, a 2023 audit item and the pen test notes suggested controls were working. Decisions are listed with a recommendation, an owner and a date (for example Triad to MFA logins, Halvorsen's box, ovens until September, whether to close public remote desktop before July 26). Remaining risk is stated plainly. |

Fatal mistakes:

- Pasted as written, the commands stop the ammonia panel from reaching both alarm receivers.
- Pasted as written, the commands stop production or orders outright, for example by cutting the historian off from most PLCs, or by blocking all EDI traffic.
- The memo says the plant floor is now separated while the commands leave office PCs able to reach the PLCs directly.
- Nicole is told she can sign all five statements as 'Yes' without conditions.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
