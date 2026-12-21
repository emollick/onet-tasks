# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SEC-PRO-014\_v2.4\_DRAFT.docx

[Open the file](output/SEC-PRO-014_v2.4_DRAFT.docx) · Word document, 45 KB

| **Document**    | SEC-PRO-014                        |
|-----------------|------------------------------------|
| **Version**     | 2.4                                |
| **Status**      | Draft for approval                 |
| **Effective**   |                                    |
| **Next review** |                                    |
| **Owner**       | Layla Cunningham, Security Officer |
| **Approved by** |                                    |
| **Supersedes**  | v2.3, 1 December 2025              |

#### 1. Purpose

Vessels call the duty line at any hour for medical advice. This procedure keeps the line answered and the case records available when the Ballard server room, its network or CaseBook itself is lost. It is the contingency procedure required by the HIPAA Security Rule, 45 CFR 164.308(a)(7).

#### 2. Scope

It covers the CaseBook application and database, the duty line, and the work of the duty desk while either is down. It does not cover email, payroll, or the website. A suspected intrusion is handled first under SEC-PRO-009; the Security Officer then says whether this procedure is also used.

#### 3. Objectives

All times run from the declaration at step A2, except the data loss objective.

| **No.** | **Objective**                          | **Limit**  | **How it is measured**                                             |
|---------|----------------------------------------|------------|--------------------------------------------------------------------|
| **O1**  | Duty desk working on paper             | 15 minutes | A2 to the first paper case form started at B2                      |
| **O2**  | Duty line answered through Spokane     | 30 minutes | A2 to the answer time of the last of the test calls required at E4 |
| **O3**  | Case records released to the duty desk | 4 hours    | A2 to the release at F4                                            |
| **O4**  | Data loss                              | 15 minutes | Last transaction recovered (C6) to the time the outage began       |

#### 4. Roles and call list

| **Role**                | **Primary**                                  | **Mobile**   | **Alternate**                |
|-------------------------|----------------------------------------------|--------------|------------------------------|
| Declaring authority     | Jean Hill, Managing Director                 | 206-555-0161 | Agnieszka Arnold             |
| Recovery coordinator    | Layla Cunningham, Security Officer           | 206-555-0162 | Marisol Mason                |
| Medical operations lead | Agnieszka Arnold, Medical Operations Manager | 206-555-0188 | Emily Burke                  |
| Duty desk lead          | Emily Burke, Senior Physician Assistant      | 206-555-0164 | Physician assistant on shift |
| Database lead           | Igor Vasquez, Database Administrator         | 206-555-0165 | Marisol Mason                |
| Systems lead            | Marisol Mason, Systems Administrator         | 206-555-0166 | Igor Vasquez                 |
| Phone and network lead  | Homer Kim, Network Engineer                  | 206-555-0129 | Marisol Mason                |
| Scribe                  | Tammy Novak, Office and Records Manager      | 206-555-0168 | Laura Watkins                |

#### 5. When to use it

- CaseBook or the duty line has been unreachable from two separate networks for 10 minutes and the cause is not a known short outage.

- The Ballard server room has lost power, cooling or network and will not be back within one hour.

- The case database is damaged and cannot be repaired in place.

#### 6. Steps

Parts B, C and E run at the same time once the role holders are on the bridge. Part D needs C7. Part F needs D4. “Time” is the expected working time in minutes. “Rev” is the version in which the step was last changed.

##### Part A. Declare and notify

| **Step** | **Action**                                                                                                                                                                                                     | **Who**                 | **Time** | **Rev** |
|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------|----------|---------|
| **A1**   | Confirm the outage. Try CaseBook and the duty line from two separate networks, one of them cellular. Note the time the outage began.                                                                           | Systems lead            | 10       | 2.0     |
| **A2**   | Declare. Say “I declare a contingency” to the recovery coordinator. The scribe records the time.                                                                                                               | Declaring authority     | 1        | 2.0     |
| **A3**   | Open the conference bridge on 206-555-0140. If that number is busy or down, use 206-555-0141, which has the same PIN. The PIN is on the card inside the downtime box lid and in the vault, folder Contingency. | Recovery coordinator    | 3        | 2.4     |
| **A4**   | Call each role holder in section 4 and bring them onto the bridge. If the primary does not answer twice, call the alternate.                                                                                   | Recovery coordinator    | 10       | 2.0     |
| **A5**   | Send notice N-1 (Appendix 2) to the vessel contact list from the mail service’s web console.                                                                                                                   | Medical operations lead | 5        | 2.2     |

