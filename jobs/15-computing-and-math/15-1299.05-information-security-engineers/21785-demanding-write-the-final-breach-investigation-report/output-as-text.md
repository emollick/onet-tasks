# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## INC-2026-0422\_Final\_Investigation\_Report.docx

[Open the file](output/INC-2026-0422_Final_Investigation_Report.docx) · Word document, 132 KB

Confidential. INC-2026-0422. Twelve Mile Owner Services, LLC. May 11, 2026. Gulf Meridian claim GMS-CY-26-03381.

| **This is not over.** On May 6, the last day our records cover, the intruder still had a working connection from inside our network, through the print server. We thought we had shut them out on April 22. The print server has to come off the network today. |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

##### What happened

At 9:40 AM on Tuesday, April 14, someone outside the company signed in to our remote access system with an Owner Relations employee's user name and password. By early the next morning they controlled our document imaging server and had used it to get at the stored form of every employee's network password. They then set up their own remote control on that server and on the print server.

They copied owner records out on the nights of April 15, 16 and 18. On April 22 we took the imaging server off the network and changed two passwords. We did not find the print server.

The phishing email was not how they got in. The employee did open it, but the intruder had already been signed in for 12 minutes. We do not know how they got her password.

##### What was taken

| **Records**                                                | **Taken?**                                                                                                                                                                 |
|------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Direct deposit forms, W-9 forms and 2025 tax forms (1099s) | **Yes.** 4,538 people. Full Social Security numbers for 3,317 of them and bank account details for 2,229 (1,603 had both).                                                 |
| Signed division orders                                     | **Part of them.** About 38 percent left and we cannot tell which. Up to 993 more people if it was all of them.                                                             |
| Employee personnel files                                   | **No sign that they left.** The intruder opened the folder and packed up files on 231 employees, but that package was still on our server when we took it off the network. |

Five of our six clients are confirmed affected. One of them, Cypress Mill, has not been told. Nor has the sixth, Logansport, whose division orders may have been taken.

##### Where we stand

- **We had a warning on April 15.** Our monitoring flagged the intruder's remote control software at 1:29 AM. It was closed as harmless at 8:12 AM that day. The owner records left after that.

- **What we told the insurer on April 24 needs correcting** on all five points (section 3).

- **Needed from management now:** agreement to take the print server down today and reset every password in the company this week, and a decision on notices to Cypress Mill and Logansport by May 13 and 14 (sections 1 and 8).

**Contents**

1\. What has to be done now 3

2\. Answers to Gulf Meridian's questions 3

3\. The first notice, statement by statement 4

4\. How the intruder got in 5

5\. Systems and accounts 6

6\. What data left 6

7\. Who is affected 8

8\. Client notices: terms and dates 9

9\. First signs of the intrusion 10

10\. Is it over? 10

11\. What we did not have or did not examine 11

Appendix A. Evidence and file checks 12

Appendix B. Correcting the VPN clock 12

Appendix C. Key timeline 13

Appendix D. What to look for: addresses, files and services 15

Appendix E. People by client and state 15

Appendix F. Where this report differs from earlier records 16

##### How to read this report

**Times** are US Central. Logs kept in UTC have been converted. The VPN log ran about 37 minutes fast and has been corrected (Appendix B).

**Evidence** is cited by its register number and line, for example \[E-05 line 3928\]. Line 1 is the first line of the export. Appendix A lists the files. The workbook that goes with this report holds the full timeline, the data arithmetic and the counts.

**Certainty.** "Established" means an export records it directly. "Inferred" means we concluded it from established facts. "Reported" means someone told us and no log confirms it. Where we do not know, we say so.

**The evidence ends** on May 6 at 17:30 for the firewall, April 30 for the VPN, April 29 for the domain controller and HarrierXDR, and April 22 for the TM-APP02 disk. Nothing here describes the network after those dates.

#### 1. What has to be done now

These follow from what the evidence shows, and the order matters. If passwords are reset while TM-PRN01 is still connected, the intruder may be able to take the new ones too.

|     | **Action**                                                                                                                                                                                                                                                                                                                              | **Why**                                                                                                                                                                                                                                            | **By**                        |
|-----|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------|
| 1   | **Take TM-PRN01 off the network. Leave it switched on** and copy its memory and disk before anyone cleans it.                                                                                                                                                                                                                           | It runs the intruder's software and was in contact with them on May 6 \[E-05 line 10215\]. It is the only place that software can now be recovered. The copy on TM-APP02 was deleted.                                                              | Today                         |
| 2   | **Block 203.0.113.145** in both directions. Search the live firewall log, all networks, for it and for the other three intruder addresses.                                                                                                                                                                                              | It was not among the addresses blocked on April 22 \[E-02, Apr 22 08:10\]. Our firewall export leaves out most of the staff network.                                                                                                               | Today                         |
| 3   | **Ask for and keep the records we do not have:** Microsoft 365 sign-in and audit logs, TM-DC02 security log, TM-DC01 log since April 29, VPN log since April 30, full firewall log.                                                                                                                                                     | These logs overwrite themselves. Microsoft sign-in logs are often kept for only 30 days, depending on the licence. If that applies here, April 14 is lost about May 14.                                                                            | Today                         |
| 4   | **Treat every domain password as stolen.** Once 1 and 2 are done: reset the krbtgt account twice, then all administrator and service accounts (including svc_backup, the Entra Connect sync account and the new ImageKeep account), then all 210 staff. Sign everyone out of Microsoft 365. Keep the VPN closed until this is finished. | The intruder used directory replication, which gives up the password hash of every account (section 5). Only two accounts have been reset. Entra Connect copies the same passwords to Microsoft 365. The VPN asks for a password and nothing else. | Start today, finish this week |
| 5   | **Check every server** for the files and services in Appendix D. Start with TM-DC02 and TM-WSUS01.                                                                                                                                                                                                                                      | The intruder held Domain Admin rights for a week. Those two servers have no events in the HarrierXDR export.                                                                                                                                       | This week                     |
| 6   | **Change any password stored on TM-APP02 or in files on the Public share,** including whatever ImageKeep uses to send lockbox files to the bank.                                                                                                                                                                                        | The intruder had full control of TM-APP02 and searched the Public share for stored passwords \[E-06 line 1796\].                                                                                                                                   | This week                     |
| 7   | **Confirm every owner request to change bank details** by calling a number already on file.                                                                                                                                                                                                                                             | The stolen forms hold enough to pose as an owner.                                                                                                                                                                                                  | Today                         |
| 8   | **Decide on notices to Cypress Mill and Logansport.**                                                                                                                                                                                                                                                                                   | Their contract periods may already be running (section 8).                                                                                                                                                                                         | May 13 and 14                 |

#### 2. Answers to Gulf Meridian's questions

These answer the numbered questions in the letter of May 7, 2026 \[E-10\].

| **Question**                                 | **Answer**                                                                                                                                                                                                                                                                                                               | **Section** |
|----------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------|
| 1\. First unauthorized access, and the basis | **April 14, 2026, 09:40:02.** The firewall, the domain controller and the VPN log all record it. It is the earliest access in the evidence. VPN and firewall records go back to April 1 and the domain controller log to April 8, so we cannot speak for earlier dates. Failed password guessing ran from April 9 to 11. | 4           |
| 2\. How access was obtained                  | **Established:** a VPN sign-in with the correct password for account tm0231. The VPN asked for nothing else. **Not known:** how the intruder got the password. The April 14 phishing email was not the source of the first sign-in, because it was delivered and opened afterward.                                       | 4           |
| 3\. Systems and accounts                     | **Controlled:** TM-APP02 and TM-PRN01. **Used:** TM-RDS01. **Files read:** TM-FS01. **Password data obtained from:** TM-DC01. **Accounts used:** tm0231 and svc_docimg, a Domain Admin. Every domain account should be treated as exposed.                                                                               | 5           |
| 4\. What data left, by what route            | Direct deposit forms and W-9 PDFs, by SSH to 198.51.100.23. 2025 1099s, through the VPN to the intruder's computer (inferred). About 38 percent of the division orders archive, by SSH. **Uncertain:** which division orders, the contents of one locked file, and 4.1 MB sent from TM-PRN01 on May 2.                   | 6           |
| 5\. People affected                          | **4,538 people confirmed,** by state and client in section 7. Up to 993 more if all the division orders left. Files on 231 employees were read and packed but did not leave as a package.                                                                                                                                | 7           |
| 6\. First indication                         | **April 15, 2026, 01:29:03,** when HarrierXDR raised a Medium alert on the AnyDesk installation. An analyst closed it as benign at 08:12:40.                                                                                                                                                                             | 9           |
| 7\. Is it over?                              | **No.** TM-PRN01 was still connecting to the intruder's address at 15:22:38 on May 6, 2026. The firewall export ends at 17:30 that day.                                                                                                                                                                                  | 10          |
| 8\. Evidence not available or not examined   | Microsoft 365 logs, the TM-DC02 log, and disk or memory copies of five servers, among others.                                                                                                                                                                                                                            | 11          |

#### 3. The first notice, statement by statement

| **First notice, April 24**                                                                                                  | **Position**       | **Correction**                                                                                                                                                                                                                            |
|-----------------------------------------------------------------------------------------------------------------------------|--------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| \(a\) An employee opened a phishing email on April 14 and the intruder used the password she entered to connect to the VPN. | **Partly correct** | The email was opened on April 14 at 09:52:31. The intruder had connected at 09:40:02, before the email arrived at 09:44. The password she entered cannot have been used for that connection.                                              |
| \(b\) The Insured first became aware on April 22.                                                                           | **Incorrect**      | Our monitoring raised an alert on April 15 at 01:29:03 and an analyst reviewed it that morning. April 22 is when we recognized it as an intrusion.                                                                                        |
| \(c\) The intrusion was contained on April 22.                                                                              | **Incorrect**      | The VPN and AnyDesk access used until then was cut off. TM-PRN01 was not found and stayed in contact with the intruder until at least May 6.                                                                                              |
| \(d\) Direct deposit and W-9 information for about 1,500 royalty owners was taken. Data of other kinds was not.             | **Incorrect**      | 4,538 people, not about 1,500. 2025 1099 forms were also taken, and part of the division orders.                                                                                                                                          |
| \(e\) Domain controllers were not affected.                                                                                 | **Incorrect**      | TM-DC01 answered a directory replication request from the intruder on April 15 at 01:12:07, which gives up every account's password hash. We have no record that the intruder signed in to a domain controller. TM-DC02 was not examined. |

#### 4. How the intruder got in

##### The first sign-in came before the phishing email

