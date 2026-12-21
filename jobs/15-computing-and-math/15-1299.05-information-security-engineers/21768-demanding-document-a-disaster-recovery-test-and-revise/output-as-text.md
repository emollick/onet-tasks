# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DRP-001\_Disaster\_Recovery\_Plan\_v4.0\_DRAFT.docx

[Open the file](output/DRP-001_Disaster_Recovery_Plan_v4.0_DRAFT.docx) · Word document, 186 KB

**Disaster Recovery Plan**

Interactive response technology (IRT) service and supporting systems

[TABLE]

| **Before approval:** Appendix E lists what has to be settled or fixed first. This plan only works once those are done. Delete Appendix E and this box on approval. |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|

#### If you have just been called

> 1\. **Write down the time.** The 4 hour limit runs from the moment the service was lost, not from when you declare.
>
> 2\. **Call Leticia Mason, 919-555-0138.** She opens the emergency unblinding line now. Do not wait for a declaration (step 6.2).
>
> 3\. **Call Steven Lucas, 919-555-0121, then Piotr Jackson, 984-555-0133.** Steven starts getting into CLT2. Piotr gets his vault key share and signs in.
>
> 4\. **Open the bridge, 919-555-0175,** and hand the rest of the calling to Alexander Hanson, 919-555-0145.
>
> 5\. **Call Morrisville, 919-555-0180,** customer code FLT-3307. Then go to step 6.3 and decide.

**Four rules, for everyone, all the way through**

- **Nothing from RDU1.** Do not use the RDU1 VPN, vault or any RDU1 server, even if you can reach it. If you need something from there to go on, stop and tell the Incident Commander.

- **No passwords and no treatment allocations in chat, e-mail or on the bridge.** Whoever needs a password reads it from the vault.

- **An unblinding call comes first.** If the line rings, Leticia takes it and the recovery waits.

- **If two people see different things, stop.** One of them may be on the wrong site.

##### The recovery at a glance

Times are hours and minutes since the loss of service. If each step takes the time allowed, which is what it last took wherever we have a measurement, the service is back at about **3:39, with 21 minutes to spare**. The whole sequence has not yet been run end to end. Write the real finish times in the last column.

**Steps 6.7 and 6.8 must run at the same time.** One after the other, as in version 3.2, they push release past 4 hours. Step 6.17 follows release.

[TABLE]

(picture)

#### 1. Purpose

This plan sets out how Falls Lake Trial Systems (FLTS) restores its IRT service at the recovery site in Charlotte when the primary site in Morrisville is lost. It is written for the people who will carry out the recovery.

FLTS runs randomization, kit assignment and emergency unblinding for clinical trials. Clinical sites use the service around the clock. An investigator who needs to know what a patient has been given, because the patient is in danger, must be able to find out at any hour.

#### 2. Scope

In scope: loss of the primary site (RDU1), or loss of the IRT service at that site, for any reason that cannot be put right there within the recovery objectives in section 5.

Out of scope: loss of the office on Six Forks Road (see BCP-002, working from home), security incidents that do not call for a move to CLT2 (see IRP-004), and the validation environment.

##### 2.1 Sites

| **Code** | **Location**                         | **Use**                                                                                          |
|----------|--------------------------------------|--------------------------------------------------------------------------------------------------|
| RDU1     | Colocation facility, Morrisville, NC | Primary. All production systems                                                                  |
| CLT2     | Colocation facility, Charlotte, NC   | Recovery. Standby database, cold application servers, its own edge firewall, jump host and vault |
| Office   | Six Forks Road, Raleigh, NC          | No production systems. Nothing needed for a recovery may be kept only here                       |

#### 3. Roles

| **Role**            | **Holder**                    | **Alternate**                    | **Duties**                                                                                             |
|---------------------|-------------------------------|----------------------------------|--------------------------------------------------------------------------------------------------------|
| Incident Commander  | Patrick Black                 | Jennifer Hernandez               | Assesses, declares, releases the service to users, stands down                                         |
| Infrastructure lead | Steven Lucas                  | **To be named**                  | CLT2 access, edge, directory, clocks, public DNS, monitoring. Vault share 1                            |
| Database lead       | Piotr Jackson                 | **To be named**                  | Vault, database, integrity check. Vault share 2. Key service custodian. Reviews step 6.14              |
| Key service lead    | Leticia Mason                 | **To be named**                  | Emergency unblinding line, vault, key service, lost transactions. Vault share 3. Key service custodian |
| Application lead    | Jesse Daniels                 | Steven Lucas                     | IRT application start and verification                                                                 |
| Communications      | Alexander Hanson              | Samantha Welch (to be confirmed) | Call tree, sites, clients, CLT2 remote hands                                                           |
| Quality Assurance   | Jennifer Hernandez            | None named                       | Observes, reviews records                                                                              |
| Plan owner          | Information Security Engineer | None named                       | Keeps the plan, coordinates tests                                                                      |

Piotr Jackson and Leticia Mason hold unblinded roles. Everyone else in the table is blinded to treatment allocation in all studies. **The key service needs two custodians, and only these two can do it.** If either cannot be reached, the IRT cannot be restored until a third is trained. An alternate for either must hold an unblinded role.

If Jennifer Hernandez takes over as Incident Commander, someone else must do the Quality Assurance review.

#### 4. Definitions

| **Term**                       | **Meaning in this plan**                                                                                                                                                 |
|--------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Loss of service (T0)           | The moment the service stops being available at the primary site, whether or not anyone has noticed. All times in section 6 count from here.                             |
| Core functions                 | Randomization, kit assignment and emergency code break.                                                                                                                  |
| Recovery time                  | Elapsed time from T0 until each of the core functions has been completed successfully on recovery-site systems and the Incident Commander has then released the service. |
| Recovery time objective (RTO)  | The longest acceptable recovery time.                                                                                                                                    |
| Data loss at recovery          | Elapsed time between the last transaction present in the recovered database and T0.                                                                                      |
| Recovery point objective (RPO) | The longest acceptable data loss at recovery.                                                                                                                            |
| Declaration                    | The Incident Commander's decision to activate this plan. Steps 6.1 to 6.5 may start before it. Nothing at CLT2 is changed before it.                                     |

#### 5. Recovery objectives

| **Tier** | **System**                                                                          | **RTO**    | **RPO** | **Was in 3.2** |
|----------|-------------------------------------------------------------------------------------|------------|---------|----------------|
| 0        | Edge firewall, VPN, internal DNS at CLT2                                            | 1 h 15 min | n/a     | 2 h            |
| 0        | Directory and single sign-on                                                        | 1 h 45 min | 24 h    | 2 h            |
| 0        | Secrets vault                                                                       | 1 h 50 min | 24 h    | 2.5 h          |
| 1        | IRT: randomization, kit assignment, code break (database, key service, application) | 4 h        | 5 min   | 4 h, 15 min    |
| 1        | Manual emergency unblinding line                                                    | 30 min     | n/a     | 60 min         |
| 2        | Mail relay (needed at release)                                                      | 4 h        | n/a     | 8 h            |
| 2        | Depot SFTP exchange                                                                 | 8 h        | 1 h     | Same           |
| 2        | Monitoring and log collection                                                       | 12 h       | n/a     | Same           |
| 3        | Reporting server                                                                    | 24 h       | 24 h    | Same           |
| 3        | File share                                                                          | 72 h       | 24 h    | Same           |

The 5 minute and 30 minute figures are the strictest we have agreed with a client. Where a client contract asks for less time than this table, the contract governs. The Tier 0 times are shorter than in 3.2 because the IRT cannot be back in 4 hours if the vault takes 2.5.

The IRT database at CLT2 is kept current by log shipping. The primary closes a log segment at least every 2 minutes, copies it to RDU1 backup storage, and CLT2 fetches and replays it. A marker transaction is written every minute so that quiet periods do not look like loss. An alarm is raised when the standby is more than 4 minutes behind. (Version 3.2 closed a segment every 10 minutes, which cannot give 5. See Appendix E.)

#### 6. Recovery procedure

Follow the steps at the times shown on the "at a glance" page. Where two steps can run together, the step says so. Commands marked † are not in version 3.2 and have not been tried at CLT2. Write down start and finish as you go.

All CLT2 work is done from the jump host clt2-jmp01, over the CLT2 VPN. **Before you read or change anything, check that the host name on your screen starts with clt2-.**

##### 6.1 First alert

**Who:** Incident Commander **Allow:** 5 min (by 0:10)

**Start when:** the alert reaches you

> 1\. Write down the time service was lost, or your best estimate.
>
> 2\. Call the Key service lead: "Open the unblinding line now."
>
> 3\. Call the Infrastructure lead and the Database lead: "Get your key share and get into CLT2. Change nothing yet."
>
> 4\. Open the conference bridge.

**Stop if** the Key service lead does not answer within 5 minutes. Call Piotr Jackson, the only other person in an unblinded role, to open the line and answer it.

**Done when** all three leads have answered, or the Incident Commander has gone on to an alternate.

##### 6.2 Open the manual emergency unblinding line

**Who:** Key service lead **Allow:** 23 min (by 0:29)

**Start when:** called. Do not wait for the declaration

> 1\. Sign in to the telephony console from any browser. It depends on neither site.
>
> 2\. Forward 888-555-0199 to the on-call unblinded specialist.
>
> 3\. Ring 888-555-0199 from another phone. Answer it and read the opening script aloud.
>
> 4\. Tell the bridge "Unblinding line open" and the time.

**Stop if** the console will not let you in: call the telephony provider, 800-555-0163, and ask them to forward the number.

**Done when** a test call has been answered. Limit: 0:30. Then take calls under section 7.

##### 6.3 Assess and declare

**Who:** Incident Commander **Allow:** 24 min (by 0:30)

**Start when:** the first calls are made

> 1\. Call the RDU1 operations desk, 919-555-0180, code FLT-3307. Ask for the cause and when service will be back.
>
> 2\. If service at RDU1 is unlikely to return within two hours, or there is no estimate, declare.
>
> 3\. If you cannot reach RDU1 by 0:25, declare.
>
> 4\. Announce it on the bridge and write down the time.

**Done when** the declaration has been announced. Decide by 0:30.

##### 6.4 Call tree

**Who:** Communications **Allow:** 18 min (by 0:28)

**Start when:** the bridge is open. Runs beside 6.3 and 6.5

> 1\. Call everyone else in Appendix A with a role in section 3.
>
> 2\. If someone does not answer in 5 minutes, call the alternate and tell the Incident Commander.
>
> 3\. On declaration, call CLT2 remote hands, **704-555-0187**, code FLT-3307: "The site is being activated."
>
> 4\. Send the notices in section 8.

**Done when** every role has been reached, or its alternate.

