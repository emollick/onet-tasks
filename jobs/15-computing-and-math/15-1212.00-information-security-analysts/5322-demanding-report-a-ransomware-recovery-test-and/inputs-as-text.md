# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Bridge\_record\_2025-11-15.txt

[Open the file](inputs/Bridge_record_2025-11-15.txt) · text, 7 KB

```
EXERCISE 2025-2  BRIDGE RECORD
Outside chat workspace, channel #ex-2025-2. Exported 2025-11-17 by Tiffany Ford.
Times are Nashville. "(phone)" lines were typed in by Tiffany from the voice bridge.
Direct messages are not included.

Sat 15 Nov 2025
06:22  Jesse Webb       morning. jump host is up, checking I can see the repo
06:34  Brenda Le        I'm on the jump host too. Saved the host admin logins off the vault while we still can
06:41  Brenda Le        RH01 and RH02 powered on. recovery media in both
06:55  Julie Riley      Coffee and biscuits in the break room for anyone coming to Massman
07:03  Tiffany Ford     Recording from here
07:10  Tiffany Ford     INJECT 1 to Gabriel: photo of ransom note, all Massman servers listed
07:12  Julie Riley      I am declaring a disaster under DR-07. This is an exercise. Time is 7:12
07:13  Gabriel Rogers   ok here we go. calling the list
07:15  Brenda Le        here
07:15  Jesse Webb       here, at Cool Springs
07:16  Tiffany Ford     Here for Compliance
07:24  James McDonald   here for production
07:31  Gabriel Rogers   Kevin's cell says not in service?? trying his wife
07:40  Jesse Webb       installing the backup console on RH01
07:52  Joseph Rios      sorry, was at my kid's game. here
08:05  Gabriel Rogers   that's everybody that matters, Kevin's on his way. start the restores when you can Jesse
08:06  Jesse Webb       console's up. importing the repo
08:14  Jesse Webb       it wants the passphrase
08:15  Gabriel Rogers   safe. I'm at Massman, going down now
08:21  Kevin Ryan       I'm on. new number, I told somebody in August. Rebooting into it now
08:30  Tiffany Ford     INJECT 2 to Kevin: desk phones are down at Massman
08:33  Kevin Ryan       noted, cells only
08:38  Gabriel Rogers   got the envelope. reading it to Jesse over the phone
08:44  Jesse Webb       no good
08:47  Jesse Webb       tried it four ways. envelope says March 2024. we changed the passphrase in August when we did the repo upgrade
08:52  Gabriel Rogers   well that's great
08:55  Jesse Webb       can we hold the clock while we sort out this key
08:56  Gabriel Rogers   yeah calling a hold
09:07  Jesse Webb       I don't have it written down anywhere
09:12  Joseph Rios      the laptop?
09:14  Jesse Webb       no
09:20  Brenda Le        hang on. I can get it
09:26  Brenda Le        sent it to you direct
09:27  Jesse Webb       we're in
09:28  Gabriel Rogers   ok clock's back on. nice one
09:41  Jesse Webb       repository imported, 33 days of restore points, all looks good
09:44  Jesse Webb       DC01 restoring to RH02, last night's image
09:49  Jesse Webb       DC01 done. Brenda it's yours
09:52  Jesse Webb       SQL02 going, image and database together, WEB01 right behind it
10:02  Tiffany Ford     INJECT 3 to all: forensics firm says earliest sign of the intruder is a new service on the domain, 2:14 am Monday 27 October
10:04  Gabriel Rogers   ok good to know. Tiffany can you put that in the notices
10:06  Jesse Webb       SQL01 image now, database next. book says keep four going
10:11  Brenda Le        DC01 booted. fixing up DNS
10:27  Jesse Webb       CMP01 failed, RH02 is out of memory. moving it to RH01
10:31  Jesse Webb       CMP01 going again on RH01
10:34  Jesse Webb       and FTP01. that's our four and change
10:40  Joseph Rios      why's 02 so slow
10:41  Jesse Webb       it'll pick up
10:44  Tiffany Ford     Four draft notices are with Julie: health plan, credit unions, bank, hospital
10:49  Brenda Le        users and computers all there. I can log on as me
10:52  Brenda Le        Identity approved
10:55  Julie Riley      All four notices approved
11:16  Julie Riley      EXERCISE HOLD. Fire alarm at Massman, everyone out please. Clock stops 11:16
11:18  Jesse Webb       Cool Springs is fine fwiw, restores are still running
11:49  James McDonald   burnt bagel. fire department's having a good laugh
12:04  Julie Riley      Back in. HOLD ENDS 12:04
12:12  Jesse Webb       CMP01 done
12:20  James McDonald   lunch is here
13:00  Tiffany Ford     INJECT 4: a credit union is on the phone asking if member data was taken
13:06  Tiffany Ford     Told them we are investigating, notice on its way, next update at 4
13:31  Joseph Rios      02 still going. two thirds
14:41  Jesse Webb       SQL01 database done
14:58  Joseph Rios      SQL01 is up off the 10 pm full. Skipping the logs on that one, I've got my hands full with 02
14:59  Gabriel Rogers   fine
15:00  Tiffany Ford     INJECT 5 to James: health plan asks when EOBs will resume
15:04  James McDonald   told them overnight
15:10  James McDonald   Joseph can I start the workflow replay on 01?
15:11  Joseph Rios      go for it. it'll say a bunch of Friday's jobs are queued, ignore that
16:35  Jesse Webb       SQL02 done. that took a while
16:36  Joseph Rios      putting the logs on now
16:51  Joseph Rios      PORTAL is online to 4 am
16:55  Brenda Le        starting the portal
16:59  Brenda Le        portal can't log in to the database
17:01  Joseph Rios      "login is from an untrusted domain". seen that before, it's the service account
17:09  Brenda Le        password for svc_portal got changed Thursday I think? image might have the old one
17:22  Brenda Le        reset it. same error
17:31  James McDonald   CMP01 won't talk to SQL01 either fyi
17:33  Brenda Le        ok so it's not just the one account
17:51  Brenda Le        took WEB01 off the domain, trying to put it back
17:58  Brenda Le        it won't go back on
18:07  Jesse Webb       want me to restore DC01 again?
18:09  Gabriel Rogers   no we don't have time
18:15  Joseph Rios      I can just turn on SQL logins and go round it
18:16  Gabriel Rogers   do that
18:24  Joseph Rios      done. portal_app / Harpeth-Rv7!kite   it's the same one production has, put that in the web config
18:29  Brenda Le        portal's up!!
18:33  James McDonald   same trick on CMP01 please
18:38  Joseph Rios      done
18:40  Gabriel Rogers   pizza at 7
19:05  Joseph Rios      counts on 01 are short but that's just overnight work
20:06  Brenda Le        downloads are good, 35 out of 35
20:17  Gabriel Rogers   Portal approved. 8:17 pm
20:20  Julie Riley      Well done all. I'm heading home, Gabriel has it from here
21:02  James McDonald   replay's still chewing
22:47  James McDonald   ok replay done, starting a test batch
23:06  James McDonald   every page is little boxes. no fonts, no logos. library isn't there
23:09  Kevin Ryan       where's it looking
23:10  James McDonald   same place as always
23:23  Kevin Ryan       rule 14's in, try now
23:25  James McDonald   there they are
23:28  James McDonald   now it's moaning about a licence
23:30  Kevin Ryan       15's in
23:31  James McDonald   composing
Sun 16 Nov 2025
00:40  James McDonald   halfway
02:12  James McDonald   1,200 pieces composed, starting the compare
03:05  James McDonald   200 out of 200 match production
03:31  James McDonald   EOB batch approved
03:33  Gabriel Rogers   that's a wrap. go to bed
03:34  Jesse Webb       night
```

## CPHP\_request\_for\_test\_report\_2026-01-06.pdf

[Open the file](inputs/CPHP_request_for_test_report_2026-01-06.pdf) · PDF, 2 KB

```
VA-2026-0031
Page 1
Cumberland Plateau Health Plan
Vendor Assurance
Cookeville, Tennessee
January 6, 2026
Our reference: VA-2026-0031
Julie Riley, Chief Operating Officer
Mill Creek Document Services, LLC
Massman Drive, Nashville, TN 37210
Dear Ms. Riley,
Our files show no recovery test report from Mill Creek for calendar year 2025. Under section 9.3 of the
Services Agreement, please send it by Friday, January 30, 2026.
The report will be read by our Vendor Assurance team and may be shown to our outside auditor and to
the state. We need to be able to see what was tested and what was not, the result of each objective
against its target, how each result was measured, what went wrong and why, and what Mill Creek is
doing about it, with names and dates.
We do not need the recovery procedure itself. Please tell us its current revision number and date.
If any of our members' information or any of our systems were touched by the test, please say so in the
report.
Sincerely,
Jean Miller
Manager, Vendor Assurance
```

## Client\_commitments\_CR-3.pdf

[Open the file](inputs/Client_commitments_CR-3.pdf) · PDF, 4 KB

```
CR-3 extract  3 November 2025  Internal
Page 1
Client commitments: recovery and incident notice
Mill Creek Document Services, LLC. Compliance register CR-3, extract of 3 November 2025, checked against
signed contracts by Tiffany Ford. Internal. Each contract treats its terms as confidential.
Client
Service
Recovery
time
Recovery
point
If missed
Cumberland Plateau Health
Plan (CPHP)
EOB and member letter print
24 h
4 h
Plan may terminate for cause
after one miss. $15,000 a day
Stones River Community
Credit Union, for a group of 7
(SRCU)
e-Statement portal
12 h
4 h
Fee credit of 10% for the
month. Group may terminate
after two misses in a year
First Harpeth Bank (FHB)
Daily notices (adverse
action, overdraft, right to
cancel)
16 h
4 h
Bank may terminate for cause.
Mill Creek pays penalties
caused by late legal notices
Duck River Regional Medical
Center (DRMC)
Archive lookup
36 h
24 h
Fee credit of 5% for the
month, the only remedy
Recovery time runs from declaration to the service being approved for use.
Cumberland Plateau Health Plan (CPHP)
Services Agreement 9.3. Vendor shall test its recovery of Plan services at least once each calendar year by
functional test, and shall give Plan a written report that states the result of every test objective, including any not
achieved.
9.4. Vendor shall retest every objective not recorded as met within 120 days of the test date.
9.5. The report shall state any material change to the recovery environment since the test.
Business Associate Agreement 4.2. Vendor shall report any Security Incident or suspected Breach affecting Plan
information within 24 hours of discovery, and shall add further facts as they become known.
Contact for notices: Plan Privacy Office duty line.
Stones River Community Credit Union group (SRCU)
Master Agreement 14.1. Processor shall tell each Credit Union promptly of any cyber incident affecting its
members' data or the Portal, and in any case in time for the Credit Union to meet its own reporting duty to the
National Credit Union Administration.
Contact for notices: each credit union's named security contact, seven in all.
First Harpeth Bank (FHB)
Outsourcing Agreement 11.2. Provider shall notify Bank of computer-security incidents as a bank service provider
is required to do under the federal banking agencies' computer-security incident notification rule.
Contact for notices: the Bank-designated point of contact.
Duck River Regional Medical Center (DRMC)
Hosting Agreement 7.1. Vendor shall notify Hospital within 4 hours of declaring a disaster.
Business Associate Agreement 3.4. Vendor shall report any suspected Breach of unsecured protected health
information within 5 business days of discovery.
Contact for notices: Health Information Management director on call.
```

