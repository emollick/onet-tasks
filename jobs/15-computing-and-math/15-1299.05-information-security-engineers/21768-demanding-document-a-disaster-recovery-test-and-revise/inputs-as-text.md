# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DRP-001\_Disaster\_Recovery\_Plan\_v3.2.docx

[Open the file](inputs/DRP-001_Disaster_Recovery_Plan_v3.2.docx) · Word document, 44 KB

**Disaster Recovery Plan**

Interactive response technology (IRT) service and supporting systems

[TABLE]

#### 1. Purpose

This plan sets out how Falls Lake Trial Systems (FLTS) restores its IRT service at the recovery site in Charlotte when the primary site in Morrisville is lost. It is written for the people who will carry out the recovery.

FLTS runs randomization, kit assignment and emergency unblinding for clinical trials. Clinical sites use the service around the clock. An investigator who needs to know what a patient has been given, because the patient is in danger, must be able to find out at any hour.

#### 2. Scope

In scope: loss of the primary site (RDU1), or loss of the IRT service at that site, for any reason that cannot be put right there within the recovery objectives in section 5.

Out of scope: loss of the office on Six Forks Road (see BCP-002, working from home), security incidents that do not call for a move to CLT2 (see IRP-004), and the validation environment.

##### 2.1 Sites

| **Code** | **Location**                         | **Use**                                                                                                   |
|----------|--------------------------------------|-----------------------------------------------------------------------------------------------------------|
| RDU1     | Colocation facility, Morrisville, NC | Primary. All production systems                                                                           |
| CLT2     | Colocation facility, Charlotte, NC   | Recovery. Standby database, cold application servers, its own edge firewall, jump host and vault instance |
| Office   | Six Forks Road, Raleigh, NC          | No production systems                                                                                     |

#### 3. Roles

| **Role**            | **Holder**         | **Alternate**      | **Duties**                                                                    |
|---------------------|--------------------|--------------------|-------------------------------------------------------------------------------|
| Incident Commander  | Patrick Black      | Jennifer Hernandez | Assesses, declares, releases the service to users, stands down                |
| Infrastructure lead | Steven Lucas       | None named         | CLT2 access, edge, directory, vault, monitoring                               |
| Database lead       | Piotr Jackson      | None named         | Promotes and checks the IRT database. Key service custodian                   |
| Key service lead    | Leticia Mason      | None named         | Randomization key service, manual emergency unblinding. Key service custodian |
| Application lead    | Jesse Daniels      | Steven Lucas       | IRT application start and verification                                        |
| Communications      | Alexander Hanson   | Samantha Welch     | Call tree, sites, clients, CLT2 remote hands                                  |
| Quality Assurance   | Jennifer Hernandez | None named         | Observes, reviews records                                                     |
| Plan owner          | Samantha Welch     | None named         | Keeps the plan, coordinates tests                                             |

Piotr Jackson and Leticia Mason hold unblinded roles. Everyone else in the table is blinded to treatment allocation in all studies.

#### 4. Definitions

| **Term**                       | **Meaning in this plan**                                                                                                                                            |
|--------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Loss of service (T0)           | The moment the service stops being available at the primary site, whether or not anyone has noticed.                                                                |
| Core functions                 | Randomization, kit assignment and emergency code break.                                                                                                             |
| Recovery time                  | Elapsed time from T0 until each of the core functions has been completed successfully on recovery-site systems and the Incident Commander has released the service. |
| Recovery time objective (RTO)  | The longest acceptable recovery time.                                                                                                                               |
| Data loss at recovery          | Elapsed time between the last transaction present in the recovered database and T0.                                                                                 |
| Recovery point objective (RPO) | The longest acceptable data loss at recovery.                                                                                                                       |
| Declaration                    | The Incident Commander's decision to activate this plan.                                                                                                            |

#### 5. Recovery objectives

| **Tier** | **System**                                                                          | **RTO** | **RPO** |
|----------|-------------------------------------------------------------------------------------|---------|---------|
| 0        | Edge firewall, VPN, internal DNS at CLT2                                            | 2 h     | n/a     |
| 0        | Directory and single sign-on                                                        | 2 h     | 24 h    |
| 0        | Secrets vault                                                                       | 2.5 h   | 24 h    |
| 1        | IRT: randomization, kit assignment, code break (database, key service, application) | 4 h     | 15 min  |
| 1        | Manual emergency unblinding line                                                    | 60 min  | n/a     |
| 2        | Mail relay                                                                          | 8 h     | n/a     |
| 2        | Depot SFTP exchange                                                                 | 8 h     | 1 h     |
| 2        | Monitoring and log collection                                                       | 12 h    | n/a     |
| 3        | Reporting server                                                                    | 24 h    | 24 h    |
| 3        | File share                                                                          | 72 h    | 24 h    |

The IRT database at CLT2 is kept current by log shipping. The primary closes a log segment at least every 10 minutes, copies it to RDU1 backup storage, and CLT2 fetches and replays it.

#### 6. Recovery procedure

Carry out the steps in order. Do not start a step until the one before it is complete.

##### 6.1 Assess and declare

Performed by: Incident Commander

- Contact the RDU1 operations desk (Appendix A). Ask for cause and estimated time to restore.

- If service at RDU1 is unlikely to return within two hours, or there is no estimate, declare. The decision is to be made within 30 minutes of the first alert.

- Record the time of declaration.

Complete when: the declaration time has been recorded and announced.

##### 6.2 Call tree

Performed by: Communications

- Call everyone in Appendix A with a role in section 3, starting with the Infrastructure, Database and Key service leads.

- Open the conference bridge.

- Alert CLT2 remote hands that the site is being activated.

Complete when: every role has been reached, or its alternate.

##### 6.3 Activate manual emergency unblinding

Performed by: Key service lead

- On declaration, follow section 7.

Complete when: a test call has been answered.

##### 6.4 Establish administrative access to CLT2

Performed by: Infrastructure lead

- Connect to the CLT2 VPN profile (vpn-clt2.fallslaketrials.com), then to the jump host clt2-jmp01.

- All later steps at CLT2 are done from the jump host.

> ssh slucas@clt2-jmp01

Complete when: a session is open on the jump host.

##### 6.5 Edge firewall and internal DNS

Performed by: Infrastructure lead

- Load the "DR edge profile" on clt2-fw01 and commit.

- Load the dr.fallslaketrials.com internal zone. Check that irt.fallslaketrials.com resolves to 10.20.20.80 from the jump host.

- Leave public DNS alone until step 6.12.

Complete when: the internal name resolves from the jump host.

##### 6.6 Directory and single sign-on

Performed by: Infrastructure lead

- Start directory services on clt2-dc02 and seize the operations master roles.

- Sign in to the jump host with a directory account.

> ntdsutil roles connections "connect to server clt2-dc02" quit

Complete when: sign-in with MFA works.

##### 6.7 Secrets vault

Performed by: Infrastructure lead

- Start the vault on clt2-vlt01. It comes up sealed from the nightly snapshot.

- Unseal with two of the three key shares (Appendix C).

- Read the database promotion credentials and the key service secret.

> vault operator unseal
>
> vault kv get secret/db/clt2/promote

Complete when: the promotion credentials have been retrieved and passed to the Database lead.

##### 6.8 Promote the standby database

Performed by: Database lead

- Promote clt2-db01. Wait for recovery to finish and for the database to accept connections.

- Read the time of the last completed transaction from the database log and record the data loss.

> pg_ctl promote -D /pgdata/irt

Complete when: the database accepts connections.

##### 6.9 Database integrity check

Performed by: Database lead

- Run a full check of the IRT database. Expect about 50 minutes.

> pg_amcheck --jobs=4 --heapallindexed irt

Complete when: the check reports no problems.

##### 6.10 Start the IRT application

Performed by: Application lead

- Confirm that the build on clt2-app01 matches production.

- Start the service and wait for the health check to go green.

> systemctl start irt-app

Complete when: the load balancer shows clt2-app01 as up.

##### 6.11 Start the randomization key service

Performed by: Key service lead and Database lead

- Two custodians must be present. Each signs in separately on clt2-rks01.

- Wait for the code lists to load and their digests to verify.

> systemctl start rks

Complete when: the service reports READY.

##### 6.12 Verify and release

Performed by: Application lead, Key service lead, Incident Commander

- Using study DEMO-001, log in as a site user, randomize a subject, assign a kit, confirm that a confirmation e-mail is produced, and perform a code break.

- Report the result to the Incident Commander.

- The Incident Commander releases the service. The Infrastructure lead switches public DNS for irt.fallslaketrials.com to CLT2 (time to live 300 seconds).

Complete when: the Incident Commander has released the service.

##### 6.13 Remaining systems

Performed by: Infrastructure lead, Application lead

- Mail relay: switch from local sink to hosted provider.

- Depot SFTP exchange, monitoring and standard services profile, reporting server, in that order.

Complete when: each system in Tiers 2 and 3 is up or has an owner and a time.

#### 7. Manual emergency unblinding

The manual line lets an investigator obtain a treatment allocation by telephone while the IRT is down. It depends on neither site.

- The Key service lead signs in to the telephony console from any browser and forwards the emergency unblinding number to the on-call unblinded specialist.

- The specialist places a test call and reads the opening script aloud.

- Each study has a sealed code list, encrypted, on the specialist's dedicated device, refreshed every Monday. Subjects randomized since the last refresh are looked up through the confirmation e-mail trail (SOP-IRT-022).

- For each call: confirm the caller's identity against the study delegation log, record the subject, reason and time, give the allocation to the caller only, and file form F-IRT-09.

- Treatment allocation is given by voice to the investigator and is not written anywhere else.

#### 8. Communications

| **Audience**              | **When**                      | **By**         | **How**                                                            |
|---------------------------|-------------------------------|----------------|--------------------------------------------------------------------|
| FLTS staff with a DR role | On declaration                | Communications | Call tree, Appendix A                                              |
| Clinical sites            | Within 1 hour of declaration  | Communications | Hosted mail provider, template C-01. Include the unblinding number |
| Clients                   | Within 2 hours of declaration | Communications | Phone, then template C-02                                          |
| Clients and sites         | On release                    | Communications | Template C-03                                                      |
| Colo facilities           | On declaration and stand-down | Communications | Phone, Appendix A                                                  |

#### 9. Return to the primary site

- Return is planned, not urgent. It needs Incident Commander and Quality Assurance agreement and a notice to clients at least 24 hours before.

- Rebuild the RDU1 database as a standby of CLT2. Let it catch up.

- Stop the application at CLT2, confirm that the last transaction has been replayed at RDU1, promote RDU1, start the application there.

- Repeat the checks in step 6.12 at RDU1, then switch public DNS back.

- Rebuild CLT2 as the standby (pg_basebackup, about 75 minutes). Until this is finished there is no recovery copy.

#### 10. Testing and maintenance

- The plan is tested in full once a year against a written protocol. The test is run on a Saturday.

- The plan owner updates the plan after each test or activation. Changes need the approvals on the cover page.

- A new version replaces the old one on its effective date. Until then the current version stays in force.

- Staff with a DR role are given the new version and confirm in writing that they have read it.

#### Appendix A. Contacts

| **Contact**                 | **Number**   | **Notes**                     |
|-----------------------------|--------------|-------------------------------|
| Patrick Black               | 919-555-0110 |                               |
| Jennifer Hernandez          | 919-555-0116 |                               |
| Steven Lucas                | 919-555-0121 |                               |
| Piotr Jackson               | 984-555-0133 |                               |
| Leticia Mason               | 919-555-0138 |                               |
| Jesse Daniels               | 984-555-0127 | Mobile                        |
| Alexander Hanson            | 919-555-0145 |                               |
| Samantha Welch              | 919-555-0127 |                               |
| RDU1 operations desk        | 919-555-0180 | 24 h. Customer code FLT-3307  |
| CLT2 remote hands           | 704-555-0142 | 24 h. Customer code FLT-3307  |
| Telephony provider          | 800-555-0163 | 24 h                          |
| Emergency unblinding number | 888-555-0199 | Public, printed on site cards |
| Conference bridge           | 919-555-0175 | PIN in the calendar invite    |

#### Appendix B. Systems and start-up needs

See the System Inventory for hosts and addresses. Summary of what runs at CLT2:

| **Order** | **System**                                                    | **State at CLT2**                             |
|-----------|---------------------------------------------------------------|-----------------------------------------------|
| 1         | Edge firewall, VPN, DNS, jump host, load balancer, mail relay | On                                            |
| 2         | Directory                                                     | On, passive                                   |
| 3         | Vault                                                         | Off. Snapshot copied nightly at 00:00 Eastern |
| 4         | IRT database                                                  | On, replaying log                             |
| 5         | IRT application                                               | Off                                           |
| 6         | Randomization key service                                     | Off                                           |
| 7         | Depot exchange, reporting                                     | Off                                           |

#### Appendix C. Vault key shares

The vaults at RDU1 and CLT2 are separate instances with the same key shares. Two of three shares unseal either one. Each holder is responsible for keeping their own share safe and may not give it to another person.

| **Share** | **Holder**    |
|-----------|---------------|
| 1         | Steven Lucas  |
| 2         | Piotr Jackson |
| 3         | Leticia Mason |

**Drill record**

| **Date**    | **What**                                                                                     | **Result**                                                         |
|-------------|----------------------------------------------------------------------------------------------|--------------------------------------------------------------------|
| 22 Oct 2025 | Unseal of clt2-vlt01, shares 1 and 2, both holders at CLT2                                   | First secret read 41 min after start                               |
| 14 Apr 2026 | Unseal of clt2-vlt01, shares 2 and 3, both holders at CLT2, after upgrade to current version | First secret read 35 min after start. Use this figure for planning |