##### 6.5 Get access to CLT2

**Who:** Infrastructure lead **Allow:** 19 min (by 0:29)

**Start when:** called. Look, but change nothing before the declaration

> 1\. Connect to the CLT2 VPN profile, vpn-clt2.fallslaketrials.com. Close any RDU1 VPN session first.
>
> 2\. Sign in to the jump host with your SSH key. The directory is not running yet, so passwords may be out of date.
>
> ssh slucas@clt2-jmp01
>
> 3\. Help the Database lead and the Key service lead to sign in the same way. They are needed in 6.7.

**Stop if** the key is refused twice: ask CLT2 remote hands to open a console session.

**Done when** a session is open on the jump host for all three.

##### 6.6 Edge firewall and internal DNS

**Who:** Infrastructure lead **Allow:** 30 min (by 1:00)

**Start when:** disaster declared and 6.5 done

> 1\. Load the "DR edge profile" on clt2-fw01 and commit.
>
> 2\. If the commit fails with address-object IRT-VIP-CLT2 not defined, add that object as 10.20.20.80 and commit again.
>
> 3\. Load the dr.fallslaketrials.com internal zone.
>
> 4\. From the jump host, check the name:
>
> nslookup irt.fallslaketrials.com †
>
> 5\. Leave public DNS alone until step 6.16.

**Done when** the name resolves to 10.20.20.80 from the jump host.

##### 6.7 Unseal the vault

**Who:** Database lead and Key service lead **Allow:** 35 min (by 1:35)

**Start when:** 6.6 is done. **Runs beside 6.8**

> 1\. Start the vault on clt2-vlt01. It comes up sealed, from the snapshot taken at midnight Eastern.
>
> 2\. On clt2-vlt01, each holder enters their own share. Two of the three are needed (Appendix C).
>
> vault operator unseal
>
> vault status † (must say Sealed: false)
>
> 3\. The Database lead reads the promotion credentials:
>
> vault kv get secret/db/clt2/promote
>
> 4\. The Key service lead reads the key service secret:
>
> vault kv get secret/rks/clt2/service †

**Stop if** two shares cannot be entered within 15 minutes. Tell the Incident Commander. The Infrastructure lead holds share 1 and can stand in. **Do not read the passwords from RDU1.** Never give your share to anyone else.

**Done when** the vault says Sealed: false and the Database lead has the credentials.

##### 6.8 Directory and single sign-on

**Who:** Infrastructure lead **Allow:** 28 min (by 1:28)

**Start when:** 6.6 is done. **Runs beside 6.7**

> 1\. Start directory services on clt2-dc02. A message that rdu1-dc01 is unreachable is expected.
>
> 2\. Take over the operations master roles. Version 3.2 gave only the connection; the three seize commands match the roles taken in July. Enter it all on one line:
>
> ntdsutil roles connections "connect to server clt2-dc02" quit
>
> "seize PDC" "seize RID master" "seize infrastructure master" quit quit †
>
> 3\. Wait about 10 minutes for it to settle. Sign in to the jump host with a directory account.

**Done when** sign-in with MFA works.

##### 6.9 Set and check the clocks

**Who:** Infrastructure lead **Allow:** 10 min (by 1:38)

**Start when:** 6.8 is done. **Must finish before 6.13**

> 1\. Start the clt2-app01 server (VM profile irt-app). Do not start the application.
>
> 2\. Load the standard services profile on the CLT2 hosts. It points each clock at clt2-dc02 (10.20.20.12).
>
> 3\. Check the clock on clt2-app01, clt2-db01 and clt2-rks01:
>
> chronyc sources † (must show clt2-dc02 selected)
>
> chronyc tracking † (must be under 1 second out)

**Stop if** any clock is out by more than 1 second. In July clt2-app01 was 14 minutes slow, and every audit trail entry it wrote was wrong.

**Done when** all three clocks follow clt2-dc02.

##### 6.10 Promote the standby database

**Who:** Database lead **Allow:** 30 min (by 2:05)

**Start when:** the credentials are in hand (6.7)

> 1\. Promote clt2-db01.
>
> pg_ctl promote -D /pgdata/irt
>
> 2\. Wait for recovery and the checkpoint to finish. About 20 minutes of apparent silence is normal.
>
> 3\. In the database log find "last completed transaction was at log time". Data loss is T0 less that time. Do not use the lag graph.
>
> 4\. Tell the bridge the data loss, and the period to be checked in 6.14.

**Done when** the log says "ready to accept connections" and the data loss is written down.

##### 6.11 Integrity check

**Who:** Database lead **Allow:** 50 min (by 2:55)

**Start when:** 6.10 is done. Runs in the background

> 1\. Start the check, then go straight to 6.12.
>
> pg_amcheck --jobs=4 --heapallindexed irt

**Stop if** it reports any problem. Tell the Incident Commander. Do not release.

**Done when** the check reports 0 problems. It must finish before release.

##### 6.12 Start the randomization key service

**Who:** Key service lead and Database lead **Allow:** 24 min (by 2:29)

**Start when:** 6.10 is done. **Always before the application**

> 1\. Both custodians must be present. Start the service on clt2-rks01:
>
> systemctl start rks
>
> 2\. Each custodian signs in separately.
>
> 3\. Wait for the code lists to load and their digests to verify, about 15 minutes.
>
> 4\. If you check a code list against the sealed copy, report only "matches" or "does not match".

**Stop if** any digest fails.

**Done when** the service reports READY.

##### 6.13 Start the IRT application

**Who:** Application lead **Allow:** 18 min (by 2:47)

**Start when:** 6.8, 6.9 and 6.12 are done

> 1\. Compare the build on clt2-app01 with the production build in the release record, and write both down.
>
> 2\. Start the service.
>
> systemctl start irt-app
>
> 3\. Wait for the health check. It takes about 18 minutes, and 10 without any message is normal.

**Stop if** the log shows KeyServiceClient "refused". The key service is not ready: go back to 6.12.

**Done when** the load balancer shows clt2-app01 as up.

##### 6.14 Find and re-enter lost transactions

**Who:** Key service lead. Database lead reviews **Allow:** 45 min (by 3:14)

**Start when:** 6.12 is done. Re-entry needs 6.13

> 1\. **Nobody randomizes anything, not even in DEMO-001, until this is done.** The recovered database will give out numbers that patients already have.
>
> 2\. Follow SOP-IRT-022. Period: from 5 minutes before the last completed transaction (6.10) to 5 minutes after T0.
>
> 3\. List every confirmation e-mail for the period from the hosted mail provider's log, using a browser. Match each to the recovered database.
>
> 4\. Re-enter what is missing as late entries, with the original number and time.
>
> 5\. The Database lead reviews. File F-IRT-14 in the restricted folder.
>
> 6\. Give Communications the period. Sites are asked later about screening, visits, shipments and returns, which send no e-mail.

**Stop if** a number or kit is already in use. Call the study statistician named by the client.

**Done when** every confirmation in the period has a matching row and the review is signed. Over 25 confirmations takes longer: tell the Incident Commander.

##### 6.15 Verify on CLT2

**Who:** Application lead and Key service lead **Allow:** 15 min (by 3:29)

**Start when:** 6.11, 6.13 and 6.14 are done

> 1\. Work **only** from clt2-jmp01, and confirm again that irt.fallslaketrials.com gives 10.20.20.80.
>
> 2\. In study DEMO-001, log in as a site user.
>
> 3\. Randomize a new subject.
>
> 4\. Assign a kit.
>
> 5\. Confirm that the e-mail appears in the clt2-mail01 sink. An e-mail in your own inbox means you are on the wrong site.
>
> 6\. The Key service lead opens **the same subject** and performs a code break.
>
> 7\. Check that the audit trail times match the clock on the wall.

**Stop if** the Key service lead cannot find the subject. Do not make another one. Find out which site each person is on.

**Done when** all five functions have worked at CLT2 on one subject, with the right times.

##### 6.16 Release and switch public DNS

**Who:** Incident Commander and Infrastructure lead **Allow:** 10 min (by 3:39)

**Start when:** 6.15 is done

> 1\. The Incident Commander asks each lead in turn: integrity check clean? Lost transactions re-entered? All functions verified on CLT2?
>
> 2\. Infrastructure lead: switch the mail relay from the local sink to the hosted provider.
>
> 3\. Incident Commander: release the service and write down the time.
>
> 4\. Infrastructure lead: switch public DNS for irt.fallslaketrials.com to CLT2 (time to live 300 seconds).
>
> 5\. From a phone or a computer off the VPN, check that the site opens.
>
> 6\. Communications: send template C-03.

**Stop if** any answer is no.

**Done when** the service is released and opens from outside.

##### 6.17 Remaining systems

| **System**          | **Who**             | **Limit** | **Notes**                                                                              |
|---------------------|---------------------|-----------|----------------------------------------------------------------------------------------|
| Monitoring          | Infrastructure lead | 12 h      | Confirm every CLT2 host is listed by name. A red light on the vault means it is sealed |
| Depot SFTP exchange | Application lead    | 8 h       | Three depots. Not staffed at weekends: agree an out-of-hours contact                   |
| Reporting server    | Database lead       | 24 h      | About 20 minutes in July. Run the sample report                                        |
| File share          | Infrastructure lead | 72 h      | Restore from cloud backup                                                              |

Complete when: each system is up, or has an owner and a time.

#### 7. Manual emergency unblinding

The manual line lets an investigator obtain a treatment allocation by telephone while the IRT is down. It depends on neither site. It opens at the first alert (step 6.2) and stays open until the service is released.

- Each study has a sealed code list, encrypted, on the specialist's dedicated device, refreshed every Monday. Subjects randomized since the last refresh are looked up through the confirmation e-mail trail (SOP-IRT-022).

- For each call: confirm the caller's identity against the study delegation log, record the subject, reason and time, give the allocation to the caller only, and file form F-IRT-09.

- Treatment allocation is given by voice to the investigator and is not written anywhere else. That includes chat, the bridge, test records and messages to colleagues.

- If an allocation reaches anyone not authorized to have it, our own blinded staff included, tell the Key service lead at once. The client contract sets who must be told and how fast, which can be one business day. Do not copy the notice to anyone blinded.

#### 8. Communications

| **Audience**                     | **When**                                                                      | **By**                                  | **How**                                                                     |
|----------------------------------|-------------------------------------------------------------------------------|-----------------------------------------|-----------------------------------------------------------------------------|
| FLTS staff with a DR role        | At the first alert                                                            | Incident Commander, then Communications | Call tree, Appendix A                                                       |
| Clinical sites                   | As soon as the test call in 6.2 is answered, and within 1 hour of declaration | Communications                          | Hosted mail provider, template C-01. Include 888-555-0199                   |
| Clients                          | Within 2 hours of declaration                                                 | Communications                          | Phone, then template C-02. Do not name other clients                        |
| Clients and sites                | On release                                                                    | Communications                          | Template C-03                                                               |
| Sites with possible lost entries | After release                                                                 | Communications                          | Give the period from 6.14. Ask for screening, visits, shipments and returns |
| Colo facilities                  | On declaration and stand-down                                                 | Communications                          | Phone, Appendix A                                                           |

