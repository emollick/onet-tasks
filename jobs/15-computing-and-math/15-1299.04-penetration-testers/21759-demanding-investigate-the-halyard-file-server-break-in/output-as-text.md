# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Halyard\_break-in\_report.docx

[Open the file](output/Halyard_break-in_report.docx) · Word document, 44 KB

Findings and what to do next

**For:** Fatima Butler, the owners of Halyard Crew Services, and the company’s attorney  
**From:** Maria Wallace, Rose Canyon Forensic Engineering, San Diego  
**Date:** August 6, 2026. All times are Pacific. Confidential.

#### The short answer

The news is bad, and it is not over.

- **What was taken.** An intruder has crew passports and medical certificates, complete and readable. They also have more than half of a package holding your bank forms and 2025 W-2s.

- **Who is affected.** 1,457 crew, of whom 645 live in California. For 1,178 of them it is confirmed. For the other 279 it is probable: only their payroll papers were involved.

- **It is still going on.** The intruder came back at 1:22 AM on July 30, 17 hours after the file server was unplugged, and copied something from the payroll server. The account they used was still switched on when our logs end on July 31.

- **Please do not plug the file server in on Friday.** It is set to resume sending the payroll papers at 12:30 every night. Page 2 has a way to run Saturday’s crew change without it.

- **Please turn the VPN off today**, for Cynthia and Nancy too. The intruder has Cynthia’s password and can get past her token.

- **How they got in.** They used an account made for our own June test. It should have been switched off on June 22. That was our job, and we did not do it. See “Our part in this.”

- **It was not Kayla.** The intruder first got in 19 days before she received that email, and nobody has got in with her password.

#### What to do, in this order

|     | **Step**                                                                                                                                                                                                                                                                    | **Who**                     | **Why now**                                                                             |
|-----|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------|-----------------------------------------------------------------------------------------|
| 1   | **Today. Turn off the VPN for everyone.** Cynthia and Nancy do payroll in the office until step 9.                                                                                                                                                                          | Kettner                     | It is the way in they have used every time.                                             |
| 2   | **Today. Switch off the account svc_copier** and take it out of VPN-Users and Backup Operators. Do not delete it.                                                                                                                                                           | Kettner                     | It is the intruder’s spare key.                                                         |
| 3   | **Today. Leave the file server (FS01) unplugged, powered on and alone.** Nobody signs in to it.                                                                                                                                                                             | Everyone                    | It holds the evidence, and the job that sends your files.                               |
| 4   | **Today. Take SYNC01 (the password-sync server) off the network. Limit the payroll server, PAY01,** to the office and the payroll processor. Find out what was in its Export\$ folder at 1:25 AM on July 30.                                                                | Kettner                     | The intruder controlled SYNC01 and copied from PAY01. Neither has been looked at.       |
| 5   | **Today. Save the logs that are about to be lost:** the firewall log for June, the original logs from DC01, SYNC01 and PAY01, and Microsoft 365 sign-ins from July 1.                                                                                                       | Kettner                     | Firewall logs last 60 days, so a day of June disappears every night.                    |
| 6   | **Today. Call your attorney, and your cyber insurer if you have one.** Ask about a report to the FBI.                                                                                                                                                                       | Fatima                      | Deadlines for telling crew may already be running.                                      |
| 7   | **Rebuild SYNC01. Check DC01, the server that holds every account, and rebuild it if there is any doubt. Then change every password in one go:** all staff, hcsadmin, all service accounts, and the domain’s master key (krbtgt) twice. Sign everyone out of Microsoft 365. | Kettner                     | The intruder copied the whole password database. Changing two passwords was not enough. |
| 8   | **Copy FS01 for evidence, then wipe and rebuild it.** Bring back documents only, from the offsite backup.                                                                                                                                                                   | Forensic firm, then Kettner | Cleaning it by hand would leave doubt.                                                  |
| 9   | **Turn the VPN back on last,** with the capital-letters gap closed, every account tied to a token, and the firewall clock set. Someone other than Rose Canyon tests it first.                                                                                               | Kettner, outside tester     | The token check can be skipped today.                                                   |
| 10  | **Write to the crew.** Meanwhile, confirm any change of bank details by phoning the crew member.                                                                                                                                                                            | Attorney, Halyard           | Bank forms make pay-diversion fraud easy.                                               |

#### Friday, and Saturday’s crew change

**FS01 should not go back on Friday, and it should not go back as it is at all.** If it is plugged in, the nightly job starts again at 12:30 AM on Saturday. At the speed the intruder set, it would finish sending the payroll package in about 13 hours. Other computers would also be exposed to a server the intruder has controlled. It can return after steps 7 and 8.

The desks need the joiners’ papers, not the server. Kettner holds an offsite backup from 2:00 AM on Tuesday, July 28. Ask them to restore only Saturday’s crew and vessel files onto a clean laptop that has never been on your network, scan them, and let the desks print from it. They should try this on Thursday or Friday, in case the backup does not open.

Eight crew had papers filed later that Tuesday, so theirs are not in the backup: HCS-10275, 10298, 10797, 10977, 11097, 11337, 11353 and 11480. If any of them joins on Saturday, ask them to send the papers again.

#### How they got in, and when

**The first known entry was at 2:14 AM on Thursday, July 9.** Someone signed in to the VPN as vpntest, the account Kettner had made for our test. At our request it had no token, so a password was enough. They had tried six wrong passwords over the two days before.

On July 14 they used vpntest to take over SYNC01, the server that copies passwords to Microsoft 365. Every ordinary user was an administrator there. We had reported that in June, and Halyard and Kettner had accepted it until August 31. From SYNC01 they were able to copy the scrambled passwords of every account you have. Weak ones can be worked out from that.

Kettner switched vpntest off on the morning of July 16. That night the intruder signed in as Cynthia instead. They had her password, and the firewall refused “cherrera” twice for want of a token. Then they typed “CHERRERA” in capitals and it let them in. The firewall treats the capitals as a different user and skips the token. This would work for any VPN user whose password they know.

#### What they did once inside

| **Visit**        | **Signed in as** | **What they did**                                                                                                                                              |
|------------------|------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Jul 9, 2:14 AM   | vpntest          | Found your servers. Copied the list of users.                                                                                                                  |
| Jul 10, 1:37 AM  | vpntest          | Copied about 6 MB from FS01, probably from the Public folder.                                                                                                  |
| Jul 14, 5:06 PM  | vpntest          | Took over SYNC01. Copied the password database. Signed in as Kettner’s administrator, hcsadmin.                                                                |
| Jul 16, 11:26 PM | Cynthia          | Looked at all four shared folders.                                                                                                                             |
| Jul 17, 11:10 PM | Cynthia          | **Copied the medical certificates.** Put sending tools on FS01, disguised as Intel software. Switched on an old copier account, svc_copier, as a spare way in. |
| Jul 23, 10:41 PM | Cynthia          | Packed the passports. **They were sent by timer on Friday, July 24,** between 10:30 and 10:56 PM.                                                              |
| Jul 28, 10:38 PM | Cynthia          | Packed the bank forms and W-2s. **Sending began at 12:30 AM on July 29** and ran until Lauren pulled the cable at 8:12 AM.                                     |
| Jul 30, 1:22 AM  | svc_copier       | Tried FS01 and got no answer. **Copied 11.8 MB from the payroll server,** PAY01. Left at 1:34 AM.                                                              |

#### What left the building

| **Papers**                                                            | **Files** | **Crew**  | **In California** | **How sure**                                                                  |
|-----------------------------------------------------------------------|-----------|-----------|-------------------|-------------------------------------------------------------------------------|
| **Passports** filed in 2024, 2025 and 2026, up to July 23             | 919       | 822       | 374               | Confirmed, complete                                                           |
| **Medical certificates (ENG1)** filed in 2025 and 2026, up to July 17 | 553       | 550       | 229               | Confirmed, complete                                                           |
| **Bank forms** (direct deposit), all years                            | 999       | 999       | 447               | Probable. About 60% of this package was sent. We cannot yet say which papers. |
| **2025 W-2s,** with Social Security numbers                           | 847       | 847       | 371               | Probable. Same package as the bank forms.                                     |
| **All crew, each counted once**                                       |           | **1,457** | **645**           | **1,178 confirmed (520 in California); 279 probable (125)**                   |

- **The bank forms and W-2s.** Lauren’s quick action kept back about 40% of the package. The part that was sent will not simply open, but the intruder has its password and could probably recover the papers in it. I would not tell crew it is unreadable.

- **Nine more papers** were taken that carry no crew number: six passports and three medical certificates. Someone has to open them to see whose they are.