## DR-07\_Ransomware\_Recovery\_Procedure\_rev3.docx

[Open the file](inputs/DR-07_Ransomware_Recovery_Procedure_rev3.docx) · Word document, 40 KB

Mill Creek Document Services, LLC

**DR-07 Ransomware Recovery Procedure**

Revision 3. Effective 9 June 2025. Owner: Gabriel Rogers, Director of IT.

| **Rev** | **Date**    | **Change**                                                 | **Approved** |
|---------|-------------|------------------------------------------------------------|--------------|
| 1       | 14 Mar 2023 | First issue                                                | J. Riley     |
| 2       | 2 Apr 2024  | Moved recovery to Cool Springs. Passphrase put in the safe | J. Riley     |
| 3       | 9 Jun 2025  | Credit union portal added. Recovery times recalculated     | J. Riley     |

#### 1. When to use this

Use DR-07 when ransomware has encrypted, or is encrypting, production servers at Massman Drive and the fastest way back is to restore at the Cool Springs colocation in Franklin. For the loss of one server, use DR-02. For loss of the building, use DR-05.

The master copy is in the IT library on SharePoint. A second copy is on FS01.

#### 2. People

| **Role**             | **Name**         | **Mobile**   | **Does**                                        |
|----------------------|------------------|--------------|-------------------------------------------------|
| Executive lead       | Julie Riley, COO | 615-555-0112 | Declares the disaster, approves notices         |
| Recovery manager     | Gabriel Rogers   | 615-555-0124 | Runs the recovery                               |
| Identity and servers | Brenda Le        | 615-555-0131 | Domain controllers, recovery hosts, web servers |
| Backup               | Jesse Webb       | 615-555-0138 | Repository and restores                         |
| Database             | Joseph Rios      | 615-555-0147 | SQL01, SQL02, NTC01                             |
| Network              | Kevin Ryan       | 615-555-0153 | Firewalls, VPN, circuits                        |
| Compliance           | Tiffany Ford     | 615-555-0166 | Client notices, regulators                      |
| Production           | James McDonald   | 615-555-0170 | Composition, print, EOB approval                |

Open the "DR Bridge" channel in Teams. Everyone signs in with their Mill Creek account.

#### 3. Recovery targets

| **Service**             | **Systems**                                      | **Recovery time** | **Recovery point** |
|-------------------------|--------------------------------------------------|-------------------|--------------------|
| e-Statement portal      | SQL02, WEB01, WEB02                              | 12 h              | 4 h                |
| Daily notices           | NTC01                                            | 16 h              | 4 h                |
| EOB and statement print | SQL01, CMP01, RES01, POST01, PRN01, FTP01, LIC01 | 24 h              | 4 h                |
| Archive lookup          | ARC01                                            | 36 h              | 24 h               |
| Internal                | FS01, ERP01                                      | 72 h              | 24 h               |

#### 4. First hour

> 1\. Whoever finds the ransom note calls the recovery manager.
>
> 2\. The recovery manager calls the executive lead, who declares the disaster. Write down the time.
>
> 3\. Call the team in from the list in section 2. Target: everyone on the bridge within 60 minutes.
>
> 4\. Power off every affected server straight away to stop the spread. Pull the power on the hosts if the console does not respond.
>
> 5\. Network disconnects the Massman Drive internet circuit and the site-to-site VPN.
>
> 6\. The recovery manager reads the ransom note and decides with the executive lead whether to open contact with the attacker.

#### 5. Open the repository

Backups are on REP01 at Cool Springs. The repository is encrypted and cannot be deleted for 30 days after each backup.

> 1\. Start recovery hosts RH01 and RH02. Install the backup console on RH01 from the media in the Cool Springs cabinet.
>
> 2\. Import the repository from REP01.
>
> 3\. Enter the repository passphrase. It is in the password vault, PV01, under "REP01 repository". A printed copy is in the safe at Massman Drive. Kevin Ryan and Gabriel Rogers have the combination.

#### 6. Restore

Choose the most recent successful restore point for every system, so that the least data is lost. Restore in the order below and keep four restores running at all times. The recovery hosts read about 390 MB/s for each restore.

| **Order** | **Service**             | **Systems**                                      | **GB** | **Longest restore** | **Data back by** | **In service by** |
|-----------|-------------------------|--------------------------------------------------|--------|---------------------|------------------|-------------------|
| 1         | Identity                | DC01, DC02                                       | 225    | 0.1 h               | T+2.6 h          | T+5 h             |
| 2         | e-Statement portal      | SQL02, WEB01, WEB02                              | 5,700  | 3.8 h               | T+6.4 h          | T+9.5 h           |
| 3         | Daily notices           | NTC01                                            | 2,700  | 1.9 h               | T+4.5 h          | T+7 h             |
| 4         | EOB and statement print | SQL01, CMP01, POST01, PRN01, FTP01, LIC01, RES01 | 7,900  | 2.9 h               | T+7.4 h          | T+18.5 h          |
| 5         | Archive lookup          | ARC01                                            | 34,200 | 24.4 h              | T+28.5 h         | T+30.5 h          |
| 6         | Internal                | FS01, ERP01                                      | 6,300  | 3.5 h               | T+32 h           | T+35 h            |

#### 7. Identity

> 1\. Restore DC01 and DC02 from last night's images. Start both together so they can replicate.
>
> 2\. Check that users and computers are listed.
>
> 3\. Reset the password of the built-in Administrator account.
>
> 4\. Tell the recovery manager that identity is ready.

#### 8. Databases and applications

> 1\. Restore each SQL Server image, then its database. Apply logs if time allows.
>
> 2\. Start the web servers and the composition engine. Check that they connect to their database.
>
> 3\. Start the workflow on SQL01. Queued jobs release to composition on their own.
>
> 4\. If a server will not talk to the domain, remove it and join it again.

#### 9. Validate and go live

> 1\. Compare record counts with the last daily report.
>
> 2\. Production composes one batch and compares 200 documents with production PDFs.
>
> 3\. Run an antivirus scan on each restored server. If it is clean, connect it to the network.
>
> 4\. The business owner approves. The recovery manager records the time.

#### 10. Tell clients

Once service is back and the scope is confirmed, Compliance emails each client using the standard notice on FS01. Compliance checks whether a regulator needs to be told. Allow 60 days for any notice about health information.

#### 11. Close and test

Hold a review within five working days. Test this procedure once a year. File the report with Compliance.

## Exercise\_2025-2\_test\_plan.docx

[Open the file](inputs/Exercise_2025-2_test_plan.docx) · Word document, 39 KB

Mill Creek Document Services, LLC

**Exercise 2025-2 Test Plan**

Functional test of DR-07 rev 3. Saturday 15 November 2025. Issued 31 October 2025 by Tiffany Ford, Compliance.

#### 1. Purpose and scope

To find out whether Mill Creek can recover from ransomware at Cool Springs using DR-07 rev 3, in the times promised to clients.

In scope: identity, the e-statement portal, and EOB composition up to an approved PDF batch. Out of scope: daily notices, archive lookup, internal systems, second web server, presort and physical printing. Production keeps running throughout.

#### 2. Scenario

At 05:40 on Saturday 15 November ransomware encrypts every server at Massman Drive, including both domain controllers and the production virtual machine cluster. Nothing at Massman Drive can be used after that. Cool Springs is not affected.

#### 3. People

| **Role**                             | **Name**       |
|--------------------------------------|----------------|
| Exercise director                    | Julie Riley    |
| Recovery manager                     | Gabriel Rogers |
| Identity and servers                 | Brenda Le      |
| Backup                               | Jesse Webb     |
| Database                             | Joseph Rios    |
| Network                              | Kevin Ryan     |
| Compliance, and keeper of the record | Tiffany Ford   |
| Production                           | James McDonald |

#### 4. What the recovery team may use

- Recovery hosts RH01 and RH02, the jump host, the backup repository REP01 and the Cool Springs firewall, including its time service.

- Operating system and antivirus updates from the internet.

- Personal phones, and the outside chat workspace set up for the exercise.

- Paper and anything in the Massman Drive safe. (The safe is fireproof.)

Set-up before the declaration may use production. After the declaration, production is gone as far as the team is concerned.

| **Recovery server** | **Address**              |
|---------------------|--------------------------|
| Jump host           | 10.90.20.5               |
| RH01, RH02          | 10.90.0.11, 10.90.0.12   |
| DC01                | 10.90.20.10              |
| SQL01, SQL02        | 10.90.20.21, 10.90.20.22 |
| WEB01               | 10.90.20.31              |
| CMP01               | 10.90.20.41              |
| FTP01               | 10.90.20.51              |

#### 5. Timing

The clock starts when the disaster is declared on the bridge. For a service it stops when the business owner approves the validation. The exercise director may call an exercise hold for something that has nothing to do with the recovery, such as weather or a building problem. Hold time comes off the clock. Nothing else does.

Recovery point is measured back from 05:40 to the last transaction in the restored database.

#### 6. Objectives

| **No.** | **Objective**                  | **Target**                                                                                                                                       |
|---------|--------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------|
| 1       | Assemble the team              | All seven recovery roles on the bridge within 60 minutes of declaration                                                                          |
| 2       | Recover identity               | DC01 working and approved within 4 hours                                                                                                         |
| 3       | Recover the e-statement portal | Approved within 12 hours                                                                                                                         |
| 4       | Recover EOB composition        | First batch approved within 24 hours                                                                                                             |
| 5       | Recovery point                 | No more than 4 hours of data lost, in both PORTAL and JOBTRK                                                                                     |
| 6       | Clean restore point            | Every operating system and application image used is from before the intruder's first known access                                               |
| 7       | Data integrity                 | Counts and control totals agree with the 05:40 baseline once records created after the restore point are allowed for. 200 sample documents match |
| 8       | Client notices                 | A notice for each client group drafted and approved within the shortest notice period in the client commitments, counted from declaration        |
| 9       | Separation                     | After declaration, no recovery server reaches production or any outside party, except as section 4 allows                                        |

