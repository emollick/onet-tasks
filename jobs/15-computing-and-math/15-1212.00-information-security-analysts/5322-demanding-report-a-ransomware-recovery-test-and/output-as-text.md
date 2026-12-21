# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 1\_Exercise\_2025-2\_Test\_Report.docx

[Open the file](output/1_Exercise_2025-2_Test_Report.docx) · Word document, 46 KB

Mill Creek Document Services, LLC

Ransomware Recovery Test Report

Exercise 2025-2, Saturday 15 and Sunday 16 November 2025

| **To**               | Jean Miller, Manager, Vendor Assurance, Cumberland Plateau Health Plan (the Plan)                                                                                                                  |
|----------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **From**             | Julie Riley, Chief Operating Officer, Mill Creek Document Services, LLC                                                                                                                            |
| **Your reference**   | VA-2026-0031, letter of 6 January 2026. Services Agreement 9.3 to 9.5                                                                                                                              |
| **Procedure tested** | DR-07 Ransomware Recovery Procedure, revision 3, effective 9 June 2025. This is the current revision. Revision 4 has been written from the results of this test and will replace it once approved. |
| **Facts as of**      | 12 January 2026, from the exercise logs and Mill Creek’s change records                                                                                                                            |

#### 1. Summary

Mill Creek tested whether it could recover from a ransomware attack at its second site in Cool Springs, using only what would survive a real attack. **Of nine objectives, one was met, five were not met and three were not demonstrated.** “Not demonstrated” means that the target was reached, but only with help from production systems that would have been lost in a real attack.

What matters most to the Plan:

- **EOB composition is not demonstrated.** The first batch was approved 19 hours 31 minutes after declaration, inside the 24-hour target. To get there, the team took the backup passphrase from the production password vault and used the production font library and licence server.

- **Without the production vault, the backups could not have been opened.** The printed passphrase kept for this purpose was out of date, and nobody on the team had another copy. In a real attack the recovery would have stopped there.

- **A recovery server connected to a Plan system.** It made one automated file transfer to the Plan’s SFTP server during the test. That should not have happened. Section 2 gives the facts.

- **Physical printing, presort and mailing were not tested.**

Every objective that was not met or not demonstrated will be retested by 15 March 2026, which is 120 days from the test. The retest is planned for Saturday 28 February. Section 7 lists the fixes, with names and dates.

#### 2. Plan information and Plan systems

**Plan system contacted.** At 5:22:51 pm Nashville time on Saturday 15 November 2025 (23:22:51 UTC), the restored copy of our client file server opened one SFTP connection to the Plan’s file server. It sent about 48 kilobytes and received about 6 kilobytes. The firewall log shows no other connection to the Plan.

- The cause was a scheduled job that sends file acknowledgements to clients. It came back with the restored server and started by itself. A standing firewall rule at Cool Springs let it out.

- We do not have a record of what the transfer contained. The restored server was deleted on 19 November. We ask the Plan’s SFTP team to look for anything received from Mill Creek at that time and to treat it as test output, not as a valid acknowledgement.

- The record does not show anyone noticing the transfer during the test. We found it in January 2026 in the firewall log while preparing this report. We are telling the Plan’s Privacy Office duty line separately.

**Plan members’ information used.** The job tracking database was restored in full at Cool Springs, and it holds records of the Plan’s print jobs. A test batch of 1,200 EOB pieces was composed to PDF, and 200 were compared with production PDFs. Our record does not say whose members were in that batch, so we are treating it as including Plan members. The recovery servers were switched off on 17 November, and they and the restored data were deleted on 19 November. Nothing was printed or mailed.

Apart from the transfer above and software updates, the firewall log shows no allowed connection from the recovery servers to anyone outside Mill Creek.

#### 3. What was tested and what was not

The scenario: at 5:40 am on Saturday 15 November, ransomware encrypts every server at Massman Drive, our production site. Everything there is lost. Partway through, the team is told that the intruder first got in at 2:14 am on Monday 27 October, 19 days earlier. The attack was simulated. Production kept running throughout.

[TABLE]

#### 4. Result of each objective

| **No.** | **Objective and target**                                                                                                         | **Result**                                                                                            | **Rating**       |
|---------|----------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------|------------------|
| 1       | **Assemble the team.** All seven recovery roles on the bridge within 60 minutes                                                  | Seventh role joined after 69 minutes                                                                  | Not met          |
| 2       | **Recover identity.** Domain controller approved within 4 hours                                                                  | 3 h 40 min, but the backups were opened with a passphrase from the production vault                   | Not demonstrated |
| 3       | **Recover the e-statement portal.** Approved within 12 hours                                                                     | 12 h 17 min. Late by 17 minutes                                                                       | Not met          |
| 4       | **Recover EOB composition.** First batch approved within 24 hours                                                                | 19 h 31 min, but with the production vault, font library and licence server                           | Not demonstrated |
| 5       | **Recovery point.** No more than 4 hours of data lost in both databases                                                          | Portal 1 h 40 min. Job tracking 7 h 40 min                                                            | Not met          |
| 6       | **Clean restore point.** Every server image from before the intruder’s first access                                              | None of the six images was. All were taken 18 to 19 days after it                                     | Not met          |
| 7       | **Data integrity.** Counts and totals agree, and 200 sample documents match                                                      | Counts and totals agree. 200 of 200 matched, but using the production font library and licence server | Not demonstrated |
| 8       | **Client notices.** One for each client group approved within 4 hours, the shortest notice period we have agreed with any client | 3 h 43 min. All four notices approved                                                                 | Met              |
| 9       | **Separation.** No recovery server reaches production or an outside party, except as the test plan allows                        | Three production systems and one Plan system were reached                                             | Not met          |

##### How each result was measured

The test plan starts the clock when the disaster is declared, which was at 7:12 am on 15 November. For a service, the clock stops when its owner approves it. Only a hold called by the exercise director, for something unrelated to the recovery, comes off.

- **One hold was deducted: 48 minutes,** from 11:16 am to 12:04 pm, for a fire alarm at Massman Drive. Restores at Cool Springs kept running during it. It affects objectives 3 and 4 only.