Five separate records fix the order of events on the morning of April 14.

| **Central time** | **Event**                                                                                                              | **Evidence**                              |
|------------------|------------------------------------------------------------------------------------------------------------------------|-------------------------------------------|
| 09:28:44         | The account holder's desktop, TM-WS0231, is locked                                                                     | E-06 line 1608                            |
| **09:40:02**     | **VPN session opens from 203.0.113.61**                                                                                | E-05 line 3928                            |
| 09:40:03         | TM-DC01 accepts the tm0231 password for the VPN. The VPN log shows computer name WIN-9KQ2TF. Staff device is TM-LT0231 | E-04 line 2621; E-03 line 1245, corrected |
| 09:42:51         | Remote desktop sign-in to TM-RDS01 from the intruder's VPN address, 10.20.90.114                                       | E-06 line 1613                            |
| **09:44:09**     | **Phishing email reaches our mail relay**                                                                              | E-11, second Received header              |
| 09:49:51         | The account holder's desktop is unlocked                                                                               | E-06 line 1617                            |
| **09:52:31**     | **The link in the email is opened on TM-WS0231**                                                                       | E-06 line 1619; E-05 line 3933            |
| 09:53:22         | 2,644 bytes are sent to the same site, which fits a password being submitted (inferred)                                | E-05 line 3934                            |

In its raw form the VPN log puts the sign-in at 10:17:00, after the email. That clock was 2,217 seconds fast (Appendix B). The account holder told us she was in a 9:30 meeting, then opened the email and entered her password "a bit before ten" \[E-02, Apr 22 08:55\]. The logs agree with her.

##### What is established, inferred and not known

- **Established.** The intruder signed in to the VPN six times as tm0231 between April 14 and 21, each time with the correct password, from 203.0.113.61 and computer WIN-9KQ2TF \[E-03 lines 1245 to 1800\]. The VPN did not ask for a second factor \[E-00, Accounts\].

- **Inferred.** The phishing site probably captured the password as well. It was the same password, so the five later sign-ins cannot show whether that mattered.

- **Not known: where the password came from.** The account holder does not remember using it anywhere else \[E-02, Apr 22 08:55\].

From April 9 to 11, seven addresses made 324 failed VPN sign-ins, trying 162 user names twice each \[E-05 lines 2222 to 3151\]. Two were against tm0231, and both failed \[E-04 lines 1030, 1635\]. None of the seven addresses ever succeeded. We cannot connect this guessing to the intruder, nor rule it out. The same password also opens Microsoft 365, and a guess made there would show only in logs we do not have.

##### From one employee account to full control

On the evening of April 14 the intruder searched the Public share for files containing passwords, opened an old ImageKeep batch file, and eight minutes later started a command window as svc_docimg \[E-06 lines 1796, 1800, 1802\]. We infer the password was in that file. svc_docimg had been a Domain Admin since 2021 \[E-00, Accounts\]. At 22:58:04 they used it to sign in to TM-APP02 \[E-06 line 1803\].

#### 5. Systems and accounts

[TABLE]

##### Why every password has to be treated as stolen

Domain controllers copy account data to each other by replication. An account with enough rights can ask for the same copy, including the password hash of every account. A hash is a scrambled form of the password that can be cracked, or often used as it is.

Entra Connect does this every half hour for password sync, and those events are normal. The three events on April 15 are not. They were made by svc_docimg, from TM-APP02, nine seconds after the intruder ran a program called upd.exe \[E-06 line 1822\]. It is the only time that account did so in the log, which runs from April 8 to 29. The log shows that the right was used, not how much was copied. We assume all of it.

That includes krbtgt, the account that underpins every sign-in to the domain. Its password was last set in 2021 \[E-00, Accounts\]. Whoever holds its hash can create working sign-ins for any user until it has been reset twice. We have no evidence of that being done, and our exports might not show it.

| **Account**                                                                                                | **Exposure**                                | **Status**                                                                             |
|------------------------------------------------------------------------------------------------------------|---------------------------------------------|----------------------------------------------------------------------------------------|
| tm0231 (Owner Relations employee)                                                                          | Used by the intruder April 14 to 21         | Disabled April 22 \[E-04 line 5617\]. Re-enabled April 24 with a new password \[E-00\] |
| svc_docimg (ImageKeep, Domain Admin)                                                                       | Used by the intruder April 14 to 22         | Disabled April 22 \[E-04 line 5618\]. Deleted April 30 \[E-02\]                        |
| All other domain accounts, including krbtgt, administrators, svc_backup and the Entra Connect sync account | Password hashes exposed April 15 (inferred) | **Not reset** in any record we have                                                    |

#### 6. What data left

On TM-APP02 the intruder packed five folders from TM-FS01 into password-protected archives with a renamed copy of 7-Zip, and gave them names that look like Windows updates. We compared the size of each archive \[E-08\] with the traffic that left \[E-05\].

Table 1. The five archives

[TABLE]

##### What was inside wsus_01 and wsus_02

Each transfer is 2.9 percent larger than its archive, which is normal for SSH. Two kinds of file in those folders today were **not** taken. The command for W9_TIN left out .tif images, 1,950 older scans \[E-06 line 2118\]. And 132 files were added after the folders were packed. The archive sizes bear this out: with those files left out, each archive is about 95 percent of the size of the files that went into it, in line with the other three. With the .tif images in, wsus_02 would be 23 percent (workbook, Folder check). 559 people appear only in those images and in none of the archives we count as taken.

##### wsus_04: the 1099 forms left by a different route

Nothing went to 198.51.100.23 that night. The VPN shows what happened instead:

- The archive was finished at 23:05:17 on April 18 \[E-08 line 224\].

- At 23:07:33 the intruder opened "C on tsclient" on TM-APP02 \[E-08 line 225\]. That is how a remote desktop session shows the C: drive of the computer at the other end, which was theirs.

- That VPN session sent them 1,538 MB, or 22 MB a minute \[E-03 line 1630\]. Their other five sessions ran at 0.5 to 1.2 MB a minute. The firewall count agrees \[E-05 line 5340\].

- Take away one copy of the archive and 89 MB is left, about what screen traffic and overhead would add.

- They deleted the archive at 23:49:17 and disconnected at 23:54 \[E-06 line 2848\].

No log records the copy itself, so this is inferred. We know of no other explanation and have counted these forms as taken.

##### Where the position is uncertain

**Division orders (wsus_03).** About 3.4 GB of the 8.8 GB archive left. We cannot tell which files that covers. A cut-off archive will not open in the ordinary way, but the intruder set its password and the contents are stored in sequence, so a skilled person may recover the part they have. We recommend treating every division order as possibly taken.

**A locked file.** The 1099 folder held KGP_TY2025_ExtAcct_transfer.zip, 48 MB, encrypted \[E-09, Exceptions\]. It was taken inside wsus_04. The index vendor did not have the password and could not open it. Its name suggests account data for Keachi owners. Keachi or whoever made it should be asked today what it holds.

**Red Chute 1099 file.** On April 29 the only tax upload file for Red Chute was a corrected one made on April 24, after the theft \[E-09, file F19345\]. Last year's folder had four originals. If originals for 2025 were there on April 18, the 324 Red Chute people now counted with only the last four digits had their full numbers taken.

**May 2 session.** TM-PRN01 sent the intruder 4.1 MB and received 17.6 MB in a 47-minute session \[E-05 line 9075\]. It is encrypted and we do not know the contents. It is too small for another of these archives but large enough for documents.

**Viewing on screen.** We cannot say which files the intruder looked at without copying them. Screen traffic leaves no record of content.

##### Why we say the HR files did not leave

wsus_05 was finished at 23:34:52 on April 21 and is on the disk copy taken from TM-APP02 on April 22 \[E-08 line 239\]. It is 598 MB. The notes record that it was opened and held 462 files, matching the folder (reported) \[E-01\]. The VPN session that night carried 39 MB in all, AnyDesk carried under 3 MB before isolation, and everything TM-PRN01 sent up to May 6 comes to 4.6 MB. No other server sent data to an address we cannot account for (workbook, Destinations). The files were still read by the intruder.

#### 7. Who is affected

A "person" here is a subject whose tax number is a Social Security number (SSN): 4,416 individuals, and 122 trusts and estates that report under a person's SSN. Each is counted once, however many owner records they hold. A further 757 companies, trusts and estates with their own tax number (EIN) are counted apart.

Table 2. Confirmed people, by what was exposed

| **Group** | **What was exposed**                                            | **People** |
|-----------|-----------------------------------------------------------------|------------|
| A         | Full SSN **and** full bank account (routing and account number) | 1,603      |
| B         | Full SSN, no bank account                                       | 1,714      |
| C         | Full bank account. SSN cut to four digits, or not shown         | 626        |
| D         | Last four digits of SSN only, on 1099 recipient copies          | 595        |
| **Total** |                                                                 | **4,538**  |

The index records only tax numbers and bank details. These forms normally also show a name and address, and 1099s show the amount paid. Assume those were exposed too.

Table 3. People by client

| **Client**          | **Confirmed people** | **A: SSN and bank** | **B: SSN** | **C: bank** | **D: last four** | **Possible more, division orders** |
|---------------------|----------------------|---------------------|------------|-------------|------------------|------------------------------------|
| Bodcau Ridge (BRO)  | 1,058                | 560                 | 273        | 225         | 0                | 363                                |
| Sabine Fork (SFE)   | 1,271                | 454                 | 199        | 195         | 423              | 94                                 |
| Red Chute (RCX)     | 853                  | 292                 | 130        | 137         | 294              | 70                                 |
| Keachi (KGP)        | 662                  | 330                 | 176        | 156         | 0                | 194                                |
| Cypress Mill (CMR)  | 1,060                | 0                   | 1,060      | 0           | 0                | 0                                  |
| Logansport (LPM)    | 0                    | 0                   | 0          | 0           | 0                | 519                                |
| **Distinct people** | **4,538**            | **1,603**           | **1,714**  | **626**     | **595**          | **993**                            |

Client rows add up to 4,904, more than the 4,538 distinct people, because some people are owners with more than one client. The client rows use only that client's own records. Direct deposit and W-9 forms came from Bodcau Ridge, Sabine Fork, Red Chute and Keachi. The 1099 forms came from Sabine Fork, Red Chute and Cypress Mill, and only Cypress Mill's show full SSNs.

Table 4. People by state