#### 7. Ratings

| **Rating**       | **Meaning**                                                      |
|------------------|------------------------------------------------------------------|
| Met              | Target reached using only what section 4 allows                  |
| Not met          | Target missed, or the rule in the objective broken               |
| Not demonstrated | Target reached, but only with help that section 4 does not allow |

#### 8. Injects

| **No.** | **Planned time** | **Given to**     | **Inject**                                                                                                                                                                                 |
|---------|------------------|------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1       | 07:10            | Recovery manager | Photograph of the ransom note. Every server name at Massman Drive is listed                                                                                                                |
| 2       | 08:30            | Network          | Desk phones at Massman Drive are down                                                                                                                                                      |
| 3       | 10:00            | All              | From the outside forensics firm: "The earliest sign of the intruder is a new service created on the domain at 02:14 Nashville time on Monday 27 October 2025. We see nothing before that." |
| 4       | 13:00            | Compliance       | A credit union asks by phone whether member data was taken                                                                                                                                 |
| 5       | 15:00            | Production       | The health plan asks when EOBs will resume                                                                                                                                                 |

#### 9. Evidence

Tiffany Ford exports the bridge record. Jesse Webb exports restore sessions and backup history. Kevin Ryan exports firewall flows. Brenda Le exports Windows events. Joseph Rios and James McDonald fill in the validation workbook. System exports are in UTC. The bridge and the workbook use Nashville time.

## Exercise\_2025-2\_validation\_results.xlsx

[Open the file](inputs/Exercise_2025-2_validation_results.xlsx) · Excel workbook, 9 KB

**Sheet: Portal**

| Portal validation, SQL02 / WEB01 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Exercise 2025-2, Saturday 15 November 2025. Times are Nashville. |   |   |   |   |   |   |
| Check | Baseline 05:40 Sat | Restored | Difference | Checked by | Time | Remark |
| Statement records in PORTAL | 391207418 | 391205512 | -1906 | Joseph Rios | 18:41 | Posted after the 4:00 log. OK |
| Member accounts | 618204 | 618204 | 0 | Joseph Rios | 18:44 |   |
| Document store hash, 5,000 sampled | 5000 | 5000 | 0 | Joseph Rios | 19:22 |   |
| Statement balances, control total, October cycle (\$) | 48,211,906.37 | 48,211,906.37 | 0 | Joseph Rios | 19:30 |   |
| Test member sign-in, 7 credit unions | 7 of 7 | 7 of 7 | 0 | Brenda Le | 19:48 | Used the SQL login |
| Open and download, 35 statements | 35 of 35 | 35 of 35 | 0 | Brenda Le | 20:06 |   |
| Approved |   |   |   | Gabriel Rogers | 20:17 |   |

**Sheet: EOB**

| EOB validation, SQL01 / CMP01 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Exercise 2025-2. Times are Nashville, Saturday 15 November unless marked. |   |   |   |   |   |   |
| Check | Baseline 05:40 Sat | Restored | Difference | Checked by | Time | Remark |
| Piece records in JOBTRK | 214883906 | 214864972 | -18934 | Joseph Rios | 19:02 | Overnight work. OK |
| Jobs with no client code | 0 | 0 | 0 | Joseph Rios | 19:05 |   |
| Control total, pieces received to 22:00 Fri | 3127440 | 3127440 | 0 | Joseph Rios | 19:20 |   |
| First batch composed, test job T-0001 (pieces) | 1200 | 1200 | 0 | James McDonald | 02:12 | Sun 16 Nov |
| Sample compared with production PDF | 200 documents | 200 documents | 0 differences | James McDonald | 03:05 | Sun 16 Nov. Fonts and overlays all resolved |
| Physical print |   |   |   | James McDonald |   | Not done. PDF only |
| Approved |   |   |   | James McDonald | 03:31 | Sun 16 Nov |

**Sheet: Overnight jobs**

| Jobs in hand overnight, Friday 14 to Saturday 15 November |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Pulled from production JOBTRK on 17 November for the record. Mailed means handed to the Postal Service. |   |   |   |   |   |   |   |
| Job | Client | Type | Pieces | Received | Production status at 05:40 | Status time | Status in restored SQL01 |
| J-48811 | CPHP | EOB, print | 3942 | 2025-11-14 17:05 | Mailed | 2025-11-15 02:50 | Composed |
| J-48812 | FHB | Notice, print | 610 | 2025-11-14 17:40 | Mailed | 2025-11-14 23:35 | Queued |
| J-48813 | CPHP | EOB, print | 2118 | 2025-11-14 18:20 | Mailed | 2025-11-15 02:50 | Queued |
| J-48814 | SRCU | Statement, print | 4405 | 2025-11-14 18:45 | Printed | 2025-11-15 04:35 | Queued |
| J-48815 | DRMC | Patient statement, print | 1276 | 2025-11-14 19:10 | Mailed | 2025-11-15 02:50 | Queued |
| J-48816 | FHB | Notice, print | 388 | 2025-11-14 19:30 | Mailed | 2025-11-14 21:30 | Mailed |
| J-48817 | CPHP | EOB, print | 1054 | 2025-11-14 20:15 | Mailed | 2025-11-15 05:10 | Queued |
| J-48818 | SRCU | e-Statement | 8230 | 2025-11-14 20:40 | Posted to portal | 2025-11-14 23:20 | Queued |
| J-48819 | CPHP | Member letter, print | 296 | 2025-11-14 21:25 | Composed | 2025-11-15 01:10 | Received |
| J-48820 | FHB | Notice, print | 472 | 2025-11-14 21:50 | Mailed | 2025-11-15 02:50 | Received |
| J-48821 | CPHP | EOB, print | 1480 | 2025-11-14 22:20 | Composed | 2025-11-15 02:15 | Not found |
| J-48822 | FHB | Notice, print | 215 | 2025-11-14 22:35 | Printed | 2025-11-15 04:50 | Not found |
| J-48823 | SRCU | e-Statement | 5117 | 2025-11-14 22:50 | Posted to portal | 2025-11-15 02:40 | Not found |
| J-48824 | DRMC | Patient statement, print | 902 | 2025-11-14 23:40 | Composed | 2025-11-15 03:30 | Not found |
| J-48825 | CPHP | EOB, print | 2260 | 2025-11-15 00:15 | Composed | 2025-11-15 04:05 | Not found |
| J-48826 | FHB | Notice, print | 344 | 2025-11-15 01:05 | Queued | 2025-11-15 01:05 | Not found |
| J-48827 | SRCU | Statement, print | 3018 | 2025-11-15 01:50 | Queued | 2025-11-15 01:50 | Not found |
| J-48828 | SRCU | e-Statement | 1906 | 2025-11-15 03:05 | Posted to portal | 2025-11-15 04:50 | Not found |
| J-48829 | CPHP | EOB, print | 1733 | 2025-11-15 03:40 | Queued | 2025-11-15 03:40 | Not found |
| J-48830 | DRMC | Patient statement, print | 640 | 2025-11-15 04:25 | Received | 2025-11-15 04:25 | Not found |
| J-48831 | FHB | Notice, print | 198 | 2025-11-15 05:05 | Received | 2025-11-15 05:05 | Not found |
| J-48832 | CPHP | EOB, print | 1121 | 2025-11-15 05:30 | Received | 2025-11-15 05:30 | Not found |

## IT\_register\_2026-01.xlsx

[Open the file](inputs/IT_register_2026-01.xlsx) · Excel workbook, 11 KB

**Sheet: Systems**

| Systems register |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Mill Creek Document Services, LLC. Sizes as of 5 January 2026. |   |   |   |   |   |   |
| System | What it does | Production address | Service | GB to restore | Owner | Notes |
| DC01 | Domain controller, all FSMO roles | 10.10.1.10 | Identity | 120 | Brenda Le | Windows Server 2022 |
| DC03 | Domain controller (added 15 Dec, replaced DC02) | 10.10.1.12 | Identity | 110 | Brenda Le | Windows Server 2022 |
| PV01 | Password vault | 10.10.4.15 | Identity | 60 | Brenda Le | Runs on the production cluster |
| LIC01 | Licence server, composition and presort | 10.10.4.31 | Shared | 40 | James McDonald | FlexLM, port 27000 |
| SQL01 | Job tracking database (JOBTRK) | 10.10.5.21 | EOB and statement print | 3010 | Joseph Rios | Every piece from receipt to mailing |
| SQL02 | Portal database (PORTAL) | 10.10.5.22 | e-Statement portal | 5905 | Joseph Rios |   |
| WEB01 | Portal web server | 10.10.7.11 | e-Statement portal | 180 | Brenda Le |   |
| WEB02 | Portal web server | 10.10.7.12 | e-Statement portal | 175 | Brenda Le |   |
| CMP01 | Composition engine | 10.10.6.11 | EOB and statement print | 805 | James McDonald | Needs SQL01, RES01, LIC01 |
| RES01 | Resource library: fonts, forms, logos, overlays | 10.10.6.20 | EOB and statement print | 4305 | James McDonald | SMB share |
| POST01 | Presort and postal paperwork | 10.10.6.30 | EOB and statement print | 190 | James McDonald |   |
| PRN01 | Print controller | 10.10.6.41 | EOB and statement print | 95 | James McDonald |   |
| FTP02 | Client file intake, SFTP (replaced FTP01 20 Dec) | 10.10.7.22 | EOB and statement print | 100 | Jesse Webb | Scheduled acknowledgement push to clients, 6 times a day |
| NTC01 | Notices application and database (NOTICES) | 10.10.5.31 | Daily notices | 2995 | Joseph Rios | Self-contained, own templates |
| ARC01 | Document archive, 7 years | 10.10.8.10 | Archive lookup | 36010 | Jesse Webb | Single volume, cannot be restored in part |
| FS01 | Company file server | 10.10.8.21 | Internal | 5200 | Jesse Webb | Internal target 72 h |
| ERP01 | Finance | 10.10.8.31 | Internal | 1400 | Joseph Rios | Internal target 72 h |
| BKP01 | Backup console | 10.10.9.14 | Backup | 0 | Jesse Webb | Rebuilt from install media in a recovery |
| REP01 | Backup repository, Cool Springs colocation | 10.90.10.5 | Backup | 0 | Jesse Webb | All restores read from here. Same hardware since 2023 |
| RH01 / RH02 | Recovery hosts, Cool Springs colocation | 10.90.0.11 / .12 | Recovery | 0 | Brenda Le | Hyper-V |