- **One pause was not deducted: 32 minutes,** from 8:56 to 9:28 am, while the team looked for the passphrase. The delay was part of the recovery, so it counts. Deducting it would have turned the portal result into a pass.

| **No.** | **Measurement**                                                                                                                                                                                | **Source**                              |
|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------|
| 1       | 7:12 am to 8:21 am, when the network engineer joined                                                                                                                                           | Bridge record                           |
| 2       | 7:12 am to 10:52 am, when identity was approved                                                                                                                                                | Bridge record, firewall log             |
| 3       | 7:12 am to 8:17 pm is 13 h 5 min, less 48 min                                                                                                                                                  | Bridge record, validation workbook      |
| 4       | 7:12 am to 3:31 am on Sunday is 20 h 19 min, less 48 min                                                                                                                                       | Bridge record, workbook, firewall log   |
| 5       | Back from 5:40 am to the last backup applied. Portal: 4:00 am log. Job tracking: 10:00 pm Friday full backup                                                                                   | Restore sessions, backup history        |
| 6       | Time of each restored image compared with 2:14 am on 27 October. Five were taken at 10:30 pm on 14 November and one at 2:30 am on 15 November                                                  | Restore sessions                        |
| 7       | Restored counts against the 5:40 am baseline. The portal was 1,906 records short and job tracking 18,934. Both gaps equal work created after the restore point. Control totals matched exactly | Validation workbook, overnight job list |
| 8       | 7:12 am to 10:55 am. Nothing in the record shows production being used for this                                                                                                                | Bridge record                           |
| 9       | Allowed connections after 7:12 am, compared with those the plan permits                                                                                                                        | Firewall log                            |

#### 5. What went wrong and why

| **What happened**                                                                                                                                                                                                                                                                                                                         | **Why**                                                                                                                                          | **Action** |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------|------------|
| **The backup passphrase was wrong.** The printed copy did not open the repository. The team read the current one from the production vault, 73 minutes after it was first needed. This breaks the test rules and affects every service recovered.                                                                                         | The passphrase was changed in August 2025 and the printed copy was not. No check would have caught it.                                           | 1          |
| **The portal could not sign in to its database for 90 minutes.** Without that delay it would have met its target. The team first put this down to a wrong account password. The logs show the real cause: the domain controller’s clock was 37 minutes fast, and Windows sign-in stops working when clocks are more than 5 minutes apart. | One of the two recovery hosts took its time from a production server it could not reach, so its clock drifted. The procedure had no clock check. | 2          |
| **A workaround exposed a production password.** To get round the sign-in failure, the team used a database login that production also uses. Its password was typed into the exercise’s chat workspace.                                                                                                                                    | Revision 3 does not say how to handle passwords during a recovery.                                                                               | 3          |
| **Servers were restored from images that could have held the intruder’s tools.** Images from before 27 October existed for all six servers and were not used.                                                                                                                                                                             | Revision 3 says to use the most recent restore point. Nobody changed course when the date of first access was given.                             | 4, 7       |
| **Restores were slower than planned.** The portal database took 6 h 43 min to restore.                                                                                                                                                                                                                                                    | The repository reads about 400 megabytes a second in total. Revision 3 assumed nearly that for each of four restores at once.                    | 5, 7       |
| **Job tracking lost 7 h 40 min of data.** Later log backups existed, up to 4:00 am, but were not applied.                                                                                                                                                                                                                                 | One person was recovering both databases, and revision 3 makes the logs optional.                                                                | 6, 7       |
| **The job list was out of date as a result.** Three Plan jobs already mailed that night (7,114 pieces) showed as not mailed. Four Plan jobs received after 10:00 pm (6,594 pieces) were missing. In a real recovery we could have mailed EOBs twice or missed some.                                                                       | Revision 3 releases queued jobs automatically, with no check against what has already been mailed.                                               | 6, 7       |
| **EOBs would not compose without production.** Pages had no fonts or logos until the production font library and licence server were opened to the recovery site.                                                                                                                                                                         | Neither server was on the list to be restored in the test, and the gap was not seen until 11:06 pm.                                              | 8          |
| **A file went to the Plan’s SFTP server** (section 2).                                                                                                                                                                                                                                                                                    | An automatic job was left on and a standing firewall rule allowed it.                                                                            | 9          |
| **One of the seven roles was late.**                                                                                                                                                                                                                                                                                                      | The call list had an old mobile number.                                                                                                          | 10         |
| **A recovery host ran out of memory.** One restore failed and was moved to the other host within 4 minutes.                                                                                                                                                                                                                               | The host does not have enough memory. A full recovery needs more servers than this test did.                                                     | 11         |

#### 6. Changes to the recovery environment since the test

These are the changes since 16 November 2025 that we consider material. Revision 4 of DR-07 takes them into account.

| **Date**     | **Change**                                                                        | **What it means**                                                                                                                                                               |
|--------------|-----------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 20 Nov       | The three temporary firewall rules opened for the test were removed               | The separate standing rule that allowed the transfer to the Plan was not part of this change. See action 9                                                                      |
| 9 Dec        | Backup repository rebuilt and re-encrypted with a new passphrase                  | The printed passphrase had been corrected on 24 November. Our records do not show it being replaced again, so **the problem found in the test may have returned.** See action 1 |
| 11 Dec       | Backups kept for 14 days, down from 30                                            | **This makes recovery weaker.** In the test scenario the intruder had been inside for 19 days. With 14 days of backups there would be no clean image to restore. See action 4   |
| 1 and 22 Dec | EOB composition software updated from 11.4 to 11.5. 2026 tax form overlays loaded | The 200-document comparison was made on the older version and will be repeated                                                                                                  |
| 15 Dec       | Second domain controller replaced                                                 | Restore instructions changed                                                                                                                                                    |
| 20 Dec       | Client file server replaced. It runs the same scheduled acknowledgement job       | See action 9                                                                                                                                                                    |
| 2 Jan        | The network engineer left. Another member of the team is covering the role        | One person now holds two recovery roles. See action 12                                                                                                                          |

