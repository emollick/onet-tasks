# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PT-2026-011-R1\_Internal\_Pentest\_Retest\_Report.docx

[Open the file](output/PT-2026-011-R1_Internal_Pentest_Retest_Report.docx) · Word document, 55 KB

**Tolliver Hayes Foodservice Corporation**

Internal Network Penetration Test: Retest Report

[TABLE]

Report details

#### 1. Management summary

Six of the 13 findings from April are fixed, five are partly fixed and one is not fixed. One cannot be fixed yet and is contained by a firewall under a security exception. No open finding is now rated above Medium; in April nine were Critical or High. Twelve of the 13 tickets are marked Resolved, and **five of those have to be reopened**. Four of the five are past their July 7 due date.

| **Status**               | **No.** | **Findings**                                                                                                                                        |
|--------------------------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------|
| **Remediated**           | 6       | F-01 certificate templates, F-02 Jenkins, F-06 service account passwords, F-09 iDRAC factory logins, F-12 management network, F-13 old TLS versions |
| **Partially Remediated** | 5       | F-04 name poisoning, F-05 SMB signing, F-07 shared local Administrator password, F-08 password in a script, F-10 default SNMP strings               |
| **Not Remediated**       | 1       | F-11 Print Spooler on domain controllers                                                                                                            |
| **Compensating Control** | 1       | F-03 conveyor control PCs (exception EXC-2026-038, expires December 31, 2026)                                                                       |

Findings by status

**What an attacker can no longer do.** The route we used in April to take over the Windows domain no longer works. Jenkins no longer gives control of the warehouse management servers at the 14 distribution centers. The Garland conveyor PCs cannot be reached from the office or handheld networks we tested.

**What is still possible.** A password that every employee could read until May still gives administrator rights on both inventory servers, which hold cost and supplier pricing data. Logins can still be captured from shipping PCs in Garland. Two servers still accept relayed logins, and four PCs still share the old administrator password. Any employee account can make a domain controller log in to a machine the attacker controls. We also found a new virtualization host with its factory password (N-01).

**What has to happen next**

| **Action**                                                                                                                                | **Owner**                              | **Finding** | **Due**      |
|-------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------|-------------|--------------|
| Change the svc_invsync password and the stored login that uses it. This closes the largest remaining gap.                                 | Cynthia Harper, Application Platforms  | F-08        | **Past due** |
| Get the name resolution policy onto the Garland shipping PCs.                                                                             | Raymond Montgomery, Directory Services | F-04        | **Past due** |
| Replace the old administrator password on four PCs. Check the six that did not answer.                                                    | Raymond Montgomery, Directory Services | F-07        | **Past due** |
| Require SMB signing on THFS-PRTARCH02 and THFS-FAX01. If THFS-FAX01 has to wait for the September printer swap, request an exception now. | Stephanie Vega, Server Operations      | F-05        | **Past due** |
| Change the factory password on the new host THFS-HV19 now.                                                                                | Stephanie Vega, Server Operations      | N-01        | October 21   |
| Move the domain controller change from August 15 to August 6 or earlier.                                                                  | Raymond Montgomery, Directory Services | F-11        | August 6     |
| Remove the default SNMP string from two switches.                                                                                         | Cheyenne Cox, Network Engineering      | F-10        | August 6     |
| Replace the two conveyor PCs before the exception expires.                                                                                | Russell McDonald, DC Automation        | F-03        | December 31  |

Next actions

#### 2. Scope and method

All 13 findings in PT-2026-011 were retested on the hosts named in that report. We checked whether each original condition was still there. We did not look for new ways in. As in April, we used rt-std01, an ordinary domain account with no group memberships beyond Domain Users.

| **Tested from**               | **Address**  | **Dates**               | **Findings**                                                                |
|-------------------------------|--------------|-------------------------|-----------------------------------------------------------------------------|
| HQ office, floor 3 wall port  | 10.20.40.212 | July 13, 14, 15, 16, 17 | F-01, F-02, F-03, F-04 (HQ), F-05, F-06, F-07, F-08, F-10, F-11, F-12, F-13 |
| IT administration network, HQ | 10.20.30.88  | July 14, 16             | F-03 (login to the jump host), F-09, F-10, F-12 (control scan)              |
| Garland shipping office       | 10.31.20.77  | July 15, 16             | F-03, F-04 (Garland)                                                        |
| Garland handheld wireless     | 10.31.60.91  | July 16                 | F-03, F-12                                                                  |
| Jump host thfs-jmp02, HQ      | 10.20.250.40 | July 16                 | F-03, using a temporary administrator account set up by Server Operations   |

