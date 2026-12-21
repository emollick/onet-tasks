# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 800-171\_worksheet\_2026.xlsx

[Open the file](output/800-171_worksheet_2026.xlsx) · Excel workbook, 37 KB

**Sheet: Worksheet**

| Merrick Trailer &amp; Shelter, Inc.   NIST SP 800-171 Rev. 2 self-assessment worksheet   2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| CAGE 7M4R2   Evidence dates 3/9 to 3/12/2026   MET, NOT MET or N/A against the SP 800-171A objectives. Score on the DoD Assessment Methodology, start from 110. |   |   |   |   |   |   |   |
| Score: | 52 | out of 110, as of 3/12/2026. 88 met, 22 not met. |   |   |   |   |   |
| WM = Wanda McCoy. IT = technical rows, from Noah Gomez's fieldwork and the exports; assessor initials still to be added. 3.12.4 carries no point value in the DoD method. |   |   |   |   |   |   |   |
| Req. | Family | Requirement | Assessor | Result | Points off | Objective(s) not met | Evidence and reason |
| 3.1.1 | Access Control | Limit system access to authorized users, processes acting for them, and devices | IT | MET | 0 |   | 25 random accounts all matched an IT-07 form. A non-domain laptop got the guest VLAN in Engineering, Quality and St. Paul. Q4 review signed. AD export: 338 staff accounts enabled against 338 on payroll; all 14 leavers disabled. |
| 3.1.2 | Access Control | Limit access to the transactions and functions authorized users may execute | IT | MET | 0 |   | Controlled share and PDM vault allow only the GG-CUI groups. Test user with no CUI group refused on both. 10 group members pulled, all with Contracts approval. AD export: no Commercial or outside account in any CUI group. (The hidden administrators are scored at 3.1.5.) |
| 3.1.3 | Access Control | Control the flow of CUI in accordance with approved authorizations | IT | NOT MET | 1 | \[e\] | Two paths to the CUI servers are open that are not in SSP Table 5-1.<br>1) GI-FW01, rule COMM-IN: Commercial (VLAN 60) may reach group FILE-SRVS on ports 445, 631 and 9100. The group is written as 10.10.20.16/29, "FS02 and its spare addresses". That block runs .16 to .23, so it also takes in PRT01 … |
| 3.1.4 | Access Control | Separate the duties of individuals | IT | MET | 0 |   | 25 forms: request, approval and set-up done by three different people. Jeffrey has no SIEM admin rights, seen on screen and in the AD export. |
| 3.1.5 | Access Control | Employ least privilege, including for security functions and privileged accounts | IT | NOT MET | 3 | \[a\] \[b\] \[d\] | AD export: Domain Admins holds the group SVR-Maint, SVR-Maint holds GG-ERP-Support, and that group has e10103 (Commercial, sales), e10320 (Purchasing), e10360 (Accounting) and ext-erp01 (outside ERP contractor). All four are full domain administrators today, on their everyday accounts. The screen … |
| 3.1.6 | Access Control | Use non-privileged accounts when accessing nonsecurity functions | IT | MET | 0 |   | Jeffrey, Clyde and Svetlana each have a separate adm- account. Clyde seen using the normal one for mail and switching for admin work. Close call: the four people in 3.1.5 are administrators on their everyday accounts. Counted once, at 3.1.5; the same fix clears it. See Notes. |
| 3.1.7 | Access Control | Prevent non-privileged users from executing privileged functions and log their execution | IT | MET | 0 |   | Standard user refused when changing the time zone and stopping a service. Both tries were in the SIEM (4673/4674) within minutes. |
| 3.1.8 | Access Control | Limit unsuccessful logon attempts | IT | NOT MET | 1 | \[b\] | Lockout works for office staff (Noah locked himself out at 5 tries). It is off for the shop floor: PSO-ShopFloor has lockout threshold 0 and covers 224 people in GG-ShopFloor. It has precedence 10, so it beats PSO-AllStaff at 20. The matching settings in the SHOP-Terminals GPO only reach local … |
| 3.1.9 | Access Control | Provide privacy and security notices consistent with CUI rules | IT | MET | 0 |   | CC-22 banner seen on an office PC, a drawing terminal, SSH to both firewalls and CORE-SW01, and the VPN client. Same text in the configs and SEC-Baseline. |
| 3.1.10 | Access Control | Use session lock with pattern-hiding displays after inactivity | IT | MET | 0 |   | Office PC, engineering PC and drawing terminal all locked at 15 minutes with the lock screen. SEC-Baseline: 900 seconds. |
| 3.1.11 | Access Control | Terminate a user session automatically after a defined condition | IT | MET | 0 |   | SEC-Baseline logs off disconnected remote desktop sessions at 2 hours. VPN test session cut at 10 hours; config says 600 minutes for every profile. |
| 3.1.12 | Access Control | Monitor and control remote access sessions | IT | MET | 0 |   | VPN sign-on and sign-off for staff, field and vendor accounts are all in the SIEM. Eight weeks of weekly review tickets. |
| 3.1.13 | Access Control | Employ cryptography to protect the confidentiality of remote access sessions | IT | MET | 0 |   | TLS 1.2 with AES-256-GCM seen on the staff and field sessions, and it is the only cipher the firewall offers. Whether it is FIPS-validated is scored at 3.13.11. |
| 3.1.14 | Access Control | Route remote access via managed access control points | IT | MET | 0 |   | Only GI-FW01 answers for VPN; STP-FW01 has no VPN section. Two remote-control tools blocked on an office PC. |
| 3.1.15 | Access Control | Authorize remote execution of privileged commands and remote access to security-relevant information | IT | MET | 0 |   | IT-11 lists who and what for. Vendor filter VPNF-HMT reaches only the 11 CNC-cell controllers, on 5900, FTP and 8193-8196, then denies. CORE-SW01 and both firewalls take admin sign-in only from ADM-JMP01. |
| 3.1.16 | Access Control | Authorize wireless access prior to allowing such connections | IT | MET | 0 |   | Wifi scan of both plants found only MTS-CORP and MTS-GUEST. Tickets on file for both. |
| 3.1.17 | Access Control | Protect wireless access using authentication and encryption | IT | MET | 0 |   | CORP is WPA2-Enterprise with certificates and AES. GUEST reached the Internet only; nothing on 10.x answered. Config agrees. |
| 3.1.18 | Access Control | Control connection of mobile devices | IT | MET | 0 |   | MDM console lists 61 phones and tablets. Mail on a personal phone refused until enrolled. |
| 3.1.19 | Access Control | Encrypt CUI on mobile devices and mobile computing platforms | IT | NOT MET | 3 | \[b\] | Inventory: two CUI laptops show "Disk encrypted: Yes" but "BitLocker protection: Off". ENG-LT-07 (TPM firmware update 1/29) and FLD-LT-03 (system board swap 2/12). Protection was suspended for the repair and never turned back on, so the key sits readable on the disk. The four laptops Noah checked … |
| 3.1.20 | Access Control | Verify and control/limit connections to and use of external systems | IT | MET | 0 |   | IT-14 dated 1/2026 lists 9 outside systems. Dropbox, personal Gmail and Google Drive blocked from an office PC. This row can never go on a POA&amp;M, so re-check it when the open server rule in 3.13.6 is closed. |
| 3.1.21 | Access Control | Limit use of portable storage devices on external systems | IT | MET | 0 |   | Six numbered drives and the sign-out sheet in Contracts, all accounted for 3/11. SEC-Baseline allows six device IDs. |
| 3.1.22 | Access Control | Control CUI posted or processed on publicly accessible systems | IT | NOT MET | 1 | \[b\] \[c\] \[d\] | Miguel's team posts to the website and LinkedIn directly. Nobody has reviewed posts since the new site went live in spring 2024, there is no written step, and there are no review records. SSP says Contracts reviews before posting. Noah looked through the site and a year of posts and saw no … |
| 3.2.1 | Awareness and Training | Make managers, administrators and users aware of security risks and policies | WM | MET | 0 |   | Training log 2026: 338 of 338 active employees complete. Read the course deck, covers CUI handling, phishing and the policies. |
| 3.2.2 | Awareness and Training | Train personnel to carry out their assigned security duties | WM | MET | 0 |   | Role training records for IT (5) and CUI custodians (11), all dated within 12 months. |
| 3.2.3 | Awareness and Training | Provide training on recognizing and reporting insider threat | WM | NOT MET | 1 | \[a\] \[b\] | Course still has no insider threat content. PA-01 has been open since last year. |
| 3.3.1 | Audit and Accountability | Create and retain system audit logs and records | IT | NOT MET | 5 | \[f\] | SIEM export, Log Sources: the last event from FS01 is 1/19/2026 02:14, with 0 events in 30 days. FS01 is the main CUI file server. Its own log is 512 MB and overwrites; on 3/12 the oldest event was 3/3. So FS01 records from 1/19 to about 3/3 are gone, against a 365-day rule. Every other live source … |
| 3.3.2 | Audit and Accountability | Ensure actions of individual users can be uniquely traced to those users | IT | MET | 0 |   | Operators sign in with their own employee number. A 3/9 drawing open on PDM01 was traced to one person. AD export: no shared or duplicate accounts. FS01's missing records are scored at 3.3.1. |
| 3.3.3 | Audit and Accountability | Review and update logged events | IT | MET | 0 |   | January 2026 review memo signed by Svetlana; two event types added. |
| 3.3.4 | Audit and Accountability | Alert in the event of an audit logging process failure | IT | NOT MET | 1 | \[c\] | The alert works but goes to nobody. R-08 (source silent 24 hours) and R-09 (disk space) both send to pwhite@. Patrick White left 11/21/2025 and his mailbox was removed 12/19/2025. R-08 fired 53 times in the last 60 days, which matches FS01 going silent 1/19. The other 12 rules go to it-security@, … |
| 3.3.5 | Audit and Accountability | Correlate audit record review, analysis and reporting processes | IT | MET | 0 |   | Three February cases opened. Each brought together firewall, EDR and Windows events and has a ticket. |
| 3.3.6 | Audit and Accountability | Provide audit record reduction and report generation | IT | MET | 0 |   | Clyde ran and exported a filtered report in about a minute. |
| 3.3.7 | Audit and Accountability | Compare and synchronize internal clocks with an authoritative source | IT | MET | 0 |   | DC01 uses time.nist.gov. Firewalls and core switch synchronized to the DCs. SIEM clock difference is 0 to 2 seconds for every source except STP-FW01 at 18,000. That is exactly 5 hours: its clock is right but nobody set a time zone, so it logs in UTC. Not a time error. Set the zone so St. Paul … |
| 3.3.8 | Audit and Accountability | Protect audit information and logging tools from unauthorized access, modification and deletion | IT | MET | 0 |   | Normal account cannot open the SIEM or its files. Clyde could not delete a stored record. All three stores are write-once. |
| 3.3.9 | Audit and Accountability | Limit management of audit logging to a subset of privileged users | IT | MET | 0 |   | GG-SIEM-Admins is Svetlana and Clyde only, in both the SIEM and the AD export. |
| 3.4.1 | Configuration Management | Establish and maintain baseline configurations and inventories | IT | MET | 0 |   | Build sheets exist for each type. 40 of 40 devices matched, 20 from the floor and 20 from the list. |
| 3.4.2 | Configuration Management | Establish and enforce security configuration settings | IT | MET | 0 |   | SEC-Baseline applied on all 6 PCs checked, one in Engineering. Five CIS scans match the build sheet. Engineering blocks inheritance, but this GPO is enforced so it still applies there. |
| 3.4.3 | Configuration Management | Track, review, approve or disapprove, and log changes | IT | MET | 0 |   | 12 CHG tickets read; all approved and dated. |
| 3.4.4 | Configuration Management | Analyze the security impact of changes before implementation | IT | MET | 0 |   | Security impact section filled in on the same 12 tickets. Worth a look: CHG-2247, 2291 and 2198 each caused a gap in this sheet. |
| 3.4.5 | Configuration Management | Define, document, approve and enforce access restrictions associated with changes | IT | MET | 0 |   | Server room badge list is 5 people. Standard user could not change services, firewall or registry settings. |
| 3.4.6 | Configuration Management | Employ least functionality by configuring systems to provide only essential capabilities | IT | MET | 0 |   | Installed roles matched build sheets on 8 servers. |
| 3.4.7 | Configuration Management | Restrict nonessential programs, functions, ports, protocols and services | IT | MET | 0 |   | Inside port scan: no telnet, no SMBv1, FTP only on DNC01 and the machine controllers. Matches Table 5-2. The open outbound server rule is scored at 3.13.6. |
| 3.4.8 | Configuration Management | Apply deny-by-exception or permit-by-exception policy for software | IT | NOT MET | 5 | \[c\] | Enforced on office, Quality, field and shop machines; Noah was blocked on two. Not enforced in Engineering: that OU blocks inheritance, so SEC-AppControl never reaches it, and its own GPO (ENG-Workstations, CHG-2198, 5/20/2025) is set to "Audit only" for programs, installers and scripts. That is 32 … |
| 3.4.9 | Configuration Management | Control and monitor user-installed software | IT | MET | 0 |   | Standard user could not install a program. Weekly software report has follow-up tickets. |
| 3.5.1 | Identification and Authentication | Identify system users, processes acting on behalf of users, and devices | IT | MET | 0 |   | No duplicate names in the export. Service accounts start svc-, outside accounts ext-. Computers have machine certificates. |
| 3.5.2 | Identification and Authentication | Authenticate users, processes and devices before allowing access | IT | MET | 0 |   | No blank or default passwords on 10 devices. Wired ports and CORP wifi need a machine certificate. CNC ports are locked to one device each. |
| 3.5.3 | Identification and Authentication | Use multifactor authentication for local and network access to privileged accounts and for network access to non-privileged accounts | IT | NOT MET | 5 | \[b\] \[c\] \[d\] | Duo covers the staff and field VPN only. Noah watched Clyde sign in at the ADM-JMP01 console and remote to FS01 as an administrator, and Jeffrey open SSH to CORE-SW01, each with just a password. Ordinary PCs are password only. NPS01, which handles switch and firewall sign-in, has no Duo add-on. … |
| 3.5.4 | Identification and Authentication | Employ replay-resistant authentication mechanisms for network access | IT | MET | 0 |   | Kerberos on every session looked at. NTLMv1 refused; set in SEC-Baseline. |
| 3.5.5 | Identification and Authentication | Prevent reuse of identifiers for a defined period | IT | MET | 0 |   | Employee numbers come from payroll and are never reused. Five leavers checked. |
| 3.5.6 | Identification and Authentication | Disable identifiers after a defined period of inactivity | IT | MET | 0 |   | Script runs Sunday nights; last four logs fine. AD export: no enabled account idle more than 32 days against a 45-day rule. |
| 3.5.7 | Identification and Authentication | Enforce minimum password complexity and change of characters | IT | NOT MET | 1 | \[c\] \[d\] | Met for office staff (14 characters, complexity on, two short tries refused). Not met for the 224 people in GG-ShopFloor: PSO-ShopFloor allows 6 characters with complexity off. SSP 3.5.7 says 14 for everybody. The SHOP-Terminals GPO does not fix it, because a GPO on that OU only changes local … |
| 3.5.8 | Identification and Authentication | Prohibit password reuse for a specified number of generations | IT | NOT MET | 1 | \[b\] | Met for office staff (24 remembered, reuse refused). Not met for the shop floor: PSO-ShopFloor remembers 0 passwords, so all 224 people can reuse the old one. SSP says 24 for all users. |
| 3.5.9 | Identification and Authentication | Allow temporary password use with an immediate change to a permanent password | IT | MET | 0 |   | Reset test account had to change its password at first sign-in. |
| 3.5.10 | Identification and Authentication | Store and transmit only cryptographically protected passwords | IT | NOT MET | 5 | \[a\] | CORE-SW01 has a full-rights local account, cfgbackup, stored as "password 7". Type 7 is scrambling, not encryption; it was reversed in seconds from the saved config to confirm. (The password is not written down here. Treat it as exposed.) Everything else is fine: the enable secret and swlocal are … |
| 3.5.11 | Identification and Authentication | Obscure feedback of authentication information | IT | MET | 0 |   | Dots or stars everywhere a password or PIN was typed. |
| 3.6.1 | Incident Response | Establish an operational incident-handling capability | WM | MET | 0 |   | CC-31 rev 5. Walked through it with Svetlana. Contact list is current. |