#### 7. What we are doing about it

[TABLE]

**Retest.** Services Agreement 9.4 requires a retest of every objective not recorded as met within 120 days. That covers objectives 1 to 7 and 9, and the last day is Sunday 15 March 2026. We will test on Saturday 28 February and hold Saturday 14 March in reserve. EOB composition will be tested with no production system in reach, and the retest will add presort and a small print run.

**What revision 4 expects.** On measured restore speeds, revision 4 plans for EOB approval about 23 hours after declaration, against the 24-hour commitment. This is a calculation and leaves one hour to spare. It depends on having a clean image to restore and on the recovery hosts being large enough. The retest will show whether it holds.

Revision 4 also plans about 5 hours for identity, because it adds the work of removing an intruder’s access. The 4-hour objective in this test was our own target. We would like to agree the retest target with the Plan beforehand.

#### 8. Approval

This report states the result of every objective in the Exercise 2025-2 test plan, including those not achieved.

[TABLE]

#### Appendix. Timeline

Nashville time. Compiled from the bridge record, restore sessions and firewall log.

| **Time**           | **Event**                                                            |
|--------------------|----------------------------------------------------------------------|
| **Sat 15 Nov**     |                                                                      |
| 5:40 am            | Simulated attack                                                     |
| 7:12               | Disaster declared. Clock starts                                      |
| 8:14               | Repository asks for the passphrase. The printed copy fails           |
| 8:21               | Network engineer joins. All seven roles present                      |
| 9:23 to 9:27       | Passphrase read from the production vault. Repository opened         |
| 9:44               | First restore starts                                                 |
| 10:02              | Team told that the intruder first got in on 27 October               |
| 10:52              | Identity approved                                                    |
| 10:55 am           | Four client notices approved                                         |
| 11:16 to 12:04 pm  | Fire alarm at Massman Drive. Clock on hold                           |
| 2:41 pm            | Job tracking database restored                                       |
| 4:35               | Portal database restored                                             |
| 4:59               | Portal cannot sign in to its database                                |
| 5:22               | Restored file server connects to the Plan’s SFTP server              |
| 6:29               | Portal working, using a database login shared with production        |
| 8:17 pm            | Portal approved                                                      |
| 11:06 pm           | Test EOBs have no fonts or logos                                     |
| 11:23 and 11:30 pm | Connections opened to the production font library and licence server |
| **Sun 16 Nov**     |                                                                      |
| 2:12 am            | 1,200 test pieces composed                                           |
| 3:05               | 200 of 200 sample documents match                                    |
| 3:31               | EOB batch approved. Test ends                                        |

## 2\_DR-07\_Ransomware\_Recovery\_Procedure\_rev4.docx

[Open the file](output/2_DR-07_Ransomware_Recovery_Procedure_rev4.docx) · Word document, 115 KB

Mill Creek Document Services, LLC

DR-07 Ransomware Recovery Procedure

Revision 4. Takes effect when approved below. Owner: Gabriel Rogers, Director of IT.

| **Rev** | **Date**    | **Change**                                                                                                                                                                         | **Approved** |
|---------|-------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------|
| 1       | 14 Mar 2023 | First issue                                                                                                                                                                        | J. Riley     |
| 2       | 2 Apr 2024  | Moved recovery to Cool Springs. Passphrase put in the safe                                                                                                                         | J. Riley     |
| 3       | 9 Jun 2025  | Credit union portal added. Recovery times recalculated                                                                                                                             | J. Riley     |
| 4       |             | Rewritten after Exercise 2025-2. New restore order and times. Clean restore points, clock checks, job checks and early client notices added. Systems and people as of January 2026 |              |

[TABLE]

#### 1. When to use this

Use DR-07 when ransomware has encrypted, or is encrypting, production servers at Massman Drive and the fastest way back is to restore at the Cool Springs colocation in Franklin. For the loss of one server, use DR-02. For loss of the building, use DR-05.

Work from paper. SharePoint and FS01 hold copies, but neither can be relied on in an attack. Section 15 says where the printed copies are kept.

#### 2. People

| **Role**             | **Name**                                     | **Mobile**   | **Does**                                       | **Cover**                              |
|----------------------|----------------------------------------------|--------------|------------------------------------------------|----------------------------------------|
| Executive lead       | Julie Riley, COO                             | 615-555-0112 | Declares the disaster, approves notices        | Gabriel Rogers                         |
| Recovery manager     | Gabriel Rogers                               | 615-555-0124 | Runs the recovery, keeps the clock sheet       | James McDonald, until T+10:00          |
| Identity and servers | Brenda Le                                    | 615-555-0131 | Domain controller, recovery hosts, web servers | Jesse Webb                             |
| Network              | Brenda Le (post vacant since 2 January 2026) | 615-555-0131 | Firewalls, VPN, circuits                       | Jesse Webb                             |
| Backup               | Jesse Webb                                   | 615-555-0138 | Repository and restores                        | Brenda Le                              |
| Database             | Joseph Rios                                  | 615-555-0147 | SQL01, SQL02, NTC01                            | Day-shift notices lead, for NTC01 only |
| Compliance           | Tiffany Ford                                 | 615-555-0166 | Client notices, regulators, the record         | Julie Riley                            |
| Production           | James McDonald                               | 615-555-0170 | Composition, print, EOB approval               | None named                             |

**Bridge.** Use the outside chat workspace and a phone bridge. Do not use Teams or Mill Creek email. They depend on accounts the intruder may hold. Join from a personal phone.

**Passwords.** Never type a password or passphrase into chat. Read it out by phone, or hand it over on paper.

#### 3. First hour