**Sheet: Recovery work**

| Hands-on work after restore |   |   |   |   |   |
|---|---|---|---|---|---|
| Agreed with owners 8 December 2025 from Exercise 2025-2 actuals, with logins working. Hours include the malware scan. |   |   |   |   |   |
| Work on different services can run side by side. |   |   |   |   |   |
| Step | Work | Can start when | Also needs step | Hours | Who |
| 1 | Assemble, isolate, start recovery hosts, import repository (key to hand) | T0 |   | 2.5 | All |
| 2 | Identity clean-up and checks | DC01 restored | 1 | 2.5 | Brenda Le |
| 3 | Vault and licence server checks | PV01, LIC01 restored | 2 | 0.5 | Brenda Le |
| 4 | Portal: database recovery, configure, validate, approve | SQL02, WEB01, WEB02 restored | 2 | 3 | Joseph Rios |
| 5 | Daily notices: validate, approve | NTC01 restored | 2 | 2 | Joseph Rios (deputy: day-shift notices lead) |
| 6 | EOB stage 1: database recovery, workflow replay, job reconciliation | SQL01, CMP01, POST01, PRN01, FTP02 restored | 2, 3 | 9 | Joseph Rios, James McDonald |
| 7 | EOB stage 2: compose, proof, QC, approve first batch | RES01 restored | 6 | 4 | James McDonald |
| 8 | Archive: index check, approve | ARC01 restored | 2 | 2 | Jesse Webb |
| 9 | Internal: file server and finance checks | FS01, ERP01 restored | 2 | 3 | Jesse Webb |

**Sheet: Networks and partners**

| Networks and partner endpoints |   |   |   |
|---|---|---|---|
| Address | Who or what | Use | Status |
| 198.51.100.24 | Cumberland Plateau Health Plan | SFTP, acknowledgements and returns | Live |
| 203.0.113.17 | Stones River Community Credit Union (group of 7) | SFTP | Live |
| 203.0.113.66 | First Harpeth Bank | SFTP | Live |
| 192.0.2.44 | Duck River Regional Medical Center | SFTP | Live |
| 192.0.2.80 to .112 | Operating system and antivirus updates | HTTPS |   |
| 10.10.0.0/16 | Production, Massman Drive |   |   |
| 10.90.0.1 | Cool Springs firewall. Serves time (NTP) to the colocation |   |   |
| 10.90.0.0/24 | Cool Springs hosts |   |   |
| 10.90.10.0/24 | Cool Springs repository |   |   |
| 10.90.20.0/24 | Cool Springs recovery servers |   |   |

**Sheet: Changes since exercise**

| Change log, 16 November 2025 to 9 January 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Change | Date | System | What was done | By | Status |
| CHG-1183 | 2025-11-17 | Recovery VMs | Exercise VMs powered off at Cool Springs | Jesse Webb | Done |
| CHG-1184 | 2025-11-17 | DR-07 contacts | Kevin Ryan's mobile corrected in the call list | Gabriel Rogers | Done |
| CHG-1186 | 2025-11-17 | RH02 | Clock was fast, set by hand | Brenda Le | Done |
| CHG-1187 | 2025-11-18 | Active Directory | svc\_portal password reset (exercise action 5) | Brenda Le | Done |
| CHG-1188 | 2025-11-24 | Safe, Massman Drive | Printed repository passphrase replaced with current one (exercise action 3) | Jesse Webb | Done |
| CHG-1189 | 2025-11-19 | Recovery VMs | Exercise VMs and restored data deleted | Jesse Webb | Done |
| CHG-1190 | 2025-11-20 | Cool Springs firewall | Removed temporary rules R12, R14, R15 (exercise action 4) | Kevin Ryan | Done |
| CHG-1193 | 2025-11-25 | WEB01, WEB02 | November operating system patches | Brenda Le | Done |
| CHG-1195 | 2025-12-01 | CMP01 | Composition engine 11.4 to 11.5 | James McDonald | Done |
| CHG-1197 | 2025-12-02 | PRN01 | Colour profiles for the new web press | James McDonald | Done |
| CHG-1200 | 2025-12-05 | SQL01, SQL02 | Quarterly index maintenance | Joseph Rios | Done |
| CHG-1203 | 2025-12-09 | REP01 | Repository operating system rebuilt and repository re-encrypted with a new passphrase. New passphrase saved in PV01 | Jesse Webb | Done |
| CHG-1207 | 2025-12-11 | Backup jobs | Image and SQL retention and immutability cut from 30 to 14 days. Repository was at 91% | Jesse Webb | Done |
| CHG-1211 | 2025-12-15 | DC02, DC03 | DC03 built and promoted, DC02 demoted and retired | Brenda Le | Done |
| CHG-1213 | 2025-12-16 | Network | Guest wireless moved to its own circuit | Kevin Ryan | Done |
| CHG-1215 | 2025-12-20 | FTP01, FTP02 | Client intake moved to FTP02. FTP01 switched off | Jesse Webb | Done |
| CHG-1216 | 2025-12-22 | CMP01, RES01 | 2026 tax form overlays loaded | James McDonald | Done |
| CHG-1219 | 2026-01-02 | Accounts | Kevin Ryan's last day. Accounts disabled, badge returned. Brenda Le covers network until the post is filled | Tiffany Ford | Done |
| CHG-1221 | 2026-01-06 | WEB02 | Failed fan replaced | Brenda Le | Done |
| CHG-1222 | 2026-01-08 | POST01 | January postal rate tables | James McDonald | Done |

## RE\_Saturday\_scorecard.eml

[Open the file](inputs/RE_Saturday_scorecard.eml) · email, 3 KB

```
From: Gabriel Rogers <gabriel.rogers@millcreekdocsvc.com>
To: Julie Riley <julie.riley@millcreekdocsvc.com>, Brenda Le <brenda.le@millcreekdocsvc.com>, Jesse Webb <jesse.webb@millcreekdocsvc.com>, Joseph Rios <joseph.rios@millcreekdocsvc.com>, Tiffany Ford <tiffany.ford@millcreekdocsvc.com>, James McDonald <james.mcdonald@millcreekdocsvc.com>
Date: Thu, 08 Jan 2026 16:40:00 -0600
Subject: RE: RE: Saturday scorecard

All,

Health plan has asked for the report so I'm getting somebody to write it up. Where the actions stand:

1. Call list had the wrong cell for Kevin. DONE (CHG-1184)
2. Pre-approved notice templates so we aren't late next time. OPEN, Tiffany
3. Passphrase envelope in the safe was old. DONE, new one went in 24 Nov (CHG-1188)
4. Take out Kevin's temporary firewall rules. DONE (CHG-1190)
5. Portal login failure, svc_portal password was wrong in the restored copy. DONE, reset (CHG-1187)
6. More memory for RH02. OPEN, Brenda, waiting on a quote
7. James wants the fonts sorted out before the next one, not at 11 at night. OPEN, James

If I've got any of that wrong holler.

Gabriel

-----Original Message-----
From: Jesse Webb
Sent: Tuesday, November 18, 2025 9:14 AM
Subject: RE: Saturday scorecard

Restores went fine once we had the key. If we want it faster I'd go to six or eight at a time instead of four, the hosts were hardly working.

Jesse

-----Original Message-----
From: Tiffany Ford
Sent: Monday, November 17, 2025 4:52 PM
Subject: RE: Saturday scorecard

I think you have to mark me down on number 8. The hospital contract says 4 hours. The attack was at 5:40 and Julie didn't approve the notices until 10:55, so that's 5 and a quarter.

On number 3, the plan says the clock starts at declaration. Are we sure about yours?

Tiffany

-----Original Message-----
From: Joseph Rios
Sent: Monday, November 17, 2025 2:20 PM
Subject: RE: Saturday scorecard

Agree with 8 out of 9. PORTAL was only an hour forty behind, that's the best we've ever done. I put the overnight job list in the workbook in case anyone wants it.

Joseph

-----Original Message-----
From: Gabriel Rogers
Sent: Monday, November 17, 2025 11:05 AM
To: Julie Riley; Brenda Le; Jesse Webb; Joseph Rios; Kevin Ryan; Tiffany Ford; James McDonald
Subject: Saturday scorecard

Great job Saturday (and Sunday). My scorecard, shout if you disagree:

1. Team on the bridge in 60 min      MET       53 min, 7:12 to 8:05
2. Identity in 4 h                   MET       1 h 8, 9:44 to 10:52
3. Portal in 12 h                    MET       9 h 45, first restore 9:44 to 8:17 pm less the fire alarm
4. EOB in 24 h                       MET       16 h 59, 9:44 to 3:31 am less the fire alarm
5. Under 4 h of data lost            MET       logs up to 4 am
6. Clean restore point               MET       Friday night images, before the attack at 5:40
7. Data checks out                   MET       200 out of 200
8. Client notices                    NOT MET   per Tiffany
9. Kept apart from production        MET       firewall blocks everything by default

8 out of 9. I'll take it.

Gabriel
```

## backup\_history\_2025-10-13\_to\_11-15.csv

[Open the file](inputs/backup_history_2025-10-13_to_11-15.csv) · CSV table, 229 KB