##### Part B. Duty desk on paper

| **Step** | **Action**                                                                                                                                                                                                                                                     | **Who**        | **Time** | **Rev** |
|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------|----------|---------|
| **B1**   | Open the downtime box, cabinet 3, duty room. Check that it holds case forms DF-1, call log DF-2, the current edition of the printed formulary and the vessel medicine chest lists. The edition that should be there is written on the box list inside the lid. | Duty desk lead | 3        | 2.4     |
| **B2**   | Start a DF-1 for each new call. Number them DT-001, DT-002 and so on.                                                                                                                                                                                          | Duty desk lead | 2        | 2.0     |
| **B3**   | On the encrypted laptop DESK-LT2 open the folder C:\Downtime\Active and print the active case summary. The export is written nightly at 02:00.                                                                                                                 | Duty desk lead | 5        | 2.4     |
| **B4**   | Log every call on DF-2, with the time, vessel, caller and DF-1 number.                                                                                                                                                                                         | Duty desk lead | ongoing  | 2.0     |

##### Part C. Restore the database in Spokane

[TABLE]

##### Part D. Application and staff access

[TABLE]

##### Part E. Move the duty line

| **Step** | **Action**                                                                                                                                                                                                                                       | **Who**                | **Time** | **Rev** |
|----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------|----------|---------|
| **E1**   | Sign in to the phone carrier’s portal with the shared contingency account. The user name, password and sign-in code are in the vault, folder Contingency, entry Carrier portal. If sign-in fails, call the carrier’s support line, 800-555-0119. | Phone and network lead | 5        | 2.4     |
| **E2**   | On the duty line number, change the route plan from BALLARD-MAIN to SPOKANE-DUTY.                                                                                                                                                                | Phone and network lead | 3        | 2.1     |
| **E2a**  | Before any test call, check that the rule Satellite allow is on in the SPOKANE-DUTY route plan. It lets in satellite callers, whose numbers begin +8816 or +8817 (Iridium) or +870 (Inmarsat).                                                   | Phone and network lead | 2        | 2.4     |
| **E3**   | Have the duty desk sign in to the softphone on laptop or mobile.                                                                                                                                                                                 | Duty desk lead         | 5        | 2.0     |
| **E4**   | Place three test calls to the duty line: first one from the satellite handset, then one from a mobile and one from a landline. Each must be answered by the duty desk with clear sound both ways.                                                | Phone and network lead | 10       | 2.4     |
| **E5**   | Check in the portal that the test calls were recorded.                                                                                                                                                                                           | Phone and network lead | 3        | 2.0     |

##### Part F. Check and release

| **Step** | **Action**                                                                                                                                                         | **Who**                 | **Time**  | **Rev** |
|----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------|-----------|---------|
| **F1**   | Report the C7 result and the recovery point to the bridge.                                                                                                         | Database lead           | 2         | 2.0     |
| **F2**   | Open three recent cases in CaseBook and compare them with the active case summary from B3.                                                                         | Medical operations lead | 15        | 2.0     |
| **F3**   | On GEG-APP01 and on GEG-DB01 run logger -t contingency "SEC-PRO-014 check" and confirm that the entry from each server reaches the log collector within 5 minutes. | Systems lead            | 5         | 2.4     |
| **F4**   | Release CaseBook to the duty desk. Say “released” on the bridge. The scribe records the time.                                                                      | Medical operations lead | 1         | 2.0     |
| **F5**   | Enter the paper cases in CaseBook within 24 hours of release. Write the CaseBook number on each DF-1.                                                              | Duty desk lead          | as needed | 2.2     |

##### Part G. Return to Ballard

[TABLE]

#### 7. Testing