| **Step** | **Who**                      | **Do this**                                                                                                                                                                                                                               | **Done when**                              |
|----------|------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------|
| ☐ 3.1    | Whoever finds it             | Do not switch the server off or log in to it. Photograph the screen. Call the recovery manager. If there is no answer in 10 minutes, call the executive lead. Whoever answers **calls Network first**, then Identity and servers.         | Network has been called                    |
| ☐ 3.2    | Network                      | **Cut the connections.** Disconnect the Massman Drive internet circuit and the site-to-site VPN. At the Cool Springs firewall, block all traffic to and from 10.10.0.0/16. This protects REP01. Do it before the rest of the call round.  | REP01 cannot be reached from Massman Drive |
| ☐ 3.3    | Identity and servers         | **Unplug the network from every affected server and host, and leave them running.** Their memory may hold evidence or keys. Power a server off only if it is still encrypting and you cannot disconnect it.                               | Every server is off the network            |
| ☐ 3.4    | Recovery manager             | Call the executive lead, who declares the disaster. If she cannot be reached in 15 minutes, the recovery manager declares. **Write the time on the clock sheet (Appendix D). That is T0.** The hospital’s 4-hour notice clock starts now. | T0 is written down                         |
| ☐ 3.5    | Recovery manager             | Open the bridge. Call everyone in section 2 by phone. At 20 minutes, call cover for anyone missing. Do not wait for the last person before going on.                                                                                      | All roles present by T+1:00                |
| ☐ 3.6    | Compliance                   | Open the record and keep it with times. **Start section 4 now.**                                                                                                                                                                          | Record running                             |
| ☐ 3.7    | Executive lead               | Call the cyber insurer, outside counsel and the forensics firm, then the FBI if counsel agrees. Nobody replies to the attacker except through counsel and the insurer.                                                                    | Forensics firm engaged                     |
| ☐ 3.8    | Recovery manager             | Ask the forensics firm: **“What is the earliest sign of the intruder, to the minute, and in which time zone?”** Ask again every hour until there is an answer.                                                                            | Answer is on the clock sheet               |
| ☐ 3.9    | Backup, Identity and servers | Go to Cool Springs. The recovery manager sends one person to the Massman Drive safe for the sealed pack.                                                                                                                                  | Sealed pack in hand at Cool Springs        |

#### 4. Tell clients

Do this while the restores run. Do not wait for service to come back or for the full facts. Call first, then send the written notice from a mailbox outside Mill Creek’s systems.

[TABLE]

| **Step** | **Who**        | **Do this**                                                                                                                                                                                      | **Done when**                         |
|----------|----------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------|
| ☐ 4.1    | Compliance     | Fill in the notice below, once for each client. Say only what is known.                                                                                                                          | Drafts ready by T+2:00                |
| ☐ 4.2    | Executive lead | Approve the notices.                                                                                                                                                                             | Approved by T+2:30                    |
| ☐ 4.3    | Compliance     | Make the calls in the order above. Write down who answered and when. Then send the written notice.                                                                                               | All four client groups told by T+4:00 |
| ☐ 4.4    | Compliance     | Ask each client to hold new files and keep a list of everything sent since 6:00 pm the evening before. Section 11 needs it.                                                                      | Lists requested                       |
| ☐ 4.5    | Compliance     | Update every client at the times promised. If a service will be late, say so as soon as it is known. **Tell the hospital on the first call that archive lookup will pass 36 hours** (section 7). | Each update is in the record          |
| ☐ 4.6    | Compliance     | With counsel, decide whether any regulator, state or individual notice is due. Client contracts are stricter than the 60 days allowed by federal health privacy rules. Work to the contracts.    | Decision is in the record             |

[TABLE]

#### 5. Open the repository

Finish by **T+2:30**. Backups are on REP01 (10.90.10.5). They are encrypted and cannot be deleted for 14 days after each backup.

| **Step** | **Who**              | **Do this**                                                                                                                                                                                                                  | **Done when**                               |
|----------|----------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------|
| ☐ 5.1    | Network              | Check the Cool Springs firewall against Appendix B. **Turn off rule R21-OUT-SFTP.**                                                                                                                                          | Rules match Appendix B                      |
| ☐ 5.2    | Identity and servers | Start RH01 and RH02 with the logins in the sealed pack. Write down the free memory and disk on each. Place servers as in Appendix A.                                                                                         | Both hosts running                          |
| ☐ 5.3    | Identity and servers | **Check the clocks.** On each host run w32tm /query /source. It must show 10.90.0.1. If not, run w32tm /config /manualpeerlist:10.90.0.1 /syncfromflags:manual /update then w32tm /resync /force. Compare both with a phone. | Both hosts are within 1 minute of the phone |
| ☐ 5.4    | Backup               | Install the backup console on RH01 from the media in the Cool Springs cabinet. Import the repository from REP01.                                                                                                             | Console asks for the passphrase             |
| ☐ 5.5    | Backup               | Enter the passphrase from the sealed pack. Do not look for it in PV01. The vault is on the encrypted cluster, and its backup is inside this repository.                                                                      | Restore points are listed                   |

| **If the passphrase is refused:** type it again from the paper, then try the other sealed pack. Ask Jesse Webb, who set the current one on 9 December 2025. If none of that works, the backups cannot be opened. Tell the executive lead at once and call the backup vendor. Do not reconnect production to fetch it. |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

#### 6. Choose clean restore points

Server images carry programs, and may carry the intruder’s. Databases carry data. They are chosen differently.

| **Step** | **Who**          | **Do this**                                                                                                                                                                                                                       | **Done when**                                                 |
|----------|------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------|
| ☐ 6.1    | Recovery manager | Write the time of the intruder’s first access in both Nashville time and UTC. Nashville is UTC−6 in winter and UTC−5 in summer.                                                                                                   | Both are on the clock sheet                                   |
| ☐ 6.2    | Backup           | **Server images:** for each server, pick the newest successful image from **before** that time. Check every server separately. A failed night means going back one more. CMP01 is imaged at 2:30 am, four hours after the others. | One image chosen for each server. A second person has checked |
| ☐ 6.3    | Backup           | **Databases** (JOBTRK, PORTAL, NOTICES): use the newest full backup, then **every** log after it up to the encryption. Never skip the logs. They run every 2 hours and cost minutes.                                              | Full and logs listed for each                                 |
| ☐ 6.4    | Backup           | **File data** on RES01, FS01 and ARC01: restore the clean image. Then copy in files changed since, from the newest image, after a malware scan. RES01 needs its newest forms and overlays.                                        | List of files to bring forward                                |