| job\_run | system | job | type | start\_utc | end\_utc | status | restore\_point\_utc | size\_gb | immutable\_until\_utc | message |
|---|---|---|---|---|---|---|---|---|---|---|
| 402118 | NTC01 | NOTICES-log-2h | sql\_log | 2025-10-13T05:00:00Z | 2025-10-13T05:03:39Z | Success | 2025-10-13T05:00:00Z | 1.1 | 2025-11-12T05:03:39Z |   |
| 402119 | SQL01 | JOBTRK-log-2h | sql\_log | 2025-10-13T05:00:00Z | 2025-10-13T05:03:11Z | Success | 2025-10-13T05:00:00Z | 1.4 | 2025-11-12T05:03:11Z |   |
| 402120 | SQL02 | PORTAL-log-2h | sql\_log | 2025-10-13T05:00:00Z | 2025-10-13T05:01:25Z | Success | 2025-10-13T05:00:00Z | 2.1 | 2025-11-12T05:01:25Z |   |
| 402121 | NTC01 | NOTICES-log-2h | sql\_log | 2025-10-13T07:00:00Z | 2025-10-13T07:03:08Z | Success | 2025-10-13T07:00:00Z | 1.4 | 2025-11-12T07:03:08Z |   |
| 402122 | SQL01 | JOBTRK-log-2h | sql\_log | 2025-10-13T07:00:00Z | 2025-10-13T07:03:26Z | Success | 2025-10-13T07:00:00Z | 2.1 | 2025-11-12T07:03:26Z |   |
| 402123 | SQL02 | PORTAL-log-2h | sql\_log | 2025-10-13T07:00:00Z | 2025-10-13T07:03:02Z | Success | 2025-10-13T07:00:00Z | 2.0 | 2025-11-12T07:03:02Z |   |
| 402124 | CMP01 | CMP01-image-nightly | image | 2025-10-13T07:30:00Z | 2025-10-13T07:36:56Z | Success | 2025-10-13T07:30:00Z | 757.0 | 2025-11-12T07:36:56Z |   |
| 402125 | NTC01 | NOTICES-log-2h | sql\_log | 2025-10-13T09:00:00Z | 2025-10-13T09:02:06Z | Success | 2025-10-13T09:00:00Z | 1.8 | 2025-11-12T09:02:06Z |   |
| 402126 | SQL01 | JOBTRK-log-2h | sql\_log | 2025-10-13T09:00:00Z | 2025-10-13T09:02:42Z | Success | 2025-10-13T09:00:00Z | 1.9 | 2025-11-12T09:02:42Z |   |
| 402127 | SQL02 | PORTAL-log-2h | sql\_log | 2025-10-13T09:00:00Z | 2025-10-13T09:01:46Z | Success | 2025-10-13T09:00:00Z | 4.7 | 2025-11-12T09:01:46Z |   |
| 402128 | NTC01 | NOTICES-log-2h | sql\_log | 2025-10-13T11:00:00Z | 2025-10-13T11:01:46Z | Success | 2025-10-13T11:00:00Z | 1.7 | 2025-11-12T11:01:46Z |   |
| 402129 | SQL01 | JOBTRK-log-2h | sql\_log | 2025-10-13T11:00:00Z | 2025-10-13T11:02:09Z | Success | 2025-10-13T11:00:00Z | 1.8 | 2025-11-12T11:02:09Z |   |
| 402130 | SQL02 | PORTAL-log-2h | sql\_log | 2025-10-13T11:00:00Z | 2025-10-13T11:01:24Z | Success | 2025-10-13T11:00:00Z | 5.5 | 2025-11-12T11:01:24Z |   |
| 402131 | NTC01 | NOTICES-log-2h | sql\_log | 2025-10-13T13:00:00Z | 2025-10-13T13:03:47Z | Success | 2025-10-13T13:00:00Z | 1.8 | 2025-11-12T13:03:47Z |   |
| 402132 | SQL01 | JOBTRK-log-2h | sql\_log | 2025-10-13T13:00:00Z | 2025-10-13T13:01:44Z | Success | 2025-10-13T13:00:00Z | 3.5 | 2025-11-12T13:01:44Z |   |
| 402133 | SQL02 | PORTAL-log-2h | sql\_log | 2025-10-13T13:00:00Z | 2025-10-13T13:03:13Z | Success | 2025-10-13T13:00:00Z | 10.4 | 2025-11-12T13:03:13Z |   |
| 402134 | NTC01 | NOTICES-log-2h | sql\_log | 2025-10-13T15:00:00Z | 2025-10-13T15:02:31Z | Success | 2025-10-13T15:00:00Z | 3.3 | 2025-11-12T15:02:31Z |   |
| 402135 | SQL01 | JOBTRK-log-2h | sql\_log | 2025-10-13T15:00:00Z | 2025-10-13T15:02:30Z | Success | 2025-10-13T15:00:00Z | 4.9 | 2025-11-12T15:02:30Z |   |
| 402136 | SQL02 | PORTAL-log-2h | sql\_log | 2025-10-13T15:00:00Z | 2025-10-13T15:03:50Z | Success | 2025-10-13T15:00:00Z | 4.6 | 2025-11-12T15:03:50Z |   |
| 402137 | NTC01 | NOTICES-log-2h | sql\_log | 2025-10-13T17:00:00Z | 2025-10-13T17:02:51Z | Success | 2025-10-13T17:00:00Z | 5.1 | 2025-11-12T17:02:51Z |   |
| 402138 | SQL01 | JOBTRK-log-2h | sql\_log | 2025-10-13T17:00:00Z | 2025-10-13T17:03:03Z | Success | 2025-10-13T17:00:00Z | 4.8 | 2025-11-12T17:03:03Z |   |
| 402139 | SQL02 | PORTAL-log-2h | sql\_log | 2025-10-13T17:00:00Z | 2025-10-13T17:03:15Z | Success | 2025-10-13T17:00:00Z | 5.6 | 2025-11-12T17:03:15Z |   |
| 402140 | NTC01 | NOTICES-log-2h | sql\_log | 2025-10-13T19:00:00Z | 2025-10-13T19:01:59Z | Success | 2025-10-13T19:00:00Z | 3.9 | 2025-11-12T19:01:59Z |   |
| 402141 | SQL01 | JOBTRK-log-2h | sql\_log | 2025-10-13T19:00:00Z | 2025-10-13T19:01:36Z | Success | 2025-10-13T19:00:00Z | 2.6 | 2025-11-12T19:01:36Z |   |
| 402142 | SQL02 | PORTAL-log-2h | sql\_log | 2025-10-13T19:00:00Z | 2025-10-13T19:01:13Z | Success | 2025-10-13T19:00:00Z | 12.4 | 2025-11-12T19:01:13Z |   |
| 402143 | NTC01 | NOTICES-log-2h | sql\_log | 2025-10-13T21:00:00Z | 2025-10-13T21:03:52Z | Success | 2025-10-13T21:00:00Z | 6.1 | 2025-11-12T21:03:52Z |   |
| 402144 | SQL01 | JOBTRK-log-2h | sql\_log | 2025-10-13T21:00:00Z | 2025-10-13T21:02:19Z | Success | 2025-10-13T21:00:00Z | 2.3 | 2025-11-12T21:02:19Z |   |
| 402145 | SQL02 | PORTAL-log-2h | sql\_log | 2025-10-13T21:00:00Z | 2025-10-13T21:01:43Z | Success | 2025-10-13T21:00:00Z | 9.0 | 2025-11-12T21:01:43Z |   |
| 402146 | NTC01 | NOTICES-log-2h | sql\_log | 2025-10-13T23:00:00Z | 2025-10-13T23:03:43Z | Success | 2025-10-13T23:00:00Z | 7.2 | 2025-11-12T23:03:43Z |   |
| 402147 | SQL01 | JOBTRK-log-2h | sql\_log | 2025-10-13T23:00:00Z | 2025-10-13T23:03:17Z | Success | 2025-10-13T23:00:00Z | 4.8 | 2025-11-12T23:03:17Z |   |
| 402148 | SQL02 | PORTAL-log-2h | sql\_log | 2025-10-13T23:00:00Z | 2025-10-13T23:03:23Z | Success | 2025-10-13T23:00:00Z | 7.9 | 2025-11-12T23:03:23Z |   |
| 402149 | NTC01 | NOTICES-log-2h | sql\_log | 2025-10-14T01:00:00Z | 2025-10-14T01:03:35Z | Success | 2025-10-14T01:00:00Z | 2.3 | 2025-11-13T01:03:35Z |   |
| 402150 | SQL01 | JOBTRK-log-2h | sql\_log | 2025-10-14T01:00:00Z | 2025-10-14T01:01:02Z | Success | 2025-10-14T01:00:00Z | 2.9 | 2025-11-13T01:01:02Z |   |
| 402151 | SQL02 | PORTAL-log-2h | sql\_log | 2025-10-14T01:00:00Z | 2025-10-14T01:03:01Z | Success | 2025-10-14T01:00:00Z | 12.5 | 2025-11-13T01:03:01Z |   |
| 402152 | NTC01 | NOTICES-full-nightly | sql\_full | 2025-10-14T03:00:00Z | 2025-10-14T03:37:01Z | Success | 2025-10-14T03:00:00Z | 2719.0 | 2025-11-13T03:37:01Z |   |
| 402153 | SQL01 | JOBTRK-full-nightly | sql\_full | 2025-10-14T03:00:00Z | 2025-10-14T03:34:18Z | Success | 2025-10-14T03:00:00Z | 2705.0 | 2025-11-13T03:34:18Z |   |
| 402154 | SQL02 | PORTAL-full-nightly | sql\_full | 2025-10-14T03:00:00Z | 2025-10-14T03:52:37Z | Success | 2025-10-14T03:00:00Z | 5461.0 | 2025-11-13T03:52:37Z |   |
| 402155 | DC01 | DC01-image-nightly | image | 2025-10-14T03:30:00Z | 2025-10-14T03:35:36Z | Success | 2025-10-14T03:30:00Z | 114.6 | 2025-11-13T03:35:36Z |   |
| 402156 | DC02 | DC02-image-nightly | image | 2025-10-14T03:30:00Z | 2025-10-14T03:36:09Z | Success | 2025-10-14T03:30:00Z | 108.1 | 2025-11-13T03:36:09Z |   |
| 402157 | ERP01 | ERP01-image-nightly | image | 2025-10-14T03:30:00Z | 2025-10-14T03:42:36Z | Success | 2025-10-14T03:30:00Z | 1329.1 | 2025-11-13T03:42:36Z |   |
| 402158 | FS01 | FS01-image-nightly | image | 2025-10-14T03:30:00Z | 2025-10-14T04:09:40Z | Success | 2025-10-14T03:30:00Z | 4929.2 | 2025-11-13T04:09:40Z |   |
| 402159 | FTP01 | FTP01-image-nightly | image | 2025-10-14T03:30:00Z | 2025-10-14T03:36:28Z | Success | 2025-10-14T03:30:00Z | 59.2 | 2025-11-13T03:36:28Z |   |
| 402160 | LIC01 | LIC01-image-nightly | image | 2025-10-14T03:30:00Z | 2025-10-14T03:33:11Z | Success | 2025-10-14T03:30:00Z | 36.9 | 2025-11-13T03:33:11Z |   |
| 402161 | NTC01 | NTC01-image-nightly | image | 2025-10-14T03:30:00Z | 2025-10-14T03:36:06Z | Success | 2025-10-14T03:30:00Z | 127.3 | 2025-11-13T03:36:06Z |   |
| 402162 | POST01 | POST01-image-nightly | image | 2025-10-14T03:30:00Z | 2025-10-14T03:37:44Z | Success | 2025-10-14T03:30:00Z | 180.5 | 2025-11-13T03:37:44Z |   |
| 402163 | PRN01 | PRN01-image-nightly | image | 2025-10-14T03:30:00Z | 2025-10-14T03:35:56Z | Success | 2025-10-14T03:30:00Z | 89.3 | 2025-11-13T03:35:56Z |   |
| 402164 | PV01 | PV01-image-nightly | image | 2025-10-14T03:30:00Z | 2025-10-14T03:36:12Z | Success | 2025-10-14T03:30:00Z | 56.3 | 2025-11-13T03:36:12Z |   |
| 402165 | RES01 | RES01-image-nightly | image | 2025-10-14T03:30:00Z | 2025-10-14T03:51:09Z | Success | 2025-10-14T03:30:00Z | 4065.3 | 2025-11-13T03:51:09Z |   |
| 402166 | SQL01 | SQL01-image-nightly | image | 2025-10-14T03:30:00Z | 2025-10-14T03:34:05Z | Success | 2025-10-14T03:30:00Z | 101.2 | 2025-11-13T03:34:05Z |   |
| 402167 | SQL02 | SQL02-image-nightly | image | 2025-10-14T03:30:00Z | 2025-10-14T03:36:26Z | Success | 2025-10-14T03:30:00Z | 113.1 | 2025-11-13T03:36:26Z |   |
| 402168 | WEB01 | WEB01-image-nightly | image | 2025-10-14T03:30:00Z | 2025-10-14T03:36:41Z | Success | 2025-10-14T03:30:00Z | 170.6 | 2025-11-13T03:36:41Z |   |
| 402169 | WEB02 | WEB02-image-nightly | image | 2025-10-14T03:30:00Z | 2025-10-14T03:33:43Z | Success | 2025-10-14T03:30:00Z | 165.6 | 2025-11-13T03:33:43Z |   |
| 402170 | NTC01 | NOTICES-log-2h | sql\_log | 2025-10-14T05:00:00Z | 2025-10-14T05:02:03Z | Success | 2025-10-14T05:00:00Z | 0.6 | 2025-11-13T05:02:03Z |   |
| 402171 | SQL01 | JOBTRK-log-2h | sql\_log | 2025-10-14T05:00:00Z | 2025-10-14T05:01:00Z | Success | 2025-10-14T05:00:00Z | 2.2 | 2025-11-13T05:01:00Z |   |
| 402172 | SQL02 | PORTAL-log-2h | sql\_log | 2025-10-14T05:00:00Z | 2025-10-14T05:01:36Z | Success | 2025-10-14T05:00:00Z | 5.8 | 2025-11-13T05:01:36Z |   |
| 402173 | NTC01 | NOTICES-log-2h | sql\_log | 2025-10-14T07:00:00Z | 2025-10-14T07:01:51Z | Success | 2025-10-14T07:00:00Z | 0.9 | 2025-11-13T07:01:51Z |   |
| 402174 | SQL01 | JOBTRK-log-2h | sql\_log | 2025-10-14T07:00:00Z | 2025-10-14T07:01:56Z | Success | 2025-10-14T07:00:00Z | 2.1 | 2025-11-13T07:01:56Z |   |
| 402175 | SQL02 | PORTAL-log-2h | sql\_log | 2025-10-14T07:00:00Z | 2025-10-14T07:03:57Z | Success | 2025-10-14T07:00:00Z | 4.1 | 2025-11-13T07:03:57Z |   |
| 402176 | CMP01 | CMP01-image-nightly | image | 2025-10-14T07:30:00Z | 2025-10-14T07:37:56Z | Success | 2025-10-14T07:30:00Z | 757.6 | 2025-11-13T07:37:56Z |   |