#### 9. Return to the primary site

- Return is planned, not urgent. It needs Incident Commander and Quality Assurance agreement and a notice to clients at least 24 hours before.

- Rebuild the RDU1 database as a standby of CLT2. Let it catch up.

- Stop the application at CLT2, confirm that the last transaction has been replayed at RDU1, promote RDU1, check the clocks, start the key service, then the application there.

- Repeat the checks in step 6.15 at RDU1, then switch public DNS back.

- Rebuild CLT2 as the standby (pg_basebackup, about 80 minutes: 77 in July 2026). Until this is finished there is no recovery copy.

#### 10. Testing and maintenance

- The plan is tested in full once a year against a written protocol. The test is run on a Saturday. Client contracts may set the notice, the dates to avoid, the report and the deadline for a repeat test: check them before fixing a date.

- In a test, everyone taking part is blocked from RDU1, VPN included. Time is counted from T0. A step passes only on what was done at CLT2.

- Vault unseal drill every six months, and after any change of holder or share. Holders take part from wherever they would be at night.

- Unblinding line drill every three months, timed from the call to the answered test call.

- Cold CLT2 servers are started and patched in the monthly CLT2 window, and their clocks checked.

- A lead and the alternate may not be away at once. Two custodians must always be within reach: until a third is trained, neither can be away without the Incident Commander agreeing to go without a recovery for that time.

- The plan owner updates the plan after each test or activation. Changes need the approvals on the cover page.

- A new version replaces the old one on its effective date. Until then the current version stays in force.

- Staff with a DR role are given the new version and confirm in writing that they have read it.

#### Appendix A. Contacts

| **Contact**                 | **Number**   | **Notes**                                                      |
|-----------------------------|--------------|----------------------------------------------------------------|
| Patrick Black               | 919-555-0110 |                                                                |
| Jennifer Hernandez          | 919-555-0116 |                                                                |
| Steven Lucas                | 919-555-0121 |                                                                |
| Piotr Jackson               | 984-555-0133 |                                                                |
| Leticia Mason               | 919-555-0138 |                                                                |
| Jesse Daniels               | 984-555-0172 | From the July inventory. 3.2 had 984-555-0127. To be confirmed |
| Alexander Hanson            | 919-555-0145 |                                                                |
| Samantha Welch              | 919-555-0127 |                                                                |
| Plan owner                  | 919-555-0150 | From 22 July 2026                                              |
| RDU1 operations desk        | 919-555-0180 | 24 h. Customer code FLT-3307                                   |
| CLT2 remote hands           | 704-555-0187 | 24 h. Customer code FLT-3307. Replaces 0142, which is dead     |
| Telephony provider          | 800-555-0163 | 24 h                                                           |
| Emergency unblinding number | 888-555-0199 | Public, printed on site cards                                  |
| Conference bridge           | 919-555-0175 | PIN in the calendar invite                                     |

#### Appendix B. Systems and start-up needs

See the System Inventory for hosts and addresses. What runs at CLT2, in start order:

| **Order** | **System**                                                    | **State at CLT2**                             | **Needs first**                          |
|-----------|---------------------------------------------------------------|-----------------------------------------------|------------------------------------------|
| 1         | Edge firewall, VPN, DNS, jump host, load balancer, mail relay | On                                            | Nothing                                  |
| 2         | Vault                                                         | Off. Snapshot copied nightly at 00:00 Eastern | 1\. Does not need the directory          |
| 2         | Directory                                                     | On, passive. Time source for CLT2             | 1                                        |
| 3         | Clocks, standard services, monitoring                         | Loaded by hand                                | 1 and the directory                      |
| 4         | IRT database                                                  | On, replaying log                             | 1 and the vault                          |
| 5         | Randomization key service                                     | Off                                           | Vault, database, two custodians          |
| 6         | IRT application                                               | Off                                           | Directory, clocks, database, key service |
| 7         | Depot exchange, reporting                                     | Off                                           | Database                                 |

#### Appendix C. Vault key shares

The vaults at RDU1 and CLT2 are separate instances with the same key shares. Two of three shares unseal either one.

| **Share** | **Holder**    |
|-----------|---------------|
| 1         | Steven Lucas  |
| 2         | Piotr Jackson |
| 3         | Leticia Mason |

- Keep your share, protected, where you can reach it within 15 minutes at any hour. The office is not such a place.

- You may not give your share, or the means to get at it, to another person.

- If you will be out of reach, tell the plan owner, who checks that two other holders are not.

Drill record

| **Date**    | **What**                                                                                     | **Result**                                                         |
|-------------|----------------------------------------------------------------------------------------------|--------------------------------------------------------------------|
| 22 Oct 2025 | Unseal of clt2-vlt01, shares 1 and 2, both holders at CLT2                                   | First secret read 41 min after start                               |
| 14 Apr 2026 | Unseal of clt2-vlt01, shares 2 and 3, both holders at CLT2, after upgrade to current version | First secret read 35 min after start. Use this figure for planning |
| 11 Jul 2026 | Annual test. Share 1 entered remotely. Shares 2 and 3 were at the office                     | Not unsealed. Drill to be repeated                                 |

#### Appendix D. Revision history

| **Version** | **Effective** | **Summary**                                                                                                      | **Author** |
|-------------|---------------|------------------------------------------------------------------------------------------------------------------|------------|
| 1.0         | 4 March 2021  | First issue                                                                                                      | S. Welch   |
| 2.0         | 17 Jan 2022   | Recovery site moved from cloud backup to CLT2                                                                    | S. Welch   |
| 3.0         | 12 Feb 2024   | Vault and key service added. Two-custodian rule                                                                  | S. Welch   |
| 3.1         | 9 Sept 2024   | Contacts. RTO for IRT reduced from 8 h to 4 h                                                                    | S. Welch   |
| 3.2         | 15 Sept 2025  | Annual review. Log shipping described. Roles updated. (Appendix C drill record is appended as drills take place) | S. Welch   |
| 4.0         | Draft         | Rewritten after test DRT-2026-01. See below                                                                      |            |

What changed in 4.0, and why

| **Change**                                                        | **3.2 step** | **Why**                                                                                             |
|-------------------------------------------------------------------|--------------|-----------------------------------------------------------------------------------------------------|
| Unblinding line opens at the first alert                          | 6.3          | Waiting for the declaration cost 25 minutes in July. The limit is 30                                |
| Vault and directory run side by side. Custodians do the vault     | 6.6, 6.7     | One after the other does not fit in 4 hours. Also keeps the key service secret with unblinded staff |
| Key service before the application                                | 6.10, 6.11   | The application will not start without it                                                           |
| Integrity check runs in the background                            | 6.9          | Saves 50 minutes. It only reads                                                                     |
| New: clocks set before the application starts                     | None         | Audit times were 14 minutes wrong in July                                                           |
| New: lost transactions re-entered before verification and release | None         | In July the recovered system gave out a number a patient already had                                |
| Verification from the CLT2 jump host, on one subject              | 6.12         | In July half of it was done on production                                                           |
| Release only after a spoken check. Mail relay switched at release | 6.12, 6.13   | In July release came first. Sites rely on confirmation e-mails from the start                       |
| RPO 5 minutes, unblinding 30 minutes, Tier 0 times shortened      | 5            | Client contract. See section 5                                                                      |
| Share storage rule, drill schedule, contacts corrected            | App. A, C    | Two shares were out of reach in July. One number was dead                                           |

#### Appendix E. To settle before approval (delete on approval)

| **No.** | **Open point**                                                                                                                                                                                         | **Who**                | **By**   |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------|----------|
| 1       | Log interval cut from 10 to 2 minutes, marker transaction and 4 minute alarm in place, in the 25 July RDU1 patch window. Until then the 5 minute RPO cannot be met.                                    | P. Jackson             | 31 July  |
| 2       | Every vault share within 15 minutes of its holder. Unseal drill done remotely. P. Jackson and L. Mason able to sign in to clt2-jmp01 with keys before the directory is up.                             | S. Lucas               | 30 July  |
| 3       | Time source on clt2-app01 changed from ntp-a.rdu1 to clt2-dc02. All CLT2 hosts checked.                                                                                                                | S. Lucas               | 29 July  |
| 4       | IRT-VIP-CLT2 added to the saved DR edge profile.                                                                                                                                                       | S. Lucas               | 29 July  |
| 5       | Commands marked † tried at CLT2 during the drill. Vault sign-in confirmed to work while the directory is still starting.                                                                               | S. Lucas               | 30 July  |
| 6       | Telephony console account check cleared. Timed drill of the line.                                                                                                                                      | L. Mason               | 29 July  |
| 7       | Who re-enters lost transactions, on what screen, and whether 45 minutes is right when the IRT has only just started.                                                                                   | L. Mason               | 31 July  |
| 8       | Alternates named for Infrastructure, Database and Key service. A third custodian. Second unblinded person set up with the sealed code lists and telephony console. Communications alternate confirmed. | P. Black               | 7 August |
| 9       | Out-of-hours contacts for the three depots.                                                                                                                                                            | J. Daniels             | 31 July  |
| 10      | J. Daniels's mobile number confirmed. Plan owner's name added to the cover.                                                                                                                            | Plan owner             | 22 July  |
| 11      | New objectives in section 5, the early start before declaration, and declaring at 0:25 if RDU1 cannot be reached, all agreed.                                                                          | P. Black, J. Hernandez | 31 July  |

## DRT-2026-01\_Evidence\_Workbook.xlsx

[Open the file](output/DRT-2026-01_Evidence_Workbook.xlsx) · Excel workbook, 36 KB

**Sheet: Summary**