- **PAY01 could lengthen the list.** What was copied on July 30 came from the payroll server, where its output files are shared. Until someone checks, treat everyone on the payroll as possibly affected.

- **Not taken, as far as we can see:** passports from 2023, medical certificates from 2023 and 2024, and drug screens. The intruder saw the file names of the last two but did not open the files.

The workbook lists every person, with the kinds of paper and how sure we are of each.

#### Is it over?

**No.** Unplugging FS01 stopped the sending. It did not shut the intruder out. Kettner checked for newly created accounts and found none, but svc_copier is an old account that had been switched back on. The intruder also holds every password as it stood on July 14. Only Kayla’s and hcsadmin’s are known to have changed since the break-in was found. Treat the network as theirs until step 7 is done.

Those passwords also open Microsoft 365. The sign-in records from July 20 to 31 show nobody getting in from an unfamiliar address, so the phone prompts appear to have held.

#### Our part in this

You should hear this from us plainly. Our rules of engagement say test accounts are switched off within one business day of each phase. Phase 1 ended on June 19. We left vpntest on for the July retest, and an intruder used it on July 9, 10 and 14. On July 14 they signed in 19 minutes after we signed off. Had we followed our own rule, the account would have been off from June 22 and no use to anyone in July.

We also told you in July that the VPN’s second check was satisfactory. We had tried it with user names in lower case only, so we missed the gap the intruder used.

For both reasons we are not independent here. **I recommend that your attorney choose another firm to check this report and to do the evidence work and testing in steps 8 and 9.** Our own July 14 session is in the firewall log and matches our notes. The intruder’s sessions came from other addresses.

#### What each conclusion rests on

| **Conclusion**                            | **Evidence**                                                                                                                                                                | **How sure**                                                         |
|-------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------|
| First known entry July 9, through vpntest | Firewall: sign-in from 203.0.113.77. DC01 log accepts the same password in the same second (88120999). Our log shows no work that day.                                      | Confirmed. June is unknown: the log we have starts July 1.           |
| Password database copied July 14          | DC01: the sync account signs in from the intruder’s VPN address and asks for all account data (88123634, 88123637–38). Firewall: 1.7 MB back.                               | Confirmed. That the sync account was stolen from SYNC01 is inferred. |
| Cynthia’s account used without a token    | Firewall: “cherrera” refused twice, “CHERRERA” accepted. DC01: password right all three times (88124781–83). Firewall settings: user names are case-sensitive.              | Confirmed. How they learned her password is inferred.                |
| Medical certificates taken                | FS01: 553 files opened (31907483–31908726), 1.33 GB. Firewall: 1.38 GB out through the VPN at the same time.                                                                | Confirmed                                                            |
| Passports taken                           | FS01 PowerShell log: the packing command (20230). The package size matches 919 files. Firewall: 3.82 GB out. The job deletes its copy only once sent, and the copy is gone. | Confirmed                                                            |
| 60% of payroll package sent               | PowerShell log (20283). Package 2.84 GB. Firewall: 1.76 GB out, or 1.70 GB after the overhead seen on the passports.                                                        | Confirmed as to amount. Which papers is not known.                   |
| Intruder back on July 30                  | Firewall: svc_copier from 192.0.2.141, the address used since July 14. DC01: sign-in (88130548); account switched on July 17 (88125260).                                    | Confirmed                                                            |
| FS01 would start sending again            | FS01: nightly 12:30 AM job (31910036). The unsent package is still on the disk.                                                                                             | Confirmed                                                            |
| Kayla was not the way in                  | Microsoft 365: her password was tried from Amsterdam and stopped at her phone each time. Her account has no VPN access.                                                     | Confirmed. Whether the same people sent the email is not known.      |

**Two points where this differs from Kettner’s notes.** The 205 GB came from adding up lines that each repeat a running total; the last total, 1.76 GB, is the right one. The firewall’s clock also runs 41 minutes fast, so its raw times put some evening events on the wrong day. I have corrected them. The workbook shows both times, and the eight files Lauren sealed with checksums all match.

#### What we do not know yet

- **Whether anyone was in before July 1.** vpntest existed from early June. The June firewall log will say.

- **Which payroll papers were sent.** FS01’s own log still has the package’s password, which Lauren starred out of the export. With that and a copy of the package, the 279 “probable” entries can become yes or no.

- **What happened on SYNC01 and PAY01, and in Microsoft 365 before July 20.** We have no records from any of them.

- **Who they are,** and how they learned the vpntest password. Guessing fits the pattern, but Rose Canyon and Kettner both held it, and both should check.

#### For your attorney

My understanding, which your attorney should confirm: California now expects letters within 30 calendar days of discovery, which from July 29 is **August 28**. It also expects notice to the Attorney General when more than 500 Californians are told. The confirmed cases alone are 520. Crew in seven other states and six other countries are affected, and other rules may apply to them.

## Halyard\_timeline\_and\_crew\_list.xlsx

[Open the file](output/Halyard_timeline_and_crew_list.xlsx) · Excel workbook, 319 KB

**Sheet: Crew list**