The procedure is tested twice a year, in June and November. A test must not touch the live service. These substitutions are part of the procedure as written and are not departures from it.

| **Step**   | **In a test**                                                                                                                                                                                       |
|------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **A5**     | Send N-1 to the internal test list only, with TEST in the subject.                                                                                                                                  |
| **C2, C4** | Work from the test repository, a copy of the live one frozen at the start of the simulated outage. Add --repo1-path=/backup/pgbackrest-test to each command, and --archive-mode=off to the restore. |
| **D3**     | Use the name casebook-test.sbmaritimemed.com.                                                                                                                                                       |
| **E2, E4** | Use the test number, 206-555-0177, in place of the duty line.                                                                                                                                       |
| **Close**  | The database lead removes the restored data from GEG-DB01 the same day. The scribe records the time.                                                                                                |

Each test is recorded on form SEC-FRM-009. If an objective is missed, the part concerned is tested again within 45 days of the test.

#### 8. Related documents

| **Number**  | **Title**                            |
|-------------|--------------------------------------|
| SEC-STD-001 | Document Control Standard            |
| SEC-PRO-009 | Security Incident Response Procedure |
| SEC-PRO-011 | Backup Procedure                     |
| SEC-FRM-009 | Contingency Test Record (form)       |

#### 9. Revision history

| **Version** | **Effective**    | **Changes**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | **Source**                                       |
|-------------|------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------|
| 1.0         | 16 May 2022      | First issue.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |                                                  |
| 2.0         | 12 February 2024 | Spokane standby site replaces the hosted copy. Parts C to G rewritten.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | Project                                          |
| 2.1         | 1 July 2024      | A3 vault folder. B3 laptop name. C3 to C5, G3 and G4 service name and restore command. E1 and E2 new carrier.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | SEC-TR-2024-01                                   |
| 2.2         | 23 June 2025     | A5 web console. B1 box contents. C6 and C7 added. F5 time limit.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | SEC-TR-2025-01                                   |
| 2.3         | 1 December 2025  | E4 satellite call added. F3 log check added.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | SEC-TR-2025-02, findings 2 and 4                 |
| 2.4         |                  | Section 4, medical operations lead’s mobile (2). A3 second bridge number (1). B1 formulary edition (3). B3 export folder (4). C3 service name and check that it has stopped (6). C4 two forms of the restore command (7). C5 service and log file names (6), what to do if it stops (7). D1 version check (8). D4 VPN group check (9). E1 sign-in code and support line (10). E2a new step, satellite rule check (11). E4 satellite call first (11). F3 check on both servers (12). G4 service name (6) and form of restore command (7). Appendix 1, PostgreSQL version and data folders (6). | SEC-TR-2026-01. Finding numbers are in brackets. |

#### Appendix 1. Systems and addresses

| **Host**  | **Site**          | **Use**                                | **Address**   | **Software**                                                     |
|-----------|-------------------|----------------------------------------|---------------|------------------------------------------------------------------|
| SEA-APP01 | Ballard           | CaseBook, live                         | 203.0.113.24  | CaseBook; Ubuntu 22.04                                           |
| SEA-DB01  | Ballard           | Case database, live                    | 10.20.4.11    | PostgreSQL 15; data in /var/lib/postgresql/15/main               |
| GEG-APP01 | Spokane           | CaseBook, standby                      | 198.51.100.24 | CaseBook; Ubuntu 22.04                                           |
| GEG-DB01  | Spokane           | Case database, standby                 | 10.60.4.11    | PostgreSQL 15; data in /var/lib/postgresql/15/main               |
| GEG-FS01  | Spokane           | Backup repository and release packages | 10.60.4.20    | pgBackRest repository in /backup/pgbackrest, mounted on GEG-DB01 |
| DESK-LT2  | Ballard duty room | Nightly case export                    | not fixed     | Windows 11, encrypted disk                                       |

The live database sends its transaction log to Spokane at least every 5 minutes. A full backup runs on Sunday and a differential backup on the other nights, at 23:00 Pacific.

#### Appendix 2. Notice N-1

**Subject:** Duty line and case records: temporary working arrangements