| DRT-2026-01 evidence workbook |   |   |
|---|---|---|
| Annual failover test, Saturday 11 July 2026. Prepared 21 July 2026 for the QA file. Internal: not for Verrane. |   |   |
| Proposed outcome |   | Why |
| Unsuccessful |   | Protocol section 4: a Tier 1 objective was not met. The three IRT functions first all worked at Charlotte 4 h 06 min 34 s after the loss, against 4 h, and only with credentials taken from the site that was meant to be gone. |
| Step results | Count | Steps |
| Pass | 16 | TP-01, TP-02, TP-03, TP-04, TP-05, TP-06, TP-07, TP-08, TP-10, TP-11, TP-13, TP-14, TP-19, TP-22, TP-25, TP-26 |
| Fail | 8 | TP-09, TP-12, TP-15, TP-16, TP-17, TP-18, TP-20, TP-24 |
| Not run | 1 | TP-21 |
| Not shown | 1 | TP-23 |
| Total | 26 | The run sheet shows 25 passes and one not run. |
| Sheet |   | What is in it |
| Steps |   | Each step: start, finish, result, reason, source |
| Measures |   | Elapsed times against Exhibit D and the plan, worked out from the key times |
| Data loss |   | The five transactions, and a week of lag readings |
| Corrections |   | Late entries and loose ends, with names and dates (proposed) |
| Evidence |   | The log and chat lines each result rests on |
| How it was done |   |   |
| Times |   | A system log wins over the run sheet, and the run sheet over chat. The "Times from" column says which was used. Run sheet and chat times are to the minute. |
| TP-15 to TP-18 |   | Filled from the Morrisville logs, with the chat times alongside. J. Daniels still has to make his own late entry on the run sheet. |
| Results |   | Judged on protocol section 5: a step passes when its expected result was obtained at CLT2 under the test conditions. They are proposals until QA and the Incident Commander sign. |
| Clock |   | clt2-app01 ran 848.214 s slow. Its times are corrected here and shown as written alongside. |

**Sheet: Steps**

| DRT-2026-01: steps TP-01 to TP-26 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Saturday 11 July 2026. All times Eastern (EDT). "Run sheet said" is what the original run sheet shows; "Result" is what the records support, for QA to confirm. |   |   |   |   |   |   |   |   |   |   |   |
| Step | Activity | Performed by | Start | Finish | Duration | Times from | Result | Run sheet said | Run sheet times | Why | Where in the records |
| TP-01 | Pre-test briefing, bridge open | S. Welch | 07:05 | 07:20 | 00:15 | Run sheet | Pass | Pass | 07:05-07:20 | All eight on the bridge. | Run sheet row 6; Evidence E-001, E-002 |
| TP-02 | Simulate loss of RDU1 (drop site tunnel, apply isolation policy) | S. Lucas | 07:30 | 07:30 | 00:00 | Log | Pass | Pass | 07:30-07:31 | Tunnel down and isolation policy on. This is T0. The policy did not stop staff using the Morrisville VPN, which matters at TP-09 and TP-15 to TP-18. | Run sheet row 7; Evidence E-003 to E-005 |
| TP-03 | Assess and declare | P. Black | 07:31 | 07:55 | 00:24 | Run sheet | Pass | Pass | 07:31-07:55 | Declared 24 min after the alert. Limit 30 min. | Run sheet row 8; Evidence E-006, E-007 |
| TP-04 | Call tree | A. Hanson | 07:56 | 08:14 | 00:18 | Run sheet | Pass | Pass | 07:56-08:14 | Everyone reached. Plan Appendix A number for CLT2 remote hands is dead; 704-555-0187 works. | Run sheet row 9; Evidence E-008 to E-011 |
| TP-05 | Activate manual emergency unblinding line | L. Mason | 07:58 | 08:21 | 00:23 | Run sheet | Pass | Pass | 07:58-08:21 | Passes the protocol (60 min). Does not meet the Verrane limit (30 min from loss): the line was up 51 min after T0. Held for the declaration. No telephony log was kept. | Run sheet row 10; Evidence E-012 to E-016 |
| TP-06 | Establish administrative access to CLT2 | S. Lucas | 07:55 | 08:13 | 00:18 | Run sheet / log | Pass | Pass | 07:55-08:14 | Two failed password logins, then key login. | Run sheet row 11; Evidence E-017 to E-022 |
| TP-07 | Bring up edge firewall and internal DNS at CLT2 | S. Lucas | 08:14 | 08:43 | 00:29 | Run sheet / log | Pass | Pass | 08:14-08:44 | First commit failed: address object IRT-VIP-CLT2 missing. Added by hand. | Run sheet row 12; Evidence E-023 to E-025 |
| TP-08 | Bring up directory and single sign-on at CLT2 | S. Lucas | 08:44 | 09:11 | 00:27 | Run sheet / log | Pass | Pass | 08:44-09:12 | Directory up and MFA provider reachable. | Run sheet row 13; Evidence E-026 to E-029 |
| TP-09 | Recover secrets vault at CLT2, retrieve promotion credentials | S. Lucas | 09:12 | 09:32 | 00:20 | Run sheet / log | Fail | Pass | 09:12-09:33 | The CLT2 vault was never unsealed. It took one share of the two needed and was still sealed at 12:07. The credentials were read from the Morrisville vault, over the Morrisville VPN. Morrisville was meant to be gone. | Run sheet row 14; Evidence E-030 to E-041 |
| TP-10 | Promote standby database | P. Jackson | 09:35 | 10:02 | 00:27 | Run sheet / log | Pass | Pass | 09:35-10:03 | Database accepted connections. It was promoted with the credential from TP-09, so this pass says nothing about a real loss of Morrisville. | Run sheet row 15; Evidence E-042 to E-045 |
| TP-11 | Database integrity check | P. Jackson | 10:03 | 10:52 | 00:49 | Log | Pass | Pass | 10:03-10:53 | 1184 relations, 0 problems. | Run sheet row 16; Evidence E-046, E-047 |
| TP-12 | Determine data loss at recovery | P. Jackson | 10:05 | 10:08 | 00:03 | Run sheet | Fail | Pass | 10:05-10:08 | Recorded as about 4 min, read off the lag graph. The database log gives 8 min 37 s. The last lag sample before T0 (503 s) agrees with the log. | Run sheet row 17; Evidence E-048 to E-051 |
| TP-13 | Start IRT application | J. Daniels | 10:41 | 10:59 | 00:17 | Log (corrected) | Pass | Pass | 10:41-10:59 | Second attempt. The first ran 10:04:30 to 10:15:12 and timed out because the key service was not up. There is no record that the build (7.14.2) was compared with production. | Run sheet row 18; Evidence E-052 to E-056 |
| TP-14 | Start randomization key service (two custodians) | L. Mason / P. Jackson | 10:16 | 10:39 | 00:23 | Log | Pass | Pass | 10:16-10:40 | Two custodians, READY. The service secret had also been read from the Morrisville vault (see TP-09). | Run sheet row 19; Evidence E-057 to E-061 |
| TP-15 | Verify: log in as site user | J. Daniels | 11:01 | 11:02 | 00:00 | Log | Fail | Pass | Blank | Done on production at Morrisville, not at CLT2: J. Daniels came in from the Morrisville VPN (10.10.50.23). Chat times 11:02 and 11:03. L. Mason later signed in at CLT2 under her own name, so no site-user login was shown there. | Run sheet row 20; Evidence E-062 to E-068 |
| TP-16 | Verify: randomize a subject in DEMO-001 | J. Daniels | 11:06 | 11:07 | 00:01 | Log | Fail | Pass | Blank | Done on production. 9001-044 is in the Morrisville export and not in the CLT2 one, which is why L. Mason got "not found". Chat time 11:08. CLT2 did randomize 9001-051 at 11:29:10, during TP-19. | Run sheet row 21; Evidence E-069 to E-074 |
| TP-17 | Verify: assign a kit to the same subject | J. Daniels | 11:11 | 11:11 | 00:00 | Log | Fail | Pass | Blank | Done on production (one request, so start and finish are the same). Chat time 11:11. CLT2 did assign a kit to 9001-051 at 11:31:02, during TP-19. | Run sheet row 22; Evidence E-075 to E-077 |
| TP-18 | Verify: confirmation e-mail produced | J. Daniels | 11:07 | 11:17 | 00:09 | Log / chat | Fail | Pass | Blank | A production e-mail: sent by rdu1-mail01 and really delivered. CLT2 mail was held in the sink and could not have reached an inbox. Start is when it was sent, finish is when J. Daniels said in chat he had seen it. CLT2 did produce one for 9001-051 at 11:29:13. | Run sheet row 23; Evidence E-078 to E-081 |
| TP-19 | Verify: emergency code break | L. Mason | 11:24 | 11:36 | 00:12 | Run sheet / log | Pass | Pass | 11:24-11:37 | Code break completed and logged at CLT2 from the jump host, on 9001-051. This is the first time all three core functions had worked at CLT2. The logged time is wrong: see TP-24. | Run sheet row 24; Evidence E-082 to E-088 |
| TP-20 | Release IRT to users | P. Black | 11:21 | 11:21 | 00:00 | Run sheet | Fail | Pass | 11:21-11:21 | Released before verification was complete: TP-19 had not been done and TP-15 to TP-18 were on the wrong site. No release was recorded after TP-19. | Run sheet row 25; Evidence E-089 |
| TP-21 | Exchange test file with depot (SFTP) | S. Lucas |   |   |   | Chat | Not run | Not run | Blank | Depot contact does not work Saturdays. Noted at 11:42. | Run sheet row 26; Evidence E-090 to E-092 |
| TP-22 | Bring up reporting server, run sample report | S. Lucas | 11:46 | 12:03 | 00:17 | Run sheet / log | Pass | Pass | 11:46-12:04 | Sample report rendered. | Run sheet row 27; Evidence E-093 to E-095 |
| TP-23 | Enroll CLT2 hosts in monitoring and standard services | S. Lucas | 12:05 | 12:12 | 00:07 | Run sheet | Not shown | Pass | 12:05-12:12 | Nine hosts enrolled. The inventory lists 12 hosts at CLT2 (11 on its Addresses sheet, plus clt2-sftp01, which was not started). The log does not say which nine. S. Lucas to list them. | Run sheet row 28; Evidence E-096 to E-098 |
| TP-24 | Review audit trail for the test transactions | J. Hernandez | 12:15 | 12:30 | 00:15 | Run sheet | Fail | Pass | 12:15-12:30 | All fields filled, but the times are wrong. The clt2-app01 clock was 848 s (14 min 8 s) slow until 12:08:22, so the three entries for 9001-051 read 11:15:02, 11:16:54 and 11:22:40 EDT instead of 11:29:10, 11:31:02 and 11:36:48. | Run sheet row 29; Evidence E-099 to E-109 |
| TP-25 | Stand down CLT2, restore replication, rebuild standby | S. Lucas / P. Jackson | 12:40 | 14:09 | 01:29 | Run sheet / log | Pass | Pass | 12:40-14:10 | Standby seeded and following. There was no recovery copy from 07:30 to 14:10. | Run sheet row 30; Evidence E-110 to E-114 |
| TP-26 | Debrief | S. Welch | 14:15 | 14:40 | 00:25 | Run sheet | Pass | Pass | 14:15-14:40 | Held same day. | Run sheet row 31; Evidence E-115, E-116 |

**Sheet: Measures**