| Crew whose papers were taken |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| People, counted once each |   | California | Other US | Outside US | All |   | How to read this |   |   |   |   |
| Confirmed: passport or medical papers taken |   | 520 | 427 | 231 | 1178 |   | Confirmed = the full copy reached the intruder. Probable = the paper was in the payroll package; about 60% of it had gone when the cable was pulled, and the logs do not show which papers were in that part. |   |   |   |   |
| Probable: payroll papers only |   | 125 | 87 | 67 | 279 |   |   |   |   |   |   |
| Total crew affected |   | 645 | 514 | 298 | 1457 |   |   |   |   |   |   |
| of these: passport (confirmed) |   | 374 | 292 | 156 | 822 |   | A crew member can have confirmed and probable papers; each kind has its own column. “How sure” gives the stronger of the two. |   |   |   |   |
| of these: medical certificate (confirmed) |   | 229 | 209 | 112 | 550 |   |   |   |   |   |   |
| of these: bank form (probable) |   | 447 | 348 | 204 | 999 |   | Not counted: nine taken papers with no crew number on them (sheet “No crew number”), and whatever was copied from the payroll server on July 30, which nobody has looked at yet. |   |   |   |   |
| of these: 2025 W-2 with Social Security number (probable) |   | 371 | 300 | 176 | 847 |   |   |   |   |   |   |
| Crew number | Older number on some papers | Lives in | Group | Passport | Medical certificate (ENG1) | Bank form (direct deposit) | 2025 W-2 (SSN) | How sure | Papers taken | Register status | Package |
| HCS-10011 |   | Oregon | Other US | Confirmed |   |   |   | Confirmed | 1 | Active | Passports, Jul 24 |
| HCS-10012 |   | Washington | Other US |   |   | Probable |   | Probable | 1 | Active | Payroll, Jul 29 (part) |
| HCS-10013 |   | South Africa | Outside US | Confirmed |   |   | Probable | Confirmed | 2 | On file | Passports, Jul 24; Payroll, Jul 29 (part) |
| HCS-10014 |   | Florida | Other US | Confirmed |   |   | Probable | Confirmed | 2 | On file | Passports, Jul 24; Payroll, Jul 29 (part) |
| HCS-10015 |   | California | California |   | Confirmed | Probable | Probable | Confirmed | 3 | Active | Medical, Jul 17; Payroll, Jul 29 (part) |
| HCS-10016 |   | South Africa | Outside US | Confirmed | Confirmed | Probable |   | Confirmed | 3 | Inactive | Medical, Jul 17; Passports, Jul 24; Payroll, Jul 29 (part) |
| HCS-10017 |   | Rhode Island | Other US | Confirmed |   | Probable |   | Confirmed | 2 | On file | Passports, Jul 24; Payroll, Jul 29 (part) |
| HCS-10018 |   | Hawaii | Other US | Confirmed |   | Probable |   | Confirmed | 3 | Active | Passports, Jul 24; Payroll, Jul 29 (part) |
| HCS-10019 |   | California | California |   | Confirmed |   | Probable | Confirmed | 2 | Active | Medical, Jul 17; Payroll, Jul 29 (part) |
| HCS-10020 |   | California | California | Confirmed |   |   |   | Confirmed | 1 | Active | Passports, Jul 24 |
| HCS-10022 |   | California | California |   |   | Probable | Probable | Probable | 2 | Active | Payroll, Jul 29 (part) |
| HCS-10023 |   | Florida | Other US | Confirmed | Confirmed | Probable | Probable | Confirmed | 4 | On file | Medical, Jul 17; Passports, Jul 24; Payroll, Jul 29 (part) |
| HCS-10024 |   | California | California | Confirmed |   | Probable |   | Confirmed | 3 | On file | Passports, Jul 24; Payroll, Jul 29 (part) |
| HCS-10025 |   | Florida | Other US |   |   | Probable | Probable | Probable | 2 | Active | Payroll, Jul 29 (part) |
| HCS-10027 |   | United Kingdom | Outside US | Confirmed |   |   |   | Confirmed | 1 | On file | Passports, Jul 24 |
| HCS-10028 |   | Florida | Other US | Confirmed | Confirmed |   | Probable | Confirmed | 3 | Active | Medical, Jul 17; Passports, Jul 24; Payroll, Jul 29 (part) |
| HCS-10029 |   | California | California | Confirmed |   |   | Probable | Confirmed | 2 | Active | Passports, Jul 24; Payroll, Jul 29 (part) |
| HCS-10030 |   | California | California |   | Confirmed | Probable | Probable | Confirmed | 3 | Active | Medical, Jul 17; Payroll, Jul 29 (part) |
| HCS-10031 |   | Rhode Island | Other US |   | Confirmed | Probable | Probable | Confirmed | 3 | Active | Medical, Jul 17; Payroll, Jul 29 (part) |
| HCS-10032 |   | United Kingdom | Outside US |   |   | Probable | Probable | Probable | 2 | Active | Payroll, Jul 29 (part) |
| HCS-10033 |   | Florida | Other US | Confirmed |   | Probable | Probable | Confirmed | 3 | Active | Passports, Jul 24; Payroll, Jul 29 (part) |
| HCS-10034 |   | California | California | Confirmed |   | Probable | Probable | Confirmed | 4 | Active | Passports, Jul 24; Payroll, Jul 29 (part) |
| HCS-10035 |   | California | California | Confirmed |   | Probable | Probable | Confirmed | 3 | Active | Passports, Jul 24; Payroll, Jul 29 (part) |
| HCS-10036 |   | California | California | Confirmed | Confirmed | Probable | Probable | Confirmed | 4 | Active | Medical, Jul 17; Passports, Jul 24; Payroll, Jul 29 (part) |
| HCS-10038 |   | Rhode Island | Other US | Confirmed |   | Probable |   | Confirmed | 2 | Active | Passports, Jul 24; Payroll, Jul 29 (part) |
| HCS-10039 |   | California | California |   |   | Probable | Probable | Probable | 2 | Inactive | Payroll, Jul 29 (part) |
| HCS-10040 |   | California | California | Confirmed |   | Probable |   | Confirmed | 2 | On file | Passports, Jul 24; Payroll, Jul 29 (part) |
| HCS-10041 |   | Washington | Other US |   |   | Probable | Probable | Probable | 2 | Active | Payroll, Jul 29 (part) |
| HCS-10042 |   | California | California | Confirmed |   |   |   | Confirmed | 1 | Active | Passports, Jul 24 |
| HCS-10043 |   | California | California |   | Confirmed | Probable | Probable | Confirmed | 3 | Active | Medical, Jul 17; Payroll, Jul 29 (part) |
| HCS-10044 |   | Florida | Other US | Confirmed |   | Probable |   | Confirmed | 2 | On file | Passports, Jul 24; Payroll, Jul 29 (part) |
| HCS-10045 |   | California | California | Confirmed |   | Probable |   | Confirmed | 2 | On file | Passports, Jul 24; Payroll, Jul 29 (part) |
| HCS-10048 |   | California | California | Confirmed |   |   | Probable | Confirmed | 2 | On file | Passports, Jul 24; Payroll, Jul 29 (part) |
| HCS-10049 |   | California | California | Confirmed |   | Probable |   | Confirmed | 2 | Active | Passports, Jul 24; Payroll, Jul 29 (part) |
| HCS-10050 |   | Mexico | Outside US | Confirmed |   |   |   | Confirmed | 2 | Active | Passports, Jul 24 |
| HCS-10052 |   | Australia | Outside US |   | Confirmed | Probable | Probable | Confirmed | 3 | Inactive | Medical, Jul 17; Payroll, Jul 29 (part) |
| HCS-10053 |   | California | California | Confirmed | Confirmed | Probable | Probable | Confirmed | 4 | Active | Medical, Jul 17; Passports, Jul 24; Payroll, Jul 29 (part) |
| HCS-10055 |   | United Kingdom | Outside US | Confirmed |   |   |   | Confirmed | 1 | Active | Passports, Jul 24 |
| HCS-10057 |   | Washington | Other US |   | Confirmed | Probable |   | Confirmed | 2 | Active | Medical, Jul 17; Payroll, Jul 29 (part) |
| HCS-10058 |   | New Zealand | Outside US | Confirmed |   |   | Probable | Confirmed | 2 | On file | Passports, Jul 24; Payroll, Jul 29 (part) |
| HCS-10059 |   | California | California | Confirmed |   |   |   | Confirmed | 1 | On file | Passports, Jul 24 |
| HCS-10060 |   | California | California | Confirmed | Confirmed |   | Probable | Confirmed | 3 | Inactive | Medical, Jul 17; Passports, Jul 24; Payroll, Jul 29 (part) |
| HCS-10061 |   | California | California | Confirmed |   | Probable | Probable | Confirmed | 3 | Active | Passports, Jul 24; Payroll, Jul 29 (part) |
| HCS-10062 |   | California | California | Confirmed |   | Probable | Probable | Confirmed | 3 | On file | Passports, Jul 24; Payroll, Jul 29 (part) |
| HCS-10063 |   | Mexico | Outside US |   |   | Probable | Probable | Probable | 2 | Active | Payroll, Jul 29 (part) |
| HCS-10064 |   | California | California |   | Confirmed |   | Probable | Confirmed | 2 | Active | Medical, Jul 17; Payroll, Jul 29 (part) |
| HCS-10065 |   | California | California | Confirmed |   | Probable | Probable | Confirmed | 3 | Active | Passports, Jul 24; Payroll, Jul 29 (part) |
| HCS-10067 |   | California | California |   | Confirmed | Probable | Probable | Confirmed | 3 | Inactive | Medical, Jul 17; Payroll, Jul 29 (part) |
| HCS-10068 |   | Philippines | Outside US | Confirmed |   | Probable |   | Confirmed | 3 | Active | Passports, Jul 24; Payroll, Jul 29 (part) |
| HCS-10069 |   | California | California | Confirmed |   | Probable |   | Confirmed | 2 | Active | Passports, Jul 24; Payroll, Jul 29 (part) |

… (1,407 more rows in the original file)

**Sheet: Timeline**