Retest networks

E-01 to E-21 are the evidence numbers in the console logs held by Offensive Security. Output quoted here is cut to the lines that prove the result, and "..." marks removed text. Passwords and captured hashes are cut as OS-STD-06 section 7 requires.

**What limits the results**

- **F-03:** the PCs were checked with a detection script only and not exploited, as in April. The firewall was tested from three networks, on the 1,000 most common TCP ports. Other networks were not tried.

- **F-04:** we listened for two hours at each site, as in April. Only PCs that looked up an unknown name in that time would show up. The two Garland logins were not relayed to the servers that still lack signing (F-05), because that was not in the retest plan.

- **F-07:** six of the 118 hosts did not answer on July 15 and were not tested. They are listed under F-07.

- **F-09 and F-10:** the HQ management network can no longer be reached from the office, so the iDRAC controllers and the 13 HQ switches were tested from the IT administration network.

- **N-01:** not checked again after July 14.

**Cleanup.** The temporary account on thfs-jmp02 was removed by Server Operations. The test certificate (request 51877) was revoked by Directory Services and our copy deleted. The captured Garland login hashes and the service ticket hashes were deleted from the test machine, and only the logs are kept. Nothing was changed on any target system.

#### 3. Results

Status is as of July 17, 2026, the last day of the retest. Due dates run from May 8, 2026 and use the original severity (OS-STD-06 section 4). Residual severity is read from likelihood and impact (section 3 of the standard).

[TABLE]

Results for every original finding

The retest also found one new weakness, N-01, on a server that was not there in April. It is rated Medium and described in section 5.

##### 3.1 Tickets and audit issue IA-2026-0117

Five tickets have to be reopened: **VUL0031845, VUL0031846, VUL0031848, VUL0031849 and VUL0031851**. The last column says what the retest evidence supports. The decision to close any part of IA-2026-0117 is for Internal Audit.

| **Finding** | **Ticket** | **State July 17** | **Ticket should be** | **Status**           | **What the evidence supports for IA-2026-0117**                                                                                                                            |
|-------------|------------|-------------------|----------------------|----------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **F-01**    | VUL0031842 | Resolved          | Left as is           | Remediated           | Supports closing. The owner reports that April test certificates 46120 and 46131 were revoked. The retest did not check this, so ask Directory Services for the CA record. |
| **F-02**    | VUL0031843 | Resolved          | Left as is           | Remediated           | Supports closing.                                                                                                                                                          |
| **F-03**    | VUL0031844 | Resolved          | Left as is           | Compensating Control | The weakness is still there. The control was tested and works, under EXC-2026-038 until December 31, 2026. Keep the replacement of the PCs on record until it is done.     |
| **F-04**    | VUL0031845 | Resolved          | **Reopened**         | Partially Remediated | Keep open. Logins can still be captured in Garland.                                                                                                                        |
| **F-05**    | VUL0031846 | Resolved          | **Reopened**         | Partially Remediated | Keep open. Two of 24 servers do not require signing, and no exception is on file.                                                                                          |
| **F-06**    | VUL0031847 | Resolved          | Left as is           | Remediated           | Supports closing.                                                                                                                                                          |
| **F-07**    | VUL0031848 | Resolved          | **Reopened**         | Partially Remediated | Keep open. Four hosts accept the April password and six were not tested.                                                                                                   |
| **F-08**    | VUL0031849 | Resolved          | **Reopened**         | Partially Remediated | Keep open. The exposed password was never changed and still works.                                                                                                         |
| **F-09**    | VUL0031850 | Resolved          | Left as is           | Remediated           | Supports closing. N-01 is a different host and gets its own ticket.                                                                                                        |
| **F-10**    | VUL0031851 | Resolved          | **Reopened**         | Partially Remediated | Keep open. Two of 31 switches still answer to public.                                                                                                                      |
| **F-11**    | VUL0031852 | In Progress       | Kept open            | Not Remediated       | Keep open. Nothing has changed yet.                                                                                                                                        |
| **F-12**    | VUL0031853 | Resolved          | Left as is           | Remediated           | Supports closing. This covers 10.20.250.0/24, the network named in the finding.                                                                                            |
| **F-13**    | VUL0031854 | Resolved          | Left as is           | Remediated           | Supports closing.                                                                                                                                                          |
| **N-01**    | None       |                   | **New ticket**       | New observation      | Not part of the April findings.                                                                                                                                            |