| **State of residence** | **Confirmed people** | **A: SSN and bank** | **B: SSN** | **C: bank** | **D: last four** | **Possible more, division orders** | **Employees, not sent** |
|------------------------|----------------------|---------------------|------------|-------------|------------------|------------------------------------|-------------------------|
| Louisiana              | 1,889                | 777                 | 552        | 304         | 256              | 591                                | 220                     |
| Texas                  | 1,646                | 524                 | 686        | 199         | 237              | 250                                | 11                      |
| Oklahoma               | 346                  | 78                  | 226        | 18          | 24               | 26                                 | 0                       |
| Arkansas               | 249                  | 104                 | 53         | 52          | 40               | 66                                 | 0                       |
| Colorado               | 144                  | 36                  | 80         | 14          | 14               | 11                                 | 0                       |
| New Mexico             | 105                  | 10                  | 90         | 2           | 3                | 4                                  | 0                       |
| Mississippi            | 85                   | 36                  | 15         | 22          | 12               | 23                                 | 0                       |
| Florida                | 40                   | 21                  | 7          | 8           | 4                | 11                                 | 0                       |
| California             | 34                   | 17                  | 5          | 7           | 5                | 11                                 | 0                       |
| **Total**              | **4,538**            | **1,603**           | **1,714**  | **626**     | **595**          | **993**                            | **231**                 |

**If all the division orders left,** the total would be 5,531 people. Of the 993 added, 575 would have a full SSN exposed. A further 301 people already counted in groups C and D would have a full SSN exposed as well. Logansport has 519 people in those files, 295 of them with a full SSN. 99 of the 519 are already counted through another client.

**Employees.** The 231 employees were exposed on I-9 and W-4 forms, with full SSNs. There are more of them than the 210 current staff, so the folder probably includes people who have left.

**What could move these counts.** The index is of the folders as they stood on April 29, and 15 owner files in the confirmed archives could not be read, which could add about 15 people. The locked Keachi file could add more. Appendix E gives client by state.

#### 8. Client notices: terms and dates

The terms are from the evidence register \[E-00, Clients\] and the notices sent are from the ticket \[E-02, May 1 10:00\]. Dates in the last column are arithmetic only. Which event counts as discovery, suspicion or confirmation is for the General Counsel to decide.

| **Client**   | **Data**  | **Contract term**                                           | **Notice sent** | **Dates from the record**                                                                                |
|--------------|-----------|-------------------------------------------------------------|-----------------|----------------------------------------------------------------------------------------------------------|
| Cypress Mill | Confirmed | 48 hours after discovery                                    | **None**        | From April 22, 07:05: April 24. From this report: **May 13**                                             |
| Logansport   | Possible  | 72 hours after we reasonably suspect their data is involved | **None**        | From this report: **May 14**                                                                             |
| Sabine Fork  | Confirmed | 48 hours after discovery                                    | May 1           | From April 22, 07:05: April 24                                                                           |
| Keachi       | Confirmed | 5 business days after discovery                             | May 1           | From April 22: April 29                                                                                  |
| Bodcau Ridge | Confirmed | 72 hours after we confirm their data is involved            | May 1           | Confirmation date not recorded. First notice to the insurer was April 24, 15:05. Plus 72 hours: April 27 |
| Red Chute    | Confirmed | Without unreasonable delay                                  | May 1           | No fixed period                                                                                          |

If the April 15 alert is taken as discovery, dates counted from April 22 move about a week earlier. We have not seen the May 1 holding notices. If they described only direct deposit and W-9 data, Sabine Fork and Red Chute need to be told about the 1099s, and all four about the division orders. No owner had been written to as of May 1 \[E-02\]. Notice periods under state law are not covered here.

#### 9. First signs of the intrusion

| **Central time**                  | **Sign**                                                                                           | **What was done**                                                                                                                                                                |
|-----------------------------------|----------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| April 9, 01:14 to April 11, 00:53 | 324 failed VPN sign-ins from seven addresses \[E-05 lines 2222 to 3151\]                           | Nothing. No alert was raised \[E-07\]. Not shown to be the same intruder                                                                                                         |
| **April 15, 01:29:03**            | **HarrierXDR Medium alert HX-20917, "Remote access tool installed as service", TM-APP02** \[E-07\] | **Closed as benign at 08:12:40:** "AnyDesk = ImageKeep vendor support." On April 22 the ImageKeep contact said AnyDesk had never been used on that server \[E-02, Apr 22 10:20\] |
| April 15, time not recorded       | The account holder tells her supervisor about the phishing email (reported) \[E-02, Apr 22 08:55\] | Not logged                                                                                                                                                                       |
| April 21, 23:33:12                | HarrierXDR High alert HX-20958, 462 HR files read \[E-07\]                                         | No overnight cover. Seen April 22, 07:05 \[E-02\]                                                                                                                                |

The first indication to a system acting for the company was the alert of April 15 at 01:29:03. The first person to see it did so by 08:12:40 that day. Every transfer of owner data in section 6 took place after that. The analyst who closed the alert later ran this investigation, and his notes do not mention the closure. It is in the alert export.

#### 10. Is it over?

**No. The evidence shows an active connection up to May 6, 2026 at 15:22:38** \[E-05 line 10215\]. It does not show that it stopped then. The export ends about two hours later, before the next connection would have been due.

(picture: Chart of intruder activity from April 9 to May 6, 2026. VPN, AnyDesk and data transfers stop by April 22. TM-PRN01 keeps connecting to the intruder until the records end on May 6.)

Figure 1. Intruder activity before and after April 22. Sources: E-03, E-05, E-06, E-08

- **TM-PRN01** made no outbound connection from April 1 until the intruder started their service on April 15. Since then it has connected to 203.0.113.145 and nothing else, 131 times, about every four hours. 87 of those came after the April 22 blocks \[E-05\].

- **On May 2, from 02:11:47,** one session ran for 47 minutes with 17.6 MB coming in. That looks like someone working, not an automatic check-in (inferred).

- **Why it was missed.** TM-PRN01 runs Windows Server 2012 R2, which the HarrierXDR sensor does not support \[E-00, Hosts\]. "No detections" there meant nothing was looking. The commands that set up the service were recorded, on TM-APP02.

- **What did stop.** The last VPN session ended April 21 at 23:57. 203.0.113.61 tried again on the night of April 22 and was blocked \[E-05 lines 6537, 6538, 6554\]. AnyDesk traffic ended when TM-APP02 was isolated.


… (the rest is in the original file)

## INC-2026-0422\_Supporting\_Workbook.xlsx

[Open the file](output/INC-2026-0422_Supporting_Workbook.xlsx) · Excel workbook, 764 KB

**Sheet: Read me**

| INC-2026-0422 supporting workbook |   |
|---|---|
| Confidential. Twelve Mile Owner Services, LLC. Supports the final investigation report dated May 11, 2026. Claim GMS-CY-26-03381. |   |
| Sheet | What it holds |
| Timeline | One timeline in Central time. Each row gives the source file, the line or record in it, and the time as first recorded. |
| Clock check | Why 2,217 to 2,228 seconds are taken off the VPN log times. |
| Outbound data | Each archive matched to the traffic that carried it, with the arithmetic. |
| VPN sessions | The six intruder VPN sessions, and why the Apr 18 session carried the 1099 archive. |
| Folder check | Archive sizes against the folders they were made from. Supports which files were in each archive. |
| Destinations | Every outside address the servers connected to in the firewall export, and what it is. |
| TM-PRN01 | All 131 connections from TM-PRN01 to 203.0.113.145. |
| By state | People counts by state of residence. |
| By client | People counts by client. |
| Client by state | The two together. |
| Client notices | Client notice terms and the dates they could run from. |
| Files not read | 27 files the index vendor could not read, plus files left out of the counts. |
| People | One row per person or entity. Record references only, no names. The state counts are formulas on this sheet. |
| People by client | One row per person or entity per client. The client counts are formulas on this sheet. |
| How the people counts were made |   |
| Unit | One person is one subject\_key in E-09. The index vendor matched these on tax number, or on name and address where only four digits show. Owner references are not people: one person can hold several. |
| Person | A subject whose tax number is a Social Security number (SSN). That is every Individual, plus trusts and estates that report under a person's SSN. Subjects with an EIN (companies, most trusts and estates) are counted apart as entities. |
| Confirmed taken | The person appears in at least one file that was inside wsus\_01, wsus\_02 or wsus\_04. |
| Inside an archive | The file is in the folder that was packed, its created time is before the packing command ran, and it is not a .tif in W9\_TIN (the command left those out). |
| Possible | The person appears in the DivisionOrders folder (wsus\_03, partly sent) and is not in the confirmed group. |
| HR | Employees in HR\\Personnel (wsus\_05). Read and packed by the intruder. The archive was not sent. |
| Data groups | A: full SSN and full bank account.  B: full SSN, no bank account.  C: full bank account, SSN cut to four digits or absent.  D: SSN cut to four digits only. The groups do not overlap. |
| Limits | The index was made from a copy taken Apr 29, 2026. A file deleted or replaced between the theft and Apr 29 would not show as it was when taken. 16 files inside the confirmed archives could not be read (see Files not read). |
| Line numbers | Line 1 is the first line of the export, including the header row in the CSV files. |
| Status words | Established: recorded directly in an export. Inferred: our conclusion from established facts. Reported: someone's account, not checked against a log. |
| Evidence references | E-01 notes, E-02 ticket, E-03 VPN log, E-04 domain controller log, E-05 firewall, E-06 HarrierXDR events, E-07 HarrierXDR alerts, E-08 TM-APP02 disk extract, E-09 data index, E-10 carrier letter, E-11 phishing email. E-00 is the evidence register. |

**Sheet: Timeline**