| Timeline, in Pacific time |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Firewall times have been corrected: its clock was not set to network time and ran 41 minutes fast. Windows and Microsoft 365 times were in UTC. The times as logged are in column H. |   |   |   |   |   |   |   |   |
| Date | Time | Day | What happened | Who | Where | How sure | Time as logged | What it rests on |
| 2026-06-08 |   | Mon | Rose Canyon’s test begins. Kettner has made the account vpntest for it. At our request it has no FortiToken. | Rose Canyon | VPN | As reported | Date only | Test paperwork, Part A 2 and 4 |
| 2026-06-19 |   | Fri | Phase 1 ends. vpntest is left switched on for the retest. Our rules said it should be off within one business day (June 22). | Rose Canyon | VPN | As reported | Date only | Test paperwork, Part A 7.3 and Part D |
| 2026-07-07 | 01:12 | Tue | First wrong password for vpntest from 203.0.113.77. Six in all, the last at 2:13 AM on July 9. | Intruder | VPN | Confirmed | Firewall clock Jul 7 01:53:42 | Firewall log, ssl-login-fail |
| 2026-07-08 | 20:14 | Wed | Nancy’s account signs in as “Nfranklin”, capital N, from her usual home address. The firewall settings let that spelling skip the token. Looks innocent; Nancy to confirm. | Halyard | VPN | Inferred | Firewall clock Jul 8 20:55:38 | Firewall log, tunnel 1208858042; firewall settings |
| 2026-07-09 | 02:14 | Thu | FIRST KNOWN ENTRY. Signs in to the VPN as vpntest from 203.0.113.77. Disconnects at 2:51 AM. | Intruder | VPN | Confirmed | Firewall clock Jul 9 02:55:11 | Firewall log, tunnel 1208843579; DC01 Security log 88120999 |
| 2026-07-09 | 02:17 | Thu | Looks for computers on the server network. Finds DC01, SYNC01, FS01, PAY01 and KTJUMP. Done by 2:23 AM. | Intruder | Server network | Confirmed | Firewall clock Jul 9 02:58:39 | Firewall log, 24 short connections to ports 445 and 3389 |
| 2026-07-09 | 02:26 | Thu | Reads the list of users and groups from the domain controller (2.9 MB). | Intruder | DC01 | Confirmed | UTC Jul 9 09:26:07 | DC01 Security log 88121008; Firewall log session 48223642 |
| 2026-07-10 | 01:37 | Fri | Second visit, vpntest. Disconnects at 2:20 AM. | Intruder | VPN | Confirmed | Firewall clock Jul 10 02:18:17 | Firewall log, tunnel 1208844420; DC01 Security log 88121492 |
| 2026-07-10 | 01:41 | Fri | Copies 6.4 MB from FS01 over 23 minutes. Probably the Public folder, the only one vpntest could read. FS01’s own log does not go back this far. | Intruder | FS01 | Inferred | Firewall clock Jul 10 02:22:18 | Firewall log session 48223772; system list, Shares |
| 2026-07-10 | 02:06 | Fri | Connects to SYNC01 for 22 seconds (30 KB). Probably checking what vpntest could do there. | Intruder | SYNC01 | Inferred | Firewall clock Jul 10 02:47:17 | Firewall log session 48224340 |
| 2026-07-14 | 15:02 | Tue | Rose Canyon’s retest. Our log has VPN up at 3:02 PM and down at 4:47 PM, which matches once the firewall clock is corrected. | Rose Canyon | VPN | Confirmed | Firewall clock Jul 14 15:43:22 | Firewall log, tunnel 1208845326, from 198.51.100.42; test paperwork, Part C |
| 2026-07-14 | 17:06 | Tue | Third visit, vpntest, now from 192.0.2.141. Nineteen minutes after Rose Canyon signed off. Disconnects at 6:20 PM. | Intruder | VPN | Confirmed | Firewall clock Jul 14 17:47:16 | Firewall log, tunnel 1208845650; DC01 Security log 88123629 |
| 2026-07-14 | 17:08 | Tue | Takes remote control of SYNC01 until 5:39 PM. Every domain user was an administrator there (finding F-03). | Intruder | SYNC01 | Confirmed | Firewall clock Jul 14 17:49:15 | Firewall log sessions 48226247 and 48226564; test paperwork F-03 |
| 2026-07-14 | 17:12 | Tue | PASSWORDS TAKEN. Asks the domain controller for its password database, in scrambled form, using the directory sync account from a VPN address. We treat every account’s password as taken. | Intruder | DC01 | Confirmed | UTC Jul 15 00:12:26 | DC01 Security log 88123634, 88123637, 88123638; Firewall log session 48227242 (1.7 MB) |
| 2026-07-14 | 17:31 | Tue | Signs in to the domain controller as hcsadmin, Kettner’s administrator account. | Intruder | DC01 | Confirmed | UTC Jul 15 00:31:09 | DC01 Security log 88123648, 88123649 |
| 2026-07-14 | 17:41 | Tue | Rose Canyon emails Kettner to switch off vpntest (KT-4471). | Rose Canyon | Email | As reported | Pacific, as written | Test paperwork, Part C |
| 2026-07-16 | 10:05 | Thu | Kettner switches off vpntest. | Kettner | DC01 | Confirmed | UTC Jul 16 17:05:12 | DC01 Security log 88124485 |
| 2026-07-16 | 23:02 | Thu | Tries vpntest twice. Refused: account off. | Intruder | VPN | Confirmed | Firewall clock Jul 16 23:43:30 | Firewall log; DC01 Security log 88124769, 88124772 |
| 2026-07-16 | 23:19 | Thu | Tries cherrera with the right password at 11:19 and 11:21 PM. Refused both times for lack of a token. | Intruder | VPN | Confirmed | UTC Jul 17 06:19:25 | Firewall log, two ssl-login-fail; DC01 Security log 88124781, 88124782 (password accepted) |
| 2026-07-16 | 23:26 | Thu | Fourth visit. Types CHERRERA in capitals and is let in without a token. Disconnects at 11:58 PM. | Intruder | VPN | Confirmed | Firewall clock Jul 17 00:07:20 | Firewall log, tunnel 1208847303; DC01 Security log 88124783; firewall settings (username-sensitivity) |
| 2026-07-16 | 23:32 | Thu | As hcsadmin, opens the top level of all four shared folders on FS01. | Intruder | FS01 | Confirmed | UTC Jul 17 06:32:05 | FS01 Security log 31905496 and the four share events that follow |
| 2026-07-17 | 23:10 | Fri | Fifth visit, CHERRERA. Disconnects at 12:05 AM. | Intruder | VPN | Confirmed | Firewall clock Jul 17 23:51:32 | Firewall log, tunnel 1208850561; DC01 Security log 88125239 |
| 2026-07-17 | 23:14 | Fri | MEDICAL CERTIFICATES TAKEN. Opens all 553 certificates then filed for 2025 and 2026 and copies them out through the VPN. Done by 11:27 PM. Drug screens and 2023–2024 certificates were listed but not opened. | Intruder | FS01 | Confirmed | UTC Jul 18 06:14:00 | FS01 Security log 31907483 to 31908726 (596 opens, 553 files, 1.33 GB); Firewall log session 48228712 (1.38 GB) |
| 2026-07-17 | 23:19 | Fri | Copies in two programs, igfxupd.exe (a file-transfer tool) and ig7.exe (a packing tool), named and back-dated to look like Intel software from 2019. | Intruder | FS01 | Confirmed | UTC Jul 18 06:19:50 | FS01 PowerShell log 20161, 20162, 20165; FS01 file table 102459, 102464 |
| 2026-07-17 | 23:37 | Fri | SPARE WAY IN. Switches on the old copier account svc\_copier, sets a new password, and adds it to VPN-Users and Backup Operators. | Intruder | DC01 | Confirmed | UTC Jul 18 06:37:20 | DC01 Security log 88125259 to 88125265 |
| 2026-07-17 | 23:41 | Fri | Sets a job on FS01 to send whatever is packed at 10:30 PM on Friday, July 24. | Intruder | FS01 | Confirmed | UTC Jul 18 06:41:09 | FS01 Security log 31908727; FS01 PowerShell log 20169 |
| 2026-07-17 | 23:44 | Fri | Tests the connection from FS01 to 192.0.2.60. | Intruder | FS01 | Confirmed | Firewall clock Jul 18 00:25:25 | Firewall log session 48229458; FS01 PowerShell log 20170 |
| 2026-07-23 | 22:41 | Thu | Sixth visit, CHERRERA. Disconnects at 11:12 PM. | Intruder | VPN | Confirmed | Firewall clock Jul 23 23:22:29 | Firewall log, tunnel 1208851532; DC01 Security log 88127871 |
| 2026-07-23 | 22:48 | Thu | Packs the 2024, 2025 and 2026 passport folders into a1.7z (919 files, 3.71 GB). | Intruder | FS01 | Confirmed | UTC Jul 24 05:48:16 | FS01 PowerShell log 20230; FS01 file table 102484 |
| 2026-07-24 | 22:30 | Fri | PASSPORTS TAKEN. The job sends a1.7z to 192.0.2.60. Finished at 10:56 PM, then removed from FS01. | Intruder | FS01 | Confirmed | Firewall clock Jul 24 23:11:31 | Firewall log session 48230462 (3.82 GB); FS01 file table 102484, no longer in use |
| 2026-07-27 |   | Mon | Nine passports removed from FS01 because the placement was withdrawn. They had been taken three days earlier. | Halyard | FS01 | Confirmed | Date only | Crew document register, Removed column; a1.7z size matches only if these nine are in it |
| 2026-07-28 | 02:02 | Tue | Last offsite backup seen leaving FS01. The log shows none on July 29. | Kettner | FS01 | Confirmed | Firewall clock Jul 28 02:43:40 | Firewall log session 48513511 |
| 2026-07-28 | 09:31 | Tue | Kayla gets the fake travel form. | Halyard | Email | Confirmed | Pacific, as written | The email itself |
| 2026-07-28 | 09:44 | Tue | Someone in Amsterdam tries Kayla’s Microsoft password. Her phone prompts go unanswered, then she says no at 9:47 AM. Refused. | Intruder (may be someone else) | Microsoft 365 | Confirmed | UTC Jul 28 16:44:51 | Microsoft 365 sign-ins, kmorris, 203.0.113.190 |
| 2026-07-28 | 10:05 | Tue | Kayla calls Lauren. | Halyard | Phone | As reported | Pacific, as written | Kettner notes |
| 2026-07-28 | 14:20 | Tue | Kayla’s password tried again from Amsterdam. Stopped at the phone prompt. | Intruder (may be someone else) | Microsoft 365 | Confirmed | UTC Jul 28 21:20:09 | Microsoft 365 sign-ins |
| 2026-07-28 | 22:38 | Tue | Seventh visit, CHERRERA. Disconnects at 11:19 PM. | Intruder | VPN | Confirmed | Firewall clock Jul 28 23:20:13 | Firewall log, tunnel 1208854402; DC01 Security log 88130048 |
| 2026-07-28 | 22:46 | Tue | Packs all bank forms and 2025 W-2s into a2.7z (1,846 files, 2.84 GB). | Intruder | FS01 | Confirmed | UTC Jul 29 05:46:51 | FS01 PowerShell log 20283; FS01 file table 102491 |
| 2026-07-28 | 22:55 | Tue | Changes the job to run every night at 12:30 AM, at a slow speed that is easy to miss. | Intruder | FS01 | Confirmed | UTC Jul 29 05:55:31 | FS01 Security log 31910036; FS01 PowerShell log 20284 |
| 2026-07-29 | 00:30 | Wed | PAYROLL PAPERS START LEAVING for 192.0.2.60. | Intruder | FS01 | Confirmed | Firewall clock Jul 29 01:11:36 | Firewall log session 48231316 |
| 2026-07-29 | 07:50 | Wed | Reception reports slow internet. Lauren sees FS01 sending to 192.0.2.60. | Kettner | FS01 | As reported | Pacific, as written | Kettner notes |
| 2026-07-29 | 08:12 | Wed | Lauren pulls FS01’s network cable. About 60% of a2.7z (1.70 of 2.84 GB) has gone. | Kettner | FS01 | Confirmed | Pacific, as written | Kettner notes; Firewall log session 48231316 (1.76 GB, last data 8:12 AM) |
| 2026-07-29 | 08:38 | Wed | Kettner resets Kayla’s password, then hcsadmin at 8:41 AM. svc\_copier is not noticed, because it is an old account, not a new one. | Kettner | DC01 | Confirmed | UTC Jul 29 15:38:30 | DC01 Security log 88130217, 88130222; Kettner notes |
| 2026-07-29 | 08:57 | Wed | Kayla’s old password tried from Amsterdam. Refused. | Intruder (may be someone else) | Microsoft 365 | Confirmed | UTC Jul 29 15:57:03 | Microsoft 365 sign-ins |
| 2026-07-30 | 01:22 | Thu | EIGHTH VISIT, after the cable was pulled. Signs in as svc\_copier. Disconnects at 1:34 AM. | Intruder | VPN | Confirmed | Firewall clock Jul 30 02:03:51 | Firewall log, tunnel 1208855707; DC01 Security log 88130548 |
| 2026-07-30 | 01:23 | Thu | Tries FS01. No answer. | Intruder | FS01 | Confirmed | Firewall clock Jul 30 02:05:00 | Firewall log session 48232097 |
| 2026-07-30 | 01:25 | Thu | Copies 11.8 MB from the payroll server, done by 1:33 AM. What it was is not known. | Intruder | PAY01 | Confirmed | Firewall clock Jul 30 02:06:42 | Firewall log session 48233356 |
| 2026-07-31 | 15:16 | Fri | Last entry in the logs we have. No sign that svc\_copier had been switched off. | Kettner | DC01 | Confirmed | UTC Jul 31 22:16:12 | DC01 Security log, last record 88131394; no “disabled” event for svc\_copier |