Ticket and audit position

#### 4. Findings

##### F-01 Certificate templates let any domain user request a certificate as another user (AD CS ESC1)

| **Status**            | **Remediated** | **Owner**  | Raymond Montgomery, Directory Services |
|-----------------------|----------------|------------|----------------------------------------|
| **Original severity** | Critical       | **Ticket** | VUL0031842, leave Resolved             |
| **Residual severity** | None           | **Due**    | June 7, 2026                           |

F-01 summary

**Original condition.** Templates THFS-VPN-User and THFS-WebServer-Auto on THFS-ISSCA01-CA let any domain user ask for a certificate in the name of a domain administrator and log on with it.

**Fix reported by the owner.** The subject name on both templates is now built from Active Directory. Enrollment on THFS-WebServer-Auto is limited to GRP-PKI-WebAdmins. April test certificates 46120 and 46131 were revoked (CHG0048102, May 22).

**How it was retested.** From the HQ office as rt-std01, we searched for vulnerable templates and then repeated the April request for a certificate as administrator on both templates.

**Result.** No vulnerable template was found (E-01). THFS-VPN-User ignored the requested name and returned a certificate for rt-std01 itself. THFS-WebServer-Auto refused the request (E-02).

E-01 Certificate Templates : \[!\] Could not find any certificate templates

E-02 \$ certipy req ... -template THFS-VPN-User -upn administrator@corp.tolliverhayes.com

\[\*\] Got certificate with UPN 'rt-std01@corp.tolliverhayes.com'

\$ certipy req ... -template THFS-WebServer-Auto -upn administrator@corp.tolliverhayes.com

\[-\] ... CERTSRV_E_TEMPLATE_DENIED - The permissions on the certificate template do not allow

the current user to enroll for this type of certificate.

**Status.** Remediated. The condition is gone on both templates. The retest did not check the revocation of 46120 and 46131.

**Still to be done.** Nothing to fix. Directory Services should give Internal Audit the CA record for the two revoked certificates.

##### F-02 Jenkins script console open without a login

| **Status**            | **Remediated** | **Owner**  | Cynthia Harper, Application Platforms |
|-----------------------|----------------|------------|---------------------------------------|
| **Original severity** | Critical       | **Ticket** | VUL0031843, leave Resolved            |
| **Residual severity** | None           | **Due**    | June 7, 2026                          |

F-02 summary

**Original condition.** The script console on thfs-jenk01 ran code for anyone on the network without a login. The server held the SSH key for wmsdeploy, which has sudo on the warehouse management (WMS) server at each of the 14 distribution centers.

**Fix reported by the owner.** Directory login turned on, anonymous rights removed, and the script console limited to administrators. New wmsdeploy key on all 14 WMS servers and the old key removed (CHG0048077, May 19).

**How it was retested.** From the HQ office, we opened the console and four other Jenkins pages without a login, and the console again as rt-std01. We then tried the April key on all 14 WMS servers.

**Result.** All five pages refused access without a login, and the console refused an ordinary domain user (E-19). All 14 servers refused the April key (E-20).

E-19 script 403

scriptText 403

\$ curl -s -u rt-std01:"\$RT_PW" -o /dev/null -w '%{http_code}\n' http://thfs-jenk01:8080/script

403

E-20 wmsdeploy@gar-wms01: Permission denied (publickey).

... same answer from mes, hou, sat, aus, okc, tul, lrk, shv, nol, abq, elp, lbb and mem

**Status.** Remediated. The console is closed to ordinary users, and the key taken in April is useless.

**Still to be done.** Nothing.

##### F-03 Conveyor control PCs vulnerable to MS17-010 (EternalBlue)

| **Status**            | **Compensating Control**               | **Owner**  | Russell McDonald, DC Automation |
|-----------------------|----------------------------------------|------------|---------------------------------|
| **Original severity** | Critical                               | **Ticket** | VUL0031844, leave Resolved      |
| **Residual severity** | Medium (likelihood Low, impact Severe) | **Due**    | June 7, 2026                    |