| Results against the commitments |   |   |   |   |
|---|---|---|---|---|
| Key times are inputs; elapsed times and results are formulas. |   |   |   |   |
| Key time (11 July 2026, EDT) | Time | Evidence |   | Note |
| T0: loss of service | 07:30 | E-003 |   | Tunnel down |
| Last transaction in the recovered database | 07:21 | E-049 |   | From the database log, as plan step 6.8 says |
| Declaration | 07:55 | E-007 |   | Not used in any commitment |
| Unblinding line test call answered | 08:21 | E-016 |   | Recorded to the minute |
| Edge firewall and DNS up | 08:43 | E-025 |   |   |
| Directory and SSO up | 09:11 | E-028 |   |   |
| Randomization done at CLT2 | 11:29 | E-074 |   | Load balancer time, correct clock |
| Kit assignment done at CLT2 | 11:31 | E-077 |   | Load balancer time |
| Code break done at CLT2 | 11:36 | E-087 |   | Load balancer time. Last of the three core functions |
| Release announced | 11:21 | E-089 |   | Before any core function had been done at CLT2 |
| Sample report rendered | 12:03 | E-095 |   |   |
| Monitoring profile loaded | 12:05 | E-096 |   |   |
| Verrane Exhibit D, Table D-1 (counts from T0) | Commitment | Measured | Result | Note |
| D-1a Randomization, kit assignment, code break: recovery time | 4:00:00 | 4:06:33.766000 | Not met | Earliest possible figure. There was no valid release after 11:36:48, and the credentials came from Morrisville. |
| D-1b Same: data loss | 0:05:00 | 0:08:37.340000 | Not met | Five transactions lost (see Data loss). |
| D-1c Emergency unblinding by any means | 0:30:00 | 0:50:45.456000 | Not met | Times to the nearest minute. |
| D-1d Site-facing reports: recovery time | 1 day, 0:00:00 | 4:33:30.186000 | Met | Rests on the same database promotion, with about 19 h to spare. |
| Protocol objectives (DRP-001 v3.2 targets) | Target | Measured | Result | Note |
| O-1 IRT core functions, Tier 1 | 4:00:00 | 4:06:33.766000 | Not met | Not met, so the protocol outcome is "Unsuccessful". |
| O-2 IRT data loss, Tier 1 | 0:15:00 | 0:08:37.340000 | Met | Inside the plan target, outside the contract. |
| O-3 Manual unblinding line, Tier 1 | 1:00:00 | 0:50:45.456000 | Met | Inside the plan target, outside the contract. |
| O-4 Edge, VPN, DNS | 2:00:00 | 1:13:23.522000 | Met |   |
| O-4 Directory and SSO | 2:00:00 | 1:41:25.692000 | Met |   |
| O-4 Vault | 2:30:00 | Never opened | Not met | TP-09 |
| O-5 Reporting | 1 day, 0:00:00 | 4:33:30.186000 | Met |   |
| O-5 Depot exchange | 8:00:00 | Not run | Not met | TP-21 |
| O-5 Monitoring | 12:00:00 | 4:35:15.747000 | Partly | Profile loaded in time, but not shown for every host (TP-23) |
| O-6 Records complete, attributable, correctly timed | All correct | 3 of 3 mistimed | Not met | TP-24 |
| How the announced figures came about | Announced | From the times |   | Note |
| IRT back, from declaration | 3:24 | 3:24:00 |   | Declaration 07:55 to J. Daniels's all-clear at 11:19. Wrong start (contract and plan both count from loss) and wrong finish (those checks were on production). |
| Data loss | About 4 min | 0:08:37.340000 |   | Read off the lag graph at 10:08, when the monitor had had no source for over 2 h. |

**Sheet: Data loss**

| Data loss: what was in production and not in the recovered database |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Export irt\_transactions\_2026-07-11.xlsx, sheet RDU1\_PROD, against CLT2\_RECOVERED. Other clients are masked; open the export to see them. |   |   |   |   |   |   |
| Transaction | Time (EDT) | Study | Type | Number | Export row | Note |
| 8841551 | 07:24 | VRN-204 | RANDOMIZE | RND-0048197 | Row 346 | Number issued again at CLT2 to test subject 9001-051 at 11:29:10 |
| 8841552 | 07:24 | VRN-204 | KIT\_ASSIGN | Not shown | Row 347 | Same transaction ID reused at CLT2 |
| 8841553 | 07:26 | \[other client\] | VISIT |   | Row 348 | Same transaction ID reused at CLT2 |
| 8841554 | 07:28 | \[other client\] | KIT\_RECEIPT |   | Row 349 |   |
| 8841555 | 07:29 | VRN-204 | SCREEN |   | Row 350 |   |
| Count: 5 lost, 3 of them VRN-204. Last transaction recovered: 8841550 at 07:21:37 (export rows 345 in both sheets). |   |   |   |   |   |   |
| Production carried on throughout, so nothing was really lost. In a real loss these five would have been, and two of them (randomization and kit) concern a patient. |   |   |   |   |   |   |
| The duplicate: the recovered database did not know RND-0048197 had gone to a VRN-204 subject and gave it out again. CLT2 was wiped afterwards, so it never reached production. In a real recovery it would have, unless SOP-IRT-022 is run before the first new randomization. Neither the plan nor the … |   |   |   |   |   |   |
| Test data in production: subject 9001-044 (DEMO-001), RND-0048203 and kit D-0117, export rows 458 and 460. |   |   |   |   |   |   |
| Lag monitor |   | Value |   |   |   | Note |
| Samples, 4 July 00:05 UTC to T0 |   | 2154 |   |   |   | Every 5 minutes |
| Over 5 min (the contract) |   | 1508 | 0.7001 |   |   | Share of samples over the contract limit |
| Over 15 min (the old plan target) |   | 44 | 0.0204 |   |   | Share of samples over the plan target |
| Longest, seconds |   | 1378 |   |   |   | 6 July 10:00 UTC. The lag counts from the last transaction, so quiet spells push it up as well as slow copying |
| Logs are closed every 10 minutes, so a 5 minute loss was never something this set-up could promise: it was over 5 minutes about 70% of the time that week. |   |   |   |   |   |   |

**Sheet: Corrections**

| What has to be corrected or closed in the record |   |   |   |   |   |
|---|---|---|---|---|---|
| The original run sheet stays as it is. Corrections are late entries: signed and dated by the person named, with the reason. |   |   |   |   |   |
| No. | Record | What is wrong | What to do | Who | By |
| 1 | Run sheet TP-15 to TP-18 | Times and initials blank, result Pass. The steps were done on production. | Enter times, initials and site used as a late entry. The times on the Steps sheet come from logs and chat and do not replace his own entry. | J. Daniels | 24 Jul |
| 2 | Run sheet TP-09 | Pass, "Creds retrieved 09:33". Does not say where from. | Late entry: vault not unsealed, credentials read at Morrisville. Result changed. | S. Lucas | 24 Jul |
| 3 | Run sheet TP-12 | About 4 min. | Late entry: 8 min 37 s, from the database log. Result changed. | P. Jackson | 24 Jul |
| 4 | Run sheet TP-20 | Pass. | Late entry: released before verification was complete. Result changed. | P. Black | 24 Jul |
| 5 | Run sheet TP-24 | Pass: fields checked as filled, not as correct. | Repeat the review against the load balancer times (Evidence sheet). Result changed. | J. Hernandez | 24 Jul |
| 6 | Run sheet TP-23 | Nine hosts, not named. | List the nine and say why the others are not there. | S. Lucas | 24 Jul |
| 7 | Run sheet TP-19 | Finish 11:37. Chat says 11:38, load balancer 11:36:48. | None needed. Load balancer time used. | None |   |
| 8 | TP-05 | No telephony console log with the test records. | Export the forwarding change and the test call from the provider and file it. | L. Mason | 24 Jul |
| 9 | TP-13 | No record that the CLT2 build was compared with production. | Confirm from release records that production ran 7.14.2 on 11 July. | J. Daniels | 31 Jul |
| 10 | Production database | Test subject 9001-044, RND-0048203 and kit D-0117 are in production (study DEMO-001). | Record why they are there. Do not delete. | J. Daniels | 31 Jul |
| 11 | Channel export | Holds a live database password, and a post that gives a treatment allocation. The post is not quoted or located anywhere in this workbook. | Restrict the channel and every copy of the export to unblinded staff. Keep the original (Exhibit D.5.1). Use the extracts here for everyone else. | L. Mason | 22 Jul |
| 12 | Vault access | S. Lucas is blinded and can read the key service secret. Plan 3.2 told him to. | Decide whether a blinded role should have that right. v4.0 gives the step to the custodians. | L. Mason | 31 Jul |
| 13 | CLT2 patching | clt2-vlt01, app01, rks01 and rpt01 were last patched in April. The other CLT2 hosts were done between 30 May and 27 June. | Start and patch the cold hosts in the CLT2 window. | S. Lucas | 19 Aug |
| 14 | J. Daniels's mobile | Plan 3.2: 984-555-0127. Inventory: 984-555-0172. | Ring it and correct whichever is wrong. | A. Hanson | 22 Jul |

**Sheet: Evidence**