| Timeline, Central time |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| All times are US Central (CDT, UTC minus 5). Shaded rows are the turning points. VPN log times are corrected, see Clock check. Firewall and VPN rows show the start of a session unless stated. |   |   |   |   |   |   |   |   |   |   |
| # | Central time | Phase | Host | Account | What happened | Status | Source | Line or record | Time as first recorded | Conversion |
| 1 | 2026-04-09 01:14 | Password guessing | vpn01 | many | First of 324 failed VPN sign-ins from seven addresses (198.51.100.140 to .146), trying user names tm0100 to tm0261 in order, twice each | Established | E-05 | line 2222 | 2026-04-09 01:14:07 | Central, as logged |
| 2 | 2026-04-09 20:33 | Password guessing | TM-DC01 | tm0231 | First failed guess against tm0231 (VPN log: from 198.51.100.140) | Established | E-04 | line 1030 | 2026-04-09 20:33:20 | Central, as logged |
| 3 | 2026-04-10 20:30 | Password guessing | TM-DC01 | tm0231 | Second failed guess against tm0231 (VPN log: from 198.51.100.141) | Established | E-04 | line 1635 | 2026-04-10 20:30:47 | Central, as logged |
| 4 | 2026-04-11 00:53 | Password guessing | vpn01 | many | Last of the 324 failed sign-ins. None of the seven addresses ever signed in | Established | E-05 | line 3151 | 2026-04-11 00:53:42 | Central, as logged |
| 5 | 2026-04-14 09:28 | Initial access | TM-WS0231 | tm0231 | Account holder's desktop locked | Established | E-06 | line 1608 | 2026-04-14T14:28:44.629Z | UTC minus 5 h |
| 6 | 2026-04-14 09:40 | Initial access | vpn01 | tm0231 | First confirmed unauthorized access. VPN session opens from 203.0.113.61 | Established | E-05 | line 3928 | 2026-04-14 09:40:02 | Central, as logged |
| 7 | 2026-04-14 09:40 | Initial access | TM-DC01 | tm0231 | Domain controller accepts the tm0231 password, request from the VPN appliance | Established | E-04 | line 2621 | 2026-04-14 09:40:03 | Central, as logged |
| 8 | 2026-04-14 09:40 | Initial access | vpn01 | tm0231 | Same sign-in in the VPN log: 203.0.113.61, computer name WIN-9KQ2TF (staff device is TM-LT0231) | Established | E-03 | line 1245 | 2026-04-14 10:17:00 | Device clock minus 2217 s |
| 9 | 2026-04-14 09:42 | Initial access | TM-RDS01 | tm0231 | Remote desktop sign-in from the intruder's VPN address 10.20.90.114 | Established | E-06 | line 1613 | 2026-04-14T14:42:51.286Z | UTC minus 5 h |
| 10 | 2026-04-14 09:44 | Phishing email | TM-WSUS01 | tm0231 mailbox | Phishing email "Action required: owner portal password expiry" reaches the mail relay | Established | E-11 | second Received header | Tue, 14 Apr 2026 14:44:09 +0000 | UTC minus 5 h |
| 11 | 2026-04-14 09:44 | Initial access | TM-RDS01 | tm0231 | Checks the account's rights (whoami /all) | Established | E-06 | line 1614 | 2026-04-14T14:44:10.757Z | UTC minus 5 h |
| 12 | 2026-04-14 09:45 | Initial access | TM-RDS01 | tm0231 | Lists Domain Admins | Established | E-06 | line 1615 | 2026-04-14T14:45:02.430Z | UTC minus 5 h |
| 13 | 2026-04-14 09:46 | Initial access | TM-RDS01 | tm0231 | Lists domain controllers | Established | E-06 | line 1616 | 2026-04-14T14:46:31.697Z | UTC minus 5 h |
| 14 | 2026-04-14 09:49 | Phishing email | TM-WS0231 | tm0231 | Account holder's desktop unlocked | Established | E-06 | line 1617 | 2026-04-14T14:49:51.649Z | UTC minus 5 h |
| 15 | 2026-04-14 09:51 | Initial access | TM-RDS01 | tm0231 | Lists the shared folders on TM-FS01 | Established | E-06 | line 1618 | 2026-04-14T14:51:00.577Z | UTC minus 5 h |
| 16 | 2026-04-14 09:52 | Phishing email | TM-WS0231 | tm0231 | Link in the phishing email opened (firewall: 09:52:31) | Established | E-06 | line 1619 | 2026-04-14T14:52:31.651Z | UTC minus 5 h |
| 17 | 2026-04-14 09:53 | Phishing email | TM-WS0231 | tm0231 | 2,644 bytes sent to the phishing site. Consistent with a password being submitted | Inferred | E-05 | line 3934 | 2026-04-14 09:53:22 | Central, as logged |
| 18 | 2026-04-14 10:06 | Initial access | vpn01 | tm0231 | First VPN session ends after 1,571 s | Established | E-03 | line 1249 | 2026-04-14 10:43:11 | Device clock minus 2217 s |
| 19 | 2026-04-14 22:11 | Escalation | vpn01 | tm0231 | Second VPN session opens from 203.0.113.61 | Established | E-05 | line 4114 | 2026-04-14 22:11:26 | Central, as logged |
| 20 | 2026-04-14 22:14 | Escalation | TM-RDS01 | tm0231 | Remote desktop sign-in from 10.20.90.131 | Established | E-06 | line 1795 | 2026-04-15T03:14:13.599Z | UTC minus 5 h |
| 21 | 2026-04-14 22:21 | Escalation | TM-RDS01 | tm0231 | Searches the Public share on TM-FS01 for files containing passwords | Established | E-06 | line 1796 | 2026-04-15T03:21:36.345Z | UTC minus 5 h |
| 22 | 2026-04-14 22:49 | Escalation | TM-RDS01 | tm0231 | Opens Public\\IT\\ImageKeep\\remap\_drives\_old.bat | Established | E-06 | line 1800 | 2026-04-15T03:49:08.828Z | UTC minus 5 h |
| 23 | 2026-04-14 22:57 | Escalation | TM-RDS01 | tm0231 | Starts a command window as svc\_docimg, a Domain Admin account (domain controller accepts the password at 22:57:40) | Established | E-06 | line 1802 | 2026-04-15T03:57:39.607Z | UTC minus 5 h |
| 24 | 2026-04-14 22:58 | Escalation | TM-APP02 | svc\_docimg | Remote desktop sign-in to TM-APP02 from TM-RDS01 | Established | E-06 | line 1803 | 2026-04-15T03:58:04.464Z | UTC minus 5 h |
| 25 | 2026-04-15 00:31 | Persistence | TM-APP02 | svc\_docimg | Places svhost.exe (file transfer tool) in C:\\ProgramData\\ws. dism.exe (renamed 7-Zip) follows at 00:31:15 | Established | E-06 | line 1814 | 2026-04-15T05:31:12.821Z | UTC minus 5 h |
| 26 | 2026-04-15 01:11 | Escalation | TM-APP02 | svc\_docimg | Runs upd.exe. The file was deleted at 01:49:40 and has not been recovered | Established | E-06 | line 1822 | 2026-04-15T06:11:58.015Z | UTC minus 5 h |
| 27 | 2026-04-15 01:12 | Escalation | TM-DC01 | svc\_docimg | Directory replication by svc\_docimg from TM-APP02 (3 events, logon 0x2c91f7e4). Gives access to every domain account's password hash | Established | E-04 | line 2961 | 2026-04-15 01:12:07 | Central, as logged |
| 28 | 2026-04-15 01:28 | Persistence | TM-APP02 | svc\_docimg | AnyDesk remote control installed to start automatically | Established | E-06 | line 1825 | 2026-04-15T06:28:49.622Z | UTC minus 5 h |
| 29 | 2026-04-15 01:29 | Detection | TM-APP02 | svc\_docimg | First alert. HarrierXDR, Medium: "Remote access tool installed as service" | Established | E-07 | HX-20917 | 2026-04-15T06:29:03Z | UTC minus 5 h |
| 30 | 2026-04-15 01:31 | Persistence | TM-APP02 | SYSTEM | First AnyDesk connection to 198.51.100.77 | Established | E-05 | line 4139 | 2026-04-15 01:31:40 | Central, as logged |
| 31 | 2026-04-15 01:46 | Persistence | TM-APP02 | svc\_docimg | Copies prnhlp.exe and prnhlp.cfg to TM-PRN01 | Established | E-06 | line 1828 | 2026-04-15T06:46:20.425Z | UTC minus 5 h |
| 32 | 2026-04-15 01:47 | Persistence | TM-APP02 | svc\_docimg | Creates service "Print Helper Service" (PrnHlpSvc) on TM-PRN01, set to call 203.0.113.145 on port 443 and start automatically | Established | E-06 | line 1830 | 2026-04-15T06:47:55.002Z | UTC minus 5 h |
| 33 | 2026-04-15 01:48 | Persistence | TM-APP02 | svc\_docimg | Starts that service | Established | E-06 | line 1831 | 2026-04-15T06:48:21.628Z | UTC minus 5 h |
| 34 | 2026-04-15 01:52 | Persistence | TM-PRN01 |   | First connection from TM-PRN01 to 203.0.113.145. TM-PRN01 made no outbound connection from Apr 1 until this one | Established | E-05 | line 4146 | 2026-04-15 01:52:38 | Central, as logged |
| 35 | 2026-04-15 02:24 | Escalation | vpn01 | tm0231 | Second VPN session ends | Established | E-03 | line 1330 | 2026-04-15 03:01:38 | Device clock minus 2217 s |
| 36 | 2026-04-15 08:12 | Detection |   |   | Alert HX-20917 closed as benign: "AnyDesk = ImageKeep vendor support. Known. Closing." | Established | E-07 | HX-20917 | 2026-04-15T13:12:40Z | UTC minus 5 h |
| 37 | Apr 15, time not recorded | Detection |   |   | Employee tells supervisor about the phishing email. Not logged. Time of day not recorded | Reported | E-02 | Apr 22 08:55 | "the next day" | Date only |
| 38 | 2026-04-15 23:38 | Data theft | vpn01 | tm0231 | Third VPN session opens | Established | E-05 | line 4454 | 2026-04-15 23:38:08 | Central, as logged |
| 39 | 2026-04-15 23:40 | Data theft | TM-APP02 | svc\_docimg | Remote desktop sign-in to TM-APP02 directly from the VPN | Established | E-06 | line 2111 | 2026-04-16T04:40:12.869Z | UTC minus 5 h |
| 40 | 2026-04-15 23:49 | Data theft | TM-APP02 | svc\_docimg | Packs Owner\\ACH\_Enrollment into wsus\_01.cab (complete 00:06:27) | Established | E-06 | line 2113 | 2026-04-16T04:49:37.782Z | UTC minus 5 h |
| 41 | 2026-04-16 00:08 | Data theft | TM-APP02 | svc\_docimg | wsus\_01 sent to 198.51.100.23 port 22. 3,070,175,516 bytes, normal close | Established | E-05 | line 4460 | 2026-04-16 00:08:41 | Central, as logged |
| 42 | 2026-04-16 00:22 | Data theft | TM-APP02 | svc\_docimg | Packs Owner\\W9\_TIN into wsus\_02.cab, leaving out .tif files (complete 00:31:10) | Established | E-06 | line 2118 | 2026-04-16T05:22:10.111Z | UTC minus 5 h |
| 43 | 2026-04-16 00:33 | Data theft | TM-APP02 | svc\_docimg | wsus\_02 sent to 198.51.100.23. 1,509,014,119 bytes, normal close | Established | E-05 | line 4465 | 2026-04-16 00:33:20 | Central, as logged |
| 44 | 2026-04-16 00:42 | Data theft | TM-APP02 | svc\_docimg | Deletes wsus\_01 and wsus\_02 | Established | E-06 | line 2122 | 2026-04-16T05:42:11.356Z | UTC minus 5 h |
| 45 | 2026-04-17 00:02 | Data theft | vpn01 | tm0231 | Fourth VPN session opens | Established | E-05 | line 4795 | 2026-04-17 00:02:43 | Central, as logged |
| 46 | 2026-04-17 00:11 | Data theft | TM-APP02 | svc\_docimg | Packs Owner\\DivisionOrders into wsus\_03.cab (complete 00:37:52) | Established | E-06 | line 2397 | 2026-04-17T05:11:52.758Z | UTC minus 5 h |
| 47 | 2026-04-17 00:41 | Data theft | TM-APP02 | svc\_docimg | wsus\_03 partly sent. 3,463,118,204 bytes leave before the far end resets the connection | Established | E-05 | line 4803 | 2026-04-17 00:41:09 | Central, as logged |
| 48 | 2026-04-17 01:02 | Data theft | TM-APP02 | svc\_docimg | wsus\_03 second attempt. 43,907,551 bytes leave before a reset | Established | E-05 | line 4806 | 2026-04-17 01:02:55 | Central, as logged |
| 49 | 2026-04-17 01:58 | Data theft | TM-APP02 | svc\_docimg | Deletes wsus\_03 | Established | E-06 | line 2410 | 2026-04-17T06:58:30.753Z | UTC minus 5 h |
| 50 | 2026-04-18 22:43 | Data theft | vpn01 | tm0231 | Fifth VPN session opens. 1.60 GB goes to the remote computer in this session | Established | E-05 | line 5340 | 2026-04-18 22:43:14 | Central, as logged |
| 51 | 2026-04-18 22:45 | Data theft | TM-APP02 | svc\_docimg | Remote desktop sign-in to TM-APP02 directly from the VPN | Established | E-06 | line 2840 | 2026-04-19T03:45:21.075Z | UTC minus 5 h |
| 52 | 2026-04-18 22:58 | Data theft | TM-APP02 | svc\_docimg | Packs ClientRev\\1099\\TY2025 into wsus\_04.cab (complete 23:05:17) | Established | E-06 | line 2843 | 2026-04-19T03:58:06.411Z | UTC minus 5 h |
| 53 | 2026-04-18 23:07 | Data theft | TM-APP02 | svc\_docimg | Opens "C on tsclient", the C: drive of the intruder's own computer, inside the remote desktop session | Established | E-08 | line 225 | 2026-04-19 04:07:33 | UTC minus 5 h |
| 54 | 2026-04-18 23:49 | Data theft | TM-APP02 | svc\_docimg | Deletes wsus\_04 | Established | E-06 | line 2848 | 2026-04-19T04:49:17.605Z | UTC minus 5 h |
| 55 | 2026-04-18 23:54 | Data theft | vpn01 | tm0231 | Fifth VPN session ends. 1,538,330,423 bytes to the remote computer. wsus\_04 taken by this route | Inferred | E-03 | line 1630 | 2026-04-19 00:31:08 | Device clock minus 2225 s |
| 56 | 2026-04-21 23:12 | Data theft | vpn01 | tm0231 | Sixth VPN session opens | Established | E-05 | line 6227 | 2026-04-21 23:12:01 | Central, as logged |
| 57 | 2026-04-21 23:14 | Data theft | TM-APP02 | svc\_docimg | Remote desktop sign-in to TM-APP02 directly from the VPN | Established | E-06 | line 3599 | 2026-04-22T04:14:40.194Z | UTC minus 5 h |