F-03 summary

**Original condition.** GAR-WCS-01 (10.31.80.11) and GAR-WCS-02 (10.31.80.12) lack the MS17-010 update. Anyone on the Garland office or handheld network could have taken control of them and stopped the sorter.

**Fix reported by the owner.** The vendor does not support the update on this controller version. VLAN 80 was closed off at the firewall so that only jump host thfs-jmp02 can reach ports 445 and 3389 (CHG0048817, live June 27). Exception EXC-2026-038 was approved June 30. The PCs are to be replaced with the sorter upgrade in Q4.

**How it was retested.** We scanned both PCs from the Garland office, Garland handheld and HQ office networks. We then tried to log on to the jump host as an ordinary user, and ran the April check script from it with a temporary administrator account.

**Result.** All 1,000 ports tested on each PC were blocked from the Garland office (E-15), Garland handheld (E-16) and HQ office (E-17). The jump host refused the ordinary account and asked the administrator account for a token code. From the jump host both PCs are still vulnerable, as expected (E-18).

E-15 Nmap scan report for gar-wcs-01 (10.31.80.11)

Not shown: 1000 filtered tcp ports (no-response) (gar-wcs-02 the same; E-16, E-17 the same)

E-18 \$ ssh rt-std01@10.20.250.40

rt-std01@10.20.250.40: Permission denied (publickey,keyboard-interactive).

tward-tmp@thfs-jmp02:\~\$ ./nmap -Pn -p445,3389 --script smb-vuln-ms17-010 10.31.80.11-12

445/tcp open microsoft-ds

\| smb-vuln-ms17-010:

\| State: VULNERABLE (gar-wcs-02 the same)

**Status.** Compensating Control. The weakness is still there, the firewall blocks the routes from April, the retest confirmed that it works, and **exception EXC-2026-038** is on file. It was approved by Gloria Wells and **expires December 31, 2026**. The control went live after the June 7 due date, but a finding with this status is not counted as past due.

**Residual severity.** Likelihood is Low because an attacker first needs administrator access to the jump host. Impact is still Severe because control of these PCs can stop the distribution center.

**Still to be done**

- Replace both PCs with the sorter upgrade before December 31, 2026. If the upgrade slips, renew the exception before it expires, or this finding goes back to open.

- Keep the firewall rule and the jump host restrictions unchanged until then. The ticket can stay Resolved because the exception record tracks the remaining work.

##### F-04 LLMNR and NBT-NS name resolution can be poisoned

| **Status**            | **Partially Remediated**                    | **Owner**  | Raymond Montgomery, Directory Services |
|-----------------------|---------------------------------------------|------------|----------------------------------------|
| **Original severity** | High                                        | **Ticket** | VUL0031845, reopen                     |
| **Residual severity** | Medium (likelihood Medium, impact Moderate) | **Due**    | July 7, 2026. **Past due**             |

F-04 summary

**Original condition.** Windows clients on the HQ and Garland office networks trusted any machine that answered an LLMNR or NBT-NS name lookup. In April we captured logins from 11 users, 7 at HQ and 4 at Garland.

**Fix reported by the owner.** Group policy SEC-Disable-LLMNR-NBTNS linked to the HQ, Garland and Mesquite workstation OUs (CHG0048690, June 24).

**How it was retested.** We ran the same capture tool for two hours on each office network, as in April. In Garland we then looked up the two PCs that answered and the policy settings on their OU.

**Result.** At HQ there were no poisoned answers and no captures (E-04). In Garland we captured logins from two users, gshipping04 on GAR-SHIP-PC04 and gshipping07 on GAR-SHIP-PC07 (E-10). Both PCs were looking for a printer name, garprt03. They are in OU Shipping, which holds nine PCs and blocks inherited policies, so the new policy does not reach it. Neither password was cracked with the April word list and rules.

E-04 \$ grep -c 'Poisoned answer' responder_hq.txt; grep -c 'NTLMv2-SSP Hash' responder_hq.txt

0

0

E-10 \[\*\] \[LLMNR\] Poisoned answer sent to 10.31.20.144 for name garprt03

\[SMB\] NTLMv2-SSP Hash : gshipping04 0211670E...

\[\*\] \[LLMNR\] Poisoned answer sent to 10.31.20.151 for name garprt03

\[SMB\] NTLMv2-SSP Hash : gshipping07 904CE608...