**If the time of first access is not known yet,** use the oldest image available for each server and start the restores. Databases take most of the time and do not depend on the answer. If a server’s image later proves too new, restore that image again. DC01 takes 5 minutes.

**If no image is old enough.** Backups are kept for 14 days as of 11 December 2025. An intruder who has been inside longer leaves no clean image. Then:

- Rebuild each server from Windows Server and application install media, and restore only its data.

- DC01 cannot be rebuilt that way without losing every account. Use its oldest image, do all of section 8, and have the forensics firm clear it before anything joins it.

- **The times in section 7 no longer hold.** Tell the executive lead and Compliance straight away. Rebuild in the same order.

**Worked example, from the 2025 exercise.** First access was 2:14 am on Monday 27 October. Most servers had a clean image from 10:30 pm on Sunday 26 October. SQL01’s image failed that night, so its clean image was Saturday 25 October. CMP01’s Monday image was taken 16 minutes after first access, so its clean image was 2:30 am on Sunday 26 October.

#### 7. Restore order and times

REP01 reads about **400 MB/s in total**, however many restores are running. Start up to four restores inside a wave, and start the next wave only when every restore in the current one has finished. If a wave is late, keep this order.

| **Wave** | **Systems**                        | **GB** | **Starts** | **Data back** | **Latest it can finish** |
|----------|------------------------------------|--------|------------|---------------|--------------------------|
| 1        | DC01, alone                        | 120    | T+2:30     | T+2:35        | T+3:35                   |
| 2        | PV01, LIC01                        | 100    | T+2:35     | T+2:45        | T+3:40                   |
| 3        | SQL02, WEB01, WEB02                | 6,260  | T+2:45     | T+7:05        | T+8:05                   |
| 4        | SQL01, CMP01, POST01, PRN01, FTP02 | 4,200  | T+7:05     | T+10:00       | T+11:00                  |
| 5        | NTC01                              | 2,995  | T+10:00    | T+12:05       | T+14:00                  |
| 6        | RES01                              | 4,305  | T+12:05    | T+15:05       | T+20:00                  |
| 7        | ARC01                              | 36,010 | T+15:05    | T+40:05       | Misses 36 h. See below   |
| 8        | FS01, ERP01                        | 6,600  | T+40:05    | T+44:40       | T+69:00                  |

Wave 2 includes time for another 110 GB. This is DC03’s share, held back in case DC01 will not start. Otherwise DC03 is not restored. Build a new second domain controller from install media after wave 8.

| **Service**             | **Promised** | **Data loss allowed** | **Planned approval** | **Margin**              |
|-------------------------|--------------|-----------------------|----------------------|-------------------------|
| Identity                | None         | None                  | T+5:05               | Every service needs it  |
| e-Statement portal      | 12 h         | 4 h                   | T+10:05              | 1 h 55 min              |
| Daily notices           | 16 h         | 4 h                   | T+14:05              | 1 h 55 min              |
| EOB and statement print | 24 h         | 4 h                   | T+23:00              | 1 h. **Watch this one** |
| Archive lookup          | 36 h         | 24 h                  | **T+42:05**          | **Late by about 6 h**   |
| Internal                | 72 h         | 24 h                  | T+47:40              | 24 h 20 min             |

(picture)

##### Archive lookup cannot meet 36 hours

ARC01 is one 36 TB volume and cannot be restored in part. It takes 25 hours to read even with the repository to itself. Put last among client services, it is approved at about T+42. Moved earlier, it would make the portal, notices or EOBs late. Those clients can end their contracts. The hospital’s only remedy is a 5% fee credit for the month. So archive goes last, and the hospital is told on the first call.

The fix is a separate copy of ARC01 at Cool Springs on its own storage, so that its restore does not share REP01. Archive could then be back at about T+30. Also, the backup history we hold (13 October to 15 November 2025) shows **no backup of ARC01 at all**. Until one is proven, treat archive recovery as unconfirmed.

##### Why EOBs go ahead of daily notices

EOBs need 13 hours of work after their data is back, and notices need 2. In revision 3’s order, EOBs would be approved at T+25 at best, after the 24-hour limit. In this order, both make it.

##### Who is busy when

| **Person**     | **Working**                                                                 | **Can rest**     |
|----------------|-----------------------------------------------------------------------------|------------------|
| Brenda Le      | T0 to T+5:35 (network, hosts, identity, vault), then on call                | After T+6:00     |
| Joseph Rios    | T+7:05 to T+10:05 on the portal, then T+10:00 to T+19:00 on EOB stage 1     | T+3:00 to T+7:00 |
| Notices lead   | T+12:05 to T+14:05. Joseph is on EOBs then, so someone else must do notices | Until T+11:00    |
| James McDonald | T+10:00 to T+23:00. Covers recovery manager before that only if needed      | T+3:00 to T+9:30 |
| Jesse Webb     | T0 to T+15:05, then checks the archive restore every 4 hours                | Between checks   |

#### 8. Identity

Start when DC01 is back, at about T+2:35. Allow 2 h 30 min. Planned approval is T+5:05.