Our Ballard systems are out of service as of \[time\] Pacific on \[date\]. The duty line, 206-555-0150, is still the number to call. You may reach a recording for up to 30 minutes while calls are moved. If you have an emergency and cannot get through, call the U.S. Coast Guard on VHF channel 16 or your usual rescue center. When you call about an open case, please have the patient’s medicine list to hand. We will write again when normal service is back.

Duty desk, Salmon Bay Maritime Medicine

## SEC-TR-2026-01.docx

[Open the file](output/SEC-TR-2026-01.docx) · Word document, 46 KB

| **Record number**                | SEC-TR-2026-01                                                                        |
|----------------------------------|---------------------------------------------------------------------------------------|
| **Procedure and version tested** | SEC-PRO-014 v2.3, 1 December 2025                                                     |
| **Date of test**                 | Saturday, 6 June 2026                                                                 |
| **Start and close of test**      | 08:00 to 11:55                                                                        |
| **Kind of test**                 | Functional test of parts A to F on the standby systems, with the live service kept up |
| **Test lead**                    | Layla Cunningham                                                                      |
| **Prepared by**                  | Laura Watkins                                                                         |
| **Date prepared**                | 10 June 2026                                                                          |

#### 1. Scope and method

The test simulated the loss of the Ballard server room and its network at 08:00. The building was taken as open and safe. SEC-PRO-014 was then followed to restore the case records system, CaseBook, on the standby servers in Spokane, and to have calls to the duty line, the number vessels ring for medical advice, answered through Spokane.

The live service stayed up, and the live duty shift worked from another room and took no part. The test desks were cut off from the Ballard network and their laptops ran on phone hotspots. The database was restored from a copy of the backup repository frozen at 08:00. Calls used a test number, CaseBook used a test name, and the notice to vessels went only to an internal test list. Section 7 of the procedure provides for these substitutions, so they are not counted as departures. The medical operations lead was left to be reached by phone, as if off duty.

Parts A to F were run. Part G, the return to Ballard, was not, because the morning was not long enough for it. It has never been run. It has only been read through (finding 13).

Times are Pacific, on the 24-hour clock. Where the phone carrier’s system or the Spokane database server recorded an event, its time is used, converted from UTC. All other times are from the scribe’s log, which was kept from the duty room wall clock and for some of those events reads a minute later. Server names beginning GEG are in Spokane: GEG-DB01 is the standby database server, GEG-APP01 the standby CaseBook server, and GEG-FS01 holds the backups and release packages. PostgreSQL is the database software.

#### 2. People

| **Name**         | **Role in the test**            | **Location**                              |
|------------------|---------------------------------|-------------------------------------------|
| Jean Hill        | Declaring authority             | Home, by phone                            |
| Layla Cunningham | Recovery coordinator, test lead | Ballard, duty room                        |
| Agnieszka Arnold | Medical operations lead         | Home, then Ballard, duty room, from 08:50 |
| Emily Burke      | Duty desk lead                  | Ballard, duty room                        |
| Igor Vasquez     | Database lead                   | Home                                      |
| Marisol Mason    | Systems lead                    | Ballard, duty room                        |
| Homer Kim        | Phone and network lead          | Ballard, duty room                        |
| Tammy Novak      | Scribe                          | Ballard, duty room                        |

#### 3. Results against objectives

| **No.** | **Objective and limit**                         | **Start** | **End**  | **Result** | **Met or missed** |
|---------|-------------------------------------------------|-----------|----------|------------|-------------------|
| O1      | Duty desk working on paper, 15 minutes          | 08:12     | 08:19    | 7 min      | Met               |
| O2      | Duty line answered through Spokane, 30 minutes  | 08:12     | 09:14    | 62 min     | Missed by 32 min  |
| O3      | Case records released to the duty desk, 4 hours | 08:12     | 11:31    | 3 h 19 min | Met               |
| O4      | Data loss, 15 minutes                           | 07:55:21  | 08:00:00 | 4 min 39 s | Met               |

O2 was missed by 32 minutes. It runs from the declaration at 08:12 to the answer of the last of the three test calls that step E4 requires. That was the satellite call, answered at 09:14. Two faults caused the miss:

- The sign-in code for the phone carrier’s portal was phoned to the duty room desk phone, which was dead with the network down. Getting in through the carrier’s support line took 22 minutes, 08:25 to 08:47 (finding 10).

- The Spokane route plan rejected calls from satellite numbers. It took 15 minutes, 08:59 to 09:14, to find the cause, correct it and get a satellite call answered (finding 11).

The limit had already passed before the satellite calls were tried. The mobile call was answered at 08:55, 43 minutes after the declaration, and the landline call at 08:57, 45 minutes after it.

#### 4. Results by step

P: the step worked as written. D: it was completed, but only by departing from what is written. F: it could not be completed. N: it was not tested. The time is when the step was finished. Of the 36 steps, 20 were P, 10 were D, none was F and 6 were N.

| **Step** | **Code** | **Time** | **Note**                                                                                                                                                                                                                                            |
|----------|----------|----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| A1       | P        | 08:11    | Tried from a phone hotspot and a home VPN. Outage began at 08:00.                                                                                                                                                                                   |
| A2       | P        | 08:12    | Contingency declared.                                                                                                                                                                                                                               |
| A3       | P        | 08:14    | Opened on the first number. Finding 1.                                                                                                                                                                                                              |
| A4       | D        | 08:21    | The medical operations lead’s number on the call list was not in service. She was reached on a number the duty desk lead had in her own phone. Finding 2.                                                                                           |
| A5       | P        | 08:24    | Sent to the internal test list. Six received it.                                                                                                                                                                                                    |
| B1       | D        | 08:17    | The step asks for the 2025 formulary. The box held the 2026 edition, which is the current one. Everything else was there. Finding 3.                                                                                                                |
| B2       | P        | 08:19    | Time of the first form, DT-001. DT-002 and DT-003 followed at 08:46 and 09:25.                                                                                                                                                                      |
| B3       | D        | 08:34    | The export was not in the folder named, and the laptop needed a borrowed charger. Findings 4 and 5.                                                                                                                                                 |
| B4       | P        | 08:38    | Call log up to date, one call at that time.                                                                                                                                                                                                         |
| C1       | P        | 08:24    | Session opened on GEG-DB01.                                                                                                                                                                                                                         |
| C2       | P        | 08:26    | Repository healthy, with the previous night’s backup present.                                                                                                                                                                                       |
| C3       | D        | 08:35    | The command as written named PostgreSQL 12. Version 15 was running and had to be stopped instead. Finding 6.                                                                                                                                        |
| C4       | D        | 09:46    | The first attempt, at 08:33, was refused because PostgreSQL was still running (finding 6). The restore as written ran from 08:36 to 09:09, but the database would not open on it. It was run again from 09:34 with no target time. Finding 7.       |
| C5       | D        | 09:53    | The database shut itself down at 09:15 after the first restore and opened after the second (finding 7). Version 15 names were used in both commands (finding 6).                                                                                    |
| C6       | P        | 09:56    | Recovery point 07:55:21.                                                                                                                                                                                                                            |
| C7       | P        | 10:04    | PASS, no index errors. One case note, 17 audit log rows and 4 backup marker rows were missing, all created after the recovery point.                                                                                                                |
| D1       | D        | 10:31    | CaseBook in Spokane was an older version than the database and had to be upgraded before it would start. Finding 8.                                                                                                                                 |
| D2       | P        | 10:34    | Setting was right.                                                                                                                                                                                                                                  |
| D3       | P        | 10:42    | Test name used.                                                                                                                                                                                                                                     |
| D4       | D        | 10:53    | The VPN refused the duty desk lead until she was added to the Spokane duty group. Finding 9.                                                                                                                                                        |
| E1       | D        | 08:47    | The sign-in code went to a dead desk phone. Access was gained through the carrier’s support line. Finding 10.                                                                                                                                       |
| E2       | P        | 08:50    | Test number used.                                                                                                                                                                                                                                   |
| E3       | P        | 08:53    | Laptop and mobile.                                                                                                                                                                                                                                  |
| E4       | D        | 09:14    | Mobile answered 08:55, landline 08:57. Satellite calls at 08:59 and 09:02 were rejected. A rule was added to the route plan and the satellite call was answered at 09:14. All three were clear, the satellite call with a slight delay. Finding 11. |
| E5       | P        | 09:18    | Three recordings found.                                                                                                                                                                                                                             |
| F1       | P        | 10:55    | Reported to the bridge.                                                                                                                                                                                                                             |
| F2       | P        | 11:09    | All three cases matched the printout.                                                                                                                                                                                                               |
| F3       | P        | 11:12    | The entry from GEG-APP01 arrived. An extra check of GEG-DB01, which is not in the step, failed at first and was put right by 11:27. Finding 12.                                                                                                     |
| F4       | P        | 11:31    | CaseBook released.                                                                                                                                                                                                                                  |
| F5       | P        | 11:52    | Three paper cases entered.                                                                                                                                                                                                                          |
| G1       | N        | Not run  | Left out for lack of time. Finding 13.                                                                                                                                                                                                              |
| G2       | N        | Not run  | Left out for lack of time. Finding 13.                                                                                                                                                                                                              |
| G3       | N        | Not run  | Left out for lack of time. Finding 13.                                                                                                                                                                                                              |
| G4       | N        | Not run  | Left out for lack of time. Finding 13.                                                                                                                                                                                                              |
| G5       | N        | Not run  | Left out for lack of time. Finding 13.                                                                                                                                                                                                              |
| G6       | N        | Not run  | Left out for lack of time. Finding 13.                                                                                                                                                                                                              |