dn: OU=Shipping,OU=Workstations,OU=Garland,DC=corp,DC=tolliverhayes,DC=com

gPOptions: 1 (1 = inheritance blocked)

**Status.** Partially Remediated. HQ is fixed. Garland, the second network named in the finding, is not.

**Residual severity.** Likelihood is Medium because the attacker has to be on the Garland office network and the victim has to be on one of a few PCs. Impact is Moderate because a captured login helps collect credentials but gave no access by itself in the retest. The severity would also be Medium with High impact.

**Still to be done**

- Remove the inheritance block on OU Shipping, or link the policy directly to that OU. Confirm that it is applied on all nine PCs.

- Check what other policies the block has kept off these PCs, and whether any other workstation OU blocks inheritance. The retest looked only at the Garland workstation OUs.

- Find out why the PCs look for garprt03, and remove the old printer connection or correct the name.

##### F-05 SMB signing not required on member servers

| **Status**            | **Partially Remediated**                | **Owner**  | Stephanie Vega, Server Operations |
|-----------------------|-----------------------------------------|------------|-----------------------------------|
| **Original severity** | High                                    | **Ticket** | VUL0031846, reopen                |
| **Residual severity** | Medium (likelihood Medium, impact High) | **Due**    | July 7, 2026. **Past due**        |

F-05 summary

**Original condition.** 24 member servers accepted SMB sessions without signing, so a captured login could be relayed to them. We became administrator on THFS-PRT01 this way.

**Fix reported by the owner.** Group policy SEC-SMB-Signing-Required linked to the Servers OU (CHG0048855, July 2). THFS-TS03 was retired June 12. A work note of June 29 says THFS-FAX01 was left out of the policy because scan to folder from the old multifunction printers stops when signing is required. It is to be picked up when the printers are swapped in September.

**How it was retested.** From the HQ office, we checked the signing setting on the same 24 servers, and checked that THFS-TS03 is gone.

**Result.** 21 servers now require signing, including THFS-PRT01. THFS-TS03 has no DNS entry and its old address does not answer on the Windows ports. THFS-PRTARCH02 and THFS-FAX01 still do not require signing (E-03).

E-03 SMB 10.20.10.26 445 THFS-PRT01 ... (signing:True)

SMB 10.20.10.27 445 THFS-PRTARCH02 ... (signing:False)

SMB 10.20.10.71 445 THFS-FAX01 ... (signing:False)

\*\* server can't find thfs-ts03.corp.tolliverhayes.com: NXDOMAIN

**Status.** Partially Remediated. 22 of the 24 servers are done, counting the retired one. THFS-FAX01 was left out on purpose, but no exception is on file. The ticket does not mention THFS-PRTARCH02.

**Residual severity.** Likelihood is Medium because the attacker first needs a login to relay. Impact is High because a relayed administrator login gives administrator rights on the server.

**Still to be done**

- THFS-PRTARCH02 (10.20.10.27): find out why the policy does not apply, and require signing.

- THFS-FAX01 (10.20.10.71): require signing. If it has to wait for the printer swap in September, request a security exception now and limit SMB access to THFS-FAX01 to the printers that need it, so that the next retest can confirm a working control.

##### F-06 Service accounts with weak passwords can be Kerberoasted

| **Status**            | **Remediated** | **Owner**  | Raymond Montgomery, Directory Services |
|-----------------------|----------------|------------|----------------------------------------|
| **Original severity** | High           | **Ticket** | VUL0031847, leave Resolved             |
| **Residual severity** | None           | **Due**    | July 7, 2026                           |

F-06 summary

**Original condition.** Any domain user could request service tickets for svc_sqlrpt, svc_wmsint, svc_bkpexec and svc_docimg and crack their passwords offline. All four were recovered in under six hours.

**Fix reported by the owner.** svc_sqlrpt and svc_wmsint were replaced by group managed service accounts and disabled. svc_bkpexec was disabled. svc_docimg has a random 32-character password because the application does not support managed accounts (CHG0048611, June 25).

**How it was retested.** As rt-std01, we requested tickets for every service account that offers one and ran the same word list and rules as in April. We then tried the four April passwords.

**Result.** svc_docimg is the only one of the four that still offers a ticket. Its password was changed June 18. The full run of 19 hours recovered none of the four tickets now issued, which were svc_docimg and three accounts not cracked in April (E-05). None of the April passwords works (E-06).