**Sheet: No crew number**

| Taken papers that could not be matched to a person |   |   |   |   |
|---|---|---|---|---|
| These nine files were taken, but their names carry no crew number and they are not in the register. Someone has to open each one, from the offsite backup, to see whose it is. They could add up to nine people to the list. |   |   |   |   |
| File name | Folder on FS01 | Kind | Date filed (Pacific) | Package |
| scan0402.pdf | D:\\Shares\\Medical\\ENG1\\2026 | Medical certificate (ENG1) | 2026-05-14 | Medical, copied Jul 17 |
| ENG1 renewal (no ID).pdf | D:\\Shares\\Medical\\ENG1\\2026 | Medical certificate (ENG1) | 2026-05-25 | Medical, copied Jul 17 |
| scan0398.pdf | D:\\Shares\\Medical\\ENG1\\2026 | Medical certificate (ENG1) | 2026-06-04 | Medical, copied Jul 17 |
| scan0413.pdf | D:\\Shares\\CrewDocs\\Passports\\2026 | Passport | 2026-04-23 | Passports, sent Jul 24 |
| scan0440.pdf | D:\\Shares\\CrewDocs\\Passports\\2026 | Passport | 2026-05-12 | Passports, sent Jul 24 |
| passport - new deckhand.pdf | D:\\Shares\\CrewDocs\\Passports\\2026 | Passport | 2026-06-02 | Passports, sent Jul 24 |
| scan0412.pdf | D:\\Shares\\CrewDocs\\Passports\\2026 | Passport | 2026-06-17 | Passports, sent Jul 24 |
| scan0431.pdf | D:\\Shares\\CrewDocs\\Passports\\2026 | Passport | 2026-06-18 | Passports, sent Jul 24 |
| IMG\_2291.pdf | D:\\Shares\\CrewDocs\\Passports\\2026 | Passport | 2026-06-22 | Passports, sent Jul 24 |
| Filed on July 28 after the last backup |   |   |   |   |
| These nine papers show no sign of being taken. They are listed because they exist only on FS01 and are not in the July 28 backup. If one of these eight crew joins on Saturday, ask them to send the paper again. |   |   |   |   |
| Crew number | Folder on FS01 | Kind | Filed (Pacific) | File name |
| HCS-11097 | D:\\Shares\\CrewDocs\\Passports\\2026 | Passport | 2026-07-28 08:12 | HCS-11097\_PPT.pdf |
| HCS-10275 | D:\\Shares\\CrewDocs\\Passports\\2026 | Passport | 2026-07-28 08:13 | HCS-10275\_PPT.pdf |
| HCS-11480 | D:\\Shares\\Medical\\ENG1\\2026 | Medical certificate (ENG1) | 2026-07-28 08:24 | HCS-11480\_ENG1.pdf |
| HCS-10298 | D:\\Shares\\CrewDocs\\Passports\\2026 | Passport | 2026-07-28 09:07 | HCS-10298\_PPT.pdf |
| HCS-10797 | D:\\Shares\\CrewDocs\\Passports\\2026 | Passport | 2026-07-28 09:46 | HCS-10797\_PPT.pdf |
| HCS-11337 | D:\\Shares\\CrewDocs\\Passports\\2026 | Passport | 2026-07-28 10:04 | HCS-11337\_PPT.pdf |
| HCS-11353 | D:\\Shares\\CrewDocs\\Passports\\2026 | Passport | 2026-07-28 13:53 | HCS-11353\_PPT\_2.pdf |
| HCS-11353 | D:\\Shares\\CrewDocs\\Passports\\2026 | Passport | 2026-07-28 14:40 | HCS-11353\_PPT.pdf |
| HCS-10977 | D:\\Shares\\CrewDocs\\Passports\\2026 | Passport | 2026-07-28 15:10 | HCS-10977\_PPT.pdf |

**Sheet: By state or country**

| Crew affected, by where they live |   |   |   |   |
|---|---|---|---|---|
| Lives in | Group | Confirmed | Probable only | Total |
| California | California | 520 | 125 | 645 |
| Florida | Other US | 141 | 28 | 169 |
| Washington | Other US | 100 | 18 | 118 |
| Hawaii | Other US | 56 | 13 | 69 |
| Texas | Other US | 40 | 5 | 45 |
| Rhode Island | Other US | 31 | 11 | 42 |
| Massachusetts | Other US | 37 | 5 | 42 |
| Oregon | Other US | 22 | 7 | 29 |
| United Kingdom | Outside US | 60 | 22 | 82 |
| New Zealand | Outside US | 45 | 15 | 60 |
| South Africa | Outside US | 41 | 13 | 54 |
| Mexico | Outside US | 37 | 7 | 44 |
| Philippines | Outside US | 34 | 9 | 43 |
| Australia | Outside US | 14 | 1 | 15 |
| All |   | 1178 | 279 | 1457 |

**Sheet: Crew not on the list**