… (22 more rows in the original file)

**Sheet: Clock check**

| VPN clock check |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| The VPN appliance took its time from a domain controller retired in January (E-02, Apr 22 08:10), and ran fast. At 08:06:12 on Apr 22 it was pointed at TM-DC01 and stepped back 2,230.6 seconds (E-03 line 1816). |   |   |   |   |   |   |   |
| Every VPN sign-in is also checked by TM-DC01, which logs its own time (event 4776, workstation VPN01). The gap between the two gives the correction. The firewall, TM-DC01 and HarrierXDR agree with each other to within a few seconds. |   |   |   |   |   |   |   |
| The six intruder sign-ins |   |   |   |   |   |   |   |
| VPN session | VPN log time (E-03) | TM-DC01 time (E-04) | VPN fast by, seconds | Corrected time | Firewall session start (E-05) | Firewall minus corrected, s | Lines |
| 40C43 | 2026-04-14 10:17 | 2026-04-14 09:40 | 2217 | 2026-04-14 09:40 | 2026-04-14 09:40 | -1 | E-03 line 1245; E-04 line 2621; E-05 line 3928 |
| 40C73 | 2026-04-14 22:48 | 2026-04-14 22:11 | 2217 | 2026-04-14 22:11 | 2026-04-14 22:11 | -2 | E-03 line 1311; E-04 line 2935; E-05 line 4114 |
| 40CAA | 2026-04-16 00:15 | 2026-04-15 23:38 | 2219 | 2026-04-15 23:38 | 2026-04-15 23:38 | -2 | E-03 line 1433; E-04 line 3383; E-05 line 4454 |
| 40CDA | 2026-04-17 00:39 | 2026-04-17 00:02 | 2220 | 2026-04-17 00:02 | 2026-04-17 00:02 | -2 | E-03 line 1521; E-04 line 3846; E-05 line 4795 |
| 40D10 | 2026-04-18 23:20 | 2026-04-18 22:43 | 2225 | 2026-04-18 22:43 | 2026-04-18 22:43 | -1 | E-03 line 1627; E-04 line 4460; E-05 line 5340 |
| 40D8D | 2026-04-21 23:49 | 2026-04-21 23:12 | 2228 | 2026-04-21 23:12 | 2026-04-21 23:12 | -2 | E-03 line 1796; E-04 line 5541; E-05 line 6227 |
| All VPN sign-ins matched to TM-DC01, by day |   |   |   |   |   |   |   |
| Date | Sign-ins matched | Smallest gap, s | Median gap, s | Largest gap, s |   |   |   |
| 2026-04-08 | 17 | 2206 | 2207 | 2208 |   |   |   |
| 2026-04-09 | 171 | 2208 | 2208 | 2210 |   |   |   |
| 2026-04-10 | 179 | 2209 | 2210 | 2211 |   |   |   |
| 2026-04-11 | 9 | 2211 | 2211 | 2213 |   |   |   |
| 2026-04-12 | 3 | 2213 | 2214 | 2214 |   |   |   |
| 2026-04-13 | 15 | 2214 | 2215 | 2216 |   |   |   |
| 2026-04-14 | 21 | 2216 | 2217 | 2218 |   |   |   |
| 2026-04-15 | 19 | 2218 | 2219 | 2220 |   |   |   |
| 2026-04-16 | 15 | 2219 | 2220 | 2221 |   |   |   |
| 2026-04-17 | 16 | 2220 | 2222 | 2223 |   |   |   |
| 2026-04-18 | 4 | 2223 | 2223 | 2225 |   |   |   |
| 2026-04-19 | 3 | 2225 | 2225 | 2226 |   |   |   |
| 2026-04-20 | 12 | 2226 | 2227 | 2228 |   |   |   |
| 2026-04-21 | 18 | 2227 | 2228 | 2229 |   |   |   |
| Apr 22 before | 7 | 2229 | 2229 | 2230 |   |   |   |
| Apr 22 after | 6 | 0 | 1 | 1 |   |   |   |
| 2026-04-23 | 23 | -1 | 0 | 1 |   |   |   |
| 2026-04-24 | 18 | -1 | 0 | 1 |   |   |   |
| 2026-04-25 | 4 | 0 | 0 | 1 |   |   |   |
| 2026-04-26 | 2 | 0 | 0.5 | 1 |   |   |   |
| 2026-04-27 | 13 | -1 | 0 | 1 |   |   |   |
| 2026-04-28 | 19 | -1 | 0 | 1 |   |   |   |
| 2026-04-29 | 10 | -1 | 0 | 1 |   |   |   |

**Sheet: Outbound data**

| How the outbound data was worked out |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Archive sizes come from the TM-APP02 disk extract (E-08). Bytes sent come from the firewall (E-05) and, for wsus\_04, the VPN log (E-03). A file sent over SSH or VPN takes slightly more on the wire than its own size. wsus\_01 and wsus\_02 show that extra to be about 2.9 percent, so the same figure is … |   |   |   |   |   |   |   |   |   |   |
| Archive | Folder packed | Archive size, bytes (E-08) | Packing complete, Central | Sent from, Central | Bytes sent | On-wire extra | Archive bytes that left, estimated | Share of archive | Result | Source |
| wsus\_01 | Owner\\ACH\_Enrollment | 2984751220 | 2026-04-16 00:06 | 2026-04-16 00:08 | 3070175516 | 0.0286 | 2984751220 | 1 | Left. One session, normal close | E-08 line 203; E-05 line 4460 |
| wsus\_02 | Owner\\W9\_TIN, .tif left out | 1466287056 | 2026-04-16 00:31 | 2026-04-16 00:33 | 1509014119 | 0.0291 | 1466287056 | 1 | Left. One session, normal close | E-08 line 205; E-05 line 4465 |
| wsus\_03 | Owner\\DivisionOrders | 8784412709 | 2026-04-17 00:37 | 2026-04-17 00:41 | 3463118204 | 0.0289 | 3,365,910,914.89 | 0.3832 | Part left. Reset by the far end after 811 s | E-08 line 213; E-05 line 4803 |
| wsus\_03 | Second attempt | 8784412709 | 2026-04-17 00:37 | 2026-04-17 01:02 | 43907551 | 0.0289 | 42,675,096.96 | 0.0049 | Part left. Reset after 14 s. We cannot tell if it restarted from the beginning | E-08 line 213; E-05 line 4806 |
| wsus\_04 | ClientRev\\1099\\TY2025 | 1449588651 | 2026-04-18 23:05 | 2026-04-18 22:43 | 1538330423 | 0.0612 | 1449588651 | 1 | Left through the VPN, to the intruder's own drive. Inferred. See VPN sessions | E-08 lines 224 and 225; E-03 line 1630; E-05 line 5340 |
| wsus\_05 | HR\\Personnel | 598335143 | 2026-04-21 23:34 | None | 0 |   | 0 | 0 | Did not leave. Still on the TM-APP02 disk. See the check below | E-08 line 239 |
|   | Total that left |   |   |   |   |   | 9,266,537,841.89 |   | wsus\_01, wsus\_02, wsus\_04 and the first part of wsus\_03 |   |
| Could wsus\_05 (HR) have left by any route? |   |   |   |   |   |   |   |   |   |   |
| Route |   | Bytes out | From | To | Archive size |   | Room for it? |   | Source |   |
| VPN | Sixth session, whole | 39077812 | 2026-04-21 23:12 | End of session | 598335143 |   | No |   | E-03 line 1800 |   |
| AnyDesk | 8 sessions from 23:00 Apr 21 to isolation | 2584546 | 2026-04-21 23:51 | 2026-04-22 07:38 | 598335143 |   | No |   | E-05 lines 6235 to 6318, app anydesk |   |
| TM-PRN01 | All 131 connections | 4603111 | 2026-04-15 01:52 | 2026-05-06 15:22 | 598335143 |   | No |   | E-05, see TM-PRN01 sheet |   |
| SSH to 198.51.100.23 | No session after Apr 17 01:02:55 | 0 |   |   | 598335143 |   | No |   | E-05, filter dst\_ip |   |
|   | No route had room for the archive. Single documents could still have been viewed on screen or carried out in small amounts. |   |   |   |   |   |   |   |   |   |