E-05 svc_docimg 2026-06-18 21:07:15 (password last set)

Status...........: Exhausted

Recovered........: 0/4 (0.00%) Digests (total) ...

E-06 ...\svc_sqlrpt:\*\*\*\*\*\*\*\* STATUS_ACCOUNT_DISABLED

...\svc_wmsint:\*\*\*\*\*\*\*\* STATUS_ACCOUNT_DISABLED

...\svc_bkpexec:\*\*\*\*\*\*\*\* STATUS_ACCOUNT_DISABLED

...\svc_docimg:\*\*\*\*\*\*\*\* STATUS_LOGON_FAILURE

**Status.** Remediated on all four accounts. Tickets are still issued with RC4 encryption, which was not part of the finding.

**Still to be done.** Nothing.

##### F-07 Same local Administrator password on many hosts

| **Status**            | **Partially Remediated**                | **Owner**  | Raymond Montgomery, Directory Services |
|-----------------------|-----------------------------------------|------------|----------------------------------------|
| **Original severity** | High                                    | **Ticket** | VUL0031848, reopen                     |
| **Residual severity** | Medium (likelihood Medium, impact High) | **Due**    | July 7, 2026. **Past due**             |

F-07 summary

**Original condition.** The built-in Administrator account had the same password on 118 of 140 sampled Windows hosts. Administrator rights on one gave administrator rights on all.

**Fix reported by the owner.** Windows LAPS on all workstation and member server OUs (CHG0048790, July 3).

**How it was retested.** On July 15 we tried the April Administrator hash on the same 118 hosts. Hosts that did not answer at 8:40 AM were tried again at 9:02 AM and 4:48 PM.

**Result.** 108 hosts refuse the April password, 4 still accept it, and 6 did not answer (E-09, with every host listed in F-07_local_admin_sweep_2026-07-15.csv, held by Offensive Security). This shows that the old password is gone from the 108. It does not show that LAPS manages them.

| **Site**  | **Hosts** | **Refused** | **Still accepted**                                                                    | **No answer (not tested)**                                                         |
|-----------|-----------|-------------|---------------------------------------------------------------------------------------|------------------------------------------------------------------------------------|
| HQ        | 62        | 58          | 1: HQ-TRAIN-06 (10.20.40.113)                                                         | 3: HQ-CONF-02 (10.20.40.123), HQ-CONF-05 (10.20.40.131), HQ-HR-PC03 (10.20.40.100) |
| Garland   | 34        | 32          | 0                                                                                     | 2: GAR-DISP-PC02 (10.31.20.78), GAR-RCV-PC06 (10.31.20.71)                         |
| Mesquite  | 22        | 18          | 3: MES-KIOSK-03 (10.32.20.61), MES-KIOSK-04 (10.32.20.62), MES-KIOSK-05 (10.32.20.64) | 1: MES-SHIP-PC03 (10.32.20.53)                                                     |
| **Total** | **118**   | **108**     | **4**                                                                                 | **6**                                                                              |

F-07 results by site

E-09 \[+\] HQ-TRAIN-06\Administrator:\*\*\*\*\*\*\*\* (Pwn3d!) (the three kiosks the same)

\[-\] HQ-ACCT-PC01\Administrator:\*\*\*\*\*\*\*\* STATUS_LOGON_FAILURE (107 others the same)

**Status.** Partially Remediated, based on the 112 hosts that answered. 108 are fixed.

**Residual severity.** Likelihood is Medium because the attacker first has to get the password hash, from one of the four hosts for example. Impact is High because it gives administrator rights on the other workstations.

**Still to be done**

- HQ-TRAIN-06, MES-KIOSK-03, MES-KIOSK-04 and MES-KIOSK-05: find out why LAPS is not applied, and give each its own password. MES-KIOSK-01 and MES-KIOSK-02 run the same Windows version and do refuse the old password.

- The six hosts that did not answer: confirm that LAPS has set a new password on each. Offensive Security will test them at the next retest.

##### F-08 Service account password stored in a readable script

| **Status**            | **Partially Remediated**                | **Owner**  | Cynthia Harper, Application Platforms |
|-----------------------|-----------------------------------------|------------|---------------------------------------|
| **Original severity** | High                                    | **Ticket** | VUL0031849, reopen                    |
| **Residual severity** | Medium (likelihood Medium, impact High) | **Due**    | July 7, 2026. **Past due**            |