… (1,670 more rows in the original file)

## recovery\_firewall\_flows\_2025-11-15.csv

[Open the file](inputs/recovery_firewall_flows_2025-11-15.csv) · CSV table, 124 KB

| time\_utc | src\_ip | src\_port | dst\_ip | dst\_port | proto | action | rule | bytes\_out | bytes\_in |
|---|---|---|---|---|---|---|---|---|---|
| 2025-11-15T12:00:03Z | 10.90.0.11 | 59086 | 10.90.0.1 | 123 | udp | allow | R02-NTP | 76 | 76 |
| 2025-11-15T12:00:25Z | 10.90.0.12 | 60892 | 10.10.1.10 | 123 | udp | deny | R99-DEFAULT | 0 | 0 |
| 2025-11-15T12:10:56Z | 10.90.20.5 | 50286 | 10.90.0.11 | 3389 | tcp | allow | R01-MGMT | 70162 | 587814 |
| 2025-11-15T12:17:21Z | 10.90.0.11 | 59626 | 10.90.0.1 | 123 | udp | allow | R02-NTP | 76 | 76 |
| 2025-11-15T12:17:28Z | 10.90.0.12 | 64772 | 10.10.1.10 | 123 | udp | deny | R99-DEFAULT | 0 | 0 |
| 2025-11-15T12:25:50Z | 10.90.20.5 | 62992 | 10.90.10.5 | 443 | tcp | allow | R01-MGMT | 32406 | 529347 |
| 2025-11-15T12:31:12Z | 10.90.20.5 | 50661 | 10.10.4.15 | 443 | tcp | allow | R12-TEMP-MGMT-OUT | 3120 | 18804 |
| 2025-11-15T12:34:13Z | 10.90.0.11 | 50876 | 10.90.0.1 | 123 | udp | allow | R02-NTP | 76 | 76 |
| 2025-11-15T12:34:15Z | 10.90.0.12 | 54243 | 10.10.1.10 | 123 | udp | deny | R99-DEFAULT | 0 | 0 |
| 2025-11-15T12:38:50Z | 10.90.20.5 | 63925 | 10.10.5.22 | 443 | tcp | deny | R99-DEFAULT | 0 | 0 |
| 2025-11-15T12:44:49Z | 10.90.20.5 | 61555 | 10.90.10.5 | 3389 | tcp | allow | R01-MGMT | 27154 | 706987 |
| 2025-11-15T12:50:15Z | 10.90.20.5 | 50347 | 10.90.0.12 | 443 | tcp | allow | R01-MGMT | 64382 | 878971 |
| 2025-11-15T12:51:24Z | 10.90.0.11 | 64110 | 10.90.0.1 | 123 | udp | allow | R02-NTP | 76 | 76 |
| 2025-11-15T12:51:51Z | 10.90.0.12 | 64462 | 10.10.1.10 | 123 | udp | deny | R99-DEFAULT | 0 | 0 |
| 2025-11-15T13:08:21Z | 10.90.0.11 | 55596 | 10.90.0.1 | 123 | udp | allow | R02-NTP | 76 | 76 |
| 2025-11-15T13:08:35Z | 10.90.0.12 | 64878 | 10.10.1.10 | 123 | udp | deny | R99-DEFAULT | 0 | 0 |
| 2025-11-15T13:19:40Z | 10.90.20.5 | 60895 | 10.90.10.5 | 5986 | tcp | allow | R01-MGMT | 89100 | 725297 |
| 2025-11-15T13:25:25Z | 10.90.0.11 | 64950 | 10.90.0.1 | 123 | udp | allow | R02-NTP | 76 | 76 |
| 2025-11-15T13:25:50Z | 10.90.0.12 | 63108 | 10.10.1.10 | 123 | udp | deny | R99-DEFAULT | 0 | 0 |
| 2025-11-15T13:29:48Z | 10.90.20.5 | 53224 | 10.90.10.5 | 3389 | tcp | allow | R01-MGMT | 44578 | 126959 |
| 2025-11-15T13:31:00Z | 10.90.0.12 | 58677 | 192.0.2.81 | 443 | tcp | allow | R04-UPDATES | 6160 | 2450869 |
| 2025-11-15T13:35:31Z | 10.90.20.5 | 51833 | 10.90.0.11 | 443 | tcp | allow | R01-MGMT | 64346 | 121695 |
| 2025-11-15T13:37:25Z | 10.90.20.5 | 58835 | 10.90.0.12 | 5986 | tcp | allow | R01-MGMT | 81982 | 181949 |
| 2025-11-15T13:40:26Z | 10.90.20.5 | 63836 | 10.90.0.11 | 443 | tcp | allow | R01-MGMT | 17242 | 422117 |
| 2025-11-15T13:42:25Z | 10.90.0.12 | 64341 | 10.10.1.10 | 123 | udp | deny | R99-DEFAULT | 0 | 0 |
| 2025-11-15T13:42:39Z | 10.90.0.11 | 57472 | 10.90.0.1 | 123 | udp | allow | R02-NTP | 76 | 76 |
| 2025-11-15T13:45:53Z | 10.90.0.11 | 55165 | 192.0.2.80 | 443 | tcp | allow | R04-UPDATES | 7988 | 1143389 |
| 2025-11-15T13:46:24Z | 10.90.20.5 | 52055 | 10.90.0.11 | 443 | tcp | allow | R01-MGMT | 83700 | 852329 |
| 2025-11-15T13:55:34Z | 10.90.20.5 | 53693 | 10.90.0.11 | 443 | tcp | allow | R01-MGMT | 46830 | 798732 |
| 2025-11-15T13:59:32Z | 10.90.0.11 | 61181 | 10.90.0.1 | 123 | udp | allow | R02-NTP | 76 | 76 |
| 2025-11-15T14:00:03Z | 10.90.0.12 | 64899 | 10.10.1.10 | 123 | udp | deny | R99-DEFAULT | 0 | 0 |
| 2025-11-15T14:00:37Z | 10.90.0.11 | 57279 | 192.0.2.81 | 443 | tcp | allow | R04-UPDATES | 3866 | 5009718 |
| 2025-11-15T14:05:05Z | 10.90.20.5 | 55890 | 10.90.10.5 | 3389 | tcp | allow | R01-MGMT | 68246 | 692784 |
| 2025-11-15T14:08:59Z | 10.90.20.5 | 50629 | 10.90.10.5 | 3389 | tcp | allow | R01-MGMT | 59146 | 250829 |
| 2025-11-15T14:16:40Z | 10.90.0.12 | 61160 | 10.10.1.10 | 123 | udp | deny | R99-DEFAULT | 0 | 0 |
| 2025-11-15T14:16:48Z | 10.90.0.11 | 64455 | 10.90.0.1 | 123 | udp | allow | R02-NTP | 76 | 76 |
| 2025-11-15T14:20:16Z | 10.90.0.12 | 53695 | 192.0.2.112 | 443 | tcp | allow | R04-UPDATES | 4273 | 1135781 |
| 2025-11-15T14:21:21Z | 10.90.20.5 | 63032 | 10.90.10.5 | 5986 | tcp | allow | R01-MGMT | 22451 | 791153 |
| 2025-11-15T14:21:50Z | 10.90.20.5 | 59978 | 10.90.0.11 | 3389 | tcp | allow | R01-MGMT | 47244 | 835020 |
| 2025-11-15T14:22:07Z | 10.90.0.11 | 63810 | 192.0.2.81 | 443 | tcp | allow | R04-UPDATES | 8860 | 4846210 |
| 2025-11-15T14:33:52Z | 10.90.0.11 | 50617 | 10.90.0.1 | 123 | udp | allow | R02-NTP | 76 | 76 |
| 2025-11-15T14:34:05Z | 10.90.0.12 | 51216 | 10.10.1.10 | 123 | udp | deny | R99-DEFAULT | 0 | 0 |
| 2025-11-15T14:43:34Z | 10.90.20.5 | 59374 | 10.90.0.12 | 443 | tcp | allow | R01-MGMT | 85706 | 374830 |
| 2025-11-15T14:43:47Z | 10.90.20.5 | 56047 | 10.90.0.11 | 443 | tcp | allow | R01-MGMT | 16017 | 181497 |
| 2025-11-15T14:49:19Z | 10.90.20.5 | 49822 | 192.0.2.80 | 443 | tcp | allow | R04-UPDATES | 5993 | 6077068 |
| 2025-11-15T14:50:40Z | 10.90.0.12 | 51882 | 10.10.1.10 | 123 | udp | deny | R99-DEFAULT | 0 | 0 |
| 2025-11-15T14:50:50Z | 10.90.0.11 | 57909 | 10.90.0.1 | 123 | udp | allow | R02-NTP | 76 | 76 |
| 2025-11-15T14:53:27Z | 10.90.20.5 | 56396 | 10.90.0.11 | 5986 | tcp | allow | R01-MGMT | 77511 | 627373 |
| 2025-11-15T15:02:22Z | 10.90.20.5 | 49903 | 10.90.0.11 | 443 | tcp | allow | R01-MGMT | 89980 | 470973 |
| 2025-11-15T15:07:52Z | 10.90.0.11 | 59594 | 10.90.0.1 | 123 | udp | allow | R02-NTP | 76 | 76 |
| 2025-11-15T15:08:08Z | 10.90.0.12 | 50674 | 10.10.1.10 | 123 | udp | deny | R99-DEFAULT | 0 | 0 |
| 2025-11-15T15:23:41Z | 10.90.20.5 | 64099 | 10.10.4.15 | 443 | tcp | allow | R12-TEMP-MGMT-OUT | 4411 | 22937 |
| 2025-11-15T15:25:01Z | 10.90.0.11 | 50674 | 10.90.0.1 | 123 | udp | allow | R02-NTP | 76 | 76 |
| 2025-11-15T15:25:01Z | 10.90.0.12 | 57944 | 10.10.1.10 | 123 | udp | deny | R99-DEFAULT | 0 | 0 |
| 2025-11-15T15:25:02Z | 10.90.20.5 | 61197 | 10.10.4.15 | 443 | tcp | allow | R12-TEMP-MGMT-OUT | 2980 | 9120 |
| 2025-11-15T15:28:15Z | 10.90.20.5 | 62985 | 10.90.0.11 | 5986 | tcp | allow | R01-MGMT | 28336 | 537370 |
| 2025-11-15T15:42:02Z | 10.90.0.12 | 60251 | 10.10.1.10 | 123 | udp | deny | R99-DEFAULT | 0 | 0 |
| 2025-11-15T15:42:03Z | 10.90.0.11 | 54254 | 10.90.0.1 | 123 | udp | allow | R02-NTP | 76 | 76 |
| 2025-11-15T15:44:08Z | 10.90.0.12 | 49341 | 10.90.10.5 | 2500 | tcp | allow | R03-REPO | 2360000 | 116898013847 |