| **Step** | **Who**              | **Do this**                                                                                                                                                                                              | **Done when**                         |
|----------|----------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------|
| ☐ 8.1    | Identity and servers | Start DC01 on the recovery network only. Set its DNS server to its own address, 10.90.20.10.                                                                                                             | Brenda can log on                     |
| ☐ 8.2    | Identity and servers | **Check the clock** against a phone. If it is out, fix the host first (step 5.3), then run w32tm /resync /force on DC01.                                                                                 | DC01 is within 1 minute of both hosts |
| ☐ 8.3    | Identity and servers | DC01 waits for a partner that is not coming. Mark its SYSVOL copy as authoritative (DFSR, msDFSR-Options=1) and restart the DFSR service.                                                                | DFSR event 4602 logged, SYSVOL shared |
| ☐ 8.4    | Identity and servers | Remove DC03 from the directory (metadata cleanup), and any DC02 entries. Run netdom query fsmo.                                                                                                          | DC01 holds all five roles             |
| ☐ 8.5    | Identity and servers | Remove what the intruder left: new services, accounts, group memberships, scheduled tasks and policies. Use the forensics firm’s list.                                                                   | List is cleared                       |
| ☐ 8.6    | Identity and servers | Reset passwords: krbtgt twice, the built-in Administrator, every domain admin, the directory restore mode password, and **every service account**, including svc_portal. Write them on the sealed sheet. | All reset                             |
| ☐ 8.7    | Identity and servers | Run a malware scan, then dcdiag. Errors about DC03 are expected until it is rebuilt. Check that users and computers are listed.                                                                          | Scan clean                            |
| ☐ 8.8    | Identity and servers | Point the DNS record of each restored server at its Cool Springs address (Appendix A). Otherwise servers look for production.                                                                            | Names resolve to 10.90.20.x           |
| ☐ 8.9    | Recovery manager     | Approve identity.                                                                                                                                                                                        | Time is on the clock sheet            |

##### For every other server, as it comes up

Leave it on its image’s local login until identity is approved. Then set its DNS to 10.90.20.10, check its clock, scan it, and run Test-ComputerSecureChannel.

| **If you see**                                                                       | **It means**                                                                           | **Do this**                                                                                                  |
|--------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------|
| “Login is from an untrusted domain”, “SSPI handshake failed”, or Kerberos error 0x25 | **The clocks disagree.** Windows sign-in fails when they are more than 5 minutes apart | Run w32tm /stripchart /computer:10.90.20.10 /samples:3 /dataonly. Fix the host clock, then resync the server |
| Clocks agree, but Test-ComputerSecureChannel says False                              | The server’s own password is out of step with DC01                                     | Run Test-ComputerSecureChannel -Repair -Credential MILLCREEK\\admin\>                                        |
| Login failed for one service account                                                 | The old password is still in use                                                       | Set the password from step 8.6 in that service                                                               |

**Do not** take a server off the domain and rejoin it. **Do not** switch on SQL logins to get round a sign-in failure. In the exercise, both were tried when the cause was the clock, and the portal missed its time.

#### 9. Vault, licences and portal

##### Vault and licence server: T+5:05 to T+5:35

| **Step** | **Who**                          | **Do this**                                                                                                                         | **Done when**          |
|----------|----------------------------------|-------------------------------------------------------------------------------------------------------------------------------------|------------------------|
| ☐ 9.1    | Identity and servers             | Start PV01. It holds passwords as they were on the date of its image. Update it from the sealed sheet.                              | Vault opens            |
| ☐ 9.2    | Production, Identity and servers | Start LIC01 with **the same network hardware (MAC) address it has in production**. Licences are often tied to it. Check port 27000. | LIC01 issues a licence |

##### Portal: T+7:05 to T+10:05

| **Step** | **Who**              | **Do this**                                                                                                                                        | **Done when**                                               |
|----------|----------------------|----------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------|
| ☐ 9.3    | Database             | Restore PORTAL: the full backup, then every log. Use NORECOVERY for each, and RECOVERY for the last. Run DBCC CHECKDB while the next steps go on.  | Time of last record is on the clock sheet. 4 h loss at most |
| ☐ 9.4    | Identity and servers | Start WEB01 and WEB02. Connect them to SQL02 with the normal service account.                                                                      | Portal signs in to its database                             |
| ☐ 9.5    | Database             | Compare statement records, member accounts and balance totals with the last daily report. Explain every difference. Check a 5,000-document sample. | Every difference is explained                               |
| ☐ 9.6    | Identity and servers | Sign in as a test member for each of the seven credit unions. Open and download 35 statements.                                                     | 7 of 7, and 35 of 35                                        |
| ☐ 9.7    | Recovery manager     | Approve the portal. Go to section 13.                                                                                                              | Approved by T+10:05                                         |

#### 10. Daily notices

T+12:05 to T+14:05. **This has never been tested.** The day-shift notices lead does it, because Joseph Rios is on EOBs. Adverse action, overdraft and right-to-cancel notices carry legal deadlines.

| **Step** | **Who**      | **Do this**                                                                                                                             | **Done when**             |
|----------|--------------|-----------------------------------------------------------------------------------------------------------------------------------------|---------------------------|
| ☐ 10.1   | Notices lead | Restore NOTICES with every log, as in step 9.3. Hold all output.                                                                        | 4 h loss at most          |
| ☐ 10.2   | Notices lead | List every First Harpeth Bank job since 6:00 pm the evening before. Mark each one mailed or not mailed, using the method in section 11. | List signed by two people |
| ☐ 10.3   | Notices lead | Compose one of each notice type and compare it with a past notice. NTC01 has its own templates.                                         | All match                 |
| ☐ 10.4   | Compliance   | Give the bank a list of any notice that may miss its legal date.                                                                        | Bank told                 |
| ☐ 10.5   | Notices lead | Approve. The recovery manager records the time.                                                                                         | Approved by T+14:05       |

#### 11. EOB and statement print

##### Stage 1: T+10:00 to T+19:00

| **Step** | **Who**              | **Do this**                                                                                                                                                                                                                                                     | **Done when**                                |
|----------|----------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------|
| ☐ 11.1   | Database             | Restore JOBTRK with every log, to the same time as PORTAL.                                                                                                                                                                                                      | 4 h loss at most                             |
| ☐ 11.2   | Production           | **Before starting the workflow, put every queue on hold.** Keep PRN01 disconnected from the presses. Queued jobs otherwise release themselves.                                                                                                                  | Nothing can release                          |
| ☐ 11.3   | Backup               | Start FTP02 with its network card disconnected. Turn off the scheduled acknowledgement push, then connect it.                                                                                                                                                   | Push is off                                  |
| ☐ 11.4   | Database, Production | Start the workflow and run the replay with queues held. It took about 7 h 40 min in the exercise.                                                                                                                                                               | Replay finished                              |
| ☐ 11.5   | Database, Production | **Reconcile every job.** List each job not shown as mailed or posted, and each job the clients say they sent. Check each against proof outside JOBTRK: Postal Service receipts, postage statements, portal postings, press-room tickets and trays on the floor. | Each job has a decision from the table below |
| ☐ 11.6   | Database, Production | Both sign the list. Nothing is released without two signatures.                                                                                                                                                                                                 | List signed                                  |