**Sheet: VPN sessions**

| The six intruder VPN sessions |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| "To intruder" is tx\_bytes in the VPN log: data sent by the appliance to the remote computer. Five sessions moved 0.5 to 1.2 MB a minute, which fits a remote desktop screen. The Apr 18 session moved about 22. |   |   |   |   |   |   |   |   |
| Session | Start, Central (E-05) | Duration, s | To intruder, bytes (E-03) | From intruder, bytes (E-03) | To intruder, firewall count (E-05) | MB a minute to intruder | Intruder's tunnel address | Lines |
| 40C43 | 2026-04-14 09:40 | 1571 | 31204118 | 4118902 | 32421078 | 1.1918 | 10.20.90.114 | E-03 lines 1245 to 1249; E-05 line 3928 |
| 40C73 | 2026-04-14 22:11 | 15193 | 118442087 | 21337410 | 123061328 | 0.4677 | 10.20.90.131 | E-03 lines 1311 to 1330; E-05 line 4114 |
| 40CAA | 2026-04-15 23:38 | 6800 | 57930226 | 6204551 | 60189504 | 0.5111 | 10.20.90.122 | E-03 lines 1433 to 1438; E-05 line 4454 |
| 40CDA | 2026-04-17 00:02 | 7655 | 64118390 | 7018223 | 66619007 | 0.5026 | 10.20.90.119 | E-03 lines 1521 to 1525; E-05 line 4795 |
| 40D10 | 2026-04-18 22:43 | 4248 | 1538330423 | 19804377 | 1598325309 | 21.7278 | 10.20.90.108 | E-03 lines 1627 to 1630; E-05 line 5340 |
| 40D8D | 2026-04-21 23:12 | 2711 | 39077812 | 5118640 | 40601846 | 0.8649 | 10.20.90.127 | E-03 lines 1796 to 1800; E-05 line 6227 |
| Does the Apr 18 session fit one full copy of wsus\_04? |   |   |   |   |   |   |   |   |
| To intruder in session 40D10, bytes |   |   | 1538330423 |   |   |   |   |   |
| Size of wsus\_04, bytes (E-08) |   |   | 1449588651 |   |   |   |   |   |
| Left over after one copy, bytes |   |   | 88741772 |   |   |   |   |   |
| Left over, MB a minute |   |   | 1.2534 |   |   |   |   |   |
| Highest rate in the other five sessions, MB a minute |   |   | 1.1918 |   |   |   |   |   |
| What supports the finding: (1) wsus\_04 was complete at 23:05:17. (2) At 23:07:33 the intruder opened "C on tsclient", which is the C: drive of their own computer shared into the remote desktop session (E-08). (3) The traffic fits one copy plus normal screen traffic. (4) wsus\_04 was deleted at … |   |   |   |   |   |   |   |   |
| What it does not prove: no log records the copy itself. The traffic is encrypted, so the firewall and VPN logs show how much moved, not what. We know of nothing else that would explain it. |   |   |   |   |   |   |   |   |

**Sheet: Folder check**

| Archive size against folder contents |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| If our list of files in each archive is right, every archive should be a similar share of the files it was made from. Five archives come out between 93.9 and 96.2 percent. If the .tif files had been in wsus\_02, it would be 22.8 percent. File sizes are from E-09 (read and unread files), in KB times … |   |   |   |   |   |   |   |   |   |
| Archive | Folder | Packing began, Central | Files in folder, Apr 29 copy | Left out: created after packing | Left out: .tif | Files in archive | Their size, bytes | Archive size, bytes (E-08) | Archive as share of files |
| wsus\_01 | Owner\\ACH\_Enrollment | 2026-04-15 23:49 | 2660 | 74 | 0 | 2586 | 3138539520 | 2984751220 | 0.951 |
| wsus\_02 | Owner\\W9\_TIN, .tif left out | 2026-04-16 00:22 | 3569 | 58 | 1950 | 1561 | 1546716160 | 1466287056 | 0.948 |
| wsus\_03 | Owner\\DivisionOrders | 2026-04-17 00:11 | 3059 | 0 | 0 | 3059 | 9179114496 | 8784412709 | 0.957 |
| wsus\_04 | ClientRev\\1099\\TY2025 | 2026-04-18 22:58 | 29 | 1 | 0 | 28 | 1506848768 | 1449588651 | 0.962 |
| wsus\_05 | HR\\Personnel | 2026-04-21 23:31 | 462 | 0 | 0 | 462 | 637204480 | 598335143 | 0.939 |
| Test | W9\_TIN if .tif files were in | 2026-04-16 00:22 | 3569 | 58 | 0 | 3511 | 6422276096 | 1466287056 | 0.2283 |

**Sheet: Destinations**

| Outside addresses contacted from inside |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Every destination in the firewall export (E-05, Apr 1 to May 6 17:30) with traffic from a server or TM-WS0231. "Sent" is bytes from the inside host. The export does not cover the rest of the staff network. |   |   |   |   |   |   |   |   |
| Outside address | Port | Name seen | Inside host | Sessions | Sent, bytes | First | Last | What it is |
| 198.51.100.23 | 22 | (none) | TM-APP02 | 4 | 8086215390 | 2026-04-16 00:08 | 2026-04-17 01:02 | INTRUDER. Received wsus\_01, wsus\_02 and part of wsus\_03 |
| 198.51.100.77 | 443 | (none) | TM-APP02 | 159 | 72943816 | 2026-04-15 01:31 | 2026-04-22 07:38 | INTRUDER. AnyDesk remote control |
| 203.0.113.145 | 443 | (none) | TM-PRN01 | 131 | 4603111 | 2026-04-15 01:52 | 2026-05-06 15:22 | INTRUDER. Still in contact May 6. Not blocked in any record we have |
| 192.0.2.88 | 443 | twelvemile-ownerportal.com | TM-WS0231 | 2 | 6764 | 2026-04-14 09:52 | 2026-04-14 09:53 | INTRUSION-RELATED. Phishing site |
| 192.0.2.160 | 443 | vault04.redriverbackup.net | TM-BDR01 | 180 | 1070774582263 | 2026-04-01 00:33 | 2026-05-06 17:07 | Off-site backup |
| 192.0.2.40 | 22 | (none) | TM-APP02 | 57 | 11128443864 | 2026-04-01 00:06 | 2026-05-06 12:32 | Bank lockbox upload by ImageKeep, twice a day |
| 192.0.2.140 | 443 | ingest.harrierxdr.com | TM-APP02, TM-DC01, TM-FS01, TM-RDS01, TM-SQL01 | 2573 | 542099329 | 2026-04-01 00:15 | 2026-05-06 17:22 | HarrierXDR cloud |
| 192.0.2.131 | 443 | adminwebservice.microsoftonline.com | TM-SYNC01 | 1059 | 52111261 | 2026-04-01 01:01 | 2026-05-06 17:00 | Microsoft directory sync |
| 192.0.2.130 | 443 | login.microsoftonline.com | TM-SYNC01 | 1071 | 52025216 | 2026-04-01 00:38 | 2026-05-06 16:05 | Microsoft directory sync |
| 192.0.2.182 | 443 | www.sonris.com | TM-RDS01, TM-WS0231 | 456 | 14428061 | 2026-04-01 07:15 | 2026-05-06 17:03 | Ordinary web browsing |
| 192.0.2.185 | 443 | search.bing.com | TM-RDS01, TM-WS0231 | 457 | 13864861 | 2026-04-01 07:40 | 2026-05-06 17:09 | Ordinary web browsing |
| 192.0.2.184 | 443 | www.usps.com | TM-RDS01, TM-WS0231 | 431 | 13764489 | 2026-04-01 08:11 | 2026-05-06 17:22 | Ordinary web browsing |
| 192.0.2.181 | 443 | www.rrc.texas.gov | TM-RDS01, TM-WS0231 | 423 | 13575837 | 2026-04-01 07:05 | 2026-05-06 17:22 | Ordinary web browsing |
| 192.0.2.183 | 443 | outlook.office365.com | TM-RDS01, TM-WS0231 | 429 | 13508887 | 2026-04-01 08:03 | 2026-05-06 16:54 | Ordinary web browsing |
| 192.0.2.180 | 443 | www.sec.state.la.us | TM-RDS01, TM-WS0231 | 432 | 13180801 | 2026-04-01 07:03 | 2026-05-06 16:21 | Ordinary web browsing |
| 192.0.2.135 | 443 | windowsupdate.microsoft.com | TM-WSUS01 | 322 | 10201499 | 2026-04-01 00:10 | 2026-05-06 15:13 | Windows Update |
| 192.0.2.171 | 443 | license.imagekeep.com | TM-APP02 | 88 | 465348 | 2026-04-01 00:47 | 2026-05-06 16:46 | ImageKeep licence check |
| 192.0.2.150 | 123 | (none) | TM-DC01 | 857 | 77130 | 2026-04-01 00:34 | 2026-05-06 16:24 | Time service |

**Sheet: TM-PRN01**