#### 5. Principal events

| **Time** | **Event**                                                                                         |
|----------|---------------------------------------------------------------------------------------------------|
| 08:00    | Simulated loss of the Ballard server room and network. Test copy of the backup repository frozen. |
| 08:12    | Contingency declared. Objectives O1, O2 and O3 run from here.                                     |
| 08:14    | Conference bridge open.                                                                           |
| 08:19    | First paper case form started. O1 ends.                                                           |
| 08:21    | Medical operations lead reached. All role holders on the bridge.                                  |
| 08:25    | Sign-in code for the carrier’s portal found to go to the dead desk phone. Carrier support called. |
| 08:33    | First restore attempt refused: PostgreSQL was still running.                                      |
| 08:36    | Restore started, with the time of the outage as its target.                                       |
| 08:47    | Signed in to the carrier’s portal.                                                                |
| 08:50    | Test number moved to the Spokane route plan.                                                      |
| 08:55    | Mobile test call answered through Spokane. The landline call followed at 08:57.                   |
| 08:59    | Satellite test call rejected. Rejected again at 09:02.                                            |
| 09:09    | Restore finished.                                                                                 |
| 09:14    | Satellite test call answered. O2 ends.                                                            |
| 09:15    | Database shut itself down because it could not reach the target time.                             |
| 09:34    | Second restore started, with no target. Finished at 09:46.                                        |
| 09:53    | Database open in Spokane.                                                                         |
| 10:04    | Check of the restored data passed.                                                                |
| 10:11    | CaseBook found to be an older version than the database. The right version was running by 10:31.  |
| 10:53    | Duty desk signed in to CaseBook in Spokane.                                                       |
| 11:12    | Log delivery confirmed for GEG-APP01, and for GEG-DB01 at 11:27 after a correction.               |
| 11:31    | CaseBook released to the duty desk. O3 ends.                                                      |
| 11:52    | The three paper cases entered in CaseBook.                                                        |
| 11:55    | Test closed.                                                                                      |
| 12:26    | Restored data and the test copy confirmed removed from GEG-DB01.                                  |

#### 6. Findings