| **Proof shows**                | **JOBTRK shows**       | **Do this**                                                   |
|--------------------------------|------------------------|---------------------------------------------------------------|
| Mailed or posted               | Not mailed, or missing | Close the job. **Do not print it**                            |
| Printed, still in the building | Not mailed, or missing | Find the trays. Mail those or destroy them, and never do both |
| Not printed                    | Queued or composed     | Release after approval                                        |
| Client sent it                 | Missing                | Ask the client to send it again                               |

**Why this matters.** In the exercise, JOBTRK came back without its logs. Six jobs already mailed (9,472 pieces) looked unmailed, 8,230 posted e-statements looked unposted, and 12 jobs (18,934 pieces) were missing. Even with every log up to 4:00 am, one mailed EOB job of 1,054 pieces would have looked unmailed, because it was mailed at 5:10 am.

##### Stage 2: T+19:00 to T+23:00

| **Step** | **Who**    | **Do this**                                                                                                                                        | **Done when**                     |
|----------|------------|----------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------|
| ☐ 11.7   | Production | Check that CMP01 finds RES01 and LIC01 **at Cool Springs**. If pages show small boxes, it cannot find the fonts. Do not open a rule to production. | Fonts, logos and licence all load |
| ☐ 11.8   | Production | Compose the first batch. Compare 200 documents with past PDFs held outside production.                                                             | 200 of 200 match                  |
| ☐ 11.9   | Production | Approve the batch. Go to section 13.                                                                                                               | Approved by T+23:00               |

#### 12. Archive and internal systems

| **Step** | **Who**              | **Do this**                                                                       | **Done when**        |
|----------|----------------------|-----------------------------------------------------------------------------------|----------------------|
| ☐ 12.1   | Backup               | Start ARC01’s restore at T+15:05. Check every 4 hours that it is still running.   | Data back at T+40:05 |
| ☐ 12.2   | Backup               | Check the archive index. Open 20 documents from different years. Approve.         | T+42:05              |
| ☐ 12.3   | Backup, Database     | Restore FS01 and ERP01. Scan, check shares and the last finance entries. Approve. | T+47:40              |
| ☐ 12.4   | Identity and servers | Build a second domain controller from install media and promote it.               | Replication is clean |

#### 13. Approve and go live

Do this once for each service, after its own approval.

| **Step** | **Who**          | **Do this**                                                                                                                                                             | **Done when**                      |
|----------|------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------|
| ☐ 13.1   | Recovery manager | Check four things: clean image, malware scan clean, business owner has approved, and for print, job list signed.                                                        | All four are in the record         |
| ☐ 13.2   | Network          | Open only the firewall rule this service needs. For FTP02, turn on R21-OUT-SFTP and the acknowledgement push only now, one client at a time, after telling that client. | Service reachable, nothing else is |
| ☐ 13.3   | Backup           | Start log backups every 2 hours for each recovered database, and nightly images. Until this is done, a second failure loses everything since recovery.                  | First backup succeeded             |
| ☐ 13.4   | Compliance       | Tell the client the service is back, and how much data, if any, was lost.                                                                                               | Client told                        |

**Two links are not documented.** Work them out before they are needed. (1) How the portal’s public web address is moved to Cool Springs. (2) How PRN01 at Cool Springs sends work to the presses at Massman Drive with the VPN down. Until the second is solved, approved EOBs, statements and notices are PDFs, not mail.

#### 14. Close and test

- Do not wipe or rebuild anything at Massman Drive until the forensics firm releases it in writing.

- Store the sealed sheet and change every password used in the recovery. Put new passphrases in both sealed packs.

- Hold a review within five working days. Compare logs with memory before recording any cause.

- Test this procedure at least once each calendar year. Send Cumberland Plateau Health Plan a written report with the result of every objective. Retest anything not met within 120 days of the test.

Moving service back to Massman Drive is not covered by this procedure and needs its own plan.

#### 15. Keep this ready

Compliance checks this list every quarter and after any change to people, passwords, backups, servers or firewall rules. **A change to the passphrase is not finished until both sealed packs have been replaced and one has been used to open the repository.**

| **Item**                                                                                                                                                              | **Where**                                                    | **State at 12 January 2026**                                                                                                            |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------|
| Sealed pack: repository passphrase, logins for RH01, RH02, REP01, the jump host, the Cool Springs firewall and the chat workspace, and the DC01 restore mode password | Safe at Massman Drive, and locked cabinet at Cool Springs    | **Not ready.** The safe holds a passphrase from 24 November. The passphrase changed on 9 December. Nothing shows a pack at Cool Springs |
| Safe combination                                                                                                                                                      | Gabriel Rogers, Julie Riley                                  | **Change it.** The former network engineer had it. Only Gabriel Rogers has it now                                                       |

… (the rest is in the original file)

## 3\_Note\_to\_Gabriel.docx

[Open the file](output/3_Note_to_Gabriel.docx) · Word document, 41 KB

**The score is 1 of 9 met, not 8.** Five were not met and three were not demonstrated. The report says so, because the contract requires every result and the logs support nothing better. Some of the causes are still open today. Please start with the first list.

#### Do these first, as soon as you read this

1\. **Call the health plan’s Privacy Office duty line, with Tiffany.** At 5:22 pm on test day the restored FTP01 sent 48 KB to their live SFTP server. I see no sign that anyone told them. Their agreement gives 24 hours from discovery to report a security incident. Whether this is one is for Tiffany and counsel, but I would call without waiting for that answer. The report says we are telling them separately, so it cannot go until you have.