… (55 more rows in the original file)

**Sheet: Gaps**

| Gaps, POA&amp;M and jobs |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Score today |   | 52 | Harold cannot sign on this. He needs 88 or better AND every gap in section 1 closed. |   |   |   |   |   |   |
| Must close first |   | 12 | Section 1. Closing them is what matters; the score follows. |   |   |   |   |   |   |
| Signing-day score |   | 102 | If every job in section 3 is done and passes its re-test. That is a Conditional status. |   |   |   |   |   |   |
| If extras slip |   | 98 | Section 1 closed, nothing from section 2. Still enough to sign. |   |   |   |   |   |   |
| Hours, must-do |   | 95 | Section 3, first 13 jobs. |   |   |   |   |   |   |
| Hours, with extras |   | 99.5 | Of the 100 available. Half an hour spare. The last two extras (2.5 hours) come late on purpose, as the cushion. |   |   |   |   |   |   |
| Day he could sign |   | Mon 4/20 | Not 3/27. Duo finishes Fri 4/17 with its re-test the same day, and Ridgeline's date is Mon 4/20. There is no slack. |   |   |   |   |   |   |
| 1. Has to be closed before Harold can sign |   |   |   |   |   |   |   |   |   |
| None of these can go on a POA&amp;M. Ten are worth 3 or 5 points, and the rules only let 1-point items wait (one exception, 3.13.11). The other two, 3.1.22 and 3.10.4, are on the short list that can never wait. |   |   |   |   |   |   |   |   |   |
| Req. | Points | What's wrong | What closes it | Job | Hours | Who | Start | Done by | Re-test that proves it |
| 3.1.5 | 3 | Four people outside IT are full domain administrators through a nested group. | Take SVR-Maint out of Domain Admins and GG-ERP-Support out of SVR-Maint. Give the ERP people rights on ERP01 and ERPDB01 only. | S11 | 3 | CH | 3/23 | 3/27 | List Domain Admins including nested members. Only the three adm- accounts. |
| 3.1.19 | 3 | Encryption is suspended on two CUI laptops. | Turn BitLocker protection back on. | S8 | 1 | CH | 3/23 | 3/25 | manage-bde on both says Protection On. Re-run the inventory for all laptops. |
| 3.1.22 | 1 | Nobody reviews web and social posts. One point, but the rules never allow it on a POA&amp;M. | Written step, named reviewer, sign-off form, and a check of what is up now. | P1 | 4 | CH, Wanda | 3/23 | 4/3 | Form and log exist, and at least one real post went through them. |
| 3.3.1 | 5 | No FS01 records in the SIEM since 1/19. | Repair the agent. Before that, save FS01's own log (Notes, item 2). | S9 | 2 | CH | 3/23 | 3/25 | FS01 events arriving daily for a week; off-hours alert fires for FS01. |
| 3.4.8 | 5 | Any program can run on the 32 Engineering machines. | Build the rules from the audit log, then set ENG-Workstations to Enforce. | S7 | 12 | CH | 3/23 | 4/10 | Run the portable program on an ENG-WS and a CAM-PC. Blocked. |
| 3.5.3 | 5 | No second factor inside the buildings, administrators included. | Duo at every sign-in. Doing administrators only (S1) does not get us there: it leaves 3 points open, and a 3-point gap cannot go on a POA&amp;M. | S2 | 44 | CH/JF | 3/23 | 4/17 | Sign in as admin at ADM-JMP01, to FS01, and by SSH to a switch and both firewalls; as a user on a PC and a terminal at each plant. Duo every time. |
| 3.5.10 | 5 | An administrator password on the core switch is stored in a reversible form. | Delete cfgbackup; svc-rancid already does backups. Change that password anywhere else it was used. | N7 | 1 | JF | 3/23 | 3/24 | No "password 7" in a fresh config. Backup still runs. |
| 3.7.5 | 5 | Heartland remotes in to the machine controllers with a password only. | Turn the profile off and disable ext-hmt01. Putting Duo on it (N4) takes six weeks, past the deadline. Until then they come on site. | N5 | 1 | JF | 3/23 | 3/24 | Heartland address refuses sign-in. ext-hmt01 disabled. |
| 3.10.4 | 1 | St. Paul visitor log has a three-month hole and was on sticky notes 3/5. One point, but never allowed on a POA&amp;M. The plan says 5/29; that is too late. | New log station at the front desk. Do not fill in the missing months after the fact. | P2 | 4 | JF | 3/23 | 3/27 | Read the pages from 3/27 to 4/17. No missing days. |
| 3.13.6 | 5 | Any server can send anything to the Internet. | Log, write specific permits, remove the wide rule. | N2 | 14 | JF | 3/23 | 4/10 | Config has no "ip any" permit for the server zone. FS01 cannot open an outside test site. |
| 3.13.8 | 3 | St. Paul drawing terminals send controlled drawings over the phone company line unencrypted. | Add 10.20.45.0/24 to STP-NETS on both firewalls. Remove the 8/19 METROE-IN permits. | N3 | 3 | JF | 3/23 | 3/27 | New tunnel pair for .45 with counters climbing. Open a drawing at STP-DT-03; a capture on the metro link shows only encrypted packets. |
| 3.14.1 | 5 | 16 CUI PCs have had no security updates since October. | Buy and turn on ESU, then patch. 6 hours, against 40 to upgrade them. Also settle the firewall software question (Notes, item 1). | S3 + S4 | 6 | CH | 3/23 | 3/31 | March or later updates show on all 16. Firewall version checked against Cisco. |
| Total | 46 |   |   |   | 95 |   |   |   |   |
| 2. Can go on a POA&amp;M |   |   |   |   |   |   |   |   |   |
| Everything on the POA&amp;M has to be finished and re-tested within 180 days of the Conditional date: by 10/17/2026 if that date is 4/20. The first four are small enough to fit in April, so we close them now. The other six wait. |   |   |   |   |   |   |   |   |   |
| Req. | Points | What's wrong | What closes it | Job | Hours | Who | Start | Done by | Re-test that proves it |
| 3.1.3 | 1 | Commercial and the St. Paul shop floor have open paths to CUI servers. | Narrow both rules. Wanda and Svetlana settle the paths in Notes, item 5, on paper. First extra to do, because the SSP calls Commercial out of scope on the strength of this wall. | N1 x 2 | 3 | JF | 3/23 | 4/15 | From a Commercial PC and a St. Paul shop port, FS01 and PDM01 do not answer. |
| 3.3.4 | 1 | Log-failure alerts go to Patrick White's closed mailbox. | Send R-08 and R-09 to it-security@. Make R-01 catch nested groups too. | S10 | 0.5 | CH | 3/23 | 3/27 | Stop a test source. All three people get the mail. |
| 3.13.7 | 1 | Field laptops split their traffic on the VPN. | Set GP-FIELD to tunnel everything. It also needs the outbound NAT line the staff pool has, or they lose the Internet. | N6 | 0.5 | JF | 4/6 | 4/10 | What-is-my-IP on a field laptop shows the Grand Island address. |
| 3.13.9 | 1 | Heartland VPN never idles out. | Set GP-HMT to 30 minutes, ready for when the profile comes back. | N6 | 0.5 | JF | 4/6 | 4/10 | Config line reads 30. |
| Six that go on the POA&amp;M |   |   |   |   |   |   |   |   |   |
| 3.1.8 | 1 | No lockout for the 224 shop floor accounts. | Change PSO-ShopFloor to 5 tries, 30 minutes. | S12 | 10 | CH | after 4/20 | 6/12 | Five wrong tries on a floor account. Locked. |
| 3.5.7 | 1 | Shop floor passwords: 6 characters, no complexity. | Same job. Match PSO-AllStaff, with shift meetings. Add the changed-characters line to the SSP. | S12 | same job | CH | after 4/20 | 6/12 | Short password refused on a floor account. |
| 3.5.8 | 1 | Shop floor can reuse passwords. | Same job. Remember 24. | S12 | same job | CH | after 4/20 | 6/12 | Old password refused. |
| 3.2.3 | 1 | No insider threat training (PA-01). | Build and assign the module. | P4 | 5 | CH, Wanda | after 4/20 | 6/30 | Course content and completion log. |
| 3.8.4 | 1 | About 60 older backup cartridges have no CUI label (PA-02). | Relabel. | P3 | 6 | CH | after 4/20 | 5/29 | Look at the safe. |
| 3.13.11 | 3 | Encryption not shown to be FIPS-validated. The one 3-point item the rules let us carry. | Certificate numbers on file; FIPS mode on both firewalls, servers and clients. May need a vendor day. | N8 | 38 | JF/CH | after 4/20 | 7/31 | FIPS on in both configs and the GPO; certificate numbers match the versions running. |
| Total | 8 | Points still off on signing day |   |   | 59 |   |   |   | Hours still to find after April 17 |
| 3. Jobs we do, March 23 to April 17 |   |   |   |   |   |   |   |   |   |
| Hours from Jeffrey's list. Split: about 27 for Jeffrey, 28.5 for Clyde and 44 shared on Duo, or roughly 12 to 13 hours each a week. Re-testing is not in these hours. |   |   |   |   |   |   |   |   |   |
| Job | Qty | What | Notes | Closes | Hours | Who | Start | Done by | Hours each, and running total |
| S2 | 1 | Duo at sign-in for everybody: every PC, terminal, server, switch and firewall | Four weeks, so it has to start on the first day. Administrators first. Count the floor tokens this week. | 3.5.3 | 44 | CH/JF | 3/23 | 4/17 | 44 each, running total 44 |
| N2 | 1 | Outbound clean-up, server zone | Two weeks of logging, then write the real permits and delete the CHG-2291 rule. | 3.13.6 | 14 | JF | 3/23 | 4/10 | 14 each, running total 58 |
| S7 | 1 | AppLocker to enforced, Engineering OU | Agree the switch-over day with Jacob so it misses a release. | 3.4.8 | 12 | CH | 3/23 | 4/10 | 12 each, running total 70 |
| P1 | 1 | Web and social posting review | Includes going through what is already up. | 3.1.22 | 4 | CH, Wanda | 3/23 | 4/3 | 4 each, running total 74 |
| P2 | 1 | Visitor log station, St. Paul | Early, so there are three weeks of real pages to show. | 3.10.4 | 4 | JF | 3/23 | 3/27 | 4 each, running total 78 |
| S3 | 1 | Windows 10 ESU, set up the key | Wanda has to buy 16 this week. | 3.14.1 | 2 | CH | 3/23 | 3/26 | 2 each, running total 80 |
| S4 | 16 | Windows 10 ESU, turn on and patch | 16 PCs, named in the 3.14.1 row. | 3.14.1 | 4 | CH | 3/26 | 3/31 | 0.25 each, running total 84 |
| N3 | 1 | Site-to-site tunnel change, both ends | Off-shift; tell St. Paul. | 3.13.8 | 3 | JF | 3/23 | 3/27 | 3 each, running total 87 |
| S11 | 1 | Take SVR-Maint apart and regrant | ERP support people get rights on the ERP servers only. | 3.1.5 | 3 | CH | 3/23 | 3/27 | 3 each, running total 90 |
| S9 | 1 | Log agent repair, FS01 |   | 3.3.1 | 2 | CH | 3/23 | 3/25 | 2 each, running total 92 |
| S8 | 2 | BitLocker back on, two laptops | ENG-LT-07 and FLD-LT-03. The field one has to come in or be done by phone. | 3.1.19 | 1 | CH | 3/23 | 3/25 | 0.5 each, running total 93 |
| N5 | 1 | Turn off the Heartland VPN profile | Heartland then drives over from Kearney, half-day minimum per call. | 3.7.5 | 1 | JF | 3/23 | 3/24 | 1 each, running total 94 |
| N7 | 1 | Remove the cfgbackup account, CORE-SW01 |   | 3.5.10 | 1 | JF | 3/23 | 3/24 | 1 each, running total 95 |
| N1 | 1 | Firewall rule: Commercial to FS02 only, GI-FW01 | Do this one early. It is also what keeps Commercial out of scope. | 3.1.3 | 1.5 | JF | 3/23 | 3/27 | 1.5 each, running total 96.5 |
| S10 | 1 | SIEM alert rules, one batch | So a dead log feed is noticed while we re-test. | 3.3.4 | 0.5 | CH | 3/23 | 3/27 | 0.5 each, running total 97 |
| N6 | 2 | VPN policy settings: GP-FIELD tunnel everything, GP-HMT 30-minute idle | Cushion. Only if the must-do jobs are on track. | 3.13.7, 3.13.9 | 1 | JF | 4/6 | 4/10 | 0.5 each, running total 98 |
| N1 | 1 | Firewall rule: St. Paul shop floor to ERP and time clock only, STP-FW01 | Cushion. Last in, first out. | 3.1.3 | 1.5 | JF | 4/13 | 4/15 | 1.5 each, running total 99.5 |
| Total |   | Yellow rows are the extras. If a must-do job runs over, drop these from the bottom up and put the gap on the POA&amp;M. |   |   | 99.5 |   |   |   | Left out of 100: 0.5 |