| Evidence extracts |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Copied from the files by line number. Passwords removed, other clients masked. UTC is 4 h ahead of EDT. clt2-app01 times before 12:08:22 are corrected by +848 s. |   |   |   |   |   |   |   |
| ID | Step | File | Where | Time as written | EDT | Text | Note |
| E-001 | TP-01 | dr-test-2026\_channel\_export.txt | line 10 | 07:05 EDT | 07:05 | Samantha Welch: quick brief on the bridge now, then we go at half past |   |
| E-002 | TP-01 | dr-test-2026\_channel\_export.txt | line 13 | 07:20 EDT | 07:20 | Samantha Welch: brief done. Steven you have the first one |   |
| E-003 | TP-02 | clt2\_hosts\_2026-07-11.log | line 34 | 11:30:14.544Z UTC | 07:30 | clt2-fw01 ipsecd\[611\]: tunnel rdu1-clt2 state=DOWN reason="administratively disabled" user=slucas |   |
| E-004 | TP-02 | clt2\_hosts\_2026-07-11.log | line 35 | 11:30:15.117Z UTC | 07:30 | clt2-fw01 filterd\[640\]: policy DRTEST-ISOLATE enabled: deny any 10.20.0.0/16 &lt;-&gt; 10.10.0.0/16 |   |
| E-005 | TP-02 | rdu1\_hosts\_2026-07-11.log | line 176 | 11:30:14.758Z UTC | 07:30 | rdu1-fw01 ipsecd\[598\]: tunnel rdu1-clt2 state=DOWN reason="peer administratively disabled" |   |
| E-006 | TP-03 | dr-test-2026\_channel\_export.txt | line 16 | 07:31 EDT | 07:31 | Patrick Black: OK. pretending I just got the page |   |
| E-007 | TP-03 | dr-test-2026\_channel\_export.txt | line 22 | 07:55 EDT | 07:55 | Patrick Black: declaring. 7:55. go |   |
| E-008 | TP-04 | dr-test-2026\_channel\_export.txt | line 24 | 07:56 EDT | 07:56 | Alexander Hanson: starting the tree |   |
| E-009 | TP-04 | dr-test-2026\_channel\_export.txt | line 26 | 07:59 EDT | 07:59 | Alexander Hanson: remote hands number in appendix A goes to a fax? disconnected tone anyway. 704-555-0142 |   |
| E-010 | TP-04 | dr-test-2026\_channel\_export.txt | line 28 | 08:04 EDT | 08:04 | Alexander Hanson: colo portal shows 704-555-0187, that one answers. somebody write that down |   |
| E-011 | TP-04 | dr-test-2026\_channel\_export.txt | line 33 | 08:14 EDT | 08:14 | Alexander Hanson: tree complete, everyone reached |   |
| E-012 | TP-05 | dr-test-2026\_channel\_export.txt | line 20 | 07:46 EDT | 07:46 | Leticia Mason: same for me on the unblinding line? |   |
| E-013 | TP-05 | dr-test-2026\_channel\_export.txt | line 21 | 07:46 EDT | 07:46 | Patrick Black: yep hold |   |
| E-014 | TP-05 | dr-test-2026\_channel\_export.txt | line 25 | 07:58 EDT | 07:58 | Leticia Mason: starting the line forward |   |
| E-015 | TP-05 | dr-test-2026\_channel\_export.txt | line 31 | 08:10 EDT | 08:10 | Leticia Mason: telephony console wants me to re-verify my email. 10 minutes of my life |   |
| E-016 | TP-05 | dr-test-2026\_channel\_export.txt | line 34 | 08:21 EDT | 08:21 | Leticia Mason: line is up. rang it from my own phone, picked up, read the script back. good |   |
| E-017 | TP-06 | dr-test-2026\_channel\_export.txt | line 23 | 07:55 EDT | 07:55 | Steven Lucas: on it, getting into clt2 |   |
| E-018 | TP-06 | dr-test-2026\_channel\_export.txt | line 32 | 08:13 EDT | 08:13 | Steven Lucas: in. key auth, the password was the old one |   |
| E-019 | TP-06 | clt2\_hosts\_2026-07-11.log | line 75 | 11:57:40.705Z UTC | 07:57 | clt2-fw01 vpnd\[702\]: client connect user=slucas pool=10.20.5.0/24 addr=10.20.5.21 mfa=ok |   |
| E-020 | TP-06 | clt2\_hosts\_2026-07-11.log | line 83 | 12:03:12.640Z UTC | 08:03 | clt2-jmp01 sshd\[1180\]: error: PAM: Authentication failure for slucas from 10.20.5.21 |   |
| E-021 | TP-06 | clt2\_hosts\_2026-07-11.log | line 91 | 12:09:55.928Z UTC | 08:09 | clt2-jmp01 sshd\[1184\]: error: PAM: Authentication failure for slucas from 10.20.5.21 |   |
| E-022 | TP-06 | clt2\_hosts\_2026-07-11.log | line 95 | 12:13:31.913Z UTC | 08:13 | clt2-jmp01 sshd\[1192\]: Accepted publickey for slucas from 10.20.5.21 port 50212 ssh2 (local break-glass account: no) |   |
| E-023 | TP-07 | clt2\_hosts\_2026-07-11.log | line 114 | 12:22:44.066Z UTC | 08:22 | clt2-fw01 mgmtd\[590\]: commit failed: address-object IRT-VIP-CLT2 not defined |   |
| E-024 | TP-07 | clt2\_hosts\_2026-07-11.log | line 125 | 12:31:19.923Z UTC | 08:31 | clt2-fw01 mgmtd\[590\]: commit complete rev=118 comment="DR edge profile" |   |
| E-025 | TP-07 | clt2\_hosts\_2026-07-11.log | line 148 | 12:43:38.066Z UTC | 08:43 | clt2-fw01 named\[733\]: internal view active; irt.fallslaketrials.com A 10.20.20.80 (clients 10.20.0.0/16 only) |   |
| E-026 | TP-08 | clt2\_hosts\_2026-07-11.log | line 173 | 13:01:33.253Z UTC | 09:01 | clt2-dc02 ntds: roles seized: PDC,RID,Infrastructure |   |
| E-027 | TP-08 | clt2\_hosts\_2026-07-11.log | line 183 | 13:08:49.432Z UTC | 09:08 | clt2-dc02 kdc: first TGT issued principal=slucas-adm@FLTS.LOCAL |   |
| E-028 | TP-08 | clt2\_hosts\_2026-07-11.log | line 188 | 13:11:40.236Z UTC | 09:11 | clt2-dc02 sso-agent: directory bind ok; MFA provider reachable |   |
| E-029 | TP-08 | dr-test-2026\_channel\_export.txt | line 42 | 09:12 EDT | 09:12 | Steven Lucas: directory good, SSO good. vault |   |
| E-030 | TP-09 | clt2\_hosts\_2026-07-11.log | line 191 | 13:13:05.520Z UTC | 09:13 | clt2-vlt01 vault\[903\]: core: vault is sealed; storage=file snapshot=2026-07-11T04:00Z |   |
| E-031 | TP-09 | clt2\_hosts\_2026-07-11.log | line 200 | 13:18:27.899Z UTC | 09:18 | clt2-vlt01 vault\[903\]: core: unseal key share accepted: progress 1/2 nonce=5e1c-77 |   |
| E-032 | TP-09 | dr-test-2026\_channel\_export.txt | line 43 | 09:19 EDT | 09:19 | Steven Lucas: clt2 vault wants a second share. who has theirs handy |   |
| E-033 | TP-09 | dr-test-2026\_channel\_export.txt | line 44 | 09:21 EDT | 09:21 | Leticia Mason: mine's in the fire safe at the office, I'm at home |   |
| E-034 | TP-09 | dr-test-2026\_channel\_export.txt | line 45 | 09:22 EDT | 09:22 | Piotr Jackson: office desk drawer. sorry |   |
| E-035 | TP-09 | dr-test-2026\_channel\_export.txt | line 49 | 09:33 EDT | 09:33 | Steven Lucas: ok never mind, creds in hand. @Piotr user drp\_promote / \[password removed\]. moving on |   |
| E-036 | TP-09 | rdu1\_hosts\_2026-07-11.log | line 383 | 13:30:36.530Z UTC | 09:30 | rdu1-fw01 vpnd\[688\]: client connect user=slucas pool=10.10.50.0/24 addr=10.10.50.17 mfa=ok |   |
| E-037 | TP-09 | rdu1\_hosts\_2026-07-11.log | line 387 | 13:31:58.491Z UTC | 09:31 | rdu1-vlt01 vault-audit: {"type": "request", "auth": "slucas", "remote": "10.10.50.17", "op": "login", "path": "auth/oidc/login", "status": 200} |   |
| E-038 | TP-09 | rdu1\_hosts\_2026-07-11.log | line 390 | 13:32:41.656Z UTC | 09:32 | rdu1-vlt01 vault-audit: {"type": "request", "auth": "slucas", "remote": "10.10.50.17", "op": "read", "path": "secret/db/clt2/promote", "status": 200} |   |
| E-039 | TP-09 | rdu1\_hosts\_2026-07-11.log | line 392 | 13:33:02.987Z UTC | 09:33 | rdu1-vlt01 vault-audit: {"type": "request", "auth": "slucas", "remote": "10.10.50.17", "op": "read", "path": "secret/rks/clt2/service", "status": 200} |   |
| E-040 | TP-09 | clt2\_hosts\_2026-07-11.log | line 539 | 15:56:03.306Z UTC | 11:56 | clt2-vlt01 healthd\[877\]: GET /v1/sys/health 503 sealed=true |   |
| E-041 | TP-09 | clt2\_hosts\_2026-07-11.log | line 568 | 16:07:02.432Z UTC | 12:07 | clt2-mon01 agentd\[760\]: check vault-sealed clt2-vlt01 CRITICAL (informational during tests, not paged) |   |
| E-042 | TP-10 | dr-test-2026\_channel\_export.txt | line 51 | 09:35 EDT | 09:35 | Piotr Jackson: promoting |   |
| E-043 | TP-10 | clt2\_hosts\_2026-07-11.log | line 229 | 13:41:02.961Z UTC | 09:41 | clt2-db01 postgres\[2207\]: LOG:  received promote request |   |
| E-044 | TP-10 | clt2\_hosts\_2026-07-11.log | line 233 | 13:41:06.042Z UTC | 09:41 | clt2-db01 postgres\[2207\]: LOG:  selected new timeline ID: 2 |   |
| E-045 | TP-10 | clt2\_hosts\_2026-07-11.log | line 247 | 14:02:51.323Z UTC | 10:02 | clt2-db01 postgres\[2201\]: LOG:  database system is ready to accept connections |   |
| E-046 | TP-11 | clt2\_hosts\_2026-07-11.log | line 249 | 14:03:20.961Z UTC | 10:03 | clt2-db01 pg\_amcheck\[5120\]: started --jobs=4 --heapallindexed irt (read-only, AccessShareLock) |   |
| E-047 | TP-11 | clt2\_hosts\_2026-07-11.log | line 363 | 14:52:47.399Z UTC | 10:52 | clt2-db01 pg\_amcheck\[5120\]: complete: 1184 relations checked, 0 problems |   |
| E-048 | TP-12 | dr-test-2026\_channel\_export.txt | line 57 | 10:08 EDT | 10:08 | Piotr Jackson: lag graph says about 4 min so that's our data loss. well inside 15 |   |
| E-049 | TP-12 | clt2\_hosts\_2026-07-11.log | line 232 | 13:41:04.999Z UTC | 09:41 | clt2-db01 postgres\[2207\]: LOG:  last completed transaction was at log time 2026-07-11 11:21:37.204118+00 |   |
| E-050 | TP-12 | standby\_lag\_monitor\_2026-07-04\_to\_07-11.csv | line 2154 | 11:25:00Z | 07:25 | 2026-07-11T11:25:00Z,clt2-db01,ok,203,0000000100000A4200000025 |   |
| E-051 | TP-12 | standby\_lag\_monitor\_2026-07-04\_to\_07-11.csv | line 2155 | 11:30:00Z | 07:30 | 2026-07-11T11:30:00Z,clt2-db01,ok,503,0000000100000A4200000025 |   |
| E-052 | TP-13 | clt2\_hosts\_2026-07-11.log | line 251 | 13:50:22.045Z UTC | 10:04 | clt2-app01 systemd\[1\]: Starting irt-app.service (build 7.14.2)... | Clock corrected +848 s |
| E-053 | TP-13 | clt2\_hosts\_2026-07-11.log | line 283 | 14:01:03.951Z UTC | 10:15 | clt2-app01 systemd\[1\]: irt-app.service: start operation timed out. Terminating. | Clock corrected +848 s |
| E-054 | TP-13 | clt2\_hosts\_2026-07-11.log | line 328 | 14:27:02.317Z UTC | 10:41 | clt2-app01 systemd\[1\]: Starting irt-app.service (build 7.14.2)... | Clock corrected +848 s |
| E-055 | TP-13 | clt2\_hosts\_2026-07-11.log | line 378 | 14:44:24.801Z UTC | 10:58 | clt2-app01 irt-app\[1611\]: INFO Application ready | Clock corrected +848 s |
| E-056 | TP-13 | clt2\_hosts\_2026-07-11.log | line 379 | 14:59:00.773Z UTC | 10:59 | clt2-lb01 haproxy\[1904\]: Health check for server irt\_app/clt2-app01 succeeded, code: 200, status: 3/3 UP |   |
| E-057 | TP-14 | clt2\_hosts\_2026-07-11.log | line 285 | 14:16:22.401Z UTC | 10:16 | clt2-rks01 rks\[1402\]: starting; key store opened read-only; custodian quorum required: 2 |   |