2\. **Change the portal_app password** (Joseph). He typed the live production password into the outside chat at 6:24 pm. Check sign-ins since 15 November, and whether SQL01 uses the same login. Also check who is still in that chat. Kevin’s Mill Creek accounts are closed, but that may not cover this one. Give nobody the bridge record until the password is blacked out.

3\. **Replace the passphrase in the safe again, and put a copy at Cool Springs** (Jesse). He re-encrypted REP01 on 9 December, after the new envelope went in. The log shows the new passphrase only in PV01, which would be encrypted in an attack. As far as I can tell, if we were attacked today we could not open our backups. Prove it with a DC01 restore.

4\. **Find out whether ARC01 is backed up** (Jesse). The backup history has jobs for every other server we had in November, and none for this one.

5\. **Turn off R21-OUT-SFTP at Cool Springs, and point RH02 at 10.90.0.1 for time** (Brenda). Neither shows as fixed.

#### Decisions for you

| **Decision**                                                                      | **What I recommend**                                                                                                                                                                                              |
|-----------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Backup retention.** Cut to 14 days in December                                  | Go back to 30 days or more for server images. The test intruder had been in for 19 days, so 14 leaves nothing clean. If space is short, keep only database backups at 14                                          |
| **Archive lookup cannot be back in 36 hours.** The earliest is about T+42         | Put it last. Missing it costs a 5% credit, while the others can cost us the client. Price a separate ARC01 copy at Cool Springs (about T+30), and have Tiffany ask the hospital for 48 hours until it is in place |
| **EOBs have one hour to spare** (T+23). Data growth uses that up by about July    | Price faster storage for REP01 together with the RH02 memory. Jesse’s idea of 6 or 8 restores at once will not help. The repository gives 400 MB/s in total, however many run                                     |
| **Cover.** Brenda holds two roles. Only you can open the safe. James has no cover | Approve the names in DR-07 section 2, which are my suggestions, as is your declaring if Julie cannot be reached. Change the combination and give it to Julie. Name the day-shift notices lead                     |
| **Retest by Sunday 15 March**                                                     | Saturday 28 February, with 14 March in reserve. Rev 4 needs about 5 hours for identity, and the test target was 4. Agree this with Jean before the retest                                                         |

#### Where the report differs from your scorecard

| **No.** | **You had**  | **Report**                | **Why**                                                                                                                                   |
|---------|--------------|---------------------------|-------------------------------------------------------------------------------------------------------------------------------------------|
| 1       | Met, 53 min  | Not met, 69 min           | Kevin joined at 8:21. The target was all seven roles                                                                                      |
| 2       | Met, 1 h 8   | Not demonstrated, 3 h 40  | The clock starts at 7:12. The passphrase came from production PV01 at about 9:24                                                          |
| 3       | Met, 9 h 45  | Not met, 12 h 17          | The clock starts at 7:12, less 48 min for the alarm. Your 8:56 hold does not count, as only Julie could call one, for something unrelated |
| 4       | Met, 16 h 59 | Not demonstrated, 19 h 31 | It used PV01, RES01 and LIC01 in production                                                                                               |
| 5       | Met          | Not met, 7 h 40 on SQL01  | Joseph skipped the JOBTRK logs. PORTAL was 1 h 40                                                                                         |
| 6       | Met          | Not met                   | The test is before 27 October, not before 5:40. Clean images existed for all six servers                                                  |
| 7       | Met          | Not demonstrated          | The 200 matches used production fonts and licences                                                                                        |
| 8       | Not met      | **Met,** 3 h 43           | The hospital’s 4 hours run from declaring, not from the attack                                                                            |
| 9       | Met          | Not met                   | PV01, RES01, LIC01 and the health plan were all reached                                                                                   |

#### Actions marked done that are not

- **Action 5, portal login.** It was not the svc_portal password. RH02’s clock was 37 minutes fast, so DC01’s was too, and Windows refused every sign-in. Setting the clock by hand (CHG-1186) will not hold.

- **Action 3, passphrase,** was undone on 9 December. **Action 4, firewall rules,** missed R21. **Action 1, call list,** is overtaken, because Kevin left on 2 January.

- **Action 7, fonts,** is bigger than it looks. RES01 is 4.3 TB and takes 3 hours to restore. LIC01 must come too.

#### One problem that is not on your list

SQL01 came back without its logs, so six jobs already mailed (9,472 pieces, 7,114 of them the health plan’s) looked unmailed. Rev 3 releases queued jobs by itself. In a real recovery we would have mailed EOBs twice. Rev 4 holds every queue until two people have checked each job against mailing records.

#### Before Julie signs

- **Agree the owners and dates in report section 7.** They are my suggestions. Most January ones are short jobs, but they fall in tax season. If items 1 to 5 above are done by then, update report sections 2, 6 and 7 to say so.

- **Ask Tiffany where she wrote the notices.** If she used the FS01 template, objective 8 drops to “not demonstrated” and nothing is met.

- **Ask James whose data was in the 1,200-piece test batch.** The report assumes it included health plan members.

- **Tell Julie what the report admits:** the chat password, the passphrase, the 14-day retention and the one-hour margin. Agreement 9.5 requires the material changes. I would keep the rest, as Jean asked what went wrong and why. No other client is named in it.

- **Do not send your scorecard or DR-07.** Jean asked only for the revision number and date. If rev 4 is signed first, update page 1 of the report. The report is due on Friday 30 January.

#### What I could not find

- What the SFTP transfer contained. The restored server is deleted, so try the old production FTP01’s logs and the plan’s own.

- Memory and disk on RH01 and RH02. I cannot say whether all 16 servers fit.

- How the portal’s web address moves to Cool Springs, how print reaches the presses with the VPN down, and how the workflow queues are held.

- Phone numbers for client contacts, insurer, counsel and forensics. The full contracts. I worked from Tiffany’s extract.

- Any test of daily notices, the archive or most other servers. Eleven of the 16 have never been restored in a test I can see, so their times are calculations. DR-07 marks each gap. The new server addresses in it are my proposals.