| Crew in the register with no sign that their papers were taken |   |   |   |
|---|---|---|---|
| Depends on the same evidence as the crew list. The July 30 copy from the payroll server could change it. |   |   |   |
| Crew number | Lives in | Register status | What the register shows for them |
| HCS-10026 | Mexico | On file | Passport in the 2023 folder, not packed |
| HCS-10051 | California | Active | Passport in the 2023 folder, not packed; Medical certificate 2024, name listed, not opened |
| HCS-10115 | Hawaii | Active | Passport in the 2023 folder, not packed |
| HCS-10136 | Washington | Active | Passport in the 2023 folder, not packed |
| HCS-10142 | Washington | Active | Medical certificate 2023, name listed, not opened; Passport in the 2023 folder, not packed |
| HCS-10164 | California | Active | No papers on FS01 |
| HCS-10213 | United Kingdom | Inactive | Passport in the 2023 folder, not packed |
| HCS-10285 | California | Inactive | No papers on FS01 |
| HCS-10323 | California | On file | Passport in the 2023 folder, not packed |
| HCS-10386 | Florida | On file | No papers on FS01 |
| HCS-10422 | Philippines | Active | No papers on FS01 |
| HCS-10431 | California | On file | Medical certificate 2024, name listed, not opened |
| HCS-10498 | California | On file | Passport in the 2023 folder, not packed; Medical certificate 2024, name listed, not opened |
| HCS-10508 | California | Active | Passport in the 2023 folder, not packed |
| HCS-10548 | United Kingdom | Active | Passport in the 2023 folder, not packed |
| HCS-10585 | California | Active | Passport in the 2023 folder, not packed; Drug screen, name listed, not opened |
| HCS-10633 | Oregon | Active | Passport in the 2023 folder, not packed |
| HCS-10718 | California | Active | Passport in the 2023 folder, not packed; Medical certificate 2023, name listed, not opened |
| HCS-10734 | California | Active | No papers on FS01 |
| HCS-10756 | Hawaii | Active | Passport in the 2023 folder, not packed; Medical certificate 2023, name listed, not opened |
| HCS-10784 | California | Active | Passport in the 2023 folder, not packed; Medical certificate 2024, name listed, not opened |
| HCS-10808 | Hawaii | Inactive | Medical certificate 2023, name listed, not opened; Passport in the 2023 folder, not packed |
| HCS-10859 | California | Active | Medical certificate 2023, name listed, not opened |
| HCS-10930 | South Africa | On file | Medical certificate 2023, name listed, not opened |
| HCS-10958 | California | On file | Passport in the 2023 folder, not packed |
| HCS-10963 | Oregon | Active | Passport in the 2023 folder, not packed |
| HCS-10978 | California | Active | Medical certificate 2023, name listed, not opened |
| HCS-11030 | Washington | Active | Passport in the 2023 folder, not packed; Medical certificate 2024, name listed, not opened |
| HCS-11059 | Philippines | Inactive | Passport in the 2023 folder, not packed |
| HCS-11092 | Philippines | Active | Medical certificate 2023, name listed, not opened |
| HCS-11185 | California | On file | Passport in the 2023 folder, not packed; Medical certificate 2023, name listed, not opened; Medical certificate 2024, name listed, not opened |
| HCS-11212 | United Kingdom | Active | Passport in the 2023 folder, not packed |
| HCS-11222 | Hawaii | Active | Passport in the 2023 folder, not packed; Medical certificate 2024, name listed, not opened |
| HCS-11270 | Texas | Active | No papers on FS01 |
| HCS-11299 | California | On file | Medical certificate 2023, name listed, not opened; Passport in the 2023 folder, not packed |
| HCS-11308 | South Africa | Active | Passport in the 2023 folder, not packed |
| HCS-11328 | Philippines | Active | No papers on FS01 |
| HCS-11333 | California | On file | Passport in the 2023 folder, not packed |
| HCS-11414 | Florida | On file | No papers on FS01 |
| HCS-11435 | California | Inactive | Passport in the 2023 folder, not packed; Medical certificate 2024, name listed, not opened |
| HCS-11467 | California | Active | Medical certificate 2023, name listed, not opened |
| HCS-11479 | Massachusetts | Active | Medical certificate 2023, name listed, not opened; Passport in the 2023 folder, not packed |
| HCS-11577 | California | Inactive | Passport in the 2023 folder, not packed |

**Sheet: Paper by paper**