#### Appendix D. Revision history

| **Version** | **Effective** | **Summary**                                                                                                      | **Author** |
|-------------|---------------|------------------------------------------------------------------------------------------------------------------|------------|
| 1.0         | 4 March 2021  | First issue                                                                                                      | S. Welch   |
| 2.0         | 17 Jan 2022   | Recovery site moved from cloud backup to CLT2                                                                    | S. Welch   |
| 3.0         | 12 Feb 2024   | Vault and key service added. Two-custodian rule                                                                  | S. Welch   |
| 3.1         | 9 Sept 2024   | Contacts. RTO for IRT reduced from 8 h to 4 h                                                                    | S. Welch   |
| 3.2         | 15 Sept 2025  | Annual review. Log shipping described. Roles updated. (Appendix C drill record is appended as drills take place) | S. Welch   |

## DRT-2026-01\_Run\_Sheet.xlsx

[Open the file](inputs/DRT-2026-01_Run_Sheet.xlsx) · Excel workbook, 7 KB

**Sheet: Run sheet**

| Falls Lake Trial Systems, Inc. |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| DRT-2026-01  Annual disaster recovery test: run sheet |   |   |   |   |   |   |   |
| Test date: Saturday 11 July 2026   Window 07:00-15:00   All times Eastern (EDT)   Coordinator: S. Welch |   |   |   |   |   |   |   |
| Step | Activity | Performed by | Start | Finish | Result | Initials | Remarks |
| TP-01 | Pre-test briefing, bridge open | S. Welch | 07:05 | 07:20 | Pass | SW | All eight on the bridge. Observer JH. |
| TP-02 | Simulate loss of RDU1 (drop site tunnel, apply isolation policy) | S. Lucas | 07:30 | 07:31 | Pass | SL |   |
| TP-03 | Assess and declare | P. Black | 07:31 | 07:55 | Pass | PB | Declared 07:55 |
| TP-04 | Call tree | A. Hanson | 07:56 | 08:14 | Pass | AH | Number for CLT2 remote hands in the plan is dead. Got the right one from the colo portal. |
| TP-05 | Activate manual emergency unblinding line | L. Mason | 07:58 | 08:21 | Pass | LM | Test call answered 08:21. Target 60 min |
| TP-06 | Establish administrative access to CLT2 | S. Lucas | 07:55 | 08:14 | Pass | SL | Two failed logins, then key worked |
| TP-07 | Bring up edge firewall and internal DNS at CLT2 | S. Lucas | 08:14 | 08:44 | Pass | SL | One address object missing, added by hand |
| TP-08 | Bring up directory and single sign-on at CLT2 | S. Lucas | 08:44 | 09:12 | Pass | SL |   |
| TP-09 | Recover secrets vault at CLT2, retrieve promotion credentials | S. Lucas | 09:12 | 09:33 | Pass | SL | Creds retrieved 09:33 |
| TP-10 | Promote standby database | P. Jackson | 09:35 | 10:03 | Pass | PJ |   |
| TP-11 | Database integrity check | P. Jackson | 10:03 | 10:53 | Pass | PJ | 1184 relations, 0 problems. Ran in background |
| TP-12 | Determine data loss at recovery | P. Jackson | 10:05 | 10:08 | Pass | PJ | Approx 4 min per lag monitor. Target 15 |
| TP-13 | Start IRT application | J. Daniels | 10:41 | 10:59 | Pass | JD | Took two goes, first one 10:04 to 10:15 timed out |
| TP-14 | Start randomization key service (two custodians) | L. Mason / P. Jackson | 10:16 | 10:40 | Pass | LM PJ | 4 code lists verified |
| TP-15 | Verify: log in as site user | J. Daniels |   |   | Pass |   |   |
| TP-16 | Verify: randomize a subject in DEMO-001 | J. Daniels |   |   | Pass |   | Subj 9001-044, RND-0048203 |
| TP-17 | Verify: assign a kit to the same subject | J. Daniels |   |   | Pass |   | D-0117 |
| TP-18 | Verify: confirmation e-mail produced | J. Daniels |   |   | Pass |   | Came straight through to my inbox |
| TP-19 | Verify: emergency code break | L. Mason | 11:24 | 11:37 | Pass | LM | Used own subject 9001-051. CB-TEST-0007 |
| TP-20 | Release IRT to users | P. Black | 11:21 | 11:21 | Pass | PB |   |
| TP-21 | Exchange test file with depot (SFTP) | S. Lucas |   |   | Not run | SL | Depot contact not available on a Saturday |
| TP-22 | Bring up reporting server, run sample report | S. Lucas | 11:46 | 12:04 | Pass | SL |   |
| TP-23 | Enroll CLT2 hosts in monitoring and standard services | S. Lucas | 12:05 | 12:12 | Pass | SL |   |
| TP-24 | Review audit trail for the test transactions | J. Hernandez | 12:15 | 12:30 | Pass | JH | 3 entries for 9001-051. User, action, reason and date/time all populated |
| TP-25 | Stand down CLT2, restore replication, rebuild standby | S. Lucas / P. Jackson | 12:40 | 14:10 | Pass | SL PJ | Standby seeding complete 14:10 |
| TP-26 | Debrief | S. Welch | 14:15 | 14:40 | Pass | SW |   |

## DRT-2026-01\_Test\_Protocol.docx

[Open the file](inputs/DRT-2026-01_Test_Protocol.docx) · Word document, 40 KB

**Disaster Recovery Test Protocol**

DRT-2026-01: annual test, loss of RDU1

[TABLE]

#### 1. Purpose and scenario

To show that the IRT service can be restored at CLT2 within the objectives in DRP-001 using only what would be left after a total loss of the primary site. The scenario is loss of both power feeds at the Morrisville facility with no estimate for return. Nothing at RDU1 is available.

#### 2. How the test is run

- The site-to-site tunnel is dropped and an isolation policy is applied, so that CLT2 can neither see RDU1 nor be seen by it. This is the simulated loss of service (T0).

- Production at RDU1 is not stopped. Sites go on using it throughout, and public DNS is not changed.

- CLT2 is brought up alongside, in isolation. Its internal DNS resolves irt.fallslaketrials.com to CLT2 for clients on the CLT2 network only.

- Verification steps TP-15 to TP-19 are done from the jump host clt2-jmp01, in study DEMO-001.

- Outbound mail from CLT2 is held in a local sink and is never delivered.

- CLT2 is discarded at the end and the standby is rebuilt from production.

#### 3. Objectives

| **No.** | **Objective**                                                                 | **Target (DRP-001 section 5)** | **Tier** |
|---------|-------------------------------------------------------------------------------|--------------------------------|----------|
| O-1     | Restore IRT core functions at CLT2                                            | 4 h                            | 1        |
| O-2     | Limit data loss in the IRT database                                           | 15 min                         | 1        |
| O-3     | Open the manual emergency unblinding line                                     | 60 min                         | 1        |
| O-4     | Restore edge, directory and vault                                             | 2 h, 2 h, 2.5 h                | 0        |
| O-5     | Restore reporting, depot exchange and monitoring                              | 24 h, 8 h, 12 h                | 2, 3     |
| O-6     | Show that records made at CLT2 are complete, attributable and correctly timed | All entries correct            | n/a      |

#### 4. Outcome of the test

| **Outcome**                | **Condition**                                                                                           |
|----------------------------|---------------------------------------------------------------------------------------------------------|
| Successful                 | Every objective met. No step failed.                                                                    |
| Successful with deviations | Every Tier 1 objective met. One or more steps failed or not run, with no bearing on a Tier 1 objective. |
| Unsuccessful               | Any Tier 1 objective not met, or not shown to have been met.                                            |

A step passes when its expected result was obtained at CLT2 under the conditions in section 2. The coordinator proposes the outcome in the test report. The Incident Commander and Quality Assurance confirm it by signing.

#### 5. Steps

| **Step** | **Activity (plan reference)**             | **Expected result**                                                   |
|----------|-------------------------------------------|-----------------------------------------------------------------------|
| TP-01    | Pre-test briefing                         | All participants present and briefed                                  |
| TP-02    | Simulate loss of RDU1                     | Tunnel down, isolation policy active                                  |
| TP-03    | Assess and declare (6.1)                  | Declaration within 30 min                                             |
| TP-04    | Call tree (6.2)                           | Every role reached                                                    |
| TP-05    | Manual emergency unblinding line (6.3, 7) | Test call answered                                                    |
| TP-06    | Administrative access to CLT2 (6.4)       | Session open on clt2-jmp01                                            |
| TP-07    | Edge firewall and internal DNS (6.5)      | Profile committed, name resolves to CLT2                              |
| TP-08    | Directory and single sign-on (6.6)        | Directory sign-in with MFA                                            |
| TP-09    | Secrets vault (6.7)                       | CLT2 vault unsealed, promotion credentials read from it               |
| TP-10    | Promote standby database (6.8)            | Database accepts connections                                          |
| TP-11    | Database integrity check (6.9)            | No problems reported                                                  |
| TP-12    | Determine data loss (6.8)                 | Data loss calculated and recorded                                     |
| TP-13    | Start IRT application (6.10)              | Load balancer shows application up                                    |
| TP-14    | Start randomization key service (6.11)    | Two custodians, READY                                                 |
| TP-15    | Verify: log in as site user               | Login succeeds                                                        |
| TP-16    | Verify: randomize a subject               | Confirmation number issued                                            |
| TP-17    | Verify: assign a kit                      | Kit number issued                                                     |
| TP-18    | Verify: confirmation e-mail               | E-mail produced                                                       |
| TP-19    | Verify: emergency code break              | Code break completes and is logged                                    |
| TP-20    | Release (6.12)                            | Released after verification is complete                               |
| TP-21    | Depot SFTP exchange                       | Test file sent and acknowledged                                       |
| TP-22    | Reporting server                          | Sample report renders                                                 |
| TP-23    | Monitoring and standard services          | All CLT2 hosts enrolled                                               |
| TP-24    | Audit trail review                        | User, action, reason, date and time correct for each test transaction |
| TP-25    | Stand down, rebuild standby               | Standby following production                                          |
| TP-26    | Debrief                                   | Held same day                                                         |

#### 6. Records

- The run sheet is completed by the person performing each step. Times are Eastern.

- The channel export, host logs, lag monitor and transaction exports from both instances are kept with the run sheet.

- Records are retained for as long as the trials they support require.

## Ops\_Calendar\_Jul-Sep\_2026.csv

[Open the file](inputs/Ops_Calendar_Jul-Sep_2026.csv) · CSV table, 2 KB

| start | end | type | item | owner | notes |
|---|---|---|---|---|---|
| 2026-07-20 | 2026-07-24 | Time off | J. Daniels, half days | J. Daniels | Back full time 27 July |
| 2026-07-22 | 2026-07-22 | Staff | S. Welch moves to Client Services | P. Black |   |
| 2026-07-25 | 2026-07-25 | Patching | RDU1 monthly patch window, 06:00-10:00 | S. Lucas |   |
| 2026-07-28 | 2026-07-28 | Client | VRN-204 monthly study call | A. Hanson |   |
| 2026-07-31 | 2026-07-31 | Deadline | DRT-2026-01 report due to Verrane | S. Welch | Hand over to new owner |
| 2026-08-03 | 2026-08-09 | Change freeze | OST-118 cohort 3 go-live (Ostrander Biologics) | J. Daniels | No infrastructure changes or tests. Exceptions: P. Black in writing |
| 2026-08-05 | 2026-08-05 | Client | HAL-031 monthly study call (Halcyon Bay) | A. Hanson |   |
| 2026-08-10 | 2026-08-21 | Time off | P. Jackson, overseas | P. Jackson | No cover for DBA work. Not reachable 12-18 Aug |
| 2026-08-13 | 2026-08-13 | Internal | Quarterly management review | P. Black |   |
| 2026-08-18 | 2026-08-18 | Vendor | CLT2 contract renewal call | P. Black |   |
| 2026-08-19 | 2026-08-19 | Patching | CLT2 patch window, 18:00-22:00 | S. Lucas |   |
| 2026-08-25 | 2026-08-25 | Client | VRN-204 monthly study call | A. Hanson |   |
| 2026-08-28 | 2026-08-28 | Client | VRN-204 interim analysis data cut (Verrane) | A. Hanson | Date fixed by the client |
| 2026-09-04 | 2026-09-07 | Facility | CLT2 electrical maintenance, A and B feeds in turn | S. Lucas | Colo notice CLT-26-0817. Customer load not guaranteed |
| 2026-09-07 | 2026-09-07 | Holiday | Labor Day |   |   |
| 2026-09-16 | 2026-09-16 | Patching | CLT2 patch window, 18:00-22:00 | S. Lucas |   |
| 2026-09-22 | 2026-09-22 | Client | VRN-204 monthly study call | A. Hanson |   |
| 2026-09-25 | 2026-09-25 | Client | HAL-031 database lock (Halcyon Bay) | A. Hanson |   |
| 2026-09-26 | 2026-09-26 | Patching | RDU1 monthly patch window, 06:00-10:00 | S. Lucas |   |

## SOP-IRT-022\_Reconciling\_Interrupted\_Transactions\_v2.1.pdf

[Open the file](inputs/SOP-IRT-022_Reconciling_Interrupted_Transactions_v2.1.pdf) · PDF, 4 KB