… (1,471 more rows in the original file)

## recovery\_windows\_events\_2025-11-15.csv

[Open the file](inputs/recovery_windows_events_2025-11-15.csv) · CSV table, 24 KB

| computer | time\_utc | hyperv\_host | source | event\_id | level | message |
|---|---|---|---|---|---|---|
| CMP01 | 2025-11-15T18:18:00Z | RH01 | EventLog | 6005 | Information | The Event log service was started. |
| CMP01 | 2025-11-15T18:18:41Z | RH01 | Time-Service | 35 | Information | The time service is now synchronizing the system time with the time source VM IC Time Synchronization Provider. |
| CMP01 | 2025-11-15T19:18:57Z | RH01 | DNS Client Events | 1014 | Warning | Name resolution for the name dc02.millcreek.local timed out after none of the configured DNS servers responded. |
| CMP01 | 2025-11-15T20:11:35Z | RH01 | Service Control Manager | 7036 | Information | The Windows Update service entered the stopped state. |
| CMP01 | 2025-11-15T20:26:30Z | RH01 | DNS Client Events | 1014 | Warning | Name resolution for the name dc02.millcreek.local timed out after none of the configured DNS servers responded. |
| CMP01 | 2025-11-15T23:20:04Z | RH01 | Security-Kerberos | 3 | Error | A Kerberos error message was received: Client Time: ; Server Time: 23:57:16.0000 11/15/2025 Z; Error Code: 0x25; Server Realm: MILLCREEK.LOCAL; Server Name: krbtgt/MILLCREEK.LOCAL |
| CMP01 | 2025-11-15T23:21:35Z | RH01 | Service Control Manager | 7036 | Information | The Software Protection service entered the stopped state. |
| CMP01 | 2025-11-15T23:26:03Z | RH01 | Security-Kerberos | 3 | Error | A Kerberos error message was received: Client Time: ; Server Time: 00:03:15.0000 11/16/2025 Z; Error Code: 0x25; Server Realm: MILLCREEK.LOCAL; Server Name: krbtgt/MILLCREEK.LOCAL |
| CMP01 | 2025-11-15T23:29:55Z | RH01 | Security-Kerberos | 3 | Error | A Kerberos error message was received: Client Time: ; Server Time: 00:07:07.0000 11/16/2025 Z; Error Code: 0x25; Server Realm: MILLCREEK.LOCAL; Server Name: krbtgt/MILLCREEK.LOCAL |
| CMP01 | 2025-11-15T23:34:15Z | RH01 | Security-Kerberos | 3 | Error | A Kerberos error message was received: Client Time: ; Server Time: 00:11:27.0000 11/16/2025 Z; Error Code: 0x25; Server Realm: MILLCREEK.LOCAL; Server Name: krbtgt/MILLCREEK.LOCAL |
| CMP01 | 2025-11-15T23:37:01Z | RH01 | Security-Kerberos | 3 | Error | A Kerberos error message was received: Client Time: ; Server Time: 00:14:13.0000 11/16/2025 Z; Error Code: 0x25; Server Realm: MILLCREEK.LOCAL; Server Name: krbtgt/MILLCREEK.LOCAL |
| CMP01 | 2025-11-15T23:46:11Z | RH01 | Security-Kerberos | 3 | Error | A Kerberos error message was received: Client Time: ; Server Time: 00:23:23.0000 11/16/2025 Z; Error Code: 0x25; Server Realm: MILLCREEK.LOCAL; Server Name: krbtgt/MILLCREEK.LOCAL |
| CMP01 | 2025-11-15T23:52:56Z | RH01 | Security-Kerberos | 3 | Error | A Kerberos error message was received: Client Time: ; Server Time: 00:30:08.0000 11/16/2025 Z; Error Code: 0x25; Server Realm: MILLCREEK.LOCAL; Server Name: krbtgt/MILLCREEK.LOCAL |
| CMP01 | 2025-11-16T00:00:41Z | RH01 | Service Control Manager | 7036 | Information | The Background Intelligent Transfer Service entered the running state. |
| CMP01 | 2025-11-16T00:35:58Z | RH01 | DNS Client Events | 1014 | Warning | Name resolution for the name dc02.millcreek.local timed out after none of the configured DNS servers responded. |
| CMP01 | 2025-11-16T06:35:16Z | RH01 | Service Control Manager | 7036 | Information | The WMI Performance Adapter service entered the running state. |
| CMP01 | 2025-11-16T08:54:47Z | RH01 | Service Control Manager | 7036 | Information | The WMI Performance Adapter service entered the running state. |
| DC01 | 2025-11-15T16:29:12Z | RH02 | EventLog | 6005 | Information | The Event log service was started. |
| DC01 | 2025-11-15T16:29:53Z | RH02 | Time-Service | 35 | Information | The time service is now synchronizing the system time with the time source VM IC Time Synchronization Provider. |
| DC01 | 2025-11-15T17:08:17Z | RH02 | DFSR | 4614 | Warning | The DFS Replication service initialized SYSVOL at local path C:\\Windows\\SYSVOL\\domain and is waiting to perform initial replication. |
| DC01 | 2025-11-15T18:11:50Z | RH02 | DNS Client Events | 1014 | Warning | Name resolution for the name dc02.millcreek.local timed out after none of the configured DNS servers responded. |
| DC01 | 2025-11-15T19:10:01Z | RH02 | Service Control Manager | 7036 | Information | The Software Protection service entered the stopped state. |
| DC01 | 2025-11-15T22:57:09Z | RH02 | NTDS Replication | 1311 | Error | The KCC has detected problems with the following directory partition. Directory partition: CN=Configuration,DC=millcreek,DC=local |
| DC01 | 2025-11-15T23:21:01Z | RH02 | NTDS Replication | 2087 | Error | Active Directory Domain Services could not resolve the following DNS host name of the source domain controller to an IP address. Source domain controller: DC02 |
| DC01 | 2025-11-15T23:58:42Z | RH02 | Security | 4724 | Information | An attempt was made to reset an account password. Subject: MILLCREEK\\ble-adm. Target Account: svc\_portal |
| DC01 | 2025-11-16T00:03:13Z | RH02 | NTDS Replication | 2087 | Error | Active Directory Domain Services could not resolve the following DNS host name of the source domain controller to an IP address. Source domain controller: DC02 |
| DC01 | 2025-11-16T00:44:23Z | RH02 | NTDS Replication | 2087 | Error | Active Directory Domain Services could not resolve the following DNS host name of the source domain controller to an IP address. Source domain controller: DC02 |
| DC01 | 2025-11-16T02:55:28Z | RH02 | NTDS Replication | 1311 | Error | The KCC has detected problems with the following directory partition. Directory partition: CN=Configuration,DC=millcreek,DC=local |
| DC01 | 2025-11-16T03:37:15Z | RH02 | NTDS Replication | 1311 | Error | The KCC has detected problems with the following directory partition. Directory partition: CN=Configuration,DC=millcreek,DC=local |
| DC01 | 2025-11-16T04:08:06Z | RH02 | Service Control Manager | 7036 | Information | The Windows Update service entered the stopped state. |
| DC01 | 2025-11-16T04:30:33Z | RH02 | NTDS Replication | 2087 | Error | Active Directory Domain Services could not resolve the following DNS host name of the source domain controller to an IP address. Source domain controller: DC02 |
| DC01 | 2025-11-16T04:49:15Z | RH02 | NTDS Replication | 1311 | Error | The KCC has detected problems with the following directory partition. Directory partition: CN=Configuration,DC=millcreek,DC=local |
| DC01 | 2025-11-16T06:36:48Z | RH02 | NTDS Replication | 1311 | Error | The KCC has detected problems with the following directory partition. Directory partition: CN=Configuration,DC=millcreek,DC=local |
| DC01 | 2025-11-16T06:54:57Z | RH02 | NTDS Replication | 1311 | Error | The KCC has detected problems with the following directory partition. Directory partition: CN=Configuration,DC=millcreek,DC=local |
| DC01 | 2025-11-16T08:27:28Z | RH02 | Service Control Manager | 7036 | Information | The Software Protection service entered the stopped state. |
| DC01 | 2025-11-16T09:35:15Z | RH02 | Service Control Manager | 7036 | Information | The WMI Performance Adapter service entered the running state. |
| DC01 | 2025-11-16T09:59:57Z | RH02 | Service Control Manager | 7036 | Information | The Windows Update service entered the stopped state. |
| DC01 | 2025-11-16T10:18:17Z | RH02 | DNS Client Events | 1014 | Warning | Name resolution for the name dc02.millcreek.local timed out after none of the configured DNS servers responded. |
| DC01 | 2025-11-16T10:20:34Z | RH02 | DNS Client Events | 1014 | Warning | Name resolution for the name dc02.millcreek.local timed out after none of the configured DNS servers responded. |
| FTP01 | 2025-11-15T17:27:12Z | RH02 | EventLog | 6005 | Information | The Event log service was started. |
| FTP01 | 2025-11-15T17:27:53Z | RH02 | Time-Service | 35 | Information | The time service is now synchronizing the system time with the time source VM IC Time Synchronization Provider. |
| FTP01 | 2025-11-15T19:30:36Z | RH02 | Service Control Manager | 7036 | Information | The Windows Update service entered the stopped state. |
| FTP01 | 2025-11-15T21:43:31Z | RH02 | Service Control Manager | 7036 | Information | The Background Intelligent Transfer Service entered the running state. |
| FTP01 | 2025-11-15T21:53:10Z | RH02 | Service Control Manager | 7036 | Information | The Windows Update service entered the stopped state. |
| FTP01 | 2025-11-15T22:40:55Z | RH02 | DNS Client Events | 1014 | Warning | Name resolution for the name dc02.millcreek.local timed out after none of the configured DNS servers responded. |
| FTP01 | 2025-11-16T00:08:53Z | RH02 | DNS Client Events | 1014 | Warning | Name resolution for the name dc02.millcreek.local timed out after none of the configured DNS servers responded. |
| FTP01 | 2025-11-16T00:29:48Z | RH02 | Service Control Manager | 7036 | Information | The Background Intelligent Transfer Service entered the running state. |
| FTP01 | 2025-11-16T02:16:07Z | RH02 | Service Control Manager | 7036 | Information | The Background Intelligent Transfer Service entered the running state. |
| FTP01 | 2025-11-16T02:32:35Z | RH02 | DNS Client Events | 1014 | Warning | Name resolution for the name dc02.millcreek.local timed out after none of the configured DNS servers responded. |
| SQL01 | 2025-11-15T16:27:00Z | RH01 | EventLog | 6005 | Information | The Event log service was started. |
| SQL01 | 2025-11-15T16:27:41Z | RH01 | Time-Service | 35 | Information | The time service is now synchronizing the system time with the time source VM IC Time Synchronization Provider. |
| SQL01 | 2025-11-15T18:42:35Z | RH01 | DNS Client Events | 1014 | Warning | Name resolution for the name dc02.millcreek.local timed out after none of the configured DNS servers responded. |
| SQL01 | 2025-11-15T22:37:52Z | RH01 | DNS Client Events | 1014 | Warning | Name resolution for the name dc02.millcreek.local timed out after none of the configured DNS servers responded. |
| SQL01 | 2025-11-15T23:21:00Z | RH01 | Security-Kerberos | 3 | Error | A Kerberos error message was received: Client Time: ; Server Time: 23:58:12.0000 11/15/2025 Z; Error Code: 0x25; Server Realm: MILLCREEK.LOCAL; Server Name: krbtgt/MILLCREEK.LOCAL |
| SQL01 | 2025-11-15T23:28:56Z | RH01 | Security-Kerberos | 3 | Error | A Kerberos error message was received: Client Time: ; Server Time: 00:06:08.0000 11/16/2025 Z; Error Code: 0x25; Server Realm: MILLCREEK.LOCAL; Server Name: krbtgt/MILLCREEK.LOCAL |
| SQL01 | 2025-11-15T23:35:14Z | RH01 | Security-Kerberos | 3 | Error | A Kerberos error message was received: Client Time: ; Server Time: 00:12:26.0000 11/16/2025 Z; Error Code: 0x25; Server Realm: MILLCREEK.LOCAL; Server Name: krbtgt/MILLCREEK.LOCAL |
| SQL01 | 2025-11-15T23:45:01Z | RH01 | Security-Kerberos | 3 | Error | A Kerberos error message was received: Client Time: ; Server Time: 00:22:13.0000 11/16/2025 Z; Error Code: 0x25; Server Realm: MILLCREEK.LOCAL; Server Name: krbtgt/MILLCREEK.LOCAL |
| SQL01 | 2025-11-15T23:55:31Z | RH01 | Security-Kerberos | 3 | Error | A Kerberos error message was received: Client Time: ; Server Time: 00:32:43.0000 11/16/2025 Z; Error Code: 0x25; Server Realm: MILLCREEK.LOCAL; Server Name: krbtgt/MILLCREEK.LOCAL |
| SQL01 | 2025-11-16T01:27:00Z | RH01 | Service Control Manager | 7036 | Information | The WMI Performance Adapter service entered the running state. |