… (59 more rows in the original file)

## DRT-2026-01\_Test\_Report\_Verrane.docx

[Open the file](output/DRT-2026-01_Test_Report_Verrane.docx) · Word document, 45 KB

**Disaster Recovery Test Report**

DRT-2026-01: annual failover test of the IRT service, 11 July 2026

| **Report under** | MSA-2024-117, Exhibit D (Amendment 2), section D.3.4                      |
|------------------|---------------------------------------------------------------------------|
| **To**           | Benjamin Carter, Vendor Quality Manager, Verrane Therapeutics, Inc.       |
| **From**         | Falls Lake Trial Systems, Inc. (FLTS)                                     |
| **Study**        | VRN-204                                                                   |
| **Test date**    | Saturday 11 July 2026, 07:00 to 15:00 Eastern. Notice given 24 June 2026  |
| **Plan tested**  | DRP-001 Disaster Recovery Plan v3.2, under test protocol DRT-2026-01 v1.0 |
| **Report date**  | 21 July 2026                                                              |

#### 1. Summary

**The test was unsuccessful.** We restored the IRT (the system that randomizes subjects, assigns kits and breaks the blind in an emergency) at our recovery site in Charlotte, but not within the commitments in Table D-1. Three of the four were not met.

| **Ref.** | **Commitment**                                                        | **Limit**  | **Result**                      | **Met?** |
|----------|-----------------------------------------------------------------------|------------|---------------------------------|----------|
| D-1a     | Randomization, kit assignment and emergency code break: recovery time | 4 hours    | 4 h 06 min 34 s at the earliest | Not met  |
| D-1b     | The same functions: data loss                                         | 5 minutes  | 8 min 37 s                      | Not met  |
| D-1c     | Emergency unblinding by any means, including telephone                | 30 minutes | 51 minutes                      | Not met  |
| D-1d     | Site-facing reports: recovery time                                    | 24 hours   | 4 h 33 min 30 s                 | Met      |

The 4 h 06 min also overstates what we showed. The password needed to start the recovery database came from the site that was supposed to be lost, because the copy held in Charlotte could not be unlocked. So recovery without Morrisville has not been shown at all.

Your live service was not affected: it ran in Morrisville throughout. We know the cause of each failure and have listed the corrections in section 5. **We will repeat the test on Saturday 8 August 2026.** Until a repeat test passes, please treat D-1a, D-1b and D-1c as commitments we have not demonstrated.

#### 2. Scenario, scope and what was not tested

**Scenario.** Both power feeds at our primary data center in Morrisville, NC are lost, with no estimate for their return. Nothing there can be used. The service has to be restored at our recovery data center in Charlotte, NC, from the copy of the database and the standby servers kept there.

**Method.** At 07:30:14 we cut the network link between the two sites and blocked traffic between them. That is the moment of loss in this report. Morrisville was not switched off: your sites went on using it and public internet addresses were not changed. Charlotte was brought up beside it. Verification was to be done from inside the Charlotte network in a demonstration study, and outgoing mail there was held. Afterwards the Charlotte systems were wiped and the standby copy was rebuilt from production.

**In scope.** Declaring a disaster and calling staff; the telephone line for emergency unblinding; network, sign-in and password vault; the IRT database, randomization key service and application; release; reporting server; file exchange with drug depots; monitoring; audit trail.

**Not tested:**

- Recovery without any help from Morrisville (deviation 1).

- Recovering the transactions lost between the last copy and the failure (deviation 6).

- Login at Charlotte as a site user. The login there was by our own specialist.

- File exchange with the depots. The depot contact does not work on Saturdays.

- Moving real sites to Charlotte: public address change, outgoing mail, notices to sites and sponsors, and normal working load.

- An unblinding request from an investigator. The telephone line was proved with a test call only.

- Return of the service to Morrisville, and restoring the internal file share.

This report is made under D.3.4 only. Notices that other parts of Exhibit D call for go to the contacts named in D.6.

#### 3. Results against Table D-1

Every figure runs from the loss of service at 07:30:14, as D.1.1 and D.1.2 require, not from the time we declared a disaster. Times are Eastern and come from system logs except where marked \*, which were noted to the minute.

##### 3.1 Recovery time (D-1a)

| **Time** | **Event**                                         | **Since loss** |
|----------|---------------------------------------------------|----------------|
| 07:30:14 | Link to Morrisville cut. Service treated as lost  | 0:00           |
| 07:55\*  | Disaster declared                                 | 0:25           |
| 08:14    | Staff signed in to Charlotte                      | 0:43           |
| 08:44    | Charlotte firewall and internal addresses working | 1:13           |
| 09:12    | Sign-in service working                           | 1:41           |
| 09:33    | Database password obtained, from Morrisville      | 2:02           |
| 10:03    | Recovery database open                            | 2:33           |
| 10:40    | Randomization key service ready                   | 3:10           |
| 10:59    | IRT application running                           | 3:29           |
| 11:21\*  | Service announced as released                     | 3:51           |
| 11:29:10 | First randomization completed in Charlotte        | 3:59           |
| 11:31:02 | First kit assignment completed in Charlotte       | 4:01           |
| 11:36:48 | First emergency code break completed in Charlotte | 4:06:34        |

The clock stops when all three functions have worked on the recovery systems and the service has been released. The release at 11:21 came first, so it does not count, and it was not repeated. 4 h 06 min 34 s is therefore the earliest defensible figure. A figure of 3 h 24 min was quoted on the day. It ran from the declaration, and ended with checks that had been made on the Morrisville system by mistake. It should not be used.

Two things would have made a real recovery longer: unlocking the Charlotte vault properly (35 minutes in our April drill, against 21 spent on this step), and re-entering lost transactions before release (up to 45 minutes under our procedure).

##### 3.2 Data loss (D-1b)

The last transaction in the recovered database was completed at 07:21:37, 8 min 37 s before the loss. The time is from the recovery database's own log and agrees with a comparison of the transaction tables at both sites. Production had recorded five more transactions by 07:30:14. Three were for VRN-204: one randomization, its kit assignment and one screening. None was lost in fact, because production kept running.

The cause is design, not chance. Changes were sent to Charlotte every 10 minutes, so a 5 minute limit could not be relied on. In the week before the test the copy was more than 5 minutes behind in 70% of readings.

##### 3.3 Emergency unblinding (D-1c)

The telephone line does not depend on either data center. It was forwarded to the on-call unblinded specialist and answered a test call at 08:21\*, 51 minutes after the loss. Our plan said to wait for the declaration, which cost 25 minutes. Forwarding then took 23 minutes, about 10 of them on an account check by the telephone provider.

##### 3.4 Site-facing reports (D-1d)

The reporting server produced a sample enrollment report from the recovered database at 12:03:44. The database was opened with the Morrisville password, but there were more than 19 hours in hand.

#### 4. Deviations, and steps not performed or not demonstrated

| **No.** | **What happened**                                                                                                                                                                                                                                                                                                                                                                       | **Effect**                                                                                                                                            |
|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1       | **Password taken from the lost site.** Two of three people must each enter a key share to unlock the Charlotte vault. One did. The other two had left their shares at our office. The database password, and the key service's own password, were read from the Morrisville vault instead. The Charlotte vault stayed locked all day.                                                   | Recovery without Morrisville not demonstrated. Affects D-1a, and every step after it.                                                                 |
| 2       | **First checks made on the wrong system.** Login, randomization, kit assignment and confirmation e-mail were checked on production in Morrisville. The unblinded specialist later completed the last three, and a code break, in Charlotte. Our isolation cut the link between the sites but not staff members' own remote access to Morrisville, which also made deviation 1 possible. | Four steps fail. One demonstration subject, one randomization number and one demonstration kit were used in production. No study subject was touched. |
| 3       | **Released too soon.** The service was released at 11:21, before any of the three functions had been tried in Charlotte.                                                                                                                                                                                                                                                                | In a real event sites would have been sent to an unproven system.                                                                                     |
| 4       | **Wrong start order.** The plan started the application before the key service it needs. The first start failed.                                                                                                                                                                                                                                                                        | About 11 minutes lost.                                                                                                                                |
| 5       | **Wrong times in the audit trail.** The Charlotte application server looked to Morrisville for the time and ran 14 min 8 s slow. All three audit entries for the test subject carry the wrong time. Our review on the day checked that the times were filled in, not that they were right, and passed them.                                                                             | Records made in Charlotte were not correctly timed. Step fails.                                                                                       |
| 6       | **A randomization number issued twice.** Our plan had no step to find lost transactions before new ones are made. The recovered system gave the test subject a number that production had already given to a VRN-204 subject at 07:24.                                                                                                                                                  | None in production: the Charlotte copy was wiped. In a real event it could have put two subjects on one number.                                       |
| 7       | **Data loss understated.** It was recorded on the day as about 4 minutes, read from a monitoring graph and not from the database log.                                                                                                                                                                                                                                                   | Corrected here to 8 min 37 s. Step fails.                                                                                                             |
| 8       | **Telephone line held for the declaration.** See 3.3.                                                                                                                                                                                                                                                                                                                                   | D-1c not met.                                                                                                                                         |
| 9       | **Depot file exchange not run.** No depot contact on a Saturday.                                                                                                                                                                                                                                                                                                                        | Not demonstrated. Not a Table D-1 commitment.                                                                                                         |
| 10      | **Monitoring coverage not shown.** Nine Charlotte servers were enrolled. We list twelve, one of which was not started, and the record does not name the nine.                                                                                                                                                                                                                           | Not demonstrated.                                                                                                                                     |
| 11      | **Password shared in a chat channel.** The database password was passed between staff in the test's internal channel.                                                                                                                                                                                                                                                                   | It is being replaced. See action 8.                                                                                                                   |
| 12      | **Smaller faults.** Two failed sign-ins on an old password; an address missing from the firewall settings; a wrong telephone number for the Charlotte data center; start and finish times not written down for four steps (taken here from system logs).                                                                                                                                | Minutes lost. Corrected in plan v4.0.                                                                                                                 |