```
--- page 1 of 2 ---
SOP-IRT-022 v2.1. FLTS internal
Page 1
SOP-IRT-022
Reconciling interrupted transactions
Field
Entry
Version and effective date
2.1, 3 November 2025
Owner
Leticia Mason
Approved
Jennifer Hernandez, 30 October 2025
Used with
Form F-IRT-14, Interrupted transaction reconciliation
1. Purpose
To find out whether a transaction a site believes it completed is present in the IRT database, and to put the
record right where it is not.
2. When to use it
Use this procedure whenever a site reports, or FLTS suspects, that a transaction was interrupted between the
site's screen and the database. The usual cause is a dropped connection at the site.
3. Who
An unblinded specialist performs the reconciliation, because re-entering a randomization needs sight of the list
position. A second person in an unblinded role reviews it. Blinded staff may gather the e-mail evidence but may
not see the list.
4. Sources
4.1 The IRT transaction table (irt.txn_audit) on the instance in use.
4.2 The hosted mail provider's delivery log. The IRT sends a confirmation e-mail to the site within seconds of
each randomization, kit assignment and code break. The provider keeps its own log for 90 days. It is reached by
browser and does not depend on either FLTS site.
4.3 For transactions that do not produce an e-mail (screening, visits, shipment receipt, returns), the site's own
source documents.
5. Steps
5.1 Set the period to be checked.
5.2 List every confirmation e-mail in the period. Match each to the transaction table by confirmation number,
subject and time.
5.3 For each confirmation with no matching row, enter the transaction as a late entry against the same subject,
with the original number and time and the reason "F-IRT-14". Where the number or kit is already in use, stop
and call the study statistician named by the client.
5.4 Contact the sites concerned about transactions of the kinds in 4.3.
5.5 Second-person review, then sign F-IRT-14.

--- page 2 of 2 ---
SOP-IRT-022 v2.1. FLTS internal
Page 2
6. Time needed
Allow 45 minutes for up to 25 confirmations, including the second-person review (about 5 minutes at the end).
Contact with sites under 5.4 may follow later and is not included.
7. Records
F-IRT-14 is filed in the study's restricted folder. It shows list positions and is not to be given to blinded staff.
```

## System\_Inventory\_2026-07.xlsx

[Open the file](inputs/System_Inventory_2026-07.xlsx) · Excel workbook, 9 KB

**Sheet: Systems**

| ID | System | Tier | RDU1 host | CLT2 host | CLT2 state | Needs before it can start (at CLT2) | Owner | Notes |
|---|---|---|---|---|---|---|---|---|
| S01 | Edge firewall, VPN, internal DNS | 0 | rdu1-fw01 | clt2-fw01 | Hot, minimal profile | None | S. Lucas | VPN pools: 10.10.50.0/24 lands at RDU1, 10.20.5.0/24 lands at CLT2 |
| S02 | Directory and single sign-on | 0 | rdu1-dc01 | clt2-dc02 | Warm | S01 | S. Lucas | MFA provider is cloud hosted. clt2-dc02 is also the time source for CLT2 |
| S03 | Secrets vault | 0 | rdu1-vlt01 | clt2-vlt01 | Cold, nightly snapshot | S01. Local unseal, no directory needed | S. Lucas | Separate instance at each site. Unseal takes 2 of 3 key shares |
| S04 | IRT database | 1 | rdu1-db01 | clt2-db01 | Warm standby, log shipping | S01, S03 (promotion credentials) | P. Jackson | Completed log segments shipped to CLT2 and replayed. archive\_timeout 600 |
| S05 | Randomization key service | 1 | rdu1-rks01 | clt2-rks01 | Cold | S03 (service secret), S04. Two custodians | L. Mason | Holds encrypted code lists for all live studies |
| S06 | IRT application | 1 | rdu1-app01 | clt2-app01 | Cold | S02, S04, S05 | J. Daniels | Build must match production. Health check will not go green without S05 |
| S07 | Emergency unblinding phone line | 1 | cloud telephony | cloud telephony | n/a | None. Independent of both sites | L. Mason | Can be forwarded to the on-call unblinded specialist from any browser |
| S08 | Load balancer | 1 | rdu1-lb01 | clt2-lb01 | Hot | S01 | S. Lucas | Public name irt.fallslaketrials.com |
| S09 | Mail relay | 2 | rdu1-mail01 | clt2-mail01 | Hot | S01 | S. Lucas | Outbound goes through hosted mail provider, which keeps its own 90-day delivery log |
| S10 | Depot SFTP exchange | 2 | rdu1-sftp01 | clt2-sftp01 | Cold | S01, S04 | J. Daniels | Three depots |
| S11 | Reporting server | 3 | rdu1-rpt01 | clt2-rpt01 | Cold | S04 | P. Jackson |   |
| S12 | Monitoring and log collection | 2 | rdu1-mon01 | clt2-mon01 | Hot | S01 | S. Lucas | Monitoring profile for CLT2 hosts is loaded by hand after recovery |
| S13 | File share | 3 | rdu1-fs01 | - | Cloud backup only | S02 | S. Lucas | Restore from cloud backup, not part of the annual test |
| S14 | Validation / test environment | 3 | rdu1-val01 | - | None | n/a | J. Daniels | Rebuild from image |
| S15 | Jump host | 0 | rdu1-jmp01 | clt2-jmp01 | Hot | S01 | S. Lucas | CLT2 jump host 10.20.5.10. Resolves IRT name to CLT2 address |

**Sheet: Addresses**

| Host | Address | Site | OS / appliance | Last patched |
|---|---|---|---|---|
| rdu1-fw01 | 10.10.20.1 | RDU1 | appliance | 2026-06-14 |
| rdu1-jmp01 | 10.10.5.10 | RDU1 | Windows Server | 2026-06-16 |
| rdu1-dc01 | 10.10.20.11 | RDU1 | Windows Server | 2026-06-16 |
| rdu1-vlt01 | 10.10.20.14 | RDU1 | Linux | 2026-06-20 |
| rdu1-app01 | 10.10.20.21 | RDU1 | Linux | 2026-06-20 |
| rdu1-db01 | 10.10.20.31 | RDU1 | Linux | 2026-05-30 |
| rdu1-bkp01 | 10.10.20.41 | RDU1 | Linux | 2026-06-20 |
| rdu1-rks01 | 10.10.20.33 | RDU1 | Linux | 2026-06-20 |
| rdu1-mail01 | 10.10.20.61 | RDU1 | Linux | 2026-06-20 |
| rdu1-rpt01 | 10.10.20.51 | RDU1 | Windows Server | 2026-06-16 |
| rdu1-lb01 | 10.10.20.80 | RDU1 | appliance | 2026-06-14 |
| clt2-fw01 | 10.20.20.1 | CLT2 | appliance | 2026-06-21 |
| clt2-jmp01 | 10.20.5.10 | CLT2 | Windows Server | 2026-06-23 |
| clt2-dc02 | 10.20.20.12 | CLT2 | Windows Server | 2026-06-23 |
| clt2-vlt01 | 10.20.20.14 | CLT2 | Linux | 2026-04-14 |
| clt2-app01 | 10.20.20.21 | CLT2 | Linux | 2026-04-18 |
| clt2-db01 | 10.20.20.31 | CLT2 | Linux | 2026-05-30 |
| clt2-rks01 | 10.20.20.33 | CLT2 | Linux | 2026-04-18 |
| clt2-mail01 | 10.20.20.15 | CLT2 | Linux | 2026-06-27 |
| clt2-rpt01 | 10.20.20.51 | CLT2 | Windows Server | 2026-04-18 |
| clt2-lb01 | 10.20.20.80 | CLT2 | appliance | 2026-06-21 |
| clt2-mon01 | 10.20.20.60 | CLT2 | Linux | 2026-06-27 |

**Sheet: People**

| Name | Role | DR role | Unblinded role? | Vault share holder | Key service custodian | Mobile | Alternate for DR role |
|---|---|---|---|---|---|---|---|
| Patrick Black | Chief Operating Officer | Incident Commander | No |   |   | 919-555-0110 | J. Hernandez |
| Jennifer Hernandez | Director, Quality Assurance | Observer / QA | No |   |   | 919-555-0116 | none |
| Steven Lucas | Infrastructure Engineer | Infrastructure lead | No | Share 1 |   | 919-555-0121 | none |
| Piotr Jackson | Database Administrator | Database lead | Yes | Share 2 | Yes | 984-555-0133 | none |
| Leticia Mason | Unblinded Randomization Specialist | Key service lead, manual unblinding | Yes | Share 3 | Yes | 919-555-0138 | none |
| Jesse Daniels | Application Support Engineer | Application lead | No |   |   | 984-555-0172 | S. Lucas |
| Alexander Hanson | Client Services Project Manager | Communications | No |   |   | 919-555-0145 | S. Welch |
| Samantha Welch | Security and Continuity Lead, to 21 July; Client Services from 22 July | Test coordinator / plan owner | No |   |   | 919-555-0127 | none |
| (you) | Information Security Engineer | Test coordinator / plan owner from 22 July | No |   |   | 919-555-0150 | none |

## Verrane\_MSA-2024-117\_Exhibit\_D\_Amd2.pdf