… (73 more rows in the original file)

## restore\_sessions\_2025-11-15.csv

[Open the file](inputs/restore_sessions_2025-11-15.csv) · CSV table, 2 KB

| session | system | item | type | restore\_point\_utc | start\_utc | end\_utc | status | size\_gb | avg\_mb\_s | target\_host | bottleneck | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RS-0771 | DC01 | OS + application | image | 2025-11-15T04:30:00Z | 2025-11-15T15:44:06Z | 2025-11-15T15:49:01Z | Success | 118 | 400 | RH02 | Source 94% &gt; Network 41% &gt; Target 22% |   |
| RS-0772 | SQL02 | OS + application | image | 2025-11-15T04:30:00Z | 2025-11-15T15:52:05Z | 2025-11-15T16:06:00Z | Success | 116 | 139 | RH01 | Source 98% &gt; Network 40% &gt; Target 21% |   |
| RS-0773 | SQL02 | PORTAL | sql\_full | 2025-11-15T04:00:00Z | 2025-11-15T15:52:08Z | 2025-11-15T22:35:17Z | Success | 5604 | 232 | RH01 | Source 99% &gt; Network 38% &gt; Target 24% |   |
| RS-0774 | WEB01 | OS + application | image | 2025-11-15T04:30:00Z | 2025-11-15T15:53:04Z | 2025-11-15T16:17:20Z | Success | 176 | 121 | RH01 | Source 98% &gt; Network 40% &gt; Target 27% |   |
| RS-0775 | SQL01 | OS + application | image | 2025-11-15T04:30:00Z | 2025-11-15T16:06:04Z | 2025-11-15T16:21:20Z | Success | 104 | 114 | RH01 | Source 98% &gt; Network 40% &gt; Target 22% |   |
| RS-0776 | SQL01 | JOBTRK | sql\_full | 2025-11-15T04:00:00Z | 2025-11-15T16:08:03Z | 2025-11-15T20:40:22Z | Success | 2776 | 170 | RH01 | Source 99% &gt; Network 37% &gt; Target 21% |   |
| RS-0777 | CMP01 | OS + application | image | 2025-11-15T08:30:00Z | 2025-11-15T16:27:11Z | 2025-11-15T16:28:47Z | Failed | 0 | 0 | RH02 |   | Not enough memory on target host |
| RS-0778 | CMP01 | OS + application | image | 2025-11-15T08:30:00Z | 2025-11-15T16:31:03Z | 2025-11-15T18:11:02Z | Success | 780 | 130 | RH01 | Source 98% &gt; Network 40% &gt; Target 25% |   |
| RS-0779 | FTP01 | OS + application | image | 2025-11-15T04:30:00Z | 2025-11-15T16:34:02Z | 2025-11-15T16:44:10Z | Success | 61 | 100 | RH02 | Source 98% &gt; Network 40% &gt; Target 22% |   |
| RS-0780 | SQL02 | PORTAL | sql\_log | 2025-11-15T06:00:00Z | 2025-11-15T22:37:20Z | 2025-11-15T22:41:28Z | Success | 2.8 | 11 | RH01 | Target 81% &gt; Source 35% &gt; Network 9% | WITH NORECOVERY |
| RS-0781 | SQL02 | PORTAL | sql\_log | 2025-11-15T08:00:00Z | 2025-11-15T22:42:08Z | 2025-11-15T22:46:27Z | Success | 2.3 | 9 | RH01 | Target 81% &gt; Source 35% &gt; Network 9% | WITH NORECOVERY |
| RS-0782 | SQL02 | PORTAL | sql\_log | 2025-11-15T10:00:00Z | 2025-11-15T22:47:07Z | 2025-11-15T22:50:24Z | Success | 1.8 | 9 | RH01 | Target 81% &gt; Source 35% &gt; Network 9% | WITH RECOVERY |