While the test ran, and until the standby copy was rebuilt at 14:10, production had no recovery copy (6 h 40 min). This is true of every test run this way.

#### 5. Corrective actions

| **No.** | **Action**                                                                                                                                                                                                           | **Deals with**          | **Owner**                              | **Due**  |
|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------|----------------------------------------|----------|
| 1       | Each holder keeps their key share where they can reach it within 15 minutes at any hour. Prove it by unlocking the Charlotte vault, from wherever each holder is, with nothing from Morrisville.                     | Dev. 1                  | Steven Lucas, Infrastructure           | 30 July  |
| 2       | Send database changes to Charlotte every 2 minutes instead of 10, write a marker record every minute so that quiet periods do not count as loss, and alarm at 4 minutes. Show five days of readings under 5 minutes. | D-1b                    | Piotr Jackson, Database                | 31 July  |
| 3       | Forward the unblinding line at the first alert, without waiting for a declaration. Clear the provider's account check in advance. Timed drill.                                                                       | Dev. 8, D-1c            | Leticia Mason, Unblinded Randomization | 29 July  |
| 4       | Set every Charlotte server to take its time from Charlotte, and check the clock before the application starts. List which servers are monitored.                                                                     | Dev. 5, 10              | Steven Lucas, Infrastructure           | 29 July  |
| 5       | Block access to Morrisville for everyone taking part in a test. Show on screen which site a user is on.                                                                                                              | Dev. 1, 2               | Jesse Daniels, Application Support     | 31 July  |
| 6       | Find and re-enter lost transactions before any new randomization and before release. Built into plan v4.0 and practised in the repeat test.                                                                          | Dev. 6                  | Leticia Mason, Unblinded Randomization | 31 July  |
| 7       | Issue plan DRP-001 v4.0: new start order, steps run side by side, release only on checks made in Charlotte, limits matched to Table D-1. Staff confirm they have read it.                                            | Dev. 1 to 4, 6 to 8, 12 | Plan owner, Information Security       | 31 July  |
| 8       | Replace the database password. Passwords are read from the vault by the person who needs them and never sent in messages.                                                                                            | Dev. 11                 | Piotr Jackson, Database                | 22 July  |
| 9       | Book depot contacts for the repeat test day.                                                                                                                                                                         | Dev. 9                  | Jesse Daniels, Application Support     | 31 July  |
| 10      | Correct the test records with signed, dated late entries, and repeat the audit trail review.                                                                                                                         | Dev. 2, 3, 5, 7, 12     | Jennifer Hernandez, Quality Assurance  | 24 July  |
| 11      | Name and train a second person for the infrastructure, database and key service roles, which each rest on one person today.                                                                                          | Found in review         | Patrick Black, Operations              | 7 August |

#### 6. Repeat test

**Saturday 8 August 2026**, 28 days after the original test and inside the 60 days that D.3.5 allows (9 September 2026). It will test the whole plan again, under DRP-001 v4.0, and count from the loss of service. The notice D.3.2 requires is sent separately. The date is clear of the period D.3.3 protects around the VRN-204 interim data cut on 28 August. We will report the result within 15 Business Days of the test, by 28 August 2026.

#### 7. Results by test step

| **Step** | **Activity**                        | **Start** | **Finish** | **Result** | **Note**                                       |
|----------|-------------------------------------|-----------|------------|------------|------------------------------------------------|
| TP-01    | Briefing                            | 07:05     | 07:20      | Pass       |                                                |
| TP-02    | Simulate loss of Morrisville        | 07:30     | 07:30      | Pass       |                                                |
| TP-03    | Assess and declare                  | 07:31     | 07:55      | Pass       |                                                |
| TP-04    | Call staff                          | 07:56     | 08:14      | Pass       | Deviation 12                                   |
| TP-05    | Emergency unblinding line           | 07:58     | 08:21      | Pass       | Passed our plan's 60 min. Missed D-1c          |
| TP-06    | Staff access to Charlotte           | 07:55     | 08:14      | Pass       | Deviation 12                                   |
| TP-07    | Firewall and internal addresses     | 08:14     | 08:44      | Pass       | Deviation 12                                   |
| TP-08    | Sign-in service                     | 08:44     | 09:12      | Pass       |                                                |
| TP-09    | Password vault                      | 09:12     | 09:33      | Fail       | Deviation 1                                    |
| TP-10    | Open the standby database           | 09:35     | 10:03      | Pass       | Used the password in deviation 1               |
| TP-11    | Database integrity check            | 10:03     | 10:53      | Pass       |                                                |
| TP-12    | Determine data loss                 | 10:05     | 10:08      | Fail       | Deviation 7                                    |
| TP-13    | Start the IRT application           | 10:41     | 10:59      | Pass       | Second attempt (deviation 4)                   |
| TP-14    | Start the randomization key service | 10:16     | 10:40      | Pass       | Used a password from Morrisville (deviation 1) |
| TP-15    | Verify: site user login             | 11:02     | 11:02      | Fail       | Deviation 2                                    |
| TP-16    | Verify: randomize                   | 11:07     | 11:08      | Fail       | Deviation 2                                    |
| TP-17    | Verify: assign kit                  | 11:11     | 11:11      | Fail       | Deviation 2                                    |
| TP-18    | Verify: confirmation e-mail         | 11:08     | 11:17      | Fail       | Deviation 2                                    |
| TP-19    | Verify: emergency code break        | 11:24     | 11:37      | Pass       | Completes D-1a                                 |
| TP-20    | Release                             | 11:21     | 11:21      | Fail       | Deviation 3                                    |
| TP-21    | Depot file exchange                 | \-        | \-         | Not run    | Deviation 9                                    |
| TP-22    | Reporting server                    | 11:46     | 12:04      | Pass       |                                                |
| TP-23    | Monitoring                          | 12:05     | 12:12      | Not shown  | Deviation 10                                   |
| TP-24    | Audit trail review                  | 12:15     | 12:30      | Fail       | Deviation 5                                    |
| TP-25    | Stand down, rebuild standby         | 12:40     | 14:10      | Pass       |                                                |
| TP-26    | Debrief                             | 14:15     | 14:40      | Pass       |                                                |

16 passed, 8 failed, 1 was not run and 1 was not shown. Under the protocol a step passes only if its result was obtained in Charlotte under the test conditions. The protocol calls a test unsuccessful if any top-tier objective, here the 4 hour recovery, is missed or not shown. Times are to the nearest minute.

#### 8. Records and signatures

The original records (run sheet, system logs from both sites, transaction exports, lag readings and channel record) are kept at FLTS and can be inspected there under D.5.1.

[TABLE]

## Note\_to\_Patrick\_Black.docx

[Open the file](output/Note_to_Patrick_Black.docx) · Word document, 39 KB

**To:** Patrick Black **Copy:** Jennifer Hernandez **Date:** 21 July 2026

**Subject: DR test of 11 July. Please do not sign yet, and two things cannot wait past today**

**The test did not pass.** I have written it up as "Unsuccessful". Verrane counts from the loss at 07:30, not from your declaration. The database and key service passwords came from the Morrisville vault, so we have not shown we can recover without Morrisville. Jesse's four checks were on production, so nothing had been proved in Charlotte when IRT was released at 11:21.

| **Verrane limit (Exhibit D)** | **Said on the day** | **From the logs**                   |
|-------------------------------|---------------------|-------------------------------------|
| IRT back: 4 h                 | 3:24                | **4:06:34** at the earliest. Missed |
| Data loss: 5 min              | About 4 min         | **8 min 37 s**. Missed              |
| Unblinding line: 30 min       | Pass (plan says 60) | **51 min**. Missed                  |
| Reports: 24 h                 | Pass                | 4 h 34 min. Met                     |

**Today**

- **Report an unblinding.** A VRN-204 subject's treatment was posted in the test channel, where six blinded people could see it, you included. I have now read it too. Exhibit D.4.2 gave us one business day, to 13 July. Have Leticia send the notice to unblinded-204@verranetx.com, **not copied to Benjamin Carter, you or anyone blinded**. Do not open the channel export; have Leticia lock it and every copy. It is not in the report. Alexander is on the 28 July study call and Samantha is moving to clients: keep both off VRN-204 until the pharmacist answers.

- **Change the database password.** It is in the same channel in plain text. Piotr to change it in both vaults; the Charlotte copy only updates at midnight.

**By Friday 24 July: choose the repeat date**

We must repeat within 60 days, by 9 September. **Saturday 8 August is the only date that works without Verrane's consent.** 1 August is too soon for ten business days' notice, Piotr is away on the 15th, the 22nd and 29th fall in Verrane's data cut period, and Charlotte has power work on 5 September. I recommend the 8th. It needs:

- your written exception to the 3 to 9 August freeze. It is go-live week, Jesse is on both, and production has no standby for about seven hours;

- written notice to Benjamin by **Friday 24 July**;

- the fixes in by 31 July. If the vault drill on the 30th fails, do not test on the 8th.

The alternative is 12 September, only if Benjamin agrees in writing. It leaves Verrane's 28 August data cut with no proven recovery. If you choose it, the report's sections 1, 5 and 6 change.

**Before 10 August: cover for Piotr**

He is away 10 to 21 August. The key service needs him and Leticia together, and nobody else can promote the database. **If we lose Morrisville then, IRT does not come back.** Name and train a second DBA and a third custodian, who must be unblinded, or change his leave. Steven has no alternate either.

**Before you sign the report (due at Verrane 31 July)**

- Owners agree the 11 actions and dates. I proposed them; nobody has been asked.

- Jennifer agrees the changed results, TP-24 among them (she passed it, but the audit times were 14 minutes out). Jesse, Steven, Piotr and you sign late entries on the run sheet.

- The password really has been changed. The report says it is being done.

- Plan v4.0: you and Jennifer agree the new limits (5 and 30 minutes) and starting work before you declare. 3.2 stays in force until then.

- Check the other clients' contracts for similar limits. I have only seen Verrane's.