| Every paper taken, and what that rests on |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per file. The last two columns apply to the payroll package only: they show whether the file falls inside the 60% that was sent, if bank forms were packed first, or if W-2s were. |   |   |   |   |   |   |   |   |   |   |   |   |
| Crew number now | Number on the paper | Kind | Folder on FS01 | File name | Size (bytes) | Filed (Pacific) | How sure | Package | Opened or packed (Pacific) | Register doc. no. | In the part sent, if bank forms first | In the part sent, if W-2s first |
| HCS-10011 | HCS-10011 | Passport | D:\\Shares\\CrewDocs\\Passports\\2024 | HCS-10011\_PPT.pdf | 5303137 | 2024-10-09 | Confirmed | Passports, a1.7z, sent Jul 24 | 2026-07-23 22:48 | 22569 |   |   |
| HCS-10012 | HCS-10012 | Bank form | D:\\Shares\\Payroll\\DirectDeposit | HCS-10012\_DD.pdf | 847439 | 2025-09-10 | Probable | Payroll, a2.7z, part-sent Jul 29 | 2026-07-28 22:46 | 23594 | Yes | Yes |
| HCS-10013 | HCS-10013 | Passport | D:\\Shares\\CrewDocs\\Passports\\2026 | HCS-10013\_PPT.pdf | 5895475 | 2026-01-30 | Confirmed | Passports, a1.7z, sent Jul 24 | 2026-07-23 22:48 | 25095 |   |   |
| HCS-10013 | HCS-10013 | 2025 W-2 | D:\\Shares\\Payroll\\W2\\2025 | W2\_2025\_HCS-10013.pdf | 1592434 | 2026-01-22 | Probable | Payroll, a2.7z, part-sent Jul 29 | 2026-07-28 22:46 | 24578 | Yes | Yes |
| HCS-10014 | HCS-10014 | Passport | D:\\Shares\\CrewDocs\\Passports\\2026 | HCS-10014\_PPT.pdf | 4849637 | 2026-06-24 | Confirmed | Passports, a1.7z, sent Jul 24 | 2026-07-23 22:48 | 25757 |   |   |
| HCS-10014 | HCS-10014 | 2025 W-2 | D:\\Shares\\Payroll\\W2\\2025 | W2\_2025\_HCS-10014.pdf | 1271695 | 2026-01-22 | Probable | Payroll, a2.7z, part-sent Jul 29 | 2026-07-28 22:46 | 24968 | Yes | Yes |
| HCS-10015 | HCS-10015 | Medical certificate (ENG1) | D:\\Shares\\Medical\\ENG1\\2025 | HCS-10015\_ENG1.pdf | 2216925 | 2025-02-12 | Confirmed | Medical, copied Jul 17 | 2026-07-17 23:14 | 22886 |   |   |
| HCS-10015 | HCS-10015 | Bank form | D:\\Shares\\Payroll\\DirectDeposit | HCS-10015\_DD.pdf | 1283629 | 2025-07-07 | Probable | Payroll, a2.7z, part-sent Jul 29 | 2026-07-28 22:46 | 23360 | Yes | Yes |
| HCS-10015 | HCS-10015 | 2025 W-2 | D:\\Shares\\Payroll\\W2\\2025 | W2\_2025\_HCS-10015.pdf | 1389959 | 2026-01-22 | Probable | Payroll, a2.7z, part-sent Jul 29 | 2026-07-28 22:46 | 24750 | Yes | Yes |
| HCS-10016 | HCS-10016 | Medical certificate (ENG1) | D:\\Shares\\Medical\\ENG1\\2025 | HCS-10016\_ENG1.pdf | 1447983 | 2025-04-04 | Confirmed | Medical, copied Jul 17 | 2026-07-17 23:14 | 23071 |   |   |
| HCS-10016 | HCS-10016 | Passport | D:\\Shares\\CrewDocs\\Passports\\2025 | HCS-10016\_PPT.pdf | 1037822 | 2025-09-29 | Confirmed | Passports, a1.7z, sent Jul 24 | 2026-07-23 22:48 | 23655 |   |   |
| HCS-10016 | HCS-10016 | Bank form | D:\\Shares\\Payroll\\DirectDeposit | HCS-10016\_DD.pdf | 1113258 | 2022-07-27 | Probable | Payroll, a2.7z, part-sent Jul 29 | 2026-07-28 22:46 | 20567 | Yes | Yes |
| HCS-10017 | HCS-10017 | Passport | D:\\Shares\\CrewDocs\\Passports\\2025 | HCS-10017\_PPT.pdf | 6061940 | 2025-04-28 | Confirmed | Passports, a1.7z, sent Jul 24 | 2026-07-23 22:48 | 23140 |   |   |
| HCS-10017 | HCS-10017 | Bank form | D:\\Shares\\Payroll\\DirectDeposit | HCS-10017\_DD.pdf | 1964714 | 2023-05-05 | Probable | Payroll, a2.7z, part-sent Jul 29 | 2026-07-28 22:46 | 21064 | Yes | Yes |
| HCS-10018 | HCS-10018 | Passport | D:\\Shares\\CrewDocs\\Passports\\2025 | HCS-10018\_PPT.pdf | 3020659 | 2025-07-14 | Confirmed | Passports, a1.7z, sent Jul 24 | 2026-07-23 22:48 | 23379 |   |   |
| HCS-10018 | HCS-10018 | Passport | D:\\Shares\\CrewDocs\\Passports\\2025 | HCS-10018\_PPT\_2.pdf | 2496679 | 2025-02-13 | Confirmed | Passports, a1.7z, sent Jul 24 | 2026-07-23 22:48 | 22887 |   |   |
| HCS-10018 | HCS-10018 | Bank form | D:\\Shares\\Payroll\\DirectDeposit | HCS-10018\_DD.pdf | 1054011 | 2026-03-03 | Probable | Payroll, a2.7z, part-sent Jul 29 | 2026-07-28 22:46 | 25251 | Yes | Yes |
| HCS-10019 | HCS-10019 | Medical certificate (ENG1) | D:\\Shares\\Medical\\ENG1\\2025 | HCS-10019\_ENG1.pdf | 2408752 | 2025-10-27 | Confirmed | Medical, copied Jul 17 | 2026-07-17 23:14 | 23741 |   |   |
| HCS-10019 | HCS-10019 | 2025 W-2 | D:\\Shares\\Payroll\\W2\\2025 | W2\_2025\_HCS-10019.pdf | 1658056 | 2026-01-22 | Probable | Payroll, a2.7z, part-sent Jul 29 | 2026-07-28 22:46 | 24353 | Yes | Yes |
| HCS-10020 | HCS-10020 | Passport | D:\\Shares\\CrewDocs\\Passports\\2025 | HCS-10020\_PPT.pdf | 2756268 | 2025-08-05 | Confirmed | Passports, a1.7z, sent Jul 24 | 2026-07-23 22:48 | 23462 |   |   |
| HCS-10022 | HCS-10022 | Bank form | D:\\Shares\\Payroll\\DirectDeposit | HCS-10022\_DD.pdf | 603736 | 2023-06-05 | Probable | Payroll, a2.7z, part-sent Jul 29 | 2026-07-28 22:46 | 21147 | Yes | Yes |
| HCS-10022 | HCS-10022 | 2025 W-2 | D:\\Shares\\Payroll\\W2\\2025 | W2\_2025\_HCS-10022.pdf | 1628759 | 2026-01-22 | Probable | Payroll, a2.7z, part-sent Jul 29 | 2026-07-28 22:46 | 24801 | Yes | Yes |
| HCS-10023 | HCS-10023 | Medical certificate (ENG1) | D:\\Shares\\Medical\\ENG1\\2026 | HCS-10023\_ENG1.pdf | 3214541 | 2026-06-09 | Confirmed | Medical, copied Jul 17 | 2026-07-17 23:22 | 25688 |   |   |
| HCS-10023 | HCS-10023 | Passport | D:\\Shares\\CrewDocs\\Passports\\2025 | HCS-10023\_PPT.pdf | 2265038 | 2025-07-02 | Confirmed | Passports, a1.7z, sent Jul 24 | 2026-07-23 22:48 | 23337 |   |   |
| HCS-10023 | HCS-10023 | Bank form | D:\\Shares\\Payroll\\DirectDeposit | HCS-10023\_DD.pdf | 891463 | 2026-02-23 | Probable | Payroll, a2.7z, part-sent Jul 29 | 2026-07-28 22:46 | 25196 | Yes | Yes |
| HCS-10023 | HCS-10023 | 2025 W-2 | D:\\Shares\\Payroll\\W2\\2025 | W2\_2025\_HCS-10023.pdf | 1942073 | 2026-01-22 | Probable | Payroll, a2.7z, part-sent Jul 29 | 2026-07-28 22:46 | 24341 | Yes | Yes |
| HCS-10024 | HCS-10024 | Passport | D:\\Shares\\CrewDocs\\Passports\\2024 | HCS-10024\_PPT.pdf | 5432035 | 2024-02-01 | Confirmed | Passports, a1.7z, sent Jul 24 | 2026-07-23 22:48 | 21882 |   |   |
| HCS-10024 | HCS-10024 | Passport | D:\\Shares\\CrewDocs\\Passports\\2024 | HCS-10024\_PPT\_2.pdf | 4779830 | 2024-11-15 | Confirmed | Passports, a1.7z, sent Jul 24 | 2026-07-23 22:48 | 22683 |   |   |
| HCS-10024 | HCS-10024 | Bank form | D:\\Shares\\Payroll\\DirectDeposit | HCS-10024\_DD.pdf | 2712045 | 2022-02-01 | Probable | Payroll, a2.7z, part-sent Jul 29 | 2026-07-28 22:46 | 20433 | Yes | Yes |
| HCS-10025 | HCS-10025 | Bank form | D:\\Shares\\Payroll\\DirectDeposit | HCS-10025\_DD.pdf | 1820628 | 2024-09-02 | Probable | Payroll, a2.7z, part-sent Jul 29 | 2026-07-28 22:46 | 22460 | Yes | Yes |
| HCS-10025 | HCS-10025 | 2025 W-2 | D:\\Shares\\Payroll\\W2\\2025 | W2\_2025\_HCS-10025.pdf | 1976212 | 2026-01-22 | Probable | Payroll, a2.7z, part-sent Jul 29 | 2026-07-28 22:46 | 24128 | Yes | Yes |
| HCS-10027 | HCS-10027 | Passport | D:\\Shares\\CrewDocs\\Passports\\2024 | HCS-10027\_PPT.pdf | 3227957 | 2024-05-15 | Confirmed | Passports, a1.7z, sent Jul 24 | 2026-07-23 22:48 | 22160 |   |   |
| HCS-10028 | HCS-10028 | Medical certificate (ENG1) | D:\\Shares\\Medical\\ENG1\\2025 | HCS-10028\_ENG1.pdf | 3349485 | 2025-03-20 | Confirmed | Medical, copied Jul 17 | 2026-07-17 23:14 | 23021 |   |   |
| HCS-10028 | HCS-10028 | Passport | D:\\Shares\\CrewDocs\\Passports\\2024 | HCS-10028\_PPT.pdf | 2692746 | 2024-11-21 | Confirmed | Passports, a1.7z, sent Jul 24 | 2026-07-23 22:48 | 22698 |   |   |
| HCS-10028 | HCS-10028 | 2025 W-2 | D:\\Shares\\Payroll\\W2\\2025 | W2\_2025\_HCS-10028.pdf | 1799922 | 2026-01-22 | Probable | Payroll, a2.7z, part-sent Jul 29 | 2026-07-28 22:46 | 24053 | Yes | Yes |
| HCS-10029 | HCS-10029 | Passport | D:\\Shares\\CrewDocs\\Passports\\2024 | HCS-10029\_PPT.pdf | 4804389 | 2024-10-31 | Confirmed | Passports, a1.7z, sent Jul 24 | 2026-07-23 22:48 | 22638 |   |   |
| HCS-10029 | HCS-10029 | 2025 W-2 | D:\\Shares\\Payroll\\W2\\2025 | W2\_2025\_HCS-10029.pdf | 1344366 | 2026-01-22 | Probable | Payroll, a2.7z, part-sent Jul 29 | 2026-07-28 22:46 | 24612 | Yes | Yes |
| HCS-10030 | HCS-10030 | Medical certificate (ENG1) | D:\\Shares\\Medical\\ENG1\\2025 | HCS-10030\_ENG1.pdf | 3301055 | 2025-07-24 | Confirmed | Medical, copied Jul 17 | 2026-07-17 23:14 | 23427 |   |   |
| HCS-10030 | HCS-10030 | Bank form | D:\\Shares\\Payroll\\DirectDeposit | HCS-10030\_DD.pdf | 1627060 | 2024-03-11 | Probable | Payroll, a2.7z, part-sent Jul 29 | 2026-07-28 22:46 | 21978 | Yes | Yes |
| HCS-10030 | HCS-10030 | 2025 W-2 | D:\\Shares\\Payroll\\W2\\2025 | W2\_2025\_HCS-10030.pdf | 1374184 | 2026-01-22 | Probable | Payroll, a2.7z, part-sent Jul 29 | 2026-07-28 22:46 | 24134 | Yes | Yes |
| HCS-10031 | HCS-10031 | Medical certificate (ENG1) | D:\\Shares\\Medical\\ENG1\\2025 | HCS-10031\_ENG1.pdf | 1650242 | 2025-02-18 | Confirmed | Medical, copied Jul 17 | 2026-07-17 23:14 | 22906 |   |   |
| HCS-10031 | HCS-10031 | Bank form | D:\\Shares\\Payroll\\DirectDeposit | HCS-10031\_DD.pdf | 1776027 | 2023-05-04 | Probable | Payroll, a2.7z, part-sent Jul 29 | 2026-07-28 22:46 | 21058 | Yes | Yes |
| HCS-10031 | HCS-10031 | 2025 W-2 | D:\\Shares\\Payroll\\W2\\2025 | W2\_2025\_HCS-10031.pdf | 1745147 | 2026-01-22 | Probable | Payroll, a2.7z, part-sent Jul 29 | 2026-07-28 22:46 | 24773 | Yes | Yes |
| HCS-10032 | HCS-10032 | Bank form | D:\\Shares\\Payroll\\DirectDeposit | HCS-10032\_DD.pdf | 1750192 | 2022-06-13 | Probable | Payroll, a2.7z, part-sent Jul 29 | 2026-07-28 22:46 | 20527 | Yes | Yes |
| HCS-10032 | HCS-10032 | 2025 W-2 | D:\\Shares\\Payroll\\W2\\2025 | W2\_2025\_HCS-10032.pdf | 1358669 | 2026-01-22 | Probable | Payroll, a2.7z, part-sent Jul 29 | 2026-07-28 22:46 | 24887 | Yes | Yes |
| HCS-10033 | HCS-10033 | Passport | D:\\Shares\\CrewDocs\\Passports\\2024 | HCS-10033\_PPT.pdf | 2147949 | 2024-01-11 | Confirmed | Passports, a1.7z, sent Jul 24 | 2026-07-23 22:48 | 21809 |   |   |
| HCS-10033 | HCS-10033 | Bank form | D:\\Shares\\Payroll\\DirectDeposit | HCS-10033\_DD.pdf | 2907009 | 2022-04-11 | Probable | Payroll, a2.7z, part-sent Jul 29 | 2026-07-28 22:46 | 20487 | Yes | Yes |
| HCS-10033 | HCS-10033 | 2025 W-2 | D:\\Shares\\Payroll\\W2\\2025 | W2\_2025\_HCS-10033.pdf | 1652917 | 2026-01-22 | Probable | Payroll, a2.7z, part-sent Jul 29 | 2026-07-28 22:46 | 24258 | Yes | Yes |
| HCS-10034 | HCS-10034 | Passport | D:\\Shares\\CrewDocs\\Passports\\2025 | HCS-10034\_PPT.pdf | 1604024 | 2025-10-08 | Confirmed | Passports, a1.7z, sent Jul 24 | 2026-07-23 22:48 | 23681 |   |   |
| HCS-10034 | HCS-10034 | Passport | D:\\Shares\\CrewDocs\\Passports\\2025 | HCS-10034\_PPT\_2.pdf | 5504106 | 2025-10-20 | Confirmed | Passports, a1.7z, sent Jul 24 | 2026-07-23 22:48 | 23711 |   |   |
| HCS-10034 | HCS-10034 | Bank form | D:\\Shares\\Payroll\\DirectDeposit | HCS-10034\_DD.pdf | 832046 | 2026-02-10 | Probable | Payroll, a2.7z, part-sent Jul 29 | 2026-07-28 22:46 | 25144 | Yes | Yes |
| HCS-10034 | HCS-10034 | 2025 W-2 | D:\\Shares\\Payroll\\W2\\2025 | W2\_2025\_HCS-10034.pdf | 1255798 | 2026-01-22 | Probable | Payroll, a2.7z, part-sent Jul 29 | 2026-07-28 22:46 | 24729 | Yes | Yes |
| HCS-10035 | HCS-10035 | Passport | D:\\Shares\\CrewDocs\\Passports\\2025 | HCS-10035\_PPT.pdf | 2225804 | 2025-02-10 | Confirmed | Passports, a1.7z, sent Jul 24 | 2026-07-23 22:48 | 22880 |   |   |
| HCS-10035 | HCS-10035 | Bank form | D:\\Shares\\Payroll\\DirectDeposit | HCS-10035\_DD.pdf | 2023151 | 2026-02-27 | Probable | Payroll, a2.7z, part-sent Jul 29 | 2026-07-28 22:46 | 25237 | Yes | Yes |
| HCS-10035 | HCS-10035 | 2025 W-2 | D:\\Shares\\Payroll\\W2\\2025 | W2\_2025\_HCS-10035.pdf | 1405224 | 2026-01-22 | Probable | Payroll, a2.7z, part-sent Jul 29 | 2026-07-28 22:46 | 24883 | Yes | Yes |
| HCS-10036 | HCS-10036 | Medical certificate (ENG1) | D:\\Shares\\Medical\\ENG1\\2025 | HCS-10036\_ENG1.pdf | 2503403 | 2025-07-04 | Confirmed | Medical, copied Jul 17 | 2026-07-17 23:14 | 23352 |   |   |
| HCS-10036 | HCS-10036 | Passport | D:\\Shares\\CrewDocs\\Passports\\2024 | HCS-10036\_PPT.pdf | 3556967 | 2024-01-31 | Confirmed | Passports, a1.7z, sent Jul 24 | 2026-07-23 22:48 | 21876 |   |   |