| TM-PRN01 connections to 203.0.113.145 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| All 131 connections, from E-05. They start four minutes after the intruder started the "Print Helper Service" and repeat about every four hours. The May 2 session is the exception. The export ends May 6 at 17:30, so the last row is the last we can see, not the last there was. |   |   |   |   |   |   |
| Connections after the Apr 22 08:10 block |   |   |   | 87 |   |   |
| # | Start, Central | Duration, s | Sent by TM-PRN01, bytes | Received, bytes | Hours since previous | E-05 line |
| 1 | 2026-04-15 01:52 | 5 | 2939 | 2675 |   | 4146 |
| 2 | 2026-04-15 05:58 | 2 | 5039 | 2976 | 4.1 | 4177 |
| 3 | 2026-04-15 09:58 | 5 | 3574 | 2729 | 4 | 4246 |
| 4 | 2026-04-15 14:04 | 6 | 3878 | 2741 | 4.1 | 4323 |
| 5 | 2026-04-15 18:06 | 2 | 3339 | 2535 | 4.0333 | 4396 |
| 6 | 2026-04-15 22:01 | 4 | 4145 | 3411 | 3.9167 | 4439 |
| 7 | 2026-04-16 01:49 | 2 | 4660 | 2491 | 3.8 | 4477 |
| 8 | 2026-04-16 05:50 | 2 | 2695 | 3534 | 4.0167 | 4514 |
| 9 | 2026-04-16 09:57 | 4 | 2809 | 1881 | 4.1167 | 4588 |
| 10 | 2026-04-16 13:50 | 2 | 2779 | 3428 | 3.8833 | 4660 |
| 11 | 2026-04-16 17:56 | 6 | 3853 | 2676 | 4.1 | 4736 |
| 12 | 2026-04-16 21:51 | 9 | 4786 | 2661 | 3.9167 | 4777 |
| 13 | 2026-04-17 01:52 | 3 | 2662 | 2555 | 4.0167 | 4813 |
| 14 | 2026-04-17 05:59 | 3 | 3999 | 3995 | 4.1167 | 4850 |
| 15 | 2026-04-17 10:04 | 4 | 3258 | 4016 | 4.0833 | 4920 |
| 16 | 2026-04-17 14:16 | 8 | 4776 | 3298 | 4.2 | 5003 |
| 17 | 2026-04-17 18:17 | 7 | 3432 | 2297 | 4.0167 | 5073 |
| 18 | 2026-04-17 22:04 | 8 | 2442 | 2603 | 3.7833 | 5113 |
| 19 | 2026-04-18 01:54 | 8 | 2495 | 4044 | 3.8333 | 5151 |
| 20 | 2026-04-18 05:57 | 5 | 2783 | 2641 | 4.05 | 5189 |
| 21 | 2026-04-18 09:51 | 4 | 4977 | 3278 | 3.9 | 5226 |
| 22 | 2026-04-18 13:59 | 6 | 4791 | 2924 | 4.1333 | 5260 |
| 23 | 2026-04-18 17:59 | 9 | 4074 | 4063 | 4 | 5299 |
| 24 | 2026-04-18 21:57 | 4 | 3089 | 3640 | 3.9667 | 5332 |
| 25 | 2026-04-19 02:03 | 7 | 3030 | 2404 | 4.1 | 5368 |
| 26 | 2026-04-19 06:07 | 7 | 3514 | 2367 | 4.0667 | 5407 |
| 27 | 2026-04-19 09:54 | 8 | 2499 | 3609 | 3.7833 | 5444 |
| 28 | 2026-04-19 13:55 | 2 | 4634 | 2729 | 4.0167 | 5481 |
| 29 | 2026-04-19 17:54 | 7 | 3950 | 2055 | 3.9833 | 5515 |
| 30 | 2026-04-19 22:06 | 5 | 2727 | 3386 | 4.2 | 5555 |
| 31 | 2026-04-20 02:18 | 2 | 3345 | 2787 | 4.2 | 5597 |
| 32 | 2026-04-20 06:16 | 5 | 4854 | 3246 | 3.9667 | 5630 |
| 33 | 2026-04-20 10:06 | 2 | 4150 | 2788 | 3.8333 | 5698 |
| 34 | 2026-04-20 13:56 | 9 | 2525 | 3290 | 3.8333 | 5771 |
| 35 | 2026-04-20 17:52 | 2 | 3595 | 4029 | 3.9333 | 5841 |
| 36 | 2026-04-20 21:38 | 8 | 3154 | 2965 | 3.7667 | 5882 |
| 37 | 2026-04-21 01:47 | 4 | 5054 | 2037 | 4.15 | 5920 |
| 38 | 2026-04-21 05:55 | 7 | 2959 | 3678 | 4.1333 | 5953 |
| 39 | 2026-04-21 09:56 | 9 | 3619 | 3128 | 4.0167 | 6025 |
| 40 | 2026-04-21 14:00 | 9 | 3054 | 3423 | 4.0667 | 6103 |
| 41 | 2026-04-21 18:07 | 4 | 2406 | 2322 | 4.1167 | 6177 |
| 42 | 2026-04-21 22:11 | 4 | 3209 | 3521 | 4.0667 | 6219 |
| 43 | 2026-04-22 02:25 | 4 | 4201 | 3468 | 4.2333 | 6257 |
| 44 | 2026-04-22 06:37 | 9 | 4059 | 2425 | 4.2 | 6295 |
| 45 | 2026-04-22 10:49 | 9 | 2804 | 3460 | 4.2 | 6369 |
| 46 | 2026-04-22 14:55 | 9 | 3529 | 3577 | 4.1 | 6441 |
| 47 | 2026-04-22 19:02 | 3 | 4074 | 3677 | 4.1167 | 6503 |
| 48 | 2026-04-22 22:52 | 7 | 2421 | 2992 | 3.8333 | 6535 |
| 49 | 2026-04-23 02:49 | 5 | 4546 | 2189 | 3.95 | 6570 |
| 50 | 2026-04-23 06:37 | 3 | 4089 | 2757 | 3.8 | 6598 |
| 51 | 2026-04-23 10:50 | 9 | 3675 | 3138 | 4.2167 | 6679 |
| 52 | 2026-04-23 14:36 | 2 | 4244 | 3791 | 3.7667 | 6753 |
| 53 | 2026-04-23 18:37 | 9 | 2698 | 3171 | 4.0167 | 6813 |
| 54 | 2026-04-23 22:42 | 9 | 4477 | 3541 | 4.0833 | 6848 |
| 55 | 2026-04-24 02:35 | 8 | 2607 | 3906 | 3.8833 | 6877 |
| 56 | 2026-04-24 06:23 | 4 | 3843 | 3188 | 3.8 | 6908 |

… (76 more rows in the original file)

**Sheet: By state**

| People by state of residence |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each person is counted once, in one state. Confirmed means in wsus\_01, wsus\_02 or wsus\_04. A to D add up to confirmed people. Counts are formulas on the People sheet. |   |   |   |   |   |   |   |   |   |   |   |   |
| State | Confirmed people | Of which individuals | Of which trusts and estates on an SSN | A: full SSN and bank account | B: full SSN, no bank account | C: bank account, no full SSN | D: last four of SSN only | Possible: more people if all of wsus\_03 left | Of which full SSN | Employees (HR), read but not sent | Entities with an EIN, confirmed | Entities with an EIN, possible |
| Louisiana | 1889 | 1832 | 57 | 777 | 552 | 304 | 256 | 591 | 349 | 220 | 318 | 119 |
| Texas | 1646 | 1611 | 35 | 524 | 686 | 199 | 237 | 250 | 141 | 11 | 267 | 38 |
| Oklahoma | 346 | 333 | 13 | 78 | 226 | 18 | 24 | 26 | 16 | 0 | 68 | 9 |
| Arkansas | 249 | 240 | 9 | 104 | 53 | 52 | 40 | 66 | 37 | 0 | 43 | 15 |
| Colorado | 144 | 141 | 3 | 36 | 80 | 14 | 14 | 11 | 5 | 0 | 17 | 5 |
| New Mexico | 105 | 103 | 2 | 10 | 90 | 2 | 3 | 4 | 3 | 0 | 17 | 0 |
| Mississippi | 85 | 85 | 0 | 36 | 15 | 22 | 12 | 23 | 11 | 0 | 16 | 2 |
| Florida | 40 | 40 | 0 | 21 | 7 | 8 | 4 | 11 | 5 | 0 | 3 | 2 |
| California | 34 | 31 | 3 | 17 | 5 | 7 | 5 | 11 | 8 | 0 | 8 | 0 |
| Total | 4538 | 4416 | 122 | 1603 | 1714 | 626 | 595 | 993 | 575 | 231 | 757 | 190 |
| Check: confirmed people less groups A to D (should be 0) |   |   |   |   |   |   |   | 0 |   |   |   |   |
| Confirmed people whose full SSN is only in DivisionOrders (would move up from C or D if that file left) |   |   |   |   |   |   |   | 301 |   |   |   |   |

**Sheet: By client**

| People by client |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A person who is an owner with two clients is counted under each, so the client rows add up to more than the number of people. The last row gives distinct people. Data groups A to D use only that client's own records. Possible means in that client's DivisionOrders files and not already confirmed for … |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Client | Code | Confirmed people | Of which individuals | Of which trusts and estates on an SSN | A: full SSN and bank account | B: full SSN, no bank account | C: bank account, no full SSN | D: last four of SSN only | Possible: more people if all of wsus\_03 left | Of which full SSN | Entities with an EIN, confirmed | Entities with an EIN, possible | Data sets |
| Bodcau Ridge Operating | BRO | 1058 | 1030 | 28 | 560 | 273 | 225 | 0 | 363 | 211 | 181 | 65 | Direct deposit, W-9. Possible: division orders |
| Sabine Fork Energy Partners | SFE | 1271 | 1236 | 35 | 454 | 199 | 195 | 423 | 94 | 61 | 205 | 17 | Direct deposit, W-9, 2025 1099s. Possible: division orders |
| Red Chute Exploration | RCX | 853 | 824 | 29 | 292 | 130 | 137 | 294 | 70 | 35 | 164 | 13 | Direct deposit, W-9, 2025 1099s. Possible: division orders |
| Keachi Gas Partners | KGP | 662 | 648 | 14 | 330 | 176 | 156 | 0 | 194 | 116 | 121 | 39 | Direct deposit, W-9, one locked 1099-folder file. Possible: division orders |
| Cypress Mill Resources | CMR | 1060 | 1034 | 26 | 0 | 1060 | 0 | 0 | 0 | 0 | 155 | 0 | 2025 1099s, with full SSNs |
| Logansport Production &amp; Midstream | LPM | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 519 | 295 | 0 | 98 | Possible only: division orders |
| Sum of client rows |   | 4904 | 4772 | 132 | 1636 | 1838 | 713 | 717 | 1240 | 718 | 826 | 232 |   |
| Distinct people or entities |   | 4538 | 4416 | 122 | 1603 | 1714 | 626 | 595 | 993 | 575 | 757 | 190 |   |
| In the distinct row, a person's records with all clients are read together, so someone with a bank account under one client and a full SSN under another falls in group A. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Number of owner records (owner\_ref) behind the confirmed counts |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Client | Code | Owner records |   |   |   |   |   |   |   |   |   |   |   |
| Bodcau Ridge Operating | BRO | 1265 |   |   |   |   |   |   |   |   |   |   |   |
| Sabine Fork Energy Partners | SFE | 1550 |   |   |   |   |   |   |   |   |   |   |   |
| Red Chute Exploration | RCX | 1050 |   |   |   |   |   |   |   |   |   |   |   |
| Keachi Gas Partners | KGP | 792 |   |   |   |   |   |   |   |   |   |   |   |
| Cypress Mill Resources | CMR | 1218 |   |   |   |   |   |   |   |   |   |   |   |
| Logansport Production &amp; Midstream | LPM | 0 |   |   |   |   |   |   |   |   |   |   |   |
| Total |   | 5875 |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Client by state**