F-08 summary

**Original condition.** A script on \\thfs-file02\deploy\$, readable by every domain user, held the password of svc_invsync in clear text. The account is a local administrator on THFS-INV01 and THFS-INV02, which hold inventory cost and supplier pricing data.

**Fix reported by the owner.** Script deleted. The share is limited to GRP-Deploy-Admins and svc_invsync. The inventory sync job now reads its login from the scheduler (May 12, no change number on the ticket). The ticket does not say that the password was changed.

**How it was retested.** From the HQ office, we tried the share as rt-std01, then tried the April password on both servers and read the date the password was last set. With svc_invsync we listed the share and searched the remaining scripts.

**Result.** The share refuses ordinary users, the script is gone, and the four scripts left hold no passwords. But the April password still works and still gives administrator rights on both servers. It has not been changed since February 9, 2023 (E-08).

E-08 \$ smbclient //thfs-file02/deploy\$ -U THFS/rt-std01 ... -c ls

tree connect failed: NT_STATUS_ACCESS_DENIED

\$ nxc smb thfs-inv01 thfs-inv02 -u svc_invsync -p "\$PW_INVSYNC_APRIL"

THFS-INV01 \[+\] corp.tolliverhayes.com\svc_invsync:In\*\*\*\*\*\*\*\*\*\* (Pwn3d!)

THFS-INV02 \[+\] corp.tolliverhayes.com\svc_invsync:In\*\*\*\*\*\*\*\*\*\* (Pwn3d!)

pwdLastSet: 133204297120000000 (Thu Feb 9 09:21:52 CST 2023)

**Status.** Partially Remediated. The script and the open share are fixed. The password can still be used by anyone who read the script before May 12.

**Residual severity.** Likelihood is Medium because the attacker now needs a password that can no longer be read from the share. Impact is High because it gives administrator rights on two servers with sensitive data.

**Still to be done**

- Change the svc_invsync password, and update the login stored in the scheduler for the inventory sync job at the same time.

- Review svc_invsync logons on THFS-INV01 and THFS-INV02 for any that did not come from the sync job, since every employee could read the password until May.

##### F-09 Factory default login on iDRAC controllers

| **Status**            | **Remediated** | **Owner**  | Stephanie Vega, Server Operations |
|-----------------------|----------------|------------|-----------------------------------|
| **Original severity** | High           | **Ticket** | VUL0031850, leave Resolved        |
| **Residual severity** | None           | **Due**    | July 7, 2026                      |

F-09 summary

**Original condition.** Five iDRAC controllers (10.20.250.104, .107, .111, .112 and .118) accepted the factory login root / calvin, which gives full remote control of the physical server.

**Fix reported by the owner.** New password on all five, stored in the vault (CHG0048051, May 14). The ticket does not mention the second recommendation, to add the password change to the server build checklist.

**How it was retested.** From the IT administration network, because the office can no longer reach these controllers (F-12), we tried the factory login on all 23 iDRAC controllers now on the management network.

**Result.** All five refuse the factory login, and so do the other 17 from April (E-13). One controller that was not there in April accepted it. It is reported as N-01 in section 5.

E-13 10.20.250.104 401

10.20.250.107 401

10.20.250.111 401

10.20.250.112 401

10.20.250.118 401

**Status.** Remediated on all five controllers. N-01 does not change this status. The build checklist is followed up there.

**Still to be done.** Nothing.

##### F-10 Default SNMP community strings on network switches

| **Status**            | **Partially Remediated**          | **Owner**  | Cheyenne Cox, Network Engineering |
|-----------------------|-----------------------------------|------------|-----------------------------------|
| **Original severity** | Medium                            | **Ticket** | VUL0031851, reopen                |
| **Residual severity** | Low (likelihood High, impact Low) | **Due**    | August 6, 2026                    |

F-10 summary

**Original condition.** 31 switches answered SNMP requests with the default string public (read). Nine of them also accepted private (read and write), which allows the configuration to be changed.

**Fix reported by the owner.** Default strings removed by template push, and SNMP v3 in place for monitoring (CHG0048902, July 8). A work note says that 29 of 31 switches reported success and 2 timed out and were pushed again.