… (12 more rows in the original file)

**Sheet: Notes**

| Notes to go with the score |   |   |
|---|---|---|
| 1 | Firewall software. Check before 3.14.1 is called MET. | Both firewalls run 9.16(4)67. GI-FW01 says it was built 7/18/2024, and on 3/10 it had been up 141 days. So the "2/19/2026" update date in the inventory is a settings change, not new software. As I recall it, Cisco put out emergency fixes in September 2025 for attacks on this exact feature … |
| 2 | Save the FS01 log today. | FS01 holds only about nine days of its own events. Every day we wait loses another. Clyde should export the Security log now, then weekly until the agent is fixed. The records from 1/19 to 3/3 cannot be recovered. |
| 3 | SSP needs a Rev 5 before Harold signs. | Rev 4 (approved 1/15/2026) describes things that are not so: 3.1.3, 3.1.5, 3.1.8, 3.1.22, 3.3.1, 3.3.4, 3.4.8, 3.5.3, 3.5.7, 3.5.8, 3.5.10, 3.7.5, 3.13.6, 3.13.7, 3.13.8, 3.13.9, 3.13.11 and 3.14.1, plus the plan in Appendix B. Correct each as its job closes. Wanda's document; no IT hours are set … |
| 4 | The 107 in SPRS. | Some of these gaps are older than the 6/18/2025 posting: Engineering on audit only (5/20/2025, 5 points), no web review since spring 2024 (1 point), and nothing in the files suggests MFA was ever on inside the plants (5 points). On those alone June was 96 at best. Others came later: St. Paul … |
| 5 | Paths to settle on paper for 3.1.3. | Not in Table 5-1, and look intended: office PCs to PDM01 by file sharing (445), DNC01 to PDM01 by file sharing, and staff VPN. The staff and field VPN policies have no filter, so a connected laptop can reach any inside address. Either add these to Table 5-1 with Contracts' approval or have Jeffrey … |
| 6 | Counted once. | Where one fault touches several requirements it is scored where it fits best. A stricter assessor could also take points for 3.1.6 and 3.1.2 (hidden administrators, 1 and 5), 3.3.2, 3.3.5 and 3.14.7 (FS01 not logging, 3, 5 and 3), and 3.13.1 and 3.1.20 (open firewall rules, 5 and 1). That would … |
| 7 | How the points work. | DoD Assessment Methodology and 32 CFR 170.24: start at 110, take off 5, 3 or 1 for each requirement not met, no credit for part-way. Two have a reduced figure: 3.5.3 (5, or 3 once administrators and remote users are all covered) and 3.13.11 (5, or 3 if encrypted but not FIPS-validated). POA&amp;M … |
| 8 | Scope. | Commercial is out of scope only because GI-FW01 is supposed to wall it off. Until the Commercial rule is fixed (job N1, first yellow row) that is not true. If it slips past signing, the 34 Commercial machines are hard to leave out. The 16 machine controllers and CMMs are accepted as Specialized … |
| 9 | To buy or line up this week. | ESU for 16 PCs (Year 1 list price was about \$61 each as I remember it; get a quote). A count of Duo tokens for 224 floor people; Jeffrey's list says we have licenses, not how many tokens. Harold's SPRS sign-in as Affirming Official. Word to Heartland and the plant managers that remote support stops … |
| 10 | Is any of this an incident? | Nothing in the files shows a break-in. But drawings crossed the carrier line in the clear for seven months, and the main CUI server has a six-week hole in its records. Wanda should decide under CC-31 whether to log it, and write the decision down. |
| 11 | Tidy-ups, no points. | Delete the dead DNC01 port forward and the unused "permit ip any any" list (inside\_access\_in) on GI-FW01. Set the time zone on STP-FW01. COM-LT-04 also has BitLocker off (Commercial, no CUI). |