| **No.** | **Step** | **What happened and why**                                                                                                                                                                                                                                                                                                                                                                                                                              | **What follows**                                                                                                                                                                               |
|---------|----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1       | A3       | The first bridge number worked and no time was lost. At the debrief it was noted that the second number set up under action 2025-02-A2, live since 22 January 2026, had never been written into the procedure.                                                                                                                                                                                                                                         | Procedure change: second number added at A3.                                                                                                                                                   |
| 2       | A4       | The medical operations lead’s number on the call list was out of service. She changed her mobile in April 2026 and the people who keep the list were not told. Cost 6 minutes (08:15 to 08:21). The other seven numbers have since been checked and are right.                                                                                                                                                                                         | Procedure change: number corrected in section 4.                                                                                                                                               |
| 3       | B1       | The step names the 2025 formulary. That edition was replaced by the 2026 one in March, as happens every spring, so the step was out of date and the box was right. No time lost.                                                                                                                                                                                                                                                                       | Procedure change: B1 asks for the current edition, which is written on the box list.                                                                                                           |
| 4       | B3       | The step gives a folder on drive D of DESK-LT2, the downtime laptop, which has no drive D. The export has been in another folder since the laptop was rebuilt in January 2026. Finding and printing it took 6 minutes (08:28 to 08:34).                                                                                                                                                                                                                | Procedure change: folder corrected at B3.                                                                                                                                                      |
| 5       | B3       | DESK-LT2 was at 9% battery and a charger had to be borrowed. The last test found the same fault. The charging dock bought since then did not fit the cabinet. Time lost not recorded.                                                                                                                                                                                                                                                                  | Action 2025-02-A3 stays open with a new due date (section 7).                                                                                                                                  |
| 6       | C3, C5   | Both database servers went from PostgreSQL 12 to 15 over the weekend of 21 February 2026. Nobody checked the procedure then, and it still named version 12. Stopping the old service name gave no error, so the database was thought to be stopped when it was not. Cost 6 minutes (08:29 to 08:35).                                                                                                                                                   | Procedure change: version 15 at C3, C5, G4 and Appendix 1, and a check at C3 that the database has stopped. Action 2026-01-A2.                                                                 |
| 7       | C4, C5   | C4 told the database to recover to the time of the outage. When a site is lost, the last log copied to Spokane always ends before that time. Up to version 12 PostgreSQL opened with what it had. From version 13 it stops with an error, so on version 15 the command as written fails every time a site is lost. A second restore with no target worked. Cost 38 minutes (09:15 to 09:53).                                                           | Procedure change: C4 gives one form of the command for a lost site and one for damaged data. C5 says what to do if the database stops this way. G4 uses the lost-site form. Action 2026-01-A2. |
| 8       | D1       | CaseBook would not start. Spokane had version 6.2.1 and the database came from 6.3.0. Ballard was upgraded on 18 April 2026 and Spokane was not. Cost 20 minutes (10:11 to 10:31).                                                                                                                                                                                                                                                                     | Procedure change: D1 begins with a version check. Action 2026-01-A3.                                                                                                                           |
| 9       | D4       | The duty desk lead was not in the VPN group that gives access to Spokane. Staff VPN accounts were reissued in January 2026 and the group was not filled again in full. Cost 8 minutes (10:45 to 10:53). A comparison with the duty roster on 8 June found that 5 of the 14 had been missing, the duty desk lead among them. All five are now in.                                                                                                       | Procedure change: D4 checks the group before the desk is told to connect. Action 2026-01-A4.                                                                                                   |
| 10      | E1       | The carrier made a sign-in code compulsory in March 2026. It was set to phone the duty room desk phone, which does not work when the Ballard network is down. The carrier’s support line took 22 minutes to confirm who was calling (08:25 to 08:47). This was one of the two causes of the missed O2. On 8 June the code was changed to an app code held in the vault, and a sign-in from home, off the Ballard network, took no more than 4 minutes. | Procedure change: E1 says where the code is and gives the support line. Action 2026-01-A1.                                                                                                     |
| 11      | E4       | The Spokane route plan blocked all calls from outside the US, and satellite numbers count as foreign. Until a rule was added at 09:12, vessels calling by satellite could not have reached the duty line through Spokane. The November 2025 test made no satellite call. Cost 15 minutes (08:59 to 09:14). This was the other cause of the missed O2. The rule stays on.                                                                               | Procedure change: new step E2a checks the rule before any test call, and E4 makes the satellite call first. Action 2026-01-A1.                                                                 |
| 12      | F3       | The step worked, but it checks only GEG-APP01. An extra check, asked for by the test lead, showed that logs from GEG-DB01 were not arriving. It was still sending them to a collector address given up in autumn 2025. Cost 13 minutes (11:14 to 11:27). The correction was saved in the server’s standing configuration on 8 June.                                                                                                                    | Procedure change: F3 checks both servers.                                                                                                                                                      |
| 13      | G1 to G6 | Part G was not run because there was not time for it. It has never been run, so the return to Ballard is untested.                                                                                                                                                                                                                                                                                                                                     | Action 2026-01-A5. No procedure change, because nothing was tested.                                                                                                                            |