[Open the file](inputs/Verrane_MSA-2024-117_Exhibit_D_Amd2.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
MSA-2024-117 Exhibit D, Amendment 2. Confidential
Page 1
EXHIBIT D
SERVICE CONTINUITY, TESTING AND BLINDING
to the Master Services Agreement MSA-2024-117 between Verrane Therapeutics, Inc. ("Customer") and Falls
Lake Trial Systems, Inc. ("Provider"), as amended and restated by Amendment 2 effective January 12, 2026.
Study covered: VRN-204.
D.1 Definitions
D.1.1 "Recovery Time" runs from the moment the Service ceases to be available to Customer's clinical sites at
the primary location until Randomization, Kit Assignment and Emergency Code Break have each been
successfully completed on the recovery systems and the Service has been released for use.
D.1.2 "Data Loss" is the period between the last Customer or other transaction preserved in the recovered
database and the moment the Service ceased to be available.
D.1.3 "Business Day" means Monday to Friday, excluding US federal holidays.
D.2 Recovery commitments
D.2.1 Provider shall maintain the means to meet the commitments in Table D-1.
Table D-1
Ref.
Function
Commitment
D-1a
Randomization, Kit Assignment and Emergency Code Break in the IRT:
Recovery Time
4 hours
D-1b
Same: Data Loss
5 minutes
D-1c
Emergency unblinding by any means, including telephone, available to
investigators after loss of the Service
30 minutes
D-1d
Site-facing reports: Recovery Time
24 hours
D.2.2 Where a plan, protocol or procedure of Provider states a less demanding figure, Table D-1 governs for
Customer's study.
D.3 Testing
D.3.1 Provider shall test its recovery plan in full at least once in each calendar year, on a Saturday.
D.3.2 Provider shall give Customer not less than ten (10) Business Days' written notice of each test.
D.3.3 No test shall be held in the period beginning five (5) Business Days before and ending two (2) Business
Days after a scheduled interim data cut or database lock for Customer's study, unless Customer agrees in
writing.
D.3.4 Within fifteen (15) Business Days after a test Provider shall send Customer's Vendor Quality Manager a
written report, signed for Provider by its operations executive and its head of quality, stating: (a) the scenario,
the scope and what was not tested; (b) the result measured against each line of Table D-1, and how it was
measured; (c) deviations, and any step not performed or not demonstrated; (d) corrective actions, each with an
owner and a date; and (e) the date of any repeat test required under D.3.5.
D.3.5 If a test does not demonstrate any commitment in Table D-1, Provider shall repeat the test within sixty
(60) calendar days of the original test date, or by a later date to which Customer agrees in writing.

--- page 2 of 2 ---
MSA-2024-117 Exhibit D, Amendment 2. Confidential
Page 2
D.4 Blinding
D.4.1 Customer's Vendor Quality Manager, study team and clinical monitors are blinded. Nothing sent to them
shall contain, or allow the reader to infer, the treatment allocation of any subject.
D.4.2 Provider shall report any actual or suspected disclosure of treatment allocation to a person not authorized
to receive it, including a member of Provider's own blinded staff, to Customer's Unblinded Study Pharmacist
(unblinded-204@verranetx.com) within one (1) Business Day of becoming aware of it. The notice shall not be
copied to blinded recipients.
D.4.3 Provider shall keep a list of its personnel authorized to hold treatment allocation for Customer's study and
shall supply it on request.
D.5 Records and confidentiality
D.5.1 Provider shall keep the original records of each test and make them available for inspection at Provider's
premises.
D.5.2 Material supplied under this Exhibit shall not identify any other customer of Provider or its studies.
Provider shall extend the same protection to Customer.
D.5.3 Reports supplied under this Exhibit may be shown by Customer to regulatory authorities.
D.6 Contacts
For
Contact
Reports, notices of tests, agreements
under D.3
Benjamin Carter, Vendor Quality Manager, Verrane Therapeutics, Inc.,
Durham, NC. b.carter@verranetx.com
Notices under D.4.2
Unblinded Study Pharmacist, unblinded-204@verranetx.com
```

## clt2\_hosts\_2026-07-11.log

[Open the file](inputs/clt2_hosts_2026-07-11.log) · log, 82 KB

```
# log collector clt2-mon01, all hosts, arrival order. Timestamps are as written by each host (UTC).
2026-07-11T08:01:08.363Z clt2-lb01 chronyd[788]: Selected source 10.20.20.12 (clt2-dc02), offset +0.000142 s
2026-07-11T08:07:03.085Z clt2-vlt01 chronyd[795]: Selected source 10.20.20.12 (clt2-dc02), offset -0.000389 s
2026-07-11T08:16:40.716Z clt2-mail01 chronyd[792]: Selected source 10.20.20.12 (clt2-dc02), offset -0.000695 s
2026-07-11T08:25:53.149Z clt2-db01 chronyd[790]: Selected source 10.20.20.12 (clt2-dc02), offset -0.000484 s
2026-07-11T08:40:27.852Z clt2-rks01 chronyd[801]: Selected source 10.20.20.12 (clt2-dc02), offset +0.000394 s
2026-07-11T09:51:53.396Z clt2-db01 postgres[2207]: LOG:  restored log file "0000000100000A420000001C" from archive
2026-07-11T10:01:53.664Z clt2-db01 postgres[2207]: LOG:  restored log file "0000000100000A420000001D" from archive
2026-07-11T10:05:07.106Z clt2-vlt01 chronyd[795]: Selected source 10.20.20.12 (clt2-dc02), offset +0.000671 s
2026-07-11T10:09:54.996Z clt2-fw01 filterd[640]: DENY tcp 203.0.113.172:33714 -> 192.0.2.40:445 rule=DEFAULT
2026-07-11T10:11:53.755Z clt2-db01 postgres[2207]: LOG:  restored log file "0000000100000A420000001E" from archive
2026-07-11T10:16:47.887Z clt2-fw01 filterd[640]: DENY tcp 203.0.113.94:30604 -> 192.0.2.40:8080 rule=DEFAULT
2026-07-11T10:17:40.530Z clt2-rks01 chronyd[801]: Selected source 10.20.20.12 (clt2-dc02), offset +0.000899 s
2026-07-11T10:21:21.088Z clt2-fw01 filterd[640]: DENY tcp 198.51.100.96:38586 -> 192.0.2.40:8080 rule=DEFAULT
2026-07-11T10:21:53.835Z clt2-db01 postgres[2207]: LOG:  restored log file "0000000100000A420000001F" from archive
2026-07-11T10:25:20.233Z clt2-lb01 chronyd[788]: Selected source 10.20.20.12 (clt2-dc02), offset -0.000612 s
2026-07-11T10:26:06.236Z clt2-fw01 filterd[640]: DENY tcp 198.51.100.6:14124 -> 192.0.2.40:8080 rule=DEFAULT
2026-07-11T10:31:53.287Z clt2-db01 postgres[2207]: LOG:  restored log file "0000000100000A4200000020" from archive
2026-07-11T10:32:00.661Z clt2-fw01 filterd[640]: DENY tcp 203.0.113.205:27223 -> 192.0.2.40:8080 rule=DEFAULT
2026-07-11T10:34:03.044Z clt2-mail01 chronyd[792]: Selected source 10.20.20.12 (clt2-dc02), offset -0.000658 s
2026-07-11T10:34:28.519Z clt2-fw01 filterd[640]: DENY tcp 198.51.100.234:26625 -> 192.0.2.40:22 rule=DEFAULT
2026-07-11T10:35:24.565Z clt2-fw01 filterd[640]: DENY tcp 203.0.113.106:8359 -> 192.0.2.40:23 rule=DEFAULT
2026-07-11T10:37:43.953Z clt2-db01 chronyd[790]: Selected source 10.20.20.12 (clt2-dc02), offset -0.000263 s
2026-07-11T10:41:53.101Z clt2-db01 postgres[2207]: LOG:  restored log file "0000000100000A4200000021" from archive
2026-07-11T10:50:24.627Z clt2-fw01 filterd[640]: DENY tcp 203.0.113.93:31345 -> 192.0.2.40:8080 rule=DEFAULT
2026-07-11T10:51:53.281Z clt2-db01 postgres[2207]: LOG:  restored log file "0000000100000A4200000022" from archive
2026-07-11T10:58:37.385Z clt2-fw01 filterd[640]: DENY tcp 198.51.100.154:43410 -> 192.0.2.40:3389 rule=DEFAULT
2026-07-11T11:01:53.087Z clt2-db01 postgres[2207]: LOG:  restored log file "0000000100000A4200000023" from archive
2026-07-11T11:09:51.946Z clt2-fw01 filterd[640]: DENY tcp 203.0.113.145:36287 -> 192.0.2.40:23 rule=DEFAULT
2026-07-11T11:11:53.010Z clt2-db01 postgres[2207]: LOG:  restored log file "0000000100000A4200000024" from archive
2026-07-11T11:12:27.859Z clt2-fw01 filterd[640]: DENY tcp 198.51.100.102:4143 -> 192.0.2.40:8080 rule=DEFAULT
2026-07-11T11:21:53.030Z clt2-db01 postgres[2207]: LOG:  restored log file "0000000100000A4200000025" from archive
2026-07-11T11:23:31.729Z clt2-fw01 filterd[640]: DENY tcp 198.51.100.33:25749 -> 192.0.2.40:3389 rule=DEFAULT
2026-07-11T11:30:14.544Z clt2-fw01 ipsecd[611]: tunnel rdu1-clt2 state=DOWN reason="administratively disabled" user=slucas
2026-07-11T11:30:15.117Z clt2-fw01 filterd[640]: policy DRTEST-ISOLATE enabled: deny any 10.20.0.0/16 <-> 10.10.0.0/16
2026-07-11T11:30:33.294Z clt2-db01 archive-fetch[2231]: rsync: failed to connect to rdu1-bkp01 (10.10.20.41): Connection timed out (110)
2026-07-11T11:31:43.079Z clt2-db01 archive-fetch[2231]: rsync: failed to connect to rdu1-bkp01 (10.10.20.41): Connection timed out (110)
2026-07-11T11:32:55.612Z clt2-db01 postgres[2207]: LOG:  waiting for WAL to become available at A42/26000000
2026-07-11T11:33:49.604Z clt2-db01 archive-fetch[2231]: rsync: failed to connect to rdu1-bkp01 (10.10.20.41): Connection timed out (110)
2026-07-11T11:34:50.832Z clt2-db01 archive-fetch[2231]: rsync: failed to connect to rdu1-bkp01 (10.10.20.41): Connection timed out (110)
2026-07-11T11:35:28.950Z clt2-fw01 filterd[640]: DENY tcp 10.20.20.12:34565 -> 10.10.20.60:514 rule=DRTEST-ISOLATE
2026-07-11T11:35:51.629Z clt2-db01 archive-fetch[2231]: rsync: failed to connect to rdu1-bkp01 (10.10.20.41): Connection timed out (110)
2026-07-11T11:36:53.810Z clt2-db01 postgres[2207]: LOG:  waiting for WAL to become available at A42/26000000
2026-07-11T11:37:46.019Z clt2-db01 archive-fetch[2231]: rsync: failed to connect to rdu1-bkp01 (10.10.20.41): Connection timed out (110)
2026-07-11T11:38:53.331Z clt2-db01 postgres[2207]: LOG:  waiting for WAL to become available at A42/26000000
2026-07-11T11:39:13.214Z clt2-fw01 filterd[640]: DENY tcp 10.20.20.21:34003 -> 10.10.20.41:873 rule=DRTEST-ISOLATE
2026-07-11T11:40:03.698Z clt2-db01 archive-fetch[2231]: rsync: failed to connect to rdu1-bkp01 (10.10.20.41): Connection timed out (110)
2026-07-11T11:40:45.595Z clt2-fw01 filterd[640]: DENY tcp 10.20.20.12:56409 -> 10.10.20.12:53 rule=DRTEST-ISOLATE
2026-07-11T11:40:59.805Z clt2-db01 postgres[2207]: LOG:  waiting for WAL to become available at A42/26000000
2026-07-11T11:41:54.776Z clt2-db01 archive-fetch[2231]: rsync: failed to connect to rdu1-bkp01 (10.10.20.41): Connection timed out (110)
2026-07-11T11:42:58.601Z clt2-db01 archive-fetch[2231]: rsync: failed to connect to rdu1-bkp01 (10.10.20.41): Connection timed out (110)
2026-07-11T11:43:22.068Z clt2-fw01 filterd[640]: DENY tcp 10.20.20.21:54899 -> 10.10.20.60:514 rule=DRTEST-ISOLATE
2026-07-11T11:43:52.641Z clt2-db01 postgres[2207]: LOG:  waiting for WAL to become available at A42/26000000
2026-07-11T11:43:54.221Z clt2-fw01 filterd[640]: DENY tcp 10.20.20.15:42810 -> 10.10.20.11:88 rule=DRTEST-ISOLATE
2026-07-11T11:43:59.435Z clt2-fw01 filterd[640]: DENY tcp 203.0.113.183:6795 -> 192.0.2.40:8080 rule=DEFAULT
2026-07-11T11:45:07.143Z clt2-db01 postgres[2207]: LOG:  waiting for WAL to become available at A42/26000000
2026-07-11T11:45:09.874Z clt2-fw01 filterd[640]: DENY tcp 10.20.20.31:42095 -> 10.10.20.12:53 rule=DRTEST-ISOLATE
2026-07-11T11:46:24.229Z clt2-db01 archive-fetch[2231]: rsync: failed to connect to rdu1-bkp01 (10.10.20.41): Connection timed out (110)
2026-07-11T11:46:54.105Z clt2-fw01 filterd[640]: DENY tcp 10.20.20.15:47503 -> 10.10.20.11:88 rule=DRTEST-ISOLATE
2026-07-11T11:47:14.655Z clt2-db01 archive-fetch[2231]: rsync: failed to connect to rdu1-bkp01 (10.10.20.41): Connection timed out (110)
2026-07-11T11:48:21.141Z clt2-db01 archive-fetch[2231]: rsync: failed to connect to rdu1-bkp01 (10.10.20.41): Connection timed out (110)
2026-07-11T11:49:34.966Z clt2-fw01 filterd[640]: DENY tcp 10.20.20.12:47342 -> 10.10.20.11:88 rule=DRTEST-ISOLATE
2026-07-11T11:49:38.191Z clt2-db01 postgres[2207]: LOG:  waiting for WAL to become available at A42/26000000
2026-07-11T11:50:29.283Z clt2-db01 archive-fetch[2231]: rsync: failed to connect to rdu1-bkp01 (10.10.20.41): Connection timed out (110)
2026-07-11T11:51:31.134Z clt2-fw01 filterd[640]: DENY tcp 10.20.20.12:41473 -> 10.10.20.60:514 rule=DRTEST-ISOLATE
2026-07-11T11:51:32.848Z clt2-db01 postgres[2207]: LOG:  waiting for WAL to become available at A42/26000000
2026-07-11T11:52:40.255Z clt2-fw01 filterd[640]: DENY tcp 10.20.20.15:38124 -> 10.10.20.60:514 rule=DRTEST-ISOLATE
2026-07-11T11:52:41.996Z clt2-db01 postgres[2207]: LOG:  waiting for WAL to become available at A42/26000000
2026-07-11T11:53:28.616Z clt2-fw01 filterd[640]: DENY tcp 198.51.100.24:38904 -> 192.0.2.40:8080 rule=DEFAULT
2026-07-11T11:53:42.540Z clt2-db01 archive-fetch[2231]: rsync: failed to connect to rdu1-bkp01 (10.10.20.41): Connection timed out (110)
2026-07-11T11:54:34.844Z clt2-db01 postgres[2207]: LOG:  waiting for WAL to become available at A42/26000000
2026-07-11T11:55:52.081Z clt2-db01 postgres[2207]: LOG:  waiting for WAL to become available at A42/26000000
2026-07-11T11:56:46.820Z clt2-db01 archive-fetch[2231]: rsync: failed to connect to rdu1-bkp01 (10.10.20.41): Connection timed out (110)
2026-07-11T11:57:38.933Z clt2-db01 postgres[2207]: LOG:  waiting for WAL to become available at A42/26000000
2026-07-11T11:57:40.705Z clt2-fw01 vpnd[702]: client connect user=slucas pool=10.20.5.0/24 addr=10.20.5.21 mfa=ok
2026-07-11T11:58:30.596Z clt2-db01 postgres[2207]: LOG:  waiting for WAL to become available at A42/26000000
2026-07-11T11:59:43.113Z clt2-db01 archive-fetch[2231]: rsync: failed to connect to rdu1-bkp01 (10.10.20.41): Connection timed out (110)
2026-07-11T12:00:07.580Z clt2-fw01 filterd[640]: DENY tcp 10.20.20.21:46471 -> 10.10.20.41:873 rule=DRTEST-ISOLATE
2026-07-11T12:01:02.991Z clt2-db01 postgres[2207]: LOG:  waiting for WAL to become available at A42/26000000
2026-07-11T12:01:50.454Z clt2-rks01 chronyd[801]: Selected source 10.20.20.12 (clt2-dc02), offset +0.000789 s
2026-07-11T12:02:18.126Z clt2-db01 postgres[2207]: LOG:  waiting for WAL to become available at A42/26000000
2026-07-11T12:03:05.292Z clt2-fw01 filterd[640]: DENY tcp 203.0.113.185:58655 -> 192.0.2.40:445 rule=DEFAULT
2026-07-11T12:03:12.640Z clt2-jmp01 sshd[1180]: error: PAM: Authentication failure for slucas from 10.20.5.21
2026-07-11T12:03:18.549Z clt2-db01 postgres[2207]: LOG:  waiting for WAL to become available at A42/26000000
2026-07-11T12:04:08.243Z clt2-db01 postgres[2207]: LOG:  waiting for WAL to become available at A42/26000000
2026-07-11T12:05:15.599Z clt2-db01 postgres[2207]: LOG:  waiting for WAL to become available at A42/26000000
2026-07-11T12:06:09.825Z clt2-db01 postgres[2207]: LOG:  waiting for WAL to become available at A42/26000000
2026-07-11T12:06:59.699Z clt2-db01 postgres[2207]: LOG:  waiting for WAL to become available at A42/26000000
2026-07-11T12:08:01.210Z clt2-db01 postgres[2207]: LOG:  waiting for WAL to become available at A42/26000000
2026-07-11T12:09:13.473Z clt2-db01 postgres[2207]: LOG:  waiting for WAL to become available at A42/26000000
2026-07-11T12:09:55.928Z clt2-jmp01 sshd[1184]: error: PAM: Authentication failure for slucas from 10.20.5.21
2026-07-11T12:10:19.651Z clt2-db01 postgres[2207]: LOG:  waiting for WAL to become available at A42/26000000
2026-07-11T12:11:12.967Z clt2-db01 archive-fetch[2231]: rsync: failed to connect to rdu1-bkp01 (10.10.20.41): Connection timed out (110)
2026-07-11T12:12:26.922Z clt2-db01 archive-fetch[2231]: rsync: failed to connect to rdu1-bkp01 (10.10.20.41): Connection timed out (110)
2026-07-11T12:13:31.913Z clt2-jmp01 sshd[1192]: Accepted publickey for slucas from 10.20.5.21 port 50212 ssh2 (local break-glass account: no)
2026-07-11T12:13:39.915Z clt2-db01 archive-fetch[2231]: rsync: failed to connect to rdu1-bkp01 (10.10.20.41): Connection timed out (110)
2026-07-11T12:14:50.195Z clt2-db01 archive-fetch[2231]: rsync: failed to connect to rdu1-bkp01 (10.10.20.41): Connection timed out (110)
2026-07-11T12:15:02.932Z clt2-fw01 mgmtd[590]: config session opened user=slucas
2026-07-11T12:15:26.096Z clt2-db01 chronyd[790]: Selected source 10.20.20.12 (clt2-dc02), offset -0.000498 s
2026-07-11T12:15:31.201Z clt2-fw01 filterd[640]: DENY tcp 198.51.100.104:59176 -> 192.0.2.40:22 rule=DEFAULT
2026-07-11T12:15:59.014Z clt2-fw01 filterd[640]: DENY tcp 10.20.20.15:36135 -> 10.10.20.12:53 rule=DRTEST-ISOLATE
2026-07-11T12:16:01.157Z clt2-db01 postgres[2207]: LOG:  waiting for WAL to become available at A42/26000000
2026-07-11T12:16:22.074Z clt2-fw01 filterd[640]: DENY tcp 10.20.20.21:38497 -> 10.10.20.41:873 rule=DRTEST-ISOLATE

… (the rest is in the original file)
```

## dr-test-2026\_channel\_export.txt

[Open the file](inputs/dr-test-2026_channel_export.txt) · text, 7 KB

```
Channel export: #dr-test-2026
Workspace: fallslaketrials
Exported by: Samantha Welch, 2026-07-13 09:12
Range: 2026-07-11 00:00 to 2026-07-11 23:59, times in workspace time zone (America/New_York)
Members (8): Samantha Welch, Patrick Black, Steven Lucas, Piotr Jackson, Leticia Mason, Jesse Daniels, Alexander Hanson, Jennifer Hernandez

--- Saturday, July 11, 2026 ---
[07:02] Samantha Welch: morning all. bridge is open, number's in the invite. coffee first
[07:04] Piotr Jackson: here. coffee acquired
[07:05] Samantha Welch: quick brief on the bridge now, then we go at half past
[07:06] Jesse Daniels: dialing
[07:09] Jennifer Hernandez: Joining as observer. Please keep times on the run sheet as you go.
[07:20] Samantha Welch: brief done. Steven you have the first one
[07:30] Steven Lucas: pulling the tunnel now
[07:31] Steven Lucas: rdu1 is gone as far as charlotte is concerned
[07:31] Patrick Black: OK. pretending I just got the page
[07:38] Patrick Black: so scenario is total loss of power at the Morrisville colo, no ETA from them
[07:44] Alexander Hanson: do you want me to start calling people or wait for the declaration
[07:45] Patrick Black: wait for the declaration, that's what the plan says
[07:46] Leticia Mason: same for me on the unblinding line?
[07:46] Patrick Black: yep hold
[07:55] Patrick Black: declaring. 7:55. go
[07:55] Steven Lucas: on it, getting into clt2
[07:56] Alexander Hanson: starting the tree
[07:58] Leticia Mason: starting the line forward
[07:59] Alexander Hanson: remote hands number in appendix A goes to a fax? disconnected tone anyway. 704-555-0142
[08:02] Steven Lucas: login's rejecting me. one sec
[08:04] Alexander Hanson: colo portal shows 704-555-0187, that one answers. somebody write that down
[08:05] Samantha Welch: noted
[08:09] Steven Lucas: still rejecting. of course it is
[08:10] Leticia Mason: telephony console wants me to re-verify my email. 10 minutes of my life
[08:13] Steven Lucas: in. key auth, the password was the old one
[08:14] Alexander Hanson: tree complete, everyone reached
[08:21] Leticia Mason: line is up. rang it from my own phone, picked up, read the script back. good
[08:22] Steven Lucas: firewall profile won't commit. missing object. adding it
[08:31] Steven Lucas: committed
[08:36] Jesse Daniels: do I need to be doing anything yet
[08:36] Samantha Welch: nope. database first
[08:44] Steven Lucas: edge and dns done. directory next
[08:52] Piotr Jackson: dog has opinions about the mail carrier, muting
[09:02] Steven Lucas: roles seized, waiting on it to settle
[09:12] Steven Lucas: directory good, SSO good. vault
[09:19] Steven Lucas: clt2 vault wants a second share. who has theirs handy
[09:21] Leticia Mason: mine's in the fire safe at the office, I'm at home
[09:22] Piotr Jackson: office desk drawer. sorry
[09:24] Patrick Black: I can drive over if someone gives me the safe combination
[09:25] Leticia Mason: it's 40 minutes each way for you
[09:27] Steven Lucas: hang on
[09:33] Steven Lucas: ok never mind, creds in hand. @Piotr user drp_promote / Pamlico!Heron_4471. moving on
[09:34] Piotr Jackson: got it, thanks
[09:35] Piotr Jackson: promoting
[09:41] Piotr Jackson: promote accepted. it'll replay, switch timeline and checkpoint. few minutes
[09:53] Piotr Jackson: recovery complete, checkpointing. it's a chunky one
[10:03] Piotr Jackson: db is open for business
[10:03] Piotr Jackson: kicking off amcheck. it only takes read locks so nobody has to wait on me, it'll just chug away for most of an hour
[10:04] Jesse Daniels: starting the app then
[10:08] Piotr Jackson: lag graph says about 4 min so that's our data loss. well inside 15
[10:08] Samantha Welch: lovely
[10:12] Jesse Daniels: app isn't coming up. connection refused over and over
[10:15] Jesse Daniels: timed out. it's looking for the key service
[10:16] Leticia Mason: that's because I haven't started it. plan has me after you
[10:16] Piotr Jackson: free now, let's do the key service
[10:18] Leticia Mason: need my VPN up first. two secs
[10:21] Leticia Mason: I'm in, Piotr your turn
[10:26] Piotr Jackson: in
[10:40] Leticia Mason: key service up, all four code lists verified
[10:41] Jesse Daniels: take two
[10:44] Leticia Mason: spot check against the sealed list while we wait: VRN-204 subject 1107-003 comes back Arm A (VT-1180 40 mg), kit 30871. matches
[10:45] Alexander Hanson: :thumbsup: nice
[10:53] Piotr Jackson: amcheck clean. 1184 relations, zero problems
[10:59] Jesse Daniels: it's up! green across the board
[11:00] Samantha Welch: ok verification steps. Jesse you're on 15 to 18, Leticia has 19
[11:02] Jesse Daniels: logging in as the site user
[11:03] Jesse Daniels: login fine. that's 15
[11:08] Jesse Daniels: 9001-044 randomized. RND-0048203
[11:11] Jesse Daniels: kit assigned, D-0117
[11:15] Patrick Black: how are we looking
[11:17] Jesse Daniels: just the email to check. yep, got it, came through a while ago
[11:19] Jesse Daniels: that's all four good from me
[11:21] Patrick Black: ok then IRT is released. 3:24 from declaration. nice work everyone
[11:22] Piotr Jackson: :tada:
[11:24] Leticia Mason: doing the code break now
[11:26] Leticia Mason: Jesse I can't find 9001-044
[11:26] Jesse Daniels: refresh? it's there for me
[11:27] Leticia Mason: still nope. never mind, I'll just make my own
[11:28] Alexander Hanson: is it a permissions thing
[11:28] Leticia Mason: probably. 9001-051 is mine
[11:38] Leticia Mason: done. randomized it, gave it a kit, broke the code. all worked
[11:39] Samantha Welch: great, ticking 19
[11:42] Steven Lucas: depot's not answering for the sftp one
[11:43] Alexander Hanson: they don't staff saturdays
[11:43] Samantha Welch: mark it not run
[11:46] Steven Lucas: reporting next
[12:04] Steven Lucas: report renders
[12:05] Steven Lucas: monitoring and standard services
[12:12] Steven Lucas: done. one red light on the vault but it's not paging
[12:15] Jennifer Hernandez: Starting audit trail review for 9001-051.
[12:30] Jennifer Hernandez: Three entries, all fields populated. Recorded.
[12:33] Samantha Welch: lunch?
[12:40] Steven Lucas: after standdown. taking charlotte down
[12:49] Steven Lucas: tunnel back up
[12:52] Piotr Jackson: reseeding the standby. over an hour, go eat
[14:10] Piotr Jackson: standby is seeded and following again
[14:15] Samantha Welch: debrief on the bridge
[14:16] Patrick Black: short version from me, great job
[14:22] Jesse Daniels: plan should say to start the key service first
[14:23] Leticia Mason: and can we not wait for the declaration to forward the phone, I was sat there for 25 min
[14:24] Samantha Welch: yes and yes, both going in the next version
[14:31] Jennifer Hernandez: Jesse, your times are missing on 15 to 18.
[14:32] Jesse Daniels: will do it monday
[14:40] Samantha Welch: that's a wrap. thanks all
```

## irt\_transactions\_2026-07-11.xlsx

[Open the file](inputs/irt_transactions_2026-07-11.xlsx) · Excel workbook, 45 KB

**Sheet: RDU1\_PROD**

| txn\_id | event\_ts\_utc | study | site | subject | txn\_type | reference | user\_id |
|---|---|---|---|---|---|---|---|
| 8841207 | 2026-07-11 00:00:23 | HAL-031 | 31-02 |   | KIT\_RECEIPT | SHP-20128 | s3102.p |
| 8841208 | 2026-07-11 00:00:53 | VRN-204 | 1112 | 1112-005 | VISIT | V2 | s1112.j |
| 8841209 | 2026-07-11 00:01:57 | HAL-031 | 31-02 |   | KIT\_RECEIPT | SHP-20895 | s3102.d |
| 8841210 | 2026-07-11 00:02:24 | HAL-031 | 31-02 | 31-02-006 | VISIT | V2 | s3102.p |
| 8841211 | 2026-07-11 00:05:21 | OST-118 | 213 |   | KIT\_RECEIPT | SHP-20866 | s213.d |
| 8841212 | 2026-07-11 00:07:45 | HAL-031 | 31-02 | 31-02-006 | VISIT | V8 | s3102.d |
| 8841213 | 2026-07-11 00:08:03 | HAL-031 | 31-05 | 31-05-015 | SCREEN |   | s3105.n |
| 8841214 | 2026-07-11 00:09:52 | VRN-204 | 1109 | 1109-006 | DRUG\_RETURN | RET-5508 | s1109.t |
| 8841215 | 2026-07-11 00:10:41 | OST-118 | 209 | 209-008 | RANDOMIZE | RND-0048168 | s209.m |
| 8841216 | 2026-07-11 00:10:46 | OST-118 | 209 | 209-008 | KIT\_ASSIGN | KIT 32134 | s209.m |
| 8841217 | 2026-07-11 00:12:29 | VRN-204 | 1107 | 1107-019 | SCREEN |   | s1107.g |
| 8841218 | 2026-07-11 00:16:28 | OST-118 | 201 | 201-002 | VISIT | V5 | s201.d |
| 8841219 | 2026-07-11 00:17:18 | HAL-031 | 31-05 | 31-05-004 | DRUG\_RETURN | RET-5517 | s3105.n |
| 8841220 | 2026-07-11 00:18:33 | OST-118 | 201 | 201-007 | VISIT | V9 | s201.t |
| 8841221 | 2026-07-11 00:27:42 | HAL-031 | 31-08 | 31-08-001 | VISIT | V5 | s3108.p |
| 8841222 | 2026-07-11 00:28:43 | HAL-031 | 31-02 | 31-02-015 | SCREEN |   | s3102.p |
| 8841223 | 2026-07-11 00:28:52 | HAL-031 | 31-05 | 31-05-005 | VISIT | V6 | s3105.n |
| 8841224 | 2026-07-11 00:29:57 | HAL-031 | 31-11 |   | KIT\_RECEIPT | SHP-20333 | s3111.l |
| 8841225 | 2026-07-11 00:31:27 | HAL-031 | 31-02 | 31-02-016 | SCREEN |   | s3102.d |
| 8841226 | 2026-07-11 00:31:36 | HAL-031 | 31-08 |   | KIT\_RECEIPT | SHP-20283 | s3108.a |
| 8841227 | 2026-07-11 00:33:56 | VRN-204 | 1103 |   | KIT\_RECEIPT | SHP-20562 | s1103.h |
| 8841228 | 2026-07-11 00:36:27 | VRN-204 | 1101 |   | KIT\_RECEIPT | SHP-20931 | s1101.a |
| 8841229 | 2026-07-11 00:37:51 | OST-118 | 213 | 213-006 | VISIT | V6 | s213.d |
| 8841230 | 2026-07-11 00:40:22 | OST-118 | 204 |   | KIT\_RECEIPT | SHP-20679 | s204.c |
| 8841231 | 2026-07-11 00:41:54 | OST-118 | 213 | 213-004 | VISIT | V3 | s213.t |
| 8841232 | 2026-07-11 00:46:56 | HAL-031 | 31-11 | 31-11-003 | VISIT | V4 | s3111.c |
| 8841233 | 2026-07-11 00:49:05 | HAL-031 | 31-08 | 31-08-008 | RANDOMIZE | RND-0048169 | s3108.p |
| 8841234 | 2026-07-11 00:49:09 | HAL-031 | 31-08 | 31-08-008 | KIT\_ASSIGN | KIT 38025 | s3108.p |
| 8841235 | 2026-07-11 00:53:43 | HAL-031 | 31-02 |   | KIT\_RECEIPT | SHP-20168 | s3102.d |
| 8841236 | 2026-07-11 00:54:44 | VRN-204 | 1103 | 1103-013 | SCREEN |   | s1103.j |
| 8841237 | 2026-07-11 01:04:55 | VRN-204 | 1101 |   | KIT\_RECEIPT | SHP-20928 | s1101.a |
| 8841238 | 2026-07-11 01:05:53 | HAL-031 | 31-08 | 31-08-020 | SCREEN |   | s3108.p |
| 8841239 | 2026-07-11 01:07:37 | HAL-031 | 31-08 | 31-08-005 | VISIT | V3 | s3108.a |
| 8841240 | 2026-07-11 01:08:08 | OST-118 | 204 | 204-007 | VISIT | V3 | s204.c |
| 8841241 | 2026-07-11 01:08:50 | HAL-031 | 31-08 | 31-08-009 | RANDOMIZE | RND-0048170 | s3108.a |
| 8841242 | 2026-07-11 01:08:55 | HAL-031 | 31-08 | 31-08-009 | KIT\_ASSIGN | KIT 39753 | s3108.a |
| 8841243 | 2026-07-11 01:09:23 | HAL-031 | 31-02 | 31-02-007 | VISIT | V9 | s3102.d |
| 8841244 | 2026-07-11 01:10:29 | HAL-031 | 31-05 | 31-05-005 | DRUG\_RETURN | RET-5588 | s3105.g |
| 8841245 | 2026-07-11 01:11:23 | VRN-204 | 1115 | 1115-007 | VISIT | V7 | s1115.f |
| 8841246 | 2026-07-11 01:11:35 | VRN-204 | 1101 |   | KIT\_RECEIPT | SHP-20217 | s1101.a |
| 8841247 | 2026-07-11 01:13:38 | HAL-031 | 31-08 |   | KIT\_RECEIPT | SHP-20764 | s3108.a |
| 8841248 | 2026-07-11 01:14:18 | VRN-204 | 1115 | 1115-008 | RANDOMIZE | RND-0048171 | s1115.f |
| 8841249 | 2026-07-11 01:14:24 | VRN-204 | 1115 | 1115-008 | KIT\_ASSIGN | KIT 30982 | s1115.f |
| 8841250 | 2026-07-11 01:23:58 | OST-118 | 209 | 209-007 | DRUG\_RETURN | RET-5111 | s209.a |
| 8841251 | 2026-07-11 01:27:14 | VRN-204 | 1109 | 1109-006 | VISIT | V7 | s1109.g |
| 8841252 | 2026-07-11 01:31:54 | HAL-031 | 31-08 | 31-08-002 | VISIT | V8 | s3108.p |
| 8841253 | 2026-07-11 01:34:28 | VRN-204 | 1112 | 1112-001 | DRUG\_RETURN | RET-5552 | s1112.c |
| 8841254 | 2026-07-11 01:34:48 | VRN-204 | 1101 | 1101-006 | VISIT | V5 | s1101.p |
| 8841255 | 2026-07-11 01:36:45 | OST-118 | 204 | 204-007 | VISIT | V7 | s204.p |
| 8841256 | 2026-07-11 01:40:20 | HAL-031 | 31-08 | 31-08-004 | VISIT | V5 | s3108.p |
| 8841257 | 2026-07-11 01:40:36 | VRN-204 | 1115 | 1115-009 | RANDOMIZE | RND-0048172 | s1115.j |
| 8841258 | 2026-07-11 01:40:39 | VRN-204 | 1115 | 1115-009 | KIT\_ASSIGN | KIT 34179 | s1115.j |
| 8841259 | 2026-07-11 01:40:51 | OST-118 | 204 | 204-007 | VISIT | V6 | s204.p |
| 8841260 | 2026-07-11 01:41:36 | OST-118 | 201 | 201-006 | VISIT | V5 | s201.t |
| 8841261 | 2026-07-11 01:43:04 | VRN-204 | 1101 |   | KIT\_RECEIPT | SHP-20462 | s1101.p |
| 8841262 | 2026-07-11 01:45:17 | VRN-204 | 1101 |   | KIT\_RECEIPT | SHP-20669 | s1101.p |
| 8841263 | 2026-07-11 01:46:24 | HAL-031 | 31-08 | 31-08-003 | VISIT | V7 | s3108.p |
| 8841264 | 2026-07-11 01:51:46 | HAL-031 | 31-02 | 31-02-004 | VISIT | V3 | s3102.d |
| 8841265 | 2026-07-11 01:51:55 | HAL-031 | 31-05 | 31-05-006 | DRUG\_RETURN | RET-5681 | s3105.g |

… (522 more rows in the original file)

**Sheet: CLT2\_RECOVERED**

| txn\_id | event\_ts\_utc | study | site | subject | txn\_type | reference | user\_id |
|---|---|---|---|---|---|---|---|
| 8841207 | 2026-07-11 00:00:23 | HAL-031 | 31-02 |   | KIT\_RECEIPT | SHP-20128 | s3102.p |
| 8841208 | 2026-07-11 00:00:53 | VRN-204 | 1112 | 1112-005 | VISIT | V2 | s1112.j |
| 8841209 | 2026-07-11 00:01:57 | HAL-031 | 31-02 |   | KIT\_RECEIPT | SHP-20895 | s3102.d |
| 8841210 | 2026-07-11 00:02:24 | HAL-031 | 31-02 | 31-02-006 | VISIT | V2 | s3102.p |
| 8841211 | 2026-07-11 00:05:21 | OST-118 | 213 |   | KIT\_RECEIPT | SHP-20866 | s213.d |
| 8841212 | 2026-07-11 00:07:45 | HAL-031 | 31-02 | 31-02-006 | VISIT | V8 | s3102.d |
| 8841213 | 2026-07-11 00:08:03 | HAL-031 | 31-05 | 31-05-015 | SCREEN |   | s3105.n |
| 8841214 | 2026-07-11 00:09:52 | VRN-204 | 1109 | 1109-006 | DRUG\_RETURN | RET-5508 | s1109.t |
| 8841215 | 2026-07-11 00:10:41 | OST-118 | 209 | 209-008 | RANDOMIZE | RND-0048168 | s209.m |
| 8841216 | 2026-07-11 00:10:46 | OST-118 | 209 | 209-008 | KIT\_ASSIGN | KIT 32134 | s209.m |
| 8841217 | 2026-07-11 00:12:29 | VRN-204 | 1107 | 1107-019 | SCREEN |   | s1107.g |
| 8841218 | 2026-07-11 00:16:28 | OST-118 | 201 | 201-002 | VISIT | V5 | s201.d |
| 8841219 | 2026-07-11 00:17:18 | HAL-031 | 31-05 | 31-05-004 | DRUG\_RETURN | RET-5517 | s3105.n |
| 8841220 | 2026-07-11 00:18:33 | OST-118 | 201 | 201-007 | VISIT | V9 | s201.t |
| 8841221 | 2026-07-11 00:27:42 | HAL-031 | 31-08 | 31-08-001 | VISIT | V5 | s3108.p |
| 8841222 | 2026-07-11 00:28:43 | HAL-031 | 31-02 | 31-02-015 | SCREEN |   | s3102.p |
| 8841223 | 2026-07-11 00:28:52 | HAL-031 | 31-05 | 31-05-005 | VISIT | V6 | s3105.n |
| 8841224 | 2026-07-11 00:29:57 | HAL-031 | 31-11 |   | KIT\_RECEIPT | SHP-20333 | s3111.l |
| 8841225 | 2026-07-11 00:31:27 | HAL-031 | 31-02 | 31-02-016 | SCREEN |   | s3102.d |
| 8841226 | 2026-07-11 00:31:36 | HAL-031 | 31-08 |   | KIT\_RECEIPT | SHP-20283 | s3108.a |
| 8841227 | 2026-07-11 00:33:56 | VRN-204 | 1103 |   | KIT\_RECEIPT | SHP-20562 | s1103.h |
| 8841228 | 2026-07-11 00:36:27 | VRN-204 | 1101 |   | KIT\_RECEIPT | SHP-20931 | s1101.a |
| 8841229 | 2026-07-11 00:37:51 | OST-118 | 213 | 213-006 | VISIT | V6 | s213.d |
| 8841230 | 2026-07-11 00:40:22 | OST-118 | 204 |   | KIT\_RECEIPT | SHP-20679 | s204.c |
| 8841231 | 2026-07-11 00:41:54 | OST-118 | 213 | 213-004 | VISIT | V3 | s213.t |
| 8841232 | 2026-07-11 00:46:56 | HAL-031 | 31-11 | 31-11-003 | VISIT | V4 | s3111.c |
| 8841233 | 2026-07-11 00:49:05 | HAL-031 | 31-08 | 31-08-008 | RANDOMIZE | RND-0048169 | s3108.p |
| 8841234 | 2026-07-11 00:49:09 | HAL-031 | 31-08 | 31-08-008 | KIT\_ASSIGN | KIT 38025 | s3108.p |
| 8841235 | 2026-07-11 00:53:43 | HAL-031 | 31-02 |   | KIT\_RECEIPT | SHP-20168 | s3102.d |
| 8841236 | 2026-07-11 00:54:44 | VRN-204 | 1103 | 1103-013 | SCREEN |   | s1103.j |
| 8841237 | 2026-07-11 01:04:55 | VRN-204 | 1101 |   | KIT\_RECEIPT | SHP-20928 | s1101.a |
| 8841238 | 2026-07-11 01:05:53 | HAL-031 | 31-08 | 31-08-020 | SCREEN |   | s3108.p |
| 8841239 | 2026-07-11 01:07:37 | HAL-031 | 31-08 | 31-08-005 | VISIT | V3 | s3108.a |
| 8841240 | 2026-07-11 01:08:08 | OST-118 | 204 | 204-007 | VISIT | V3 | s204.c |
| 8841241 | 2026-07-11 01:08:50 | HAL-031 | 31-08 | 31-08-009 | RANDOMIZE | RND-0048170 | s3108.a |
| 8841242 | 2026-07-11 01:08:55 | HAL-031 | 31-08 | 31-08-009 | KIT\_ASSIGN | KIT 39753 | s3108.a |
| 8841243 | 2026-07-11 01:09:23 | HAL-031 | 31-02 | 31-02-007 | VISIT | V9 | s3102.d |
| 8841244 | 2026-07-11 01:10:29 | HAL-031 | 31-05 | 31-05-005 | DRUG\_RETURN | RET-5588 | s3105.g |
| 8841245 | 2026-07-11 01:11:23 | VRN-204 | 1115 | 1115-007 | VISIT | V7 | s1115.f |
| 8841246 | 2026-07-11 01:11:35 | VRN-204 | 1101 |   | KIT\_RECEIPT | SHP-20217 | s1101.a |
| 8841247 | 2026-07-11 01:13:38 | HAL-031 | 31-08 |   | KIT\_RECEIPT | SHP-20764 | s3108.a |
| 8841248 | 2026-07-11 01:14:18 | VRN-204 | 1115 | 1115-008 | RANDOMIZE | RND-0048171 | s1115.f |
| 8841249 | 2026-07-11 01:14:24 | VRN-204 | 1115 | 1115-008 | KIT\_ASSIGN | KIT 30982 | s1115.f |
| 8841250 | 2026-07-11 01:23:58 | OST-118 | 209 | 209-007 | DRUG\_RETURN | RET-5111 | s209.a |
| 8841251 | 2026-07-11 01:27:14 | VRN-204 | 1109 | 1109-006 | VISIT | V7 | s1109.g |
| 8841252 | 2026-07-11 01:31:54 | HAL-031 | 31-08 | 31-08-002 | VISIT | V8 | s3108.p |
| 8841253 | 2026-07-11 01:34:28 | VRN-204 | 1112 | 1112-001 | DRUG\_RETURN | RET-5552 | s1112.c |
| 8841254 | 2026-07-11 01:34:48 | VRN-204 | 1101 | 1101-006 | VISIT | V5 | s1101.p |
| 8841255 | 2026-07-11 01:36:45 | OST-118 | 204 | 204-007 | VISIT | V7 | s204.p |
| 8841256 | 2026-07-11 01:40:20 | HAL-031 | 31-08 | 31-08-004 | VISIT | V5 | s3108.p |
| 8841257 | 2026-07-11 01:40:36 | VRN-204 | 1115 | 1115-009 | RANDOMIZE | RND-0048172 | s1115.j |
| 8841258 | 2026-07-11 01:40:39 | VRN-204 | 1115 | 1115-009 | KIT\_ASSIGN | KIT 34179 | s1115.j |
| 8841259 | 2026-07-11 01:40:51 | OST-118 | 204 | 204-007 | VISIT | V6 | s204.p |
| 8841260 | 2026-07-11 01:41:36 | OST-118 | 201 | 201-006 | VISIT | V5 | s201.t |
| 8841261 | 2026-07-11 01:43:04 | VRN-204 | 1101 |   | KIT\_RECEIPT | SHP-20462 | s1101.p |
| 8841262 | 2026-07-11 01:45:17 | VRN-204 | 1101 |   | KIT\_RECEIPT | SHP-20669 | s1101.p |
| 8841263 | 2026-07-11 01:46:24 | HAL-031 | 31-08 | 31-08-003 | VISIT | V7 | s3108.p |
| 8841264 | 2026-07-11 01:51:46 | HAL-031 | 31-02 | 31-02-004 | VISIT | V3 | s3102.d |
| 8841265 | 2026-07-11 01:51:55 | HAL-031 | 31-05 | 31-05-006 | DRUG\_RETURN | RET-5681 | s3105.g |

… (288 more rows in the original file)

**Sheet: About**

- IRT transaction export, 11 July 2026
- Pulled by P. Jackson, 13 July 2026, read-only query against each instance (irt.txn\_audit)
- RDU1\_PROD: 00:00 to 20:00 UTC on 11 July, production instance
- CLT2\_RECOVERED: same window, recovered instance, taken just before the standby was rebuilt
- event\_ts\_utc is the audit-trail timestamp written by the application server handling the transaction
- Treatment allocation is not held in this table

## rdu1\_hosts\_2026-07-11.log

[Open the file](inputs/rdu1_hosts_2026-07-11.log) · log, 144 KB

```
# log collector rdu1-mon01, lb/fw/vault/db-archiver/mail, 10:00-20:00 UTC, arrival order. Timestamps as written by each host (UTC).
2026-07-11T09:51:42.891Z rdu1-db01 archiver[2410]: archived "0000000100000A420000001C" (archive_timeout=600)
2026-07-11T10:00:12.161Z rdu1-lb01 haproxy[2211]: Health check for server irt_app/rdu1-app01 succeeded, code: 200, status: 3/3 UP
2026-07-11T10:01:42.752Z rdu1-db01 archiver[2410]: archived "0000000100000A420000001D" (archive_timeout=600)
2026-07-11T10:02:12.009Z rdu1-lb01 haproxy[2211]: Health check for server irt_app/rdu1-app01 succeeded, code: 200, status: 3/3 UP
2026-07-11T10:04:12.654Z rdu1-lb01 haproxy[2211]: Health check for server irt_app/rdu1-app01 succeeded, code: 200, status: 3/3 UP
2026-07-11T10:04:51.627Z rdu1-lb01 haproxy[2211]: 198.51.100.167:57758 irt_https irt_app/rdu1-app01 200 "GET /ost-118/inventory HTTP/1.1" rid=c30c-333b user=s201.d
2026-07-11T10:05:31.681Z rdu1-lb01 haproxy[2211]: 198.51.100.167:49611 irt_https irt_app/rdu1-app01 200 "POST /ost-118/returns HTTP/1.1" rid=3bd5-644e user=s201.d
2026-07-11T10:06:12.917Z rdu1-lb01 haproxy[2211]: Health check for server irt_app/rdu1-app01 succeeded, code: 200, status: 3/3 UP
2026-07-11T10:06:41.621Z rdu1-lb01 haproxy[2211]: 198.51.100.63:54917 irt_https irt_app/rdu1-app01 200 "GET /hal-031/inventory HTTP/1.1" rid=8a02-4535 user=s3111.c
2026-07-11T10:06:45.230Z rdu1-lb01 haproxy[2211]: 198.51.100.63:51939 irt_https irt_app/rdu1-app01 200 "GET /hal-031/schedule HTTP/1.1" rid=58df-cd1c user=s3102.p
2026-07-11T10:06:45.630Z rdu1-lb01 haproxy[2211]: 198.51.100.63:50046 irt_https irt_app/rdu1-app01 200 "GET /hal-031/schedule HTTP/1.1" rid=ee97-8905 user=s3102.p
2026-07-11T10:07:02.875Z rdu1-lb01 haproxy[2211]: 198.51.100.63:50873 irt_https irt_app/rdu1-app01 200 "POST /hal-031/shipments/receipt HTTP/1.1" rid=908b-526d user=s3102.p
2026-07-11T10:07:19.714Z rdu1-lb01 haproxy[2211]: 198.51.100.63:50090 irt_https irt_app/rdu1-app01 200 "POST /hal-031/visits HTTP/1.1" rid=317c-9dd4 user=s3111.c
2026-07-11T10:08:01.031Z rdu1-lb01 haproxy[2211]: 198.51.100.175:59046 irt_https irt_app/rdu1-app01 200 "GET /ost-118/subjects HTTP/1.1" rid=3202-cc9c user=s209.m
2026-07-11T10:08:12.163Z rdu1-lb01 haproxy[2211]: Health check for server irt_app/rdu1-app01 succeeded, code: 200, status: 3/3 UP
2026-07-11T10:08:41.569Z rdu1-lb01 haproxy[2211]: 198.51.100.23:49764 irt_https irt_app/rdu1-app01 200 "GET /vrn-204/schedule HTTP/1.1" rid=4a3d-af8e user=s1109.g
2026-07-11T10:08:50.251Z rdu1-lb01 haproxy[2211]: 198.51.100.175:54214 irt_https irt_app/rdu1-app01 200 "POST /ost-118/returns HTTP/1.1" rid=701f-fdd4 user=s209.m
2026-07-11T10:09:00.615Z rdu1-lb01 haproxy[2211]: 203.0.113.170:52461 irt_https irt_app/rdu1-app01 200 "GET /ost-118/inventory HTTP/1.1" rid=1a99-08fe user=s213.t
2026-07-11T10:09:15.221Z rdu1-lb01 haproxy[2211]: 203.0.113.170:53438 irt_https irt_app/rdu1-app01 200 "GET /ost-118/inventory HTTP/1.1" rid=237d-98ac user=s213.t
2026-07-11T10:09:21.141Z rdu1-lb01 haproxy[2211]: 198.51.100.23:56701 irt_https irt_app/rdu1-app01 200 "POST /vrn-204/visits HTTP/1.1" rid=3763-2d18 user=s1109.g
2026-07-11T10:09:35.567Z rdu1-lb01 haproxy[2211]: 203.0.113.170:58033 irt_https irt_app/rdu1-app01 200 "POST /ost-118/visits HTTP/1.1" rid=c774-9e97 user=s213.t
2026-07-11T10:10:12.718Z rdu1-lb01 haproxy[2211]: Health check for server irt_app/rdu1-app01 succeeded, code: 200, status: 3/3 UP
2026-07-11T10:11:42.672Z rdu1-db01 archiver[2410]: archived "0000000100000A420000001E" (archive_timeout=600)
2026-07-11T10:12:12.648Z rdu1-lb01 haproxy[2211]: Health check for server irt_app/rdu1-app01 succeeded, code: 200, status: 3/3 UP
2026-07-11T10:14:12.106Z rdu1-lb01 haproxy[2211]: Health check for server irt_app/rdu1-app01 succeeded, code: 200, status: 3/3 UP
2026-07-11T10:16:12.145Z rdu1-lb01 haproxy[2211]: Health check for server irt_app/rdu1-app01 succeeded, code: 200, status: 3/3 UP
2026-07-11T10:17:08.681Z rdu1-lb01 haproxy[2211]: 203.0.113.66:53608 irt_https irt_app/rdu1-app01 200 "GET /hal-031/schedule HTTP/1.1" rid=c51f-083d user=s3105.g
2026-07-11T10:17:46.887Z rdu1-lb01 haproxy[2211]: 203.0.113.66:52383 irt_https irt_app/rdu1-app01 200 "POST /hal-031/visits HTTP/1.1" rid=9539-bb3c user=s3105.g
2026-07-11T10:18:12.988Z rdu1-lb01 haproxy[2211]: Health check for server irt_app/rdu1-app01 succeeded, code: 200, status: 3/3 UP
2026-07-11T10:19:00.356Z rdu1-lb01 haproxy[2211]: 203.0.113.66:59144 irt_https irt_app/rdu1-app01 200 "POST /hal-031/returns HTTP/1.1" rid=590d-214d user=s3105.g
2026-07-11T10:20:12.759Z rdu1-lb01 haproxy[2211]: Health check for server irt_app/rdu1-app01 succeeded, code: 200, status: 3/3 UP
2026-07-11T10:20:35.243Z rdu1-vlt01 vault-audit: {"type": "request", "auth": "svc-mail", "remote": "10.10.20.51", "op": "read", "path": "secret/report/ro", "status": 200}
2026-07-11T10:21:42.390Z rdu1-db01 archiver[2410]: archived "0000000100000A420000001F" (archive_timeout=600)
2026-07-11T10:22:12.123Z rdu1-lb01 haproxy[2211]: Health check for server irt_app/rdu1-app01 succeeded, code: 200, status: 3/3 UP
2026-07-11T10:23:06.849Z rdu1-lb01 haproxy[2211]: 198.51.100.69:51994 irt_https irt_app/rdu1-app01 200 "GET /hal-031/schedule HTTP/1.1" rid=23be-c4d4 user=s3108.a
2026-07-11T10:23:26.167Z rdu1-lb01 haproxy[2211]: 198.51.100.69:57527 irt_https irt_app/rdu1-app01 200 "GET /hal-031/inventory HTTP/1.1" rid=f843-0421 user=s3108.a
2026-07-11T10:23:43.685Z rdu1-lb01 haproxy[2211]: 198.51.100.69:53043 irt_https irt_app/rdu1-app01 200 "POST /hal-031/visits HTTP/1.1" rid=7713-ecd5 user=s3108.a
2026-07-11T10:24:12.414Z rdu1-lb01 haproxy[2211]: Health check for server irt_app/rdu1-app01 succeeded, code: 200, status: 3/3 UP
2026-07-11T10:26:12.482Z rdu1-lb01 haproxy[2211]: Health check for server irt_app/rdu1-app01 succeeded, code: 200, status: 3/3 UP
2026-07-11T10:27:27.477Z rdu1-lb01 haproxy[2211]: 198.51.100.215:49715 irt_https irt_app/rdu1-app01 200 "GET /vrn-204/inventory HTTP/1.1" rid=3045-824d user=s1101.p
2026-07-11T10:27:38.363Z rdu1-lb01 haproxy[2211]: 198.51.100.215:50835 irt_https irt_app/rdu1-app01 200 "GET /vrn-204/schedule HTTP/1.1" rid=a30f-53e9 user=s1101.p
2026-07-11T10:27:46.171Z rdu1-lb01 haproxy[2211]: 198.51.100.215:50964 irt_https irt_app/rdu1-app01 200 "GET /vrn-204/schedule HTTP/1.1" rid=24c8-a8a0 user=s1101.p
2026-07-11T10:27:51.262Z rdu1-lb01 haproxy[2211]: 198.51.100.215:54935 irt_https irt_app/rdu1-app01 200 "GET /vrn-204/subjects HTTP/1.1" rid=5738-5360 user=s1101.p
2026-07-11T10:27:52.572Z rdu1-lb01 haproxy[2211]: 198.51.100.217:59635 irt_https irt_app/rdu1-app01 200 "POST /vrn-204/visits HTTP/1.1" rid=4f72-fefb user=s1103.j
2026-07-11T10:28:01.736Z rdu1-lb01 haproxy[2211]: 198.51.100.215:50898 irt_https irt_app/rdu1-app01 200 "POST /vrn-204/randomize HTTP/1.1" rid=0407-e739 user=s1101.p
2026-07-11T10:28:05.182Z rdu1-mail01 postfix[1811]: 1C4AB: to=<s1101.p@site-mail.example>, relay=smtp.mailprovider.example, status=sent subj="Randomization confirmation RND-0048192"
2026-07-11T10:28:07.050Z rdu1-lb01 haproxy[2211]: 198.51.100.215:49468 irt_https irt_app/rdu1-app01 200 "POST /vrn-204/kits/assign HTTP/1.1" rid=6b47-e097 user=s1101.p
2026-07-11T10:28:12.075Z rdu1-lb01 haproxy[2211]: Health check for server irt_app/rdu1-app01 succeeded, code: 200, status: 3/3 UP
2026-07-11T10:30:12.855Z rdu1-lb01 haproxy[2211]: Health check for server irt_app/rdu1-app01 succeeded, code: 200, status: 3/3 UP
2026-07-11T10:30:49.024Z rdu1-lb01 haproxy[2211]: 198.51.100.21:50158 irt_https irt_app/rdu1-app01 200 "GET /vrn-204/subjects HTTP/1.1" rid=408a-0360 user=s1107.t
2026-07-11T10:30:54.658Z rdu1-lb01 haproxy[2211]: 198.51.100.63:53264 irt_https irt_app/rdu1-app01 200 "GET /hal-031/home HTTP/1.1" rid=3649-d6e8 user=s3111.l
2026-07-11T10:31:04.242Z rdu1-lb01 haproxy[2211]: 198.51.100.63:57806 irt_https irt_app/rdu1-app01 200 "GET /hal-031/inventory HTTP/1.1" rid=9906-e5bd user=s3111.l
2026-07-11T10:31:21.050Z rdu1-lb01 haproxy[2211]: 198.51.100.63:53942 irt_https irt_app/rdu1-app01 200 "POST /hal-031/visits HTTP/1.1" rid=375a-1413 user=s3111.l
2026-07-11T10:31:35.103Z rdu1-lb01 haproxy[2211]: 198.51.100.21:59218 irt_https irt_app/rdu1-app01 200 "POST /vrn-204/shipments/receipt HTTP/1.1" rid=6814-998d user=s1107.t
2026-07-11T10:31:42.242Z rdu1-db01 archiver[2410]: archived "0000000100000A4200000020" (archive_timeout=600)
2026-07-11T10:31:49.045Z rdu1-lb01 haproxy[2211]: 198.51.100.167:50120 irt_https irt_app/rdu1-app01 200 "GET /ost-118/home HTTP/1.1" rid=4003-453f user=s201.d
2026-07-11T10:32:12.323Z rdu1-lb01 haproxy[2211]: Health check for server irt_app/rdu1-app01 succeeded, code: 200, status: 3/3 UP
2026-07-11T10:32:14.775Z rdu1-lb01 haproxy[2211]: 198.51.100.167:56755 irt_https irt_app/rdu1-app01 200 "POST /ost-118/shipments/receipt HTTP/1.1" rid=9f00-3d88 user=s201.d
2026-07-11T10:32:50.290Z rdu1-lb01 haproxy[2211]: 198.51.100.63:56584 irt_https irt_app/rdu1-app01 200 "GET /hal-031/inventory HTTP/1.1" rid=5ee1-339e user=s3102.d
2026-07-11T10:32:51.630Z rdu1-lb01 haproxy[2211]: 198.51.100.63:56018 irt_https irt_app/rdu1-app01 200 "GET /hal-031/schedule HTTP/1.1" rid=d64f-a969 user=s3102.d
2026-07-11T10:33:04.587Z rdu1-lb01 haproxy[2211]: 198.51.100.63:59817 irt_https irt_app/rdu1-app01 200 "GET /hal-031/inventory HTTP/1.1" rid=b429-5e23 user=s3102.d
2026-07-11T10:33:21.103Z rdu1-lb01 haproxy[2211]: 198.51.100.63:53255 irt_https irt_app/rdu1-app01 200 "POST /hal-031/randomize HTTP/1.1" rid=fde5-ddbd user=s3102.d
2026-07-11T10:33:25.879Z rdu1-mail01 postfix[1811]: FF20D: to=<s3102.d@site-mail.example>, relay=smtp.mailprovider.example, status=sent subj="Randomization confirmation RND-0048193"
2026-07-11T10:33:27.802Z rdu1-lb01 haproxy[2211]: 198.51.100.63:56661 irt_https irt_app/rdu1-app01 200 "POST /hal-031/kits/assign HTTP/1.1" rid=e4ca-ebe8 user=s3102.d
2026-07-11T10:34:12.060Z rdu1-lb01 haproxy[2211]: Health check for server irt_app/rdu1-app01 succeeded, code: 200, status: 3/3 UP
2026-07-11T10:35:37.384Z rdu1-lb01 haproxy[2211]: 198.51.100.23:49752 irt_https irt_app/rdu1-app01 200 "GET /vrn-204/inventory HTTP/1.1" rid=a6dd-4a6a user=s1109.t
2026-07-11T10:35:38.675Z rdu1-lb01 haproxy[2211]: 198.51.100.69:55511 irt_https irt_app/rdu1-app01 200 "GET /hal-031/inventory HTTP/1.1" rid=4bd7-22f1 user=s3108.a
2026-07-11T10:35:54.216Z rdu1-lb01 haproxy[2211]: 198.51.100.23:54800 irt_https irt_app/rdu1-app01 200 "POST /vrn-204/visits HTTP/1.1" rid=f961-c2d5 user=s1109.t
2026-07-11T10:36:12.754Z rdu1-lb01 haproxy[2211]: Health check for server irt_app/rdu1-app01 succeeded, code: 200, status: 3/3 UP
2026-07-11T10:36:22.110Z rdu1-lb01 haproxy[2211]: 198.51.100.69:58224 irt_https irt_app/rdu1-app01 200 "POST /hal-031/subjects HTTP/1.1" rid=cad9-dc6c user=s3108.a
2026-07-11T10:37:11.062Z rdu1-vlt01 vault-audit: {"type": "request", "auth": "svc-report", "remote": "10.10.20.51", "op": "read", "path": "secret/report/ro", "status": 200}
2026-07-11T10:37:17.679Z rdu1-vlt01 vault-audit: {"type": "request", "auth": "svc-report", "remote": "10.10.20.41", "op": "read", "path": "secret/mail/relay", "status": 200}
2026-07-11T10:38:12.856Z rdu1-lb01 haproxy[2211]: Health check for server irt_app/rdu1-app01 succeeded, code: 200, status: 3/3 UP
2026-07-11T10:38:20.267Z rdu1-vlt01 vault-audit: {"type": "request", "auth": "svc-mail", "remote": "10.10.20.51", "op": "read", "path": "secret/mail/relay", "status": 200}
2026-07-11T10:38:44.798Z rdu1-vlt01 vault-audit: {"type": "request", "auth": "svc-backup", "remote": "10.10.20.41", "op": "read", "path": "secret/mail/relay", "status": 200}
2026-07-11T10:39:06.921Z rdu1-lb01 haproxy[2211]: 203.0.113.66:56513 irt_https irt_app/rdu1-app01 200 "GET /hal-031/schedule HTTP/1.1" rid=64c1-4473 user=s3105.g
2026-07-11T10:39:11.393Z rdu1-lb01 haproxy[2211]: 198.51.100.167:50309 irt_https irt_app/rdu1-app01 200 "POST /ost-118/returns HTTP/1.1" rid=3433-d7ac user=s201.t

… (the rest is in the original file)
```

## standby\_lag\_monitor\_2026-07-04\_to\_07-11.csv

[Open the file](inputs/standby_lag_monitor_2026-07-04_to_07-11.csv) · CSV table, 140 KB

| sample\_utc | host | status | replay\_lag\_seconds | last\_restored\_segment |
|---|---|---|---|---|
| 2026-07-04T00:05:00Z | clt2-db01 | ok | 242 | 0000000100000A3D000000F1 |
| 2026-07-04T00:10:00Z | clt2-db01 | ok | 542 | 0000000100000A3D000000F1 |
| 2026-07-04T00:15:00Z | clt2-db01 | ok | 352 | 0000000100000A3D000000F2 |
| 2026-07-04T00:20:00Z | clt2-db01 | ok | 652 | 0000000100000A3D000000F2 |
| 2026-07-04T00:25:00Z | clt2-db01 | ok | 276 | 0000000100000A3D000000F3 |
| 2026-07-04T00:30:00Z | clt2-db01 | ok | 576 | 0000000100000A3D000000F3 |
| 2026-07-04T00:35:00Z | clt2-db01 | ok | 222 | 0000000100000A3D000000F4 |
| 2026-07-04T00:40:00Z | clt2-db01 | ok | 522 | 0000000100000A3D000000F4 |
| 2026-07-04T00:45:00Z | clt2-db01 | ok | 299 | 0000000100000A3D000000F5 |
| 2026-07-04T00:50:00Z | clt2-db01 | ok | 599 | 0000000100000A3D000000F5 |
| 2026-07-04T00:55:00Z | clt2-db01 | ok | 545 | 0000000100000A3D000000F6 |
| 2026-07-04T01:00:00Z | clt2-db01 | ok | 845 | 0000000100000A3D000000F6 |
| 2026-07-04T01:05:00Z | clt2-db01 | ok | 220 | 0000000100000A3D000000F7 |
| 2026-07-04T01:10:00Z | clt2-db01 | ok | 520 | 0000000100000A3D000000F7 |
| 2026-07-04T01:15:00Z | clt2-db01 | ok | 602 | 0000000100000A3D000000F8 |
| 2026-07-04T01:20:00Z | clt2-db01 | warn | 902 | 0000000100000A3D000000F8 |
| 2026-07-04T01:25:00Z | clt2-db01 | ok | 358 | 0000000100000A3D000000F9 |
| 2026-07-04T01:30:00Z | clt2-db01 | ok | 658 | 0000000100000A3D000000F9 |
| 2026-07-04T01:35:00Z | clt2-db01 | ok | 444 | 0000000100000A3D000000FA |
| 2026-07-04T01:40:00Z | clt2-db01 | ok | 744 | 0000000100000A3D000000FA |
| 2026-07-04T01:45:00Z | clt2-db01 | ok | 265 | 0000000100000A3D000000FB |
| 2026-07-04T01:50:00Z | clt2-db01 | ok | 565 | 0000000100000A3D000000FB |
| 2026-07-04T01:55:00Z | clt2-db01 | ok | 589 | 0000000100000A3D000000FC |
| 2026-07-04T02:00:00Z | clt2-db01 | ok | 889 | 0000000100000A3D000000FC |
| 2026-07-04T02:05:00Z | clt2-db01 | ok | 309 | 0000000100000A3D000000FD |
| 2026-07-04T02:10:00Z | clt2-db01 | ok | 609 | 0000000100000A3D000000FD |
| 2026-07-04T02:15:00Z | clt2-db01 | ok | 330 | 0000000100000A3D000000FE |
| 2026-07-04T02:20:00Z | clt2-db01 | ok | 630 | 0000000100000A3D000000FE |
| 2026-07-04T02:25:00Z | clt2-db01 | ok | 232 | 0000000100000A3D000000FF |
| 2026-07-04T02:30:00Z | clt2-db01 | ok | 532 | 0000000100000A3D000000FF |
| 2026-07-04T02:35:00Z | clt2-db01 | ok | 214 | 0000000100000A3E00000000 |
| 2026-07-04T02:40:00Z | clt2-db01 | ok | 514 | 0000000100000A3E00000000 |
| 2026-07-04T02:45:00Z | clt2-db01 | ok | 326 | 0000000100000A3E00000001 |
| 2026-07-04T02:50:00Z | clt2-db01 | ok | 626 | 0000000100000A3E00000001 |
| 2026-07-04T02:55:00Z | clt2-db01 | ok | 506 | 0000000100000A3E00000002 |
| 2026-07-04T03:00:00Z | clt2-db01 | ok | 806 | 0000000100000A3E00000002 |
| 2026-07-04T03:05:00Z | clt2-db01 | ok | 205 | 0000000100000A3E00000003 |
| 2026-07-04T03:10:00Z | clt2-db01 | ok | 505 | 0000000100000A3E00000003 |
| 2026-07-04T03:15:00Z | clt2-db01 | ok | 228 | 0000000100000A3E00000004 |
| 2026-07-04T03:20:00Z | clt2-db01 | ok | 528 | 0000000100000A3E00000004 |
| 2026-07-04T03:25:00Z | clt2-db01 | ok | 225 | 0000000100000A3E00000005 |
| 2026-07-04T03:30:00Z | clt2-db01 | ok | 525 | 0000000100000A3E00000005 |
| 2026-07-04T03:35:00Z | clt2-db01 | ok | 427 | 0000000100000A3E00000006 |
| 2026-07-04T03:40:00Z | clt2-db01 | ok | 727 | 0000000100000A3E00000006 |
| 2026-07-04T03:45:00Z | clt2-db01 | ok | 277 | 0000000100000A3E00000007 |
| 2026-07-04T03:50:00Z | clt2-db01 | ok | 577 | 0000000100000A3E00000007 |
| 2026-07-04T03:55:00Z | clt2-db01 | ok | 726 | 0000000100000A3E00000008 |
| 2026-07-04T04:00:00Z | clt2-db01 | warn | 1026 | 0000000100000A3E00000008 |
| 2026-07-04T04:05:00Z | clt2-db01 | ok | 315 | 0000000100000A3E00000009 |
| 2026-07-04T04:10:00Z | clt2-db01 | ok | 615 | 0000000100000A3E00000009 |
| 2026-07-04T04:15:00Z | clt2-db01 | ok | 373 | 0000000100000A3E0000000A |
| 2026-07-04T04:20:00Z | clt2-db01 | ok | 673 | 0000000100000A3E0000000A |
| 2026-07-04T04:25:00Z | clt2-db01 | ok | 279 | 0000000100000A3E0000000B |
| 2026-07-04T04:30:00Z | clt2-db01 | ok | 579 | 0000000100000A3E0000000B |
| 2026-07-04T04:35:00Z | clt2-db01 | ok | 331 | 0000000100000A3E0000000C |
| 2026-07-04T04:40:00Z | clt2-db01 | ok | 631 | 0000000100000A3E0000000C |
| 2026-07-04T04:45:00Z | clt2-db01 | ok | 221 | 0000000100000A3E0000000D |
| 2026-07-04T04:50:00Z | clt2-db01 | ok | 521 | 0000000100000A3E0000000D |
| 2026-07-04T04:55:00Z | clt2-db01 | ok | 249 | 0000000100000A3E0000000E |

… (2,197 more rows in the original file)