… (3,261 more rows in the original file)

**Sheet: Method and checks**

| How the list and timeline were made |   |
|---|---|
| Question | Answer |
| Clock correction | The firewall’s time setting (ntpsync) is off. 143 sign-ins appear in both the firewall log and the DC01 log, and DC01 keeps network time. Across those, the firewall runs fast by 41 min 4 s on July 8, growing steadily to 41 min 37 s on July 31. Each firewall time here is corrected by a straight line … |
| Windows and Microsoft 365 times | Exported in UTC. Seven hours taken off. |
| Which medical certificates | FS01 logged each file that was opened over the network. 596 opens cover 553 different files, 1,329,851,920 bytes. The firewall carried 1,378,391,515 bytes on that connection, 3.6% more, which is normal overhead. They are every ENG1 in the 2025 and 2026 folders at that time. |
| Which passports | The command packed the 2024, 2025 and 2026 folders. Files on disk at that moment come to 3,708,154,590 bytes in 919 files. The package was 3,708,210,912 bytes, 61 bytes more per file. That fits only if the nine passports removed on July 27 are in it and the eleven removed on May 12 are not. |
| Was the passport package received in full | The firewall counted 3,823,907,092 bytes out, 3.12% more than the package. The job was a “move”, which deletes its copy only after the far end has it, and the copy is gone. |
| Which payroll papers | The command packed every bank form and every 2025 W-2: 1,846 files, 2,840,188,579 bytes. The package was 2,840,297,760 bytes. The firewall counted 1,757,331,111 bytes out. Less the same 3.12%, that is 1,704,161,279 bytes, or 60.0% of the package. |
| Why payroll is “probable” | The logs do not show the order of papers inside the package. If bank forms went first, 1,134 papers were sent: all 999 bank forms and W-2s up to HCS-10253. If W-2s went first, 1,075 were sent: all 847 W-2s and bank forms up to HCS-10370. Both assume files go in name order within a folder. Every one … |
| Could part of a package be read | The papers were stored without compression and locked with a password the intruder chose. The package’s index is at the end and was not sent, so it will not simply open. Someone with the password and some skill could probably still recover the papers in the part they have. |
| How to settle it | Kettner starred out the password in the PowerShell export. The original log on FS01 still has it. With that and a forensic copy of a2.7z, the order can be read and the 60% point marked. The “probable” entries then become yes or no. |
| Old and new crew numbers | 34 crew have been re-registered. Their papers were counted under the number the register says they are now filed under, so each person appears once. Older numbers found on taken papers are in column B of the crew list. |
| The 205 GB figure in Kettner’s notes | The firewall writes a running total every two minutes. Adding the lines together counts the same data again and again and gives 205 GB. The last total on that connection, 1.76 GB, is the true figure. |
| Evidence received | The eight files with SHA-256 values in Kettner’s notes all match. The register, the system list, the test paperwork and the notes themselves came without values to check against. |
| What was not available | Firewall entries before July 1 and for staff PCs. DC01 before the evening of July 7. FS01 Security before July 12. Microsoft 365 sign-ins before July 20. Anything at all from SYNC01 or PAY01. The C: file table had been cut down by Kettner. |
| One thing to confirm | A job called DiskSpaceReport was added on FS01 on July 21 at 9:48 AM by hcsadmin. It looks like ordinary Kettner work and no intruder was connected then. Lauren should confirm it is hers. |