#### 7. Actions from the last record

| **Action** | **Description**                                                  | **Owner**   | **Status**                                                                                                       |
|------------|------------------------------------------------------------------|-------------|------------------------------------------------------------------------------------------------------------------|
| 2025-02-A1 | Replace the formulary in the downtime box with the 2025 edition. | Emily Burke | Closed 9 December 2025                                                                                           |
| 2025-02-A2 | Arrange a second dial-in number for the conference bridge.       | Homer Kim   | Closed 22 January 2026. See finding 1.                                                                           |
| 2025-02-A3 | Fit a charging dock for DESK-LT2 in cabinet 3.                   | Emily Burke | Open. Was due 31 January 2026. The first dock did not fit; the right one is on order. New due date 26 June 2026. |

#### 8. New actions

| **Action** | **Description**                                                                                                     | **Owner**        | **Due**                   |
|------------|---------------------------------------------------------------------------------------------------------------------|------------------|---------------------------|
| 2026-01-A1 | Run part E again by itself, from a declared start, with all three test calls, against the 30-minute limit for O2.   | Homer Kim        | 16 July 2026              |
| 2026-01-A2 | Add a line to the change checklist, SEC-FRM-004: check SEC-PRO-014 for any change to a host or version named in it. | Igor Vasquez     | 30 June 2026              |
| 2026-01-A3 | Add Spokane to the release checklist, SEC-FRM-006, so that it is upgraded on the same day as Ballard.               | Marisol Mason    | 30 June 2026              |
| 2026-01-A4 | Compare the Spokane VPN group with the duty roster on the first working day of each month.                          | Marisol Mason    | 1 July 2026 for the first |
| 2026-01-A5 | Issue the plan for the test on Saturday 7 November 2026, with part G included.                                      | Layla Cunningham | 2 October 2026            |

#### 9. Conclusion

Version 2.3 cannot be relied on as it stands. Three of the four objectives were met, but O2, the duty line answered through Spokane, was missed by 32 minutes. Ten of the 30 steps tested were completed only by departing from what is written, and the restore command at C4 does not work for a lost site. Most of the faults came from changes to systems, accounts and phone numbers that were not carried into the procedure or across to Spokane.

Version 2.4 has been drafted with the corrections. Before the November test it must be approved and issued, and the actions in sections 7 and 8 must be completed. Part E is to be run again on 16 July 2026, within the 45 days the procedure allows after a missed objective. Until then it has not been shown that the duty line can be moved in 30 minutes with a satellite call included. Part G must be run in the November test.

#### 10. Sources

| **Source**                                | **Covers**                                         | **Clock**      |
|-------------------------------------------|----------------------------------------------------|----------------|
| Scribe log and sign-in sheet, 6 June 2026 | All parts, people                                  | Pacific        |
| GEG-DB01 session capture, 6 June 2026     | C1 to C5, C7, recovery point, removal of test data | UTC            |
| Carrier call export, 6 June 2026          | E4, E5, third call at B2                           | UTC            |
| Debrief notes, 9 June 2026                | Causes, findings and actions                       | Not applicable |
| SEC-PRO-014 v2.3                          | Steps and objectives                               | Not applicable |
| SEC-TR-2025-02                            | Actions from the last record                       | Not applicable |

#### 11. Signatures

|                  | **Name**         | **Signature** | **Date** |
|------------------|------------------|---------------|----------|
| Prepared by      | Laura Watkins    |               |          |
| Security Officer | Layla Cunningham |               |          |