| People by client and state |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| People (SSN) only. A person held by two clients is counted under each, so rows add up to more than the distinct figures. |   |   |   |   |   |   |   |   |   |   |   |
| Confirmed people |   |   |   |   |   |   |   |   |   |   |   |
| Client | Code | Louisiana | Texas | Oklahoma | Arkansas | Colorado | New Mexico | Mississippi | Florida | California | Total |
| Bodcau Ridge Operating | BRO | 509 | 293 | 53 | 83 | 34 | 8 | 36 | 24 | 18 | 1058 |
| Sabine Fork Energy Partners | SFE | 467 | 640 | 49 | 51 | 44 | 1 | 8 | 5 | 6 | 1271 |
| Red Chute Exploration | RCX | 448 | 223 | 47 | 62 | 15 | 7 | 23 | 16 | 12 | 853 |
| Keachi Gas Partners | KGP | 429 | 128 | 6 | 63 | 4 | 0 | 28 | 3 | 1 | 662 |
| Cypress Mill Resources | CMR | 219 | 478 | 209 | 2 | 62 | 89 | 0 | 0 | 1 | 1060 |
| Logansport Production &amp; Midstream | LPM | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Sum of client rows |   | 2072 | 1762 | 364 | 261 | 159 | 105 | 95 | 48 | 38 | 4904 |
| Distinct people |   | 1889 | 1646 | 346 | 249 | 144 | 105 | 85 | 40 | 34 | 4538 |
| Possible: more people if all of wsus\_03 left (not already confirmed for that client) |   |   |   |   |   |   |   |   |   |   |   |
| Client | Code | Louisiana | Texas | Oklahoma | Arkansas | Colorado | New Mexico | Mississippi | Florida | California | Total |
| Bodcau Ridge Operating | BRO | 179 | 98 | 14 | 27 | 6 | 3 | 14 | 11 | 11 | 363 |
| Sabine Fork Energy Partners | SFE | 44 | 37 | 3 | 6 | 2 | 1 | 1 | 0 | 0 | 94 |
| Red Chute Exploration | RCX | 29 | 20 | 3 | 9 | 3 | 1 | 2 | 2 | 1 | 70 |
| Keachi Gas Partners | KGP | 130 | 31 | 1 | 18 | 1 | 0 | 12 | 1 | 0 | 194 |
| Cypress Mill Resources | CMR | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Logansport Production &amp; Midstream | LPM | 340 | 135 | 19 | 19 | 2 | 0 | 2 | 0 | 2 | 519 |
| Sum of client rows |   | 722 | 321 | 40 | 79 | 14 | 5 | 31 | 14 | 14 | 1240 |
| Distinct people |   | 591 | 250 | 26 | 66 | 11 | 4 | 23 | 11 | 11 | 993 |
| Confirmed people by client, state and data group |   |   |   |   |   |   |   |   |   |   |   |
| Client | Code | State | A: full SSN and bank | B: full SSN, no bank | C: bank, no full SSN | D: last four only | Total |   |   |   |   |
| Bodcau Ridge Operating | BRO | LA | 258 | 138 | 113 | 0 | 509 |   |   |   |   |
| Bodcau Ridge Operating | BRO | TX | 161 | 77 | 55 | 0 | 293 |   |   |   |   |
| Bodcau Ridge Operating | BRO | OK | 35 | 11 | 7 | 0 | 53 |   |   |   |   |
| Bodcau Ridge Operating | BRO | AR | 39 | 25 | 19 | 0 | 83 |   |   |   |   |
| Bodcau Ridge Operating | BRO | CO | 18 | 8 | 8 | 0 | 34 |   |   |   |   |
| Bodcau Ridge Operating | BRO | NM | 6 | 1 | 1 | 0 | 8 |   |   |   |   |
| Bodcau Ridge Operating | BRO | MS | 20 | 5 | 11 | 0 | 36 |   |   |   |   |
| Bodcau Ridge Operating | BRO | FL | 14 | 5 | 5 | 0 | 24 |   |   |   |   |
| Bodcau Ridge Operating | BRO | CA | 9 | 3 | 6 | 0 | 18 |   |   |   |   |
| Sabine Fork Energy Partners | SFE | LA | 171 | 69 | 63 | 164 | 467 |   |   |   |   |
| Sabine Fork Energy Partners | SFE | TX | 228 | 104 | 108 | 200 | 640 |   |   |   |   |
| Sabine Fork Energy Partners | SFE | OK | 20 | 8 | 4 | 17 | 49 |   |   |   |   |
| Sabine Fork Energy Partners | SFE | AR | 15 | 6 | 9 | 21 | 51 |   |   |   |   |
| Sabine Fork Energy Partners | SFE | CO | 16 | 9 | 5 | 14 | 44 |   |   |   |   |
| Sabine Fork Energy Partners | SFE | NM | 0 | 0 | 1 | 0 | 1 |   |   |   |   |
| Sabine Fork Energy Partners | SFE | MS | 0 | 2 | 2 | 4 | 8 |   |   |   |   |
| Sabine Fork Energy Partners | SFE | FL | 2 | 0 | 2 | 1 | 5 |   |   |   |   |
| Sabine Fork Energy Partners | SFE | CA | 2 | 1 | 1 | 2 | 6 |   |   |   |   |
| Red Chute Exploration | RCX | LA | 145 | 80 | 71 | 152 | 448 |   |   |   |   |
| Red Chute Exploration | RCX | TX | 84 | 28 | 32 | 79 | 223 |   |   |   |   |
| Red Chute Exploration | RCX | OK | 20 | 4 | 10 | 13 | 47 |   |   |   |   |
| Red Chute Exploration | RCX | AR | 19 | 6 | 11 | 26 | 62 |   |   |   |   |
| Red Chute Exploration | RCX | CO | 3 | 6 | 4 | 2 | 15 |   |   |   |   |
| Red Chute Exploration | RCX | NM | 4 | 0 | 0 | 3 | 7 |   |   |   |   |
| Red Chute Exploration | RCX | MS | 6 | 3 | 4 | 10 | 23 |   |   |   |   |
| Red Chute Exploration | RCX | FL | 4 | 3 | 4 | 5 | 16 |   |   |   |   |
| Red Chute Exploration | RCX | CA | 7 | 0 | 1 | 4 | 12 |   |   |   |   |
| Keachi Gas Partners | KGP | LA | 216 | 115 | 98 | 0 | 429 |   |   |   |   |
| Keachi Gas Partners | KGP | TX | 64 | 34 | 30 | 0 | 128 |   |   |   |   |
| Keachi Gas Partners | KGP | OK | 2 | 1 | 3 | 0 | 6 |   |   |   |   |
| Keachi Gas Partners | KGP | AR | 31 | 16 | 16 | 0 | 63 |   |   |   |   |
| Keachi Gas Partners | KGP | CO | 2 | 2 | 0 | 0 | 4 |   |   |   |   |
| Keachi Gas Partners | KGP | NM | 0 | 0 | 0 | 0 | 0 |   |   |   |   |
| Keachi Gas Partners | KGP | MS | 13 | 6 | 9 | 0 | 28 |   |   |   |   |
| Keachi Gas Partners | KGP | FL | 2 | 1 | 0 | 0 | 3 |   |   |   |   |
| Keachi Gas Partners | KGP | CA | 0 | 1 | 0 | 0 | 1 |   |   |   |   |

… (9 more rows in the original file)

**Sheet: Client notices**

| Client notice terms and dates |   |   |   |   |   |
|---|---|---|---|---|---|
| Terms and notice dates are from the evidence register and the ticket. The last column is arithmetic from dates in the record. Which event counts as discovery, confirmation or suspicion is a legal question for the General Counsel. We have not seen the holding notices, so we do not know which data … |   |   |   |   |   |
| Client | Code | Term in services agreement (E-00) | Holding notice sent | What we found | Dates from the record |
| Bodcau Ridge Operating | BRO | 72 hours after we confirm their data is involved | May 1, 2026 10:00 | Confirmed taken | Confirmation date not recorded. The first notice of Apr 24 15:05 already says direct deposit and W-9 data was taken. Plus 72 hours: Apr 27 15:05. |
| Sabine Fork Energy Partners | SFE | 48 hours after discovery | May 1, 2026 10:00 | Confirmed taken | Ticket opened Apr 22 07:05. Plus 48 hours: Apr 24 07:05. |
| Red Chute Exploration | RCX | Without unreasonable delay | May 1, 2026 10:00 | Confirmed taken | Ticket opened Apr 22 07:05. No fixed period. |
| Keachi Gas Partners | KGP | 5 business days after discovery | May 1, 2026 10:00 | Confirmed taken. One locked file, contents unknown | Ticket opened Wednesday Apr 22. Plus 5 business days: Wednesday Apr 29. |
| Cypress Mill Resources | CMR | 48 hours after discovery | None sent | Confirmed taken | From Apr 22 07:05: Apr 24 07:05. From this report, May 11: May 13. |
| Logansport Production &amp; Midstream | LPM | 72 hours after we reasonably suspect their data is involved | None sent | Possibly taken | From this report, May 11: May 14. |
| If the first alert (Apr 15 01:29, closed by an analyst at 08:12) is treated as discovery, every date counted from Apr 22 moves about seven days earlier. |   |   |   |   |   |

… (3 more sheets in the original file: Files not read, People, People by client)