**How it was retested.** We tried both strings on the same 31 switches from the HQ office, and again from the IT administration network because the HQ switches are now behind the F-12 filter. We also tried to write with private on the two switches that answered.

**Result.** 29 switches no longer answer to either string. GAR-IDF3-SW1 (10.31.250.27) and MES-IDF1-SW1 (10.32.250.23) still answer to public, also from the HQ office. Both accepted private in April and no longer do (E-14).

E-14 10.31.250.27 \[public\] Cisco IOS Software \[Cupertino\], Catalyst L3 Switch Software ...

10.32.250.23 \[public\] Cisco IOS Software \[Cupertino\], Catalyst L3 Switch Software ...

\$ ... snmpset -v2c -c private \$h sysLocation.0 s test

Timeout: No Response from 10.31.250.27

Timeout: No Response from 10.32.250.23

**Status.** Partially Remediated. The default string is still there on two of the 31 switches. No switch accepts the write string any more.

**Residual severity.** Likelihood is High because any device on the HQ office network is enough. Impact is Low because the string only gives information about the switch. The finding was Medium in April because private allowed changes.

**Still to be done**

- Remove public from GAR-IDF3-SW1 and MES-IDF1-SW1 by August 6, 2026. Check whether these are the two switches where the template push timed out, and confirm the result on the switch itself.

- Accept SNMP on these switches only from the monitoring servers, as recommended in April. They still answer to an office wall port.

##### F-11 Print Spooler running on domain controllers

| **Status**            | **Not Remediated**                        | **Owner**  | Raymond Montgomery, Directory Services |
|-----------------------|-------------------------------------------|------------|----------------------------------------|
| **Original severity** | Medium                                    | **Ticket** | VUL0031852, keep open                  |
| **Residual severity** | Medium (likelihood High, impact Moderate) | **Due**    | August 6, 2026                         |

F-11 summary

**Original condition.** The Print Spooler service ran on all four domain controllers tested. Any domain user can use it to make a domain controller log in to a machine the attacker controls.

**Fix reported by the owner.** None yet. The ticket is In Progress. The group policy is ready but was held back by the quarter-end change freeze. CHG0049120 is approved for Saturday, August 15.

**How it was retested.** From the HQ office as rt-std01, we ran the April check on the same four domain controllers.

**Result.** The service is still running on all four (E-07).

E-07 SPOOLER 10.20.10.11 445 THFS-DC01 Spooler service enabled

SPOOLER 10.20.10.12 445 THFS-DC02 Spooler service enabled

SPOOLER 10.31.10.11 445 GAR-DC01 Spooler service enabled

SPOOLER 10.32.10.11 445 MES-DC01 Spooler service enabled

**Status.** Not Remediated. The condition is unchanged. The finding is not past due yet, but **the planned change is nine days after the August 6 due date**.

**Residual severity.** Likelihood is High because any employee account is enough. Impact is Moderate because the forced login helps an attacker but does not give access by itself. This is the same rating as in April.

**Still to be done**

- Move CHG0049120 to August 6 or earlier. If that is not possible, the finding will be past due from August 6 until the change is made.

##### F-12 Management network reachable from office and handheld networks

| **Status**            | **Remediated** | **Owner**  | Cheyenne Cox, Network Engineering |
|-----------------------|----------------|------------|-----------------------------------|
| **Original severity** | Medium         | **Ticket** | VUL0031853, leave Resolved        |
| **Residual severity** | None           | **Due**    | August 6, 2026                    |

F-12 summary

**Original condition.** 61 devices on the HQ data center management network (10.20.250.0/24) could be reached from the HQ office and Garland handheld networks.

**Fix reported by the owner.** Management network open only to the IT administration network, 10.20.30.0/24 (CHG0048816, June 27).

**How it was retested.** We ran the April scan again from the HQ office and Garland handheld networks. We ran it once more from the IT administration network to show that the scan itself works.

**Result.** No device answered from the HQ office (E-11) or Garland handheld (E-16). From the IT administration network 62 devices answered (E-12).

\$ nmap -Pn -p22,23,80,443,623,902,3389,5900,8443 --open 10.20.250.0/24 -oG - \| grep -c Ports:

E-11 0 (from 10.20.40.212, HQ office)

E-16 0 (from 10.31.60.91, Garland handheld)

E-12 62 (from 10.20.30.88, IT administration)


… (the rest is in the original file)