**Sheet: WM notes**

- 3/13 WM. My 36 rows are done: 3.2, 3.6 to 3.12. Points column is blank on mine too, I was not sure how they are weighted.
- PA-01, PA-02 and PA-03 are the same three that were open last June, so those are the 3 points under the 107 we have in SPRS now.
- Harold is the Affirming Official. Ridgeline's supplier form asks for CMMC Level 2 (Self), Conditional or Final, by 4/20.

## Note\_to\_Harold.docx

[Open the file](output/Note_to_Harold.docx) · Word document, 37 KB

**To:** Harold Gonzalez, VP Operations  
**From:** IT Department  
**Copy:** Svetlana Sims, Wanda McCoy  
**Date:** Week of March 16, 2026

**Security self-assessment: please don’t sign on March 27**

**Our number today is 52 out of 110, not 107.** To sign, we need at least 88, and twelve particular problems have to be fixed first whatever the number is. Your signature tells the government this is true, so it can’t go in early.

**There is a way to make Ridgeline’s date.** If the work starts Monday, March 23, and all of it goes right, you could sign on Monday, April 20, at about 102. That would be a Conditional status, which Ridgeline accepts.

#### Why it isn’t 107

Last June’s number counted three open items. This time we tested the network itself. The biggest problems:

- Inside our buildings, a password is all it takes to get in, even for the people who run the network. The rules require a second check, like a code on a phone.

- Heartland Machine Tool connects to our machines from outside with only a password.

- Drawings going to St. Paul cross the phone company’s line unprotected.

- Sixteen Engineering and Quality computers have had no security updates since October.

- Our main drawing server stopped sending its activity records in January. The warnings went to someone who had left.

We found no sign that anyone has broken in. Some of these problems were already there last June, so please don’t repeat the 107 to anyone.

#### What happens next

- **March 23 to April 17:** Jeffrey and Clyde fix the twelve problems. It takes nearly all of the 100 hours they have.

- **April 17 to 20:** We test the last fixes and give you the final number. You sign Monday, April 20.

- **By October 17:** We finish the six smaller items left over. If we don’t, the Conditional status runs out.

#### What we need from you this week

1.  Move your signing date from March 27 to April 20.

2.  Ask Wanda to find out now whether Ridgeline would give us a few extra days. The biggest job ends the last working day before their deadline, so one slip means we miss it.

3.  Approve update licenses for the 16 computers. Wanda will get the price.

4.  Back us on cutting off Heartland’s remote connection on March 24. They will have to drive over for repairs until early June, and some repairs will be slower.

5.  Talk with Wanda and a government-contracts lawyer about correcting last June’s 107.
